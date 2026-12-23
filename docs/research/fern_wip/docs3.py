# docs3.py (in land): notes of landing 3
p='HANDOFF.md'; s=open(p).read()
if '**Open-source libraries' not in s:
    s=s.replace("Exhausted, don't repeat:","""4. **Open-source libraries: compile the real source.** Squirrel 2.2.3
   (`src/game/squirrel/`, `include/squirrel/README.md`) matched all but one of
   its functions within an afternoon. `tools/research/libmap.py` compiles a library
   and finds each function's address through the calls of those already exact.

Exhausted, don't repeat:""",1)
    s=s.replace("**Game code**\n","""**Libraries with public source**
- GCC 4.1.1's runtime (`libsupc++`, `unwind-dw2*.c`), 0xba7000-0xbc8000: a
  rough configuration already gives 47 exact functions. Its source is GPL
  (with the runtime exception), so **the maintainer has to decide** whether it
  may be in this MIT repository; nothing of it is committed.
- `dlmalloc` 2.8.3 (public domain; libffi ships it), 0xb9c4f0-0xba1074: Sony's
  build has asserts on, lwmutex locks and extra checking functions.
- Squirrel's last one: `SQCompiler::Compile` (00c5a19c, 2 words: bb-reorder
  copies the loop test's load).

**Game code**
- **Landing pads**: about 2,000 unmatched game functions end in code that
  calls `_Unwind_Resume` (0xbc80b0, 0xbc3340): they hold objects with
  destructors. `forms.py` writes such classes (`cleanup_objects`,
  `base_objects`, `member_objects`, `member_ctors`, `new_objects`,
  `handle_objects`: a `//base...` line in the code becomes a class in
  `lift.py`'s `file_text`). Not solved: 008cb380 (an unused saved register).
""",1)
    open(p,'w',newline='\n').write(s)
p='docs/handoff-history.md'; s=open(p).read()
if 'Squirrel 2.2.3' not in s:
    a=s.index('- **Fern (game code, 2026-12-22'); b=s.index('\n',s.index('  that follows more shapes.',a) if '  that follows more shapes.' in s[a:a+400] else a)+1
    s=s[:b]+'''  - **Squirrel 2.2.3 from its own source (+325 functions, 317 KB).** The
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
'''+s[b:]
    open(p,'w',newline='\n').write(s)
