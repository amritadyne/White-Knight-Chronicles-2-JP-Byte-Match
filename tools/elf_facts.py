"""Print the binary facts of a decrypted PS3 executable: what tools/common.py
needs (SHA-1, .text, .opd) and what HANDOFF.md's Binary facts table records
(sections, TOC bases, the compiler's .comment strings).

    python tools/elf_facts.py [path]      # default: orig/EBOOT.elf

Unlike the other tools it does not check the SHA-1: it is how the SHA-1 is
found in the first place.
"""
import hashlib
import re
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ORIG


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ORIG
    if not path.exists():
        raise SystemExit(f'{path} is missing: copy your decrypted EBOOT.elf there (see orig/README.md)')
    d = path.read_bytes()
    if d[:4] != b'\x7fELF':
        raise SystemExit(f'{path} is not an ELF (starts with {d[:4]!r}): decrypt EBOOT.BIN first')
    if d[4] != 2 or d[5] != 2:
        raise SystemExit(f'{path} is not a big-endian 64-bit ELF (class {d[4]}, data {d[5]})')
    sha1 = hashlib.sha1(d).hexdigest()
    print(f'file     {path}  ({len(d):,} bytes)')
    print(f'SHA-1    {sha1}')
    entry, phoff, shoff = struct.unpack_from('>QQQ', d, 0x18)
    phnum, = struct.unpack_from('>H', d, 0x38)
    shnum, shstrndx = struct.unpack_from('>HH', d, 0x3C)
    print(f'entry    {entry:#x} (descriptor)')

    segments = []
    print('\nprogram headers (type, vaddr, file offset, file size, memory size, flags):')
    for i in range(phnum):
        p_type, p_flags, off, va, _, filesz, memsz, _ = struct.unpack_from('>IIQQQQQQ', d, phoff + i * 56)
        print(f'  {p_type:#010x}  {va:#010x}  {off:#010x}  {filesz:#010x}  {memsz:#010x}  {p_flags:#x}')
        if p_type == 1 and filesz:
            segments.append((va, off, filesz))

    def read(address, size):
        for va, off, filesz in segments:
            if va <= address and address + size <= va + filesz:
                return d[off + address - va:off + address - va + size]
        return None

    sections = {}
    unnamed = []   # (address, size, file offset) of loaded sections without a name
    if shoff and shnum and shstrndx < shnum:
        raw = [struct.unpack_from('>IIQQQQIIQQ', d, shoff + i * 64) for i in range(shnum)]
        strtab = raw[shstrndx]
        print('\nsections (name, address, size):')
        for s in raw:
            start = strtab[4] + s[0]
            name = d[start:d.index(b'\0', start)].decode(errors='replace')
            if name:
                sections[name] = (s[3], s[5], s[4])
                print(f'  {name:24} {s[3]:#010x}  {s[5]:#010x}')
            elif s[3] and s[5]:
                unnamed.append((s[3], s[5], s[4]))
                print(f'  {"(no name)":24} {s[3]:#010x}  {s[5]:#010x}')
    else:
        print('\nno section headers: find .text and .opd from the program headers and the entry descriptor')

    # Decrypted SELFs keep the section headers but not the name table (it is
    # not a loaded segment): then .text is the section holding the entry
    # point's code, .opd the one holding its descriptor, .toc its TOC base.
    def holding(address):
        return next((s for s in unnamed if s[0] <= address < s[0] + s[1]), None)
    desc = read(entry, 8)
    if desc and unnamed and not sections:
        code, toc = struct.unpack('>II', desc)
        for name, address in (('.text', code), ('.opd', entry), ('.toc', toc - 0x8000)):
            s = holding(address)
            if s:
                sections[name] = s
        print('\nnames inferred from the entry descriptor: '
              + ', '.join(f'{n} {s[0]:#x}+{s[1]:#x}' for n, s in sections.items()))
    text = sections.get('.text')
    opd = sections.get('.opd')
    if opd:
        words = read(opd[0], opd[1]) or b''
        tocs = Counter(struct.unpack_from('>I', words, i + 4)[0] for i in range(0, len(words) - 7, 8))
        print(f'\n.opd     {opd[1] // 8:,} descriptors; TOC bases (count):')
        for toc, n in tocs.most_common(8):
            print(f'  {toc:#010x}  {n:,}')
    else:
        if desc:
            code, toc = struct.unpack('>II', desc)
            print(f'\nentry descriptor: code {code:#x}, TOC {toc:#x}')

    comment = sections.get('.comment')
    if comment:
        strings = {s.decode(errors='replace') for s in d[comment[2]:comment[2] + comment[1]].split(b'\0') if s}
        print('\n.comment (compiler versions):')
        for s in sorted(strings):
            print(f'  {s}')
    else:
        # No .comment: Sony's libraries keep their GCC version string in data.
        found = Counter(m.group().decode() for m in re.finditer(rb'\d\.\d\.\d \(SDK\d+, \$Rev: \d+ \$\)', d))
        print('\ncompiler version strings in the data (count):')
        for s, n in found.most_common():
            print(f'  {s}  {n:,}')

    print('\nfor tools/common.py:')
    print(f"ORIG_SHA1 = '{sha1}'")
    if text:
        print(f'TEXT = ({text[0]:#x}, {text[0]:#x} + {text[1]:#x})')
    if opd:
        print(f'OPD = ({opd[0]:#x}, {opd[1]:#x})')
    print('UNWIND_RESUME: the linker stub that branches to _Unwind_Resume (found with the function list)')


if __name__ == '__main__':
    main()
