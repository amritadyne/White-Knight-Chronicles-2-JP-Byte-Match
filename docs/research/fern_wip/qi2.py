import sys,re
import qi1
from qi1 import *
import pclimb
s=re.sub(r'\n// as.*','',open(S+'/keep/qi_%s.cpp'%a).read())
b=s.rindex('Op* f(T* t'); H1,B1=s[:b],s[b:]
# six stores
six='o->a192 = d; o->a144 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off;'
assert six in B1; B1=B1.replace(six,'@S')
m=re.search(r'((?:o2?->[\w]+ = [^;]*; |cp\([^;]*\); |o2?->v\.set\([^;]*\); )+)return fn_00ad2178',B1); print(m[1])
B1=B1.replace(m[1],'@L ')
sp=lambda t:[x.strip()+';' for x in t.split(';') if x.strip()]
if a=='00ad824c': B1=re.sub(r'(h->n\+\+; V v; v\.set\(&h2?->v\);|V v; v\.set\(&h2?->v\); h->n\+\+;)','V v; @N',B1); assert '@N' in B1
vs=re.search(r'void set\(const V\* p\) \{([^}]*)\}',H1)[1]; H1=H1.replace('void set(const V* p) {'+vs+'}','void set(const V* p) {@V} void se2(const V* p) {@W}')
if a!='00ad824c': B1=re.sub(r'V v; v\.set\(&(h2?)->v\);|V v\((h2?)->v\);',lambda q:'V v; v.se2(&%s->v);'%(q[1] or q[2]),B1)
P=dict(S=sp(six),L=sp(m[1]),V=sp(vs),W=sp(vs))
if a=='00ad824c': P['N']=['h->n++;','v.se2(&h->v);']
def gen(c):
    x=H1+B1
    for k in P: x=x.replace('@'+k,c[k])
    return x
P['S']=['o->a144 = d;','o->a192 = d;']+P['S'][2:]
P['L']=[x.replace('o2->a160','o->a160') for x in P['L']]
if 'o->a112 = off;' not in P['L']: pass
pclimb.climb(a,P,gen,float(sys.argv[3]),seed=int(sys.argv[2]))
