
def pad(R,s):
    n=R(range(0,480))
    if n==0: return s
    i=s.index('#include "wkc2.h"')+18
    return s[:i]+f"// Stands in for the declarations of the original's headers: their number decides the order of some operands.\ntemplate <int N> struct header_decls : header_decls<N - 1> {{}};\ntemplate <> struct header_decls<0> {{}};\ntemplate struct header_decls<{n}>;\n"+s[i:]
import os,json
S='/tmp/claude-0/s/551377546439/scratchpad/'
exec(open(S+'g_cc.py').read())
A=os.environ['ADDR']; B=json.load(open(S+'bodies.json'))[A]
def gen(R):
    b=R(B)
    return pad(R,head(R)+('' if b.startswith(('static','struct','extern','//')) else 'extern "C" ')+b.replace(' F(',f' fn_{A}(')+'\n')
