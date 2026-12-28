import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open(S+'/x6.cpp').read()
A=[l for l in s.split('\n') if 'void insert_index' in l][0]
P1='pos = upper(block->base, t, m, key); if (n() > pos && key >= entry(t[pos])->key) pos++;'; assert P1 in A
J=[]
tail='t = (u16*)(%(ta)s + pos * 2); fn_00bc2ef0(t + 1, t, (%(m)s - pos) * sizeof(u16)); *t = index(e); for (u16 i = pos; i <= %(m)s; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; }'
for hp in ('u32 ta, u32 pos, u32 m, cache_entry* e','u32 ta, u32 pos, const u32& m, cache_entry* e','u32 ta, const u32& pos, const u32& m, cache_entry* e','cache_entry* e, u32 pos, u32 m, u32 ta','u32 m0, u32 ta0, u32 pos, cache_entry* e','u32 ta0, u32 pos, u32 m0, cache_entry* e','u32 ta0, u32 pos, u32 m, cache_entry* e','u32 ta, u32 pos, u32 m0, cache_entry* e','u16* tp, u32 pos, u32 m, cache_entry* e','u16* tp, u32 pos, u32 m0, cache_entry* e'):
  names=[re.findall(r'\w+',p)[-1] for p in hp.split(',')]
  mp={'ta':'ta','ta0':'ta','tp':'t','pos':'pos','m':'m','m0':'m','e':'e'}
  call='put(%s);'%', '.join(mp[x] for x in names)
  pre='u16* t; '+('u32 m = m0; ' if 'm0' in names else '')+('u32 ta = ta0; ' if 'ta0' in names else '')
  for q in (tail%dict(ta='ta',m='m'),):
    if 'tp' in names: q=q.replace('(u16*)(ta + pos * 2)','tp + pos')
    for cond in ('if (m >= pos) { %s }','if (pos <= m) { %s }','if (m < pos) return; %s'):
      for ins in (0,1):
        for up in range(3):
          h='void put(%s) { %s%s }\n'%(hp,pre,(cond%q) if ins else q)
          b='void insert_index(cache_entry* e) { u16* t = indices(); u32 ta = (u32)t; u32 key = e->key; u32 m = n(); u32 pos = 0; if (m != 0) { %s } %s }'%(P1,call if ins else cond%call)
          if up==1: b=b.replace('u16* t = indices(); u32 ta = (u32)t; u32 key = e->key; u32 m = n(); u32 pos = 0;','u32 pos = 0; u32 m = n(); u16* t = indices(); u32 ta = (u32)t; u32 key = e->key;')
          if up==2: h='u32 where(cache_entry* e, u16* t, u32 m) { u32 key = e->key; u32 pos = 0; if (m != 0) { %s } return pos; }\n'%P1+h; b='void insert_index(cache_entry* e) { u16* t = indices(); u32 ta = (u32)t; u32 m = n(); u32 pos = where(e, t, m); %s }'%(call if ins else cond%call)
          J.append((s.replace(A,h+b),(hp,cond[:14],ins,up)))
run('00c0463c','fn_00c0463c',J,['-O2'],5)
