typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S3;
struct S3 {
    char _p0[48];
    void* f_48;
};
struct S3* fn_00a3eed0(u32);
void* memcpy(void*, const void*, unsigned int);
void* memset(void*, int, unsigned int);
u32 stub_00a179c4(void* p0) { return 0; }
u32 fn_00a18f3c(u32 a0, u32 a1, void* a2)
{
    struct S3* l116;
    u32 l112;
    l116 = fn_00a3eed0(a0);
    l112 = 64;
    if (a2 == 0) goto L_a19038;
    if (l116 == 0) goto L_a19010;
    if (stub_00a179c4(l116->f_48) != 0) goto L_a19010;
    memcpy(a2, l116->f_48, l112);
    return 0;
L_a19010:;
    memset(a2, 0, 64);
L_a19038:;
    return -1;
}
