import sys; sys.argv=['x','1']
from swd import *; from concurrent.futures import ThreadPoolExecutor
s0=open(S+'/fam_001c15a0_014.cpp').read(); i=s0.index('extern "C" void fn_001c15a0('); hd,fn=s0[:i],s0[i:]; T=bat.target('001c15a0')
V={'0':(hd,fn)}
V['s8']=(hd,fn.replace('u8 d)','s8 d)')); V['int']=(hd,fn.replace('u8 d)','int d)')); V['bool']=(hd.replace('u8 kind','bool kind'),fn.replace('u8 d)','bool d)')); V['u32']=(hd,fn.replace('u8 d)','u32 d)'))
c='cache& c = t->c;'
V['cref']=(hd,fn.replace('t->kind = d;',c+' t->kind = d;').replace('t->c.','c.'))
V['cref2']=(hd,fn.replace('fn_001bce00(t, a, b);','fn_001bce00(t, a, b); '+c).replace('t->c.','c.'))
V['ret']=(hd,fn.replace('extern "C" void fn_001c15a0','extern "C" int fn_001c15a0').rstrip()[:-1]+'    return 1;\n}\n')
V['ctor']=(hd,fn.replace('t->kind = d;','*(volatile u8*)&t->kind = d;'))
V['mem']=(hd.replace('u8 kind;','u8 kind; inline void load(void* a, int b, u8 d);'),fn.replace('extern "C" void fn_001c15a0(table_* t, void* a, int b, u8 d) {','void table_::load(void* a, int b, u8 d) { table_* t = this;')+'extern "C" void fn_001c15a0(table_* t, void* a, int b, u8 d) { t->load(a, b, d); }\n')
V['b64']=(hd,fn.replace('int b,','s64 b,')); V['bu']=(hd,fn.replace('int b,','u32 b,'))
V['b642']=(hd.replace('int b);','s64 b);'),fn.replace('int b,','s64 b,')); V['bp']=(hd.replace('int b);','void* b);'),fn.replace('int b,','void* b,'))
V['noinl']=(hd,fn.replace('t->kind = d;','(&t->c)[1].size = 0;') ) if 0 else (hd,fn)
V['ini']=(hd.replace('void fn_001bce00(table_* t, void* a, int b);','int fn_001bce00(table_* t, void* a, int b);'),fn)
V['sep']=(hd,fn.replace('t->kind = d;','u8* k = &t->kind; *k = d;'))
V['cc']=(hd,fn.replace('u8 d)','char d)'))
J=list(V)
def g(n):
    r=compf('001c15a0',J.index(n),''.join(V[n]),['-O2']); return n,('x',ERR[-1][:150]) if r=='x' else (bat.sc(T,r[1]),len(r[1]),[i for i,x in enumerate(r[1]) if x=='stb r6,60(r20)'],[i for i,x in enumerate(r[1]) if re.search(r'mr r28,r20',x)][:1])
with ThreadPoolExecutor(4) as ex:
    for z in ex.map(g,J): print(*z)
