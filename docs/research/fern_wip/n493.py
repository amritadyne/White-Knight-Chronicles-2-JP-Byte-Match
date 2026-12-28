import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n488; from n488 import *
from dual_c import comp
b5=open(S+'/w85.cpp').read(); fo='for (int i = 0; i < k; i++) {'
i=b5.index('  inline void un('); j=b5.index('\n',i); f=b5[i:j]
J=[]
R0='int k = n.cnt; const Pr* r = p + n.w;'
for ld,ln in (('*(const VS*)(z_ - 3)','a'),('*(const VS*)((const char*)z_ - 6)','b')):
 for ky,kn in (('(u32)z_[0] << 16 | z_[4]','k'),('(u32)*z_ << 16 | *(z_ + 4)','l')):
  g=f.replace('inline void un(','static inline void uq(const u16* z_, ').replace(') const {',') {'); g=re.sub(r'VS u = [^;]*;','VS u = %s;'%ld,g).replace('this->key()',ky)
  t=b5.replace(f,g).replace('r[i].un(','Pr::uq(z, ')
  for hn,(pre,lp) in {'1':('const u16* z = &r->kh;','for (int i = 0; i < k; i++, z += 8) {'),'2':('const u16* z = (const u16*)r + 3;','for (int i = 0; i < k; i++, z += 8) {'),'3':('const u16* z = &r->kh;','for (int i = 0; i < k; z += 8, i++) {'),'4':('const u16* z0 = &r->kh;','for (int i = 0; i < k; i++) { const u16* z = z0 + i * 8;'),'5':('const u16* z0 = (const u16*)r;','for (int i = 0; i < k; i++) { const u16* z = z0 + i * 8 + 3;'),'6':('const u16* z = &p[n.w].kh;','for (int i = 0; i < k; i++, z += 8) {')}.items():
    J.append((t.replace(R0,R0+' '+pre).replace(fo,lp),ln+kn+hn))
if __name__=='__main__':
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:32]); open(S+'/w86.cpp','w').write(J[r[0][2]][0])
