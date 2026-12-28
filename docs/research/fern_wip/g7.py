from g6 import *
b=ap(b,H['a']); O1="*p = new Ct_01051358; return 2;"
M={'a':"{ const Fb* q_ = new Ct_01051358; *p = q_; } return 2;",'b':"{ const Fb* q_ = *p; q_ = new Ct_01051358; *p = q_; } return 2;",'c':"{ Fb* const q_ = new Ct_01051358; *p = q_; } return 2;",'d':"{ Ct_01051358* const q_ = new Ct_01051358; *p = q_; } return 2;",
'e':"{ Ct_01051358* q_ = new Ct_01051358; if (q_ == 0) *p = 0; else *p = q_; } return 2;",'f':"{ *p = (const Fb*)(const Ct_01051358*)new Ct_01051358; } return 2;",'g':"*p = new Ct_01051358((u32)0); return 2;",'h':"{ const Cb_01051358* q_ = new Ct_01051358; *p = q_; } return 2;",'i':"{ const Fb*& r_ = *p; r_ = new Ct_01051358; } return 2;"}
CT="Ct_01051358(u32 n = 0) : Cb_01051358(n) { init(Li(\"C\")); }"
N={'0':rp(),'l':rp((CT,"Ct_01051358(u32 n = 0) : Cb_01051358(n) { Li l(\"C\"); init(l); }"))}
K2={'0':rp(),'a':K['a'],'b':K['b'],'c':K['c']}
if __name__=='__main__':
  ev([(ap(b,rp((O1,M[m])),N[n],K2[k]),m+n+k) for m in M for n in N for k in K2],out='gm7')
