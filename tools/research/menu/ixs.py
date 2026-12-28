# ixs.py: one index sum at a time written another way; needless copies dropped; a repeated expression held in a local
import re
from loops import bal
from tailm import split
from ssa import swapped,stmt_start
def forms(s,d=None):
    R=[]; pre,b,post,decl=split(s); n=0
    if d is None or 'add' in swapped(d):
        AD='static inline u32 adx(u32 i, u32 c) { return i + c; }\n'
        def full(x,ad):
            y=pre+x+post
            if ad: u=y.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1; y=y[:u]+AD+y[u:]
            return y
        for m in re.finditer(r'\bfn_00048e64\(|\b((?:fn|stub)_\w{8})\(',b):
            if n>=60: break
            e=bal(b,m.end()-1); F=b[m.start():e+1]
            t=re.match(r'( \+ )(IX\(\w+\)|(?:\(\w+\))?\(?\w+\)?)(?=[),])',b[e+1:]); st,en=m.start(),e+1
            if t: v=t[2]; en=e+1+t.end()
            else:
                t=re.search(r'(IX\(\w+\)|(?:\(\w+\))?\b[tv]\d+) \+ $',b[:m.start()])
                if not t: continue
                v=t[1]; st=t.start()
            w=re.sub(r'^IX\((\w+)\)$',r'\1',v)
            for k,x in enumerate(('(int)%s + %s'%(F,w),'(int)%s + %s'%(w,F),'%s + (u32)%s'%(F,w),'%s + %s'%(F,w),'adx(%s, %s)'%(w,F))):
                n+=1; R.append(('ix%d_%d'%(k,n),full(b[:st]+x+b[en:],k==4)))
    # vM = tN;  uses of vM read tN
    c=0
    for m in re.finditer(r'(?<=[;{} ])([tv]\d+) = (?:\([\w*]+\))?\(?([tv]\d+)\)?; ?',b):
        if c>=14: break
        x,y=m[1],m[2]
        if x==y: continue
        q=re.search(r'\b%s = '%x,b[m.end():]); z=m.end()+q.start() if q else len(b)
        mid=re.sub(r'\b%s\b'%x,y,b[m.end():z]); c+=1
        R.append(('cd%d'%c,pre+b[:m.start()]+mid+b[z:]+post))
        if mid!=b[m.end():z]: R.append(('ck%d'%c,pre+b[:m.end()]+mid+b[z:]+post))
        if len(re.findall(r'\b%s = '%x,b))==1: R.append(('ca%d'%c,pre+b[:m.start()]+re.sub(r'\b%s\b'%x,y,b[m.end():])+post))
    # repeated expressions
    S={}
    for m in re.finditer(r'\(',b):
        if m.start() and re.match(r'[\w>]',b[m.start()-1]): continue
        try: e=bal(b,m.start())
        except (IndexError,ValueError): continue
        E=b[m.start():e+1]
        if 18<=len(E)<=260 and re.search(r' [+\-*/&|<>] | << ',E) and not re.search(r'\b(?:fn|stub)_\w{8}\(|vf\d+\(|==|!=|\+\+|&&|\|\|',E): S.setdefault(E,[]).append(m.start())
    for E,L in sorted(((E,L) for E,L in S.items() if len(L)>1),key=lambda t:-len(t[0])*len(t[1]))[:5]:
        st=stmt_start(b,L[0])
        R.append(('hx%d'%len(R),pre+b[:st]+' __typeof__(%s) hx_ = %s;'%(E,E)+b[st:].replace(E,'hx_')+post))
    return R
