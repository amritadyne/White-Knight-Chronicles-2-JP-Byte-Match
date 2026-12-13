/* 64-bit bit fields, for lift.py's rldimi stores. Kept out of wkc2.h:
 * declaring these templates in every file changes the operand order GCC
 * picks for some commutative adds (fn_0001c894, fn_0023a748), so only the
 * files that use BF64 include this. */
#ifndef WKC2_BF64_H
#define WKC2_BF64_H
/* A W-bit field P bits from the top of a doubleword: GCC stores it with
 * ld; rldimi; std (lift.py writes ((BF64<P, W>*)&field)->b = x). */
template <int P, int W, int Q = 64 - P - W> struct BF64 { unsigned long long p : P; unsigned long long b : W; unsigned long long q : Q; };
template <int W, int Q> struct BF64<0, W, Q> { unsigned long long b : W; unsigned long long q : Q; };
template <int P, int W> struct BF64<P, W, 0> { unsigned long long p : P; unsigned long long b : W; };
#endif
