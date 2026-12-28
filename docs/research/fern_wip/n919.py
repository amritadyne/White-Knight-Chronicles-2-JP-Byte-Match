import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n918 import *
HD=open(S+'/inc/wkc2_xstring.h').read()
def inl(s,ct): 
  h=HD.replace('  Bs() { tidy(); }','  Bs() { tidy(); }\n  XS_AI Bs(int) { %s }'%ct,1); return s.replace('#include "wkc2_xstring.h"',h,1).replace('  Bs<E> sy;','  Bs<E> sy(0);')
CTS={'0':'tidy();','bn':'m_r = BUF-1; u.b[0] = 0; m_n = 0;','nb':'m_r = BUF-1; m_n = 0; u.b[0] = 0;','rnb':'m_n = 0; u.b[0] = 0; m_r = BUF-1;','bnr':'u.b[0] = 0; m_n = 0; m_r = BUF-1;','brn':'u.b[0] = 0; m_r = BUF-1; m_n = 0;','nrb':'m_n = 0; m_r = BUF-1; u.b[0] = 0;'}
if __name__=='__main__':
  J=[(inl(b(),CTS[c]),n+c) for c in CTS for n,b in (('d',b3),('n',b4))]
  grp(ev(J,top=2,out='w_19'))
  show(J[2][0]);show(J[3][0])
