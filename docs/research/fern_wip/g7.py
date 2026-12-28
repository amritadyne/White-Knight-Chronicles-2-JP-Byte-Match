from tr import *
import itertools,os,re
S=os.environ['S']
b=open(S+'/g_00beb4f0.cpp').read().replace('fn_00beb4f0(Obj','@(Obj'); L0='if (p) { E* e = p; for (u32 i = n; i != 0; --i) { e->~E(); ++e; } }'; assert L0 in b
LP=[]
for t in ('u32','int'):
    LP+=['if (p) { E* e = p; for (T i = n; i != 0; --i) { e->~E(); ++e; } }','if (p != 0 && n != 0) { E* e = p; T i = n; do { e->~E(); ++e; } while (--i); }','if (p) { T i = n; E* e = p; for (; i != 0; --i) { e->~E(); ++e; } }','if (p) { E* e = p; T i = n; while (i != 0) { e->~E(); ++e; --i; } }','if (p) { E* e = p; T i = n; while (i != 0) { e->~E(); --i; ++e; } }','if (p) { E* e = p; for (T i = n; i != 0; i--) (e++)->~E(); }','if (p) { E* e = p; for (T i = n; i; i--, e++) e->~E(); }','if (p) destroy(p, n);','if (p) { destroy(p, n); }','E* e = p; if (e) { for (T i = n; i != 0; --i) { e->~E(); ++e; } }','if (E* e = p) { for (T i = n; i != 0; --i) { e->~E(); ++e; } }','if (p) { T i = n; if (i) { E* e = p; do { e->~E(); ++e; } while (--i != 0); } }','E* e = p; if (e == 0) goto out; { T i = n; for (; i != 0; --i) { e->~E(); ++e; } } out:']
    LP=[x.replace('T ',t+' ') for x in LP]
LP=list(dict.fromkeys(LP))
D=['static void destroy(E* e, u32 i) { for (; i != 0; --i) { e->~E(); ++e; } }','static void destroy(E* e, int i) { while (i) { d1(e); e++; i--; } } static void d1(E* e) { e->~E(); }','static void destroy(E* e, u32 i) { for (u32 k = i; k != 0; k--) { e->~E(); e++; } }']
fs=[]
for l,d,et,o1,nt in itertools.product(LP,D,(0,1),('n = 0; a = 0; b = 0; p = 0;','n = 0; a = 0; b = 0; p = 0;}{'),('u32 n','int n')):
    if 'destroy' not in l and d!=D[0]: continue
    if o1[-1]=='{': continue
    s=b.replace(L0,l).replace('struct VM : VB {','struct VM : VB { '+d).replace('u32 n;',nt+';')
    if et: s=s.replace('virtual ~Bs() { fn_00085244(this); }','virtual ~Bs() __asm__("fn_00085244");')
    fs.append(s)
R=go('00beb4f0',fs,D=20); open(S+'/g_beb.cpp','w').write(R[3])
