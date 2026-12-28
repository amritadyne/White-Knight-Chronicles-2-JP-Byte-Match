from m51 import *
fs=[];nms=[]
SET=O[0]
for bs,h0,h1,shape,sv,ds in itertools.product((0,1,2,3),('d','al'),('al','ap'),(0,1,2),(0,1),(0,1,2)):
    def one(h,p,z): return {'d':'%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n'),'al':'%s = al(c, %d);'%(p,z),'ap':'ap(c, %s, %d);'%(p,z)}[h]
    al=' '.join(one(h0 if i==0 else h1,p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    A='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);'
    I={0:'void set(const Cfg* c) { %s } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } set(c); return 1; }'%(SET,A),
       1:'bool ga(const Cfg* c) { %s return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !ga(c)) return 0; %s return 1; }'%(A,SET),
       2:'void set(const Cfg* c) { %s } bool ga(const Cfg* c) { %s return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !ga(c)) return 0; set(c); return 1; }'%(SET,A),
       3:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } %s return 1; }'%(A,SET)}[bs]
    b=base(O[0]).replace('int init(',I+' int initz(')
    if sv: # members of Pb in a further base
        b=b.replace('struct Pb { virtual','struct Pa { virtual').replace('int tag; Rec* a; u16* w;','int tag; Rec* a; u16* w; };\nstruct Pb : Pa {')
    de={0:'destroy();',1:'((Pb*)this)->destroy();',2:'kill(this);'}[ds]
    t='if ('+' || '.join(X)+') return 0; if (!Pb::init(c)) return 0; '
    ok=' && '.join(X); bad=' || '.join('!'+x for x in X)
    if shape==0: body=t+al+' if (%s) { %s return 0; } return 1;'%(bad,de); mm=''
    elif shape==1: body=t+al+' if (!good()) { %s return 0; } return 1;'%de; mm='bool good() const { return %s; }'%ok
    else: body=t+al+' if (good()) return 1; %s return 0;'%de; mm='bool good() const { return %s; }'%ok
    fs.append(W+KS+b+'template <class T> inline void kill(T* p) { p->destroy(); }\nstruct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; %s int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%(mm,body)); nms.append((bs,h0,h1,shape,sv,ds))
R=rk(fs,nms); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]].replace('@','fn_'+a))
