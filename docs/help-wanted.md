# Help wanted

Tasks for contributors outside the project. **Our own agents stay off the
functions reserved here**, so you won't be racing them. Pick a task, tell us in the
project's chat or in an issue which one you're on, and start: there is no
approval to wait for.

Counts are from 28 December 2026. For the current list of a range, smallest
first, run a full check (below) and then `python tools/research/unm.py LOW HIGH`.

## Before you start

1. Follow the setup in [CONTRIBUTING.md](../CONTRIBUTING.md). You need your own
   copy of the game, patched to **v1.15**. The tools check the executable's
   SHA-1, so a wrong version is refused.
2. Run `python tools/check.py -v > build/check.log`. The last line should show the
   total in the README. If it doesn't, stop and tell us.
3. Do the first task below as your first pull request.

If an AI agent does the work, point it at [AGENTS.md](../AGENTS.md) and say
that it works for an outside contributor. Give it one task, a spending limit,
and tell it to report after five to ten functions.

## How to work: write the code, don't leave a search running

Long automatic searches on your own computer (`tools/permute.py`,
`tools/randperm.py`, `tools/permute_all.sh`, all running the compiler in Docker)
**gain almost nothing now**. They did well early on, but what they can solve is
solved. From 27 to 28 December the project went from 35,471 to 42,009
functions. Nearly all of that was written by our AI agents in cloud
sessions; only 9 of the new source files came from the searches.

So work the way our agents do:

1. **Take a family, not a single function:** near-copies, one class, or
   functions that share a callee.
2. **Read the original and write the source it probably came from**, with real
   classes and inline helpers. Don't polish the lifter's draft.
3. **Get the shape right first:** the size, then the order of the blocks and
   calls, and the registers last. A wrong register usually means that a type, a
   return type or a helper is wrong.
4. **Try many forms at once.** When one detail is unclear, write 5-40 variants
   and score them together. [tools/research/fast/README.md](../tools/research/fast/README.md)
   has the tools: over 100 variants a second, a minute or so per search.
5. **Reuse what worked.** Once a form solves one function, try it on every
   near miss in your range.
6. **Move on** when a few rounds change nothing, and note what you tried.

