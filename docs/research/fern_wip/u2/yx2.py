import re,os
S=os.environ['S']; z=open(S+'/u2/yx1.py').read().split('O=[]',1); exec(z[0])
src_=z[1].split("A('00a9db64'")[0]
O=[]
exec(src_)
O2=[]
for hh,b in O:
  hh=hh.replace(stub('void','stub_00aa6e64','F3*, int, int'),'extern "C" void fn_00aa6e64(F3*, int, int);\n'); b=b.replace('stub_','fn_')
  O2.append((hh,b))
  O2.append((hh.replace('u16* p = (u16*)t; u16* q = p + 1; u16* r = p + 2; s64 v = ((u64)*r << 32 | *p) | (*q << 16 | (u64)1 << n); p[0] = v; p[1] = v >> 16; p[2] = v >> 32;','sx((u16*)t, (u16*)t + 1, (u16*)t + 2, n);').replace('static inline void sb','static inline void sx(u16* p, u16* q, u16* r, int n) { s64 v = ((u64)*r << 32 | *p) | (*q << 16 | (u64)1 << n); *p = v; *q = v >> 16; *r = v >> 32; }\nstatic inline void sb'),b))
O=O2
A('00a9db64','Vo* v, int k','P2Voi',O,'void',1500)
