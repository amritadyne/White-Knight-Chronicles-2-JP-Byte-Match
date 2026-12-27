#include "wkc2.h"
struct hkB { hkB() {} virtual ~hkB() {} }; struct hkR : hkB { u16 m_4, m_6; hkR() : m_6(1) {} virtual ~hkR() {} };
struct NC : hkR { void* m_8; NC(void* p) : m_8(p) {} virtual void f(); }; struct NA : NC { NA() : NC(0) {} virtual void f(); };
static NA a; NA* ga() { return &a; }
// as ._Z41__static_initialization_and_destruction_0ii 00dd3164
// flags: -O2 -fno-strict-aliasing -fno-exceptions -fno-section-anchors
