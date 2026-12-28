# shp.py: shapes: if chains on one value as a switch, if/else inverted, void results, u8/u16 parameters, callee types
import re
from tailm import stm,ifparts,neg,split,suffix
from loops import bal
from arr import split as asplit
TERM=re.compile(r'(return|goto|break|continue)\b')
def term(b): return bool(b) and bool(TERM.match(b[-1]))
def cond(C):
    m=re.fullmatch(r'\(?(?:int\)\()?(.+?)\)? (==|!=) (?:\(int\)\()?(-?\d+|0x[0-9a-f]+)\)?',C)
    if not m or '&&' in C or '||' in C or re.search(r'\b(fn|stub)_|vf\d+\(|[<>]=? ',m[1]): return None
    e=m[1]
    if e.count('(')!=e.count(')'):
        e=C[:m.start(2)].strip(); 
    return e,m[2],m[3]
def tree(P,E,depth=0):
    """-> ([(k, body)], default) for a block that begins with a test of E"""
    if P:
        q=ifparts(P[0])
        if q:
            c=cond(q[0])
            if c and (E is None or c[0]==E):
                E=c[0]; A=stm(q[1]); B=stm(q[2]) if q[2] is not None else []; R=P[1:]
                T=A+([] if term(A) else R); F=B+([] if term(B) else R)
                if c[1]=='!=': T,F=F,T
                cs,d,_=tree(F,E,depth+1); return [(c[2],T)]+cs,d,E
    return [],P,E
def switches(P,decl,cont=None):
    for i,x in enumerate(P):
        q=ifparts(x)
        if q:
            cs,d,E=tree(P[i:],None)
            if len(cs)>=2 and len({k for k,_ in cs})==len(cs):
                bodies=[b for _,b in cs]+[d]; n=min(len(b) for b in bodies)
                k=0
                while k<n and all(b[-1-k]==bodies[0][-1-k] for b in bodies): k+=1
                for w in sorted({k,0,min(k,1)}):
                    if w==0 and not all(term(b) for b in bodies) and i+1<=len(P):
                        if cont is None and not all(term(b) or b is d for b in bodies): pass
                    T=bodies[0][len(bodies[0])-w:] if w else []
                    def out(cs2,dl):
                        s='switch (%s) { '%E
                        for kk,b in cs2:
                            b=b[:len(b)-w]; s+='case %s: { %s%s } '%(kk,' '.join(b),'' if term(b) else ' break;')
                        b=d[:len(d)-w]
                        if b: s+='default: { %s%s } '%(' '.join(b),'' if term(b) else ' break;')
                        return s+'}'
                    def fall(cs2):    # equal bodies share their labels
                        s='switch (%s) { '%E; g=[]
                        for kk,b in cs2:
                            for y in g:
                                if y[1]==b: y[0].append(kk); break
                            else: g.append(([kk],b))
                        if len(g)==len(cs2): return None
                        for ks,b in g:
                            b=b[:len(b)-w]; s+=''.join('case %s: '%z for z in ks)+'{ %s%s } '%(' '.join(b),'' if term(b) else ' break;')
                        b=d[:len(d)-w]
                        if b: s+='default: { %s%s } '%(' '.join(b),'' if term(b) else ' break;')
                        return s+'}'
                    O=[cs]; so=sorted(cs,key=lambda t:int(t[0],0)); 
                    if so!=cs: O.append(so)
                    if cs[::-1] not in O: O.append(cs[::-1])
                    for z,o in enumerate(O):
                        yield 'sw%d%d'%(w,z),' '.join(P[:i]+[out(o,1)]+T)
                        f=fall(o)
                        if f: yield 'sf%d%d'%(w,z),' '.join(P[:i]+[f]+T)
        yield from inner(P,i,x,q,decl,cont,switches)
def inner(P,i,x,q,decl,cont,fn):
    if q:
        C,A,B=q
        for n,t in fn(stm(A),decl): yield n,' '.join(P[:i]+['if (%s) { %s }'%(C,t)+(' else {%s}'%B if B is not None else '')]+P[i+1:])
        if B is not None:
            for n,t in fn(stm(B),decl): yield n,' '.join(P[:i]+['if (%s) {%s} else { %s }'%(C,A,t)]+P[i+1:])
    else:
        m=re.match(r'((?:for|while) \(.*?\)|do) \{',x)
        if m:
            o=x.index('{',m.start()+len(m[1])); e=bal(x,o,'{','}')
            for n,t in fn(stm(x[o+1:e]),decl): yield n,' '.join(P[:i]+[x[:o+1]+' '+t+' '+x[e:]]+P[i+1:])
FL=lambda c: re.sub(r' (<=|>=|<|>) ',lambda m:' %s '%{'<=':'>','>=':'<','<':'>=','>':'<='}[m[1]],c,count=1)
def inv(P,decl,cont=None):
    for i,x in enumerate(P):
        q=ifparts(x)
        if q:
            C,A,B=q; a=stm(A)
            if B is not None: yield 'inv',' '.join(P[:i]+['if (%s) {%s} else {%s}'%(neg(C),B,A)]+P[i+1:])
            elif term(a) and i+1<len(P) and term(P[-1:]):
                yield 'inv',' '.join(P[:i]+['if (%s) { %s }'%(neg(C),' '.join(P[i+1:]))]+a)
                yield 'els',' '.join(P[:i]+['if (%s) { %s } else { %s }'%(C,A,' '.join(P[i+1:]))])
        yield from inner(P,i,x,q,decl,cont,inv)
