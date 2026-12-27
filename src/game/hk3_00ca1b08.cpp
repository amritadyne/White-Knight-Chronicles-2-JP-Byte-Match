// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca1b08 { char m_bool; hkBool_00ca1b08() {} hkBool_00ca1b08(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca1b08 { int m_finishing; };
struct hkThreadMemory_00ca1b08 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca1b08* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca1b08 {  virtual ~hkBaseObject_00ca1b08() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca1b08 : hkBaseObject_00ca1b08 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca1b08() { m_referenceCount = 1; } 
    hkReferencedObject_00ca1b08(hkFinishLoadedObjectFlag_00ca1b08) {}
    virtual ~hkReferencedObject_00ca1b08() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca1b08* b = static_cast<hkReferencedObject_00ca1b08*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca1b08* b = static_cast<hkReferencedObject_00ca1b08*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca1b08> struct hkArray_00ca1b08 { T_00ca1b08* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca1b08() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca1b08(hkFinishLoadedObjectFlag_00ca1b08) {}
  ~hkArray_00ca1b08() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca1b08), 24); }
  T_00ca1b08& operator[](int i) { return m_data[i]; } const T_00ca1b08& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca1b08* begin() { return m_data; }
  void pushBack(const T_00ca1b08& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca1b08)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SW_00ca1b08 : hkReferencedObject_00ca1b08 { virtual void s0(); virtual int write(const void* b, int n); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n);
struct OA_00ca1b08 : hkReferencedObject_00ca1b08 { SW_00ca1b08* m_w; hkBool_00ca1b08 m_sw; void w(const void* p, int n); };
void OA_00ca1b08::w(const void* p, int n) { if (m_sw) { char buf[512]; int r = n % 512; const char* q = (const char*)p; int k = 512; while (n > 0) { if (n < 512) k = r; fn_00c86d2c(buf, q, k); m_w->write(buf, k); n -= k; q += k; } } else { m_w->write(p, n); } }
// as ._ZN11OA_00ca1b081wEPKvi 00ca1b08
