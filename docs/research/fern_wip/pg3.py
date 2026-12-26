import pg2
from pg2 import *
O=dict(F); F.clear()
for a,g in (('00ae7210','00ae6c50'),('00ae730c','00ae6c50'),('00ae7dd8','00ae7814'),('00ae7ed4','00ae7814')):
  bv,dv=(('lbl_01366330','lbl_01366258') if g=='00ae6c50' else ('lbl_013662e8','lbl_01366230'))
  h='struct T;\n'+X(a,'void fn_%s(T*)'%g)
  for S1 in ('t->f = -1; t->vt = %s;','t->vt = %s; t->f = -1;'):
    for ty in ('Vt','char'):
      e='struct Vt { u32 z[4]; };\nextern "C" %s %s[], %s[];\n'%(ty,bv,dv)+h+'struct T { const void* vt; int f; };\n'
      F.setdefault(a,[]).extend([e+'struct G { T* t; G(T* x) : t(x) {} ~G() { t->vt = %s; } };\n'%bv+'void f(T* t) { %s try { fn_%s(t); } catch (...) { t->vt = %s; throw; } }'%(S1%dv,g,bv),
       e+'struct G { T* t; bool k; ~G() { if (k) t->vt = %s; } };\n'%bv+'void f(T* t) { G g; g.t = t; g.k = true; %s fn_%s(t); g.k = false; }'%(S1%dv,g)])
  for k in (1,2):
    # real virtual base with trivially dead first store
    for b in ('struct B { virtual ~B(); int f; };\ninline B::~B() {}\n',):
      F[a].append(h+'struct __attribute__((visibility("default"))) B { int z; };\n')
F2={}
for a in list(F):
  F[a]=[x for x in F[a] if ' f(T' in x]
  g=pg1.O if hasattr(pg1,'O') else None
  gg='00ae6c50' if a in('00ae7210','00ae730c') else '00ae7814'
  h='struct D;\n'+X(a,'void fn_%s(D*)'%gg)
  for own in ('t','x'):
    F[a]+=[h+'struct B { virtual void v0(); virtual ~B() {} int f; B() { f = -1; } };\nstruct D : B { virtual void v0(); D(); void in() { fn_%s(this); } };\nD::D() { in(); }\n// as ._ZN1DC1Ev 0'%gg,
     h+'struct B { virtual void v0(); ~B() {} int f; B(int x) : f(x) {} };\nstruct D : B { virtual void v0(); D(); };\nD::D() : B(-1) { D* t = this; fn_%s(t); }\n// as ._ZN1DC1Ev 0'%gg,
     h+'struct B { virtual void v0(); ~B() {} int f; };\nstruct D : B { virtual void v0(); D(); };\nD::D() { f = -1; fn_%s(this); }\n// as ._ZN1DC1Ev 0'%gg]
a='00acc2d0'; F[a]=[]
T=P+'struct T; struct Vt { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void open(void*); };\nstruct Md { u32 ty; u32 ow; u32 z[2]; u32 a; u32 id; }; struct Op { u32 z[9]; Md* m; }; struct T { u32 z[16]; Vt* n; };\n'+X(a,'void fn_00acb11c(T*, Op*, void*, int, void*)','void fn_00acbf3c(T*, Op*, void*, int, void*)')
add(a,V(T+'@0void f(T* t, Op* o, void* a, void* b, void* c) { if (a) fn_00acb11c(t, o, a, 0, c); else if (b) fn_00acbf3c(t, o, b, 0, c); else @1 }',['static inline void nx(T* t, Op* o) { Vt* n = t->n; if (likely(n != 0)) n->open(o); }\n','static inline void nx(T* t, Op* o) { if (likely(t->n != 0)) t->n->open(o); }\n'],['if (!c) { Md* m = o->m; if (unlikely(m->ty == 16)) { if (likely(m->a != 0) || m->id != (u32)t->n) nx(t, o); else m->ow = 0; } else nx(t, o); }','{ if (c) return; Md* m = o->m; if (unlikely(m->ty == 16) && unlikely(m->a == 0) && m->id == (u32)t->n) m->ow = 0; else nx(t, o); }','if (!c) { Md* m = o->m; if (unlikely(m->ty == 16) && unlikely(m->a == 0) && m->id == (u32)t->n) m->ow = m->a; else nx(t, o); }','if (!c) { Md* m = o->m; if (unlikely(m->ty == 16) && unlikely(m->a == 0)) { Vt* n = t->n; if (m->id == (u32)n) { m->ow = 0; return; } } nx(t, o); }']))
if __name__=='__main__': run(1000)
