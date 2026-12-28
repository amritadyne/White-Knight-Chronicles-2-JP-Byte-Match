import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n488; from n488 import *
b4=open(S+'/w83.cpp').read(); W='{ VS u = *(const VS*)this; V s = vec_madd(g_scale, e.q, (V){0.0f, 0.0f, 0.0f, 0.0f}); VS z = (VS)vec_splat_u32(0); '
assert W in b4
u='VS u = *(const VS*)this; '; s='V s = vec_madd(g_scale, e.q, (V){0.0f, 0.0f, 0.0f, 0.0f}); '; z='VS z = (VS)vec_splat_u32(0); '; k='key.v = this->key(); '
b4=b4.replace(' '+k.strip()+' }',' }')
A={'kusz':k+u+s+z,'ksuz':k+s+u+z,'skuz':s+k+u+z,'uksz':u+k+s+z,'zkus':z+k+u+s,'szku':s+z+k+u,'zsku':z+s+k+u,'zksu':z+k+s+u}
Bm={'m':[],'M':[('vec_or(m, g_mask.m[14])','vec_or(g_mask.m[14], m)')]}
Ck={'':[],'rk':[('int k = n.cnt; const Pr* r = p + n.w;','const Pr* r = p + n.w; int k = n.cnt;')],'px':[('int k = n.cnt; const Pr* r = p + n.w;','int k = n.cnt; p += n.w;'),('r[i].un','p[i].un')],'t':[('vec_all_eq(m, (VU)vec_splat_s32(-1))','vec_all_eq(m, (VU){~0u, ~0u, ~0u, ~0u})')]}
D={'':[],'inl':[('int k = n.cnt;','int k = n.cnt; '),],'dn':[('for (int i = 0; i < k; i++) {','for (int i = 0; i != k; i++) {')]}
J=[]
for (an,a),(bn,bm),(cn,c),(dn,d) in itertools.product(A.items(),Bm.items(),Ck.items(),D.items()):
  t=ap(ap(ap(b4.replace(W,'{ '+a),bm),c),d); J.append((t,an+bn+cn+dn))
if __name__=='__main__':
  r=run('01022dc8',SY2,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:20]); open(S+'/w84.cpp','w').write(J[r[0][2]][0])
