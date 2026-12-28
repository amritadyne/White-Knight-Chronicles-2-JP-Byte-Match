from h7 import *
A='01034b60'
i0=b.index("static inline const Ct_%s& ufc_"%A); i1=b.index("static inline It ene("); c0=b.index("  static u32 cat("); c1=b.index("extern Id id_")
def mk(b,pt,ct,body,ret):
  return b[:c0]+"  static u32 cat(%s* p) { %s return 2; } };\n"%(pt,ct)+b[c1:i0]+"static inline const Ct_%s& ufc_%s(const Lo& c) {\n  Lk l(0); %s\n  %s\n}\n"%(A,A,body,ret)+b[i1:]
TY={'c':'const Fb*','n':'Fb*','k':'const Ct_01034b60*'}
CC={'0':"if (p != 0 && *p == 0) *p = new Ct_01034b60;",'q':"if (p != 0 && *p == 0) { Ct_01034b60* q_ = new Ct_01034b60; *p = q_; }"}
IN={'a':"pf = X(ps); ps_01034b60 = ps; ((Fb*)pf)->incx(); fn_00bb0aa8(pf);",'b':"pf = X(ps); ps_01034b60 = pf; ((Fb*)pf)->incx(); fn_00bb0aa8(pf);",'c':"ps_01034b60 = ps; pf = X(ps); ((Fb*)pf)->incx(); fn_00bb0aa8(pf);",'d':"ps_01034b60 = ps; ((Fb*)ps)->incx(); fn_00bb0aa8(ps); pf = X(ps);"}
def uf(p,f,c,i,e):
  X='(%s)'%TY[f]; bd="%s ps = (%s)ps_01034b60; const u32 i = id_01034b60; %s pf = (%s)fn_00bb0b1c(&c, i);\n  "%(TY[p],TY[p],TY[f],TY[f])
  if e=='-1': bd+="if (pf != 0) ; else if (ps != 0) pf = %sps; else if (Ct_01034b60::cat(&ps) == (u32)-1) ; else { %s }"%(X,IN[i])
  elif e=='n': bd+="if (pf == 0) { if (ps == 0) { Ct_01034b60::cat(&ps); %s } else pf = %sps; }"%(IN[i],X)
  else: bd+="if (pf == 0 && (pf = %sps) == 0) { Ct_01034b60::cat(&ps); %s }"%(X,IN[i])
  return lambda s: mk(s,TY[p],CC[c],bd.replace('X(ps)',X+'ps'),"return *(const Ct_01034b60*)pf;")
if __name__=='__main__':
  J=[(uf(p,f,c,i,e)(b),p+f+c+i+e) for p in TY for f in TY for c in CC for i in IN for e in ('-1','eq','n')]
  ev(J,out='gw8',top=8)
