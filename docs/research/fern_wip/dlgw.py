import pickle,re,os
S='/tmp/claude-0/s/551377546439/scratchpad/'; fn=pickle.load(open(S+'dlg.pkl','rb'))
t='''// The dialogs of the network menu: each fills in a request (its text comes from
// the message table), hands it on by value and sets the menu's next state.
#include "wkc2.h"

extern "C" {

void* fn_00bc80a0(void* to, int byte, unsigned size);   // memset
char* fn_00bc87a0(char* to, const char* from);          // strcpy
void fn_00bc80c0(void* task, u32 arg);

}

struct dialog_request {
    u32 id;
    u16 kind;
    char text[512];
    char names[2][128];

    dialog_request() : id(0), kind(0) {
        fn_00bc80a0(text, 0, 512);
        fn_00bc80a0(names, 0, 256);
    }
};

enum menu_state { menu_idle, menu_last = 255 };

struct net_menu {
    char pad_0[10296];
    menu_state state;
};

// the menu, then the number of each message
struct menu_messages {
    net_menu* menu;
    u32 number[32];
};

struct menu_task {
    char pad_0[120];
    void* f_78;
};

struct menu_caller {
    u32 f_0;
    u32 f_4;
};

extern "C" {

const char* fn_008f5b1c(net_menu* m, u32 number);       // the text of a message
void fn_008f593c(net_menu* m, const char* text);
void fn_008f8be4(net_menu* m, int buttons, u32 owner, dialog_request r, int icon);

'''
for a,(off,idn,last,tail) in fn.items():
    st=next(re.match(r'li r0,(\d+)',x).group(1) for x in tail if x.startswith('li r0,'))
    task='bl 0xbc80c0' in tail; second=next((int(m.group(1)) for x in tail if (m:=re.match(r'lwz r4,(\d+)\(r31\)',x))),None) if 'bl 0x8f593c' in tail else None
    e=[f'extern menu_messages g_{a}_0;']+([f'extern menu_task* g_{a}_1[];',f'extern u32 g_{a}_2[];'] if task else [])
    t+='\n'.join(e)+f'\n\nvoid fn_{a}(menu_caller* a0) {{\n    dialog_request r;\n    r.id = 0;\n    fn_00bc87a0(r.text, fn_008f5b1c(g_{a}_0.menu, g_{a}_0.number[{off//4-1}]));\n    fn_008f8be4(g_{a}_0.menu, {idn}, a0->f_4, r, {last});\n'
    if second is None: t+=f'    g_{a}_0.menu->state = (menu_state){st};\n'
    else: t+=f'    net_menu* m = g_{a}_0.menu;\n    m->state = (menu_state){st};\n    fn_008f593c(m, fn_008f5b1c(m, g_{a}_0.number[{second//4-1}]));\n'
    if task: t+=f'    fn_00bc80c0((*g_{a}_1)->f_78, *g_{a}_2);\n'
    t+='}\n\n'
open('src/game/net_dialogs.cpp','w').write(t+'}\n')
