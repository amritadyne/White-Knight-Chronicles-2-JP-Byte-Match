// hkMemoryTrackStreamReader::~hkMemoryTrackStreamReader. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkFreeNode { hkFreeNode* next; }; struct hkFreeList { hkFreeNode* head; int n; void put(hkFreeNode* p) { n++; p->next = head; head = p; } };
struct hkThreadMemory; extern "C" void fn_00c8e590(hkThreadMemory*, int, void*, int); extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
struct hkThreadMemory { virtual void* allocate(int, int); virtual void deallocate(void*); char z[32]; int limit; hkFreeList lists[17]; void deallocateRow(void* p, int row, int cl) { if (lists[row].n < limit) { hkFreeList* l = &lists[row]; l->put((hkFreeNode*)p); } else fn_00c8e590(this, row, p, cl); } };
extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int); extern "C" void fn_00c922e8(const void*);
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; virtual ~hkReferencedObject() {} void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 27); } void removeReference() const { fn_00c922e8(this); } };
template <class T> struct hkArray { T* d; int n; int cap; void freeIt() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } ~hkArray() { freeIt(); } void clearAndDeallocate() { freeIt(); d = 0; n = 0; cap = 0x80000000 | (cap & 0x40000000); } };
struct hkMemoryTrack { int sectorSize; int lastSector; hkArray<char*> sectors; ~hkMemoryTrack() { clear(); } void operator delete(void* p) { hkThreadMemory__s_threadMemory->deallocateRow(p, 2, 22); }
  void clear() { hkArray<char*>& s = sectors; for (int i = 0; i < s.n; i++) fn_00c8f930(hkThreadMemory__s_threadMemory, s.d[i], sectorSize, 1); sectors.clearAndDeallocate(); lastSector = sectorSize; } };
struct hkStreamReader : hkReferencedObject { virtual ~hkStreamReader() {} };
struct hkMemoryTrackStreamReader : hkStreamReader { hkMemoryTrack* track; int pos; int memType; virtual ~hkMemoryTrackStreamReader(); };
hkMemoryTrackStreamReader::~hkMemoryTrackStreamReader() { if (memType == 1) delete track; }
