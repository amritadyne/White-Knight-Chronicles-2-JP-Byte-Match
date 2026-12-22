"""Constructors as C++: lifted functions that store a vtable pointer into
their first argument are written again as the constructor of a generated
class (the store becomes the class's own vtable setup), compiled, and kept
where they match. GCC schedules a real constructor's vtable store with the
member stores; written as a plain store it does not.

Destructors too: a function that stores a vtable, runs a body and then
calls the function its exception landing pad calls is a destructor of a
class whose base class has that destructor. Written as a virtual
destructor (its deleting form, D0, when one more call follows: operator
delete), or as that destructor inlined into a function taking the object
as an unsigned (the form whose pointer GCC zero-extends for calls, as the
original does).

    python tools/classgen.py        # writes src/cls/ and config/symbols_cls.txt

Needs build/vtables.json (tools/classes.py) and a current
progress/report.json (only unmatched functions are tried).
"""
import bisect
import fnmatch
import hashlib
import itertools
import json
import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lift
lift.GUARDS = False   # landing pads stay out of the lifted text: constructors and destructors are written here
from check import compare, compile_all, reloc_masks
from common import BUILD, CFLAGS, ROOT, UNWIND_RESUME, Object, Original, load_flags, load_functions, load_units
from lift import OPD, arity_finder, file_text, short_name
from permute import reorders, runs

VARIANTS = 24       # bodies tried per constructor

CLS = ROOT / 'src' / 'cls'
WORK = BUILD / 'cls'


def toc_bases(orig):
    """{function: TOC base}: the base most of its descriptors give."""
    opd = orig.read(*OPD)
    tocs = defaultdict(Counter)
    for i in range(0, len(opd) - 7, 8):
        code, toc = struct.unpack_from('>II', opd, i)
        tocs[code][toc] += 1
    return {code: c.most_common(1)[0][0] for code, c in tocs.items()}


def constructor(address, decls, code, vtable_globals, calls, cleanup=False):
    """(decls, code, class name, calls) of the function as a constructor, or
    None. A call on this before the vtable store is the base class's
    constructor."""
    lines = code.split('\n')
    m = re.match(rf'^void fn_{address:08x}\((unk_{address:08x}_a0)\* a0(.*)\) \{{$', lines[0])
    if not m:
        return None
    cls, rest = m.group(1), m.group(2)
    store = [i for i, l in enumerate(lines)
             if re.fullmatch(r'    a0->f_0 = \(void\*\)\((\w+)\);', l)
             and re.fullmatch(r'    a0->f_0 = \(void\*\)\((\w+)\);', l).group(1) in vtable_globals]
    if len(store) != 1 or re.search(r'\ba0->f_0\b', '\n'.join(lines[:store[0]] + lines[store[0] + 1:])):
        return None
    before = [i for i in range(1, store[0]) if re.search(r'\b(fn|stub)_[0-9a-f]{8}\(', lines[i])]   # calls only
    base = None
    if before:
        b = re.fullmatch(r'    (stub|fn)_([0-9a-f]{8})\(\(void\*\)\(a0\)\);', lines[before[0]])
        if len(before) != 1 or not b:
            return None
        base = (int(b.group(2), 16), b.group(1) == 'stub')
    skip = {store[0]} | set(before)
    body = [re.sub(r'\ba0\b', 'this', l) for i, l in enumerate(lines[1:-1], 1) if i not in skip]
    params = rest[2:] if rest.startswith(', ') else ''
    types = ', '.join(p.rsplit(' ', 1)[0] for p in params.split(', ')) if params else 'void'
    out = []
    for d in decls:
        if not d.startswith(f'struct {cls} {{'):
            if not re.fullmatch(r'extern char (\w+)\[\];', d) or \
                    re.fullmatch(r'extern char (\w+)\[\];', d).group(1) not in vtable_globals:
                out.append(d)
            continue
        fields = [l for l in d.split('\n')[1:-1] if not re.fullmatch(r'    \S.* f_0;', l)]
        if fields and fields[0].startswith('    char pad_0['):
            return None                                  # something else sits where the vtable pointer goes
        head = f'struct {cls} {{'
        if base is not None:
            # The base class: its constructor stands for the call. In the same
            # file in the original (a local call), so defined here too.
            bname = f'{cls}_base'
            # An exception cleanup in the original destroys the base again if
            # a later member constructor throws: the base has a destructor.
            dtor = f' virtual ~{bname}();' if cleanup else ''
            out.append(f'struct {bname} {{ {bname}();{dtor} }};')
            if base[1]:
                out.append(f'__attribute__((noinline)) {bname}::{bname}() {{ __asm__ volatile (""); }}')
            head = f'struct {cls} : {bname} {{'
        out.append('\n'.join([head, f'    {cls}({types});', '    virtual void vf0();'] + fields + ['};']))
    if not any(d.startswith(f'struct {cls} ') for d in out):
        return None
    if base is not None:
        calls = {t: c for t, c in calls.items() if t != base[0]}
    return out, '\n'.join([f'{cls}::{cls}({params}) {{'] + body + ['}']), cls, calls


ZERO_STORE = re.compile(r'    a0->f_[0-9a-f]+ = \(\w+\)\(0\);')


def base_constructor(address, decls, code, vtable_globals, calls, zeros_last):
    """(decls, code, class name, calls) of a constructor that stores two
    vtables as one over a base class with an inline constructor: the first
    store and the stores before the second are the base constructor's (it
    takes the same parameters), the rest the class's own body. zeros_last:
    stores of 0 before the second vtable store belong to the body after all
    (the scheduler moved them up), at its end (fn_004ca9c0). All fields are
    declared in the base. None if the function has another form."""
    lines = code.split('\n')
    m = re.match(rf'^void fn_{address:08x}\((unk_{address:08x}_a0)\* a0(.*)\) \{{$', lines[0])
    if not m:
        return None
    cls, rest = m.group(1), m.group(2)
    stores = [i for i, l in enumerate(lines)
              if (s := re.fullmatch(r'    a0->f_0 = \(void\*\)\((\w+)\);', l)) and s.group(1) in vtable_globals]
    if len(stores) != 2 or re.search(r'\b(fn|stub)_[0-9a-f]{8}\(', '\n'.join(lines[1:])):
        return None
    first, second = stores
    others = [l for i, l in enumerate(lines[1:-1], 1) if i not in stores]
    if re.search(r'\ba0->f_0\b', '\n'.join(others)) or any(not l.startswith('    a0->') for l in others):
        return None                                      # simple member stores only
    pre = [l for i, l in enumerate(lines[1:second], 1) if i != first]
    post = lines[second + 1:-1]
    if zeros_last:
        base_lines = [l for l in pre if not ZERO_STORE.fullmatch(l)]
        body = post + [l for l in pre if ZERO_STORE.fullmatch(l)]
        if len(base_lines) == len(pre):
            return None                                  # the same as without
    else:
        base_lines, body = pre, post
    if not base_lines:
        return None
    params = rest[2:] if rest.startswith(', ') else ''
    types = ', '.join(p_.rsplit(' ', 1)[0] for p_ in params.split(', ')) if params else 'void'
    names = ', '.join(p_.rsplit(' ', 1)[1] for p_ in params.split(', ')) if params else ''
    bname = f'{cls}_base'
    out = []
    for d in decls:
        if not d.startswith(f'struct {cls} {{'):
            if not ((e := re.fullmatch(r'extern char (\w+)\[\];', d)) and e.group(1) in vtable_globals):
                out.append(d)
            continue
        fields = [l for l in d.split('\n')[1:-1] if not re.fullmatch(r'    \S.* f_0;', l)]
        if fields and fields[0].startswith('    char pad_0['):
            return None
        ctor = [f'    {bname}({params or "void"}) {{'] + ['    ' + re.sub(r'\ba0\b', 'this', l) for l in base_lines] + ['    }']
        out.append('\n'.join([f'struct {bname} {{', '    virtual void vb();'] + ctor + fields + ['};']))
        out.append('\n'.join([f'struct {cls} : {bname} {{', f'    {cls}({types});', '    virtual void vf0();', '};']))
    if not any(d.startswith(f'struct {cls} ') for d in out):
        return None
    head = f'{cls}::{cls}({params}) : {bname}({names}) {{'
    return out, '\n'.join([head] + [re.sub(r'\ba0\b', 'this', l) for l in body] + ['}']), cls, calls


