exec(open(__import__('os').environ['S']+'/n58.py').read().split('for wn,(w0,w1) in W.items():')[0])
def sl(I): return [int(re.search(r'(\w+),r1,(\d+)',y)[2]) for y in I if re.match(r'addi r3,r1,\d+',y)]
TS=sl(T)
D112=INI['d']
inis={'d':D112,'al2':'a = (Rec*)al2(c, 112)','ref':'void* q_ = 0; ap2(c, q_, 112); a = (Rec*)q_','v2':'a = (Rec*)al4(c)','kk':'a = (Rec*)al5(c, 112)','mem':'aa(c)','m2':'if (!ab(c)) return 0'}
X='''static void* al3(int t, u32 z) { return fn_0002b9a0(K(t), z, 0); } static void* al4(const Cfg* c) { return al3(c->tag, c->n * 112 & ~15); } static void* al5(const Cfg* c, u32 z) { return al6(c->tag, c->n, z); } static void* al6(int t, u32 n, u32 z) { return al3(t, n * z & ~15); } void aa(const Cfg* c) { a = (Rec*)al2(c, 112); } bool ab(const Cfg* c) { a = (Rec*)al2(c, 112); return a != 0; } static void* am(const Cfg* c, u32 z) { return al3(c->tag, c->n * z); } static void* an(const Cfg* c, u32 z) { return al7(c->tag, c->n, z); } static void* al7(int t, u32 n, u32 z) { return al3(t, n * z); } int in0(const Cfg* c) { return init(c); } '''
base=s.replace('struct Pb { ','struct Pb { '+X)
als={'d':'fn_0002b9a0(K(c->tag), c->n * %d, 0)','AL':'AL(c, %d)','am':'am(c, %d)','an':'an(c, %d)','tm':'altt<%d>(c)'}
base=base.replace('struct P : Pb {','template <u32 Z> static inline void* altt(const Cfg* c) { return fn_0002b9a0(K(c->tag), c->n * Z, 0); }\nstruct P : Pb {')
J=[]
for ik,iv in inis.items():
  for a0 in als:
    for ar in als:
      for call in ('Pb::init(c)','Pb::in0(c)','Pb::initb(c)'):
        for own in (0,1):
          t=' '.join('%s = %s;'%(v,als[a0 if i==0 else ar]%z) for i,(v,z) in enumerate(M))+' '
          x=base.replace(old,t).replace('P* self = this;','P* self = this; '+h).replace('self->destroy()',ds).replace(D112,iv).replace('while (he() && Pb::init(c)) {','if (he() && %s) {'%call)
          if own: # body directly in the outer function
              i=x.index('int in(const Cfg* c) {'); j=x.index('return 0;}',i)+10; b=x[i:j]; x=x[:i]+x[j:]
              b=b[b.index('{')+1:-1].replace('(u32)this','(u32)this_').replace('= this;','= this_;').replace('Pb::in','this_->Pb::in').replace('he()','this_->he()').replace('AL(','Pb::AL(').replace(' am(',' Pb::am(').replace(' an(',' Pb::an(')
              b=re.sub(r'(?<![\w>.])([abcdeg]_)(?!\w)',r'this_->\1',b); x=x.replace('{ return p->in(c); }','{ P* this_ = p; '+b+' }')
          J.append((x,(ik,a0,ar,call,own)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde430',k,x,['-O2'])
    if q=='x': return (9999,n,k,[])
    return (bat.sc(T,q[1]),n,k,sl(q[1]))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(*R[:4],sep='\n'); print(len(J),sum(r[0]==9999 for r in R),swd.ERR[:1]); print('slot match',[r for r in R if r[3]==TS][:4]); print(set(map(str,[r[3] for r in R])))
open(S+'/bdh.cpp','w').write(J[R[0][2]][0])
