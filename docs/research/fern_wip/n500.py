import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n499; from n499 import *
Zs={'f':'VS z = (VS)(V){0.0f, 0.0f, 0.0f, 0.0f}; ','s8':'VS z = (VS)vec_splat_s8(0); ','u8':'VS z = (VS)vec_splat_u8(0); ','s16':'VS z = (VS)vec_splat_s16(0); ','u16':'VS z = vec_splat_u16(0); ','cu16':'VS z = (VS){0, 0, 0, 0, 0, 0, 0, 0}; ','s32':'VS z = (VS)vec_splat_s32(0); ','xu':'VS z = vec_xor(u, u); ','gl':'VS z = (VS)g_z0; ','cs':'VS z = (VS)vec_ctu((V){0.0f, 0.0f, 0.0f, 0.0f}, 0); ','ob':'VU z0 = vec_splat_u32(0); VS z = (VS)z0; '}
m1='(VU)vec_splat_s32(-1)'; Ms={'m':m1,'c':'(VU){~0u, ~0u, ~0u, ~0u}','m16':'(VU)vec_splat_s16(-1)','m8':'(VU)vec_splat_s8(-1)'}
J=[]; assert m1 in b1
for (zn,z),(mn,m),i in itertools.product(Zs.items(),Ms.items(),(2,4)):
  J.append((b1.replace(zz,z).replace(m1,m).replace(rr,Rr['b'])+W2.replace('@B',Bx_[i]),zn+mn+str(i)))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r]); open(S+'/w90.cpp','w').write(J[r[0][2]][0])
  for t,n in J:
    if n[-1]=='2':
      try: B=comp(s,t,HK); print(n,[l for l in B if re.match(r'(vsplti|vxor)',l)])
      except Exception: pass
