// Tables sorted by a 32-bit key: each function checks that its table is loaded
// and finds one record by binary search. Written by a generator from the
// offsets and record sizes in the original; the halving (>> 1 or / 2) and the
// type of the first flag differ between units.
#include "wkc2.h"

struct Q;
extern "C" bool fn_0037a360(Q*);

struct Record_004356a4 {
    u32 key;
    char pad_4[16];
};
struct Table_004356a4 {
    char pad_0[4];
    Q* data;
    char pad_8[4];
    int count;
    Record_004356a4* list;
    char pad_14[16];
    bool f_24;
};
extern "C" {
Record_004356a4* fn_004356a4(Table_004356a4* a, u32 key) {
    if (!a->f_24) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_004356a4* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_00448318 {
    char pad_0[4];
    u32 key;
    char pad_8[32];
};
struct Table_00448318 {
    Q* data;
    char pad_4[4];
    int count;
    Record_00448318* list;
};
extern "C" {
Record_00448318* fn_00448318(Table_00448318* a, u32 key) {
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_00448318* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_00449ef4 {
    u32 key;
    char pad_4[220];
};
struct Table_00449ef4 {
    char pad_0[1340];
    Q* data;
    char pad_540[4];
    int count;
    Record_00449ef4* list;
};
extern "C" {
Record_00449ef4* fn_00449ef4(Table_00449ef4* a, u32 key) {
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_00449ef4* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_004672ac {
    char pad_0[4];
    u32 key;
    char pad_8[76];
};
struct Table_004672ac {
    char pad_0[208];
    Q* data;
    Record_004672ac* list;
    char pad_d8[4];
    int count;
    char pad_e0[52];
    bool f_114;
};
extern "C" {
Record_004672ac* fn_004672ac(Table_004672ac* a, u32 key) {
    if (!a->f_114) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_004672ac& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_004674b0 {
    char pad_0[4];
    u32 key;
    char pad_8[76];
};
struct Table_004674b0 {
    char pad_0[192];
    Q* data;
    Record_004674b0* list;
    char pad_c8[4];
    int count;
    char pad_d0[67];
    bool f_113;
};
extern "C" {
Record_004674b0* fn_004674b0(Table_004674b0* a, u32 key) {
    if (!a->f_113) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_004674b0& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0046779c {
    char pad_0[4];
    u32 key;
    char pad_8[52];
};
struct Table_0046779c {
    char pad_0[176];
    Q* data;
    Record_0046779c* list;
    char pad_b8[4];
    int count;
    char pad_c0[82];
    bool f_112;
};
extern "C" {
Record_0046779c* fn_0046779c(Table_0046779c* a, u32 key) {
    if (!a->f_112) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0046779c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00467954 {
    char pad_0[4];
    u32 key;
    char pad_8[32];
};
struct Table_00467954 {
    char pad_0[160];
    Q* data;
    Record_00467954* list;
    char pad_a8[4];
    int count;
    char pad_b0[97];
    bool f_111;
};
extern "C" {
Record_00467954* fn_00467954(Table_00467954* a, u32 key) {
    if (!a->f_111) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00467954& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00467b0c {
    char pad_0[4];
    u32 key;
    char pad_8[16];
};
struct Table_00467b0c {
    char pad_0[144];
    Q* data;
    Record_00467b0c* list;
    char pad_98[4];
    int count;
    char pad_a0[111];
    bool f_10f;
};
extern "C" {
Record_00467b0c* fn_00467b0c(Table_00467b0c* a, u32 key) {
    if (!a->f_10f) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00467b0c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00467cc4 {
    u32 key;
    char pad_4[24];
};
struct Table_00467cc4 {
    char pad_0[116];
    Q* data;
    char pad_78[12];
    Record_00467cc4* list;
    char pad_88[4];
    int count;
    char pad_90[127];
    bool f_10f;
};
extern "C" {
Record_00467cc4* fn_00467cc4(Table_00467cc4* a, u32 key) {
    if (!a->f_10f) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00467cc4& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00467e7c {
    char pad_0[4];
    u32 key;
    char pad_8[124];
};
struct Table_00467e7c {
    char pad_0[116];
    Q* data;
    Record_00467e7c* list;
    char pad_7c[4];
    int count;
    char pad_84[139];
    bool f_10f;
};
extern "C" {
Record_00467e7c* fn_00467e7c(Table_00467e7c* a, u32 key) {
    if (!a->f_10f) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00467e7c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00468034 {
    char pad_0[4];
    u32 key;
    char pad_8[112];
};
struct Table_00468034 {
    char pad_0[100];
    Q* data;
    Record_00468034* list;
    char pad_6c[4];
    int count;
    char pad_74[154];
    bool f_10e;
};
extern "C" {
Record_00468034* fn_00468034(Table_00468034* a, u32 key) {
    if (!a->f_10e) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00468034& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_004681e4 {
    char pad_0[4];
    u32 key;
    char pad_8[84];
};
struct Table_004681e4 {
    char pad_0[84];
    Q* data;
    Record_004681e4* list;
    char pad_5c[4];
    int count;
    char pad_64[169];
    bool f_10d;
};
extern "C" {
Record_004681e4* fn_004681e4(Table_004681e4* a, u32 key) {
    if (!a->f_10d) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_004681e4& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_004683e8 {
    char pad_0[4];
    u32 key;
    char pad_8[84];
};
struct Table_004683e8 {
    char pad_0[68];
    Q* data;
    Record_004683e8* list;
    char pad_4c[4];
    int count;
    char pad_54[184];
    bool f_10c;
};
extern "C" {
Record_004683e8* fn_004683e8(Table_004683e8* a, u32 key) {
    if (!a->f_10c) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_004683e8& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00468910 {
    char pad_0[4];
    u32 key;
    char pad_8[32];
};
struct Table_00468910 {
    char pad_0[52];
    Q* data;
    Record_00468910* list;
    char pad_3c[4];
    int count;
    char pad_44[199];
    bool f_10b;
};
extern "C" {
Record_00468910* fn_00468910(Table_00468910* a, u32 key) {
    if (!a->f_10b) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00468910& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00468b64 {
    char pad_0[4];
    u32 key;
    char pad_8[32];
};
struct Table_00468b64 {
    char pad_0[36];
    Q* data;
    Record_00468b64* list;
    char pad_2c[4];
    int count;
    char pad_34[214];
    bool f_10a;
};
extern "C" {
Record_00468b64* fn_00468b64(Table_00468b64* a, u32 key) {
    if (!a->f_10a) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00468b64& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00469150 {
    char pad_0[4];
    u32 key;
    char pad_8[16];
};
struct Table_00469150 {
    char pad_0[20];
    Q* data;
    Record_00469150* list;
    char pad_1c[4];
    int count;
    char pad_24[229];
    bool f_109;
};
extern "C" {
Record_00469150* fn_00469150(Table_00469150* a, u32 key) {
    if (!a->f_109) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00469150& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00469308 {
    char pad_0[4];
    u32 key;
    char pad_8[20];
};
struct Table_00469308 {
    char pad_0[4];
    Q* data;
    Record_00469308* list;
    char pad_c[4];
    int count;
    char pad_14[244];
    bool f_108;
};
extern "C" {
Record_00469308* fn_00469308(Table_00469308* a, u32 key) {
    if (!a->f_108) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00469308& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047e4ec {
    u32 key;
    char pad_4[24];
};
struct Table_0047e4ec {
    char pad_0[320];
    Q* data;
    char pad_144[12];
    int count;
    Record_0047e4ec* list;
    char pad_158[97];
    bool f_1b9;
};
extern "C" {
Record_0047e4ec* fn_0047e4ec(Table_0047e4ec* a, u32 key) {
    if (!a->f_1b9) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047e4ec& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047e5fc {
    u32 key;
    char pad_4[24];
};
struct Table_0047e5fc {
    char pad_0[320];
    Q* data;
    char pad_144[4];
    int count;
    Record_0047e5fc* list;
    char pad_150[105];
    bool f_1b9;
};
extern "C" {
Record_0047e5fc* fn_0047e5fc(Table_0047e5fc* a, u32 key) {
    if (!a->f_1b9) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047e5fc& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047f190 {
    char pad_0[4];
    u32 key;
    char pad_8[8];
};
struct Table_0047f190 {
    char pad_0[200];
    Q* data;
    char pad_cc[4];
    int count;
    Record_0047f190* list;
};
extern "C" {
Record_0047f190* fn_0047f190(Table_0047f190* a, u32 key) {
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047f190& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047f380 {
    char pad_0[4];
    u32 key;
    char pad_8[8];
};
struct Table_0047f380 {
    char pad_0[184];
    Q* data;
    char pad_bc[4];
    int count;
    Record_0047f380* list;
};
extern "C" {
Record_0047f380* fn_0047f380(Table_0047f380* a, u32 key) {
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047f380& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047f570 {
    char pad_0[4];
    u32 key;
    char pad_8[8];
};
struct Table_0047f570 {
    char pad_0[168];
    Q* data;
    char pad_ac[4];
    int count;
    Record_0047f570* list;
};
extern "C" {
Record_0047f570* fn_0047f570(Table_0047f570* a, u32 key) {
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047f570& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047f760 {
    char pad_0[4];
    u32 key;
    char pad_8[8];
};
struct Table_0047f760 {
    char pad_0[152];
    Q* data;
    char pad_9c[4];
    int count;
    Record_0047f760* list;
};
extern "C" {
Record_0047f760* fn_0047f760(Table_0047f760* a, u32 key) {
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047f760& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047fa60 {
    u32 key;
    char pad_4[24];
};
struct Table_0047fa60 {
    char pad_0[128];
    Q* data;
    char pad_84[4];
    int count;
    Record_0047fa60* list;
    char pad_90[296];
    bool f_1b8;
};
extern "C" {
Record_0047fa60* fn_0047fa60(Table_0047fa60* a, u32 key) {
    if (!a->f_1b8) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047fa60& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00481118 {
    char pad_0[4];
    u32 key;
    char pad_8[8];
};
struct Table_00481118 {
    char pad_0[92];
    Q* data;
    char pad_60[4];
    int count;
    char pad_68[4];
    Record_00481118* list;
};
extern "C" {
Record_00481118* fn_00481118(Table_00481118* a, u32 key) {
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00481118& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00481838 {
    char pad_0[4];
    u32 key;
    char pad_8[4];
};
struct Table_00481838 {
    char pad_0[20];
    Q* data;
    char pad_18[16];
    int count;
    Record_00481838* list;
};
extern "C" {
Record_00481838* fn_00481838(Table_00481838* a, u32 key) {
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00481838& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00495f24 {
    char pad_0[4];
    u32 key;
    char pad_8[144];
};
struct Table_00495f24 {
    char pad_0[28];
    Q* data;
    Record_00495f24* list;
    char pad_24[4];
    int count;
    char pad_2c[53];
    bool f_61;
};
extern "C" {
Record_00495f24* fn_00495f24(Table_00495f24* a, u32 key) {
    if (!a->f_61) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00495f24& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00496148 {
    char pad_0[4];
    u32 key;
    char pad_8[16];
};
struct Table_00496148 {
    char pad_0[12];
    Q* data;
    Record_00496148* list;
    char pad_14[4];
    int count;
    char pad_1c[68];
    bool f_60;
};
extern "C" {
Record_00496148* fn_00496148(Table_00496148* a, u32 key) {
    if (!a->f_60) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00496148& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0049b834 {
    u32 key;
    char pad_4[28];
};
struct Table_0049b834 {
    Record_0049b834* list;
    Q* data;
    char pad_8[12];
    int count;
    bool f_18;
};
extern "C" {
Record_0049b834* fn_0049b834(Table_0049b834* a, u32 key) {
    if (!a->f_18) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_0049b834* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0049bfe4 {
    u32 key;
    char pad_4[240];
};
struct Table_0049bfe4 {
    Record_0049bfe4* list;
    Q* data;
    char pad_8[12];
    int count;
    bool f_18;
};
extern "C" {
Record_0049bfe4* fn_0049bfe4(Table_0049bfe4* a, u32 key) {
    if (!a->f_18) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_0049bfe4* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0049cc24 {
    u32 key;
    char pad_4[68];
};
struct Table_0049cc24 {
    char pad_0[4];
    Record_0049cc24* list;
    Q* data;
    char pad_c[28];
    int count;
    bool f_2c;
};
extern "C" {
Record_0049cc24* fn_0049cc24(Table_0049cc24* a, u32 key) {
    if (!a->f_2c) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_0049cc24* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0049cd20 {
    u32 key;
    char pad_4[8];
};
struct Table_0049cd20 {
    Record_0049cd20* list;
    char pad_4[4];
    Q* data;
    char pad_c[20];
    int count;
    char pad_24[8];
    bool f_2c;
};
extern "C" {
Record_0049cd20* fn_0049cd20(Table_0049cd20* a, u32 key) {
    if (!a->f_2c) {
        return 0;
    }
    if (!key) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int m = lo + (hi - lo + 1) / 2; Record_0049cd20* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_004ac898 {
    u32 key;
    char pad_4[16];
};
struct Table_004ac898 {
    char pad_0[56];
    Q* data;
    Record_004ac898* list;
    char pad_40[4];
    int count;
    char pad_48[51];
    bool f_7b;
};
extern "C" {
Record_004ac898* fn_004ac898(Table_004ac898* a, u32 key) {
    if (!a->f_7b) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_004ac898& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_004acabc {
    u32 key;
    char pad_4[16];
};
struct Table_004acabc {
    char pad_0[24];
    Q* data;
    Record_004acabc* list;
    char pad_20[4];
    int count;
    char pad_28[81];
    bool f_79;
};
extern "C" {
Record_004acabc* fn_004acabc(Table_004acabc* a, u32 key) {
    if (!a->f_79) {
        return 0;
    }
    if (!a->data) {
        return 0;
    }
    if (!a->list) {
        return 0;
    }
    if (!a->count) {
        return 0;
    }
    if (!fn_0037a360(a->data)) {
        return 0;
    }
    int m = 0; int lo = 0; int hi = a->count - 1; while (lo <= hi) {
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_004acabc& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}
