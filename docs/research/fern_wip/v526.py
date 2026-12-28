import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v525 import *
C0='Kt key; V mn, mx; Pr::uq(z, key, mn, mx, e, o);'
assert C0 in t0
KW='*w = key; w++;'
KO={'0':[],'out':[('int c_ = 0;','int c_ = 0; Kt key;'),(C0,C0.replace('Kt key; ',''))],
 'u32':[(C0,'u32 key; V mn, mx; Pr::uq(z, (Kt&)key, mn, mx, e, o);'),(KW,'w->v = key; w++;')],
 'late':[(C0,C0),(KW,'Kt k2; k2.v = (u32)z[0] << 16 | z[4]; *w = k2; w++;')],
 'late2':[(KW,'w->v = (u32)z[0] << 16 | z[4]; w++;')],
 'late3':[(KW,'u32 kv = (u32)z[0] << 16 | z[4]; w->v = kv; w++;')],
 'pr':[(KW,'w->v = key.v; w++;')],
 'c2':[(KW,'Kt k2 = key; *w++ = k2;')],
 'copy':[(C0,'Kt key; V mn, mx; { Kt k3; Pr::uq(z, k3, mn, mx, e, o); key = k3; }')]}
if __name__=='__main__':
 for zz in 'jKHEy0':
  o=[]
  for un,uv in KO.items():
   try:
    t=ap(base('d','a',zz),uv); B=comp(SY3,t,HK); o.append(un+':'+feat(B)+' '+','.join(l[3:6] for l in B if l.startswith('or r')))
   except Exception as x: o.append(un+':err')
  print(zz,o)
