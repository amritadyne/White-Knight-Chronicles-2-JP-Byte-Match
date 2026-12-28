import sys; from hv1 import *; import gmk
a,f=sys.argv[1:3]; s=open(f).read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init(a,s); raw(s,n=int(sys.argv[3]) if len(sys.argv)>3 else 0,m=60); i=s.rfind('\n',0,s.find('// as')-2); print(s[i:][:1500])
