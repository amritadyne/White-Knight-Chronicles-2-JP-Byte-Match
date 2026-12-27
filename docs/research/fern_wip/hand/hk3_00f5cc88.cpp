// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5cc88 { char m_bool; hkBool_00f5cc88() {} hkBool_00f5cc88(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5cc88 { int m_finishing; };
struct hkThreadMemory_00f5cc88 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5cc88* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5cc88 { hkBaseObject_00f5cc88() {} virtual ~hkBaseObject_00f5cc88() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f5cc88 : hkBaseObject_00f5cc88 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f5cc88() : m_referenceCount(1) {} hkReferencedObject_00f5cc88(const hkReferencedObject_00f5cc88&) { m_referenceCount = 1; }
    hkReferencedObject_00f5cc88(hkFinishLoadedObjectFlag_00f5cc88) {}
    virtual ~hkReferencedObject_00f5cc88() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5cc88* b = static_cast<hkReferencedObject_00f5cc88*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5cc88* b = static_cast<hkReferencedObject_00f5cc88*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5cc88> struct hkArray_00f5cc88 { T_00f5cc88* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5cc88() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5cc88(hkFinishLoadedObjectFlag_00f5cc88) {}
  ~hkArray_00f5cc88() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5cc88), 24); }
  T_00f5cc88& operator[](int i) { return m_data[i]; } const T_00f5cc88& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5cc88* begin() { return m_data; }
  void pushBack(const T_00f5cc88& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5cc88)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f5cc88 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline void g(V4& p, const hkArray_00f5cc88<hkV_00f5cc88>& a) { V4 m = a[0].q; *(V4*)&(*(char*)&p) = m; if (a.getSize() <= 1) return; for (int i = 1; i < a.getSize(); i++) { m = vec_min(m, a[i].q); } *(V4*)&(*(char*)&p) = m; }
void f_00f5cc88(u64 o_, const hkArray_00f5cc88<hkV_00f5cc88>& a) { hkV_00f5cc88& o = *(hkV_00f5cc88*)(u32)o_; g(o.q, a); }
// as ._Z10f_00f5cc88yRK16hkArray_00f5cc88I12hkV_00f5cc88E 00f5cc88
