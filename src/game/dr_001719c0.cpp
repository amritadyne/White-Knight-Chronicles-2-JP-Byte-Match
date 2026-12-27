#include "wkc2.h"

extern "C" {

int fn_000c09dc(void*, int, int, int, int, int);
static void __attribute__((noinline)) stub_001690f4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_0016b538(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_0016b6b8(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_00170b84(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_00170d78(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_001717c4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
void fn_00234188(void*);
void* fn_002e4124(void*);
extern "C" void** g_014fae3c;
#define G (g_014fae3c)
void fn_0054dfb8(void);

struct unk_001719c0_a0_10c;
struct unk_001719c0_a0_10c {
    char pad_0[4320];
    u32 f_10e0;
};
struct unk_001719c0_a0 {
    char pad_0[268];
    unk_001719c0_a0_10c* f_10c;
    u32 f_110;
};
struct unk_001719c0_a1 {
    char pad_0[4];
    u32 f_4;
};
struct unk_001719c0_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8();
    virtual void vf9();
    virtual void vf10();
    virtual void vf11();
    virtual void vf12();
    virtual void vf13();
    virtual void vf14();
    virtual void vf15();
    virtual void vf16();
    virtual void vf17();
    virtual void vf18();
    virtual void vf19();
    virtual void vf20();
    virtual void vf21();
    virtual void vf22();
    virtual void vf23();
    virtual void vf24();
    virtual void vf25();
    virtual void vf26();
    virtual void vf27();
    virtual void vf28();
    virtual void vf29();
    virtual void vf30();
    virtual void vf31();
    virtual void vf32();
    virtual void vf33();
    virtual void vf34();
    virtual void vf35();
    virtual void vf36();
    virtual void vf37();
    virtual void vf38();
    virtual void vf39();
    virtual void vf40();
    virtual void vf41();
    virtual void vf42();
    virtual void vf43();
    virtual void vf44();
    virtual void vf45();
    virtual void vf46();
    virtual void vf47();
    virtual void vf48();
    virtual void vf49();
    virtual void vf50();
    virtual void vf51();
    virtual void vf52();
    virtual void vf53();
    virtual void vf54();
    virtual void vf55();
    virtual void vf56();
    virtual void vf57();
    virtual void vf58();
    virtual void vf59();
    virtual void vf60();
    virtual void vf61();
    virtual void vf62();
    virtual void vf63();
    virtual void vf64();
    virtual void vf65();
    virtual void vf66();
    virtual void vf67();
    virtual void vf68();
    virtual void vf69();
    virtual void vf70();
    virtual void vf71();
    virtual void vf72();
    virtual void vf73();
    virtual void vf74();
    virtual void vf75();
    virtual void vf76();
    virtual void vf77();
    virtual void vf78();
    virtual void vf79();
    virtual void vf80();
    virtual void vf81();
    virtual void vf82();
    virtual void vf83();
    virtual void vf84();
    virtual void vf85();
    virtual void vf86();
    virtual void vf87();
    virtual void vf88();
    virtual int vf89(void);
};
struct unk_001719c0_vc1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8();
    virtual void vf9();
    virtual void vf10();
    virtual void vf11();
    virtual void vf12();
    virtual void vf13();
    virtual void vf14();
    virtual void vf15();
    virtual void vf16();
    virtual void vf17();
    virtual void vf18();
    virtual void vf19();
    virtual void vf20();
    virtual void vf21();
    virtual void vf22();
    virtual void vf23();
    virtual void vf24();
    virtual void vf25();
    virtual void vf26();
    virtual void vf27();
    virtual void vf28();
    virtual void vf29();
    virtual void vf30();
    virtual void vf31();
    virtual void vf32();
    virtual void vf33();
    virtual void vf34();
    virtual void vf35();
    virtual void vf36();
    virtual void vf37();
    virtual void vf38();
    virtual void vf39();
    virtual void vf40();
    virtual void vf41();
    virtual void vf42();
    virtual void vf43();
    virtual void vf44();
    virtual void vf45();
    virtual void vf46();
    virtual void vf47();
    virtual void vf48();
    virtual void vf49();
    virtual void vf50();
    virtual void vf51();
    virtual void vf52();
    virtual void vf53();
    virtual void vf54();
    virtual void vf55();
    virtual void vf56();
    virtual void vf57();
    virtual void vf58();
    virtual void vf59();
    virtual void vf60();
    virtual void vf61();
    virtual void vf62();
    virtual void vf63();
    virtual void vf64();
    virtual void vf65();
    virtual void vf66();
    virtual void vf67();
    virtual void vf68();
    virtual void vf69();
    virtual void vf70();
    virtual void vf71();
    virtual void vf72();
    virtual void vf73();
    virtual void vf74();
    virtual void vf75();
    virtual void vf76();
    virtual void vf77();
    virtual void vf78();
    virtual void vf79();
    virtual void vf80();
    virtual void vf81();
    virtual void vf82();
    virtual void vf83();
    virtual void vf84();
    virtual void vf85();
    virtual void vf86();
    virtual void vf87();
    virtual void vf88();
    virtual int vf89(void);
};
extern char g_001719c0_0[];
extern char g_001719c0_1[];
extern char g_001719c0_2[];
extern char g_001719c0_3[];
struct Pr { u32 v; }; struct Bt { u32 a:20, b:1, c:11; };
static inline void st1(unk_001719c0_a0_10c* p) { p->f_10e0 |= 0x800; }
static inline void st2(unk_001719c0_a0* p, u32 v) { p->f_110 = v; }
int fn_001719c0(unk_001719c0_a0* a0, unk_001719c0_a1* a1) {
    switch (a1->f_4) {
    case 309: case 319:
        fn_00234188((void*)(FIELD(u32, g_001719c0_1, 0) + 30392));
        if ((u8)(((unk_001719c0_vc0*)(fn_002e4124(*G)))->vf89())) { } else stub_001690f4(a0->f_10c);
        stub_00170d78(a0->f_10c); stub_00170b84(a0->f_10c); fn_0054dfb8(); break;
    case 301: fn_000c09dc(a0, 2, 302, 0, 0, 5); break;
    case 313: stub_0016b6b8(a0->f_10c); a0->f_110 = a1->f_4; break;
    case 311: stub_0016b6b8(a0->f_10c); stub_001717c4(a0->f_10c); a0->f_110 = a1->f_4; ((Bt*)&a0->f_10c->f_10e0)->b = 1;
        if ((u8)(((unk_001719c0_vc1*)(fn_002e4124(*G)))->vf89())) stub_0016b538(a0->f_10c); else stub_001690f4(a0->f_10c); break;
    
    }
    return 0;
}

}
