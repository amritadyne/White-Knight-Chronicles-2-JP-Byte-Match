# queue.py HOURS: for every address in bodies.json: save an exact version to ok/, climb over class variants and padding for the close ones
import sys,os,json,time,subprocess; sys.path.insert(0,'tools'); sys.path.insert(0,'tools/research')
S='/tmp/claude-0/s/551377546439/scratchpad/'
from beam import *
F=load_functions(); o=Original(); tries={}
def score(T):
    r=compile_texts({k:t for k,(a,t) in T.items()},{k:P.flags_at(a) for k,(a,t) in T.items()}); D={}
    for k,x in r.items():
        a,t=T[k]; D[k]=9e8
        if isinstance(x,str): continue
        ob=Object(x)
        for nm,sec,st,sz in ob.functions():
            if nm==f'.fn_{a:08x}':
                v=R.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); D[k]=0 if v[2] else v[0]
    return D
END=time.time()+3600*float(sys.argv[1]); seen={}
while time.time()<END and not os.path.exists(S+'qstop'):
    try: B=json.load(open(S+'bodies.json'))
    except Exception: time.sleep(5); continue
    H=open(S+'cc_head2.txt').read(); H3=H.replace('u32 fn_000769b4(hasher* h, ','u32 fn_000769b4(u32 h, ').replace('fn_000769b4(&g_hasher, s','fn_000769b4((u32)&g_hasher, s'); T={}
    for a,l in B.items():
        if os.path.exists(S+f'ok/{a}.cpp'): continue
        for i,b in enumerate(l):
            t=H+('' if b.startswith(('static','struct','extern','//')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n'
            for j,t in enumerate((t,t.replace(H,H3))):
                if seen.get(t) is None: T[f'{a}_{i}_{j}']=(int(a,16),t)
    if T:
        for k,s in score(T).items():
            a=k[:8]; seen[T[k][1]]=s
            if s==0: open(S+f'ok/{a}.cpp','w').write(T[k][1])
    best={}
    for a,l in B.items():
        if os.path.exists(S+f'ok/{a}.cpp'): continue
        for b in l:
            t=H+('' if b.startswith(('static','struct','extern','//')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n'
            for t in (t,t.replace(H,H3)):
                if t in seen: best[a]=min(best.get(a,9e9),seen[t])
    c=sorted((tries.get(a,0),s,a) for a,s in best.items() if s<=130 and tries.get(a,0)<6)
    if not c: time.sleep(20); continue
    n,s,a=c[0]; tries[a]=n+1; out=S+f'ok/tmp_{a}.cpp'
    r=subprocess.run(['python3',S+'climb.py',a,S+'g_fn.py',out,str(0.7*(n+1))],env={**os.environ,'ADDR':a},capture_output=True,text=True).stdout.strip().split('\n')[-1]
    if r.startswith('end 0'): os.rename(out,S+f'ok/{a}.cpp')
    print(a,int(s),'->',r,len([1 for x in os.listdir(S+'ok') if len(x)==12]),flush=True)
