// Destructor of an object with three counted lists and a stack member.
// A counted, doubly linked list whose items know the list that owns them
// (0xbd0000-0xbdf000). Written from the machine code; names are ours.
#ifndef WKC2_OLIST_H
#define WKC2_OLIST_H
#include "wkc2.h"

template <class T> struct OList;
template <class T> struct OLink { T* prev; T* next; OList<T>* owner; };
struct OItem : OLink<OItem> { u32 key; };

struct OListBase { virtual void v0(); };

template <class T> struct OList : OListBase {
    T* first;
    T* last;
    u16 cnt, cap;

    void check() { for (T* i = first; i != 0; i = i->next) ; }
    void grow() { cap = 1; while (cap < cnt) cap += cap; }
    bool has(T* n) const { return n != 0 ? n->owner == this : false; }
    bool canadd(T* x) const { return x != 0 && this != x->owner; }

    bool after(T* c, T* x)
    {
        if (x == 0 || c == 0 || has(x) || !has(c)) return false;
        x->prev = c; x->next = c->next; x->owner = this;
        if (x->next != 0) x->next->prev = x;
        c->next = x;
        if (last == c) last = x;
        cnt++; grow(); check();
        return true;
    }
    bool before(T* c, T* x)
    {
        if (x == 0 || c == 0 || has(x) || !has(c)) return false;
        x->prev = c->prev; x->next = c; x->owner = this;
        if (x->prev != 0) x->prev->next = x;
        c->prev = x;
        if (first == c) first = x;
        cnt++; grow(); check();
        return true;
    }
    int add(T* x)
    {
        if (!canadd(x)) return 0;
        if (last == 0) { first = x; x->owner = this; cnt = 1; cap = 1; }
        else after(last, x);
        last = x;
        check();
        return 1;
    }
    int addfirst(T* x)
    {
        if (!canadd(x)) return 0;
        if (first == 0) { last = x; x->owner = this; cnt = 1; cap = 1; }
        else before(first, x);
        first = x;
        check();
        return 1;
    }
    void remove(T* n)
    {
        if (!has(n)) return;
        if (first == n) first = n->next;
        if (last == n) last = n->prev;
        if (n->prev != 0) n->prev->next = n->next;
        if (n->next != 0) n->next->prev = n->prev;
        n->prev = 0; n->next = 0; n->owner = 0; n->key = 0;
        cnt--; grow(); check();
    }
    void clear()
    {
        T* n = first;
        while (n != 0) { T* nx = n->next; remove(n); n = nx; }
        first = 0; last = 0; cnt = 0; cap = 0;
    }
};
#endif
typedef OList<OItem> L; typedef OItem I;
extern "C" void fn_000845a8(void*);
extern "C" void fn_000886a8(void*);
struct E0 { ~E0() { } };
struct Mb : E0 { char b[56]; ~Mb() { fn_000886a8(this); } };
template <int N> struct It : OLink<It<N> > { u32 key; };
extern void* g_0137bbe8[]; extern void* g_0137bc08[]; extern void* g_0137bbe0[]; extern void* g_0137bc28[]; extern void* g_0137bbd8[]; extern void* g_0137bc18[];
struct A0 : OList<It<0> > { virtual void a0(); virtual ~A0() { this->clear(); } };
struct K0_0 : A0 { };
struct K0_1 : K0_0 { };
struct Q0 : K0_1 { virtual void b0(); virtual ~Q0() { } };
typedef Q0 B0;
struct A1 : OList<It<1> > { virtual void a0(); virtual ~A1() { this->clear(); } };
struct K1_0 : A1 { };
struct Q1 : K1_0 { virtual void b0(); virtual ~Q1() { } };
typedef Q1 B1;
struct A2 : OList<It<2> > { virtual void a0(); virtual ~A2() { this->clear(); } };
struct K2_0 : A2 { };
struct Q2 : K2_0 { virtual void b0(); virtual ~Q2() { } };
typedef Q2 B2;
struct X { B0 a; Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };
extern "C" void fn_00bd12d0(X* x) { x->~X(); }
