#include "wkc2.h"
struct Fe_00cc2f50 { Fe_00cc2f50* n; }; struct Fl_00cc2f50 { Fe_00cc2f50* h; int c; void put(void* q) { Fe_00cc2f50* p = (Fe_00cc2f50*)q; c++; p->n = h; h = p; } void* get() { Fe_00cc2f50* const p = h; if (p) { c--; h = p->n; } return p; } }; struct Tk_00cc2f50 { u32 a[9]; int m_36; Fl_00cc2f50 m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void* gu(int r, int cl) __asm__("fn_00c8e418"); void* gs(int n, int cl) __asm__("fn_00c8fe78"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } void* ge(int r, int cl) { Fl_00cc2f50& f = m_40[r]; void* p = f.h; if (p) { f.c--; f.h = ((Fe_00cc2f50*)p)->n; return p; } return gu(r, cl); } }; extern __thread Tk_00cc2f50* tls_00bdd1b0_0;
#define TM tls_00bdd1b0_0
struct P_00cc2f50 { char* p; u32 z[3]; P_00cc2f50() : p(0) {} P_00cc2f50(char* q) : p(q) {} operator char*() const { return p; } };
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Q_00cc2f50 { char* p; Q_00cc2f50() {} Q_00cc2f50(char* q) : p(q) {} void operator=(char* q) { p = q; } char*& r() { return p; } char* v() const { return p; } } __attribute__((aligned(16)));
struct S_00cc2f50 { Q_00cc2f50 m_0, m_16, m_32, m_48; hkBool m_64; S_00cc2f50() : m_64(false) { m_48.p = 0; m_0.p = 0; m_32.p = 0; m_16.p = 0; } void in() { m_64 = false; m_0.p = 0; m_32.p = 0; m_16.p = 0; m_48.p = 0; }  void* operator new(__SIZE_TYPE__) { return TM->ge(5, 28); } void* operator new(__SIZE_TYPE__, void* p) { return p; } void sz(int n) __asm__("xg"); };
extern __thread S_00cc2f50* tls_a __attribute__((tls_model("local-exec")));
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
void xf() __asm__("xg"); void xf() { tls_a = (S_00cc2f50*)TM->ge(5, 28); tls_a->in(); }
// as .xg 00cc2f50
