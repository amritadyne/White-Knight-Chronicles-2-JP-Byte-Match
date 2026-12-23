#include "wkc2.h"
template <typename T> struct hkArray {
    T* m_data; int m_size; int m_capacityAndFlags;
    int indexOf(const T& t) const { for (int i = 0; i < m_size; i++) if (m_data[i] == t) return i; return -1; }
    T& operator[](int i) { return m_data[i]; }
};
struct unk_00e05718 { char pad[272]; hkArray<void*> m_list; };
extern "C" void fn_00e05718(unk_00e05718* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05790 { char pad[308]; hkArray<void*> m_list; };
extern "C" void fn_00e05790(unk_00e05790* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05808 { char pad[284]; hkArray<void*> m_list; };
extern "C" void fn_00e05808(unk_00e05808* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05880 { char pad[296]; hkArray<void*> m_list; };
extern "C" void fn_00e05880(unk_00e05880* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e058f8 { char pad[332]; hkArray<void*> m_list; };
extern "C" void fn_00e058f8(unk_00e058f8* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05970 { char pad[368]; hkArray<void*> m_list; };
extern "C" void fn_00e05970(unk_00e05970* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e059e8 { char pad[344]; hkArray<void*> m_list; };
extern "C" void fn_00e059e8(unk_00e059e8* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05a60 { char pad[356]; hkArray<void*> m_list; };
extern "C" void fn_00e05a60(unk_00e05a60* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05ad8 { char pad[392]; hkArray<void*> m_list; };
extern "C" void fn_00e05ad8(unk_00e05ad8* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05b50 { char pad[380]; hkArray<void*> m_list; };
extern "C" void fn_00e05b50(unk_00e05b50* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05bc8 { char pad[404]; hkArray<void*> m_list; };
extern "C" void fn_00e05bc8(unk_00e05bc8* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05c40 { char pad[320]; hkArray<void*> m_list; };
extern "C" void fn_00e05c40(unk_00e05c40* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
struct unk_00e05cb8 { char pad[416]; hkArray<void*> m_list; };
extern "C" void fn_00e05cb8(unk_00e05cb8* self, void* p)
{
    hkArray<void*>& l = self->m_list; l[l.indexOf(p)] = 0;
}
