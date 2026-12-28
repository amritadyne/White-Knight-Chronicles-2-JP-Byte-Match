from g1 import *
b=ap(b,V['g1'],V['n1'])
E0="      if (s != ene(cs)) bad = true;"
NE="bool operator!=(const It& r) const { return !(*this == r); }"
W={'0':rp(),'s1':rp((E0,"      bad = s != ene(cs);")),'s2':rp((E0,"      if (s == ene(cs)) ; else bad = true;")),'s3':rp((E0,"      if (s.p != ene(cs).p) bad = true;")),
's4':rp((E0,"      if (!(s == ene(cs))) bad = true;")),'s5':rp((E0,"      bad = bad || s != ene(cs);")),'s6':rp((NE,"bool operator!=(const It& r) const { return p != r.p; }")),
's7':rp((NE,"bool operator!=(const It& r) const { return !(*this == r); }"),("bool operator==(const It& r) const { return p == r.p; }","bool eqq(const It& r) const { return p == r.p; } bool operator==(const It& r) const { return eqq(r); }")),
's8':rp((E0,"      bad = !(s == ene(cs));")),'s9':rp((E0,"      if (s == ene(cs)) bad = false; else bad = true;"))}
X={'0':rp(),'v1':rp(("        else bad = true;\n        for (const","        else { bad = true; }\n        for (const")),
'z1':rp(("  Bs<char> str;\n  Bs<E> sg;\n","  Bs<E> sg;\n  Bs<char> str;\n")),
'z3':rp(("  Bs<char> str;\n  Bs<E> sg;\n  Pt pt = p->nf();\n","  Bs<char> str;\n  Bs<E> sg = Bs<E>();\n  Pt pt = p->nf();\n")),
'z4':rp(("  Bs<char> str;\n  Bs<E> sg;\n  Pt pt = p->nf();\n","  Bs<char> str;\n  Pt pt = p->nf();\n  Bs<E> sg;\n")),
'nb':rp(("  bool neg = false;\n",""),("  bool bad = false;\n","  bool bad = false;\n  bool neg = false;\n")),
}
if __name__=='__main__':
  ev([(ap(b,W[k]),k) for k in W]+[(ap(b,X[k]),k) for k in X]+[(b.replace('#define XS_MY2 2','#define XS_MY2 1'),'my1'),(b.replace('#define XS_FILLG 1','#define XS_FILLG 1\n#define XS_TDW 1'),'tdw')],out='gm3')
