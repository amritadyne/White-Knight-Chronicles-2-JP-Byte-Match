// hkBufferedStreamWriter::~hkBufferedStreamWriter. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkFreeNode { hkFreeNode* next; }; struct hkFreeList { hkFreeNode* head; int n; void put(hkFreeNode* p) { n++; p->next = head; head = p; } };
struct hkThreadMemory; extern "C" void fn_00c8e590(hkThreadMemory*, int, void*, int); extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
struct hkThreadMemory { virtual void* allocate(int, int); virtual void deallocate(void*); char z[32]; int limit; hkFreeList lists[17]; void deallocateRow(void* p, int row, int cl) { if (lists[row].n < limit) { hkFreeList* l = &lists[row]; l->put((hkFreeNode*)p); } else fn_00c8e590(this, row, p, cl); } };
extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int); extern "C" void fn_00c922e8(const void*);
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; virtual ~hkReferencedObject() {} void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 27); } void removeReference() const { fn_00c922e8(this); } };
struct hkStreamWriter : hkReferencedObject { virtual ~hkStreamWriter() {} virtual void v2(); virtual void v3(); virtual void v4(); virtual int write(const void* p, int n); virtual void flush(); };
struct hkBufferedStreamWriter : hkStreamWriter { hkStreamWriter* stream; char* buf; int bufSize; int bufCapacity; char ownBuffer; virtual ~hkBufferedStreamWriter(); virtual void flush(); void flushAll() { if (stream) { flushBuffer(); if (stream) stream->flush(); } } int flushBuffer() { int done = 0; const int n = bufSize; while (done < n) { int w = stream->write(buf + done, n - done); done += w; if (w == 0) return 0; } bufSize = 0; return done; } };
hkBufferedStreamWriter::~hkBufferedStreamWriter() { flushAll(); if (stream) stream->removeReference(); if (ownBuffer) hkThreadMemory__s_threadMemory->deallocate(buf); }
