from k3 import *
import os
S=os.environ['S']
print('-----')
SW='static inline void sw(E& x, E& y) { E t = x; x = y; y = t; }\n'
SW2='template <class T> inline void sw(T& x, T& y) { T t = x; x = y; y = t; }\n'
fs=[];nm=[]
LT=['static inline bool lt(const E& x, const E& y) { return x.k < y.k; }\n','struct Lt { bool operator()(const E& x, const E& y) const { return x.k < y.k; } };\n']
FW=['E* p = a; E* q = a + 1; for (int j = i + 1; j <= n; ++j) { if (L(*p, *q)) { sw(*p, *q); s = 1; } p = q; ++q; }',
 'E* p = a; for (int j = i + 1; j <= n; ++j) { E* q = p + 1; if (L(*p, *q)) { sw(*p, *q); s = 1; } p = q; }',
 'E* p = a; for (int j = i; j < n; ++j) { E* q = p + 1; if (L(*p, *q)) { sw(*p, *q); s = 1; } p = q; }',
 'E* p = a; for (int j = i + 1; j <= n; ++j, ++p) if (L(p[0], p[1])) { sw(p[0], p[1]); s = 1; }',
 'E* p = a; for (int j = i; j < n; ++j, ++p) if (L(p[0], p[1])) { sw(p[0], p[1]); s = 1; }']
BW=['E* p = e; E* q = e - 1; int j = n - 1; do { --j; if (L(*q, *p)) { sw(*q, *p); s = 1; } p = q; --q; } while (j >= i);','E* q = e; E* p = e + 1; for (int j = n - 1; j >= i; --j) { if (L(*q, *p)) { sw(*q, *p); s = 1; } p = q; --q; }','E* p = e; E* q = e - 1; for (int j = n - 1; j >= i; --j) { if (L(*q, *p)) { sw(*q, *p); s = 1; } p = q; --q; }',
 'E* p = e; for (int j = n - 1; j >= i; --j) { E* q = p - 1; if (L(*q, *p)) { sw(*q, *p); s = 1; } p = q; }',
 'E* p = e; for (int j = n; j > i; --j) { E* q = p - 1; if (L(*q, *p)) { sw(*q, *p); s = 1; } p = q; }',
 'E* p = e; for (int j = n - 1; j >= i; --j, --p) if (L(p[-1], p[0])) { sw(p[-1], p[0]); s = 1; }',
 'E* p = e; for (int j = n; j > i; --j, --p) if (L(p[-1], p[0])) { sw(p[-1], p[0]); s = 1; }']
OUT=['int i = 0; E* e = a + n - 2; --n; bool s; do { s = 0; FW if (!s) break; s = 0; --n; BW ++i; ++a; --e; } while (s);',
 '--n; E* e = a + n - EE; bool s = 1; for (int i = 0; s; ++i, ++a, --e) { s = 0; FW if (!s) break; s = 0; --n; BW }',
 '--n; E* e = a + (n - EE); int i = 0; bool s; do { s = 0; FW if (s) { s = 0; --n; BW ++i; ++a; --e; } } while (s);',
 '--n; E* e = a + (n - EE); int i = 0; while (1) { bool s = 0; { FW } if (!s) break; --n; s = 0; { BW } --e; ++i; ++a; if (!s) break; }',
 '--n; E* e = a + (n - EE); int i = 0; bool s; do { s = 0; FW if (!s) return R; --n; s = 0; BW --e; ++a; ++i; } while (s);']
for wh in ('00c236ac','00c238b0'):
    fs=[];nm=[]
    for sw,l,f,b,o,x in itertools.product((SW,),range(2),range(5),range(7),range(5),(0,1)):
        E='struct E { u8 k; u8 p; u16 a, b; };\n' if wh=='00c236ac' else 'struct E { u32 k; u32 v; };\n'
        E={('00c236ac',0):'struct E { union { u8 k; u16 w; }; u16 a, b; };\n',('00c236ac',1):'struct E { u8 k; u8 p; u16 a[2]; };\n',('00c238b0',0):'struct E { u32 k; u32 v[1]; };\n',('00c238b0',1):'struct E { union { u32 k; float f; }; u32 v; };\n'}[wh,x]
        if 0: E=E.replace('u8 k; u8 p; u16 a, b;','u8 k; u16 a, b;') if wh=='00c236ac' else E.replace('u32 v','void* v')
        bd=OUT[o].replace('FW',FW[f]).replace('BW',BW[b].replace('E* p','E* p2').replace('*p','*p2').replace('p = q','p2 = q').replace('p[','p2[').replace('--p','--p2').replace('p - 1','p2 - 1').replace('p2 = q; ++','p = q; ++') if 0 else BW[b])
        bd=bd.replace('EE','2' if b==1 else '1').replace(FW[f],'{ '+FW[f]+' }').replace(BW[b],'{ '+BW[b]+' }')
        bd=bd.replace('L(','!lt(' if l==0 else '!Lt()(').replace('return R;','return;' if wh=='00c236ac' else 'return 1;')
        if wh=='00c236ac': s='extern "C" void @(void*, E* a, int n) { %s }\n'%bd
        else: s='extern "C" int @(void*, E* a, int n) { if (a == 0) return 0; if (n == 0) return 0; %s return 1; }\n'%bd
        fs.append(E+LT[l]+sw+s); nm.append((sw==SW2,l,f,b,o,x))
    FF=globals().setdefault('FF',{}); FF[wh]=fs

open(S+'/ty/00c238b0_109.cpp','w').write('// flags: -O2\n'+W+FF['00c238b0'][31].replace('@','fn_00c238b0'))
open(S+'/ty/00c236ac_104.cpp','w').write('// flags: -O2\n'+W+FF['00c236ac'][30].replace('@','fn_00c236ac'))
