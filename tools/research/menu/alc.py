# alc.py: the allocator handle (fn_0002b48c) is a 12-byte struct returned and passed by value; the lifter shows two u64 halves
import re
from loops import bal
from arr import split as asplit
K='struct K { u32 a, b, c; };\n'
def pairs(b):
    # (start, end) of the two arguments that make one handle
    for m in re.finditer(r'\b(?:fn|stub)_\w{8}\(',b):
        e=bal(b,m.end()-1); x=b[m.end():e]
        if '0xffffffff00000000' not in x: continue
        o=m.end(); A=[]
        for a in asplit(x,(', ',)): A.append((o,o+len(a),a)); o+=2 if a==',' else len(a)
        A=[a for a in A if a[2]!=',']
        for k in range(1,len(A)):
            y=A[k][2]
            if '0xffffffff00000000' in y and re.search(r'\b0\)? & 0xffffffff',y) and not re.search(r'\b(?:fn|stub)_\w{8}\(',y):
                lead=len(A[k-1][2])-len(A[k-1][2].lstrip()); yield A[k-1][0]+lead,A[k][1]; break
def forms(s):
    if '0xffffffff00000000' not in s: return []
    i=s.index('fn_@A('); j=s.rindex('\n',0,i)+1; h,b=s[:j],s[j:]; P=list(pairs(b))
    if not P: return []
    R=[]
    # declarations: u64, u64 -> K in the callees that take the pair
    F=set()
    for a,e in P:
        k=a; d=0
        while k>0:
            k-=1
            if b[k]==')': d+=1
            if b[k]=='(':
                if d==0: break
                d-=1
        m=re.search(r'(\w+)$',b[:k]); F.add(m[1])
    for f in F:
        m=re.search(r'\b%s\('%f,h); e=bal(h,m.end()-1); A=[x for x in asplit(h[m.end():e],(', ',)) if x!=',']
        for n in range(len(A)-1):
            if A[n].startswith('u64') and A[n+1].startswith('u64'): 
                nm=A[n].split()[1:]; A[n:n+2]=['K '+nm[0] if nm else 'K']; break
        t=h[e:]
        if t[1:].lstrip().startswith('{'):
            z=bal(h,h.index('{',e),'{','}'); bd=re.sub(r'(?:, )?"r"\(p%d\)|(?:, )?"r"\(p%d\)'%(n,n+1),'',h[e:z]).replace(': , ',': '); t=bd+h[z:]
        h=h[:m.end()]+', '.join(A)+t
    hh=re.sub(r'\b(?:int|void|void\*|u32) fn_0002b48c\([^)]*\)','K fn_0002b48c(int)',h)
    u=hh.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1; hh=hh[:u]+K+hh[u:]
    h0=re.sub(r'\b(?:int|void|void\*|u32) fn_0002b48c\([^)]*\); ?','',h); u=h0.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1; hc=h0[:u]+'struct K { u32 a, b, c; K(int); K() {} };\n'+h0[u:]
    C=re.compile(r' ?\bfn_0002b48c\((?:\(void\*\)\()?\(*&[^;]*?, ((?:\(int\)\()?[^,;]*?\)?)\);')
    for mode in ('cnest','cvar','cref','nest'):
        x=b; ct=mode[0]=='c'; mk='K(%s)' if ct else 'fn_0002b48c(%s)'; hu=hc if ct else hh; mode=mode[1:] if ct else mode
        for a,e in reversed(P):
            L=[m for m in C.finditer(x[:a])]
            if not L: x=None; break
            m=L[-1]; N=m[1]; N=N if N.count('(')==N.count(')') else N.rstrip(')')
            if mode=='nest': x=x[:m.start()]+x[m.end():a]+mk%N+x[e:]
            else:
                v='k%d_'%a; x=x[:m.start()]+(' K %s(%s);' if mode=='var' else ' const K& %s = K(%s);')%(v,N)+x[m.end():a]+v+x[e:]
        if not x: continue
        o=x.index('{'); 
        if not re.search(r'\bl\b',re.sub(r'\bunk_@?\w+_l l;','',x[o:])): x=re.sub(r'\bunk_\w+_l l; ?','',x); x=re.sub(r'\bchar l\[\d+\][^;]*; ?','',x)
        R.append(('alc_'+'c'*ct+mode,'// as _ZN1KC1Ei 0002b48c\n'*0+hu+x))
    import inl
    for n,t in list(R):
        if n in ('alc_cnest','alc_cref'):
            try: R+=[(n+'+'+a,x) for a,x in inl.forms(t) if a[:3] in ('in_','mul')][:12]
            except Exception: pass
    return R
