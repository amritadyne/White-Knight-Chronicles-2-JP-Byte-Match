import re,pathlib
L=[0x2b48c,0x2baf8,0xbe86e4,0xbe8834,0xc1ddc4,0xc1de3c,0xc2dda0,0xc2de18,0xc2e168,0xc2e2d0,0xc41b0c,0xc41bb4]
for src in pathlib.Path('src').rglob('*.c*'):
    if 'lift' in src.parts: continue
    for l in src.read_text().splitlines():
        m=re.match(r'[^\s{};=][^{};=]*?\bfn_([0-9a-f]{8})\(',l)
        if m and not l.rstrip().endswith(');') and int(m[1],16) in L: print(src.name,m[1],l[:110])
