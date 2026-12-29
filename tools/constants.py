"""The constants behind a matching function's TOC loads: do they have the
original's values? The instructions of `x * 0.5f` and `x * 63.0f` are the same,
since the linker fills in the TOC offset, so comparing bytes can't tell them
apart. check.py calls this for every match and prints a `warning:` for each
difference; tools/try.py does so for a draft that matches.

Compared: floats and other values, strings and tables in .rodata, and the
address of a global named by its address (g_, lbl_, dat_, data_, str_). A
global with any other name can't be checked. Differences that are meant to stay (tables of game
data left as placeholders) are listed in config/constants_known.txt.
"""
import re
import struct
from bisect import bisect_left
from collections import Counter, defaultdict

from common import OPD, ROOT

NOP, TOC_RESTORE = 0x60000000, 0xE8410028
TOC16 = {47, 63}                                # R_PPC64_TOC16, TOC16_DS
PLACEHOLDERS = ('src/gen/', 'src/init/', 'src/hkrefl/', 'src/hkcls/')   # generators that write stand-in names and strings
KNOWN = ROOT / 'config' / 'constants_known.txt'
NAMED = re.compile(r'(?:lbl|g|dat|data|str)_([0-9a-f]{8})$')


def load_known():
    """{(function, instruction offset, what ours loads)} accepted as different."""
    out = set()
    if KNOWN.exists():
        for line in KNOWN.read_text(encoding='utf-8').splitlines():
            words = [] if line.startswith('#') else line.split('  #', 1)[0].split()   # '%#x' is a value
            if words:
                address, offset = words[0].split('+')
                out.add((int(address, 16), int(offset, 16), words[1]))
    return out


def printable(raw):
    """The string at the start of raw with its final zero, or None."""
    end = raw.find(b'\0')
    return raw[:end + 1] if end > 0 and all(31 < c < 127 or c in (9, 10, 13) for c in raw[:end]) else None


class Constants:
    def __init__(self, orig):
        self.orig = orig
        self.known = load_known()
        self.seen, self.checked = set(), set()   # known differences still there; functions compared
        opd = orig.read(*OPD)
        tocs = defaultdict(Counter)
        for i in range(0, len(opd) - 7, 8):
            code, toc = struct.unpack_from('>II', opd, i)
            tocs[code][toc] += 1
        self.tocs = tocs                         # identical functions were folded into one: some have several
        self.toc = {code: c.most_common(1)[0][0] for code, c in tocs.items()}
        self.codes = sorted(self.toc)
        self.bases = set(self.toc.values())

    def bases_of(self, address):
        """The TOC bases the function may run with, likeliest first: those of
        its descriptors, or for a function without one its neighbours' and
        then any other (a value that is right for one of them is accepted)."""
        if address in self.tocs:
            return [b for b, _ in self.tocs[address].most_common()]
        i = bisect_left(self.codes, address)
        near = Counter(self.toc[c] for c in self.codes[max(0, i - 20):i + 20]).most_common(1)[0][0]
        return [near, *sorted(self.bases - {near})]

    def word(self, address):
        try:
            return struct.unpack('>I', self.orig.read(address, 4))[0]
        except ValueError:
            return None

    def differences(self, obj, section, start, size, address, orig_size):
        """[(instruction offset, ours, original)] of one matching function."""
        self.checked.add(address)
        toc = next((i for i, s in enumerate(obj.sections) if s['name'] == '.toc'), None)
        if toc is None:
            return []
        loads = [r for r in relocations(obj, section) if start <= r[0] < start + size and r[1] in TOC16]
        if not loads:
            return []
        slots = {r[0]: r for r in relocations(obj, toc)}
        ours = words(obj.section_bytes(section)[start:start + size])
        theirs = words(self.orig.read(address, orig_size))
        where = pair(ours, theirs)
        bases = self.bases_of(address)
        out = []
        for offset, _, symbol, addend in loads:
            s = obj.symbols[symbol]
            if s['section'] != toc and s['name'] != '.toc':
                continue
            i = (offset - start) // 4
            if i not in where:
                continue
            j = where[i]
            w = theirs[j]
            if (w ^ ours[i]) >> 16:
                continue
            at = (w & 0xFFFF) - ((w & 0x8000) << 1)
            if w >> 26 == 58:
                at &= ~3
            found = None
            for base in bases:
                result = self.slot(obj, toc, s['value'] + addend, slots, base + at, w)
                if result is None:
                    found = None
                    break
                found = found or result
            if found and (address, 4 * j, found[0]) in self.known:
                self.seen.add((address, 4 * j, found[0]))
            elif found:
                out.append((4 * j, *found))
        return out

    def slot(self, obj, toc, k, slots, place, insn):
        """(ours, original) if our TOC slot at k differs from the original's value."""
        value = self.word(place)
        if value is None:
            return None
        if k not in slots:                       # a value kept in the TOC itself
            size = 8 if insn >> 26 in (50, 58) else 4      # lfd, ld
            raw = data(obj, toc, k, size)
            real = b''.join(struct.pack('>I', self.word(place + n) or 0) for n in range(0, size, 4))
            return None if raw == real else (show(raw), show(real))
        _, _, symbol, addend = slots[k]
        s = obj.symbols[symbol]
        name = NAMED.match(s['name'])
        if name:
            mine = int(name[1], 16) + addend
            return None if mine == value else (f'{mine:08x}', f'{value:08x}')
        index = s['section']
        if not 0 < index < 0xFF00 or not obj.sections[index]['name'].startswith('.rodata'):
            return None
        at = s['value'] + addend
        used = [obj.symbols[r[2]]['value'] + r[3] for r in slots.values() if obj.symbols[r[2]]['section'] == index]
        end = min([x for x in used + [x['value'] for x in obj.symbols if x['section'] == index] if x > at]
                  + [obj.sections[index]['size']])
        raw = data(obj, index, at, end - at)
        text = b'\0' if raw[:1] == b'\0' and '.str' in obj.sections[index]['name'] else printable(raw)
        if text:
            raw = text
        else:
            raw = raw[:16 if len(raw) >= 16 else 8 if len(raw) >= 8 else 4]
        try:
            real = self.orig.read(value, len(raw))
        except ValueError:
            real = b''
        if raw == real:
            return None
        if text:
            try:
                real = printable(self.orig.read(value, 256)) or real
            except ValueError:
                pass
        return show(raw), f'{show(real)} at {value:08x}'


