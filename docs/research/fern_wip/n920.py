import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n919 import *
IO='struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; }'
def ios(x): return rp((IO,x))
Q={'0':rp(),
'en':ap(ios(IO.replace('struct Ios','enum Fm { fm0, fmx = 0xffff }; struct Ios').replace('u32 fl;','Fm fl;').replace('u32 flags','Fm flags'))),
'en2':ap(ios(IO.replace('struct Ios','enum Fm { fm0, fmx = 0xffff }; struct Ios').replace('u32 fl;','Fm fl;'))),
'int':ap(ios(IO.replace('u32 fl;','int fl;'))),
'ul':ap(ios(IO.replace('u32 fl;','unsigned long fl;'))),
'wd':rp(('int width() const { return wd; }','const int& width() const { return wd; }')),
'szf':rp((IO,IO+' ')),
'wu':rp(('io.width() <= 0 ||','io.width() < 1 ||')),
'v0':rp(('  io.width(0);\n','  io.wd = 0;\n')),
}
# case/loop variants
LP={'w':rp(("  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '+': n +=","  k = 0; do switch (pt.f[k]) {\n    case '+': n +="),("if (k != 3) adj = true;\n  }\n","if (k != 3) adj = true;\n  } while (++k < 4);\n")),
'pp':rp((",'x'","")) if 0 else rp(('pt.f[k]','pt.f[(int)k]')),
'v1':rp((V8,"case 'v': n += v.size() + (0 < fd) + (v.size() <= fd ? fd - v.size() + 1 : 0); break;")),
'v2':rp((V8,"case 'v': n += v.size() + (v.size() <= fd ? fd - v.size() + 1 : 0) + (0 < fd ? 1 : 0); break;")),
'v3':rp((V8,"case 'v': n += (0 < fd ? 1 : 0) + v.size() + (v.size() <= fd ? fd - v.size() + 1 : 0); break;")),
'x':rp(("case ' ': ++n;","case ' ': n += 1;")),
'o1':rp(("    case '+': n += sg.size(); break;\n    case '$': n += sy.size(); break;\n","    case '+': n += sg.size(); break;\n"),(V8,V8+"\n    case '$': n += sy.size(); break;")),
'o2':rp(("    case '+': n += sg.size(); break;\n    case '$': n += sy.size(); break;\n","    case '$': n += sy.size(); break;\n"),(V8,V8+"\n    case '+': n += sg.size(); break;")),
'o3':rp(("    case '+': n += sg.size(); break;\n    case '$': n += sy.size(); break;\n    "+V8,"    "+V8+"\n    case '+': n += sg.size(); break;\n    case '$': n += sy.size(); break;")),
'df':rp(("if (k != 3) adj = true;\n  }\n","if (k != 3) adj = true; break;\n    default: ;\n  }\n")),
'at':rp(("adj = true","adj = 1")),
'nu':rp(("n += sg.size()","n = sg.size() + n")),'nu2':rp(("n += sy.size()","n = sy.size() + n")),
}
if __name__=='__main__':
  J=[(tr(Q[k]),'Q'+k) for k in Q]+[(tr(LP[k]),'L'+k) for k in LP]
  print([j[1] for j in J if not j[0]]); J=[j for j in J if j[0]]
  grp(ev(J,top=2,out='w_20'))
