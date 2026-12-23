# form.py OUT FORMFILE FUNC ADDRFILE|- [LO HI]: apply FUNC to each lifted function, compile all variants, report best per function vs lifted
# FUNC(decls, code) or FUNC(decls, code, calls) -> [(decls, code[, calls])]
import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad')
from lab import *
import inspect
P.__dict__['lift_mod']=lift
for f in sys.argv[2].split(','):
    if f!='-': exec(open(f).read(),P.__dict__)
FORM=eval(sys.argv[3],P.__dict__)
NA=len(inspect.signature(FORM).parameters)
def go(a):
    r=lifted(a)
    if not r: return a,[]
    d,c,k=r
    P._CUR=a
    fs=[(x+(k,))[:3] for x in (FORM(d,c) if NA==2 else FORM(d,c,k))]
    return a,[file_text([],k,[(a,d,c)])]+[file_text([],kk,[(a,dd,cc)]) for dd,cc,kk in fs] if fs else []
if __name__=='__main__':
    todo,F=undone(int(sys.argv[5]) if len(sys.argv)>5 else 0,int(sys.argv[6]) if len(sys.argv)>6 else 1<<30)
    if sys.argv[4]!='-':
        ks={int(x.split()[0],16) for x in open(sys.argv[4]) if x.strip()}; todo=[a for a in todo if a in ks]
    o=Original(); T={}; seen=set()
    with multiprocessing.Pool(4,initializer=init) as p:
        for a,ts in p.imap(go,todo,chunksize=8):
            for i,t in enumerate(ts): 
                if (a,t) in seen: continue
                seen.add((a,t)); T[f'{a:08x}_{i}']=t
    n=len({k[:8] for k in T}); print(n,'functions',len(T),'variants',flush=True)
    best={}; err=collections.Counter(); ks=list(T); ef=open(sys.argv[1]+'.err','w')
    for c in range(0,len(ks),6000):
        part={k:T[k] for k in ks[c:c+6000]}
        for k,r in P.compile_texts(part,{k:P.flags_at(int(k[:8],16)) for k in part}).items():
            a,i=k[:8],int(k[9:])
            if isinstance(r,str):
                e=re.search(r'error: (.*)',r); err[re.sub(r"'[^']*'",'X',e.group(1)) if e else 'crash']+=1; ef.write(k+' '+(e.group(1) if e else 'crash')+'\n'); continue
            s=score(r,int(a,16),o,F)
            if s: best.setdefault(a,{})[i]=s
    up=eq=dn=0; hits=[]
    with open(sys.argv[1],'w') as f:
        for a,b in sorted(best.items()):
            v={i:s for i,s in b.items() if i}
            if not v: continue
            i=max(v,key=lambda i:(v[i][0]==100,v[i][1],v[i][0])); b0=b.get(0,(0,0,'?'))
            f.write(f'{a} {F[int(a,16)]} {b0[1]:.1f} -> {v[i][1]:.1f} {v[i][0]:.1f} #{i} {v[i][2]}\n')
            up+=v[i][1]>b0[1]; eq+=v[i][1]==b0[1]; dn+=v[i][1]<b0[1]
            if v[i][0]==100: hits.append(a)
    os.makedirs('build/try/v',exist_ok=True)
    print('better',up,'same',eq,'worse',dn,'MATCH',len(hits),' '.join(hits[:8])); print(err.most_common(5))
    open(sys.argv[1]+'.hits','w').write('\n'.join(hits)+'\n')
