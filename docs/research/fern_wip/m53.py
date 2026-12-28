from m51 import *
fs=[];nms=[]
AA='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);'
for h1,shape,loc,rt,pv in itertools.product(('al','ap'),range(6),(0,1,2),('int','bool'),(0,1)):
    def one(h,p,z): return {'d':'%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n'),'al':'%s = al(c, %d);'%(p,z),'ap':'ap(c, %s, %d);'%(p,z)}[h]
    al=' '.join(one('d' if i==0 else h1,p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    b=base(O[0]).replace('int init(','%s init('%rt)
    t='if ('+' || '.join(X)+') return 0; '
    ok=' && '.join(X); bad=' || '.join('!'+x for x in X)
    L={0:'',1:'int z = 0; ',2:'const Cfg* c2 = c; '}[loc]
    body={0:t+'if (Pb::init(c)) { %s%s if (%s) return 1; destroy(); } return 0;'%(L,al,ok),1:t+'if (Pb::init(c)) { %s%s if (%s) { destroy(); return 0; } return 1; } return 0;'%(L,al,bad),2:t+'if (!Pb::init(c)) return 0; else { %s%s if (%s) { destroy(); return 0; } return 1; }'%(L,al,bad),3:t+'if (!Pb::init(c)) return 0; { %s%s } if (%s) { destroy(); return 0; } return 1;'%(L,al,bad),4:'if (!(%s)) { if (Pb::init(c)) { %s%s if (%s) return 1; destroy(); } } return 0;'%(' || '.join(X),L,al,ok),5:t+'if (!Pb::init(c)) return 0; { %s%s if (%s) return 1; } destroy(); return 0;'%(L,al,ok)}[shape]
    x=W+KS+b+'struct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%body
    if pv: x=x.replace('int in(','int in(').replace('p->in(c); }','p->in(c); }').replace('extern "C" int @(P* p, const Cfg* c) { return p->in(c); }','extern "C" int @(P* p, const Cfg* c) { P& r = *p; return r.in(c); }')
    fs.append(x); nms.append((h1,shape,loc,rt,pv))
R=rk(fs,nms); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]].replace('@','fn_'+a))