SIMPLE_STORE = re.compile(r'    a0->f_[0-9a-f]+ = \(\w+\)\((-?\w+)\);')


def chain_splits(code, vtable_globals):
    """The root constructor's stores to try for chain_constructor: the
    member stores of constants before the second vtable store (lifted
    order), each such store anywhere alone, and every set of them when
    there are at most three. Lists of line indexes."""
    lines = code.split('\n')
    stores = [i for i, l in enumerate(lines)
              if (s := VTABLE_STORE.fullmatch(l)) and s.group(1) in vtable_globals]
    if len(stores) < 2:
        return []
    const = [i for i, l in enumerate(lines)
             if (m := SIMPLE_STORE.fullmatch(l)) and re.fullmatch(r'-?(0x[0-9a-f]+|\d+)', m.group(1))]
    out = [[i for i in const if i < stores[1]]]
    if len(const) <= 3:
        out += [[c for k, c in enumerate(const) if n >> k & 1] for n in range(1, 1 << len(const))]
    else:
        out += [[c] for c in const]
    out = [{i: 0 for i in x} for x in out if x]
    # By position: a constant store after the k-th vtable store belongs to
    # the k-th class's constructor (fn_00dd3070: f_8 = 0 is the middle
    # class's), the ones after the last to the class's own body.
    if len(stores) > 2:
        level = {i: max(0, sum(s < i for s in stores) - 1) for i in const}
        level = {i: k for i, k in level.items() if k <= len(stores) - 2}
        if level and any(level.values()):
            out.insert(1, level)
    return [dict(x) for x in dict.fromkeys(tuple(sorted(x.items())) for x in out)]


TERNARY_TAIL = re.compile(r'    if \((.+)\) \{\n        (a0->f_[0-9a-f]+) = (.+);\n        return;\n    \}\n    \2 = (.+);\n\}$')


def ternary_tails(code):
    """code with a final `if (C) { a0->f = A; return; } a0->f = B;` as
    `a0->f = (C) ? A : B;` (fn_00ca92b8: the if gives a branch per store,
    the original selects the value and stores once), or None."""
    m = TERNARY_TAIL.search(code)
    if not m:
        return None
    return code[:m.start()] + f'    {m.group(2)} = ({m.group(1)}) ? ({m.group(3)}) : ({m.group(4)});\n}}'


def chain_constructor(address, decls, code, vtable_globals, calls, levels, hidden, split=True):
    """(decls, code, class name, calls) of a constructor that stores N >= 2
    vtables with no calls: a root class and N - 2 middle classes with
    inline constructors, levels {line index: 0 for the root, k for the
    k-th middle class} the stores they make, hidden more classes with
    implicit constructors, and the class's out-of-line constructor with the
    rest. All its vtable stores survive in the original, the root's through
    a clrldi copy of this (the inlined constructor's SImode this):
    fn_00e50f08. split: the root declares the fields up to the last one it
    stores and the class the rest (the order of the class's own stores
    depends on it: fn_00e50f08), else all fields are the root's."""
    lines = code.split('\n')
    m = re.match(rf'^void fn_{address:08x}\((unk_{address:08x}_a0)\* a0(.*)\) \{{$', lines[0])
    if not m:
        return None
    cls, rest = m.group(1), m.group(2)
    stores = [i for i, l in enumerate(lines)
              if (s := VTABLE_STORE.fullmatch(l)) and s.group(1) in vtable_globals]
    if len(stores) < 2 or re.search(r'\b(fn|stub)_[0-9a-f]{8}\(', '\n'.join(lines[1:])):
        return None
    others = [l for i, l in enumerate(lines[1:-1], 1) if i not in stores]
    if re.search(r'\ba0->f_0\b', '\n'.join(others)):
        return None
    params = rest[2:] if rest.startswith(', ') else ''
    types = ', '.join(p_.rsplit(' ', 1)[0] for p_ in params.split(', ')) if params else 'void'
    names = [f'{cls}_root'] + [f'{cls}_mid{n}' for n in range(len(stores) - 2 + hidden)]
    if any(k >= len(stores) - 1 for k in levels.values()):
        return None
    def ctor(k):
        own = [i for i in sorted(levels) if levels[i] == k]
        if not own:
            return []
        return [f'    {names[k]}() {{'] + ['    ' + re.sub(r'\ba0\b', 'this', lines[i]) for i in own] + ['    }']
    body = [re.sub(r'\ba0\b', 'this', l) for i, l in enumerate(lines[1:-1], 1)
            if i not in stores and i not in levels]
    out = []
    for d in decls:
        if not d.startswith(f'struct {cls} {{'):
            if not ((e := re.fullmatch(r'extern char (\w+)\[\];', d)) and e.group(1) in vtable_globals):
                out.append(d)
            continue
        fields = [l for l in d.split('\n')[1:-1] if not re.fullmatch(r'    \S.* f_0;', l)]
        if fields and fields[0].startswith('    char pad_0['):
            return None
        # The fields each class declares: up to the last one its
        # constructor stores (all in the root without split).
        parts, start = [], 0
        for k in range(len(names)):
            mine = [int(re.match(r'    a0->f_([0-9a-f]+)', lines[i]).group(1), 16) for i in levels if levels[i] == k]
            at = start
            if mine:
                last = max(mine)
                hit = next((j for j, l in enumerate(fields) if re.search(rf'\bf_{last:x}\b', l)), None)
                if hit is None:
                    return None
                at = max(start, hit + 1)
            parts.append(fields[start:at])
            start = at
        own = fields[start:]
        if not split:
            parts, own = [fields] + [[] for _ in names[1:]], []
        elif not own and not any(levels.values()):
            return None                                  # the same as without
        parent = None
        for k, name in enumerate(names):
            head = f'struct {name} : {parent} {{' if parent else f'struct {name} {{'
            out.append('\n'.join([head, f'    virtual void v{k}();'] + parts[k] + ctor(k) + ['};']))
            parent = name
        out.append('\n'.join([f'struct {cls} : {parent} {{', f'    {cls}({types});', '    virtual void vf0();'] + own + ['};']))
    if not any(d.startswith(f'struct {cls} ') for d in out):
        return None
    return out, '\n'.join([f'{cls}::{cls}({params}) {{'] + body + ['}']), cls, calls


