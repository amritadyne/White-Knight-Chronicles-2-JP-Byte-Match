typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a21328(void*);
void fn_00a213a4(void*, u32, u32);
void fn_00a21830(void*, void*, int);
u32 fn_00a17e98(u32 a0, u32 a1)
{
    struct { u32 w[25]; } l116;
    struct L216 {     u8 f_0;     u8 f_1;     u8 f_2;     u8 f_3;     char _p4[4]; } l216;
    int l112;
    fn_00a21328(&l116);
    fn_00a213a4(&l116, a0, a1);
    fn_00a21830(&l116, &l216, 4);
    l112 = (l216.f_3 << 24);
    l112 = (l112 + (l216.f_2 << 16));
    l112 = (l112 + (l216.f_1 << 8));
    l112 = (l112 + l216.f_0);
    return l112;
}
