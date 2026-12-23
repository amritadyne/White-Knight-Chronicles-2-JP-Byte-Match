// Handles and removes every node of a list.
#include "wkc2.h"

struct work_node {
    u32 f_0;
    work_node* next;
};

extern "C" {

static u8 __attribute__((noinline)) stub_00081edc(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00082298(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void __attribute__((noinline)) stub_000822c4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static int __attribute__((noinline)) stub_00082e9c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_00084994(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct work_list_00082fec {
    char pad_0[76];
    work_node* first;
};

void fn_00082fec(work_list_00082fec* s) {
    if (stub_00081edc(s)) return;
    stub_000822c4(s);
    work_node* n = s->first;
    while (n) {
        work_node* node = n;
        n = node->next;
        stub_00082e9c(s, node);
    }
    stub_00082298(s);
}

struct work_list_00084ae0 {
    char pad_0[92];
    work_node* first;
};

void fn_00084ae0(work_list_00084ae0* s) {
    if (stub_00081edc(s)) return;
    stub_000822c4(s);
    work_node* n = s->first;
    while (n) {
        work_node* node = n;
        n = node->next;
        stub_00084994(s, node);
    }
    stub_00082298(s);
}

}
