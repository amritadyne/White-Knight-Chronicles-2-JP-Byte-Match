from g7 import *
B0="pf = ps; ps_01051358 = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }"
Q={'0':B0,'a':"pf = ps; ps_01051358 = pf; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }",'b':"ps_01051358 = pf = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }",'c':"pf = ps; ps_01051358 = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); }",
'd':"ps_01051358 = ps; pf = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }",'e':"pf = ps; ps_01051358 = pf; Fb* q_ = (Fb*)pf; q_->inc(); fn_00bb0aa8(q_); }",'f':"pf = ps; ps_01051358 = ps; Fb* q_ = (Fb*)pf; q_->inc(); fn_00bb0aa8(q_); }",'g':"ps_01051358 = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); pf = ps; }",
'h':"pf = ps; ps_01051358 = ps; Lk l2(0); if (pf->m_4 < (u32)-1) ++((Fb*)pf)->m_4; fn_00bb0aa8(pf); }",'i':"const Fb* t_ = ps; pf = t_; ps_01051358 = t_; ((Fb*)t_)->inc(); fn_00bb0aa8(t_); }",'j':"pf = ps; ps_01051358 = pf; ((Fb*)ps)->inc(); fn_00bb0aa8(pf); }"}
PI={'0':rp(),'v':rp(("const Fb* pf = fn_00bb0b1c(&c, i);","Fb* pf = (Fb*)fn_00bb0b1c(&c, i);"),("pf = ps;","pf = (Fb*)ps;"))}
if __name__=='__main__':
  J=[]
  for m in ('0','c','d','e'):
    for q in Q:
      for z in PI:
        try: J.append((ap(b,rp((O1,M[m])) if m!='0' else rp(),rp((B0,Q[q])),PI[z]),m+q+z))
        except KeyError: pass
  ev(J,out='gm8')
