typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a2900c(void*, void*);
void* memcpy(void*, const void*, unsigned int);
u32 stub_00a269d4(void* p0) { return 0; }
void fn_00a27744(void* a0, void* a1, void* a2)
{
    struct { u32 w[128]; } l116;
    struct { u32 w[131]; } l628;
    u32 l112;
    l112 = 512;
    memcpy(&l116, a1, l112);
    memcpy(&l628, a2, l112);
L_a277e0:;
    fn_00a2900c(&l116, &l628);
    if (stub_00a269d4(&l116) == 0) goto L_a27854;
    memcpy(a0, &l628, l112);
    goto L_a278c4;
L_a27854:;
    fn_00a2900c(&l628, &l116);
    if (stub_00a269d4(&l628) == 0) goto L_a277e0;
    memcpy(a0, &l116, l112);
L_a278c4:;
}
