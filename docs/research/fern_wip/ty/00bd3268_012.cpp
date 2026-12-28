// flags: -O2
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
    bool canadd(T* x) const { return x != 0 && !hasc(x); }

    bool after(T* c, T* x)
    {
        if (x == 0 || c == 0 || has(x) || !has(c)) return false;
        x->prev = c; x->owner = this; x->next = c->next;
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
    bool hasb(T* n) const { if (n != 0 && n->owner == this) return true; return false; }
    bool hasc(T* n) const { if (n == 0 || n->owner != this) return false; return true; }
    bool hasd(T* n) const { if (n == 0) return false; if (n->owner != this) return false; return true; }
    bool canb(T* x) const { return x != 0 && this != x->owner; }
    bool before2(T* c, T* x)
    {
        if (c == 0 || c->owner != this) return false;
        x->prev = c->prev; x->next = c; x->owner = this;//2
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
        else if (!after(last, x)) ;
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
struct D { void* v; };
extern "C" bool fn_00bd3268(D* d, I* p, I* x) { L* l = (L*)d; if (!l->canadd(x)) return 0; if (p == 0) return l->add(x); if (l->hasd(p)) { l->before2(p, x); return 1; } return 0; }
