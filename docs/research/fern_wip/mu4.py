import mu3; from mu3 import *
F.clear()
from mam import main
C('00b79c10','P1Tjj',*[w+'void f(T* t, u32 i, u32 v) { t->d->p.st(i, v); }' for w in W])
LK=['g.j[i]','lk(g.j, i)','(g.i + 35)[i]','g.i[i + 35]','*(const u32*)((const char*)&g + i * 4 + 140)']
V=[]
for m in MK[:1]+MK[4:]:
  for l in LK:
    for s in ('inline void Tx::st(u32 i, u32 v) { a[i] = v; mk(@); }\n','inline void Tx::st(u32 i, u32 v) { u32 id = @; a[i] = v; mk(id); }\n'):
      V.append((PX%(m,m)).replace('struct D {','static inline u32 lk(const u32* t, u32 i) { return t[i]; }\nstruct D {')+s.replace('@',l)+'inline void Tx::s6(u32 v) { a[19] = v; mk(6); }\n')
C('00b78960','PvP1Djj',*[w+'void f(void*, D* d, u32 i, u32 v) { %s }'%b for w in V[::10]+V[1::10] for b in ('Q* p = &d->p; p->t[i].s6(v); p->mk(i);','Q* p = &d->p; Tx* t = &p->t[i]; t->s6(v); p->mk(i);','Q& p = d->p; p.t[i].s6(v); p.mk(i);')])
C('00b78894','PvP1Djjj',*[w+'void f(void*, D* d, u32 i, u32 j, u32 v) { Q* p = &d->p; p->t[i].st(j, v); p->mk(i); }' for w in V])
C('00b7a418','P1Tjjj',*[w+'struct T { char x[96]; D* d; };\nvoid f(T* t, u32 i, u32 j, u32 v) { Q* p = &t->d->p; p->t[i].st(j, v); p->mk(i); }' for w in V])
C('00b7a4e0','P1TjP2Vc',*[w+'struct Vc { %s }; struct T { char x[96]; D* d; char y[404]; Vc v[8]; };\nvoid f(T* t, u32 i, Vc* v) { %s }'%(vm,b) for w in V[::10] for vm in ('u32 a[6];','u32 a, b, c, d, e, f;','float a, b, c, d; u32 e, f;') for b in ('Vc* z = &t->v[i]; *z = *v; Q* p = &t->d->p; p->t[i].s6((u32)z); p->mk(i);','Q* p = &t->d->p; t->v[i] = *v; p->t[i].s6((u32)&t->v[i]); p->mk(i);','Q* p = &t->d->p; Vc* z = &t->v[i]; *z = *v; p->t[i].s6((u32)z); p->mk(i);')])
P=[]
LV=['%s = %s;','vec_st(vec_ld(0, &%s), 0, &%s);','vec_stvx(vec_lvx(0, &%s), 0, &%s);']
AL='__attribute__((aligned(128)))'
for ty in ('typedef vector float vf;\n','struct vf { vector float v; };\n','struct __attribute__((aligned(16))) vf { float x, y, z, w; };\n','struct vf { union { vector float v; float f[4]; }; };\n'):
 for tt in ('struct %s T { char x[720]; vf c[128]; inline void st(u32 i, const vf& v) { c[i] = v; } };'%AL,'struct %s T { char x[720]; struct S { vf c[128]; inline void st(u32 i, const vf& v) { c[i] = v; } } s; inline void st(u32 i, const vf& v) { s.st(i, v); } };'%AL):
  for c in ('s + n <= 127',):
   for l in ('for (u32 i = 0; i < n; i++) t->st(s + i, p[i]);','for (u32 i = 0; i < n; ++i) t->st(i + s, d->p[i]);','{ u32 i = 0; for (u32 k = s; i < n; i++, k++) t->st(k, p[i]); }','if (n) { u32 i = 0; do { t->st(s + i, p[i]); i++; } while (i < n); }'):
    for nn in ('u32 n = h->n >> 4; u32 s = h->s; vf* p = d->p;','u32 s = h->s; u32 n = h->n / 16; vf* p = d->p;'):
     P.append(ty+tt+' struct H { u16 x[3]; u16 n; u32 s; }; struct D { int x; vf* p; };\nvoid f(T* t, H* h, D* d) { %s if (%s) %s }'%(nn,c,l))
C('00b41b28','P1TP1HP1D',*P)
P=[]
for ty in ('typedef vector float vf;\n','struct vf { vector float v; };\n','struct vf { union { vector float v; float f[4]; }; };\n'):
 for st in ('inline void st(u32 s, u32 n, vf* p) { for (u32 i = 0; i < n; i++) e[s + i] = p[i]; d = true; }','inline void st(u32 s, u32 n, vf* p) { vf* q = e + s; for (u32 i = 0; i < n; i++) q[i] = p[i]; d = true; }','inline void st(u32 s, u32 n, vf* p) { cp(&e[s], p, n); d = true; }','inline void st(u32 s, u32 n, vf* p) { if (n) { cp(&e[s], p, n); d = true; } }','inline void st(u32 s, u32 n, vf* p) { if (n) { cp(&e[s], p, n); } d = true; }'):
  for cp in ('for (u32 i = 0; i < n; i++) q[i] = p[i];','for (u32 i = 0; i < n * 16; i += 16) *(vf*)((char*)q + i) = *(vf*)((char*)p + i);','u32 i = 0; do { q[i] = p[i]; } while (++i < n);'):
   for hn in ('h->n >> 4','h->n / 16'):
    P.append(ty+'static inline void cp(vf* q, vf* p, u32 n) { %s }\nstruct S { vf c[128]; bool d; vf e[128]; %s }; struct T { char x[720]; S s; }; struct H { u16 x[3]; u16 n; u32 s; }; struct D { int x; vf* p; };\nvoid f(T* t, H* h, D* d) { t->s.st(h->s, %s, d->p); }'%(cp,st,hn))
