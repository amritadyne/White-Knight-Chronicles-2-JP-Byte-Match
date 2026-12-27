import re,itertools,sys
from pk8 import desc
from pw1 import F,add,run,S
F.clear(); a='00ad4280'
s=re.sub(r'\n// as.*','',open(S+'/keep/tw_00ad4280.cpp').read()); i=s.rindex('struct Op_tw'); pre=s[:i]
pre+='''struct Op_tw : Op {}; struct T_tw : T {};
static inline void q1(Op** p, Op_tw* o) { if (likely(o != 0)) { ((Op*)o)->nx = *p; *p = o; } }
static inline void q2(Op** p, Op* o) { if (likely(o != 0)) { ((Op_tw*)o)->nx = *p; *p = o; } }
static inline void q3(Op** p, Op_tw* o, Op* w) { if (likely(o != 0)) { w->nx = *p; *p = o; } }
static inline void q4(Op** p, Op* o, Op_tw* w) { if (likely(o != 0)) { w->nx = *p; *p = o; } }
'''
h=pre+'''void f(T* t, Op* o, Ev* e) { @TW s64 n = tb(); if (t->now < n) t->now = n; fn_00ad0428(t, @1, 0, 0, &@a->now, t->w508);
@I e->o = @5; fn_00bc80a0(e->q, 0, t->md->n * 4); @O if (unlikely(c)) { @K if (@6->st == 11) c = false; } if (!c && !unlikely(z)) { add(&@b->cnt, 1); M* m = &@c->m; fn_00adfe40(m); e->seq = t->seq++; e->on = true; e->tm = tb(); fn_00adfd88(m); } else if (unlikely(z)) { e->ty->er = 0; e->cb(t, t->md, 2, e); e->cb(t, t->md, 3, e); } else { e->ty->er = 0x80010708; e->cb(t, t->md, 3, e); } }'''
J='e->cx = @d; e->cb = fn_00ad8024;'
cs=['bool c = gc(@2);','bool c = (@2->fl & 0x200) != 0;']; zs=['bool z = isf(&@3->r.ty) && @4->a128 == 0;','bool z = isf(&e->ty->ty) && @4->a128 == 0;','bool z = isz(@3);']
Hs=['%s(&@e->act, %s);'%(q,x) for q,x in (('push','@7'),('q1','o2'),('q2','o'),('q3','o2, o'),('q4','o, o2'),('pp','@7'),('q2','o2'),('pw','@7'))]
O=[]
for c in cs:
  for z in zs:
    for H in Hs:
      for p in itertools.permutations([c,z,J,H]): 
        O.append(' '.join(p))
O.sort(key=lambda x:x!=' '.join([zs[0],cs[0],J,Hs[1]]) )
K=['if (@6->st == 10) { Fh* h = @6->a160; if (h) { @KK } }']
cpS=['cp(&@8->nm, &h->nm);','@8->v.set(&h->v);','@6->st = 11;','@6->r.ty = 13;']
KK=[' '.join(p) for p in itertools.permutations(cpS)]; k0=' '.join([cpS[2],cpS[3],cpS[0],cpS[1]]); KK.remove(k0); KK=[k0]+KK
o1=dict(TW=['Op_tw* o2 = (Op_tw*)o; T_tw* t2 = (T_tw*)t;'],I=['e->ty = &@9->r; @9->r.er = 0x80010701;','Rs* r = &@9->r; e->ty = r; r->er = 0x80010701;','@9->r.er = 0x80010701; e->ty = &@9->r;'],O=O,K=K,KK=KK)
for k,v in (('1','o2'),('2','o2'),('3','o2'),('4','o'),('5','o'),('6','o'),('7','o2'),('8','o2'),('9','o2')): o1[k]=[v,'o' if v=='o2' else 'o2']
for k in 'abcde': o1[k]=['t2','t']
def g(c):
    x=h
    for k in ('TW','I','O','KK'): 
        if k=='KK': x=x.replace('@K ','@K ').replace('@K',K[0],1).replace('@KK',c['KK'])
        else: x=x.replace('@'+k,c[k])
    for k in '123456789abcde': x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__':
    open('build/try/qq.cpp','w').write('#include "wkc2.h"\n'+g({k:v[0] for k,v in o1.items()})+'\n// as ._Z1f 00ad4280\n')
    desc(a,o1,g,105)
