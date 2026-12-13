typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
typedef struct S4* (*FN1)(int);
struct S4;
struct S4 {
    char _p0[12];
    u32 f_12;
    char _p16[4];
    u32 f_20;
    char _p24[16];
    u32 f_40;
};
struct SG10644 {
    u32 f_0;
};
extern struct SG10644 G10644;
extern char G10640[];
void fn_00a1d2c8(u32);
u32 fn_00a1d420(u32, void*, int);
u32 fn_00a1f7b0(u32);
void* memset(void*, int, unsigned int);
u32 stub_00a1c8cc(u32 p0) { return 0; }
u32 stub_00a1d0d4(u32 p0, void* p1, u32 p2, u32 p3) { return 0; }
u32 fn_00a1d0d4(u32 a0, FN1 a1, u32 a2, u32 a3)
{
    struct S4* l124;
    u32 l120;
    u32 l116;
    u32 l112;
    l124 = 0;
    if (a1 != 0) goto L_a1d128;
    return 0;
L_a1d128:;
    if (a0 == 128) goto L_a1d210;
    if (G10644.f_0 != 0) goto L_a1d210;
    l120 = 128;
    l112 = 0;
    l112 = stub_00a1d0d4(l120, (void*)(a1), a2, a3);
    l116 = fn_00a1d420(l112, G10640, 958);
    l120 = fn_00a1f7b0(l112);
    if (stub_00a1c8cc(l112) != 0) goto L_a1d204;
    fn_00a1d2c8(l112);
    goto L_a1d210;
L_a1d204:;
    G10644.f_0 = l112;
L_a1d210:;
    l124 = a1(776);
    if (l124 == 0) goto L_a1d2a0;
    memset(l124, 0, 776);
    l124->f_20 = a0;
    l124->f_12 = a2;
    l124->f_40 = a3;
L_a1d2a0:;
    return l124;
}
