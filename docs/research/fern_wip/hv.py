"variants of wkc2_xstring.h inlined into a source: hv(src) -> [(src, note)]"
import re,itertools
H=open(__import__('os').environ['S']+'/xs_frozen.h').read(); inc='#include "wkc2_xstring.h"'
NAMES='fn_00bbfff0 fn_00b9148c fn_00bbfd74 fn_00b93984 fn_00b90ec8'.split()
def thr(h,names):
  for n in names: h=re.sub(r'(extern "C" [^\n;]*\b%s\([^;\n]*\))( throw\(\))?;'%n,r'\1 throw();',h)
  return h
def cpyname(): return re.findall(r'static \w+\*? cpy\([^\n]*',H)
OPT={'t':lambda h:thr(h,['fn_00bbfff0','fn_00b9148c']),'c':lambda h:thr(h,re.findall(r'cpy\([^)]*\) *\{ *(?:return )?(?:\([^)]*\))?(fn_\w+)',h)),'l':lambda h:thr(h,['fn_00bbfd74','fn_00b93984']),
 'm':lambda h:h.replace('  E* my() { return BUF <= m_r ? u.p : u.b; }','  E* my() { return m_r < BUF ? u.b : u.p; }'),'k':lambda h:h.replace('const E* my() const { return BUF <= m_r ? u.p : u.b; }','const E* my() const { return m_r < BUF ? u.b : u.p; }')}
def hv(src,opts='tclmk'):
  o=[]
  for r in range(len(opts)+1):
    for c in itertools.combinations(opts,r):
      h=H
      for x in c: h=OPT[x](h)
      o.append((src.replace(inc,h),''.join(c) or '0'))
  return o
