import os,sys; S=os.environ['S']; W0=sys.argv[1:]; sys.argv=[sys.argv[0],'none']; exec(open(S+'/n212.py').read())
def go2(a,sy,bodies,dt=D,sub=()):
  J=[]
  for td in (0,1):
   for th in (0,1):
    for ai in (0,1):
     for k,b in enumerate(bodies):
      h=loc.base(th,ai,'grow').replace('@D',dt)
      if td: h='#define GS_TIDY_DTOR\n'+h
      for u,v in sub: assert u in h,u; h=h.replace(u,v)
      J.append(((h+b+'\n').replace('_X','_'+a),(td,th,ai,k)))
  sy=sy.replace('X',a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print(a,[(r[0],J[r[2]][1]) for r in R][:4])
N='extern "C" void fn_00b900b0(void (*)()) throw(); extern "C" void* fn_00ba0ff8(sz) @T;\nnamespace std { struct bad_alloc : exception { bad_alloc() throw() {} virtual ~bad_alloc() throw(); virtual const char* what() const throw(); }; }\nstatic inline void nm_X() { static const std::bad_alloc nomem; throw nomem; }\nextern Li_X* g_01552cc4; struct Lf_X { u32 z[36]; Lf_X(const char* q) __asm__("fn_00bb247c"); ~Lf_X() __asm__("fn_00bb0f00"); }; extern "C" void fn_00bb75f4(Lf_X&, int, Li_X*, const Lc_X*);\nstatic inline void cs_X(Ss* t, const Ss& s) { u32 k = s.size(); if (t != &s) { if (t->grow(k)) { memcpy(t->my(), s.my(), k); t->eos(k); } } }\n'
C='Li_X::Li_X(const Li_X& r) : Fc_X(1), m_v(0), m_n(r.m_n), m_c(r.m_c), m_x(r.m_x)%s if (&r == g_01552cc4) { Lf_X i("C"); fn_00bb75f4(i, 63, this, 0); } else { Lk_X l(0); if (0 < m_n) { m_v = (Fc_X**)fn_00ba0ff8(m_n * 4); if (m_v == 0) nm_X(); for (sz n = m_n; 0 < n; ) { --n; Fc_X* f = r.m_v[n]; m_v[n] = f; if (f != 0) f->inc(); } } } }'
if not W0 or '7f28' in W0:
  B='struct Lv_X { u32 z[21]; }; extern "C" Lv_X* fn_00bbe51c() @T;\nstruct Lf_X { Lk_X l; Lv_X v; Ss o, n; Lf_X(int c, const char* q); ~Lf_X(); static void add(Lf_X* t, int c, const char* q) __asm__("fn_00bb71ec"); };\n'
  V=[]
  for t in ('','throw()'):
   for s in ('Lf_X::Lf_X(int c, const char* q) : l(0), v(*fn_00bbe51c()) { o.assign(fn_00bbece4(63, 0)); add(this, c, q); }','Lf_X::Lf_X(int c, const char* q) : l(0), v(*fn_00bbe51c()) { o = fn_00bbece4(63, 0); add(this, c, q); }','Lf_X::Lf_X(int c, const char* q) : l(0) { v = *fn_00bbe51c(); o.assign(fn_00bbece4(63, 0)); add(this, c, q); }'): V.append((B+s).replace('@T',t))
  go2('00bb7f28','_ZN11Lf_XC1EiPKc',V)
if not W0 or '92ec' in W0:
  V=['Lc_X& Lc_X::add(Fc_X* f, sz id, sz c) { if (1 < p->m_r) { p->dec(); p = new Li_X(*p); } Li_X::add(p, f, id); if (c != 0) p->m_nm%s; return *this; }'%q for q in (' = "*"','.assign("*")')]
  go2('00bb92ec','_ZN11Lc_X3addEP11Fc_Xjj',V,sub=[('Lc_X(const Lc_X& o);','Lc_X(const Lc_X& o); Lc_X& add(Fc_X* f, sz id, sz c);'),('static void add(Li_X* t, Fc_X* f, sz id);','static void add(Li_X* t, Fc_X* f, sz id) __asm__("fn_00bb6d64"); Li_X(const Li_X& r) __asm__("fn_00bb8f28");')])
if not W0 or '8f28' in W0:
  V=[(N.replace('@T',t)+C%q) for t in ('','throw()') for q in (' { cs_X(&m_nm, r.m_nm);',', m_nm(r.m_nm) {',' { m_nm = r.m_nm;')]
  go2('00bb8f28','_ZN11Li_XC1ERKS_',V,sub=[('static void add(','Li_X(const Li_X& r); static void add(')])
CM='extern "C" int fn_00b9c258(const void*, const void*, sz) throw();\nstatic inline int cr_X(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }\nstatic inline int cq_X(const Ss& s, const char* q) { return cr_X(s, 0, s.m_n, q, fn_00b93984(q)); }\n'
if 'x' in W0:
  C2=C%', m_nm(r.m_nm, Ss::Cpy()) {'
  go2('00bb8f28','_ZN11Li_XC1ERKS_',[N.replace('@T',t)+C2 for t in ('','throw()')],sub=[('static void add(','Li_X(const Li_X& r); static void add(')])
  L='struct Lf_X { Lk_X l; u32 z[21]; Ss o, n; }; Lf_X* f_X(Lf_X* t, int c, const char* q) { const char* r = 0; if (@A) { if (c == 0) r = fn_00bbece4(63, 0); else { @L r = fn_00bbece4(63, q); } } if (r == 0) t->n.assign("*"); else if (cq_X(t->n, "*") != 0) t->n.assign(r); return t; }'
  V=[CM+L.replace('@A',x).replace('@L',y) for x in ("!(q[0] == '*' && q[1] == 0)","q[0] != '*' || q[1] != 0") for y in ('if (c != 63) { int i = 1; lp: if (i <= 6) { if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q); ++i; goto lp; } }','if (c != 63) for (int i = 1; i <= 6; ++i) if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q);','for (int i = 1; c != 63 && i <= 6; ++i) if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q);')]
  go2('00bb71ec','_Z10f_XP11Lf_XiPKc'.replace('10f','10f'),V)
  F='struct Lf_X { u32 z[29]; Ss n; Lf_X(int c, const char* q) __asm__("fn_00bb7f28"); ~Lf_X() __asm__("fn_00bb0f00"); Ss name() const { return n; } }; extern "C" void fn_00bb75f4(Lf_X&, int, Li_X*, const Lc_X*);\n'
  V=[]
  for q in ('Lc_X::Lc_X(const char* q, int c) : p(new Li_X) {','Lc_X::Lc_X(const char* q, int c) { p = new Li_X;'):
   for b in (' Li_X::init(); try { Lf_X i(c, q); if (cq_X(i.name(), "*") == 0) throw std::runtime_error("bad locale name"); fn_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }',):
    V.append(CM+F+q+b)
  for a in ('00bb8614','00bb8a9c'): go2(a,'_ZN11Lc_XC1EPKci',V,sub=[('Lc_X(const Lc_X& o);','Lc_X(const char* q, int c);')])
