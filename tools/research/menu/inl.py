# inl.py: a local that only holds a loaded value is written out at its uses; needless masks dropped; the opposite: a repeated load kept
import re
from tailm import split,stm
from loops import bal
def forms(s):
    R=[]; pre,b,post,decl=split(s); done=[]
    for v,ty in decl.items():
        A=list(re.finditer(r'(?<=[;{} ])%s = ([^;]*); ?'%re.escape(v),b))
        if len(A)!=1: continue
        e=A[0][1]; use=len(re.findall(r'\b%s\b'%v,b))-1
        if use<1 or use>6 or re.search(r'\b(fn|stub)_\w+\(|vf\d+\(|\+\+|--',e): continue
        t=b[:A[0].start()]+b[A[0].end():]; e2='(%s)'%e if ty not in('float',) else '(%s)'%e
        t=re.sub(r'\b%s\b'%v,lambda m:e2,t); R.append(('in_'+v,pre+t+post)); done.append((v,e2,A[0][0]))
    if len(done)>1:
        t=b
        for v,e2,a in done: t=t.replace(a,'',1)
        for _ in range(3):
            for v,e2,a in done: t=re.sub(r'\b%s\b'%v,lambda m:e2,t)
        R.append(('in_all',pre+t+post))
    # masks on scaled values
    for m in list(re.finditer(r' & (0x[0-9a-f]*(?:[08cef]|fffc|fff8|fff0))\)',b))[:6]:
        R.append(('nomask%d'%m.start(),pre+b[:m.start()]+')'+b[m.end():]+post))
    t=re.sub(r' & 0x[0-9a-f]+(?:[08cef])\)',')',b)
    if t!=b: R.append(('nomask',pre+t+post))
    # shifts added up: a product
    def mul(b):
        p=0
        while True:
            m=re.compile(r' << (\d+)\) ([+-]) ((?:\(int\)|int)?)\(').search(b,p)
            if not m: return b
            p=m.end(); d=0; k=m.start()+len(' << ')+len(m[1])       # the ')' that closes the left term
            o=k
            while o>0:
                d+=(b[o]==')')-(b[o]=='(')
                if d==0: break
                o-=1
            L=b[o+1:m.start()]; e=bal(b,m.end()-1); r=re.match(r'(.*) << (\d+)$',b[m.end():e])
            if not r or r[1].strip()!=L.strip(): continue
            c=(1<<int(m[1]))+(1 if m[2]=='+' else -1)*(1<<int(r[2]))
            if c<=0: continue
            q=o-5 if b[o-5:o]=='(int)' else o-3 if b[o-3:o]=='int' else o
            b=b[:q]+'(%s * %d)'%(L,c)+b[e+1:]; p=q
    t=mul(b)
    if t!=b:
        R.append(('mul',pre+t+post)); t2=re.sub(r' & 0x[0-9a-f]+(?:[08cef])\)',')',t)
        if t2!=t: R.append(('mulnm',pre+t2+post))
    # a load written several times: once, in a local
    C={}
    for m in re.finditer(r'(?<![\w>.&])(?:s|a\d|v\d+|t\d+|g_\w+)(?:(?:->|\.)\w+)+(?!\w|\(|->|\.| = |\[)',b): C[m[0]]=C.get(m[0],0)+1
    P=stm(b)
    for x,n in sorted(C.items(),key=lambda t:-t[1])[:6]:
        if n<2: continue
        for k,p in enumerate(P):
            if x in p:
                if re.search(re.escape(x)+r' = ',b): break
                q=P[:k]+['u32 h_ = (u32)(%s);'%x]+[z.replace(x,'h_') for z in P[k:]]; R.append(('hold_'+x[-6:],pre+' '.join(q)+post)); break
    return R
