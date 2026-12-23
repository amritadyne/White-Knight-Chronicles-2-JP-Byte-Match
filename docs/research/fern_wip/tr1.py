import os,pickle,glob,re,sys
S=os.environ['S']
from pure import pure
have={os.path.basename(p)[:8] for p in glob.glob(S+'/hkok/*.cpp')}
A={}
def ld(p):
    try: return pickle.load(open(p,'rb')).items()
    except EOFError: return ()
def mt(p):
    q=S+'/'+os.path.basename(p)[:-4]+'.py'; return os.path.getmtime(q) if os.path.exists(q) else 0
for p in sorted(glob.glob(S+'/coll/*.pkl'),key=mt):
    for k,v in ld(p):
        if not isinstance(k,str) or k in have or not isinstance(v,list) or not v or not isinstance(v[0],tuple): continue
        for x in v:
            if len(x)>1 and isinstance(x[1],str) and '// as' in x[1]: A.setdefault(k,{})[x[1]]=os.path.basename(p)[:-4]+x[0]
def tbf(s):
    m=re.search(r'struct Bf \{',s)
    if not m or 'struct Al' in s: return None
    i=m.start(); d=0
    for j in range(m.end()-1,len(s)):
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0: break
    body=s[i:j+2]
    b='template <class C_> '+re.sub(r'\bBf\b','Bf_',body)+'\ntypedef Bf_<char> Bf;'
    return s[:i]+b+s[j+2:]
def V(s):
    s=s.replace('extern "C" int fn_00bc97a0','extern "C" int fn_00bc97a0')
    a=pure(s); r=[('',s)]
    if a!=s: r.append(('P',a))
    t=tbf(a)
    if t: r.append(('T',t))
    return r

if __name__=='__main__':
    import sweep
    from concurrent.futures import ThreadPoolExecutor
    done=set(open(S+'/m_now.txt').read().split())
    lo,hi=(sys.argv+['0','200'])[1:3]
    ks=sorted(k for k in A if k not in done)
    print(len(ks),'functions')
    sweep.flags(['-O3'])
    for k in ks[int(lo):int(hi)]:
        # base score of every variant, then the transforms on the best six
        L=[(l,s) for s,l in A[k].items()]
        if len(L)>60: L=L[-60:]
        try:
            with ThreadPoolExecutor(4) as p: r=sorted(p.map(sweep.one,[(k,i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
        except Exception as e: print(k,'err',e); continue
        if not r or r[0][0]>130: print(k,r[0][0] if r else None,'-'); continue
        b=r[0][0]; D={l:s for l,s in L}; W=[]
        for x in r[:6]:
            for t,s in V(D[x[1]])[1:]: W.append((x[1]+t,s))
        if not W: print(k,b,'no transform'); continue
        with ThreadPoolExecutor(4) as p: q=sorted(p.map(sweep.one,[(k,100+i,l,s) for i,(l,s) in enumerate(W)]),key=lambda x:x[0])
        if min(b,q[0][0])==0: sweep.keep((q if q[0][0]==0 else r)[0][2],k)
        print(k,b,'->',q[0][0],q[0][1],'MATCH' if q[0][0]==0 else '',flush=True)
