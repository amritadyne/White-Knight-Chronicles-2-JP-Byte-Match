typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S12;
struct S6;
struct S12 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
    u32 f_16;
    u32 f_20;
    u32 f_24;
    u32 f_28;
    u32 f_32;
    u32 f_36;
    u32 f_40;
    u32 f_44;
    u32 f_48;
    u32 f_52;
    u32 f_56;
    u32 f_60;
};
struct S6 {
    char _p0[8];
    u32 f_8;
    u32 f_12;
    struct S12* f_16;
};
u32 fn_00a3ee88(void*);
u32 fn_00a3eed0(u32);
void fn_00a3fdbc(void*, int);
void* memcpy(void*, const void*, unsigned int);
struct S6* stub_00a17a54(void) { return 0; }
void stub_00a17c54(u32 p0, void* p1) { }
struct S6* stub_00a17d14(u32 p0, u32 p1) { return 0; }
u32 fn_00a1864c(u32 a0, u32 a1, u32 a2, void* a3)
{
    u32 l120;
    struct S6* l116;
    u32 l112;
    l120 = fn_00a3eed0(a0);
    l116 = 0;
    if (l120 != 0) goto L_a186bc;
    return -1;
L_a186bc:;
    l116 = stub_00a17d14(l120, a1);
    if (l116 != 0) goto L_a18724;
    l116 = stub_00a17a54();
    l116->f_8 = a1;
    stub_00a17c54(l120, l116);
L_a18724:;
    l116->f_12 = a2;
    if (fn_00a3ee88(a3) == 0) goto L_a187fc;
    if (l116->f_16 == 0) goto L_a18870;
    __builtin_memset(l116->f_16, 0, 64);
    goto L_a18870;
L_a187fc:;
    l112 = 64;
    if (l116->f_16 != 0) goto L_a18834;
    fn_00a3fdbc(&l116->f_16, 64);
L_a18834:;
    memcpy(l116->f_16, a3, l112);
L_a18870:;
    return 0;
}
