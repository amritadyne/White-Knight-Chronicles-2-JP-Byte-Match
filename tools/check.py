"""Compile src/, compare every mapped function with the original EBOOT, and
write progress/report.json (objdiff report format, version 2).

    python tools/check.py            # compile, compare, report
    python tools/check.py -v         # also list every compared function
    python tools/check.py --compile-only   # CI: compile and check the symbol map only

A function matches when its compiled bytes equal the original's, except for
fields a linker fills in: the targets of calls and branches to other
functions (REL24/REL14) and 16-bit address/TOC offsets (ADDR16*, TOC16*).
A call the original makes through a TOC-switching stub keeps its TOC
restore (ld r2,40(r1)) where the object has the linker's placeholder nop.
What a match loads through the TOC (floats, strings, addresses) is compared
by tools/constants.py, and which functions it calls by tools/calls.py: a
difference is a `warning:`, and nothing lands with one.
"""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import JOBS
from calls import Calls, call_message
from constants import PLACEHOLDERS, Constants, message
from common import (BUILD, CFLAGS, COMPILER, ROOT, Object, Original, flags_finder, load_flags, load_functions,
                    load_symbols, load_units)

REL24 = {10}                                   # R_PPC64_REL24
REL14 = {11, 12, 13}                           # R_PPC64_REL14[_BRTAKEN|_BRNTAKEN]
HALF = {4, 5, 6, 47, 48, 49, 50, 69, 70, 71, 72}   # ADDR16_LO/HI/HA, TOC16, TOC16_LO/HI/HA, TPREL16*
HALF_DS = {56, 57, 63, 64, 95, 96}             # ADDR16_DS/LO_DS, TOC16_DS/LO_DS, TPREL16_DS/LO_DS
TLS_GOT = {87, 88}                             # GOT_TPREL16_DS/LO_DS: initial-exec load of the offset
TLS_MARK = 67                                  # R_PPC64_TLS: the add (or indexed access) using it
# The linker relaxes initial-exec TLS (an extern __thread) to local-exec:
# `lwz/ld rX,x@got@tprel(r2)` becomes `addis rX,r13,x@tprel@ha` and
# `add rY,rX,x@tls` (rB = r13) `addi rY,rX,x@tprel@l`; an indexed access
# `lwzx rY,rX,x@tls` becomes `lwz rY,x@tprel@l(rX)`. GCC keeps the GOT load
# in a callee-saved register across calls, as the original does with the
# addis, where a defined __thread variable's addis is recomputed each time.
TLS_XFORM = {23: 32, 151: 36, 87: 34, 215: 38, 279: 40, 343: 42, 407: 44,
             535: 48, 599: 50, 663: 52, 727: 54, 21: 58, 149: 62}
NOP, TOC_RESTORE = 0x60000000, 0xE8410028


def reloc_masks(obj, section, start, size):
    """{instruction offset within the function: (mask of fields to ignore, kind)}"""
    out = {}
    for offset, rtype, _ in obj.relocations.get(section, []):
        insn = (offset & ~3) - start
        if not 0 <= insn < size:
            continue
        if rtype in REL24:
            out[insn] = (0x03FFFFFC, 'call')
        elif rtype in REL14:
            out[insn] = (0x0000FFFC, 'branch')
        elif rtype in HALF:
            out[insn] = (0x0000FFFF, 'half')
        elif rtype in HALF_DS:
            out[insn] = (0x0000FFFC, 'half')
        elif rtype in TLS_GOT:
            out[insn] = (0x0000FFFF, 'tls_got')
        elif rtype == TLS_MARK:
            out[insn] = (0x0000FFFF, 'tls_use')
        else:
            out[insn] = (0xFFFFFFFF, f'type {rtype}')
    return out


def relax_tls(a, kind):
    """Our initial-exec TLS instruction as the linker relaxes it to
    local-exec (low 16 bits left 0: masked)."""
    rd, ra, rb = (a >> 21) & 31, (a >> 16) & 31, (a >> 11) & 31
    if kind == 'tls_got' and a >> 26 in (32, 58):            # lwz/ld rX,..(r2)
        return (15 << 26) | (rd << 21) | (13 << 16)
    if kind == 'tls_use' and a >> 26 == 31:
        xo = (a >> 1) & 0x3FF
        if xo == 266 and rb == 13:                              # add rY,rX,r13
            return (14 << 26) | (rd << 21) | (ra << 16)
        if xo in TLS_XFORM:
            return (TLS_XFORM[xo] << 26) | (rd << 21) | (ra << 16)
    return a


