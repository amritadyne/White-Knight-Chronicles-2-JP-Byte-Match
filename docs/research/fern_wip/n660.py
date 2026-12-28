import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n654; from n654 import *
LP.clear(); LP.update({'a':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",'p':"for (n = 0; ; ++n) { if (Z > p[n] || Q < p[n]) break; }",'l':"n = 0; while (Z <= p[n] && p[n] <= Q) ++n;"})
DD=['{ u32 k_ = r; k_++; }','{ u32 k_ = (u32)io; k_ = k_ * 3 + 1; }','if (0) neg = true;','{ E k_ = *p; k_++; }','{ int k_ = p[0] + p[1]; k_++; }','{ u32 k_ = Z; k_ += Z; }','(void)v.size();','{ const E* q_ = p + 1; q_++; }','{ E k_ = p[n]; k_++; }']
POS={'0':'bool neg = false;','1':'u32 n;','2':'Bs<E> s(p, n);','3':'if (n == 0)'}
J=[]
for ks,d,pd in (('znaecpih',DTX,584),('znae','  ~Bs() { tidy(true); }',584)):
 for zz in ('const E&','E'):
  for t,n,sy in gen(ai(HB.replace(TD,d),ks),zz):
   if n[-1]=='1' or n[3]!='0' or n[2]!='0': continue
   k=t.rindex('const {\n')
   for di,x in enumerate(DD):
    for pi,ps in POS.items():
     if pi=='0' and ('*p' in x or 'p[' in x or 'p +' in x): continue
     if pi=='1' and 'p[n]' in x: x2=None; continue
     for c in (1,2,3,5):
      u=t[k:]; i=u.index(ps); i=i+len(ps) if pi in '01' else i
      u=u[:i]+' '+' '.join([x]*c)+' '+u[i:]
      J.append((aisr.app(t[:k]+u,(),'',pd),'_'.join((ks,zz,n,str(di),pi,str(c)))))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:9]); rr=run(a,sy,[J[x[2]] for x in r[:80]],['-O2']); print(rr[:3])
  open(S+'/mp_0103fdec.cpp','w').write(J[r[rr[0][2]][2]][0])
