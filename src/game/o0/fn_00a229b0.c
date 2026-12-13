typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a22a54(void*);
void fn_00a22ae8(void*, u32, u32);
void fn_00a22c8c(void*, u32);
void fn_00a229b0(u32 a0, u32 a1, u32 a2)
{
    struct { u32 w[16]; } l112;
    fn_00a22a54(&l112);
    fn_00a22ae8(&l112, a0, a1);
    fn_00a22c8c(&l112, a2);
}
