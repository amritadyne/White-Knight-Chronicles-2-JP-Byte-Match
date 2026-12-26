extern "C" u32 fn_00bc8710(const char*);
extern "C" char* fn_00bc8af0(char*, const char*, u32);
u32 f(char* d, const char* s, u32 n) { u32 l = fn_00bc8710(d) + 1; if (l < n) { u32 k = n - l; fn_00bc8af0(d + l - 1, s, k)[k] = 0; } return l + fn_00bc8710(s) - 1; }