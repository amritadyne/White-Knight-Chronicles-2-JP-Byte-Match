import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n932 import *
FDL='  u32 fd = p->fd();\n'
OM='It operator-(int n) const { It t(*this); t += -n; return t; }'
X={'0':rp(),
'a':rp((OM,'It operator-(int n) const { It t(*this); t -= n; return t; } It& operator-=(int n) { return *this += -n; }')),
'a2':rp((OM,'It operator-(int n) const { It t(*this); t -= n; return t; } It& operator-=(int n) { p -= n; return *this; }')),
'b':rp((OM,'It operator-(int n) const { It t(*this); return t += -n; }')),
'c':rp((OM,'It operator-(int n) const { return It(p - n); }')),
'd':rp((OM,'It operator-(int n) const { It t(*this); int m = -n; t += m; return t; }')),
'e':rp((OM,'It operator-(int n) const { return *this + -n; }')),
'f':rp((FDL,'  const int f0 = p->fd(); const u32 fd = f0;\n')),
'f1':rp((FDL,'  const u32 fd = p->fd();\n')),
'f2':rp((FDL,'  u32 fd = p->dfd();\n')),
'f3':rp((FDL,'  int f0 = p->fd(); u32 fd = (u32)f0; if (f0 < 0) fd = f0;\n')),
'f4':rp((FDL,'  int f0; f0 = p->fd(); u32 fd = f0;\n'),('0 < fd ? 1 : 0','f0 != 0 ? 1 : 0'),('if (fd == 0)','if (f0 == 0)')),
'f5':rp((FDL,'  int f0; f0 = p->fd(); u32 fd = f0;\n'),('0 < fd ? 1 : 0','f0 != 0 ? 1 : 0')),
'f6':rp((FDL,'  int f0; f0 = p->fd(); u32 fd = f0;\n'),('if (fd == 0)','if (f0 == 0)')),
'f7':rp(('int fd() const { return dfd(); }','u32 fd() const { return dfd(); }')),
'f8':rp(('int fd() const { return dfd(); }','u32 fd() const { int k = dfd(); return k; }')),
'g':rp(('ene(v) - fd','ene(v) - (int)fd')),
'h':rp(('ene(v) - fd','ene(v) + -(int)fd')),
}
if __name__=='__main__':
  J=[(tr(W,X[k]),k) for k in X]; ev([j for j in J if j[0]],out='w_33')
