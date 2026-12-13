typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    char _p0[4];
    u32 f_4;
};
struct SG10724 {
    struct S0* f_0;
};
extern struct SG10724 G10724;
u32 fn_00a1c7ac(void)
{
    return G10724.f_0->f_4;
}
