from m51 import *
fs=[];nms=[]
SET=O[0]
for bits in range(128):
  for bs,mode in itertools.product((0,1),(0,1,2)):
    f=[(bits>>i)&1 for i in range(7)]
    def one(h,p,z): return ('%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n')) if not h else '%s = al(c, %d);'%(p,z)
    al=' '.join(one(f[i],p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    A='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);' if not f[6] else 'a = (Rec*)al2(c, 112);'
    I={0:'void set(const Cfg* c) { %s } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } set(c); return 1; }'%(SET,A),
       1:'void set(const Cfg* c) { %s } bool ga(const Cfg* c) { %s return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !ga(c)) return 0; set(c); return 1; }'%(SET,A)}[bs]
    b=base(O[0]).replace('int init(',I+' int initz(')
    sep=' '.join('if (!%s) { destroy(); return 0; }'%x for x in X)
    t='if ('+' || '.join(X)+') return 0; if (!Pb::init(c)) return 0; '
    mm=''
    if mode==0: body=t+al+' '+sep+' return 1;'
    elif mode==1: body=t+'return all(c);'; mm='int all(const Cfg* c) { %s %s return 1; }'%(al,sep)
    else: body=t+'gets(c); '+sep+' return 1;'; mm='void gets(const Cfg* c) { %s }'%al
    fs.append(W+KS+b+'struct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; %s int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%(mm,body)); nms.append((f,bs,mode))
R=rk(fs,nms); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]].replace('@','fn_'+a))
c={}
for r in R:
    if r[3][0]==112: c.setdefault(str(r[3]),(r[0],nms[r[1]]))
for k in sorted(c,key=lambda k:-sum(x==y for x,y in zip(eval(k),slots(T))))[:8]: print(k,c[k])
