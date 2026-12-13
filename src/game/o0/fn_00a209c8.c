typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
void stub_00a20518(u32 p0, u32 p1, u32 p2, u32 p3) { }
u32 fn_00a209c8(u32 a0, u32 a1, u8* a2, u8* a3, u32 a4)
{
    int l120;
    u32 l116;
    u32 l112;
    l116 = 0;
    goto L_a20c6c;
L_a20a10:;
    l112 = 0;
    goto L_a20b00;
L_a20a1c:;
    l120 = a2[l112];
    l120 = ((a2[(l112 + 1)] << 8) + l120);
    l120 = ((a2[(l112 + 2)] << 16) + l120);
    l120 = ((a2[(l112 + 3)] << 24) + l120);
    __builtin_memcpy((l112 + a3), &l120, 4);
    l112 = (l112 + 4);
L_a20b00:;
    if (l112 <= 63) goto L_a20a1c;
    stub_00a20518((u32)(a0), (u32)(a1), (u32)(a3), (u32)(a3));
    l112 = 0;
    goto L_a20c30;
L_a20b4c:;
    l120 = a3[l112];
    l120 = ((a3[(l112 + 1)] << 8) + l120);
    l120 = ((a3[(l112 + 2)] << 16) + l120);
    l120 = ((a3[(l112 + 3)] << 24) + l120);
    __builtin_memcpy((l112 + a3), &l120, 4);
    l112 = (l112 + 4);
L_a20c30:;
    if (l112 <= 63) goto L_a20b4c;
    l116 = (l116 + 64);
    a4 = (a4 + -64);
    a2 = (a2 + 64);
    a3 = (a3 + 64);
L_a20c6c:;
    if (a4 > 63) goto L_a20a10;
    return l116;
}