def with_root(decls, cls, hidden):
    """The constructor's class derived from a root class with an inline
    constructor, through that many classes with implicit constructors: their
    vtable stores are dead (the class's own store follows) and GCC deletes
    them, but their number changes the register allocation (the vtable in
    r11 in fn_006136c0 needs two). None if the class has a base already."""
    head = f'struct {cls} {{'
    if not any(d.startswith(head) for d in decls):
        return None
    chain, parent = [f'struct {cls}_root {{ virtual void vr(); {cls}_root() {{}} }};'], f'{cls}_root'
    for n in range(hidden):
        chain.append(f'struct {cls}_hidden{n} : {parent} {{ }};')
        parent = f'{cls}_hidden{n}'
    out = []
    for d in decls:
        if d.startswith(head):
            out += chain + [f'struct {cls} : {parent} {{' + d[len(head):]]
        else:
            out.append(d)
    return out


def with_members(decls, code, cls, calls):
    """The constructor with member objects: a call on &this->f_N becomes a
    member of a class whose constructor is that call (C++ runs it implicitly,
    in declaration order, before the body), and plain member stores go to the
    initializer list. None if there is no such call or the order cannot be
    expressed."""
    lines = code.split('\n')
    head, body = lines[0], lines[1:-1]
    mcall = re.compile(r'    (stub|fn)_([0-9a-f]{8})\(\(void\*\)\(\(&this->f_([0-9a-f]+)\)\)\);')
    simple = re.compile(r'    this->f_([0-9a-f]+) = (.+);')
    decl = re.compile(r'    [\w* ]+ [tv]\d+;')
    last = max((i for i, l in enumerate(body) if mcall.fullmatch(l)), default=None)
    if last is None:
        return None
    members, inits, rest = {}, {}, []
    for i, line in enumerate(body):
        m, s = mcall.fullmatch(line), simple.fullmatch(line)
        if m:
            members[int(m.group(3), 16)] = (int(m.group(2), 16), m.group(1) == 'stub')
        elif s and 'this' not in s.group(2) and not re.search(r'\b[tv]\d+\b', s.group(2)) \
                and int(s.group(1), 16) not in inits:
            inits[int(s.group(1), 16)] = s.group(2)
        elif decl.fullmatch(line) or i > last:
            rest.append(line)
        else:
            return None                                  # other work before a member's construction
    out = []
    for d in decls:
        if not d.startswith(f'struct {cls} '):
            out.append(d)
            continue
        fields = d.split('\n')
        for off, (target, local) in members.items():
            k = next((j for j, l in enumerate(fields) if l == f'    u8 f_{off:x};'), None)
            if k is None:
                return None                              # the member is also used as a plain field
            size = 1
            pad = re.fullmatch(rf'    char pad_{off + 1:x}\[(\d+)\];', fields[k + 1]) if k + 1 < len(fields) else None
            if pad:
                size += int(pad.group(1))
                del fields[k + 1]
            mname = f'{cls}_m{off:x}'
            fields[k] = f'    {mname} f_{off:x};'
            out.append(f'struct {mname} {{ {mname}(); char pad[{size}]; }};')
            if local:
                out.append(f'__attribute__((noinline)) {mname}::{mname}() {{ __asm__ volatile (""); }}')
        out.append('\n'.join(fields))
    init = ', '.join(f'f_{off:x}({value})' for off, value in sorted(inits.items()))
    new_head = head[:-2] + (f' : {init} {{' if init else ' {')
    calls = {t: c for t, c in calls.items() if t not in {tg for tg, _ in members.values()}}
    return out, '\n'.join([new_head] + rest + ['}']), calls


def with_helpers(decls, code, cls, lifted=False):
    """The constructor with sub-objects written word by word (the lift's
    ((T*)(&this->f_N))[i] = v) as members of a class whose inline
    constructor sets them, in index order (or the lifted order): each gets
    its own pointer, so its first store is a stwu, and C++ runs it before
    the body (fn_0081c174: 16 words at 0xc0). None if there is no such
    sub-object."""
    lines = code.split('\n')
    head, body = lines[0], lines[1:-1]
    sub = re.compile(r'    \(\((\w+)\*\)\(&this->f_([0-9a-f]+)\)\)\[(\d+)\] = \(\1\)\((.+)\);')
    whole = re.compile(r'    this->f_([0-9a-f]+) = \((\w+)\)\((.+)\);')
    groups = {}                                          # {offset: (type, [(index, value)])}
    for line in body:
        m = sub.fullmatch(line)
        if m and m.group(1) in lift.SIZES:
            off = int(m.group(2), 16)
            if groups.setdefault(off, (m.group(1), []))[0] != m.group(1):
                return None
    if not groups:
        return None
    rest = []
    for line in body:
        m, w = sub.fullmatch(line), whole.fullmatch(line)
        if m and int(m.group(2), 16) in groups:
            groups[int(m.group(2), 16)][1].append((int(m.group(3)), m.group(4)))
        elif w and int(w.group(1), 16) in groups and groups[int(w.group(1), 16)][0] == w.group(2):
            groups[int(w.group(1), 16)][1].append((0, w.group(3)))
        else:
            rest.append(line)
    for off, (ctype, stores) in groups.items():
        if any('this' in v or re.search(r'\b[tv]\d+\b', v) for _, v in stores) \
                or len({i for i, _ in stores}) != len(stores):
            return None
    if any(re.search(rf'\bthis->f_{off:x}\b', l) for l in rest for off in groups):
        return None                                      # also used otherwise
    out = []
    for d in decls:
        if not d.startswith(f'struct {cls} '):
            out.append(d)
            continue
        fields = d.split('\n')
        for off, (ctype, stores) in sorted(groups.items()):
            size = lift.SIZES[ctype]
            k = next((j for j, l in enumerate(fields) if re.fullmatch(rf'    \w+ f_{off:x};', l)), None)
            if k is None or fields[k].split()[0] not in lift.SIZES:
                return None
            extent = lift.SIZES[fields[k].split()[0]]     # the field as declared (u8 if only its address is used)
            pad = re.fullmatch(rf'    char pad_{off + extent:x}\[(\d+)\];', fields[k + 1]) if k + 1 < len(fields) else None
            if pad:
                extent += int(pad.group(1))
                del fields[k + 1]
            n, left = divmod(extent, size)
            if n <= max(i for i, _ in stores):
                return None
            sname = f'{cls}_s{off:x}'
            sets = ' '.join(f'w[{i}] = ({ctype})({v});' for i, v in (stores if lifted else sorted(stores)))
            tail = f' char pad[{left}];' if left else ''
            out.append(f'struct {sname} {{ {ctype} w[{n}];{tail} {sname}() {{ {sets} }} }};')
            fields[k] = f'    {sname} f_{off:x};'
        out.append('\n'.join(fields))
    return out, '\n'.join([head] + rest + ['}'])


