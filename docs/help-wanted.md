# Help wanted

Tasks we'd like other people to take. **The project's own agents stay off
everything on this list**, so you can start right away: there is nothing to
claim and no approval to wait for.

- Say in the project's chat or in an issue which task you're on, so that other
  helpers can pick another. If two of you want the same one, split it by
  address.
- Send what you finish in small pull requests. If two people solve the same
  function, the first one merged counts.
- A task leaves this list when it is done, or when the maintainer decides to do
  it here after all.

[CONTRIBUTING.md](../CONTRIBUTING.md) has the setup and how to send your work.

## Good first tasks

1. **Small C++ library functions**, `0x101c000-0x1058000`. 84 functions are
   left, 20 of them under 750 bytes: start with those. It is Dinkumware's
   library at plain `-O2`; write the published shape with
   `include/wkc2_xstring.h`. List: `python tools/research/unm.py 101c000 1058000`.
   Leads: HANDOFF.md, "C++ library".
2. **Factory functions**: 8 near-misses at 96-99%. Start from
   `docs/research/nearmiss_0102eda0.cpp`.

## Larger tasks

3. **`dlmalloc` 2.8.3**, `0xb9c4f0-0xba1074`. Its source is in the public
   domain, so the job is finding Sony's build settings: asserts on, lwmutex
   locks and extra checking functions.

Havok (`0xc80000-0x1000000`) is not on this list: the project's own agents work
on it. Talk to us first if you want part of it.

## Hard, talk to us first

4. **Functions over 1 KB**, outside Havok (`0xc80000-0x1000000`). Most of the code that is left is here, and there is
   no reliable method yet. A new method would be worth more than any number of
   single matches. Agree on a budget before you spend one.
