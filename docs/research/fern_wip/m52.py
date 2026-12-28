from m51 import *
D=['if (c->n == 0 || a) return 0; if (c->ext) { AA if (!a) return 0; } %s return 1;'%O[0]]
AA={'d':'a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);','al':'a = (Rec*)al2(c, 112);','ap':'apr(c, a, 112);'}
fs=[];nms=[]
for r0,h0,h1,d in itertools.product(AA,('d','al','ap'),('d','al','ap'),(0,1,2)):
    def one(h,p,z): return {'d':'%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n'),'al':'%s = al(c, %d);'%(p,z),'ap':'ap(c, %s, %d);'%(p,z)}[h]
    al=' '.join(one(h0 if i==0 else h1,p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    b=base(O[0]).replace('int init(','void apr(const Cfg* c, Rec*& p, u32 z) { p = (Rec*)fn_0002b9a0(K(c->tag), c->n * z & ~15, 0); } int init_(')
    b=b.replace('bool initb(','int init(const Cfg* c) { %s } bool initb('%D[0].replace('AA',AA[r0]))
    t='if ('+' || '.join(X)+') return 0; if (!Pb::init(c)) return 0; '
    body=t+al+' if (!a_ || !b_ || !c_ || !d_ || !e_ || !g_) { destroy(); return 0; } return 1;'
    if d==1: body=t+'return all(c);'; mm='int all(const Cfg* c) { %s if (!a_ || !b_ || !c_ || !d_ || !e_ || !g_) { destroy(); return 0; } return 1; }'%al
    elif d==2: body=t+'gets(c); if (!a_ || !b_ || !c_ || !d_ || !e_ || !g_) { destroy(); return 0; } return 1;'; mm='void gets(const Cfg* c) { %s }'%al
    else: mm=''
    fs.append(W+KS+b+'struct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; %s int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%(mm,body)); nms.append((r0,h0,h1,d))
R=rk(fs,nms)
seen=set()
for r in R:
    if str(r[3]) not in seen: seen.add(str(r[3])); print(r,nms[r[1]])
