# ptype.py ADDR...: retry near misses with pointer/reference parameters typed as u32 / u64 (casts back inside the body)
import os,re,sys,subprocess,itertools; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
import bat
def split(p):
    o=[];d=0;c=''
    for ch in p:
        if ch in '(<': d+=1
        if ch in ')>': d-=1
        if ch==',' and d==0: o.append(c.strip()); c=''
        else: c+=ch
    if c.strip(): o.append(c.strip())
    return o
def sym(src,short,pid):
    f='build/try/pt_%s.cpp'%pid; open(f,'w').write(bat.PRE+src); o=f[:-4]+'.o'
    r=subprocess.run([bat.B+'bin/ppu-lv2-g++','-c','-maltivec','-Iinclude']+os.environ['FL'].split()+[f,'-o',o],capture_output=True,text=True)
    if r.returncode: os.path.exists(f) and os.remove(f); return None,r.stderr
    n=subprocess.run([bat.B+'bin/ppu-lv2-nm',o],capture_output=True,text=True).stdout; os.remove(f); os.remove(o)
    k=[l.split()[-1] for l in n.splitlines() if ' T ' in l and l.split()[-1].startswith('.')]
    k=[x for x in k if re.search(short,x)]
    return (k[0] if len(k)==1 else None),str(k)
def var(s):
    L=s.rstrip().split('\n'); j=max(i for i,l in enumerate(L) if l.startswith('// as'))
    b=j-1; h=L[b]; m=re.match(r'([^(){}]*?)((?:\w+::)*[~\w]+)\(',h)
    if not m: return
    i=m.end();d=1
    while d: d+={'(':1,')':-1}.get(h[i],0); i+=1
    P=split(h[m.end():i-1]); rest=h[i:]; nm=m[2]; k=rest.find('{')
    if k<0 or '~' in nm: return
    old=h[m.end():i-1]; short=nm.split('::')[-1]
    for q,p in enumerate(P):
        mm=re.match(r'(.*?)([&*])\s*(\w+)$',p)
        if not mm: continue
        T,r,x=mm[1].strip(),mm[2],mm[3]
        for t,c in (('u32',''),('u64','(u32)')):
            N=list(P); N[q]='%s %s_'%(t,x); np=', '.join(N)
            pre=' %s%s %s = %s(%s*)%s%s_;'%(T,r,x,'*' if r=='&' else '',T,c,x)
            nl=h[:m.end()]+np+')'+rest[:k+1]+pre+rest[k+1:]
            pr='\n'.join(L[:b])
            if '::' in nm:
                c0=pr.count(short+'('+old+')')
                if c0!=1:
                    # declaration may leave out names
                    continue
                pr=pr.replace(short+'('+old+')',short+'('+np+')')
            yield (q,t),pr+'\n'+nl+'\n',short
def go(a):
    s=open(S+'/keep/hj_%s.cpp'%a).read(); G=[]
    for key,src,short in var(s) or []:
        y,e=sym(src,r'\d+%s[EPRKjylis]|%s[EPRKjyxlisvfb]'%(short,short),a)
        if y: G.append((key,src+'// as %s %s\n'%(y,a)))
    if not G: return a,None,[]
    r0,_=bat.score(a,[s],w=1); r=[]
    for g in G:
        q,_=bat.score(a,[g[1]],w=1); r.append(q[0])
    k=min(range(len(r)),key=lambda i:r[i])
    if r[k]<r0[0]: open(S+'/pt_%s.cpp'%a,'w').write(G[k][1])
    return a,r0[0],[(g[0],x) for g,x in zip(G,r)]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    A=sys.argv[1:]
    with ProcessPoolExecutor(4) as p:
        for a,r0,r in p.map(go,A):
            if r and min(x for _,x in r)<r0: print(a,r0,sorted(r,key=lambda t:t[1])[:3],flush=True)
            elif os.environ.get('V'): print(a,r0,r)
