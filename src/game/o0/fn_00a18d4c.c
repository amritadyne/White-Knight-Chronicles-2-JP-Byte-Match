typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S4;
struct S4 {
    char _p0[24];
    u32 f_24;
    u32 f_28;
    char _p32[8];
    u32 f_40;
    u32 f_44;
    void* f_48;
};
void fn_00a200e8(u32, void*);
struct S4* fn_00a3eed0(u32);
void fn_00a3fdbc(void*, int);
void* memcpy(void*, const void*, unsigned int);
u32 stub_00a179c4(void* p0) { return 0; }
u32 fn_00a18d4c(u32 a0, u32 a1, u32 a2, void* a3)
{
    struct S4* l116;
    u32 l112;
    l116 = fn_00a3eed0(a0);
    l112 = 64;
    if (l116 == 0) goto L_a18dcc;
    if (stub_00a179c4(a3) == 0) goto L_a18dd8;
L_a18dcc:;
    return -1;
L_a18dd8:;
    if (l116->f_48 != 0) goto L_a18e08;
    fn_00a3fdbc(&l116->f_48, 64);
L_a18e08:;
    if (l116->f_40 != 0) goto L_a18e38;
    fn_00a3fdbc(&l116->f_40, 268);
L_a18e38:;
    if (l116->f_44 != 0) goto L_a18e68;
    fn_00a3fdbc(&l116->f_44, 268);
L_a18e68:;
    l116->f_28 = a2;
    l116->f_24 = a1;
    memcpy(l116->f_48, a3, l112);
    fn_00a200e8(l116->f_40, a3);
    fn_00a200e8(l116->f_44, a3);
    return 0;
}
