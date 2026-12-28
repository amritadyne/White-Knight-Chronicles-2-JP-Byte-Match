import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n488; from n488 import *
b5=open(S+'/w84.cpp').read()
kp='const u16* z = &kh; return (u32)z[0] << 16 | z[4];'; assert kp in b5
KF={'kp':kp,'kn':'return (u32)kh << 16 | kl;','kp2':'const u16* z = (const u16*)this; return (u32)z[3] << 16 | z[7];','kst':'return gk(&kh);','kst2':'return gk2(kh, kl);','ku':'return (&k0)->g();'}
I['iq']=[('int k = n.cnt; const Pr* r = p + n.w;','int k = n.cnt; int o_ = n.w;'),('r[i].un','p[o_ + i].un')]
I['ie']=[('int k = n.cnt; const Pr* r = p + n.w; ',''),('int k = n.cnt; const Pr* r = p + n.w;',''),]
J=[]
fo=re.search(r'for \(int i = 0; i < k; i\+\+\) \{',b5).group(0)
for (kn,k),(in_,i) in itertools.product(KF.items(),I.items()):
  t=b5.replace(kp,k).replace('u32 key() const','static u32 gk(const u16* z) { return (u32)z[0] << 16 | z[4]; } static u32 gk2(const u16& a, const u16& b) { return (u32)a << 16 | b; } u32 key() const')
  if in_=='ie': t=t.replace('const Pr* r = p + n.w;','').replace('r[i].un','(p + n.w)[i].un')
  else: t=ap(t,i)
  if t is None: print('no',in_); continue
  J.append((t,kn+in_)); 
  J.append((t.replace('const VS*)this','const VS*)&lo[0]'),kn+in_+'L'))
  J.append((re.sub(r'VS u = \*\(const VS\*\)this;','VS u = vec_ld(0, (const u16*)this);',t),kn+in_+'V'))
if __name__=='__main__':
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:24]); open(S+'/w85.cpp','w').write(J[r[0][2]][0])
