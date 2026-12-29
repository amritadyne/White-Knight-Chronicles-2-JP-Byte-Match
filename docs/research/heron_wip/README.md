# Heron: open drafts and next steps (2026-12-29)

Backup on the branch `claude/relaxed-gauss-xskvzs` only. **Not for main:** before the
next landing drop the commit that adds this folder (or start again from `origin/main`).

- `drafts_XXX.txt`: 3,256 open drafts by address prefix (`//==== ADDR`, then the source with its
  flags line). `python3 docs/research/heron_wip/restore.py` puts them back in `build/heron/uk/`.
- `scores.txt`: score and address of each draft (1000 x wrong lines + lines that differ only in
  registers or order; written earlier today, so the newest are missing).
- `near_miss_queue.txt`: addresses waiting for `qr.sh` (stx.py, then `NS=1 mix.py`).
- `scripts/`: the tools (`build_heron` -> `build/heron`, `tmp` -> `/tmp/claude-0`); `h24NN.py` hold the
  latest hand-written functions with their alternatives. The listing files the tools read
  (`build/heron/LLall.txt` and the like) come from the original and are left out; rebuild them.

## Next steps

1. **Sweeps over all drafts and near misses, in this order.**
   1. Flag words: 385 open functions below 0xa1ff20 contain the split mask pair.
      `rlwinm r,r,32-n,1,31; rotlwi r,r,n` clears LSB bit n-1 (64 bits: `rldicl r,r,k,1;
      rotldi r,r,64-k` clears LSB bit 63-k). Write it as a bit-field store `x:1 = 0` in a `u32`/`u64` word;
      reads as `bool x:1`, or a getter returning `u8` where the test is `rldicl; cmpwi`.
      Start with 001af8f4/001afb94 0019efd4 00209d88 00886bf0 0062a380 005cd65c 001afa20 007eb2e8 001abe7c
      00924160/00924344 003f73a4 00987194 008bd22c 00924b10 00907de8 0041e24c 0017ce04 001c38ec 008adecc 00371d24.
   2. `rv2.py MIN MAX ADDR...`: callees declared `void` or `int`.
   3. `thr.py ADDR...`: `throw()` on callees.
2. **Then the pooled-cache family** (`scripts/tmp/gc.py`, `h2496.py`): one template `Cache<V, K>`
   from the matched `pair_002000c0.cpp`. 0031d988 and 00328b7c matched at the first try. Open:
   005191f8 (2 lines) 0031cff0 00228078 00234edc 0027274c 001cf23c 000565ac 00056938 00056210 00055e18 00327430
   001d4708 003f10d4 0005a80c 0005b648 0005af24 00053790 0026b458 001d690c 00511b98 003c072c 001b3d7c 001d9250 001f6c24
   0019443c. Try `reset()` in every order of its four stores; 0027274c still needs `vec_float4` declared
   (`wkc2_ppu.h` alone doesn't compile there); the destructors are `resize(0)`.
3. **Then** the drafts just begun: 00829628 (registers) 00a115f4 (2003) 0035a534/0035ba2c (script commands; the
   text-to-hash branch must go out of line) 00359354 005c6e70 005c7b64 (48-entry list), and the save-chunk reader family.

## Findings from Fern to try in those sweeps

- `lwz` through a zero-extended copy of a pointer (`clrldi r29,r30,32`) where ours uses the pointer itself:
  the variable was a `u32` (`((T*)h)->m`). `docs/research/fern_wip/hnd.py` on Fern's branch
  (`claude/gallant-ramanujan-mn3yum`) makes the variants for a list of near misses.
- Freeing through `fn_0002b8ec`: declare the handle `struct { void* a; u32 b, c; }` (about 145 open callers).
- `const char*` instead of `char*` parameters; `throw()` on C library functions.
- Vector code: methods of `struct W { V4 q; }` taking `const W&`; try every kind of 0.5/1.0 constant
  (`fern_wip/havok/pm.py`, `vck.py`).
- Swapped operands of a compare or add: `tools/research/fast/wrl.py` adds pass-through inline layers.
