from alt import *
s=open(S+'/keep/hz_00aa6dcc.cpp').read(); i=s.index('u16* q'); j=s.index(' fn_00a91634(); }',i); V=[]
B=['u16* q = p + 1; u16* r = p + 2; %s v = ((%s)*r << 32 | *p) | (*q << 16 | (%s)1 << n); %s'%(a,b,c,w) for a in ('s64','u64') for b in ('s64','u64') for c in ('s64','u64') for w in ('*p = v; *q = v >> 16; *r = v >> 32;','p[0] = v; p[1] = v >> 16; p[2] = v >> 32;')]
B+=['u64 v = ((u64)p[2] << 32 | p[0]) | (p[1] << 16 | (u64)1 << n); u16* q = p + 1; u16* r = p + 2; *p = v; *q = v >> 16; *r = v >> 32;',
 'u16* a = p; u16* q = a + 1; u16* r = a + 2; u64 v = ((u64)*r << 32 | *a) | (*q << 16 | (u64)1 << n); *a = v; *q = v >> 16; *r = v >> 32;']
for b in B: V.append(s[:i]+b+s[j:])
C=[]
for sg in ('F3* t','void* t','u32 t'):
 b='u16* p = (u16*)t; '+B[-3]
 C.append((s[:i]+b+s[j:]).replace('u16* p, int n',sg+', int n').replace('Z1fPti',{'F':'Z1fP2F3i','v':'Z1fPvi','u':'Z1fji'}[sg[0]]).replace('static inline u64 g48','struct F3 { u16 a, b, c; };\nstatic inline u64 g48',1))
b='u64 v = ((u64)p->c << 32 | p->a) | (p->b << 16 | (u64)1 << n); p->a = v; p->b = v >> 16; p->c = v >> 32;'
C.append((s[:i]+b+s[j:]).replace('u16* p, int n','F3* p, int n').replace('Z1fPti','Z1fP2F3i').replace('static inline u64 g48','struct F3 { u16 a, b, c; };\nstatic inline u64 g48',1))
C.append((s[:i]+'u16* q = &p->b; u16* r = &p->c; u64 v = ((u64)*r << 32 | p->a) | (*q << 16 | (u64)1 << n); p->a = v; *q = v >> 16; *r = v >> 32;'+s[j:]).replace('u16* p, int n','F3* p, int n').replace('Z1fPti','Z1fP2F3i').replace('static inline u64 g48','struct F3 { u16 a, b, c; };\nstatic inline u64 g48',1))
V+=C; V=[re.sub(r'static inline u64 g48.*\n.*s48.*\n','',v) for v in V]
V+=[v.replace('int n)','u32 n)').replace('i 00aa6dcc','j 00aa6dcc') for v in V[:2]]
r,D=bat.score('00aa6dcc',V,fl=['-O2']); print(r)
run('00aa6dcc',V[:23],500)
