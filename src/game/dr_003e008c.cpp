#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_003d5188(void* p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
static int __attribute__((noinline)) stub_003d526c(void* p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
static int __attribute__((noinline)) stub_003d534c(void* p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
static int __attribute__((noinline)) stub_003dcb08(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static int __attribute__((noinline)) stub_003dcb6c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003df774(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003df9a4(void* p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
static int __attribute__((noinline)) stub_003dfb8c(void* p0, void* p1, u8 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
void* fn_00bc2f30(void*, int, int);
struct Fl { char p0[15360]; s16 a15614[128]; char p1[704]; s16 a16350[16]; char p2[704]; s16 a17086[16]; char p3[704]; s16 a17806[8]; };
typedef char ck[__builtin_offsetof(Fl,a16350)==16320&&__builtin_offsetof(Fl,a17086)==17056&&__builtin_offsetof(Fl,a17806)==17792?1:-1];


struct unk_003e008c_a0_4;
struct unk_003e008c_a0_4 {
    char pad_0[16352];
    u8 f_3fe0;
    char pad_3fe1[735];
    u8 f_42c0;
};
struct unk_003e008c_a0 {
    char pad_0[4];
    unk_003e008c_a0_4* f_4;
    u32 f_8;
};
extern char g_003e008c_0[];
extern char g_003e008c_1[];
extern char g_003e008c_2[];
extern char g_003e008c_3[];
extern char g_003e008c_4[];
extern char g_003e008c_5[];
extern char g_003e008c_6[];
extern char g_003e008c_7[];
extern char g_003e008c_8[];
extern char g_003e008c_9[];
extern char g_003e008c_10[];
extern char g_003e008c_11[];
extern char g_003e008c_12[];
extern char g_003e008c_13[];
extern char g_003e008c_14[];
extern char g_003e008c_15[];
extern char g_003e008c_16[];
extern char g_003e008c_17[];
int fn_003e008c(unk_003e008c_a0* a0) {
    int t0;
    int t1;
    int t2;
    int t3;
    int t4;
    int t5;
    int t6;
    int t7;
    int t8;
    int t9;
    int t10;
    int t53;
    int t54;
    int v0;
    int v2;
    int v3;
    int v5;
    int v6;
    int v8;
    int v9;
    int v11;
    t0 = stub_003df774((void*)(a0), (void*)"HelpAppear9001");
    t1 = stub_003df774((void*)(a0), (void*)"HelpRead9001");
    t2 = stub_003df774((void*)(a0), (void*)"HelpAlready9001");
    t3 = stub_003df774((void*)(a0), (void*)"HelpAppear0406");
    t4 = stub_003df774((void*)(a0), (void*)"HelpRead0406");
    t5 = stub_003df774((void*)(a0), (void*)"HelpAlready0406");
    t6 = stub_003df774((void*)(a0), (void*)"HelpAppear0505");
    t7 = stub_003df774((void*)(a0), (void*)"HelpRead0505");
    t8 = stub_003df774((void*)(a0), (void*)"HelpAlready0505");
    t9 = stub_003df774((void*)(a0), (void*)"Appear-bf22");
    t10 = stub_003df774((void*)(a0), (void*)"Already-bf22");
    stub_003df9a4((void*)(a0), (int)(1), (int)(1101), (int)(0));
    stub_003df9a4((void*)(a0), (int)(1401), (int)(1701), (int)(0));
    stub_003df9a4((void*)(a0), (int)(6000), (int)(6050), (int)(0));
    stub_003df9a4((void*)(a0), (int)(6050), (int)(6100), (int)(0));
    stub_003df9a4((void*)(a0), (int)(6100), (int)(6150), (int)(0));
    stub_003df9a4((void*)(a0), (int)(7001), (int)(8001), (int)(0));
    stub_003df9a4((void*)(a0), (int)(8001), (int)(8100), (int)(0));
    stub_003df9a4((void*)(a0), (int)(8100), (int)(8170), (int)(0));
    stub_003df9a4((void*)(a0), (int)(8173), (int)(8175), (int)(0));
    stub_003df9a4((void*)(a0), (int)(8178), (int)(8181), (int)(0));
    stub_003df9a4((void*)(a0), (int)(8184), (int)(8188), (int)(0));
    stub_003dfb8c((void*)(a0), (void*)"HelpAppear9001", (u8)((u8)t0));
    stub_003dfb8c((void*)(a0), (void*)"HelpRead9001", (u8)((u8)t1));
    stub_003dfb8c((void*)(a0), (void*)"HelpAlready9001", (u8)((u8)t2));
    stub_003dfb8c((void*)(a0), (void*)"HelpAppear0406", (u8)((u8)t3));
    stub_003dfb8c((void*)(a0), (void*)"HelpRead0406", (u8)((u8)t4));
    stub_003dfb8c((void*)(a0), (void*)"HelpAlready0406", (u8)((u8)t5));
    stub_003dfb8c((void*)(a0), (void*)"HelpAppear0505", (u8)((u8)t6));
    stub_003dfb8c((void*)(a0), (void*)"HelpRead0505", (u8)((u8)t7));
    stub_003dfb8c((void*)(a0), (void*)"HelpAlready0505", (u8)((u8)t8));
    stub_003dfb8c((void*)(a0), (void*)"Appear-bf22", (u8)((u8)t9));
    stub_003dfb8c((void*)(a0), (void*)"Already-bf22", (u8)((u8)t10));
    stub_003d5188((void*)(a0), (int)(501), (int)(521), (int)(0));
    stub_003d5188((void*)(a0), (int)(601), (int)(900), (int)(0));
    stub_003d5188((void*)(a0), (int)(901), (int)(960), (int)(0));
    stub_003d5188((void*)(a0), (int)(1000), (int)(1016), (int)(0));
    stub_003d5188((void*)(a0), (int)(1016), (int)(1021), (int)(0));
    stub_003d5188((void*)(a0), (int)(1022), (int)(1024), (int)(0));
    stub_003d526c((void*)(a0), (int)(601), (int)(1001), (int)(0));
    stub_003d526c((void*)(a0), (int)(1001), (int)(1003), (int)(0));
    stub_003d526c((void*)(a0), (int)(1004), (int)(1024), (int)(0));
    stub_003d534c((void*)(a0), (int)(971), (int)(990), (int)(0));
    stub_003d534c((void*)(a0), (int)(992), (int)(1024), (int)(0));
    { Fl* p = (Fl*)a0->f_4; for (int i = 127; i >= 0; i--) p->a15614[i] = 0; }
    { Fl* p = (Fl*)a0->f_4; for (int i = 15; i >= 0; i--) p->a16350[i] = 0; }
    fn_00bc2f30((void*)((&a0->f_4->f_3fe0)), (int)(0), (int)(64));
    fn_00bc2f30((void*)((char*)a0->f_4 + 16416), (int)(0), (int)(128));
    fn_00bc2f30((void*)((char*)a0->f_4 + 16544), (int)(0), (int)(256));
    fn_00bc2f30((void*)((char*)a0->f_4 + 16800), (int)(0), (int)(256));
    { Fl* p = (Fl*)a0->f_4; for (int i = 15; i >= 0; i--) p->a17086[i] = 0; }
    fn_00bc2f30((void*)((&a0->f_4->f_42c0)), (int)(0), (int)(64));
    fn_00bc2f30((void*)((char*)a0->f_4 + 17152), (int)(0), (int)(128));
    fn_00bc2f30((void*)((char*)a0->f_4 + 17280), (int)(0), (int)(256));
    fn_00bc2f30((void*)((char*)a0->f_4 + 17536), (int)(0), (int)(256));
    { Fl* p = (Fl*)a0->f_4; for (int i = 7; i >= 0; i--) p->a17806[i] = 0; }
    fn_00bc2f30((void*)(a0->f_8), (int)(0), (int)(7256));
    t53 = stub_003dcb6c((void*)(a0), (void*)"NewGamePlusCount");
    if ((int)((int)(short)(t53)) > (int)(-1)) {
        t54 = stub_003dcb08((void*)(a0), (void*)"NewGamePlusCount", (int)((int)(short)(t53 + 1)));
    }
    return (int)(1);
}

}
