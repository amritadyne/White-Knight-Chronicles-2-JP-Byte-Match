from mab import *; F.clear()
from mam import main
import itertools as it
from mr9 import sc,U
F.clear()
MK=['inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id; }','inline void mk(u32 id) { u32 o = b[id]; q[o & c] = id; c += o & 1; b[id] = 0; }','inline void mk(u32 id) { u32 o = b[id]; b[id] = 0; q[o & c] = id; c += o & 1; }','inline void mk(u32 id) { u32 o = b[id]; u32 k = o & c; c += o & 1; b[id] = 0; q[k] = id; }','inline void mk(u32 id) { u32 o = b[id]; b[id] = 0; u32 k = o & c; c += o & 1; q[k] = id; }']
PS='struct P { u32 a[35]; u32 b[28]; u32 q[30]; u32 c; %s inline void st(u32 i, u32 v); };\nstruct G { u32 i[35], j[35]; }; extern const G g __asm__("lbl_011be3c8");\nstruct D { char x[24]; P p; }; struct T { char x[100]; D* d; };\n'
STS=['inline void P::st(u32 i, u32 v) { a[i] = v; mk(g.i[i]); }\n','inline void P::st(u32 i, u32 v) { u32 id = g.i[i]; a[i] = v; mk(id); }\n']
FB=['static inline u32 fb(float f) { union { float f; u32 u; } x; x.f = f; return x.u; }\n','static inline u32 fb(float f) { return *(u32*)&f; }\n']
W=[PS%m+s for m in MK for s in STS]
C('00b78830','PvP1Djj',*[w+'void f(void*, D* d, u32 i, u32 v) { d->p.st(i, v); }' for w in W])
C('00b79c10','P1Tj',*[w+'void f(T* t, u32 i) { t->d->p.st(i, 0); }' for w in W])
C('00b79c78','PvP1Djf',*[w+fb+'void f(void*, D* d, u32 i, float v) { d->p.st(i, fb(v)); }' for w in W for fb in FB])
C('00b79ba0','P1Tjf',*[w+fb+'void f(T* t, u32 i, float v) { t->d->p.st(i, fb(v)); }' for w in W for fb in FB])
PX='struct Tx { u32 a[20]; u32 b[7]; u32 q[9]; u32 c; u32 z; %s inline void st(u32 i, u32 v); inline void s6(u32 v); };\nstruct Q { u32 z; Tx t[8]; u32 b[8]; u32 q[9]; u32 c; %s };\nstruct G { u32 i[35], j[35]; }; extern const G g __asm__("lbl_011be3c8");\nstruct D { char x[24]; Q p; };\n'
S2=['inline void Tx::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }\ninline void Tx::s6(u32 v) { a[19] = v; mk(6); }\n','inline void Tx::st(u32 i, u32 v) { u32 id = g.j[i]; a[i] = v; mk(id); }\ninline void Tx::s6(u32 v) { a[19] = v; mk(6); }\n']
V=[(PX%(m,m)+s) for m in MK for s in S2]
C('00b78960','PvP1Djj',*[w+'void f(void*, D* d, u32 i, u32 v) { d->p.t[i].s6(v); d->p.mk(i); }' for w in V])
C('00b78894','PvP1Djjj',*[w+'void f(void*, D* d, u32 i, u32 j, u32 v) { d->p.t[i].st(j, v); d->p.mk(i); }' for w in V])
C('00b7a418','P1Tjjj',*[w+'struct T { char x[96]; D* d; };\nvoid f(T* t, u32 i, u32 j, u32 v) { %s }'%b for w in V for b in ('t->d->p.t[i].st(j, v); t->d->p.mk(i);','Q* p = &t->d->p; p->t[i].st(j, v); p->mk(i);')])
C('00b7a4e0','P1TjP2Vc',*[w+'struct Vc { u32 a[6]; }; struct T { char x[96]; D* d; char y[404]; Vc v[8]; };\nvoid f(T* t, u32 i, Vc* v) { %s }'%b for w in V for b in ('t->v[i] = *v; Q* p = &t->d->p; p->t[i].s6((u32)&t->v[i]); p->mk(i);','t->v[i] = *v; t->d->p.t[i].s6((u32)&t->v[i]); t->d->p.mk(i);')])
VT='typedef vector float vf;\n'
C('00b41b28','P1TP1HP1D',*[VT+'struct S { vf c[128]; }; struct %s T { char x[720]; S s; }; struct H { u16 x[3]; u16 n; u32 s; }; struct D { int x; vf* p; };\nvoid f(T* t, H* h, D* d) { u32 n = h->n >> 4; u32 s = h->s; vf* p = d->p; if (%s) %s }'%(al,c,l) for al in ('__attribute__((aligned(128)))','') for c in ('s + n <= 127','s + n < 128') for l in ('for (u32 i = 0; i < n; i++) t->s.c[s + i] = p[i];','{ u32 i = 0; while (i < n) { t->s.c[s + i] = p[i]; i++; } }')])
C('00b412ac','P1TP1HP1D',*[VT+'struct S { vf c[128]; bool d; vf e[128]; %s }; struct %s T { char x[720]; S s; }; struct H { u16 x[3]; u16 n; u32 s; }; struct D { int x; vf* p; };\nvoid f(T* t, H* h, D* d) { %s }'%(m,al,b) for al in ('__attribute__((aligned(128)))','') for m,b in (('inline void st(u32 s, u32 n, vf* p) { for (u32 i = 0; i < n; i++) e[s + i] = p[i]; d = true; }','t->s.st(h->s, h->n >> 4, d->p);'),('inline void st(u32 s, u32 n, vf* p) { vf* q = e + s; for (u32 i = 0; i < n; i++) q[i] = p[i]; d = true; }','t->s.st(h->s, h->n >> 4, d->p);'),('','S* s = &t->s; u32 n = h->n >> 4; vf* q = &s->e[h->s]; vf* p = d->p; for (u32 i = 0; i < n; i++) q[i] = p[i]; s->d = true;'))])
CB='struct Cb { int x[2]; u32* p; %s };\n'
P=[]
for cw in ('u32* q = p; q[1] = b; q[0] = a; p = q + 2;','u32* q = p; p = q + 2; q[1] = b; q[0] = a;','u32* q = p; q[0] = a; q[1] = b; p = q + 2;'):
 for ex in ('((a & 255) << 4) | (((mx & 0xffff) << 7) | (mn << 19)) | (e << 31)','(((mx << 7) & 0x7fff80) | (mn << 19)) | ((a << 4) & 0xff0) | (e << 31)','(e << 31) | (((a << 4) & 0xff0) | (((mx << 7) & 0x7fff80) | (mn << 19)))','(e << 31) | (mn << 19) | ((mx << 7) & 0x7fff80) | ((a << 4) & 0xff0)'):
  P.append(CB%('inline void w(u32 a, u32 b) { %s }'%cw)+'void f(void*, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a) { c->w(((i & 255) * 32 + 6668) | 0x40000, %s); }'%ex)
