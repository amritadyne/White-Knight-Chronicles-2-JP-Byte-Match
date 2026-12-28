# ptr.py: a tested value is a pointer (GCC expects it non-null) or an integer (no guess)
import re
from tailm import split
from loops import bal
def forms(s,d=None):
    if d is not None and not re.search(r'(?m)^\*.*\b(beq|bne)',d): return []
    pre,b,post,decl=split(s); T=[]
    for m in re.finditer(r' (==|!=) (?:\(int\)\(0\)|0)(?=[ )])',b):
        k=m.start(); d_=0; o=k
        while o>0:
            o-=1; d_+=(b[o]==')')-(b[o]=='(')
            if d_==-1 or (d_==0 and b[o-3:o+1] in (' && ',' || ')): break
        E=b[o+1:k].strip()
        if d_!=-1 and not E: continue
        if '&&' in E or '||' in E or re.search(r'[&<>] |== |!= ',E) or '= ' in E: continue
        T.append((o+1+len(b[o+1:k])-len(b[o+1:k].lstrip()),k,E,m.end(),m[1]))
    R=[]; P=[]
    def pt(E):
        e=re.sub(r'^\(?int\)?(?=\()','',E) if re.match(r'(\(int\)|int)\(',E) else E
        return '(void*)(%s)'%e
    def it(E): return '(int)(%s)'%E
    def build(sel,f):
        x=b
        for a,k,E,e,o in reversed(sel): x=x[:a]+f(E)+' %s 0'%o+x[e:]
        return pre+x+post
    T=[t for t in T if not re.search(r'& 0x|\.b\d+$|\bfloat',t[2])]
    for i,t in enumerate(T[:14]): R.append(('p%d'%i,build([t],pt))); R.append(('i%d'%i,build([t],it)))
    if len(T)>1: R+=[('pall',build(T,pt)),('iall',build(T,it))]
    # the member itself is a pointer, and the parameter it goes to
    from arr import split as asplit
    i=s.index('fn_@A('); j=s.rindex('\n',0,i)+1; h,b=s[:j],s[j:]
    M=[]
    for t in T:
        m=re.search(r'(?:->|\.)(\w+)\)*$',t[2])
        if m and re.search(r'\bu32 %s;'%m[1],h) and m[1] not in M: M.append(m[1])
    def mem(f,x):
        x=re.sub(r'\bu32 %s;'%f,'void* %s;'%f,x); 
        return re.sub(r'((?:->|\.)%s = )(?:\(u32\))?(?!0;)([^;]*);'%f,r'\1(void*)(\2);',x)
    def par(f,x):
        for m in list(re.finditer(r'\b((?:fn|stub)_\w{8})\(',x[x.index('fn_@A('):])):
            q=x.index('fn_@A(')+m.end(); e=bal(x,q-1); A=[a for a in asplit(x[q:e],(', ',)) if a!=',']
            for k,a in enumerate(A):
                if re.search(r'(?:->|\.)%s\)*$'%f,a) and '&' not in a:
                    d2=re.search(r'\b%s\('%m[1],x[:x.index('fn_@A(')])
                    if not d2: continue
                    z=bal(x,d2.end()-1); D=[a for a in asplit(x[d2.end():z],(', ',)) if a!=',']
                    if k<len(D) and re.match(r'(u32|int)\b',D[k].strip()):
                        nd=D[:k]+[re.sub(r'^\s*(u32|int)','void*',D[k])]+D[k+1:]; y=re.sub(r'^\s*\(u32\)','(void*)',a)
                        x2=x[:q]+', '.join(A[:k]+[y]+A[k+1:])+x[e:]; x2=x2[:d2.end()]+', '.join(nd)+x2[z:]; return x2
        return x
    for f in M[:8]:
        y=mem(f,s); R.append(('mp_'+f,y)); 
        try: w=par(f,y); 
        except (ValueError,IndexError): w=y
        if w!=y: R.append(('mpp_'+f,w))
    return R
