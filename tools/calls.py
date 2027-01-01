"""The functions a matching function calls: are they the original's?

The linker fills in where a call goes, so comparing bytes can't tell a call of
the right function from a call of its neighbour. check.py asks this for every
match and prints a `warning:` for each difference; tools/try.py does so for a
draft that matches.

Compared: callees named by address (fn_, stub_) or mapped in config/symbols*.txt,
each followed through the linker's TOC stubs. A callee with any other name can't
be checked. Names in src/usa/ hold addresses of the USA version: not compared.
"""
import re
import struct

from common import ROOT
from constants import pair, relocations, words

REL24 = 10                                      # R_PPC64_REL24
NAMED = re.compile(r'\.?(?:fn|stub)_(?:[a-z]+_)?([0-9a-f]{8})(?:_\w+)?')
OTHER_VERSION = 'src/usa/'


class Calls:
    def __init__(self, orig, symbols):
        self.orig, self.symbols = orig, symbols
        lines = (ROOT / 'config' / 'linker_stubs.txt').read_text(encoding='utf-8').splitlines()
        self.stubs = {int(l.split()[0], 16) for l in lines if l and not l.startswith('#')}

    def branch(self, at, insn=None):
        """Where the b or bl at this address goes, or None for another instruction."""
        if insn is None:
            insn, = struct.unpack('>I', self.orig.read(at, 4))
        if insn >> 26 != 18:
            return None
        d = insn & 0x03FFFFFC
        return at + d - ((d & 0x02000000) << 1)

    def final(self, address):
        """The function behind a linker stub (std r2; addis r2; addi r2; b), or the address itself."""
        return address in self.stubs and self.branch(address + 12) or address

    def address_of(self, rel, name):
        name = name if name.startswith('.') else '.' + name
        known = self.symbols.get(f'{rel}:{name}', self.symbols.get(name))
        if known is not None:
            return known
        m = NAMED.fullmatch(name)
        return int(m[1], 16) if m else None

    def differences(self, obj, rel, section, start, size, address, orig_size):
        """[(instruction offset, callee's name, the original's callee)] of one matching function."""
        calls = [r for r in relocations(obj, section) if r[1] == REL24 and start <= r[0] < start + size]
        if not calls or rel.startswith(OTHER_VERSION):
            return []
        theirs = words(self.orig.read(address, orig_size))
        where = pair(words(obj.section_bytes(section)[start:start + size]), theirs)
        out = []
        for offset, _, symbol, addend in calls:
            s = obj.symbols[symbol]
            name = s['name']
            if s['type'] == 3 or not name:      # a section symbol: the function at that place
                name = next((n for n, at, begin, _ in obj.functions()
                             if at == s['section'] and begin == s['value'] + addend), '')
            mine, j = self.address_of(rel, name), where.get((offset - start) // 4)
            if mine is None or j is None:
                continue
            real = self.branch(address + 4 * j, theirs[j])
            if real is not None and self.final(mine) != self.final(real):
                out.append((4 * j, name.lstrip('.'), real))
        return out


def call_message(address, difference):
    offset, name, real = difference
    return f'{address:08x}+{offset:x} calls {name}, the original {real:08x}'