def offset_order(code):
    """The constructor with each run of member stores sorted by offset: the
    order members are usually initialized in (declaration order)."""
    lines = code.split('\n')
    def key(line):
        m = re.match(r'\s+this->f_([0-9a-f]+)\b', line)
        return int(m.group(1), 16) if m else -1
    for start, end in runs(lines):
        lines[start:end] = sorted(lines[start:end], key=key)
    return '\n'.join(lines)


def bodies(code):
    """Constructor bodies to try: offset order first, the lifted order, then
    other orders of each run of assignments."""
    first = offset_order(code)
    return list(dict.fromkeys([first, code] + reorders(first) + reorders(code)))[:VARIANTS]


VTABLE_STORE = re.compile(r'    a0->f_0 = \(void\*\)\((g_\w+)\);')
THIS_CALL = re.compile(r'    (fn|stub)_([0-9a-f]{8})\(\(void\*\)\(a0\)\);')


def landing_pad_calls(address, words):
    """Targets of the calls in the function's one landing pad (the code
    before its _Unwind_Resume call, back to the previous return or branch),
    or None if it has not exactly one."""
    resume = [i for i, w in enumerate(words)
              if w >> 26 == 18 and w & 3 == 1 and lift.branch_target(address + 4 * i, w) in UNWIND_RESUME]
    if len(resume) != 1:
        return None
    start = resume[0]
    while start > 0 and words[start - 1] != 0x4E800020 and not (words[start - 1] >> 26 == 18 and words[start - 1] & 3 == 0):
        start -= 1
    return [lift.branch_target(address + 4 * j, w) for j, w in enumerate(words[start:resume[0]], start)
            if w >> 26 == 18 and w & 3 == 1]


def struct_end(fields):
    """The size of a generated struct's fields (lines '    T f_N;' and
    '    char pad_N[n];'), or None if a line is not understood."""
    end = 4                                              # the vtable pointer
    for line in fields:
        pad = re.fullmatch(r'    char pad_([0-9a-f]+)\[(\d+)\];', line)
        field = re.fullmatch(r'    (\w+\*?) f_([0-9a-f]+);', line)
        if pad:
            end = int(pad.group(1), 16) + int(pad.group(2))
        elif field and field.group(1) in lift.SIZES:
            end = int(field.group(2), 16) + lift.SIZES[field.group(1)]
        else:
            return None
    return end


def hoist_members(lines):
    """The body with each member that is also written through its address
    (((T*)(&this->f_N))[k]) reached through a pointer taken first, as a
    member object's inline method does; None if there is none."""
    members = []
    for line in lines:
        for ctype, off in re.findall(r'\(\((\w+\*?)\*\)\(&this->f_([0-9a-f]+)\)\)\[\d+\]', line):
            if (ctype, off) not in members:
                members.append((ctype, off))
    if not members:
        return None
    out = [f'    {ctype}* m_{off} = ({ctype}*)(&this->f_{off});' for ctype, off in members]
    for line in lines:
        for ctype, off in members:
            line = re.sub(rf'\(\({re.escape(ctype)}\*\)\(&this->f_{off}\)\)\[(\d+)\]', rf'm_{off}[\1]', line)
            line = re.sub(rf'\bthis->f_{off}\b(?!\s*\[)', f'm_{off}[0]', line)
        out.append(line)
    return out


def throwing_stubs(text):
    """The file with its placeholder callees (stub_*) able to throw: GCC
    gives a call to a static function that cannot throw no landing pad, and
    the destructors' landing pads cover such calls in the original."""
    return re.sub(r'static (\w+\*?) __attribute__\(\(noinline\)\) (stub_[0-9a-f]{8})\((void\* p0[^)]*)\) \{',
                  r'extern "C" void stub_throw(); \1 __attribute__((noinline)) \2(\3) { if (!p0) stub_throw();', text)


MEMBER_CALL = re.compile(r'    (fn|stub)_([0-9a-f]{8})\(\(void\*\)\(\(&a0->f_([0-9a-f]+)\)\)\);')
SIZED_DELETE = re.compile(r'    fn_([0-9a-f]{8})\(\(void\*\)\(a0\), \(int\)\((\d+)\)\);')


