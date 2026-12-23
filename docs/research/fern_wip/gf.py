import pickle,glob,re,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools')
import forms
from common import load_functions
F=load_functions(); D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
r=[]
for a,x in D.items():
    if '%08x'%a in m: continue
    try:
        if forms.guarded_fors(x[1]): r.append(a)
    except Exception as e: print('%08x'%a,repr(e)[:80])
r.sort(key=lambda a:F[a]); print(len(r)); open(S+'gf.lst','w').write('\n'.join('%08x'%a for a in r))
