# rfx.py FN ADDR SECS SEED FILE...: forms of the counted reference class (holder) x key/value setters x wrapper depths
import sys; OR9=sys.argv[1:]; sys.argv=['x','1']
import random,time; from swd import *; from wrl import layer
from wrw_names import names
fn,a,secs,seed=OR9[0],OR9[1],float(OR9[2]),int(OR9[3]); T=bat.target(a); rnd=random.Random(seed); t0=time.time()
HM={'-':('','fn_00032e9c(p->p);','fn_00032f00(p->p);'),'m':(' void add() { fn_00032e9c(p); } void rel() { fn_00032f00(p); }','p->add();','p->rel();'),
'g':(' void* get() const { return p; }','fn_00032e9c(p->get());','fn_00032f00(p->get());'),
's':(' static void add(holder* h) { fn_00032e9c(h->p); } static void rel(holder* h) { fn_00032f00(h->p); }','holder::add(p);','holder::rel(p);'),
'w':(' void add() { obj_add(p); } void rel() { obj_rel(p); }','p->add();','p->rel();'),
'l':(' void add() { void* q = p; fn_00032e9c(q); } void rel() { void* q = p; fn_00032f00(q); }','p->add();','p->rel();')}
ADD={'i':'','m':'void addref() { if (p) ADD_ }','m0':'void addref() { if (p != 0) { ADD_ } }','e':'void addref() { if (!p) return; ADD_ }','t':'void addref() { holder* p = this->p; if (p) ADD_ }','c':'void addref() const { if (p) ADD_ }'}
FRE={'a':'void free() { if (p) { REL_ p = 0; } }','b':'void free() { if (!p) return; REL_ p = 0; }','c':'void drop() { REL_ p = 0; } void free() { if (p) drop(); }','d':'void free() { if (valid()) { REL_ p = 0; } } bool valid() const { return p != 0; }','e':'void free() { if (p != 0) { REL_ } p = 0; }','f':'void drop() { if (p) { REL_ p = 0; } } void free() { drop(); }'}
AS={'a':'if (this != &o) { free(); p = o.p; AD_ } return *this;','b':'if (this == &o) return *this; free(); p = o.p; AD_ return *this;','c':'if (this != &o) { free(); copy(o); } return *this;','d':'assign(o); return *this;','e':'if (!same(o)) { free(); p = o.p; AD_ } return *this;','f':'const resource_ref* q = &o; if (q != this) { free(); p = q->p; AD_ } return *this;','g':'if (this != &o) { free(); p = o.get(); AD_ } return *this;','h':'if (this != &o) { free(); copy(o); } return *this;','i':'if (this != &o) { free(); init(o.p); } return *this;','j':'resource_ref* t = this; if (t != &o) { t->free(); t->p = o.p; AD_ } return *t;'}
EX={'c':'void copy(const resource_ref& o) { p = o.p; AD_ }','h':'void copy(const resource_ref& o) { p = o.p; AD_ }','d':'void assign(const resource_ref& o) { if (this != &o) { free(); p = o.p; AD_ } }','e':'bool same(const resource_ref& o) const { return this == &o; }','g':'holder* get() const { return p; }','i':'void init(holder* q) { p = q; AD_ }'}
CP={'a':'{ p = o.p; AD_ }','b':': p(o.p) { AD_ }'}; DT={'a':'free();','b':'if (p) { REL_ p = 0; }'}; D0={'a':'{ p = 0; }','b':': p(0) {}'}
def ref(k):
    hm,ad,fr,op,cp,dt,d0=k; H,A,R=HM[hm]
    c='struct resource_ref { holder* p; %s %s %s resource_ref() %s resource_ref(const resource_ref& o) %s ~resource_ref() { %s } resource_ref& operator=(const resource_ref& o) { %s } };'%(ADD[ad],FRE[fr],EX.get(op,''),D0[d0],CP[cp],DT[dt],AS[op])
    c=c.replace('AD_','if (p) ADD_' if ad=='i' else 'addref();').replace('ADD_',A).replace('REL_',R)
    return ('inline void obj_add(void* p) { fn_00032e9c(p); }\ninline void obj_rel(void* p) { fn_00032f00(p); }\n' if hm=='w' else '')+'struct holder { void* p;%s };\n%s\n'%(H,c)
