typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[32];
    u32 f_32;
    char _p36[228];
    u8 f_264;
};
void* memcpy(void*, const void*, unsigned int);
u32 fn_00a1fe28(struct S0* a0, void* a1)
{
    if (a1 == 0) goto L_a1fec4;
    memcpy(a1, ((&a0->f_264 - a0->f_32) + 256), a0->f_32);
    return a0->f_32;
L_a1fec4:;
    return 0;
}
