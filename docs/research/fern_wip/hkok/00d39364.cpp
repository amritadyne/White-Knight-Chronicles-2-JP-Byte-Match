// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct hkOstream : hkReferencedObject { void* m_w; hkOstream(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream() __asm__("fn_00ca29f0"); hkOstream& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream& operator<<(u32 s) __asm__("fn_00ca2f8c"); }; struct hkErrStream : hkOstream { hkErrStream(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er : hkBaseObject { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er* g_err_01558b94; extern const char q3[] __asm__("lbl_01215238"); struct Tr { hkV r[4]; Tr() {} Tr& operator=(const Tr& o) { hkV* a = r; const hkV* b = o.r; a[0] = b[0]; a[1] = b[1]; a[2] = b[2]; a[3] = b[3]; return *this; } }; struct Im { u32 z[64]; Tr m_256; hkV m_320; u32 y[16]; u32 m_400; hkBool m_404, m_405; }; struct CH { u32 z[2]; Im* m_8; void mp(Tr& t, hkV& v) const; };
void CH::mp(Tr& t, hkV& v) const { Im& h = *m_8; if (!(h.m_404.m_bool)) { char buf[512]; hkErrStream os(buf, 512); os << "No mass properties available (" << h.m_400 << q3; if (g_err_01558b94->message(3, 57576, buf, "GeometryProcessing/ConvexHull/hkgpConvexHull.cpp", 320)) { __asm__ volatile("tw 31,1,1"); } } t = m_8->m_256; v = m_8->m_320; }
// as ._ZNK2CH2mpER2TrR3hkV 00d39364
