# list-shape ctor pair 00de6108/00de6380 with the bounds kinds
from hv1 import *; import itertools
s=open(S+'/best/00de6108.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00de6108',s); J=[(s,'0')]
i=s.index('  for (int i = 0; i < m_68.size()'); print(s[max(0,i-900):i][:1200]); print(re.findall(r'extern[^;]*g_h\b[^;]*;',s)); raw(s,n=0,m=40)
