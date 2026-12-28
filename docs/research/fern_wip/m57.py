from m51 import *
fs=[];nms=[]
SET=O[0]
def one(h,p,z): return {'d':'%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n'),'al':'%s = al(c, %d);'%(p,z),'ap':'ap(c, %s, %d);'%(p,z),'k':'{ K k(c->tag); %s = fn_0002b9a0(k, %s, 0); }'%(p,'c->n * %d'%z if z>1 else 'c->n')}[h]
for ga,h0,h1,wr,wi,aw in itertools.product(range(6),('d','al','k'),('al','ap'),range(7),(0,1,2),(0,1)):
    al=' '.join(one(h0 if i==0 else h1,p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    A='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);'
    I={0:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } set(c); return 1; }'%A,
       1:'bool ga(const Cfg* c) { %s return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !ga(c)) return 0; set(c); return 1; }'%A,
       2:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec*)al2(c, 112); if (!a) return 0; } set(c); return 1; }',
       3:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { K k(c->tag); a = (Rec*)fn_0002b9a0(k, c->n * 112 & ~15, 0); if (!a) return 0; } set(c); return 1; }',
       4:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; K k(c->tag); if (c->ext) { a = (Rec*)fn_0002b9a0(k, c->n * 112 & ~15, 0); if (!a) return 0; } set(c); return 1; }',
       5:'int init(const Cfg* c) { if (c->n != 0 && !a) { if (c->ext) { %s if (!a) return 0; } set(c); return 1; } return 0; }'%A}[ga]
    I='void set(const Cfg* c) { %s } '%SET+I
    if wi==1: I=I.replace('int init(','int init1(')+' int init(const Cfg* c) { return init1(c); }'
    if wi==2: I=I.replace('int init(','bool init(')
    b=base(O[0]).replace('int init(',I+' int initz(')
    sep=' '.join('if (!%s) { destroy(); return 0; }'%x for x in X)
    g='if ('+' || '.join(X)+') return 0; '; i='if (!Pb::init(c)) return 0; '
    mm='int all(const Cfg* c) { %s %s return 1; } void gets(const Cfg* c) { %s } int chk() { %s return 1; } int ig(const Cfg* c) { %s%s return 1; }'%(al,sep,al,sep,i,al)
    body={0:g+i+'gets(c); return chk();',1:g+'if (Pb::init(c)) return all(c); return 0;',2:g+'if (Pb::init(c)) { gets(c); %s return 1; } return 0;'%sep,3:g+'return Pb::init(c) ? all(c) : 0;',4:g+'return Pb::init(c) && all(c);',5:g+'if (!ig(c)) return 0; '+sep+' return 1;',6:g+'if (!ig(c)) return 0; return chk();'}[wr]
    if aw: mm+=' int in2(const Cfg* c) { %s }'%body; body='return in2(c);'
    fs.append(W+KS+b+'struct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; %s int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%(mm,body)); nms.append((ga,h0,h1,wr,wi,aw))
R=rk(fs,nms); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]].replace('@','fn_'+a))
c={}
for r in R: c.setdefault(str(r[3]),(r[0],nms[r[1]]))
for k in sorted(c,key=lambda k:-sum(x==y for x,y in zip(eval(k),slots(T))))[:8]: print(k,c[k])
