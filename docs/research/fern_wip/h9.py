from h8 import *
b=uf('c','c','0','a','-1')(b)
DG="e0 <= *f && *f <= e0 + 9"
DF={'0':DG,'a':"!(*f < e0) && *f <= e0 + 9",'b':"*f >= e0 && *f <= e0 + 9",'c':"(u32)e0 <= (u32)*f && *f <= e0 + 9",'d':"(int)e0 <= (int)*f && *f <= e0 + 9",'e':"le_(e0, *f) && *f <= e0 + 9",'f':"lr_(e0, *f) && *f <= e0 + 9",'g':"!(e0 > *f) && *f <= e0 + 9",'h':"({ const E& c_ = *f; e0 <= c_; }) && *f <= e0 + 9",'i':"({ E c_ = *f; e0 <= c_; }) && *f <= e0 + 9",'j':"({ E c_; c_ = *f; e0 <= c_; }) && *f <= e0 + 9",'k':"({ E c_ = e0; c_ <= *f; }) && *f <= e0 + 9"}
ZL="struct Pt { char f[4]; };"
HL=rp((ZL,ZL+"\nstatic inline bool le_(E a, E b) { return a <= b; }\nstatic inline bool lr_(const E& a, const E& b) { return a <= b; }"))
EZ={'0':rp(),'nc':rp(("const E e0 = mk","E e0 = mk")),'ub':rp(("const E e0 = mk('0', cv);","E e0; e0 = mk('0', cv);"))}
LQ="*q < gs.at(gi)"
QQ={'0':rp(),'r':rp((LQ,"gs.at(gi) > *q")),'c':rp((LQ,"(char)*q < gs.at(gi)")),'cc':rp((LQ,"(char)*q < gs.at(gi)"),("*q != gs.at(gi)","(char)*q != gs.at(gi)")),
'p':rp((LQ,"*q < gs.at(gi)"),("const signed char* q = g.my()","const char* q = (const char*)g.my()"))}
if __name__=='__main__':
  ev([(ap(b,HL,rp((DG,DF[d])),EZ[e]),d+e) for d in DF for e in EZ]+[(ap(b,QQ[q]),'q'+q) for q in QQ],out='gw9')
