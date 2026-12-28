from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo3_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as'); J=[]
A=['union { V4 v; float r[4]; int i[4]; } t;','o(21);','o(id);','t.r[0] = w;','t.r[3] = 0.0f;','t.r[1] = 0.0f;','t.r[2] = 0.0f;','const int ix = m_s->m_16.n;','t.r[3] = 0.0f;','m_s->m_16.pb(Hv(t.v));','Sc* const s = m_s;','s->m_4 += 64;','s->m_8 += 1;','s->m_12 += 2;']
X=['t.r[1] = 0.0f;','t.r[0] = 0.0f;','t.r[0] = w;','t.r[3] = w;','t.r[3] = 0.0f;','s->m_8 = 0;','m_s->a0;','t.i[0] = id;','t.i[1] = id;','if (id) {}','s->m_4 = ix;','s->m_12 = 1;','{ const u8 z = id; t.i[2] = z; }','{ const int z = id + 1; t.i[2] = z; }','t.i[2] = 1;','t.i[2] = 7;','{ V4 l = t.v; l = vec_add(l, l); }','static_cast<void>(ix);']
for x in X:
  for p in range(1,len(A)+1):
    if 's->' in x and 'm_s' not in x and p<11: continue
    if 'ix' in x and p<8: continue
    q=A[:]; q.insert(p,x); J.append((q,(x,p)))
for a in range(3,9):
  for b in range(3,9):
    q=A[:]; q.insert(b,q.pop(a)); 
    for x in ('t.i[1] = id;','t.r[1] = 0.0f;'):
      for p in range(1,9): r=q[:]; r.insert(p,x); J.append((r,(a,b,x,p)))
J=[(s[:i]+'int CK::f(u8 id, float w) { '+' '.join(q)+' return ix; }\n'+s[e:],n) for q,n in J]
print(len(J)); R=ev(J,out='hp/jo7',top=1); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:12])
j=[x[1] for x in J].index(o[0][2]); open(S+'/hp/jo7.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=40)
