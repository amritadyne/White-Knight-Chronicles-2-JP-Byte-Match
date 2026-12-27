/* An object looked up by its id and asked through its virtual function. */
#include "wkc2.h"

struct Handler {
    virtual void v0();
    virtual void v1();
    virtual void v2();
    virtual void v3();
    virtual void v4();
    virtual void v5();
    virtual void v6();
    virtual void v7();
    virtual void v8();
    virtual void v9();
    virtual void v10();
    virtual void v11();
    virtual void v12();
    virtual void v13();
    virtual void v14();
    virtual void v15();
    virtual void v16();
    virtual void v17();
    virtual void v18();
    virtual void v19();
    virtual void v20();
    virtual void v21();
    virtual void v22();
    virtual void v23();
    virtual void v24();
    virtual void v25();
    virtual void v26();
    virtual void v27();
    virtual void v28();
    virtual void v29();
    virtual void v30();
    virtual void v31();
    virtual void v32();
    virtual void v33();
    virtual void v34();
    virtual void v35();
    virtual void v36();
    virtual void v37();
    virtual void v38();
    virtual void v39();
    virtual void v40();
    virtual void v41();
    virtual void v42();
    virtual void v43();
    virtual void v44();
    virtual void v45();
    virtual void v46();
    virtual void v47();
    virtual void v48();
    virtual void v49();
    virtual void v50();
    virtual void v51();
    virtual void v52();
    virtual void v53();
    virtual void v54();
    virtual void v55();
    virtual void v56();
    virtual void v57();
    virtual u32 handle(void*, void*, u8, void*, void*, void*, u8, u8);
};
struct Owner {
    u32 f_0;
    u32 id;
};
extern "C" {

Handler* fn_002e4124(u32);

u32 fn_0032c500(Owner* a0, void* a1, void* a2, u8 a3, void* a4, void* a5, void* a6, u8 a7, u8 a8) {
    Handler* h = fn_002e4124(a0->id);
    if (h) {
        return h->handle(a1, a2, a3, a4, a5, a6, a7, a8);
    }
    return 0;
}

}
