// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb70dc { char m_bool; hkBool_00cb70dc() {} hkBool_00cb70dc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb70dc { int m_finishing; };
struct hkThreadMemory_00cb70dc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb70dc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb70dc {  virtual ~hkBaseObject_00cb70dc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb70dc : hkBaseObject_00cb70dc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb70dc() { m_referenceCount = 1; } 
    hkReferencedObject_00cb70dc(hkFinishLoadedObjectFlag_00cb70dc) {}
    virtual ~hkReferencedObject_00cb70dc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb70dc* b = static_cast<hkReferencedObject_00cb70dc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb70dc* b = static_cast<hkReferencedObject_00cb70dc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb70dc> struct hkArray_00cb70dc { T_00cb70dc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb70dc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb70dc(hkFinishLoadedObjectFlag_00cb70dc) {}
  ~hkArray_00cb70dc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb70dc), 24); }
  T_00cb70dc& operator[](int i) { return m_data[i]; } const T_00cb70dc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb70dc* begin() { return m_data; }
  void pushBack(const T_00cb70dc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb70dc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" int fn_0105af68(unsigned long long* id, void (*e)(unsigned long long), unsigned long long a, int pr, unsigned long sz, unsigned long long fl, const char* n); extern "C" void fn_00cb714c(unsigned long long); enum R { A, B }; union Pk_00cb70dc { struct { void* f; void* a; } s; unsigned long long v; }; struct Th_00cb70dc { u32 m_0; R s(void* f, void* a, const char* n, int sz); };
R Th_00cb70dc::s(void* f, void* a, const char* n, int sz) { Pk_00cb70dc q; q.s.f = (void*)f; q.s.a = (void*)a; unsigned long long id; int r = fn_0105af68(&id, fn_00cb714c, q.v, 100, (u32)sz, 1, n); m_0 = (u32)id; return r != 0 ? B : A; }
// as ._ZN11Th_00cb70dc1sEPvS0_PKci 00cb70dc
