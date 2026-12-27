# follow.py OUTFILE LOG MAXSCORE: runs greedy on each converted function as uiall3 writes it; ends 3 minutes after the last line
import sys,os,re,time; sys.path.insert(0,'tools/research/menu'); import greedy
from concurrent.futures import ThreadPoolExecutor
src,log,mx=sys.argv[1],sys.argv[2],float(sys.argv[3]); J=int(os.environ.get('J','2')); O=open(log,'a')
done={l.split()[0] for l in open(log)}; sys.argv=['x','build/menu/ug']
def g(a):
    try: r=greedy.run('build/menu/src/%s.cpp'%a)
    except Exception as e: r=(a,9,9,repr(e)[:60].replace(' ','_'))
    O.write(' '.join(map(str,r))+'\n'); O.flush()
last=time.time()
with ThreadPoolExecutor(J) as ex:
    P=[]
    while time.time()-last<180 or any(not p.done() for p in P):
        for l in open(src):
            p=l.split(' | ')
            if len(p)<3 or p[0] in done: continue
            done.add(p[0]); last=time.time()
            try: x=float(p[1])
            except ValueError: continue
            if 0<x<=mx: P.append(ex.submit(g,p[0]))
        time.sleep(4)
