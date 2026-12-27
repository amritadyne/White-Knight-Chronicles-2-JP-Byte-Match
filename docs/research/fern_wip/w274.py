import re,os
S=os.environ['S']
s=open(S+'/hkok/00da56d8.cpp').read()
i=s.index('struct Tf { hkV c[4]; void mul'); j=s.index('struct Ab {')
CB=s[i:j].replace('struct Tf { hkV c[4]; void mul','struct Tf { hkV c[4]; @{tc} void mul')
k=CB.index('extern const V4 g_0120e230;'); CB=CB[:k]
print('CB=%r'%CB)
print('ZV='+repr('static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } '))
