extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f9c950> struct Ar_00f9c950 { T_00f9c950* d; int n; int cap; T_00f9c950& operator[](int i) { return d[i]; } };
extern "C" void fn_00f9c950(int i, float u, int p, float** U, float* N) { float L[4], R[4]; N[0] = 1.0f; int l = i; int k = i + 1; for (int j = 1; j <= p; j++) { L[j] = u - (*U)[l--]; R[j] = (*U)[k++] - u; float s = 0.0f; for (int r = 0; r < j; r++) { float t = N[r] / (R[r + 1] + L[j - r]); N[r] = s + R[r + 1] * t; s = L[j - r] * t; } N[j] = s; } }
// as .fn_00f9c950 00f9c950
