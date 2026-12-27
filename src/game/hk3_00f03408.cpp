// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f03408 { char m_bool; hkBool_00f03408() {} hkBool_00f03408(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f03408 { int m_finishing; };
struct hkThreadMemory_00f03408 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f03408* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f03408 { hkBaseObject_00f03408() {} virtual ~hkBaseObject_00f03408() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f03408 : hkBaseObject_00f03408 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f03408() : m_referenceCount(1) {} 
    hkReferencedObject_00f03408(hkFinishLoadedObjectFlag_00f03408) {}
    virtual ~hkReferencedObject_00f03408() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f03408* b = static_cast<hkReferencedObject_00f03408*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f03408* b = static_cast<hkReferencedObject_00f03408*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f03408> struct hkArray_00f03408 { T_00f03408* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f03408() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f03408(hkFinishLoadedObjectFlag_00f03408) {}
  ~hkArray_00f03408() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f03408), 24); }
  T_00f03408& operator[](int i) { return m_data[i]; } const T_00f03408& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f03408* begin() { return m_data; }
  void pushBack(const T_00f03408& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f03408)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { OK_, FAIL_ }; struct hkOstream_00f03408 : hkReferencedObject_00f03408 { void* m_w; hkOstream_00f03408(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00f03408() __asm__("fn_00ca29f0"); hkOstream_00f03408& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct hkErrStream_00f03408 : hkOstream_00f03408 { hkErrStream_00f03408(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00f03408 : hkBaseObject_00f03408 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00f03408* g_err_01558b94; struct Cd_00f03408 { virtual ~Cd_00f03408(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int ty() const; u32 z[43]; void* m_176; void* ga() const __asm__("fn_00dec99c"); void* gb() const __asm__("fn_00dec9a4"); void* gc() const __asm__("fn_00dec9ac"); };
Rs f_00f03408(const Cd_00f03408* d, void*& a, void*& b, void*& c) { switch (d->ty()) { case 2: a = d->m_176; b = 0; c = 0; return OK_; case 7: a = d->ga(); b = d->gb(); c = d->gc(); return OK_; default: { a = b = c = 0; char buf[512]; hkErrStream_00f03408 os(buf, 512); os << "This type of constraint does not have motors"; g_err_01558b94->message(1, 0xabbae233, buf, "Constraint/Bilateral/hkpConstraintUtils.cpp", 236); return FAIL_; } } return OK_; }
// as ._Z10f_00f03408PK11Cd_00f03408RPvS3_S3_ 00f03408
