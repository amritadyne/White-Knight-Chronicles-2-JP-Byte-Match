import os,re,subprocess
S=os.environ['S']; t=open(S+'/u2/a.cpp').read()
def st(sig):
    m=re.match(r'(.*?)fn_(\w+)\((.*)\);',sig); r,a,p=m[1].strip(),m[2],m[3].split(','); ps=', '.join('%s p%d'%(x.strip(),i) for i,x in enumerate(p)); c=', '.join('"r"(p%d)'%i for i in range(len(p)))
    b='__asm__ volatile ("" : : %s);'%c if r=='void' else '%s r; __asm__ volatile ("" : "=r"(r) : %s); return r;'%(r,c)
    return 'static %s __attribute__((noinline)) stub_%s(%s) { %s }'%(r,a,ps,b)
for s in ['int fn_00a95f74(const char*);','int fn_00aa1e24(int, const char*, int);','int fn_00a7f074(int, void*, const char*);','u32 fn_00a3be08(Sz*, u32*);','void fn_00a6e14c(void*, Rg*);']:
    assert s in t; a=re.search(r'fn_(\w+)',s)[1]; t=t.replace(s,st(s.replace('const char*','void*')),1).replace('fn_%s('%a,'stub_%s('%a)
t=t.replace('(const char*)buf','(void*)(buf)').replace('fn_01056944(void*, const char*, void*)','fn_01056944(void*, int, void*)').replace('fn_01056944(buf, fmt, ap)','fn_01056944((void*)(buf), (int)fmt, (void*)ap)')
i=t.index('struct Ls {'); t=t[:i]+'''struct Ve { float f[12]; };
struct Ls { Ve* d; u32 n; };
struct Cm { u32 z[4]; Ls a, b; };
void fn_00b64a38(Cm* c) {
    Ls* s = &c->b; Ls* t = &c->a;
    if (s->n == t->n) fn_00bc8580(s->d, t->d, s->n * 48);
}
}
'''
open(S+'/u2/b.cpp','w').write(t)
