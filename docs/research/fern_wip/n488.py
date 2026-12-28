import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n487; from n487 import *
b3=open(S+'/w82.cpp').read()
Kt={'su':'struct Kt { u32 v; };','uu':'union Kt { u32 v; u8 c[4]; };','uh':'union Kt { u32 v; u16 h[2]; };','sc':'struct Kt { u32 v; Kt() {} Kt(u32 x) : v(x) {} Kt(const Kt& o) : v(o.v) {} void operator=(const Kt& o) { v = o.v; } };','arr':'struct Kt { u32 v[1]; };'}
O={'0':[], 'ls':[('int k = n.cnt; const Pr* r = p + n.w;','int k = n.cnt; const Pr* r = &p[n.w];')],'z':[('VS z = (VS)vec_splat_u32(0);','VS z = (VS)(V){0.0f, 0.0f, 0.0f, 0.0f};')]}
J=[(b3,'b')]
for (kn,k),(on,o) in itertools.product(Kt.items(),O.items()):
  t=ap(b3,o)
  v='v[0]' if kn=='arr' else 'v'
  t=t.replace('struct Pr {',k+'\nstruct Pr {').replace('Ar<u32>','Ar<Kt>').replace('un(u32& key,','un(Kt& key,').replace('key = this->key()','key.%s = this->key()'%v).replace('u32 key; V mn','Kt key; V mn')
  if kn=='sc': 
    J.append((t.replace('key.v = this->key()','key = this->key()'),'sc2'+on))
  J.append((t,kn+on))
SY2=SY.replace('ArIjE','ArI2KtE')
J2=[(t.replace('void Tr::q(','void Tr::q('),k) for t,k in J]
if __name__=='__main__':
  r=run('01022dc8',SY2,J2[1:],HK); print([(z[0],J2[1:][z[2]][1],z[1][:200] if z[0]>9000 else '') for z in r][:20]); open(S+'/w83.cpp','w').write(J2[1:][r[0][2]][0])