SET={'0':None,'d':'e->key = key; e->value = *v;','s':'e->set(key, *v);','p':'e->setp(key, v);','k':'e->setk(key, *v);','c':'const resource_ref& w = *v; e->set(key, w);','r':'resource_ref& w = e->value; e->key = key; w = *v;','v':'e->key = key; e->value.operator=(*v);','q':'e->setq(key, v);'}
FS=[]
for f in OR9[4:]:
    s=open(f).read(); i=s.index('struct holder'); j=s.index('\n};',i)+3; m=re.search(r'e->set\w*\(key, \*?v\);|const resource_ref& w = \*v; e->set\(key, w\);|e->key = key; e->value = \*v;',s)
    s=s[:i]+'@REF@'+s[j:m.start()]+'@SET@'+s[m.end():]
    k=s.index('struct cache_entry {'); q=s.index('void ',k)
    s=s[:q]+'void setp(u32 k, const resource_ref* v) { key = k; value = *v; } void setk(const u32& k, const resource_ref& v) { key = k; value = v; } void setq(const u32& k, const resource_ref* v) { value = *v; key = k; } void set(u32 k, const resource_ref& v) { key = k; value = v; }\n    '+re.sub(r'void set[pk]?\([^\n]*\n','\n',s[q:],0)
    FS.append(s)
AXS=[HM,ADD,FRE,AS,CP,DT,D0]; ST=[k for k in SET if SET[k]]
NM=[n for n in names(FS[0]) if n not in('free','drop','set','setk','setp')]; print(NM)
def mk(z):
    i,k,st,d=z; s=FS[i].replace('@REF@',ref(k)).replace('@SET@',SET[st])
    for n,v in d:
        s=layer(s,n,v)
        if s is None: return None
    return s
PS={}
def g(z):
    q,z=z; s=mk(z)
    if s is None: return (9999,)+z
    r=compf(fn,q,s,['-O2']); 
    if isinstance(r,str): return (9999,)+z
    if len(r[1])==len(T): PS[z]=tuple(i for i in range(len(T)) if r[1][i]!=T[i])
    return (bat.sc(T,r[1]),)+z
seen={}; R=[]
with ThreadPoolExecutor(4) as ex:
    while time.time()-t0<secs and (not R or R[0][0]):
        J=[]
        while len(J)<48:
            if len(R)>300 and rnd.random()<.85: z=rnd.choice(R[:24]); i,k,st,d=z[1:]; k=list(k); d=dict(d)
            else: i,k,st,d=rnd.randrange(len(FS)),['-','i','a','a','a','a','a'],'d',{}
            for _ in range(rnd.choice((1,2,3))):
                w=rnd.random()
                if w<.5: x=rnd.randrange(7); k[x]=rnd.choice(list(AXS[x]))
                elif w<.7: st=rnd.choice(ST)
                else: d[rnd.choice(NM)]=rnd.choice((0,0,1,2,3,4))
            J.append((i,tuple(k),st,tuple(sorted((n,v) for n,v in d.items() if v))))
        J=[j for j in dict.fromkeys(J) if j not in seen]
        for r in ex.map(g,enumerate(J)): seen[r[1:]]=r[0]; R.append(r)
        rnd.shuffle(R); R.sort(key=lambda x:x[0])

from collections import Counter
b=Counter(p for v in PS.values() for p in v); n=len(PS); base=min(PS.values(),key=len); print(n,[(p,T[p],n-b[p]) for p in base])
for p in base:
    G=sorted((len(v),z) for z,v in PS.items() if p not in v)[:3]; print(p,G)
