#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" u32 fn_00bc8710(const char*);
extern "C" int fn_00bcdd80(const char*, const char*, u32);
const char* f(const char* h, const char* n, u32 len) { char c = *n; u32 nl = fn_00bc8710(n); if (unlikely(c == 0)) return h; for (const char* p = h; nl < len; p++) { char d = *p; len--; if (unlikely(d == 0)) break; if (unlikely(c == d) && fn_00bcdd80(p, n, nl) == 0) return p; } return 0; }