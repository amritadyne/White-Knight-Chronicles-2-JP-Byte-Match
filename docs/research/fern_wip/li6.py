import os,bat,itertools
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00bd0c80')
H='''#include "wkc2.h"
%s
struct lbase { u32 pad; %s first; %s last; u16 cnt, cap; };
struct list : lbase {
    void check() { for (node* i = (node*)first; i != 0; i = (node*)i->next) ; }
    void grow() { cap = 1; while (cap < cnt) cap += cap; }
    bool after(%s c, %s x)
    {
        if (c->owner != this) return false;
        node* n = (node*)c->next; x->owner = this; x->prev = c; x->next = (item*)n;
        if (n != 0) n->prev = (item*)x;
        c->next = (item*)x;
        if (last == c) last = (item*)x;
        cnt++;
        grow();
        check();
        return true;
    }
};
extern "C" int fn_00bd0c80(list* l, %s x)
{
    if (x == 0) return 0; if (x->owner == l) return 0;
    if (l->last == 0) { x->owner = l; l->first = (item*)x; l->cnt = 1; l->cap = 1; }
    else l->after((item*)l->last, (item*)x);
    l->last = (item*)x;
    l->check();
    return 1;
}
'''
J=[]
N=[('one','struct list; struct lbase; struct node { node* prev; node* next; %s owner; }; struct item : node {};'),('two','struct list; struct lbase; struct item; struct node { item* prev; item* next; %s owner; }; struct item : node {};')]
for (nm,n),ow,t1,t2,t3,t5 in itertools.product(N,('list*','lbase*','void*'),('node*','item*'),('node*','item*'),('node*','item*'),('node*','item*')):
    J.append(((nm,ow,t1,t2,t3,t5),(H%(n%ow,t1,t1,t2,t3,t5)).replace('x->prev = c;','x->prev = (item*)c;')))
def f(t):
    n,(k,z)=t; b=(9999,k,0,z)
    for fi,fl in enumerate((['-O2','-fno-strict-aliasing'],['-O2'])):
        r=compf('fn_00bd0c80',n*2+fi,z,fl)
        if r!='x': b=min(b,(bat.sc(T,r[1]),k,fl,z))
    return b
R=sorted(ThreadPool(4).map(f,list(enumerate(J))),key=lambda x:x[0]); print([x[:3] for x in R[:6]],sum(x[0]==9999 for x in R),ERR[:1]); open(S+'/li6.cpp','w').write(R[0][3])
