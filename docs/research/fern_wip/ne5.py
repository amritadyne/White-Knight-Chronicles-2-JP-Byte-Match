import sys,os,itertools
import ne1; from ne1 import *
import nb7
F.clear()
from mam import main
P=[]
CT='struct Ct { u32 beg, end, cur; virtual bool grow(u32 n); };\n'
W=['static inline u32 sw(u32 v) { return (v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16); }\n','static inline u32 sw(u32 v) { return (v & 0xff00ff00) | ((v & 0xff) << 16) | ((v >> 16) & 0xff); }\n']
for sw in W:
 for gt in ('struct G5 { u32 z[5]; Ct* c; }; struct G9 { u32 z[23]; G5* p; }; extern G9* g __asm__("lbl_G");\n',):
  for ff in ('inline void rel(u32 o, u32 v) { if (cur + 16 > end) { if (!grow(4)) return; } u32* p = (u32*)cur; p[1] = (o << 4) & 0xff0; p[0] = 0x41d6c; cur = (u32)(p + 2); u32* q = (u32*)cur; q[1] = sw(v); q[0] = 0x41d70; cur = (u32)(q + 2); }',
   'inline void rel(u32 o, u32 v) { if (cur + 16 > end && !grow(4)) return; u32* p = (u32*)cur; p[0] = 0x41d6c; p[1] = (o << 4) & 0xff0; p += 2; p[0] = 0x41d70; p[1] = sw(v); p += 2; cur = (u32)p; }',
   'inline void rel(u32 o, u32 v) { if (cur + 16 > end && !grow(4)) return; u32* p = (u32*)cur; p[0] = 0x41d6c; p[1] = (o << 4) & 0xff0; cur = (u32)(p + 2); p = (u32*)cur; p[0] = 0x41d70; p[1] = sw(v); cur = (u32)(p + 2); }',
   'inline void rel(u32 o, u32 v) { if (cur + 16 > end && !grow(4)) return; u32 a = (o & 0xff) << 4; u32* p = (u32*)cur; p[0] = 0x41d6c; p[1] = a; p += 2; v = sw(v); p[0] = 0x41d70; p[1] = v; p += 2; cur = (u32)p; }'):
   for bd in ('h->w16++; g->p->c->rel(h->w20, h->w16);','u32 v = ++h->w16; g->p->c->rel(h->w20, v);','u32 v = h->w16 + 1; h->w16 = v; Ct* c = g->p->c; c->rel(h->w20, v);','G5* q = g->p; u32 v = ++h->w16; q->c->rel(h->w20, v);'):
    P.append(SA+sw+CT.replace('u32 n); };','u32 n); %s };'%ff)+gt+'struct Hp { u32 z[4]; u32 w16, w20; };\nvoid f(Hp* h) { %s }'%bd)
C('00b898f4','P2Hp',*P)
if __name__=='__main__': main()
