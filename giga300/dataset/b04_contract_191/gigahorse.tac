// ---- Gigahorse recovered facts ----
// Contract: b04_contract_191
// Public functions (15):
//   balanceOf(address)  [0x70a08231]
//   checkGoalReached()  [0x1cb3b20]
//   endOfRewards(bool)  [0xed5410a]
//   endOfRewardsConfirmed(bool)  [0xb4816be9]
//   fallback()  [0x00000000]
//   safeWithdrawal()  [0xfd6b7ef8]
//   setContrAddr(address,address)  [0x590efa59]
//   setFundingGoal(uint256,bool)  [0x29c924cf]
//   startOrHoldCrowdSale(bool,bool,bool,uint256,bool)  [0xb3e3d8b4]
//   transferOr(address)  [0x9d3565ce]
//   unlockFundrBal(bool)  [0x5de6f040]
//   viewAllControls(bool)  [0x529db099]
//   viewCrowdSaleLive(bool,bool)  [0xc2783ee5]
//   viewMyContribution(bool)  [0x1b6b523]
//   withdrawFund(uint256,bool)  [0x86578375]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
// Access-guarded functions (6):
//   endOfRewards(bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by stor0x1_0_19 [owner/access-guarded]
//   setContrAddr(address,address) guarded by stor0x1_0_19 [owner/access-guarded]
//   setFundingGoal(uint256,bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   startOrHoldCrowdSale(bool,bool,bool,uint256,bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   transferOr(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1107ba]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1071ba: v1071ba(0x1107ba) = CONST 
    0x1071da: JUMPI v1071ba(0x1107ba), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1111ba]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1b6b523) = CONST 
    0x3c: v3c = EQ v37(0x1b6b523), v35
    0x107bba: v107bba(0x1111ba) = CONST 
    0x107bda: JUMPI v107bba(0x1111ba), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x111bba]
    =================================
    0x42: v42(0x1cb3b20) = CONST 
    0x47: v47 = EQ v42(0x1cb3b20), v35
    0x1085ba: v1085ba(0x111bba) = CONST 
    0x1085da: JUMPI v1085ba(0x111bba), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1125ba]
    =================================
    0x4d: v4d(0xed5410a) = CONST 
    0x52: v52 = EQ v4d(0xed5410a), v35
    0x108fba: v108fba(0x1125ba) = CONST 
    0x108fda: JUMPI v108fba(0x1125ba), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x112fba]
    =================================
    0x58: v58(0x29c924cf) = CONST 
    0x5d: v5d = EQ v58(0x29c924cf), v35
    0x1099ba: v1099ba(0x112fba) = CONST 
    0x1099da: JUMPI v1099ba(0x112fba), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1139ba]
    =================================
    0x63: v63(0x529db099) = CONST 
    0x68: v68 = EQ v63(0x529db099), v35
    0x10a3ba: v10a3ba(0x1139ba) = CONST 
    0x10a3da: JUMPI v10a3ba(0x1139ba), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1143ba]
    =================================
    0x6e: v6e(0x590efa59) = CONST 
    0x73: v73 = EQ v6e(0x590efa59), v35
    0x10adba: v10adba(0x1143ba) = CONST 
    0x10adda: JUMPI v10adba(0x1143ba), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x114dba]
    =================================
    0x79: v79(0x5de6f040) = CONST 
    0x7e: v7e = EQ v79(0x5de6f040), v35
    0x10b7ba: v10b7ba(0x114dba) = CONST 
    0x10b7da: JUMPI v10b7ba(0x114dba), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1157ba]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x10c1ba: v10c1ba(0x1157ba) = CONST 
    0x10c1da: JUMPI v10c1ba(0x1157ba), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1161ba]
    =================================
    0x8f: v8f(0x86578375) = CONST 
    0x94: v94 = EQ v8f(0x86578375), v35
    0x10cbba: v10cbba(0x1161ba) = CONST 
    0x10cbda: JUMPI v10cbba(0x1161ba), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x116bba]
    =================================
    0x9a: v9a(0x9d3565ce) = CONST 
    0x9f: v9f = EQ v9a(0x9d3565ce), v35
    0x10d5ba: v10d5ba(0x116bba) = CONST 
    0x10d5da: JUMPI v10d5ba(0x116bba), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1175ba]
    =================================
    0xa5: va5(0xb3e3d8b4) = CONST 
    0xaa: vaa = EQ va5(0xb3e3d8b4), v35
    0x10dfba: v10dfba(0x1175ba) = CONST 
    0x10dfda: JUMPI v10dfba(0x1175ba), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x117fba]
    =================================
    0xb0: vb0(0xb4816be9) = CONST 
    0xb5: vb5 = EQ vb0(0xb4816be9), v35
    0x10e9ba: v10e9ba(0x117fba) = CONST 
    0x10e9da: JUMPI v10e9ba(0x117fba), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x1189ba]
    =================================
    0xbb: vbb(0xc2783ee5) = CONST 
    0xc0: vc0 = EQ vbb(0xc2783ee5), v35
    0x10f3ba: v10f3ba(0x1189ba) = CONST 
    0x10f3da: JUMPI v10f3ba(0x1189ba), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x1107ba, 0x1193ba]
    =================================
    0xc6: vc6(0xfd6b7ef8) = CONST 
    0xcb: vcb = EQ vc6(0xfd6b7ef8), v35
    0x10fdba: v10fdba(0x1193ba) = CONST 
    0x10fdda: JUMPI v10fdba(0x1193ba), vcb

    Begin block 0x1107ba
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x1107da: v1107da(0xd0) = CONST 
    0x1107fa: CALLPRIVATE v1107da(0xd0)

    Begin block 0x1193ba
    prev=[0xc5], succ=[]
    =================================
    0x1193da: v1193da(0x779) = CONST 
    0x1193fa: CALLPRIVATE v1193da(0x779)

    Begin block 0x1189ba
    prev=[0xba], succ=[]
    =================================
    0x1189da: v1189da(0x70e) = CONST 
    0x1189fa: CALLPRIVATE v1189da(0x70e)

    Begin block 0x117fba
    prev=[0xaf], succ=[]
    =================================
    0x117fda: v117fda(0x6e9) = CONST 
    0x117ffa: CALLPRIVATE v117fda(0x6e9)

    Begin block 0x1175ba
    prev=[0xa4], succ=[]
    =================================
    0x1175da: v1175da(0x682) = CONST 
    0x1175fa: CALLPRIVATE v1175da(0x682)

    Begin block 0x116bba
    prev=[0x99], succ=[]
    =================================
    0x116bda: v116bda(0x649) = CONST 
    0x116bfa: CALLPRIVATE v116bda(0x649)

    Begin block 0x1161ba
    prev=[0x8e], succ=[]
    =================================
    0x1161da: v1161da(0x603) = CONST 
    0x1161fa: CALLPRIVATE v1161da(0x603)

    Begin block 0x1157ba
    prev=[0x83], succ=[]
    =================================
    0x1157da: v1157da(0x5b6) = CONST 
    0x1157fa: CALLPRIVATE v1157da(0x5b6)

    Begin block 0x114dba
    prev=[0x78], succ=[]
    =================================
    0x114dda: v114dda(0x579) = CONST 
    0x114dfa: CALLPRIVATE v114dda(0x579)

    Begin block 0x1143ba
    prev=[0x6d], succ=[]
    =================================
    0x1143da: v1143da(0x509) = CONST 
    0x1143fa: CALLPRIVATE v1143da(0x509)

    Begin block 0x1139ba
    prev=[0x62], succ=[]
    =================================
    0x1139da: v1139da(0x4a0) = CONST 
    0x1139fa: CALLPRIVATE v1139da(0x4a0)

    Begin block 0x112fba
    prev=[0x57], succ=[]
    =================================
    0x112fda: v112fda(0x45a) = CONST 
    0x112ffa: CALLPRIVATE v112fda(0x45a)

    Begin block 0x1125ba
    prev=[0x4c], succ=[]
    =================================
    0x1125da: v1125da(0x435) = CONST 
    0x1125fa: CALLPRIVATE v1125da(0x435)

    Begin block 0x111bba
    prev=[0x41], succ=[]
    =================================
    0x111bda: v111bda(0x420) = CONST 
    0x111bfa: CALLPRIVATE v111bda(0x420)

    Begin block 0x1111ba
    prev=[0xd], succ=[]
    =================================
    0x1111da: v1111da(0x3e7) = CONST 
    0x1111fa: CALLPRIVATE v1111da(0x3e7)

}

