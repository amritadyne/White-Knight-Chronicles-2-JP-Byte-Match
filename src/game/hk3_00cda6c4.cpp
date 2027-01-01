// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cda6c4 { char m_bool; hkBool_00cda6c4() {} hkBool_00cda6c4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cda6c4 { int m_finishing; };
struct hkThreadMemory_00cda6c4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cda6c4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cda6c4 {  virtual ~hkBaseObject_00cda6c4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cda6c4 : hkBaseObject_00cda6c4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cda6c4() { m_referenceCount = 1; } 
    hkReferencedObject_00cda6c4(hkFinishLoadedObjectFlag_00cda6c4) {}
    virtual ~hkReferencedObject_00cda6c4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cda6c4* b = static_cast<hkReferencedObject_00cda6c4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cda6c4* b = static_cast<hkReferencedObject_00cda6c4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cda6c4> struct hkArray_00cda6c4 { T_00cda6c4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cda6c4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cda6c4(hkFinishLoadedObjectFlag_00cda6c4) {}
  ~hkArray_00cda6c4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cda6c4), 24); }
  T_00cda6c4& operator[](int i) { return m_data[i]; } const T_00cda6c4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cda6c4* begin() { return m_data; }
  void pushBack(const T_00cda6c4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cda6c4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkOstream_00cda6c4 : hkReferencedObject_00cda6c4 { void* m_w; hkOstream_00cda6c4(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00cda6c4() __asm__("fn_00ca29f0"); hkOstream_00cda6c4& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct hkErrStream_00cda6c4 : hkOstream_00cda6c4 { hkErrStream_00cda6c4(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00cda6c4 : hkBaseObject_00cda6c4 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00cda6c4* g_err_01558b94; extern "C" const char* fn_00cf8548(); extern "C" int fn_00c8701c(const char* a, const char* b); struct PR_00cda6c4 { u32 z[5]; const char* m_20; void wn(); };
void PR_00cda6c4::wn() { if (fn_00c8701c(m_20, fn_00cf8548()) != 0) { char buf[512]; hkErrStream_00cda6c4 os(buf, 512); os << "Loaded data contains version " << m_20 << " but the current version is " << fn_00cf8548() << ". Did you call hkVersionUtil::updateToCurrentVersion() or did it fail?"; g_err_01558b94->message(1, 31471 * 65536 + 27654, buf, "Packfile/hkPackfileReader.cpp", 118); } }
// as ._ZN11PR_00cda6c42wnEv 00cda6c4