def compare(ours, orig, masks):
    """(fuzzy match percent, exact match) for one function. Exact also
    allows loop alignment padding (aligned_match) unless STRICT."""
    n_ours, n_orig = len(ours) // 4, len(orig) // 4
    same = 0
    for i in range(min(n_ours, n_orig)):
        a = int.from_bytes(ours[4 * i:4 * i + 4], 'big')
        b = int.from_bytes(orig[4 * i:4 * i + 4], 'big')
        mask, kind = masks.get(4 * i, (0, None))
        if kind in ('tls_got', 'tls_use'):
            a = relax_tls(a, kind)
        if (a & ~mask) == (b & ~mask):
            same += 1
        elif a == NOP and b == TOC_RESTORE and masks.get(4 * i - 4, (0, None))[1] == 'call':
            same += 1
    total = max(n_ours, n_orig)
    exact = same == total and n_ours == n_orig
    if not exact and not STRICT and abs(n_ours - n_orig) <= 3 * 8 and aligned_match(ours, orig, masks):
        return 100.0, True
    return (100.0 * same / total if total else 100.0), exact


# Loop alignment. GCC pads a loop head with nops to the alignment
# boundary (16 bytes: up to 3 nops), and the padding depends on where the
# function lies in its section, which the source does not decide: an
# object of ours places the function elsewhere than the original link
# did. aligned_match accepts nops present on one side only, at most 3 in a
# row, each run directly before a loop head (the target of a backward
# branch) on that side, every other instruction equal as in compare(), and
# branches inside the function equal when their targets correspond.
# python tools/check.py --strict (or WKC2_STRICT=1) turns it off.
STRICT = os.environ.get('WKC2_STRICT') == '1'


def _local_branch(w):
    """The displacement in words of a relative branch without link that
    stays in the function (b, bc), or None."""
    op = w >> 26
    if op == 18 and w & 3 == 0:
        d = w & 0x3FFFFFC
        return (d - 0x4000000 if d & 0x2000000 else d) // 4
    if op == 16 and w & 3 == 0:
        d = w & 0xFFFC
        return (d - 0x10000 if d & 0x8000 else d) // 4
    return None


def _pads(words, masks=None):
    """Indexes of nops that are loop alignment padding: runs of at most 3
    directly before the target of a backward branch."""
    heads = set()
    for i, w in enumerate(words):
        if masks is not None and 4 * i in masks:
            continue
        d = _local_branch(w)
        if d is not None and d <= 0 and 0 <= i + d < len(words):
            heads.add(i + d)
    out = set()
    for h in heads:
        run = []
        j = h - 1
        while j >= 0 and words[j] == NOP and len(run) < 3:
            run.append(j)
            j -= 1
        out.update(run)
    return out


def aligned_match(ours, orig, masks):
    a = [int.from_bytes(ours[i:i + 4], 'big') for i in range(0, len(ours) - 3, 4)]
    b = [int.from_bytes(orig[i:i + 4], 'big') for i in range(0, len(orig) - 3, 4)]
    pa, pb = _pads(a, masks), _pads(b)
    if not pa and not pb:
        return False
    # Pair the instructions, skipping padding on one side where the other
    # side's instruction differs.
    pairs, i, j = [], 0, 0
    while i < len(a) or j < len(b):
        if i < len(a) and j < len(b):
            x = a[i]
            mask, kind = masks.get(4 * i, (0, None))
            if kind in ('tls_got', 'tls_use'):
                x = relax_tls(x, kind)
            if (x & ~mask) == (b[j] & ~mask) or (_local_branch(x) is not None and _local_branch(b[j]) is not None
                                                 and x >> 26 == b[j] >> 26 and (x >> 16 if x >> 26 == 16 else 0) == (b[j] >> 16 if b[j] >> 26 == 16 else 0)
                                                 and i not in pa and j not in pb) \
                    or x == NOP and b[j] == TOC_RESTORE and masks.get(4 * i - 4, (0, None))[1] == 'call':
                pairs.append((i, j))
                i += 1
                j += 1
                continue
        if j < len(b) and j in pb and (i >= len(a) or a[i] != NOP):
            j += 1
        elif i < len(a) and i in pa and (j >= len(b) or b[j] != NOP):
            i += 1
        else:
            return False
    ia = {x: y for x, y in pairs}
    def where(m, k, n):                                  # a padding nop's place: the head after it
        while k < n and k not in m:
            k += 1
        return m.get(k, n if k == n else None)
    for x, y in pairs:
        da = _local_branch(a[x])
        if da is None or 4 * x in masks:
            continue
        db = _local_branch(b[y])
        if db is None or where(ia, x + da, len(a)) != y + db:
            return False
    return True


