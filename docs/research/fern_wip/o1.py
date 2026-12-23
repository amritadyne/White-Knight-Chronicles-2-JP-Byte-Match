import n9; from n9 import *
s0=dict(F['00b27f08'])['010a0']; F.clear()
i=s0.index('void f(Pl** h'); hd=s0[:i]; tail='\n// as ._Z1fPP2PlP2Ky 00b27f08\n'
P0=hd[hd.index('void put('):hd.index('fl[c] = k; }')+len('fl[c] = k; }')]
TR='__asm__ volatile ("tw 31,1,1");'
PU={'a':'void put(u16 k) { if (k != 0xffff) { if (c) { c--; fl[c] = k; } else %s } }','b':'void put(u16 k) { if (k == 0xffff) return; if (c) { c--; fl[c] = k; return; } %s }','c':'void put(u16 k) { if (k == 0xffff) return; if (__builtin_expect(c == 0, 1)) { %s return; } c--; fl[c] = k; }',
'd':'void put(u16 k) { if (k != 0xffff) { if (c == 0) { %s } else { c--; fl[c] = k; } } }','e':'void put(u16 k) { if (k == 0xffff) return; if (c > 0) { fl[--c] = k; } else { %s } }'}
FT={'0':'void f(Pl** h, Ky* k) { Pl* p = *h; Nd* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i]; TAIL',
'4':'static inline Nd* at(Pl* p, const Ky& k) { Nd* r = 0; if (k.i <= 127) r = &p->e[k.i]; return r; }\nvoid f(Pl** h, Ky* k) { Pl* p = *h; Nd* r = at(p, *k); TAIL',
'5':'static inline Nd* at(Pl* p, const Ky& k) { if (k.i <= 127) { Nd* r = &p->e[k.i]; if (r->g != k.g) TR return r; } if (((Nd*)0)->g != k.g) TR return 0; }\nvoid f(Pl** h, Ky* k) { Pl* p = *h; Nd* r = at(p, *k); TAIL2',
'6':'static inline Nd* at(Pl* p, Ky k) { Nd* r = 0; if (k.i <= 127) r = &p->e[k.i]; if (r->g != k.g) TR return r; }\nvoid f(Pl** h, Ky* k) { Pl* p = *h; Nd* r = at(p, *k); TAIL2',
'7':'static inline void rel(Pl* p, const Ky& k) { Nd* r = p->at2(k.i); if (r->g != k.g) TR TAIL2\nvoid f(Pl** h, Ky* k) { rel(*h, *k); }',
'8':'void f(Pl** h, Ky* k) { Nd* r = 0; Pl* p = *h; if (k->i <= 127) r = &p->e[k->i]; TAIL','9':'void f(Pl** h, Ky* k) { Nd* r = 0; if (k->i <= 127) r = &(*h)->e[k->i]; Pl* p = *h; TAIL'}
T2='if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } r->rs(); p->put(KI); }'
TL='if (r->g != k->g) TR '+T2
for u in PU:
  for f in FT:
    for ki in ('k->i','i'):
     for x in ('','I'):
      if ki=='i' and f!='0': continue
      kk='k.i' if f=='7' and ki=='k->i' else ki
      t=hd.replace(P0,PU[u]%TR)+FT[f].replace('TAIL2',T2.replace('KI',kk)).replace('TAIL',TL.replace('KI',kk)).replace('TR ',TR+' ')
      if x: t=t.replace('u16 fl[128]; u8 z;','u16 fl[128]; u8 z; Nd* at2(int i) { if (i > 127) return 0; return &e[i]; }')
      else: t=t.replace('u16 fl[128]; u8 z;','u16 fl[128]; u8 z; Nd* at2(u16 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; }')
      F.setdefault('00b27f08',[]).append((u+f+ki[0]+x,t+tail))
if __name__=='__main__': main()
