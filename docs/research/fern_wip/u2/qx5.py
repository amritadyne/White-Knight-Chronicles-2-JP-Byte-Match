exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h0='struct Tm { char z[16]; u32 m_16; char y[20]; u32 m_40; u32 m_44; };\n'
for ei in ('static inline char* el(const Tm* t, u32 i) { return (char*)t + i + t->m_16; }\n','static inline u32 el(const Tm* t, u32 i) { return (u32)t + i + t->m_16; }\n','static inline char* el(const Tm* t, u32 i) { char* c = (char*)t + i; return c + t->m_16; }\n'):
 for p in ('int* p = (int*)el(t, t->m_44);',):
  for lp in ('u32 i = 0; for (; i < t->m_40; i++) if (p[i] == id) break; return i;','u32 i; for (i = 0; i < t->m_40; i++, p++) if (*p == id) break; return i;','u32 i; for (i = 0; i < t->m_40; i++) { if (p[i] == id) return i; } return i;','for (u32 i = 0; i < t->m_40; i++, p++) if (*p == id) return i; return 0;','u32 n = t->m_40; u32 i; for (i = 0; i != n; i++, p++) if (*p == id) break; return i;','u32 n = t->m_40; u32 i; for (i = 0; i != n; ++i, ++p) { if (*p == id) return i; } return i;','int* e = p + t->m_40; u32 i = 0; for (; p != e; ++i, ++p) if (*p == id) break; return i;','u32 n = t->m_40; u32 i; for (i = 0; i < n && *p != id; i++, p++) ; return i;','u32 n = t->m_40; u32 i = 0; if (n) { do { if (*p == id) break; p++; i++; } while (i != n); } return i;'):
   O.append((h0+ei,p+' '+lp)); 
   if 'u32 n' in lp: O.append((h0+ei,lp.split(';')[0]+'; '+p+lp.split(';',1)[1]))
A('00b63984','Tm* t, int id','P2Tmi',O,'u32',500)
O=[]
CS='switch (k) { case 1: m_16 = 1; break; case 2: m_16 = 2; break; case 3: m_16 = 3; break; case 4: m_16 = 4; break; case 5: m_16 = 5; break; case 7: m_16 = 7; break; default: m_16 = 6; break; }'
CS2='switch (k) { case 0: m_16 = 6; break; case 1: m_16 = 1; break; case 2: m_16 = 2; break; case 3: m_16 = 3; break; case 4: m_16 = 4; break; case 5: m_16 = 5; break; case 6: m_16 = 6; break; case 7: m_16 = 7; break; default: m_16 = 6; break; }'
FN='static inline u32 mk(u32 k) { %s }\n'%CS2.replace('m_16 =','return').replace(' break;','')
import bat
SRC=[]
for cs in (CS,CS2,'m_16 = mk(k);'):
 for a,b in (('a','b'),):
  for ns in ('extern void* VT01367238[]; extern void* VT013672b0[]; extern void* VT01367268[];',):
   for dt in ('','virtual ~Ref();'):
    SRC.append('#include "wkc2.h"\n'+FN+'struct Ref { virtual void v(); u32 m_4; Ref(); };\nstruct A1 { char z[8]; A1() __asm__("._ZN10T_00b2dde8C2Ev"); };\nextern "C" void fn_00b2dde8(void*); extern void* VT01367238[]; extern void* VT013672b0[]; extern void* VT01367268[];\nstruct Ba { void** vt; u32 m_4; u32 m_8, m_12; inline Ba(u32 x) { fn_00b2dde8(this); vt = VT01367238; m_12 = x; } };\nstruct Bb : Ba { inline Bb(u32 x, u32 y) : Ba(x) { vt = VT013672b0; m_8 = y; } };\nstruct Bc : Bb { u32 m_16; Bc(u32 k, u32 x, u32 y); };\nBc::Bc(u32 k, u32 x, u32 y) : Bb(x, y) { vt = VT01367268; %s }\n// as ._ZN2BcC1Ejjj %s\n'%(cs,'%s'))
for ad in ('00b4aecc','00b4b034'):
 V=[s%ad for s in SRC]; r,D=bat.score(ad,V,fl=['-O2']); k=r.index(min(r)); print(ad,r); bat.show(ad,D[k],600) if r[k] and k in D else 0
 open(S+('/gm/u2_%s.cpp' if not r[k] else '/keep/hj_%s.cpp')%ad,'w').write(V[k])
