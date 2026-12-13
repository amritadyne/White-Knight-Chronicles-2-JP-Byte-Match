typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S5;
struct S5 {
    char _p0[28];
    void* f_28;
};
u32 fn_00a3eed0(u32);
void* memcpy(void*, const void*, unsigned int);
void* memset(void*, int, unsigned int);
u32 stub_00a179c4(void* p0) { return 0; }
struct S5* stub_00a17d14(u32 p0, u32 p1) { return 0; }
u32 fn_00a192c4(u32 a0, u32 a1, void* a2)
{
    u32 l120;
    struct S5* l116;
    u32 l112;
    l120 = fn_00a3eed0(a0);
    l116 = 0;
    l112 = 64;
    if (l120 == 0) goto L_a19334;
    if (a2 != 0) goto L_a19340;
L_a19334:;
    return -1;
L_a19340:;
    l116 = stub_00a17d14(l120, a1);
    if (l116 == 0) goto L_a19394;
    if (stub_00a179c4(l116->f_28) == 0) goto L_a193c8;
L_a19394:;
    memset(a2, 0, 64);
    return -1;
L_a193c8:;
    memcpy(a2, l116->f_28, l112);
    return 0;
}
