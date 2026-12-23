// Script command: looks objects of g_resources up by the hash of their name.
#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<26>;

struct script_value { u32 type; u32 value; };
struct cache_entry { struct named_object* value; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct named_cache {
    cache_list used, free;
    cache_block* block;
    u32 table;
    u32 f_14, f_18;

    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((char*)block->base + table); }
    cache_entry* at(u32 i) { return entry(indices()[i]); }
    u32 find(u32 count, u32 key) {
        if (count == 0) return 0xffff;
        u32 lo = 0;
        u32 hi = count - 1;
        int mid = 0;
        while (lo <= hi) {
            mid = lo + ((hi - lo) >> 1);
            cache_entry* e = entry(indices()[mid]);
            if (key == e->key) {
                for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break;
                return mid;
            }
            if (key < e->key) {
                if (mid <= 0) break;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        return 0xffff;
    }
    cache_entry* lookup(u32 key) {
        if (first() == 0) return 0;
        u32 i = find(used.count, key);
        return i < used.count ? at(i) : 0;
    }
    struct named_object* get(u32 key) {
        cache_entry* e = lookup(key);
        return e != 0 ? e->value : 0;
    }
};
struct named_object {
    char pad_0[64];
    u32 f_40, f_44, f_48;
    char pad_4c[108];
    unsigned long bit_0 : 8;
    unsigned long on : 1;
    unsigned long bit_9 : 55;
};
struct effect { char pad_0[408]; float f_198, f_19c; u32 f_1a0; };
struct resource_set {
    char pad_0[528];
    named_cache a;      // 528
    char pad_1[592 - 556];
    named_cache b;      // 592
    char pad_2[752 - 620];
    named_cache c;      // 752
};
struct scene { char pad_0[4]; struct world* w; char pad_8[12]; u32 f_14; };
extern resource_set* g_resources;
extern scene* g_scene;
extern struct hasher g_hasher;
extern struct type_info_ g_type_a, g_type_b;
extern "C" {
const char* fn_0003faac(script_value* v);
float fn_0003fa18(script_value* v);
u32 fn_000769b4(hasher* h, const char* s, int seed, int n, int a, int b);
void fn_00514938(named_object* o, int on);
void* fn_001684d8(world* w, u32 id);
void* fn_0016820c(world* w, u32 id);
void fn_0017b9c0(void* p);
void fn_0017b90c(void* p);
void fn_0016b188(world* w, void* p);
void fn_00166f50(world* w, void* p);
int fn_004f05ac(script_value* v, int n, named_object* o, int k);
void* fn_00bc3e60(named_object* o, type_info_* a, type_info_* b, int k);
void fn_0051affc(void* p);
void fn_00bc7930(u32 h, u32 id, int k);
}
static inline u32 hash(const char* s) { return fn_000769b4(&g_hasher, s, 0, -1, 0, 0); }
extern "C" int fn_0050655c(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->a.get(hash(s));
    u32 id = o != 0 ? o->f_48 : 0;
    world* w = g_scene->w;
    if (w != 0) {
        void* p = fn_001684d8(w, id);
        if (p != 0) fn_0017b9c0(p);
    }
    return 1;
}
