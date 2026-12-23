from h69 import *
b=open('docs/research/fern_wip/vmath3/near_00462968.cpp').read(); T={}
INI='int lo = 0; int hi = m->n - 1;'; assert INI in b
for k,ini in enumerate(['int i; int lo = 0; int hi = m->n - 1;','int i, j; int lo = 0; int hi = m->n - 1;','int hi = m->n - 1; int i, j; int lo = 0;','int j; int lo = 0; int hi = m->n - 1;','int lo = 0; int hi = m->n - 1; int i, j;','R* p; R* q; int i, j; int lo = 0; int hi = m->n - 1;','int lo, hi, i, j; lo = 0; hi = m->n - 1;','int i, j, lo, hi; lo = 0; hi = m->n - 1;']):
 for l,li in enumerate(['&M->list[lo]','(R*)(lo * 92 + (u32)M->list)','lo + M->list']):
  for bt in ('bool sw','u8 sw'):
   c=b.replace(INI,ini).replace('&M->list[lo]',li)
   if 'i' in ini.split('int')[1] or 'i,' in ini or 'int i;' in ini: c=c.replace('for (int i =','for (i =')
   if ' j' in ini: c=c.replace('for (int j =','for (j =')
   elif 'int i;' in ini: c=c.replace('for (int j = hi - 1; j >= lo; j--)','for (i = hi - 1; i >= lo; i--)')
   if 'R* p' in ini: c=re.sub(r'\{ R\* p = (.*?); R\* q',r'{ p = \1; q',c)
   T[f'{k}{l}{bt[0]}']=c.replace('u8 sw',bt).replace('bool sw',bt)
sv(0x462968,T,8)
