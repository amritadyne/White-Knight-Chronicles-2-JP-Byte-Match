# gn.py FORM OUT.lst: unmatched functions whose best near state (or lift) the form changes
import pickle,glob,re,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools')
from beam import *
import beam
F_=load_functions(); m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
D={}
for i in glob.glob(S+'lat*.pkl'): D.update({a:(99999,'',*v) for a,v in pickle.load(open(i,'rb')).items()})
for a,v in pickle.load(open(S+'sm.near','rb')).items(): v1=v[1]; D[a]=(v[0],*(v1 if len(v1)>3 else ('',*v1)))
P._worker_init(); beam._W.update(P._W); r=[]
for a,v in D.items():
    if '%08x'%a in m or v[0]==0: continue
    fn=getattr(F,sys.argv[1],None) or getattr(P,sys.argv[1])
    if beam._apply(fn,v[2],v[3],v[4],a): r.append(a)
r.sort(key=lambda a:(D[a][0],F_[a])); print(len(r)); open(sys.argv[2],'w').write('\n'.join('%08x'%a for a in r)+'\n')
