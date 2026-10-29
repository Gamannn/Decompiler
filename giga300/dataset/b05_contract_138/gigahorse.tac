// ---- Gigahorse recovered facts ----
// Contract: b05_contract_138
// Public functions (17):
//   bounty()  [0x943dfef1]
//   buy(address)  [0xf088d547]
//   checkBalance()  [0xc71daccb]
//   checkInvestments(address)  [0x835c1154]
//   checkRecentInvestment(address)  [0x4484780b]
//   checkReferral(address)  [0xc19f80e]
//   checkWithdrawals(address)  [0x9d9fcc72]
//   fallback()  [0x00000000]
//   getBalance(address)  [0xf8b2cb4f]
//   getMinutes(address)  [0xf2729d8a]
//   minimum()  [0x52d6804d]
//   owner()  [0x8da5cb5b]
//   ownerWallet()  [0x9335dcb7]
//   stakingRequirement()  [0x56d399e8]
//   step()  [0xe25fe175]
//   transferOwnership(address,address)  [0x6d435421]
//   withdraw()  [0x3ccfd60b]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// Access-guarded functions (1):
//   transferOwnership(address,address) guarded by stor0x9_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x473b0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3c9b0: v3c9b0(0x473b0) = CONST 
    0x3c9d0: JUMPI v3c9b0(0x473b0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x47db0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xc19f80e) = CONST 
    0x3c: v3c = EQ v37(0xc19f80e), v35
    0x3d3b0: v3d3b0(0x47db0) = CONST 
    0x3d3d0: JUMPI v3d3b0(0x47db0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x487b0]
    =================================
    0x42: v42(0x3ccfd60b) = CONST 
    0x47: v47 = EQ v42(0x3ccfd60b), v35
    0x3ddb0: v3ddb0(0x487b0) = CONST 
    0x3ddd0: JUMPI v3ddb0(0x487b0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x491b0]
    =================================
    0x4d: v4d(0x4484780b) = CONST 
    0x52: v52 = EQ v4d(0x4484780b), v35
    0x3e7b0: v3e7b0(0x491b0) = CONST 
    0x3e7d0: JUMPI v3e7b0(0x491b0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x49bb0]
    =================================
    0x58: v58(0x52d6804d) = CONST 
    0x5d: v5d = EQ v58(0x52d6804d), v35
    0x3f1b0: v3f1b0(0x49bb0) = CONST 
    0x3f1d0: JUMPI v3f1b0(0x49bb0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x4a5b0]
    =================================
    0x63: v63(0x56d399e8) = CONST 
    0x68: v68 = EQ v63(0x56d399e8), v35
    0x3fbb0: v3fbb0(0x4a5b0) = CONST 
    0x3fbd0: JUMPI v3fbb0(0x4a5b0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x4afb0]
    =================================
    0x6e: v6e(0x6d435421) = CONST 
    0x73: v73 = EQ v6e(0x6d435421), v35
    0x405b0: v405b0(0x4afb0) = CONST 
    0x405d0: JUMPI v405b0(0x4afb0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x4b9b0]
    =================================
    0x79: v79(0x835c1154) = CONST 
    0x7e: v7e = EQ v79(0x835c1154), v35
    0x40fb0: v40fb0(0x4b9b0) = CONST 
    0x40fd0: JUMPI v40fb0(0x4b9b0), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x4c3b0]
    =================================
    0x84: v84(0x8da5cb5b) = CONST 
    0x89: v89 = EQ v84(0x8da5cb5b), v35
    0x419b0: v419b0(0x4c3b0) = CONST 
    0x419d0: JUMPI v419b0(0x4c3b0), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4cdb0]
    =================================
    0x8f: v8f(0x9335dcb7) = CONST 
    0x94: v94 = EQ v8f(0x9335dcb7), v35
    0x423b0: v423b0(0x4cdb0) = CONST 
    0x423d0: JUMPI v423b0(0x4cdb0), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4d7b0]
    =================================
    0x9a: v9a(0x943dfef1) = CONST 
    0x9f: v9f = EQ v9a(0x943dfef1), v35
    0x42db0: v42db0(0x4d7b0) = CONST 
    0x42dd0: JUMPI v42db0(0x4d7b0), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4e1b0]
    =================================
    0xa5: va5(0x9d9fcc72) = CONST 
    0xaa: vaa = EQ va5(0x9d9fcc72), v35
    0x437b0: v437b0(0x4e1b0) = CONST 
    0x437d0: JUMPI v437b0(0x4e1b0), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4ebb0]
    =================================
    0xb0: vb0(0xc71daccb) = CONST 
    0xb5: vb5 = EQ vb0(0xc71daccb), v35
    0x441b0: v441b0(0x4ebb0) = CONST 
    0x441d0: JUMPI v441b0(0x4ebb0), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4f5b0]
    =================================
    0xbb: vbb(0xe25fe175) = CONST 
    0xc0: vc0 = EQ vbb(0xe25fe175), v35
    0x44bb0: v44bb0(0x4f5b0) = CONST 
    0x44bd0: JUMPI v44bb0(0x4f5b0), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x4ffb0]
    =================================
    0xc6: vc6(0xf088d547) = CONST 
    0xcb: vcb = EQ vc6(0xf088d547), v35
    0x455b0: v455b0(0x4ffb0) = CONST 
    0x455d0: JUMPI v455b0(0x4ffb0), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x509b0]
    =================================
    0xd1: vd1(0xf2729d8a) = CONST 
    0xd6: vd6 = EQ vd1(0xf2729d8a), v35
    0x45fb0: v45fb0(0x509b0) = CONST 
    0x45fd0: JUMPI v45fb0(0x509b0), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x473b0, 0x513b0]
    =================================
    0xdc: vdc(0xf8b2cb4f) = CONST 
    0xe1: ve1 = EQ vdc(0xf8b2cb4f), v35
    0x469b0: v469b0(0x513b0) = CONST 
    0x469d0: JUMPI v469b0(0x513b0), ve1

    Begin block 0x473b0
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x473d0: v473d0(0xe6) = CONST 
    0x473f0: CALLPRIVATE v473d0(0xe6)

    Begin block 0x513b0
    prev=[0xdb], succ=[]
    =================================
    0x513d0: v513d0(0x4de) = CONST 
    0x513f0: CALLPRIVATE v513d0(0x4de)

    Begin block 0x509b0
    prev=[0xd0], succ=[]
    =================================
    0x509d0: v509d0(0x487) = CONST 
    0x509f0: CALLPRIVATE v509d0(0x487)

    Begin block 0x4ffb0
    prev=[0xc5], succ=[]
    =================================
    0x4ffd0: v4ffd0(0x451) = CONST 
    0x4fff0: CALLPRIVATE v4ffd0(0x451)

    Begin block 0x4f5b0
    prev=[0xba], succ=[]
    =================================
    0x4f5d0: v4f5d0(0x426) = CONST 
    0x4f5f0: CALLPRIVATE v4f5d0(0x426)

    Begin block 0x4ebb0
    prev=[0xaf], succ=[]
    =================================
    0x4ebd0: v4ebd0(0x3fb) = CONST 
    0x4ebf0: CALLPRIVATE v4ebd0(0x3fb)

    Begin block 0x4e1b0
    prev=[0xa4], succ=[]
    =================================
    0x4e1d0: v4e1d0(0x3a4) = CONST 
    0x4e1f0: CALLPRIVATE v4e1d0(0x3a4)

    Begin block 0x4d7b0
    prev=[0x99], succ=[]
    =================================
    0x4d7d0: v4d7d0(0x38d) = CONST 
    0x4d7f0: CALLPRIVATE v4d7d0(0x38d)

    Begin block 0x4cdb0
    prev=[0x8e], succ=[]
    =================================
    0x4cdd0: v4cdd0(0x336) = CONST 
    0x4cdf0: CALLPRIVATE v4cdd0(0x336)

    Begin block 0x4c3b0
    prev=[0x83], succ=[]
    =================================
    0x4c3d0: v4c3d0(0x2df) = CONST 
    0x4c3f0: CALLPRIVATE v4c3d0(0x2df)

    Begin block 0x4b9b0
    prev=[0x78], succ=[]
    =================================
    0x4b9d0: v4b9d0(0x288) = CONST 
    0x4b9f0: CALLPRIVATE v4b9d0(0x288)

    Begin block 0x4afb0
    prev=[0x6d], succ=[]
    =================================
    0x4afd0: v4afd0(0x225) = CONST 
    0x4aff0: CALLPRIVATE v4afd0(0x225)

    Begin block 0x4a5b0
    prev=[0x62], succ=[]
    =================================
    0x4a5d0: v4a5d0(0x1fa) = CONST 
    0x4a5f0: CALLPRIVATE v4a5d0(0x1fa)

    Begin block 0x49bb0
    prev=[0x57], succ=[]
    =================================
    0x49bd0: v49bd0(0x1cf) = CONST 
    0x49bf0: CALLPRIVATE v49bd0(0x1cf)

    Begin block 0x491b0
    prev=[0x4c], succ=[]
    =================================
    0x491d0: v491d0(0x178) = CONST 
    0x491f0: CALLPRIVATE v491d0(0x178)

    Begin block 0x487b0
    prev=[0x41], succ=[]
    =================================
    0x487d0: v487d0(0x149) = CONST 
    0x487f0: CALLPRIVATE v487d0(0x149)

    Begin block 0x47db0
    prev=[0xd], succ=[]
    =================================
    0x47dd0: v47dd0(0xf2) = CONST 
    0x47df0: CALLPRIVATE v47dd0(0xf2)

}

