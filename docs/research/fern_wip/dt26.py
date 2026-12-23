from dt24 import *
if __name__=='__main__':
 for n in (36,40,44,48):
  D('0054ccd4',R+'extern "C" { int fn_005a6cfc(); u32 fn_0056fc44(void*, int); }\nextern "C" u32 __attribute__((noinline)) stub_0054bb50() { stub_any(); return 0; }\nstruct O { O(u32) __asm__("fn_00561e10"); ~O() __asm__("fn_0056f254"); char p[%d]; };\nextern "C" u32 fn_0054ccd4() { O o(stub_0054bb50()); return fn_0056fc44(&o, fn_005a6cfc()); }\n'%n,'.fn_0054ccd4')
 A6='u64, u64, float, float, float, float'; P6='u64 a, u64 b, float c, float d, float e, float f'
 C='struct C : RefBase { u32 a; float b, c, d; };\n'
 D('0018c5f4',R+C+f'extern float K_f;\nextern "C" void fn_0018c3c8({A6}, C, C, float);\nextern "C" void fn_0018c5f4({P6}, C x) {{ C y(x); fn_0018c3c8(a, b, c, d, e, f, x, y, 1.0f); }}\n','.fn_0018c5f4')
 D('0018c5f4',R+C+f'extern "C" void fn_0018c3c8({A6}, C, C, float = 1.0f);\nextern "C" void fn_0018c5f4({P6}, C x) {{ C y(x); fn_0018c3c8(a, b, c, d, e, f, y, x); }}\n','.fn_0018c5f4')
 D('003c7ca4',R+'extern "C" void* fn_00034a8c(void*);\ninline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nvoid operator delete(void* p, void* q) __asm__("fn_00bc39d0");\nstruct Q { Q(int) __asm__("fn_005458ac"); int x; };\nstruct T { char p[152]; Q* q; };\nextern "C" void fn_003c7ca4(T* t) { void* m = fn_00034a8c(t); t->q = new (m) Q(76 << 16); }\n','.fn_003c7ca4')
 D('003c7ca4',R+'struct Hp;\nvoid* operator new(__SIZE_TYPE__, int) __asm__("fn_00034a8c");\nvoid operator delete(void* p, int) __asm__("fn_00bc39d0");\nstruct Q { Q(int) __asm__("fn_005458ac"); int x; };\nstruct T { char p[152]; Q* q; };\nextern "C" void fn_003c7ca4(T* t) { t->q = new (1) Q(76 << 16); }\n','.fn_003c7ca4')
 # tail call ctor
 D('000461ec',R+F('0002b48c','void','void*, int')+F('00064498','void','void*')+'extern "C" __attribute__((noinline)) void stub_00043250(void*) { __asm__(""); }\nstruct Bs { char p[372]; };\nextern "C" void fn_0004b95c(void*);\nextern "C" void fn_0004b3a4(void*);\nstruct M : Bs { M() { fn_0004b95c(this); } ~M() { fn_0004b3a4(this); } };\nstruct M2 { int a[5]; M2() { } };\nstruct D : M { M2 a; int b; D(); };\nD::D() { int* q = &b; fn_0002b48c(q, 2); fn_00064498(&a); stub_00043250(this); }\n','._ZN1DC1Ev')
 V2='struct Bs { virtual ~Bs() {} };\nstruct D : Bs { %s; D(); virtual ~D(); };\n'
 for f in ('char p[32]; int a; char q[160]; u32 b : 4, c : 1, d : 11; u16 e; u16 f, g',):
  import itertools
  for p in itertools.permutations(('e = 0;','c = 0;','g = 0;','a = 0;','f = 0;')):
   D('0062a980',R+F('00046278','void','void*')+V2%f+'D::D() { '+' '.join(p)+' fn_00046278(q); }\n','._ZN1DC1Ev')
