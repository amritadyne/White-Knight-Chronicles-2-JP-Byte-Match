// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8d750 { char m_bool; hkBool_00d8d750() {} hkBool_00d8d750(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8d750 { int m_finishing; };
struct hkThreadMemory_00d8d750 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8d750* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8d750 {  virtual ~hkBaseObject_00d8d750() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d8d750 : hkBaseObject_00d8d750 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8d750() { m_referenceCount = 1; } 
    hkReferencedObject_00d8d750(hkFinishLoadedObjectFlag_00d8d750) {}
    virtual ~hkReferencedObject_00d8d750() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8d750* b = static_cast<hkReferencedObject_00d8d750*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8d750* b = static_cast<hkReferencedObject_00d8d750*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8d750> struct hkArray_00d8d750 { T_00d8d750* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8d750() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8d750(hkFinishLoadedObjectFlag_00d8d750) {}
  ~hkArray_00d8d750() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8d750), 24); }
  T_00d8d750& operator[](int i) { return m_data[i]; } const T_00d8d750& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8d750* begin() { return m_data; }
  void pushBack(const T_00d8d750& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8d750)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d8d750 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Sh_00d8d750 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual int n() const; virtual const hkV_00d8d750* v(hkV_00d8d750* o) const; }; struct TS_00d8d750 { u32 z[6]; const Sh_00d8d750* m_24; u32 y; hkV_00d8d750 m_32; const hkV_00d8d750* g(hkV_00d8d750* o) const; };
const hkV_00d8d750* TS_00d8d750::g(hkV_00d8d750* o) const { hkV_00d8d750* r = o; const hkV_00d8d750* v = m_24->v(o); const int n = m_24->n(); for (int i = 0; i < n; i++) { r->q = vec_add(v->q, m_32.q); r++; v++; } return o; }
// as ._ZNK11TS_00d8d7501gEP12hkV_00d8d750 00d8d750
