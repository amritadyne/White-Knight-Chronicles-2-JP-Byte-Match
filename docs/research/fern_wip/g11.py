from g9 import *
import sys
R='inline const hkpCollidable* hkpGetRootCollidable(const hkpCdBody* b) { while (b->parent) b = b->parent; return reinterpret_cast<const hkpCollidable*>(b); }\n'
z=['u32 i = c.getCollisionFilterInfo(key); return isCollisionEnabled(hkpGetRootCollidable(&a)->filterInfo, i);','return isCollisionEnabled(hkpGetRootCollidable(&a)->filterInfo, c.getCollisionFilterInfo(key));','const hkpCollidable* r = hkpGetRootCollidable(&a); return isCollisionEnabled(r->filterInfo, c.getCollisionFilterInfo(key));','u32 i = c.getCollisionFilterInfo(key); const hkpCollidable* r = hkpGetRootCollidable(&a); u32 j = r->filterInfo; return isCollisionEnabled(j, i);','u32 i = c.getCollisionFilterInfo(key); const hkpCdBody* r = &a; for (; r->parent; r = r->parent) {} return isCollisionEnabled(((const hkpCollidable*)r)->filterInfo, i);']
O=[HD+R+CI+BI+pre+F5%y for y in z for pre in ['',BO,F1,F1+F2,BO+F1+F2+F3%v3[0]+F4%v4[0]]]
if __name__=="__main__": V("00f2d330",O,show=300)
