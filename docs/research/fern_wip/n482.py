import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n481; from n481 import *
base=R(n480.H,('Nd n; n.raw = nd->raw;','Nd n = *nd;'),('struct { u32 w;','struct { @W'))
base=base.replace('struct Nd { union { u64 raw; struct { @W union { u32 cnt; u16 s[2]; }; }; };','struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };')
Z='(V){0.0f, 0.0f, 0.0f, 0.0f}'
U='''  inline void un(u32& key, V& mn, V& mx, const V4& e, const V4& o) const { VS u = *(const VS*)this; V s = vec_madd(g_scale, e.q, %s); VS z = (VS)vec_splat_u32(0); @Q @K }
'''%Z
Q1='mx = vec_madd(s, vec_ctf((VU)vec_mergel(z, u), 0), o.q); mn = vec_madd(s, vec_ctf((VU)vec_mergeh(z, u), 0), o.q);'
Q2='mn = vec_madd(s, vec_ctf((VU)vec_mergeh(z, u), 0), o.q); mx = vec_madd(s, vec_ctf((VU)vec_mergel(z, u), 0), o.q);'
Q3='VU l = (VU)vec_mergeh(z, u), h = (VU)vec_mergel(z, u); V fl = vec_ctf(l, 0), fh = vec_ctf(h, 0); mn = vec_madd(s, fl, o.q); mx = vec_madd(s, fh, o.q);'
Q4='VU l = (VU)vec_mergel(z, u), h = (VU)vec_mergeh(z, u); V fl = vec_ctf(l, 0), fh = vec_ctf(h, 0); mx = vec_madd(s, fl, o.q); mn = vec_madd(s, fh, o.q);'
Tst='VU m = (VU)vec_and(vec_cmpge(mx, b.lo.q), vec_cmpge(b.hi.q, mn)); m = vec_or(@M, m); bool hit = vec_all_eq(m, (VU)vec_splat_s32(-1)); '
J=[]
for s,(qi,q),ki,mi,ty in itertools.product((5,),enumerate((Q1,Q2,Q3,Q4)),(0,1),(0,1),(0,1,2)):
  n480.H=base.replace('extern const VU g_mask[]; extern const V g_scale;\n','').replace('struct Pr {','extern const VU g_mask[]; extern const V g_scale;\nstruct Pr {').replace('u32 key() const { return (u32)kh << 16 | kl; } };','u32 key() const { return (u32)kh << 16 | kl; }\n'+U.replace('@Q',q).replace('@K','key = this->key();')+'};')
  if ki: n480.H=n480.H.replace('@K','').replace('V s = vec_madd(','key = this->key(); V s = vec_madd(').replace('key = this->key(); }','}')
  tt='u32 key; V mn, mx; r[i].un(key, mn, mx, e, o); '+Tst.replace('@M','g_mask[14]')
  if mi: tt=tt.replace('m = vec_or(g_mask[14], m);','m = vec_or(m, g_mask[14]);')
  if ty==1: tt=tt.replace('V mn, mx;','V mm[2];').replace('mn, mx, e','mm[0], mm[1], e').replace('(mx,','(mm[1],').replace(', mn)',', mm[0])')
  if ty==2: tt=tt.replace('V mn, mx;','Bx k_;').replace('mn, mx, e','k_.lo.q, k_.hi.q, e').replace('(mx,','(k_.hi.q,').replace(', mn)',', k_.lo.q)')
  TT[0]=tt; J.append((mk(s,0,0,0).replace('out.push(r[i].key())','out.push(key)'),str((s,qi,ki,mi,ty))))
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:600] if z[0]>9000 else '') for z in r][:14]); open(S+'/w80.cpp','w').write(J[r[0][2]][0])
