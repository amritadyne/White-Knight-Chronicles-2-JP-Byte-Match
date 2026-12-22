# Moss's Havok helpers (job 12, 2026-12-22)

Run them from the repository root, after `mkdir -p build/try/hc`. Their
scratch output goes to build/try/hc.

- `fingen.py`: generators for Havok finishLoadedObject functions
  (`new (p) T(hkFinishLoadedObjectFlag)`). Import `H`, `gen` and
  `tryit`. The header is `hk_fin_head.cpp`; it has the throw()-less
  placement new.
- `dtgen.py`: generates the "release one member, then base vptr stores"
  destructors, with 0-3 intermediate levels (header `hk_dtor_head.cpp`).
  All its current candidates already match.
- `shape2.py <hexaddr,...>`: lists unmatched functions above 0xbd0000
  whose normalized code equals the seeds'. It uses `shape_scan.py`.
- `dctor_scan.py`: Havok constructors that store the refcount through
  the zero-extended `this`.
- `twin2.py`: masked-immediate twins of matched functions.
- `bits_gen.py`: the std::bitset test/set generator (header
  `hk_bits_head.cpp`).
- `hill.py <file.cpp> <fn> <iters> <flags...>`: hill-climbs statement
  order with single moves. It took 0xe73f0c from 65% to 87%.
- `hk_inst.sh <name>`: installs build/try/hc/<name>.cpp into src/game
  and adds the `// as` symbols and the Havok flags line.
- `sd.py`: a diff summary.
