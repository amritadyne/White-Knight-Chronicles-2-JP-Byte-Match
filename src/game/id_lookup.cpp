// Lookup of a record by its 16-bit id in one of several tables of an
// object: 29 instances (188 bytes each) at 0x453b48-0x457ce8, differing in
// the offsets of the owner pointer, the table and its count. The loop must
// step a record pointer with a down-counting `while (n--)`: an index loop
// gives GCC's other layout (the first test inside the loop). Members are
// real struct fields: FIELD's char* arithmetic gives lwzu.
#include "wkc2.h"

extern "C" u8 fn_0037a360(void*);
struct id_rec { u32 a, b; u16 id; u16 pad; };

#define ID_LOOKUP(name, o4, ob, on) \
struct name##_obj { char p0[o4]; void* owner; char p1[ob - o4 - 4]; id_rec* table; char p2[on - ob - 4]; u32 count; }; \
extern "C" id_rec* name(name##_obj* a0, int a1) { \
    if (a0->owner == 0) return 0; \
    if (a0->table == 0 || a0->count == 0) return 0; \
    if (!fn_0037a360(a0->owner)) return 0; \
    id_rec* p = a0->table; \
    u32 n = a0->count; \
    while (n--) { if (p->id == a1) return p; p++; } \
    return 0; \
}

ID_LOOKUP(fn_00453b48, 4, 92, 100)
ID_LOOKUP(fn_00453da0, 4, 80, 88)
ID_LOOKUP(fn_00453ff8, 304, 356, 364)
ID_LOOKUP(fn_00454250, 304, 344, 352)
ID_LOOKUP(fn_004544a8, 304, 332, 340)
ID_LOOKUP(fn_00454700, 304, 320, 328)
ID_LOOKUP(fn_00454958, 304, 308, 316)
ID_LOOKUP(fn_00454bb0, 168, 292, 300)
ID_LOOKUP(fn_00454e08, 168, 280, 288)
ID_LOOKUP(fn_00455060, 168, 268, 276)
ID_LOOKUP(fn_004552b8, 168, 256, 264)
ID_LOOKUP(fn_00455510, 168, 244, 252)
ID_LOOKUP(fn_00455768, 168, 232, 240)
ID_LOOKUP(fn_004559c0, 168, 220, 228)
ID_LOOKUP(fn_00455c18, 168, 208, 216)
ID_LOOKUP(fn_00455e70, 168, 196, 204)
ID_LOOKUP(fn_004560c8, 168, 184, 192)
ID_LOOKUP(fn_00456320, 168, 172, 180)
ID_LOOKUP(fn_00456578, 104, 156, 164)
ID_LOOKUP(fn_004567d0, 104, 144, 152)
ID_LOOKUP(fn_00456a28, 104, 132, 140)
ID_LOOKUP(fn_00456c80, 104, 120, 128)
ID_LOOKUP(fn_00456ed8, 104, 108, 116)
ID_LOOKUP(fn_00457130, 4, 68, 76)
ID_LOOKUP(fn_00457388, 4, 56, 64)
ID_LOOKUP(fn_004575e0, 4, 44, 52)
ID_LOOKUP(fn_00457838, 4, 32, 40)
ID_LOOKUP(fn_00457a90, 4, 20, 28)
ID_LOOKUP(fn_00457ce8, 4, 8, 16)
