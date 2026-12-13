typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void fn_00a245c0(u32* a0, u8* a1, u32 a2)
{
    u32 l52;
    u32 l48;
    l52 = 0;
    l48 = 0;
    goto L_a246b0;
L_a245f8:;
    a0[l52] = (((a1[l48] | (a1[(l48 + 1)] << 8)) | (a1[(l48 + 2)] << 16)) | (a1[(l48 + 3)] << 24));
    l52 = (l52 + 1);
    l48 = (l48 + 4);
L_a246b0:;
    if (l48 < a2) goto L_a245f8;
}
