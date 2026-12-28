from g8 import *
i0=b.index("static inline const Ct_01051358& ufc_"); i1=b.index("static inline It ene("); c0=b.index("  static u32 cat("); c1=b.index("extern Id id_")
def mk(pt,ct,body,ret):
  t=b[:c0]+"  static u32 cat(%s* p) { %s return 2; } };\n"%(pt,ct)+b[c1:i0]+"static inline const Ct_01051358& ufc_01051358(const Lo& c) {\n  Lk l(0); %s\n  %s\n}\n"%(body,ret)+b[i1:]
  return t
TY={'c':'const Fb*','n':'Fb*','k':'const Ct_01051358*'}
CC={'0':"if (p != 0 && *p == 0) *p = new Ct_01051358;",'q':"if (p != 0 && *p == 0) { %s q_ = new Ct_01051358; *p = q_; }"}
IN={'a':"pf = X(ps); ps_01051358 = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);",'b':"pf = X(ps); ps_01051358 = pf; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);",'c':"ps_01051358 = ps; pf = X(ps); ((Fb*)pf)->inc(); fn_00bb0aa8(pf);",'d':"ps_01051358 = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); pf = X(ps);",'e':"Fb* t_ = (Fb*)ps; pf = X(ps); ps_01051358 = pf; t_->inc(); fn_00bb0aa8(t_);"}
if __name__=='__main__':
  J=[]
  for p in TY:
   for f in TY:
    for c in CC:
     for i in IN:
      for e in ('-1','eq'):
        cc=CC[c] if c=='0' else CC[c]%('Ct_01051358*')
        X='(%s)'%TY[f]
        e0="else if (Ct_01051358::cat(&ps) == (u32)-1) ; else {"
        bd="%s ps = (%s)ps_01051358; const u32 i = id_01051358; %s pf = (%s)fn_00bb0b1c(&c, i);\n  "%(TY[p],TY[p],TY[f],TY[f])
        if e=='-1': bd+="if (pf != 0) ; else if (ps != 0) pf = %sps; %s %s }"%(X,e0,IN[i])
        else: bd+="if (pf == 0 && (pf = %sps) == 0) { Ct_01051358::cat(&ps); %s }"%(X,IN[i])
        bd=bd.replace('X(ps)',X+'ps')
        J.append((mk(TY[p],cc,bd,"return *(const Ct_01051358*)pf;"),p+f+c+i+e))
  ev(J,out='gm9')
