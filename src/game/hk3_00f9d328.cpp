// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
extern int pad0_; extern int pad1_; extern int pad2_; extern int pad3_; extern int pad4_; extern int pad5_; extern int pad6_; extern int pad7_; extern int pad8_; extern int pad9_; extern int pad10_; extern int pad11_; extern int pad12_; extern int pad13_; extern int pad14_; extern int pad15_; extern int pad16_; extern int pad17_; extern int pad18_; extern int pad19_; extern int pad20_; extern int pad21_; extern int pad22_; extern int pad23_; extern int pad24_;
typedef vector float V4;
struct hkBool_00f9d328 { char m_bool; hkBool_00f9d328() {} hkBool_00f9d328(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f9d328 { int m_finishing; };
struct hkThreadMemory_00f9d328 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f9d328* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f9d328 { hkBaseObject_00f9d328() {} virtual ~hkBaseObject_00f9d328() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f9d328 : hkBaseObject_00f9d328 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f9d328() { m_referenceCount = 1; } 
    hkReferencedObject_00f9d328(hkFinishLoadedObjectFlag_00f9d328) {}
    virtual ~hkReferencedObject_00f9d328() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f9d328* b = static_cast<hkReferencedObject_00f9d328*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f9d328* b = static_cast<hkReferencedObject_00f9d328*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f9d328> struct hkArray_00f9d328 { T_00f9d328* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f9d328() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f9d328(hkFinishLoadedObjectFlag_00f9d328) {}
  ~hkArray_00f9d328() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f9d328), 24); }
  T_00f9d328& operator[](int i) { return m_data[i]; } const T_00f9d328& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f9d328* begin() { return m_data; }
  void pushBack(const T_00f9d328& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f9d328)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
int f_00f9d328(void*, const float* const& a, int n, float u) { const float* k = a; if (k[n] < u) return n + 1; if (k[0] >= u) return 0; int lo = 0, hi = n; int mid = (hi + lo) / 2; while (mid != lo) { if (k[mid] >= u) hi = mid; else lo = mid; mid = (hi + lo) / 2; } return hi; }
// as ._Z10f_00f9d328PvRKPKfif 00f9d328
