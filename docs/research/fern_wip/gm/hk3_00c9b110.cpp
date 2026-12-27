#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct Ca { char* d; volatile int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void ss(int k) { const int q = c & 0x3fffffff; if (q < k) { const int c2 = 2 * q; rr(k < c2 ? c2 : k, 1); } n = k; } }; extern "C" { int fn_00c8701c(const char* a, const char* b); int fn_00c86adc(const char*); void fn_00c86fcc(char* d, const char* s); } char* f(const char* p, Ca* o_) { Ca& o = *o_; const char* const ap = "/app_home/"; if (fn_00c8701c(p, ap) == 0 || fn_00c8701c(p, "/dev_hdd0/") == 0 || fn_00c8701c(p, "/dev_hdd1/") == 0 || fn_00c8701c(p, "/dev_ms/") == 0 || fn_00c8701c(p, "/dev_usb/") == 0 || fn_00c8701c(p, "/dev_bdvd/") == 0 || fn_00c8701c(p, "/host_root/") == 0) { const int n = fn_00c86adc(p) + 1; o.ss(n); fn_00c86fcc(o.d, p); } else { int i = 0; while (p[i] == '.' || p[i] == '/') i++; p += i; const int l = fn_00c86adc(ap); const int n = fn_00c86adc(p) + l + 1; o.ss(n); fn_00c86fcc(o.d, ap); fn_00c86fcc(o.d + l, p); } char* d = o.d; d[o.n - 1] = 0; return o.d; }
// as ._Z1fPKcP2Ca 00c9b110