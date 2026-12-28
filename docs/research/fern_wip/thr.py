import re
def thr(t):
  "strlen of wkc2_xstring.h used as throw() in the file body (not in the header)"
  i=t.index('//BODY') if '//BODY' in t else t.index('#include "wkc2_xstring.h"')+len('#include "wkc2_xstring.h"')
  h,b=t[:i],t[i:]
  return h+'\nextern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");\n'+b.replace('fn_00b93984(','sl_(')
