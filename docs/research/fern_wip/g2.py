from g1 import *
b=ap(b,V['g1'],V['n1'],V['l1'])
C1="It s = beg(cs);\n"
V.update({
'u1':rp(("      if (n != 3) {\n","      if (n == 3) break;\n      {\n")),
'e1':rp(("  if (!bad && 1 < sg.size()) {","  if (bad) ;\n  else if (1 < sg.size()) {")),
's1':rp(("      if (s != ene(cs)) bad = true;","      bad = s != ene(cs);")),
's2':rp(("      if (s != ene(cs)) bad = true;","      if (s == ene(cs)) ; else bad = true;")),
'v1':rp(("  if (!bad && 1 < sg.size()) {","  if (!bad)\n  if (1 < sg.size()) {")),
'z1':rp(("  Bs<char> str;\n  Bs<E> sg;\n","  Bs<E> sg;\n  Bs<char> str;\n")),
'z2':rp(("  Bs<char> str;\n  Bs<E> sg;\n  Pt pt = p->nf();\n","  Pt pt = p->nf();\n  Bs<E> sg;\n  Bs<char> str;\n")),
})
if __name__=='__main__':
  ev([(b,'0')]+[(b.replace("XS_FILLG 1","XS_FILLG 1\n#define XS_TDW 1"),'tdw')]+[(ap(b,V[k]),k) for k in('u1','e1','s1','s2','v1','z1','z2')],out='gm2')
  show(b,w=170)
