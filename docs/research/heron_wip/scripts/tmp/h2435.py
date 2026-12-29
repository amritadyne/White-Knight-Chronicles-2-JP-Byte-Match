exec(open('/tmp/claude-0/mv.py').read())
SC='#define SC141 { register unsigned long long sc3 __asm__("3") = 500; register unsigned long long sc11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(sc3), "+r"(sc11) : : "r0","r4","r5","r6","r7","r8","r9","r10","r12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); }\n'
VF='typedef struct { u32 a, b, c, d; } __attribute__((aligned(16))) W4;\n'
import itertools
if k=='0':
  W('000eb78c',P0+MO+ER+'''#define PV(o, r, l) fn_00bc4a20(g_011c4420, (u64)g_011b3368 + o, (u32)(r), g_011c4450, l)
struct A { char p[32]; u32 a, b, c, d; }; struct R1 { u32 k[8]; }; struct Z { u32 m, n; int pr; u32 st; int a, b; }; 
struct Y { u32 a, b, c, d, e, f, g[4]; };
struct S { char p[28]; u32 k28, k32; void* k36; u32 k40, k44, k48, k52, k56, k60; u32 k64, k68, k72, k76, k80; char q[252]; u32 k336; }; extern "C" { extern const char g_011c4420[], g_011b3368[], g_011c4450[]; extern char g_01382ba8[]; int fn_010598a8(Y*, u32*); int fn_010598e8(Y*, Z*, u32*); 
int fn_@A(S* s, A* a) { @@o @@i int r = fn_010598a8(&y, &o.a); if (r < 0) { PV(48, r, 1143); return r; } s->k48 = o.a; @@q { fn_000ea240(s->k56, s->k60, 4); PV(48, r, 1154); return -2; } @@z r = fn_010598e8(&y, &z, &s->k44); if (r < 0) { PV(48, r, 1162); fn_000ea240(s->k52, s->k48, 5); fn_000ea240(s->k56, s->k60, 4); return r; } return 0; } }''',
  alts=[('@@z',['Z z = { m, s->k48, 620, 16384, 100, 1 };']),('@@o',['struct { u32 a, b, c, d; } o; ']),('@@q',['int m = fn_000ea390(128, o.a, 5); s->k52 = m; if (UL(m == 0))',]),('@@i',[' '.join(q) for q in itertools.permutations(['s->k64 = a->a; s->k68 = a->b; s->k72 = a->a; s->k76 = a->b; s->k80 = a->d;','s->k36 = g_01382ba8;','s->k336 = 0;','s->k40 = s->k28;','@@Y'])]),('@@Y',['Y y = { s->k64, s->k68, 0, 0, s->k72, s->k76 };','Y y = { a->a, a->b, 0, 0, a->a, a->b };','Y y = {0}; y.a = a->a; y.b = a->b; y.e = a->a; y.f = a->b;'])],flags='-O2',mx=999,show=60)