IMAGE = 'wkc2-cc'
BATCH = 20000       # sources per container run


def _compiler_digest():
    """A hash of the compiler's files (names, sizes, times)."""
    h = hashlib.sha1()
    for f in sorted(COMPILER.rglob('*')):
        if f.is_file():
            st = f.stat()
            h.update(f'{f.relative_to(COMPILER).as_posix()} {st.st_size} {int(st.st_mtime)}'.encode())
    return h.hexdigest()


def _headers_digest():
    """A hash of everything under include/ (what any source may include)."""
    h = hashlib.sha1()
    for f in sorted((ROOT / 'include').rglob('*')):
        if f.is_file():
            h.update(f.relative_to(ROOT).as_posix().encode() + b'\0' + f.read_bytes() + b'\0')
    return h.hexdigest()


def _image():
    """The compiler image: ubuntu:14.04 with tools/ppu-gcc copied in as /c.
    Rebuilt when the compiler changes (its tag is a hash of the files). The
    compiler then runs from the container's own disk: loaded from the Windows
    folder through Docker's file sharing it cost more than the compiles."""
    tag = f'{IMAGE}:{_compiler_digest()[:12]}'
    if subprocess.run(['docker', 'image', 'inspect', tag], capture_output=True).returncode != 0:
        ctx = BUILD / 'ccimage'
        if ctx.exists():
            shutil.rmtree(ctx)
        shutil.copytree(COMPILER, ctx / 'ppu-gcc')
        (ctx / 'Dockerfile').write_text('FROM ubuntu:14.04\nCOPY ppu-gcc /c\nWORKDIR /w\n', newline='\n')
        subprocess.run(['docker', 'build', '-q', '-t', tag, str(ctx)], check=True, capture_output=True)
        shutil.rmtree(ctx)
    return tag


def _compile_in_image(jobs, tag, script):
    """Compile in the image without sharing folders: sources, headers and the
    job list go in as a tar on stdin, objects and logs come back as a tar on
    stdout, BATCH sources per container. Returns the FAILED lines."""
    image = _image()
    lines = (BUILD / f'jobs_{tag}.txt').read_text().splitlines(keepends=True)
    failed = []
    for b in range(0, len(lines), BATCH):
        part = lines[b:b + BATCH]
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode='w') as tf:
            tf.add(ROOT / 'include', arcname='include')
            for src, *_ in jobs[b:b + BATCH]:
                tf.add(ROOT / src, arcname=src)
            for name, text in ((f'build/jobs_{tag}.txt', ''.join(part)), (f'build/compile_{tag}.sh', script)):
                data = text.encode()
                info = tarfile.TarInfo(name)
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
        run = (f'tar xf - && for d in $(cut -d" " -f3 build/jobs_{tag}.txt | xargs -n1 dirname | sort -u); '
               f'do mkdir -p "$d"; done && sh build/compile_{tag}.sh > build/failed.txt && '
               f'find build/obj -type f | tar cf - -T - build/failed.txt')
        out = subprocess.run(['docker', 'run', '--rm', '-i', '--cpus', str(JOBS), image, 'sh', '-c', run],
                             input=buf.getvalue(), capture_output=True)
        if out.returncode != 0:
            raise RuntimeError(f'compiler container failed: {out.stderr.decode(errors="replace")[-2000:]}')
        with tarfile.open(fileobj=io.BytesIO(out.stdout)) as tf:
            for m in tf.getmembers():
                data = tf.extractfile(m).read()
                if m.name == 'build/failed.txt':
                    failed.append(data.decode())
                else:
                    target = ROOT / m.name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(data)
    return ''.join(failed)


