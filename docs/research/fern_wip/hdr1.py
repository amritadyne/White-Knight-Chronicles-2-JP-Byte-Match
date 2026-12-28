import os,re; S=os.environ['S']; p='include/wkc2_xstring.h'; t=open(p).read()
a='  void tidy(bool built = false, u32 n = 0) {\n'; assert t.count(a)==1 and 'XS_TDW' not in t
t=t.replace(a,a+'#ifdef XS_TDW  /* dead code: the last choice for inlining */\n    u32 q_ = n; '+''.join('q_ = q_ * %d + 1; '%(i+3) for i in range(20))+'\n#endif\n')
b='#else\n  Bs(u32 n, E c) { tidy(); assigng(n, c); }\n'; assert t.count(b)==1
t=t.replace(b,'#elif XS_FILLG == 3  /* the same with a dead call to the inline one */\n  Bs(u32 n, E c) { T::tidy(this, false, 0); if (n == (u32)-2) tidy(); assigng(n, c); }\n'+b).replace('XS_FILLG 2: _Tidy called too */','XS_FILLG 2 and 3: _Tidy called too */')
open(p,'w').write(t)
import sys; sys.path.insert(0,S); import n781; from n781 import *
OQ['j']=OO.replace('FILLG 1','FILLG 3')+'#define XS_DTJ\n#define XS_TDW\n#define XS_TIDY_CALL\n'
open(S+'/t6.cpp','w').write(AI(ch('a','1','0','j',295)))
