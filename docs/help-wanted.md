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

3. **Havok copy pairs**, `0xc80000-0x1000000`: about 150 pairs of neighbouring
   functions with the same code. Solve one and its copy usually follows. Take
   those up to 512 bytes first. List: `python tools/research/copies.py` (size
   and the two addresses). Read [research/middleware.md](research/middleware.md)
   first: it has the flags, the recipes and the rules for outside references.
4. **Unfinished Havok drafts** in [research/hk_leads/](research/hk_leads/): the
   first lines of each file name its addresses, and most have copies.
5. **Havok reflection files**: 24 of 93 are left (`python tools/hkrefl.py --dry -v`).
   Leads: HANDOFF.md, "Reflection files".
6. **`dlmalloc` 2.8.3**, `0xb9c4f0-0xba1074`. Its source is in the public
   domain, so the job is finding Sony's build settings: asserts on, lwmutex
   locks and extra checking functions.

## Hard, talk to us first

7. **Functions over 1 KB.** Most of the code that is left is here, and there is
   no reliable method yet. A new method would be worth more than any number of
   single matches. Agree on a budget before you spend one.
