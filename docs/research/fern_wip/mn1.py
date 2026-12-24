from mab import *; F.clear()
from mam import main
import itertools as it, mj1
B=list(F.items()); 
O=[x for x in mj1.F.get('00b5b6b0',[])]
import importlib; F.clear(); importlib.reload(mj1); O=list(F['00b5b6b0']); F.clear()
F['00b5b728']=[(k,s.replace('00b5b6b0','00b5b728').replace('char y[104]; int a124; u16 n;','char y[36]; u16 n; u16 n2; int a124;')) for k,s in O]
P=[]
for s in 'ij':
 t={'i':'int','j':'u32'}[s]
 for w in ('u32 g(%s k) {'%t,):
  for c in ('case 0: case 1: return 32774; case 2: return 32775; case 3: return 32776; case 4: return 32778; case 5: return 32779;','case 1: return 32774; case 2: return 32775; case 3: return 32776; case 4: return 32778; case 5: return 32779;','case 2: return 32775; case 3: return 32776; case 4: return 32778; case 5: return 32779;'):
   for m in (' & 32783','',):
    for d in ('32774',):
     C('00b4848c',s,'static inline %s switch (k) { %s } return %s; }\nu32 f(%s k) { return g(k)%s; }'%(w,c,d,t,m),'static inline %s u32 r = %s; switch (k) { %s } return r; }\nu32 f(%s k) { return g(k)%s; }'%(w,d,c.replace('return','r =').replace(';','; break;'),t,m))
E='extern "C" int fn_0105b108(void*); extern "C" int fn_0105b068(void*);\nextern char gm[] __asm__("lbl_0155044c");\n'
C('00b2df78','P1T',*[E+'struct T { int v; int rc; };\nint f(T* t) { %s }'%b for b in ('void* m = gm + 8; int* q = &t->rc; fn_0105b108(m); ++*q; fn_0105b068(m); return *q;','fn_0105b108(gm + 8); t->rc++; fn_0105b068(gm + 8); return t->rc;')],*[E+'struct Lk { char* m; Lk(char* a) : m(a) { fn_0105b108(m); } ~Lk() { fn_0105b068(m); } };\nstruct At { int v; int inc() { { Lk l(gm + 8); ++v; } return v; } }; struct T { int v; At rc; };\nint f(T* t) { return t->rc.inc(); }'])
E2=E+'struct Lk { char* m; Lk(char* a) : m(a) { fn_0105b108(m); } ~Lk() { fn_0105b068(m); } };\nstruct At { int v; int inc() { fn_0105b108(gm + 8); ++v; fn_0105b068(gm + 8); return v; } int dec() { fn_0105b108(gm + 8); --v; fn_0105b068(gm + 8); return v; } };\n'
C('00b2df78','P1T',E2+'struct T { int v; At rc; };\nint f(T* t) { return t->rc.inc(); }')
C('00b2decc','P1T',*[E2+'struct T { virtual ~T(); At rc; };\n%s f(T* t) { %s }'%(r,b) for r,b in (('void','if (t->rc.dec() == 0) delete t;'),('void','int n = t->rc.dec(); if (n == 0) delete t;'))])
CO='extern "C" void* fn_00c61740(void*, const char*); extern "C" void* fn_00c6b7a8(void*); extern char co[] __asm__("lbl_01552ac0");\n'
for a,k,ar in (('00b7e050','int x[112]; A* a[2]; int k;',''),('00b7df9c','int x[115]; A* a[2]; int k;','')):
 C(a,'P1TjjPj',*[CO+'struct R { u32 lo; int y; u32 n; }; struct A { R* r; u32 cur; }; struct T { %s };\nint f(T* t, u32 n, u32 al, u32* o) { %s }'%(k,b) for b in ('A* a = t->a[t->k]; u32 p = (a->cur + al - 1) & -al; a->cur = p + n; if (a->cur - a->r->lo > a->r->n) { fn_00c6b7a8(fn_00c61740(co, "[mx] (error) temporary buffer overflow")); return -1; } if (p == 0) return -1; *o = p; return 0;','A* a = t->a[t->k]; int r = -1; u32 p = (a->cur + al - 1) & -al; a->cur = p + n; if (a->cur - a->r->lo > a->r->n) { fn_00c6b7a8(fn_00c61740(co, "[mx] (error) temporary buffer overflow")); return -1; } if (p) { r = 0; *o = p; } return r;')])
