typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00a292e0(void*, void*);
void fn_00a29328(void*, u32);
void fn_00a293b0(void*, u32);
void fn_00a29470(void*, void*);
u32 fn_00a294b0(void*);
void* memcpy(void*, const void*, unsigned int);
void stub_00a26900(u32 p0, int p1) { }
void stub_00a26c58(u32 p0, u32 p1) { }
void fn_00a274c0(void* a0, void* a1, u32 a2, void* a3)
{
    struct { u32 w[128]; } l128;
    u32 l124;
    u32 l120;
    u32 l116;
    u32 l112;
    l124 = 0;
    l120 = 0;
    l116 = 0;
    l112 = 512;
    memcpy(&l128, a1, l112);
    memcpy(a3, a0, l112);
    l124 = fn_00a294b0(a3);
    l120 = fn_00a294b0(&l128);
    l116 = l120;
    stub_00a26900(a2, 0);
    if (l124 <= l120) goto L_a27614;
    fn_00a293b0(&l128, (l124 - l120));
    l120 = l124;
    goto L_a27614;
L_a27614:;
    if (l124 < l116) goto L_a2772c;
    if (l124 >= l120) goto L_a27664;
    fn_00a29328(&l128, (l120 - l124));
    l120 = l124;
L_a27664:;
    if (fn_00a292e0(a3, &l128) == 0) goto L_a276f4;
    fn_00a29470(a3, &l128);
    l124 = fn_00a294b0(a3);
    stub_00a26c58(a2, (l120 - l116));
    goto L_a27614;
L_a276f4:;
    if (l120 <= l116) goto L_a2772c;
    fn_00a29328(&l128, 1);
    l120 = (l120 + -1);
    goto L_a27614;
L_a2772c:;
}
