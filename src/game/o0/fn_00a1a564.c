typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00a406b4(void);
void stub_00a1a508(void) { }
void fn_00a1a564(u32* a0)
{
    u8 l116;
    u32* l112;
    l116 = 0;
    l112 = a0;
    stub_00a1a508();
    l116 = 0;
    goto L_a1a5dc;
L_a1a5a4:;
    l112[l116] = fn_00a406b4();
    l116 = (l116 + 1);
L_a1a5dc:;
    if (l116 <= 15) goto L_a1a5a4;
}
