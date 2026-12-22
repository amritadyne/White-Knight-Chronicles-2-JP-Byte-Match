// How many entries wait in a ring of messages.
#include "wkc2.h"

template <int N, int SIZE> struct message_ring {
    char entries[N][SIZE];
    int first, last;                    // -1: empty

    int size() const {
        if (first < 0 && last < 0) return 0;
        int n = last - first;
        if (n < 0) n += N;
        return n + 1;
    }
};

template <int AT, int N, int SIZE> struct ring_owner {
    struct body { char pad_0[AT]; message_ring<N, SIZE> ring; }* p;
};

extern "C" {

void* fn_00571440(ring_owner<20936, 32, 8>* a0) {
    return (void*)a0->p->ring.size();
}

void* fn_00571560(ring_owner<21200, 40, 28>* a0) {
    return (void*)a0->p->ring.size();
}

void* fn_00575d10(ring_owner<27088, 32, 8>* a0) {
    return (void*)a0->p->ring.size();
}

void* fn_00575e90(ring_owner<26840, 20, 12>* a0) {
    return (void*)a0->p->ring.size();
}

void* fn_0057613c(ring_owner<364, 64, 16>* a0) {
    return (void*)a0->p->ring.size();
}

}
