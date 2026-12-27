import os
s=open(os.environ['S']+'/u2/qx7.py').read()
s=s.replace("(u8)d->m_22 * 16)","((d->m_22 << 4) & 0xff0))").replace("(d->m_22 & 255) * 16)","((d->m_22 & 255) << 4))").replace("At* a = (At*)((char*)(d + 1)","char* a0 = (char*)d + 32; At* a = (At*)(a0")
s=s.replace("for (u32 j = 0; j < n; j++) { switch (a[j].k)","for (u32 j = 0; j < n; j++, a++) { switch (a->k)").replace("j < n; j++) { u16 k = a[j].k","j < n; j++, a++) { u16 k = a->k")
s=s.replace("'u32 n = d->m_20; char* a0","'u32 n = d->m_20; char* a0")
exec(s)
