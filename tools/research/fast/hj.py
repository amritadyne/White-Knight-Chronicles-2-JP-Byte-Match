# hj.go(addr, sym, body, opts, secs[, more addrs]): joint sampling for a Havok function; the found match goes to hkok/ADDR.cpp
import json,os,random,time,re,sys,subprocess,collections,bat
from concurrent.futures import ThreadPoolExecutor
from hk0 import HK
S=os.environ['S']; FL=['-O3','-fno-strict-aliasing','-fno-exceptions']
_n=bat.norm
def norm(L,start=None):
    "TLS: the linked local-exec pair and GCC's initial-exec pair read the same"
    out=[re.sub(r'>(addi (r\d+),(r\d+),-(?:28104|28092)|add (r\d+),(r\d+),r13)$','>TLS',t) for t in _n(L)]
    for i,t in enumerate(out):
        m=re.match(r'addis (r\d+),r13,',t)
        if m:
            r=m[1]; out[i]='addis %s,r13,TLS'%r
            for k in range(i+1,len(out)):
                q=re.match(r'addi (r\d+),%s,-(?:28104|28092)$'%r,out[k])
                if q:
                    out[k]='addi %s,%s,TLS'%(q[1],r)
                    if q[1]==r: break
                    continue
                q=re.match(r'(lwz|stw) (r\d+),-?\d+\(%s\)$'%r,out[k])
                if q: out[k]='%s %s,TLS(%s)'%(q[1],q[2],r); break
            continue
        m=re.match(r'add (r\d+),(r\d+),r13$',t); q=re.match(r'(lwz|stw)x (r\d+),(r\d+),r13$',t)
        if m or q:
            r=m[2] if m else q[3]
            for k in range(i-1,-1,-1):
                if out[k] in ('lwz %s,X(r2)'%r,'addis %s,r13,TLS'%r): out[k]='addis %s,r13,TLS'%r; break
            out[i]='addi %s,%s,TLS'%(m[1],r) if m else '%s %s,TLS(%s)'%(q[1],q[2],r)
    return out
bat.norm=norm
class Perm(list):
    "an option that is an order of statements: starts as given, moves one or two at a time"
    def mut(self,v):
        L=v.split('\x01')
        for _ in range(random.choice((1,1,1,2,2,4))):
            x=L.pop(random.randrange(len(L))); L.insert(random.randrange(len(L)+1),x)
        return '\x01'.join(L)
    def first(self): return '\x01'.join(self)
def sub(x,c):
    for _ in range(9):
        y=re.sub(r'@\{(\w+)\}',lambda m:c[m[1]].replace('\x01',' '),x)
        if y==x: break
        x=y
    return x
def final(a,src,sym,more=(),quick=False):
    "real check, with padding when needed"
    from pad import pads
    src=bat.PRE+src
    for ks,kd in (((0,),('d',)),(range(1,41),('d','f')))[:1 if quick else 2]:
        L=[src] if len(ks)==1 else pads(src,ks,kd)
        def one(x):
            i,s=x; f='build/try/hf_%s_%d.cpp'%(a,i); open(f,'w').write(s+'\n// as %s %s\n'%(sym,a))
            r=subprocess.run([sys.executable,'tools/try.py',f]+FL,capture_output=True,text=True); return ('MATCH' in r.stdout,r.stdout.strip()[-90:]+r.stderr[-200:],s)
        with ThreadPoolExecutor(4) as p: R=list(p.map(one,enumerate(L)))
        for ok,m,s in R:
            if ok: open(S+'/hkok/%s.cpp'%a,'w').write('// flags: -O3 -fno-strict-aliasing -fno-exceptions\n'+s+''.join('\n// as %s %s'%(y,z) for y,z in [(sym,a)]+list(more))+'\n'); print('KEPT',a,more); return True
        if not quick: print(a,'final',R[0][1])
    return False
def go(a,sym,B,o,T=40,more=(),hk=HK,seed=0):
    o=dict(o); g=lambda c:sub(hk+B,c); ks=[k for k in o if len(o[k])>1]; v0=lambda k: o[k].first() if isinstance(o[k],Perm) else o[k][0]
    while len(ks)<2: k='_%d'%len(ks); o[k]=['','']; ks.append(k)
    cur={k:v0(k) for k in o}; jf=S+'/keep/hj_%s.json'%a
    if os.path.exists(jf): cur.update({k:v for k,v in json.load(open(jf)).items() if v in o.get(k,[]) or (isinstance(o.get(k),Perm) and sorted(v.split('\x01'))==sorted(o[k]))})
    bat.comp.err=''; w='\n// as '+sym+' '+a; bat.CUR[0]='fn_'+a
    r,D=bat.score(a,[g({k:v0(k) for k in o})+w],fl=FL)
    if r[0]>=999: print(a,'first variant:',bat.comp.err)
    tls=fz=nz=0; best=None; random.seed(seed or int(time.time())); t=time.time(); Q=[]; seen=set(); D0=None
    while time.time()-t<T:
        B_=[]; tries=0
        while len(B_)<120 and tries<1500:
            tries+=1; c=dict(cur)
            for k in random.sample(ks,min(len(ks),random.choice((1,1,1,2,2,3,random.randint(1,len(ks)))) if (best is not None and random.random()<.8) else len(ks))): c[k]=o[k].mut(c[k]) if isinstance(o[k],Perm) else random.choice(o[k])
            h=tuple(c.values())
            if h in seen: continue
            seen.add(h); B_.append(c)
        if best is None: B_.insert(0,dict(cur))
        if not B_: break
        r,D=bat.score(a,[g(c)+w for c in B_],n=12,fl=FL); Q+=r; i=min(range(len(B_)),key=lambda j:r[j])
        if best is None or r[i]<best: best=r[i]; D0=D.get(i); cur=B_[i]; json.dump(cur,open(jf,'w')); open(S+'/keep/hj_%s.cpp'%a,'w').write(g(cur)+w)
        elif r[i]==best: cur=B_[i]
        if best==0 and not fz and final(a,g(cur),sym,more): return 0
        if best==0: fz=1
        if best in (2,4) and not tls and 'TLS' in str(D0): 
            tls=1
            if final(a,g(cur),sym,more): return 0
        if best==0:
            for j in [j for j in range(len(B_)) if r[j]==0 and j!=i][:16]:
                nz+=1
                if final(a,g(B_[j]),sym,more,True): return 0
            if nz>60: break
    print(a,'best',best,{k:o[k].index(cur[k]) for k in ks if not isinstance(o[k],Perm)},sorted(collections.Counter(Q).items())[:5],sum(x>=999 for x in Q),len(Q))
    if D0: bat.show(a,D0,int(os.environ.get('SH','1200')))
    return best
