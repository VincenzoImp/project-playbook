"""Fill the placeholders of the kit for the example product tally (tests/e2e/run). Each placeholder must exist."""
import json, pathlib


def sub(path, pairs):
    p = pathlib.Path(path)
    t = p.read_text()
    for a, b in pairs:
        assert a in t, (path, a)
        t = t.replace(a, b)
    p.write_text(t)


sub("AGENTS.md", [("<project name>", "tally"), ("`<setup command>`, then ", ""), ("<run command>", "bin/tally FILE"),
    ("<test paths>", "tests/**"), ("<scratch directory>", "`mktemp -d`"),
    ("- <target hardware or host, by role, not by address>", "- Target: any POSIX shell with awk."),
    ("- <dependency policy>", "- No dependency beyond POSIX sh and awk."),
    ("- <how worktrees share the build cache, for example one cache directory per lane>", "- No build cache: the product is a shell script.")])
sub("ROADMAP.md", [("<One sentence: what the product is, for whom, and what the user runs.>",
     "`tally` counts the words of text files for people who work in a terminal: `bin/tally FILE`."),
    ("<non-goal>, <non-goal>", "a GUI, a network service"),
    ("<one thin path through the real target: input, core step, output>", "count the words of one file: `bin/tally FILE` prints `count word` lines"),
    ("<what is installed or run>", "`tally.tar.gz`"),
    ("| v0.1 <name> | <capability, the most important first> | <artefact> |", "| v0.1 sort | sort by count or by word, and limit the output with `-n` | `tally.tar.gz` |"),
    ("| v0.2 <name> | <capability> | <artefact> |\n| <...> | <every goal of the product, to the last one> | |", "| v0.2 many | count several files and standard input | `tally.tar.gz` |"),
    ("<date: within the first tenth of the planned duration, at most two weeks>", "2099-12-12"),
    ("- <a command on the real target and its expected result>", "- `printf 'a b a\\n' > /tmp/t && bin/tally /tmp/t` prints `2 a` then `1 b`."),
    ("- <a second command on the real target and its expected result>\n", "- `bin/tally /nonexistent` exits 1 with a message on standard error.\n"),
    ("- <the artefact installs and starts on a clean target: command>", "- `tar xzf tally.tar.gz && tally/bin/tally README.md` exits 0."),
    ("| <lane> | <directories> | <interface, or none> | <yes or no: at stakes high every issue of a critical lane is critical> |",
     "| core | `bin/`, `tests/unit/` | the output format | no |\n| pack | `pack/` | none | no |"),
    ("| deps | <manifests, the lock file> |\n", ""), ("| <lock> | <a hot file; a frozen format or interface> |\n", "")])
sub("tools/gate", [("LIMIT='<a memory bound for one full gate, or none: the reason>'", "LIMIT='none: a shell script; the tests use kilobytes'"),
    ("  todo '<format check command>'\n  todo '<lint command>'", "  sh -n bin/tally\n  sh -n tests/unit/run.sh"),
    ("  todo '<test command>'\n  todo '<build command>'", "  sh tests/unit/run.sh\n  sh pack/build.sh")])
sub(".claude/settings.json", [("Bash(<build tool> *)", "Bash(pack/build.sh *)")])
sub(".github/workflows/ci.yml", [("<minute> <hour>", "17 3"), ("<other platforms>", "macos-latest"),
    ("<build command>", "sh pack/build.sh"), ("<artefact name>", "tally"), ("<artefact path>", "tally.tar.gz"), ("<long checks command>", "sh tests/unit/run.sh")])
p = json.load(open("tools/project.json"))
p.update(scale="small", budget="mid", stakes="normal", owner="walker")
json.dump(p, open("tools/project.json", "w"), indent=2)
