import os,sys
S=os.environ['S']
sys.path.insert(0,S+'/u2')
from rp1 import *
s=open('/home/user/land/src/game/o3_00afe0cc.cpp').read().replace('_00afe0cc',''); H=s[:s.index('struct T { int z[5]')]
V=[]
for bf in ('Bf b;','Pq b;'):
 for bc in ('struct Bb : stub_C { u32 rc; %s Bb() {} virtual ~Bb(); }; struct D : Bb { u32 v; D() : v(0) {} virtual ~D(); };'%bf,'struct Bb : stub_C { u32 rc; %s virtual ~Bb(); }; struct D : Bb { u32 v; D() { v = 0; } virtual ~D(); };'%bf):
  for t in ('u32 a, b; X; D* p = new D; D* r = new D; p->v = a; r->v = b;','u32 b, a; X; D* p = new D; D* r = new D; p->v = a; r->v = b;'):
   for asg in ('t->x = Op((Rx*)(void*)p); t->y = Op((Rx*)(void*)r); t->x2 = t->x; t->y2 = t->y;','t->x = (Rx*)(void*)p; t->y = (Rx*)(void*)r; t->x2 = t->x; t->y2 = t->y;'):
    for sg in ('T* t','volatile T* t_c'):
     for q in ('Q* q = t->q; fn_00b78e2c(q, &a); fn_00b78e38(q, &b)','fn_00b78e2c(t->q, &a); fn_00b78e38(t->q, &b)'):
      V.append(H+'struct Pq { u32 a, b; Pq() : a(0), b(0) {} };\nstruct Q; extern "C" { void fn_00b78e2c(Q*, u32*); void fn_00b78e38(Q*, u32*); }\n'+bc+'\nstruct T { int z; Q* q; Op x, y, x2; int w[3]; Op y2; u32 k; char g[960]; u32 e; };\nvoid f(%s) { %s%s %s t->e = 0; t->k = 0; }\n// as ._Z1fP%s1T 00b5888c\n'%(sg,'T* t = (T*)t_c; ' if '_c' in sg else '',t.replace('X',q),asg,'V' if '_c' in sg else ''))
z='// the function starts at 12 mod 16 in the original file\n__asm__(".text\\n\\tnop\\n\\tnop\\n\\tnop\\n");\n'
go('00b5888c',[z+v for v in V])
