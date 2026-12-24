import sys,re
import my9; from my9 import *
F.clear()
from mam import main
P=[]
KY='struct Ky { u32 n; void* p; };\nstruct N { u32 a, b; Ky k; };\n'
for l8 in ('for (u32 i = 0; i < n; i++) if (*x++ != *y++) return false;','for (u32 i = 0; i < n; i++) { if (*x != *y) return false; x++; y++; }','for (; n; n--) if (*x++ != *y++) return false;','for (u32 i = 0; i < n; i++) if (x[i] != y[i]) return false;'):
 for ty in ('u64','long long'):
  for sw in (0,1):
   for by in (('const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8;'),('const u8* x = (const u8*)((const u64*)a->p + m); const u8* y = (const u8*)((const u64*)b->p + m);')):
    e='static inline bool e8(const u8* x, const u8* y, u32 n) { %s return true; }\nstatic inline bool e64(const %s* x, const %s* y, u32 n) { %s return true; }\n'%(l8,ty,ty,l8)
    e+='static inline bool eq(const Ky* a, const Ky* b) { if (a->n != b->n) return false; u32 r = a->n & 7; u32 m = a->n >> 3; %s return e8(%s, r) && e64((const %s*)%s->p, (const %s*)%s->p, m); }\n'%(by,'x, y' if sw==0 else 'y, x',ty,'ab'[sw],ty,'ba'[sw])
    for u in ('eq(k, &n->k)','eq(&n->k, k)'):
     P.append(SA+KY+e+'N* f(N* n, const Ky* k) { return %s ? n : 0; }'%u)
C('00b691ec','P1NPK2Ky',*P)
P=[]
VP='struct Vp { short a, b, c, d; float e, f, g; float h, i; float j, k; };\n'
S0=['x','y','w','h']
flds='struct Vx { short x, y, w, h; float n, f, o0, o1, o2, o3, s0, s1, s2, s3; short sx, sy, sw, sh; u32 c0, c1, c2, c3, c4, c5; };\n'
sq='p->x = 0; p->y = 0; p->w = 4096; p->h = 4096; p->n = 0.0f; p->f = 1.0f; p->o0 = 2048.0f; p->o1 = 2048.0f; p->o2 = 0.0f; p->o3 = 1.0f; p->s0 = 2048.0f; p->s1 = 2048.0f; p->s2 = 0.0f; p->s3 = 1.0f; p->sx = 0; p->sy = 0; p->sw = 4096; p->sh = 4096; p->c0 = 0; p->c1 = 0xffffff00; p->c2 = 0; p->c3 = 0; p->c4 = 0; p->c5 = 0;'
P=[SA+flds+'void f(Vx* p) { %s }'%sq,SA+flds.replace('struct Vx {','struct Vx { Vx();')+'Vx::Vx() { %s }'%sq.replace('p->','')]
P=[P[0],SA+flds+'void f(Vx* p) { %s }'%' '.join(x.strip()+';' for x in sq.split(';')[::-1] if x.strip())]
C('00b82e10','P2Vx',*P)
P=[]
AL='static inline u32 al(u32 x) { return (x + 15) & ~15; }\nextern "C" { void fn_00bce070(void*); u32 fn_00b5da5c(void*, void*); u32 fn_00b5df7c(void*, void*, u32, void*, u32*); }\n'
for e in ('u32 s = al(fn_00b5da5c(o, &a) + 80); u32 k = fn_00b5df7c(o, x, 25, y, &n); u32 t = al(k * 4 + n * 16 + al(n * 2) + 32); return al(s + t);','u32 s = al(fn_00b5da5c(o, &a) + 80); u32 k = fn_00b5df7c(o, x, 25, y, &n); s += al(k * 4 + (n * 16 + (al(n * 2) + 32))); return al(s);','u32 s = al(fn_00b5da5c(o, &a) + 80); u32 k = fn_00b5df7c(o, x, 25, y, &n); s += al(k * 4 + (al(n * 2) + n * 16 + 32)); return al(s);'):
  for d in ('u32 a; u32 n = 32; u32 x[25]; u32 y[32][2];','u32 a; u32 n; u32 x[25]; u32 y[32][2]; n = 32;'):
    P.append(SA+AL+'u32 f(void* o) { %s fn_00bce070(o); %s }'%(d.replace('n = 32','n') if 'n; ' not in d else d.replace(' n = 32;',''),'n = 32; '+e)); P.append(SA+AL+'u32 f(void* o) { %s fn_00bce070(o); %s }'%(d.replace('u32 n = 32','u32 n').replace(' n = 32;',''),e.replace('u32 k =','n = 32; u32 k =')))
C('00b5eab8','Pv',*P)
P=[]
CF='extern "C" int fn_00b7798c(u8);\nstruct Sf { u8 f, m; u8 z[6]; u16 w, h; u32 pp; u32 r; };\nstruct Tf { u8 a, b, c, d, e, g; u8 h, i; u32 o; u32 z0, z1, z2; u32 r; u32 q0, q1, q2; u8 k0, k1, k2, k3; u32 y0, y1; u16 w, h2; u16 v0, v1; };\n'
sq='t->b = 0; t->c = fn_00b7798c(s->f & 0x9f); t->a = ((s->f & 0x20) == 0) + 1; t->d = 1; t->e = 0; t->o = o; t->r = s->r; t->g = 0; t->k0 = 2; t->h = 0; t->i = 0; t->k1 = 0; t->w = s->w; t->h2 = s->h; t->v1 = 0; t->y1 = 64; t->z0 = 0; t->q0 = 64; t->z1 = 0; t->q1 = 64; t->z2 = 0; t->q2 = 64; t->y0 = 0; t->v0 = 0;'
P=[SA+CF+'void f(Tf* t, const Sf* s, u32 o) { %s }'%sq]
C('00affbfc','P2TfPK2Sfj',*P)
P=[]
E1='extern "C" void* fn_00b2e000(u32) __asm__("fn_00b2e000"); void* operator new(__SIZE_TYPE__) __asm__("fn_00b2e000"); void operator delete(void*, __SIZE_TYPE__) __asm__("fn_00b2dfdc");\nstruct Bk { u32 z[11]; Bk(u32, u32) __asm__("fn_00b6c434"); static void* operator new(__SIZE_TYPE__) __asm__("fn_00b2e000"); static void operator delete(void*, __SIZE_TYPE__) __asm__("fn_00b2dfdc"); };\nstatic inline u32 al(u32 x) { return (x + 15) & ~15; }\n'
E2='struct Sz { u32 a, b, c, d; %s };\nextern "C" { void fn_00af35d8(Bk*, void*, u32); void fn_00b6b9e4(Bk*); static __attribute__((noinline)) void fn_00aea3a0(void* a, Sz* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } }\n'
for ct in ('inline Sz() { a = b = c = d = 0; }','inline Sz() : a(0), b(0), c(0), d(0) {}'):
 for sz in ('s.b * 48 + s.c * 32 + al(s.b * 4) + s.d * 16 + s.c * 16','al(s.b * 4) + (s.b * 48 + s.c * 32) + s.d * 16 + s.c * 16','s.c * 16 + (al(s.b * 4) + (s.b * 48 + s.c * 32) + s.d * 16)'):
  P.append(SA+E1+E2%ct+'Bk* f(void* o) { Sz s; fn_00aea3a0(o, &s); s.c++; Bk* p = new Bk(al(%s), s.a); fn_00af35d8(p, o, 0); fn_00b6b9e4(p); return p; }'%sz)
C('00af37ec','Pv',*P)
if __name__=='__main__': main()
