import mw6; from mw6 import *
F.clear()
from mam import main
import itertools as it
D='''extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd { u32 k, len, x, y; }; struct Bf { u32 h; char* base; int z; u32 cur; u32 cap; u32 last; bool set; inline bool fit(u32 n) const { return cur + (n + 256) < cap; } inline void nw() { set = false; cur = last + 16; }
inline char* get(u32 n) { u32 c = cur; char* p = base + c; last = c; cur = c + n; set = true; return p; } };
extern "C" { Bf* fn_00b3d44c(void*, u32); Nd* fn_00b3258c(Bf*, u32); }
extern void* g __asm__("lbl_G");
struct Pk { u16 t, n; u32 a; u32 b, c; u32 d; };
struct C { Bf* b; u32 h; Nd* n; inline void grow() { %s } inline void need(u32 k) { if (!b->fit(k)) grow(); } };
'''
GR=['n->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; Nd* m = fn_00b3258c(b, 16); m->y = 0; m->k = 1; m->x = 0; m->len = 0; n = m; b->nw();',
'n->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); Bf* q = fn_00b3d44c(g, 0); b = q; h = q->h; Nd* m = fn_00b3258c(q, 16); m->k = 1; m->len = 0; m->x = 0; m->y = 0; n = m; b->nw();',
'Nd* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; Nd* m = fn_00b3258c(b, 16); m->y = 0; m->k = 1; m->x = 0; m->len = 0; Bf* z = b; n = m; z->set = false; z->cur = z->last + 16;']
FN='static __attribute__((noinline)) '
PKS=['Bf* q = b; q->last = q->cur; Pk* p = (Pk*)(q->base + q->cur); p->a = 0; p->t = T; p->n = N; X q->set = false; q->cur = q->last + S;','Pk* p = (Pk*)b->get(S); p->a = 0; p->t = T; p->n = N; X b->set = false; b->cur = b->last + S;','Pk* p = (Pk*)b->get(S); p->t = T; p->n = N; p->a = 0; X b->set = false; b->cur = b->last + S;']
TCs='extern "C" {'+''.join('static __attribute__((noinline)) %s fn_%s(%s) { __asm__ volatile ("" : : %s : "memory"); stub_any(); %s }\n'%x for x in ())+'}'
for a,t,nn,s,x,sig in (('00b0516c',26,0,16,'','P1C'),('00b069a8',27,0,16,'','P1C'),('00b05714',34,16,32,'p->d = v;','P1Cj')):
  C(a,sig,*[SA+D%gr+'void f(C* c%s) { c->need(%d); C* t = c; %s }'%(', u32 v' if x else '',s if 0 else s,pk.replace('b->','t->b->').replace('q = b','q = t->b').replace('T;','%d;'%t).replace('N;','%d;'%nn).replace(' + S',' + %d'%s).replace('(S)','(%d)'%s).replace('X',x)) for gr in GR for pk in PKS])
