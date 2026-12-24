import mr9; from mr9 import *
F.clear()
from mam import main
P=[]
TT='struct Cb { int x[2]; u32* p; };\nstruct T { char x[80]; int a[256]; };\n'
Z=['int* z1 = (int*)t + (h[0] + 128); z1[20] = 1; int* z2 = (int*)t + (h[0] + 144); z2[20] = 0;','int* z1 = (int*)((char*)t + (h[0] * 4 + 512)); z1[20] = 1; int* z2 = (int*)((char*)t + (h[0] * 4 + 576)); z2[20] = 0;','st((int*)t, h[0] + 128, 1); st((int*)t, h[0] + 144, 0);']
IN='static inline void st(int* t, int i, int v) { int* z = t + i; z[20] = v; }\n'
WR=['u32* p = c->p; u32* q = p + 2; c->p = q + 2; p[1] = v1; p[0] = r1; q[1] = v2; q[0] = r2;','u32* p = c->p; p[1] = v1; p[0] = r1; u32* q = p + 2; q[1] = v2; q[0] = r2; c->p = q + 2;','Pr* p = (Pr*)c->p; Pr* q = p + 1; c->p = (u32*)(q + 1); p->b = v1; p->a = r1; q->b = v2; q->a = r2;','u32* p = c->p; u32* q = p + 2; c->p = q + 2; p[0] = r1; p[1] = v1; q[0] = r2; q[1] = v2;']
V1=['((s & 255) << 8) | ((h[1] << 4) | h[2])','((s & 255) << 8) | (((h[1] << 4) & 255) | h[2])','((s & 255) << 8) | (((h[1] & 255) << 4) | h[2])']
V2=['((o & 0x7fffffff) + h[3]) | (o & 0x80000000)','(o & 0x80000000) | ((o & 0x7fffffff) + h[3])']
OR=['u32 v1 = %s; u32 r1 = (h[0] * 4 + 5952) | 0x40000; u32 v2 = %s; u32 r2 = (h[0] * 4 + 5760) | 0x40000;','u32 r1 = (h[0] * 4 + 5952) | 0x40000; u32 v1 = %s; u32 r2 = (h[0] * 4 + 5760) | 0x40000; u32 v2 = %s;','u32 r2 = (h[0] * 4 + 5760) | 0x40000; u32 r1 = (h[0] * 4 + 5952) | 0x40000; u32 v1 = %s; u32 v2 = %s;']
BO=['struct Pr { u32 a, b; };\n'+IN+TT+'void f(T* t, Cb* c, u8* h, u32 s, u32 o) { %s %s %s }'%(z,r%(a,b),w) for z in Z for w in WR for a in V1[:2] for b in V2 for r in OR]
C('00b40f7c','P1TP2CbPhjj',*BO)
C('00b33f08','P1Pjj',*[SA+'extern "C" char* fn_00b2e4dc(u32, u32);\n'+TC%('00b32aec','void* p, u32 n','"r"(p), "r"(n)')+'static inline void CK(bool b) { if (!b) %s }\nstruct E { %s d; int b; bool c; }; struct P { u32 n; E* a; E* b; u32 w; bool o; u32 sz; };\nvoid f(P* p, u32 w, u32 n) { u32 hs = (n * sizeof(E) + 127) & ~127; p->sz = (n * ((w + 127) & ~127) + hs) & ~127; char* s = fn_00b2e4dc(p->sz, 128); %s %s for (u32 i = 0; i < n; i++) { %s q += w; } CK(%s >= %s); fn_00b32aec(p, n); }'%(TRAP,'char*',i,dd,j,e,k) for i in ('p->b = p->a = (E*)s; p->o = true; p->n = n; p->w = w;','p->n = n; p->w = w; p->o = true; p->a = (E*)s; p->b = (E*)s;') for j in ('((E*)s)[i].d = q; ((E*)s)[i].c = false; ((E*)s)[i].b = 0;','((E*)s)[i].d = q; ((E*)s)[i].b = 0; ((E*)s)[i].c = false;') for k in ('d + w + w * (n - 1)','d + w * (n - 1) + w','d + (w * (n - 1) + w)') for dd,e in (('u32 z = p->sz; char* d = s + hs; char* q = d;','s + z'),('char* d = hs + s; char* q = d; char* e = s + p->sz;','e'))])
if __name__=='__main__': main()