def compile_texts(texts, flags=CFLAGS):
    """Compile C++ sources held in memory; {name: object bytes, or the
    compiler's messages if it failed}. Nothing is written to the disk on
    Windows (sources go in and objects come out as tars): for throwaway
    variants, of which the permuter compiles hundreds of thousands, file
    writes and reads cost more than the compiles. flags: one list for all,
    or {name: flags} (a name missing from it gets CFLAGS)."""
    names = list(texts)
    out = {}
    flag_of = (lambda name: flags.get(name, CFLAGS)) if isinstance(flags, dict) else (lambda name: flags)
    if os.name != 'nt':
        tmp = BUILD / f'texts_{os.getpid()}'           # per process: a sweep beside a pipeline
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        paths = {}
        for n, name in enumerate(names):
            paths[name] = tmp / f'{n}.cpp'
            paths[name].write_text(texts[name], encoding='utf-8', newline='\n')
        compiled = compile_all(list(paths.values()), {p_: flag_of(name) for name, p_ in paths.items()}, remember=False)
        for name, path in paths.items():
            r = compiled[path]
            out[name] = r if isinstance(r, str) else Path(r).read_bytes()
        shutil.rmtree(tmp, ignore_errors=True)
        shutil.rmtree(BUILD / 'obj' / tmp.relative_to(ROOT), ignore_errors=True)
        return out
    image = _image()
    one = ('"$0" -B/c/libexec/gcc/ppu-lv2/4.1.1/ -B/c/bin/ppu-lv2- $(echo "$3" | tr , " ") -Iinclude '
           '-c "$1" -o "$2" 2> "$2.log" || true')
    script = f"#!/bin/sh\nxargs -P {JOBS} -n 4 sh -c '{one}' < jobs.txt\n"
    for b in range(0, len(names), BATCH):
        part = names[b:b + BATCH]
        buf = io.BytesIO()
        def add(tf, name, data):
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tf.addfile(info, io.BytesIO(data))
        with tarfile.open(fileobj=buf, mode='w') as tf:
            tf.add(ROOT / 'include', arcname='include')
            jobs = ''.join(f'/c/bin/ppu-lv2-g++ s/{n}.cpp o/{n}.o {",".join(flag_of(name))}\n' for n, name in enumerate(part))
            add(tf, 'jobs.txt', jobs.encode())
            add(tf, 'compile.sh', script.encode())
            for n, name in enumerate(part):
                add(tf, f's/{n}.cpp', texts[name].encode('utf-8'))
        run = 'tar xf - && mkdir -p o && sh compile.sh && tar cf - o'
        res = subprocess.run(['docker', 'run', '--rm', '-i', '--cpus', str(JOBS), image, 'sh', '-c', run],
                             input=buf.getvalue(), capture_output=True)
        if res.returncode != 0:
            raise RuntimeError(f'compiler container failed: {res.stderr.decode(errors="replace")[-2000:]}')
        objs, logs = {}, {}
        with tarfile.open(fileobj=io.BytesIO(res.stdout)) as tf:
            for m in tf.getmembers():
                if not m.isfile():
                    continue
                data = tf.extractfile(m).read()
                stem = m.name.split('/')[-1]
                if stem.endswith('.o.log'):
                    logs[int(stem[:-6])] = data.decode(errors='replace')
                elif stem.endswith('.o'):
                    objs[int(stem[:-2])] = data
        for n, name in enumerate(part):
            out[name] = objs[n] if n in objs and objs[n] else logs.get(n, 'no object')
    return out

