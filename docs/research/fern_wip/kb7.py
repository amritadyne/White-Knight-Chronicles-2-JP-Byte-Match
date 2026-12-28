from hv1 import *; from oclimb import *
sd=int(sys.argv[1])
s=open(S+'/hp/kb5.cpp').read(); init('00fe5938',s); i=s.index('{',s.index('void f_('))+1; e=s.index('}\n// as')
st=[x.strip()+';' for x in s[i:e].split(';') if x.strip()]
f=[x for x in st if 'f = i->m_64' in x][0]; b=' '.join(x for x in st if x!=f)
b=b.replace('const V4 n = i->m_0;','const V4 n = i->m_0; '+f)
if sd&1:
  for k,(m,n,r) in enumerate([('a','n','r0'),('b','nn','r1')]):
    b=b.replace('const V4 %s = rt(%s->m_80, %s);'%(r,m,n),'const V4 x%d = vec_splat(%s, 0); const V4 y%d = vec_splat(%s, 1); const V4 z%d = vec_splat(%s, 2); V4 %s = vec_madd(x%d, %s->m_80.a, ZERO()); %s = vec_madd(y%d, %s->m_80.b, %s); %s = vec_madd(z%d, %s->m_80.c, %s);'%(k,n,k,n,k,n,r,k,m,r,k,m,r,r,k,m,r))
if sd&2: b=b.replace('V4 s = vec_madd(vec_madd(r0, r0, ZERO()), a->m_48, ZERO());','V4 s0 = vec_madd(r0, r0, ZERO()); V4 s = vec_madd(s0, a->m_48, ZERO());').replace('s = vec_add(s, vec_madd(vec_madd(r1, r1, ZERO()), b->m_48, ZERO()));','V4 s1 = vec_madd(r1, r1, ZERO()); s1 = vec_madd(s1, b->m_48, ZERO()); s = vec_add(s, s1);')
st=[x.strip()+';' for x in b.split(';') if x.strip()]
k=[n for n,x in enumerate(st) if x==f][0]; st[k-1:k+1]=[st[k-1]+' '+st[k]]
r=climb(lambda q:s[:i]+' '.join(q)+s[e:],st,85,sd,'hp/kb7_%d'%sd); raw(open(S+'/hp/kb7_%d.cpp'%sd).read(),n=0,m=12)
