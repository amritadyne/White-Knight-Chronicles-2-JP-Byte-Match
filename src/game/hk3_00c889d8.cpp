// Prints into a string: grows the buffer until the text fits, then shrinks it.
#include "wkc2.h"
#define va_list __builtin_va_list
extern "C" { void fn_00c86700(void* a, int n, int size); void fn_00c867d0(void* a, int size, void* buf, int n); int fn_010569e4(char* d, u32 n, const char* f, va_list v); }
static inline int mx(int a, int b) { return b < a ? a : b; }
template <class T> struct Array { T* d; int n; int c; int cap() const { return c & int(0x3fffffff); } void reserve(int k) { if (cap() < k) { const int q = 2 * cap(); fn_00c86700((void*)(u32)this, k < q ? q : k, sizeof(T)); } }  void setSize(int k) { if (k > cap()) fn_00c86700((void*)(u32)this, mx(k, 2 * cap()), sizeof(T)); n = k; } void opt(int k) { if (cap() >= k) fn_00c867d0((void*)(u32)this, sizeof(T), 0, k); } };
struct String { Array<char> a; char* gd() { return a.d; } char* cs() const { return a.d; } void print(const char* f, ...) __asm__("xg"); };
void String::print(const char* f, ...) { Array<char>& A = a; if ((a.c & 0x3fffffff) < 63) A.reserve(256);  va_list v; __builtin_va_start(v, f); while (true) { const int k = A.cap(); const int r = fn_010569e4(A.d, k, f, v); if (r < 0) { A.setSize(mx(2 * k, 255) + 1); } else if (r < k) { A.n = r + 1; A.opt(A.n); break; } else A.setSize(r + 1); } }
// as .xg 00c889d8
