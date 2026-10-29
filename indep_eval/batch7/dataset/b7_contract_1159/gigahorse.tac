// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1159
// Public functions (17):
//   allowance(address,address)  [0xdd62ed3e]
//   allowed(address,address)  [0x5c658165]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transfer(address,uint256,bytes)  [0xbe45fd62]
//   transfer(address,uint256,bytes,string)  [0xf6368f8a]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (1):
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xa89ac]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x9dfac: v9dfac(0xa89ac) = CONST 
    0x9dfcc: JUMPI v9dfac(0xa89ac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xa93ac]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x9e9ac: v9e9ac(0xa93ac) = CONST 
    0x9e9cc: JUMPI v9e9ac(0xa93ac), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xa9dac]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x9f3ac: v9f3ac(0xa9dac) = CONST 
    0x9f3cc: JUMPI v9f3ac(0xa9dac), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xaa7ac]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x9fdac: v9fdac(0xaa7ac) = CONST 
    0x9fdcc: JUMPI v9fdac(0xaa7ac), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xab1ac]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0xa07ac: va07ac(0xab1ac) = CONST 
    0xa07cc: JUMPI va07ac(0xab1ac), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xabbac]
    =================================
    0x63: v63(0x27e235e3) = CONST 
    0x68: v68 = EQ v63(0x27e235e3), v35
    0xa11ac: va11ac(0xabbac) = CONST 
    0xa11cc: JUMPI va11ac(0xabbac), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xac5ac]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0xa1bac: va1bac(0xac5ac) = CONST 
    0xa1bcc: JUMPI va1bac(0xac5ac), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0xacfac]
    =================================
    0x79: v79(0x5c658165) = CONST 
    0x7e: v7e = EQ v79(0x5c658165), v35
    0xa25ac: va25ac(0xacfac) = CONST 
    0xa25cc: JUMPI va25ac(0xacfac), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0xad9ac]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0xa2fac: va2fac(0xad9ac) = CONST 
    0xa2fcc: JUMPI va2fac(0xad9ac), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0xae3ac]
    =================================
    0x8f: v8f(0x8da5cb5b) = CONST 
    0x94: v94 = EQ v8f(0x8da5cb5b), v35
    0xa39ac: va39ac(0xae3ac) = CONST 
    0xa39cc: JUMPI va39ac(0xae3ac), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0xaedac]
    =================================
    0x9a: v9a(0x95d89b41) = CONST 
    0x9f: v9f = EQ v9a(0x95d89b41), v35
    0xa43ac: va43ac(0xaedac) = CONST 
    0xa43cc: JUMPI va43ac(0xaedac), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0xaf7ac]
    =================================
    0xa5: va5(0xa9059cbb) = CONST 
    0xaa: vaa = EQ va5(0xa9059cbb), v35
    0xa4dac: va4dac(0xaf7ac) = CONST 
    0xa4dcc: JUMPI va4dac(0xaf7ac), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0xb01ac]
    =================================
    0xb0: vb0(0xbe45fd62) = CONST 
    0xb5: vb5 = EQ vb0(0xbe45fd62), v35
    0xa57ac: va57ac(0xb01ac) = CONST 
    0xa57cc: JUMPI va57ac(0xb01ac), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0xb0bac]
    =================================
    0xbb: vbb(0xcae9ca51) = CONST 
    0xc0: vc0 = EQ vbb(0xcae9ca51), v35
    0xa61ac: va61ac(0xb0bac) = CONST 
    0xa61cc: JUMPI va61ac(0xb0bac), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0xb15ac]
    =================================
    0xc6: vc6(0xdd62ed3e) = CONST 
    0xcb: vcb = EQ vc6(0xdd62ed3e), v35
    0xa6bac: va6bac(0xb15ac) = CONST 
    0xa6bcc: JUMPI va6bac(0xb15ac), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0xb1fac]
    =================================
    0xd1: vd1(0xf2fde38b) = CONST 
    0xd6: vd6 = EQ vd1(0xf2fde38b), v35
    0xa75ac: va75ac(0xb1fac) = CONST 
    0xa75cc: JUMPI va75ac(0xb1fac), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xa89ac, 0xb29ac]
    =================================
    0xdc: vdc(0xf6368f8a) = CONST 
    0xe1: ve1 = EQ vdc(0xf6368f8a), v35
    0xa7fac: va7fac(0xb29ac) = CONST 
    0xa7fcc: JUMPI va7fac(0xb29ac), ve1

    Begin block 0xa89ac
    prev=[0x0, 0xdb], succ=[]
    =================================
    0xa89cc: va89cc(0xe6) = CONST 
    0xa89ec: CALLPRIVATE va89cc(0xe6)

    Begin block 0xb29ac
    prev=[0xdb], succ=[]
    =================================
    0xb29cc: vb29cc(0x6c6) = CONST 
    0xb29ec: CALLPRIVATE vb29cc(0x6c6)

    Begin block 0xb1fac
    prev=[0xd0], succ=[]
    =================================
    0xb1fcc: vb1fcc(0x68d) = CONST 
    0xb1fec: CALLPRIVATE vb1fcc(0x68d)

    Begin block 0xb15ac
    prev=[0xc5], succ=[]
    =================================
    0xb15cc: vb15cc(0x621) = CONST 
    0xb15ec: CALLPRIVATE vb15cc(0x621)

    Begin block 0xb0bac
    prev=[0xba], succ=[]
    =================================
    0xb0bcc: vb0bcc(0x584) = CONST 
    0xb0bec: CALLPRIVATE vb0bcc(0x584)

    Begin block 0xb01ac
    prev=[0xaf], succ=[]
    =================================
    0xb01cc: vb01cc(0x4e7) = CONST 
    0xb01ec: CALLPRIVATE vb01cc(0x4e7)

    Begin block 0xaf7ac
    prev=[0xa4], succ=[]
    =================================
    0xaf7cc: vaf7cc(0x48d) = CONST 
    0xaf7ec: CALLPRIVATE vaf7cc(0x48d)

    Begin block 0xaedac
    prev=[0x99], succ=[]
    =================================
    0xaedcc: vaedcc(0x3ff) = CONST 
    0xaedec: CALLPRIVATE vaedcc(0x3ff)

    Begin block 0xae3ac
    prev=[0x8e], succ=[]
    =================================
    0xae3cc: vae3cc(0x3aa) = CONST 
    0xae3ec: CALLPRIVATE vae3cc(0x3aa)

    Begin block 0xad9ac
    prev=[0x83], succ=[]
    =================================
    0xad9cc: vad9cc(0x35d) = CONST 
    0xad9ec: CALLPRIVATE vad9cc(0x35d)

    Begin block 0xacfac
    prev=[0x78], succ=[]
    =================================
    0xacfcc: vacfcc(0x2f1) = CONST 
    0xacfec: CALLPRIVATE vacfcc(0x2f1)

    Begin block 0xac5ac
    prev=[0x6d], succ=[]
    =================================
    0xac5cc: vac5cc(0x2c2) = CONST 
    0xac5ec: CALLPRIVATE vac5cc(0x2c2)

    Begin block 0xabbac
    prev=[0x62], succ=[]
    =================================
    0xabbcc: vabbcc(0x275) = CONST 
    0xabbec: CALLPRIVATE vabbcc(0x275)

    Begin block 0xab1ac
    prev=[0x57], succ=[]
    =================================
    0xab1cc: vab1cc(0x1fc) = CONST 
    0xab1ec: CALLPRIVATE vab1cc(0x1fc)

    Begin block 0xaa7ac
    prev=[0x4c], succ=[]
    =================================
    0xaa7cc: vaa7cc(0x1d3) = CONST 
    0xaa7ec: CALLPRIVATE vaa7cc(0x1d3)

    Begin block 0xa9dac
    prev=[0x41], succ=[]
    =================================
    0xa9dcc: va9dcc(0x179) = CONST 
    0xa9dec: CALLPRIVATE va9dcc(0x179)

    Begin block 0xa93ac
    prev=[0xd], succ=[]
    =================================
    0xa93cc: va93cc(0xeb) = CONST 
    0xa93ec: CALLPRIVATE va93cc(0xeb)

}

function 0x10d2(v10d2arg0, v10d2arg1, v10d2arg2, v10d2arg3) private {
    Begin block 0x10d2
    prev=[], succ=[0x1588]
    =================================
    0x10d3: v10d3(0x0) = CONST 
    0x10d5: v10d5(0x10dc) = CONST 
    0x10d8: v10d8(0x1588) = CONST 
    0x10db: JUMP v10d8(0x1588)

    Begin block 0x1588
    prev=[0x10d2], succ=[0x10dc]
    =================================
    0x1589: v1589(0x20) = CONST 
    0x158b: v158b(0x40) = CONST 
    0x158d: v158d = MLOAD v158b(0x40)
    0x1590: v1590 = ADD v158d, v1589(0x20)
    0x1591: v1591(0x40) = CONST 
    0x1593: MSTORE v1591(0x40), v1590
    0x1595: v1595(0x0) = CONST 
    0x1598: MSTORE v158d, v1595(0x0)
    0x159b: JUMP v10d5(0x10dc)

    Begin block 0x10dc
    prev=[0x1588], succ=[0x10fb]
    =================================
    0x10dd: v10dd(0x10fb) = CONST 
    0x10e4: v10e4(0x0) = CONST 
    0x10e6: v10e6(0x20) = CONST 
    0x10e8: v10e8(0x40) = CONST 
    0x10ea: v10ea = MLOAD v10e8(0x40)
    0x10ed: v10ed = ADD v10ea, v10e6(0x20)
    0x10ee: v10ee(0x40) = CONST 
    0x10f0: MSTORE v10ee(0x40), v10ed
    0x10f2: v10f2(0x0) = CONST 
    0x10f5: MSTORE v10ea, v10f2(0x0)
    0x10f7: v10f7(0x1130) = CONST 
    0x10fa: v10fa_0 = CALLPRIVATE v10f7(0x1130), v10ea, v10e4(0x0), v158d, v10d2arg0, v10d2arg1, v10d2arg2, v10dd(0x10fb)

    Begin block 0x10fb
    prev=[0x10dc], succ=[]
    =================================
    0x1104: RETURNPRIVATE v10d2arg3, v10fa_0

}

function 0x1105(v1105arg0, v1105arg1, v1105arg2, v1105arg3, v1105arg4) private {
    Begin block 0x1105
    prev=[], succ=[0x1126]
    =================================
    0x1106: v1106(0x0) = CONST 
    0x1108: v1108(0x1126) = CONST 
    0x110f: v110f(0x0) = CONST 
    0x1111: v1111(0x20) = CONST 
    0x1113: v1113(0x40) = CONST 
    0x1115: v1115 = MLOAD v1113(0x40)
    0x1118: v1118 = ADD v1115, v1111(0x20)
    0x1119: v1119(0x40) = CONST 
    0x111b: MSTORE v1119(0x40), v1118
    0x111d: v111d(0x0) = CONST 
    0x1120: MSTORE v1115, v111d(0x0)
    0x1122: v1122(0x1130) = CONST 
    0x1125: v1125_0 = CALLPRIVATE v1122(0x1130), v1115, v110f(0x0), v1105arg0, v1105arg1, v1105arg2, v1105arg3, v1108(0x1126)

    Begin block 0x1126
    prev=[0x1105], succ=[]
    =================================
    0x112f: RETURNPRIVATE v1105arg4, v1125_0

}

