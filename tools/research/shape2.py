import sys,struct,bisect; sys.path.insert(0,'tools'); sys.path.insert(0,"tools/research")
from shape_scan import norm, fs, m
from common import Original
o=Original()
units=[l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units=sorted([(int(u[1],16),u[0]) for u in units if len(u)>=3]); st=[u[0] for u in units]
U=lambda a: units[bisect.bisect_right(st,a)-1][1]
seeds=[int(x,16) for x in sys.argv[1].split(',')]
keys={norm(a):a for a in seeds}
for a,s in sorted(fs.items()):
    if a in m or a<0xbd0000: continue
    n=norm(a)
    if n in keys:
        w=struct.unpack('>%dI'%(s//4),o.read(a,s))
        bl=[ (a+4*i+((x&0x3fffffc)^0x2000000)-0x2000000) for i,x in enumerate(w) if x>>26==18 and x&1]
        K=[x&0xffff for x in w if (x>>16)==0x8123]
        print('%08x %d like %08x K=%s bl=%s %s'%(a,s,keys[n],K,[hex(b) for b in bl],U(a)))
