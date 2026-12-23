import h57; from h33 import *
t=h57.T['a']; T={}
i=t.index(' vf4 t2 = cross3(t.c0'); j=t.index(' r.c0.m = i0;')
import random
ZB='(vector unsigned char){8,9,10,11,20,21,22,23,12,13,14,15,0,1,2,3}'; XC='(vector unsigned char){0,1,2,3,24,25,26,27,4,5,6,7,0,1,2,3}'
ST={'t2':('cross3(t.c0.m, t.c1.m)',[]),'t0':('cross3(t.c1.m, t.c2.m)',[]),'t1':('cross3(t.c2.m, t.c0.m)',[]),'n3':('neg(t.c3.m)',[]),
'd':('vec_splat(dot3(t2, t.c2.m), 0)',['t2']),'id':('rcp(d)',['d']),'t3':('vec_mergeh(t0, t2)',['t0','t2']),'t4':('vec_mergel(t0, t2)',['t0','t2']),
'i0':('vec_mergeh(t3, t1)',['t3','t1']),'i1':(f'vec_perm(t3, t1, {ZB})',['t3','t1']),'i2':(f'vec_perm(t4, t1, {XC})',['t4','t1']),
'x':('vec_splat(n3, 0)',['n3']),'y':('vec_splat(n3, 1)',['n3']),'z':('vec_splat(n3, 2)',['n3']),
'r0':('vec_madd(i0, x, VF4(0.0f))',['i0','x']),'r1':('vec_madd(i1, y, r0)',['r0','i1','y']),'r2':('vec_madd(i2, z, r1)',['r1','i2','z']),
'o0':('vec_madd(i0, id, VF4(0.0f))',['i0','id']),'o1':('vec_madd(i1, id, VF4(0.0f))',['i1','id']),'o2':('vec_madd(i2, id, VF4(0.0f))',['i2','id']),'o3':('vec_madd(r2, id, VF4(0.0f))',['r2','id'])}
rnd=random.Random(1)
for n in range(160):
    done=[]; left=list(ST)
    while left:
        ready=[s for s in left if all(q in done for q in ST[s][1])]
        s=rnd.choice(ready) if n else ready[0]; done.append(s); left.remove(s)
    b=' '.join(f'vf4 {s} = {ST[s][0]};' for s in done)
    T['%03d'%n]=t[:i]+b+t[j:].replace('= i0;','= o0;').replace('= i1;','= o1;').replace('= i2;','= o2;').replace('= i3;','= o3;')
R=sorted(E3(0xb65280,T)); print(R[:8]); x=T[R[0][1]]; print(x[i:x.index('r.c0.m')][:1800])
go(0xb65280,{'b':x},1)
