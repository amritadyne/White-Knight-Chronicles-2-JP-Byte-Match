import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v523 import *
t0=base('d','a','j'); u=re.search(r'VS u = [^;]*; ',t0).group(0); ky=re.search(r'key\.v = [^;]*; ',t0).group(0)
UQ={'0':[],'k':[(ky,''),(u,ky+u)],'l':[(ky,''),(u,'const u16* y_ = z_; '+ky.replace('z_','y_')+u)],'c':[(u,'VS u = *(const VS*)((const char*)z_ - 6); ')],'i':[(u,'VS u = *(const VS*)((u32)z_ - 6); ')],'pr':[(u,'VS u = *(const VS*)(const Pr*)((const char*)z_ - 6); ')],
 'vl':[(u,'VS u = vec_ld(-6, z_); ')],'vl2':[(u,'VS u = vec_ld(0, z_ - 3); ')],'kk':[(ky,'const u16& a_ = z_[0]; const u16& b_ = z_[4]; key.v = (u32)a_ << 16 | b_; ')]}
J_='int j_ = '+M+'; '
ZZ.update({'M':('int k = n.cnt;',J_+'for (int i = 0; i < k; i++) { const Pr* r = p + j_ + i; const u16* z = &r->kh; '),
'N':('int k = n.cnt;',J_+'for (int i = 0; i < k; i++) { const Pr* r = p + j_; const u16* z = &r[i].kh; '),
'O':('int k = n.cnt;',J_+'for (int i = 0; i < k; i++) { const Pr& r = p[j_ + i]; const u16* z = &r.kh; '),
'P':('int k = n.cnt;',J_+'for (int i = 0; i < k; i++, j_++) { const u16* z = &p[j_].kh; '),
'Q':('int k = n.cnt;',J_+'const u16* z = &p[j_].kh; for (int i = 0; i < k; i++) { '),
'R':('int k = n.cnt;',J_+'int e_n = j_ + k; for (int i = j_; i < e_n; i++) { const u16* z = &p[i].kh; ')})
if __name__=='__main__':
 for zz in 'jKHMNOPRy':
  o=[]
  for un,uv in UQ.items():
   try: o.append(un+':'+feat(comp(SY3,ap(base('d','a',zz),uv),HK)))
   except Exception as x: o.append(un+':err')
  print(zz,o)
