import sys,re,itertools
from pk8 import desc
from pw1 import F,add,run,S
w=sys.argv[1]; a={'w':'00ad29c0','r':'00ad824c'}[w]
s=re.sub(r'\n// as.*','',open(S+'/keep/qi_%s.cpp'%a).read()); b=s.rindex('Op* f(T* t'); H1,B1=s[:b],s[b:]
B1=B1.replace('o->a192 = d; o->a144 = d; o->a128','o->a144 = d; o->a192 = d; o->a128')
m=re.search(r'((?:o2?->[\w]+ = [^;]*; |cp\([^;]*\); |o2?->v\.set\([^;]*\); )+)return fn_00ad2178',B1); B1=B1.replace(m[1],'@L ')
if w=='r': B1=re.sub(r'(h->n\+\+; V v; v\.set\(&h2?->v\);|V v; v\.set\(&h2?->v\); h->n\+\+;)','@N',B1); assert '@N' in B1
else: B1=re.sub(r'V v; v\.set\(&(h2?)->v\);|V v\((h2?)->v\);','@N',B1); assert '@N' in B1
vs=re.search(r'void set\(const V\* p\) \{([^}]*)\}',H1)[1]
H1=H1.replace('void set(const V* p) {'+vs+'}','V() {} void set(const V* p) {@V} void se2(const V* p) {@W} V(const V& o) { const V* p = &o; @W } V& operator=(const V& o) { const V* p = &o; @V return *this; }').replace('struct Fh {','struct V2 { u32 a, b, c; u64 d; u32 e; }; struct Fh {',1)
cpo=re.search(r'static inline void cp\(Nm\* d, const Nm\* n\) \{([^\n]*)\}\n',H1); H1=H1.replace(cpo[0],'static inline void cp(Nm* d, const Nm* n) {@CP}\n')
B1=B1.replace('return fn_00ad2178(t, ','return fn_00ad2178(@R, ')
vo=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in ('abdce','abcde','eabcd','abced','aebcd','dabce','abecd','adebc')]
o1=dict(V=vo,W=vo[1:]+vo[:1],R=['t','t2'] if 't2 =' in B1 else ['t'],
 CP=['u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;','u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r;','u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; u32 k = n->h; d->s = (const char*)r; d->h = k;','u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; u32 k = n->h; d->h = k; d->s = (const char*)r;','Nm k; u32 s = (u32)n->s; k.s = 0; if (*(const u8*)s != 0) k.s = (const char*)s; k.h = n->h; *d = k;','Nm k; u32 s = (u32)n->s; k.s = 0; if (*(const u8*)s != 0) k.s = (const char*)s; k.h = n->h; d->s = k.s; d->h = k.h;'])
gv=['V v; v.se2(&@h->v);','V v(@h->v);','V v; v = @h->v;','V v = @h->v;','V v; v.set(&@h->v);']
gv=[x.replace('@h',q) for x in gv for q in ('h','h2')]
nn=['h->n++;','h->n += 1;','int k = h->n; h->n = k + 1;','++h->n;','h2->n++;']
o1['N']=gv if w=='w' else [' '.join(p) for x in gv for y in nn for p in ((y,x),(x,y))]
ty={'w':'11','r':'10'}[w]
vv=['o2->v.set(&v);','o2->v = v;','o2->v.se2(&v);']
o1['L']=[]
for x in vv:
  st=['o->ty = %s;'%ty,'cp(&o2->nm, &h2->nm);','o->st = 1;',x,'o->a160 = h2;']
  for p in itertools.permutations(st):
    for q in ('o->a112 = off; o->a184 = off; %s','%s o->a184 = off; o->a112 = off;','%s o->a112 = off; o->a184 = off;'):

      o1['L'].append(q%' '.join(p))
      if q.endswith('%s'): o1['L'][-1]=' '.join(p[:-1])+' o->a112 = off; o->a184 = off; '+p[-1]
i0=' '.join(['o->ty = %s;'%ty,'o->st = 1;','cp(&o2->nm, &h2->nm);','o2->v.set(&v);','o->a112 = off; o->a184 = off;','o->a160 = h2;'])
o1['L'].sort(key=lambda x:x!=i0)
def g(c):
    x=H1+B1
    for k in 'LNVWR': x=x.replace('@'+k,c[k])
    return x.replace('@CP',c['CP'])


_g=g; n0=len(re.findall(r'struct V \{ *(@NC )?u32 a, b, c;',_g({k:v[0] for k,v in o1.items()}))); print('V',n0)
o1['VT']=['void* a; u32 b, c;','u32 a, b, c;','u32 a; void* b; u32 c;','u32 a, b; void* c;','void* a; void* b; u32 c;','int a; u32 b, c;','void *a, *b, *c;']
o1['VE']=['u32 e;','int e;','void* e;','bool e;']; o1['FT']=['int fl;','u32 fl;']; o1['ST']=['u32 st;','int st;']; o1['TY']=['u32 ty;','int ty;']
def g(c):
    x=_g(c); i=x.index('struct V {'); j=x.index('u32 e;',i)
    x=x[:i]+x[i:j].replace('u32 a, b, c;',c['VT'],1)+c['VE']+x[j+6:]
    k=x.index('struct Fh {'); x=x[:k]+x[k:].replace('u32 fl;',c['FT'],1)
    k=x.index('struct Op {'); return x[:k]+x[k:].replace('u32 st;',c['ST'],1).replace('u32 ty;',c['TY'],1)
if __name__=='__main__': desc(a,o1,g,100)
