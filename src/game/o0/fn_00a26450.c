typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0;
struct S1;
struct S0 {
    u8 f_0;
    u8 f_1;
};
struct S1 {
    int f_0;
    u8 f_4;
};
void fn_00a26450(struct S0* a0, struct S1* a1, u32 a2)
{
    u32 l52;
    int l48;
    l52 = 0;
    goto L_a2654c;
L_a26480:;
    l48 = a0->f_0;
    a0 = &a0->f_1;
    l48 = (l48 + (a0->f_0 << 8));
    a0 = &a0->f_1;
    l48 = (l48 + (a0->f_0 << 16));
    a0 = &a0->f_1;
    l48 = (l48 + (a0->f_0 << 24));
    a0 = &a0->f_1;
    a1->f_0 = l48;
    a1 = &a1->f_4;
    l52 = (l52 + 4);
L_a2654c:;
    if (l52 < a2) goto L_a26480;
}
