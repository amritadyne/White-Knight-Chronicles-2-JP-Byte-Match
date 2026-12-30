#include <altivec.h>
#include "wkc2.h"
struct Fe_00cc2fe8 { Fe_00cc2fe8* n; }; struct Fl_00cc2fe8 { Fe_00cc2fe8* h; int c; void put(void* q) { Fe_00cc2fe8* p = (Fe_00cc2fe8*)q; c++; p->n = h; h = p; } void* get() { Fe_00cc2fe8* const p = h; if (p) { c--; h = p->n; } return p; } }; struct Tk_00cc2fe8 { u32 a[9]; int m_36; Fl_00cc2fe8 m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void* gu(int r, int cl) __asm__("fn_00c8e418"); void* gs(int n, int cl) __asm__("fn_00c8fe78"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } void* ge(int r, int cl) { void* const p = m_40[r].get(); if (p) return p; return gu(r, cl); } }; extern __thread Tk_00cc2fe8* tls_00bdd1b0_0;
#define TM tls_00bdd1b0_0
struct P_00cc2fe8 { char* p; u32 z[3]; P_00cc2fe8() : p(0) {} P_00cc2fe8(char* q) : p(q) {} operator char*() const { return p; } };
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Q_00cc2fe8 { char* p; char z[12]; Q_00cc2fe8() {} Q_00cc2fe8(char* q) : p(q) {} void operator=(char* q) { p = q; } char*& r() { return p; } char* v() const { return p; } } __attribute__((aligned(16)));
struct S_00cc2fe8 { Q_00cc2fe8 m_0, m_16, m_32, m_48; hkBool m_64; S_00cc2fe8() : m_64(false) { m_48.p = 0; m_0.p = 0; m_32.p = 0; m_16.p = 0; } void sz(int n) __asm__("xg"); };
extern __thread S_00cc2fe8* tls_a __attribute__((tls_model("local-exec")));
void S_00cc2fe8::sz(int n) { if (m_32.p - m_0.p != n) { if (n > 0) { if (m_0.p && m_64) TM->fs(m_0.p); m_64.v = 1; m_0 = (char*)TM->gs(n, 28); m_16 = m_0; m_32 = m_0.v() + n; m_48 = m_32.v() - 32; } else { if (m_0.p && m_64) TM->fs(m_0.p); if (tls_a) TM->fe(5, tls_a, 28); tls_a = 0; } } }
// as .xg 00cc2fe8
