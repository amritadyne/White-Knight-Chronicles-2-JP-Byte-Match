import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n654; from n654 import *
LP.clear(); LP.update({'a':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",'b':"for (n = 0; ge(p[n], Z) && p[n] <= Q; ++n) ;",'l':"n = 0; while (Z <= p[n] && p[n] <= Q) ++n;",'o':"for (n = 0; ; ++n) { E c = p[n]; if (Z > c || Q < c) break; }",'p':"for (n = 0; ; ++n) { if (Z > p[n] || Q < p[n]) break; }",'q':"for (n = 0; Z <= *(p + n) && p[n] <= Q; ++n) ;",'r':"for (n = 0; le(Z, p[n]) && p[n] <= Q; ++n) ;",'s':"for (n = 0; p[n] >= Z && p[n] <= Q; ++n) ;"})
PTT.update({'6':'const E* p = v.my(); if (*p != M) ; else ++p, neg = true;','7':'const E* p = v.my(); if (*p == M) { ++p; neg = true; }'})
GG='static inline '+AI+'bool ge(const E& a, const E& b) { return b <= a; } static inline '+AI+'bool le(const E& a, const E& b) { return a <= b; }\n'
J=[]
for ks,d in (('znaecpih',DTX),('znae','  ~Bs() { tidy(true); }')):
 for zz in ('E','const E','int','u32','const E&','const int&'):
  for t,n,sy in gen(ai(HB.replace(TD,d),ks),zz):
   if n[-1]=='1' : continue
   for m in '012356':
    J.append((aisr.app(t.replace(MK0,GG+MKX[m]),(),'',584),'_'.join((ks,zz,n,m))))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:9]); rr=run(a,sy,[J[x[2]] for x in r[:80]],['-O2']); print(rr[:3])
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
