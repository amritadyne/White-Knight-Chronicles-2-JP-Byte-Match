extern "C" { void fn_00bcddd0(const char*, int); int fn_010591c8(void*); int fn_01059168(void*, void*, void*, u32, u32, u32); }
struct Q { u32 z; };
#define AS(c, l) do { if (!(c)) fn_00bcddd0("edgezlib_inflate_queue.cpp:" l " (" #c ")", 0); } while (0)
extern "C" { static __attribute__((noinline)) u32 fn_00ae2acc(u32 a0) { u32 r; stub_any(); __asm__("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" void fn_00bc80a0(void*, int, u32);
u32 f(u32 sp, u32 n, u32 buf, u32 size) { AS(size == fn_00ae2acc(n), "121"); AS(size == (n * 32) + 128, "122"); AS((((u32)buf & 127) == 0), "123"); Q* q = (Q*)buf; fn_00bc80a0((void*)q, 0, size); int ret = -1; if (sp != 0 && ((u32)sp & 127) == 0) ret = fn_010591c8((void*)q); AS(0 == ret, "140"); ret = fn_01059168((void*)((u32)sp | 1), (void*)q, (void*)((u32)q + 128), 32, n, 3); AS(0 == ret, "137"); return (u32) q; }