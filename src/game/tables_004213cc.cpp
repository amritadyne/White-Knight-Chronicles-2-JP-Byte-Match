// Tables sorted by a 32-bit key: each function checks that its table is loaded
// and finds one record by binary search. Written by a generator from the
// offsets and record sizes in the original; the halving (>> 1 or / 2) and the
// type of the first flag differ between units.
#include "wkc2.h"

struct Q;
extern "C" bool fn_0037a360(Q*);

struct Record_004213cc {
    u32 key;
    char pad_4[40];
};
struct Table_004213cc {
    char pad_0[8];
    Q* data;
    Record_004213cc* list;
    char pad_10[4];
    int count;
};
extern "C" {
Record_004213cc* fn_004213cc(Table_004213cc* a, u32 key) {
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
        int m = lo + (hi - lo + 1) / 2; Record_004213cc* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_00435474 {
    u32 key;
    char pad_4[8];
};
struct Table_00435474 {
    char pad_0[20];
    Q* data;
    char pad_18[4];
    int count;
    Record_00435474* list;
    char pad_24[1];
    bool f_25;
};
extern "C" {
Record_00435474* fn_00435474(Table_00435474* a, u32 key) {
    if (!a->f_25) {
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
        int m = lo + (hi - lo + 1) / 2; Record_00435474* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_00438f0c {
    u32 key;
    char pad_4[8];
};
struct Table_00438f0c {
    char pad_0[60];
    Q* data;
    Record_00438f0c* list;
    char pad_44[4];
    int count;
    char pad_4c[27];
    bool f_67;
};
extern "C" {
Record_00438f0c* fn_00438f0c(Table_00438f0c* a, u32 key) {
    if (!a->f_67) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00438f0c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0043901c {
    u32 key;
    char pad_4[40];
};
struct Table_0043901c {
    char pad_0[44];
    Q* data;
    Record_0043901c* list;
    char pad_34[4];
    int count;
    char pad_3c[42];
    bool f_66;
};
extern "C" {
Record_0043901c* fn_0043901c(Table_0043901c* a, u32 key) {
    if (!a->f_66) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0043901c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0043911c {
    char pad_0[12];
    u32 key;
    char pad_10[88];
};
struct Table_0043911c {
    char pad_0[28];
    Q* data;
    Record_0043911c* list;
    char pad_24[4];
    int count;
    char pad_2c[57];
    bool f_65;
};
extern "C" {
Record_0043911c* fn_0043911c(Table_0043911c* a, u32 key) {
    if (!key) {
        return 0;
    }
    if (!a->f_65) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0043911c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00439224 {
    char pad_0[12];
    u32 key;
};
struct Table_00439224 {
    char pad_0[12];
    Q* data;
    Record_00439224* list;
    char pad_14[4];
    int count;
    char pad_1c[72];
    bool f_64;
};
extern "C" {
Record_00439224* fn_00439224(Table_00439224* a, u32 key) {
    if (!a->f_64) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00439224& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0044a264 {
    u32 key;
    char pad_4[8];
};
struct Table_0044a264 {
    char pad_0[60];
    Q* data;
    char pad_40[4];
    int count;
    Record_0044a264* list;
    char pad_4c[1281];
    bool f_54d;
};
extern "C" {
Record_0044a264* fn_0044a264(Table_0044a264* a, u32 key) {
    if (!a->f_54d) {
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
        int m = lo + (hi - lo + 1) / 2; Record_0044a264* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0044a380 {
    u32 key;
    char pad_4[8];
};
struct Table_0044a380 {
    char pad_0[44];
    Q* data;
    char pad_30[4];
    int count;
    Record_0044a380* list;
    char pad_3c[1297];
    bool f_54d;
};
extern "C" {
Record_0044a380* fn_0044a380(Table_0044a380* a, u32 key) {
    if (!a->f_54d) {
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
        int m = lo + (hi - lo + 1) / 2; Record_0044a380* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0044a72c {
    u32 key;
    char pad_4[76];
};
struct Table_0044a72c {
    char pad_0[28];
    Q* data;
    char pad_20[4];
    int count;
    Record_0044a72c* list;
    char pad_2c[1312];
    bool f_54c;
};
extern "C" {
Record_0044a72c* fn_0044a72c(Table_0044a72c* a, u32 key) {
    if (!a->f_54c) {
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
        int m = lo + (hi - lo + 1) / 2; Record_0044a72c* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0044a828 {
    u32 key;
    char pad_4[76];
};
struct Table_0044a828 {
    char pad_0[12];
    Q* data;
    char pad_10[4];
    int count;
    Record_0044a828* list;
    char pad_1c[1328];
    bool f_54c;
};
extern "C" {
Record_0044a828* fn_0044a828(Table_0044a828* a, u32 key) {
    if (!a->f_54c) {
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
        int m = lo + (hi - lo + 1) / 2; Record_0044a828* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_00466ecc {
    char pad_0[4];
    u32 key;
    char pad_8[84];
};
struct Table_00466ecc {
    char pad_0[240];
    Q* data;
    Record_00466ecc* list;
    char pad_f8[4];
    int count;
    char pad_100[22];
    bool f_116;
};
extern "C" {
Record_00466ecc* fn_00466ecc(Table_00466ecc* a, u32 key) {
    if (!a->f_116) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00466ecc& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0046710c {
    char pad_0[4];
    u32 key;
    char pad_8[80];
};
struct Table_0046710c {
    char pad_0[224];
    Q* data;
    Record_0046710c* list;
    char pad_e8[4];
    int count;
    char pad_f0[37];
    bool f_115;
};
extern "C" {
Record_0046710c* fn_0046710c(Table_0046710c* a, u32 key) {
    if (!a->f_115) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0046710c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047dec4 {
    u32 key;
    char pad_4[8];
};
struct Table_0047dec4 {
    char pad_0[384];
    Q* data;
    char pad_184[24];
    Record_0047dec4* list;
    char pad_1a0[4];
    int count;
};
extern "C" {
Record_0047dec4* fn_0047dec4(Table_0047dec4* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047dec4& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047e0d4 {
    u32 key;
    char pad_4[8];
};
struct Table_0047e0d4 {
    char pad_0[384];
    Q* data;
    Record_0047e0d4* list;
    char pad_188[4];
    int count;
};
extern "C" {
Record_0047e0d4* fn_0047e0d4(Table_0047e0d4* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047e0d4& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047e1d8 {
    u32 key;
    char pad_4[8];
};
struct Table_0047e1d8 {
    char pad_0[344];
    Q* data;
    char pad_15c[24];
    Record_0047e1d8* list;
    char pad_178[4];
    int count;
};
extern "C" {
Record_0047e1d8* fn_0047e1d8(Table_0047e1d8* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047e1d8& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047e3e8 {
    u32 key;
    char pad_4[8];
};
struct Table_0047e3e8 {
    char pad_0[344];
    Q* data;
    Record_0047e3e8* list;
    char pad_160[4];
    int count;
};
extern "C" {
Record_0047e3e8* fn_0047e3e8(Table_0047e3e8* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047e3e8& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047e99c {
    char pad_0[4];
    u32 key;
    char pad_8[12];
};
struct Table_0047e99c {
    char pad_0[284];
    Q* data;
    char pad_120[4];
    int count;
    Record_0047e99c* list;
};
extern "C" {
Record_0047e99c* fn_0047e99c(Table_0047e99c* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047e99c& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047eaa0 {
    u32 key;
    char pad_4[8];
};
struct Table_0047eaa0 {
    char pad_0[268];
    Q* data;
    char pad_110[4];
    int count;
    Record_0047eaa0* list;
};
extern "C" {
Record_0047eaa0* fn_0047eaa0(Table_0047eaa0* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047eaa0& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047eba4 {
    u32 key;
    char pad_4[12];
};
struct Table_0047eba4 {
    char pad_0[252];
    Q* data;
    char pad_100[4];
    int count;
    Record_0047eba4* list;
};
extern "C" {
Record_0047eba4* fn_0047eba4(Table_0047eba4* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047eba4& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047edb0 {
    char pad_0[4];
    u32 key;
    char pad_8[120];
};
struct Table_0047edb0 {
    char pad_0[232];
    Q* data;
    char pad_ec[4];
    int count;
    Record_0047edb0* list;
};
extern "C" {
Record_0047edb0* fn_0047edb0(Table_0047edb0* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047edb0& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047efa0 {
    char pad_0[4];
    u32 key;
    char pad_8[8];
};
struct Table_0047efa0 {
    char pad_0[216];
    Q* data;
    char pad_dc[4];
    int count;
    Record_0047efa0* list;
};
extern "C" {
Record_0047efa0* fn_0047efa0(Table_0047efa0* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047efa0& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_0047f950 {
    u32 key;
    char pad_4[24];
};
struct Table_0047f950 {
    char pad_0[128];
    Q* data;
    char pad_84[12];
    int count;
    Record_0047f950* list;
    char pad_98[288];
    bool f_1b8;
};
extern "C" {
Record_0047f950* fn_0047f950(Table_0047f950* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_0047f950& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00481214 {
    char pad_0[4];
    u32 key;
    char pad_8[12];
};
struct Table_00481214 {
    char pad_0[76];
    Q* data;
    char pad_50[4];
    int count;
    Record_00481214* list;
};
extern "C" {
Record_00481214* fn_00481214(Table_00481214* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00481214& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00481734 {
    char pad_0[4];
    u32 key;
    char pad_8[88];
};
struct Table_00481734 {
    char pad_0[20];
    Q* data;
    char pad_18[4];
    int count;
    Record_00481734* list;
};
extern "C" {
Record_00481734* fn_00481734(Table_00481734* a, u32 key) {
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
        int d = (hi - lo + 1) >> 1; m = lo + d; Record_00481734& e = a->list[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;
}
}

struct Record_00490dd4 {
    char pad_0[12];
    u32 key;
    char pad_10[4];
};
struct Table_00490dd4 {
    char pad_0[100];
    Q* data;
    char pad_68[4];
    int count;
    Record_00490dd4* list;
    char pad_74[5];
    bool f_79;
};
extern "C" {
Record_00490dd4* fn_00490dd4(Table_00490dd4* a, u32 key) {
    if (!a->f_79) {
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
        int m = lo + (hi - lo + 1) / 2; Record_00490dd4* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_004910e4 {
    char pad_0[4];
    u32 key;
    char pad_8[32];
};
struct Table_004910e4 {
    char pad_0[56];
    Q* data;
    char pad_3c[4];
    int count;
    Record_004910e4* list;
    char pad_48[47];
    bool f_77;
};
extern "C" {
Record_004910e4* fn_004910e4(Table_004910e4* a, u32 key) {
    if (!a->f_77) {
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
        int m = lo + (hi - lo + 1) / 2; Record_004910e4* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_004911e0 {
    char pad_0[8];
    u32 key;
    char pad_c[4];
};
struct Table_004911e0 {
    char pad_0[40];
    Q* data;
    char pad_2c[4];
    int count;
    Record_004911e0* list;
    char pad_38[62];
    bool f_76;
};
extern "C" {
Record_004911e0* fn_004911e0(Table_004911e0* a, u32 key) {
    if (!a->f_76) {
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
        int m = lo + (hi - lo + 1) / 2; Record_004911e0* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0049135c {
    char pad_0[4];
    u32 key;
    char pad_8[12];
};
struct Table_0049135c {
    char pad_0[24];
    Q* data;
    char pad_1c[4];
    int count;
    Record_0049135c* list;
    char pad_28[77];
    bool f_75;
};
extern "C" {
Record_0049135c* fn_0049135c(Table_0049135c* a, u32 key) {
    if (!a->f_75) {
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
        int m = lo + (hi - lo + 1) / 2; Record_0049135c* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_0049156c {
    char pad_0[4];
    u32 key;
    char pad_8[52];
};
struct Table_0049156c {
    char pad_0[8];
    Q* data;
    char pad_c[4];
    int count;
    Record_0049156c* list;
    char pad_18[92];
    bool f_74;
};
extern "C" {
Record_0049156c* fn_0049156c(Table_0049156c* a, u32 key) {
    if (!a->f_74) {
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
        int m = lo + (hi - lo + 1) / 2; Record_0049156c* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_004a6b94 {
    u32 key;
    char pad_4[8];
};
struct Table_004a6b94 {
    Q* data;
    char pad_4[4];
    int count;
    Record_004a6b94* list;
};
extern "C" {
Record_004a6b94* fn_004a6b94(Table_004a6b94* a, u32 key) {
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
        int m = lo + (hi - lo + 1) / 2; Record_004a6b94* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}

struct Record_004b34f8 {
    u32 key;
    char pad_4[32];
};
struct Table_004b34f8 {
    char pad_0[8];
    Q* data;
    char pad_c[4];
    int count;
    Record_004b34f8* list;
    char pad_18[36];
    bool f_3c;
};
extern "C" {
Record_004b34f8* fn_004b34f8(Table_004b34f8* a, u32 key) {
    if (!a->f_3c) {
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
        int m = lo + (hi - lo + 1) / 2; Record_004b34f8* e = &a->list[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;
}
}
