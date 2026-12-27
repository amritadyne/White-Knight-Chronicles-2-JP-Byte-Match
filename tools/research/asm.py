"""Compact listing of original functions for hand matching.
  python3 tools/research/asm.py ADDR...
Word index, instruction; branches name the target's index, TOC loads show the
address they give and the string or float there; `!` marks the start of a
landing pad (code only the unwinder reaches). Saves and
restores of the frame, `nop`s and TOC reloads are left out; `ret` is the return.
`(same file)`: no nop after the call, so the callee is in the same source file;
`(other toc)`: called through a linker stub, never in the same file."""
import bisect, re, struct, sys
sys.path[:0] = ['tools', 'tools/research']
from common import OPD, Original, load_functions, UNWIND_RESUME
from diff import instructions, objdump
O, F = Original(), load_functions()
b = O.read(*OPD)
T = dict(struct.unpack_from('>II', b, i) for i in range(0, len(b) - 7, 8))
TS = sorted(T)


def peek(p):
    try: q = O.read(p, 48)
    except ValueError: return ''
    s = q.split(b'\0')[0]
    if len(s) > 2 and all(32 <= c < 127 for c in s): return ' "%s"' % s.decode()
    if 0x137ab38 <= p < 0x137ab38 + 0x76b50: return ' =fn_%08x' % struct.unpack('>I', q[:4])
    w = struct.unpack('>4I', q[:16])
    if all(x == 0 or 0x30000000 < x & 0x7fffffff < 0x4c000000 for x in w[:1]) and w[0]:
        return ' %gf' % struct.unpack('>f', q[:4])
    return ' [%s]' % ' '.join('%x' % x for x in w) if any(w) else ''


FRAME = re.compile(r'(std|ld) r(1[4-9]|2\d|3[01]),\d+\(r1\)$|(std|ld) r0,\d+\(r1\)$|m[ft]lr r0$|ld r2,40\(r1\)$|addi r1,r1,\d+$|blr$|stdu r1,'
                   r'|mtctr r0$|std r2,40\(r1\)$|ld r2,4\(r')


def listing(a):
    n = F[a] // 4
    toc = T.get(a) or T[TS[min(bisect.bisect(TS, a), len(TS) - 1)]]
    ws = struct.unpack('>%dI' % n, O.read(a, 4 * n))
    I = instructions(objdump(['-D', f'--start-address={a:#x}', f'--stop-address={a + F[a]:#x}', 'orig/EBOOT.elf']))
    tgt, L = set(), []
    for i, x in enumerate(ws):
        s = re.sub(r'\s+', ' ', re.sub(r'\s*[#<].*', '', I[i][1])).strip()
        op = x >> 26
        if op == 16 or op == 18 and not x & 1:
            d = ((x & 0xfffc) ^ 0x8000) - 0x8000 if op == 16 else ((x & 0x3fffffc) ^ 0x2000000) - 0x2000000
            t = i + d // 4
            s = re.sub(r'(0x)?[0-9a-f]+$', '-> %d' % t if 0 <= t < n else 'fn_%08x' % (a + 4 * t), s); tgt.add(t)
        elif op == 18:
            d = a + 4 * i + ((x & 0x3fffffc) ^ 0x2000000) - 0x2000000
            s = 'bl _Unwind_Resume' if d in UNWIND_RESUME else 'bl fn_%08x' % d
        elif op == 32 and (x >> 16) & 31 == 2:
            p, = struct.unpack('>I', O.read(toc + ((x & 0xffff ^ 0x8000) - 0x8000), 4))
            s = 'toc r%d = %08x%s' % ((x >> 21) & 31, p, peek(p))
        elif op in (48, 50) and (x >> 16) & 31 == 2:
            s = 'lit f%d = ' % ((x >> 21) & 31) + '%.9g' % struct.unpack('>f' if op == 48 else '>d', O.read(toc + ((x & 0xffff ^ 0x8000) - 0x8000), 4 if op == 48 else 8))
        if op == 18 and x & 1 and i + 1 < n and ws[i + 1] != 0x60000000 and 'Unwind' not in s:
            s += ' (other toc)' if ws[i + 1] == 0xe8410028 else ' (same file)'
        L.append(s)
    fr = ws[0] & 0xffff if ws[0] >> 26 == 62 else 65536
    print('== %08x %d bytes, %d words, frame %d' % (a, F[a], n, 65536 - (fr & ~3)))
    for i, s in enumerate(L):
        if s == 'nop' or FRAME.match(s):
            if s == 'blr': print('   %3d ret' % i)
            continue
        pad = i and i not in tgt and re.match(r'(b( |$)|blr|bctr$|bl _Unw)', next((L[j] for j in range(i - 1, -1, -1) if L[j] != 'nop'), ''))
        print('%s%s%3d %s' % ('!' if pad else ' ', '>' if i in tgt else ' ', i, s))


for x in sys.argv[1:]: listing(int(x, 16))
