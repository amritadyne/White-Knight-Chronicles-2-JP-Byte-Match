#include "wkc2.h"
#include "wkc2.h"
#define ROR(x, n) (((x) >> (n)) | ((x) << (32 - (n))))
extern const u32 K[] __asm__("lbl_011be888");
static inline u32 s0(u32 x) { return ROR(x, 7) ^ ROR(x, 18) ^ (x >> 3); }
static inline u32 s1(u32 x) { return ROR(x, 17) ^ ROR(x, 19) ^ (x >> 10); }
static inline u32 S0(u32 x) { return ROR(x, 2) ^ ROR(x, 13) ^ ROR(x, 22); }
static inline u32 S1(u32 x) { return ROR(x, 6) ^ ROR(x, 11) ^ ROR(x, 25); }
void f(const u32* d, u32* s) { u32 w[64]; for (int i = 0; i < 16; i++) w[i] = ((const u32*)d)[i]; for (int i = 16; i < 64; i++) w[i] = w[i - 16] + s1(w[i - 2]) + s0(w[i - 15]) + w[i - 7]; u32* q = s; u32 a = q[0], b = q[1], c = q[2], dd = q[3], e = q[4], f_ = q[5], g = q[6], h = q[7]; for (int i = 0; i < 64; i++) { u32 t1 = w[i] + K[i] + h + S1(e) + ((e & f_) ^ (g & ~e)); u32 t2 = (((b ^ c) & a) ^ (b & c)) + S0(a); h = g; g = f_; f_ = e; e = t1 + dd; dd = c; c = b; b = a; a = t2 + t1; } s[0] += a; s[1] += b; s[2] += c; s[3] += dd; s[4] += e; s[5] += f_; s[6] += g; s[7] += h;}
// as ._Z1fPKjPj 00b8a4b4