def compile_all(sources, flags_of=None, texts=None, remember=True):
    """Compile every source in one compiler session; {source: object path or error}.
    flags_of: {source: flags} for sources built with other flags than
    config/flags.txt gives. texts: {source: its text}, when the caller has it
    (saves reading every file again). remember=False: compile everything
    and keep the cache out of it (throwaway files, such as the permuter's).
    An object is reused when its key in build/obj/cache.json (a hash of the
    source's text, its flags, the headers and the compiler) is still right:
    lift_all.sh rewrites every lifted file each round, but only a few
    change, and the other generated directories not at all. One index file,
    not a key file per object: opening files is slow on Windows."""
    BUILD.mkdir(exist_ok=True)
    jobs, results, keys, made_dirs = [], {}, {}, set()
    flags_at = flags_finder(load_flags(), CFLAGS)
    common_key = _headers_digest() + _compiler_digest() if remember else ''
    cache = _load_cache() if remember else {}
    for src in sources:
        obj = BUILD / 'obj' / (src.relative_to(ROOT).as_posix() + '.o')   # unit.c and unit.cpp differ
        if obj.parent not in made_dirs:
            obj.parent.mkdir(parents=True, exist_ok=True)
            made_dirs.add(obj.parent)
        rel = src.relative_to(ROOT).as_posix()
        flags = (flags_of or {}).get(src) or flags_at(rel)
        results[src] = obj
        if not remember:                  # the caller clears its object folder first
            jobs.append((rel, obj.relative_to(ROOT).as_posix(), flags))
            continue
        data = texts[src].encode('utf-8') if texts and src in texts else src.read_bytes()
        key = hashlib.sha1(data + ' '.join(flags).encode() + rel.encode() + common_key.encode()).hexdigest()
        results[src] = obj
        name = obj.relative_to(ROOT).as_posix()
        if cache.get(name) == key and obj.exists():
            continue                      # compiled from exactly this before
        cache.pop(name, None)
        obj.unlink(missing_ok=True)       # a stale object would hide a failed compile
        jobs.append((rel, name, flags))
        keys[obj] = (name, key)
    if not jobs:
        return results
    if os.name == 'nt':
        tools = '/c'
    else:
        tools = str(COMPILER)
    # One compiler process per source, as many at once as there are CPUs;
    # .c files go through the C driver, everything else through C++. Flags
    # travel comma-joined so each job stays four words.
    lines = []
    for src, obj, flags in jobs:
        driver = 'gcc' if src.endswith('.c') else 'g++'
        lines.append(f'{tools}/bin/ppu-lv2-{driver} {src} {obj} {",".join(flags)}' + '\n')
    # Per process: a manual tools/try.py run during a pipeline run must not
    # overwrite the pipeline's job list.
    tag = os.getpid()
    (BUILD / f'jobs_{tag}.txt').write_text(''.join(lines), newline='\n')
    one = (f'"$0" -B{tools}/libexec/gcc/ppu-lv2/4.1.1/ -B{tools}/bin/ppu-lv2- $(echo "$3" | tr , " ") -Iinclude '
           '-c "$1" -o "$2" 2> "$2.log" || echo FAILED "$1"')
    script = ['#!/bin/sh', f"xargs -P {JOBS} -n 4 sh -c '{one}' < build/jobs_{tag}.txt"]
    (BUILD / f'compile_{tag}.sh').write_text('\n'.join(script) + '\n', newline='\n')
    if os.name == 'nt':
        failed_text = _compile_in_image(jobs, tag, '\n'.join(script) + '\n')
    else:
        out = subprocess.run(['sh', f'build/compile_{tag}.sh'], cwd=ROOT, capture_output=True, text=True)
        failed_text = out.stdout
    for f in (BUILD / f'jobs_{tag}.txt', BUILD / f'compile_{tag}.sh'):
        f.unlink(missing_ok=True)
    failed = {line.split(' ', 1)[1] for line in failed_text.splitlines() if line.startswith('FAILED ')}
    for src in sources:
        # Parallel jobs can interleave their FAILED lines, so a missing object counts too.
        if src.relative_to(ROOT).as_posix() in failed or not results[src].exists():
            results[src] = (BUILD / 'obj' / (src.relative_to(ROOT).as_posix() + '.o.log')).read_text()
        elif results[src] in keys:
            name, key = keys[results[src]]
            cache[name] = key
    if remember:
        _save_cache(cache, {name for name, _ in keys.values()})
    return results


