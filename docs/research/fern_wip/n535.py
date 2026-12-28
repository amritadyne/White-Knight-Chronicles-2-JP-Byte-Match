import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0104f17c'; sy='_Z11fn_%sPK11Co_%sPKcS3_S3_S3_'%(a,a)
b=open(S+'/z3.cpp').read()
D='extern "C" char* fn_00b9148c(char* d, const char* s, u32 n) throw();'; M='static char* mov(char* d, const char* s, u32 n) { return fn_00b9148c(d, s, n); }'; assert D in b and M in b
E0='T::mov(my() + off, my() + off + n, k - n);'; assert E0 in b
DD={'0':(D,M),'v':('extern "C" void* fn_00b9148c(void* d, const void* s, __SIZE_TYPE__ n) throw();',M.replace('return fn','return (char*)fn')),'vv':('extern "C" void* fn_00b9148c(void* d, const void* s, __SIZE_TYPE__ n) throw();','static void mov(char* d, const char* s, u32 n) { fn_00b9148c(d, s, n); }'),'cv':(D,'static void mov(char* d, const char* s, u32 n) { fn_00b9148c(d, s, n); }')}
EE={'0':E0,'a':'E* d_ = my() + off; T::mov(d_, d_ + n, k - n);','b':'T::mov(my() + off, my() + (off + n), k - n);','c':'T::mov(my() + off, my() + n + off, k - n);','d':'T::mov(&my()[off], &my()[off] + n, k - n);','e':'T::mov(my() + off, n + (my() + off), k - n);','f':'{ E* const& d_ = my() + off; T::mov(d_, d_ + n, k - n); }','g':'E* q_ = my(); T::mov(q_ + off, q_ + off + n, k - n);'}
J=[(b.replace(D,x).replace(M,y).replace(E0,e),dn+en) for (dn,(x,y)),(en,e) in itertools.product(DD.items(),EE.items())]
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z4.cpp','w').write(J[r[0][2]][0])
