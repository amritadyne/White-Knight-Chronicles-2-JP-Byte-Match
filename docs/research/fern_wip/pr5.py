exec(open(__import__('os').environ['S']+'/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x4ad954); T={'0':s}
b=s[s.rfind('bool fn_') if 'bool fn_004ad954' in s else s.rfind('int fn_004ad954'):]
base=re.sub(r'r->a = fn_00041b4c\(a\+\+\);.*?(?=\w+->k = 0;)','@',b,flags=re.S)
for i,q in enumerate(('r->a = fn_00041b4c(a++); u32 s = n * 8; r->b = fn_00041b4c(a++); r->list = (P*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);','u32 s = n * 8; r->a = fn_00041b4c(a++); r->b = fn_00041b4c(a++); r->list = (P*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);','r->a = fn_00041b4c(a++); int s = n * 8; r->b = fn_00041b4c(a++); r->list = (P*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);','r->a = fn_00041b4c(a++); r->b = fn_00041b4c(a++); int s = n * 8; r->list = (P*)fn_00031c3c(h, s, 16, 0); if (r->list) fn_00bc2f30(r->list, 0, s);','r->a = fn_00041b4c(a++); r->b = fn_00041b4c(a++); u32 s = n * 8; P* p = (P*)fn_00031c3c(h, s, 16, 0); r->list = p; if (p) fn_00bc2f30(p, 0, s);','r->a = fn_00041b4c(a++); r->b = fn_00041b4c(a++); u32 s = n * 8; void* p = fn_00031c3c(h, s, 16, 0); if (p) fn_00bc2f30(p, 0, s); r->list = (P*)p;')): T[str(i+1)]=s.replace(b,base.replace('@',q))
fam.sv(0x4ad954,T,2)
