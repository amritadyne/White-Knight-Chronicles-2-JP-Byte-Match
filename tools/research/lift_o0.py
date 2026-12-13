"""Decompile functions built at -O0 (frame pointer `mr r31,r1`) into C.

At -O0 GCC keeps every variable in its stack slot and expands each statement
on its own, so the code is close to the source: a store is an assignment, a
branch a goto. This writes one C file per function with a goto for every
branch (GCC lays out -O0 code in source order, so the labels keep the
original's block order), one variable per stack slot (declared in reverse
offset order: GCC gives the first declared local the highest slot), and a
struct per pointer whose members are read.

    python tools/research/lift_o0.py ADDR [ADDR...]    # writes build/o0/fn_ADDR.c
    python tools/research/lift_o0.py --all             # every -O0 function
"""
import os
import re
import struct
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import COMPILER, ROOT, Original, load_functions

OUT = (ROOT / os.environ.get('WKC2_O0OUT', 'build/o0')).resolve()
STUBS = {0xbc8580: 'memcpy', 0xbc80a0: 'memset'}


class Fail(Exception):
    pass


def o0_functions(orig, functions):
    out = []
    for a, s in sorted(functions.items()):
        words = [struct.unpack_from('>I', orig.read(a, s), i)[0] for i in range(0, min(s, 40), 4)]
        if 0x7c3f0b78 in words:
            out.append(a)
    return out


def disassemble(address, size):
    text = subprocess.run([str(COMPILER / 'bin' / 'ppu-lv2-objdump'), '-d', str(ROOT / 'orig' / 'EBOOT.elf'),
                           f'--start-address={address:#x}', f'--stop-address={address + size:#x}'],
                          capture_output=True, text=True).stdout
    out = []
    for line in text.splitlines():
        m = re.match(r'\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} ){4}\s*(\S+)\s*([^#<]*)', line)
        if m:
            ops = [o.strip() for o in m.group(3).strip().split(',')] if m.group(3).strip() else []
            out.append((int(m.group(1), 16), m.group(2), ops))
    return out


# --- expressions ---------------------------------------------------------------

class X:
    """An expression node. k: kind; a: operands."""
    __slots__ = ('k', 'a')

    def __init__(self, k, *a):
        self.k, self.a = k, a

    def __repr__(self):
        return f'{self.k}{self.a}'


def same(a, b):
    return repr(a) == repr(b)


def substitute(e, lv, post):
    """e with loads of lv replaced by post (a new tree, or e itself)."""
    if e.k == 'load' and same(e.a[0], lv):
        return post
    args = tuple(substitute(a, lv, post) if isinstance(a, X) else a for a in e.a)
    if all(n is o for n, o in zip(args, e.a)):
        return e
    return X(e.k, *args)


