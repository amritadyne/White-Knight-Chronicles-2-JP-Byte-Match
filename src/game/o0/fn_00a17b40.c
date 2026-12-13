typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S1;
struct S1 {
    char _p0[16];
    u32 f_16;
    u32 f_20;
    u32 f_24;
    u32 f_28;
};
void fn_00a3fc2c(void*);
void fn_00a17b40(struct S1* a0)
{
    struct S1* l112;
    l112 = a0;
    if (a0 == 0) goto L_a17c3c;
    if (a0->f_16 == 0) goto L_a17b9c;
    fn_00a3fc2c(&a0->f_16);
L_a17b9c:;
    if (a0->f_28 == 0) goto L_a17bc8;
    fn_00a3fc2c(&a0->f_28);
L_a17bc8:;
    if (a0->f_20 == 0) goto L_a17bf4;
    fn_00a3fc2c(&a0->f_20);
L_a17bf4:;
    if (a0->f_24 == 0) goto L_a17c20;
    fn_00a3fc2c(&a0->f_24);
L_a17c20:;
    fn_00a3fc2c(&l112);
    a0 = 0;
L_a17c3c:;
}
