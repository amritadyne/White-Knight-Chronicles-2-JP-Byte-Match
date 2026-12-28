import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n921 import *
G2=rp(('    case \'+\': n += sg.size()','    case \'+\': n += sl'))
X2={'a':ap(rp((DCL,DCL+'  const u32 sl = sg.size();\n')),G2),
'b':ap(rp((DCL,'  const u32 sl = sg.size();\n'+DCL)),G2),
'c':ap(rp((DCL,DCL+'  const u32& sl = sg.m_n;\n')),G2),
'd':rp((DCL,'  bool adj = false; u32 n; u32 k;\n'),("  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '$': n +=","  for (n = 0, k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '$': n +=")),
'e':rp((DCL,'  bool adj = false; u32 n; u32 k;\n'),("  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '$': n +=","  for (k = 0, n = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '$': n +=")),
}
X3={'d':rp((DCL,'  bool adj = false; u32 n; u32 k;\n'),("  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '+': n +=","  for (n = 0, k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '+': n +=")),
'e':rp((DCL,'  bool adj = false; u32 n; u32 k;\n'),("  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '+': n +=","  for (k = 0, n = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '+': n +=")),
'f':rp(("  bool adj = false; u32 n = 0; u32 k;\n  for (k = 0; k < 4; ++k) switch","  u32 n = 0; u32 k; bool adj;\n  for (adj = false, k = 0; k < 4; ++k) switch")),
's':rp(('u32 size() const','u32 size() const')) if 0 else rp(('static inline It beg(','static inline It beg('))}
if __name__=='__main__':
  J=[(tq(X2[k]),'n'+k) for k in X2]+[(tq(C8['d'],X2[k]),'d'+k) for k in ('a','b','c')]+[(tq(C8['d'],X3[k]),'x'+k) for k in X3]
  J+=[(tq(C8['d'],SZ[t]),'z'+t) for t in SZ]
  for i in range(1,8):
    for v in range(0,4):
      c=list(B)
      if v!=c[i] and v<len(list(C.values())[i]): c[i]=v; J.append((tq(C8['d'],c=tuple(c)),'c%d=%d'%(i,v)))
  J=[j for j in J if j[0]]
  grp(ev(J,top=2,out='w_22'))
