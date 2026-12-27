# unmatched functions in a range with size limits, minus gm files: un.py LO HI MIN MAX
import sys,os,glob
sys.path.insert(0,'tools')
from check import load_functions
F=load_functions(); S=os.environ['S']
M={l[:8] for l in open('build/check.log') if ' MATCH ' in l}
for l in open(S+'/m_land14.txt'): M.add(l.strip()[:8])
import re
for f in glob.glob(S+'/gm/*.cpp')+[x for x in glob.glob(S+'/rtok/*.cpp') if 'near' not in x]: 
    M|=set(re.findall(r'// as \S+ ([0-9a-f]{8})',open(f).read()))
lo,hi,a,b=int(sys.argv[1],16),int(sys.argv[2],16),int(sys.argv[3]),int(sys.argv[4])
r=[x for x in sorted(F) if lo<=x<hi and a<=F[x]<=b and '%08x'%x not in M]
print(len(r),' '.join('%08x:%d'%(x,F[x]) for x in r))
