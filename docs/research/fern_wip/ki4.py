from hv1 import *; from cds import cds; import itertools
s=open(S+'/hp/ki3a.cpp').read(); init('00cc0ca4',s); i=s.index('{',s.index('int f_('))+1; e=s.index('}\n// as'); J=[]
s=s.replace('extern const U4 mk[];','extern const U4 mk[]; static const U4 ones = {0xffffffff,0xffffffff,0xffffffff,0xffffffff};')
i=s.index('{',s.index('int f_('))+1; e=s.index('}\n// as')
q0=s.index('inline bool eq3('); q1=s.index('\n',q0)
EQ=[s[q0:q1],s[q0:q1].replace('(U4)vec_splat_s32(-1)','ones'),
 'inline bool eq3(const W& b, float t) const { W d; d.q = vec_sub(q, b.q); d.q = vec_andc(d.q, (V4)sg); const V4 e = sp(t); U4 m = (U4)vec_cmpge(e, d.q); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };',
 'inline bool eq3(const W& b, float t) const { const V4 e = sp(t); W d; d.q = vec_sub(q, b.q); d.q = vec_andc(d.q, (V4)sg); U4 m = (U4)vec_cmpge(e, d.q); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };',
 'inline bool eq3(const W& b, float t) const { W d; d.sub(*this, b); W a; a.q = vec_andc(d.q, (V4)sg); U4 m = (U4)vec_cmpge(sp(t), a.q); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };',
 'inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_lt((I4)m, (I4)ZERO()); } };']
RT=['return m.col(0).eq3(r.col(0), t) && m.col(1).eq3(r.col(1), t) && m.col(2).eq3(r.col(2), t);','return m.a.eq3(r.a, t) && m.col(1).eq3(r.col(1), t) && m.col(2).eq3(r.col(2), t);','return m.col(0).eq3(r.a, t) && m.col(1).eq3(y, t) && m.col(2).eq3(z, t);']
Xa=['((UF&)r).f[%d]','((UF&)r.a).f[%d]','((UF&)x).f[%d]']; Xd=['','W& x = r.a; ','W& x = r.col(0); ','UF& x = (UF&)r; ']
for (a,q),(b,rt),(c,xa),(d,xd) in itertools.product(enumerate(EQ),enumerate(RT),enumerate(Xa),enumerate(Xd)):
  if c==2 and d==0: continue
  if c<2 and d: continue
  for ow in range(3):
    b_=''
    for x in 'x0=a0;y1=b1;z2=c2;Wx;Wy;Wz;x1=b0;y0=a1;x2=c0;z0=a2;y2=c1;z1=b2'.split(';'):
      L=lambda v,k: xa%k if v=='x' else '((const UF&)m).f[%d]'%k if v=='a' else '((UF&)%s).f[%d]'%(v,k)
      if x[0]=='W': b_+='((UF&)%s).i[3] = 0; '%x[1] if x[1]!='x' else xa.replace('.f[','.i[')%3+' = 0; '
      else: b_+='%s = %s; '%(L(x[0],int(x[1])),L(x[3],int(x[4])))
    dy=[ 'W& y = r.col(1); W& z = r.col(2); const W& b = m.b; const W& c = m.c; ','const W& b = m.b; W& y = r.col(1); const W& c = m.c; W& z = r.col(2); ','const W& b = m.b; const W& c = m.c; W& y = r.col(1); W& z = r.col(2); '][ow]
    if 'UF& x' in xd: b_=b_.replace('((UF&)x)','x')
    J.append((s[:q0]+q+s[q1:i]+' M3 r; '+xd+dy+b_+rt+s[e:],(a,b,c,d,ow)))
print(len(J)); ev(J,out='hp/ki4',top=8); raw(open(S+'/hp/ki4.cpp').read(),n=0,m=60)
