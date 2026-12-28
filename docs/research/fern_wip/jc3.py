from hv1 import *; import gmk
s=open(S+'/hp/jc0.cpp').read(); init('00d11f88',s)
i=s.index('struct stub_W'); print(s[i:][:1500])