def message(address, difference):
    offset, ours, original = difference
    return f'{address:08x}+{offset:x} loads {ours}, the original {original}'


def show(raw):
    """One word without spaces: hex, a float's value beside it, or the string's text."""
    if raw and printable(raw) == raw:
        return ascii(raw[:-1].decode())[:60].replace(' ', '_')
    if len(raw) == 4:
        f, = struct.unpack('>f', raw)
        if 1e-6 < abs(f) < 1e9:
            return f'{raw.hex()}={f:.9g}'
    if len(raw) == 8:
        f, = struct.unpack('>d', raw)
        if 1e-9 < abs(f) < 1e18:
            return f'{raw.hex()}={f:.17g}'
    return raw.hex() or 'nothing'


def words(raw):
    return struct.unpack(f'>{len(raw) // 4}I', raw[:len(raw) & ~3])


def pair(ours, theirs):
    """{our instruction: the original's}: the same place, but for loop
    alignment nops that only one side has (check.py's aligned_match)."""
    if len(ours) == len(theirs) and not any((a == NOP) != (b in (NOP, TOC_RESTORE)) and NOP in (a, b)
                                            for a, b in zip(ours, theirs)):
        return dict(enumerate(range(len(ours))))
    out, i, j = {}, 0, 0
    while i < len(ours) and j < len(theirs):
        a, b = ours[i], theirs[j]
        if a == NOP and b not in (NOP, TOC_RESTORE):
            i += 1
        elif b == NOP and a != NOP:
            j += 1
        else:
            out[i] = j
            i, j = i + 1, j + 1
    return out


def relocations(obj, section):
    """[(offset, type, symbol index, addend)] of one section, kept on the object."""
    cache = obj.__dict__.setdefault('full_relocations', {})
    if section not in cache:
        cache[section] = [(o, info & 0xFFFFFFFF, info >> 32, addend)
                          for s in obj.sections if s['type'] == 4 and s['info'] == section
                          for o, info, addend in struct.iter_unpack('>QQq', obj.data[s['offset']:s['offset'] + s['size'] // 24 * 24])]
    return cache[section]


def data(obj, index, at, size):
    s = obj.sections[index]
    if s['type'] == 8:                           # .bss
        return bytes(size)
    return obj.data[s['offset'] + at:s['offset'] + min(at + size, s['size'])]
