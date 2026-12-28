"""lp.py OUTDIR LIST: loop ends (`i < 8` -> `i != 8`, 0039ed20) and small parameters
taken as u32 and narrowed inside (`u32 k_) { u8 k = k_;`: clrlwi at the entry)."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0

def one(a):
    p=None
    for d in ('uh','uk'):
        q='build/heron/%s/%s.cpp'%(d,a)
        if os.path.exists(q): p=q; break
    if not p: return a,None,None,''
    s=open(p).read(); b=b0=sc(s)
    if b>=9 or b==0: return a,b,b,''
    best=s; done=[]
    def nd(t): return max(t.find('fn_@A('),t.find('D_@A::D_@A('),0)
    def tr(t,n):
        nonlocal b,best
        if t==best or b==0: return
        z=sc(t)
        if z<b-1e-6: b=z; best=t; done.append(n); return True
    h=nd(best)
    tr(best[:h]+re.sub(r'(for \([^;]*; ?\w+) < (\w+;)',r'\1 != \2',best[h:]),'all!=')
    n=len(re.findall(r'for \([^;]*; ?\w+ < ',best[h:]))
    for k in range(min(n,6)):
        h=nd(best); ms=list(re.finditer(r'for \([^;]*; ?\w+ (<) ',best[h:]))
        if k<len(ms): m=ms[k]; tr(best[:h+m.start(1)]+'!='+best[h+m.end(1):],'!=%d'%k)
    h=nd(best); e=best.find(')',h); ps=re.findall(r'\b(u8|u16|s16|s8|bool) (\w+)',best[h:e])
    for ty,nm in ps:
        for w in ('u32','int'):
            h=nd(best); e=best.find(') {',h)
            if e<0: break
            sg=best[h:e]; t=best[:h]+re.sub(r'\b%s %s\b'%(ty,nm),'%s %s_'%(w,nm),sg)+') { %s %s = %s_;'%(ty,nm,nm)+best[e+3:]
            if tr(t,'%s:%s'%(nm,w)): break
    if ps and b>0:
        h=nd(best); e=best.find(')',h); sg=best[h:e]
        tr(best[:h]+re.sub(r'\b(u8|u16|s16|s8|bool) (?=\w)','int ',sg)+best[e:],'intparams')
    if b<b0:
        os.makedirs(OUT,exist_ok=True); open(OUT+'/'+a+'.cpp','w').write(best)
        if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
        open(p,'w').write(best)
    return a,b0,b,' '.join(done)
if __name__=='__main__':
    OUT=sys.argv[1]; L=open(sys.argv[2]).read().split()
    with Pool(int(os.environ.get('N','3'))) as P:
        for r in P.imap_unordered(one,L):
            if r[1] is None: continue
            print(*r,'EXACT' if r[2]==0 and r[1]>0 else ('better' if r[2]<r[1] else ''),flush=True)
