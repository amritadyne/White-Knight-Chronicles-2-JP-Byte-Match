typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void stub_00a20370(u32 p0, u32 p1, u32 p2, u32 p3) { }
u32 fn_00a20704(u32 a0, u8* a1, u8* a2, int a3)
{
    int l120;
    u32 l116;
    u32 l112;
    l116 = 0;
    goto L_a20998;
L_a20744:;
    l112 = 0;
    goto L_a20834;
L_a20750:;
    l120 = a1[l112];
    l120 = ((a1[(l112 + 1)] << 8) + l120);
    l120 = ((a1[(l112 + 2)] << 16) + l120);
    l120 = ((a1[(l112 + 3)] << 24) + l120);
    __builtin_memcpy((l112 + a2), &l120, 4);
    l112 = (l112 + 4);
L_a20834:;
    if (l112 <= 63) goto L_a20750;
    stub_00a20370((u32)(a0), (u32)(17), (u32)(a2), (u32)(a2));
    l112 = 0;
    goto L_a2095c;
L_a20878:;
    l120 = a2[l112];
    l120 = ((a2[(l112 + 1)] << 8) + l120);
    l120 = ((a2[(l112 + 2)] << 16) + l120);
    l120 = ((a2[(l112 + 3)] << 24) + l120);
    __builtin_memcpy((l112 + a2), &l120, 4);
    l112 = (l112 + 4);
L_a2095c:;
    if (l112 <= 63) goto L_a20878;
    l116 = (l116 + 64);
    a3 = (a3 + -64);
    a2 = (a2 + 64);
    a1 = (a1 + 64);
L_a20998:;
    if (a3 > 63) goto L_a20744;
    return l116;
}
