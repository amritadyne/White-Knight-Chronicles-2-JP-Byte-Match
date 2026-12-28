from iu1 import *; from cds import *
ia=re.search(r'void ia\(int i, const T& v\) \{.*?\} \};',t).group(0)
IA=['void ia(int i, int c) { const int m = this->n, k = m + c; this->rv(k); T* s = this->d + i; T* e = this->d + i + c; for (int j = m - i - 1; j >= 0; j--) e[j] = s[j]; this->n = k; } };','void ia(int i, int c) { const int m = this->n, k = m + c; this->rv(k); cp(this->d + i + c, this->d + i, m - i); this->n = k; } static void cp(T* e, const T* s, int n) { for (int j = n - 1; j >= 0; j--) e[j] = s[j]; } };','void ia(int i, int c) { const int m = this->n; const int k = m + c, w = m - i; this->rv(k); cp(this->d + i + c, this->d + i, w); this->n = k; } static void cp(T* e, const T* s, int n) { for (int j = n - 1; j >= 0; j--) e[j] = s[j]; } };']
t=t.replace('ch.ia(rd, 0)','ch.ia(rd, 1)').replace(ia,IA[1]); ia=IA[1]
fv='extern "C" void rsf(void*, int, int) __asm__("fn_00c86700");\ntemplate <class T> struct Ar'; t=t.replace('template <class T> struct Ar',fv,1)
rv='rs(k < c2 ? c2 : k, sizeof(T))'; assert rv in t
sw=re.search(r'switch \(o->ty.*?default: break; \}',t).group(0)
SW=['int hs = 16; switch (o->ty & 0xf7) { case 1: out += 16; break; case 4: case 5: hs = 32; case 2: case 3: case 6: out = wrp(&w, o, out + hs); break; default: break; }','int hs; switch (o->ty & 0xf7) { case 1: out += 16; break; case 4: case 5: hs = 32; goto L; case 2: case 3: case 6: hs = 16; L: out = wrp(&w, o, out + hs); break; default: break; }',
'switch (o->ty & 0xf7) { case 1: out += 16; break; case 2: case 3: case 6: { char* q = out + 16; out = wrp(&w, o, q); break; } case 4: case 5: { char* q = out + 32; out = wrp(&w, o, q); break; } default: break; }',
'{ int hs; switch (o->ty & 0xf7) { case 2: case 3: case 6: hs = 16; break; case 4: case 5: hs = 32; break; case 1: hs = 0; break; default: hs = -1; } if (hs > 0) out = wrp(&w, o, out + hs); else if (hs == 0) out += 16; }']
hd=t[t.index('  Ck* src = ch[0]; Ck* dst'):t.index('  for (;;)')]
HD=['  Ck* src = ch[0]; char* end = src->en(); Ck* dst = new Ck; char* in = src->bg(); int rd = 1, wr = 0; Ck* sp = 0; char* beg = dst->bg(); char* out = beg;\n','  Ck* src = ch[0]; const int len = src->m_0; Ck* dst = new Ck; char* in = src->bg(); char* end = (char*)src + (len + 16); int rd = 1, wr = 0; Ck* sp = 0; char* beg = dst->bg(); char* out = beg;\n','  int rd = 0, wr = 0; Ck* sp = 0; Ck* src = ch[rd++]; char* in = src->bg(); char* end = src->en(); Ck* dst = new Ck; char* beg = dst->bg(); char* out = beg;\n']
HD+=[x.replace('Ck* dst = new Ck;','Ck* dst = nk();') for x in HD]
t=t.replace('extern "C" void fn_00e7ca30(','static inline Ck* nk() { Ck* p = (Ck*)TM->gt(11, 32); p->m_0 = 0; return p; }\nextern "C" void fn_00e7ca30(')
cq=re.search(r'static inline void cq.*?\n',t).group(0)
CQ=['static inline void cq(void* d, const void* s, int n) { V4* a = (V4*)d; const V4* b = (const V4*)s; for (int i = 0; i < n; i++) a[i] = b[i]; }\n','static inline void cq(void* d, const void* s, int n) { V4* a = (V4*)d; const V4* b = (const V4*)s; do { *a++ = *b++; n--; } while (n > 0); }\n','static inline void cq(void* d, const void* s, int n) { V4* a = (V4*)d; const V4* b = (const V4*)s; for (int i = n - 1; i >= 0; i--) { *a++ = *b++; } }\n','static inline void cq(void* d, const void* s, int n) { V4* a = (V4*)d; const V4* b = (const V4*)s; int i = n - 1; do { *a++ = *b++; } while (--i >= 0); }\n']
e1='if (((At*)in)->sz + (out - beg) > 416) { dst->m_0 = out - beg;'
E1=['const int z = out - beg; if (((At*)in)->sz + z > 416) { dst->m_0 = z;','const int z = out - beg; if (z + ((At*)in)->sz > 416) { dst->m_0 = z;']
fi='dst->m_0 = out - beg; ch.ss(wr + 1);'; FI=['{ const int k = wr + 1; dst->m_0 = out - beg; ch.ss(k); }']
ns='if (!sp) sp = new Ck; dst = sp;'; NS=['if (!sp) sp = nk(); dst = sp;','if (sp == 0) { sp = nk(); } dst = sp;']
en='end = src->en(); }'; EN=['end = (char*)src + (src->m_0 + 16); }','{ const int l = src->m_0; end = (char*)src + (l + 16); } }']
if __name__=='__main__':
  s=cds('00e7ca30',t,[('ia',ia,[IA[0],IA[2]]),('rv',rv,['rsf(this, k < c2 ? c2 : k, sizeof(T))']),('sw',sw,SW),('hd',hd,HD),('cq',cq,CQ),('e1',e1,E1),('fi',fi,FI),('ns',ns,NS),('en',en,EN)],secs=95,out='hp/iu2'); show(s,w=170)
