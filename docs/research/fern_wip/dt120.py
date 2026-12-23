from dt75 import *
HD=open('include/wkc2_lock.h').read()
if __name__=='__main__':
  D='    ~Section() { fn_0105b1c8(mutex); }\n'; assert D in HD
  N='    ~SectionNode() { lock_unlink(this, list); }\n'; assert N in HD
  HV={'0':HD,'unl':HD.replace(N,N.replace('lock_unlink(this, list);','LockNode* n = this; lock_unlink(n, list);')),
   'm':HD.replace(D,'    void fin() { fn_0105b1c8(mutex); }\n    ~Section() { fin(); }\n'),
   'inl':HD.replace(N,'    ~SectionNode() { if (next) { list->lock(); next->node.prev = prev; if (prev) prev->node.next = next; list->unlock(); } }\n'),
   'inl2':HD.replace(N,'    void un() { if (next) { list->lock(); next->node.prev = prev; if (prev) prev->node.next = next; list->unlock(); } }\n    ~SectionNode() { un(); }\n'),
   'base':HD.replace('    char mutex[24];\n    LockBase* self;\n    SectionNode','    char mutex[24];\n    LockBase* self;\n    SectionNode')}
  for a,d in (('00bdc110','D1'),('00bdc34c','D0')):
    it=[]
    for hn,h in HV.items():
     for ti,t in enumerate(('struct T : B { char q[2584]; int sys; Cs l; virtual ~T(); @};\nT::~T() {}\n','struct T0 { char q[2584]; int sys; Cs l; };\nstruct T : B, T0 { virtual ~T(); @};\nT::~T() {}\n','struct T : B { char q[2584]; int sys; struct LL : Cs {} l; virtual ~T(); @};\nT::~T() {}\n','struct T : B { char q[2584]; struct U { int sys; Cs l; } u; virtual ~T(); @};\nT::~T() {}\n')):
      for bs in ('struct B { virtual ~B(); };\n','struct B0 { ~B0() __asm__(".fn_00bc3b30"); };\nstruct B : B0 { virtual ~B() {} };\n'):
       it.append((f'{hn}{ti}{len(bs)}',h+'extern Lock g_list;\nextern void (*g_free)(void*);\ntypedef Section<Lock, &g_list> Cs;\n'+bs+t.replace('@','void operator delete(void* p) { g_free(p); } ')+'// as ._ZN1T'+d+'Ev '+a+'\n'))
    r=sweep(a,it,3); show(a,r[0][2],40)
