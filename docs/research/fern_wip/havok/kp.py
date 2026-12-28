import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
rd=lambda f:open('src/game/%s.cpp'%f).read().split('// as')[0]
def keep(a,sy,pre,R,J):
    x=J[R[0][2]][0]
    if R[0][0]==0: open(S+'/gm/%s_%s.cpp'%(pre,a),'w').write(x.rstrip('\n')+'\n// as .%s %s\n'%(sy,a)); print('  SAVED',a)
    elif R[0][0]<9000: open(S+'/ty/%s_%03d.cpp'%(a,R[0][0]),'w').write('// flags: '+' '.join(HF if pre=='hk3' else ['-O2'])+'\n'+x)