def divide(e):
    """(mulhw(x, M) >> s) - (x >> 31): x / d, as GCC expands a signed
    division by a constant."""
    a, b = e.a
    # (t << k) - t: t * (2^k - 1), a multiplication GCC synthesized.
    if a.k == '<<' and a.a[0] is b and a.a[1].k == 'const':
        return X('*', b, const((1 << a.a[1].a[0]) - 1))
    if a.k == '>>s' and a.a[0].k == 'mulhi' and a.a[1].k == 'const' and b.k == '>>s' \
            and same(b.a[1], const(31)) and same(b.a[0], a.a[0].a[0]):
        x, m, sh = a.a[0].a[0], a.a[0].a[1].a[0], a.a[1].a[0]
        m = m - (1 << 32) if m >= 1 << 31 else m
        if m > 0:
            d = round((1 << (32 + sh)) / m)
            if d > 1 and -(-(1 << (32 + sh)) // d) == m:
                return X('/s', x, const(d))
    return e


def const(v):
    return X('const', v)


def reg_of(op):
    if not re.fullmatch(r'r\d+', op):
        raise Fail(f'operand {op}')
    return int(op[1:])


def mem_of(op):
    m = re.fullmatch(r'(-?\d+)\((r\d+)\)', op)
    if not m:
        raise Fail(f'memory operand {op}')
    return int(m.group(1)), int(m.group(2)[1:])


LOADS = {'lwz': (4, 'u'), 'lbz': (1, 'u'), 'lhz': (2, 'u'), 'lha': (2, 's'), 'ld': (8, 'u'),
         'lfs': (4, 'f'), 'lfd': (8, 'f')}
STORES = {'stw': 4, 'stb': 1, 'sth': 2, 'std': 8, 'stfs': 4, 'stfd': 8}
BRANCH = {'beq': '==', 'bne': '!=', 'blt': '<', 'bgt': '>', 'ble': '<=', 'bge': '>='}


class Facts:
    """Facts about storage (slots, parameters, members, globals, call results),
    with storages that hold the same value unified (union-find over integer
    nodes), so a member that is assigned a pointer gets that pointer's type.
    A member's key is ('fld', node of the pointer's storage, offset)."""

    def __init__(self):
        self.ids = {}
        self.parent = []
        self.data = []

    def find(self, n):
        while self.parent[n] != n:
            self.parent[n] = self.parent[self.parent[n]]
            n = self.parent[n]
        return n

    def norm(self, k):
        if k[0] == 'fld':
            return ('fld', self.find(k[1]), k[2])
        if k[0] in ('elem', 'pun', 'arr'):
            return (k[0], self.find(k[1])) + tuple(k[2:])
        return k

    def node(self, k):
        if isinstance(k, int):
            return self.find(k)
        k = self.norm(k)
        if k not in self.ids:
            self.ids[k] = len(self.parent)
            self.parent.append(len(self.parent))
            self.data.append({'w': None, 'ptr': False, 'signed': 0, 'float': None, 'addr': False})
        return self.find(self.ids[k])

    canon = node

    def __getitem__(self, k):
        return self.data[self.node(k)]

    def get(self, k):
        k = self.norm(k)
        return self.data[self.find(self.ids[k])] if k in self.ids else None

    def __contains__(self, k):
        return self.norm(k) in self.ids

    def union(self, a, b):
        a = self.find(a) if isinstance(a, int) else self.node(a)
        b = self.find(b) if isinstance(b, int) else self.node(b)
        if a == b:
            return False
        fa, fb = self.data[a], self.data[b]
        if fa['w'] and fb['w'] and fa['w'] != fb['w']:
            return False
        self.parent[b] = a
        fa['w'] = fa['w'] or fb['w']
        fa['ptr'] = fa['ptr'] or fb['ptr']
        fa['signed'] += fb['signed']
        fa['float'] = fa['float'] or fb['float']
        fa['addr'] = fa['addr'] or fb['addr']
        fa['vptr'] = fa.get('vptr') or fb.get('vptr')
        fa['elem'] = fa.get('elem') or fb.get('elem')
        fa['idxd'] = fa.get('idxd') or fb.get('idxd')
        return True

    def close(self):
        """Members of unified structs are unified too."""
        for _ in range(50):
            changed = False
            groups = defaultdict(list)
            for k, n in list(self.ids.items()):
                if k[0] in ('fld', 'elem', 'pun', 'arr'):
                    groups[self.norm(k)].append(n)
            for g, ns in groups.items():
                for n in ns[1:]:
                    if self.union(ns[0], n):
                        changed = True
                if g not in self.ids:
                    self.ids[g] = self.find(ns[0])
            if not changed:
                return

    @property
    def raw(self):
        return list(self.ids)


class Lifter:
    def __init__(self, address, insns, functions):
        self.address = address
        self.insns = insns
        self.functions = functions
        self.facts = Facts()
        self.params = {}            # index: width
        self.stmts = []
        self.callees = {}           # name: [arg kinds], return kind
        self.labels = set()
        self.ret_kind = None
        self.larr = set()       # slots holding local arrays
        self.fpcalls = {}       # name: (function pointer, its storage key)
        self.temp_slots = set() # slots of temporaries folded into expressions
        self.vzero = set()      # slots of 16-byte-aligned arrays (zeroed with vector stores)

    # -- storage keys ----------------------------------------------------------
    def sid(self, e):
        """The struct a pointer value points to, named after where the pointer is kept."""
        if e.k == 'load':
            return self.key(e.a[0])
        if e.k == 'call':
            return ('ret', e.a[0])
        raise Fail(f'pointer of kind {e.k}')

    def key(self, lv):
        if lv.k == 'slot':
            return ('slot', lv.a[0])
        if lv.k == 'param':
            return ('param', lv.a[0])
        if lv.k == 'glob':
            return ('glob', lv.a[0], lv.a[1])
        if lv.k == 'fld':
            return ('fld', self.facts.node(self.sid(lv.a[0])), lv.a[1])
        if lv.k == 'pun':
            return ('pun', self.facts.node(self.key(lv.a[0])), lv.a[1])
        if lv.k == 'lidx':
            return ('slot', lv.a[0])
        if lv.k == 'idx':
            p = lv.a[0]
            if p.k == 'toc':
                return ('garr', p.a[0], lv.a[3])
            return ('arr', self.facts.node(self.key(p.a[0]) if p.k == 'load' else ('ret', p.a[0])), lv.a[3])
        raise Fail(f'lvalue {lv.k}')

    def index_of(self, e):
        """(index, scale) of a scaled index expression. A sign-extended index is
        an int; one added in 32 bits is unsigned."""
        signed = e.k == 'sext'
        r = self.index_of1(e.a[0] if signed else e)
        if r is not None:
            self.vote(r[0], signed)
            self.vote(r[0], signed)
        return r

    def index_of1(self, e):
        if e.k == '<<' and e.a[1].k == 'const':
            return e.a[0], 1 << e.a[1].a[0]
        if e.k == '*' and e.a[1].k == 'const':
            return e.a[0], e.a[1].a[0]
        if e.k in ('load', 'prom', 'call'):
            return e, 1
        if e.k in ('+', '-') and e.a[1].k == 'const':
            return e, 1
        if e.k in ('^', '&', '|', '>>u', '>>s', '+', '-'):
            return e, 1
        return None

    def mark_elem(self, p):
        if p.k == 'toc':
            return
        f = self.facts[self.key(p.a[0]) if p.k == 'load' else ('ret', p.a[0])]
        f['idxd'] = True

    def note(self, lv, width, kind):
        f = self.facts[self.key(lv)]
        if f['w'] not in (None, width):
            raise Fail(f'{self.key(lv)} read as {f["w"]} and {width} bytes')
        f['w'] = width
        if kind == 'f':
            f['float'] = width
        elif kind == 's':
            f['signed'] += 1

    def mark_ptr(self, e):
        """e is used as a pointer (dereferenced)."""
        if e.k == 'load':
            self.facts[self.key(e.a[0])]['ptr'] = True
        elif e.k == 'call':
            self.facts[('ret', e.a[0])]['ptr'] = True
        else:
            raise Fail(f'dereference of {e.k}')

    def vote_deep(self, e, signed):
        if e.k in ('+', '-', '*'):
            for x in e.a:
                self.vote_deep(x, signed)
        elif e.k != 'const':
            self.vote(e, signed)

    def vote(self, e, signed):
        while e.k in ('zext', 'sext'):
            e = e.a[0]
        if e.k == 'load':
            self.facts[self.key(e.a[0])]['signed'] += 1 if signed else -1
        elif e.k == 'call':
            self.facts[('ret', e.a[0])]['signed'] += 1 if signed else -1

    # -- memory ----------------------------------------------------------------
    def lvalue(self, base, off):
        """The lvalue of a memory operand off(base)."""
        if base == 31:
            if off >= self.frame + 48:
                i = (off - self.frame - 48) // 8
                return X('param', i)
            return X('slot', off)
        b = self.r.get(base)
        if b is None:
            raise Fail(f'r{base} unknown as a base')
        if b.k == 'toc':
            return X('glob', b.a[0], off)
        if b.k == '+' or (b.k == 'zext' and b.a[0].k == '+' and b.a[0].a[1].k != 'const'):
            sim = b.k == 'zext'
            x, y = b.a[0].a if sim else b.a
            for P, I in (((y, x), (x, y)) if sim else ((x, y), (y, x))):
                if not sim and P.k == 'addr' and P.a[0].k == 'slot':
                    ix = self.index_of(I)
                    if ix is None:
                        continue
                    i, scale = ix
                    so = P.a[0].a[0] + off
                    self.facts[('slot', so)]['addr'] = True
                    self.larr.add(so)
                    return X('lidx', so, i, scale)
                if not sim and P.k != 'toc':
                    if P.k != 'zext':
                        continue
                    P = P.a[0]
                if P.k not in ('load', 'call', 'toc'):
                    continue
                ix = self.index_of(I)
                if ix is None:
                    continue
                i, scale = ix
                if sim or P.k == 'toc':
                    self.mark_elem(P)
                else:
                    # Added in 64 bits: an array member of a struct.
                    self.mark_ptr(P)
                return X('idx', P, i, scale, off)
            raise Fail('indexed address of unknown shape')
        if b.k == 'zext' and b.a[0].k == '+' and b.a[0].a[1].k == 'const' and b.a[0].a[0].k == '+' \
                and b.a[0].a[0].a[1].k != 'const':
            x, y = b.a[0].a[0].a
            c = b.a[0].a[1]
            for P, I in ((y, x), (x, y)):
                if P.k not in ('load', 'call'):
                    continue
                ix = self.index_of1(I)
                if ix is None or ix[1] != 1:
                    continue
                self.vote(I, False)
                self.mark_elem(P)
                return X('idx', P, X('+', I, c), 1, off)
            raise Fail('indexed address plus constant of unknown shape')
        if b.k == 'zext':
            p = b.a[0]
            if p.k == '+' and p.a[1].k == 'const' and p.a[0].k in ('load', 'call'):
                # *(T*)&p->member: a cast pointer GCC does not fold back.
                self.mark_ptr(p.a[0])
                inner = X('fld', p.a[0], p.a[1].a[0])
                self.facts[self.key(inner)]
                return X('pun', inner, off)
            if p.k == 'addr' and p.a[0].k in ('slot', 'param', 'glob', 'fld'):
                return X('pun', p.a[0], off)
            if p.k == 'toc':
                # A global read through a pointer of another type.
                g = X('glob', p.a[0], 0)
                self.facts[self.key(g)]
                return X('pun', g, off)
            self.mark_ptr(p)
            return X('fld', p, off)
        raise Fail(f'base of kind {b.k}')

    # -- statements ------------------------------------------------------------
    def flush_call(self):
        if self.pending is not None:
            c = self.pending
            self.pending = None
            if not getattr(c, 'used', False):
                self.stmts.append(('expr', c))

    def emit(self, s):
        if self.pending is not None and any(isinstance(x, X) and self.uses_pending(x) for x in self.flat(s)):
            self.pending = None
        self.flush_call()
        self.stmts.append(s)

    def flat(self, s):
        for x in s:
            if isinstance(x, tuple):
                yield from self.flat(x)
            else:
                yield x

    def uses_pending(self, e):
        if self.pending is None:
            return False
        stack = [e]
        while stack:
            x = stack.pop()
            if x is self.pending:
                return True
            stack.extend(a for a in x.a if isinstance(a, X))
        return False

    def run(self):
        ins = self.insns
        # Prologue.
        a, m, o = ins[0]
        if m != 'stdu' or o[0] != 'r1':
            raise Fail('prologue')
        self.frame = -mem_of(o[1])[0]
        i = 1
        while ins[i][1] != 'mr' or ins[i][2] != ['r31', 'r1']:
            if ins[i][1] not in ('mflr', 'std', 'stfd'):
                raise Fail(f'prologue {ins[i][1]}')
            if ins[i][1] == 'std' and ins[i][2][0] not in ('r31', 'r0') and int(ins[i][2][0][1:]) < 14:
                raise Fail('saves other registers')
            i += 1
        i += 1
        # Epilogue: ld r11,0(r1) ... blr at the end.
        e = next((j for j in range(len(ins) - 1, -1, -1) if ins[j][1] == 'ld' and ins[j][2] == ['r11', '0(r1)']), None)
        if e is None or ins[-1][1] != 'blr':
            raise Fail('epilogue')
        if sum(1 for x in ins if x[1] == 'blr') != 1:
            raise Fail('several returns')
        self.end = ins[e][0]
        targets = set()
        for a, m, o in ins:
            if m in BRANCH or m == 'b':
                t = int(o[-1], 16)
                targets.add(t)
        self.labels = targets
        self.r = {3 + k: X('arg', k) for k in range(8)}
        self.fr = {1 + k: X('farg', k) for k in range(13)}
        self.cr = None
        self.r3_at, self.r3_set, self.f1_set = 0, False, False
        self.pending = None
        self.ret_slot = None
        # Return-value slot: `lwz r0,R(r31); mr r3,r0` right before the epilogue,
        # at a label.
        if e >= 2 and ins[e - 1][1:] == ('mr', ['r3', 'r0']) and ins[e - 2][1] == 'lwz' \
                and ins[e - 2][2][1].endswith('(r31)') and ins[e - 2][0] in targets:
            self.ret_slot = mem_of(ins[e - 2][2][1])[0]
        rlen, rkind = 2, 'u'
        # A signed one: `lwz r9,R(r31); extsw r0,r9; mr r3,r0`.
        if self.ret_slot is None and e >= 3 and ins[e - 1][1:] == ('mr', ['r3', 'r0']) \
                and ins[e - 2][1:] == ('extsw', ['r0', 'r9']) and ins[e - 3][1] == 'lwz' \
                and ins[e - 3][2][0] == 'r9' and ins[e - 3][2][1].endswith('(r31)') and ins[e - 3][0] in targets:
            self.ret_slot = mem_of(ins[e - 3][2][1])[0]
            rlen, rkind = 3, 's'
        body_end = e
        if self.ret_slot is not None:
            body_end = e - rlen
        j = i
        while j < body_end:
            a, m, o = ins[j]
            if a in targets:
                self.emit(('label', a))
                self.r = {}
                self.fr = {}
            self.cur = j
            sw = self.switch_at(ins, j) or self.copy_at(ins, j) or self.wcopy_at(ins, j)
            if sw:
                j = sw
                continue
            self.step(a, m, o, ins, j)
            j += 1
        if self.ret_slot is not None:
            self.emit(('label', ins[e - rlen][0]))
            self.ret_kind = rkind
        else:
            if self.end in targets:
                self.emit(('label', self.end))
            # The value in r3 (or f1) is the return value, if any was set since the last statement.
            v = self.r.get(3)
            if v is not None and v.k not in ('arg',) and self.r3_at == len(self.stmts) and self.r3_set:
                if v.k == 'zext':
                    self.ret_kind = 'u'
                    self.emit(('return', v.a[0]))
                elif v.k == 'sext':
                    self.ret_kind = 's'
                    self.emit(('return', v.a[0]))
                else:
                    self.ret_kind = 'w'
                    self.emit(('return', v))
            elif self.fr.get(1) is not None and self.fr[1].k != 'farg' and self.f1_set:
                self.ret_kind = 'f'
                self.emit(('return', self.fr[1]))
            else:
                self.flush_call()
        self.fold_switch_trees()
        self.fold_ternaries()
        return self

    def fold_ternaries(self):
        """`if (c) goto A; T = x; goto B; A: T = y; B:` with T read once
        afterwards: the temporary of `c ? y : x`."""
        st = self.stmts
        i = 0
        while i + 5 < len(st):
            a, b, c, d, e, f = st[i:i + 6]
            if not (a[0] == 'if' and b[0] == 'assign' and c[0] == 'goto' and d == ('label', a[2])
                    and e[0] == 'assign' and f == ('label', c[1]) and b[1].k == 'slot' and same(b[1], e[1])
                    and len(b) == 3 and len(e) == 3):
                i += 1
                continue
            lv = b[1]
            uses = [k for k, t in enumerate(st) if k not in (i + 1, i + 4) and self.reads_slot(t, lv)]
            refs = sum(1 for t in st if t[0] in ('goto', 'if') and t[-1] in (a[2], c[1]))
            writes = sum(1 for t in st if t[0] == 'assign' and same(t[1], lv))
            if len(uses) != 1 or uses[0] <= i + 5 or refs != 2 or writes != 2:
                i += 1
                continue
            cond = X('tern', a[1], e[2], b[2])        # c ? y : x
            k = uses[0]
            st[k] = tuple(substitute(x, lv, cond) if isinstance(x, X) else
                          (tuple(substitute(y, lv, cond) if isinstance(y, X) else y for y in x)
                           if isinstance(x, tuple) else x) for x in st[k])
            st[i:i + 6] = []
            self.temp_slots.add(lv.a[0])

    def reads_slot(self, t, lv):
        stack = [x for x in self.flat(t) if isinstance(x, X)]
        if t[0] == 'assign':
            stack = [t[2]] + ([t[1]] if t[1].k != 'slot' else [])
        while stack:
            x = stack.pop()
            if x.k == 'load' and same(x.a[0], lv):
                return True
            stack.extend(y for y in x.a if isinstance(y, X))
        return False

    def fold_switch_trees(self):
        """`S = v` then a tree of compares of S with constants (GCC's binary
        search over the cases): a switch on v."""
        st = self.stmts

        def is_s(x, so):
            return x.k == 'load' and x.a[0].k == 'slot' and x.a[0].a[0] == so

        i = 0
        while i < len(st):
            s0 = st[i]
            if s0[0] != 'assign' or s0[1].k != 'slot' or len(s0) > 3:
                i += 1
                continue
            so = s0[1].a[0]
            j = i + 1
            cases, internal, outs, ifs = [], set(), [], 0
            while j < len(st) and st[j][0] in ('if', 'goto', 'label'):
                t = st[j]
                if t[0] == 'label':
                    internal.add(t[1])
                elif t[0] == 'goto':
                    outs.append(t[1])
                else:
                    op, x, y, signed = t[1]
                    if op == 'bool' or not is_s(x, so) or y.k != 'const':
                        break
                    ifs += 1
                    if op == '==':
                        cases.append((y.a[0], t[2]))
                    else:
                        outs.append(('tree', t[2]))
                j += 1
            while j > i + 1 and st[j - 1][0] == 'label':
                j -= 1
            if ifs < 3 or not st[j - 1][0] == 'goto':
                i += 1
                continue
            # Tree branches go to labels inside; the rest go to one default.
            region = st[i + 1:j]
            labs = {t[1] for t in region if t[0] == 'label'}
            dflt = {o for o in outs if not isinstance(o, tuple) and o not in labs}
            tree_ok = all(o[1] in labs for o in outs if isinstance(o, tuple))
            reads = 0
            for t in st:
                stack = [x for x in self.flat(t) if isinstance(x, X)]
                while stack:
                    x = stack.pop()
                    if is_s(x, so):
                        reads += 1
                    stack.extend(a for a in x.a if isinstance(a, X))
            outside = any(t[0] in ('goto', 'if') and t[-1] in labs and not (i < k < j)
                          for k, t in enumerate(st))
            if len(dflt) != 1 or not tree_ok or reads != ifs or outside or not cases \
                    or any(c[1] in labs for c in cases):
                i += 1
                continue
            st[i:j] = [('switch', s0[2], cases, dflt.pop())]
            self.switch_slots = getattr(self, 'switch_slots', set()) | {so}
            i += 1

    def wcopy_at(self, ins, j):
        """`lwz r0,a+k(rS); stw r0,b+k(rD)` for k = 0, 4, ..., with rS not
        reloaded: a copy of an aligned object (memcpy). Returns the index after it."""
        k, n = j, 0
        a0 = b0 = src = dst = None
        while k + 1 < len(ins) and ins[k][1] == 'lwz' and ins[k + 1][1] == 'stw' and ins[k][2][0] == 'r0' \
                and ins[k + 1][2][0] == 'r0' and (k == j or ins[k][0] not in self.labels) \
                and ins[k + 1][0] not in self.labels:
            lo, lb = mem_of(ins[k][2][1])
            so, sb = mem_of(ins[k + 1][2][1])
            if lb == 31 or (src is not None and (lb, sb) != (src, dst)):
                break
            if a0 is None:
                a0, b0, src, dst = lo, so, lb, sb
            if lo != a0 + n or so != b0 + n:
                break
            n += 4
            k += 2
        if n < 8:
            return None
        S = self.r.get(src)
        if S is None or S.k != 'zext' or S.a[0].k not in ('load', 'call'):
            return None
        sp = S.a[0]
        self.mark_ptr(sp)
        for t in range(0, n, 4):
            self.note(X('fld', sp, a0 + t), 4, 'u')
        sx = X('addr', X('fld', sp, a0)) if a0 else sp
        if dst == 31:
            lv = self.lvalue(31, b0)
            self.facts[self.key(lv)]['addr'] = True
            for t in range(0, n, 4):
                self.note(self.lvalue(31, b0 + t), 4, 'u')
            dx = X('addr', lv)
        else:
            D = self.r.get(dst)
            if D is None or D.k != 'zext' or D.a[0].k not in ('load', 'call'):
                return None
            self.mark_ptr(D.a[0])
            for t in range(0, n, 4):
                self.note(X('fld', D.a[0], b0 + t), 4, 'u')
            dx = X('addr', X('fld', D.a[0], b0)) if b0 else D.a[0]
        self.emit(('copy', dx, sx, n))
        self.r = {}
        return k

    def copy_at(self, ins, j):
        """Byte loads from k(rS) and byte stores to k(rD) for k = 0..n-1, one
        to four at a time: a copy of n bytes (memcpy of an unaligned object).
        Returns the index after it."""
        k, n = j, 0
        src = dst = None
        while True:
            g = 0
            while g < 4 and k + g < len(ins) and ins[k + g][1] == 'lbz' and (k + g == j or ins[k + g][0] not in self.labels):
                g += 1
            if g == 0 or k + 2 * g > len(ins):
                break
            ok = True
            for t in range(g):
                lo, lb = mem_of(ins[k + t][2][1])
                st = ins[k + g + t]
                if st[1] != 'stb' or st[2][0] != ins[k + t][2][0] or st[0] in self.labels:
                    ok = False
                    break
                so, sb = mem_of(st[2][1])
                if lo != n + t or so != n + t or (src is not None and (lb, sb) != (src, dst)) or lb == 31 or sb == 31:
                    ok = False
                    break
                src, dst = lb, sb
            if not ok:
                break
            n += g
            k += 2 * g
        if n < 2:
            return None
        S, D = self.r.get(src), self.r.get(dst)
        if S is None or D is None or S.k != 'zext' or D.k != 'zext':
            return None
        for P in (S.a[0], D.a[0]):
            if P.k == 'addr':
                self.facts[self.key(P.a[0])]['addr'] = True
            elif P.k == '+':
                for q in P.a:
                    if q.k in ('load', 'call') and self.is_int_ptr(q):
                        self.mark_elem(q)
            elif P.k in ('load', 'call'):
                self.mark_elem(P)
        self.emit(('copy', D.a[0], S.a[0], n))
        self.r = {}
        return k

    def is_int_ptr(self, q):
        """q is a pointer added to an integer: a parameter or a load not
        otherwise known as an integer index."""
        return q.k == 'load' and q.a[0].k == 'param'

    def switch_at(self, ins, j):
        """`stw rV,S(r31)` then compares of S with constants and a branch to the
        default: a switch, S being GCC's copy of the value. Returns the index
        after it."""
        a, m, o = ins[j]
        if m != 'stw' or not o[1].endswith('(r31)'):
            return None
        slot = o[1]
        k = j + 1
        cases = []
        while k + 2 < len(ins) and ins[k][1] == 'lwz' and ins[k][2][1] == slot and ins[k + 1][1] == 'cmpwi' \
                and ins[k + 1][2][1] == ins[k][2][0] and ins[k + 2][1] == 'beq' and ins[k + 1][0] not in self.labels \
                and ins[k][0] not in self.labels:
            cases.append((int(ins[k + 1][2][2], 0), int(ins[k + 2][2][1], 16)))
            k += 3
        if len(cases) < 1 or k >= len(ins) or ins[k][1] != 'b' or ins[k][0] in self.labels:
            return None
        # S must not be read anywhere else.
        reads = sum(1 for x in ins if x[1] in LOADS and len(x[2]) > 1 and x[2][1] == slot)
        if reads != len(cases):
            return None
        v = self.r.get(reg_of(o[0]))
        if v is None:
            raise Fail('switch value unknown')
        self.emit(('switch', v, cases, int(ins[k][2][0], 16)))
        self.r = {}
        return k + 1

    def val(self, n):
        v = self.r.get(n)
        if v is None:
            raise Fail(f'r{n} read before it is set')
        if v.k == 'arg':
            raise Fail(f'argument register r{n} read in the body')
        return v

    def fval(self, n):
        v = self.fr.get(n)
        if v is None or v.k == 'farg':
            raise Fail(f'f{n} read before it is set')
        return v

    def step(self, a, m, o, ins, j):
        n0 = len(self.stmts)
        self.step1(a, m, o, ins, j)
        bl = m in ('bl', 'bctrl')
        if not bl and o and o[0] == 'r3':
            self.r3_set = True
        if len(self.stmts) != n0 or bl:
            self.r3_set = not bl and o and o[0] == 'r3'
        self.r3_at = len(self.stmts)
        if not bl and o and o[0] == 'f1':
            self.f1_set = True
        elif len(self.stmts) != n0 or bl:
            self.f1_set = False

    def step1(self, a, m, o, ins, j):
        r = self.r
        if m == 'nop' or (m == 'ld' and o == ['r2', '40(r1)']):
            return
        if m == 'mr' and len(o) == 2:
            d, s = reg_of(o[0]), reg_of(o[1])
            if d == 31 or s == 1:
                raise Fail('frame register')
            v = r.get(s)
            if v is None:
                raise Fail(f'r{s} read before it is set')
            if v.k == 'arg':
                self.argmove = (d, v.a[0])
            r[d] = v
            return
        if m in ('lwzx', 'lbzx', 'lhzx', 'stwx', 'stbx', 'sthx'):
            r[99] = X('+', self.val(reg_of(o[1])), self.val(reg_of(o[2])))
            m, o = m[:-1], [o[0], '0(r99)']
        if m == 'lwz' and j + 1 < len(ins) and ins[j + 1][1:] == ('mtctr', [o[0]]) and o[1] == '0(' + o[1][2:]:
            fp = self.r.get(reg_of(o[1][2:-1]))
            if fp is None or fp.k != 'zext' or fp.a[0].k not in ('load', 'call'):
                raise Fail('indirect call through an unknown pointer')
            self.ctr = fp.a[0]
            return
        if m == 'mtctr':
            return
        if m == 'vxor' and o[1] == o[2]:
            return
        if m == 'stvx':
            # A zeroed 16-byte-aligned local: the vector stores of memset.
            b = self.val(reg_of(o[2])) if o[1] == 'r0' else self.val(reg_of(o[1]))
            k = 0 if o[1] == 'r0' else self.val(reg_of(o[2]))
            if k != 0:
                if k.k != 'const':
                    raise Fail('vector store at a variable offset')
                k = k.a[0]
            if b.k != 'zext' or b.a[0].k != 'addr' or b.a[0].a[0].k != 'slot':
                raise Fail('vector store of unknown shape')
            so = b.a[0].a[0].a[0]
            last = self.stmts[-1] if self.stmts and self.pending is None else None
            if last and last[0] == 'vzero' and last[1] == so and last[2] == k:
                self.stmts[-1] = ('vzero', so, k + 16)
            elif k == 0:
                self.facts[('slot', so)]['addr'] = True
                self.vzero.add(so)
                self.emit(('vzero', so, 16))
            else:
                raise Fail('vector store not in a run')
            return
        if m == 'std' and o == ['r2', '40(r1)']:
            return
        if m == 'lwz' and o[0] == 'r2':
            return
        if m == 'bctrl':
            fp = self.ctr
            key = self.key(fp.a[0]) if fp.k == 'load' else ('ret', fp.a[0])
            f = self.facts[key]
            name = f'FP{len(self.fpcalls)}'
            self.fpcalls[name] = (fp, key)
            f['fn'] = True
            return self.call(name, ins, j)
        if m in LOADS:
            width, kind = LOADS[m]
            d = o[0]
            off, b = mem_of(o[1])
            if b == 2 and m == 'lwz':
                r[reg_of(d)] = X('toc', off)
                return
            lv = self.lvalue(b, off)
            if lv.k == 'param':
                self.params.setdefault(lv.a[0], (width, kind))
            self.note(lv, width, kind)
            v = X('load', lv, width, kind)
            if kind == 'f':
                self.fr[int(d[1:])] = v
            else:
                r[reg_of(d)] = v
            return
        if m in STORES:
            width = STORES[m]
            off, b = mem_of(o[1])
            if m in ('stfs', 'stfd'):
                v = self.fr.get(int(o[0][1:]))
                if v is None:
                    raise Fail('float register unknown')
                kind = 'f'
            else:
                v = r.get(reg_of(o[0]))
                if v is None:
                    raise Fail(f'{o[0]} stored before it is set')
                kind = 'u'
            lv = self.lvalue(b, off)
            if lv.k == 'param' and v.k in ('arg', 'farg'):
                self.params[lv.a[0]] = (width, kind if m in ('stfs', 'stfd') else 'u')
                self.note(lv, width, kind)
                return
            if v.k in ('arg', 'farg'):
                raise Fail('argument register stored into a local')
            if v.k == '+' and v.a[1].k == 'const' and v.a[1].a[0] in (1, -1) and v.a[0].k == 'load' \
                    and same(v.a[0].a[0], lv):
                post = X('post', lv, v.a[1].a[0])
                hit = False
                for k, rv in list(r.items()):
                    if k == reg_of(o[0]) or rv is v.a[0]:
                        continue
                    nv = substitute(rv, lv, post)
                    if nv is not rv:
                        r[k] = nv
                        hit = True
                if hit:
                    self.note(lv, width, kind)
                    self.emit(('assign', lv, v, post))
                    return
            if lv.k == 'slot' and lv.a[0] == self.ret_slot:
                self.note(lv, width, kind)
                self.emit(('return', v))
                # A return jumps to the return label, or falls into it.
                nxt = ins[j + 1] if j + 1 < len(ins) else None
                if nxt and nxt[1] == 'b':
                    self.skip_branch = nxt[0]
                return
            self.note(lv, width, kind)
            if v.k in ('addr', 'toc'):
                self.facts[self.key(lv)]['vptr'] = True
            if v.k in ('load', 'call'):
                vk = self.key(v.a[0]) if v.k == 'load' else ('ret', v.a[0])
                fv = self.facts[vk]
                if fv['w'] in (None, width):
                    self.facts.union(self.key(lv), vk)
            # Constant stores through one base register that was not computed
            # again: one statement (a cleared struct).
            breg = r.get(b) if b != 31 else None
            if v.k == 'const' and v.a[0] == 0 and breg is not None and breg.k == 'zext' and lv.k == 'fld' \
                    and self.stmts and self.pending is None:
                last = self.stmts[-1]
                if last[0] == 'zero' and last[1] is breg and last[3] == off:
                    self.stmts[-1] = ('zero', breg, last[2], off + width, last[4] + (lv,))
                    return
                if last[0] == 'assign' and getattr(self, 'last_base', None) is breg and last[2].k == 'const' \
                        and last[2].a[0] == 0 and last[1].k == 'fld' and last[1].a[1] + self.last_w == off:
                    self.stmts[-1] = ('zero', breg, last[1].a[1], off + width, (last[1], lv))
                    return
            self.last_base, self.last_w = breg, width
            self.emit(('assign', lv, v))
            return
        if m == 'li':
            r[reg_of(o[0])] = const(int(o[1], 0))
            return
        if m == 'lis':
            r[reg_of(o[0])] = const((int(o[1], 0) << 16) & 0xffffffff)
            return
        if m == 'ori' and o[1] == o[0] and r.get(reg_of(o[1])) is not None and r[reg_of(o[1])].k == 'const':
            r[reg_of(o[0])] = const(r[reg_of(o[1])].a[0] | int(o[2], 0))
            return
        if m == 'addi':
            d, s, k = reg_of(o[0]), reg_of(o[1]), int(o[2], 0)
            if s == 31:
                lv = self.lvalue(31, k)
                self.facts[self.key(lv)]['addr'] = True
                r[d] = X('addr', lv)
                return
            v = self.val(s)
            if v.k == 'toc':
                r[d] = X('addr', X('glob', v.a[0], k))
                return
            if v.k == '+' and v.a[1].k == 'const' and getattr(self, 'last_addis', None) == ins[j - 1][0]:
                c = (v.a[1].a[0] + k) & 0xffffffff
                c = c - (1 << 32) if c >= 1 << 31 else c
                r[d] = X('+', v.a[0], const(c))
                return
            r[d] = X('+', v, const(k))
            return
        if m == 'clrldi' and o[2] == '32':
            v = self.val(reg_of(o[1]))
            r[reg_of(o[0])] = X('zext', v)
            return
        if m == 'extsw':
            r[reg_of(o[0])] = X('sext', self.val(reg_of(o[1])))
            return
        if m in ('add', 'subf', 'mullw', 'and', 'or', 'xor', 'slw', 'srw', 'sraw', 'divw', 'divwu'):
            x, y = self.val(reg_of(o[1])), self.val(reg_of(o[2]))
            op = {'add': '+', 'mullw': '*', 'and': '&', 'or': '|', 'xor': '^', 'slw': '<<', 'srw': '>>u',
                  'sraw': '>>s', 'divw': '/s', 'divwu': '/u'}.get(m)
            if m == 'subf':
                r[reg_of(o[0])] = divide(X('-', y, x))
                if r[reg_of(o[0])].k == '/s':
                    self.vote_deep(r[reg_of(o[0])].a[0], True)
            else:
                r[reg_of(o[0])] = X(op, x, y)
            return
        if m in ('mulhw', 'mulhwu'):
            x, y = self.val(reg_of(o[1])), self.val(reg_of(o[2]))
            if y.k != 'const':
                raise Fail('high multiply by a variable')
            r[reg_of(o[0])] = X('mulhi' + m[5:], x, y)
            return
        if m == 'mulli':
            r[reg_of(o[0])] = X('*', self.val(reg_of(o[1])), const(int(o[2], 0)))
            return
        if m in ('rlwinm', 'clrlwi', 'slwi', 'srwi', 'rotlwi'):
            d, v = reg_of(o[0]), self.val(reg_of(o[1]))
            if m == 'clrlwi':
                sh, mb, me = 0, int(o[2]), 31
            elif m == 'slwi':
                n = int(o[2]); sh, mb, me = n, 0, 31 - n
            elif m == 'srwi':
                n = int(o[2]); sh, mb, me = 32 - n, n, 31
            elif m == 'rotlwi':
                r[d] = X('rot', v, const(int(o[2])))
                return
            else:
                sh, mb, me = int(o[2]), int(o[3]), int(o[4])
            if sh == 0 and me == 31 and mb in (24, 16) and self.narrow(v) == 32 - mb:
                r[d] = X('prom', v)                  # u8/u16 promoted to int: implicit
                return
            if sh == 0 and me == 31 and mb in (24, 16):
                r[d] = X('cast', 'u8' if mb == 24 else 'u16', v)
                return
            if mb <= me:
                mask = ((1 << (32 - mb)) - 1) ^ ((1 << (31 - me)) - 1)
            else:
                raise Fail('rlwinm wrapping mask')
            if sh == 0:
                r[d] = X('&', v, const(mask))
            elif mb == 0 and me == 31 - sh:
                r[d] = X('<<', v, const(sh))
            elif me == 31 and mb == 32 - sh:
                r[d] = X('>>u', v, const(32 - sh))
                if v.k == 'mulhiu':
                    m, n = v.a[1].a[0], 32 - sh
                    dv = round((1 << (32 + n)) / m)
                    if dv > 1 and -(-(1 << (32 + n)) // dv) == m:
                        r[d] = X('/u', v.a[0], const(dv))
            elif me == 31 - sh:
                r[d] = X('&', X('<<', v, const(sh)), const(mask))
            else:
                raise Fail('rlwinm rotate')
            return
        if m == 'addze':
            v = self.val(reg_of(o[1]))
            if v.k != '>>s' or v.a[1].k != 'const':
                raise Fail('addze')
            r[reg_of(o[0])] = X('/s', v.a[0], const(1 << v.a[1].a[0]))
            self.vote_deep(v.a[0], True)
            return
        if m == 'srawi':
            r[reg_of(o[0])] = X('>>s', self.val(reg_of(o[1])), const(int(o[2])))
            return
        if m == 'subfic':
            r[reg_of(o[0])] = X('-', const(int(o[2], 0)), self.val(reg_of(o[1])))
            return
        if m in ('ori', 'oris', 'xori', 'xoris', 'andi.', 'andis.', 'addis'):
            v = self.val(reg_of(o[1]))
            k = int(o[2], 0)
            if m.endswith('s') or m.endswith('s.'):
                k = (k << 16) & 0xffffffff
            op = {'o': '|', 'x': '^', 'a': '&'}[m[0]] if not m.startswith('addis') else '+'
            if m == 'addis':
                if v.k == 'toc':
                    raise Fail('addis of the toc')
                self.last_addis = a
            if v.k == 'const' and op == '|':
                r[reg_of(o[0])] = const(v.a[0] | k)
                return
            r[reg_of(o[0])] = X(op, v, const(k))
            return
        if m == 'neg':
            r[reg_of(o[0])] = X('neg', self.val(reg_of(o[1])))
            return
        if m == 'not':
            r[reg_of(o[0])] = X('~', self.val(reg_of(o[1])))
            return
        if m in ('cmpwi', 'cmplwi', 'cmpw', 'cmplw'):
            if o[0] != 'cr7':
                raise Fail('compare into another field')
            x = self.val(reg_of(o[1]))
            y = const(int(o[2], 0)) if m.endswith('i') else self.val(reg_of(o[2]))
            self.cr = (x, y, 'l' not in m[3:])
            return
        if m in BRANCH:
            if o[0] != 'cr7' or self.cr is None:
                raise Fail('branch without a compare')
            x, y, signed = self.cr
            op = BRANCH[m]
            b = self.boolean(x)
            if b is not None and y.k == 'const' and y.a[0] == 0 and op in ('==', '!='):
                x = b
                if op == '==':
                    x = X('not', b)
                op = 'bool'
            if op not in ('==', '!='):
                self.vote(x, signed)
                self.vote(y, signed)
            self.emit(('if', (op, x, y, signed), int(o[1], 16)))
            return
        if m == 'b':
            if getattr(self, 'skip_branch', None) == a:
                self.skip_branch = None
                return
            self.emit(('goto', int(o[0], 16)))
            return
        if m == 'bl':
            t = int(o[0], 16)
            nxt = ins[j + 1]
            ext = nxt[1] == 'ld' and nxt[2] == ['r2', '40(r1)']
            name = STUBS.get(t, f'fn_{t:08x}')
            if not ext and nxt[1] != 'nop':
                name = f'stub_{t:08x}'          # defined in the same file: no nop after the call
            return self.call(name, ins, j)
        raise Fail(f'instruction {m}')

    def call(self, name, ins, j):
        if True:
            # Arguments: r3.. as set since the last statement.
            args = []
            n = 3
            # Only registers written since the previous statement are arguments.
            k = j - 1
            while k >= 0 and ins[k][1] not in ('bl', 'bctrl', 'b', 'blr') and (
                    not ins[k][1].startswith(('st', 'b')) or ins[k][2] == ['r2', '40(r1)']):
                if ins[k][0] in self.labels:
                    k -= 1
                    break
                k -= 1
            # Registers written and not read again before the call.
            written = set()
            for _, mm, oo in ins[k + 1:j]:
                if mm.startswith('st') or not oo:
                    continue
                for src in oo[1:]:
                    mo = re.search(r'\((r\d+)\)', src)
                    written.discard(mo.group(1) if mo else src)
                written.add(oo[0])
            while n <= 10 and n in self.r and self.r[n].k != 'arg' and f'r{n}' in written:
                args.append(self.r[n])
                n += 1
            self.flush_call()
            self.callees.setdefault(name, {})
            c = X('call', name, tuple(args))
            self.pending = c
            self.r = {k: v for k, v in self.r.items() if 14 <= k <= 30}
            self.r[3] = c
            self.fr = {1: X('fcall', c)}

    def boolean(self, e):
        """A comparison GCC computed into a register: X('bool', op, a, b)."""
        while e.k in ('cast', 'prom') and (e.k == 'prom' or e.a[0] in ('u8', 'u32')):
            e = e.a[-1]
        if e.k == '>>u' and same(e.a[1], const(31)) and e.a[0].k == '-':
            a, b = e.a[0].a
            if a.k == '>>s' and same(a.a[1], const(31)) and same(a.a[0], b):
                return X('bool', '>', b, const(0))
        return None

    def narrow(self, v):
        """Bits of a value loaded from a byte or halfword."""
        if v.k == 'load' and v.a[1] in (1, 2):
            return 8 * v.a[1]
        return 32

    def slot_or_param(self, k):
        return k

    def is_int_ctx(self, v):
        return False


# --- rendering ----------------------------------------------------------------

class Writer:
    def __init__(self, lf, choices=None):
        self.lf = lf
        self.choices = choices or {}
        self.points = {}                     # choice tag: number of options
        self.sigs = {}                       # callee: {argument: kind}
        self.callcast = {}
        self.si = 0                          # statement being rendered
        self.ai = 0
        self.merged = {}
        self.structs = defaultdict(dict)     # sid: {off: ctype}
        self.globals = defaultdict(dict)     # toc: {off: ctype}
        self.garrays = {}                    # toc: element type
        self.decls = {}

    def ch(self, tag, n):
        """Option chosen at a choice point (0 = the default rendering)."""
        tag = f'{self.si}.{tag}'
        self.points[tag] = n
        return self.choices.get(tag, 0)

    def ch_g(self, tag, n):
        """A choice point for the whole function."""
        self.points[tag] = n
        return self.choices.get(tag, 0)

    def sname(self, sid):
        return f'S{self.lf.facts.canon(sid)}'

    def btyped(self, e):
        return e.k == 'load' and self.lf.facts.canon(self.lf.key(e.a[0])) in self.btypes

    def ctype(self, key, width=None):
        if key in self.lf.facts and self.lf.facts.canon(key) in getattr(self, 'btypes', {}):
            n = self.btypes[self.lf.facts.canon(key)]
            self.bsizes.add(n)
            return f'struct B{n}*'
        f = self.lf.facts.get(key) or {'w': width, 'ptr': False, 'signed': 0, 'float': None}
        if f.get('fn'):
            return f'FN{self.lf.facts.canon(key)}'
        if f['ptr']:
            return f'struct {self.sname(key)}*'
        if f.get('idxd'):
            n = self.lf.facts.canon(key)
            return self.ctype(('arr', n, 0)) + '*'
        w = f['w'] or width or 4
        if f['float']:
            return 'float' if f['float'] == 4 else 'double'
        alt = 0
        if key in self.lf.facts and key[0] != 'ret':
            tag = f'T{self.lf.facts.canon(key)}'
            self.points[tag] = 3 if w == 4 else 2
            alt = self.choices.get(tag, 0)
        vptr = bool(f.get('vptr'))
        if w == 4 and alt == 1:
            vptr = not vptr
        if vptr:
            return 'void*'
        s = f['signed'] > 0
        if alt == (2 if w == 4 else 1):
            s = not s
        return {1: 's8' if s else 'u8', 2: 's16' if s else 'u16', 4: 'int' if s else 'u32',
                8: 'long long' if s else 'u64'}[w]

    def lv(self, x):
        if x.k == 'slot' and x.a[0] in self.lf.larr and self.merged.get(x.a[0]) not in (None, x.a[0]):
            b = self.merged[x.a[0]]
            return f'l{b}.f_{x.a[0] - b}[0]'
        if x.k == 'slot' and x.a[0] in self.lf.larr:
            return f'l{x.a[0]}{".a" if self.ch_g(f"W{x.a[0]}", 2) == 0 else ""}[0]'
        if x.k == 'slot':
            b = self.merged.get(x.a[0])
            if b is not None and b in getattr(self, 'wlocals', {}):
                return f'l{b}.w[{(x.a[0] - b) // 4}]'
            if b is None and x.a[0] in getattr(self, 'wlocals', {}):
                return f'l{x.a[0]}.w[0]'
            if b is not None and b in self.lf.vzero:
                es = self.lf.facts[('slot', b)]['w'] or 4
                return f'l{b}[{(x.a[0] - b) // es}]'
            if b is not None and b != x.a[0]:
                return f'l{b}.f_{x.a[0] - b}'
            if b is not None:
                return f'l{b}.f_0' if self.lf.facts[('slot', b)]['w'] else f'l{b}'
            return f'l{x.a[0]}'
        if x.k == 'param':
            return f'a{x.a[0]}'
        if x.k == 'glob':
            toc, off = x.a
            self.globals[toc][off] = self.ctype(('glob', toc, off))
            if off == 0 and self.ch_g(f'P{toc}', 2):
                return f'G{abs(toc)}'
            return f'g{-toc}' if False else f'G{abs(toc)}.f_{off}'
        if x.k == 'fld':
            p, off = x.a
            sid = self.lf.facts.canon(self.lf.sid(p))
            self.structs[sid][off] = self.ctype(('fld', sid, off))
            return f'{self.ex(p)}->f_{off}'
        if x.k == 'lidx':
            so, i, scale = x.a
            if self.lf.facts[('slot', so)]['w'] != scale:
                raise Fail('local array indexed with another stride')
            b = self.merged.get(so)
            if b not in (None, so):
                return f'l{b}.f_{so - b}[{self.ex(i)}]'
            return f'l{so}{".a" if self.ch_g(f"W{so}", 2) == 0 else ""}[{self.ex(i)}]'
        if x.k == 'idx':
            p, i, scale, off = x.a
            f = self.lf.facts.get(self.lf.key(x))
            if f and f['w'] != scale:
                raise Fail('indexed with another stride than the element')
            if p.k == 'toc':
                if off:
                    raise Fail('indexed global member')
                self.garrays[p.a[0]] = self.ctype(self.lf.key(x))
                return f'G{abs(p.a[0])}[{self.ex(i)}]'
            if self.is_ptr(p):
                sid = self.lf.facts.canon(self.lf.sid(p))
                self.structs[sid][off] = self.ctype(self.lf.key(x)) + '@'
                return f'{self.ex(p)}->f_{off}[{self.ex(i)}]'
            if off:
                raise Fail('indexed pointer at an offset')
            return f'{self.ex(p)}[{self.ex(i)}]'
        if x.k == 'pun':
            inner, off = x.a
            if off:
                raise Fail('punned access at an offset')
            t = self.ctype(self.lf.key(x))
            it = self.lf.facts.get(self.lf.key(inner))
            text = self.lv(inner)
            if it and it['w'] and self.ctype(self.lf.key(inner)) == t:
                t = {'u32': 'int', 'int': 'u32', 'void*': 'u32'}.get(t, t)
            return f'*({t}*)&{text}'
        raise Fail(f'render lvalue {x.k}')

    def ex(self, x, ctx=None):
        k = x.k
        if k == 'const':
            v = x.a[0]
            if v >= 0x80000000:
                return f'0x{v:x}'
            return str(v)
        if k == 'load':
            return self.lv(x.a[0])
        if k == 'zext' or k == 'sext' or k == 'prom':
            return self.ex(x.a[0])
        if k == 'cast':
            return f'({x.a[0]})({self.ex(x.a[1])})'
        if k == 'addr':
            if x.a[0].k == 'slot' and self.merged.get(x.a[0].a[0]) == x.a[0].a[0]:
                return f'&l{x.a[0].a[0]}'
            return f'&{self.lv(x.a[0])}'
        if k == 'toc':
            self.globals[x.a[0]].setdefault(0, None)
            if any(self.globals[x.a[0]].values()):
                return f'&G{abs(x.a[0])}'
            return f'G{abs(x.a[0])}'
        if k == 'call' and x.a[0] in self.lf.fpcalls:
            name, args = x.a
            fp = self.lf.fpcalls[name][0]
            return f'{self.ex(fp)}({", ".join(self.arg(name, i, a) for i, a in enumerate(args))})'
        if k == 'call':
            name, args = x.a
            return f'{name}({", ".join(self.arg(name, i, a) for i, a in enumerate(args))})'
        if k == 'fcall':
            return self.ex(x.a[0])
        if k == 'rot':
            v, n = self.ex(x.a[0]), x.a[1].a[0]
            return f'(({v} << {n}) | ({v} >> {32 - n}))'
        if k == 'tern':
            (op, a, b, signed), y, z = x.a
            if op == 'bool':
                c = self.ex(a)
            elif b.k == 'const' and b.a[0] == 0 and op in ('==', '!=') and a.k == 'cast' and a.a[0] == 'u8':
                c = self.ex(a.a[1])
                if op == '==':
                    y, z = z, y
            else:
                c = f'{self.ex(a)} {op} {self.ex(b)}'
            return f'(({c}) ? {self.ex(y)} : {self.ex(z)})'
        if k == 'post':
            return f'{self.lv(x.a[0])}{"++" if x.a[1] > 0 else "--"}'
        if k == 'bool':
            return f'({self.ex(x.a[1])} {x.a[0]} {self.ex(x.a[2])})'
        if k == 'not':
            return f'!{self.ex(x.a[0])}'
        if k == 'neg':
            return f'-({self.ex(x.a[0])})'
        if k == '~':
            return f'~({self.ex(x.a[0])})'
        if k == '+' and x.a[1].k == 'const' and self.is_ptr(x.a[0]):
            p, off = x.a[0], x.a[1].a[0]
            sid = self.lf.facts.canon(self.lf.sid(p))
            self.structs[sid].setdefault(off, 'u8')
            return f'&{self.ex(p)}->f_{off}'
        if k == '+' and x.a[1].k == 'const' and x.a[0].k in ('load', 'call') and self.is_ptrval(x.a[0]):
            p, off = x.a[0], x.a[1].a[0]
            key = self.lf.key(p.a[0]) if p.k == 'load' else ('ret', p.a[0])
            f = self.lf.facts.get(key)
            if f and f.get('idxd'):
                et = self.ctype(('arr', self.lf.facts.canon(key), 0))
                w = {'u8': 1, 's8': 1, 'u16': 2, 's16': 2, 'u64': 8, 'long long': 8, 'double': 8}.get(et, 4)
                if off % w == 0:
                    return f'({self.ex(p)} + {off // w})'
            return f'((u8*){self.ex(p)} + {off})'
        if k == '+' and x.a[1].k == 'const' and x.a[0].k == 'addr':
            return f'((u8*){self.ex(x.a[0])} + {self.ex(x.a[1])})'
        if k == '<<' and self.narrow_load(x.a[0]):
            self.ai += 1
            if self.ch(f'sh{self.ai}', 2):
                return f'((u32){self.ex(x.a[0])} << {self.ex(x.a[1])})'
        if k in ('+', '-', '*', '&', '|', '^', '<<'):
            return f'({self.ex(x.a[0])} {k} {self.ex(x.a[1])})'
        if k in ('>>u', '>>s', '/u', '/s'):
            return f'({self.ex(x.a[0])} {k[0] if k[0] == "/" else ">>"} {self.ex(x.a[1])})'
        raise Fail(f'render {k}')

    def narrow_load(self, e):
        while e.k in ('prom', 'zext', 'sext'):
            e = e.a[0]
        return e.k == 'load' and e.a[1] in (1, 2)

    def is_ptrval(self, e):
        if e.k in ('addr', 'toc'):
            return True
        if e.k in ('load', 'call'):
            f = self.lf.facts.get(self.lf.key(e.a[0]) if e.k == 'load' else ('ret', e.a[0]))
            return bool(f and (f['ptr'] or f.get('vptr') or f.get('idxd')))
        if e.k in ('+', '-'):
            return self.is_ptrval(e.a[0]) or (e.k == '+' and self.is_ptrval(e.a[1]))
        return False

    def is_ptr(self, e):
        if e.k == 'load':
            return self.lf.facts[self.lf.key(e.a[0])]['ptr']
        if e.k == 'call':
            return self.lf.facts[('ret', e.a[0])]['ptr']
        return False

    def arg(self, name, i, a):
        if i == 0:
            self.ai += 1
            self.callcast[name] = self.ch(f'c{self.ai}', 3)    # every argument cast
        cc = self.callcast.get(name, 0)
        text = self.arg1(name, i, a)
        self.ai += 1
        c = self.ch(f'a{self.ai}', 4) or cc
        if c == 3:
            self.setsig(self.sigs[name], i, 'cp')
            return f'(u8*)({text})'
        if c == 1:
            self.setsig(self.sigs[name], i, 'cp')
            return f'(void*)({text})'
        if c == 2:
            self.setsig(self.sigs[name], i, 'cu')
            return f'(u32)({text})'
        return text

    def arg1(self, name, i, a):
        self.lf.callees.setdefault(name, {})
        sig = self.sigs.setdefault(name, {})
        if a.k == 'zext':
            inner = a.a[0]
            if inner.k == 'zext':
                kind = 'p2'
                inner = inner.a[0]
                if name in ('memcpy', 'memset') and i < (2 if name == 'memcpy' else 1) and inner.k == 'load':
                    f = self.lf.facts[self.lf.key(inner.a[0])]
                    if not f['ptr']:
                        f['vptr'] = True
            elif self.is_ptrval(inner):
                kind = 'p'
            else:
                kind = 'u'
            self.setsig(sig, i, kind)
            return self.ex(inner)
        if a.k == 'sext':
            self.setsig(sig, i, 's')
            return self.ex(a.a[0])
        if a.k == 'toc':
            self.setsig(sig, i, 'p')             # an address, already extended
            return self.ex(a)
        if a.k == 'const':
            self.setsig(sig, i, 'c')
            return self.ex(a)
        self.setsig(sig, i, 'w')
        return self.ex(a)

    RANK = {'cp': 5, 'cu': 5, 'p': 4, 'p2': 4, 'u': 3, 's': 3, 'w': 2, 'c': 1}

    def setsig(self, sig, i, kind):
        if i not in sig or self.RANK[kind] > self.RANK[sig[i]]:
            sig[i] = kind

    def plan_locals(self):
        """Slots after an address-taken slot, up to the next address-taken slot
        or the return-value slot, are members of one struct (a choice)."""
        lf = self.lf
        self.merged = {}
        slots = sorted({k[1] for k in lf.facts.raw if k[0] == 'slot' and k[1] != lf.ret_slot and k[1] not in getattr(lf, 'switch_slots', ()) and k[1] not in lf.temp_slots})
        stops = {o for o in slots if lf.facts[('slot', o)]['addr'] and (o not in lf.larr or not self.ch_g(f'MA{o}', 2))}
        stops |= {lf.ret_slot} if lf.ret_slot is not None else set()
        for o in slots:
            if not lf.facts[('slot', o)]['addr'] or o in lf.larr:
                continue
            members = [m for m in slots if m > o and all(not (o < st <= m) for st in stops)]
            tag = f'M{o}'
            self.points[tag] = 2
            if (self.choices.get(tag, 0) == 1 and o not in lf.vzero) or not members:
                continue
            self.merged[o] = o
            for m in members:
                self.merged[m] = o

    def write(self):
        lf = self.lf
        self.plan_locals()
        body = []
        posts = set()
        # Copies whose pointer is declared as a pointer to a byte struct.
        self.btypes = {}
        self.bsizes = set()
        self.wsizes = set()
        self.wlocals = {}
        for si, st in enumerate(lf.stmts):
            if st[0] == 'copy':
                self.si = si
                c = self.choices.get(f'{si}.cpy', 0)
                if c == 4 and st[1].k == 'addr' and st[1].a[0].k == 'slot':
                    self.wlocals[st[1].a[0].a[0]] = st[3]
                e = st[1] if c == 2 else st[2] if c == 3 else None
                if e is not None and e.k == 'load':
                    self.btypes[lf.facts.canon(lf.key(e.a[0]))] = st[3]
        for s in lf.stmts:
            if s[0] in ('assign',) and len(s) > 3:
                continue
            stack = [x for x in lf.flat(s) if isinstance(x, X)]
            while stack:
                x = stack.pop()
                if x.k == 'post':
                    posts.add(id(x))
                stack.extend(a for a in x.a if isinstance(a, X))
        for si, s in enumerate(lf.stmts):
            self.si = si
            self.ai = 0
            if s[0] == 'label':
                body.append(f'L_{s[1]:x}:;')
            elif s[0] == 'goto':
                body.append(f'    goto L_{s[1]:x};')
            elif s[0] == 'if':
                op, x, y, signed = s[1]
                if op == 'bool':
                    body.append(f'    if ({self.ex(x)}) goto L_{s[2]:x};')
                    continue
                if y.k != 'const' and self.ch('swap', 2):
                    x, y = y, x
                    op = {'<': '>', '>': '<', '<=': '>=', '>=': '<='}.get(op, op)
                xt = self.ex(x)
                if y.k == 'const' and op not in ('==', '!=') and self.ch('cc', 2):
                    xt = f'({"int" if signed else "u32"}){xt}'
                body.append(f'    if ({xt} {op} {self.ex(y)}) goto L_{s[2]:x};')
            elif s[0] == 'zero':
                _, breg, start, end, lvs = s
                for x in lvs:
                    self.lv(x)                   # the members: the struct's alignment
                p = breg.a[0]
                dest = self.ex(p) if start == 0 else f'&{self.ex(p)}->f_{start}'
                body.append(f'    __builtin_memset({dest}, 0, {end - start});')
            elif s[0] == 'vzero':
                _, so, n = s
                body.append(f'    __builtin_memset(&l{so}, 0, {n});')
            elif s[0] == 'copy':
                _, d, sx, n = s
                c = self.ch('cpy', 5 if n % 4 == 0 else 4)
                if c == 4:
                    self.wsizes.add(n)
                    if d.k == 'addr' and d.a[0].k == 'slot' and d.a[0].a[0] in self.wlocals:
                        dt = f'l{d.a[0].a[0]}'
                    else:
                        dt = f'*(struct W{n}*){self.ex(d)}'
                    body.append(f'    {dt} = *(struct W{n}*){self.ex(sx)};')
                elif c == 0:
                    body.append(f'    __builtin_memcpy({self.ex(d)}, {self.ex(sx)}, {n});')
                else:
                    self.bsizes.add(n)
                    dt = f'*{self.ex(d)}' if c == 2 and self.btyped(d) else f'*(struct B{n}*){self.ex(d)}'
                    st = f'*{self.ex(sx)}' if c == 3 and self.btyped(sx) else f'*(struct B{n}*){self.ex(sx)}'
                    body.append(f'    {dt} = {st};')
            elif s[0] == 'switch':
                _, v, cases, dflt = s
                body.append(f'    switch ({self.ex(v)}) {{')
                for kv, t in cases:
                    body.append(f'    case {kv}: goto L_{t:x};')
                body.append(f'    default: goto L_{dflt:x};')
                body.append('    }')
            elif s[0] == 'assign':
                if len(s) > 3 and id(s[3]) in posts:
                    continue
                body.append(f'    {self.lv(s[1])} = {self.ex(s[2])};')
            elif s[0] == 'expr':
                body.append(f'    {self.ex(s[1])};')
            elif s[0] == 'return':
                v = s[1]
                if lf.ret_slot is None and v.k in ('zext', 'sext'):
                    v = v.a[0]
                body.append(f'    return {self.ex(v)};')
        # Drop labels nobody jumps to.
        used = set(re.findall(r'goto (L_[0-9a-f]+);', '\n'.join(body)))
        body = [b for b in body if not (b.startswith('L_') and b[:-2] not in used)]
        out = ['typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;',
               'typedef unsigned int u32; typedef unsigned long long u64;']
        # Structs: members by offset, padding between.
        order = sorted(self.structs, key=repr)
        for sid in order:
            out.append(f'struct {self.sname(sid)};')
        for sid in order:
            out.append(self.struct_text(self.sname(sid), self.structs[sid]))
        for toc, t in sorted(self.garrays.items()):
            if toc not in self.globals:
                out.append(f'extern {t} G{abs(toc)}[];')
        for toc in sorted(self.globals):
            fields = {o: t for o, t in self.globals[toc].items() if t}
            if not fields:
                out.append(f'extern char G{abs(toc)}[];')
                continue
            if self.choices.get(f'P{toc}') and list(fields) == [0]:
                out.append(f'extern {fields[0]} G{abs(toc)};')
                continue
            out.append(self.struct_text(f'SG{abs(toc)}', fields))
            out.append(f'extern struct SG{abs(toc)} G{abs(toc)};')
        fntypes = {}
        for name, (fp, key) in lf.fpcalls.items():
            t = fntypes.setdefault(lf.facts.canon(key), [{}, None])
            for i, kind in self.sigs.get(name, {}).items():
                self.setsig(t[0], i, kind)
            if ('ret', name) in lf.facts:
                t[1] = self.ctype(('ret', name), 4)
        fnt = []
        for c, (sig, rt) in sorted(fntypes.items()):
            n = max(sig) + 1 if sig else 0
            ps = [{'cp': 'void*', 'cu': 'u32', 'p': 'void*', 'p2': 'void*', 'u': 'u32', 's': 'int', 'c': 'int',
                   'w': 'u32'}[sig.get(i, 'w')] for i in range(n)]
            fnt.append(f'typedef {rt or "void"} (*FN{c})({", ".join(ps) or "void"});')
        out[2:2] = fnt + [f'struct B{n} {{ u8 b[{n}]; }};' for n in sorted(self.bsizes)] \
            + [f'struct W{n} {{ u32 w[{n // 4}]; }};' for n in sorted(self.wsizes)]
        for name in sorted(lf.callees):
            if name in lf.fpcalls:
                continue
            sig = self.sigs.get(name, {})
            if name in ('memcpy', 'memset'):
                out.append({'memcpy': 'void* memcpy(void*, const void*, unsigned int);',
                            'memset': 'void* memset(void*, int, unsigned int);'}[name])
                continue
            n = max(sig) + 1 if sig else 0
            ps = [{'cp': 'void*', 'cu': 'u32', 'p': 'void*', 'p2': 'void*', 'u': 'u32', 's': 'int', 'c': 'int', 'w': 'u32'}[sig.get(i, 'w')]
                  for i in range(n)]
            rt = self.ctype(('ret', name), 4) if ('ret', name) in lf.facts else 'void'
            if name.startswith('stub_'):
                out.append(f'{rt} {name}({", ".join(f"{p} p{i}" for i, p in enumerate(ps)) or "void"}) {{ {"return 0; " if rt != "void" else ""}}}')
            else:
                out.append(f'{rt} {name}({", ".join(ps) or "void"});')
        params = []
        for i in range(max(lf.params) + 1 if lf.params else 0):
            params.append(f'{self.ctype(("param", i), lf.params.get(i, (4,))[0])} a{i}')
        rt = {'u': 'u32', 's': 'int', 'w': 'u32', 'f': 'float', None: 'void'}[lf.ret_kind]
        out.append(f'{rt} fn_{lf.address:08x}({", ".join(params) or "void"})')
        out.append('{')
        slots = sorted({k[1] for k in lf.facts.raw if k[0] == 'slot' and k[1] != lf.ret_slot and k[1] not in getattr(lf, 'switch_slots', ()) and k[1] not in lf.temp_slots}, reverse=True)
        bounds = sorted(set(slots) | ({lf.ret_slot} if lf.ret_slot is not None else set()) | {lf.frame - 16})
        outer, inner = [], []
        for off in slots:
            f = lf.facts[('slot', off)]
            if off in self.merged:
                if self.merged[off] != off:
                    continue
                top = min(b for b in bounds if b > max(m for m, b2 in self.merged.items() if b2 == off))
                fields = {m - off: self.ctype(('slot', m)) + ('@' if m in lf.larr else '')
                          for m, b2 in self.merged.items() if b2 == off and lf.facts[('slot', m)]['w']}
                if 0 not in fields:
                    fields[0] = 'u8'
                text = self.struct_text(f'L{off}', fields, None if self.ch_g(f'Z{off}', 2) else top - off)
                decl = '    ' + text.replace('\n', ' ').replace('};', f'}} l{off};')
                if off in self.wlocals:
                    decl = f'    struct W{self.wlocals[off]} l{off};'
                elif off in lf.vzero:
                    es = f['w'] or 4
                    decl = f'    {self.ctype(("slot", off))} l{off}[{(top - off) // es}];'
                (inner if lf.ret_slot is not None and off > lf.ret_slot else outer).append(decl)
                continue
            top = min(b for b in bounds if b > off)
            if off in self.wlocals:
                decl = f'    struct W{self.wlocals[off]} l{off};'
            elif off in lf.larr:
                t = self.ctype(('slot', off))
                es = f['w']
                n = max(1, (top - off) // es)
                z = self.ch_g(f'A{off}', 3)
                if z == 1 and n * es >= 16:
                    n = n * es // 16 * 16 // es
                elif z == 2:
                    n = 1 << (n.bit_length() - 1)
                if self.ch_g(f'W{off}', 2) == 0:
                    decl = f'    struct {{ {t} a[{n}]; }} l{off};'
                else:
                    decl = f'    {t} l{off}[{n}];'
            elif f['w'] is None:
                size = max(4, top - off)
                if top == lf.frame - 16:
                    z = self.ch_g(f'Z{off}', 3)
                    if z == 1:
                        size = max(4, size // 16 * 16)
                    elif z == 2:
                        size = 1 << (size.bit_length() - 1)
                decl = (f'    struct {{ u32 w[{size // 4}]; }} l{off};' if size % 4 == 0
                        else f'    struct {{ u8 b[{size}]; }} l{off};')
            else:
                decl = f'    {self.ctype(("slot", off))} l{off};'
            # Variables above the return-value slot were allocated after it:
            # they are in a block of their own.
            (inner if lf.ret_slot is not None and off > lf.ret_slot else outer).append(decl)
        if self.ch_g('O', 2):
            big = [d for d in outer if d.lstrip().startswith('struct')]
            rest = [d for d in outer if not d.lstrip().startswith('struct')]
            outer = big[::-1] + rest
        if self.ch_g('R', 2):
            outer = outer[::-1]
        if len(outer) > 1:
            k = self.ch_g('F', len(outer))       # declare this one first
            if k >= len(outer):
                raise Fail('choice out of range')
            if k:
                outer = [outer[k]] + outer[:k] + outer[k + 1:]
            k = self.ch_g('B', len(outer))       # or last
            if k > len(outer):
                raise Fail('choice out of range')
            if k:
                outer = outer[:k - 1] + outer[k:] + [outer[k - 1]]
        out.extend(outer)
        if inner:
            out.append('  {')
            out.extend(inner)
            body.append('  }')
        out.extend(body)
        out.append('}')
        return '\n'.join(out) + '\n'

    def struct_text(self, name, fields, size=None):
        lines = [f'struct {name} {{']
        pos = 0
        sizes = {'u8': 1, 's8': 1, 'u16': 2, 's16': 2, 'u32': 4, 'int': 4, 'float': 4, 'u64': 8,
                 'long long': 8, 'double': 8}
        offs = sorted(fields)
        for n, off in enumerate(offs):
            t = fields[off]
            if off < pos:
                raise Fail(f'overlapping members in {name}')
            if off > pos:
                lines.append(f'    char _p{pos}[{off - pos}];')
            if t.endswith('@'):
                t = t[:-1]
                es = sizes.get(t, 4)
                cnt = max(1, ((offs[n + 1] if n + 1 < len(offs) else (size or off + es)) - off) // es)
                lines.append(f'    {t} f_{off}[{cnt}];')
                pos = off + es * cnt
                continue
            lines.append(f'    {t} f_{off};')
            pos = off + sizes.get(t, 4)
        if size and size > pos:
            lines.append(f'    char _p{pos}[{size - pos}];')
        lines.append('};')
        return '\n'.join(lines)


def lift_text(lf, choices=None):
    w = Writer(lf, choices)
    w.write()
    w2 = Writer(lf, choices)
    return w2.write(), w2.points


def search(lfs, rounds=10, pairs=True):
    """Greedy search over the writers' choice points: {address: (text, percent, exact)}."""
    import shutil
    cur = {a: {} for a in lfs}
    best = {}
    texts = {}
    for a, lf in lfs.items():
        try:
            texts[a] = lift_text(lf)
        except Fail as e:
            print(f'{a:08x} FAIL {e}')
    base = OUT / 'v0'
    shutil.rmtree(base, ignore_errors=True)
    base.mkdir(parents=True)
    paths = []
    for a, (t, pts) in texts.items():
        (base / f'fn_{a:08x}.c').write_text(t)
        paths.append(base / f'fn_{a:08x}.c')
    res = measure(paths)
    for a in texts:
        fz, ex, err = res.get(a, (-1, False, 'missing'))
        best[a] = (texts[a][0], fz, ex)
    for rnd in range(rounds):
        vdir = OUT / 'var'
        shutil.rmtree(vdir, ignore_errors=True)
        jobs = []                            # (address, choices, path)
        for a in texts:
            if best[a][2] or best[a][1] < 0:
                continue
            _, pts = lift_text(lfs[a], cur[a])
            for tag, n in pts.items():
                for opt in range(n):
                    if opt == cur[a].get(tag, 0):
                        continue
                    ch = dict(cur[a])
                    ch[tag] = opt
                    try:
                        t, _ = lift_text(lfs[a], ch)
                    except Fail:
                        continue
                    d = vdir / str(len(jobs))
                    d.mkdir(parents=True)
                    (d / f'fn_{a:08x}.c').write_text(t)
                    jobs.append((a, ch, d / f'fn_{a:08x}.c', t))
        if not jobs:
            break
        res = measure_list([j[2] for j in jobs])
        improved = False
        top = {}
        for (a, ch, path, t), r in zip(jobs, res):
            fz, ex, err = r
            if fz > best[a][1] and (a not in top or fz > top[a][1]):
                top[a] = (ch, fz, ex, t)
        for a, (ch, fz, ex, t) in top.items():
            cur[a] = ch
            best[a] = (t, fz, ex)
            improved = True
        print(f'round {rnd}: {len(jobs)} variants, {len(top)} improved, '
              f'{sum(1 for b in best.values() if b[2])} match')
        if not improved:
            if not pairs:
                break
            pairs = False
            if not pair_round(lfs, cur, best):
                break
    return best


def pair_round(lfs, cur, best, floor=80, cap=4000):
    """Pairs of choices for the near-misses the greedy search cannot improve
    one choice at a time. True if any improved."""
    import itertools
    import shutil
    vdir = OUT / 'var'
    shutil.rmtree(vdir, ignore_errors=True)
    jobs = []
    for a in lfs:
        if a not in best or best[a][2] or best[a][1] < floor:
            continue
        _, pts = lift_text(lfs[a], cur[a])
        singles = [(tag, opt) for tag, n in sorted(pts.items()) for opt in range(n)
                   if opt != cur[a].get(tag, 0)]
        seen = set()
        n = 0
        for (t1, o1), (t2, o2) in itertools.combinations(singles, 2):
            if t1 == t2:
                continue
            ch = dict(cur[a])
            ch[t1] = o1
            ch[t2] = o2
            try:
                t, _ = lift_text(lfs[a], ch)
            except Fail:
                continue
            if t in seen:
                continue
            seen.add(t)
            d = vdir / str(len(jobs))
            d.mkdir(parents=True)
            (d / f'fn_{a:08x}.c').write_text(t)
            jobs.append((a, ch, d / f'fn_{a:08x}.c', t))
            n += 1
            if n >= cap:
                break
    if not jobs:
        return False
    res = measure_list([j[2] for j in jobs])
    top = {}
    for (a, ch, path, t), r in zip(jobs, res):
        fz, ex, err = r
        if fz > best[a][1] and (a not in top or fz > top[a][1]):
            top[a] = (ch, fz, ex, t)
    for a, (ch, fz, ex, t) in top.items():
        cur[a] = ch
        best[a] = (t, fz, ex)
    print(f'pairs: {len(jobs)} variants, {len(top)} improved, {sum(1 for b in best.values() if b[2])} match')
    return bool(top)


def lift(address, functions):
    insns = disassemble(address, functions[address])
    lf = Lifter(address, insns, functions).run()
    prepare(lf)
    return lift_text(lf)[0]


def prepare(lf):
    for st in lf.stmts:
        if st[0] != 'expr':
            stack = [x for x in lf.flat(st) if isinstance(x, X)]
            while stack:
                x = stack.pop()
                if x.k == 'call':
                    lf.facts[('ret', x.a[0])]
                    if lf.facts[('ret', x.a[0])]['w'] is None:
                        lf.facts[('ret', x.a[0])]['w'] = 4
                stack.extend(a for a in x.a if isinstance(a, X))
                stack.extend(b for a in x.a if isinstance(a, tuple) for b in a if isinstance(b, X))
    lf.facts.close()


def measure_list(paths):
    """[(percent, exact, error)] for files fn_<address>.c, in order."""
    from check import compare, compile_all, reloc_masks
    from common import Object
    orig, functions = Original(), load_functions()
    res = compile_all(paths, flags_of={p: ['-O0'] for p in paths}, remember=False)
    out = []
    for p in paths:
        obj = res[p]
        a = int(p.stem[3:], 16)
        if isinstance(obj, str):
            out.append((-1, False, obj))
            continue
        o = Object(obj)
        r = (-1, False, 'no function')
        for name, section, start, size in o.functions():
            if name == f'.fn_{a:08x}':
                ours = o.section_bytes(section)[start:start + size]
                fz, ex = compare(ours, orig.read(a, functions[a]), reloc_masks(o, section, start, size))
                r = (fz, ex, '')
        out.append(r)
    return out


def measure(paths):
    """{address: (percent, exact)} of the files compiled at -O0."""
    import check
    from check import compare, compile_all, reloc_masks
    from common import Object
    orig, functions = Original(), load_functions()
    res = compile_all(paths, flags_of={p: ['-O0'] for p in paths}, remember=False)
    out = {}
    for p, obj in res.items():
        a = int(p.stem[3:], 16)
        if isinstance(obj, str):
            out[a] = (-1, False, obj)
            continue
        o = Object(obj)
        for name, section, start, size in o.functions():
            if name == f'.fn_{a:08x}':
                ours = o.section_bytes(section)[start:start + size]
                fz, ex = compare(ours, orig.read(a, functions[a]), reloc_masks(o, section, start, size))
                out[a] = (fz, ex, '')
    return out


def main():
    orig, functions = Original(), load_functions()
    args = sys.argv[1:]
    if args and args[0] == '--search':
        addrs = o0_functions(orig, functions) if args[1:] == ['--all'] else [int(a, 16) for a in args[1:]]
        lfs = {}
        for a in addrs:
            try:
                lf = Lifter(a, disassemble(a, functions[a]), functions).run()
                prepare(lf)
                lfs[a] = lf
            except Fail as e:
                print(f'{a:08x} FAIL {e}')
        best = search(lfs)
        done = OUT / 'best'
        done.mkdir(parents=True, exist_ok=True)
        for a, (t, fz, ex) in sorted(best.items()):
            (done / f'fn_{a:08x}.c').write_text(t)
            print(f'{a:08x} {fz:6.2f}% {"MATCH" if ex else ""}')
        print(sum(1 for b in best.values() if b[2]), 'match of', len(best))
        return
    if args and args[0] == '--measure':
        paths = sorted(OUT.glob('fn_*.c'))
        res = measure(paths)
        for a in sorted(res):
            fz, ex, err = res[a]
            print(f'{a:08x} {fz:6.2f}% {"MATCH" if ex else ""} {next((l for l in err.splitlines() if 'error' in l), '')[:150] if err else ''}')
        print(sum(1 for v in res.values() if v[1]), 'match of', len(res))
        return
    addrs = o0_functions(orig, functions) if args == ['--all'] else [int(a, 16) for a in args]
    OUT.mkdir(parents=True, exist_ok=True)
    ok = 0
    for a in addrs:
        try:
            text = lift(a, functions)
        except Fail as e:
            print(f'{a:08x} FAIL {e}')
            continue
        (OUT / f'fn_{a:08x}.c').write_text(text)
        ok += 1
    print(f'{ok} of {len(addrs)} lifted')


if __name__ == '__main__':
    main()
