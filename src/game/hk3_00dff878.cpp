// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dff878 { char m_bool; hkBool_00dff878() {} hkBool_00dff878(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dff878 { int m_finishing; };
struct hkThreadMemory_00dff878 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dff878* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dff878 {  virtual ~hkBaseObject_00dff878() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dff878 : hkBaseObject_00dff878 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dff878() { m_referenceCount = 1; } 
    hkReferencedObject_00dff878(hkFinishLoadedObjectFlag_00dff878) {}
    virtual ~hkReferencedObject_00dff878() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dff878* b = static_cast<hkReferencedObject_00dff878*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dff878* b = static_cast<hkReferencedObject_00dff878*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dff878> struct hkArray_00dff878 { T_00dff878* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dff878() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dff878(hkFinishLoadedObjectFlag_00dff878) {}
  ~hkArray_00dff878() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dff878), 24); }
  T_00dff878& operator[](int i) { return m_data[i]; } const T_00dff878& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dff878* begin() { return m_data; }
  void pushBack(const T_00dff878& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dff878)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dff878 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Bb_00dff878 { hkV_00dff878 a, b; void as(const Bb_00dff878& o) { a = o.a; b = o.b; } }; static inline int mx(int a, int b) { return a > b ? a : b; } struct WO_00dff878 { u32 z[7]; signed char m_32; u8 y3[11]; u32 m_44; u8 y[88]; WO_00dff878(const void* s, int t) __asm__("._ZN11WO_00e1feacC1EPK27hkReferencedObject_00e1feaci"); virtual ~WO_00dff878() {} virtual void w0(); }; struct Ph_00dff878 : WO_00dff878 { hkArray_00dff878<void*> m_136; hkArray_00dff878<void*> m_148; Ph_00dff878() : WO_00dff878(0, 2) { m_32 = -16; } virtual ~Ph_00dff878() {} virtual void p0(); }; struct Ra_00dff878 { void** d; int n; int c; int cp() const { return c & 0x3fffffff; } void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { if (cp() < k) rr(k, 4); } void op() { const u32 al = (u32)d & 15; if (cp() == 0 || al) { rv(mx(4, cp() + 1)); } } Ra_00dff878() { n = 0; d = 0; c = 0x80000000; } }; struct AP_00dff878 : Ph_00dff878 { Bb_00dff878 m_160; Ra_00dff878 m_192; hkBool_00dff878 m_204; AP_00dff878(const Bb_00dff878& b, u32 f); virtual ~AP_00dff878(); virtual void a0(); };
AP_00dff878::AP_00dff878(const Bb_00dff878& b, u32 f) { m_204 = false; m_160.as(b); m_44 = f; m_192.op(); }
// as ._ZN11AP_00dff878C1ERK11Bb_00dff878j 00dff878
