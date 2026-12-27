exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
def sw(val,out,cs,df): return 'switch (%s) { %s default: %s = %d; }'%(val,' '.join('case %d: %s = %d; break;'%(a,out,b) for a,b in cs),out,df)
O=[]
for mt in ('volatile u32','volatile int','En','u32'):
 for rt in ('u32','int','u8','En','u64'):
  h='''enum En { E0, E1, E2, E3, E4, E5, E9 = 0x7fffffff };
struct De { u32 m_0, m_4; u32 m_8; u8 m_12; u32 m_16, m_20; u16 m_24, m_26; u8 m_28, m_29; u16 m_30, m_32; };
struct Sf { u32 m_0, m_4, m_8, m_12; %s m_16, m_20; int m_24; u32 m_28, m_32; u8 m_36, m_37; };
extern "C" int fn_00b7ff60(De*, u32);
static inline %s k1(%s v) { switch (v) { case 0: return (%s)0; case 1: return (%s)3; case 2: return (%s)4; default: return (%s)5; } }
static inline %s k2(%s v) { switch (v) { case 1: return (%s)4; case 2: return (%s)5; case 4: return (%s)2; default: return (%s)1; } }
static inline %s k3(%s v) { %s r = (%s)5; switch (v) { case 0: r = (%s)0; break; case 1: r = (%s)3; break; case 2: r = (%s)4; break; } return r; }
static inline %s k4(%s v) { %s r = (%s)1; switch (v) { case 1: r = (%s)4; break; case 2: r = (%s)5; break; case 4: r = (%s)2; break; } return r; }
'''
  mv=mt.replace('volatile ','')
  h=h%((mt,)+(rt,mv)+(rt,)*4+(rt,mv)+(rt,)*4+(rt,mv)+(rt,)*5+(rt,mv)+(rt,)*5)
  for a,b in (('k1','k2'),('k3','k4')):
   for o in ('d.m_29 = s->m_36; d.m_28 = s->m_37; d.m_16 = s->m_28; d.m_20 = s->m_32; d.m_12 = K; d.m_0 = L;','d.m_0 = L; d.m_12 = K; d.m_16 = s->m_28; d.m_20 = s->m_32; d.m_28 = s->m_37; d.m_29 = s->m_36;','d.m_12 = K; d.m_0 = L; d.m_16 = s->m_28; d.m_20 = s->m_32; d.m_28 = s->m_37; d.m_29 = s->m_36;'):
    O.append((h,'De d; %s d.m_24 = s->m_8; d.m_26 = s->m_12; fn_00b7ff60(&d, 0); s->m_0 = d.m_30; s->m_4 = d.m_32; switch (d.m_4) { case 1: s->m_24 = 1; break; case 2: s->m_24 = 2; break; }'%o.replace('K',a+'(s->m_16)').replace('L',b+'(s->m_20)')))
A('00b47e14','Sf* s','P2Sf',O,'void',900)
