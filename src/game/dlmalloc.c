/* dlmalloc 2.8.3 by Doug Lea (public domain), as built into the game: every function but malloc, which needs
   another number of declarations (see include/wkc2_dlmalloc_body.h). */
#include "wkc2_dlmalloc_body.h"

/* Stand-ins for the declarations of the headers the original included. */
extern int d0; extern int d1; extern int d2; extern int d3; extern int d4; extern int d5; extern int d6;
extern int d7; extern int d8; extern int d9; extern int d10; extern int d11; extern int d12; extern int d13;
extern int d14; extern int d15; extern int d16; extern int d17; extern int d18; extern int d19; extern int d20;
extern int d21; extern int d22; extern int d23; extern int d24; extern int d25; extern int d26; extern int d27;
extern int d28; extern int d29; extern int d30; extern int d31; extern int d32; extern int d33; extern int d34;
extern int d35; extern int d36; extern int d37; extern int d38; extern int d39; extern int d40; extern int d41;
extern int d42; extern int d43; extern int d44; extern int d45; extern int d46; extern int d47; extern int d48;
extern int d49; extern int d50; extern int d51; extern int d52; extern int d53; extern int d54; extern int d55;
extern int d56; extern int d57; extern int d58; extern int d59; extern int d60; extern int d61; extern int d62;
extern int d63; extern int d64; extern int d65; extern int d66; extern int d67; extern int d68; extern int d69;
extern int d70; extern int d71; extern int d72; extern int d73; extern int d74; extern int d75; extern int d76;
extern int d77; extern int d78; extern int d79; extern int d80; extern int d81; extern int d82; extern int d83;
extern int d84; extern int d85; extern int d86; extern int d87; extern int d88; extern int d89; extern int d90;
extern int d91; extern int d92; extern int d93; extern int d94; extern int d95; extern int d96; extern int d97;
extern int d98; extern int d99; extern int d100; extern int d101; extern int d102; extern int d103; extern int d104;
extern int d105; extern int d106; extern int d107; extern int d108; extern int d109; extern int d110; extern int d111;
extern int d112; extern int d113; extern int d114; extern int d115; extern int d116; extern int d117; extern int d118;
extern int d119; extern int d120; extern int d121; extern int d122; extern int d123; extern int d124; extern int d125;
extern int d126; extern int d127; extern int d128; extern int d129; extern int d130; extern int d131; extern int d132;
extern int d133; extern int d134; extern int d135; extern int d136; extern int d137; extern int d138; extern int d139;
extern int d140; extern int d141; extern int d142; extern int d143; extern int d144; extern int d145; extern int d146;
extern int d147; extern int d148; extern int d149; extern int d150; extern int d151; extern int d152; extern int d153;
extern int d154; extern int d155; extern int d156; extern int d157; extern int d158; extern int d159; extern int d160;
extern int d161; extern int d162; extern int d163; extern int d164; extern int d165; extern int d166; extern int d167;
extern int d168; extern int d169; extern int d170; extern int d171; extern int d172; extern int d173; extern int d174;
extern int d175; extern int d176; extern int d177; extern int d178; extern int d179; extern int d180; extern int d181;
extern int d182; extern int d183; extern int d184; extern int d185; extern int d186; extern int d187; extern int d188;
extern int d189; extern int d190; extern int d191; extern int d192; extern int d193; extern int d194; extern int d195;
extern int d196; extern int d197; extern int d198; extern int d199; extern int d200; extern int d201; extern int d202;
extern int d203; extern int d204; extern int d205; extern int d206; extern int d207; extern int d208; extern int d209;
extern int d210; extern int d211; extern int d212; extern int d213; extern int d214; extern int d215; extern int d216;
extern int d217; extern int d218; extern int d219; extern int d220; extern int d221; extern int d222; extern int d223;
extern int d224; extern int d225; extern int d226; extern int d227; extern int d228; extern int d229; extern int d230;
extern int d231; extern int d232; extern int d233; extern int d234; extern int d235; extern int d236; extern int d237;
extern int d238; extern int d239; extern int d240; extern int d241; extern int d242; extern int d243; extern int d244;
extern int d245; extern int d246; extern int d247; extern int d248; extern int d249; extern int d250; extern int d251;
extern int d252; extern int d253; extern int d254; extern int d255; extern int d256; extern int d257; extern int d258;
extern int d259; extern int d260; extern int d261; extern int d262; extern int d263; extern int d264; extern int d265;
extern int d266;
