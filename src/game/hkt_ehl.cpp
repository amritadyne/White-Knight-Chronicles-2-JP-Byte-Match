#include "wkc2.h"
struct Ob { virtual void a(); virtual void b(); virtual void c(); int m_4; };
struct It { u32 fl; int o_; Ob*& r() { return (Ob*&)o_; } Ob* g() { return (Ob*)o_; } };
struct Al { ~Al() {} };
struct Li : Al { It* d; u32 n; ~Li() { clear(); } void clear() { for (u32 i = 0; i < n; i++) { It& t = d[i]; if (t.fl & 0x08000000) { if (--((Ob*)t.o_)->m_4 == 0) ((Ob*)t.o_)->c(); } } n = 0; } };
struct A_00c5be54 { char p[24]; Li m_l; ~A_00c5be54(); };
A_00c5be54::~A_00c5be54() {}

struct A_00c5bf18 { char p[40]; Li m_l; ~A_00c5bf18(); };
A_00c5bf18::~A_00c5bf18() {}

struct A_00c5bfdc { char p[40]; Li m_l; ~A_00c5bfdc(); };
A_00c5bfdc::~A_00c5bfdc() {}

