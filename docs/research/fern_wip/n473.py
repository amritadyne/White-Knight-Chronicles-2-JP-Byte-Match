import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n472; from n472 import *
b=m2((1,5,0,0,0)); import re
op=re.search(r'  void operator=\(const M3& o\) \{.*?\} \};',b).group(0)
D={'b':b}
D['v4op']=b.replace(op,'};').replace('struct V4 { V q;','struct V4 { V q; V4() {} V4(const V4& o) : q(o.q) {} void operator=(const V4& o) { q = o.q; }')
D['v4op_']=b.replace(op,'};').replace('struct V4 { V q;','struct V4 { V q; void operator=(const V4& o) { q = o.q; }')
D['v4arr']=D['v4op_'].replace('V4 c0, c1, c2;','V4 c[3];').replace('(&c0)[i]','c[i]')
D['m3ref']=b.replace('t = in;','M3 (*d)[2] = t.m; const M3 (*s)[2] = in.m; for (int a = 0; a < 2; a++, d++, s++) { (*d)[0] = (*s)[0]; (*d)[1] = (*s)[1]; }')
D['cc']=D['v4op'].replace('M6 t; t = in;','M6 t(in);')
D['cc2']=b.replace('M6 t; t = in;','M6 t(in);')
D['loopop']=b.replace('struct M6 { ','struct M6 { void operator=(const M6& o) { for (int i = 0; i < 2; i++) { m[i][0] = o.m[i][0]; m[i][1] = o.m[i][1]; } } ')
D['fl']=b.replace('t = in;','V4* d = &t.m[0][0].c0; const V4* s = &in.m[0][0].c0; for (int k = 0; k < 2; k++) { d[0] = s[0]; d[1] = s[1]; d[2] = s[2]; d[3] = s[3]; d[4] = s[4]; d[5] = s[5]; d += 6; s += 6; }')
D['fl2']=b.replace('t = in;','V4* d = &t.m[0][0].c0; const V4* s = &in.m[0][0].c0; for (int k = 0; k < 12; k += 6) { d[k] = s[k]; d[k+1] = s[k+1]; d[k+2] = s[k+2]; d[k+3] = s[k+3]; d[k+4] = s[k+4]; d[k+5] = s[k+5]; }')
M={'0':[], 'par':[('inline void mul(float s) { Qr u; u.f[0] = s;','inline void mul(const float& s) { Qr u; u.f[0] = s;')],
 'par2':[('inline void addMul(float s, const V4& a) { Qr u; u.f[0] = s;','inline void addMul(const float& s, const V4& a) { Qr u; u.f[0] = s;')],
 'z':[('q = vec_madd(q, vec_splat(u.q, 0), (V){0.0f, 0.0f, 0.0f, 0.0f});','V z = (V){0.0f, 0.0f, 0.0f, 0.0f}; q = vec_madd(q, vec_splat(u.q, 0), z);')],
 'fn':[('inline void mul(float s) { Qr u; u.f[0] = s; q = vec_madd(q, vec_splat(u.q, 0),','static V sp(float s) { Qr u; u.f[0] = s; return vec_splat(u.q, 0); } inline void mul(float s) { q = vec_madd(q, sp(s),')],
 'fn2':[('inline void addMul(float s, const V4& a) { Qr u; u.f[0] = s; q = vec_madd(a.q, vec_splat(u.q, 0), q); }','static V sp(float s) { Qr u; u.f[0] = s; return vec_splat(u.q, 0); } inline void addMul(float s, const V4& a) { q = vec_madd(a.q, sp(s), q); }')]}
M['fn3']=[M['fn'][0],(M['fn2'][0][0],'inline void addMul(float s, const V4& a) { q = vec_madd(a.q, sp(s), q); }')]
JJ=[]
for (n,t),(k,m) in itertools.product(D.items(),M.items()):
  for u,w in m: assert u in t,(k,u); t=t.replace(u,w)
  JJ.append((t,n+' '+k))
if __name__=='__main__':
  r=run('010213c0','_ZN2M63invERKS_',JJ,HK); print([(z[0],JJ[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:34]); open(S+'/w71.cpp','w').write(JJ[r[0][2]][0])
