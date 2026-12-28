#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
typedef u32 VT; struct Du; typedef Du* It; struct Mp { struct E { u32 k; VT v; }; E* m_0; int m_4; int m_8; It gi() const { int i; for (i = 0; i <= m_8; i++) { if (m_0[i].k != 0xffffffff) break; } return (It)(u32)i; } It gn(It it) const { int i = (int)(u32)it; for (i += 1; i <= m_8; i++) { if (m_0[i].k != 0xffffffff) break; } return (It)(u32)i; } hkBool ok(It it) const { int i = (int)(u32)it; return i <= m_8; } const VT& gv(It it) const { int i = (int)(u32)it; return m_0[i].v; } Mp() __asm__("fn_00cb8350"); ~Mp() __asm__("fn_00cb8e40"); It fk(u32 k) const __asm__("fn_00cb8954"); hkBool ins(u32 k, u32 v) __asm__("fn_00cb92e4"); void sv(It it, u32 v) { int i = (int)(u32)it; m_0[i].v = v; } }; struct Cc : hkReferencedObject { hkArray<u16> m_8; hkArray<u8> m_20; hkBool ic() const; }; enum Fl { F1 = 1, F2 = 2 }; hkBool Cc::ic() const { Mp m; int b = 0; const int nf = m_20.m_size; for (int i = 0; i < nf; i++) { const int nv = m_20[i]; const u16* p = &m_8[b]; u16 pr = m_8[b + nv - 1]; for (int j = 0; j < nv; j++) { const u16 c = m_8[b + j]; u32 k; Fl f; if (c > pr) { k = ((c << 16) | pr) + 1; f = F1; k = ((pr << 16) | c) + 1; f = F2; } else { k = ((c << 16) | pr) + 1; f = F1; } It it = m.fk(k); if (m.ok(it)) { const u32 v = m.gv(it); if (v & f) return false; m.sv(it, v | f); } else { m.ins(k, f); } pr = c; } b += nv; } for (It it = m.gi(); m.ok(it); it = m.gn(it)) { if (m.gv(it) != 3) return false; } return true; }
// as ._ZNK2Cc2icEv 00ddaca8