import oe5,oe3; from oe3 import *
src5=[x[1] for x in oe5.F['00ad7ef0']]; src9=[]
import od9; src9=od9.R
F.clear()
RS=set(re.search(r'static inline bool rm\(.*\n',s)[0] for s in src5)|set(src9)
base=open(os.environ['S']+'/keep/b536c.cpp').read() if 'os' in globals() else open('/tmp/claude-0/s/551377546439/scratchpad/keep/b536c.cpp').read()
base=base[base.index('#include "wkc2'):]; base=base[base.index('#include "wkc2',5):] if base.count('#include "wkc2')>1 else base
base=re.sub(r'// as .*\n?','',base)
for r in sorted(RS):
  C('00ad536c','P1TP1X',re.sub(r'static inline bool rm\(.*\n',lambda m:r,base))
if __name__=='__main__':
    r=par('00ad536c',F['00ad536c'],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:16])
