"""sig.py MAXSCORE [ADDR...]: give each callee in a near miss the parameter list its own matched source has:
drop arguments it doesn't take, use its integer types (pointer -> void*). Greedy over callees."""
import sys,re,os,glob,pickle; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def split(s):
    o=[];d=0;c=''
    for ch in s:
        if ch in '([{<' : d+=1
        if ch in ')]}>' : d-=1
        if ch==',' and d==0: o.append(c.strip()); c=''
        else: c+=ch
    if c.strip(): o.append(c.strip())
    return o
def ty(p):
    p=re.sub(r'=.*','',p).strip()
    if '...' in p: return None
    if '*' in p or '&' in p: return 'void*'
    m=re.match(r'(?:const |volatile )*((?:unsigned |signed )?(?:long long|long|char|short|int)|float|double|bool|[us](?:8|16|32|64))\b',p)
    return m.group(1) if m else None
def sigs():
    f='/tmp/claude-0/sigs.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    ok=set(re.findall(r'(?m)^\s*MATCH\s+(?:0x)?([0-9a-f]{8})',open('build/check.log').read())); D={}
    for p in glob.glob('src/**/*.cpp',recursive=True):
        t=open(p,errors='replace').read()
        for m in re.finditer(r'([\w\*&][\w\s\*&]*?)\s*\bfn_([0-9a-f]{8})\(([^(){};]*)\)\s*(?:throw\(\))?\s*\{',t):
            if ok and m.group(2) not in ok: continue
            P=[ty(x) for x in split(m.group(3)) if x!='void']
            D[m.group(2)]=(m.group(1).split('}')[-1].strip(),P)
    pickle.dump(D,open(f,'wb')); return D
def close(t,i):
    d=0
    for j in range(i,len(t)):
        if t[j]=='(' : d+=1
        elif t[j]==')':
            d-=1
            if d==0: return j
    return -1
def vars_(t,x,P):
    """occurrences of x; rewrite prototypes and calls"""
    out=[]
    for mode in ('n','t'):
        o='';k=0;ch=False
        for m in re.finditer(r'\b(?:fn|stub|ext)_%s\('%x,t):
            if m.start()<k: continue
            i=m.end()-1; j=close(t,i)
            if j<0: return []
            A=split(t[i+1:j]); aft=t[j+1:j+40].lstrip()
            proto=bool(re.search(r'[\w\*&]\s+$|[\*&]\s*$',t[max(0,m.start()-30):m.start()])) and not re.search(r'(return|else|=|\(|,)\s*$',t[:m.start()]) and all(ty(a) or '*' in a or re.match(r'\w+(\s+\w+)?$',a) for a in A) and (aft[:1] in ';{' or aft.startswith('throw') or aft.startswith('__a'))
            B=A[:len(P)]
            if mode=='t':
                if proto: B=[(P[q]+' '+(re.search(r'(\w+)$',a).group(1) if re.search(r'[\*& ]\w+$',a) and not re.match(r'(const )?\w+$',a) and ty(a)!=a else 'p%d'%q)) if q<len(P) and P[q] else a for q,a in enumerate(B)]
                else: B=['(%s)(%s)'%(P[q],a) if P[q] and not a.startswith('(%s)'%P[q]) else a for q,a in enumerate(B)]
            n=', '.join(B)
            if B!=A: ch=True
            o+=t[k:i+1]+n; k=j
        if ch: out.append(o+t[k:])
    return out
def one(j):
    a,p=j; t=open(p).read(); b=b0=sc(t); best=t; S=SG
    if b in (0,9.0): return a,b,b
    for _ in range(2):
        g=False
        for x in dict.fromkeys(re.findall(r'\b(?:fn|stub)_([0-9a-f]{8})\(',best)):
            if x not in S or x==a: continue
            for v in vars_(best,x,S[x][1]):
                z=sc(v)
                if z<b-1e-6: b=z; best=v; g=True
                if z==0: break
        if not g or b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
SG=sigs()
if __name__=='__main__':
    print(len(SG)); mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split()
        if 0<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]): J.append((f[1],f[3]))
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
