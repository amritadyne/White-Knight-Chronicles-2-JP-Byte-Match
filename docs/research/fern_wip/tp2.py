import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad')
src=open('/tmp/claude-0/s/551377546439/scratchpad/tp.py').read().split("T('x1'")[0]; exec(src)
from mk import stub
def st(k,ret,*ps): return stub('@c(%d)@'%k,ret,*ps).replace('\n',' ').strip()+'\n'
T('y1','Adds up the results of thirty steps.','''
struct step_info {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};
''','static step_info __attribute__((noinline)) stub_@c(13)@(int i) { step_info r; __asm__ volatile ("" : "=m"(r) : "r"(i)); return r; }\nstatic int __attribute__((noinline)) stub_@c(19)@(step_info x, int y) { int r; __asm__ volatile ("" : "=r"(r) : "m"(x), "r"(y)); return r; }\n','''
u32 fn_@A@(int a) {
    u32 n = 0;
    for (int i = 0; i < 30; i++) n += stub_@c(19)@(stub_@c(13)@(i), a);
    return n;
}
''')
T('y2','Moves an entry by the difference from its old position.','''
struct moved_entry {
    char pad_0[4];
    float x;
    float y;
};
''',st(8,'moved_entry*','int','int','int')+st(16,'int','int','moved_entry*','short*','short*'),'''
void fn_@A@(int a, int b, int c, int position) {
    moved_entry* e = stub_@c(8)@(a, b, c);
    if (e) {
        short x, y;
        stub_@c(16)@(a, e, &x, &y);
        e->@'y' if s(19)==8 else 'x'@ += (short)position - @'y' if s(17)==114 else 'x'@;
    }
}
''')
T('y3','Handles an index of 0 to 15.','',st(5,'int','int','int')+st(21,'int','int','u32'),'''
int fn_@A@(int a, int b) {
    u32 i = (signed char)stub_@c(5)@(a, b);
    if (i > 15) return -1;
    return stub_@c(21)@(a, i);
}
''')
T('y4','Counts one more use of an entry.','''
struct use_entry {
    u32 f_0;
    u16 f_4;
    u16 f_6;
};

struct use_table {
    char pad_0[11520];
    use_entry entries[8];
};

struct use_owner {
    u32 f_0;
    use_table* table;
};
''','','''
void fn_@A@(use_owner* s, int i) {
    use_entry* e = &s->table->entries[i];
    e->f_@s(5)@++;
}
''')
T('y5','Scales a sum and keeps it within two limits.','''
static inline float clamp(float x, float low, float high) {
    return x > high ? high : x < low ? low : x;
}
''','','''
struct scale_@A@ {
    char pad_0[@s(1)@];
    float factor;
    float high;
    float low;
};

float fn_@A@(scale_@A@* s, float a, float b) {
    return clamp((a + b) * s->factor, s->low, s->high);
}
''')
T('y6','Copies a pair of values from another object and marks it as set.','','','''
struct pair_source_@A@ {
    char pad_0[@s(2)@];
    u32 v[2];
};

struct pair_owner_@A@ {
    char pad_0[@s(0)@];
    pair_source_@A@* source;
    char pad_1[@s(6)-s(0)-4@];
    u32 v[2];
@'    char pad_2[%d];\\n'%(s(3)-s(6)-8) if s(3)-s(6)>8 else ''@    u8 is_set;
};

void fn_@A@(pair_owner_@A@* s) {
    s->is_set = 1;
    u32* to = s->v;
    const u32* from = s->source->v;
    *to++ = *from++;
    *to = *from;
}
''')
T('y7','Swaps the first two bytes.','''
static inline void swap(u8& a, u8& b) {
    u8 t = a;
    a = b;
    b = t;
}
''','','''
void fn_@A@(u8* s) {
    swap(s[0], s[1]);
}
''')
T('y8','Clears three bytes and the high bits of the fourth.','''
struct byte_flags {
    u8 f_0;
    u8 f_1;
    u8 f_2;
    u8 high : 5;
    u8 low : 3;
};
''','','''
void fn_@A@(byte_flags* s) {
    s->f_0 = 0;
    s->f_1 = 0;
    s->f_2 = 0;
    s->high = 0;
}
''')
T('y9','Constructs a set of ten slots.','inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n','void* fn_00bc80a0(void*, int, int);\n'+st(13,'void','void*')+st(31,'void','void*'),'''
struct slot_@A@ {
    char pad_0[272];
    slot_@A@() { stub_@c(13)@(this); }
};

struct slot_set_@A@ {
    slot_@A@ slots[10];
    char pad_aa0[8];
    float f_aa8;

    slot_set_@A@() {
        fn_00bc80a0(this, -1, 2732);
        f_aa8 = 0;
    }
};

void fn_@A@(slot_set_@A@* s) {
    new (s) slot_set_@A@;
    stub_@c(31)@(s);
}
''')
