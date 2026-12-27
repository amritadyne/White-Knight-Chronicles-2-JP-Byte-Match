import sys,re,os
from fx import *
for a in sys.argv[1:]: add(a,[re.sub(r'\n// as.*','',open(S+'/keep/tw_%s.cpp'%a).read())])
sys.argv=sys.argv[:1]; run(10)
