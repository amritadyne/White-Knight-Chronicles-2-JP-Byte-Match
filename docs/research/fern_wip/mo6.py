import mo4; from mo4 import CO,M,TRAP,RT
from mab import *
F.clear()
from mam import main
fx=lambda s:s.replace('fn_01059248(int,','fn_01059248(u32,').replace('int x[2]; int q;','int x[2]; u32 q;').replace('int e, g; int st;','int e, g; int st; int w2[6]; u16 gen;')
CK=['if (t->n <= i) { %s }'%TRAP,'if (t->n > i) ; else { %s }'%TRAP,'if (!(t->n > i)) { %s }'%TRAP,'CK(i < t->n);','CK(t->n > i);']
REL=[fx(RT)+'static inline void CK(bool b) { if (!b) { %s } }\nstatic inline void rel(T* t, u32 i) { %s Sl* s = &t->s[i]; u16 m = 1 << i; if (s->b) { if (fn_01059248(t->q, &m, 1) != 0) { %s } s->b = 0; } }\n'%(TRAP,c,TRAP) for c in CK]
C('00b2ad24','P1T',*[r+'void f(T* t) { %s }'%b for r in REL for b in ('u32 w = t->wr; if (w != t->rd) { t->st = 0; return; } rel(t, w); t->wr = (t->wr + 1) % t->n; t->st = 0;','if (t->wr == t->rd) { rel(t, t->wr); t->wr = (t->wr + 1) % t->n; } t->st = 0;','u32 w = t->wr; if (w == t->rd) { rel(t, w); t->wr = (w + 1) % t->n; } t->st = 0;','u32 w = t->wr; if (w == t->rd) { rel(t, w); if (++w >= t->n) w = 0; t->wr = w; } t->st = 0;','int w = t->wr; if (w == (int)t->rd) { rel(t, w); t->wr = (t->wr + 1) % t->n; } t->st = 0;')])
P=[]
for r in REL[:2]+REL[3:4]:
 for g in ('u32 i = h >> 16; if (i >= n) { TT } if (t[i].gen == (u16)h) return i; return n;','u32 i = h >> 16; if (i >= n) { TT } u32 r = n; if (t[i].gen == (u16)h) r = i; return r;','u32 i = h >> 16; CK(i < n); return t[i].gen == (u16)h ? i : n;'):
  for o in ('if (k >= n) { TT } return t[k];','CK(k < n); return t[k];'):
   for b in ('u32 i = t->rd == 0 ? t->n - 1 : t->rd - 1; rel(t, i);','u32 i = (t->rd ? t->rd : t->n) - 1; rel(t, i);'):
    P.append(r+'struct Pl { u32 n; int y[2]; T* t; u32 fi(u32 h) { %s } T& at(u32 k) { %s } };\nvoid f(Pl* p, u32 h) { T* t = &p->at(p->fi(h)); %s }'%(g.replace('TT',TRAP),o.replace('TT',TRAP),b))
C('00b2aec8','P2Plj',*P)
if __name__=='__main__': main()
