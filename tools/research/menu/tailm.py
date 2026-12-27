# tailm.py: two branches that end alike are one shared ending after an if/else (GCC does not merge them back itself)
import re
from loops import bal
def stm(t):
    import vary
    return vary.stm(t)
def ifparts(x):
    # 'if (C) { A } else { B }' -> C, A, B|None
    if not x.startswith('if ('): return None
    e=bal(x,3); 
    if x[e+1:e+3]!=' {': return None
    f=bal(x,e+2,'{','}'); C=x[4:e]; A=x[e+3:f]; r=x[f+1:].strip()
    if not r: return C,A,None
    m=re.match(r'else \{',r)
    if not m: return None
    g=bal(r,m.end()-1,'{','}')
    return (C,A,r[m.end():g]) if not r[g+1:].strip() else None
def neg(c):
    m=re.fullmatch(r'(.*?) (==|!=|<|>|<=|>=) ([^<>=&|]*)',c)
    if m and c.count('(')==c.count(')') and '&&' not in c and '||' not in c: return '%s %s %s'%(m[1],{'==':'!=','!=':'==','<':'>=','>=':'<','>':'<=','<=':'>'}[m[2]],m[3])
    return '!(%s)'%c
def suffix(A,B,decl):
    # longest common ending, locals may differ in name; returns n, renames
    n=0; ren={}; back={}
    while n<len(A) and n<len(B):
        x=re.split(r'(\b[vt]\d+\b)',A[-1-n]); y=re.split(r'(\b[vt]\d+\b)',B[-1-n])
        if len(x)!=len(y): break
        r2=dict(ren); b2=dict(back); ok=True
        for i,(p,q) in enumerate(zip(x,y)):
            if i%2:
                if decl.get(p)!=decl.get(q): ok=False; break
                if r2.setdefault(q,p)!=p or b2.setdefault(p,q)!=q: ok=False; break
            elif p!=q: ok=False; break
        if not ok: break
        ren,back=r2,b2; n+=1
    return n,ren
def rn(t,ren): return re.sub(r'\b[vt]\d+\b',lambda m:ren.get(m[0],m[0]),t)
def variants(P,decl,cont=None):
    """P: statements of a block; yields (name, new text)"""
    for i,x in enumerate(P):
        q=ifparts(x)
        if not q: 
            m=re.match(r'((?:for|while) \(.*?\)|do|switch \(.*?\)) \{',x)
            if m:
                o=x.index('{',m.start()+len(m[1])); e=bal(x,o,'{','}')
                for n,t in variants(stm(x[o+1:e]),decl,None): yield n,' '.join(P[:i]+[x[:o+1]+' '+t+' '+x[e:]]+P[i+1:])
            continue
        C,A,B=q; a=stm(A); nx=P[i+1] if i+1<len(P) else cont
        for n,t in variants(a,decl,nx): yield n,' '.join(P[:i]+['if (%s) { %s }'%(C,t)+(' else {%s}'%B if B is not None else '')]+P[i+1:])
        if B is not None:
            b=stm(B)
            for n,t in variants(b,decl,nx): yield n,' '.join(P[:i]+['if (%s) {%s} else { %s }'%(C,A,t)]+P[i+1:])
            R=P[i+1:]
        else:
            if not a or not re.match(r'(return|goto|break|continue)\b',a[-1]): continue
            b=P[i+1:]; R=[]
            if cont and a[-1]==cont and a[-1].startswith('return') and b and not re.match(r'(return|goto|break|continue)\b',b[-1]):
                if len(a)==1:
                    yield 'tc',' '.join(P[:i]+['if (%s) { %s }'%(neg(C),' '.join(b))])
                else:
                    yield 'tc',' '.join(P[:i]+['if (%s) { %s } else { %s }'%(C,' '.join(a[:-1]),' '.join(b))])
                    yield 'td',' '.join(P[:i]+['if (%s) { %s } else { %s }'%(neg(C),' '.join(b),' '.join(a[:-1]))])
        k,ren=suffix(a,b,decl)
        if k==0: continue
        if B is None and k==1 and len(b)>1 and len(a)>1 and not a[-1].startswith('return'): continue
        for c in sorted({k,1 if k>1 else k},reverse=True):
            a1=a[:-c]; b1=[rn(z,ren) for z in b[:-c]]; T=a[-c:]
            # a name kept by the ending must be free in the other branch
            if not a1 and not b1: new=T
            elif not b1: new=['if (%s) { %s }'%(C,' '.join(a1))]+T
            elif not a1: new=['if (%s) { %s }'%(neg(C),' '.join(b1))]+T
            else: new=['if (%s) { %s } else { %s }'%(C,' '.join(a1),' '.join(b1))]+T
            yield 'tm%d'%c,' '.join(P[:i]+new+R)
            if a1 and b1: yield 'tn%d'%c,' '.join(P[:i]+['if (%s) { %s } else { %s }'%(neg(C),' '.join(b1),' '.join(a1))]+T+R)
def split(s):
    i=s.index('fn_@A('); o=s.index('{',i); e=bal(s,o,'{','}'); b=s[o+1:e]; decl={}
    m=re.match(r'(?:\s*(?!return\b|goto\b)[\w: ]+?\**\s+\w+(?:\[\d+\])?;)*',b); h=m[0]
    for x in re.finditer(r'([\w: ]+?\**)\s+(\w+);',h): decl[x[2]]=x[1].strip()
    return s[:o+1]+h+' ',b[len(h):],' '+s[e:],decl
def forms(s,depth=2):
    pre,b,post,decl=split(s); seen={b.strip()}; R=[]; L=[('',b)]
    for d in range(depth):
        N=[]
        for n,t in L:
            for m,u in variants(stm(t),decl):
                if u.strip() in seen or len(seen)>60: continue
                seen.add(u.strip()); N.append((n+m+('' if d else '_'),u))
        R+=N; L=N[:12]
    return [('%s#%d'%(n,i),pre+t+post) for i,(n,t) in enumerate(R)]
