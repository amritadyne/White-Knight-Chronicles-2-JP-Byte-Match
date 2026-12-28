import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n940 import *
b=open(S+'/near2_wd.cpp').read(); INS="      v.insert(o -= *q, 1, ks);\n"; assert INS in b
AL={'0':INS,'a':"      o -= *q; v.insert(o, 1, ks);\n",'b':"      v.insert(o = o - *q, 1, ks);\n",'c':"      { const u32 o_ = (o -= *q); v.insert(o_, 1, ks); }\n",'d':"      { const u32& o_ = (o -= *q); v.insert(o_, 1, ks); }\n",'e':"      { const u32 n_ = 1; v.insert(o -= *q, n_, ks); }\n",'f':"      { E k_ = ks; v.insert(o -= *q, 1, k_); }\n",'g':"      o -= (u32)*q; v.insert(o, 1, ks);\n"}
J=[(b.replace(INS,AL[k]),k) for k in AL]
F="dn_((u32)n);"
for k,x in {'p1':"{ const u32& a_ = n; u32 k_ = a_ + 1; k_++; }",'p2':"{ u32 k_ = n + 1; k_++; }",'p3':"dn_((u32)fd);",'p4':"dn_(k);",'p5':"dn_(a);",'p6':"dn_(1);",'p7':"{ const Bs<E>& a_ = v; u32 k_ = a_.m_n + 1; k_++; }"}.items(): J.append((b.replace(F,x),k))
HO=open(S+'/inc/wkc2_xstring.h').read()
def hd(a,c): assert a in HO,a; return b.replace('#include "wkc2_xstring.h"',HO.replace(a,c))
MV='T::mov(my() + o + n, my() + o, m_n - o);'
for k,x in {'h0':MV,'h1':'{ E* q_ = my() + o; T::mov(my() + o + n, q_, m_n - o); }','h2':'T::mov(my() + (o + n), my() + o, m_n - o);','h3':'T::mov(my() + (n + o), my() + o, m_n - o);','h4':'T::mov(&my()[o + n], &my()[o], m_n - o);','h5':'{ E* const& q_ = my(); T::mov(q_ + o + n, my() + o, m_n - o); }','h6':'{ const u32& o_ = o; T::mov(my() + o_ + n, my() + o, m_n - o); }','h7':'{ const u32& n_ = n; T::mov(my() + o + n_, my() + o, m_n - o); }','h8':'{ E* const& q_ = my() + o; T::mov(q_ + n, my() + o, m_n - o); }'}.items(): J.append((hd(MV,x),k))
if __name__=='__main__': ev(J,out='w_42')
