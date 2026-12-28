import bat,os,re
from swd import *
S=os.environ['S']; h=open(S+'/inc/wkc2_gstring.h').read(); g=open(S+'/gs2.h').read()
if 'GS_TIDY_CALL' not in h:
    l="  static void tidy(Bs<char>* t, bool built, u32 n) throw() __asm__(\"fn_00c2eef4\");\n"; assert l in g
    anchor=g[:g.index(l)].rstrip('\n').split('\n')[-1]+'\n'; assert h.count(anchor)==1
    h=h.replace(anchor,anchor+l)
    old=h[h.index('  Bs(const Bs& s, Inl) {'):h.index('  ~Bs() { tidy(true); }\n')+len('  ~Bs() { tidy(true); }\n')]
    new=g[g.index('#ifdef GS_TIDY_CALL\n  void tidyo'):g.index('#else\n  Bs(const E* q)')]
    h=h.replace(old,new+'#else\n'+old+'#endif\n').replace('   GS_AI:','   GS_TIDY_CALL: constructors and the destructor call _Tidy (fn_00c2eef4).\n   GS_AI:',1)
    open(S+'/inc/wkc2_gstring.h','w').write(h)
p=open(S+'/pb4.cpp').read(); v=p[p.index('template <class T> struct Vec {'):p.index('template <class T> void Vec<T>::insert_n')]
print(v)
