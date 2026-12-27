// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c97520 { char m_bool; hkBool_00c97520() {} hkBool_00c97520(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c97520 { int m_finishing; };
struct hkThreadMemory_00c97520 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c97520* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c97520 {  virtual ~hkBaseObject_00c97520() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c97520 : hkBaseObject_00c97520 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c97520() { m_referenceCount = 1; } 
    hkReferencedObject_00c97520(hkFinishLoadedObjectFlag_00c97520) {}
    virtual ~hkReferencedObject_00c97520() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c97520* b = static_cast<hkReferencedObject_00c97520*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c97520* b = static_cast<hkReferencedObject_00c97520*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c97520> struct hkArray_00c97520 { T_00c97520* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c97520() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c97520(hkFinishLoadedObjectFlag_00c97520) {}
  ~hkArray_00c97520() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c97520), 24); }
  T_00c97520& operator[](int i) { return m_data[i]; } const T_00c97520& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c97520* begin() { return m_data; }
  void pushBack(const T_00c97520& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c97520)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { OK_, FAIL_ }; struct hkOstream_00c97520 : hkReferencedObject_00c97520 { void* m_w; hkOstream_00c97520(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream_00c97520() __asm__("fn_00ca29f0"); hkOstream_00c97520& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream_00c97520& operator<<(int s) __asm__("fn_00ca3030"); }; struct hkErrStream_00c97520 : hkOstream_00c97520 { hkErrStream_00c97520(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er_00c97520 : hkBaseObject_00c97520 { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er_00c97520* g_err_01558b94; extern "C" { int fn_010593e8(void*); int fn_010593a8(void*); } struct Mr_00c97520 { virtual void a0(); virtual void fr(void* p); }; extern __thread Mr_00c97520* tls_r __asm__("hkThreadMemory__s_threadMemoryInstance"); struct Ts_00c97520 { u32 z[2]; void* m_8; void* m_12; u8 a, m_17; void sh(); }; 
void Ts_00c97520::sh() { { int e = fn_010593e8(m_8); if (e) { char buf[512]; hkErrStream_00c97520 os(buf, 512); os << "cellSpursShutdownTaskset failed: " << e; if (g_err_01558b94->message(3, 0x73e432a3, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 350)) { __asm__ volatile("tw 31,1,1"); } } } { int e = fn_010593a8(m_8); if (e) { char buf[512]; hkErrStream_00c97520 os(buf, 512); os << "cellSpursJoinTaskset failed: " << e; if (g_err_01558b94->message(3, 0x73e432a3, buf, "Spu/Util/Ps3/hkPs3SpuUtil.cpp", 354)) { __asm__ volatile("tw 31,1,1"); } } } m_17 = 0; tls_r->fr(m_8); tls_r->fr(m_12); }
// as ._ZN11Ts_00c975202shEv 00c97520
