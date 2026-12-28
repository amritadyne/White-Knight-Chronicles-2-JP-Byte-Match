from if3 import *
b=open(S+'/hp/if3.cpp').read(); init('00fb5628',b)
i=b.index('Az<Fv> Q;'); j=b.index('*nc = nn + 1;'); old=b[i:j]
CC=[c for c in [C]+CS+['{ const Fv* q = Q.d; Fv* c = ct; for (int i = 0; i < *nc; i++) *c++ = *q++; }'] if c in b][0]
CN=[CC,'{ const Fv* q = &Q[0]; for (int i = 0; i < *nc; i++) { for (int j = 0; j < 4; j++) (&ct[i].x)[j] = (&q[i].x)[j]; } }','{ const Fv* q = &Q[0]; Fv* c = ct; int i; for (i = 0; i < *nc; i++) *c++ = *q++; }','{ int i = 0; const Fv* q = &Q[0]; for (; i < *nc; i++) *ct++ = *q++; }','{ Fv* c = ct; int i = 0; const Fv* q = &Q[0]; for (; i < *nc; i++) *c++ = *q++; }','for (int i = 0; i < *nc; i++) { for (int j = 0; j < 4; j++) (&ct[i].x)[j] = (&Q[i].x)[j]; }','{ const Fv* q = Q.d; for (int i = 0; i < *nc; i++) { ct[i] = q[i]; } }','{ const float* q = &Q[0].x; for (int i = 0; i < *nc; i++) { for (int j = 0; j < 4; j++) (&ct[i].x)[j] = q[4 * i + j]; } }','{ const float* q = &Q[0].x; float* c = &ct->x; for (int i = 0; i < *nc; i++) { c[0] = q[0]; c[1] = q[1]; c[2] = q[2]; c[3] = q[3]; c += 4; q += 4; } }','for (int i = 0; i < *nc; i++, ct++) { *ct = Q.d[i]; }']
y=b.replace('Az<float> K, int z','Az<float>& K, int z'); J=[]
ord_=['Az<Fv> Q;','Az<float> U;','int nn;']
OD=[]
for sty in ('Az<float> T_; T_ = K;','Az<float> T_(K);'):
  F='fit(n - 1, P, T_, 0, p, tol, nn, U, Q);'
  OD+=['int nn; Az<Fv> Q; Az<float> U; { %s %s } '%(sty,F),'Az<Fv> Q; Az<float> U; int nn; { %s %s } '%(sty,F),'Az<Fv> Q; Az<float> U; { int nn_; %s %s } '%(sty,F)]
OD+=['int nn; Az<Fv> Q; Az<float> U; { Az<float> T_ = K; %s } '%F]
for c in CN:
  J.append((b.replace(CC,c),('val',CN.index(c))))
  for o in OD: J.append((y.replace(CC,c).replace(old,o),('sc',OD.index(o),CN.index(c))))
ev(J,out='hp/if5',top=9); s=open(S+'/hp/if5.cpp').read(); show(s); raw(s,n=0,m=40)
