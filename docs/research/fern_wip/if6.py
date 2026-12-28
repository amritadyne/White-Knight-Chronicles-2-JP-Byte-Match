from hv1 import *; import itertools
b=open(S+'/hp/if5.cpp').read(); init('00fb5628',b)
i=b.index('void wfit('); j=b.index('// as .'); fn=b[i:j]; print(fn)
k=fn.index('Az<Fv> P(n); Az<float> K(n);'); l=fn.index('Az<Fv> Q;'); m=fn.index('*nc = nn + 1;'); mid=fn[k+len('Az<Fv> P(n); Az<float> K(n);'):l]; tail=fn[m:fn.rindex('}')]; head=fn[:k]
F='fit(n - 1, P, K, 0, p, tol, nn, U, Q);'
J=[]
for nnp in range(4):
  for q in ('Az<Fv> Q; Az<float> U;','Az<float> U; Az<Fv> Q;'):
    for sc in ('%s','{ %s }','{ %s } '):
      for pk in ('Az<Fv> P(n); Az<float> K(n);','Az<float> K(n); Az<Fv> P(n);'):
       for md in (mid,'{ '+mid+' }'):
        for ff in (F,'fit(n - 1, P, Az<float>(K), 0, p, tol, nn, U, Q);','{ const Az<float>& k_ = K; fit(n - 1, P, k_, 0, p, tol, nn, U, Q); }','{ '+F+' }','int e_ = n - 1; fit(e_, P, K, 0, p, tol, nn, U, Q);'):
          s=[('int nn; ' if nnp==0 else '')+pk+('int nn; ' if nnp==1 else ''),md]
          inner=('int nn; ' if nnp==2 else '')+q+(' int nn; ' if nnp==3 else '')+ff+' '+tail
          J.append((b[:i]+head+' '.join(s)+sc%inner+' }\n'+b[j:],(nnp,q[:9],sc,pk[:9],md[0]=='{',ff[:22])))
ev(J,out='hp/if6',top=6); s=open(S+'/hp/if6.cpp').read(); raw(s,n=0,m=20)
