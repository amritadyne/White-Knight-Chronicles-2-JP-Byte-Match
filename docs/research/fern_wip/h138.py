from h69 import *
P=lambda n,extra='',ex='':'extern "C" { int fn_00041b4c(Value*); void* fn_00041bd0(Value*); int fn_000769b4(void*, void*, int, int, int, int); void* fn_0037a39c(u32, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); static __attribute__((noinline, pure)) bool stub_%s(%s) { bool r; __asm__ volatile ("" : "=r"(r)%s); return r; }\n'%(n,extra,ex)
V='#include "wkc2.h"\nstruct Value { int type, value; };\n'
def go(a,H,B,sub=(),pads=(0,)):
    T={}
    for i,b in enumerate(B):
        for k,opt in enumerate(itertools.product(*[s for s in sub])):
            x=b
            for s,o in zip(sub,opt): x=x.replace(s[0],o)
            for p in pads: T[f'{i}_{k}_{p}']=H.replace('extern T*',''.join(f'extern int pad_{q};\n' for q in range(p))+'extern T*',1)+x+' }\n'
    try: sv(a,T,2)
    except Exception as e: print('%08x'%a,repr(e)[:200])
G='if (!CHK) return 0;'
# 437914
H=V+'struct E { char p[4]; u16 v[8]; u16 c, a, b; char q[18]; };\nstruct T { char p[48]; E* list; u32 x; int cur; };\nextern T* M;\n'+P('00436534','T* a, int b',' : "r"(a), "r"(b)')
go(0x437914,H,[f'int fn_00437914(Value* a) {{ T* t = M; if (!stub_00436534(t, -1)) return 0; E* e = &t->list[t->cur]; Value* v = a; LOOP e->a = fn_00041b4c(X8); e->b = fn_00041b4c(X9); e->c = fn_00041b4c(X10) * 10; return 1; }}'.replace('X8',x).replace('X9',y).replace('X10',z).replace('MUL',m) for x,y,z in (('&a[8]','&a[9]','&a[10]'),('a++','a++','a++'),('a + 8','a + 9','a + 10')) for m in ('',)],[['LOOP','for (int i = 0; i < 8; i++) e->v[i] = fn_00041b4c(v++);','for (int i = 0; i < 8; i++) e->v[i] = fn_00041b4c(&a[i]);','for (int i = 0; i < 8; i++) e->v[i] = fn_00041b4c(a++);'],['* 10; return 1','* 10; return 1',' * 10; return true']])
# 444ad0
H=V+'struct E { int a, b, c; u8 d, e; inline E() : a(0), b(0), c(0), d(0), e(0) {} };\nvoid* operator new(__SIZE_TYPE__, void* p) throw();\ninline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\nstruct T { char p[48]; u32 max, n; E* list; };\nextern T* M;\n'+P('00442f2c','T* a',' : "r"(a)')
go(0x444ad0,H,['int fn_00444ad0(Value* a) { T* t = M; if (!stub_00442f2c(t)) return 0; if (t->n >= t->max) return 0; E* e = NEW; if (!e) return 0; FILL M->n++; return 1; }'],[['NEW','new (&t->list[t->n]) E','new (&t->list[t->n]) E()','new (t->list + t->n) E'],['FILL','e->a = fn_00041b4c(a++); e->b = fn_00041b4c(a++); e->c = fn_00041b4c(a++); e->d = fn_00041b4c(a++); e->e = fn_00041b4c(a++);','e->a = fn_00041b4c(&a[0]); e->b = fn_00041b4c(&a[1]); e->c = fn_00041b4c(&a[2]); e->d = fn_00041b4c(&a[3]); e->e = fn_00041b4c(&a[4]);']])
# 439a90
H=V+'struct E { char p[36]; int name[17]; };\nstruct T { char p[32]; E* list; u32 x; int cur; };\nextern T* M; extern void* H_;\n'+P('00436534','T* a, int b',' : "r"(a), "r"(b)')
go(0x439a90,H,['int fn_00439a90(Value* a, int n) { T* t = M; if (!stub_00436534(t, -1)) return 0; E* e = &t->list[t->cur]; LOOP return 1; }'],[['LOOP']+[f'for (int i = 0; {c}; i++) {{ {b} }}' for c in ('i < 17 && i < n','i < n && i < 17','i < 17') for b in (('' if c!='i < 17' else 'if (i >= n) break; ')+'e->name[i] = fn_000769b4(H_, fn_00041bd0(a++), 0, -1, 0, 0);',('' if c!='i < 17' else 'if (i >= n) break; ')+'e->name[i] = fn_000769b4(H_, fn_00041bd0(a), 0, -1, 0, 0); a++;',('' if c!='i < 17' else 'if (i >= n) break; ')+'e->name[i] = fn_000769b4(H_, fn_00041bd0(&a[i]), 0, -1, 0, 0);')]])
# 4ad470
H=V+'struct E { int a, b; int n; void* data; };\nstruct T { u32 z; int state; char p[64]; u32 heap; char q[24]; E* list; u32 x; int cur; };\nextern T* M;\n'+P('004aaec8','T* a',' : "r"(a)')
go(0x4ad470,H,['int fn_004ad470(Value* a) { T* t = M; if (!stub_004aaec8(t)) return 0; void* h = fn_0037a39c(t->heap, 0); E* e = &M->list[M->cur]; NN n = fn_00041b4c(a++); ZERO e->data = fn_00031c3c(h, n * 4, 16, 0); if (e->data) { fn_00bc2f30(e->data, 0, n * 4); e->n = n; e->a = fn_00041b4c(a++); } M->state = 0; return 1; }'],[['ZERO','e->a = 0; e->n = 0; e->data = 0;','e->data = 0; e->n = 0; e->a = 0;','e->n = 0; e->data = 0; e->a = 0;','e->a = 0; e->data = 0; e->n = 0;'],['NN','int','u32']])
