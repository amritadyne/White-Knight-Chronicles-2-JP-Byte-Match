"""scan.py FORM[,FORM..] : apply forms (chained, each optional) to the cached lifts, score, save exact ones"""
import sys,os; names=sys.argv[1].split(','); only=[int(x,16) for x in sys.argv[2:]]; OUT=os.environ['S']+'/scan_'+names[0]
sys.argv=['x']; exec(open(os.environ['S']+'/tf.py').read().split('for w in sys.argv')[0])
V=pickle.load(open(os.environ['S']+'/lifts.pkl','rb')); todo=[]
for a,r in V.items():
    if r is None or only and a not in only: continue
    cur=[('',*r)]
    for n in names:
        MV=int(os.environ.get("MV","8"))
        new=[]
        for k,d,c,cs in cur: new+=[(f'{k} {n}{i}',*x) for i,x in enumerate(beam._apply(getattr(F,n,None) or getattr(P,n),d,c,cs,a)[:8])]
        cur+=new
    todo+=[(a,k,d,c,cs) for k,d,c,cs in cur if k]
print(len({t[0] for t in todo}),'functions',len(todo),'shapes',flush=True)
ex={}; best={}
for i in range(0,len(todo),240):
    T={}
    for j,(a,k,d,c,cs) in enumerate(todo[i:i+240]):
        try: T[str(j)]=file_text([],cs,[(a,d,c)])
        except Exception: pass
    r=compile_texts(T,{j:P.flags_at(todo[i+int(j)][0]) for j in T})
    for j,x in r.items():
        a,k,d,c,cs=todo[i+int(j)]
        s=beam._score((j,x,a))[1] if not isinstance(x,str) else None
        if s:
            best[a]=min(best.get(a,(9e9,)),(0 if s[1] else s[0],s[2],k))
            if s[1]: ex.setdefault(a,(d,c,cs))
pickle.dump(ex,open(OUT+'.pkl','wb'))
print('exact',len(ex),' '.join('%08x'%a for a in sorted(ex)))
print(' '.join(f'{a:08x}:{int(v[0])}/{v[1]}' for a,v in sorted(best.items(),key=lambda z:z[1][:2]) if v[0])[:2500])
