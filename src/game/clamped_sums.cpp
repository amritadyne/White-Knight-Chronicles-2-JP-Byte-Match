// Scales a sum and keeps it within two limits.
#include "wkc2.h"

static inline float clamp(float x, float low, float high) {
    return x > high ? high : x < low ? low : x;
}

extern "C" {



struct scale_005a9cfc {
    char pad_0[116];
    float factor;
    float high;
    float low;
};

float fn_005a9cfc(scale_005a9cfc* s, float a, float b) {
    return clamp((a + b) * s->factor, s->low, s->high);
}

struct scale_005a9f98 {
    char pad_0[140];
    float factor;
    float high;
    float low;
};

float fn_005a9f98(scale_005a9f98* s, float a, float b) {
    return clamp((a + b) * s->factor, s->low, s->high);
}

}
