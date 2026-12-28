import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n488; from n488 import *
b=open(S+'/w86.cpp').read()
i=b.index('VS z = (VS)'); 
u=re.search(r'VS u = [^;]*; ',b).group(0); s='V s = vec_madd(g_scale, e.q, (V){0.0f, 0.0f, 0.0f, 0.0f}); '; k=re.search(r'key\.v = [^;]*; ',b).group(0); z=re.search(r'VS z = [^;]*; ',b).group(0)
mm=re.search(r'mn = vec_madd.*?; mx = vec_madd.*?; ',b).group(0)
import itertools
A={''.join(n for n,_ in p):''.join(x for _,x in p) for p in itertools.permutations([('u',u),('s',s),('k',k),('z',z)])}
old=[x for x in A.values() if x in b][0]
zs={'0':z,'1':'VS z = (VS)(V){0.0f, 0.0f, 0.0f, 0.0f}; ','2':'VS z = (VS)vec_splat_s32(0); ','3':'VS z = (VS)(VU){0, 0, 0, 0}; ','4':'VS z = vec_splat_u16(0); '}
hs='(VU)vec_splat_s32(-1)'; hz={'0':hs,'1':'(VU){~0u, ~0u, ~0u, ~0u}','2':'vec_splat_u32(-1)'}
ps={'0':[],'1':[('p + n.w;','&p[n.w];')],'2':[('p + n.w;','n.w + p;')]}
J=[]
for (an,a),(zn,zv),(hn,h),(pn,pv) in itertools.product(A.items(),zs.items(),hz.items(),ps.items()):
  if pn!='0' and zn!='0': continue
  t=ap(b.replace(old,a).replace(z,zv).replace(hs,h),pv); J.append((t,an+zn+hn+pn))
J.append((b.replace(' bool hit = vec_all_eq(m, (VU)vec_splat_s32(-1)); if (hit)',' if (vec_all_eq(m, (VU)vec_splat_s32(-1)))'),'hit'))
if __name__=='__main__':
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:32]); open(S+'/w87.cpp','w').write(J[r[0][2]][0])