def destructor(address, decls, code, calls, pads, inline, hoist=False, peel=True, hidden=1):
    """(decls, code, calls, symbol pattern) of the function as a destructor,
    or None. The lifted function stores a vtable and runs a body; then come,
    each optional: destructors of member objects (calls on &a0->f_N, last
    declared first), vtable stores of base classes with inline destructors,
    the destructor of the first base class with one out of line (a call on
    a0 to the landing pad's last callee), and one more call on the object:
    operator delete, so a deleting destructor (with a size argument: the
    class's own operator delete(void*, unsigned), and the class has that
    size). inline: the destructor inlined into fn_<address>(unsigned)
    instead. hoist: members written through their address reached by
    pointer. peel: trailing calls on members are their destructors.
    hidden: implicit levels above an inline root (see vtable_chain); -1:
    no root class (a deleting destructor without a base)."""
    lines = code.split('\n')
    m = re.match(rf'^void fn_{address:08x}\((unk_{address:08x}_a0)\* a0\) \{{$', lines[0])
    if not m or pads is None:
        return None
    pad = pads[-1] if pads else None
    cls, body = m.group(1), lines[1:-1]
    local = []                                           # declarations of locals come first
    while body and re.fullmatch(r'    [\w* ]+ [tv]\d+;', body[0]):
        local.append(body.pop(0))
    if not body or not VTABLE_STORE.fullmatch(body[0]):
        return None
    vtables = {VTABLE_STORE.fullmatch(body[0]).group(1)}
    end, drop = len(body), set()
    size = deleting = base = None
    def this_call(i):
        c = THIS_CALL.fullmatch(body[i]) if 0 < i < len(body) else None
        return (c.group(1), int(c.group(2), 16)) if c else None
    last = this_call(end - 1)
    sized = SIZED_DELETE.fullmatch(body[end - 1]) if end > 1 else None
    if (last and last[1] != pad) or sized:              # operator delete
        deleting = True
        drop.add(int(sized.group(1), 16) if sized else last[1])
        size = int(sized.group(2)) if sized else None
        end -= 1
    if this_call(end - 1) and this_call(end - 1)[1] == pad:
        base = this_call(end - 1)
        drop.add(base[1])
        end -= 1
    levels = 0
    while end > 1 and VTABLE_STORE.fullmatch(body[end - 1]):     # inline base destructors
        end -= 1
        levels += 1
        vtables.add(VTABLE_STORE.fullmatch(body[end]).group(1))
    members = []                                         # [(offset, (kind, target))], first declared first
    while peel and end > 1 and MEMBER_CALL.fullmatch(body[end - 1]):
        c = MEMBER_CALL.fullmatch(body[end - 1])
        off = int(c.group(3), 16)
        if members and off <= members[-1][0]:            # destroyed last declared first
            return None
        members.append((off, (c.group(1), int(c.group(2), 16))))
        drop.add(int(c.group(2), 16))
        end -= 1
    if base is None and not members and not levels and not deleting or deleting and inline:
        return None
    if not peel and not MEMBER_CALL.fullmatch(body[end - 1]):
        return None                                      # the same as with peel
    inner = [re.sub(r'\ba0\b', 'this', l) for l in body[1:end]]
    if any(re.search(r'\bthis->f_0\b', l) for l in inner):
        return None
    if any(re.search(rf'\bthis->f_{off:x}\b', l) for l in inner for off, _ in members):
        return None                                      # a member object also used as a plain field
    if hoist:
        inner = hoist_members(inner)
        if inner is None:
            return None
    inner = local + inner
    types = []
    parent = None
    if base:
        bname = f'{cls}_base'
        delete = ' static void operator delete(void*, unsigned);' if size is not None else ''
        types.append(f'struct {bname} {{ ~{bname}();{delete} }};')
        if base[0] == 'stub':                            # a local call in the original
            types.append(f'__attribute__((noinline)) {bname}::~{bname}() {{ __asm__ volatile (""); }}')
        parent = bname
        for n in range(levels):
            name = f'{cls}_base{n + 1}'
            types.append(f'struct {name} : {parent} {{ virtual ~{name}() {{}} }};')
            parent = name
    elif (levels or deleting) and hidden >= 0:
        # No base destructor out of line: the last store is a root class
        # with an inline virtual destructor, above an implicit one whose
        # store GCC deletes (see vtable_chain).
        types.append(f'struct {cls}_root {{ virtual ~{cls}_root() {{}} }};')
        parent = f'{cls}_root'
        for n in range(hidden):
            types.append(f'struct {cls}_hidden{n} : {parent} {{ }};')
            parent = f'{cls}_hidden{n}'
        for n in range(levels - 1, 0, -1):
            name = f'{cls}_base{n}'
            types.append(f'struct {name} : {parent} {{ virtual ~{name}() {{}} }};')
            parent = name
        if size is not None:
            return None
    elif size is not None:
        return None
    dtor = [f'    virtual ~{cls}() {{'] + ['    ' + l for l in inner] + ['    }'] if inline else [f'    virtual ~{cls}();']
    out, fields = [], []
    for d in decls:
        if d.startswith(f'struct {cls} {{'):
            fields = [l for l in d.split('\n')[1:-1] if not re.fullmatch(r'    \S.* f_0;', l)]
            if fields and fields[0].startswith('    char pad_0['):
                return None
        elif not (any(re.fullmatch(rf'extern char {v}\[\];', d) for v in vtables)
                  or any(re.search(rf'stub_{x:08x}\b', d) for x in drop)):
            out.append(d)
    for off, (kind, target) in members:
        k = next((j for j, l in enumerate(fields) if l == f'    u8 f_{off:x};'), None)
        if k is None:
            return None
        msize = 1
        pad = re.fullmatch(rf'    char pad_{off + 1:x}\[(\d+)\];', fields[k + 1]) if k + 1 < len(fields) else None
        if pad:
            msize += int(pad.group(1))
            del fields[k + 1]
        mname = f'{cls}_m{off:x}'
        fields[k] = f'    {mname} f_{off:x};'
        types.append(f'struct {mname} {{ ~{mname}(); char pad[{msize}]; }};')
        if kind == 'stub':
            types.append(f'__attribute__((noinline)) {mname}::~{mname}() {{ __asm__ volatile (""); }}')
    if size is not None:
        have = struct_end(fields)
        if have is None or have > size:
            return None
        if have < size:
            fields.append(f'    char pad_{have:x}[{size - have}];')
    head = f'struct {cls} : {parent} {{' if parent else f'struct {cls} {{'
    out += types + ['\n'.join([head] + dtor + fields + ['};'])]
    if inline:
        code = f'void fn_{address:08x}(unsigned p) {{\n    (({cls}*)p)->{cls}::~{cls}();\n}}'
        symbol = rf'\.fn_{address:08x}'
    else:
        code = '\n'.join([f'{cls}::~{cls}() {{'] + inner + ['}'])
        symbol = rf'\._ZN{len(cls)}{cls}D{"0" if deleting else "2"}Ev'
    return out, code, {t: c for t, c in calls.items() if t not in drop}, symbol

