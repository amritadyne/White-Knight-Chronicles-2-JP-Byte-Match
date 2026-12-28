import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n480; from n480 import *
def R(t,*ab):
  for u,w in ab: assert u in t,u; t=t.replace(u,w)
  return t
h=n480.H=R(H,('struct Nd { u32 w; union { u32 cnt; u16 s[2]; };','struct Nd { union { u64 raw; struct { u32 w; union { u32 cnt; u16 s[2]; }; }; };'),('Nd n = *nd;','Nd n; n.raw = nd->raw;'),('extern VU g_mask[]; extern V g_scale;','extern const VU g_mask[]; extern const V g_scale;'))
A={'eo':[],'oe':[]}
SP[:]=[s.replace('e(a) * (n.s[0] / 65535.0f) + o(a)',x.replace('K','0')).replace('e(a) * (n.s[1] / 65535.0f) + o(a)',x.replace('K','1')) for s in SP for x in ('e(a) * (n.s[K] / 65535.0f) + o(a)','o(a) + e(a) * (n.s[K] / 65535.0f)','n.sp(K, a, e, o)','n.sp2(K, a, e, o)')]
n480.H=R(n480.H,('  bool leaf()','  float sp(int k, int a, const V4& e, const V4& o) const { return o(a) + e(a) * (s[k] / 65535.0f); } float sp2(int k, int a, const V4& e, const V4& o) const { float org = o(a), ext = e(a); return ext * (s[k] / 65535.0f) + org; }\n  bool leaf()'))
T0=TT[0]
TT[:]=[T0,'u32 key = r[i].key(); '+T0,T0.replace('VU m =','u32 key = r[i].key(); VU m =')]
B0=n480.H
J=[]
for s in range(8):
  for t in range(3):
    for l in (0,1):
      x=mk(s,t,0,0)
      if t: x=x.replace('out.push(r[i].key())','out.push(key)')
      if l: x=x.replace('for (int i = 0; i < k; i++) {','for (int i = 0; i < k; i++, r++) {').replace('r[i]','(*r)').replace('&(*r)','r')
      J.append((x,str((s,t,l))))
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:600] if z[0]>9000 else '') for z in r][:14]); open(S+'/w80.cpp','w').write(J[r[0][2]][0])
