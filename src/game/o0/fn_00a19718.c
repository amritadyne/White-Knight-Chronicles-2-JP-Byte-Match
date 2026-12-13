typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S6;
struct S6 {
    char _p0[8];
    u32 f_8;
    u32 f_12;
    u32 f_16;
    void* f_20;
    void* f_24;
    u32 f_28;
};
u32 fn_00a3ee88(u32);
u32 fn_00a3eed0(u32);
void* memcpy(void*, const void*, unsigned int);
u32 stub_00a179c4(u32 p0) { return 0; }
struct S6* stub_00a17a54(void) { return 0; }
void stub_00a17c54(u32 p0, void* p1) { }
struct S6* stub_00a17d14(u32 p0, u32 p1) { return 0; }
void stub_00a1864c(u32 p0, u32 p1, u32 p2, u32 p3) { }
void stub_00a19060(u32 p0, u32 p1, u32 p2, u32 p3) { }
u32 fn_00a19718(u32 a0, u32 a1, u32 a2, u32 a3)
{
    u32 l124;
    struct S6* l120;
    struct S6* l116;
    u32 l112;
    l124 = 0;
    l120 = 0;
    l116 = 0;
    l124 = fn_00a3eed0(a0);
    if (l124 != 0) goto L_a19798;
    return -1;
L_a19798:;
    l120 = stub_00a17d14(l124, a1);
    if (l120 != 0) goto L_a197d4;
    return -1;
L_a197d4:;
    l124 = fn_00a3eed0(a2);
    if (l124 != 0) goto L_a19808;
    return -1;
L_a19808:;
    l116 = stub_00a17d14(l124, a3);
    if (l116 != 0) goto L_a19870;
    l116 = stub_00a17a54();
    l116->f_8 = a3;
    stub_00a17c54(l124, l116);
L_a19870:;
    if (fn_00a3ee88(l120->f_16) != 0) goto L_a198dc;
    stub_00a1864c(a2, a3, l120->f_12, l120->f_16);
L_a198dc:;
    if (stub_00a179c4(l120->f_28) != 0) goto L_a199d4;
    l112 = 268;
    stub_00a19060(a2, a3, l120->f_12, l120->f_28);
    memcpy(l116->f_20, l120->f_20, l112);
    memcpy(l116->f_24, l120->f_24, l112);
L_a199d4:;
    return 0;
}
