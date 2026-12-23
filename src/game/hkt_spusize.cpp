#include "wkc2.h"
struct Sh_00d8c134 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6();  virtual int calcSizeForSpu(const void* in, int left) const; };
struct Cont_00d8c134 { virtual void f(); Sh_00d8c134* m_child; Sh_00d8c134* getChild() const { return m_child; } };
struct A_00d8c134 { char pad[20]; Cont_00d8c134 m_c; int m_childSize; char rest[-(-96) - 20 - 12]; };
extern "C" int fn_00d8c134(A_00d8c134* self, const void* in, int left)
{
    int max = left - sizeof(A_00d8c134);
    int n = self->m_c.getChild()->calcSizeForSpu(in, max);
    if (n < 0 || n > max) return -1;
    if (self->m_c.getChild() == (Sh_00d8c134*)(self + 1)) {
        self->m_childSize = 0;
        return sizeof(A_00d8c134) + n;
    }
    self->m_childSize = n;
    return sizeof(A_00d8c134);
}
struct Sh_00d8d50c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6();  virtual int calcSizeForSpu(const void* in, int left) const; };
struct Cont_00d8d50c { virtual void f(); Sh_00d8d50c* m_child; Sh_00d8d50c* getChild() const { return m_child; } };
struct A_00d8d50c { char pad[20]; Cont_00d8d50c m_c; int m_childSize; char rest[-(-48) - 20 - 12]; };
extern "C" int fn_00d8d50c(A_00d8d50c* self, const void* in, int left)
{
    int max = left - sizeof(A_00d8d50c);
    int n = self->m_c.getChild()->calcSizeForSpu(in, max);
    if (n < 0 || n > max) return -1;
    if (self->m_c.getChild() == (Sh_00d8d50c*)(self + 1)) {
        self->m_childSize = 0;
        return sizeof(A_00d8d50c) + n;
    }
    self->m_childSize = n;
    return sizeof(A_00d8d50c);
}
struct Sh_00de7150 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6();  virtual int calcSizeForSpu(const void* in, int left) const; };
struct Cont_00de7150 { virtual void f(); Sh_00de7150* m_child; Sh_00de7150* getChild() const { return m_child; } };
struct A_00de7150 { char pad[16]; Cont_00de7150 m_c; int m_childSize; char rest[-(-112) - 16 - 12]; };
extern "C" int fn_00de7150(A_00de7150* self, const void* in, int left)
{
    int max = left - sizeof(A_00de7150);
    int n = self->m_c.getChild()->calcSizeForSpu(in, max);
    if (n < 0 || n > max) return -1;
    if (self->m_c.getChild() == (Sh_00de7150*)(self + 1)) {
        self->m_childSize = 0;
        return sizeof(A_00de7150) + n;
    }
    self->m_childSize = n;
    return sizeof(A_00de7150);
}
