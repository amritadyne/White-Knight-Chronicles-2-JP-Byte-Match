# cpd.py ADDR: copies of ADDR (same opcodes, calls and toc aside) with the words that differ
import sys,struct; sys.path.insert(0,'tools'); from common import *
F=load_functions();o=Original(); R=int(sys.argv[1],16); z=F[R]; w=lambda a: struct.unpack(f'>{z//4}I',o.read(a,z)); r=w(R)
m={int(l[:8],16) for l in open('/home/user/land/build/check_base4.log')}
for a,n in sorted(F.items()):
    if n!=z: continue
    v=w(a); d=[]
    ok=all(x==y or (x>>26==y>>26 and (x>>26==18 or (x^y)>>16==0)) for x,y in zip(r,v))
    if not ok: continue
    for i,(x,y) in enumerate(zip(r,v)):
        if y>>26==18 and y&1:
            t=a+4*i+((y&0x3fffffc)^0x2000000)-0x2000000; t0=R+4*i+((x&0x3fffffc)^0x2000000)-0x2000000
            if t!=t0 or a==R: d.append('bl@%x=%x%s'%(4*i,t,'' if v[i+1]==0x60000000 or v[i+1]>>16==0xe841 else '!'))
        elif x!=y and not (x>>16&31==2): d.append('%x=%d'%(4*i,struct.unpack('>h',struct.pack('>H',y&0xffff))[0]))
    print('%08x%s'%(a,'*' if a in m else ''),*d)
