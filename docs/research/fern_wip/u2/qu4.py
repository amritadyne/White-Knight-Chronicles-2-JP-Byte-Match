exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
AV='#include <altivec.h>\ntypedef vector float V4;\n'
O=[]
h=AV+'struct Kc { u16 z[3]; u16 m_6; u32 m_8; }; struct Kv { u32 m_0; const V4* m_4; }; struct Sv { V4 a[133]; }; struct Dx { char z[640]; Sv s; };\n'
for ge in ('p[i]','vec_ld(0, (V4*)((u32)p + i * 16))','vec_ld(0, (V4*)(i * 16 + (u32)p))','*(V4*)(i * 16 + (u32)p)','vec_ld(0, &p[i])','vec_ld(i * 16, p)','vec_ld(0, (V4*)o)'):
 for ad in ('&d->s.a[b + i]','&d->s.a[i + b]'):
  for of in ('80, ','80, (float*)'):
   for ty in ('u32','int'):
    for lp in ('for (T i = 0; i < n; i++) W;','if (n) { T i = 0; do { W; i++; } while (i < n); }'):
     W='vec_st(%s, %s%s)'%(ge,of,ad)
     if ge.endswith('*)o)'): lp=lp.replace('W;','{ W; o += 16; }').replace('for (T','u32 o = (u32)p; for (T').replace('if (n) { T','u32 o = (u32)p; if (n) { T')
     O.append((h,('T n = k->m_6 >> 4; u32 b = k->m_8; const V4* p = c->m_4; if (b + (u32)n > 127) return; '+lp).replace('W',W).replace('T ',ty+' ')))
     if 'o +=' in lp: O.append((h,('T n = k->m_6 >> 4; u32 b = k->m_8; const V4* p = c->m_4; if (b + (u32)n > 127) return; '+lp).replace('W',W).replace('T ',ty+' ').replace('u32 o = (u32)p','u32 o = 0').replace('(V4*)o','(V4*)((u32)p + o)')))
A('00b41b28','Dx* d, const Kc* k, const Kv* c','P2DxPK2KcPK2Kv',O,'void',900)
O=[]
s0=open(S+'/keep/hj_00b5b7a0.cpp').read()
h=AV+'''#include "wkc2_ppu.h"
struct C4 { u8 a, b, c, d; }; struct M16 { C4 v[4]; }; struct Lk { u16 a, b; };
struct Ee { char z[12]; u16 m_12; u32 m_16; };
struct Tt { char z[16]; u32 m_16; char y[32]; u32 m_52; u16 m_56, m_58; char x[56]; u32 m_116; u16 m_120, m_122; };
'''
for e in ('(Ee*)((char*)t + (i * t->m_58 + t->m_52) + t->m_16)','(Ee*)((u32)t + (i * t->m_58 + t->m_52) + t->m_16)','(Ee*)((i * t->m_58 + t->m_52) + (u32)t + t->m_16)'):
 for l in ('Lk* l = (Lk*)(t->m_16 + ((char*)t + e->m_16));','Lk* l = (Lk*)((char*)t + e->m_16 + t->m_16);'):
  for q in ('(const M16*)(t->m_16 + ((char*)t + (L.b * t->m_122 + t->m_116)))','(const M16*)((char*)t + (L.b * t->m_122 + t->m_116) + t->m_16)'):
   for lp in ('for (u32 k = 0; k < e->m_12; k++) if (l[k].a == 0) { *(M16*)o = *%s; return; }'%q.replace('L','l[k]'),'for (u32 k = 0; k < e->m_12; k++, l++) if (l->a == 0) { *(M16*)o = *%s; return; }'%q.replace('L.','l->'),'const Lk* r = 0; for (u32 k = 0; k < e->m_12; k++, l++) if (l->a == 0) { r = l; break; } if (r) { *(M16*)o = *%s; return; }'%q.replace('L.','r->'),'u32 n = e->m_12; for (u32 k = 0; k < n; k++, l++) if (l->a == 0) { *(M16*)o = *%s; return; }'%q.replace('L.','l->')):
    O.append((h,'const Ee* e = %s; %s %s *o = vsplat(1.0f);'%(e,l,lp)))
A('00b5b7a0','Tt* t, u32 i, V4* o','P2TtjPU8__vectorf',O,'void',900)
