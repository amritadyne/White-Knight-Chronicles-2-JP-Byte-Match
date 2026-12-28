from n60 import *
s=open(S+'/ty/00bde764_050.cpp').read(); J=[]
print(s[s.index('#define KILL'):][:900])
INI=s[s.index('  int init('):s.index('struct Cf') if s.index('struct Cf')>s.index('  int init(') else None]
i0=s.index('  int init('); i1=s.index('return 1; }',i0)+11; ini=s[i0:i1]
IV={'m':(ini,'p->Pb::init(c)'),
'st':(re.sub(r'(?<![\w>.])(a|tag|ff|cnt|w)(?= =|\)| \))',r't->\1',ini.replace('int init(const Cfg* c)','static int ini(Pb* t, const Cfg* c)')).replace('|| a)','|| t->a)').replace('!a)','!t->a)'),'Pb::ini(p, c)'),
'set':(ini.replace('tag = c->tag; ff = 0; cnt = (void*)(u32)c->n; w = ','set(c); return 1; } void set(const Cfg* c) { tag = c->tag; ff = 0; cnt = (void*)(u32)c->n; w = ').replace('return 1; } };','} };') ,'p->Pb::init(c)')}
print(IV['st'][0]); 
for ik,(iv,call) in IV.items():
  for bt in ('void*','u32','char*'):
    for wt in ('u32','u16*','void*'):
      for nt in ('void* cnt;','u32 cnt;','int cnt;'):
        for own in (0,1):
          for hq in (0,1,2):
            y=s.replace(ini,iv).replace('p->Pb::init(c)',call)
            y=y.replace('void *b_, *c_;','%s b_; %s c_;'%(bt,bt)).replace('p->b_ = fn','p->b_ = (%s)fn'%bt).replace('p->c_ = fn','p->c_ = (%s)fn'%bt)
            y=y.replace('u32 z; u32 w;','u32 z; %s w;'%wt).replace('Rec* a; u32 w;','Rec* a; %s w;'%wt).replace('w = (u32)c->w','w = (%s)c->w'%wt)
            y=y.replace('void* cnt;',nt).replace('cnt = (void*)(u32)c->n','cnt = %s'%('(void*)(u32)c->n' if 'void' in nt else 'c->n'))
            if own: y=y.replace('p->Pb::init','((Pb*)h)->init').replace('Pb::ini(p,','Pb::ini((Pb*)h,')
            if hq==1: y=y.replace('p->he()','((P*)(u32)h)->he()')
            if hq==2: y=y.replace('p->he()','((P*)(Pb*)p)->he()')
            J.append((y,(ik,bt,wt,nt,own,hq)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions','-fpermissive'])
    return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
if __name__=='__main__':
    R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
    open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
