// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_00275598(void) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_0027564c_a0 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
    u8 f_10;
    u8 f_11;
    u8 f_12;
    u8 f_13;
    u8 f_14;
};
struct unk_0027564c_a1 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
    u8 f_10;
    u8 f_11;
    u8 f_12;
    u8 f_13;
    u8 f_14;
};
int fn_0027564c(unk_0027564c_a0* a0, unk_0027564c_a1* a1) {
    int t0;
    int t1;
    int t2;
    int t3;
    int t4;
    int t5;
    int t6;
    int t7;
    int t8;
    int t9;
    int t10;
    int t11;
    int t12;
    int t13;
    int t14;
    int t15;
    int t16;
    u32 v0;
    u32 v1;
    u32 v2;
    u32 v3;
    u32 v4;
    u32 v5;
    u32 v6;
    u32 v7;
    u32 v8;
    u32 v9;
    u32 v10;
    u32 v11;
    u32 v12;
    u32 v13;
    u32 v14;
    u32 v15;
    u32 v16;
    u32 v17;
    u32 v18;
    u32 v19;
    u32 v20;
    u32 v21;
    u32 v22;
    u32 v23;
    u32 v24;
    u32 v25;
    u32 v26;
    u32 v27;
    u32 v28;
    u32 v29;
    u32 v30;
    u32 v31;
    u32 v33;
    u32 v34;
    if ((int)(a0->f_c) != (int)(0)) {
        if ((int)(a1->f_c) != (int)(a0->f_c)) {
            return (int)(0);
        }
    } else {
        if ((int)(a0->f_10) == (int)(0)) {
        } else {
            if ((int)(a1->f_10) == (int)(a0->f_10)) {
                if ((int)(a0->f_14) != (int)(0)) {
                    if ((int)(a0->f_14) == (int)(a1->f_14)) {
                        if ((int)(a0->f_11) != (int)(0)) {
                            if ((int)(a1->f_11) == (int)(a0->f_11)) {
                                if ((int)(a0->f_12) != (int)(0)) {
                                    if ((int)((u32)(a0->f_12) & (u32)(a1->f_12)) == (int)(a0->f_12)) {
                                        if ((int)(a0->f_13) != (int)(0)) {
                                            if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                                if ((int)(a0->f_8) != (int)(0)) {
                                                    if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                        return (int)(0);
                                                    } else {
                                                        v0 = (u32)(a1->f_8);
                                                        v1 = (u32)(a0->f_8);
                                                        t0 = stub_00275598();
                                                        if ((int)((u32)(v1) & (u32)(t0)) == (int)(0)) {
                                                            return (int)(1);
                                                        } else {
                                                            return (int)((int)((u32)(-__builtin_abs((int)((u32)(v0) & (u32)((u32)(v1) & (u32)(t0))))) >> 31));
                                                        }
                                                    }
                                                } else {
                                                    return (int)(1);
                                                }
                                            } else {
                                                return (int)(0);
                                            }
                                        } else {
                                            if ((int)(a0->f_8) != (int)(0)) {
                                                if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                    return (int)(0);
                                                } else {
                                                    v2 = (u32)(a1->f_8);
                                                    v3 = (u32)(a0->f_8);
                                                    t1 = stub_00275598();
                                                    if ((int)((u32)(v3) & (u32)(t1)) == (int)(0)) {
                                                        return (int)(1);
                                                    } else {
                                                        return (int)((int)((u32)(-__builtin_abs((int)((u32)(v2) & (u32)((u32)(v3) & (u32)(t1))))) >> 31));
                                                    }
                                                }
                                            } else {
                                                return (int)(1);
                                            }
                                        }
                                    } else {
                                        return (int)(0);
                                    }
                                } else {
                                    if ((int)(a0->f_13) != (int)(0)) {
                                        if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                            if ((int)(a0->f_8) != (int)(0)) {
                                                if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                    return (int)(0);
                                                } else {
                                                    v4 = (u32)(a1->f_8);
                                                    v5 = (u32)(a0->f_8);
                                                    t2 = stub_00275598();
                                                    if ((int)((u32)(v5) & (u32)(t2)) == (int)(0)) {
                                                        return (int)(1);
                                                    } else {
                                                        return (int)((int)((u32)(-__builtin_abs((int)((u32)(v4) & (u32)((u32)(v5) & (u32)(t2))))) >> 31));
                                                    }
                                                }
                                            } else {
                                                return (int)(1);
                                            }
                                        } else {
                                            return (int)(0);
                                        }
                                    } else {
                                        if ((int)(a0->f_8) != (int)(0)) {
                                            if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                return (int)(0);
                                            } else {
                                                v6 = (u32)(a1->f_8);
                                                v7 = (u32)(a0->f_8);
                                                t3 = stub_00275598();
                                                if ((int)((u32)(v7) & (u32)(t3)) == (int)(0)) {
                                                    return (int)(1);
                                                } else {
                                                    return (int)((int)((u32)(-__builtin_abs((int)((u32)(v6) & (u32)((u32)(v7) & (u32)(t3))))) >> 31));
                                                }
                                            }
                                        } else {
                                            return (int)(1);
                                        }
                                    }
                                }
                            } else {
                                return (int)(0);
                            }
                        } else {
                            if ((int)(a0->f_12) != (int)(0)) {
                                if ((int)((u32)(a0->f_12) & (u32)(a1->f_12)) == (int)(a0->f_12)) {
                                    if ((int)(a0->f_13) != (int)(0)) {
                                        if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                            if ((int)(a0->f_8) != (int)(0)) {
                                                if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                    return (int)(0);
                                                } else {
                                                    v8 = (u32)(a1->f_8);
                                                    v9 = (u32)(a0->f_8);
                                                    t4 = stub_00275598();
                                                    if ((int)((u32)(v9) & (u32)(t4)) == (int)(0)) {
                                                        return (int)(1);
                                                    } else {
                                                        return (int)((int)((u32)(-__builtin_abs((int)((u32)(v8) & (u32)((u32)(v9) & (u32)(t4))))) >> 31));
                                                    }
                                                }
                                            } else {
                                                return (int)(1);
                                            }
                                        } else {
                                            return (int)(0);
                                        }
                                    } else {
                                        if ((int)(a0->f_8) != (int)(0)) {
                                            if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                return (int)(0);
                                            } else {
                                                v10 = (u32)(a1->f_8);
                                                v11 = (u32)(a0->f_8);
                                                t5 = stub_00275598();
                                                if ((int)((u32)(v11) & (u32)(t5)) == (int)(0)) {
                                                    return (int)(1);
                                                } else {
                                                    return (int)((int)((u32)(-__builtin_abs((int)((u32)(v10) & (u32)((u32)(v11) & (u32)(t5))))) >> 31));
                                                }
                                            }
                                        } else {
                                            return (int)(1);
                                        }
                                    }
                                } else {
                                    return (int)(0);
                                }
                            } else {
                                if ((int)(a0->f_13) != (int)(0)) {
                                    if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                        if ((int)(a0->f_8) != (int)(0)) {
                                            if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                return (int)(0);
                                            } else {
                                                v12 = (u32)(a1->f_8);
                                                v13 = (u32)(a0->f_8);
                                                t6 = stub_00275598();
                                                if ((int)((u32)(v13) & (u32)(t6)) == (int)(0)) {
                                                    return (int)(1);
                                                } else {
                                                    return (int)((int)((u32)(-__builtin_abs((int)((u32)(v12) & (u32)((u32)(v13) & (u32)(t6))))) >> 31));
                                                }
                                            }
                                        } else {
                                            return (int)(1);
                                        }
                                    } else {
                                        return (int)(0);
                                    }
                                } else {
                                    if ((int)(a0->f_8) != (int)(0)) {
                                        if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                            return (int)(0);
                                        } else {
                                            v14 = (u32)(a1->f_8);
                                            v15 = (u32)(a0->f_8);
                                            t7 = stub_00275598();
                                            if ((int)((u32)(v15) & (u32)(t7)) == (int)(0)) {
                                                return (int)(1);
                                            } else {
                                                return (int)((int)((u32)(-__builtin_abs((int)((u32)(v14) & (u32)((u32)(v15) & (u32)(t7))))) >> 31));
                                            }
                                        }
                                    } else {
                                        return (int)(1);
                                    }
                                }
                            }
                        }
                    } else {
                        return (int)(0);
                    }
                } else {
                    if ((int)(a0->f_11) != (int)(0)) {
                        if ((int)(a1->f_11) == (int)(a0->f_11)) {
                            if ((int)(a0->f_12) != (int)(0)) {
                                if ((int)((u32)(a0->f_12) & (u32)(a1->f_12)) == (int)(a0->f_12)) {
                                    if ((int)(a0->f_13) != (int)(0)) {
                                        if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                            if ((int)(a0->f_8) != (int)(0)) {
                                                if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                    return (int)(0);
                                                } else {
                                                    v16 = (u32)(a1->f_8);
                                                    v17 = (u32)(a0->f_8);
                                                    t8 = stub_00275598();
                                                    if ((int)((u32)(v17) & (u32)(t8)) == (int)(0)) {
                                                        return (int)(1);
                                                    } else {
                                                        return (int)((int)((u32)(-__builtin_abs((int)((u32)(v16) & (u32)((u32)(v17) & (u32)(t8))))) >> 31));
                                                    }
                                                }
                                            } else {
                                                return (int)(1);
                                            }
                                        } else {
                                            return (int)(0);
                                        }
                                    } else {
                                        if ((int)(a0->f_8) != (int)(0)) {
                                            if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                return (int)(0);
                                            } else {
                                                v18 = (u32)(a1->f_8);
                                                v19 = (u32)(a0->f_8);
                                                t9 = stub_00275598();
                                                if ((int)((u32)(v19) & (u32)(t9)) == (int)(0)) {
                                                    return (int)(1);
                                                } else {
                                                    return (int)((int)((u32)(-__builtin_abs((int)((u32)(v18) & (u32)((u32)(v19) & (u32)(t9))))) >> 31));
                                                }
                                            }
                                        } else {
                                            return (int)(1);
                                        }
                                    }
                                } else {
                                    return (int)(0);
                                }
                            } else {
                                if ((int)(a0->f_13) != (int)(0)) {
                                    if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                        if ((int)(a0->f_8) != (int)(0)) {
                                            if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                return (int)(0);
                                            } else {
                                                v20 = (u32)(a1->f_8);
                                                v21 = (u32)(a0->f_8);
                                                t10 = stub_00275598();
                                                if ((int)((u32)(v21) & (u32)(t10)) == (int)(0)) {
                                                    return (int)(1);
                                                } else {
                                                    return (int)((int)((u32)(-__builtin_abs((int)((u32)(v20) & (u32)((u32)(v21) & (u32)(t10))))) >> 31));
                                                }
                                            }
                                        } else {
                                            return (int)(1);
                                        }
                                    } else {
                                        return (int)(0);
                                    }
                                } else {
                                    if ((int)(a0->f_8) != (int)(0)) {
                                        if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                            return (int)(0);
                                        } else {
                                            v22 = (u32)(a1->f_8);
                                            v23 = (u32)(a0->f_8);
                                            t11 = stub_00275598();
                                            if ((int)((u32)(v23) & (u32)(t11)) == (int)(0)) {
                                                return (int)(1);
                                            } else {
                                                return (int)((int)((u32)(-__builtin_abs((int)((u32)(v22) & (u32)((u32)(v23) & (u32)(t11))))) >> 31));
                                            }
                                        }
                                    } else {
                                        return (int)(1);
                                    }
                                }
                            }
                        } else {
                            return (int)(0);
                        }
                    } else {
                        if ((int)(a0->f_12) != (int)(0)) {
                            if ((int)((u32)(a0->f_12) & (u32)(a1->f_12)) == (int)(a0->f_12)) {
                                if ((int)(a0->f_13) != (int)(0)) {
                                    if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                        if ((int)(a0->f_8) != (int)(0)) {
                                            if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                                return (int)(0);
                                            } else {
                                                v24 = (u32)(a1->f_8);
                                                v25 = (u32)(a0->f_8);
                                                t12 = stub_00275598();
                                                if ((int)((u32)(v25) & (u32)(t12)) == (int)(0)) {
                                                    return (int)(1);
                                                } else {
                                                    return (int)((int)((u32)(-__builtin_abs((int)((u32)(v24) & (u32)((u32)(v25) & (u32)(t12))))) >> 31));
                                                }
                                            }
                                        } else {
                                            return (int)(1);
                                        }
                                    } else {
                                        return (int)(0);
                                    }
                                } else {
                                    if ((int)(a0->f_8) != (int)(0)) {
                                        if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                            return (int)(0);
                                        } else {
                                            v26 = (u32)(a1->f_8);
                                            v27 = (u32)(a0->f_8);
                                            t13 = stub_00275598();
                                            if ((int)((u32)(v27) & (u32)(t13)) == (int)(0)) {
                                                return (int)(1);
                                            } else {
                                                return (int)((int)((u32)(-__builtin_abs((int)((u32)(v26) & (u32)((u32)(v27) & (u32)(t13))))) >> 31));
                                            }
                                        }
                                    } else {
                                        return (int)(1);
                                    }
                                }
                            } else {
                                return (int)(0);
                            }
                        } else {
                            if ((int)(a0->f_13) != (int)(0)) {
                                if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
                                    if ((int)(a0->f_8) != (int)(0)) {
                                        if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                            return (int)(0);
                                        } else {
                                            v28 = (u32)(a1->f_8);
                                            v29 = (u32)(a0->f_8);
                                            t14 = stub_00275598();
                                            if ((int)((u32)(v29) & (u32)(t14)) == (int)(0)) {
                                                return (int)(1);
                                            } else {
                                                return (int)((int)((u32)(-__builtin_abs((int)((u32)(v28) & (u32)((u32)(v29) & (u32)(t14))))) >> 31));
                                            }
                                        }
                                    } else {
                                        return (int)(1);
                                    }
                                } else {
                                    return (int)(0);
                                }
                            } else {
                                if ((int)(a0->f_8) != (int)(0)) {
                                    if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
                                        return (int)(0);
                                    } else {
                                        v30 = (u32)(a1->f_8);
                                        v31 = (u32)(a0->f_8);
                                        t15 = stub_00275598();
                                        if ((int)((u32)(v31) & (u32)(t15)) == (int)(0)) {
                                            return (int)(1);
                                        } else {
                                            return (int)((int)((u32)(-__builtin_abs((int)((u32)(v30) & (u32)((u32)(v31) & (u32)(t15))))) >> 31));
                                        }
                                    }
                                } else {
                                    return (int)(1);
                                }
                            }
                        }
                    }
                }
            } else {
                return (int)(0);
            }
        }
    }
    if ((int)(a0->f_14) == (int)(0)) {
    } else {
        if ((int)(a0->f_14) == (int)(a1->f_14)) {
        } else {
            return (int)(0);
        }
    }
    if ((int)(a0->f_11) != (int)(0)) {
        if ((int)(a1->f_11) == (int)(a0->f_11)) {
        } else {
            return (int)(0);
        }
    }
    if ((int)(a0->f_12) != (int)(0)) {
        if ((int)((u32)(a0->f_12) & (u32)(a1->f_12)) == (int)(a0->f_12)) {
        } else {
            return (int)(0);
        }
    }
    if ((int)(a0->f_13) != (int)(0)) {
        if ((int)((u32)(a0->f_13) & (u32)(a1->f_13)) == (int)(a0->f_13)) {
        } else {
            return (int)(0);
        }
    }
    if ((int)(a0->f_8) != (int)(0)) {
        if ((int)((u32)(a0->f_8) & (u32)(a1->f_8)) == (int)(0)) {
            return (int)(0);
        } else {
            v33 = (u32)(a1->f_8);
            v34 = (u32)(a0->f_8);
            t16 = stub_00275598();
            if ((int)((u32)(v34) & (u32)(t16)) == (int)(0)) {
            } else {
                return (int)((int)((u32)(-__builtin_abs((int)((u32)(v33) & (u32)((u32)(v34) & (u32)(t16))))) >> 31));
            }
        }
    }
    return (int)(1);
}

}
