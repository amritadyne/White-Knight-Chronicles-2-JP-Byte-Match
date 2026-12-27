#include "wkc2.h"

extern "C" {


void* fn_001ceb38(int a0, int a1) {
    int v0;
    if ((int)((u32)(a0) & 0x1) == (int)(0)) {
        if ((int)((u32)(a0) & 0x2) == (int)(0)) {
            if ((int)((u32)(a0) & 0x4) == (int)(0)) {
                if ((int)((u32)(a0) & 0x8) == (int)(0)) {
                    if ((int)((u32)(a0) & 0x10) == (int)(0)) {
                        if ((int)((u32)(a0) & 0x20) == (int)(0)) {
                            if ((int)((u32)(a0) & 0x40) == (int)(0)) {
                                if ((int)((u32)(a0) & 0x80) != (int)(0)) {
                                    v0 = (int)(((char*)"g08"));
                                } else {
                                    v0 = (int)(a1);
                                }
                                return (void*)(v0);
                            }
                            return (void*)(((char*)"g07"));
                        }
                        return (void*)(((char*)"g06"));
                    }
                    return (void*)(((char*)"g05"));
                }
                return (void*)(((char*)"g04"));
            }
            return (void*)(((char*)"g03"));
        }
        return (void*)(((char*)"g02"));
    }
    return (void*)(((char*)"g01"));
}

}
