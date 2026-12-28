#!/usr/bin/env python3
"""Tests of the programs, each in a throwaway home folder. Run: python3 tests/test_harness.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
SOURCE = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))  # the tree under test


class Harness(unittest.TestCase):
    """A throwaway home that holds a committed copy of this tree as the main checkout."""

    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="agent-harness-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.home = os.path.join(self.tmp, "home")
        self.repo = os.path.join(self.home, ".local", "share", "agent-harness")
        self.env = {
            "HOME": self.home,
            "PATH": os.path.join(self.tmp, "bin") + os.pathsep + os.environ["PATH"],
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_SYSTEM": os.devnull,
            "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        shutil.copytree(SOURCE, self.repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.git("init", "-q", "-b", "main")
        self.commit("first")
        for folder in (".claude", ".codex", ".gemini/config"):
            os.makedirs(self.path(folder))

    # helpers
    def path(self, relative):
        return os.path.join(self.home, relative)

    def run_(self, *command, cwd=None, stdin="", **env):
        return subprocess.run(command, cwd=cwd or self.repo, env={**self.env, **env}, input=stdin, capture_output=True, text=True)

    def git(self, *arguments, cwd=None):
        done = self.run_("git", *arguments, cwd=cwd)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def commit(self, message, cwd=None):
        self.git("add", "-A", cwd=cwd)
        self.git("commit", "-q", "-m", message, cwd=cwd)

    def program(self, name, *arguments, **env):
        return self.run_(os.path.join(self.repo, *name.split("/")), *arguments, **env)

    def write(self, relative, text, root=None):
        path = os.path.join(root or self.repo, relative)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    def read(self, relative, root=None):
        with open(os.path.join(root or self.repo, relative), encoding="utf-8") as f:
            return f.read()

    def snapshot(self):
        """Every path under the home folder outside the checkout, with a link's target or a file's text."""
        seen = {}
        for folder, folders, files in os.walk(self.home):
            if folder == self.repo:
                folders[:] = []
                continue
            for name in folders + files:
                path = os.path.join(folder, name)
                if os.path.islink(path):
                    seen[path] = os.readlink(path)
                elif os.path.isfile(path):
                    with open(path, encoding="utf-8") as f:
                        seen[path] = f.read()
                else:
                    seen[path] = None
        return seen

    def with_origin(self):
        """Give the checkout a remote, and return a second clone that can push to it."""
        origin = os.path.join(self.tmp, "origin.git")
        self.git("init", "-q", "--bare", "-b", "main", origin)
        self.git("remote", "add", "origin", origin)
        self.git("push", "-q", "-u", "origin", "main")
        other = os.path.join(self.tmp, "other")
        self.git("clone", "-q", origin, other)
        return other


class Reminder(Harness):
    def remind(self, *arguments, stdin="{}", **env):
        return self.program("hooks/remind", *arguments, stdin=stdin, **env)

    def shown(self, done=None):
        out = json.loads((done or self.remind("codex", "on-turn-start")).stdout)["hookSpecificOutput"]
        self.assertEqual(out["hookEventName"], "UserPromptSubmit")
        return out["additionalContext"]

    def block(self, tag):
        text = self.read("library/AGENTS.md")
        return text[text.index(f"<{tag}>\n") : text.index(f"</{tag}>") + len(f"</{tag}>")]

    def test_it_shows_the_prompt_file_as_written(self):
        self.assertEqual(self.shown(), self.read("library/hook-prompts/on-turn-start.md").strip())
        self.assertEqual(self.remind("claude", "on-turn-start").stdout, self.remind("codex", "on-turn-start").stdout)

    def test_antigravity_gets_it_before_the_first_model_call_of_a_turn_only(self):
        first = json.loads(self.remind("antigravity", "on-turn-start", stdin='{"invocationNum": 0, "initialNumSteps": 4}').stdout)
        self.assertEqual(first, {"injectSteps": [{"systemMessage": {"systemMessage": self.read("library/hook-prompts/on-turn-start.md").strip()}}]})
        for stdin in ('{"invocationNum": 3}', "{}", "", "[]"):
            done = self.remind("antigravity", "on-turn-start", stdin=stdin)
            self.assertEqual((done.stdout, done.returncode), ("{}", 0), stdin)
        done = self.remind("antigravity", "on-turn-start", stdin='{"invocationNum": 0}', INSTRUCTION_REMINDER="off")
        self.assertEqual((done.stdout, done.returncode), ("{}", 0))

    def test_the_command_that_claude_code_is_given_runs_through_a_link(self):
        os.symlink(os.path.join(self.repo, "hooks"), self.path(".claude/plugin-link"))  # as bin/install links the plugin
        events = json.loads(self.read("hooks/.claude-plugin/plugin.json"))["hooks"]
        (command,) = [handler["command"] for group in events["UserPromptSubmit"] for handler in group["hooks"]]
        done = self.run_("sh", "-c", command, stdin="{}", CLAUDE_PLUGIN_ROOT=self.path(".claude/plugin-link"))
        self.assertEqual(self.shown(done), self.read("library/hook-prompts/on-turn-start.md").strip())

    def test_a_name_alone_on_a_line_is_replaced_by_its_block(self):
        self.write("library/hook-prompts/on-turn-start.md", "Framing line.\n\n<premises_and_facts/>\n<corrections/>\n")
        self.assertEqual(self.shown(), f"Framing line.\n\n{self.block('premises_and_facts')}\n{self.block('corrections')}")
        self.assertNotIn("<design>", self.shown())

    def test_a_name_inside_a_sentence_stays_as_written(self):
        self.write("library/hook-prompts/on-turn-start.md", "A sentence that mentions <tools/> inside it.\n")
        self.assertEqual(self.shown(), "A sentence that mentions <tools/> inside it.")

    def test_a_name_without_a_block_is_dropped(self):
        self.write("library/hook-prompts/on-turn-start.md", "Framing line.\n\n<no_such_block/>\n<tools/>\n")
        self.assertEqual(self.shown(), f"Framing line.\n\n{self.block('tools')}")

    def test_the_switch_silences_it(self):
        for client in ("claude", "codex"):
            done = self.remind(client, "on-turn-start", INSTRUCTION_REMINDER="off")
            self.assertEqual((done.stdout, done.returncode), ("", 0))

    def test_nothing_to_show_is_silent(self):
        self.write("library/hook-prompts/on-turn-start.md", "")
        self.assertEqual(self.remind("claude", "on-turn-start").stdout, "")
        os.remove(os.path.join(self.repo, "library/hook-prompts/on-turn-start.md"))
        self.assertEqual(self.remind("claude", "on-turn-start").stdout, "")
        shutil.rmtree(os.path.join(self.repo, "library/hook-prompts"))
        self.assertEqual(self.remind("claude", "on-turn-start").stdout, "")

    def test_no_instruction_file_is_silent(self):
        os.remove(os.path.join(self.repo, "library/AGENTS.md"))
        done = self.remind("codex", "on-turn-start")
        self.assertEqual((done.stdout, done.returncode), ("", 0))

    def test_an_unknown_hook_or_client_exits_1_and_never_2(self):
        for arguments in (("codex", "on-turn-end"), ("other", "on-turn-start"), ("on-turn-start",), ()):
            done = self.remind(*arguments)
            self.assertEqual((done.stdout, done.returncode), ("", 1), arguments)


class Check(Harness):
    def problems(self, tree=None):
        done = self.program("bin/check", *([tree] if tree else []))
        self.assertEqual(done.returncode, 1 if done.stderr else 0, done.stderr)
        return done.stderr

    def test_this_tree_passes(self):
        self.assertEqual(self.problems(), "")
        self.assertFalse(os.path.exists(os.path.join(self.repo, "hooks", "__pycache__")))

    def test_missing_parts(self):
        os.remove(os.path.join(self.repo, "library/AGENTS.md"))
        shutil.rmtree(os.path.join(self.repo, "library/hook-prompts"))
        out = self.problems()
        self.assertIn("library/AGENTS.md is missing", out)
        self.assertIn("library/hook-prompts is missing", out)

    def test_skill_rules(self):
        self.write("library/skills/renamed/SKILL.md", "---\nname: other\ndescription: d\n---\n")
        self.write("library/skills/long-description/SKILL.md", f"---\nname: long-description\ndescription: \"{'d' * 1025}\"\n---\n")
        self.write("library/skills/folded/SKILL.md", "---\nname: folded\ndescription: >\n  d\n---\n")
        self.write("library/skills/long/SKILL.md", "---\nname: long\ndescription: d\n---\n" + "line\n" * 497)
        self.write("library/skills/fits/SKILL.md", "---\nname: fits\ndescription: 'It''s fine: really'\n---\n" + "line\n" * 496)
        self.write("library/skills/Bad_Name/SKILL.md", "---\nname: Bad_Name\ndescription: d\n---\n")
        self.write("library/skills/headless/SKILL.md", "no header\n")
        os.makedirs(os.path.join(self.repo, "library", "skills", "empty"))
        out = self.problems()
        self.assertIn("library/skills/renamed/SKILL.md: name is 'other'", out)
        self.assertIn("library/skills/long-description/SKILL.md: the description has 1025 characters", out)
        self.assertIn("library/skills/folded/SKILL.md: the description must stand on the description line", out)
        self.assertIn("library/skills/long/SKILL.md has 501 lines", out)
        self.assertNotIn("library/skills/fits/", out)
        self.assertIn("library/skills/Bad_Name/SKILL.md: the name must be lowercase", out)
        self.assertIn("library/skills/headless/SKILL.md has no header", out)
        self.assertIn("library/skills/empty has no SKILL.md", out)

    def test_hook_prompt_rules(self):
        self.write("library/hook-prompts/on-turn-start.md", "Keep to <writing/> and <gone/>.\n\n<also_gone/>\n")
        self.write("library/hook-prompts/on-turn-end.md", "The reminder has no such hook.\n")
        out = self.problems()
        self.assertIn("names <gone/>", out)
        self.assertIn("names <also_gone/>", out)
        self.assertNotIn("names <writing/>", out)
        self.assertIn("library/hook-prompts/on-turn-end.md is not named for a hook", out)

    def test_another_tree_is_checked_with_this_checkouts_programs(self):
        tree = os.path.join(self.tmp, "tree")
        shutil.copytree(self.repo, tree, ignore=shutil.ignore_patterns(".git", "bin", "hooks"))
        self.assertEqual(self.problems(tree), "")
        os.remove(os.path.join(tree, "library/AGENTS.md"))
        self.assertIn("library/AGENTS.md is missing", self.problems(tree))

    def test_a_proposal_changes_the_library_only(self):
        self.with_origin()
        self.git("checkout", "-q", "-b", "ai/one-lesson")
        self.write("library/skills/learn/SKILL.md", self.read("library/skills/learn/SKILL.md") + "\n")
        self.write("library/evals/case.json", "{}\n")
        self.assertEqual(self.problems(), "")  # uncommitted changes to the library pass
        self.write("bin/check", self.read("bin/check") + "\n")
        self.assertIn("is a proposal and changes bin/check", self.problems())
        self.commit("still a proposal")
        self.assertIn("is a proposal and changes bin/check", self.problems())
        self.write("notes.md", "x\n")
        self.assertIn("is a proposal and changes notes.md", self.problems())

    def test_another_branch_may_change_a_program(self):
        self.with_origin()
        self.git("checkout", "-q", "-b", "fix-install")
        self.write("bin/install", self.read("bin/install") + "\n")
        self.commit("a change of the user's own")
        self.assertEqual(self.problems(), "")


class Install(Harness):
    def install(self, *arguments):
        return self.program("bin/install", *arguments)

    def assert_link(self, relative, target):
        self.assertEqual(os.path.realpath(self.path(relative)), os.path.join(self.repo, target), relative)

    def test_a_new_machine_gets_every_link_and_the_codex_entry(self):
        done = self.install()
        self.assertEqual(done.returncode, 0, done.stderr)
        for relative in (".claude/CLAUDE.md", ".codex/AGENTS.md", ".gemini/config/AGENTS.md"):
            self.assert_link(relative, "library/AGENTS.md")
        for name in os.listdir(os.path.join(self.repo, "library", "skills")):
            self.assert_link(f".claude/skills/{name}", f"library/skills/{name}")
            self.assert_link(f".agents/skills/{name}", f"library/skills/{name}")
        self.assert_link(".claude/skills/agent-harness", "hooks")
        hooks = json.loads(self.read(".codex/hooks.json", self.home))
        self.assertEqual(hooks, {"hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command", "command": "~/.local/share/agent-harness/hooks/remind codex on-turn-start"}]}]}})
        hooks = json.loads(self.read(".gemini/config/hooks.json", self.home))
        self.assertEqual(hooks, {"agent-harness": {"PreInvocation": [{"type": "command", "command": "~/.local/share/agent-harness/hooks/remind antigravity on-turn-start"}]}})

    def test_the_installed_antigravity_command_runs(self):
        self.install()
        command = json.loads(self.read(".gemini/config/hooks.json", self.home))["agent-harness"]["PreInvocation"][0]["command"]
        done = self.run_("sh", "-c", command, cwd=self.path(".gemini/config"), stdin='{"invocationNum": 0}')
        self.assertEqual(json.loads(done.stdout)["injectSteps"][0]["systemMessage"]["systemMessage"], self.read("library/hook-prompts/on-turn-start.md").strip())

    def test_other_entries_in_the_antigravity_hook_file_survive(self):
        theirs = {"guard": {"PreToolUse": [{"matcher": "run_command", "hooks": [{"type": "command", "command": "~/guard.sh"}]}]},
                  "agent-harness": {"enabled": False, "PreInvocation": [{"type": "command", "command": "~/old/hooks/remind antigravity on-turn-start"}]}}
        self.write(".gemini/config/hooks.json", json.dumps(theirs, indent=2), self.home)  # no final newline
        self.install()
        text = self.read(".gemini/config/hooks.json", self.home)
        now = json.loads(text)
        self.assertFalse(text.endswith("\n"))
        self.assertEqual(now["guard"], theirs["guard"])
        self.assertEqual(now["agent-harness"], {"enabled": False, "PreInvocation": [{"type": "command", "command": "~/.local/share/agent-harness/hooks/remind antigravity on-turn-start"}]})
        self.install()
        self.assertEqual(self.read(".gemini/config/hooks.json", self.home), text)

    def test_the_installed_codex_command_runs(self):
        self.install()
        command = json.loads(self.read(".codex/hooks.json", self.home))["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        done = self.run_("sh", "-c", command, stdin="{}")
        self.assertEqual(json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"], self.read("library/hook-prompts/on-turn-start.md").strip())

    def test_a_second_run_changes_nothing(self):
        self.install()
        before = self.snapshot()
        done = self.install()
        self.assertEqual((done.returncode, done.stdout), (0, ""))
        self.assertEqual(self.snapshot(), before)

    def test_a_dry_run_changes_nothing(self):
        before = self.snapshot()
        done = self.install("-n")
        self.assertEqual(done.returncode, 0)
        self.assertIn("install: link ~/.claude/CLAUDE.md -> ~/.local/share/agent-harness/library/AGENTS.md", done.stdout)
        self.assertEqual(self.snapshot(), before)

    def test_a_name_that_is_taken_stops_it_before_any_change(self):
        self.write(".agents/skills/grpcurl/SKILL.md", "someone else's\n", self.home)
        self.write(".codex/AGENTS.md", "a file of the machine's own\n", self.home)
        os.makedirs(self.path(".claude/skills"))
        os.symlink("/somewhere/else", self.path(".claude/skills/model-routing"))
        before = self.snapshot()
        done = self.install()
        self.assertEqual(done.returncode, 1)
        for name in (".agents/skills/grpcurl", ".codex/AGENTS.md", ".claude/skills/model-routing"):
            self.assertIn(self.path(name), done.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_it_takes_over_the_links_to_the_former_instruction_file(self):
        self.write(".config/AGENTS.md", "the former text\n", self.home)
        os.symlink("../.config/AGENTS.md", self.path(".claude/CLAUDE.md"))
        os.symlink("../../.config/AGENTS.md", self.path(".gemini/config/AGENTS.md"))
        done = self.install()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assert_link(".claude/CLAUDE.md", "library/AGENTS.md")
        self.assert_link(".gemini/config/AGENTS.md", "library/AGENTS.md")
        self.assertEqual(self.read(".config/AGENTS.md", self.home), "the former text\n")  # left for its owner to remove

    def test_a_machine_that_moves_over_from_the_dotfiles(self):
        own = sorted(set(os.listdir(os.path.join(self.repo, "library", "skills"))) - {"learn"})
        self.write(".config/AGENTS.md", "the former text\n", self.home)
        for relative, target in ((".claude/CLAUDE.md", "../.config/AGENTS.md"), (".codex/AGENTS.md", "../.config/AGENTS.md"),
                                 (".gemini/config/AGENTS.md", "../../.config/AGENTS.md")):
            os.symlink(target, self.path(relative))
        for name in own + ["third-party"]:  # deployed folders, and one skill that another installer owns
            self.write(f".agents/skills/{name}/SKILL.md", "deployed\n", self.home)
            if name in own:
                self.write(f".claude/skills/{name}/SKILL.md", "deployed\n", self.home)
        os.symlink("../../.agents/skills/third-party", self.path(".claude/skills/third-party"))  # as the Skills CLI links it
        before = self.snapshot()
        done = self.install()
        self.assertEqual(done.returncode, 1)  # the deployed folders are in the way
        for name in own:
            self.assertIn(self.path(f".agents/skills/{name}"), done.stderr)
            self.assertIn(self.path(f".claude/skills/{name}"), done.stderr)
        self.assertNotIn("third-party", done.stderr)
        self.assertEqual(self.snapshot(), before)
        for name in own:  # what the dotfiles' release removes
            shutil.rmtree(self.path(f".agents/skills/{name}"))
            shutil.rmtree(self.path(f".claude/skills/{name}"))
        done = self.install()
        self.assertEqual(done.returncode, 0, done.stderr)
        for name in own + ["learn"]:
            self.assert_link(f".agents/skills/{name}", f"library/skills/{name}")
            self.assert_link(f".claude/skills/{name}", f"library/skills/{name}")
        self.assertEqual(os.readlink(self.path(".claude/skills/third-party")), "../../.agents/skills/third-party")
        self.assertEqual(self.read(".agents/skills/third-party/SKILL.md", self.home), "deployed\n")
        for relative in (".claude/CLAUDE.md", ".codex/AGENTS.md", ".gemini/config/AGENTS.md"):
            self.assert_link(relative, "library/AGENTS.md")
        self.assertEqual(self.install().stdout, "")

    def test_other_entries_in_the_codex_hook_file_survive(self):
        theirs = {"hooks": {"PreToolUse": [{"matcher": "^apply_patch$", "hooks": [{"type": "command", "command": "~/guard.sh"}]}],
                            "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "~/theirs.sh"}]}]}, "other": "é"}
        self.write(".codex/hooks.json", json.dumps(theirs, indent=2, ensure_ascii=False), self.home)  # no final newline
        self.install()
        text = self.read(".codex/hooks.json", self.home)
        now = json.loads(text)
        self.assertFalse(text.endswith("\n"))
        self.assertIn("é", text)
        self.assertEqual(now["hooks"]["PreToolUse"], theirs["hooks"]["PreToolUse"])
        self.assertEqual(now["other"], "é")
        self.assertEqual([g["hooks"][0]["command"] for g in now["hooks"]["UserPromptSubmit"]],
                         ["~/theirs.sh", "~/.local/share/agent-harness/hooks/remind codex on-turn-start"])
        self.install()
        self.assertEqual(self.read(".codex/hooks.json", self.home), text)

    def test_an_entry_from_a_checkout_that_sat_elsewhere_is_replaced(self):
        old = {"hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command", "command": "~/old/hooks/remind codex on-turn-start"}]}]}}
        self.write(".codex/hooks.json", json.dumps(old) + "\n", self.home)
        self.install()
        text = self.read(".codex/hooks.json", self.home)
        self.assertTrue(text.endswith("\n"))
        self.assertEqual([g["hooks"][0]["command"] for g in json.loads(text)["hooks"]["UserPromptSubmit"]],
                         ["~/.local/share/agent-harness/hooks/remind codex on-turn-start"])

    def test_a_hook_file_that_is_not_json_stops_it(self):
        for relative, text in ((".codex/hooks.json", "not json"), (".gemini/config/hooks.json", "[]"), (".codex/hooks.json", '{"hooks": []}')):
            self.write(relative, text, self.home)
            before = self.snapshot()
            done = self.install()
            self.assertEqual(done.returncode, 1, relative)
            self.assertIn(self.path(relative), done.stderr)
            self.assertEqual(self.snapshot(), before)
            os.remove(self.path(relative))

    def test_it_warns_when_codex_reads_another_file_instead(self):
        self.write(".codex/AGENTS.override.md", "", self.home)
        self.assertNotIn("AGENTS.override.md", self.install("-n").stdout)
        self.write(".codex/AGENTS.override.md", "another text\n", self.home)
        self.assertIn("~/.codex/AGENTS.override.md is not empty", self.install("-n").stdout)

    def test_a_client_that_is_absent_gets_nothing(self):
        shutil.rmtree(self.path(".codex"))
        shutil.rmtree(self.path(".claude"))
        done = self.install()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertFalse(os.path.exists(self.path(".codex")))
        self.assertFalse(os.path.exists(self.path(".claude")))
        self.assert_link(".gemini/config/AGENTS.md", "library/AGENTS.md")
        self.assert_link(".agents/skills/learn", "library/skills/learn")

    def test_a_link_whose_skill_is_gone_is_removed(self):
        self.install()
        shutil.rmtree(os.path.join(self.repo, "library", "skills", "model-routing"))
        os.symlink("/somewhere/else", self.path(".agents/skills/not-ours"))
        done = self.install()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertFalse(os.path.lexists(self.path(".agents/skills/model-routing")))
        self.assertFalse(os.path.lexists(self.path(".claude/skills/model-routing")))
        self.assertTrue(os.path.islink(self.path(".agents/skills/not-ours")))
        self.assert_link(".agents/skills/learn", "library/skills/learn")

    def test_a_failing_check_changes_nothing(self):
        os.remove(os.path.join(self.repo, "library/AGENTS.md"))
        before = self.snapshot()
        self.assertEqual(self.install().returncode, 1)
        self.assertEqual(self.snapshot(), before)

    def test_it_refuses_to_run_from_a_worktree(self):
        worktree = os.path.join(self.tmp, "worktree")
        self.git("worktree", "add", "-q", worktree, "-b", "draft")
        before = self.snapshot()
        done = self.run_(os.path.join(worktree, "bin", "install"))
        self.assertEqual(done.returncode, 1)
        self.assertIn("main checkout", done.stderr)
        self.assertEqual(self.snapshot(), before)


class Sync(Harness):
    def setUp(self):
        super().setUp()
        self.other = self.with_origin()

    def sync(self):
        return self.program("bin/sync")

    def push(self, message):
        self.commit(message, cwd=self.other)
        self.git("push", "-q", "origin", "main", cwd=self.other)

    def test_a_merged_change_goes_live_and_is_installed(self):
        self.write("library/skills/extra/SKILL.md", "---\nname: extra\ndescription: d\n---\n", self.other)
        self.push("add a skill")
        done = self.sync()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.git("rev-parse", "HEAD", cwd=self.other))
        self.assertEqual(os.path.realpath(self.path(".agents/skills/extra")), os.path.join(self.repo, "library", "skills", "extra"))
        self.assertEqual(self.git("worktree", "list").count("\n"), 0)  # the checking worktree is gone

    def test_with_nothing_new_it_still_installs(self):
        done = self.sync()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue(os.path.islink(self.path(".claude/CLAUDE.md")))

    def test_a_fetched_commit_that_fails_its_check_stays_out(self):
        self.sync()
        os.remove(os.path.join(self.other, "library/AGENTS.md"))
        self.push("break it")
        before, head = self.snapshot(), self.git("rev-parse", "HEAD")
        done = self.sync()
        self.assertEqual(done.returncode, 1)
        self.assertIn("what was live stays live", done.stderr)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.git("worktree", "list").count("\n"), 0)

    def test_a_checkout_with_changes_of_its_own_stops_it(self):
        self.write("library/AGENTS.md", "edited in place\n")
        done = self.sync()
        self.assertEqual(done.returncode, 1)
        self.assertIn("changes of its own", done.stderr)
        self.assertFalse(os.path.lexists(self.path(".claude/CLAUDE.md")))

    def test_a_checkout_that_cannot_fast_forward_stops_it(self):
        self.write("library/AGENTS.md", self.read("library/AGENTS.md") + "\n")
        self.commit("a commit that origin lacks")
        self.write("library/hook-prompts/on-turn-start.md", "Changed.\n", self.other)
        self.push("a commit that the checkout lacks")
        done = self.sync()
        self.assertEqual(done.returncode, 1)
        self.assertIn("cannot fast-forward", done.stderr)

    def proposal(self, name, state):
        """A worktree for a proposal, and a stand-in for gh that reports its pull request."""
        worktree = self.path(f".cache/agent-harness/{name}")
        self.git("worktree", "add", "-q", worktree, "-b", f"ai/{name}", "origin/main")
        self.write("library/skills/learn/SKILL.md", self.read("library/skills/learn/SKILL.md") + "\n", worktree)
        self.commit("a lesson", cwd=worktree)
        answer = json.dumps({"state": state, "headRefOid": self.git("rev-parse", "HEAD", cwd=worktree)})
        self.write("bin/gh", f"#!/bin/sh\n[ \"$3\" = ai/{name} ] && echo '{answer}' || exit 1\n", self.tmp)
        os.chmod(os.path.join(self.tmp, "bin", "gh"), 0o755)
        return worktree

    def test_a_merged_proposal_is_cleaned_up(self):
        worktree = self.proposal("merged-one", "MERGED")
        done = self.sync()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertFalse(os.path.exists(worktree))
        self.assertEqual(self.git("branch", "--list", "ai/merged-one"), "")

    def test_an_open_proposal_stays(self):
        worktree = self.proposal("open-one", "OPEN")
        self.assertEqual(self.sync().returncode, 0)
        self.assertTrue(os.path.exists(worktree))

    def test_a_merged_proposal_with_later_work_stays(self):
        worktree = self.proposal("grew", "MERGED")
        self.write("library/skills/learn/SKILL.md", self.read("library/skills/learn/SKILL.md") + "\n\n", worktree)
        self.commit("a commit after the merge", cwd=worktree)
        self.assertEqual(self.sync().returncode, 0)
        self.assertTrue(os.path.exists(worktree))


if __name__ == "__main__":
    unittest.main()
