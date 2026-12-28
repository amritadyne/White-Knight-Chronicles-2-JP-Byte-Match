from hv1 import *; import gmk
b=open(S+'/hp/ip8.cpp').read(); init('00f38c28',b)
U0='struct U : T { ~U(); }; U::~U() {} void mk_(void* p) { ((T*)p)->~T(); }'; assert U0 in b
V=[]
for n in (1,2,3,4,6,8,12): V.append((' '.join('struct U%d : T { ~U%d(); }; U%d::~U%d() {}'%((k,)*4) for k in range(n)),('U',n)))
V.append(('struct U : T { ~U() throw(); }; void ex_(int); U::~U() { %s }'%' '.join('ex_(%d);'%k for k in range(60)),'big60')); V.append(('struct U : T { ~U() throw(); }; void ex_(int); U::~U() { %s }'%' '.join('ex_(%d);'%k for k in range(300)),'big300'))
V.append(('struct U : T { __attribute__((noinline)) ~U(); }; U::~U() {}','ni')); V.append(('struct U0 : T { ~U0() {} }; struct U : U0 { ~U(); }; U::~U() {} ','lv'))
for u,n in V:
  x=b.replace(U0,u+' void mk_(void* p) { ((T*)p)->~T(); }'); r=[n]
  for y in ('_ZN1TD1Ev','_ZN1TD2Ev'):
    try: O=comp(y,x,gmk.FL); r.append((cnt(gmk.TG,O),len(O)))
    except Exception: r.append(None)
  print(r)
  if r[1] and r[2] and r[1][0]==0==r[2][0]: open(S+'/hp/ip9.cpp','w').write(x); break