def object_destructor(address, decls, code, calls, split, last_inline):
    """(decls, code, calls, symbol pattern) of the function as the
    destructor of a class without a vtable whose first member is an object
    with an inline virtual destructor, or None. The lifted function
    destroys member objects (calls on &a0->f_N, last declared first), then
    the first member: its vtable store, its destructor's body (the first
    split calls on a0), then its base classes' destructors (the other
    calls on a0: inline ones, the last out of line unless last_inline)."""
    lines = code.split('\n')
    m = re.match(rf'^void fn_{address:08x}\((unk_{address:08x}_a0)\* a0\) \{{$', lines[0])
    if not m or lines[-1] != '}':
        return None
    cls, body = m.group(1), lines[1:-1]
    store = [i for i, l in enumerate(body) if VTABLE_STORE.fullmatch(l)]
    if len(store) != 1:
        return None
    members = []                                         # [(offset, (kind, target))], last declared first
    for l in body[:store[0]]:
        c = MEMBER_CALL.fullmatch(l)
        if not c:
            return None
        off = int(c.group(3), 16)
        if off < 4 or members and off >= members[-1][0]:
            return None
        members.append((off, (c.group(1), int(c.group(2), 16))))
    after = [THIS_CALL.fullmatch(l) for l in body[store[0] + 1:]]
    if not after or not all(after) or split > len(after) or split == len(after) and not last_inline:
        return None
    vtable = VTABLE_STORE.fullmatch(body[store[0]]).group(1)
    targets = [(c.group(1), int(c.group(2), 16)) for c in after]
    drop = {t for _, (_, t) in members} | ({targets[-1][1]} if split < len(targets) and not last_inline else set())
    out, fields = [], None
    for d in decls:
        if d.startswith(f'struct {cls} {{'):
            fields = [l for l in d.split('\n')[1:-1] if not re.fullmatch(r'    \S.* f_0;', l)]
        elif not (re.fullmatch(rf'extern char {vtable}\[\];', d)
                  or any(re.search(rf'stub_{x:08x}\b', d) for x in drop)):
            out.append(d)
    if fields is None or fields and fields[0].startswith('    char pad_0['):
        return None
    types = []
    parent = None
    bases = targets[split:]
    for n in range(len(bases) - 1, -1, -1):              # the deepest base first
        kind, target = bases[n]
        name = f'{cls}_n{n}'
        head = f'struct {name} : {parent} {{' if parent else f'struct {name} {{'
        if n == len(bases) - 1 and not last_inline:
            types.append(f'{head} ~{name}(); }};')
            if kind == 'stub':
                types.append(f'__attribute__((noinline)) {name}::~{name}() {{ __asm__ volatile (""); }}')
        else:
            types.append(f'{head} ~{name}() {{ {kind}_{target:08x}((void*)(this)); }} }};')
        parent = name
    oname = f'{cls}_b0'
    inner = ' '.join(f'{k}_{t:08x}((void*)(this));' for k, t in targets[:split])
    head = f'struct {oname} : {parent} {{' if parent else f'struct {oname} {{'
    types.append(f'{head} virtual ~{oname}() {{ {inner} }} }};')
    for off, (kind, target) in members:
        k = next((j for j, l in enumerate(fields) if l == f'    u8 f_{off:x};'), None)
        if k is None:
            return None
        msize = 1
        pad = re.fullmatch(rf'    char pad_{off + 1:x}\[(\d+)\];', fields[k + 1]) if k + 1 < len(fields) else None
        if pad:
            msize += int(pad.group(1))
            del fields[k + 1]
        mname = f'{cls}_m{off:x}'
        fields[k] = f'    {mname} f_{off:x};'
        types.append(f'struct {mname} {{ ~{mname}(); char pad[{msize}]; }};')
        if kind == 'stub':
            types.append(f'__attribute__((noinline)) {mname}::~{mname}() {{ __asm__ volatile (""); }}')
    out += types + ['\n'.join([f'struct {cls} {{', f'    {oname} f_0;', f'    ~{cls}();'] + fields + ['};'])]
    return out, f'{cls}::~{cls}() {{\n}}', {t: c for t, c in calls.items() if t not in drop}, \
        rf'\._ZN{len(cls)}{cls}D2Ev'


def split_args(text, start):
    """The arguments of the call whose '(' is at text[start], and the index
    after its ')'; None if unbalanced."""
    depth, args, cur = 0, [], start + 1
    for i in range(start, len(text)):
        ch = text[i]
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth == 0:
                if text[cur:i].strip():
                    args.append(text[cur:i].strip())
                return args, i + 1
        elif ch == ',' and depth == 1:
            args.append(text[cur:i].strip())
            cur = i + 1
    return None


def as_methods(lines, calls, prefix):
    """Calls whose first argument does not involve the object as member
    function calls on that argument: GCC then evaluates the object first
    (a Havok array's inline destructor calling its allocator, fn_00de2708).
    (lines, declarations) or None if no call qualifies."""
    decls, out, changed = {}, [], False
    for line in lines:
        pos = 0
        while True:
            m = re.compile(r'\bfn_([0-9a-f]{8})\(').search(line, pos)
            if not m:
                break
            target = int(m.group(1), 16)
            sig = calls.get(target)
            parsed = split_args(line, m.end() - 1)
            if sig is None or sig[2] or not parsed or not parsed[0] or 'this' in parsed[0][0]:
                pos = m.end()
                continue
            args, after = parsed
            rtype, types, _ = sig
            name = f'{prefix}_c{target:08x}'
            decls[name] = f'struct {name} {{ {rtype} m({", ".join(types[1:]) or "void"}); }};'
            call = f'(({name}*)({args[0]}))->m({", ".join(args[1:])})'
            line = line[:m.start()] + call + line[after:]
            pos = m.start() + len(call)
            changed = True
        out.append(line)
    if not changed:
        return None
    # A result nothing reads: the method returns void (an unused int
    # result still changes the scheduling).
    text = '\n'.join(out)
    for i, line in enumerate(out):
        m = re.fullmatch(rf'(\s*)(t\d+) = \(\(({prefix}_c[0-9a-f]{{8}})\*\)(.*);', line)
        if m and len(re.findall(rf'\b{m.group(2)}\b', text)) == 2:      # its declaration and this
            out[i] = f'{m.group(1)}(({m.group(3)}*){m.group(4)};'
            decls[m.group(3)] = re.sub(r'\{ \S+ m\(', '{ void m(', decls[m.group(3)])
    return out, list(decls.values())


def member_destructor(made, cls, methods):
    """A destructor whose body works on members only (each top-level
    statement uses one member, &this->f_N, later members first) as those
    members' inline destructors: each member's address is then computed in
    its own register (hkArray members of the Havok classes: fn_00de2708,
    three in fn_00e9e810). methods: calls also as member functions (see
    as_methods), declared throw() when there are several members (the
    original has no cleanup code between them). None if the body does not
    have that form."""
    decls, code, calls, symbol = made
    lines = code.split('\n')
    inner = lines[1:-1]
    local = [l for l in inner if re.fullmatch(r'    \S+ t\d+;', l)]
    rest = [l for l in inner if l not in local]
    statements, i = [], 0
    while i < len(rest):
        j = i + 1
        if rest[i].endswith('{'):
            while j < len(rest) and rest[j] != '    }':
                j += 1
            j += 1
        statements.append(rest[i:j])
        i = j
    groups = []                                          # [(offset, lines)]
    for st in statements:
        text = '\n'.join(st)
        offs = set(re.findall(r'\(&this->f_([0-9a-f]+)\)', text))
        if len(offs) != 1 or re.sub(r'\(&this->f_[0-9a-f]+\)', '', text).count('this'):
            return None
        off = offs.pop()
        if groups and groups[-1][0] == off:
            groups[-1][1].extend(st)
        else:
            groups.append((off, list(st)))
    if not groups or [int(o, 16) for o, _ in groups] != sorted({int(o, 16) for o, _ in groups}, reverse=True):
        return None
    out = list(decls)
    k = next((n for n, d in enumerate(out) if re.match(rf'struct {cls}\b.*\{{', d)), None)
    if k is None:
        return None
    fields = out[k].split('\n')
    types = []
    for off, body_lines in groups:
        mname = f'{cls}_mi{off}'
        n = next((x for x, l in enumerate(fields) if l == f'    u8 f_{off};'), None)
        if n is None:
            return None
        size = 1
        pad = re.fullmatch(rf'    char pad_{int(off, 16) + 1:x}\[(\d+)\];', fields[n + 1]) if n + 1 < len(fields) else None
        if pad:
            size += int(pad.group(1))
            del fields[n + 1]
        fields[n] = f'    {mname} f_{off};'
        body = [l.replace(f'(&this->f_{off})', '(this)') for l in body_lines]
        used = [l for l in local if re.search(rf'\b{l.split()[-1][:-1]}\b', '\n'.join(body))]
        body = used + body
        extra = []
        if methods:
            made_m = as_methods(body, calls, mname)
            if made_m is None:
                return None
            body, extra = made_m
            if len(groups) > 1:
                extra = [re.sub(r'\);\s*\};$', ') throw(); };', x) for x in extra]
        types += extra + ['\n'.join([f'struct {mname} {{', f'    ~{mname}() {{'] + ['    ' + l for l in body]
                                     + ['    }', f'    char pad[{max(size, 4)}];', '};'])]
    out[k] = '\n'.join(fields)
    out[k:k] = types
    return out, f'{lines[0]}\n}}', calls, symbol

