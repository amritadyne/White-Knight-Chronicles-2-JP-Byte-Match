typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct SG10652 {
    u32 f_0;
};
extern struct SG10652 G10652;
struct SG10648 {
    u32 f_0;
};
extern struct SG10648 G10648;
struct SG10644 {
    u32 f_0;
};
extern struct SG10644 G10644;
void stub_00a1cb08(u32 p0) { }
void stub_00a1d2c8(u32 p0) { }
void fn_00a1d370(void)
{
    u32 l112;
    goto L_a1d3a8;
L_a1d388:;
    stub_00a1cb08(l112);
    stub_00a1d2c8(l112);
L_a1d3a8:;
    l112 = G10648.f_0;
    if (l112 != 0) goto L_a1d388;
    goto L_a1d3e4;
L_a1d3c4:;
    stub_00a1cb08(l112);
    stub_00a1d2c8(l112);
L_a1d3e4:;
    l112 = G10652.f_0;
    if (l112 != 0) goto L_a1d3c4;
    G10644.f_0 = 0;
}
