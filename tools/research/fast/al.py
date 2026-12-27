"""al.py FILES: climb over aliases of parameters: a second local copy of a parameter (`T* z = p;`) used from some use on, up to some use, or at one use only"""
import re,os,sys,bat,time
S=os.environ['S']; MX=int(os.environ.get('MX','90')); fl=os.environ.get('FL','-O2').split(); TL=float(os.environ.get('TL','30'))
def muts(s):
    h=max(s.rfind(' f('),s.rfind('*f(')); m=re.search(r'\bf\(([^)]*)\) \{',s[h:])
    if not m: return []
    b0=h+m.end(); e=s.rfind('}'); body=s[b0:e]; out=[]
    n=len(re.findall(r'\bzz\d_ =',body))
    if n>1: return []
    for P in m[1].split(','):
        q=re.match(r'\s*(.*?[\s*&])(\w+)$',P)
        if not q or '&' in q[1]: continue
        T,p=q[1].strip(),q[2]; z='zz%d_'%n
        U=[u for u in re.finditer(r'(?<![\w.>])%s\b(?!\s*\()'%re.escape(p),body)]
        if len(U)<2 or len(U)>40: continue
        def rep(ix):
            r=body
            for u in reversed([U[i] for i in ix]): r=r[:u.start()]+z+r[u.end():]
            return s[:b0]+' %s %s = %s;'%(T,z,p)+r+s[e:]
        k=len(U); st=[]
        for j in range(k): st.append(tuple(range(j,k)))
        for j in range(1,k): st.append(tuple(range(j)))
        for j in range(k): st.append((j,))
        out+=[rep(x) for x in dict.fromkeys(st)]
    return out
if __name__=='__main__':
  for f in sys.argv[1:]:
    s=open(f).read(); a=re.search(r'// as \S+ ([0-9a-f]{8})',s)[1]; t0=time.time()
    try:
      r,_=bat.score(a,[s],fl=fl); b0=b=r[0]
      if b==0 or b>MX: continue
      for rd in range(2):
        V=muts(s)
        if not V: break
        r,_=bat.score(a,V,fl=fl); k=min(range(len(r)),key=lambda i:r[i])
        if r[k]>=b: break
        b=r[k]; s=V[k]
        if b==0 or time.time()-t0>TL: break
    except Exception as x: print(a,repr(x)[:80]); continue
    if b<b0:
      open(S+('/rtok/%s.cpp' if b==0 else '/rtok/near_%s.cpp')%a,'w').write(s); print(a,b0,'->',b,flush=True)