def vtable_chain(address, decls, code, hidden):
    """(decls, code, calls, symbol pattern) of a function that only stores
    vtables into its object, as an empty destructor: the first store is the
    class's own, each later one a base class with an inline destructor, the
    last the root. hidden: that many more bases above the root whose
    destructors are implicit; GCC deletes their stores (the next one
    overwrites each through the same register), as in the Havok classes
    under hkBaseObject. Their number changes register allocation."""
    lines = code.split('\n')
    m = re.match(rf'^void fn_{address:08x}\((unk_{address:08x}_a0)\* a0\) \{{$', lines[0])
    body = lines[1:-1]
    if not m or len(body) < 2 or not all(VTABLE_STORE.fullmatch(l) for l in body):
        return None
    cls = m.group(1)
    vtables = {VTABLE_STORE.fullmatch(l).group(1) for l in body}
    types, parent = [f'struct {cls}_root {{ virtual ~{cls}_root() {{}} }};'], f'{cls}_root'
    for n in range(hidden):
        types.append(f'struct {cls}_hidden{n} : {parent} {{ }};')
        parent = f'{cls}_hidden{n}'
    for n in range(len(body) - 2, 0, -1):
        name = f'{cls}_base{n}'
        types.append(f'struct {name} : {parent} {{ virtual ~{name}() {{}} }};')
        parent = name
    out, fields = [], []
    for d in decls:
        if d.startswith(f'struct {cls} {{'):
            fields = [l for l in d.split('\n')[1:-1] if not re.fullmatch(r'    \S.* f_0;', l)]
        elif not any(re.fullmatch(rf'extern char {v}\[\];', d) for v in vtables):
            out.append(d)
    out += types + ['\n'.join([f'struct {cls} : {parent} {{', f'    virtual ~{cls}();'] + fields + ['};'])]
    return out, f'{cls}::~{cls}() {{\n}}', {}, rf'\._ZN{len(cls)}{cls}D2Ev'


class Written:
    """The work files of one run. A file whose text is the same as in the
    last run (build/cls/manifest.json) is not written again, and the files
    of the last run that this one does not make are deleted: on Windows
    opening a file costs about a millisecond, and a run writes tens of
    thousands of them."""

    def __init__(self, folder):
        self.folder, self.texts = folder, {}
        try:
            self.old = json.loads((folder / 'manifest.json').read_text())
        except (OSError, ValueError):
            self.old = {}

    def put(self, path, text):
        digest = hashlib.sha1(text.encode('utf-8')).hexdigest()
        self.texts[path] = text
        if self.old.get(path.name) != digest or not path.exists():
            path.write_text(text, encoding='utf-8', newline='\n')
        self.old[path.name] = digest

    def finish(self):
        names = {p.name for p in self.texts}
        for name in [n for n in self.old if n not in names]:
            del self.old[name]
        for stale in self.folder.glob('*.cpp'):
            if stale.name not in names:
                stale.unlink()
        (self.folder / 'manifest.json').write_text(json.dumps(self.old))


