import pickle,glob,re,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools'); import forms
from common import load_functions
F=load_functions(); D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
r=[]
for a,x in sorted(D.items(),key=lambda t:F[t[0]]):
    if '%08x'%a in m or F[a]>260 or not re.search(r'for \(;;\)|\bdo \{',x[1]): continue
    if forms.guarded_fors(x[1]) or forms.peeled_searches([],x[1]) or forms.stepped_records([],x[1]) or forms.shared_latches(x[1]): continue
    r.append(a)
print(len(r)); open(S+'lp.lst','w').write('\n'.join('%08x'%a for a in r)+'\n')
for a in r[int(sys.argv[1]):int(sys.argv[2])]:
    t=D[a][1]; print('== %08x %d'%(a,F[a])); print('\n'.join(l for l in t.split('\n') if not re.match(r'^    [\w ]+\*? \w+;$',l))[:1100])
