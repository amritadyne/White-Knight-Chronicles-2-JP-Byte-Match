from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
for a in ('00cb8570','00cb86e0'):
  s=open(K%a).read()
  m=re.search(r'void Mp::rm.*',s).group(0); print(m[:900])
