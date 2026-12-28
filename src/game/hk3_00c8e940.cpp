#include "wkc2.h"
struct Rf_00c8e940 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); u32 z; int m_8; void ad() { m_8++; } void rl() { if (--m_8 == 0) v5(); } }; extern __thread Rf_00c8e940* tls_00c8e940 __attribute__((tls_model("local-exec")));
#define T tls_00c8e940
void f_00c8e940(Rf_00c8e940* p) { if (p) p->ad(); if (T) T->rl(); T = p; }
// as ._Z10f_00c8e940P11Rf_00c8e940 00c8e940
