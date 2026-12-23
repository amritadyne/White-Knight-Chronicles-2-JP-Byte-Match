// Runs a command block's callback on the value it holds.
#include "wkc2.h"

struct callbacks {
    char pad_0[56];
    int (*run)(void*, void*, int, int, int, void*);
};

struct call_info {
    u32 f_0;
    u32 f_4;
    u32 f_8[11];
    u32 value;
    u32 f_38[7];
};

extern "C" {

extern callbacks g_callbacks;
void* fn_00bc80a0(void*, int, int);
int fn_00a59fdc(void*, void*, void*, void*, int);


struct call_values_00a6b54c {
    char pad_0[136];
    u32 value;
};

int fn_00a6b54c(void* a, int b, int c, void* d) {
    call_info info;
    void* x;
    call_values_00a6b54c* values;
    fn_00bc80a0(&info, 0, sizeof(info));
    fn_00a59fdc(a, &info.f_4, &x, &values, 1);
    info.value = values->value;
    g_callbacks.run(a, d, 0, 0, 1, &info);
    return 32;
}

struct call_values_00a6b89c {
    char pad_0[132];
    u32 value;
};

int fn_00a6b89c(void* a, int b, int c, void* d) {
    call_info info;
    void* x;
    call_values_00a6b89c* values;
    fn_00bc80a0(&info, 0, sizeof(info));
    fn_00a59fdc(a, &info.f_4, &x, &values, 1);
    info.value = values->value;
    g_callbacks.run(a, d, 0, 0, 1, &info);
    return 8;
}

struct call_values_00a6b958 {
    char pad_0[128];
    u32 value;
};

int fn_00a6b958(void* a, int b, int c, void* d) {
    call_info info;
    void* x;
    call_values_00a6b958* values;
    fn_00bc80a0(&info, 0, sizeof(info));
    fn_00a59fdc(a, &info.f_4, &x, &values, 1);
    info.value = values->value;
    g_callbacks.run(a, d, 0, 0, 1, &info);
    return 64;
}

struct call_values_00a6ba14 {
    char pad_0[140];
    u32 value;
};

int fn_00a6ba14(void* a, int b, int c, void* d) {
    call_info info;
    void* x;
    call_values_00a6ba14* values;
    fn_00bc80a0(&info, 0, sizeof(info));
    fn_00a59fdc(a, &info.f_4, &x, &values, 1);
    info.value = values->value;
    g_callbacks.run(a, d, 0, 0, 1, &info);
    return 64;
}

struct call_values_00a6bad0 {
    char pad_0[124];
    u32 value;
};

int fn_00a6bad0(void* a, int b, int c, void* d) {
    call_info info;
    void* x;
    call_values_00a6bad0* values;
    fn_00bc80a0(&info, 0, sizeof(info));
    fn_00a59fdc(a, &info.f_4, &x, &values, 1);
    info.value = values->value;
    g_callbacks.run(a, d, 0, 0, 1, &info);
    return 40;
}

struct call_values_00a6bb8c {
    char pad_0[120];
    u32 value;
};

int fn_00a6bb8c(void* a, int b, int c, void* d) {
    call_info info;
    void* x;
    call_values_00a6bb8c* values;
    fn_00bc80a0(&info, 0, sizeof(info));
    fn_00a59fdc(a, &info.f_4, &x, &values, 1);
    info.value = values->value;
    g_callbacks.run(a, d, 0, 0, 1, &info);
    return 52;
}

}
