typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S5;
struct S2 {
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
struct S5 {
    char _p0[16];
    void* f_16;
};
u32 fn_00a3ee88(void*);
u32 fn_00a3eed0(u32);
void* memcpy(void*, const void*, unsigned int);
struct S5* stub_00a17d14(u32 p0, u32 p1) { return 0; }
u32 fn_00a18898(u32 a0, u32 a1, struct S2* a2)
{
    u32 l120;
    struct S5* l116;
    u32 l112;
    l120 = fn_00a3eed0(a0);
    l116 = 0;
    l112 = 64;
    if (l120 == 0) goto L_a1899c;
    l116 = stub_00a17d14(l120, a1);
    if (l116 == 0) goto L_a1899c;
    if (fn_00a3ee88(l116->f_16) != 0) goto L_a1899c;
    memcpy(a2, l116->f_16, l112);
    return 0;
L_a1899c:;
    if (a2 == 0) goto L_a18a30;
    __builtin_memset(a2, 0, 64);
L_a18a30:;
    return -1;
}
