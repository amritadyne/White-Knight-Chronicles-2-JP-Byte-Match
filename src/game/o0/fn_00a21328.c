typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
extern char G10628[];
void fn_00a21ae4(void*);
void* memcpy(void*, const void*, unsigned int);
void fn_00a21328(void* a0)
{
    memcpy(a0, G10628, 96);
    fn_00a21ae4(((u8*)a0 + 84));
}
