from hv1 import *; import itertools
s=open(S+'/hp/kb7_2.cpp').read(); init('00fe5938',s)
s=s.replace(' J* k = *o;','').replace('*o = k + 1;','J* k = *o; *o = k + 1;')
RT=s[s.index('static inline V4 rt('):]; RT=RT[:RT.index('\n')+1]
V=[('0',RT)]
V.append(('vl',RT.replace('t.a','vec_ld(0, (float*)&t)').replace('t.b','vec_ld(16, (float*)&t)').replace('t.c','vec_ld(32, (float*)&t)')))
V.append(('vlc',RT.replace('t.a','vec_ld(0, &t.a)').replace('t.b','vec_ld(0, &t.b)').replace('t.c','vec_ld(0, &t.c)')))
V.append(('ld',RT.replace('V4 r = ','const V4 A = t.a, B = t.b, C = t.c; V4 r = ').replace('t.a, ZERO','A, ZERO').replace('t.b, r','B, r').replace('t.c, r','C, r')))
V.append(('one',RT.replace('V4 r = vec_madd(x, t.a, ZERO()); r = vec_madd(y, t.b, r); return vec_madd(z, t.c, r);','return vec_madd(z, t.c, vec_madd(y, t.b, vec_madd(x, t.a, ZERO())));')))
V.append(('arr',RT.replace('t.a','(&t.a)[0]').replace('t.b','(&t.a)[1]').replace('t.c','(&t.a)[2]')))
V.append(('cp',RT.replace('{ const V4 x','{ const V4 x9 = v; const V4 x',1).replace('vec_splat(v','vec_splat(x9')))
V.append(('ord',RT.replace('const V4 x = vec_splat(v, 0), y = vec_splat(v, 1), z = vec_splat(v, 2); V4 r = vec_madd(x, t.a, ZERO());','V4 r = vec_madd(vec_splat(v, 0), t.a, ZERO()); const V4 y = vec_splat(v, 1), z = vec_splat(v, 2);')))
V.append(('ref',None))
J=[]
for n,r in V:
  if r is None:
    t=s.replace(RT,'static inline void rt(V4& o, const Rt& t, const V4& v) { const V4 x = vec_splat(v, 0), y = vec_splat(v, 1), z = vec_splat(v, 2); V4 r = vec_madd(x, t.a, ZERO()); r = vec_madd(y, t.b, r); o = vec_madd(z, t.c, r); }\n').replace('const V4 r0 = rt(a->m_80, n); j->m_0 = r0;','rt(j->m_0, a->m_80, n); const V4 r0 = j->m_0;').replace('const V4 r1 = rt(b->m_80, nn); j->m_16 = r1;','rt(j->m_16, b->m_80, nn); const V4 r1 = j->m_16;')
  else: t=s.replace(RT,r)
  for m,(o,x) in enumerate([('',''),('const V4 nn = vec_sub(ZERO(), n);','hkV nn_; nn_.q = vec_sub(ZERO(), n); const V4 nn = nn_.q;'),('const V4 n = i->m_0;','const V4& n = i->m_0;'),('const V4 r0 =','V4 r0 =')]):
    J.append((t.replace(o,x) if o else t,(n,m)))
ev(J,out='hp/kb9',top=12); raw(open(S+'/hp/kb9.cpp').read(),n=0,m=60)
