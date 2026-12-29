exec(open('build/heron/wt2.py').read())
HD='''struct HD { u32 k0, k4, k8; HD() __asm__("fn_00556538"); ~HD() __asm__("fn_00556554"); u8 ok() __asm__("fn_0055b318"); u16 id() __asm__("fn_00559934"); };
'''
OB='''struct Ob { char q[@OB]; Ob(u32) __asm__("fn_000c7484"); ~Ob() __asm__("fn_000c5c44"); }; extern "C" { int fn_000c52a8(Ob*, void*); void fn_000c5104(Ob*, void*, u32); void fn_000c4ac8(Ob*, void*); void fn_000c51c0(Ob*, void*); }
'''
GL='''extern "C" { void fn_00bc47c0(void*); void fn_00bc47d0(void*); void fn_00bc4620(void*, float, float, float, float); void fn_00bc4630(void*, int); void fn_00bc4640(void*, int, void*); void fn_00bc4920(void*); void fn_00bc4660(void*, int, int); void fn_00bc4740(void*, void*, int, int, void*); void fn_00bc4750(void*, int, int, int); void fn_00bc46a0(void*, int, int); void fn_00bc46b0(void*, int, void*); void fn_00bc46c0(void*, int, int, int, int, int); void fn_00bc4670(void*, int, int, int, int, int, int); void fn_00bc4bb0(void*, int, float, float, float, float); }
'''
def V(n,d): return ' '.join(d[i] if i in d else 'virtual void v%d();'%i for i in range(n+1))
A6='''struct A8 { char q[84]; void* k84; char q2[180]; void* k268; void* k272; }; struct A7 { u32 a, b; A8* k8; }; struct A6 { char q[80]; void* k80; char q2[24]; A7* k108; void* k112; }; extern A6* g_014a54b8;
'''
