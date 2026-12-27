// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d13108 { char m_bool; hkBool_00d13108() {} hkBool_00d13108(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d13108 { int m_finishing; };
struct hkThreadMemory_00d13108 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d13108* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d13108 {  virtual ~hkBaseObject_00d13108() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d13108 : hkBaseObject_00d13108 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d13108() { m_referenceCount = 1; } 
    hkReferencedObject_00d13108(hkFinishLoadedObjectFlag_00d13108) {}
    virtual ~hkReferencedObject_00d13108() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d13108* b = static_cast<hkReferencedObject_00d13108*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d13108* b = static_cast<hkReferencedObject_00d13108*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d13108> struct hkArray_00d13108 { T_00d13108* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d13108() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d13108(hkFinishLoadedObjectFlag_00d13108) {}
  ~hkArray_00d13108() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d13108), 24); }
  T_00d13108& operator[](int i) { return m_data[i]; } const T_00d13108& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d13108* begin() { return m_data; }
  void pushBack(const T_00d13108& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d13108)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TM3_00d13108 { void fs(void* p) __asm__("fn_00c90708"); }; extern "C" int fn_00c8701c(const char* a, const char* b); struct El_00d13108 { char* m_0; char* m_4; hkBool_00d13108 m_8, m_9; }; struct MR_00d13108 { u32 z[6]; hkArray_00d13108<El_00d13108> m_24; void rm(const char* n); };
void MR_00d13108::rm(const char* n) { hkArray_00d13108<El_00d13108>& a = m_24; for (int i = 0; i < a.getSize(); i++) { if (fn_00c8701c(a[i].m_0, n) == 0) { El_00d13108& e = a[i]; if (e.m_8) ((TM3_00d13108*)TM)->fs(e.m_4); if (e.m_9) ((TM3_00d13108*)TM)->fs(e.m_0); a.removeAt(i); return; } } }
// as ._ZN11MR_00d131082rmEPKc 00d13108