def forms(s,d=None):
    R=[]; pre,b,post,decl=split(s); P=stm(b); seen=set()
    for g,mx in ((switches,24),(inv,30)):
        c=0
        for n,t in g(P,decl):
            if t in seen or c>=mx: continue
            seen.add(t); c+=1; R.append(('%s#%d'%(n,c),pre+t+post))
    i=s.index('fn_@A('); j=s.rindex('\n',0,i)+1; h,b=s[:j],s[j:]; o=b.index('(' )
    # void result
    if not b.startswith('void '):
        x=re.sub(r'^[\w ]+?\**\s*(fn_@A)',r'void \1',b,count=1); x=re.sub(r'\breturn (?!\w*;?\})[^;]*\b(fn|stub)_\w+\([^;]*;','return;',x) if 0 else x
        if not re.search(r'\breturn [^;]*(?:\b(?:fn|stub)_\w{8}|vf\d+)\(',x):
            x=re.sub(r'\breturn [^;]+;','return;',x); R.append(('void',h+x))
    # parameters read only through (u16)/(u8)
    e=bal(b,o); Q=b[o:e]
    for t in ('u16','u8','s16','s8','bool'):
        for v in re.findall(r'\bint (a\d+)\b',Q):
            c='u8' if t=='bool' else t
            n=len(re.findall(r'\b%s\b'%v,b[e:])); k=len(re.findall(r'\(%s\)\(?%s\b|\b%s\(%s\)'%(c,v,c,v),b[e:]))+len(re.findall(r'\(?%s\)? & %s\b'%(v,{'u8':'0xff','u16':'0xffff'}.get(c,'!')),b[e:]))
            if n and n==k: R.append(('par_%s_%s'%(v,t),h+b[:o]+re.sub(r'\bint %s\b'%v,'%s %s'%(t,v),Q)+b[e:]))
    # callee types, when the difference is about conversions
    if d is None or re.search(r'(?m)^\*.*\b(clrldi|extsw|extsh|clrlwi|extsb|mr|li) ',d):
        for f in list(dict.fromkeys(re.findall(r'\b((?:fn|stub)_\w{8})\(',b)))[:12]:
            m=re.search(r'\b(int|u32|void\*|char\*|S\*|void|u64|bool|u16|u8|float)\s*(?:__attribute__\(\(noinline\)\) )?%s\('%f,h)
            if not m: continue
            if h[bal(h,m.end()-1)+1:].lstrip().startswith('{'):
                z=bal(h,m.end()-1); A=[a for a in asplit(h[m.end():z],(', ',)) if a!=',']
                for k,a in enumerate(A[:5]):
                    q=re.match(r'\s*(int|u32|void\*|S\*|W\*) (p\d+)$',a)
                    if not q: continue
                    for t in ('int','u32','void*'):
                        if t==q[1]: continue
                        h2=h[:m.end()]+', '.join(A[:k]+[t+' '+q[2]]+A[k+1:])+h[z:]; y=b; p=0
                        while True:
                            w=re.compile(r'\b%s\('%f).search(y,p)
                            if not w: break
                            g=bal(y,w.end()-1); G=[u for u in asplit(y[w.end():g],(', ',)) if u!=',']
                            if len(G)>k: G[k]='(%s)(%s)'%(t,re.sub(r'^\((?:u32|int|void\*)\)(?=\()','',G[k].strip()))
                            y=y[:w.end()]+', '.join(G)+y[g:]; p=w.end()
                        R.append(('ps_%s_%d_%s'%(f[-5:],k,t),h2+y))
                continue
            for t in ('int','u32','void*'):
                if t!=m[1] and not (m[1].endswith('*') and t=='void*'): R.append(('rt_%s_%s'%(f[-5:],t),h[:m.start()]+t+' '+f+'('+h[m.end():]+b))
            z=bal(h,m.end()-1); A=[a for a in asplit(h[m.end():z],(', ',)) if a!=',']
            for k,a in enumerate(A[:6]):
                if a.strip() in ('int','u32','void*'):
                    for t in ('int','u32','void*'):
                        if t==a.strip(): continue
                        h2=h[:m.end()]+', '.join(A[:k]+[t]+A[k+1:])+h[z:]
                        def cast(y):
                            # cast this argument at every call
                            p=0
                            while True:
                                w=re.compile(r'\b%s\('%f).search(y,p)
                                if not w: return y
                                g=bal(y,w.end()-1); G=[q for q in asplit(y[w.end():g],(', ',)) if q!=',']
                                if len(G)>k: G[k]='(%s)(%s)'%(t,re.sub(r'^\((?:u32|int|void\*)\)(?=\()','',G[k].strip()))
                                y=y[:w.end()]+', '.join(G)+y[g:]; p=w.end()
                        R.append(('pt_%s_%d_%s'%(f[-5:],k,t),h2+cast(b)))
    return R
