import my6; from my6 import *
F.clear()
from mam import main
import itertools as it
P=[]
for g in ('u32 k = *(volatile u32*)&c->b->cur; if (m + c->b->f60 > k)','if (*(volatile u32*)&c->b->cur < m + c->b->f60)','const Bf* z = c->b; u32 k = *(volatile const u32*)&z->cur; if (m + z->f60 > k)','if (c->b->low(m))','if (c->b->low2(m))'):
  P.append(SA+HD2.replace('u32 f60;','u32 f60; inline bool low(u32 m) const { u32 k = *(volatile const u32*)&cur; return m + f60 > k; } inline bool low2(u32 m) const { return *(volatile const u32*)&cur < m + f60; }')+'void* f(C* c, u32 n, u32 m) { %s { c->grow(); return fn_00b3258c(c->b, n); } if (!c->b->fit(n)) c->grow(); return c->b->get(n); }'%g)
C('00b04db4','P1Cjj',*P)
DV='struct Dv { u16 x, y, w, h; float n, f; float s[4]; float o[4]; };\nstruct F4 { float v[4]; };\n'
CA=['d->s[0] = w * 0.5f; d->s[1] = h * -0.5f; d->s[2] = (f1 - n1) * 0.5f; d->s[3] = 0; d->o[0] = x + w * 0.5f; d->o[1] = (h - y) + h * -0.5f; d->o[2] = (f1 + n1) * 0.5f; d->o[3] = 0;',
'float W = w, H = h, X = x, Y = y; d->s[0] = W * 0.5f; d->s[1] = H * -0.5f; d->s[2] = (f1 - n1) * 0.5f; d->s[3] = 0; d->o[0] = X + W * 0.5f; d->o[1] = (H - Y) + H * -0.5f; d->o[2] = (f1 + n1) * 0.5f; d->o[3] = 0;',
'd->s[0] = w * 0.5f; d->s[1] = h * -0.5f; d->s[2] = (f1 - n1) * 0.5f; d->s[3] = 0; d->o[0] = x + d->s[0]; d->o[1] = (h - y) + d->s[1]; d->o[2] = (f1 + n1) * 0.5f; d->o[3] = 0;',
'd->s[0] = w * 0.5f; d->s[1] = h * -0.5f; d->s[2] = (f1 - n1) * 0.5f; d->s[3] = 0; d->o[0] = x + d->s[0]; d->o[1] = ((float)h - y) + d->s[1]; d->o[2] = (f1 + n1) * 0.5f; d->o[3] = 0;']
P=[];Q=[]
for ca in CA:
 for hd in (T(31)+' '+N(48)+' p->u.i.v = 0;','p->u.i.v = 0; '+N(48)+' '+T(31),'p->u.i.v = 0; '+T(31)+' '+N(48)):
  for hh in ('d->x = x; d->y = y; d->w = w; d->h = h; d->n = n1; d->f = f1;',):
   P.append(SA+HD+DV+'void f(C* c, u16 x, u16 y, u16 w, u16 h, float n1, float f1) { if (!c->b->fit(64)) c->grow(); Bf* q = c->b; %s %s Dv* d = (Dv*)(p + 1); %s %s %s }'%(APS[0],hd,hh,ca,E(64)[0]))
   ca2=ca.replace('(f1 ','(d->f ').replace(' n1)',' d->n)')
   for z in ('d->w','w'):
    import re
    c3=re.sub(r'\b(?<!->)([xywh])\b(?! =)',r'd->\1',ca2) if z!='w' else ca2
    Q.append(SA+HD+DV+'void f(C* c, u16 x, u16 y, u16 w, u16 h, float n1, float f1, const F4* a, const F4* b) { if (!c->b->fit(64)) c->grow(); %s %s Dv* d = (Dv*)(p + 1); %s if (a && b) { for (int i = 0; i < 4; i++) { d->s[i] = a->v[i]; d->o[i] = b->v[i]; } } else { %s } Bf* q = c->b; %s }'%('Pk* p = (Pk*)c->b->get(64);',hd,hh,c3,E(64)[0]))
