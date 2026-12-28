"""prm.py FILE SECONDS : hill-climb over the order of simple statements in every span between /*<*/ and /*>*/ (statements also move between spans marked /*<s*/ .. /*>s*/ is not done)."""
import sys,random,os,re,time
os.chdir('/home/user/White-Knight-Chronicles-2-JP-Byte-Match'); sys.path.insert(0,'build/heron')
import fast
from concurrent.futures import ThreadPoolExecutor
f=sys.argv[1]; lim=float(sys.argv[2]); J=int(os.environ.get('J','3')); src=open(f).read()
parts=re.split(r'(/\*<\*/.*?/\*>\*/)',src,flags=re.S)
def st(p): return [x.strip()+';' for x in p[5:-5].split(';') if x.strip()]
spans=[st(p) if p.startswith('/*<*/') else p for p in parts]
def mk(s): return ''.join(x if isinstance(x,str) else ' '.join(x) for x in s)
def sc(s):
    o=fast.run(mk(s)); v=[float(x) for x in re.findall(r'(?<![\w.])\d\.\d+',o)]
    return min(v) if v else 9.0
def mk2(s): return "".join(x if isinstance(x,str) else "/*<*/"+" ".join(x)+"/*>*/" for x in s)
idx=[i for i,x in enumerate(spans) if not isinstance(x,str)]
def mut(s):
    s=[x if isinstance(x,str) else list(x) for x in s]
    for _ in range(random.choice((1,1,2,3))):
        l=s[random.choice(idx)]
        if len(l)<2: continue
        if random.random()<.5: a,b=random.sample(range(len(l)),2); l[a],l[b]=l[b],l[a]
        else: x=l.pop(random.randrange(len(l))); l.insert(random.randrange(len(l)+1),x)
    return s
best=sc(spans); cur=spans; cb=best; print('start',best); t0=time.time(); seen={mk(spans)}; n=0; w=time.time()
with ThreadPoolExecutor(J) as ex:
    while time.time()-t0<lim and best>0:
        c=[]
        for _ in range(200):
            m=mut(cur); k=mk(m)
            if k not in seen: seen.add(k); c.append(m)
            if len(c)>=J*2: break
        if not c: cur=mut(mut(cur)); continue
        for s,m in zip(ex.map(sc,c),c):
            n+=1
            if s<cb or (s==cb and random.random()<.5) or random.random()<.01: cur,cb=m,s
            if s<best: best=s; w=time.time(); open(f+'.best','w').write(mk2(m)); print(n,best,flush=True)
        if time.time()-w>25: cur=spans if not os.path.exists(f+'.best') else cur; w=time.time()
print('end',n,best)
