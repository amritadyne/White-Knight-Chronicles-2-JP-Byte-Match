import re
exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
X='extern "C" { int fn_00041b4c(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
V0='#include "wkc2.h"\nstruct Value { int type, value; };\n'
for a,sz in ((0x43db08,44),(0x49c258,244)):
    T={}
    for n in ('u16 n','int n','u32 n','u16 k'):
      nm=n.split()[1]
      for own in ('','u32 s = %s * sizeof(Rec);'%nm,'u64 s = %s * sizeof(Rec);'%nm):
        for cv in ('','(u16)'):
          z='s' if own else '%s%s * sizeof(Rec)'%(cv,nm)
          for al in ('A->list = (Rec*)fn_00031c3c(h, %s, 16, 0); fn_00bc2f30(A->list, 0, %s);'%(z,z),):
            T[f'{n}|{own}|{cv}']=V0+f'struct Rec {{ char b[{sz}]; }};\nstruct M_ {{ Rec* list; void* heap; Rec* cur; }};\nextern M_* A;\n'+X+f'extern "C" void fn_{a:08x}(Value*, {n}) {{ void* h = fn_0037a39c(A->heap, 0); if (!h) return; {own} {al} A->cur = A->list; }}\n'
    sv(a,T,4)
