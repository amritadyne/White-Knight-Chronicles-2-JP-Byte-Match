from hv1 import *; import itertools
s=open(S+'/hp/kd1.cpp').read(); init('00d738a8',s); i=s.index('{',s.index('int f_('))+1; e=s.index('}\n// as')
k=s.index('if (hs(vec_madd(q, n'); pre=s[i:k]; print(pre)
Q='hs(vec_madd(%s, n, ZERO()))'; q,r,u=[Q%x for x in 'qru']
d='const V4 d = vec_sub(c.q, p.q); const V4 r = crs(ac, d); '; w='const V4 u = crs(d, ab); '
def L(a): return ['%s < t'%a,'t > %s'%a,'!(%s >= t)'%a,'__builtin_expect(%s < t, 0)'%a,'__builtin_expect(%s < t, 1)'%a]
J=[]
for m in range(5):
  a,b,c=L(q)[m],L(r)[m],L(u)[m]; g=L(u)[1]
  for cc in {c,g}:
    J+= [(pre+'if (%s) return 0; '%a+d+'if (%s) return 0; '%b+w+'return !(%s);'%cc,(m,'ret',cc==g)),
     (pre+'if (%s) return 0; '%a+d+'if (%s) return 0; '%b+w+'if (%s) return 0; return 1;'%cc,(m,'ret3',cc==g)),
     (pre+'if (!(%s)) { '%a+d+'if (!(%s)) { '%b+w+'return !(%s); } } return 0;'%cc,(m,'nest',cc==g)),
     (pre+'int o = 0; if (!(%s)) { '%a+d+'if (!(%s)) { '%b+w+'o = !(%s); } } return o;'%cc,(m,'o',cc==g)),
     (pre+'if (%s) goto no; { '%a+d+'if (%s) goto no; { '%b+w+'return !(%s); } } no: return 0;'%cc,(m,'goto',cc==g)),
     (pre+d+w+'return !(%s) && !(%s) && !(%s);'%(a,b,cc),(m,'and',cc==g)),
     (pre+d+w+'return !(%s || %s || %s);'%(a,b,cc),(m,'or',cc==g)),
     (pre+'if (%s) return 0; '%a+d+w+'if (%s) return 0; '%b+'return !(%s);'%cc,(m,'early',cc==g)),
     (pre+d+w+'if (%s) return 0; '%a+'if (%s) return 0; '%b+'return !(%s);'%cc,(m,'early2',cc==g))]
J=[(s[:i]+b+s[e:],n) for b,n in J]; J+=[(x.replace('int f_(','bool f_('),n+('b',)) for x,n in J]
gmk.Y=None if 0 else gmk.Y
ev(J,out='hp/kd2',top=8); raw(open(S+'/hp/kd2.cpp').read(),n=0,m=60)
