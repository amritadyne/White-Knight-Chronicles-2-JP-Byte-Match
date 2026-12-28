import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n488; from n488 import *
from dual_c import comp
b5=open(S+'/w85.cpp').read()
cur='return (u32)kh << 16 | kl;'; assert cur in b5
KX='struct Kx { u16 hi; u16 z[3]; u16 lo; u32 g() const { return (u32)hi << 16 | lo; } u32 h() const { u32 a = hi; u32 b = lo; return a << 16 | b; } };\n'
KF={'x1':'const Kx* z = (const Kx*)&kh; return (u32)z->hi << 16 | z->lo;','x2':'return ((const Kx*)&kh)->g();','x3':'return ((const Kx*)&kh)->h();','x4':'return (u32)((const Kx*)&kh)->hi << 16 | ((const Kx*)&kh)->lo;','x5':'return (u32)*&kh << 16 | (&kh)[4];','x6':'return (u32)(&kh)[0] << 16 | (&lo[3])[4];','x7':'return (u32)*(const u16*)((const char*)this + 6) << 16 | *(const u16*)((const char*)this + 14);','x8':'return (u32)lo[3] << 16 | lo[7];','x9':'return (u32)w4(0) << 16 | w4(1);','xa':'const u16* a = &kh; const u16* b = &kl; return (u32)*a << 16 | *b;'}
J=[]
fo='for (int i = 0; i < k; i++) {'
for (kn,k),lk,v in itertools.product(KF.items(),('r[i].un(','r->un(','p[n.w + i].un('),('L','T','V')):
  t=b5.replace(cur,k).replace('struct Pr {',KX+'struct Pr {').replace('u32 key() const','u32 w4(int i) const { return (&kh)[i * 4]; } u32 key() const')
  t=t.replace('r[i].un(',lk)
  if lk[0:2]=='r-': t=t.replace(fo,'for (int i = 0; i < k; i++, r++) {')
  if v=='T': t=t.replace('*(const VS*)&lo[0]','*(const VS*)this')
  if v=='V': t=t.replace('*(const VS*)&lo[0]','vec_ld(0, (const u16*)this)')
  J.append((t,kn+lk[:4]+v))
if __name__=='__main__':
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:12]); open(S+'/w86.cpp','w').write(J[r[0][2]][0])
  H=[]; sc={J[z_[2]][1]:z_[0] for z_ in r}
  for t,n in J:
    if sc[n]<9000 and any(re.match(r'addi r\d+,r\d+,-6$',l) for l in comp(SY2,t,HK)): H.append((sc[n],n))
  print(sorted(H))
