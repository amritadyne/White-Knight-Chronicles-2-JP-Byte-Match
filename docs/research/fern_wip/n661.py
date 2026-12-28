import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import mkpad,hv
t=open(S+'/mp_0103fdec.cpp').read(); i=t.index('#define XS_MY2'); print(repr(t[:120]))
j=t.index('typedef u16 E;'); t='''#include "wkc2.h"
#define XS_AI __attribute__((always_inline))
#define XS_MY2
#define XS_CPYT
#define XS_CCI
#define XS_QN
#define XS_DTK
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
'''+t[j:]
t=t.replace('#define P1_','/* dead code: only its size counts, against the limit on inlining into one function */\n#define P1_',1)
t=t.replace('u32 n; { int k_','u32 n;\n  /* dead too: shifts the value numbering and with it the operand order of the first comparison */\n  { int k_',1)
t=t.replace('; bool neg',';\n  bool neg').replace('; const E* p',';\n  const E* p').replace(' for (n = 0','\n  for (n = 0').replace(' Bs<E> s(p, n);','\n  Bs<E> s(p, n);\n ').replace(' return putm(','\n  return putm(')
open('build/try/sg_0103fdec.cpp','w').write(t)
