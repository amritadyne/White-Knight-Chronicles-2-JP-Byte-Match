import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n931 import *
W=V['oWMT']
if __name__=='__main__':
  show(tr(W),2)
  X={'0':rp(),
  'nu':rp(('int m2w_','int m2w_')),
  'mk2':rp(("const E e0 = mk('0', cv);","const E e0 = mk('0', this->cv);")),
  'sl':rp(('  const u32 sl = sg.size();\n',''),('n += sl','n += sg.size()')),
  'gc':rp(('Bs<char> g = p->gr()','const Bs<char> g = p->gr()')),
  'fdi':rp(('  u32 fd = p->fd();','  int f0 = p->fd(); u32 fd = f0;')),
  'le':rp(("({ const u32& a_ = n; (u32)io.width() <= a_; })","(u32)io.width() <= n")),
  'le2':rp(("({ const u32& a_ = n; (u32)io.width() <= a_; })","({ const u32& a_ = (u32)io.width(); a_ <= n; })")),
  'mk3':rp(('static inline u16 mk(char c, void* const& cv)','static inline u16 mk(char c, void* cv)')),
  'fl':rp(('enum Fm { fm0, fmx = 0xffff }; ',''),('Fm fl;','u32 fl;'),('Fm flags','u32 flags')),
  'a1':rp(('sg.assigni(p->ns(), 0, (u32)-1)','sg = p->ns()')),
  }
  J=[(tr(W,X[k]),k) for k in X]+[(tr(W,V[k]),k) for k in V if k!='oWMT']; ev([j for j in J if j[0]])
