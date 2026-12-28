import os,bat,itertools
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00bd0c80');s=open(S+'/li12.cpp').read()
i=s.index('    bool after('); j=s.index('    int add(T* x'); k=s.index('};\nextern')
INS='x->owner = this; x->prev = c; x->next = c->next; if (x->next != 0) x->next->prev = x; c->next = x; if (last == c) last = x; cnt++; grow(); check();'
INS2='x->prev = c; x->next = c->next; if (x->next != 0) x->next->prev = x; c->next = x; if (last == c) last = x; x->owner = this; cnt++; grow(); check();'
TT=['if (this != c->owner) return false; %s return true;','if (c == 0 || this != c->owner) return false; %s return true;','if (c == 0) return false; if (x == 0) return false; if (this != c->owner) return false; %s return true;','if (x->owner == this) return false; if (this != c->owner) return false; %s return true;','if (this == c->owner) { %s return true; } return false;','if (x == 0 || c == 0 || x->owner == this || c->owner != this) return false; %s return true;','if (c->owner != this || x->owner == this) return false; %s return true;','if (c->owner == this && x->owner != this) { %s return true; } return false;','if (c->owner == this && x != c) { %s return true; } return false;','if (c == 0) { return false; } if (this != c->owner) return false; %s return true;','if (c != 0) if (c->owner != this) return false; %s return true;','if (c && c->owner != this) return false; %s return true;']
E=['first = x; x->owner = this; cnt = 1; cap = 1;']
AD=['if (x == 0) return 0; if (this == x->owner) return 0; if (last == 0) { @E } else after(last, x); last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; T* l = last; if (l == 0) { @E } else after(l, x); last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; if (last != 0) after(last, x); else { @E } last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; if (last != 0) { after(last, x); last = x; check(); return 1; } @E last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; if (last == 0) { @E last = x; check(); return 1; } after(last, x); last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; if (last == 0) { @E } else if (after(last, x)) { last = x; check(); return 1; } last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; if (last == 0) { @E } else { T* l = last; if (l->next != 0) after(l, x); else after(l, x); } last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; if (first == 0) { @E } else after(last, x); last = x; check(); return 1;',
'if (x == 0) return 0; if (this == x->owner) return 0; return addl(x);','if (x != 0 && this != x->owner) { if (last == 0) { @E } else after(last, x); last = x; check(); return 1; } return 0;',
'if (x == 0) return 0; if (this == x->owner) return 0; bool r = false; if (last == 0) { @E r = true; } else r = after(last, x); last = x; check(); return 1;']
J=[]
for (a,t),(b,d),ins,rt in itertools.product(enumerate(TT),enumerate(AD),(INS,INS2),('int','bool')):
    m='    int addl(T* x) { if (last == 0) { @E } else after(last, x); last = x; check(); return 1; }\n'
    z=s[:i]+'    bool after(T* c, T* x) { '+t%ins+' }\n'+m+'    %s add(T* x) { '%rt+d+' }\n'+s[k:]
    J.append(((a,b,ins==INS2,rt),z.replace('@E',E[0])))
def f(t):
    n,(k,z)=t; r=compf('fn_00bd0c80',n,z,['-O2'])
    if r=='x': return (9999,k,0,z)
    return (bat.sc(T,r[1]),k,'mr r11,r3' in r[1],z)
R=sorted(ThreadPool(4).map(f,list(enumerate(J))),key=lambda x:x[0]); print(len(R),[x[:3] for x in R[:8]],[x[:3] for x in R if x[2]][:8],sum(x[0]==9999 for x in R),[e[-200:] for e in ERR[:1]]); open(S+'/li13.cpp','w').write(R[0][3])
