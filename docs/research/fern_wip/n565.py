import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n564; from n564 import *
J=[]
def mkt(cn,ctn,vn,mcn,zi,direct=1,vv='mcv()'):
  sa,c=CV2[cn]; t=T.replace(SA,sa).replace('@CV',c).replace(CT['0'],CT[ctn]).replace(VT['0'],VT[vn]).replace('static inline u16 mcw(char c, u16*, const Cv_A& v) { u16 w = 0; Mb s;','static inline u16 mcw(char c, u16*, const Cv_A& v) { '+mcn)
  if direct: t=re.sub(r'struct B0_A [^\n]*\n','',t).replace('B0_A','Fb_A')
  if ctn=='1': t=t.replace('new Np_A;','new Np_A(Li_A("C"));')
  return t.replace('@Z',ZZ[zi]).replace('@V',vv).replace('@S',sy).replace('_A','_'+a).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
M4=['u16 w = 0; Mb s;','Mb s; u16 w = 0;']
for cn,ctn,vn,mi,zi in itertools.product(CV2,CT,('0','1'),(0,1),(0,2)): J.append((mkt(cn,ctn,vn,M4[mi],zi),cn+ctn+vn+str(mi)+str(zi)))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/npc.cpp','w').write(J[r[0][2]][0])
