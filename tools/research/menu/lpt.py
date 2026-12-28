# lpt.py: the type of a loop counter (int, u32, s64, u16, short, u8), the bound without its cast, ++ before or after, != for <
import re
from tailm import split
def forms(s):
    R=[]; pre,b,post,decl=split(s); L=list(re.finditer(r'for \((\w+) = ([^;]*); \1 (<|<=|!=|>|>=) ([^;]*); ([^)]*)\) \{',b)); V=list(dict.fromkeys(m[1] for m in L))
    H=pre
    def setty(p,v,t):
        q=re.search(r'\b(int|LT|u32|s64|u64|u16|short|u8|s16|s32) %s;'%v,p)
        return p[:q.start()]+'%s %s;'%(t,v)+p[q.end():] if q else None
    def bare(x,v,t):
        def f(m):
            bd=re.sub(r'^\((?:int|u32|s64)\)(?=\()','',m[4].strip())
            return 'for (%s = 0; %s %s %s; %s) {'%(v,v,m[3],bd if t!='int' else '(int)(%s)'%bd,m[5]) if re.fullmatch(r'\(?(?:\(int\))?\(?0\)?\)?',m[2]) else 'for (%s = %s; %s %s %s; %s) {'%(v,m[2],v,m[3],bd,m[5])
        return re.sub(r'for \((%s) = ([^;]*); \1 (<|<=|!=|>|>=) ([^;]*); ([^)]*)\) \{'%v,lambda m:f(m),x)
    for t in ('u32','int','s64','u16','short','u8'):
        p2,b2=pre,b;c=0
        for v in V[:5]:
            q=setty(pre,v,t)
            if q is None:
                q0=setty(b,v,t)
                if q0 is None: continue
                x=q0; q=pre; b2=setty(b2,v,t)
            else: x=b; p2=setty(p2,v,t)
            x=bare(x,v,t); b2=bare(b2,v,t); c+=1
            R.append(('lt_%s_%s'%(t,v),q+x+post))
            if t in('u32','int'):
                R.append(('ltc_%s_%s'%(t,v),q+re.sub(r'(\[|\+ )%s\b'%v,r'\g<1>(int)%s'%v if t=='u32' else r'\g<1>(u32)%s'%v,x)+post))
        if c>1: R.append(('lt_%s_all'%t,p2+b2+post))
    for v in V[:4]:
        x=re.sub(r'(for \(%s = [^;]*; %s )< '%(v,v),r'\1!= ',b)
        if x!=b: R.append(('ne_'+v,pre+x+post))
    return R
