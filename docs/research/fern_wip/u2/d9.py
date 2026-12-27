exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
from collections import defaultdict
Gp=defaultdict(list)
def go(ty,m,pre,A):
 P,Aa,B,C,Oo=A
 def sb(r,a,b): return ' '.join('float %s%s = %s - %s;'%(r,'xyz'[i],a[i],b[i]) for i in range(3))
 def cr(r,a,b): 
  a=[a+k for k in 'xyz'];b=[b+k for k in 'xyz']
  return ' '.join('float %s%s = %s * %s - %s * %s;'%(r,'xyz'[i],a[(i+1)%3],b[(i+2)%3],a[(i+2)%3],b[(i+1)%3]) for i in range(3))
 def dt(a,b): return ' + '.join('%s%s * %s%s'%(a,k,b,k) for k in 'xyz')
 for s1 in ([sb('u',B,Aa),sb('v',C,Aa),cr('n','u','v'),sb('d',P,Aa)],):
  for t in ('float t = -(%s) / (%s);'%(dt('d','n'),dt('n','n')),'float t = -((%s) / (%s));'%(dt('d','n'),dt('n','n')),'float t = -((%s) / (%s));'%(dt('n','d'),dt('n','n')),'float t = -(%s) / (%s);'%(dt('n','d'),dt('n','n'))):
   for od in (0,1):
    o=' '.join(('%s = %s + n%s * t;' if od==0 else '%s = n%s * t + %s;')%((Oo[i],P[i],'xyz'[i]) if od==0 else (Oo[i],'xyz'[i],P[i])) for i in range(3))
    for w in (0,1):
     o2=o+' %s = 1.0f;'%Oo[3] if w==0 else '%s = 1.0f; '%Oo[3]+o
     s2=[sb('a',Aa,Oo),sb('b',B,Oo),sb('c',C,Oo)]
     for s3 in ([cr('i','a','b'),cr('j','b','c'),cr('k','c','a')],):
      for r in ('if (d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f) return 1; if (d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f) return 1; return 0;','return (d1 >= 0.0f && d2 >= 0.0f && d3 >= 0.0f) || (d1 <= 0.0f && d2 <= 0.0f && d3 <= 0.0f);'):
       ds='float d1 = %s, d2 = %s, d3 = %s;'%(dt('n','i'),dt('n','j'),dt('n','k'))
       Gp[ty,m].append((pre,' '.join(s1+[t,o2]+s2+s3+[ds,r]).replace('a = ','a_ = ') if 0 else ' '.join(s1+[t,o2]+s2+s3+[ds,r])))
       Gp[ty,m].append((pre,' '.join(s1+[t,o2,sb('a',Aa,Oo),sb('b',B,Oo),cr('i','a','b'),sb('c',C,Oo)]+s3[1:]+[ds,r])))
AR=lambda n:['%s[%d]'%(n,i) for i in range(4)]
ST=lambda n:['%s->%s'%(n,k) for k in 'xyzw']
VV=lambda n:['%s->v[%d]'%(n,i) for i in range(4)]
import itertools
go('const float* p, const float* A, const float* B, const float* C, float* o','PKfS0_S0_S0_Pf','',[AR(x) for x in 'pABCo'])
go('float* p, float* A, float* B, float* C, float* o','PfS_S_S_S_','',[AR(x) for x in 'pABCo'])
go('const V4* p, const V4* A, const V4* B, const V4* C, V4* o','PK2V4S1_S1_S1_PS_','struct V4 { float v[4]; };\n',[VV(x) for x in 'pABCo'])
for (t,m),L in Gp.items(): G('00a81c58',t,m,L,'int',w=1300)
