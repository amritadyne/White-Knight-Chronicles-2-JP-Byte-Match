import dtt
from dt9 import *
import itertools
H0='extern "C" void fn_00bc3750(void*);\nvoid operator delete(void*) throw() __asm__("fn_01056574");\n'+'struct Z_ { ~Z_() {} };\nstatic inline void dec(volatile int* n) { --*n; }\nstatic inline void inc(volatile int* n) { ++*n; }\nstatic inline int get(volatile int* n) { return *n; }\nextern "C" void fn_000f3500(void*, void*, u32);\n'
IT={'a':'struct Arr { void* p; ~Arr() { if (p) { fn_00bc3750(p); p = 0; } } };\nstruct It { int k; Arr a; };\n',
'b':'struct Arr { void* p; void free() { if (p) { fn_00bc3750(p); p = 0; } } ~Arr() { free(); } };\nstruct It { int k; Arr a; };\n',
'c':'struct Arr { void* p; ~Arr() { if (p) { fn_00bc3750(p); p = 0; } } };\nstruct It { int k; Arr a; ~It() {} };\n',
'd':'struct Arr { void* p; void free() { if (p) { fn_00bc3750(p); p = 0; } } ~Arr() { free(); } };\nstruct It { int k; Arr a; ~It() {} };\n',
'e':'struct Arr { void* p; ~Arr() { void* q = p; if (q) { fn_00bc3750(q); p = 0; } } };\nstruct It { int k; Arr a; };\n'}
BKX={'p':'','q':' ~Bk() {}'}
RL={'1':('','if (p) { dec(&p->n); if (get(&p->n) == 0) delete p; p = 0; }'),
'2':(' void rel() { dec(&n); if (get(&n) == 0) delete this; }','if (p) { p->rel(); p = 0; }'),
'3':(' int rel() { dec(&n); return get(&n); }','if (p) { if (p->rel() == 0) delete p; p = 0; }')}
CP={'x':'~Ref() { free(); } Ref& operator=(const Ref& o) { if (this != &o) { free(); p = o.p; if (p) { inc(&p->n); get(&p->n); } } return *this; }',
'y':'~Ref() { free(); } void set(Bk* b) { free(); p = b; if (p) { inc(&p->n); get(&p->n); } } Ref& operator=(const Ref& o) { if (this != &o) set(o.p); return *this; }'}
def H(n,sz,i='a',b='p',r='1',c='x'):
    return H0+IT[i]+f'struct Bk : Z_ {{ int n; It e[{n}]; void operator delete(void* p) {{ fn_000f3500(0, p, {sz}); }}{RL[r][0]}{BKX[b]} }};\nstruct Ref {{ Bk* p; void free() {{ {RL[r][1]} }} {CP[c]} }};\n'
if __name__=='__main__':
  for k in itertools.product(IT,BKX,RL):
    print(''.join(k),end=' ')
    D('004d04cc',H(2,20,*k)+BS('000c3960','char q[56]; ')+'struct D : Bs { Ref r; virtual ~D(); };\nD::~D() {}\n')
  for k in itertools.product(IT,BKX,RL,CP):
    print(''.join(k),end=' ')
    D('000cd308',H(2,20,*k)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; a = k; b = j; }\n','._ZN1T3setERK3Refii')
