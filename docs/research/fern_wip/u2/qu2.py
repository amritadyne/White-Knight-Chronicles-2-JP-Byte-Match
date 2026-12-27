exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
AV='#include <altivec.h>\ntypedef vector float V4;\n'
O=[]
for se in ('vec_st(v, 80, (V4*)((char*)this + i * 16));','vec_st(v, 80, (V4*)this + i);','vec_st(v, 80, (float*)((V4*)this + i));','vec_st(v, i * 16 + 80, (V4*)this);'):
 for ge in ('vec_ld(0, (V4*)((char*)p + i * 16))','vec_ld(0, (V4*)((u32)p + i * 16))','vec_ld(0, (V4*)(i * 16 + (u32)p))','p[i]','vec_ld(0, &p[i])'):
  h=AV+'struct Kc { u16 z[3]; u16 m_6; u32 m_8; }; struct Kv { u32 m_0; const V4* m_4; }; struct Sv { char z[80]; V4 v[128]; void set(u32 i, V4 v) { %s } }; struct Dx { char z[640]; Sv s; };\n'%se
  for ty in ('u32','int'):
   for g in ('k->m_8 + n > 127','k->m_8 + n >= 128','b + n > 127'):
    for lp in ('for (T i = 0; i < n; i++) d->s.set(b + i, W);','for (T i = 0; i < n; i++) d->s.set(i + b, W);','for (T i = 0; i < n; i++) d->s.set(k->m_8 + i, W);'):
     pre='T n = k->m_6 >> 4; u32 b = k->m_8; '
     O.append((h,pre.replace('T ',ty+' ')+'if (%s) return; const V4* p = c->m_4; '%(g if ty=='u32' else g.replace(' n',' (u32)n'))+lp.replace('T ',ty+' ').replace('W',ge)))
A('00b41b28','Dx* d, const Kc* k, const Kv* c','P2DxPK2KcPK2Kv',O,'void',900)
