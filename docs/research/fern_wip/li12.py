import os,bat,itertools
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00bd0c80');s=open(S+'/li11.cpp').read()
CX=['','T* x = (T*)(u32)x0;','T* x = (T*)(void*)x0;','other* ox = (other*)x0; T* x = (T*)ox;','const T* cx = x0; T* x = (T*)cx;','link<T>* cx = x0; T* x = (T*)cx;','T* volatile vx = x0; T* x = vx;','un u; u.p = x0; T* x = (T*)u.q;','int ix = (int)x0; T* x = (T*)ix;']
CT=['','List* me = (List*)(u32)this;','List* me = (List*)(void*)this;','other* o = (other*)this; List* me = (List*)o;','lbase* o = this; List* me = (List*)o;','const List* me = this;','un u2; u2.p = this; List* me = (List*)u2.q;','List& me_ = *this; List* me = &me_;']
s=s.replace('struct item;','struct item; struct other { double d; }; union un { void* p; u32 q; };',1)
i=s.index('    bool after(link<T>* c0, T* x)\n'); j=s.index('    int add(T* x)\n    {\n')
A,B=s[i:j],s[j:]
J=[]
import re
def ins(B,sig,c,t,usev):
    if c: B=B.replace(sig+')',sig+'0)',1).replace('    {','    { '+c,1)
    if t:
        k=B.index('{')+1; B=B[:k]+' '+t+B[k:]
        if usev==0: B=B.replace('= this;','= (List*)me;',2 if t.count('= this;')==0 else 9).replace('(List*)me; List* me','this; List* me')
        else:
            h=B.index('\n',k); B=B[:h]+B[h:].replace('= this;','= (List*)me;').replace('this ==','me ==').replace('this !=','me !=')
    return B
for a,b,c,d in itertools.product(range(len(CX)),range(len(CT)),range(len(CX)),range(len(CT))):
    if sum(x>0 for x in (a,b,c,d))>2: continue
    A2=ins(A,'T* x',CX[a],CT[b],1); 
    k=B.index('};\nextern'); B2=ins(B[:k],'T* x',CX[c],CT[d],1)+B[k:]
    J.append(((a,b,c,d),s[:i]+A2+B2))
def f(t):
    n,(k,z)=t; r=compf('fn_00bd0c80',n,z,['-O2'])
    if r=='x': return (9999,k,0,z)
    return (bat.sc(T,r[1]),k,'mr r11,r3' in r[1],z)
R=sorted(ThreadPool(4).map(f,list(enumerate(J))),key=lambda x:x[0]); print(len(R),[x[:3] for x in R[:8]],[x[:3] for x in R if x[2]][:8],sum(x[0]==9999 for x in R),[e[-200:] for e in ERR[:1]]); open(S+'/li12.cpp','w').write(R[0][3])