C('00b45f44','PvP2Cbjjjjj',*P)
C('00b6a984','P1Ti',*['extern "C" void fn_00ae99c8(void*, int);\nstruct T { char x[40]; %s b; };\nvoid f(T* t, int v) { if (t->b != v) { fn_00ae99c8(t, v); t->b = v; } }'%t for t in ('u8',)])
LK='struct G { int x[2]; u32 m; int y; u64 t; char z[2192]; u64 b; }; extern G g __asm__("lbl_01551208");\n'
C('00b78bb8','v',*[U+sc(1,'int')+sc(2,'int')+LK+'u64 f() { %s }'%b for b in ('sc2(g.m, 0, 102); u64 r = g.t; sc1(g.m, 104); return r;','G* p = &g; sc2(p->m, 0, 102); u64 r = p->t; sc1(p->m, 104); return r;')])
C('00b7a220','v',*[U+sc(1,'int')+sc(2,'int')+LK+'%s u64 g0() { %s }\nu64 f() { u64 r = g0(); return r - g.b; }'%('static inline',b) for b in ('sc2(g.m, 0, 102); u64 r = g.t; sc1(g.m, 104); return r;','G* p = &g; sc2(p->m, 0, 102); u64 r = p->t; sc1(p->m, 104); return r;')])
C('00b6a700','P1T',*[U+sc(2,'int')+'struct L { u64 t; bool b; }; struct T { int x; L* l; };\nint f(T* t) { L* l = t->l; if (l->b) { u64 v; sc2(l->t, (u32)&v, 44); l->b = false; } return 0; }'])
C('00b7a740','P1T',*[U+sc(1,'int')+'extern "C" %s* fn_0105ad88(u8);\nstruct T { char x[40]; u32 n; };\nvoid f(T* t) { while (t->n > *fn_0105ad88(68)) sc1(30, 141); }'%k for k in ('u32','volatile u32')])
C('00b3f2ac','P1Gj',*['static inline void CK(bool b) { if (!b) %s }\nstruct G { u32 a, b, c, d; int x[4]; u32 l, n; };\nvoid f(G* g, u32 n) { CK(%s); g->d = n + g->d; if (g->c == g->d) g->d = g->a; %s }'%(TRAP,c,z) for c in ('g->l && g->n >= n','g->l != 0 && n <= g->n') for z in ('g->n = 0; g->l = 0;','g->l = 0; g->n = 0;')])
SW=['static inline void sw(u8& a, u8& b) { u8 t = a; a = b; b = t; }\nstatic inline void s4(u8* p) { sw(p[0], p[3]); sw(p[1], p[2]); }\n','static inline void s4(u8* p) { u8 a = p[0]; p[0] = p[3]; p[3] = a; a = p[1]; p[1] = p[2]; p[2] = a; }\n','static inline void s4(void* v) { u8* p = (u8*)v; u8 t = p[0]; p[0] = p[3]; p[3] = t; u8 s = p[1]; p[1] = p[2]; p[2] = s; }\n','static inline void s4(u8* p) { u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }\n']
C('00b13738','P1T',*[s+'struct T { u32 a, b, c; };\nvoid f(T* t) { s4((u8*)&t->b); s4((u8*)&t->c); }' for s in SW])
P=[]
for o in it.permutations(('p->f = f;','p->b = b;','s->l->n = p;','s->l = p;','s->k += b;')):
  if o.index('s->l->n = p;')>o.index('s->l = p;'): continue
  P.append('struct N { u32 a, b, c, d, e, f; N* n; }; struct S { int x; u32 b; int y; u32 lo, hi; char z[36]; N* l; u32 k; inline void* al(u32 n) { if (hi - lo < n) return 0; hi -= n; return (char*)b + hi; } };\nvoid f(S* s, u32 a, u32 b, u32 d, u32 c, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); %s p->d = d; p->n = 0; p->a = a; p->c = c; p->e = e; }'%' '.join(o))
