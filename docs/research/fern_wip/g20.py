from gt import *
exec(open(S+'/g19.py').read().split("V('00dcd51c'")[0].split('from gt import *',1)[1])
H=H.replace('static inline hkpCollisionAgent* getNewAgent','struct LInput : hkpCollisionInput { u32 w[16]; }; struct PInput : hkpCollisionInput { u32 w[16]; }; struct hkBool { char v; hkBool() {} hkBool(bool b) { v = b; } operator bool() const { return v != 0; } };\nstatic inline hkpCollisionAgent* getNewAgent')
H=H.replace('struct hkpCdBodyPairCollector {','struct hkBool { char v; hkBool() {} hkBool(bool b) { v = b; } operator bool() const { return v != 0; } };\nstruct hkpCdBodyPairCollector {',1).replace(' struct hkBool { char v; hkBool() {} hkBool(bool b) { v = b; } operator bool() const { return v != 0; } };\nstatic',' \nstatic')
H0=H
d1=' virtual ~hkpFlagCdBodyPairCollector() {}'; d2=' virtual ~ClosestCollector() {}'; assert d1 in H and d2 in H
Hs=[H.replace(d1,'').replace(d2,'')]; Hs+=[Hs[0].replace('bool hit;','hkBool hit;'),Hs[0].replace('bool hit;','char hit;')]
Hl=[h.replace('normal.w = 3.40282e+38f;','sd(3.40282e+38f);').replace('Vec pos, normal;','Vec pos, normal; void sd(float d) { float* n = &normal.x; n[3] = d; }') for h in Hs]+[h.replace('normal.w = 3.40282e+38f;','normal.sw(3.40282e+38f);').replace('float x, y, z, w; }','float x, y, z, w; void sw(float f) { (&x)[3] = f; } }') for h in Hs]
V('00dcd51c',[h.replace('const hkpCollisionInput&, hkpCdPointCollector&, hkpCdPointCollector*)','const LInput&, hkpCdPointCollector&, hkpCdPointCollector*)').replace('struct hkpCollisionInput;','struct hkpCollisionInput; struct LInput;')+l.replace('const hkpCollisionInput&','const LInput&') for h in Hl]+[h+l for h in Hl],show=1500)
V('00dcdae4',[h.replace('const hkpCollisionInput&, hkResult&)','const PInput&, hkResult&)').replace('struct hkpCollisionInput;','struct hkpCollisionInput; struct PInput;')+x.replace('const hkpCollisionInput&','const PInput&') for h in Hs for x in P2],show=1500)
