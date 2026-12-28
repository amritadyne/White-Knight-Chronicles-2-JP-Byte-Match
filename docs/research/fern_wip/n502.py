import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n499; from n499 import *
mg='(VU)vec_mergeh(z, u)'; ml='(VU)vec_mergel(z, u)'
b2=b1.replace(zz,'VU z = vec_splat_u32(0); ').replace(mg,'(VU)vec_mergeh((VS)z, u)').replace(ml,'(VU)vec_mergel((VS)z, u)')
spd=re.search(r'float sp2?\(.*?\n',b2).group(0); print(spd)
sc=re.search(r'\{ int a = .*?else \{|\bint a = n.axis\(\);.*',b2).group(0); print(b2[b2.index('int a = '):b2.index('int a = ')+900])
J=[]
for rn in ('b','c','d'):
  for i in range(len(Bx_)):
    for nn,nv in Nn.items(): J.append((ap(b2.replace(rr,Rr[rn]),nv)+W2.replace('@B',Bx_[i]),rn+str(i)+nn))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:20]); open(S+'/w91.cpp','w').write(J[r[0][2]][0])
  JJ=[(t,n) for t,n in J if n[1:]=='4n']; r=run('01022dc8',SY2,JJ,HK); print([(z_[0],JJ[z_[2]][1]) for z_ in r])
