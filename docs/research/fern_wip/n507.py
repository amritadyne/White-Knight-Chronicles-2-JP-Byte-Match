import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n506; from n506 import *
b4=b2.replace('struct V4 { V q; ','struct V4 { V q; V4() {} V4(V a) { q = a; } V4(const V4& a) { q = a.q; } V4& operator=(const V4& a) { q = a.q; return *this; } ')
B={k:v for k,v in B.items() if k[0]=='t'}
B.update({'c1':'V4 o(lo); V4 e(vec_sub(hi.q, lo.q)); '+CALL,'c2':'V4 o = lo; V4 e; e.q = vec_sub(hi.q, lo.q); '+CALL,'c3':C2%('sb(hi, lo)','V4(lo)'),'c4':'V4 e = sb(hi, lo); '+C2%('e','V4(lo)'),'c5':'V4 o = lo; '+C2%('sb(hi, lo)','o'),'c6':'V4 o, e; o = lo; e = sb(hi, lo); '+CALL,'c7':'const V4& o = V4(lo); const V4& e = sb(hi, lo); '+CALL})
P1=P0+'static inline V4 sb(const V4& a, const V4& b) { V4 r; r.q = vec_sub(a.q, b.q); return r; }\n'
J=[]
for (n,x),(fn,f) in itertools.product(B.items(),X.items()):
  J.append((b4.replace(F0,f).replace(rr,Rr['b'])+P1+wr(x,''),n+'_'+fn))
if __name__=='__main__':
  r=run('01023df0',s,J,HK); T={}
  for z_ in r: T.setdefault(J[z_[2]][1].split('_')[0],[]).append((z_[0],J[z_[2]][1].split('_')[1],z_[1][:150] if z_[0]>9000 else ''))
  for k,v in T.items(): print(k,v[:3])
  open(S+'/w94.cpp','w').write(J[r[0][2]][0])
