import sys,fx,bat
from fx import *
a,f=sys.argv[1:3]; s=open(f).read(); s=s[:s.rindex('// as')] if '// as' in s else s
fx.F.clear(); add(a,s); r,O=bat.score(a,[s+'\n// as ._Z1f 0']); print(r)
if r[0]: bat.show(a,O[0],1500)
