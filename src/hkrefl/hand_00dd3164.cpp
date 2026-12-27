#include "wkc2.h"
struct hkB { hkB() {} virtual ~hkB() {} }; struct hkR : hkB { u16 m_4, m_6; hkR() : m_6(1) {} virtual ~hkR() {} };
struct NC : hkR { void* m_8; NC(void* p) : m_8(p) {} virtual void f(); }; struct NA : NC { NA() : NC(0) {} virtual void f(); };
static NA a; NA* ga() { return &a; }
