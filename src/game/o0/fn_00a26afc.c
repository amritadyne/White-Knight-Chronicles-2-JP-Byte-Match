typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
u32 fn_00a26afc(u32* a0, u32* a1)
{
    u32 l56;
    u32* l52;
    u32* l48;
    l52 = a0;
    l48 = a1;
    l56 = 0;
    goto L_a26b8c;
L_a26b34:;
    if (l52[l56] == l48[l56]) goto L_a26b80;
    return 0;
L_a26b80:;
    l56 = (l56 + 1);
L_a26b8c:;
    if (l56 <= 127) goto L_a26b34;
    return 1;
}
