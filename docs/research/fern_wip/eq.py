import pickle,glob,re,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools'); import forms
from common import load_functions
F=load_functions(); D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
r=[a for a,x in D.items() if '%08x'%a not in m and forms.equalities(x[1])]
r.sort(key=lambda a:F[a]); print(len(r)); open(S+'eq.lst','w').write('\n'.join('%08x'%a for a in r)+'\n')
