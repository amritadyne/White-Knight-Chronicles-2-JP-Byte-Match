from dt75 import *
if __name__=='__main__':
  for a,d in (('00bdc110','D1'),('00bdc34c','D0')):
    it=[]
    for bi,bs in enumerate(('struct B { virtual ~B() __asm__(".fn_00bc3b30"); };\n','struct B { virtual ~B(); };\n')):
     for th in ('',' throw()'):
      for de in ('','void operator delete(void* p) { fn_01056574(p); } '):
       it.append((f'{bi}{th}{de[:3]}','#include "wkc2_lock.h"\nextern "C" void fn_01056574(void*);\nextern Lock g_list;\ntypedef Section<Lock, &g_list> Cs;\n'+bs.replace('~B()','~B()'+th)+'struct T : B { char q[2584]; int sys; Cs l; virtual ~T(); '+de+'};\nT::~T() {}\n// as ._ZN1T'+d+'Ev '+a+'\n'))
    r=sweep(a,it,3); show(a,r[0][2],40)
