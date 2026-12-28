from co36 import *
import sys; sys.argv=["x","1","0"]
from co33 import LN
TL={'w':('static inline void fn2_(Bs<E>& s, u32 c) { s.resize(c); }\n','fn2_(s, c);'),'wi':('static inline void fn2_(Bs<E>& s, int c) { s.resize(c); }\n','fn2_(s, c);'),'wr':('static inline void fn2_(Bs<E>& s, const int& c) { s.resize(c); }\n','fn2_(s, c);'),
'x':('','if (s.m_n >= (u32)c) s.erase(c); else s.appendi(c - s.m_n, E());'),'y':('','if ((u32)c <= s.m_n) s.erase(c); else s.appendi((u32)c - s.m_n, E());'),'z':('','{ u32 c_ = c; if (c_ <= s.m_n) s.erase(c); else s.appendi(c_ - s.m_n, E()); }'),'v':('','{ u32 c_ = c; if (s.m_n < c_) s.appendi(c_ - s.m_n, E()); else s.erase(c); }'),'u':('','{ const u32 c_ = c; const int d_ = c; if (c_ <= s.m_n) s.erase(d_); else s.appendi(c_ - s.m_n, E()); }')}
def m37(a,q,i,e,t,lo,x,tl,o='t',r='J',d=1,ln='0',ap='0',xe=None):
  s=m24(a,q,i,e,t,'g',o=o,r=r,d=d)
  g=LPS['g'].split('@@')[0]
  if lo=='r':
    T=TT['Z'+a+q].replace('@',C).replace('const u32& k = ','const %s& k = '%TY[t[3]]).replace('u32 k = ','%s k = '%TY[t[3]])
    old=LPS['g'].replace('@@',T); assert old in s; s=s.replace(old,LPS['r'].replace('@@',T))
  s=s.replace(LL[0].replace('@',EX[e][0]),LN[ln].replace('@',EX[e][0])).replace(A0,AP[ap]).replace(ER,XF[x])
  h,b=TL[tl]; j=s.rindex('s.resize(c);'); s=s[:j]+b+s[j+12:]; return s.replace('Bs<E> fn_0104ebb4(',h+'Bs<E> fn_0104ebb4(')
if __name__=='__main__':
  from co33 import LN
  J=[]
  for a in '15q':
   for q in 'ab':
    for e in (0,1):
     for lo in 'gr':
      for x in '0i':
       for tl in TL:
         for o in ('t',):
           J.append((m37(a,q,'0',e,'uiii',lo,x,tl,o=o),a+q+str(e)+lo+x+'_'+tl+'_'+o))
  print(len(J)); runj2(J,top=26)
