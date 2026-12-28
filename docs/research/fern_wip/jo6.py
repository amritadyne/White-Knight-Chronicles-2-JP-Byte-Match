from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo3_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as'); J=[]
L={'x':'t.r[0] = w;','y':'t.r[1] = 0.0f;','z':'t.r[2] = 0.0f;','w':'t.r[3] = 0.0f;','i':'const int ix = m_s->m_16.n;'}
D={'I3':'t.i[3] = ix;','I2':'t.i[2] = ix;','I1':'t.i[1] = ix;','I0':'t.i[0] = ix;','J3':'t.i[3] = id;','J1':'t.i[1] = id;','J2':'t.i[2] = id;','J0':'t.i[0] = id;','K3':'t.i[3] = (int)this;'}
for base in ('wxyziw','xwyziw','yzwxiw','xyziw','xyzwi'):
  for pre,post in (('',''),('t.r[1] = 0.0f; ','')):
    for d,v in D.items():
      for p in range(len(base)+1):
        if d[0]=='I' and p<=base.index('i'): continue
        q=[L[c] for c in base]; q.insert(p,v); J.append((s[:i]+'int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; int i[4]; } t; '+pre+' '.join(q)+' m_s->m_16.pb(Hv(t.v)); st(64, 1, 2); return ix; }\n'+s[e:],(base,d,p,len(pre))))
  for o in ('o(21); o(id); o2(id);','o(21); if (id) {} o(id);'): pass
R=ev(J,out='hp/jo6',top=1); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:12])
