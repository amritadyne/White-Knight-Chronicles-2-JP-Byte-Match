import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v529 import *
FX=HK+['--param','max-unswitch-insns=500']
def f2(x,fl): 
  B=comp(SY3,x,fl); return feat(B)+(' M' if any(l.startswith('addi') and l.endswith(',-6') for l in B) else '')+' '+','.join(l[3:6] for l in B if l.startswith('or r'))
for lp in 'dab':
  for zz in 'jHE0MP':
    x=base(lp,'a',zz); print(lp,zz,'|',f2(x,HK),'|',f2(x,FX),'|',f2(x,HK+['--param','max-unswitch-insns=100']))
