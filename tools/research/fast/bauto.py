"""bauto.py [-t SECS] ADDR=FILE...|ADDR...: random source mutations scored in batches (bat.py). Start: FILE, or auto.pkl's pool."""
import os,re,sys,random,pickle,time
import bat,auto,sweep
S=auto.S
def m_eq(s):
    L=list(re.finditer(r'(?<=[( !])((?:\*)?\w+(?:(?:->|\.)\w+)*) (==|!=) ((?:\*)?\w+(?:(?:->|\.)\w+)*)(?=[ );&|])',s))
    if not L: return
    m=random.choice(L); return s[:m.start()]+'%s %s %s'%(m[3],m[2],m[1])+s[m.end():]
def m_like(s):
    L=list(re.finditer(r'\b(un)?likely\(',s)); L=[m for m in L if '#define' not in s[s.rfind('\n',0,m.start())+1:m.start()]]
    r=random.random()
    if L and r<.5:
        m=random.choice(L); return s[:m.start()]+'('+s[m.end():]
    L=list(re.finditer(r'\b(if|while) \(',s))
    if not L: return
    m=random.choice(L); d=0
    for i in range(m.end()-1,len(s)):
        d+=(s[i]=='(')-(s[i]==')')
        if d==0: break
    return s[:m.end()]+random.choice(('unlikely(','likely('))+s[m.end():i]+')'+s[i:]
TY=['bool','char','u8','int','u32','s8']
def m_lty(s):
    L=list(re.finditer(r'(?<![\w>*])(bool|char|u8|s8|int|u32) (?=\w+(?: =|;|\)|,))',s))
    if not L: return
    m=random.choice(L); return s[:m.start(1)]+random.choice([t for t in TY if t!=m[1]])+s[m.end(1):]
def m_refarg(s):
    L=list(re.finditer(r'(?<=[(, ])(\w+\*+) (\w+)(?=[,)])',s)); L=[m for m in L if 'inline' in s[s.rfind('\n',0,m.start())+1:m.start()] and 'extern' not in s[s.rfind('\n',0,m.start())+1:m.start()]]
    if not L: return
    m=random.choice(L); return s[:m.start()]+random.choice(['%s& %s','%s const& %s','%s const %s'])%(m[1],m[2])+s[m.end():]
def m_copy(s):
    # a second name for a pointer parameter, used for some of its uses
    L=[m for m in auto.FN.finditer(s) if re.search(r'\w+\* (\w+)',m[2])]
    if not L: return
    m=random.choice(L); a,b=auto.fnbody(s,m); t,x=random.choice(re.findall(r'(\w+\*) (\w+)',m[2])); y=x+'_%d'%random.randrange(100); bd=s[a:b]
    p=random.random()
    bd=re.sub(r'(?<![\w>.])%s\b(?!_)'%x,lambda q:y if random.random()<p else x,bd)
    return s[:a]+'%s %s = %s; '%(t,y,x)+bd+s[b:]
def m_ret(s):
    # if (C) { A } at a function's end <-> if (!C) return; A
    L=list(re.finditer(r'(?<=[;{] )if \(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\) \{ ',s))
    if not L: return
    m=random.choice(L); d=1; i=m.end()
    while i<len(s) and d: d+=(s[i]=='{')-(s[i]=='}'); i+=1
    if re.match(r'\s*\}\s*\n',s[i:]): return s[:m.start()]+'if (!(%s)) return; '%m[1]+s[m.end():i-1]+s[i:]
MU=auto.MU+[(m_eq,3),(m_like,3),(m_lty,3),(m_refarg,2),(m_copy,2),(m_ret,1)]
MF=[f for f,w in MU for _ in range(w)]
def mut(s):
    for _ in range(random.choice((1,1,1,2,2,3,4))):
        r=random.choice(MF)(s)
        if r and r!=s: s=r
    return s
def run(a,base,T,sig=None):
    t=time.time(); r,D=bat.score(a,base); P=sorted(zip(r,base),key=lambda x:x[0]); b0=P[0][0]; seen=set(base); k=0; stall=0
    if b0>=999: print(a,'base does not compile',getattr(bat.comp,'err','')[:200]); return
    while time.time()-t<T and P[0][0]>0:
        c=[]
        for _ in range(2000):
            if len(c)>=120: break
            q=mut(random.choice(P[:1]*2+P)[1])
            if q not in seen: seen.add(q); c.append(q)
        if not c: break
        r,D=bat.score(a,c); k+=len(c); o=P[0][0]
        P=sorted(P+[(x,s) for x,s in zip(r,c) if x<999],key=lambda x:(x[0],len(x[1])))
        # keep some variety: at most 6 per score
        n={};Q=[]
        for x,s in P:
            n[x]=n.get(x,0)+1
            if n[x]<=6: Q.append((x,s))
        P=Q[:24]
    open('%s/keep/bat_%s.cpp'%(S,a),'w').write(P[0][1]); print(a,b0,'->',P[0][0],k,flush=True)
    if P[0][0]==0:
        z=[s for x,s in P if x==0][:6]; full=[]
        for i,s in enumerate(z):
            s2=s if 'stub_any();\n' in s else sweep.EX+s
            if '// as' not in s2 and sig: s2+='\n// as ._Z1f%s %s\n'%(sig,a)
            x=sweep.one((a,870+i,'',re.sub(r'^'+re.escape(sweep.EX),'',s2)))
            full.append(x[0])
            if x[0]==0: open(S+'/hkok/%s.cpp'%a,'w').write(s2); print('KEPT',a,flush=True); return
        import pad
        if pad.solve(a,z[0]): return
        print(a,'batch 0, full',full,flush=True); open('%s/keep/bat0_%s.cpp'%(S,a),'w').write(z[0])
    elif P[0][0]<12: r,D=bat.score(a,[P[0][1]]); bat.show(a,D[0],600)
if __name__=='__main__':
    A=sys.argv[1:]; T=60
    if A[0]=='-t': T=float(A[1]); A=A[2:]
    random.seed(int(os.environ.get('SEED','1')))
    st=pickle.load(open(auto.ST,'rb')) if os.path.exists(auto.ST) else {}
    if A==['pool']: A=[a for a,v in sorted(st.items(),key=lambda x:x[1]['pool'][0][0]) if a!='00b89b98' and int(a,16)>=0xa1ff20 and not os.path.exists(S+'/hkok/%s.cpp'%a)]
    for x in A:
        a,_,f=x.partition('=')
        base=[open(f).read()] if f else [s for _,s in st[a]['pool']]
        try: run(a,base,T)
        except Exception as e: print(a,'ERR',repr(e)[:200],flush=True)
