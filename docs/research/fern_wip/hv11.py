from hv10 import *
OLD=tb[tb.index('  Aa a; { union'):tb.index('  for (int i = 0; i < m_68.size(); i++) { Aa b;')]
Z='const V4 z = {0,0,0,0}; '+tb[tb.index('const V4 su'):tb.index(' }\n// as')]
sp='static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }\nstruct CL'
base=rp(('extern const V4 g_h;','extern V4 g_h;'),('struct CL',sp))(tb)
I={'0':OLD,
 '1':'  V4 mi, ma; { union { V4 q; float f[4]; } u; union { V4 q; float f[4]; } v; u.f[0] = 3.40282e+38f; v.f[0] = -3.40282e+38f; mi = vec_splat(u.q, 0); ma = vec_splat(v.q, 0); }\n',
 '2':'  V4 mi = spl(3.40282e+38f), ma = spl(-3.40282e+38f);\n',
 '3':'  union { V4 q; float f[4]; } u, v; u.f[0] = 3.40282e+38f; v.f[0] = -3.40282e+38f; V4 mi = vec_splat(u.q, 0), ma = vec_splat(v.q, 0);\n',
 '4':'  union { V4 q; float f[4]; } u; u.f[0] = 3.40282e+38f; V4 mi = vec_splat(u.q, 0); union { V4 q; float f[4]; } v; v.f[0] = -3.40282e+38f; V4 ma = vec_splat(v.q, 0);\n',
 '5':'  Aa a; { union { V4 q; float f[4]; } u, v; u.f[0] = 3.40282e+38f; v.f[0] = -3.40282e+38f; a.a.q = vec_splat(u.q, 0); a.b.q = vec_splat(v.q, 0); }\n'}
E={'0':Z,'1':'const V4 z = {0,0,0,0}; const V4 su = vec_add(mi, ma); const V4 di = vec_sub(ma, mi); m_48.q = vec_madd(su, g_h, z); m_32.q = vec_madd(di, g_h, z);',
 '2':'hkV su, di; su.q = vec_add(mi, ma); di.q = vec_sub(ma, mi); ml(m_48, g_h, su.q); ml(m_32, g_h, di.q);','3':'hkV su, di; su.q = vec_add(mi, ma); di.q = vec_sub(ma, mi); ml(m_48, su.q, g_h); ml(m_32, di.q, g_h);'}
P_={'0':[],'1':[('m_68[i] = p[i]; p[i]->addr();','const Cv* c = p[i]; m_68[i] = c; c->addr();')],'2':[('m_68[i] = p[i]; p[i]->addr();','m_68[i] = p[i]; m_68[i]->addr();')]}
fn=('struct CL','static inline void ml(hkV& d, V4 a, V4 b) { const V4 z = {0,0,0,0}; d.q = vec_madd(a, b, z); }\nstruct CL')
V=[]
for i,x in I.items():
  for e,y in E.items():
    for p,z in P_.items():
      ps=[fn,(OLD,x),(Z,y)]+z
      if i=='5': ps+=[('mi = vec_min(mi, b.a.q); ma = vec_max(ma, b.b.q);','a.a.q = vec_min(a.a.q, b.a.q); a.b.q = vec_max(a.b.q, b.b.q);'),(y,y.replace('mi, ma','a.a.q, a.b.q').replace('ma, mi','a.b.q, a.a.q'))]
      V.append((i+e+p,*ps))
if __name__=='__main__': go('00de6108',base,V,m=70)