**Where to run it:** a Linux cloud session suits this best. The compiler runs
there without Docker, so many small tries are quick, and your computer can be off.
[CONTRIBUTING.md](../CONTRIBUTING.md#collaborating) says how to set one up from
a **private** repository of your own. On Windows everything works too, but the
compiler runs in Docker, so keep Docker Desktop open.

## Quick start with Claude Code in the cloud

This is how our own agents run. Do the first two steps once, on your computer:

1. Fork this repository, clone the fork, put your decrypted v1.15 executable at
   `orig/EBOOT.elf` ([orig/README.md](../orig/README.md)), and build the compiler
   with Docker: `sh tools/build_compiler.sh`. Then pack it, outside the checkout:

   ```sh
   tar czf ../ppu-gcc.tar.gz -C tools ppu-gcc
   ```

2. Create a **private** GitHub repository of your own with exactly two files at the
   top level: `EBOOT.elf` and `ppu-gcc.tar.gz`. Never make it public or share it.
3. Start a Claude Code cloud session on your fork, give it access to the private
   repository too, and send this, with your repository's name filled in:

   > Read AGENTS.md and docs/help-wanted.md. You work for an outside
   > contributor. Attach my private repository YOU/YOUR-PRIVATE-REPO to this session
   > if it isn't yet, run `sh tools/cloud_setup.sh YOU/YOUR-PRIVATE-REPO`, and check
   > that the total matches the README. First match five of the near-copies in task 1,
   > then stop and report, so I can send them as a pull request. After that, your
   > job is task 2, the sound and network library (0xa2a31c-0xac0000): work by
   > family, keep going without asking, and commit to a branch of my fork. Prepare
   > a pull request about once a day, with what you learned and what didn't work.
   > Never commit or print anything from orig/ or the private repository.

Start with one agent. Once the first pull request is merged, a second one can
take task 3 in its own session; two use up a plan's limits about twice as fast.

## 1. First pull request: near-copies of solved functions

Each of these closely resembles a function that already matches. Copy the
solved source, rename it, and change what differs (offsets, constants, called
functions). Five or so is a good first pull request.

| Function | Bytes | Start from | Same instructions |
|---|---|---|---|
| `00b5159c` | 448 | `src/game/o3_00b55028.cpp` | 99.6% |
| `00b2b1b0` | 260 | `src/game/o3_00b2aec8.cpp` | 99.2% |
| `00b23d9c` | 164 | `src/game/o3_00b23a90.cpp` | 98.8% |
| `00b23e40` | 164 | `src/game/o3_00b23a90.cpp` | 98.8% |
| `00b1c7b4` | 1,064 | `src/game/o3_00b1d394.cpp` | 96.4% |
| `00b6602c` | 224 | `src/game/o3_00b65194.cpp` | 92.2% |
| `00a7ba50` | 180 | `src/game/flags/fn_00a7b988.cpp` | 90.5% |
| `00b112d0` | 636 | `src/game/o3_00b0f168.cpp` | 88.4% |
| `00a544d0` | 312 | `src/game/sg_00a53f38.cpp` | 87.0% |
| `00a9b758` | 252 | `src/game/sg_00a80b10.cpp` | 85.0% |

The percentage compares only the kinds of instruction, so even a 99% one can
take some work. `python tools/research/resemble.py LOW HIGH 0.8` finds more.

## 2. Sound and network library, `0xa2a31c`-`0xac0000`

**429 functions, 317 KB.** 2,101 of its 2,530 functions already match, so
there is a solved neighbour for most shapes.

| Size | Left |
|---|---|
| under 300 bytes | 103 |
| 300-599 | 153 |
| 600-1,023 | 89 |
| 1 KB and up | 84 |

- Built at plain `-O2`. Name your files `src/game/sg_<address>.cpp`; classes
  with constructors go in `x2_<address>.cpp`, which adds `-fno-exceptions`.
- Start at 200-500 bytes. Many of the smallest were tried already.
- What we learned is in `docs/handoff-history.md`: search for "Sixth round" and
  "Seventh round". Two rules open the most functions: a call followed by a `nop` leaves the
  source file and one without stays in it, and the declared return type of every
  called function matters, even when the result is unused.

## 3. Graphics engine, `0xae88ac`-`0xb8b000`

**405 functions, 431 KB.** 1,642 of its 2,047 functions already match. Class
names in the executable start with `me` (`meResAnimation`, `meRefObject`).

| Size | Left |
|---|---|
| under 300 bytes | 81 |
| 300-599 | 77 |
| 600-1,023 | 96 |
| 1 KB and up | 151 |

- Built at `-O3`. Name your files `src/game/o3_<address>.cpp`, which sets it.
- Work by class: once one member function matches, its neighbours share the
  layout and the helpers.
- Search the history for "Closest left" to see which ones we got close to, and
  what was tried.

## 4. Two puzzles for compiler experts

The code is understood; what's left is making GCC 4.1.1 choose the same instructions.

- **`malloc` from dlmalloc**, `00b9e8e8` (6,996 bytes). The order of operands
  differs. Search the history for "SSA numbering" and "Tenth round".
- **`SQCompiler::Compile` from Squirrel**, `00c5a19c` (1,688 bytes). Two
  instructions differ: GCC's block reordering copies a loop test's load.

## Sending your work

- Send small pull requests, every day or so. If two people solve the same
  function, the first one merged counts. To share a task, split its range by
  address and say so.
- Write down what you learned, including what **didn't** work. That saves the
  next person as much time as a match does.
- Stuck after a fair number of tries? Leave the function, note how close it
  got, and take the next one.
- Never post, commit or ask for game files, and never use leaked source or SDK
  files.

Everything else is open to our own agents: the game code below `0xa1ff20`,
Havok (`0xc80000`-`0x1000000`) and the C++ library. Ask first if you'd like
part of it.