def main():
    orig, functions = Original(), load_functions()
    arity = arity_finder(orig, functions)
    toc_of = toc_bases(orig)
    vtables = {a for addrs in json.loads((BUILD / 'vtables.json').read_text()).values() for a in addrs}
    report = json.loads((ROOT / 'progress' / 'report.json').read_text(encoding='utf-8'))
    matched = {int(f['metadata']['virtualAddress']) for u in report['units'] for f in u.get('functions', [])
               if float(f.get('fuzzyMatchPercent', 0)) == 100.0}
    ours = ROOT / 'config' / 'symbols_cls.txt'                  # this tool's own earlier matches: redo them
    if ours.exists():
        matched -= {int(l.split()[0], 16) for l in ours.read_text().splitlines() if l and not l.startswith('#')}
    WORK.mkdir(parents=True, exist_ok=True)
    written = Written(WORK)
    jobs, info = [], {}
    throwing = set()                                     # constructor variants with callees that can throw
    for address, size in sorted(functions.items()):
        if address in matched or size // 4 > lift.MAX_WORDS or address not in toc_of:
            continue
        words = struct.unpack(f'>{size // 4}I', orig.read(address, size))
        if not any(w >> 26 == 36 and w & 0xFFFF == 0 for w in words):
            continue                                     # no word store at offset 0
        result = lift.lift(address, words, arity)
        if result is None:
            continue
        decls, code, calls = result
        vtable_globals = set()
        for d, name in lift.LAST.globals.items():
            value = struct.unpack('>I', orig.read(toc_of[address] + (d[0] if isinstance(d, tuple) else d), 4))[0]
            if value in vtables:
                vtable_globals.add(name)
        cleanup = any(w >> 26 == 18 and w & 3 == 1 and lift.branch_target(address + 4 * i, w) in UNWIND_RESUME
                      for i, w in enumerate(words))
        if cleanup:
            guesses = [landing_pad_calls(address, words)]
        else:
            # No landing pad to name the base destructor: a trailing call on
            # the object may be it, or operator delete.
            tails = [int(c.group(2), 16) for c in map(THIS_CALL.fullmatch, code.split('\n')) if c][-2:]
            guesses = [[]] + [[t] for t in dict.fromkeys(tails)]
        unread = lift.unread_results(code, calls)
        for u, (dcode, dcalls) in enumerate([(code, calls)] + ([unread] if unread else [])):
            for g, pads in enumerate(guesses):
                for inline, hoist, keep in itertools.product((False, True), repeat=3):
                    for hidden in range(-1, 6):
                        made = destructor(address, decls, dcode, dcalls, pads, inline, hoist, not keep, hidden)
                        if made is None and hidden < 0:
                            continue
                        if made is None or hidden >= 0 and not any('_root' in d for d in made[0]):
                            break                                # the depth only matters under an inline root
                        path = WORK / f'{address:08x}_d{u}{g}{int(inline)}{int(hoist)}{int(keep)}{hidden + 1}.cpp'
                        written.put(path, throwing_stubs(file_text([], made[2], [(address, made[0], made[1])])))
                        jobs.append(path)
                        info[path] = (address, made[0], made[1], made[3], made[2])
                        if inline or hoist:
                            continue
                        for methods in (False, True):
                            mm = member_destructor(made, f'unk_{address:08x}_a0', methods)
                            if mm is None:
                                continue
                            path = WORK / f'{address:08x}_m{u}{g}{int(keep)}{hidden + 1}{int(methods)}.cpp'
                            written.put(path, throwing_stubs(file_text([], mm[2], [(address, mm[0], mm[1])])))
                            jobs.append(path)
                            info[path] = (address, mm[0], mm[1], mm[3], mm[2])
        for split, last_inline in itertools.product(range(4), (False, True)):
            made = object_destructor(address, decls, code, calls, split, last_inline) if cleanup else None
            if made is not None:
                path = WORK / f'{address:08x}_o{split}{int(last_inline)}.cpp'
                written.put(path, throwing_stubs(file_text([], made[2], [(address, made[0], made[1])])))
                jobs.append(path)
                info[path] = (address, made[0], made[1], made[3], made[2])
        for hidden in range(6):
            made = vtable_chain(address, decls, code, hidden)
            if made is not None:
                path = WORK / f'{address:08x}_v{int(hidden)}.cpp'
                written.put(path, file_text([], made[2], [(address, made[0], made[1])]))
                jobs.append(path)
                info[path] = (address, made[0], made[1], made[3], made[2])
        made = constructor(address, decls, code, vtable_globals, calls, cleanup) if vtable_globals else None
        if made is not None and cleanup and '_base' not in made[2] and not any('_base' in d for d in made[0]):
            made = None                                  # a cleanup without a base class: not modelled
        throws = (False, True) if made is not None and cleanup else (False,)
        candidates = [made] + ([base_constructor(address, decls, code, vtable_globals, calls, z) for z in (False, True)]
                               if vtable_globals and not cleanup else [])
        if vtable_globals and not cleanup:
            candidates += [chain_constructor(address, decls, code, vtable_globals, calls, r, h, sp)
                           for r in chain_splits(code, vtable_globals)[:6] for sp in (True, False) for h in range(2)]
            tcode = ternary_tails(code)
            if tcode:
                candidates += [chain_constructor(address, decls, tcode, vtable_globals, calls, r, h, True)
                               for r in chain_splits(tcode, vtable_globals)[:3] for h in range(2)]
        for c, made in enumerate(candidates):
            if made is None:
                continue
            cdecls, ccode, cls, ccalls = made
            forms = [(cdecls, body, ccalls) for body in bodies(ccode)]
            if c >= 3:
                forms = forms[:6]                        # chain constructors: many splits already
            if c == 0:
                member = with_members(cdecls, ccode, cls, ccalls)
                if member is not None:
                    forms.insert(0, member)              # member objects first: the likelier source
                for form_decls, body, form_calls in forms[:4]:
                    for hidden in range(5):
                        rooted = with_root(form_decls, cls, hidden)
                        if rooted is not None:
                            forms.append((rooted, body, form_calls))
                # Sub-objects set word by word as members with inline
                # constructors, with the member objects too.
                for lifted in (False, True):
                    helped = with_helpers(cdecls, ccode, cls, lifted)
                    if helped is None:
                        continue
                    forms += [(helped[0], body, ccalls) for body in bodies(helped[1])[:8]]
                    member = with_members(helped[0], helped[1], cls, ccalls)
                    if member is not None:
                        forms.append(member)
            # With a landing pad, also with callees that can throw: a static
            # placeholder that cannot gets no landing pad (and a tail call).
            for t, (k, (form_decls, body, form_calls)) in itertools.product(throws if c == 0 else (False,),
                                                                           enumerate(forms)):
                path = WORK / (f'{address:08x}_{"t" if t else ""}{k}.cpp' if c == 0 else f'{address:08x}_b{c}_{k}.cpp')
                text = file_text([], form_calls, [(address, form_decls, body)])
                written.put(path, throwing_stubs(text) if t else text)
                jobs.append(path)
                info[path] = (address, form_decls, body, rf'\._ZN{len(cls)}{cls}C2E\w*', form_calls)
                if t:
                    throwing.add(path)
    print(f'{len(jobs)} constructor and destructor variants of {len({i[0] for i in info.values()})} functions')
    if not jobs:
        return
    written.finish()
    # Each variant with the flags its unit's src/cls file will get from
    # config/flags.txt (the Havok units: -fno-strict-aliasing); the work
    # files' own paths match no pattern there.
    units = load_units()
    starts = [u[1] for u in units]
    overrides = load_flags()
    def flags_at(address):
        i = bisect.bisect_right(starts, address) - 1
        unit = units[i][0] if i >= 0 and address < units[i][2] else 'unknown'
        rel = f'src/cls/{short_name(unit)}.cpp'
        return next((f for pattern, f in overrides if fnmatch.fnmatch(rel, pattern)), CFLAGS)
    compiled = compile_all(jobs, {path: flags_at(info[path][0]) for path in jobs}, texts=written.texts)
    found = {}
    for path in jobs:
        obj_path = compiled[path]
        if isinstance(obj_path, str):
            continue
        address, decls, code, symbol, calls = info[path]
        if address in found:
            continue
        obj = Object(obj_path)
        for name, section, start, size in obj.functions():
            if not re.fullmatch(symbol, name):
                continue
            ours = obj.section_bytes(section)[start:start + size]
            fuzzy, exact = compare(ours, orig.read(address, functions[address]), reloc_masks(obj, section, start, size))
            if exact:
                found[address] = (decls, code, calls, name, path in throwing)
    print(f'{len(found)} constructors and destructors match')
    units = load_units()
    starts = [u[1] for u in units]
    groups = defaultdict(list)                           # {(unit, destructors?): items}
    for address, item in sorted(found.items()):
        i = bisect.bisect_right(starts, address) - 1
        unit = units[i][0] if i >= 0 and address < units[i][2] else 'unknown'
        groups[unit, 'C2E' not in item[3], item[4]].append((address,) + item[:4])
    CLS.mkdir(parents=True, exist_ok=True)
    for old in CLS.glob('*.cpp'):
        old.unlink()
    symbols = ['# Generated by tools/classgen.py: address and compiled symbol of constructors',
               '# matched as C++ classes.']
    for (unit, dtors, throws), items in groups.items():
        files = []                                       # [(callees, keep)]
        for address, decls, code, calls, name in items:
            for callees, keep in files:
                if all(callees.get(t, c) == c for t, c in calls.items()):
                    callees.update(calls)
                    keep.append((address, decls, code))
                    break
            else:
                files.append((dict(calls), [(address, decls, code)]))
            symbols.append(f'{address:08x} {name}')
        for n, (callees, keep) in enumerate(files):
            what = 'destructors' if dtors else 'constructors'
            header = [f'// Generated by tools/classgen.py: {what} of unit {unit}, written as',
                      '// C++ classes (names are placeholders until the classes are identified).']
            text = file_text(header, callees, keep)
            name = f'{short_name(unit)}{"_dtor" if dtors else "_eh" if throws else ""}{"" if n == 0 else f"_{n}"}.cpp'
            (CLS / name).write_text(throwing_stubs(text) if dtors or throws else text, encoding='utf-8', newline='\n')
    (ROOT / 'config' / 'symbols_cls.txt').write_text('\n'.join(symbols) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
