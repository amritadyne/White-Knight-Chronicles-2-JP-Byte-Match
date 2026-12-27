import os; S=os.environ['S']; exec(open(S+'/x118.py').read().split("a='00e79f70'; best")[0])
import itertools
a='00e79f70'; fr=[0,4,24,28,32,36,44]; O=[]
# all interleavings: function pointers in field order variants, zeros placed as a block; 48 anywhere
Z=[[8,12,16,20,40],[20,40,8,12,16],[40,8,12,16,20],[8,12,16],[20,8,12,16,40]]
F=[[4,0,44,24,28,32,36],[0,4,44,24,28,32,36],[0,44,24,28,32,36,4],[44,0,24,28,32,36,4],[0,24,28,32,36,44,4],[4,0,24,28,32,36,44],[0,4,24,28,32,36,44]]
seen=set()
for f in F:
  for i in range(8):
    for z in ([20,40,8,12,16],[40,8,12,16,20],[8,12,16,20,40],[20,8,12,16,40]):
      for j in (0,1,2,3,7,13):
        o=f[:i]+z+f[i:]; o.insert(min(j,len(o)),48); 
        if tuple(o) not in seen: seen.add(tuple(o)); O.append(o)
print(len(O)); r=[]
for i in range(0,len(O),60): x,d=bat.score(a,[src(a,o,()) for o in O[i:i+60]]); r+=x
z=sorted(range(len(r)),key=lambda i:r[i])[:5]; print([(r[i],O[i]) for i in z])
if r[z[0]]==0:
    for a in FN: print(kp.keep(a,src(a,O[z[0]],())))
