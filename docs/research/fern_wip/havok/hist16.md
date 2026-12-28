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
- lvewx + vspltw of one stack word = GCC's own expansion of a vector literal with four equal variable floats: (V4){x, x, x, x} (temp slot highest). Not vec_lde.
- pointer IV kept as old/next pair ('mr p,next' at the latch): write p = &base[i + 1] in the for increment, p itself being the used pointer (00c82158 9 -> 0). A type test inside a loop as switch(k){case 2:} lays the body inline with bne. Local buffer from thread memory: 00fcca58 has LocalBuffer + setSize shapes (0/0 at first run).
- so.py ignores the nop after bl: a call without nop to a far address = callee emitted in the same file (linkonce member of another module's template); define a noinline stub_ADDR there (00c82158 = animation library at 00b6xxxx, -O3).
- -O3 (strict aliasing) keeps two block-local structs of different types in separate stack slots; the same type shares one (00c82158: one sample struct with void* members for vector and float tracks).
- only an alignment nop left (-O3): put (address mod 16)/4 nops minus the stubs' words before (00c82158).
- vector fill loops that reload the value from the stack each time: vec_ld(0,(const V4*)src) inside the loop (00e364e0; 8/12 left, scheduling only).
