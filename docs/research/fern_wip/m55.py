from m51 import *
fs=[];nms=[]
SET=O[0]
for bs,h0,h1,shape,o in itertools.product((0,1,2,3),('d','al'),('al','ap'),range(7),(0,1)):
    def one(h,p,z): return {'d':'%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n'),'al':'%s = al(c, %d);'%(p,z),'ap':'ap(c, %s, %d);'%(p,z)}[h]
    al=' '.join(one(h0 if i==0 else h1,p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    A='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);'
    I={0:'void set(const Cfg* c) { %s } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } set(c); return 1; }'%(SET,A),
       1:'bool ga(const Cfg* c) { %s return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !ga(c)) return 0; %s return 1; }'%(A,SET),
       2:'void set(const Cfg* c) { %s } bool ga(const Cfg* c) { %s return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !ga(c)) return 0; set(c); return 1; }'%(SET,A),
       3:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } %s return 1; }'%(A,SET)}[bs]
    b=base(O[0]).replace('int init(',I+' int initz(')
    sep=' '.join('if (!%s) { destroy(); return 0; }'%x for x in X); f1=' '.join('if (!%s) { destroy(); return 1; }'%x for x in X)
    t='if ('+' || '.join(X)+') return 0; if (!Pb::init(c)) return 0; '
    mm=''
    if shape==0: body=t+al+' '+sep+' return 1;'
    elif shape==1: body=t+al+' return chk();'; mm='int chk() { %s return 1; }'%sep
    elif shape==2: body=t+al+' if (bad()) return 0; return 1;'; mm='bool bad() { %s return 0; }'%f1
    elif shape==3: body=t+al+' int ok = 1; '+' '.join('if (!%s) { destroy(); ok = 0; }'%x for x in X)+' return ok;'
    elif shape==4: body=t+'return all(c);'; mm='int all(const Cfg* c) { %s %s return 1; }'%(al,sep)
    elif shape==5: body=t+al+' '+' '.join('if (!%s) return fail();'%x for x in X)+' return 1;'; mm='int fail() { destroy(); return 0; }'
    else: body=t+al+' '+' else '.join('if (!%s) { destroy(); return 0; }'%x for x in X)+' else return 1;'
    if o: body=body.replace('if (!Pb::init(c)) return 0; ','{ int r = Pb::init(c); if (!r) return 0; } ')
    fs.append(W+KS+b+'struct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; %s int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%(mm,body)); nms.append((bs,h0,h1,shape,o))
R=rk(fs,nms); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]].replace('@','fn_'+a))
