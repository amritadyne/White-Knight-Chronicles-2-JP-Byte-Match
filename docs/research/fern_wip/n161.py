import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a in ('00d173d8','00d174d8'):
  x=open(S+'/x9_%s.cpp'%a).read().replace('Mp_%s(const void* p) __asm__'%a,'Mp_%s(const Pr_%s* p) __asm__'%(a,a)); J=[(x,0)]
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00ee0178'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
g='Sh* const& g(int i) const { return m_48[i]; }'; assert g in x
for g2 in ('Sh* const& g(int i) const { return *(Sh**)((u32)m_48 + i * 4); }','Sh* g(int i) const { Sh** p = m_48 + i; return *p; }','Sh* g(int i) const { Sh** p = &m_48[i]; u32 h = (u32)p; return *(Sh**)h; }','Sh* const* gp(int i) const { return m_48 + i; } Sh* g(int i) const { return *gp(i); }','struct Vp { Sh* s; } ; Sh* g(int i) const { return ((Vp*)m_48 + i)->s; }','Sh* g(int i) const { u32 h = (u32)(m_48 + i); return *(Sh**)h; }'):
 for loop in ('for (int i = v.n - k; i < v.n; i++) {','for (int i = v.n - k; v.n > i; i++) {','int i = v.n - k; if (i < v.n) do {','int n = v.n; int i = n - k; for (; i < v.n; ++i) {'):
  for c in ('E& e = v.d[i]; const Sh* s = e.a->g(1); if (s->q5() || s->q4() || e.b->q5() || e.b->q4())','E* e = v.d + i; const Sh* s = e->a->g(1); if (s->q5() || s->q4() || e->b->q5() || e->b->q4())','const E& e = v.at(i); if (e.sa()->q5() || e.sa()->q4() || e.sb()->q5() || e.sb()->q4())','E& e = v.d[i]; if (is(e.a->g(1)) || is(e.b))','int a = 0; E& e = v.d[i]; if (is(e.a->g(1)) || is(e.b))'):
   for sw in ('int q = m++; sw(v.d[q], v.d[i]);','int q = m; m = q + 1; sw(v.d[i], v.d[q]);','sw(v.d[m++], v.d[i]);'):
    y=x[:x.index('extern "C"')].replace(g,g2).replace('struct E { Ob* a; Sh* b; float f; }','struct E { Ob* a; Sh* b; float f; const Sh* sa() const { return a->g(1); } const Sh* sb() const { return b; } }').replace('int c; };','int c; E& at(int i) { return d[i]; } };').replace('return s->ty() == 5 || s->ty() == 4;','return s->q5() || s->q4();')
    J.append((y+'extern "C" void fn_00ee0178(Ar& v, int& m, int k) { %s %s { %s } %s }\n'%(loop,c,sw,'} while (++i < v.n);' if ' do {' in loop else '}'),(g2[:40],loop,c,sw)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
a='00aa9c3c'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('static inline Rc'); j=x.index('extern int g_0141c3d0_'); G='g_0153abd0_'
for t in ('int i = 0; for (; i < G.m_8; i++) if (G.m_4[i].id == t) break; return i < G.m_8 ? &G.m_4[i] : &G.m_4[G.m_12];','Rc_00aab074* r = 0; for (int i = 0; i < G.m_8; i++) if (G.m_4[i].id == t) { r = &G.m_4[i]; break; } if (r) return r; return &G.m_4[G.m_12];','int i; for (i = 0; i < G.m_8; i++) if (t == G.m_4[i].id) goto f; i = G.m_12; f: return &G.m_4[i];','for (int i = 0; i < G.m_8; i++) if (G.m_4[i].id == t) return G.m_4 + i; return G.m_4 + G.m_12;','for (int i = 0; i < G.m_8; i++) if (id(i) == t) return &G.m_4[i]; return &G.m_4[G.m_12];','int i = 0; while (i < G.m_8) { if (G.m_4[i].id == t) return &G.m_4[i]; i++; } return &G.m_4[G.m_12];','int i = 0; while (i < G.m_8 && G.m_4[i].id != t) i++; if (i == G.m_8) i = G.m_12; return &G.m_4[i];'):
 for h in ('int t = fn_00aacba8(); ','const int t = fn_00aacba8(); Gr_00aab074& q = G; '):
  for body in (0,1,2):
   y=x[:i]+'static inline int id(int i) { return G.m_4[i].id; } static inline Rc_00aab074* fi() { %s }\n'.replace('%s',h+(t.replace('G.','q.') if 'q =' in h else t)).replace('G.',G+'.').replace('= G;','= '+G+';')+x[j:]
   if body:
     k=y.index('int f_00aa9c3c()'); lg=re.search(r'if \(g_0141c3d0_.*?;',y[k:])[0]
     y=y[:k]+('int f_00aa9c3c() { Rc_00aab074* r = fi(); if (r->m_12 > 0) { r->m_12--; return 1; } %s return 0; }\n' if body==1 else 'int f_00aa9c3c() { Rc_00aab074* r = fi(); if (r->m_12 <= 0) { %s return 0; } r->m_12--; return 1; }\n')%lg
   J.append((y,(t,h,body)))
sy='_Z10f_%sv'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
