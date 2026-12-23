from dt75 import *
from dt96 import TL
L='#include "wkc2_lock.h"\n'
RO='extern "C" void fn_00c8f930(void*, void*, int, int);\nstruct RO { u16 size; s16 refs; virtual ~RO() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, CLS); } };\n'
def CS(form):
  N={'fn':'struct Cs : HkLock { ~Cs() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };\n',
     'nd':'struct Nd : LockNode { ~Nd() { lock_unlink(this, &g_list); } };\nstruct Cs { int kind; int depth; u64 owner; char mutex[24]; LockBase* self; Nd node; ~Cs() { fn_0105b1c8(mutex); } };\n'}
  return 'extern HkLock g_list;\n'+N[form]
if __name__=='__main__':
  flags(HK)
  for a,d in (('00c91744','D1'),('00c9194c','D0')):
   it=[]
   for f in ('fn','nd'):
    for cl in ('int a, b, c;','int a; int b; void* c; '):
     it.append((f+cl,L+TL+RO.replace('CLS','1')+CS(f)+'struct D : RO { int w[4]; Cs l; virtual ~D(); };\nD::~D() {}\n// as ._ZN1D'+d+'Ev '+a+'\n'))
   r=sweep(a,it,2); show(a,r[0][2],30)
  FM='extern "C" { void fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); }\nstruct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } void* get() { void* p = head; if (p) { n--; head = *(void**)p; } return p; } };\nstruct Mem { char w[36]; int lim; FL f[8]; void put4(void* p) { FL* q = &f[4]; if (q->n < lim) q->put(p); else fn_00c8e590(this, 4, p, 22); } void* get4() { FL* q = &f[4]; void* p = q->head; if (p) { q->n--; q->head = *(void**)p; return p; } return fn_00c8e418(this, 4, 22); } };\n'
  FM2=FM.replace('void put4(void* p) { FL* q = &f[4]; if (q->n < lim) q->put(p); else','void put4(void* p) { if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else')
  a='00cba350'; it=[]
  for fi,fm in enumerate((FM,FM2)):
   for f in ('fn','nd'):
    C=CS(f).replace('struct Cs :','struct Cs :').replace('~Cs() {','void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() {')
    for b in ('delete G; G = 0;','if (G) { delete G; } G = 0;'):
     it.append((f'{fi}{f}{b}',L+TL+fm+C+'extern Cs* G;\nextern "C" void fn_00cba350() { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],40)
  for a,d in (('00e87ed8','D1'),('00e87c74','D0')):
   it=[]
   for fi,fm in enumerate((FM,FM2)):
    for f in ('fn','nd'):
     C=CS(f).replace('~Cs() {','void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() {')
     for b in ('delete l; l = 0;',):
      it.append((f'{fi}{f}{b}',L+TL+fm+RO.replace('CLS','34')+C+'struct D : RO { int w[2]; Cs* l; virtual ~D(); };\nD::~D() { '+b+' }\n// as ._ZN1D'+d+'Ev '+a+'\n'))
   r=sweep(a,it,2); show(a,r[0][2],40)
