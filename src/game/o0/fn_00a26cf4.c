typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0[1];
};
void fn_00a26cf4(struct S0* a0, u32 a1)
{
    u32 l52;
    u32 l48;
    l52 = 1;
    l48 = (a1 >> 5);
    a1 = (a1 - (l48 << 5));
    l52 = (l52 << a1);
    a0->f_0[l48] = (a0->f_0[l48] & ~(l52));
}
