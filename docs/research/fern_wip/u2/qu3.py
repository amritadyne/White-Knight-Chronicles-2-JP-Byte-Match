exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
AV='#include <altivec.h>\ntypedef vector float V4;\n'
O=[]
for se in ('vec_st(v, 80, (V4*)((char*)this + i * 16));','vec_st(v, 80, (V4*)this + i);','vec_st(v, 80, (V4*)(i * 16 + (u32)this));','m_80[i] = v;'):
 for ge in ('vec_ld(0, (V4*)((char*)p + i * 16))','vec_ld(0, (V4*)(i * 16 + (u32)p))','p[i]','c->m_4[i]','c->at(i)','vec_ld(0, c->m_4 + i)'):
  h=AV+'struct Kc { u16 z[3]; u16 m_6; u32 m_8; }; struct Kv { u32 m_0; const V4* m_4; const V4& at(u32 i) const { return m_4[i]; } }; struct Sv { char z[80]; V4 m_80[128]; void set(u32 i, V4 v) { %s } void sr(u32 i, const V4& v) { %s } }; struct Dx { char z[640]; Sv s; };\n'%(se,se)
  for lp in ('if (n) { u32 i = 0; do { d->s.set(b + i, W); i++; } while (i < n); }','if (n) { u32 i = 0; do { d->s.set(b + i, W); i++; } while (i != n); }','u32 i = 0; if (n) do { d->s.set(b + i, W); } while (++i < n);','for (u32 i = 0; i < n; ++i) d->s.sr(b + i, W);','if (n) { u32 i = 0; do { d->s.sr(b + i, W); i++; } while (i < n); }','for (u32 i = 0; i <= n - 1; i++) d->s.set(b + i, W);','if (n) for (u32 i = 0; i <= n - 1; i++) d->s.set(b + i, W);'):
   if 'sr(' in lp and 'vec_ld' in ge: continue
   O.append((h,'u32 n = k->m_6 >> 4; u32 b = k->m_8; if (b + n > 127) return; const V4* p = c->m_4; '+lp.replace('W',ge)))
A('00b41b28','Dx* d, const Kc* k, const Kv* c','P2DxPK2KcPK2Kv',O,'void',900)
