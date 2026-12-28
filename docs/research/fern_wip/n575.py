import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'
F=['fn_00b90cf0()','fn_00b95b68()','fn_00b97b68()']
def tv(t,m):
  for k,f in enumerate(F):
    if m>>k&1: t=t.replace(f+';',f+' throw();',1)
  return t
if __name__=='__main__':
  import n574,n566
  for mod,nm in ((n574,'mpc'),(n566,'npc')):
    J=[(tv(t,m),n+'T%d'%m) for t,n in mod.J for m in (1,6,7)][:420]
    J=[j for j in J if 'throw();' in j[0]]
    r=run(mod.a,mod.sy,J,['-O2']); print('>>',mod.a,[(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:12]); open(S+'/%s.cpp'%nm,'w').write(J[r[0][2]][0])