C('00c62684','P1Cj',*[SA+D%gr+'char* f(C* c, u32 n) { c->need(n); return c->b->get(n); }' for gr in GR])
GC='struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); };\nstatic inline void w(Cx* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }\n'
C('00b78a4c','P1Tj',*[GC+'extern Cx* g __asm__("lbl_G"); struct T;\nvoid f(T* t, u32 v) { w(g, 0x417cc, 0); w(g, 0x41800, 0x1000000 | (%s)); }'%e for e in ('(v + 4) << 4','((v + 4) << 4) & 0xfffff0')])
O=['((a & 0xff) | ((b & 0xff) << 8) | ((c & 0xff) << 16) | ((d & 0xff) << 12) | (e << 28) | ((f & 0xff) << 20))']
C('00b826fc','v',*[GC+'struct S { int x[5]; u32 a, b, c, d, e, f; }; struct P { int x[5]; Cx* c; }; struct G { int x[2]; u32 i; S* s; P* p; }; extern G g __asm__("lbl_G");\nstatic inline void tc(Cx* k, u8 i, u32 a, u32 b, u32 c, u32 d, u32 e, u32 f) { if (k->c + 2 > k->e) { if (k->cb(k, 2) != 0) return; } u32* q = k->c; q[0] = 0x41a08 + i * 32; q[1] = %s; k->c += 2; }\nvoid f() { u32 i = g.i; S* s = g.s; tc(g.p->c, i, s->a, s->b, s->c, s->d, s->e, s->f); }'%e for e in ('(a & 0xff) | ((b & 0xff) << 8) | ((c & 0xff) << 16) | ((d & 0xff) << 12) | (e << 28) | ((f & 0xff) << 20)','a | (b << 8) | (c << 16) | (d << 12) | (e << 28) | (f << 20)')])
D3='extern "C" { void fn_00b7c474(void*, void*, void*); void fn_00bcdfa0(void*, u32, u32); }\n'+GC+'struct R { int x[2]; u32 f8; int y; u32 f16; int z; u32 f24; int w; unsigned long long f32; }; struct K { int x[3]; u32 f12; }; struct A { int x[5]; Cx* c; }; struct M { char x[92]; A* a; char y[16]; unsigned long long f112; K* k; };\n'
B3=['bool ch = false; if (m->k->f12 != r->f24) { fn_00b7c474(m, m->a, r); r->f24 = m->k->f12; ch = true; } if (m->f112 != r->f32) { fn_00bcdfa0(m->a->c, r->f8, r->f16); r->f32 = m->f112; } else if (ch) { w(m->a->c, 0x408e4, r->f16 | 1); }','bool ch = false; if (m->k->f12 != r->f24) { fn_00b7c474(m, m->a, r); r->f24 = m->k->f12; ch = true; } if (r->f32 != m->f112) { fn_00bcdfa0(m->a->c, r->f8, r->f16); r->f32 = m->f112; } else { if (ch) w(m->a->c, 0x408e4, r->f16 | 1); }']
C('00b55e88','P1TP1U',*[D3+'struct T { int x; M* m; }; struct U { int x[4]; R* r; };\n%s'%('static inline void ff(M* m, R* r) { %s }\nvoid f(T* t, U* u) { ff(t->m, u->r); }'%b if i else 'void f(T* t, U* u) { M* m = t->m; R* r = u->r; %s }'%b) for b in B3 for i in (0,1)])
C('00b48770','P1TP1U',*[D3+'struct V { int x[4]; R* r; }; struct U { int x; M* m; }; struct T { int x[2]; V* v; };\n%s'%('static inline void ff(M* m, R* r) { %s }\nvoid f(T* t, U* u) { ff(u->m, t->v->r); }'%b if i else 'void f(T* t, U* u) { M* m = u->m; R* r = t->v->r; %s }'%b) for b in B3 for i in (0,1)])
C('00b82c60','P1T',*['typedef void (*Fn)();\nextern Fn b_[6] __asm__("lbl_b"); struct G { int x[2]; u32 a; void* t; u32 b; }; extern G g __asm__("lbl_G"); void none() __asm__("fn_none"); struct T { char x[140]; u32 b; int y; u32 a; };\nvoid f(T* t) { %s %s }'%(o,' '.join('if (h%d != none) h%d();'%(i,i) for i in range(6))) for o in ('g.a = t->a; g.b = t->b; g.t = t;','g.a = t->a; g.t = t; g.b = t->b;')])
F['00b82c60']=[(k,s.replace('extern Fn b_[6] __asm__("lbl_b");',''.join('extern Fn h%d __asm__("lbl_h%d"); '%(i,i) for i in range(6)))) for k,s in F['00b82c60']]
C('00b88598','P1T',*['struct E { u32 a, b; bool u; }; extern E g[] __asm__("lbl_G");\nint f(int* o) { %s }'%b for b in ('for (int i = 0; i < 15; i++) { if (!g[i].u) { g[i].a = 0; g[i].b = 0; g[i].u = true; *o = i; return 0; } } return -1;','int i; for (i = 0; i < 15; i++) if (!g[i].u) break; if (i == 15) return -1; g[i].a = 0; g[i].b = 0; g[i].u = true; *o = i; return 0;','for (int i = 0; i < 15; i++) { E* e = &g[i]; if (!e->u) { e->a = 0; e->b = 0; e->u = true; *o = i; return 0; } } return -1;')])
F['00b88598']=[(k,s.replace('P1T','Pi')) for k,s in F['00b88598']]
P=[]
for l in ('for (O** i = v->d, **e = v->d + v->n; i != e; ++i) (*i)->M(a);','O** i = v->d; O** e = v->d + v->n; while (i != e) (*i++)->M(a);','for (O** i = v->d; i != v->d + v->n; ++i) (*i)->M(a);'):
  P.append('struct A; struct O { %s virtual void a6(A*); %s virtual void a14(A*); virtual void a15(A*); }; struct V { int x; u32 n; O** d; }; struct T : O { int x[2]; V v; V w; };\nvoid f(T* t, A* a) { { V* v = &t->v; %s } t->a14(a); { V* v = &t->w; %s } }'%(' '.join('virtual void v%d();'%i for i in range(6)),' '.join('virtual void w%d();'%i for i in range(7)),l.replace('M(','a6('),l.replace('M(','a15(')))
C('00ae9e18','P1TP1A',*P)
C('00b13798','Ph',*['static inline void sw(u8* p) { %s }\nstatic inline void s2(u8* p) { u8 a = p[0]; p[0] = p[1]; p[1] = a; }\nvoid f(u8* t) { %s }'%(s,'sw(t + 32); sw(t + 36); sw(t + 40); sw(t + 44); s2(t + 48); sw(t + 52); s2(t + 56); s2(t + 58);') for s in ('u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a;','u8 a = p[0]; u8 b = p[1]; u8 c = p[2]; u8 d = p[3]; p[0] = d; p[1] = c; p[2] = b; p[3] = a;','u8 a = p[0]; p[0] = p[3]; p[3] = a; a = p[1]; p[1] = p[2]; p[2] = a;')])
F['00b7e100']=[]
C('00b7e100','P1TPvS1_PP1B',*[SA+s[s.index('extern "C" void* fn_00bc8b30'):].split('\n// as')[0].replace('extern "C" O* fn_00b7bf50(void*, void*);','static __attribute__((noinline)) O* fn_00b7bf50(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); O* r; __asm__ ("" : "=r"(r)); return r; }').replace('H h(fn_00b7bf50(a, b)); r->h = h; *o = r;',b) for k,s in mw2.G1['00b7e100'] for b in ('{ H h(fn_00b7bf50(a, b)); r->h = h; } *o = r;','r->h = fn_00b7bf50(a, b); *o = r;')])
if __name__=='__main__': main()
