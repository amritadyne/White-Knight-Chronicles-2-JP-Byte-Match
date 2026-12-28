import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n519; from n519 import *
if __name__=='__main__':
  J=[]
  for lp,zz,bc,n in itertools.product('da','yABDpt0',('0','c2'),(0,40,80,160)):
    t=ap(base(lp,'a',zz),BC[bc]); t=t.replace('int a = n.axis();','int a = n.axis(); '+'__asm__ volatile("");'*n)
    J.append((t,'_'.join((lp,zz,bc,str(n)))))
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:30]); open(S+'/w101.cpp','w').write(J[r[0][2]][0])