function 0x10fd(v10fdarg0, v10fdarg1) private {
    Begin block 0x10fd
    prev=[], succ=[0x1155, 0x1159]
    =================================
    0x10fe: v10fe(0x1) = CONST 
    0x1100: v1100(0x0) = CONST 
    0x1103: v1103 = SLOAD v10fe(0x1)
    0x1105: v1105(0x100) = CONST 
    0x1108: v1108(0x1) = EXP v1105(0x100), v1100(0x0)
    0x110a: v110a = DIV v1103, v1108(0x1)
    0x110b: v110b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1120: v1120 = AND v110b(0xffffffffffffffffffffffffffffffffffffffff), v110a
    0x1121: v1121(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1136: v1136 = AND v1121(0xffffffffffffffffffffffffffffffffffffffff), v1120
    0x1137: v1137 = CALLER 
    0x1138: v1138(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114d: v114d = AND v1138(0xffffffffffffffffffffffffffffffffffffffff), v1137
    0x114e: v114e = EQ v114d, v1136
    0x114f: v114f = ISZERO v114e
    0x1150: v1150 = ISZERO v114f
    0x1151: v1151(0x1159) = CONST 
    0x1154: JUMPI v1151(0x1159), v1150

    Begin block 0x1155
    prev=[0x10fd], succ=[]
    =================================
    0x1155: v1155(0x0) = CONST 
    0x1158: REVERT v1155(0x0), v1155(0x0)

    Begin block 0x1159
    prev=[0x10fd], succ=[0x1177, 0x1180]
    =================================
    0x115a: v115a(0x1) = CONST 
    0x115c: v115c(0x0) = ISZERO v115a(0x1)
    0x115d: v115d(0x1) = ISZERO v115c(0x0)
    0x115e: v115e(0x9) = CONST 
    0x1160: v1160(0x5) = CONST 
    0x1163: v1163 = SLOAD v115e(0x9)
    0x1165: v1165(0x100) = CONST 
    0x1168: v1168(0x10000000000) = EXP v1165(0x100), v1160(0x5)
    0x116a: v116a = DIV v1163, v1168(0x10000000000)
    0x116b: v116b(0xff) = CONST 
    0x116d: v116d = AND v116b(0xff), v116a
    0x116e: v116e = ISZERO v116d
    0x116f: v116f = ISZERO v116e
    0x1170: v1170 = EQ v116f, v115d(0x1)
    0x1172: v1172 = ISZERO v1170
    0x1173: v1173(0x1180) = CONST 
    0x1176: JUMPI v1173(0x1180), v1172

    Begin block 0x1177
    prev=[0x1159], succ=[0x1180]
    =================================
    0x1178: v1178(0x1) = CONST 
    0x117a: v117a(0x0) = ISZERO v1178(0x1)
    0x117b: v117b(0x1) = ISZERO v117a(0x0)
    0x117d: v117d = ISZERO v10fdarg0
    0x117e: v117e = ISZERO v117d
    0x117f: v117f = EQ v117e, v117b(0x1)
    0xf566: vf566(0x1180) = CONST 
    0xf586: JUMP vf566(0x1180)

    Begin block 0x1180
    prev=[0x1159, 0x1177], succ=[0x1186, 0x11c0]
    =================================
    0x1180_0x0: v1180_0 = PHI v1170, v117f
    0x1181: v1181 = ISZERO v1180_0
    0x1182: v1182(0x11c0) = CONST 
    0x1185: JUMPI v1182(0x11c0), v1181

    Begin block 0x1186
    prev=[0x1180], succ=[]
    =================================
    0x1186: v1186(0x1) = CONST 
    0x1188: v1188(0x0) = CONST 
    0x118b: v118b = SLOAD v1186(0x1)
    0x118d: v118d(0x100) = CONST 
    0x1190: v1190(0x1) = EXP v118d(0x100), v1188(0x0)
    0x1192: v1192 = DIV v118b, v1190(0x1)
    0x1193: v1193(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a8: v11a8 = AND v1193(0xffffffffffffffffffffffffffffffffffffffff), v1192
    0x11a9: v11a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11be: v11be = AND v11a9(0xffffffffffffffffffffffffffffffffffffffff), v11a8
    0x11bf: SELFDESTRUCT v11be

    Begin block 0x11c0
    prev=[0x1180], succ=[]
    =================================
    0x11c2: RETURNPRIVATE v10fdarg1

}

function 0x11c3(v11c3arg0, v11c3arg1, v11c3arg2) private {
    Begin block 0x11c3
    prev=[], succ=[0x11de, 0x11f6]
    =================================
    0x11c4: v11c4(0x0) = CONST 
    0x11c7: v11c7(0x0) = CONST 
    0x11ca: v11ca(0x0) = CONST 
    0x11cd: v11cd(0x0) = CONST 
    0x11d0: v11d0(0x1) = CONST 
    0x11d2: v11d2(0x0) = ISZERO v11d0(0x1)
    0x11d3: v11d3(0x1) = ISZERO v11d2(0x0)
    0x11d5: v11d5 = ISZERO v11c3arg1
    0x11d6: v11d6 = ISZERO v11d5
    0x11d7: v11d7 = EQ v11d6, v11d3(0x1)
    0x11d9: v11d9 = ISZERO v11d7
    0x11da: v11da(0x11f6) = CONST 
    0x11dd: JUMPI v11da(0x11f6), v11d9

    Begin block 0x11de
    prev=[0x11c3], succ=[0x11f6]
    =================================
    0x11df: v11df(0x1) = CONST 
    0x11e1: v11e1(0x0) = ISZERO v11df(0x1)
    0x11e2: v11e2(0x1) = ISZERO v11e1(0x0)
    0x11e3: v11e3(0x9) = CONST 
    0x11e5: v11e5(0x2) = CONST 
    0x11e8: v11e8 = SLOAD v11e3(0x9)
    0x11ea: v11ea(0x100) = CONST 
    0x11ed: v11ed(0x10000) = EXP v11ea(0x100), v11e5(0x2)
    0x11ef: v11ef = DIV v11e8, v11ed(0x10000)
    0x11f0: v11f0(0xff) = CONST 
    0x11f2: v11f2 = AND v11f0(0xff), v11ef
    0x11f3: v11f3 = ISZERO v11f2
    0x11f4: v11f4 = ISZERO v11f3
    0x11f5: v11f5 = EQ v11f4, v11e2(0x1)
    0xff66: vff66(0x11f6) = CONST 
    0xff86: JUMP vff66(0x11f6)

    Begin block 0x11f6
    prev=[0x11c3, 0x11de], succ=[0x11fc, 0x32734]
    =================================
    0x11f6_0x0: v11f6_0 = PHI v11d7, v11f5
    0x11f7: v11f7 = ISZERO v11f6_0
    0x11f8: v11f8(0x32734) = CONST 
    0x11fb: JUMPI v11f8(0x32734), v11f7

    Begin block 0x11fc
    prev=[0x11f6], succ=[0x1207, 0x1221]
    =================================
    0x11fc: v11fc = TIMESTAMP 
    0x11fd: v11fd(0x6) = CONST 
    0x11ff: v11ff = SLOAD v11fd(0x6)
    0x1200: v1200 = LT v11ff, v11fc
    0x1201: v1201 = ISZERO v1200
    0x1202: v1202 = ISZERO v1201
    0x1203: v1203(0x1221) = CONST 
    0x1206: JUMPI v1203(0x1221), v1202

    Begin block 0x1207
    prev=[0x11fc], succ=[0x1214]
    =================================
    0x1207: v1207(0x3c) = CONST 
    0x1209: v1209(0x1214) = CONST 
    0x120c: v120c(0x6) = CONST 
    0x120e: v120e = SLOAD v120c(0x6)
    0x120f: v120f = TIMESTAMP 
    0x1210: v1210(0x882) = CONST 
    0x1213: v1213_0 = CALLPRIVATE v1210(0x882), v120f, v120e, v1209(0x1214)

    Begin block 0x1214
    prev=[0x1207], succ=[0x121c, 0x121d]
    =================================
    0x1216: v1216 = ISZERO v1207(0x3c)
    0x1217: v1217 = ISZERO v1216
    0x1218: v1218(0x121d) = CONST 
    0x121b: JUMPI v1218(0x121d), v1217

    Begin block 0x121c
    prev=[0x1214], succ=[]
    =================================
    0x121c: THROW 

    Begin block 0x121d
    prev=[0x1214], succ=[0x1221]
    =================================
    0x121e: v121e = DIV v1213_0, v1207(0x3c)
    0x10966: v10966(0x1221) = CONST 
    0x10986: JUMP v10966(0x1221)

    Begin block 0x1221
    prev=[0x11fc, 0x121d], succ=[0x162a]
    =================================
    0x1222: v1222(0x1229) = CONST 
    0x1225: v1225(0x162a) = CONST 
    0x1228: JUMP v1225(0x162a)

    Begin block 0x162a
    prev=[0x1221], succ=[0x1229]
    =================================
    0x162b: v162b(0x0) = CONST 
    0x162d: v162d(0x3) = CONST 
    0x162f: v162f(0x0) = CONST 
    0x1632: v1632 = SLOAD v162d(0x3)
    0x1634: v1634(0x100) = CONST 
    0x1637: v1637(0x1) = EXP v1634(0x100), v162f(0x0)
    0x1639: v1639 = DIV v1632, v1637(0x1)
    0x163a: v163a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164f: v164f = AND v163a(0xffffffffffffffffffffffffffffffffffffffff), v1639
    0x1653: JUMP v1222(0x1229)

    Begin block 0x1229
    prev=[0x162a], succ=[0x1293, 0x1297]
    =================================
    0x122d: v122d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1242: v1242 = AND v122d(0xffffffffffffffffffffffffffffffffffffffff), v164f
    0x1243: v1243(0xbd9a548b) = CONST 
    0x1248: v1248(0x0) = CONST 
    0x124a: v124a(0x40) = CONST 
    0x124c: v124c = MLOAD v124a(0x40)
    0x124d: v124d(0x60) = CONST 
    0x124f: v124f = ADD v124d(0x60), v124c
    0x1250: MSTORE v124f, v1248(0x0)
    0x1251: v1251(0x40) = CONST 
    0x1253: v1253 = MLOAD v1251(0x40)
    0x1255: v1255(0xffffffff) = CONST 
    0x125a: v125a(0xbd9a548b) = AND v1255(0xffffffff), v1243(0xbd9a548b)
    0x125b: v125b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1279: v1279(0xbd9a548b00000000000000000000000000000000000000000000000000000000) = MUL v125b(0x100000000000000000000000000000000000000000000000000000000), v125a(0xbd9a548b)
    0x127b: MSTORE v1253, v1279(0xbd9a548b00000000000000000000000000000000000000000000000000000000)
    0x127c: v127c(0x4) = CONST 
    0x127e: v127e = ADD v127c(0x4), v1253
    0x127f: v127f(0x60) = CONST 
    0x1281: v1281(0x40) = CONST 
    0x1283: v1283 = MLOAD v1281(0x40)
    0x1286: v1286 = SUB v127e, v1283
    0x1288: v1288(0x0) = CONST 
    0x128c: v128c = EXTCODESIZE v1242
    0x128d: v128d = ISZERO v128c
    0x128e: v128e = ISZERO v128d
    0x128f: v128f(0x1297) = CONST 
    0x1292: JUMPI v128f(0x1297), v128e

    Begin block 0x1293
    prev=[0x1229], succ=[]
    =================================
    0x1293: v1293(0x0) = CONST 
    0x1296: REVERT v1293(0x0), v1293(0x0)

    Begin block 0x1297
    prev=[0x1229], succ=[0x12a4, 0x12a8]
    =================================
    0x1298: v1298(0x2c6) = CONST 
    0x129b: v129b = GAS 
    0x129c: v129c = SUB v129b, v1298(0x2c6)
    0x129d: v129d = CALL v129c, v1242, v1288(0x0), v1283, v1286, v1283, v127f(0x60)
    0x129e: v129e = ISZERO v129d
    0x129f: v129f = ISZERO v129e
    0x12a0: v12a0(0x12a8) = CONST 
    0x12a3: JUMPI v12a0(0x12a8), v129f

    Begin block 0x12a4
    prev=[0x1297], succ=[]
    =================================
    0x12a4: v12a4(0x0) = CONST 
    0x12a7: REVERT v12a4(0x0), v12a4(0x0)

    Begin block 0x12a8
    prev=[0x1297], succ=[0x12d3, 0x1331]
    =================================
    0x12ac: v12ac(0x40) = CONST 
    0x12ae: v12ae = MLOAD v12ac(0x40)
    0x12b0: v12b0 = MLOAD v12ae
    0x12b2: v12b2(0x20) = CONST 
    0x12b4: v12b4 = ADD v12b2(0x20), v12ae
    0x12b6: v12b6 = MLOAD v12b4
    0x12b8: v12b8(0x20) = CONST 
    0x12ba: v12ba = ADD v12b8(0x20), v12b4
    0x12bc: v12bc = MLOAD v12ba
    0x12c6: v12c6(0x0) = CONST 
    0x12c8: v12c8(0x1) = ISZERO v12c6(0x0)
    0x12c9: v12c9(0x0) = ISZERO v12c8(0x1)
    0x12cb: v12cb = ISZERO v11c3arg0
    0x12cc: v12cc = ISZERO v12cb
    0x12cd: v12cd = EQ v12cc, v12c9(0x0)
    0x12ce: v12ce = ISZERO v12cd
    0x12cf: v12cf(0x1331) = CONST 
    0x12d2: JUMPI v12cf(0x1331), v12ce

    Begin block 0x12d3
    prev=[0x12a8], succ=[0x12e6]
    =================================
    0x12d3: v12d3(0x12e6) = CONST 
    0x12d6: v12d6(0x4) = CONST 
    0x12d8: v12d8 = SLOAD v12d6(0x4)
    0x12d9: v12d9(0xde0b6b3a7640000) = CONST 
    0x12e2: v12e2(0x1654) = CONST 
    0x12e5: v12e5_0 = CALLPRIVATE v12e2(0x1654), v12d9(0xde0b6b3a7640000), v12d8, v12d3(0x12e6)

    Begin block 0x12e6
    prev=[0x12d3], succ=[0x12fa]
    =================================
    0x12e7: v12e7(0x12fa) = CONST 
    0x12ea: v12ea(0x5) = CONST 
    0x12ec: v12ec = SLOAD v12ea(0x5)
    0x12ed: v12ed(0xde0b6b3a7640000) = CONST 
    0x12f6: v12f6(0x1654) = CONST 
    0x12f9: v12f9_0 = CALLPRIVATE v12f6(0x1654), v12ed(0xde0b6b3a7640000), v12ec, v12e7(0x12fa)

    Begin block 0x12fa
    prev=[0x12e6], succ=[0x130e]
    =================================
    0x12fb: v12fb(0x130e) = CONST 
    0x12fe: v12fe(0x7) = CONST 
    0x1300: v1300 = SLOAD v12fe(0x7)
    0x1301: v1301(0xde0b6b3a7640000) = CONST 
    0x130a: v130a(0x1654) = CONST 
    0x130d: v130d_0 = CALLPRIVATE v130a(0x1654), v1301(0xde0b6b3a7640000), v1300, v12fb(0x130e)

    Begin block 0x130e
    prev=[0x12fa], succ=[0x4316f]
    =================================
    0x1311: v1311(0x9) = CONST 
    0x1313: v1313(0x0) = CONST 
    0x1316: v1316 = SLOAD v1311(0x9)
    0x1318: v1318(0x100) = CONST 
    0x131b: v131b(0x1) = EXP v1318(0x100), v1313(0x0)
    0x131d: v131d = DIV v1316, v131b(0x1)
    0x131e: v131e(0xff) = CONST 
    0x1320: v1320 = AND v131e(0xff), v131d
    0x132d: v132d(0x4316f) = CONST 
    0x1330: JUMP v132d(0x4316f)

    Begin block 0x4316f
    prev=[0x130e], succ=[]
    =================================
    0x4316f_0x4: v4316f_4 = PHI v11c7(0x0), v121e
    0x4317a: RETURNPRIVATE v11c3arg2, v1320, v12b0, v4316f_4, v130d_0, v12f9_0, v12e5_0

    Begin block 0x1331
    prev=[0x12a8], succ=[0x133f, 0x136a]
    =================================
    0x1332: v1332(0x1) = CONST 
    0x1334: v1334(0x0) = ISZERO v1332(0x1)
    0x1335: v1335(0x1) = ISZERO v1334(0x0)
    0x1337: v1337 = ISZERO v11c3arg0
    0x1338: v1338 = ISZERO v1337
    0x1339: v1339 = EQ v1338, v1335(0x1)
    0x133a: v133a = ISZERO v1339
    0x133b: v133b(0x136a) = CONST 
    0x133e: JUMPI v133b(0x136a), v133a

    Begin block 0x133f
    prev=[0x1331], succ=[0x4319a]
    =================================
    0x133f: v133f(0x4) = CONST 
    0x1341: v1341 = SLOAD v133f(0x4)
    0x1342: v1342(0x5) = CONST 
    0x1344: v1344 = SLOAD v1342(0x5)
    0x1345: v1345(0x7) = CONST 
    0x1347: v1347 = SLOAD v1345(0x7)
    0x134a: v134a(0x9) = CONST 
    0x134c: v134c(0x0) = CONST 
    0x134f: v134f = SLOAD v134a(0x9)
    0x1351: v1351(0x100) = CONST 
    0x1354: v1354(0x1) = EXP v1351(0x100), v134c(0x0)
    0x1356: v1356 = DIV v134f, v1354(0x1)
    0x1357: v1357(0xff) = CONST 
    0x1359: v1359 = AND v1357(0xff), v1356
    0x1366: v1366(0x4319a) = CONST 
    0x1369: JUMP v1366(0x4319a)

    Begin block 0x4319a
    prev=[0x133f], succ=[]
    =================================
    0x4319a_0x4: v4319a_4 = PHI v11c7(0x0), v121e
    0x431a5: RETURNPRIVATE v11c3arg2, v1359, v12b0, v4319a_4, v1347, v1344, v1341

    Begin block 0x136a
    prev=[0x1331], succ=[0x5e9e7]
    =================================
    0x11366: v11366(0x5e9e7) = CONST 
    0x11386: JUMP v11366(0x5e9e7)

    Begin block 0x5e9e7
    prev=[0x136a], succ=[0x8385e]
    =================================
    0x6f3e2: v6f3e2(0x8385e) = CONST 
    0x6f402: JUMP v6f3e2(0x8385e)

    Begin block 0x8385e
    prev=[0x5e9e7], succ=[]
    =================================
    0x8385e_0x4: v8385e_4 = PHI v11c7(0x0), v121e
    0x83869: RETURNPRIVATE v11c3arg2, v11ca(0x0), v11ca(0x0), v8385e_4, v11c7(0x0), v11c4(0x0), v11c4(0x0)

    Begin block 0x32734
    prev=[0x11f6], succ=[0x83811]
    =================================
    0x4312f: v4312f(0x83811) = CONST 
    0x4314f: JUMP v4312f(0x83811)

    Begin block 0x83811
    prev=[0x32734], succ=[]
    =================================
    0x8381c: RETURNPRIVATE v11c3arg2, v11ca(0x0), v11ca(0x0), v11c7(0x0), v11c7(0x0), v11c4(0x0), v11c4(0x0)

}

function 0x1378(v1378arg0) private {
    Begin block 0x1378
    prev=[], succ=[0x1386, 0x431c5]
    =================================
    0x1379: v1379(0x0) = CONST 
    0x137b: v137b(0x6) = CONST 
    0x137d: v137d = SLOAD v137b(0x6)
    0x137e: v137e = TIMESTAMP 
    0x137f: v137f = LT v137e, v137d
    0x1380: v1380 = ISZERO v137f
    0x1381: v1381 = ISZERO v1380
    0x1382: v1382(0x431c5) = CONST 
    0x1385: JUMPI v1382(0x431c5), v1381

    Begin block 0x1386
    prev=[0x1378], succ=[0x139c, 0x13b4]
    =================================
    0x1386: v1386(0x9) = CONST 
    0x1388: v1388(0x0) = CONST 
    0x138b: v138b = SLOAD v1386(0x9)
    0x138d: v138d(0x100) = CONST 
    0x1390: v1390(0x1) = EXP v138d(0x100), v1388(0x0)
    0x1392: v1392 = DIV v138b, v1390(0x1)
    0x1393: v1393(0xff) = CONST 
    0x1395: v1395 = AND v1393(0xff), v1392
    0x1396: v1396 = ISZERO v1395
    0x1398: v1398(0x13b4) = CONST 
    0x139b: JUMPI v1398(0x13b4), v1396

    Begin block 0x139c
    prev=[0x1386], succ=[0x13b4]
    =================================
    0x139d: v139d(0x1) = CONST 
    0x139f: v139f(0x0) = ISZERO v139d(0x1)
    0x13a0: v13a0(0x1) = ISZERO v139f(0x0)
    0x13a1: v13a1(0x9) = CONST 
    0x13a3: v13a3(0x3) = CONST 
    0x13a6: v13a6 = SLOAD v13a1(0x9)
    0x13a8: v13a8(0x100) = CONST 
    0x13ab: v13ab(0x1000000) = EXP v13a8(0x100), v13a3(0x3)
    0x13ad: v13ad = DIV v13a6, v13ab(0x1000000)
    0x13ae: v13ae(0xff) = CONST 
    0x13b0: v13b0 = AND v13ae(0xff), v13ad
    0x13b1: v13b1 = ISZERO v13b0
    0x13b2: v13b2 = ISZERO v13b1
    0x13b3: v13b3 = EQ v13b2, v13a0(0x1)
    0x12766: v12766(0x13b4) = CONST 
    0x12786: JUMP v12766(0x13b4)

    Begin block 0x13b4
    prev=[0x1386, 0x139c], succ=[0x13bb, 0x140e]
    =================================
    0x13b4_0x0: v13b4_0 = PHI v1396, v13b3
    0x13b6: v13b6 = ISZERO v13b4_0
    0x13b7: v13b7(0x140e) = CONST 
    0x13ba: JUMPI v13b7(0x140e), v13b6

    Begin block 0x13bb
    prev=[0x13b4], succ=[0x140e]
    =================================
    0x13bc: v13bc(0x1) = CONST 
    0x13be: v13be(0x0) = CONST 
    0x13c1: v13c1 = SLOAD v13bc(0x1)
    0x13c3: v13c3(0x100) = CONST 
    0x13c6: v13c6(0x1) = EXP v13c3(0x100), v13be(0x0)
    0x13c8: v13c8 = DIV v13c1, v13c6(0x1)
    0x13c9: v13c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13de: v13de = AND v13c9(0xffffffffffffffffffffffffffffffffffffffff), v13c8
    0x13df: v13df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f4: v13f4 = AND v13df(0xffffffffffffffffffffffffffffffffffffffff), v13de
    0x13f5: v13f5 = CALLER 
    0x13f6: v13f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140b: v140b = AND v13f6(0xffffffffffffffffffffffffffffffffffffffff), v13f5
    0x140c: v140c = EQ v140b, v13f4
    0x140d: v140d = ISZERO v140c
    0x13166: v13166(0x140e) = CONST 
    0x13186: JUMP v13166(0x140e)

    Begin block 0x140e
    prev=[0x13b4, 0x13bb], succ=[0x1414, 0x431e7]
    =================================
    0x140e_0x0: v140e_0 = PHI v1396, v13b3, v140d
    0x140f: v140f = ISZERO v140e_0
    0x1410: v1410(0x431e7) = CONST 
    0x1413: JUMPI v1410(0x431e7), v140f

    Begin block 0x1414
    prev=[0x140e], succ=[0x14a4, 0x15d8]
    =================================
    0x1414: v1414(0x8) = CONST 
    0x1416: v1416(0x0) = CONST 
    0x1418: v1418 = CALLER 
    0x1419: v1419(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142e: v142e = AND v1419(0xffffffffffffffffffffffffffffffffffffffff), v1418
    0x142f: v142f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1444: v1444 = AND v142f(0xffffffffffffffffffffffffffffffffffffffff), v142e
    0x1446: MSTORE v1416(0x0), v1444
    0x1447: v1447(0x20) = CONST 
    0x1449: v1449(0x20) = ADD v1447(0x20), v1416(0x0)
    0x144c: MSTORE v1449(0x20), v1414(0x8)
    0x144d: v144d(0x20) = CONST 
    0x144f: v144f(0x40) = ADD v144d(0x20), v1449(0x20)
    0x1450: v1450(0x0) = CONST 
    0x1452: v1452 = SHA3 v1450(0x0), v144f(0x40)
    0x1453: v1453 = SLOAD v1452
    0x1456: v1456(0x0) = CONST 
    0x1458: v1458(0x8) = CONST 
    0x145a: v145a(0x0) = CONST 
    0x145c: v145c = CALLER 
    0x145d: v145d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1472: v1472 = AND v145d(0xffffffffffffffffffffffffffffffffffffffff), v145c
    0x1473: v1473(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1488: v1488 = AND v1473(0xffffffffffffffffffffffffffffffffffffffff), v1472
    0x148a: MSTORE v145a(0x0), v1488
    0x148b: v148b(0x20) = CONST 
    0x148d: v148d(0x20) = ADD v148b(0x20), v145a(0x0)
    0x1490: MSTORE v148d(0x20), v1458(0x8)
    0x1491: v1491(0x20) = CONST 
    0x1493: v1493(0x40) = ADD v1491(0x20), v148d(0x20)
    0x1494: v1494(0x0) = CONST 
    0x1496: v1496 = SHA3 v1494(0x0), v1493(0x40)
    0x1499: SSTORE v1496, v1456(0x0)
    0x149b: v149b(0x0) = CONST 
    0x149e: v149e = GT v1453, v149b(0x0)
    0x149f: v149f = ISZERO v149e
    0x14a0: v14a0(0x15d8) = CONST 
    0x14a3: JUMPI v14a0(0x15d8), v149f

    Begin block 0x14a4
    prev=[0x1414], succ=[0x14c5, 0x14c9]
    =================================
    0x14a5: v14a5 = ADDRESS 
    0x14a6: v14a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14bb: v14bb = AND v14a6(0xffffffffffffffffffffffffffffffffffffffff), v14a5
    0x14bc: v14bc = BALANCE v14bb
    0x14bd: v14bd = LT v14bc, v1453
    0x14be: v14be = ISZERO v14bd
    0x14bf: v14bf = ISZERO v14be
    0x14c0: v14c0 = ISZERO v14bf
    0x14c1: v14c1(0x14c9) = CONST 
    0x14c4: JUMPI v14c1(0x14c9), v14c0

    Begin block 0x14c5
    prev=[0x14a4], succ=[]
    =================================
    0x14c5: v14c5(0x0) = CONST 
    0x14c8: REVERT v14c5(0x0), v14c5(0x0)

    Begin block 0x14c9
    prev=[0x14a4], succ=[0x1504, 0x1592]
    =================================
    0x14ca: v14ca = CALLER 
    0x14cb: v14cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e0: v14e0 = AND v14cb(0xffffffffffffffffffffffffffffffffffffffff), v14ca
    0x14e1: v14e1(0x8fc) = CONST 
    0x14e7: v14e7 = ISZERO v1453
    0x14e8: v14e8 = MUL v14e7, v14e1(0x8fc)
    0x14ea: v14ea(0x40) = CONST 
    0x14ec: v14ec = MLOAD v14ea(0x40)
    0x14ed: v14ed(0x0) = CONST 
    0x14ef: v14ef(0x40) = CONST 
    0x14f1: v14f1 = MLOAD v14ef(0x40)
    0x14f4: v14f4 = SUB v14ec, v14f1
    0x14f9: v14f9 = CALL v14e8, v14e0, v1453, v14f1, v14f4, v14f1, v14ed(0x0)
    0x14ff: v14ff = ISZERO v14f9
    0x1500: v1500(0x1592) = CONST 
    0x1503: JUMPI v1500(0x1592), v14ff

    Begin block 0x1504
    prev=[0x14c9], succ=[0x1587]
    =================================
    0x1504: v1504(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x1525: v1525 = CALLER 
    0x1527: v1527(0x0) = CONST 
    0x1529: v1529(0x40) = CONST 
    0x152b: v152b = MLOAD v1529(0x40)
    0x152e: v152e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1543: v1543 = AND v152e(0xffffffffffffffffffffffffffffffffffffffff), v1525
    0x1544: v1544(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1559: v1559 = AND v1544(0xffffffffffffffffffffffffffffffffffffffff), v1543
    0x155b: MSTORE v152b, v1559
    0x155c: v155c(0x20) = CONST 
    0x155e: v155e = ADD v155c(0x20), v152b
    0x1561: MSTORE v155e, v1453
    0x1562: v1562(0x20) = CONST 
    0x1564: v1564 = ADD v1562(0x20), v155e
    0x1566: v1566(0x1) = ISZERO v1527(0x0)
    0x1567: v1567(0x0) = ISZERO v1566(0x1)
    0x1568: v1568(0x1) = ISZERO v1567(0x0)
    0x1569: v1569(0x0) = ISZERO v1568(0x1)
    0x156b: MSTORE v1564, v1569(0x0)
    0x156c: v156c(0x20) = CONST 
    0x156e: v156e = ADD v156c(0x20), v1564
    0x1574: v1574(0x40) = CONST 
    0x1576: v1576 = MLOAD v1574(0x40)
    0x1579: v1579 = SUB v156e, v1576
    0x157b: LOG1 v1576, v1579, v1504(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x157c: v157c(0x1587) = CONST 
    0x157f: v157f(0x7) = CONST 
    0x1581: v1581 = SLOAD v157f(0x7)
    0x1583: v1583(0x89e) = CONST 
    0x1586: v1586_0 = CALLPRIVATE v1583(0x89e), v1453, v1581, v157c(0x1587)

    Begin block 0x1587
    prev=[0x1504], succ=[0x15d7]
    =================================
    0x1588: v1588(0x7) = CONST 
    0x158c: SSTORE v1588(0x7), v1586_0
    0x158e: v158e(0x15d7) = CONST 
    0x1591: JUMP v158e(0x15d7)

    Begin block 0x15d7
    prev=[0x1587, 0x1592], succ=[0x15d8]
    =================================
    0x14566: v14566(0x15d8) = CONST 
    0x14586: JUMP v14566(0x15d8)

    Begin block 0x15d8
    prev=[0x1414, 0x15d7], succ=[0x6f422]
    =================================
    0x14f66: v14f66(0x6f422) = CONST 
    0x14f86: JUMP v14f66(0x6f422)

    Begin block 0x6f422
    prev=[0x15d8], succ=[0x8383c]
    =================================
    0x837af: v837af(0x8383c) = CONST 
    0x837cf: JUMP v837af(0x8383c)

    Begin block 0x8383c
    prev=[0x6f422], succ=[]
    =================================
    0x8383e: RETURNPRIVATE v1378arg0

    Begin block 0x1592
    prev=[0x14c9], succ=[0x15d7]
    =================================
    0x1594: v1594(0x8) = CONST 
    0x1596: v1596(0x0) = CONST 
    0x1598: v1598 = CALLER 
    0x1599: v1599(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ae: v15ae = AND v1599(0xffffffffffffffffffffffffffffffffffffffff), v1598
    0x15af: v15af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c4: v15c4 = AND v15af(0xffffffffffffffffffffffffffffffffffffffff), v15ae
    0x15c6: MSTORE v1596(0x0), v15c4
    0x15c7: v15c7(0x20) = CONST 
    0x15c9: v15c9(0x20) = ADD v15c7(0x20), v1596(0x0)
    0x15cc: MSTORE v15c9(0x20), v1594(0x8)
    0x15cd: v15cd(0x20) = CONST 
    0x15cf: v15cf(0x40) = ADD v15cd(0x20), v15c9(0x20)
    0x15d0: v15d0(0x0) = CONST 
    0x15d2: v15d2 = SHA3 v15d0(0x0), v15cf(0x40)
    0x15d5: SSTORE v15d2, v1453
    0x13b66: v13b66(0x15d7) = CONST 
    0x13b86: JUMP v13b66(0x15d7)

    Begin block 0x431e7
    prev=[0x140e], succ=[0x838aa]
    =================================
    0x57574: v57574(0x838aa) = CONST 
    0x57594: JUMP v57574(0x838aa)

    Begin block 0x838aa
    prev=[0x431e7], succ=[]
    =================================
    0x838ac: RETURNPRIVATE v1378arg0

    Begin block 0x431c5
    prev=[0x1378], succ=[]
    =================================
    0x431c7: RETURNPRIVATE v1378arg0

}

function 0x1654(v1654arg0, v1654arg1, v1654arg2) private {
    Begin block 0x1654
    prev=[], succ=[0x1660, 0x1664]
    =================================
    0x1655: v1655(0x0) = CONST 
    0x1659: v1659 = GT v1654arg0, v1655(0x0)
    0x165a: v165a = ISZERO v1659
    0x165b: v165b = ISZERO v165a
    0x165c: v165c(0x1664) = CONST 
    0x165f: JUMPI v165c(0x1664), v165b

    Begin block 0x1660
    prev=[0x1654], succ=[]
    =================================
    0x1660: v1660(0x0) = CONST 
    0x1663: REVERT v1660(0x0), v1660(0x0)

    Begin block 0x1664
    prev=[0x1654], succ=[0x166e, 0x166f]
    =================================
    0x1668: v1668 = ISZERO v1654arg0
    0x1669: v1669 = ISZERO v1668
    0x166a: v166a(0x166f) = CONST 
    0x166d: JUMPI v166a(0x166f), v1669

    Begin block 0x166e
    prev=[0x1664], succ=[]
    =================================
    0x166e: THROW 

    Begin block 0x166f
    prev=[0x1664], succ=[]
    =================================
    0x1670: v1670 = DIV v1654arg1, v1654arg0
    0x1677: RETURNPRIVATE v1654arg2, v1670

}

function viewMyContribution(bool)() public {
    Begin block 0x3e7
    prev=[], succ=[0x3ee, 0x3f2]
    =================================
    0x3e8: v3e8 = CALLVALUE 
    0x3e9: v3e9 = ISZERO v3e8
    0x3ea: v3ea(0x3f2) = CONST 
    0x3ed: JUMPI v3ea(0x3f2), v3e9

    Begin block 0x3ee
    prev=[0x3e7], succ=[]
    =================================
    0x3ee: v3ee(0x0) = CONST 
    0x3f1: REVERT v3ee(0x0), v3ee(0x0)

    Begin block 0x3f2
    prev=[0x3e7], succ=[0x40a]
    =================================
    0x3f3: v3f3(0x40a) = CONST 
    0x3f6: v3f6(0x4) = CONST 
    0x3fa: v3fa = CALLDATALOAD v3f6(0x4)
    0x3fb: v3fb = ISZERO v3fa
    0x3fc: v3fc = ISZERO v3fb
    0x3fe: v3fe(0x20) = CONST 
    0x400: v400(0x24) = ADD v3fe(0x20), v3f6(0x4)
    0x406: v406(0x8ba) = CONST 
    0x409: v409_0 = CALLPRIVATE v406(0x8ba), v3fc, v3f3(0x40a)

    Begin block 0x40a
    prev=[0x3f2], succ=[]
    =================================
    0x40b: v40b(0x40) = CONST 
    0x40d: v40d = MLOAD v40b(0x40)
    0x411: MSTORE v40d, v409_0
    0x412: v412(0x20) = CONST 
    0x414: v414 = ADD v412(0x20), v40d
    0x418: v418(0x40) = CONST 
    0x41a: v41a = MLOAD v418(0x40)
    0x41d: v41d = SUB v414, v41a
    0x41f: RETURN v41a, v41d

}

function checkGoalReached()() public {
    Begin block 0x420
    prev=[], succ=[0x427, 0x42b]
    =================================
    0x421: v421 = CALLVALUE 
    0x422: v422 = ISZERO v421
    0x423: v423(0x42b) = CONST 
    0x426: JUMPI v423(0x42b), v422

    Begin block 0x427
    prev=[0x420], succ=[]
    =================================
    0x427: v427(0x0) = CONST 
    0x42a: REVERT v427(0x0), v427(0x0)

    Begin block 0x42b
    prev=[0x420], succ=[0x433]
    =================================
    0x42c: v42c(0x433) = CONST 
    0x42f: v42f(0x935) = CONST 
    0x432: CALLPRIVATE v42f(0x935), v42c(0x433)

    Begin block 0x433
    prev=[0x42b], succ=[]
    =================================
    0x434: STOP 

}

function endOfRewards(bool)() public {
    Begin block 0x435
    prev=[], succ=[0x43c, 0x440]
    =================================
    0x436: v436 = CALLVALUE 
    0x437: v437 = ISZERO v436
    0x438: v438(0x440) = CONST 
    0x43b: JUMPI v438(0x440), v437

    Begin block 0x43c
    prev=[0x435], succ=[]
    =================================
    0x43c: v43c(0x0) = CONST 
    0x43f: REVERT v43c(0x0), v43c(0x0)

    Begin block 0x440
    prev=[0x435], succ=[0xa5a]
    =================================
    0x441: v441(0x458) = CONST 
    0x444: v444(0x4) = CONST 
    0x448: v448 = CALLDATALOAD v444(0x4)
    0x449: v449 = ISZERO v448
    0x44a: v44a = ISZERO v449
    0x44c: v44c(0x20) = CONST 
    0x44e: v44e(0x24) = ADD v44c(0x20), v444(0x4)
    0x454: v454(0xa5a) = CONST 
    0x457: JUMP v454(0xa5a)

    Begin block 0xa5a
    prev=[0x440], succ=[0xab2, 0xab6]
    =================================
    0xa5b: va5b(0x1) = CONST 
    0xa5d: va5d(0x0) = CONST 
    0xa60: va60 = SLOAD va5b(0x1)
    0xa62: va62(0x100) = CONST 
    0xa65: va65(0x1) = EXP va62(0x100), va5d(0x0)
    0xa67: va67 = DIV va60, va65(0x1)
    0xa68: va68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7d: va7d = AND va68(0xffffffffffffffffffffffffffffffffffffffff), va67
    0xa7e: va7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa93: va93 = AND va7e(0xffffffffffffffffffffffffffffffffffffffff), va7d
    0xa94: va94 = CALLER 
    0xa95: va95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaa: vaaa = AND va95(0xffffffffffffffffffffffffffffffffffffffff), va94
    0xaab: vaab = EQ vaaa, va93
    0xaac: vaac = ISZERO vaab
    0xaad: vaad = ISZERO vaac
    0xaae: vaae(0xab6) = CONST 
    0xab1: JUMPI vaae(0xab6), vaad

    Begin block 0xab2
    prev=[0xa5a], succ=[]
    =================================
    0xab2: vab2(0x0) = CONST 
    0xab5: REVERT vab2(0x0), vab2(0x0)

    Begin block 0xab6
    prev=[0xa5a], succ=[0x458]
    =================================
    0xab8: vab8 = ISZERO v44a
    0xab9: vab9 = ISZERO vab8
    0xaba: vaba(0x9) = CONST 
    0xabc: vabc(0x5) = CONST 
    0xabf: vabf = SLOAD vaba(0x9)
    0xac1: vac1(0x100) = CONST 
    0xac4: vac4(0x10000000000) = EXP vac1(0x100), vabc(0x5)
    0xaca: JUMP v441(0x458)

    Begin block 0x458
    prev=[0xab6], succ=[]
    =================================
    0x459: STOP 

}

function setFundingGoal(uint256,bool)() public {
    Begin block 0x45a
    prev=[], succ=[0x461, 0x465]
    =================================
    0x45b: v45b = CALLVALUE 
    0x45c: v45c = ISZERO v45b
    0x45d: v45d(0x465) = CONST 
    0x460: JUMPI v45d(0x465), v45c

    Begin block 0x461
    prev=[0x45a], succ=[]
    =================================
    0x461: v461(0x0) = CONST 
    0x464: REVERT v461(0x0), v461(0x0)

    Begin block 0x465
    prev=[0x45a], succ=[0xacb]
    =================================
    0x466: v466(0x486) = CONST 
    0x469: v469(0x4) = CONST 
    0x46d: v46d = CALLDATALOAD v469(0x4)
    0x46f: v46f(0x20) = CONST 
    0x471: v471(0x24) = ADD v46f(0x20), v469(0x4)
    0x476: v476 = CALLDATALOAD v471(0x24)
    0x477: v477 = ISZERO v476
    0x478: v478 = ISZERO v477
    0x47a: v47a(0x20) = CONST 
    0x47c: v47c(0x44) = ADD v47a(0x20), v471(0x24)
    0x482: v482(0xacb) = CONST 
    0x485: JUMP v482(0xacb)

    Begin block 0xacb
    prev=[0x465], succ=[0xb25, 0xb29]
    =================================
    0xacc: vacc(0x0) = CONST 
    0xace: vace(0x1) = CONST 
    0xad0: vad0(0x0) = CONST 
    0xad3: vad3 = SLOAD vace(0x1)
    0xad5: vad5(0x100) = CONST 
    0xad8: vad8(0x1) = EXP vad5(0x100), vad0(0x0)
    0xada: vada = DIV vad3, vad8(0x1)
    0xadb: vadb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf0: vaf0 = AND vadb(0xffffffffffffffffffffffffffffffffffffffff), vada
    0xaf1: vaf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb06: vb06 = AND vaf1(0xffffffffffffffffffffffffffffffffffffffff), vaf0
    0xb07: vb07 = CALLER 
    0xb08: vb08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1d: vb1d = AND vb08(0xffffffffffffffffffffffffffffffffffffffff), vb07
    0xb1e: vb1e = EQ vb1d, vb06
    0xb1f: vb1f = ISZERO vb1e
    0xb20: vb20 = ISZERO vb1f
    0xb21: vb21(0xb29) = CONST 
    0xb24: JUMPI vb21(0xb29), vb20

    Begin block 0xb25
    prev=[0xacb], succ=[]
    =================================
    0xb25: vb25(0x0) = CONST 
    0xb28: REVERT vb25(0x0), vb25(0x0)

    Begin block 0xb29
    prev=[0xacb], succ=[0xb46, 0xb4f]
    =================================
    0xb2a: vb2a(0x0) = CONST 
    0xb2c: vb2c(0x1) = ISZERO vb2a(0x0)
    0xb2d: vb2d(0x0) = ISZERO vb2c(0x1)
    0xb2e: vb2e(0x9) = CONST 
    0xb30: vb30(0x4) = CONST 
    0xb33: vb33 = SLOAD vb2e(0x9)
    0xb35: vb35(0x100) = CONST 
    0xb38: vb38(0x100000000) = EXP vb35(0x100), vb30(0x4)
    0xb3a: vb3a = DIV vb33, vb38(0x100000000)
    0xb3b: vb3b(0xff) = CONST 
    0xb3d: vb3d = AND vb3b(0xff), vb3a
    0xb3e: vb3e = ISZERO vb3d
    0xb3f: vb3f = ISZERO vb3e
    0xb40: vb40 = EQ vb3f, vb2d(0x0)
    0xb42: vb42(0xb4f) = CONST 
    0xb45: JUMPI vb42(0xb4f), vb40

    Begin block 0xb46
    prev=[0xb29], succ=[0xb4f]
    =================================
    0xb47: vb47(0x1) = CONST 
    0xb49: vb49(0x0) = ISZERO vb47(0x1)
    0xb4a: vb4a(0x1) = ISZERO vb49(0x0)
    0xb4c: vb4c = ISZERO v478
    0xb4d: vb4d = ISZERO vb4c
    0xb4e: vb4e = EQ vb4d, vb4a(0x1)
    0x8766: v8766(0xb4f) = CONST 
    0x8786: JUMP v8766(0xb4f)

    Begin block 0xb4f
    prev=[0xb29, 0xb46], succ=[0xb55, 0xb81]
    =================================
    0xb4f_0x0: vb4f_0 = PHI vb40, vb4e
    0xb50: vb50 = ISZERO vb4f_0
    0xb51: vb51(0xb81) = CONST 
    0xb54: JUMPI vb51(0xb81), vb50

    Begin block 0xb55
    prev=[0xb4f], succ=[0xb81]
    =================================
    0xb55: vb55(0xde0b6b3a7640000) = CONST 
    0xb5f: vb5f = MUL v46d, vb55(0xde0b6b3a7640000)
    0xb60: vb60(0x4) = CONST 
    0xb64: SSTORE vb60(0x4), vb5f
    0xb66: vb66(0x1) = CONST 
    0xb68: vb68(0x9) = CONST 
    0xb6a: vb6a(0x4) = CONST 
    0xb6c: vb6c(0x100) = CONST 
    0xb6f: vb6f(0x100000000) = EXP vb6c(0x100), vb6a(0x4)
    0xb71: vb71 = SLOAD vb68(0x9)
    0xb73: vb73(0xff) = CONST 
    0xb75: vb75(0xff00000000) = MUL vb73(0xff), vb6f(0x100000000)
    0xb76: vb76(0xffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffffff) = NOT vb75(0xff00000000)
    0xb77: vb77 = AND vb76(0xffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffffff), vb71
    0xb7a: vb7a(0x0) = ISZERO vb66(0x1)
    0xb7b: vb7b(0x1) = ISZERO vb7a(0x0)
    0xb7c: vb7c(0x100000000) = MUL vb7b(0x1), vb6f(0x100000000)
    0xb7d: vb7d = OR vb7c(0x100000000), vb77
    0xb7f: SSTORE vb68(0x9), vb7d
    0x9166: v9166(0xb81) = CONST 
    0x9186: JUMP v9166(0xb81)

    Begin block 0xb81
    prev=[0xb4f, 0xb55], succ=[0x486]
    =================================
    0xb82: vb82(0x1) = CONST 
    0xb8a: JUMP v466(0x486)

    Begin block 0x486
    prev=[0xb81], succ=[]
    =================================
    0x487: v487(0x40) = CONST 
    0x489: v489 = MLOAD v487(0x40)
    0x48c: v48c = ISZERO vb82(0x1)
    0x48d: v48d = ISZERO v48c
    0x48e: v48e = ISZERO v48d
    0x48f: v48f = ISZERO v48e
    0x491: MSTORE v489, v48f
    0x492: v492(0x20) = CONST 
    0x494: v494 = ADD v492(0x20), v489
    0x498: v498(0x40) = CONST 
    0x49a: v49a = MLOAD v498(0x40)
    0x49d: v49d = SUB v494, v49a
    0x49f: RETURN v49a, v49d

}

function viewAllControls(bool)() public {
    Begin block 0x4a0
    prev=[], succ=[0x4a7, 0x4ab]
    =================================
    0x4a1: v4a1 = CALLVALUE 
    0x4a2: v4a2 = ISZERO v4a1
    0x4a3: v4a3(0x4ab) = CONST 
    0x4a6: JUMPI v4a3(0x4ab), v4a2

    Begin block 0x4a7
    prev=[0x4a0], succ=[]
    =================================
    0x4a7: v4a7(0x0) = CONST 
    0x4aa: REVERT v4a7(0x0), v4a7(0x0)

    Begin block 0x4ab
    prev=[0x4a0], succ=[0x4c3]
    =================================
    0x4ac: v4ac(0x4c3) = CONST 
    0x4af: v4af(0x4) = CONST 
    0x4b3: v4b3 = CALLDATALOAD v4af(0x4)
    0x4b4: v4b4 = ISZERO v4b3
    0x4b5: v4b5 = ISZERO v4b4
    0x4b7: v4b7(0x20) = CONST 
    0x4b9: v4b9(0x24) = ADD v4b7(0x20), v4af(0x4)
    0x4bf: v4bf(0xb8b) = CONST 
    0x4c2: v4c2_0, v4c2_1, v4c2_2, v4c2_3, v4c2_4 = CALLPRIVATE v4bf(0xb8b), v4b5, v4ac(0x4c3)

    Begin block 0x4c3
    prev=[0x4ab], succ=[]
    =================================
    0x4c4: v4c4(0x40) = CONST 
    0x4c6: v4c6 = MLOAD v4c4(0x40)
    0x4c9: v4c9 = ISZERO v4c2_4
    0x4ca: v4ca = ISZERO v4c9
    0x4cb: v4cb = ISZERO v4ca
    0x4cc: v4cc = ISZERO v4cb
    0x4ce: MSTORE v4c6, v4cc
    0x4cf: v4cf(0x20) = CONST 
    0x4d1: v4d1 = ADD v4cf(0x20), v4c6
    0x4d3: v4d3 = ISZERO v4c2_3
    0x4d4: v4d4 = ISZERO v4d3
    0x4d5: v4d5 = ISZERO v4d4
    0x4d6: v4d6 = ISZERO v4d5
    0x4d8: MSTORE v4d1, v4d6
    0x4d9: v4d9(0x20) = CONST 
    0x4db: v4db = ADD v4d9(0x20), v4d1
    0x4dd: v4dd = ISZERO v4c2_2
    0x4de: v4de = ISZERO v4dd
    0x4df: v4df = ISZERO v4de
    0x4e0: v4e0 = ISZERO v4df
    0x4e2: MSTORE v4db, v4e0
    0x4e3: v4e3(0x20) = CONST 
    0x4e5: v4e5 = ADD v4e3(0x20), v4db
    0x4e7: v4e7 = ISZERO v4c2_1
    0x4e8: v4e8 = ISZERO v4e7
    0x4e9: v4e9 = ISZERO v4e8
    0x4ea: v4ea = ISZERO v4e9
    0x4ec: MSTORE v4e5, v4ea
    0x4ed: v4ed(0x20) = CONST 
    0x4ef: v4ef = ADD v4ed(0x20), v4e5
    0x4f1: v4f1 = ISZERO v4c2_0
    0x4f2: v4f2 = ISZERO v4f1
    0x4f3: v4f3 = ISZERO v4f2
    0x4f4: v4f4 = ISZERO v4f3
    0x4f6: MSTORE v4ef, v4f4
    0x4f7: v4f7(0x20) = CONST 
    0x4f9: v4f9 = ADD v4f7(0x20), v4ef
    0x501: v501(0x40) = CONST 
    0x503: v503 = MLOAD v501(0x40)
    0x506: v506 = SUB v4f9, v503
    0x508: RETURN v503, v506

}

function setContrAddr(address,address)() public {
    Begin block 0x509
    prev=[], succ=[0x510, 0x514]
    =================================
    0x50a: v50a = CALLVALUE 
    0x50b: v50b = ISZERO v50a
    0x50c: v50c(0x514) = CONST 
    0x50f: JUMPI v50c(0x514), v50b

    Begin block 0x510
    prev=[0x509], succ=[]
    =================================
    0x510: v510(0x0) = CONST 
    0x513: REVERT v510(0x0), v510(0x0)

    Begin block 0x514
    prev=[0x509], succ=[0xc65]
    =================================
    0x515: v515(0x55f) = CONST 
    0x518: v518(0x4) = CONST 
    0x51c: v51c = CALLDATALOAD v518(0x4)
    0x51d: v51d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x532: v532 = AND v51d(0xffffffffffffffffffffffffffffffffffffffff), v51c
    0x534: v534(0x20) = CONST 
    0x536: v536(0x24) = ADD v534(0x20), v518(0x4)
    0x53b: v53b = CALLDATALOAD v536(0x24)
    0x53c: v53c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x551: v551 = AND v53c(0xffffffffffffffffffffffffffffffffffffffff), v53b
    0x553: v553(0x20) = CONST 
    0x555: v555(0x44) = ADD v553(0x20), v536(0x24)
    0x55b: v55b(0xc65) = CONST 
    0x55e: JUMP v55b(0xc65)

    Begin block 0xc65
    prev=[0x514], succ=[0xcbf, 0xcc3]
    =================================
    0xc66: vc66(0x0) = CONST 
    0xc68: vc68(0x1) = CONST 
    0xc6a: vc6a(0x0) = CONST 
    0xc6d: vc6d = SLOAD vc68(0x1)
    0xc6f: vc6f(0x100) = CONST 
    0xc72: vc72(0x1) = EXP vc6f(0x100), vc6a(0x0)
    0xc74: vc74 = DIV vc6d, vc72(0x1)
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8a: vc8a = AND vc75(0xffffffffffffffffffffffffffffffffffffffff), vc74
    0xc8b: vc8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca0: vca0 = AND vc8b(0xffffffffffffffffffffffffffffffffffffffff), vc8a
    0xca1: vca1 = CALLER 
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb7: vcb7 = AND vca2(0xffffffffffffffffffffffffffffffffffffffff), vca1
    0xcb8: vcb8 = EQ vcb7, vca0
    0xcb9: vcb9 = ISZERO vcb8
    0xcba: vcba = ISZERO vcb9
    0xcbb: vcbb(0xcc3) = CONST 
    0xcbe: JUMPI vcbb(0xcc3), vcba

    Begin block 0xcbf
    prev=[0xc65], succ=[]
    =================================
    0xcbf: vcbf(0x0) = CONST 
    0xcc2: REVERT vcbf(0x0), vcbf(0x0)

    Begin block 0xcc3
    prev=[0xc65], succ=[0x55f]
    =================================
    0xcc5: vcc5(0x2) = CONST 
    0xcc7: vcc7(0x0) = CONST 
    0xcc9: vcc9(0x100) = CONST 
    0xccc: vccc(0x1) = EXP vcc9(0x100), vcc7(0x0)
    0xcce: vcce = SLOAD vcc5(0x2)
    0xcd0: vcd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce5: vce5(0xffffffffffffffffffffffffffffffffffffffff) = MUL vcd0(0xffffffffffffffffffffffffffffffffffffffff), vccc(0x1)
    0xce6: vce6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vce5(0xffffffffffffffffffffffffffffffffffffffff)
    0xce7: vce7 = AND vce6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcce
    0xcea: vcea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcff: vcff = AND vcea(0xffffffffffffffffffffffffffffffffffffffff), v532
    0xd00: vd00 = MUL vcff, vccc(0x1)
    0xd01: vd01 = OR vd00, vce7
    0xd03: SSTORE vcc5(0x2), vd01
    0xd06: vd06(0x3) = CONST 
    0xd08: vd08(0x0) = CONST 
    0xd0a: vd0a(0x100) = CONST 
    0xd0d: vd0d(0x1) = EXP vd0a(0x100), vd08(0x0)
    0xd0f: vd0f = SLOAD vd06(0x3)
    0xd11: vd11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd26: vd26(0xffffffffffffffffffffffffffffffffffffffff) = MUL vd11(0xffffffffffffffffffffffffffffffffffffffff), vd0d(0x1)
    0xd27: vd27(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd26(0xffffffffffffffffffffffffffffffffffffffff)
    0xd28: vd28 = AND vd27(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd0f
    0xd2b: vd2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd40: vd40 = AND vd2b(0xffffffffffffffffffffffffffffffffffffffff), v551
    0xd41: vd41 = MUL vd40, vd0d(0x1)
    0xd42: vd42 = OR vd41, vd28
    0xd44: SSTORE vd06(0x3), vd42
    0xd46: vd46(0x1) = CONST 
    0xd4e: JUMP v515(0x55f)

    Begin block 0x55f
    prev=[0xcc3], succ=[]
    =================================
    0x560: v560(0x40) = CONST 
    0x562: v562 = MLOAD v560(0x40)
    0x565: v565 = ISZERO vd46(0x1)
    0x566: v566 = ISZERO v565
    0x567: v567 = ISZERO v566
    0x568: v568 = ISZERO v567
    0x56a: MSTORE v562, v568
    0x56b: v56b(0x20) = CONST 
    0x56d: v56d = ADD v56b(0x20), v562
    0x571: v571(0x40) = CONST 
    0x573: v573 = MLOAD v571(0x40)
    0x576: v576 = SUB v56d, v573
    0x578: RETURN v573, v576

}

function unlockFundrBal(bool)() public {
    Begin block 0x579
    prev=[], succ=[0x580, 0x584]
    =================================
    0x57a: v57a = CALLVALUE 
    0x57b: v57b = ISZERO v57a
    0x57c: v57c(0x584) = CONST 
    0x57f: JUMPI v57c(0x584), v57b

    Begin block 0x580
    prev=[0x579], succ=[]
    =================================
    0x580: v580(0x0) = CONST 
    0x583: REVERT v580(0x0), v580(0x0)

    Begin block 0x584
    prev=[0x579], succ=[0x59c]
    =================================
    0x585: v585(0x59c) = CONST 
    0x588: v588(0x4) = CONST 
    0x58c: v58c = CALLDATALOAD v588(0x4)
    0x58d: v58d = ISZERO v58c
    0x58e: v58e = ISZERO v58d
    0x590: v590(0x20) = CONST 
    0x592: v592(0x24) = ADD v590(0x20), v588(0x4)
    0x598: v598(0xd4f) = CONST 
    0x59b: v59b_0 = CALLPRIVATE v598(0xd4f), v58e, v585(0x59c)

    Begin block 0x59c
    prev=[0x584], succ=[]
    =================================
    0x59d: v59d(0x40) = CONST 
    0x59f: v59f = MLOAD v59d(0x40)
    0x5a2: v5a2 = ISZERO v59b_0
    0x5a3: v5a3 = ISZERO v5a2
    0x5a4: v5a4 = ISZERO v5a3
    0x5a5: v5a5 = ISZERO v5a4
    0x5a7: MSTORE v59f, v5a5
    0x5a8: v5a8(0x20) = CONST 
    0x5aa: v5aa = ADD v5a8(0x20), v59f
    0x5ae: v5ae(0x40) = CONST 
    0x5b0: v5b0 = MLOAD v5ae(0x40)
    0x5b3: v5b3 = SUB v5aa, v5b0
    0x5b5: RETURN v5b0, v5b3

}

function balanceOf(address)() public {
    Begin block 0x5b6
    prev=[], succ=[0x5bd, 0x5c1]
    =================================
    0x5b7: v5b7 = CALLVALUE 
    0x5b8: v5b8 = ISZERO v5b7
    0x5b9: v5b9(0x5c1) = CONST 
    0x5bc: JUMPI v5b9(0x5c1), v5b8

    Begin block 0x5bd
    prev=[0x5b6], succ=[]
    =================================
    0x5bd: v5bd(0x0) = CONST 
    0x5c0: REVERT v5bd(0x0), v5bd(0x0)

    Begin block 0x5c1
    prev=[0x5b6], succ=[0xddc]
    =================================
    0x5c2: v5c2(0x5ed) = CONST 
    0x5c5: v5c5(0x4) = CONST 
    0x5c9: v5c9 = CALLDATALOAD v5c5(0x4)
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5df: v5df = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5e1: v5e1(0x20) = CONST 
    0x5e3: v5e3(0x24) = ADD v5e1(0x20), v5c5(0x4)
    0x5e9: v5e9(0xddc) = CONST 
    0x5ec: JUMP v5e9(0xddc)

    Begin block 0xddc
    prev=[0x5c1], succ=[0x5ed]
    =================================
    0xddd: vddd(0x8) = CONST 
    0xddf: vddf(0x20) = CONST 
    0xde1: MSTORE vddf(0x20), vddd(0x8)
    0xde3: vde3(0x0) = CONST 
    0xde5: MSTORE vde3(0x0), v5df
    0xde6: vde6(0x40) = CONST 
    0xde8: vde8(0x0) = CONST 
    0xdea: vdea = SHA3 vde8(0x0), vde6(0x40)
    0xdeb: vdeb(0x0) = CONST 
    0xdf1: vdf1 = SLOAD vdea
    0xdf3: JUMP v5c2(0x5ed)

    Begin block 0x5ed
    prev=[0xddc], succ=[]
    =================================
    0x5ee: v5ee(0x40) = CONST 
    0x5f0: v5f0 = MLOAD v5ee(0x40)
    0x5f4: MSTORE v5f0, vdf1
    0x5f5: v5f5(0x20) = CONST 
    0x5f7: v5f7 = ADD v5f5(0x20), v5f0
    0x5fb: v5fb(0x40) = CONST 
    0x5fd: v5fd = MLOAD v5fb(0x40)
    0x600: v600 = SUB v5f7, v5fd
    0x602: RETURN v5fd, v600

}

function withdrawFund(uint256,bool)() public {
    Begin block 0x603
    prev=[], succ=[0x60a, 0x60e]
    =================================
    0x604: v604 = CALLVALUE 
    0x605: v605 = ISZERO v604
    0x606: v606(0x60e) = CONST 
    0x609: JUMPI v606(0x60e), v605

    Begin block 0x60a
    prev=[0x603], succ=[]
    =================================
    0x60a: v60a(0x0) = CONST 
    0x60d: REVERT v60a(0x0), v60a(0x0)

    Begin block 0x60e
    prev=[0x603], succ=[0x62f]
    =================================
    0x60f: v60f(0x62f) = CONST 
    0x612: v612(0x4) = CONST 
    0x616: v616 = CALLDATALOAD v612(0x4)
    0x618: v618(0x20) = CONST 
    0x61a: v61a(0x24) = ADD v618(0x20), v612(0x4)
    0x61f: v61f = CALLDATALOAD v61a(0x24)
    0x620: v620 = ISZERO v61f
    0x621: v621 = ISZERO v620
    0x623: v623(0x20) = CONST 
    0x625: v625(0x44) = ADD v623(0x20), v61a(0x24)
    0x62b: v62b(0xdf4) = CONST 
    0x62e: v62e_0 = CALLPRIVATE v62b(0xdf4), v621, v616, v60f(0x62f)

    Begin block 0x62f
    prev=[0x60e], succ=[]
    =================================
    0x630: v630(0x40) = CONST 
    0x632: v632 = MLOAD v630(0x40)
    0x635: v635 = ISZERO v62e_0
    0x636: v636 = ISZERO v635
    0x637: v637 = ISZERO v636
    0x638: v638 = ISZERO v637
    0x63a: MSTORE v632, v638
    0x63b: v63b(0x20) = CONST 
    0x63d: v63d = ADD v63b(0x20), v632
    0x641: v641(0x40) = CONST 
    0x643: v643 = MLOAD v641(0x40)
    0x646: v646 = SUB v63d, v643
    0x648: RETURN v643, v646

}

function transferOr(address)() public {
    Begin block 0x649
    prev=[], succ=[0x650, 0x654]
    =================================
    0x64a: v64a = CALLVALUE 
    0x64b: v64b = ISZERO v64a
    0x64c: v64c(0x654) = CONST 
    0x64f: JUMPI v64c(0x654), v64b

    Begin block 0x650
    prev=[0x649], succ=[]
    =================================
    0x650: v650(0x0) = CONST 
    0x653: REVERT v650(0x0), v650(0x0)

    Begin block 0x654
    prev=[0x649], succ=[0xf5c]
    =================================
    0x655: v655(0x680) = CONST 
    0x658: v658(0x4) = CONST 
    0x65c: v65c = CALLDATALOAD v658(0x4)
    0x65d: v65d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x672: v672 = AND v65d(0xffffffffffffffffffffffffffffffffffffffff), v65c
    0x674: v674(0x20) = CONST 
    0x676: v676(0x24) = ADD v674(0x20), v658(0x4)
    0x67c: v67c(0xf5c) = CONST 
    0x67f: JUMP v67c(0xf5c)

    Begin block 0xf5c
    prev=[0x654], succ=[0xfb4, 0xfb8]
    =================================
    0xf5d: vf5d(0x1) = CONST 
    0xf5f: vf5f(0x0) = CONST 
    0xf62: vf62 = SLOAD vf5d(0x1)
    0xf64: vf64(0x100) = CONST 
    0xf67: vf67(0x1) = EXP vf64(0x100), vf5f(0x0)
    0xf69: vf69 = DIV vf62, vf67(0x1)
    0xf6a: vf6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7f: vf7f = AND vf6a(0xffffffffffffffffffffffffffffffffffffffff), vf69
    0xf80: vf80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf95: vf95 = AND vf80(0xffffffffffffffffffffffffffffffffffffffff), vf7f
    0xf96: vf96 = CALLER 
    0xf97: vf97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfac: vfac = AND vf97(0xffffffffffffffffffffffffffffffffffffffff), vf96
    0xfad: vfad = EQ vfac, vf95
    0xfae: vfae = ISZERO vfad
    0xfaf: vfaf = ISZERO vfae
    0xfb0: vfb0(0xfb8) = CONST 
    0xfb3: JUMPI vfb0(0xfb8), vfaf

    Begin block 0xfb4
    prev=[0xf5c], succ=[]
    =================================
    0xfb4: vfb4(0x0) = CONST 
    0xfb7: REVERT vfb4(0x0), vfb4(0x0)

    Begin block 0xfb8
    prev=[0xf5c], succ=[0x680]
    =================================
    0xfba: vfba(0x1) = CONST 
    0xfbc: vfbc(0x0) = CONST 
    0xfbe: vfbe(0x100) = CONST 
    0xfc1: vfc1(0x1) = EXP vfbe(0x100), vfbc(0x0)
    0xfc3: vfc3 = SLOAD vfba(0x1)
    0xfc5: vfc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfda: vfda(0xffffffffffffffffffffffffffffffffffffffff) = MUL vfc5(0xffffffffffffffffffffffffffffffffffffffff), vfc1(0x1)
    0xfdb: vfdb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vfda(0xffffffffffffffffffffffffffffffffffffffff)
    0xfdc: vfdc = AND vfdb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vfc3
    0xfdf: vfdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff4: vff4 = AND vfdf(0xffffffffffffffffffffffffffffffffffffffff), v672
    0xff5: vff5 = MUL vff4, vfc1(0x1)
    0xff6: vff6 = OR vff5, vfdc
    0xff8: SSTORE vfba(0x1), vff6
    0xffb: JUMP v655(0x680)

    Begin block 0x680
    prev=[0xfb8], succ=[]
    =================================
    0x681: STOP 

}

function startOrHoldCrowdSale(bool,bool,bool,uint256,bool)() public {
    Begin block 0x682
    prev=[], succ=[0x689, 0x68d]
    =================================
    0x683: v683 = CALLVALUE 
    0x684: v684 = ISZERO v683
    0x685: v685(0x68d) = CONST 
    0x688: JUMPI v685(0x68d), v684

    Begin block 0x689
    prev=[0x682], succ=[]
    =================================
    0x689: v689(0x0) = CONST 
    0x68c: REVERT v689(0x0), v689(0x0)

    Begin block 0x68d
    prev=[0x682], succ=[0xffc]
    =================================
    0x68e: v68e(0x6cf) = CONST 
    0x691: v691(0x4) = CONST 
    0x695: v695 = CALLDATALOAD v691(0x4)
    0x696: v696 = ISZERO v695
    0x697: v697 = ISZERO v696
    0x699: v699(0x20) = CONST 
    0x69b: v69b(0x24) = ADD v699(0x20), v691(0x4)
    0x6a0: v6a0 = CALLDATALOAD v69b(0x24)
    0x6a1: v6a1 = ISZERO v6a0
    0x6a2: v6a2 = ISZERO v6a1
    0x6a4: v6a4(0x20) = CONST 
    0x6a6: v6a6(0x44) = ADD v6a4(0x20), v69b(0x24)
    0x6ab: v6ab = CALLDATALOAD v6a6(0x44)
    0x6ac: v6ac = ISZERO v6ab
    0x6ad: v6ad = ISZERO v6ac
    0x6af: v6af(0x20) = CONST 
    0x6b1: v6b1(0x64) = ADD v6af(0x20), v6a6(0x44)
    0x6b6: v6b6 = CALLDATALOAD v6b1(0x64)
    0x6b8: v6b8(0x20) = CONST 
    0x6ba: v6ba(0x84) = ADD v6b8(0x20), v6b1(0x64)
    0x6bf: v6bf = CALLDATALOAD v6ba(0x84)
    0x6c0: v6c0 = ISZERO v6bf
    0x6c1: v6c1 = ISZERO v6c0
    0x6c3: v6c3(0x20) = CONST 
    0x6c5: v6c5(0xa4) = ADD v6c3(0x20), v6ba(0x84)
    0x6cb: v6cb(0xffc) = CONST 
    0x6ce: JUMP v6cb(0xffc)

    Begin block 0xffc
    prev=[0x68d], succ=[0x1056, 0x105a]
    =================================
    0xffd: vffd(0x0) = CONST 
    0xfff: vfff(0x1) = CONST 
    0x1001: v1001(0x0) = CONST 
    0x1004: v1004 = SLOAD vfff(0x1)
    0x1006: v1006(0x100) = CONST 
    0x1009: v1009(0x1) = EXP v1006(0x100), v1001(0x0)
    0x100b: v100b = DIV v1004, v1009(0x1)
    0x100c: v100c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1021: v1021 = AND v100c(0xffffffffffffffffffffffffffffffffffffffff), v100b
    0x1022: v1022(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1037: v1037 = AND v1022(0xffffffffffffffffffffffffffffffffffffffff), v1021
    0x1038: v1038 = CALLER 
    0x1039: v1039(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104e: v104e = AND v1039(0xffffffffffffffffffffffffffffffffffffffff), v1038
    0x104f: v104f = EQ v104e, v1037
    0x1050: v1050 = ISZERO v104f
    0x1051: v1051 = ISZERO v1050
    0x1052: v1052(0x105a) = CONST 
    0x1055: JUMPI v1052(0x105a), v1051

    Begin block 0x1056
    prev=[0xffc], succ=[]
    =================================
    0x1056: v1056(0x0) = CONST 
    0x1059: REVERT v1056(0x0), v1056(0x0)

    Begin block 0x105a
    prev=[0xffc], succ=[0x1068, 0x1074]
    =================================
    0x105b: v105b(0x1) = CONST 
    0x105d: v105d(0x0) = ISZERO v105b(0x1)
    0x105e: v105e(0x1) = ISZERO v105d(0x0)
    0x1060: v1060 = ISZERO v6ad
    0x1061: v1061 = ISZERO v1060
    0x1062: v1062 = EQ v1061, v105e(0x1)
    0x1063: v1063 = ISZERO v1062
    0x1064: v1064(0x1074) = CONST 
    0x1067: JUMPI v1064(0x1074), v1063

    Begin block 0x1068
    prev=[0x105a], succ=[0x1074]
    =================================
    0x1068: v1068(0x3c) = CONST 
    0x106b: v106b = MUL v6b6, v1068(0x3c)
    0x106c: v106c = TIMESTAMP 
    0x106d: v106d = ADD v106c, v106b
    0x106e: v106e(0x6) = CONST 
    0x1072: SSTORE v106e(0x6), v106d
    0xd766: vd766(0x1074) = CONST 
    0xd786: JUMP vd766(0x1074)

    Begin block 0x1074
    prev=[0x105a, 0x1068], succ=[0x1082, 0x10d2]
    =================================
    0x1075: v1075(0x1) = CONST 
    0x1077: v1077(0x0) = ISZERO v1075(0x1)
    0x1078: v1078(0x1) = ISZERO v1077(0x0)
    0x107a: v107a = ISZERO v697
    0x107b: v107b = ISZERO v107a
    0x107c: v107c = EQ v107b, v1078(0x1)
    0x107d: v107d = ISZERO v107c
    0x107e: v107e(0x10d2) = CONST 
    0x1081: JUMPI v107e(0x10d2), v107d

    Begin block 0x1082
    prev=[0x1074], succ=[0x10d2]
    =================================
    0x1083: v1083(0x9) = CONST 
    0x1085: v1085(0x2) = CONST 
    0x1087: v1087(0x100) = CONST 
    0x108a: v108a(0x10000) = EXP v1087(0x100), v1085(0x2)
    0x108c: v108c = SLOAD v1083(0x9)
    0x108e: v108e(0xff) = CONST 
    0x1090: v1090(0xff0000) = MUL v108e(0xff), v108a(0x10000)
    0x1091: v1091(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff) = NOT v1090(0xff0000)
    0x1092: v1092 = AND v1091(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff), v108c
    0x1095: v1095 = ISZERO v6a2
    0x1096: v1096 = ISZERO v1095
    0x1097: v1097 = MUL v1096, v108a(0x10000)
    0x1098: v1098 = OR v1097, v1092
    0x109a: SSTORE v1083(0x9), v1098
    0x109c: v109c(0x0) = CONST 
    0x109e: v109e(0x9) = CONST 
    0x10a0: v10a0(0x1) = CONST 
    0x10a2: v10a2(0x100) = CONST 
    0x10a5: v10a5(0x100) = EXP v10a2(0x100), v10a0(0x1)
    0x10a7: v10a7 = SLOAD v109e(0x9)
    0x10a9: v10a9(0xff) = CONST 
    0x10ab: v10ab(0xff00) = MUL v10a9(0xff), v10a5(0x100)
    0x10ac: v10ac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v10ab(0xff00)
    0x10ad: v10ad = AND v10ac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v10a7
    0x10b0: v10b0(0x1) = ISZERO v109c(0x0)
    0x10b1: v10b1(0x0) = ISZERO v10b0(0x1)
    0x10b2: v10b2(0x0) = MUL v10b1(0x0), v10a5(0x100)
    0x10b3: v10b3 = OR v10b2(0x0), v10ad
    0x10b5: SSTORE v109e(0x9), v10b3
    0x10b7: v10b7(0x0) = CONST 
    0x10b9: v10b9(0x9) = CONST 
    0x10bb: v10bb(0x3) = CONST 
    0x10bd: v10bd(0x100) = CONST 
    0x10c0: v10c0(0x1000000) = EXP v10bd(0x100), v10bb(0x3)
    0x10c2: v10c2 = SLOAD v10b9(0x9)
    0x10c4: v10c4(0xff) = CONST 
    0x10c6: v10c6(0xff000000) = MUL v10c4(0xff), v10c0(0x1000000)
    0x10c7: v10c7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff) = NOT v10c6(0xff000000)
    0x10c8: v10c8 = AND v10c7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff), v10c2
    0x10cb: v10cb(0x1) = ISZERO v10b7(0x0)
    0x10cc: v10cc(0x0) = ISZERO v10cb(0x1)
    0x10cd: v10cd(0x0) = MUL v10cc(0x0), v10c0(0x1000000)
    0x10ce: v10ce = OR v10cd(0x0), v10c8
    0x10d0: SSTORE v10b9(0x9), v10ce
    0xe166: ve166(0x10d2) = CONST 
    0xe186: JUMP ve166(0x10d2)

    Begin block 0x10d2
    prev=[0x1074, 0x1082], succ=[0x10e0, 0x10f0]
    =================================
    0x10d3: v10d3(0x1) = CONST 
    0x10d5: v10d5(0x0) = ISZERO v10d3(0x1)
    0x10d6: v10d6(0x1) = ISZERO v10d5(0x0)
    0x10d8: v10d8 = ISZERO v6c1
    0x10d9: v10d9 = ISZERO v10d8
    0x10da: v10da = EQ v10d9, v10d6(0x1)
    0x10db: v10db = ISZERO v10da
    0x10dc: v10dc(0x10f0) = CONST 
    0x10df: JUMPI v10dc(0x10f0), v10db

    Begin block 0x10e0
    prev=[0x10d2], succ=[0x10f0]
    =================================
    0x10e0: v10e0(0x0) = CONST 
    0x10e2: v10e2(0x5) = CONST 
    0x10e6: SSTORE v10e2(0x5), v10e0(0x0)
    0x10e8: v10e8(0x0) = CONST 
    0x10ea: v10ea(0x7) = CONST 
    0x10ee: SSTORE v10ea(0x7), v10e8(0x0)
    0xeb66: veb66(0x10f0) = CONST 
    0xeb86: JUMP veb66(0x10f0)

    Begin block 0x10f0
    prev=[0x10d2, 0x10e0], succ=[0x6cf]
    =================================
    0x10f1: v10f1(0x1) = CONST 
    0x10fc: JUMP v68e(0x6cf)

    Begin block 0x6cf
    prev=[0x10f0], succ=[]
    =================================
    0x6d0: v6d0(0x40) = CONST 
    0x6d2: v6d2 = MLOAD v6d0(0x40)
    0x6d5: v6d5 = ISZERO v10f1(0x1)
    0x6d6: v6d6 = ISZERO v6d5
    0x6d7: v6d7 = ISZERO v6d6
    0x6d8: v6d8 = ISZERO v6d7
    0x6da: MSTORE v6d2, v6d8
    0x6db: v6db(0x20) = CONST 
    0x6dd: v6dd = ADD v6db(0x20), v6d2
    0x6e1: v6e1(0x40) = CONST 
    0x6e3: v6e3 = MLOAD v6e1(0x40)
    0x6e6: v6e6 = SUB v6dd, v6e3
    0x6e8: RETURN v6e3, v6e6

}

function endOfRewardsConfirmed(bool)() public {
    Begin block 0x6e9
    prev=[], succ=[0x6f0, 0x6f4]
    =================================
    0x6ea: v6ea = CALLVALUE 
    0x6eb: v6eb = ISZERO v6ea
    0x6ec: v6ec(0x6f4) = CONST 
    0x6ef: JUMPI v6ec(0x6f4), v6eb

    Begin block 0x6f0
    prev=[0x6e9], succ=[]
    =================================
    0x6f0: v6f0(0x0) = CONST 
    0x6f3: REVERT v6f0(0x0), v6f0(0x0)

    Begin block 0x6f4
    prev=[0x6e9], succ=[0x70c]
    =================================
    0x6f5: v6f5(0x70c) = CONST 
    0x6f8: v6f8(0x4) = CONST 
    0x6fc: v6fc = CALLDATALOAD v6f8(0x4)
    0x6fd: v6fd = ISZERO v6fc
    0x6fe: v6fe = ISZERO v6fd
    0x700: v700(0x20) = CONST 
    0x702: v702(0x24) = ADD v700(0x20), v6f8(0x4)
    0x708: v708(0x10fd) = CONST 
    0x70b: CALLPRIVATE v708(0x10fd), v6fe, v6f5(0x70c)

    Begin block 0x70c
    prev=[0x6f4], succ=[]
    =================================
    0x70d: STOP 

}

function viewCrowdSaleLive(bool,bool)() public {
    Begin block 0x70e
    prev=[], succ=[0x715, 0x719]
    =================================
    0x70f: v70f = CALLVALUE 
    0x710: v710 = ISZERO v70f
    0x711: v711(0x719) = CONST 
    0x714: JUMPI v711(0x719), v710

    Begin block 0x715
    prev=[0x70e], succ=[]
    =================================
    0x715: v715(0x0) = CONST 
    0x718: REVERT v715(0x0), v715(0x0)

    Begin block 0x719
    prev=[0x70e], succ=[0x73c]
    =================================
    0x71a: v71a(0x73c) = CONST 
    0x71d: v71d(0x4) = CONST 
    0x721: v721 = CALLDATALOAD v71d(0x4)
    0x722: v722 = ISZERO v721
    0x723: v723 = ISZERO v722
    0x725: v725(0x20) = CONST 
    0x727: v727(0x24) = ADD v725(0x20), v71d(0x4)
    0x72c: v72c = CALLDATALOAD v727(0x24)
    0x72d: v72d = ISZERO v72c
    0x72e: v72e = ISZERO v72d
    0x730: v730(0x20) = CONST 
    0x732: v732(0x44) = ADD v730(0x20), v727(0x24)
    0x738: v738(0x11c3) = CONST 
    0x73b: v73b_0, v73b_1, v73b_2, v73b_3, v73b_4, v73b_5 = CALLPRIVATE v738(0x11c3), v72e, v723, v71a(0x73c)

    Begin block 0x73c
    prev=[0x719], succ=[]
    =================================
    0x73d: v73d(0x40) = CONST 
    0x73f: v73f = MLOAD v73d(0x40)
    0x743: MSTORE v73f, v73b_5
    0x744: v744(0x20) = CONST 
    0x746: v746 = ADD v744(0x20), v73f
    0x749: MSTORE v746, v73b_4
    0x74a: v74a(0x20) = CONST 
    0x74c: v74c = ADD v74a(0x20), v746
    0x74f: MSTORE v74c, v73b_3
    0x750: v750(0x20) = CONST 
    0x752: v752 = ADD v750(0x20), v74c
    0x755: MSTORE v752, v73b_2
    0x756: v756(0x20) = CONST 
    0x758: v758 = ADD v756(0x20), v752
    0x75b: MSTORE v758, v73b_1
    0x75c: v75c(0x20) = CONST 
    0x75e: v75e = ADD v75c(0x20), v758
    0x760: v760 = ISZERO v73b_0
    0x761: v761 = ISZERO v760
    0x762: v762 = ISZERO v761
    0x763: v763 = ISZERO v762
    0x765: MSTORE v75e, v763
    0x766: v766(0x20) = CONST 
    0x768: v768 = ADD v766(0x20), v75e
    0x771: v771(0x40) = CONST 
    0x773: v773 = MLOAD v771(0x40)
    0x776: v776 = SUB v768, v773
    0x778: RETURN v773, v776

}

function safeWithdrawal()() public {
    Begin block 0x779
    prev=[], succ=[0x780, 0x784]
    =================================
    0x77a: v77a = CALLVALUE 
    0x77b: v77b = ISZERO v77a
    0x77c: v77c(0x784) = CONST 
    0x77f: JUMPI v77c(0x784), v77b

    Begin block 0x780
    prev=[0x779], succ=[]
    =================================
    0x780: v780(0x0) = CONST 
    0x783: REVERT v780(0x0), v780(0x0)

    Begin block 0x784
    prev=[0x779], succ=[0x78c]
    =================================
    0x785: v785(0x78c) = CONST 
    0x788: v788(0x1378) = CONST 
    0x78b: CALLPRIVATE v788(0x1378), v785(0x78c)

    Begin block 0x78c
    prev=[0x784], succ=[]
    =================================
    0x78d: STOP 

}

function 0x7b8(v7b8arg0, v7b8arg1, v7b8arg2) private {
    Begin block 0x7b8
    prev=[], succ=[0x803, 0x807]
    =================================
    0x7b9: v7b9(0x0) = CONST 
    0x7bc: v7bc(0x0) = CONST 
    0x7c4: v7c4(0x0) = CONST 
    0x7c9: v7c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7de: v7de = AND v7c9(0xffffffffffffffffffffffffffffffffffffffff), v7b8arg1
    0x7df: v7df(0x8fc) = CONST 
    0x7e5: v7e5 = ISZERO v7b8arg0
    0x7e6: v7e6 = MUL v7e5, v7df(0x8fc)
    0x7e8: v7e8(0x40) = CONST 
    0x7ea: v7ea = MLOAD v7e8(0x40)
    0x7eb: v7eb(0x0) = CONST 
    0x7ed: v7ed(0x40) = CONST 
    0x7ef: v7ef = MLOAD v7ed(0x40)
    0x7f2: v7f2 = SUB v7ea, v7ef
    0x7f7: v7f7 = CALL v7e6, v7de, v7b8arg0, v7ef, v7f2, v7ef, v7eb(0x0)
    0x7fd: v7fd = ISZERO v7f7
    0x7fe: v7fe = ISZERO v7fd
    0x7ff: v7ff(0x807) = CONST 
    0x802: JUMPI v7ff(0x807), v7fe

    Begin block 0x803
    prev=[0x7b8], succ=[]
    =================================
    0x803: v803(0x0) = CONST 
    0x806: REVERT v803(0x0), v803(0x0)

    Begin block 0x807
    prev=[0x7b8], succ=[]
    =================================
    0x808: v808(0x786ac08e04c1498bcc15b06f1418168ed86f19018b0b7495b017df6f6981dacb) = CONST 
    0x82b: v82b(0x40) = CONST 
    0x82d: v82d = MLOAD v82b(0x40)
    0x830: v830(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x845: v845 = AND v830(0xffffffffffffffffffffffffffffffffffffffff), v7b8arg1
    0x846: v846(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x85b: v85b = AND v846(0xffffffffffffffffffffffffffffffffffffffff), v845
    0x85d: MSTORE v82d, v85b
    0x85e: v85e(0x20) = CONST 
    0x860: v860 = ADD v85e(0x20), v82d
    0x863: MSTORE v860, v7b8arg0
    0x864: v864(0x20) = CONST 
    0x866: v866 = ADD v864(0x20), v860
    0x86b: v86b(0x40) = CONST 
    0x86d: v86d = MLOAD v86b(0x40)
    0x870: v870 = SUB v866, v86d
    0x872: LOG1 v86d, v870, v808(0x786ac08e04c1498bcc15b06f1418168ed86f19018b0b7495b017df6f6981dacb)
    0x873: v873(0x0) = CONST 
    0x877: v877(0x1) = CONST 
    0x881: RETURNPRIVATE v7b8arg2, v877(0x1)

}

function 0x882(v882arg0, v882arg1, v882arg2) private {
    Begin block 0x882
    prev=[], succ=[0x88f, 0x893]
    =================================
    0x883: v883(0x0) = CONST 
    0x887: v887 = GT v882arg0, v882arg1
    0x888: v888 = ISZERO v887
    0x889: v889 = ISZERO v888
    0x88a: v88a = ISZERO v889
    0x88b: v88b(0x893) = CONST 
    0x88e: JUMPI v88b(0x893), v88a

    Begin block 0x88f
    prev=[0x882], succ=[]
    =================================
    0x88f: v88f(0x0) = CONST 
    0x892: REVERT v88f(0x0), v88f(0x0)

    Begin block 0x893
    prev=[0x882], succ=[]
    =================================
    0x896: v896 = SUB v882arg1, v882arg0
    0x89d: RETURNPRIVATE v882arg2, v896

}

function 0x89e(v89earg0, v89earg1, v89earg2) private {
    Begin block 0x89e
    prev=[], succ=[0x8b0, 0x8b4]
    =================================
    0x89f: v89f(0x0) = CONST 
    0x8a3: v8a3 = ADD v89earg1, v89earg0
    0x8a8: v8a8 = LT v8a3, v89earg1
    0x8a9: v8a9 = ISZERO v8a8
    0x8aa: v8aa = ISZERO v8a9
    0x8ab: v8ab = ISZERO v8aa
    0x8ac: v8ac(0x8b4) = CONST 
    0x8af: JUMPI v8ac(0x8b4), v8ab

    Begin block 0x8b0
    prev=[0x89e], succ=[]
    =================================
    0x8b0: v8b0(0x0) = CONST 
    0x8b3: REVERT v8b0(0x0), v8b0(0x0)

    Begin block 0x8b4
    prev=[0x89e], succ=[]
    =================================
    0x8b9: RETURNPRIVATE v89earg2, v8a3

}

function 0x8ba(v8baarg0, v8baarg1) private {
    Begin block 0x8ba
    prev=[], succ=[0x8cb, 0x8e3]
    =================================
    0x8bb: v8bb(0x0) = CONST 
    0x8bd: v8bd(0x1) = CONST 
    0x8bf: v8bf(0x0) = ISZERO v8bd(0x1)
    0x8c0: v8c0(0x1) = ISZERO v8bf(0x0)
    0x8c2: v8c2 = ISZERO v8baarg0
    0x8c3: v8c3 = ISZERO v8c2
    0x8c4: v8c4 = EQ v8c3, v8c0(0x1)
    0x8c6: v8c6 = ISZERO v8c4
    0x8c7: v8c7(0x8e3) = CONST 
    0x8ca: JUMPI v8c7(0x8e3), v8c6

    Begin block 0x8cb
    prev=[0x8ba], succ=[0x8e3]
    =================================
    0x8cc: v8cc(0x1) = CONST 
    0x8ce: v8ce(0x0) = ISZERO v8cc(0x1)
    0x8cf: v8cf(0x1) = ISZERO v8ce(0x0)
    0x8d0: v8d0(0x9) = CONST 
    0x8d2: v8d2(0x2) = CONST 
    0x8d5: v8d5 = SLOAD v8d0(0x9)
    0x8d7: v8d7(0x100) = CONST 
    0x8da: v8da(0x10000) = EXP v8d7(0x100), v8d2(0x2)
    0x8dc: v8dc = DIV v8d5, v8da(0x10000)
    0x8dd: v8dd(0xff) = CONST 
    0x8df: v8df = AND v8dd(0xff), v8dc
    0x8e0: v8e0 = ISZERO v8df
    0x8e1: v8e1 = ISZERO v8e0
    0x8e2: v8e2 = EQ v8e1, v8cf(0x1)
    0x4b66: v4b66(0x8e3) = CONST 
    0x4b86: JUMP v4b66(0x8e3)

    Begin block 0x8e3
    prev=[0x8ba, 0x8cb], succ=[0x8e9, 0x92f]
    =================================
    0x8e3_0x0: v8e3_0 = PHI v8c4, v8e2
    0x8e4: v8e4 = ISZERO v8e3_0
    0x8e5: v8e5(0x92f) = CONST 
    0x8e8: JUMPI v8e5(0x92f), v8e4

    Begin block 0x8e9
    prev=[0x8e3], succ=[0x2b32c]
    =================================
    0x8e9: v8e9(0x8) = CONST 
    0x8eb: v8eb(0x0) = CONST 
    0x8ed: v8ed = CALLER 
    0x8ee: v8ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x903: v903 = AND v8ee(0xffffffffffffffffffffffffffffffffffffffff), v8ed
    0x904: v904(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x919: v919 = AND v904(0xffffffffffffffffffffffffffffffffffffffff), v903
    0x91b: MSTORE v8eb(0x0), v919
    0x91c: v91c(0x20) = CONST 
    0x91e: v91e(0x20) = ADD v91c(0x20), v8eb(0x0)
    0x921: MSTORE v91e(0x20), v8e9(0x8)
    0x922: v922(0x20) = CONST 
    0x924: v924(0x40) = ADD v922(0x20), v91e(0x20)
    0x925: v925(0x0) = CONST 
    0x927: v927 = SHA3 v925(0x0), v924(0x40)
    0x928: v928 = SLOAD v927
    0x92b: v92b(0x2b32c) = CONST 
    0x92e: JUMP v92b(0x2b32c)

    Begin block 0x2b32c
    prev=[0x8e9], succ=[]
    =================================
    0x2b330: RETURNPRIVATE v8baarg1, v928

    Begin block 0x92f
    prev=[0x8e3], succ=[0x575b4]
    =================================
    0x5566: v5566(0x575b4) = CONST 
    0x5586: JUMP v5566(0x575b4)

    Begin block 0x575b4
    prev=[0x92f], succ=[]
    =================================
    0x575b8: RETURNPRIVATE v8baarg1, v8bb(0x0)

}

function 0x935(v935arg0) private {
    Begin block 0x935
    prev=[], succ=[0x941, 0x2b350]
    =================================
    0x936: v936(0x6) = CONST 
    0x938: v938 = SLOAD v936(0x6)
    0x939: v939 = TIMESTAMP 
    0x93a: v93a = LT v939, v938
    0x93b: v93b = ISZERO v93a
    0x93c: v93c = ISZERO v93b
    0x93d: v93d(0x2b350) = CONST 
    0x940: JUMPI v93d(0x2b350), v93c

    Begin block 0x941
    prev=[0x935], succ=[0x95d, 0x2b371]
    =================================
    0x941: v941(0x1) = CONST 
    0x943: v943(0x0) = ISZERO v941(0x1)
    0x944: v944(0x1) = ISZERO v943(0x0)
    0x945: v945(0x9) = CONST 
    0x947: v947(0x2) = CONST 
    0x94a: v94a = SLOAD v945(0x9)
    0x94c: v94c(0x100) = CONST 
    0x94f: v94f(0x10000) = EXP v94c(0x100), v947(0x2)
    0x951: v951 = DIV v94a, v94f(0x10000)
    0x952: v952(0xff) = CONST 
    0x954: v954 = AND v952(0xff), v951
    0x955: v955 = ISZERO v954
    0x956: v956 = ISZERO v955
    0x957: v957 = EQ v956, v944(0x1)
    0x958: v958 = ISZERO v957
    0x959: v959(0x2b371) = CONST 
    0x95c: JUMPI v959(0x2b371), v958

    Begin block 0x95d
    prev=[0x941], succ=[0x96a, 0xa2e]
    =================================
    0x95d: v95d(0x4) = CONST 
    0x95f: v95f = SLOAD v95d(0x4)
    0x960: v960(0x5) = CONST 
    0x962: v962 = SLOAD v960(0x5)
    0x963: v963 = LT v962, v95f
    0x964: v964 = ISZERO v963
    0x965: v965 = ISZERO v964
    0x966: v966(0xa2e) = CONST 
    0x969: JUMPI v966(0xa2e), v965

    Begin block 0x96a
    prev=[0x95d], succ=[0xa2e]
    =================================
    0x96a: v96a(0x1) = CONST 
    0x96c: v96c(0x9) = CONST 
    0x96e: v96e(0x0) = CONST 
    0x970: v970(0x100) = CONST 
    0x973: v973(0x1) = EXP v970(0x100), v96e(0x0)
    0x975: v975 = SLOAD v96c(0x9)
    0x977: v977(0xff) = CONST 
    0x979: v979(0xff) = MUL v977(0xff), v973(0x1)
    0x97a: v97a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v979(0xff)
    0x97b: v97b = AND v97a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v975
    0x97e: v97e(0x0) = ISZERO v96a(0x1)
    0x97f: v97f(0x1) = ISZERO v97e(0x0)
    0x980: v980(0x1) = MUL v97f(0x1), v973(0x1)
    0x981: v981 = OR v980(0x1), v97b
    0x983: SSTORE v96c(0x9), v981
    0x985: v985(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85) = CONST 
    0x9a6: v9a6(0x0) = CONST 
    0x9aa: v9aa = SLOAD v9a6(0x0)
    0x9ac: v9ac(0x100) = CONST 
    0x9af: v9af(0x1) = EXP v9ac(0x100), v9a6(0x0)
    0x9b1: v9b1 = DIV v9aa, v9af(0x1)
    0x9b2: v9b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c7: v9c7 = AND v9b2(0xffffffffffffffffffffffffffffffffffffffff), v9b1
    0x9c8: v9c8(0x5) = CONST 
    0x9ca: v9ca = SLOAD v9c8(0x5)
    0x9cb: v9cb(0x40) = CONST 
    0x9cd: v9cd = MLOAD v9cb(0x40)
    0x9d0: v9d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e5: v9e5 = AND v9d0(0xffffffffffffffffffffffffffffffffffffffff), v9c7
    0x9e6: v9e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fb: v9fb = AND v9e6(0xffffffffffffffffffffffffffffffffffffffff), v9e5
    0x9fd: MSTORE v9cd, v9fb
    0x9fe: v9fe(0x20) = CONST 
    0xa00: va00 = ADD v9fe(0x20), v9cd
    0xa03: MSTORE va00, v9ca
    0xa04: va04(0x20) = CONST 
    0xa06: va06 = ADD va04(0x20), va00
    0xa0b: va0b(0x40) = CONST 
    0xa0d: va0d = MLOAD va0b(0x40)
    0xa10: va10 = SUB va06, va0d
    0xa12: LOG1 va0d, va10, v985(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85)
    0xa13: va13(0x1) = CONST 
    0xa15: va15(0x9) = CONST 
    0xa17: va17(0x1) = CONST 
    0xa19: va19(0x100) = CONST 
    0xa1c: va1c(0x100) = EXP va19(0x100), va17(0x1)
    0xa1e: va1e = SLOAD va15(0x9)
    0xa20: va20(0xff) = CONST 
    0xa22: va22(0xff00) = MUL va20(0xff), va1c(0x100)
    0xa23: va23(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT va22(0xff00)
    0xa24: va24 = AND va23(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), va1e
    0xa27: va27(0x0) = ISZERO va13(0x1)
    0xa28: va28(0x1) = ISZERO va27(0x0)
    0xa29: va29(0x100) = MUL va28(0x1), va1c(0x100)
    0xa2a: va2a = OR va29(0x100), va24
    0xa2c: SSTORE va15(0x9), va2a
    0x5f66: v5f66(0xa2e) = CONST 
    0x5f86: JUMP v5f66(0xa2e)

    Begin block 0xa2e
    prev=[0x95d, 0x96a], succ=[0xa3b, 0xa56]
    =================================
    0xa2f: va2f(0x4) = CONST 
    0xa31: va31 = SLOAD va2f(0x4)
    0xa32: va32(0x5) = CONST 
    0xa34: va34 = SLOAD va32(0x5)
    0xa35: va35 = LT va34, va31
    0xa36: va36 = ISZERO va35
    0xa37: va37(0xa56) = CONST 
    0xa3a: JUMPI va37(0xa56), va36

    Begin block 0xa3b
    prev=[0xa2e], succ=[0xa56]
    =================================
    0xa3b: va3b(0x0) = CONST 
    0xa3d: va3d(0x9) = CONST 
    0xa3f: va3f(0x0) = CONST 
    0xa41: va41(0x100) = CONST 
    0xa44: va44(0x1) = EXP va41(0x100), va3f(0x0)
    0xa46: va46 = SLOAD va3d(0x9)
    0xa48: va48(0xff) = CONST 
    0xa4a: va4a(0xff) = MUL va48(0xff), va44(0x1)
    0xa4b: va4b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va4a(0xff)
    0xa4c: va4c = AND va4b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va46
    0xa4f: va4f(0x1) = ISZERO va3b(0x0)
    0xa50: va50(0x0) = ISZERO va4f(0x1)
    0xa51: va51(0x0) = MUL va50(0x0), va44(0x1)
    0xa52: va52 = OR va51(0x0), va4c
    0xa54: SSTORE va3d(0x9), va52
    0x6966: v6966(0xa56) = CONST 
    0x6986: JUMP v6966(0xa56)

    Begin block 0xa56
    prev=[0xa2e, 0xa3b], succ=[0x575d8]
    =================================
    0x7366: v7366(0x575d8) = CONST 
    0x7386: JUMP v7366(0x575d8)

    Begin block 0x575d8
    prev=[0xa56], succ=[0x838cc]
    =================================
    0x5e8e7: v5e8e7(0x838cc) = CONST 
    0x5e907: JUMP v5e8e7(0x838cc)

    Begin block 0x838cc
    prev=[0x575d8], succ=[]
    =================================
    0x838cd: RETURNPRIVATE v935arg0

    Begin block 0x2b371
    prev=[0x941], succ=[0x83889]
    =================================
    0x32680: v32680(0x83889) = CONST 
    0x326a0: JUMP v32680(0x83889)

    Begin block 0x83889
    prev=[0x2b371], succ=[]
    =================================
    0x8388a: RETURNPRIVATE v935arg0

    Begin block 0x2b350
    prev=[0x935], succ=[]
    =================================
    0x2b351: RETURNPRIVATE v935arg0

}

function 0xb8b(vb8barg0, vb8barg1) private {
    Begin block 0xb8b
    prev=[], succ=[0xbeb, 0xbef]
    =================================
    0xb8c: vb8c(0x0) = CONST 
    0xb8f: vb8f(0x0) = CONST 
    0xb92: vb92(0x0) = CONST 
    0xb94: vb94(0x1) = CONST 
    0xb96: vb96(0x0) = CONST 
    0xb99: vb99 = SLOAD vb94(0x1)
    0xb9b: vb9b(0x100) = CONST 
    0xb9e: vb9e(0x1) = EXP vb9b(0x100), vb96(0x0)
    0xba0: vba0 = DIV vb99, vb9e(0x1)
    0xba1: vba1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb6: vbb6 = AND vba1(0xffffffffffffffffffffffffffffffffffffffff), vba0
    0xbb7: vbb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcc: vbcc = AND vbb7(0xffffffffffffffffffffffffffffffffffffffff), vbb6
    0xbcd: vbcd = CALLER 
    0xbce: vbce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe3: vbe3 = AND vbce(0xffffffffffffffffffffffffffffffffffffffff), vbcd
    0xbe4: vbe4 = EQ vbe3, vbcc
    0xbe5: vbe5 = ISZERO vbe4
    0xbe6: vbe6 = ISZERO vbe5
    0xbe7: vbe7(0xbef) = CONST 
    0xbea: JUMPI vbe7(0xbef), vbe6

    Begin block 0xbeb
    prev=[0xb8b], succ=[]
    =================================
    0xbeb: vbeb(0x0) = CONST 
    0xbee: REVERT vbeb(0x0), vbeb(0x0)

    Begin block 0xbef
    prev=[0xb8b], succ=[0xbfd, 0xc5b]
    =================================
    0xbf0: vbf0(0x1) = CONST 
    0xbf2: vbf2(0x0) = ISZERO vbf0(0x1)
    0xbf3: vbf3(0x1) = ISZERO vbf2(0x0)
    0xbf5: vbf5 = ISZERO vb8barg0
    0xbf6: vbf6 = ISZERO vbf5
    0xbf7: vbf7 = EQ vbf6, vbf3(0x1)
    0xbf8: vbf8 = ISZERO vbf7
    0xbf9: vbf9(0xc5b) = CONST 
    0xbfc: JUMPI vbf9(0xc5b), vbf8

    Begin block 0xbfd
    prev=[0xbef], succ=[0x326c0]
    =================================
    0xbfd: vbfd(0x9) = CONST 
    0xbff: vbff(0x4) = CONST 
    0xc02: vc02 = SLOAD vbfd(0x9)
    0xc04: vc04(0x100) = CONST 
    0xc07: vc07(0x100000000) = EXP vc04(0x100), vbff(0x4)
    0xc09: vc09 = DIV vc02, vc07(0x100000000)
    0xc0a: vc0a(0xff) = CONST 
    0xc0c: vc0c = AND vc0a(0xff), vc09
    0xc0d: vc0d(0x9) = CONST 
    0xc0f: vc0f(0x2) = CONST 
    0xc12: vc12 = SLOAD vc0d(0x9)
    0xc14: vc14(0x100) = CONST 
    0xc17: vc17(0x10000) = EXP vc14(0x100), vc0f(0x2)
    0xc19: vc19 = DIV vc12, vc17(0x10000)
    0xc1a: vc1a(0xff) = CONST 
    0xc1c: vc1c = AND vc1a(0xff), vc19
    0xc1d: vc1d(0x9) = CONST 
    0xc1f: vc1f(0x1) = CONST 
    0xc22: vc22 = SLOAD vc1d(0x9)
    0xc24: vc24(0x100) = CONST 
    0xc27: vc27(0x100) = EXP vc24(0x100), vc1f(0x1)
    0xc29: vc29 = DIV vc22, vc27(0x100)
    0xc2a: vc2a(0xff) = CONST 
    0xc2c: vc2c = AND vc2a(0xff), vc29
    0xc2d: vc2d(0x9) = CONST 
    0xc2f: vc2f(0x0) = CONST 
    0xc32: vc32 = SLOAD vc2d(0x9)
    0xc34: vc34(0x100) = CONST 
    0xc37: vc37(0x1) = EXP vc34(0x100), vc2f(0x0)
    0xc39: vc39 = DIV vc32, vc37(0x1)
    0xc3a: vc3a(0xff) = CONST 
    0xc3c: vc3c = AND vc3a(0xff), vc39
    0xc3d: vc3d(0x9) = CONST 
    0xc3f: vc3f(0x3) = CONST 
    0xc42: vc42 = SLOAD vc3d(0x9)
    0xc44: vc44(0x100) = CONST 
    0xc47: vc47(0x1000000) = EXP vc44(0x100), vc3f(0x3)
    0xc49: vc49 = DIV vc42, vc47(0x1000000)
    0xc4a: vc4a(0xff) = CONST 
    0xc4c: vc4c = AND vc4a(0xff), vc49
    0xc57: vc57(0x326c0) = CONST 
    0xc5a: JUMP vc57(0x326c0)

    Begin block 0x326c0
    prev=[0xbfd], succ=[]
    =================================
    0x326c8: RETURNPRIVATE vb8barg1, vc4c, vc3c, vc2c, vc1c, vc0c

    Begin block 0xc5b
    prev=[0xbef], succ=[0x5e948]
    =================================
    0x9b66: v9b66(0x5e948) = CONST 
    0x9b86: JUMP v9b66(0x5e948)

    Begin block 0x5e948
    prev=[0xc5b], succ=[]
    =================================
    0x5e950: RETURNPRIVATE vb8barg1, vb92(0x0), vb8f(0x0), vb8f(0x0), vb8c(0x0), vb8c(0x0)

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[0x130, 0x3e0]
    =================================
    0xd1: vd1(0x0) = CONST 
    0xd4: vd4(0x0) = CONST 
    0xd7: vd7(0x0) = CONST 
    0xd9: vd9(0x1) = CONST 
    0xdb: vdb(0x0) = CONST 
    0xde: vde = SLOAD vd9(0x1)
    0xe0: ve0(0x100) = CONST 
    0xe3: ve3(0x1) = EXP ve0(0x100), vdb(0x0)
    0xe5: ve5 = DIV vde, ve3(0x1)
    0xe6: ve6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb: vfb = AND ve6(0xffffffffffffffffffffffffffffffffffffffff), ve5
    0xfc: vfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111: v111 = AND vfc(0xffffffffffffffffffffffffffffffffffffffff), vfb
    0x112: v112 = CALLER 
    0x113: v113(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x128: v128 = AND v113(0xffffffffffffffffffffffffffffffffffffffff), v112
    0x129: v129 = EQ v128, v111
    0x12a: v12a = ISZERO v129
    0x12b: v12b = ISZERO v12a
    0x12c: v12c(0x3e0) = CONST 
    0x12f: JUMPI v12c(0x3e0), v12b

    Begin block 0x130
    prev=[0xd0], succ=[0x14d, 0x165]
    =================================
    0x130: v130(0x0) = CONST 
    0x132: v132(0x1) = ISZERO v130(0x0)
    0x133: v133(0x0) = ISZERO v132(0x1)
    0x134: v134(0x9) = CONST 
    0x136: v136(0x1) = CONST 
    0x139: v139 = SLOAD v134(0x9)
    0x13b: v13b(0x100) = CONST 
    0x13e: v13e(0x100) = EXP v13b(0x100), v136(0x1)
    0x140: v140 = DIV v139, v13e(0x100)
    0x141: v141(0xff) = CONST 
    0x143: v143 = AND v141(0xff), v140
    0x144: v144 = ISZERO v143
    0x145: v145 = ISZERO v144
    0x146: v146 = EQ v145, v133(0x0)
    0x148: v148 = ISZERO v146
    0x149: v149(0x165) = CONST 
    0x14c: JUMPI v149(0x165), v148

    Begin block 0x14d
    prev=[0x130], succ=[0x165]
    =================================
    0x14e: v14e(0x1) = CONST 
    0x150: v150(0x0) = ISZERO v14e(0x1)
    0x151: v151(0x1) = ISZERO v150(0x0)
    0x152: v152(0x9) = CONST 
    0x154: v154(0x2) = CONST 
    0x157: v157 = SLOAD v152(0x9)
    0x159: v159(0x100) = CONST 
    0x15c: v15c(0x10000) = EXP v159(0x100), v154(0x2)
    0x15e: v15e = DIV v157, v15c(0x10000)
    0x15f: v15f(0xff) = CONST 
    0x161: v161 = AND v15f(0xff), v15e
    0x162: v162 = ISZERO v161
    0x163: v163 = ISZERO v162
    0x164: v164 = EQ v163, v151(0x1)
    0x2d66: v2d66(0x165) = CONST 
    0x2d86: JUMP v2d66(0x165)

    Begin block 0x165
    prev=[0x130, 0x14d], succ=[0x16c, 0x170]
    =================================
    0x165_0x0: v165_0 = PHI v146, v164
    0x166: v166 = ISZERO v165_0
    0x167: v167 = ISZERO v166
    0x168: v168(0x170) = CONST 
    0x16b: JUMPI v168(0x170), v167

    Begin block 0x16c
    prev=[0x165], succ=[]
    =================================
    0x16c: v16c(0x0) = CONST 
    0x16f: REVERT v16c(0x0), v16c(0x0)

    Begin block 0x170
    prev=[0x165], succ=[0x78e]
    =================================
    0x171: v171(0x178) = CONST 
    0x174: v174(0x78e) = CONST 
    0x177: JUMP v174(0x78e)

    Begin block 0x78e
    prev=[0x170], succ=[0x178]
    =================================
    0x78f: v78f(0x0) = CONST 
    0x791: v791(0x2) = CONST 
    0x793: v793(0x0) = CONST 
    0x796: v796 = SLOAD v791(0x2)
    0x798: v798(0x100) = CONST 
    0x79b: v79b(0x1) = EXP v798(0x100), v793(0x0)
    0x79d: v79d = DIV v796, v79b(0x1)
    0x79e: v79e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b3: v7b3 = AND v79e(0xffffffffffffffffffffffffffffffffffffffff), v79d
    0x7b7: JUMP v171(0x178)

    Begin block 0x178
    prev=[0x78e], succ=[0x254, 0x258]
    =================================
    0x17c: v17c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x191: v191 = AND v17c(0xffffffffffffffffffffffffffffffffffffffff), v7b3
    0x192: v192(0x49917511) = CONST 
    0x197: v197 = CALLER 
    0x198: v198 = CALLVALUE 
    0x199: v199 = ADDRESS 
    0x19a: v19a(0x0) = CONST 
    0x19c: v19c(0x40) = CONST 
    0x19e: v19e = MLOAD v19c(0x40)
    0x19f: v19f(0x40) = CONST 
    0x1a1: v1a1 = ADD v19f(0x40), v19e
    0x1a2: MSTORE v1a1, v19a(0x0)
    0x1a3: v1a3(0x40) = CONST 
    0x1a5: v1a5 = MLOAD v1a3(0x40)
    0x1a7: v1a7(0xffffffff) = CONST 
    0x1ac: v1ac(0x49917511) = AND v1a7(0xffffffff), v192(0x49917511)
    0x1ad: v1ad(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1cb: v1cb(0x4991751100000000000000000000000000000000000000000000000000000000) = MUL v1ad(0x100000000000000000000000000000000000000000000000000000000), v1ac(0x49917511)
    0x1cd: MSTORE v1a5, v1cb(0x4991751100000000000000000000000000000000000000000000000000000000)
    0x1ce: v1ce(0x4) = CONST 
    0x1d0: v1d0 = ADD v1ce(0x4), v1a5
    0x1d3: v1d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e8: v1e8 = AND v1d3(0xffffffffffffffffffffffffffffffffffffffff), v197
    0x1e9: v1e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fe: v1fe = AND v1e9(0xffffffffffffffffffffffffffffffffffffffff), v1e8
    0x200: MSTORE v1d0, v1fe
    0x201: v201(0x20) = CONST 
    0x203: v203 = ADD v201(0x20), v1d0
    0x206: MSTORE v203, v198
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), v203
    0x20b: v20b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x220: v220 = AND v20b(0xffffffffffffffffffffffffffffffffffffffff), v199
    0x221: v221(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x236: v236 = AND v221(0xffffffffffffffffffffffffffffffffffffffff), v220
    0x238: MSTORE v209, v236
    0x239: v239(0x20) = CONST 
    0x23b: v23b = ADD v239(0x20), v209
    0x241: v241(0x40) = CONST 
    0x244: v244 = MLOAD v241(0x40)
    0x247: v247 = SUB v23b, v244
    0x249: v249(0x0) = CONST 
    0x24d: v24d = EXTCODESIZE v191
    0x24e: v24e = ISZERO v24d
    0x24f: v24f = ISZERO v24e
    0x250: v250(0x258) = CONST 
    0x253: JUMPI v250(0x258), v24f

    Begin block 0x254
    prev=[0x178], succ=[]
    =================================
    0x254: v254(0x0) = CONST 
    0x257: REVERT v254(0x0), v254(0x0)

    Begin block 0x258
    prev=[0x178], succ=[0x265, 0x269]
    =================================
    0x259: v259(0x2c6) = CONST 
    0x25c: v25c = GAS 
    0x25d: v25d = SUB v25c, v259(0x2c6)
    0x25e: v25e = CALL v25d, v191, v249(0x0), v244, v247, v244, v241(0x40)
    0x25f: v25f = ISZERO v25e
    0x260: v260 = ISZERO v25f
    0x261: v261(0x269) = CONST 
    0x264: JUMPI v261(0x269), v260

    Begin block 0x265
    prev=[0x258], succ=[]
    =================================
    0x265: v265(0x0) = CONST 
    0x268: REVERT v265(0x0), v265(0x0)

    Begin block 0x269
    prev=[0x258], succ=[0x290, 0x294]
    =================================
    0x26d: v26d(0x40) = CONST 
    0x26f: v26f = MLOAD v26d(0x40)
    0x271: v271 = MLOAD v26f
    0x273: v273(0x20) = CONST 
    0x275: v275 = ADD v273(0x20), v26f
    0x277: v277 = MLOAD v275
    0x282: v282(0x1) = CONST 
    0x284: v284(0x0) = ISZERO v282(0x1)
    0x285: v285(0x1) = ISZERO v284(0x0)
    0x287: v287 = ISZERO v271
    0x288: v288 = ISZERO v287
    0x289: v289 = EQ v288, v285(0x1)
    0x28a: v28a = ISZERO v289
    0x28b: v28b = ISZERO v28a
    0x28c: v28c(0x294) = CONST 
    0x28f: JUMPI v28c(0x294), v28b

    Begin block 0x290
    prev=[0x269], succ=[]
    =================================
    0x290: v290(0x0) = CONST 
    0x293: REVERT v290(0x0), v290(0x0)

    Begin block 0x294
    prev=[0x269], succ=[0x29e, 0x2bd]
    =================================
    0x295: v295(0x0) = CONST 
    0x298: v298 = GT v277, v295(0x0)
    0x299: v299 = ISZERO v298
    0x29a: v29a(0x2bd) = CONST 
    0x29d: JUMPI v29a(0x2bd), v299

    Begin block 0x29e
    prev=[0x294], succ=[0x2a7]
    =================================
    0x29e: v29e(0x2a7) = CONST 
    0x2a1: v2a1 = CALLER 
    0x2a3: v2a3(0x7b8) = CONST 
    0x2a6: v2a6_0 = CALLPRIVATE v2a3(0x7b8), v277, v2a1, v29e(0x2a7)

    Begin block 0x2a7
    prev=[0x29e], succ=[0x2b8, 0x2bc]
    =================================
    0x2aa: v2aa(0x1) = CONST 
    0x2ac: v2ac(0x0) = ISZERO v2aa(0x1)
    0x2ad: v2ad(0x1) = ISZERO v2ac(0x0)
    0x2af: v2af = ISZERO v2a6_0
    0x2b0: v2b0 = ISZERO v2af
    0x2b1: v2b1 = EQ v2b0, v2ad(0x1)
    0x2b2: v2b2 = ISZERO v2b1
    0x2b3: v2b3 = ISZERO v2b2
    0x2b4: v2b4(0x2bc) = CONST 
    0x2b7: JUMPI v2b4(0x2bc), v2b3

    Begin block 0x2b8
    prev=[0x2a7], succ=[]
    =================================
    0x2b8: v2b8(0x0) = CONST 
    0x2bb: REVERT v2b8(0x0), v2b8(0x0)

    Begin block 0x2bc
    prev=[0x2a7], succ=[0x2bd]
    =================================
    0x3766: v3766(0x2bd) = CONST 
    0x3786: JUMP v3766(0x2bd)

    Begin block 0x2bd
    prev=[0x294, 0x2bc], succ=[0x2c7]
    =================================
    0x2be: v2be(0x2c7) = CONST 
    0x2c1: v2c1 = CALLVALUE 
    0x2c3: v2c3(0x882) = CONST 
    0x2c6: v2c6_0 = CALLPRIVATE v2c3(0x882), v277, v2c1, v2be(0x2c7)

    Begin block 0x2c7
    prev=[0x2bd], succ=[0x312]
    =================================
    0x2ca: v2ca(0x312) = CONST 
    0x2cd: v2cd(0x8) = CONST 
    0x2cf: v2cf(0x0) = CONST 
    0x2d1: v2d1 = CALLER 
    0x2d2: v2d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e7: v2e7 = AND v2d2(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0x2e8: v2e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fd: v2fd = AND v2e8(0xffffffffffffffffffffffffffffffffffffffff), v2e7
    0x2ff: MSTORE v2cf(0x0), v2fd
    0x300: v300(0x20) = CONST 
    0x302: v302(0x20) = ADD v300(0x20), v2cf(0x0)
    0x305: MSTORE v302(0x20), v2cd(0x8)
    0x306: v306(0x20) = CONST 
    0x308: v308(0x40) = ADD v306(0x20), v302(0x20)
    0x309: v309(0x0) = CONST 
    0x30b: v30b = SHA3 v309(0x0), v308(0x40)
    0x30c: v30c = SLOAD v30b
    0x30e: v30e(0x89e) = CONST 
    0x311: v311_0 = CALLPRIVATE v30e(0x89e), v2c6_0, v30c, v2ca(0x312)

    Begin block 0x312
    prev=[0x2c7], succ=[0x361]
    =================================
    0x313: v313(0x8) = CONST 
    0x315: v315(0x0) = CONST 
    0x317: v317 = CALLER 
    0x318: v318(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x32d: v32d = AND v318(0xffffffffffffffffffffffffffffffffffffffff), v317
    0x32e: v32e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x343: v343 = AND v32e(0xffffffffffffffffffffffffffffffffffffffff), v32d
    0x345: MSTORE v315(0x0), v343
    0x346: v346(0x20) = CONST 
    0x348: v348(0x20) = ADD v346(0x20), v315(0x0)
    0x34b: MSTORE v348(0x20), v313(0x8)
    0x34c: v34c(0x20) = CONST 
    0x34e: v34e(0x40) = ADD v34c(0x20), v348(0x20)
    0x34f: v34f(0x0) = CONST 
    0x351: v351 = SHA3 v34f(0x0), v34e(0x40)
    0x354: SSTORE v351, v311_0
    0x356: v356(0x361) = CONST 
    0x359: v359(0x5) = CONST 
    0x35b: v35b = SLOAD v359(0x5)
    0x35d: v35d(0x89e) = CONST 
    0x360: v360_0 = CALLPRIVATE v35d(0x89e), v2c6_0, v35b, v356(0x361)

    Begin block 0x361
    prev=[0x312], succ=[0x3e0]
    =================================
    0x362: v362(0x5) = CONST 
    0x366: SSTORE v362(0x5), v360_0
    0x368: v368(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x389: v389 = CALLER 
    0x38b: v38b(0x1) = CONST 
    0x38d: v38d(0x40) = CONST 
    0x38f: v38f = MLOAD v38d(0x40)
    0x392: v392(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a7: v3a7 = AND v392(0xffffffffffffffffffffffffffffffffffffffff), v389
    0x3a8: v3a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3bd: v3bd = AND v3a8(0xffffffffffffffffffffffffffffffffffffffff), v3a7
    0x3bf: MSTORE v38f, v3bd
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v38f
    0x3c5: MSTORE v3c2, v2c6_0
    0x3c6: v3c6(0x20) = CONST 
    0x3c8: v3c8 = ADD v3c6(0x20), v3c2
    0x3ca: v3ca(0x0) = ISZERO v38b(0x1)
    0x3cb: v3cb(0x1) = ISZERO v3ca(0x0)
    0x3cc: v3cc(0x0) = ISZERO v3cb(0x1)
    0x3cd: v3cd(0x1) = ISZERO v3cc(0x0)
    0x3cf: MSTORE v3c8, v3cd(0x1)
    0x3d0: v3d0(0x20) = CONST 
    0x3d2: v3d2 = ADD v3d0(0x20), v3c8
    0x3d8: v3d8(0x40) = CONST 
    0x3da: v3da = MLOAD v3d8(0x40)
    0x3dd: v3dd = SUB v3d2, v3da
    0x3df: LOG1 v3da, v3dd, v368(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x4166: v4166(0x3e0) = CONST 
    0x4186: JUMP v4166(0x3e0)

    Begin block 0x3e0
    prev=[0xd0, 0x361], succ=[]
    =================================
    0x3e6: STOP 

}

function 0xd4f(vd4farg0, vd4farg1) private {
    Begin block 0xd4f
    prev=[], succ=[0xda9, 0xdad]
    =================================
    0xd50: vd50(0x0) = CONST 
    0xd52: vd52(0x1) = CONST 
    0xd54: vd54(0x0) = CONST 
    0xd57: vd57 = SLOAD vd52(0x1)
    0xd59: vd59(0x100) = CONST 
    0xd5c: vd5c(0x1) = EXP vd59(0x100), vd54(0x0)
    0xd5e: vd5e = DIV vd57, vd5c(0x1)
    0xd5f: vd5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd74: vd74 = AND vd5f(0xffffffffffffffffffffffffffffffffffffffff), vd5e
    0xd75: vd75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8a: vd8a = AND vd75(0xffffffffffffffffffffffffffffffffffffffff), vd74
    0xd8b: vd8b = CALLER 
    0xd8c: vd8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda1: vda1 = AND vd8c(0xffffffffffffffffffffffffffffffffffffffff), vd8b
    0xda2: vda2 = EQ vda1, vd8a
    0xda3: vda3 = ISZERO vda2
    0xda4: vda4 = ISZERO vda3
    0xda5: vda5(0xdad) = CONST 
    0xda8: JUMPI vda5(0xdad), vda4

    Begin block 0xda9
    prev=[0xd4f], succ=[]
    =================================
    0xda9: vda9(0x0) = CONST 
    0xdac: REVERT vda9(0x0), vda9(0x0)

    Begin block 0xdad
    prev=[0xd4f], succ=[0xdb9, 0x326e8]
    =================================
    0xdae: vdae(0x6) = CONST 
    0xdb0: vdb0 = SLOAD vdae(0x6)
    0xdb1: vdb1 = TIMESTAMP 
    0xdb2: vdb2 = LT vdb1, vdb0
    0xdb3: vdb3 = ISZERO vdb2
    0xdb4: vdb4 = ISZERO vdb3
    0xdb5: vdb5(0x326e8) = CONST 
    0xdb8: JUMPI vdb5(0x326e8), vdb4

    Begin block 0xdb9
    prev=[0xdad], succ=[0x5e970]
    =================================
    0xdba: vdba(0x9) = CONST 
    0xdbc: vdbc(0x3) = CONST 
    0xdbe: vdbe(0x100) = CONST 
    0xdc1: vdc1(0x1000000) = EXP vdbe(0x100), vdbc(0x3)
    0xdc3: vdc3 = SLOAD vdba(0x9)
    0xdc5: vdc5(0xff) = CONST 
    0xdc7: vdc7(0xff000000) = MUL vdc5(0xff), vdc1(0x1000000)
    0xdc8: vdc8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff) = NOT vdc7(0xff000000)
    0xdc9: vdc9 = AND vdc8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff), vdc3
    0xdcc: vdcc = ISZERO vd4farg0
    0xdcd: vdcd = ISZERO vdcc
    0xdce: vdce = MUL vdcd, vdc1(0x1000000)
    0xdcf: vdcf = OR vdce, vdc9
    0xdd1: SSTORE vdba(0x9), vdcf
    0xdd3: vdd3(0x1) = CONST 
    0xa566: va566(0x5e970) = CONST 
    0xa586: JUMP va566(0x5e970)

    Begin block 0x5e970
    prev=[0xdb9], succ=[]
    =================================
    0x5e974: RETURNPRIVATE vd4farg1, vdd3(0x1)

    Begin block 0x326e8
    prev=[0xdad], succ=[]
    =================================
    0x326ec: RETURNPRIVATE vd4farg1, vd50(0x0)

}

function 0xdf4(vdf4arg0, vdf4arg1, vdf4arg2) private {
    Begin block 0xdf4
    prev=[], succ=[0xe4e, 0xe52]
    =================================
    0xdf5: vdf5(0x0) = CONST 
    0xdf7: vdf7(0x1) = CONST 
    0xdf9: vdf9(0x0) = CONST 
    0xdfc: vdfc = SLOAD vdf7(0x1)
    0xdfe: vdfe(0x100) = CONST 
    0xe01: ve01(0x1) = EXP vdfe(0x100), vdf9(0x0)
    0xe03: ve03 = DIV vdfc, ve01(0x1)
    0xe04: ve04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe19: ve19 = AND ve04(0xffffffffffffffffffffffffffffffffffffffff), ve03
    0xe1a: ve1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2f: ve2f = AND ve1a(0xffffffffffffffffffffffffffffffffffffffff), ve19
    0xe30: ve30 = CALLER 
    0xe31: ve31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe46: ve46 = AND ve31(0xffffffffffffffffffffffffffffffffffffffff), ve30
    0xe47: ve47 = EQ ve46, ve2f
    0xe48: ve48 = ISZERO ve47
    0xe49: ve49 = ISZERO ve48
    0xe4a: ve4a(0xe52) = CONST 
    0xe4d: JUMPI ve4a(0xe52), ve49

    Begin block 0xe4e
    prev=[0xdf4], succ=[]
    =================================
    0xe4e: ve4e(0x0) = CONST 
    0xe51: REVERT ve4e(0x0), ve4e(0x0)

    Begin block 0xe52
    prev=[0xdf4], succ=[0xe69, 0xeba]
    =================================
    0xe53: ve53(0x9) = CONST 
    0xe55: ve55(0x0) = CONST 
    0xe58: ve58 = SLOAD ve53(0x9)
    0xe5a: ve5a(0x100) = CONST 
    0xe5d: ve5d(0x1) = EXP ve5a(0x100), ve55(0x0)
    0xe5f: ve5f = DIV ve58, ve5d(0x1)
    0xe60: ve60(0xff) = CONST 
    0xe62: ve62 = AND ve60(0xff), ve5f
    0xe64: ve64 = ISZERO ve62
    0xe65: ve65(0xeba) = CONST 
    0xe68: JUMPI ve65(0xeba), ve64

    Begin block 0xe69
    prev=[0xe52], succ=[0xeba]
    =================================
    0xe6a: ve6a = CALLER 
    0xe6b: ve6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe80: ve80 = AND ve6b(0xffffffffffffffffffffffffffffffffffffffff), ve6a
    0xe81: ve81(0x0) = CONST 
    0xe85: ve85 = SLOAD ve81(0x0)
    0xe87: ve87(0x100) = CONST 
    0xe8a: ve8a(0x1) = EXP ve87(0x100), ve81(0x0)
    0xe8c: ve8c = DIV ve85, ve8a(0x1)
    0xe8d: ve8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea2: vea2 = AND ve8d(0xffffffffffffffffffffffffffffffffffffffff), ve8c
    0xea3: vea3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb8: veb8 = AND vea3(0xffffffffffffffffffffffffffffffffffffffff), vea2
    0xeb9: veb9 = EQ veb8, ve80
    0xaf66: vaf66(0xeba) = CONST 
    0xaf86: JUMP vaf66(0xeba)

    Begin block 0xeba
    prev=[0xe52, 0xe69], succ=[0xec1, 0xed9]
    =================================
    0xeba_0x0: veba_0 = PHI ve62, veb9
    0xebc: vebc = ISZERO veba_0
    0xebd: vebd(0xed9) = CONST 
    0xec0: JUMPI vebd(0xed9), vebc

    Begin block 0xec1
    prev=[0xeba], succ=[0xed9]
    =================================
    0xec2: vec2(0x0) = CONST 
    0xec4: vec4(0x1) = ISZERO vec2(0x0)
    0xec5: vec5(0x0) = ISZERO vec4(0x1)
    0xec6: vec6(0x9) = CONST 
    0xec8: vec8(0x3) = CONST 
    0xecb: vecb = SLOAD vec6(0x9)
    0xecd: vecd(0x100) = CONST 
    0xed0: ved0(0x1000000) = EXP vecd(0x100), vec8(0x3)
    0xed2: ved2 = DIV vecb, ved0(0x1000000)
    0xed3: ved3(0xff) = CONST 
    0xed5: ved5 = AND ved3(0xff), ved2
    0xed6: ved6 = ISZERO ved5
    0xed7: ved7 = ISZERO ved6
    0xed8: ved8 = EQ ved7, vec5(0x0)
    0xb966: vb966(0xed9) = CONST 
    0xb986: JUMP vb966(0xed9)

    Begin block 0xed9
    prev=[0xeba, 0xec1], succ=[0xedf, 0x3270c]
    =================================
    0xed9_0x0: ved9_0 = PHI ve62, veb9, ved8
    0xeda: veda = ISZERO ved9_0
    0xedb: vedb(0x3270c) = CONST 
    0xede: JUMPI vedb(0x3270c), veda

    Begin block 0xedf
    prev=[0xed9], succ=[0xeec, 0xefc]
    =================================
    0xedf: vedf(0x1) = CONST 
    0xee1: vee1(0x0) = ISZERO vedf(0x1)
    0xee2: vee2(0x1) = ISZERO vee1(0x0)
    0xee4: vee4 = ISZERO vdf4arg0
    0xee5: vee5 = ISZERO vee4
    0xee6: vee6 = EQ vee5, vee2(0x1)
    0xee7: vee7 = ISZERO vee6
    0xee8: vee8(0xefc) = CONST 
    0xeeb: JUMPI vee8(0xefc), vee7

    Begin block 0xeec
    prev=[0xedf], succ=[0xef9]
    =================================
    0xeec: veec(0xef9) = CONST 
    0xeef: veef(0x5) = CONST 
    0xef1: vef1 = SLOAD veef(0x5)
    0xef2: vef2(0x7) = CONST 
    0xef4: vef4 = SLOAD vef2(0x7)
    0xef5: vef5(0x882) = CONST 
    0xef8: vef8_0 = CALLPRIVATE vef5(0x882), vef4, vef1, veec(0xef9)

    Begin block 0xef9
    prev=[0xeec], succ=[0xefc]
    =================================
    0xc366: vc366(0xefc) = CONST 
    0xc386: JUMP vc366(0xefc)

    Begin block 0xefc
    prev=[0xedf, 0xef9], succ=[0xf1e, 0xf22]
    =================================
    0xefc_0x2: vefc_2 = PHI vdf4arg1, vef8_0
    0xefe: vefe = ADDRESS 
    0xeff: veff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf14: vf14 = AND veff(0xffffffffffffffffffffffffffffffffffffffff), vefe
    0xf15: vf15 = BALANCE vf14
    0xf16: vf16 = LT vf15, vefc_2
    0xf17: vf17 = ISZERO vf16
    0xf18: vf18 = ISZERO vf17
    0xf19: vf19 = ISZERO vf18
    0xf1a: vf1a(0xf22) = CONST 
    0xf1d: JUMPI vf1a(0xf22), vf19

    Begin block 0xf1e
    prev=[0xefc], succ=[]
    =================================
    0xf1e: vf1e(0x0) = CONST 
    0xf21: REVERT vf1e(0x0), vf1e(0x0)

    Begin block 0xf22
    prev=[0xefc], succ=[0xf2e]
    =================================
    0xf22_0x2: vf22_2 = PHI vdf4arg1, vef8_0
    0xf23: vf23(0xf2e) = CONST 
    0xf26: vf26(0x7) = CONST 
    0xf28: vf28 = SLOAD vf26(0x7)
    0xf2a: vf2a(0x89e) = CONST 
    0xf2d: vf2d_0 = CALLPRIVATE vf2a(0x89e), vf22_2, vf28, vf23(0xf2e)

    Begin block 0xf2e
    prev=[0xf22], succ=[0x15dd]
    =================================
    0xf2f: vf2f(0x7) = CONST 
    0xf33: SSTORE vf2f(0x7), vf2d_0
    0xf35: vf35(0xf3d) = CONST 
    0xf39: vf39(0x15dd) = CONST 
    0xf3c: JUMP vf39(0x15dd)

    Begin block 0x15dd
    prev=[0xf2e], succ=[0x160b]
    =================================
    0x15dd_0x0: v15dd_0 = PHI vdf4arg1, vef8_0
    0x15de: v15de(0x0) = CONST 
    0x15e1: v15e1(0x160b) = CONST 
    0x15e4: v15e4(0x0) = CONST 
    0x15e8: v15e8 = SLOAD v15e4(0x0)
    0x15ea: v15ea(0x100) = CONST 
    0x15ed: v15ed(0x1) = EXP v15ea(0x100), v15e4(0x0)
    0x15ef: v15ef = DIV v15e8, v15ed(0x1)
    0x15f0: v15f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1605: v1605 = AND v15f0(0xffffffffffffffffffffffffffffffffffffffff), v15ef
    0x1607: v1607(0x7b8) = CONST 
    0x160a: v160a_0 = CALLPRIVATE v1607(0x7b8), v15dd_0, v1605, v15e1(0x160b)

    Begin block 0x160b
    prev=[0x15dd], succ=[0x161c, 0x1620]
    =================================
    0x160e: v160e(0x1) = CONST 
    0x1610: v1610(0x0) = ISZERO v160e(0x1)
    0x1611: v1611(0x1) = ISZERO v1610(0x0)
    0x1613: v1613 = ISZERO v160a_0
    0x1614: v1614 = ISZERO v1613
    0x1615: v1615 = EQ v1614, v1611(0x1)
    0x1616: v1616 = ISZERO v1615
    0x1617: v1617 = ISZERO v1616
    0x1618: v1618(0x1620) = CONST 
    0x161b: JUMPI v1618(0x1620), v1617

    Begin block 0x161c
    prev=[0x160b], succ=[]
    =================================
    0x161c: v161c(0x0) = CONST 
    0x161f: REVERT v161c(0x0), v161c(0x0)

    Begin block 0x1620
    prev=[0x160b], succ=[0xf3d]
    =================================
    0x1621: v1621(0x1) = CONST 
    0x1629: JUMP vf35(0xf3d)

    Begin block 0xf3d
    prev=[0x1620], succ=[0xf4e, 0xf52]
    =================================
    0xf40: vf40(0x1) = CONST 
    0xf42: vf42(0x0) = ISZERO vf40(0x1)
    0xf43: vf43(0x1) = ISZERO vf42(0x0)
    0xf45: vf45 = ISZERO v1621(0x1)
    0xf46: vf46 = ISZERO vf45
    0xf47: vf47 = EQ vf46, vf43(0x1)
    0xf48: vf48 = ISZERO vf47
    0xf49: vf49 = ISZERO vf48
    0xf4a: vf4a(0xf52) = CONST 
    0xf4d: JUMPI vf4a(0xf52), vf49

    Begin block 0xf4e
    prev=[0xf3d], succ=[]
    =================================
    0xf4e: vf4e(0x0) = CONST 
    0xf51: REVERT vf4e(0x0), vf4e(0x0)

    Begin block 0xf52
    prev=[0xf3d], succ=[0x5e994]
    =================================
    0xcd66: vcd66(0x5e994) = CONST 
    0xcd86: JUMP vcd66(0x5e994)

    Begin block 0x5e994
    prev=[0xf52], succ=[]
    =================================
    0x5e99c: RETURNPRIVATE vdf4arg2, v1621(0x1)

    Begin block 0x3270c
    prev=[0xed9], succ=[]
    =================================
    0x32714: RETURNPRIVATE vdf4arg2, vdf5(0x0)

}

