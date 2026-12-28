from co16 import *
FT['q']=FR%'Bs<E> s; u32 c;\n  @@\n  { u32 k_ = c; s.resize(k_); }'
FT['z']=FR%'u32 c; Bs<E> s;\n  @@\n  if (c <= s.size()) s.erase(c); else s.appendi(c - s.size(), E());'
FT['y']=FR%'u32 c; Bs<E> s;\n  @@\n  if (s.size() < c) s.appendi(c - s.size(), E()); else s.erase(c);'
FT['w']='static inline void fn2_(Bs<E>& s, u32 c) { s.resize(c); }\n'+FR%'u32 c; Bs<E> s;\n  @@\n  fn2_(s, c);'
if __name__=='__main__':
  J=[(m16('k9',r,i,'a',o,'0',x,e,d,ft),r+i+'_'+o+'_'+str(x)+str(e)+str(d)+ft) for r in '0abcdehijmnopq' for i in 's0r' for o in ('','t') for x,e,d in ((0,1,0),(0,0,0),(1,1,0)) for ft in '0iqzyw' if not (r not in '0b' and ft in 'qw')]
  print(len(J)); s=evm(J,top=16,out='co17'); msd(s)
