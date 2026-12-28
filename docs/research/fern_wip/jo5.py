from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo3_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as'); J=[]
L={'x':'t.r[0] = w;','y':'t.r[1] = 0.0f;','z':'t.r[2] = 0.0f;','w':'t.r[3] = 0.0f;','i':'const int ix = m_s->m_16.n;','1':'t.r[3] = 1.0f;','2':'t.r[3] = w;','X':'t.r[0] = 0.0f;','Y':'t.r[1] = w;'}
W=set()
for ex in ('w','1','2','X','Y','y','z',''):
  for p in set(itertools.permutations('xyzwi'+ex)): 
    if ex in('1','2') and p.index(ex)>p.index('w'): continue
    if ex=='X' and p.index('X')>p.index('x'): continue
    if ex=='Y' and p.index('Y')>p.index('y'): continue
    W.add(''.join(p))
for p in sorted(W): J.append((s[:i]+'int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; } t; '+' '.join(L[c] for c in p)+' m_s->m_16.pb(Hv(t.v)); st(64, 1, 2); return ix; }\n'+s[e:],p))
print(len(J)); import random; random.seed(2); random.shuffle(J); J=J[:1500]
R=ev(J,out='hp/jo5',top=1); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:12])
j=[x[1] for x in J].index(o[0][2]); open(S+'/hp/jo5.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=40)
