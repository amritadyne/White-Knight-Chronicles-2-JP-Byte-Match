import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n630; from n630 import *
LP={'0':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",'q':"const E* q = p; for (n = 0; Z <= *q && *q <= Q; ++q) ++n;",'w':"n = 0; while (ge(p[n], Z) && ge(Q, p[n])) ++n;",'r':"for (n = 0; ge(p[n], Z) && ge(Q, p[n]); ++n) ;",
't':"const E* q = p; for (n = 0; ge(*q, Z) && ge(Q, *q); ++q) ++n;",'u':"n = 0; for (const E* q = p; ge(*q, Z) && ge(Q, *q); ++q, ++n) ;",'v':"n = 0; for (; p[n] >= Z; ++n) if (p[n] > Q) break;",'y':"n = 0; for (const E* q = p; *q >= Z; ++q, ++n) if (*q > Q) break;"}
GE='static inline bool ge(const E& a, const E& b) { return b <= a; }\nstruct Mb '
J=[]
for l,ll in LP.items():
  for p,pp in PT.items():
    if p in '13': continue
    for c,cc in {'0':'Bs<E> s(p, n);','1':'Bs<E> s; s.assignz(p, n);'}.items():
     for nt in ('u32','int','__SIZE_TYPE__'):
      nd='bool neg;' if p in '23' else 'bool neg = false;'
      body=nd+' '+pp+' '+nt+' n; '+ll+' '+cc+' if (n == 0) s.appendi(1, Z); return putm(d, i, io, fill, neg, s);'
      t,sy=mk('01055770','char','0104f854','const Bs<E>& v',re.sub(r'\bZ\b',"'0'",re.sub(r'\bQ\b',"'9'",re.sub(r'\bM\b',"'-'",body))))
      J.append((t.replace('struct Mb ',GE,1),l+p+c+nt[0]))
if __name__=='__main__':
  a='01055770'; r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:20]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mpx.cpp','w').write(dict((n,t) for t,n in J)['020i'])
