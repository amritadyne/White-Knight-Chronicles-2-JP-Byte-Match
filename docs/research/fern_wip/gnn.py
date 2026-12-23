# gnn.py FORMS OUT : unmatched functions whose lift the forms change (all lat pickles), by size
import sys,pickle,glob,re; sys.path.insert(0,'tools'); from common import *; import forms as F, permute as P
S='/tmp/claude-0/s/551377546439/scratchpad/'; Z=load_functions(); m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
L=[]
for a,v in D.items():
    if '%08x'%a in m: continue
    for f in sys.argv[1].split(','):
        try:
            if getattr(F,f)(v[0],v[1]): L.append(a); break
        except Exception as e: pass
L.sort(key=lambda a:Z[a]); open(sys.argv[2],'w').write('\n'.join('%08x'%a for a in L)+'\n'); print(len(L),[sum(Z[a]<=n for a in L) for n in (128,256,400,600,1000)])
