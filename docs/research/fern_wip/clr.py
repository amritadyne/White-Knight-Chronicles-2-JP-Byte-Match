import bat,os,re,sys
S=os.environ['S']
from concurrent.futures import ThreadPoolExecutor
FL={}
for l in open(S+'/best.txt'):
    f=l.split(None,3)
    if len(f)<3: continue
    FL[f[0]]=l
import io,contextlib
for a in open(S+'/b6.txt').read().split():
    p=S+'/best/%s.cpp'%a
    s=open(p).read()
    if not re.search(r'--',s): continue
    fl=['-O3','-fno-strict-aliasing','-fno-exceptions'] if a>'00c7' else ['-O2']
    try: r,D=bat.score(a,[s],fl=fl)
    except Exception as e: continue
    b=io.StringIO()
    with contextlib.redirect_stdout(b):
        try: bat.show(a,D[0],600)
        except Exception: pass
    t=b.getvalue()
    if re.search(r'-clrldi r\d+,r\d+,(32|48|56).*\+clrldi r\d+,r\d+,(32|48|56)',t.replace('\n',' ')): print(a,r,t[:250].replace('\n',' '))
