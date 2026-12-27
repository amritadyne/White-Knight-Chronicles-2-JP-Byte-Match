// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de9bcc { char m_bool; hkBool_00de9bcc() {} hkBool_00de9bcc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de9bcc { int m_finishing; };
struct hkThreadMemory_00de9bcc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de9bcc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de9bcc { hkBaseObject_00de9bcc() {} virtual ~hkBaseObject_00de9bcc() ; virtual void __first_virtual(); };
struct hkReferencedObject_00de9bcc : hkBaseObject_00de9bcc {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00de9bcc() : m_referenceCount(1) {} hkReferencedObject_00de9bcc(const hkReferencedObject_00de9bcc&) { m_referenceCount = 1; }
    hkReferencedObject_00de9bcc(hkFinishLoadedObjectFlag_00de9bcc) {}
    virtual ~hkReferencedObject_00de9bcc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de9bcc* b = static_cast<hkReferencedObject_00de9bcc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de9bcc* b = static_cast<hkReferencedObject_00de9bcc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de9bcc> struct hkArray_00de9bcc { T_00de9bcc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de9bcc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de9bcc(hkFinishLoadedObjectFlag_00de9bcc) {}
  ~hkArray_00de9bcc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de9bcc), 24); }
  T_00de9bcc& operator[](int i) { return m_data[i]; } const T_00de9bcc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de9bcc* begin() { return m_data; }
  void pushBack(const T_00de9bcc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de9bcc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sm_00de9bcc { void** d; u16 n; u16 c; void rs(int k) __asm__("fn_01056b94"); int ix(void* p) const { for (int i = 0; i < n; i++) if ((int)d[i] == (u64)p) return i; return -1; } void aa(void* p) { const int i = ix(0); if (i >= 0) { d[i] = p; return; } pb(p); } void pb(void* p) { if (n == (c & 0x3fff)) rs(4); d[n++] = p; } }; struct CI_00de9bcc { u32 z[8]; Sm_00de9bcc m_32; void a(void* p); };
void CI_00de9bcc::a(void* p) { m_32.aa(p); }
// as ._ZN11CI_00de9bcc1aEPv 00de9bcc
