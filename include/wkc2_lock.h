#ifndef WKC2_LOCK_H
#define WKC2_LOCK_H
/* The recursive lock many functions inline: owner thread and depth around a
   light-weight mutex. While its trylock fails it sleeps (lv2 syscall 141,
   sys_timer_usleep). Every lock is linked into a list guarded by a lock of
   its own, so the destructor takes that one to unlink itself.
   Lock is the game's (thread id from fn_00bc3af0), HkLock Havok's
   (fn_00cb70b0; its files are built with -fno-exceptions). */
#include "wkc2.h"
extern "C" {
u64 fn_00bc3af0();
u64 fn_00cb70b0();
void fn_0105af08(void* mutex, int);
void fn_0105af28(void* mutex);
void fn_0105b1c8(void* mutex);
int fn_01057a88(void* lock);
void fn_01057a48(void* lock);
void fn_01057a68(void* lock);
int fn_0105afe8(void* mutex, const void* attr);
}
static inline void lock_sleep(u64 us) {
    register u64 a __asm__("3") = us;
    register u64 n __asm__("11") = 141;
    __asm__ volatile ("sc" : "+r"(a), "+r"(n) : : "r0", "r12", "lr", "ctr", "xer",
                      "cr0", "cr1", "cr5", "cr6", "cr7", "memory");
}
struct LockBase;
struct LockNode { int spin; LockBase* next; LockBase* prev; };
struct LockAttr { u32 protocol; u32 recursive; u8 shared; };
struct LockBase {
    int kind;
    int depth;
    u64 owner;
    char mutex[24];
    LockBase* self;
    LockNode node;
    void enter(u64 id) {
        if (owner != id) {
            fn_0105af08(mutex, 0);
            while (fn_01057a88(this)) lock_sleep(1);
            owner = id;
            depth = 1;
        } else {
            depth++;
        }
    }
    void leave() {
        if (--depth == 0) { owner = -1; fn_01057a48(this); fn_0105af28(mutex); }
    }
};
struct Lock : LockBase { void lock() { enter(fn_00bc3af0()); } void unlock() { leave(); } };
struct HkLock : LockBase { void lock() { enter(fn_00cb70b0()); } void unlock() { leave(); } };
/* a lock with its constructor and destructor; `list` is the unit's own list head */
template <class L> static inline void lock_unlink(LockNode* n, L* list) {
    if (n->next) {
        list->lock();
        n->next->node.prev = n->prev;
        if (n->prev) n->prev->node.next = n->next;
        list->unlock();
    }
}
/* A critical section with its constructor (spin count; joins the list) and
   destructor */
template <class L, L* list> struct SectionNode : LockNode {
    SectionNode(int s, LockBase* owner) {
        spin = s; next = 0; prev = 0;
        list->lock();
        prev = list->node.prev;
        if (prev) prev->node.next = owner;
        list->node.prev = owner;
        next = list;
        list->unlock();
    }
    ~SectionNode() { lock_unlink(this, list); }
};
template <class L, L* list> struct Section {
    int kind;
    int depth;
    u64 owner;
    char mutex[24];
    LockBase* self;
    SectionNode<L, list> node;
    Section(int s) : node(s, (LockBase*)this) {
        LockAttr t;
        t.recursive = 32; t.shared = 0; t.protocol = 2;
        if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = (LockBase*)this; }
    }
    ~Section() { fn_0105b1c8(mutex); }
    void lock() { ((L*)this)->lock(); }
    void unlock() { ((L*)this)->unlock(); }
};
template <class T> struct Guard {
    T* l;
    Guard(T* k) : l(k) { l->lock(); }
    ~Guard() { l->unlock(); }
};
#endif
