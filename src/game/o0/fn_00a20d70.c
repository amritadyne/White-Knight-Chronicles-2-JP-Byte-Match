typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a26450(u32, void*, u32);
void fn_00a2656c(void*, u32, u32);
void fn_00a29438(void*, void*);
void* memcpy(void*, const void*, unsigned int);
void* memset(void*, int, unsigned int);
void fn_00a20d70(u32 a0, void* a1)
{
    struct { u32 w[128]; } l116;
    struct { u32 w[131]; } l628;
    u32 l112;
    l112 = 64;
    memset(&l116, 0, 512);
    memset(&l628, 0, 512);
    fn_00a26450(a0, &l116, l112);
    memcpy(&l628, a1, l112);
    fn_00a29438(&l116, &l628);
    fn_00a2656c(&l116, a0, l112);
}
