from hv1 import *; from oclimb import *
s=open(S+'/hp/kb5.cpp').read(); init('00fe5938',s); i=s.index('{',s.index('void f_('))+1; e=s.index('}\n// as')
st=[x.strip()+';' for x in s[i:e].split(';') if x.strip()]
f=[x for x in st if 'f = i->m_64' in x][0]; o=[x for x in st if x!=f]; print(' '.join(st)); J=[]
Z=[('0',lambda b:b),('n2',lambda b:b.replace('vec_sub(ZERO(), n)','vec_sub(ZERO(), i->m_0)')),('kf',lambda b:b.replace('k->m_32[2] = f','k->m_32[2] = i->m_64')),('zv',lambda b:'const V4 zz = ZERO(); '+b.replace('ZERO()','zz').replace('const V4 zz = zz;','const V4 zz = ZERO();')),
('mac',lambda b:b.replace('rt(a->m_80, n)','rt(a->m_80, i->m_0)')),('fr',lambda b:b.replace('const float f =','const float& f =')),('nn',lambda b:re.sub(r'const V4 nn = [^;]*;','',b).replace('rt(b->m_80, nn)','rt(b->m_80, vec_sub(ZERO(), n))'))]
for k in range(len(o)+1):
  for n,z in Z:
    b=' '.join(o[:k]+[f]+o[k:])
    try: J.append((s[:i]+z(b)+s[e:],(k,n)))
    except Exception: pass
ev(J,out='hp/kb6',top=12); raw(open(S+'/hp/kb6.cpp').read(),n=0,m=40)
