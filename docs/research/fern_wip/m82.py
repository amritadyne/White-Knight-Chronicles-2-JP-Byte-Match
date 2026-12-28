from k3 import *
import os
S=os.environ['S']
print('-----')
X=['V']
fs=[];nm=[]
E1='struct E { u32 k; u32 v; };\n'; E2='struct E { union { u32 k; float f; }; u32 v; };\n'
L='static inline bool lt(const E& x, const E& y) { return x.k < y.k; }\n'
M1='static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }\n'
M2='static inline void sw(void* x, void* y, u32 n) { char t[8]; __builtin_memcpy(t, x, n); __builtin_memcpy(x, y, n); __builtin_memcpy(y, t, n); }\nstatic inline void sw(E& x, E& y) { sw(&x, &y, sizeof(E)); }\n'
M3='static inline void sw(E& x, E& y) { E t = x; __builtin_memcpy(&x, &y, sizeof(E)); y = t; }\n'
SK=[E1+L+M1,E2+L+M1,E1+L+M2,E1+L+M3,E2+L+M3]

SW='struct E { union { u32 k; float f; }; u32 v; };\nstatic inline bool lt(const E& x, const E& y) { return x.k < y.k; }\nstatic inline void sw(E& x, E& y) { E t = x; x = y; y = t; }\n'
for sk,a,b,c,fw,bw,inc,sh in itertools.product((0,),X,X,X,range(6),range(6),('++i;','AE ++i;','++i; AE'),range(3)):
    I=lambda x,y:'if (%s) { sw(%s, %s); s = 1; }'%(c.replace('V','!lt(%s, %s)'%(x,y)),x,y)
    F=['E* p = a; E* q = ++a; for (int j = i + 1; j <= n; ++j) { %s p = q; ++q; }','E* p = a++; E* q = a; for (int j = i + 1; j <= n; ++j) { %s p = q; ++q; }','E* p = a; ++a; E* q = a; for (int j = i + 1; j <= n; ++j) { %s p = q++; }','E* p = a; E* q = p + 1; for (int j = i + 1; n >= j; ++j) { %s p = q; ++q; }','E* p = a; E* q = p + 1; for (int j = i + 1; j <= n; ++j, p = q++) { %s }','E* p = a; E* q = p + 1; int j = i + 1; while (j <= n) { ++j; %s p = q; ++q; }'][fw]%I('*p','*q')
    B=['E* p = e; E* q = --e; for (int j = n - 1; j >= i; --j) { %s p = q; --q; }','E* p = e--; E* q = e; for (int j = n - 1; j >= i; --j) { %s p = q; --q; }','E* p = e; --e; E* q = e; for (int j = n - 1; j >= i; --j) { %s p = q--; }','E* p = e; E* q = p - 1; for (int j = n - 1; i <= j; --j) { %s p = q; --q; }','E* p = e; E* q = p - 1; for (int j = n - 1; j >= i; --j, p = q--) { %s }','E* p = e; E* q = p - 1; int j = n - 1; while (j >= i) { --j; %s p = q; --q; }'][bw]%I('*q','*p')
    o=['int i = 0; E* e = a + n - 2; --n; bool s; do { s = 0; { FW } if (SA) break; s = 0; --n; { BW } INC } while (SB);','E* e = a + n - 2; --n; int i = 0; for (;;) { bool s = 0; { FW } if (SA) return 1; s = 0; --n; { BW } if (SA) return 1; INC }','E* e = a + n - 2; --n; int i = 0; bool s = 1; while (SB) { s = 0; { FW } if (SA) break; s = 0; --n; { BW } INC }'][sh]
    o=o.replace('FW',F).replace('BW',B).replace('SA',a.replace('V','!s')).replace('SB',b.replace('V','s')).replace('INC',inc.replace('AE',('++a; ' if fw>2 else '')+('--e;' if bw>2 else '')))
    if sh==1 and b!='V': continue
    fs.append(SK[sk]+'extern "C" int @(void*, E* a, int n) { if (a == 0) return 0; if (n == 0) return 0; %s return 1; }\n'%o); nm.append((sk,a,b,c,fw,bw,inc,sh))
print(len(fs))
r=G('00c238b0',fs,D=70,th=3); print(nm[r[1]]); print(r[3]); r[0]==0 and open(S+'/q3/sg_00c238b0.cpp','w').write('// Cocktail sort, smallest key first.\n'+r[3])
