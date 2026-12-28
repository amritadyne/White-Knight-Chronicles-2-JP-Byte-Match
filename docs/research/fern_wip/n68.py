from n65 import *
s=open(S+'/bdi.cpp').read(); J=[]
print(re.findall(r'(\S+ cnt;|\S+ b_; .*?c_;|\S+ w; u16|a; \S+ w;|cnt = [^;]*;| w = \([^;]*;)',s))
a0=re.search(r'Cf y; Cf z = y; void\* w = .*?p->a_ = \(Ob\*\)m;',s)[0]
AS=[a0,a0.replace('Cf y; Cf z = y;','Cf y = Cf(); Cf z = y;'),a0.replace('void* w = (void*)c->w; ','').replace('&z, w','&z, (void*)w').replace('Cf y;','u32 w; Cf y; ').replace('void* m','w = (u32)c->w; void* m'),a0.replace('Cf y; Cf z = y;','Cf y; Cf z; z = y;')]
for bt in ('u32','char*','void*'):
  for wt in ('u32','u16*','void*'):
    for wc in ('u32','u16*','void*'):
     for nt in ('u32','int','void*','long'):
      for ft in ('void*','u32'):
       for ai in range(4):
        y=re.sub(r'struct P : Pb \{(.*?)Ob\* a_; \S+ b_; \S+ c_;',lambda m:'struct P : Pb {'+m[1]+'Ob* a_; %s b_; %s c_;'%(bt,bt),s)
        y=re.sub(r'p->([bc]_) = \([^()]*\)fn',r'p->\1 = (%s)fn'%bt,y)
        y=re.sub(r'u32 z; \S+ w; u16 n','u32 z; %s w; u16 n'%wc,y); y=re.sub(r'Rec\* a; \S+ w;','Rec* a; %s w;'%wt,y); y=re.sub(r' w = \([^()]*\)c->w; return',' w = (%s)c->w; return'%wt,y)
        y=re.sub(r'\S+ cnt;',nt+' cnt;',y); y=re.sub(r'cnt = [^;]*;','cnt = %sc->n;'%('(void*)(u32)' if nt=='void*' else ''),y)
        y=re.sub(r'\S+ ff;',ft+' ff;',y).replace(a0,AS[ai])
        if nt=='long': continue
        J.append((y,(bt,wt,wc,nt,ft,ai)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
open(S+'/bdk.cpp','w').write(J[R[0][2]][0])
