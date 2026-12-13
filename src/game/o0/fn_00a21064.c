typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a26670(u32, void*, u32);
void fn_00a267d0(void*, u32, u32);
void fn_00a2859c(void*, void*, void*, void*);
void* memset(void*, int, unsigned int);
void fn_00a21064(u32 a0, u32 a1, u32 a2, u32 a3, u32 a4)
{
    struct { u32 w[128]; } l112;
    struct { u32 w[128]; } l624;
    struct { u32 w[128]; } l1136;
    struct { u32 w[128]; } l1648;
    memset(&l112, 0, 512);
    memset(&l624, 0, 512);
    memset(&l1136, 0, 512);
    memset(&l1648, 0, 512);
    fn_00a26670(a0, &l624, a2);
    fn_00a26670(a1, &l112, a2);
    fn_00a26670(a3, &l1136, a4);
    fn_00a2859c(&l1648, &l1136, &l112, &l624);
    fn_00a267d0(&l1648, a3, a4);
}
