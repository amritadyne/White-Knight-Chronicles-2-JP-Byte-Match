from hv1 import *; from oclimb import *; import gmk
s=open(S+'/best/00df32f0.cpp').read(); init('00df32f0',s)
i=s.index('En::En(const Sh* s) : Wb(s, 1) {'); e=s.index('}',i)+1
st=[x.strip()+';' for x in s[i:e].split('{')[1].rstrip('} ').strip()[:-1].split(';')]
best=None
for k,ex in enumerate((['m_152 = 1.0f;'],['m_528 = 0;'],['m_164 = 0xffff;'],['m_208 = -1;'],['m_160 = (void*)s;'],['m_156 = (u32)s;'],[])):
  if k%2!=int(sys.argv[1]): continue
  print(ex); r=climb(lambda q:s[:i]+'En::En(const Sh* s) : Wb(s, 1) { '+' '.join(q)+' }'+s[e:],st[:]+ex,28,k,'hp/jl1_%d'%k)
