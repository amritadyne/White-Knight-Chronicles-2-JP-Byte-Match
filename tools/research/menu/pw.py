# pw.py OUT FILE...: a pointer stepped beside the loop index is an element of an array; tables defined in this file (no extern)
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary,arr
from loops import bal
from concurrent.futures import ThreadPoolExecutor
def gdef(s,only=None):
    n=0
    def f(m):
        nonlocal n
        if only and m[2]!=only: return m[0]
        n+=1; return m[1]+m[2]+m[3]
    t=re.sub(r'\bextern (?!"C")((?:\w+ )+\**)(g_\w+)((?:\[\w*\])?;)',f,s)
    t=re.sub(r'(g_\w+)\[\];',lambda m:m[1]+'[64];',t) if n else t
    return t,n
def walk(s):
    n=0
    for m in list(re.finditer(r'\b(v\d+) = \(char\*\)\((?:\(char\*\)(s) \+ (\d+)|&(g_\w+)(?:\.f_([0-9a-f]+))?)\); ',s)):
        v=m[1]; q=s.find(m[0])
        if q<0: continue
        rest=s[q+len(m[0]):]
        L=re.match(r'for \(((?:LT|int|s64) )?(\w+) = (?:\(\w+\)\()?0\)?; [^;]*; (?:\2\+\+|\+\+\2)\) \{',rest)
        if not L: continue
        e=bal(rest,L.end()-1,'{','}'); body=rest[L.end():e]
        S=re.search(r' ?\b%s = \(char\*\)\(\(char\*\)%s \+ (\d+)\);'%(v,v),body)
        if not S or body[S.end():].strip(): continue
        K=int(S[1]); B=body[:S.start()]; base=m[2] or '&'+m[4]; off=int(m[3]) if m[3] else int(m[5] or '0',16)
        ok=True
        def f(x):
            nonlocal ok
            z=arr.SZ.get(x[1])
            if not z or K%z or (off+int(x[2]))%z: ok=False; return x[0]
            return 'ARR(%s, %d, %d, %s, %s)'%(x[1],K,off+int(x[2]),base,L[2])
        B2=re.sub(r'\bFIELD\((\w+), %s, (\d+)\)'%v,f,B)
        if re.search(r'\b%s\b'%v,B2):      # the address itself passed on
            B2=re.sub(r'(?<![\w.>])(?:\(char\*\))?%s\b'%v,'((char*)%s + %d + %s * %d)'%(base,off,L[2],K),B2)
        if not ok or re.search(r'\b%s\b'%v,rest[e:]): continue
        s=s[:q]+rest[:L.end()]+B2+rest[e:]; n+=1
    if n and 'struct AR ' not in s:
        u=s.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1; s=s[:u]+arr.T+s[u:]
    return s,n
def forms(s):
    R=[]; t,n=walk(s)
    if n: R.append(('pw',t)); 
    d,k=gdef(s)
    if k: R.append(('gdef',d))
    G=sorted(set(re.findall(r'\bextern (?!"C")(?:\w+ )+\**(g_\w+)(?:\[\w*\])?;',s)))
    if len(G)>1:
        for g_ in G[:8]: R.append(('gdef_'+g_[-2:],gdef(s,g_)[0]))
    if n and k:
        R.append(('pw+gdef',gdef(t)[0]))
        for g_ in G[:8]:
            if re.search(r'&%s\b'%g_,t): R.append(('pw+gdef_'+g_[-2:],gdef(t,g_)[0]))
    return R
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; F=forms(s)
    if not F: return None
    z0=vary.score(s)[0]; z,n,t=min(((vary.score(t)[0],n,t) for n,t in F),key=lambda q:q[0])
    if z<z0:
        o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(t)
    return a,z0,z,n
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    if r: print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
