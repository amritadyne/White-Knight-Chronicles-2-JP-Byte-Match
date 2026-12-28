from iu2 import *
s=open(S+'/hp/iug.cpp').read(); init('00e7ca30',s)
A='if (!sp) { sp = nk(); } dst = sp;'; nsx=re.search(r'if \(!sp\) .*?dst = sp;',s).group(0)
open(S+'/hp/iuk5.cpp','w').write(s.replace(nsx,A))
