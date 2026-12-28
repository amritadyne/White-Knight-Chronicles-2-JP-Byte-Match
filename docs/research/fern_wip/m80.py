from k3 import *
import os
S=os.environ['S']
print('-----')
X=['V','__builtin_expect(V, 0)','__builtin_expect(V, 1)']
fs=[];nm=[]
SW='struct E { union { u32 k; float f; }; u32 v; };\nstatic inline bool lt(const E& x, const E& y) { return x.k < y.k; }\nstatic inline void sw(E& x, E& y) { E t = x; x = y; y = t; }\n'
CM={'n1':'if (x.k < y.k) return -1; return x.k > y.k;','n2':'if (x.k < y.k) return -1; if (x.k > y.k) return 1; return 0;','n3':'return x.k < y.k ? -1 : (x.k > y.k ? 1 : 0);','n4':'return x.k < y.k ? -1 : (x.k == y.k ? 0 : 1);','n5':'return x.k < y.k ? -1 : 1;','n6':'return x.k < y.k ? -1 : 0;','n7':'if (x.k < y.k) return -1; else if (x.k == y.k) return 0; else return 1;','n8':'if (x.k >= y.k) return 1; return 0;','n9':'if (x.k >= y.k) return 1; return -1;','n0':'if (x.k == y.k) return 0; return x.k < y.k ? -1 : 1;'}
CN={'g':'cm(%s, %s) >= 0','l':'!(cm(%s, %s) < 0)','nm':'cm(%s, %s) != -1','p':'cm(%s, %s) > 0','r':'0 <= cm(%s, %s)','nz':'cm(%s, %s)'}
for a,b,c,fw,bw,inc,sh in itertools.product(X[:2],(X[0],X[2]),[(p,q) for p in CM for q in CN],(0,2),(0,),('++i; ++a; --e;','--e; ++a; ++i;','++a; ++i; --e;'),range(3)):
    I=lambda x,y:'if (%s) { sw(%s, %s); s = 1; }'%(CN[c[1]]%(x,y),x,y)
    F=['E* p = a; E* q = a + 1; for (int j = i + 1; j <= n; ++j) { %s p = q; ++q; }','E* p = a; E* q = p + 1; for (int j = i + 1; n >= j; ++j) { %s p = q; ++q; }','E* p = a; E* q = p + 1; for (int j = i + 1; j <= n; ++j, p = q++) { %s }','E* p = a; E* q = p + 1; int j = i + 1; while (j <= n) { ++j; %s p = q; ++q; }'][fw]%I('*p','*q')
    B=['E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j) { %s p = q; --q; }','E* p = e; E* q = p - 1; for (int j = n - 1; i <= j; --j) { %s p = q; --q; }','E* p = e; E* q = p - 1; for (int j = n - 1; j >= i; --j, p = q--) { %s }','E* p = e; E* q = p - 1; int j = n - 1; while (j >= i) { --j; %s p = q; --q; }'][bw]%I('*q','*p')
    o=['int i = 0; E* e = a + n - 2; --n; bool s; do { s = 0; { FW } if (SA) break; s = 0; --n; { BW } INC } while (SB);','E* e = a + n - 2; --n; int i = 0; for (;;) { bool s = 0; { FW } if (SA) return 1; s = 0; --n; { BW } if (SA) return 1; INC }','E* e = a + n - 2; --n; int i = 0; bool s = 1; while (SB) { s = 0; { FW } if (SA) break; s = 0; --n; { BW } INC }'][sh]
    o=o.replace('FW',F).replace('BW',B).replace('SA',a.replace('V','!s')).replace('SB',b.replace('V','s')).replace('INC',inc)
    if sh==1 and b!='V': continue
    fs.append(SW+'static inline int cm(const E& x, const E& y) { '+CM[c[0]]+' }\n'+'extern "C" int @(void*, E* a, int n) { if (a == 0) return 0; if (n == 0) return 0; %s return 1; }\n'%o); nm.append((a,b,c,fw,bw,inc,sh))
print(len(fs))

T=bat.target('00c238b0'); wt=[k for k,x in enumerate(T) if x.startswith('stw r9,-32')]
def g(t):
    n,x=t; r=compf('fn_00c238b0',n,W+x.replace('@','fn_00c238b0'),['-O2'])
    if r=='x' or len(r[1])<80: return (9999,n)
    I=r[1]; ol=sum(1 for z in I if z.startswith('bge cr7') and 'stw' in z)
    return (bat.sc(T,I)-20*ol,n,ol,len(I))
R=sorted(ThreadPool(4).map(g,list(enumerate(fs))))
for r in R[:6]: print(r,nm[r[1]])
open(S+'/h_00c238b0.cpp','w').write(W+fs[R[0][1]].replace('@','fn_00c238b0'))
