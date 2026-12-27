from dlv import *
import difflib
def shape(T,O):
    k=lambda L:[re.sub(r'\br\d+\b','r',re.sub(r'>.*','>',x)) for x in L]
    s=difflib.SequenceMatcher(None,k(T),k(O),autojunk=False); return s.get_opcodes()
def gos(a,srcs,w=300,ctx=0):
    T=bat.target(a)
    with ThreadPoolExecutor(4) as p: R=dict(p.map(comp1,enumerate(srcs)))
    r=[]
    for i in range(len(srcs)):
        x=R[i].get('.fn_'+a)
        if not x: r.append((9999,9999,i)); continue
        O=bat.norm(bat.parse('\n'.join(x))); r.append((sum((j-i_)+(q-p) for t,i_,j,p,q in shape(T,O) if t!='equal'),bat.sc(T,O),i))
    r.sort(); print(a,r[:12]); i=r[0][2]; O=bat.norm(bat.parse('\n'.join(R[i]['.fn_'+a])))
    if w:
        for t,i_,j,p,q in shape(T,O):
            if t!='equal': print(i_,p,'-',' ; '.join(T[i_-ctx:j+ctx])[:w],'\n      +',' ; '.join(O[p-ctx:q+ctx])[:w])
    return r
