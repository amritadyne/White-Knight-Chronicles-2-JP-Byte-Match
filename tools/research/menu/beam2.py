# beam2.py LOG FILE...: two steps at a time: for drafts where no single form helps, the best W candidates (worse than the draft allowed) are varied once more
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import greedy,vary,fast,hashlib
from concurrent.futures import ThreadPoolExecutor
W=int(os.environ.get('W','6')); MAXN=int(os.environ.get('MAXN','2500')); O=open(sys.argv[1],'a')
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]; seen={s}; n=0; path=''
    if os.path.exists('build/try/ti/done/%s.cpp'%a) or z>=9: return a,z0,z,'skip'
    best=(z,'',s); front=[(z,'',s)]
    for depth in range(4):
        C=[]
        for q0,p,b in front:
            for k,t in greedy.forms(b,a,fast.run(b,True),q0):
                if t in seen or n>=MAXN: continue
                seen.add(t); n+=1; q=vary.score(t)[0]
                if q>=9: continue
                C.append((q,p+'+'+k,t))
                if q==0: break
            if C and min(C,key=lambda c:c[0])[0]==0: break
        if not C: break
        C.sort(key=lambda c:c[0]); imp=C[0][0]<best[0]
        if imp: best=C[0]
        if best[0]==0: break
        if not imp and depth>=1: break
        # different scores first: equal ones are mostly the same code
        front=[];sc={}
        for c in C:
            if sc.get(c[0],0)>=(2 if c[0]!=z0 else 1) or c[0]>max(best[0]*2,.06): continue
            sc[c[0]]=sc.get(c[0],0)+1; front.append(c)
            if len(front)>=W: break
        if not front: break
    z,path,b=best
    if z<z0: open(('build/try/ti/done/' if z==0 else 'build/menu/ug/')+a+'.cpp','w').write(b)
    return a,z0,z,path,n
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    O.write(' '.join(map(str,r))+'\n'); O.flush()
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
