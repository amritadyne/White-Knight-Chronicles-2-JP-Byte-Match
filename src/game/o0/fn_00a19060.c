typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S6;
struct S6 {
    char _p0[8];
    u32 f_8;
    u32 f_12;
    char _p16[4];
    u32 f_20;
    u32 f_24;
    void* f_28;
};
void fn_00a200e8(u32, void*);
u32 fn_00a3eed0(u32);
void fn_00a3fdbc(void*, int);
void* memcpy(void*, const void*, unsigned int);
u32 stub_00a179c4(void* p0) { return 0; }
struct S6* stub_00a17a54(void) { return 0; }
void stub_00a17c54(u32 p0, void* p1) { }
struct S6* stub_00a17d14(u32 p0, u32 p1) { return 0; }
u32 fn_00a19060(u32 a0, u32 a1, u32 a2, void* a3)
{
    u32 l120;
    struct S6* l116;
    u32 l112;
    l120 = fn_00a3eed0(a0);
    l116 = 0;
    l112 = 64;
    if (l120 == 0) goto L_a190e8;
    if (stub_00a179c4(a3) == 0) goto L_a190f4;
L_a190e8:;
    return -1;
L_a190f4:;
    l116 = stub_00a17d14(l120, a1);
    if (l116 != 0) goto L_a1915c;
    l116 = stub_00a17a54();
    l116->f_8 = a1;
    stub_00a17c54(l120, l116);
L_a1915c:;
    l116->f_12 = a2;
    if (l116->f_28 != 0) goto L_a1919c;
    fn_00a3fdbc(&l116->f_28, 64);
L_a1919c:;
    if (l116->f_20 != 0) goto L_a191cc;
    fn_00a3fdbc(&l116->f_20, 268);
L_a191cc:;
    if (l116->f_24 != 0) goto L_a191fc;
    fn_00a3fdbc(&l116->f_24, 268);
L_a191fc:;
    memcpy(l116->f_28, a3, l112);
    if (l116->f_12 != 1) goto L_a1929c;
    fn_00a200e8(l116->f_20, a3);
    fn_00a200e8(l116->f_24, a3);
L_a1929c:;
    return 0;
}
