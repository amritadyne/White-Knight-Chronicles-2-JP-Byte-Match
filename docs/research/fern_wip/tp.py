import sys
S='/tmp/claude-0/s/551377546439/scratchpad/'
I='#include "wkc2.h"\n'
def T(n,doc,pre,once,body): open(S+n+'.tpl','w').write('// '+doc+'\n'+I+pre+'\nextern "C" {\n\n----\n'+once+'----\n'+body.strip('\n')+'\n')
T('x1','Passes on the values of the entries that have an id.','''
struct entry_target {
    char pad_0[120];
    void* target;
};
''','extern entry_target* g_entry_target;\nvoid fn_@c(28)@(void*, int, float);\n','''
struct entry_@A@ {
    char pad_0[@min(s(23),20)@];
    int f_@min(s(23),20)@;
    char pad_1[@abs(s(23)-20)-4@];
    int f_@max(s(23),20)@;
    char pad_2[@140-max(s(23),20)@];
};

void fn_@A@(entry_@A@* entries, int id, float x) {
    void* target = g_entry_target->target;
    for (int i = 0; i < 32; i++) {
        if (entries[i].f_@s(23)@ == id) fn_@c(28)@(target, entries[i].f_20, x);
    }
}
''')
T('x2','Counts the entries that are in use.','','','''
struct used_table_@A@ {
    char pad_0[@s(8)@];
    int v[@s(0)@];
};

struct used_owner_@A@ {
    u32 f_0;
    used_table_@A@* table;
};

u16 fn_@A@(used_owner_@A@* s) {
    u16 n = 0;
    for (int i = 0; i < @s(0)@; i++) {
        if (s->table->v[i] != 0) n++;
    }
    return n;
}
''')
T('x3','The value of an object of one type.','''
struct typed_data {
    u8 off;
    char pad_1[23];
    short value;
};

struct typed_object {
    typed_data* data;
};
''','static int __attribute__((noinline)) stub_@c(15)@(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }\n','''
float fn_@A@(typed_object* s) {
    typed_data* data = s->data;
    if (data->off) return 0.0f;
    if (stub_@c(15)@(s) != (int)@'0x%08x'%(((s(16)<<16)^s(17))&0xffffffff)@) return 3.0f;
    return data->value;
}
''')
T('x4','The text of an entry, or the default one.','''
struct text_entry {
    const char* text;
};
''','text_entry* fn_@c(6)@(void*, int, int);\n','''
struct text_owner_@A@ {
    char pad_0[@s(0)@];
    char table[4];
};

extern const char g_text_@A@[];

const char* fn_@A@(text_owner_@A@* s, int id) {
    text_entry* e = fn_@c(6)@(s->table, id, 1);
    if (e && e->text) return e->text;
    return g_text_@A@;
}
''')
T('x5','Copies a list of strings.','','char* fn_00bc31f0(char*, const char*);\n','''
struct string_list_@A@ {
    char pad_0[@s(9)@];
    u16 count;
    char text[8][128];
};

void fn_@A@(string_list_@A@* s, const char** text, u16 count) {
    s->count = count;
    for (int i = 0; i < s->count; i++) fn_00bc31f0(s->text[i], text[i]);
}
''')
T('x6','One of the thirteen entries.','''
struct small_entry {
    char pad_0[16];
};

struct small_table {
    char pad_0[44];
    small_entry entries[13];
};
''','','''
small_entry* fn_@A@(small_table* s, u32 i) {
    return i < 13 ? &s->entries[i] : 0;
}
''')
T('x7','Sets a handler, or the default one, and returns the old one.','','','''
extern void* g_handler_@A@;
extern char g_default_@A@[];

void* fn_@A@(void* handler) {
    void* old = g_handler_@A@;
    g_handler_@A@ = handler ? handler : g_default_@A@;
    return old;
}
''')
T('x8','Clears a set of registers.','''
struct registers {
    volatile u32 v[13];
};
''','','''
void fn_@A@(registers* s) {
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[0] = 0;
    s->v[12] = 0;
    s->v[5] = 0;
    s->v[0] = 0;
    s->v[1] = 0;
    s->v[2] = 0;
    s->v[3] = 0;
    s->v[11] = 0;
}
''')
T('x9','Reads an entry from the side that is not in use.','''
struct side_owner {
    char pad_0[4320];
    void* data;
};
''','''int fn_001cf4ec(void*, void*);
static int __attribute__((noinline)) stub_@c(20)@(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_@c(26)@(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static char* __attribute__((noinline)) stub_@c(31)@(void* p0, u8 p1, short p2) { char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
''','''
int fn_@A@(side_owner* s, int i) {
    if (!s->data) return -1;
    if ((short)i >= stub_@c(20)@(s)) return -2;
    char* e = stub_@c(31)@(s, stub_@c(26)@(s) ^ 1, (short)i);
    if (!e) return -3;
    fn_001cf4ec(s->data, e + 8);
    return 0;
}
''')
T('xa','Constructs an iterator, which holds a reference to its list.','''
extern "C" void fn_00b2df78(void*);

inline void* operator new(__SIZE_TYPE__, void* p) { return p; }

struct list_range {
    u32 first;
    u32 last;
};

struct list_iterator_base {
    u32 at;
    void* list;

    list_iterator_base(void* l, u32 a) : at(a), list(l) {
        if (l) fn_00b2df78(l);
    }
};

struct list_iterator : list_iterator_base {
    u32 end;

    list_iterator(void* l, u32 a, u32 e) : list_iterator_base(l, a), end(e) {}
};

static inline list_iterator* make_iterator(void* s, void* l, const list_range& r) {
    return new (s) list_iterator(l, r.first, r.last);
}
''','','''
struct range_list_@A@ {
    char pad_0[@s(2)@];
    list_range range;
};

list_iterator* fn_@A@(void* s, range_list_@A@* l) {
    return make_iterator(s, l, l->range);
}
''')
T('xb','Handles and removes every node of a list.','''
struct work_node {
    u32 f_0;
    work_node* next;
};
''','''static u8 __attribute__((noinline)) stub_@c(7)@(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_@c(36)@(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void __attribute__((noinline)) stub_@c(18)@(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static int __attribute__((noinline)) stub_@c(26)@(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
''','''
struct work_list_@A@ {
    char pad_0[@s(19)@];
    work_node* first;
};

void fn_@A@(work_list_@A@* s) {
    if (stub_@c(7)@(s)) return;
    stub_@c(18)@(s);
    work_node* n = s->first;
    while (n) {
        work_node* node = n;
        n = node->next;
        stub_@c(26)@(s, node);
    }
    stub_@c(36)@(s);
}
''')
