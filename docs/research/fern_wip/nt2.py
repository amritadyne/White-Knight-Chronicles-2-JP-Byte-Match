import nt1; from nt1 import *
z=z.replace('fl(u32 x)','fl(void* x)').replace('u32 p;','void* p;')+'static inline u32 lb(int n) { return n ? 2 : 0; }\nstatic inline u32 lb2(int n, u32 k) { return (n ? 2 : 0) + k; }\n'
F.clear()
A=['u64 a = fn_0105ac08(lb(g.n2320)); u64 b = fn_0105ac08(lb(g.n2320) + 1); ','u32 k = g.n2320 ? 2 : 0; u64 a = fn_0105ac08(k); k = g.n2320 ? 2 : 0; k++; u64 b = fn_0105ac08(k); ','u64 a = fn_0105ac08(lb2(g.n2320, 0)); u64 b = fn_0105ac08(lb2(g.n2320, 1)); ','u64 a = fn_0105ac08(-(g.n2320 != 0) & 2); u64 b = fn_0105ac08((-(g.n2320 != 0) & 2) + 1); ','u64 a = fn_0105ac08((g.n2320 != 0) << 1); u64 b = fn_0105ac08(((g.n2320 != 0) << 1) + 1); ','u64 a = fn_0105ac08((g.n2320 != 0) << 1); u64 b = fn_0105ac08(((g.n2320 != 0) << 1) | 1); ']
for a,f_,l,s_ in itertools.product(A,FD[:2],LP[:1]+LP[2:],SH):
    x=a+f_+'g.n2320++; '+l
    C('00b7f868','i',z+'void f(int ev) { %s }'%(s_.replace('X',x).replace('Y','if (!g.b32) g.fl((void*)2000);')))
if __name__=='__main__': par('00b7f868',F['00b7f868'],90)
