// ---- Gigahorse recovered facts ----
// Contract: b05_contract_008
// Public functions (24):
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
//   STARTING_SHRIMP()  [0xfb05594f]
//   buyEggs()  [0x4f74acfe]
//   calculateEggBuy(uint256,uint256)  [0x26fd8422]
//   calculateEggBuySimple(uint256)  [0x7e56fde5]
//   calculateEggSell(uint256)  [0x8e316327]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   ceoAddress()  [0xa0f8168]
//   claimedEggs(address)  [0x72670361]
//   devFee(uint256)  [0x3bc0461a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getEggsSinceLastHatch(address)  [0xd7c8843b]
//   getFreeShrimp()  [0x23b3c771]
//   getMyEggs()  [0x43ce7422]
//   getMyShrimp()  [0xc2127e03]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryShrimp(address)  [0x7e2cb974]
//   initialized()  [0x158ef93e]
//   lastHatch(address)  [0x467ece79]
//   marketEggs()  [0x2e9392bb]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellEggs()  [0x3955f0fe]
// Storage (11 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x4, bytes 1-20, width 20 bytes (address-sized)   [stor0x4_1_20]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
// Access-guarded functions (2):
//   getFreeShrimp() guarded by 0x5
//   hatchEggs(address) guarded by 0x8
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x201d4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x111d4: v111d4(0x201d4) = CONST 
    0x111f4: JUMPI v111d4(0x201d4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x20bd4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa0f8168) = CONST 
    0x3c: v3c = EQ v37(0xa0f8168), v35
    0x11bd4: v11bd4(0x20bd4) = CONST 
    0x11bf4: JUMPI v11bd4(0x20bd4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x215d4]
    =================================
    0x42: v42(0x12065fe0) = CONST 
    0x47: v47 = EQ v42(0x12065fe0), v35
    0x125d4: v125d4(0x215d4) = CONST 
    0x125f4: JUMPI v125d4(0x215d4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x21fd4]
    =================================
    0x4d: v4d(0x158ef93e) = CONST 
    0x52: v52 = EQ v4d(0x158ef93e), v35
    0x12fd4: v12fd4(0x21fd4) = CONST 
    0x12ff4: JUMPI v12fd4(0x21fd4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x229d4]
    =================================
    0x58: v58(0x229824c4) = CONST 
    0x5d: v5d = EQ v58(0x229824c4), v35
    0x139d4: v139d4(0x229d4) = CONST 
    0x139f4: JUMPI v139d4(0x229d4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x233d4]
    =================================
    0x63: v63(0x23b3c771) = CONST 
    0x68: v68 = EQ v63(0x23b3c771), v35
    0x143d4: v143d4(0x233d4) = CONST 
    0x143f4: JUMPI v143d4(0x233d4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x23dd4]
    =================================
    0x6e: v6e(0x26fd8422) = CONST 
    0x73: v73 = EQ v6e(0x26fd8422), v35
    0x14dd4: v14dd4(0x23dd4) = CONST 
    0x14df4: JUMPI v14dd4(0x23dd4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x247d4]
    =================================
    0x79: v79(0x2e9392bb) = CONST 
    0x7e: v7e = EQ v79(0x2e9392bb), v35
    0x157d4: v157d4(0x247d4) = CONST 
    0x157f4: JUMPI v157d4(0x247d4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x251d4]
    =================================
    0x84: v84(0x3955f0fe) = CONST 
    0x89: v89 = EQ v84(0x3955f0fe), v35
    0x161d4: v161d4(0x251d4) = CONST 
    0x161f4: JUMPI v161d4(0x251d4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x25bd4]
    =================================
    0x8f: v8f(0x3b653755) = CONST 
    0x94: v94 = EQ v8f(0x3b653755), v35
    0x16bd4: v16bd4(0x25bd4) = CONST 
    0x16bf4: JUMPI v16bd4(0x25bd4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x265d4]
    =================================
    0x9a: v9a(0x3bc0461a) = CONST 
    0x9f: v9f = EQ v9a(0x3bc0461a), v35
    0x175d4: v175d4(0x265d4) = CONST 
    0x175f4: JUMPI v175d4(0x265d4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x26fd4]
    =================================
    0xa5: va5(0x3ec862a8) = CONST 
    0xaa: vaa = EQ va5(0x3ec862a8), v35
    0x17fd4: v17fd4(0x26fd4) = CONST 
    0x17ff4: JUMPI v17fd4(0x26fd4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x279d4]
    =================================
    0xb0: vb0(0x43ce7422) = CONST 
    0xb5: vb5 = EQ vb0(0x43ce7422), v35
    0x189d4: v189d4(0x279d4) = CONST 
    0x189f4: JUMPI v189d4(0x279d4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x283d4]
    =================================
    0xbb: vbb(0x467ece79) = CONST 
    0xc0: vc0 = EQ vbb(0x467ece79), v35
    0x193d4: v193d4(0x283d4) = CONST 
    0x193f4: JUMPI v193d4(0x283d4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x28dd4]
    =================================
    0xc6: vc6(0x4f74acfe) = CONST 
    0xcb: vcb = EQ vc6(0x4f74acfe), v35
    0x19dd4: v19dd4(0x28dd4) = CONST 
    0x19df4: JUMPI v19dd4(0x28dd4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x297d4]
    =================================
    0xd1: vd1(0x72670361) = CONST 
    0xd6: vd6 = EQ vd1(0x72670361), v35
    0x1a7d4: v1a7d4(0x297d4) = CONST 
    0x1a7f4: JUMPI v1a7d4(0x297d4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2a1d4]
    =================================
    0xdc: vdc(0x732e77d0) = CONST 
    0xe1: ve1 = EQ vdc(0x732e77d0), v35
    0x1b1d4: v1b1d4(0x2a1d4) = CONST 
    0x1b1f4: JUMPI v1b1d4(0x2a1d4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2abd4]
    =================================
    0xe7: ve7(0x7e2cb974) = CONST 
    0xec: vec = EQ ve7(0x7e2cb974), v35
    0x1bbd4: v1bbd4(0x2abd4) = CONST 
    0x1bbf4: JUMPI v1bbd4(0x2abd4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2b5d4]
    =================================
    0xf2: vf2(0x7e56fde5) = CONST 
    0xf7: vf7 = EQ vf2(0x7e56fde5), v35
    0x1c5d4: v1c5d4(0x2b5d4) = CONST 
    0x1c5f4: JUMPI v1c5d4(0x2b5d4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2bfd4]
    =================================
    0xfd: vfd(0x8e316327) = CONST 
    0x102: v102 = EQ vfd(0x8e316327), v35
    0x1cfd4: v1cfd4(0x2bfd4) = CONST 
    0x1cff4: JUMPI v1cfd4(0x2bfd4), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2c9d4]
    =================================
    0x108: v108(0x9ca423b3) = CONST 
    0x10d: v10d = EQ v108(0x9ca423b3), v35
    0x1d9d4: v1d9d4(0x2c9d4) = CONST 
    0x1d9f4: JUMPI v1d9d4(0x2c9d4), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x2d3d4]
    =================================
    0x113: v113(0xc2127e03) = CONST 
    0x118: v118 = EQ v113(0xc2127e03), v35
    0x1e3d4: v1e3d4(0x2d3d4) = CONST 
    0x1e3f4: JUMPI v1e3d4(0x2d3d4), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x2ddd4]
    =================================
    0x11e: v11e(0xd7c8843b) = CONST 
    0x123: v123 = EQ v11e(0xd7c8843b), v35
    0x1edd4: v1edd4(0x2ddd4) = CONST 
    0x1edf4: JUMPI v1edd4(0x2ddd4), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x201d4, 0x2e7d4]
    =================================
    0x129: v129(0xfb05594f) = CONST 
    0x12e: v12e = EQ v129(0xfb05594f), v35
    0x1f7d4: v1f7d4(0x2e7d4) = CONST 
    0x1f7f4: JUMPI v1f7d4(0x2e7d4), v12e

    Begin block 0x201d4
    prev=[0x0, 0x128], succ=[]
    =================================
    0x201f4: v201f4(0x133) = CONST 
    0x20214: CALLPRIVATE v201f4(0x133)

    Begin block 0x2e7d4
    prev=[0x128], succ=[]
    =================================
    0x2e7f4: v2e7f4(0x672) = CONST 
    0x2e814: CALLPRIVATE v2e7f4(0x672)

    Begin block 0x2ddd4
    prev=[0x11d], succ=[]
    =================================
    0x2ddf4: v2ddf4(0x61b) = CONST 
    0x2de14: CALLPRIVATE v2ddf4(0x61b)

    Begin block 0x2d3d4
    prev=[0x112], succ=[]
    =================================
    0x2d3f4: v2d3f4(0x5f0) = CONST 
    0x2d414: CALLPRIVATE v2d3f4(0x5f0)

    Begin block 0x2c9d4
    prev=[0x107], succ=[]
    =================================
    0x2c9f4: v2c9f4(0x56d) = CONST 
    0x2ca14: CALLPRIVATE v2c9f4(0x56d)

    Begin block 0x2bfd4
    prev=[0xfc], succ=[]
    =================================
    0x2bff4: v2bff4(0x52c) = CONST 
    0x2c014: CALLPRIVATE v2bff4(0x52c)

    Begin block 0x2b5d4
    prev=[0xf1], succ=[]
    =================================
    0x2b5f4: v2b5f4(0x4eb) = CONST 
    0x2b614: CALLPRIVATE v2b5f4(0x4eb)

    Begin block 0x2abd4
    prev=[0xe6], succ=[]
    =================================
    0x2abf4: v2abf4(0x494) = CONST 
    0x2ac14: CALLPRIVATE v2abf4(0x494)

    Begin block 0x2a1d4
    prev=[0xdb], succ=[]
    =================================
    0x2a1f4: v2a1f4(0x469) = CONST 
    0x2a214: CALLPRIVATE v2a1f4(0x469)

    Begin block 0x297d4
    prev=[0xd0], succ=[]
    =================================
    0x297f4: v297f4(0x412) = CONST 
    0x29814: CALLPRIVATE v297f4(0x412)

    Begin block 0x28dd4
    prev=[0xc5], succ=[]
    =================================
    0x28df4: v28df4(0x408) = CONST 
    0x28e14: CALLPRIVATE v28df4(0x408)

    Begin block 0x283d4
    prev=[0xba], succ=[]
    =================================
    0x283f4: v283f4(0x3b1) = CONST 
    0x28414: CALLPRIVATE v283f4(0x3b1)

    Begin block 0x279d4
    prev=[0xaf], succ=[]
    =================================
    0x279f4: v279f4(0x386) = CONST 
    0x27a14: CALLPRIVATE v279f4(0x386)

    Begin block 0x26fd4
    prev=[0xa4], succ=[]
    =================================
    0x26ff4: v26ff4(0x343) = CONST 
    0x27014: CALLPRIVATE v26ff4(0x343)

    Begin block 0x265d4
    prev=[0x99], succ=[]
    =================================
    0x265f4: v265f4(0x302) = CONST 
    0x26614: CALLPRIVATE v265f4(0x302)

    Begin block 0x25bd4
    prev=[0x8e], succ=[]
    =================================
    0x25bf4: v25bf4(0x2e2) = CONST 
    0x25c14: CALLPRIVATE v25bf4(0x2e2)

    Begin block 0x251d4
    prev=[0x83], succ=[]
    =================================
    0x251f4: v251f4(0x2cb) = CONST 
    0x25214: CALLPRIVATE v251f4(0x2cb)

    Begin block 0x247d4
    prev=[0x78], succ=[]
    =================================
    0x247f4: v247f4(0x2a0) = CONST 
    0x24814: CALLPRIVATE v247f4(0x2a0)

    Begin block 0x23dd4
    prev=[0x6d], succ=[]
    =================================
    0x23df4: v23df4(0x255) = CONST 
    0x23e14: CALLPRIVATE v23df4(0x255)

    Begin block 0x233d4
    prev=[0x62], succ=[]
    =================================
    0x233f4: v233f4(0x23e) = CONST 
    0x23414: CALLPRIVATE v233f4(0x23e)

    Begin block 0x229d4
    prev=[0x57], succ=[]
    =================================
    0x229f4: v229f4(0x1e9) = CONST 
    0x22a14: CALLPRIVATE v229f4(0x1e9)

    Begin block 0x21fd4
    prev=[0x4c], succ=[]
    =================================
    0x21ff4: v21ff4(0x1ba) = CONST 
    0x22014: CALLPRIVATE v21ff4(0x1ba)

    Begin block 0x215d4
    prev=[0x41], succ=[]
    =================================
    0x215f4: v215f4(0x18f) = CONST 
    0x21614: CALLPRIVATE v215f4(0x18f)

    Begin block 0x20bd4
    prev=[0xd], succ=[]
    =================================
    0x20bf4: v20bf4(0x138) = CONST 
    0x20c14: CALLPRIVATE v20bf4(0x138)

}

function 0x109e(v109earg0, v109earg1) private {
    Begin block 0x109e
    prev=[], succ=[0x10c1]
    =================================
    0x109f: v109f(0x0) = CONST 
    0x10a1: v10a1(0x10c1) = CONST 
    0x10a5: v10a5 = ADDRESS 
    0x10a6: v10a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bb: v10bb = AND v10a6(0xffffffffffffffffffffffffffffffffffffffff), v10a5
    0x10bc: v10bc = BALANCE v10bb
    0x10bd: v10bd(0x83d) = CONST 
    0x10c0: v10c0_0 = CALLPRIVATE v10bd(0x83d), v10bc, v109earg0, v10a1(0x10c1)

    Begin block 0x10c1
    prev=[0x109e], succ=[]
    =================================
    0x10c7: RETURNPRIVATE v109earg1, v10c0_0

}

