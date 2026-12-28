import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open(S+'/c463_6.cpp').read()
A=[l for l in s.split('\n') if 'void insert_index' in l][0]; U=[l for l in s.split('\n') if 'static u32 upper' in l][0]; F=s[s.index('    static u32 find('):s.index(U)]
print(U); print(A)
J=[]
us=['cache_entry* base, u16* t, u32 count, u32 key','cache_entry* base, u16* t, const u32& count, u32 key','cache_entry* base, u16* const& t, u32 count, u32 key','cache_entry* base, u16* const& t, const u32& count, u32 key','cache_entry* base, u16* t0, u32 count, u32 key','cache_entry* base, u16* t, u32 count0, u32 key','cache_entry* base, u16* t0, u32 count0, u32 key','cache_entry* base, u16* const& t, u32 count0, u32 key','cache_entry* const& base, u16* t, u32 count, const u32& key','cache_entry* const& base, u16* const& t, const u32& count, const u32& key']
fs=[F,F.replace('u16* t, const u32& count','u16* t, u32 count'),F.replace('u16* t, const u32& count','u16* const& t, const u32& count'),F.replace('u16* t, const u32& count','u16* const& t, u32 count'),F.replace('u16* t, const u32& count, u32 key, u32* at) {','u16* t0, const u32& count, u32 key, u32* at) { u16* t = t0;')]
ms=['u32 m = used.count;','const u32 m = used.count;','u32 m = used.count + 0;','const u16& c = used.count; u32 m = c;','u32 m = this->used.count;']
cs=['m >= i','i <= m','(u32)i <= m','(u16)m >= i','(int)i <= (int)m','m + 1 > i']
for u in us:
  U1=U.replace('cache_entry* base, u16* t, u32 count, u32 key',u)
  pre=('u16* t = t0; ' if 't0' in u else '')+('u32 count = count0; ' if 'count0' in u else '')
  U1=U1.replace('u32 pos = 0;',pre+'u32 pos = 0;',1)
  for f in fs:
    for m in ms:
      A1=re.sub(r'u32 m = used\.count;',m,A)
      for c in cs:
        A2=re.sub(r'for \(u16 i = pos; [^;]*;','for (u16 i = pos; %s;'%c,A1)
        J.append((s.replace(U,U1).replace(F,f).replace(A,A2),(u,fs.index(f),m,c)))
random.seed(3); random.shuffle(J); J=J[:1100]
run('00c0463c','fn_00c0463c',J,['-O2'],6)
