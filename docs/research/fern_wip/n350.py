import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/loc/loc6.cpp').read(); s=s[:s.index('struct Cv_loc')]; k=s.index('Lf_loc* Lf_loc::add('); s=s[:k]
s=s.replace('static Lf_loc* add(Lf_loc* t, int c, const char* q);','')
s+='extern "C" { void ex_x(...); static void __attribute__((noinline)) stub_00bb71ec(Lf_loc* t, int c, const char* q) { ex_x(t, c, q); } }\n'
A={'assign':'o.assign(fn_00bbece4(63, 0));','asng':'o.asng(fn_00bbece4(63, 0));','asnj':'{ const char* z = fn_00bbece4(63, 0); u32 k = Tr<char>::len(z); if (o.inside(z)) o.assigng(o, z - o.my(), k); else if (o.grow(k)) { memcpy(o.my(), z, k); o.eos(k); } }'}
J=[]
for (n,a),m in itertools.product(A.items(),('l(0), v(*fn_00bbe51c())','l(0), v(*fn_00bbe51c()), o(), n()')):
  J.append((s+'Lf_loc::Lf_loc(int c, const char* q) : %s { %s stub_00bb71ec(this, c, q); }\n'%(m,a),(n,)))
R=run('00bb81c0','_ZN6Lf_locC1EiPKc',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:9]); open(S+'/l981c0.cpp','w').write(J[R[0][2]][0])
