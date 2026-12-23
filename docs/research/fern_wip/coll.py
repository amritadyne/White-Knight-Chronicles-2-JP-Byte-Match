# collects the source variants of every family script, one process per module
import subprocess,os,pickle,sys,glob,re
S=os.environ['S']
if len(sys.argv)>1:
    m=__import__(sys.argv[1]); 
    pickle.dump(dict(getattr(m,'F',{})),open(f'{S}/coll/{sys.argv[1]}.pkl','wb')); sys.exit()
os.makedirs(S+'/coll',exist_ok=True)
from concurrent.futures import ThreadPoolExecutor
ms=[os.path.basename(p)[:-3] for p in glob.glob(S+'/[a-z][0-9]*.py')]
ms=[m for m in ms if '__main__' in open(f'{S}/{m}.py').read() and m not in ('l1','l3','l7','l8','l9')]
def r(m): 
    try: return m,subprocess.run([sys.executable,S+'/coll.py',m],capture_output=True,text=True,timeout=90).returncode
    except Exception as e: return m,str(e)[:50]
print([x for x in ThreadPoolExecutor(3).map(r,ms) if x[1]])
have={os.path.basename(p)[:8] for p in glob.glob(S+'/hkok/*.cpp')}
A={}
for p in glob.glob(S+'/coll/*.pkl'):
    for k,v in pickle.load(open(p,'rb')).items():
        if k in have or not v or not isinstance(v[0],tuple): continue
        A.setdefault(k,[]).extend((os.path.basename(p)[:-4]+l,s) for l,s in v if isinstance(s,str))
print({k:len(v) for k,v in A.items()}); pickle.dump(A,open(S+'/coll/all.pk','wb'))
