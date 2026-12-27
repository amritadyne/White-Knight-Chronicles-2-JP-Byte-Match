// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf1eec { char m_bool; hkBool_00cf1eec() {} hkBool_00cf1eec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf1eec { int m_finishing; };
struct hkThreadMemory_00cf1eec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf1eec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf1eec { virtual ~hkBaseObject_00cf1eec() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf1eec : hkBaseObject_00cf1eec {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cf1eec() { m_referenceCount = 1; }
    hkReferencedObject_00cf1eec(hkFinishLoadedObjectFlag_00cf1eec) {}
    virtual ~hkReferencedObject_00cf1eec() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf1eec* b = static_cast<hkReferencedObject_00cf1eec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf1eec* b = static_cast<hkReferencedObject_00cf1eec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf1eec> struct hkArray_00cf1eec { T_00cf1eec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf1eec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf1eec(hkFinishLoadedObjectFlag_00cf1eec) {}
  ~hkArray_00cf1eec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf1eec), 24); }
  T_00cf1eec& operator[](int i) { return m_data[i]; } const T_00cf1eec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf1eec* begin() { return m_data; }
  void pushBack(const T_00cf1eec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf1eec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CR_00cf1eec : hkReferencedObject_00cf1eec { const char* m_a; CR_00cf1eec() {} virtual ~CR_00cf1eec() {} virtual void n() const; };
struct SR_00cf1eec : CR_00cf1eec { const void* m_12; const void* m_16; u32 m_20; SR_00cf1eec(const void* a, const void* b, const char* c); virtual ~SR_00cf1eec();  };
SR_00cf1eec::SR_00cf1eec(const void* a, const void* b, const char* c) : m_12(a), m_16(b) { m_20 = 0; m_a = c; }
// as ._ZN11SR_00cf1eecC1EPKvS1_PKc 00cf1eec
// as ._ZN11SR_00cf1eecC2EPKvS1_PKc 00cf1f80