function 0x10c8(v10c8arg0, v10c8arg1) private {
    Begin block 0x10c8
    prev=[], succ=[0x10ee]
    =================================
    0x10c9: v10c9(0x0) = CONST 
    0x10cb: v10cb(0x10ee) = CONST 
    0x10cf: v10cf(0x9) = CONST 
    0x10d1: v10d1 = SLOAD v10cf(0x9)
    0x10d2: v10d2 = ADDRESS 
    0x10d3: v10d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e8: v10e8 = AND v10d3(0xffffffffffffffffffffffffffffffffffffffff), v10d2
    0x10e9: v10e9 = BALANCE v10e8
    0x10ea: v10ea(0x6f5) = CONST 
    0x10ed: v10ed_0 = CALLPRIVATE v10ea(0x6f5), v10e9, v10d1, v10c8arg0, v10cb(0x10ee)

    Begin block 0x10ee
    prev=[0x10c8], succ=[]
    =================================
    0x10f4: RETURNPRIVATE v10c8arg1, v10ed_0

}

function 0x116f(v116farg0, v116farg1) private {
    Begin block 0x116f
    prev=[], succ=[0x11c1]
    =================================
    0x1170: v1170(0x0) = CONST 
    0x1173: v1173(0x11c6) = CONST 
    0x1176: v1176(0x0) = CONST 
    0x1178: v1178 = SLOAD v1176(0x0)
    0x1179: v1179(0x11c1) = CONST 
    0x117c: v117c = TIMESTAMP 
    0x117d: v117d(0x7) = CONST 
    0x117f: v117f(0x0) = CONST 
    0x1182: v1182(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1197: v1197 = AND v1182(0xffffffffffffffffffffffffffffffffffffffff), v116farg0
    0x1198: v1198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ad: v11ad = AND v1198(0xffffffffffffffffffffffffffffffffffffffff), v1197
    0x11af: MSTORE v117f(0x0), v11ad
    0x11b0: v11b0(0x20) = CONST 
    0x11b2: v11b2(0x20) = ADD v11b0(0x20), v117f(0x0)
    0x11b5: MSTORE v11b2(0x20), v117d(0x7)
    0x11b6: v11b6(0x20) = CONST 
    0x11b8: v11b8(0x40) = ADD v11b6(0x20), v11b2(0x20)
    0x11b9: v11b9(0x0) = CONST 
    0x11bb: v11bb = SHA3 v11b9(0x0), v11b8(0x40)
    0x11bc: v11bc = SLOAD v11bb
    0x11bd: v11bd(0x1293) = CONST 
    0x11c0: v11c0_0 = CALLPRIVATE v11bd(0x1293), v11bc, v117c, v1179(0x11c1)

    Begin block 0x11c1
    prev=[0x116f], succ=[0x11c6]
    =================================
    0x11c2: v11c2(0x12ac) = CONST 
    0x11c5: v11c5_0 = CALLPRIVATE v11c2(0x12ac), v11c0_0, v1178, v1173(0x11c6)

    Begin block 0x11c6
    prev=[0x11c1], succ=[0x1211]
    =================================
    0x11c9: v11c9(0x1211) = CONST 
    0x11cd: v11cd(0x5) = CONST 
    0x11cf: v11cf(0x0) = CONST 
    0x11d2: v11d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e7: v11e7 = AND v11d2(0xffffffffffffffffffffffffffffffffffffffff), v116farg0
    0x11e8: v11e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11fd: v11fd = AND v11e8(0xffffffffffffffffffffffffffffffffffffffff), v11e7
    0x11ff: MSTORE v11cf(0x0), v11fd
    0x1200: v1200(0x20) = CONST 
    0x1202: v1202(0x20) = ADD v1200(0x20), v11cf(0x0)
    0x1205: MSTORE v1202(0x20), v11cd(0x5)
    0x1206: v1206(0x20) = CONST 
    0x1208: v1208(0x40) = ADD v1206(0x20), v1202(0x20)
    0x1209: v1209(0x0) = CONST 
    0x120b: v120b = SHA3 v1209(0x0), v1208(0x40)
    0x120c: v120c = SLOAD v120b
    0x120d: v120d(0x121f) = CONST 
    0x1210: v1210_0 = CALLPRIVATE v120d(0x121f), v120c, v11c5_0, v11c9(0x1211)

    Begin block 0x1211
    prev=[0x11c6], succ=[]
    =================================
    0x1218: RETURNPRIVATE v116farg1, v1210_0

}

function 0x121f(v121farg0, v121farg1, v121farg2) private {
    Begin block 0x121f
    prev=[], succ=[0x122c, 0x1234]
    =================================
    0x1220: v1220(0x0) = CONST 
    0x1223: v1223(0x0) = CONST 
    0x1226: v1226 = EQ v121farg1, v1223(0x0)
    0x1227: v1227 = ISZERO v1226
    0x1228: v1228(0x1234) = CONST 
    0x122b: JUMPI v1228(0x1234), v1227

    Begin block 0x122c
    prev=[0x121f], succ=[0x8860]
    =================================
    0x122c: v122c(0x0) = CONST 
    0x1230: v1230(0x8860) = CONST 
    0x1233: JUMP v1230(0x8860)

    Begin block 0x8860
    prev=[0x122c], succ=[]
    =================================
    0x8866: RETURNPRIVATE v121farg2, v122c(0x0)

    Begin block 0x1234
    prev=[0x121f], succ=[0x1244, 0x1245]
    =================================
    0x1237: v1237 = MUL v121farg1, v121farg0
    0x123e: v123e = ISZERO v121farg1
    0x123f: v123f = ISZERO v123e
    0x1240: v1240(0x1245) = CONST 
    0x1243: JUMPI v1240(0x1245), v123f

    Begin block 0x1244
    prev=[0x1234], succ=[]
    =================================
    0x1244: THROW 

    Begin block 0x1245
    prev=[0x1234], succ=[0x124e, 0x124f]
    =================================
    0x1246: v1246 = DIV v1237, v121farg1
    0x1247: v1247 = EQ v1246, v121farg0
    0x1248: v1248 = ISZERO v1247
    0x1249: v1249 = ISZERO v1248
    0x124a: v124a(0x124f) = CONST 
    0x124d: JUMPI v124a(0x124f), v1249

    Begin block 0x124e
    prev=[0x1245], succ=[]
    =================================
    0x124e: THROW 

    Begin block 0x124f
    prev=[0x1245], succ=[0x88ad]
    =================================
    0x3a00: v3a00(0x88ad) = CONST 
    0x3a20: JUMP v3a00(0x88ad)

    Begin block 0x88ad
    prev=[0x124f], succ=[]
    =================================
    0x88b3: RETURNPRIVATE v121farg2, v1237

}

function 0x125a(v125aarg0, v125aarg1, v125aarg2) private {
    Begin block 0x125a
    prev=[], succ=[0x126d, 0x126e]
    =================================
    0x125b: v125b(0x0) = CONST 
    0x1260: v1260 = ADD v125aarg1, v125aarg0
    0x1265: v1265 = LT v1260, v125aarg1
    0x1266: v1266 = ISZERO v1265
    0x1267: v1267 = ISZERO v1266
    0x1268: v1268 = ISZERO v1267
    0x1269: v1269(0x126e) = CONST 
    0x126c: JUMPI v1269(0x126e), v1268

    Begin block 0x126d
    prev=[0x125a], succ=[]
    =================================
    0x126d: THROW 

    Begin block 0x126e
    prev=[0x125a], succ=[]
    =================================
    0x1277: RETURNPRIVATE v125aarg2, v1260

}

function 0x1278(v1278arg0, v1278arg1, v1278arg2) private {
    Begin block 0x1278
    prev=[], succ=[0x1285, 0x1286]
    =================================
    0x1279: v1279(0x0) = CONST 
    0x127f: v127f = ISZERO v1278arg0
    0x1280: v1280 = ISZERO v127f
    0x1281: v1281(0x1286) = CONST 
    0x1284: JUMPI v1281(0x1286), v1280

    Begin block 0x1285
    prev=[0x1278], succ=[]
    =================================
    0x1285: THROW 

    Begin block 0x1286
    prev=[0x1278], succ=[]
    =================================
    0x1287: v1287 = DIV v1278arg1, v1278arg0
    0x1292: RETURNPRIVATE v1278arg2, v1287

}

function 0x1293(v1293arg0, v1293arg1, v1293arg2) private {
    Begin block 0x1293
    prev=[], succ=[0x12a0, 0x12a1]
    =================================
    0x1294: v1294(0x0) = CONST 
    0x1298: v1298 = GT v1293arg0, v1293arg1
    0x1299: v1299 = ISZERO v1298
    0x129a: v129a = ISZERO v1299
    0x129b: v129b = ISZERO v129a
    0x129c: v129c(0x12a1) = CONST 
    0x129f: JUMPI v129c(0x12a1), v129b

    Begin block 0x12a0
    prev=[0x1293], succ=[]
    =================================
    0x12a0: THROW 

    Begin block 0x12a1
    prev=[0x1293], succ=[]
    =================================
    0x12a4: v12a4 = SUB v1293arg1, v1293arg0
    0x12ab: RETURNPRIVATE v1293arg2, v12a4

}

function 0x12ac(v12acarg0, v12acarg1, v12acarg2) private {
    Begin block 0x12ac
    prev=[], succ=[0x12b6, 0x12bb]
    =================================
    0x12ad: v12ad(0x0) = CONST 
    0x12b1: v12b1 = LT v12acarg1, v12acarg0
    0x12b2: v12b2(0x12bb) = CONST 
    0x12b5: JUMPI v12b2(0x12bb), v12b1

    Begin block 0x12b6
    prev=[0x12ac], succ=[0x8886]
    =================================
    0x12b7: v12b7(0x8886) = CONST 
    0x12ba: JUMP v12b7(0x8886)

    Begin block 0x8886
    prev=[0x12b6], succ=[]
    =================================
    0x888d: RETURNPRIVATE v12acarg2, v12acarg0

    Begin block 0x12bb
    prev=[0x12ac], succ=[0x88d3]
    =================================
    0x4400: v4400(0x88d3) = CONST 
    0x4420: JUMP v4400(0x88d3)

    Begin block 0x88d3
    prev=[0x12bb], succ=[]
    =================================
    0x88da: RETURNPRIVATE v12acarg2, v12acarg1

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

}

function ceoAddress()() public {
    Begin block 0x138
    prev=[], succ=[0x140, 0x144]
    =================================
    0x139: v139 = CALLVALUE 
    0x13b: v13b = ISZERO v139
    0x13c: v13c(0x144) = CONST 
    0x13f: JUMPI v13c(0x144), v13b

    Begin block 0x140
    prev=[0x138], succ=[]
    =================================
    0x140: v140(0x0) = CONST 
    0x143: REVERT v140(0x0), v140(0x0)

    Begin block 0x144
    prev=[0x138], succ=[0x69d]
    =================================
    0x146: v146(0x14d) = CONST 
    0x149: v149(0x69d) = CONST 
    0x14c: JUMP v149(0x69d)

    Begin block 0x69d
    prev=[0x144], succ=[0x14d]
    =================================
    0x69e: v69e(0x4) = CONST 
    0x6a0: v6a0(0x1) = CONST 
    0x6a3: v6a3 = SLOAD v69e(0x4)
    0x6a5: v6a5(0x100) = CONST 
    0x6a8: v6a8(0x100) = EXP v6a5(0x100), v6a0(0x1)
    0x6aa: v6aa = DIV v6a3, v6a8(0x100)
    0x6ab: v6ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c0: v6c0 = AND v6ab(0xffffffffffffffffffffffffffffffffffffffff), v6aa
    0x6c2: JUMP v146(0x14d)

    Begin block 0x14d
    prev=[0x69d], succ=[]
    =================================
    0x14e: v14e(0x40) = CONST 
    0x150: v150 = MLOAD v14e(0x40)
    0x153: v153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168: v168 = AND v153(0xffffffffffffffffffffffffffffffffffffffff), v6c0
    0x169: v169(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17e: v17e = AND v169(0xffffffffffffffffffffffffffffffffffffffff), v168
    0x180: MSTORE v150, v17e
    0x181: v181(0x20) = CONST 
    0x183: v183 = ADD v181(0x20), v150
    0x187: v187(0x40) = CONST 
    0x189: v189 = MLOAD v187(0x40)
    0x18c: v18c = SUB v183, v189
    0x18e: RETURN v189, v18c

}

function getBalance()() public {
    Begin block 0x18f
    prev=[], succ=[0x197, 0x19b]
    =================================
    0x190: v190 = CALLVALUE 
    0x192: v192 = ISZERO v190
    0x193: v193(0x19b) = CONST 
    0x196: JUMPI v193(0x19b), v192

    Begin block 0x197
    prev=[0x18f], succ=[]
    =================================
    0x197: v197(0x0) = CONST 
    0x19a: REVERT v197(0x0), v197(0x0)

    Begin block 0x19b
    prev=[0x18f], succ=[0x6c3]
    =================================
    0x19d: v19d(0x1a4) = CONST 
    0x1a0: v1a0(0x6c3) = CONST 
    0x1a3: JUMP v1a0(0x6c3)

    Begin block 0x6c3
    prev=[0x19b], succ=[0x1a4]
    =================================
    0x6c4: v6c4(0x0) = CONST 
    0x6c6: v6c6 = ADDRESS 
    0x6c7: v6c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6dc: v6dc = AND v6c7(0xffffffffffffffffffffffffffffffffffffffff), v6c6
    0x6dd: v6dd = BALANCE v6dc
    0x6e1: JUMP v19d(0x1a4)

    Begin block 0x1a4
    prev=[0x6c3], succ=[]
    =================================
    0x1a5: v1a5(0x40) = CONST 
    0x1a7: v1a7 = MLOAD v1a5(0x40)
    0x1ab: MSTORE v1a7, v6dd
    0x1ac: v1ac(0x20) = CONST 
    0x1ae: v1ae = ADD v1ac(0x20), v1a7
    0x1b2: v1b2(0x40) = CONST 
    0x1b4: v1b4 = MLOAD v1b2(0x40)
    0x1b7: v1b7 = SUB v1ae, v1b4
    0x1b9: RETURN v1b4, v1b7

}

function initialized()() public {
    Begin block 0x1ba
    prev=[], succ=[0x1c2, 0x1c6]
    =================================
    0x1bb: v1bb = CALLVALUE 
    0x1bd: v1bd = ISZERO v1bb
    0x1be: v1be(0x1c6) = CONST 
    0x1c1: JUMPI v1be(0x1c6), v1bd

    Begin block 0x1c2
    prev=[0x1ba], succ=[]
    =================================
    0x1c2: v1c2(0x0) = CONST 
    0x1c5: REVERT v1c2(0x0), v1c2(0x0)

    Begin block 0x1c6
    prev=[0x1ba], succ=[0x6e2]
    =================================
    0x1c8: v1c8(0x1cf) = CONST 
    0x1cb: v1cb(0x6e2) = CONST 
    0x1ce: JUMP v1cb(0x6e2)

    Begin block 0x6e2
    prev=[0x1c6], succ=[0x1cf]
    =================================
    0x6e3: v6e3(0x4) = CONST 
    0x6e5: v6e5(0x0) = CONST 
    0x6e8: v6e8 = SLOAD v6e3(0x4)
    0x6ea: v6ea(0x100) = CONST 
    0x6ed: v6ed(0x1) = EXP v6ea(0x100), v6e5(0x0)
    0x6ef: v6ef = DIV v6e8, v6ed(0x1)
    0x6f0: v6f0(0xff) = CONST 
    0x6f2: v6f2 = AND v6f0(0xff), v6ef
    0x6f4: JUMP v1c8(0x1cf)

    Begin block 0x1cf
    prev=[0x6e2], succ=[]
    =================================
    0x1d0: v1d0(0x40) = CONST 
    0x1d2: v1d2 = MLOAD v1d0(0x40)
    0x1d5: v1d5 = ISZERO v6f2
    0x1d6: v1d6 = ISZERO v1d5
    0x1d7: v1d7 = ISZERO v1d6
    0x1d8: v1d8 = ISZERO v1d7
    0x1da: MSTORE v1d2, v1d8
    0x1db: v1db(0x20) = CONST 
    0x1dd: v1dd = ADD v1db(0x20), v1d2
    0x1e1: v1e1(0x40) = CONST 
    0x1e3: v1e3 = MLOAD v1e1(0x40)
    0x1e6: v1e6 = SUB v1dd, v1e3
    0x1e8: RETURN v1e3, v1e6

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x1e9
    prev=[], succ=[0x1f1, 0x1f5]
    =================================
    0x1ea: v1ea = CALLVALUE 
    0x1ec: v1ec = ISZERO v1ea
    0x1ed: v1ed(0x1f5) = CONST 
    0x1f0: JUMPI v1ed(0x1f5), v1ec

    Begin block 0x1f1
    prev=[0x1e9], succ=[]
    =================================
    0x1f1: v1f1(0x0) = CONST 
    0x1f4: REVERT v1f1(0x0), v1f1(0x0)

    Begin block 0x1f5
    prev=[0x1e9], succ=[0x228]
    =================================
    0x1f7: v1f7(0x228) = CONST 
    0x1fa: v1fa(0x4) = CONST 
    0x1fd: v1fd = CALLDATASIZE 
    0x1fe: v1fe = SUB v1fd, v1fa(0x4)
    0x200: v200 = ADD v1fa(0x4), v1fe
    0x204: v204 = CALLDATALOAD v1fa(0x4)
    0x206: v206(0x20) = CONST 
    0x208: v208(0x24) = ADD v206(0x20), v1fa(0x4)
    0x20e: v20e = CALLDATALOAD v208(0x24)
    0x210: v210(0x20) = CONST 
    0x212: v212(0x44) = ADD v210(0x20), v208(0x24)
    0x218: v218 = CALLDATALOAD v212(0x44)
    0x21a: v21a(0x20) = CONST 
    0x21c: v21c(0x64) = ADD v21a(0x20), v212(0x44)
    0x224: v224(0x6f5) = CONST 
    0x227: v227_0 = CALLPRIVATE v224(0x6f5), v218, v20e, v204, v1f7(0x228)

    Begin block 0x228
    prev=[0x1f5], succ=[]
    =================================
    0x229: v229(0x40) = CONST 
    0x22b: v22b = MLOAD v229(0x40)
    0x22f: MSTORE v22b, v227_0
    0x230: v230(0x20) = CONST 
    0x232: v232 = ADD v230(0x20), v22b
    0x236: v236(0x40) = CONST 
    0x238: v238 = MLOAD v236(0x40)
    0x23b: v23b = SUB v232, v238
    0x23d: RETURN v238, v23b

}

function getFreeShrimp()() public {
    Begin block 0x23e
    prev=[], succ=[0x246, 0x24a]
    =================================
    0x23f: v23f = CALLVALUE 
    0x241: v241 = ISZERO v23f
    0x242: v242(0x24a) = CONST 
    0x245: JUMPI v242(0x24a), v241

    Begin block 0x246
    prev=[0x23e], succ=[]
    =================================
    0x246: v246(0x0) = CONST 
    0x249: REVERT v246(0x0), v246(0x0)

    Begin block 0x24a
    prev=[0x23e], succ=[0x748]
    =================================
    0x24c: v24c(0x253) = CONST 
    0x24f: v24f(0x748) = CONST 
    0x252: JUMP v24f(0x748)

    Begin block 0x748
    prev=[0x24a], succ=[0x75f, 0x763]
    =================================
    0x749: v749(0x4) = CONST 
    0x74b: v74b(0x0) = CONST 
    0x74e: v74e = SLOAD v749(0x4)
    0x750: v750(0x100) = CONST 
    0x753: v753(0x1) = EXP v750(0x100), v74b(0x0)
    0x755: v755 = DIV v74e, v753(0x1)
    0x756: v756(0xff) = CONST 
    0x758: v758 = AND v756(0xff), v755
    0x759: v759 = ISZERO v758
    0x75a: v75a = ISZERO v759
    0x75b: v75b(0x763) = CONST 
    0x75e: JUMPI v75b(0x763), v75a

    Begin block 0x75f
    prev=[0x748], succ=[]
    =================================
    0x75f: v75f(0x0) = CONST 
    0x762: REVERT v75f(0x0), v75f(0x0)

    Begin block 0x763
    prev=[0x748], succ=[0x7ad, 0x7b1]
    =================================
    0x764: v764(0x0) = CONST 
    0x766: v766(0x5) = CONST 
    0x768: v768(0x0) = CONST 
    0x76a: v76a = CALLER 
    0x76b: v76b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x780: v780 = AND v76b(0xffffffffffffffffffffffffffffffffffffffff), v76a
    0x781: v781(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x796: v796 = AND v781(0xffffffffffffffffffffffffffffffffffffffff), v780
    0x798: MSTORE v768(0x0), v796
    0x799: v799(0x20) = CONST 
    0x79b: v79b(0x20) = ADD v799(0x20), v768(0x0)
    0x79e: MSTORE v79b(0x20), v766(0x5)
    0x79f: v79f(0x20) = CONST 
    0x7a1: v7a1(0x40) = ADD v79f(0x20), v79b(0x20)
    0x7a2: v7a2(0x0) = CONST 
    0x7a4: v7a4 = SHA3 v7a2(0x0), v7a1(0x40)
    0x7a5: v7a5 = SLOAD v7a4
    0x7a6: v7a6 = EQ v7a5, v764(0x0)
    0x7a7: v7a7 = ISZERO v7a6
    0x7a8: v7a8 = ISZERO v7a7
    0x7a9: v7a9(0x7b1) = CONST 
    0x7ac: JUMPI v7a9(0x7b1), v7a8

    Begin block 0x7ad
    prev=[0x763], succ=[]
    =================================
    0x7ad: v7ad(0x0) = CONST 
    0x7b0: REVERT v7ad(0x0), v7ad(0x0)

    Begin block 0x7b1
    prev=[0x763], succ=[0x253]
    =================================
    0x7b2: v7b2 = TIMESTAMP 
    0x7b3: v7b3(0x7) = CONST 
    0x7b5: v7b5(0x0) = CONST 
    0x7b7: v7b7 = CALLER 
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cd: v7cd = AND v7b8(0xffffffffffffffffffffffffffffffffffffffff), v7b7
    0x7ce: v7ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e3: v7e3 = AND v7ce(0xffffffffffffffffffffffffffffffffffffffff), v7cd
    0x7e5: MSTORE v7b5(0x0), v7e3
    0x7e6: v7e6(0x20) = CONST 
    0x7e8: v7e8(0x20) = ADD v7e6(0x20), v7b5(0x0)
    0x7eb: MSTORE v7e8(0x20), v7b3(0x7)
    0x7ec: v7ec(0x20) = CONST 
    0x7ee: v7ee(0x40) = ADD v7ec(0x20), v7e8(0x20)
    0x7ef: v7ef(0x0) = CONST 
    0x7f1: v7f1 = SHA3 v7ef(0x0), v7ee(0x40)
    0x7f4: SSTORE v7f1, v7b2
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8 = SLOAD v7f6(0x1)
    0x7f9: v7f9(0x5) = CONST 
    0x7fb: v7fb(0x0) = CONST 
    0x7fd: v7fd = CALLER 
    0x7fe: v7fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x813: v813 = AND v7fe(0xffffffffffffffffffffffffffffffffffffffff), v7fd
    0x814: v814(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x829: v829 = AND v814(0xffffffffffffffffffffffffffffffffffffffff), v813
    0x82b: MSTORE v7fb(0x0), v829
    0x82c: v82c(0x20) = CONST 
    0x82e: v82e(0x20) = ADD v82c(0x20), v7fb(0x0)
    0x831: MSTORE v82e(0x20), v7f9(0x5)
    0x832: v832(0x20) = CONST 
    0x834: v834(0x40) = ADD v832(0x20), v82e(0x20)
    0x835: v835(0x0) = CONST 
    0x837: v837 = SHA3 v835(0x0), v834(0x40)
    0x83a: SSTORE v837, v7f8
    0x83c: JUMP v24c(0x253)

    Begin block 0x253
    prev=[0x7b1], succ=[]
    =================================
    0x254: STOP 

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x255
    prev=[], succ=[0x25d, 0x261]
    =================================
    0x256: v256 = CALLVALUE 
    0x258: v258 = ISZERO v256
    0x259: v259(0x261) = CONST 
    0x25c: JUMPI v259(0x261), v258

    Begin block 0x25d
    prev=[0x255], succ=[]
    =================================
    0x25d: v25d(0x0) = CONST 
    0x260: REVERT v25d(0x0), v25d(0x0)

    Begin block 0x261
    prev=[0x255], succ=[0x28a]
    =================================
    0x263: v263(0x28a) = CONST 
    0x266: v266(0x4) = CONST 
    0x269: v269 = CALLDATASIZE 
    0x26a: v26a = SUB v269, v266(0x4)
    0x26c: v26c = ADD v266(0x4), v26a
    0x270: v270 = CALLDATALOAD v266(0x4)
    0x272: v272(0x20) = CONST 
    0x274: v274(0x24) = ADD v272(0x20), v266(0x4)
    0x27a: v27a = CALLDATALOAD v274(0x24)
    0x27c: v27c(0x20) = CONST 
    0x27e: v27e(0x44) = ADD v27c(0x20), v274(0x24)
    0x286: v286(0x83d) = CONST 
    0x289: v289_0 = CALLPRIVATE v286(0x83d), v27a, v270, v263(0x28a)

    Begin block 0x28a
    prev=[0x261], succ=[]
    =================================
    0x28b: v28b(0x40) = CONST 
    0x28d: v28d = MLOAD v28b(0x40)
    0x291: MSTORE v28d, v289_0
    0x292: v292(0x20) = CONST 
    0x294: v294 = ADD v292(0x20), v28d
    0x298: v298(0x40) = CONST 
    0x29a: v29a = MLOAD v298(0x40)
    0x29d: v29d = SUB v294, v29a
    0x29f: RETURN v29a, v29d

}

function marketEggs()() public {
    Begin block 0x2a0
    prev=[], succ=[0x2a8, 0x2ac]
    =================================
    0x2a1: v2a1 = CALLVALUE 
    0x2a3: v2a3 = ISZERO v2a1
    0x2a4: v2a4(0x2ac) = CONST 
    0x2a7: JUMPI v2a4(0x2ac), v2a3

    Begin block 0x2a8
    prev=[0x2a0], succ=[]
    =================================
    0x2a8: v2a8(0x0) = CONST 
    0x2ab: REVERT v2a8(0x0), v2a8(0x0)

    Begin block 0x2ac
    prev=[0x2a0], succ=[0x854]
    =================================
    0x2ae: v2ae(0x2b5) = CONST 
    0x2b1: v2b1(0x854) = CONST 
    0x2b4: JUMP v2b1(0x854)

    Begin block 0x854
    prev=[0x2ac], succ=[0x2b5]
    =================================
    0x855: v855(0x9) = CONST 
    0x857: v857 = SLOAD v855(0x9)
    0x859: JUMP v2ae(0x2b5)

    Begin block 0x2b5
    prev=[0x854], succ=[]
    =================================
    0x2b6: v2b6(0x40) = CONST 
    0x2b8: v2b8 = MLOAD v2b6(0x40)
    0x2bc: MSTORE v2b8, v857
    0x2bd: v2bd(0x20) = CONST 
    0x2bf: v2bf = ADD v2bd(0x20), v2b8
    0x2c3: v2c3(0x40) = CONST 
    0x2c5: v2c5 = MLOAD v2c3(0x40)
    0x2c8: v2c8 = SUB v2bf, v2c5
    0x2ca: RETURN v2c5, v2c8

}

function sellEggs()() public {
    Begin block 0x2cb
    prev=[], succ=[0x2d3, 0x2d7]
    =================================
    0x2cc: v2cc = CALLVALUE 
    0x2ce: v2ce = ISZERO v2cc
    0x2cf: v2cf(0x2d7) = CONST 
    0x2d2: JUMPI v2cf(0x2d7), v2ce

    Begin block 0x2d3
    prev=[0x2cb], succ=[]
    =================================
    0x2d3: v2d3(0x0) = CONST 
    0x2d6: REVERT v2d3(0x0), v2d3(0x0)

    Begin block 0x2d7
    prev=[0x2cb], succ=[0x2e0]
    =================================
    0x2d9: v2d9(0x2e0) = CONST 
    0x2dc: v2dc(0x85a) = CONST 
    0x2df: CALLPRIVATE v2dc(0x85a), v2d9(0x2e0)

    Begin block 0x2e0
    prev=[0x2d7], succ=[]
    =================================
    0x2e1: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x2e2
    prev=[], succ=[0x9f3]
    =================================
    0x2e3: v2e3(0x300) = CONST 
    0x2e6: v2e6(0x4) = CONST 
    0x2e9: v2e9 = CALLDATASIZE 
    0x2ea: v2ea = SUB v2e9, v2e6(0x4)
    0x2ec: v2ec = ADD v2e6(0x4), v2ea
    0x2f0: v2f0 = CALLDATALOAD v2e6(0x4)
    0x2f2: v2f2(0x20) = CONST 
    0x2f4: v2f4(0x24) = ADD v2f2(0x20), v2e6(0x4)
    0x2fc: v2fc(0x9f3) = CONST 
    0x2ff: JUMP v2fc(0x9f3)

    Begin block 0x9f3
    prev=[0x2e2], succ=[0xa00, 0xa04]
    =================================
    0x9f4: v9f4(0x0) = CONST 
    0x9f6: v9f6(0x9) = CONST 
    0x9f8: v9f8 = SLOAD v9f6(0x9)
    0x9f9: v9f9 = EQ v9f8, v9f4(0x0)
    0x9fa: v9fa = ISZERO v9f9
    0x9fb: v9fb = ISZERO v9fa
    0x9fc: v9fc(0xa04) = CONST 
    0x9ff: JUMPI v9fc(0xa04), v9fb

    Begin block 0xa00
    prev=[0x9f3], succ=[]
    =================================
    0xa00: va00(0x0) = CONST 
    0xa03: REVERT va00(0x0), va00(0x0)

    Begin block 0xa04
    prev=[0x9f3], succ=[0x300]
    =================================
    0xa05: va05(0x1) = CONST 
    0xa07: va07(0x4) = CONST 
    0xa09: va09(0x0) = CONST 
    0xa0b: va0b(0x100) = CONST 
    0xa0e: va0e(0x1) = EXP va0b(0x100), va09(0x0)
    0xa10: va10 = SLOAD va07(0x4)
    0xa12: va12(0xff) = CONST 
    0xa14: va14(0xff) = MUL va12(0xff), va0e(0x1)
    0xa15: va15(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va14(0xff)
    0xa16: va16 = AND va15(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va10
    0xa19: va19(0x0) = ISZERO va05(0x1)
    0xa1a: va1a(0x1) = ISZERO va19(0x0)
    0xa1b: va1b(0x1) = MUL va1a(0x1), va0e(0x1)
    0xa1c: va1c = OR va1b(0x1), va16
    0xa1e: SSTORE va07(0x4), va1c
    0xa21: va21(0x9) = CONST 
    0xa25: SSTORE va21(0x9), v2f0
    0xa28: JUMP v2e3(0x300)

    Begin block 0x300
    prev=[0xa04], succ=[]
    =================================
    0x301: STOP 

}

function devFee(uint256)() public {
    Begin block 0x302
    prev=[], succ=[0x30a, 0x30e]
    =================================
    0x303: v303 = CALLVALUE 
    0x305: v305 = ISZERO v303
    0x306: v306(0x30e) = CONST 
    0x309: JUMPI v306(0x30e), v305

    Begin block 0x30a
    prev=[0x302], succ=[]
    =================================
    0x30a: v30a(0x0) = CONST 
    0x30d: REVERT v30a(0x0), v30a(0x0)

    Begin block 0x30e
    prev=[0x302], succ=[0x32d]
    =================================
    0x310: v310(0x32d) = CONST 
    0x313: v313(0x4) = CONST 
    0x316: v316 = CALLDATASIZE 
    0x317: v317 = SUB v316, v313(0x4)
    0x319: v319 = ADD v313(0x4), v317
    0x31d: v31d = CALLDATALOAD v313(0x4)
    0x31f: v31f(0x20) = CONST 
    0x321: v321(0x24) = ADD v31f(0x20), v313(0x4)
    0x329: v329(0xa29) = CONST 
    0x32c: v32c_0 = CALLPRIVATE v329(0xa29), v31d, v310(0x32d)

    Begin block 0x32d
    prev=[0x30e], succ=[]
    =================================
    0x32e: v32e(0x40) = CONST 
    0x330: v330 = MLOAD v32e(0x40)
    0x334: MSTORE v330, v32c_0
    0x335: v335(0x20) = CONST 
    0x337: v337 = ADD v335(0x20), v330
    0x33b: v33b(0x40) = CONST 
    0x33d: v33d = MLOAD v33b(0x40)
    0x340: v340 = SUB v337, v33d
    0x342: RETURN v33d, v340

}

function hatchEggs(address)() public {
    Begin block 0x343
    prev=[], succ=[0x34b, 0x34f]
    =================================
    0x344: v344 = CALLVALUE 
    0x346: v346 = ISZERO v344
    0x347: v347(0x34f) = CONST 
    0x34a: JUMPI v347(0x34f), v346

    Begin block 0x34b
    prev=[0x343], succ=[]
    =================================
    0x34b: v34b(0x0) = CONST 
    0x34e: REVERT v34b(0x0), v34b(0x0)

    Begin block 0x34f
    prev=[0x343], succ=[0xa47]
    =================================
    0x351: v351(0x384) = CONST 
    0x354: v354(0x4) = CONST 
    0x357: v357 = CALLDATASIZE 
    0x358: v358 = SUB v357, v354(0x4)
    0x35a: v35a = ADD v354(0x4), v358
    0x35e: v35e = CALLDATALOAD v354(0x4)
    0x35f: v35f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x374: v374 = AND v35f(0xffffffffffffffffffffffffffffffffffffffff), v35e
    0x376: v376(0x20) = CONST 
    0x378: v378(0x24) = ADD v376(0x20), v354(0x4)
    0x380: v380(0xa47) = CONST 
    0x383: JUMP v380(0xa47)

    Begin block 0xa47
    prev=[0x34f], succ=[0xa61, 0xa65]
    =================================
    0xa48: va48(0x0) = CONST 
    0xa4b: va4b(0x4) = CONST 
    0xa4d: va4d(0x0) = CONST 
    0xa50: va50 = SLOAD va4b(0x4)
    0xa52: va52(0x100) = CONST 
    0xa55: va55(0x1) = EXP va52(0x100), va4d(0x0)
    0xa57: va57 = DIV va50, va55(0x1)
    0xa58: va58(0xff) = CONST 
    0xa5a: va5a = AND va58(0xff), va57
    0xa5b: va5b = ISZERO va5a
    0xa5c: va5c = ISZERO va5b
    0xa5d: va5d(0xa65) = CONST 
    0xa60: JUMPI va5d(0xa65), va5c

    Begin block 0xa61
    prev=[0xa47], succ=[]
    =================================
    0xa61: va61(0x0) = CONST 
    0xa64: REVERT va61(0x0), va61(0x0)

    Begin block 0xa65
    prev=[0xa47], succ=[0xae5, 0xb75]
    =================================
    0xa66: va66(0x0) = CONST 
    0xa68: va68(0x8) = CONST 
    0xa6a: va6a(0x0) = CONST 
    0xa6c: va6c = CALLER 
    0xa6d: va6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa82: va82 = AND va6d(0xffffffffffffffffffffffffffffffffffffffff), va6c
    0xa83: va83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa98: va98 = AND va83(0xffffffffffffffffffffffffffffffffffffffff), va82
    0xa9a: MSTORE va6a(0x0), va98
    0xa9b: va9b(0x20) = CONST 
    0xa9d: va9d(0x20) = ADD va9b(0x20), va6a(0x0)
    0xaa0: MSTORE va9d(0x20), va68(0x8)
    0xaa1: vaa1(0x20) = CONST 
    0xaa3: vaa3(0x40) = ADD vaa1(0x20), va9d(0x20)
    0xaa4: vaa4(0x0) = CONST 
    0xaa6: vaa6 = SHA3 vaa4(0x0), vaa3(0x40)
    0xaa7: vaa7(0x0) = CONST 
    0xaaa: vaaa = SLOAD vaa6
    0xaac: vaac(0x100) = CONST 
    0xaaf: vaaf(0x1) = EXP vaac(0x100), vaa7(0x0)
    0xab1: vab1 = DIV vaaa, vaaf(0x1)
    0xab2: vab2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac7: vac7 = AND vab2(0xffffffffffffffffffffffffffffffffffffffff), vab1
    0xac8: vac8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadd: vadd = AND vac8(0xffffffffffffffffffffffffffffffffffffffff), vac7
    0xade: vade = EQ vadd, va66(0x0)
    0xae0: vae0 = ISZERO vade
    0xae1: vae1(0xb75) = CONST 
    0xae4: JUMPI vae1(0xb75), vae0

    Begin block 0xae5
    prev=[0xa65], succ=[0xb75]
    =================================
    0xae6: vae6 = CALLER 
    0xae7: vae7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafc: vafc = AND vae7(0xffffffffffffffffffffffffffffffffffffffff), vae6
    0xafd: vafd(0x8) = CONST 
    0xaff: vaff(0x0) = CONST 
    0xb01: vb01 = CALLER 
    0xb02: vb02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb17: vb17 = AND vb02(0xffffffffffffffffffffffffffffffffffffffff), vb01
    0xb18: vb18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2d: vb2d = AND vb18(0xffffffffffffffffffffffffffffffffffffffff), vb17
    0xb2f: MSTORE vaff(0x0), vb2d
    0xb30: vb30(0x20) = CONST 
    0xb32: vb32(0x20) = ADD vb30(0x20), vaff(0x0)
    0xb35: MSTORE vb32(0x20), vafd(0x8)
    0xb36: vb36(0x20) = CONST 
    0xb38: vb38(0x40) = ADD vb36(0x20), vb32(0x20)
    0xb39: vb39(0x0) = CONST 
    0xb3b: vb3b = SHA3 vb39(0x0), vb38(0x40)
    0xb3c: vb3c(0x0) = CONST 
    0xb3f: vb3f = SLOAD vb3b
    0xb41: vb41(0x100) = CONST 
    0xb44: vb44(0x1) = EXP vb41(0x100), vb3c(0x0)
    0xb46: vb46 = DIV vb3f, vb44(0x1)
    0xb47: vb47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5c: vb5c = AND vb47(0xffffffffffffffffffffffffffffffffffffffff), vb46
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72 = AND vb5d(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb73: vb73 = EQ vb72, vafc
    0xb74: vb74 = ISZERO vb73
    0x2600: v2600(0xb75) = CONST 
    0x2620: JUMP v2600(0xb75)

    Begin block 0xb75
    prev=[0xa65, 0xae5], succ=[0xb7b, 0xbf9]
    =================================
    0xb75_0x0: vb75_0 = PHI vade, vb74
    0xb76: vb76 = ISZERO vb75_0
    0xb77: vb77(0xbf9) = CONST 
    0xb7a: JUMPI vb77(0xbf9), vb76

    Begin block 0xb7b
    prev=[0xb75], succ=[0xbf9]
    =================================
    0xb7c: vb7c(0x8) = CONST 
    0xb7e: vb7e(0x0) = CONST 
    0xb80: vb80 = CALLER 
    0xb81: vb81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb96: vb96 = AND vb81(0xffffffffffffffffffffffffffffffffffffffff), vb80
    0xb97: vb97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbac: vbac = AND vb97(0xffffffffffffffffffffffffffffffffffffffff), vb96
    0xbae: MSTORE vb7e(0x0), vbac
    0xbaf: vbaf(0x20) = CONST 
    0xbb1: vbb1(0x20) = ADD vbaf(0x20), vb7e(0x0)
    0xbb4: MSTORE vbb1(0x20), vb7c(0x8)
    0xbb5: vbb5(0x20) = CONST 
    0xbb7: vbb7(0x40) = ADD vbb5(0x20), vbb1(0x20)
    0xbb8: vbb8(0x0) = CONST 
    0xbba: vbba = SHA3 vbb8(0x0), vbb7(0x40)
    0xbbb: vbbb(0x0) = CONST 
    0xbbd: vbbd(0x100) = CONST 
    0xbc0: vbc0(0x1) = EXP vbbd(0x100), vbbb(0x0)
    0xbc2: vbc2 = SLOAD vbba
    0xbc4: vbc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd9: vbd9(0xffffffffffffffffffffffffffffffffffffffff) = MUL vbc4(0xffffffffffffffffffffffffffffffffffffffff), vbc0(0x1)
    0xbda: vbda(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vbd9(0xffffffffffffffffffffffffffffffffffffffff)
    0xbdb: vbdb = AND vbda(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbc2
    0xbde: vbde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf3: vbf3 = AND vbde(0xffffffffffffffffffffffffffffffffffffffff), v374
    0xbf4: vbf4 = MUL vbf3, vbc0(0x1)
    0xbf5: vbf5 = OR vbf4, vbdb
    0xbf7: SSTORE vbba, vbf5
    0x3000: v3000(0xbf9) = CONST 
    0x3020: JUMP v3000(0xbf9)

    Begin block 0xbf9
    prev=[0xb75, 0xb7b], succ=[0xc01]
    =================================
    0xbfa: vbfa(0xc01) = CONST 
    0xbfd: vbfd(0xe9b) = CONST 
    0xc00: vc00_0 = CALLPRIVATE vbfd(0xe9b), vbfa(0xc01)

    Begin block 0xc01
    prev=[0xbf9], succ=[0xc0f]
    =================================
    0xc04: vc04(0xc0f) = CONST 
    0xc08: vc08(0x0) = CONST 
    0xc0a: vc0a = SLOAD vc08(0x0)
    0xc0b: vc0b(0x1278) = CONST 
    0xc0e: vc0e_0 = CALLPRIVATE vc0b(0x1278), vc0a, vc00_0, vc04(0xc0f)

    Begin block 0xc0f
    prev=[0xc01], succ=[0xc5a]
    =================================
    0xc12: vc12(0xc5a) = CONST 
    0xc15: vc15(0x5) = CONST 
    0xc17: vc17(0x0) = CONST 
    0xc19: vc19 = CALLER 
    0xc1a: vc1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2f: vc2f = AND vc1a(0xffffffffffffffffffffffffffffffffffffffff), vc19
    0xc30: vc30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc45: vc45 = AND vc30(0xffffffffffffffffffffffffffffffffffffffff), vc2f
    0xc47: MSTORE vc17(0x0), vc45
    0xc48: vc48(0x20) = CONST 
    0xc4a: vc4a(0x20) = ADD vc48(0x20), vc17(0x0)
    0xc4d: MSTORE vc4a(0x20), vc15(0x5)
    0xc4e: vc4e(0x20) = CONST 
    0xc50: vc50(0x40) = ADD vc4e(0x20), vc4a(0x20)
    0xc51: vc51(0x0) = CONST 
    0xc53: vc53 = SHA3 vc51(0x0), vc50(0x40)
    0xc54: vc54 = SLOAD vc53
    0xc56: vc56(0x125a) = CONST 
    0xc59: vc59_0 = CALLPRIVATE vc56(0x125a), vc0e_0, vc54, vc12(0xc5a)

    Begin block 0xc5a
    prev=[0xc0f], succ=[0xdd3]
    =================================
    0xc5b: vc5b(0x5) = CONST 
    0xc5d: vc5d(0x0) = CONST 
    0xc5f: vc5f = CALLER 
    0xc60: vc60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc75: vc75 = AND vc60(0xffffffffffffffffffffffffffffffffffffffff), vc5f
    0xc76: vc76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8b: vc8b = AND vc76(0xffffffffffffffffffffffffffffffffffffffff), vc75
    0xc8d: MSTORE vc5d(0x0), vc8b
    0xc8e: vc8e(0x20) = CONST 
    0xc90: vc90(0x20) = ADD vc8e(0x20), vc5d(0x0)
    0xc93: MSTORE vc90(0x20), vc5b(0x5)
    0xc94: vc94(0x20) = CONST 
    0xc96: vc96(0x40) = ADD vc94(0x20), vc90(0x20)
    0xc97: vc97(0x0) = CONST 
    0xc99: vc99 = SHA3 vc97(0x0), vc96(0x40)
    0xc9c: SSTORE vc99, vc59_0
    0xc9e: vc9e(0x0) = CONST 
    0xca0: vca0(0x6) = CONST 
    0xca2: vca2(0x0) = CONST 
    0xca4: vca4 = CALLER 
    0xca5: vca5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcba: vcba = AND vca5(0xffffffffffffffffffffffffffffffffffffffff), vca4
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd0: vcd0 = AND vcbb(0xffffffffffffffffffffffffffffffffffffffff), vcba
    0xcd2: MSTORE vca2(0x0), vcd0
    0xcd3: vcd3(0x20) = CONST 
    0xcd5: vcd5(0x20) = ADD vcd3(0x20), vca2(0x0)
    0xcd8: MSTORE vcd5(0x20), vca0(0x6)
    0xcd9: vcd9(0x20) = CONST 
    0xcdb: vcdb(0x40) = ADD vcd9(0x20), vcd5(0x20)
    0xcdc: vcdc(0x0) = CONST 
    0xcde: vcde = SHA3 vcdc(0x0), vcdb(0x40)
    0xce1: SSTORE vcde, vc9e(0x0)
    0xce3: vce3 = TIMESTAMP 
    0xce4: vce4(0x7) = CONST 
    0xce6: vce6(0x0) = CONST 
    0xce8: vce8 = CALLER 
    0xce9: vce9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfe: vcfe = AND vce9(0xffffffffffffffffffffffffffffffffffffffff), vce8
    0xcff: vcff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd14: vd14 = AND vcff(0xffffffffffffffffffffffffffffffffffffffff), vcfe
    0xd16: MSTORE vce6(0x0), vd14
    0xd17: vd17(0x20) = CONST 
    0xd19: vd19(0x20) = ADD vd17(0x20), vce6(0x0)
    0xd1c: MSTORE vd19(0x20), vce4(0x7)
    0xd1d: vd1d(0x20) = CONST 
    0xd1f: vd1f(0x40) = ADD vd1d(0x20), vd19(0x20)
    0xd20: vd20(0x0) = CONST 
    0xd22: vd22 = SHA3 vd20(0x0), vd1f(0x40)
    0xd25: SSTORE vd22, vce3
    0xd27: vd27(0xdd8) = CONST 
    0xd2a: vd2a(0x6) = CONST 
    0xd2c: vd2c(0x0) = CONST 
    0xd2e: vd2e(0x8) = CONST 
    0xd30: vd30(0x0) = CONST 
    0xd32: vd32 = CALLER 
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd48: vd48 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), vd32
    0xd49: vd49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5e: vd5e = AND vd49(0xffffffffffffffffffffffffffffffffffffffff), vd48
    0xd60: MSTORE vd30(0x0), vd5e
    0xd61: vd61(0x20) = CONST 
    0xd63: vd63(0x20) = ADD vd61(0x20), vd30(0x0)
    0xd66: MSTORE vd63(0x20), vd2e(0x8)
    0xd67: vd67(0x20) = CONST 
    0xd69: vd69(0x40) = ADD vd67(0x20), vd63(0x20)
    0xd6a: vd6a(0x0) = CONST 
    0xd6c: vd6c = SHA3 vd6a(0x0), vd69(0x40)
    0xd6d: vd6d(0x0) = CONST 
    0xd70: vd70 = SLOAD vd6c
    0xd72: vd72(0x100) = CONST 
    0xd75: vd75(0x1) = EXP vd72(0x100), vd6d(0x0)
    0xd77: vd77 = DIV vd70, vd75(0x1)
    0xd78: vd78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8d: vd8d = AND vd78(0xffffffffffffffffffffffffffffffffffffffff), vd77
    0xd8e: vd8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda3: vda3 = AND vd8e(0xffffffffffffffffffffffffffffffffffffffff), vd8d
    0xda4: vda4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb9: vdb9 = AND vda4(0xffffffffffffffffffffffffffffffffffffffff), vda3
    0xdbb: MSTORE vd2c(0x0), vdb9
    0xdbc: vdbc(0x20) = CONST 
    0xdbe: vdbe(0x20) = ADD vdbc(0x20), vd2c(0x0)
    0xdc1: MSTORE vdbe(0x20), vd2a(0x6)
    0xdc2: vdc2(0x20) = CONST 
    0xdc4: vdc4(0x40) = ADD vdc2(0x20), vdbe(0x20)
    0xdc5: vdc5(0x0) = CONST 
    0xdc7: vdc7 = SHA3 vdc5(0x0), vdc4(0x40)
    0xdc8: vdc8 = SLOAD vdc7
    0xdc9: vdc9(0xdd3) = CONST 
    0xdcd: vdcd(0x5) = CONST 
    0xdcf: vdcf(0x1278) = CONST 
    0xdd2: vdd2_0 = CALLPRIVATE vdcf(0x1278), vdcd(0x5), vc00_0, vdc9(0xdd3)

    Begin block 0xdd3
    prev=[0xc5a], succ=[0xdd8]
    =================================
    0xdd4: vdd4(0x125a) = CONST 
    0xdd7: vdd7_0 = CALLPRIVATE vdd4(0x125a), vdd2_0, vdc8, vd27(0xdd8)

    Begin block 0xdd8
    prev=[0xdd3], succ=[0xe8b]
    =================================
    0xdd9: vdd9(0x6) = CONST 
    0xddb: vddb(0x0) = CONST 
    0xddd: vddd(0x8) = CONST 
    0xddf: vddf(0x0) = CONST 
    0xde1: vde1 = CALLER 
    0xde2: vde2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf7: vdf7 = AND vde2(0xffffffffffffffffffffffffffffffffffffffff), vde1
    0xdf8: vdf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0d: ve0d = AND vdf8(0xffffffffffffffffffffffffffffffffffffffff), vdf7
    0xe0f: MSTORE vddf(0x0), ve0d
    0xe10: ve10(0x20) = CONST 
    0xe12: ve12(0x20) = ADD ve10(0x20), vddf(0x0)
    0xe15: MSTORE ve12(0x20), vddd(0x8)
    0xe16: ve16(0x20) = CONST 
    0xe18: ve18(0x40) = ADD ve16(0x20), ve12(0x20)
    0xe19: ve19(0x0) = CONST 
    0xe1b: ve1b = SHA3 ve19(0x0), ve18(0x40)
    0xe1c: ve1c(0x0) = CONST 
    0xe1f: ve1f = SLOAD ve1b
    0xe21: ve21(0x100) = CONST 
    0xe24: ve24(0x1) = EXP ve21(0x100), ve1c(0x0)
    0xe26: ve26 = DIV ve1f, ve24(0x1)
    0xe27: ve27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3c: ve3c = AND ve27(0xffffffffffffffffffffffffffffffffffffffff), ve26
    0xe3d: ve3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe52: ve52 = AND ve3d(0xffffffffffffffffffffffffffffffffffffffff), ve3c
    0xe53: ve53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe68: ve68 = AND ve53(0xffffffffffffffffffffffffffffffffffffffff), ve52
    0xe6a: MSTORE vddb(0x0), ve68
    0xe6b: ve6b(0x20) = CONST 
    0xe6d: ve6d(0x20) = ADD ve6b(0x20), vddb(0x0)
    0xe70: MSTORE ve6d(0x20), vdd9(0x6)
    0xe71: ve71(0x20) = CONST 
    0xe73: ve73(0x40) = ADD ve71(0x20), ve6d(0x20)
    0xe74: ve74(0x0) = CONST 
    0xe76: ve76 = SHA3 ve74(0x0), ve73(0x40)
    0xe79: SSTORE ve76, vdd7_0
    0xe7b: ve7b(0xe90) = CONST 
    0xe7e: ve7e(0x9) = CONST 
    0xe80: ve80 = SLOAD ve7e(0x9)
    0xe81: ve81(0xe8b) = CONST 
    0xe85: ve85(0xa) = CONST 
    0xe87: ve87(0x1278) = CONST 
    0xe8a: ve8a_0 = CALLPRIVATE ve87(0x1278), ve85(0xa), vc00_0, ve81(0xe8b)

    Begin block 0xe8b
    prev=[0xdd8], succ=[0xe90]
    =================================
    0xe8c: ve8c(0x125a) = CONST 
    0xe8f: ve8f_0 = CALLPRIVATE ve8c(0x125a), ve8a_0, ve80, ve7b(0xe90)

    Begin block 0xe90
    prev=[0xe8b], succ=[0x384]
    =================================
    0xe91: ve91(0x9) = CONST 
    0xe95: SSTORE ve91(0x9), ve8f_0
    0xe9a: JUMP v351(0x384)

    Begin block 0x384
    prev=[0xe90], succ=[]
    =================================
    0x385: STOP 

}

function getMyEggs()() public {
    Begin block 0x386
    prev=[], succ=[0x38e, 0x392]
    =================================
    0x387: v387 = CALLVALUE 
    0x389: v389 = ISZERO v387
    0x38a: v38a(0x392) = CONST 
    0x38d: JUMPI v38a(0x392), v389

    Begin block 0x38e
    prev=[0x386], succ=[]
    =================================
    0x38e: v38e(0x0) = CONST 
    0x391: REVERT v38e(0x0), v38e(0x0)

    Begin block 0x392
    prev=[0x386], succ=[0x39b]
    =================================
    0x394: v394(0x39b) = CONST 
    0x397: v397(0xe9b) = CONST 
    0x39a: v39a_0 = CALLPRIVATE v397(0xe9b), v394(0x39b)

    Begin block 0x39b
    prev=[0x392], succ=[]
    =================================
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a2: MSTORE v39e, v39a_0
    0x3a3: v3a3(0x20) = CONST 
    0x3a5: v3a5 = ADD v3a3(0x20), v39e
    0x3a9: v3a9(0x40) = CONST 
    0x3ab: v3ab = MLOAD v3a9(0x40)
    0x3ae: v3ae = SUB v3a5, v3ab
    0x3b0: RETURN v3ab, v3ae

}

function lastHatch(address)() public {
    Begin block 0x3b1
    prev=[], succ=[0x3b9, 0x3bd]
    =================================
    0x3b2: v3b2 = CALLVALUE 
    0x3b4: v3b4 = ISZERO v3b2
    0x3b5: v3b5(0x3bd) = CONST 
    0x3b8: JUMPI v3b5(0x3bd), v3b4

    Begin block 0x3b9
    prev=[0x3b1], succ=[]
    =================================
    0x3b9: v3b9(0x0) = CONST 
    0x3bc: REVERT v3b9(0x0), v3b9(0x0)

    Begin block 0x3bd
    prev=[0x3b1], succ=[0xef3]
    =================================
    0x3bf: v3bf(0x3f2) = CONST 
    0x3c2: v3c2(0x4) = CONST 
    0x3c5: v3c5 = CALLDATASIZE 
    0x3c6: v3c6 = SUB v3c5, v3c2(0x4)
    0x3c8: v3c8 = ADD v3c2(0x4), v3c6
    0x3cc: v3cc = CALLDATALOAD v3c2(0x4)
    0x3cd: v3cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e2: v3e2 = AND v3cd(0xffffffffffffffffffffffffffffffffffffffff), v3cc
    0x3e4: v3e4(0x20) = CONST 
    0x3e6: v3e6(0x24) = ADD v3e4(0x20), v3c2(0x4)
    0x3ee: v3ee(0xef3) = CONST 
    0x3f1: JUMP v3ee(0xef3)

    Begin block 0xef3
    prev=[0x3bd], succ=[0x3f2]
    =================================
    0xef4: vef4(0x7) = CONST 
    0xef6: vef6(0x20) = CONST 
    0xef8: MSTORE vef6(0x20), vef4(0x7)
    0xefa: vefa(0x0) = CONST 
    0xefc: MSTORE vefa(0x0), v3e2
    0xefd: vefd(0x40) = CONST 
    0xeff: veff(0x0) = CONST 
    0xf01: vf01 = SHA3 veff(0x0), vefd(0x40)
    0xf02: vf02(0x0) = CONST 
    0xf08: vf08 = SLOAD vf01
    0xf0a: JUMP v3bf(0x3f2)

    Begin block 0x3f2
    prev=[0xef3], succ=[]
    =================================
    0x3f3: v3f3(0x40) = CONST 
    0x3f5: v3f5 = MLOAD v3f3(0x40)
    0x3f9: MSTORE v3f5, vf08
    0x3fa: v3fa(0x20) = CONST 
    0x3fc: v3fc = ADD v3fa(0x20), v3f5
    0x400: v400(0x40) = CONST 
    0x402: v402 = MLOAD v400(0x40)
    0x405: v405 = SUB v3fc, v402
    0x407: RETURN v402, v405

}

function buyEggs()() public {
    Begin block 0x408
    prev=[], succ=[0xf0b]
    =================================
    0x409: v409(0x410) = CONST 
    0x40c: v40c(0xf0b) = CONST 
    0x40f: JUMP v40c(0xf0b)

    Begin block 0xf0b
    prev=[0x408], succ=[0xf24, 0xf28]
    =================================
    0xf0c: vf0c(0x0) = CONST 
    0xf0e: vf0e(0x4) = CONST 
    0xf10: vf10(0x0) = CONST 
    0xf13: vf13 = SLOAD vf0e(0x4)
    0xf15: vf15(0x100) = CONST 
    0xf18: vf18(0x1) = EXP vf15(0x100), vf10(0x0)
    0xf1a: vf1a = DIV vf13, vf18(0x1)
    0xf1b: vf1b(0xff) = CONST 
    0xf1d: vf1d = AND vf1b(0xff), vf1a
    0xf1e: vf1e = ISZERO vf1d
    0xf1f: vf1f = ISZERO vf1e
    0xf20: vf20(0xf28) = CONST 
    0xf23: JUMPI vf20(0xf28), vf1f

    Begin block 0xf24
    prev=[0xf0b], succ=[]
    =================================
    0xf24: vf24(0x0) = CONST 
    0xf27: REVERT vf24(0x0), vf24(0x0)

    Begin block 0xf28
    prev=[0xf0b], succ=[0xf4d]
    =================================
    0xf29: vf29(0xf52) = CONST 
    0xf2c: vf2c = CALLVALUE 
    0xf2d: vf2d(0xf4d) = CONST 
    0xf30: vf30 = ADDRESS 
    0xf31: vf31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf46: vf46 = AND vf31(0xffffffffffffffffffffffffffffffffffffffff), vf30
    0xf47: vf47 = BALANCE vf46
    0xf48: vf48 = CALLVALUE 
    0xf49: vf49(0x1293) = CONST 
    0xf4c: vf4c_0 = CALLPRIVATE vf49(0x1293), vf48, vf47, vf2d(0xf4d)

    Begin block 0xf4d
    prev=[0xf28], succ=[0xf52]
    =================================
    0xf4e: vf4e(0x83d) = CONST 
    0xf51: vf51_0 = CALLPRIVATE vf4e(0x83d), vf4c_0, vf2c, vf29(0xf52)

    Begin block 0xf52
    prev=[0xf4d], succ=[0xf61]
    =================================
    0xf55: vf55(0xf66) = CONST 
    0xf59: vf59(0xf61) = CONST 
    0xf5d: vf5d(0xa29) = CONST 
    0xf60: vf60_0 = CALLPRIVATE vf5d(0xa29), vf51_0, vf59(0xf61)

    Begin block 0xf61
    prev=[0xf52], succ=[0xf66]
    =================================
    0xf62: vf62(0x1293) = CONST 
    0xf65: vf65_0 = CALLPRIVATE vf62(0x1293), vf60_0, vf51_0, vf55(0xf66)

    Begin block 0xf66
    prev=[0xf61], succ=[0xfad]
    =================================
    0xf69: vf69(0x4) = CONST 
    0xf6b: vf6b(0x1) = CONST 
    0xf6e: vf6e = SLOAD vf69(0x4)
    0xf70: vf70(0x100) = CONST 
    0xf73: vf73(0x100) = EXP vf70(0x100), vf6b(0x1)
    0xf75: vf75 = DIV vf6e, vf73(0x100)
    0xf76: vf76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8b: vf8b = AND vf76(0xffffffffffffffffffffffffffffffffffffffff), vf75
    0xf8c: vf8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa1: vfa1 = AND vf8c(0xffffffffffffffffffffffffffffffffffffffff), vf8b
    0xfa2: vfa2(0x8fc) = CONST 
    0xfa5: vfa5(0xfad) = CONST 
    0xfa8: vfa8 = CALLVALUE 
    0xfa9: vfa9(0xa29) = CONST 
    0xfac: vfac_0 = CALLPRIVATE vfa9(0xa29), vfa8, vfa5(0xfad)

    Begin block 0xfad
    prev=[0xf66], succ=[0xfcf, 0xfd8]
    =================================
    0xfb0: vfb0 = ISZERO vfac_0
    0xfb1: vfb1 = MUL vfb0, vfa2(0x8fc)
    0xfb3: vfb3(0x40) = CONST 
    0xfb5: vfb5 = MLOAD vfb3(0x40)
    0xfb6: vfb6(0x0) = CONST 
    0xfb8: vfb8(0x40) = CONST 
    0xfba: vfba = MLOAD vfb8(0x40)
    0xfbd: vfbd = SUB vfb5, vfba
    0xfc2: vfc2 = CALL vfb1, vfa1, vfac_0, vfba, vfbd, vfba, vfb6(0x0)
    0xfc8: vfc8 = ISZERO vfc2
    0xfca: vfca = ISZERO vfc8
    0xfcb: vfcb(0xfd8) = CONST 
    0xfce: JUMPI vfcb(0xfd8), vfca

    Begin block 0xfcf
    prev=[0xfad], succ=[]
    =================================
    0xfcf: vfcf = RETURNDATASIZE 
    0xfd0: vfd0(0x0) = CONST 
    0xfd3: RETURNDATACOPY vfd0(0x0), vfd0(0x0), vfcf
    0xfd4: vfd4 = RETURNDATASIZE 
    0xfd5: vfd5(0x0) = CONST 
    0xfd7: REVERT vfd5(0x0), vfd4

    Begin block 0xfd8
    prev=[0xfad], succ=[0x1022]
    =================================
    0xfda: vfda(0x1022) = CONST 
    0xfdd: vfdd(0x6) = CONST 
    0xfdf: vfdf(0x0) = CONST 
    0xfe1: vfe1 = CALLER 
    0xfe2: vfe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff7: vff7 = AND vfe2(0xffffffffffffffffffffffffffffffffffffffff), vfe1
    0xff8: vff8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100d: v100d = AND vff8(0xffffffffffffffffffffffffffffffffffffffff), vff7
    0x100f: MSTORE vfdf(0x0), v100d
    0x1010: v1010(0x20) = CONST 
    0x1012: v1012(0x20) = ADD v1010(0x20), vfdf(0x0)
    0x1015: MSTORE v1012(0x20), vfdd(0x6)
    0x1016: v1016(0x20) = CONST 
    0x1018: v1018(0x40) = ADD v1016(0x20), v1012(0x20)
    0x1019: v1019(0x0) = CONST 
    0x101b: v101b = SHA3 v1019(0x0), v1018(0x40)
    0x101c: v101c = SLOAD v101b
    0x101e: v101e(0x125a) = CONST 
    0x1021: v1021_0 = CALLPRIVATE v101e(0x125a), vf65_0, v101c, vfda(0x1022)

    Begin block 0x1022
    prev=[0xfd8], succ=[0x410]
    =================================
    0x1023: v1023(0x6) = CONST 
    0x1025: v1025(0x0) = CONST 
    0x1027: v1027 = CALLER 
    0x1028: v1028(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103d: v103d = AND v1028(0xffffffffffffffffffffffffffffffffffffffff), v1027
    0x103e: v103e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1053: v1053 = AND v103e(0xffffffffffffffffffffffffffffffffffffffff), v103d
    0x1055: MSTORE v1025(0x0), v1053
    0x1056: v1056(0x20) = CONST 
    0x1058: v1058(0x20) = ADD v1056(0x20), v1025(0x0)
    0x105b: MSTORE v1058(0x20), v1023(0x6)
    0x105c: v105c(0x20) = CONST 
    0x105e: v105e(0x40) = ADD v105c(0x20), v1058(0x20)
    0x105f: v105f(0x0) = CONST 
    0x1061: v1061 = SHA3 v105f(0x0), v105e(0x40)
    0x1064: SSTORE v1061, v1021_0
    0x1067: JUMP v409(0x410)

    Begin block 0x410
    prev=[0x1022], succ=[]
    =================================
    0x411: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x412
    prev=[], succ=[0x41a, 0x41e]
    =================================
    0x413: v413 = CALLVALUE 
    0x415: v415 = ISZERO v413
    0x416: v416(0x41e) = CONST 
    0x419: JUMPI v416(0x41e), v415

    Begin block 0x41a
    prev=[0x412], succ=[]
    =================================
    0x41a: v41a(0x0) = CONST 
    0x41d: REVERT v41a(0x0), v41a(0x0)

    Begin block 0x41e
    prev=[0x412], succ=[0x1068]
    =================================
    0x420: v420(0x453) = CONST 
    0x423: v423(0x4) = CONST 
    0x426: v426 = CALLDATASIZE 
    0x427: v427 = SUB v426, v423(0x4)
    0x429: v429 = ADD v423(0x4), v427
    0x42d: v42d = CALLDATALOAD v423(0x4)
    0x42e: v42e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x443: v443 = AND v42e(0xffffffffffffffffffffffffffffffffffffffff), v42d
    0x445: v445(0x20) = CONST 
    0x447: v447(0x24) = ADD v445(0x20), v423(0x4)
    0x44f: v44f(0x1068) = CONST 
    0x452: JUMP v44f(0x1068)

    Begin block 0x1068
    prev=[0x41e], succ=[0x453]
    =================================
    0x1069: v1069(0x6) = CONST 
    0x106b: v106b(0x20) = CONST 
    0x106d: MSTORE v106b(0x20), v1069(0x6)
    0x106f: v106f(0x0) = CONST 
    0x1071: MSTORE v106f(0x0), v443
    0x1072: v1072(0x40) = CONST 
    0x1074: v1074(0x0) = CONST 
    0x1076: v1076 = SHA3 v1074(0x0), v1072(0x40)
    0x1077: v1077(0x0) = CONST 
    0x107d: v107d = SLOAD v1076
    0x107f: JUMP v420(0x453)

    Begin block 0x453
    prev=[0x1068], succ=[]
    =================================
    0x454: v454(0x40) = CONST 
    0x456: v456 = MLOAD v454(0x40)
    0x45a: MSTORE v456, v107d
    0x45b: v45b(0x20) = CONST 
    0x45d: v45d = ADD v45b(0x20), v456
    0x461: v461(0x40) = CONST 
    0x463: v463 = MLOAD v461(0x40)
    0x466: v466 = SUB v45d, v463
    0x468: RETURN v463, v466

}

function EGGS_TO_HATCH_1SHRIMP()() public {
    Begin block 0x469
    prev=[], succ=[0x471, 0x475]
    =================================
    0x46a: v46a = CALLVALUE 
    0x46c: v46c = ISZERO v46a
    0x46d: v46d(0x475) = CONST 
    0x470: JUMPI v46d(0x475), v46c

    Begin block 0x471
    prev=[0x469], succ=[]
    =================================
    0x471: v471(0x0) = CONST 
    0x474: REVERT v471(0x0), v471(0x0)

    Begin block 0x475
    prev=[0x469], succ=[0x1080]
    =================================
    0x477: v477(0x47e) = CONST 
    0x47a: v47a(0x1080) = CONST 
    0x47d: JUMP v47a(0x1080)

    Begin block 0x1080
    prev=[0x475], succ=[0x47e]
    =================================
    0x1081: v1081(0x0) = CONST 
    0x1083: v1083 = SLOAD v1081(0x0)
    0x1085: JUMP v477(0x47e)

    Begin block 0x47e
    prev=[0x1080], succ=[]
    =================================
    0x47f: v47f(0x40) = CONST 
    0x481: v481 = MLOAD v47f(0x40)
    0x485: MSTORE v481, v1083
    0x486: v486(0x20) = CONST 
    0x488: v488 = ADD v486(0x20), v481
    0x48c: v48c(0x40) = CONST 
    0x48e: v48e = MLOAD v48c(0x40)
    0x491: v491 = SUB v488, v48e
    0x493: RETURN v48e, v491

}

function hatcheryShrimp(address)() public {
    Begin block 0x494
    prev=[], succ=[0x49c, 0x4a0]
    =================================
    0x495: v495 = CALLVALUE 
    0x497: v497 = ISZERO v495
    0x498: v498(0x4a0) = CONST 
    0x49b: JUMPI v498(0x4a0), v497

    Begin block 0x49c
    prev=[0x494], succ=[]
    =================================
    0x49c: v49c(0x0) = CONST 
    0x49f: REVERT v49c(0x0), v49c(0x0)

    Begin block 0x4a0
    prev=[0x494], succ=[0x1086]
    =================================
    0x4a2: v4a2(0x4d5) = CONST 
    0x4a5: v4a5(0x4) = CONST 
    0x4a8: v4a8 = CALLDATASIZE 
    0x4a9: v4a9 = SUB v4a8, v4a5(0x4)
    0x4ab: v4ab = ADD v4a5(0x4), v4a9
    0x4af: v4af = CALLDATALOAD v4a5(0x4)
    0x4b0: v4b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c5: v4c5 = AND v4b0(0xffffffffffffffffffffffffffffffffffffffff), v4af
    0x4c7: v4c7(0x20) = CONST 
    0x4c9: v4c9(0x24) = ADD v4c7(0x20), v4a5(0x4)
    0x4d1: v4d1(0x1086) = CONST 
    0x4d4: JUMP v4d1(0x1086)

    Begin block 0x1086
    prev=[0x4a0], succ=[0x4d5]
    =================================
    0x1087: v1087(0x5) = CONST 
    0x1089: v1089(0x20) = CONST 
    0x108b: MSTORE v1089(0x20), v1087(0x5)
    0x108d: v108d(0x0) = CONST 
    0x108f: MSTORE v108d(0x0), v4c5
    0x1090: v1090(0x40) = CONST 
    0x1092: v1092(0x0) = CONST 
    0x1094: v1094 = SHA3 v1092(0x0), v1090(0x40)
    0x1095: v1095(0x0) = CONST 
    0x109b: v109b = SLOAD v1094
    0x109d: JUMP v4a2(0x4d5)

    Begin block 0x4d5
    prev=[0x1086], succ=[]
    =================================
    0x4d6: v4d6(0x40) = CONST 
    0x4d8: v4d8 = MLOAD v4d6(0x40)
    0x4dc: MSTORE v4d8, v109b
    0x4dd: v4dd(0x20) = CONST 
    0x4df: v4df = ADD v4dd(0x20), v4d8
    0x4e3: v4e3(0x40) = CONST 
    0x4e5: v4e5 = MLOAD v4e3(0x40)
    0x4e8: v4e8 = SUB v4df, v4e5
    0x4ea: RETURN v4e5, v4e8

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x4eb
    prev=[], succ=[0x4f3, 0x4f7]
    =================================
    0x4ec: v4ec = CALLVALUE 
    0x4ee: v4ee = ISZERO v4ec
    0x4ef: v4ef(0x4f7) = CONST 
    0x4f2: JUMPI v4ef(0x4f7), v4ee

    Begin block 0x4f3
    prev=[0x4eb], succ=[]
    =================================
    0x4f3: v4f3(0x0) = CONST 
    0x4f6: REVERT v4f3(0x0), v4f3(0x0)

    Begin block 0x4f7
    prev=[0x4eb], succ=[0x516]
    =================================
    0x4f9: v4f9(0x516) = CONST 
    0x4fc: v4fc(0x4) = CONST 
    0x4ff: v4ff = CALLDATASIZE 
    0x500: v500 = SUB v4ff, v4fc(0x4)
    0x502: v502 = ADD v4fc(0x4), v500
    0x506: v506 = CALLDATALOAD v4fc(0x4)
    0x508: v508(0x20) = CONST 
    0x50a: v50a(0x24) = ADD v508(0x20), v4fc(0x4)
    0x512: v512(0x109e) = CONST 
    0x515: v515_0 = CALLPRIVATE v512(0x109e), v506, v4f9(0x516)

    Begin block 0x516
    prev=[0x4f7], succ=[]
    =================================
    0x517: v517(0x40) = CONST 
    0x519: v519 = MLOAD v517(0x40)
    0x51d: MSTORE v519, v515_0
    0x51e: v51e(0x20) = CONST 
    0x520: v520 = ADD v51e(0x20), v519
    0x524: v524(0x40) = CONST 
    0x526: v526 = MLOAD v524(0x40)
    0x529: v529 = SUB v520, v526
    0x52b: RETURN v526, v529

}

function calculateEggSell(uint256)() public {
    Begin block 0x52c
    prev=[], succ=[0x534, 0x538]
    =================================
    0x52d: v52d = CALLVALUE 
    0x52f: v52f = ISZERO v52d
    0x530: v530(0x538) = CONST 
    0x533: JUMPI v530(0x538), v52f

    Begin block 0x534
    prev=[0x52c], succ=[]
    =================================
    0x534: v534(0x0) = CONST 
    0x537: REVERT v534(0x0), v534(0x0)

    Begin block 0x538
    prev=[0x52c], succ=[0x557]
    =================================
    0x53a: v53a(0x557) = CONST 
    0x53d: v53d(0x4) = CONST 
    0x540: v540 = CALLDATASIZE 
    0x541: v541 = SUB v540, v53d(0x4)
    0x543: v543 = ADD v53d(0x4), v541
    0x547: v547 = CALLDATALOAD v53d(0x4)
    0x549: v549(0x20) = CONST 
    0x54b: v54b(0x24) = ADD v549(0x20), v53d(0x4)
    0x553: v553(0x10c8) = CONST 
    0x556: v556_0 = CALLPRIVATE v553(0x10c8), v547, v53a(0x557)

    Begin block 0x557
    prev=[0x538], succ=[]
    =================================
    0x558: v558(0x40) = CONST 
    0x55a: v55a = MLOAD v558(0x40)
    0x55e: MSTORE v55a, v556_0
    0x55f: v55f(0x20) = CONST 
    0x561: v561 = ADD v55f(0x20), v55a
    0x565: v565(0x40) = CONST 
    0x567: v567 = MLOAD v565(0x40)
    0x56a: v56a = SUB v561, v567
    0x56c: RETURN v567, v56a

}

function referrals(address)() public {
    Begin block 0x56d
    prev=[], succ=[0x575, 0x579]
    =================================
    0x56e: v56e = CALLVALUE 
    0x570: v570 = ISZERO v56e
    0x571: v571(0x579) = CONST 
    0x574: JUMPI v571(0x579), v570

    Begin block 0x575
    prev=[0x56d], succ=[]
    =================================
    0x575: v575(0x0) = CONST 
    0x578: REVERT v575(0x0), v575(0x0)

    Begin block 0x579
    prev=[0x56d], succ=[0x10f5]
    =================================
    0x57b: v57b(0x5ae) = CONST 
    0x57e: v57e(0x4) = CONST 
    0x581: v581 = CALLDATASIZE 
    0x582: v582 = SUB v581, v57e(0x4)
    0x584: v584 = ADD v57e(0x4), v582
    0x588: v588 = CALLDATALOAD v57e(0x4)
    0x589: v589(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59e: v59e = AND v589(0xffffffffffffffffffffffffffffffffffffffff), v588
    0x5a0: v5a0(0x20) = CONST 
    0x5a2: v5a2(0x24) = ADD v5a0(0x20), v57e(0x4)
    0x5aa: v5aa(0x10f5) = CONST 
    0x5ad: JUMP v5aa(0x10f5)

    Begin block 0x10f5
    prev=[0x579], succ=[0x5ae]
    =================================
    0x10f6: v10f6(0x8) = CONST 
    0x10f8: v10f8(0x20) = CONST 
    0x10fa: MSTORE v10f8(0x20), v10f6(0x8)
    0x10fc: v10fc(0x0) = CONST 
    0x10fe: MSTORE v10fc(0x0), v59e
    0x10ff: v10ff(0x40) = CONST 
    0x1101: v1101(0x0) = CONST 
    0x1103: v1103 = SHA3 v1101(0x0), v10ff(0x40)
    0x1104: v1104(0x0) = CONST 
    0x1108: v1108 = SLOAD v1103
    0x110a: v110a(0x100) = CONST 
    0x110d: v110d(0x1) = EXP v110a(0x100), v1104(0x0)
    0x110f: v110f = DIV v1108, v110d(0x1)
    0x1110: v1110(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1125: v1125 = AND v1110(0xffffffffffffffffffffffffffffffffffffffff), v110f
    0x1127: JUMP v57b(0x5ae)

    Begin block 0x5ae
    prev=[0x10f5], succ=[]
    =================================
    0x5af: v5af(0x40) = CONST 
    0x5b1: v5b1 = MLOAD v5af(0x40)
    0x5b4: v5b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c9: v5c9 = AND v5b4(0xffffffffffffffffffffffffffffffffffffffff), v1125
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5df: v5df = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5e1: MSTORE v5b1, v5df
    0x5e2: v5e2(0x20) = CONST 
    0x5e4: v5e4 = ADD v5e2(0x20), v5b1
    0x5e8: v5e8(0x40) = CONST 
    0x5ea: v5ea = MLOAD v5e8(0x40)
    0x5ed: v5ed = SUB v5e4, v5ea
    0x5ef: RETURN v5ea, v5ed

}

function getMyShrimp()() public {
    Begin block 0x5f0
    prev=[], succ=[0x5f8, 0x5fc]
    =================================
    0x5f1: v5f1 = CALLVALUE 
    0x5f3: v5f3 = ISZERO v5f1
    0x5f4: v5f4(0x5fc) = CONST 
    0x5f7: JUMPI v5f4(0x5fc), v5f3

    Begin block 0x5f8
    prev=[0x5f0], succ=[]
    =================================
    0x5f8: v5f8(0x0) = CONST 
    0x5fb: REVERT v5f8(0x0), v5f8(0x0)

    Begin block 0x5fc
    prev=[0x5f0], succ=[0x1128]
    =================================
    0x5fe: v5fe(0x605) = CONST 
    0x601: v601(0x1128) = CONST 
    0x604: JUMP v601(0x1128)

    Begin block 0x1128
    prev=[0x5fc], succ=[0x605]
    =================================
    0x1129: v1129(0x0) = CONST 
    0x112b: v112b(0x5) = CONST 
    0x112d: v112d(0x0) = CONST 
    0x112f: v112f = CALLER 
    0x1130: v1130(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1145: v1145 = AND v1130(0xffffffffffffffffffffffffffffffffffffffff), v112f
    0x1146: v1146(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x115b: v115b = AND v1146(0xffffffffffffffffffffffffffffffffffffffff), v1145
    0x115d: MSTORE v112d(0x0), v115b
    0x115e: v115e(0x20) = CONST 
    0x1160: v1160(0x20) = ADD v115e(0x20), v112d(0x0)
    0x1163: MSTORE v1160(0x20), v112b(0x5)
    0x1164: v1164(0x20) = CONST 
    0x1166: v1166(0x40) = ADD v1164(0x20), v1160(0x20)
    0x1167: v1167(0x0) = CONST 
    0x1169: v1169 = SHA3 v1167(0x0), v1166(0x40)
    0x116a: v116a = SLOAD v1169
    0x116e: JUMP v5fe(0x605)

    Begin block 0x605
    prev=[0x1128], succ=[]
    =================================
    0x606: v606(0x40) = CONST 
    0x608: v608 = MLOAD v606(0x40)
    0x60c: MSTORE v608, v116a
    0x60d: v60d(0x20) = CONST 
    0x60f: v60f = ADD v60d(0x20), v608
    0x613: v613(0x40) = CONST 
    0x615: v615 = MLOAD v613(0x40)
    0x618: v618 = SUB v60f, v615
    0x61a: RETURN v615, v618

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x61b
    prev=[], succ=[0x623, 0x627]
    =================================
    0x61c: v61c = CALLVALUE 
    0x61e: v61e = ISZERO v61c
    0x61f: v61f(0x627) = CONST 
    0x622: JUMPI v61f(0x627), v61e

    Begin block 0x623
    prev=[0x61b], succ=[]
    =================================
    0x623: v623(0x0) = CONST 
    0x626: REVERT v623(0x0), v623(0x0)

    Begin block 0x627
    prev=[0x61b], succ=[0x65c]
    =================================
    0x629: v629(0x65c) = CONST 
    0x62c: v62c(0x4) = CONST 
    0x62f: v62f = CALLDATASIZE 
    0x630: v630 = SUB v62f, v62c(0x4)
    0x632: v632 = ADD v62c(0x4), v630
    0x636: v636 = CALLDATALOAD v62c(0x4)
    0x637: v637(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64c: v64c = AND v637(0xffffffffffffffffffffffffffffffffffffffff), v636
    0x64e: v64e(0x20) = CONST 
    0x650: v650(0x24) = ADD v64e(0x20), v62c(0x4)
    0x658: v658(0x116f) = CONST 
    0x65b: v65b_0 = CALLPRIVATE v658(0x116f), v64c, v629(0x65c)

    Begin block 0x65c
    prev=[0x627], succ=[]
    =================================
    0x65d: v65d(0x40) = CONST 
    0x65f: v65f = MLOAD v65d(0x40)
    0x663: MSTORE v65f, v65b_0
    0x664: v664(0x20) = CONST 
    0x666: v666 = ADD v664(0x20), v65f
    0x66a: v66a(0x40) = CONST 
    0x66c: v66c = MLOAD v66a(0x40)
    0x66f: v66f = SUB v666, v66c
    0x671: RETURN v66c, v66f

}

function STARTING_SHRIMP()() public {
    Begin block 0x672
    prev=[], succ=[0x67a, 0x67e]
    =================================
    0x673: v673 = CALLVALUE 
    0x675: v675 = ISZERO v673
    0x676: v676(0x67e) = CONST 
    0x679: JUMPI v676(0x67e), v675

    Begin block 0x67a
    prev=[0x672], succ=[]
    =================================
    0x67a: v67a(0x0) = CONST 
    0x67d: REVERT v67a(0x0), v67a(0x0)

    Begin block 0x67e
    prev=[0x672], succ=[0x1219]
    =================================
    0x680: v680(0x687) = CONST 
    0x683: v683(0x1219) = CONST 
    0x686: JUMP v683(0x1219)

    Begin block 0x1219
    prev=[0x67e], succ=[0x687]
    =================================
    0x121a: v121a(0x1) = CONST 
    0x121c: v121c = SLOAD v121a(0x1)
    0x121e: JUMP v680(0x687)

    Begin block 0x687
    prev=[0x1219], succ=[]
    =================================
    0x688: v688(0x40) = CONST 
    0x68a: v68a = MLOAD v688(0x40)
    0x68e: MSTORE v68a, v121c
    0x68f: v68f(0x20) = CONST 
    0x691: v691 = ADD v68f(0x20), v68a
    0x695: v695(0x40) = CONST 
    0x697: v697 = MLOAD v695(0x40)
    0x69a: v69a = SUB v691, v697
    0x69c: RETURN v697, v69a

}

function 0x6f5(v6f5arg0, v6f5arg1, v6f5arg2, v6f5arg3) private {
    Begin block 0x6f5
    prev=[], succ=[0x706]
    =================================
    0x6f6: v6f6(0x0) = CONST 
    0x6f8: v6f8(0x73f) = CONST 
    0x6fb: v6fb(0x706) = CONST 
    0x6fe: v6fe(0x2) = CONST 
    0x700: v700 = SLOAD v6fe(0x2)
    0x702: v702(0x121f) = CONST 
    0x705: v705_0 = CALLPRIVATE v702(0x121f), v6f5arg0, v700, v6fb(0x706)

    Begin block 0x706
    prev=[0x6f5], succ=[0x71e]
    =================================
    0x707: v707(0x73a) = CONST 
    0x70a: v70a(0x3) = CONST 
    0x70c: v70c = SLOAD v70a(0x3)
    0x70d: v70d(0x735) = CONST 
    0x710: v710(0x72f) = CONST 
    0x713: v713(0x71e) = CONST 
    0x716: v716(0x2) = CONST 
    0x718: v718 = SLOAD v716(0x2)
    0x71a: v71a(0x121f) = CONST 
    0x71d: v71d_0 = CALLPRIVATE v71a(0x121f), v6f5arg1, v718, v713(0x71e)

    Begin block 0x71e
    prev=[0x706], succ=[0x72a]
    =================================
    0x71f: v71f(0x72a) = CONST 
    0x722: v722(0x3) = CONST 
    0x724: v724 = SLOAD v722(0x3)
    0x726: v726(0x121f) = CONST 
    0x729: v729_0 = CALLPRIVATE v726(0x121f), v6f5arg2, v724, v71f(0x72a)

    Begin block 0x72a
    prev=[0x71e], succ=[0x72f]
    =================================
    0x72b: v72b(0x125a) = CONST 
    0x72e: v72e_0 = CALLPRIVATE v72b(0x125a), v729_0, v71d_0, v710(0x72f)

    Begin block 0x72f
    prev=[0x72a], succ=[0x735]
    =================================
    0x731: v731(0x1278) = CONST 
    0x734: v734_0 = CALLPRIVATE v731(0x1278), v6f5arg2, v72e_0, v70d(0x735)

    Begin block 0x735
    prev=[0x72f], succ=[0x73a]
    =================================
    0x736: v736(0x125a) = CONST 
    0x739: v739_0 = CALLPRIVATE v736(0x125a), v734_0, v70c, v707(0x73a)

    Begin block 0x73a
    prev=[0x735], succ=[0x73f]
    =================================
    0x73b: v73b(0x1278) = CONST 
    0x73e: v73e_0 = CALLPRIVATE v73b(0x1278), v739_0, v705_0, v6f8(0x73f)

    Begin block 0x73f
    prev=[0x73a], succ=[]
    =================================
    0x747: RETURNPRIVATE v6f5arg3, v73e_0

}

function 0x83d(v83darg0, v83darg1, v83darg2) private {
    Begin block 0x83d
    prev=[], succ=[0x84c]
    =================================
    0x83e: v83e(0x0) = CONST 
    0x840: v840(0x84c) = CONST 
    0x845: v845(0x9) = CONST 
    0x847: v847 = SLOAD v845(0x9)
    0x848: v848(0x6f5) = CONST 
    0x84b: v84b_0 = CALLPRIVATE v848(0x6f5), v847, v83darg0, v83darg1, v840(0x84c)

    Begin block 0x84c
    prev=[0x83d], succ=[]
    =================================
    0x853: RETURNPRIVATE v83darg2, v84b_0

}

function 0x85a(v85aarg0) private {
    Begin block 0x85a
    prev=[], succ=[0x876, 0x87a]
    =================================
    0x85b: v85b(0x0) = CONST 
    0x85e: v85e(0x0) = CONST 
    0x860: v860(0x4) = CONST 
    0x862: v862(0x0) = CONST 
    0x865: v865 = SLOAD v860(0x4)
    0x867: v867(0x100) = CONST 
    0x86a: v86a(0x1) = EXP v867(0x100), v862(0x0)
    0x86c: v86c = DIV v865, v86a(0x1)
    0x86d: v86d(0xff) = CONST 
    0x86f: v86f = AND v86d(0xff), v86c
    0x870: v870 = ISZERO v86f
    0x871: v871 = ISZERO v870
    0x872: v872(0x87a) = CONST 
    0x875: JUMPI v872(0x87a), v871

    Begin block 0x876
    prev=[0x85a], succ=[]
    =================================
    0x876: v876(0x0) = CONST 
    0x879: REVERT v876(0x0), v876(0x0)

    Begin block 0x87a
    prev=[0x85a], succ=[0x882]
    =================================
    0x87b: v87b(0x882) = CONST 
    0x87e: v87e(0xe9b) = CONST 
    0x881: v881_0 = CALLPRIVATE v87e(0xe9b), v87b(0x882)

    Begin block 0x882
    prev=[0x87a], succ=[0x88d]
    =================================
    0x885: v885(0x88d) = CONST 
    0x889: v889(0x10c8) = CONST 
    0x88c: v88c_0 = CALLPRIVATE v889(0x10c8), v881_0, v885(0x88d)

    Begin block 0x88d
    prev=[0x882], succ=[0x898]
    =================================
    0x890: v890(0x898) = CONST 
    0x894: v894(0xa29) = CONST 
    0x897: v897_0 = CALLPRIVATE v894(0xa29), v88c_0, v890(0x898)

    Begin block 0x898
    prev=[0x88d], succ=[0x92f]
    =================================
    0x89b: v89b(0x0) = CONST 
    0x89d: v89d(0x6) = CONST 
    0x89f: v89f(0x0) = CONST 
    0x8a1: v8a1 = CALLER 
    0x8a2: v8a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b7: v8b7 = AND v8a2(0xffffffffffffffffffffffffffffffffffffffff), v8a1
    0x8b8: v8b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cd: v8cd = AND v8b8(0xffffffffffffffffffffffffffffffffffffffff), v8b7
    0x8cf: MSTORE v89f(0x0), v8cd
    0x8d0: v8d0(0x20) = CONST 
    0x8d2: v8d2(0x20) = ADD v8d0(0x20), v89f(0x0)
    0x8d5: MSTORE v8d2(0x20), v89d(0x6)
    0x8d6: v8d6(0x20) = CONST 
    0x8d8: v8d8(0x40) = ADD v8d6(0x20), v8d2(0x20)
    0x8d9: v8d9(0x0) = CONST 
    0x8db: v8db = SHA3 v8d9(0x0), v8d8(0x40)
    0x8de: SSTORE v8db, v89b(0x0)
    0x8e0: v8e0 = TIMESTAMP 
    0x8e1: v8e1(0x7) = CONST 
    0x8e3: v8e3(0x0) = CONST 
    0x8e5: v8e5 = CALLER 
    0x8e6: v8e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8fb: v8fb = AND v8e6(0xffffffffffffffffffffffffffffffffffffffff), v8e5
    0x8fc: v8fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x911: v911 = AND v8fc(0xffffffffffffffffffffffffffffffffffffffff), v8fb
    0x913: MSTORE v8e3(0x0), v911
    0x914: v914(0x20) = CONST 
    0x916: v916(0x20) = ADD v914(0x20), v8e3(0x0)
    0x919: MSTORE v916(0x20), v8e1(0x7)
    0x91a: v91a(0x20) = CONST 
    0x91c: v91c(0x40) = ADD v91a(0x20), v916(0x20)
    0x91d: v91d(0x0) = CONST 
    0x91f: v91f = SHA3 v91d(0x0), v91c(0x40)
    0x922: SSTORE v91f, v8e0
    0x924: v924(0x92f) = CONST 
    0x927: v927(0x9) = CONST 
    0x929: v929 = SLOAD v927(0x9)
    0x92b: v92b(0x125a) = CONST 
    0x92e: v92e_0 = CALLPRIVATE v92b(0x125a), v881_0, v929, v924(0x92f)

    Begin block 0x92f
    prev=[0x898], succ=[0x994, 0x99d]
    =================================
    0x930: v930(0x9) = CONST 
    0x934: SSTORE v930(0x9), v92e_0
    0x936: v936(0x4) = CONST 
    0x938: v938(0x1) = CONST 
    0x93b: v93b = SLOAD v936(0x4)
    0x93d: v93d(0x100) = CONST 
    0x940: v940(0x100) = EXP v93d(0x100), v938(0x1)
    0x942: v942 = DIV v93b, v940(0x100)
    0x943: v943(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x958: v958 = AND v943(0xffffffffffffffffffffffffffffffffffffffff), v942
    0x959: v959(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96e: v96e = AND v959(0xffffffffffffffffffffffffffffffffffffffff), v958
    0x96f: v96f(0x8fc) = CONST 
    0x975: v975 = ISZERO v897_0
    0x976: v976 = MUL v975, v96f(0x8fc)
    0x978: v978(0x40) = CONST 
    0x97a: v97a = MLOAD v978(0x40)
    0x97b: v97b(0x0) = CONST 
    0x97d: v97d(0x40) = CONST 
    0x97f: v97f = MLOAD v97d(0x40)
    0x982: v982 = SUB v97a, v97f
    0x987: v987 = CALL v976, v96e, v897_0, v97f, v982, v97f, v97b(0x0)
    0x98d: v98d = ISZERO v987
    0x98f: v98f = ISZERO v98d
    0x990: v990(0x99d) = CONST 
    0x993: JUMPI v990(0x99d), v98f

    Begin block 0x994
    prev=[0x92f], succ=[]
    =================================
    0x994: v994 = RETURNDATASIZE 
    0x995: v995(0x0) = CONST 
    0x998: RETURNDATACOPY v995(0x0), v995(0x0), v994
    0x999: v999 = RETURNDATASIZE 
    0x99a: v99a(0x0) = CONST 
    0x99c: REVERT v99a(0x0), v999

    Begin block 0x99d
    prev=[0x92f], succ=[0x9c2]
    =================================
    0x99f: v99f = CALLER 
    0x9a0: v9a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b5: v9b5 = AND v9a0(0xffffffffffffffffffffffffffffffffffffffff), v99f
    0x9b6: v9b6(0x8fc) = CONST 
    0x9b9: v9b9(0x9c2) = CONST 
    0x9be: v9be(0x1293) = CONST 
    0x9c1: v9c1_0 = CALLPRIVATE v9be(0x1293), v897_0, v88c_0, v9b9(0x9c2)

    Begin block 0x9c2
    prev=[0x99d], succ=[0x9e4, 0x9ed]
    =================================
    0x9c5: v9c5 = ISZERO v9c1_0
    0x9c6: v9c6 = MUL v9c5, v9b6(0x8fc)
    0x9c8: v9c8(0x40) = CONST 
    0x9ca: v9ca = MLOAD v9c8(0x40)
    0x9cb: v9cb(0x0) = CONST 
    0x9cd: v9cd(0x40) = CONST 
    0x9cf: v9cf = MLOAD v9cd(0x40)
    0x9d2: v9d2 = SUB v9ca, v9cf
    0x9d7: v9d7 = CALL v9c6, v9b5, v9c1_0, v9cf, v9d2, v9cf, v9cb(0x0)
    0x9dd: v9dd = ISZERO v9d7
    0x9df: v9df = ISZERO v9dd
    0x9e0: v9e0(0x9ed) = CONST 
    0x9e3: JUMPI v9e0(0x9ed), v9df

    Begin block 0x9e4
    prev=[0x9c2], succ=[]
    =================================
    0x9e4: v9e4 = RETURNDATASIZE 
    0x9e5: v9e5(0x0) = CONST 
    0x9e8: RETURNDATACOPY v9e5(0x0), v9e5(0x0), v9e4
    0x9e9: v9e9 = RETURNDATASIZE 
    0x9ea: v9ea(0x0) = CONST 
    0x9ec: REVERT v9ea(0x0), v9e9

    Begin block 0x9ed
    prev=[0x9c2], succ=[]
    =================================
    0x9f2: RETURNPRIVATE v85aarg0

}

function 0xa29(va29arg0, va29arg1) private {
    Begin block 0xa29
    prev=[], succ=[0xa39]
    =================================
    0xa2a: va2a(0x0) = CONST 
    0xa2c: va2c(0xa40) = CONST 
    0xa2f: va2f(0xa39) = CONST 
    0xa33: va33(0x4) = CONST 
    0xa35: va35(0x121f) = CONST 
    0xa38: va38_0 = CALLPRIVATE va35(0x121f), va33(0x4), va29arg0, va2f(0xa39)

    Begin block 0xa39
    prev=[0xa29], succ=[0xa40]
    =================================
    0xa3a: va3a(0x64) = CONST 
    0xa3c: va3c(0x1278) = CONST 
    0xa3f: va3f_0 = CALLPRIVATE va3c(0x1278), va3a(0x64), va38_0, va2c(0xa40)

    Begin block 0xa40
    prev=[0xa39], succ=[]
    =================================
    0xa46: RETURNPRIVATE va29arg1, va3f_0

}

function 0xe9b(ve9barg0) private {
    Begin block 0xe9b
    prev=[], succ=[0xee9]
    =================================
    0xe9c: ve9c(0x0) = CONST 
    0xe9e: ve9e(0xeee) = CONST 
    0xea1: vea1(0x6) = CONST 
    0xea3: vea3(0x0) = CONST 
    0xea5: vea5 = CALLER 
    0xea6: vea6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebb: vebb = AND vea6(0xffffffffffffffffffffffffffffffffffffffff), vea5
    0xebc: vebc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed1: ved1 = AND vebc(0xffffffffffffffffffffffffffffffffffffffff), vebb
    0xed3: MSTORE vea3(0x0), ved1
    0xed4: ved4(0x20) = CONST 
    0xed6: ved6(0x20) = ADD ved4(0x20), vea3(0x0)
    0xed9: MSTORE ved6(0x20), vea1(0x6)
    0xeda: veda(0x20) = CONST 
    0xedc: vedc(0x40) = ADD veda(0x20), ved6(0x20)
    0xedd: vedd(0x0) = CONST 
    0xedf: vedf = SHA3 vedd(0x0), vedc(0x40)
    0xee0: vee0 = SLOAD vedf
    0xee1: vee1(0xee9) = CONST 
    0xee4: vee4 = CALLER 
    0xee5: vee5(0x116f) = CONST 
    0xee8: vee8_0 = CALLPRIVATE vee5(0x116f), vee4, vee1(0xee9)

    Begin block 0xee9
    prev=[0xe9b], succ=[0xeee]
    =================================
    0xeea: veea(0x125a) = CONST 
    0xeed: veed_0 = CALLPRIVATE veea(0x125a), vee8_0, vee0, ve9e(0xeee)

    Begin block 0xeee
    prev=[0xee9], succ=[]
    =================================
    0xef2: RETURNPRIVATE ve9barg0, veed_0

}

