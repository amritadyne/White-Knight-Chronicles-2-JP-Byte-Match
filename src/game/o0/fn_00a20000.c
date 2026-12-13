typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S2;
struct S2 {
    u32 f_0;
    u32 f_4;
    u8 f_8;
    char _p9[15];
    u8 f_24;
};
extern char G10632[];
void* memcpy(void*, const void*, unsigned int);
u32 fn_00a20000(void* a0, u32 a1)
{
    struct S2* l112;
    l112 = G10632;
    goto L_a200ac;
L_a20030:;
    if (l112->f_0 != a1) goto L_a200a0;
    memcpy(a0, &l112->f_8, l112->f_4);
    return l112->f_4;
L_a200a0:;
    l112 = &l112->f_24;
L_a200ac:;
    if (l112->f_0 != 0) goto L_a20030;
    return 0;
}
