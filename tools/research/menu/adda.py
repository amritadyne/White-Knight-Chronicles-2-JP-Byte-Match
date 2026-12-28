# adda.py: arguments that were already in their registers: the first call also takes the function's parameters, a call after another takes its result
import re
from loops import bal
from arr import split as asplit
from tailm import split
def args(x): return [a.strip() for a in asplit(x,(', ',)) if a!=','] if x.strip() else []
def add(pre,b,m,f,new,ty):
    # declaration and stub body of f get one more parameter; every call to f in the body with the same count gets `new` (this call) or is left
    q=re.search(r'\b%s\('%f,pre)
    if not q: return None
    e=bal(pre,q.end()-1); D=args(pre[q.end():e]); D=[] if D==['void'] else D; n=len(D); k=n
    # name of the parameter in a stub
    stub=pre[e+1:].lstrip().startswith('{')
    p2=pre[:q.end()]+', '.join(D+[ty+(' p%d'%k if stub else '')])+pre[e:]
    if stub:
        s0=p2.index('{',bal(p2,q.end()-1)); a=p2.index('}',s0); t=p2[s0:a]; r='%s"r"(p%d)'%(', ' if n else '',k)
        z=re.search(r'\);( return r; )?$',t.rstrip()+' ' if t.rstrip().endswith('r;') else t.rstrip())
        if not z: return None
        t2=t.rstrip(); w=t2.rindex('); return') if '); return' in t2 else t2.rindex(');'); t=t2[:w]+r+t2[w:]+' '; t=re.sub(r'("=r"\(r\))("r"\(p0\))',r'\1 : \2',t); p2=p2[:s0]+t+p2[a:]
    e=bal(b,m.end()-1); A=args(b[m.end():e])
    if len(A)!=n: return None
    b2=b[:m.end()]+', '.join(A+[new])+b[e:]
    if len(re.findall(r'\b%s\('%f,b))>1:
        # other calls: the same argument
        out='';p=0
        for w in re.finditer(r'\b%s\('%f,b2):
            e=bal(b2,w.end()-1); A=args(b2[w.end():e])
            if len(A)==n: out+=b2[p:w.end()]+', '.join(A+[new]); p=e
        b2=out+b2[p:]
    return p2,b2
def forms(s):
    R=[]; pre,b,post,decl=split(s); i=s.index('fn_@A('); e=bal(s,i+5); P=[p.strip() for p in s[i+6:e].split(',')]
    Q=[]
    for p in P:
        m=re.match(r'(.*?[\s*])(\w+)$',p)
        if m and 'vector' not in p and not re.match(r'(float|double)\b',p): Q.append((m[2],m[1].strip()))
        elif m and re.match(r'(float|double)\b',p): continue
        else: Q.append((None,None))
    C=list(re.finditer(r'\b((?:fn|stub)_\w{8})\(',b))
    def grow(m,V,tag):
        pp,bb,mm=pre,b,m; n0=len(args(b[m.end():bal(b,m.end()-1)])); ta=''
        for v,t in V[n0:n0+4]:
            if v is None: return
            ty='void*' if '*' in t else t if t in('int','u32','u8','u16','short','bool','u64') else 'int'
            r=add(pp,bb,mm,m[1],'(void*)(%s)'%v if ty=='void*' else v,ty)
            if not r: return
            pp,bb=r; mm=re.compile(r'\b%s\('%m[1]).search(bb,m.start()); ta+='+'+v
            R.append(('aa_%s%s'%(tag,ta),pp+bb+post))
    for m in C[:3]: grow(m,Q,m[1][-5:])
    if not C: pass
    for m in list(re.finditer(r'\b([tv]\d+) = (?:\([\w*]+\))?\(?(?:fn|stub)_\w{8}\(',b))[:8]:
        v=m[1]; t=re.search(r'\b(\w+\*?) %s;'%v,s)
        n=next((c for c in C if c.start()>m.end()),None)
        if n and t and re.fullmatch(r'\(?%s\)?|'%'',b[n.end():bal(b,n.end()-1)]): grow(n,[(v,t[1])],'r%s'%n[1][-5:])
    return R
