# Handoff history

The full record of what every session did, newest first: each step's total,
every form and hand match, and what was tried without success. It was the
"Current state" section of [HANDOFF.md](../HANDOFF.md) until 2026-12-22.

**Search it, don't read it** (about 300 KB):

```sh
grep -n "fn_00d8ce1c" docs/handoff-history.md      # has anyone tried this function?
grep -n "pure_stubs" docs/handoff-history.md       # what a form does and what it gained
grep -n "Dead end" docs/handoff-history.md
```

Add a finished session's notes at the top of "Sessions".

## Sessions

- **Warden, the 279 wrong constants (2027-01-01).** `config/constants_known.txt` is empty: all 279 in 172 functions
  corrected, no match lost. `tools/constants.py` now also compares whole tables (only the first 16 bytes before), pointers
  in tables (g_ and fn_ names), anchors by the table's own name, and what a function reads at a distance from an address
  it loaded. That found two strings hidden behind a filler: 006c93e0 "territory_name_", 006ca96c "theme_name_".
  - A table whose first entry GCC folds into the code (`if (k == 0)` before the loop) must be defined in the file
    with its values: `extern` doesn't match (001ce1e4, 00925360, 009ba87c). Its `013c....` pointers are
    function descriptors: write `fn_...`, since a null test on them folds only then.
  - Two copies of a constructor (C1/C2) that load different addresses load one vector literal, stored once per copy
    (0052efd0, 00536fd4): write the literal, not a global.
  - 00bdd4ac and 00bdd59c run with two TOC bases; their strings are right for 013f9688. 00c3108c and nine others are `_Xlen`
    (length_error), not `_Xran`.
  - Placeholders left, named by address: g_011b78b8, g_011ba518, g_011bcd5c, g_011bd1b0, g_011b1bd0, g_011b3290,
    g_011b4de8, g_011ba338.
- **Warden, audit and the call check (2027-01-01).** `tools/calls.py` compares each call's target with the
  original's through the linker stubs; `check.py` and `try.py` report a difference (it replaces
  `tools/research/callees.py`). 189 calls in 122 matched functions named another function; all corrected, no match lost.
  123 came from swapped lines in `config/symbols.txt`: the D1/D2 or C1/C2 copies of SQRefCounted, SQTable, RefTable,
  SQLexer, StringTable, SQSharedState, SQInstance, SQFuncState and hkpSphereShape. The rest were copies of a solved
  function that kept its callee's name (pair_, sg_, auto_*_c_). Not checkable: callees with no address in their name,
  about 9,300 calls. Names in `src/usa/` hold USA addresses and are skipped. `src/game/o3_00b2f1c4.cpp` went: it repeated
  o3_00b2efd8.cpp. `check.py` with everything cached went from 110 s to 15 s: `flags_finder` in `tools/common.py`
  looks flag patterns up by name instead of trying all 4,666 on every file.
- **Fern, Havok near misses, container destructors and static initialisers (2026-12-29).** Exact now, 268 functions:
  00c823bc 00c828c8 00c82b7c 00c82f68 00c83538 00c83b94 00c83e30 00c841fc 00c86da8 00c87920 00c87aa0 00c87c1c
  00c87dd8 00c87e9c 00c87f80 00c889d8 00c88b88 00c894f0 00c8af54 00c8c034 00c8eb68 00c8efa8 00c90a00 00c92df8
  00c93b20 00c93e80 00c951a8 00c95530 00c956a8 00c95820 00c95d40 00c97770 00c97b60 00c994e0 00c99864 00c99bd0
  00c9a080 00c9b378 00c9c6c0 00c9cb48 00c9cf20 00c9d288 00c9f2d8 00ca0ad0 00ca0d50 00ca1db8 00ca38bc 00ca59ec
  00ca5d00 00ca6398 00ca6bf0 00ca74d8 00ca973c 00ca98e4 00ca98f4 00ca9c70 00caa088 00cad758 00cb6650 00cb6870
  00cbae38 00cc0188 00cc2f50 00cc2fe8 00cc3194 00cc3cc0 00cc3f28 00cc43a0 00cc4ca8 00cc5fe0 00cca510 00cca938
  00ccd518 00cd8284 00cd8324 00cd9638 00cda338 00cda390 00cda5ac 00cdc0b0 00cdca18 00cdd130 00cde2c8 00cde9a0
  00cdeba0 00cee480 00cee780 00ceee98 00cf32e0 00cf8550 00cf8840 00cf8c90 00cf92f8 00d046cc 00d11f88 00d138d8
  00d13dc0 00d14dec 00d156d8 00d15d30 00d15fa0 00d164bc 00d16914 00d16af8 00d171f0 00d17248 00d173d8 00d174d8
  00d1c410 00d24788 00d39ae0 00d40198 00d512d0 00d780b8 00d78e08 00d79500 00d79b20 00d7f3c0 00d81e54 00d820e0
  00d83a18 00d891b0 00d8946c 00d8dd30 00d957cc 00da0088 00da51e8 00da8920 00dae020 00db564c 00db59c8 00db7650
  00dbcac4 00dbd414 00dd4f08 00dd5068 00ddb038 00ddb4b0 00de1270 00decd68 00ded5d0 00ded964 00df1118 00df19e8
  00e06e18 00e08aa8 00e0a400 00e20e98 00e2147c 00e221c0 00e22490 00e228b8 00e23170 00e29a98 00e2ace0 00e2df98
  00e2e1e0 00e30ce8 00e31394 00e36e28 00e3b220 00e3b438 00e3c220 00e50fb8 00e512d0 00e55248 00e55438 00e5d8c8
  00e655ec 00e6c9c0 00e6dad0 00e70620 00e71f80 00e794bc 00e81c60 00e81f58 00e824c8 00e8750c 00eb1068 00edebf0
  00edeea8 00edf3e0 00edfb88 00ee09b0 00ee1f48 00ee2568 00ee4e18 00ee5b08 00ef67e8 00ef6988 00ef7438 00ef7c78
  00f005c8 00f00e70 00f026c8 00f02d88 00f05260 00f05340 00f0599c 00f05c08 00f2a4f0 00f2b518 00f2b768 00f2b9e0
  00f2cb08 00f2df68 00f40a7c 00f41398 00f42038 00f426c0 00f431c0 00f43d50 00f47f64 00f4a8c0 00f53560 00f55630
  00f56bf8 00f57128 00f586f8 00f59718 00f59828 00f71ec0 00f7d490 00f7eb40 00f8c630 00f8c918 00f93178 00f9bb70
  00f9bbb8 00f9c170 00f9e3a8 00fcbdf8 00fcdf14 00fcdf68 00fce688 00fce734 00fce7d0 00fce818 00fce8b4 00fce8fc
  00fce958 00fce9b4 00fcea50 00fceaec 00fceb08 00fcec28 00fcec58 00fcedb0 00fcef54 00fcf3c8 00fcf5c8 00fcf828
  00fcfdb8 00fd0250 00fd11b8 00fd1b28 00fd2448 00fdeae8 00fdf1b0 00feb578 00feb9a0 010135dc 01013e88 01014678
  010147a8 010148d0 01015438 01015530.
  17 of them by midnight on the 28th, the rest from 18:00 on the 29th to 00:50 UTC, so about 18 an hour; 40 from 23:45 to 00:50 alone (the 4x4 matrix file). Then 11 until 02:05 (13 written), and 45 between 02:05 and 03:15 with the grid method on the base library (strings, streams, reflection, start-up), then 35 more by 04:30 (class-member walkers, statistics trees, self-recursive functions written one inline level at a time). From 04:30 to 06:06 another 33, among them the world and island statistics (4.6 KB), a vehicle clone and four pairs of large constructors. From 06:25 to 07:23 another 12, of which 5 KB is one start-up function (timer colours) and the rest agent, world and serialization code. From 07:36 to 08:30 another 12 (24 KB): the agent tracks' destroy and append code, the dispatcher's quality set-up, finding and building powered chains, and the byte swaps of agent entries, tracks and contact entries (8.5 KB).
  What solved them:
  - **`-fno-section-anchors` also for the hand-written static initialisers** (00cee480, 00d957cc): two objects defined in one file then each get their own TOC slot. Every class level of the hierarchy has to be there (its dead vtable store still uses up a register), and the instance pointer and the create function must be of the class's type and cast at the call. Open in the same way: 00c897d8 (40 %: a three-column matrix copy, all loads first), 00dfea98 (the first vtable address sits in r26, ours in r0), 00deaac8 00d747c0 00fc569c 00f259b4 00d862f4 (const pointers read at run time).
  - **Container destructors in one go**: `docs/research/fern_wip/ehd.py ADDR...` reads the offsets, element sizes and shared element types from the listing and writes the file; 8 of 8 matched (00c823bc 00c828c8 00c82b7c 00c82f68 00c83538 00c83b94 00c83e30 00c841fc).
  - Pointer-typed member instead of `u32` in a null test changes the branch prediction (00d114a8).
  - `T& r = d[n]; n++; return r;` is the right expandOne (00edebf0).
  - Member-wise `operator=` that loads everything into locals and then stores gives the batched `lwz`/`stw` copies (00ef67e8, 00ee32a0).
  - `__asm__("" : "+r"(v))` after a computation stops GCC from sinking it (00d8dd30).
  - Shape collection containers: multiple inheritance (`struct Sc : Shape, Container`, both with a vtable) gives the second `this` (00d7ddc0).
  - A loop with the action inside (`for ... if (match) { ...; return; }`) and event and result in one local struct (00e6cac0).
  - `x += a; x += b + c; x += d;`: separate statements decide how the sums associate (00f8c630).
  - `swp.py` with `WALK=1` (annealing over small source changes, 60 s per function) on drafts within about 10 lines solves roughly one in five; it can change a prototype so that the definition loses its asm name, so make both identical before queueing.
  - a member vector used through one const& with 3+ uses keeps its own address (addi; lvx 0): 00ff1ca0. long loop counter (distinct 32-bit type) keeps the doloop guard (li 1; mtctr; b): 00e61ed8. n++ under if (a==b) gives the branch-free add: 00e67418.
  - vsldoi vA,vB,vB,0 is this compiler's vector register move, not a vec_sld in the source (00d8b37c, 00d93b88).
  - 00d8b37c (AABB of two transformed points): the transform is copied through references to the target's rows (all four loads, then four stores), the points are transformed in a counted-down loop (unrolled late, so its stores to the local array stay), rows are taken as const& before the loop, and the two results go through one multi-use reference each. The order in which vec_madd's arguments are evaluated shows: name the splat first (00d93b88).
  - vec_ld(0,&x) and a plain vector load of the same address are not merged at tree level: use it where the target loads one vector twice (00f03e80).
  - a global read through a non-const extern (constants table) is ordered after stores: a 60-line diff collapsed to 6 by dropping const (00fe5938).
  - a value read through a const& several times (cse'd later) shifts live lengths by an instruction and settles the register order: use it when only colours differ after the schedule is right (00fe5938).
  - matrix columns reached through a `col(i)` accessor (`return (&a)[i]`) plus methods on the vector (`setRotatedDir`, `setCross` taking const&) give the zero-extended shared column pointers (00decc38).
  - the cross product is a method reading its operands afresh each time: `void sc(const V& a, const V& b) { q = vec_nmsub(perm(a.q,a.q,pb), perm(b.q,b.q,pa), vec_madd(perm(a.q,a.q,pa), perm(b.q,b.q,pb), ZERO())); }` (00decc38); rewriting inline helpers on V4 values as methods on a vector struct fixes operand order and colours.
  - pm.py: a vector struct whose methods (sub, add, crs, dot3, eq3 ...) read operands through const& gives most vector functions almost at first try (00c894f0 8 lines, first draft).
  - vector masks (sign mask, permute patterns, select masks) are literal constants in the source (`const U4 z = {0x80000000,...}` in an inline function), not extern globals: both load through the TOC, but the literal takes the right register and place (00c8a870 16 lines -> 0). lit.py converts a draft.
  - cross product in Havok inline: `const V4 X = vec_madd(perm(a,pa), perm(b,pb), 0); q = vec_nmsub(perm(a,pb), perm(b,pa), X);` with X named and nothing else (00c894f0); crv.py tries every naming.
  - `x == 0.0f` / `x < 0.0f` in the source gives the integer-0-stored-then-loaded zero (stw 0; lfs) in these files, no union needed (00d9fc18).
  - element address registers swapped (index in r0 vs r9, base+index into the base register): write the access as a pointer stepped to the element, `T* p = m_d; p += i; T& e = *p;` (00f819d0). ixp.py tries it at every subscript.
  - a mask table is a struct with the array inside (`struct Tb { U4 v[16]; }; extern const Tb t;` then t.v[14]) or an array: they place the index constant differently (00cc0ca4).
  - transpose of a matrix is a method `M3::tr(const M3& m)` writing through this->a, col(1), col(2) and reading m, m.b, m.c (00cc0ca4, 23 -> 0): write set-functions as methods of the target object, not on a local.
  - 4-float set: `inline void setf(float x, float y, float z, float w = 0.0f) { UF u; u.f[0] = x; … u.i[3] = 0; q = u.q; }` called as o.setf(a.at(i), c1.at(i), c2.at(i)) (00cc0904, 65 -> 6). By-value float params fix the load order.
  - hidden-return vector written through the zero-extended pointer (zx r9,r3 used for the store and copied back to r3): `SR r; vec_st(x, 0, &r.v); return r;` (00cc0904).
  - the 0.5 vector (g_0120e230) is a NON-const extern global (`extern V4 half;`): reloaded after every store (00d86e08); the masks are literals. Centre and half extents of a box are methods of the box writing to a W& (`r.q = vec_madd(half, vec_add(a.q, b.q), 0)`).
  - rewriting an old draft in the pm.py method style (const& operands, col(i)) is worth more than any variant search: 00d8e9e8 47 -> 0 at the first run, 00cc09dc 31 -> 0, 00f819d0 86 -> 0, 00d86e08 60 -> 0.
  - array pushBack of floats: `int k = n; d[k] = t; n = k + 1;` (size stored after the element; 00e58398). First matrix column read directly (a.r.a), the others through a reference (x.col(1)) (00da05d0).
  - nibble fields: `const u8 x = b & 15, y = b >> 4;` (u8 locals) gives rldicl ..,60,60; the 0.5 vector is const there (hfx.py tries the kinds). dot4 of a quaternion: e = d + sld(d,8); e + sld(e,4); dot3: e + sld(d,4).
  - **vector constants with an address (0.5, 1.0) are plain arrays read through a cast**: `extern const float hf_[4]; … (*(const W*)hf_)` (or u32[4]): it changes when they are reloaded and the vector registers (00d802f0 10 -> 0). A direct `extern const V4` is treated differently.
  - the kind of a vector constant differs per file (extern const V4 / extern V4 / float array through a cast / literal from an inline / static const) and moves loads and registers a lot: 00ded3d8 144 -> 0 with both as `extern const V4`. vck.py tries every combination; run it on each vector draft before anything else.
  - only stack slots differ: write one of the inlined helpers out in place (its block level decides the slot order) (00fd1408, 94 -> 0; const W copies of the two operands before, lerp as a function for one branch and written out in the other). rsd.py: random start + coordinate descent over lists of alternatives.
  - **fabs is the intrinsic/inline asm** (`__asm__("fabs %0,%1" : "=f"(y) : "f"(x))`; the double form adds frsp): then each absolute value is computed at once and not sunk into the branches (00e58728 17 -> 1). Try it wherever fabs sits before its branch.
  - after a vector draft is down to an add operand or a register, run crf.py: `isq(const V4& l)` closed 00e58728.
  - the original isq (inverse square root) is probably `const V4 z = ZERO(); r = rsqrte(l); rr = madd(r,r,z); h = madd(r,half,z); e = madd(nmsub(l,rr,one),h,r); return sel(e, z, cmpeq(z,l));` with every step named (00d928d8 12 -> 0). isv.py tries the forms.
  - complete unrolling: 3 repeated blocks over cols 0..2 can be `for (i<3)` (−O3 peels small constant loops wholly); first copy has other registers (00fd7ed0 19 -> 0). hkBool = struct{char b; ctor(int)}, `r.b = r.b && t.b`.
  - jacobian builders (00ff17ac 0): results are written with `o.a.q = xa.q` (no W operator= on the member) so the member keeps the base register + index; rt/crs into locals xa/ca, helper takes bodies by reference. r1.py.
  - hash insert with a string key (00fce0c8, 3 wrong + one more register -> 0): the key is an INTEGER parameter (u32) in the map, hashed by address arithmetic on it and stored as u32; only strcmp's argument is a cast (const char*)key, and that cast is the extra 'mr' outside the loop. An extra copy of a parameter = a conversion between integer and pointer hoisted by LIM.
  - 00fe06b8: `-fno-tree-dominator-opts` gives 91 %, sixteen empty asm statements between the table lookup and the call leave 14 lines: the original loop holds about 14 more RTL instructions that vanish later, and something there stops jump threading. Not: argument casts, storage arrays with references, an accessor class for the second result pointer, function pointer in a variable, a call per branch.
  - **`operator[](int)` instead of `o.d[w]` with a `u8 w`** (00f55630): the `(int)w` of the inline operator is shared with the loop test and fixes the operand order of the compare.
  - **`int w` against a `u32` count** (00f563d8, 0/2 left: `li r10,0; li r26,0` the other way round): `(u32)w != (u32)n` makes PRE keep the cast as a second loop variable (`mr r10,r26` at the end of the loop), which also stops ivopts from strength-reducing `o[w]`.
  - `lwzu r9,64(r29)` for a second use of `in.m_64`: a small pointer struct with `operator->` (address of the member kept) (00dbd414, sister of 00dbd188: GM -> GN -> GS with the floats in GS; in the swapped case the caller sets the floats after `new GM`).
  - **fabs as inline asm swept over all 18 open drafts that use it: 6 matches** (00da0088 00ef6988 00c8c034 00f53560 00c8af54 00c894f0; 00cc0700 68 -> 78 %, 00f5c728 80 -> 94 %). The builtin lets the scheduler move the constant load after the subtraction; the asm does not. `fsw.py`.
  - **`operator[](int)` on the array wrapper instead of `.d[i]`** with a `u8` loop variable compared without a cast: 00f59718, 00f55630.
  - A scan of all saved drafts found three that had matched long ago and were never queued: 00d83a18 00e794bc 00cca938 (`scan.py`).
  - **Pointer parameter handed on in a loop** (00dd5068): `mr r27,r4` in front of the loop, where ours has `clrldi r27,r4,32`, is a cast between pointer and integer at the call (`fn(i, (u32)&s, ..)` with a `u32` callee parameter, or the reverse). A parameter handed on in straight-line code with no `clrldi` at all is 64 bits wide or a one-word struct by value (00ddb4b0). Test file with all sixteen type pairs: pointer, reference, u32, int, long and enum all extend.
  - isFixed() as an inline function (static inline bool fx(int x){return x==5;}) puts the body on the fallthrough path (plain bne to the exit): 00e86520, 00df5210; an open-coded == 5 is predicted false.
  - a struct aligned(16) with a non-POD member set (own constructor) is copied by its size without the tail padding (36 of 48 bytes: lvx, lvx, lwz): 00e3b438.
  - Template container destructors with EH (00c83b94, 00c828c8, plain -O2): the base destructor must be defined in the same file (tail call, no nop), and the element types decide the schedule: the pointer stores of two neighbouring containers are only ordered when both have the same element type (type-based aliasing), so give each container its own element struct.- `back()` (and any repeated use of a member array) through `Ar<T>& v = m_56;` gives `addi r11,r3,56; lwz 4(r11)`; direct member access folds the offsets (00f40a7c, 00e5d8c8).
  - An index that is only needed in the loop but summed after it (`b += t`): `w[b++]` in the loop puts the sum right behind the inner loop (00d820e0).
  - A recursive member function inlined into itself several times (00d13dc0, four copies): it has to be declared `inline __attribute__((used))`; without `inline` GCC keeps the plain recursive call.
  - `const V2_& q = l; p.a = q.a; p.b = q.b;` (copy through a base-class reference) gives the second copy of the parameter (00d7f3c0).
  - Agent registration records (12 callback pointers and 3 flags on the stack; 00e8750c, 01015438): the order of the member assignments decides the last few stores. The pointers keep one order (0,11,10,2,3,4,5,1); a random search over where the zeros and flags go finds it in under 1,500 tries.
  - A parameter whose class derives from the callee's parameter type gives a second zero-extended copy (01015530).
  - `bl f; lhz r0,8(r3)` without `clrldi r3,r3,32` in between: the callee's parameter is `u32` (not `u8`), the result is kept as `const void*` and read by byte arithmetic with `(short)*(const u16*)((const char*)t + 8)` (00c92df8, like 00cbaa20).
  - A `bl` without a `nop` behind it goes to a function of the same file: 00c93e80 calls 00c92df8 that way, so both are in hk3_00c92df8.cpp. The first is a `noinline` wrapper around an `always_inline` body that the second inlines too.
  - `k = last ? 0 : k->m_4;` at the end of `while (k)` gives `bne exit` and then `bne+ loop` (00c93e80); a `break` gives the second branch without the hint.
  - 00c93b20 (default value of a class member): `if ((hkBool)list) if (list[k] >= 0) {` (the pointer converted to hkBool, nested instead of `&&`), `if (size <= 64) { ...; return OK; } return FAIL;`, and the array index and the size table read as in 00c92df8.
  - Inline assert with a text stream (00d40198): the check is its own inline member that every accessor calls (`np()`, `pl(i)`), so the same line number appears in each copy.
  - **Inline assert functions** (00c97770 00c97b60 00c90a00): the check, its message object and `g_err_01558b94->message(3, id, buf, file, line)` sit in the function itself; 40 or so more are open.
  - **Pool allocator**: `MMx* m = tls_00bdd1b0_0.f_0; FL* q = &m->f[5]; ND* p = q->h; if (p) { q->n--; q->h = p->nx; } else p = (ND*)fn_00c8e418(m, 5, 20); return p;`.
  - **Critical-section list initialiser** (00ca973c): `include/wkc2_lock.h`, attributes set before the node links, and `-fno-section-anchors`.
  - Point velocity with the point by value and the first cross operand by reference (00e50fb8); id test in an inline `bool` member (00e370d0); values loaded up front as `const u8` and the shift done in each ternary arm (00e0a400); byte swap through a union of `u32` and `u8[4]` (00f93178).
  - `mr r31,r4; mr r27,r4` for one parameter: the second use goes through a pointer of another type (00de6380).
  - Transposed-matrix products read columns 1 and 2 through `col(i)`, and a column vector passed twice goes through a `const V4` copy first (00f00e70).
  - **Element pointers** (`addi r9,r6,20; clrldi r9,r9,32; ... stfs f0,0(r9)`): reads and writes of `m.col(1)(1)` keep the unfolded address when the pointer is used twice (`d(1, 1) *= s(1)`) or is volatile; 25 open functions at 0xa1ff20 and above have it (`zs.py`), 00e55438 solved.
  - A tail that is duplicated for the second of two objects is an unrolled `for (i = 0; i < 2; i++) { ...; c = &q; }` over a member array (00e55438).
  - identical bodies per axis whose compares come out with mixed operand order (`fcmpu e,best; ble` next to `fcmpu best,e; bge`): the source is a loop over 3 that GCC peeled completely, not three copies (00feb9a0)
  - a stack object reached through a pointer register (`addi r11,r1,176` then `r11`-relative stores): a char buffer cast to the type, passed by reference to an inline setter (00d8946c)
  - quicksort whose swap goes through references, comparator taking `const float&`; a `cmpwi` on a u16 type field = an enum with a negative enumerator (00ef7438 and neighbours)
  - transform copied to the stack once per body and reloaded for each vertex: `t.c0 = s->c0` member by member, and the vertices reached through a local `W* w = q` (00db7650)
  - a vector argument with its own pointer register (`addi r29,r29,368` then `lvx r0,r29`): the inlined matrix product reads `w.q` three times (once per splat), not once into a local; the order r0, r2, r1 of the transposed rows picks the registers of the two masks (00ee09b0)
  - a function returning a 16-byte struct whose hidden result pointer is zero-extended at entry (`clrldi r27,r3,32` first, `mr r3,r27` at the end) returns plain data: a copy constructor on the type moves that `clrldi` to the first use and puts the call's temporary in the lowest stack slot (00d891b0)
  - **matrix elements behind their own pointer** (`addi r9,r5,20; clrldi r9,r9,32; lfs 0(r9)`, about 60 functions): the matrix has named columns `Vc a, b, c` and `Vc& g(int i) { return (&a)[i]; }`, with `float& operator()(int r, int k) { return g(k)(r); }`; an array `Vc c[3]` folds the address into one offset. Solved transposes, inertia shifts and the whole 4x4 matrix file 00fce688-00fd0250
  - 4x4 inverse 00fcef54: factors a0..a5/b0..b5, `UF u; u.f[0] = 1.0f / det; const V4 q = u.q;` before the epsilon test and the splat inside the final scale inline; negated first terms written `-m(1,0) * b5 + ...`. Users of the inlined inverse need its temporary declared at the top of the inline (equal-sized stack slots follow declaration order; the compiler's sort is stable, checked again)
  - copy that interleaves loads and stores with raw source offsets: `o.a.q = a.g(0).q; o.b.q = a.g(1).q; ...` (00fcfdb8); row and column arrays: `d += 4; p += 4;` written out four times (00fce734 00fce9b4 00fcea50 00fcec58)
  - a loop whose copy with a flag set is not unrolled while the other is: one loop with the flag test inside (unswitched), 00feb578
  - **nearest matched sibling**: compare instruction tokens of every open function with every matched one (nsib.py, 7 s for the whole range), copy the sibling's source under the new address and score it (sc.sh). 00e512d0, 00fd1b28, 00fd11b8, 00d81e54, 00de1270 and 00e22490 matched within a few edits each; the 582 pairs are not used up
  - **pointer kept in a 32-bit register** (`lwz rX; clrldi rY,rX,32` plus `mr` copies of the raw value): a pointer wrapped in a union, `struct Pd { union { T* v; u32 u; }; };`, as a field or local; in list walks `const Pd<At> o = q; n = o.v->h; q = o.v->n;` (00e3b220 00e55248)
  - the number of declarations in front decides the operand order of long `or` chains; pads.py sweeps 1,000 counts in 15 s and shows `EXACT 796` for 00f2cb08
  - byte swaps through `inline sw1(u8& a, u8& b)` on a `u8* p` (00f9bbb8 00f9bb70); `extsw` before a size argument: the callee takes `int`, and an inline `dt<T>(T* p, int n)` keeps the product from being folded (00fcdf14 00fcdf68)
  - vector sums: write the statement that finishes later first (`z.add(z, rr); x.add(x, y);`) when two `vaddfp` are swapped (00d81e54 00de1270)
  - open and why: 00ca0ad0 00ca0d50 00ca1db8 (inlined generic archive writer with the switch on the element size, od 0, three registers rotate); 00e7281c 00e729c8 00e73644 00e7348c (constraint kit, load of the old size scheduled later); 00ef67e8 (operands of one compare); 00f2d330 (same body as 00f2cb08, register of the loop variable)
  - **grid of equal sources** (prod.py + a small generator: every combination of loop form, declaration order, helper signature and return type, 200 to 4,000 variants at 40 a second): solved what single edits and walks had not: 00ef67e8 (`const void* q = c->bd(); if (q == b)`), 00f7d490 (members through `o[i]`/`a[i]` instead of references), 00c9cf20, 00c9cb48 (`while (true) { n = read(); if (n == 0) return; }` instead of a comma condition)
  - **0 to 60 empty classes in front** (`struct stub_Ck { virtual ~stub_Ck(); }; stub_Ck::~stub_Ck() {}`) change the order of spilled constants' stack slots (00d1c410, 43 of them; nothing else moved it)
  - float loads that differ in kind (`lfs` against `lfd`): read the constant first. 00c9c6c0 and 00c9d288 return -1.0 on failure, not 0
  - serialisation area: the string map's constructor takes an empty struct by value (`struct Em {}; Sm(Em t = Em())`: stray `mr r4,rX` before the call; 00d15d30 00d15fa0 00d173d8 00d174d8 00d164bc); name/value tables walked by index give `addi rN,rP,8` + `mr` (00d173d8 00cf8550); a constructor inlined one level down (`struct Dw { Ax a; Pm m; int k; Dw() : k(-1) {} }; struct Dv : Dw { Dv(); };`) stores the first member through `clrldi r9,r3,32` (00d16914 00d171f0)
  - **`strlen` (00bc8710) is `__attribute__((pure))`**: a length read before the call stays live across it, or is read after it, as in the original (00c87e9c 00c87c1c). hkString's concatenations are one shape: `const int l = len(); const int k = strlen(s); setSize(l + k + 1); memcpy(d + l, s, k + 1);`
  - two copies of `this` (`mr r30,r4; mr r28,r4`): some of the steps are inline helpers taking the member array by reference (00c87aa0: allocation, memcpy and the final constructor, not the loop); a 31-variant grid over which steps are helpers finds it
  - a loop pointer over a `char` buffer declared `char* p` and not `const char* p` starts from its own copy instead of sharing the buffer's address (00cda390, 4 operations)
  - hkString family (00c86da8 00c87920 00c87aa0 00c87c1c 00c87e9c 00c87f80 00c88b88): `strstr` (00bc9350) is *not* pure, `strlen` is; find-all is `while (p) { found = true; r.pushBack(p - h); p = all ? strstr(p + k, n) : 0; }` with `d[n++] = x` in pushBack; 00c88f90 (returning form) is one operand order away (`add r9,r9,r0`), the same helper matches in 00c88b88
  - a file whose loop labels need padding nops can depend on its start address modulo 16: 00ca74d8 matches only behind 00ca6398 in the same file (the original's order); `always_inline` keeps the callee inlined
  - the first `const u8* q = p` copy is not there: 00ca6398 steps the `const void*` parameter itself and has `int& left = n`
  - socket listen (00ca59ec): the address goes through a cast to the generic address struct, which turns the pointer's zero extension into `rlwinm …,0,0,29`
  - explicit double call copies from `m.in(n ? n : c->nm(), c)` (00cee780); function-scope unions named (00dae020); hkArray growth `e1() = x` against `d[n++] = x` decide store order
  - guard clauses in the base start-up (00c9a080): two parameter checks written *nested* (`if (a) { init(a); if (b) {…} else {…} } else {…}`) and in sequence give the same operations with another register for the first parameter
  - which side a `cmpw` puts first after inlining follows the temporaries' creation order: flag tests through an accessor (`bool fl(int m) const { return (flags & m) != 0; }`) and `if (a < r) a = r` fixed the last comparison of the recursive 00c95d40 (hkClassMember::getAlignment, `inline` keyword needed so it is inlined into itself twice)
  - the base library's own files match quickly from the known Havok API once the String helpers are right: 00c951a8 (type from name) 00c994e0 (singletons) 00c9a080 (init) 00c99bd0 (quit) 00ca5d00 (accept) 00c889d8 (printf)
  - hkBool returned by value: without a user copy constructor the result lives in a stack temporary *behind* the strings, with one it is a named slot in front of them (00c9b378: 0 registers but all slots)
  - an inlined "reserve if too small" that tests the raw member (`(a.c & 0x3fffffff) < k`) and passes `&a` keeps `this` in its own register; through `cap()` members it shares one (00c9b378, 00c889d8)
  - a string-returning helper pattern for the archive writer (00c9f2d8), its siblings 00ca0ad0 00ca0d50 00ca1db8 solved by the loop form `int i = 0; for (; i < h; i++)` with `const int q = k; memcpy(b, cur, q)`
  - parked: 00c96180 (two registers in the first of two inlined copies of 00c951a8), 00ca7688 (order of the last stores), 00c867d0, 00c88f90 (one operand order), 00c88058 (draft, 161)
  - hkPadSpu copies as two 8-byte loads and stores when the padding is `char pad[12]` behind the pointer in an aligned(16) struct with a constructor from T; with u32 padding or none GCC copies the word only (00cc2fe8)
  - two identical constructors next to each other are GCC's C2 and C1 copies of one source constructor: write it once, map both (00ca48ec/00ca49cc, 00cd8284/00cd8324)
  - parked: 00cc0244/00cc0df0 (matrix inverse, one scheduling slot), 00ca48ec/00ca49cc (stdio reader constructors, order of the stores), 00ca9c70/00caa088 (stream player constructors; the TLS address inside the loop is not hoisted in the original)
  - a recursive function whose first levels are unrolled into itself is just `inline` (with `__attribute__((used))`): 00cd9638, 0x3c8 bytes from one line
  - the depth of recursive inlining follows the size of the body before dead code goes: the tree destructor 00cca510 needs `setSize(0)` with its reserve branch in the array destructor to stop at three levels. od.sh shows `lwz X(r2)` for a spilled TLS address where the linker writes addis: not a difference, try.py knows
  - walkers over class members (00cdeba0 and family): `switch` on an enum without negative values gives cmplwi/cmpwi as the original; an `int` or `u8` switch adds a second compare; the array loop is `for (int j = n - 1; j >= 0; j--)` with `q += size()` last
  - prod.py/od.sh ignore the `nop` after a call: a function that is inlined into its own neighbours and called without `nop` is `static inline` (00cde9a0 in 00cdeba0); always finish with try.py
  - a loop whose set-up runs before its first test (`bge loop; b out`) is `lx: if (j >= 0) { ...; goto lx; }`, not a `for` (00cdc0b0, case 27)
  - a counting loop with `if (!x) continue;` instead of `if (x) { ... }` lays the unrolled bodies out of line (00ccd518)
  - `(int)find(k) <= hm` with a u32-returning find keeps the compare operands in call-first order (00cf8840)
  - two structs with the same layout but different types matter: GCC reorders a load of `v.c` over a store to `q.o` when both are fields of the same struct type; if the original keeps store before load, the types differ (00ceee98)
  - `add rD,offset,base` (base second) in an element loop means the base is an integer (u32), not a pointer; that also moves scratch registers elsewhere (00ceee98)
  - in a switch of inlined loops the order of the `case`s changes spill slots and registers though the block layout stays the same: try the permutations (00cde2c8: case 28 first)
  - the depth of a recursive inline also counts code that folds away later: the size-to-row chain of the thread-memory allocator (`n <= 16 ? 1 : ...`) lowers it by one level (00f2df68)
  - a loop where cheap invariants (`li r,0`, the low half of a TLS address) stay inside: the source has a basic asm (`__asm__("")`, a separator macro) in the body, which turns the old loop optimiser's moves off. Try it wherever ours hoists and the original does not (00ca9c70, 00caa088, 00f2df68)
  - the same thread-local declared twice under two C++ names is two symbols to CSE/PRE: use one declaration (00f2b9e0)
  - destructor triplets: GCC emits D2, D1, D0 in this order; one source file gives all three (00f2b518/00f2b768/00f2b9e0)
  - self-recursive walker: write each inlined level as its own static inline, so each level can have its own loop form; __builtin_expect only on the real call (00cbae38)
  - register swap with equal ops: hoist the declaration of a later local (`int a;` before `int k = ..`), pseudo numbers break ties in the allocator (00d046cc); sweep = dcl.py
  - plain recursion with (Nd*, int, float) argument order gives the 9 inlined levels of 00cc4ca8 at once: try the straight source before any grid
  - a base index used after a loop: `pd(k++)` in the first use plus a `const int m = a + b` for the loop keeps the copy (00cc43a0)
  - integer addressing of an array element, `*(T**)((u32)i * 4 + (u32)a.data)`, fixes the operand order of the add in virtual destructors that walk a list (00f2b518)
  - a `void*` element type (`(Array<void*>&)m`) removes a second copy of the pushed pointer (00f2b2a0, still open)
  - `cmpwi` on a u16 = enum with a negative enumerator; accessor object of 8 vs 4 bytes is read from the frame layout (00cde2c8); an untyped parameter with a cast at the use removes a hoisted extension (00cf8c90)
  - two range tests that GCC should have folded into one, then a block laid out of line: `hkBool(t == 5) || hkBool(t == 4)`, two hkBool getters joined, not a plain `||` (00f05c08)
  - sret temporaries of a small bool class numbered in the wrong order: give the class NO user copy constructor (00ee1f48)
  - quicksort with a callback (00ee1f48, 00ee2568): five levels written out, `const int e = h` per level fixes compare order, and naming `&p[j]` in one level fixes its registers
  - a tie between two registers can hang on the hash of a constant-pool label, so on how many functions with constants stand earlier in the file: `stub_` functions placed ahead settle it (00e30ce8, four of them; both constructor copies then agree)
  - a second base's vtable pointer stored through `this+12` that later code reuses: write the inlined member out in the constructor (00e20e98)
  - `const int k = f(..)` before a virtual call whose arguments use it, or GCC loads the vtable first (00e08aa8, 00e70620)
  - a copy loop put in its own inline function fixes `add r,base,index` order (00f4a8c0); member order in a zeroing constructor is `f0..f7, g` with the owner's fields after (00f4a8c0)
  - clearing loop `if (n) { U4* e = p + n; do *(p++) = 0; while (p != e); }` (00fcbdf8)
  - a range test written against the source array (`if (p.b >= B->n)` before the assignment) changes SSA numbering and so the operand order of a later compare (00f71ec0); a class derived from the element type with only padding settled an address form (00d79500); `((T32*)d)->e[i][j]` keeps the whole index recomputed (00d79500)
  - the parameter taken as `u32 b_` with `const Bd& b = *(const Bd*)b_` gives the later register to the return slot (00fdeae8); a stack object of 17 to 32 bytes shifts the 16-aligned one next to it (00e6c9c0)
  - Landing of 06:06 UTC: an inline int test function keeps the `==` branch first (00e655ec); Havok's float maximum is the literal `3.40282e+38f`; temporaries as arrays declared at the top of the function fix the slot order (00dd4f08); a one-past-the-end return needs `(T*)((u32)&k + 32)` (01014678); a dispatcher call goes through an inline returning a function pointer (00da51e8); an array reference before or after the container call moves the reload (00da8920); hkBool with and without a copy constructor are different classes to GCC, try both; the bitfield's following word is `((const u32*)&b)[q + b.o + 1]` (00ddb038); `expandBy` as `const int o = n; n += k; return d + o;` with the result in a local (00cc3f28).
  - `s[i]` through a reference declared before the clone's own reference gives base + offset for one array and offset + base for the other (00d16af8).
  - Eight or seven explicit inline levels reproduce GCC's recursive inlining of the sort exactly (`lvd.py` rewrites one level at a time).
  - A struct made of several 16-byte sub-structs with more than a few fields (`struct K { u8 y[16]; }`) copies with one `ld` pair each; one 96-byte struct goes through memcpy, u32 fields through `lwz`. The hkpCollisionInput copy is two of them, then one with the tolerance first, then three (00ef7c78)
  - An array member in a stack object (`u32 k[2]`) stops GCC tracking its fields one by one, so the base class's vtable store survives to RTL and its address stays in a register until the destructor (00df19e8)
  - Three inline class levels between the shape base and the sphere, each with an empty virtual destructor, give the last block the register it needs (00df19e8)
  - **Inline function called with a derived object where it takes the base class**: the upcast makes a second, zero-extended copy of the pointer (callee uses it, caller keeps the raw one). `if (!out.isEmpty())` instead of `!=` moves the call out of line; a smart-pointer member (`operator->`) is loaded again after a store to the same object (00e23170)
  - Two zeros in separate registers (`li r24,0` and `li r20,0`): one of the zeroed members is a float (00edf3e0)
  - An inlined `bool pp()` tested by the caller threads jumps into the loop: loop.c then says 'ignored due to multiple entry points' and hoists nothing. Write the early return directly in the loop (00ee4e18)
  - hkLocalArray stack alloc: 'mr r9,r3' kept when the inlined allocator returns void* (al(n) and char* r converted at return) (00ee53b0)
  - hkArray expandOne: `const int k = n; n = k + 1; return d[k];` gives r9 reused for the count (00ee53b0)
  - Smart-pointer field written and read back (`in.f = &d->r[t]; in.q = in.f->q;` with PV::operator=/operator->): keeps the field address as its own pointer (hoisted out of loops) and gives `add r11(base),r11,r9(offset)` (00ee53b0, 00ee5b08, 00ee4e18)
  - z register order in entry-processing functions: `o.rs(); in.f = ..; in.q = in.f->q;` in the caller, only the process call inside `pp(En&,In&,Ou&)` (00ee5b08)
  - hkPointerMap iteration: Iterator is an opaque type (Dy* or u32) cast from the base map's int; outer class wraps the base methods (00edfb88)
  - Argument set-up order (li r5 before mr r3): the callee returns a value (bool) that is ignored; void swaps the two (00edfb88, fn_00cb92e4)
  - sched1 tie rule: an insn that ends a register's life goes first (REG_WEIGHT), then source order; two stores of one zero scheduled apart = one shared pseudo
  - hkpFixedSizePhysicsCommandQueue: relative start pointer (Rp: o = p - this), base ctor (p, cap)
  - arrays after a header: '(T**)(this + 1)' (not a member array) keeps loop pointers raw, no clrldi (00e29a98)
  - a ctor'd value assigned into an element field (e.a = Ac(p, m)) is a function-level temporary: own stack slot, not shared with nested buffers (00d14dec)
  - a loop pair (int i; Ty k) with 'i++; k = (Ty)i;' at the end leaves two counters set to 0 and an mr in the latch (00d78e08); three 512-byte frame slots for four message buffers = one buffer declared in the loop body, one in the inner block
  - implicit operator= of a struct of structs: a member with a base class or tail padding is copied by its as-base size (u16+u8 = lhz+lbz through a pointer); a trivially copied {u16,u8,u8,float} last member goes field by field off the outer pointer; vectors copy load/store by pair with `const V4 z = o.q; q = z;` (00f02d88)
  - a priority byte read before `new` = `const u8 pr = c->pr;` first; a result pointer declared before the switch gives `mr r24,r11` (00f02d88)
  - `d[n++] = t` in a pushBack, not `d[n] = t; n++` (00e2ace0, 00cc5fe0: 5 KB of one-line pushes at the first try)
  - a field written and read back at once (`pa = c; mo = pa->mo;`) as a setter drops a clrldi (00e7abb0, not exact yet)
  - array insert: `const int e = i + 1;` before the reserve keeps both index shifts (00e81728)
  - three `if (flag)` in a row that the original tests one by one: something the tree passes cannot see through stands between them; a float field assigned to itself does it (00d780b8). `a.en = a.e = 0` (bool field first) shares one zero
  - a switch on a byte through an enum whose range is 0..255 (`enum CB { b0, b255 = 255 }; const CB m = (CB)(int)e->cm;`) drops an `extsb` (00e81f58)
  - setIdentity through a member getter `T& gc(int i) { return (&a)[i]; }` called per use, not a local pointer (00ded5d0, 00ded964)
  - frame slots show scopes: r shares the first error buffer only when it is declared in a block after both error tests (`Vv p, q; E1 E2 { Qt r; { Mo* m[3]; ... } }`, 00f42038); a class element pointer `T* const q_ = &arr.expandOne(); T& q = *q_` swaps two registers (00f2a4f0)
  - found flag plus break in nested search loops (bool fd; ... { fd = true; break; } } if (fd) return OK;): keeps the exit code inside the loop region: dtors hoisted, success laid out before failure (00f41398)
  - a found flag also in the inner loop condition (j < n && rs != OK) and "if (rs != OK) sd = ot;" at the end: fixes loop region, compare order and spill slot order (00f41398)
  - byte offsets from an integer copy of the pointer (u32 q = (u32)e; f((void*)(q + 4))) keep addi+clrldi instead of folding into the load (00f426c0)
  - u16& q = v[j]; f(&q); in a loop keeps v computed before the guard, v++ sinks it (00f426c0)
  - count computed before the array address (const int k = nv(); then v = vt()) swaps r0/r9 roles around an inlined loop (00f426c0)
  - when only one commutative add is flipped, a small unrelated change later in the same function (extra temporary, inline call) shifts GCC's numbering and flips it (00f426c0)
  - const Pi& c = i; alias of a parameter gives an extra register copy (00e81728); const u16 pp = i.p32; early (00d780b8); getter s.nb() in loop conditions keeps a separate parameter copy (00e83010)
  - order of equal-size locals in the frame depends on where the other locals are declared (00f41398); e ^ a ^ b is left to right; a switch operand through a getter drops the extsb (00f426c0)
  - same inlined switch in two callers but its case blocks in another order: permute the source order of the cases (00f431c0)
  - ivopts gives a separate pointer to an address only when it is used as memory twice (load and store) through a plain pointer; array-member addresses (&e[j].b[1]) stay offsets of the first pointer (00f43d50)
  - register ties (same truncated priority) go to the lower pseudo number: a named reference (Ar<Su*>& T = tr.t) moves an address after the other locals (00f43d50); prio.py computes the priorities
  - splitting an inlined loop into its natural inline helpers (init(track, index&, sub&) and one per sector) changes the pseudo numbers and with them register ties (00f43d50)
  - address computed as an integer ((Bg*)((u32)b + 16))->in((void*)((u32)b + 32), n): the pseudo loses its pointer class and may take r0 (00e29a98)

- **Heron, short unwritten game functions in batches (2026-12-29, evening).** Exact now: 003629ec 0044e89c 0057b4a8
  006784e0 007feda8 00933e88 00063cc0 004d7720 008bee28 00173984 0045a310 0081b0c4 0034ec3c 0034d794 00509a2c 008ae26c
  008fb0bc 00405b20 00240a00 003cdb50 00036b00 008e14bc 00820bfc 003e7cec 003c2614 00696218 0019fd48 00360a88 00393a74 0057a40c 002fad74
003c6bb0 00389d1c 00360558 003359d4 00149114 00497328 003eaf54 /
  003a8c94 0015ab1c 00433464 00286024 005a3084 00082bdc 00905a58 0001c420 / 00142d6c 0056146c
  002ee7d8 0031d988 00328b7c.
  What solved them:
- **Pooled cache, `clear_used()`**: about 25 open functions inline the routine of the matched
  `src/game/pair_002000c0.cpp`; as a template over the value type (`Cache<V, K>`, V copied by assignment,
  `reset()` = key, value, next, at) 0031d988 and 00328b7c matched at the first try. Open with the same body:
  005191f8 0031cff0 00228078 00234edc 0027274c 001cf23c 000565ac 00056938 00056210 00055e18 00327430 001d4708 003f10d4
  0005a80c 0005b648 0005af24 00053790 0026b458 001d690c 00511b98 003c072c 001b3d7c 001d9250 001f6c24 0019443c.
  Sign: `rlwinm r5,r5,1,15,30` before a memset. Toolkit and all open drafts: branch
  `claude/relaxed-gauss-xskvzs`, `docs/research/heron_wip/README.md`.
  003a8c94 0015ab1c 00433464 00286024 005a3084 00082bdc 00905a58.
  What solved them:
- A sweep that marks each local callee stub `__attribute__((pure))` in turn over all
  open drafts: five exact at once (00433464 00286024 005a3084 00082bdc 00905a58) and
  about 20 much closer (00216af8 58102 -> 10011, 0042a920, 003eb484). `const` adds nothing.
- Comparing a member of pointer type with 0 moves the `if` body out of line; the same
  member as `u32` keeps it in line (005bb5f4).
- `for (u32 i = 0; i != n; i++)` gives the 64-bit counter with `cmpdi` (0015ab1c, 00142d6c).
- `__builtin_memcmp(p + 3, ":", 1)` is the byte test with its own address (0013ad7c).
- A `switch`'s invariant compares reused after the loop: the code after the loop is
  inside it, in the exit test (`for (;;) { if (n <= i) { ...; return } ... }`, 008205f4).
- Flag words: `rlwinm r,r,32-n,1,31; rotlwi r,r,n` clears LSB bit n-1.
- **Pure same-file helpers.** The original compiler sees that a small helper in
  the same file only reads memory and keeps values in registers across its
  calls. A draft that calls a stub must say so: `__attribute__((pure))` on the
  stub's declaration (003eaf54: 104 differing lines to 20 at once, 00288a80:
  118 to 34). Sign: we reload a member after a local call, the original does not.
- **`bool x:1`** in a flag word with `u64` neighbours gives `rldicl r,r,1,63;
  cmpdi cr0`; `u64 x:1` at the top bit gives a sign test (`bge`).
- Save-chunk readers: `u8* y = (u8*)((u32)e + 2);` fixes the order of the two
  cursor copies (003c6bb0, 00389d1c).
- Script arguments that test type 2 before 0 (00360558); a pool passed by value
  to `fn_0002b9a0` and 16-byte structs returned by inline makers (003359d4);
  `return 1` after the if-chain so that "not found" also succeeds (00497328).
- `-fno-ivopts` where every member of a list element is reached from one
  pointer (00495114, open); `-fno-loop-optimize` where multiplications stay in
  the loop (009b213c, 003ba0cc, open).
- Tests of one value in unsorted order (`== 3`, `== 9`, `== 8`) are an inline
  predicate with one `return` per value; `||` sorts or merges them.
- Save-data chunk readers (`int f(T*, u8* buf, u32 size, u8** cur, u32* used)`, about 45 open: 003ba0cc 003e59f8
  003c6bb0 003aa7cc ...): `__builtin_memset`/`__builtin_memcpy`, not the library calls (argument order), and
  `-O2 -fno-tree-sink` when `li -257` comes before the compare. Composite ones (003ba0cc 003ba444 003babe4 0040762c):
  `for (u32 tot = 0; tot < h.len;) { ...; tot += us; }` with `-O2 -fno-loop-optimize -fno-tree-copyrename`.
- `neg; rldicl 1,63` in a loop = `bool g = f(); ok = ok && g;` (0057a40c); `clrldi r3,r3,63` at a return = a `u32`
  function returning a `bool` variable; a flag test followed by a virtual call may be two `if / else if` arms with the
  same body (00393a74); an id list is an aggregate `u32 ids[5] = {...}` (00696218).
  - `rldicl r,r,k,63; cmpwi; bne B; A…; B…`: `switch (s->bit()) { default: { B } case 0: { A } }` with an `int` bit-field
    getter and the **default case first**. An `if` gives `rlwinm` (006784e0).
  - 4-byte ids passed as `struct Id { int v; bool ok() const { return v != -1; } }` by value: plain `cmpwi r4,-1`, no extension.
  - Parameters and fields typed `u32` when the target has no `extsw` before a call; the call result goes in a local first
    when another argument is loaded after the call (007feda8). `u32`/pointer (`clrldi`) or `int` (`extsw`) of each callee's
    parameters is read off the listing (00063cc0).
  - Vector locals declared in reverse (`VC c, b, a;`) give ascending stack slots (00933e88). A zero vector written
    `(vector float){0,0,0,0}` is `vxor` and shared; `vec_splat_u32(0)` is `vspltisw` with copies (004d7720).
  - Values computed only when a loop runs: `if (a != e) { …; do { … } while (++a != e); }` (004d7720).
  - `enum YN { NO, YES }` as return type = `clrldi r3,r3,63`. `int g[][2]` indexed `[i][1]` = offset register `i*8+4`.
  - Script command with many arguments: one statement `T pN = f(&a[N]);` each (0044e89c). A global whose TOC slot is
    followed by `addi rX,r9,4` is defined in the file (0057b4a8).
  - An early `return r;` for the "nothing there" case in place of a wrapping `if` moves that block to the end.
  - The same `rldicl ..,63; cmpwi` with the body far away is a bit getter returning **`u8`** in a plain `if (s->g())` (00173984).
  - A first call that doesn't extend a pointer parameter again doesn't take it as an argument (00173984, 0081b0c4).
  - Chained assignment `f->a = f->b = x` stores right to left; swap the two to swap the stores (008bee28, 008ae26c).
  - `u32 rd(Sv*& a)` that steps the argument pointer inside each arm puts the `addi` where the target has it (0034d794).
  - `stvx` at the last vector first, then 0, 16, ..., with the members around it loaded again = `__builtin_memset` of an element
    (alias set 0), not vector assignments (001a3ee0, near). A copy done with `lfs`/`stfs`/`lvx` member by member = a copy
    constructor written out (0002075c, near).
  - `if (s->b) s->b = 0; else { .. }` and `if (!s->b) { .. } else s->b = 0;` lay their blocks out differently (008e14bc).
  - A 16-bit count kept in a register across a call, though the member is read again after others: the callee is **pure**
    (defined in the same file, so GCC knew). Declare the stub `__attribute__((pure))` (003e7cec).
  - The same type test chain with equal arms (`3`, `9`, `8`) is a chain of `if`s with gotos into shared arms, not a `switch`,
    when the compares come in the target's order and not sorted (003e7cec).
  - `neg; rldicl ..,1,63; cntlzw; srwi 5` = `!(x != k)` through a temporary: `u8 q = st != 4; return q == 0;` (003c2614).
  - Two copies of a big local in two loops, each with its own stack slot: declare both at the top of the function, last one
    first (003d3ed8, near).
  - `xoris r0,r,65535; cmpwi r0,-15535` is just `code == 50001` (008de7fc).
- **Heron, more small game functions (2026-12-29, 19:15 landing).** Exact now: 000c4da0 000df660 000d25e0 004ed66c
  004eda1c 00103438 00118cc4 00308bd4 00301680 0034012c 00340500 002f5c18 004c2a84 003462bc 0098a804 0037a0b8.
  - **Whether a callee returns something decides the order of the arguments** even when the result is dropped. The
    script `tools/research/eh/rv2.py MIN MAX ADDR...` tries `void` and `int` for every callee of a draft; it solved
    004ed66c, 00103438 and part of 00118cc4. Run it on every fresh draft.
  - A date object returned by value with an empty destructor (`struct Dt { u32 a[3]; ~Dt() {} }; Dt fn_0007b9c8(u64);`)
    shares stack slots, and a loop that holds it gets no RTL loop optimisation (no invariants moved out), other loops do.
  - `switch (s->bit()) { case 0: ...; default: ... }` on a bit getter gives `rldicl ..,63; cmpwi` where `if` gives
    `rlwinm` (00681ebc, two registers left).
  - A vector element read as `stvewx vN,r1,rX; lfsx fN,r1,rX` is `vec_extract(v, i)` of `wkc2_ppu.h`; do the arithmetic
    on the splats first where the target has `vspltw ..; vsubfp` (0037a0b8).
  - A vector filled through `float& operator[](int i) { return ((float*)this)[i]; }` keeps the pointer (`addi; clrldi;
    stfs n(rX)`); a union gives `stfs n(r1)`. Two such locals share a slot unless declared at the top of the function.
  - A struct copied by assignment (8,596 bytes, 00509ce8) is a `memcpy` call without `clrldi` on its arguments.
  - `for (i = 0; i != n; i++)` after a null test on `n` avoids the second `ble` (005c9f18).
  - Near: 005c9f18 (registers), 005ceb14 (one `fadds` operand order), 002786f8 (one `mr`), 004b4020, 0060bbdc, 002a4748,
    00546cec, 00992f5c, 008ad134, 00509ce8, 00959648, 008f9120, 0010f794, 000d3a10, 00342a5c.
- **Heron, movie player / monitor lock family (2026-12-29, 18:30 landing).** Exact now: 000e5214 000eb1cc 000eb2a8 000e52f0 000e7be8 000e4b64 000eb5b0 000eb3f0 000e49cc 000e86ec 000e57d0 000eac38 000e5e68 000e5f88 000e2f44 000e7250 000ea6d0 00105de0 00124db8. What solved them:
  - Lock, wait and signal (000e956c 000e9538 000e950c 000e94b0) are inline methods that pass `(u32)this`; so are calls on sub-objects, `((U*)&s->p[off])->m()`. 000e2f44 is only such calls and matched at the first try.
  - Debug prints: `fn_00bc4a20(fmt, (u64)g_name + N, (u32)r, file, line)`. `beq-`/`bne-` in error checks = `__builtin_expect`.
  - `extern const T g` lets GCC move the loads of `g` across stores. Tool: `build/heron/cst.py` (tries it on each extern of a draft; few gains over all drafts).
  - A function-local `static` guard was emulated with a pad global defined in the same file (000eac38).
  - An early `return` on a pointer null test gives `beq` to the shared epilogue; on a u32 it gives `bne` and a copied epilogue.
  - Common error tail: `s->e = x; goto o; ... o: if (s->e < 0 && s->e != -5) {...}`, testing the member, not a local.
  - `if (cond && f()) return;` before a shared tail against `bne`: `if (!cond || !f()) goto g; return; g:` (00105de0).
  - A bitfield is accessed with `ld`/`std` or `lwz`/`stw` depending on the known alignment of the local that holds it.
  - Open: 000ecb54, 000e9090, 000ebaa0, 000e5a54, 000e5438, 000e8310, 000e28e4, 000e798c, 000e6108, 000e2284, 000e0360.
- **Heron, flag words, state handlers and event sends (2026-12-29, 17:00 landing).** Exact now: 001086a8 001079b0
  00105208 00121bc0 00100b38 000f4408 000f6964 000f6a00 000f76cc 000f83f0 009aca4c.
  - **`rlwinm r,r,32-n,1,31; rotlwi r,r,n` is a plain mask: `w &= ~(1 << n)`** on a `u32` (`u8` and `u16` too), and
    `rldicl; rotldi` is the same on a `u64`, for any run of neighbouring bits (`w &= ~(3ull << 29)`). GCC splits an AND
    whose mask wraps round. A one-bit field set to 0 gives the same code, a wider field gives `rldimi` with a zero.
    Drafts with invented bitfields are often a flag word: 385 open functions below 0xa1ff20 have the pair.
  - **A flag word that is read again right after each store is `volatile u32`** with plain masks (`s->w |= 32;
    if (s->w & 8)`). Volatile *bitfields* use byte accesses instead: `lbz; clrlwi 25; stb` next to `lwz; oris` on the
    same word is `volatile u32 a:1; u32 b:1;` (0xf6xxx to 0xf8xxx, the session object with its word at 2012).
  - `rldicl r,r,k,63; cmpwi` on a bit: an `int` getter of a bitfield; from `lbz`: a `u8` getter; with `cmpdi cr0`: `bool`.
  - *State handlers* (0x100xxx to 0x112xxx): `switch (p->h6)`; the order of the cases in the source doesn't matter, the
    order of the stores before `return` does: try all orders of `p->h6 = n; p->f12 = 0; p->k8 = ..`.
  - `VA w = VA();` on a struct that wraps an array zeroes it with `std` at r1 offsets; `memset(&w, 0, sizeof w)` uses `stvx`.
  - *Event sends* (`fn_005b2410`, 37 callers): `struct Arg { const char* n; int l; int k; union { int i; const void* v; };
    A16 x; }` with `l = n ? strlen(n) : 0` and `x` copied from `g_014a54cc`. All structure right, but the target stores
    `l` after the four loads of the copy; ours comes earlier. Not solved: about 40 forms of the copy, constructor and
    member types tried (best 10 lines left, with an `operator=` that copies the last word first).
- **Heron, the network manager's request and state functions (2026-12-29, 15:10 landing).** The callers of
  `fn_000f9420` (0xf9xxx to 0x111xxx) share one set of idioms. Exact now: 000fbe64 000fb8b4 000fc920 000fb5e4 000fbc24
  000fb6c8 00105118 00111aa8 000fe42c 00104558 0010f2f8 001016e4 0010003c 000fc83c 00111400 00106224 0010221c 000ff144
  00108444 and more.
  - *Request:* `Q q; memset(&q, 0, 20); q.t = id;` then the local starter `fn_000faf54(s, &q)`. The argument is stored by
    copying the whole struct. `find(s, id)` returns null when the state isn't running.
  - *Clearing a state* is `__builtin_memset(this, 0, 20)`: the stores come out in the order 16, 0, 4, 8, 12. A byte
    array cleared through a method (`x.cl()` with memset on `this`) gives single `stb`s.
  - *A two-bit flag cleared* with `rldicl r,r,N,2; rotldi` is two neighbouring one-bit fields set to 0, not a two-bit
    field (that gives `rldimi` with a zero). A bit of a u32 at the top of a u64 tested with `rldicl r,r,47,63`: a `u64`
    bitfield read through an `int` getter that masks with `& 1`.
  - *State handlers* are `int f(S* s, P* p)` with a plain `switch (p->h6)`: the odd `cmpwi 1; beq; cmplwi 1; bge` comes
    from the switch itself. Cases that share a body (`case 1: case 3:`) explain a jump into the last case.
  - *Web requests* (`fn_00138ec8`, about 20 functions): `R r = { 34, id, 0, 0 }; P a[] = { { "i_app_id", 5, V() }, ... };`
    with `App* app = g->k144;` before both. Then `p->h6 = n; p->f12 = 0;` in that order.
  - A result set with `li rN,-1` out of line comes from an inline helper with an early return (0012c0b4, 5 left).
- **Heron, sprites, block layout and a small-edit search (2026-12-29, 13:35 landing)**
  - **Solved**: 0068d81c 0068de6c 004c2bd0 (sprite draws of 1.8 to 2.1 KB) 005bd00c 005b4b50 0057ca60 00342028 003894a8 00389918
  - **`tools/research/eh/stx.py ADDR SECONDS`** (new): for a draft that differs only in a few registers or in
    the order of one or two instructions. Tries every small edit (a constant store through `stc_()`,
    swapped neighbours, split declarations, swapped operands) singly, in pairs and in triples, and
    accepts only a full match. Takes seconds; run it before any long search.
  - **Block layout**, what moved a block to the right place:
    - The type of the tested value: `u32 d = ..; if (d == 0) return 0;` keeps the success path inline
      where `char* d` did not.
    - Nested positive `if`s and early `return`s use different copies of a destructor block
      (001308c0: 170 lines of difference became 26 by nesting).
    - `cond ? 1.0f : k` as an inline method called at each use gives the duplicated far blocks (005d1b20).
    - A value both branches need, written in both (`if (on) B; else if (x) A; else B;`), keeps its
      computation before the branch.
  - **A return type `u32` over a `bool` variable** gives `clrldi r3,rN,63` at the exit; `bool` gives `extsw`.
  - **`lfs 16(r9)` with `addi r9,8`** on a table access: the array is in a nested struct. GCC folds the
    16-byte part of a field offset into the index and leaves the rest (0068de6c).
  - **`addi r31,r1,128; stfs 4(r31)`** for a local vector: it is a `vector float` written through
    `(float*)&t`, not a union or a struct of floats (00342028).
  - **A callee with a hidden result pointer** that is then copied: call it as `void f(R*, ..)` with a named local.
  - Float members set to zero (`float k; k = 0`) use a separate `li r0,0` from integer and byte zeros.
  - A local struct filled from a call and then copied into the object sits at an 8-byte slot when it is
    named (`T t = f(); s->t = t;`), at a 16-byte slot when it is not (002ac090).
- **Heron, menu file loaders and predicate methods (2026-12-29, 12:35 landing)**
  - **Solved**: 005f1854 005ee9ec 0068bbb4 008c06f4 00803748 00818578 0051767c 0051b31c 008b04ac 00516b90
    001e69a4 001e7a30 004d0158 00219e44 008e1964 008f3ce4 00011ce4 000fa084 001e7254 001e5df0 001eebcc 00827c3c 00578cf0
  - **Two causes of whole classes of near misses** (search both with `tools/research/eh/bws.py`):
    - **A condition that goes through an inline `bool` method** (`bool on() { return h != -1; }`,
      `bool ready() { return state(h) == 6; }`) is predicted differently from the same comparison
      written in the `if`: the block after it moves to the end of the function. Wrong block order with
      right code = try `static inline bool bw_(bool x) { return x; }` around each condition. A test that
      keeps the shifted bit (`rldicl r0,r0,41,63; cmpwi r0,0`) instead of a mask (`rlwinm r0,r0,0,8,8`)
      is a method returning the bit, or a `switch` over it (`switch (slot()) { case 0: ..; default: ..; }`).
    - **A callee declared `void` that returns a value**: with the result, the call also sets r3 for the
      scheduler, so `mr r3,rX` moves behind the `li r4..r8` when the next call loads r3 or none does
      (00219e44, 008e1964, 008f3ce4: fn_00bc8b00, fn_000c09dc and fn_003838d0 return a value).
  - **File loader shape**: `if (m->state == 1) { Em e; if (fn_00bc8ac0(m->h) == 6) { if (on) { void* p; u32 z, n..; p = 0;
    z = 0; fn_00bc8ad0(m->h, &p, &z); ..find, layout, images, text.. } fn_00bc8a50(m->h); m->h = -1; m->state = 2;
    fn_00bc8b00(m, 2, id, 0, 0, 5); } } return 0;` with `struct Em { ~Em() {} };` (gives the lone `bl _Unwind_Resume`).
    Out pointers are `void*`, not `u32` (else the store conflicts with the load of the handle); state flags `bool`;
    the order of the locals decides the stack slots. Layout sizes are in g_011af778 (12 bytes per menu).
  - **Inline `memset` of a small struct** (`__builtin_memset(p, 0, 12|28|44)`): the stores come out as last word, first word, second..
    (`stw 8; stw 0; stw 4`). Field by field zeroes come out in source order. (001ee29c, 001e666c)
  - **`addi r11,r11,OFF; clrldi r11,r11,32` before a run of stores** (address not folded into the stores): the stores go through
    a pointer of another type (`*(int*)&d->x = *(int*)&s.x`), or a `vector float v; float* p = (float*)&v;` on the stack.
  - An object with a destructor inside a loop body stops GCC's loop pass for that loop (its landing pad's label lies
    in the loop): invariants then stay in the loop (0080df68, 008dce38).
  - A local array at an address divisible by 8 but not 16, cleared with `std`, is an array of `u64` (004d0158).
    A big object that never shares its stack slot with arrays of other scopes contains a union (004f0d9c).
  - Open: 0080df68 (17 lines: the string's address is loaded before the loop), 008dce38, 00843530 (needs the block
    order of `if (on && !ready) return 1; if (on) ..`), 004f0d9c 26, 008d9334 8 (only `ble` to a far block), 0069e4a4 4, 00930684 3.

- **Heron, cleanup functions by hand (2026-12-29, 11:45 landing)**
  - **Solved**: 009a3430 009af548 0068ed54 004cab98 002a52f8 003c5eac 0064d5c4 004d9688 008a1f0c 003d45f4 0034cfe8 000d8e00 003d4270 009973e4 00325ffc 00958080
    00941450 0057a924 0093e72c 009364dc 009361a0 002b0bb0 0096e89c 000dd5ac 00568d94 00945134 0094b1b8 004cd0b8 009421c4 0094259c 00941db0.
  - **Script handle** `HD` (12 bytes): constructors fn_00556538 / 00563dcc (u32, u16) / 00552830 / 00565ed0, destructor fn_00556554, test fn_0055b318.
  - **Weak handle** `struct Wh { u32* k0; u32 k4; }` of 0093xxxx-0095xxxx: the object is `(Ob*)(*k0 + k4)`, its count `obj->k4->k4`, virtual 1 destroys it. The
    operand order of `*k0 + k4` against `k4 + *k0` decides the `add`; try both at each place (0094b1b8). Models 0093e72c 009364dc 009361a0 00941450 00945134.
    Object with an inplace array of 384 handles: 009421c4 (D1), 0094259c (D2), 00941db0 (D0, operator delete through g_0150c410).
  - **Pointer or `u32` decides the block layout**: GCC predicts pointers non-null. A null test of a pointer member keeps the body inline, one of a `u32` sends it far
    (003d45f4, 000d8e00, 0064d5c4; the callee's return type in 009aa20c; the parameter in 008935d8).
  - `if (!m) {find} else {f = 1}` with the common start written in both branches (004ed66c). Positive nested ifs with `int r = 0; ... return r;` (00958080).
    `if (a) x(); else {long body}` puts the short call behind the epilogue where an early `return` copies the epilogue (00568d94).
  - `__attribute__((pure))` on a callee explains members kept in registers over a call (0094b1b8). `bool r = f(1) & f(4);` gives `neg; rlwinm` (0058c7e0).
  - Guard byte of a function-local static: `u8* gb = (u8*)(u32)&g.b; if (!*gb) {...; *gb = 1;}` (004d9688). A setter through a cast pointer keeps stores through
    the pointer: `((V3*)&u)->set(x, y, z)` (003d4270); `g->k416.st(a, b, c)` gives `addi r8,r30,416` and three stores through it (00945134).
  - Loops: `long i; i != 40` gives `addi; cmpdi 40` (0034cfe8, 0057a924). `vf4 v = {0,0,0,0}` is made again in each branch, `v = vec_xor(v, v)` stays at the start (009973e4).
  - `struct S2 { Sb a, b; } z;` as a member keeps the `clrldi` (003c5eac) and, in a constructor, gives the second member's landing pad its own copy of the
    first member's destructor (00990c40). A lone `bl _Unwind_Resume` pad = an object with an empty destructor in scope (008d9334).
  - Structs filled for a message: the order of the assignments decides the schedule; `ord.py` style hill climbing over statement orders solved 00568d94 and 000dd5ac.
  - `void* operator new(__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002baf8")` avoids stack copies (0068ed54). Zero stores: the last three statements come first.
  - **Self-pointer class at 268**: `struct X : Bs { void* self; X(void* o) { self = o; } ~X() { fin(); } }` as the first *member* `x(this)`, not as a base (00990c40, 0011803c).
  - Near: 00990c40 (landing pad order), 00944da0 00098de8 0093afac (3 lines), 00986950, 004ed66c, 0094dc8c 0094d6dc 0094d988 001eef74 008935d8 0099b1f8.
- **Heron, `throw()` decides functions with cleanup code (2026-12-29, 11:00 landing)**
  - **Solved**: 0046df90 001bb138 000cd5a0 001ef280 002946b0 00294508 009811f4 006134a8 00613594 001b0a78 001f0a70 (1,788 bytes) 001f13f0 (1,776) 000c5f88
    001f62f4 0052f0fc 00985f9c 00096f24 004c6360 005f511c 0057fa48; before those 001394d8 00139988 003a56e8 003aae5c 0049f28c 0051b728 0051b918.
  - **`throw()` on the right callees.** A call that may throw ends a basic block, so it changes register ties, where zeros and addresses are shared, the
    schedule and the order of landing pads. `tools/research/eh/thr.py` toggles it on each callee; one sweep over 92 drafts solved five and cut others from
    329 to 177 or from 41 to 5 lines. A stub in the same file must contain a call that may throw, or its callers lose their landing pads.
  - **Compare with register numbers masked** (`tools/research/eh/nsc.py`): one swapped register no longer hides that the shape is right. `wt.py` writes and
    varies a draft with that score, `mix.py` finishes it by random search; seven new functions of 350 to 620 bytes were written in under an hour that way.
  - **Anonymous unions change the schedule**: a direct member access of a union conflicts with every other memory access: 003a56e8, 003aae5c, 0049f28c, 0046df90.
  - A constant passed as `const T&` stays in the register that already holds it. An explicit destructor call on a member (`((Hy*)&h)->~Hy();`) gives
    `addi r0,r1,136; clrldi r31,r0` (001f62f4, 0052f0fc; same buffer class in 001f6518 00067f60 000685c8 001cbed8 0051df6c 000e1220 005ddd84).
  - `if (x) {...} else {fail}` against `if (!x) {fail}` decides whether the zero register survives (001f0a70). An inlined predicate's return type (`int` or
    `const char*`) decides which block goes far. `if (h.ok()) if (f(&h)) r = 1;` differs from `&&` (005f511c). An 8-byte struct result moves the next
    object on the stack by 8 (0057fa48). A `const char*` structure filled with zero and then with a saved value stores the member twice (00325ffc).
  - Landing pad `cmpdi r4,-1; bl __cxa_call_unexpected`: the function itself, or one inlined in it, is declared `throw()` and calls something that may throw (00226040, 001c5fcc).
  - Near: 005522e4 00552abc (argument order before fn_00562b3c, 3 lines), 00325ffc (one swapped `add`), 0056bd80, 00553834 (one `clrldi`), 00582de4, 0082c894, 0014afd8.
- **Heron, more handle functions (2026-12-29, 09:40 landing)**
  - **Solved**: 001e84d8 001b8d00 00066714 0068fdbc 001e1b20 001dfc30 001e0010 000f2ef8 002d6740 001eabb4 001ea3e4 001e9dd8 001ebca0.
  - **Copy constructor with an early return** (`p = o.p; if (!p) return; p->addref();`) gives other block orders than `if (p)`: 001dfc30, 001e0010.
  - **`throw()` on a declared library function** decides whether a temporary's delete block stays inline: a call that may throw after the destruction pushes
    it to the end. When only delete blocks or the order of landing pads differ, try `throw()` on each callee: 001e9dd8 (31 lines to 0), 001ebca0.
  - **A by-value parameter whose class has a copy constructor** is a stack copy and its address in the register: 001eabb4, 001ea3e4, 001e9dd8.
  - A named result (`Rh r = f(...); x->m = r;`) destroys the argument temporaries before the assignment; inline helpers steer the stack slots of handles (001ebca0).
  - Add and release reach the count at +4 through different address forms (`&n` and `(char*)this + 4`): 001e84d8, 001fe9e0.
  - **std::map insert** (Dinkumware tree) as one template: 000f2ef8. In a map's constructor the zero size goes through a `const u32&`, which keeps it in the
    register that already holds 0; placement `new` needs a class argument to keep the null tests (draft 005dbd64, 5 lines left: a load that GCC moves).
  - Compare-order leftovers that every header spelling leaves at one line: 001bb138, 000f2894, 00065090, 001fe9e0. 001eb168 differs only in landing-pad order.
- **Heron, the refcounted-handle family (2026-12-29, 08:30 landing)**
  - **What**: classes that hold small handles to refcounted blocks (`fn_000f3500(0, p, size)` frees the 12- or 20-byte block, `fn_00032f00` /
    `fn_00032e9c` release and add a reference). About 140 open functions, 340 kB, all with landing pads; 20 or so solved. Header: `include/wkc2_ref.h`.
    Solved models: 001b6b38 001fba28 001b0778 002d392c 001b55f4 001b3aa0 001c74b0 001b64dc 001b5eb0 002d4308 001c7a3c.
  - **The spelling of the header decides the compare order** (`cmpw r31,r28` or `cmpw r28,r31`) in every inlined release: `return --*(volatile int*)&n`,
    `if (dec() == 0)`, `free()` or an inlined destructor, `delete` with or without a size. Search the header alone against several near drafts at once;
    this solved 000ce004 000d6678 001c74b0 001c6f14 001b5eb0. The C1 and C2 twins of one constructor can differ in that order.
  - **The heap id is an enum bitfield**: `enum HH { h0 = -64, h1 = 63 }; s64 z:11; HH heap:7; u64 z2:46;` gives `sradi` then `extsw r4`; int and s64 fields don't.
  - Clearing a member: `x = R20();` and `x.free()` give different code; a destructor may call `free()` on every member and let the member destructors collapse.
  - `const R12& t = fn(...); h = t; if (!h.ok()) return 0;` puts the temporary's stack slot below `h`.
  - A real virtual base class stores the vtable before the loads that follow; a hand-written `vt = g_...` doesn't.
  - Tables and allocators read through "TOC slot, then addi" are defined in the same file. Vector constants loaded before a loop: `const vf4* c1 = &g_...;`.
  - A `// as ._ZN...D2Ev` alias warns about D1: use the D1Ev (or D0Ev) name.
  - Open: 001b0d78 with its twin 001b2068 (2,388 bytes each): the four-vector matrix copied to three vectors at the start, and which frame register holds the
    in-flight exception; 001dfc30 001e042c 001e0010 (a null test before the handle's release isn't threaded away); 001b8d00 5 lines (vtable store order).

- **Fern, Havok collision agents after fnv_decomp (2026-12-29, 00:00 landing)**
  - **What**: 33 functions, about 37 kB, written from the listing beside the public fnv_decomp source (credited in each file), 15 an hour: 00d8a9a8 00dba4f0 00dba9b0 00dbae60 00dbc56c 00dbc80c 00dbef98 00dc0448 00dc13fc 00dc1a50 00dc1f60 00dc2200 00dc25ac 00dc2e50 00dc30d8 00dc35d8 00dc3a90 00dc3d38 00dc3fb0 00dc4640 00dc48c8 00dcee20 00dcf290 00dcf7b4 00dd1798 00dd2028 00dd2258 00dd2564 00dd2acc 00dfc2c8 00f54800. Plus the vehicle batching managers 00f55ff8 and 00f55ae0 (no source in the reference).
  - open: 00fe06b8 hkCpuPairLinearCastJob (s25 c, 42/64): structure right only with an empty asm between the table lookup and `c.r2 ? &g : 0` (it
    stops the jump threading), so some removed statement stands there in the original.
  - bounding-volume agent linear cast 00dcf290 (1,316 bytes, first run, s26.py 1): `Bo n; n.p = &a; n.m = a.m; n.s = ..; n.k = -1;` member by member,
    dispatch function fetched before the collector is built.
  - 00dcf7b4 (1,480 bytes, s26 2): agent member version: derived class calls `Ab::lc(b, a, ...)` of the base inline; no inner braces around the timed
    block. 00dcee20 (processCollision flipped, s26 3) parked at 38/230: original keeps a second copy of the input pointer (r27) for the new-agent call
    and spills this.
  - transform agent flipped processCollision 00dd1798 (1,064 bytes, s26 4, on top of 00dd14a4): the out structure held through three references made
    before the inline base call (`Cp2*& ff = o.ff; float& rt = o.t; Px* const oq = (Px*)(u32)&oo;`), loop `for (; st < oq->ff; st++) st->fl();`; the
    contact normal flipped by a helper taking `V4*`; feature-point flip with `const u8 na = a, nb = b; k = nb + na - 1`. Same form brings 00dcee20 to
    16/106.
  - transform agent flipped linear casts 00dd2028 00dd2258 (first run, s26 5 6): only the 64-byte transform is built, `Tf4 m; tmul(m, *a.m, s->tf); Bo
    n; n.p = &a; n.m = &m; n.s = s->ch; n.k = 0;`.
  - **Upcast makes the copy**: a Havok function that takes `const Derived& in` and passes it on as `const Base&` (hkpProcessCollisionInput ->
    hkpCollisionInput) holds a second register for the base pointer (`mr r27,r18` before the first call). Write the two types and cast at each call
    (`bv->gp(n, b, (const Cx&)i, f)` and the create call), 00dcee20 went from 16 wrong to 0. The same for the output parameter: one type everywhere
    removes our extra copy.
  - `*(const V*)((const char*)s + 32 + k * 16)` instead of `s->s[k]` moves the array base into the induction pointer: solved the last register swap of
    00dc2200/00dc13fc/00dc25ac.
  - Flipped linear cast (00dc35d8 member, 00dc30d8 static): `Li i2; i2 = in; ng(i2.path, in.path); FL f(c, in.path); if (st) { FL g(*st, in.path);
    mlc(b, a, i2, f, &g); } else mlc(b, a, i2, f, 0);` with Li derived from the 144-byte input (assignment is then a 172-byte memcpy).
  - create call: manager argument before the dispatcher (`gv(a, b, in, mg, (const Dp*)i.z[0])`).
  - `pa` is a macro in the preamble: a member called `pa` silently becomes a call.
  - **Accessor on a local object**: `if (x.dh())` (inline member returning `h.a != 0`) instead of `if (x.h.a)` gives the object's address one more
    reference before it is folded, which raises its allocation priority: solved the r16/r17 swap of 00dbef98 and 00dc0448. Try it whenever a local's
    address register and another register are swapped.
  - **Success inside, failure shared at the end** (00d8a9a8, `if (ok) { for (...) {...} } fa: tm("Et"); return false;` with every failure a `goto
    fa`): when the loop's failure exits return from inside the loop, GCC's old loop pass hoists the invariants (TLS address, stack addresses,
    constants); with one shared exit behind the loop, block layout moves the loop so that pass leaves it alone. Quick test for this case: compile the
    draft with `-fno-loop-optimize`; a jump to near 100 % means "find the block order", not "find the statement". The last swapped `fcmpu` went away
    with `for (j = 0; j < 3; j++) { const int i = 2 - j; ...` instead of counting down.
  - Motion-state copy: plain `struct HV { V4 v; }` without constructors, transform copied through pointers x, y, z, w, the state struct's implicit
    copy. The second collector's scope closes before the final `ad(h)`.
  - **`const` member function = a second copy of `this`** (00f55ff8, `mr r8,r3` with `addi r23,r8,8` beside `lhz r0,20(r3)`): in a const member, or for an ordinary pointer parameter, GCC keeps the incoming register and the variable as two registers; in a non-const member there is one. Also needed: the field read through the other register belongs to the derived class (`struct Vm : Vb { u16 nw; ... }`). `cpy.py` lists functions with that shape. `const Cd* c = t.c` (a type that differs from the source's) gives a second copy of a pointer the same way, and `const long m = a < b ? a : b;` for ints.
  - Two loads issued in the wrong order in one block: the one whose base register dies there goes first; keep the base alive (evaluate both sizes before) and put the other statement first.
  - **SSA numbers are recycled, so a compare's operand order can depend on far-away dead temporaries** (00f55ae0: `cmpw i,m` or `cmpw m,i` in the loop end). There the timer helper with `int v` instead of `u32 v` (one conversion less) in both the timers before and after the loop gave the original order. When only one compare or add has its operands swapped, vary the inline helpers near the end of the function first.
  - **Which argument copy gets the volatile register** (swap of `mr r12,r4` / `mr r18,r5` with 0 wrong; 00dbae60, 00dba4f0): GCC numbers the
    zero-extensions of the parameters by first use, and the first one is computed first and gets the volatile copy. Read the parameters in the other
    order (`sa = a.s; sb = b.s; ...; cp = &a.m->c3;` instead of `sb` first).
  - **Symmetric agents** (00dba4f0, `As : Ah`, processCollision with the bodies swapped and the new contacts flipped): the contact start pointer is
    read through an inline accessor (`&o.gt()`, base class), the old toi through a pointer, the loop end through `const Ou* d = &o`; each class level
    of the output parameter is its own register copy. Flipping a contact stores with `*(V4*)((char*)o + k)`, k = 16 passed as an argument. `sig5f.py`
    + `SIGF=` in so.py prints which copy each step uses, which finds the right combination much faster than the score.
  - Virtual step functions with a new/delete pair: `s->~Sem(); mem->free(s);` without the null test of `delete s` (00f54800).
  - Mesh contact managers 00dbc56c / 00dbc80c: `const int e = c->nb + c->na;` read before the key; failure as a return inside the loop, shared by GCC.
  - 00dba9b0: `const float& rb = sb->r;`, the radius sum written as an inline call twice, distance computed before the position.
  - Tool: `nlo.sh` compiles every draft with one optimisation pass off; a jump names the pass that has to be avoided. Open that way: 00fe06b8 (dominator pass, 0 to 89 %), 00e3b6d8 (dominator, 18 to 74 %), 00fe5430 (tree loops), 00eb7780 (PRE).
- **Heron, menu functions by hand, sixth part (2026-12-28, evening): 42,009 -> 42,052 on the branch**
  - **Fields of a pair of points are arrays.** Loops over the 76-byte list items (`fn_00046278` initialises one) stayed at 60-80 % with four
    `s16` fields at 56/58/60/62 in every loop form, and are exact with `u16 m[4]`: GCC then walks two extra pointers (+58, +62). Solved 006edeac 0074c2ec 007816a0
    007203a8 006e0658 0073f660 007c2944 0070cf20 0076afdc 00805974 006d5198 006ea834. Try it whenever the target keeps a second pointer into the same item.
  - `v > 11 ? 12 : v` with an `s16` value and a `u16` target is not folded to a minimum: the target has `li 12; cmpwi 11; ble` (006ea834). With equal types it is `cmpwi 12`.
  - Copying the dialog pointer into its base type (`D* e = d;`) gives the second register copy (00781d44, 007a22e0).
  - A bit-field flag read through an inline getter (`bool f() const { return b55; }`) gives `rldicl 63; cmpwi` (00929670, 00928418).
  - `bool` last parameter of `fn_0004dfc8`: `rldicl r7,r7,33,63` for `i == j` (006e0e30). File handles take `u32`, with `idle()`/`done()`/`close()` inline (006cf084, 006d05dc).
  - Two adjacent message buffers: `a.ms(); b.ms(); a.st(); b.st();` (006ee2c4, 00795294). A heap tag passed by value with an inline constructor (0073264c). A table filled by eight calls
    is an aggregate initialiser (00903a2c).
  - **`tools/research/tocvals.py` now reads `config/flags.txt`, takes functions without an `// as` line and skips a load whose instruction differs**, so it works on every file in
    `src/game`. Over the 5,300 files below 0xa1ff20 it found 38 with wrong floats, strings or addresses; all corrected and still 100 % (0.05 for 0.2, 30 for pi/180, placeholder strings such as "a").
    What it still lists there are integer tables left as placeholders on purpose.
  - **A local table of `{ name, type, len, V }` where zero fields are never stored** (006bdc74, 006bde78, 006bd280): `V { union { int i; const void* p; }; int pad; int a, b; }` with
    `aligned(8)`; with `aligned(16)` GCC clears the table with `stvx` first (006b886c, 006b9570, 006c94c0). A by-value 16-byte argument that is copied to the lowest stack slot is a class with a
    copy constructor (passed by invisible reference); `char h[33] aligned(16) = {0}` clears with two `stvx` and one `stb`.
  - A copy of the object pointer used only for the far fields (`addis rN,r30,8`) = a base-class pointer `B* z = s` (007cb264); a `bool` field lets a later load pass the store.
  - **`tools/research/menu/hp.py`: what the first virtual call of a menu event handler passes on.** `V2* v = s->v60(a, d)`: a pointer passed on there is used without `clrldi` in all later calls
    (0073e68c from 14 to 2 differing lines). Derived-class `S1* s` / `X3* x` parameters give the second register copy (00710d80, 007251a4, 0072a540, 0090cbc0).
  - **`tools/research/menu/co.py`: `const` on extern globals.** Loads from a `const` table may pass any store (0073a4d8, 00639efc, 0063aa2c).
  - A bit-field read through a `u8` getter compiles to `lbz` + `rldicl` when the word isn't used again (0092a2d8). A call that is `bl; nop` in ours and part of a merged tail call in the
    original is a same-file callee.
  - **`tools/research/menu/cd.py`: a downcast copy of a parameter.** `D2* e = (D2*)d;` (D2 derived from D) gives a raw register copy (`mr r21,r29`) that is extended again at every call; 007b5784, 0092024c, 00687d9c.
  - Menu event handlers, more forms: `st() == 1 || st() == 2` through an inline getter isn't folded into a range test, `f8() || f9()` keeps two bit tests; `if (x->b & 2) {..}` blocks with identical bodies stay separate when written out (0090e39c); `(char*)&g + 8` in a pointer variable gives `lwz base; addi 8`; an early block laid out after the function's end means the source has the other branch first (00638edc, 00664f7c); a float argument may be the last parameter of a callee whose register order doesn't show it (fn_0004517c: 00687d9c).
  - A walk over a pointer array where the increment sits before the load at the loop head (`b L2; L1: addi rN,rN,4; L2: lwz`) is `P** e = s->a; int n = s->n; for (int i = 0; i != n; i++, e++) { P* p = *e; ...`; `s->a[i]` never gives it (0030cb40, 0030da74, 0030cfe4).
  - Three-float `clr()` through a widened address (`u64 p = (u32)this; ((V3*)p)->x = 0; ...`) gives `addi; clrldi` for each vector before the stores (0030cfe4, 0030415c; both 2 to 4 lines away in the order of `stw 4` only).
  - Arrays of small objects whose constructor calls `clr()` and whose destructor clears inline give the original's array loops (00924b10); flags cleared by a method on the flag word give `mr; lwzu`; a value fetched before such an array is declared must be a variable before it.
  - Text pointers handled as `u32` (`(u32)*r : (u32)g_...`) avoid an early `clrldi` (003f2990). A byte-wise 32-byte copy with a null test is placement new with a `throw()` operator (00966a3c); without the test it is plain assignment (00966644).
  - `bool b : 1` bit-fields (type `bool`, not `u32`) read through `rldicl r0,r9,N,63; cmpwi` on a 32-bit word (00887cb0,
    0088afe4); the bit's index from the top is `N - 33`.
  - An invisible `const` table: when the target starts a loop over a table with the first value as an immediate
    (`li r5,302`), the table is defined in the same file: declare it `extern const T g_X = { real values }` (00858930,
    008790d4, 008a2884). Without the definition GCC loads the first element.
  - A bool's place in a chain: `bool q = f(x);` instead of a pointer gives `cmpwi; bne` with the return first
    (0082a2c4, `if (!v->m() || !q) return 1;`).
  - `u8` parameter used both raw and masked: take it as `int p9` and write `u32 p = (u8)p9` (00828164).
  - Copy s16 outputs into variables before comparing them (`s16 a = px, b = py;`) to get both `lhz` first (008167c0).
  - `if (e && n) { for (int i = 0; i != n; i++, e++) ... }` without an early return keeps `n`'s compare in cr4 (0081c8bc).
  - `new (tagfn(16)) T` where `operator new(size_t, TG)` takes the 12-byte tag struct by value (00816d14).
  - Alias sets decide store order: fields of different types (int, enum, `void*`) let stores pass each other (00303fe4).
  - **`lhz r10; clrlwi r0,r10,16; cmpwi r0,…` (a loaded `u16` masked again before each group of compares)** = an inline
    helper that takes it as `const u16&` (`inline bool isA(const u16& k)`); a plain `u16` local drops the mask (007f67f0, 007f5cc4).
  - **`clrldi r3,r3,32` before a call placed one or two instructions too early** = that callee, or the virtual, is
    declared `void` and returns `int` (008adcb4, 008ad9d0, 00965684, 00965974, 0096755c). Try it before register work.
  - An index passed as `clrldi rN,rI,32` (not `extsw`) = the callee's parameter is `u32` (007fbd68, 007e74a0).
  - `cmpwi r3,0` kept after `addi r3,r3,900` = the address went through `(char*)e + 900`; `&e->p[900]` loses the test (0096755c).
  - `addi r9,n,-1; mulli; add` for the last element = `at(n - 1)` through an inline `at(int i)`; written directly GCC
    folds it to `n * size + a - size` (00964dcc).
  - `z == 6 || z == 5 || z == 7` becomes a range test; one compare each = `if (z == 6) return 1; if (z == 5) return 1; …`
    in an inline (008a22ac), or `case` labels for the sorted form.
  - A const table walked from an immediate first value: `int v = 241; const int* q = tab; do { … v = *++q; } while (v);` (008a2884).
  - `add` with swapped operands: `((S*)(i + (char*)s))->on[0]` (00858930).
  - `fctidz; stfd` = a cast to `s64`; `fctiwz` = to `int` or `u32` (008c9200).
  - A 9th argument is a `std` to 112(r1): fn_00bc8650 has nine (008cad38). `u32 k = flag; if (!flag) …` reading the
    bit-field twice against once decides `mr r28,r0` (009285ac).
  - A list walked as `ext r9,rN; mr r4,r9; lwz rN,4(r9)` = a reference to the node: `const L& c = *l; L* nx = c.k4; … f(z, &c or l); l = nx;`
    (0098800c); 009a8a84 wanted the plain `L* nx = l->k4; f(s, l); l = nx;`.
  - A copy loop with strictly alternating `lfs/stfs` or `lwz/stw` = the fields are an array (`float v[4]`, `u32 k[3]`): with named fields
    GCC knows that two of them can't overlap and groups the loads (009b1b14).
  - Two single-bit fields copied with one load and one store of the target byte: read both into locals, then write them (009b1b14).
  - Bytes joined through memory (`stb; stb; lhz`): `u8 c[2]; … *(u16*)c` (00a01b4c; a union gives shifts).
  - `return f(x) & 10` with `li r3,0; and` = an inline helper that returns the value and a mask outside (00a0cef4, still open).
  - Loop over an array of structs where the fields load from the raw pointer (`lbz r0,20(r31)`) and `ext r29,r31` serves only call arguments: a
    walking pointer `E* e = s->e; for (i…; i++, e++)` (00045f7c). Several pointers, one per field, each `addi r0,r31,-N; ext`: index the
    array at every use, `s->b[i].used` (0001c2cc, 0002238c).
  - Mersenne twister seed: with `m[i] &= 0xffffffff;` as its own statement (Matsumoto's original) the registers fit; it leaves no
    instruction (0006f4c8, 0006f848). Members of the state struct as inline methods, not `g.m[g.i]`.
  - Null test with both arms sharing code after it, on a call used only as a truth value: declare the callee `void*` or `int`, not `u32`.
  - `fn_0105a6e8(a, b)` with the second address computed first: the callee returns `int`, not `void` (0006c11c).
  - Four copies of one search over arrays of different element types = a template returning the element pointer, `u32` index (00077678).
  - Intrusive list of the heap at 00081dxx–00085xxx: `struct Li { u32 k0; Nd* hd; Nd* tl; u16 cnt, pw; }`; `rem(x)` clears the node with an
    inline `clr()`, then `--cnt`, then recomputes `pw` as a power of two and walks the list (00082e9c, 00084994).
  - Container-of through a temporary node (`addi rA,r1,112; addi rB,r1,128; … add r3,p,rA; subf r3,rB,r3`, with the node's constructor and
    destructor inlined): `Nd t; return (Nd*)((u32)p + (u32)&t - (u32)&t.d);`, and the link must be a member of `Nd`, not its base
    (00085024; 00082bdc 2 lines). The stubs called on `&t.d` need a "memory" clobber.
  - Placement new with a landing pad that calls the destructor before the placement delete: the call that can throw is in the constructor's
    body, `No(const char* n) : d() { clr…; f(&d, n); }` (000858ec).
  - `fn_00bce97c` (align) is `__attribute__((const))` where a load is not repeated after it (0008426c).
  - Loop with two flags, "a = r > 0" only on one path: `n += r; if (b) { a = r > 0; … }` (0008405c).
  - SHA-1 of RFC 3174 matches nearly word for word (00089e50, 00089fa8: the index field is `u32` there); 00089610 is Blowfish's init.
  - 00089e50, 000accb0, 000be618, 000cb8dc, 000da03c, 000df02c, 000ad4e8,
    000e2534, 000ea480, 00104360, 0010a7cc, 0011f24c, 00120078, 001207fc,
    00123bbc, 00125398 and their neighbours, by hand:
    - a chain of `|` terms is evaluated in its own order (000accb0): try the
      permutations of the terms;
    - `cmpdi rN,2; bne` with the index multiplied anew = `for (s64 i = 0;
      i != 2; i++)`; `cmpwi` and a walking pointer = `int` (000cb8dc);
    - `addi r4,r4,168` after a TOC load (text constants of one file) without a
      `clrldi`: pass `(u64)g_x + 168` to a `u64` parameter (000e5f88);
    - `rldicl r0,r9,58,63; cmpwi` on a `u64` bit-field: give it to an inline
      `int bv(int b)`; tested directly it is `rlwinm; cmpdi` (0010a7cc);
    - `rldimi r9,r0,63,0; rldicl; rotldi` = a one-bit field followed by a
      two-bit field set to 0 (0010bafc, still open);
    - three tests of neighbouring entries with `li r4,0/1/2` between them are a
      fully unrolled `for (k < 3)` with the whole body and the returns inside
      (00121e2c, one line left: `li r9,0; std` into a 4-aligned pair);
    - `x = dt + x` and `x += dt` differ in the operand order of `fadds`
      (00125398);
    - TLS: `extern __thread T* p;` with `-ftls-model=local-exec` (000ad4e8).
  - **Sorted-table lookup, about 80 functions below 0xa1ff20 (~100 KB).** A pool of records behind
    a u16 index sorted by key; the binary search is inlined everywhere. Working examples:
    `src/game/pair_001f1ae0.cpp`, `pair_0031c958.cpp`, `pair_004f76c8.cpp`. Record = the item, then
    `{ u32 key; u16 flags; u16 own_index; }`; `at(i)` is `i ? *d + (i - 1) : 0`; `find` checks `at(hd)`,
    searches, walks back to the first equal key and returns `at(index[i])`. The key compare is
    `if (k < e->key) { if (m <= 0) break; hi = m - 1; } else lo = m + 1;` with an `int m`.
    Callers that hand out the record write `e ? &e->first : 0`. The next record with the same key goes
    through `own_index` (00268cd4, 00272068: still 2 and 25 lines off).
  - The last `cmplw a,b` / `add r9,x,y` operand swaps in those functions follow GCC's temporary
    numbering, not the search: random neutral rewrites of the small inlines (`at`, `ix`, `idx`, the
    caller's `e ? e->p : 0`) fixed 004f76c8 after about 30 tries.
  - Two u32 fields cleared with one `std`: `__builtin_memset(&c, 0, 8)` (00123248). Top bit of a u64:
    `(u32)(w >> 63)` gives `rldicl; cmpdi` (001a17b4, 001a7be4). A u16 flag cleared with
    `rlwinm 27; rotlwi 5` is a plain `k &= ~16`, no bit field (001e529c). Order of `case`s decides the
    block order behind a jump table (0013e0d0, 001dbf40).
  - Base plus offset with the base tested as an integer: member `int k20` and
    `return a ? ((AA*)a)->q.at() : 0;` (001e506c).
  - A loop count that ends in `beq` rather than `ble` is `i != n` (00218dac, 00232ff4).
  - A single flag tested as `rldicl r0,rX,n,63; cmpwi` where a plain `(w >> n) & 1` in a condition gives
    `rlwinm`: put it in a getter with two returns, `bool fl() const { if ((w >> 19) & 1) return true; return false; }`
    (00258720). For a byte flag that GCC widens to a `ld`, `int fl() const { return (b16 >> 6) & 1; }`
    on a `u8` view (00258afc).
  - One-bit flags declared `bool b:1` (not `u64 b:1`) inside a 64-bit flag word:
    the test is `rldicl r9,r0,N,63; cmpdi r9,0` (cr0) or a byte load followed by
    `rldicl r9,r0,57,7; cmpdi r9` (00347178, 0034c9f0).
  - A load that comes *after* the register saves at the function entry: the field
    has alias set 0, `union { u16 st; u8 b0[2]; }` (002ac300, 002ac500);
    `un8.py` tries it on every field and improved 77 of 2,718 drafts.
  - Script commands `(AG* a, int n)`: the argument reader that takes a name or a
    hash increments inside each branch: `u32 id2(AG*& a) { if (a->a != 2) return
    geti(a++); return hash(gets(a++)); }`; then `addi r31,r3,8` stands before the
    first call (0034e8e0). With a single later use GCC sinks the increment.
  - Inline helpers taking the value by `const int&` load it after their first call
    (00286354, 00286fd8).
  - Several loops over one array: `E* e = &a[i]` in the first ones, a walking
    pointer in the others; `bool` flags so that the count isn't reloaded (002a4bb0).
  - `for (...) if (a[i] == k) return i;` in an inline whose result is tested gives
    `mr r29,i; addi i,i,1` before the compare (speculative copy of the result).
  - Save-chunk writers and readers (003a4180-0041cfc8, all `(s, buf, size, u8** cur, u32* used)`):
    a chunk is `{u16 0xfffe; u8 cmd; u8 pad; u32 len:24; u32 x:8}`, the payload, then `u16 0xfeff`.
    Plain `-O2`. The trailer is a `union { u16 v; u8 b[2]; }` in the small ones (a plain struct's
    store is sunk past the size check) and a struct in the composite ones. Writers with an optional
    payload keep two cursors (`q`, `e`), both moved in the `if`; `h.len += N` in the inline ones;
    composite ones pass `&q, &l` to the parts and add `l` up. Examples: pair_003c8348, 003a5130, 00400e28, 0041c838 (header fields assigned before `l = 0`),
    readers in pair_003cab94, 003f07f4, 003f03b0. Open: about 15 readers with one swapped pair of
    `mr` (`e = d; q = d`: CSE puts the longer-lived copy first), and the composite readers
    (003b8e80, 003ba0cc, 003ba444, 003babe4, 0040762c share one body: exact but for the first size
    limit, which the original leaves as a branch, with `-floop-optimize2`).
  - A state switch whose cases repeat the same body must be written out twice (003886dc, 00388904).
  - Copying a big member by assignment (`s->d = o->d`), not with a memcpy call (0038e7bc).
  - A store placed before `mtlr` came from an `extern bool` global (00364714).
  - **Same-file callees that write no global memory are seen as pure:** GCC (ipa-pure-const) then keeps loaded
    fields across the call. If our code reloads a field after a local call and the original doesn't, write the stub
    with `__attribute__((noinline, pure))` and a plain (not volatile) asm (003eeb8c 003ee788 003fd62c).
  - 2-bit arrays: `((i & 15) ^ 15) << 1`, bits: `1 << ((id & 31) ^ 31)`; with a minus GCC emits `not` (003e8e44).
  - Two copies of `this` (or of an argument) mean the second half sits in an inline method (003cbd10 003b6800).
  - `union { u64 a; u8 ab[8]; }` keeps a u64 store in place (003c7894); struct members of 164 bytes are assigned, not
    copied by a memcpy call (003f6a50).
  - Script commands of 0043xxxx-0049xxxx: `u16`/`u8` flags in a run of `|| k == n` tests need the field read again in each
    `if` and a `k <= 1 ||` for ranges (0040b73c); a function returning a big struct by value shows as every access
    through a 32-bit-extended r3 (003fda94); cocktail sorts whose temporary is larger than the record: a struct with
    padding for it (0043efdc 16 in 52, 00436a40 12 in 16 bytes).
  - Four floats copied load, store, load, store in order (not all loads first) are
    `float v[4]` members copied element by element; `{x, y, z, w}` fields load all
    four first (0048d9e4 004af1a0 004af368). With a by-value constructor, members
    `float f[4]` assigned in the body give `lfs/stfs/lwz/stw` copies through a
    stack temporary (00523944).
  - `new (K(9)) X` needs `operator new(unsigned int, K) throw()` for the null check
    (004c6094). Flag words: `union { u32 f; struct { bool b0 : 1; ... }; }`, a mask
    first and single bits after it (004e2334 004e24d0).
  - A test `(a->b7 && a->k80 >= 0.5f) || a->k32->k64` with the second half out of
    line is an inline returning the first half as bool, `if (x) { if (y) return
    true; } return false;` (0050973c 004e4f98).
  - Two objects handled alike at the end of a function are one inline called twice
    (0050b714). `u32 r |= v` with a `u8` return drops the extra `clrlwi` (00559b6c).
  - Handles of 0055xxxx (ctor 005526b4/00563dcc, dtor 00556554) are 12 bytes,
    `-fexceptions`; argument scratch arrays fix the frame size (00551f80 0054ac78).
  - Linked pool container (009b0804 005bf1b8 005ba400 005c5f70 009b11a0 009b245c exact; used by some 30 functions of 0056xxxx-005dxxxx and 009bxxxx): `struct Pool { struct E { T d; int idx, prev, next; }; E e[N]; int head, tail, count; }`; `first()` = `head >= 0 && count ? &e[head] : 0`; `nx(p)` = `p->next < 0 ? 0 : &e[p->next]`; removal = `if (a) { if (b) a->next = b->idx; else a->next = -1; } else if (b) head = b->idx; else head = -1; if (b) b->sp(a); else if (a) tail = a->idx; else tail = -1; p->idx = -1; p->prev = -1; p->next = -1; if (--count == 0) { memset(this, -1, sizeof(*this)); count = 0; }` with a method `sp(a) { prev = a ? a->idx : -1; }`. A pool at offset 0 of the parameter must sit in an outer struct (`s->k.first()`), or an extra register copy appears. Open: search loops that call a function (005c592c 7 lines, 005c5da4, 0057d1d4, 005c4a00, 005c2bd4, 0057cf58): the original computes the loop invariants before the first null test and doesn't rotate the loop.
  - Scratch arrays of different sizes go at function level (0058034c 005804b4). `for (u32 i = 0; n = fn(x), i < n; i++, p++, v++)` compares with the call's result second (0057a708). A copy of a parameter (`u32 r = q;`) made after the count call (00566b44).
  - **A copied 16-byte vector that stays in memory** (`lfs 12(p); lfs 0; lfs 4; lfs 8; stfs ...`, w first) is a union:
    `struct F4 { union { struct { float x, y, z, w; }; float v[4]; }; F4() {} F4(const F4& o) { x = o.x; y = o.y; z = o.z; w = o.w; } }`
    (004e6b90 004e639c exact; a plain struct is split into registers). `lwzx rN,base,i*4` with a `u16` index: the array is
    a struct member behind the pointer (`struct W { u32 w[256]; }* p; p->w[i]`) (003f5140).
  - Sorting records of 8 bytes in 0047xxxx: swaps are `__builtin_memcpy` of the record, not `=` (00471724, 2 lines left).
  - A `u64` flag word: `u64 w:38; bool f:1; u64 z:25;` read through a getter gives `rldicl; cmpwi` and is cleared with
    `rldicl/rotldi` (005f1aec); of a `u32`: `bool f() const { return (w >> 15) & 1; }` (00496e88 family).
  - `fn_00044d28` takes nine `int`s, the last three 0 (0063c7dc). `for (u64 i = 0; i != 31; i++)` for `cmpdi rN,31` (009615d0).
  - A pointer parameter compared with `cmpdi rN,0` in cr0 and used later through `clrldi`: `const N* n0`, then
    `N* n = (N*)n0` (00609f4c). `r = 1; if (cond2) r = 0;` after a first call gives an early `li r28,1` (004a9e90).
  - Two tests of one value kept apart (`cmpwi 1; beq; cmpwi 0; beq`): a getter `bool is(int k) const { if (v == k) return true; return false; }`
    used twice, and an `if` chain instead of `switch` (004c1968).
  - `sib = r ? r->b : id, r != 0` as separate assignments in `if`/`else` (00610bac); `if (l[0]) { for (p = l; *p; p++) ... }`
    puts the loop's constants after the first test (005f2bc0).
  - **Late-flag sweep pays** (29 Dec): every open draft once with
    `-fno-rerun-cse-after-loop`, `-fno-cse-follow-jumps`, `-fno-strict-aliasing`
    or `-floop-optimize2` on top of its own flags gave 5 exact in 7 minutes and
    many at 1 or 2 lines. `-fno-rerun-cse-after-loop` leaves the extra index
    copy of the linked pools (0055f2a8, 002344c4). Then a second pass with 25
    single `-fno-...` flags over the newer drafts.
  - Linked pool: element access as `E* g(u32 i) { E* a = e; return a + i; }`
    and the pool pointer as the function's own parameter give the original's
    multiplication in every round.
  - `extern bool g_...` instead of `u8` moves the load of a tested flag
    (0041a644). `i < s->n()` with an inline getter, or a `const int&`
    parameter, gives `cmpw i,n` where the field gives `cmpw n,i`.
  - A pointer field or return value is predicted non-null, an integer is not:
    the type decides which block comes first (005fb31c, 0063d350).
  - `cmpw` for two `u8` fields: compare through `int x = a.f, y = b.f`
    (sort predicate of 004405c0). `(b ? 12 : 9)` is `rlwinm ,30,1,31; rotlwi 2`.
  - A local struct on an 8-aligned slot has a `u64` member (0082fcb0).
  - **Shared cache class** (`src/game/x2_0022fb8c.cpp`): nine functions from its `clear()` (001ca100 0004d484 0005dd60 002000c0 002003a8 00200690
    00516798 00517270 0050f724). `u16 index(const cache_entry* e) { u16 i; if (e == 0) i = 0; else ...; return i; }` removes the threaded zero
    block; the value type (`u32` or a pointer) decides the order of `key=0`/`value=none`. In 0050f724 (6,760 bytes, nine caches in a row) the list
    is cleared field by field (`first`, `last`, `count`), not by a method.
  - `li r10,1; extsw r3,r10` with the store of the last call's result in between: `return inl(a, n) != 0;` over an inline function (004b05f4 004b0d24
    004b098c). A script-argument reader `u32 hs(Sv*& a)` that does `a++` in both branches gives their `clrldi r3,r29; addi r29,r29,8`.
  - 32 `stb` in a row = `__builtin_memset` of a `char[32]` whose address is not known to be aligned (005dcf18 005dd258, two-valued enum return).
  - `lwz; clrldi 56` instead of `lbz`, or a field loaded twice = the field is **volatile** (000fxxxx asset cache, 2012 and 20928).
  - Array offsets split into a multiple of 16 plus 0-15 (`addi r9,r9,80; lbz 14`) = separate `u8 a[30], b[30], ...` members (003ed07c).
  - 48 bytes cleared with `stvx 32; 16; 0` over one base register = `__builtin_memset(&st, 0, 48)` on an aligned struct (003a9ad8).
  - An `int*`/pointer return instead of `int` changes which branch is laid out first (`a && b` guards, 00528ea8).
  - `li r28,1; blt` = the flag is true for `<` (004aa3bc). An extra `extsw r3,r3` in ours: the original returns void (0018ce70).
  - **Array-constructor loop that counts down** (`cmpwi rN,-1; mr rM,rN; addi rN,rN,-1; bne`): the element's constructor is split over one more class
    level. With six or more stores in one constructor GCC rewrites the loop; with the zeroed fields in a base (`struct Z0 { …; Z0() : f0(-1), … {} };
    struct Z : Z0 {}; struct E : Z { E() { clr(0); } ~E() { clr(1); } };`) it keeps the original's form (0052d744, 006d18c8, 00066f70, 002ae80c; open: 003894a8).
  - **One `cmpw` with swapped operands in an array-destructor loop**: derive the element once more (`struct E40 : E { E40() {} ~E40() {} };`, 0052d744, 002aeb34).
    C1 and C2 (or D1 and D2) of one class can differ in just that compare. Try both aliases on each address.
  - Class with a pointer to itself at 268 (constructor fn_000bf7c0, destructor fn_000bf80c, fn_000bf800 from the destructor): write it with real virtual functions,
    `struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };`. An explicit vtable store comes out in the wrong order.
  - A landing pad that is missing means the callee cannot throw (stub with an `__asm__` body, or `throw()`); one that is there means it can.
  - **Transform of points** (00932b88, 00933c60): a vector class with constructor `VC4(float x, y, z, w)` writing through `float*`, used as temporaries.
  - Copy of a small struct as lwz,stw,lwz,stw = array elements, not named fields (003e6a34).
  - A zero in its own register beside other zeros: a `float` set to 0 (known; fz.py now tries it on every draft).
  - **Saved thread-pointer base** (`addis r29,r13,0` kept across calls): plain `extern __thread` (initial-exec, relaxed by the linker), not `local-exec`.
    `tpl.py -d` now shows the relaxed pairs as equal, as check.py does. Family with vtable base 01368068: about 20 open functions (000affa0, 000aad7c, 000a838c, 000a10dc ...).
  - Two locals in swapped stack slots: GCC sorts small aggregates by size, so the higher one is the larger or the more aligned (000affa0).
  - **Reference-counted handles (free through `fn_000f3500(0, p, size)`; 163 open EH functions, 370 KB, use them):**
    the count sits in a base class with an *empty inline destructor*: `struct Rc0 { volatile int n; ~Rc0() {} int dec()
    { --n; return n; } };`, `struct C20 : Rc0 { Se e[2]; operator delete }` (20 bytes), `struct C12 : Rc0 { Se e[1]; … }`
    (12 bytes: `addi r9,r11,4; addi r9,r9,4`), `struct Se { u32 a; Hb h; }`. The empty destructor gives the extra landing
    pads (`b` without a `mr`) and their order. Exact: 0008f474, 0017555c, 002cbfb8, 000c5d98.
  - Destructor of a class that has virtual functions but a *non-virtual* destructor stores its vtable through a
    `clrldi`-extended base pointer (002cbfb8). Plain `~X` with `virtual void v();` in the base.
  - Member objects: a nested member's address is kept in a register (`addi r28,r27,6432`, then `lwzu r3,144(r28)`) when
    the *last* members are inside the nested class too; an own destructor body (`if (f != -1) close(f);`) rather than a
    member class for the first release settles the last line (002b97b8, 002ba07c, 002b9c10 = D1, D2, D0).
  - Havok-derived classes (vtable base 01368068): base `R00 { virtual ~R00() {} }; R0 : R00 { u16 sz, rc; R0() : rc(1) {} }`,
    class `operator new`/`delete` through `tls_00bdd1b0_0` (declared plain `extern __thread`), constructor parameters that
    are only passed through must be declared; hkArray `{ T* d; int n, c; }` with `c = 0x80000000`. Exact: 000a838c,
    000aad7c, 000affa0, 000afba0.
  - `const T& x = o.accessor();` or `T* x = ar[i];` swaps two spill slots four bytes apart (000a838c).
  - A second zero register for some `stw` is a float `0.0f`; member types (`bool`, pointer, float) decide the order of zero
    stores: a random search over member types finds them.
  - Constructors of the 0135dbe0 family: zeroing 16 or 9 words by hand in an inline `clr()` (not `memset`) gives `stwu 0; stw 60; 4; 8 ...`. Still open: 005e3250/005e341c .11, 006134a8, 006779c4, 00678e6c,
    00677aac .04, 0060b09c, 006847b8, 0067a6e4/0067a820.

- **Fern, Havok functions looked up by their strings in fnv_decomp (2026-12-28, 22:00 landing)**
  - **Solved** (Havok flags, `src/game/hk3_ADDR.cpp`; 00c82158 is `o3_`, -O3 animation library; 56 functions in two hours, 28 an hour, 600 to 1,300 bytes most of them):
    00c82158 00c9aa48 00c9af34 00cd9d38 00d14ad0 00d1d3cc 00d81338 00d816d0 00d8e6d0 00db3b00 00db3fe0 00db44d8 00db6a70 00db7928
    00db7de8 00db8178 00db84e0 00db8860 00db8bb8 00db8f60 00dbabbc 00dbb1fc 00dbb6d0 00dbb990 00dbf2b8 00dbf88c 00dbfb04 00dc0120
    00dc0764 00dc0a88 00dc5248 00dc7028 00dc7510 00dc79d8 00dd14a4 00de82d4 00de858c 00de88c8 00dffdb8 00e00180 00e07e50 00e08168
    00e0a8f8 00e0acc0 00e36c38 00e520d8 00e7a508 00e7a718 00e7a900 00e8a728 00ee0750 00f785e0 00f9cf58 00fcca58 00fdde6c 00fdfc90
  - **Unfinished drafts in the ranges now reserved for outside contributors** (sound library, graphics engine, malloc): on the branch
    `claude/gallant-ramanujan-mn3yum`, `docs/research/fern_wip/` and `docs/research/fern_wip/havok/best/`, named by address (`ls | grep 00a4a29c`).
  - **What paid**: `fnvs.py` (branch, `docs/research/fern_wip/havok/`) lists, for every open Havok function, the strings it loads and the function
    of the public repository momusdigital/fnv_decomp that uses the same ones (timer names, assert texts, class names); `ref.py NAME` prints it. The
    source there is for another compiler and version, so only structure and order carry over; written again in the `so.py` style and
    credited in each file. One core often serves four agents (get closest points, penetrations, cast, and the flipped forms).
  - Error text written into a raw buffer (00c9af34): `char wm[32]` with the writer placement-new'd in it. `if (!f())` instead of `f() == 0` drops the
    branch hint (00e520d8). Two pointers to one array: `SB& a = b; a.cl()` (00cd9d38).
  - `const T& jr` as the parameter and `Jo* const j = (Jo*)&jr` gives one `mr` and a late `clrldi` (00e36c38). Array built through a pointer to raw storage:
    `u32 nb[3]; Ay& n = *mka(nb)` (00e36c38). A body's sweep as a sub-struct `const Sq& n = o.s` (00dd14a4).
  - Memory check of the watch dog as a member function, critical sections as static functions without arguments (00e0a8f8 00e0acc0).
  - A virtual call on a member object is devirtualised; go through a getter returning the base pointer (00f266fc, open).
  - lvewx + vspltw of one stack word = GCC's own expansion of a vector literal with four equal variable floats: (V4){x, x, x, x} (temp slot highest). Not vec_lde.
  - pointer IV kept as old/next pair ('mr p,next' at the latch): write p = &base[i + 1] in the for increment, p itself being the used pointer (00c82158 9 -> 0). A type test inside a loop as switch(k){case 2:} lays the body inline with bne. Local buffer from thread memory: 00fcca58 has LocalBuffer + setSize shapes (0/0 at first run).
  - so.py ignores the nop after bl: a call without nop to a far address = callee emitted in the same file (linkonce member of another module's template); define a noinline stub_ADDR there (00c82158 = animation library at 00b6xxxx, -O3).
  - -O3 (strict aliasing) keeps two block-local structs of different types in separate stack slots; the same type shares one (00c82158: one sample struct with void* members for vector and float tracks).
  - only an alignment nop left (-O3): put (address mod 16)/4 nops minus the stubs' words before (00c82158).
  - vector fill loops that reload the value from the stack each time: vec_ld(0,(const V4*)src) inside the loop (00e364e0; 8/12 left, scheduling only).
  - hkString::memCpy4 inlined with a constant count = loop *(d++)=*(s++), completely unrolled: each destination word gets its own address register, the last two share one (00ee0750). fnv_decomp usually has the function under its Havok class name: grep a string or member first.
  - 00e364e0 parked at 8/12: argument types of the call do not change the clrldi order (s17.py 1).
  - 00d95ec0 parked 14/28 (tail schedule of the triangle constructor; radius as const float&, HD: k reassigned after pt(k)).
  - fnvs.py (new): lists for each open function the strings it loads and the fnv_decomp function using the same strings (fnvs.txt, 116 with a counterpart). 00d1d3cc (computeMemberSize) 0/0 at the first run, 00ee0750 (addToiEvent), 00e7a718 00e7a508 00e7a900 (agent machine statistics) within half an hour.
  - loop entry pointer declared OUTSIDE the for, its end computed from a const copy `e2 = e` (00e7a718 1/17 -> 0; `add r31,r31,r0` operand order too).
  - infinite outer loop with the refill block reached by goto (`goto re; pr: do {..} while; i++; re: {..} goto pr;`) gives the hoisted constants in source order (00e7a508).
  - switched value through an enum/u32 getter: no extsb before the bit-test shift (00e7a900).
  - transform rows read through `const V4* z = (const V4*)&t; a = z[0]..z[3]` (all four, then stored) give base registers r9/r11 for the 16/32/48 offsets; through a struct member they use r0 (sphere-triangle agents 00dbabbc 00dbb6d0 00dbb1fc 00dbb990).
  - castRay output of the AABB phantom: `const Ay& o = ov; d* const p0 = o.d; const int n = o.n; p = p0` + rows r2 before r1 (00dffdb8 00e00180).
  - shape-collection static agents (00db3b00 00db44d8 00db3fe0): `for (k = first; k != -1; k = next)`, agent table lookup inline.
  - open: 00dbae60 0/8 (a/b swapped r12/r20), 00d86af8 12/28 (loop bound load scheduled before the zero-trip test).
  - so.py bug: parallel runs of one address with the same SEED shared temp files (fixed: pid in the name); earlier conclusions from such runs are unreliable.
  - capsule-triangle agents (all eight 00db6a70 00db7928 00db7de8 00db8178 00db84e0 00db8860 00db8bb8 00db8f60): both vertex sets through one inline `tpc(out, tf, v, n)`; two exits that both end in the same virtual call: write `if (..) return;` in each branch and one call after the join (a call per branch is hoisted by the scheduler first and does not merge the same way).
  - convex-list getClosestPoints 00dc0764 00dc0120 (matched), 00dbef98 00dc0448 (0/10: base vtable and &x swap r16/r17). `w` of a vector that is stored as `12(rN)`: `((Fw&)v).w` with struct Fw {float a,b,c,w;}, not `((float*)&v)[3]`.
  - linear-cast input (172 bytes, copied with memcpy(…,172)): `struct In {…} __attribute__((packed, aligned(4)))` with `In t __attribute__((aligned(16))) = i;` when the copy is nested (00dbfb04 00dc0a88); a derived `struct Ti : In { Ti(const In& i) : In(i) {} }` works for a single copy (00dbf2b8 00dbf88c) but copies twice when nested. `const Wn& p0 = i.pt; const V4& p = p0.q;` for the path.
  - stored vector w read with a register-held address (`lfs f0,12(r31)` with r31 = &o): `*(float*)((u32)&o + 12)` instead of a struct cast (00de82d4). GSK solver object: Gk{da,db,mb,ma,c,d as 16-byte ints; W va[12], vb[11]}.
  - 0 wrong / registers only can hide a wrong base pointer (a.m instead of b.m, 00de88c8): the instrumented solver naming two swapped parameters is the hint. Two float splats: slot order = declaration order, so a local `UF um;` declared before the inline splat takes the higher slot.
  - two timer commands in a row (`tl(..); tm(..);`, first `ble` jumps over both, second has `ble-`): the space check is an inline function returning hkBool (`static inline hkBool ah(MSt* s) { return s->m_48 > s->m_16; }`); as a plain comparison the TLS pointer is shared and gets a `clrldi` (00de858c).
  - two registers for one pointer parameter (`mr r22,r31` next to `mr r27,r4`): a `const Base& ca = *A;` local passed to one callee while the comparison uses the pointer A (00e07e50 00e08168, `getClosestPoints`/`getPenetrations` over the broad phase). In-place array: base class with ctor `(st, 0, N | 0x80000000)` and the dtor in the base gives the `8(r18)` reads.
  - a loop entered by a jump to its test with the invariants ahead of the first test: `K: if (i < n) { …; i++; goto K; }` (00d86fa8 list-shape ray cast, 2/4 left: order of the bottom compare). Out-of-line `Et` timers at the end: `if (lo < 0) { tm; return false; } …; tm; return true;` (00d8e6d0 convex-vertices ray cast).
  - height-field agents (00dc5248 00dc7510 00dc79d8 00dc7028, one core, fnv_decomp hkpHeightFieldAgent): stack allocator inline `as(n)`/`ds(p)` on the thread memory (16 cur, 24 base, 28 end; virtual slots 6/7 for overflow); transform rows copied with `tin.c0.q, tin.col(1).q, …`; the sign loop needs `((const float*)h)[3] < 0` with `h++` last in the body.
  - shape collection ray casts (00d816d0 00d81338): `this` is Shape plus container base at +16; the container calls go through a pointer of the derived type (`const Sl* const C = this`), so the vtable is read through the object while the argument is the adjusted pointer.
  - pair jobs (00fdfc90 fnv_decomp hkCpuPairGetClosestPointsJob): the implementation takes only the job pointer and reads its fields first (`cm`, `n`) before the locals are built: that decides whether the base vtable load comes before or after them. Loop over `char* cu = (char*)cb; … cu += sizeof(Cm)` gives `lwz r0; mr r29,r0` + separate `addi r30,r29,20`. 16-byte padded pointer as `union { T* p; u64 a; }; u64 b;` copies with two `ld`. Atomic add: `int r, t; do { r = (int)__lwarx(p); t = r + v; } while (!__stwcx(p, t));` gives `add new,v,old`.
- **Fern, Havok with lists of alternatives, and wrong constants corrected (2026-12-28, 20:00 landing): 41,764 -> 41,820**
  - **Solved** (Havok flags, `src/game/hk3_ADDR.cpp`, 56 functions, 360 bytes each on average, in about two and a quarter hours, 24 an hour):
    00c89dd8 00d2faa4 00d73708 00d73fd8 00d89748 00d8b0b4 00d928d8 00d93110 00d961e8 00d9fa50 00da1274 00da143c 00dfd564 00e55770
    00e57cbc 00e5a088 00e5a520 00e5b5d4 00e5ba2c 00e5ede4 00e60cb8 00e89660 00eb7cbc 00eddd60 00f06330 00f40ba8 00f538a8 00f543e0
    00f58a20 00f5c558 00f7d5c8 00f7d770 00f7dc90 00f7dea0 00f7e090 00f7e1e0 00f7ec30 00f82d28 00f82ec8 00f8c3d0 00f9b7e0 00fce0c8 00f93080 00fd0cf8
    00fd0d94 00fd6de0 00fd7ed0 00fd9838 00fd9a70 00fe9748 00fe98ac 00fe9a90 00fe9be0 00fe9d7c 00fea930 00ff17ac
  - **A match did not check the constants, and about 30 landed files had wrong ones.** `check.py` and `try.py` compare the instructions
    and skip the TOC slots' contents, so `0.5f` in place of `63.0f`, a wrong string or the wrong global still says 100 %.
    `tools/research/tocvals.py src/game/x.cpp ...` compares what each TOC load reads (floats, vectors, strings, addresses). Corrected here, all still
    100 %: hk3_00cc5700 hk3_00d2385c hk3_00de0408 hk3_00e58728 hk3_00e60e60 hk3_00e68d28 hk3_00f9a088 hklock_00e3a8d0 hklock_00e3aaa8 hklock_00e80cb0 hklock_00e88f18 hklock_00e89040 o3_00aeccfc o3_00b563ec o3_00b56b98 o3_00b64940 o3_00b7a798 sg_00a7ed18 sg_00a9dde4 sg_00aa874c sg_00c69050 sg_00c691f8 sg_01027044 sg_0102a9c0 sg_01041e90 u1_00ad0184 u1_00ad6d08 u1_00ad6ef4 u1_00ad8d6c u1_00ad90a8 u1_00ade8f8.
    Left: tables of game data that are placeholders on purpose (sg_00a586d4, sg_00a880cc), and the string or address differences it still
    lists in 00c98920 00c98cc0 00c99038 00dd32fc 00de14d8. **Run it on everything you match.**
  - **`so.py` (branch, `docs/research/fern_wip/havok/`) is what paid**: write the function once in the fixed vector style, put `<NAME>` where
    you hesitate, and give each name a list of forms: `solve('00f538a8', 'mangled', src, NE=['a*b','b*a'], ...)`. Random starts and coordinate
    descent over the lists, score 10 * wrong + moved lines. `sbs.py` prints target and draft side by side.
    Most functions took two or three rounds of new forms.
  - Forms: an entity found from a collidable by an offset held in the collidable (00f40ba8); a transform copied by loading all four rows first, then storing, and
    a normalise split round a test, length first and scale inside the `if` (00f3f9ac, 00f54030); a virtual call's result read as `v[0] v[1] v[2]` through one pointer, not as three members (00d961e8);
    shared tails of a `switch`: write each `case` with its own body, `case 24: x; return 0; case 26: x; return 0;` lets GCC merge them in the original's order (00e559b8, 11 left);
    several members zeroed at the start: which ones share a register follows the order of the statements, scan it (00f8c3d0);
    a value stored and then read again as `o->n` each time, never a local (00f543e0); a named reference to one array element before the other decides which index register comes first (00f538a8).
  - An extra `mr` of a parameter outside a loop is a conversion between integer and pointer: the key of a string map is a `u32` parameter, hashed by
    address arithmetic and stored as `u32`, and only `strcmp`'s argument is the cast (00fce0c8 3 and a register -> 0). Which register a pointer
    parameter gets: pass it to the inlined body as `T* const& o` (00f9b7e0 7 and registers -> 0).
  - Slots: an outer variable declared before a nested block takes the highest slot, the block's temporaries the lowest (00f82ec8); variables are otherwise sorted by size, smallest first.
  - **Open, close**: 00f3f9ac (0 wrong, two registers), 00e5d1fc (one stack slot), 00fcd128 (0 wrong, registers), 00fe9efc (10), 00f9c170 (one `add` operand) and 00f9c3b0 (6), sisters of 00f9b7e0, 00e559b8 (11), 00f54030 (18), 00e3b6d8 (18), 00e67210 (20), 00d73d20 (23). Best sources in the branch's `havok/best/`.
- **Fern, Havok vector functions as methods (2026-12-28, 18:00 landing)**
  - **Solved** (Havok flags, `src/game/hk3_ADDR.cpp`): 00c8a870 00c8ae3c 00cc0904 00cc09dc 00cc0ca4 00d7cc68 00d802f0 00d86e08 00d87470 00d8a638 00d8b37c 00d8e9e8 00d93b88 00d9fc18 00da05d0 
    00de2964 00de4f68 00de5b18 00decc38 00ded3d8 00e01db4 00e58398 00e58728 00e61ed8 00e67418 00e70b50 00e896cc 00f77a38 00f77f78 00f7c428 
    00f819d0 00f9b6e4 00fc50d0 00fc5218 00fd1408 00fd1ee0 00fd20d4 00fd4324 00fd4498 00fe5938 00feb868 00ff1ca0.
    From 15:30 to 18:00 UTC about 12 matches an hour, 300 bytes each.
  - **Rewriting an old vector draft in one fixed style beats any search on it**: a struct `W { V4 q; }` whose methods (`sub add mul4 mul crs dot3
    setf`) read their operands through `const W&`, a matrix with `col(i)` returning a reference (first column read directly), box centre and
    half extents as methods of the box. `docs/research/fern_wip/havok/pm.py` on the branch has the text. 00d8e9e8 47 -> 0, 00d86e08 60 -> 0,
    00f77a38/00f77f78 99 -> 0, 00f819d0 86 -> 0, mostly at the first run.
  - **Kinds of vector constants**: masks and permute patterns are literals returned from an inline function (`static inline B4 pa_() { const B4 z =
    {4,5,...}; return z; }`), not extern globals. 0.5 and 1.0 differ per file: `extern const V4`, `extern V4`, a float array read through a
    cast, or a literal; it decides reloads and registers (00ded3d8 144 -> 0, 00d802f0 10 -> 0). `vck.py ADDR FILE` tries every combination.
  - Cross product: `const V4 X = vec_madd(perm(a,pa), perm(b,pb), 0); q = vec_nmsub(perm(a,pb), perm(b,pa), X);`.
  - Point transform `r = madd(splat(v,0), c0, c3)`, then c1, c2. Quaternion product, rotation by a quaternion: 00f77a38. Fast normalise of
    four quaternions at once: 00f7c428. AABB of a box, of a transformed box, of a list: 00d8e9e8 00d86e08 00de5b18.
  - `x == 0.0f` gives the zero that is stored as an integer and loaded back. 4-bit fields read through `u8` locals give `rldicl ..,60,60`
    (00f9b6e4). Array push of a float: `int k = n; d[k] = t; n = k + 1;` (00e58398). A stepped pointer `T* p = d; p += i; T& e = *p;` swaps
    the address registers (00f819d0; `ixp.py` tries it at each subscript).
  - `fabs` is an inline asm on floats (`__asm__("fabs %0,%1" : "=f"(y) : "f"(x))`): the value is computed where it is written, not
    sunk into the branches (00e58728 17 -> 2, 00c8ae3c 63 -> 0). Last add operand: `isq(const V4& l)` (`crf.py`).
  - Only stack slots differ: write one inlined helper out in place (00fd1408 94 -> 0).
  - An address like `addi r11,r9,4; clrldi; lfs 0(r11)` in straight code means that the reference is used twice (00fd0bd4, 00e89540).
  - **Open, close**: 00f03e80 (3), 00d738a8 (4), 00cc0700 (6, colours), 00c894f0 (8, `fcmpu` operands), 00d8e31c (14, one more dead register),
    00d81e54/00de1270 (40, two vector registers swapped), 00d8bec8 (24), 00f000d4 (23), 00fd0bd4 (24), 00e89540 (27).
    Best sources in the branch's `docs/research/fern_wip/havok/best/`.
- **Fern, Havok classes that come in two copies (2026-12-28, 16:00 landing): since 41,509**
  - **What**: functions over 300 bytes that exist twice with the same instructions (C1/C2 constructors, D1/D2 destructors, activate/deactivate
    callbacks). Written from the listing on one preamble, then coordinate descent over its slots. Solved: 00e53208 00c86b80 00f57a50 00db4e78
    00dda438 00f9a088 00d82aa8 00e04148 00e6bb40 00fc85f0 00d74f50 00d87da8 00d8ff90 00fb5628 00fb5a50 00d191a0 00d19640 00d1c8f0 00d11bc0
    00cc5700 00ced9a8 00cedb60 00c95134 00fc66b0 00de0408 00f38c28 00f39048 00f39468 00f77318 00e394b0 00e39910 00efabf0 00f39968 00e030f8 00e61cb4 00e61da4 00f6c15c 00d11310 00f47328 00df32f0 00c8a40c 00eef7f4 and their twins.
    About 8 matches an hour, 700 bytes each (FIOS: about 12 an hour, 150 bytes each).
  - **Label shift** (`lcp.py`, in the branch's `docs/research/fern_wip/havok/`): GCC's PRE hashes the names of string labels (`.LC<n>`), and with
    them the order of hoisted TOC constants, their registers and spill slots. A placeholder function `stub_lcp_...` with k string constants in
    front shifts the numbers. When only such slots are left, scan k = 0-60: 00d191a0 (1), 00d19640 (31), 00d1c8f0 (15).
  - **`const&` on the parameter of an inline helper** swaps the operands of an `add` (`crf.py` tries every one): 00d11bc0 00d191a0 00cc5700.
  - **Reading a member through another struct type** (`((const Sx*)this)->m_40`) keeps `r3` and the order of loads (`vwt.py`): 00ced9a8 00c95134
    00fc66b0.
  - **Array members of one class have different element types** (`clt.py` gives single members their own copy of the class): GCC keys memory
    expressions by the field's declaration, so two `hkArray<int>` members and an `hkArray<int>` beside an `hkArray<char>` schedule and allocate
    differently. Constructors 00e030f8 (12 to 0), 00e61cb4 (79 to 0), 00f47328 (26 to 12).
  - **Statement order in constructors by hill climbing** (`oclimb.py`, `oca.py`: moves, swaps, blocks of statements): 00f47328 (12 to 0 in 40 s).
  - **`this` passed as its base class** (`p->init((Base*)this)`; `pct.py` tries pointer casts on every argument): 00e61da4 (14 to 0).
  - **A byte zero that does not share the word zero's register** (`li r0,0` beside a live zero) means a 16-bit zero was stored before it, even one the
    compiler removes later: 00f6c15c.
  - **A store written twice**: the last statement of a constructor is scheduled early; when the original does not do that, a duplicate store that GCC
    removes after register allocation follows it (00df32f0: hkpEntity's constructor; fnv_decomp's member names helped to read it).
  - **Matrix columns are named members** (`hkV a, b, c;` reached through `(&a)[i]`), not an array: 00c8a40c (46 to 0). `arn.py` tries it on every
    array member.
  - **An uninitialized register as an argument** is an empty struct passed by value (00d11310, hash operations of a map).
  - **hkArray's reserve helper as a free function** `rsf(void*, int, int)` instead of a member: one zero-extended address serves both calls
    (00d74f50 00f77318). The member form gives two.
  - **A member in its own base class level**: `struct S0 : RO { u32 m_8; }; struct Sh : S0 { int m_c; }` moves the constructor's stores
    (00de0408 00d8ff90 00cc5700).
  - **One declaration per thread-local variable**: two declarations with different types load its address twice (00f38c28).
  - **Recursive destructor inlined once** (00f38c28): GCC inlines `delete child` one level when the body is within its size limits. Dead constant
    branches in the size-to-row helper give the size. The second copy calls the first without a `nop`: a local placeholder `stub_00f38c28`.
  - **`dst->begin()` written out each time** instead of a variable: GCC makes the copy itself, after the other loop variables (00e7ca30).
  - `getSize()` in the shift loop of `removeAtAndCopy` turns the first compare round (00e394b0); handles as temporaries give the original stack
    order (00d191a0); a float member set to `0.0f` uses its own zero register.
  - **Open**: 00e7ca30/00e7cf50 (10, r8/r10 in the second pool get), 00d1c410 (8, two spill slots), 00dc2200/00dc25ac (8, r16/r17), 00d15d30 (6),
    00fd5730 (4), 00cdb170/00cf2600 (registers), 00fc5e80/00fc6298 (block order of the fill in `setSize(n, v)`, one loop counter),
    00df1bf0/00df2058, 00e5c8e4/00e5ca98. Best sources in `docs/research/fern_wip/havok/best/`.
  - **Parked**: collate do_transform 0104ebb4/0102f4b8 (1,900 more forms and a random sweep: no change), 01023548 (94).
- **Fern, the C++ library's money facets (2026-12-28, 14:00 landing): since 41,271**
  - **Solved** (`-O2`, `include/wkc2_xstring.h` with `XS_INS`, `XS_MY2 2`): `_Getmfld` 01051358 (10,752 bytes) 01034b60, `_Putmfld` 0104f854
    01037b64, `_Fput` 01040308, `_Getffld` 01043160 0103933c, 01048660. 0.35 % of the code.
  - **A `bool` used for two purposes** lets GCC hoist its zero-extension; give each purpose its own variable (`_Getmfld`: `gb`, then `bad`).
  - **Destructor inlined on the normal path and called on the exception path**: a local string type without a destructor, plus a guard object
    whose destructor tests a flag set at the end of the scope (01051358).
  - **`while (!(++f).eqx(l) && ...)`** shares its first increment with the loop's. `127 <= (unsigned char)c` is a plain `cmplwi 126`.
  - `use_facet`: the inlined ctype lookup needs the pointer kept as `const Ct*` and registered as `Fb*` (narrow), `const Fb*` twice (wide).
  - In `for (u32 n = 0; ...)` with a second variable, the order of the declarations is the order of the two `li`.
  - **collate do_transform 0104ebb4 0102f4b8, not solved** (352 of 353 instructions, 7 lines differ by kind): the size test in the loop and the one in the
    last `resize` have their operands in opposite order, else GCC drops the second. What gives that: `_LStrxfrm` counts in `u32` and
    returns `int`, `const int& k = lxfrm(...); c = k; if (s.size() >= (u32)k) break;`, outer count `int`, `while (c != 0)`, and
    `resize(int n) { if (m_n >= (u32)n) erase(n); ...`. Left: one extra `mr`, and the exit's block order, which an "early return" prediction decides.
- **Fern, the C++ library's locale facets (2026-12-28, 12:00 landing): since 41,158**
  - **Solved families** (all `-O2`, `include/wkc2_xstring.h`, options guarded): numpunct/moneypunct `_Init` 01042f04 01032698 0104a720 01031c64;
    `_Maklocstr`/time_get init 0103235c; collate do_compare, string `replace` 0104b044 0102cd04; time_put::do_put 0105618c 01032ea0;
    time_get::do_get_time 0104e08c 0102f0a0, do_get_monthname 0104b6ac; money_put::do_put 01054970 01055770 01042770 0103fdec;
    money_get::do_get 01053d58 01037248 01054074 01037570; num_put::do_put(double) 01041e90 01042300; `_Getint` 0104beb8 0102dda8;
    collate do_compare (wide) 01031774; do_get_weekday 0104e458; num_put<u16>: do_put(bool) 0103b7fc, `_Iput` 0103c018;
    num_get: do_get(bool) 0103f628, `_Getifld` 0103d110 01045e98; time_get::do_get_date 0104cc04 01030220.
  - **The C library is declared `throw()`** there: strlen, localeconv, memmove, memcpy, wmemcpy, vsnprintf, sprintf, memset. It changes the
    schedule and, inside a clean-up region, the block layout.
  - **The limit on inlining into one function** (large-function-insns): near it some copies of a destructor's `_Tidy` are inlined and others
    called. An always_inline `pad_()` of dead arithmetic reproduces it (only its size counts, 550-800 statements); which copy is left out
    depends on the destructor (`XS_DTK`, `XS_DTD`, `XS_DTJ`) and on which members are always_inline (`XS_AI`, `XS_AIE`, `XS_AIG`).
    `padt.py` and `aisr.py` in the branch's `docs/research/fern_wip` sweep both.
  - **Dead statements shift GCC's value numbering**, and with it operand and comparison order: `{ int k_ = a + b; k_++; }`, or `if (0) ;`
    before an `else if`. `deadst.py`/`dsq.py` (same folder) try every statement boundary: 00ab5204, 0104b6ac, 0104e458.
  - **Naming one or both sides** of a comparison or a sum closes many near-misses whose only difference is an operand order: `nmb.py` (same
    folder) tries every one of them: 00a43938 (`u32 a = m, b = (u32)s;`), 00a93978 (`const int& z = 0; if (c < z)`), 00a7a434.
  - **`cmpw a,b` against `cmpw b,a` when one side is kept across a call**: GCC puts a variable before an expression. Give both sides a name,
    `(a_ = *f, b_ = mk(c), a_ == b_)`, and the order of the source stays (0102dda8).
  - **istreambuf_iterator**: `_Peek` must work through one `Ii* t = (Ii*)this;` and return through `to_char_type(int)`: `extsb`/`clrlwi` before the
    store and a second, extended copy of the pointer (0104beb8).
  - **`_Tidy` inlined in three clean-ups and called in the fourth** (0103d110): dead arithmetic inside `tidy` (`XS_TDW`) makes it the first to be
    dropped at the inlining limit, and which copy goes first depends on whether a constructor also uses it (`XS_FILLG 3`).
  - In num_put::do_put(bool) `_Lockit`'s unlock is not `throw()`, and the bool overload comes before the long one in the vtable (0103b7fc).
  - **time_get's `iostate` is an enum**: `st |= getint(...)` through an enum `operator|=` gives the `or r0,r0,r3` and lets GCC move the load of
    `t->mo` above the store. The iterator derives from an **empty base** (std::iterator): its assignment then copies the block whole (0104cc04).
    Two increments are calls in the wide copy (`incx`, 0102b48c).
  - 010579a4 is a linker stub to 00c2eef4 (string `_Tidy`); the wide one is 0102b77c. Copies a file emits are mapped to these.
  - `*st |= g()` loads `*st` first; `union { int i; u32 u; } o; o.i = g(); *st |= o.u;` gives `or r0,r0,r3` after the call (time_get).
  - `Z <= c` with a variable Z becomes `c >= Z`; `const E& Z` keeps it. Testing two spellings of one value (`Z <= *q && p[n] <= Q`) avoids the
    range test. `(E)0` index loops: `int o` in one of two loops moves the compare (0104b6ac).
  - **Open there**: 0102fb0c (4), 0104ebb4 0102f4b8, 010564d0 0105652c (tail call without `nop`).
  - **Dead end**: the order of equal stack slots does not come from an unstable `qsort` in Sony's cc1plus (all 1021 periods tried).
- **Fern, C++ library streams and Havok's small maths (2026-12-28, 10:00 landing): since 40,940**
  - **Streams, files, facets** (`include/wkc2_xstring.h`, options are guarded): `_Endwrite` 010264c0 01029e3c needs `memset` declared `throw()`;
    `eq_int_type`/`not_eof` take their arguments by reference (overflow 01025f88 01029930); the wide filebuf calls the string's `_Tidy`
    (010579a4) where the narrow one inlines it (`XS_FILLT`); facet constructors build `_Locinfo i("C")` inside, `_Locinfo` is 36 words.
    seekoff 01026e74 0102a7f0: the block that decrements the offset sits before its test (`goto`). seekpos 01026c7c 0102a5f8: `fpos_t` with
    `operator int() { return off + fp.a; }`, Dinkumware's `_FPOSOFF`.
  - **Static-init functions** match from real static objects: `_GLOBAL__D_` (r3=0, lower address) then `_GLOBAL__I_`; ios init, 0xbad-0xbba.
  - An empty loop in the destructor of the temporary string, C1/C2 clones that differ by the inline budget, and dead stores of the base's
    fields explain most of the string and stream constructors in 0xbae000-0xbbb000. Open: 00baf4d4 00bafa54 00bb41b4 00bb46bc (8, order of clean-up blocks).
  - **`bl` without a `nop` after it = the callee is in the same original file**: define it, or a `static noinline` function named `stub_ADDR`.
  - **hkMatrix6 and the 6-vector** 010212d0 010213c0 01021a20 01021b84 01021d70 01021ed8: `M6 t(in)` as a copy constructor; a braced block around
    the scale step swaps stack slots.
  - **k-d tree box query** 01022dc8 (recursive) and 01023df0 (its first level inlined): the leaf loop walks a `const u16*` to the key and reads the
    vector at `z - 3`. The mask table is one `extern const struct`, which lets GCC hoist the load. A **union type** keeps a value where it was
    computed (tree-ssa-sink skips it) and a local struct in memory. **Stack slots**: equal-sized locals are placed smallest first, then
    compiler temporaries (newest first), then named variables from the outer block inwards; so `const Nu& n = get(p);` and passing `V4(expr)`
    straight to the call move them.
    Open: 01023548 (94, `v5*.py` in the branch's `fern_wip`: the pointer of the leaf loop is set up after the `if (out)` test), then
    010230d8 01023918 01022538, and 01021080 (41).
- **Fern, neighbours of matched functions (2026-12-28, morning): since 40,810**
  - **Best source of quick matches**: for every open function, the *nearest matched function* by instruction text with registers and branch
    targets hidden (`docs/research/fern_wip/nnd.py` on the branch `claude/gallant-ramanujan-mn3yum`, list sorted by differing lines). Copy its
    source, change offsets and callees: about 60 functions. The scorer hides call targets, so check the callee names.
  - **A 4-byte struct or union passed by value** (`struct W { void* p; W(void*); }`) goes into its register with a plain `mr`; a pointer or
    `u32` parameter gets `clrldi`, an `int` `extsw`. `fn_01056a94` (string map constructor) takes such a handle: 00cf3c40.
  - **Builtin memory functions in the string class** (`XS_SYS` in `include/wkc2_xstring.h`): with strlen/memcpy/memmove declared as
    builtins under `__asm__` names, a move of zero bytes disappears. Three 836-byte string copies in 0xc6xxxx (00c65148 00c6a078
    00c6ab68); other users there are still open.
  - **Deleting destructors of a matched destructor** come from the same class once it has its own `operator delete` (00c98920 from
    00c98cc0: size field read as u16, class 13).
  - A pointer copied into a `u32` local and cast back at each use gives it its own register order (00c8f930 needed a `void*` array,
    010143c8 the `u32` copy).
  - `*(V*)((char*)b + i * 16)` keeps the loop's counter alive after an `alloca` copy where `b[i]` is folded (00a81994).
  - Two operand orders of a commutative instruction can depend only on how many declarations precede the function (period 1021):
    sweep 0-1020 dummy declarations when one `or`/`add` is all that is left (00f2cb08 best 4).
  - **`strlen` declared `throw()` but not builtin** in the C++ library's own string code: otherwise the copy of `this` lands after the
    stores (00bb1704, `locale::_Locimp`'s constructor, 960 bytes).
  - **The C++ library's locale code** (0xbb0000-0xbbc000) falls in series once the classes are right: `GS_LIB` in
    `include/wkc2_gstring.h` is the library's own string (strlen, memcmp and the C calls `throw()`, everything inlined), plus the lock,
    facet (`dec()` returns itself at zero) and implementation classes in `src/game/sg_00bb6d64.cpp` and `sg_00bb1704.cpp`. Functions
    of one original file call each other without a `nop` after the `bl`, so they must share a file here too (`python` one-liner: list the
    `bl` not followed by 60000000 or ld r2). Open: 00bb204c (null path of `new` must not become 0), 00bb8614 00bb8a9c 00bb95bc 00bb9b8c
    (all four differ only in the inlined runtime_error constructor: the original keeps raw copies of `this`), 00bb81c0.
  - **Sweep the number of unused `extern int` declarations** (1-60) once the diff is only one extra or missing `mr`: it moved 00bb75f4
    (2,356 bytes) from 23 to exact at 8 and 53-59 declarations (`docs/research/fern_wip/swp.py`).
  - **Local-exec TLS**: a thread-local *defined in the same original file* is `extern __thread T* v __attribute__((tls_model("local-exec")))`:
    `addis rN,r13,0` is recomputed after calls instead of kept in a saved register (00c8e940 00cc2e68).
  - **Statics of one file share one TOC slot plus an offset**: define them (`static void* a[10]; static s8 b[10];`) and use both in the helper:
    Dinkumware's `ios_base::~ios_base` 00badf98 00bae268 00bae118. Its locale code: `_Fac_tidy` 00bb0c8c, `_Facet_Register` 00bb0aa8, static
    initializer 00bb0db8 with 00bb0ee0 and 00bb0ef0.
  - **64-bit handle in an inline member destructor** (`unsigned long long h = (u32)this`): 00bde430 00c7b228 00c7c184. Plain integer handles
    (`u32 h = (u32)p; ((T*)h)->m`) closed many of the sorted-cache helpers (00bcea94-00bcff14) and 00a3103c.
  - **A second base instead of a member** gives `addi r3,16` with the vptr read at `16(r11)`: 00ddbe74. A struct that groups several members
    gives one combined base address in the destructor: 00cf2968.
  - **A parameter copied into a local** (`void r(int n0) { int n = n0; ...`) turns the operand order around (`add r0,r31,r0`): 00fd4578
    00fd54ac. GCC orders operands by SSA version only when a statement is folded again after copy propagation. Comparing with an expression or
    a cast (`(int)y == c.k`) fixes the order of a `cmpw`: 00df2bd8 00e80fb4.
  - `bool q = call(); return !q;` in a function returning `u32` gives `cntlzw; rlwinm; clrldi 63`: 00cda9b8.
  - **Only the D0 destructor is in the original**: GCC still emits D2 before it, which shifts the 8-byte padding at the end of a loop. The file
    then needs `-falign-functions=8` in `config/flags.txt`: 00f40450.
  - Cocktail sorts with other record sizes 00c23a2c 00c23fe4 00c238b0 (the last one needs a certain number of declarations before it).
    Sorted cache: 00c0463c (a direct member instead of the accessor). Copy constructors of vectors with the loop in an inline helper 00c36454 00c37664 00c326ec.
  - Open: 00d173d8 and 00d174d8 (string map pair, handle by value, the loop pointer must share the parameter's register), 00a544d0 (2),
    00b33ab4 (3), 00e02e80 (2), 01013e88 (24), 00b26b44 (4), 00c87c1c 00a5dabc (2), 00a41f6c (3).

- **Fern, block handles, cocktail sorts and shared buffers (2026-12-28): since 40,429**
  - **Allocator handle passed by value** (`fn_0002b48c` makes it, `fn_0002b8ec` frees with it): `struct K { void* a; u32 b, c; K(int); }`. Its
    first word must be a *pointer*: the alias sets of the three words decide the order in which they are stored. Solved the sorted
    cache's 00c030bc and the template "destroy, then free the block" (`p->~T(); fn_0002b8ec(k, q, 0)`, a free function with `throw()`): 00be792c
    00be7b04 00be7824 00be79f4 00c245b4 00c2cee8 00bda418 00bda1dc 00c26de0.
  - **Pools with parallel arrays**: set-up 00bdd8e8, tear-down 00bddfa8 (seven frees) and 00bde220. Which frees are written out and which go
    through a member helper decides the stack slots of the handles; list the slots (`addi r3,r1,N`) before looking at anything else.
    - Open: 00bde430 (18): `while (free() && Pb::init(c)) { allocate..; return 1; } return 0;` gives every slot. The call to `init` must come
      *after* the body in the source, so it sits in a loop condition. Left: `clrldi r28,r3,32` at entry instead of before the last test.
      00bde764 is the same class with a counted object.
  - **Cocktail sorts** 00c236ac 00c23e30 00c24268 (6, 16 and 24-byte records). The swap uses `memcpy` for all three copies: a builtin call
    makes GCC predict the branch as not taken and moves the swap behind the function. A swap out of line and a temporary
    kept in memory are the sign. Pointers from `&a[i]`, two separate `bool`s for the two passes. Open: 00c238b0 (21, 8-byte records).
  - **Shared buffers** (`include/wkc2_ref.h`): 00be0fa0 00be2538 return the handle by value. Assigning in a `set()` member keeps the
    pointer in a register over the volatile count. 00c2cab8 (destructor).
  - Several owned buffers in one destructor need *different pointer types*, or their `p = 0` come in the wrong order: 00bdb3ac 00bdb4d0 00c1691c.
  - An extra class layer with its own virtual destructor turned r11 into r10: 00bd4a28 00bd48d4. Destructor with four Havok arrays: 00bdd2c4.
  - A 16-bit and a 32-bit zero share a register only if the 32-bit store is written first. "Store, then load it back" is
    `return ++*p` on a `volatile int*`: 00c18864 00c18b50. Also 00c16388 00c334fc 00c2badc.
  - Automatic walk over the kept near-misses (types of members, parameters and locals, operand order, neighbouring statements,
    reference or value, accepting equal scores): 30 of about 400 came closer and one closed (00bdd8e8). Its compile must not use
    `-fpermissive`.
  - **Havok's number parsers** 00c9d710 00c9dd10 00c9e108 00c9ecd8 00c9e8e0 00c9e500 (int, short, u16, u32, s64, u64; 244 instructions, were in
    `hk_leads`). What decided: the text buffer goes to the helpers as an *array reference* (`const char (&b)[256]`), which gives `extsw` plus a
    frame address; the sign is tested outside `if (n)`; `setMark` returns a value (`li r4,64` before `mr r3,r31` at an ignored call);
    `__builtin_expect(neg, 1)` (a `beq-` on a flag test) keeps the early zero in its register; an *unused* `const char* p = b + i;` before the
    loop makes ivopts keep a pointer next to the index. In the 64-bit version all casts vanish, so its loop has one accumulator less. The operand
    order of `d >= base` changes with the position in the file: one function per file.
  - **Rigid body setters** 00df8a40 00df8c48 00df8e50 00df9058 (were in `hk_leads`): the original loads members through the zero-extended copy of
    a parameter (`clrldi r29,r30,32; lwz r3,8(r29)`) although the parameter itself would do. That happens when the variable is *not a
    pointer* (`u32 h = (u32)r; ((E*)h)->world`): GCC knows pointer registers are already extended. A second plain pointer serves the other uses.
  - Didn't work: destructors that clear six array views twice, 00bea0d8 00bea250 00bea3b0 00bea57c (the second clearing goes through a
    second pointer; the order of the four stores is off); slot tables 00c2c508 00c2be40 (69); intrusive lists 00bdac94 (60) 00bdafd8 (80);
    vector copies 00c36454 (12) 00c36200 (46); record copy 00bdd734 (49); 00c2c404 (2).
- **Fern, counted lists, small vectors and index pools (2026-12-28): since 40,337**
  - **The counted list of 0xbd0000-0xbdf000 is solved** (`include/wkc2_olist.h`; items know their owner, a power-of-two capacity is
    recomputed on every change): add 00bd0c80 and seven copies, insert before/after 00bd1a2c 00bd041c and nine copies, clear in the
    destructors 00bd0198 00bd0044 00bd02c8 00bd0dac 00bd0ef0 00bd103c, find and add 00bd2524 00bd3824 00bd3dcc, sorted insert 00bd2178
    00bd3450 00bd3a04 (235 instructions), the destructor of three lists 00bd12d0 (467). What decided:
    - *A null test inside an inlined helper* (`n != 0 ? n->owner == this : false`) that a caller already did: it folds away late, but its
      block had two predecessors, so `cprop-registers` does not carry the parameter's register into it. The sign is a `mr r11,r3` at
      function entry that is used only in a later block.
    - `-fno-cprop-registers` as an experiment shows whether a leftover copy comes from that pass.
    - *Empty classes between the class with `clear()` and the outer one* keep both vtable stores in an inlined destructor; an empty base with a
      destructor of its own (`struct E { ~E() { } }`) under a member adds the block boundary that stops constants being hoisted from the next loop.
    - Declaring a virtual function that is never defined before the virtual destructor keeps GCC from emitting the vtable.
    - `find(const L* l, ..)` instead of `L*` saves a register copy; `f(&k, &(const key&)key(p->k))` puts the temporary below the named one.
    - Open: 00bd3268 (14, `add` reached with a second copy of the list pointer), constructor 00bd07bc (35 of 301).
  - **Index-linked pools and binary searches at 0xc15000-0xc24000**: pool reset 00c15c70 and eleven copies, constructors 00c15d4c 00c15f14 00c1c568 00c1c878 (byte arrays cleared by an inline loop), free 00c15a68 00c15bcc 00c17410
    00c17c64 00c17e90 00c1bfbc, alloc 00c17b2c, searches 00c231cc 00c23264 00c232fc 00c23c88 00c23d20 00c23da8 (the half goes through its own
    variable: `int h = (hi - lo + 1) >> 1; int m = lo + h;`).
  - **`std::vector` of small elements** (`include/wkc2_gvector.h`): insert_n 00c2fec0 00c303bc 00c30a08 00c3175c 00c31f48 00c32b8c,
    `vector<string>::push_back` 00c393c0, `string(const char*)` 00c226e0, `_Tidy` 00c2eef4, a record's destructor 00c2f968. What decided:
    - *An iterator that holds a union* (`union { u32 u; T* p; }`, passed by value) is not scalarized: its load is not sunk, so a second register
      is copied at function entry.
    - An out-of-line cleanup function must be declared `throw()`, otherwise every call ends the basic block.
    - A struct with a `char` member conflicts with every alias set: member pointers are read again after each element copy (00c3175c).
      `u16 a[2]` copies interleaved, two `u16` members do not.
    - Two member vectors with different element types swap the order of the zero stores (00c2f968).
    - A few unused forward declarations (`struct user1;`) shift the declaration numbers and settle the last register ties.
    - Open: insert_n 00c38a88 (4 of 533, two operand orders), 00c30f04 (8, schedule only), 00c39560 (one `mr` missing), 00c3128c (66).
      Not started: 00c34560.
  - **Small functions of the same area** (0xbd0000-0xc30000, 24 of them): copy into a counted block 00be21dc 00be2890, owning-array destructors
    00beb3e4 00beb4f0 00beb5ec 00beb6f8 (`-fno-strict-aliasing`), free to the per-thread list 00bdc7c0 00bdc850, 00bd7500 00be17c4, 00bdd4ac 00bdd59c,
    00bd74b8 00bdeff4 00c1b99c, 00c1d694 00c1d71c, 00bd4064, 00bdf938, 00bd4118, 00c1ae2c, 00c2f8d8.
    - *A destructor that reaches the object through a union* (`union { u32 u; T* p; } x; x.p = this; ((T*)x.u)->n = 0;`) keeps stores that a
      second set of stores would make dead, and shows as a `clrldi` of an address the code already has.
    - *One empty class between two with virtual destructors* keeps both vtable stores next to each other (00c1b99c).
    - Open: 00c18dd4 00c190e8 (two-reference factories: 3 of 181, one zero is loaded again), 00c21cc8 00c220b4 00c21cfc 00c22110 (vtable chains: right
      stores, 12 in the schedule), 00be792c 00be7b04 (2), 00c245b4, 00bddd34 (3), 00bddcd4 (24).

- **Fern, std::map, the string class, factories and more caches (2026-12-28): since 39,833**
  - **The game's `std::string` and `std::map` are solved**: `include/wkc2_gstring.h` (string plus the library's exceptions) and
    `include/wkc2_gtree.h` (tree insert and erase, `Ref<N>`). Exact: growth 00bdf238, assign 00bd78d8, throwers 00be71bc 00bd8940
    00c22314, map insert 00be5108 00be68a8, map erase 00be5730 00be3954 00c04eac 00bd7d40 (640-712 instructions). What decided:
    `memmove`/`memcpy` declared as the builtins with an `__asm__` name (a zero-length one then folds away); `GS_GROW` = `grow` when
    the target calls 00bdf238, else `growi`; `always_inline` where the target inlined everything; placement new with `throw()`
    (gives the null check); one more inline layer in the caller (00c04eac), the iterator passed on as a `u32` (00bd7d40).
    A class member gives another prologue than an `extern "C"` wrapper that inlines it: name the member itself.
  - **Factories of the counted block** `Ref block* fn(const Arr* s, int k)`: ten copies of 97 instructions (00be1120 00be1474 00be192c 00be1c88
    00be1fe0 00be233c 00be2694 00be2ad8 00be2cd4 00bdf03c). The destructor must reach the object through a 32-bit address
    (`u32 q = (u32)this; Arr* a = (Arr*)q; if (a->p) ..`): it keeps the address in a register. Open: the two-element ones 00be0924 00be0d20 (41).
  - **Tree destructors** 00be33b8 00be2ed0 (`_Erase`), **quicksorts** 00cc1b40 00e2d910 00e00a60 00e3ced0 (shape read in the public
    fnv_decomp, credited in the files).
  - **More of the sorted cache:** inserts 00c02670 00c08d30 00bf1610 00bf243c, purges 00c05e94 00c06258 00c06d4c, 15 out-of-line `init`s
    (00c05afc 00c0661c 00c069b4 00bed1e8 00bf2058 00bed5ec 00beda04 00bf9a5c 00bfbd44 00bffb5c 00c009fc 00c0400c 00c0189c 00bedea8 00bee29c):
    - *Alias sets change the load order in a struct copy*: with pointers (or enums) for the middle members instead of `u32`, their loads move.
    - *A value of another type is not coalesced*: `u32 b = (u32)block->base; entry* e = (entry*)b;` keeps two registers.
    - Mixed packed and plain members (`struct { u32 v; } __attribute__((packed))` beside a `u32`) keep a by-value parameter in memory.
  - **Didn't work:** inserts 00c0bee0 (41), 00c0463c (4), 00bf700c (8), 00bfc224 (28), 00bf5754 and five copies (10); init 00c030bc
    (8, operand order in the array destructor); sweeps 00bff4b8 00bfdee4 00c01fcc 00bfed78 (registers only, 113).

- **Fern, the sorted cache's own functions (2026-12-28): since 39,763**
  - **One class template, about 35 functions of 1.2-3.4 KB** (0xbd4e7c-0xc0c000 and 0x53fbc-0x5199a0): `insert(key, value)` with
    `reserve()` inlined in it, `reserve(n)` with `insert` inlined in it, and callers with both. Exact now: 00bd4e7c 00bd579c 00bd60bc
    00bd69dc 00be8d74 00bec7f8 00c097ec 00c2ac0c 00053fbc 00055504 00057334 005199a0 00bee708 00bf0320 002063b8 (one-word and one-byte values), 00bf0c84
    00c0ab88 00c0b534 00c0a108 (structs), 00c0018c 00c0102c 00c03730 (counted references, `init` out of line), 00c07110 00c079f4
    00c082d8 00bef0f0 00bef9a0 (`reserve`), 0022fb8c (reserve 90, then load a script). Start from `src/game/sg_00bd4e7c.cpp`
    (insert), `sg_00c07110.cpp` (reserve), `sg_00c0018c.cpp` (references).
  - **What decided the last 10 instructions was SSA numbering.** `tree_swap_operands_p` puts the name with the lower version first in
    `a < b` and `a + b`. Names made by jump threading, `ch` and PRE reuse *released* versions, last freed first, so what small
    inline helpers leave behind decides the order. No declaration count changes that. What does: another shape of a
    helper (a reference parameter, a temporary, `while` or `for`), a second read through a `const T&` accessor, or a cast in the
    compare (`u32 i; (int)i < size - 1` keeps `i` first). `tools/research/fast/tdmp.py` dumps the tree passes, `frees.py`
    lists the names each pass frees and creates, `md.py` diffs with register numbers masked.
  - **Wrapper depth decided the last three** (00bee708 00bf0320 002063b8): the same helper called through one to four more inline
    functions that only pass their arguments on. Each layer uses a few names, so the free list turns. `wrl.py` adds the layers as search axes; try
    it on any near miss whose one difference is an operand order.
  - **How it was searched:** each place with several plausible spellings is one axis (about 15 axes with 3 to 40 forms), a climber
    changes one to four axes at a time and starts from the solutions of the copies already matched. A new value type was usually exact within
    a minute once its fields were right.
  - Field types show in the scheduling: a load that moves above the store of a `u32` is a pointer, a `u8` member makes GCC read
    other members again (it may alias), a `bool` does not. 64-bit members move a struct's stack slot to an 8-byte boundary; a pair of
    words copied byte by byte is `__attribute__((packed))`.
  - `max(count, n)`: `cmplwi r0,90; bgt` with `li r29,90` before it is `int m = 90; if (count > (u32)m) m = count;` (0022fb8c).
    The order of the stack slots of inlined temporaries follows `always_inline`: without it on `init` the order is release, alloc, free.
  - Left, with the differences that remain: 00c0463c (4: `cmplw` order of the loop after the `memmove`), 00bf700c (8: three compares), 001c15a0 (8: one compare, order of the first stores), 00203b00 and 00204d10 (17-19: compare order at the end of `upper`), 00bfc224 = 00bfce6c (28), 00bf5754 and its five copies (10, `docs/research/nearmiss_00bf5754.cpp`). Not set up: 0005bd60, 00057d9c, 00be2ed0, 00be33b8, 00be7c54, 00bf243c. The best drafts are in `docs/research/cache/`.
- **Heron, menu and UI setup functions by converter and search (2026-12-27): since 39,721**
  - **794 open functions (1.36 MB, 9% of the code) set up menus through the same API** (0x5c0000-0x91ffff). The lifter reads
    them right but writes them wrong in the same few ways, so `tools/research/menu/` (README there) rewrites the draft and searches
    source forms. Exact with little or no editing: 004c9a28, 000ff660, 006d8efc, 0071240c, 007246d8, 0072b610, 0070d5bc, 00715c5c,
    0074dff4, 007834e8, 008c8610, 0065d664, 007a5190, 0090f998, 0071ae60, 0063e37c, 0076bf40, 0076d21c, 00651d74, 007cc258,
    0071b8f0, 007068ac, 0077a14c, 0079c44c, 00738588, 0071b6d8, 00748af4, 0071aaac, 00746d3c,
    0066db4c, 007c16cc, 008cd3e0, 00911dbc, 00888040, 00917dc4, 008de560, 009065c4, 007a4f44, 007443ac.
  - The lifter invents extra last arguments from leftover registers (`fn_00048f90` has 6, not 7). True counts: `argc.json`.
    A literal last argument is real (`fn_00bcac80(.., 0)`).
  - `for (;;)` with an exit test in every branch is a plain counted loop after jump threading. A first round written out before the
    loop is `for (i..) { if (i != 0) {A} else {B} }` (0071b8f0).
  - A ladder `if (x != 0) { if (x != 1) ..` that is no `switch`: `int k = (short)x; if ((short)k == 0) .. else if` (0077a14c).
  - A table search ending at -1: `for (T* p = tab; p->a != -1; p++, i++) { int k = p->a; if (k == (short)x && p->b == (short)y)`
    with `u32 x; u16 y` locals (007068ac, 13 others).
  - `add r28,r28,r3; clrldi r5,r28,32` for index + call: one shared copy, `u32 k = i;`, used in a compare and in the sum (0079c44c).
    `(short)((int)i * 32)` gives `rlwinm`, `i << 5` with a 64-bit index `rldicr`.
  - A separate `li rX,0; stw` beside shared zero registers: that field is a float (`= 0.0f`) (00911eb4, 007b0888, 006086d8).
  - A 16-bit field behind a returned pointer: read it through a struct; `*(u16*)((char*)p + 2)` makes GCC add the 2 first (0079c44c).
  - `abs(a ^ b) - 1 >> 31` is `a == b` as a `bool`; the operand order of `==` decides the `xor`. `x & 0x7fffffff` clears a bit field.
  - A `u64` local for a value read before a store and passed after it avoids an extra `clrldi` (007068ac).
  - Prologue saves in another order: the type of an unused parameter (`long a2`, 00748af4) or a `bool` return (0071b6d8).
  - Same symptom, more often: flag bytes are `bool` members, not `u8` (007c16cc, 008cd3e0; 0077eff0 .044 to .006).
  - `char` padding in a struct can alias anything, so it changes scheduling and operand order. `bool z[404]` for the unknown bytes
    made 00911dbc exact.
  - `add r29,r29,r3; clrldi r5,r29` in one loop: the sum goes through an inline helper, `static inline u32 ad(u32 i, u32 c)
    { return i + c; }`, in every loop of the function (00917dc4), once with `-fno-tree-sink` as well (00888040).
  - `(((abs(x ^ K) - 1) >> 30) & 2) + 1` returned from several places: one exit, `return x != K ? 1 : 3;` (007a4f44).
  - The return type of memset matters: `void* fn_00bc2f30(..)` puts `mr r3` in the right place (0066db4c).
  - Operand order of `fadds`, `fmuls`, `cmpw`, `add` that no rewriting of the expression changes: the operands are sorted by when their
    values were made. Copy the parameter first (`float g = f;`, 008f7e2c) or drop a needless local (00378c64); in one of several
    equal calls `(int)f() + i` (0077eff0).
  - A draft that returns its first argument, or a call's result with an extra `clrldi`/`extsw r3`, is a `void` function (0012ce18, 0029246c).
  - `beq` over an early return to one store at the end: `switch (x & 7) { case 0: p->v = a; }` (0004f430, 0013388c).
  - `cmplwi n,1; mtctr; blt` with a constant 1 far away: `for (u32 i = 0; i < p->n; i++)` with the bound read from memory (0045d224).
  - Stores of 0 through two registers before the epilogue: one of them is a `bool`; then try every order (005eec78, 0047005c).
  - `(char*)F(..) + i` puts r3 first in the `add`, `(int)i + F(..)` second (0066db4c).
  - `FIELD(T, (char*)s + ((i << 2) + 112), 4)` is a member array `s->v[i]` (0072e2f0 .212 to exact, 007d0b3c .421 to .158, 0065dbc0
    .127 to .011). A raw `FIELD(u16, p, 6)` makes GCC hoist `p + 6` out of a loop, a struct member doesn't.
  - Clearing a bit with `mr r9,r31; lwzu r0,228(r9); rlwinm; stw r0,0(r9)`: `s->a228 &= ~2` on the whole word, not a bit field (00911998).
  - `fn_00048e64(WW*, u32, u32)`: the second argument is `u32` (006e49c4). `-fno-tree-pre` closed 007b4c50.
  - A float read from a stack vector that a call filled: `vec_extract(l, 1)`, not a struct member (003441b4).
  - `Q* q = (Q*)s; return &q->a[i];` with real member arrays, one per branch, instead of base + i * 314 (007b3238).
  - `rldicl r0,r0,33,63` on a 64-bit word: `(x >> 31) & 1`; the lifter drops the `& 1` (0041d890).
  - The same rewrites work on any lifted draft (00618858 .329 to exact by script): `tools/research/menu/README.md`, last section.
  - Rules found on ordinary drafts, each now a script form (README there): several branches ending in the same call with one argument
    different are one call with a variable (003781ec, 00379190, 003740b0); repeated tries are `if (S* r = f(..)) return r;` ending in
    `return 0` with a typed pointer, `void*` does not match (00467658, 00468f8c and four more); two branches with one ending
    (00305b30 .254 to .014, 0083e380, 0002ee98, 0079fc30); `if` chains as a `switch` (004665a4, 0038660c, 003864d0); `v = B; if (c) v = A;`
    (00579828, 0057993c); a member only read as `(short)` is `s16` (0086eda0); a `u8` result kept in a `u32` local (0023008c).
  - Open, close: 0077eff0 .006, 00715fd0 .009 (`cmpw` order), 006ddc6c .003 (one `stb`),
    00626cc4/006279fc/00627de4 .02, 005f72c0 .027 (last call takes 64 or 96), 006086d8 .05. 134 of the 794 don't lift: 27 `bdnz that is not a latch`, 23 `too much duplicated code`,
    17 `induction variable not stepped once`, 13 `loop test reads a variable before its step`.
  - **Tables made on first use** (`lbz guard; bne; ...; stb guard`): a real
    function-local `static` (never a guard byte tested by hand), with
    `static char pad[N]` in front (kept alive by a function returning it) so
    that the guard lands at the original's offset. `static u32 t[5] = {hash("STAND"), ...}`;
    a table with constants among the calls goes to `.data`, one without to
    `.bss`. Guards are 8 aligned, so the gap to the next guard gives the
    table's real size. Solved with it: 00164fd0, 00167328, 0016739c, 00149464,
    0006dfa8, 0094f6f8, 0094f76c, 0023847c, 0024438c, 0082e3b8, 008451d0,
    00218b4c, 0043b4e8, 003c31cc (returns an enum: `clrldi r3,r3,58`),
    004e99ec, 001d3d88, 005b2f40, 001590f8. About 60 more open functions have
    such a guard.
  - The text formatter's argument table (0007a2cc, 00bc8780) is
    `struct A { const char* name; int length; int type; int value; }` times N
    and then four colours copied from 014a54cc; give the struct a constructor
    per element (an aggregate initializer clears the whole table first).
  - A call through a table of member pointers: `(s->*tab[s->state].f)()` with
    12 byte entries `{u32; void (S::*f)();}` (0011d62c). No `clrldi` on an
    argument passed on: it is a `u64` parameter (008b37e4). `bool` bit fields
    for `e->f && e->g` (00325718).
  - More forms found by hand (28 Dec, second half):
    - `ld; rldicl N,63; cmpwi` on a flag in a `u64` unit: `u64 f:1` read through `inline bool B(int v) { return v; }`
      (00509044, 003240e0, 0083e518; `build/heron/bw.py` = `tools/research/menu/bw.py` tries it on a draft);
    - a constant at an offset in the file's read-only block (`toc r9=X; lwz 1472(r9)`): put `static const u32 pad[n/4]`, returned by a
      function, in front (006ca96c, 006c93e0). `char t[256] = "help_page_0"` is a short copy and a `memset` of the rest;
    - three floats set into a `vector float` through an inline setter, read back with `vec_extract` (003443e0, 00157208);
    - a struct with several parts zeroed by `= {0}` starts with a `std` or `stvx` (0014467c); a frame 24 bytes off is an array's size;
    - `cmpw r5,r0` against `cmpw r0,r5`: a copy of the parameter in a local first (007e5454, 007e55a0);
    - a member is loaded into a register nobody uses: a `volatile` member (0006bcb0, open .089);
    - a loop bound that stays in a register over a call: the callee is declared `__attribute__((pure))` (002026f4);
    - `case 0: r = f(); break; default: r = f();` keeps the `cmplwi` of a three-way switch (00805af8);
    - an element pointer that steps, with the lookup at the top and `i++` in the argument: `e = get(t, i++); while (e) {...; e = get(t, i++); }` (003fad14).
  - More forms from the same batches (28 Dec, third part; the next 77 functions):
    - `rldicl r9,r0,57,7; cmpdi` (or `33,31` on a word, `1,63` on a doubleword) for a top bit, where GCC normally tests the sign:
      a one-bit field read through `inline bool Bl(s64 v) { return v; }` with `-fno-tree-dce` (0083e5e8, 000446b8, 000445ac,
      009836bc); on a plain byte `(u64)s->c >> 7` is enough (001584b8);
    - stores in the order `last, 0, 1, 2 ...` with one base register (`stwu`): an inline `clr()` or constructor of the sub-struct with
      plain `t[0] = 0; ... t[n] = 0;` (0011f3f0, 00100268, 00968144, 0043c244); the same rotation in a byte copy is an inlined
      `strcpy` of a literal (00154fd8). 32 bytes in plain order are 32 statements (009688f4);
    - placement `new (p) M` with a null test on each element: `operator new` declared `throw()` (00968144);
    - `li r4,0; rldimi r4,r0,32,0`: a struct of three words returned or passed by value (009a61d4); its stores can be swapped (00962a10);
    - a struct returned with two constructors, copied from a temporary on one path only (0056fb48);
    - `case 0: x; case 1: x;` with equal bodies, a `u8` key (001450e8); an if chain keeps 0,1,2,3 where a switch makes a tree (008dee2c);
    - a register that holds a tested value is stored for the constant: `s->f = 1` after `k == 1`, `= 0` after a call gave false (0011f3f0);
    - `(a == 0) | (b == 0)` gives `srawi; xor; subf; addi -1; or; cmpwi` (00435d84); `1 - x` shapes `4 - !on()` (008b840c);
    - `-fno-tree-ch`: a loop entered by a jump to its test (0046bc3c, close); a `do`-less binary search is `lo + (hi - lo + 1) / 2`;
    - a script command reads its arguments with `f(s++)` (0033dcb8, 001e5848); a pointer result returned after `beq-` is a pointer type (003fd1f0).
    - `static` tables whose loop reloads the table's address (`lwz r9,TOC` twice): index form `tb[i].k`, not a stepping pointer (00127914, close);
    - two flags in neighbouring bytes tested one after the other: an inline `bool busy() { if (a) return true; if (b) return true; return false; }`;
      `||` on the fields merges them into one masked word (0048a8f4);
    - an enum parameter of values 0 to 3 gives `clrldi r4,r4,62`; a hidden result pointer is extended on entry (0010b844).
    - `clrldi r3,r3,63` on a returned 0/1 = the function returns an `enum { NO, YES }` (one bit wide), not `bool`;
    - an argument address with no `clrldi` before a `memcpy` call = a struct assignment (`m.e = w->e[i]`);
      with `clrldi` = a written call;
    - a pointer extended on entry and returned (`clrldi r29,r3,32` ... `mr r3,r29`) = a struct returned by value, built in place (007b36a8);
    - a `float` argument also uses up an integer register: `li r8,4` after four integers and one float is the fifth parameter, not the sixth (00921490);
    - `srawi rN,rN,31; and` in a loop = `if (a == b) ok = 0;`, not `ok &= a != b` (00336b80);
    - an object passed by address and also kept in a register: the copy is an inline function's parameter (`u16 id(E* e) { return f(&e); }`, 005885cc);
    - a member read again after `++` with the value unused = a `volatile` counter (000ee2cc); the same field tested six times from memory = `volatile` too (00151cc8).
    - zero stores of bytes from their own register (`li r11,0; stb`) beside other zeros in `r28`, or a byte 0 that is not shared with a known-zero register:
      try `bool` members (seen in 0092c6a0, 000fbafc, 008ec384; all still open);
    - `mr r29,r3; mr r31,r4` around a call with no argument set up = the callee takes no arguments (00996604);
    - a script value clamped to 0..60000: `cv(float f) { if (f > 600.0f) return 60000; if (f < 0.0f) return 0; return (u16)(f * 100.0f); }` (0042dd1c);
    - vectors taken apart with `stvewx`/`lfsx`: `vec_extract` from `wkc2_ppu.h` (00064188).
  - Return types of dropped results, flag words, tab menus (28 Dec, eleventh
    part, evening): **a callee whose result is dropped still changes the
    code**: `int f(..)` instead of `void f(..)` moves the load or `mr` of r3
    one or two places later. When only that place is off, change the
    declaration; `tools/research/menu/rv.py` tries every void callee (ten
    near misses exact in one pass of a minute, e.g. 003da774, 006c9e84,
    00849ea4). `memset` returns `void*`: with it `li r5; li r4; addi r3`.
    An argument `x->v` loaded before `s->m` is a pointer (`void* v`), not u32.
    `mr r9,r31; lwzu r0,K(r9); rlwinm; stw r0,0(r9)`: a flag-word class,
    `struct F { u32 v; void off(u32 m) { v &= ~m; } }`, tested as `f.v & 4`
    and set as `f.v |= 4` (0073eb10, 00904530, 00796fb4; `fo.py` rewrites
    bit-field drafts, more than 100 open functions have the sign). `memcpy` of
    774 bytes for a 776-byte struct: a class with a constructor (copies its
    size without tail padding); an extra argument after a big struct by value
    is stored as `std r0,848(r1)` (0090bad0, 00918fa4). `cmpwi rldicl 1,63`
    of `x - 1` is `x == 0`. A second copy of a parameter used for some calls
    only: parameter of a derived type and `D* e = d;` (0073eb10).
  - Menu-screen functions, thirteenth part (28 Dec, evening): exact 006e81cc
    006a3e8c 007babc8 0072f3fc 0090401c 007572c0 0078ace0 007ab518 0073e9cc
    007b5d2c 007b5008 009060ec. New idioms:
    (a) *Two base copies of the layout pointer.* Where one half of a function
    uses `ext(d)` from a second copy, the original keeps `struct LH { D* d;
    u32 w; } l; l.d = d; l.w = w;` beside the plain variables; the split-up
    struct members are registers of their own. Which callee takes the derived
    `D1*` and which the base `D*` decides the rest (007b5008).
    `lh.py` and `dv.py` try the combinations.
    (b) The 780-byte dialog struct starts with `long a`, not `int`: a long
    doesn't alias the u32 flag word changed just before, which fixes the
    order of `stw a` and `sth b` (0078ace0, 007ab518, 007572c0).
    (c) Array offsets: in `addi r,r,C1; extsw; add; ld C2(..)` a component
    offset o puts o%16 in C2 and the rest in C1. So 34/12 is a coordinate
    pair `struct Pt { s16 h[2]; }`, and 66/36 a nested array of them.
    (d) A far flag word is cleared by a member function (`rlwinm; rotlwi`
    through an extended pointer) but set and tested directly.
    (e) A maximum with a constant is `t = t > 422 ? t : 422;`, not `if`.
    (f) `if (x == 0) { long } else { short }` puts the long arm first where
    `!= 0` first does not.
    (g) *16-byte classes are arrays.* `struct R16 { u64 a[2]; R16(const R16&
    o) { a[0] = o.a[0]; a[1] = o.a[1]; } operator= likewise }` (aligned 16)
    gives the order `ld, std, ld, std`; two named members let GCC pair the
    loads (007cc38c, 0075a418, 006a8eac). About 120 open functions below
    0xa1ff20 copy 16 bytes this way.
    (h) A byte loop `bdnz; lbzx; stbx` before a call is GCC pushing a large
    struct passed by value: write the call normally. The copied size is one
    or two bytes short of the pushed size when the class isn't a POD and ends
    in a char or short (008f8ad0: 1563 of 1564 bytes; 006be530, the dialog
    opener itself).
    (i) `(s->f & 1) == 0 && (s->f & 2) == 0` keeps separate tests only behind
    an inline `bool is(u32 n) const` (007171a8). A one-bit u64 field tested
    with `rldicl; cmpwi` is `bool b : 1` or `(v >> n) & 1`, one tested with
    `rlwinm; cmpdi` is `u64 b : 1`.
    (j) Vector fields read as floats after `addi rN,rN,off; lvx v0,0,rN`:
    `vec_ld(0, (const float*)&s->v)` and then vec_extract (006a5db0).
    (k) *A field in a union aliases everything.* `union { u32 k; char
    k_[4]; }` keeps later loads behind the store (0076a8d0, 000e74f4,
    00490294, 00802ba0). `un.py MAXSCORE [ADDR...]` tries it for every scalar
    member: 9 exact and 60 closer in its first run over 1,900 drafts.
    (l) A leading `if (k == 0) {..; return} if (k == 1) {..; return}` chain
    lays the blocks out in source order; the same thing as `else if` or
    `switch` moves them (00743e24, 007c718c, 4 lines left each).
    (m) *Which arm of a guard comes first in the source decides what is
    hoisted.* `if (s->k) { A; return 4; } B; return 5;` and `if (!s->k) { B;
    return 5; } A; return 4;` have the same branches, but the scheduler
    breaks ties by source position (00767774, 007280e0, 001ad490). `iv.py
    MAXSCORE [ADDR...]` turns every guard round: 90 drafts closer in its
    first run, several from .25 to under .02.
    (n) *A u64 temporary for an argument.* `u64 k = g_table.d; s->f |= 2;
    f(m, k);` loads the text id before the flag store without a `clrldi`
    (007bc0b4); `ku.py` tries it for every simple argument.
    (o) `u32 v = n + 116; if ((u16)v < 422) v = 422;` with an `int` helper
    result closed 006c983c; two pointers from one call (base for the virtual
    calls, derived for the fields) closed 008fc628.
    `hc.py ADDR START END ROUNDS` climbs over statement orders between two
    markers, `xs.py` ranks variants by differing lines (finer than the score).
  - Menu-screen functions of 1-3 KB (28 Dec, twelfth part, night): written
    whole with shared preambles they come out at .04-.16 at the first draft
    and exact after 2-4 tries (00741464, 007c488c, 00799a28, 00909170,
    00790e90); the best bytes per hour now. What closed them: `clrldi 63` on
    a constant return is an `enum { NO, YES }` (005da294); a missing
    `extsw r6` means a u32 parameter or array; `cror eq,lt,eq; beq` is
    `if (t <= 0.0f)`; two s16 fields loaded before two stores are an inline
    setter `st(s->px, s->py)` (007bb0e0). A default loaded first is
    `u32 k = g.m108; if (kd != 2) k = g.m112;`. `ld; oris; std` on a u64
    flag can be a 1-bit field assignment, not `|=` (00909170: only the bit
    field orders the reload right). Deleting through an ordinary virtual call
    `p->del()` instead of `delete p` gives the out-of-line shared-pointer
    release (00067394/00067768). `bl fn_01056694(this)` at the end of a
    destructor is an extern base destructor (`virtual ~B() __asm__("fn_..")`).
    A 780-byte dialog struct by value to fn_006be530: `struct H { int a; s16
    b,c,d,e; char n[512]; char o[2][128]; H(); }`; the `li r0,0` stored next
    to it is one more int argument. Structs copied by value: 64/64/49-byte
    arrays at 16-byte offsets become 11 lvx/stvx plus a byte, a 16-byte class
    with its own copy constructor an ld/std pair. Open: 0075172c, 007859fc,
    007a45a4 (two copies of the parameter d), 007c9b40 (.026, only the place
    of `return 3` blocks). `tools/research/menu/hd.py`: destructor preamble,
    `fu.py`: variants of whole functions.
  - Loops over struct arrays, list insertion, bit-field clears (28 Dec, tenth
    part, evening): `T* e = s->arr + i` (pointer from `arr + i`, or the pointer
    handed to an inline helper) keeps the `i*size` multiplication inside the
    loop; `s->arr[i]` and `&s->arr[i]` are strength-reduced (005dc36c). A small
    counted loop stays rolled as `int* p = s->x; for (...) *p++ = -1;`. In a
    loop float zeros and integer zeros use two `li` registers. Sorted-list
    insertion: test `l->e[i].id == 0` by index, then take `E* e = &l->e[i]`
    (003cc070). Neighbouring single-bit clears (`a.f51 = 0; a.f50 = 0;
    a.f49 = 0;`) merge into one `rldicl`; a 3-bit field cleared next to another
    bit becomes a loaded mask instead (003597a4). A search that returns its
    index through an inline function gives the constant for "not found"
    (001bf2b0 .011). A string printed as `addi rN,TOC,40`: the string table is
    defined in the same file (000e2c40 .07). -O0 functions allocate locals in
    reverse order of declaration (00a1fc20). Script argument that is a number
    or a name: 0035bd68. Float volume to u8 with a cap: 002fb39c.
  - Derived-to-base pointer copies and solved store order (28 Dec, ninth part, evening):
    - An unexplained second copy of a pointer (`mr r31,r30` with a second `clrldi`, one more saved register, a frame 16 bytes
      larger) is a conversion from a derived class to its base: `struct D : D0 {}` and callees or inline helpers that take `D0*`.
      A plain `D* e = d;` is propagated away, the conversion isn't. 006184cc, 00658734, 0018b5f4, 00674c2c, 000ec598, 001a9458,
      00697ce0 and 00759d84 needed it. `tools/research/menu/db.py MAX [ADDR...]` tries it on every pointer of a draft.
    - Order of a run of plain stores: solve it, don't search it. `tools/research/menu/inv.py MAX [ADDR...]` finds the store of
      each statement, then puts the statement whose store the target prints at a place into the slot that prints there; one
      or two rounds are enough even for 83 stores (00a0b800, 0028a06c, 009a0138, 00523724).
    - The heap tag of fn_0002b48c is a class with a constructor `K(int)`: `K k(5); K j = k; fn(j, ...)` (00818234, 00145830).
    - A two-operand sum with a call (`s->k + fn(...)`): `add r5,r3,r29` came with `int kk = s->k; fn(...) + kk` and the callee
      returning `u32`, not `int` (00661828).
    - The return type of a callee whose result is dropped (`int` or `void`) moves `mr r3` among the argument moves (003a2684,
      fn_0004ee0c).
    - `__builtin_memset(&d, 0, sizeof(d))` and `= {0}` store in different orders (004d0a20); offsets of an MPI-like type map are
      `(char*)&b.e[i].f - (char*)&b` with `b` on the stack (00547d54, 00546818, 00548d20).
  - Alias sets, pointer tests and globals of the same file (28 Dec, eighth part, evening):
    - **a load of `u8` never moves above a store**, because `unsigned char` may
      alias anything. If the target has `lbz` before the prologue's register
      saves (or before an unrelated store), the member is `bool` or a packed
      1-byte enum. Sweep: `tools/research/menu/em.py MAX [ADDR...]`
      (002e09fc, 002e1044);
    - **`if (x)` with the block moved to the end of the function** means that `x`
      is an integer; a pointer keeps the block inline. Wrong `beq`/`bne` with the
      same code in another order: change the member's type (00157450);
    - **a global defined in the same file** (`U3 g_011b8638[7];`, not `extern`)
      gives one TOC slot plus `addi rN,rM,off` for all its members; `extern`
      gives a TOC slot per member (007dec28, 007deaa8, 000866cc);
    - a record of 250 bytes filled and returned by value (id, name from
      `->o + 15050`, a 76-byte copy): 0074c46c, 007818e4, 007a1fe0, 006d57dc;
      sources in `src/game/pair_00774e18.cpp`;
    - `rlwinm r3,r9,0,30,30` before the return is `return r & 2` with `r` 2 or 0;
      `clrldi r3,r3,60` is an enum with values 0 to 15 (00a0baa4);
    - triangle tests: name the differences and the cross product, then
      `(x >= 0 && z >= 0 && y >= 0) || (x <= 0 && ...)` (009326e4, 001a2bb8);
    - a byte swap needs its four parts bracketed in pairs:
      `((x << 24) | ((x & 0xff00) << 8)) | (((x >> 8) & 0xff00) | (x >> 24))`
      (00594434);
    - three words that must be zeroed next to each other are one struct
      `struct { u32 z, a, b; } m; m.z = 0; ...` (007eb168);
    - a fixed pool with `first, last, n` and `id, prev, next` in each element
      (009b245c, 009b0804, 005ba400, 005bc710, 0056398c, 00579068, 0056e63c) is
      one template; the erase is 0.18 away, only registers differ.
  - Pure callees, vectors and arguments read before a store (28 Dec, eighth part):
    - **a function of the same file can be known to be pure or const.** GCC works
      that out when it has the body, and then moves loads and constants across
      the call. Sign: right instructions, but a `mr`, `li` or `lwz` on the other
      side of a `bl` without `nop`. Declare the `stub_` callee
      `__attribute__((noinline, pure))` or `const`;
      `tools/research/menu/pc.py MAX [ADDR...]` tries it callee by callee
      (15 exact and 98 closer out of 913 drafts in one pass);
    - `mr r0,r3; lwz r3,N(rX); mr r4,r0; stw r0,M(rY)` after a call: the other
      argument was read before the result was stored:
      `h = f(..); u64 z = e->a; x->v = h; g((u32)z, h);` (005acbb0, 005acc98,
      005ace88, 005ac538, 005aa7f0);
    - `std::vector::push_back` of 4-byte items (the insert helper gets the
      iterator by value: `mr r4,r10` without `clrldi`): the class in
      `src/game/sg_00c393c0.cpp`; solved 005ad27c, 005ad41c, 005ad59c, 005ade0c;
    - a table accessor: `T* at(u32 k) { T* p = 0; if (n > k && t) p = &t[k]; return p; }`;
    - a ring buffer of 64 (two indexes, -1 when empty): `size()`, `ix(i)` returning
      -1 when empty, `at(i)`: 00577e48, 00577f34;
    - a linked list walked by an inline `next()` that skips entries without a
      flag: the search is repeated in the loop's tail (00084470);
    - a value compared with 0 is predicted "non-null" only when it is a pointer:
      if the blocks are the other way round, change pointer to `u32` or back
      (005a5ff0, 003cccc0);
    - formatter calls: `P l[N + 1]; ... l[N] = g_014a54cc;` with `g_014a54cc` an
      `extern P` that is not const;
    - `extern const` on a global object makes loads from it independent of
      stores (`cq.py`);
    - `union { vector float v; struct { float r, g, b, a; }; }` keeps the float
      stores in memory and aligns the frame to 16 (008f7d1c);
    - `fmr`-free float index: `o->f[736 + k * 4 + j]` (0033ddcc);
    - `(f & 0xc) = 0` in one `rlwinm rN,rN,28,2,31` is one field `u32 g:2`,
      tested with `g & 1` (00833470); a 16-bit flag word tested with `lhz` and
      `rldicl` is `(w >> n) & 1` returned as bool, not a bit-field (00214960;
    - **a float read from a computed vector is `vec_extract(vec_splat(v, 0), 0)`.**
      Sign: only the register differs (`vsel v1; stvewx v1` against our
      `vsel v0; stvewx v0`). The splat folds away and leaves the value in its
      own register; `tools/research/menu/vs.py MAX` tries it (0053d610,
      00288918 and 0021d074 exact, 13 closer);
    - **`vcmpgtfp.`/`vcmpgefp.` on splatted values followed by `bge/blt cr6` is a
      scalar compare**: `if (vec_extract(v, 0) > 0)`, not `vec_all_gt`. GCC makes
      the vector compare itself and only then lays the blocks out as the
      original. `tools/research/menu/vp.py MAX` rewrites a draft (000bdda4,
      0094595c, 0017e438 exact);
    - **`stfs; lvewx vT; vperm vD,vS,vT,<mask from the TOC>` writes one float of a
      vector**: `(vf4)__builtin_vec_set_v4sf(v, f, n)` (or `vec_insert(f, v, n)`).
      GCC makes the mask; it is not a `vec_perm` in the source. 008ff1d0,
      00373264, 00352f20 exact. Open functions with it: 00977c80 0057882c 0053d778
      00997980 00821890 0043e5a4 00530ddc 00541594 004eb004 0034afc0 002df068
      0021a9c0 005d07c0 009ab574 00997b64 0099822c 0082d9d8 008a8d80 005d4efc
      00998cd4 005cfab0 0068ef90 009adc00 0099bfa4 005d42d4 007ef128 0096f364;
    - a result pointer kept zero-extended (`clrldi r31,rN,32` in a loop, plain
      `mr r3,r31` at the return) means the search is an inline function whose
      result the caller returns (00862e78);
    - returned and handled pointers must be typed as pointers, not `u32`: that
      turns the blocks round (002a9ac4);
    - `lwzx rN,ext(base),extsw(i*4)`: the array is a member of a struct;
      `lhzx` with an odd offset: elements with a `u16 w[38]` array (006fa36c);
    - `clrldi r3,rN,63` at the return: the function returns a two-value enum;
      `er.py` tries enum results of each width (005dc03c, 0006b07c);
    - an object walked in a loop whose constructor and destructor get
      `clrldi` of its address, and the landing pad does not: `X() { fn(this); }`
      inline, with an early `continue` (00958294).
  - Enums, bools and stores written twice (28 Dec, seventh part):
    - **an integer member is often an enum.** An enum has its own alias set in
      GCC, so its loads and stores move past those of ints, bools and pointers.
      Sign: right instructions, but a `li rN,2; stw` or `lwz` on the other side
      of its neighbours (0080da00, 0083db7c, 006d0784, 005ee1ac, 005ee58c).
      `tools/research/menu/en.py MAX` tries it member by member;
      `en2.py` does the same for globals, `*(int*)(...)`, arrays and small fields;
    - a constructor that sets the same fields twice (zeros, then a reset
      function) leaves a store order no single list gives: `dz.py` searches
      over order and duplicates (0006a300, 000431d4, 00392fac, 005807dc,
      00560e48, 0028a624);
    - `li r3,-1` shared by early exits, loaded after the call: nest the good
      case, `if (a) { if (b) { ...; return 0; } } return -1;` (005ee1ac);
    - a test chain with two identical ends: compute a `bool r` in if/else if/else
      and store or return it (006ca7ec, 006caa48, 006caad8, 008459e0);
    - `if (idle()) { fd = open(); set(2); return 1; } set(2); return 1;`: both
      copies stay separate only when `return 1` is written twice (0080da00);
    - min/max through an inline `T mv(T a, T b) { return a < b ? b : a; }` with
      a `short` argument keeps the value in r3 (008ec1ac);
    - `cmpdi` on a "bool" parameter: it is a `u64` (00156f1c);
    - a struct copied with alternating `lwz`/`stw` holds a union or an array
      (00041bec); a union over 8 bytes stays in memory (00266ea8, 00266f70);
    - `const` tables defined in the file: GCC folds a known first entry
      (000764bc, 009ba87c with `-fno-unit-at-a-time`);
    - `-fno-ivopts` for `E* p = &s->e[i]; ... s->e[i].b` (0014b37c, 0014b3cc);
    - a constructor called on each array element: `class D { S s[32]; D() {} }`
      with `S::S() : e() {}` (002109f4, 0021156c);
    - an inline accessor `char* bp() { return (char*)this; }` gives
      `add rD,base,offset` (0015ea70, 0015e8ec, 005abb38);
    - `throw() __attribute__((pure))` on the handle test fn_00be83ec, and the
      other handle classes: `tools/research/menu/rc.py`;
    - sweeps: `sig.py` (callee argument lists), `sigr.py` (return types),
      `bpo.py` (operand order through accessors), `nd.py`, `hx.py` (name a read
      earlier). Few exact each, so run them again only on new drafts.
    - Tried without success: 003ec7ac family (copy hoisted by if-conversion),
      0055eb2c .083 and 0055ee44 (loop header conversions), 009afe58 .205
      (count in r8, not in the return register), 006cf084, 00382a64.
  - Zero registers tell the field types (28 Dec, sixth part):
    - each kind of zero gets its own `li rN,0`: a **float** field set to `0` is
      stored with `stw` from its own register, and so is a **bool** field
      (`stb`); int, u32, u16 and u8 fields share one register, and u64
      bit-fields have their own. So two `li rN,0` in one block mean: the stores
      from one of them are floats (`stw`) or bools (`stb`)
      (004ce2c8, 004d65d0, 00583374, 00797f4c, the 006cddac trio);
    - `tools/research/menu/fz.py OUTDIR LIST` tries it on every near miss (fields set to zero
      as float; with `MODE=bool` u8 against bool): about 2,000 functions in
      two minutes, 57 + 51 better, 14 exact with small hand work after it;
    - `li r0,0` then `b` to a shared exit: a result variable set before a second
      test (`int ok = 1; if (!f()) ok = g(); if (ok) {...}`), not `||` (004ec444);
    - an argument register set before a branch and reused by both calls: the
      second callee doesn't take that parameter (00509ef8, 00583374);
    - `ld r5,N(r1); ld r6,N+8(r1)` before a call: a 16-byte struct by value (001ac014);
    - `lwz r9,TOC; stw r9,0(r3)` for a vtable after `new` (r9, not r0): the
      base's vtable store was there too, with `-fno-strict-aliasing` (00294858).
  - Null tests and static initializers (28 Dec, fifth part):
    - **A pointer declared as a `u32`, or the other way round, lays out the null test differently**: an integer member gives the null block first, a pointer
      `beq` to it. `vq.py OUT LIST` tries it by wrapping one member, local or parameter in a small class (00541948, 008459e0, 0012d6a4, 001be12c, 0002decc ...).
    - **Static initializers, whole.** First choice is GCC's own `__static_initialization_and_destruction_0` from real globals (
      `src/init/`, also by hand), as in tools/staticinit.py's notes; `// as` names it, config/symbols.txt maps it with the file's path. What decided the last ones:
      a table of `{1, 1, id}` as an array of structs, not of ints (00731978); a copied string pointer in a constant table through `inline const char* st(const char* a) { return a; }`
      (008a49c8, `-fno-strict-aliasing`); real virtual classes with `-fno-exceptions` (002b1930, vtable and base vtable stored in the destroy block);
      a table object filled in its constructor from arrays passed as pointers, with a stepping element pointer (0022ec48).
    - Second form, a plain function: `void fn_@A(int a, int b) { if (a == 1 && b == 65535) ct(&g); if (a == 0 && b == 65535) { ... } }` with an inline `ct`, the file's globals as one struct.
      `sinit.py ADDR` writes it from the listing: 0087550c, 0004675c on the first run, 006cd680, 006fa694 once a value used twice was read back from the member that comes first in memory.
    - Tag tables: `template<int N> struct Bl { Pp p[N]; V4 v; }`, `Pp { const char* s; u32 n, t, v; void set(...) }`, then `t->b.v = g_014a54cc;` (008930a4, 008ede54). Left: 0008dce0 (.095, the order of the string loads in the last table), 0019a4cc (hash table).
    - `const char* x = c ? p : ""`: the listing shows an address without text; it is the literal `""`.
    - Clearing through a kept pointer (`addi r29,r1,N; stvx v0,rX,r29`) = `__builtin_memset(this, 0, n)` in an inline constructor (003a8ff8, 003a92b8).
    - `A16`-wise copies in a struct's own `operator=`: `(A16&)f = (const A16&)o.f` (000de118, 00566864, both open). Two sums stored: the second one computed first (007963e8).
  - **Finish the near misses** (the best yield per minute so far: 250 open functions were within 5% of exact, 625 within 10%). Two searches over all of them, then by hand:
    - `tools/research/menu/sig.py OUT LIST LIMIT`: the signatures of the called functions. **A callee declared to return a value (`int` instead of `void`) gets its first
      argument moved last** (`li r5; mr r4; mr r3` instead of `mr r3; mr r4; li r5`): 00656504, 00965b60 (virtual), 0055f034, 006ff084; also parameter types and one argument more or less;
    - `flall.py LIST LIMIT`: one or two compiler flags added or removed (00364634 `-fno-cse-skip-blocks`, 0046bc3c, 001c500c `-fno-sched-interblock`);
    - an extra `mr r4,rN`/`li r4,1` before a call = the callee takes another argument (00338f1c, 003446ac); an extra `mr r3` in ours = it takes none (002f6ac0);
    - `extsw r3,r3` in ours after a call = the callee returns `s64` (001321cc); `lwz` of a member before the test above it = initialised earlier (001bde60);
    - `or rA,rB,rA` against `or rA,rA,rB` in a loop: the type of the variable, `u8 r` instead of `u32 r` (0055a234); `V v; memset(&v, 0, 8)` instead of `V v = {0}` (007ed35c).
    - **`li r4,0; extsw r4,r4; bl f` repeated at the end of several branches = one call after the branches** with a result variable
      (`int r = 1; if (...) r = 0; f(s, r); return 1;`), GCC copied the small tail (004e45f0, 00374ca0, 00341e94);
    - `add rA,rI,rB` in a loop (index first) against ours (base first): a separate byte offset kept beside the counter, `int o = 0; for (...; i++, o += 160)`
      with `s[o + 128]` or `(char*)h + k + 20` (000f93d0, 005789e4); outside a loop `(E*)(i * 92 + (u32)base)` (0049923c, 0049b050);
    - six `ld`/`std` in odd order = one struct assignment, `*(U6*)&s->a = *(U6*)p;` (00023474); four `stvx` in odd order = the vectors cleared in source order (006b0168);
    - `mr r9,r4` at the start of a function = the parameter is copied into another type, `char c0 ... int c = c0` (0007cac0);
    - `cmpdi r3` without `clrldi` later = the parameter is a pointer after all, not a `long` (0007cd68); `cmpwi` of `x + 304 == 0` kept as `addi; cmpwi` = a local for the address (003f261c).
    - **A branch laid out the wrong way** (`beq` against `bne`, a copied epilogue in the other place) is GCC's branch prediction, not the source order.
      `tools/research/menu/hint.py OUT LIST LIMIT` tries the forms that change it on every condition (about 25 exact and 90 closer out of 900 in ten minutes):
      a `bool` between test and `if`, as from an inline function (`({ bool c_ = a == 0; c_; })`: 0052764c, 0088d804, 0023a83c), `__builtin_expect` when the original has
      `beq-`/`bne+` or the climb needs it (0013dde0, 00198640, 003ea758), and the tested value as a **pointer** instead of `u32`:
      `const char* f() { return *p ? *p : ""; }` (0042fc28, 0083f870), since GCC predicts pointers non-null;
    - `rldicl r0,r0,57,7; cmpdi` = an eight-bit flag byte through `inline bool Bx(u8 v) { return v; }` with a `u64 f : 1` field (008b2724, 009286e8, 0092c7b0);
    - small functions given up long ago are worth a fresh grid of natural forms with `-fno-tree-ter`,
      `-fno-schedule-insns` and both together: a parameter taken as `u32` moves `mr r9,r3` after the null test
      (005da578); four bytes joined as `v = a << 24 | b << 16 | c << 8; v |= d;` (0003de54, 0003deb4);
      `*(Q*)((char*)s + 23592) = *q` gives `stdu` (0001cf80); a dead `= 0` store kept before the real value when the
      two go through different struct types (0002dae0); `((float*)&v)[1]` on a vector keeps `addi r9,r1,112` (00936f8c);
    - destructor of a file-static object (`stw r0,384(r31)`, no `clrldi`): a plain static struct plus a local whose
      destructor does the `memset`, with -fno-schedule-insns; a real class there adds an unwanted _GLOBAL__I (0019a15c);
    - `beq-`/`bne-` in ours only: an expect too many; `s->f |= 1; s->a = r; s->f |= 0x40000000;` stays one register
      (00980808); an int loop counter as `s16` with `return (u16)i` (003f49c8).
    - `rlwinm r0,r0,26,1,31; rotlwi r0,r0,6; cmpwi 1` = `x & ~0x20` compared, not `x >> 6` (00826e84); the same pair with 27/5 and `addi` = two constants that differ in one bit (00827018);
    - `li r0,112; li r9,128` swapped before two zeroed vectors: clear the one at the lower address first (001228cc);
    - `extsb`/`extsw` around a small callee result: `int k = f()` instead of `signed char k` (0055e074); `extsh; extsh; mullw` = `(short)a * (short)b` (009625a8);
    - `rlwinm r0,r3,28; xori 15` = `(i & 15) ^ 15`, not `15 - (i & 15)` (003bf124); struct zeroed with `stvx` instead of `std` = its alignment (001d3a3c);
    - a local for a member read before the null test (005daf1c, 008cd258), the size argument read first (001ac1dc), stores of the same fields in another order (00912fb4, 006a0a08, 00882de8);
    - `tools/research/menu/asmfind.py --build`, then `asmfind.py REGEX ...` lists the matched functions that contain a sequence of instructions, with their source: the quickest answer to
      "which source gives this odd instruction".
      - Pools 108 and 109 (21 functions by hand), what was new:
        - a `u64` parameter used as `(S*)(u32)s` gives `clrldi rN,r3,32` at entry (0001840c);
        - lv2 system calls inline: `register u64 a __asm__("3")`, `n __asm__("11") = NUMBER`, `"sc" : "+r"(a), "+r"(n)` with the full clobber list (r0, r4-r10, r12, lr, ctr, xer, cr0, cr1, cr5-cr7, memory) (0006a054, 00149948, 0006d034, 000e9858, 000e9958, 000e9f08);
        - an address argument reached as `lwz r4,TOC; addi r4,r4,N` without `clrldi` is a `u64` parameter given `(u64)g_x + N` (000e9858 family);
        - `cmpdi r4,-1 / _Unwind_Resume / unexpected` at the tail is a `throw()` specification under -fexceptions (001c34f0); a class with a test in constructor and destructor gives the twice-tested cleanup (0082c5dc);
        - a 12-byte handle returned by value and passed on at once, `f(g(k), n)`, stays in one temporary; named first, it is copied (00818c34);
        - `clrldi r3,r3,63` on a result is a two-valued enum return (0002d8c8);
        - **a one-bit field tested as `rldicl rA,rS,1,63; cmpdi rA,0`** is `(s64)(u32)(x >> 63)` through an inline (009872c0); the bitfield itself gives `cmpdi rS,0; blt`;
        - angle normalisation written as an inline used once at the end, the first copy by hand (0006e708).
        - **Pools 110 to 112** (near misses that differ by one or two instructions, by hand and with `cmpf.py`):
          - **operand order of cmpw/cmplw**: copy one side into an `int`/`u32` temporary first (`int y = x; if (y == c)`), also `int k2 = k` for a parameter; `tools/research/menu/cmpf.py` tries it on every comparison (006aea08, 0007ca44, 0046bcb0, 005772ec, 00669674, 0059af04, 003f4944, 00964bb4);
          - a pointer parameter compared with `cmpdi rN,0` and used later through `clrldi`: a `const Q* q` parameter and `Q* r = (Q*)q` for the later use (005b39e0);
          - a loop bound compared the other way round: `n != i`, `i != n`, a `u16` counter (001cf884);
          - three one-bit fields tested by `rldicl; cmpwi` each need an `int` local, the last one inside the condition: `b || (c && ({ int d = s->d; d; }))` (0023bd9c);
          - `if (a != 0)` around the store before a tail call, and the last call inside the `if`: an empty instruction diff with a score above 0 is a branch to another place, see `tools/try.py -d` (004bdadc, 0056d834);
          - stubs that return a pointer kept in r0 and returned with `clrldi`: `u32 r = (u32)f(); if (r) return (void*)r;` in its own block each time (003fd1f0);
          - a member read into a temporary before the store in front of its test (00218964); a 16-bit argument read with `lwz; clrldi 48`: a `volatile u32` member cast to `u16` (00145250);
          - missing or extra arguments of the last kind (`li r8,5` against `li r8,0`, no `li`) show up as one-line differences: look at these first (003058ec, 000ebed8);
          - **searches whose loop starts with `b` past a test (`b -> 17 | 16 beq cr6 | 17 ...`)**, 280 open functions, have a source form each: a table *defined* in the file (`extern "C" { T g[8]; }`, not `extern`) when the address stays in one register (`lwz r9,TOC; lwz r0,0(r9) ... mr r11,r9`: 00660cac, 0002ccc0, 00078b9c, 0052eb70; `menu/defg.py` tries it); an extern table through `const E* e = &g[0]` (not `= g`) with `-fno-gcse` when the TOC slot is loaded again in the loop and after it (00140788, 003648e8; `menu/adr.py`); a stop flag for lists, `bool go = true; while (go && e) { n = e->nx; if (e->k == k) { ...; go = false; } e = n; }` (00986c6c); a counter with the exit test inside, `for (i = 0; i != n; i++, p++) { if (i == 32) return 0; f(*p); } return 1;`, `p` a copy of a `T* const` parameter (004a51e4, 0049f824);
          - why: GCC rotates such a loop only when it expects more than four rounds, then puts the test with the more frequent exit last (`-fdump-rtl-bbro-details` prints "Rotating loop", `-fdump-tree-profile-details` the probabilities);
          - **a branch without the `-`/`+` hint, or a block placed as unlikely, often comes from the type**: GCC takes `p != 0` as likely when `p` is a pointer. Declare the tested member as a pointer (a cast is folded away and changes nothing), then no `__builtin_expect` is needed (00686944); `tools/research/menu/ptrf.py` tries it on every zero test;
          - a function result tested for null and then called through a virtual keeps `lwz r9,0(r3)` with `const T* t = f(); if (t) ((T*)t)->v();` (00312928);
          - a loop over the second part of a table (`start 16, +4, lwz 12(r9)`): index `t[i + 4]` of the same array as the next loop, not an own array (004029d8, 00402b64);
          - end pointer first in the loop test, `cmplw end,e`: named end pointers and `while (e < n)` (003d1d88)
  - **Real C++ constructors** (162 pairs of adjacent identical functions below 0xa1ff20 are the C1/C2 copies of a constructor or the D1/D2 copies of a destructor;
    597 open functions stored a vtable). Write a real class and add `// as ._ZN<class>C1Ev ADDR` to the template (0009b1b8, 00727370, 0078de7c, 007196e8, 00745b64, 0051aa1c, 001c500c):
    - the order of the member initialisers matters little, the statement order in the body matters: `tools/research/menu/cto.py OUT FILE` climbs over it (statements of every
      constructor body, zeroed members as `u32`/`float`/`bool`/`u8`, base class split off);
    - menus: `struct Cm { char n[31]; u8 z; Cm() {} virtual ~Cm() {} void nm(const char*) { strncpy(n, s, 32); z = 0; } }`; a zero byte stored from the register of `z` = that member is `bool`;
    - second vtable at `first + K` = second base class with virtuals; K gives the number of virtual functions of the first (K = 32: six slots);
    - pad with only `bl _Unwind_Resume` = a member or base with an empty **non-virtual** destructor; with a vtable store before it = base with an empty virtual destructor;
    - external base or member constructors and destructors: `Bs() __asm__("fn_X"); ~Bs() __asm__("fn_Y");` on the class;
    - several three-float members cleared with one `mr rN,r3; stfsu` each = members with a zeroing constructor; plain floats at the front are stored directly;
    - block of `sth` 4, 0, 2 after words of the same object: `V3 { u16 x, y, z; V3() {} void s(int a, int b, int c) }`, called `b.s(0,0,0); a.s(0,0,0);` at the end of the
      owner's constructor (`int` parameters make `sth` and `stw` share the zero register);
    - reference-counted handles copied with `++p->n` on a `volatile int`: `-O2 -fno-sched-interblock` (001c500c, 001c6394).
  - `if (x) n++` on a `u16`/`u8` counter gives `srawi; xor; subf; neg; rlwinm 1,31,31` (003fa330), `n += x != 0` on an int the combined form (009a5830).
    An enum as return type gives `clrldi r3,r3,61`/`63` (00991cd0). A member array at an offset that isn't a multiple of 16 behind a nested struct gives
    `addi r9,idx,K; extsw; add; stb N(r9)`. `V* p = &v; *p = vec_sld(*p, *p, 0)` with `-fno-tree-dce` keeps a vector parameter in memory (0040ffe8 and three more).
  - Pool lists: `E* first() { if (h < 0 || !n) return 0; return &e[h]; }`, `E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; }` and
    `while (true) { if (!p) return i; ...; p = l->nx(p); }` (009b1a94, 005c52e0; about 30 more near misses between 0055e and 005c8).
  - Store order and statement order: `tools/research/menu/sto.py` and `mov.py OUT FILE...` (hill climbs; pay on near misses below 0.15 whose difference is only order).
  - **Static initializers by hand** (0052fa4c, 002b7d50, 0082c69c, 0004675c, 000d2480; `tools/staticinit.py FILE` installs an exact one):
    the file's globals in source order; the constants' first use gives that order; a class with a virtual destructor, a holder
    `P { p; ~P() { if (p) { f(p); p = 0; } } }`, a colour class `C { u32 v; C(u32) }`. Open below 0xa1ff20: 00814af4 86%, 0081d714 97%, 003f2cec 63%,
    0034e7b4 88%, 0004b164 69%, 00731978 99.7%, 0087550c 99.3%, 006fa694 98.1%, 0019a4cc, 006cd680.
  - **Small functions rewritten by hand as natural code, 15 at a time (28 Dec):** about a third are exact within one round
    of `hand.py` (two to three minutes a round), most of them scored .15 to .6 as converted code. What the converted code had wrong:
    - an argument already in its register is dropped (`stub()` is `stub(s)`: 00305b30, 002fdf14); then stores go through r31;
    - a member read into a `u64` local and passed later has one `clrldi` less (00716208, 006aab38, 00a00fdc);
    - a member read late or twice is a local read where its object becomes known (0076df98, 00637d4c, 006eb7d0, 003447ec);
    - `addi r9,r3,16; cmpwi r9,0`: an inline function that takes the sub-object's pointer and tests it (008348d0, 009861b4);
    - `rldicl N,63; cmpwi` on a flag is a one-bit `bool` field; `u32 : 1` gives `rlwinm` (003240e0, open);
    - an array element recomputed with `mulli` in each round of the loop: `-fno-tree-loop-optimize` (0056e374);
    - `li r0,-1; ... cmpdi r3,40`: the loop counter is `s64` (0056e374, 00127be8 for a `switch`);
    - `srawi r0,r3,31; xor; subf; srawi`: `r == 0 ? 6 : -1` or `r != 0`, not `abs` (0001a374 open);
    - a member struct passed by value twice (`memcpy` of 584 bytes three times): by-value parameter and a copy (006ac318);
    - an eight- or sixteen-byte record in r5/r6 built on the stack: a struct passed by value (0082c7ec, 00805a80);
    - a value copied to the stack, passed, destroyed, then the source released: a counted handle's copy constructor (009861b4).
    - an array element's address rebuilt from the index each round with shifts (`rlwinm; rlwinm; subf; add`) and no pointer that
      steps: `-fno-loop-optimize`, while the source stays `E* e = &q->e[i];` (003f9578, 003336c0, 003f4944, 005772ec);
    - `clrldi r0,r0,63; xori` is `!e->f` with `bool f:1` (007bf418); `clrldi` before a call is a `u32` or pointer parameter of the
      callee, `extsw` an `int` one (008348d0, 00811cec, 009106e4 with `-fno-tree-dce`);
    - `std` of zero before member stores: a local struct zero-initialised with `= {}` (00144738);
    - `cmpdi r4,0` on a pointer: a plain pointer parameter that is only dereferenced (000faf54, 005273b0, 009887c4); on an integer, `u64`/`s64`
      (`long` gives `cmpwi`);
    - a counter loop whose two ends test 16: `s64 i = 0; do { p = f(h, (u32)i++); if (p) n += g(h, p) != 0; } while (i != 16);` (0056f848);
    - `add r9,idx,base` instead of `base,idx`: the parameter is the struct that holds the array (`s->e[i]`), not an element pointer (00594208);
    - a local struct built by its constructor's init list fixes the order of the loads (00564c08); the word that holds the lookup's
      result may be the handle itself: `P n; n.h = f(..); if (n.h) g(&n, p); else p->h = n.h;` (0059f788, .05);
    - one early `return f(s);` per test keeps a tail call per test (0007e764, 0007e6c4, 00030418);
    - `if (q->f) q->n++; q->f = 0;` duplicates nothing when written so; `li r3,1` early is the final `return 1` (00491b50);
    - `u16` arithmetic written as two statements (`v -= m; r->b = v;`) loses the second `extsh` (0072c04c);
    - zeroing a timer block (`u16 a,b,c` twice, two words, `u8` 14, `u8` 1, `u16`): an inline `clear()` that sets `c, a, b`
      with `-fno-strict-aliasing` (001bfad4, 0031c3c0, .03; also 00513bd8, 00227c48, 003edf28).
    - an init list called through a table: `while ((f = *g) != 0) { g++; f(); }` (00010538); a nested ternary clamp (009617e8);
    - `for (;;) { p = f(h, i); i++; if (!p) { if (i == 16) break; continue; } ..; if (i == 16) break; }` when both ends test (0056fc44);
    - the two ends of an `if` in the other order, or one shared epilogue where the original has two: a value tested against 0 is
      a pointer (`const char**`, not `u32`): GCC predicts pointers non-null, integers not (00910794 .25 to .065);
    - an 8-byte by-value argument stored field by field after other work: `-fno-tree-sra` (005b0980);
    - the near ones: let `greedy.py` choose the parameter types, it closes many by itself.
- **Heron, 230-300 byte functions and long, regular ones (2026-12-27): since 39,518**
  - **Long but regular functions pay best.** Rank open functions by how repetitive their instructions are (few branches, the same
    call block many times), read one block and let a script generate the source from the listing. Of 21 functions of 1-3 KB
    (32,000 bytes) 13 were exact after one to three rounds, about 50 minutes: 004bf560 (shader constants), 00973614 (allocate and
    name), 008402b0, 002843c4 (script setter), and 0038d160, 00398008, 005490c0, 0039bc98 (virtual calls), 008f96b0,
    008f9c0c, 000750ac (delete/new through an allocator), 003dfbf0, 003d6204. Of 17 functions of 400-1,020 bytes 7 were exact in 40
    minutes. Never-tried small functions (230-300 bytes, about 100 drafts) end at 40-60% exact but bring 250 bytes each.
    `tools/research/regsolve/ra.py` was useful to show that registers follow the shape; no function needed forced registers.
  - A callee's return type changes the order of its arguments: with a `void` callee GCC loads `li r3,N` last, with an `int` one in
    order. A memset/insert helper declared `void` where the original returned something shows as `li`/`clrldi r3` one place off
    (0006cb08, 0006bf38, 0006bd50, 003dfbf0). Try `int` before anything else when only argument order differs.
  - `extsw r3,r3` before the return of a function that sets 0/1: a `u32` local returned as `int` (003d6204).
  - `if (v) call(v)` with the call out of line: `v` is a pointer, not an int (pointers are expected non-null) (005490c0).
  - Vtable loads repeated after the inner call: `T v = s->get(k); s->set(k, v);` as two statements (0039bc98).
  - Struct copies through `lhz/sth` or `lbz/stb` groups with `clrldi` on both addresses: `memcpy` between typed pointers (003d6204).
  - A loop that stores from the last element down (`addi -2` with a positive start): `for (i = n - 1; i >= 0; i--) p[i] = 0`.
  - `delete` through an allocator: `Del(p, alloc(n), p)` where the callee takes `(void*, P3, X*)` by value (008f96b0, 000750ac).
  - `new (alloc(16)) T; s->m = a; a->owner = s;`: the constructor is an inline wrapper of the real one (008f9c0c).
  - `std r17,112(r1)` before a call is a ninth argument (00363eb4). `GA g;` defined in the file gives one base register (0006cb08).
  - Network battle messages (000f9420/000faf54): `union { vector v; u32 w[4]; struct {..}; }` with a constructor that zeroes the word,
    then the vector, then the kind byte.
  - Loops: `mulli` recomputed each round with `bdnz` is a `u64` index; `(u32)(n-1)+1` with `cmpd` is a plain `u32` loop (00202600).
    A chain `cmpwi cr7,x,1; cmpwi cr6,x,0` is `if`s, not a `switch`.
  - A one-bit field tested through an inline `int` wrapper gives `rldicl N,63; cmpwi` instead of `rlwinm; cmpdi` (001ecaa4).
  - A function that ends in `clrldi r3,r3,63` returns a two-value enum (00280bb8, 005ddaa4), `clrldi r3,r3,60` one with 9-16 values.
  - Script command arguments: walk with `a++`; `fn_00041b4c` int, `fn_00041bd0` string, `fn_00041b94` float (001e3c04).
  - A swap of 44-byte records with the array pointer reloaded for each copy: `-fno-strict-aliasing` (0045bc94, one `cmpw` operand
    order left); the same flag brought 004c0724 from .21 to .014.
  - A pointer member typed as its real class, not `void*`, makes GCC reload other members of that type (00840780).
  - Function-local `static T t[] = { { hash("A"), 1 }, .. }; static M m(t, 0, n);` inside an inline function: two guard bytes 8 apart
    (002313b0, .005).
  - Open, close (distance): 003d6934 (one `sth` one place early), 00363eb4 .01, 007cfa48 .01, 0041e24c .018 `-fno-crossjumping
    -fno-strict-aliasing`, 006b10d8 .02, 00218cbc .017, 000fc650 .01, 000e9df4 .01, 0010acac .02, 0007c804 .02, 00088c38 .02,
    00a0b800 .045 (order of the zero stores), 005dc36c .05, 00140f48 .06. Not solved: 00545f00 (five 24-byte stack slots, two
    unused), 001fd188/001fdf98 (store order inside inlined constructors), 00808124.
- **Warden, ten large functions with a better score (2026-12-27)**: `tools/research/regsolve/` (README there: recipe,
  survey, idioms; method after boktai3-decomp). 8 of 10 functions of 1-2.5 KB exact: 003ec034, 008ebb34, 0091ac68,
  0006a62c, 0086cda8, 006d6a08, 00486a30, 0054a34c. Open: 007b0888 (2 registers of 781), 00199384 (stack slots of four
  temporaries; tried: all case orders, helpers, named locals, `-fno-*` flags, 14,000 random edits).
  - Dead end: forcing registers. In 140 raw drafts of 1-4 KB it made none exact; the shape is what is wrong.

- **Heron, never-tried small functions in address order (2026-12-27): since 39,168**
  - **What paid:** list every unmatched function below 0xa1ff20 that no template covers, smallest first, write about 40 drafts from
    compact listings in one go, fix them once, then let `flagall.py` and `tplrand.py` finish. 40-60% become exact.
  - Compare forms: `cmpwi rN,0; beq` before a counted loop with `mtctr` is an unsigned count (`u32 n, u32 i`); `ble` is an int one.
    A count made of `x != 0` terms ends in `neg; rlwinm 1,31,31` when written `if (x) n++` and in `subf; rlwinm` when `n += x != 0`.
  - A handle compared with -1 and passed on without `clrldi`/`extsw` is a pointer (`h == (void*)-1`): 0051a830, 00525880.
  - Null tests with `beq-` (predicted) come from an early `return -1` (GCC expects negative returns to be rare): 00372e98.
  - The address of a member kept in a register before a `switch` or `if` (`addi r29,r3,off` first) is a local pointer in the source.
  - Clamps through stack temporaries are `max`/`min` templates that take and return `const T&` (0018a584); `clrldi r3,r11,62` on
    return is an enum with four values (00197dbc); a two-field iterator struct with byte arrays is copied by a loop per array.
  - Frame 16 bytes too large after an array walk: the original walks a pointer (`p++`) instead of indexing (001aafd0).
  - Flags that finished several: `-fno-tree-dce` (0048c864, 00438e68, 0040ffe8), `-fno-tree-copyrename` (00323c84, 004e03ec),
    `-fno-loop-optimize` (003f9578), `-fno-tree-dominator-opts` (003fd0e4), `-fno-strict-aliasing` (001cfa30).
  - Open, close: iterator pops with volatile members (004ea358), 40-byte vertex setters (004d6100, 004d64e4), the
    `vsldoi` pair 0040ffe8/0041007c/00410110/004101a4 (0.12), message builders with uninitialised bitfields (004a4ce0).
- **Heron, flag sweeps over the open templates and more look-alikes (2026-12-27): since 38,801**
  - **Sweep every near miss over every `-fno-*` flag** (`tools/research/flagall.py`, one or two flags at a time, over all
    open templates at distance < 0.15): 1 in 6 gets closer and 1 in 25 becomes exact with no new thinking (0003fc70 ×3
    `-fno-schedule-insns`, 00356e64/00359654 `-fno-strict-aliasing`, 00960a24/00960c98 `-fforce-addr`, 00197d38
    `-fno-tree-loop-optimize`, 004ffb78 `-fno-tree-fre`, 0086e6d4 `-fno-exceptions`). Run it before giving one up.
  - Script value readers (`li r8,0` scheduled before `mr r11,r3`): `-O2 -fno-tree-dce`, the
    `if (!a || !b || !c) return 0; .. return 1;` form, `R* r = (R*)((u32)n * SIZE + (u32)list)`, hashed names stored as `void*`;
    a field stored right after the last call, before the global is reloaded, is a union with `char[4]` (0042f9e8, 0049912c,
    00499c28, 004b14d8, 0042f410).
  - A null test that lays its block inline although the block contains calls tests a *pointer* field; an integer field sends the
    block out of line (000617d4, 00062258, 009bc780). A comparison chain testing 1, 2, then 0 is a `switch` (00302738).
  - When only the first branch differs, invert the source test: `if (!ok) return; ..` where both ends repeat the epilogue
    (005526f4, 005e7f98, 00673e08), `if (!(t > 0.0f)) {..} else {..}` (005033bc).
  - `cntlzw` after a 0/1 value: the inline predicate is `if (x) return 1; return 0;` and the caller writes `p() ? 0 : 1`
    (007fadc4, 00718d88). `cror`-less `bge`: `!(a < 1.0f)`.
  - `mr r10,r3` copying an argument early: the value loaded into r3 is the next call's first argument (002afea0).
  - Struct copies call memcpy without the `clrldi` a written call would give: `s->d = *b` (000fc4ec).
  - Sorted caches with other entry sizes: only the padding before `key` changes; the index is
    `(u16)(((u32)e - (u32)base) / sizeof(e))` through an int function (001d0ebc, 001d1d58, 00226984).
  - A sort whose swap address is computed once: the temporary is built by a constructor from a pointer (0048a220, 004abef4).
  - One-scheduled-instruction misses no flag moves: 005529cc, 00552d90, 005aaa00, 0065a010/0065a268, 0001ebdc, 001d44a4,
    00900e78, 004695c8 (`bne+` on the last of 15 calls). Written, still far: 003c7f88/003c8530/003e5c7c/003e64b8 (packet
    writers whose copy block is inline), 00280f00, 00272068, 00268cd4, 00268f10, 002698fc (`next_same` in caches), 0086dfcc.
  - Wider look-alike list (`resemble.py` at 0.68): 39 more from about 50 written. `clrlwi r9,r3,24; extsw r3,r9` and binary
    searches that end in `li r0,0; clrldi r3,r0,32` (00127668, 00423d08) are `-fno-tree-copyrename`; `add r9,index,base` is
    `-fno-tree-copy-prop` (003b42ec, 003f916c). In a binary search `cmpw lo,hi` against `cmpw hi,lo` is the order in which the
    two are declared. Net requests: the header struct filled *after* the parameter array, `b` before `a` (006b3d44, 006baaf8).
    Also open: 006edeac 0.40, 007748b4 0.19, 008c5564 0.15, 00563e60 0.16, 0023331c 0.09, 0081016c 0.10, 0043433c 0.36. Open and close: 003476cc 0.03, 004481bc 0.06, 00490294 0.09, 00923edc 0.09, 0006d0bc 0.05, 005476d8 0.04, 0049923c 0.05,
    00401684 0.07; far: 0012165c, 001217f8, 007a1fe0, 0090fb98, 0076d21c, 000cc8d0 (null test kept in cr4), 0002e280, 0052ea38.
- **Heron, look-alikes, untried near-twins and constructors with unwinding
  (2026-12-27): since 38,177** (`src/game/pair_*.cpp`, `fn_*.cpp`). What
  decided them:
  - **Constructors and destructors of menu objects** (008dd56c, 0080e37c,
    00902f18, 006d20f8, 00314c7c, 0052dbac, 006a79d4, 002503d4, each with its
    twin): `struct D { X x; E e[3]; M m; D(); }`, where `X : Bs` has the owner
    pointer at 268 and calls `fin()` in its destructor. The 28-byte element is
    **two classes**, `struct E : Z { E() { c(); } ~E() { clr(1); } }`, with all
    stores in `Z::c()`: written as one class the loop counts up, not down.
    Same-file callees that may throw need a body that calls an extern
    (`stub_any()`), or the element's landing pad disappears. An array member
    wrapped in its own struct (`struct { E d[3]; } d;`) swaps the operands of
    the loop's compare (00314c7c, 006d20f8). An owned `void*` keeps the release
    in line, a `u32` moves it out.
  - **A second zero register means another type.** `li r0,0` and `li r7,0`
    both stored with `stw`: the second holds `0.0f` (007e020c, 0011803c); a
    third one stored with `sth` belongs to shorts assigned before the ints.
  - `u64` flags with a bit cleared by `ld; rldicl; rldicl; std` right after a
    char array: `u64 a:16, b:1` continues in the same 8 bytes (0011803c).
  - Network requests (0012d13c, 0012d2ec, 0012c438, 0012c5ec, 0012cac0): an
    array of `{ name, type, V(value) }` with a 16-byte aligned `V` and a
    `{ 0, 0, V() }` at the end; the `fn_00138ec8` result is returned as
    `h == 0 ? 0 : 1`, not `h != 0`.
  - Reference counts: `static inline int dec(volatile int* c)` on `&p->n`
    (005dc1c4, 0008e024, 0052dbac).
  - `if (a == 1 || b == 1) { ...; r = 0; } return r;` with `int r = -1`
    (005ee79c). Handles kept as `u32` avoid an `extsw` before a call.
  - `for (int i = 0; i != n; i++, e++)`: `beq` and `mtctr` without a minimum;
    `(E*)((u32)n * 8 + (u32)b)` for `add r9,r9,r27` (005ca1bc, 005287e4).
  - `bool b = (int)i == s->sel;` before the call in a `for (s64 i...)`
    (00775ed0, 0077601c). `cmpw n,i+1`: `-fno-tree-dominator-opts` (003f7c60,
    003f9400, 002503d4). `for (u16 j...)` counts with `n-1`/`+1` (008f5e54,
    008f5fb8, 006bb844, 006adbdc).
  - `extern struct Hx g;` and `&g` instead of `extern char g[]` keeps the
    address from being hoisted (00356e64). `(u32)(f >> 63)` for a test of bit
    63 (00246a48). A handle returned as `u32` changes the block order
    (003a7028) and saves an `extsw` (0043ee48, 00415f08); a two-valued enum
    gives `clrldi r3,r3,63` (005df4f4).
  - `cmpdi rN,0` on a parameter: a pointer that is only tested, or a `u64` id
    (003a0e08). `clrldi rN,r4,32` on entry: `u32` cast to the pointer (0073bea4).
  - Flags that solved near misses: `-fno-strict-aliasing` (00356a80, 001129d0,
    0079ab2c, 005caa80, 0045c230, 00112aac), `-fno-tree-dce` (0014dc20,
    0012a864), `-fno-ivopts` for loops over 2 to 5 fixed elements (0072d9bc,
    0062dc08, 00910c74, 00732a58), `-fno-tree-copyrename` (003f42d4),
    `-fno-loop-optimize` (003a1398), `-fno-tree-loop-optimize` (003fb908),
    `-fno-if-conversion` (0009ed48), `-fno-reorder-blocks` (006126f4),
    `-fno-gcse` (0087643c).
  - Cocktail sorts: one template matched 21; 00463258 swaps 60-byte records
    through a 40-byte temporary, a bug of the original. A table ended by -1
    copied to the stack: `T t = g_...; for (int i = 0; t.a[i] >= 0; i++)`
    (008034d0, 0092c2bc, 0069e14c).
  - Two flag bits around a pointer test merge unless read into locals first
    (009823f8, 00786310). `(k == 43) * 2 + 1` instead of `?:` (00786310).
  - **A saved register for the root vtable means your callees may throw.** If
    the original loads `0135dbe0` into a scratch register and has no landing
    pad, declare every callee `__attribute__((nothrow))`: scores went from 0.7
    to 0.1 at once (the `CMenu_GeoNet_*` constructors 0079ba08, 00756d4c).
  - **An extra landing pad that only resumes** comes from a member with an
    empty inline destructor (`struct Em { int a[2]; ~Em() {} };` as the first
    member, 00567894).
  - Runs of `lis; ori; and` clearing one bit each are plain 1-bit fields: the
    first two or more merge into one mask, the rest stay single (00879c9c,
    00275eb0, 00882ee4); a wider field is cleared with a rotate instead.
  - Not solved: 990f80 (inner struct's address isn't folded), 0011803c 0.22,
    002a2340 0.065 (two copies of `this` swapped), 0002a060 0.046, 007e020c
    0.19, 00417f74/004175cc 0.055, 00965684 0.30, 0014b764 0.25.
- **Heron, more families, mostly pairs (2026-12-27): 154 functions**
  (`src/game/pair_*.cpp`, families from `build/heron/fam3.txt`, then the
  random template search for the last registers). What decided them:
  - **An `int`-returning callee instead of `void`** changes the argument order
    (`li r4; li r5; mr r3` instead of `mr r3` first): 00981e28, 009828e0,
    009a13b8, 0036a4c4. Try it on every near miss with that symptom.
  - **`for (s64 i = 0; i < N; i++)`** keeps the multiplication in the loop
    (`rlwinm; subf; add`) and ends in `cmpdi rN,N` (0001d474, 0001d144).
  - **Operands of a compare follow the order in which the variables first
    appear.** `cmpw r4,r0` (key, member) needs the key to be used before the
    member is read: a copy at the top (`u32 kk = k;`), or `int lo = 0`
    before `int hi = n - 1` (binary searches 0027638c, 00276840).
  - **Members inside an array make GCC reload the others after a store**
    (text windows 00746374, 00776174, 0079bfa4, 0074e5e0, 007827a0):
    `C c[1]` in the struct, `s->c[0].cur`.
  - Loops over a small fixed array with a pointer kept apart (00702df8,
    00702fc8, 0073a064, 007bbc40): `-O2 -fno-ivopts`.
  - Scroll lists 0071af90, 0074fe10, 00784224, 007a32a8: plain -O2,
    `W* w = s->w; U* u = &w->u;`.
  - A constant that isn't folded into a bit-field store (`li r9,1; clrlwi
    r9,r9,31`): `-fno-tree-dce -fno-tree-dominator-opts` (0043beb0, 0043cea8).
  - `xoris; cmpwi` in a switch on a hash: `-fno-schedule-insns` (005a0908).
  - Argument records with a copied 16-byte tail: `-fno-strict-aliasing`
    (0011718c); records returned by value need an inline constructor
    (007981dc, 007bf864, 007b8d10).
  - Creators with landing pads (009a389c, 009a3280, 009a3a44): `operator
    new(size_t, H*) throw() __asm__("fn_009aa764")` and its `delete`.
  - Two flags left by an `if` on bit-fields: `-fno-reorder-blocks` (006128a0,
    006127d8).
  - Close, not solved: 0056e3ec/0056e508 0.08, 000e9bbc 0.09, 006acdec 0.04,
    005acd88/005acaa8 0.03 (`stdu` before `mr r3,r5`), 00574e10/0057765c 0.02,
    000f3a00 0.05, 0049f824 0.03, 0014dc20 0.06 (`-fno-tree-dce`), 0031a460
    0.15, 004ef030 0.18, 004e66e0 0.21, 00306074 and 007f80f8 0.03.
- **Heron, families written from one source (2026-12-27): 110 functions**
  (`src/game/pair_*.cpp`).
  - **A variant class, 0x39000-0x3dc00** (kind byte 0-6 = s8, u8, s16, u16,
    s32, u32, float; getters 00039b00 ... 00039ec4, setters 00039fe8 ...
    0003a198): 20 operators. Each is `V* f(V& a, const V& b)` with `switch
    ((u8)promote(a, b))`; promote is 0003ac68 and *takes both operands* (that
    is why the second is zero-extended on entry). `+ - * == != < > <= >=` are
    plain `-O2`; `& | ^ << >>` need `-fno-crossjumping`. `/`: `T y = get(b);
    if (y != 0) set(a, get(a) / y); else set(a, 0);`. `&&`: `bool r = false;
    if (get(a)) r = get(b);`. Open: 0003d878, 0003da90 (one swapped pair in
    the shared tail of the s32 and u32 cases), 0003c334 (`%`; the float case
    jumps into the s32 case's tail).
  - **Save-chunk writers and readers** (header `u16 0xfffe; u8 cmd; u8 pad;
    u32 len:24, x:8`, trailer `u16 0xfeff`): `-O2 -fno-tree-sink`, `8 + p`
    written out each time, `u32 m; u8* q = 8 + p; m = 0; Hd h(c);` for the
    stack slots (003a5a74, 003a5250, 003abdd4, 003bb160, 0041cd84, 004121fc).
    Open, 0.03: 003c8348, 00413448, 0041ec30, 003fb07c, 003c7f88, 003e5c7c,
    003e64b8, 003c8530. The three cursors that start equal are copies the tree
    passes don't merge: integer types different from the pointer's keep them
    apart, and `-fno-tree-copyrename` helps; left are `mr r6,r10; li r5,8`,
    which belong before the first branch. Also 003cae84, 003f3494, 003cb090,
    003aac5c, readers 003cab94 and its five copies.
  - **Sorts of a passed array** (004a0a1c, 004a0c54, 004418cc, 00444198,
    00458168, 00443fe0, 0044040c, 004a8bb4): the swap copies records with
    `__builtin_memcpy`; a call is predicted unlikely, so it moves out of line.
  - **Lookups 00236448, 002360e8, 00236608, 00236cbc, 00236e98**: the class of
    `cache_001f2554.cpp` with 232-byte entries. A by-value class parameter with
    a copy constructor is a pointer used without `clrldi` (00236aac, 0.05).
  - A byte array split off + 16: put it in a nested struct whose first member
    is `char p1[1]`. 0039a088 and its seven copies stop at 0.11 (`-O2
    -fno-tree-dce -fno-loop-optimize -fno-tree-loop-optimize`); 003ec7ac and
    its seven at 0.035 (`fmr f0,f31` in a cold block of its own).
  - **Resource commands 009a158c, 009a1ac0, 009a2a00, 009a1dc8 and its three
    copies**: `-fno-sched-interblock` for those that allocate, members written
    through a second pointer of another class type. 009a1bfc, 009a20ec, 009a248c, 009a2830 stop
    at 0.05 (two swapped pairs).
  - Finds: 0043acd8, 0043b958, 0043caa8 need `-fno-gcse -fno-tree-copyrename`.
    Sorted inserts 003f8ed4, 003f8c30, 003f8980 (152-byte records). A 32-byte
    clear in 32 `stb`: `__builtin_memset` of a `char[32]` (0073f834).
  - Close: 00655494 and 7 alike (`li r5,0` after r6-r8 before
    fn_000769b4), 00024ccc (`stbu`), 00528ea8, 00529134, 005293c0 (0.03: the
    else block's place), 006ca7ec (registers), 000e7be8, 000e52f0, 000eb2a8 (0.25).
  - `tplrand.py` now also mutates lifted sources (`m_lifted`); what the pruned
    lift leaves within 0.15 gave 7 of about 90. `port_sib.py` on the new look-alikes
    gave 2 of 100 in half an hour: not worth repeating.
- **Heron, the smallest functions by hand, and a flag sweep (2026-12-27):
  731 files** (`src/game/pair_*.cpp`). Batches of 60 to 100 of the smallest
  unmatched functions below 0xa1ff20 (`dis.sh`, then one `tpl.py` template
  each): 45% match at the first try, 20% at the second. More than two or three
  rounds on one function don't pay. **`tools/research/tplflags.py` then tries
  each optimisation flag on every open template: 76 of the matches carry one.**
  A flag is a guess about the file: some of these may have a plain `-O2`
  source nobody found, so try that first when a neighbour is written. Seen:
  - an index that is multiplied again on each turn (`rlwinm r0,r9,6; addi
    r9,1; add`): `-fno-loop-optimize`/`-fno-strength-reduce` (00127278,
    001425dc, 0014c3e0, 00577884, 005958a8, 00953364, 004a945c);
    a loop that ends `cmpwi r31,3; addi; bne`: `-fno-tree-loop-optimize`
    (009693b4, 00967b54); `-fno-ivopts` (00445694, 005c9104).
  - `-fno-tree-ter` (00011b94, 00011bc8, 001d0474, 002305dc, 0023061c,
    00210a4c, 003f6fd4, 0062cb78, 00953544); `-fno-schedule-insns` (0007c1d4,
    0037065c, 0059b038, 007ad494, 009a6000); `-fno-strict-aliasing` (000d8d1c,
    00525838, 0051c2ec, 008dab14); `-fno-tree-copyrename` (0014fed4, 002389e4,
    008c4d5c); `-fno-tree-pre` (005b38d0, 005bc588, 005c0a40);
    `-fno-tree-dominator-opts` (00910ecc, 0091b63c, 009218f8);
    `-fno-reorder-blocks` (00324088, 0048fa28); `-fno-gcse` (008e5e34,
    0080ed20); `-fno-tree-sink` (002804d4); `-fno-if-conversion` (005dbc28);
    `-fno-regmove` (005179f8).
  - From the longer list: `-fno-tree-dce` (00341598, 003fc0f4, 005a16c8,
    0066012c, 00983170); `-fno-tree-sra` (0003f620, 0048bd54);
    `-fno-guess-branch-probability` (001986f8, 001983c8, 002b8180);
    `-fforce-addr` (006accb4); `-fno-tree-ccp` (005c1118);
    `-fno-rerun-loop-opt` (00140c84); `-fno-sched-interblock` (00825c54);
    `-fno-tree-copy-prop` (0080f32c). An `if (this != &o)` handle assignment:
    `-fno-reorder-blocks` (000d0868, 000d5bf0, 000d5c74).
  Idioms:
  - **A run of zero stores: the first `st` in the listing is the last statement
    of the source**, the others keep their order (000fd9e8).
  - **Tables behind one TOC slot** (`lwz 2428(r3)`): the file's statics share an
    anchor. Put `static char pad_@A[2428]; extern "C" { static char*
    __attribute__((used)) stub_anchor_@A() { return pad_@A; } }` before
    `static T tb[16];` (0054bbd4, 000356c0, 0006f050, 005a2c78, 008bc090); for
    constants the same with `static const` (007fb304, 003eb2a4).
  - `cmpwi r3,k` with the first entry's return at the end: a lookup in a
    `const E ta[]` whose first key is known (00925360, 001ce1e4, 0082724c,
    008272b0); a key loaded from the table: a plain static one (0073099c).
  - An offset is split into a multiple of 16 and a rest under 16 for each level
    of nesting: use nested structs (005716d4, 0057183c, 005ebd68, 004ce5bc).
  - `li r9,0; mr r3,r9` in a find loop: `E* r = 0; for (..) if (..) { r =
    &s->e[i]; break; } return r;` (0045a058, 0039cd0c, 00212cb0). `clrlwi
    r0,r11,16` in the loop: a `u16` index (009564c8 stays open).
  - `cntlzw; rlwinm 27,5,31` for a negated test: `!id(x != 0)` with an inline
    `id` (over 50). `rldicl r0,r0,N,63; cmpwi`: a bit-field cast to `int`, or
    returned by an inline getter. `clrldi r3,r0,61` (62, 63): an enum of 3 (2,
    1) bits as return type (00280da0, 00980634, 00280ad0).
  - `cmpw` order: copy one side to a local, or swap the operands. A
    byte read once as `char c = *s` and compared as `c == *p` (00085f68).
  - `if (k) f(s, 1); else f(s, 0);` gives `li r4,1 .. bne .. li r4,0` before one
    call (004e1014, 004e750c). An out-of-line call that comes back (`bne` to
    the end, `b`): the tested field is a `u32`, not a pointer (00154124).
  - `srawi; xor; subf; srawi; and` on `r3 ^ k`: `if (r) r = r == k ? 0 : r`
    (00a140c4). `r > 0 ? 0 : r` (000e8200).
  - Switch cases with the same body written twice give `cmpwi 2; beq; cmpwi 3;
    beq; cmpwi 1; beq` instead of a range test (00280ad0).
  - `ori r9,r9,1; stw; lwz; ori r0,r0,8`: a `volatile` member (000f7828). `lbz`
    from the middle of a flag word whose other bits use `ld`: a union with
    `u8 b[8]` (0017cb48). `w &= ~0xc000ULL` (0017b90c) against a bit-field.
  - A local float struct read from a vector parameter: `(const v4*)(u32)&v`;
    `li r0,0; std; stw` before it: the struct is cleared through a union
    (000c45e8, still open). `P q; q.a = ..; fn(.., q)` for a struct by value (008029d4).
  - Struct-returning functions (`bl memcpy`, `mr r3,r28`): `E f(S* s, s16 i) {
    return fn(s->p)->e[i]; }` (00710044, 00723f00, 00728cb8).
  - A reference count read again after the store: `volatile int` (002d3158).
    An enum made of two bit masks: a `switch` with many cases (00280e80).
    `lbzu` in a byte swap: an inline `sw(p, a, b)` (005da854). Two adjacent bits
    cleared with `rldicl; rotldi`: two 1-bit fields (0089fd00).
  - An array element passed on without `extsw` is `u32` (007b8a18, 008e7a98,
    0078d38c); a parameter passed on without any extension is `u64` (00643430,
    00651cf8). A call that leaves r3 alone takes the object as its first
    argument (0020d1f4). `mulhw` by 0x20005 is `% 32767` (00968db0).
  - A parameter kept across a call in r31 with a 128-byte frame, where ours takes
    r29 and 144: it is a `u8` or `bool`, not an `int` (003e2f84, 00212d04).
  - Four neighbouring bytes tested one by one where ours merges them into an
    `lhz`: test them through inline getters (0072712c).
  - An offset split as `s->e + i` (`addi r0,r10,4; add r0,r0,r9`): return
    `(E*)((u32)s + 4 + i * 8)` or a local pointer to the array (0030f760).
  - `lift.py` took a prototype with more code after it on the line for a
    definition and dropped its own copy (0007bb20 lost in a merge): fixed.
  - A direct `b fn_...` at the end is a callee in the same file, too: `stub_`.
  **Second part: 273 more (36,852 to 37,125), by families.** `resemble.py` after
  each install, then `tools/research/families.py` (unmatched functions of one
  shape, or with `-c` sharing a callee): solve one, port the rest. More idioms:
  - **`rldicl r,r,N,63; cmpwi` is a `bool f : 1`** (about 50 solved; a plain
    `u32 f : 1` folds to `rlwinm`). Bit from the top: N-33 of an `lwz`, N-1 of
    an `ld`, N-57 of an `lbz`. `= false`: `rlwinm 1,31; rotlwi`; `= true`:
    `oris`/`ori`. `lbz` when the struct holds only bytes. `permute.py` got the
    form `bool_bits`; all its variants gave 2 matches in 195,000, so only the
    shortest run by default (`WKC2_PERM_ONLY=bool_bits` for all).
  - Two flag tests with a second `lwz` between them: `volatile u32` (0013ea44).
  - **Pool lists:** `struct L { E e[N]; int h, z, n; E* first() { if (h < 0 ||
    !n) return 0; return &e[h]; } E* next(E* p) { if (p->n < 0) return 0;
    return &e[p->n]; } }`; the second kind has `u16` 1-based links. A lookup
    returning the element needs iterators returning `u32`.
  - **Binary searches:** `int lo = 0, hi = n - 1; while (lo <= hi) { int c = (hi
    - lo + 1) >> 1; int m = c + lo; .. }` (00487ae8, copies), also with `/ 2`
    (00033138, 0037a568) and `while (!(hi < lo))` with `(hi + lo) / 2`.
  - **Script commands** `int f(SV* v, int n)`, `struct SV { int t, v; }`:
    fn_0003f9e4 reads an int, fn_0003fa18 a float, fn_0003faac a string,
    fn_0003fab4 pushes the result; `v++` in each argument, also in both arms
    of an `if` (0034db0c). Colours (004f3160): `float a[4]`, divided by an
    inline that takes `const float*` and stores through named locals, with a
    `stub_` that has a visible body (`g_any++`), or the local lives in
    registers and other `-O2` forms never match.
  - `cmpdi cr0,rN,0` on a pointer parameter: only tested and dereferenced,
    the walking pointer is another variable. `cmpdi cr7,r4,3`: an `s64`.
  - `addi r9,r5,176; extsw; add r9,r3,r9; stb 16(r9)`: an int index into an array
    two levels down (`struct In { char z[8]; u8 b[256]; }; struct S { char
    z[8]; In n; }`); with the array directly in the struct GCC adds 176 and 16.
  - `if (e) { void* r = e->r; if (f(e, r, k, 1) && g(e, r, k) > 0.0f) b = 1; }` with
    `-fno-tree-dominator-opts`: 006adb20, 0083f9ec, 008c0e44 (more copies:
    008deaa8, 008f8534, 007e5b94).
  - An enum return of two values: `clrldi r3,r3,63` (00993d10); a pointer read
    before the flag test (`void* r = e->r; if (s->f)`) for the effect loops
    `for (int i = 1; i >= 0; i--)` over a `u16` table (006368c8).
  - **An array in a union** (`union U { s16 v[3]; struct { s16 x, y, z; }; }`,
    stored through `u.v[i]`) aliases everything: stores GCC would move past the
    epilogue's loads stay in place. 003b84e4 and 5 copies match so with plain
    `-O2`, where `-fno-strict-aliasing` only came close: try a union before
    accepting that flag. 003bc798 writes the colour's field instead of the
    alpha's in one branch (a slip in the original).
  - **The class at 0x38a000-0x3c5000** (55 unmatched functions called its
    `virtual u8 on(u32)`, vtable offset 1100; 26 matched, about 30 left, see
    `src/game/pair_003963f0.cpp`, `pair_0038bd44.cpp`): `E e[30]` at 592 (84
    bytes: `u8 id; u32 n : 7, f : 1; char s[48]; int w[8]`), `C b[28]` at 368
    and `C a[14]` at 3624 (`int k; s16 h; u8 b`), `u32 w[768]` at 3112 (2 bits
    an entry, `(w[i >> 4] >> (((i & 15) ^ 15) * 2)) & 3`), colour arrays in
    unions. What closed them: take the array's pointer first (`E* e = s->d.e;`
    gives the second copy of `this`), `u16` loop indices, the flag kept as `int`.
    A 7-bit count read through `int cnt()` gives `rldicl ..,57`. Open there:
    003acc90, 003bcec0 0.07, 003aefc0 0.04, 003961d8 0.26, 003bbabc 0.18,
    003bbbec 0.22, 0038dcac 0.27, 00396070 0.37.
  - **`tools/research/vslot.py`** lists the unmatched functions that call one
    vtable slot (`-t`: the slots with the most users: 404 has 41, 1096 has 19),
    which finds such a class at once.
  - **Destructors with arrays of handles** (0015d114, 0015d82c, 0015f8d4): `P h;
    P hs[19];` members and an empty body. The order of the loops' `cmpw` turns
    with the handle's inline methods, or with `-fno-tree-dominator-opts`
    (D2) and `-fno-tree-copy-prop` (D0). 00208dd8 and 3 copies: two handles
    around a member the body closes.
  - Stack arrays cleared with `stvx` and then single fields set to 0 again
    (0013a820 and 2 copies, 0.21): `R r[4] = { { name, type }, .. }` where the
    missing members have a default constructor (`P() : x(0)`).
  - The byte colour setters (0039a088 and 7 copies): 0.24 to 0.29 with
    `u8 b[3][4]`, `-fno-tree-loop-optimize`, `c ? c[i] : 0`; the loop's counter
    and the fourth byte's register are left. Operators on a typed value
    (0003c598, 0003c734, 0003c8d0): 0.07 with `-fno-crossjumping`, ours extends
    the second pointer. List lookups 005bc5c8, 009b0528, 009b0a4c, 009b1710,
    009b1c50: 0.02, one `clrldi` of the element too many.
  - Closest of this part (distance): 003ec7ac and 7 copies 0.03 (`fmr f0,f31`
    belongs in an else block at the end); 008fcda4, 008fccb4, 008fce90,
    00655494 and 4 copies 0.07 (`li r5,0` comes after r6-r8); 00702fc8 and 4
    copies 0.04 with `-fno-ivopts` (`ld r29` first); 0012f600 and 2 copies
    0.09 with `-fno-ivopts`; 006ac318 and 2 copies 0.10 with
    `-fno-strict-aliasing`; 003f7fa8, 003f7dc8, 003f7eb8 0.05 (operand order);
    002e43d8, 002e44a0, 002e4568 0.10; 005aaab8 and 4 copies 0.17 (`o + 8`
    computed before the calls); 00336530, 001bd830, 00340a38, 0033dee8,
    001658b0 0.02; 0039a9e8 and 2 copies 0.5.
  - Closest of the first part: 005782a4, 002218a8, 00083080, 00131838 0.04 with a flag;
    00a1389c, 00891118, 008c250c/008e03dc (order of two stores); 00143e58,
    004d5548, 0055e700, 00491b50 (scheduling); 0097186c family 0.12;
    004673ac/004682e4 (a tail call where the original has `bl`); 0057ca60,
    005b4b50, 005bd00c (one template: a list in a pool); 001bc92c/001bfad4;
    00099830/00099ac8/0009b1fc; 0018c5f4/0018c65c.
  **Third part (37,402 to 37,582): table sorts, look-alikes, Havok-allocator
  landing pads.**
  - **`tools/research/tplrand.py`: random mutations of hand-written templates**
    (statements moved, compares turned, temporaries added or inlined, int types
    exchanged, tests split) scored by instruction, 100 tries a second. On the
    first 40 of 180 templates that had stopped at 0.01-0.12 it solved 17, most
    within 64 to 900 tries (0033dee8, 00340a38, 006139ec, 00575d60, 00473ce8,
    0049bd24). Write a function until it is within 0.1, then leave it to this.
    `port_sib.py` with `WKC2_FAR=0.45` makes such templates from look-alikes.
  - **Table sorts** (a cocktail sort over a global table, 46 of about 50):
    `int lo = 0; int hi = g->n - 1; do { sw = false; { R* p = &g->list[lo]; R* q
    = p + 1; for (i = lo + 1; i <= hi; i++) { if (p->key >= q->key) { swap; sw =
    true; } p = q; q++; } } if (!sw) break; hi--; .. lo++; } while (sw);`. The
    operand order of the compares moves with an unused inline `record_at`, the
    temporary's scope, a copy-constructor temporary (`R2 t(p)`), a record tail
    of a class with an empty constructor, `first`/`last` copies, declaration
    order: random draws from these natural forms solved most within 400 to
    2,500 tries (`src/game/pair_0046*.cpp`). Open: 0037ab98, 0037ae64, 00436a40
    0.01, 0049c890, 00471b04, 00473ce8, 004953b4 0.02-0.06 (one compare),
    0049c64c, 0048ee2c, 00474130, 004720ac; 0001ebdc, 0003e2a4 not written.
  - **Classes in Havok's thread memory** (about 32 users of fn_00bc3b50 and
    fn_00bc3c50): `extern __thread tlsr t;`, `operator new(n)` storing `n` in the
    `u16` at 4, `operator delete` reading it back, one macro for the class tag
    (`pair_000986dc.cpp`, `pair_000ba618.cpp`, `pair_000aa7e4.cpp`). Flags that are
    `bool`, not `u8`, let the scheduler move the vtable store. No `local-exec`
    model: it matches through the plain `extern __thread`.
  - **Objects of the pool g_0150c410**: a root class with `u32 f4, f8, f12` and an
    `operator delete` calling the pool's second virtual (`pair_0093b63c.cpp`,
    `pair_00935664.cpp`, `pair_00937fc8.cpp`); refcounted handles `{ u32* p; u32 off; }`.
  - Open there: constructors 000aee7c, 000affa0, 000afba0, 000afda0 (0.20),
    000ac450, 000ac638 (0.30: the zeros use two registers); 009364dc 0.02, 009361a0
    alike; 00098de8 0.14, 001e60fc 0.11, 0017d2d4 0.36, 000baedc 0.20 (its twin
    000ba618 matches). Not written: 002ce708, 002ce998, 000af4c8, 000af834,
    000ada44, 000aa4f8.
  - `(int a, int b)` set-up functions tested against 65535 are static
    initialisers written `if (!(a != 1)) {..} else { if (a == 0) {..} }`
    (00268a30, 00109640, 00244468).
  - A result kept in a one-member struct and returned through a cast gives
    the shared `li r3,0; clrldi` exit (0045c1b4, 0045d548, 0045d4cc). As a
    permuter form: 42,369 variants on 1,600 functions, 0 matches, dropped.
  - A handle passed by value: `clrldi rN,r3,32` on entry (00166090, 001660f4).
    `return (void*)s->d` with a `u32 d` saves an extension (0031960c).
  - Closest look-alikes left: 004a6938 0.01 (`add`), 004408e8 0.02, 00446c08
    0.03, 005f2500 0.04, 008590ec 0.05, 00612d3c 0.05, 004480c4 0.06, 004416f8
    0.07, 00410c2c, 004450f4 0.10, 00458ae0/00458b38 0.13, 001444e4 0.24,
    001774d4/0017754c/001776a8 0.3.

- **Heron, ports of matched functions to their look-alikes (2026-12-27): 270
  functions** (`src/game/pair_*.cpp`, `sib_*.cpp`). `tools/research/resemble.py`
  lists the unmatched functions whose opcodes resemble a matched one anywhere
  (390 at 0.86 or more). Take the sibling's own source, its flags included
  (`config/flags.txt`), and make the one or two edits the listing diff shows:
  over half match at the first try. `port_sib.py` does the pure renames by
  itself; its search over small edits found nothing after round 1. Idioms:
  - Callee prototypes that return `int` instead of `void` move the argument
    set-up (`lwz r4,TOC` before `mr r3,r29`): the table loaders 004896dc,
    0048ab48, 0048affc, 0048b170, 0049ce3c.
  - Lookups with `cmpdi r4`/`cmpd`: the id is `u64` (0031aad0, 00322b4c).
    Sorted caches (0004c184, 001f1e80, 001f2084, 001f2288, 00201534, 001f2984):
    always `u16* t = indices()`, `mid = (hi - lo) >> 1; mid += lo`.
  - Binary search: `cmpw hi,lo; blt` against `cmpw lo,hi; bgt` is the order
    in which `hi` and `lo` are declared (GCC compares the older variable
    first); `add r3; clrldi r3,r3` comes from an inline `Rec& rf(Rec*, int)`
    (0042cebc, 0042d000, 0042d144).
  - `li r0,0` and `stw r0` beside other zeros in r31: a `float` cleared with 0
    (007ff17c, 008001e4); a `void*` member instead of an `int` moves the store
    past the next `mr` (00481c98, 00483d9c).
  - A destructor copy that also calls `fn_01056574`/`fn_00bc8190` is the
    deleting one: `D0Ev` in the `// as` line (000d7744, 000da1d8, 004c893c).
  - `u16 >> 15` is a one-bit field (00556a2c); a 36-byte clear is inlined for
    a `u32 b[9]` struct and calls `memset` for a `char b[36]` (00956bfc).
  - A getter stub without a side effect (`{ return g_any; }`) lets the caller
    keep `mr rN,r3` after `li r4,k` (002d9780, 00432e70). `extsw r3,r3` too much
    in ours: the callee returns `void` or a pointer (00101024, 002a4464).
    `(u32)f` is `fctidz`, `(int)f` `fctiwz` (00325c14).
  - 003d7fd4 (chains of tail calls) needs `-fno-crossjumping`.
  - Loops over button ids (`fn(w, v, base + i)`) with v/w or s/v in swapped
    registers: put the loop in an inline helper `rel(W*, void*, u32 b, int n)`
    (00804dcc). A bounds check returning `clrldi r3`: `int i; (u32)i < n` with a
    `u32` return (004300f4). `mulli` kept in a loop: go through a member
    `at(i)` (002912d4). `clrldi r4` before a call: a `void*` parameter given
    an int field (002f3288 family).
  - `li r0,0` early and one exit: `u32 found = 0; ... found = r; break; }
    return found;` (0042ed74). A byte clear at an odd offset is one
    `__builtin_memset(a + 310, 0, 32)` (0076e210, 0076a844, 0032b61c).
  - `std` then `ld` of a pair of words: `Id id = {k1, k2}; u64 key =
    *(u64*)&id` inside the lookup (0047dfc8, 0047e2dc).
  - Loader callees returning `int` also decide which tail `mr r3` goes where
    (0045c6a4). An array walked through a `void*` (`p = (char*)p + 4`) keeps
    its own pointer instead of base + index (005c1b20).
  - Not matched: 005f2500 91% (three stores through the same pointer),
    001229fc 96% (r30/r31 swapped), 00436f84 and 00462de0 99% (`add` and `cmpw`
    operand order), 0037ae64 98%, 0048e9b0 (first swap buffer in the red zone,
    second one through an address in r5), 0038de48 66%, 004480c4 94%,
    00495dd4 87%, 000e9958 61%, 00814af4 86%, 00441650 95% and 004a6938 99%
    (`cmpw` order), 00965e4c 95%, 001776a8 67%, 0056fb48 83%, 00607230 85%,
    00798168 83%, 004408e8 87%, 004855cc and 0048590c 97% (`mr r10,r3` and
    `li r8,0` swapped), 001444e4 84%, 007951b0 and 006d5708 76%, 0023425c 52%.

- **2026-12-27, Warden: the doctor's findings as automatic forms: 3 matches,
  not worth running again as it is.** `tools/research/doctor/auto.py` on
  all 12,437 unmatched functions that lift (no Havok; 5 minutes): one name per
  global instead of one per reload, the original's strings as literals, switch
  cases ascending, descending or reversed, single-bit `|=` and `&= ~` as a
  bitfield's assignment. 2,455 have such a form; 1 matched (001ceb38,
  strings) and 413 got closer, only 28 of them to 400 or less.
  `auto.py stack` (`permute.py`'s forms on those 413 drafts) matched 0006a2c0
  and 002826fc before it was stopped after 9 minutes, unfinished. Close:
  004e7df0 (108 -> 42, bitfield).

- **Heron, copied pairs, second round (2026-12-27): 112 functions**
  (`src/game/pair_*.cpp`), same method as the entry below. Idioms:
  - **A block of members cleared last word first** (`stw 60; stw 0; stw 4 ...`,
    `sth 30; sth 0 ...`, `stb 15; stb 0 ...`) = an inlined
    `__builtin_memset(this, 0, N)` on a struct; the menu classes hold a 64-byte
    one (0084ccf8, 00889d18, 0086c170, 0012828c).
  - **Constructors of the menu classes** (one vtable store, one unused saved
    register, landing pad storing 0135dbe0): `struct Cb { char n[31]; u8 z; Cb()
    {} virtual ~Cb() {} virtual void k(); }` as base, the clearable block as a
    member with its own constructor, the rest as member initialisers
    (00836c8c). Camera classes the same way with four initialised floats in
    their own struct (005400c4). Without `// game` in the template the pads are
    missing.
  - `extsw`/`ble` against `beq` on a counted loop: `u32 i; i < n` with a `u8 n`
    field gives `beq` (003fb2e0); `n != i` against `i != n` swaps the `cmpw`
    (0055a86c). An element pointer beside the index (`i++, e++`) keeps the
    array's own saved register; the global then has to be defined in the file.
  - A same-file callee that reads its arguments (`return ((O**)a)[b + 8];`)
    isn't seen as `const` or `nothrow`-only, so the loop reloads (003ee90c).
  - `if (!x.ok(i)) return s.ret(false); W b; ...` with an inline `bool ok(int)`
    keeps `mr r11,r3` before the test (002a5a24).
  - An index helper `inline Mt* at(Mt* m, u32 i) { return m + i; }` on both
    uses recomputes the address after a call (0006f1b4).
  - `rldicl r7,r7,33,63` on an argument = `a == b` passed as `bool`; an `int`
    parameter gives `rlwinm; extsw` (007a2f94).
  - Loop clearing an array and a bitfield beside it: the `cmpw` operand order in
    a destructor loop depends on the array being a member (009a6c1c, 008dd98c).
  - `if (t) return cv(f + t->b); return cv(f);`: two inline returns end in a
    shared epilogue or in two, depending on the converter's type (003ec7ac, 8
    copies, 86%, not matched).
  - A record with a cleared sub-struct filled only after the "queue is full"
    test: a member with a clearing constructor and two plain fields set in the
    push (004eadec).
  - A 12-byte struct passed by value goes in r3 and the top half of r4
    (`ld r3; rldimi r4,r9,32,0`), 000dd1bc.
  - **A call of memcpy (fn_00bc2ee0) whose pointers go unextended** (`mr r3,r27;
    mr r4,r28`, no `clrldi`) is a struct assignment `*c = *b;` GCC turned into
    a call (0059b248, 0059b348).
  - A lookup in a std::map followed by `mr r11,r0` for each child: the accessors
    return references (`Nd*& R_(Nd* p)`), as in Dinkumware's tree; then
    `if (t->end() == it || k < key) return; erase(it);` (000f27e8).
  - `rlwinm r6,r6,0,0,29` of `n * 60`: `s & ~3` (0084d7a4, a destructor whose
    pad stores the base vtable: `~D()` with `virtual ~Cb() {}`).
  - Three zero registers in one constructor (bool, s16, int) after a `nothrow`
    call that sets the name: every member is assigned in the body (009038e8,
    00921be0, solved now).
  - **Script commands reading their arguments in a row**: `mr r9,r3; addi
    r31,r9,8` with the first call on the unmoved pointer = `get(a++)` on a
    `struct Vl { int t; int v; }` (009a0268, 00996010). A `float` first
    parameter uses up r3: `li r4,1` alone before a call is `fn(f, 1)`.
  - Vectors built from floats through an extended address (`addi r9,r1,112;
    ext r9`) = `float* p = (float*)this;` in the vector's constructor.
  - Separate returns after the last store: two `return`s in an inline member
    (001988cc).
  - A loop entered by a jump to its test at the bottom (0046bbc8, 00078478) or
    with `i * 8`, `i * 128` recomputed each round (003f49c8): not reproduced.
  - Not matched, best score: 004f1edc 96%, 005c0e44 98%, 0067a414 96% (order of
    two stores), 0048affc 96% (`mr r3,r29` after the other arguments), 0012f600
    83%, 0053aa00 81% and 005383ac 84% (vector register reused), 0007a074 93%,
    00200a58 80%, 0051aa1c 80%, 006134a8 64%, 0060b09c 60%, 0008e950 37%,
    00078478 30%, 0048a7d8 12%, 004ccdc8 23%, 00208dd8, 0038bf88, 00702df8.
- **Heron, copied pairs and constructors (2026-12-27): 79 functions**
  (`src/game/pair_*.cpp`, `src/game/pool_*.cpp`). `tools/research/copies.py
  10240 a1ff20` lists pairs of unmatched copies; those under 220 bytes were
  written by hand as `tpl.py` templates and searched with `climb.py`.
  - **An unused saved register and two vtable stores in a row in a
    constructor** (fn_00536fd4's neighbours, fn_009038e8): the base class has
    an inline virtual destructor (`virtual ~Cb() {}`) and an inline empty
    constructor, and the calls after it are `nothrow`. The landing pad goes
    away, its register save stays. With a call that may throw the pad stays
    (`stw r30,0(r31); bl _Unwind_Resume`, fn_00733540).
  - A `u64` parameter goes unextended to a function of the same file and is
    `extsw`/`clrldi` later (00146db4). `lwz; extsw` = u32 field to an int
    parameter (0069dde0).
  - `lwz; rldicl r0,r0,49,63` = a `bool b : 1` field tested directly. On a
    64-bit unit, `u8 b() const { return b; }` gives `rldicl; cmpwi`, a direct
    `(u32)(v >> 63)` gives `rldicl; cmpdi` (00508fa4, 001a7e4c).
  - `if (x->b) n++` with a `u16 n` gives `srawi; xor; subf; neg; rlwinm`
    (003c9f30).
  - Two zeros in separate registers: one of the members is a `float`
    (004e2f60, 0052efd0).
  - `std::min`/`max` by reference: arguments stored to the stack and read
    through the chosen address (0018acd4).
  - `lvlx; vspltw` of a constant = `vsplat(1.0f)` (`include/wkc2_ppu.h`),
    1bdbcc and its copies.
  - A call through a table of member function pointers: `(a->*t[i].f)()`
    (00125104).
  - `return e` where the pointer is extended again (`ext r3,r3`): the return
    type is another pointer type than the variable's (0046f32c).
  - Not matched, best score: 00432e70 91% (order of `mr r27,r3`), 0053bff4
    29%, 004d56f0 50%, 00733540 58%, 002a4464 and its three copies (one more
    register for a local's address), 001ffec4 (the `return 0` block comes
    first), 0046865c 86%, 0056f254, 002f3638 (`li r5,0` hoisted), 0044ba84,
    0019875c 72%, 001513c0 92%.
- **2026-12-26, Warden: the difference doctor on 20 hard functions.** 20
  unmatched functions of 512 to 2,048 bytes drawn at random before any tool
  was written (outside 0xc80000-0x1058000): **4 matched, 3 more improved.**
  Tools: `tools/research/doctor/` (README there).
  - 003e008c (1,428 bytes): the strings as real literals (the lifter names each
    reload of one string anew, so GCC ranks the registers differently), then
    `T* p = a0->f_4; for (int i = n - 1; i >= 0; i--) p->a[i] = 0;`.
  - 006bfa38 (988): a table copied to a local `int a[170]` out of a global
    defined in the file, a local `int b[4] = {...}`, and
    `for (int* p = a; *p != -1; p++)` over each.
  - 001719c0 (548): an argument the lifter dropped (`fn_002e4124(*g)`), and a
    flag set through a 1-bit bitfield instead of `|= 0x800`.
  - 0034c7ec (516): the switch cases in ascending order.
  - Open: 001d24a8 (851 -> 707, all blocks the same; `mr r3` comes before the
    `li` arguments: not a method, temporary or prototype), 0077eff0 (555 -> 297,
    the prologue's schedule), 008e494c (875: a counter tested as a byte but
    added as an int), 008c8610 (389 -> 372, an extra copy of a float global's
    address).
  - Not worth it: literals and defined globals applied to all the rest blindly
    improved 1 of 17. The phrasebook (`phrase.py`) finds 40% or more known
    code in only 6 to 11% of the unmatched functions.
- **Heron, functions with allocator handles (2026-12-26): 84 functions, `src/game/pool_*.cpp`.**
  `fn_0002b48c(tag)` is the *constructor* `K::K(int)` of a 12-byte handle
  (`struct K { u32 a, b, c; K(int); K() {} };`), not a function that returns a
  struct. The registers are the same either way, but the object's address
  escapes, so the last call is no longer a tail call. The handle goes by value
  to `fn_0002b9a0(K, size, 0)` (alloc), `fn_0002b8ec(K, p, n)` (free),
  `fn_0002baf8(size, K)` / `fn_0002ba04` (operator new / new[]) and to deletes
  `f(p, K, p)`. What decides the bytes:
  - a handle built at 124 and copied to 112: a wrapper that takes `const K&`
    (`Fr(const K& k, void*& p, u32 n)`); built in place: the direct call. A
    slot at 136 used twice: a local `K k(t)` shared by several calls.
  - `operator new(size, const K&) throw()` or placement `new (alloc) T`: both
    occur; the null test stays only with `throw()` or the placement form.
  - array new: `T* r = 0; if (p) { r = p; for (...) p[i].init(); } return r;`.
  - `if (ptr)` keeps the block in line, `if (int)` moves it to the end.
  - an empty-destructor guard doesn't stop a tail call when the callee can't
    throw; a local whose address escaped does.
  - temporaries' stack order follows the inline setters (000db694). A base
    constructor's dead vtable store leaves its address loaded early (005dbd64).
  Near-misses, one or two words off: 007da644, 006638c4, 0006aee0, 007e94cc,
  005179f8+00517b14, 00294508+002946b0. Not solved: 0051c5f8, 001b0778+001b0a78,
  005ee670+005ee8c0, 004cd3a0, 001d0c00, 002cbfb8+002cc340 (landing pads).

- **Heron, static initializers (2026-12-26): 53 functions, 72 KB.**
  `tools/staticinit.py` writes a game file's `__static_initialization_and_
  destruction_0(int, int)` as the file's globals (src/init/), up to 6.5 KB each.
  - One .bss block, laid out in the order GCC first sees each global used. The
    initializer's own come in source order (= address order after the two
    header objects); those lying before the header objects were used by earlier
    functions, and their source order is the order of the calls. `stub_place()`
    takes the addresses in the original's order. It must store or return them:
    passing one to a call changed nothing. Pad with ints: a char array is
    aligned to 8 or more.
  - A header gives nine constants in a fixed order (0x11af920, 11af924 as short,
    11af91c, colours fff5b2ff, f0ed83ff, ffe67dff, 11af910, 11af8d4, 11af8d0).
  - Names must be literals, not externs: registers differ. The literal's text
    doesn't matter, so the string's address stands for it.
  - 0067a968: its tables have a TOC slot each: `section(".data1")`.
  - By hand (pass the file to the tool): 0002b758, 008ffdf4, 004eab60, 0067a968, 00944a54.
  - Left: 00731978 99.7%, 0087550c 99.3%, 006fa694 98.1%,
    008930a4 97.0%, 008ede54 97% (store order of a 16-byte copy), 006cd680
    96.9%, 0004675c 92% (two repeated colours), 0008dce0 47%; not walked:
    00176164, 0022ec48, 002b1930 (its destroy block writes vtables), 008a49c8.
  - **Pool handles:** fn_0002b48c(tag) returns 12 bytes by value, and 430
    unmatched functions below 0xa1ff20 call it. The second copy in the frame
    (`char l[24]` in the lifted code) is an inline wrapper, `inline void Free(const K&
    k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }` (0006ae5c, exact).
    `tools/handles.py` rewrites lifted code so; beam.py starts from it with
    WKC2_BEAM_START=handles.
- **Heron (landing pads of game classes, 2026-12-26): 177 functions.**
  Unmatched functions with landing pads below 0xa1ff20 are mostly pairs (C1/C2
  or D1/D2 of one class): `tools/research/kin.py -p -n 1024` lists them. Read
  one with `tools/research/asm.py`, write the class as a `tpl.py` template with
  `@{a@|b@}` where unsure, and let `tools/research/climb.py` search the types
  and statement orders (`//PERM{`): about 2 minutes for ten pairs.
  - CMenu constructors that store two vtables (0135dbe0, then their own) before
    the strncpy of the name (00647664, 006fa2e0, 006fac9c, 00913a18): the first store
    goes through the parameter, the second through a pointer of a twin type, else
    the first is dropped as dead (`CMenu_ctor_*.cpp`).
  - One vtable store: a flat class on `struct Root { virtual ~Root() {} virtual
    void k(); }`. A class between adds a store.
  - Declare `memset` as the builtin, renamed: `void* memset(void*, int,
    __SIZE_TYPE__) __asm__("fn_00bc2f30")`. A plain extern gives another order.
  - A zero with its own `li` beside other zeros is a float, bool or u8 field.
  - A 16-word clear stored as 0, 60, 4..56 is written in ascending order.
  - A pad that only does `mr; b` too much: the callee cannot throw. Give the
    stub the body `__asm__("")`, or the extern `throw()`.
  - Array destructor with the compare's operands swapped: the call sits in an
    inline method of the element's base, the array in a base struct (009a9424).
  - Object with a pointer to itself at 268 (0083530c, 00929878, 0095be04, 008042ec,
    008f05f4, 0092d5d8): constructor fn_00bc8bc0, destructor fn_00bc8bb0, and
    fn_00bc8ba0 called by a method of the *base*, called from the destructor.
  - A pointer pair freed in a pad (00689fa8): copy both to locals before the test.
  - **Compares with swapped operands** (`cmpw r31,r30` for `r30,r31`, or `add`):
    one more declaration before the class is usually enough:
    `tools/research/decls.py FILE.best -n 3` (0093d01c, 009a914c, 002ae48c, 0064cfcc).
    The two copies can need different numbers: one template per address (004dc4f8
    needs none, 004de754 one).
  - A handle whose only user code is its destructor (004dc4f8: the landing pads
    release it, the constructor never stores 0) is a struct with a destructor only.
  - Placement `operator new` declared `throw()` keeps the null check after the
    allocation; without it GCC drops the check.
  - A null test GCC lays out the other way round is on an integer, not a
    pointer (004c87f0: `u32 a[10]`).
  - 28-byte record {-1, 0, 0, 0, bool 0, 0, 1, 0, int} built by fn_000368d4(this, 0)
    and destroyed by (this, 1) (fn_00bc90e0 alike); arrays of one element occur.
  - Zeros stored early, the member's address computed first (`addi r28,r3,12;
    stw r0,0(r28)` and not `stwu`): a constructor's member-init list (000c72a0).
  - The pointer at 268 is the *owner*, passed in: `X x; D() : x(this)` (0050a2ac,
    0051ce8c; there X is not at offset 0 or the registers differ).
  - `Ref<N>`/`Res` members (299 unmatched functions still use them): list the
    members, the rest follows. `tools/research/fold.py` folds the inlined code.
  Open (98%): 008c3844, 0091e0f8, 00810694, 009a6c1c, 0068ec40 (its twin 006904f4 matches).
  Open: 005e3250 (93%, place of three stores), 007ff17c (96%, `sth 206` before
  `stb 204`), 008bd434 (90%, byte stores), 00810694 (98%, one register),
  0065a010 (90%, where the frame is restored), 009a6c1c (98%, compare operands),
  004d392c (94%), 0004ad4c (75%), 006134a8 (86%), 00177ae0 (80%), 00960a24, 00733540.
  File-static objects' destructors (00197d38, 0019a15c, four copies each):
  ours loads the TOC twice.
  Second stretch, functions that use `Ref`/`Res`/loader handles (000cda8c,
  002d6d60, 004daf30, 001ad944, 004c81b4, 000d7a48, 000d9a98, 001c67c0, 000c7564,
  004d4c3c, 001ca6f8, 001f116c, 001e780c, 002adc64 and more):
  - Null test laid out the other way (the exit block falls through): test through
    an inline helper, `static inline bool nul(const Res& r) { return r.p == 0; }`
    and `if (nul(r)) return 0;` (000c70f8, 001ad944, 000c8008, 004c84a4).
  - A looked-up address that is tested against 0 is a `void*`, not `u32`: only a
    pointer test is predicted false, and its block moves to the end (001e780c).
  - A pointer to a sub-object kept in a register from the first block
    (`addi r28,r3,16` ... `lwzu 204(r28)`): the members destroyed first are in one
    member struct (004c81b4, 000d7a48, 000d9a98).
  - Loader handle with a virtual release (`p->v1()` when `--n` is 0), returned by
    fn_000c4ba4: `struct Vh` in `src/game/fn_001ad944.cpp`.
  - A 12-byte struct returned by fn_0002b48c and passed on by value explains the
    `rldimi`/`rldicr` pairs before a heap free (002adc64).
  - `cmpw` operands `decls.py` cannot swap: a private copy of the handle with
    another destructor form (000cf47c), or destroy and free in one allocator
    method (002d3774).
  - A global the file defines itself is reached by TOC base and offset.
  - `u8` index compared as `(u8)j < n * 2` with `int j` (001c67c0).
  - A four-float vector copied through the stack: `float f[4]` (not four members)
    and a copy that passes the values, `set(o.f[0], ...)` (0051c5f8, 2% -> 84%).
  - Zero stores that wait until after the first load of a struct copy: load that
    member to a local first (001e182c).
  Open: 000cc0b0/000cc360, 000cc610, 0068ec40, 002d3eec/002d469c and 00311788 (99%, the
  operands of one compare or add), 000ed528 (99%, `mr` for `clrldi`), 000edb68 (98%),
  002a2340 (97%), 001e182c (96%, two stores), 0051c5f8 (84%, float stores),
  002d3424 (84%), 00568054 (83%), 006847b8 (82%), 005e3250 (95%), 000db694 (55%, address
  of a local), 005dbd64 (88%, object holding a tree, one address extended too
  often), 000ddc7c (63%, registers), 004ce6d0 and 00537dd4 (39%, `new` result extended
  once and not twice), 002cbfb8, 004cd3a0, 001f62f4, 001b0778, 005ee670, 001d0c00.

- **Warden (hkpConstraintConstructionKit and more pairs, 2026-12-23): 21 of 27.**
  Exact: 00e719d8, 00e71ba4, 00e71d70, 00e71e70, 00e72108, 00e7228c, 00e726f0,
  00e73058, 00e732d0, 00e737fc, 00e73904, 00e73a10, 00e73b10, 00e73d14 (the
  constraint builder: append a command number, an index and vectors, add to
  the sizes), 00e3c744/00e3cdf8, 00e712f8/00e71404/00e714f4 (destructors),
  00de7744/00de7814 (constructors), 00cf3ee8/00cf3fec (destructors; landed after
  the rest).
  - Array append: `d[n++] = t;` with a vector class that has its own
    `operator=` (a plain struct evaluates `n++` in another order).
  - A vector built from floats: `union { float f[4]; vf4 q; } u; ... v = u.q;`
    in the constructor. Build it before reading `getSize()`.
  - Counters added three at a time are fields of the class itself; put them in
    a member struct and each add costs 8 bytes more.
  - Three neighbouring arrays with a pointer kept to the first one belong to
    one member struct.
  - A constructor's transform copy: `operator=` that copies through
    `hkVector4*` pointers, not member by member.
  - `land.py` lifts again when main has moved: 10 minutes instead of 1.
  Open: 00e7281c, 00e729c8 (86%), 00e7348c, 00e73644 (89%): registers in the
  vector append, 200 forms; exact siblings have a call just before it.
  00e71f80 (98%, the last two flag stores swapped). 00f408c4/00f409a0 (55%).
  00dea398/00dea688 (one instruction too many in the property loop; the type
  compare is signed), 00e5f7e8/00e5f918 (45%: the loop counters step too early).
  Same file, not tried: 00e73f0c, 00e741a4, 00e74250.

- **Warden (same-size pairs, 2026-12-23): 11 of 21 tried.** 128 neighbouring
  open functions in Havok's range are copies of each other (C1/C2 or D1/D2 of
  one class, or one template): solve one, map both.
  Exact: 00e01b80, 00e01ef8, 00e02048 (listener calls of hkpPhantom),
  00e4e78c/00e4e848, 00e56548/00e565f4, 00e5ef84/00e5f074, 00fd5914/00fd59ec
  (constructors).
  - Constructors: write the constants as **literals** (`1.0f`), an `extern
    const float` costs a TOC load each. The store order is the statement order.
  - Identity matrix: `col(i)` returning `(&c0)[i]`, not a member array (each
    column's address is then extended by itself, as in the original).
  - Array growth: `if (n < 2 * cap) n = 2 * cap;` on the parameter itself, not
    a `max` into a new variable.
  - A `bl memcpy` of an odd size (117) is a plain assignment of a class with
    tail padding.
  - `getSize()` in the first loop and `n` in the second gave the listeners
    their registers.
  Open: 00df8a40, 00df8c48, 00df8e50, 00df9058 (rigid body setters, 93.8% with
  `-ffunction-sections`: the world and shape loads must go through the
  extended copy of the pointer; 500 forms), 00c9d710, 00c9dd10, 00c9e108,
  00c9e8e0, 00c9ecd8 (number parsers, 1,012 bytes each, 90% of the
  instructions: a `u64` in the digit loop and a `long long` outside it split
  the registers right), 00ca5674/00ca5714 (70%, two registers), 00dfa088
  (34%), 00f6c15c (46%).

- **Warden (Havok from fnv_decomp, seventh batch, 2026-12-23): 12 of 13.**
  Exact: 00ca7100, 00ca72d8 (hkMemoryTrackStreamReader destructors), 00ca8aa8,
  00ca8c48, 00ca8dd8 (hkBufferedStreamWriter destructors), 00f59c88, 00f59df8,
  00f5a008 (hkpVehicleLinearCastWheelCollide destructors), 00dd5140, 00dd5380
  (hkpSimpleMeshShape getFirstKey, getNextKey), 00f7ea10, 00f92e28 (data chunks
  of the delta and wavelet animations).
  - **D1, D2 and D0 of one class are three functions from one source**: check
    the addresses next to an open destructor for its copies first.
  - **A stray `nop` before a loop's end in only one of the copies** means each
    function had a section of its own: add `-ffunction-sections` in flags.txt.
  - A constant read again in every iteration is a plain `extern float`; an
    `extern const float` is moved out of the loop.
  Open: 00dd5264 (hkpSimpleMeshShape::getChildShape, 88.4%: three registers in
  the vertex copies; 270 forms).

- **Warden (Havok from fnv_decomp, sixth batch, 2026-12-23): 3 more, three
  families nearly.** Exact: 00e6b100 (hkpCachingShapePhantom
  setPositionAndLinearCast), 00f59478, 00f5b34c (vehicle wheel output when the
  ray hits nothing).
  - **Struct copies:** GCC copies up to 64 bytes inline and calls memcpy above
    that. A copy made of `ld`/`std` pairs is several 16-byte pieces aligned to 8;
    16-byte aligned pieces are copied with `lvx`. A union member keeps a piece
    whole where a plain struct is split into its fields.
  - **Pooled allocation (fn_00c8e418, 26 unsolved users):** the result lives in
    one variable: `T* r = l.head; if (r) { l.n--; l.head = r->next; } else
    r = (T*)fn_00c8e418(this, row, cl); return r;`. The early-return form
    extends the address again after the join.
  Open: 00e03570 (hkpSimpleShapePhantom, same body as 00e6b100: 98% of the
  instructions; the collidable's address must stay in the loop, 700 forms),
  00df3ff4 (removeEntityListener, 79.5%: the second list's address needs no
  extension and the new pointer is copied once more), 00f2b518, 00f2b768,
  00f2b9e0 (hkpDisableEntityCollisionFilter D1, D2, D0: same inline, waits for
  00df3ff4; our version moves three constants out of the loop).

- **Warden (Havok from fnv_decomp, fifth batch, 2026-12-23): 5 of 8.**
  Exact: 00dab4c8, 00dabff8 (hkpBvTreeAgent static getClosestPoints and
  getPenetrations: `this`-less functions still take an unused first argument;
  begin and end of the hit list are read before getContainer), 00df5628,
  00df5a18, 00df5e08 (hkpEntity D1, D2, D0: one class covers all three; hold
  the limit-impulse util in a local, else GCC reads it again; pooled objects
  go back through fn_00c8e590(memory, row, p, class)).
  Open: 00e6e720, 00e6e998, 00e6ec00 (hkpPhysicsSystem D0, D1, D2, 97.4%: the
  last `n = 0` store must stay before the load of the next array's capacity;
  90 forms of the loop, the clearing and the array destructor all score the
  same; built with exceptions 76.6%).

- **Warden (Havok from fnv_decomp, fourth batch, 2026-12-23): 5 of 9.**
  Exact: 00e027e8, 00e02b98 (hkpPhantom destructor, first draft), 00f2c3d0,
  00f2c76c, 00f2cefc (hkpGroupCollisionFilter::isCollisionEnabled: one inline
  function of two filter infos, `f |= ((a & bit) ? groups[i] : 0);` per bit).
  - **The order of long `or` chains and their registers depends on how many
    declarations come before the function** (GCC numbers them): an exact
    source can score 90%. When only commutative operands and registers differ,
    put `extern int padN;` lines in front and sweep N; 500 compile in 5 s.
  Open: 00f2cb08 (99.2%: two swapped `or` operands; pads 0-560 and 8 type
  combinations tried), 00f2d330 (77.7%, same body, root body found by a loop),
  00e04148 and 00e6bb40 (hkpSimpleShapePhantom and hkpCachingShapePhantom
  ::clone, 57.9%: the listeners are copied by a helper that keeps its own copy
  of the source pointer but not of the new object; 40 forms tried).
- **Warden (Havok from fnv_decomp, third batch, 2026-12-23): 21 of 24.**
  Exact: 00d8c94c, 00de7474, 00d8c6e0, 00de7208, 00d8c584, 00de6e7c
  (hkpConvexTransformShape and hkpTransformShape: castRay,
  castRayWithCollector, getMaximumProjection), 00dd3978, 00dd3ab0
  (hkpCollisionFilterList), 00e6d168, 00e6d290 (hkpPhantomBroadPhaseListener),
  00ef6640 (hkpCharacterProxy), 00e01148, 00e04c00 (phantom ordering, a
  quicksort), 00d7a330, 00d7a140 (hkpCollisionDispatcher destructor),
  00d75860, 00d75b00 (hkMemoryMeshShape destructor), 00e65e08, 00e66064
  (motor clones), 00de5520, 00db4940. Recipes:
  - Take every array by reference first (`hkArray<T>& m = t->m;`), in a
    destructor too (`hkArray<Sub>& s = this->sections`): 52% -> exact twice.
  - hkBool is `struct { char v; operator bool() const { return v != 0; } }`
    with no copy constructor; a comparison object returns it, not bool.
  - A struct with two hkVector4 and four words copies member by member when
    hkVector4 has its own operator= (`v = o.v`); without it lvx/stvx only.
  - Rotating by a transposed matrix: vec_mergeh/mergel of columns 0 and 2,
    then mergeh and two vec_perm with column 1 (build the rows in
    setRotatedInverseDir; code in src/game/hkpTransformShape_castRay.cpp).
  - The quicksort's element is a struct holding the pointer in
    hkpSimpleShapePhantom, a plain pointer in hkpAabbPhantom.
  Open: 00ef67e8 (99.04%, `add r11,r11,r10` against `r11,r10,r11` in the
  second removeAt), 00dd3258 (87.8%, schedule of the sign mask's load) and
  00dd32fc (53%), hkpSymmetricAgentFlip collectors. The recursive sort
  00e00a60 (1,768 bytes) is the same template, inlined deeper than ours (1,552).
- **Warden (Havok agents from fnv_decomp, second batch, 2026-12-23): 9 of 9.**
  00db3740, 00db3920, 00db3de8, 00db42e0, 00db47a8 (hkpShapeCollectionAgent),
  00dc1cf0, 00dc17e0, 00dc2958, 00dc0ee8 (hkpMultiSphereAgent). Recipes:
  - **Copying an hkTransform** (`addi rN,rB,16`+`clrldi`, four lvx, then four
    stvx): `hkVector4* d = &c0; const hkVector4* s = &o.c0; hkVector4 x = s[0],
    y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w;`
    Reads of its columns go through `(&c0)[i]` too. Direct members give 43%.
    Worth trying on the unsolved fn_0018fa30 family.
  - Agent arrays: `hkArray<P>& ar = t->agents; P* e = ar.d; int m = ar.n;`,
    pointer before count, one `i < m` loop; the entry steps at the loop's end.
  - A zero vector as `vxor`: `(vector float){0.0f, 0.0f, 0.0f, 0.0f}`;
    vec_splat_u32(0) gives vspltisw.
  - The register of a destructor's vtable store (r7 against r11) counts the
    empty base classes: hkpSphereShape has five below it (hkBaseObject,
    hkReferencedObject, hkpShape, hkpSphereRepShape, hkpConvexShape).
- **Warden (Havok from a reference, fnv_decomp, 2026-12-23): 10 of 13 exact.**
  Trial: the public Fallout: New Vegas decompilation (CC0, PC, MSVC x86) holds
  Havok 7.1.0; ours is 6.6.0. Pair functions by class (RTTI vtables,
  `tools/classes.py`) and method, read the logic and layout there, write our
  own C++ here (`-O3 -fno-strict-aliasing -fno-exceptions`). In the classes
  both games share, 569 virtual functions (505 KB) were still open.
  Exact: 00ca3ec0, 00ca8654, 00ca88e0 (buffered streams), 00dcd810, 00dce35c
  (hkpBvAgent), 00f28c1c, 00f2694c, 00f261c8 (action clones), 00d133e0,
  00d1354c (resource container). 00ca8654 and 00ca88e0 matched on the first draft.
  (00ca88e0 had just been landed by Fern's lock batch, so nine are new.)
  Pitfall: the first matching line of config/flags.txt wins, and the broad
  `src/*/hkpX_*.cpp` lines lack -fno-exceptions: put a file's own line above them.
  Not matched, one attempt series each: 00dcd51c (hkpBvAgent::linearCast: ours
  keeps the base collector's vtable in one more saved register), 00dcdae4
  (processCollision: same length, 56%, `in` is copied to a second register for
  the agent creation), 00d12e70 (findContainerByName: 6.6's skip loop differs).
  The logic was the same in 6.6 except in 00d12e70. What needed work after that:
  - A result `clrldi r3,r3,63` or `,32` is an unsigned enum (hkResult) or u32,
    not bool (bool gives `extsw`).
  - Creating an agent: `in.dispatcher->make(a, b, in, mgr)` through a second
    inline function (or with `mgr` in a local first) loads mgr before the dispatcher.
  - `extern __thread` for the monitor stream: `lwz`+`add` against the
    original's `addis`+`addi` is linker relaxation, not a difference.
  - clone(): read both entities into locals before `new`; the user data after.
  - Constructors set members in the body, after the arrays' constructors; the
    order of equal stores is read off by trying the few orders. One missing
    inheritance level shows as a swapped vtable register.
- **Fern (middleware at -O3, 2026-12-23).** Branch targets of the middleware
  carry alignment nops that -O2 never emits: 1,299 unmatched functions in
  0xa1ff20-0xa2a31c, 0xae88ac-0xb8b000 and 0xc5f000-0x1016000 have them, and
  every function matched there at -O2 also matches at -O3 (checked in one full
  build). 0x101c000 up (Dinkumware) stays -O2; 00a20170-00a29xxx (xor zeros) is
  assembler. The permuter's forms give nothing on the lifted code of the
  smallest 70 (31,286 variants, 0 matches), because the source has loops
  over array classes; over 400 matched by hand, most at the first or second try.
  (Pilot asked for by the coordinator with another project's Havok decompilation:
  not started, access to that repository was not granted.)

  **O3 recipes:**
  - **Base chain with the string one level lower**: `struct A0 : C { Str b; A0() {}
    virtual ~A0() {} }; struct B0 : A0 {...}; struct Ob : B0 {...}` (00b20814, 48
    to 14). Two array members of *different element types* keep their zero
    stores apart; two equal ones are merged in another order (00b20814).
  - Attribute values go into arrays (`float v[4]`), and the order of the cases
    and of `u16 k, x, b` decides the stack slots (00b15308, 00b18304, 00b5fd84).
  - Two vectors are one `struct Bd { Vec a, b; }` with a member `cp(const Bd&)`
    (00b1e78c, 255 to 46). Pass the address of the wrapped sub-object
    (`&o->a20.a`) when two registers are swapped there (18 to 0).
  - Name an intermediate string before the call that uses it (00b5d300); flip
    the return type of calls whose result is unused (00b5a434, 00b5a74c).
  - Bump allocator: `u32 e = used + n; if (e < cap) { p = base + used; used = e; }`
    (00b5fd84). A union local without initializer gives `li rN,0` at the entry.
  - **Not matched, but worth copying: 00b16bcc (1,760 bytes, curve loader), one
    `add` with swapped operands left.** What moved it: a buffer parameter taken
    as `const void*` and cast inside the inline swapper (194 to 73); the range
    test as a nested `switch (v) { case 3: ... case 6: break; default: return 0; }`
    (73 to 10); equal stores written last index first (10 to 4); `i != c`.
  - **Constructors: zeros placed by a member's reset method.** A member class with
    an empty constructor and `void z() { a = 0; b = 0; }`, called in the body
    (`f10 = 1; a8.z(); f18 = 0; a1c.z();`), gives store orders no initializer
    list gives (00b0c968, 00b6b4b4). The base holding a string may have no
    destructor of its own: `struct Am : C { Str b; Am() {} };` (00b23bcc, 30 to
    2). Equal zeros in the body are written last member first.
  - **Handle lookups** (00b26708, three copies): the parameter is a u32, copied into
    a bit-field struct, `Hn id = *(Hn*)&id0;` (`u32 hi : 16; u32 lo : 16;`),
    then `Rg* g = &r[h]; if (h > 127) g = 0;` and `g->id != (u16)id.lo`; the
    assertion is `__asm__ volatile ("tw 31,1,1")`, since __builtin_trap turns
    into a conditional trap.
  - **Small never-tried -O3 functions are the cheapest matches left below
    Havok.** Writing the 60-250 byte ones by hand from the assembly matched
    more than half within one or two rounds of a few variants each. Forms that
    decided them:
    - an enum map that ends in "no value" returns 1, not 0
      (`switch (x) { case 2: return 2; case 7: return 4; } return 1;`,
      00b48344, 00b4ac74 as an inline helper);
    - a switch whose range test is `cmplwi` takes a `u32` (00b84f38, 00b4848c,
      00b48604);
    - a search returns the index or 0, not a pointer (00b5cbfc, 00b5cc58);
      an inner search is an inline helper `g(t, m, *k++)` (00b5afb8);
    - `u32 i = c; c = i + 1; p[k][i] = ...` instead of `p[k][c++]` (00b29f58);
    - a packet header's third word is a pointer of the type loaded next
      (`O* c`), which keeps the load behind the store (00b02d1c, 00b031c0);
    - a struct aligned to 128 changes the split of large array offsets
      (`t->a[t->n++] = t->s`, 00b457c8, 00b411b0);
    - `if (a) { k = ~63; q = n + 63; } else { k = ~31; q = n + 31; }` for
      `and` with a register mask (00b76e9c);
    - the bump allocator as an inline member with a local for the current
      pointer (00b6bae4, 00b5cd30).
    `add r0,r3,r0` for `this + offset` needs an inline member `char* rel(int o)
    { return (char*)this + o; }` (00b5dcb0).
    Near: 00b63984 7, 00b661f8 2 and 00b42744/00b426f8 (4-vector copy that moves the
    vector at +48 first), 00b63690 4, 00b45b34 6, 00b321c8 8, 00b329e8 8 (two
    zero registers), 00b2a000 17, 00b02c68 26, 00b5b10c/00b5b158/00b5b088/
    00b5b1c0/00b5b244 (`lhzu` copy of 12-byte records) 26-37.
  - **Packet builders (callers of fn_00c62684, 0xb02894-0xb06074).** All write
    `struct Hd { short a, b; union { struct { u32 v; int e, d; } i; struct
    { short c, d; int e, g; } s; } u; }` (id, size, 12-byte union payload) and
    derived data at +16; then `o = h->o; o->b = false; o->cur = o->beg + size`.
    Stores through the union alias everything, so they stay ahead of the load
    of `h->o` while the header stores move past it. A vector argument is a
    union too, copied with `for (i < 4) p->v.u[i] = v->u[i]`. This took six
    functions from 40 off to a match (00b02fd8 00b02c68 00b02ba4 00b02a2c
    00b02b08 00b030b0). Sign of a union elsewhere: a register order that is
    right only with -fno-strict-aliasing, and other parts that are then wrong.
    Left: 00b027c4/00b03420 8 (`stvx` two places early), 00b02894, 00b02e4c,
    00b03334 and 00b034f0 (vmx transpose), 00b03614, 00b03954, 00b01f0c,
    00b0230c, 00b03c10, 00b042d8, 00b044a8, 00b04790, 00b06074.
  - **Command writers (0xb40000-0xb49000).** The buffer is
    `struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b;
    p += 2; } }` (three words: `w3`), one call per register. Cached state is
    `if (t->v.v == k->v) return; t->v.v = k->v;` where both sides are
    `union Hv { int v; u16 s; u8 b[4]; }`: the union keeps the store ahead of
    the load of `c->p` (00b45cb4, 00b45b34). A float colour is also read
    through a union, `(u8)(k->r * 255.0f)`, and the order of the terms of the
    `|` is the order of the loads (00b4171c, 00b56570).
    Address `(t + i * 16) + 336` instead of `t + (i * 16 + 336)`: take
    `S* z = (S*)t + i; z += 21;`.
    Near: 00b45ed8 2 and 00b45e64 14 (a byte shifted as `rlwinm rN,rN,16,8,15`,
    the mask kept), 00b45c4c 12 and 00b45bc8 35 (the same mask), 00b41b9c (one
    branch target), 00b40ca8/00b42020 27, 00b48040 18, 00b02894 7,
    00b01cbc/00b01bf4 8 (r8 for r10), 00b5ce1c/00b5ceb0 4, 00b5d9c0 2,
    00b64a38 8, 00b23834/00b23960 19, 00b2307c 9.
  - Copies of a `{pointer, count}` pair: `const V& s = t->a; V& d = t->c;
    cp(s, d, 64);`, references named first (00b65ed8).
  - **Start address.** `-O3` aligns some labels to 16, and the original's
    functions start only 4-aligned, so the nops depend on where the function
    lies in its file. A diff of nothing but nops and branch targets is a match
    in the wrong place: put `__asm__(".text\n\tnop\n");` with (address mod
    16) / 4 nops at the top of the file, or the functions before it (00b38f14,
    00b4848c, 00b41b9c, 00af79bc, 00b5a87c, 00b3970c, 00b39404).
  - **Sony thread classes (0xb38640-0xb3d800)**, 25 functions from one header:
    `struct Sem { u32 h; bool b; }` (sc 90 create, 91 destroy, 92 wait, 94
    post), `struct Mx { u64 x[3]; bool b; }` (lock 0105af08, unlock 0105af28,
    create 0105afe8, destroy 0105b1c8), `struct Cv { bool b; int c[2]; }`
    (0105b1e8, 0105af48, signal 0105b228, broadcast 0105b268, wait 0105afa8).
    Each method is `if (!b) { TRAP } else call;` for Sem and Mx, and
    `if (!b) { TRAP } call;` for Cv. `struct Sp { u32* p; u32 i, n; Sem s;
    Mx m; }` is a pool on a stack, `struct Lp { u32 v, c; N* hd; Sem s; Mx m; }`
    one on a free list. Examples: 00b38cf4, 00b38e08, 00b3b5b8, 00b3970c,
    00b38a58. A destructor is `if (b) close(); b = false;`, the store outside
    the test, which jump threading then merges (00b38640, 00b38774).
    Near: 00b38944 2 (order of two `mr`), 00b38800 31, 00b3b30c 92,
    00b3bea0 134, 00b3bad4/00b3bbf0 not written.
  - `if (t->n <= i) { TRAP }` in an inline helper with the test's own
    arguments; `u16 m = 1 << i` inside the inner `if` (00b2ae10, 00b2aec8).
    A `bool` store lets later loads move above it, a `u8` store doesn't
    (00b2ad24, 2 left: operands of one `cmpw` swapped).
  - Debug assertion text: chain every `<<` call, then `for (;;) { }`
    (00b76a1c, 4 left). A tail call needs the callee in the same file.
  - Member offsets split at the struct's alignment. `t->a[i]` at offset 140
    gives `idx*4+128; extsw; add; lwz 12(r)`: the part that is a multiple of
    the offset alignment (16 by default) goes into the index, the rest stays
    a displacement. A displacement of 16 or more after `extsw; add` means a
    larger alignment: `struct T { ... } __attribute__((aligned(128)))` or 256.
    `extsw` on the index is an array member, `clrldi` after the `add` is
    pointer arithmetic. It solved the dirty lists: `a[i] = v; u32 o = b[id];
    u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id;` (00b69540, 00b78894).
  - Command buffer, inlined in most writers of 0xb00000-0xb07000:
    `if (!b->fit(n)) grow(); return b->get(n);`, solved in 00c62684. The new
    node must be made with placement new whose operator has no `throw()`.
    Packet writers on it: 00b0516c, 00b069a8, 00b05714, 00b05294, 00b05404,
    00b05dc8, 00b05f0c, 00b06554, 00b06858, 00b04be8. Their packet header
    needs a union (`u32` or two `short`s at +4), and reading `base` and
    `last` into a local before the packet pointer. Not solved: 00b05574 and
    00b066c4 (39/42; 48-byte copy, `grow` moved to the end), 00b04db4 13.
  - libgcm writers: `if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; }
    u32* q = c->c; q[0] = m; q[1] = v; c->c += 2;` with method header
    `(1 << 18) | reg` (00b898f4, 00b796a4, 00b79a40, 00b78a4c, 00b48770).
  - Reference-counted classes store three vtables: `struct Ro : Rb`,
    `Mi : Ro`, `De : Mi`, with inline constructors and Rb's in 00b2dde8.
  - `cmplw` puts the value that was read first on the left, so reading the
    other operand into a local earlier flips it. `if (p == 0) p = x;` on a
    pointer counts as unlikely and moves to the end; on a `u32` it doesn't
    (00b6bc08). `signed char` shifted left gives `rlwinm 4,20,27`, `u8`
    gives `0,27`. A `bl` with no `nop` after it calls the same file.
  - Hill climbing over statement order finds stores the scheduler ties
    (00b649bc): swap or move one statement, keep the best, compile 30 a round.
    Closest left: 00b6a984 2, 00b415c8 2, 00b2ee00 2, 00b63c9c 2, 00b2e4dc 1,
    00b6bb54 4, 00b0d338 and 00b0d7a8 4, 00b20f0c and 00b212f8 3, 00b5b528 8,
    00b26e04 10, 00b332a4 10.
  - Where `if (!fit) grow();` lands depends on what follows. When the code
    after the join runs straight to the return, GCC's "early return" guess
    keeps the block inline; when more blocks follow (even a loop that is
    unrolled later), it moves to the end. So a grow block at the end of
    00b05574 meant that the 48-byte copy is a loop, `for (int i = 0; i < 3;
    i++) *d++ = *s++;`, which also gives its odd addressing (00b05574,
    00b066c4, 00b034f0). `g++ -O3 -fdump-tree-all` shows the guesses in the
    `.profile` file.
  - Two members of one struct never alias, so `d->x = s->x; d->y = s->y;`
    loads everything first; `a[0] = s[0]; a[1] = s[1];` on `u32*` keeps load,
    store, load, store (00b027c4, 00b03420).
  - `(f & 0x20) ? 1 : 2` gives `cntlzw`, `((f & 0x20) == 0) + 1` gives
    `xori`/`subfic` (00affcec's sibling 00affbfc, 10 left).
  - The mx library (0xb76000-0xb8b000) keeps its debug strings, which name the
    helpers: a mutex class whose lock and unlock print through an ostream and
    carry on (00b7f018, 00b7eec4), a counted handle (00b7e554, 00b7e84c,
    00b7e3bc, 00b7e6b4), `do/while` around `mftb` as one asm with its own
    `beq-`, an assertion ending in `while (flag) {}` (00b7c474) or
    `for (;;) {}` (00b7b0e8). A `bl` followed by `ld r2,40(r1)` is an
    import and counts as one with a `nop`.
  - `while (gt(t, fn()))` with an inline `t->w > *p` puts `t->w` on the left
    of the compare; `*fn() < t->w` puts it on the right (00b7a5e4).
    Closest left here: 00b7bf50 16 (two registers swapped), 00b5eb54 and
    00b5ed70 4, 00b5c894 5, 00b0af38 and two copies 8, 00aff8e4 and 00b007cc
    28, 00b04db4 8, 00b82e10 12, 00af37ec 31, 00b5eab8 4.
  - **A `const T&` for the object instead of a pointer changes the order of
    loads and stores.** `const V& w = *v;` and reading the arguments through
    `w` took 00b835f8 from 9 to 0, `f(O& o)` did it for 00b82c60 and an
    inlined `go(O& o)` for 00b83ecc. Worth trying on every old near miss.
  - **SDK command helpers match when written as in the SDK**: `u8` parameters
    in the SDK's argument order (wraps, wrapt, wrapr, unsigned, zfunc,
    gamma), `c->cur += n` after each command (00b826fc). The texture setter
    needs its five words as `const u32` locals after the space check, and the
    format as `u32 lo = t->loc + 1 | 8; (lo | (fmt << 8)) | ((cube << 2) |
    (dim << 4) | (mip << 16))` (00b82aa4). Floats go through a union, one
    `o[4]` and one `s[4]`, written twice (00b83b18, 00b835f8).
  - The type of a stored zero decides the schedule: with `Cx* w140; u32 w148`
    the constructor's stores split into two groups around the reload of the
    pointer; two `u32` interleave (00b84464).
  - A table of function pointers compared with an empty function,
    `if (tb[i] != fn_none) tb[i]();`, unrolls into address compares and
    calls (00b82c60, 00b83ecc).
  - `(k & 1) == 0 ? 1 : 3` gives `neg`, mask, `addi 1`; `(k & 1) ? 3 : 1`
    gives `addi -1`, mask, `addi 3` (00b7d904, 30 left).
  - Read the base before the store: `u32 b = p->first; cur = o + n; if (cur -
    b > p->size)` (00b7e050, 00b7df9c).
  - MD5 update functions: a byte copy with `if (n)` around it as a macro
    (00b8ae2c, 00b8a748). 00b8abe8 is hand-written assembly.
  - Factory `T* t = new T; t->cp(*s); *out = t;` (00b7abd4); an object that
    takes its number under a mutex (00b7ae68); a derived-to-base pointer
    keeps a second copy of a register (00b7e1f8); the vertical blank wait
    (00b7a270); a format test as `switch` returning bool (00b775dc).
    Closest left here: 00b8a930 2 (at -O2), 00b89f90, 00b76a1c 4, 00b84c0c 14, 00b7bf50 16, 00b7a4e0 and 00b89b98 18, 00b8afdc
    25, 00b7d904 30. 00b8313c (surface setter, 1,212 bytes) has the right
    shape; what is missing is a second test of the chosen target.
  - 00b84fa0 (swap 32-byte tile rows): the exit test sits before the pointer
    step, `y += 2; if (y == 16) break; r += 128;` in a `for (;;)`.
  - 00b850ac (untile 64-byte blocks): the source is a `u32` address stepped by
    the inner loop itself, not a base plus 64 per row; the four table entries
    are read into locals first.
  - 00b76498 (lock-free insert): the SDK's `ppu_intrinsics.h` macros give the
    exact `lwarx`/`ldarx` code; two failure returns share one `goto err`.
  - Also 00b76ca0, 00b78fec, 00b79024, 00b78d88, 00b8b2c8 (small helpers).
  - Job queue on SPURS (00b74e40, 00b74fd0, 00b754f8, 00b755b4, 00b75920,
    00b75f94, 00b76130 with 00b76498): one object, `Q` in the hand files.
    * A callee whose `bl` has no `nop` is a static function of the same file;
      one with a `nop` stays `extern`, even when it is a neighbour.
    * A `u16` atomic step is a small inline taking `u16`, called in
      `while (!step(p, e->mask)) ;`: that is where the extra `clrlwi` and the
      reload of the mask come from.
    * A pointer read without `clrldi` is a 64-bit pointer
      (`typedef E* PE __attribute__((mode(DI)))`).
    * 00b7578c is 24 off: two `r10`/`r11` registers and one branch hint.
  - 00b415c8 came from the automatic near-miss mutator.
  - 00b752a0 (queue create): declare the SDK calls with real pointer
    parameters, not `u64`. A pointer argument is then extended where the
    original does it, which fixed five differences at once. `memset` returns
    `void*`, and that moves its argument setup.
  - 00b7a798 (static init and destroy of the mx manager): written as a plain
    `f(int a0, int a1)` with one global struct. The `sc` wrapper takes `u32`
    registers; with `u64` ones the member's base pointer is folded away.
  - 00b76218 (event port create) is 4 off: only `stw r27,92` (the owner)
    comes later than in the original. `volatile` arrays and counters keep the
    index form `stdx`/`sthx` and stop the loops being strength-reduced.
  - Flip and timing code (00b7f868 00b7f518 00b7f15c 00b7db6c):
    - `n ? 2 : 0` compiles to `(n != 0) * 2`. The branchless
      `((n == 0) - 1) & 2` form comes from the reversed test
      `n == 0 ? 0 : 2`, or the other way round; try both.
    - gcm writes through `volatile u32* p = c->cur` keep the separate
      `addi`/`clrldi` per word.
    - A wait loop needs its pointer as a `volatile` local:
      `volatile u32* r = label(i); if (!(c->w > *r)) break;`.
  - 00b89410 (aligned copy): copy the pointers to locals first, and give the
    three copy loops `int` counters.
  - Correction to the SPURS entry above: 00b754f8, 00b75920 and 00b76130 were
    matched before; that landing gained 5.
  - **New unit: Sony's FIOS library, about 00ad0000-00ae8258** (the strings
    say `FIOS:`; also PSARC archives, memory streams, file handles and
    edgezlib's inflate queue). Hardly any of it had been tried by hand. The
    code is plain C++ and most functions match at the first or second try.
    - 00ade780-00adffac, the wrappers of mutex, cond, rwlock and thread, is
      plain `-O2` (tail calls present): `u1_*.cpp`.
      00ae0000-00ae8258 is `-O2 -fno-optimize-sibling-calls`: `u2_*.cpp` in
      config/flags.txt, as 00ae1970 already had.
    - Wrapper shape: `Mt* p = &t->m; if (likely(iv.m.y != p->y)) { int r =
      call(p); if (unlikely(r != 0)) log("...", t->nm, r, strerror(r)); }
      else log("... invalid ...", t->nm);` with `__builtin_expect`. The
      pointer local gives the leading `addi r9,r3,16`, and the operand order
      of the comparison is visible in the code.
    - Callees of the same unit have no `nop` after the `bl` and need a
      `static noinline` stand-in with the right prototype (varargs for the
      log function).
    - A by-value struct parameter of two `u16` (a version) gives the
      `stw r4,168(r1)` of an unused argument.
    - A small struct returned by value: with a copy constructor the hidden
      pointer is kept extended (`clrldi r30,r3,32`).
  - 00b840cc and 00b847c4 (8 texture units): the member's store has to be in
    a base class constructor; as a statement of the constructor it is
    scheduled too early.
  - FIOS, second batch (`u1_*.cpp`, `-O2`):
    - 00ad8554-00ad9f98, 17 trace functions, are one macro:
      `log("%09.4f: ...", now(), "I/O", o ? o->pr : -1, ...)` with
      `now() = (float)((s64)(u64)((double)timebase() / freq) + 999) / 1000 /
      1000000.0f`. The op's name goes through an inline helper that returns
      `void*` (`if (s[0] != 0) return (void*)s; return 0;`); returning
      `const char*` lets GCC turn the test into a mask.
    - A 32-bit table value that is read before a store and passed after it
      keeps its own `clrldi`: `u32 ss = tab[i]; t->id = 0; call(..., ss)`
      (00adf7ac).
    - Struct copies in descending order of loads are a local copy:
      `Cd x = iv.c; t->c = x;` (00adf080, 00adfb74).
    - Atomics: `do { o = *p; __isync(); } while (!cas(p, o, o + 1));` with
      `cas` an inline lwarx/stwcx loop that returns bool (00ad0b20, 00adab14).
    - Operation creators (00ad35b8, 00ad371c, 00ad268c): each test of
      `unlikely(unlikely(p == 0) || unlikely(*p == 0))` has its own hint.
  - FIOS, third batch. **The unit begins at 00ac7650, not 00ad0000**
    (00ac7650-00acffff is plain `-O2` too, `u1_*.cpp`):
    - New tools in `tools/research/fast/` (README there): variants are
      scored 40 times faster in batches, and a function is written as a
      template with alternatives. 25 of the first 34 small functions
      matched in the first or second run.
    - Atomics: `cas` as `u32 r; do { r = __lwarx(p); if (r != o) break; }
      while (!__stwcx(p, n)); return r == o;`, called from `do { o = ld(p); }
      while (unlikely(!cas(p, o, o + d)));`. The hint decides which of r9
      and r11 the address gets (00ad1770, 00ad5848, 00ad536c). In the list
      push 00ad1628 it compares unsigned and returns `int`, which keeps the
      second compare.
    - A `volatile` field read through a member function of a small class
      loads directly from its offset; read through a free function
      `ld(&t->n)` it takes the address first (00acf1d4, 00acf1f8).
    - The operation creators need the original order of field assignments
      (00ad24e8, 00ad2f1c, 00ad3a70). A `char` parameter or member that is
      stored keeps every other store in order (00ad7ef0).
    - A function that calls itself after its epilogue (`b` to its own
      start) is recursion that GCC turns into a loop when it sees it; an
      alias of the function keeps the call: `static void* g(T*)
      __attribute__((alias("_Z1fP1T")));` inside `extern "C"`, named
      `stub_...` (00ac8b04).
    - `o[0] = 0; o[1] = 0;` came out swapped; written the other way round it
      matches (00acefb0).
  - FIOS, fourth batch:
    - Constructors and destructors. The overlay destructor (00acb8b8,
      00acbd88, 00acecb0) and constructor (00acb738) are real classes whose
      members are inlined small-buffer arrays and block lists; the media
      constructor (00ac8128, 00ac8310) and destructor (00ac8edc, 00ac9074,
      00ac91ec) call their members' functions explicitly in the body.
    - A vtable pointer declared `u32 vt` and set with `t->vt = (u32)VT`
      keeps the store first (it may alias the header's `u32` fields);
      `void* volatile vt` keeps it in source order after an `int` store.
    - A buffer address stored in a member and also used as a pointer
      (`addi r24` then `clrldi r27,r24,32`): `u32 m = (u32)&b0;
      hd = (B*)m; ((B*)m)->ini();`.
    - `cmpw a,b` against `cmpw b,a` follows the order in which the two
      variables are declared, not the order in the expression: `E* p;
      E* q = b + j; p = b + i;` (00ace2e8).
    - `double r = tk;` before a loop that converts to ticks gives the
      constants loaded ahead of the loop (00ad6ef4).
    - `S s = {0}` on a struct whose data ends at 86 of 88 bytes gives vector
      stores and a `stw`/`sth` tail; the statement order is found by
      shuffling.
    - `while (*s) { u8 k = *s++; ... }` for a pre-incremented pointer
      (00ae17b0); `__builtin_expect` on each step of an if/else-if chain
      keeps three separate stores (00ae21e4, 00ae2330).
    - Open: a constructor with a landing pad that resets the base vtable
      through r9, not r0 (00ae7210, 00ae730c, 00ae7dd8, 00ae7ed4: 4 off).
  - **FIOS, fifth batch** (00acf26c, 00ade8f8 + 00adea04, 00ad35b8, 00ad6d08, 00ad336c, 00ad8d6c,
    00ad2c94, 00ad4fac): the op creators, the error-name logger, the open call and the op walker.
    - A lock-free take of a list head: load the head as a **pointer** (`Op* o = (Op*)ld(p)`) and
      retry on `!cas(p, (u32)o, 0)` with a `bool` helper. A `u32` head loses the second copy of the
      head (`mr r27,r29`); a pointer compared with the returned value swaps the `cmpw` operands.
      A global head wants its own type (`T* volatile`) (00ad6d08).
    - Bit test with `rldicl` + `cmpdi`: `!(((u64)m & 2) >> 1)`, in 64 bits (00ad2c94).
    - Error-name table: `u32 s = (u32)n->s; if (*(const char*)s == 0) s = (u32)"N/A";` in an
      inline that returns `const char*` gives `clrldi r11,r9; mr r4,r9` (00ad8d6c).
    - A counter kept in its own register: `volatile u32* c = &t->cnt;` (00acf26c).
    - A namespace-scope object with a constructor gives the static initialiser and `_GLOBAL__I_`
      pair (00ade8f8); both need `file:symbol` lines in config/symbols.txt.
    - Store order: search it (shuffle, then move one statement at a time) over all the inline
      bodies at once, not one function at a time (00ad336c, 00ad2c94).
  - **FIOS, sixth batch** (00acaa14, 00aca4e8, 00ac9e08, 00aca0c8, 00ad2178): op state, wait,
    waiter list, the lock-free pair of wait objects and the submit call.
    - A global the file **defines** (`G g;`, not `extern`) keeps its address in one register
      (`mr r10,r28; mr r11,r28` for a compare-and-swap); `extern` reloads the TOC slot. Took
      00aca0c8 from 67 to 10. The batch scorer puts such globals in one shared `.bss`, so
      confirm a near miss with displacement differences alone, one file at a time.
    - `new` over an allocator: `if (q) new (q) T(...); void* n = q; int o = n != 0;` in the same.
    - Lock-free push: `VP* p = &t->hd; x = *p; isync; o->nx = x; while (!cas(p, x, o))` with
      `typedef Op* volatile VP` and a `bool` compare-and-swap helper on pointers (00ad2178).
    - Taking a list: `static inline N* xp(N** p) { N* o = *p; *p = 0; return o; }` gives the
      `lwzu rX,216(r9)` ... `stw r29,0(r9)` pair (00acaa14).
    - A 64-byte event cleared with four `stvx`: `Ev e = {0};` with an aligned(16) struct.
  - **FIOS, seventh batch (4: 00ae2938 00ac999c 00ac85a8 00aca6b4).** What
    paid is **type twins**: a pointer read through two types keeps two
    registers, because GCC 4.1 doesn't propagate a copy across a
    pointer-to-pointer cast that changes the type. `mr r30,r3; mr r31,r3` (or
    an argument register copied and still used) means a base class and its
    derived class, or a `void*`/`u8*` parameter copied to a `char*` local:
    00ac85a8 is `f(const u8* s, void* d)` with `char* p = (char*)d`, compares
    `d == (void*)p` and a `const u8* n = (const u8*)q + 2; … q = (const char*)n`
    (the copy then stays where it is written: 89 → 0). 00aca6b4 (27 → 0) reads
    the state through the base class and the rest through the derived one.
    `tools/research/fast/twin.py` tries such splits on a near miss.
    00ac999c: the lock is an object with a destructor and both arms leave
    through it. 00ae2938: a `switch` on the seek origin with
    `if (unlikely(p < 0) || !unlikely(h->sz >= p))`.
  - **FIOS, eighth batch** (00ad5620 00acc2d0 00ad27d4 00ad824c, and 00b58788
    00b76a1c by `twin.py` alone). The functions that fill in an op read both
    the op and the file handle through two types (`Op_tw`, `Fh_tw`); written
    that way from the start, 00ad27d4 matched at the first run and 00ad824c
    went from 151 to 4. Its last step was a field type: the first word of the
    20-byte "V" block is a pointer, not a `u32`, so its load may pass an int
    store (alias classes order the scheduler). Small list objects (00ad5620):
    `Op* can[1] = {0}` as an array or struct changes where the zeros are
    initialised at the loop exits. `else if (b || (u32)c != 0)` keeps two
    tests where `b || c` on two pointers becomes one `or` (00acc2d0).
    `twin.py` no longer edits string literals.
  - **Lifter pitfall, fixed**: a `#define X(p, t) fn_<address>(...)` line in a
    `src/game` file counted as a definition of that function, so the next full
    rebuild stopped lifting it (12 matches after the `pool_*.cpp` landing).
    `lift.py` now skips preprocessor lines, and 0002b48c, mapped as `K::K(int)`
    without a definition, has one (`fn_0002b48c.cpp`).
  - **FIOS, ninth batch (18)**: drafted as named alternatives and sampled
    together (`rj.go`), one minute per run. What decided them:
    - *Member types are alias classes*: pointer, int and 64-bit members may
      pass each other in the scheduler, equal classes may not. The 20-byte V
      block is `{void* a; void* b; void* c; s64 d; void* e;}` (00ad30cc,
      00ad3c88, 00ad3880). A pointer member tested against 0 is also predicted
      non-null, which moves the early return out of line (00ae4970).
    - `unlikely(unlikely(p == 0) || unlikely(*p == 0))` gives `addic. r9,r0,-1;
      blt-` (00ad3c88); a `strlen` declared pure keeps the length in its
      register across the next call (00ace5c0, 00ae4680).
    - *Separate statics share one TOC base*: `static u8 pool[0x13020]; static
      T* lock;` addresses the lock from the pool's base, with other registers
      than one struct (00adabf8, 00adae74: the ps3media constructor twins).
    - A long log message whose `if` is laid out of line needed `if
      (a != X) {log} else if (b != Y) {log} else {...}`, with both values read
      into locals first (00ac7b74, FIOSInit). A printed condition kept in a
      `bool` and tested twice gives the unfolded `li 1; blt; li 0`
      (00ae2e00, the Edge zlib queue).
    - A call that alone zero-extends its pointer takes it as another type
      (`(const Sx*)this`, 00ae6978: an inlined Dinkumware `assign`). Merged
      zero blocks: `bool v = false; if (..) {if (f()) v = true;} else {..}
      return !v;` (00ae0320, 00ae0590).
    - `R r = {0};` with constructor members clears with `stvx`, then runs the
      member constructors: the sub-operation record of 00ab8688 (8 off),
      00acc974 (10) and 00ad0b98 (loop layout still open).
    - Also matched: 00ad4280, 00ad90a8, 00ae00d0, 00ae251c, 00ae4078.
  - **Havok, first batch (27 December): 190 functions, 277 more by 06:00, 106 more by 08:00, 96 more by 10:00, 111 more by 12:00, 426 more by 14:00, 232 more by 16:00, 86 more by 18:00, 55 more by 20:00, 42 more by 22:00**, `src/game/hk3_*.cpp`,
    `-O3 -fno-strict-aliasing -fno-exceptions`: constructor, "finish" and
    destructor pairs from `copies.py` up to 512 bytes. Method: a shared prelude
    (hkReferencedObject, hkArray, hkBool, thread memory; `hk1.py`), one template
    per function and joint sampling of named forms (`hj.py`), most in one or
    two one-minute runs. `hd.py ADDR` prints a target on one line with vtable,
    string and callee names. All three are in `tools/research/fast/`.
    **fnv_decomp** (https://github.com/momusdigital/fnv_decomp, CC0) was read as
    a reference for statement order and class structure; each file that uses it
    says so. `grep "Class::Class("` under its `src/havok` first: the order of a
    constructor's body there solved prismatic, limited hinge, rigid body info,
    motion, entity, multi-ray and the archive writer at once.
    - The class hierarchy shows in dead stores: a base constructor that sets a
      field the derived one sets again (hkpLimitedForceConstraintMotor), an
      extra base with an empty inline constructor or destructor (hkPs3Socket;
      hkpMaxSizeMotion derives from hkpKeyframedRigidMotion, 00df3498), a base's
      field assigned in the derived body (hkStaticClassNameRegistry).
    - Write the real member constructor `X::X(hkFinishLoadedObjectFlag f)` with
      the flag struct by value, not placement new in a free function. Fields
      reached through a second pointer = a nested struct with its constructor.
    - Two members of one template type with different arguments
      (`SA<int> a; SA<void*> b;`) are scheduled apart from two of the same
      (00df3498). A pointer and a count read straight off `this` are plain
      members, not an hkArray (00dd5a38: that alone took 85 to 14).
    - An enum in a byte: a struct with `operator ET() const` compares signed and
      lays out `if (m == 1) A else B` differently from a plain `u8` (00ddd890,
      00dd5a38, 00dea398).
    - A map constructor takes a struct holding a pointer by value (no
      `clrldi`, 00cf90f8). Vector zero is `const V4 z = {0,0,0,0}` (`vxor`).
      `HK_WARN` = `char buf[512]; hkErrStream os(buf, 512); os << ..; if
      (s_instance->message(3, id, buf, FILE, LINE)) __asm__ volatile("tw
      31,1,1");` (00d3bf0c, 00c89b0c).
    - Archive writers (00ca08f8, five of eight): one inline
      `writeArrayGeneric(p, size, n)` with a `switch (size)` inside the loop;
      writing each size's loop by hand never matched.
    - A constructor pair has the C2 copy first when only a `nop` before a label
      differs: name C2 for the lower address (00ddd890).
    - Close: 00ca0ad0 00ca0d50 00ca1db8 22 (64-bit writers: only k, count and
      buffer swap r22-r24), 00f6c15c 5, 00d173d8 35, 00e7281c 28, 00e7348c 20,
      00f47328 26, 00f9dba0 31, 00e5c8e4 135, 00ca48ec 25, 00cd8284 18,
      00e5f7e8 22, 00df6978 00df6b2c 00df7554 00df762c 15. Not written:
      00cb6650, 00e70b50, 00fd5730, 00fd6de0.
    - **Then the small singles** (list the open functions by size, read 30 at a
      time with `hd.py`, write one table of 40-60 templates, run each for two
      seconds): 65 functions up to 132 bytes in 20 minutes, the best rate of the
      session. What closed the second round: `const int h = m_h;` as a local
      first turns `cmpw i,h; ble` into `cmpw h,i; bge` (tree operands are
      ordered by age, 00cb7ef0); a loop over `getSize()` that does not reload
      it = the count in a local; `(x & ~m)` operand order follows which operand
      is a named local (00d86684); `(float)__fsel(a - b, b, a)` is Havok's
      hkMath::min2 (00e22c80, 00f98380); an enum of two values returns through
      `clrldi 63`, of four through `clrldi 62`; a double dead vtable store
      names every class between, so 00dbce4c has one more base than 00dbe2a8.
      Near: 00c8df28 00c8e20c 8, 00caa71c 10, 00d75c60 8, 00d7ce14 3, 00dfdc04
      7, 00dfd5e4 6, 00e73f0c 00e75368 00e79f70 00e79290 2, 00f5cc38 00f5cc88
      3.
    - **Second round, functions of 130-300 bytes (27 December, 04:00-06:00
      UTC): 277 more.** Same table method, two to three rounds of options each.
      - *Inlining depth decides `mr` or `clrldi`*: a pointer that reaches a
        call through zero or one inline function is passed raw, through two or
        more as `clrldi rN,rM,32`. An extra empty class or inline step fixes it
        (00f237a4, 00df6268, 00dbc134). The other way round, a virtual call
        without `clrldi r3` goes through a base reference (`const Sh& s =
        *this; s.f()`, 00d8a13c, 00de1690, 00d8a020).
      - *Two live copies of one parameter* (`mr r31,r5; mr r30,r5`) where the
        original has one: take the parameter by its base type (`hkJob&`) and
        cast it to the derived one in the body (00e36834, 00fe1e20).
      - *The vtable register of `new X(...)`* drops by one (r11, r10, r8, r7)
        for each class between X and hkReferencedObject (agents: 00db250c
        00db2458 00dba35c 00db9f2c 00db6168 00db5dcc 00da5620 00dafae0).
      - *Agent dispatch*: `m_2464[t].f[k](...)`; read both shape types into
        const locals before choosing the table, with `int t`, not `u8`
        (00dcc3e8 00dcc9d4 00d7cff4). Transform agents: 00dd13cc 00dd1e58.
      - *Timers*: the monitor stream is a second thread variable (offset
        -28092): `if (s->m_48 > s->m_16) { e = (E*)s->m_16; e->n = "Tt..";
        e->t = mftb; s->m_16 = e + 1; }`; "Et" ends one, "Lt"/"St" is 16
        bytes (00e36834 00e519d8 00fe1e20).
      - hkArray: `operator=` keeps the capacity in `const int m = c &
        0x3fffffff` (00e582a0 00e5de10 00f2d920); a push that builds in place
        is `T& r = d[n]; n++; return r;` (00cf23bc, 00f577b8) or `return
        d[n++]` (00cee93c, 00cf219c); index-of and remove is a loop in the
        function with int casts (00dd3808 00f54ba4 00e70550).
      - Maps: insert with the empty test after the compare and an `eq()`
        helper, `*(E*)(i * (int)sizeof(E) + (int)d)` for the operand order
        (00cb91c8 00cb96d8). The same `(Bx*)(a * 16 + (int)o)` idea: `Bx* q =
        a + o; ... q++` (00fd6038).
      - A dot product stored and read back as a float: `union { V4 q; float
        f[4]; }`, not hkV `(0)` (00d73f08). An enum with a larger spare value
        stops `x == 0 || x == 3` from becoming a range test (00e22ce0). A
        float argument takes an integer register slot too (00e57fd4). A float
        zero stored with `li r0,0; stw` is an integer-typed zero (00cc3a74).
      - A destructor chain D1/D2 whose base is external: `virtual ~Bs()
        __asm__("._ZN...D1Ev")` (00e5d9a0 00e5dc30 00edf800).
      - `if (n < 0)` and `if (a >= b) B else A` layouts, the order of `m_a =`
        stores and `if (x) if (y)` against `&&` are worth an option each
        every time; most of the last two-instruction differences were one of
        these.
      - Close (instructions): 00ca38bc 1, 00ede9d8 00f55438 00fe56e8 00decb28
        00e60814 00f48cc4 00f492e8 00cb92e4 00cb97f4 00dd5068 00e02e80
        00f026c8 00e67470 00c87d00 00c87c1c 2, 00cf31c0 00eef7f4 00cc3a74
        00cc5600 4, 00fcb048 00dd0ba0 00dd1c38 00dd1d48 5, 00f59718 00f5bb38
        00edeea8 6, 00fc66b0 00e655ec 12, 00e36e28 14, 00c87920 18.
    - **Third round, functions of 300-500 bytes (27 December, 06:00-08:00 UTC):
      106 more**, 10 of them reflection initialisers (`tools/hkrefl.py` now
      reads the member table through a non-const `extern u32` and allows
      classes with several second bases) and 4 the hand-written initialisers
      `hkt_sing_00c8ab28.cpp` and `hkt_sing_00c916b8.cpp`.
      - *Collector classes must be root classes* (no base): that alone solved
        eight flip-cast wrappers (00daebcc 00db0eec 00db1080 00db2e50 00db3224
        00db35c0 00db7c68 00dbbc74); the derived collector sets `m_4` again
        (00dbedf8 00dbf6ec 00dbf530 00dbff64). *Agent factories* need one
        class between the agent and hkReferencedObject (00dc5a20 00dc58a8
        00da56d8 00dccae8).
      - *Chunk allocator* (00cb8010 00cb9b60 00fce540): one row per size
        class, a pop that returns a reference. With `return *r` the raw and
        the `clrldi` copy both stay live (`new`: 00e52434 00d164bc, close).
      - *A virtual call through a second base* loads the vtable from
        `lwz r10,16(r11)` with `addi r3,r3,16`: write the shape as `struct Ms
        : Base, Container` and call `m_32->cs()` (00ddc510).
      - *Array loops in destructors* read the size through a member function
        (`sz()`), inner `for (j < 3)` loops are unrolled (00e5f2ec 00effe38
        00d7a508 00e897e8 00dd7400); reverse loops are `m[n - 1 - i]`
        (00dd3ea8 00dd3be8 00dd3d48 00dff558).
      - *A second copy of `this` or of an array* (`mr r30,r3` twice) comes
        from a local reference (`Ca& q = m_28;`) placed just before its first
        use, or from a padded aligned pointer member (00f9a300 00e6d4b8).
      - *Statistics functions* share one template: `sa(c, "Name", array)`
        with `if (capacity >= 0)` (00ef60ec 00df2e98 00edeffc).
      - A two-result function that returns an enum or hkBool avoids the
        null-pointer branch guess; `__builtin_expect` only shows which way a
        branch must go, a different return type usually gives it for free
        (00ca6630 00f3c0d8 00e0bed8: `push` that stores before the size).
      - Ray caster family: order of the input struct's assignments (00d7ea70
        00fdcea0 00fdd00c 00fdd164), a local caster with a two-level virtual
        destructor (00e06a60 00e072c4).
      - Index writers 00d76408/00d75fb8: `p[i] = (u16)(b + i)` against
        `*p++` in the second loop; packed values are `(x & 0xc0ffffff) / 16`
        through a union (00ddc510).
      - Close (instructions): 00e644c0 1, 00ef6988 2,
        00d36e70 00d36fe8 3, 00e520d8 00c947a8 00e54268 00fcd760 00f963d8
        00e89660 00fd5730 00fd5ac4 4, 00d164bc 00ced9a8 00cedb60 6, 00f586f8
        7, 00d15508 8, 00d16af8 00e52434 9, 00d78c20 15, 00de4f68 00ca9c70
        17, 00fdeae8 00e71f80 21, 00e07700 25, 00df6570 30, 00e51ef4 31,
        00e29a98 33. Far: 00e716a0 117, 00df1760 113 (a tail call to itself),
        00d77ec8 148.
    - Rate: 190 functions in 1 h 45 min of Havok against 10-12 in 75 minutes at
      the end of FIOS.
    - FIOS stopped at: 00ae1b24 6, 00ab8688 8, 00acc974 10, 00ae37a0 8, 00ad0b98
      52, 00ad45fc 61, 00ae67fc (one pair and an order); not written 00ae8258,
      00ada7a4, 00acbf3c.
    - **Fourth round, a second look at the near misses (27 December,
      08:00-10:00 UTC): 96 more.** 450 kept sources, three cheap passes, all in
      `tools/research/fast/`: `ptype.py` (each pointer or reference parameter
      as `u32` or `u64`), `ptype2.py` (the body moved into an `always_inline`
      helper behind a wrapper with other parameter types) and `auto2.py` (a
      short random climb per function on `bat.py`, 20 rounds of 30 variants).
      Score a thread variable's `lwz; add r,r,r13` and `addis; addi` as
      equal, or the linker's relaxation hides finished functions (00e52434).
      - *Parameter types*: `mr` where ours has `clrldi rN,rM,32` is a `u32`
        parameter cast back in the body (00f58980 00f59f68 00d8d348 00dfd61c
        00e67470 00f008a0 00f53d30), or `u64` (00f5cc38 00f5cc88).
      - *Dispatch table entry*: a struct with named function members, not an
        array of them, keeps `&table[k]` in a register and calls through
        offset 4/8/12 (00dd0ba0 00dd1c38 00dd1d48).
      - *A condition through a method that returns `hkBool`* stops the tree
        optimiser from merging later loads and null checks (00f3aec0).
      - *Operand order of an `add`*: first put the base pointer in a local of
        the element type (`E80* b = (E80*)p; b + k`, 00f55438).
      - *`clrldi r3,r3,63` on a result* is a two-valued enum (hkResult), not
        bool (00c93cb0). A member stored late among zeros is a float
        (00f48cc4 00f492e8).
      - Free-list allocation that uses its result again (00e525f0 00e52838
        00f3ac88 00f3b118): `void* p = q->h; if (p) { q->n--; q->h = ...; }
        else p = slow(k, s); return p;`.
      - Transform copy: class `Tf` with `col(i)` and a `do { } while (--i >=
        0)` loop (00db6ddc 00dd0e58); aabb growth as two helper calls, min
        then max (00d80ef0); ring buffer `setCapacity` (00f3ac88); array
        assignment that compares `n` with `cap & 0x3fffffff` (00f27c58).
      - *One class per vtable store* also holds for shape constructors
        (00ddc874) and agents with all work in the root class (00dd1090).
      - Same-file callee without `nop`: a `static noinline` stub (00d15af8).
      - Order from fnv_decomp: hkpWorldCinfo (00e1f200 00e1f44c).
      - Close: 00df3ff4 35 and 00df3c54 28 (entity listeners: a second load
        of `m_220` that only the RTL passes remove), 00fd1408 69 and 00fd11b8
        89 (swept transform lerp, stack slot order), 00f266fc 84 (dashpot),
        00e1fdfc 00e20258 41 (hkpWorldObject), 00d83b70 28.
      - *Reflection files*: `tools/hkrefl.py` skipped initializers that test
        the priority with `xoris; cmpwi -1` instead of `lis; ori; cmpw`; it
        now reads both (7 more: 00cb768c 00d88a10 00df62f8 00f03bcc 00f45278
        00f46698 00f6bc28). 21 others still fail; `--dry -v` says why.
      - *A function that calls itself* (sine and cosine, 00c8c0e8 00c8c9e0):
        write the recursion for negative arguments; GCC inlines it 8 deep.
    - **Fifth round, functions of 440-700 bytes (27 December, 10:00-12:00
      UTC): 111 more**, about 75 by hand in `src/game/hk3_*.cpp`, 22
      reflection files.
      - **The register of a stored vtable pointer counts the class levels.**
        Every empty constructor or destructor level above the class leaves a
        dead vtable store that takes the next register: one level r0, two r9,
        three r11, then r10, r8, r7. If only that register differs, add empty
        classes: `struct L : Base { virtual ~L() {} };` for destructors, a
        class with forwarding constructors for constructors. `lvl.py` in
        `tools/research/fast/` tries 1-4 levels above every class of a kept
        source; the first 40 candidates gave 14 matches that had resisted for
        two days (00c947a8 00e54268 00d15508 00e5f6a0 00e5f7e8 00e5f918
        00dae888 00dae5a0 00dd0268 00fd35d8; agents 00db0590 00db08d4
        00dbd188). It should hold for the game's own classes too.
      - **Bodies we already had.** `sib.py` compares every function our objects
        emit, mapped or not, with every unmatched one: 17 matched at once, mostly
        second copies of destructors and constructors (000d8d54 00938224 00938444
        0093acd0 0093b4c0 00adf410 00ae9888 00b649bc 00c23394 00c23520 00dd75b8
        00dde680 00ddead0 00f3a7a8 00f3aa18) and two files that shared the symbol
        `S::in` (00612ca4 00678df8). Run it after every few landings.
      - *Reflection reader, round two* (`tools/hkrefl.py`): members whose enum
        or class is a loaded extern pointer, aligned members with an
        out-of-line constructor, attributes with hkBool members and range
        attributes. The attribute definitions come in an order the reader
        can't see: a random search found it (`ORDERS` in the tool). Still
        failing: 00d957cc 93%, 00deaac8 90%, 00dfea98 (one register),
        00c897d8 00cee480 00ca973c, and 00d747c0 00d862f4 (another layout).
      - *Thread memory* (00c8e590 00c8f588 00c8fc00 00c8fe78 00c90108
        00c90408 00c90708): PRE inserts expressions in the order they first
        appear, so the big-block call goes last; `const int t = m_36` read
        once; objects built in place use ONE pointer variable.
      - *Stack arrays* (hkLocalArray, 00f54d0c, 00e423d0): `~La()` gives the
        memory back and then runs `~Ar()`; the array's fields are set
        `d, c, s`. Near: 00e4223c 39, 00f7cc68 31 (`mr` of the thread
        pointer).
      - *A member array read more than once*: take `hkArray<T>& a = m_336;`
        first; the original then addresses it by `addi rN,this,off`
        (00ca7ca8 00e029c0). `m_data[m_size++] = t` is another form.
      - *Agent dispatch*: `const Fe& fe = table->get(a, b); fe.f0(a, b, in,
        0)`, with the collidables as `const Co& a = m_16` (00e6b8a0 00fe1008
        00e03c80).
      - *Queued world operations*: a base class with the type byte and one
        class per operation, built on the stack; one struct for all of them
        moves the stack slots (00df4a30; 00df9d50 is at 35).
      - *Inline system calls* (`sc` with r11): semaphores 102/104/108
        (00fd4258), usleep 141 (00c924ac), event queues and ports 100 101 105
        138 (00fd4078 00fd4360 00cb67b8); `lwarx %0,%y1` with
        `mfocrf %0,0x80` for the atomic loops (00cb67b8 00cb6708).
      - *Interleaved bases*: a first base without a virtual is moved behind
        the polymorphic one; give it a virtual (00e4e9c8).
      - *Statistics* (`calcContentStatistics`): `extern const Kl g_...;` and
        `&g_...` for the class object (00dd4cd4 00ddb990 00e1fc6c); a complete
        8x8 unroll (00d77a80).
      - *fnv_decomp* gave the statement order of hkMapBase::remove (00cb8570
        00cb86e0).
      - *A switch over motion types with placement new* (00df6f54): define
        `min`/`max` operands in the order x, y, z but call `max(y, z)`; one
        `break` per case, `default` last.
      - Closest left: 00dec434 6, 00e2df98 4 (`add` order in a sort with a function
        pointer), 00e0a100 2 (`mr r30,r4` for a pointer parameter), 00f59a08
        8 (f0/f13), 00c86b80 4, 00f6c15c 00f6c228 5, 00d14500 74,
        00cbb118 63, 00e41650 103 (block order), 00caa088 14, 00fdf7b0 42.
    - **Sixth round, the SGX sound and file code by hand (27 December,
      12:00-14:00 UTC): 426 more**, nearly all of 0xa1ff20-0xac0000, plain
      `-O2`, `src/game/sg_*.cpp` (classes with constructors:
      `x2_*.cpp`, `-O2 -fno-exceptions`). What made it fast: a driver that
      compiles 5-40 variants of a body in one file and scores them all.
      - **A call with a nop behind it leaves the source file, one without
        stays in it.** Same-file callees need a `static noinline` stub with an
        asm body, or the registers around the call differ. `fixnop.py` in
        `tools/research/fast/` reads the original's calls and turns the
        declarations into stubs (or back). `ld r2,40(r1)` counts as the nop.
      - **alloca**: `mr r31,r1`, `ld r0,0(r1)`, `stdux rX,r1,rN` =
        `__builtin_alloca(n)`; in an inner block a C99 array `T a[n]` (about
        30 functions).
      - **Intrusive lists**: `clrldi r9,r11; lwz r0,8(r9); cmpwi; blt` = a node
        type that differs from the element type, `struct Nd { Nd *m_0, *m_4;
        int m_8; }` with a negative id at the end, and `template<class T> T*
        nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return
        (T*)n; }`. A loop that may unlink fetches the next node first
        (untyped `nx`). Game functions with the loop: 000837ec 0012b1a0
        002769a4 00440cc4; larger ones here: 00a7de30 00a859ac 00a9baf0
        00aa150c 00b8e298 00cf46c8 00cf5100 00cf7938.
      - **volatile fields**: the same field loaded again without a call in
        between (00a89738 00aaec08).
      - **Clamps**: `int q = -128; if (x > -129) { q = x; if (x > 128) q =
        128; }`; a constant one off the limit marks this form. For floats
        `if (!(v < 1.0f)) ... else if (v < 0.0f)` avoids the `cror`.
      - **s64 returns**: a result moved without `extsw`, or tested with
        `cmpdi`, comes from a function that returns 64 bits; `cmpdi` on a
        pointer parameter is a reference (`if (&p)`).
      - `clrldi rX,rY,61`, or `rlwinm rX,rY,0,30,30`, before a return is a
        u32 result whose constants use only those bits (`return 5`, `return
        2`), not a mask in the source.
      - `switch (k) { case 16: case 17: ... }` puts a call inline that a range
        `if` moves to the end (00aa6520). `__builtin_memset(&t, 0, n)` for
        `vxor; stvx` zeros.
      - **Aligned structs with unions**: `addi rX,rX,656; extsw; add; std
        r0,48(r9)` (one offset in two parts, no `stdx`) = an array of unions
        in a struct with `aligned(16)`/`aligned(128)` (00a90180 00a921c4
        00a9f080).
      - **48-bit register masks** (`lhz; mr r7,rP; lhzu r9,2(r7); mr r8,rP;
        lhzu r0,4(r8)`): three u16 read and written through three pointers or
        references, `static inline s64 g(const u16& a, const u16& b, const
        u16& c) { return (b << 16) | ((s64)c << 32) | a; }` (00aa6dcc
        00aa733c; open: 00aa6e64 00aa7214 00a83318).
      - **A check with a log line that several functions share** is an inline
        `static inline bool ck(int i) { if ((u32)i > 3) { log; return false; }
        return true; }`; written out, the argument set-up moves (00aa1344
        00aa2440 00aa254c 00aa2654 00a9f080).
      - A `pure` strcmp lets loads leave a loop (00a93978). A parameter
        `const void*` that is returned as another type stays in r3
        (00a9360c).
      - *Constant function tables* (`const_globals` in `permute.py`, off by
        default): `extern const` globals, 40 reflection callbacks at
        0xa68978-0xa6b4e8.
      - Closest left: 00a90388 6, 00a8a16c 2 (store order), 00a97090 6,
        00a89420 6, 00aa50d4 6, 00aa747c 5, 00aadeb8 2, 00aabe78 8, 00ab1fd0 2,
        00a419b0 30, 00a41f6c 8, 00a42010 15, 00b2f3c0 14, 00b329e8 8,
        00b332a4 10, 00b45b80 6, 00b6a984 2, 00a5ea68 00a5e978 00a54274
        00a964e4 2, 00a9dde4 4; 00aa4ce4 00aa4d38 00aa509c 00a8833c 00aa4d84
        (a branch that GCC turns into arithmetic for me).
    - **Seventh round, sound and network middleware of 200-440 bytes by hand
      (27 December, 14:00-16:00 UTC): 232 more**, 0xa28000-0xab0000, same
      flags and file names. Forms that opened many functions:
      - **The declared return type of every callee matters**, even when the
        result is unused: `void`, `int` and `void*` give a different argument
        order and register copies, and a pointer result is predicted non-null.
        `rt2.py` in `tools/research/fast/` toggles them all (`rt4.py` also
        parameter types). Try it first on any near miss.
      - **A global defined in the file with a value** (`St g = {0};`, not
        `extern`, not common) is reached from a base register at offset 0
        (00a96658 00a9b854 00a8080c 00a89220 00aac1c4 00aa4ce4 00a8010c
        00aa747c); passing `(void**)&g.m_12` through a cast then keeps the
        `clrldi r3,r3,32` (00a42198 00a43094). Automated in `rt3.py`.
      - **`and r3,r3,r0` with a constant before the epilogue** (the OR of all
        return codes) and `clrldi r4,rN,61` are GCC's masks for bits known to
        be zero: the source is a plain `return r;` (00a45bbc 00a45980
        00a41ac4 00a4944c 00a496e8 00a49848).
      - **Separate variables for the early return and the result**:
        `u32 e = lock(); if (e) return e; u32 r = 2; ...` gives
        `cmpdi r3,0; mr r0,r3` (00a4a61c 00a3c3fc 00a40a50 00a46514).
      - **Iterators of 0xa56000-0xa5e000** (tables g_01354784_ g_013547b8_
        g_0135441c_): `struct { union { struct { int a, b; }; u64 v; }; }`,
        returned through an explicit out-pointer, passed by value, copied by
        fields (00a5c8a8 00a58548).
      - **A 64-bit id passed by value** (struct of two ints) kept in its home
        slot (`std` on entry, `ld` at a later call, no register copy): the two
        reads go through different alias forms, `*(const u64*)&p` in one
        inline and the same with a `may_alias` u64 in the other
        (00a3da6c 00a3d7b4 00a3d614). Not solved: 00a3e0ac 00a332d8.
      - **Error blocks laid out in another order** (serialisers
        0xa410f8-0xa4189c): the cursor member is a **pointer** compared with
        a `u32` limit (`s->end <= (u32)s->cur`), which sets the prediction of
        `if (!s->cur)`. A pointer-typed member or argument also explains
        `bne+` and a then-branch placed out of line (00a57f30 00a2fed8).
      - **The same `return K` both inline and shared**: `goto bad;` with
        `bad: return K;` at the end (00a58134 00a582d4 00a57f30).
        `mt.py` tries member types, shared returns and swapped comparisons.
      - The order of stack declarations gives the slots (later = lower);
        `*(int may_alias*)o = 0` for the first `*out = 0`; `m.tot = l; m.tot
        += n;` for the operand order of `add` (00a4b1fc 00a4b480 00a4a7c4);
        small `__builtin_memset` for `std/std/stw` of zero; an `int` instead
        of `s8` local for the operand order (00a83d88); `goto` to the last of
        two equal `return` blocks (00a619ec).
      - `ss.py` (new) climbs over statement moves inside straight runs; it
        solved 3 of 100 near misses, so statement order is mostly right.
      - **SGX flag words of 48 bits** (three `u16` of the voice registers read
        through a `u16*` cast): `z = (((p[1] << 16) | ((u64)p[2] << 32)) |
        p[0]) | m`, then three stores of `z`, `z >> 16`, `z >> 32`
        (00aa6dcc 00aa6e64 00aa7214 00a9db64).
      - **`volatile` members changed by another thread** keep the store order
        and put a load after the store before it: ring counters of the SGS
        file slots (00ab3764), list links of the SGX threads (00a7a020 open).
      - **A tail call or `bl` + `nop`** before the epilogue tells whether the
        callee is local: `extern "C" fn_` for `bl`/`nop`, a static `stub_`
        for `b` (00aa6dcc 00aa6e64 00aa65d0).
      - **`s64` for a result only passed on** (no `extsw` between the call and
        the use): callee, variable and callback parameter all `s64`
        (00ab0d38 00ab4bac 00a4db34; `s64` function for 00aae458 00aaf37c).
      - `u32 m = 1 << b; if (p[i] & m)` keeps `slw`/`and` (00a457f0);
        `if (!cond) { log; return 0; } return x;` with the error branch first
        (00aa97c4); a handle check written out in the function with an
        assignment inside the condition (00ab2c48 00ab3f0c).
      - 0xaa0000-0xab8000, near: 00aa81d8 58, 00aa9c3c 41, 00aa85ec 17,
        00aabe78 8, 00aae648 4, 00aaecdc 24, 00ab1400 61, 00ab1768 4,
        00ab1e44 54, 00ab2160 8, 00ab2c48 2, 00ab5204 10.
      - Near (words that differ), 0xa28000-0xa60000: 00a5e114 1,
        00a2ffc4 00a3103c 00a385dc 00a3ddc8 00a3dfa0 00a43938 00a58744
        00a5dabc 2, 00a33aa8 00a3e0ac 00a40e04 00a41c68 00a41d8c 00a463cc
        00a53d40 00a540fc 00a586d4 00a5bacc 4, 00a3232c 6, 00a57f30-style
        candidates: 00a3d21c 12.
    - **Eighth round, FIOS, resource classes and render code by hand
      (27 December, 16:00-18:00 UTC): 86 more**, 0xab0000-0xb8b000, -O2.
      - **Types and statement order have to be searched together**: `mix.py`
        (new, `tools/research/fast/`) climbs over both, plus operand order
        and field types. 312 near misses at 60 s each gave about 5%
        (00b6bb54 00b33998 00b321c8 00a43938 00ab1fd0 00a332d8 00a3fa6c
        00a41d8c 00a4d6a4 00e427ac 00f963d8 00b47e14). `al.py`, `tym.py` and
        `clm.py` do the parts; `retag.py` repairs the `// as` tags and
        `fixcast.py` turns a result that needs `-fpermissive` into valid C++.
      - **A union member access has alias set 0** in GCC 4.1: the render-state
        cache writes through `d->m_52.v = s->v` (a union), and the command
        cursor load then has to stay after the store (00b45b80 00b45f44; near
        00b45c4c 12, 00b45d0c 6, 00b45e64 10).
      - **`volatile` state words** switched on after they are stored: `s->m_16
        = a; switch (s->m_16)`, mapped by an inline function (00b47e14; near
        00b48040 2).
      - **`u32 n = h->count; while (n--)`** gives `clrldi rN,rN,32` before
        `mtctr`; every `for` form gives `,48` for a `u16` count (00b5dd18
        00b5c5f8). **An inline function that takes the fields by value**
        (`at(t, t->m_8, t->m_16)`) fixes the operand order of the address sum
        (00b5de60 00b5dc0c 00b63984 00b41084).
      - **A search helper with a `u16` count, called with an `int` copy of the
        count** (`int n = t->m_50; return find(p, n, id);`) gives the extra
        `mr` of the count (00b60a50 00b60d44 00b63c9c).
      - **A pointer kept in a `u32` or `int` member and cast** loses GCC's
        guess that pointers are not null: `if (!h->p) return 0;` then stays
        in line and the main path moves behind it (00b63f0c 00b63fa8).
      - A search over children starts from its own result: `Nn* r = eq(name) ?
        t : 0; if (!r) loop` (00b69814).
      - A member container used through a reference with inline `begin()` and
        `end()` gives `addi rX,this,off` and loads from it (00b661f8
        00b69ab8).
      - Destructor and constructor families match as real C++ classes with
        inline base classes (00ac15ec 00ac1718 00ac185c, 00abf810-00abfff4,
        0xb0c440-0xb0d7a8: two vtable stores are two inline derived classes).
      - A **second copy of a parameter** (`T* q = p;`) used in half of the
        function explains an extra `mr` (00a79f8c 00aac5b8).
      - `n * 12` written `(n << 4) - (n << 2)` for the operand order
        (00b3270c 00b33998); byte fields packed with masked shifts,
        `((k->b[2] << 16) & 0xff0000)` (00b45ed8); a cursor allocator needs a
        `char*` cursor with `u32` limits (00b6ba78 00b6b9e4).
      - `bat.py` does not see `nop`s or the operand order of some `add`s: a
        zero there still needs `check.py` (00ac076c is a false zero).
      - Near: 00b49c4c 6, 00b60c30 27, 00b59ccc 17, 00b58fe0 26,
        00b4aecc and 00b4b034 10, 00b426f8 24, 00b5b7a0 14,
        00b41b28 4, 00b24f4c and 00b25138 2.
    - **Ninth round, register copies and qualifiers (27 December,
      18:00-20:00 UTC): 55 more**, 0xa20000-0xb8b000 and some Havok.
      - **Two registers for one pointer come from a pointer type that changes
        its qualifiers.** GCC 4.1 does not propagate a copy across a
        conversion from `volatile T*`, `const T*`, `void*` or `u32` to `T*`,
        so the original's extra `mr` or `clrldi` is an inline function (or a
        parameter) with another pointer type. `conv.py` (new,
        `tools/research/fast/`) tries it on every near miss: 00a38cd0
        00a3ddc8 00b58fe0 00b5b7a0 00c9b110 00d36e70 00d36fe8 00b25fc0.
        A constructor that clears its members in an inline `volatile` method
        has fewer uses of `this`, which swaps the saved registers (00b23a90
        00b23cfc; near 00b23d9c 00b23e40 2, the last store moves up).
      - **A member loaded twice in a row is `volatile`** (00b2f3c0 00b2f4a0
        00b2fad0).
      - **Two `lwz` joined by `rldicr rX,rX,32,31; or`** are one read of a
        `u64` with 4-byte alignment (`typedef u64
        __attribute__((aligned(4))) ua;`), also as an array member: the index
        is then `extsw; add` (near 00a3224c 16, 00a5c9c4 6).
      - **`throw()` on the last callee** lets GCC move instructions before
        the call (`thr.py`); `-fno-strict-aliasing` and `-O3` units inside
        -O2 code were found by scoring with other flags (`fl3.py`: 00a462b4
        00a5d7f8 00a8a16c, 0xb2e000-0xb42000).
      - **Look for a matched function inlined into an unmatched one**:
        00b23834 00b238c8 00b23960 00b239f8 are `fn_00b23260` with constants
        and 00b2f1e4 is `fn_00b2f264` with 16.
      - `goto` gives other branch hints (`bne-`, `beq+`) than an early
        `return` (near 00a5dabc 2).
      - The ring allocator (00b3f180 00b3f6dc 00b3fa38): structs copied to
        locals and a two-pass retry loop. Its static initialiser (00b2efd8)
        needs a plain global array beside separate globals, not one struct,
        and template static members.
      - `int` loop counter with an `int` limit: GCC then keeps the counter
        instead of the limit after the loop.
      - `tryd.py` scores through `tools/try.py -d`: slower than `bat.py`, but
        right for static initialisers and several globals.
    - **Tenth round, the allocator (27 December, 20:00-22:00 UTC): 42
      more**, most of 0xb9c4f0-0xba1074 and the sound and socket code.
      - **`dlmalloc` 2.8.3** (public domain, from the copy in the
        `libffi-sys` crate): `src/game/dlmalloc.c` with
        `include/wkc2_dlmalloc.h` and `wkc2_dlmalloc_body.h` holds the whole
        allocator, compiled as **C** at -O2: 21 functions, `free` (3,588
        bytes, 00b9dac4) among them. Sony's check functions return 1 instead
        of stopping, every call ends in a trace record (00b9d070) and memory
        comes from system calls. `mparams` is **static**: an extern one
        reloads its members in the trace loop.
      - **GCC 4.1 visits variables in the order of their declaration
        numbers** (a hash of `DECL_UID`, so mostly modulo a prime such as
        251). In big functions the *number of declarations in the file*
        therefore decides register names, operand order of `add`/`or`, loop
        rotation and block order. `free` went from 95 differing lines to 0 by
        that number alone; where the declarations stand hardly matters.
        `decls.py` (new, `tools/research/fast/`) sweeps it. Small functions
        do not move. Before giving up on a big function whose only
        differences are registers and operand order, sweep.
      - **MALLOC**: 00b9e8e8 (6,896 bytes) is at 45 of 1,724; every line but four is right for some number. Those
        four: `cmpw r26,r0` of `m == mparams.gm` (twice; a `volatile` read
        fixes it) and `lwz` before `add` in the loop over segments. Also near:
        00ba0988 (one `clrldi` two places early).
      - **A cast on a call's result keeps an extra register copy**: declare
        the callee with the right return type (`ret.py`: 00a4ac80 00a4b704
        00a4ba44 00a61604).
      - **Mixed `int` and `u32` operands stop GCC from regrouping** `a | b |
        c`: 00a2de14 needs `(u32)(b << s) | a` (near 00a2dff4 4).
      - `(u8)(1 << j) & m[i]` keeps the shift, `1 << j` becomes `m >> j & 1`;
        a class whose constructor clears it with `memset(this, 0, n)` gives
        the `stvx` run (near 00a4c2dc 22).
      - **About 24 open functions of 1.5-2.4 KB in 0xcc1b40-0xfc4598 are one
        template**: Havok's recursive quicksort inlined into itself (they
        call themselves once). The template must be `inline` when the
        comparison is a function pointer, the middle element is a variable
        declared `aligned(16)` outside the loop, and the number of
        declarations before it (0-1,020) decides the register order. Exact:
        00e8c270 00e8a9f0 00e85e98; ten more are within 20 lines.
      - A parameter that is copied and passed on with plain `mr` (never
        `clrldi`) is 64 bits wide or a **one-word struct passed by value**
        (00fd4644).
      - `memcpy(p, array, 35)` from an `extern const char a[35]` is a byte
        copy (00a2d238).
      - `n = x = 0` in one statement shares one zero register; `u32 h =
        o->m_0` read before an indirect call keeps the original's load order
        (00a49ecc). Its bigger sibling 00a499a8 (1,316 bytes) is at 170: the
        pointer parameter and its per-part copies swap r28 and r31.
  - **Search named alternatives together** (`alt.py` in
    `docs/research/fern_wip/` on branch `claude/gallant-ramanujan-mn3yum`):
    a source template with a list of choices per place, single changes plus
    random pairs. It took 00b89d40 to 0 in one run: `w48`, only ever set to
    zero, had to be a pointer. Give field types as choices, not only orders.
  - A loop the compiler unswitches shows its source in the order of the
    tests: 00b76f0c (mip chain size, 1,408 bytes) computes the block size
    with nested `?:` in an inline and tests "compressed" outside it;
    `if (n > 1)` around the loop fixes the last 4. 00b777dc (pitch) is a
    `switch` with doubled, quadrupled, 8 and 16 byte cases.
    00b89f90 is still 4 off (retry with the pointer `w48`); 00b89b98 and
    00b8a050 use the same block type. 00b77a8c (3,048 bytes) not tried.
  - Swapping adjacent statements automatically still pays on old near misses
    (00aee4d8, 00aee590).
  - **Declare the C library calls (strlen 00bc8710, strcpy 00bc87a0, memcpy
    00bc8580, strcmp 00bc97a0) `throw()`** in code built with exceptions:
    otherwise the call ends a basic block and scheduling differs (00b24904,
    00c6ffa0). The same goes for the placement `operator new`, which then keeps
    its null checks; add the matching `operator delete` when the cleanup calls
    00bcc290 (00c60648).
  - Inline helpers recovered: `push(x)` = `if (at(x)) return true; rsv(n + 4);
    return at(x);` with `at` = `if (n >= cap) return false; new (&d[n]) T(x);
    n++; return true;` (00b147d4); array `operator=` that allocates, copies,
    clears, then takes the new block (00c60648); string member filled by a
    static `dup(s)` (00b15768); lazy getter returning a handle by value
    (00aed0c8, 00aece1c); setter through a temporary handle (00af8578).
  - `n` reloaded after the element is stored: the element's copy constructor
    writes through `int* p = (int*)this;` (00b20fdc, last word first).
  - A `bl` without a nop is a call inside the file: define the callee as a
    `static __attribute__((noinline))` function with C linkage. It also changes
    the scheduling after the call. Give it a call that may throw, or the
    caller loses its cleanup (00aee430, 00aefa9c).
  - A string member assigned from `const char*` (00b25550, 00b24724, 00af7260):
    `if (s) as2(s, strlen(s) + 1)`, where `as2` allocates, copies and calls
    `set(q, m)`; there free the old block, then store pointer before length.
    Where the original computes the member's address before the allocation,
    `Bf* w = (Bf*)((u32)e + 52);` gives it.
  - A local callee that returns a class by value takes the result's address in
    r3 with a `clrldi` (00b25918): define `static S fn(void*)`, not a
    constructor.
  - Tests read before the call in a destructor: copy first, `void* q = p; u32
    m = n; if (q) {...}` (00b2811c). Loops that end on an iterator pair keep
    the pointer compare only when the iterator is a small class (00aec1b4).
  - Four zero stores in an odd order: assign them in the constructor's body and
    try the 24 orders (00b6c434).
  - **An unused result still counts.** A call whose value is ignored must be
    declared with its real return type: declared `void`, its argument moves are
    scheduled in another order (`mr r3` before instead of after `li r5`).
    00b149d8 went from 6 to 0 by `int read(void*, int)`.
  - **Loops over a reader object** (00b17b78, 00b1a2b0, 00b1c454, 00b19ab0):
    `r->en(); while (r->nx(0)) { switch (r->kd()) { case N: ... } } r->lv();`.
    The `switch` matters (an `if` gives 40 differences); an unsigned kind gives
    `cmpwi/beq/cmplwi/bgt`. The attribute loop inside is written
    `for (bool m = next(r, &k, &x, &b); m; m = next(r, &k, &x, &b))`: only that
    form hoists all the locals' addresses out of the loop (00b1d394: 40 to 0,
    then its three twins).
  - The string setter that gets the registers right: `asg(s) { u32 m; char* q =
    dup(s, m); if (q) set(q, m); }`, `set(q, m) { clr(); p = q; n = m; }`
    (00b1a2b0, 00b1c454). The member through `(Bf*)((u32)o + 8)` where the
    original has `addi` plus `clrldi`.
  - The zero stores of a constructor with several arrays come in an order that
    depends on the **element types** of the arrays: give each its own (00b19ab0).
  - strcmp and strlen may also need `__attribute__((pure))`. A container
    instantiated from a template late in the file, instead of a plain class,
    fixed the key loop of the map searches (00b0ca50 family, 47 to 33).
  - Entry loads that come after all the prologue's saves: the object is a
    **union** (alias set 0), found by compiling with -fno-strict-aliasing
    (00b27f08). On game code it changes 8 of 2,997 entry blocks: no form.
  - An accessor that traps on a bad index, called twice (00b2ac1c); early
    `return`s instead of a nested `if` change the order of the cleanup code
    (00b15a14, 6 left).
  - Pitfall: a static stand-in named `fn_<address>` was compared as that
    function, and check.py kept the last result: 5 matches were hidden, 4 of
    them Squirrel's. check.py now keeps the best copy; name stand-ins `stub_`.
  - **Destructor chains of the 00b2e0b0 class family** (about 110 functions in
    one afternoon, 00ae-00b7 and 00c5-00c8, all with exceptions on). Describe a
    class as levels from the base up, each a list of members, and try 0 to 3
    extra empty levels (each adds one vtable store). Helpers, each a small
    struct whose destructor is inlined: owned pointer `if (p) { fn_00b2decc(p);
    p = 0; }` (00b5175c), released handle fn_00b2f4a0 (00c80620), sized buffer
    `{n, p}`: `char* q = p; u32 m = n; if (q && m) free(q, m); p = 0; n = 0;`
    (00c64820), sized array `{T* p; n}`: `if (p) free(p, n * sizeof(T)); p = 0;
    n = 0;` with the clears outside the `if` and a **typed** pointer (void*
    changes the scheduling: 00c80b40), growable array `{cap, n, d}` with the
    clears inside the `if` (00c655c0), the same with `d[i].~E()` per element
    (00c79110, 00c78c80, 00c7c308).
  - Constructors of the same family: member `Op(T* q) : p(q) { if (p)
    addRef(p); }` in a middle class, the last class only adds its vtable
    (00b51b40, 00b51800 by value, 00b51980 `new`). A null test on an argument
    already read survives when it is passed as `T* const&` (00b658a4, near).
  - Resize that keeps the allocation in line: `if (m == n) return; if (p)
    free(p); p = 0; if (m) p = alloc(m); n = m;` (00b6eca4 x6, 00b55028).
  - Assert `if (x) call(g, x)` stays in line only when x is a pointer
    (00c7d094).
  - hkArray operator= inside a constructor wants `if (o.n > (cap & mask))` and
    a `static` copy helper; loops over a member through a reference argument
    (00fc8ce0, 00fc9030).
  - `getCapacity()` read before and after `reserve` (00d95c70), endian swap by
    size (00c9bab0, 00ca0220), stream print with indentation (00b0f168).
  - Destructor storing two vtables at the end: a chain `B0 { virtual ~B0() {} }`
    / `RO : B0` (size, refs) / `X : RO { virtual ~X() {} }` / `T` (00d140f0,
    00d14340, 00d15348); three bases stored last-first (00ef7218, 00ef7810).
  - Pointer arrays with an owned element: `T*& e = d[i]; if (e) { free(e);
    e = 0; }`, then `d = 0; cap = 0; n = 0;` (00c5fbc8, 00c7ae30, 00c81a78:
    this range has exceptions on, so it is an `o3_` file, not `hklock_`).
  - Pooled object: `operator delete` puts it on the thread free list or calls
    fn_00c8e590 (00ca7ad0, 00ca7ea8, arrays of them 00caa438).
  - Byte swap by 4 or 2 through four `char*` (00ca04a0, 00ca1428, 00ca17d8).
  - Ring queue pop under a lock (00b34268, 00b340c4); print indentation inline
    (00b1154c); hkArray operator= (00d117d0); setSize with its own growth rule
    (00f48ea8); quicksort (00e6c538); union-find (00fcd290).
  - Release, store, addRef over an array unswitches on the new value (00f29c78).
  - A flag declared `bool` keeps its load across `u32` stores.
  - Array loops: take the array by reference first (`Ar<E>& a = t->a; int n =
    a.n; for (int i = 0; i < n; i++)` gives bdnz; `i < a.n` reloads the count).
    Destructor loops over `Hk<T>& b = a` too (00ca6ec0, 00e03b48).
  - Pointer arrays with a begin and end: `for (O** p = l->b(); e != p; p++)`
    (operand order matters; 00ae9cec, 00b69cd0).
  - Inlined Havok helpers, one example each: push (00e03978: `int k = n; n = k
    + 1; d[k] = x`), setSize with a fill value (00dc4fe8), assignment
    (00de2530), remove by index (00f9daa8), clear and free (00ca68b0),
    quickSortRecursive with its tail call as a loop (00e6c538), the free
    list's get in chunks of four (00c8e768, all 17 lists 00c8e9f8), hash map
    resize (00fcdf68), getNumItems over parent chains (00c93628).
  - Collidables: `(char*)this + off` with an s8 offset, type 3 pairs
    (00e2b228 and three more), dispatch over a type table (00fdc6d8).
  - Serialized arrays: 00de53d8, 00d86868, 00e6b4d0.
  - A flag test in a `bool is() const` member changes the block frequencies,
    and with them which label is aligned (00f40210): try it when only a nop
    differs.
  - A constructor with an extra register copy of a reference argument took a
    derived class and used the base (00de2530, 00de02b8).
  - Vector from three floats and an int zero: read the floats into locals
    first, then fill a union (00d8dc10).
  - A stream's skip loop over tagged fields: 00b5d1ec, 00b13998, 00b14688.
  - A call without a nop needs a `static noinline` body with an empty asm, not
    an `extern` declaration (00af4560).
  Near (score = differing instructions): 00d36d30 1, 00ca6ac0 and 00ca69a0
  (order of the size load), 00b89410 5, 00f9de28 11, 00cb9530 14, 00b2aa10 14,
  00e6cef0 and 00e6d028 14, 00fc67c0 20, 00e04c00 29, 00b5dd18 32, 00dde958
  32, 00b5de60 40, 00df3980 42, 00cf40f0 and 00cf4258 46.
- **Fern (Havok and the allocator, 2026-12-23): locks.** 29 functions call
  0105af08 and 01057a88 inline: a recursive lock (`include/wkc2_lock.h`:
  `Lock` with the thread id of fn_00bc3af0, Havok's `HkLock` with
  fn_00cb70b0, `Guard<T>`, `Section<L, &list>` with constructor and
  destructor). What decided them:
  - **Havok needs `-O3 -fno-strict-aliasing -fno-exceptions`**: 00cba1e8 and
    00cba620 only differed by a nop at a branch target; the other 25 match at
    -O2 and -O3 alike, so older -O2 flags for Havok files are not evidence.
  - `enter` is `if (owner != id) {...} else depth++;` (the other two orders
    fail in 00cb9e28 and 00e87ed8).
  - Thread memory: `extern __thread` (initial-exec) keeps `addis rX,r13` in a
    saved register across a loop (00cac4c0) or picks r0 over r11 (00c9194c);
    a variable of the same file is `tls_model("local-exec")` (00c91ca4).
  - hkReferencedObject: addReference 00c91ca4, removeReference 00c922e8 (tests
    `refs == 1` first), arrays 00c920b8 / 00c91e38; `operator new` sets the
    size, the constructor `refs(1)` (00c91aa8, 00c925c4).
  - The fixed-size free list: put `if (n < lim) push else fn_00c8e590` and get
    as methods of the thread memory, chunk index 4 (00cba350, 00cba020).
  - Allocator with a system switch at +2588: an **enum**, not an int, so its
    load may pass the depth store (00bdb840). Left: 00bdbf5c, 00bdb614,
    00bdbd38 (register order), 00bdc110/00bdc34c (one `addi` base), 00c924ac.
  - From the destructors: `delete` with a size is fn_010566a4(p, n); loading
    the address of a global first (`T* z = G;`) changes the TOC order
    (003779e8); an `s64` loop counter with `u32 h = i` (0056b710).
- **Fern (game code, 2026-12-23): the inlined vector maths libraries.**
  1,414 unmatched functions up to 2,500 bytes do vector arithmetic. Nearly all
  of it is a few library functions, inlined: written out operation by
  operation the source never matches, called as the library's inline functions
  it often does. `include/wkc2_vmath.h` has them, `tools/vmath.py` recognises
  them in the lifter's data flow (`PATTERNS`), `forms.relifts` offers the
  function again with them (`vec1_*`, `vec2_*`; `vec0_*` when vectors are only
  copied).
  - **Sony simdmath and vectormath:** `dot3` (0018e2fc), `cross3` and
    `rsqrtf4` (0053cb00), `sqrtf4` (00551738), `divf4` (0006e488), `dot4`,
    `sincosf4` (Cephes, with its three part constants), rotation matrices and
    quaternions from it (`mat3_rot_y` 00558ee8, `quat_rot_y` 0099b50c, not
    matched yet), `mat4_vec` and the class `vm_mat4`: product (00be97a0,
    005366c4, 00b7a988), copy (00b69728), `vm_copy` for a getter that returns
    a local copy (0009c870, 005367b4: another order of the loads),
    `vm_identity` (00178a6c, 001a355c).
  - **Havok:** `hk_dot3`, `hk_rsqrt` (00f4958c), `hk_rot`, `hk_transform`,
    `hk_rot_inv` (00c8e19c), `hk_quat_rot` (00c8e110), `hk_float` and `hk_set4`
    (floats stored in the red zone and read as a vector, 00d31904). Matrix
    products copy the left side to a local, then set the columns in place, last
    one first, each reached as `(&o->c0)[i]`: `hk_mat_mul` (00cc0594, 00cc0ab4),
    `hk_mat_inv_mul` (00cc0464), `hk_xform_mul` (00c89860, in place 00c8a0e8),
    `hk_xform_inv_mul` (00c89c3c), `hk_mat_set` (00cc0b8c).
    `vmath.rotation_products` finds them.
  - **How the source is written matters:** a member that has the matrix type is
    not the same as `*(hk_col*)&a1->f_10`: GCC gives the cast address its own
    register (00c8e110; `vector_members`, `typed_members`). A vector changed in
    place through a pointer after its operand (`vadd_to`); a parameter changed
    on one path instead of a new variable (00512e68 and 3 copies); a matrix
    returned by value (`typed`, 001a355c); an element read or written through
    memory (`vec_extract`, `vec_insert`).
  - **Lifter fixes:** `vsldoi vD,vA,vA,0` is a register copy; a vector argument
    takes two of the integer argument slots, so the next integer is in r7
    (0031780c and 2 copies); vector variables of loops (lifted wrongly
    before); virtual calls that return a struct through memory; constants
    behind the TOC as literals.
  - A 0/1 result: `if (c) return 1; return 0;` in a bool function, or in an
    inline one whose result is changed after (0018e2fc, 009968e0).
  - `tools/try.py` compiled Havok units without their flags, so its diffs showed
    differences that were not there; it now takes them from config/flags.txt.
  - **Later the same day, by hand:** Havok's quaternion to matrix (`hk_quat_mat`,
    00c8945c, 00c8963c, 00c89710; masks 2 and 8 passed as vectors, results
    stored through reference setters); vectors of the frame record as locals
    of their own instead of members of one struct (`vmath.frame_vectors`,
    00c8963c); a node's matrix from its rotation, position and scale
    (`vm_scaled(vm_xform(vm_mat3(q), t), s)`, 00b15848), `vm_transposed`
    returned by value (00c7e11c, 000bb134); element setters `vm_set_x/y/z/w`
    (00819838, 00530d54); a float table reached at a byte offset (00410238 and
    3 copies); float arguments the callee never reads dropped (0059e11c,
    00f05b44); found, else made, else failed (`e = find(); if (!e) e = make();
    if (!e) return 0;`, 0001f63c: the lifter writes the tail twice).
  - **Structs returned by value** (`forms.value_returns`): the lifter shows a
    call that fills a frame record through its first argument. 1,309 unmatched
    functions up to 1,000 bytes have one. Calls returning vectors: 000bcd60,
    00530d54, 00f5ccd8 (a plain struct, no constructors); 00046f70. The 12-byte
    handle that fn_0002b48c returns (976 calls in them) goes on by value to
    fn_0002b9a0 / fn_0002baf8. `WKC2_BEAM_START=value_returns` starts the beam
    from these versions only (they often score worse at first).
  - **Tables searched by key**: 70 unmatched functions check a table (flag,
    list, count, resource through fn_0037a360) and find one record by binary
    search. 65 of them come from one generator that reads the offsets, the
    record size and the halving from the original (`src/game/tables_*.cpp`).
    What decided it: the flag is a `bool`, `hi = --m; else lo = ++m`, `m`
    declared before the loop, or `m = lo + (hi - lo + 1) / 2` in the units
    that halve with a division. 004480c4, 004a6938, 00490ed0, 0044a004 and
    0044a13c differ from it.
  - `clone.py` doesn't read hand files with a function on one line, and it
    doesn't move members. The copies of these families were made by
    `docs/research/fern_wip/vmath3/hclone.py` on the backup branch: callees
    renamed, then a greedy search over the literals (one, then two at once).
  - **A test made in an inline predicate loses GCC's guess.** `x != K` is
    predicted true and `x == K` false; `inline bool valid() { return h != -1; }`
    turns the test into `flag != 0`, which GCC doesn't guess, so another block
    falls through (006cee94 and copies). A `bool` local or a cast does nothing.
    Form `predicate_tests`: 4 exact alone (00425b14 008d5f44 009b2f74 00d89574).
  - **Callees that only read memory** are `pure` (or `const`) to GCC when they
    are in the file. `tools/purity.py` reads that from the original's code
    (3,553 pure, 4,379 const); form `pure_facts` declares the stubs so. Sign:
    `std; bl; li r0,0; clrlwi r3,r3,24` with the `li` first, because the call
    then doesn't share its cycle with the last store. 41 open functions had it.
  - **92-byte record sort** (00462968 and 4 copies): pure checker, `bool ret`
    for the result, copies `first`/`last` of the bounds for the upward pass,
    and a second function in the file (the operand order of a compare follows
    declaration numbers).
  - Form `null_pointers`: every value tested against 0 a pointer at once, 8
    exact (004385d0 00438a08 00447d0c 00450bbc 00475f40 0047b0d8 0047c0f0
    008917dc).
  - **Tables sorted before they are searched**: a two-way bubble sort of
    16-byte records (00473158 and 4 copies): `u8 sw; do { ... } while (sw)`,
    two pointers `p = q; q++` counted by an index, the swap by
    `__builtin_memcpy` (a struct assignment lets GCC keep the table's global
    in a register). The 92-byte version (00462968, 5 copies) misses by the
    operand order of `j >= lo` and `lo * 92 + list`:
    `docs/research/fern_wip/vmath3/near_00462968.cpp`.
  - **Families solved by hand** (one source, copies by clone.py): script
    arguments read through a cursor `f(v++)` (`forms.argument_cursors`:
    004f11a4, 003396dc, 00437734), the script argument class (002832c4), a
    list linked by 16-bit indexes whose accessor returns the address as an
    integer (0031ac30), a 64-bit loop index that keeps its multiplication
    (00595550), `switch ((u8)f())` (0003aee0, 0003b008), 00316bf4, 00230978,
    001c9d78, 00710670, 00797db0, 0005f920, 009a1038 (an enum passed as
    a `u8`), 00197bb0.
  - **A callee that returns a pointer** (`forms.pointer_results`): declared
    so, its null test is predicted false and the failure path moves out of
    line; a cast in the test does nothing. fn_0037a3c4 and fn_0037a39c do
    (0047c728, 00452024: a member that is a pointer matters the same way).
    10 more functions at once, 003d7e18 among them (given up before).
  - A swap that goes through the stack means the record holds an array: GCC
    then doesn't split the temporary into registers.
  - `forms.piece_copies`: `__builtin_memcpy`/`memset` of a small struct, seen
    as members copied with the last piece second (003f5cdc, 00595de4 and 16
    more).
  - Not solved: 00e609b4 (a constraint's two frames, two `hk_mat_inv_mul`: 113
    as lifted, the class version 1,322), 00e896cc (order of two constants: 16),
    00b65280 (a transform's inverse: 73, one constant loaded too early),
    00feb738 (block order, 86), 00043114 (167), 0004df8c and 00936f8c (a float
    member of a returned struct read through a register: `addi r9,r1,112; lfs
    f1,12(r9)`), 0021d074, 0053d610, 00288918 (a value read with vec_extract
    lands in v0), 00c8e314 (isOk, two blocks in the wrong order: 75), 0040ffe8
    and 3 copies (a vector parameter's stores to its home are kept).
    References instead of pointer parameters change nothing in scalar code.
    Results as `bool` in inline helpers: 0 exact of 80 shapes.
  - **The script commands** (about 565 open functions that read values with
    `fn_00041b4c` int, `fn_00041bd0` string, `fn_00041b94` float, and store
    them in a list of records): by hand in `src/game/alloc_table_*`,
    `read_fields_*`. What makes them match:
    - the list allocator, an inlined helper: `u32 s = n * sizeof(T); list =
      (T*)get(h, s); if (s) memset(list, 0, s);` (00478104 and about 60 more);
    - a member that gets the value last, before the epilogue, is a **union**
      (`union { int i; char c[4]; }`): its store aliases everything, a plain
      `int` lets the scheduler move the epilogue loads above it (00428ce8,
      004346c0, 0044c9b4, 004947e0); a `u8` store does the same, a `bool` or
      an enum member has its own alias class (00453200);
    - a part of a record chosen by state comes from an inlined accessor that
      returns the part or 0: `T* p = 0; switch (state) { case 12: case 13: p =
      &r->part; } if (p) p->set(...)` (0045f554, 0045f8e8, 00461198); sign: an
      address with an offset is compared with 0;
    - `mode ? &m->a[m->i] : &m->b[m->j]` as an inline accessor, or both
      branches written out (0044c434, 0044ca60, 004505ec);
    - a null test GCC lays out as unlikely is a test of a pointer, not of an
      int (004b30f0: fn_0037a3c4 returns a pointer);
    - no `extsw` of r3 before `blr`: the function returns `bool`;
    - `cmpdi` on a loop counter: it is a 64-bit integer (00450a14).
    - a clamped count is `n > 29 ? 30 : n` in a local (0045a1f8);
    - a value passed on without `extsw`/`clrldi` was kept as `u32`; `clrldi
      ..,56` is a `u8` parameter (007ed258);
    - a member stored from a call and typed as a pointer (`r->id =
      fn_0003f3ec(s, s)`, a `void*`) lets the next `u32` load move above its
      store (004856f4, 00485a34);
    - a 64-bit one-bit field read through an inline `u8 bad() const` gives
      `rldicl; cmpwi` and the known zero is reused later (001a2180, 001a2284);
    - runs of zeros come out in another order than written, and one `bool`
      among them changes it: try all orders, a few hundred compile in a
      minute (00475e10, 004761dc);
    - a state compared with `cmplwi` is a `u32` member (0045f9e0, 00461714).
    - stores into a record come out in source order when **every** field is
      the script value union (`union { int i; char* s; }`, 00494c14);
    - `mr r28,rN` of a count placed late is a conversion copy: the loop
      compares a `u32 m = n` made from the `int` parameter (00448964,
      00476d84); placed at the entry, the types agree (00434060);
    - table and index loaded before a call and multiplied after it: `Rec* l =
      M->recs; int k = M->cur;` as locals (00476d84 and 3 copies);
    - `clrldi ..,56; neg; rldicl ..,1,63` is `v != 0` in an inlined setter with
      a `long long` parameter (0043c92c).
    - swapped registers of the argument and a record pointer: an `int` tested
      against 0 gives no branch prediction, a pointer does, and the block
      frequencies order the allocation: `int ok` -> `void* ok` (00479cc8);
    - a byte zeroed ahead of a word store is a `bool`: a `u8` store may alias
      the word and has to wait for it (00475b50);
    - `c[i] = IV(a) / 255.0f; a++;` with the increment as its own statement
      swaps three loop registers against `IV(a++)` (00522894 and 3 more);
    - unused `extern int` declarations before the function flip the order of
      two operands (14 of them: 004aac08).
    - Reading a list back in a loop: `u32 m = n; It* p = r->list; for (u32 i = 0;
      i != m; i++) { p->id = value(a++); p++; }` (00476d84, 00478a48, 00479b14).
    - A global object *defined* in the file is reached by one TOC slot plus an
      offset; an `extern` one whose first member is the manager pointer keeps the
      base for the bytes after it (001ee538, 004af6a0).
    - Clearing order against ascending stores tells the source order: the last
      zero stored is often written before the others (0047a9a8, 00482928).
    - Copying values read earlier into a record: a union member (`union Any
      { int i; float f; u32 u; }`) blocks the scheduler from moving that one store;
      making exactly one field a union gives the original's order (004958d4,
      004a21d0: only the second field; 00460e3c, 004996e0: all of them).
    - Optional trailing values keep a counter: `int k = 3; int v = 0; if (n != 3)
      { v = value(a++); k = 4; } rest(a, n - k);` (002326e4).
    - `r->name = str(a++); r->b = value(a);` then `&a[2]` is not the same as
      indexing `&a[1]` from the start: only the first keeps `a` in one register
      (00479824).
    - Colours are read by an inlined helper that takes its own copy of `a`:
      `for (int i = 0; i < 3; i++) c[i] = value(a++) / 255.0f;` (0052452c, open).
    - Optional trailing values that end in bytes are `u8 v = 0; u8 u = 0; int k =
      3; if (n != 3) { v = value(a++); k = 4; if (n != 4) { u = value(a++); k = 5; }
      }`: nested tests and `u8` locals. With `int` locals GCC adds a copy per value.
      The order of the zero initialisers sets the registers (002318d8, 002329d4,
      002324bc).
    - A state byte tested once before a large branch is `bool`, not `u8`: it moves
      the test ahead of the address arithmetic (0049e83c, 0048934c).
    - Clearing a field through a union member (`union { It* list; int li; }`, `r->li
      = 0`) keeps the stores in source order (0044e36c).
    An optional last value is read into `int v = 0; if (n > 5) v = ...` and
    stored after the other fields (0047a474). A list pointer is checked
    through a record pointer before the entry is taken (00482928, 0047ccc4).
    Degrees to radians is `* 0.01745329238474369f` (0043fda8). Five record
    addresses set in both branches, then one body (0049e83c).
  - A local copied word by word (stfs or stw to the stack, lwz, stw to the
    record) is a **union** or a class with a constructor, not a plain struct:
    `union { struct { int a, b, c; }; int v[3]; }` (00447aa0), `Quad(const
    float*)` (00523050, 00523bb0).
  - **std::string::assign(const char*) inlined** (002b5e4c and six copies,
    664 bytes each): the Dinkumware shape of wkc2_xstring.h with the game's
    own calls: grow 00bdf238, _Xran 01056604, operator delete 01056574, and
    memcpy, memmove and strlen as the *builtins* renamed with `__asm__`, so a
    move of length 0 disappears.
  - A test of bit 63 as `(u32)(x->f >> 63)` gives `rldicl; cmpdi` (001a2ed0,
    001a30ac). A `u8` flag held in a `bool`, or an int id in a `u32`, decided
    00496c8c and 00497084.
  - **Destructors, constructors and handle setters written as classes** (about
    1,400 unmatched functions call `_Unwind_Resume`, 00bc3340): written as
    lifted C they never match, written as classes they match almost at once.
    The recipe is in HANDOFF.md ("Landing pads"), the recovered classes in
    `include/wkc2_ref.h`: `Res` (engine handle, release 00bc3740, addref
    00bc37a0; 004d285c, setter 004d3d24), `Ref<N>` (reference-counted block of
    N owned pointers; destructor 0052f048, setter 000cd308).
    `int release() { --n; return n; }` gives the compare order of the inner
    loop, an empty destructor in a *base* class the lone `_Unwind_Resume` at
    the end, a handle passed by reference to an inline helper
    (`play(G, Res(p))`, 000c39b0) the release after the call.
    134 functions in the first round (`src/game/dtor_*.cpp`), about 60 %
    of them from the first draft. What decided the others:
    - A copy of a class at other offsets: change the padding only.
    - An empty class between a base and its derived class changes the
      registers of the array loops (00c1b6f4).
    - A placement new that tests its pointer is declared `throw()`
      (003c7ca4); one that returns 0 is `if (m) return new (m) Q(a);
      return 0;` (002d845c). `operator new` = 00bc3cc0 is not `throw()`.
    - `throw Ex();` in a function declared `throw()` ends in 00bc33a0
      (002d515c, 002d51d0).
    - A name copied into a sysutil attribute is an inline `strcpy` (000375e0).
    - Local objects: 00556538 / 00556554 (an accessor of 12 or 16 bytes),
      returned by value from 00563dcc, 00552830 and 005526b4.
    - A compare whose operands are swapped in the clean-up loop only: put the
      element's destructor in a base class or behind an inline call (003893f4,
      00808430).
    - A handle whose pointer is loaded again right after its constructor
      counted the reference: the counter goes through a `may_alias` int
      (000f18f4, 00be1670, 00be131c, 00be1b28).
    - `r = f(..) && g(..)`, a nested `if` and a `bool` local give three block
      layouts around the destructor: try all three (0024722c, 0056b5c0).
    - A base class that only holds the array's element type turns the compare
      of an array loop round (002a21d4); a local whose class has a virtual
      base stores two vtables at its end (00159ab8).
    - A block tested through a pointer field (`if (w->c)`) stays in line, an
      `int` field moves it out of the way (000ac2e0).
    - A base-class **method** that calls the clean-up function
      (`void fin() { fn_000bf800(this); }`, called from the derived
      destructor) leaves one more copy of `this` per level. That solved the
      0068fa14 family (005ccbe4 0081bc34 007f2890 00220a40 and five copies);
      00126cb0 is the one left.
    - Whether each stub callee can throw decides the block ends and so the
      schedule before the call: try `stub_any();` and `__asm__("")` per callee.
    - A condition on a pointer member is predicted true, an `int` member or a
      `bool ok() const` accessor isn't: it decides whether the early return
      comes first (00294cf8, 002aac04) or the block is moved out.
    - `float* t = (float*)(u32)this; t[0] = x;` keeps the address in a
      register (0034c47c).
    - A new object whose pointer is assigned in the argument,
      `Rk r(q = f(h, n));` (000f1a44).
    - Order of plain stores: a small climb over statement order (moves and
      swaps, scored by the aligned instruction diff) solves 14 to 17 stores in
      a few hundred compiles; `bool` instead of `u8` members lets byte stores
      stay in order with `int` ones (0081bc34).
    - Near, one source each: 00bdf03c (10 copies: `new RB(RI(k, a))`, the
      temporary keeps its `p = 0` and is reached through a register) and
      0068fa14 (6 relatives: two more copies of `this`).
  - **GCC dump test** (the maintainer's question: do the scheduler and
    register-allocation dumps, `-da -fsched-verbose=4`, predict the source
    change?). The first 8 cases, with one written prediction each and a
    handful of variants: **explained 8, improved by the prediction 3, matched
    by the prediction 2, matched after a sweep 1.**
    1. 00462968, sched2, `li` misses the slot next to a call: the callee is
       pure. 184 -> 152, then matched with a sweep (5 copies).
    2. 001f1e80, dom3, operand order follows SSA numbers: no single change
       predicted. Not matched (8 after a sweep).
    3. 0048590c (family of 9), sched1, `li ret,0` is speculative and sorts
       after the parameter copy: a real `ret = 0` in the first block.
       64 -> 161, not matched.
    4. 00479cc8, greg, order of n and two pointers: block frequencies, a
       pointer test for an int test. 97 -> 0, **matched**.
    5. 00495dd4, greg, n and the address of the manager: the heap compared as
       an int. No gain (a statement swap later: 113 -> 32).
    6. 00475b50, sched2, byte store after a word store: `bool` for `u8`.
       32 -> 0, **matched**.
    7. 004309ac, sched2, a sum after the slot's address: a local for the sum.
       39 -> 39 (`x = IV() * 4` later: 9).
    8. 0043a4c4, sched1, tie between `li` and a load: order of two loads.
       32 -> 32.
    Register and dependence questions (4, 6) have a readable answer in the
    dumps; ties by LUID (3, 7, 8) don't name a source change. Both rules that
    worked were already forms (`null_tests`, `bool_fields`), so the cheap
    general tool is a sweep of single member types, neighbouring statements
    and split `a++` over hand-written near-misses: 11 of 70 improved, 1
    matched at once and 5 more after one look.
    Not solved: `li r8,0` before `mr r11,r3` at the entry (004855cc 0048590c
    0042f2e4 0042f410 0042f9e8 00499c28 0049912c 0049923c 0049b050, all score
    64; the `li` must already be in the first block before `sched1`, and `ret
    = 0` at the top is propagated away), and an array offset that stays whole
    (`lwz 68(r9)`) where we get `addi 48` and `20(r9)` (007e9580).
  - **Forms:** `shared_tails` (`if (c) {A; T; return} B; T; return` is `if (c)
    {A} else {B} T;`, GCC duplicates short endings: 0046c11c) and
    `forgotten_returns` (a `bool` function that ends without a return gives
    back what its last call left in r3: 0045d908).
- **Warden (PC, 2026-12-23):** `beam.py` now runs on Windows (no SIGALRM there:
  a runaway form ends its worker and `_gather` drops the task). Random sample of
  the unmatched functions with the forms of c6b48d6c, matched of searched:
  16/192 up to 128 bytes (1 s each), 15/96 of 129-256 (3 s), 4/48 of 257-512
  (7 s), 0/48 of 513-1536 (13 s). `tools/land.py` does a whole landing.
- **Fern (game code, 2026-12-22, from 29,038):** beam search, and a lifter
  that follows more shapes.
  - **Static branch prediction decides the block layout.** Three source facts
    feed it: `return NULL` in a function returning a pointer (not `return 0`
    from an int one), null tests on pointer-typed members, and which epilogue
    is copied. `null_returns` (00453c04 and 28 copies) turns the function into
    a `void*` one, `pointer_members` (0047b6e0 and 10 copies) types the members
    used as pointers.
  - **Functions returning a float whose last path sets f1** were lifted as
    `void`/`int` when r3 looked set. `lift.FLOAT_RESULT` is a second lift,
    offered by `forms.relifts` when `FLOAT_HINT` says some path sets f1: 263
    unmatched functions had one, 60 matched with it (005a9630, 00426f34,
    00317494). `zero_args` drops the preloaded `0.0f` seen as a call's
    argument (00424274, 003931a0), `split_unions` takes a bits/float slot out
    of `l` (00a77af0), `param_homes` takes floats too (00a77ccc), `range_tests`
    writes `(k - 3 & 0xff) <= 2` as two comparisons (0042438c).
  - **Shapes the lifter copies from the machine code** where the source is
    plainer, each a form in `tools/forms.py` now:
    `shared_latches` (a loop's test and increments copied onto every path that
    ends an iteration: about 4% of the unmatched functions; 0002cdd8,
    0001d958, 00626cc4 from 545 to 88), `products` (`(x << 4) - (x << 2)` is
    `x * 12`: 0047646c and 9 copies), `one_class` (a second class for the
    same object because one call passes other types: 0038d748, 0038e974 and
    copies), `swap_returns` (`if (C) { A; return; } B` the other way round),
    `word_params` (a `void*` parameter only tested and passed on is a u32:
    0043c2bc), `record_params` (a **typed** record pointer parameter, local or
    member puts the base first in `add`; a cast `void*` never does: 002d4bc4,
    0007dc20).
  - **Second half of the forms (from 31,562).** Loops: `for (;;) { ..; if (C)
    break; }` is `do .. while (!C)`; `peeled_searches`, `peeled_lists`,
    `rotated_whiles`, `guarded_fors`, `stepped_records` (record pointer
    instead of index times size), `list_nodes` (variable, parameter and link
    of one node type). Calls: `unread_args` (a move into r3-r10 before a call
    is an argument the callee doesn't read), `drop_args`, `struct_params` and
    `struct_args` (`std rN,home(r1)` = 8-byte struct by value; `rldimi
    r5,r0,32,0` = 12-byte one). Results: `state_returns` (a "void" function
    ending in clrldi/extsh r3 returns a member), `typed_returns`. Data:
    `block_copies` (three or more words copied in a row = struct assignment),
    `row_copies`, `volatile_counts` (`(*(volatile int*)&x)++` reloads after
    its store), `aligned_locals`, `tight_locals`, `skewed_records`.
  - By hand: `message_rings.cpp`, `list_tails.cpp`, `chain_values.cpp`,
    `record_search.cpp`, `flag_sets.cpp`, `wrapping_counters.cpp`,
    `named_records.cpp`. The tools find functions by scanning for
    `fn_...(`, so no macros that define functions.
  - **Families of copies by hand (from 31,797).** Grouping the unmatched
    functions by loosely masked words and solving one per group pays best for
    the small ones: about 60 files in `src/game/`, 2 to 23 copies each.
    What the source turned out to be:
    - An array at a **multiple of 16 inside its struct** has its offset folded
      into the index (`addi` twice or `lbzx`); in the original the array sits in
      a nested struct at another offset: `struct rows { u8 f_0; u8 v[]; }`
      (`byte_tables_wide.cpp` 0039a23c, `slot_entries.cpp` 003907b0,
      `slot_entries_short.cpp` 0038e72c).
    - `lfs f1` before the first branch and again after a call: the function
      returns 0.0f early, the constant is no argument. `clrldi r3,r0,59`:
      it returns an enum of 5 bits.
    - Unread argument `mr r9,r3` at entry: `this` passed on. A field compared,
      passed on and preloaded is a pointer member.
    - A small inline helper with an early return gives a separate `mr r0,rN`
      result (`key_tables.cpp`); `static inline bool has(x)` moves the
      `if (!has(x)) return 0` block; an inline `is_free()` keeps a shared exit
      (`slot_starts.cpp`).
    - Two words copied with `lwz/stwu/lwz/stw`: `*to++ = *from++; *to = *from;`
      (`pair_copies.cpp`). Repeated stores that survive: volatile registers
      (`register_clears.cpp`).
    - Arguments by `const pair&` and two inline constructors: base through
      `clrldi`, derived through the plain pointer (`list_iterators.cpp`).
    - `k & 0xff` twice as `extsh` twice: an int parameter cast to short at each
      use (`side_entries.cpp`).
  - Lifter: locals that lie in a leaf's red zone (`leaf_frame`), `alloca`,
    split tests, peeled loops and more switch shapes; forms `loop_conditions`,
    `single_copies` and the switch forms. An `addi rX,r1,-N` base below the
    locals is tried both ways (00d9336c, 00f47f00).
  - Not solved: 003d7e18 (4; a shared tail placed at the end, not in the first
    branch), 0083f9ec (4; `& 1` of a bool), 00077458 and 000777f4, 002f3324
    (5), 009b0474 (5), 00a9d53c, 0031aa48, 00197d38, 0019a15c, 0067a21c,
    00ae7210, 00b51b40 (4; vtable constant kept in a register over the landing
    pad), 004f3160 (6; four floats through the stack, 198), 0003fc70 (3; last
    store), 00c5e950 (9; `beq-` with `cntlzw`), 00cda660, 00cf1eec, 00cd9ea8
    (vtable stores through two copies of `this`).
  - Given up: 00a68978 (33 copies, prologue order only), 000ba014 and
    000ba088 (last float stored first), 00a440d0, 00a1389c, 00ac8978, the
    00a9d53c clamps, 003e9ae4 (register choice), 006aae98, 00702cac and
    001776a8 (arguments right, schedule left), 004940f4, 001502d0, 0004f430
    (`switch` gives its twin `return;`, 66 left).
  - By hand, in `src/game/`: `color_setters.cpp` (9; the vector is a union,
    written as x to w and read as v[]), `block_readers.cpp` (10),
    `script_flags.cpp` (9), `script_lists.cpp` (13).
  - Tried without success: 0039021c and 11 copies (score 33: right code with
    r27 and r28 exchanged; 1,400 type and order variants), 0039a088 and 7
    copies (`if (k != 3) set(k) else for 3: set(i)`, array at +140+4; GCC
    reduces our loop's index and not the original's), 0071240c.
  - `param_tables`: the parameter tables of the script bindings (stub_006ac7a4),
    84 matched: an aggregate whose members have constructors is cleared with
    `stvx`, then the constructors' values are stored, zeros included. Left:
    006b3d44, 006baaf8, 006b76f0, 006bafe8 and tables with more fields
    (006b8270, 006b886c, 006b9570, 006ba604, 006bcd84, 006bd280, 006bd850,
    006bdc74, 006bde78, 006be07c, 006bebc0, 006bfe14).
  - `guard_reads`: a member read before the `if` and used inside it (0099fcec).
    `inplace_ifs` + `short_returns`: 003e38f8 and 15 copies.
  - `pointer_tests` was defined twice in permute.py, so the null-test form
    never ran; the second is `pointer_compares` now.
  - A big frame's call with no `nop` before the epilogue was named `fn_`
    instead of `stub_` (0071a860 and 6 copies).
  - 0xa0a7a8 to about 0xa5f000 is Sony's Medius networking library (`rt_*`,
    v3.02), closed: no source to compare with.
  - 00a68978 and 32 copies: only the scheduling of the stores differs; more
    than 2,000 statement orders tried.
  - **Squirrel 2.2.3 from its own source (+326 functions, 340 KB).** The
    test `t & 0x8000000` and the constant 0x1000001 are `SQOBJECT_REF_COUNTED`
    and `OT_NULL`; the program names version 2.2.3. SuperTux 0.3.3 bundles
    2.2.4 (one bug fix later). 211 functions matched on the first compile;
    then `<new>` with a `throw()` placement new (the null test) and an
    out-of-line `operator delete(void*, void*)`, Dinkumware's inline
    `<ctype.h>` tables, `_Setjmp`/`_Longjmp` (not known to GCC as special)
    with a 544-byte buffer, counting allocators in `sqmem.cpp`, Shift-JIS pairs
    in the lexer's strings, and `StartCall`'s 2.2.3 default parameters. The
    parser is linked far away (0xc50000). The headers' declaration count
    matters: one merged libc header lost two functions, and 15 unused
    declarations in `sqvm.cpp` give `Execute` (009f4200, 22 KB) its stack
    slots. 1 to 32 such declarations before 224 other near-misses: 0 solved.
    `Compile` (00c5a19c) didn't react to anything.
  - Library probes, nothing committed: GCC's runtime works the same way
    (GPL, see HANDOFF.md); `dlmalloc` 2.8.3 needs Sony's configuration.
  - **Classes with destructors** (landing pads): the callee must be able to
    throw (`wkc2_may_throw`), a constant flag folds, vtable stores of the
    compiler use alias set 0 (`may_alias` pointer), an extra branch before
    `_Unwind_Resume` is an empty base's inline destructor. Exact by form:
    009ad850, 00aecf9c, 009bb778, 0095cc4c, 00939130, 002312b0, 008c5848,
    002d850c, 000e3644, 0020c374, 001f4330. Failed: 008cb380 (real C++
    constructors too), 00ae7210 (r9 for r0 in the pad), iostream copies
    (0083530c family).
  - **Reference-counted handles** (`handle_objects`: acquire/release
    00032e9c/00032f00 and 00b2df78/00b2decc; chain it with itself,
    `new_objects` and `byval_returns`): 0020bf3c, 0020c0c4, 00b64044,
    00af8680 and copies. GCC predicts "pointer is not null" only for a
    pointer: a null test on a field typed `u32` puts the guarded block out of
    line (`bne` to the end) where the original has `beq` around it.
  - `hkgen.py` compiles 34,000 variants (15 minutes with 2 jobs) and found
    nothing new after a game-code landing: leave it out of the cycle there.
  - Stubs taking a struct by value didn't compile (asm constraint "r"); they
    use "m" now.
  - **`tools/beam.py` + `tools/forms.py` (+565 on the first pass up to 128
    bytes).** Single source forms chained by an instruction-sequence
    distance. Small functions scored low because a fuzzy % compares word by
    word: one inserted instruction ruins it. Most needed two or three forms
    at once, which `permute.py` never combined.
  - **Lifter (+100 without any search).** Loops whose first test is peeled,
    paths relaid without `goto`, 64-bit logic and divisions, `subfe`/`adde`
    truth values, indexed vector loads, AltiVec compares, shifts and
    conversions, vectors passed to calls, paths without a return value
    (fall off the end, fn_004017fc), `long long` for mixed 32/64-bit
    results (fn_003e2a70), int or float call results told apart by what the
    caller reads next (`result_read`), a float before an int argument
    (fn_00bc36f0(float, int)).
  - **A file that does not compile used to lose every function in it** when
    the error was in a stub or a compiler crash: `blamed()` in lift.py now
    finds the function by line number (000c005c, 00279738, 00280360 and
    00badac4 were lost that way).
  - **GCC crash `compare_values, tree-vrp.c:415`:** a pointer plus an offset
    compared with a constant. Write the sum with `(int)p + n`; a loop
    counter must not be cast to `char*`.
  - **Vector library idioms:** an element is read with `vec_extract(v, n)`
    (`stvewx` + `lfsx`, fn_0001b2c0); a float in all four elements is
    `(vector float){x, x, x, x}` in an inline function (`vsplat` in
    wkc2_ppu.h): `lvlx` from the TOC for a constant, `stfs; lvewx; vspltw` for a
    variable. Each vector operation in a variable of its own, in the
    original's order, matches far more often than one nested expression
    (`relifts`: vec_vars; fn_0015bba0, fn_00b567b0). `vsldoi v,v,v,0` is
    `vec_sld(v, v, 0)` (fn_004105f8).
  - **RSX command writers (libgcm inline functions, 180 functions):**
    `if (c->cur + n > c->end) { if (c->cb(c, n) != 0) return; }` then
    `p = c->cur; p[0] = ..; c->cur = p + n;` (form `gcm_reserve`). The
    values are read before the reserve. Left: those that pack bits
    (fn_00b82818, distance 8), and commands inside functions that return a
    value (fn_00b48770, fn_00b55e88: the command has to be an inline
    function).
  - **`include/wkc2.h` must not change.** Any declaration added there shifts
    GCC's internal numbering and breaks matches in unrelated files (0001c894
    0023a748 0067b5a8 0097e664 00a48694 were lost that way). Helpers that
    need the PPU intrinsics live in `include/wkc2_ppu.h`, included only by
    the files that use them.
  - **Lifter, second round (2,916 functions below 0xbd0000 lift now that did
    not):** jumps out of loops as `goto` (`GOTOS`), blocks several paths
    share lifted once (`SHARE`), both only when the plain and relaid lifts
    fail (0096176c is lost otherwise); frames over 32 KB; lwarx/stwcx, sync,
    fsel, fsqrts, stwbrx intrinsics; recursion; one vtable slot called with
    two signatures.
  - **Helper names per function:** two functions installed in one file that
    both bring `gcm_ctx` or `wkc2_bfi_*` do not compile together, and the
    prune loop never settles; `beam.py` now renames them on installing.
  - Other forms: a `for` loop with its first test peeled over a record
    pointer (`guard_loops` + `record_walks`, fn_0001416c), a constant table
    copied to the stack (`local_tables`, fn_005cd418), byte indices computed
    first (`early_temps`, fn_0039895c).
  - **Arguments past the eighth** (+75 straight from the lifter): stores at
    112(r1), 120(r1).. before a call to a callee that doesn't show it reads
    them are its 9th, 10th.. arguments, not locals (`outgoing`, `unknown_out`
    in lift.py). Also: a float result still in f1 passed on to the next call
    (fn_004e3d9c), 64-bit bit tests (fn_0043147c).
  - **Fast mode**: `WKC2_BEAM_FAST=1` tries only the forms that usually
    succeed (about 2 s a function instead of 15, finds 46 of 48). Search in
    order of the first score / size: under 0.5 60% match, over 4 about 4%.
  - New forms that solved groups: `fall_offs` (a path without its `return`,
    fn_00291148), `joint_results` (the function's and its tail callee's
    result type changed together, fn_00453c04, 29 copies), `loop_members`,
    `cursor_types`, `wide_results`, `byte_casts`.
  - **Not solved:** fn_00a68978 (33 copies, 140), (fn_00291148 is solved now; a `clrldi` on the return
    path, 19), fn_00571440 (78), fn_0017e438 (vector register choice, 50),
    fn_00271f64 and fn_00267084 (order of vector clears, 138 and 169).
  - **Large functions from guessed source** (`src/game/resource_caches.cpp`,
    16 copies of 1,216-1,248 bytes): a pool of entries in two linked lists plus
    an index sorted by key; the same class is behind the 001f1c7c family, whose
    lookup matched within minutes. What decided the last differences:
    `__builtin_memset(this, 0, 6)` on a list of three u16 (the stores then
    block the epilogue's reloads); a count parameter is `u32` when the call has
    `clrldi rN,rN,47`, `int` when it has `extsw`; the free in an inline member
    that builds the pool as a temporary flips two stack slots; compute an
    entry's number before the `if (prev)`; `*(u16*)((u32)t + n * 2)` for the
    order of an `add`; a `volatile` count with `int add() { return ++count; }`
    leaves the dead reload.
  - **A compare whose operands are only swapped** (`cmpw r29,r9; blt` against
    `cmpw r9,r29; bgt`) follows SSA version numbers (`-fdump-tree-all` shows
    them), so it depends on what was inlined and freed before it, sometimes on
    the file's other functions: 00bfa6b8 and 00bf88e8 match or not with the
    order of the functions. Unsolved that way: 00bf9a5c, 00bfbd44 and the
    00bf5754 family (`docs/research/nearmiss_*.cpp`).
  - `src/game/render_states.cpp`: 17 setters around 00b00000; words built from
    bytes are a `union` of the word and a struct of bytes.
  - Beam search over one function per group of copies (1,244 groups), then
    `tools/clone.py`: 58 hits so far, 54 copies.
  **Large functions by guessing (pilot, 2026-12-23).** The script commands
  0x4ef468-0x508658 and the sorted caches 0x1f1c7c ff., 450-930 bytes, written
  from the disassembly with one shared header of classes instead of from the
  lift: 73 of about 95 written so far are exact (25 KB with the 14 cache functions of
  `resource_caches.cpp` before them), 8 of 19 in one batch on the first draft.
  A random sample above 512 bytes through the beam search gave 0 of 48.
  What decides these functions:
  - `__dynamic_cast` is 00bc3e60: write a real `dynamic_cast` (the call is
    "pure", so its result is copied: `mr r9,r3`; no cast of a normal call
    gives that copy). script_00503a10.
  - Declare the callee with the exact pointer type it returns: a cast through
    `void*` loses the copy `mr r0,r9` before a null test. script_004f6ea8.
  - Members of a union (a vector as `x, y, z` and `f[3]`) have alias set 0:
    stores stay before the epilogue's loads, and temporaries stay in memory
    (`stfs` to the stack, then `lwz`/`stw`). script_00503a10.
  - Operand order (`add`, `cmplw`) follows the DECL_UIDs, so the number of
    declarations in the headers: `header_decls<N>`, N 1-479, about one N in 20
    fixes one swap. script_0050655c (26), script_00504d84 (396).
  - Bit flags read with `ld`: 32-bit bit-fields in a struct aligned to 8.
  - Swapped registers of whole functions: the class variants of `find()`
    (order of `lo`/`hi`, `entry_of(base, i)` as a static).
  - A missing `nop` after a `bl` means the callee is in the same file: a
    `noinline` stand-in `stub_<address>`. script_0050818c.cpp.
  - `mr r4,rA` before `mr r3,rB` swapped for the address of a global: the
    parameter is an integer, `f((u32)&g_hasher, s)`. script_004fcb48.cpp.
  - A block that calls an AltiVec builtin (`__builtin_altivec_vaddfp`) is
    predicted not taken and moves out of line; `v + w` does not.
  - `clrldi r9,r3,32` instead of `mr` after a call: the callee is declared
    `int` and its result cast to a pointer.
  - Stack slots of temporaries passed by value follow the nesting of the
    inline functions they are in: one wrapper more or less reorders them
    (cache insert 00bd4e7c: slots right with `release()` and `resize()` as
    inline members; 135 left, operand orders and one second `clrlwi` of the
    count. Its copies: 00bd579c 00bd60bc 00bec7f8).
  Recovered inline helpers, with an example each: name lookup
  `named_cache::get(hash(s))` (script_005067b4), handle lookup that adds a
  reference (cache_001f1c7c, cache_001f276c with an out-of-line add_ref),
  `as_effect`/`as_actor` = null-safe `dynamic_cast` (script_00502b40,
  script_004f7964), `model::play` (script_004f8c78), entry insert and evict of
  a cache (resource_caches.cpp), quaternion or vector unions, the next entry
  with the same key `next_same(e)` (cache_002010bc), a handle found by name
  (cache_001f3a1c).
  - More facts from these functions:
    - Ids: a pointer-typed id tested against null gives another block layout
      than a u32; nested `if`s instead of early returns keep the shared
      epilogue at the end (004fb3f8).
    - `lwz` + `rldicl r0,r0,39,63` is a one-bit bit-field (`bool on : 1`)
      tested directly, not through an accessor.
    - `addi r9,r1,N; clrldi r9,r9,32; stfs`: a simd vector written through
      `float* f = (float*)&v`.
    - Next entry of a cache: `entry(indices()[e->at + 1])` (`lhz 2(r9)`).
    - A 12-byte copy with `ld`/`std`: the containing struct is 16-aligned.
    - Guard byte and key at one anchor: function-local `static u32 key =
      hash("...")`.
    - Animated value: `struct { T cur, from, to; tween tw; }`, started by
      fn_005249a4(&tw).
    - Same-file callees (no `nop`) are static stand-ins inside
      `extern "C" { }`; a mangled `stub_` name makes the check warn.
  - Close: 004fb3f8 (249, order of a vector sum), 00501b78 (80),
    004f7ebc (193), 00508658 (8), 001f1e80 and 3 copies (8), 0004c184 (8),
    00201534 (8), 004ff06c (constant 0.0 kept in f30).
- **Briar (Havok, 2026-12-22, from 29,038):** real C++ for groups of
  identical functions.
  - **Reflection files (tools/hkrefl.py, src/hkrefl/, +69).** A file's
    static initializer is `__static_initialization_and_destruction_0(int,
    int)` made from global `const hkClass XClass(...)` and `const
    hkTypeInfo XTypeInfo("X", finish, cleanup, getVtable())` objects. The
    tool reads the arguments from the original and writes that source.
    Two keys: **-fno-section-anchors** (each global gets its own TOC
    slot, as in the original) and the number of inheritance levels of the
    class getVtable() placement-news into a union. Shapes set `m_type`
    in an intermediate class too (a dead store that still moves
    registers). config/symbols.txt maps a name many files share as
    `<address> <path>:<symbol>`.
  - **Finish functions with two type constants (solved, +7).** hkpShape
    { if (finishing) m_type = 0; } <- (level) <- hkpConvexShape { 17 } or
    hkpSphereRepShape { 26 } <- own type; an hkpSingleShapeContainer
    member belongs to a level of its own (src/game/hkt_shapefin*.cpp).
  - **World callbacks (src/game/hkt_fire*.cpp, +43 of 480 bytes).** A
    timer around each listener, then cleanupNullPointers. The cleanup
    takes `hkArray<void*>&` through a reinterpret_cast: with the same
    template instance GCC shares one variable for both sizes. Timer names
    are string literals. `i < m_size` or `m_size > i` in
    removeAtAndCopy decides the compare's operand order.
  - tools/research: hkgroups.py (groups of identical unmatched
    functions), tpl.py (one template, all copies, `@{a@|b@}` variants),
    tv.py (every variant's distance), dl.sh (one-line disassembly),
    fin_scan (unmatched finish/cleanup functions of the type infos).
  - **Second batch of templates (+112).** Free-list pools (c15b14, c1b0a8
    and their copies: item size decides the copy), pool constructors
    (c177d4), archive constructors with thread-memory allocation (c9bcf8,
    c9c250, c9c424, ca2408, ca26cc: `new` through `allocateChunk(n, 27)`,
    a `hkBool` by value is passed with a plain `mr`), singleton nodes
    (c996f4 ×5: the `(void**)&inst` cast makes GCC load that argument
    first), motions (dfd524...), calcSizeForSpu (d8c134), transform
    agents (dd0710).
  - **Destructors built with exceptions (c46-c85, 31 matched, plain
    -O2).** A landing pad that is only `bl _Unwind_Resume`, or a store
    that isn't scheduled with the next statement, means the member derives
    from a base with an empty destructor (`struct Al { ~Al() {} };`, an
    allocator). `if (p) { free(p); p = 0; }` against `if (p) free(p); p =
    0;` is read off the branch target. The member before the pointer is
    an integer, not a pointer: its type decides which block goes last. A
    `bl` without `nop` needs a noinline definition in the file.
  - **Third batch, pairs of copies (+70).** What decided them:
    - *Levels*: a member stored through the zext'd `this` belongs to the
      second class of the chain (hkReferencedObject <- A <- A2 <- B), one
      through the first plain copy to A2; the dead vtable stores of the
      levels between don't show in the code (de2b80, e65768, e612e8).
    - A destructor that doesn't match as `B::~B() {}` can match as a
      function `void f(B* p) { p->~B(); }` (d1696c).
    - An array and a hkCriticalSection destroyed at `addi r3,this,N`
      each, with one frame slot more: they are members of one struct
      (cf2a48, cf251c).
    - `ia != sb` compiled as `xor; addi -1; xori`: `(a == b) ? false :
      true` (d7db58). `neg; rldicl; xori`: `!b2(x)` with `bool b2(hkBool b)
      { return b.m_bool != 0; }` (e57368).
    - `indexOf(x) != -1` inlined into a jump: a plain loop returning
      true/false in the caller, over `const Array& a = s->a` (dff4e8).
    - removeAt: `n--; int k = n; int* e = d; e[i] = e[k];` (ef6060).
    - `fsel` min/max: a macro with double temporaries and `asm("fsel")`,
      result returned as float (dfdedc, dfdf1c, dfeca4).
    - `&a - &b` not folded: both addresses in integer variables (e5cc4c).
  - **C++ library, 0x101c000-0x1058000 (include/wkc2_xstring.h).** The
    locale and string code is Dinkumware's <xstring>/<xlocale>, so the
    published source shape matches almost at once (102c820 _Grow, 102d400
    assign, 102cb70 append, 102d790 x5, _Getcat 102bca0 x8, 1033820).
    Built with exceptions (plain -O2). `operator delete` must be declared
    `throw()`, or landing pads and one branch hint differ; `operator new`
    is `throw()` too in _Getcat. A member function matches as a real
    member (`template <> Ws& Ws::assignd(...)` under `// as`), not as a
    free function around the inlined body. _Mbstatet is {void*, u16, u16}
    zeroed by a constructor (1029050). tools/research/unm.py LO HI lists
    what is left in a range.
    More of it (30,045): num_get do_get x20 (103af98, 103e4c8, 103f018...;
    `%s x = stof(ac, &ep, getffld(..., io.getloc()), &er)` in ONE
    expression, locale's copy constructor `throw()`), num_put x5 (103c8c4),
    use_facet x6 (103491c, 10346e0, 103bdb0, 1039114: an empty class level
    between facet and the class, `_Getcat(&_Psave)` inlined),
    numpunct strings (1033670 x4), time_get (103014c, 102e780), pbackfail
    (1024854, 1028004), xsputn/xsgetn (1024aac, 1024c60), setbuf (1024e20,
    10285c0), codecvt do_in/do_out/unshift/length (102822c, 1028998,
    1028860, 1027614). Close: seekoff 102a7f0 (0.009, `addi r27,r27,-2`
    against `addi r27,r5,-2`) and 1026e74, seekpos 1026c7c/102a5f8 (0.048,
    copy order of the position), ~basic_filebuf 1027044 (0.092, base `this`
    in r30), numpunct _Init 1042f04 (0.007), _Initcvt 1025020 (0.122).
    Then (30,055 before merging): append 104aec0, erase 10496a0, copy 105519c,
    _Maklocstr<wchar_t> 102b834, punct init 1049ff0, moneypunct _Getcat
    104a334, 104a184. **Adding a member to wkc2_xstring.h can break 102822c**
    (it depends on the count of declarations): new ones go behind
    `XS_TIDY_CALL`. Its memset is fn_00b9c180.
    Not matched: moneypunct init 104a720 (0.008, `std r29`/`std r31` one slot
    early; the pattern choice is a `?:` over a table indexed
    `[pos + pre * 5 + sep * 10]`), 1033270 (0.027, order of the mbstate
    zeroing), collate do_compare 1031774 (0.014) and 104f17c: the string
    destructor calls `_Tidy` (102b77c / 10579a4) declared `throw()`, and the
    last return tests `u32 k = n1 - n2; k == 0`, which stops jump threading;
    left are the operand order of the second `n2 <= n` and one shared block.
    do_transform 102f4b8/104ebb4 (0.386): the original keeps the inlined
    loop's count (r28) apart from the outer one (`mr r31,r28`), ours merges
    them; tried: separate variable, `break` for `return`, cstr(), both
    declaration orders. Templates: docs/research/hk_leads/.
  - **Unused declarations can break a tie** (tools/research/ctx.py): 1024c60
    and 102c3b8 x4 (944 bytes) match only with some number of unused
    `extern int` or inline functions in front. It did nothing for any
    Havok near-miss or for the 62 closest beam.py leftovers, so it is worth
    one run on standard-library near-misses only.
  - **Zero is an int store**: `x = 0.0f` next to other constants is
    `li r0,0; stw`, so an "int" member set to 0 can be a float (f6bfbc,
    f96544).
  - **beam.py over 1,136 unmatched functions above 128 bytes** (stopped at 768
    after 2 hours): +22, about 1 in 35. It went by address and got as far
    as 00dea1a8; larger addresses were not searched.
  - Not matched: CChain push bd0c80 ×8 / bd1a2c / bd041c (96%: the
    original keeps second copies of `this` and the node in r11/r7 for the
    stored values), pool init c15c70 ×12 (one `add` with swapped
    operands), c4c950 ×6 (place of `std r0`), phantom broadphase
    listeners e2b108/e2b228 ×8, setLinearVelocity df6978 ×4, c494e0 ×4,
    ca48ec ×2, e73f0c ×3, bf45fc ×2, cf1eec ×4; constraint atoms
    e65b04/e65cd0/e65eac/e65ef8 ×8 (schedule of the float stores),
    e6d448 ×2, e57e78 ×2, e4e170 ×2, c87690 ×2 (one register more),
    d8b168 ×2 (vmaddfp operand order), cba820 ×2, dd4e60 ×2.

- **29,603 match** (2026-12-22, Fern): beam search over source forms
  (`tools/beam.py`) with new forms (`tools/forms.py`), first pass over the
  unmatched functions of up to 128 bytes. The positional fuzzy % hid that
  most of the "under 40%" ones are one or two source forms away.
  Compiler facts behind the forms:
  - `addr_arrays`: `s->x[i]` is `addi (off & ~15); extsw; add; load (off & 15)`;
    pointer arithmetic gives `add; clrldi` instead. An offset that is not a
    multiple of 16 in the first part is a constant in the index
    (`x[i - 1]`). `merged_arrays`: several arrays of one object must be in
    one struct (alias sets decide the schedule, fn_000cfc70).
  - `narrow_params`: `rldicr rN,rN,2,61` of an index is a u8/u16 parameter.
  - `file_arrays`: `extsw; add; lwz BIG(r)` unsplit is a static array of the
    same file (fn_0054bbec, fn_00827490).
  - `typed_globals`: `g.x[i]` on a typed extern gives `add r9,idx,g`
    (fn_00aa7544); `char_globals`: `extern char g[]; g + 1024` needs no
    clrldi (fn_00127168).
  - `volatile_counts`: a volatile count gives the dead re-read (fn_000c4990).
  - `same_structs`, `direct_copies`: copies between two objects of one
    struct type keep load/store order (fn_0096a99c).
  - `lead_args`: `li r5,-1` before a call is a dead constant argument; a
    callee that takes only floats may get the caller's a0 first (fn_00c2ca58).
  - `signed_members`: `*s == 0 || *s == '-'` on `signed char` (fn_0001a280).
  Not solved: fn_0006a300's group (float and int members, one move), fn_002aa88c,
  fn_003faa20/fn_00396054 (`li r4,0; stb r4` in a duplicated tail),
  fn_006accb4, fn_00049160, fn_00410d44.
- **29,038 match** (2026-12-22): main (29,017: Moss's hkMemoryResource
  functions) merged with Lark's 29,034. Nothing lost. Lark's last push.
- **29,034 match** (2026-12-22): main (29,013: Moss's Havok
  constructors) merged with Lark's 28,982. Nothing lost. Lark's last
  commit (job 2 finished; leads in the lark-2 entry).
- **28,982 match** (2026-12-22): Lark's member_arrays_at (+13), the
  lifter's float results loaded through r3, four by hand and four from
  randperm. Nothing lost.
- Moss's last open leads (2026-12-22, end of job 12):
  - **auto_00d2fe48 0xd31b10/0xd31b3c (44 bytes), 63.64%.** No vptr.
    Stores: 0=-1, byte 4=1, 8=0, 12=0, bytes 16=0 and 17=0, with two
    separate zero registers (r10 for the bytes, r11 for the words). All
    720 body orders were tried with u8/bool and u32/void* types; the
    best order is 0, 4, 16, 17, 8, 12. Next idea: a member sub-struct
    with its own ctor at 8 or at 16.
  - **hkStatisticsCollector_2 0xcd9ea8/0xcda0d4 (28 bytes), 42.86%.**
    The two vptr stores and the 8=0 store appear once the base ctor
    *body* sets `m_8 = 0` (base fields m_4 and m_8, derived adds
    nothing). Left over: the original uses r8/r9 for the vptrs, ours
    r10/r11. An extra empty level gives three stores.
  - Unmatched ctor pairs in build/try/pairs.txt (153): small ones are
    0xfdc5f8 hkpNullBroadPhaseListener (32 bytes: three vptrs at 256,
    256 and 264 through stwu), 0xd8ce1c hkpConvexTransformShape (72),
    0xd869f8 hkpListShape (128) and 0xd8a830 hkpBoxShape (132).
- Open hkMemoryResource leads (2026-12-22):
  - **hkMemoryResourceHandle::removeExternalLink 0xd13108, 98.73%** with
    `-O2 -fno-tree-ter`. The ExternalLink has to be
    `{ char* m_memberName; char* m_externalId; union { struct { u8 a;
    u8 b; } f; u16 both; }; }`, so the removeAt struct copy uses
    lhz/sth. The loop is `strCmp(m_references[i].m_memberName, name) ==
    0`, then a reference to the element, the two owned frees, and
    `removeAt(i); return;`. Left over: one `add r9,r29,r9` operand order
    in the loop. At plain -O2 only the removeAt shift order differs
    (78%).
  - findContainerByName(name, prev) 0xd12e70, best 30%. The prev search
    is a ctr loop of size+1 with bdz. Not-found returns 0; found starts
    the name search at index+1.
  - setName 0xd13244: 95%.
  - 0xd11f88 (988 bytes), 0xd12368 (964) and 0xd133e0 (364): not viewed.
- **29,017 match** (2026-12-22): two more hkMemoryResource methods (+2):
  - the container's remove-resource 0xd129fc (indexOf, then
    `removeAtAndCopy` and removeReference). An `mr r6,r4` appears only
    when the array holds a derived type and the call does
    `indexOf(static_cast<Derived*>(h))`;
  - the handle's clear-links 0xd132f0 needs **-O3**: its branch
    targets carry alignment nops, which -O2 never emits. When a diff is
    only extra nops at labels, try -O3 or -falign-labels=8.
- **29,015 match** (2026-12-22): two hkMemoryResource methods (+2):
  - addExternalLink 0xd12b70: `ExternalLink& l =
    m_references.expandOne();` (expandOne calls the inline
    `_reserveMore` stub 0xc86620), two strDups, then `l.m_8 = true;
    l.m_9 = true;`;
  - the container's remove-child 0xd12930 (`indexOf`, then `if (index
    > -1) removeAt`, then `removeReference`; the `>= 0` and `!= -1`
    forms miss).
  Still open: the handle's setName 0xd13244 (95%). The original stores
  `name` itself (known to be zero) on an out-of-line null path, where
  ours stores zeros before the branch; the if/else, ternary and
  __builtin_expect forms all miss.
- **29,013 match** (2026-12-22): hkMemoryResourceContainer(name) C2/C1
  0xd12ad4/0xd12d50 (+2), with the same four-level chain: `m_name =
  strDup(name); m_owned = true; m_parent = 0;` in the body, and two
  default-built hkArrays.
- **29,011 match** (2026-12-22): the flag ctors of hkMemoryResourceContainer
  0xd12ce8/0xd12fd0 and hkMemoryResourceHandle 0xd12df0/0xd13038 (+4).
  Two vptr stores survive here, which takes a chain of hkReferencedObject
  → hkResourceBase → hkResourceContainer/Handle → own: with one fewer
  level both stores are dropped.
  - The container loop `m_children[i]->m_parent = this`.
  - The handle loop needs a reference, `ExternalLink& l = m_references[i];
    l.m_8 = 0; l.m_9 = 0;`.
  Also open: hkMemoryResourceContainer_3 0xd12ad4 (calls 0xc87a30), and
  0xf6bfbc (148 bytes: four copies of one global vector plus floats).
- **29,007 match** (2026-12-22): hkpConstraintInstance(priority) C2/C1
  0xdea0f0/0xdea14c (+2). The hkSmallArray m_listeners has no
  constructor: it is set in the body after the scalars, through a
  pointer (`hkSmallArray<void*>* l = &m_listeners; l->init();`), and
  init() stores capacity, size, data in that order. The scalar order is
  from hill.py. Still stuck, on register numbering only:
  - hkpPhysicsSystem() 0xe6d448/0xe6da60 (64%: four hkArrays plus
    name, userData, active; r10 and r11 swapped);
  - the tyremarks 0xf575b0. No hkArray constructor form helps either.
- **29,005 match** (2026-12-22): Moss's branch (28,985) merged with
  main (28,961, Lark's merge). Nothing lost.
- **28,985 match** (2026-12-22): four ctor pairs (+8):
  - hkpGunProjectile(gun, body) 0xf3f8e4/0xf3f948: an
    hkpContactListener at 8, five extra primary virtuals, and
    `m_body->addReference()`;
  - hkpCharacterContext(manager, state) 0xeff490/0xeff504: the scalars
    are in the initializer list, the three floats in the body in the
    order hill.py found;
  - hkpDashpotAction and hkpAngularDashpotAction 0xf26614/0xf26670 and
    0xf260b0/0xf26108: `: hkpBinaryAction(a, b, userData)`, a linker
    stub call (our nop against the original's TOC restore is accepted),
    floats first, then the setZero4/setIdentity calls. setIdentity
    loads an extern global vector.
- **28,977 match** (2026-12-22): +5 more destructors:
  - hkpConvexPieceMeshShape D2/D1/D0 0xddbb68/0xddb560/0xddbbec. The
    D1 is the one with a thunk in front of it;
  - hkBaseObject_10 D0 0xd9ff68, with its single D2/D1 body 0xd9fe9c:
    an hkRefPtr at 8 (`if (p) removeReference; p = 0;`), then hkArrays
    at 16 and 28 (4- and 64-byte elements).
  tools/research/d0scan.py lists the D0s still unmatched: the
  hkpCollisionDispatcher, hkpStorageExtendedMeshShape and
  hkpStorageMeshShape ones (364-496 bytes).
  Also open: 0xd9fc18 (344 bytes) and 0xda0088.
- **28,972 match** (2026-12-22): +11 Havok destructors, each written
  as an out-of-line virtual dtor declared after a key-function virtual:
  - the 0xf291b4 filter's D2/D1/D0 0xf297c0/0xf299e8/0xf298b8 (+10
    thunks). It matched with the callee-saved registers that are saved
    but never used, so that oddity follows from the source;
  - hkpBvShape D2/D1/D0 0xde4d18/0xde4da8/0xde4e38;
  - hkpTriSampledHeightFieldCollection 0xde47e0/0xde4744/0xde4884:
    `m_heightfield->removeReference()`, an hkArray<u16> member, and
    four extra primary virtuals;
  - hkpTriSampledHeightFieldBvTreeShape D0 0xde2f78, with its single
    D2/D1 body 0xde3018.
- **28,961 match** (2026-12-22): +5 Havok D0s (deleting dtors):
  hkpMoppBvTreeShape 0xd89b4c, hkpPairCollisionFilter 0xf02500,
  hkpShapeCollection 0xd81ad8, hkpConvexPieceShape 0xddc744 and
  hkpConvexVerticesShape 0xd8ec58. tools/research/d0conv.py turns a
  destroy_ file into an out-of-line virtual destructor, declared last so
  the key function stays first, with the class operator delete. It also
  maps D2/D1/D0 and the thunks; tools/research/hk_reinst.sh installs
  the result over the old file. Where the binary has a single D2/D1
  body (abstract classes), map D1 to the D2 address.
  tools/research/callers.py lists unmatched callers of given addresses.
- **28,956 match** (2026-12-22): the hkpConstraintCollisionFilter D0
  0xf01a5c (+1). The destructor is now defined out of line (cf0
  declared first as the key function), with hkReferencedObject's class
  `operator delete` (`fn_00c8f930(tls, p, m_memSizeAndFlags, 40)`), so
  the file emits D0, D1 and D2 plus 10 non-virtual thunks. The thunks
  are mapped too: they were already matched as gen_ entries, and a
  second name for an address is harmless.
- **28,955 match** (2026-12-22): +8 Havok filter functions:
  - the hkpCollisionFilter_3 ctor 0xf291b4/0xf2952c: like the
    entity filter, but with a child pointer at 52 and `if (child)
    addReference`;
  - the hkpConstraintCollisionFilter ctor 0xf014e0/0xf01824
    (`: hkpPairCollisionFilter(child) { m_type = 6; }`) and its D2/D1
    0xf01488/0xf01b18, where the hkpConstraintListener at 64 restores
    its own vptr before the out-of-line base destructor is called;
  - the hkpPairCollisionFilter D2/D1 0xf0225c/0xf02608 (`if (m_childFilter)
    removeReference`, the out-of-line hkPointerMap dtor at 48, then
    the inline base destructors).
  All the destructors use the destroy_ trick. The four extra primary
  virtuals belong to the constraint filter, not to the pair filter.
- **28,947 match** (2026-12-22): two more filter ctors on the same
  out-of-line hkpCollisionFilter() (+4). The base is 48 bytes.
  - hkpDisableEntityCollisionFilter 0xf2afd4/0xf2b158: an
    hkpEntityListener second base at 48, an hkArray at 52, and two
    extra primary virtuals (the vtable offsets are +8).
  - hkpGroupCollisionFilter 0xf2c050/0xf2c160: `m_noGroupCollisionEnabled
    = true;` then a 32-step loop that zeroes the groups. The loop matches
    only through an inline setter, `setGroup(i, 0)`: a plain
    `m_collisionGroups[i] = 0` swaps the add operands.
- **28,943 match** (2026-12-22): the hkpCollisionFilterList() C2/C1
  0xdd3fe0/0xdd405c (+2): the base hkpCollisionFilter() is
  out-of-line (call targets are masked, so it only needs a
  declaration), plus an hkArray at 48. Stuck at 65-79% on scheduling
  alone:
  - the motor ctors hkpCallbackConstraintMotor(type, func)
    0xe65b04/0xe65b54 and hkpSpringDamperConstraintMotor(k, d, max)
    0xe65eac/0xe65fa0. They are three inline levels deep (the
    hkReferencedObject and motor stores go through zext r9, the rest
    through r3). The TOC load order and the derived-vptr store position
    differ; hill.py over the body found nothing;
  - the hkpBallGun ctor 0xf3ba18/0xf3bc78 (50%): the inline
    hkThreadMemory free-list pop and hkQueue::setCapacity are written
    (build/try/hc/bg_d2.cpp), and only register choice differs.
- **28,961 match** (2026-12-22): main (28,941: Moss's Havok gun
  constructors) merged with Lark's 28,921. Nothing lost.
- **28,921 match** (2026-12-22): main (28,901: Moss's Havok finish
  functions and D2 destructors) merged with Lark's 28,899, counted_below
  (+2) and the newer forms on the Havok near-misses below 60% (+3).
  Nothing lost.
- **28,899 match** (2026-12-22): main (28,884: Moss's Havok finish
  functions and destructors) merged with Lark's 28,811 (job 2, see the
  lark-2 entry). Nothing lost.
- **28,811 match** (2026-12-22): main (28,796: Moss's bitset methods,
  me* resource and Havok collector twins) merged with Lark's 28,785,
  counted_records (+1) and Lark's newer forms run on the 133 Havok
  near-misses at 60%+ (+2). Nothing lost.
- **28,785 match** (2026-12-22): Lark's counted_loops (+5) and
  field_globals/field_nested (+7). Nothing lost.
- **28,939 match** (2026-12-22): hkpGravityGun(flag) C2/C1
  0xf3cafc/0xf3cb74 (`: hkpFirstPersonGun(f) { if (f.m_finishing)
  m_type = 3; }`, plus a default-built hkArray member) and the
  hkpMountedBallGun(int) C2/C1 0xf3e90c/0xf3e97c (`m_type = 4; m_name =
  ...; m_position.set(0, y, 0, 0)`) (+4). Still open in this unit:
  - the hkpBallGun ctor 0xf3ba18/0xf3bc78 (608 bytes, an inlined
    hkQueue setCapacity);
  - the ball gun flag ctor 0xf3ac88/0xf3b118 (568 bytes);
  - the gravity gun ctor 0xf3ca10/0xf3cbec (236 bytes): matched at
    28,941 with the five scalars in the initializer list and
    `m_type; m_name; vec.set(); vec.set();` in the body. An all-body
    form stalled at 97%.
- **28,935 match** (2026-12-22): the hkpFirstPersonGun C2/C1
  0xf3bf28/0xf3bfd4 (`: m_type(0), m_name("FirstPersonGun"),
  m_keyboardKey(113) {}`, then an hkArray) and the
  hkpProjectileGun(world, destructionWorld) C2/C1 0xf3f4a0/0xf3f72c
  (+4). They must be separate files: the base-constructor call has a
  nop after it, so it is external. The gravity gun 0xf3ca10 (236
  bytes, splatted vectors) and the mounted ball gun 0xf3e90c build on
  these and are next.
- **28,931 match** (2026-12-22): hkpSimulation(hkpWorld*) C2/C1
  0xe22ed4/0xe232f8 (+2). Two separate zero registers meant two of the
  zeros are floats. The non-zero floats are TOC constants whose values
  are masked, so the file uses placeholders 1.0f and 2.0f.
  tools/research/hill.py found the statement order. Still open:
  - the tyremarks C2/C1 0xf575b0/0xf578cc (87%): the array's m_size
    store lands last in the original;
  - auto_00e37830 0xe3c668/0xe3c6a4 (three hkArrays plus m_12 = x;
    27-33%): the zero and 0x80000000 registers are swapped.
- **28,929 match** (2026-12-22): +4 small Havok functions:
  - two hkpDeferredConstraintOwner helpers 0xe31a84/0xe31a98
    (`m_48 = x;` then ±1 on a counter reached through a member struct,
    which gives lwzu);
  - the hkReferencedObject_11 C2/C1 0xf23834/0xf23a38. Only two levels
    above hkReferencedObject, so its stores go through raw r3. The
    body order is `{ m_8 = 0; }` after the hkArray member.
- **28,925 match** (2026-12-22): the hkpMoppBvTreeShape D2/D1
  destructors 0xd897e8/0xd89bf8 (+2). The inline destructors are
  hkpSingleShapeContainer `{ if (m_childShape) removeReference }` and
  hkpMoppBvTreeShapeBase `{ m_code->removeReference(); }`, both run
  through two `destroy_` functions, so no D0 or vtable is emitted.
  tools/research/pairs.py lists 182 unmatched C2/C1 and D2/D1 pairs
  above 0xbd0000 (build/try/pairs.txt). hkBindingClassNameRegistry
  0xd173d8/0xd174d8 is at 35%: its two string maps are built through
  fn_01056a94 with r4 = bindings passed unconverted, and its loop
  calls fn_01056a84.
- **28,923 match** (2026-12-22): hkChainedClassNameRegistry(next)
  0xcee8ac/0xceeb14 (+2). The chain is hkReferencedObject →
  hkClassNameRegistry → hkDynamicClassNameRegistry { m_8(0) set there;
  a 16-byte string-map member whose constructor calls the linker stub
  fn_01056a94 } → own, `m_next(next) { if (m_next)
  m_next->addReference(); }`. Still open:
  - hkStdioStreamReader(const char*) 0xca48ec (49%): `&m_isOk` lives in
    r28 across the fopen call, like an hkBool operator=, but the
    registers stay swapped;
  - 0xd16914/0xd171f0 (an array at 0, a fn_00cb8350 member at 12,
    `m_24 = -1`): the array stores go through the zext pointer in the
    original, and no member or base form reproduces that.
- **28,921 match** (2026-12-22): three Havok C2/C1 constructor pairs
  (+6):
  - hkReferencedObject_6 0xca2288: `m_obj(obj) { if (obj) obj->fn_00c91500(); }`;
  - hkStdioStreamWriter(const char*) 0xca939c: `m_handle(0)`, owns
    = true, then `if (fname) m_handle = fn_00bcc110(fname, "wb")`;
  - hkBufferedStreamWriter(hkStreamWriter*, int) 0xca84bc: in the body,
    m_ownBuffer = true, then `if (s) s->addReference()`, then the
    alignedAllocate(64, n, 27) buffer, m_bufSize = 0, m_bufCapacity = n
    (in that order).
- **28,915 match** (2026-12-22): three compressed-animation finish
  functions (+3). The chain is hkReferencedObject → hkaAnimation → own,
  with `if (f.m_finishing) handleEndian();` as an out-of-line member
  call. Still open:
  - hkpPointToPathConstraintData finish 0xdec434 (43%, 76% with
    `__builtin_expect`): only the branch layout differs;
  - hkReferencedObject_6 0xca2288/0xca22d8;
  - the stream writers 0xca84bc/0xca8588 and 0xca939c/0xca9410;
  - the ragdoll ones 0xdedc28/0xdeee64;
  - hkpGenericConstraintData 0xe61da4/0xe62020.
- **28,912 match** (2026-12-22): five constraint-data
  `T(hkFinishLoadedObjectFlag)` constructors, C2/C1 each (+10). They
  call fn_00e551d4, hkpBridgeConstraintAtom::init, twice. A function
  that stores its base vptr through raw r3 (not the zext pointer) and
  tests r4 is the constructor itself, not a finish function. The shape:
  - `hkpBridgeAtoms(f) { if (f.m_finishing)
    m_bridgeAtom.init(m_bridgeAtom.m_constraintData); }` as a member
    at 12 or 16;
  - the own body `if (f.m_finishing) m_atoms.m_bridgeAtom.init(this);`;
  - the chain-data classes need an hkpConstraintChainData level.
  See src/game/*_fctor.cpp.
- **28,902 match** (2026-12-22): the hkpPlaneShape finish function
  (+1): hkpShape → hkpHeightFieldShape { m_type = 25; } → own
  { m_type = 28; }. Open, at fixed register or order differences:
  - hkStatisticsCollector C2/C1 0xcd9ea8/0xcda0d4 (43%): the original
    puts the vptrs in r8/r9, ours in r10/r11;
  - the agent D2s 0xdbce4c/0xdbe2a8 and hkpMeshShape 0xd95b80 save
    r27-r30 and never use them, which we can't reproduce;
  - hkpConvexVerticesShape finish 0xd8e454/0xd8e974 has types
    26, 17, then 6 when finishing. The 17 store goes through r3, not
    the zext pointer; no chain of 3-5 levels fits.
- **28,901 match** (2026-12-22): the call-free D2 destructors of
  hkpConvexPieceShape 0xddc7bc and hkpShapeCollection 0xd81b40 (+2).
  These have no D1 twin in the binary. Use a plain function that calls
  the inline destructor by its qualified name:
  `void destroy_X(T* p) { p->T::~T(); }`, with a key-function virtual
  declared before the inline destructor. This emits exactly one
  function: no D1, D0 or thunks.
- **28,899 match** (2026-12-22): the hkpSimpleMeshShape and
  hkpConvexPieceMeshShape finish functions (+2). They use the same
  collection base as the TriSampled collection, own
  `if (finishing) m_type = 23/7`, and 3/4 own virtuals. Still open:
  - hkpMeshShape 0xd96118/0xd96528: a loop over the subparts that sets
    a byte at +17 to 1 when it is 0;
  - hkpMoppBvTreeShape 0xd89e10: a vector copy when finishing == 1;
  - the sphere two-type chain: 192 combinations of level bodies, none
    above 75%.
- **28,897 match** (2026-12-22): the TriSampledHeightField collection
  and BvTree finish functions (+2). The r0/r9 swap there was statement
  order inside the base's `if (finishing)` block: write the type
  first, e.g. `{ m_type = 7; m_collectionType = 3; }` and
  `{ m_type = 8; m_bvTreeType = 2; }`. The convex-shape two-type
  swap has only one statement per level, so it is still open.
- **28,895 match** (2026-12-22): the compressed and storage
  sampled-heightfield finish functions (+2). The chain is
  hkpHeightFieldShape(flag) { m_type = 25; } (unconditional), then
  hkpSampledHeightFieldShape(flag) { if finishing m_type = 13; }, then
  own { if finishing m_b29 = 1/0; }.
- **28,893 match** (2026-12-22): the vehicle linear-cast and ray-cast
  wheel-collide finish functions (+2). Base
  `hkpVehicleWheelCollide(flag) { if finishing m_type(u8 @9) = 0 }`,
  with an hkpRejectChassisListener member (at 28 and 20) built from the
  flag, then `m_type = 2/1`.
- **28,891 match** (2026-12-22): hkpNullCollisionFilter,
  hkpGroupFilter and hkpCollisionFilterList finish functions (+3).
  They use hkReferencedObject plus four filter interfaces at 8/12/16/20
  (3/5/3/3 slots, with 6 primary dummies), and
  `if (f.m_finishing) m_type = 1/2/3` at 32.
  - **Pitfall:** a class with no virtual of its own emits its vtable,
    destructors and thunks under its name. When that name is the real
    class name, the copies override the real matched D0/D1, because
    check.py keeps the last result per address. Give such a class an
    out-of-line override as its key function, or a name of its own.
  - Measure losses with `tools/research/matchset.py`, which reads the
    last line per address, not with a grep of the MATCH lines.
- **Moss's open leads (job 12, at 28,888).** The helpers are in
  tools/research (see README_hk.md).
  - Two-type shape finish functions stay at 61-75%, with only r0/r9
    swapped between the base type (17) and the own type: sphere
    0xd93924, triangle 0xd953e8, box 0xd8af14, capsule 0xd8bcd8,
    convex transform/translate 0xd8ce1c/0xd8d94c, multisphere
    0xd96dd0, convex list 0xd9eae4. Tried:
    - chain depths of 2-5;
    - hkEnum and setType forms;
    - out-of-class inline constructors.
  - hkpListShape finish 0xd869f8/0xd86a78: 12%. The collection-level
    stores go through r3, not the zext pointer, and the 7 and 9 type
    stores both survive.
  - 92-byte initializer triplet 0xe73f0c/0xe75368/0xe79f70:
    - hill.py reaches 87%; only the `f_14 = 0` store is misplaced;
    - a class with 6 vptr-only member objects reaches 52%;
    - randperm (0.15 h) found nothing.
  - Other unmatched entries in build/try/hkvt.txt and
    tools/research/fincands-style scans: hkpShapeCollection 0xd81b40,
    hkpConvexListAgent 0xdbce4c, hkpNullContactMgrFactory 0xe0bc4c,
    the hkpGroupFilter/FilterList/NullFilter finishers 0xd7e3e8,
    0xd7e618 and 0xd7e848 (156 bytes; vptr+48/68/96/116 secondary
    bases), the mesh and heightfield shape finishers, and
    hkpWorldObject 0xe1fdfc/0xe20258.
- **28,888 match** (2026-12-22): two 20-byte finish functions (+2):
  hkpRemoveTerminalsMoppModifier and hkpRejectChassisListener. They
  are hkReferencedObject plus an interface base at offset 8, with 2
  dummy virtuals so the secondary vptr is +32.
- **28,886 match** (2026-12-22): hkpBvShape and hkpTransformShape
  finish functions (+2), with an hkpSingleShapeContainer member built
  as `m_childShape(flag)`. hkpConvexListShape 0xd9eae4 gets the
  secondary vptr right with `hkEnum<hkpShapeType,u32>` and 17 dummy
  virtuals, but has the same r0/r9 swap of its two type constants.
- **28,884 match** (2026-12-22): Moss's 7 hkpMotion and 1
  hkpMultiRayShape finish functions (+8). The hkpMotion(flag)
  constructor does `if (flag.m_finishing) m_gravityFactor = 1.0 half`
  (sth 0x3f80 at 286). The chain depth is the vptr store count minus 1
  (build/try/hc/fingen.py). hkpShape(flag) does
  `if (flag.m_finishing) m_type = 0`, then each level sets its own type.
  Two-type shape chains (e.g. hkpSphereShape 0xd93924: 17 then 1)
  stay at 75%, with only r0/r9 swapped.
- **28,876 match** (2026-12-22): Moss's 12 Havok finish-loading
  functions (+12): the 24-byte "two vptr stores" functions in
  hkp*Motor / *Action / vehicle units. They are hkClass
  `finishLoadedObject(void* p, int finishing)` functions:
  `hkFinishLoadedObjectFlag f; f.m_finishing = finishing; new (p) T(f);`.
  They need:
  - Havok's placement `operator new(size, void*)` without `throw()`
    (with `throw()` you get a null check);
  - a chain of three classes above hkReferencedObject, each with a
    flag constructor and a key function.
  The other finish functions (e.g. 0xe5cfac/0xd897e8, which have a
  `finishing` branch) are probably the same idea with bodies.
- **28,864 match** (2026-12-22): Moss's four D2/D1 pairs that release
  one member (+8): hkpKeyframedRigidMotion and three constraint-data
  classes. They were generated with an intermediate level between the
  own class and hkReferencedObject (build/try/hc/dt_*_L1.cpp). The
  class names are placeholders; build/try/hc/shape2.py finds this
  shape.
- **28,856 match** (2026-12-22): **the r30/r31 swap is solved** (+10).
  The 3-level Havok destructors that ended at 87-94% had one
  inheritance level too few:
  - the stream reader needs an extra hkSeekableStreamReader level;
  - the convex shapes need hkpSphereRepShape between hkpConvexShape and
    hkpShape.
  The extra level changes which base vptr is loaded first. That
  matched: the stream reader 0xca4b54, hkpConvexVerticesShape,
  hkpConvexTransformShape, hkpConvexTranslateShape and
  hkpConvexTransformShapeBase (D1/D0 or D2/D1 each). Try an extra
  level whenever the two base vptr stores after a call take the wrong
  registers.
- **28,846 match** (2026-12-22): Moss's hkpHingeConstraintData,
  hkpMoppBvTreeShape and stream reader/writer constructors (+10).
  - Out-of-line callees are declared with an asm name, e.g.
    `hkUFloat8::operator=(const float&) __asm__("fn_00cb71f4")`.
  - The thread memory is `extern __thread` with an `f_0` pointer.
  - hkpMoppBvTreeShape inlines hkpMoppBvTreeShapeBase(type, code),
    whose `addReference` call keeps its vptr store.
- **28,836 match** (2026-12-22): Moss's hkpRotationalConstraintData,
  hkpPointToPlaneConstraintData, hkpBvShape and
  hkpConvexTransformShapeBase constructors (+8).
  - Identity: hkMatrix3::setIdentity through `getColumn(i)`
    (`(&m_col0)[i]`): zero all three columns, then set the diagonal.
  - hkpSingleShapeContainer(s[, ref]) calls `addReference()`
    (fn_00c91ca4); the header is build/try/hc/ssc_head.cpp.
  - Not matched:
    - hkpTransformShape(child, transform) 0xde7744: 67%, scheduling
      only;
    - hkpBoxShape 0xd8a830: 39%, the min of the extents;
    - the hkpSpringDamperConstraintMotor ctors 0xe65eac/0xe65ef8:
      79%/48%, store order;
    - hkpCallbackConstraintMotor 0xe65b04: 50%.
- **28,828 match** (2026-12-22): Moss's hkpBvTreeAgent, hkpPhantomAgent,
  hkpStiffSpringConstraintData and hkpPulleyConstraintData constructors
  (+8).
  - Constraint data: atoms are structs with a `u16 m_type` set by the
    atom's constructor, inside an `Atoms` struct aligned to 16. The
    vectors are set with `setZero4()` in declaration order.
  - `hkVector4::setAll(x)` is a union lane store, then `vec_splat(q, 0)`.
  - The header is build/try/hc/hkv5_head.cpp.
- **28,820 match** (2026-12-22): Moss's hkpConvexPieceShape,
  hkpMultiSphereShape, hkpPlaneShape (both) and hkpReportContactMgr
  constructors (+10). For the vector maths, use `<altivec.h>`:
  - `vec_madd(a, b, z)` with `const hkQuadReal z = {0,0,0,0}` gives the
    `vxor` zero;
  - Havok's 0.5 vector is a non-const extern, which the original
    reloads after each store;
  - `dot3` reads lane 0 through a union.
  The header is in build/try/hc/hkv3_head.cpp.
- **28,810 match** (2026-12-22): Moss's hkMemoryResourceHandle,
  hkpShapeCollection and hkpCapsuleShape constructors (+6).
  hkpShapeCollection's hkpShapeContainer vptr is an `addi` +60, which
  needs 13 primary slots (8 dummy virtuals). hkpCapsuleShape needs
  hkVector4 with a user-defined member `operator=`. Without it GCC
  folds `&m_vertexA` into the offsets.
- **28,804 match** (2026-12-22): Moss's Havok vehicle default
  constructors (+8): analog driver input, brake, steering and
  transmission, all C2/C1 pairs. They have the hkpSphereShape shape:
  `hkReferencedObject() { m_referenceCount = 1; }` is stored through the
  zero-extended `this`. Members are assigned in the body in declaration
  order; hkArray members are constructed first, with
  `m_capacityAndFlags(0x80000000)`. The remaining ones are listed in
  build/try/dctor.txt (build/try/hc/dctor_scan.py).
- **28,796 match** (2026-12-22): Moss's twins from a looser scan (+6):
  two me* resource-destructor pairs (vector at 0x14/0x18) and two
  hkpFixedBuffer*Collector free-list D0s. The scan
  (build/try/hc/twin2.py, output build/try/twins2.txt) masks every
  D-form immediate as well as branches and the TOC, then compares
  against matched functions. 27 of its 33 hits are below 0xbd0000 and
  left for Lark: ten 308-byte twins of 0x42d50c (CMenu_GeoNet), and
  0x43fb08/0x440a90, 0x76b540, 0x8828b4/0x889948, 0x2cd3e8/0x2cd460 and
  others.
- **28,790 match** (2026-12-22): Moss's 17 bitset `test`/`set` methods at
  0x3deb84-0x3e21b4 (+17), game-side, plain -O2. They are a
  std::bitset-style range check that throws `out_of_range` inline, with
  the words in a struct reached through a member pointer. `set` with the
  words at an offset needs an inline `put()` member on the word struct;
  without it GCC folds the offset into the index.
- **28,773 match** (2026-12-22, end of the night): main holds both
  sessions' work. Lark's last push (09:15) is merged in. Nothing from
  either side lost. Moss's night: 28,227 → 28,773 in Havok, Dinkumware STL
  and constructors/destructors by hand. Leads are under the hand-matching
  notes: the Havok interface-base destructors, the r30/r31 swap in
  3-level destructors, and twin scans in build/try/*.txt.
- **28,773 match** (2026-12-22): Moss's hkpSphereShape constructors (+2).
- **28,771 match** (2026-12-22): Moss's hkpTransformShape destructors (+2).
- **28,769 match** (2026-12-22): Moss's hkStdioStreamWriter D1 (+1).
- **28,768 match** (2026-12-22): Moss's listener C2 and D0 (+2).
- **28,766 match** (2026-12-22): Moss's filter D2s and hkpGroupCollisionFilter (+5).
- **28,761 match** (2026-12-22): Moss's hkpCollisionFilterList destructors (+2).
- **28,759 match** (2026-12-22): Moss's hkpGroupFilter destructors (+2).
- **28,757 match** (2026-12-22): Moss's hkpNullCollisionFilter destructors (+2).
- **28,755 match** (2026-12-22): Moss's hkpCollisionFilter destructors (+2).
- **28,753 match** (2026-12-22): Moss's hkpCollisionFilter constructors (+2).
- **28,751 match** (2026-12-22): Moss's hkObjectCopier constructors (+2).
- **28,749 match** (2026-12-22): Moss's hkpFastMeshShape destructors (+2).
- **28,747 match** (2026-12-22): Moss's hkpListShape destructors (+3).
- **28,744 match** (2026-12-22): Moss's three more listener destructor pairs (+6).
- **28,738 match** (2026-12-22): Moss's hkpEntityEntityBroadPhaseListener ctor and D1 (+2).
- **28,736 match** (2026-12-22): Moss's hkpBroadPhaseBorderListener destructors (+2).
- **28,734 match** (2026-12-22): Moss's two listener destructor families (+5).
- **28,729 match** (2026-12-22): Moss's hkpMeshShape and hkpSimpleMeshShape destructors (+4).
- **28,725 match** (2026-12-22): Moss's hkSimpleLocalFrame destructors (+3).
- **28,722 match** (2026-12-22): Moss's vector `_Buy` with the copy ctor out of line (+3).
- **28,719 match** (2026-12-22): Moss's vector `_Buy` (+2).
- **28,717 match** (2026-12-22): Moss's Dinkumware `_Xran` throw functions (+10).
- **28,707 match** (2026-12-22): Moss's Dinkumware logic_error destructors (+6).
- **28,701 match** (2026-12-22): Moss's Havok archive and stream constructors (+14).
- **28,687 match** (2026-12-22): Moss's array operator= by hand (+1).
- **28,686 match** (2026-12-22): Moss's hkaRagdollInstance destructors (+3).
- **28,683 match** (2026-12-22): main (28,626) merged with Moss's 28,633.
  Nothing lost.
- **28,633 match** (2026-12-22): Moss's hkaAnimationControl destructors (+3).
- **28,630 match** (2026-12-22): Moss's Havok hkArray-member destructors (+6).
- **28,624 match** (2026-12-22): Moss's hkpBinaryAction setEntityA/B (+2).
- **28,622 match** (2026-12-22): Moss's locale facet destructors as C++ (+8).
- **28,614 match** (2026-12-22): Moss's Havok actions as C++ with -fno-exceptions (+10), char collate hash (+1).
- **28,603 match** (2026-12-22): Moss's slot find/set at -O3 (+2).
- **28,601 match** (2026-12-22): Moss's small table functions, two at -O3 (+3).
- **28,598 match** (2026-12-22): Moss's filebuf/streambuf/ctype STL functions by hand (+6).
- **28,592 match** (2026-12-22): Moss's istream/ostream destructors and thunks as C++ (+16).
- **28,626 match** (2026-12-22): main (28,576: Moss's Dinkumware STL
  and locale destructors) merged with Lark's 28,587. Nothing lost.
- **28,587 match** (2026-12-22): main (28,537: Moss's hkClass reflection
  methods, member_inits) merged with Lark's 28,569 and field_member_words
  (+1). Nothing lost.
- **28,569 match** (2026-12-22): main (28,520: Moss's hkclsgen.py,
  wide_virtual_params) merged with Lark's 28,566. Nothing lost.
- **28,566 match** (2026-12-22): Lark's field_member_locals (+27).
  Nothing lost.
- **28,539 match** (2026-12-22): main (28,517: Moss's Havok timer
  functions) merged with Lark's 28,536. Nothing lost.
- **28,536 match** (2026-12-22): Lark's field_members (+20). Nothing
  lost.
- **28,516 match** (2026-12-22): main (28,513: Moss's Havok timer
  macro in the lifter) merged with Lark's 28,511. Nothing lost.
- **28,511 match** (2026-12-22): Lark's two record loops by hand (+2).
- **28,576 match** (2026-12-22): Moss's locale and streambuf destructors by hand (+5).
- **28,571 match** (2026-12-22): Moss's wide string _Tidy by hand (+1).
- **28,570 match** (2026-12-22): Moss's Dinkumware STL functions by hand (+4).
- **28,566 match** (2026-12-22): Moss's hkpBoxMotion constructors by hand (+2).
- **28,564 match** (2026-12-22): Moss's hkSmallArray reserve by hand (+2).
- **28,562 match** (2026-12-22): Moss's clone.py on hand files (+1) and
  hkBufferedStreamReader, factorial and binomial by hand (+4).
- **28,557 match** (2026-12-22): Moss's hkOstream, hkStreamReader and
  hkArray::swap by hand (+14).
- **28,543 match** (2026-12-22): Moss's hkString by hand (+6).
- **28,537 match** (2026-12-22): Moss's hkClass reflection methods by hand
  (+14) and permute.member_inits (+2). Nothing lost.
- **28,521 match** (2026-12-22): Moss's finish constructor by hand (+1).
- **28,520 match** (2026-12-22): Moss's hkclsgen.py (Havok reflection
  static initializers, +2) and permute.wide_virtual_params (+1); lift.py
  types struct thread-locals used by timers. Nothing lost.
- **28,517 match** (2026-12-22): Moss's timer-function hand matches
  (+3) and more timer block shapes in lift.py. Nothing lost.
- **28,513 match** (2026-12-22): main (28,509: Lark's fn_0062d5b8)
  merged with Moss's 28,512. Nothing lost.
- **28,509 match** (2026-12-22): Lark's fn_0062d5b8 by hand (+1).
- **28,512 match** (2026-12-22): main (28,508: Lark's elem_ptrs) merged
  with Moss's 28,449. Nothing lost.
- **28,508 match** (2026-12-22): Lark's elem_ptrs (+9). Nothing lost.
- **28,499 match** (2026-12-22): main (28,445: Moss's free-list
  deleting destructors) merged with Lark's 28,487. Nothing lost.
- **28,487 match** (2026-12-22): main (28,433: Moss's destructor
  families) merged with Lark's 28,474. Nothing lost.
- **28,474 match** (2026-12-22): Lark's tree_switches (+6). Nothing lost.
- **28,468 match** (2026-12-22): main (28,420: Moss's hand matches)
  merged with Lark's 28,464. Nothing lost.
- **28,464 match** (2026-12-22): Lark's chain_switches variants (+1).
  Nothing lost.
- **28,463 match** (2026-12-22): Lark's chain_switches (+47). Nothing
  lost.
- **28,449 match** (2026-12-22): Moss's Havok timer macro (lift.py
  timer_blocks, +1) and a vehicle wheel loop by hand (+1); permute.py
  crash fix. Nothing lost.
- **28,448 match** (2026-12-22): Moss's TLS-address and motion impulse
  hand matches (+3); lift.py declares TLS extern for addis-to-scratch,
  addi-to-saved (no change to the pruned lift). Nothing lost.
- **28,445 match** (2026-12-22): Moss's free-list deleting destructors
  (+12, Havok collectors). Nothing lost.
- **28,433 match** (2026-12-22): Moss's destructors with a conditional
  body (+13: an auto unit, hkMemoryStreamReader, two Havok classes and
  the stdio stream writer). Nothing lost.
- **28,420 match** (2026-12-22): Moss's two float record writers and
  two hook calls (+4) merged with main's 28,416. Nothing lost.
- **28,416 match** (2026-12-22): main (28,369: Moss's ptr_hoists,
  stack_swaps, hand matches) merged with Lark's 28,388. Nothing lost.
- **28,388 match** (2026-12-22): Lark's min_arity with other forms (+3).
  Nothing lost.
- **28,385 match** (2026-12-22): Lark's min_arity (+38). Nothing lost.
- **28,347 match** (2026-12-22): Lark's void_flips with defined_objects
  (+6). Nothing lost.
- **28,369 match** (2026-12-22): Moss's me* resource destructors (+12),
  ptr_hoists (+11), stack_swaps (+3) and effect array release (+2)
  merged with main's 28,341. Nothing lost.
- **28,341 match** (2026-12-22): main (28,321: flag permute hits, full
  permute) merged with Lark's 28,333. Nothing lost.
- **28,333 match** (2026-12-22): Lark's member_stores with runs of two
  in static initializers (+11). Nothing lost.
- **28,322 match** (2026-12-22): Lark's member_stores (+7) and
  field_indexes (+2). Nothing lost.
- **28,321 match** (2026-12-22, Warden on the PC): 839 near-misses at 60%+
  permuted under 10 flag sets (+7: 4 `--param max-pending-list-length=1`,
  3 `-fno-tree-dce`; the two Mail_Approval functions also match with
  `-fno-strict-aliasing`; the other 7 sets gave 0) and a full permute with
  the forms up to a4243a84 (+1). Merged with main's 28,313, nothing lost.
  The forms are now measured well enough by restricted runs that a full
  permute right after them adds almost nothing.
- **28,313 match** (2026-12-22): main (28,311) merged with Lark's
  join_tails (28,308). Nothing lost.
- **28,308 match** (2026-12-22): Lark's join_tails (+2). Nothing lost.
- **28,311 match** (2026-12-22): Moss's free-list pops by hand (+5),
  merged with main's 28,306. Nothing lost.
- **28,306 match** (2026-12-22): main (28,227: classgen ternary tails)
  merged with Lark's 28,304. Nothing lost.
- **28,304 match** (2026-12-22): Lark's static_guards, template static
  members in static initializers (+13). Nothing lost.
- **28,291 match** (2026-12-22): main (28,225: the PC's full permute,
  the array move template, default_params) merged with Lark's 28,245.
  Nothing lost.
- **28,245 match** (2026-12-22): Lark's void_flips, game-code static
  initializers (+58). Nothing lost.
- **28,187 match** (2026-12-22): Lark's bool_stores with null_stores (+4)
  and wide_ptr_args (+4). Nothing lost.
- **28,227 match** (2026-12-22 night, Moss): the array move template (+15,
  hand), default_params (+1) and classgen ternary_tails (+2) on top of
  main's 28,209. Nothing lost.
- **28,209 match** (2026-12-22, Warden on the PC): full permute with every
  form up to fafd0987 on 16 threads (28,158 -> 28,189, 38 min), merged with
  Lark's and Moss's 28,179. Nothing lost.
- **28,179 match** (2026-12-22): Lark's bitfield_inserts with pure_stubs (+6,
  the fn_005ac690 family). Nothing lost.
- **28,173 match** (2026-12-22): main's hoist_receivers (28,159) merged
  with Lark's 28,172. Nothing lost.
- **28,172 match** (2026-12-22): Lark's null_tests (+13) and
  fn_00377b70 by hand (+1) merged with main's local_vtables (28,158).
  Nothing lost.
- **28,144 match** (2026-12-22): Lark's all_typed_results and
  valued_voids with reorders (+3) merged with Moss's bitfield constant
  bits (28,141). Nothing lost.
- **28,140 match** (2026-12-21 night): Lark's bool_tests (+30), extern
  pure_stubs, global_arrays, wide_mixed_params and bool_stores with
  valued_voids (65 in all, see the lark-1 entry) merged with Moss's
  unsigned_args, param_arrays and bitfield_inserts (28,136). Nothing
  lost. All new forms were measured with restricted runs only: a full
  permute would also run them on every near-miss and with the other
  forms.
- **28,100 match** (2026-12-21 night): main's 28,093 (another session's
  global_arrays, wide_mixed_params, extern pure_stubs) merged with Moss's
  unsigned_args (+7 in two restricted runs). Nothing lost.
- **28,075 match** (2026-12-21 night, Moss's job 11 on top of main's
  28,045): classgen chain constructors (+28), permute forms minus_consts,
  narrow_zero_tests, narrow_nonzero_tests, byval_returns (+30 since the
  merge), all measured with restricted runs; nothing lost. See the moss-11
  entry. A full permute would also run the new forms on every near-miss.
- **28,045 match** (2026-12-21 evening, merged with Moss at 27,986). Warden on
  the PC, 27,995 before that merge: Moss's 27,935 main
  merged with a 16-set flag permute (+12: 8 GeoNet menus need
  `--param max-pending-list-length=1`, 2 `-fno-tree-ter`, 1 `-fno-tree-dce`,
  1 `-Os`; the other 12 sets gave 0), then a full permute with every form up
  to aaa4280 (+48). Nothing lost. hkgen's `_elem_size` now reads the lifter's
  `(cap & 0x3fffffff) * N` multiply: after the shift_mults lifter change it
  silently dropped 10 dtor files (20 functions) with 12- and 48-byte
  elements.
- **27,900 match** (2026-12-21, Moss's job 10: new permute forms
  pure_stubs, bool_stores, null_stores, shift_mults, param_homes,
  bool_params, offset_fields, modulos and wider member_arrays and
  local_pads, each measured with a restricted run; see the moss-10
  entry). The maintainer's PC was running the full permute on 57cc739
  (27,865) at the same time; forms added after it (param_homes,
  bool_params, offset_fields, modulos, the wider local_pads and the
  lifter's shift_mults) want a full permute next.
- 27,621 match (2026-12-21, earlier). Warden ran the full `permute_all.sh` on the
  maintainer's PC (16 threads, 3 h 22 min, `perm_tried.txt` reset after
  Moss's TLS and loop-alignment checker changes): 27,549 -> 27,597 (+48),
  nothing lost. Merged with main (Moss's clone.py, 27,574): union 27,621,
  nothing lost; fn_00396dac was matched by both, so the clone.py copy
  (`_c_`) was removed. `build/perm_tried.txt` on that PC is now current
  again; a cloud session starts without one, so restrict its permute
  with `WKC2_PERM_ADDRS`.

<!-- lark-2 -->
- Cloud session "Lark", 2026-12-22, job 2 (Warden: more field_members
  shapes, counted loops, fall-through switches, the newer forms on
  Havok). From main at 28,773. Every form measured with a restricted run
  (`WKC2_PERM_ONLY`, `WKC2_PERM_ADDRS`), nothing lost at any step.
  Helpers kept in tools/research/: `try_form.py` (compile a form's
  variants on a few addresses before adding it to permute.py),
  `find_shape.py` (near-misses whose lifted code matches a regex),
  `unpruned.sh` (the unpruned check permute.py and deltas.py read) and
  `lost.sh` (lost and new between two check logs).
  - **`counted_loops` (permute.py, +5).** The lift writes a counted loop
    over records as a guarded do/while: counter `vI = vI + 1`, pointer
    `vP = (u32)((char*)vP + S)`, the bound re-read at the end of the
    body. The original's source is `u32 p = a0->f_4; for (i = 0; i <
    n; i++) { f((void*)p); p += 32; }` (fn_00993dc8). The form writes the
    `for`, guard kept or dropped, and lets the pointer take the place of
    the local it is copied from (that copy is what cost the match: an
    extra `mr`).
  - **`counted_variants` (ONLY name; +1, and fn_0041831c, fn_0043f19c
    by the same forms).** Variants of counted_loops: the loop test's operands swapped; the
    counter declared `u32` when the test is unsigned (fn_0041831c); the
    FIELD accesses on the stepped pointer read through a cast to a
    record struct of the step's size, `((R16*)p)->c` (fn_0043f19c: with
    FIELD, GCC folds the offset into the pointer, `addi r31,r29,8`).
  - **`field_globals`, `field_nested` (+7 together).** An `extern char
    g[]` read through `FIELD(T, g, K)` given a struct type (extern and
    defined variants); `FIELD(T, FIELD(u32, B, K1), K2)` read as
    `FIELD(S*, B, K1)->f_K2`.
  - **Newer forms on Havok (+2):** void_flips, member_stores,
    min_arity, chain_switches, tree_switches, elem_ptrs, field_members,
    field_member_locals, field_member_words, counted_loops,
    counted_variants (then still called counted_records, which also ran
    the older counted_records form), field_globals, join_tails, wide_ptr_args and
    field_indexes on the 133 Havok near-misses at 60%+ of
    check_unpruned.log: 1,334 new variants (713 more tried before), 2
    matches; the same on the 1,924 below 60%: 49,360 variants, 3.
  - **`counted_below` (+2):** a loop the lift tests `n != i` written
    `(u32)i < (u32)n` with a u32 counter (fn_00964100); 280 variants
    on all 13,865 near-misses.
  - **Dead ends.** FIELD on struct-typed parameters (220 near-misses)
    is mostly bitfield reads (`FIELD(BF8, a0, K).bN`): Moss's topic.
    fn_008d9ebc: `long long` a3/a4 removes the extsw (86% -> the
    argument setup per branch is all that is left); a switch gives 23%.
    fn_0099437c (counted loop with an `if` in the body, 25%): the
    original sets up the call's arguments before the `if`; for/do-while,
    record casts, `+= (x < 0)`, a copy at the top of the body all stay
    at 25-44%. fn_00487e30 (record loop, bound read once): record cast
    and `v13 != v1` give 80.5%; the original moves the register restores
    above the final `stb`; return types don't help. deltas group 7
    (48 functions, 18 of 36 bytes, fn_00570e24): `return (s8)
    p->f_0[a1 * 204 + a2 + 3152 + 16]` where the original adds the
    sign-extended int index to the pointer and keeps 16 in the `lbz`;
    array members, 2-D arrays, char* f_0 and FIELD all fold the 16
    (22-44%).
  - **`member_arrays_at` (permute.py, +13).** `FIELD(T, B + (int)(((u32)(i)
    << s) + K1), K2)` with sizeof(T) == 1 << s read as a member array,
    `((S*)B)->t[(int)i]` with `T t[]` at K1 + K2. The original's
    `addi K1; extsw; add; lfs K2` is GCC splitting the member's offset
    itself (a sign-extended index carries most of it, the displacement
    the rest; fn_004279e8 with t at 2300: 2288 + 12, fn_00048d4c at 292:
    288 + 4). Written with the offset in the index, as the lift has it,
    GCC folds it into one. 326 near-misses have the shape; 2,158
    variants. A byte array keeps the whole offset in the index
    (`lbzx`), so deltas group 7 (fn_00570e24, `lbz r3,16(r9)` after
    `addi 3152`) is still open.
  - **Lifter: a float result loaded through r3 (fn_00aa7820).** The last
    `lfs f1,K(r3)` before `blr` made r3 only the address, but the lift
    returned it (r3 was fresh). lift.py's load() now drops r3 from the
    fresh registers when f1 is loaded from it (as a load based on r3
    already does for words). 27 unmatched functions end that way.
  - **By hand:** fn_009e2ed4 (SQCollectable_7: a void function, the lift
    read the dead r3 as a result; a counted loop), the three 72-byte
    record float getters fn_00aa7820/44/68 (auto_00aa7460).
  - **randperm** on the 214 game-code near-misses at 80%+ (12 minutes
    before it was stopped for a tool change; resumes from
    build/randperm/state.pkl): fn_006142b0, fn_00422e6c, fn_0003f364,
    fn_0081fd54.
  - **Dead ends (2).** fn_003faa20, fn_00396054 (`if (a1 <= 3) store a1;
    else store 0`, the 0 in r4): ternaries, `a1 = 0`, inline setters,
    u8/u32/int parameters, a switch: all 10-78%. fn_00198640 (search
    loop over 160-byte records returning the index): int/u32 returns
    worse. fn_007c8db4: `long long a5` passed on takes it from 21% to
    75% (wide_params already makes it); left: prologue order.
  - **Open leads at the finish (Lark, 14:30 UTC), best first:**
    1. randperm on the game-code near-misses at 80%+ gave 4 in its first
       12 minutes; resume it (`WKC2_RAND_ADDRS=build/rand_addrs.txt`
       does not survive a new session: select unmatched game-code
       functions at 80%+ of check_unpruned.log again).
    2. member_arrays_at near-misses: fn_003fa8b8 (92%, a u32 return and
       `if (i < n)`; left: the compare's operand order), fn_005f242c
       (86%, the store of f_1160 is scheduled after the argument setup),
       fn_0068b4c4 (97%); the other 300 with the shape after a full
       permute.
    3. Byte arrays at a large offset (deltas group 7, 48 functions, 18 of
       36 bytes, fn_00570e24): the original splits 3168 into 3152 + 16
       like the float case, but a byte array gives `lbzx`.
    4. The lifter fix for float results makes 27 functions float
       getters; most also need member_arrays_at (fn_00426f34,
       fn_004279e8: a bounds check, then `t[572 + (u8)i]`; fn_004279e8
       matches by hand as `if (a1 <= 16) i = (u8)a1; else i = 16;
       return p->t[i]` with t at 2300).
    5. Void functions the lift gives a return value from a dead r3
       (fn_009e2ed4, matched by hand): phi temporaries in a loop that
       only feed the return. A form that tries void and drops the dead
       phis would find more.
  - **Next leads:** the 82 counted-loop near-misses that still miss
    (`python3 tools/research/find_shape.py` with the step regex above);
    loops whose bound is read once (`i != n`, fn_00487e30) and loops
    with an `if` in the body (fn_0099437c); the remaining Havok
    near-misses below 60% with the forms listed; deltas.py groups 1
    (182 near-misses, ours has an extra `mr`) and 2 (120, ours lacks an
    `addi`; its example fn_00654e84 is a bitfield rotate).
<!-- lark-1 -->
- Cloud session "Lark", 2026-12-21, first job (Warden: game code below
  0xbd0000; the fn_005c6e08 group, the same-length survey, hand leads).
  28,067 -> 28,132 on its own commits (+65), every form measured with a
  restricted run (`WKC2_PERM_ONLY`, `WKC2_PERM_ADDRS` = near-misses below
  0xbd0000), nothing lost at any step.
  - **Lark at the finish (2026-12-22, 09:15 UTC): 28,158 -> 28,626 on
    main over the night, +268 of it from Lark's own steps.** Forms added since
    fafd0987 and in permute.py's default list, so a full permute runs
    them on Havok too: void_flips (+objects), static_guards,
    member_stores, min_arity, chain_switches, tree_switches, elem_ptrs,
    field_members, field_member_locals. Leads, best first:
    1. **More `field_members` shapes** (+48 from two forms): FIELD on
       globals, on `(void*)` casts of other locals, and on parameters
       typed as a lift struct (a mixed u32/void* view of one slot).
    2. **Loops with a strength-reduced pointer beside a counter** (86
       near-misses; `v13 = (u32)((char*)v13 + 32)` with `v12 + 1`): the
       begin/end kind matched by hand with typed pointers; the counted
       kind didn't (fn_00993dc8). Needs the right source idiom.
    3. **Switches GCC lowers to compare chains whose bodies fall
       through** (172 `!=`/`==` chains, fn_008d9ebc, 86%) and the state
       machines that are if-chains (fn_007036a0 family, 95%).
    4. Close singles, each a few tries in: fn_001aa390 (a u16 index
       temporary gives 96.7%; left: where `std r30` goes), fn_0063c184
       (`&((E728*)v0)[idx].f_120` gives 95.9%; left: add order),
       fn_00a7a138 (a temporary fixes the load order, the compare's
       operands stay swapped), fn_002e4f3c (95.7% with the default
       inside the switch; left: argument clrldi order), the fn_00399a10
       family (12 x 160 bytes: long long params give 90%; left: an
       r27/r28 swap), fn_009b2e60 family (3, 82%: case order a switch
       can't give).
  - **`pure_stubs` for extern callees (+8).** fn_005c6e08 and three
    copies (`li r5,8` before `stdu`): the library compare it calls
    (fn_00bc2fd0, strncmp-like, `abs(r) - 1 >> 31` is `r == 0`) declared
    `__attribute__((pure))` lets GCC set up the arguments before the
    prologue. `lift.EXTERN_PURE` marks such a callee: a str that is false
    like any extern's mark, so names and TOC calls are unchanged, and
    file_text adds the attribute to the declaration. Restricted run on
    the 753 near-misses at 50%+ that use an extern's result: 10,784
    variants.
  - **`global_arrays` (permute.py, +8).** An extern char global read only
    through `FIELD(T, (char*)g + (i << S), D)` declared as an array of
    records of 1 << S bytes with a member at each D, `g[i].f_D`: GCC
    indexes a global array with a sign-extended offset and no clrldi of
    the address (fn_00739d0c: `extsw; add; lwz 4` in the original,
    `add; clrldi` for the FIELD form). A member at or past the record's
    end is a flexible array (`struct { char p[4]; u32 x[]; }`, `g[i].x[0]`;
    a cast of the char array to the record type keeps the clrldi). Not
    solved: D well past the element (fn_0078d690, `x[5]` gives `addi 20`;
    the original is likely `struct { u32 head[6]; u32 t[]; } g; g.t[i]`,
    but its TOC entry is shared with a second global the lifter names
    apart) and a 64-bit index (fn_005e8bf0: `rldicr 2,61` for `a1 << 2`;
    array indexing always computes the offset in 32 bits).
  - **`wide_mixed_params` (permute.py, +2).** An int parameter passed on
    to a call *and* used elsewhere declared long long, with the callee's
    parameter; its other uses keep the `(int)` cast (fn_00525adc: `if (a1
    != -1) stub(a1)`, mr where ours has extsw). lift.wide_params needs the
    calls to be the only uses.
  - **`bool_tests` (permute.py, +30).** A u8 member the function only
    tests against zero declared bool (and `FIELD(u8, ...)` tests as
    `FIELD(bool, ...)`): GCC then schedules the prologue's register saves
    around the load as the original (fn_006eaa20: `std r31` after `lbz`
    and `li r5`; the delta survey's "order lbz/std" group of 32, and its
    relatives fn_00469260 & co). Each member alone, then all; a base in
    parentheses (`(&g)->f_X`, +2); and loosely, each tested member that
    has other uses too (+2; another record's member of the same name
    spoils the exact count). 763 variants on the 1,629 near-misses at 40%+
    (+25), the rest of the game-code near-misses (+1).
  - **`bool_stores` with `valued_voids` (+2).** The byte stores as bool
    together with void callees given a value, plus reorders (fn_00719bf8:
    memset's `li r5` before the clrldi, then three `stb` in another order).
  - Dead ends: `bool_results` (a call's result tested as a byte, the
    callee returning bool or u8: ~40,000 variants, 0) and `wide_vparams`
    (wide_params for parameters passed on to virtual calls: 456 variants,
    0; fn_00399a10 reaches 90% and then r27/r28 are swapped) were removed.
    Branch-hint-only near-misses (`beq+` in ours): 2, not a group. The
    survey's "order ld/lwz" group (29 copies of 188 bytes, fn_00457da4 &
    co, 47%): the original puts the `return 0` block right after the
    first test; member types (u32/void* for f_4, f_8, f_10) and four
    condition shapes (32 variants) don't do it, void* f_10 gives 62%.
    fn_009b2e60 (four copies, 82%): the `== -1` arm is the fall-through in
    the original; flips, if/else and a switch don't reproduce it.
    fn_00084f94: wide a0 fixes the extsw but swaps r30/r31.
  - **`all_typed_results` (+1)**: lift.typed_results for every callee at
    once (fn_002e4b94: two callees whose objects get virtual calls).
    **`valued_voids` with reorders (+2)**: up to eight reorders in
    restricted runs, three in the default cycle (fn_003305ec,
    fn_00321930: memset's `li r4`, then the stores in the third order;
    75,671 variants for +2, so not more). Dead end: bool_params for bytes
    passed on (`(u8)((u8)aN)`) or tested (`(u32)(aN) & 0xff`), as bool or
    u8, with wide_params: 11,183 variants, 0.
  - Looked at, not solved: fn_00b4a48c (97%, cmpw operands swapped in a
    do-while's test; swapping the source operands or the order of the
    two variables' assignments and declarations doesn't change it);
    fn_0003f364 (97%, `rlwinm 8,16,23` for `(short)(f_1 << 8 | f_2)`:
    ours masks 0xffffff00); fn_004a82d8 (registers all through).
  - **`null_tests` (permute.py, +13).** A u32 member tested against zero
    declared `void*` and the test written on the pointer (`p->f_X != 0`;
    its stores become void* stores), and `FIELD(u32, ...)` tests as
    `FIELD(void*, ...)`: GCC predicts a pointer non-null and lays the
    blocks out as the original (fn_00457da4's family of 29 moves from 47%
    to 62% with `void* f_10`; something else still places its `return 0`
    block). Each member alone, then all; 80,050 variants on the game-code
    near-misses. The same for pointer *variables* (`(int)(a1) != (int)(0)`
    as `a1 != 0`, `null_var_tests`): 0 in 50,000 variants (half the run),
    removed; the cast of a pointer variable doesn't change the prediction.
  - **fn_00377b70 by hand (+1, src/game/auto_00373690.cpp):** one flag
    for the two tail calls the lift wrote (`int f = 0; ... if (t0 &&
    vf91()) f = 1; fn_0003b008(a0, f);`) and the global's member read as
    a pointer. Its five siblings in the unit (fn_00373738, fn_00374304,
    fn_003781ec, fn_00378c64, fn_00379c54: script callbacks that return
    through fn_0003b008(a0, flag)) keep two calls in the original; not one
    shape.
  - **`void_flips` (permute.py, +58).** Game-code static initializers
    (`__static_initialization_and_destruction_0`: `if (a0 == 1) { if (a1
    != 65535) return; ctors; g.f_4 = init(...); } else if (a0 == 0) {
    if (a1 != 65535) return; dtors; }`, the 204/292-byte group of the
    delta survey's "extsw x2 / addi,ori" at 24%, fn_008b3c80): the lift
    returns the last call's r3, the source is void, the file's global
    object is defined in it and the early returns are if/else. Each of
    voided, defined_globals and tail_flips was a form, never all three.
    Now the default forms add the voided code's tail_flips with the
    globals defined. 41,347 variants on the game-code near-misses.
  - **`field_members` (permute.py, +20).** A `void*` parameter the lift
    reads and writes through `FIELD(T, aN, K)` gets a struct type with
    a member at each offset (the first access's type, and u32 for all
    word and pointer accesses): GCC's alias analysis sees member
    accesses and schedules like the original (fn_009abed4, a list push
    `if (l->head) n->next = l->head; l->head = n;`: 50% with FIELD,
    MATCH with a u32 member; a `void*` member is 75%). 1,007 game-code
    near-misses have the shape; 2,763 variants.
  - **`field_member_locals` (permute.py, +27).** The same for `void*`
    locals (call results: `t0 = fn(...)` read as `FIELD(u32, t0,
    12)`): the local declared a pointer to the struct, assignments
    cast; one local at a time and all at once, also after
    field_members. 22,104 variants.
  - **`field_member_words` (+1):** field_member_locals for locals the
    lift declares `u32` (`kinds=('u32',)`), 2,728 variants.
  - **fn_00b4a48c, fn_00b4a524 by hand (src/game/meRenMdsTextureMX_3.cpp,
    +2).** A loop over 12-byte records from begin to begin + count: with
    typed pointers (`E12* p = ...; E12* end = p + n; for (; p != end;
    ++p)`) it matches; the lift's u32 pointer stepped by `(char*)p +
    12` compares the registers the other way round (97%), and `char*`
    for both is 15%. Only these two near-misses have the begin/end
    shape; 86 more step a u32 pointer beside a counter (`for (i = 0; i
    < n; i++) f(&a[i])` in the source, presumably), where an indexed
    or stepped typed loop by hand gave nothing (fn_00993dc8: 21-27%).
  - **fn_0062d5b8 by hand (src/game/auto_0062cc28.cpp, +1).** The lift's
    local block `l` (one u32 at f_8) is one pointer local, and
    fn_00044d28's fifth parameter is a u16: one call passes a virtual's
    result as `(u16)t`, the lift wrote `(u8)((u16)t)` (clrldi 48, not
    56). Only one other near-miss has that cast (fn_0033d868, 22%), so
    no form.
  - **`elem_ptrs` (permute.py, +9).** A statement that reads several
    elements of a member array (`X->f_N`, `((T*)(&X->f_N))[1]`, ...:
    the lift's view of a vector) reads them through `T* p = &X->f_N;`
    set just before the statement: GCC keeps the base in a register and
    loads the first element with an update form (fn_004c98d8: `lfsu`,
    a vector passed as three floats after a virtual call; the pointer
    set before the call is 96%). 1,241 near-misses have the shape;
    21,146 variants. The pointer set before the first statement that
    reads the array and used by all later ones: 3,042 variants, 0.
  - **`tree_switches` (permute.py, +6).** A switch of three or more
    cases GCC lowers to a compare tree with `>`/`<` splits
    (fn_003e3460: cases 0-3 calling four virtuals, `if (X != 1) { if
    (X > 1) {...} ... }`, 64% as the lift writes it). `_ts_tree` reads
    `!=`, `==` and range tests on one value into leaves; the default
    leaves must be one body. Cases in value order and in tree order,
    the default after the switch or inside, and breaks when every case
    ends in the default's return (558 variants, 0). 2,283 variants.
    Not for the state machines (fn_007036a0 family, 248 bytes, 95%): a
    switch gives 18% there; the original tests 1, 2, 3 in order (an
    if-chain), not a tree.
  - **`chain_switches` (permute.py, +47).** GCC lowers a small switch to
    a compare chain, and the lift writes it nested: `if (X != C1) { if
    (X != C2) { default } body2 } body1`. Written as `switch (X) { case
    C1: body1 ... }` (with the cases returning, and with breaks and one
    return when every body ends in the default's return) GCC keeps the
    cases' blocks in source order (fn_002f3e54: a message handler,
    case 104 and case 2001; 26% as the lift writes it). Only `!=`
    chains of two or more cases on one side-effect-free value, the
    first chain of a function. 1,507 variants; with the default inside
    the switch and the cases reversed, +1 (fn_002e4f3c goes 93.6% ->
    95.7% with the default inside, left over: argument clrldi order).
    Tried without a gain: an inner `if (X == C) { body } default` as a
    case (481 variants, 0); switches for cases sharing one body
    (fn_00425b14, 70% vs the lift's 90%: GCC sorts a switch's compare
    tree by value) or setting one value (fn_00755e48, fn_00019714: 0-6%
    vs 75%). Of the 786 nested `!=` chains still unmatched, 501 get a
    form; the rest have else-blocks or shared bodies. 172 more are
    `!=` then `==`; their bodies don't end in returns (fn_008d9ebc).
  - **`min_arity` (permute.py, +38).** When the lift declares a callee
    at two arities (fn_X and fn_X_2: the arity finder saw different
    register counts at its calls), every call gets the fewest
    arguments: the extra ones are registers earlier code left set
    (fn_0092df78: the first of three calls takes the r9 of a copy
    before it as a seventh argument). Alone, and as a static
    initializer's void_flips/member_stores forms (`min_arity_forms`).
    lift.fewer_args drops arguments of one key only, so it never met
    the other forms (as a lifter step in lift.lift() it lost 9 and
    gained 0: the permute form already has its gains). 4,184 variants; with flips, tail_flips, more orders,
    pure callees and the globals defined (ONLY mode) 15,550 more, +3.
    A lifter fix (choose the smaller
    arity when calls of one callee disagree) is the next step: it
    would apply to every form at once.
  - **void_flips with `defined_objects` (+6):** the static initializers
    whose object is copied from a constant record (fn_00929bdc: `g.f_4 =
    k.f_0`) match with only the object defined; also for functions the
    lift writes void already. 24 of the 52 game-code initializers with
    the `a0 == 1 / 65535` shape are left (fn_0092df78, fn_00244468,
    fn_00658394 at 45-52%: longer bodies).
  - **`static_guards` (permute.py, +13).** Static initializers that also
    initialize template static members (fn_00b84e20 and 12 like it, mostly
    0xb0-0xb9 MX/me units): GCC guards each with `if (++guard == 1)` (a
    64-bit guard: ld, addi, cmpdi 1, std), and the lift turns the chain
    into nested `G = G + 1; if (G != 1) { rest } init; rest` with the
    rest copied. static_guards rewrites it as `if (++(&G)->f_0 == 1) {
    init }` blocks, and only the ctor objects are defined in the file
    (`defined_except`: guards and guarded statics stay extern; defining
    them all is 49%). In the void_flips forms. The 115 game-code
    static-initializer near-misses left are other shapes: struct copies
    from constant records (fn_0081231c), float members (fn_006ab0ec and
    five of 276 bytes, where the lift splits a record's TOC slots).
  - **`member_stores` (permute.py, +18; first committed as a second
    `sorted_stores`, which shadowed the Havok one: renamed).** A run of 3+ stores to one
    base's members (and the temporaries loaded for them just before)
    written in member order with the temporaries inlined: an initializer
    or constructor sets members in declaration order, the lift lists
    them as scheduled (fn_006ab0ec: a static object's nine members,
    floats read through temporaries). With the static initializers'
    void_flips forms it needs `defined_objects`: only the globals whose
    address goes to a call (the objects) defined, the constant records
    they copy from extern (defining every global is 69%); there runs of
    two count too (fn_009bcbbc: `f_4 = 0; f_6 = 0;` after the ctor
    calls, +11). 25,767 variants in all. fn_0081231c (a 16-byte record copied into a 0x30 object)
    stays at 91.8% in every order a hill climb found.
  - **`field_indexes` (permute.py, +2).** `FIELD(T, (i << S) + base, D)`
    with 1 << S the size of T written as `((T*)(base))[i + D / size]`:
    GCC adds the index first (fn_002ccef4: `add r4,r4,r3` where the
    FIELD form gives `add r4,r3,r4`). 6,832 variants.
  - **Check for shadowed names after adding a form.** permute.py is one
    5,000-line module: a second `def` of a name replaces the first for
    every caller, silently. Lark's `_call_args` (join_tails' helper,
    pushed to main at 02:45) shadowed the existing one until 03:05,
    when it became `_stmt_args`; a full permute between those times ran
    the form at `_call_args`' callers with the wrong helper. A quick
    check: `grep -oP '^def \w+' tools/permute.py | sort | uniq -d`
    (pointer_tests is doubled on purpose or by an old accident).
  - **`join_tails` (permute.py, +2).** GCC copies a short tail (a call
    and the return) into both branches of an if; the lift writes both
    copies, and the first takes the other branch's hoisted argument
    register as an extra argument (fn_008c156c: `if (c != 2) { f(&x, -1);
    return 0; } g(&y, -1); f(&x); return 0;` is `if (c == 2) g(&y, -1);
    f(&x); return 0;`). The early-return if's last 1-3 calls equal to the
    function's last ones (same callee) become one copy after the if, the
    copy with fewer arguments kept. 3,422 variants.
  - Not solved: the fn_00457da4 family (188 bytes x 29, 47%):
    `if (a0->f_4 == 0) return 0; if (f_8 == 0) ...; if (!fn(f_4)) return
    0; return stub(...)`, the original places the shared `return 0`
    right after the first test. Every member type (u32/int/void*/char*
    for each of the three), `||`/`&&`, nesting, a variable result and an
    inline helper don't change it; `-fno-guess-branch-probability` gives
    91% and `__builtin_expect(a0->f_4 == 0, 1)` 97.9% (only the `bne`
    hint bit differs). So the original predicts the first early return
    as likely, weakly; what source does that is still open.
  - **`bitfield_inserts` with pure callees (+6):** the fn_005ac690
    family (`x |= bit` through the result of a same-file call; the bit
    field form gave lwz for lwzu, the pure callee puts stdu before the
    argument's mr).
  - **`bool_stores` with `null_stores` (+4):** fn_0043d9a0 and its copies
    (a bool member set, a global pointer cleared, the stores reordered).
    fn_004a30f4, its relative with two byte members and a pointer member,
    stays at 97.8% (stb f_1041 before stw f_10 in ours) in every order,
    with either or both bytes bool.
  - **`wide_ptr_args` (permute.py, +4).** An int callee parameter that a
    call passes a pointer (`(int)(t2)`, t2 void*) declared long long and
    the pointer passed as u32: the original zero-extends the pointer and
    passes its int arguments unchanged (fn_003fcb74: `stub(a0, a1)` and
    `stub(a0, vf7(3))`, clrldi where ours has extsw).
  - Leads not solved: fn_0038b8c8 and fn_0038bbf4 (group "extsw /
    or,mr", 41): with the pass-through int parameter and the virtual
    method's parameter long long the extsw goes, and two callee-saved
    registers are swapped (a1 in r28, a3 in r26 in the original); u8,
    bool, u32 a3 and local copies don't change it. fn_003a3b50 (98%):
    `li r5,1` and `mr r3,r30` swapped before a virtual call in an
    unrolled loop; bool parameters on vf34/vf285 don't move it.
    fn_007cba2c's family (376 bytes x 9, 65%): register allocation only.
  - HANDOFF's lead fn_005b06e4 was already matched (src/perm, pure_stubs,
    cc7bef8); fn_0001f324 by Moss (moss-11).
  - Survey script (same-length near-misses below 0xbd0000 grouped by the
    first differing opcode pair, or by the opcode multiset difference):
    the order groups pointed at bool_tests and global_arrays. The next
    largest: register-only differences (148), "ours extsw, original mr"
    (41: virtual-call arguments and float register order), prologue
    "or/mr vs std" (32; some solved by bool_stores + valued_voids).
<!-- moss-11 -->
- Cloud session "Moss", 2026-12-21, eleventh job (Warden: the lifter's
  64-bit shifts, the next survey groups, hand leads).
  - **Lifter: a sign bit read in 64 bits (+3).** `rldicl rA,rS,1,63`
    after a negation, sum or difference is GCC computing it on the
    doubleword: its own idiom for `x != 0` or `x == C` of a narrow
    (zero-extended) value (fn_007a1a2c: `neg; rldicl 1,63` is
    `(u16)t2 != 0`; fn_00c2a9b4: `xori 1; addi -1; rldicl 1,63` is
    `a1 == 1` of a u16). The lifter wrote `(u32)(X) >> 31`, which GCC
    compiles to rldicl 33,63 (it narrows a sign-extended `>> 63` back to
    bit 31). Now `(u32)((unsigned long long)((long long)(int)(A) + B) >>
    63)` and `-(long long)(int)(X)` (`_wide64` in lift.py). 13
    near-misses had the shape; +3 (fn_00c2a9b4, fn_0086ed04,
    fn_00e60794), 0 lost. Six more (fn_007a1a2c, fn_0074be7c, ...) are at
    95%: `li r5,7168` and `mr r3,r29` swapped before a memset call.
  - **`valued_voids` (permute.py, +12).** A callee the lift declared void
    (result unread) declared to return int: GCC sets up the call's
    arguments in another order for a function with a value (fn_007a1a2c
    and its five copies: memset's trampoline, `li r5` before `mr r3`;
    `builtin_calls`' memset doesn't match them). Each void callee alone
    (up to four), then all. Restricted run on the 653 near-misses at 50%+
    that call a void callee.
  - **`null_stores` per place (+7).** Each place alone as well as all at
    once (fn_0044fb60 and its copies: only the global's zero as void*;
    the same on `a0`'s word breaks the register allocation).
  - **`abs_tests` (permute.py, +3).** GCC's E == 0 test through abs as
    the lift writes it, `(((u32)(abs(E) + -1) >> S) & M) + C` (M the
    shifted top bit), as `E != 0 ? C : C + M` (fn_000ebe44: `t2 != 0 ?
    -2 : 0`; the `== 0` orientation compiles differently, both are
    tried), and `(u32)(abs(E) + -1) >> 31` as `E == 0`. abs_selects
    reads only the `-abs` form.
  - **`wide_narrow_args` (permute.py, +4).** A callee's u16 or u8
    parameter declared u32, each call's argument cast to u32: the lift
    types the parameter from its narrowest argument, but where a call
    passes a wider value the original zero-extends from 32 bits
    (fn_00836fac: a product of two u16 members, clrldi 32 for ours' 48).
  - **`minus_consts` (permute.py, +5 on 234 targets).** `E + -N` written
    as `E - N` (all places, then each alone): GCC folds them differently
    in a few address/size computations (fn_00230470, four GeoNet menus).
  - **Three-vtable constructors (classgen.py `chain_constructor`, +26;
    the delta group "lacks lwz x2, rldicl, stw x2", 41 Havok-range
    functions of 44-80 bytes).** The original keeps all the vtable stores,
    the root's through a `clrldi` copy of this. As real C++ that is a
    root class with an **inline constructor doing the root's member
    stores** (`R() { f_6 = 1; }`), N - 2 implicit middle classes and the
    out-of-line constructor with the rest: the inlined root's `this` is an
    SImode subreg, so no store is dead. The class's own fields must be
    declared in the class, not the root (fn_00e50f08: all fields in the
    root puts the `f_8` store first; 64%). `chain_splits` tries the root
    stores before the second vtable store, each constant store alone and
    every subset up to 3. More hidden levels add more surviving stores
    (no use). A constant store after the k-th vtable store goes to the
    k-th class's inline constructor, declaring its field there
    (fn_00dd3070: `mid() { f_8 = 0; }`; +2).
  - **`narrow_zero_tests` (permute.py, +12 on 66 targets; delta group
    "ours xori, lacks cntlzw, rlwinm").** The lifter's 64-bit sign bit of
    `(u8)x + -1` is GCC's own idiom for `(u8)x == 0`: written back as the
    test, and `return (int)((T) == 0);` as `if (T) return 0; return 1;`.
    As one expression combine knows T is 0 or 1 and gives `xori`; across
    the branch it keeps the original's `cntlzw; srwi 5` (fn_004ab4ec).
    An assignment `v = (int)((T) == 0);` likewise as `v = 1; if (T) v = 0;`
    (fn_006f9ff0; +6 more).
  - **`narrow_nonzero_tests` (permute.py, +5 on 82 targets):** the same
    for GCC's `x != 0` idiom of a u8/u16 (`neg; rldicl 1,63`, the lifter's
    sign bit of `-(long long)(int)(x)`), with the same branches.
  - **`byval_returns` (permute.py, +22 on 249 targets; delta group "ours
    rldicr, lacks rldimi, addi").** A local struct filled by a call
    through its address, then passed by value in two registers whose
    second has a zero low word (12 bytes): the struct the call *returns*,
    passed straight on, `g(make(11), a0, 0)` (fn_001cfb58; with
    `struct { u32 a, b, c; }` GCC builds the second doubleword as
    `li 0; rldimi 32,0`, from a local it gives `rldicr`). Extern callees
    only: the stub placeholders can't return a struct through "r".
    Any indent and several maker/use pairs: +8 more. Not solved: two
    pairs in one function (fn_00032cc0) put the temporary at a 4-aligned
    slot (`lwz` pairs for the `ld`); aligned(8) or a packed u64 don't fix
    it.
  - **`unsigned_args` (permute.py, +4 on 358 near-misses at 50%+; delta
    group "ours extra extsw").** A callee's int parameter declared u32,
    each argument there cast to u32: a u32 member passed where the lift
    typed the parameter int from the constants in other calls gets an
    extsw the original doesn't have (fn_0078c250: fn_0004dfc8's third).
  - **`param_arrays` and `bitfield_inserts` (permute.py, +8 on 17
    targets).** param_arrays: a parameter used only as `FIELD(T, (int)(aN)
    + i * K + C, D)` declared a pointer to a struct with an array of K-byte
    records at C, `aN->e[i].f_D` (fn_0075b704; GCC sign-extends the scaled
    index plus C and adds the pointer with no clrldi). bitfield_inserts:
    `x = clear(x) | ((v << S) & M)` as a bit field store `((bf*)&x)->b = v`
    (fn_0013cd14). Careful: permute.py already has a `member_arrays(code)`
    (records in member arrays); a second def of that name shadows it.
    bitfield_inserts also writes `x | M` / `x & ~M` (M contiguous) as the
    field set to all ones / 0: +1 on 77 more (fn_0043f394; fn_005ac690's
    lwzu goes, 88%, its prologue order stays).
  - **`local_vtables` (permute.py, +14 of 17).** A local whose vtable is
    stored at f_0 and a base's vtable stored again as the last statement
    (the base destructor's store; the derived one is dead): a class with
    an inline virtual destructor (`struct B { virtual ~B() {} virtual void
    lv_k(); }; struct L : B { fields }; L l; l.f_4 = ...; f(&l);`), with
    the callees declared `throw()` (lift.EXTERN_NOTHROW), as otherwise a
    landing pad runs the destructor. Each split of fields between B and L
    is tried, B's constant stores in its inline constructor (fn_00dae944:
    `f_4 = 0` there). lv_k is an undefined key function: without it the
    vtables and the destructors are emitted in the object (check.py warns
    about symbols not in config/symbols.txt). A trailing `char pad_` array
    in B moves the stores: B ends at its last field instead. These are the
    hkp collectors passed to Havok queries (hkpCdBodyPairCollector,
    hkpListAgent, hkpSymmetricAgentFlipCollector).
  - **Array move template (hand, src/game, +15).** Delta group "ours
    extra b/bl x2, bc; lacks bclr x2" (fn_00bdae6c and 14 more, units
    CSoundManager_CMyMQEx_4, uskCMemObj_3, CGameCharacter_5,
    CClothParam_5): `template <class E> u32 move(E* d, const E* s, u32 n)`
    with element sizes 2 to 96. It must be `if (d && s && d != s) { if (d
    < s) { for (u32 i...) *d++ = *s++; } else { E* a = d + n - 1; const E*
    b = s + n - 1; for (u32 i...) { *a = *b; a--; b--; } } return n; }
    return 0;`: indexes (`d[i]`) or an int count lose the forward loop's
    pointer increments or the `beq` (unsigned) count test, and `const E*
    b` declared first swaps the registers.
  - **Next leads (Havok range, 2026-12-22):**
    - Delta group "lacks lwz, stw" (44): two-store constructors. The
      28-byte ones (fn_00e4df30, fn_00bdcc98, 6 of them): a member object
      with its own vtable at 8 between two stores at 0, 57% with
      `R() { f_8 = g; }`, registers only. fn_00c9c2f4 (R with `f_6 = 1`,
      X's `f_8 = g->vf4()`): 32%, the f_6 store scheduled after both
      vtable stores where the original keeps source order.
    - fn_00e4df4c: multiple inheritance, 70% (see above).
    - fn_00c4cf6c family (12, "lacks or/mr"): the original keeps a1 in two
      registers (stores through one, passes the other on); an inline
      member function doing the stores makes it worse.
    - fn_00d93058 (root stores f_8/f_c through the clrldi copy, float
      parameter): 33% at best.
    - Groups 6, 11-13 (hkArray locals, TLS thread memory) are hkgen's.
    - **Havok static initializers with a getVtable tail (about 40: the
      18 like fn_00d74aec, 8 like fn_00dfdcac, 12 like fn_00debca0, 4
      like fn_00f2533c; 65-87%).** After the hkClass constructor
      (fn_00c92cd0) a temporary's vtable is stored through a clrldi copy
      of its address, read back and stored with three globals into a
      16-byte static (f_0, f_c, f_4, f_8 in the original). Two fixes are
      known: the locals struct must have the original's size (fn_00d74aec
      needs 32 more bytes; fn_00debca0's pad_end[84] must be 68-76), and
      the four stores in order f_0, f_8, f_4, f_c (87.76% on
      fn_00d74aec). Left: GCC sinks the last stores past the epilogue's
      `ld r0` where the original stores all four first. Not fixed by: an
      inline constructor for the static (placement new, any member or
      argument order), a class temporary with a real vtable or an inline
      constructor, reading the vtable as void* or char*, defining the
      static in the file, or storing g_1 (the hkClass name shares its TOC
      slot with the static's f_0). The getVtable form with an out-of-line
      constructor on an aligned buffer is solved (fn_00dee8e8 in src/perm).
    - **Free-list pops (src/game/*_fl.cpp, 5 matched).** One template
      over the item type; the store `e[nx].prev = s` comes before
      `h->next = nx` (the other order gives an extra clrlwi, 79%). The
      two in hkMyCylinderShape_3 (fn_00c1b140, fn_00c1b200, items 12 and
      20 bytes) match with strict aliasing but that unit builds with
      -fno-strict-aliasing: there `e = *p->list` must be read before
      `p->count--` (95.83%); what is left is one register (the
      decrement goes to r11, not back to r9). A file with both needs
      fn_00c1b200 first.
    - **`ptr_hoists` (permute.py, +11).** `if ((int)(((int)(A) +
      (int)(B)) + K) != (int)(0))` with the address then passed on is a
      null test of a pointer: `char* pN = (char*)(B) + (int)(A) + K; if
      (pN != 0)` and the uses written pN. As int arithmetic GCC folds K
      into the compare (`cmpwi rX,12`). Both operand orders are tried.
      71 near-misses have the shape, 56 of them below 0xbd0000 (Lark's
      range: not run there; a restricted run on build/addrs_pt.txt
      would measure them). Measured on the 15 Havok ones: 11 match
      (smeResTexProjAnime_2 last-element calls).
    - **`stack_swaps` (permute.py, +3).** Two pointer arguments a call
      passes on the stack (9th and later) swapped: the lift mixes up two
      constants stored to the parameter area (hkClass constructor
      fn_00c92cd0 in fn_00d81b68, fn_00d88cec, fn_00d9e3f8). 24 near-
      misses have such calls, all at or above 0xbd0000; 3 match.
    - **Float record writers fn_00fe5890, fn_00ff1740 (+2,
      src/game/flags).** Read the output pointer `*a3` once and take
      `float* p = &a1->f_10` once (the original's `lfsu`), then build
      with `-O2 -fno-strict-aliasing` (keeps the `*a3` store last).
    - **Indirect calls through a global hook (+2, src/game/flags):**
      fn_00c90f40 and fn_00cc1ab0. The lift drops the argument of a
      call through a function pointer read from a global (`mr r11,r3`
      or `clrldi r3,...` before the call shows it); with the argument
      and `-O2 -fno-strict-aliasing` they match. Only these two such
      lifts exist above 0xbd0000.
    - **Destructors with a conditional body (+5, src/game/*_dtor.cpp).**
      The lift shows `vt = g0; if (c) { vt = g1; vt = g2; return; } call;
      vt = g1; vt = g2;`: GCC copies the base destructors' vtable stores
      into both paths. Written as C++: `Der::~Der() { if (c) call(); }`
      with the callee declared `throw()` (no landing pad), above a chain
      of bases whose root has the virtual destructor. The number of base
      levels decides the stores: root <- empty <- Base(with dtor) <- Der
      gives the root store through the zero-extended this (fn_00ca459c,
      D1 fn_00ca4638, D0 fn_00ca46d4 freeing through the thread memory
      with the u16 size at offset 4); root <- empty <- Der gives one base
      store (fn_010290b4, D0 fn_01029170). Name the helper bases `stub_*`
      so check.py skips their inline destructors. A deleting destructor
      that frees through the thread memory: declare the `__thread`
      variable `extern` and read the size as `FIELD(u16, p, 4)` (a cast
      to the root class lets GCC move the load above the base vtable
      stores). build/try/fr/dt3.py builds D2/D1/D0 over 6 hierarchies.
      build/try/fr/dtgen.py
      tries 8 hierarchies on one body. 19 such lifts above 0xbd0000
      (build/addrs_dt.txt).
    - **Free-list deleting destructors (+12, src/game/*_d0.cpp,
      deltas group "ours extra lwzx2,or/mr,rldiclx3", 144 bytes x13).**
      Collector D0s whose delete pushes the object on a thread-memory
      free list inline: `if (tm->m_lists[row].m_num < tm->m_max)
      push(p); else onRowFull(tm, row, p, k)` (fn_00c8e590 with k=32,
      fn_01057614 with k=2; the list sits at 40 + 8*row, m_max at 36).
      Two keys: the operator delete sits on an empty polymorphic root
      (`stub_*_b`, whose inline destructor's vtable store is the one
      left); and the pointer is held as `u32 q = (u32)p`, pushed as
      `(void*)q` and passed to a callee declared with an
      `unsigned long long` parameter: with `void*`, GCC zero-extends p
      (`clrldi`) in the call block, as for any pointer argument after a
      branch. D2/D1 of each class are mapped in config/symbols.txt to a
      trivial destructor storing the same base vtable (a src/gen match).
      build/try/fr/flgen.py writes one. fn_00da8c98 stays at 80.56%:
      GCC loads the vtable into r0 later than the original.
    - **TLS address held in a saved register, the addis in a scratch
      one (fn_00c99748, +1).** `addis r9,r13,ha` / `addi r31,r9,lo`:
      the variable must be `extern` as when the addis itself goes to
      r14-r31 (the checker relaxes the initial-exec form). lift.py now
      declares it extern in this case too: no match by itself (none of
      the 207 such functions is in the pruned lift), but a better start
      for the permuter (build/tls_miss.txt lists them, all but 4 above
      0xbd0000). fn_00c99748 also needed the hook global declared as a
      real function pointer (`extern void* (*g)(int, void*)`, the cast
      through `FIELD(u32, g, 0)` allocates other registers) and its
      local hkArray-like struct initialized as `= { 0, 0, 0x80000000u }`.
    - **Motion impulse (fn_00dfe00c, fn_00dfef28, +2).** Lifted as one
      vector expression; written with an hkVector4-like class
      (`addMul4`, `setSub4`, `setCross`) it matches once the cross
      product's permute masks are read inline in the expressions (held
      in locals GCC loads them in the other order), the masks are
      `extern const` (so they load before the first velocity store),
      and the inverse inertia is read through a const accessor
      (`getInv()`: its address is then the zero-extended this plus an
      index register, as in the original).
    - **Havok timers (HK_TIMER_BEGIN/END, +2).** 369 functions read the
      time base with a plain `mftb` (not the SDK's retry loop): Havok's
      monitor stream timers. lift.py now writes a plain `mftb` for them
      (mftb_blocks marks the loop form with the Rc bit), and
      timer_blocks turns each lifted block into `HK_TIMER(stream, name,
      bytes)` from include/wkc2_hktimer.h (the lifted form re-reads the
      stream end; the macro reads it once, as the original). fn_00de4a1c
      matches from the lifter; fn_00f48a78 (vehicle wheel loop) by hand
      with references to the two wheel vectors held across the calls.
      Not yet handled (next lead, 300 functions, most do not lift yet):
      the two-name begin (`HK_TIMER_BEGIN_LIST`, 16 bytes, two names
      stored), a struct-typed thread-local (`(&tls)->f_0`), and blocks
      where the stream pointer is read before the `if`. The macro must
      stay out of wkc2.h: three more typedefs there swap operands in
      fn_0001c894, fn_0097e664 and fn_00a9407c (see wkc2_bf64.h).
    - **Havok reflection static initializers (tools/hkclsgen.py, +2,
      src/hkcls/).** A reflection file's static initializer constructs
      its hkClass objects (fn_00c92cd0, 13 arguments) and 16-byte type
      infos. The lifter's four type-info stores come out in another
      order; a placement new of a struct with a constructor gives the
      original's (fn_00eff294: f_c, f_0, f_8, f_4), and the member,
      enum and default arrays passed to hkClass must be defined in the
      file, each in its own section (extern, GCC swaps the registers of
      the two stack arguments; in one section it reaches them from one
      TOC slot plus offsets). permute_all.sh runs it after hkgen;
      `--dry` lists each function's best form in
      build/hkclsgen_dry.txt. 102 candidates, 2 match; 52 are at 70 to
      95%. Open: the getVtable form (a local object's vtable read back:
      fn_00d7d550, fn_00ef5a60 at 87 to 92%, the vtable in r8 where the
      original has r0), and fn_00d1fd3c (95%, first type info: an
      r28/r29 swap). The order of the type info constructor's parameters
      decides registers: (cleanup, finish, name, vtable) takes
      fn_00ef5a60 to 95.92% (name and finish registers still swapped;
      one symbol or a string literal for both names, extern order: no
      change), but three orders over all 102 gave no new match, so the
      tool tries one.
    - **hkClass, hkClassMember, hkClassEnum methods by hand (+14).**
      The reflection classes' lookups lift badly (loops over hkArrays
      and parent chains) but match at once written as the plain C++
      loop: by-name searches with hkString::strCmp (fn_00c8701c) over
      attributes, members, enums, packfile sections and the static
      class-name registry; getInheritanceDepth, hasVtable, getEnum,
      getMember (fn_00c92a38, fn_00c92b10: getNumX inlined, then a walk
      up the parents) and hkClassEnum::getNameOfValue, whose hkResult
      must be an enum (int gives a `& 1`). Files
      src/game/hkReferencedObject_5_*.cpp (hkClass), hkBaseObject_6_*
      (hkClassMember), auto_00c94a8c_attr (hkClassEnum),
      hkBinaryPackfileReader_find, hkStaticClassNameRegistry_3_find.
      Open: fn_00c93590 (a third parent walk with the first class
      peeled; GCC threads my versions into two loops), fn_00c95134
      (hkClassMember alignment by type, 53%: the original keeps -1 in
      r3 with a shared extsw), fn_00cf31c0 (hkVersionRegistry, 72.5%:
      the vtable read is scheduled before the third getName call), the
      rest of these three units (0 to 7%, larger).
    - **hkString by hand (+6, src/game/auto_00c868d4_*.cpp).** atof,
      snprintf (va_list from `__builtin_va_list`; the size parameter of
      the callee must be unsigned int), strLwr and strUpr (the
      conversion as an inline toLower/toUpper of a char, indexing
      `s[i]`), endsWith (`m_data[start + i]`), lastIndexOf (the end
      clamped with an `if`, not `?:`). Open: strNcmp and strNcasecmp
      wrappers (fn_00c86b04, fn_00c86ff0, 82%: the original zero-extends
      the count before stdu), beginsWith (fn_00c874b8, 77.5%, registers
      only), asLowerCase and asUpperCase (loop-alignment nop).
    - **hkOstream, hkStreamReader, hkArray::swap by hand (+14).** The
      operator<< family (const char*, hkBool, the formatted numbers:
      `char buf[10024]` and hkString::snprintf), printf (a va_list),
      hkStreamReader::skip (`if (n == 0) break;`, then `return a1 -
      left`), hkArray::swap (three loads into locals, then the stores;
      hkAlgorithm-style swaps of each member do not match). The writer
      is held in a local before the branch. Two of the swaps and four
      operators are byte-identical copies in other units: look for
      byte-identical unmatched functions after each hand match. Open:
      hkArray's `n <= capacity` check (fn_00cb7df0, 77.8%, compare
      operands reversed; also fn_00cb7c88, fn_00fcd73c).
    - **clone.py takes src/game templates (+1).** A hand match's
      byte-identical siblings (apart from relocations and immediates) are
      cloned like the generated ones: it found fn_00318fa8 from Lark's
      CScene_Game hand file.
    - **hkBufferedStreamReader read and skip, factorial and binomial by
      hand (+4).** read: copy what is buffered, advance, `left -= avail`,
      then refill (vf13, nonzero is failure: return `n - left`). The
      factorial is the table for n <= 10 and a loop from 11 (inline,
      used three times by the binomial). Open in auto_00f9d1b8: the
      hkVector4 add/sub (fn_00f9d848, fn_00f9d894, 16%: load order), a
      knot test (fn_00f9d630: the original does not fold `[i + 1]`
      into an offset), a minimum (loop-alignment nop).
    - **hkSmallArray reserve and reserveMore by hand (+2,
      auto_00fcb048).** The memcpy (fn_00b90ec8) takes an unsigned
      size (a clrldi); capacity flags 0x8000 (do not free), 0x4000
      (locked), mask 0x3fff. Open there: hkUnionFind's find with path
      compression (fn_00fcc858, registers), hkMatrix4::transpose
      (fn_00fce688, 14%: the last three swaps form clrldi'd addresses
      the original computes before the first).
    - **hkpBoxMotion constructors by hand (+2).** Base constructor, the
      vtable, then the inertia set through a local `union { vec v; float
      f[4]; }` filled in x, y, z, w order and assigned as a vector, then
      the motion type byte. A struct with a setAll() member gives
      another store order.
    - **Dinkumware STL by hand (+4, auto_010285c0).** The C++ library
      is Dinkumware's (streambuf pointers held through pointers:
      `*_IPnext`, `*_IPend`; 16-bit wide characters). Written as its
      source they match: ostreambuf_iterator::operator= and
      istreambuf_iterator::_Peek (the inline sputc/sgetc, and
      `traits::eq_int_type(traits::eof(), x)` as inline functions: a
      plain `x == -1` lays the blocks out differently), ctype::_Do_narrow
      style loop (fn_01028f0c), collate::do_hash (rotate by 8). Open:
      ctype::do_narrow of one character (fn_01028fcc, 85%: the
      _Cvtvec members are passed as two arguments, the first
      zero-extended, from a pointer GCC forms with lwzu), do_widen
      (fn_01029050), the virtual-base thunks and basic_ios destructors
      at 0x1029204-0x102934c. basic_string<wchar_t>::_Tidy (fn_0102b77c,
      auto_0102b618_tidy.cpp) matches with _Eos written out as
      `_Mysize = n; _Bx._Buf[(int)n] = 0;` and the condition as one
      `if (_Built && _BUF_SIZE <= _Myres)`. Facet destructors
      (fn_0102c074, fn_0102c25c): the original keeps two copies of
      `this` (the base one stores the last vtable); inline and
      out-of-line virtual destructors, with and without throw() on the
      free, gave one copy (14-17%).
      locale::~locale (fn_0102b6a4) and the two streambuf destructors
      (D1 fn_01025444 / D0 fn_01024540, D1 fn_01027a7c / D0 fn_01029804;
      `delete _Plocale` and a _Mutex member) match as real C++ classes
      (symbols in config/symbols.txt): `_Locimp* _Ptr` with _Locimp
      derived from facet (a plain facet* loses the second register),
      _Decref taking the _Lockit inside, `delete _Ptr->_Decref()`, the
      free (fn_00bada68) and the mutex destructor (fn_00bb6af4) declared
      throw() so the only landing pad is the throw() filter. The
      _Lockit destructor must stay throwing. Open: _Getcat
      (fn_0102be94, 44%: `new` with a nothrow class operator new; the
      null path stores 0 in its own block), ctype narrow (fn_01028fcc).
      **istream/ostream destructors (+16, src/game/*_ios.cpp):** the
      complete and deleting destructors and their virtual thunks of
      classes with `virtual basic_ios` all match as C++ (`struct X :
      virtual basic_ios`, with an `int _Chcount` for the istream ones),
      with ~ios_base out of line under its address
      (`virtual ~ios_base() __asm__("fn_00bae268");`), basic_ios's
      destructor inline and a class operator delete. The inline
      basic_ios D0/D1 the file emits are the real ones (0x102447c,
      0x10244c0, 0x1027bf4, 0x1027c38, mapped in config/symbols.txt, so
      the lifter leaves them out). The original had no D2 (base-object)
      destructors (the classes were inline); check.py now ignores a
      compiled D2 whose D1 is in config/symbols.txt. A key function
      to keep the vtable out of the file shifts the vtable offsets
      (8 lost).
      **filebuf::sync, streambuf::uflow, ctype::do_scan_is/do_scan_not
      (+6, char and wchar_t each)** match written as Dinkumware's source
      (one `return a || b || c ? 0 : -1;`, `_Gninc()` bumping the two
      64-bit counters). Open: the facet destructor family (8 functions,
      0x102c074 to 0x104be00, 116/164/184 bytes: two copies of `this`),
      fn_010249f0/fn_01027f48 (100 bytes: a struct built from three
      globals, with r5-r7 spilled: an aggregate argument; 0-16%).
      **auto_01016978 (+3):** a swap-with-last remove (fn_0102119c) and
      two array clears (fn_01021140, fn_010211e8) that the original has
      fully unrolled: they match only at -O3 (a pointer loop, stores
      in the order m_count, f_20, m_dirty), so
      src/game/auto_01016978_clear.cpp has its own flags line. Other
      library units may be -O3 too: worth a flag sweep of the
      0x1000000+ near-misses. fn_010144c0/fn_01014508 (find in 3 slots,
      +2) match at -O3 too: an inline `u8 find(const Slots*, u16)` loop
      over `struct Slots { u16 s[3]; }` (a plain u16* loses the
      zero-extended base), one function per file (together, the first
      loses its form).
    - **Havok actions as C++ with -fno-exceptions (+10).** The Havok
      libraries were built without exceptions: hkpBinaryAction and
      hkpUnaryAction constructors, destructors, setEntity and
      getEntities (src/game/hkpAction_3_binary.cpp,
      hkpUnaryAction_2_unary.cpp) match as real classes only with
      `-fno-exceptions` (own flags lines), the reference counting
      through `__asm__("fn_01057274")`-labelled members, hkpWorld
      attach/detach likewise, `if (a || b)` around the two
      addReference calls (as GCC lays out Havok's code), getWorld()
      for the island calls. Base classes get one declared, out-of-line
      virtual so their vtables and inline destructors stay out of the
      file. check.py ignores a compiled D0 or D2 whose D1 is mapped by
      hand. hkpBinaryAction::setEntityA/B (+2, hkpDashpotAction_3 unit)
      the same way. **Lead:** every Havok constructor/destructor family
      with reference counting is worth retrying as C++ with
      -fno-exceptions; the remaining callers of the reference stubs:
      vehicle wheel collide (0xf59718-0xf5a008, 0xf5b724), vehicle
      manager 0xf54ba4, ragdoll instance 0xfc6b90-0xfc6fc0.
    - **Havok destructors with hkArray members (+6).** An `hkArray<T>`
      template whose inline destructor frees `getCapacity()*sizeof(T)`
      bytes through the thread-local allocator (fn_01057194, class 24)
      unless the DONT_DEALLOCATE flag is set, plus -fno-exceptions,
      matches whole destructors at once: hkaSkeletonMapper D1/D2/D0
      (the D0 through Havok's class operator delete:
      `deallocateChunk(p, m_memSizeAndFlags, 59)`), the out-of-line
      hkaSkeletonMapperData destructor, and fn_00fc5c70/fn_00fc5d78.
      hkaAnimationControl D1/D2/D0 (+3: the listener loop calling
      controlDeletedCallback(this), operator delete class 60) too.
      hkaRagdollInstance D1/D2/D0 (+3: removeReference loops over the
      bodies and constraints, operator delete class 14). An
      operator= freeing and reallocating `3*n+3` words (fn_00fce400,
      +1) matches written plainly. hkIArchive, hkIstream, hkOArchive
      and hkOstream constructors and destructors (+14): the stream is
      opened through `hkFileSystem::getInstance().openReader/openWriter`
      (the singleton as `static hkFileSystem* s_instance __asm__(...)`),
      hkBool as a struct with a `char` member (stb). The scan in
      build/try/hkvt.txt (217 unmatched Havok-range functions that store a
      vtable at entry) has more of these: hkSimpleLocalFrame,
      hkStatisticsCollector, hkPackfileReader, hkStdioStreamReader,
      hkpBroadPhaseCastCollector, and the me*/MX_* classes past 0xc80000.
      A three-level stream reader dtor (0xca4b54/0xca4bb8) stays at 88%,
      and hkpConvexVerticesShape D2/D1 (0xd8eaa8/0xd8eb80) at 87%: the
      same fault, the raw and the zero-extended copy of `this` (for
      the inlined base dtors' vptr stores) get r30/r31 the other way
      round. Implicit or explicit base dtors, throw() with exceptions
      on, -fno-regmove: no change. Solving it would match both and
      likely more 3-level Havok dtors.
      hkpMeshShape and hkpSimpleMeshShape D1/D0 (+4): multiple
      inheritance with hkpShapeContainer at +16. The own secondary vptr
      is an `addi` from the primary (+80/+72 = 18/16 primary slots: pad
      hkpShape with dummy virtuals until it fits); the base
      hkpShapeCollection vptrs are separate TOC loads, which needs an
      out-of-line override in hkpShapeCollection (key function, no new
      slot) AND an inline `virtual ~hkpShapeContainer() {}`. The thunks
      the file emits are mapped in symbols.txt; src/gen matches them
      too (counted once). The same pair of changes matched the
      listener destructors (0xf470a4-0xf47128, 0xfe53a0/0xfe5400, +5):
      `virtual ~hkpListener() {}` inline plus an out-of-line virtual in
      both the class and the interface; hkpBroadPhaseBorderListener
      (0xe4ded0/0xe4df30, +2) too. Beware: identical-looking D1s next to
      each other belong to different classes (check the TOC slot, and
      the thunk before each). hkpEntityEntityBroadPhaseListener ctor and
      D1 (0xe4df4c, 0xe4df7c, +2). tools/check.py now also skips an
      unmapped C2 constructor whose C1 is mapped (the original keeps
      one copy, as with D1/D2). Three more listener pairs (+6:
      0xbdcc38/0xbdcc98 and 0xbdd1b0/0xbdd210 with free 0xbc3c50 class
      21, game-side; 0xe6d3b8/0xe6d418). The scan for that D1 shape (28
      bytes, three TOC loads, stores at 0/8/0) is in build/try/lsn.txt;
      a wider one for bigger interface classes is the next step.
      hkpListShape D1/D2/D0 (+3) with the hkpMeshShape layout;
      hkpFastMeshShape D1/D0 (+2) as an empty subclass of hkpMeshShape
      with `~hkpMeshShape() {}` inline. hkObjectCopier C2/C1 (+2):
      `m_byteSwap(m_layoutIn.m_littleEndian != m_layoutOut.m_littleEndian)`
      compares the copied members, not the arguments.
      hkpCollisionFilter C2/C1 and D0/D1 (+4): four interface bases, each
      secondary vptr an `addi` from the primary (+48/+68/+96/+116 give
      10/3/5/3 slots); each interface needs one out-of-line non-pure
      virtual as its key function, or its vtable and dtors are emitted.
      hkpNullCollisionFilter D0/D1 (+2) with `~hkpCollisionFilter() {}`
      inline; hkpGroupFilter D0/D1 (+2) the same with one more primary
      virtual; hkpCollisionFilterList D0/D1 (+2) with a removeReference
      loop. The other filter-list functions (0xdd3978-0xdd3ea8, not
      lifted) are its methods. Their D2s (0xd7daa8, 0xdd47fc, 0xdd4268;
      same TOC slots as the D1s) and hkpGroupCollisionFilter D1/D0
      (0xf2c218/0xf2c2e0) were found by comparing normalized bytes with
      the matched D1/D0 (+5). The same join over all matched functions
      (build/try/twins.txt) found hkpEntityEntityBroadPhaseListener's
      C2 and D0 (0xe4e0e0, 0xe4e110, +2); 0xc1b140 (twin of the
      free-list pop 0xc1749c) compiles to 90-96%. 0xca968c, same TOC
      slots as the hkStdioStreamWriter D2 0xca95dc, is its D1: the D1
      mapping moved there (+1).
      hkpConvexTransformShape D0/D1 (0xd8cd08/0xd8cda8, with an
      hkpSingleShapeContainer member) stay at 90-93%: only the register of
      the last vtable load differs (r7 vs r8); hkpConvexTranslateShape
      (0xd8d838/0xd8d8d8) is likely the same, and so is
      hkpConvexTransformShapeBase (0xd8a434/0xd8a394, 88-94%).
      hkpTransformShape D1/D0 (0xde6dfc/0xde76a4, +2) with the same
      member directly on hkpShape matches. hkpSphereShape C2/C1 (+2):
      the base ctors written as Havok has them (hkpShape(type) sets
      m_userData = 0 and m_type; hkpConvexShape(type, radius)).
      hkStaticClassNameRegistry's ctors (0xcf1eec-0xcf1ff8) reach 73%:
      the `m_ready` store is scheduled earlier in mine. The
      thunk scan in build/try/thk.txt (79 unmatched functions after an
      `addi r3,r3,-N; b` thunk) lists the hkpShapeCollection and
      collision-filter classes left. **Lead:** every Havok class with
      an interface base (listeners, shape containers, actions) whose
      destructors are unmatched.
      hkSimpleLocalFrame D0/D2/D1 (+3: `const int numChildren =
      m_children.getSize()` hoisted before the removeReference loop;
      free routine fn_00c8f930 in this copy of the Havok base).
      hkpWorldCinfo's D1 (0xbdb3ac, three hkRefPtr members, built WITH
      exceptions: it has landing pads) stays at 89%: the null stores are
      scheduled after the next member's load in the original.
    - **Dinkumware `logic_error` destructors** (+6: 0xbd7668-0xbd782c,
      0xbe3814/0xbe38c8). `std::exception` with `virtual ~exception()
      throw() __asm__("fn_010565f4")`, global `operator delete(void*)
      throw() __asm__("fn_01056574")`, the string `_Tidy` with
      `_Mysize = _Newsize; _Bx._Buf[(int)_Newsize] = 0;`. A subclass D1/D0
      needs `~logic_error` inline; logic_error's own D1/D0 need it out of
      line, so they go in two files. Ten identical `_Xran` copies
      (0xc3108c ... 0xc35800, +10): `throw std::out_of_range("...")`
      with the string copy ctor inline (`_Tidy(); assign(r, 0, npos)`),
      `_Tidy` declared `throw()` (without it GCC adds a terminate
      filter), and `out_of_range : logic_error` (with logic_error alone
      the final vptr store is lost). `vector<T>::_Buy` (+5: 0xc32468,
      0xc343dc with the string copy ctor inline; 0xc2fc18, 0xc308b8,
      0xc2fd68 with it out of line, the last for a 28-byte T and
      allocation kind 4) with `_Xlen` inlined; instantiate
      only `_Buy` (`template bool ivector<int>::_Buy(unsigned int);`),
      since instantiating the class emits the inline members too.
      **Lead:** 17 more unmatched callers of 0x10565f4 at
      0x3deb84-0x3e21b4 (388-480 bytes, Lark's range): likely the same
      `_Buy`/`_Xran` shapes, see src/game/CLogicStoneManager_CMyMQEx_3_*.cpp.
      **Lead:** the other callers of fn_01057194 (vehicle instance
      0xf49d58/0xf4a618, vehicle manager 0xf54d0c, wheel collide
      0xf59c88-0xf5a008, 0xfcdf68, 0xfdf988, 0xfe29ec) and
      every Havok class whose destructor frees arrays. The listener D0s
      0xf470c8/0xfe53a0 (two vptrs, 50%): the original loads each vptr
      from its own TOC slot; a class with an emitted or an external
      vtable computes the second one with an addi.
    - **Locale facet destructors (+8, src/game/*_facets.cpp).** The
      "two copies of `this`" of the facet destructors (fn_0102c074 and
      its family) come from a second inlined base: facet derives from
      `_Facet_base`, each inlined base destructor gets its own copy.
      With that, `delete[]` of each string member through a nothrow
      `operator delete[]` labelled fn_00bada44, and an empty derived
      (_byname) class for the 184-byte ones, all 8 match. Generally: a
      destructor that keeps extra copies of `this` has that many
      inlined base destructors.
    - **Member inits (permute.member_inits, +2).** Three or more constant
      stores to one object's members, written as an inline init()
      of a struct laid out at those offsets, which sets them in offset
      order: GCC then hoists the constants as the original's inlined
      constructor did (fn_00e643c8, fn_00e6442c; of 102 near-misses at
      40% or more it matches 4, two in Lark's range, 0x3f82e4 and
      0x3f85cc).
    - **Finish constructor by hand (fn_00d9576c, +1).** hkpFastMeshShape's
      hkFinishLoadedObjectFlag constructor: the original zero-extends
      `this` on entry and passes the flag on unextended, so `this` is a
      u32 and the flag a struct `{ int m_finishing; }` passed by value
      (to the base constructor too). The same rewrite on the 10 other
      Havok near-misses with that entry and an int a1 matched none.
    - **Virtual-call wide parameters (permute.wide_virtual_params, +1).**
      An int parameter only passed on to virtual calls becomes long long
      there and in the virtual's declaration (fn_00f3f360; fn_00dcc4fc
      by hand). 34 near-misses at 40% or more have the shape, most in
      Lark's range (0x3xxxxx, 85 to 94%, other differences remain).
    - **Timer hand matches (+3).** fn_00de5930 (hkpConvexListShape
      castRay: for each key from getFirstKey/getNextKey, getChildShape
      into a 256-byte buffer, then the child's castRay with a 16-byte
      input), fn_00e51ae8 (hkpSimpleConstraintContactMgr: clear an
      8-byte pair array, `p[i].a = 0; p[i].b = 0;` in that order),
      fn_00dcc4fc (hkpBvAgent: an int parameter passed on to a virtual
      call unextended, so `long long`; permute.wide_params does this
      for direct calls only: a lead for virtual calls). timer_blocks
      also handles HK_TIMER_LIST (two names, 16 bytes), struct-typed
      thread-locals and `if (room) { timer; X } else { X }`.
    - **Timer leads not solved:** fn_00e36c38 (an hkArray-like local
      built through a zero-extended pointer; constructor, u32 pointer
      casts tried: 21%), fn_00e520d8 (two thread-locals 12 bytes apart
      share one held `addis`; one struct, defined or extern: 13%),
      fn_00fdf7b0 (batch query loop, 14%: register allocation and a
      loop-alignment `nop`), fn_00e073ec (local raycaster object with a
      two-level destructor), fn_0105652c (the original has no `nop`
      after the final `bl __cxa_call_unexpected`).
    - **permute.py crash fixed.** The member_stores line of `_forms`
      (8ae06cd) called tail_flips(None) for a function lifted as void:
      a restricted run on such a function stopped the permute stage.
    - **Finish constructors (not solved).** Havok `T(hkFinishLoadedObjectFlag
      f)` constructors (29 lifts starting `a0->f_0 = g; if (a1 != 0)`):
      fn_00d9e774 gets to a 7-line diff with root (fields, the
      `if (f.m_finishing)` writes) <- empty <- Der and a vtable member
      (build/try/fr/fcgen.py, fc_gen2.py), but the middle level's vtable
      store goes through this, not the zero-extended copy. fn_00e5cfac
      (deltas group of 8, member finish calls): 5-line diff, one vtable
      store dropped and the call block laid out first
      (build/try/fr/gcgen.py, 308 hierarchies). The stdio stream writer
      constructor fn_00ca9410: 6 lines, the original reuses one `li 1`
      for f_6, f_c and the call argument.
    - **Leads not solved:** fn_00c999c0 (allocator then vtable and two
      u16 stores; the original stores f_4 before the vtable through the
      unextended return register, no permutation of the three stores
      gives it); fn_00c16198 (read `a0->f_4` once: 72%, the original
      keeps `lwz`, not `lwzu`); fn_01027304 (destructor with `throw()`;
      only the epilogue `mtlr`/`addi r1` order differs); fn_00dfdcac
      getVtable family member: storing f_0, f_4, f_8, f_c in order
      leaves only the last two stores scheduled after the epilogue
      (no -fno-sched flag fixes it); uskCMemory_CChain_2 push
      (fn_00bd0c80, build/try/ch/cls.h is a class sketch, 8%).
    - **Effect array release (src/game/CParticleEffectDrawManager_5_arr.cpp,
      +2).** Cache the heap pointer and walk a local element pointer;
      clear the array pointer before the count.
    - **me* resource destructors (src/game/me*_res.cpp, +12: D2 and D0
      of six units).** A pointer array member freed element by element
      (keep `&data[i]` in a local: the original stores 0 through the
      old address after the call reloads data), then two bases' vtable
      stores, a buffer member, and an empty root whose inline destructor
      calls fn_00b2e0b0 (an asm label on a destructor is ignored, so
      call the C function); the D0 frees with a sized `operator
      delete(void*, unsigned int)` on the root. The zeroing orders
      decide it: data, cap, size in the array; ptr, size in the buffer.
      D1 is mapped to the D2's address in config/symbols.txt.
    - **Factory functions (8, fn_0102eda0 family, auto_0102b618 and
      auto_010497f0): 98.81% / 96.43%.** `if (a0) { v = *a0; if (!v)
      { p = fn_00bb3234(16); r = 0; if (p) r = new (p) D((u32)v); *a0 =
      r; } } return 4;` with an inline base constructor (vtable,
      f_4), a local 144-byte string object (fn_00bb247c/fn_00bb0f00) and
      the two call results held in locals then stored f_c, f_8. Source
      in docs/research/nearmiss_0102eda0.cpp (change the return value,
      the two callees and the string global per function). Left: one
      register in the landing pad (the original restores the base vtable
      through the raw new pointer r29, ours through the clrldi copy
      r28). Not fixed by: an empty grandparent with the out-of-line
      destructor, a non-virtual or out-of-class inline base destructor,
      a pointer member, a class operator new, flags.
    - **hkOArchive array writers (fn_00ca1600 family: 4-byte elements
      fn_00ca1600/00ca1428/00ca04a0; 8-byte fn_00ca11a8/00ca0678/
      00ca0220).** Byte-swap through a 512-byte buffer; source in
      docs/research/nearmiss_00ca1600.cpp. The last chunk's size is
      `left % 512` computed once before the loop from the starting byte
      count, and nbytes/count (512/128) are declared outside the loop and
      overwritten only when `left < 512`. Everything matches but the swap
      loop's induction variables: the original makes p0 from p3 (`addi
      r9,r6,1` before `p3 += 4`), ours steps four pointers. (try.py
      shows 29% because of the loop-alignment nop the original has;
      check.py accepts that nop.) Tried: swap orders, index forms, an
      unrolled inner loop, end pointers, u8, -fno-ivopts.
    - fn_00be2694 family (10 functions, 8%): ref-counted pair
      (key, Ref) put into a new 16-byte node. A C++ version (Ref with
      copy, assign and destructor; Node with operator new) gives 16%
      with an asm barrier; the cleanup landing pads are laid out
      differently (a partial-array destroy loop and fn_00bc3340).
    - Dead end: `frame_pads` (a permuter form sizing the locals struct
      to the frame): 1,314 variants on 106 Havok near-misses, 0 match.
  - classgen `ternary_tails` (+2, fn_00ca92b8, fn_00ca9350): a chain
    constructor ending `if (C) { a0->f = A; return; } a0->f = B;` written
    as `f = C ? A : B;`; with the if, GCC stores in each branch.
  - `default_params` (permute.py, +1, the only target): `if (aN != 0) {
    S(aN); return; } tK = F(); S(tK);` as `if (aN == 0) aN = F(); S(aN);`
    (fn_00cee780).
  - `hoist_receivers` (permute.py, +1 of 131): objects of virtual calls
    read from parameters (`((T*)(FIELD(u32, aN, 0)))->vf5()`) loaded into
    locals at the top of the body (fn_00e754bc: the second object loaded
    before the first call). The other 130 differ elsewhere.
  - Not solved: the Havok static initializers fn_00d9ea00, fn_00d8ceb0
    and 4 more (72-75%): a local written through a clrldi copy of its
    address (an inline function's `this`), read back as u32 and copied to
    a global. An inline `init()` writing all three fields through
    `FIELD(T, this, K)` after the fn_00c92cd0 call gives 66%: the stores
    now go through r9, but their order and the global's stores differ.
  - Havok-range delta group "lacks lwz, stw" (30, e.g. fn_00e4df30,
    fn_00e4df4c): two vtable stores at 0 through r3 (no clrldi) and one at
    8. fn_00e4df4c is multiple inheritance, `struct X : R, B` with R's
    inline constructor setting `ref = 1` (that keeps R's vtable store) and
    the store at 8 X's secondary vtable (`&vt + 32`: R needs 5 virtuals
    for the offset): 70%, only the order of X's vtable store and `c = a`
    left (init list, c in B: no better). fn_00e4df30 (`f_8` another
    global): R with `R() { f_8 = g; }` or a member with a vtable gives
    57%, registers only (r7 for r11).
  - Dead end: unsigned_args for `void*` parameters too (u32 instead):
    14,561 variants on 2,597 near-misses, 0 match. Not kept.
  - Not solved: the 32-byte two-vtable constructors with no member
    stores (16 functions, delta group "lacks lwz, rldicl, stw", e.g.
    fn_00f45ac0: the first vtable through the clrldi copy). An empty inline
    root constructor loses the first store, even with `asm volatile("")`
    or a `"memory"` clobber in it, with a virtual destructor, or with an
    implicit middle class. fn_000358f8 (a table of 188-byte elements at
    g + 0x31cc4: the original adds the extsw'd product to g + 0x30000 and
    keeps 7364 as the displacement): typed subscripts and nested structs
    fold the constant into the index (33-43%).
  - Not solved: fn_0078d690 (a global table indexed by a short: the
    original adds the sign-extended index without the clrldi; typed
    arrays and subscripts don't remove it).
  - **fn_0001f324 by hand (+1, src/game/auto_0001f214.cpp):**
    param_homes (a1 and a2 by address) and the branch written as
    `if (a3) { f(a0, &a1, &a2); if (a1 == -1) return -1; }`.
  - Bitfield rotates: the clears already have `bit_clears`
    (`bitfield_clears`); fn_00654e84's remaining difference is the order
    of the stores after it, not the rotate. Constructor vtable stores:
    left to classgen's notes (lines on the 42 two-store constructors).
  - Not solved: fn_005b06e4 (clrldi of the first stub's result before
    or after `ld r31` in a sibling-call epilogue; return and parameter
    types, nesting the calls, pure: no change).
<!-- moss-10 -->
- Cloud session "Moss", 2026-12-21, tenth job (Warden: all-day queue).
  27,622 -> **27,900** (+278; nothing lost at any step; every form
  measured with a restricted run, `WKC2_PERM_ONLY` and from 17:00
  `WKC2_PERM_ADDRS`, so the PC's full permute will find combinations
  with the other forms these runs did not try).
  - **Member arrays: where the member sits in its record (permute.py
    `member_arrays`, +39).** The clone.py batch diff showed the failing
    loose-pass targets were the lifter's `FIELD(T, B + (i*E + C), D)`
    record accesses written as `((marr*)B)->arr[i].v`. GCC splits a pad P
    and the member's offset s in its record as addi `(P & ~15) + (s & ~15)`
    and displacement `(P & 15) + (s & 15)`, so the original's addi and
    displacement fix P and s, and the form must try them: every s up to
    32 that suits the member's size, pad `C + D - s`, `char x_[s]` before
    the member (fn_005713d4: s 8; fn_00572220: s 13). Also with `void*`
    temporaries read only through FIELD inlined first (fn_005713f4).
    Restricted permutes (`WKC2_PERM_ONLY=member_arrays`): +24, then +15.
  - **Bug: permute.py and randperm.py skipped 197 near-misses.** Their
    "already in src/perm" test, `^\S.*?\bfn_X\([^\n]*[^;]$`, took a
    prototype followed by a blank line for a definition (`[^;]` matched
    the newline), so any function some src/perm file calls was never
    permuted or randpermed. Now `[^;\n]$`. All forms on those 194 (48,479
    variants): +7.
  - **`local_pads` (permute.py, default cycle, +17, then +4 with pads up
    to 64 bytes; clone.py the same).**
    Where the original's stack frame is bigger than ours for the same
    code, the local `l` is bigger: `char l[N]` 8 to 32 bytes longer, or
    `struct unk_<a>_l` with `u32 pad_frame[]` at its end (fn_00ec8bf8:
    frame 144 where the lifted `char l[8]` gives 128). clone.py now also
    tries pairs whose lifts are identical but whose frames differ.
  - **`compile_texts` (check.py) used one scratch directory, build/texts,**
    so `tools/research/flag_sweep.py` beside a permute crashed (its
    docstring said it was safe). Now `build/texts_<pid>` on Linux.
  - **The untried flag pairs: a dead end.** 18 sets (`-O2 -fno-tree-pre`
    with -fno-tree-dominator-opts, -copyrename, -if-conversion, -ivopts,
    -tree-copy-prop, -loop-optimize, -crossjumping, -tree-ter,
    -strict-aliasing; `-Os` with -fno-schedule-insns, -tree-dce,
    -tree-ter, -reorder-blocks; `-O1` with -fno-strict-aliasing,
    -schedule-insns, -tree-dce; `-O3` with -fno-strict-aliasing,
    -schedule-insns) over 15,625 near-misses: 2 match (fn_00b0a064 with
    -fno-tree-pre -fno-tree-dominator-opts, fn_0056ffb0 with -Os
    -fno-tree-dce), installed in src/game/flags/. +2. Don't sweep more
    pairs.
  - **`pure_stubs` (permute.py, +101).** A same-length survey of the
    near-misses (only the opcodes differ) showed groups whose prologue
    or epilogue is scheduled differently around a call to a function of
    the same file (fn_0047092c: `mr r29,r3` after `std r28` in the
    original; fn_001a1158: `li r9,0` before `mr r30,r3`). The stub
    declared `__attribute__((pure))` matches: the original's compiler
    must have found the real callee had no side effects GCC cares about
    there. Non-void stubs only (a pure void call is deleted). Lifting
    every stub pure instead loses 1,080 lift matches: keep it a form.
    With float_returns (fn_00432a24: also a tail call returning its
    result) and flips: +5 more.
  - **`bool_stores` (permute.py, +16).** Byte stores of 0/1 written as bool
    (`FIELD(bool, ...)`, or a `u8` member made `bool`): bool is not a
    character type, so GCC may move the epilogue's loads above the store
    as the original does (fn_004e1254). A stored call result also gets
    the callee returning bool (fn_00073430).
  - **`null_stores` (permute.py, +5).** A zero the lift stores as u32 to
    a place the function also stores a pointer to (`FIELD(void*, g, 0) =
    a0; ... FIELD(u32, g, 0) = 0;`) stored as that pointer type, with the
    stores reordered (fn_0044531c and four copies).
  - **`shift_mults` (permute.py, +56).** The lifter writes a multiply by
    a constant GCC expanded to two shifts as those shifts,
    `(int)((u32)(E) << 3) - (int)((u32)(E) << 1)`; written as `E * 6`
    GCC emits the same shifts but allocates E's register as the original
    (fn_008c5128, 6-byte records; fn_001aa390, 48). A lifter fix would
    be the better home (the lift has 6,193 such pairs, most in functions
    that match either way): worth trying with the full cycle.
  - **`param_homes` (permute.py, +11).** A member of the local `l` that
    lies past the original's frame (permute reads the original's stdu)
    is in the caller's parameter save area, 48 + 8k bytes past it: the
    original took parameter k's address (fn_00c9f120: `f(&a1, 1)` with
    `u8 a1`, stb r4,168(r1) in a 112-byte frame; ours made a local and
    a 176-byte frame). The form drops the copy into l and uses `&aK`,
    the parameter taking the member's type. fn_0001f324 (a1 and a2)
    still needs its branches reshaped.
  - **`bool_params` (permute.py).** A parameter stored as a byte declared
    bool (fn_000da904: cmpdi on it in the original). One function by
    hand; the restricted run missed it (address list), so the full
    permute should find it.
  - **`offset_fields` (permute.py, +6).** `FIELD(T, (char*)V + K, D)`
    read through a record at V + K, `((ofs*)((char*)V + K))->v`: GCC
    folds K + D into one displacement for the FIELD form but adds K
    first through the record (fn_0002d404: addi -16; lwz 8, a block
    header). Then any base, `FIELD(T, E + K, D)` with E an expression
    (fn_009a010c: a member's pointer + 36, lhz 6): with the `shift_mults`
    change below, +13. The record names carry the function's address
    (`ofs_<a>_<D>_<T>`): two functions in one src/perm file made the
    first names collide.
  - **`shift_mults` also under a `(u32)` cast** (fn_001439a4: `a1 * 56`).
    tools/lift.py makes the plain `(int)` case itself now (`lift()`,
    WKC2_SHIFT_MULTS=0 turns it off; neutral alone, the same 27,865
    matches), not yet the `(u32)` one.
  - **`modulos` (permute.py, +1).** A remainder the lift wrote as
    `X - X / Y * Y` written `X % Y` (fn_00a79b54: the mullw operands'
    order). Only 10 near-misses have the shape.
  - Next leads: fn_0001f324 (param_homes plus reshaped branches);
    fn_00c2a9b4 (`rldicl 1,63` is a 64-bit `>> 63` the lifter writes as
    a 32-bit `>> 31`: `(long long)(a1 ^ 1) - 1` matches); fn_005b06e4
    (sibling call, r31 saved but unused, epilogue order); the cross-TOC
    `li` before stdu group (fn_005c6e08, six). `build/survey2.py`-style
    surveys of same-length near-misses by opcode pair were the best
    finder today: rerun one after the PC's full permute.
  - Looked at, not solved: fn_00d9e3f8 and fn_00d88cec (hkClass static
    constructors, 96%): the two stack arguments' registers r29/r11 are
    swapped; argument types, temporaries and the order of the store
    before the call don't change it. delta group 3 ("lacks addi", 22), e.g.
    fn_000e4930: `&g.f_8` passed to a call is a TOC entry for g+8 in ours
    and g's own entry plus `addi 8` in the original; defining g in the
    file (permute's defined_globals) gives 94.87% but keeps the TOC+8
    entry. Delta group 12 ("extra extsw", 14), e.g. fn_007c8db4: an int
    parameter passed on (lift.wide_params already makes it long long:
    75%), then the scheduling of `li r7,0` differs. Delta group 5 ("extra
    rldicl"), e.g. fn_00776f7c: a u16 argument zero-extended, with
    scheduling differences all through; not a form fix.
<!-- moss-9 -->
- Cloud session "Moss", 2026-12-21, ninth job (Warden: the 81.63% clone
  cluster, then randperm). 27,569 -> 27,574 (+5), then merged with
  Warden's full permute: **27,621**, nothing lost on either side. Eight
  duplicate definitions in src/perm removed (six clone.py copies of
  functions the full permute also matched, and two older permute
  duplicates, fn_00280650 and fn_001ec9c0). randperm resumed to 4.5 h in
  all on its 1,121 remaining near-misses: no new match (its one find,
  fn_008fb478, clone.py had already).
  Then a fresh unpruned check here and a fresh randperm (1.5 h, 4
  workers, 1,110 near-misses at 60%+ after the full permute): +1
  (fn_000ea5f0), **27,622**. The near-misses left after the full permute
  are hard for randperm: 1 match in 263 rounds.
  - **clone.py, frame size.** The 81.63% cluster (00d8db1c, 00e9e640,
    00f24db8, 00f25074, 00f459ec; template fn_00c928a4 of
    hkReferencedObject_5) has the template's exact code with a 16-byte
    bigger stack frame (`stdu r1,-192` against `-176`). The loose pass
    now also tries the local struct `l` with `u32 pad_frame[d/4];` at its
    end when the frames differ by d: +5. Note for trying such files by
    hand: `try.py` on build/try/ uses the default flags, not the Havok
    units' `-fno-strict-aliasing` (pass `-O2 -fno-strict-aliasing`);
    without it the padded form stops at 89.80% (stores scheduled into
    the epilogue), which looks like a wrong form but is not.
<!-- moss-8 -->
- Cloud session "Moss", 2026-12-21, eighth job (Warden: template groups
  among randperm's matches). 27,529 -> **27,569** (+40 in five pushes, nothing lost at any step):
  clone.py +32, randperm resumed +8.
  - **`tools/clone.py` (new): a matched function's source is its siblings'
    source.** Functions of one shape (the same words apart from `bl`
    targets, TOC offsets and the immediates of li/addi/cmpwi/cmplwi/mulli/
    subfic/ori/xori/andi. and the high halves addis/oris/xoris/andis.)
    take the source of a matched sibling in `src/perm/` or `src/lift/`:
    the file's declarations and that one function, the address renamed,
    each differing immediate's literal swapped (body only, whole text, or
    none). 32-bit constants: the high half combines with a low half in the
    next 4 instructions by the pair's own rule (`xoris`+`cmpwi`:
    `hi<<16 ^ sext(lo)`; `oris`+`ori`: or; `lis`+`addi`: add). Second
    pass, looser key (memory offsets and rlwinm/rld* fields masked too):
    both functions are lifted, and if the lifts have the same tokens with
    each token mapped one way everywhere (identities included, or `0`
    becomes `92` everywhere), the map is applied to the template's source.
    Written to `src/perm/<unit>_c_<address>.cpp`. 2.5 s for all candidates.
    First pass 26 targets, 20 match (+20); loose pass 67 targets, 1 match.
    **`permute_all.sh` now ends with it** (and `lift_all.sh` again if it
    wrote any), so every new permute or randperm match spreads to its
    siblings. Run it after randperm as well.
  - Why the groups are small: 102 unmatched functions at most have a
    matched sibling of the loose shape; the 0x80-byte 0094xxxx run had no
    unmatched members of the same size. The 0057xxxx stores (`pad[25904 +
    off]` structs, 88.89%) do not clone: with a larger offset GCC folds it
    into the `addi` (template `addi 25904; stw 8`, target `addi 25904;
    stw 16`, the folded pad gives `addi 25920; stwx`). What does match
    matches that run: **keep the template's pad and put `char x_[d]`
    before the field** (d = target offset - template offset), now a
    clone.py loose-pass candidate for the lifter's `marr_` element structs
    (+11 of the 0057xxxx run).
  - randperm resumed twice from its state to 2.75 h in all
    (`WKC2_RAND_HOURS` counts the whole history: 1.75 means 0.5 h more
    after a 1.25 h run): 62 of its 1,181 near-misses match now (+8 new to
    check.py this job). Still gaining about 3 an hour at the end.
  - randperm can write a function clone.py already wrote (it read its
    address list before): one duplicate (fn_008fb924) was removed. Build
    `WKC2_RAND_ADDRS` lists after clone.py, from the current check.log.
<!-- moss-7 -->
- Cloud session "Moss", 2026-12-21, seventh job (Warden: full permute
  after the TLS and alignment changes, then randperm). 27,473 ->
  **27,529** (+56 in two pushes, nothing lost at either step).
  - **Full `permute_all.sh` does not fit a session on a 4-core cloud
    machine** with `perm_tried.txt` reset: 15,106 candidates at about 400
    per 12 minutes (~7 hours). Its first chunk (400 functions, 88,000
    variants, 0 match) is in `perm_tried.txt`; the rest was restricted
    with `WKC2_PERM_ADDRS` to the 1,196 near-misses at 60%+ fuzzy:
    186,265 variants, **+9**. The other ~13,500 low-fuzzy candidates
    are still untried since the reset: a full run on a bigger machine
    (or overnight) picks up where this left off.
  - **randperm** for 1.25 h (4 workers) on the 1,181 near-misses at 60%+
    not yet in `src/perm/`, plus fn_00956c58: 226 rounds, **+47**.
    Many are runs of one size (008fb4c8..008fb884 every 0x50, 00942efc..
    00943114 every 0x80): templates a permuter form could match as a
    group. fn_00956c58 only went 3.45% -> 8% (its lifted form; the
    end-pointer form alone is 47.83%, so randperm should start from that
    text if tried again).
<!-- moss-6 -->
- Cloud session "Moss", 2026-12-20, sixth job (Warden: loop alignment
  tolerance, then Pike's end-pointer loops).
  - **What counts as a match changed: loop alignment padding.**
    `check.compare` (used by check.py, try.py, permute, randperm, classgen,
    hkgen, port_usa) still compares instruction by instruction; when that
    fails it tries `aligned_match`: the two functions may differ by
    `nop`s present on one side only, **at most 3 in a row** (16-byte
    alignment), each run **directly before a loop head** on its side (the
    target of a backward `b`/`bc` in the function), and nothing else:
    every other instruction must compare as before (masks, TLS
    relaxation, TOC restore), and each branch inside the function must
    reach the corresponding instruction (displacements crossing the
    padding adjusted). GCC pads loop heads to the alignment boundary
    relative to the function's place in its section, which the original
    link fixed and our per-unit objects do not reproduce. Such a function
    counts as MATCH (100%). **`python tools/check.py --strict`** (or
    `WKC2_STRICT=1` for any tool) turns it off: exact bytes only. With it
    27,460 match where 27,472 do without, the 12 being exactly the
    alignment cases (checked: one `nop` the original has before a loop,
    nothing else). `build/perm_tried.txt` was deleted (the next permute
    starts from scratch). +12 (27,460 -> 27,472), nothing lost.
  - **End-pointer loops (Pike's idea), `permute.py` form `end_loops`.**
    The lift writes `for (B; ; v += K) { body; if (E <= v) break; }`
    behind a `B >= E` guard; the source was `for (v = a->e; v < a->e + N;
    v++)` over a member array of K-byte records. The form declares
    `struct ep_<addr>_<v> { char b[K]; }` and, when B and E share a base
    and (E-B) % K == 0, `struct epo_<addr>_<v> { char pad[X]; ep e[N]; }`,
    then writes the loop with an end pointer (`v < e`, `e > v`, `v != e`).
    It matches only when the parameter itself is declared `epo*` (an
    `int` or `char*` parameter plus a cast gives `clrldi` or swapped
    `cmplw` operands); `!=` never matched. Measured on the examples
    first: of 3,142 unmatched functions with a `cmplw`, 4 have the exact
    shape and 31 any `if (E <= v) break` end test; only fn_00956528
    matches (00956c58 stays at 47.83%, the stores in its body are in
    another order: 32, 0, 4..28; 0012a710 7.95%; 00958550 assigns v in
    the body). Restricted permute on the 31 then the cycle: **+1
    (27,472 -> 27,473)**, nothing lost. The full `permute_all.sh` was not
    run: the form pays for one function, and with `perm_tried.txt` reset
    the next full run is the long one (about 11 minutes plus the cycle);
    worth running once when the machine is free, since variants rejected
    before the alignment tolerance may match now.
<!-- moss-5 -->
- Cloud session "Moss", 2026-12-20, fifth job (Warden: hkgen element
  loops, multiple inheritance, early returns). 27,434 -> **27,460** (+26
  in three pushes, nothing lost at any step). All in `tools/hkgen.py`.
  - **Element-destructor loops (+14).** The lift's loop over m_size
    calling `fn(m_data[i].f_0)` before an hkArray's free is the array's
    own destructor destroying its elements: `hk_oarr0/1<T, C>` (m_size
    tested each pass, or a copy) with `struct hk_rN { hk_ref* p; ...
    ~hk_rN() { p->release(); } }`. Written in the class's body instead
    it is 27% (the original takes the array's address once, `addi
    r30,r3,8`). dtor_shape takes any local declarations now
    (`ELEM_LOOP`).
  - **Multiple inheritance (+6).** Secondary vtables stored first
    (`a0->f_S = &vt->f_K`, then `a0->f_0 = &vt`), the class's members,
    then the bases' stores at 0 and each S in any order: `struct X : A,
    S8, Sc...` with the primary padded to the first secondary and
    vptr-only secondary chains at consecutive 4-byte offsets. **The
    vtable group's layout must match**: K is the primary vtable's size,
    so the root gets `(K - 8) / 4 - 2` placeholder virtual functions
    (and each secondary the gap to the next one); without them the
    `addi rX,rY,K` differs (97%). Not read: the forms with members
    between base levels (fn_00dde958: `0=1 10=1+50 ... 0=2 10=3`), five
    vtables (fn_00d7e238, fn_00dd4268 and the like) whose trailing
    stores interleave, and the 16-byte element loops (fn_00d87398, 19%).
  - **Early returns (+6).** `if (a0->f_4 == 0) { vtable stores; [delete;]
    return; }` then a free of a buffer member and the same stores is
    `~X() { if (m_memSizeAndFlags) hk_tm->deallocateChunk(m_p, m_n, MC);
    }` (GCC duplicated the tail): an object loaded in place, size 0,
    does not free its buffer. The size member is declared in D2s too.
  - **Loop alignment, a checker lead.** fn_00f55208 (and other D0s whose
    D2 twin matches: fn_00e5dc30, fn_00f2da28, fn_00fc6e40) differs only
    by a `nop` the original has before the loop head: loop alignment
    padding, which depends on the function's address in the EBOOT, not
    on the source. Our objects place each function at another
    alignment, so no source matches; `check.py` could accept a missing
    or extra `nop` directly before a loop head (a backward branch's
    target), with the branch displacements after it adjusted.
  - Not done: Pike's lead (loops tested against an end pointer in
    permute.py). hkgen now takes about 9 minutes (34,934 variants,
    368 candidates, 296 match).
- **27,434 match** (2026-12-20 evening). Warden ran `tools/randperm.py` on the
  maintainer's PC for 2 h (16 threads) over the 325 Havok near-misses at 40%+
  (fresh state, per-unit flags): 21 matched (27,159 -> 27,180), then merged
  with main (Moss's hkgen destructors, 27,412): union 27,426, nothing lost; 27,434 after merging main again (27,420), nothing lost.
  Note for the next full `permute_all.sh`: delete `build/perm_tried.txt`
  first (Moss changed how TLS accesses compare).

<!-- moss-4 -->
- Cloud session "Moss", 2026-12-20, fourth job (Warden: the hkgen
  destructor generator over game code, then multiple inheritance).
  27,350 -> **27,420** (+70 in five pushes, nothing lost at any step).
  - Game code: the game's own deleting destructors call an out-of-line
    `operator delete` (no thread memory: only 11 game functions call
    Havok's deallocateChunk, 105 unmatched ones touch r13 at all, mostly
    large), and the unmatched ones that lift and start with a vtable
    store are few (151 below 400 bytes, mostly constructors; classgen
    has 429 D0s). Running the generator over every function found 17
    more candidates, 8 matched, all in the library above 0x1014000
    (fn_0102bfe8 and the like, `-O2`): no game-code gain.
  - Havok gains came from new member kinds in `dtor_shape`/`dtor_source`
    (`tools/hkgen.py`), each a level's item after its vtable store:
    `('o', off)` a member object's out-of-line destructor `fn(&a0->f_N)`
    (a placeholder class with `~M() throw()`, sized to the next member:
    without `throw()` a landing pad, 4%); `('p', off)` a pointer released
    in the destructor's body `if (m_p) m_p->release();` (body statements
    come before the member destructors); `('n', off)` the same and
    `m_p = 0`; `('u', off)` a member holding a pointer whose inline
    destructor releases it unconditionally (`fn(a0->f_N)`). A last call on
    this is a base destructor defined elsewhere (chains starting with
    `x`: the root's `virtual ~b0();` only declared) or `::operator
    delete` of a D0 (a `v` root). Call targets are masked, so placeholder
    names compare equal. Candidates are every function up to 400 bytes
    with a store at offset 0: 305, 270 match; hkgen takes about 7 minutes
    (28,195 variants).
  - Not done, lead 2 (multiple inheritance): 18 Havok destructors store
    a second vtable (`a0->f_10 = &vtable->f_50`, then `f_0`), most also
    with an element-destructor loop over an hkArray of a class type
    (`for i < m_size: fn(m_data[i].f_0)`, 7 of them) or five vtable
    pointers (fn_00d7e238). Needs `struct X : A, B` with B at the second
    vtable's offset, and the order of the stores (lifted f_0, f_10, f_0)
    to come out of GCC's dead-store removal.
  - Left over, by count (`build/try/m/hstop.py`-style survey of Havok
    callers of deallocateChunk that lift): 43 begin with locals (loops:
    element destructors, `clear()`s that are not destructors); 13 parse
    fully but do not match (e.g. fn_00cdd428, fn_00c91664, the four
    three-store D0s of class 32); 9 have an early return when a flag is
    0 (`if (a0->f_4 == 0) {...; return;}`, fn_00f7f14c: a destructor
    that skips the free for a non-allocated object).
<!-- moss-3 -->
- Cloud session "Moss", 2026-12-20, third job (Warden: more hkArray
  coverage, Havok only). 27,105 -> **27,350** with main merged (+245 of
  Moss's own: 12 + 16 + 52 + 123 in four pushes, nothing lost at any step).
  - **Thread-local variables, initial-exec relaxed by the linker.** Havok
    keeps the thread pointer address in a callee-saved register across
    calls (`addis r14-r31,r13,ha` once, then `addi rY,rX,lo` each use:
    786 such addis in Havok, 91 in game code, none in a matched function
    before). A `__thread` variable defined in the file never does that
    (GCC recomputes the addis after every call, at any -O). An `extern
    __thread` gives initial-exec code, `lwz rX,x@got@tprel(r2)` (held across
    calls like any load) and `add rY,rX,r13 <R_PPC64_TLS>`, which the
    linker relaxes to exactly the original's `addis rX,r13` / `addi
    rY,rX`. `check.py` now compares those two instructions as relaxed
    (`relax_tls`, relocation kinds `tls_got`/`tls_use`; indexed `@tls`
    loads and stores map to their D-form). `lift.py` declares a
    function's `__thread` variables `extern` when the original has an
    addis from r13 into r14-r31, defined otherwise (fn_00bbe524 needs the
    defined form: it recomputes). Alone that matched 3 lifted functions;
    it is what made the destructors below match. **Delete
    `build/perm_tried.txt` before the next full permute**: the checker
    compares differently, and the lifter's TLS change makes new variants.
  - **`tools/hkgen.py` destructors** (`src/hk/<unit>_dtor.cpp`,
    `config/symbols_hk.txt`, loaded by `common.load_symbols`, used by
    lift.py like symbols_cls): a lifted Havok function that is only, per
    level, a vtable store followed by that level's hkArray frees
    (`if (cap >= 0) deallocateChunk(tls, data, (cap & mask) * size, 24)`,
    offsets falling), maybe ending in Havok's inline `operator delete`
    (`deallocateChunk(tls, this, (u16)this->f_4, MC)`), is written as C++:
    `struct hk_thread_memory { void deallocateChunk(void*, int, int)
    throw(); }; extern __thread hk_thread_memory* hk_tm;`, a `hk_array<T, C>`
    template whose destructor frees, element structs `hk_e<size>`, and
    classes `hkd_<addr>_b0..bN` (each `v`: an inline virtual destructor,
    or `i`: implicit) with the arrays as members of their level, the
    most derived `hkd_<addr>` having an out-of-line `~hkd_<addr>() {}`
    and, for a D0, `operator delete(void* p) { hk_tm->deallocateChunk(p,
    static_cast<b_mem*>(p)->m_memSizeAndFlags, MC); }`. Tried over every
    chain of 1-5 levels starting with `v` and every level for
    `u16 m_memSizeAndFlags; short m_referenceCount;` (hkReferencedObject:
    in a D0 it must be a level above the root, hkBaseObject, for the
    register choice). `throw()` on deallocateChunk is needed (without it
    a landing pad, and the size is not hoisted). 209 candidates, 200 match,
    including fn_00fe50dc (the 86.4% three-vtable D0 of earlier notes)
    and the 80/88-byte families. hkgen takes about 2 minutes now (22,749
    variants): it lifts every Havok function with the capacity mask or a
    thread pointer access.
  - Element sizes read from the lifted size: `(cap & mask) << n`, a sum
    or difference of two shifts (12 = <<4 - <<2, 40 = <<3 + <<5),
    `(cap << 1) & 0x7ffffffe` (2), a bare `cap << n` for n >= 2 (the
    shift drops the flag bits), no shift (1).
  - Not matched (9): fn_00dbd838, fn_00dbd8a0, fn_00dbe2e0, fn_00db9460
    (D0s with three vtable stores, memory class 32: 23% at best; the
    original saves r28/r29 and holds the vtables in them though nothing
    lives across the call; with deallocateChunk not `throw()` no
    better), fn_00c91664 (one level, class 22), fn_00dae888 (4 levels,
    class 32), fn_00e712f8/fn_00e71404/fn_00e714f4 (three 4-byte arrays).
  - Not done from the job: pushes merged into an if/else, addresses from
    temporaries of temporaries, expandOne/setSize/removeAt. The Havok
    lifted functions with the capacity mask whose signature is not a
    destructor's (128) are those: 29 `void* fn(a0, int)`, 20 `void*
    fn(a0, a1*)` and so on (survey script idea: lift every Havok function
    with the mask, group by signature).
  - Leads: (1) the same destructor generator for game code (Wren's and
    Pike's areas): the extern TLS form and the size member above the
    root may also be what the game's deleting destructors need. (2) The
    multiple-inheritance destructors (a second vtable store at f_10 and
    the like, 14 with the mask) need dtor_shape to accept stores to other
    offsets (a second base). (3) A full permute over Havok with the new
    checker (CPU job), since 786 TLS sites were unmatchable before.
- Cloud session "Wren", 2026-12-20, third job (Warden: classgen's forms
  for the game-code constructors with landing pads). 27,105 -> **27,113**
  (+8, nothing lost). Scored with `build/try/w/cgscore.py`-style batch over
  every unmatched game-code constructor whose code calls `_Unwind_Resume`:
  only 58 of them get a `_base` form from `constructor()` (best 82.4%,
  none matched). The cause of the 12% group: the base destructor's
  landing pad covers the call to a placeholder `stub_*`, but a static
  stub with an empty body cannot throw, so GCC gives it no landing pad
  and makes it a tail call. `classgen.py` now also tries every
  constructor form with landing pads through `throwing_stubs()` (as the
  destructors already were) and writes the matches to
  `src/cls/<unit>_eh.cpp`: 8 matched (four C1/C2 pairs of `*_TRGPOINT`).
  Then 27,113 -> **27,141** (+28): `object_destructor()`, a new
  classgen form for destructors with a landing pad whose lifted code is
  member destructor calls (`fn_X(&a0->f_N)`, offsets falling), one vtable
  store at 0, then calls on a0. The class has no vtable: its first member
  (at 0) is an object with an inline virtual destructor (the vtable store
  and its body's calls), over empty bases whose destructors are the
  remaining calls (the last out of line). The tell is a second landing
  pad that jumps into the first one at its last call. Found from the
  "call before the vtable store" reject of `constructor()` (the
  `CMyMQEx` message queues of the menu controllers, `fn_00126b70`).
  Not solved, with the percentages:
  - `fn_000cb558` (and its twin `fn_000cb764`): classgen's form 81.6%;
    inline helpers `wkc2_p2(u32*)` over the 8-byte sub-objects at
    0x120/0x128/0x130, all orders, 91.8% (previous job). Written as
    members instead (`struct P { u32 a, b; P(); }` at 0x120/0x128/0x130,
    `struct M { M(); }` at 0xfc for `fn_000d8d54`, the u32 fields in the
    mem-initializer list) the structure is exact (each sub-object through
    its own register, every store after the member call) at 79.6%; the
    order of the stores after the call is the only difference. The
    original's order, 0x140, 0x11c, 0x13c, 0x124, 0x12c, 0x128, 0x120,
    0x134, 0x130, 0x138, comes from none of the 260 init list or body
    splits of the u32 fields over four `P()` forms. A 16-byte
    `struct Q { u32 p[4]; }` at 0x120, any order: 36.7% (one register).
  - `fn_00ae948c`/`fn_00ae9428` (destructors, `CGamePadPS3_4`): classgen's
    root/hidden form 88.0%. Only the first vtable store is scheduled
    one slot early (before `mr r31,r3; clrldi r3,r3,32`); the stub taking
    the class pointer, or as a member function: no change.
  - The other constructors with landing pads that `constructor()`
    rejects, by cause, over all game code: the header is not
    `void fn_X(unk_X_a0* a0...)` (128: mostly destructors and functions
    returning a value); two or three vtable stores (93); one call before
    the vtable store not on a0 (50, the `object_destructor` shape among
    them); other calls before it (20). 176 of them have a landing pad
    with no call (an inline base destructor: only its vtable store),
    which is the lifter's (GUARDS) shape, not classgen's.
  - Two vtable stores, the first at once, and a landing pad that only
    stores the first vtable again (`fn_00647664`, `fn_00648470`,
    `fn_006e6818`): `base_constructor` with the base given
    `virtual ~B() {}`, calls allowed in the body and throwing stubs,
    15.6%/8.3%. GCC deletes our first store as dead and reloads the
    vtable in the pad; the original keeps it (in r30, three saved
    registers), so something in the base's constructor keeps it alive.
    Not committed.
  - `object_destructor` with the class's own destructor body before the
    member destructors (`fn_005cce74`/`fn_005ccf40`: a call
    `fn_000368d4(&f_5dc, 1)`, then the members): 41%/55%, the structure
    close but the registers (an extra copy of this in r30) and the
    landing pads differ; no new match over the cycle, not committed.
  - What is left of the `object_destructor`-like shapes among the
    unmatched functions with landing pads (calls on members, one
    vtable store, calls on a0 after it) is mostly constructors: other
    work before the vtable store.
  Next leads: the store order of `fn_000cb558` after its member call (an
  order the scheduler gives, perhaps from the u32 fields as members of
  their own); the first-vtable-store scheduling of `fn_00ae948c`; and
  the 42 constructors with two vtable stores and an empty landing pad.
  Then 27,141 -> **27,145** (+4): `bit_clears` in `permute.py`, the
  `bitfield_clears` rewrite for functions that are not constructors
  (plain, `reorders()[:16]`, `flips()[:4]`). In the default cycle
  and `WKC2_PERM_ONLY=bit_clears`; 1,129 variants over the 15,508
  near-misses, so far fewer than the 430 bit clears are in the shape
  `ROT_CLEAR` reads (`x = rotr(rotl(x, k) & M, k)` on a member).
  **27,157** merged with main (27,153), nothing lost.
  Then 27,157 -> **27,159** (+2): `with_helpers()` in `classgen.py`, the
  helper sub-objects Warden asked for. A sub-object the lift writes word
  by word (`((u32*)(&this->f_c0))[i] = 0`, and `this->f_c0 = 0` for
  word 0) becomes a member `struct <cls>_s<off> { u32 w[n]; <cls>_s<off>()
  { w[0] = 0; ... } };` whose inline constructor sets the words in index
  order (or the lifted order), with `with_members` on top when there are
  member constructor calls too. Its own `this` pointer gives the stwu of
  the first word, and C++ runs it before the body: `fn_0081c174` and its
  twin `fn_0081c240` (16 words at 0xc0, then a bit clear and a call in
  the body). `fn_000cb558` gets the exact structure from it (77.6%, the
  store order after the member call differs, see above).
- Cloud session "Wren", 2026-12-20, second job (Warden: member_ctors
  for other store types, the "lacks addi" group, the constructors below
  10%). 27,035 -> **27,041** (+6, nothing lost); **27,105** merged with
  main (27,099), nothing lost. Measured with
  `WKC2_PERM_ONLY=ctor_bitfields,member_ctors,ctor_floats` over 15,549
  unpruned near-misses, then classgen, lift_all, port_usa, check.
  - **`ctor_bitfields` (+4, default cycle):** the lift writes a one-field
    bit clear as `x = rotr(rotl(x, k) & M, k)` (rlwinm/rotlwi; 430 of them
    in an unpruned lift, most outside constructors). `bitfield_clears`
    turns it into a bit field of width w (`M` clears the top w bits) at
    bit k set to 0 (`struct wkc2_bf_<addr>_<k>_<w> { u32 a : k; u32 b : w;
    u32 c : 32-k-w; }`; the name carries the address because files merge),
    which GCC compiles to the same pair. As a bit field the store also
    keeps the sub-object's sthu after it. fn_00636bb4/fn_00636fb8 (with
    member_ctors, u16 helper), fn_00886ee4/fn_008870d0. **Lead for Pike:**
    `bitfield_clears` on non-constructors (only constructors try it now).
  - **`member_ctors` now also gets the may_alias types when the code has
    one plain a0 store left** (`ctor_chain(..., routes=[(0, 0)])` needs
    only one): +2 in the Havok range (fn_00f2704c, fn_00f270fc). The u16
    (sthu) helpers already worked: fn_00636bb4.
  - **stfsu (floats), not solved.** fn_000d8d1c (56 bytes, and its D2
    twin): the original stores a 0.0f vector through `lfs f0` and `stfsu`,
    but GCC 4.1 stores every float zero we wrote as integer zeros (`li;
    stw`): member stores, a helper on `float*`, a helper taking the value
    as a parameter, chained assignment, a local `float z`, and flags -O1,
    -Os, -fno-gcse, -ffast-math, -fno-tree-ccp/-dominator-opts/-copy-prop:
    7-21%. The source must hide the value (an extern constant, a call's
    result?); unknown.
  - **`ctor_floats` (0 new, ONLY mode only, not in the default cycle):**
    float_zeros' sets (the original's zero-register groups first) with
    ctor_chain/ctor_tails. fn_00833434 ("lacks addi" group: f_24/f_28 and
    the other four zeros come from different `li`): 27% -> 54.5% with
    f_2c..f_38 float; a brute force over 3 orders x 128 routings gives
    81.8% at best (the vtable in r10, not r11). The rest of the "lacks
    addi" group (32 near-misses incl. twins) is mixed: AltiVec copies
    (fn_0009b1b8), long bodies; no common shape found.
  - **Constructors below 10% (231 in game code): 190 have exception
    landing pads** (79 KB). They are classgen's (base class + member
    objects with cleanups); the lifter forms score them near 0%. Its form
    for fn_000cb558 (base ctor + member ctor + pad calling the base
    destructor) is at 81.6%: only the order of six stores into three
    8-byte sub-objects at 0x120/0x128/0x130 differs (each reached through
    its own register). As inline helpers on `u32*` (all 6 orders x 8
    internal orders, and a two-pair helper): 91.8% at best. A
    single-address harness of classgen's constructor forms is in
    build/try/w/cg1.py (not committed). Next: score classgen's forms for
    all 190 and group what remains; member sub-objects through helpers in
    classgen (`with_members` only knows calls) look like the lead.

<!-- moss-2 -->
- Cloud session "Moss", second job, 2026-12-20 (4 cores, Havok only):
  27,054 (merged main) -> **27,099**, nothing lost at any step.
  - **randperm.py now compiles with each unit's flags** (`permute.flags_at`,
    the flags the function's src/perm file gets from config/flags.txt), so
    Havok near-misses are scored and installed under -fno-strict-aliasing.
    A saved state without the new `unit_flags` mark still loads: on resume
    its non-default-flag functions (current and start forms) are scored
    again once. Tested fresh and resumed on 5 Havok near-misses.
  - **`hk_pushes` in tools/permute.py (default cycle; +19):** an inlined
    `hkArray<T>::pushBack` inside a longer body. The lifter writes the rest
    of the block twice (after the capacity test, and after the
    `_reserveMore` call with its r3 as a result); the form takes the
    element store, the `m_size + 1` store and the temporaries computed from
    the array out of the then-branch, drops the reserve path, and writes
    `((hkarr_<fn>_k*)A)->pushBack(v)` with a small hkArray struct (array
    members as `((u32*)A)[1]`, `FIELD(u32, B, N)` or `p->f_N`; element
    u32/int/void*/float/u16/u64/vec/u8 by size), each push alone and all,
    also void. 60 of 374 lifted functions with the capacity mask take it.
    Not taken: pushes the lifter already merged into an if/else with joined
    temporaries (hkErrStream_34), 12-byte struct elements (n*12 as
    `(n<<4)-(n<<2)`), and lifts where the store's address is built from
    temps of temps. The hkArray structs must be named per function (a
    src/perm file holds several: a shared `hkarr_0` failed to compile).
  - **Frames (lift.py; +37 by lifting, most in game code):** `locals_size`
    ends the locals at the lowest register save slot (GCC leaves gaps:
    fn_00dee8e8 saves r28, r29, r31 at 224-248), and `pad_locals` pads a
    buffer whose address is rounded down to 16 bytes (`addi rA,r1,d;
    rlwinm rB,rA,0,0,27`, Havok's getVtable() union) from a 16-byte
    shortfall instead of 64.
  - **held_stores with store_swaps** (default cycle, and
    `WKC2_PERM_ONLY=held_stores`): over the 120 Havok static initializers
    (callers of the hkClass constructor fn_00c92cd0): 8 match, fn_00dee8e8
    among them.
  - Havok deleting destructors with the inline operator delete (Wren's
    fn_00fe50dc note above; my 80/88-byte groups in the first Moss entry):
    the same wall from two sides, 85-86.4% with only register choice
    left. Not worked on further in this job.
- Cloud session "Wren", 2026-12-20 (4 cores): constructor patterns.
  26,830 -> **26,874** alone (+44, nothing lost; one USA port renamed:
  00a41c44 is now `.u_00763214`, identical bytes). Measured with
  `WKC2_PERM_ONLY=ctor_swaps,member_ctors` over the 15,757 near-misses of
  an unpruned lift (about 45,000 variants, 9 minutes), then classgen,
  lift_all, port_usa, check; **27,035** merged with Moss and Pike
  (26,991), nothing lost. Both forms are in the default cycle.
  - **Scoring the ctor_chain/ctor_tails near-misses** (script
    build/try/w/score.py, not committed: best fuzzy per function over a
    set of forms, and the instruction-kind delta of the best one): 1,606
    near-misses get a ctor_chain form, 569 of them below 0xbd0000. Best
    scores there: 252 below 10%, 79 10-20%, 55 20-30%, 47 30-40%, 18
    40-50%, 32 50-60%, 20 60-70%, 26 70-80%, 28 80-90%, 12 90-100%.
    Biggest delta groups (game code): "extra - lacks -" (78: order and
    registers only), "extra addi,stw lacks stwu,mr" (40), "lacks addi"
    (16), stwu/stfsu/sthu/stbu relatives (about 30 more).
  - **`ctor_swaps` (+14):** ctor_tails on its store orders with two
    neighbouring stores exchanged (member order first, then the lifted
    order; at most `SWAP_LIMIT` = 160 forms a function), with one bool set:
    the u8 members set only to 0/1, except bytes inside a range a call
    fills (`fn(&a0->f_4, src, 32)` covers f_4..f_23; `swap_bools`).
    fn_0090c44c and seven copies: sorted order except `f_80 = -1` before
    `f_7c = 220`, f_78/f_8c bool, f_23 u8. Also 00798474/800, 007b37f0/e90,
    007b8e1c/9340. All bool sets (as ctor_tails) times all swaps is about
    600,000 variants over the 1,606: too many, hence one bool set and the
    cap.
  - **`member_ctors` (+30):** member_helpers' sub-object helper (the stwu)
    with its stores in **member order** (`member_helpers(code,
    ordered=True)`), the remaining stores as lifted, in member order, and
    with neighbours swapped, plain and with the u8 flags bool, and the
    vtable members may_alias (ctor_chain's types, `routes=[(0, 0)]`: no
    alternation). Without the may_alias vtable the vtable store moves
    after the helper's stores. fn_00626a60: `stwu r0,132(r9)` / `stw
    r0,8(r9)` / `stw r0,4(r9)` comes from `p[0] = 0; p[1] = 0; p[2] = 0;`
    (the lift has 0, 8, 4, the scheduled order: 92.9% at best), then f_74,
    f_24, f_9c. Constructors only (a vtable store in the code).
  - **fn_00fe50dc (Quill's three vtable stores): not solved, 86.4%.** It
    is the **deleting destructor (D0)** of the class whose D2 is
    fn_00fe50bc (matched by classgen: root, hidden0, base1, D), with
    Havok's inline `operator delete`:
    `hkThreadMemory::getInstance().deallocateChunk(p, b->m_memSizeAndFlags, 2)`
    (`r7` is not a 5th argument, only the register that holds the root
    vtable; the call takes this, p, size, class). This is Havok code (Moss's
    area); the same shape is fn_00f585e8 (class 11) and fn_00f81b28 (55),
    and 42 functions of the Havok range use the inline delete (7.3 KB).
    Tried, best %:
    - the lift's struct form (4.5%); C++ classes R/B/C with `~A()` doing
      the call (4.4%: clrldi r7 for `*(void**)this` or `_ZTV1A+8`);
    - root/hidden0/base1/D with a static inline `operator delete(void*)`
      in hidden0 reading `static_cast<H0*>(p)->f_4` (77.3%; with f_4 in
      the root 63.6%: the lhz is hoisted above the vtable stores); reading
      `*(u16*)((char*)p + 4)` the same 77.3%; `volatile` 45.5%;
    - the delete in B1 or D or every class, a `Mem::gi()` reference
      getter, a `__thread TM*` instance, an enum memory class, a sized
      delete, u32/int size, passing b instead of p: all 77.3%;
    - implicit levels: n1 between hidden0 and B1, n2 between B1 and D:
      (0,0) 77.3, (1,0)/(0,1) 68.2, **(1,1)/(2,0)/(0,2) 86.4**, three or
      more 23-29%. At 86.4% the instructions and the copy register (r11)
      are right; left: the root vtable is loaded first and into r5 where
      the original loads base1's first (r10) and the root's into r7. The
      dead stores of the implicit levels each take a register in
      local-alloc (r8, r7, r6), which is why the count matters;
    - flags at (0,0) and (1,1): -fno-schedule-insns, -fno-strict-aliasing,
      -Os, -O1, -fno-sched-interblock, -fsched-spec-load, -fno-sched-spec,
      -frename-registers: no better;
    - a 5th argument (`*(u32*)p`, `*(void**)p`): 4-35%.
    Next idea: sched1 picks the root's load first because its store feeds
    the loads after it (highest priority); the original may have one less
    true dependence there (a root vtable store the tls load cannot alias).
  - Ideas not done: the 252 constructors below 10% (mostly deleted or
    reordered vtable stores, worth a delta pass of their own); the
    "lacks addi" group (16); stfsu/sthu/stbu versions of member_ctors
    (member_helpers takes them, untested).
<!-- moss -->
- Cloud session "Moss", 2026-12-20 (4 cores): Havok patterns (0xbd0000 up,
  `-O2 -fno-strict-aliasing`). 26,832 -> 26,858 alone (+26), **26,983**
  merged with Pike/Wren, nothing lost.
  - **hkArray is the Havok shape to teach.** 646 Havok functions contain
    `clrlwi rX,rY,2` (`m_capacityAndFlags & 0x3fffffff`, hkArray's
    capacity mask) and none of them matched. hkArray<T> is
    `{ T* m_data; int m_size; int m_capacityAndFlags; }`. The lifter cannot
    write them back: pushBack's two paths (with and without the
    `_reserveMore` call, fn_00c86620) come out as two copies of the tail,
    and the r3 left over from the call's argument becomes a return value.
  - **`tools/hkgen.py` (new, in permute_all.sh after classgen; +19):**
    functions that are one `m_array.pushBack(e)` on a member: tries the
    offset the code adds to r3 (or 0) x element u32/void*/u8/u16/u64/float
    x by value/const ref, compiled with the unit's flags, matches to
    `src/hk/`. fn_00e05e58 matched on the first hand try:
    `struct A { u32* m_data; int m_size; int m_capacityAndFlags; void
    pushBack(u32 e) { if (m_size == (m_capacityAndFlags & 0x3fffffff))
    fn_00c86620(this, 4); m_data[m_size++] = e; } };`. Not covered yet:
    struct elements built from several arguments (fn_00cf23bc, 12-byte
    element from a1..a3, array reached through `this->f_8 + 64`), and the
    many larger functions with pushBack/expandOne/setSize/reserve inline
    in a longer body. Next: more templates (expandOne, setSize, removeAt,
    struct elements), or a lifter idiom that merges the reserve call's
    paths. The hkArray destructor (`if (m_capacityAndFlags >= 0)
    deallocateChunk(m_data, (cap & mask) * sizeof(T), 24)`) is already
    classgen's member_destructor.
  - **permute.py compiled every variant at plain -O2**, also Havok ones,
    whose src/perm files are then built with -fno-strict-aliasing (and
    classgen.py its work files, whose paths match no flags.txt pattern).
    Both now use the flags of the file a match is installed in; flags other
    than CFLAGS go into the tried digest (so nothing tried at -O2 is
    skipped). classgen gave the same 845 either way. **randperm.py still
    compiles everything at CFLAGS** (left unchanged on request): for
    Havok near-misses run it with `WKC2_CFLAGS="-O2 -fno-strict-aliasing"`
    and a Havok-only `WKC2_RAND_ADDRS`, or teach it the same per-unit flags.
    Permute over the 202 Havok near-misses at 60%+ with the right flags:
    +7. The other ~2,500 Havok near-misses were not permuted (a full
    Havok permute on 4 cores is over an hour): a lead for a bigger machine
    (`WKC2_PERM_ADDRS` with the Havok near-misses).
  - **Havok static initializers** (deltas group "ours extra extsw", 31,
    348 bytes x15, fn_00dee8e8; and "extsw x2", 10): two hkClass
    constructions (fn_00c92cd0, 14 arguments) and two hkTypeInfo-like
    4-word globals, the second's vtable from `getVtable()` (a 16-aligned
    local union holding the object, built by the finish constructor
    fn_00e5e6e4(buf, 0)). Three fixes: (1) lift.py: a callee parameter that
    one call passes an address in and another a constant is `void*` (the
    parent class; as int it was sign-extended); (2) lift.py `locals_size`
    counted the `std r31,d(r1)` stores of outgoing stack arguments as
    register saves, so the union was not padded to the original's frame;
    (3) permute `held_stores`: the read of the local held in a temporary
    before the stores (`u32 vt = l.f_0;`). fn_00dee8e8 then matches by
    hand with the first global's stores in order f_0, f_8, f_4, f_c and
    the second's in member order (build/try/m/o/t_tmp.cpp, not committed);
    held_stores only pairs the hold with the lifted or the all-sorted
    order, so it gave 2 elsewhere (fn_00def254, fn_00d80a08) but not this
    family. Next: held_stores combined with store_swaps / per-run sorting.
  - **Havok deleting destructors (groups "lacks lwz x2, stw x2", 52 of
    88 bytes, and "lacks lwz, rldicl, stw", 44 of 80 bytes): closer, not
    solved.** The RTTI names of their vtables (`build/vtables.json` via the
    TOC slots) give the real chains, e.g. fn_00dd310c stores hkpNullAgent,
    hkpCollisionAgent and (through the `clrldi` copy of this that is
    operator delete's argument) hkBaseObject; fn_00f75f00 stores
    hkaAnimatedReferenceFrame and hkBaseObject. As real C++ (`struct BO {
    virtual ~BO() {} }; struct RO : BO { virtual ~RO() {} u16 m_mem; short
    m_ref; }; struct X : ... { void operator delete(void* p) {
    TM::getInstance().deallocateChunk(p, static_cast<RO*>(p)->m_mem, MC); }
    virtual ~X(); }; X::~X() {}` with `__thread TM* tm` defined in the file,
    local-exec) the stores survive exactly as in the original: the
    out-of-line ~X's `this` is DImode and the inlined bases' an SImode
    subreg, so only the last base store through the subreg survives flow's
    dead-store removal. 88-byte family: 77% with X : M : RO : BO, **86.36%**
    with 4+ levels of inline virtual destructors (or 2 implicit levels); the
    80-byte family 85% with X : RO : BO. Only register choice is left (80:
    the TLS address in r11 where the original has r9; 88: hkBaseObject's
    vtable in r5 for r7). Unchanged by: operator delete in X/RO/the middle,
    sized delete, getInstance through a reference/pointer/function, TLS as
    a struct member, extern local-exec TLS, casts through other types or
    inline helpers, 40 single -fno-* flags. The original seems to have one
    more pseudo live early (that takes r11, then is folded away, as in
    ctor_chain). Scripts in build/try/m/ of that session (gen2.py,
    gen3.py, var.py; not committed).
  - build/try/m/vt.py (not committed; 20 lines): for a function, the RTTI
    class name of each vtable it loads from the TOC (toc_bases from
    classgen.py + build/vtables.json). Worth a tool: it names the classes
    of every Havok constructor and destructor.
<!-- pike2 -->
- Cloud session "Pike", 2026-12-20, second job (Warden: widen
  int_index_loops).
  - Why int_index_loops gave up (351 near-misses below 0xbd0000 with an
    int pointer step, `_il_fail` codes in permute.py): 246 had no
    `for (v = 0; v < N; v++)` loop with the steps at the end of its body
    (253 loops are `do {} while`, 118 `for (;;)`, others have a variable
    bound or steps in mid-body), 37 a start that is not a parameter plus a
    constant, 5 a pointer read after the loop, 4 more than two
    assignments, 7 field clashes; 52 applied.
  - **`index_loops` in tools/permute.py (default cycle; +8):** the widened
    form. Loops: `for (i = 0; ...; i++)` with any bound, and `do {} while`
    with a counter from 0 stepped by 1. Pointers: int, u32 or void*,
    stepped once at the body's top level, used only before the step,
    starting from a parameter, temporary, member or global member (plus a
    constant or as `&b->f_X`). A pointer read after the loop keeps its own
    steps. Five spellings: subscripts with a cast base, through a local
    `O*`, a typed **element pointer walked with `p++`** (cast base, or the
    parameter declared `O*`), and subscripts on the retyped parameter.
    The walk is new and matched fn_0093c1ec (subscripts there are 89%:
    GCC folds the member offset into the induction variable's start);
    the subscript form matched fn_008898d8 as before. 152 of the 351 get
    variants (7,000 in all), 8 match: 26,947 -> **26,955**, nothing lost.
  - Most of the 152 come out no closer than the lifted form (sampled 30:
    two improved). The originals mostly walk a pointer and differ
    elsewhere: fn_0014da78 returns the found element through a clrldi of
    the 64-bit walker each pass (19% in every spelling).
  - **`pointer_walks` in tools/permute.py (default cycle; +8):** the walk
    on its own, for any loop (also `for (;;)` and do loops without a
    counter) and any start: each variable set once before a loop and
    stepped once in it, read through FIELD at offsets inside one step,
    becomes a record pointer walked with `p++`. Started as lifted, as
    `((pwo*)(B))->e` (a member array at the start's constant), or from
    the parameter declared `pwo*` (when nothing else reads it: only this
    one matched fn_0093c1ec, the others leave a clrldi on each access).
    Each variable alone and all at once. WKC2_PERM_ONLY=pointer_walks:
    19,064 variants, 8 match (1 from 0xbd0000 up); 26,955 -> **26,963**,
    nothing lost; **26,991** merged with Moss's Havok work.
  - Lead 2 (direct calls skipping three registers): **nothing to gain.**
    A complete callee scan already gives the count (`nint` in
    gather_args), so "when the callee reads it" is the existing rule.
    Bridging three registers for direct calls whose scan is incomplete and
    for function-pointer calls: 26,991 -> 26,991, no match gained or lost
    (reverted).
  - Looked at, not solved: fn_003f6fd4 (83%, a count of negative members
    over 16 records of 120 bytes; the lift's twin accumulators give
    r10 where the original has r3; one accumulator, `u16`, `if (x < 0)
    n++` all 22%), fn_001a28ec (92%, prologue order only), fn_0014da78
    (above).
  - Of the 414: index_loops and pointer_walks give variants for about
    half; most of the rest are `for (;;)` and do loops without a counter
    whose pointers are also compared or returned (loop exits), which
    neither form rewrites.
<!-- /pike2 -->

<!-- pike -->
- Cloud session "Pike", 2026-12-20 (4 cores): patterns in non-constructor,
  non-Havok near-misses (groups from `tools/deltas.py` with addresses from
  0xbd0000 up, `hk*` units and lifts storing `(void*)(g_...)` into a0 left
  out: 875, 723 and 637 near-misses).
  - **`member_bases` in tools/permute.py (default cycle; +10):** group
    "ours lacks addi" (109 near-misses). The original adds a constant to a
    computed 32-bit base *before* the clrldi (`add; addi r4,r4,1424;
    clrldi; stfs f1,0(r4); stfs f2,4(r4)`), where the lifted
    `FIELD(float, (expr) + 1424, 4)` folds the 1424 into each displacement
    after it. `char* p = (expr) + 1424;` alone does not keep it; the
    address of a member array of a struct cast from the base does:
    `struct mb { char pad[1424]; char m[1]; }; char* pb0 = ((mb*)(expr))->m;
    FIELD(float, pb0, 0) = f0; ...`, and the accesses in offset order (the
    lifted order is sched's). fn_00570f1c (a float triple in 44-byte
    records), fn_00aff838/868/894 match. The form: each `FIELD(T, B + K, D)`
    with B not a plain name, one pointer per (B, K) declared before its
    first use (dropped when a variable of B is assigned or its block ends),
    as lifted and with runs through one pointer in offset order.
    WKC2_PERM_ONLY=member_bases over 12,765 near-misses: 4,970 variants,
    50 s, 10 match; 26,830 -> **26,840**, nothing lost.
  - **Virtual calls passing three parameters on (tools/lift.py, +15):**
    `this->vf27(a1, a2, a3, 0)` leaves r4-r6 untouched and sets only r7;
    gather_args bridged at most two untouched registers before a constant,
    so the lift had no arguments (16 88-byte functions at 0x7f2b40-0x7f9f08,
    `return 3 - (vf27(...) == 0)`-like, group "lacks addi"). Now three for
    virtual calls only (`gather_args(..., gap=3)`): for direct calls a
    constant after three untouched registers was scratch (fn_0015033c's
    `li r9,0` is its return value; 9 matches lost when every call took 3).
    26,840 -> **26,855**, nothing lost.
  - **`member_addrs` in tools/permute.py (default cycle; +55):** the
    same idiom for pointer values: `(void*)(B + K)` as
    `(void*)((ma*)(B))->m` (address of a member at K). fn_00148078
    (`f(&a0->arr[i])`, 16-byte elements at 20, in a loop: the lifted form
    hoists a0 + 20 out of it, the original adds 20 after the base each
    time). WKC2_PERM_ONLY=member_addrs: 55 match (a family of 0x5f550-0x60b4x
    and others); 26,855 -> **26,910**, nothing lost.
  - **`member_addrs` also for `(int)((B) + K)` and `(u32)((B) + K)`
    (+28):** the same member address cast to int or u32 (arguments the
    lifter types int). 28 match (5 of them from 0xbd0000 up);
    26,910 -> **26,938**, nothing lost.
  - **`int_index_loops` in tools/permute.py (default cycle; +9):** int
    pointers stepped through a counted loop from a parameter
    (`v12 = (int)(a0 + 48); ... v12 = (int)((char*)v12 + 76);`) as
    subscripts of a record array, `fn(&a0->e[i]); a0->e[i].f_48 = 1;` with
    a0 declared a pointer to the new struct (fn_008898d8 and its 112-byte
    copies: the original stores through the 64-bit pointer with no
    clrldi). Cast at each use (`((ilo*)(a0))->e[i]`) gives 52%: the
    parameter must be the struct pointer. indexed_loops does the same
    only for void* pointers into a typed struct. 9 match, 26,938 ->
    **26,947**, nothing lost.
  - **Lead:** 414 near-misses have such int pointer steps, but the form
    applies to few (354 variants): it bails when a pointer is read after
    the loop, is assigned more than twice, starts from something other
    than a parameter plus a constant (a member load, a call result), or
    when the base parameter has other reads (then only the cast form,
    which does not match). Widening those cases is the next step.
  - Not solved: the 0xa68978-0xa6b4e8 family (Cinder's "extra mr"): with
    the lifter's 7th argument dropped it is 64%, and only the prologue
    order differs (`mr r9,r6` before `stdu`/`mflr`). Locals for each
    argument in any order, `signed char`/`u32` argument types, a typedef
    call, `unsigned`/`long` a3 (the "pointer from an integer" trick of
    fn_0014d854) and the flags -fno-schedule-insns(2),
    -fsched2-use-traces/superblocks, -fsched-stalled-insns=1,
    -fno-regmove, -fno-cprop-registers: none moves it.
  - Not solved: fn_005e8bf0 (`lwz r3,12(r4)` after `sldi r4,r4,2; add`
    with no clrldi or extsw): an array subscript gives extsw (the index
    goes through 32-bit sizetype), pointer arithmetic gives clrldi; long
    long, u64 and `+ 3` indices change nothing. fn_00578488 (member_bases
    shape with loads from a2): 67%, only the float registers differ
    (original f0 for all three; struct copy and V3 pointers are worse).
<!-- /pike -->

<!-- rook-overnight -->
- Cloud session "Rook", night of 2026-12-19/20 (4 cores): randperm on the
  40-60% band, resuming the state of its chunk 1 (9 functions matched
  elsewhere meanwhile were dropped from the state first: with a saved
  state `WKC2_RAND_ADDRS` is not read again, so prune `state['funcs']`).
  - Chunk 2: rounds 106-468 (1.9 h), **24 matched** (74 of 1,242 in
    all), 815 improved. 26,737 -> 26,761 alone, **26,811** merged with
    the parameter sweep, nothing lost. One of the 24, fn_00593bac, was
    also matched by the sweep in `src/game/flags/`; the `src/perm/` copy
    was dropped.
  - Chunk 3: rounds 468-828 (1.9 h, 12 more dropped as matched by the
    sweep), **11 matched** (85 in all), 788 improved, **26,822**,
    nothing lost.
  - Chunk 4: rounds 828-1172 (1.9 h), **4 matched** (89 in all), 785
    improved, **26,826**, nothing lost.
  - Chunk 5: rounds 1172-1515 (1.9 h), **2 matched** (91 in all), 789
    improved, **26,828**, nothing lost.
  - Chunk 6: rounds 1515-1856 (1.9 h), **2 matched** (93 in all), 793
    improved, **26,830**, nothing lost.
  - Stopped there: 50, 24, 11, 4, 2, 2 per chunk, about one an hour at
    the end, with 10,600 restarts. The band has stopped paying on 4 cores.
    The state (93 of 1,230 matched, round 1856, 10.08 h) is on the
    `randperm-state-40` branch of `wkc2-orig` (`state.pkl.gz`). Its salt
    is the cloud container's: rewrite `state['salt']` before resuming
    elsewhere. Pass `WKC2_RAND_HOURS` above 10.08.
<!-- /rook-overnight -->

- Warden, 2026-12-19 evening: compiler-parameter sweep on the PC
  (`tools/research/flag_sweep.py`, 16,740 near-misses, ~1 minute per set
  on 16 threads). 18 parameter sets: `--param max-pending-list-length=1`
  10 hits, `-fsched2-use-traces` 6, `-fsched-stalled-insns=1` 3,
  `-fsched2-use-superblocks` 2, `-fno-cprop-registers` 2; nothing from
  `-fno-inline`, `-finline-limit=100/300/1000`, `max-sched-region-blocks=1`,
  `-fsched-stalled-insns-dep=0`, `-frename-registers`, `-fweb`, `-fgcse-sm`,
  `-fgcse-las`, `-fno-defer-pop`, `-funroll-loops`,
  `-fno-move-loop-invariants`. Then 43 of 89 untried pairs of the useful
  `-fno-*` flags (stopped early): best `-fno-tree-dce -fno-ivopts` 7,
  `-fno-tree-dce -fno-if-conversion` 6, `-fno-reorder-blocks -fno-ivopts` 6.
  The remaining 46 pairs (from `-fno-tree-pre` x the later flags, and
  `-Os`/`-O1`/`-O3` with one flag) are untried. 52 new hits installed as
  `src/game/flags/fn_<addr>.cpp`: 26,661 -> **26,713**, nothing lost.
- Cloud session "Rook", 2026-12-19 (4 cores): tools/randperm.py over the
  **1,251 near-misses from 40% to below 60%** fuzzy (of the unpruned
  lift; Sable has 60%+). Stopped on request after 106 rounds in 0.59 h:
  **50 matched**, 866 more improved (state kept in build/randperm/ of that
  session only). 26,574 -> 26,624 alone, 26,711 merged with Quill's
  ctor_tails, **26,733** with Sable's chunk 2, nothing lost. The band is rich: 15 matches in the first
  three minutes, still about one a minute when stopped, so it is worth
  more chunks. On 4 cores the permute.py stage of permute_all.sh managed
  only about 1,200 of 16,021 functions in 40 minutes (0 match) and was
  stopped once check_unpruned.log was written; for this band that log is
  all randperm needs.

- Cloud session "Sable", 2026-12-19 (4 cores): resumed the PC's randperm
  state (round 712). Chunk 1, old code, rounds 712-1024 (1.92 h): **no
  match**, 828 of 1,408 improved (was 730). Chunk 2, with Talon's member
  types and restarts, rounds 1024-1189 (1.17 h, stopped early on request):
  **23 matched** (the first in its first round, from a restart), 26,661 ->
  **26,683** (+22 on top of main, nothing lost). So the restarts and
  member types revive a stalled state: keep running it. The state (118 of
  1,408 matched, 5.09 h) is on the `randperm-state` branch of `wkc2-orig`
  (`1c7b53c`); its `salt` is the cloud container's, so rewrite
  `state['salt']` to the local value (formula in `randperm.py` `main()`)
  before resuming elsewhere, else it starts again. `WKC2_RAND_HOURS` is
  compared with the cumulative `elapsed`: pass the old total plus the hours
  wanted. Background shells here are cut at 2 h and the 70 MB state is not
  written atomically, so keep each chunk's budget under 2 h.

- Cloud session "Quill", 2026-12-19 (4 cores): Vale's three constructor
  leads. 26,586 -> 26,642 alone (+56), **26,661** merged with Cinder's
  wide_consts, nothing lost. `ctor_tails` in
  tools/permute.py (default cycle; `WKC2_PERM_ONLY=ctor_tails` over 16,008
  unpruned near-misses: 52,110 variants, 56 match, about 10 minutes).
  - (b) **Stores after a call: solved, and it was not a second SI pseudo.**
    In the sched2 dump of fn_006ab080 the epilogue's frame loads (`ld r0`,
    `ld r28`, `ld r29`, alias set 1) have a TRUE dependence on the stores
    through the tp (SImode) pseudo, but only on the **u8** ones: a char
    store has alias set 0, which conflicts with everything, and alias.c
    finds no base for the SI pseudo. A u32 store through tp, and any store
    through a0, does not wait. (So Vale's note had it the wrong way round:
    DI stores and typed SI stores are free; SI *char* stores pin the
    epilogue.) The original's post-call bytes interleave with `ld r0`, so
    they are `bool` members (their own alias set): fn_006ab080 matches with
    `f_80` bool, everything else as ctor_chain parity 0. fn_006e436c also
    needs the three flags stored in member order (the lift gives them in
    the scheduled order 267, 250, 266), `f_23` left u8 (it is byte 31 of the
    char array the call fills) and the alternation stopped after four
    stores (the bool stores all through a0).
  - (a) **Byte runs: solved.** fn_0076b44c's `((u8*)v0)[k]` run only needs
    index order (or `__builtin_memset(v0, 0, 32)`), with ctor_chain: the
    lift copies the original's scheduled 31, 29, 30.
  - `ctor_tails` = ctor_chain with the code also as `sorted_stores`,
    `sorted_kinds` (new: consecutive stores of one type in offset order,
    the others kept), `byte_orders` (new: `((u8*)v)[k]` runs in index
    order) and `memsets`; the u8 members set only to 0/1 declared bool
    (`bool_sets`: all, each alone, all but one, up to 4 each); and, when
    there are such bools, alternations stopped after the first k stores
    (`ctor_chain(..., routes=[(parity, k)])`). Skipped when nothing but the
    plain ctor_chain form would come out.
  - (c) Three vtable stores (fn_00fe50dc), **not solved**. The original
    stores vtable 1 and 2 through r3 and the third through r4, the
    `clrldi` copy that is also the call's `(void*)a0` argument (and `r7`,
    the third vtable, is also the call's 5th argument with no clrldi of its
    own). Tried: ctor_chain (0%: stores are deleted), the third through
    `(T_t*)(u32)a0` (0%: tree level deletes the first two, all through
    one register) and `(T_t*)(void*)a0` (4.5%), passing `a0->f_0` as the
    5th argument (0%). The next try: a real inline base-constructor chain
    (C++ classes, `// as` in try.py) with the call inside the innermost one.
  - Scripts in build/try/q (not committed): chain.py/form.py (apply a
    permute.py form to a lift_try file), brute.py (all a0/tp routings x
    bool subsets), brute2.py (routings x permutations of the last n
    stores), dump.sh (sched1/sched2 dumps with `-dS`), order.py.
- Cloud session "Cinder", 2026-12-19 (4 cores): new source patterns in
  the biggest non-constructor near-miss groups. 26,574 -> 26,593 alone
  (+19), 26,605 merged with Vale's ctor_chain, then goto_returns
  26,609 (+4); merged with Quill's ctor_tails 26,665, with the randperm chunks
  **26,737**, nothing lost.
  - **`wide_consts` in tools/permute.py (default cycle):** deltas group 3
    ("extra addi", 106; 40 of the 60 listed have an extra `li` of a
    constant already loaded). GCC's CSE (cse.c, "a CONST_INT already in
    a register in a wider mode") reuses a register holding a constant for
    a later *narrower* store, never a narrow one for a wider store. So
    `a->f_u16 = 0; a->f_u32 = 0;` loads 0 twice, where the original loads
    it once: the source stored the word first, and sched1 then put the
    halfword store first (sched1 dump of fn_0042351c). The form moves the
    narrow stores of a constant after its first word store (to the run's
    end, or right after it, or moves that word store before them). Two
    more things are needed for a match, both tried in the form:
    - u32 members only ever set to 0 declared `void*` (globals', the
      parameters', or both). sched2's ready list prefers the insn with more
      dependents (rank_for_schedule); if the u32 stores into a0 conflict
      with a u32 global's store, they have a dependent and the halfword
      store is put after them. As pointers they don't alias, and sched2
      keeps sched1's order (fn_0042351c: 4 of 24 orders match, all with
      the halfword after the words, only with the pointer type);
    - u8 members set only to 0/1 as `bool` (bool_fields), for the byte
      store scheduled after the epilogue's restores (fn_00069a7c).
    WKC2_PERM_ONLY=wide_consts over the 16,021 near-misses of an unpruned
    lift: 86,721 variants, 19 match.
    Not solved: fn_00015dc0 (`FIELD(u32, a0, 12) = 0` then byte stores
    of 1 at 12 and 13 through FIELD; 720 orders, at best 50%: likely a
    flags word of bytes, not a word store).
  - **`goto_returns` in tools/permute.py (default cycle; +4):**
    **constants returned from two places share one block** (group 3, fn_0059fdf4, fn_005ee1ac and others with an extra
    `li r3,-1`): the original's two early `return -1`s reach one block
    that loads -1 (the second test branches back to the `li`), where
    separate returns get the load in each path. `goto r; ... r: return
    -1;` at the end, an `&&` of the tests, or `int r = -1; if (...) {...}
    return r;` all give that layout. fn_0059fdf4 matches with it plus
    xor_compares (the `xoris/cmpwi` pair is `t0 != 0x26009117`);
    fn_005ee1ac goes 27% -> 81% (left: a `beq-` hint on `!= 1` and the
    order of two local stores; `__builtin_expect(a0->f_1008 != 1, 1)`
    gives the hint). The form: each constant returned from two or more
    blocks as `goto rN;` to one `rN: return K;` at the end, also with
    xor_compares, flips, reorders and, when the original has a hinted
    branch, expect_tests. WKC2_PERM_ONLY=goto_returns over the 15,988
    near-misses: 36,469 variants, 4 match (26,605 -> **26,609**, nothing
    lost). Also matching at plain -O2: fn_00c4808c, fn_00c48128,
    fn_00c481c4, fn_00c4837c (Havok range), already matched as USA ports.
  - Lead, not measured: `__builtin_expect` on tests against a *nonzero*
    constant (expect_tests only takes `== 0` tests). fn_005ee1ac's `beq-`
    on `a0->f_1008 != 1` comes from `__builtin_expect(... != 1, 1)` (or
    `(... == 1, 0) == 0`). A form for it (each `if ((int)(x) OP (int)(K))`
    alone, likely and unlikely, only where `hinted()` holds) is a few lines.
  - Looked at, not solved (group 1, "extra mr", a family of ~32 100-byte
    functions at 0xa68978-0xa6b4e8, fn_00a68bf4): an indirect call through
    a global function pointer that the lifter gives a 7th argument (r9 is
    only the base of an lbz); without it 38% -> 64%, and the rest is the
    prologue order (`mr r9,r6` before `stdu`, mflr after: in sched2 mflr
    and mr have priority 21 and 20 in ours). u32/void* a3, `u32`
    return and parameters did not change it.
  - Group 7 ("lacks rldicl", 81) is mostly the fn_000fde80 callers that are
    already recorded as not solved (fn_0014383c below); fn_0033e75c (a
    clrldi of a0 in each of two call paths, ours one at entry): u32 or int
    a0 does not move it.

- Cloud session "Vale", 2026-12-19 (4 cores): the constructor store
  order (vtable stores as barriers, fn_004ca9c0). 26,574 -> **26,586**
  (+12, nothing lost). **Cause found** (from GCC 4.1.1's alias.c,
  sched-deps.c and haifa-sched.c, and sched1/sched2 dumps):
  - sched1 can only order two stores into one object if `write_dependence_p`
    says they may overlap. Through the same register with different offsets
    they never do (`memrefs_conflict_p`), whatever the alias sets, types or
    flags. They conflict only if the addresses use **different pseudos**,
    neither MEM_EXPR has a record type in common with the other
    (`nonoverlapping_component_refs_p`), and the alias sets conflict. So the
    original's order, with loads hoisted to the top, stores in source order,
    and no member store ahead of a vtable store, is a **chain**: each store
    depends on the one before it. All member stores `volatile` reproduces it
    exactly (fn_004ca9c0 20% -> 73%; the store order is right and only the
    registers differ).
  - Without a chain, three things reorder ours. The ready list is sorted by
    priority, then **register weight** (`INSN_REG_WEIGHT`: the store with the
    last use of `this` and of the zero register goes first, which is why
    the lifted f_18 always jumps to the front), then luid. Stores with an
    output dependence get a higher priority and jump ahead. And sched2
    (after reload, when everything is r3+N) keeps sched1's order unless a
    load has to wait.
  - Where the original's registers come from: an inlined function's
    pointer parameter is an SImode pseudo (`subreg:SI` of the DImode
    `this`; alias.c's `find_base_value` does not look through SUBREG, so
    its base is unknown). Its addresses are `plus:SI`. It takes **r11**
    before postreload folds it into r3. That is why the original's TOC
    loads use r9/r8/r10 and skip r11 (the nested shape had the registers
    for this reason).
  - **Fix, `ctor_chain` in tools/permute.py (default cycle):** the
    constructor's plain stores into a0 alternate between `a0->f` and
    `tp(a0)->f`, where `static inline T_t* tp(T* p) { return (T_t*)p; }`
    and T_t is an unrelated copy of the struct. The vtable members are
    declared `wkc2_vp` (`void*` with `may_alias`, alias set 0, like a real
    vptr), and both parities are tried. That makes every store depend on
    the previous one, keeps both vtable stores (their address rtxes differ,
    so flow's DSE leaves them), and gives the original registers.
    fn_004ca9c0 matches. Over all 16,021 near-misses
    (`WKC2_PERM_ONLY=ctor_chain`, about 7,500 variants): 12 match
    (004ca2e0, 004ca9c0, 0053e5b8, 0053e6a0, 006537f4, 00654388, 006ee5bc,
    006ef458, 006ef4c4, 006ef530, 00704954, 00704a14).
  - A brute force over all 2^10 ways to route fn_004ca9c0's stores (a0 or
    tp) found 34 exact assignments. Full alternation is the only regular
    one; with a plain `void*` vtable member, none is exact.
  - Over the 221 functions of deltas groups 5, 8, 11 and 14, the lifted
    form scored 0-28%. With alternation, 7 match and about 50 are at
    70-99%. What is left:
    - (a) Stores through other pointers (`((u8*)v0)[k] = 0` byte runs) are
      not chained: fn_0076b44c is at 95%, with the last 3 byte stores out
      of order.
    - (b) **Epilogue interleave after a call** (fn_006ab080 81%,
      fn_006e436c 83%; no 2^n mask matches them). In sched2, stores through
      the DImode pseudo conflict with the epilogue's frame loads (`ld r0`,
      `ld r28`), but SImode (tp) stores don't. The original's post-call
      stores don't conflict with them, yet they keep their order. So the
      original seems to have **every** store through an SImode pseudo, with
      more than one distinct SI pseudo (CSE merges two `subreg:SI` copies
      of one register, so tp() gives only one). The next lead: a second SI
      form that CSE cannot merge with tp, for example a base reached by a
      real C++ inline base constructor, or an inline helper taking `u32`.
      An inline helper taking `u32` and casting inside (build/try/v13
      style) gave the same pseudo as tp.
    - (c) Three vtable stores (fn_00fe50dc: the third is through a
      `clrldi` copy, the zero-extended call argument). Only two survive.
  - Tried and ruled out (fn_004ca9c0, best %):
    - flags on the real C++ class (Talon's `A/B/D`):
      `-fnon-call-exceptions`, `-fno-exceptions`, `-fno-sched-interblock`,
      `-fsched-spec-load`, `-fno-sched-spec`: all 20%;
    - a C++ member object for the derived members (`M m;`): wrong order
      and an extra `addi`;
    - an empty `asm` copy of this, `"=r"(p) : "0"(a0)`: 13%. It adds a
      `clrldi`, and CSE drops the first vtable store;
    - `asm volatile("")` between the parts: 13%;
    - may_alias vtable stores through an inline helper on `void*`: 13-20%.
      The helper's `void*` conversion is useless at tree level, so it is
      the same pseudo, and one vtable store is deleted;
    - returning a0: 0% better, it adds `mr r9,r3`;
    - volatile on only the base or only the derived part: 40% and 53%
      (registers r11/r9);
    - base part through `(S_b*)u32` in an inline helper: 40%, the right
      registers and the wrong order;
    - the volatile lifted form over the 221 group members: 0 match
      (best 89%, fn_007ab028).
  - Tools in build/try (not committed): chain.py (the transform on a
    lift_try file), brute.py (all 2^n routings of one function, batch
    compiled), and search1.py. A shell helper that prints sched1's order
    with each store's memory dependences was used: compile with `-dS` and
    read the `.sched1` dump (`;; N--> insn` lines; LOG_LINKS
    `REG_DEP_OUTPUT` are the store-store dependences).
- Cloud session "Talon", 2026-12-19 (4 cores): the constructor job
  (vtable store order, fn_004ca9c0), then the randperm fallback.
  26,570 -> **26,574** (+4, nothing lost).
  - Constructors, not solved. What fn_004ca9c0 showed:
    - The nested-struct shape (base members as `struct T_b` at offset 0,
      written by an inline helper through `&a0->b`, the derived part as
      `a0->b.f_N`) gives exactly the original's instructions **and
      registers** (40%): li r9,0 / lwz r8 (derived vtable) / lwz r10
      (base vtable) / li r0,1 at the top. Only the store schedule differs:
      the original stores the base vtable right after `f_8 = a1` and every
      member store waits for the vtable store before it, as if each vtable
      store could alias every member store. In ours sched1 fills the
      vtable load's latency with member stores. All 24 orders of the base
      part and 720 of the derived part: at best 53%.
    - A real C++ pair (`struct A { u8 f_4; u32 f_8; A(int a) { f_8 = a; } };
      struct B : A { virtual void v0(); ... }; struct D : B { D(int); }`)
      keeps both vtable stores, and under `-O2 -fno-schedule-insns
      -fno-schedule-insns2` gives exactly the original's store order
      (f_8, base vtable, f_4, f_14, derived vtable, then the body), but not
      the loads hoisted to the top or the registers. At `-O2` it schedules
      like the struct forms (20%). So the original looks like the
      unscheduled order plus loads hoisted, with no store moved past a
      vtable store.
    - No effect on the order: `(T*)(u32)a0` for the base part (33%, loads
      right, zero in r11 not r9), the vtable stores through another struct
      type, `void**` or `(V*)(u32)a0` (the first store is deleted when both
      go through the same expression), `volatile` vtable stores (6%), an
      `asm` copy of this (6%), -fno-strict-aliasing, -Os, -fno-sched-*.
    - `ctor_nested` in tools/permute.py (only with WKC2_PERM_ONLY, not in
      the default cycle): the nested shape as a form. Over all 12,997
      near-misses of an unpruned lift: 25,412 variants, **0 match**; with
      ctor_bases under `-O2 -fno-schedule-insns`: 52,668 variants, 0
      match. classgen.py under `-O2 -fno-schedule-insns`: nothing new.
      Don't rerun these. Lead closed by Vale (above): a store chain through
      alternating address pseudos, `ctor_chain`. Was: what makes a vtable store a barrier for
      member stores in sched1 (a store through an address sched-deps
      cannot compare with this+N, but one that postreload turns back into
      r3, and that tree DSE leaves alone).
    - tools/try.py now also compares other symbols: a line
      `// as ._ZN1DC2Ei 004ca9c0` in the file compares that constructor
      with the address (for trying real C++ classes by hand).
    - Near-miss groups after this session's unpruned lift (deltas.py): the
      constructor groups are now 5 ("lacks lwz,stw", 89), 8 (66), 11 (56)
      and 14 (45).
  - randperm.py, two new mutations (backward-compatible with a saved
    state; an old state gets its start forms by lifting again on resume):
    - member types in `decls`: 12% of candidates change one struct member
      to another type of its size (u32/int/void*, u16/s16, u8/s8/char,
      u64/s64);
    - restarts: a function with no better score for `WKC2_RAND_STALL`
      rounds (default 150; 0 = never) starts again from its lifted form,
      keeping its set of tried candidates.
    Test, 40 random near-misses at 92-95% not yet matched, 4 cores, seed
    42, 15 minutes each: the old code matched 3 (all in the first 4
    minutes, then 1,000 rounds of nothing), the new 4 (the same 3, and
    fn_001ec9c0 in 3 rounds from a `u32 f_0` -> `void* f_0` member
    change). One sample is not much, but member types found a match the
    code mutations never reach. Rounds take about 1 s on such a small
    set, so a stall of 150 rounds is a few minutes here and much longer
    on a full run.
- Warden, 2026-12-19: first local run of `tools/randperm.py` on the
  16-thread PC, after a `permute_all.sh` pass (no gain): 1,408 near-misses
  at 60%+, 2 hours, 712 rounds, **95 matched**, 730 more improved
  (26,475 -> **26,570**, nothing lost). Works on Windows/Docker as is.
  Matches kept coming throughout the 2 hours (the last at 1 h 59 min),
  so further chunks are worth running: the same command resumes from
  `build/randperm/state.pkl`.

- Cloud session "Flint", 2026-12-17: **`tools/randperm.py`**, a random
  permuter for overnight runs with no agent (26,460 -> **26,475**, +15,
  nothing lost). Per function it mutates the current best source 1-3 times
  (adjacent statement swaps, moves by 2-4 lines, cast and local types,
  `__typeof__` temporaries added, single-use variables inlined, declarations
  merged/split/joined with their first assignment, and a random result of
  any whole-function form of `permute.py`), compiles a round of candidates
  in one `compile_texts` call, and scores them by an alignment distance
  (difflib over instruction words with relocations, branch displacements and
  TOC offsets masked, plus an opcode-only stream weighted 3x, positional
  fuzzy as tie-break). Keeps no-worse candidates (equal ones with p=0.3).
  Run: `WKC2_RAND_HOURS=10 python tools/randperm.py` after a
  `permute_all.sh` (it reads `build/check_unpruned.log`), then
  `lift_all.sh` and `check.py`. Env vars in AGENTS.md ("Overnight").
  Matches go straight to `src/perm/`; resumable (`build/randperm/state.pkl`).
  Test on 4 cores: the 50 closest near-misses (95-99%), 2 minutes: 10
  match; the next 50 (92-95%), 15 minutes: 5 match, all in the first 3
  minutes, 20 more improved without matching. So the yield is front-loaded
  on the close ones: on the 16-thread PC, run it over all ~1,150
  near-misses at 60%+ (the default) rather than long on a few. Not tried:
  mutating struct member types in `decls`, or restarts from the start form
  when a function stalls (a lead if overnight runs plateau).

- Local session "Warden", 2026-12-14 evening: a full `permute_all.sh` over
  all 16,218 near-misses (16 threads, about 3 hours), the first run of the
  day's new permuter forms beyond their own groups and the first full run
  since the bool_fields/pointer_fields crash was fixed: 26,140 -> 26,262
  (+122, nothing lost). Merged with Ember's bdz loops: **26,272** (9.91% of
  code, 936 units complete). Then a permute limited to the near-misses
  c3265d62 added (260 here; Ember counted 1,236 newly compiling functions
  against its own, smaller unpruned lift): +6, **26,278**, nothing lost.
- Local session "Warden", 2026-12-15: `tools/research/flag_sweep.py` again
  over all 17,083 current near-misses (the lifter changes since the last
  sweep made most of them new): 57 match under another flag set; 50 kept as
  `src/game/flags/fn_<addr>.cpp` (+50, **26,328**, nothing lost). 7 were
  Havok functions that already matched through `src/perm` with the Havok
  flags: a flag file overrides the generated source, so check a sweep hit
  against the current MATCH list before installing it.
  Then the permuter under 4 flag sets (-O2 -fno-strict-aliasing,
  -O2 -fno-schedule-insns, -Os, -O3) over the 1,476 near-misses at 60% or
  more, in a scratch copy (build/t5): 13 match, kept as
  `src/game/flags/<flags>_<perm file>.cpp` (+13, **26,341**, nothing lost).
  Then flag_sweep.py with 22 single `-O2 -fno-<pass>` sets
  (build/flagsets_single.txt, SKIP=build/check.log): 41 match
  (-fno-reorder-blocks 12, -fno-tree-ter 11, -fno-tree-pre 4,
  -fno-if-conversion 4, -fno-tree-copy-prop 3, others), +41, **26,382**
  (10.00% of code), nothing lost. The 24 flag pairs
  (build/flagsets_pairs.txt) then gave 3 more (+3, **26,385**), and the
  permuter under -fno-reorder-blocks, -fno-tree-ter, -fno-tree-pre and
  -fno-if-conversion over the 1,466 near-misses at 60%+ gave 5 (**26,390**).
  Dead end: permuting under `-O2 -fno-tree-dse` the 6,173 near-misses that
  get closer without DSE (no score floor; 1.77 million variants, 3.4 hours
  on 4 threads) matched 0, and `-fno-tree-dse -fno-strict-aliasing` on the
  92 such near-misses at 60%+ matched 0. Don't repeat it; the earlier +23
  from this flag were already collected. In general, permute only
  near-misses at 60% or more: flag sweeps (one compile per function and
  flag set) gave 50 and 41 in under an hour each.
- Local session "Warden", 2026-12-16: flag_sweep.py with 23 more sets
  (build/flagsets_day.txt): 40 match, 32 of them with `-O2 -fno-tree-dce`
  (also -fno-loop-optimize 4, -fno-guess-branch-probability 2,
  -fno-optimize-sibling-calls 1, -fno-sched-spec 1). The permuter under
  -fno-tree-copy-prop, -fno-tree-copyrename, -fno-tree-dominator-opts and
  -fno-crossjumping over the 1,455 near-misses at 60%+ gave 6.
  26,390 -> **26,436**, nothing lost. -fno-tree-dce is the next lead: 32
  functions, but they are scattered (at most 4 in one unit), so no
  library-wide flag. The permuter under -fno-tree-dce (3),
  -fno-loop-optimize (1) and -fno-guess-branch-probability (0) over the
  1,431 near-misses at 60%+ then gave 4: **26,440**.
  Then the 40-60% band (1,258 near-misses) under -fno-tree-ter (1),
  -fno-reorder-blocks (3), -Os (1 new), -fno-strict-aliasing (9): +14,
  **26,454**. -fno-optimize-sibling-calls, -fno-sched-spec, -fno-tree-fre
  and -fno-tree-ch over the 60%+
  near-misses gave 0.
- Lead, 2026-12-16 (Warden, not finished): `tools/deltas.py` groups 1-4
  (186 near-misses, about 17 KB) lack an `lwz/stw` pair: constructors whose
  base-class vtable store GCC deletes as dead (e.g. fn_004ca9c0). Writing
  the object as two structs, `struct B { void* vp; ... inline void
  binit(int) {...} }; struct D : B { ... inline void dinit(int a1)
  { binit(a1); vp = ...; ... } };` with `a0->dinit(a1)` keeps both
  vtable stores (20% -> 40%, same instructions as the original). Only the
  store order still differs, and the lifted order, -fno-schedule-insns,
  -fno-strict-aliasing and -Os don't fix it. Next: a permuter form that
  emits this base/derived shape (split at the first vtable store) so the
  order search runs on it. build/try/f_004ca9c0_cls.cpp has the example.
  Done as `ctor_bases` in tools/permute.py (base part in an inline helper
  on a struct copy; both stores survive, f_004ca9c0 at 33%, same
  instructions): over all 16,109 near-misses (WKC2_PERM_ONLY=ctor_bases)
  it matched 6, all Havok (hkIArchive, hkOArchive, hkPackfileReader), which
  only match at plain -O2: TBAA is what keeps the store, and the Havok
  flag -fno-strict-aliasing turns it off, so they live in
  src/game/flags/O2_*.cpp (+6, **26,460**). The 186 non-Havok constructors
  still differ only in store order: try the nested-struct shape
  (build/try/f_004ca9c0_c2.cpp, 40%) and the C++ class shape as forms too.
- Cloud session "Ember", 2026-12-14 (4 cores; -O2 focus, chosen by bytes),
  25,213 -> 25,576 -> 25,605 -> 25,637 -> 25,779 -> 25,849 -> 25,856 ->
  25,887 -> 25,890 -> 25,891 -> 25,909 -> 25,919 -> 25,949 -> 26,006 ->
  26,085 -> 26,087 -> 26,110 -> 26,114 -> 26,121 -> 26,122 -> 26,125 ->
  26,140 -> 26,150 (8.73% -> 9.80% of code, 932 units complete),
  nothing lost at any step:
  - **bdz search loops (+10; unpruned lift 36,905 -> 38,141 functions
    compile, near-misses 12,990 -> 13,923, nothing lost).** GCC lays out
    `for (i = 0; i < n; i++, p++) if (p->k == key) ...` with the first
    element's test before the loop and the count's exit as a bdz inside
    it: `T0; bc F; H: S; bdz X; T; bc H` (fn_002389a0, fn_0001e5ec).
    `search_loops()` rewrites the words to the plain counted loop
    `T; bc! F; S; bdnz; b X` (T0 removed when T matches it modulo
    update-form displacements; S must be dead on the X path, checked by
    `_dead_from`, which follows branches and treats a bl as reading the
    argument registers set before it). An update-form load in T becomes
    a plain load at 0 with the step after the exit test (p->k; p++). The
    lift tries the rewritten words first. In such loops pointer variables
    are char* (`loop_ctype`): stepped as void*, GCC zero-extends them
    again before each load. A cfor whose dropped guard was `count != 0`
    (beq) compares unsigned, `(u32)i < (u32)(n)`: GCC writes ble for a
    signed count (fn_002389a0 matches with both; the 00319bb8 family
    with the unsigned compare). Loops left with a bdz exit inside get a
    counter, `if (--vN == 0)` like the bdz, instead of failing on "BO
    18": low-scoring but compiling. Also: a void* narrowed to u8/u16 is
    cast through int; a call result is kept when a variable read only
    in a call's arguments takes it, and call dicts copied by
    snapshot/restore are marked used too. The rewrite only covers 9 of
    the 422 unmatched functions with a bdz: 264 have loops with branches
    of their own (fn_00014354: entered by a jump to the test, several
    `continue` paths into the step block that ends in the bdz), and 77
    have no plain conditional latch (fn_00013fe8). That is the next
    layout to teach.
  - **void* arithmetic, permuter crash (+15).** A call result whose type
    only later became void* (`t1 + 4`) does not compile in C++; render()
    now writes `(char*)t1 + 4` for void* temporaries and variables (it
    never changes code that compiled), +13 matches directly. One shape it
    exposes, `(int)((char*)t0 + 80) == (int)(0)`, crashes GCC 4.1's VRP
    (internal compiler error in compare_values, fn_0045f554) and took
    three matched neighbours with it: the lifter refuses it ("pointer plus
    constant compared with 0"). permute.py had crashed since 8eb774b2 for
    any function reaching bool_fields or pointer_fields: the
    zero_store_groups block meant for float_zeros was pasted into both,
    where `address` is undefined (a NameError in a worker ends the whole
    run; check permute output for tracebacks). Removed there. The limited
    permute of the 319 functions the `for (;;)` change lifted (195 at -O2,
    56 Havok with -fno-strict-aliasing, the rest not near-misses then)
    tried 92,344 variants: +2 (fn_00719ba4, fn_00b7b00c). Still failing
    to compile among them: `/*return address*/` and `/*frame*/` in
    expressions (fn_001b3aa0, fn_007ad7fc), a pointer compared with an
    int (fn_007ce6e0), void* to u8 (fn_00aeef28).
  - **Endless loops (`for (;;)`, +3 matches, +141 near-misses).** Most of
    the "BO N" failures (201 functions, 114 KB, as "BO 31") were loops
    whose latch is an unconditional `b header`, left only by break or
    return: `loop()` read the condition bits of the `b`. Such a latch is
    now `for (;;)` with no test. A call result that only a loop variable
    takes at the latch was never marked used (`v19 = t3` with t3
    undeclared); render() now marks a call used when its tN is named by a
    line that drop_dead_vars keeps (only lines it keeps: marking all of
    them lost 5 matches, whose callee prototypes turned int). In an
    unpruned lift 33,855 -> 34,000 functions compile, near-misses
    11,161 -> 11,302 (319 new, 104 KB; 53 at 80% or more). Left in "BO N":
    `bdz` as a loop's count exit in the middle of a search loop (BO 18,
    211 functions, 55 KB; fn_0001e5ec: `lbz; cmpwi '.'; beq found; ...;
    bdz notfound; ...; bne back`), not the bdz latch `_bdz_latches`
    rewrites. Newly lifted self-recursive functions (fn_00cde9a0) declared
    themselves with another signature and left a unit that failed to
    compile after lift_all.sh; a direct call to the function itself is now
    a lift failure ("recursive call").
  - Bytes columns: `deltas.py --bytes`, `nearmiss.py --bytes`, `lift.py
    --why` and `tools/research/fails.py` (lines `address size reason`)
    count the original's code bytes per group. Census of the unmatched
    functions within the size limit (main at 25,213): 18,362 lift (5.1 MB),
    of which 6,609 (1.9 MB) sit in files that fail to compile in an
    unpruned lift (the prune-errors rounds of permute_all.sh fix that; run
    them before deltas.py). Failure reasons by bytes: branch out of a loop
    body 827 KB, too much duplicated code 491 KB, return path loops back on
    itself 297 KB, jump into a loop body 223 KB, BO 172 KB, vector op 152 KB,
    red zone 141 KB.
  - **Callees that return a value (+298).** GCC's second scheduler orders
    the argument moves before a call by their dependence on the last
    scheduled instruction. After a call that sets r3 (an int/bool/pointer
    callee, even when nothing reads the result) `mr r3,rX` goes after the
    loads of r4/r5; after a void call it goes first. This was the "argument
    order" in the not-solved lists (the serializer family fn_00a71a94, the
    fn_0036941c family; not the fn_000fde80 callers). `lift.returns_value()`
    reads the callee's code (some return path writes r3 after its last call
    or branch, not read again) and unread results of such callees are
    declared int (`VALUED_CALLEES`), local stubs included (+10). Callees that return their first
    argument unchanged (`mr r3,rS` of `mr/clrldi rS,r3`; operator= style)
    stay void: their callers were compiled seeing them void (fn_0042d104).
    Found on the 59-copy template fn_0042214c (by bytes the largest family
    of near-identical unmatched code): sched2's `-fsched-verbose=4` dump
    shows the tie and the class rule in rank_for_schedule.
  - Also in lift.py: member addresses off a loaded pointer
    (`&a1->f_0->f_18`) held across calls like other loads
    (`HOLD_ADDRESSES`, fn_00a67334, 34 copies); a local buffer sized from
    the frame rounded down to 16 (GCC rounds the locals area; fn_0042214c
    got a frame 16 bytes too big); loads through another pointer whose type
    may alias a store held before the store (`ALIAS_HOLD`, +13,
    fn_0096176c: an unlink that loads prev and next first).
  - `src/game/refarray_push.cpp` (+27, 11 KB): a 412-byte template copied
    27 times at 0xc5f7fc-0xc84c88, a push onto a growable array of
    reference-counted pointers. The element is made by placement new: the
    inline `operator new(size_t, void*) throw()` explains the null test on
    the address, and a throwing copy constructor calls the placement
    `operator delete(void*, void*)` (fn_00bcc290) in the landing pad. Both
    constructions must read `&a->data[a->size]` so that GCC shares one pad.
  - Families of identical unmatched code (call targets and immediates
    masked, `tools/research/families.py --loose`): 59 x 340 (fn_0042214c,
    solved), 6 x 1916 (0xbf5754), 7 x 1248, 7 x 1216, 22 x 316
    (fn_006b34a0: a local table of 6 records of 32 bytes zeroed with stvx
    record by record, fields +16, +24, +28 stored as explicit zeros, the
    rest left zero; an aggregate initializer `T e[6] = {...}` calls memset
    instead; not solved), 12 x 480 (0xe37830), 29 x 188 twice (0x453b48,
    0x453c04), 26 x 184 (0xc8bc8c), 44 x 88 (0xc9a028), 37 x 104
    (0xa548bc), 26 x 144 (0x3678a4).
  - Then permute.py (`WKC2_PERM_ADDRS`) on the 230 near-misses at 50%+
    whose lifted text changed: 15 more.
  - `tools/research/families.py LOG [N] [--loose]`: unmatched functions
    with the same code (targets, with --loose also immediates, masked),
    ranked by bytes.
  - Measuring a lifter change: lift every lifted function with the repo's
    lift.py and with a modified copy, compile only the ones whose text
    changed, one function per file, old and new text both: that gives
    gains and losses in minutes without touching src/
    (`tools/research/measure_diff.py`). Unused results of
    virtual calls declared int: 1 more, 5 fewer alone (not kept).
  - Tried, not kept: letting loop exits into return tails that branch back
    to shared returns lift (the 'branch out of a loop body' case where the
    target's path has a backward conditional branch to a return tail): 65
    more lift, none above 48%.
  - Near-miss prologues after this session (unpruned): 9,796 near-misses
    (1.98 MB) have the original's prologue; ours saves more GPRs in 3,720
    (1.50 MB), fewer in 2,386 (0.85 MB); the frame alone differs in 1,002
    (264 KB; +16 bytes 374, -16 249, +112 101).
  - Second stretch (Ember, after 25,576):
    - `src/game/id_lookup.cpp` (+29): a search loop over 12-byte records
      copied 29 times (0x453b48-0x457ce8), written
      `while (n--) { if (p->id == a1) return p; p++; }` with real members.
    - permute `bool_fields` also for members of the local struct `l`
      (a flag passed by address, fn_003678a4, 26 copies; +32).
    - **Loads before an early return** (`HOLD_BEFORE_RETURN` in lift.py):
      GCC does not move a load above a branch at -O2, so a value loaded in
      the branch's own block, not read by the test, and read by the path
      that goes on, was read before the `if` in the source: it is held in
      a variable there (fn_00921164, fn_006eea48: `v = a1->f_194;
      if (a0->flag) return;`). Without the same-block and not-in-the-test
      limits it lost 290 functions alone (values loaded for earlier tests).
    - That family (the 38-function "lacks mr" group, all `a1->f_194`
      users) also needs the object parameter taken as u32 and cast at
      each use (`u32_objects`: passed on to callees without clrldi) and the
      flag declared bool: permute's bool_fields now also tries
      bool + u32_objects together.
    - **Calls nested in the next call** (permute `nested_calls`): a call
      result that only the next statement reads, written inside it.
      For a virtual call the function pointer is then loaded before the
      inner call (fn_003c546c, `a0->vf313(fn_000769b4(...), a2)`; 38
      near-misses at 0x3bf218-0x3c5a84).
    - **Loads before a loop that calls** (`HOLD_BEFORE_LOOPS`): a value
      read from memory in a callee-saved register at loop entry, not
      written in the loop, is held before it (the call may change memory,
      so GCC could not have hoisted it; fn_00b59db8, fn_006d695c).
    - **Fix**: a comparison of a stored value made before the store
      (`lwz; addi; cmpwi; stw`) was lifted as `p->f = p->f + 1;
      if (p->f + 1 > 16)` (wrong code). The condition now reads the field
      (`CR_STORED`).
    - Constructors with two vtable stores in a row (groups "lacks lwz,stw"
      55, "lacks ld,lwz,std,stw" 35, "lwzx2,rldicl,stwx2" 42): the first
      store is deleted by the tree pass dse1 when both go through the same
      pointer; through another struct type it survives the tree passes but
      flow's dead-store elimination (life1) deletes it. The unused saved
      register of these constructors suggests the original had the base
      part stored through a second pseudo that postreload later replaced;
      not reproduced (volatile keeps the store but not the registers).
    - Static initializers calling with more than 8 arguments
      (fn_00f5c1ec, fn_00c8bc8c; 26 copies each): the lifter does not
      see stack arguments (`std r0,120(r1)`). Not done.
    - **Stack arguments** (`STACK_ARGS`): a callee that reads its frame
      size + 112 and up (and writes nothing there) takes 8 + k integer
      arguments; the caller's `std rX,112+8j(r1)` before the call are those
      arguments and its locals start after them (`Lifter.locals_base`
      instead of LOCALS). A thunk that stores none passes its own on
      (8 arguments as before). Static initializers registering classes
      (14 arguments, fn_01057184 -> fn_00c92cd0), 0xd7xxxx-0xf7xxxx.
    - **Member addresses before a branch** (`HOLD_ADDRESSES_BEFORE_BRANCH`):
      `T* p = &a0->m; if (g) { f(p); h(p + 8); }`: the original computes
      the address into a callee-saved register before the test, from a
      copy of a0 (`mr r11,r3; ...; addi r31,r11,8`); held in a variable
      before any if when no call comes between it and the branch
      (fn_00063038 and 17 like it at 0x5efe8-0x639b8; +21, -5 alone).
      Into a scratch register (r3-r12) it is GCC's own hoisting: not held.
    - Tried, not kept: ALIAS_HOLD treating a store through a member's
      address (a0 + 0x20000 for members past 64 KB) as through a0, so a
      read of a0->f before it is not held (fn_00776f7c 13% -> 72%): 20
      closer, none matching alone, 2 lost. The rest of fn_00776f7c is
      statement order; worth retrying with a permute run.
    - Group "extra addi" (158, fn_00655494): a 64-byte local buffer zeroed
      by four stvx then passed to an snprintf-like callee; not looked into
      further.
    - The saved-but-unused callee-saved register is common beyond the
      constructors (group "lacks ld,std", 62, fn_008b6634: strncpy into a
      member, then two byte stores, r28 and r29 saved, only r28 used). A
      pointer to the member kept across the call (`u8* p = &a0->f_4;
      f(p, s, 32); p[31] = 0;`) gives the original's frame and saves but
      uses r29 (54%). Hypothesis: the original had two pseudos with equal
      values (a0 and an inlined function's copy of it) live across the
      call; global allocation gave both registers, then postreload's
      reload_cse replaced uses of one by the other and flow2 deleted its
      copy, leaving the save. Not reproduced.
    - Permuting: a whole `permute.py` run never happened in this
      container (no perm_tried.txt from one): it makes ~400 variants per
      near-miss, hours on 4 cores. Use `WKC2_PERM_ADDRS` (the functions a
      lifter change touched, from measure_diff's f_*.cpp) plus
      `WKC2_PERM_ONLY=<new forms>`.
  - Third stretch (Ember, after 25,849):
    - **Leaf functions that return their first argument** (`RETURN_FIRST`
      in lift.py): a leaf that copies r3 (`mr rS,r3`) and never touches r3
      again returns that argument (an operator= returning *this); keeping
      r3 live is what makes GCC work on the copy (fn_005c5460).
    - permute: the bool_fields + u32_objects composite also drops unread
      call results (fn_006ee7b8: u32 object, bool flag, callee void).
    - **Loads before an if** (`HOLD_LOADS_BEFORE_IF`, +31): a value read
      in the block before an if's test and used only inside it was read
      before the if in the source (`v0 = a3->f_194; if (a0->f) f(a3, v0);`,
      fn_0070d168). A clrldi/extsw of a loaded value still counts as the
      load.
    - **Varargs calls** (`VARARGS_CALLS`): a callee whose prologue stores
      rK..r10 to their home slots is varargs; its callers pass the named
      arguments plus the registers set from r3 on without a gap, not all
      eight (fn_008f90e8, fn_00655494: r9 holding a TOC address or a stvx
      offset is scratch). The remaining differences of those callers are
      statement order and prologue scheduling.
    - **Word-zero runs as memset** (permute `word_memsets`, also with
      `WKC2_PERM_ONLY`): GCC expands `__builtin_memset` of a word-aligned
      array as word stores, the last word first ([8], then [0]..[7],
      fn_00ae4638). The pointer must be a `char*` sum
      (`(u32*)((char*)a0 + 0x18)`): through a byte member's address GCC
      calls memset. Combined with float_zeros (a u32 field set only to 0,
      stored from its own `li rX,0`, is a float set to 0.0f; fn_00654e84
      77% -> 87%, the rest is a two-bit bitfield's store order).
    - Indirect calls through a global function pointer (fn_00c90f40): the
      call passes a0 (r3 left unchanged) and the pointer must be read as
      `void*` like the vtable store before it (a u32 read is moved above
      the store by type-based aliasing). Matched by hand, not taught.
    - **Saved-but-unused registers** (permute `inline_copies`, +30): when
      the original saves a callee-saved register it never uses, the source
      had an inline helper taking the object as a pointer to a *different
      struct type* (a copy of a0's struct under a new tag). The form moves
      a run of up to 4 statements on a0, starting at a call on it, into
      `static inline void <tag>_iN(<tag>_c* a0)` (fn_008b6634). A derived
      struct or `void*` gives only 90.9%.
    - **Constructors with several vtable stores** (permute `ctor_copies`,
      +57; groups 9/10/12): the vtable stores go through an alias-set-0
      pointer (`typedef void* __attribute__((may_alias)) vptr_t;
      *(vptr_t*)a0 = (void*)(g_...);`), and the derived part (from a
      later vtable store on: its store, member constructor calls, plain
      stores) goes in an inline helper on a struct copy as above
      (fn_007047b8). Without both, GCC deletes the base's store. 1,266
      candidates tried with `WKC2_PERM_ONLY=ctor_copies` (pick script
      `build/pick_cc.py` pattern: near-misses with 2+ vtable stores).
      Still not matched: fn_0072ff34 (92.9%: the order of two byte stores),
      fn_00dd310c, fn_00f45ac0, fn_00e50f88 (0%: placement new and real
      C++ classes did not help either).
    - **The Havok library is built with -fno-strict-aliasing** (+79): the
      932 havok units from 0xbd0000 on now compile with it
      (config/flags.txt, last block). Evidence: its static initializers
      (`if (a0 == 1 && a1 == 65535)`, hkClass construction by
      fn_00c92cd0, then a hkTypeInfo's four stores) keep their stores
      ahead of the epilogue only under the flag; of 2,709 Havok matches,
      6 needed -O2 (moved to `src/game/flags/O2_*.cpp`). The few havok
      units below 0xbd0000 are game code (hkpWorldCinfo etc.) and stay at
      -O2. permute.py compiles at -O2 unless `WKC2_CFLAGS` says otherwise,
      and try.py ignores flags.txt: pass
      `WKC2_CFLAGS="-O2 -fno-strict-aliasing"` for Havok functions.
    - **A TOC slot reloaded after a call is another symbol**
      (`TOC_RELOAD_ALIAS` in lift.py): the linker merges TOC entries of
      symbols at one address (two copies of a class-name string), so the
      original reloads where GCC would keep one symbol in a saved
      register (fn_00f45b24: 6% -> 70%).
    - permute `sorted_stores`: runs of stores to one object in offset
      order, as an inlined constructor writes them (fn_00d1ecd0).
    - The 139 auto units in the Havok range (0xbd0000-0x1014000) are Havok
      too: the flag on them +6 by lifting, and a limited permute under it
      (sorted_stores, ctor_copies, inline_copies) +17, 0 lost. The 50 game
      units there (fios, Havok_* game classes, renderers) stay at -O2.
    - permute word_memsets also takes member stores of 0 (`a0->f_c = 0;
      a0->f_0 = 0; ...`, offsets 4 apart, 4+ words) as one memset
      (fn_00142b0c 7% -> 81%; the rest is its memset calls): 305
      functions have such runs, 4 match (+4). Biggest near-miss groups
      now (deltas.py, 2026-12-14): 107 extra mr (mixed causes), 124
      lacking addi (bitfield store order, fn_00654e84), 89 constructors
      (fn_006ef808), 88 prologue rldicl (fn_00776f7c), 87 early returns
      with branch hints (fn_005ee1ac).
    - **The 124 near-misses one addi short** (deltas group 1, e.g.
      fn_00654e84): the missing instruction is a second `li rX,0`. The
      original stores some zero-only u32 members from a zero register of
      their own: they are floats set to 0.0f (float_zeros). permute.py
      now reads which members each `li rX,0` of the original stores
      (`zero_store_groups`) and tries each group as the floats, and the
      new ONLY form `float_orders` combines those with the lifted order,
      member order (sorted_stores) and one-swap orders (`store_swaps`).
      fn_0018aa40 matched so (floats f_8/f_c, member order with f_0/f_4
      swapped). Over the group: 7 match (+7). word_memsets also takes
      `FIELD(u32, base, off) = 0` runs now (fn_000bf6c8 18% -> 93% with
      the array of 64-byte rows written as a struct array; no match yet).
      Remaining in the group: byte and halfword zero stores from their
      own register (fn_0049b1b8, not read by zero_store_groups), memsets
      next to floats (fn_00654e84), bitfield updates (fn_003102e0).
    - zero_store_groups also reads stb/sth (+1): a zero register that
      stores a byte or halfword is an integer's, so its words are not
      float candidates, and the members of the other groups are tried
      together. float_orders also tries the code with word-zero runs as
      memsets. fn_00654e84 reaches 95.8% (memset, f_d4 float, stores
      reordered; only the f_bc update and the f_d8 halfword store are
      swapped). The f_bc update clears bits 29-30, so it is likely a 2-bit
      bitfield, but declaring one changes registers (85-92% in 700
      orders). fn_0049b1b8: only its byte store has a zero of its own,
      and the halfword shares the words' zero. bool, signed char, a
      bitfield and float words all fail. Unsolved.
    - The 89 constructors one lwz/stw short (deltas group 3,
      fn_006ef808: two vtable stores, two member constructor calls, a
      32-byte memcpy into f_4, byte stores, `g->f_b8 = this`). ctor_copies
      gives 56%. Two changes help: the lifter's held `v0 = &a0->f_4`
      (computed before the calls) must sit inside the helper, and the
      helper must reach past the memcpy and the f_23 store. With both,
      82.9%. Left: the two vtable addresses are loaded into each other's
      registers, and the final `g->f_b8` store is scheduled after `ld r0`
      in the original. A ctor_copies variant that folds single-use vN
      variables into their use and keeps 12 helper spans was tried over
      the group (40 at -O2, 49 Havok under the flag): 0 match, reverted.
      Helpers nested two deep (base, then derived) gave no better order
      on the example.
    - The 88 near-misses with an extra rldicl (deltas group 4,
      fn_00776f7c) are a source shape, not flags. In the example the
      lifter holds a halfword load in a variable (`v1 = a0->f_233b8`)
      that only the next call reads. Folded into the call, GCC drops the
      second zero-extension: 12.6% -> 71.6%. What is left is the order of
      the argument copies before each call (`mr r3,r30; mr r4,r31` in the
      original, the other way round in ours) and the first call reading
      a2 from r5 before a2 is copied to r30. Retyping the arguments
      (int/void* for v0, int for a2, a2 through a void* parameter) does
      not change that order. A permuter form folding every single-use
      held vN into its use (all at once, and each alone, with 8 orders)
      applied to few of the 88 (192 variants): 0 match, reverted.
    - Tried, no gain (reverted): holding a word read at offset 0 (taken
      for a vtable pointer) across a call like other loads
      (`hold_loads` skips `v.vt` values). fn_00e754bc 34% -> 93% (reads
      `*a3`, an object pointer, before a2's virtual call), but of 51
      changed lifts none matched after permuting (23 closer, 8 further).
      Worth redoing with a register-allocation fix.
    - Havok three-level constructors (fn_00e50f88: base vtable and
      `m_memSizeAndFlags = 1` through `clrldi r9,r3`, then two more vtable
      stores through r3): the zero-extended copy keeps GCC from deleting
      the base stores. `(T*)(u32)this`, a u32 or u64 helper parameter and
      placement new without `throw()` are all folded away; placement new
      declared `throw()` gives the clrldi but also a null test. Not
      solved.
    - fn_005ee1ac group (87, an extra addi): the early `return -1`s stay
      separate in the original, with a `beq-` hint (a confident branch
      prediction), and the function has an empty EH cleanup pad. Not
      looked into further.
    - All forms permuted under the flag over the 130 Havok near-misses at
      60%+: 2 match (+2). Most Havok near-misses (1,213 under 10%) still
      need lifter work, not flags.
    - Permute over the 237 near-misses at 90%+ (+9) and fn_001cf7e0 by
      hand: a 16-byte struct returned by value (hidden r3 slot) built
      from the bytes of a u32 call result through an inline setter.
    - "Separate zero register" stores (`li r11,0` for one member while r0
      holds 0 for the others): a float member set to 0.0f (see above), or
      a byte member stored before the others (fn_00ae4638: `a0->f_d = 0`
      first).
    - fn_007c8db4 family (18): an int parameter passed on to an int
      parameter without extsw: declaring it s64 gives 75%; the rest is
      prologue scheduling.
    - Then a full permute (`WKC2_PERM_ADDRS`) of the 49 near-misses that
      these lifter changes brought to 60%+ (from measure_diff's pct.txt,
      against the 25,849 lifter): 18 match (+18).
- Cloud session, 2026-12-13/14 (overnight, -O0 decompiler), 25,087 ->
  25,213 with the local session's merges (nothing lost): the functions
  built at -O0 now have their own
  decompiler, `tools/research/lift_o0.py`, and their sources are in
  `src/game/o0/` (built `-O0` by the last line of config/flags.txt).
  109 of the 174 frame-pointer functions match (42 KB of code).
  - Use: `python tools/research/lift_o0.py --search --all` lifts every
    function with `mr r31,r1` in its first 40 bytes, searches each one's
    choice points (greedy rounds, then pairs of choices for the
    near-misses at 80%+) and writes build/o0/best/fn_*.c; the log lists
    MATCH lines. `sh tools/research/o0_install.sh <log>` copies the
    matches into src/game/o0/. `--search <addr>...` does a few;
    `WKC2_O0OUT=build/o0b` sends the output elsewhere (to run one while
    a full search runs). About 10 minutes for all, 4 cores.
  - About 50 of the 174 are not -O0 code: optimized functions that use
    alloca (they save many registers, use floats, `stdux`); the lifter
    rejects them in the prologue. The rest: 0xa17590-0xa2900c.
  - How GCC 4.1 at -O0 lays out what the decompiler has to reproduce:
    - every variable has a stack slot off r31; parameters are stored at
      frame+48+8i; a pointer dereference is `lwz; clrldi`.
    - slots: non-addressable locals lowest (roughly reverse declaration
      order), then addressable ones in declaration order, then the inner
      blocks', then the return-value slot (several `return`s), then the
      switch temporary. Objects are wrapped in a struct of u32 or u8 to
      keep 4-byte (not 16-byte) alignment; an array of 16 bytes or more
      is 16-byte aligned (that is what `stvx` zeroing means).
    - returns: several returns use a slot (`lwz r0,R; mr r3,r0`, signed
      ones `lwz r9,R; extsw r0,r9; mr r3,r0`); a single return extends
      (`clrldi`/`extsw`).
    - a call `bl X; nop` is extern; `bl X` with no nop is in the same file
      (a `stub_<addr>` definition, which check.py skips); indirect calls
      go through a descriptor (`lwz r0,0(r9); mtctr; std r2,40(r1); lwz
      r2,4(r9); bctrl`).
    - evaluation order: the gimplifier evaluates operands that need a
      conversion (a non-useless cast: int<->pointer, pointer to a pointer
      of another pointee type, `(u8*)`) into temporaries before the
      statement, the rest while expanding it. That decides the order of
      argument loads (cast exactly the arguments the original loads
      first) and of compare operands; fold also swaps a compare whose
      first operand is a variable and second is not (so a global compared
      with a parameter must be a plain `extern T g;`, not a struct
      member).
    - memcpy at -O0 copies bytewise (`lbz/stb` pairs) unless both sides
      are known aligned: struct assignment of `struct {u8 b[n];}` gives
      groups of four `lbz` then four `stb`, of `struct {u32 w[n];}` word
      pairs; the side whose pointer is declared with the struct type is
      loaded last.
    - idioms: `x-- > 0` (`(x>>31)-x >>u 31`, the store before the test),
      `x / c` (mulhw/addze), `t * 7` (`slwi; subf`), rotates
      (`(x << k) | (x >> 32-k)`), a switch as a binary tree of compares
      on a temporary, `p[i + 1]` folded to `(p + i) + 1`, an int index
      added in 64 bits (`extsw; add`) means an array member of a struct.
  - Not solved (near-misses after round 6): fn_00a22e40 (a 16-byte copy
    whose source is loaded before a local array's address), fn_00a1e794
    (an addressable struct holding an array: local layout), fn_00a19ab4
    (a field's type must equal the callee's parameter type so no
    conversion is evaluated early), fn_00a1b118 and fn_00a20eb0 (local
    object sizes), fn_00a17604. The greedy search is path dependent: two
    runs can match different sets (round 6 installed the union of two).
  - Solved on the way: `(u8)(x & 1)` before a test is the condition of a
    ternary (`c ? a : b`, converted to bool), its temporary in a slot of
    its own (even below the locals area, 48(r31)).
- Local session, 2026-12-13 (night, 16 threads), 25,014 -> 25,104 (+90,
  nothing lost):
  - permute.py with -fno-strict-aliasing on the 1,092 near-misses at
    30-50%: 6 match (8 minutes); with -fno-schedule-insns and with
    -fno-tree-dse -fno-strict-aliasing, 4 more new. Four perm files of the
    second run share a unit file with earlier ones and were skipped: their
    functions may be worth splitting out.
  - 24 pairs of the useful -fno- flags swept: 7 match, one per pair (the
    pairs add little over single flags).
  - permute.py under other flags (`WKC2_CFLAGS`, scratch copy, on the
    1,347 unmatched near-misses at 50%+ restricted with
    `WKC2_PERM_ADDRS`): -fno-strict-aliasing 30, -fno-schedule-insns 18,
    -Os 3, -fno-tree-ter 1 (25,064).
  - Dead stores: the lifter writes every store the binary has, and GCC's
    tree DSE deletes a store the next statement overwrites (the constructor
    "two vtable stores" group). `-O2 -fno-tree-dse` brings 1,410 near-misses
    closer (fn_00a43bac 5.6% -> 94.4%, fn_00daf314 44% -> 96%, the rest of
    that one register allocation only), but as a global default it loses 6
    (constructors at 0x6133f8-0x6139d0 that are not emitted) and gains
    nothing directly; permuted, -fno-tree-dse alone matched 1 of 1,342 and
    with -fno-strict-aliasing 46 (23 new; Havok units are frequent). So
    the original compiler does run DSE on most code: the vtable-store
    constructors need another explanation. -fno-strict-aliasing as a
    global default loses 2,209 (it is per unit).
  - A full permute_all after the cloud's job 5 has 16,667 functions with
    new text (stale variants): 2,400 of them in 25 minutes, 0 matches, so
    it was stopped. Restrict permute.py to changed functions instead.
- Cloud session, 2026-12-13 (late night, last): job 6, two permuter forms
  (below, "Job 6"): `pointer_fields` (u32 members tested against zero
  declared char*, so GCC predicts them non-null as the original does) and
  `member_helpers` (stores into one member's bytes through an inline
  helper taking its address: stwu). Unpruned lift and
  `WKC2_PERM_ONLY=pointer_fields,member_helpers` over the 16,824
  near-misses: 106; classgen, lift_all, port_usa, check: 24,908 -> 25,014
  (+106), nothing lost. 57 of the 60 listed functions of the 0x453a68
  template group (below) now match.
- Cloud session, 2026-12-13 (late night, later): job 5 cycled. Landing pads
  as guard objects and six permuter forms (below, "Job 5"). Unpruned lift
  24,618 (24,554 with the job 4 lifter); permute.py on the 450 near-misses
  whose lifted text changed plus the throw() functions: 20; the six new
  forms alone (`WKC2_PERM_ONLY=bf_narrow,pointer_tests,char_params,narrowed_returns,split_locals,varargs`)
  over every near-miss: 46; classgen 845; final 24,588 -> 24,692 (+104).
  One function lost to the may-throw stubs (fn_001c80cc: throw(), its
  local callee is a leaf) is written by hand in
  `src/game/smeResMdlMeshAry_3.cpp`. `tools/research/measure_form.py`
  (apply one form to a list of addresses, compile, count matches; with
  `FULLDECLS=1` the form returns whole declaration lists) and
  `tools/research/fails.py` (why each unmatched function fails to lift,
  as a census) are the measuring tools. Merged with the local session's
  flag sweep (below): lift_all, port_usa, check give 24,908, nothing of
  either lost. Do not run the whole `permute_all.sh` after a lifter
  change that rewrites many texts (as the may-throw stubs do): on 4 cores
  it found 200 new variants per near-miss, hours for 16,824 of them.
  Permute only the changed functions (`WKC2_PERM_ADDRS`) and the new
  forms (`WKC2_PERM_ONLY`), as above.
- Local session, 2026-12-13 (evening, 16 threads), 24,588 -> 24,806
  (+218, nothing lost):
  - Flag sweep (`tools/research/flag_sweep.py LOG OUTDIR`): every
    near-miss of an unpruned lift compiled with 9 other flag sets. 170
    match only with other flags (`-fno-strict-aliasing` 64,
    `-fno-schedule-insns` 52, `-Os` 33, `-O1` 14, `-O3` 5, `-fno-ivopts`
    1, `-fno-gcse` 1; `-O0` none, as the -O0 functions do not lift yet).
    Each is its own file `src/game/flags/fn_<address>.cpp` with a line in
    config/flags.txt. They are scattered (141 unit/flag pairs), so they
    are most likely other flags standing in for an -O2 source form not
    found yet: replace a file with an -O2 form when one is found, and the
    `-fno-schedule-insns` and `-fno-strict-aliasing` groups are a lead on
    what GCC 4.1 does differently (statement order before scheduling;
    type-based alias analysis keeping a load or store in place).
  - Second sweep (`FLAGSETS="...;..."`, `SKIP=build/check.log`), 22 single
    `-fno-` passes: 46 more (`-fno-tree-ter` 12, `-fno-tree-dominator-opts`
    7, `-fno-tree-copyrename` 6, `-fno-reorder-blocks` 5, `-fno-tree-pre`
    4, `-fno-crossjumping` 3, others 1-2). `-fno-tree-ter` means GCC moved
    an expression next to its single use; the -O2 form is likely a
    temporary written where the original computes it.
  - Deep permute: permute.py with its limits raised about 4x (MAX_WORDS
    320, MAX_VARIANTS 5040, MAX_EXTRAS 600, MAX_COMPOSITES 160) on the
    1,476 near-misses at 50%+: 278,273 new variants in 8 minutes, 2 match
    (moved to src/game). The limits are not what holds the near-misses
    back.
- Cloud session, 2026-12-13 (late night): job 4 cycled. `tools/lift.py`
  is now the measured `tools/research/lift_job4.py` (by-value structs,
  while loops with called tests, float bits, function-pointer tables,
  global function pointers, ctr clamps, trailing base-address arguments
  dropped; the copy is removed). Unpruned lift 24,554; permute.py on the
  695 near-misses whose lifted text changed (`WKC2_PERM_ADDRS`): 20;
  classgen 845; final 23,984 -> 24,588 (+604), nothing lost.
  `build/difftexts.py` is not in git: split two src/lift trees at
  `\n}\n`, key each piece by its `fn_` definition, list the addresses
  whose piece differs.
- Cloud session, 2026-12-13 (night): a lifter round on loops, parameters
  and the stack (below, "Lifter round (job 3)"), plus `permute.counted_records`.
  Unpruned lift 23,931; permute.py on the 1,777 functions whose lifted text
  changed: 33 of 1,594; `WKC2_PERM_ONLY=counted_records` on all near-misses:
  13; classgen 845; final 23,853 -> 23,984 (+131). Lost: fn_00aae860 (one
  function; not investigated).
  (Job 4, below, was cycled in the next session: +604.)
  `tools/research/measure_job4.py PATTERN OUTDIR` measures a lifter copy (a
  directory with tools/, and orig, config, include linked in) on the
  failures of one reason (FAILS=a `lift.py --why`-style list).
  - Lifter round (job 3), measured on the failures of each reason with
    build/t2/measure.py (lift, compile with compile_all, compare):
    - bdz loops (`for (i = 0; i < N; i++) { ...; if (!c) break; }`, GCC:
      `mtctr; b body; top: bdz exit; body...; bc top`) and loops entered
      by a jump into their body: `rotated_loops()` rewrites the words
    - More of the same family (pool116): the operand order of the key compare (`cmpw k,loaded` against `cmpw loaded,k`) goes with `-fno-tree-ter` (0044bb30, 009bb994, 004262ac), or `-fno-tree-dce` with the key as a `const int&` of an inline (00147dec). A table walk with a counter in the for header, `for (int c = 0; c >= 0; c = *p) { if (c == k) return i; i++; p++; }`, needs `-fno-tree-dominator-opts` (005e8b9c). Two exits written as one condition or as `if (c > n) break;` inside are different code: try both with `-fno-gcse` (00553788, 0081f670, 000bf2dc).
    - **Local lookup table** (`addi r11,r1,112` ... `add; subf; addi -8`): a copied or zeroed local array walked with a pointer, `P t[4] = {{0}}; t[0].v = 1; ... t[0].k = hash(...); for (P* e = t; e->k; e++) if (e->k == h) return e->v;` at plain `-O2` (00980688, 009a0a64, 009a16c8, 009a2dd4, 009a2c14). The array has one spare zero entry; the frame size tells the length.
    - **The type of a tested value moves code.** `if (p)` on a pointer is predicted taken (81%), on an integer it is even: the same function with `u32 a9` instead of `void* a9` puts the other arm of its if/else first (003a3574, 004acc4c). `menu/zt.py OUTDIR LIST` tries both readings at every zero test of a near miss. For a member function `bool ok() const { return d != 0; }` the prediction is even as well (0007e550).
    - **strcmp, strlen and memcmp are `pure`** (`fn_00bc2fc0`, `fn_00bc2f00`, `fn_00bc2fd0`, `fn_00bc8710`): only then is `s->n` in the loop condition hoisted out of the loop, and `cmpw i,n` keeps its operands in that order (0075c328, 0001a374, 006accc4). A bound that is converted in the condition (`u16 n; j != n`) does the same (00216eac). `menu/pur.py OUTDIR LIST` tries both.
    - **`menu/ty.py OUTDIR LIST` tries other types at every declaration and cast** (return type, parameters, locals, members, callee prototypes), one at a time, and keeps what helps: 8 exact in the first minute over 603 near misses. Run it before spending time by hand on a near miss. MX is the highest score to try, LIM the seconds per function.
    - Small ones since: the return type decides a last `extsw` (`int`, not `s64`: 0002c998); a copy `u32 c = n;` of a count whose address was taken fixes the outer loop's compare (0054c680); `for (...; i++, b++) f(b)` is not `f(b++)` (00522f18); a literal copied with `__builtin_memcpy(b, "/app_home/", 11)` gives all byte loads, then the stores (001bc998); a float compared after `if (m && t > 0 && t >= m)` with `t` computed before the test is sunk into the arm by GCC itself (00412bd0); a table copied to the stack from inside a larger constant object is `A t = g.a;` with `g` a struct holding it (0085361c, 009600a8); a flag passed as `!e->d` is `bool f = !e->d;` (002ccb8c). `menu/auto.sh ADDR...` runs ty, zt, pur, addf and the greedy search on a near miss one after the other: 2 to 4 of 10 first drafts are exact, it adds 1 or 2.
    - Counter with its exit test after the call (`cmpwi cr6,rI,19; cmpwi cr7,r3,0; addi rI,rI,1`) next to a moving pointer: `for (int i = 0; i != 20; i++, e++)` with `-fno-tree-loop-optimize` (003a3574, 003a14d8, 003a33e8 near).
    - `std r0,N(r1)` or the first load of the body scheduled in another place in the prologue: `-fno-strict-aliasing` (0007e550, 0007e3dc: binary search in a sorted map, with `-fno-tree-dominator-opts`).
      (blocks reordered, branches retargeted, calls kept absolute) so the
      body comes first and the latch is a conditional branch, and
      `_bdz_latches()` turns `bdz X; addi...; b H` into `addi...; bdnz H;
      b X` when the addi targets are dead at X. Tried only when the plain
      lift fails and the reason is a jump into a loop body or an unknown BO,
      or the function has a bdz. BO failures: 79 of 283 lift, 15 match
      directly. Plain jump-into loops (search loops `for (p = b; p < e;
      p++) if (...) return p;`): 173 of 1,803 lift, 2 match; GCC's layout
      of these (step block first, entry jumping past it) came from no
      source form tried (pointer, index, u8/short index, while, != end,
      -fno-ivopts; fn_00956528).
    - `permute.counted_records`: a pointer stepped through a counted loop
      written as `&((marr*)(B))->e[i]` with the function returning the
      record type instead of void* (fn_00043548, fn_0040c3d4: the typed
      return is what makes it match; with `return (void*)(p)` it stays
      at 53%). 10 of 37 bdz-loop near-misses.
    - A parameter first read on another path (`rN read before it is set`,
      fn_009abed4): the then-path materialized the parameter after the
      else-path's state was saved. Each path now carries the registers
      written or cleared on it (`pclob`, saved with the snapshot, union at
      joins); a register not in it reads as the parameter. 319 of 478 lift,
      10 match directly.
    - `std rN` of an untouched parameter into a conversion slot (red zone
      int to float before a tail call, fn_0003a1a8) and 64-bit locals
      (`std` to a local whose address is taken or that is read back with
      `ld`, then `ld` from it: `u64 l = 0; f(&l); return l;`, fn_0007bb20):
      596 of 1,578 "stack load"/"spill" failures lift, 22 match. A
      parameter stored to its home slot above the frame and read back
      (`std r3,160(r1); lwz r3,160(r1)`) is a struct passed by value: it
      fails ('parameter home slot'); so do structs built in the red zone
      (`stw r5,-12(r1); stw r4,-16(r1); ld r4,-16(r1)`). Struct-by-value
      parameters and returns (also virtual calls with r3 = result buffer,
      r4 = this, 150 "not the object whose vtable was read") are the next
      lifter feature here.
    - `sradi`: of a word moved up (`rldicr 32`) by 32 + n is `(int)x >> n`;
      GCC writes `r != 0 ? -1 : 0` as `-abs; rldicr 32; sradi 63`
      (fn_00034a54). System call arguments are r3 up without gaps (r9 set
      to a global's address is not an argument).
    - Loop variable updates are a parallel assignment: they are now ordered
      so an update that reads another loop variable comes before that
      variable's update (`v3 = v2[1]; v2 = v2 + 1` for lbzu), with a copy
      for cycles. Before, the lifter wrote them in register order and the
      loop read the stepped value (wrong code, so never a match).
    - Tried, nothing: a larger duplication budget (64x: 131 of 467 "too
      much duplicated code" lift, none over 10%).
    - Jump tables indexed with `rldic rI,x,2,30` (switch on an unsigned
      value zero-extended in the shift): 104 lift, 18 match directly.
      `rldic` otherwise is `(u64)(u32)x << sh`.
    - `rldicl` of a 64-bit value with any rotate and mask: rotate and mask
      in u64 (203 lift, 6 match).
  - Lifter round (job 4), measured the same way:
    - Structs passed by value (`std rN` of a parameter to its own home slot
      above the frame, then reads of it other than an int's low word):
      `byval_groups()` finds the registers, the parameter is declared as a
      struct of the fields read (named by layout, `bv_u320_u324_u328_s12`,
      hoisted to the file top so callee declarations can use it) and read
      as `a1.f_4`. Member access is what matches: through `&a1` GCC
      computes the address. A by-value struct passed on whole to a call
      (GCC copies it to a temporary, `ld r3` + a built `r4`) is the
      parameter again (`forward_byval`): 469 of 575 "parameter home slot"
      failures match directly (a family of ~380 thunks in 0xbd0000-0xc4ffff
      `void f(T* a0, S a1, X* a3) throw() { a3->vf0(); g(a1, a0, 0); }`).
    - A while loop whose test calls a function (`while (f(x))`, entered at
      the test): the test's statements become a comma expression in the
      condition. 183 of 368 "loop test with side effects" lift, 6 match.
    - Float bits read as a word through the red zone (`stfs; lwz`, and
      `stw; lfs`): a union in a statement expression
      (`({ union { float f; u32 u; } _u; _u.f = x; _u.u; })`; `*(u32*)&x`
      is 75%). 3 match.
    - An indirect call through a word of an object that is not `this`: a
      table of function pointers (`((void (*)(...))(FIELD(void*,
      FIELD(u32, g, 0), 4k)))(args)`): 116 lift, 9 match, 11 more at 96%
      (a call result tested with cmpdi; the `wide_tests` form). With
      `r4` = the object it is a virtual call returning a struct (r3 = the
      result buffer, 113 functions): still fails. `R f(A* a) { return
      a->f_8->vf4(); }` matches fn_00c9b9a8 by hand; the lifter needs
      struct returns (its own and the callee's) for these.
    - A global function pointer tested and called (`if (g_fp) g_fp();`):
      word 0 of a global read in a function with an indirect call was taken
      for a vtable pointer. 62 of 177 lift, 4 match.
    - `ctr = max(n, 1)` clamp of counted loops (`mtctr n; blt T ... T: li
      r0,1; mtctr r0; b back`): `unclamped()` drops the branch on a retry
      (GCC puts it back from `for (i = 0; i < n; i++)`); 20 lift, none
      match yet (signedness of the u16 count, return value guess).
    - Callers that build a struct and pass it by value (`S s = make(28);
      g(s, ...)`, fn_000478e0; `S8 s; s.a = x; s.b = y; f(a0, s);` with a
      static callee matches fn_00526b10 by hand) are the next step of the
      same feature.
  - Job 5 (measured on the failures and near-misses of each kind with
    tools/research/measure_form.py, then cycled):
    - Exception landing pads as guard objects (`Lifter.guard_stores`,
      `cleanup_guard`). A pad that only resumes unwinding (`bl
      _Unwind_Resume` right after a return or a branch, nothing else)
      is an empty cleanup: a local object with an empty constructor and
      destructor (`guard_X _g;`). It also keeps GCC from tail-calling the
      last call (fn_008c56c8). A pad of `lwz rT,TOC; stw rT,off(rHome)`
      (rHome a copy of a parameter) restores a base vtable when a
      constructor throws: a guard whose destructor does the stores unless
      it was dismissed, `_g.p = a0;` at the start, `_g.p = 0;` before every
      return (fn_00808768; GCC drops the dismissed path's stores). For the
      cleanup to stay, the callee must be able to throw: local stubs in a
      file with a guard (or with a throw() function) call an external
      `wkc2_may_throw()`, otherwise GCC knows the stub cannot throw.
      `lift.GUARDS = False` in classgen.py (it writes these itself).
      Directly: 34 more matches on the 3,300 unmatched functions with a pad,
      4 more of the throw() functions with local calls.
    - Not done: pads that call a base destructor (`mr rS,r3; mr r3,rH; bl
      D; nop; mr r3,rS`, 297 functions, constructors with a base whose
      destructor is out of line). A guard with `if (p) D(p)` keeps the
      null test (GCC 4.1 does not fold it on the EH edge), an `int on` flag
      too; a placement-new with a tag `operator delete(void*, void*, tag*)`
      that calls D gives the right pad shape (EH-only cleanup) but one
      `clrldi` and a register swap more (fn_004a1e64). Classgen's domain.
    - permute.py forms: `bf_narrow` (64-bit bit field stores of up to 32
      bits through a struct whose field is `unsigned int`: GCC computes
      the value in 32 bits, rlwinm instead of rldicl; fn_00344fd0, 5 of
      73); `pointer_tests` (`(int)(v3) != (int)(X)` of a void* variable as
      `v3 != (void*)(X)`, fn_00b82594, 1 of 305); `char_params` (an int
      parameter used as a FIELD base declared `char*`, `a0 + K`: no
      clrldi before the add, fn_00714868; 23 of 321);
      `narrowed_returns` (a returned call result from a callee declared
      long long while the function stays int: extsw after a bl instead of
      a tail call, fn_00ae1970; 1 of 790); `split_locals` (the lifter's
      local block `l` as one variable per referenced offset,
      fn_0004db50 `short l0, l1; f(&l0, &l1)`; 10 of 2,312);
      `varargs` (`l.f_0 = (char*)&l + K` is va_start: `int f(int a0, int
      a1, ...) { __builtin_va_list ap; __builtin_va_start(ap, a1); ...`,
      fn_00aca940; 6 of 28).
    - Search loops over a record array that GCC lays out step-first
      (`addi; cmplw; blt body; b out; step: addi; cmplw; ble out; body:`)
      come from `R* e = a0->r + N; for (R* p = a0->r; p < e; p++) {...}`
      with a0 typed as the struct holding the array (`&a0->r[N]`, an int
      or void* base, or `p < a0->r + N` give other code; fn_00956528,
      fn_00140d9c with `if (..) continue;` twice). Only 3 unmatched
      functions have exactly this shape; not taught.
    - Typed global arrays: an indexed load from a global with no clrldi
      (`lwzx r3,r9,r0`) needs `extern u32 g[]`, not `extern char g[]`
      with a cast (fn_005c3e20 to 87%; the index's u8 truncation still
      differs).
    - Varargs functions (std r(n+1)..r10 above the frame): 57 unmatched,
      most with other locals as well.
  - Job 6 (permuter forms, measured with tools/research/measure_form.py):
    - `pointer_fields`: GCC 4.1 predicts a pointer compared with zero as
      non-null (the pointer heuristic); an integer test gets another
      probability, so the null path is laid out elsewhere. A u32 member
      only tested against zero is declared `char*` and tested `p->f != 0`
      (stores to it cast to char*), each member alone and all at once,
      each also with a `void*` return declared u32 and with
      `return_types`. Solves the 35-copy template at 0x453a68 (near-miss
      group 11 of the job 4 notes: `if (p && f(p)) return x; return 0;`).
      15 of 383 sampled functions with such a test. The same through
      `FIELD(char*, base, off)` for FIELD tests: 0 of 310 (dropped).
    - `member_helpers`: a run of constant stores into one member's bytes
      (`((u32*)(&a0->f_24))[2] = 0` and the like, with the member's own
      store) as a static inline helper taking the member's address
      (`mh_X(char* p) { FIELD(u32, p, 0) = 0; ... }`): the helper's
      parameter is a pointer of its own, and the first store becomes a
      store with update (`stwu r9,36(r29)` after a copy of a0,
      fn_000981e8; an inlined constructor of a sub-object). 9 of 242
      sampled.
    - Not solved: a constructor's two vtable stores in a row (base, then
      derived; 985 unmatched functions have a store overwritten by the
      next statement). GCC drops the first; a store through a volatile
      pointer keeps it (fn_006ee5bc 12% -> 61%) but no function matched
      (0 of 328): these constructors also save a register they never use
      (r28/r29 in fn_0072ff34, fn_006ee5bc), and in fn_00e50f88 the base
      part is stored through a `clrldi` copy of this, so the base
      constructor is inlined with its own converted this. An inline base
      with `(T*)(u32)this` folds the conversion away.
    - Not solved: fn_00654e84-like store sequences whose order the
      original keeps exactly where GCC reschedules ours (the other
      session's `-fno-schedule-insns` group is likely the same thing).
    - Constructors with dead base vtable stores (near-miss groups of
      `deltas.py` after job 6: "lacks lwz,stw" 90, "lacks ld,lwz,std,stw"
      79, "lacks lwzx2,rldicl,stwx2" 66) are classgen's: real C++ class
      chains reproduce them. fn_00e50f88 (three vtable stores, the first
      through a `clrldi` copy of this) is `struct B { virtual ~B(); u16
      pad, x; B() { x = 1; } }; struct M : B { u32 y; M(int a) { y = a; } };
      struct D : M { D(int a); }; D::D(int a) : M(a) {}`: the same
      instructions, registers r11/r10 where the original has r9/r8 (a root
      class or hidden levels do not change that). fn_0072ff34 (two stores,
      then a call, and r28 saved but unused): the function after it,
      fn_0072ffa4, is exactly the deleting destructor of a base with an
      inline `virtual ~B() {}`, but no form tried keeps the base's store
      (an empty base constructor's store is dead; with a throwing call a
      landing pad appears that the original does not have). To try a
      constructor by hand: compile with tools/check.py's compile_all and
      compare the `._ZN1DC2Ei` symbol with the address (try.py only looks
      at fn_ names).
    - Not useful: `(int)(t1) != 0` of void* call results as pointer tests
      (0 of 374), pointer_fields through member chains `(&g)->f_0->f_78`
      (1 of 130).
    - Near-miss group "addi,stw / stwu,mr" (61, fn_00dd3fe0): constructors
      of classes with several vtables (stores of g+0x30, +0x44 ... into
      one object) followed by the 0, 0x80000000, 0 member of fn_000981e8;
      multiple inheritance in classgen would be the way.
    - A flag sweep (tools/research/flag_sweep.py, 16 flag sets) of the 271
      near-misses whose lifted text changed in job 5: none match.
    - Also not useful: int/u32 parameters tested against zero declared
      char* (1 of 211), member_helpers with non-constant values passed to
      the helper (1 of 65 that compiled).
  - Near-miss group 1 of `deltas.py` (one `mr` too many, 248 functions,
    86 of 88 bytes): a call through a function pointer read from a global
    (`((f*)(g->f_38))(...)`) got the global's address, left in r9, as an
    extra argument. lift_job4.py drops trailing arguments that are the
    pointer's own base address (also for virtual calls): 97 of the 248 match.
  - Near-miss group 11 (79, a 35-copy template at 0x453a68), solved in
    job 6: GCC lays out `if (p && f(p)) return x; return 0;` with the call
    path falling through when p is a pointer (`char* f_4`, the pointer
    heuristic), not an integer; `__builtin_expect` came close but set a
    branch hint bit (`pointer_fields`, 57 of the 60 listed match). Group 2
    (186, one `mr` fewer): the original keeps a parameter in two registers
    (an inlined helper's copy, fn_00c4cf6c). "branch out of a loop body"
    (1,137): letting loop exits into shared return tails lift gave 58
    lifts and no match (the tails need joins, fn_0096176c).
- **Small ones since pool 120** (Heron): a float parameter before later integer ones skips a GPR, so an
  unloaded r4 can be the float's slot (005650e8, 006939e8); `addi r3,r1,N; li r4,K; bl` without a
  `clrldi` on r3 is a constructor `K(int)` or a struct returned by value, and a 12-byte struct passed by
  value is an `ld` pair (0069f914, 0092c4a0, 008a2520); `rldicl ..,63; cmpwi` is `bool f : 1`, also in a
  u32 or u64 unit (002f5fac, 00886d60, 00611dc8, 006959f8), `rlwinm r0,r0,0,29,29` is `u32 f : 1`;
  quicksort (00660ec8, 0041f424, 00889664): swap the middle to `l`, `if (less(a[l], a[i])) swap(++m, i)`,
  swap back, two self calls; `R r = { 0 };` keeps the dead zero store of a member written later
  (0016b538); `memset(p, 0, 64)` and `(p, 0, 36)` store the tail word first (004996e0, 0064d1a4);
  `int r = 1; if (x) { ... r = 4; ... }` gives `li r9,K` and one `extsw` return (00886d60, 0063703c);
  a loop count read once into r27 is `int n = s->n;` before the loop (0075c328);
  `E* r = 0; if (n) {... r = e;} return r;` gives `li r0,0; b` to a single exit (0031c248);
  `cmpdi` on a pointer parameter is `T* const p`; two-value enum returns are `clrldi r3,r3,63` (005e19e0).
  `K(int)` of a library import (00bc8a30) has to be named `stub_K`: an import isn't a function start. A
  global that is defined in the same file, not `extern`, is reached as one TOC
  slot plus an offset instead of a slot for symbol+16 (0052e858).
  `__builtin_memset(&c, 0, 8)` on an 8-byte struct keeps it in memory and
  copies it by halfwords (0097642c). Format strings written as literals avoid
  a `clrldi r4` that `extern` arrays give (00086e74). A tag table for the text
  formatter (00847400, 00847ed4) is filled field by field; an aggregate
  initializer clears it with `stvx` first. `rldicl rX,rX,42,63` on a 32-bit
  load is `bool f : 1` inside `u32` neighbours (00214aa0). Constructor
  with a smart pointer pair and unwinding (00950338/009504ac): members with
  their own inline constructors, bit fields set in the initializer list (not in
  the body) so that they come between the member constructors, destructors
  only on the members that have cleanup code.
- **Small ones since pool 125** (Heron): a call with a 9th argument puts the locals at r1+128 (0087995c,
  005f328c). A function returning a struct by hidden pointer that ends in `mr r3,r30` is
  `RR fn(..) { return g(..); }`, with `u16`/`u8` parameter types where the original has them (0054ddc0); a
  4-byte struct returned in memory gets its slot after all other locals (005c17f0). `bool c = e->a != 0;
  u32 b = e->fb;` tested together give `cmpwi cr6` + `rldicl ..,63` (00258960), and the implicit
  `operator=` of a class with a destructor gives the member-by-member copy order (00258960). The script
  lock and handle classes: `LK(R* q) { p = 0; if (q) { p = q; lock(p->h); } }` and `R0::b(i)` (00231ae0,
  002321b8). A temporary with a copy constructor passed by value gives a raw `addi r7,r1,N` (004e8994).
  A struct whose copy goes field by field (byte, halfword, word in turn) has a user-written
  `operator=` called from its copy constructor, and a plain first part in a base struct (`struct H : T4`)
  keeps the plain load order for that part (00562b3c). `if (s->n == 0) s->n = 1; h.d = s->n; s->n = h.d + 1;`
  is a wrapping counter (00562b3c). `tools/research/menu/prm.py FILE SECONDS` hill-climbs the order of the
  simple statements between `/*<*/` and `/*>*/` (000e3850 .035, 00774e18 .223 -> .116).
- **Small ones since pool 126** (Heron): the scheduler pulls the last store of a block up first, so the
  store that comes early or first in the target is the LAST one in the source, the rest keep source order
  (0002a060, 008c3844, 006a8a2c, 0092ce00). `aprm.py SECONDS FILES` marks every run of simple assignments
  and runs prm.py on it: 007da644, 00272024, 005cf2f4, 0034495c, 009a8c48, 00775d9c. `pp.py FILE "a; b; c;"`
  tries every order of one span. An inline difference `off(a, b)` keeps an address difference unfolded in
  upload loops; an `s64` index gives `cmpdi rN,K; bne`. Two `u8` flags next to each other tested in one
  `if` are merged into one word load: write two `if`s (00807118). A small struct on the stack whose stores
  are reversed is declared and assigned in reverse (003be2a0). A table of functions that takes only the
  object (`vt->del(p)`) is not a virtual (00567444). Three `bool f : 1` and a `u64 : 61` in one 8-byte word
  give the single-bit tests on `ld` (001513c0). `operator new`/`delete` defined inline over same-file
  stubs give the unwinding call with the size (00311788). A named constant `extern const float g_..`, or
  `g + g`, instead of a literal (0084e2d8, 006620b4). A null-terminated `void* v[8] = {a, a + 1, 0}` is a
  local initialiser (00404b6c). Four equal zeroed locals: the declaration order fixes the slots and the
  assignment order the stores, so separate the two (0092ce00). A clamp on an `s16` is two `if`s and the
  sum used as an index is another `s16` (003b9c84). GCC 4.1 bug: after `wkc2.h` the first local of a method
  defined in a class is taken as `extern`; put any prototype before the class (003d0d48 .34).
  Destructors that only unwind through some members: declare the library destructors that get no landing pad
  of their own `throw()` (0050bf68, 0050c1d0, nine 32-byte members of fn_00c2c508); the same for an
  `operator new` that would otherwise add a `cmpdi r4,-1` filter (00401384 .039). 73 functions without source
  have `_Unwind_Resume` and at most one branch, most of them constructor/destructor pairs.
  A callee declared `int` where it was `void` changes the order around every call (008fa4a8 .176 to 0, eighteen calls
  in a row whose `mr r4` and `lwz r3` were swapped). `tools/research/menu/vi.py OUTDIR LIST` tries it
  callee by callee (greedy) on a list of sources: 16 exact out of 7,700 hand and menu drafts in ten minutes, from
  scores up to .128, and 120 closer. `subs.py` tries the product of text substitutions on one source.
  **Callees that only read memory, tried as `pure`**: `tools/research/menu/vk.py OUTDIR LIST` adds `__attribute__((pure))` or
  `throw()` to one callee at a time, or declares memset/memcpy/strlen/strcmp/... as GCC's own builtin renamed with `__asm__`
  (greedy, on hand and menu drafts). Eight exact in two minutes (003f0eb4 002342ac 000deec4 00218cbc 001ac0d8 00891380
  008ae76c 00969010, from up to .285), 190 of the first 2,000 closer; two thirds of the gains are `pure`. Signs: a global or field read once and kept
  in a register over a call, a load that stays after a call it could cross.
  A script command with optional arguments is nested (`if (n > 1) { ... if (n > 2) { ...`), and an inner call goes
  into a local first when the outer call's global address is loaded after it (00232ba8). Declare parameters as
  pointers, not u32, when the target holds one extended copy per argument (003b5758). A `struct H` passed by value twice: copy it field by field
  in the order `b, a, c` (008c5564, as in 008796bc).
  **Declarations of data** (`tools/research/menu/vn.py`): `const`, `volatile` or hidden globals and `const volatile` members, tried greedily: 0063acb4, 005f691c, 007e65f8,
  007e66b4. `vm.py` runs vi, vj, vk together. `permst.py FILE "a; b; c;"` tries every order of a run of statements (009ab388, 000e74f4).
  **More forms found by hand:**
  - A null test whose *null* case is laid out first (`bne` to a block far below) is a test of an `int`/`u32` (an offset or handle), not a pointer; a pointer gives `beq` to the null case
    (000d0354, 0044d218, 00128e84; the other way round 004229b0).
  - A null test kept after the same pointer was written through: two pointers, `void* pp = alloc(); Pt* p = (Pt*)pp; p->id = n; ... if (pp) free(pp)` (00145654).
  - A struct copy that moves only the used bytes (37 of 40): the struct has a constructor of its own (003f6450).
  - `K k(5); return alloc(k.k, n, 0);` in two inline functions shares one stack slot; an unused `K(5);` temporary takes another (00145654).
  - `rlwinm rX,rX,N,N,31; rotlwi rX,rX,32-N` clears the N bits after the first N, i.e. `u32 z : N; u32 f : N` with `f = 0` (003c50fc, 00217098).
  - `cmplwi r30,5` on an unmasked parameter before a switch table = `u16` parameter (008c0c18). `beq-` on a null test = pointer-typed parameter (008c9670).
  - A struct passed by value to a same-file function: `stub(void* a, Q q) { asm("" : : "r"(a), "r"(&q)); }` (00372024).
  - Reference-counted handles written as a class (copy constructor, destructor, `operator=` with the self test) match whole functions at once (0020e104, 0093e150).
  - Lua functions: early exits through `if (!x || s.count() <= 1) return s.none();` and the array append as an inline method that returns when full (00287754).
  - `cmpdi` on a pointer parameter that is also used later: `T* const k` (0008ae24).
- Cloud session, 2026-12-13 (evening): the batch measured in
  `tools/research/lift_next.py` is merged into tools/lift.py (member-object
  virtual calls, per-load vtable guess `vtable_loads()` on a retry,
  divw/divwu, signed division by a constant via mulhw/`sdivisor()`,
  sld/srd/srad): unpruned lift 23,835; permute.py run only on the 735
  functions whose lifted text changed (`WKC2_PERM_ADDRS=file` restricts
  permute.py to the hex addresses listed in the file), 18 of 643 matched;
  classgen 845; final 23,759 -> 23,853 (+94), nothing lost.
- Cloud session, 2026-12-13 (afternoon, 4 cores): the two functions lost
  with the tw/rldimi change (fn_0001c894, fn_0023a748) were lost to the
  header, not the lifter: declaring the `BF64` templates in wkc2.h changed
  the operand order GCC picks for a commutative add in both (`add
  r0,r31,r30` for `add r0,r30,r31`). BF64 now lives in
  include/wkc2_bf64.h, which `lift.file_text` includes only in files that
  use it (23,757 -> 23,759, nothing lost). Lesson: anything added to
  wkc2.h can move matches; measure header changes with a full check.
- From a local session on 2026-12-13 (tools merged, output since
  regenerated). On the tree of 883194d (22,635) these lifter
  changes gave 22,693 (+60):
  - `tw` as a literal asm trap (94 of 140 functions that failed on it lift).
  - `rldimi` stored back to its doubleword as a 64-bit bit field,
    `((BF64<pos, width>*)&f)->b = x` (template in include/wkc2.h; 40 match
    directly). `rldicr` as sldi / clrrdi.
  - (Merged and cycled 2026-12-13 evening; kept for reference.)
    `tools/research/lift_next.py` added member-object virtual calls
    and a per-load vtable guess (`vtable_loads()`, used on retry; 690 of
    827 "vtable internals" failures lift, 66 match directly), divw/divwu
    (69 of 105 lift), signed division by a constant (mulhw, `sdivisor()`;
    30 of 45) and sld/srd/srad (15 of 38).
    `tools/research/measure_fails.py` measures a lifter on the failures of
    one reason (PAT=regex, TOOLS=dir; reads build/try/fails.txt from a
    `lift.py --why` run).
  - 162 functions were built at -O0 (frame pointer `mr r31,r1`, nearly all
    at 0xa00000-0xad0674); fn_00a1809c matches at -O0. (Done since:
    tools/research/lift_o0.py, see the top of this section.)

- Research round, 2026-12-13 (cloud session, 4 cores; 22,508 -> 22,562 ->
  22,588 -> 22,635 -> 22,808 -> 22,821, nothing
  lost):
  - `permute.hoist_args` (+54): a call argument read from memory, held in a
    variable set before the assignments just before the call. GCC's combine
    pass will not merge a pointer argument's zero extension into its load
    across a store, so the original's `lwz; ...; stw; clrldi; bl` is
    `p = g->f; l.f_0 = 0; f(p, &l)` (fn_00143890, fn_00654c10). It came from
    delta group 1 ("lacks rldicl", 294); the `fn_000fde80` callers (about
    40) are one shape of it.
  - `permute.float_zeros` (+26): a u32 field only ever stored as zero,
    declared float and stored `0.0f`. GCC reuses a register it knows is
    zero for an integer store (ours `stw r0` right after testing r0), but
    loads a fresh `li r0,0` for a float store, as the original does
    (fn_008f08d0). Taken from delta group 4 ("lacks addi", 141). It
    changes declarations, so it is in `DECL_FORMS` (called with decls).
  - `lift.py` (+47): `rldicl` on a doubleword loaded with `ld`, taking at
    most 32 bits that reach past bit 31, is `(int)((x >> n) & mask)` on the
    u64. The sign-bit case (`rldicl r9,r0,1,63`) was lifted as bit 31 of
    the low word (`(u32)(x) >> 31`), which is wrong for a doubleword
    (fn_001a1620: `(int)(FIELD(u64, t0, 0) >> 63) == 0`). Wider masks
    (`clrldi` by 1 or 2) still fail to lift: their result is 64-bit.
    Delta group 1. The cycle permuted with only hoist_args and float_zeros
    (WKC2_PERM_ONLY); newly lifted functions have not had the other forms.
  - `permute.uint_params` (+173): `int_params` with the parameters taken
    as `unsigned` instead of `int`. A virtual call through a parameter
    that came from an unsigned integer zero-extends `this` once
    (`clrldi r3,r3,32` before the vtable loads, fn_00f45ad8); as `int`
    GCC gives other code (88%). 260,526 variants of 15,967 near-misses.
  - `permute.uint_composites` (+13): uint_params then one more
    whole-function form; 274,544 variants with 4 reorders each
    (`WKC2_PERM_ONLY_ORDERS=4`). Small: most uint_params functions needed
    nothing else.
  - Looked at, not solved: the 68-byte `fn_000fde80` callers that store
    a parameter into the local before the call (`fn_0014383c`): hoisting
    the argument gives the clrldi but loads into r0 (a0 still live in r3);
    volatile fields and `&a0` do not reproduce it. `fn_00c4cf6c` (group
    "lacks mr"): 86% with uint_params, only the prologue's `std r0` is
    placed later. `fn_006accb4`: returns `&a0->f_3b70` unextended after a
    vector store; void, u64, long long and reference returns do not match.
    `fn_008f90e8` (group "extra mr"): fewer arguments to the library
    trampoline give 57%; the argument setup is scheduled before mflr in the
    original.
  - `WKC2_PERM_ONLY=<form>[,<form>]` restricts `permute.py` to the named
    forms and their reorders. A fresh checkout has no
    `build/perm_tried.txt`, so the full form set would recompile millions of
    variants (hours on 4 cores); this run measured the new form alone in
    16 minutes of permuting (78,000 variants of 16,048 near-misses). A full
    run on a machine with the tried list tries the rest.
  - `DELTAS_MAX=N python tools/deltas.py LOG G` lists up to N of group G's
    functions (60 before).

- Target: **v01.15** since 2026-12-11 (the user wants only the final
  version). Everything below was regenerated against it from scratch; the
  v01.01 results are in the history up to `c6ac5a5` (19,213 matched).
- Matched: **27,159 of 51,929 functions** (10.63% of code, 966 of 4,662
  units complete), compared with 19,256 in the USA project:
  - `tools/gen_simple.py`: 8,678 (`src/gen/`, 47 pruned);
  - `tools/lift_all.sh`: 19,828 in total after it (counting the earlier
    permuted and class files);
  - `permute_all.sh`: `permute.py` 3,102 in all (`src/perm/`; the
    2026-12-11 research run added 962 from 280,187 variants of 12,806
    near-misses), `classgen.py` 89 constructors (`src/cls/`; 841
    constructors and destructors since 2026-12-12); 20,974 after the final
    lifter rounds (2026-12-12: the permuted files rebuilt one TOC
    slot per file, 3,143 of 3,143 matching, and 13 functions salvaged from
    an interrupted permuter run);
  - `tools/port_usa.py`: 29 (`src/usa/`, `config/symbols_usa.txt`; it only
    adds what nothing else matched, so the number falls as the lifter gains).
- Cloud session, 2026-12-13 (Linux, 4 cores, compiler native;
  22,508 -> 22,607 -> 22,907 -> 23,044 -> 23,158 -> 23,195 -> 23,445 -> 23,601 -> 23,625, nothing lost; permute.py 913
  more in eleven `WKC2_PERM_ONLY` cycles, 92 functions matched by hand in
  `src/game/`):
  - `permute.py` forms: `hoist_args` (a call argument that only reads
    memory read into a variable one statement earlier or at the start of
    the body: GCC then loads it before a preceding store to a local and
    zero-extends it, fn_00143890; 42 direct of 12,374 near-misses);
    `float_zeros` (u32 members only ever set to 0 declared float: GCC then
    loads a fresh 0 for them instead of reusing a register known to hold
    0, fn_008f08d0, fn_00280624; 28 direct with a few orders);
    `builtin_calls` also takes callee shapes with an unsigned size and
    converts every library call of a function at once (memset then
    strcpy, fn_007abbb0). 99 matches in the cycle.
  - `WKC2_PERM_ONLY=form,form`: the permuter generates only those forms.
    For a machine without `build/perm_tried.txt` (a fresh cloud checkout):
    the other forms failed in earlier runs, and recompiling the two
    million or so variants takes hours on a few cores (400 functions per
    10 minutes on 4). While the lifter output is unchanged the result is
    the same as a full run.
  - Concurrency: `check.compile_texts` writes `build/texts/N.cpp`; two
    processes using it at once (a measuring script beside `permute.py`)
    overwrite each other's files and permute.py crashes. `try.py`
    (compile_all) is safe beside a pipeline; anything that calls
    compile_texts is not.
  - Hand matches (src/game/), shapes worth a form each:
    - a loop over a u32 count compared unsigned (`beq` on entry where ours
      has `ble`): `for (u32 i = 0; i < a0->n; i++)` or `(u32)i < n`
      (fn_009a5cec, fn_00423560, fn_00961828, fn_00290f54);
    - `&a0->r[i]` on a declared member array of records instead of
      `(char*)a0 + i * S`: GCC adds the base last (fn_0056e2b0,
      fn_002802a4, fn_00152388, fn_0003e1b4);
    - GCC's `-abs(x) >> 31` (x != 0) done on the 64-bit register
      (rldicl r,r,33,63 where ours has rlwinm): `(u64)(-abs(x)) >> 63`
      (fn_00c7a760, fn_00b6a958); a sign bit of an int the same way
      (fn_0041d6bc); a u64 field's top bit is `f >> 63` (fn_0083d880);
    - a one-bit `bool` bitfield test gives rldicl where a mask gives
      rlwinm (fn_008cff9c);
    - a chain of loads read once into a local pointer, then integer adds
      in the original's order (`(a1 * stride + (int)p->off) + (int)p`,
      fn_002d8af0 and three like it);
    - a decremented signed short counter: `if (--a0->f_6 == 0)` with the
      member declared short (fn_00c9151c);
    - a pointer argument the lifter passed as int (clrldi in the
      original): declare it void* (fn_00e564c0, fn_00e5b7cc).
  - Lifter bugs found (both give code with other semantics, not just other
    registers):
    - a do-while latch that compares the counter before stepping it
      (`cmpwi r31,11; addi r31,r31,1; bne`) is lifted as a test of the
      stepped value: the loop runs once less (fn_00412aa4,
      fn_003343e4: `for (i = 4; i < 12; i++)` matches);
    - `rldicl rD,rS,1,63` of a 64-bit value is lifted as `(u32)(x) >> 31`
      (bit 31, not 63; fn_0083d880).
  - Not solved: the 68-byte fn_000fde80 callers where only the clrldi of
    the first argument is missing (fn_0014383c; about 100): no type of
    the member, the parameter, the callee or a local, and no statement
    order, gives the clrldi while the store to the local stays first.
    120-byte functions whose prologue saves r28 before r0 (fn_00de7040,
    fn_00d8d100, ...; member function form, locals, throw() tried).
    fn_00bce53c, fn_000e81c8-like add/or operand orders where swapping the
    source operands changes nothing (GCC canonicalizes; the pseudo order
    decides).
  - More `permute.py` forms, each found from a hand match:
    - `bool_fields` / `bool_bytes`: u8 members (or `((u8*)p)[n]` bytes)
      only ever set to 0 or 1 declared bool. GCC schedules a bool store
      differently: the original restores saved registers before it, where
      a u8 store keeps them for the epilogue (fn_009259e0 and nine like
      it, fn_0090da0c);
    - `shared_returns`: a top-level `if (c) return R;` whose R is also the
      last return becomes `if (!c) { rest } return R;`: the original
      reaches its one `return R` from both places (fn_00064c10);
    - `unsigned_counts`, `wide_signs`, `multiplied_offsets`,
      `record_pointers` (the hand-match shapes above). `record_pointers`
      now also works inside any cast (`(void*)(...)`, fn_0045c824), and
      its struct is named after the function: two functions of one file
      with the same record size redefined a shared `rec_56`, the whole
      file failed to compile, and every function in it was lost;
    - `float_returns`: a void function ending in a call to a void callee
      returns the call's result as float, double or long long. The
      original restores the link register before popping the frame
      (`mtlr; addi r1`, ours `addi r1; mtlr`) when f1 or r3 passes
      through as the result (fn_00b56a18 returns a float getter's value);
    - `fma_swaps`: `Z + X * Y` for the lifter's `X * Y + Z`. GCC loads the
      operands in source order (fn_0049d298);
    - `member_arrays` (129 matches in one cycle): a member of a record in
      an array inside an object, lifted as
      `FIELD(T, (int)(B) + (int)(S + C), D)` with S a scaled index, written
      as a subscript of a member array at C + D,
      `((marr*)(B))->arr[i].v`. GCC then computes the int index together
      with the high part of the offset, sign-extends it and adds the base
      as a 64-bit address (`addi; extsw; add`, the low four bits of the
      offset left as the displacement: 252 = 240 + 12), where integer
      arithmetic gives `add; clrldi` (fn_000737dc, fn_0056febc,
      fn_0057064c, fn_004c6ec0). `tools/deltas.py` group "ours extra
      rldicl, lacks addi,extsw" (228 near-misses) is mostly this;
      a later cycle (110 more) also takes a `(char*)` base, a bare
      member path (`a0->f_8.f_4`) and an `aN` parameter base, retyping
      that parameter from `int` to `void*` (fn_007e537c, fn_000c4b8c);
    - `magic_divides`: the high word of a multiply by a reciprocal,
      `((unsigned long long)(u32)((u32)(X) >> s) * M) >> 32`, written as
      the division it came from (the divisor is derived and checked on
      sample values): lifted as a 64-bit multiply GCC emits `mulld` where
      the original has `mulhwu` (fn_001bc3a8, a pointer difference / 56);
    - `builtin_calls` (lift.py) parses call arguments with balanced
      parentheses: a regular expression stopped at two levels and missed
      `memset((void*)(((int)(a0) + 65536) + -26384), 0, 128)`
      (fn_007564f4 and four like it);
    - `lift.py`, 2026-12-13 (23,158 -> 23,195 with the hand matches
      below): a do-loop test that compares the counter before its step
      gets the constant moved by the step (fn_00412aa4); the top bit of a
      u64 is `(u32)(v >> 63)` and bits of a u64 below bit 32 are the low
      word shifted (fn_003343e4, fn_00336450); a parameter past the
      eighth is read from the caller's parameter area above the frame
      (`lwz r3,116(r1)` in a leaf is `a8`, not a local, and is not the
      result just because it lands in r3: fn_00b78d00, fn_00b78c74,
      fn_00021498);
    - `typed_results` (241 matches in one cycle): a callee whose result
      is only used as the object of virtual calls declared to return that
      class (`struct unk_..._vc0* fn_002e4124(u32);`) instead of `void*`
      cast at the call. With the cast GCC zero-extends the object pointer
      later and sets up the arguments in another order (`clrldi r3` after
      `clrldi r5`, fn_00317a44 and a family of about 50 in 0031xxxx and
      0032xxxx);
    - `u32_objects` (156): an object parameter declared `u32` and cast
      at each use (`((unk_..._a0*)(a0))->vf0()`): the original
      zero-extends it on entry (`clrldi r3,r3,32` before the call through
      it, fn_00f45ad8; delta group "ours lacks rldicl"). The same idea
      on members (a u32 member used as an object declared a class
      pointer) and on virtual results matched nothing;
    - `u32_voids` (14): the same for `void*` parameters;
    - `element_addresses` (10): an element address of a member array,
      base + scaled index + constant, written as `&((arr*)(a0))->e[i]`,
      with the index parameter `u32` and the base `void*` (field reads
      off the base then `(char*)(a0) + K`): a bounds-checked element of
      48 bytes, `if (a1 < a0->n) return &a0->e[a1];` (fn_00212c78);
    - `pointer_params` (8): a callee called twice whose parameter gets an
      int parameter in one call and a pointer parameter in the other
      declared `void*`, with the int parameters passed only there
      (fn_000769b4 lookups, fn_004a4800);
    - `abs_selects`: GCC's branch-free select
      `((u32)((int)(-abs(E)) >> 31) & M) + C` written as
      `E == 0 ? C : C + M` (fn_006ab668).
  - Further hand-match shapes:
    - a buffer writer: `u32 v = a1; if (p2) { *a0++ = p2; v = a1 | 1; }
      *a0++ = v; return a0;` where the lifter wrote `&a0->f_4`
      (fn_00b8fccc);
    - a bool returned as u32: `xori; clrlwi 24; clrldi 56` (fn_00b8b6c8);
    - pool push `a0->n++; r = a0->e + a0->n - 1;`: the array base plus
      the count, then minus one (fn_0003dee8);
    - nested table lookup through a sub-object pointer, record size 88
      (fn_003206b0).
    - a count of nonzero bytes as `if (x) n++;` three times: the first
      test becomes 64-bit `neg; rldicl 1,63`, the sum of
      `(u32)-(int)x >> 31` the lifter writes does not (fn_003c9b90);
    - a bounds-checked subscript `if (a1 < 16) return &a0->e[a1];` of a
      fixed-size member array: the add's operands come out as
      `add r3,r0,r4`; `a0 + (a1 << 4)` gives `add r3,r4,r0`
      (fn_0019ef48, fn_0019ef68);
    - a `u16` index parameter: no zero extension on entry (the caller's
      job), and the multiply's operands in the original order
      (fn_003e4454);
    - a 64-bit sign bit `(u64)(x - 1) >> 63` (fn_004240e8) and a `u64`
      return where the lifter's u32 added `clrldi 32` (fn_0038abbc);
    - two lookups through `fn_000769b4` (a string table) in one function:
      the lifter declares the callee with the first call's types, so a
      pointer parameter passed in the second call gets `extsw`; the
      callee's parameter and both caller parameters are `void*`
      (fn_0048699c and six like it);
    - a `long long` parameter passed on to two virtual calls: `mr` where
      int gives `extsw` (fn_0039efa8, fn_0039aea0, fn_00393eb8);
    - a loop over six 48-byte records written as `a0->e[i].f_4` with a
      fixed array, where the lifter's byte offset swaps an add
      (fn_00064cb4); a counting loop with two nested ifs and the early
      returns split (`if (a0 == 0) return 3; a0->f_0 = 0; if (a1 == 0)
      return 3;`) to drop the `bdnz+` hint (fn_00a2e57c);
    - `memset` as a builtin by an asm label when the lifter missed it
      (`void* memset(void*, int, unsigned int) __asm__("fn_00bc2f30");`,
      fn_003f3448).
  - Not solved: fn_00c90e98 (aligned malloc: the store before the
    restore of r29 stays after it whatever the store's type, volatile
    included); fn_0046baf8 (the second `return 0` path: the original
    duplicates the success return instead of jumping back; or/early
    return/result variable tried); fn_00e79fcc and fn_00e73fb0 (two
    argument `mr`s in the other order); fn_00b8ba30 (r9 against r11);
    fn_002a3c1c (mtlr order with a u8 result: the float_returns idea
    does not apply).
    The fn_0036941c family (about ten 00368xxx/00369xxx functions: the
    second call's zero-extended argument is set up before the load of
    its first; int, u32, u64 and hoisted forms tried), fn_00a6d4b0 (li r5
    before mr r3 in one of three like calls), fn_00a622e4 (clrldi on the
    call argument but not the store base), fn_00b9c668, fn_002ceff0 and
    fn_00140cfc (compare and add operand orders GCC canonicalizes).
    The serializer family (about 60: fn_00a71a94 x27 of 128 bytes,
    fn_00a738f4, fn_00a753ec, fn_00a487bc; calls into fn_00a41278 /
    fn_00a4163c): in a three-argument call the original zero-extends the
    address argument (`clrldi r4`) before `mr r3`; ours after. Tried:
    u32/u8*/void* callee parameters, a typed or void* stream, array
    members, the address in a local, u32 arithmetic. Also not solved:
    constructors whose base vtable store survives through a
    zero-extended `this` (delta groups "lacks lwz x2, rldicl, stw x2"
    and "lacks lwz, rldicl, stw", 126, fn_00f45ac0, fn_00e50f88): every
    C++ and helper form tried lets GCC drop the dead store.
    Also tried without success: fn_00b37bcc (all 120 orders of the last
    five stores), fn_006accb4 (vector store address form), fn_00f982f0
    (float constant scheduling), fn_00430294 (register allocation),
    fn_002db030 (GCC reassociates the adds), fn_008f90e8 (only prologue
    scheduling left with six arguments; an 88-byte family),
    fn_0055e964 (`rlwinm 24,27` kept where GCC narrows to `0,27`; int,
    u8, u32 and nibble bitfield forms tried), fn_005526b4 and
    fn_005aa798 (the `clrldi`/`mr` of the saved argument scheduled
    before the first call in the original, after it in ours).
- Why functions do not lift (2026-12-13, 10,183 unmatched functions
  within the size limit): jump into a loop body 1,803; branch out of a
  loop body 988; vtable internals used as a value 854; spill 762;
  unknown opcode 668; stack load 545 (mostly 64-bit locals, not
  parameters); too much duplicated code 443; register read before set
  430; loop test with side effects 357.
- Lifter research, 2026-12-11 (19,823 -> 20,493, nothing lost). Found with
  `tools/deltas.py` (near-misses grouped by instruction difference) and
  solved one example each with `tools/lift_try.py`:
  - `lift.py`: a register the caller last read in a compare is not an extra
    call argument (r4 = 65535; cmpw r9,r4 before a call to a function that
    reads no arguments). One 168-byte shape had 572 copies with this.
  - `permute.py` variants: an early return `if (c) { A; return; } B` as
    `if (!(c)) { B } else { A }` (`tail_flips`); globals defined in the file
    instead of `extern` (`defined_globals`: the original reaches members
    from one TOC slot plus offsets, section anchors); pointer parameters
    taken as `int` and cast on entry (`int_params`: the original has
    `clrldi rN,rN,32` first); adjacent ifs with identical bodies merged into
    one `if (a || b)` (`merge_ors`).
  - `check.py`: each compile run has its own job list, so `try.py` can run
    beside a pipeline (a shared `build/jobs.txt` once broke a run).
- Research round 2, 2026-12-12 (20,493 -> 20,567; 78 gained, 4 lost, the
  4 fixed in the next run, 20,567 -> 20,573 with nothing lost):
  - `lift.py`: an incoming parameter the caller leaves untouched is passed
    on (`f(a0, a1, a3)` sets r5 but not r4): the argument list now bridges
    a gap of at most two such registers when the register after it holds a
    parameter or a constant (not an address base: a copy of a value already
    passed lower down, the 4 losses at 0x8df7bc).
  - `permute.py`: functions over 48 instructions get the structural forms
    too (`int_params`, `merge_ors`, `tail_flips`, defined globals) and the
    fuzzy gate for them is 5% instead of 20% (a layout difference keeps the
    score low even when one change fixes it). 272,799 variants of 14,679
    near-misses.
  - Looked at, not solved: repeated stores of vtable pointers to one field
    (282 near-misses, inlined destructor chains: GCC drops the earlier
    stores from C, `volatile` keeps them with other registers, a real class
    hierarchy does not reproduce them); index arithmetic done in 64 bits
    (133, `lwz r9,0(r11); add r9,r9,r3` with `extsw` before: no cast tried
    reproduces it); a constant shared by stores of different widths (register
    choice); loops written `do ... while (i++ != N)`.
- Lead, not yet in the tools (prototype tested only with `lift_try.py`):
  members past 32 KB. `lift.py` lifts `addis rD,rA,1` on an object pointer
  as integer arithmetic (`(int)(a0) + 65536`), so every member there becomes
  a `FIELD` cast and GCC schedules and aliases differently. Giving the
  `addis` result `v.flat = (base, d << 16)` (an `addr` Value; `field()`
  already resolves `flat`) and folding `flat` into the base at the start of
  the `addi` case turns them into real members (`&a0->f_d5d4`,
  `a0->f_16570`): `fn_00010848` goes 20% -> 32%. A hand model with a struct
  of real typed members, sub-objects as nested structs written through an
  inline method (`t1.clear()`), reaches 61%, the same as a constructor or a
  plain method, while a `T3*` cast of the same address stays at 21%:
  GCC needs real nested members. 450 near-misses contain such an `addis`.
  Next steps: apply the `flat` change, measure, then emit nested struct
  types for member addresses used as a base.
- Research round 3, 2026-12-12 (20,573 -> 20,975, nothing lost; the
  full cycle after it, with the permuter's new variants and `throw()`,
  added 8: 20,983. That cycle took 44 minutes):
  - Permuted files lost functions the permuter had matched alone: each
    function defines its own copy of a global, and in a shared file the
    copies (and objects on other TOC slots) move each other off the anchor
    offsets the code uses. 98 committed `src/perm` files: 114 of 410
    functions matched; rebuilt with one TOC slot per file and one merged
    object per slot, 410 of 410. `permute.py` now groups that way.
  - Members past 32 KB and embedded sub-objects: see the `flat` lead above,
    now in `lift.py`, with stores through a member's address written
    indexed (`((u32*)(&p->f_x))[2]`), not `FIELD` (char* arithmetic changes
    GCC's alias analysis and with it store order).
  - A store to a field another live value still reads made the lifter read
    the new value (`x = p->f - 40; p->f = x; g(p->f - 40)`): such values are
    now re-read from the field or held in a variable first.
  - Exception specifications: a landing pad that calls
    `__cxa_call_unexpected` (0xbbdc78, stubs 0xbc33a0 and 0x1056914) means
    the function was declared `throw()`; the lifter adds it.
  - 3,539 unmatched functions have an exception cleanup path (only 20 such
    functions match). Shapes matched by hand: a constructor with a base
    that has a destructor (`fn_000461ec`: member addresses taken into
    pointers first, the final call to a function of the same file so that
    it is a sibcall); a destructor `X::~X() {}` with a member that has a
    destructor (`fn_00046184`). Only 4 functions are plain destructors
    without a vtable; most cleanup functions store vtable pointers, which
    is `classgen.py`'s domain (its 465 near-misses are the lever).
  - Still open: the destructor shape that loads the vtable into r11 before
    the prologue (USA notes; about half of classgen's sampled near-misses,
    `fn_00bddf78`): also tried -fno-exceptions, -fno-unwind-tables,
    -fno-asynchronous-unwind-tables, -fno-rtti, -mcpu/-mtune=cell, -fpic,
    -fno-section-anchors, -fno-common, COMDAT vtables (all virtuals
    inline), inlined base constructors. The same r11 choice blocks
    constructors (`fn_006136c0`: `b = 0` on the second bitfield of a word
    matches everything else), so it is one unknown behind many of
    classgen's near-misses. GCC's allocation order here is about r0, r9,
    r11: r11 means r0 and r9 were both unavailable in the original. In the
    destructor r0 was excluded (the value was once an address base?), in
    the constructor r9 was taken (a copy of this deleted after allocation?).
  - A run of byte zero-stores starting with `stbu` is an inlined
    `__builtin_memset(&member, 0, n)` on a byte-aligned member
    (`fn_002215d4` matches that way); only 6 functions have it.
- Destructors, 2026-12-12 (`classgen.py`): a lifted function that stores a
  vtable, runs a body, then calls what its landing pad calls is a
  destructor whose base class has that destructor. Shapes that match:
  - `X::~X() { body }` with `struct X : B { virtual ~X(); }` and
    `struct B { ~B(); }`; compared as D2, or as D0 (the deleting form)
    when one more call on the object follows (operator delete). A size
    argument to that call is the class's own `operator delete(void*,
    unsigned)` and the class then has that size (`fn_000d5cf8`).
  - Vtable stores between the body and the base call are base classes
    with inline destructors: `struct B1 : B { virtual ~B1() {} }`, one per
    store.
  - Some originals copy `this` early (`mr r9,r3` before `mflr`) and pass a
    zero-extended copy (`clrldi`) to every call: GCC does that when the
    pointer came from an integer. Written as the destructor inlined into
    `void fn_<addr>(unsigned p) { ((X*)p)->X::~X(); }`, they match
    (`fn_0014d854`). GCC also extends `this` for calls whenever the
    function computes a member address from it.
  - Members also written through their address (`((u32*)(&this->f_38))[0]`)
    are reached through a pointer taken first, as a member object's inline
    method would (`fn_000d5cf8`).
  - Vtable stores with no out-of-line base after them (or a function that
    only stores vtables, 2-4 of them): the last store is a root class with
    an inline virtual destructor, and between it and the next class sit
    one or more classes with implicit destructors. GCC deletes their
    stores (the following store goes through the same register), and their
    number changes the register allocation: `fn_00c1af44` needs four.
    These are the Havok classes under `hkBaseObject` (hkReferencedObject
    and its subclasses) and the game's `IGDDSerialize` family
    (`fn_00c2202c`: CGDDCharaStatusEnemy -> CGDDCharaStatusBtlUnit ->
    IGDDSerialize). The vtables' RTTI names (`build/vtables.json`) say which
    classes they are.
  - Calls to `stub_*` placeholders must be able to throw: GCC gives a call
    to a static function that cannot throw no landing pad. Destructor files
    define the stubs non-static with a call to an undefined function.
  - Member objects with destructors: calls on `&this->f_N` after the body,
    last declared first (`fn_0004b3a4`, with the hoisted member pointer).
  - Functions without a landing pad too (nothing in the body can throw):
    a trailing call on the object is tried as the base destructor and as
    operator delete.
  - Constructors get the same root chain (`with_root`: a root class with an
    inline constructor and 0-4 implicit levels): the vtable in r11 instead
    of r9 (`fn_006136c0`, two levels) was this.
  - A destructor whose whole body works on one member (every use is
    `&this->f_N`) is also tried as that member's inline destructor, with
    calls whose first argument is not the object as member functions on
    it (`member_destructor`): the Havok `hkArray` members, e.g.
    `fn_00de2708`.
  - GCC schedules a call of an `int` function differently from a `void`
    one even when the result is never read. The lifter keeps results a
    merge needs though nothing reads them (`t0 = fn(...)`, `t0` unused);
    `lift.unread_results` drops them and declares the callee void. The
    permuter tries that form (with its own callee declarations, a few
    orders), and classgen runs its destructor forms on it: 10 permuter
    matches.
  - Not solved: `fn_00ae9428` (88%, D2 over an inline root with one
    implicit level, a local call then a call on `&this->f_10`): only the
    vtable store is scheduled before `mr r31,r3` instead of after it; a
    member object with an out-of-line destructor adds landing pads, a
    method call changes nothing, the inline wrapper is worse.
  - Constructors storing two vtables: the first store and the stores
    before the second are an inline base constructor taking the same
    parameters (`base_constructor`); stores of 0 among them may belong at
    the end of the body instead (the scheduler moved them up,
    `fn_004ca9c0`). Only 2 matches: most of that delta group (48, "lacks
    lwz,stw") has calls too.
  - Not solved: 38 Havok deleting destructors of 80 bytes (`fn_00f75f00`,
    `fn_00c99f60`, ...): vtable stores of X and hkReferencedObject, then the
    class allocator's inline `operator delete(p)` =
    `heap->bufFree(p, ((hkReferencedObject*)p)->m_memSizeAndFlags, N)`
    with the heap from a TLS pointer (a member function call). Everything
    matches but the TLS address register (r11 for r9) with
    `struct BO { virtual ~BO() {} }; struct RO : BO {...}`; without BO the
    register is right but the size load moves above the stores (70%).
    Tried: delete in X or RO, getInstance() inline, void*/unsigned TLS,
    implicit levels (dead stores stay: 88 bytes), may_alias size, -O3,
    -fno-strict-aliasing, -fno-schedule-insns.
  - This-adjusting thunks (`addi r4,r4,-N; b f`, GCC's thunks for virtual
    functions returning a struct, emitted just before the function): the
    lifter gives them `long long` parameters (`lift.thunk_types`); with
    `int` GCC sign-extends the adjusted argument. 37 matches.
  - `fn_0007bb54` ("extra extsw") is two void calls without arguments
    (`f(); g();`) where the lifter passes the first call's result to the
    second: `lift.passed_results`, a permuter form (1 match of 14).
  - Not solved: `fn_002d66b0` (78%), a constructor over two inline bases
    (`R() : f4(0)`, `B`) with a zeroing loop (`u32* p = arr; ... *p++ =
    0`): only the registers of the two base vtables are swapped (r10/r8);
    hidden levels anywhere and other owners of f4 do not fix it.
  - Inlined member functions of sub-objects: a run of statements that
    starts with a call on the object or on one member (`&a0->f_N`) and
    goes on using that base becomes a static inline helper taking the
    pointer as another (opaque) type and casting it back
    (`permute.inline_helpers`). The helper's parameter is a new pseudo
    register; a plain local copy or a helper of the same type is
    propagated away. `fn_005be580` (`memset(this, -1, sizeof *this);
    n = 0;` on two members): 37 matches.
  - Not solved: delta group "extra clrldi, lacks mr" (39, `fn_0102819c`):
    `u16 v = *(*pp)++;` through a pointer loaded from memory; the original
    uses the loaded pointer as is, ours zero-extends it (`clrldi`) with
    every type tried (u32, u16*, u16** locals, post-increment). The
    inverse of the `fn_00143890` family. Also `li r3,-1` is placed
    differently.
  - Not solved: Havok deleting destructors with three vtable stores
    (`fn_00bdcb78`, delta group "extra mr, lacks lwz x2, stw x2", 37):
    the root's store survives because it goes through the zero-extended
    `p` of `operator delete`; related to the 80-byte family above.
  - Wider permuter search, affordable since tried variants are skipped:
    functions up to 96 instructions get every form (48 before), up to 720
    orders (every order of a run of 6), 150 other forms with 24 orders
    each. It works in chunks of 400 functions (all variants at once took
    9 GB). First run 39 minutes, 1,288,889 new variants, 158 matches;
    later runs only compile what the lifter changed. Then up to 200
    instructions: 862,000 more variants (50 minutes), only 7 matches;
    larger functions rarely differ by statement order alone.
  - Pairs of whole-function transforms (`permute.composites`: void, struct
    return, int parameters, merged ifs, flipped tail, memset, pointer
    tests, inline helpers, flips, swaps, one after the other): 65 matches.
  - Calls with fewer trailing arguments (`lift.fewer_args`, a permuter
    form): the arity finder counts a register the callee reads, but the
    value may be a leftover (`fn_0041c0dc`). 75 direct matches when
    measured alone; the full cycle gained 57.
  - Destructors of several Havok array members (`classgen.member_destructor`
    with more than one member, the free call declared throw()): fn_00e9e810,
    fn_00ddaae0. Callees' unsigned parameters declared int
    (`lift.int_args`, fn_00f47280 sign-extends a size). Global reads moved
    before the first test (`permute.hoist_loads`, fn_007e6290). File-static
    record arrays (`permute.static_arrays`): a global read only as
    `g[i].field` defined static after a static padding object that a small
    function references first, so GCC places it at the original's offset
    from the section anchor and adds the field offset to the scaled index
    (fn_0003565c). Together: 15.
  - Parameters only passed on to calls declared long long, with the
    callees' parameters (`lift.wide_params`, fn_009bf968: mr where ours
    has extsw); switched-on parameters declared u8/u16
    (`permute.switch_types`, fn_005a2b88: the jump table index is masked
    to a byte). 49 with the first hand-written files.
  - `src/game/` started: fn_0002f1c0 (counting nonzero fields with
    `if (x != 0) n++`), and the CETRender_3 destructors (fn_00c4e528,
    fn_00c4e5ac: a member array of 512 records destroyed in reverse). The
    original's same-file callees are stand-ins named `stub_...`; check.py
    now also skips classes named `stub_...` (an out-of-line element
    destructor is needed for the loop's compare order).
  - Whole-function forms added to the permuter (+147 in one cycle):
    `store_flags` (GCC's sign-bit forms written as comparisons:
    `(u32)(x + -1) >> 31` is `x == 0`, `(u32)(-(x)) >> 31` is `x != 0`;
    77 direct), `return_types` (u8/u16 returns as u32/int, int and u32
    swapped; fn_003f9e74), `branch_returns` (a returned variable set in
    each branch becomes a return in each branch, recursively;
    fn_00a0a3ac), `lift.wide_returns` (an int result from a call returned
    as long long with the callee; fn_0001cff8), and in the lifter an
    unsigned-to-float conversion of a pointer value is `(float)(u32)`.
  - `permute.indexed_loops` (+5): a pointer stepped through
    a counted loop becomes a member array of records indexed by the
    counter; only a declared array member gives GCC's strength reduction
    (a cast pointer or untyped `base + i*S` does not). 5 of 105 candidates
    match; nested loops are not handled yet. `permute.pointer_loops`
    (+4): a do-while up to an end address becomes a typed record
    pointer over a declared array, `for (p = a->r; p != a->r + N; p++)`
    (fn_0003dca4; 4 of 31 candidates).
  - `permute.wide_ops` (+9): a 64-bit field combined with a constant is
    not cut to 32 bits first (`(u64)((u32)(x) | K)` as `(u64)((x) | K)`;
    the original does ld; oris; std, fn_000fcd2c).
  - `lift.wide_tests` (+44 with xor_compares): a call result tested
    against zero through a block-scope `long long` declaration of the same
    callee (`long long wide_X(void*) __asm__("fn_X");`): the original
    tests the whole register (cmpdi r3,0 on cr0) where another call of the
    same callee in the function is tested as int (fn_00a0b1bc).
    `permute.xor_compares`: GCC's xoris/cmpwi pair written as the 32-bit
    constant it compares with (fn_0059ad84; the low half is sign-extended,
    so the constant is (H << 16) ^ L).
  - `lift.builtin_calls` and `lift.wide_passes` (+36 together): calls of the statically linked C library
    (TOC-switching trampolines at 0xbc0000-0xbd0000; 0xbc2f30 is memset,
    0xbc2fc0 strcmp) called by the builtin's name through a block-scope
    asm-labelled declaration (`void* memset(void*, int, unsigned int)
    __asm__("fn_00bc2f30");`). GCC then sets up the arguments in the
    original's order (li r5 before mr r3, fn_001d12bc): 31 direct matches
    of the argument-order family. `lift.wide_passes`: an int call result
    passed only to other calls, declared long long with the callee's return
    and the receiving parameters (mr, not extsw; fn_006ae968; 5 direct).
  - Installed together (+5, 0 lost):
    - lift.py `store()`: a comparison already made (in `self.cr`) that read
      the field being stored is held in a variable first, as register
      values already were. Without this, lwz; stw; cmpwi lifts as a read
      after the store and GCC folds the test away (fn_000186ec). This is a
      lifter change, so check by address that nothing is lost.
    - permute.py `record_indexes`: fields reached through
      `(char*)a0 + (int)(i*S + OFF)`, the stride written as GCC's shifts
      (`i<<3 + i<<6` = 72, differences, multiplies), become a member array
      of records `a0->r_<low>[i].f_<rel>`. fn_000186ec reaches 85.7% by
      hand with it plus the lifter fix; only store order is left for the
      permuter. Hundreds of lifted lines have index shapes, but only 24
      near-misses had the shapes it parsed at first (3 direct matches).
      Single-term indexes without the `(int)` wrapper and field indexes
      (`a1->f_4`) gave +12 more. Still open: u8 indexes, 2D tables like
      `a0->t[a1][(u8)a2]`, indexes already scaled in a variable (1,102
      field reads) and `(X + -N) << S` indexes.
    - permute.py `indexed_offsets`: `(char*)a0 + (i << S)` as
      `&a0->r_0[i]` (add-operand order, fn_0003dde0; 1 direct).
  - +22 in one cycle from three forms. `lift.short_args`: an argument
    sign-extended from short or signed char ((int)((int)(short)(x)))
    passed as that type, with the callee's parameter declared so (extsh,
    fn_00043250; 6 direct). `permute.expect_tests`: a zero test marked
    unlikely, `if (__builtin_expect((int)(x) == 0, 0) == 0)`, which gives
    GCC's static hint (beq-, fn_00a43dfc; 11 direct). It is tried only
    when the original has a hinted branch (`hinted()`: BO 6, 7, 14 or 15),
    which cuts it from 25,000 variants to 1,900. Marking it likely (beq+)
    found nothing more. record_indexes also takes `x - N` indexes and u8
    indexes masked after the shift.
  - Functions the lifter rejects (13,202 never reach the checker; counts
    from build/urtest/fails.py, which records lift.WHY per function):
    jump into a loop body 2,201; branch out of a loop body 1,544; op N/N
    979 and opcode N 897 (opcode 30 in 629: rldicr 458 and rldimi 372 of
    them; mftb 218; sc 211; tw 140; mulhwu 102; addze 100); vtable
    internals as values 827; spill 782; stack load 611; too much
    duplicated code 559; register read before set 430; indirect branch
    426.
  - Lifter: instructions it used to reject (+47 in one cycle, 0 lost).
    `mulhwu` by a constant then a right shift is unsigned `x / d`, where d
    must give back the same magic number from GCC's choose_multiplier
    (`udivisor()`; fn_00333ae8 is `a0 / 1000000`): 56 of 102 functions
    now lift. `srawi` then `addze` is signed `x / 2^n`: 49 of 100. The
    SDK's `__mftb()` block (mftb; cmpwi cr7; beq- back) becomes its asm
    statement into a u64 (`mftb_blocks()`): 34 of 218. `sc` becomes the
    SDK syscall macro's asm (number in r11, register variables for r3 and
    the argument registers holding values, the SDK's clobber list, result
    r3 as u64); the LR save around it comes from the "lr" clobber: 123 of
    211 lift and 21 match directly.
  - `rldicr rX,rY,2,61` (sldi) then lwzx is `g[i]` with a narrow index
    parameter (s16, short, u16, u8 or signed char: already extended, so
    GCC shifts the whole register; fn_0022ebf4 matches as
    `u32 fn(s16 a0) { return g_0022ebf4_0[a0]; }` with
    `extern u32 g_0022ebf4_0[];`). An int or long long index, or a cast
    pointer `((u32*)g)[i]`, gives rlwinm + extsw instead: only an array
    reference keeps the 64-bit index. The lifter would have to declare
    such globals as arrays.
  - fn_00017a58 (15% lifted; 86.7% by hand, build/try/gp2.cpp): copies 8
    12-byte records from a1 into 16-byte records at a0+0xc4, counting in
    a0->f_144 and returning the pointer after the last one written. The
    original keeps the addresses as integers converted at each use
    (clrldi before every store, `u32 p = (u32)a0 + 196; p += 16`), and the
    store order is a, b, z = 0, c. Left: the original returns p (and a0
    when a2 <= 0) without the final clrldi; void, int, u32 and long long
    returns, and long long addresses, didn't give that.
  - fn_0007c388 / fn_0007c62c (18% lifted): a hand-written string length
    (`while (*p) p++; n = p - s;`) rounded up to a multiple of a1. The
    null test has to stay `(int)(a0) != (int)(0)` for cmpwi. Natural loops
    reach the original's loop exactly (lbzu loop, build/try/gn8.cpp), but
    the empty-string path (li r9,0 before the test) and `a1 + n` operand
    order did not come out; 16.7% best in full.
  - Stepped pointers in loops: of 535 do-while loops with one, most are
    string scans or run to an end address; only 3 count to a constant.
    418 are counted for loops (99 handled by indexed_loops).
  - Run one pipeline at a time, in one shell: a backgrounded chain that
    seemed to have died started a second cycle, and check.py then failed on
    a source file the other run had just deleted.
  - Not solved, argument order (about 200 near-misses: delta pairs
    mr/clrldi, mr/addi, two clrldi, lwz/clrldi): the original sets up a
    later argument register before an earlier one (fn_00375ac0,
    fn_000645dc, fn_0036941c). Tried: parameter and callee types (u32,
    int, unsigned long long), the call as a member function, an inline
    helper, non-static stubs. None changes the order.
  - Not solved: `fn_0018fa30` (group 1, missing clrldi): the base of the
    indexed vector stores is a zero-extended `this`; an `unsigned`
    parameter gives that, and loading the four vectors into temporaries
    first reaches 41%, but no order of loads and stores goes further.
  - The full cycle (`build/cycle.sh`, stage times in its log) takes 4
    minutes now that the permuter skips variants tried before (39 before).
  841 constructors and destructors match in `src/cls` (destructors in
  `*_dtor*.cpp`): 20,983 -> 21,166 -> 21,354 -> 21,718 -> 21,726 -> 21,743
  -> 21,745. Not done:
  destructors that inline member destructors (several smart-pointer
  members, `fn_000cc0b0`), a reference-counted release whose lifted body
  is wrong (`fn_00bf39ec` family), and the 163 functions whose
  landing pad only restores a base vtable (`fn_0009bc34`: an inline empty
  base destructor; ours differs only in two register choices).
- Pipeline speed, 2026-12-12. A cycle took 3.5-4 hours with the CPU half
  idle:
  - `check.py` compiles in the image `wkc2-cc:<hash of tools/ppu-gcc>`
    (built automatically from `ubuntu:14.04` plus the compiler): sources,
    headers and the job list go in as a tar on stdin, objects and logs
    come back as a tar on stdout, 20,000 sources per container. Before,
    every compile loaded the compiler, the headers and the source through
    Docker's Windows file sharing and wrote two files back: 80 files/s
    against 270 now, objects byte-identical.
  - `lift.py` and `permute.py` lift and build variants in a pool of one
    worker per CPU (lifting everything: 70 s -> 9 s, same output);
    `permute.py` also compares the compiled variants in the pool.
  - `permute_all.sh` begins with its own unpruned lift and ends with
    `lift_all.sh`: a `lift_all.sh` before it (as the cycle used to be
    written) was a wasted third of every cycle.
  - `check.compile_all` keeps a cache index (`build/obj/cache.json`: object
    -> hash of source text, flags, `include/` and the compiler) and compiles
    only sources whose hash changed; `lift_all.sh` rewrites every lifted file
    each round but few change. `port_usa.py` compiles through it and writes
    only changed work files; `classgen.py` keeps a manifest of its work
    files and rewrites only changed ones (opening a file costs about 1 ms on
    Windows, and it makes 18,000). Check 46 s -> 5 s, `port_usa.py`
    56 s -> 10 s, `classgen.py` 168 s -> 33 s; the classgen regeneration
    (`classgen`, `lift_all`, `port_usa`, check) 9.5 -> 3.5 minutes, same
    results.
  - `permute.py` compiles its variants from memory (`check.compile_texts`:
    sources in and objects out as tars, no files on the disk) and records
    every variant that did not match in `build/perm_tried.txt` (a hash of
    its text, the headers, the compiler and the flags); later runs skip
    those. 16 min 46 s -> 11 min 14 s the first time, then 4-8 s when the
    lifter output has not changed (only new variants are compiled). It used
    to leave its ~270,000 objects in `build/obj` (1.35 million files).
  Next groups to look at: `python tools/deltas.py` on a fresh unpruned
  check; the largest remaining one was 4,971 near-misses first differing at
  a register save (`std`), mostly address arithmetic GCC schedules
  differently (e.g. `fn_00010848`: members of a sub-object at 0x10000+).
- `tools/port_usa.py` (new): clones of the USA repository go in
  `build/usa-repo`. It renames every `fn_<USA address>` to `u_<USA address>`,
  compiles all USA sources in `build/usa/` (never `build/obj`, which
  check.py owns), and compares each function with every JP function of the
  same size not already matched. Run before the lifter, it found 6,221 USA
  functions equal to exactly one JP function and 13,315 equal to several;
  after the lifter 1,945 remain, after the permuter 52. A
  function equal to several JP functions (identical small ones) goes to the
  free candidate nearest the position predicted from the closest unique
  match by USA address: the bytes are the same either way. Rerun it after
  each pipeline run; it only adds what nothing else matched (its own earlier
  output does not count as matched: the 2026-12-11 version did count it,
  found nothing and emptied src/usa/; restore with git if that happens).
- Compiler proven: the rebuilt GCC matches the JP code byte for byte.
- `tools/common.py` binary facts are set (SHA-1, `.text`, `.opd`,
  `_Unwind_Resume`).
- Function list: `tools/find_functions.py` (new; the USA list came from the
  recompiler). Starts are the 51,905 `.opd` code addresses, 24 call targets
  without a descriptor (entry points inside hand-written assembly) and 3,232
  linker stubs; sizes run to the next start
  minus trailing nop padding (a nop after a call is kept). Cleanup tails
  never become starts, so `merge_pieces.py` finds nothing to merge.
- Units: 4,662 from `classes.py` + `make_units.py` (3,483 named after classes).

## First steps (2026-12-11, all done)

1. ~~**Executable.**~~ Done 2026-12-11: first the disc's v01.01, then
   **v01.15** (patches installed in order in RPCS3, then decrypted) in
   `orig/EBOOT.elf`; see `orig/README.md`.
2. ~~**Binary facts.**~~ Done 2026-12-11 with `python tools/elf_facts.py`
   (table below). The decrypted ELF has section headers but no section
   names and no `.comment` (not loaded, so not in the SELF); the script
   names `.text`/`.opd`/`.toc` from the entry descriptor.
3. ~~**Confirm the compiler.**~~ Done 2026-12-11. The data holds
   `4.1.1 (SDK310, $Rev: 3320 $)` 608 times, the USA release's compiler;
   the rebuilt one (rev 3364) matched 8,411 of 8,458 generated functions on
   the first check.
4. ~~**Function list.**~~ Done 2026-12-11 (`tools/find_functions.py --write`).
   In v01.15 `_Unwind_Resume` is `0xbaae64` (an unwinder frame saving every
   register, 3,963 callers passing the exception in r3), reached directly or
   through the stubs `0xbc80b0`/`0xbc3340`; `UNWIND_RESUME` is the set of all
   three and `classgen.py` tests membership. (In v01.01 it was `0xb06db4`.)
   In v01.01, `0xb19bc8`, called the same way
   from frameless tails, is `__cxa_call_unexpected` (it reads the exception
   header's handler fields).
5. ~~**Units.**~~ Done 2026-12-11.
6. ~~**Bulk matching.**~~ Done 2026-12-11: `gen_simple`, `lift_all`,
   `permute_all` (about 45 minutes), then `port_usa.py --write` again. Repeat
   that cycle after any lifter improvement.
7. ~~Port the hand-matched USA functions.~~ Done by `port_usa.py`
   (`src/usa/game/`; `CPostEffectManager.cpp` keeps its `-fno-ivopts`
   override in `config/flags.txt`).
8. **Real file names.** `tools/source_paths.py` lists the 95 source paths in
   the data and the functions that load them (74 are used): 5 game files
   (`src/system/movie/*.cpp`, `src/system/havok/HavokApp.cpp`), Level-5 mx
   engine, SGX sound and Havok files. Some files span two inferred units
   (`MovieAudio.cpp`: `auto_000e43d8` + `auto_000e4834`). Rename and merge
   those units in `config/units.txt` when no pipeline is running.
9. On Windows pass `python` to the shell pipelines (`sh tools/lift_all.sh
   python`): their default `python3` is the Microsoft Store stub there.
