extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct Vh { vf v; void am(float f, const Vh& b) { union { vf v; float f[4]; } w; w.f[0] = f; v = vec_madd(b.v, vec_splat(w.v, 0), v); } void am2(const Vh& b, float f) { am(f, b); } };
extern "C" void fn_00f82b80(int s, int p, const float* U, const Vh* P, vf* o, float u) { float N[4], L[4], R[4]; N[0] = 1.0f; for (int i = 1; i <= p; i++) { L[i] = u - U[p - i]; R[i] = U[p + i - 1] - u; float sv = 0.0f; for (int j = 0; j < i; j++) { float t = N[j] / (R[j + 1] + L[i - j]); N[j] = sv + R[j + 1] * t; sv = L[i - j] * t; } N[i] = sv; } Vh v; v.v = (vf){0, 0, 0, 0}; for (int i = 0; i <= p; i++) v.am(N[i], P[i]); *(vf*)o = v.v; }
// as .fn_00f82b80 00f82b80
