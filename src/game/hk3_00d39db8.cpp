// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d39db8 { char m_bool; hkBool_00d39db8() {} hkBool_00d39db8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d39db8 { int m_finishing; };
struct hkThreadMemory_00d39db8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d39db8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d39db8 {  virtual ~hkBaseObject_00d39db8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d39db8 : hkBaseObject_00d39db8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d39db8() { m_referenceCount = 1; } 
    hkReferencedObject_00d39db8(hkFinishLoadedObjectFlag_00d39db8) {}
    virtual ~hkReferencedObject_00d39db8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d39db8* b = static_cast<hkReferencedObject_00d39db8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d39db8* b = static_cast<hkReferencedObject_00d39db8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d39db8> struct hkArray_00d39db8 { T_00d39db8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d39db8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d39db8(hkFinishLoadedObjectFlag_00d39db8) {}
  ~hkArray_00d39db8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d39db8), 24); }
  T_00d39db8& operator[](int i) { return m_data[i]; } const T_00d39db8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d39db8* begin() { return m_data; }
  void pushBack(const T_00d39db8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d39db8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { OK_, FAIL_ }; struct hkOstream_00d39db8 : hkReferencedObject_00d39db8 { void* m_w; hkOstream_00d39db8(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00d39db8() __asm__("fn_00ca29f0"); hkOstream_00d39db8& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct hkErrStream_00d39db8 : hkOstream_00d39db8 { hkErrStream_00d39db8(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00d39db8 : hkBaseObject_00d39db8 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00d39db8* g_err_01558b94; extern "C" float fn_00a78490(float a, float b); struct U_00d39db8 { }; hkOstream_00d39db8& osu(hkOstream_00d39db8* o, u32 v) __asm__("fn_00ca2f8c"); struct Md_00d39db8 { u32 z[96]; float m_384, m_388; u32 y[2]; u32 m_400; hkBool_00d39db8 m_404; void ck() const { if (!m_404) { char b[512]; hkErrStream_00d39db8 os(b, 512); osu(&(os << "No mass properties available ("), m_400) << ")"; if (g_err_01558b94->message(3, 0xe0e8, b, "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 320)) { __asm__ volatile("tw 31,1,1"); } } } }; struct Ma_00d39db8 : hkReferencedObject_00d39db8 { Md_00d39db8* m_8; float se() const; float g1() const { m_8->ck(); return m_8->m_384; } float g2() const { m_8->ck(); return m_8->m_388; } };
float Ma_00d39db8::se() const { const float r = fn_00a78490(g1(), 2.0f / 3.0f); return r * 4.8359757f / g2(); }
// as ._ZNK11Ma_00d39db82seEv 00d39db8
