# Fern: next (updated 29 Dec 21:45 UTC)

`havok/` = docs/research/fern_wip/havok on this branch; `$S` = the scratch folder. If the scratch folder is gone, copy `havok/*` into a new one and unpack `open_drafts.tar.xz` (hp/, keep/, best/) and `sw_drafts.tar.xz` (sw/, qout/, qsyms.txt) there.

1. **Land the finished functions** in qout/ (53; prep.py copies them with symbols and flags into a clean checkout of main, hist17.py writes the history entry). Check main first: they may be landed already.
2. **Near misses, scripts `sNN.py N`** (options in the file; numbers = wrong, moved lines): 00ff1914 (s49 4: f5/f6 and r10/r11 only; best version sw_old/), 00fd5f30 and 00fd6240 (s49 1, 2; kd-tree builders, then 00fe2840, 00fe2568 of the same pattern), 00d89618 (s49 3), 00e7b540 (s49 5), 00d7ddc0 (s48 1: 1/1), 00ef67e8 (s44 2: 0/4), 00e36f4c (s39 1: 2/6), 00cd83c8 (s39 6: 4/4), 00e7b2a8 (s39 9: 0/12), 00e37408 (s39 3: 2/12), 00e86520 (s46 2: 0/2), 00e5d1fc 0/4, 00f2dde8 0/12, 00fcdc58 4/6, 00caa71c 2/12; s38: 00c8df28 00c8e20c 00ddd1d8 00f295c0 00decd68 00c93958 00e79290 00dfd5e4.
3. **Undrafted small ones** (read, straightforward): 00c92df8 (stream writer, all calls), 00cdd130 (listed objects filtered through a pointer map), 00e0d440 (world add phantom), 00f59828, 00f493ec, 00f9e680 (B-spline). Then `opn.py 0xc80000 0x1016000 4000` without the names in hp/ and best/.
4. **00dbd918** hkpConvexListAgent::processCollision (0x98c), then its base 00db94c0. Reference: fnv_decomp hkpconvexlistagent_rtm_variant.cpp lines 405-940, credit it. Parts to reuse: hk3_00dbedf8 00dbef98 00dbf530 00dbf6ec 00dbff64 00dc0120 00dc0448 00dc0764 (motion, contact event), hk3_00dafa18, hk3_00de7c68.
5. Method that pays: a short hand draft from `v.sh ADDR` with 2-3 rounds of options (scalar functions with calls go fastest, about 10 an hour), then `WALK=1 swp.py` on what is within 10 lines. When only stores into a local struct are out of order, a random search over the assignment order.

Stay off 0xa2a31c-0xac0000, 0xae88ac-0xb8b000, 00b9e8e8 and 00c5a19c.
