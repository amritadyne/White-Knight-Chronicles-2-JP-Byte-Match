import os,sys,re
S=os.environ['S']
sys.path.insert(0,S+'/u2')
from rp1 import *
z=open(S+'/u2/last_00b5888c.cpp').read(); i=z.index('struct Pq {'); j=z.index('struct Q; extern'); a=z.index('struct Bb :'); b=z.index('struct T { int z; Q')
V=[];N=[]
for pq in ('struct Pq { u32 a, b; Pq() : a(0), b(0) {} };','struct Pq { u32 a, b; Pq() { a = 0; b = 0; } };','struct Pq { u32 a, b; Pq() { b = 0; a = 0; } };','struct Pq { u32 a, b; Pq() { clr(); } void clr() volatile { a = 0; b = 0; } };','struct Pq { u32 a, b; Pq() { clr(); } void clr() { a = 0; b = 0; } };','struct Pq { void* a; void* b; Pq() : a(0), b(0) {} };','struct Pq { u32 a; void* b; Pq() : a(0), b(0) {} };','struct Pq { void* a; u32 b; Pq() : a(0), b(0) {} };'):
 for bb in ('struct Bb : stub_C { u32 rc; Pq b; virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pq b; Bb() {} virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pq b; Bb() { ini(); } void ini() volatile {} virtual ~Bb(); };','struct B0 : stub_C { u32 rc; }; struct Bb : B0 { Pq b; Bb() {} virtual ~Bb(); };'):
  for d in ('struct D : Bb { u32 v; D() : v(0) {} virtual ~D(); };','struct D : Bb { u32 v; D() { v = 0; } virtual ~D(); };','struct D : Bb { u32 v; D() { clr(); } void clr() volatile { v = 0; } virtual ~D(); };','struct D : Bb { void* v; D() : v(0) {} virtual ~D(); };','struct D : Bb { int v; D() : v(0) {} virtual ~D(); };'):
   w=z[:i]+pq+'\n'+z[j:a]+bb+' '+d+'\n'+z[b:]
   if 'void* v;' in d: w=w.replace('p->v = a; r->v = b;','p->v = (void*)a; r->v = (void*)b;')
   V.append(w); N.append((pq[10:50],bb[-50:],d[-50:]))
import tryd
r=tryd.score('00b5888c',V,['-O3']); o=sorted(range(len(V)),key=lambda i:r[i][0]); print([(r[i][0],N[i]) for i in o[:4]])
m=o[0]; print('; '.join(r[m][1])[:1500]); open(S+'/u2/last_00b5888c.cpp','w').write(V[m])
