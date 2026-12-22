import sys,struct,bisect; sys.path.insert(0,'tools')
from common import Original, load_functions
o=Original(); fs=load_functions()
m=set(int(x,16) for x in open('build/m_base.txt').read().split())
units=[l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units=sorted([(int(u[1],16),u[0]) for u in units if len(u)>=3]); st=[u[0] for u in units]
U=lambda a: units[bisect.bisect_right(st,a)-1][1]
for a,s in sorted(fs.items()):
    if a<0xbd0000 or a in m or s>400: continue
    w=struct.unpack('>%dI'%(s//4),o.read(a,s))
    if w[0]>>16&0xfc1f!=0x7801 and not (w[0]&0xfc1fffff)==0x78600020 and not (w[0]&0xffe0ffff)==0x78600020: pass
    zx=[(x>>16)&31 for x in w[:4] if (x&0xffe0ffff)==0x78600020 and (x>>21)&31==3]
    if not zx: continue
    r=zx[0]
    if not any(x==(0xb0000006|(r<<16)) for x in w): continue   # sth r0,6(rZ)
    bl=sum(1 for x in w if x>>26==18 and x&1)
    print('%08x %4d bl=%d %s'%(a,s,bl,U(a)))
