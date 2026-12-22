#include "wkc2.h"
typedef __vector float V4;
struct T { V4 m[4]; void setMul(const T* a, const T* b) __asm__("fn_00c89860"); };
struct Sh { char p[20]; void* m_child; char q[24]; T m_t; };
struct Cd { void* m_shape; u32 m_key; const T* m_motion; const Cd* m_parent; Cd(const Cd* p, const T* t) { m_parent = p; m_motion = t; } void setShape(void* s, u32 k) { m_shape = s; m_key = k; } };
struct Ag_00dd0710 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8();  virtual void f(const Cd& a, void* b, void* c, void* d); };
struct S_00dd0710 { char p[12]; Ag_00dd0710* m_child; };
extern "C" void fn_00dd0710(S_00dd0710* self, const Cd* a, void* b, void* c, void* d)
{
    const Sh* s = (const Sh*)a->m_shape;
    T t; t.setMul(a->m_motion, &s->m_t);
    Cd n(a, &t); n.setShape(s->m_child, 0);
    self->m_child->f(n, b, c, d);
}
struct Ag_00dd08ec { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3();  virtual void f(const Cd& a, void* b, void* c, void* d); };
struct S_00dd08ec { char p[12]; Ag_00dd08ec* m_child; };
extern "C" void fn_00dd08ec(S_00dd08ec* self, const Cd* a, void* b, void* c, void* d)
{
    const Sh* s = (const Sh*)a->m_shape;
    T t; t.setMul(a->m_motion, &s->m_t);
    Cd n(a, &t); n.setShape(s->m_child, 0);
    self->m_child->f(n, b, c, d);
}
struct Ag_00dd0ac8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4();  virtual void f(const Cd& a, void* b, void* c, void* d); };
struct S_00dd0ac8 { char p[12]; Ag_00dd0ac8* m_child; };
extern "C" void fn_00dd0ac8(S_00dd0ac8* self, const Cd* a, void* b, void* c, void* d)
{
    const Sh* s = (const Sh*)a->m_shape;
    T t; t.setMul(a->m_motion, &s->m_t);
    Cd n(a, &t); n.setShape(s->m_child, 0);
    self->m_child->f(n, b, c, d);
}
