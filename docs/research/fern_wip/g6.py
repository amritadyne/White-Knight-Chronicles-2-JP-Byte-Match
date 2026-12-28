from g5 import *
GA="        else bad = true;\n        for (const char* q = g.cstr(); !bad && 0 < gi; )\n"
GB="*q < gs.at(gi))) bad = true;\n          else if ('\\0' < q[1]) ++q;\n"
G0="        if (gi == 0) ;\n"
H={'0':rp(),
'a':rp((G0,"        bool gb = false;\n"+G0),(GA,GA.replace('bad','gb')),(GB,GB.replace('bad','gb')+"        if (gb) bad = true;\n")),
'b':rp((G0,"        bool gb = false;\n"+G0),(GA,GA.replace('bad','gb')),(GB,GB.replace('bad','gb')+"        bad = gb;\n")),
}
CT="static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Ct_01051358; return 2; }"
UF="if (pf != 0) ; else if (ps != 0) pf = ps; else if (Ct_01051358::cat(&ps) == (u32)-1) ; else {"
K={'0':rp(),
'a':rp((UF,"if (pf == 0) { if (ps != 0) pf = ps; else if (Ct_01051358::cat(&ps) == (u32)-1) ; else {"),("fn_00bb0aa8(pf); }\n","fn_00bb0aa8(pf); } }\n")),
'b':rp((UF,"if (pf == 0) { if (ps == 0) { if (Ct_01051358::cat(&ps) == (u32)-1) ; "),("pf = ps; ps_01051358 = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }","ps_01051358 = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); } pf = ps; }")),
'c':rp(("== (u32)-1) ; else {","== (u32)-1) throw bc_(); else {"),("struct Lk {","struct bc_ { bc_() throw(); virtual ~bc_() throw(); };\nstruct Lk {")),
'd':rp(("*p = new Ct_01051358; return 2;","{ Ct_01051358* q_ = new Ct_01051358; *p = q_; } return 2;")),
}
if __name__=='__main__':
  ev([(ap(b,H[h],K[k]),h+k) for h in H for k in K],out='gm6'); show(open(S+'/gm6.cpp').read(),w=150)
