// Adds an item to the sorted, counted list unless its key is already there.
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

    T* nth(T* c, int n) { for (; n > 0 && c != 0; --n) c = c->next; return c; }
    T* nth2(T* c, int n) { while (n > 0) { c = c->next; if (c == 0) return 0; --n; } return c; }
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

struct key { u32 v; key(u32 a) : v(a) {} };
struct kitem : OLink<kitem> { char pad[36]; u32 k; };
typedef OList<kitem> L;
extern "C" bool fn_0007d608(const key* k);
extern "C" int fn_0007d664(const key* a, const key* b);
extern "C" bool fn_00bd2178(L* l, kitem* x);
static inline int cmpk(const key& k, u32 v) { key t(v); return fn_0007d664(&k, &t); }
static inline int cmpk2(const key& k, const key& t) { return fn_0007d664(&k, &t); }
static inline int cmpk3(const key& k, const kitem* p) { key t(p->k); return fn_0007d664(&k, &t); }
static inline kitem* find(const L* l, const key& k)
{
    kitem* r = 0;
    if (fn_0007d608(&k)) {
        kitem* cur = l->first; if (cur == 0) return 0; int n = l->cap;
        for (int m = n; m > 0 && cur != 0; m = n) {
            n = m >> 1;
            kitem* p = cur; for (int i = 0; p != 0 && i < n; ++i) p = p->next;
            if (p != 0) {
                int c = fn_0007d664(&k, &(const key&)key(p->k));
                if (c == 0) r = p; else if (c > 0) cur = p;
            }
        }
    }
    return r;
}
static inline kitem* findv(L* l, u32 v) { key k(v); return find(l, k); }
static inline kitem* findr(L* l, const u32& v) { key k(v); return find(l, k); }
static inline kitem* findi(L* l, const kitem* x) { key k(x->k); return find(l, k); }
extern "C" int fn_00bd2524(L* l, kitem* x)
{
    if (x == 0) return 0;
    key k = x->k;
    if (find(l, k) == 0) return fn_00bd2178(l, x); return 0;
}
