exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
import itertools
O=[]
for cs in itertools.product(('','(int)'),repeat=4):
 C=['%sfn_00a%s(h, o + %d)'%(c,n,k) for c,(n,k) in zip(cs,(('4163c',0),('4176c',4),('4163c',8),('4189c',12)))]
 h='extern "C" { void* fn_00a4163c(void*, char*); void* fn_00a4176c(void*, char*); void* fn_00a4189c(void*, char*); }\n'
 O+=[(h,'if ('+' && '.join(C)+') return 0; return -21;'),(h,'if (!%s) return -21; if (!%s) return -21; if (%s) { if (%s) return 0; } return -21;'%tuple(C)),(h,' '.join('if (!%s) return -21;'%c for c in C)+' return 0;')]
go('00a5dabc','void* h, char* o','PvPc',O,'int')
O=[]
for t in ('void*','int'):
 for r in ('int','void*'):
  for n,d in sf(r,'00a3fc2c','Hq**'):
   for b in ('if (h && h->m_4) { h->m_4 = 0; if (!F(A)) return 0; } return -21;','if (h == 0) return -21; if (h->m_4 == 0) return -21; h->m_4 = 0; if (F(A)) return -21; return 0;','if (!h || !h->m_4) return -21; h->m_4 = 0; return F(A) ? -21 : 0;','if ((int)h && h->m_4) { h->m_4 = 0; if (!F(A)) return 0; } return -21;'):
    O.append(('struct Hq { int m_0; %s m_4; };\n'%t+d,b.replace('F(',n+'(').replace('A','(Hq**)((u32)&h & ~15)')))
go('00a5e344','Hq* h','P2Hq',O,'int')
O=[]
for v in ('int vb = p->b; int va = p->a;','const Pp* q = p; int vb = q->b; int va = q->a;','Pp v; const Pp& q = *p; v.b = q.b; v.a = q.a;','Pp v = mp(p->a, p->b);','Pp v = cp(p);','Pp v; asg(&v, p);'):
 for cv in ('const ',''):
  h='struct Pp { int a, b; }; struct Vt { int z[3]; void (*m_12)(void*, Pp); u32 (*m_16)(void*, Pp); }; extern "C" { extern const Vt g_01354784_; extern void* g_015349d0_[]; }\n'+stub('int','stub_00a5a344','int')+stub('int','stub_00a5a0d8','int')+'static inline Pp mp(int a, int b) { Pp r; r.b = b; r.a = a; return r; }\nstatic inline Pp cp(const Pp* p) { Pp r; r.b = p->b; r.a = p->a; return r; }\nstatic inline void asg(Pp* d, const Pp* p) { d->b = p->b; d->a = p->a; }\nstatic inline u32 cl(int a, int b) { Pp p; p.b = b; p.a = a; return g_01354784_.m_16(g_015349d0_[0], p); }\nstatic inline u32 c2(Pp q) { Pp p; p.b = q.b; p.a = q.a; return g_01354784_.m_16(g_015349d0_[0], p); }\nstatic inline u32 c3(const Pp& q) { return g_01354784_.m_16(g_015349d0_[0], q); }\n'
  for c in (('cl(va, vb)',) if 'va' in v else ('c2(v)','cl(v.a, v.b)','c3(v)')):
   O.append((h,v+' int r = stub_00a5a344(1); if (r) return r; for (;;) { if (!%s) return r; r = stub_00a5a0d8(1); if (r) return r; }'%c))
go('00a5a53c','int, const Pp* p','iPK2Pp',O,'int')
E2='extern "C" u32 fn_00a2e6f8(u32);\nstatic inline u32 ck(u32 x) { return fn_00a2e6f8(x); }\n'
t=open(S+'/u2/g3.py').read(); t=t[t.index("import random"):t.index("O=[('struct Ht;")]
t=t.replace("for z in ('0','r'):","for z in ('0','r')[k%2:k%2+1]:").replace('if (r) return r; %s g.m_f(&v); return 0;','if (!r) { %s g.m_f(&v); r = 0; } return r;').replace("O3 o; Ev v; u32 r","O3 o; Ev v; u32 r")
exec(t)
t2=t.replace('u32 r = ck(g_01531664_->m_f(a, id, &o));','u32 e = ck(g_01531664_->m_f(a, id, &o)); u32 r = e;').replace('if (!r)','if (e == 0)').replace("=\' = %s;\'%z","").replace("('0','r')","('0','e')")
exec(t2)
