"""iv.py MAXSCORE [ADDR...]: turns a guard round: `if (C) { A; return x; } B; return y; }` becomes `if (!C) { B; return y; } A; return x; }`,
at every level; the scheduler ranks equal instructions by source position, so the order decides what is hoisted (00767774). N= workers, LO=."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def close(t,i,a='{',b='}'):
    d=0
    for j in range(i,len(t)):
        d+=(t[j]==a)-(t[j]==b)
        if d==0: return j
    return -1
def neg(c):
    c=c.strip(); m=re.fullmatch(r'!(\w[\w>.\-\[\]]*(?:\(.*\))?)',c)
    if m and '&&' not in c and '||' not in c and not re.search(r'[=<>](?!.*\))',m[1].replace('->','')): return m[1]
    for a,b in ((' == ',' != '),(' != ',' == ')):
        if c.count(a)==1 and '&&' not in c and '||' not in c and ' & ' not in c: return c.replace(a,b)
    if re.fullmatch(r'\w[\w>.\-\[\]]*(\([^()]*\))?',c): return '!'+c
    return '!(%s)'%c
def cands(t):
    b=t.rfind('extern "C"'); b=t.find('{',b)
    for m in re.finditer(r'\bif \(',t[b:]):
        i=b+m.start(); p=close(t,b+m.end()-1,'(',')'); 
        if p<0: continue
        c=t[b+m.end():p]; k=p+1
        while k<len(t) and t[k]==' ': k+=1
        if t[k]=='{': e=close(t,k); A=t[k+1:e].strip(); e+=1
        else: e=t.find(';',k)+1; A=t[k:e]
        if not re.search(r'\breturn\b[^;]*;$',A):
            tail=False
        else: tail=True
        r=e
        while r<len(t) and t[r]==' ': r+=1
        # end of the enclosing block
        d=0; q=r
        while q<len(t):
            if t[q]=='{': d+=1
            elif t[q]=='}':
                if d==0: break
                d-=1
            q+=1
        if t[r:r+4]=='else':
            k2=r+4
            while t[k2]==' ': k2+=1
            if t[k2]=='{': e2=close(t,k2); B=t[k2+1:e2].strip(); e2+=1
            elif t[k2:k2+2]=='if': continue
            else: e2=t.find(';',k2)+1; B=t[k2:e2]
            yield t[:i]+'if (%s) { %s } else { %s }'%(neg(c),B,A)+t[e2:]; continue
        B=t[r:q].strip()
        if not B or not tail: continue
        if not re.search(r'\breturn\b[^;]*;$',B):
            if q!=t.rfind('}',0,len(t.rstrip())) and t[q+1:].strip().strip('}').strip(): continue
            B+=' return;'
        yield t[:i]+'if (%s) { %s } %s '%(neg(c),B,A)+t[q:]
        yield t[:i]+'if (%s) { %s } else { %s } '%(neg(c),B,A)+t[q:]
        yield t[:i]+'if (%s) { %s } else { %s } '%(c,A,B)+t[q:]
def one(a):
    p='build/heron/uk/%s.cpp'%a; t=open(p).read(); b0=b=sc(t)
    if b==0 or b>mx or b<lo: return a,b0,b0
    for _ in range(4):
        best=(b,None)
        for x in list(cands(t))[:200]:
            q=sc(x)
            if q<best[0]-1e-6: best=(q,x)
            if q==0: break
        if best[1] is None: break
        b,t=best
        if b==0: break
    if b<b0-1e-6:
        open(p,'w').write(t)
        if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(t)
    return a,b0,b
mx=float(sys.argv[1]); lo=float(os.environ.get('LO','0'))
if __name__=='__main__':
    W=sys.argv[2:] or [f[:-4] for f in sorted(os.listdir('build/heron/uk')) if f.endswith('.cpp')]
    W=[a for a in W if not os.path.exists('build/try/ti/done/%s.cpp'%a) and os.path.exists('build/heron/uk/%s.cpp'%a)]
    print(len(W),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y in P.imap_unordered(one,W):
            if y<x: print('+' if y else 'EXACT',a,round(x,3),'->',round(y,3),flush=True)
    print('ALLDONE')
