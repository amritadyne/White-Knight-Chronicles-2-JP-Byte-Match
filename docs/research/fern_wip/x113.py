from alt2 import R
import re,os
S=os.environ['S']
def lv(n,k): 
    r='struct L0 : hkReferencedObject { %s }; '%k%{'n':'L0'} if '%' in k else 'struct L0 : hkReferencedObject { %s }; '%k
    for i in range(1,n): r+='struct L%d : L%d { }; '%(i,i-1)
    return r
def ld(n,own):
    r=''; 
    for i in range(n): r+='struct L%d : %s { virtual ~L%d() {} }; '%(i,'hkReferencedObject' if i==0 else 'L%d'%(i-1),i)
    return r
W='struct W1 : hkReferencedObject { u32 y;'
R('00c947a8',[(W,[ld(n,0)+W.replace('hkReferencedObject','L%d'%(n-1))+x for n in (1,2,3) for x in ['',' virtual ~W1() {}']]+[W+' virtual ~W1() {}'])],show=400)
C='struct CM : Cb {'
t=open(S+'/keep/hj_00e54268.cpp').read()
o=t[t.index('struct CM : Cb {'):t.index('struct Fa :')]
def cl(n): return ' '.join('struct K%d : %s { K%d(int k) : %s(k) {} virtual ~K%d(); };'%(i,'Cb' if i==0 else 'K%d'%(i-1),i,'Cb' if i==0 else 'K%d'%(i-1),i) for i in range(n))
V=[cl(n)+' '+o.replace('struct CM : Cb','struct CM : K%d'%(n-1)).replace(': Cb(0)',': K%d(0)'%(n-1)) for n in (1,2,3)]
V+=[o.replace('struct CM : Cb','struct CB : Cb').replace('CM(Wo','CB(Wo').replace('~CM','~CB')+'struct CM : CB { CM(Wo* w, Bo* a, Bo* b) : CB(w, a, b) {} virtual ~CM(); }; ']
R('00e54268',[(o,V)],show=400)
