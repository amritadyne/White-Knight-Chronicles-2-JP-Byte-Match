typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
typedef void (*FN1)(void*);
struct S0;
struct S0 {
    char _p0[12];
    FN1 f_12;
};
extern void* G10644;
void fn_00a1d2c8(struct S0* a0)
{
    if (a0 == 0) goto L_a1d358;
    if (a0->f_12 == 0) goto L_a1d358;
    a0->f_12(a0);
    if (a0 != G10644) goto L_a1d358;
    G10644 = 0;
L_a1d358:;
}
