typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00a3eed0(u32);
void stub_00a17b40(u32 p0) { }
u32 stub_00a17d14(u32 p0, u32 p1) { return 0; }
void stub_00a17db4(u32 p0, u32 p1) { }
void fn_00a1a0f8(u32 a0, u32 a1)
{
    u32 l116;
    u32 l112;
    l116 = fn_00a3eed0(a0);
    l112 = stub_00a17d14(l116, a1);
    if (l112 == 0) goto L_a1a194;
    stub_00a17db4(l116, l112);
    stub_00a17b40(l112);
L_a1a194:;
}
