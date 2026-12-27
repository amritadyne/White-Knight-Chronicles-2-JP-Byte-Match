from alt2 import R
R('00f7c2a8',[('p[n] = v; }',['p[n].m_bool = v; }','((char*)p)[n] = v; }','*(char*)((u32)n + (u32)p) = v; }']),('p[n] = true;',['*(n + p) = true;','*(hkBool*)((u32)n + (u32)p) = true;','n[p] = true;'])])
R('00f7c2a8',[('p[n] = v; }',['c = v; }','c.m_bool = v; }']),('p[n] = true;',['hkBool& c = p[n]; c = true;','hkBool& c = *(hkBool*)((u32)n + (u32)p); c = true;'])])
R('00c93cb0',[('bool fw_gd',['En1 fw_gd']),('bool CL::',['En1 CL::']),('bool f(',['En1 f(']),('return 1;',['return E11;']),('return 0;',['return E10;']),('struct St {',['enum En1 { E10, E11 }; struct St {'])])
R('00df71d0',[('fn_00df2b80(u32 e)',['fn_00df2b80(u64 e)','fn_00df2b80(En* e)']),('fn_00df2d68(u32 e)',['fn_00df2d68(u64 e)','fn_00df2d68(En* e)']),('Wo& w, u32 e)',['Wo& w, u64 e)','Wo& w, En* e)']),('(u32)this',['this','(u64)this','(u64)(u32)this'])])
R('00c8b000',[('fw_sl(u32 a_, const hkV& b, float t)',['fw_sl(u32 a_, const hkV& b, const float t)','fw_sl(u32 a_, const hkV& b, const float& t)','fw_sl(u32 a_, hkV b, float t)','fw_sl(const u32& a_, const hkV& b, const float& t)','fw_sl(const u32& a_, const hkV& b, float t)'])])
R('00c93958',[('const void* c =',['u32 c =','const u64 c =','int c =']),('const void* m_20;',['u32 m_20;','int m_20;']),('m_20 = c',['m_20 = (u32)c','m_20 = (const void*)(u32)c','m_20 = (int)c'])])
