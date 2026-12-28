import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/loc/loc6.cpp').read(); L=s.split('\n'); P=[]
for l in L:
  if l.startswith('Li_loc* f_loc'): break
  if re.match(r'(void Li_loc::add|Lf_loc\* Lf_loc::add|static inline int c[rq]_loc|static inline void (cs|nm|nm2)_loc|struct (Sc|Ct|Np|Pu|Cc|Tv|Ng)_loc|extern Id_loc|extern const Fc|extern "C" const Pu|namespace std)',l): continue
  P.append(l)
s='\n'.join(P)
i=s.index('static inline const Cc_loc& ue_loc'); s=s[:i]
s=s.replace('static void add(Li_loc* t, Fc_loc* f, sz id);','static void add(Li_loc* t, Fc_loc* f, sz id) __asm__("fn_00bb6d64");')
s+='''
extern Id_loc g_0157f588, g_0157f58c, g_0157f590, g_0157f594, g_0157f598, g_0157f59c, g_0157f5a0, g_0157f5a4;
extern const Fc_loc *g_0157f5a8, *g_0157f5ac, *g_0157f5b0, *g_0157f5b4, *g_0157f5c0, *g_0157f5c4;
extern "C" { int fn_00bc0098(); u32 fn_00bc110c(); }
struct Vc_loc { int a; u32 b; };
static inline Vc_loc gc_loc() { Vc_loc t; t.a = fn_00bc0098(); t.b = fn_00bc110c(); return t; }
struct Co_loc : Fc_loc { Vc_loc v; Co_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Co_loc(); void init(const Lf_loc&) { v = gc_loc(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0104991c"); };
struct Mb_loc : Fc_loc { Mb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Mb_loc() {} };
struct Ms_loc : Mb_loc { Ms_loc(const Lf_loc& i, sz r = 0) : Mb_loc(r) { init(i); } virtual ~Ms_loc(); void init(const Lf_loc&) {} static sz cat(const Fc_loc** p = 0) __asm__("fn_01049b80"); };
struct Mg_loc : Fc_loc { Cv_loc v; Mg_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Mg_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_01049ea0"); };
struct Mp_loc : Fc_loc { Cv_loc v; Mp_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Mp_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_01049d50"); };
struct Mm_loc : Fc_loc { Mm_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Mm_loc() __asm__("fn_0102bc94"); };
struct Mu_loc : Mm_loc { u32 z[8]; bool b; u32 w[2]; Mu_loc(const Lf_loc& i, sz r, bool x) : Mm_loc(r), b(x) { init(i); } virtual ~Mu_loc(); void init(const Lf_loc& i) __asm__("fn_0104a720"); };
struct U0_loc : Mu_loc { U0_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, @a) {} virtual ~U0_loc(); static sz cat(const Fc_loc** p = 0) __asm__("fn_0104abf4"); };
struct U1_loc : Mu_loc { U1_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, @b) {} virtual ~U1_loc(); static sz cat(const Fc_loc** p = 0) { if (p != 0 && *p == 0) *p = new U1_loc(Lf_loc("C")); return 3; } };
struct Tb_loc : Fc_loc { Tb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Tb_loc() {} };
struct Tg_loc : Tb_loc { u32 z[5]; Tg_loc(const Lf_loc& i, sz r = 0) : Tb_loc(r) { init(i); } virtual ~Tg_loc(); void init(const Lf_loc& i) __asm__("fn_01049ff0"); static sz cat(const Fc_loc** p = 0) __asm__("fn_0104a334"); };
struct Tp_loc : Fc_loc { Lv_loc t; Cv_loc v; Tp_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r), t(*fn_00bbe51c()) { init(i); } virtual ~Tp_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); t = i.tn(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0104a184"); };
extern "C" { const U0_loc& fn_01051114(const Lc_loc&); const U1_loc& fn_0104f618(const Lc_loc&); }
#define CAT(F) (((1 << F::cat()) >> 1 & c) != 0)
'''
s=s.replace('Ss name() const','Lv_loc tn() const { return v; } Ss name() const') if 'Ss name() const' in s else s.replace('  ~Lf_loc()','  Lv_loc tn() const { return v; }\n  ~Lf_loc()',1)
def ad(F,i,v): return 'if CAT(%s) { if (l == 0) Li_loc::add(p, new %s(i), g_0157f%s); else Li_loc::add(p, (Fc_loc*)&uf_loc<%s>(*l, g_0157f%s, g_0157f%s), g_0157f%s); } '%(F,F,i,F,i,v,i)
def au(F,i,f): return 'if CAT(%s) { if (l == 0) Li_loc::add(p, new %s(i), g_0157f%s); else Li_loc::add(p, (Fc_loc*)&%s(*l), g_0157f%s); } '%(F,F,i,f,i)
b='void x_loc(const Lf_loc& i, int c, Li_loc* p, const Lc_loc* l) { '+ad('Co_loc','588','5a8')+ad('Ms_loc','58c','5ac')+ad('Mg_loc','590','5b0')+ad('Mp_loc','594','5b4')+au('U0_loc','598','fn_01051114')+au('U1_loc','59c','fn_0104f618')+ad('Tg_loc','5a0','5c0')+ad('Tp_loc','5a4','5c4')+'}\n'
s=s+b
J=[(s.replace('@a',x).replace('@b',y),(x,y)) for x,y in (('false','true'),('true','false'))]
if __name__=='__main__':
  R=run('00bbacec','_Z5x_locRK6Lf_lociP6Li_locPK6Lc_loc',J,['-O2']); print([(x[0],J[x[2]][1],x[1][:900] if x[0]>9000 else '') for x in R]); open(S+'/w21.cpp','w').write(J[R[0][2]][0])