CACHE = BUILD / 'obj' / 'cache.json'


def _load_cache():
    try:
        return json.loads(CACHE.read_text())
    except (OSError, ValueError):
        return {}


def _save_cache(cache, changed):
    """Write the index back, merged with what another process (a try.py
    run beside a pipeline) wrote meanwhile; only this run's entries win."""
    merged = _load_cache()
    for name in changed:
        if name in cache:
            merged[name] = cache[name]
        else:
            merged.pop(name, None)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE.with_name(f'cache_{os.getpid()}.tmp')
    tmp.write_text(json.dumps(merged))
    os.replace(tmp, CACHE)


def measures(items):
    """objdiff Measures for [(size, fuzzy percent, exact)]."""
    total = sum(s for s, _, _ in items)
    matched = sum(s for s, _, e in items if e)
    fuzzy = sum(s * f for s, f, _ in items) / total if total else 0.0
    n = len(items)
    m = sum(1 for _, _, e in items if e)
    return {'fuzzyMatchPercent': fuzzy, 'totalCode': str(total), 'matchedCode': str(matched),
            'matchedCodePercent': 100.0 * matched / total if total else 0.0,
            'totalFunctions': n, 'matchedFunctions': m,
            'matchedFunctionsPercent': 100.0 * m / n if n else 0.0}


