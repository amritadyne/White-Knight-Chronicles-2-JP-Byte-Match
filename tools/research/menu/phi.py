# phi.py: one exit with a variable, && and ||, operand order of sums, wider locals
import re
from tailm import stm,ifparts,neg,split
from shp import inner,term
from loops import bal
from arr import split as asplit
def args(t):
    return [q for q in asplit(t,(', ',)) if q!=',']
def rettype(s): return re.search(r'(?m)^(?:extern "C" )?([\w ]+?\**) ?fn_@A\(',s)[1].strip()
def oneret(s,pre,b,post):
    ty=rettype(s)
    if ty=='void': return
    E=re.findall(r'\breturn ([^;]+);',b)
    if len(E)<2 or len(set(E))<2 or not b.rstrip().endswith(';') or not re.search(r'\breturn [^;]+;\s*$',b): return
    k=b.rindex('return ')
    for v in dict.fromkeys((ty,'int','u32') if '*' not in ty else (ty,)):
        c=lambda e:'(%s)(%s)'%(v,e) if '*' in v else e
        x=re.sub(r'\breturn ([^;]+);',lambda m:'{ r_ = %s; goto out_; }'%c(m[1]),b[:k])+'r_ = %s; out_: return r_; '%c(re.match(r'return ([^;]+);',b[k:])[1])
        yield 'ret_'+v,pre+' %s r_; '%v+x+post
    # the commonest value is set first
    m=max(set(E),key=E.count)
    if re.fullmatch(r'(\(void\*\)\()?-?\w+\)?',m) and '*' not in ty:
        x=re.sub(r'\breturn ([^;]+);',lambda q:'goto out_;' if q[1]==m else '{ r_ = %s; goto out_; }'%q[1],b[:k])+('' if re.match(r'return ([^;]+);',b[k:])[1]==m else 'r_ = %s; '%re.match(r'return ([^;]+);',b[k:])[1])+'out_: return r_; '
        yield 'ret0',pre+' int r_ = %s; '%m+x+post
def onecall(s,pre,b,post):
    # the same call just before every return, one argument different
    X=list(re.finditer(r'(?<=[;{}] )((?:fn|stub)_\w{8})\(',' '+b if False else b)); C=[]
    for m in X:
        e=bal(b,m.end()-1)
        if b[e+1:e+2]!=';': continue
        r=re.match(r'\s*(return ?[^;]*;)?',b[e+2:]); C.append((m[1],args(b[m.end():e]),m.start(),e+2+r.end(),r[1] or ''))
    for f in dict.fromkeys(c[0] for c in C):
        G=[c for c in C if c[0]==f]
        if len(G)<2: continue
        last=G[-1]
        if b[last[3]:].strip(): continue
        for n in range(len(last[1])):
            H=[c for c in G if len(c[1])==len(last[1]) and c[4]!='' and c[1][:n]+c[1][n+1:]==last[1][:n]+last[1][n+1:] and c is not last]
            if not H: continue
            i=s.index('fn_@A('); d=re.search(r'\b%s\(([^;{]*?)\)(?: \{|;)'%f,s[:i])
            if not d: continue
            D=args(d[1]); ty=re.sub(r' ?\bp\d+$','',D[n]).strip() if n<len(D) else 'int'
            for t in dict.fromkeys((ty,'int','u32')):
                if t!=ty and '*' in ty: continue
                x=b[:last[2]]+'r_ = (%s)(%s); out_: %s(%s); %s '%(t,last[1][n],f,', '.join(last[1][:n]+['(%s)r_'%ty]+last[1][n+1:]),last[4])
                for c in sorted(H,key=lambda c:-c[2]): x=x[:c[2]]+'{ r_ = (%s)(%s); goto out_; }'%(t,c[1][n])+x[c[3]:]
                yield 'call%d_%s'%(n,t),pre+' %s r_; '%t+x+post
                z=last[1][n]
                if re.fullmatch(r'-?\d+|\(\w+\*?\)\(-?\d+\)',z):
                    x=b[:last[2]]+'out_: %s(%s); %s '%(f,', '.join(last[1][:n]+['(%s)r_'%ty]+last[1][n+1:]),last[4])
                    for c in sorted(H,key=lambda c:-c[2]): x=x[:c[2]]+('goto out_; ' if c[1][n]==z else '{ r_ = (%s)(%s); goto out_; }'%(t,c[1][n]))+x[c[3]:]
                    yield 'call%di_%s'%(n,t),pre+' %s r_ = (%s)(%s); '%(t,t,z)+x+post
def andor(P,decl,cont=None):
    for i,x in enumerate(P):
        q=ifparts(x)
        if q:
            C,A,B=q; a=stm(A); w=lambda c:c if re.fullmatch(r'[^&|]*',c) else '(%s)'%c
            if B is None and len(a)==1:
                q2=ifparts(a[0])
                if q2 and q2[2] is None: yield 'and',' '.join(P[:i]+['if (%s && %s) {%s}'%(w(C),w(q2[0]),q2[1])]+P[i+1:])
            if B is None and term(a) and i+1<len(P):
                q2=ifparts(P[i+1])
                if q2 and q2[2] is None and q2[1].strip()==A.strip(): yield 'or',' '.join(P[:i]+['if (%s || %s) {%s}'%(w(C),w(q2[0]),A)]+P[i+2:])
        yield from inner(P,i,x,q,decl,cont,andor)
AT=r'(?:\*\([\w*]+\)&)?[\w.]+(?:->\w+)*(?:\((?:[^()]|\([^()]*\))*\))?'
def forms(s,z=1,d=None):
    R=[]; pre,b,post,decl=split(s); P=stm(b)
    for g in (oneret,onecall):
        try: R+=list(g(s,pre,b,post))[:14]
        except (ValueError,IndexError,TypeError): pass
    cur=P; allx=None
    for n,t in andor(P,decl):
        R.append((n+'#%d'%len(R),pre+t+post)); allx=allx or t
        if len(R)>40: break
    if allx:       # all of them
        t=allx
        for _ in range(8):
            y=next(iter(andor(stm(t),decl)),None)
            if not y: break
            t=y[1]
        R.append(('andall',pre+t+post))
    for v,ty in decl.items():
        if ty in ('u16','u8','s16','s8','short'):
            for w in ('u32','int'): R.append(('wid_%s_%s'%(v,w),re.sub(r'\b%s %s;'%(re.escape(ty),v),'%s %s;'%(w,v),pre)+b+post))
    if z<.13:
        c=0
        for m in re.finditer(r'(?<![\w.>)])(%s) ([+*]) (%s)(?![\w(>.]|\s*[*/])'%(AT,AT),b):
            if c>=24: break
            if b[max(0,m.start()-3):m.start()].rstrip()[-1:] in ('*','/','-','%'): continue
            c+=1; R.append(('com%d'%c,pre+b[:m.start()]+'%s %s %s'%(m[3],m[2],m[1])+b[m.end():]+post))
    return R
