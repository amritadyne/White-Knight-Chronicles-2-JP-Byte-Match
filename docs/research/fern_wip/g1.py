from gmk import *
b=open(S+'/x_gm.cpp').read(); init('01051358',b)
V={'0':rp(),
'g1':rp(("if (*g.cstr() == 127 || *g.cstr() < '\\0')","if (127 <= (unsigned char)*g.cstr())")),
'g2':rp(("if (*g.cstr() == 127 || *g.cstr() < '\\0')","if (127 <= (u32)*g.cstr())")),
'l1':rp(("!bad && n < 4; ++n) switch","n < 4; ++n) { switch"),("      break;\n  }\n  if (!bad &&","      break;\n  }\n  if (bad) break; }\n  if (!bad &&")),
'n1':rp(("  bool neg = false;\n",""),("  bool bad = false;\n","  bool neg = false;\n  bool bad = false;\n")),
'n2':rp(("  bool neg = false;\n",""),("  bool bad = false;\n","  bool bad = false;\n  bool neg = false;\n")),
}
if __name__=='__main__':
  J=[(ap(b,V[g],V[l],V[n]),g+l+n) for g in('0','g1','g2') for l in('0','l1') for n in ('0','n1','n2')]
  ev(J,out='gm1')
  show(open(S+'/gm1.cpp').read())
