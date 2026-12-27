exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
AV='#include <altivec.h>\ntypedef vector float V4;\n'
O=[]
h=AV+'struct Kc { u16 z[3]; u16 m_6; u32 m_8; }; struct Kv { u32 m_0; const V4* m_4; }; struct Sv { char z[80]; V4 v[128]; }; struct Dx { char z[640]; Sv s; };\n'
for a,l in itertools.product(('u32 n = k->m_6 >> 4;','int n = k->m_6 >> 4;'),('for (u32 i = 0; i < n; i++) W;','for (int i = 0; i < n; i++) W;','if (n) { u32 i = 0; do { W; i++; } while (i < n); }')):
 for w in ('d->s.v[k->m_8 + i] = c->m_4[i]','vec_st(vec_ld(0, (V4*)&c->m_4[i]), 80, (V4*)((char*)&d->s + (b + i) * 16))','d->s.v[b + i] = p[i]','vec_st(p[i], 0, &d->s.v[b + i])','vec_st(p[i], 80, (V4*)&d->s + (b + i))'):
  if n if 0 else False: pass
  b=a+' u32 b = k->m_8; const V4* p = c->m_4; if (b + n > 127) return; '+l.replace('W',w)
  if 'int n' in a: b=b.replace('u32 i','int i').replace('b + n > 127','b + (u32)n > 127')
  O.append((h,b)); O.append((h,b.replace('if (b + n > 127) return; ','if (b + n < 128) { ')+(' }' if 'if (b + n > 127) return; ' in b else '')))
A('00b41b28','Dx* d, const Kc* k, const Kv* c','P2DxPK2KcPK2Kv',O,'void',900)
O=[]
h=AV+'''struct C4 { u8 a, b, c, d; }; struct M16 { C4 v[4]; }; struct Lk { u16 a, b; };
struct Ee { char z[12]; u16 m_12; u32 m_16; };
struct Tt { char z[16]; u32 m_16; char y[32]; u32 m_52; u16 m_56, m_58; char x[56]; u32 m_116; u16 m_120, m_122; };
static inline V4 sp(float f) { return SP; }
'''
for sp in ('vec_splat(vec_lvlx(0, &f), 0)','vec_splat(__extension__ (V4)__builtin_altivec_lvlx(0, &f), 0)'):
 for e in ('(Ee*)((char*)t + (i * t->m_58 + t->m_52) + t->m_16)','(Ee*)((u32)t + (i * t->m_58 + t->m_52) + t->m_16)'):
  for l in ('Lk* l = (Lk*)(t->m_16 + ((char*)t + e->m_16));','Lk* l = (Lk*)((char*)t + e->m_16 + t->m_16);'):
   for q in ('(const M16*)(t->m_16 + ((char*)t + (l[k].b * t->m_122 + t->m_116)))','(const M16*)((char*)t + (l[k].b * t->m_122 + t->m_116) + t->m_16)'):
    for lp in ('for (u32 k = 0; k < e->m_12; k++) if (l[k].a == 0) { *(M16*)o = *%s; return; } *o = sp(0.0f);','for (u32 k = 0; k < e->m_12; k++) if (l[k].a == 0) { *(M16*)o = *%s; return; } const float z = 0.0f; *o = sp(z);'):
     O.append((h.replace('SP;',sp+';'),'const Ee* e = %s; %s %s'%(e,l,lp%q)))
A('00b5b7a0','Tt* t, u32 i, V4* o','P2TtjPU8__vectorf',O,'void',900)
