typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a232cc(void*);
void fn_00a23368(void*, u32, u32);
void fn_00a23578(void*, u32);
void fn_00a23228(u32 a0, u32 a1, u32 a2)
{
    struct { u32 w[24]; } l112;
    fn_00a232cc(&l112);
    fn_00a23368(&l112, a0, a1);
    fn_00a23578(&l112, a2);
}
