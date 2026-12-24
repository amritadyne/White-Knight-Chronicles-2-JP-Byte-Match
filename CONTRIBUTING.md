# Contributing

Thanks for helping. The target is White Knight Chronicles II JP **v1.15**
(BCJS30042, the final patch). Each function counts once it compiles to the
original's exact bytes. Read [HANDOFF.md](HANDOFF.md) for the current state, and
[docs/usa-handoff.md](docs/usa-handoff.md) for what the USA project learned
about the compiler.

## Setup

You need Git, Python 3, Docker and your own copy of the game.

- **Windows:** install Docker Desktop (it needs Virtual Machine Platform /
  WSL 2 turned on) and run the `sh` commands below in Git Bash. Pass `python`
  to the shell pipelines (`sh tools/lift_all.sh python`), because `python3`
  is the Microsoft Store stub on Windows.
- **Linux/macOS:** the same commands work as written.

1. Put the decrypted v1.15 executable at `orig/EBOOT.elf`. See
   [orig/README.md](orig/README.md) for how to install the patches in RPCS3
   and decrypt it. The tools check its SHA-1.
2. Build the compiler once: `sh tools/build_compiler.sh` (about ten
   minutes; it builds Sony's GPL GCC 4.1.1 in a Docker container).
3. Check that everything works: `python tools/check.py -v > build/check.log`,
   then `tail -1 build/check.log`. It should report the number in the README.

## Collaborating

1. **Say what you want to work on first**, in an issue or in the project's
   chat, so two people don't solve the same functions. Read
   [config/claims.txt](config/claims.txt) too. For an area that takes days,
   ask the maintainer to add a claim for you, or open a draft pull request
   that adds the line.
2. **Use your own game files.** Decrypt your own copy; nobody on the project
   will send you the executable, and please don't post it or ask for it. The
   private repository that `tools/cloud_setup.sh` names is the maintainer's
   and isn't shared. If you use cloud machines, make a private repository of
   your own with the same two files (listed at the top of that script) and
   pass its name: `sh tools/cloud_setup.sh you/your-repo`.
3. **Work on a branch of your fork** and send a pull request. The maintainer
   merges, regenerates the tool output and updates the totals.
4. **Start with a small pull request**, about five to ten functions. It shows
   that your setup gives the same results as ours before you put in more time.
   After that, send finished work every day or so rather than in one big batch.

### Where to start

| Area | What to expect |
| --- | --- |
| Near-misses in game code, below `0xa1ff20` | The best first job. `sh tools/agent_start.sh` lists them in `build/start/`; about 200 functions are above 80% |
| C++ standard library, `0x101c000-0x1058000` | 84 functions. About 20 are under 750 bytes, the rest run up to 10 KB. `python tools/research/unm.py 101c000 1058000` lists them, HANDOFF.md has the leads |
| Havok, `0xc80000-0x1000000` | **Ask first.** It is paused; the plan is in [docs/research/middleware.md](docs/research/middleware.md) |
| Other middleware, `0xa1ff20-0xb8b000` | **Ask first.** The project's own agent works here |
| The tools (`tools/`) | **Ask first.** One change can lose matches everywhere, and it needs the full cycle to measure |

Functions over 1 KB rarely match so far, whoever tries. Don't spend a large
budget on them without talking to the maintainer.

## Matching a function by hand

1. **Pick one.** `build/check.log` lists every compiled function that does
   not match yet, with how close it is (the percentage). Close ones are the
   easiest. Unmatched functions without a line have no source yet; their
   addresses and sizes are in `config/functions.txt`, and their units in
   `config/units.txt`.
2. **Start from the lifter's attempt:** `python tools/lift_try.py <address>`
   writes a first C version to `build/try/f_<address>.cpp`, with structs
   guessed from the code, and shows how it differs from the original.
3. **Write it in `src/game/<unit>.cpp`.** Name the function
   `fn_<address>` with C linkage (`extern "C"`) and it maps itself. A real
   C++ name works too: add `<address> <symbol>` to `config/symbols.txt`.
   Include `"wkc2.h"`.
4. **Iterate:** `python tools/try.py src/game/<unit>.cpp -d` compiles just that
   file and shows the original and yours side by side; `!` marks lines that
   differ.
5. **Confirm:** `python tools/check.py -v` must say `MATCH` for it.

The checker masks only what the linker fills in (call targets, TOC and
address offsets). Every register, every instruction and their order must be
identical. Compiler quirks that cost the most time are in
`docs/usa-handoff.md`.

## Working with an AI agent

AI coding agents are welcome. [AGENTS.md](AGENTS.md) tells an agent how to
work here: the hard rules, the pattern-research loop (`tools/deltas.py`,
`tools/lift_try.py`) and how to measure a change. Claude Code loads it
automatically through `CLAUDE.md`; for other agents, point them at it.
Review what an agent commits like any other contribution.

- **Tell it that you are an outside contributor**, and which area it has. It
  then follows the section of that name in AGENTS.md. For example:

  > Read AGENTS.md. You work for an outside contributor. Your area is the C++
  > standard library, functions under 750 bytes. Match five to ten, then stop
  > and report how many matched and what it cost.

- **Set a spending limit** and look at the cost per match after the first
  batch. Small functions and copies of solved ones are cheap; the cost climbs
  quickly with size.
- **Give each agent its own area and its own checkout.** Two agents in one
  checkout overwrite each other's work.

## Rules that keep merges painless

- **Hand-written code goes in `src/game/`.** `src/gen`, `src/lift`,
  `src/perm`, `src/cls` and `src/usa` are regenerated by tools, and so are
  `config/symbols_gen.txt`, `symbols_cls.txt` and `symbols_usa.txt`. The
  generators skip any function defined in `src/game/` or listed in
  `config/symbols.txt`.
- **Leave `progress/report.json` and `progress/map.svg` out of pull
  requests.** They change with every check and would conflict. The maintainer
  regenerates them when merging.
- **Never commit game files.** That means anything in `orig/` except its
  README, `Game Files/`, patches or `.pkg` files. `.gitignore` covers the
  usual paths; check `git status` before committing.
- **Check claims before you start.** Pull, then read
  [config/claims.txt](config/claims.txt) and skip anything listed there. A
  claim older than 14 days with no commit from its claimant since is
  expired, and anyone may take it over. Adding a claim of your own is
  optional, and you don't need to push it before starting: include it with
  your work, or ask a maintainer to add it for a longer effort.
- Text files are UTF-8 with LF line endings (`.gitattributes` enforces it).

## Improving the tools

Most matches come from the generators: `tools/gen_simple.py`,
`tools/lift.py`, `tools/permute.py` and `tools/classgen.py`. One idiom taught
to the lifter can match hundreds of functions at once (HANDOFF.md lists what
is open). To measure a change, run the full cycle and compare the final
count:

```sh
sh tools/lift_all.sh python
sh tools/permute_all.sh python
python tools/port_usa.py --write
python tools/check.py -v > build/check.log; tail -1 build/check.log
```

It takes from a few minutes to over an hour, depending on your CPU and on how
many variants were tried before. Run only one pipeline at a time, and don't edit
`tools/` while one is running. `tools/try.py` runs alongside it safely.

## Pull requests

```sh
git switch -c my-area                  # on your fork, from an up-to-date main
# ... match functions in src/game/ ...
python tools/check.py -v > build/check.log
tail -1 build/check.log                # the total, for the pull request
grep "warning:" build/check.log        # must print nothing
git checkout -- progress               # the check rewrites it: leave it out
git status                             # only the files you mean to send
```

**What belongs in it:** your files in `src/game/`, their lines in
`config/symbols.txt` and `config/flags.txt`, and additions to `include/`.

**What doesn't:** `progress/`, regenerated files, the totals in README.md and
HANDOFF.md, `docs/handoff-history.md`, and anything from the game. Don't use
`tools/land.py`, which pushes straight to main.

**In the description,** give the totals before and after, the addresses that
match, and what you learned: the source form that worked, and what you tried
on functions that didn't match. The maintainer adds that to the project notes,
so the next person doesn't repeat it.

**Before it is merged,** GitHub checks that every source file compiles and is
mapped (it has no game files, so it can't check matches), and the maintainer
runs the full check. A pull request that loses an existing match has to be
fixed first. If main has moved, merge it into your branch.

If you use code or ideas from another project, name it and its license in the
file. Never use leaked source or SDK files. Your contributions are published
under the project's [MIT license](LICENSE). Commits show your git name and
email in public; GitHub's `noreply` address keeps the email private.
