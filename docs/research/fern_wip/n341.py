import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/loc/ct4.cpp').read(); s=s.replace('Ss name2() const','Ss name3() const { return Ss(n, Ss::Tdi()); } Ss name2() const'); i=s.index('struct Lc3_loc2 {'); s=s[:i]
s=s.replace('extern "C" { void ex_00bb8614(...);','extern "C" { void ex_00bb8614(...);\nstatic void __attribute__((noinline)) stub_00bb71ec(Lf_loc2* t, int c, const char* q) { ex_00bb8614(t, c, q, 2); }\nstatic void __attribute__((noinline)) stub_00bb8f28(Li_loc2* t, const Li_loc2& r) { ex_00bb8614(t, &r, 3); }')
s=s.replace('struct Li_loc2 : Fc_loc2 {','struct Li_loc2 : Fc_loc2 { Li_loc2(const Li_loc2& r) __asm__("stub_00bb8f28");',1).replace('Lc_loc2(const char* q, int c);','Lc_loc2(const Lc_loc2& a, const char* q, int c);',1)
s=re.sub(r'static void __attribute__\(\(noinline\)\) stub_00bb8f28.*\n','',s)
s=s.replace('struct St_loc2','__attribute__((noinline)) Li_loc2::Li_loc2(const Li_loc2& r) { ex_00bb8614(this, &r, 3); }\nstruct St_loc2') if 'struct St_loc2' in s else s+'__attribute__((noinline)) Li_loc2::Li_loc2(const Li_loc2& r) { ex_00bb8614(this, &r, 3); }\nstruct St_loc2 : Ss { St_loc2(const char* q) : Ss(q) {} ~St_loc2() { for (int i = 0; i < 2; ++i) ; } };\n'
H=['int h = cq_loc2(i.@1(), "*");','bool h = cq_loc2(i.@1(), "*") != 0;']
J=[]
for (a,h),n1,n2,g in itertools.product(enumerate(H),('name3',),('name','name2','name3'),(0,)):
  b='Lc_loc2::Lc_loc2(const Lc_loc2& a, const char* q, int c) : p(new Li_loc2(*a.p)) { try { Lf_loc2 i(a.p->m_c, a.p->m_nm.my()); '+h.replace('@1',n1)+' stub_00bb71ec(&i, c, q); if (h%s && cq_loc2(i.%s(), "*") == 0) throw re_loc2(St_loc2("bad locale name")); stub_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }\n'%('' if a else ' != 0',n2)
  J.append(((s if g==0 else s.replace('#define GS_TIDY_DTOR\n',''))+b,(a,n1,n2,g)))
for ad in ('00bb9b8c',):
  R=run(ad,'_ZN7Lc_loc2C1ERKS_PKci',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:9]); open(S+'/%s.cpp'%('l9'+ad[4:]),'w').write(J[R[0][2]][0])