C('00b06ad0','P1Ctttt'+'ff',*P); C('00b05b00','P1CttttffPK2F4S3_',*Q)
P=[]
O8='struct Te { u32 a, b, c; char d, e; u8 f, g; u32 h, w, i, j; };\nstruct Tx { u32 z[4]; void* t; };\nextern "C" Te* fn_00b84da8(void*);\n'
for cond in ('if (c->b->cap - c->b->cur <= 160) c->grow();','if (!(c->b->cap - c->b->cur > 160)) c->grow();'):
 for w in ('u32 w = o->w; if (o->f == 1) w |= 0x80000000;','u32 w = o->f == 1 ? o->w | 0x80000000 : o->w;'):
  for wh in ('p->t = 13; p->u.s.e = (u32)d; p->u.s.g = w; p->u.s.c = 32; p->u.s.d = 0; p[1].t2 = a; p->n = 16;','p->u.s.e = (u32)d; p->t = 13; p->u.s.g = w; p->u.s.c = 32; p->u.s.d = 0; p[1].t2 = a; p->n = 16;'):
   P.append(SA+HD+EX+O8+'void f(C* c, u32 a, Tx* t) { %s Pk* p = (Pk*)fn_00c62684(c, 32); Te* o = fn_00b84da8(t->t); Te* d = (Te*)fn_00b32654(c->b, 32); *d = *o; %s %s Bf* q = c->b; q->set = false; q->cur = q->last + 32; }'%(cond,w,wh.replace('p[1].t2','*(u32*)(p + 1)')))
C('00b042d8','P1CjP2Tx',*P)
X3='struct It { u16 a, b; }; struct De { u32 z[3]; u16 n; };\nextern "C" { De* fn_00b5b350(void*, u32); const It* fn_00b5b394(void*, De*); void* fn_00b5b3b0(void*, u32); }\n'
P=[];Q=[]
for lp in ('for (u32 i = 0; i < e->n; i++, t++)','for (u32 i = 0; i < e->n; ++i, ++t)'):
 for cd in ('if (!((1 << id) & m))','if (!(m & (1 << id)))','if ((m & (1u << id)) == 0)'):
  for st in ('p->t = 25; p->n = 16; p->u.s.c = 0; p->u.s.d = 0; p->u.i.e = id + 9; *(vf*)(p + 1) = *(vf*)v;','*(vf*)(p + 1) = *(vf*)v; p->u.i.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->n = 16; p->t = 25;'):
   P.append(SA+HV+X3+'void f(C* c, void* o, u32 x, u32 m) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); Pk* p = (Pk*)fn_00c62684(c, e->n * 32); u32 k = 0; %s { u32 id = t->a; %s { k++; void* v = fn_00b5b3b0(o, t->b); %s p += 2; } } Bf* q = c->b; q->set = false; q->cur = q->last + k * 32; }'%(lp,cd,st))
 for st in ('p->t = 25; p->n = 16; p->u.s.c = 0; p->u.s.d = 0; p->u.i.e = id + 9; *(vf*)(p + 1) = *(vf*)v;','*(vf*)(p + 1) = *(vf*)v; p->u.i.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->n = 16; p->t = 25;'):
  for z in ('u32 z = e->n * 32;',):
   Q.append(SA+HV+X3+'void f(C* c, void* o, u32 x) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); %s if (!c->b->fit(z)) c->grow(); Pk* p = (Pk*)c->b->get(z); %s { u32 id = t->a; void* v = fn_00b5b3b0(o, t->b); %s p += 2; } Bf* q = c->b; q->set = false; q->cur = q->last + z; }'%(z,lp,st))
C('00b02894','P1CPvjj',*P); C('00b06cfc','P1CPvj',*Q)
if __name__=='__main__': main()
