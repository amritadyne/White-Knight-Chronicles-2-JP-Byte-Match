from hv1 import *; from oclimb import *
s=open(S+'/hp/kb4.cpp').read(); init('00fe5938',s); i=s.index('J* j = *o;'); i=s.index('{',s.index('void f_('))+1; e=s.index('}\n// as')
b=s[i:e]
b=b.replace('const V4 r0 = rt(a->m_80, n);','const V4 x0 = vec_splat(n, 0); const V4 x1 = vec_splat(n, 1); const V4 x2 = vec_splat(n, 2); V4 r0 = vec_madd(x0, a->m_80.a, ZERO()); r0 = vec_madd(x1, a->m_80.b, r0); r0 = vec_madd(x2, a->m_80.c, r0);') if len(sys.argv)>1 else b
st=[x.strip()+';' for x in b.split(';') if x.strip()]
r=climb(lambda q:s[:i]+' '.join(q)+s[e:],st,90,3,'hp/kb5'); raw(open(S+'/hp/kb5.cpp').read(),n=0,m=40)
