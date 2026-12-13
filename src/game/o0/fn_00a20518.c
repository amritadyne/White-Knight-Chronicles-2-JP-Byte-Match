typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a2859c(void*, void*, void*, void*);
void* memcpy(void*, const void*, unsigned int);
void* memset(void*, int, unsigned int);
void fn_00a20518(void* a0, void* a1, void* a2, void* a3)
{
    struct { u32 w[128]; } l116;
    struct { u32 w[128]; } l628;
    struct { u32 w[128]; } l1140;
    struct { u32 w[131]; } l1652;
    u32 l112;
    l112 = 64;
    memcpy(&l116, a1, l112);
    memset(((u8*)&l116 + 64), 0, 448);
    memcpy(&l628, a0, l112);
    memset(((u8*)&l628 + 64), 0, 448);
    memcpy(&l1140, a2, l112);
    memset(((u8*)&l1140 + 64), 0, 448);
    fn_00a2859c(&l1652, &l1140, &l116, &l628);
    memcpy(a3, &l1652, l112);
}
