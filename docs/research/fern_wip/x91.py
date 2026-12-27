from alt2 import R
G='char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)m_28 < (u32)e) return (char*)al(n); m_16 = e; return r; }'
GG=['char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)e <= (u32)m_28) { m_16 = e; return r; } return (char*)al(n); }','char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)m_28 < (u32)e) r = (char*)al(n); else m_16 = e; return r; }','char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)e <= (u32)m_28) m_16 = e; else r = (char*)al(n); return r; }']
C='T* q = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); this->d = q; s = q; this->c = k | 0x80000000;'
CC=['s = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); this->d = s; this->c = k | 0x80000000;','this->d = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); s = this->d; this->c = k | 0x80000000;','T* q = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); this->c = k | 0x80000000; this->d = q; s = q;','T* q = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); s = q; this->c = k | 0x80000000; this->d = q;','Tm* t = tls_m; T* q = (T*)t->gt((k * sizeof(T) + 16) & ~15); s = q; this->d = q; this->c = k | 0x80000000;','T* q = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); this->d = q; this->c = 0x80000000 | k; s = q;']
RL='void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); }'
RR=['void rl(void* p) { char* b = m_24; m_16 = (char*)p; if ((int)b == (int)p) fr(b); }','void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(p); }']
R('00e4223c',[(G,GG),(C,CC),(RL,RR)],show=700)
R('00f54d0c',[(G,GG),(C,CC),('for (int i = 0; i < n; i++) { Vi* v = m_8[i];',['for (int i = 0; i < n; i++) { Vi* v = ar[i];']),('const int n = m_8.m_size;',['hkArray<Vi*>& ar = m_8; const int n = ar.m_size;'])],show=700)
R('00f7cc68',[(G,GG),(C,CC),(RL,RR)],show=1200)
