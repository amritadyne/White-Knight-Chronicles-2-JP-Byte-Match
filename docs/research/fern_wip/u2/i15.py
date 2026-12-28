import sys; sys.argv=['x','1']
import f15; from f15 import *
T=bat.target('001c15a0'); ko=[ast.literal_eval(l) for l in open(S+'/b5_001c15a0.txt')][:6]
G0='group = id; none = value; grows = grow;'
ORD=['none = value; group = id; grows = grow;','none = value; grows = grow; group = id;','grows = grow; none = value; group = id;','{ cache* c = this; c->none = value; c->group = id; c->grows = grow; }','{ resource_ref v = value; group = id; grows = grow; none = v; }','none = 0; group = id; grows = grow;','none = value; group = id; none = value; grows = grow;']
def two(k,o):
    s=f15q(k)
    if s is None or G0 not in s: return None
    i,j=meth(s,'init'); t=s[i:j]; pre=s.rfind('\n',0,i)+1; full=s[pre:j]
    t2=full.replace(' init(',' init0(').replace(G0,o); assert t2!=full
    s=s[:j]+'\n'+t2+s[j:]
    i=s.index('int setup3('); e=s.index('int insert(',i); s=s[:i]+s[i:e].replace('init(','init0(')+s[e:]
    return s.replace('t->c.init(','t->c.init0(')
J=[(k[:15]+(i,)+k[16:],o) for k in ko for i in ('i','m') for o in ORD]; J=list(dict.fromkeys(J))
def g(x):
    s=two(*x); r=compf('001c15a0',J.index(x),s,['-O2']) if s else 'x'; return (9999,0,x) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),x[0][14:],x[1],s)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,J),key=lambda z:z[0])
    for z in Z[:10]: print(z[:4])
    open(S+'/y15.cpp','w').write(Z[0][4])
