# typ.py: void*/char* results and locals as class pointers; signed fields and locals compared with -1 as u32
import re
def forms(s):
    R=[]; i=s.index('fn_@A('); j=s.rindex('\n',0,i)+1; h,b=s[:j],s[j:]
    def H(t): return t.replace('extern "C" {','struct TP;\nextern "C" {',1) if 'extern "C" {' in t else t
    m=re.match(r'(void|char)\* fn_@A\(',b)
    r=lambda x:re.sub(r'\breturn \((?:void|char)\*\)',r'return (TP*)',re.sub(r'^(void|char)\*',r'TP*',x,count=1)).replace('return s;','return (TP*)s;')
    if m: R.append(('tp_ret',H(h)+r(b)))
    k=b.index('{'); L=re.findall(r'\b(?:char|void)\* (\w+);',b[k:])
    if L:
        def loc(x):
            x=x[:x.index('{')]+re.sub(r'\b(?:char|void)\* (\w+);',r'TP* \1;',x[x.index('{'):])
            for v in L: x=re.sub(r'\b%s = (?:\((?:char|void)\*\))?'%v,'%s = (TP*)'%v,x)
            return x
        R.append(('tp_loc',H(h)+loc(b)))
        if m: R.append(('tp_both',H(h)+r(loc(b))))
    M=re.findall(r's->(a\d+) [=!]= -1\b',b)
    for f in dict.fromkeys(M):
        t=re.sub(r'\b(?:int|s32) %s;'%f,'u32 %s;'%f,s)
        if t!=s: R.append(('uneg_'+f,t))
    t=re.sub(r'([=!]= )-1\b',r'\g<1>0xffffffffu',b)
    if t!=b: R.append(('uneg',h+t))
    # members only read as s16(..)/s8(..): signed
    S=[]
    for t,u in (('s16','u16'),('s8','u8')):
        for f in dict.fromkeys(re.findall(r'\b%s\(\(?(?:\w+|\(&\w+\))(?:->\w+)*(?:->|\.)(\w+)\)'%t,b)):
            if re.search(r'\b%s %s;'%(u,f),h): S.append((t,u,f))
    def one(x,q):
        for t,u,f in q: x=re.sub(r'\b%s %s;'%(u,f),'%s %s;'%(t,f),x)
        return x
    if S:
        R.append(('smem',one(h,S)+b))
        if len(S)>1: R+=[('smem_'+q[2],one(h,[q])+b) for q in S[:8]]
    return R
