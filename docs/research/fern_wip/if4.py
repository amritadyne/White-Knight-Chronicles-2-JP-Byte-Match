from if3 import *
b=open(S+'/hp/if3.cpp').read(); init('00fb5628',b)
i=b.index('Az<Fv> Q; Az<float> U; int nn;') if 'Az<Fv> Q; Az<float> U; int nn;' in b else b.index('Az<Fv> Q;'); j=b.index('*nc = nn + 1;'); old=b[i:j]; print(old)
c0='Az() : d(0), n(0), c(0x80000000) {}'; cc='Az(const Az& o) : d(0), n(0), c(0x80000000) { *this = o; }'; assert c0 in b and cc in b
import itertools
IN=[(': d(0), n(0), c(0x80000000)',''),('','c = 0x80000000; n = 0; d = 0; '),('','d = 0; n = 0; c = 0x80000000; '),('','n = 0; c = 0x80000000; d = 0; '),('','c = 0x80000000; d = 0; n = 0; ')]
P_=b.replace('Az<float> K, int z','Az<float>& K, int z')
J=[]
ds=['int nn;','Az<float> U;','Az<Fv> Q;']
for p in itertools.permutations(ds):
  for ia,ba in IN:
    for ic,bc in IN:
      x=b.replace(c0,'Az() %s { %s}'%(ia,ba)).replace(cc,'Az(const Az& o) %s { %s*this = o; }'%(ic,bc)); y=x.replace('Az<float> K, int z','Az<float>& K, int z')
      J.append((x.replace(old,' '.join(p)+' fit(n - 1, P, K, 0, p, tol, nn, U, Q); '),('val',p,ia,ba,ic,bc)))
      if ic==ia and bc==ba:
        for w in (0,1,2):
          for sty in ('Az<float> T_; T_ = K; fit(n - 1, P, T_, 0, p, tol, nn, U, Q);','Az<float> T_(K); fit(n - 1, P, T_, 0, p, tol, nn, U, Q);'):
            if w==0: z=' '.join(p)+' { '+sty+' } '
            if w==1: z=' '.join(p[:2])+' { Az<float> T_; '.replace('{ ','')+p[2] ; continue
            if w==2: z='{ %s } '%sty; continue
            J.append((y.replace(old,z),('sc',p,ia,ba,sty[:14])))
ev(J,out='hp/if4',top=6); s=open(S+'/hp/if4.cpp').read(); show(s); raw(s,n=0,m=30)