def main():
    verbose = '-v' in sys.argv
    if '--strict' in sys.argv:                       # exact bytes: no loop alignment padding allowed
        global STRICT
        STRICT = True
    compile_only = '--compile-only' in sys.argv
    functions, units, symbols = load_functions(), load_units(), load_symbols()
    orig = None if compile_only else Original()
    sources = sorted(p for ext in ('*.c', '*.cpp') for p in (ROOT / 'src').rglob(ext))
    compiled = compile_all(sources)
    constants = None if compile_only else Constants(orig)
    calls = None if compile_only else Calls(orig, symbols)
    results, problems, wrong, callees = {}, [], [], []
    for src, obj_path in compiled.items():
        if isinstance(obj_path, str):
            problems.append(f'{src.relative_to(ROOT)}: compile failed\n{obj_path}')
            continue
        obj = Object(obj_path)
        rel = src.relative_to(ROOT).as_posix()
        weak = {s['name'] for s in obj.symbols if s['bind'] == 2}
        for name, section, start, size in obj.functions():
            if f'{rel}:{name}' in symbols:        # a name many files have (static initializers): mapped per file
                name = f'{rel}:{name}'
            if name.startswith('.stub_') or re.match(r'\._ZN\d+stub_', name):
                continue                      # placeholder callee (a stub_ function or class)
            m = re.fullmatch(r'\.fn_([0-9a-f]{8})', name)   # C-linkage fn_<address> maps itself
            if m:
                address = int(m.group(1), 16)
            elif name in symbols:
                address = symbols[name]
            else:
                # A D2 or D0 destructor of a hand-written class whose D1 is mapped: the D2 the original
                # never had (its classes were inline), the D0 matched elsewhere or not compared yet.
                twin = name[:-4] + 'D1Ev' if name.endswith(('D2Ev', 'D0Ev')) else None
                if twin in symbols:
                    continue
                # Likewise a C2 constructor whose C1 is mapped: the original kept one copy.
                if 'C2E' in name and name.replace('C2E', 'C1E', 1) in symbols:
                    continue
                # Any destructor of a class whose D0 is mapped, and the weak destructors GCC emits beside
                # the vtable of an inline helper class: side products, not functions someone forgot to map.
                if re.search(r'D[012]Ev$', name) and (name in weak or name[:-4] + 'D0Ev' in symbols):
                    continue
                if not rel.startswith(('src/gen/', 'src/cls/', 'src/usa/', 'src/hk/', 'src/hkrefl/', 'src/init/')):   # generated files carry extra
                    problems.append(f'{src.relative_to(ROOT)}: {name} is not in config/symbols.txt')
                continue                  # compiler-made variants (D0/D2 destructors)
            if address not in functions:
                problems.append(f'{name}: {address:#x} is not a known function start')
                continue
            if compile_only:
                continue
            ours = obj.section_bytes(section)[start:start + size]
            theirs = orig.read(address, functions[address])
            fuzzy, exact = compare(ours, theirs, reloc_masks(obj, section, start, size))
            if exact:
                callees += [f'{rel}: {call_message(address, d)}'
                            for d in calls.differences(obj, rel, section, start, size, address, functions[address])]
            if exact and not rel.startswith(PLACEHOLDERS):
                wrong += [f'{rel}: {message(address, d)}'
                          for d in constants.differences(obj, section, start, size, address, functions[address])]
            # Keep the best copy: a second definition (a noinline stand-in, a template copy) never hides a match.
            if address not in results or (exact, fuzzy) > (results[address][1], results[address][0]):
                results[address] = (fuzzy, exact, name, src)
            if verbose:
                print(f'{address:08x} {fuzzy:6.2f}% {"MATCH" if exact else "     "} {name}')
    if compile_only:
        for p in problems:
            print('error:', p)
        print(f'{len(compiled)} sources compiled' + ('' if not problems else f', {len(problems)} problems'))
        return 1 if problems else 0
    # Group every original function into its unit.
    by_unit = defaultdict(list)
    unit_of = {}
    for name, start, end, category in units:
        unit_of[(start, end)] = (name, category)
    bounds = sorted(unit_of)
    import bisect
    starts = [s for s, _ in bounds]
    for address, size in functions.items():
        i = bisect.bisect_right(starts, address) - 1
        if i < 0 or address >= bounds[i][1]:
            continue
        fuzzy, exact, name, _ = results.get(address, (0.0, False, f'fn_{address:08x}', None))
        by_unit[bounds[i]].append((address, size, fuzzy, exact, name))
    report_units, everything, categories = [], [], defaultdict(list)
    for key in bounds:
        name, category = unit_of[key]
        items = [(s, f, e) for _, s, f, e, _ in by_unit[key]]
        everything += items
        categories[category] += items
        report_units.append({
            'name': name,
            'measures': {**measures(items), 'totalUnits': 1,
                         'completeUnits': int(all(e for _, _, e in items) and bool(items))},
            'functions': [{'name': n, 'size': str(s), 'fuzzyMatchPercent': f,
                           'metadata': {'virtualAddress': str(a)}}
                          for a, s, f, e, n in sorted(by_unit[key])],
            'metadata': {'complete': False, 'progressCategories': [category],
                         'autoGenerated': name.startswith('auto_')},
        })
    report = {
        'measures': {**measures(everything), 'totalUnits': len(report_units),
                     'completeUnits': sum(u['measures']['completeUnits'] for u in report_units)},
        'units': report_units,
        'version': 2,
        'categories': [{'id': c, 'name': c, 'measures': measures(v)} for c, v in sorted(categories.items())],
    }
    out = ROOT / 'progress' / 'report.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, separators=(',', ':')) + '\n', encoding='utf-8', newline='\n')
    # Redraw progress/map.svg with every report, so the map never lags the
    # numbers (its message goes to stderr: the total stays the last line).
    import contextlib
    import progress_map
    with contextlib.redirect_stdout(sys.stderr):
        progress_map.main()
    m = report['measures']
    print(f"{m['matchedFunctions']}/{m['totalFunctions']} functions match "
          f"({m['matchedCodePercent']:.4f}% of code, fuzzy {m['fuzzyMatchPercent']:.4f}%)")
    for p in problems:
        print('warning:', p)
    for p in callees + wrong:
        print('warning:', p)
    if callees:
        print(f'{len(callees)} wrong callees: the instructions match but they call another function, so correct the name in the source')
    if wrong:
        print(f'{len(wrong)} wrong constants: the instructions match but not the values, so correct them in the source')
    for address, offset, ours in sorted(constants.known - constants.seen):
        if address in constants.checked:
            print(f'note: {address:08x}+{offset:x} {ours} is corrected: delete its line in config/constants_known.txt')
    if problems:
        print(f'{len(problems)} problems: the GitHub build fails on these, so fix them before pushing')
    return 1 if any('compile failed' in p for p in problems) else 0


if __name__ == '__main__':
    sys.exit(main())
