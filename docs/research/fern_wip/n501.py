import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n499; from n499 import *
mg='(VU)vec_mergeh(z, u)'; ml='(VU)vec_mergel(z, u)'; assert mg in b1 and ml in b1
C={ 'uvar':('VU z = vec_splat_u32(0); ','(VU)vec_mergeh((VS)z, u)','(VU)vec_mergel((VS)z, u)'),
 'ss':('vector signed int z = vec_splat_s32(0); ','(VU)vec_mergeh((vector signed short)z, (vector signed short)u)','(VU)vec_mergel((vector signed short)z, (vector signed short)u)'),
 'bs':('vector bool int z = (vector bool int)vec_splat_s32(0); ','(VU)vec_mergeh((VS)z, u)','(VU)vec_mergel((VS)z, u)'),
 'vm':('VU z = vec_splat_u32(0); ','(VU)vec_vmrghh((VS)z, u)','(VU)vec_vmrglh((VS)z, u)'),
 'bi':('VU z = (VU)__builtin_altivec_vspltisw(0); ','(VU)__builtin_altivec_vmrghh((vector signed short)z, (vector signed short)u)','(VU)__builtin_altivec_vmrglh((vector signed short)z, (vector signed short)u)'),
 'vs':('VU z = (VU)vec_vspltisw(0); ','(VU)vec_mergeh((VS)z, u)','(VU)vec_mergel((VS)z, u)'),
 'un':('union { VU w; VS h; } zz; zz.w = vec_splat_u32(0); VS z = zz.h; ',mg,ml),
 'un2':('union { VU w; VS h; } zz; zz.w = vec_splat_u32(0); ','(VU)vec_mergeh(zz.h, u)','(VU)vec_mergel(zz.h, u)'),
 'rf':('VU z0 = vec_splat_u32(0); const VS& z = (const VS&)z0; ',mg,ml),
 'pt':('VU z0 = vec_splat_u32(0); ','(VU)vec_mergeh(*(VS*)&z0, u)','(VU)vec_mergel(*(VS*)&z0, u)'),
 'fn':('VU z = vec_splat_u32(0); ','mh(z, u)','ml(z, u)'),
 'cl':('Zc z; z.v = vec_splat_u32(0); ','(VU)vec_mergeh((VS)z.v, u)','(VU)vec_mergel((VS)z.v, u)')}
J=[]
for n,(z,a,b_) in C.items():
  t=b1.replace(zz,z).replace(mg,a).replace(ml,b_).replace(rr,Rr['b']).replace('struct Pr {','struct Zc { VU v; }; static inline VU mh(const VU& a, const VS& u) { return (VU)vec_mergeh((VS)a, u); } static inline VU ml(const VU& a, const VS& u) { return (VU)vec_mergel((VS)a, u); }\nstruct Pr {')
  J.append((t+W2.replace('@B',Bx_[4]),n))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r]); open(S+'/w90.cpp','w').write(J[r[0][2]][0])
  for t,n in J:
      try: B=comp(s,t,HK); print(n,[l for l in B if re.match(r'(vsplti|vxor)',l)])
      except Exception: pass
