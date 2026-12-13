typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S0 {
    u32 f_0;
};
void* memset(void*, int, unsigned int);
void fn_00a26900(struct S0* a0, u32 a1)
{
    memset(a0, 0, 512);
    a0->f_0 = a1;
}
