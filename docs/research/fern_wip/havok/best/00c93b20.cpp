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
enum Rs { OK_, FAIL_ }; struct Me { u32 a[3]; u8 m_12; u8 b[11]; void* sc() const __asm__("fn_00c94ab8"); void* ec() const __asm__("fn_00c94ac0"); int iv(const void* p) const __asm__("fn_00c956a8"); }; struct Tp { u32 a[2]; u16 m_8; }; extern "C" const Tp* fn_00c94a8c(u8 t); extern "C" void fn_00c86d2c(void* d, const void* s, int n); struct Va { int m_0; u32 a[3]; u32 m_16; void* m_20; }; struct Kl { u32 a; const Kl* m_4; u32 b[4]; const Me* m_24; int m_28; const int* m_32; int nm() const { int n = m_28; const Kl* p = m_4; while (p) { n += p->m_28; p = p->m_4; } return n; } Rs gd(int i, u32 o_) const; };
Rs Kl::gd(int i, u32 o_) const { Va& o = *(Va*)o_; int k = i - nm(); for (const Kl* c = this; c; c = c->m_4) { k += c->m_28; if (k >= 0) { if (c->m_32 && c->m_32[k] >= 0) { const void* p = (const char*)c->m_32 + c->m_32[k]; const Me& m = c->m_24[k]; const int t = m.m_12; switch (t) { case 20: { void* s = m.sc(); o.m_0 = t; o.m_16 = (u32)p; o.m_20 = s; return OK_; } case 24: { const int v = m.iv(p); void* s = m.ec(); o.m_0 = t; o.m_16 = v; o.m_20 = s; return OK_; } default: { const Tp* q = fn_00c94a8c(t); if (q->m_8 > 64) return FAIL_; o.m_0 = t; fn_00c86d2c(&o.m_16, p, (s16)q->m_8); return OK_; } } } return FAIL_; } } return FAIL_; }
// as ._ZNK2Kl2gdEij 00c93b20
