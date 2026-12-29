exec(open(__import__('os').environ['S']+'/a9.py').read().split("V='((const Vm*)th)'")[0])
C=C0+st+'\nstruct Vm : Vb { u16 nw; '+gx+'};\n'; C2='struct Vb : Ob { Ar<Ve*> v; u16 nw; const Ar<Ve*>& gv() const { return v; } '+gx+' };\n'+st+'\nstruct Vm : Vb { };\n'
for tn,ty,nm in (('Vm','const Vm*','_Z2bdPK2VmPK2WoijP2JqP3SemPv'),('Vmn','Vm*','_Z2bdP2VmPK2WoijP2JqP3SemPv')):
 for cn,c in (('C',C),('C2',C2)):
  for gg,vv in (('th->','th->v'),('th->','th->gv()'),('th->','((const Vb*)th)->v')):
   for nkd in (0,1):
    x=b.replace('int Vm::bd(','int bd(%s th, '%ty).replace(' gx(',' '+gg+'gx(').replace(CB,'bs(%s, '%vv); m=nm
    if nkd: x=x.replace('u32 nk','int nj').replace('const int nj = nk;','').replace('(int)nk','nj'); m=nm.replace('Woij','Woii')
    runf('%s %s %s %d'%(tn,cn,vv,nkd),c,x,m)
