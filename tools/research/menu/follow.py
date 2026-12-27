# follow.py OUTFILE LOG MAXSCORE: runs greedy on each converted function as uiall3 writes it; ends 3 minutes after the last line
import sys,os,re,time; sys.path.insert(0,'tools/research/menu'); import greedy
from concurrent.futures import ThreadPoolExecutor
src,log,mx=sys.argv[1],sys.argv[2],float(sys.argv[3]); J=int(os.environ.get('J','2')); O=open(log,'a')
done={l.split()[0] for l in open(log)}; sys.argv=['x','build/menu/ug']
def g(a):
    q='build/menu/ug/%s.cpp'%a; q=q if os.path.exists(q) else 'build/menu/src/%s.cpp'%a
    if os.path.exists('build/try/ti/done/%s.cpp'%a): return
    try: r=greedy.run(q)
    except Exception as e: r=(a,9,9,repr(e)[:60].replace(' ','_'))
    O.write(' '.join(map(str,r))+'\n'); O.flush()
B={}
for fn in ('build/menu/greedy.log','build/menu/gb.log',src):
    for l in open(fn):
        q=l.split(' | ') if '|' in l else l.split()
        try: B[q[0]]=min(B.get(q[0],9),float(q[1 if '|' in l else 2]))
        except Exception: pass
last=time.time()
with ThreadPoolExecutor(J) as ex:
    P=[]
    while time.time()-last<180 or any(not p.done() for p in P):
        for l in sorted(open(src),key=lambda l: B.get(l[:8],9)):
            p=l.split(' | ')
            if len(p)<3 or p[0] in done: continue
            done.add(p[0]); last=time.time()
            try: x=min(float(p[1]),B.get(p[0],9))
            except ValueError: continue
        
            if 0<x<=mx: P.append(ex.submit(g,p[0]))
        time.sleep(4)
