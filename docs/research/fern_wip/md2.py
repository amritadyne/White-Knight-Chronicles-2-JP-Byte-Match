from mab import *; F.clear()
from mam import main
import itertools as it
HP='struct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };\n'
C('00b02c68','P1HPvS1_',*[HP+'struct V { O *x, *y, *z, *w; }; struct Pk { short a, b; O* c; %s };\nextern "C" Pk* fn_00c62684(H*, u32); extern "C" V* fn_00b5b494(void*, void*);\nvoid f(H* h, void* a, void* b) { Pk* p = fn_00c62684(h, 32); V* v = fn_00b5b494(a, b); %s %s }'%(d,i,e) for d,i in (('int d[2]; V v;','p->c = 0; p->a = 14; p->b = 16; p->v.x = v->x; p->v.y = v->y; p->v.z = v->z; p->v.w = v->w;'),('int d[2]; V v;','p->c = 0; p->a = 14; p->b = 16; p->v = *v;'),('int d[2]; O* v[4];','p->c = 0; p->a = 14; p->b = 16; O** q = (O**)v; for (int i = 0; i < 4; i++) p->v[i] = q[i];')) for e in ('O* o = h->o; o->cur = o->beg + 32; o->b = false;','O* o = h->o; o->b = false; o->cur = o->beg + 32;','h->o->cur = h->o->beg + 32; h->o->b = false;')])
N='struct N { int a, b, c, d, e, g, h; u32 s, t; int i, j, k; }; struct T { int a, b; u32 c, d; int x[2]; N *p, *q; };\n'
C('00b321c8','P1Tjjii',*['extern "C" void* fn_00bcdc60(u32)%s;\n'%' throw()'+N+'void f(T* t, u32 b, u32 n, int x, int y) { N* q = (N*)fn_00bcdc60(48); q->b = 0; q->c = 0; q->d = 0; q->e = 0; q->g = 0; q->h = 0; q->i = 0; q->j = 0; q->k = 0; q->a = 0; %s %s %s }'%(p,r,e) for p in ('t->d = n; t->a = y; t->b = x;','t->a = y; t->b = x; t->d = n;') for r in ('q->s = b; q->t = b + n;','q->t = b + n; q->s = b;','q->s = b; q->t = n + b;','q->s = b; q->t = q->s + n;') for e in ('t->q = q; t->c = b; t->p = q;','t->c = b; t->q = q; t->p = q;','t->c = b; t->p = t->q = q;')])
E='struct E { char x[768]; int a; int y[2]; u16 g; u8 b; u8 z; }; struct T { u32 n; int x[2]; E* p; u16 id; u16 nx() { %s } };\n'
C('00b2a000','P1T',*[E%nx+'u32 f(T* t) { u32 i = 0; for (; i < t->n; i++) if (!t->p[i].b) break; %s E* e = &t->p[i]; %s return i; }'%(TRAP,b) for nx in ('u16 r = id; id = r + 1; if (id == 0) id = 1; return r;','u16 r = id++; if (!id) id = 1; return r;') for b in ('e->g = 0; e->b = 1; e->a = 0; e->g = t->nx();','e->b = 1; e->a = 0; *(volatile u16*)&e->g = 0; e->g = t->id++; if (t->id == 0) t->id = 1;','*(volatile u16*)&e->g = 0; e->b = 1; e->g = t->id++; e->a = 0; if (t->id == 0) t->id = 1;','*(volatile u16*)&e->g = 0; e->g = t->id; e->b = 1; e->a = 0; u16 q = t->id + 1; t->id = q; if (q == 0) t->id = 1;')])
V4='typedef __attribute__((altivec(vector__))) float V4;\nstruct M4 { V4 v[4]; };\nextern "C" { V4 __builtin_altivec_x(int); }\n'
C('00ae93b0','P1T',*[]) if 0 else None
B='struct Bq { virtual ~Bq(); }; '
if __name__=='__main__': main()
