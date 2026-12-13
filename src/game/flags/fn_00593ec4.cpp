#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00593e78(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

void fn_00593ec4(void* a0, void* a1) {
    int v0;
    for (v0 = 0; v0 < 11; v0++) {
        FIELD(u32, (char*)a0 + (int)(v0) * 16, 0) = (u32)((u32)((u32)((u32)(FIELD(u32, (char*)a1 + (int)(v0) * 16, 0)) << 24) | (u32)(((u32)(FIELD(u32, (char*)a1 + (int)(v0) * 16, 0)) << 8) & 0xff0000)) | (u32)((u32)(((u32)(FIELD(u32, (char*)a1 + (int)(v0) * 16, 0)) >> 8) & 0xff00) | (u32)((u32)(FIELD(u32, (char*)a1 + (int)(v0) * 16, 0)) >> 24)));
        stub_00593e78((void*)((char*)((char*)a0 + (int)((u32)((int)(v0) * 1) << 4)) + 4), (void*)((char*)((char*)a1 + (int)((u32)((int)(v0) * 1) << 4)) + 4));
    }
}

}
