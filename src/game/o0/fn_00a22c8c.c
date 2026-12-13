typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct B16 { u8 b[16]; };
struct S0;
struct S0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_12;
    u32 f_16;
    u32 f_20;
    u32 f_24;
    u32 f_28;
    u32 f_32;
    u32 f_36;
    u32 f_40;
    u32 f_44;
    u32 f_48;
};
extern void* G10620[];
void stub_00a22ae8(void* p0, void* p1, u32 p2) { }
void fn_00a22c8c(struct S0* a0, struct B16* a1)
{
    u32 l116;
    u32 l112;
    l116 = a0->f_48;
    l112 = (16 - l116);
    stub_00a22ae8(a0, G10620[l112], l112);
    stub_00a22ae8(a0, &a0->f_16, 16);
    *a1 = *(struct B16*)a0;
    __builtin_memset(a0, 0, 52);
}
