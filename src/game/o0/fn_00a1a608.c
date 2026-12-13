typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct B16 { u8 b[16]; };
void stub_00a17f98(u32 p0, u32 p1, void* p2) { }
void fn_00a1a608(u32* a0, struct B16* a1, struct B16* a2, u32 a3, u32 a4)
{
    *(struct B16*)(a0 + 4) = *a1;
    *(struct B16*)(a0 + 8) = *a2;
    stub_00a17f98((u32)(a3), a4, (a0 + 12));
    stub_00a17f98((a0 + 4), 48, (u8*)(a0));
    stub_00a17f98(a0, 64, (a0 + 4));
    stub_00a17f98(a0, 64, (a0 + 8));
    stub_00a17f98(a0, 64, (a0 + 12));
}