function 0x1024(v1024arg0, v1024arg1) private {
    Begin block 0x1024
    prev=[], succ=[0x1086]
    =================================
    0x1025: v1025(0x0) = CONST 
    0x1028: v1028(0x0) = CONST 
    0x102b: v102b(0x0) = CONST 
    0x102e: v102e(0x0) = CONST 
    0x1030: v1030(0x1094) = CONST 
    0x1033: v1033(0x3c) = CONST 
    0x1035: v1035(0x1086) = CONST 
    0x1038: v1038(0x2) = CONST 
    0x103a: v103a(0x0) = CONST 
    0x103d: v103d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1052: v1052 = AND v103d(0xffffffffffffffffffffffffffffffffffffffff), v1024arg0
    0x1053: v1053(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1068: v1068 = AND v1053(0xffffffffffffffffffffffffffffffffffffffff), v1052
    0x106a: MSTORE v103a(0x0), v1068
    0x106b: v106b(0x20) = CONST 
    0x106d: v106d(0x20) = ADD v106b(0x20), v103a(0x0)
    0x1070: MSTORE v106d(0x20), v1038(0x2)
    0x1071: v1071(0x20) = CONST 
    0x1073: v1073(0x40) = ADD v1071(0x20), v106d(0x20)
    0x1074: v1074(0x0) = CONST 
    0x1076: v1076 = SHA3 v1074(0x0), v1073(0x40)
    0x1077: v1077 = SLOAD v1076
    0x1078: v1078 = TIMESTAMP 
    0x1079: v1079(0x12cd) = CONST 
    0x107f: v107f(0xffffffff) = CONST 
    0x1084: v1084(0x12cd) = AND v107f(0xffffffff), v1079(0x12cd)
    0x1085: v1085_0 = CALLPRIVATE v1084(0x12cd), v1077, v1078, v1035(0x1086)

    Begin block 0x1086
    prev=[0x1024], succ=[0x1094]
    =================================
    0x1087: v1087(0x1294) = CONST 
    0x108d: v108d(0xffffffff) = CONST 
    0x1092: v1092(0x1294) = AND v108d(0xffffffff), v1087(0x1294)
    0x1093: v1093_0 = CALLPRIVATE v1092(0x1294), v1033(0x3c), v1085_0, v1030(0x1094)

    Begin block 0x1094
    prev=[0x1086], succ=[0x10a1, 0x118e]
    =================================
    0x1097: v1097(0x10e1) = CONST 
    0x109b: v109b = LT v1093_0, v1097(0x10e1)
    0x109c: v109c = ISZERO v109b
    0x109d: v109d(0x118e) = CONST 
    0x10a0: JUMPI v109d(0x118e), v109c

    Begin block 0x10a1
    prev=[0x1094], succ=[0x10f9]
    =================================
    0x10a1: v10a1(0x1107) = CONST 
    0x10a4: v10a4(0x64) = CONST 
    0x10a6: v10a6(0x10f9) = CONST 
    0x10a9: v10a9(0x5) = CONST 
    0x10ab: v10ab = SLOAD v10a9(0x5)
    0x10ac: v10ac(0x1) = CONST 
    0x10ae: v10ae(0x0) = CONST 
    0x10b1: v10b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c6: v10c6 = AND v10b1(0xffffffffffffffffffffffffffffffffffffffff), v1024arg0
    0x10c7: v10c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10dc: v10dc = AND v10c7(0xffffffffffffffffffffffffffffffffffffffff), v10c6
    0x10de: MSTORE v10ae(0x0), v10dc
    0x10df: v10df(0x20) = CONST 
    0x10e1: v10e1(0x20) = ADD v10df(0x20), v10ae(0x0)
    0x10e4: MSTORE v10e1(0x20), v10ac(0x1)
    0x10e5: v10e5(0x20) = CONST 
    0x10e7: v10e7(0x40) = ADD v10e5(0x20), v10e1(0x20)
    0x10e8: v10e8(0x0) = CONST 
    0x10ea: v10ea = SHA3 v10e8(0x0), v10e7(0x40)
    0x10eb: v10eb = SLOAD v10ea
    0x10ec: v10ec(0x1259) = CONST 
    0x10f2: v10f2(0xffffffff) = CONST 
    0x10f7: v10f7(0x1259) = AND v10f2(0xffffffff), v10ec(0x1259)
    0x10f8: v10f8_0 = CALLPRIVATE v10f7(0x1259), v10ab, v10eb, v10a6(0x10f9)

    Begin block 0x10f9
    prev=[0x10a1], succ=[0x1107]
    =================================
    0x10fa: v10fa(0x1294) = CONST 
    0x1100: v1100(0xffffffff) = CONST 
    0x1105: v1105(0x1294) = AND v1100(0xffffffff), v10fa(0x1294)
    0x1106: v1106_0 = CALLPRIVATE v1105(0x1294), v10a4(0x64), v10f8_0, v10a1(0x1107)

    Begin block 0x1107
    prev=[0x10f9], succ=[0x1122]
    =================================
    0x110a: v110a(0x1130) = CONST 
    0x110d: v110d(0x5a0) = CONST 
    0x1110: v1110(0x1122) = CONST 
    0x1115: v1115(0x1259) = CONST 
    0x111b: v111b(0xffffffff) = CONST 
    0x1120: v1120(0x1259) = AND v111b(0xffffffff), v1115(0x1259)
    0x1121: v1121_0 = CALLPRIVATE v1120(0x1259), v1093_0, v1106_0, v1110(0x1122)

    Begin block 0x1122
    prev=[0x1107], succ=[0x1130]
    =================================
    0x1123: v1123(0x1294) = CONST 
    0x1129: v1129(0xffffffff) = CONST 
    0x112e: v112e(0x1294) = AND v1129(0xffffffff), v1123(0x1294)
    0x112f: v112f_0 = CALLPRIVATE v112e(0x1294), v110d(0x5a0), v1121_0, v110a(0x1130)

    Begin block 0x1130
    prev=[0x1122], succ=[0x1184]
    =================================
    0x1133: v1133(0x1184) = CONST 
    0x1136: v1136(0x3) = CONST 
    0x1138: v1138(0x0) = CONST 
    0x113b: v113b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1150: v1150 = AND v113b(0xffffffffffffffffffffffffffffffffffffffff), v1024arg0
    0x1151: v1151(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1166: v1166 = AND v1151(0xffffffffffffffffffffffffffffffffffffffff), v1150
    0x1168: MSTORE v1138(0x0), v1166
    0x1169: v1169(0x20) = CONST 
    0x116b: v116b(0x20) = ADD v1169(0x20), v1138(0x0)
    0x116e: MSTORE v116b(0x20), v1136(0x3)
    0x116f: v116f(0x20) = CONST 
    0x1171: v1171(0x40) = ADD v116f(0x20), v116b(0x20)
    0x1172: v1172(0x0) = CONST 
    0x1174: v1174 = SHA3 v1172(0x0), v1171(0x40)
    0x1175: v1175 = SLOAD v1174
    0x1177: v1177(0x12cd) = CONST 
    0x117d: v117d(0xffffffff) = CONST 
    0x1182: v1182(0x12cd) = AND v117d(0xffffffff), v1177(0x12cd)
    0x1183: v1183_0 = CALLPRIVATE v1182(0x12cd), v1175, v112f_0, v1133(0x1184)

    Begin block 0x1184
    prev=[0x1130], succ=[0x17c37]
    =================================
    0x118a: v118a(0x17c37) = CONST 
    0x118d: JUMP v118a(0x17c37)

    Begin block 0x17c37
    prev=[0x1184], succ=[]
    =================================
    0x17c41: RETURNPRIVATE v1024arg1, v1183_0

    Begin block 0x118e
    prev=[0x1094], succ=[0x11e6]
    =================================
    0x118f: v118f(0x11f4) = CONST 
    0x1192: v1192(0x64) = CONST 
    0x1194: v1194(0x11e6) = CONST 
    0x1197: v1197(0x96) = CONST 
    0x1199: v1199(0x1) = CONST 
    0x119b: v119b(0x0) = CONST 
    0x119e: v119e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b3: v11b3 = AND v119e(0xffffffffffffffffffffffffffffffffffffffff), v1024arg0
    0x11b4: v11b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c9: v11c9 = AND v11b4(0xffffffffffffffffffffffffffffffffffffffff), v11b3
    0x11cb: MSTORE v119b(0x0), v11c9
    0x11cc: v11cc(0x20) = CONST 
    0x11ce: v11ce(0x20) = ADD v11cc(0x20), v119b(0x0)
    0x11d1: MSTORE v11ce(0x20), v1199(0x1)
    0x11d2: v11d2(0x20) = CONST 
    0x11d4: v11d4(0x40) = ADD v11d2(0x20), v11ce(0x20)
    0x11d5: v11d5(0x0) = CONST 
    0x11d7: v11d7 = SHA3 v11d5(0x0), v11d4(0x40)
    0x11d8: v11d8 = SLOAD v11d7
    0x11d9: v11d9(0x1259) = CONST 
    0x11df: v11df(0xffffffff) = CONST 
    0x11e4: v11e4(0x1259) = AND v11df(0xffffffff), v11d9(0x1259)
    0x11e5: v11e5_0 = CALLPRIVATE v11e4(0x1259), v1197(0x96), v11d8, v1194(0x11e6)

    Begin block 0x11e6
    prev=[0x118e], succ=[0x11f4]
    =================================
    0x11e7: v11e7(0x1294) = CONST 
    0x11ed: v11ed(0xffffffff) = CONST 
    0x11f2: v11f2(0x1294) = AND v11ed(0xffffffff), v11e7(0x1294)
    0x11f3: v11f3_0 = CALLPRIVATE v11f2(0x1294), v1192(0x64), v11e5_0, v118f(0x11f4)

    Begin block 0x11f4
    prev=[0x11e6], succ=[0x1248]
    =================================
    0x11f7: v11f7(0x1248) = CONST 
    0x11fa: v11fa(0x3) = CONST 
    0x11fc: v11fc(0x0) = CONST 
    0x11ff: v11ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1214: v1214 = AND v11ff(0xffffffffffffffffffffffffffffffffffffffff), v1024arg0
    0x1215: v1215(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122a: v122a = AND v1215(0xffffffffffffffffffffffffffffffffffffffff), v1214
    0x122c: MSTORE v11fc(0x0), v122a
    0x122d: v122d(0x20) = CONST 
    0x122f: v122f(0x20) = ADD v122d(0x20), v11fc(0x0)
    0x1232: MSTORE v122f(0x20), v11fa(0x3)
    0x1233: v1233(0x20) = CONST 
    0x1235: v1235(0x40) = ADD v1233(0x20), v122f(0x20)
    0x1236: v1236(0x0) = CONST 
    0x1238: v1238 = SHA3 v1236(0x0), v1235(0x40)
    0x1239: v1239 = SLOAD v1238
    0x123b: v123b(0x12cd) = CONST 
    0x1241: v1241(0xffffffff) = CONST 
    0x1246: v1246(0x12cd) = AND v1241(0xffffffff), v123b(0x12cd)
    0x1247: v1247_0 = CALLPRIVATE v1246(0x12cd), v1239, v11f3_0, v11f7(0x1248)

    Begin block 0x1248
    prev=[0x11f4], succ=[0x17c87]
    =================================
    0x8028: v8028(0x17c87) = CONST 
    0x8048: JUMP v8028(0x17c87)

    Begin block 0x17c87
    prev=[0x1248], succ=[]
    =================================
    0x17c91: RETURNPRIVATE v1024arg1, v1247_0

}

function 0x1259(v1259arg0, v1259arg1, v1259arg2) private {
    Begin block 0x1259
    prev=[], succ=[0x1266, 0x126e]
    =================================
    0x125a: v125a(0x0) = CONST 
    0x125d: v125d(0x0) = CONST 
    0x1260: v1260 = EQ v1259arg1, v125d(0x0)
    0x1261: v1261 = ISZERO v1260
    0x1262: v1262(0x126e) = CONST 
    0x1265: JUMPI v1262(0x126e), v1261

    Begin block 0x1266
    prev=[0x1259], succ=[0x17c61]
    =================================
    0x1266: v1266(0x0) = CONST 
    0x126a: v126a(0x17c61) = CONST 
    0x126d: JUMP v126a(0x17c61)

    Begin block 0x17c61
    prev=[0x1266], succ=[]
    =================================
    0x17c67: RETURNPRIVATE v1259arg2, v1266(0x0)

    Begin block 0x126e
    prev=[0x1259], succ=[0x127e, 0x127f]
    =================================
    0x1271: v1271 = MUL v1259arg1, v1259arg0
    0x1278: v1278 = ISZERO v1259arg1
    0x1279: v1279 = ISZERO v1278
    0x127a: v127a(0x127f) = CONST 
    0x127d: JUMPI v127a(0x127f), v1279

    Begin block 0x127e
    prev=[0x126e], succ=[]
    =================================
    0x127e: THROW 

    Begin block 0x127f
    prev=[0x126e], succ=[0x1288, 0x1289]
    =================================
    0x1280: v1280 = DIV v1271, v1259arg1
    0x1281: v1281 = EQ v1280, v1259arg0
    0x1282: v1282 = ISZERO v1281
    0x1283: v1283 = ISZERO v1282
    0x1284: v1284(0x1289) = CONST 
    0x1287: JUMPI v1284(0x1289), v1283

    Begin block 0x1288
    prev=[0x127f], succ=[]
    =================================
    0x1288: THROW 

    Begin block 0x1289
    prev=[0x127f], succ=[0x1e438]
    =================================
    0x8a28: v8a28(0x1e438) = CONST 
    0x8a48: JUMP v8a28(0x1e438)

    Begin block 0x1e438
    prev=[0x1289], succ=[]
    =================================
    0x1e43e: RETURNPRIVATE v1259arg2, v1271

}

function 0x1294(v1294arg0, v1294arg1, v1294arg2) private {
    Begin block 0x1294
    prev=[], succ=[0x12a1, 0x12a2]
    =================================
    0x1295: v1295(0x0) = CONST 
    0x129b: v129b = ISZERO v1294arg0
    0x129c: v129c = ISZERO v129b
    0x129d: v129d(0x12a2) = CONST 
    0x12a0: JUMPI v129d(0x12a2), v129c

    Begin block 0x12a1
    prev=[0x1294], succ=[]
    =================================
    0x12a1: THROW 

    Begin block 0x12a2
    prev=[0x1294], succ=[]
    =================================
    0x12a3: v12a3 = DIV v1294arg1, v1294arg0
    0x12ae: RETURNPRIVATE v1294arg2, v12a3

}

function 0x12af(v12afarg0, v12afarg1, v12afarg2) private {
    Begin block 0x12af
    prev=[], succ=[0x12c2, 0x12c3]
    =================================
    0x12b0: v12b0(0x0) = CONST 
    0x12b5: v12b5 = ADD v12afarg1, v12afarg0
    0x12ba: v12ba = LT v12b5, v12afarg1
    0x12bb: v12bb = ISZERO v12ba
    0x12bc: v12bc = ISZERO v12bb
    0x12bd: v12bd = ISZERO v12bc
    0x12be: v12be(0x12c3) = CONST 
    0x12c1: JUMPI v12be(0x12c3), v12bd

    Begin block 0x12c2
    prev=[0x12af], succ=[]
    =================================
    0x12c2: THROW 

    Begin block 0x12c3
    prev=[0x12af], succ=[]
    =================================
    0x12cc: RETURNPRIVATE v12afarg2, v12b5

}

function 0x12cd(v12cdarg0, v12cdarg1, v12cdarg2) private {
    Begin block 0x12cd
    prev=[], succ=[0x12da, 0x12db]
    =================================
    0x12ce: v12ce(0x0) = CONST 
    0x12d2: v12d2 = GT v12cdarg0, v12cdarg1
    0x12d3: v12d3 = ISZERO v12d2
    0x12d4: v12d4 = ISZERO v12d3
    0x12d5: v12d5 = ISZERO v12d4
    0x12d6: v12d6(0x12db) = CONST 
    0x12d9: JUMPI v12d6(0x12db), v12d5

    Begin block 0x12da
    prev=[0x12cd], succ=[]
    =================================
    0x12da: THROW 

    Begin block 0x12db
    prev=[0x12cd], succ=[]
    =================================
    0x12de: v12de = SUB v12cdarg1, v12cdarg0
    0x12e5: RETURNPRIVATE v12cdarg2, v12de

}

function withdraw()() public {
    Begin block 0x149
    prev=[], succ=[0x151, 0x155]
    =================================
    0x14a: v14a = CALLVALUE 
    0x14c: v14c = ISZERO v14a
    0x14d: v14d(0x155) = CONST 
    0x150: JUMPI v14d(0x155), v14c

    Begin block 0x151
    prev=[0x149], succ=[]
    =================================
    0x151: v151(0x0) = CONST 
    0x154: REVERT v151(0x0), v151(0x0)

    Begin block 0x155
    prev=[0x149], succ=[0x15e]
    =================================
    0x157: v157(0x15e) = CONST 
    0x15a: v15a(0x9be) = CONST 
    0x15d: v15d_0 = CALLPRIVATE v15a(0x9be), v157(0x15e)

    Begin block 0x15e
    prev=[0x155], succ=[]
    =================================
    0x15f: v15f(0x40) = CONST 
    0x161: v161 = MLOAD v15f(0x40)
    0x164: v164 = ISZERO v15d_0
    0x165: v165 = ISZERO v164
    0x166: v166 = ISZERO v165
    0x167: v167 = ISZERO v166
    0x169: MSTORE v161, v167
    0x16a: v16a(0x20) = CONST 
    0x16c: v16c = ADD v16a(0x20), v161
    0x170: v170(0x40) = CONST 
    0x172: v172 = MLOAD v170(0x40)
    0x175: v175 = SUB v16c, v172
    0x177: RETURN v172, v175

}

function checkRecentInvestment(address)() public {
    Begin block 0x178
    prev=[], succ=[0x180, 0x184]
    =================================
    0x179: v179 = CALLVALUE 
    0x17b: v17b = ISZERO v179
    0x17c: v17c(0x184) = CONST 
    0x17f: JUMPI v17c(0x184), v17b

    Begin block 0x180
    prev=[0x178], succ=[]
    =================================
    0x180: v180(0x0) = CONST 
    0x183: REVERT v180(0x0), v180(0x0)

    Begin block 0x184
    prev=[0x178], succ=[0xb9c]
    =================================
    0x186: v186(0x1b9) = CONST 
    0x189: v189(0x4) = CONST 
    0x18c: v18c = CALLDATASIZE 
    0x18d: v18d = SUB v18c, v189(0x4)
    0x18f: v18f = ADD v189(0x4), v18d
    0x193: v193 = CALLDATALOAD v189(0x4)
    0x194: v194(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a9: v1a9 = AND v194(0xffffffffffffffffffffffffffffffffffffffff), v193
    0x1ab: v1ab(0x20) = CONST 
    0x1ad: v1ad(0x24) = ADD v1ab(0x20), v189(0x4)
    0x1b5: v1b5(0xb9c) = CONST 
    0x1b8: JUMP v1b5(0xb9c)

    Begin block 0xb9c
    prev=[0x184], succ=[0x1b9]
    =================================
    0xb9d: vb9d(0x0) = CONST 
    0xb9f: vb9f(0x1) = CONST 
    0xba1: vba1(0x0) = CONST 
    0xba4: vba4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb9: vbb9 = AND vba4(0xffffffffffffffffffffffffffffffffffffffff), v1a9
    0xbba: vbba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcf: vbcf = AND vbba(0xffffffffffffffffffffffffffffffffffffffff), vbb9
    0xbd1: MSTORE vba1(0x0), vbcf
    0xbd2: vbd2(0x20) = CONST 
    0xbd4: vbd4(0x20) = ADD vbd2(0x20), vba1(0x0)
    0xbd7: MSTORE vbd4(0x20), vb9f(0x1)
    0xbd8: vbd8(0x20) = CONST 
    0xbda: vbda(0x40) = ADD vbd8(0x20), vbd4(0x20)
    0xbdb: vbdb(0x0) = CONST 
    0xbdd: vbdd = SHA3 vbdb(0x0), vbda(0x40)
    0xbde: vbde = SLOAD vbdd
    0xbe4: JUMP v186(0x1b9)

    Begin block 0x1b9
    prev=[0xb9c], succ=[]
    =================================
    0x1ba: v1ba(0x40) = CONST 
    0x1bc: v1bc = MLOAD v1ba(0x40)
    0x1c0: MSTORE v1bc, vbde
    0x1c1: v1c1(0x20) = CONST 
    0x1c3: v1c3 = ADD v1c1(0x20), v1bc
    0x1c7: v1c7(0x40) = CONST 
    0x1c9: v1c9 = MLOAD v1c7(0x40)
    0x1cc: v1cc = SUB v1c3, v1c9
    0x1ce: RETURN v1c9, v1cc

}

function minimum()() public {
    Begin block 0x1cf
    prev=[], succ=[0x1d7, 0x1db]
    =================================
    0x1d0: v1d0 = CALLVALUE 
    0x1d2: v1d2 = ISZERO v1d0
    0x1d3: v1d3(0x1db) = CONST 
    0x1d6: JUMPI v1d3(0x1db), v1d2

    Begin block 0x1d7
    prev=[0x1cf], succ=[]
    =================================
    0x1d7: v1d7(0x0) = CONST 
    0x1da: REVERT v1d7(0x0), v1d7(0x0)

    Begin block 0x1db
    prev=[0x1cf], succ=[0xbe5]
    =================================
    0x1dd: v1dd(0x1e4) = CONST 
    0x1e0: v1e0(0xbe5) = CONST 
    0x1e3: JUMP v1e0(0xbe5)

    Begin block 0xbe5
    prev=[0x1db], succ=[0x1e4]
    =================================
    0xbe6: vbe6(0x6) = CONST 
    0xbe8: vbe8 = SLOAD vbe6(0x6)
    0xbea: JUMP v1dd(0x1e4)

    Begin block 0x1e4
    prev=[0xbe5], succ=[]
    =================================
    0x1e5: v1e5(0x40) = CONST 
    0x1e7: v1e7 = MLOAD v1e5(0x40)
    0x1eb: MSTORE v1e7, vbe8
    0x1ec: v1ec(0x20) = CONST 
    0x1ee: v1ee = ADD v1ec(0x20), v1e7
    0x1f2: v1f2(0x40) = CONST 
    0x1f4: v1f4 = MLOAD v1f2(0x40)
    0x1f7: v1f7 = SUB v1ee, v1f4
    0x1f9: RETURN v1f4, v1f7

}

function stakingRequirement()() public {
    Begin block 0x1fa
    prev=[], succ=[0x202, 0x206]
    =================================
    0x1fb: v1fb = CALLVALUE 
    0x1fd: v1fd = ISZERO v1fb
    0x1fe: v1fe(0x206) = CONST 
    0x201: JUMPI v1fe(0x206), v1fd

    Begin block 0x202
    prev=[0x1fa], succ=[]
    =================================
    0x202: v202(0x0) = CONST 
    0x205: REVERT v202(0x0), v202(0x0)

    Begin block 0x206
    prev=[0x1fa], succ=[0xbeb]
    =================================
    0x208: v208(0x20f) = CONST 
    0x20b: v20b(0xbeb) = CONST 
    0x20e: JUMP v20b(0xbeb)

    Begin block 0xbeb
    prev=[0x206], succ=[0x20f]
    =================================
    0xbec: vbec(0x7) = CONST 
    0xbee: vbee = SLOAD vbec(0x7)
    0xbf0: JUMP v208(0x20f)

    Begin block 0x20f
    prev=[0xbeb], succ=[]
    =================================
    0x210: v210(0x40) = CONST 
    0x212: v212 = MLOAD v210(0x40)
    0x216: MSTORE v212, vbee
    0x217: v217(0x20) = CONST 
    0x219: v219 = ADD v217(0x20), v212
    0x21d: v21d(0x40) = CONST 
    0x21f: v21f = MLOAD v21d(0x40)
    0x222: v222 = SUB v219, v21f
    0x224: RETURN v21f, v222

}

function transferOwnership(address,address)() public {
    Begin block 0x225
    prev=[], succ=[0x22d, 0x231]
    =================================
    0x226: v226 = CALLVALUE 
    0x228: v228 = ISZERO v226
    0x229: v229(0x231) = CONST 
    0x22c: JUMPI v229(0x231), v228

    Begin block 0x22d
    prev=[0x225], succ=[]
    =================================
    0x22d: v22d(0x0) = CONST 
    0x230: REVERT v22d(0x0), v22d(0x0)

    Begin block 0x231
    prev=[0x225], succ=[0xbf1]
    =================================
    0x233: v233(0x286) = CONST 
    0x236: v236(0x4) = CONST 
    0x239: v239 = CALLDATASIZE 
    0x23a: v23a = SUB v239, v236(0x4)
    0x23c: v23c = ADD v236(0x4), v23a
    0x240: v240 = CALLDATALOAD v236(0x4)
    0x241: v241(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x256: v256 = AND v241(0xffffffffffffffffffffffffffffffffffffffff), v240
    0x258: v258(0x20) = CONST 
    0x25a: v25a(0x24) = ADD v258(0x20), v236(0x4)
    0x260: v260 = CALLDATALOAD v25a(0x24)
    0x261: v261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x276: v276 = AND v261(0xffffffffffffffffffffffffffffffffffffffff), v260
    0x278: v278(0x20) = CONST 
    0x27a: v27a(0x44) = ADD v278(0x20), v25a(0x24)
    0x282: v282(0xbf1) = CONST 
    0x285: JUMP v282(0xbf1)

    Begin block 0xbf1
    prev=[0x231], succ=[0xc49, 0xc4d]
    =================================
    0xbf2: vbf2(0x9) = CONST 
    0xbf4: vbf4(0x0) = CONST 
    0xbf7: vbf7 = SLOAD vbf2(0x9)
    0xbf9: vbf9(0x100) = CONST 
    0xbfc: vbfc(0x1) = EXP vbf9(0x100), vbf4(0x0)
    0xbfe: vbfe = DIV vbf7, vbfc(0x1)
    0xbff: vbff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc14: vc14 = AND vbff(0xffffffffffffffffffffffffffffffffffffffff), vbfe
    0xc15: vc15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2a: vc2a = AND vc15(0xffffffffffffffffffffffffffffffffffffffff), vc14
    0xc2b: vc2b = CALLER 
    0xc2c: vc2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc41: vc41 = AND vc2c(0xffffffffffffffffffffffffffffffffffffffff), vc2b
    0xc42: vc42 = EQ vc41, vc2a
    0xc43: vc43 = ISZERO vc42
    0xc44: vc44 = ISZERO vc43
    0xc45: vc45(0xc4d) = CONST 
    0xc48: JUMPI vc45(0xc4d), vc44

    Begin block 0xc49
    prev=[0xbf1], succ=[]
    =================================
    0xc49: vc49(0x0) = CONST 
    0xc4c: REVERT vc49(0x0), vc49(0x0)

    Begin block 0xc4d
    prev=[0xbf1], succ=[0xc85, 0xc89]
    =================================
    0xc4e: vc4e(0x0) = CONST 
    0xc50: vc50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc65: vc65(0x0) = AND vc50(0xffffffffffffffffffffffffffffffffffffffff), vc4e(0x0)
    0xc67: vc67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7c: vc7c = AND vc67(0xffffffffffffffffffffffffffffffffffffffff), v256
    0xc7d: vc7d = EQ vc7c, vc65(0x0)
    0xc7e: vc7e = ISZERO vc7d
    0xc7f: vc7f = ISZERO vc7e
    0xc80: vc80 = ISZERO vc7f
    0xc81: vc81(0xc89) = CONST 
    0xc84: JUMPI vc81(0xc89), vc80

    Begin block 0xc85
    prev=[0xc4d], succ=[]
    =================================
    0xc85: vc85(0x0) = CONST 
    0xc88: REVERT vc85(0x0), vc85(0x0)

    Begin block 0xc89
    prev=[0xc4d], succ=[0x286]
    =================================
    0xc8b: vc8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca0: vca0 = AND vc8b(0xffffffffffffffffffffffffffffffffffffffff), v256
    0xca1: vca1(0x9) = CONST 
    0xca3: vca3(0x0) = CONST 
    0xca6: vca6 = SLOAD vca1(0x9)
    0xca8: vca8(0x100) = CONST 
    0xcab: vcab(0x1) = EXP vca8(0x100), vca3(0x0)
    0xcad: vcad = DIV vca6, vcab(0x1)
    0xcae: vcae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc3: vcc3 = AND vcae(0xffffffffffffffffffffffffffffffffffffffff), vcad
    0xcc4: vcc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd9: vcd9 = AND vcc4(0xffffffffffffffffffffffffffffffffffffffff), vcc3
    0xcda: vcda(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xcfb: vcfb(0x40) = CONST 
    0xcfd: vcfd = MLOAD vcfb(0x40)
    0xcfe: vcfe(0x40) = CONST 
    0xd00: vd00 = MLOAD vcfe(0x40)
    0xd03: vd03 = SUB vcfd, vd00
    0xd05: LOG3 vd00, vd03, vcda(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vcd9, vca0
    0xd07: vd07(0x9) = CONST 
    0xd09: vd09(0x0) = CONST 
    0xd0b: vd0b(0x100) = CONST 
    0xd0e: vd0e(0x1) = EXP vd0b(0x100), vd09(0x0)
    0xd10: vd10 = SLOAD vd07(0x9)
    0xd12: vd12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd27: vd27(0xffffffffffffffffffffffffffffffffffffffff) = MUL vd12(0xffffffffffffffffffffffffffffffffffffffff), vd0e(0x1)
    0xd28: vd28(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd27(0xffffffffffffffffffffffffffffffffffffffff)
    0xd29: vd29 = AND vd28(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd10
    0xd2c: vd2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd41: vd41 = AND vd2c(0xffffffffffffffffffffffffffffffffffffffff), v256
    0xd42: vd42 = MUL vd41, vd0e(0x1)
    0xd43: vd43 = OR vd42, vd29
    0xd45: SSTORE vd07(0x9), vd43
    0xd48: vd48(0x8) = CONST 
    0xd4a: vd4a(0x0) = CONST 
    0xd4c: vd4c(0x100) = CONST 
    0xd4f: vd4f(0x1) = EXP vd4c(0x100), vd4a(0x0)
    0xd51: vd51 = SLOAD vd48(0x8)
    0xd53: vd53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd68: vd68(0xffffffffffffffffffffffffffffffffffffffff) = MUL vd53(0xffffffffffffffffffffffffffffffffffffffff), vd4f(0x1)
    0xd69: vd69(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd68(0xffffffffffffffffffffffffffffffffffffffff)
    0xd6a: vd6a = AND vd69(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd51
    0xd6d: vd6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd82: vd82 = AND vd6d(0xffffffffffffffffffffffffffffffffffffffff), v276
    0xd83: vd83 = MUL vd82, vd4f(0x1)
    0xd84: vd84 = OR vd83, vd6a
    0xd86: SSTORE vd48(0x8), vd84
    0xd8a: JUMP v233(0x286)

    Begin block 0x286
    prev=[0xc89], succ=[]
    =================================
    0x287: STOP 

}

function checkInvestments(address)() public {
    Begin block 0x288
    prev=[], succ=[0x290, 0x294]
    =================================
    0x289: v289 = CALLVALUE 
    0x28b: v28b = ISZERO v289
    0x28c: v28c(0x294) = CONST 
    0x28f: JUMPI v28c(0x294), v28b

    Begin block 0x290
    prev=[0x288], succ=[]
    =================================
    0x290: v290(0x0) = CONST 
    0x293: REVERT v290(0x0), v290(0x0)

    Begin block 0x294
    prev=[0x288], succ=[0xd8b]
    =================================
    0x296: v296(0x2c9) = CONST 
    0x299: v299(0x4) = CONST 
    0x29c: v29c = CALLDATASIZE 
    0x29d: v29d = SUB v29c, v299(0x4)
    0x29f: v29f = ADD v299(0x4), v29d
    0x2a3: v2a3 = CALLDATALOAD v299(0x4)
    0x2a4: v2a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b9: v2b9 = AND v2a4(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0x2bb: v2bb(0x20) = CONST 
    0x2bd: v2bd(0x24) = ADD v2bb(0x20), v299(0x4)
    0x2c5: v2c5(0xd8b) = CONST 
    0x2c8: JUMP v2c5(0xd8b)

    Begin block 0xd8b
    prev=[0x294], succ=[0x2c9]
    =================================
    0xd8c: vd8c(0x0) = CONST 
    0xd8f: vd8f(0x0) = CONST 
    0xd92: vd92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda7: vda7 = AND vd92(0xffffffffffffffffffffffffffffffffffffffff), v2b9
    0xda8: vda8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbd: vdbd = AND vda8(0xffffffffffffffffffffffffffffffffffffffff), vda7
    0xdbf: MSTORE vd8f(0x0), vdbd
    0xdc0: vdc0(0x20) = CONST 
    0xdc2: vdc2(0x20) = ADD vdc0(0x20), vd8f(0x0)
    0xdc5: MSTORE vdc2(0x20), vd8c(0x0)
    0xdc6: vdc6(0x20) = CONST 
    0xdc8: vdc8(0x40) = ADD vdc6(0x20), vdc2(0x20)
    0xdc9: vdc9(0x0) = CONST 
    0xdcb: vdcb = SHA3 vdc9(0x0), vdc8(0x40)
    0xdcc: vdcc = SLOAD vdcb
    0xdd2: JUMP v296(0x2c9)

    Begin block 0x2c9
    prev=[0xd8b], succ=[]
    =================================
    0x2ca: v2ca(0x40) = CONST 
    0x2cc: v2cc = MLOAD v2ca(0x40)
    0x2d0: MSTORE v2cc, vdcc
    0x2d1: v2d1(0x20) = CONST 
    0x2d3: v2d3 = ADD v2d1(0x20), v2cc
    0x2d7: v2d7(0x40) = CONST 
    0x2d9: v2d9 = MLOAD v2d7(0x40)
    0x2dc: v2dc = SUB v2d3, v2d9
    0x2de: RETURN v2d9, v2dc

}

function owner()() public {
    Begin block 0x2df
    prev=[], succ=[0x2e7, 0x2eb]
    =================================
    0x2e0: v2e0 = CALLVALUE 
    0x2e2: v2e2 = ISZERO v2e0
    0x2e3: v2e3(0x2eb) = CONST 
    0x2e6: JUMPI v2e3(0x2eb), v2e2

    Begin block 0x2e7
    prev=[0x2df], succ=[]
    =================================
    0x2e7: v2e7(0x0) = CONST 
    0x2ea: REVERT v2e7(0x0), v2e7(0x0)

    Begin block 0x2eb
    prev=[0x2df], succ=[0xdd3]
    =================================
    0x2ed: v2ed(0x2f4) = CONST 
    0x2f0: v2f0(0xdd3) = CONST 
    0x2f3: JUMP v2f0(0xdd3)

    Begin block 0xdd3
    prev=[0x2eb], succ=[0x2f4]
    =================================
    0xdd4: vdd4(0x9) = CONST 
    0xdd6: vdd6(0x0) = CONST 
    0xdd9: vdd9 = SLOAD vdd4(0x9)
    0xddb: vddb(0x100) = CONST 
    0xdde: vdde(0x1) = EXP vddb(0x100), vdd6(0x0)
    0xde0: vde0 = DIV vdd9, vdde(0x1)
    0xde1: vde1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf6: vdf6 = AND vde1(0xffffffffffffffffffffffffffffffffffffffff), vde0
    0xdf8: JUMP v2ed(0x2f4)

    Begin block 0x2f4
    prev=[0xdd3], succ=[]
    =================================
    0x2f5: v2f5(0x40) = CONST 
    0x2f7: v2f7 = MLOAD v2f5(0x40)
    0x2fa: v2fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30f: v30f = AND v2fa(0xffffffffffffffffffffffffffffffffffffffff), vdf6
    0x310: v310(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x325: v325 = AND v310(0xffffffffffffffffffffffffffffffffffffffff), v30f
    0x327: MSTORE v2f7, v325
    0x328: v328(0x20) = CONST 
    0x32a: v32a = ADD v328(0x20), v2f7
    0x32e: v32e(0x40) = CONST 
    0x330: v330 = MLOAD v32e(0x40)
    0x333: v333 = SUB v32a, v330
    0x335: RETURN v330, v333

}

function ownerWallet()() public {
    Begin block 0x336
    prev=[], succ=[0x33e, 0x342]
    =================================
    0x337: v337 = CALLVALUE 
    0x339: v339 = ISZERO v337
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x336], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x336], succ=[0xdf9]
    =================================
    0x344: v344(0x34b) = CONST 
    0x347: v347(0xdf9) = CONST 
    0x34a: JUMP v347(0xdf9)

    Begin block 0xdf9
    prev=[0x342], succ=[0x34b]
    =================================
    0xdfa: vdfa(0x8) = CONST 
    0xdfc: vdfc(0x0) = CONST 
    0xdff: vdff = SLOAD vdfa(0x8)
    0xe01: ve01(0x100) = CONST 
    0xe04: ve04(0x1) = EXP ve01(0x100), vdfc(0x0)
    0xe06: ve06 = DIV vdff, ve04(0x1)
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1c: ve1c = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), ve06
    0xe1e: JUMP v344(0x34b)

    Begin block 0x34b
    prev=[0xdf9], succ=[]
    =================================
    0x34c: v34c(0x40) = CONST 
    0x34e: v34e = MLOAD v34c(0x40)
    0x351: v351(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x366: v366 = AND v351(0xffffffffffffffffffffffffffffffffffffffff), ve1c
    0x367: v367(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37c: v37c = AND v367(0xffffffffffffffffffffffffffffffffffffffff), v366
    0x37e: MSTORE v34e, v37c
    0x37f: v37f(0x20) = CONST 
    0x381: v381 = ADD v37f(0x20), v34e
    0x385: v385(0x40) = CONST 
    0x387: v387 = MLOAD v385(0x40)
    0x38a: v38a = SUB v381, v387
    0x38c: RETURN v387, v38a

}

function bounty()() public {
    Begin block 0x38d
    prev=[], succ=[0x395, 0x399]
    =================================
    0x38e: v38e = CALLVALUE 
    0x390: v390 = ISZERO v38e
    0x391: v391(0x399) = CONST 
    0x394: JUMPI v391(0x399), v390

    Begin block 0x395
    prev=[0x38d], succ=[]
    =================================
    0x395: v395(0x0) = CONST 
    0x398: REVERT v395(0x0), v395(0x0)

    Begin block 0x399
    prev=[0x38d], succ=[0x3a2]
    =================================
    0x39b: v39b(0x3a2) = CONST 
    0x39e: v39e(0xe1f) = CONST 
    0x3a1: CALLPRIVATE v39e(0xe1f), v39b(0x3a2)

    Begin block 0x3a2
    prev=[0x399], succ=[]
    =================================
    0x3a3: STOP 

}

function checkWithdrawals(address)() public {
    Begin block 0x3a4
    prev=[], succ=[0x3ac, 0x3b0]
    =================================
    0x3a5: v3a5 = CALLVALUE 
    0x3a7: v3a7 = ISZERO v3a5
    0x3a8: v3a8(0x3b0) = CONST 
    0x3ab: JUMPI v3a8(0x3b0), v3a7

    Begin block 0x3ac
    prev=[0x3a4], succ=[]
    =================================
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

    Begin block 0x3b0
    prev=[0x3a4], succ=[0xf52]
    =================================
    0x3b2: v3b2(0x3e5) = CONST 
    0x3b5: v3b5(0x4) = CONST 
    0x3b8: v3b8 = CALLDATASIZE 
    0x3b9: v3b9 = SUB v3b8, v3b5(0x4)
    0x3bb: v3bb = ADD v3b5(0x4), v3b9
    0x3bf: v3bf = CALLDATALOAD v3b5(0x4)
    0x3c0: v3c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d5: v3d5 = AND v3c0(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9(0x24) = ADD v3d7(0x20), v3b5(0x4)
    0x3e1: v3e1(0xf52) = CONST 
    0x3e4: JUMP v3e1(0xf52)

    Begin block 0xf52
    prev=[0x3b0], succ=[0x3e5]
    =================================
    0xf53: vf53(0x0) = CONST 
    0xf55: vf55(0x3) = CONST 
    0xf57: vf57(0x0) = CONST 
    0xf5a: vf5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6f: vf6f = AND vf5a(0xffffffffffffffffffffffffffffffffffffffff), v3d5
    0xf70: vf70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf85: vf85 = AND vf70(0xffffffffffffffffffffffffffffffffffffffff), vf6f
    0xf87: MSTORE vf57(0x0), vf85
    0xf88: vf88(0x20) = CONST 
    0xf8a: vf8a(0x20) = ADD vf88(0x20), vf57(0x0)
    0xf8d: MSTORE vf8a(0x20), vf55(0x3)
    0xf8e: vf8e(0x20) = CONST 
    0xf90: vf90(0x40) = ADD vf8e(0x20), vf8a(0x20)
    0xf91: vf91(0x0) = CONST 
    0xf93: vf93 = SHA3 vf91(0x0), vf90(0x40)
    0xf94: vf94 = SLOAD vf93
    0xf9a: JUMP v3b2(0x3e5)

    Begin block 0x3e5
    prev=[0xf52], succ=[]
    =================================
    0x3e6: v3e6(0x40) = CONST 
    0x3e8: v3e8 = MLOAD v3e6(0x40)
    0x3ec: MSTORE v3e8, vf94
    0x3ed: v3ed(0x20) = CONST 
    0x3ef: v3ef = ADD v3ed(0x20), v3e8
    0x3f3: v3f3(0x40) = CONST 
    0x3f5: v3f5 = MLOAD v3f3(0x40)
    0x3f8: v3f8 = SUB v3ef, v3f5
    0x3fa: RETURN v3f5, v3f8

}

function checkBalance()() public {
    Begin block 0x3fb
    prev=[], succ=[0x403, 0x407]
    =================================
    0x3fc: v3fc = CALLVALUE 
    0x3fe: v3fe = ISZERO v3fc
    0x3ff: v3ff(0x407) = CONST 
    0x402: JUMPI v3ff(0x407), v3fe

    Begin block 0x403
    prev=[0x3fb], succ=[]
    =================================
    0x403: v403(0x0) = CONST 
    0x406: REVERT v403(0x0), v403(0x0)

    Begin block 0x407
    prev=[0x3fb], succ=[0x410]
    =================================
    0x409: v409(0x410) = CONST 
    0x40c: v40c(0xf9b) = CONST 
    0x40f: v40f_0 = CALLPRIVATE v40c(0xf9b), v409(0x410)

    Begin block 0x410
    prev=[0x407], succ=[]
    =================================
    0x411: v411(0x40) = CONST 
    0x413: v413 = MLOAD v411(0x40)
    0x417: MSTORE v413, v40f_0
    0x418: v418(0x20) = CONST 
    0x41a: v41a = ADD v418(0x20), v413
    0x41e: v41e(0x40) = CONST 
    0x420: v420 = MLOAD v41e(0x40)
    0x423: v423 = SUB v41a, v420
    0x425: RETURN v420, v423

}

function step()() public {
    Begin block 0x426
    prev=[], succ=[0x42e, 0x432]
    =================================
    0x427: v427 = CALLVALUE 
    0x429: v429 = ISZERO v427
    0x42a: v42a(0x432) = CONST 
    0x42d: JUMPI v42a(0x432), v429

    Begin block 0x42e
    prev=[0x426], succ=[]
    =================================
    0x42e: v42e(0x0) = CONST 
    0x431: REVERT v42e(0x0), v42e(0x0)

    Begin block 0x432
    prev=[0x426], succ=[0xfab]
    =================================
    0x434: v434(0x43b) = CONST 
    0x437: v437(0xfab) = CONST 
    0x43a: JUMP v437(0xfab)

    Begin block 0xfab
    prev=[0x432], succ=[0x43b]
    =================================
    0xfac: vfac(0x5) = CONST 
    0xfae: vfae = SLOAD vfac(0x5)
    0xfb0: JUMP v434(0x43b)

    Begin block 0x43b
    prev=[0xfab], succ=[]
    =================================
    0x43c: v43c(0x40) = CONST 
    0x43e: v43e = MLOAD v43c(0x40)
    0x442: MSTORE v43e, vfae
    0x443: v443(0x20) = CONST 
    0x445: v445 = ADD v443(0x20), v43e
    0x449: v449(0x40) = CONST 
    0x44b: v44b = MLOAD v449(0x40)
    0x44e: v44e = SUB v445, v44b
    0x450: RETURN v44b, v44e

}

function buy(address)() public {
    Begin block 0x451
    prev=[], succ=[0x485]
    =================================
    0x452: v452(0x485) = CONST 
    0x455: v455(0x4) = CONST 
    0x458: v458 = CALLDATASIZE 
    0x459: v459 = SUB v458, v455(0x4)
    0x45b: v45b = ADD v455(0x4), v459
    0x45f: v45f = CALLDATALOAD v455(0x4)
    0x460: v460(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x475: v475 = AND v460(0xffffffffffffffffffffffffffffffffffffffff), v45f
    0x477: v477(0x20) = CONST 
    0x479: v479(0x24) = ADD v477(0x20), v455(0x4)
    0x481: v481(0x535) = CONST 
    0x484: CALLPRIVATE v481(0x535), v475, v452(0x485)

    Begin block 0x485
    prev=[0x451], succ=[]
    =================================
    0x486: STOP 

}

function getMinutes(address)() public {
    Begin block 0x487
    prev=[], succ=[0x48f, 0x493]
    =================================
    0x488: v488 = CALLVALUE 
    0x48a: v48a = ISZERO v488
    0x48b: v48b(0x493) = CONST 
    0x48e: JUMPI v48b(0x493), v48a

    Begin block 0x48f
    prev=[0x487], succ=[]
    =================================
    0x48f: v48f(0x0) = CONST 
    0x492: REVERT v48f(0x0), v48f(0x0)

    Begin block 0x493
    prev=[0x487], succ=[0x4c8]
    =================================
    0x495: v495(0x4c8) = CONST 
    0x498: v498(0x4) = CONST 
    0x49b: v49b = CALLDATASIZE 
    0x49c: v49c = SUB v49b, v498(0x4)
    0x49e: v49e = ADD v498(0x4), v49c
    0x4a2: v4a2 = CALLDATALOAD v498(0x4)
    0x4a3: v4a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b8: v4b8 = AND v4a3(0xffffffffffffffffffffffffffffffffffffffff), v4a2
    0x4ba: v4ba(0x20) = CONST 
    0x4bc: v4bc(0x24) = ADD v4ba(0x20), v498(0x4)
    0x4c4: v4c4(0xfb1) = CONST 
    0x4c7: v4c7_0 = CALLPRIVATE v4c4(0xfb1), v4b8, v495(0x4c8)

    Begin block 0x4c8
    prev=[0x493], succ=[]
    =================================
    0x4c9: v4c9(0x40) = CONST 
    0x4cb: v4cb = MLOAD v4c9(0x40)
    0x4cf: MSTORE v4cb, v4c7_0
    0x4d0: v4d0(0x20) = CONST 
    0x4d2: v4d2 = ADD v4d0(0x20), v4cb
    0x4d6: v4d6(0x40) = CONST 
    0x4d8: v4d8 = MLOAD v4d6(0x40)
    0x4db: v4db = SUB v4d2, v4d8
    0x4dd: RETURN v4d8, v4db

}

function getBalance(address)() public {
    Begin block 0x4de
    prev=[], succ=[0x4e6, 0x4ea]
    =================================
    0x4df: v4df = CALLVALUE 
    0x4e1: v4e1 = ISZERO v4df
    0x4e2: v4e2(0x4ea) = CONST 
    0x4e5: JUMPI v4e2(0x4ea), v4e1

    Begin block 0x4e6
    prev=[0x4de], succ=[]
    =================================
    0x4e6: v4e6(0x0) = CONST 
    0x4e9: REVERT v4e6(0x0), v4e6(0x0)

    Begin block 0x4ea
    prev=[0x4de], succ=[0x51f]
    =================================
    0x4ec: v4ec(0x51f) = CONST 
    0x4ef: v4ef(0x4) = CONST 
    0x4f2: v4f2 = CALLDATASIZE 
    0x4f3: v4f3 = SUB v4f2, v4ef(0x4)
    0x4f5: v4f5 = ADD v4ef(0x4), v4f3
    0x4f9: v4f9 = CALLDATALOAD v4ef(0x4)
    0x4fa: v4fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50f: v50f = AND v4fa(0xffffffffffffffffffffffffffffffffffffffff), v4f9
    0x511: v511(0x20) = CONST 
    0x513: v513(0x24) = ADD v511(0x20), v4ef(0x4)
    0x51b: v51b(0x1024) = CONST 
    0x51e: v51e_0 = CALLPRIVATE v51b(0x1024), v50f, v4ec(0x51f)

    Begin block 0x51f
    prev=[0x4ea], succ=[]
    =================================
    0x520: v520(0x40) = CONST 
    0x522: v522 = MLOAD v520(0x40)
    0x526: MSTORE v522, v51e_0
    0x527: v527(0x20) = CONST 
    0x529: v529 = ADD v527(0x20), v522
    0x52d: v52d(0x40) = CONST 
    0x52f: v52f = MLOAD v52d(0x40)
    0x532: v532 = SUB v529, v52f
    0x534: RETURN v52f, v532

}

function 0x535(v535arg0, v535arg1) private {
    Begin block 0x535
    prev=[], succ=[0x544, 0x548]
    =================================
    0x536: v536(0x0) = CONST 
    0x538: v538(0x6) = CONST 
    0x53a: v53a = SLOAD v538(0x6)
    0x53b: v53b = CALLVALUE 
    0x53c: v53c = LT v53b, v53a
    0x53d: v53d = ISZERO v53c
    0x53e: v53e = ISZERO v53d
    0x53f: v53f = ISZERO v53e
    0x540: v540(0x548) = CONST 
    0x543: JUMPI v540(0x548), v53f

    Begin block 0x544
    prev=[0x535], succ=[]
    =================================
    0x544: v544(0x0) = CONST 
    0x547: REVERT v544(0x0), v544(0x0)

    Begin block 0x548
    prev=[0x535], succ=[0x583, 0x5b4]
    =================================
    0x549: v549 = CALLER 
    0x54c: v54c(0x0) = CONST 
    0x54e: v54e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x563: v563(0x0) = AND v54e(0xffffffffffffffffffffffffffffffffffffffff), v54c(0x0)
    0x565: v565(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x57a: v57a = AND v565(0xffffffffffffffffffffffffffffffffffffffff), v535arg0
    0x57b: v57b = EQ v57a, v563(0x0)
    0x57c: v57c = ISZERO v57b
    0x57e: v57e = ISZERO v57c
    0x57f: v57f(0x5b4) = CONST 
    0x582: JUMPI v57f(0x5b4), v57e

    Begin block 0x583
    prev=[0x548], succ=[0x5b4]
    =================================
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59a: v59a = AND v585(0xffffffffffffffffffffffffffffffffffffffff), v549
    0x59c: v59c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b1: v5b1 = AND v59c(0xffffffffffffffffffffffffffffffffffffffff), v535arg0
    0x5b2: v5b2 = EQ v5b1, v59a
    0x5b3: v5b3 = ISZERO v5b2
    0x2628: v2628(0x5b4) = CONST 
    0x2648: JUMP v2628(0x5b4)

    Begin block 0x5b4
    prev=[0x548, 0x583], succ=[0x5bb, 0x600]
    =================================
    0x5b4_0x0: v5b4_0 = PHI v57c, v5b3
    0x5b6: v5b6 = ISZERO v5b4_0
    0x5b7: v5b7(0x600) = CONST 
    0x5ba: JUMPI v5b7(0x600), v5b6

    Begin block 0x5bb
    prev=[0x5b4], succ=[0x600]
    =================================
    0x5bc: v5bc(0x7) = CONST 
    0x5be: v5be = SLOAD v5bc(0x7)
    0x5bf: v5bf(0x0) = CONST 
    0x5c3: v5c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d8: v5d8 = AND v5c3(0xffffffffffffffffffffffffffffffffffffffff), v535arg0
    0x5d9: v5d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ee: v5ee = AND v5d9(0xffffffffffffffffffffffffffffffffffffffff), v5d8
    0x5f0: MSTORE v5bf(0x0), v5ee
    0x5f1: v5f1(0x20) = CONST 
    0x5f3: v5f3(0x20) = ADD v5f1(0x20), v5bf(0x0)
    0x5f6: MSTORE v5f3(0x20), v5bf(0x0)
    0x5f7: v5f7(0x20) = CONST 
    0x5f9: v5f9(0x40) = ADD v5f7(0x20), v5f3(0x20)
    0x5fa: v5fa(0x0) = CONST 
    0x5fc: v5fc = SHA3 v5fa(0x0), v5f9(0x40)
    0x5fd: v5fd = SLOAD v5fc
    0x5fe: v5fe = LT v5fd, v5be
    0x5ff: v5ff = ISZERO v5fe
    0x3028: v3028(0x600) = CONST 
    0x3048: JUMP v3028(0x600)

    Begin block 0x600
    prev=[0x5b4, 0x5bb], succ=[0x606, 0x6c1]
    =================================
    0x600_0x0: v600_0 = PHI v57c, v5b3, v5ff
    0x601: v601 = ISZERO v600_0
    0x602: v602(0x6c1) = CONST 
    0x605: JUMPI v602(0x6c1), v601

    Begin block 0x606
    prev=[0x600], succ=[0x621]
    =================================
    0x606: v606(0x67d) = CONST 
    0x609: v609(0x62f) = CONST 
    0x60c: v60c(0x64) = CONST 
    0x60e: v60e(0x621) = CONST 
    0x611: v611(0x5) = CONST 
    0x613: v613 = CALLVALUE 
    0x614: v614(0x1259) = CONST 
    0x61a: v61a(0xffffffff) = CONST 
    0x61f: v61f(0x1259) = AND v61a(0xffffffff), v614(0x1259)
    0x620: v620_0 = CALLPRIVATE v61f(0x1259), v611(0x5), v613, v60e(0x621)

    Begin block 0x621
    prev=[0x606], succ=[0x62f]
    =================================
    0x622: v622(0x1294) = CONST 
    0x628: v628(0xffffffff) = CONST 
    0x62d: v62d(0x1294) = AND v628(0xffffffff), v622(0x1294)
    0x62e: v62e_0 = CALLPRIVATE v62d(0x1294), v60c(0x64), v620_0, v609(0x62f)

    Begin block 0x62f
    prev=[0x621], succ=[0x67d]
    =================================
    0x630: v630(0x4) = CONST 
    0x632: v632(0x0) = CONST 
    0x635: v635(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64a: v64a = AND v635(0xffffffffffffffffffffffffffffffffffffffff), v535arg0
    0x64b: v64b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x660: v660 = AND v64b(0xffffffffffffffffffffffffffffffffffffffff), v64a
    0x662: MSTORE v632(0x0), v660
    0x663: v663(0x20) = CONST 
    0x665: v665(0x20) = ADD v663(0x20), v632(0x0)
    0x668: MSTORE v665(0x20), v630(0x4)
    0x669: v669(0x20) = CONST 
    0x66b: v66b(0x40) = ADD v669(0x20), v665(0x20)
    0x66c: v66c(0x0) = CONST 
    0x66e: v66e = SHA3 v66c(0x0), v66b(0x40)
    0x66f: v66f = SLOAD v66e
    0x670: v670(0x12af) = CONST 
    0x676: v676(0xffffffff) = CONST 
    0x67b: v67b(0x12af) = AND v676(0xffffffff), v670(0x12af)
    0x67c: v67c_0 = CALLPRIVATE v67b(0x12af), v62e_0, v66f, v606(0x67d)

    Begin block 0x67d
    prev=[0x62f], succ=[0x6c1]
    =================================
    0x67e: v67e(0x4) = CONST 
    0x680: v680(0x0) = CONST 
    0x683: v683(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x698: v698 = AND v683(0xffffffffffffffffffffffffffffffffffffffff), v535arg0
    0x699: v699(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ae: v6ae = AND v699(0xffffffffffffffffffffffffffffffffffffffff), v698
    0x6b0: MSTORE v680(0x0), v6ae
    0x6b1: v6b1(0x20) = CONST 
    0x6b3: v6b3(0x20) = ADD v6b1(0x20), v680(0x0)
    0x6b6: MSTORE v6b3(0x20), v67e(0x4)
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9(0x40) = ADD v6b7(0x20), v6b3(0x20)
    0x6ba: v6ba(0x0) = CONST 
    0x6bc: v6bc = SHA3 v6ba(0x0), v6b9(0x40)
    0x6bf: SSTORE v6bc, v67c_0
    0x3a28: v3a28(0x6c1) = CONST 
    0x3a48: JUMP v3a28(0x6c1)

    Begin block 0x6c1
    prev=[0x600, 0x67d], succ=[0x709, 0x75c]
    =================================
    0x6c2: v6c2(0x0) = CONST 
    0x6c5: v6c5(0x0) = CONST 
    0x6c7: v6c7 = CALLER 
    0x6c8: v6c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6dd: v6dd = AND v6c8(0xffffffffffffffffffffffffffffffffffffffff), v6c7
    0x6de: v6de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6f3: v6f3 = AND v6de(0xffffffffffffffffffffffffffffffffffffffff), v6dd
    0x6f5: MSTORE v6c5(0x0), v6f3
    0x6f6: v6f6(0x20) = CONST 
    0x6f8: v6f8(0x20) = ADD v6f6(0x20), v6c5(0x0)
    0x6fb: MSTORE v6f8(0x20), v6c2(0x0)
    0x6fc: v6fc(0x20) = CONST 
    0x6fe: v6fe(0x40) = ADD v6fc(0x20), v6f8(0x20)
    0x6ff: v6ff(0x0) = CONST 
    0x701: v701 = SHA3 v6ff(0x0), v6fe(0x40)
    0x702: v702 = SLOAD v701
    0x703: v703 = GT v702, v6c2(0x0)
    0x704: v704 = ISZERO v703
    0x705: v705(0x75c) = CONST 
    0x708: JUMPI v705(0x75c), v704

    Begin block 0x709
    prev=[0x6c1], succ=[0x710]
    =================================
    0x709: v709(0x710) = CONST 
    0x70c: v70c(0x9be) = CONST 
    0x70f: v70f_0 = CALLPRIVATE v70c(0x9be), v709(0x710)

    Begin block 0x710
    prev=[0x709], succ=[0x716, 0x75b]
    =================================
    0x711: v711 = ISZERO v70f_0
    0x712: v712(0x75b) = CONST 
    0x715: JUMPI v712(0x75b), v711

    Begin block 0x716
    prev=[0x710], succ=[0x75b]
    =================================
    0x716: v716(0x0) = CONST 
    0x718: v718(0x3) = CONST 
    0x71a: v71a(0x0) = CONST 
    0x71c: v71c = CALLER 
    0x71d: v71d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x732: v732 = AND v71d(0xffffffffffffffffffffffffffffffffffffffff), v71c
    0x733: v733(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x748: v748 = AND v733(0xffffffffffffffffffffffffffffffffffffffff), v732
    0x74a: MSTORE v71a(0x0), v748
    0x74b: v74b(0x20) = CONST 
    0x74d: v74d(0x20) = ADD v74b(0x20), v71a(0x0)
    0x750: MSTORE v74d(0x20), v718(0x3)
    0x751: v751(0x20) = CONST 
    0x753: v753(0x40) = ADD v751(0x20), v74d(0x20)
    0x754: v754(0x0) = CONST 
    0x756: v756 = SHA3 v754(0x0), v753(0x40)
    0x759: SSTORE v756, v716(0x0)
    0x4428: v4428(0x75b) = CONST 
    0x4448: JUMP v4428(0x75b)

    Begin block 0x75b
    prev=[0x710, 0x716], succ=[0x75c]
    =================================
    0x4e28: v4e28(0x75c) = CONST 
    0x4e48: JUMP v4e28(0x75c)

    Begin block 0x75c
    prev=[0x6c1, 0x75b], succ=[0x7ad]
    =================================
    0x75d: v75d(0x7ad) = CONST 
    0x760: v760 = CALLVALUE 
    0x761: v761(0x0) = CONST 
    0x764: v764 = CALLER 
    0x765: v765(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77a: v77a = AND v765(0xffffffffffffffffffffffffffffffffffffffff), v764
    0x77b: v77b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x790: v790 = AND v77b(0xffffffffffffffffffffffffffffffffffffffff), v77a
    0x792: MSTORE v761(0x0), v790
    0x793: v793(0x20) = CONST 
    0x795: v795(0x20) = ADD v793(0x20), v761(0x0)
    0x798: MSTORE v795(0x20), v761(0x0)
    0x799: v799(0x20) = CONST 
    0x79b: v79b(0x40) = ADD v799(0x20), v795(0x20)
    0x79c: v79c(0x0) = CONST 
    0x79e: v79e = SHA3 v79c(0x0), v79b(0x40)
    0x79f: v79f = SLOAD v79e
    0x7a0: v7a0(0x12af) = CONST 
    0x7a6: v7a6(0xffffffff) = CONST 
    0x7ab: v7ab(0x12af) = AND v7a6(0xffffffff), v7a0(0x12af)
    0x7ac: v7ac_0 = CALLPRIVATE v7ab(0x12af), v760, v79f, v75d(0x7ad)

    Begin block 0x7ad
    prev=[0x75c], succ=[0x8cc]
    =================================
    0x7ae: v7ae(0x0) = CONST 
    0x7b1: v7b1 = CALLER 
    0x7b2: v7b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c7: v7c7 = AND v7b2(0xffffffffffffffffffffffffffffffffffffffff), v7b1
    0x7c8: v7c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7dd: v7dd = AND v7c8(0xffffffffffffffffffffffffffffffffffffffff), v7c7
    0x7df: MSTORE v7ae(0x0), v7dd
    0x7e0: v7e0(0x20) = CONST 
    0x7e2: v7e2(0x20) = ADD v7e0(0x20), v7ae(0x0)
    0x7e5: MSTORE v7e2(0x20), v7ae(0x0)
    0x7e6: v7e6(0x20) = CONST 
    0x7e8: v7e8(0x40) = ADD v7e6(0x20), v7e2(0x20)
    0x7e9: v7e9(0x0) = CONST 
    0x7eb: v7eb = SHA3 v7e9(0x0), v7e8(0x40)
    0x7ee: SSTORE v7eb, v7ac_0
    0x7f0: v7f0 = CALLVALUE 
    0x7f1: v7f1(0x1) = CONST 
    0x7f3: v7f3(0x0) = CONST 
    0x7f5: v7f5 = CALLER 
    0x7f6: v7f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80b: v80b = AND v7f6(0xffffffffffffffffffffffffffffffffffffffff), v7f5
    0x80c: v80c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x821: v821 = AND v80c(0xffffffffffffffffffffffffffffffffffffffff), v80b
    0x823: MSTORE v7f3(0x0), v821
    0x824: v824(0x20) = CONST 
    0x826: v826(0x20) = ADD v824(0x20), v7f3(0x0)
    0x829: MSTORE v826(0x20), v7f1(0x1)
    0x82a: v82a(0x20) = CONST 
    0x82c: v82c(0x40) = ADD v82a(0x20), v826(0x20)
    0x82d: v82d(0x0) = CONST 
    0x82f: v82f = SHA3 v82d(0x0), v82c(0x40)
    0x832: SSTORE v82f, v7f0
    0x834: v834 = TIMESTAMP 
    0x835: v835(0x2) = CONST 
    0x837: v837(0x0) = CONST 
    0x839: v839 = CALLER 
    0x83a: v83a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84f: v84f = AND v83a(0xffffffffffffffffffffffffffffffffffffffff), v839
    0x850: v850(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x865: v865 = AND v850(0xffffffffffffffffffffffffffffffffffffffff), v84f
    0x867: MSTORE v837(0x0), v865
    0x868: v868(0x20) = CONST 
    0x86a: v86a(0x20) = ADD v868(0x20), v837(0x0)
    0x86d: MSTORE v86a(0x20), v835(0x2)
    0x86e: v86e(0x20) = CONST 
    0x870: v870(0x40) = ADD v86e(0x20), v86a(0x20)
    0x871: v871(0x0) = CONST 
    0x873: v873 = SHA3 v871(0x0), v870(0x40)
    0x876: SSTORE v873, v834
    0x878: v878(0x8) = CONST 
    0x87a: v87a(0x0) = CONST 
    0x87d: v87d = SLOAD v878(0x8)
    0x87f: v87f(0x100) = CONST 
    0x882: v882(0x1) = EXP v87f(0x100), v87a(0x0)
    0x884: v884 = DIV v87d, v882(0x1)
    0x885: v885(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89a: v89a = AND v885(0xffffffffffffffffffffffffffffffffffffffff), v884
    0x89b: v89b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b0: v8b0 = AND v89b(0xffffffffffffffffffffffffffffffffffffffff), v89a
    0x8b1: v8b1(0x8fc) = CONST 
    0x8b4: v8b4(0x8da) = CONST 
    0x8b7: v8b7(0x64) = CONST 
    0x8b9: v8b9(0x8cc) = CONST 
    0x8bc: v8bc(0x5) = CONST 
    0x8be: v8be = CALLVALUE 
    0x8bf: v8bf(0x1259) = CONST 
    0x8c5: v8c5(0xffffffff) = CONST 
    0x8ca: v8ca(0x1259) = AND v8c5(0xffffffff), v8bf(0x1259)
    0x8cb: v8cb_0 = CALLPRIVATE v8ca(0x1259), v8bc(0x5), v8be, v8b9(0x8cc)

    Begin block 0x8cc
    prev=[0x7ad], succ=[0x8da]
    =================================
    0x8cd: v8cd(0x1294) = CONST 
    0x8d3: v8d3(0xffffffff) = CONST 
    0x8d8: v8d8(0x1294) = AND v8d3(0xffffffff), v8cd(0x1294)
    0x8d9: v8d9_0 = CALLPRIVATE v8d8(0x1294), v8b7(0x64), v8cb_0, v8b4(0x8da)

    Begin block 0x8da
    prev=[0x8cc], succ=[0x8fc, 0x905]
    =================================
    0x8dd: v8dd = ISZERO v8d9_0
    0x8de: v8de = MUL v8dd, v8b1(0x8fc)
    0x8e0: v8e0(0x40) = CONST 
    0x8e2: v8e2 = MLOAD v8e0(0x40)
    0x8e3: v8e3(0x0) = CONST 
    0x8e5: v8e5(0x40) = CONST 
    0x8e7: v8e7 = MLOAD v8e5(0x40)
    0x8ea: v8ea = SUB v8e2, v8e7
    0x8ef: v8ef = CALL v8de, v8b0, v8d9_0, v8e7, v8ea, v8e7, v8e3(0x0)
    0x8f5: v8f5 = ISZERO v8ef
    0x8f7: v8f7 = ISZERO v8f5
    0x8f8: v8f8(0x905) = CONST 
    0x8fb: JUMPI v8f8(0x905), v8f7

    Begin block 0x8fc
    prev=[0x8da], succ=[]
    =================================
    0x8fc: v8fc = RETURNDATASIZE 
    0x8fd: v8fd(0x0) = CONST 
    0x900: RETURNDATACOPY v8fd(0x0), v8fd(0x0), v8fc
    0x901: v901 = RETURNDATASIZE 
    0x902: v902(0x0) = CONST 
    0x904: REVERT v902(0x0), v901

    Begin block 0x905
    prev=[0x8da], succ=[]
    =================================
    0x907: v907(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x928: v928 = CALLER 
    0x929: v929 = CALLVALUE 
    0x92a: v92a(0x40) = CONST 
    0x92c: v92c = MLOAD v92a(0x40)
    0x92f: v92f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x944: v944 = AND v92f(0xffffffffffffffffffffffffffffffffffffffff), v928
    0x945: v945(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95a: v95a = AND v945(0xffffffffffffffffffffffffffffffffffffffff), v944
    0x95c: MSTORE v92c, v95a
    0x95d: v95d(0x20) = CONST 
    0x95f: v95f = ADD v95d(0x20), v92c
    0x962: MSTORE v95f, v929
    0x963: v963(0x20) = CONST 
    0x965: v965 = ADD v963(0x20), v95f
    0x96a: v96a(0x40) = CONST 
    0x96c: v96c = MLOAD v96a(0x40)
    0x96f: v96f = SUB v965, v96c
    0x971: LOG1 v96c, v96f, v907(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x974: RETURNPRIVATE v535arg1

}

function 0x975(v975arg0, v975arg1) private {
    Begin block 0x975
    prev=[], succ=[]
    =================================
    0x976: v976(0x0) = CONST 
    0x978: v978(0x4) = CONST 
    0x97a: v97a(0x0) = CONST 
    0x97d: v97d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x992: v992 = AND v97d(0xffffffffffffffffffffffffffffffffffffffff), v975arg0
    0x993: v993(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a8: v9a8 = AND v993(0xffffffffffffffffffffffffffffffffffffffff), v992
    0x9aa: MSTORE v97a(0x0), v9a8
    0x9ab: v9ab(0x20) = CONST 
    0x9ad: v9ad(0x20) = ADD v9ab(0x20), v97a(0x0)
    0x9b0: MSTORE v9ad(0x20), v978(0x4)
    0x9b1: v9b1(0x20) = CONST 
    0x9b3: v9b3(0x40) = ADD v9b1(0x20), v9ad(0x20)
    0x9b4: v9b4(0x0) = CONST 
    0x9b6: v9b6 = SHA3 v9b4(0x0), v9b3(0x40)
    0x9b7: v9b7 = SLOAD v9b6
    0x9bd: RETURNPRIVATE v975arg1, v9b7

}

function 0x9be(v9bearg0) private {
    Begin block 0x9be
    prev=[], succ=[0xa0b, 0xa0f]
    =================================
    0x9bf: v9bf(0x0) = CONST 
    0x9c2: v9c2(0x0) = CONST 
    0x9c4: v9c4(0x2) = CONST 
    0x9c6: v9c6(0x0) = CONST 
    0x9c8: v9c8 = CALLER 
    0x9c9: v9c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9de: v9de = AND v9c9(0xffffffffffffffffffffffffffffffffffffffff), v9c8
    0x9df: v9df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f4: v9f4 = AND v9df(0xffffffffffffffffffffffffffffffffffffffff), v9de
    0x9f6: MSTORE v9c6(0x0), v9f4
    0x9f7: v9f7(0x20) = CONST 
    0x9f9: v9f9(0x20) = ADD v9f7(0x20), v9c6(0x0)
    0x9fc: MSTORE v9f9(0x20), v9c4(0x2)
    0x9fd: v9fd(0x20) = CONST 
    0x9ff: v9ff(0x40) = ADD v9fd(0x20), v9f9(0x20)
    0xa00: va00(0x0) = CONST 
    0xa02: va02 = SHA3 va00(0x0), v9ff(0x40)
    0xa03: va03 = SLOAD va02
    0xa04: va04 = GT va03, v9c2(0x0)
    0xa05: va05 = ISZERO va04
    0xa06: va06 = ISZERO va05
    0xa07: va07(0xa0f) = CONST 
    0xa0a: JUMPI va07(0xa0f), va06

    Begin block 0xa0b
    prev=[0x9be], succ=[]
    =================================
    0xa0b: va0b(0x0) = CONST 
    0xa0e: REVERT va0b(0x0), va0b(0x0)

    Begin block 0xa0f
    prev=[0x9be], succ=[0xa18]
    =================================
    0xa10: va10(0xa18) = CONST 
    0xa13: va13 = CALLER 
    0xa14: va14(0x1024) = CONST 
    0xa17: va17_0 = CALLPRIVATE va14(0x1024), va13, va10(0xa18)

    Begin block 0xa18
    prev=[0xa0f], succ=[0xa3a, 0xb93]
    =================================
    0xa1c: va1c = ADDRESS 
    0xa1d: va1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa32: va32 = AND va1d(0xffffffffffffffffffffffffffffffffffffffff), va1c
    0xa33: va33 = BALANCE va32
    0xa34: va34 = GT va33, va17_0
    0xa35: va35 = ISZERO va34
    0xa36: va36(0xb93) = CONST 
    0xa39: JUMPI va36(0xb93), va35

    Begin block 0xa3a
    prev=[0xa18], succ=[0xa43, 0x114b0]
    =================================
    0xa3a: va3a(0x0) = CONST 
    0xa3d: va3d = GT va17_0, va3a(0x0)
    0xa3e: va3e = ISZERO va3d
    0xa3f: va3f(0x114b0) = CONST 
    0xa42: JUMPI va3f(0x114b0), va3e

    Begin block 0xa43
    prev=[0xa3a], succ=[0xa94]
    =================================
    0xa43: va43(0xa94) = CONST 
    0xa47: va47(0x3) = CONST 
    0xa49: va49(0x0) = CONST 
    0xa4b: va4b = CALLER 
    0xa4c: va4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa61: va61 = AND va4c(0xffffffffffffffffffffffffffffffffffffffff), va4b
    0xa62: va62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa77: va77 = AND va62(0xffffffffffffffffffffffffffffffffffffffff), va61
    0xa79: MSTORE va49(0x0), va77
    0xa7a: va7a(0x20) = CONST 
    0xa7c: va7c(0x20) = ADD va7a(0x20), va49(0x0)
    0xa7f: MSTORE va7c(0x20), va47(0x3)
    0xa80: va80(0x20) = CONST 
    0xa82: va82(0x40) = ADD va80(0x20), va7c(0x20)
    0xa83: va83(0x0) = CONST 
    0xa85: va85 = SHA3 va83(0x0), va82(0x40)
    0xa86: va86 = SLOAD va85
    0xa87: va87(0x12af) = CONST 
    0xa8d: va8d(0xffffffff) = CONST 
    0xa92: va92(0x12af) = AND va8d(0xffffffff), va87(0x12af)
    0xa93: va93_0 = CALLPRIVATE va92(0x12af), va17_0, va86, va43(0xa94)

    Begin block 0xa94
    prev=[0xa43], succ=[0xb14, 0xb1d]
    =================================
    0xa95: va95(0x3) = CONST 
    0xa97: va97(0x0) = CONST 
    0xa99: va99 = CALLER 
    0xa9a: va9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaf: vaaf = AND va9a(0xffffffffffffffffffffffffffffffffffffffff), va99
    0xab0: vab0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac5: vac5 = AND vab0(0xffffffffffffffffffffffffffffffffffffffff), vaaf
    0xac7: MSTORE va97(0x0), vac5
    0xac8: vac8(0x20) = CONST 
    0xaca: vaca(0x20) = ADD vac8(0x20), va97(0x0)
    0xacd: MSTORE vaca(0x20), va95(0x3)
    0xace: vace(0x20) = CONST 
    0xad0: vad0(0x40) = ADD vace(0x20), vaca(0x20)
    0xad1: vad1(0x0) = CONST 
    0xad3: vad3 = SHA3 vad1(0x0), vad0(0x40)
    0xad6: SSTORE vad3, va93_0
    0xad8: vad8 = CALLER 
    0xad9: vad9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaee: vaee = AND vad9(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0xaef: vaef(0x8fc) = CONST 
    0xaf5: vaf5 = ISZERO va17_0
    0xaf6: vaf6 = MUL vaf5, vaef(0x8fc)
    0xaf8: vaf8(0x40) = CONST 
    0xafa: vafa = MLOAD vaf8(0x40)
    0xafb: vafb(0x0) = CONST 
    0xafd: vafd(0x40) = CONST 
    0xaff: vaff = MLOAD vafd(0x40)
    0xb02: vb02 = SUB vafa, vaff
    0xb07: vb07 = CALL vaf6, vaee, va17_0, vaff, vb02, vaff, vafb(0x0)
    0xb0d: vb0d = ISZERO vb07
    0xb0f: vb0f = ISZERO vb0d
    0xb10: vb10(0xb1d) = CONST 
    0xb13: JUMPI vb10(0xb1d), vb0f

    Begin block 0xb14
    prev=[0xa94], succ=[]
    =================================
    0xb14: vb14 = RETURNDATASIZE 
    0xb15: vb15(0x0) = CONST 
    0xb18: RETURNDATACOPY vb15(0x0), vb15(0x0), vb14
    0xb19: vb19 = RETURNDATASIZE 
    0xb1a: vb1a(0x0) = CONST 
    0xb1c: REVERT vb1a(0x0), vb19

    Begin block 0xb1d
    prev=[0xa94], succ=[0x17cb1]
    =================================
    0xb1f: vb1f(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0xb40: vb40 = CALLER 
    0xb42: vb42(0x40) = CONST 
    0xb44: vb44 = MLOAD vb42(0x40)
    0xb47: vb47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5c: vb5c = AND vb47(0xffffffffffffffffffffffffffffffffffffffff), vb40
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72 = AND vb5d(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb74: MSTORE vb44, vb72
    0xb75: vb75(0x20) = CONST 
    0xb77: vb77 = ADD vb75(0x20), vb44
    0xb7a: MSTORE vb77, va17_0
    0xb7b: vb7b(0x20) = CONST 
    0xb7d: vb7d = ADD vb7b(0x20), vb77
    0xb82: vb82(0x40) = CONST 
    0xb84: vb84 = MLOAD vb82(0x40)
    0xb87: vb87 = SUB vb7d, vb84
    0xb89: LOG1 vb84, vb87, vb1f(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x5828: v5828(0x17cb1) = CONST 
    0x5848: JUMP v5828(0x17cb1)

    Begin block 0x17cb1
    prev=[0xb1d], succ=[0x1e481]
    =================================
    0x17cb2: v17cb2(0x1) = CONST 
    0x17cb6: v17cb6(0x1e481) = CONST 
    0x17cb9: JUMP v17cb6(0x1e481)

    Begin block 0x1e481
    prev=[0x17cb1], succ=[]
    =================================
    0x1e484: RETURNPRIVATE v9bearg0, v17cb2(0x1)

    Begin block 0x114b0
    prev=[0xa3a], succ=[0x1e45e]
    =================================
    0x114b1: v114b1(0x1) = CONST 
    0x114b5: v114b5(0x1e45e) = CONST 
    0x114b8: JUMP v114b5(0x1e45e)

    Begin block 0x1e45e
    prev=[0x114b0], succ=[]
    =================================
    0x1e461: RETURNPRIVATE v9bearg0, v114b1(0x1)

    Begin block 0xb93
    prev=[0xa18], succ=[0x17cd9]
    =================================
    0xb94: vb94(0x0) = CONST 
    0x6228: v6228(0x17cd9) = CONST 
    0x6248: JUMP v6228(0x17cd9)

    Begin block 0x17cd9
    prev=[0xb93], succ=[]
    =================================
    0x17cdc: RETURNPRIVATE v9bearg0, vb94(0x0)

}

function 0xe1f(ve1farg0) private {
    Begin block 0xe1f
    prev=[], succ=[0xe2a]
    =================================
    0xe20: ve20(0x0) = CONST 
    0xe22: ve22(0xe2a) = CONST 
    0xe25: ve25 = CALLER 
    0xe26: ve26(0x975) = CONST 
    0xe29: ve29_0 = CALLPRIVATE ve26(0x975), ve25, ve22(0xe2a)

    Begin block 0xe2a
    prev=[0xe1f], succ=[0xe38, 0x114fb]
    =================================
    0xe2d: ve2d(0x6) = CONST 
    0xe2f: ve2f = SLOAD ve2d(0x6)
    0xe31: ve31 = LT ve29_0, ve2f
    0xe32: ve32 = ISZERO ve31
    0xe33: ve33 = ISZERO ve32
    0xe34: ve34(0x114fb) = CONST 
    0xe37: JUMPI ve34(0x114fb), ve33

    Begin block 0xe38
    prev=[0xe2a], succ=[0xe57, 0x1151d]
    =================================
    0xe39: ve39 = ADDRESS 
    0xe3a: ve3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4f: ve4f = AND ve3a(0xffffffffffffffffffffffffffffffffffffffff), ve39
    0xe50: ve50 = BALANCE ve4f
    0xe51: ve51 = GT ve50, ve29_0
    0xe52: ve52 = ISZERO ve51
    0xe53: ve53(0x1151d) = CONST 
    0xe56: JUMPI ve53(0x1151d), ve52

    Begin block 0xe57
    prev=[0xe38], succ=[0xed8, 0xee1]
    =================================
    0xe57: ve57(0x0) = CONST 
    0xe59: ve59(0x4) = CONST 
    0xe5b: ve5b(0x0) = CONST 
    0xe5d: ve5d = CALLER 
    0xe5e: ve5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe73: ve73 = AND ve5e(0xffffffffffffffffffffffffffffffffffffffff), ve5d
    0xe74: ve74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe89: ve89 = AND ve74(0xffffffffffffffffffffffffffffffffffffffff), ve73
    0xe8b: MSTORE ve5b(0x0), ve89
    0xe8c: ve8c(0x20) = CONST 
    0xe8e: ve8e(0x20) = ADD ve8c(0x20), ve5b(0x0)
    0xe91: MSTORE ve8e(0x20), ve59(0x4)
    0xe92: ve92(0x20) = CONST 
    0xe94: ve94(0x40) = ADD ve92(0x20), ve8e(0x20)
    0xe95: ve95(0x0) = CONST 
    0xe97: ve97 = SHA3 ve95(0x0), ve94(0x40)
    0xe9a: SSTORE ve97, ve57(0x0)
    0xe9c: ve9c = CALLER 
    0xe9d: ve9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb2: veb2 = AND ve9d(0xffffffffffffffffffffffffffffffffffffffff), ve9c
    0xeb3: veb3(0x8fc) = CONST 
    0xeb9: veb9 = ISZERO ve29_0
    0xeba: veba = MUL veb9, veb3(0x8fc)
    0xebc: vebc(0x40) = CONST 
    0xebe: vebe = MLOAD vebc(0x40)
    0xebf: vebf(0x0) = CONST 
    0xec1: vec1(0x40) = CONST 
    0xec3: vec3 = MLOAD vec1(0x40)
    0xec6: vec6 = SUB vebe, vec3
    0xecb: vecb = CALL veba, veb2, ve29_0, vec3, vec6, vec3, vebf(0x0)
    0xed1: ved1 = ISZERO vecb
    0xed3: ved3 = ISZERO ved1
    0xed4: ved4(0xee1) = CONST 
    0xed7: JUMPI ved4(0xee1), ved3

    Begin block 0xed8
    prev=[0xe57], succ=[]
    =================================
    0xed8: ved8 = RETURNDATASIZE 
    0xed9: ved9(0x0) = CONST 
    0xedc: RETURNDATACOPY ved9(0x0), ved9(0x0), ved8
    0xedd: vedd = RETURNDATASIZE 
    0xede: vede(0x0) = CONST 
    0xee0: REVERT vede(0x0), vedd

    Begin block 0xee1
    prev=[0xe57], succ=[0x17cfc]
    =================================
    0xee3: vee3(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8) = CONST 
    0xf04: vf04 = CALLER 
    0xf06: vf06(0x40) = CONST 
    0xf08: vf08 = MLOAD vf06(0x40)
    0xf0b: vf0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf20: vf20 = AND vf0b(0xffffffffffffffffffffffffffffffffffffffff), vf04
    0xf21: vf21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf36: vf36 = AND vf21(0xffffffffffffffffffffffffffffffffffffffff), vf20
    0xf38: MSTORE vf08, vf36
    0xf39: vf39(0x20) = CONST 
    0xf3b: vf3b = ADD vf39(0x20), vf08
    0xf3e: MSTORE vf3b, ve29_0
    0xf3f: vf3f(0x20) = CONST 
    0xf41: vf41 = ADD vf3f(0x20), vf3b
    0xf46: vf46(0x40) = CONST 
    0xf48: vf48 = MLOAD vf46(0x40)
    0xf4b: vf4b = SUB vf41, vf48
    0xf4d: LOG1 vf48, vf4b, vee3(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8)
    0x6c28: v6c28(0x17cfc) = CONST 
    0x6c48: JUMP v6c28(0x17cfc)

    Begin block 0x17cfc
    prev=[0xee1], succ=[0x1e4c6]
    =================================
    0x1e3d6: v1e3d6(0x1e4c6) = CONST 
    0x1e3f6: JUMP v1e3d6(0x1e4c6)

    Begin block 0x1e4c6
    prev=[0x17cfc], succ=[]
    =================================
    0x1e4c8: RETURNPRIVATE ve1farg0

    Begin block 0x1151d
    prev=[0xe38], succ=[0x1e4a4]
    =================================
    0x17bf7: v17bf7(0x1e4a4) = CONST 
    0x17c17: JUMP v17bf7(0x1e4a4)

    Begin block 0x1e4a4
    prev=[0x1151d], succ=[]
    =================================
    0x1e4a6: RETURNPRIVATE ve1farg0

    Begin block 0x114fb
    prev=[0xe2a], succ=[]
    =================================
    0x114fd: RETURNPRIVATE ve1farg0

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[0xf0]
    =================================
    0xe7: ve7(0xf0) = CONST 
    0xea: vea(0x0) = CONST 
    0xec: vec(0x535) = CONST 
    0xef: CALLPRIVATE vec(0x535), vea(0x0), ve7(0xf0)

    Begin block 0xf0
    prev=[0xe6], succ=[]
    =================================
    0xf1: STOP 

}

function checkReferral(address)() public {
    Begin block 0xf2
    prev=[], succ=[0xfa, 0xfe]
    =================================
    0xf3: vf3 = CALLVALUE 
    0xf5: vf5 = ISZERO vf3
    0xf6: vf6(0xfe) = CONST 
    0xf9: JUMPI vf6(0xfe), vf5

    Begin block 0xfa
    prev=[0xf2], succ=[]
    =================================
    0xfa: vfa(0x0) = CONST 
    0xfd: REVERT vfa(0x0), vfa(0x0)

    Begin block 0xfe
    prev=[0xf2], succ=[0x133]
    =================================
    0x100: v100(0x133) = CONST 
    0x103: v103(0x4) = CONST 
    0x106: v106 = CALLDATASIZE 
    0x107: v107 = SUB v106, v103(0x4)
    0x109: v109 = ADD v103(0x4), v107
    0x10d: v10d = CALLDATALOAD v103(0x4)
    0x10e: v10e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123: v123 = AND v10e(0xffffffffffffffffffffffffffffffffffffffff), v10d
    0x125: v125(0x20) = CONST 
    0x127: v127(0x24) = ADD v125(0x20), v103(0x4)
    0x12f: v12f(0x975) = CONST 
    0x132: v132_0 = CALLPRIVATE v12f(0x975), v123, v100(0x133)

    Begin block 0x133
    prev=[0xfe], succ=[]
    =================================
    0x134: v134(0x40) = CONST 
    0x136: v136 = MLOAD v134(0x40)
    0x13a: MSTORE v136, v132_0
    0x13b: v13b(0x20) = CONST 
    0x13d: v13d = ADD v13b(0x20), v136
    0x141: v141(0x40) = CONST 
    0x143: v143 = MLOAD v141(0x40)
    0x146: v146 = SUB v13d, v143
    0x148: RETURN v143, v146

}

function 0xf9b(vf9barg0) private {
    Begin block 0xf9b
    prev=[], succ=[0xfa6]
    =================================
    0xf9c: vf9c(0x0) = CONST 
    0xf9e: vf9e(0xfa6) = CONST 
    0xfa1: vfa1 = CALLER 
    0xfa2: vfa2(0x1024) = CONST 
    0xfa5: vfa5_0 = CALLPRIVATE vfa2(0x1024), vfa1, vf9e(0xfa6)

    Begin block 0xfa6
    prev=[0xf9b], succ=[]
    =================================
    0xfaa: RETURNPRIVATE vf9barg0, vfa5_0

}

function 0xfb1(vfb1arg0, vfb1arg1) private {
    Begin block 0xfb1
    prev=[], succ=[0x100b]
    =================================
    0xfb2: vfb2(0x0) = CONST 
    0xfb5: vfb5(0x1019) = CONST 
    0xfb8: vfb8(0x3c) = CONST 
    0xfba: vfba(0x100b) = CONST 
    0xfbd: vfbd(0x2) = CONST 
    0xfbf: vfbf(0x0) = CONST 
    0xfc2: vfc2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd7: vfd7 = AND vfc2(0xffffffffffffffffffffffffffffffffffffffff), vfb1arg0
    0xfd8: vfd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfed: vfed = AND vfd8(0xffffffffffffffffffffffffffffffffffffffff), vfd7
    0xfef: MSTORE vfbf(0x0), vfed
    0xff0: vff0(0x20) = CONST 
    0xff2: vff2(0x20) = ADD vff0(0x20), vfbf(0x0)
    0xff5: MSTORE vff2(0x20), vfbd(0x2)
    0xff6: vff6(0x20) = CONST 
    0xff8: vff8(0x40) = ADD vff6(0x20), vff2(0x20)
    0xff9: vff9(0x0) = CONST 
    0xffb: vffb = SHA3 vff9(0x0), vff8(0x40)
    0xffc: vffc = SLOAD vffb
    0xffd: vffd = TIMESTAMP 
    0xffe: vffe(0x12cd) = CONST 
    0x1004: v1004(0xffffffff) = CONST 
    0x1009: v1009(0x12cd) = AND v1004(0xffffffff), vffe(0x12cd)
    0x100a: v100a_0 = CALLPRIVATE v1009(0x12cd), vffc, vffd, vfba(0x100b)

    Begin block 0x100b
    prev=[0xfb1], succ=[0x1019]
    =================================
    0x100c: v100c(0x1294) = CONST 
    0x1012: v1012(0xffffffff) = CONST 
    0x1017: v1017(0x1294) = AND v1012(0xffffffff), v100c(0x1294)
    0x1018: v1018_0 = CALLPRIVATE v1017(0x1294), vfb8(0x3c), v100a_0, vfb5(0x1019)

    Begin block 0x1019
    prev=[0x100b], succ=[]
    =================================
    0x1023: RETURNPRIVATE vfb1arg1, v1018_0

}

