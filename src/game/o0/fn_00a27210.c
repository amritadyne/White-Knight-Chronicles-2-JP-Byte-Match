typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00a292e0(void*, void*);
void fn_00a29328(void*, u32);
void fn_00a293b0(void*, u32);
void fn_00a29470(void*, void*);
u32 fn_00a294b0(void*);
void* memcpy(void*, const void*, unsigned int);
void stub_00a26900(void* p0, int p1) { }
void stub_00a26c58(void* p0, u32 p1) { }
void fn_00a27210(void* a0, void* a1, void* a2)
{
    struct { u32 w[128]; } l128;
    struct { u32 w[128]; } l640;
    struct { u32 w[128]; } l1152;
    u32 l124;
    u32 l120;
    u32 l116;
    u32 l112;
    l124 = 0;
    l120 = 0;
    l116 = 0;
    l112 = 512;
    memcpy(&l128, a1, l112);
    memcpy(&l640, a2, l112);
    l124 = fn_00a294b0(&l128);
    l120 = fn_00a294b0(&l640);
    l116 = l120;
    stub_00a26900(&l1152, 0);
    if (l124 <= l120) goto L_a2735c;
    fn_00a293b0(&l640, (l124 - l120));
    l120 = l124;
    goto L_a2735c;
L_a2735c:;
    if (l124 < l116) goto L_a27474;
    if (l124 >= l120) goto L_a273ac;
    fn_00a29328(&l640, (l120 - l124));
    l120 = l124;
L_a273ac:;
    if (fn_00a292e0(&l128, &l640) == 0) goto L_a2743c;
    fn_00a29470(&l128, &l640);
    l124 = fn_00a294b0(&l128);
    stub_00a26c58(&l1152, (l120 - l116));
    goto L_a2735c;
L_a2743c:;
    if (l120 <= l116) goto L_a27474;
    fn_00a29328(&l640, 1);
    l120 = (l120 + -1);
    goto L_a2735c;
L_a27474:;
    memcpy(a0, &l1152, l112);
}
