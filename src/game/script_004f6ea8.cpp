// Script command: looks objects of g_resources up by the hash of their name.
#include "wkc2.h"

struct frame_info { float f_0; };
struct settings { u32 f_0, f_4; };
struct handle_id { u32 a, b; };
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
struct any_object { virtual ~any_object(); };
struct actor : any_object { u32 f_4; };
struct __attribute__((aligned(8))) named_object : any_object {
    char pad_4[60];
    union { struct { u32 f_40, f_44; }; handle_id id; };
    u32 f_48;
    char pad_4c[64];
    int f_8c;
    u8 f_90;
    float f_94, f_98;
    char pad_9c[28];
    void blend(int k, float a, float b) { if (k != 0) { f_94 = a; f_98 = b; f_90 = 1; } else f_90 = 0; }
    unsigned int bit_0 : 8;
    unsigned int on : 1;
    unsigned int bit_9 : 1;
    unsigned int bit_10 : 1;
    unsigned int fade : 1;
    unsigned int bit_12 : 20;
    float time;
    char pad_c0[12];
    float f_cc, f_d0;
};
struct effect : any_object { char pad_4[404]; float f_198, f_19c; union { u32 f_1a0; float f_1a0f; }; };
struct resource_set {
    u32 f_0, f_4;
    void* f_8;
    char pad_c[516];
    named_cache a;      // 528
    char pad_1[592 - 556];
    named_cache b;      // 592
    char pad_2[752 - 620];
    named_cache c;      // 752
    char pad_3[784 - 780];
    named_cache d;      // 784
};
struct scene { char pad_0[4]; struct world* w; char pad_8[12]; struct sound_bank* f_14; char pad_18[20]; void* f_2c; };
struct info_block { u32 f_0; union { u32 bits; struct { u32 x0 : 10; u32 hidden_x : 1; u32 x1 : 21; }; }; bool hidden() const { return hidden_x; } };
struct game_globals { resource_set* set; u32 f_4; struct info_block* info; };
extern resource_set* g_resources;
extern game_globals g_res;
extern scene* g_scene;
extern struct hasher g_hasher;
extern struct type_info_ g_type_a, g_type_b, g_type_c;
extern struct settings* g_settings;
extern struct frame_info* g_frame;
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
int fn_0003f9e4(script_value* v);
void* fn_0051387c(void* p);
void fn_00157368(void* p, int on);
void fn_0015730c(void* p, int a, int b);
void fn_0016a8b4(world* w, void* p, int k, const char* s, void* t, int z);
void fn_001649cc(void* p, int flag, int on);
void fn_00bc62d0(sound_bank* h, void* id, const char* s, int on);
int fn_004f05ac(script_value* v, int n, named_object* o, int k);
void* fn_00bc3e60(void* o, type_info_* a, type_info_* b, int k);
void fn_0051affc(void* p);
void fn_00bc7930(sound_bank* h, u32 id, int k);
}
static inline u32 hash(const char* s) { return fn_000769b4(&g_hasher, s, 0, -1, 0, 0); }
struct part { virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); virtual void m13(); virtual void m14(); virtual void m15(); virtual void m16(); virtual void m17(); virtual void show(int on); };
struct part_ref { part* p; part_ref(part* a) : p(a) {} };
struct part2 : part {};
static inline int shown(part* q) { if (q != 0) q->show(1); return 1; }
static inline void show1(part* const& p) { if (p != 0) p->show(1); }
static inline void show2(part* const p) { if (p != 0) p->show(1); }
static inline void do_show(part* p) { p->show(1); }
static inline void show3(part* p) { if (p != 0) do_show(p); }
static inline void do_show4(part& p) { p.show(1); }
static inline void show4(part* p) { if (p != 0) do_show4(*p); }
static inline void show(void* p) { part* q = (part*)p; if (q != 0) q->show(1); }
static inline part* part_of(void* p) { return (part*)fn_0051387c(p); }
static inline effect* as_effect(named_object* o) { return dynamic_cast<effect*>((any_object*)o); }
static inline void* as_actor(named_object* o) { return dynamic_cast<actor*>((any_object*)o); }
struct der : part { int z; virtual void extra(); };
struct oth { int a; };
struct mder : part, oth { int z; };
struct vder : virtual part { };
extern "C" { u32 f1(void*) asm(".fn_0051387c"); int f2(void*) asm(".fn_0051387c"); part* f3(void*) asm(".fn_0051387c"); part* f4(void*) asm(".fn_0051387c") __attribute__((pure)); der* f5(void*) asm(".fn_0051387c"); mder* f6(void*) asm(".fn_0051387c"); part* f9(void*) asm(".fn_0051387c") __attribute__((const)); any_object* f7(void*); vder* f8(void*); }
extern "C" int fn_004f6ea8(script_value* v) {
    const char* s = fn_0003faac(v);
    named_object* o = g_resources->a.get(hash(s));
    void* p = as_actor(o);
    if (p == 0) return 0;
    part* q = f3(p);
    if (q) q->show(1);
    return 1;
}