C('00b57b24','P1Tffff',*[]); 
CC=lambda x:'(u8)(%s * 255.0f)'%x
F['00b57b24']=[]
C('00b57b24','P1Tffff',*['struct Hh { char x[92]; char* p; }; extern "C" int fn_00b78c4c(Hh*, u32); extern "C" int fn_00b835f8(char*);\nstruct T { int a; Hh* h; };\nvoid f(T* t, float r, float g, float b, float a) { %s }'%(z%(e.replace('A',CC('a')).replace('R',CC('r')).replace('G',CC('g')).replace('B',CC('b')))) for z in ('Hh* h = t->h; fn_00b78c4c(h, %s); fn_00b835f8(h->p + 24);',) for e in ('A << 24 | R << 16 | G << 8 | B','(A << 24 | R << 16) | (G << 8 | B)','(R << 16 | G << 8) | (A << 24 | B)')])
C('00b0dfb4','P1Ti',*[CO+'struct T { int x[3]; const char* s; };\nvoid f(T* t, int n) { %s }'%b for b in ('if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(co, "  "); fn_00c6b7a8(fn_00c61740(fn_00c61740(co, "texProj "), t->s));','if (n <= 64) { for (int i = 0; i < n; i++) fn_00c61740(co, "  "); } fn_00c61740(co, "texProj "); fn_00c6b7a8(fn_00c61740(co, t->s));')])
C('00b60c94','P1Tj',*['extern "C" int fn_00bcdc70(const void*, const char*, u32);\nstruct T { u16 a, b; u16 v; u16 c; u32 n; int k; int x[2]; int p, q; };\n%s f(T* t, u32 n) { %s }'%(r,b) for r in ('int',) for b in ('if ((u32)t & 15) return -8; if (fn_00bcdc70(t, "msk", 4)) return -4; if (t->v <= 175) return -9; if (t->n > n) return -7; t->p = 0; t->q = 0; if (t->k != 1) return -9; return t->n;','if (((u32)t & 15) != 0) return -8; if (fn_00bcdc70(t, "msk", 4) != 0) return -4; if (t->v < 176) return -9; if (n < t->n) return -7; t->q = 0; t->p = 0; if (t->k != 1) return -9; return t->n;')])
SC='typedef unsigned long long u64;\nstatic inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\nstatic inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n'
C('00aeccfc','P1TPvS1_S1_',*[SC+'extern "C" int fn_00b5a280(void*, void*, void*, void*); extern void* gc __asm__("lbl_01550c04");\nstruct T { int x[8]; u32 m; int y; u32 c; %sbool b; };\nvoid f(T* t, void* a, void* b, void* c) { %s }'%(vv,s) for vv in ('volatile ','') for s in ('sc4(t->m, 0, 102); while (!t->b) sc4(t->c, 0, 107); sc3(t->m, 104); sc4(t->m, 0, 102); fn_00b5a280(gc, a, b, c); sc3(t->m, 104);','sc4(t->m, 0, 102); if (!t->b) do sc4(t->c, 0, 107); while (!t->b); sc3(t->m, 104); sc4(t->m, 0, 102); fn_00b5a280(gc, a, b, c); sc3(t->m, 104);')])
IM='extern "C" int fn_0105b1c8(void*); extern "C" int fn_0105af48(void*);\nstruct Mx { char x[24]; bool b; void cl() { if (b) { fn_0105b1c8(this); b = false; } } }; struct Sc { u32 h; bool b; void cl() { if (b) { sc3(h, 91); b = false; } } };\n'
C('00b386f0','P1T',*[SC+IM+'struct T { int a, b, c; Sc s; int z; Mx m; };\nvoid f(T* t) { %s }'%b for b in ('t->a = 0; t->b = 0; t->s.cl(); t->m.cl();','t->b = 0; t->a = 0; t->s.cl(); t->m.cl();')])
C('00b38774','P1T',*[SC+IM+'struct T { int a, b, c; Sc s; int z; Mx m; };\nvoid f(T* t) { %s }'%b for b in ('t->a = 0; t->b = 0; t->c = 0; t->m.cl(); t->s.cl();','t->b = 0; t->a = 0; t->c = 0; t->m.cl(); t->s.cl();','t->c = 0; t->b = 0; t->a = 0; t->m.cl(); t->s.cl();')])
C('00b38640','P1T',*[SC+IM+'struct T { int a[4]; Mx m; int z; Mx n; int w; bool b; int x; };\nvoid f(T* t) { %s }'%b for b in ('if (t->b) { fn_0105af48(&t->x); t->b = false; } t->n.cl(); t->m.cl();',)])
if __name__=='__main__': main()
