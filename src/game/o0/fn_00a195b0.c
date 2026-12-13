typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S4;
struct S4 {
    char _p0[20];
    void* f_20;
    void* f_24;
    void* f_28;
};
u32 fn_00a3eed0(u32);
void* memset(void*, int, unsigned int);
struct S4* stub_00a17d14(u32 p0, u32 p1) { return 0; }
void fn_00a195b0(u32 a0, u32 a1)
{
    u32 l116;
    struct S4* l112;
    l116 = fn_00a3eed0(a0);
    l112 = 0;
    if (l116 == 0) goto L_a19700;
    l112 = stub_00a17d14(l116, a1);
    if (l112 == 0) goto L_a19700;
    if (l112->f_28 == 0) goto L_a19678;
    memset(l112->f_28, 0, 64);
L_a19678:;
    if (l112->f_20 == 0) goto L_a196bc;
    memset(l112->f_20, 0, 268);
L_a196bc:;
    if (l112->f_24 == 0) goto L_a19700;
    memset(l112->f_24, 0, 268);
L_a19700:;
}
