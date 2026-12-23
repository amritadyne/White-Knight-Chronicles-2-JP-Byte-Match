import sys,pickle,glob,re; sys.path.insert(0,'tools'); from common import *
S='/tmp/claude-0/s/551377546439/scratchpad/'; Z=load_functions(); m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
U={a:v for a,v in D.items() if '%08x'%a not in m}
print(len(D),len(U))
from collections import Counter
A=Counter(); ex={}
for a,v in U.items():
    d,c=v[0],v[1]
    k=[]
    for x in re.finditer(r'FIELD\((\w+), \(int\)\(.*?, (\d+)\)',c):
        if int(x.group(2))==16: k.append('F16 '+x.group(1))
    for x in re.finditer(r'\(\((\w+)\*\)\(\(char\*\)[^;]*? \+ (\d+)\)\)\[',c):
        if int(x.group(2))%16==0: k.append('IDX16 '+x.group(1))
    for x in set(k): A[x]+=1; ex.setdefault(x,[]).append((Z[a],'%08x'%a))
for k,n in A.most_common(20): print(k,n,sorted(ex[k])[:6])
