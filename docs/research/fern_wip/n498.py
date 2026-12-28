import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n497; from n497 import *
b1=ap(b0,D['free']); zz=re.search(r'VS z = [^;]*; ',b1).group(0); rr=re.search(r'int k = n.cnt; const Pr\* r = [^;]*;',b1).group(0); print(zz,rr)
Zz={'s32':'VS z = (VS)vec_splat_s32(0); ','u32':'VS z = (VS)vec_splat_u32(0); ','u16':zz,'c':'VS z = (VS)(VU){0, 0, 0, 0}; '}
Rr={'a':rr,'b':'int k = n.cnt; const Pr* r = p + n.w;','c':'int k = n.cnt; const Pr* r = (const Pr*)((u32)p + n.w * 16);','d':'int k = n.cnt; const Pr* r = (const Pr*)((const char*)p + n.w * 16);','e':'int k = n.cnt; const Pr* r = (const Pr*)(16 * n.w + (u32)p);'}
Bs[:]=['V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, e, o, b, out);','V4 e; V4 o; o.q = lo.q; e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, e, o, b, out);','V4 ex[2]; ex[1].q = lo.q; ex[0].q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, ex[0], ex[1], b, out);','V4 o; o.q = lo.q; V4 e; e.q = vec_sub(hi.q, lo.q); const Nd* z = nd; Tr::q((Tr*)z, z, pr, e, o, b, out);','{ V4 o; o.q = lo.q; { V4 e; e.q = vec_sub(hi.q, lo.q); Tr::q((Tr*)nd, nd, pr, e, o, b, out); } }']
Nn={'n':[],'u':[('union { Nd x; V q; } n_; n_.x = *nd; Nd& n = n_.x;','Nd16 n_; n_.x = *nd; Nd& n = n_.x;'),('struct Tr {','union Nd16 { Nd x; V q; };\nstruct Tr {')]}
J=[]
for (zn,z),(rn,r_),(i,bb),(nn,nv) in itertools.product(Zz.items(),Rr.items(),enumerate(Bs),Nn.items()):
  J.append((ap(b1.replace(zz,z).replace(rr,r_),nv)+W.replace('@B',bb),zn+rn+str(i)+nn))
r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:16]); open(S+'/w89.cpp','w').write(J[r[0][2]][0])
r=run('01022dc8',SY2,[(t,n) for t,n in J if n[-2:]=='0n'],HK); JJ=[(t,n) for t,n in J if n[-2:]=='0n']; print([(z_[0],JJ[z_[2]][1]) for z_ in r])
