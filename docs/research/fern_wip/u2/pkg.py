import os,re;S=os.environ['S']; import bat; from swd import *; import subprocess
te=open(S+'/te5.cpp').read(); A='__attribute__((always_inline)) '
i=te.index('\nextern "C" { void* fn_000f3574')
h=te[:i]; t=te[i:]
h=h[h.index('#ifndef XSG_H'):]
h=re.sub(r'#ifdef XS_TIDY_CALL.*?(#else\n(.*?))?#endif\n',lambda m:m[2] or '',h,flags=re.S)
h=re.sub(r'#if defined\(XS_TIDY_CALL\).*?#endif\n','',h,flags=re.S)
h=re.sub(r'  static Bs<char>& replace\(.*?\n','',h)
h=h.replace('XSG_H','WKC2_GSTRING_H').replace(A,'GS_AI ').replace('#define GS_GROW growi\n#endif','#define GS_GROW growi\n#endif\n#ifndef GS_AI\n#define GS_AI\n#endif')
c0=h.index('/* basic_string'); c1=h.index('*/',c0)+2
h=h[:c0]+'''/* The game's std::string (basic_string<char> of the SDK's C++ library) and the
   library's exceptions, as the code at 0xbd0000-0xc12000 uses them ("// flags: -O2").
   GS_GROW: growi (growth inlined) or grow (call of fn_00bdf238) in assign.
   GS_AI: __attribute__((always_inline)) where a large function inlines everything. */'''+h[c1:]
assert h.rstrip().endswith('#endif')
open(S+'/inc/wkc2_gstring.h','w').write(h)
k=t.index('struct Val {'); t=t[:k]
t=t.replace('    It erase(It w);','    GT_ERASE_AI It erase(It w);')
t='''#ifndef WKC2_GTREE_H
#define WKC2_GTREE_H
/* The red-black tree behind std::map/std::set, with the counted references
   (Ref<N>) it holds, for insert and erase. GT_ERASE_AI: always_inline where
   erase is inlined in its caller. */
#include "wkc2_gstring.h"
#ifndef GT_ERASE_AI
#define GT_ERASE_AI
#endif
'''+t.rstrip()+'\n#endif\n'
open(S+'/inc/wkc2_gtree.h','w').write(t)
Q=S+'/qout/'; F={}
F['00bdf238']='#include "wkc2_gstring.h"\nextern "C" int fn_00bdf238(Ss* s, u32 n, bool trim) { return s->growi(n, trim); }\n'
a=open(S+'/asn.cpp').read(); print(a[-600:])
for x,p in (('00be71bc','invalid bitset<N> position'),('00bd8940','invalid bitset<N> position'),('00c22314','invalid bitset<N> position')):
    F[x]='#include "wkc2_gstring.h"\nextern "C" void fn_%s() { throw std::out_of_range("%s"); }\n'%(x,p)
V='struct Val_%s { int k; Ref<%d> r; Val_%s(const Val_%s& o) : k(o.k), r(o.r) {} };\n'
for x in ('00be5108','00be68a8'):
    F[x]='#define GS_GROW grow\n#include "wkc2_gtree.h"\n'+V%(x,1,x,x)+'typedef Tree<Val_%s, Alloc<3> > T_;\ntemplate T_::It T_::insert(bool left, T_::Node* w, const Val_%s& v);\n'%(x,x)
F['00be5730']='#define GS_GROW grow\n#include "wkc2_gtree.h"\n'+V%('00be5730',2,'00be5730','00be5730')+'typedef Tree<Val_00be5730, Alloc<3> > T_;\ntemplate T_::It T_::erase(T_::It w);\n'
F['00be3954']='#define GS_AI __attribute__((always_inline))\n#include "wkc2_gtree.h"\n'+V%('00be3954',1,'00be3954','00be3954')+'typedef Tree<Val_00be3954, Alloc<3> > T_;\ntemplate T_::It T_::erase(T_::It w);\n'
F['00c04eac']='#define GS_GROW grow\n#define GT_ERASE_AI __attribute__((always_inline))\n#include "wkc2_gtree.h"\n'+V%('00c04eac',2,'00c04eac','00c04eac')+'typedef Tree<Val_00c04eac, Alloc<3> > T_;\nstruct Own_c04eac { T_ t; GT_ERASE_AI void drop(T_::It n) { t.erase(n); } };\nextern "C" void fn_00c04eac(Own_c04eac* o, T_::It n) { o->drop(n); }\n'
F['00bd7d40']='#define GS_AI __attribute__((always_inline))\n#define GT_ERASE_AI __attribute__((always_inline))\n#include "wkc2_gtree.h"\n'+V%('00bd7d40',2,'00bd7d40','00bd7d40')+'typedef Tree<Val_00bd7d40, Alloc<3> > T_;\nstruct Own_bd7d40 { int a, b; T_ t; GS_AI void drop(u32 n) { t.erase(*(T_::It*)&n); } };\nextern "C" void fn_00bd7d40(Own_bd7d40* o, T_::It n) { o->drop(*(u32*)&n); }\n'
import swd
for x,s in F.items():
    n={'00be5108':'E6insert','00be68a8':'E6insert','00be5730':'E5erase','00be3954':'E5erase'}.get(x,'fn_'+x)
    r=compf(n,8,s,['-O2','-I'+S+'/inc']); print(x,bat.sc(bat.target(x),r[1]) if r[1] else ERR,r[0]); open(Q+'sg_%s.cpp'%x,'w').write(s)
