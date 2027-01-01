// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f035e0 { char m_bool; hkBool_00f035e0() {} hkBool_00f035e0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f035e0 { int m_finishing; };
struct hkThreadMemory_00f035e0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f035e0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f035e0 { hkBaseObject_00f035e0() { }  hkBaseObject_00f035e0(int) {} virtual ~hkBaseObject_00f035e0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f035e0 : hkBaseObject_00f035e0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f035e0() { m_referenceCount = 1; } hkReferencedObject_00f035e0(const hkReferencedObject_00f035e0&) { m_referenceCount = 1; }
    hkReferencedObject_00f035e0(hkFinishLoadedObjectFlag_00f035e0) {}
    virtual ~hkReferencedObject_00f035e0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f035e0* b = static_cast<hkReferencedObject_00f035e0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f035e0* b = static_cast<hkReferencedObject_00f035e0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f035e0> struct hkArray_00f035e0 { T_00f035e0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f035e0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f035e0(hkFinishLoadedObjectFlag_00f035e0) {}
  ~hkArray_00f035e0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f035e0), 24); }
  T_00f035e0& operator[](int i) { return m_data[i]; } const T_00f035e0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f035e0* begin() { return m_data; }
  void pushBack(const T_00f035e0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f035e0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f035e0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
enum Rs { OK_, FAIL_ }; struct hkOstream_00f035e0 : hkReferencedObject_00f035e0 { void* m_w; hkOstream_00f035e0(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00f035e0() __asm__("fn_00ca29f0"); hkOstream_00f035e0& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct hkErrStream_00f035e0 : hkOstream_00f035e0 { hkErrStream_00f035e0(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00f035e0 : hkBaseObject_00f035e0 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00f035e0* g_err_01558b94; struct Cd_00f035e0 { virtual ~Cd_00f035e0(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int ty() const; u32 y[3]; hkV_00f035e0 m_16, m_32, m_48, m_64, m_80, m_96, m_112, m_128, m_144; }; struct Ci_00f035e0 { u32 z[3]; const Cd_00f035e0* m_12; };
Rs f_00f035e0(const Ci_00f035e0* c, hkV_00f035e0& a, hkV_00f035e0& b) { const Cd_00f035e0* d = c->m_12; switch (d->ty()) { case 0: a = d->m_32; b = d->m_48; return OK_; case 1: a = d->m_80; b = d->m_144; return OK_; case 2: a = d->m_80; b = d->m_144; return OK_; case 7: a = d->m_80; b = d->m_144; return OK_; default: { char buf[512]; hkErrStream_00f035e0 os(buf, 512); os << "Unsupported type of constraint in prepareSystemForRagdoll()"; g_err_01558b94->message(1, 0xabbabf3b, buf, "Constraint/Bilateral/hkpConstraintUtils.cpp", 202); return FAIL_; } } return OK_; }
// as ._Z10f_00f035e0PK11Ci_00f035e0R12hkV_00f035e0S3_ 00f035e0
