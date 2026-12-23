# sr.py OUT.lst: unmatched lifts with a stepped record or a counted loop
import pickle,glob,re,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools')
import forms
from common import load_functions
F=load_functions(); D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
g=[];r=[]
for a,x in D.items():
    if '%08x'%a in m: continue
    try:
        if forms.stepped_records([],x[1]): r.append(a)
        elif forms.guarded_fors(x[1]): g.append(a)
    except Exception as e: print('%08x'%a,repr(e)[:80])
k=lambda a:F[a]; print(len(r),len(g)); open(sys.argv[1],'w').write('\n'.join('%08x'%a for a in sorted(r+g,key=k))+'\n')
