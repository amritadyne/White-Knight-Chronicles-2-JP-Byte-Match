import m6; from m6 import *
F.clear()
src=open(os.environ['S']+'/m6.py').read()
H=src[src.index("H='''")+5:src.index("'''\nG=")].replace('extern Gs* gv_a;','extern Gs gv_a;')
G={'0':'gv_a.b -= n; gv_a.c--','1':'gv_a.c--; gv_a.b -= n'}
C={'0':'for (u32 i = 0; i < a.n; i++) a.d[i].~El(); a.n = 0;','1':'a.cl();'}
P='void put(u16 k) { if (k == 0xffff) return; if (c == 0) __asm__ volatile ("tw 31,1,1"); PT }'
PT=['c--; fl[c] = k;','fl[--c] = k;','int q = c - 1; c = q; fl[q] = k;']
RS={'a':'void rs() { st = 0; g = 0; id = -1; if (p) { fr(p, n); p = 0; } CLR }','b':'void rs() { st = 0; id = -1; g = 0; if (p) { fr(p, n); p = 0; } CLR }'}
FT={'0':'void f(Pl** h, Ky* k) { Pl* p = *h; Nd* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i]; TAIL','1':'void f(Pl** h, Ky* k) { u16 i = k->i; Pl* p = *h; Nd* r = 0; if (i <= 127) r = &p->e[i]; TAIL',
'2':'static inline Nd* at(Pl* p, u16 i) { if (i > 127) return 0; return &p->e[i]; }\nvoid f(Pl** h, Ky* k) { Pl* p = *h; u16 i = k->i; Nd* r = at(p, i); TAIL',
'3':'static inline Nd* at(Pl* p, u16 i) { Nd* r = 0; if (i <= 127) r = &p->e[i]; return r; }\nstatic inline void rel(Pl* p, Ky* k) { u16 i = k->i; Nd* r = at(p, i); TAIL\nvoid f(Pl** h, Ky* k) { rel(*h, k); }'}
TL='if (r->g != k->g) __asm__ volatile ("tw 31,1,1"); if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } r->rs(); p->put(i); }'
pf=PF.replace('T& operator[](int i) { return d[i]; } };','void cl() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); n = 0; } } T& operator[](int i) { return d[i]; } };',1)
for g in G:
 for c in C:
  for t in (0,1,2):
   for r in RS:
    for f in FT:
     F.setdefault('00b27f08',[]).append((g+c+str(t)+r+f,W+pf+H.replace('GG',G[g]).replace('NDM',RS[r].replace('CLR',C[c])).replace('PLM',P.replace('PT',PT[t]))+FT[f].replace('TAIL',TL)+'\n// as ._Z1fPP2PlP2Ky 00b27f08\n'))
if __name__=='__main__': main()
