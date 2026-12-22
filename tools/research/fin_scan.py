import sys,struct,bisect; sys.path[:0]=['tools','tools/research']
import hkrefl as h
from common import *
o,fs=Original(),load_functions(); b=o.read(*OPD); t=dict(struct.unpack_from('>II',b,i) for i in range(0,len(b)-7,8))
opd={OPD[0]+i:struct.unpack_from('>I',b,i)[0] for i in range(0,len(b)-7,8)}
m=set(int(x,16) for x in open('build/m_base.txt').read().split())
st=sorted(t)
n=[0,0,0,0]
for a,s in sorted(fs.items()):
    if a<0xbd0000 or not 60<=s<=4000: continue
    hd=struct.unpack('>15I',o.read(a,60))
    if 0x2f830001 not in hd[:6] or 0x6000ffff not in hd[:12]: continue
    try: ev,_=h.walk(o,a,s,t.get(a) or t[st[min(bisect.bisect(st,a),len(st)-1)]])
    except Exception as e: continue
    for e in ev:
        if e[0]=='info' and set(e[2])=={0,4,8,12}:
            i=e[2]; r=[]
            for k in (4,8):
                f=opd.get(i[k][1]) if i[k] and i[k][0]=='g' else None
                if f:
                    n[0 if k==4 else 2]+=1
                    if f not in m: n[1 if k==4 else 3]+=1; r.append('%s %x:%d'%('fin' if k==4 else 'cln',f,fs.get(f,0)))
            if r: print('%x'%a, h.cstring(o,i[0][1]), {z-i[12][2]:(y[1] if y and y[0]=='c' else '%x+%d'%y[1:] if y and y[0]=='g' else y) for z,y in i[12][1].items() if z<460} if i[12][0]=='vt' else '-', *r)
print(n)
