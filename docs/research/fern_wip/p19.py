import json,re
S='/tmp/claude-0/s/551377546439/scratchpad/'
h=open(S+'cc_head.txt').read()
if 'fn_0003f9e4' not in h:
    h=h.replace('int fn_004f05ac(','''int fn_0003f9e4(script_value* v);
void* fn_0051387c(void* p);
void fn_00157368(void* p, int on);
void fn_0015730c(void* p, int a, int b);
void fn_0016a8b4(world* w, void* p, int k, const char* s, void* t, int z);
void fn_001649cc(void* p, int flag, int on);
void fn_00bc62d0(u32 h, void* id, const char* s, int on);
int fn_004f05ac(''').replace('extern struct type_info_ g_type_a, g_type_b;','extern struct type_info_ g_type_a, g_type_b, g_type_c;\nextern struct settings* g_settings;\nextern struct frame_info* g_frame;')
    h=h.replace('struct script_value {','struct frame_info { float f_0; };\nstruct settings { u32 f_0, f_4; };\nstruct script_value {')
    h=h.replace('''    unsigned long bit_0 : 8;
    unsigned long on : 1;
    unsigned long bit_9 : 55;''','''    unsigned long bit_0 : 8;
    unsigned long on : 1;
    unsigned long bit_9 : 2;
    unsigned long fade : 1;
    unsigned long bit_12 : 52;''')
    open(S+'cc_head.txt','w').write(h)
