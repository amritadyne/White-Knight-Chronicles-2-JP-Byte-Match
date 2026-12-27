// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_002e3f84(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_002e4124(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_002e43d8_vc0 {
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
    virtual int vf76(void*, void*);
};
int fn_002e43d8(void* a0, void* a1, void* a2) {
    int t0;
    int t1;
    int t2;
    int v0;
    if ((int)((u32)(a2) & 0xf0000000) != (int)((u32)(a1) & 0xf0000000)) {
        return (int)(0);
    }
    if ((int)((u32)(a2) & 0xf0000000) != (int)(0)) {
        if ((int)((u32)(a2) & 0xf0000000) != (int)(268435456)) {
            return (int)(0);
        }
        t0 = stub_002e3f84((void*)(a0));
        v0 = (int)(t0);
    } else {
        t1 = stub_002e4124((void*)(a0));
        v0 = (int)(t1);
    }
    if ((int)(v0) == (int)(0)) {
        return (int)(0);
    }
    t2 = ((unk_002e43d8_vc0*)(v0))->vf76((void*)(a1), (void*)(a2));
    return (int)((int)((u32)(t2) & 0xff));
}

}
