typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S12;
struct S16;
struct S17;
struct S7;
struct S12 {
    struct S17* f_0;
};
struct S16 {
    char _p0[4];
    struct S17* f_4;
};
struct S17 {
    struct S16* f_0;
};
struct S7 {
    struct S16* f_0;
    struct S17* f_4;
    char _p8[4];
    u32 f_12;
    char _p16[16];
    struct S7* f_32;
    u32 f_36;
    u32 f_40;
    u32 f_44;
    u32 f_48;
};
struct SG10724 {
    struct S12* f_0;
};
extern struct SG10724 G10724;
struct S7* fn_00a3eed0(u32);
void fn_00a3fc2c(void*);
void stub_00a17b40(u32 p0) { }
void stub_00a17db4(void* p0, u32 p1) { }
void fn_00a1a1ac(u32 a0)
{
    struct S7* l116;
    struct S7* l120;
    u32 l112;
    l116 = fn_00a3eed0(a0);
    l112 = 0;
    if (l116 == 0) goto L_a1a414;
    goto L_a1a228;
L_a1a1fc:;
    stub_00a17db4(l116, l112);
    stub_00a17b40(l112);
L_a1a228:;
    l112 = l116->f_12;
    if (l112 != 0) goto L_a1a1fc;
    if (l116->f_36 == 0) goto L_a1a270;
    fn_00a3fc2c(&l116->f_36);
L_a1a270:;
    if (l116->f_32 == 0) goto L_a1a2bc;
    l120 = l116->f_32;
    fn_00a3fc2c(&l120);
    *(u32*)&l116->f_32 = 0;
L_a1a2bc:;
    if (l116->f_48 == 0) goto L_a1a2e8;
    fn_00a3fc2c(&l116->f_48);
L_a1a2e8:;
    if (l116->f_40 == 0) goto L_a1a314;
    fn_00a3fc2c(&l116->f_40);
L_a1a314:;
    if (l116->f_44 == 0) goto L_a1a340;
    fn_00a3fc2c(&l116->f_44);
L_a1a340:;
    if (G10724.f_0->f_0 != l116) goto L_a1a378;
    G10724.f_0->f_0 = l116->f_4;
L_a1a378:;
    l116->f_4->f_0 = l116->f_0;
    l116->f_0->f_4 = l116->f_4;
    if (G10724.f_0->f_0 != l116) goto L_a1a3e8;
    G10724.f_0->f_0 = 0;
L_a1a3e8:;
    l120 = l116;
    fn_00a3fc2c(&l120);
    *(u32*)&l116 = 0;
L_a1a414:;
}
