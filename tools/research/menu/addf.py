# addf.py FILE...: add flags on top of a near miss's own; keeps what improves
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
A=['-fno-strict-aliasing','-fno-tree-dominator-opts','-fno-strict-aliasing -fno-tree-dominator-opts','-fno-tree-ter','-fno-gcse','-fno-strict-aliasing -fno-gcse','-fno-tree-dce','-fno-tree-vrp','-fno-tree-ch','-fno-ivopts','-fno-tree-pre','-fno-guess-branch-probability']
def w(f):
    try:
        s=vary.resolve(open(f).read()); m=re.search(r'// flags: (.*)',s); 
        if not m: return
        b=m.group(1).strip(); z=vary.score(s)[0]
        if z>=9: return
        R=[(vary.score(s.replace(m.group(0),'// flags: '+b+' '+a))[0],a) for a in A if a not in b]
        r=min(R); 
        if r[0]<z:
            a=os.path.basename(f)[:8]; t=s.replace(m.group(0),'// flags: '+b+' '+r[1])
            open('build/try/ti/done/%s.cpp'%a if r[0]==0 else 'build/heron/uh/%s.cpp'%a,'w').write(t)
            return a,round(z,3),round(r[0],3),r[1]
    except Exception as e: return f,str(e)[:60]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[1]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,4):
            if r: print(*r,flush=True)
