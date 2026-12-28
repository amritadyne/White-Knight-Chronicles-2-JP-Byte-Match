// Puts an item in its place in a sorted, counted list.
// A counted, doubly linked list whose items know the list that owns them
// (0xbd0000-0xbdf000). Written from the machine code; names are ours.
#ifndef WKC2_OLIST_H
#define WKC2_OLIST_H
#include "wkc2.h"

template <class T> struct OList;
template <class T> struct OLink { T* prev; T* next; OList<T>* owner; };
struct OItem : OLink<OItem> { u32 key; };

struct OListBase { virtual void v0(); };

struct key { u32 v; key(u32 a) : v(a) {} };
extern "C" bool fn_0007d608(const key* k);
extern "C" int fn_0007d664(const key* a, const key* b);
template <class T> struct OList : OListBase {
    T* first;
    T* last;
    u16 cnt, cap;

    void check() const { const T* i = first; while (i != 0) i = i->next; }
    void grow() { cap = 1; while (cap < cnt) cap += cap; }
    bool has(T* n) const { return n != 0 ? n->owner == this : false; }
    bool canadd(T* x) const { return x ? this != x->owner : false; }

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
        if (c == 0 || x == 0 || hasc(x) || !hasb(c)) return false;
        T* n = c->prev; x->owner = this; x->prev = n; x->next = c; if (n != 0) n->next = x;
        c->prev = x;
        if (first == c) first = x;
        cnt++; grow(); check();
        return true;
    }
    bool hasb(T* n) const { return n && this == n->owner; }
    bool hasc(T* n) const { if (n != 0 && n->owner == this) return true; return false; }
    bool hasd(T* n) const { if (n == 0 || n->owner != this) return false; return true; }
    bool canb(T* x) const { return x != 0 && this != x->owner; }
    bool after2(T* c, T* x)
    {
        if (x == 0 || c == 0 || hasc(x) || !hasb(c)) return false;
        x->owner = this; x->next = c->next; x->prev = c; if (x->next != 0) x->next->prev = x;
        c->next = x;
        if (last == c) last = x;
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
    bool bfirst(T* x) { return addfirst(x); }
    bool addfirst(T* x)
    {
        if (!canadd(x)) return false;
        if (first == 0) { last = x; x->owner = this; cnt = 1; cap = 1; }
        else before(first, x);
        first = x; if (x == 0) return true;
        check();
        return true;
    }
    int ins(T* p, T* x) { if (!canadd(x)) return 0; if (p == 0) return addfirst(x); if (!hasd(p)) return 0; return after2(p, x); }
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
struct kitem : OLink<kitem> { u32 n; char d[16]; };
typedef OList<kitem> L;
extern "C" u32 fn_00bce97c(void* p, int n);
static inline key getk(kitem* x) { return key(fn_00bce97c(&x->d, 16)); }
static inline kitem* place(const L* l, kitem* cur, const key& k)
{
    int n = l->cap;
    for (int m = n; m > 0 && cur != 0; m = n) {
        n = m >> 1;
        kitem* p = cur; for (int i = 0; p != 0 && i < n; ++i) p = p->next;
        if (p != 0) {
            int c = fn_0007d664(&k, &(const key&)key(getk(p)));
            if (c < 0) ; else cur = p;
        }
    }
    return cur;
}
static inline kitem* place2(const L* l, const key& k)
{
    kitem* cur = l->first;
    if (cur == 0) return 0;
    if (fn_0007d664(&k, &(const key&)key(getk(cur))) < 0) return 0;
    return place(l, cur, k);
}
struct D { void* v; };
static inline int insw(D* d, kitem* x)
{ L* l = (L*)d; int r = 0;
    if (x == 0) return 0; if (l->hasc(x)) return 0;
    key k = getk(x);
    if (!fn_0007d608(&k)) return 0;
    kitem* cur = l->first;
    if (cur == 0) { r = l->addfirst(x); return r; }
    if (fn_0007d664(&k, &(const key&)key(getk(cur))) < 0) { r = l->addfirst(x); return r; }
    { r = l->after2(place(l, cur, k), x); return r; }
}
extern "C" int fn_00bd3450(D* d, kitem* x) { return insw(d, x); }
