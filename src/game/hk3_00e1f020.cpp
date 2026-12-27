// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e1f020 { char m_bool; hkBool_00e1f020() {} hkBool_00e1f020(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e1f020 { int m_finishing; };
struct hkThreadMemory_00e1f020 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e1f020* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e1f020 {  virtual ~hkBaseObject_00e1f020() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e1f020 : hkBaseObject_00e1f020 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e1f020() { m_referenceCount = 1; } 
    hkReferencedObject_00e1f020(hkFinishLoadedObjectFlag_00e1f020) {}
    virtual ~hkReferencedObject_00e1f020() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e1f020* b = static_cast<hkReferencedObject_00e1f020*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e1f020* b = static_cast<hkReferencedObject_00e1f020*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e1f020> struct hkArray_00e1f020 { T_00e1f020* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e1f020() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e1f020(hkFinishLoadedObjectFlag_00e1f020) {}
  ~hkArray_00e1f020() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1f020), 24); }
  T_00e1f020& operator[](int i) { return m_data[i]; } const T_00e1f020& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e1f020* begin() { return m_data; }
  void pushBack(const T_00e1f020& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e1f020)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct CI_00e1f020 { u32 z[30]; float m_120, m_124; int m_128; void ss(int t); };
void CI_00e1f020::ss(int t) { switch (t) {  case 1: m_120 = 0.3f; m_124 = 0.9f; m_128 = 2; break; case 2: m_120 = 0.6f; m_124 = 1.0f; m_128 = 2; break; case 3: m_120 = 0.9f; m_124 = 1.1f; m_128 = 2; break; case 4: m_120 = 0.3f; m_124 = 0.9f; m_128 = 4; break; case 5: m_120 = 0.6f; m_124 = 1.0f; m_128 = 4; break; case 6: m_120 = 0.9f; m_124 = 1.1f; m_128 = 4; break; case 7: m_120 = 0.3f; m_124 = 0.9f; m_128 = 8; break; case 8: m_120 = 0.6f; m_124 = 1.0f; m_128 = 8; break; case 9: m_120 = 0.9f; m_124 = 1.1f; m_128 = 8; break; } }
// as ._ZN11CI_00e1f0202ssEi 00e1f020
