from alt import *
s=src('00b0055c'); V=[]
M=re.search(r'return (.*?); \}\n',s)[1]; print(M)
H=['return (char*)p + p->e[i].b;']
def r(x,ty='char*'): V.append(s.replace('return '+M+';',x))
r('int o = p->e[i].b; return (char*)p + o;'); r('u32 o = p->e[i].b; return (char*)p + o;'); r('u32 b = (u32)p; b += p->e[i].b; return (char*)b;'); r('char* b = (char*)p; b += p->e[i].b; return b;'); r('u16 o = p->e[i].b; return &((char*)p)[o];'); r('return (char*)((u32)p | 0) + p->e[i].b;'); r('const Rg* g = &p->e[i]; return (char*)p + g->b;'); r('Rg& g = p->e[i]; return (char*)p + g.b;');r('return (char*)p - -(int)p->e[i].b;'); r('const u16 o = p->e[i].b; char* b = (char*)p; return b + o;'); r('return ((char*)p + 1) + (p->e[i].b - 1);'); r('u8* b = (u8*)p; return (char*)(b + p->e[i].b);'); r('u16* b = (u16*)p; return (char*)(b + p->e[i].b / 2);'); r('s64 o = p->e[i].b; return (char*)p + o;'); r('u64 o = p->e[i].b; return (char*)((u64)(u32)p + o);')
run('00b0055c',V,700)
