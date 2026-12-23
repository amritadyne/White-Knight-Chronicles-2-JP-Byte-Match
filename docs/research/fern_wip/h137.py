from h69 import *
T={}
H='''#include "wkc2.h"
struct Value { u32 a, b; };
struct Rec { u32 a, b, c, d; char p[16]; u16 kind; };
struct Table { char p[4]; u32 max; u32 n; Rec* list; inline Rec* add() { if (n >= max) return 0; return &list[n]; } inline Rec* cur() { return &list[n]; } inline bool full() { return n >= max; } };
extern Table* M;
extern "C" { int fn_00041b4c(Value*); static __attribute__((noinline, pure)) bool stub_00442f2c(Table* t) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(t)); return r; }
int fn_00444768(Value* a) { BODY } }
'''
A=['e->a = fn_00041b4c(a++); e->b = fn_00041b4c(a++); e->kind = fn_00041b4c(a++); e->c = fn_00041b4c(a++); e->d = fn_00041b4c(a);','e->a = fn_00041b4c(a++); e->b = fn_00041b4c(a++); e->kind = fn_00041b4c(a++); e->c = fn_00041b4c(a++); e->d = fn_00041b4c(a++);','e->a = fn_00041b4c(a); a++; e->b = fn_00041b4c(a); a++; e->kind = fn_00041b4c(a); a++; e->c = fn_00041b4c(a); a++; e->d = fn_00041b4c(a);','e->a = fn_00041b4c(&a[0]); e->b = fn_00041b4c(&a[1]); e->kind = fn_00041b4c(&a[2]); e->c = fn_00041b4c(&a[3]); e->d = fn_00041b4c(&a[4]);']
B=['Table* t = M; if (!stub_00442f2c(t)) return 0; if (t->n >= t->max) return 0; Rec* e = &t->list[t->n]; A M->n++; return 1;','Table* t = M; if (stub_00442f2c(t)) { if (t->max <= t->n) return 0; Rec* e = &t->list[t->n]; A M->n++; return 1; } return 0;','Table* t = M; if (!stub_00442f2c(t)) return 0; if (t->full()) return 0; Rec* e = t->cur(); A M->n++; return 1;','Table* t = M; bool r = false; if (stub_00442f2c(t)) { if (t->n < t->max) { Rec* e = &t->list[t->n]; A M->n++; r = true; } } return r;','Table* t = M; if (!stub_00442f2c(t) || t->full()) return 0; Rec* e = t->cur(); A M->n++; return 1;','Table* t = M; int r = 0; if (stub_00442f2c(t) && t->n < t->max) { Rec* e = &t->list[t->n]; A M->n++; r = 1; } return r;','Table* t = M; if (!stub_00442f2c(t)) return 0; if (t->n >= t->max) return 0; Rec& r = t->list[t->n]; Rec* e = &r; A M->n++; return 1;']
for (i,a),(j,b),p in itertools.product(enumerate(A),enumerate(B),(0,1)):
    x=H.replace('BODY',b.replace('A ',a+' ',1))
    if p: x=x.replace(', pure','')
    T[f'{i}{j}{p}']=x
sv(0x444768,T,5)
