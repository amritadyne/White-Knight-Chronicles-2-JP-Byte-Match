import itertools
F={}
W0='#include "wkc2.h"\n'; TRAP='__asm__ volatile ("tw 31,1,1");'
def C(ads,sig,*srcs,sym='1f'):
    "sources with @ for the function name f; sig = mangled arguments"
    for a in ads.split():
        for i,s in enumerate(srcs): F.setdefault(a,[]).append((str(len(F.get(a,[]))),W0+s+'\n// as ._Z1f%s %s\n'%(sig,a)))
def K(ads,cls,args,*srcs):
    for a in ads.split():
        for i,s in enumerate(srcs): F.setdefault(a,[]).append((str(len(F.get(a,[]))),W0+s+'\n// as ._ZN%d%sC1E%s %s\n'%(len(cls),cls,args,a)))
C('00b2e670','P1T',*['struct T { %s }; void f(T* t) { t->b = t->a; t->d = t->b; }'%x for x in ('volatile u32 a, b, c, d;','volatile int a, b; int c, d;','u32 a; volatile u32 b; u32 c, d;')])
L='struct Ln { int a, b; char x[32]; bool c; char y[31]; bool d; char z[7]; bool e; Ln() %s };\nstruct Tn { bool a, b; Ln l; Tn(); };\nTn::Tn() %s'
I1=[': a(0), b(0), c(0), d(0), e(0) {}','{ e = 0; c = 0; d = 0; b = 0; a = 0; }','{ a = 0; b = 0; c = 0; d = 0; e = 0; }','{ a = 0; e = 0; c = 0; d = 0; b = 0; }','{ b = 0; d = 0; c = 0; e = 0; a = 0; }']
K('00b37b38 00b38584','Tn','v',*[L%(i,j) for i in I1 for j in (': a(0), b(0) {}','{ a = 0; b = 0; }','{ b = 0; a = 0; }')])
C('00b5a3d8','i',*['%s f(int x) { %s }'%(r,b) for r in ('int','u32') for b in ('return x == 25 ? 43667 : 43748;','return x != 25 ? 43748 : 43667;','if (x == 25) return 43667; return 43748;')])
C('00c5f42c','Ph',*['void f(u8* p) { %s }'%b for b in ('u8 a = p[0]; p[0] = p[3]; p[3] = a; a = p[1]; p[1] = p[2]; p[2] = a;','u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a;','u8 a = p[0], b = p[1], c = p[2], d = p[3]; p[0] = d; p[1] = c; p[2] = b; p[3] = a;')])
R='struct Rc { char x[768]; int a; char y[8]; u16 s; bool b; char z; };\nstruct T { u32 n; int y[2]; Rc* d; };\n'
C('00b2a0c0','P1Tj',*[R.replace('int a;','%s a;'%t)+'void f(T* t, u32 i) { if (i >= t->n) %s Rc* r = &t->d[i]; %s }'%(TRAP,' '.join(o)) for t in ('int','void*') for o in itertools.permutations(('r->a = 0;','r->s = 0;','r->b = 0;'))])
C('00b63690','PvP1Tj',*['struct E { %s b; char x[15]; }; struct T { u32 n; u32 off; };\nbool f(void* o, T* t, u32 i) { %s }'%(ty,b) for ty in ('bool','u8') for b in ('if (i < t->n) return ((E*)((char*)t + t->off))[i].b != 0; return false;','if (i >= t->n) return false; E* e = (E*)((char*)t + t->off) + i; return e->b != 0;','bool r = false; if (i < t->n) r = ((E*)((u32)t + t->off))[i].b; return r;','if (i < t->n) return *(%s*)((u32)t + i * 16 + t->off) != 0; return false;'%ty)])
C('00b6cf50','i',*['enum En { E0, E1, E2, E3 };\nEn f(int x) { %s }'%b for b in ('switch (x) { case 1: return E3; case 2: return E2; case 3: return E1; } return E0;','switch (x) { case 2: return E2; case 3: return E1; case 1: return E3; default: return E0; }','if (x == 2) return E2; if (x == 3) return E1; if (x == 1) return E3; return E0;','return x == 2 ? E2 : x == 3 ? E1 : x == 1 ? E3 : E0;','En r = E0; switch (x) { case 1: r = E3; break; case 2: r = E2; break; case 3: r = E1; break; } return r;')])
C('00b48344','i',*['%s f(int x) { %s }'%(r,b) for r in ('int',) for b in ('switch (x) { case 2: return 2; case 7: return 4; } return 0;','if (x == 2) return 2; return x == 7 ? 4 : 0;','if (x == 2) return 2; if (x == 7) return 4; return 0;','return x == 2 ? 2 : x == 7 ? 4 : 0;')])
C('00b4ac74','P1Ti',*['struct T { char x[32]; int a; char y[16]; int b; };\nstatic inline int g(int x) { %s }\nvoid f(T* t, int x) { t->a = x; t->b = g(x); }'%b for b in ('switch (x) { case 2: return 2; case 7: return 4; } return 0;','if (x == 2) return 2; return x == 7 ? 4 : 0;','if (x == 2) return 2; if (x == 7) return 4; return 0;','return x == 2 ? 2 : x == 7 ? 4 : 0;')]+['struct T { char x[32]; int a; char y[16]; int b; };\nvoid f(T* t, int x) { t->a = x; if (x == 2) { t->b = 2; return; } t->b = x == 7 ? 4 : 0; }'])
C('00b76ccc','iii',*['int f(int n, int a, int b) { int r = n > 0 ? 0x10000 : 128; if (a) r = (r + 4095) & ~4095; if (b) r = (r + 127) & ~127; return r; }'.replace('int',t).replace('n > 0','(int)n > 0') for t in ('int',)]+['int f(int n, int a, int b) { int r; if (n > 0) r = 0x10000; else r = 128; if (a) r = (r + 4095) & ~4095; if (b) r = (r + 127) & ~127; return r; }','int f(int n, bool a, bool b) { return 0; }','int f(int n, int a, int b) { int r = n <= 0 ? 128 : 0x10000; if (a) r = (r + 4095) & ~4095; if (b) r = (r + 127) & ~127; return r; }'])
A='struct T { int z; %s base; int y; u32 cur; u32 cap; u32 last; bool set; };\n'
C('00b3258c','P1Tj',*[A%t+'%svoid* f(T* t, u32 n) { %s }'%('',b) for t in ('char*','u32') for b in ('u32 e = t->cur + 256 + n; if (e >= t->cap) return 0; char* p = (char*)t->base + t->cur; t->last = t->cur; t->cur += n; t->set = true; return p;','if (n + (t->cur + 256) < t->cap) { char* p = (char*)t->base + t->cur; t->last = t->cur; t->cur = n + t->cur; t->set = true; return p; } return 0;','void* p = 0; if (t->cur + 256 + n < t->cap) { p = (char*)t->base + t->cur; t->last = t->cur; t->cur += n; t->set = true; } return p;','char* p = 0; if (n + (t->cur + 256) < t->cap) { u32 c = t->cur; p = (char*)t->base + c; t->set = true; t->cur = n + c; t->last = c; } return p;')])
C('00b55c58','P1TPb',*['struct T { int a; %s h; }; struct P { u32 a, b; };\nextern "C" %s fn_00b78c14(%s, P*, bool*);\nu32 f(T* t, %s* o) { P p; bool b; fn_00b78c14(t->h, &p, &b); *o = b; return p.b; }'%(h,r,h,'bool') for h in ('int','u32','void*') for r in ('int','void','bool')])
C('00b3824c','P1T',*['struct N { int a; N* nx; }; struct T { int x[2]; N* h; };\nN* f(T* t) { %s }'%b for b in ('N* p = t->h; if (!p) %s t->h = p->nx; p->nx = 0; return p;'%TRAP,'if (!t->h) %s N* p = t->h; t->h = p->nx; p->nx = 0; return p;'%TRAP)])
C('00b45b34','P1TP2CbPh',*['struct Cb { int x[2]; u32* p; }; struct T { char x[48]; u16 s; };\nvoid f(T* t, Cb* c, %s* h) { %s }'%(ty,b) for ty in ('u8',) for b in ('u16 v = *(u16*)h; if (t->s != v) { t->s = v; u32* p = c->p; c->p = p + 3; p[0] = 0x80308; p[1] = h[0] | 512; p[2] = h[1]; }','u16 v = *(u16*)h; if (t->s == v) return; t->s = v; u32 a = h[0] | 512; u32 b = h[1]; u32* p = c->p; c->p = p + 3; p[2] = b; p[0] = 0x80308; p[1] = a;','u16 v = *(u16*)h; if (t->s == v) return; t->s = v; u32* p = c->p; c->p = p + 3; p[0] = 0x80308; p[1] = h[0] | 512; p[2] = h[1];')])
C('00b48604','i',*['enum En { E0, E1, E2, E3, E4, E5 };\nEn f(int x) { %s }'%b for b in ('switch (x) { case 2: return E2; case 3: return E3; case 4: return E4; case 5: return E5; } return E1;','switch (x) { case 1: return E1; case 2: return E2; case 3: return E3; case 4: return E4; case 5: return E5; default: return E1; }','switch (x) { default: case 1: return E1; case 2: return E2; case 3: return E3; case 4: return E4; case 5: return E5; }')])
C('00b5b10c','P1TP1D',*['struct T { char x0[16]; int a16; char x1[12]; int a32; int a36; char x2[8]; int a48; char x3[12]; u16 a64; int a68, a72; }; struct D { %s p, q, r; int d; u16 e; int g, h; };\nvoid f(T* t, D* d) { %s }'%(ty,b.replace('$',ty)) for ty in ('char*',) for b in ('char* p = (char*)t + t->a16; d->p = p; d->q = p + t->a48; d->r = p + t->a32; d->d = t->a36; d->e = t->a64; d->g = t->a68; d->h = t->a72;','char* p = (char*)t + t->a16; d->p = p; d->r = p + t->a32; d->d = t->a36; d->q = p + t->a48; d->e = t->a64; d->g = t->a68; d->h = t->a72;')])
C('00b29fb0','i',*['enum En { E0 = 0, E16 = 16, E80 = 80, E128 = 128, E144 = 144 };\n%s f(int x) { %s }'%(r,b) for r in ('En','int') for b in ('switch (x) { case 1: return E128; case 2: return E80; case 3: return E16; case 4: return E144; } return E0;','switch (x) { case 0: return E0; case 1: return E128; case 2: return E80; case 3: return E16; case 4: return E144; default: return E0; }')])
def run_():
    import os,sys,sweep; from concurrent.futures import ThreadPoolExecutor
    sweep.flags(['-O3']); want=sys.argv[1:]
    M=F
    for a,L in M.items():
        if want and a not in want: continue
        with ThreadPoolExecutor(3) as p: r=sorted(p.map(sweep.one,[(a,900+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda q:q[0])
        if r[0][0]==0: sweep.keep(r[0][2],a)
        print(a,r[0][0],r[0][1],r[0][3][:90].replace('\n',' ') if r[0][0]==999 else '','KEPT' if r[0][0]==0 else '',flush=True)
        if r[0][0] and r[0][0]<999 and want: sweep.show(a,r[0][2],40)
import os,sys
