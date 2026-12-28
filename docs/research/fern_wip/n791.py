import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n790 import *
hd=open('include/wkc2_xstring.h').read(); H0=re.search(r'    u32 q_ = n; .*',hd).group(0); H1=re.search(r'u32 q_ = n; q_ = q_ \* 3 \+ 1; .*q_ \* 8 \+ 1;',hd).group(0)
def w(k): return 'u32 q_ = n; '+''.join('q_ = q_ * %d + 1; '%(i+3) for i in range(k))
OP={'D':'#define XS_DTD\n','J':'#define XS_DTJ\n#define XS_TDW\n','M':'#define XS_DTIN\n#define XS_TDW\n','K':'#define XS_DTK\n#define XS_TDW\n'}
def mkv(d,fg,wt,n,ai):
  h=hd.replace(H1,w(wt)) if d=='D' else hd.replace(H0,'    '+w(wt))
  if d=='M': h=h.replace('defined(XS_TIDY_CALL) && !defined(XS_DTK)','defined(XS_TIDY_CALL) && !defined(XS_DTIN) && !defined(XS_DTK)')
  return nar(OO.replace('FILLG 1','FILLG %d'%fg)+OP[d]+'#define XS_TIDY_CALL\n',n,uf=UFS['c'],ai=ai).replace('#include "wkc2_xstring.h"',h)
if __name__=='__main__':
  J=[(mkv(d,1,wt,n,True),'%s,%d,%d'%(d,wt,n)) for d in sys.argv[1] for wt in (20,60) for n in range(*map(int,sys.argv[2:5]))]
  r=shape(AN,SN,J,['-O2']); print([x[:2] for x in r][:6]); print(' '.join('%s:%d'%(x[1].split(':')[0],x[0]) for x in sorted(r,key=lambda x:(x[1].split(',')[:2],int(x[1].split(',')[2].split(':')[0])))))
  open(S+'/ng_%s.cpp'%AN,'w').write(J[r[0][2]][0])
