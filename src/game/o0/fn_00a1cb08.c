typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S6;
struct S7;
struct S6 {
    char _p0[4];
    struct S7* f_4;
};
struct S7 {
    struct S6* f_0;
    struct S7* f_4;
};
extern struct S7* G10652;
extern struct S7* G10648;
u32 fn_00a1cb08(struct S7* a0)
{
    struct S7* l48;
    l48 = 0;
    if (a0 != 0) goto L_a1cb3c;
    return 0;
L_a1cb3c:;
    if (a0 != G10648) goto L_a1cb94;
    l48 = G10648;
    G10648 = l48->f_4;
    if (G10648 != l48) goto L_a1cc58;
    G10648 = 0;
    goto L_a1cc58;
L_a1cb94:;
    if (a0 != G10652) goto L_a1cbec;
    l48 = G10652;
    G10652 = l48->f_4;
    if (G10652 != l48) goto L_a1cc58;
    G10652 = 0;
    goto L_a1cc58;
L_a1cbec:;
    l48 = a0;
    goto L_a1cc4c;
L_a1cbf8:;
    if (l48 == G10652) goto L_a1cc58;
    if (l48 == G10648) goto L_a1cc58;
    l48 = l48->f_4;
    if (l48 != a0) goto L_a1cc4c;
    l48 = 0;
    goto L_a1cc58;
L_a1cc4c:;
    if (l48 != 0) goto L_a1cbf8;
L_a1cc58:;
    if (l48 != 0) goto L_a1cc70;
    return 0;
L_a1cc70:;
    a0->f_4->f_0 = a0->f_0;
    a0->f_0->f_4 = a0->f_4;
    return a0;
}
