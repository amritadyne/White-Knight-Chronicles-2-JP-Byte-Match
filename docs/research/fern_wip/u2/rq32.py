import os,sys,re
S=os.environ['S']
sys.path.insert(0,S+'/u2')
import tryd
z=open(S+'/u2/last_00b5888c.cpp').read(); a=z.index('struct Bb :'); b=z.index('struct T { int z; Q'); f=z.index('void f(')
z=z.replace('t->e = 0; t->k = 0;','t->k = 0; t->e = 0;')
V=[];N=[]
B=['struct Bb : stub_C { u32 rc; Pq b; virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pq b; Bb() { cl(); } void cl() volatile { b.a = 0; b.b = 0; } virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pr b; Bb() { cl(); } void cl() volatile { b.a = 0; b.b = 0; } virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pr b; Bb() { b.a = 0; b.b = 0; } virtual ~Bb(); };','struct Bb : stub_C { u32 rc; Pr b; Bb() { b.cl(); } virtual ~Bb(); };']
D=['struct D : Bb { u32 v; D() : v(0) {} virtual ~D(); };','struct D : Bb { u32 v; D() { cl(); } void cl() volatile { v = 0; } virtual ~D(); };','struct D : Bb { u32 v; D() {} virtual ~D(); };','struct D : Bb { u32 v; D(u32 x) : v(x) {} virtual ~D(); };']
M=['D* p = NEW; D* r = NEW; p->v = a; r->v = b;','D* p = NEW; Z(p) D* r = NEW; Z(r) p->v = a; r->v = b;','D* p = NEW; D* r = NEW; p->sv(a); r->sv(b);','D* p = NEW; D* r = NEW; Op ox((Rx*)(void*)p); ']
old='D* p = new D; D* r = new D; p->v = a; r->v = b;'; assert old in z
for bb in B:
 for d in D:
  for m in M[:3]:
   if ('Z(' in m) != ('D() {}' in d): continue
   w=z[:a]+'struct Pr { u32 a, b; void cl() volatile { a = 0; b = 0; } };\n'+bb+' '+d.replace('virtual ~D','void sv(u32 x) volatile { v = x; } virtual ~D')+'\n'+z[b:]
   w=w.replace(old,m.replace('NEW','new D(0)' if 'u32 x)' in d.split('sv')[0] and 'D(u32' in d else 'new D').replace('Z(p)','p->v = 0;').replace('Z(r)','r->v = 0;'))
   V.append(w); N.append((B.index(bb),D.index(d),M.index(m)))
r=tryd.score('00b5888c',V,['-O3']); o=sorted(range(len(V)),key=lambda i:r[i][0]); print([(r[i][0],N[i]) for i in o[:8]])
m=o[0]; print('; '.join(r[m][1])[:1300]); open(S+'/u2/last_00b5888c.cpp.b','w').write(V[m])
if r[m][0]==0: open(S+'/gm/o3_00b5888c.cpp','w').write(V[m])
