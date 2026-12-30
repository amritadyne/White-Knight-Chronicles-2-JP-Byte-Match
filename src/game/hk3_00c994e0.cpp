// Creates every registered singleton; those that depend on a later one are retried until all exist.
#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" void fn_00c86620(void* a, int size);
template <class T> struct Array { T* d; int n; int c; Array() : d(0), n(0), c(0x80000000) {} ~Array() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } int sz() const { return n; } T& operator[](int i) { return d[i]; } void pushBack(const T& x) { if (n == cap()) fn_00c86620(this, sizeof(T)); d[n++] = x; } void rm(int i) { n--; d[i] = d[n]; } };
struct Node { void* (*create)(); Node* next; void** value; };
extern Node* lbl_01557464;
void init() __asm__("xg");
void init() { Array<Node*> todo; Node** prev = &lbl_01557464; Node* s = lbl_01557464; while (s) { if (*s->value == 0) { void* const v = s->create(); if (v) { *s->value = v; prev = &s->next; s = s->next; } else { todo.pushBack(s); Node* const o = *prev; s = s->next; o->next = 0; *prev = s; } } else { prev = &s->next; s = s->next; } } while (todo.sz()) { for (int i = todo.sz() - 1; i >= 0; i--) { Node* const q = todo[i]; void* const v = q->create(); if (v) { *q->value = v; *prev = q; prev = &q->next; todo.rm(i); } } } }
// as .xg 00c994e0
