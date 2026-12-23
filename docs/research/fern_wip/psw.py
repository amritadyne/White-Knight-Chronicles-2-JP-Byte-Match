import sys,pickle,re; sys.path.insert(0,'tools'); import lift
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,S)
from pad import *
r,b=pickle.load(open(S+'ps.pkl','rb'))
done=set(int(m[1],16) for m in re.finditer(r'MATCH \.?fn_([0-9a-f]{8})',open('/home/user/land/build/check.log').read()))
J={}
for a,v in r.items(): J[a]=(a,v[-1])
for a,v in b.items():
    if v[0]<=int(sys.argv[1]): J.setdefault(a,(a,v[-1]))
J={a:v for a,v in J.items() if a not in done}
print(len(J),flush=True)
ks=sorted(J); D={}
for i in range(0,len(ks),30):
    d,_=sweep({k:J[k] for k in ks[i:i+30]},range(0,480,1))
    D.update({k:(0,1,t[1]) for k,t in d.items()})
    pickle.dump(D,open(S+'psw.pkl','wb')); print(i,len(D),[f'{k:08x}' for k in d],flush=True)
