"0103fdec wide string money_put"
import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n630,aisr; from n630 import *
import n640; from n640 import HB,TD
DTX='  ~Bs() { u32 k_ = m_r; k_++; tidy(true); }'
a='0103fdec'
LP={'a':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",'b':"const E* q = p; for (n = 0; Z <= *q && p[n] <= Q; ++q) ++n;",'c':"const E* q = p; for (n = 0; Z <= *q && *q <= Q; ++q) ++n;"}
PTT={'0':'const E* p = v.my(); if (*p == M) neg = true, ++p;','2':'const E* p = v.my(); if (*p != M) neg = false; else neg = true, ++p;','4':'const E* p = v.my(); if (M == *p) neg = true, ++p;','5':'const E* p = v.my(); E m = M; if (m == *p) neg = true, ++p;'}
J=[]
def gen(h,zz='E',mm='v'):
 for l,ll in LP.items():
  for p,pp in PTT.items():
   for q,qq in {'0':'Z + 9','1':'(E)(Z + 9)'}.items():
    for mn,m in {'c':"mk('-', cv)"}.items():
     for c,cc in {'0':'Bs<E> s(p, n);','1':'Bs<E> s; s.assignz(p, n);'}.items():
      nd='bool neg;' if p=='2' else 'bool neg = false;'
      body=zz+" Z = mk('0', cv); "+nd+' '+pp+' u32 n; '+ll+' '+cc+' if (n == 0) s.appendi(1, Z); return putm(d, i, io, fill, neg, s);'
      body=re.sub(r'\bQ\b',qq,re.sub(r'\bM\b',m,body))
      t,sy=mk(a,'u16','01037b64','const Bs<E>& v',body,h=h)
      yield t,zz[0]+l+p+q+c,sy
for hn,h in {'c':HB,'x':HB.replace(TD,DTX)}.items():
  for zz in ('E','const E'):
    for t,n,sy in gen(h,zz): J.append((t,hn+n))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:14]); open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0]);open(S+'/mp_0103fdec.sy','w').write(sy)
