from k3 import *
import os
S=os.environ['S']
print('-----')
X=['V','__builtin_expect(V, 0)','__builtin_expect(V, 1)']
fs=[];nm=[]
SW='struct E { union { u32 k; float f; }; u32 v; };\nstatic inline bool lt(const E& x, const E& y) { return x.k < y.k; }\nstatic inline void sw(E& x, E& y) { E t = x; x = y; y = t; }\n'
for a,b,c,fw,bw,inc,sh in itertools.product(X,X,X,range(4),range(4),('++i; ++a; --e;','--e; ++a; ++i;','++a; ++i; --e;'),range(3)):
    I=lambda x,y:'if (%s) { sw(%s, %s); s = 1; }'%(c.replace('V','!lt(%s, %s)'%(x,y)),x,y)
    F=['E* p = a; E* q = a + 1; for (int j = i + 1; j <= n; ++j) { %s p = q; ++q; }','E* p = a; E* q = p + 1; for (int j = i + 1; n >= j; ++j) { %s p = q; ++q; }','E* p = a; E* q = p + 1; for (int j = i + 1; j <= n; ++j, p = q++) { %s }','E* p = a; E* q = p + 1; int j = i + 1; while (j <= n) { ++j; %s p = q; ++q; }'][fw]%I('*p','*q')
    B=['E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j) { %s p = q; --q; }','E* p = e; E* q = p - 1; for (int j = n - 1; i <= j; --j) { %s p = q; --q; }','E* p = e; E* q = p - 1; for (int j = n - 1; j >= i; --j, p = q--) { %s }','E* p = e; E* q = p - 1; int j = n - 1; while (j >= i) { --j; %s p = q; --q; }'][bw]%I('*q','*p')
    o=['int i = 0; E* e = a + n - 2; --n; bool s; do { s = 0; { FW } if (SA) break; s = 0; --n; { BW } INC } while (SB);','E* e = a + n - 2; --n; int i = 0; for (;;) { bool s = 0; { FW } if (SA) return 1; s = 0; --n; { BW } if (SA) return 1; INC }','E* e = a + n - 2; --n; int i = 0; bool s = 1; while (SB) { s = 0; { FW } if (SA) break; s = 0; --n; { BW } INC }'][sh]
    o=o.replace('FW',F).replace('BW',B).replace('SA',a.replace('V','!s')).replace('SB',b.replace('V','s')).replace('INC',inc)
    if sh==1 and b!='V': continue
    fs.append(SW+'extern "C" int @(void*, E* a, int n) { if (a == 0) return 0; if (n == 0) return 0; %s return 1; }\n'%o); nm.append((a,b,c,fw,bw,inc,sh))
print(len(fs))
r=G('00c238b0',fs,D=70,th=3); print(nm[r[1]]); print(r[3])
