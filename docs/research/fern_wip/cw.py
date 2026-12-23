import pickle,glob,re,sys,collections
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools')
from common import load_functions
F=load_functions(); D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
r=[]
for a,x in D.items():
    if a in m: continue
    c=x[1]
    k=0
    for q in re.finditer(r'(?m)^( +)(v\d+) = \((?:void\*|u32)\)\((\w+->f_\w+)\);',c):
        if re.search(rf'(?m)^ +{re.escape(q.group(3))} = \((?:u32|void\*)\)\((?:\(char\*\))?{re.escape(q.group(3))} \+ \d+\);',c) and re.search(rf'FIELD\((?:u32|float), {q.group(2)}, \d+\) = ',c): k+=1
    if k: r.append((F[a],a,k))
r.sort(); print(len(r)); print(collections.Counter(a>>16 for _,a,_ in r).most_common(8)); print(['%08x:%d:%d'%(a,z,k) for z,a,k in r[:24]])
open(S+'cw.lst','w').write('\n'.join('%08x'%a for _,a,_ in r)+'\n')
