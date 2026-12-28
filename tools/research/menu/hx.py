"""hx.py MAXSCORE [ADDR...]: evaluate earlier: name a member read or a nested call before its own statement, or before the `if` around it."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def close(t,i):
    d=0
    for j in range(i,len(t)):
        if t[j]=='(' : d+=1
        elif t[j]==')':
            d-=1
            if d==0: return j
    return -1
def start(t,i,b):
    """start of the statement holding position i"""
    d=0;j=i-1
    while j>b:
        c=t[j]
        if c==')': d+=1
        elif c=='(':
            d-=1
        elif c in ';{}' and d<=0: return j+1
        j-=1
    return b
def var(t,n):
    b=max(t.rfind('fn_@A('),t.rfind('D_@A::D_@A('),0); b=t.find('{',b)+1; out=[]
    if not b: return out
    H=[]
    for m in re.finditer(r'(?<![\w>.&])(?:\w+(?:->|\.)\w+(?:(?:->|\.)\w+)*)(?![\w(\[]|->|\.| [-+*/|&^]?= | ?\+\+| ?--)',t[b:]): H.append((b+m.start(),b+m.end()))
    for m in re.finditer(r'(?<![\w>.])(?:fn|stub)_[0-9a-f]{8}\(',t[b:]):
        j=close(t,b+m.end()-1)
        if j>0: H.append((b+m.start(),j+1))
    for i,j in H:
        s=start(t,i,b); E=t[i:j]
        if t[s:i].strip()=='' and t[j:j+1]==';': continue
        P=[s]
        pre=t[b:s].rstrip()
        if pre.endswith('{'):
            q=start(t,b+len(pre)-1,b); P.append(q)
        for q in P:
            if t[q:q+60].lstrip().startswith('else') or 'case ' in t[q:i]: continue
            out.append(t[:q]+' __typeof__(%s) hx%d_ = %s; '%(E,n,E)+t[q:i]+'hx%d_'%n+t[j:])
            if t.count(E,b)>1 and q!=s: out.append(t[:q]+' __typeof__(%s) hx%d_ = %s; '%(E,n,E)+t[q:].replace(E,'hx%d_'%n))
    return out[:200]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(3):
        n=b
        for x in var(best,r):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split()
        if float(os.environ.get('LO','0'))<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]): J.append((f[1],f[3]))
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
