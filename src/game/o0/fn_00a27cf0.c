typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a2859c(void*, u32, void*, void*);
void fn_00a28f74(void*, void*, void*, void*);
void fn_00a29328(void*, u32);
void* memcpy(void*, const void*, unsigned int);
u32 stub_00a26a58(void* p0) { return 0; }
u32 stub_00a26afc(void* p0, void* p1) { return 0; }
u32 stub_00a26bb8(void* p0, u32 p1) { return 0; }
void stub_00a26e70(void* p0, int p1) { }
u32 fn_00a27cf0(void* a0, u32 a1)
{
    struct { u32 w[128]; } l124;
    struct { u32 w[128]; } l636;
    struct { u32 w[129]; } l1148;
    u32 l120;
    u32 l116;
    u32 l112;
    l120 = 0;
    l116 = 0;
    l112 = 512;
    memcpy(&l124, a0, l112);
    stub_00a26e70(&l124, 1);
    memcpy(&l636, &l124, l112);
    l120 = 0;
L_a27db0:;
    if (stub_00a26bb8(&l636, l120) != 0) goto L_a27de8;
    l120 = (l120 + 1);
    goto L_a27db0;
L_a27de8:;
    if (l120 == 0) goto L_a27e14;
    fn_00a29328(&l636, l120);
L_a27e14:;
    fn_00a2859c(&l1148, a1, &l636, a0);
    if (stub_00a26a58(&l1148) != 0) goto L_a27e90;
    if (stub_00a26afc(&l1148, &l124) == 0) goto L_a27e9c;
L_a27e90:;
    return 1;
L_a27e9c:;
    l116 = 1;
    goto L_a27f48;
L_a27ea8:;
    fn_00a28f74(&l1148, &l1148, &l1148, a0);
    if (stub_00a26afc(&l1148, &l124) == 0) goto L_a27f14;
    return 1;
L_a27f14:;
    if (stub_00a26a58(&l1148) == 0) goto L_a27f3c;
    return 0;
L_a27f3c:;
    l116 = (l116 + 1);
L_a27f48:;
    if (l116 < l120) goto L_a27ea8;
    return 0;
}