function 0x1130(v1130arg0, v1130arg1, v1130arg2, v1130arg3, v1130arg4, v1130arg5, v1130arg6) private {
    Begin block 0x1130
    prev=[], succ=[0x1140]
    =================================
    0x1131: v1131(0x0) = CONST 
    0x1134: v1134(0x0) = CONST 
    0x1136: v1136(0x1140) = CONST 
    0x113c: v113c(0xee3) = CONST 
    0x113f: v113f_0 = CALLPRIVATE v113c(0xee3), v1130arg3, v1130arg4, v1130arg5, v1136(0x1140)

    Begin block 0x1140
    prev=[0x1130], succ=[0x1149, 0x28c72]
    =================================
    0x1144: v1144 = ISZERO v113f_0
    0x1145: v1145(0x28c72) = CONST 
    0x1148: JUMPI v1145(0x28c72), v1144

    Begin block 0x1149
    prev=[0x1140], succ=[0x1575]
    =================================
    0x1149: v1149(0x1151) = CONST 
    0x114d: v114d(0x1575) = CONST 
    0x1150: JUMP v114d(0x1575)

    Begin block 0x1575
    prev=[0x1149], succ=[0x1151]
    =================================
    0x1576: v1576(0x0) = CONST 
    0x157a: v157a = EXTCODESIZE v1130arg4
    0x157d: v157d(0x0) = CONST 
    0x1580: v1580 = GT v157a, v157d(0x0)
    0x1587: JUMP v1149(0x1151)

    Begin block 0x1151
    prev=[0x1575], succ=[0x1157, 0x1414]
    =================================
    0x1152: v1152 = ISZERO v1580
    0x1153: v1153(0x1414) = CONST 
    0x1156: JUMPI v1153(0x1414), v1152

    Begin block 0x1157
    prev=[0x1151], succ=[0x1160, 0x12ef]
    =================================
    0x115b: v115b = ISZERO v1130arg1
    0x115c: v115c(0x12ef) = CONST 
    0x115f: JUMPI v115c(0x12ef), v115b

    Begin block 0x1160
    prev=[0x1157], succ=[0x118d]
    =================================
    0x1160: v1160(0x1) = CONST 
    0x1162: v1162(0x0) = ISZERO v1160(0x1)
    0x1163: v1163(0x1) = ISZERO v1162(0x0)
    0x1165: v1165(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117a: v117a = AND v1165(0xffffffffffffffffffffffffffffffffffffffff), v1130arg4
    0x117b: v117b(0x0) = CONST 
    0x117e: v117e(0x40) = CONST 
    0x1180: v1180 = MLOAD v117e(0x40)
    0x1184: v1184 = MLOAD v1130arg0
    0x1186: v1186(0x20) = CONST 
    0x1188: v1188 = ADD v1186(0x20), v1130arg0
    0xb7ae: vb7ae(0x118d) = CONST 
    0xb7ce: JUMP vb7ae(0x118d)

    Begin block 0x118d
    prev=[0x1160, 0x1198], succ=[0x1198, 0x11b2]
    =================================
    0x118d_0x2: v118d_2 = PHI v1184, v11ab
    0x118e: v118e(0x20) = CONST 
    0x1191: v1191 = LT v118d_2, v118e(0x20)
    0x1192: v1192 = ISZERO v1191
    0x1193: v1193 = ISZERO v1192
    0x1194: v1194(0x11b2) = CONST 
    0x1197: JUMPI v1194(0x11b2), v1193

    Begin block 0x1198
    prev=[0x118d], succ=[0x118d]
    =================================
    0x1198_0x0: v1198_0 = PHI v1188, v11a5
    0x1198_0x1: v1198_1 = PHI v1180, v119f
    0x1198_0x2: v1198_2 = PHI v1184, v11ab
    0x1199: v1199 = MLOAD v1198_0
    0x119b: MSTORE v1198_1, v1199
    0x119c: v119c(0x20) = CONST 
    0x119f: v119f = ADD v1198_1, v119c(0x20)
    0x11a2: v11a2(0x20) = CONST 
    0x11a5: v11a5 = ADD v1198_0, v11a2(0x20)
    0x11a8: v11a8(0x20) = CONST 
    0x11ab: v11ab = SUB v1198_2, v11a8(0x20)
    0x11ae: v11ae(0x118d) = CONST 
    0x11b1: JUMP v11ae(0x118d)

    Begin block 0x11b2
    prev=[0x118d], succ=[0x1278]
    =================================
    0x11b2_0x0: v11b2_0 = PHI v1188, v11a5
    0x11b2_0x1: v11b2_1 = PHI v1180, v119f
    0x11b2_0x2: v11b2_2 = PHI v1184, v11ab
    0x11b3: v11b3(0x1) = CONST 
    0x11b6: v11b6(0x20) = CONST 
    0x11b8: v11b8 = SUB v11b6(0x20), v11b2_2
    0x11b9: v11b9(0x100) = CONST 
    0x11bc: v11bc = EXP v11b9(0x100), v11b8
    0x11bd: v11bd = SUB v11bc, v11b3(0x1)
    0x11bf: v11bf = NOT v11bd
    0x11c1: v11c1 = MLOAD v11b2_0
    0x11c2: v11c2 = AND v11c1, v11bf
    0x11c5: v11c5 = MLOAD v11b2_1
    0x11c6: v11c6 = AND v11c5, v11bd
    0x11c9: v11c9 = OR v11c2, v11c6
    0x11cb: MSTORE v11b2_1, v11c9
    0x11d4: v11d4 = ADD v1184, v1180
    0x11d8: v11d8(0x40) = CONST 
    0x11da: v11da = MLOAD v11d8(0x40)
    0x11dd: v11dd = SUB v11d4, v11da
    0x11df: v11df = SHA3 v11da, v11dd
    0x11e0: v11e0(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11ff: v11ff = DIV v11df, v11e0(0x100000000000000000000000000000000000000000000000000000000)
    0x1204: v1204(0x40) = CONST 
    0x1206: v1206 = MLOAD v1204(0x40)
    0x1208: v1208(0xffffffff) = CONST 
    0x120d: v120d = AND v1208(0xffffffff), v11ff
    0x120e: v120e(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x122c: v122c = MUL v120e(0x100000000000000000000000000000000000000000000000000000000), v120d
    0x122e: MSTORE v1206, v122c
    0x122f: v122f(0x4) = CONST 
    0x1231: v1231 = ADD v122f(0x4), v1206
    0x1234: v1234(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1249: v1249 = AND v1234(0xffffffffffffffffffffffffffffffffffffffff), v1130arg5
    0x124a: v124a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125f: v125f = AND v124a(0xffffffffffffffffffffffffffffffffffffffff), v1249
    0x1261: MSTORE v1231, v125f
    0x1262: v1262(0x20) = CONST 
    0x1264: v1264 = ADD v1262(0x20), v1231
    0x1267: MSTORE v1264, v1130arg3
    0x1268: v1268(0x20) = CONST 
    0x126a: v126a = ADD v1268(0x20), v1264
    0x126d: v126d = MLOAD v1130arg2
    0x126f: v126f(0x20) = CONST 
    0x1271: v1271 = ADD v126f(0x20), v1130arg2
    0x1276: v1276(0x0) = CONST 
    0xc1ae: vc1ae(0x1278) = CONST 
    0xc1ce: JUMP vc1ae(0x1278)

    Begin block 0x1278
    prev=[0x11b2, 0x1281], succ=[0x1281, 0x1293]
    =================================
    0x1278_0x0: v1278_0 = PHI v1276(0x0), v128c
    0x127b: v127b = LT v1278_0, v126d
    0x127c: v127c = ISZERO v127b
    0x127d: v127d(0x1293) = CONST 
    0x1280: JUMPI v127d(0x1293), v127c

    Begin block 0x1281
    prev=[0x1278], succ=[0x1278]
    =================================
    0x1281_0x0: v1281_0 = PHI v1276(0x0), v128c
    0x1283: v1283 = ADD v1271, v1281_0
    0x1284: v1284 = MLOAD v1283
    0x1287: v1287 = ADD v126a, v1281_0
    0x1288: MSTORE v1287, v1284
    0x1289: v1289(0x20) = CONST 
    0x128c: v128c = ADD v1281_0, v1289(0x20)
    0x128f: v128f(0x1278) = CONST 
    0x1292: JUMP v128f(0x1278)

    Begin block 0x1293
    prev=[0x1278], succ=[0x12a7, 0x12c0]
    =================================
    0x129c: v129c = ADD v126d, v126a
    0x129e: v129e(0x1f) = CONST 
    0x12a0: v12a0 = AND v129e(0x1f), v126d
    0x12a2: v12a2 = ISZERO v12a0
    0x12a3: v12a3(0x12c0) = CONST 
    0x12a6: JUMPI v12a3(0x12c0), v12a2

    Begin block 0x12a7
    prev=[0x1293], succ=[0x12c0]
    =================================
    0x12a9: v12a9 = SUB v129c, v12a0
    0x12ab: v12ab = MLOAD v12a9
    0x12ac: v12ac(0x1) = CONST 
    0x12af: v12af(0x20) = CONST 
    0x12b1: v12b1 = SUB v12af(0x20), v12a0
    0x12b2: v12b2(0x100) = CONST 
    0x12b5: v12b5 = EXP v12b2(0x100), v12b1
    0x12b6: v12b6 = SUB v12b5, v12ac(0x1)
    0x12b7: v12b7 = NOT v12b6
    0x12b8: v12b8 = AND v12b7, v12ab
    0x12ba: MSTORE v12a9, v12b8
    0x12bb: v12bb(0x20) = CONST 
    0x12bd: v12bd = ADD v12bb(0x20), v12a9
    0xcbae: vcbae(0x12c0) = CONST 
    0xcbce: JUMP vcbae(0x12c0)

    Begin block 0x12c0
    prev=[0x1293, 0x12a7], succ=[0x12e6, 0x12ea]
    =================================
    0x12c0_0x1: v12c0_1 = PHI v129c, v12bd
    0x12c7: v12c7(0x0) = CONST 
    0x12c9: v12c9(0x40) = CONST 
    0x12cb: v12cb = MLOAD v12c9(0x40)
    0x12ce: v12ce = SUB v12c0_1, v12cb
    0x12d2: v12d2(0x8796) = CONST 
    0x12d5: v12d5 = GAS 
    0x12d6: v12d6 = SUB v12d5, v12d2(0x8796)
    0x12d7: v12d7 = CALL v12d6, v117a, v117b(0x0), v12cb, v12ce, v12cb, v12c7(0x0)
    0x12dd: v12dd = ISZERO v12d7
    0x12de: v12de = ISZERO v12dd
    0x12df: v12df = EQ v12de, v1163(0x1)
    0x12e0: v12e0 = ISZERO v12df
    0x12e1: v12e1 = ISZERO v12e0
    0x12e2: v12e2(0x12ea) = CONST 
    0x12e5: JUMPI v12e2(0x12ea), v12e1

    Begin block 0x12e6
    prev=[0x12c0], succ=[]
    =================================
    0x12e6: v12e6(0x0) = CONST 
    0x12e9: REVERT v12e6(0x0), v12e6(0x0)

    Begin block 0x12ea
    prev=[0x12c0], succ=[0x1413]
    =================================
    0x12eb: v12eb(0x1413) = CONST 
    0x12ee: JUMP v12eb(0x1413)

    Begin block 0x1413
    prev=[0x12ea, 0x140f], succ=[0x1414]
    =================================
    0xf3ae: vf3ae(0x1414) = CONST 
    0xf3ce: JUMP vf3ae(0x1414)

    Begin block 0x1414
    prev=[0x1151, 0x1413], succ=[0x1490]
    =================================
    0x1416: v1416(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142b: v142b = AND v1416(0xffffffffffffffffffffffffffffffffffffffff), v1130arg4
    0x142d: v142d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1442: v1442 = AND v142d(0xffffffffffffffffffffffffffffffffffffffff), v1130arg5
    0x1443: v1443(0xe19260aff97b920c7df27010903aeb9c8d2be5d310a2c67824cf3f15396e4c16) = CONST 
    0x1466: v1466(0x40) = CONST 
    0x1468: v1468 = MLOAD v1466(0x40)
    0x146c: MSTORE v1468, v1130arg3
    0x146d: v146d(0x20) = CONST 
    0x146f: v146f = ADD v146d(0x20), v1468
    0x1471: v1471(0x20) = CONST 
    0x1473: v1473 = ADD v1471(0x20), v146f
    0x1476: v1476 = SUB v1473, v1468
    0x1478: MSTORE v146f, v1476
    0x147c: v147c = MLOAD v1130arg2
    0x147e: MSTORE v1473, v147c
    0x147f: v147f(0x20) = CONST 
    0x1481: v1481 = ADD v147f(0x20), v1473
    0x1485: v1485 = MLOAD v1130arg2
    0x1487: v1487(0x20) = CONST 
    0x1489: v1489 = ADD v1487(0x20), v1130arg2
    0x148e: v148e(0x0) = CONST 
    0xfdae: vfdae(0x1490) = CONST 
    0xfdce: JUMP vfdae(0x1490)

    Begin block 0x1490
    prev=[0x1414, 0x1499], succ=[0x1499, 0x14ab]
    =================================
    0x1490_0x0: v1490_0 = PHI v148e(0x0), v14a4
    0x1493: v1493 = LT v1490_0, v1485
    0x1494: v1494 = ISZERO v1493
    0x1495: v1495(0x14ab) = CONST 
    0x1498: JUMPI v1495(0x14ab), v1494

    Begin block 0x1499
    prev=[0x1490], succ=[0x1490]
    =================================
    0x1499_0x0: v1499_0 = PHI v148e(0x0), v14a4
    0x149b: v149b = ADD v1489, v1499_0
    0x149c: v149c = MLOAD v149b
    0x149f: v149f = ADD v1481, v1499_0
    0x14a0: MSTORE v149f, v149c
    0x14a1: v14a1(0x20) = CONST 
    0x14a4: v14a4 = ADD v1499_0, v14a1(0x20)
    0x14a7: v14a7(0x1490) = CONST 
    0x14aa: JUMP v14a7(0x1490)

    Begin block 0x14ab
    prev=[0x1490], succ=[0x14bf, 0x28ca0]
    =================================
    0x14b4: v14b4 = ADD v1485, v1481
    0x14b6: v14b6(0x1f) = CONST 
    0x14b8: v14b8 = AND v14b6(0x1f), v1485
    0x14ba: v14ba = ISZERO v14b8
    0x14bb: v14bb(0x28ca0) = CONST 
    0x14be: JUMPI v14bb(0x28ca0), v14ba

    Begin block 0x14bf
    prev=[0x14ab], succ=[0x3f1f8]
    =================================
    0x14c1: v14c1 = SUB v14b4, v14b8
    0x14c3: v14c3 = MLOAD v14c1
    0x14c4: v14c4(0x1) = CONST 
    0x14c7: v14c7(0x20) = CONST 
    0x14c9: v14c9 = SUB v14c7(0x20), v14b8
    0x14ca: v14ca(0x100) = CONST 
    0x14cd: v14cd = EXP v14ca(0x100), v14c9
    0x14ce: v14ce = SUB v14cd, v14c4(0x1)
    0x14cf: v14cf = NOT v14ce
    0x14d0: v14d0 = AND v14cf, v14c3
    0x14d2: MSTORE v14c1, v14d0
    0x14d3: v14d3(0x20) = CONST 
    0x14d5: v14d5 = ADD v14d3(0x20), v14c1
    0x107ae: v107ae(0x3f1f8) = CONST 
    0x107ce: JUMP v107ae(0x3f1f8)

    Begin block 0x3f1f8
    prev=[0x14bf], succ=[0x4ef63]
    =================================
    0x3f1ff: v3f1ff(0x40) = CONST 
    0x3f201: v3f201 = MLOAD v3f1ff(0x40)
    0x3f204: v3f204 = SUB v14d5, v3f201
    0x3f206: LOG3 v3f201, v3f204, v1443(0xe19260aff97b920c7df27010903aeb9c8d2be5d310a2c67824cf3f15396e4c16), v1442, v142b
    0x4eece: v4eece(0x4ef63) = CONST 
    0x4eeee: JUMP v4eece(0x4ef63)

    Begin block 0x4ef63
    prev=[0x3f1f8], succ=[]
    =================================
    0x4ef71: RETURNPRIVATE v1130arg6, v113f_0

    Begin block 0x28ca0
    prev=[0x14ab], succ=[0x4efb8]
    =================================
    0x28ca7: v28ca7(0x40) = CONST 
    0x28ca9: v28ca9 = MLOAD v28ca7(0x40)
    0x28cac: v28cac = SUB v14b4, v28ca9
    0x28cae: LOG3 v28ca9, v28cac, v1443(0xe19260aff97b920c7df27010903aeb9c8d2be5d310a2c67824cf3f15396e4c16), v1442, v142b
    0x38976: v38976(0x4efb8) = CONST 
    0x38996: JUMP v38976(0x4efb8)

    Begin block 0x4efb8
    prev=[0x28ca0], succ=[]
    =================================
    0x4efc6: RETURNPRIVATE v1130arg6, v113f_0

    Begin block 0x12ef
    prev=[0x1157], succ=[0x1396]
    =================================
    0x12f1: v12f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1306: v1306 = AND v12f1(0xffffffffffffffffffffffffffffffffffffffff), v1130arg4
    0x1307: v1307(0xc0ee0b8a) = CONST 
    0x130f: v130f(0x40) = CONST 
    0x1311: v1311 = MLOAD v130f(0x40)
    0x1313: v1313(0xffffffff) = CONST 
    0x1318: v1318(0xc0ee0b8a) = AND v1313(0xffffffff), v1307(0xc0ee0b8a)
    0x1319: v1319(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1337: v1337(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v1319(0x100000000000000000000000000000000000000000000000000000000), v1318(0xc0ee0b8a)
    0x1339: MSTORE v1311, v1337(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x133a: v133a(0x4) = CONST 
    0x133c: v133c = ADD v133a(0x4), v1311
    0x133f: v133f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1354: v1354 = AND v133f(0xffffffffffffffffffffffffffffffffffffffff), v1130arg5
    0x1355: v1355(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x136a: v136a = AND v1355(0xffffffffffffffffffffffffffffffffffffffff), v1354
    0x136c: MSTORE v133c, v136a
    0x136d: v136d(0x20) = CONST 
    0x136f: v136f = ADD v136d(0x20), v133c
    0x1372: MSTORE v136f, v1130arg3
    0x1373: v1373(0x20) = CONST 
    0x1375: v1375 = ADD v1373(0x20), v136f
    0x1377: v1377(0x20) = CONST 
    0x1379: v1379 = ADD v1377(0x20), v1375
    0x137c: v137c = SUB v1379, v133c
    0x137e: MSTORE v1375, v137c
    0x1382: v1382 = MLOAD v1130arg2
    0x1384: MSTORE v1379, v1382
    0x1385: v1385(0x20) = CONST 
    0x1387: v1387 = ADD v1385(0x20), v1379
    0x138b: v138b = MLOAD v1130arg2
    0x138d: v138d(0x20) = CONST 
    0x138f: v138f = ADD v138d(0x20), v1130arg2
    0x1394: v1394(0x0) = CONST 
    0xd5ae: vd5ae(0x1396) = CONST 
    0xd5ce: JUMP vd5ae(0x1396)

    Begin block 0x1396
    prev=[0x12ef, 0x139f], succ=[0x139f, 0x13b1]
    =================================
    0x1396_0x0: v1396_0 = PHI v1394(0x0), v13aa
    0x1399: v1399 = LT v1396_0, v138b
    0x139a: v139a = ISZERO v1399
    0x139b: v139b(0x13b1) = CONST 
    0x139e: JUMPI v139b(0x13b1), v139a

    Begin block 0x139f
    prev=[0x1396], succ=[0x1396]
    =================================
    0x139f_0x0: v139f_0 = PHI v1394(0x0), v13aa
    0x13a1: v13a1 = ADD v138f, v139f_0
    0x13a2: v13a2 = MLOAD v13a1
    0x13a5: v13a5 = ADD v1387, v139f_0
    0x13a6: MSTORE v13a5, v13a2
    0x13a7: v13a7(0x20) = CONST 
    0x13aa: v13aa = ADD v139f_0, v13a7(0x20)
    0x13ad: v13ad(0x1396) = CONST 
    0x13b0: JUMP v13ad(0x1396)

    Begin block 0x13b1
    prev=[0x1396], succ=[0x13c5, 0x13de]
    =================================
    0x13ba: v13ba = ADD v138b, v1387
    0x13bc: v13bc(0x1f) = CONST 
    0x13be: v13be = AND v13bc(0x1f), v138b
    0x13c0: v13c0 = ISZERO v13be
    0x13c1: v13c1(0x13de) = CONST 
    0x13c4: JUMPI v13c1(0x13de), v13c0

    Begin block 0x13c5
    prev=[0x13b1], succ=[0x13de]
    =================================
    0x13c7: v13c7 = SUB v13ba, v13be
    0x13c9: v13c9 = MLOAD v13c7
    0x13ca: v13ca(0x1) = CONST 
    0x13cd: v13cd(0x20) = CONST 
    0x13cf: v13cf = SUB v13cd(0x20), v13be
    0x13d0: v13d0(0x100) = CONST 
    0x13d3: v13d3 = EXP v13d0(0x100), v13cf
    0x13d4: v13d4 = SUB v13d3, v13ca(0x1)
    0x13d5: v13d5 = NOT v13d4
    0x13d6: v13d6 = AND v13d5, v13c9
    0x13d8: MSTORE v13c7, v13d6
    0x13d9: v13d9(0x20) = CONST 
    0x13db: v13db = ADD v13d9(0x20), v13c7
    0xdfae: vdfae(0x13de) = CONST 
    0xdfce: JUMP vdfae(0x13de)

    Begin block 0x13de
    prev=[0x13b1, 0x13c5], succ=[0x13fa, 0x13fe]
    =================================
    0x13de_0x1: v13de_1 = PHI v13ba, v13db
    0x13e6: v13e6(0x0) = CONST 
    0x13e8: v13e8(0x40) = CONST 
    0x13ea: v13ea = MLOAD v13e8(0x40)
    0x13ed: v13ed = SUB v13de_1, v13ea
    0x13ef: v13ef(0x0) = CONST 
    0x13f3: v13f3 = EXTCODESIZE v1306
    0x13f4: v13f4 = ISZERO v13f3
    0x13f5: v13f5 = ISZERO v13f4
    0x13f6: v13f6(0x13fe) = CONST 
    0x13f9: JUMPI v13f6(0x13fe), v13f5

    Begin block 0x13fa
    prev=[0x13de], succ=[]
    =================================
    0x13fa: v13fa(0x0) = CONST 
    0x13fd: REVERT v13fa(0x0), v13fa(0x0)

    Begin block 0x13fe
    prev=[0x13de], succ=[0x140b, 0x140f]
    =================================
    0x13ff: v13ff(0x2c6) = CONST 
    0x1402: v1402 = GAS 
    0x1403: v1403 = SUB v1402, v13ff(0x2c6)
    0x1404: v1404 = CALL v1403, v1306, v13ef(0x0), v13ea, v13ed, v13ea, v13e6(0x0)
    0x1405: v1405 = ISZERO v1404
    0x1406: v1406 = ISZERO v1405
    0x1407: v1407(0x140f) = CONST 
    0x140a: JUMPI v1407(0x140f), v1406

    Begin block 0x140b
    prev=[0x13fe], succ=[]
    =================================
    0x140b: v140b(0x0) = CONST 
    0x140e: REVERT v140b(0x0), v140b(0x0)

    Begin block 0x140f
    prev=[0x13fe], succ=[0x1413]
    =================================
    0xe9ae: ve9ae(0x1413) = CONST 
    0xe9ce: JUMP ve9ae(0x1413)

    Begin block 0x28c72
    prev=[0x1140], succ=[]
    =================================
    0x28c80: RETURNPRIVATE v1130arg6, v113f_0

}

function 0x150f(v150farg0, v150farg1, v150farg2) private {
    Begin block 0x150f
    prev=[], succ=[]
    =================================
    0x1511: v1511(0x5) = CONST 
    0x1513: v1513(0x0) = CONST 
    0x1516: v1516(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152b: v152b = AND v1516(0xffffffffffffffffffffffffffffffffffffffff), v150farg1
    0x152c: v152c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1541: v1541 = AND v152c(0xffffffffffffffffffffffffffffffffffffffff), v152b
    0x1543: MSTORE v1513(0x0), v1541
    0x1544: v1544(0x20) = CONST 
    0x1546: v1546(0x20) = ADD v1544(0x20), v1513(0x0)
    0x1549: MSTORE v1546(0x20), v1511(0x5)
    0x154a: v154a(0x20) = CONST 
    0x154c: v154c(0x40) = ADD v154a(0x20), v1546(0x20)
    0x154d: v154d(0x0) = CONST 
    0x154f: v154f = SHA3 v154d(0x0), v154c(0x40)
    0x1552: SSTORE v154f, v150farg0
    0x1556: RETURNPRIVATE v150farg2

}

function 0x1557(v1557arg0, v1557arg1, v1557arg2) private {
    Begin block 0x1557
    prev=[], succ=[0x156a, 0x156b]
    =================================
    0x1558: v1558(0x0) = CONST 
    0x155d: v155d = ADD v1557arg1, v1557arg0
    0x1562: v1562 = LT v155d, v1557arg1
    0x1563: v1563 = ISZERO v1562
    0x1564: v1564 = ISZERO v1563
    0x1565: v1565 = ISZERO v1564
    0x1566: v1566(0x156b) = CONST 
    0x1569: JUMPI v1566(0x156b), v1565

    Begin block 0x156a
    prev=[0x1557], succ=[]
    =================================
    0x156a: THROW 

    Begin block 0x156b
    prev=[0x1557], succ=[]
    =================================
    0x1574: RETURNPRIVATE v1557arg2, v155d

}

function approve(address,uint256)() public {
    Begin block 0x179
    prev=[], succ=[0x180, 0x184]
    =================================
    0x17a: v17a = CALLVALUE 
    0x17b: v17b = ISZERO v17a
    0x17c: v17c(0x184) = CONST 
    0x17f: JUMPI v17c(0x184), v17b

    Begin block 0x180
    prev=[0x179], succ=[]
    =================================
    0x180: v180(0x0) = CONST 
    0x183: REVERT v180(0x0), v180(0x0)

    Begin block 0x184
    prev=[0x179], succ=[0x1b9]
    =================================
    0x185: v185(0x1b9) = CONST 
    0x188: v188(0x4) = CONST 
    0x18c: v18c = CALLDATALOAD v188(0x4)
    0x18d: v18d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a2: v1a2 = AND v18d(0xffffffffffffffffffffffffffffffffffffffff), v18c
    0x1a4: v1a4(0x20) = CONST 
    0x1a6: v1a6(0x24) = ADD v1a4(0x20), v188(0x4)
    0x1ab: v1ab = CALLDATALOAD v1a6(0x24)
    0x1ad: v1ad(0x20) = CONST 
    0x1af: v1af(0x44) = ADD v1ad(0x20), v1a6(0x24)
    0x1b5: v1b5(0x844) = CONST 
    0x1b8: v1b8_0 = CALLPRIVATE v1b5(0x844), v1ab, v1a2, v185(0x1b9)

    Begin block 0x1b9
    prev=[0x184], succ=[]
    =================================
    0x1ba: v1ba(0x40) = CONST 
    0x1bc: v1bc = MLOAD v1ba(0x40)
    0x1bf: v1bf = ISZERO v1b8_0
    0x1c0: v1c0 = ISZERO v1bf
    0x1c1: v1c1 = ISZERO v1c0
    0x1c2: v1c2 = ISZERO v1c1
    0x1c4: MSTORE v1bc, v1c2
    0x1c5: v1c5(0x20) = CONST 
    0x1c7: v1c7 = ADD v1c5(0x20), v1bc
    0x1cb: v1cb(0x40) = CONST 
    0x1cd: v1cd = MLOAD v1cb(0x40)
    0x1d0: v1d0 = SUB v1c7, v1cd
    0x1d2: RETURN v1cd, v1d0

}

function totalSupply()() public {
    Begin block 0x1d3
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1d4: v1d4 = CALLVALUE 
    0x1d5: v1d5 = ISZERO v1d4
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d3], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d3], succ=[0x936]
    =================================
    0x1df: v1df(0x1e6) = CONST 
    0x1e2: v1e2(0x936) = CONST 
    0x1e5: JUMP v1e2(0x936)

    Begin block 0x936
    prev=[0x1de], succ=[0x1e6]
    =================================
    0x937: v937(0x0) = CONST 
    0x939: v939(0x4) = CONST 
    0x93b: v93b = SLOAD v939(0x4)
    0x93f: JUMP v1df(0x1e6)

    Begin block 0x1e6
    prev=[0x936], succ=[]
    =================================
    0x1e7: v1e7(0x40) = CONST 
    0x1e9: v1e9 = MLOAD v1e7(0x40)
    0x1ed: MSTORE v1e9, v93b
    0x1ee: v1ee(0x20) = CONST 
    0x1f0: v1f0 = ADD v1ee(0x20), v1e9
    0x1f4: v1f4(0x40) = CONST 
    0x1f6: v1f6 = MLOAD v1f4(0x40)
    0x1f9: v1f9 = SUB v1f0, v1f6
    0x1fb: RETURN v1f6, v1f9

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1fc
    prev=[], succ=[0x203, 0x207]
    =================================
    0x1fd: v1fd = CALLVALUE 
    0x1fe: v1fe = ISZERO v1fd
    0x1ff: v1ff(0x207) = CONST 
    0x202: JUMPI v1ff(0x207), v1fe

    Begin block 0x203
    prev=[0x1fc], succ=[]
    =================================
    0x203: v203(0x0) = CONST 
    0x206: REVERT v203(0x0), v203(0x0)

    Begin block 0x207
    prev=[0x1fc], succ=[0x25b]
    =================================
    0x208: v208(0x25b) = CONST 
    0x20b: v20b(0x4) = CONST 
    0x20f: v20f = CALLDATALOAD v20b(0x4)
    0x210: v210(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x225: v225 = AND v210(0xffffffffffffffffffffffffffffffffffffffff), v20f
    0x227: v227(0x20) = CONST 
    0x229: v229(0x24) = ADD v227(0x20), v20b(0x4)
    0x22e: v22e = CALLDATALOAD v229(0x24)
    0x22f: v22f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x244: v244 = AND v22f(0xffffffffffffffffffffffffffffffffffffffff), v22e
    0x246: v246(0x20) = CONST 
    0x248: v248(0x44) = ADD v246(0x20), v229(0x24)
    0x24d: v24d = CALLDATALOAD v248(0x44)
    0x24f: v24f(0x20) = CONST 
    0x251: v251(0x64) = ADD v24f(0x20), v248(0x44)
    0x257: v257(0x940) = CONST 
    0x25a: v25a_0 = CALLPRIVATE v257(0x940), v24d, v244, v225, v208(0x25b)

    Begin block 0x25b
    prev=[0x207], succ=[]
    =================================
    0x25c: v25c(0x40) = CONST 
    0x25e: v25e = MLOAD v25c(0x40)
    0x261: v261 = ISZERO v25a_0
    0x262: v262 = ISZERO v261
    0x263: v263 = ISZERO v262
    0x264: v264 = ISZERO v263
    0x266: MSTORE v25e, v264
    0x267: v267(0x20) = CONST 
    0x269: v269 = ADD v267(0x20), v25e
    0x26d: v26d(0x40) = CONST 
    0x26f: v26f = MLOAD v26d(0x40)
    0x272: v272 = SUB v269, v26f
    0x274: RETURN v26f, v272

}

function balances(address)() public {
    Begin block 0x275
    prev=[], succ=[0x27c, 0x280]
    =================================
    0x276: v276 = CALLVALUE 
    0x277: v277 = ISZERO v276
    0x278: v278(0x280) = CONST 
    0x27b: JUMPI v278(0x280), v277

    Begin block 0x27c
    prev=[0x275], succ=[]
    =================================
    0x27c: v27c(0x0) = CONST 
    0x27f: REVERT v27c(0x0), v27c(0x0)

    Begin block 0x280
    prev=[0x275], succ=[0xa7a]
    =================================
    0x281: v281(0x2ac) = CONST 
    0x284: v284(0x4) = CONST 
    0x288: v288 = CALLDATALOAD v284(0x4)
    0x289: v289(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29e: v29e = AND v289(0xffffffffffffffffffffffffffffffffffffffff), v288
    0x2a0: v2a0(0x20) = CONST 
    0x2a2: v2a2(0x24) = ADD v2a0(0x20), v284(0x4)
    0x2a8: v2a8(0xa7a) = CONST 
    0x2ab: JUMP v2a8(0xa7a)

    Begin block 0xa7a
    prev=[0x280], succ=[0x2ac]
    =================================
    0xa7b: va7b(0x5) = CONST 
    0xa7d: va7d(0x20) = CONST 
    0xa7f: MSTORE va7d(0x20), va7b(0x5)
    0xa81: va81(0x0) = CONST 
    0xa83: MSTORE va81(0x0), v29e
    0xa84: va84(0x40) = CONST 
    0xa86: va86(0x0) = CONST 
    0xa88: va88 = SHA3 va86(0x0), va84(0x40)
    0xa89: va89(0x0) = CONST 
    0xa8f: va8f = SLOAD va88
    0xa91: JUMP v281(0x2ac)

    Begin block 0x2ac
    prev=[0xa7a], succ=[]
    =================================
    0x2ad: v2ad(0x40) = CONST 
    0x2af: v2af = MLOAD v2ad(0x40)
    0x2b3: MSTORE v2af, va8f
    0x2b4: v2b4(0x20) = CONST 
    0x2b6: v2b6 = ADD v2b4(0x20), v2af
    0x2ba: v2ba(0x40) = CONST 
    0x2bc: v2bc = MLOAD v2ba(0x40)
    0x2bf: v2bf = SUB v2b6, v2bc
    0x2c1: RETURN v2bc, v2bf

}

function decimals()() public {
    Begin block 0x2c2
    prev=[], succ=[0x2c9, 0x2cd]
    =================================
    0x2c3: v2c3 = CALLVALUE 
    0x2c4: v2c4 = ISZERO v2c3
    0x2c5: v2c5(0x2cd) = CONST 
    0x2c8: JUMPI v2c5(0x2cd), v2c4

    Begin block 0x2c9
    prev=[0x2c2], succ=[]
    =================================
    0x2c9: v2c9(0x0) = CONST 
    0x2cc: REVERT v2c9(0x0), v2c9(0x0)

    Begin block 0x2cd
    prev=[0x2c2], succ=[0xa92]
    =================================
    0x2ce: v2ce(0x2d5) = CONST 
    0x2d1: v2d1(0xa92) = CONST 
    0x2d4: JUMP v2d1(0xa92)

    Begin block 0xa92
    prev=[0x2cd], succ=[0x2d5]
    =================================
    0xa93: va93(0x3) = CONST 
    0xa95: va95(0x0) = CONST 
    0xa98: va98 = SLOAD va93(0x3)
    0xa9a: va9a(0x100) = CONST 
    0xa9d: va9d(0x1) = EXP va9a(0x100), va95(0x0)
    0xa9f: va9f = DIV va98, va9d(0x1)
    0xaa0: vaa0(0xff) = CONST 
    0xaa2: vaa2 = AND vaa0(0xff), va9f
    0xaa4: JUMP v2ce(0x2d5)

    Begin block 0x2d5
    prev=[0xa92], succ=[]
    =================================
    0x2d6: v2d6(0x40) = CONST 
    0x2d8: v2d8 = MLOAD v2d6(0x40)
    0x2db: v2db(0xff) = CONST 
    0x2dd: v2dd = AND v2db(0xff), vaa2
    0x2de: v2de(0xff) = CONST 
    0x2e0: v2e0 = AND v2de(0xff), v2dd
    0x2e2: MSTORE v2d8, v2e0
    0x2e3: v2e3(0x20) = CONST 
    0x2e5: v2e5 = ADD v2e3(0x20), v2d8
    0x2e9: v2e9(0x40) = CONST 
    0x2eb: v2eb = MLOAD v2e9(0x40)
    0x2ee: v2ee = SUB v2e5, v2eb
    0x2f0: RETURN v2eb, v2ee

}

function allowed(address,address)() public {
    Begin block 0x2f1
    prev=[], succ=[0x2f8, 0x2fc]
    =================================
    0x2f2: v2f2 = CALLVALUE 
    0x2f3: v2f3 = ISZERO v2f2
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2f1], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2f1], succ=[0xaa5]
    =================================
    0x2fd: v2fd(0x347) = CONST 
    0x300: v300(0x4) = CONST 
    0x304: v304 = CALLDATALOAD v300(0x4)
    0x305: v305(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31a: v31a = AND v305(0xffffffffffffffffffffffffffffffffffffffff), v304
    0x31c: v31c(0x20) = CONST 
    0x31e: v31e(0x24) = ADD v31c(0x20), v300(0x4)
    0x323: v323 = CALLDATALOAD v31e(0x24)
    0x324: v324(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x339: v339 = AND v324(0xffffffffffffffffffffffffffffffffffffffff), v323
    0x33b: v33b(0x20) = CONST 
    0x33d: v33d(0x44) = ADD v33b(0x20), v31e(0x24)
    0x343: v343(0xaa5) = CONST 
    0x346: JUMP v343(0xaa5)

    Begin block 0xaa5
    prev=[0x2fc], succ=[0x347]
    =================================
    0xaa6: vaa6(0x6) = CONST 
    0xaa8: vaa8(0x20) = CONST 
    0xaaa: MSTORE vaa8(0x20), vaa6(0x6)
    0xaac: vaac(0x0) = CONST 
    0xaae: MSTORE vaac(0x0), v31a
    0xaaf: vaaf(0x40) = CONST 
    0xab1: vab1(0x0) = CONST 
    0xab3: vab3 = SHA3 vab1(0x0), vaaf(0x40)
    0xab4: vab4(0x20) = CONST 
    0xab6: MSTORE vab4(0x20), vab3
    0xab8: vab8(0x0) = CONST 
    0xaba: MSTORE vab8(0x0), v339
    0xabb: vabb(0x40) = CONST 
    0xabd: vabd(0x0) = CONST 
    0xabf: vabf = SHA3 vabd(0x0), vabb(0x40)
    0xac0: vac0(0x0) = CONST 
    0xac7: vac7 = SLOAD vabf
    0xac9: JUMP v2fd(0x347)

    Begin block 0x347
    prev=[0xaa5], succ=[]
    =================================
    0x348: v348(0x40) = CONST 
    0x34a: v34a = MLOAD v348(0x40)
    0x34e: MSTORE v34a, vac7
    0x34f: v34f(0x20) = CONST 
    0x351: v351 = ADD v34f(0x20), v34a
    0x355: v355(0x40) = CONST 
    0x357: v357 = MLOAD v355(0x40)
    0x35a: v35a = SUB v351, v357
    0x35c: RETURN v357, v35a

}

function balanceOf(address)() public {
    Begin block 0x35d
    prev=[], succ=[0x364, 0x368]
    =================================
    0x35e: v35e = CALLVALUE 
    0x35f: v35f = ISZERO v35e
    0x360: v360(0x368) = CONST 
    0x363: JUMPI v360(0x368), v35f

    Begin block 0x364
    prev=[0x35d], succ=[]
    =================================
    0x364: v364(0x0) = CONST 
    0x367: REVERT v364(0x0), v364(0x0)

    Begin block 0x368
    prev=[0x35d], succ=[0xaca]
    =================================
    0x369: v369(0x394) = CONST 
    0x36c: v36c(0x4) = CONST 
    0x370: v370 = CALLDATALOAD v36c(0x4)
    0x371: v371(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x386: v386 = AND v371(0xffffffffffffffffffffffffffffffffffffffff), v370
    0x388: v388(0x20) = CONST 
    0x38a: v38a(0x24) = ADD v388(0x20), v36c(0x4)
    0x390: v390(0xaca) = CONST 
    0x393: JUMP v390(0xaca)

    Begin block 0xaca
    prev=[0x368], succ=[0x394]
    =================================
    0xacb: vacb(0x0) = CONST 
    0xacd: vacd(0x5) = CONST 
    0xacf: vacf(0x0) = CONST 
    0xad2: vad2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae7: vae7 = AND vad2(0xffffffffffffffffffffffffffffffffffffffff), v386
    0xae8: vae8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafd: vafd = AND vae8(0xffffffffffffffffffffffffffffffffffffffff), vae7
    0xaff: MSTORE vacf(0x0), vafd
    0xb00: vb00(0x20) = CONST 
    0xb02: vb02(0x20) = ADD vb00(0x20), vacf(0x0)
    0xb05: MSTORE vb02(0x20), vacd(0x5)
    0xb06: vb06(0x20) = CONST 
    0xb08: vb08(0x40) = ADD vb06(0x20), vb02(0x20)
    0xb09: vb09(0x0) = CONST 
    0xb0b: vb0b = SHA3 vb09(0x0), vb08(0x40)
    0xb0c: vb0c = SLOAD vb0b
    0xb12: JUMP v369(0x394)

    Begin block 0x394
    prev=[0xaca], succ=[]
    =================================
    0x395: v395(0x40) = CONST 
    0x397: v397 = MLOAD v395(0x40)
    0x39b: MSTORE v397, vb0c
    0x39c: v39c(0x20) = CONST 
    0x39e: v39e = ADD v39c(0x20), v397
    0x3a2: v3a2(0x40) = CONST 
    0x3a4: v3a4 = MLOAD v3a2(0x40)
    0x3a7: v3a7 = SUB v39e, v3a4
    0x3a9: RETURN v3a4, v3a7

}

function owner()() public {
    Begin block 0x3aa
    prev=[], succ=[0x3b1, 0x3b5]
    =================================
    0x3ab: v3ab = CALLVALUE 
    0x3ac: v3ac = ISZERO v3ab
    0x3ad: v3ad(0x3b5) = CONST 
    0x3b0: JUMPI v3ad(0x3b5), v3ac

    Begin block 0x3b1
    prev=[0x3aa], succ=[]
    =================================
    0x3b1: v3b1(0x0) = CONST 
    0x3b4: REVERT v3b1(0x0), v3b1(0x0)

    Begin block 0x3b5
    prev=[0x3aa], succ=[0xb13]
    =================================
    0x3b6: v3b6(0x3bd) = CONST 
    0x3b9: v3b9(0xb13) = CONST 
    0x3bc: JUMP v3b9(0xb13)

    Begin block 0xb13
    prev=[0x3b5], succ=[0x3bd]
    =================================
    0xb14: vb14(0x0) = CONST 
    0xb18: vb18 = SLOAD vb14(0x0)
    0xb1a: vb1a(0x100) = CONST 
    0xb1d: vb1d(0x1) = EXP vb1a(0x100), vb14(0x0)
    0xb1f: vb1f = DIV vb18, vb1d(0x1)
    0xb20: vb20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb35: vb35 = AND vb20(0xffffffffffffffffffffffffffffffffffffffff), vb1f
    0xb37: JUMP v3b6(0x3bd)

    Begin block 0x3bd
    prev=[0xb13], succ=[]
    =================================
    0x3be: v3be(0x40) = CONST 
    0x3c0: v3c0 = MLOAD v3be(0x40)
    0x3c3: v3c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d8: v3d8 = AND v3c3(0xffffffffffffffffffffffffffffffffffffffff), vb35
    0x3d9: v3d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ee: v3ee = AND v3d9(0xffffffffffffffffffffffffffffffffffffffff), v3d8
    0x3f0: MSTORE v3c0, v3ee
    0x3f1: v3f1(0x20) = CONST 
    0x3f3: v3f3 = ADD v3f1(0x20), v3c0
    0x3f7: v3f7(0x40) = CONST 
    0x3f9: v3f9 = MLOAD v3f7(0x40)
    0x3fc: v3fc = SUB v3f3, v3f9
    0x3fe: RETURN v3f9, v3fc

}

function symbol()() public {
    Begin block 0x3ff
    prev=[], succ=[0x406, 0x40a]
    =================================
    0x400: v400 = CALLVALUE 
    0x401: v401 = ISZERO v400
    0x402: v402(0x40a) = CONST 
    0x405: JUMPI v402(0x40a), v401

    Begin block 0x406
    prev=[0x3ff], succ=[]
    =================================
    0x406: v406(0x0) = CONST 
    0x409: REVERT v406(0x0), v406(0x0)

    Begin block 0x40a
    prev=[0x3ff], succ=[0x412]
    =================================
    0x40b: v40b(0x412) = CONST 
    0x40e: v40e(0xb38) = CONST 
    0x411: v411_0, v411_1 = CALLPRIVATE v40e(0xb38), v40b(0x412)

    Begin block 0x412
    prev=[0x40a], succ=[0x437]
    =================================
    0x413: v413(0x40) = CONST 
    0x415: v415 = MLOAD v413(0x40)
    0x418: v418(0x20) = CONST 
    0x41a: v41a = ADD v418(0x20), v415
    0x41d: v41d = SUB v41a, v415
    0x41f: MSTORE v415, v41d
    0x423: v423 = MLOAD v411_0
    0x425: MSTORE v41a, v423
    0x426: v426(0x20) = CONST 
    0x428: v428 = ADD v426(0x20), v41a
    0x42c: v42c = MLOAD v411_0
    0x42e: v42e(0x20) = CONST 
    0x430: v430 = ADD v42e(0x20), v411_0
    0x435: v435(0x0) = CONST 
    0x3fae: v3fae(0x437) = CONST 
    0x3fce: JUMP v3fae(0x437)

    Begin block 0x437
    prev=[0x412, 0x440], succ=[0x440, 0x452]
    =================================
    0x437_0x0: v437_0 = PHI v435(0x0), v44b
    0x43a: v43a = LT v437_0, v42c
    0x43b: v43b = ISZERO v43a
    0x43c: v43c(0x452) = CONST 
    0x43f: JUMPI v43c(0x452), v43b

    Begin block 0x440
    prev=[0x437], succ=[0x437]
    =================================
    0x440_0x0: v440_0 = PHI v435(0x0), v44b
    0x442: v442 = ADD v430, v440_0
    0x443: v443 = MLOAD v442
    0x446: v446 = ADD v428, v440_0
    0x447: MSTORE v446, v443
    0x448: v448(0x20) = CONST 
    0x44b: v44b = ADD v440_0, v448(0x20)
    0x44e: v44e(0x437) = CONST 
    0x451: JUMP v44e(0x437)

    Begin block 0x452
    prev=[0x437], succ=[0x466, 0x47f]
    =================================
    0x45b: v45b = ADD v42c, v428
    0x45d: v45d(0x1f) = CONST 
    0x45f: v45f = AND v45d(0x1f), v42c
    0x461: v461 = ISZERO v45f
    0x462: v462(0x47f) = CONST 
    0x465: JUMPI v462(0x47f), v461

    Begin block 0x466
    prev=[0x452], succ=[0x47f]
    =================================
    0x468: v468 = SUB v45b, v45f
    0x46a: v46a = MLOAD v468
    0x46b: v46b(0x1) = CONST 
    0x46e: v46e(0x20) = CONST 
    0x470: v470 = SUB v46e(0x20), v45f
    0x471: v471(0x100) = CONST 
    0x474: v474 = EXP v471(0x100), v470
    0x475: v475 = SUB v474, v46b(0x1)
    0x476: v476 = NOT v475
    0x477: v477 = AND v476, v46a
    0x479: MSTORE v468, v477
    0x47a: v47a(0x20) = CONST 
    0x47c: v47c = ADD v47a(0x20), v468
    0x49ae: v49ae(0x47f) = CONST 
    0x49ce: JUMP v49ae(0x47f)

    Begin block 0x47f
    prev=[0x452, 0x466], succ=[]
    =================================
    0x47f_0x1: v47f_1 = PHI v45b, v47c
    0x485: v485(0x40) = CONST 
    0x487: v487 = MLOAD v485(0x40)
    0x48a: v48a = SUB v47f_1, v487
    0x48c: RETURN v487, v48a

}

function transfer(address,uint256)() public {
    Begin block 0x48d
    prev=[], succ=[0x494, 0x498]
    =================================
    0x48e: v48e = CALLVALUE 
    0x48f: v48f = ISZERO v48e
    0x490: v490(0x498) = CONST 
    0x493: JUMPI v490(0x498), v48f

    Begin block 0x494
    prev=[0x48d], succ=[]
    =================================
    0x494: v494(0x0) = CONST 
    0x497: REVERT v494(0x0), v494(0x0)

    Begin block 0x498
    prev=[0x48d], succ=[0xbd6]
    =================================
    0x499: v499(0x4cd) = CONST 
    0x49c: v49c(0x4) = CONST 
    0x4a0: v4a0 = CALLDATALOAD v49c(0x4)
    0x4a1: v4a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b6: v4b6 = AND v4a1(0xffffffffffffffffffffffffffffffffffffffff), v4a0
    0x4b8: v4b8(0x20) = CONST 
    0x4ba: v4ba(0x24) = ADD v4b8(0x20), v49c(0x4)
    0x4bf: v4bf = CALLDATALOAD v4ba(0x24)
    0x4c1: v4c1(0x20) = CONST 
    0x4c3: v4c3(0x44) = ADD v4c1(0x20), v4ba(0x24)
    0x4c9: v4c9(0xbd6) = CONST 
    0x4cc: JUMP v4c9(0xbd6)

    Begin block 0xbd6
    prev=[0x498], succ=[0xbe4]
    =================================
    0xbd7: vbd7(0x0) = CONST 
    0xbda: vbda(0xbe4) = CONST 
    0xbdd: vbdd = CALLER 
    0xbe0: vbe0(0x10d2) = CONST 
    0xbe3: vbe3_0 = CALLPRIVATE vbe0(0x10d2), v4bf, v4b6, vbdd, vbda(0xbe4)

    Begin block 0xbe4
    prev=[0xbd6], succ=[0xbf5, 0xbf9]
    =================================
    0xbe7: vbe7(0x1) = CONST 
    0xbe9: vbe9(0x0) = ISZERO vbe7(0x1)
    0xbea: vbea(0x1) = ISZERO vbe9(0x0)
    0xbec: vbec = ISZERO vbe3_0
    0xbed: vbed = ISZERO vbec
    0xbee: vbee = EQ vbed, vbea(0x1)
    0xbef: vbef = ISZERO vbee
    0xbf0: vbf0 = ISZERO vbef
    0xbf1: vbf1(0xbf9) = CONST 
    0xbf4: JUMPI vbf1(0xbf9), vbf0

    Begin block 0xbf5
    prev=[0xbe4], succ=[]
    =================================
    0xbf5: vbf5(0x0) = CONST 
    0xbf8: REVERT vbf5(0x0), vbf5(0x0)

    Begin block 0xbf9
    prev=[0xbe4], succ=[0x4cd]
    =================================
    0xbfa: vbfa(0x1) = CONST 
    0xc03: JUMP v499(0x4cd)

    Begin block 0x4cd
    prev=[0xbf9], succ=[]
    =================================
    0x4ce: v4ce(0x40) = CONST 
    0x4d0: v4d0 = MLOAD v4ce(0x40)
    0x4d3: v4d3 = ISZERO vbfa(0x1)
    0x4d4: v4d4 = ISZERO v4d3
    0x4d5: v4d5 = ISZERO v4d4
    0x4d6: v4d6 = ISZERO v4d5
    0x4d8: MSTORE v4d0, v4d6
    0x4d9: v4d9(0x20) = CONST 
    0x4db: v4db = ADD v4d9(0x20), v4d0
    0x4df: v4df(0x40) = CONST 
    0x4e1: v4e1 = MLOAD v4df(0x40)
    0x4e4: v4e4 = SUB v4db, v4e1
    0x4e6: RETURN v4e1, v4e4

}

function transfer(address,uint256,bytes)() public {
    Begin block 0x4e7
    prev=[], succ=[0x4ee, 0x4f2]
    =================================
    0x4e8: v4e8 = CALLVALUE 
    0x4e9: v4e9 = ISZERO v4e8
    0x4ea: v4ea(0x4f2) = CONST 
    0x4ed: JUMPI v4ea(0x4f2), v4e9

    Begin block 0x4ee
    prev=[0x4e7], succ=[]
    =================================
    0x4ee: v4ee(0x0) = CONST 
    0x4f1: REVERT v4ee(0x0), v4ee(0x0)

    Begin block 0x4f2
    prev=[0x4e7], succ=[0x56a]
    =================================
    0x4f3: v4f3(0x56a) = CONST 
    0x4f6: v4f6(0x4) = CONST 
    0x4fa: v4fa = CALLDATALOAD v4f6(0x4)
    0x4fb: v4fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x510: v510 = AND v4fb(0xffffffffffffffffffffffffffffffffffffffff), v4fa
    0x512: v512(0x20) = CONST 
    0x514: v514(0x24) = ADD v512(0x20), v4f6(0x4)
    0x519: v519 = CALLDATALOAD v514(0x24)
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d(0x44) = ADD v51b(0x20), v514(0x24)
    0x522: v522 = CALLDATALOAD v51d(0x44)
    0x524: v524(0x20) = CONST 
    0x526: v526(0x64) = ADD v524(0x20), v51d(0x44)
    0x529: v529 = ADD v4f6(0x4), v522
    0x52b: v52b = CALLDATALOAD v529
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f = ADD v52d(0x20), v529
    0x533: v533(0x1f) = CONST 
    0x535: v535 = ADD v533(0x1f), v52b
    0x536: v536(0x20) = CONST 
    0x53a: v53a = DIV v535, v536(0x20)
    0x53b: v53b = MUL v53a, v536(0x20)
    0x53c: v53c(0x20) = CONST 
    0x53e: v53e = ADD v53c(0x20), v53b
    0x53f: v53f(0x40) = CONST 
    0x541: v541 = MLOAD v53f(0x40)
    0x544: v544 = ADD v541, v53e
    0x545: v545(0x40) = CONST 
    0x547: MSTORE v545(0x40), v544
    0x54f: MSTORE v541, v52b
    0x550: v550(0x20) = CONST 
    0x552: v552 = ADD v550(0x20), v541
    0x558: CALLDATACOPY v552, v52f, v52b
    0x55a: v55a = ADD v552, v52b
    0x566: v566(0xc04) = CONST 
    0x569: v569_0 = CALLPRIVATE v566(0xc04), v541, v519, v510, v4f3(0x56a)

    Begin block 0x56a
    prev=[0x4f2], succ=[]
    =================================
    0x56b: v56b(0x40) = CONST 
    0x56d: v56d = MLOAD v56b(0x40)
    0x570: v570 = ISZERO v569_0
    0x571: v571 = ISZERO v570
    0x572: v572 = ISZERO v571
    0x573: v573 = ISZERO v572
    0x575: MSTORE v56d, v573
    0x576: v576(0x20) = CONST 
    0x578: v578 = ADD v576(0x20), v56d
    0x57c: v57c(0x40) = CONST 
    0x57e: v57e = MLOAD v57c(0x40)
    0x581: v581 = SUB v578, v57e
    0x583: RETURN v57e, v581

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x584
    prev=[], succ=[0x58b, 0x58f]
    =================================
    0x585: v585 = CALLVALUE 
    0x586: v586 = ISZERO v585
    0x587: v587(0x58f) = CONST 
    0x58a: JUMPI v587(0x58f), v586

    Begin block 0x58b
    prev=[0x584], succ=[]
    =================================
    0x58b: v58b(0x0) = CONST 
    0x58e: REVERT v58b(0x0), v58b(0x0)

    Begin block 0x58f
    prev=[0x584], succ=[0x607]
    =================================
    0x590: v590(0x607) = CONST 
    0x593: v593(0x4) = CONST 
    0x597: v597 = CALLDATALOAD v593(0x4)
    0x598: v598(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ad: v5ad = AND v598(0xffffffffffffffffffffffffffffffffffffffff), v597
    0x5af: v5af(0x20) = CONST 
    0x5b1: v5b1(0x24) = ADD v5af(0x20), v593(0x4)
    0x5b6: v5b6 = CALLDATALOAD v5b1(0x24)
    0x5b8: v5b8(0x20) = CONST 
    0x5ba: v5ba(0x44) = ADD v5b8(0x20), v5b1(0x24)
    0x5bf: v5bf = CALLDATALOAD v5ba(0x44)
    0x5c1: v5c1(0x20) = CONST 
    0x5c3: v5c3(0x64) = ADD v5c1(0x20), v5ba(0x44)
    0x5c6: v5c6 = ADD v593(0x4), v5bf
    0x5c8: v5c8 = CALLDATALOAD v5c6
    0x5ca: v5ca(0x20) = CONST 
    0x5cc: v5cc = ADD v5ca(0x20), v5c6
    0x5d0: v5d0(0x1f) = CONST 
    0x5d2: v5d2 = ADD v5d0(0x1f), v5c8
    0x5d3: v5d3(0x20) = CONST 
    0x5d7: v5d7 = DIV v5d2, v5d3(0x20)
    0x5d8: v5d8 = MUL v5d7, v5d3(0x20)
    0x5d9: v5d9(0x20) = CONST 
    0x5db: v5db = ADD v5d9(0x20), v5d8
    0x5dc: v5dc(0x40) = CONST 
    0x5de: v5de = MLOAD v5dc(0x40)
    0x5e1: v5e1 = ADD v5de, v5db
    0x5e2: v5e2(0x40) = CONST 
    0x5e4: MSTORE v5e2(0x40), v5e1
    0x5ec: MSTORE v5de, v5c8
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef = ADD v5ed(0x20), v5de
    0x5f5: CALLDATACOPY v5ef, v5cc, v5c8
    0x5f7: v5f7 = ADD v5ef, v5c8
    0x603: v603(0xc20) = CONST 
    0x606: v606_0 = CALLPRIVATE v603(0xc20), v5de, v5b6, v5ad, v590(0x607)

    Begin block 0x607
    prev=[0x58f], succ=[]
    =================================
    0x608: v608(0x40) = CONST 
    0x60a: v60a = MLOAD v608(0x40)
    0x60d: v60d = ISZERO v606_0
    0x60e: v60e = ISZERO v60d
    0x60f: v60f = ISZERO v60e
    0x610: v610 = ISZERO v60f
    0x612: MSTORE v60a, v610
    0x613: v613(0x20) = CONST 
    0x615: v615 = ADD v613(0x20), v60a
    0x619: v619(0x40) = CONST 
    0x61b: v61b = MLOAD v619(0x40)
    0x61e: v61e = SUB v615, v61b
    0x620: RETURN v61b, v61e

}

function allowance(address,address)() public {
    Begin block 0x621
    prev=[], succ=[0x628, 0x62c]
    =================================
    0x622: v622 = CALLVALUE 
    0x623: v623 = ISZERO v622
    0x624: v624(0x62c) = CONST 
    0x627: JUMPI v624(0x62c), v623

    Begin block 0x628
    prev=[0x621], succ=[]
    =================================
    0x628: v628(0x0) = CONST 
    0x62b: REVERT v628(0x0), v628(0x0)

    Begin block 0x62c
    prev=[0x621], succ=[0xd9e]
    =================================
    0x62d: v62d(0x677) = CONST 
    0x630: v630(0x4) = CONST 
    0x634: v634 = CALLDATALOAD v630(0x4)
    0x635: v635(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64a: v64a = AND v635(0xffffffffffffffffffffffffffffffffffffffff), v634
    0x64c: v64c(0x20) = CONST 
    0x64e: v64e(0x24) = ADD v64c(0x20), v630(0x4)
    0x653: v653 = CALLDATALOAD v64e(0x24)
    0x654: v654(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x669: v669 = AND v654(0xffffffffffffffffffffffffffffffffffffffff), v653
    0x66b: v66b(0x20) = CONST 
    0x66d: v66d(0x44) = ADD v66b(0x20), v64e(0x24)
    0x673: v673(0xd9e) = CONST 
    0x676: JUMP v673(0xd9e)

    Begin block 0xd9e
    prev=[0x62c], succ=[0x677]
    =================================
    0xd9f: vd9f(0x0) = CONST 
    0xda1: vda1(0x6) = CONST 
    0xda3: vda3(0x0) = CONST 
    0xda6: vda6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbb: vdbb = AND vda6(0xffffffffffffffffffffffffffffffffffffffff), v64a
    0xdbc: vdbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd1: vdd1 = AND vdbc(0xffffffffffffffffffffffffffffffffffffffff), vdbb
    0xdd3: MSTORE vda3(0x0), vdd1
    0xdd4: vdd4(0x20) = CONST 
    0xdd6: vdd6(0x20) = ADD vdd4(0x20), vda3(0x0)
    0xdd9: MSTORE vdd6(0x20), vda1(0x6)
    0xdda: vdda(0x20) = CONST 
    0xddc: vddc(0x40) = ADD vdda(0x20), vdd6(0x20)
    0xddd: vddd(0x0) = CONST 
    0xddf: vddf = SHA3 vddd(0x0), vddc(0x40)
    0xde0: vde0(0x0) = CONST 
    0xde3: vde3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf8: vdf8 = AND vde3(0xffffffffffffffffffffffffffffffffffffffff), v669
    0xdf9: vdf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0e: ve0e = AND vdf9(0xffffffffffffffffffffffffffffffffffffffff), vdf8
    0xe10: MSTORE vde0(0x0), ve0e
    0xe11: ve11(0x20) = CONST 
    0xe13: ve13(0x20) = ADD ve11(0x20), vde0(0x0)
    0xe16: MSTORE ve13(0x20), vddf
    0xe17: ve17(0x20) = CONST 
    0xe19: ve19(0x40) = ADD ve17(0x20), ve13(0x20)
    0xe1a: ve1a(0x0) = CONST 
    0xe1c: ve1c = SHA3 ve1a(0x0), ve19(0x40)
    0xe1d: ve1d = SLOAD ve1c
    0xe24: JUMP v62d(0x677)

    Begin block 0x677
    prev=[0xd9e], succ=[]
    =================================
    0x678: v678(0x40) = CONST 
    0x67a: v67a = MLOAD v678(0x40)
    0x67e: MSTORE v67a, ve1d
    0x67f: v67f(0x20) = CONST 
    0x681: v681 = ADD v67f(0x20), v67a
    0x685: v685(0x40) = CONST 
    0x687: v687 = MLOAD v685(0x40)
    0x68a: v68a = SUB v681, v687
    0x68c: RETURN v687, v68a

}

function transferOwnership(address)() public {
    Begin block 0x68d
    prev=[], succ=[0x694, 0x698]
    =================================
    0x68e: v68e = CALLVALUE 
    0x68f: v68f = ISZERO v68e
    0x690: v690(0x698) = CONST 
    0x693: JUMPI v690(0x698), v68f

    Begin block 0x694
    prev=[0x68d], succ=[]
    =================================
    0x694: v694(0x0) = CONST 
    0x697: REVERT v694(0x0), v694(0x0)

    Begin block 0x698
    prev=[0x68d], succ=[0xe25]
    =================================
    0x699: v699(0x6c4) = CONST 
    0x69c: v69c(0x4) = CONST 
    0x6a0: v6a0 = CALLDATALOAD v69c(0x4)
    0x6a1: v6a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b6: v6b6 = AND v6a1(0xffffffffffffffffffffffffffffffffffffffff), v6a0
    0x6b8: v6b8(0x20) = CONST 
    0x6ba: v6ba(0x24) = ADD v6b8(0x20), v69c(0x4)
    0x6c0: v6c0(0xe25) = CONST 
    0x6c3: JUMP v6c0(0xe25)

    Begin block 0xe25
    prev=[0x698], succ=[0xe7c, 0xe80]
    =================================
    0xe26: ve26(0x0) = CONST 
    0xe2a: ve2a = SLOAD ve26(0x0)
    0xe2c: ve2c(0x100) = CONST 
    0xe2f: ve2f(0x1) = EXP ve2c(0x100), ve26(0x0)
    0xe31: ve31 = DIV ve2a, ve2f(0x1)
    0xe32: ve32(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe47: ve47 = AND ve32(0xffffffffffffffffffffffffffffffffffffffff), ve31
    0xe48: ve48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5d: ve5d = AND ve48(0xffffffffffffffffffffffffffffffffffffffff), ve47
    0xe5e: ve5e = CALLER 
    0xe5f: ve5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe74: ve74 = AND ve5f(0xffffffffffffffffffffffffffffffffffffffff), ve5e
    0xe75: ve75 = EQ ve74, ve5d
    0xe76: ve76 = ISZERO ve75
    0xe77: ve77 = ISZERO ve76
    0xe78: ve78(0xe80) = CONST 
    0xe7b: JUMPI ve78(0xe80), ve77

    Begin block 0xe7c
    prev=[0xe25], succ=[]
    =================================
    0xe7c: ve7c(0x0) = CONST 
    0xe7f: REVERT ve7c(0x0), ve7c(0x0)

    Begin block 0xe80
    prev=[0xe25], succ=[0x6c4]
    =================================
    0xe82: ve82(0x0) = CONST 
    0xe85: ve85(0x100) = CONST 
    0xe88: ve88(0x1) = EXP ve85(0x100), ve82(0x0)
    0xe8a: ve8a = SLOAD ve82(0x0)
    0xe8c: ve8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea1: vea1(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve8c(0xffffffffffffffffffffffffffffffffffffffff), ve88(0x1)
    0xea2: vea2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vea1(0xffffffffffffffffffffffffffffffffffffffff)
    0xea3: vea3 = AND vea2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve8a
    0xea6: vea6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebb: vebb = AND vea6(0xffffffffffffffffffffffffffffffffffffffff), v6b6
    0xebc: vebc = MUL vebb, ve88(0x1)
    0xebd: vebd = OR vebc, vea3
    0xebf: SSTORE ve82(0x0), vebd
    0xec2: JUMP v699(0x6c4)

    Begin block 0x6c4
    prev=[0xe80], succ=[]
    =================================
    0x6c5: STOP 

}

function transfer(address,uint256,bytes,string)() public {
    Begin block 0x6c6
    prev=[], succ=[0x6cd, 0x6d1]
    =================================
    0x6c7: v6c7 = CALLVALUE 
    0x6c8: v6c8 = ISZERO v6c7
    0x6c9: v6c9(0x6d1) = CONST 
    0x6cc: JUMPI v6c9(0x6d1), v6c8

    Begin block 0x6cd
    prev=[0x6c6], succ=[]
    =================================
    0x6cd: v6cd(0x0) = CONST 
    0x6d0: REVERT v6cd(0x0), v6cd(0x0)

    Begin block 0x6d1
    prev=[0x6c6], succ=[0x78c]
    =================================
    0x6d2: v6d2(0x78c) = CONST 
    0x6d5: v6d5(0x4) = CONST 
    0x6d9: v6d9 = CALLDATALOAD v6d5(0x4)
    0x6da: v6da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ef: v6ef = AND v6da(0xffffffffffffffffffffffffffffffffffffffff), v6d9
    0x6f1: v6f1(0x20) = CONST 
    0x6f3: v6f3(0x24) = ADD v6f1(0x20), v6d5(0x4)
    0x6f8: v6f8 = CALLDATALOAD v6f3(0x24)
    0x6fa: v6fa(0x20) = CONST 
    0x6fc: v6fc(0x44) = ADD v6fa(0x20), v6f3(0x24)
    0x701: v701 = CALLDATALOAD v6fc(0x44)
    0x703: v703(0x20) = CONST 
    0x705: v705(0x64) = ADD v703(0x20), v6fc(0x44)
    0x708: v708 = ADD v6d5(0x4), v701
    0x70a: v70a = CALLDATALOAD v708
    0x70c: v70c(0x20) = CONST 
    0x70e: v70e = ADD v70c(0x20), v708
    0x712: v712(0x1f) = CONST 
    0x714: v714 = ADD v712(0x1f), v70a
    0x715: v715(0x20) = CONST 
    0x719: v719 = DIV v714, v715(0x20)
    0x71a: v71a = MUL v719, v715(0x20)
    0x71b: v71b(0x20) = CONST 
    0x71d: v71d = ADD v71b(0x20), v71a
    0x71e: v71e(0x40) = CONST 
    0x720: v720 = MLOAD v71e(0x40)
    0x723: v723 = ADD v720, v71d
    0x724: v724(0x40) = CONST 
    0x726: MSTORE v724(0x40), v723
    0x72e: MSTORE v720, v70a
    0x72f: v72f(0x20) = CONST 
    0x731: v731 = ADD v72f(0x20), v720
    0x737: CALLDATACOPY v731, v70e, v70a
    0x739: v739 = ADD v731, v70a
    0x744: v744 = CALLDATALOAD v705(0x64)
    0x746: v746(0x20) = CONST 
    0x748: v748(0x84) = ADD v746(0x20), v705(0x64)
    0x74b: v74b = ADD v6d5(0x4), v744
    0x74d: v74d = CALLDATALOAD v74b
    0x74f: v74f(0x20) = CONST 
    0x751: v751 = ADD v74f(0x20), v74b
    0x755: v755(0x1f) = CONST 
    0x757: v757 = ADD v755(0x1f), v74d
    0x758: v758(0x20) = CONST 
    0x75c: v75c = DIV v757, v758(0x20)
    0x75d: v75d = MUL v75c, v758(0x20)
    0x75e: v75e(0x20) = CONST 
    0x760: v760 = ADD v75e(0x20), v75d
    0x761: v761(0x40) = CONST 
    0x763: v763 = MLOAD v761(0x40)
    0x766: v766 = ADD v763, v760
    0x767: v767(0x40) = CONST 
    0x769: MSTORE v767(0x40), v766
    0x771: MSTORE v763, v74d
    0x772: v772(0x20) = CONST 
    0x774: v774 = ADD v772(0x20), v763
    0x77a: CALLDATACOPY v774, v751, v74d
    0x77c: v77c = ADD v774, v74d
    0x788: v788(0xec3) = CONST 
    0x78b: v78b_0 = CALLPRIVATE v788(0xec3), v763, v720, v6f8, v6ef, v6d2(0x78c)

    Begin block 0x78c
    prev=[0x6d1], succ=[]
    =================================
    0x78d: v78d(0x40) = CONST 
    0x78f: v78f = MLOAD v78d(0x40)
    0x792: v792 = ISZERO v78b_0
    0x793: v793 = ISZERO v792
    0x794: v794 = ISZERO v793
    0x795: v795 = ISZERO v794
    0x797: MSTORE v78f, v795
    0x798: v798(0x20) = CONST 
    0x79a: v79a = ADD v798(0x20), v78f
    0x79e: v79e(0x40) = CONST 
    0x7a0: v7a0 = MLOAD v79e(0x40)
    0x7a3: v7a3 = SUB v79a, v7a0
    0x7a5: RETURN v7a0, v7a3

}

function 0x7a6(v7a6arg0) private {
    Begin block 0x7a6
    prev=[], succ=[0x7f6, 0x223bc]
    =================================
    0x7a7: v7a7(0x1) = CONST 
    0x7aa: v7aa = SLOAD v7a7(0x1)
    0x7ab: v7ab(0x1) = CONST 
    0x7ae: v7ae(0x1) = CONST 
    0x7b0: v7b0 = AND v7ae(0x1), v7aa
    0x7b1: v7b1 = ISZERO v7b0
    0x7b2: v7b2(0x100) = CONST 
    0x7b5: v7b5 = MUL v7b2(0x100), v7b1
    0x7b6: v7b6 = SUB v7b5, v7ab(0x1)
    0x7b7: v7b7 = AND v7b6, v7aa
    0x7b8: v7b8(0x2) = CONST 
    0x7bb: v7bb = DIV v7b7, v7b8(0x2)
    0x7bd: v7bd(0x1f) = CONST 
    0x7bf: v7bf = ADD v7bd(0x1f), v7bb
    0x7c0: v7c0(0x20) = CONST 
    0x7c4: v7c4 = DIV v7bf, v7c0(0x20)
    0x7c5: v7c5 = MUL v7c4, v7c0(0x20)
    0x7c6: v7c6(0x20) = CONST 
    0x7c8: v7c8 = ADD v7c6(0x20), v7c5
    0x7c9: v7c9(0x40) = CONST 
    0x7cb: v7cb = MLOAD v7c9(0x40)
    0x7ce: v7ce = ADD v7cb, v7c8
    0x7cf: v7cf(0x40) = CONST 
    0x7d1: MSTORE v7cf(0x40), v7ce
    0x7d8: MSTORE v7cb, v7bb
    0x7d9: v7d9(0x20) = CONST 
    0x7db: v7db = ADD v7d9(0x20), v7cb
    0x7de: v7de = SLOAD v7a7(0x1)
    0x7df: v7df(0x1) = CONST 
    0x7e2: v7e2(0x1) = CONST 
    0x7e4: v7e4 = AND v7e2(0x1), v7de
    0x7e5: v7e5 = ISZERO v7e4
    0x7e6: v7e6(0x100) = CONST 
    0x7e9: v7e9 = MUL v7e6(0x100), v7e5
    0x7ea: v7ea = SUB v7e9, v7df(0x1)
    0x7eb: v7eb = AND v7ea, v7de
    0x7ec: v7ec(0x2) = CONST 
    0x7ef: v7ef = DIV v7eb, v7ec(0x2)
    0x7f1: v7f1 = ISZERO v7ef
    0x7f2: v7f2(0x223bc) = CONST 
    0x7f5: JUMPI v7f2(0x223bc), v7f1

    Begin block 0x7f6
    prev=[0x7a6], succ=[0x7fe, 0x811]
    =================================
    0x7f7: v7f7(0x1f) = CONST 
    0x7f9: v7f9 = LT v7f7(0x1f), v7ef
    0x7fa: v7fa(0x811) = CONST 
    0x7fd: JUMPI v7fa(0x811), v7f9

    Begin block 0x7fe
    prev=[0x7f6], succ=[0x223e3]
    =================================
    0x7fe: v7fe(0x100) = CONST 
    0x803: v803 = SLOAD v7a7(0x1)
    0x804: v804 = DIV v803, v7fe(0x100)
    0x805: v805 = MUL v804, v7fe(0x100)
    0x807: MSTORE v7db, v805
    0x809: v809(0x20) = CONST 
    0x80b: v80b = ADD v809(0x20), v7db
    0x80d: v80d(0x223e3) = CONST 
    0x810: JUMP v80d(0x223e3)

    Begin block 0x223e3
    prev=[0x7fe], succ=[]
    =================================
    0x223ea: RETURNPRIVATE v7a6arg0, v7cb, v7a6arg0

    Begin block 0x811
    prev=[0x7f6], succ=[0x81f]
    =================================
    0x813: v813 = ADD v7db, v7ef
    0x816: v816(0x0) = CONST 
    0x818: MSTORE v816(0x0), v7a7(0x1)
    0x819: v819(0x20) = CONST 
    0x81b: v81b(0x0) = CONST 
    0x81d: v81d = SHA3 v81b(0x0), v819(0x20)
    0x53ae: v53ae(0x81f) = CONST 
    0x53ce: JUMP v53ae(0x81f)

    Begin block 0x81f
    prev=[0x811, 0x81f], succ=[0x81f, 0x833]
    =================================
    0x81f_0x0: v81f_0 = PHI v7db, v82b
    0x81f_0x1: v81f_1 = PHI v81d, v827
    0x821: v821 = SLOAD v81f_1
    0x823: MSTORE v81f_0, v821
    0x825: v825(0x1) = CONST 
    0x827: v827 = ADD v825(0x1), v81f_1
    0x829: v829(0x20) = CONST 
    0x82b: v82b = ADD v829(0x20), v81f_0
    0x82e: v82e = GT v813, v82b
    0x82f: v82f(0x81f) = CONST 
    0x832: JUMPI v82f(0x81f), v82e

    Begin block 0x833
    prev=[0x81f], succ=[0x38a2b]
    =================================
    0x835: v835 = SUB v82b, v813
    0x836: v836(0x1f) = CONST 
    0x838: v838 = AND v836(0x1f), v835
    0x83a: v83a = ADD v813, v838
    0x5dae: v5dae(0x38a2b) = CONST 
    0x5dce: JUMP v5dae(0x38a2b)

    Begin block 0x38a2b
    prev=[0x833], succ=[]
    =================================
    0x38a32: RETURNPRIVATE v7a6arg0, v7cb, v7a6arg0

    Begin block 0x223bc
    prev=[0x7a6], succ=[]
    =================================
    0x223c3: RETURNPRIVATE v7a6arg0, v7cb, v7a6arg0

}

function 0x844(v844arg0, v844arg1, v844arg2) private {
    Begin block 0x844
    prev=[], succ=[]
    =================================
    0x845: v845(0x0) = CONST 
    0x848: v848(0x6) = CONST 
    0x84a: v84a(0x0) = CONST 
    0x84c: v84c = CALLER 
    0x84d: v84d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x862: v862 = AND v84d(0xffffffffffffffffffffffffffffffffffffffff), v84c
    0x863: v863(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x878: v878 = AND v863(0xffffffffffffffffffffffffffffffffffffffff), v862
    0x87a: MSTORE v84a(0x0), v878
    0x87b: v87b(0x20) = CONST 
    0x87d: v87d(0x20) = ADD v87b(0x20), v84a(0x0)
    0x880: MSTORE v87d(0x20), v848(0x6)
    0x881: v881(0x20) = CONST 
    0x883: v883(0x40) = ADD v881(0x20), v87d(0x20)
    0x884: v884(0x0) = CONST 
    0x886: v886 = SHA3 v884(0x0), v883(0x40)
    0x887: v887(0x0) = CONST 
    0x88a: v88a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89f: v89f = AND v88a(0xffffffffffffffffffffffffffffffffffffffff), v844arg1
    0x8a0: v8a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b5: v8b5 = AND v8a0(0xffffffffffffffffffffffffffffffffffffffff), v89f
    0x8b7: MSTORE v887(0x0), v8b5
    0x8b8: v8b8(0x20) = CONST 
    0x8ba: v8ba(0x20) = ADD v8b8(0x20), v887(0x0)
    0x8bd: MSTORE v8ba(0x20), v886
    0x8be: v8be(0x20) = CONST 
    0x8c0: v8c0(0x40) = ADD v8be(0x20), v8ba(0x20)
    0x8c1: v8c1(0x0) = CONST 
    0x8c3: v8c3 = SHA3 v8c1(0x0), v8c0(0x40)
    0x8c6: SSTORE v8c3, v844arg0
    0x8c9: v8c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8de: v8de = AND v8c9(0xffffffffffffffffffffffffffffffffffffffff), v844arg1
    0x8df: v8df = CALLER 
    0x8e0: v8e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f5: v8f5 = AND v8e0(0xffffffffffffffffffffffffffffffffffffffff), v8df
    0x8f6: v8f6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x918: v918(0x40) = CONST 
    0x91a: v91a = MLOAD v918(0x40)
    0x91e: MSTORE v91a, v844arg0
    0x91f: v91f(0x20) = CONST 
    0x921: v921 = ADD v91f(0x20), v91a
    0x925: v925(0x40) = CONST 
    0x927: v927 = MLOAD v925(0x40)
    0x92a: v92a = SUB v921, v927
    0x92c: LOG3 v927, v92a, v8f6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v8f5, v8de
    0x92d: v92d(0x1) = CONST 
    0x935: RETURNPRIVATE v844arg2, v92d(0x1)

}

function 0x940(v940arg0, v940arg1, v940arg2, v940arg3) private {
    Begin block 0x940
    prev=[], succ=[0x9c8, 0x9d0]
    =================================
    0x941: v941(0x0) = CONST 
    0x945: v945(0x6) = CONST 
    0x947: v947(0x0) = CONST 
    0x94a: v94a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95f: v95f = AND v94a(0xffffffffffffffffffffffffffffffffffffffff), v940arg2
    0x960: v960(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x975: v975 = AND v960(0xffffffffffffffffffffffffffffffffffffffff), v95f
    0x977: MSTORE v947(0x0), v975
    0x978: v978(0x20) = CONST 
    0x97a: v97a(0x20) = ADD v978(0x20), v947(0x0)
    0x97d: MSTORE v97a(0x20), v945(0x6)
    0x97e: v97e(0x20) = CONST 
    0x980: v980(0x40) = ADD v97e(0x20), v97a(0x20)
    0x981: v981(0x0) = CONST 
    0x983: v983 = SHA3 v981(0x0), v980(0x40)
    0x984: v984(0x0) = CONST 
    0x986: v986 = CALLER 
    0x987: v987(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99c: v99c = AND v987(0xffffffffffffffffffffffffffffffffffffffff), v986
    0x99d: v99d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b2: v9b2 = AND v99d(0xffffffffffffffffffffffffffffffffffffffff), v99c
    0x9b4: MSTORE v984(0x0), v9b2
    0x9b5: v9b5(0x20) = CONST 
    0x9b7: v9b7(0x20) = ADD v9b5(0x20), v984(0x0)
    0x9ba: MSTORE v9b7(0x20), v983
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd(0x40) = ADD v9bb(0x20), v9b7(0x20)
    0x9be: v9be(0x0) = CONST 
    0x9c0: v9c0 = SHA3 v9be(0x0), v9bd(0x40)
    0x9c1: v9c1 = SLOAD v9c0
    0x9c2: v9c2 = LT v9c1, v940arg0
    0x9c3: v9c3 = ISZERO v9c2
    0x9c4: v9c4(0x9d0) = CONST 
    0x9c7: JUMPI v9c4(0x9d0), v9c3

    Begin block 0x9c8
    prev=[0x940], succ=[0x2240a]
    =================================
    0x9c8: v9c8(0x0) = CONST 
    0x9cc: v9cc(0x2240a) = CONST 
    0x9cf: JUMP v9cc(0x2240a)

    Begin block 0x2240a
    prev=[0x9c8], succ=[]
    =================================
    0x22411: RETURNPRIVATE v940arg3, v9c8(0x0)

    Begin block 0x9d0
    prev=[0x940], succ=[0x9db]
    =================================
    0x9d1: v9d1(0x9db) = CONST 
    0x9d7: v9d7(0xee3) = CONST 
    0x9da: v9da_0 = CALLPRIVATE v9d7(0xee3), v940arg0, v940arg1, v940arg2, v9d1(0x9db)

    Begin block 0x9db
    prev=[0x9d0], succ=[0x9e4, 0x22431]
    =================================
    0x9df: v9df = ISZERO v9da_0
    0x9e0: v9e0(0x22431) = CONST 
    0x9e3: JUMPI v9e0(0x22431), v9df

    Begin block 0x9e4
    prev=[0x9db], succ=[0x38a52]
    =================================
    0x9e5: v9e5(0x6) = CONST 
    0x9e7: v9e7(0x0) = CONST 
    0x9ea: v9ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ff: v9ff = AND v9ea(0xffffffffffffffffffffffffffffffffffffffff), v940arg2
    0xa00: va00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa15: va15 = AND va00(0xffffffffffffffffffffffffffffffffffffffff), v9ff
    0xa17: MSTORE v9e7(0x0), va15
    0xa18: va18(0x20) = CONST 
    0xa1a: va1a(0x20) = ADD va18(0x20), v9e7(0x0)
    0xa1d: MSTORE va1a(0x20), v9e5(0x6)
    0xa1e: va1e(0x20) = CONST 
    0xa20: va20(0x40) = ADD va1e(0x20), va1a(0x20)
    0xa21: va21(0x0) = CONST 
    0xa23: va23 = SHA3 va21(0x0), va20(0x40)
    0xa24: va24(0x0) = CONST 
    0xa26: va26 = CALLER 
    0xa27: va27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3c: va3c = AND va27(0xffffffffffffffffffffffffffffffffffffffff), va26
    0xa3d: va3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa52: va52 = AND va3d(0xffffffffffffffffffffffffffffffffffffffff), va3c
    0xa54: MSTORE va24(0x0), va52
    0xa55: va55(0x20) = CONST 
    0xa57: va57(0x20) = ADD va55(0x20), va24(0x0)
    0xa5a: MSTORE va57(0x20), va23
    0xa5b: va5b(0x20) = CONST 
    0xa5d: va5d(0x40) = ADD va5b(0x20), va57(0x20)
    0xa5e: va5e(0x0) = CONST 
    0xa60: va60 = SHA3 va5e(0x0), va5d(0x40)
    0xa61: va61(0x0) = CONST 
    0xa65: va65 = SLOAD va60
    0xa66: va66 = SUB va65, v940arg0
    0xa6c: SSTORE va60, va66
    0x67ae: v67ae(0x38a52) = CONST 
    0x67ce: JUMP v67ae(0x38a52)

    Begin block 0x38a52
    prev=[0x9e4], succ=[0x4ef91]
    =================================
    0x3f192: v3f192(0x4ef91) = CONST 
    0x3f1b2: JUMP v3f192(0x4ef91)

    Begin block 0x4ef91
    prev=[0x38a52], succ=[]
    =================================
    0x4ef98: RETURNPRIVATE v940arg3, v9da_0

    Begin block 0x22431
    prev=[0x9db], succ=[0x4ef3c]
    =================================
    0x28b71: v28b71(0x4ef3c) = CONST 
    0x28b91: JUMP v28b71(0x4ef3c)

    Begin block 0x4ef3c
    prev=[0x22431], succ=[]
    =================================
    0x4ef43: RETURNPRIVATE v940arg3, v9da_0

}

function 0xb38(vb38arg0) private {
    Begin block 0xb38
    prev=[], succ=[0xb88, 0x28bb1]
    =================================
    0xb39: vb39(0x2) = CONST 
    0xb3c: vb3c = SLOAD vb39(0x2)
    0xb3d: vb3d(0x1) = CONST 
    0xb40: vb40(0x1) = CONST 
    0xb42: vb42 = AND vb40(0x1), vb3c
    0xb43: vb43 = ISZERO vb42
    0xb44: vb44(0x100) = CONST 
    0xb47: vb47 = MUL vb44(0x100), vb43
    0xb48: vb48 = SUB vb47, vb3d(0x1)
    0xb49: vb49 = AND vb48, vb3c
    0xb4a: vb4a(0x2) = CONST 
    0xb4d: vb4d = DIV vb49, vb4a(0x2)
    0xb4f: vb4f(0x1f) = CONST 
    0xb51: vb51 = ADD vb4f(0x1f), vb4d
    0xb52: vb52(0x20) = CONST 
    0xb56: vb56 = DIV vb51, vb52(0x20)
    0xb57: vb57 = MUL vb56, vb52(0x20)
    0xb58: vb58(0x20) = CONST 
    0xb5a: vb5a = ADD vb58(0x20), vb57
    0xb5b: vb5b(0x40) = CONST 
    0xb5d: vb5d = MLOAD vb5b(0x40)
    0xb60: vb60 = ADD vb5d, vb5a
    0xb61: vb61(0x40) = CONST 
    0xb63: MSTORE vb61(0x40), vb60
    0xb6a: MSTORE vb5d, vb4d
    0xb6b: vb6b(0x20) = CONST 
    0xb6d: vb6d = ADD vb6b(0x20), vb5d
    0xb70: vb70 = SLOAD vb39(0x2)
    0xb71: vb71(0x1) = CONST 
    0xb74: vb74(0x1) = CONST 
    0xb76: vb76 = AND vb74(0x1), vb70
    0xb77: vb77 = ISZERO vb76
    0xb78: vb78(0x100) = CONST 
    0xb7b: vb7b = MUL vb78(0x100), vb77
    0xb7c: vb7c = SUB vb7b, vb71(0x1)
    0xb7d: vb7d = AND vb7c, vb70
    0xb7e: vb7e(0x2) = CONST 
    0xb81: vb81 = DIV vb7d, vb7e(0x2)
    0xb83: vb83 = ISZERO vb81
    0xb84: vb84(0x28bb1) = CONST 
    0xb87: JUMPI vb84(0x28bb1), vb83

    Begin block 0xb88
    prev=[0xb38], succ=[0xb90, 0xba3]
    =================================
    0xb89: vb89(0x1f) = CONST 
    0xb8b: vb8b = LT vb89(0x1f), vb81
    0xb8c: vb8c(0xba3) = CONST 
    0xb8f: JUMPI vb8c(0xba3), vb8b

    Begin block 0xb90
    prev=[0xb88], succ=[0x28bd8]
    =================================
    0xb90: vb90(0x100) = CONST 
    0xb95: vb95 = SLOAD vb39(0x2)
    0xb96: vb96 = DIV vb95, vb90(0x100)
    0xb97: vb97 = MUL vb96, vb90(0x100)
    0xb99: MSTORE vb6d, vb97
    0xb9b: vb9b(0x20) = CONST 
    0xb9d: vb9d = ADD vb9b(0x20), vb6d
    0xb9f: vb9f(0x28bd8) = CONST 
    0xba2: JUMP vb9f(0x28bd8)

    Begin block 0x28bd8
    prev=[0xb90], succ=[]
    =================================
    0x28bdf: RETURNPRIVATE vb38arg0, vb5d, vb38arg0

    Begin block 0xba3
    prev=[0xb88], succ=[0xbb1]
    =================================
    0xba5: vba5 = ADD vb6d, vb81
    0xba8: vba8(0x0) = CONST 
    0xbaa: MSTORE vba8(0x0), vb39(0x2)
    0xbab: vbab(0x20) = CONST 
    0xbad: vbad(0x0) = CONST 
    0xbaf: vbaf = SHA3 vbad(0x0), vbab(0x20)
    0x7bae: v7bae(0xbb1) = CONST 
    0x7bce: JUMP v7bae(0xbb1)

    Begin block 0xbb1
    prev=[0xba3, 0xbb1], succ=[0xbb1, 0xbc5]
    =================================
    0xbb1_0x0: vbb1_0 = PHI vb6d, vbbd
    0xbb1_0x1: vbb1_1 = PHI vbaf, vbb9
    0xbb3: vbb3 = SLOAD vbb1_1
    0xbb5: MSTORE vbb1_0, vbb3
    0xbb7: vbb7(0x1) = CONST 
    0xbb9: vbb9 = ADD vbb7(0x1), vbb1_1
    0xbbb: vbbb(0x20) = CONST 
    0xbbd: vbbd = ADD vbbb(0x20), vbb1_0
    0xbc0: vbc0 = GT vba5, vbbd
    0xbc1: vbc1(0xbb1) = CONST 
    0xbc4: JUMPI vbc1(0xbb1), vbc0

    Begin block 0xbc5
    prev=[0xbb1], succ=[0x38a04]
    =================================
    0xbc7: vbc7 = SUB vbbd, vba5
    0xbc8: vbc8(0x1f) = CONST 
    0xbca: vbca = AND vbc8(0x1f), vbc7
    0xbcc: vbcc = ADD vba5, vbca
    0x85ae: v85ae(0x38a04) = CONST 
    0x85ce: JUMP v85ae(0x38a04)

    Begin block 0x38a04
    prev=[0xbc5], succ=[]
    =================================
    0x38a0b: RETURNPRIVATE vb38arg0, vb5d, vb38arg0

    Begin block 0x28bb1
    prev=[0xb38], succ=[]
    =================================
    0x28bb8: RETURNPRIVATE vb38arg0, vb5d, vb38arg0

}

function 0xc04(vc04arg0, vc04arg1, vc04arg2, vc04arg3) private {
    Begin block 0xc04
    prev=[], succ=[0xc13]
    =================================
    0xc05: vc05(0x0) = CONST 
    0xc08: vc08(0xc13) = CONST 
    0xc0b: vc0b = CALLER 
    0xc0f: vc0f(0x1105) = CONST 
    0xc12: vc12_0 = CALLPRIVATE vc0f(0x1105), vc04arg0, vc04arg1, vc04arg2, vc0b, vc08(0xc13)

    Begin block 0xc13
    prev=[0xc04], succ=[]
    =================================
    0xc1f: RETURNPRIVATE vc04arg3, vc12_0

}

function 0xc20(vc20arg0, vc20arg1, vc20arg2, vc20arg3) private {
    Begin block 0xc20
    prev=[], succ=[0xc30]
    =================================
    0xc21: vc21(0x0) = CONST 
    0xc27: vc27(0xc30) = CONST 
    0xc2c: vc2c(0x844) = CONST 
    0xc2f: vc2f_0 = CALLPRIVATE vc2c(0x844), vc20arg1, vc20arg2, vc27(0xc30)

    Begin block 0xc30
    prev=[0xc20], succ=[0xc36, 0xd95]
    =================================
    0xc31: vc31 = ISZERO vc2f_0
    0xc32: vc32(0xd95) = CONST 
    0xc35: JUMPI vc32(0xd95), vc31

    Begin block 0xc36
    prev=[0xc30], succ=[0xd0f]
    =================================
    0xc37: vc37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4c: vc4c = AND vc37(0xffffffffffffffffffffffffffffffffffffffff), vc20arg2
    0xc4d: vc4d(0x8f4ffcb1) = CONST 
    0xc52: vc52 = CALLER 
    0xc54: vc54 = ADDRESS 
    0xc56: vc56(0x40) = CONST 
    0xc58: vc58 = MLOAD vc56(0x40)
    0xc5a: vc5a(0xffffffff) = CONST 
    0xc5f: vc5f(0x8f4ffcb1) = AND vc5a(0xffffffff), vc4d(0x8f4ffcb1)
    0xc60: vc60(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xc7e: vc7e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL vc60(0x100000000000000000000000000000000000000000000000000000000), vc5f(0x8f4ffcb1)
    0xc80: MSTORE vc58, vc7e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0xc81: vc81(0x4) = CONST 
    0xc83: vc83 = ADD vc81(0x4), vc58
    0xc86: vc86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9b: vc9b = AND vc86(0xffffffffffffffffffffffffffffffffffffffff), vc52
    0xc9c: vc9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb1: vcb1 = AND vc9c(0xffffffffffffffffffffffffffffffffffffffff), vc9b
    0xcb3: MSTORE vc83, vcb1
    0xcb4: vcb4(0x20) = CONST 
    0xcb6: vcb6 = ADD vcb4(0x20), vc83
    0xcb9: MSTORE vcb6, vc20arg1
    0xcba: vcba(0x20) = CONST 
    0xcbc: vcbc = ADD vcba(0x20), vcb6
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd3: vcd3 = AND vcbe(0xffffffffffffffffffffffffffffffffffffffff), vc54
    0xcd4: vcd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce9: vce9 = AND vcd4(0xffffffffffffffffffffffffffffffffffffffff), vcd3
    0xceb: MSTORE vcbc, vce9
    0xcec: vcec(0x20) = CONST 
    0xcee: vcee = ADD vcec(0x20), vcbc
    0xcf0: vcf0(0x20) = CONST 
    0xcf2: vcf2 = ADD vcf0(0x20), vcee
    0xcf5: vcf5 = SUB vcf2, vc83
    0xcf7: MSTORE vcee, vcf5
    0xcfb: vcfb = MLOAD vc20arg0
    0xcfd: MSTORE vcf2, vcfb
    0xcfe: vcfe(0x20) = CONST 
    0xd00: vd00 = ADD vcfe(0x20), vcf2
    0xd04: vd04 = MLOAD vc20arg0
    0xd06: vd06(0x20) = CONST 
    0xd08: vd08 = ADD vd06(0x20), vc20arg0
    0xd0d: vd0d(0x0) = CONST 
    0x8fae: v8fae(0xd0f) = CONST 
    0x8fce: JUMP v8fae(0xd0f)

    Begin block 0xd0f
    prev=[0xc36, 0xd18], succ=[0xd18, 0xd2a]
    =================================
    0xd0f_0x0: vd0f_0 = PHI vd0d(0x0), vd23
    0xd12: vd12 = LT vd0f_0, vd04
    0xd13: vd13 = ISZERO vd12
    0xd14: vd14(0xd2a) = CONST 
    0xd17: JUMPI vd14(0xd2a), vd13

    Begin block 0xd18
    prev=[0xd0f], succ=[0xd0f]
    =================================
    0xd18_0x0: vd18_0 = PHI vd0d(0x0), vd23
    0xd1a: vd1a = ADD vd08, vd18_0
    0xd1b: vd1b = MLOAD vd1a
    0xd1e: vd1e = ADD vd00, vd18_0
    0xd1f: MSTORE vd1e, vd1b
    0xd20: vd20(0x20) = CONST 
    0xd23: vd23 = ADD vd18_0, vd20(0x20)
    0xd26: vd26(0xd0f) = CONST 
    0xd29: JUMP vd26(0xd0f)

    Begin block 0xd2a
    prev=[0xd0f], succ=[0xd3e, 0xd57]
    =================================
    0xd33: vd33 = ADD vd04, vd00
    0xd35: vd35(0x1f) = CONST 
    0xd37: vd37 = AND vd35(0x1f), vd04
    0xd39: vd39 = ISZERO vd37
    0xd3a: vd3a(0xd57) = CONST 
    0xd3d: JUMPI vd3a(0xd57), vd39

    Begin block 0xd3e
    prev=[0xd2a], succ=[0xd57]
    =================================
    0xd40: vd40 = SUB vd33, vd37
    0xd42: vd42 = MLOAD vd40
    0xd43: vd43(0x1) = CONST 
    0xd46: vd46(0x20) = CONST 
    0xd48: vd48 = SUB vd46(0x20), vd37
    0xd49: vd49(0x100) = CONST 
    0xd4c: vd4c = EXP vd49(0x100), vd48
    0xd4d: vd4d = SUB vd4c, vd43(0x1)
    0xd4e: vd4e = NOT vd4d
    0xd4f: vd4f = AND vd4e, vd42
    0xd51: MSTORE vd40, vd4f
    0xd52: vd52(0x20) = CONST 
    0xd54: vd54 = ADD vd52(0x20), vd40
    0x99ae: v99ae(0xd57) = CONST 
    0x99ce: JUMP v99ae(0xd57)

    Begin block 0xd57
    prev=[0xd2a, 0xd3e], succ=[0xd74, 0xd78]
    =================================
    0xd57_0x1: vd57_1 = PHI vd33, vd54
    0xd60: vd60(0x0) = CONST 
    0xd62: vd62(0x40) = CONST 
    0xd64: vd64 = MLOAD vd62(0x40)
    0xd67: vd67 = SUB vd57_1, vd64
    0xd69: vd69(0x0) = CONST 
    0xd6d: vd6d = EXTCODESIZE vc4c
    0xd6e: vd6e = ISZERO vd6d
    0xd6f: vd6f = ISZERO vd6e
    0xd70: vd70(0xd78) = CONST 
    0xd73: JUMPI vd70(0xd78), vd6f

    Begin block 0xd74
    prev=[0xd57], succ=[]
    =================================
    0xd74: vd74(0x0) = CONST 
    0xd77: REVERT vd74(0x0), vd74(0x0)

    Begin block 0xd78
    prev=[0xd57], succ=[0xd85, 0xd89]
    =================================
    0xd79: vd79(0x2c6) = CONST 
    0xd7c: vd7c = GAS 
    0xd7d: vd7d = SUB vd7c, vd79(0x2c6)
    0xd7e: vd7e = CALL vd7d, vc4c, vd69(0x0), vd64, vd67, vd64, vd60(0x0)
    0xd7f: vd7f = ISZERO vd7e
    0xd80: vd80 = ISZERO vd7f
    0xd81: vd81(0xd89) = CONST 
    0xd84: JUMPI vd81(0xd89), vd80

    Begin block 0xd85
    prev=[0xd78], succ=[]
    =================================
    0xd85: vd85(0x0) = CONST 
    0xd88: REVERT vd85(0x0), vd85(0x0)

    Begin block 0xd89
    prev=[0xd78], succ=[0x28bff]
    =================================
    0xd8d: vd8d(0x1) = CONST 
    0xd91: vd91(0x28bff) = CONST 
    0xd94: JUMP vd91(0x28bff)

    Begin block 0x28bff
    prev=[0xd89], succ=[]
    =================================
    0x28c06: RETURNPRIVATE vc20arg3, vd8d(0x1)

    Begin block 0xd95
    prev=[0xc30], succ=[0x389dd]
    =================================
    0xa3ae: va3ae(0x389dd) = CONST 
    0xa3ce: JUMP va3ae(0x389dd)

    Begin block 0x389dd
    prev=[0xd95], succ=[]
    =================================
    0x389e4: RETURNPRIVATE vc20arg3, vc21(0x0)

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[]
    =================================
    0xe7: ve7(0x0) = CONST 
    0xea: REVERT ve7(0x0), ve7(0x0)

}

function name()() public {
    Begin block 0xeb
    prev=[], succ=[0xf2, 0xf6]
    =================================
    0xec: vec = CALLVALUE 
    0xed: ved = ISZERO vec
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xeb], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xeb], succ=[0xfe]
    =================================
    0xf7: vf7(0xfe) = CONST 
    0xfa: vfa(0x7a6) = CONST 
    0xfd: vfd_0, vfd_1 = CALLPRIVATE vfa(0x7a6), vf7(0xfe)

    Begin block 0xfe
    prev=[0xf6], succ=[0x123]
    =================================
    0xff: vff(0x40) = CONST 
    0x101: v101 = MLOAD vff(0x40)
    0x104: v104(0x20) = CONST 
    0x106: v106 = ADD v104(0x20), v101
    0x109: v109 = SUB v106, v101
    0x10b: MSTORE v101, v109
    0x10f: v10f = MLOAD vfd_0
    0x111: MSTORE v106, v10f
    0x112: v112(0x20) = CONST 
    0x114: v114 = ADD v112(0x20), v106
    0x118: v118 = MLOAD vfd_0
    0x11a: v11a(0x20) = CONST 
    0x11c: v11c = ADD v11a(0x20), vfd_0
    0x121: v121(0x0) = CONST 
    0x2bae: v2bae(0x123) = CONST 
    0x2bce: JUMP v2bae(0x123)

    Begin block 0x123
    prev=[0xfe, 0x12c], succ=[0x12c, 0x13e]
    =================================
    0x123_0x0: v123_0 = PHI v121(0x0), v137
    0x126: v126 = LT v123_0, v118
    0x127: v127 = ISZERO v126
    0x128: v128(0x13e) = CONST 
    0x12b: JUMPI v128(0x13e), v127

    Begin block 0x12c
    prev=[0x123], succ=[0x123]
    =================================
    0x12c_0x0: v12c_0 = PHI v121(0x0), v137
    0x12e: v12e = ADD v11c, v12c_0
    0x12f: v12f = MLOAD v12e
    0x132: v132 = ADD v114, v12c_0
    0x133: MSTORE v132, v12f
    0x134: v134(0x20) = CONST 
    0x137: v137 = ADD v12c_0, v134(0x20)
    0x13a: v13a(0x123) = CONST 
    0x13d: JUMP v13a(0x123)

    Begin block 0x13e
    prev=[0x123], succ=[0x152, 0x16b]
    =================================
    0x147: v147 = ADD v118, v114
    0x149: v149(0x1f) = CONST 
    0x14b: v14b = AND v149(0x1f), v118
    0x14d: v14d = ISZERO v14b
    0x14e: v14e(0x16b) = CONST 
    0x151: JUMPI v14e(0x16b), v14d

    Begin block 0x152
    prev=[0x13e], succ=[0x16b]
    =================================
    0x154: v154 = SUB v147, v14b
    0x156: v156 = MLOAD v154
    0x157: v157(0x1) = CONST 
    0x15a: v15a(0x20) = CONST 
    0x15c: v15c = SUB v15a(0x20), v14b
    0x15d: v15d(0x100) = CONST 
    0x160: v160 = EXP v15d(0x100), v15c
    0x161: v161 = SUB v160, v157(0x1)
    0x162: v162 = NOT v161
    0x163: v163 = AND v162, v156
    0x165: MSTORE v154, v163
    0x166: v166(0x20) = CONST 
    0x168: v168 = ADD v166(0x20), v154
    0x35ae: v35ae(0x16b) = CONST 
    0x35ce: JUMP v35ae(0x16b)

    Begin block 0x16b
    prev=[0x13e, 0x152], succ=[]
    =================================
    0x16b_0x1: v16b_1 = PHI v147, v168
    0x171: v171(0x40) = CONST 
    0x173: v173 = MLOAD v171(0x40)
    0x176: v176 = SUB v16b_1, v173
    0x178: RETURN v173, v176

}

function 0xec3(vec3arg0, vec3arg1, vec3arg2, vec3arg3, vec3arg4) private {
    Begin block 0xec3
    prev=[], succ=[0xed5]
    =================================
    0xec4: vec4(0x0) = CONST 
    0xec7: vec7(0xed5) = CONST 
    0xeca: veca = CALLER 
    0xece: vece(0x1) = CONST 
    0xed1: ved1(0x1130) = CONST 
    0xed4: ved4_0 = CALLPRIVATE ved1(0x1130), vec3arg0, vece(0x1), vec3arg1, vec3arg2, vec3arg3, veca, vec7(0xed5)

    Begin block 0xed5
    prev=[0xec3], succ=[]
    =================================
    0xee2: RETURNPRIVATE vec3arg4, ved4_0

}

function 0xee3(vee3arg0, vee3arg1, vee3arg2, vee3arg3) private {
    Begin block 0xee3
    prev=[], succ=[0xeee, 0xf5b]
    =================================
    0xee4: vee4(0x0) = CONST 
    0xee8: vee8 = EQ vee3arg0, vee4(0x0)
    0xee9: vee9 = ISZERO vee8
    0xeea: veea(0xf5b) = CONST 
    0xeed: JUMPI veea(0xf5b), vee9

    Begin block 0xeee
    prev=[0xee3], succ=[0x28c26]
    =================================
    0xeef: veef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf04: vf04 = AND veef(0xffffffffffffffffffffffffffffffffffffffff), vee3arg1
    0xf06: vf06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1b: vf1b = AND vf06(0xffffffffffffffffffffffffffffffffffffffff), vee3arg2
    0xf1c: vf1c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xf3e: vf3e(0x40) = CONST 
    0xf40: vf40 = MLOAD vf3e(0x40)
    0xf44: MSTORE vf40, vee3arg0
    0xf45: vf45(0x20) = CONST 
    0xf47: vf47 = ADD vf45(0x20), vf40
    0xf4b: vf4b(0x40) = CONST 
    0xf4d: vf4d = MLOAD vf4b(0x40)
    0xf50: vf50 = SUB vf47, vf4d
    0xf52: LOG3 vf4d, vf50, vf1c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf1b, vf04
    0xf53: vf53(0x1) = CONST 
    0xf57: vf57(0x28c26) = CONST 
    0xf5a: JUMP vf57(0x28c26)

    Begin block 0x28c26
    prev=[0xeee], succ=[]
    =================================
    0x28c2c: RETURNPRIVATE vee3arg3, vf53(0x1)

    Begin block 0xf5b
    prev=[0xee3], succ=[0xfa3, 0xfab]
    =================================
    0xf5d: vf5d(0x5) = CONST 
    0xf5f: vf5f(0x0) = CONST 
    0xf62: vf62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf77: vf77 = AND vf62(0xffffffffffffffffffffffffffffffffffffffff), vee3arg2
    0xf78: vf78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8d: vf8d = AND vf78(0xffffffffffffffffffffffffffffffffffffffff), vf77
    0xf8f: MSTORE vf5f(0x0), vf8d
    0xf90: vf90(0x20) = CONST 
    0xf92: vf92(0x20) = ADD vf90(0x20), vf5f(0x0)
    0xf95: MSTORE vf92(0x20), vf5d(0x5)
    0xf96: vf96(0x20) = CONST 
    0xf98: vf98(0x40) = ADD vf96(0x20), vf92(0x20)
    0xf99: vf99(0x0) = CONST 
    0xf9b: vf9b = SHA3 vf99(0x0), vf98(0x40)
    0xf9c: vf9c = SLOAD vf9b
    0xf9d: vf9d = LT vf9c, vee3arg0
    0xf9e: vf9e = ISZERO vf9d
    0xf9f: vf9f(0xfab) = CONST 
    0xfa2: JUMPI vf9f(0xfab), vf9e

    Begin block 0xfa3
    prev=[0xf5b], succ=[0x28c4c]
    =================================
    0xfa3: vfa3(0x0) = CONST 
    0xfa7: vfa7(0x28c4c) = CONST 
    0xfaa: JUMP vfa7(0x28c4c)

    Begin block 0x28c4c
    prev=[0xfa3], succ=[]
    =================================
    0x28c52: RETURNPRIVATE vee3arg3, vfa3(0x0)

    Begin block 0xfab
    prev=[0xf5b], succ=[0x14f6]
    =================================
    0xfac: vfac(0x1006) = CONST 
    0xfb0: vfb0(0x1001) = CONST 
    0xfb4: vfb4(0x5) = CONST 
    0xfb6: vfb6(0x0) = CONST 
    0xfb9: vfb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfce: vfce = AND vfb9(0xffffffffffffffffffffffffffffffffffffffff), vee3arg2
    0xfcf: vfcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe4: vfe4 = AND vfcf(0xffffffffffffffffffffffffffffffffffffffff), vfce
    0xfe6: MSTORE vfb6(0x0), vfe4
    0xfe7: vfe7(0x20) = CONST 
    0xfe9: vfe9(0x20) = ADD vfe7(0x20), vfb6(0x0)
    0xfec: MSTORE vfe9(0x20), vfb4(0x5)
    0xfed: vfed(0x20) = CONST 
    0xfef: vfef(0x40) = ADD vfed(0x20), vfe9(0x20)
    0xff0: vff0(0x0) = CONST 
    0xff2: vff2 = SHA3 vff0(0x0), vfef(0x40)
    0xff3: vff3 = SLOAD vff2
    0xff4: vff4(0x14f6) = CONST 
    0xffa: vffa(0xffffffff) = CONST 
    0xfff: vfff(0x14f6) = AND vffa(0xffffffff), vff4(0x14f6)
    0x1000: JUMP vfff(0x14f6)

    Begin block 0x14f6
    prev=[0xfab], succ=[0x1503, 0x1504]
    =================================
    0x14f7: v14f7(0x0) = CONST 
    0x14fb: v14fb = GT vee3arg0, vff3
    0x14fc: v14fc = ISZERO v14fb
    0x14fd: v14fd = ISZERO v14fc
    0x14fe: v14fe = ISZERO v14fd
    0x14ff: v14ff(0x1504) = CONST 
    0x1502: JUMPI v14ff(0x1504), v14fe

    Begin block 0x1503
    prev=[0x14f6], succ=[]
    =================================
    0x1503: THROW 

    Begin block 0x1504
    prev=[0x14f6], succ=[0x1001]
    =================================
    0x1507: v1507 = SUB vff3, vee3arg0
    0x150e: JUMP vfb0(0x1001)

    Begin block 0x1001
    prev=[0x1504], succ=[0x1006]
    =================================
    0x1002: v1002(0x150f) = CONST 
    0x1005: CALLPRIVATE v1002(0x150f), v1507, vee3arg2, vfac(0x1006)

    Begin block 0x1006
    prev=[0x1001], succ=[0x105c]
    =================================
    0x1007: v1007(0x1061) = CONST 
    0x100b: v100b(0x105c) = CONST 
    0x100f: v100f(0x5) = CONST 
    0x1011: v1011(0x0) = CONST 
    0x1014: v1014(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1029: v1029 = AND v1014(0xffffffffffffffffffffffffffffffffffffffff), vee3arg1
    0x102a: v102a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103f: v103f = AND v102a(0xffffffffffffffffffffffffffffffffffffffff), v1029
    0x1041: MSTORE v1011(0x0), v103f
    0x1042: v1042(0x20) = CONST 
    0x1044: v1044(0x20) = ADD v1042(0x20), v1011(0x0)
    0x1047: MSTORE v1044(0x20), v100f(0x5)
    0x1048: v1048(0x20) = CONST 
    0x104a: v104a(0x40) = ADD v1048(0x20), v1044(0x20)
    0x104b: v104b(0x0) = CONST 
    0x104d: v104d = SHA3 v104b(0x0), v104a(0x40)
    0x104e: v104e = SLOAD v104d
    0x104f: v104f(0x1557) = CONST 
    0x1055: v1055(0xffffffff) = CONST 
    0x105a: v105a(0x1557) = AND v1055(0xffffffff), v104f(0x1557)
    0x105b: v105b_0 = CALLPRIVATE v105a(0x1557), vee3arg0, v104e, v100b(0x105c)

    Begin block 0x105c
    prev=[0x1006], succ=[0x1061]
    =================================
    0x105d: v105d(0x150f) = CONST 
    0x1060: CALLPRIVATE v105d(0x150f), v105b_0, vee3arg1, v1007(0x1061)

    Begin block 0x1061
    prev=[0x105c], succ=[0x3f1d2]
    =================================
    0x1063: v1063(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1078: v1078 = AND v1063(0xffffffffffffffffffffffffffffffffffffffff), vee3arg1
    0x107a: v107a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108f: v108f = AND v107a(0xffffffffffffffffffffffffffffffffffffffff), vee3arg2
    0x1090: v1090(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x10b2: v10b2(0x40) = CONST 
    0x10b4: v10b4 = MLOAD v10b2(0x40)
    0x10b8: MSTORE v10b4, vee3arg0
    0x10b9: v10b9(0x20) = CONST 
    0x10bb: v10bb = ADD v10b9(0x20), v10b4
    0x10bf: v10bf(0x40) = CONST 
    0x10c1: v10c1 = MLOAD v10bf(0x40)
    0x10c4: v10c4 = SUB v10bb, v10c1
    0x10c6: LOG3 v10c1, v10c4, v1090(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v108f, v1078
    0x10c7: v10c7(0x1) = CONST 
    0xadae: vadae(0x3f1d2) = CONST 
    0xadce: JUMP vadae(0x3f1d2)

    Begin block 0x3f1d2
    prev=[0x1061], succ=[]
    =================================
    0x3f1d8: RETURNPRIVATE vee3arg3, v10c7(0x1)

}

