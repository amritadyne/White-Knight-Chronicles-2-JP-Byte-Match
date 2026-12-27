// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e3f918 { char m_bool; hkBool_00e3f918() {} hkBool_00e3f918(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e3f918 { int m_finishing; };
struct hkThreadMemory_00e3f918 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e3f918* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e3f918 { hkBaseObject_00e3f918() { }  hkBaseObject_00e3f918(int) {} virtual ~hkBaseObject_00e3f918() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e3f918 : hkBaseObject_00e3f918 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e3f918() { m_referenceCount = 1; } 
    hkReferencedObject_00e3f918(hkFinishLoadedObjectFlag_00e3f918) {}
    virtual ~hkReferencedObject_00e3f918() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e3f918* b = static_cast<hkReferencedObject_00e3f918*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e3f918* b = static_cast<hkReferencedObject_00e3f918*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e3f918> struct hkArray_00e3f918 { T_00e3f918* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e3f918() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e3f918(hkFinishLoadedObjectFlag_00e3f918) {}
  ~hkArray_00e3f918() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e3f918), 24); }
  T_00e3f918& operator[](int i) { return m_data[i]; } const T_00e3f918& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e3f918* begin() { return m_data; }
  void pushBack(const T_00e3f918& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e3f918)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Is_00e3f918 { virtual ~Is_00e3f918(); u32 z[7]; u16 m_32, m_34; u32 f0 : 16; u32 f1 : 2; u32 f2 : 14; u32 y[9]; int m_76; int ac() const { return f1; } bool ab() const { return f1 == 0; } bool an() const { return f1 != 0; } unsigned char au() const { return f1; } int az() const { return (*(const u32*)((const char*)this + 36) >> 14) & 3; } int ay() const { return (*(const int*)((const char*)this + 36) >> 14) & 3; } void rm(struct En_00e3f918* e) __asm__("._ZN11SI_00e704101rEP11En_00e70410"); }; struct En_00e3f918 { u32 z[2]; void* m_8; u32 y[47]; Is_00e3f918* m_200; }; struct Wo_00e3f918 { u32 z[10]; hkArray_00e3f918<Is_00e3f918*> m_40, m_52, m_64; u32 y[30]; hkBool_00e3f918 m_196; };
static inline void rm(hkArray_00e3f918<Is_00e3f918*>& a, Is_00e3f918* s) { a[s->m_32] = a[a.getSize() - 1]; a[s->m_32]->m_32 = s->m_32; a.m_size--; } static inline void r2(hkArray_00e3f918<Is_00e3f918*>& a, Is_00e3f918* s) { a[s->m_32] = *(a.m_data + a.m_size - 1); a[s->m_32]->m_32 = s->m_32; a.m_size--; } static inline hkArray_00e3f918<Is_00e3f918*>& ga(Wo_00e3f918* w, Is_00e3f918* s) { if (s->f1) return w->m_40; return w->m_52; }
void f_00e3f918(Wo_00e3f918* w, En_00e3f918* e) { e->m_8 = 0; Is_00e3f918* s = e->m_200; s->rm(e); if (s->m_32 != 0xffff && s->m_76 == 0 && w->m_196) { if (s->az() == 0) rm(w->m_52, s); else r2(w->m_40, s); if (s->m_34 != 0xffff) { w->m_64[s->m_34] = 0; s->m_34 = 0xffff; } delete s; } }
// as ._Z10f_00e3f918P11Wo_00e3f918P11En_00e3f918 00e3f918
