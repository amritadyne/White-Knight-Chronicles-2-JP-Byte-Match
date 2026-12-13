typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00a19db8(u32, u32, u32, void*, u32);
void stub_00a1c658(void* p0, void* p1) { }
u32 fn_00a199fc(u32 a0, u32 a1, u32 a2, u32 a3)
{
    struct { u32 w[16]; } l112;
    struct { u32 w[16]; } l176;
    stub_00a1c658(&l112, &l176);
    return fn_00a19db8(a0, a1, a2, &l112, a3);
}
