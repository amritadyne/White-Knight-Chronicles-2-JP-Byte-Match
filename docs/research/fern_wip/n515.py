import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n514; from n514 import *
VV={'0':[],'vz':[('(VS)z,','(VS)z,')],}
KY={'0':[],'k1':[('Kt key; V mn, mx;','V mn, mx; Kt key;')]}
CP={'0':[],'c1':[('Bx c = b;','Bx c; c = b;')],'c2':[('Bx c = b;','Bx c; c.lo = b.lo; c.hi = b.hi;')],'c3':[(' Bx c = b;',''),('Nu n_;','Bx c = b; Nu n_;')],'c4':[(' Bx c = b;',''),('  Nu n_;','  Bx c; Nu n_;'),('Kt* w = out;','Kt* w = out; c = b;')]}
WP={'0':[],'w1':[('int c_ = 0; Kt* w = out;','Kt* w = out; int c_ = 0;')],'w2':[(' Kt* w = out;',''),('Bx c = b;','Bx c = b; Kt* w = out;')],'w3':[('int c_ = 0; Kt* w = out;',''),('Bx c = b;','Bx c = b; Kt* w = out; int c_ = 0;')]}
MX={'0':[],'x':[('if (c_ >= max)','if (max <= c_)')],'y':[('c_++; if (c_ >= max)','if (++c_ >= max)')]}
def ap(t,l):
  for a,b_ in l:
    if a not in t: return None
    t=t.replace(a,b_)
  return t
if __name__=='__main__':
  J=[]
  for lp,e,zz in (('a','c','0'),('d','c','j'),('b','b','0')):
    for (a,x),(b_,y),(c,z) in itertools.product(CP.items(),WP.items(),MX.items()):
      t=mk3(lp,e,'5',zz,'w')
      for l in (z,y,x):
        if t: t=ap(t,l)
      if t: J.append((t,'_'.join((lp,e,zz,a,b_,c))))
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:30]); open(S+'/w100.cpp','w').write(J[r[0][2]][0])
