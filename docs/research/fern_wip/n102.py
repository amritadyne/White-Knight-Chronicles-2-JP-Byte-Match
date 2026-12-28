import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open(S+'/n101_best_5.cpp').read()
i=s.index('GV_AI static T* z1('); j=s.index('\n',i); print(s[i:j])
J=[]
L=['for (; a.p != b.p; ir(a), d++) construct(d, a.p[0]);','for (; a.p != b.p; ir(a)) { T* n = d + 1; construct(d, a.p[0]); d = n; }','for (T* n = d + 1; a.p != b.p; ir(a), d = n, ++n) construct(d, a.p[0]);','for (; a.p != b.p; ir(a)) { construct(d, a.p[0]); d = d + 1; }','for (; a.p != b.p; ir(a), ++d) construct1x(d, a.p[0]);','for (; a.p != b.p; ir(a)) construct1y(d, a.p[0]);']
C=['for (; nx != d; nx++) destroy1(nx);','for (; nx != d; ) destroy1(nx++);','for (; nx != d; ) { T* q = nx; nx = nx + 1; destroy1(q); }','destroy(nx, d);','destroyr(nx, d);','for (; nx != d; nx++) dx(nx);','if (nx != d) for (;;) { destroy1(nx); ++nx; if (nx == d) break; }','for (;;) { if (nx == d) break; destroy1(nx); ++nx; }','for (;;) { if (nx == d) break; destroy1(nx++); }','for (;;) { if (d == nx) break; destroy1(nx++); }','while (d != nx) { destroy1(nx); nx++; }','for (It q = nx; q.p != d; ir(q)) destroy1(q.p);','for (It q = nx; q.p != d; ) destroy1(io(q).p);','for (T* q = nx; q != d; ) destroy1(q++);','for (T* q = nx; q != d; q++) destroy1(q);']
N=['T* nx = d;','T* const nx0 = d; T* nx = nx0;','T* nx; nx = d;','const T* nx = d;','It nz = d; T*& nx = nz.p;']
ex='static void construct1x(T* p, const T& v) { construct(p, v); } static void construct1y(T*& p, const T& v) { construct(p++, v); } static void dx(T* p) { destroy1(p); } '
for l in L:
 for c in C:
  for n in N:
   for sh in range(4):
    if sh==0: z='GV_AI static T* z1(It a, It b, T* d) { %s try { %s } catch (...) { %s throw; } return d; } GV_AI static T* z(It a, const It& b, T* d) { return z1(a, b, d); }'%(n,l,c)
    if sh==1: z='GV_AI static T* z(It a, const It& b, T* d) { %s try { %s } catch (...) { %s throw; } return d; }'%(n,l,c)
    if sh==2: z='GV_AI static T* z1(It a, It b, T* d0) { T* d = d0; %s try { %s } catch (...) { %s throw; } return d; } GV_AI static T* z(It a, const It& b, T* d) { return z1(a, b, d); }'%(n.replace('= d','= d0'),l,c)
    if sh==3: z='GV_AI static T* z1(It a, It b, T* nx) { T* d = nx; try { %s } catch (...) { %s throw; } return d; } GV_AI static T* z(It a, const It& b, T* d) { return z1(a, b, d); }'%(l,c)
    if sh==3 and n!=N[0]: continue
    J.append((s[:i]+ex+z+s[j:],(l,c,n,sh)))
print(len(J))
run('00c36200','fn_00c36200',J,['-O2'],5)
