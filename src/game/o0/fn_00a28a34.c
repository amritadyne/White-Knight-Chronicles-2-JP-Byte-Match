typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a28f74(void*, void*, void*, void*);
u32 fn_00a29208(void*, void*);
u32 fn_00a29250(void*, void*);
void fn_00a29438(void*, void*);
void fn_00a29470(void*, void*);
void fn_00a29508(void*, void*, void*);
u32 fn_00a29678(void*, u32, u32);
void* memcpy(void*, const void*, unsigned int);
void stub_00a26900(void* p0, u32 p1) { }
u32 stub_00a269d4(void* p0) { return 0; }
u32 stub_00a26a58(void* p0) { return 0; }
void stub_00a26d94(void* p0, int p1) { }
void stub_00a27068(void* p0, void* p1, void* p2) { }
void stub_00a274c0(void* p0, void* p1, void* p2, void* p3) { }
void stub_00a282a0(void* p0, u32 p1) { }
void fn_00a28a34(void* a0, void* a1, u32 a2, u32 a3)
{
    struct { u32 w[128]; } l116;
    struct { u32 w[128]; } l628;
    struct { u32 w[128]; } l1140;
    struct { u32 w[131]; } l1652;
    u32 l112;
    l112 = 512;
    stub_00a26900(a1, 0);
L_a28a84:;
    stub_00a282a0(&l628, (a3 >> 1));
    if (fn_00a29678(&l628, a2, (((a3 >> 1) + 31) >> 5)) == 1) goto L_a28a84;
L_a28ae8:;
    memcpy(&l116, &l628, l112);
L_a28b1c:;
    stub_00a282a0(&l628, (a3 >> 1));
    if (fn_00a29678(&l628, a2, (((a3 >> 1) + 31) >> 5)) == 1) goto L_a28b1c;
    fn_00a29508(&l1652, &l628, &l116);
    memcpy(a0, &l1652, l112);
    stub_00a26d94(&l1652, 1);
    fn_00a29470(&l1652, &l628);
    fn_00a29470(&l1652, &l116);
    stub_00a26900(&l116, 1);
    stub_00a26900(&l628, a2);
    stub_00a274c0(&l1652, &l628, a1, &l1140);
    fn_00a29438(a1, &l116);
    stub_00a27068(&l1140, &l628, &l1140);
    goto L_a28ce4;
L_a28ce4:;
    if (fn_00a29208(&l628, &l1140) == 0) goto L_a28df0;
    if (fn_00a29250(&l116, a1) == 0) goto L_a28d5c;
    fn_00a29438(&l116, &l1652);
L_a28d5c:;
    fn_00a29470(&l116, a1);
    fn_00a29470(&l628, &l1140);
    if (stub_00a26a58(&l628) == 0) goto L_a28ce4;
    memcpy(a1, &l116, l112);
    goto L_a28edc;
L_a28df0:;
    if (fn_00a29250(&l628, &l1140) == 0) goto L_a28ec8;
    if (fn_00a29250(a1, &l116) == 0) goto L_a28e68;
    fn_00a29438(a1, &l1652);
L_a28e68:;
    fn_00a29470(a1, &l116);
    fn_00a29470(&l1140, &l628);
    if (stub_00a26a58(&l1140) != 0) goto L_a28edc;
    goto L_a28ce4;
L_a28ec8:;
    stub_00a26900(a1, 0);
L_a28edc:;
    if (stub_00a269d4(a1) != 0) goto L_a28ae8;
    stub_00a26900(&l116, a2);
    fn_00a28f74(&l116, a1, &l116, &l1652);
    stub_00a26a58(&l116);
}
