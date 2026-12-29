# generic cache: GC(value type decl name)
GC='''extern "C" { void* fn_00bc2f30(void*, int, u32); }
struct mem_pool { u32 a, b, c; mem_pool(int id) __asm__("fn_0002b48c"); }; extern "C" void fn_0002b8ec(mem_pool p, void* at, u32 size);
template<class V, class K> struct CE { V value; K key; u16 next, at; void reset(const V& none) { key = 0; value = none; next = 0; at = 0; } };
template<class V, class K> struct CB { CE<V, K>* base; u32 f4; };
struct CL { u16 first, last, count; void clear() { __builtin_memset(this, 0, 6); } };
template<class V, class K> struct Cache { typedef CE<V, K> E; CL used, free; CB<V, K>* block; u32 table; u8 group; bool grows; u16 size; V none;
E* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
u16 index(const E* e) { u16 i; if (e == 0) i = 0; else i = ((u32)e - (u32)block->base) / sizeof(E) + 1; return i; }
void reset(E* e) { @@r }
u16* indices() { return (u16*)((u32)block->base + table); }
void clear_used() { E* last = 0; E* first = entry(used.first); E* e = first; while (e != 0) { E* n = entry(e->next); reset(e); e->next = index(n); last = e; e = n; }
E* t = entry(free.last); if (t != 0) { t->next = index(first); if (last != 0) free.last = index(last); free.count += used.count; } else { free = used; } used.clear(); if (table != 0) fn_00bc2f30(indices(), 0, size * 2); }
static u32 bytes(u32 n) { return n * sizeof(E) + n * 2; }
void release() { if (block != 0) { E* base = block->base; for (u32 i = 0; i < size; i++) reset(base++); if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); block = 0; } }
@@m
};
'''
RR=['e->key = 0; e->value = none; e->next = 0; e->at = 0;','e->value = none; e->key = 0; e->next = 0; e->at = 0;','e->key = 0; e->value = none; e->at = 0; e->next = 0;','e->next = 0; e->at = 0; e->key = 0; e->value = none;']
import itertools
_st=['e->key = 0;','e->value = none;','e->next = 0;','e->at = 0;']
RA=[' '.join(p) for p in itertools.permutations(_st)]
GX2=lambda w: '''struct W2x { %s }; extern "C" extern W2x* g_014a54b8;
'''%w
