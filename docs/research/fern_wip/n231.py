import os,sys; S=os.environ['S']; sys.argv=['x','none']; s=open(S+'/n230.py').read(); exec(s[:s.index("B='struct Lv_X")])
H='''struct Lv_X { u32 z[21]; }; struct Cv_X { u32 a, b; };
struct Lf_X { Lk_X l; Lv_X v; Ss o, n; Lf_X(const char* q) __asm__("fn_00bb247c"); ~Lf_X() __asm__("fn_00bb0f00"); };
struct Sc_X : Ss { Sc_X(const Ss& s) __asm__("fn_00bce360"); };
void operator delete(void*) throw() __asm__("fn_00bada68");
extern "C" { Cv_X fn_0102b580(const Lf_X*); Fc_X* fn_00bb0b1c(const Lc_X*, sz); void fn_0102b5c4(const Fc_X*); void fn_00bb0aa8(const Fc_X*); void fn_00bbacec(const Lf_X&, int, Li_X*, const Lc_X*); void fn_00bb5750(const Lf_X&, int, Li_X*, const Lc_X*);
 extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Id_X { sz i; operator sz() __asm__("fn_0102b618"); };
extern Id_X g_01552cc8, g_0157f540, g_01557118, g_0155711c, g_0157f46c;
extern const Fc_X *g_01557128, *g_0157f544, *g_01557120, *g_0157f468;
struct bc_X : std::exception { bc_X() throw() {} virtual ~bc_X() throw(); virtual const char* what() const throw(); };
struct Cb_X : Fc_X { Cb_X(u32 r = 0) : Fc_X(r) {} virtual ~Cb_X(); };
struct Ct_X : Cb_X { void *a, *b, *c; int d; Ct_X(const Lf_X& i, sz r = 0) : Cb_X(r) { init(i); } virtual ~Ct_X(); void init(const Lf_X&) { @I } static sz cat(const Fc_X** p = 0) __asm__("fn_01042d88"); };
struct Ng_X : Fc_X { Cv_X v; Ng_X(const Lf_X& i, sz r = 0) : Fc_X(r) { init(i); } Ng_X(sz r = 0) : Fc_X(r) { Lf_X i("C"); init(i); } virtual ~Ng_X(); void init(const Lf_X& i) { v = fn_0102b580(&i); } static sz cat(const Fc_X** p = 0) { if (p != 0 && *p == 0) *p = new Ng_X; return 4; } };
struct Np_X : Fc_X { Cv_X v; Np_X(const Lf_X& i, sz r = 0) : Fc_X(r) { init(i); } Np_X(sz r = 0) : Fc_X(r) { Lf_X i("C"); init(i); } virtual ~Np_X(); void init(const Lf_X& i) { v = fn_0102b580(&i); } static sz cat(const Fc_X** p = 0) { if (p != 0 && *p == 0) *p = new Np_X; return 4; } };
struct Pu_X : Fc_X { u32 z[4]; Pu_X(const Lf_X& i, sz r = 0) : Fc_X(r) { init(i); } virtual ~Pu_X(); void init(const Lf_X& i) __asm__("fn_01042f04"); };
struct Vb_X : Fc_X { Vb_X(u32 r = 0) : Fc_X(r) {} virtual ~Vb_X(); };
struct Cc_X : Vb_X { Cc_X(const Lf_X& i, sz r = 0) : Vb_X(r) { init(i); } Cc_X(sz r = 0) : Vb_X(r) { Lf_X i("C"); init(i); } virtual ~Cc_X(); void init(const Lf_X&) {} static sz cat(const Fc_X** p = 0) { if (p != 0 && *p == 0) *p = new Cc_X; return 2; } };
template <class F> static inline const F& uf_X(const Lc_X& c, Id_X& id, const Fc_X*& sv) {
  Lk_X l(0); const Fc_X* ps = sv; sz i = id; const Fc_X* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_X(); else { pf = ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }
  return *(const F*)pf;
}
extern "C" const Pu_X& fn_00bce350(const Lc_X&);
'''
def add(F,i,s,uf=None): return 'if (l == 0) Li_X::add(p, new %s(i), %s); else Li_X::add(p, (Fc_X*)&%s, %s);'%(F,i,uf or 'uf_X<%s>(*l, %s, %s)'%(F,i,s),i)
M='Li_X* f_X(const Lf_X& i, int c, Li_X* p, const Lc_X* l) { if (((1 << Ct_X::cat()) >> 1 & c) != 0) { @0 } if ((c & 8) != 0) { @1 @2 @3 } if ((c & 2) != 0) { @4 } fn_00bbacec(i, c, p, l); fn_00bb5750(i, c, p, l); p->m_c = c | p->m_c; p->m_nm.assign(Sc_X(i.n), 0, (u32)-1); return p; }'
for k,x in enumerate((add('Ct_X','g_01552cc8','g_01557128'),add('Ng_X','g_0157f540','g_0157f544'),add('Np_X','g_01557118','g_01557120'),add('Pu_X','g_0155711c','','fn_00bce350(*l)'),add('Cc_X','g_0157f46c','g_0157f468'))): M=M.replace('@%d'%k,x)
V=[(H+M).replace('@I',i) for i in ('a = g_01435074; b = g_014351b8; c = g_014351bc; d = 0;','struct T { void *a, *b, *c; int d; } t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; *(T*)&a = t;','{ void* x = g_01435074; void* y = g_014351b8; void* z = g_014351bc; a = x; b = y; c = z; d = 0; }','b = g_014351b8; c = g_014351bc; a = g_01435074; d = 0;','@Z')]
V[-1]=V[-1].replace('void *a, *b, *c; int d; Ct_X','Tv_X v; Ct_X').replace('@Z','v = gt_X();').replace('struct Cb_X :','struct Tv_X { void *a, *b, *c; int d; }; static inline Tv_X gt_X() { Tv_X t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }\nstruct Cb_X :')
J=V
if __name__=='__main__': go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',[v.replace('static void add(Li_X','static void add(Li_X') for v in V])
