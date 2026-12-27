import re
from fx import *
s=re.sub(r'\n// as.*','',open(S+'/keep/x3c88.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
i=s.index('bool e = unl'); j=s.index('if ((at &&'); FF='return fail(t, o, o, 0x80010707); '
m=re.match(r'if \((\(at && .*?\))\) return',s[j:])[1]; r2=s[s.index('return fn_00ad2178',j):]
N='unlikely(unlikely(path == 0) || unlikely(*path == 0))'
L=[]
for N in (N,N.replace('*path','*(const u8*)path')):
  for x in ('if (%s) F if (unlikely(d == 0)) F','if (%s || unlikely(d == 0)) F'): L.append(s[:i]+x.replace('%s',N).replace('F',FF)+s[j:])
  L.append(s[:i]+'if (%s || unlikely(d == 0) || %s) F'.replace('F',FF)%(N,m)+r2)
  L.append(s[:i]+'if (%s) F if (unlikely(d == 0)) F if (at) { if (at->fl & 0x3000) { if (fn_00acf180(at->fl & 0x3000) > 1) F if ((at->fl & 0x1000) && at->a32 == 0) F } } '.replace('F',FF)%N+r2)
add('00ad3c88',L); run(60)
