from dt75 import *
from dt96 import TL
import dt97
from dt97 import RO,CS
HD=open('include/wkc2_lock.h').read()
E0=HD[HD.index("        if (owner == id) {"):HD.index("    void leave()")]
ENT=[E0,"        if (owner == id) depth++; else { fn_0105af08(mutex, 0); while (fn_01057a88(this)) lock_sleep(1); owner = id; depth = 1; }\n    }\n","        if (owner != id) { fn_0105af08(mutex, 0); while (fn_01057a88(this)) lock_sleep(1); owner = id; depth = 1; } else depth++;\n    }\n"]
U0=HD[HD.index("    if (n->next) {"):HD.index("template <class T> struct Guard")]
UNL=[U0,"    if (n->next) { list->lock(); n->next->node.prev = n->prev; LockBase* p = n->prev; if (p) p->node.next = n->next; list->unlock(); }\n}\n","    LockBase* x = n->next; if (x) { list->lock(); n->next->node.prev = n->prev; if (n->prev) n->prev->node.next = n->next; list->unlock(); }\n}\n"]
def hd(e,u): return HD.replace(E0,ENT[e]).replace(U0,UNL[u])
MID={'0':('RO',''),'m':('Mid','struct Mid : RO { virtual ~Mid() {} };\n'),'mm':('Mid2','struct Mid : RO { virtual ~Mid() {} };\nstruct Mid2 : Mid { virtual ~Mid2() {} };\n'),'e':('Mid','struct Mid : RO {};\n')}
if __name__=='__main__':
  flags(HK)
  for a,d in (('00c91744','D1'),('00c9194c','D0')):
   it=[]
   for u in range(3):
    for m,(b,t) in MID.items():
     for f in ('fn','nd'):
      it.append((f'{u}{m}{f}',hd(0,u)+TL+RO.replace('CLS','1')+t+CS(f)+'struct D : '+b+' { int w[4]; Cs l; virtual ~D(); };\nD::~D() {}\n// as ._ZN1D'+d+'Ev '+a+'\n'))
      it.append((f'{u}{m}{f}x',hd(0,u)+TL+RO.replace('CLS','1')+t+CS(f)+'struct D0 : '+b+' { int w[4]; Cs l; virtual ~D0() {} };\nstruct D : D0 { virtual ~D(); };\nD::~D() {}\n// as ._ZN1D'+d+'Ev '+a+'\n'))
   r=sweep(a,it,4); show(a,r[0][2],30)
  FM='extern "C" { void fn_00c8e590(void*, int, void*, int); }\nstruct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };\nstruct Mem { char w[36]; int lim; FL f[8]; void put4(void* p) { @ } };\n'
  PUT=['if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22);','if (f[4].n >= lim) { fn_00c8e590(this, 4, p, 22); return; } FL* q = &f[4]; q->put(p);','if (f[4].n >= lim) { fn_00c8e590(this, 4, p, 22); } else { FL* q = &f[4]; q->put(p); }']
  a='00cba350'; it=[]
  for pi,pp in enumerate(PUT):
   for e in range(3):
    for u in range(3):
     C=CS('fn').replace('~Cs() {','void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() {')
     for b in ('delete G; G = 0;','if (!G) return; delete G; G = 0;'):
      it.append((f'{pi}{e}{u}{b[:6]}',hd(e,u)+TL+FM.replace('@',pp)+C+'extern Cs* G;\nextern "C" void fn_00cba350() { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00e87ed8'; it=[]
  for pi,pp in enumerate(PUT):
   for e in range(3):
    for u in range(2):
     for m in ('0','m'):
      C=CS('fn').replace('~Cs() {','void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() {')
      it.append((f'{pi}{e}{u}{m}',hd(e,u)+TL+FM.replace('@',pp)+RO.replace('CLS','34')+MID[m][1]+C+'struct D : '+MID[m][0]+' { int w[2]; Cs* l; virtual ~D(); };\nD::~D() { delete l; l = 0; }\n// as ._ZN1DD1Ev '+a+'\n'))
  r=sweep(a,it,4); show(a,r[0][2],40)