C('00b412ac','P1TP1HP1D',*P)
P=[]
A,B1,C1,E1='((a << 4) & 0xff0)','((mx << 7) & 0x7fff80)','(mn << 19)','(e << 31)'
for t in it.permutations((A,B1,C1,E1)):
  for sh in ('%s | %s | %s | %s','(%s | %s) | (%s | %s)','%s | (%s | (%s | %s))','%s | ((%s | %s) | %s)','(%s | (%s | %s)) | %s'):
    P.append(CB%'inline void w(u32 a, u32 b) { u32* q = p; q[1] = b; q[0] = a; p = q + 2; }'+'void f(void*, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a) { c->w(((i & 255) * 32 + 6668) | 0x40000, %s); }'%(sh%t))
C('00b45f44','PvP2Cbjjjjj',*P)
C('00b6a984','P1Th','extern "C" void fn_00ae99c8(void*, u8);\nstruct T { char x[40]; u8 b; };\nvoid f(T* t, u8 v) { if (t->b != v) { fn_00ae99c8(t, v); t->b = v; } }')
C('00b7a740','P1T',*[U+sc(1,'int')+'extern "C" %s* fn_0105ad88(u8);\nstruct T { char x[40]; u32 n; };\nvoid f(T* t) { while (*fn_0105ad88(68) < t->n) sc1(30, 141); }'%k for k in ('u32','volatile u32')])
P=[]
for o in it.permutations(('p->d = d;','p->n = 0;','s->k += b;','p->a = a;','p->c = c;','p->e = e;')):
  if o.index('p->a = a;')>o.index('p->c = c;'): continue
  P.append('struct N { u32 a, b, c, d, e, f; N* n; }; struct S { int x; u32 b; int y; u32 lo, hi; char z[36]; N* l; u32 k; inline void* al(u32 n) { if (hi - lo < n) return 0; hi -= n; return (char*)b + hi; } };\nvoid f(S* s, u32 a, u32 b, u32 d, u32 c, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); p->f = f; p->b = b; s->l->n = p; s->l = p; %s }'%' '.join(o))
C('00b332a4','P1Sjjjjjj',*P)
C('00b2a16c','P1HP1EPtS2_P1M',*['struct H { u16 n; }; struct M { u16 m; }; struct E { u32 a; u16 b, c; u32 d, e; };\nvoid f(H* h, E* e, u16* o, E* w, M* m) { %s }'%b for b in ('u16 k = 0; for (u32 i = 0; i < h->n; i++, e++) if (!(e->c & m->m)) { *w++ = *e; k++; } *o = k;','u32 k = 0; u32 n = h->n; for (u32 i = 0; i < n; i++, e++) if ((e->c & m->m) == 0) { *w = *e; w++; k++; } *o = k;','u32 k = 0; u32 n = h->n; if (n) { u32 x = m->m; for (u32 i = 0; i < n; i++) { if ((e->c & x) == 0) { *w = *e; k++; w++; } e++; } } *o = k;','u32 k = 0; u32 n = h->n; if (n) { u32 i = 0; u16 x = m->m; do { if ((e->c & x) == 0) { *w = *e; k++; w++; } e++; } while (++i < n); } *o = k;')])
EH='extern "C" { void fn_00ae80e8(void*); void fn_00ae9770(void*); }\nstruct Ba { %s virtual ~Ba() {} };\nstruct De : Ba { int m; virtual ~De(); };\nDe::~De() { fn_00ae80e8(this); fn_00ae9770(&m); }'
for a in ('00ae9428','00ae948c'):
  for i,q in enumerate(('int x[3];',)): F.setdefault(a,[]).append((str(i),W0+EH%q+'\n// as ._ZN2DeD1Ev %s\n'%a))
P=[]
for al in ('static inline void cp(void* d, const void* s, u32 n) { fn_00bc8580(d, s, n & ~15); }\n','static inline void cp(void* d, const void* s, u32 n) { n &= ~15u; fn_00bc8580(d, s, n); }\n','static inline void cp(void* d, const void* s, int n) { fn_00bc8580(d, s, (n >> 4) << 4); }\n','static inline void cp(void* d, const void* s, u32 n) { fn_00bc8580(d, s, n / 16 * 16); }\n'):
 for b in ('A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; if (a->n) cp(t->m, a->p, a->n * sizeof(M3));','A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; if (n) cp(t->m, a->p, n * 64 - n * 16);','A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; if (n) cp(t->m, a->p, sizeof(M3) * n);'):
  P.append('extern "C" void* fn_00bc8580(void*, const void*, u32);\nstruct M3 { float f[12]; }; struct A { M3* p; u32 n; }; struct D { int x[4]; A a; }; struct Sk { char x[2660]; u32 n; char y[14]; bool d; }; struct T { char x[720]; Sk s; char y[309]; char m[3072]; };\nvoid f(T* t, D* d) { %s }'%b)
  P[-1]=P[-1].replace('struct M3',al+'struct M3',1) if 0 else P[-1].replace('struct A {',al+'struct A {',1)
C('00b4130c','P1TP1D',*P)
if __name__=='__main__': main()
