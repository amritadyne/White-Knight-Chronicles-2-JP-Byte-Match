from iu2 import *
s=open(S+'/hp/iu4.cpp').read(); init('00e7ca30',s); O=O_(s)
for i,l in enumerate(O):
  if re.search(r'r(20|25|17)\b',l): print(i,l)
print(); 
for i,l in enumerate(gmk.TG):
  if re.search(r'r(24|18)\b',l): print(i,l)
