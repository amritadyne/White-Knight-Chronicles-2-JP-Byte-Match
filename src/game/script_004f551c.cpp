// Script command: looks objects of g_resources up by the hash of their name.
#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<6>;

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
    char pad_2[720 - 620];
    named_cache e;      // 720
    char pad_2b[752 - 748];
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
extern "C" {
void* fn_0017bcac(void* p, int on, float x, float y, float z);
void* fn_0017bc54(void* p, int on);
void fn_00166670(world* w, void* p, void* m, int a, int b);
void* fn_0020d2bc(void* p, const char* s);
void fn_0020b544(void* p, void* m, float t, u8 flags, int k);
void fn_005128b4(void* p);
void fn_00512c08(void* p, const char* s, void* id);
void fn_004e0700(void* p, bool a, bool b);
void fn_001ff440(void* m);
void fn_0020abf0(void* p, void* m);
void fn_00bc7830(u32 h, void* p);
}
extern "C" {
int fn_00525adc(void* m, u32 id);
int fn_0051f090(void* m, int id, float f);
void fn_001581e4(void* q, bool on);
void fn_00158420(void* q, bool on);
void fn_00156c14(void* p, float a, float b);
void fn_00156c94(void* p, float a, float b);
float fn_00bc36f0(float a, int k);
void fn_00157308(void* q, void* v);
void fn_00513b18(void* o, float a, float b, float c);
void fn_000cd234(void* p, void* v);
const char* fn_00bc37b0(const char* s);
void fn_0015a1d8(void* q, const char* s, bool a, bool b);
}
struct fvec3 { union { struct { float x, y, z; }; float f[3]; }; fvec3() {} fvec3(float a, float b, float c) { x = a; y = b; z = c; } };
struct fvec2 { union { struct { float x, y; }; float f[2]; }; };
typedef float simd __attribute__((vector_size(16)));
struct scene2 { char pad_0[176]; void* f_b0; void* f_b4; };
struct scene3 { void* f_0; world* w; char pad_8[12]; sound_bank* f_14; char pad_18[176 - 24]; void* f_b0; void* f_b4; };
struct offset_info { u32 f_0; u32 bits; char pad_8[100]; bool f_6c; char pad_6d[3]; float x, y, z; };
struct vecq { simd v; vecq() {} vecq(float a, float b, float c) { set(a, b, c); }
    void set(float a, float b, float c) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; }
    void set(float a, float b, float c, float d) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; f[3] = d; }
    vecq& operator+=(const vecq& o) { v = __builtin_altivec_vaddfp(v, o.v); return *this; } };
struct tween { void* cur; void* from; void* to; u8 type, f_d, f_e; char pad_f[5]; float time; char pad_18[4]; float total; };
extern "C" { void fn_005249a4(tween* t); void fn_00bc6460(sound_bank* h, handle_id* id, simd v); void fn_005128b4(void* p); void fn_00512c08(void* p, const char* s, void* id); void fn_004e0700(void* p, bool a, bool b);
void* fn_002e59c8(void* p, u32 id); void* fn_00331de4(void* q); void fn_00517068(void* p, void* x); void fn_00516ff0(void* p, const char* s); u32 fn_00330e4c(void* q); u32 fn_00330e9c(void* q); struct name_entry* fn_0043911c(void* t, u32 k);
u8 fn_00be83c4(void* p); void* fn_00be83e0(void* p); void fn_00166670(world* w, void* p, void* m, int a, int b); void fn_00525358(void* m, u32 id); void fn_005195fc(void* p, void* o); void fn_0051290c(void* p, const char* s); void fn_00518a40(void* o); }
static inline effect* as_effect(named_object* o) { return dynamic_cast<effect*>((any_object*)o); }
static inline void* as_actor(named_object* o) { return dynamic_cast<actor*>((any_object*)o); }
struct lamp { union { struct { float x, y, z, w; }; float p[4]; }; fvec3 color; float f_1c; };
struct light { char pad_0[244]; fvec3 cur, from, to; tween tw; char pad_x[0]; u32 f_138, f_13c; };
/*320*/// In the same file in the original: the call has no nop after it.
extern "C" { static void* __attribute__((noinline)) stub_004e113c() { void* r; __asm__ volatile ("" : "=r"(r)); return r; } }
extern "C" int fn_004f551c(script_value* v, int n) {
    const char* s = fn_0003faac(v);
    light* l = (light*)g_resources->d.get(hash(s));
    if (l != 0) {
        script_value* a = v + 1;
        float x = fn_0003fa18(a++);
        float y = fn_0003fa18(a++);
        float z = fn_0003fa18(a++);
        int k2 = fn_0003f9e4(a);
        int k = k2;
        if (n > 5) k2 = fn_0003f9e4(a + 1);
        void* m = ((scene3*)g_scene)->f_b0;
        void* g = stub_004e113c();
        if (m != 0 && g != 0) {
            l->from = l->cur;
            l->to = fvec3(x, y, z);
            fn_005249a4(&l->tw); l->tw.type = 3; l->tw.total = (float)k2 * 0.0333333351f; l->tw.cur = &l->cur; l->tw.from = &l->from; l->tw.to = &l->to; l->tw.f_e = 0; l->tw.time = (float)k * 0.0333333351f;
        }
    }

    return 1;
}
