typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[32];
    u32 f_32;
    u32 f_36;
    char _p40[224];
    u8 f_264;
};
void fn_00a20eb0(void*, u32, u32, u32, u32);
u32 fn_00a1f6cc(struct S0* a0, u32 a1, u32 a2)
{
    if (a0->f_32 != a2) goto L_a1f788;
    fn_00a20eb0(((&a0->f_264 - a0->f_32) + 256), a0->f_32, a0->f_36, a1, a2);
    return a2;
L_a1f788:;
    return 0;
}
