from hv1 import *; import itertools
s=open(S+'/hp/jv9.cpp').read(); init('00d8b37c',s)
i=s.index('tr2(z, t, &m_32, 2);')+len('tr2(z, t, &m_32, 2);'); e=s.index('// as')
O='((Ab2*)o)->m'
A=['hkV &v = (&%s)[1]; '%O]
B=['mi(%s, z[0], z[1]); const V4 b = vec_max(z[0].q, z[1].q); %s.q = vec_sub(%s.q, k); v.q = vec_add(b, k);'%(O,O,O),
'%s.q = vec_sub(vec_min(z[0].q, z[1].q), k); ma(v, z[0], z[1]); v.q = vec_add(v.q, k);'%O,
'%s.q = vec_sub(vec_min(z[0].q, z[1].q), k); v.q = vec_add(vec_max(z[0].q, z[1].q), k);'%O,
'mi(%s, z[0], z[1]); %s.q = vec_sub(%s.q, k); ma(v, z[0], z[1]); v.q = vec_add(v.q, k);'%(O,O,O),
'mi(%s, z[0], z[1]); %s.q = vec_sub(%s.q, k); v.q = vec_add(vec_max(z[0].q, z[1].q), k);'%(O,O,O),
'mi(%s, z[0], z[1]); ma(v, z[0], z[1]); { hkV kk; kk.q = k; %s.q = vec_sub(%s.q, kk.q); v.q = vec_add(v.q, kk.q); }'%(O,O,O),
'hkV c, d; mi(c, z[0], z[1]); ma(d, z[0], z[1]); %s.q = vec_sub(c.q, k); v.q = vec_add(d.q, k);'%O,
'hkV c, d; mi(c, z[0], z[1]); ma(d, z[0], z[1]); %s = c; v = d; %s.q = vec_sub(c.q, k); v.q = vec_add(d.q, k);'%(O,O),
'hkV c, d; mi(c, z[0], z[1]); %s = c; ma(d, z[0], z[1]); v = d; %s.q = vec_sub(c.q, k); v.q = vec_add(d.q, k);'%(O,O),
'hkV c, d; mi(c, z[0], z[1]); %s = c; ma(d, z[0], z[1]); %s.q = vec_sub(c.q, k); v.q = vec_add(d.q, k);'%(O,O),
'hkV c, d; mi(c, z[0], z[1]); %s = c; ma(d, z[0], z[1]); c.q = vec_sub(c.q, k); %s = c; v.q = vec_add(d.q, k); v = v;'%(O,O),
'hkV d; mi(%s, z[0], z[1]); ma(d, z[0], z[1]); %s.q = vec_sub(%s.q, k); v.q = vec_add(d.q, k);'%(O,O,O),
'hkV c; const hkV y = z[0]; mi(%s, z[0], z[1]); ma(c, y, z[1]); v = c; %s.q = vec_sub(%s.q, k); v.q = vec_add(v.q, k);'%(O,O,O),
'mi(%s, z[0], z[1]); ma(v, z[0], z[1]); const V4 a = vec_sub(%s.q, k), b = vec_add(v.q, k); %s.q = a; v.q = b;'%(O,O,O),
'mi(%s, z[0], z[1]); ma(v, z[0], z[1]); hkV c = %s, d = v; c.q = vec_sub(c.q, k); d.q = vec_add(d.q, k); %s = c; v = d;'%(O,O,O)]
A+=['hkV &v = (&%s)[1]; v = z[0]; '%O,'']
J=[]
for (a,x),(b,y) in itertools.product(enumerate(A),enumerate(B)):
  if x=='': y=y.replace(' v.q',' o[1].q').replace('(v,','(o[1],').replace(' v =',' o[1] =').replace('(v.q','(o[1].q').replace('= v;','= o[1];').replace(', d = v;',', d = o[1];')
  J.append((s[:i]+' '+x+y+' }\n'+s[e:],(a,b)))
R=ev(J,out='hp/jw1',top=9); j=min(range(len(R)),key=lambda k:R[k][1]); print(R[j]); open(S+'/hp/jw1.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=60)
