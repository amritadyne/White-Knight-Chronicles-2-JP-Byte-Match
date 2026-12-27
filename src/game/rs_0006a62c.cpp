#include "wkc2.h"

struct entry { char f_0[256]; char f_100[256]; };
struct file_stat { char pad_0[36]; u32 f_24; u32 f_28; char pad_2c[20]; };
struct copier {
    char pad_0[8];
    u64 f_8, f_10, f_18, f_20;
    u32 f_28;
    entry* f_2c;
    volatile int f_30;
    int f_34;
    int f_38;
    u32 f_3c;
    void* f_40;
    u32 f_44;
    char pad_48[48];
    volatile int f_78;
};
extern "C" {
int fn_01058948(int, void*, u64, u64*);
int fn_01058988(const char*, int, int*, void*, u64);
int fn_01058ac8(int, file_stat*);
int fn_01058aa8(int, void*, u64, u64*);
int fn_01058908(int);
}
extern "C" u32 fn_0006a62c(copier* p) {
    switch (p->f_30) {
    case 0:
        p->f_78 = 0;
        p->f_30 = 1;
        return 1;
    case 1:
        if (p->f_2c[p->f_3c].f_0[0] == 0) {
            p->f_78 = 0;
            p->f_30 = 13;
            return 1;
        }
        p->f_38 = 0;
        if (fn_01058988(p->f_2c[p->f_3c].f_0, 577, (int*)&p->f_38, 0, 0) == 0) {
            p->f_30 = 2;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    case 2:
        if (p->f_38 != 0) {
            p->f_30 = 3;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    case 3:
        p->f_34 = 0;
        if (fn_01058988(p->f_2c[p->f_3c].f_100, 0, (int*)&p->f_34, 0, 0) == 0) {
            p->f_30 = 4;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    case 4: {
        if (p->f_34 == 0) {
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
        }
        p->f_20 = 0;
        p->f_18 = 0;
        p->f_10 = 0;
        file_stat st;
        if (fn_01058ac8(p->f_34, &st) == 0) p->f_10 = (u64)st.f_28 | (u64)st.f_24 << 32;
        if (p->f_10 != 0) {
            p->f_30 = 5;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    }
    case 5:
        p->f_18 = p->f_10;
        if (p->f_18 > p->f_44) p->f_18 = p->f_44;
        if (fn_01058948(p->f_34, p->f_40, p->f_18, 0) == 0) {
            p->f_30 = 6;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    case 6:
        if (p->f_34 != 0) {
            p->f_30 = 7;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    case 7:
        if (p->f_38 != 0 && fn_01058aa8(p->f_38, p->f_40, p->f_18, 0) == 0) {
            p->f_30 = 8;
            return 1;
        }
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
    case 8:
        if (p->f_38 == 0) {
        p->f_30 = 9;
        p->f_78 = 2;
        return 1;
        }
        p->f_8 += p->f_18;
        p->f_20 += p->f_18;
        p->f_10 -= p->f_18;
        if (p->f_10 != 0) {
            p->f_30 = 5;
            return 1;
        }
        p->f_30 = 9;
        return 1;
    case 9:
        if (p->f_38 != 0 && fn_01058908(p->f_38) == 0) {
            p->f_30 = 10;
            return 1;
        }
        p->f_30 = 11;
        p->f_78 = 2;
        return 1;
    case 10:
        if (p->f_38 != 0) {
            p->f_38 = 0;
            p->f_30 = 11;
            return 1;
        }
        p->f_30 = 11;
        p->f_78 = 2;
        return 1;
    case 11:
        if (p->f_34 != 0 && fn_01058908(p->f_34) == 0) {
            p->f_30 = 12;
            return 1;
        }
        p->f_30 = 13;
        p->f_78 = 2;
        return 1;
    case 12:
        if (p->f_34 != 0) {
            p->f_34 = 0;
            p->f_30 = 13;
            return 1;
        }
        p->f_30 = 13;
        p->f_78 = 2;
        return 1;
    case 13:
        if (p->f_78 != 0) return p->f_78;
        p->f_3c++;
        if (p->f_3c < p->f_28) {
            p->f_30 = 0;
            return 1;
        }
        p->f_30 = 14;
        return 1;
    case 14:
        return 0;
    }
    return 1;
}
