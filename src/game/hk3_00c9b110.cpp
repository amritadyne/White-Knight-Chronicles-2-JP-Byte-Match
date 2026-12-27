#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c9b110 { char m_bool; hkBool_00c9b110() {} hkBool_00c9b110(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c9b110 { int m_finishing; };
struct hkThreadMemory_00c9b110 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c9b110* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c9b110 {  virtual ~hkBaseObject_00c9b110() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c9b110 : hkBaseObject_00c9b110 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c9b110() { m_referenceCount = 1; } 
    hkReferencedObject_00c9b110(hkFinishLoadedObjectFlag_00c9b110) {}
    virtual ~hkReferencedObject_00c9b110() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c9b110* b = static_cast<hkReferencedObject_00c9b110*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c9b110* b = static_cast<hkReferencedObject_00c9b110*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c9b110> struct hkArray_00c9b110 { T_00c9b110* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c9b110() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c9b110(hkFinishLoadedObjectFlag_00c9b110) {}
  ~hkArray_00c9b110() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c9b110), 24); }
  T_00c9b110& operator[](int i) { return m_data[i]; } const T_00c9b110& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c9b110* begin() { return m_data; }
  void pushBack(const T_00c9b110& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c9b110)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ca_00c9b110 { char* d; volatile int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void ss(int k) { const int q = c & 0x3fffffff; if (q < k) { const int c2 = 2 * q; rr(k < c2 ? c2 : k, 1); } n = k; } }; extern "C" { int fn_00c8701c(const char* a, const char* b); int fn_00c86adc(const char*); void fn_00c86fcc(char* d, const char* s); }
char* f_00c9b110(const char* p, Ca_00c9b110* o_) { Ca_00c9b110& o = *o_; const char* const ap = "/app_home/"; if (fn_00c8701c(p, ap) == 0 || fn_00c8701c(p, "/dev_hdd0/") == 0 || fn_00c8701c(p, "/dev_hdd1/") == 0 || fn_00c8701c(p, "/dev_ms/") == 0 || fn_00c8701c(p, "/dev_usb/") == 0 || fn_00c8701c(p, "/dev_bdvd/") == 0 || fn_00c8701c(p, "/host_root/") == 0) { const int n = fn_00c86adc(p) + 1; o.ss(n); fn_00c86fcc(o.d, p); } else { int i = 0; while (p[i] == '.' || p[i] == '/') i++; p += i; const int l = fn_00c86adc(ap); const int n = fn_00c86adc(p) + l + 1; o.ss(n); fn_00c86fcc(o.d, ap); fn_00c86fcc(o.d + l, p); } char* d = o.d; d[o.n - 1] = 0; return o.d; }
// as ._Z10f_00c9b110PKcP11Ca_00c9b110 00c9b110
