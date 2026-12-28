import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v526 import *
i=t0.index('  static inline void uq('); f0=t0[i:t0.index('\n',i)]
KYS={'z':'(u32)z_[0] << 16 | z_[4]','m':'(u32)kh << 16 | kl','gk':'gk(&kh)','g2':'gk2(kh, kl)','kp':'(u32)(&kh)[0] << 16 | (&kh)[4]'}
VSS={'t':'*(const VS*)this','l':'*(const VS*)&lo[0]','z':'*(const VS*)(z_ - 3)','kl':'*(const VS*)(&kl - 7)'}
ZF={'n':'','p':'const u16* z_ = &kh; ','q':'const u16* z_ = &lo[3]; ','r':'const u16* z_ = (const u16*)this + 3; '}
ACC={'j':(J_,'p[j_ + i].un('),'s':(J_,'(p + j_)[i].un('),'t':(J_,'(p + (j_ + i))->un('),'v':(J_+'const Pr* r = p;','r[j_ + i].un('),'w':('const Pr* r = p + '+M+';','r[i].un('),'x':(J_,'(p + i)[j_].un(')}
def mm(k,v,z,first,acc,lp='d'):
  g=f0.replace('static inline void uq(const u16* z_, ','inline void un(').replace('const V4& o) {','const V4& o) const {')
  g=g.replace(ky,'').replace(u,(ZF[z] if first=='z' else '')+('key.v = %s; VS u = %s; '%(KYS[k],VSS[v]) if first=='k' or first=='z' else ZF[z]+'VS u = %s; key.v = %s; '%(VSS[v],KYS[k])))
  if first=='k': g=g.replace('key.v =',ZF[z]+'key.v =',1)
  t=base(lp,'a','j').replace(f0,g).replace('Pr::uq(z, ',ACC[acc][1]).replace(J_,ACC[acc][0]).replace(' const u16* z = &p[j_ + i].kh; ',' ')
  return t
if __name__=='__main__':
 from collections import defaultdict
 D=defaultdict(list)
 for q in itertools.product(KYS,VSS,ZF,'ku',ACC):
  if q[2]=='n' and ('z' in (q[0],q[1])): continue
  if q[2]!='n' and 'z' not in (q[0],q[1]): continue
  try: B=comp(SY3,mm(*q),HK); D[feat(B)+(' M' if any(l.startswith('addi') and l.endswith(',-6') for l in B) else '')+' '+','.join(l[3:6] for l in B if l.startswith('or r'))].append(''.join(q))
  except Exception as x: D['err '+str(x)[:60]].append(''.join(q))
 for k,v in sorted(D.items()): print(k,len(v),v[:8])
