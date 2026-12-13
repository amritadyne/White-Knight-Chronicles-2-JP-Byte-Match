typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct SG10720 {
    u8 f_0;
};
extern struct SG10720 G10720;
void fn_00a40690(int);
void fn_00a1a508(void)
{
    if (G10720.f_0 != 0) goto L_a1a54c;
    G10720.f_0 = 1;
    fn_00a40690(56435493);
L_a1a54c:;
}
