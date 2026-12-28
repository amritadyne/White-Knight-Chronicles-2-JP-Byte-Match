from m60 import *
b=base0; B0=b
m2=re.search(r'a = \(Rec\*\)fn_0002b9a0\(K\(c->tag\), c->n \* 112 & ~15, 0\); if \(!a\) return 0; \} set',b)
W2={}
H='static Rec* a3(const Cfg* c, u32 z) { return (Rec*)fn_0002b9a0(K(c->tag), c->n * z & ~15, 0); } static Rec* a4(const Cfg* c, u32 z) { return a3(c, z); } static Rec* a5(const Cfg* c, u32 z) { return a4(c, z); } '
for h in ('a3','a4','a5'):
    x=b.replace(m2[0],'a = %s(c, 112); if (!a) return 0; } set'%h).replace('void set(',H+'void set(',1); W2[h]=x
    W2[h+'_w']=x.replace('Pb::init(c)','Pb::initw(c)').replace('void set(','int initw(const Cfg* c) { return init(c); } void set(',1)
    y=x.replace('a_ = (void*)fn_0002b9a0(K(c->tag), c->n * 16, 0);','a_ = al(c, 16);').replace('a_ = (void*)fn','a_ = (void*)fn')
    W2[h+'_aal']=re.sub(r'a_ = \(void\*\)fn_0002b9a0\(K\(c->tag\), c->n \* 16, 0\);','a_ = AL(c, 16);',x)
for n,(k,x) in enumerate(W2.items()):
    r=compf('fn_'+a,n,x,['-O2'])
    print(k,(bat.sc(T,r[1]),slots(r[1])) if r!='x' else ERR[-1][-200:])
