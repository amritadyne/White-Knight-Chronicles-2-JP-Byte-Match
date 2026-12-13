typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S1;
struct S0 {
    u32 f_0;
    u8 f_4;
};
struct S1 {
    u8 f_0;
    u8 f_1;
};
void fn_00a2656c(struct S0* a0, struct S1* a1, u32 a2)
{
    u32 l52;
    u32 l48;
    l52 = 0;
    goto L_a26650;
L_a2659c:;
    l48 = a0->f_0;
    a0 = &a0->f_4;
    a1->f_0 = l48;
    a1 = &a1->f_1;
    a1->f_0 = (l48 >> 8);
    a1 = &a1->f_1;
    a1->f_0 = (l48 >> 16);
    a1 = &a1->f_1;
    a1->f_0 = (l48 >> 24);
    a1 = &a1->f_1;
    l52 = (l52 + 4);
L_a26650:;
    if (l52 < a2) goto L_a2659c;
}
