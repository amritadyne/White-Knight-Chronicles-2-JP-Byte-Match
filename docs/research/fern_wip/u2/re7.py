from rd8 import *
f=open('/home/user/land/src/game/o3_00b38a58.cpp').read(); H2=f[f.rindex('#include "wkc2.h"'):f.index('struct CA_00b38a58')].replace('00b38a58','00b38800')
A='00b38800'; V=[]
for ini in ('n = c; i = 0; p = b;','p = b; i = 0; n = c;'):
 for lp in ('for (u32 k = 0; k < c; k++) { b[k] = v; v += st; }','for (u32 k = 0; k < c; k++) { p[k] = v; v += st; }','for (u32 k = 0; k < c; k++, v += st) *b++ = v;','for (u32 k = 0; k < c; k++) b[k] = v + k * st;','for (u32 k = 0; k != c; k++) { *b = v; b++; v += st; }'):
  for tt in ('u32','int'):
   V.append(H2+'void f(Sp_00b38800* q, u32* b, u32 v, u32 st, TT c) { mi(&q->m); si(&q->s, c); q->'.replace('TT',tt)+ini.replace(' i =',' q->i =').replace(' p =',' q->p =').replace(' n =',' q->n =')+' '+lp.replace(' p[k]',' q->p[k]')+' }\n// as ._Z1fP11Sp_00b38800Pjjj%s 00b38800\n'%('j' if tt=='u32' else 'i'))
g3(A,V)
# 40ca8
A='00b40ca8'; V=[]
h='''#include "wkc2.h"
struct Cu { u32 z[2]; u32 m_8; }; struct Hd { u32 z[2]; u32 m_8; };
struct R4 { u16 x, y, w, h; };
static inline void cv(Cu* c, u16 x, u16 y, u16 w, u16 h) { u32* p = (u32*)c->m_8; c->m_8 += 12; ORD }
struct Sb { char z[2676]; u8 m_2676; char y[11]; R4 m_2688; void sv(Cu* c, u16 x, u16 y, u16 w, u16 h) { BODY } }; struct Dv { char z[68]; R4 m_68; char y[644]; Sb s; };
'''
for orr in ('p[0] = 0x808c0; p[1] = x | (w << 16); p[2] = y | (h << 16);','p[0] = 0x808c0; p[1] = (w << 16) | x; p[2] = (h << 16) | y;'):
 for bd in ('m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; cv(c, x, y, w, h); m_2676 = 1;','m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; m_2676 = 1; cv(c, x, y, w, h);','cv(c, x, y, w, h); m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; m_2676 = 1;','cv(c, x, y, w, h); m_2676 = 1; m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h;'):
  for m in ('d->s.sv(c, x, y, w, h); d->m_68.x = x; d->m_68.y = y; d->m_68.w = w; d->m_68.h = h;','d->m_68.x = x; d->m_68.y = y; d->m_68.w = w; d->m_68.h = h; d->s.sv(c, x, y, w, h);'):
   for cc in ('Cu* c = (Cu*)(q->m_8 + 8);',):
    V.append(h.replace('ORD',orr).replace('BODY',bd)+'void f(Dv* d, Hd* q, u16 x, u16 y, u16 w, u16 h) { '+cc+' '+m+' }\n// as ._Z1fP2DvP2Hdtttt 00b40ca8\n')
g3(A,V)
print('----')
A='00b38800'; V=[]
for lp in ('for (u32 k = 0; k < n; k++) { *d++ = v; v += s; }','for (u32 k = 0; k < n; k++) { *d = v; d++; v += s; }','for (u32 k = 0; k < n; k++) { d[k] = v; v += s; }','u32* e = d; u32 w = v; for (u32 k = 0; k < n; k++) { *e++ = w; w += s; }','u32 w = v; for (u32 k = 0; k < n; k++) { d[k] = w; w += s; }','while (n--) { *d++ = v; v += s; }'):
 for tt in ('u32','int'):
  for ini in ('q->n = c; q->i = 0; q->p = b;','q->p = b; q->i = 0; q->n = c;'):
   for sg in ('fl(b, v, st, c);','fl(q->p, v, st, c);','{ u32* d = b; u32 w = v; for (u32 k = 0; k < (u32)c; k++) { *d++ = w; w += st; } }'):
    for vt in ('u32','char*'):
     V.append(H2+'static inline void fl(u32* d, VT v, u32 s, u32 n) { '.replace('VT','u32')+lp+' }\nvoid f(Sp_00b38800* q, u32* b, u32 v, u32 st, TT c) { mi(&q->m); si(&q->s, c); '.replace('TT',tt)+ini+' '+sg+' }\n// as ._Z1fP11Sp_00b38800Pjjj%s 00b38800\n'%('j' if tt=='u32' else 'i'))
g3(A,V)
A='00b40ca8'; V=[]
h=h.replace('struct Cu { u32 z[2]; u32 m_8; }','struct Cu { u32 z[2]; u32* m_8; }').replace('u32* p = (u32*)c->m_8; c->m_8 += 12; ORD','ORD')
for orr in ('u32* p = c->m_8; p[0] = 0x808c0; p[1] = x | (w << 16); p[2] = y | (h << 16); c->m_8 = p + 3;','u32* p = c->m_8; p[2] = y | (h << 16); p[1] = x | (w << 16); p[0] = 0x808c0; c->m_8 = p + 3;','u32* p = c->m_8; p[0] = 0x808c0; p[1] = (w << 16) | x; p[2] = (h << 16) | y; c->m_8 += 3;','u32* p = c->m_8; u32 a = x | (w << 16), b = y | (h << 16); p[2] = b; p[1] = a; c->m_8 = p + 3; p[0] = 0x808c0;'):
 for bd in ('m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; cv(c, x, y, w, h); m_2676 = 1;','m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; m_2676 = 1; cv(c, x, y, w, h);','cv(c, x, y, w, h); m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; m_2676 = 1;','cv(c, x, y, w, h); m_2676 = 1; m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h;'):
  for m in ('d->s.sv(c, x, y, w, h); d->m_68.x = x; d->m_68.y = y; d->m_68.w = w; d->m_68.h = h;','d->m_68.x = x; d->m_68.y = y; d->m_68.w = w; d->m_68.h = h; d->s.sv(c, x, y, w, h);'):
   V.append(h.replace('ORD',orr).replace('BODY',bd)+'void f(Dv* d, Hd* q, u16 x, u16 y, u16 w, u16 h) { Cu* c = (Cu*)(q->m_8 + 8); '+m+' }\n// as ._Z1fP2DvP2Hdtttt 00b40ca8\n')
g3(A,V)
