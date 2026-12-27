#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
struct Me { int k; int v; }; struct Mp { Me* d; int n; int m; int ix(int k, int df) const __asm__("fn_00cb88d8"); int fi(int k) const __asm__("fn_00cb8954"); void rm(int i) __asm__("fn_00cb8570"); int gk(int i) const { return d[i].k; } int gv(int i) const { return d[i].v; } int be() const { int i; for (i = 0; i <= m; ++i) { if (d[i].k != -1) break; } return i; } int nx(int i) const { int j = i + 1; for (; j <= m; ++j) { if (d[j].k != -1) break; } return j; } hkBool ok(int i) const { return i <= m; } }; struct En { int* p; int nx; }; struct RG { En* m_0; u32 y[2]; Mp m_12; int m_24; void mg(const Mp& o); }; void RG::mg(const Mp& o) {  for (int i = o.be(); o.ok(i); i = o.nx(i)) { const int k = o.gk(i); const int v = o.gv(i); for (int j = m_12.ix(k, -1); j != -1; j = m_0[j].nx) *m_0[j].p = v; const int t = m_12.fi(k); const int h = m_12.gv(t); m_12.rm(t); if (h != -1) { int j; for (j = h; m_0[j].nx != -1; j = m_0[j].nx) ; m_0[j].nx = m_24; m_24 = h; } } }
// as ._ZN2RG2mgERK2Mp 00d17648