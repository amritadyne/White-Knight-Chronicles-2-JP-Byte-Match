exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
AV='#include <altivec.h>\ntypedef vector float V4;\n'
M='struct M44 { V4 a, b, c, d; %s };\n'
MC=['','M44& operator=(const M44& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; b = y; c = z; d = w; return *this; }','M44& operator=(const M44& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; }']
MC2=MC+['M44& operator=(const M44& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; d = w; a = x; b = y; c = z; return *this; }','M44& operator=(const M44& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; d = w; b = y; c = z; return *this; }','M44& operator=(const M44& o) { V4 w = o.d, x = o.a, y = o.b, z = o.c; d = w; a = x; b = y; c = z; return *this; }','M44(); M44(const M44& o) { a = o.a; b = o.b; c = o.c; d = o.d; }']
VEC='template <class T> struct Vc { u32 c, n; T* d; T* begin() { return d; } T* end() { return d + n; } u32 size() { return n; } T* end2() { return begin() + size(); } };\n'
VT=lambda n:' '.join('virtual void v%d();'%i for i in range(n))
HD=['','Vc<TT>& v = VV; ']
O=[]
for m in MC2:
 h=AV+M%m+VEC+'struct Bn { char z[32]; M44 m; }; struct En { Bn* p; u32 i; }; struct Tb { char z[20]; M44* m_20; }; struct Tt { u32 z[2]; Tb* m_8; u32 y; Vc<En> m_16; };\n'
 for pre,vv in (('','t->m_16'),('Vc<En>& v = t->m_16; ','v')):
  for en in ('end','end2'):
   for lp in ('En* e = V.begin(); En* n = V.%s(); for (; e != n; ++e) e->p->m = t->m_8->m_20[e->i];'%en,'En* e = V.begin(); En* n = V.%s(); M44* b = t->m_8->m_20; for (; e != n; ++e) e->p->m = b[e->i];'%en,'for (En* e = V.begin(), *n = V.%s(); e != n; ++e) e->p->m = t->m_8->m_20[e->i];'%en):
    O.append((h,pre+lp.replace('V.',vv+'.')))
A('00b661f8','Tt* t','P2Tt',O,'void',500)
O=[]
for m in MC2:
 h=AV+M%m+VEC+'struct Nn { %s virtual void upd(); }; struct Tt { char z[96]; M44 a, b; Vc<Nn*> v; };\n'%VT(8)
 for pre,vv in (('','t->v'),('Vc<Nn*>& v = t->v; ','v')):
  for en in ('end','end2'):
   for lp in ('Nn** e = V.begin(); Nn** n = V.%s(); while (e != n) (*e++)->upd();'%en,'Nn** e = V.begin(); Nn** n = V.%s(); for (; e != n; ++e) (*e)->upd();'%en):
    O.append((h,pre+'t->b = t->a; '+lp.replace('V.',vv+'.'))); O.append((h,'t->b = t->a; '+pre+lp.replace('V.',vv+'.')))
A('00b69ab8','Tt* t','P2Tt',O,'void',600)
O=[]
h='extern "C" int fn_00bc97a0(const char*, const char*);\n'+VEC+'struct Nn { %s virtual Nn* fd(const char* s); }; struct Tt : Nn { u32 z[2]; const char* m_12; char y[208]; Vc<Nn*> m_224; };\n'%VT(9)
EQ=['static inline bool eq(const char* a, const char* b) { if (!a) return !b; if (!b) return false; return fn_00bc97a0(a, b) == 0; }\n','static inline bool eq(const char* a, const char* b) { if (a) return b && fn_00bc97a0(a, b) == 0; return !b; }\n']
CD=['if (t->m_12 && s && fn_00bc97a0(t->m_12, s) == 0) return t; if (!t->m_12 && !s) return t;','if (t->m_12) { if (s && fn_00bc97a0(t->m_12, s) == 0) return t; } else if (!s) return t;','if (t->m_12 ? (s && fn_00bc97a0(t->m_12, s) == 0) : !s) return t;','if (eq(t->m_12, s)) return t;']
for e in EQ:
 for c in CD:
  for en in ('end','end2'):
   for pre,vv in (('','t->m_224'),('Vc<Nn*>& v = t->m_224; ','v')):
    for lp in ('Nn* r = 0; Nn** e = V.begin(); Nn** n = V.%s(); while (e != n) { r = (*e++)->fd(s); if (r) break; } return r;','Nn* r = 0; Nn** e = V.begin(); Nn** n = V.%s(); for (; e != n; ++e) { r = (*e)->fd(s); if (r) break; } return r;','Nn* r = 0; Nn** e = V.begin(); Nn** n = V.%s(); for (; e != n && !r; ++e) { r = (*e)->fd(s); } return r;','Nn** e = V.begin(); Nn** n = V.%s(); for (; e != n; ++e) { Nn* r = (*e)->fd(s); if (r) return r; } return 0;'):
     O.append((h+e,c+' '+pre+(lp%en).replace('V.',vv+'.')))
     if 'Nn* r = 0;' in lp: 
      cc=c.replace('return t;','r = t;'); 
      O.append((h+e,'Nn* r = 0; '+(cc.replace('r = t;','return t;'))+' '+pre+(lp%en).replace('V.',vv+'.').replace('Nn* r = 0; ','')))
A('00b69814','Tt* t, const char* s','P2TtPKc',O,'Nn*',900)
O=[]
for m in MC2:
 h=AV+M%m+'struct Sw { char z[2656]; u8 m_2656; char y[19]; u8 m_2676; char x[203]; M44 m; void mk() { m_2676 = 1; } void st(const M44& o) { m = o; m_2656 = 1; } }; struct Dx { char z[720]; Sw s; }; struct Kv { u32 m_0; const M44* m_4; };\n'
 for b in ('d->s.m = *k->m_4; d->s.m_2676 = 1; d->s.m_2656 = 1;','d->s.m = *k->m_4; d->s.m_2656 = 1; d->s.m_2676 = 1;','Sw* s = &d->s; s->m_2676 = 1; s->m = *k->m_4; s->m_2656 = 1;','Sw* s = &d->s; s->m = *k->m_4; s->m_2676 = 1; s->m_2656 = 1;','Sw* s = &d->s; s->mk(); s->st(*k->m_4);','d->s.mk(); d->s.st(*k->m_4);'): O.append((h,b))
A('00b426f8','Dx* d, void*, const Kv* k','P2DxPvPK2Kv',O,'void',500)