C('00b332a4','P1Sjjjjjj',*P)
C('00b2a16c','P1HP1EPtS2_S3_'if 0 else 'P1HP1EPtS2_S3_',*['struct H { u16 n; }; struct E { u32 a; u16 b, c; u32 d, e; };\nvoid f(H* h, E* e, u16* o, E* w, u16* m) { %s }'%b for b in ('u16 k = 0; for (u32 i = 0; i < h->n; i++, e++) if (!(e->c & *m)) { *w++ = *e; k++; } *o = k;','u32 k = 0; u32 n = h->n; for (u32 i = 0; i < n; i++, e++) if ((e->c & *m) == 0) { *w = *e; w++; k++; } *o = k;','u32 k = 0; u32 n = h->n; u32 x = *m; for (u32 i = 0; i < n; i++) { if ((e->c & x) == 0) { *w = *e; k++; w++; } e++; } *o = k;')])
F['00b2a16c']=[(k,s.replace('PtS2_S3_','PtS2_S3_').replace('_Z1fP1HP1EPtS2_S3_','_Z1fP1HP1EPtS2_S3_')) for k,s in F['00b2a16c']]
EH='extern "C" void fn_00ae80e8(void*);\nstruct Mb { int a; ~Mb() __asm__("fn_00ae9770"); };\nstruct Ba { int x[3]; virtual ~Ba() {} };\nstruct De : Ba { %sMb m; virtual ~De(); };\nDe::~De() { fn_00ae80e8(this); }'
for a in ('00ae9428','00ae948c'):
  for q in ('',): F.setdefault(a,[]).append(('0',W0+EH%q+'\n// as ._ZN2DeD1Ev %s\n'%a))
C('00b4130c','P1TP1D',*['extern "C" void* fn_00bc8580(void*, const void*, u32);\nstruct A { u32 p, n; }; struct D { int x[4]; A a; }; struct Sk { char x[2660]; u32 n; char y[14]; bool d; }; struct T { char x[720]; Sk s; char y[313]; char m[3072]; };\nvoid f(T* t, D* d) { %s }'%b for b in ('A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 z = (a->n * 48) & ~15; if (a->n) fn_00bc8580(t->m, (void*)a->p, z);','Sk* s = &t->s; A* a = &d->a; s->d = true; s->n = a->n; u32 n = a->n; if (n) fn_00bc8580(t->m, (void*)a->p, (n * 48) & ~15);')])
if __name__=='__main__': main()
