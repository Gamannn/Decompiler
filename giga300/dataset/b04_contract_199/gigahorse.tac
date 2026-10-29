// ---- Gigahorse recovered facts ----
// Contract: b04_contract_199
// Public functions (24):
//   EGGS_TO_HATCH_1Cat()  [0x452766a5]
//   STARTING_CAT()  [0x30347537]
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
//   getFreeCat()  [0xfc337f5a]
//   getMyCat()  [0xa87e8aad]
//   getMyEggs()  [0x43ce7422]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryCat(address)  [0xb066fb34]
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
//   getFreeCat() guarded by 0x5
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
    0x63: v63(0x26fd8422) = CONST 
    0x68: v68 = EQ v63(0x26fd8422), v35
    0x143d4: v143d4(0x233d4) = CONST 
    0x143f4: JUMPI v143d4(0x233d4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x23dd4]
    =================================
    0x6e: v6e(0x2e9392bb) = CONST 
    0x73: v73 = EQ v6e(0x2e9392bb), v35
    0x14dd4: v14dd4(0x23dd4) = CONST 
    0x14df4: JUMPI v14dd4(0x23dd4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x247d4]
    =================================
    0x79: v79(0x30347537) = CONST 
    0x7e: v7e = EQ v79(0x30347537), v35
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
    0xbb: vbb(0x452766a5) = CONST 
    0xc0: vc0 = EQ vbb(0x452766a5), v35
    0x193d4: v193d4(0x283d4) = CONST 
    0x193f4: JUMPI v193d4(0x283d4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x28dd4]
    =================================
    0xc6: vc6(0x467ece79) = CONST 
    0xcb: vcb = EQ vc6(0x467ece79), v35
    0x19dd4: v19dd4(0x28dd4) = CONST 
    0x19df4: JUMPI v19dd4(0x28dd4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x297d4]
    =================================
    0xd1: vd1(0x4f74acfe) = CONST 
    0xd6: vd6 = EQ vd1(0x4f74acfe), v35
    0x1a7d4: v1a7d4(0x297d4) = CONST 
    0x1a7f4: JUMPI v1a7d4(0x297d4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2a1d4]
    =================================
    0xdc: vdc(0x72670361) = CONST 
    0xe1: ve1 = EQ vdc(0x72670361), v35
    0x1b1d4: v1b1d4(0x2a1d4) = CONST 
    0x1b1f4: JUMPI v1b1d4(0x2a1d4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2abd4]
    =================================
    0xe7: ve7(0x7e56fde5) = CONST 
    0xec: vec = EQ ve7(0x7e56fde5), v35
    0x1bbd4: v1bbd4(0x2abd4) = CONST 
    0x1bbf4: JUMPI v1bbd4(0x2abd4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2b5d4]
    =================================
    0xf2: vf2(0x8e316327) = CONST 
    0xf7: vf7 = EQ vf2(0x8e316327), v35
    0x1c5d4: v1c5d4(0x2b5d4) = CONST 
    0x1c5f4: JUMPI v1c5d4(0x2b5d4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2bfd4]
    =================================
    0xfd: vfd(0x9ca423b3) = CONST 
    0x102: v102 = EQ vfd(0x9ca423b3), v35
    0x1cfd4: v1cfd4(0x2bfd4) = CONST 
    0x1cff4: JUMPI v1cfd4(0x2bfd4), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2c9d4]
    =================================
    0x108: v108(0xa87e8aad) = CONST 
    0x10d: v10d = EQ v108(0xa87e8aad), v35
    0x1d9d4: v1d9d4(0x2c9d4) = CONST 
    0x1d9f4: JUMPI v1d9d4(0x2c9d4), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x2d3d4]
    =================================
    0x113: v113(0xb066fb34) = CONST 
    0x118: v118 = EQ v113(0xb066fb34), v35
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
    0x129: v129(0xfc337f5a) = CONST 
    0x12e: v12e = EQ v129(0xfc337f5a), v35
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
    0x2e7f4: v2e7f4(0x686) = CONST 
    0x2e814: CALLPRIVATE v2e7f4(0x686)

    Begin block 0x2ddd4
    prev=[0x11d], succ=[]
    =================================
    0x2ddf4: v2ddf4(0x62f) = CONST 
    0x2de14: CALLPRIVATE v2ddf4(0x62f)

    Begin block 0x2d3d4
    prev=[0x112], succ=[]
    =================================
    0x2d3f4: v2d3f4(0x5d8) = CONST 
    0x2d414: CALLPRIVATE v2d3f4(0x5d8)

    Begin block 0x2c9d4
    prev=[0x107], succ=[]
    =================================
    0x2c9f4: v2c9f4(0x5ad) = CONST 
    0x2ca14: CALLPRIVATE v2c9f4(0x5ad)

    Begin block 0x2bfd4
    prev=[0xfc], succ=[]
    =================================
    0x2bff4: v2bff4(0x52a) = CONST 
    0x2c014: CALLPRIVATE v2bff4(0x52a)

    Begin block 0x2b5d4
    prev=[0xf1], succ=[]
    =================================
    0x2b5f4: v2b5f4(0x4e9) = CONST 
    0x2b614: CALLPRIVATE v2b5f4(0x4e9)

    Begin block 0x2abd4
    prev=[0xe6], succ=[]
    =================================
    0x2abf4: v2abf4(0x4a8) = CONST 
    0x2ac14: CALLPRIVATE v2abf4(0x4a8)

    Begin block 0x2a1d4
    prev=[0xdb], succ=[]
    =================================
    0x2a1f4: v2a1f4(0x451) = CONST 
    0x2a214: CALLPRIVATE v2a1f4(0x451)

    Begin block 0x297d4
    prev=[0xd0], succ=[]
    =================================
    0x297f4: v297f4(0x447) = CONST 
    0x29814: CALLPRIVATE v297f4(0x447)

    Begin block 0x28dd4
    prev=[0xc5], succ=[]
    =================================
    0x28df4: v28df4(0x3f0) = CONST 
    0x28e14: CALLPRIVATE v28df4(0x3f0)

    Begin block 0x283d4
    prev=[0xba], succ=[]
    =================================
    0x283f4: v283f4(0x3c5) = CONST 
    0x28414: CALLPRIVATE v283f4(0x3c5)

    Begin block 0x279d4
    prev=[0xaf], succ=[]
    =================================
    0x279f4: v279f4(0x39a) = CONST 
    0x27a14: CALLPRIVATE v279f4(0x39a)

    Begin block 0x26fd4
    prev=[0xa4], succ=[]
    =================================
    0x26ff4: v26ff4(0x357) = CONST 
    0x27014: CALLPRIVATE v26ff4(0x357)

    Begin block 0x265d4
    prev=[0x99], succ=[]
    =================================
    0x265f4: v265f4(0x316) = CONST 
    0x26614: CALLPRIVATE v265f4(0x316)

    Begin block 0x25bd4
    prev=[0x8e], succ=[]
    =================================
    0x25bf4: v25bf4(0x2f6) = CONST 
    0x25c14: CALLPRIVATE v25bf4(0x2f6)

    Begin block 0x251d4
    prev=[0x83], succ=[]
    =================================
    0x251f4: v251f4(0x2df) = CONST 
    0x25214: CALLPRIVATE v251f4(0x2df)

    Begin block 0x247d4
    prev=[0x78], succ=[]
    =================================
    0x247f4: v247f4(0x2b4) = CONST 
    0x24814: CALLPRIVATE v247f4(0x2b4)

    Begin block 0x23dd4
    prev=[0x6d], succ=[]
    =================================
    0x23df4: v23df4(0x289) = CONST 
    0x23e14: CALLPRIVATE v23df4(0x289)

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

function 0x1080(v1080arg0, v1080arg1) private {
    Begin block 0x1080
    prev=[], succ=[0x10d2]
    =================================
    0x1081: v1081(0x0) = CONST 
    0x1084: v1084(0x10d7) = CONST 
    0x1087: v1087(0x0) = CONST 
    0x1089: v1089 = SLOAD v1087(0x0)
    0x108a: v108a(0x10d2) = CONST 
    0x108d: v108d = TIMESTAMP 
    0x108e: v108e(0x7) = CONST 
    0x1090: v1090(0x0) = CONST 
    0x1093: v1093(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a8: v10a8 = AND v1093(0xffffffffffffffffffffffffffffffffffffffff), v1080arg0
    0x10a9: v10a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10be: v10be = AND v10a9(0xffffffffffffffffffffffffffffffffffffffff), v10a8
    0x10c0: MSTORE v1090(0x0), v10be
    0x10c1: v10c1(0x20) = CONST 
    0x10c3: v10c3(0x20) = ADD v10c1(0x20), v1090(0x0)
    0x10c6: MSTORE v10c3(0x20), v108e(0x7)
    0x10c7: v10c7(0x20) = CONST 
    0x10c9: v10c9(0x40) = ADD v10c7(0x20), v10c3(0x20)
    0x10ca: v10ca(0x0) = CONST 
    0x10cc: v10cc = SHA3 v10ca(0x0), v10c9(0x40)
    0x10cd: v10cd = SLOAD v10cc
    0x10ce: v10ce(0x1293) = CONST 
    0x10d1: v10d1_0 = CALLPRIVATE v10ce(0x1293), v10cd, v108d, v108a(0x10d2)

    Begin block 0x10d2
    prev=[0x1080], succ=[0x10d7]
    =================================
    0x10d3: v10d3(0x12ac) = CONST 
    0x10d6: v10d6_0 = CALLPRIVATE v10d3(0x12ac), v10d1_0, v1089, v1084(0x10d7)

    Begin block 0x10d7
    prev=[0x10d2], succ=[0x1122]
    =================================
    0x10da: v10da(0x1122) = CONST 
    0x10de: v10de(0x5) = CONST 
    0x10e0: v10e0(0x0) = CONST 
    0x10e3: v10e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f8: v10f8 = AND v10e3(0xffffffffffffffffffffffffffffffffffffffff), v1080arg0
    0x10f9: v10f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110e: v110e = AND v10f9(0xffffffffffffffffffffffffffffffffffffffff), v10f8
    0x1110: MSTORE v10e0(0x0), v110e
    0x1111: v1111(0x20) = CONST 
    0x1113: v1113(0x20) = ADD v1111(0x20), v10e0(0x0)
    0x1116: MSTORE v1113(0x20), v10de(0x5)
    0x1117: v1117(0x20) = CONST 
    0x1119: v1119(0x40) = ADD v1117(0x20), v1113(0x20)
    0x111a: v111a(0x0) = CONST 
    0x111c: v111c = SHA3 v111a(0x0), v1119(0x40)
    0x111d: v111d = SLOAD v111c
    0x111e: v111e(0x121f) = CONST 
    0x1121: v1121_0 = CALLPRIVATE v111e(0x121f), v111d, v10d6_0, v10da(0x1122)

    Begin block 0x1122
    prev=[0x10d7], succ=[]
    =================================
    0x1129: RETURNPRIVATE v1080arg1, v1121_0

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
    prev=[0x1245], succ=[0x88d4]
    =================================
    0x3a00: v3a00(0x88d4) = CONST 
    0x3a20: JUMP v3a00(0x88d4)

    Begin block 0x88d4
    prev=[0x124f], succ=[]
    =================================
    0x88da: RETURNPRIVATE v121farg2, v1237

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
    prev=[0x12ac], succ=[0x88ad]
    =================================
    0x4400: v4400(0x88ad) = CONST 
    0x4420: JUMP v4400(0x88ad)

    Begin block 0x88ad
    prev=[0x12bb], succ=[]
    =================================
    0x88b4: RETURNPRIVATE v12acarg2, v12acarg1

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

function calculateEggBuy(uint256,uint256)() public {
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
    prev=[0x23e], succ=[0x273]
    =================================
    0x24c: v24c(0x273) = CONST 
    0x24f: v24f(0x4) = CONST 
    0x252: v252 = CALLDATASIZE 
    0x253: v253 = SUB v252, v24f(0x4)
    0x255: v255 = ADD v24f(0x4), v253
    0x259: v259 = CALLDATALOAD v24f(0x4)
    0x25b: v25b(0x20) = CONST 
    0x25d: v25d(0x24) = ADD v25b(0x20), v24f(0x4)
    0x263: v263 = CALLDATALOAD v25d(0x24)
    0x265: v265(0x20) = CONST 
    0x267: v267(0x44) = ADD v265(0x20), v25d(0x24)
    0x26f: v26f(0x748) = CONST 
    0x272: v272_0 = CALLPRIVATE v26f(0x748), v263, v259, v24c(0x273)

    Begin block 0x273
    prev=[0x24a], succ=[]
    =================================
    0x274: v274(0x40) = CONST 
    0x276: v276 = MLOAD v274(0x40)
    0x27a: MSTORE v276, v272_0
    0x27b: v27b(0x20) = CONST 
    0x27d: v27d = ADD v27b(0x20), v276
    0x281: v281(0x40) = CONST 
    0x283: v283 = MLOAD v281(0x40)
    0x286: v286 = SUB v27d, v283
    0x288: RETURN v283, v286

}

function marketEggs()() public {
    Begin block 0x289
    prev=[], succ=[0x291, 0x295]
    =================================
    0x28a: v28a = CALLVALUE 
    0x28c: v28c = ISZERO v28a
    0x28d: v28d(0x295) = CONST 
    0x290: JUMPI v28d(0x295), v28c

    Begin block 0x291
    prev=[0x289], succ=[]
    =================================
    0x291: v291(0x0) = CONST 
    0x294: REVERT v291(0x0), v291(0x0)

    Begin block 0x295
    prev=[0x289], succ=[0x75f]
    =================================
    0x297: v297(0x29e) = CONST 
    0x29a: v29a(0x75f) = CONST 
    0x29d: JUMP v29a(0x75f)

    Begin block 0x75f
    prev=[0x295], succ=[0x29e]
    =================================
    0x760: v760(0x9) = CONST 
    0x762: v762 = SLOAD v760(0x9)
    0x764: JUMP v297(0x29e)

    Begin block 0x29e
    prev=[0x75f], succ=[]
    =================================
    0x29f: v29f(0x40) = CONST 
    0x2a1: v2a1 = MLOAD v29f(0x40)
    0x2a5: MSTORE v2a1, v762
    0x2a6: v2a6(0x20) = CONST 
    0x2a8: v2a8 = ADD v2a6(0x20), v2a1
    0x2ac: v2ac(0x40) = CONST 
    0x2ae: v2ae = MLOAD v2ac(0x40)
    0x2b1: v2b1 = SUB v2a8, v2ae
    0x2b3: RETURN v2ae, v2b1

}

function STARTING_CAT()() public {
    Begin block 0x2b4
    prev=[], succ=[0x2bc, 0x2c0]
    =================================
    0x2b5: v2b5 = CALLVALUE 
    0x2b7: v2b7 = ISZERO v2b5
    0x2b8: v2b8(0x2c0) = CONST 
    0x2bb: JUMPI v2b8(0x2c0), v2b7

    Begin block 0x2bc
    prev=[0x2b4], succ=[]
    =================================
    0x2bc: v2bc(0x0) = CONST 
    0x2bf: REVERT v2bc(0x0), v2bc(0x0)

    Begin block 0x2c0
    prev=[0x2b4], succ=[0x765]
    =================================
    0x2c2: v2c2(0x2c9) = CONST 
    0x2c5: v2c5(0x765) = CONST 
    0x2c8: JUMP v2c5(0x765)

    Begin block 0x765
    prev=[0x2c0], succ=[0x2c9]
    =================================
    0x766: v766(0x1) = CONST 
    0x768: v768 = SLOAD v766(0x1)
    0x76a: JUMP v2c2(0x2c9)

    Begin block 0x2c9
    prev=[0x765], succ=[]
    =================================
    0x2ca: v2ca(0x40) = CONST 
    0x2cc: v2cc = MLOAD v2ca(0x40)
    0x2d0: MSTORE v2cc, v768
    0x2d1: v2d1(0x20) = CONST 
    0x2d3: v2d3 = ADD v2d1(0x20), v2cc
    0x2d7: v2d7(0x40) = CONST 
    0x2d9: v2d9 = MLOAD v2d7(0x40)
    0x2dc: v2dc = SUB v2d3, v2d9
    0x2de: RETURN v2d9, v2dc

}

function sellEggs()() public {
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
    prev=[0x2df], succ=[0x2f4]
    =================================
    0x2ed: v2ed(0x2f4) = CONST 
    0x2f0: v2f0(0x76b) = CONST 
    0x2f3: CALLPRIVATE v2f0(0x76b), v2ed(0x2f4)

    Begin block 0x2f4
    prev=[0x2eb], succ=[]
    =================================
    0x2f5: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x2f6
    prev=[], succ=[0x904]
    =================================
    0x2f7: v2f7(0x314) = CONST 
    0x2fa: v2fa(0x4) = CONST 
    0x2fd: v2fd = CALLDATASIZE 
    0x2fe: v2fe = SUB v2fd, v2fa(0x4)
    0x300: v300 = ADD v2fa(0x4), v2fe
    0x304: v304 = CALLDATALOAD v2fa(0x4)
    0x306: v306(0x20) = CONST 
    0x308: v308(0x24) = ADD v306(0x20), v2fa(0x4)
    0x310: v310(0x904) = CONST 
    0x313: JUMP v310(0x904)

    Begin block 0x904
    prev=[0x2f6], succ=[0x911, 0x915]
    =================================
    0x905: v905(0x0) = CONST 
    0x907: v907(0x9) = CONST 
    0x909: v909 = SLOAD v907(0x9)
    0x90a: v90a = EQ v909, v905(0x0)
    0x90b: v90b = ISZERO v90a
    0x90c: v90c = ISZERO v90b
    0x90d: v90d(0x915) = CONST 
    0x910: JUMPI v90d(0x915), v90c

    Begin block 0x911
    prev=[0x904], succ=[]
    =================================
    0x911: v911(0x0) = CONST 
    0x914: REVERT v911(0x0), v911(0x0)

    Begin block 0x915
    prev=[0x904], succ=[0x314]
    =================================
    0x916: v916(0x1) = CONST 
    0x918: v918(0x4) = CONST 
    0x91a: v91a(0x0) = CONST 
    0x91c: v91c(0x100) = CONST 
    0x91f: v91f(0x1) = EXP v91c(0x100), v91a(0x0)
    0x921: v921 = SLOAD v918(0x4)
    0x923: v923(0xff) = CONST 
    0x925: v925(0xff) = MUL v923(0xff), v91f(0x1)
    0x926: v926(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v925(0xff)
    0x927: v927 = AND v926(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v921
    0x92a: v92a(0x0) = ISZERO v916(0x1)
    0x92b: v92b(0x1) = ISZERO v92a(0x0)
    0x92c: v92c(0x1) = MUL v92b(0x1), v91f(0x1)
    0x92d: v92d = OR v92c(0x1), v927
    0x92f: SSTORE v918(0x4), v92d
    0x932: v932(0x9) = CONST 
    0x936: SSTORE v932(0x9), v304
    0x939: JUMP v2f7(0x314)

    Begin block 0x314
    prev=[0x915], succ=[]
    =================================
    0x315: STOP 

}

function devFee(uint256)() public {
    Begin block 0x316
    prev=[], succ=[0x31e, 0x322]
    =================================
    0x317: v317 = CALLVALUE 
    0x319: v319 = ISZERO v317
    0x31a: v31a(0x322) = CONST 
    0x31d: JUMPI v31a(0x322), v319

    Begin block 0x31e
    prev=[0x316], succ=[]
    =================================
    0x31e: v31e(0x0) = CONST 
    0x321: REVERT v31e(0x0), v31e(0x0)

    Begin block 0x322
    prev=[0x316], succ=[0x341]
    =================================
    0x324: v324(0x341) = CONST 
    0x327: v327(0x4) = CONST 
    0x32a: v32a = CALLDATASIZE 
    0x32b: v32b = SUB v32a, v327(0x4)
    0x32d: v32d = ADD v327(0x4), v32b
    0x331: v331 = CALLDATALOAD v327(0x4)
    0x333: v333(0x20) = CONST 
    0x335: v335(0x24) = ADD v333(0x20), v327(0x4)
    0x33d: v33d(0x93a) = CONST 
    0x340: v340_0 = CALLPRIVATE v33d(0x93a), v331, v324(0x341)

    Begin block 0x341
    prev=[0x322], succ=[]
    =================================
    0x342: v342(0x40) = CONST 
    0x344: v344 = MLOAD v342(0x40)
    0x348: MSTORE v344, v340_0
    0x349: v349(0x20) = CONST 
    0x34b: v34b = ADD v349(0x20), v344
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = SUB v34b, v351
    0x356: RETURN v351, v354

}

function hatchEggs(address)() public {
    Begin block 0x357
    prev=[], succ=[0x35f, 0x363]
    =================================
    0x358: v358 = CALLVALUE 
    0x35a: v35a = ISZERO v358
    0x35b: v35b(0x363) = CONST 
    0x35e: JUMPI v35b(0x363), v35a

    Begin block 0x35f
    prev=[0x357], succ=[]
    =================================
    0x35f: v35f(0x0) = CONST 
    0x362: REVERT v35f(0x0), v35f(0x0)

    Begin block 0x363
    prev=[0x357], succ=[0x958]
    =================================
    0x365: v365(0x398) = CONST 
    0x368: v368(0x4) = CONST 
    0x36b: v36b = CALLDATASIZE 
    0x36c: v36c = SUB v36b, v368(0x4)
    0x36e: v36e = ADD v368(0x4), v36c
    0x372: v372 = CALLDATALOAD v368(0x4)
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x388: v388 = AND v373(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x38a: v38a(0x20) = CONST 
    0x38c: v38c(0x24) = ADD v38a(0x20), v368(0x4)
    0x394: v394(0x958) = CONST 
    0x397: JUMP v394(0x958)

    Begin block 0x958
    prev=[0x363], succ=[0x972, 0x976]
    =================================
    0x959: v959(0x0) = CONST 
    0x95c: v95c(0x4) = CONST 
    0x95e: v95e(0x0) = CONST 
    0x961: v961 = SLOAD v95c(0x4)
    0x963: v963(0x100) = CONST 
    0x966: v966(0x1) = EXP v963(0x100), v95e(0x0)
    0x968: v968 = DIV v961, v966(0x1)
    0x969: v969(0xff) = CONST 
    0x96b: v96b = AND v969(0xff), v968
    0x96c: v96c = ISZERO v96b
    0x96d: v96d = ISZERO v96c
    0x96e: v96e(0x976) = CONST 
    0x971: JUMPI v96e(0x976), v96d

    Begin block 0x972
    prev=[0x958], succ=[]
    =================================
    0x972: v972(0x0) = CONST 
    0x975: REVERT v972(0x0), v972(0x0)

    Begin block 0x976
    prev=[0x958], succ=[0x9f6, 0xa86]
    =================================
    0x977: v977(0x0) = CONST 
    0x979: v979(0x8) = CONST 
    0x97b: v97b(0x0) = CONST 
    0x97d: v97d = CALLER 
    0x97e: v97e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x993: v993 = AND v97e(0xffffffffffffffffffffffffffffffffffffffff), v97d
    0x994: v994(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a9: v9a9 = AND v994(0xffffffffffffffffffffffffffffffffffffffff), v993
    0x9ab: MSTORE v97b(0x0), v9a9
    0x9ac: v9ac(0x20) = CONST 
    0x9ae: v9ae(0x20) = ADD v9ac(0x20), v97b(0x0)
    0x9b1: MSTORE v9ae(0x20), v979(0x8)
    0x9b2: v9b2(0x20) = CONST 
    0x9b4: v9b4(0x40) = ADD v9b2(0x20), v9ae(0x20)
    0x9b5: v9b5(0x0) = CONST 
    0x9b7: v9b7 = SHA3 v9b5(0x0), v9b4(0x40)
    0x9b8: v9b8(0x0) = CONST 
    0x9bb: v9bb = SLOAD v9b7
    0x9bd: v9bd(0x100) = CONST 
    0x9c0: v9c0(0x1) = EXP v9bd(0x100), v9b8(0x0)
    0x9c2: v9c2 = DIV v9bb, v9c0(0x1)
    0x9c3: v9c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d8: v9d8 = AND v9c3(0xffffffffffffffffffffffffffffffffffffffff), v9c2
    0x9d9: v9d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ee: v9ee = AND v9d9(0xffffffffffffffffffffffffffffffffffffffff), v9d8
    0x9ef: v9ef = EQ v9ee, v977(0x0)
    0x9f1: v9f1 = ISZERO v9ef
    0x9f2: v9f2(0xa86) = CONST 
    0x9f5: JUMPI v9f2(0xa86), v9f1

    Begin block 0x9f6
    prev=[0x976], succ=[0xa86]
    =================================
    0x9f7: v9f7 = CALLER 
    0x9f8: v9f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0d: va0d = AND v9f8(0xffffffffffffffffffffffffffffffffffffffff), v9f7
    0xa0e: va0e(0x8) = CONST 
    0xa10: va10(0x0) = CONST 
    0xa12: va12 = CALLER 
    0xa13: va13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa28: va28 = AND va13(0xffffffffffffffffffffffffffffffffffffffff), va12
    0xa29: va29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3e: va3e = AND va29(0xffffffffffffffffffffffffffffffffffffffff), va28
    0xa40: MSTORE va10(0x0), va3e
    0xa41: va41(0x20) = CONST 
    0xa43: va43(0x20) = ADD va41(0x20), va10(0x0)
    0xa46: MSTORE va43(0x20), va0e(0x8)
    0xa47: va47(0x20) = CONST 
    0xa49: va49(0x40) = ADD va47(0x20), va43(0x20)
    0xa4a: va4a(0x0) = CONST 
    0xa4c: va4c = SHA3 va4a(0x0), va49(0x40)
    0xa4d: va4d(0x0) = CONST 
    0xa50: va50 = SLOAD va4c
    0xa52: va52(0x100) = CONST 
    0xa55: va55(0x1) = EXP va52(0x100), va4d(0x0)
    0xa57: va57 = DIV va50, va55(0x1)
    0xa58: va58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6d: va6d = AND va58(0xffffffffffffffffffffffffffffffffffffffff), va57
    0xa6e: va6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa83: va83 = AND va6e(0xffffffffffffffffffffffffffffffffffffffff), va6d
    0xa84: va84 = EQ va83, va0d
    0xa85: va85 = ISZERO va84
    0x2600: v2600(0xa86) = CONST 
    0x2620: JUMP v2600(0xa86)

    Begin block 0xa86
    prev=[0x976, 0x9f6], succ=[0xa8c, 0xb0a]
    =================================
    0xa86_0x0: va86_0 = PHI v9ef, va85
    0xa87: va87 = ISZERO va86_0
    0xa88: va88(0xb0a) = CONST 
    0xa8b: JUMPI va88(0xb0a), va87

    Begin block 0xa8c
    prev=[0xa86], succ=[0xb0a]
    =================================
    0xa8d: va8d(0x8) = CONST 
    0xa8f: va8f(0x0) = CONST 
    0xa91: va91 = CALLER 
    0xa92: va92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa7: vaa7 = AND va92(0xffffffffffffffffffffffffffffffffffffffff), va91
    0xaa8: vaa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabd: vabd = AND vaa8(0xffffffffffffffffffffffffffffffffffffffff), vaa7
    0xabf: MSTORE va8f(0x0), vabd
    0xac0: vac0(0x20) = CONST 
    0xac2: vac2(0x20) = ADD vac0(0x20), va8f(0x0)
    0xac5: MSTORE vac2(0x20), va8d(0x8)
    0xac6: vac6(0x20) = CONST 
    0xac8: vac8(0x40) = ADD vac6(0x20), vac2(0x20)
    0xac9: vac9(0x0) = CONST 
    0xacb: vacb = SHA3 vac9(0x0), vac8(0x40)
    0xacc: vacc(0x0) = CONST 
    0xace: vace(0x100) = CONST 
    0xad1: vad1(0x1) = EXP vace(0x100), vacc(0x0)
    0xad3: vad3 = SLOAD vacb
    0xad5: vad5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaea: vaea(0xffffffffffffffffffffffffffffffffffffffff) = MUL vad5(0xffffffffffffffffffffffffffffffffffffffff), vad1(0x1)
    0xaeb: vaeb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaea(0xffffffffffffffffffffffffffffffffffffffff)
    0xaec: vaec = AND vaeb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vad3
    0xaef: vaef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb04: vb04 = AND vaef(0xffffffffffffffffffffffffffffffffffffffff), v388
    0xb05: vb05 = MUL vb04, vad1(0x1)
    0xb06: vb06 = OR vb05, vaec
    0xb08: SSTORE vacb, vb06
    0x3000: v3000(0xb0a) = CONST 
    0x3020: JUMP v3000(0xb0a)

    Begin block 0xb0a
    prev=[0xa86, 0xa8c], succ=[0xb12]
    =================================
    0xb0b: vb0b(0xb12) = CONST 
    0xb0e: vb0e(0xdac) = CONST 
    0xb11: vb11_0 = CALLPRIVATE vb0e(0xdac), vb0b(0xb12)

    Begin block 0xb12
    prev=[0xb0a], succ=[0xb20]
    =================================
    0xb15: vb15(0xb20) = CONST 
    0xb19: vb19(0x0) = CONST 
    0xb1b: vb1b = SLOAD vb19(0x0)
    0xb1c: vb1c(0x1278) = CONST 
    0xb1f: vb1f_0 = CALLPRIVATE vb1c(0x1278), vb1b, vb11_0, vb15(0xb20)

    Begin block 0xb20
    prev=[0xb12], succ=[0xb6b]
    =================================
    0xb23: vb23(0xb6b) = CONST 
    0xb26: vb26(0x5) = CONST 
    0xb28: vb28(0x0) = CONST 
    0xb2a: vb2a = CALLER 
    0xb2b: vb2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb40: vb40 = AND vb2b(0xffffffffffffffffffffffffffffffffffffffff), vb2a
    0xb41: vb41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb56: vb56 = AND vb41(0xffffffffffffffffffffffffffffffffffffffff), vb40
    0xb58: MSTORE vb28(0x0), vb56
    0xb59: vb59(0x20) = CONST 
    0xb5b: vb5b(0x20) = ADD vb59(0x20), vb28(0x0)
    0xb5e: MSTORE vb5b(0x20), vb26(0x5)
    0xb5f: vb5f(0x20) = CONST 
    0xb61: vb61(0x40) = ADD vb5f(0x20), vb5b(0x20)
    0xb62: vb62(0x0) = CONST 
    0xb64: vb64 = SHA3 vb62(0x0), vb61(0x40)
    0xb65: vb65 = SLOAD vb64
    0xb67: vb67(0x125a) = CONST 
    0xb6a: vb6a_0 = CALLPRIVATE vb67(0x125a), vb1f_0, vb65, vb23(0xb6b)

    Begin block 0xb6b
    prev=[0xb20], succ=[0xce4]
    =================================
    0xb6c: vb6c(0x5) = CONST 
    0xb6e: vb6e(0x0) = CONST 
    0xb70: vb70 = CALLER 
    0xb71: vb71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb86: vb86 = AND vb71(0xffffffffffffffffffffffffffffffffffffffff), vb70
    0xb87: vb87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9c: vb9c = AND vb87(0xffffffffffffffffffffffffffffffffffffffff), vb86
    0xb9e: MSTORE vb6e(0x0), vb9c
    0xb9f: vb9f(0x20) = CONST 
    0xba1: vba1(0x20) = ADD vb9f(0x20), vb6e(0x0)
    0xba4: MSTORE vba1(0x20), vb6c(0x5)
    0xba5: vba5(0x20) = CONST 
    0xba7: vba7(0x40) = ADD vba5(0x20), vba1(0x20)
    0xba8: vba8(0x0) = CONST 
    0xbaa: vbaa = SHA3 vba8(0x0), vba7(0x40)
    0xbad: SSTORE vbaa, vb6a_0
    0xbaf: vbaf(0x0) = CONST 
    0xbb1: vbb1(0x6) = CONST 
    0xbb3: vbb3(0x0) = CONST 
    0xbb5: vbb5 = CALLER 
    0xbb6: vbb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcb: vbcb = AND vbb6(0xffffffffffffffffffffffffffffffffffffffff), vbb5
    0xbcc: vbcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe1: vbe1 = AND vbcc(0xffffffffffffffffffffffffffffffffffffffff), vbcb
    0xbe3: MSTORE vbb3(0x0), vbe1
    0xbe4: vbe4(0x20) = CONST 
    0xbe6: vbe6(0x20) = ADD vbe4(0x20), vbb3(0x0)
    0xbe9: MSTORE vbe6(0x20), vbb1(0x6)
    0xbea: vbea(0x20) = CONST 
    0xbec: vbec(0x40) = ADD vbea(0x20), vbe6(0x20)
    0xbed: vbed(0x0) = CONST 
    0xbef: vbef = SHA3 vbed(0x0), vbec(0x40)
    0xbf2: SSTORE vbef, vbaf(0x0)
    0xbf4: vbf4 = TIMESTAMP 
    0xbf5: vbf5(0x7) = CONST 
    0xbf7: vbf7(0x0) = CONST 
    0xbf9: vbf9 = CALLER 
    0xbfa: vbfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0f: vc0f = AND vbfa(0xffffffffffffffffffffffffffffffffffffffff), vbf9
    0xc10: vc10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc25: vc25 = AND vc10(0xffffffffffffffffffffffffffffffffffffffff), vc0f
    0xc27: MSTORE vbf7(0x0), vc25
    0xc28: vc28(0x20) = CONST 
    0xc2a: vc2a(0x20) = ADD vc28(0x20), vbf7(0x0)
    0xc2d: MSTORE vc2a(0x20), vbf5(0x7)
    0xc2e: vc2e(0x20) = CONST 
    0xc30: vc30(0x40) = ADD vc2e(0x20), vc2a(0x20)
    0xc31: vc31(0x0) = CONST 
    0xc33: vc33 = SHA3 vc31(0x0), vc30(0x40)
    0xc36: SSTORE vc33, vbf4
    0xc38: vc38(0xce9) = CONST 
    0xc3b: vc3b(0x6) = CONST 
    0xc3d: vc3d(0x0) = CONST 
    0xc3f: vc3f(0x8) = CONST 
    0xc41: vc41(0x0) = CONST 
    0xc43: vc43 = CALLER 
    0xc44: vc44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc59: vc59 = AND vc44(0xffffffffffffffffffffffffffffffffffffffff), vc43
    0xc5a: vc5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6f: vc6f = AND vc5a(0xffffffffffffffffffffffffffffffffffffffff), vc59
    0xc71: MSTORE vc41(0x0), vc6f
    0xc72: vc72(0x20) = CONST 
    0xc74: vc74(0x20) = ADD vc72(0x20), vc41(0x0)
    0xc77: MSTORE vc74(0x20), vc3f(0x8)
    0xc78: vc78(0x20) = CONST 
    0xc7a: vc7a(0x40) = ADD vc78(0x20), vc74(0x20)
    0xc7b: vc7b(0x0) = CONST 
    0xc7d: vc7d = SHA3 vc7b(0x0), vc7a(0x40)
    0xc7e: vc7e(0x0) = CONST 
    0xc81: vc81 = SLOAD vc7d
    0xc83: vc83(0x100) = CONST 
    0xc86: vc86(0x1) = EXP vc83(0x100), vc7e(0x0)
    0xc88: vc88 = DIV vc81, vc86(0x1)
    0xc89: vc89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9e: vc9e = AND vc89(0xffffffffffffffffffffffffffffffffffffffff), vc88
    0xc9f: vc9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb4: vcb4 = AND vc9f(0xffffffffffffffffffffffffffffffffffffffff), vc9e
    0xcb5: vcb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcca: vcca = AND vcb5(0xffffffffffffffffffffffffffffffffffffffff), vcb4
    0xccc: MSTORE vc3d(0x0), vcca
    0xccd: vccd(0x20) = CONST 
    0xccf: vccf(0x20) = ADD vccd(0x20), vc3d(0x0)
    0xcd2: MSTORE vccf(0x20), vc3b(0x6)
    0xcd3: vcd3(0x20) = CONST 
    0xcd5: vcd5(0x40) = ADD vcd3(0x20), vccf(0x20)
    0xcd6: vcd6(0x0) = CONST 
    0xcd8: vcd8 = SHA3 vcd6(0x0), vcd5(0x40)
    0xcd9: vcd9 = SLOAD vcd8
    0xcda: vcda(0xce4) = CONST 
    0xcde: vcde(0x5) = CONST 
    0xce0: vce0(0x1278) = CONST 
    0xce3: vce3_0 = CALLPRIVATE vce0(0x1278), vcde(0x5), vb11_0, vcda(0xce4)

    Begin block 0xce4
    prev=[0xb6b], succ=[0xce9]
    =================================
    0xce5: vce5(0x125a) = CONST 
    0xce8: vce8_0 = CALLPRIVATE vce5(0x125a), vce3_0, vcd9, vc38(0xce9)

    Begin block 0xce9
    prev=[0xce4], succ=[0xd9c]
    =================================
    0xcea: vcea(0x6) = CONST 
    0xcec: vcec(0x0) = CONST 
    0xcee: vcee(0x8) = CONST 
    0xcf0: vcf0(0x0) = CONST 
    0xcf2: vcf2 = CALLER 
    0xcf3: vcf3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd08: vd08 = AND vcf3(0xffffffffffffffffffffffffffffffffffffffff), vcf2
    0xd09: vd09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1e: vd1e = AND vd09(0xffffffffffffffffffffffffffffffffffffffff), vd08
    0xd20: MSTORE vcf0(0x0), vd1e
    0xd21: vd21(0x20) = CONST 
    0xd23: vd23(0x20) = ADD vd21(0x20), vcf0(0x0)
    0xd26: MSTORE vd23(0x20), vcee(0x8)
    0xd27: vd27(0x20) = CONST 
    0xd29: vd29(0x40) = ADD vd27(0x20), vd23(0x20)
    0xd2a: vd2a(0x0) = CONST 
    0xd2c: vd2c = SHA3 vd2a(0x0), vd29(0x40)
    0xd2d: vd2d(0x0) = CONST 
    0xd30: vd30 = SLOAD vd2c
    0xd32: vd32(0x100) = CONST 
    0xd35: vd35(0x1) = EXP vd32(0x100), vd2d(0x0)
    0xd37: vd37 = DIV vd30, vd35(0x1)
    0xd38: vd38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4d: vd4d = AND vd38(0xffffffffffffffffffffffffffffffffffffffff), vd37
    0xd4e: vd4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd63: vd63 = AND vd4e(0xffffffffffffffffffffffffffffffffffffffff), vd4d
    0xd64: vd64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd79: vd79 = AND vd64(0xffffffffffffffffffffffffffffffffffffffff), vd63
    0xd7b: MSTORE vcec(0x0), vd79
    0xd7c: vd7c(0x20) = CONST 
    0xd7e: vd7e(0x20) = ADD vd7c(0x20), vcec(0x0)
    0xd81: MSTORE vd7e(0x20), vcea(0x6)
    0xd82: vd82(0x20) = CONST 
    0xd84: vd84(0x40) = ADD vd82(0x20), vd7e(0x20)
    0xd85: vd85(0x0) = CONST 
    0xd87: vd87 = SHA3 vd85(0x0), vd84(0x40)
    0xd8a: SSTORE vd87, vce8_0
    0xd8c: vd8c(0xda1) = CONST 
    0xd8f: vd8f(0x9) = CONST 
    0xd91: vd91 = SLOAD vd8f(0x9)
    0xd92: vd92(0xd9c) = CONST 
    0xd96: vd96(0xa) = CONST 
    0xd98: vd98(0x1278) = CONST 
    0xd9b: vd9b_0 = CALLPRIVATE vd98(0x1278), vd96(0xa), vb11_0, vd92(0xd9c)

    Begin block 0xd9c
    prev=[0xce9], succ=[0xda1]
    =================================
    0xd9d: vd9d(0x125a) = CONST 
    0xda0: vda0_0 = CALLPRIVATE vd9d(0x125a), vd9b_0, vd91, vd8c(0xda1)

    Begin block 0xda1
    prev=[0xd9c], succ=[0x398]
    =================================
    0xda2: vda2(0x9) = CONST 
    0xda6: SSTORE vda2(0x9), vda0_0
    0xdab: JUMP v365(0x398)

    Begin block 0x398
    prev=[0xda1], succ=[]
    =================================
    0x399: STOP 

}

function getMyEggs()() public {
    Begin block 0x39a
    prev=[], succ=[0x3a2, 0x3a6]
    =================================
    0x39b: v39b = CALLVALUE 
    0x39d: v39d = ISZERO v39b
    0x39e: v39e(0x3a6) = CONST 
    0x3a1: JUMPI v39e(0x3a6), v39d

    Begin block 0x3a2
    prev=[0x39a], succ=[]
    =================================
    0x3a2: v3a2(0x0) = CONST 
    0x3a5: REVERT v3a2(0x0), v3a2(0x0)

    Begin block 0x3a6
    prev=[0x39a], succ=[0x3af]
    =================================
    0x3a8: v3a8(0x3af) = CONST 
    0x3ab: v3ab(0xdac) = CONST 
    0x3ae: v3ae_0 = CALLPRIVATE v3ab(0xdac), v3a8(0x3af)

    Begin block 0x3af
    prev=[0x3a6], succ=[]
    =================================
    0x3b0: v3b0(0x40) = CONST 
    0x3b2: v3b2 = MLOAD v3b0(0x40)
    0x3b6: MSTORE v3b2, v3ae_0
    0x3b7: v3b7(0x20) = CONST 
    0x3b9: v3b9 = ADD v3b7(0x20), v3b2
    0x3bd: v3bd(0x40) = CONST 
    0x3bf: v3bf = MLOAD v3bd(0x40)
    0x3c2: v3c2 = SUB v3b9, v3bf
    0x3c4: RETURN v3bf, v3c2

}

function EGGS_TO_HATCH_1Cat()() public {
    Begin block 0x3c5
    prev=[], succ=[0x3cd, 0x3d1]
    =================================
    0x3c6: v3c6 = CALLVALUE 
    0x3c8: v3c8 = ISZERO v3c6
    0x3c9: v3c9(0x3d1) = CONST 
    0x3cc: JUMPI v3c9(0x3d1), v3c8

    Begin block 0x3cd
    prev=[0x3c5], succ=[]
    =================================
    0x3cd: v3cd(0x0) = CONST 
    0x3d0: REVERT v3cd(0x0), v3cd(0x0)

    Begin block 0x3d1
    prev=[0x3c5], succ=[0xe04]
    =================================
    0x3d3: v3d3(0x3da) = CONST 
    0x3d6: v3d6(0xe04) = CONST 
    0x3d9: JUMP v3d6(0xe04)

    Begin block 0xe04
    prev=[0x3d1], succ=[0x3da]
    =================================
    0xe05: ve05(0x0) = CONST 
    0xe07: ve07 = SLOAD ve05(0x0)
    0xe09: JUMP v3d3(0x3da)

    Begin block 0x3da
    prev=[0xe04], succ=[]
    =================================
    0x3db: v3db(0x40) = CONST 
    0x3dd: v3dd = MLOAD v3db(0x40)
    0x3e1: MSTORE v3dd, ve07
    0x3e2: v3e2(0x20) = CONST 
    0x3e4: v3e4 = ADD v3e2(0x20), v3dd
    0x3e8: v3e8(0x40) = CONST 
    0x3ea: v3ea = MLOAD v3e8(0x40)
    0x3ed: v3ed = SUB v3e4, v3ea
    0x3ef: RETURN v3ea, v3ed

}

function lastHatch(address)() public {
    Begin block 0x3f0
    prev=[], succ=[0x3f8, 0x3fc]
    =================================
    0x3f1: v3f1 = CALLVALUE 
    0x3f3: v3f3 = ISZERO v3f1
    0x3f4: v3f4(0x3fc) = CONST 
    0x3f7: JUMPI v3f4(0x3fc), v3f3

    Begin block 0x3f8
    prev=[0x3f0], succ=[]
    =================================
    0x3f8: v3f8(0x0) = CONST 
    0x3fb: REVERT v3f8(0x0), v3f8(0x0)

    Begin block 0x3fc
    prev=[0x3f0], succ=[0xe0a]
    =================================
    0x3fe: v3fe(0x431) = CONST 
    0x401: v401(0x4) = CONST 
    0x404: v404 = CALLDATASIZE 
    0x405: v405 = SUB v404, v401(0x4)
    0x407: v407 = ADD v401(0x4), v405
    0x40b: v40b = CALLDATALOAD v401(0x4)
    0x40c: v40c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x421: v421 = AND v40c(0xffffffffffffffffffffffffffffffffffffffff), v40b
    0x423: v423(0x20) = CONST 
    0x425: v425(0x24) = ADD v423(0x20), v401(0x4)
    0x42d: v42d(0xe0a) = CONST 
    0x430: JUMP v42d(0xe0a)

    Begin block 0xe0a
    prev=[0x3fc], succ=[0x431]
    =================================
    0xe0b: ve0b(0x7) = CONST 
    0xe0d: ve0d(0x20) = CONST 
    0xe0f: MSTORE ve0d(0x20), ve0b(0x7)
    0xe11: ve11(0x0) = CONST 
    0xe13: MSTORE ve11(0x0), v421
    0xe14: ve14(0x40) = CONST 
    0xe16: ve16(0x0) = CONST 
    0xe18: ve18 = SHA3 ve16(0x0), ve14(0x40)
    0xe19: ve19(0x0) = CONST 
    0xe1f: ve1f = SLOAD ve18
    0xe21: JUMP v3fe(0x431)

    Begin block 0x431
    prev=[0xe0a], succ=[]
    =================================
    0x432: v432(0x40) = CONST 
    0x434: v434 = MLOAD v432(0x40)
    0x438: MSTORE v434, ve1f
    0x439: v439(0x20) = CONST 
    0x43b: v43b = ADD v439(0x20), v434
    0x43f: v43f(0x40) = CONST 
    0x441: v441 = MLOAD v43f(0x40)
    0x444: v444 = SUB v43b, v441
    0x446: RETURN v441, v444

}

function buyEggs()() public {
    Begin block 0x447
    prev=[], succ=[0xe22]
    =================================
    0x448: v448(0x44f) = CONST 
    0x44b: v44b(0xe22) = CONST 
    0x44e: JUMP v44b(0xe22)

    Begin block 0xe22
    prev=[0x447], succ=[0xe3b, 0xe3f]
    =================================
    0xe23: ve23(0x0) = CONST 
    0xe25: ve25(0x4) = CONST 
    0xe27: ve27(0x0) = CONST 
    0xe2a: ve2a = SLOAD ve25(0x4)
    0xe2c: ve2c(0x100) = CONST 
    0xe2f: ve2f(0x1) = EXP ve2c(0x100), ve27(0x0)
    0xe31: ve31 = DIV ve2a, ve2f(0x1)
    0xe32: ve32(0xff) = CONST 
    0xe34: ve34 = AND ve32(0xff), ve31
    0xe35: ve35 = ISZERO ve34
    0xe36: ve36 = ISZERO ve35
    0xe37: ve37(0xe3f) = CONST 
    0xe3a: JUMPI ve37(0xe3f), ve36

    Begin block 0xe3b
    prev=[0xe22], succ=[]
    =================================
    0xe3b: ve3b(0x0) = CONST 
    0xe3e: REVERT ve3b(0x0), ve3b(0x0)

    Begin block 0xe3f
    prev=[0xe22], succ=[0xe64]
    =================================
    0xe40: ve40(0xe69) = CONST 
    0xe43: ve43 = CALLVALUE 
    0xe44: ve44(0xe64) = CONST 
    0xe47: ve47 = ADDRESS 
    0xe48: ve48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5d: ve5d = AND ve48(0xffffffffffffffffffffffffffffffffffffffff), ve47
    0xe5e: ve5e = BALANCE ve5d
    0xe5f: ve5f = CALLVALUE 
    0xe60: ve60(0x1293) = CONST 
    0xe63: ve63_0 = CALLPRIVATE ve60(0x1293), ve5f, ve5e, ve44(0xe64)

    Begin block 0xe64
    prev=[0xe3f], succ=[0xe69]
    =================================
    0xe65: ve65(0x748) = CONST 
    0xe68: ve68_0 = CALLPRIVATE ve65(0x748), ve63_0, ve43, ve40(0xe69)

    Begin block 0xe69
    prev=[0xe64], succ=[0xe78]
    =================================
    0xe6c: ve6c(0xe7d) = CONST 
    0xe70: ve70(0xe78) = CONST 
    0xe74: ve74(0x93a) = CONST 
    0xe77: ve77_0 = CALLPRIVATE ve74(0x93a), ve68_0, ve70(0xe78)

    Begin block 0xe78
    prev=[0xe69], succ=[0xe7d]
    =================================
    0xe79: ve79(0x1293) = CONST 
    0xe7c: ve7c_0 = CALLPRIVATE ve79(0x1293), ve77_0, ve68_0, ve6c(0xe7d)

    Begin block 0xe7d
    prev=[0xe78], succ=[0xec4]
    =================================
    0xe80: ve80(0x4) = CONST 
    0xe82: ve82(0x1) = CONST 
    0xe85: ve85 = SLOAD ve80(0x4)
    0xe87: ve87(0x100) = CONST 
    0xe8a: ve8a(0x100) = EXP ve87(0x100), ve82(0x1)
    0xe8c: ve8c = DIV ve85, ve8a(0x100)
    0xe8d: ve8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea2: vea2 = AND ve8d(0xffffffffffffffffffffffffffffffffffffffff), ve8c
    0xea3: vea3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb8: veb8 = AND vea3(0xffffffffffffffffffffffffffffffffffffffff), vea2
    0xeb9: veb9(0x8fc) = CONST 
    0xebc: vebc(0xec4) = CONST 
    0xebf: vebf = CALLVALUE 
    0xec0: vec0(0x93a) = CONST 
    0xec3: vec3_0 = CALLPRIVATE vec0(0x93a), vebf, vebc(0xec4)

    Begin block 0xec4
    prev=[0xe7d], succ=[0xee6, 0xeef]
    =================================
    0xec7: vec7 = ISZERO vec3_0
    0xec8: vec8 = MUL vec7, veb9(0x8fc)
    0xeca: veca(0x40) = CONST 
    0xecc: vecc = MLOAD veca(0x40)
    0xecd: vecd(0x0) = CONST 
    0xecf: vecf(0x40) = CONST 
    0xed1: ved1 = MLOAD vecf(0x40)
    0xed4: ved4 = SUB vecc, ved1
    0xed9: ved9 = CALL vec8, veb8, vec3_0, ved1, ved4, ved1, vecd(0x0)
    0xedf: vedf = ISZERO ved9
    0xee1: vee1 = ISZERO vedf
    0xee2: vee2(0xeef) = CONST 
    0xee5: JUMPI vee2(0xeef), vee1

    Begin block 0xee6
    prev=[0xec4], succ=[]
    =================================
    0xee6: vee6 = RETURNDATASIZE 
    0xee7: vee7(0x0) = CONST 
    0xeea: RETURNDATACOPY vee7(0x0), vee7(0x0), vee6
    0xeeb: veeb = RETURNDATASIZE 
    0xeec: veec(0x0) = CONST 
    0xeee: REVERT veec(0x0), veeb

    Begin block 0xeef
    prev=[0xec4], succ=[0xf39]
    =================================
    0xef1: vef1(0xf39) = CONST 
    0xef4: vef4(0x6) = CONST 
    0xef6: vef6(0x0) = CONST 
    0xef8: vef8 = CALLER 
    0xef9: vef9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0e: vf0e = AND vef9(0xffffffffffffffffffffffffffffffffffffffff), vef8
    0xf0f: vf0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf24: vf24 = AND vf0f(0xffffffffffffffffffffffffffffffffffffffff), vf0e
    0xf26: MSTORE vef6(0x0), vf24
    0xf27: vf27(0x20) = CONST 
    0xf29: vf29(0x20) = ADD vf27(0x20), vef6(0x0)
    0xf2c: MSTORE vf29(0x20), vef4(0x6)
    0xf2d: vf2d(0x20) = CONST 
    0xf2f: vf2f(0x40) = ADD vf2d(0x20), vf29(0x20)
    0xf30: vf30(0x0) = CONST 
    0xf32: vf32 = SHA3 vf30(0x0), vf2f(0x40)
    0xf33: vf33 = SLOAD vf32
    0xf35: vf35(0x125a) = CONST 
    0xf38: vf38_0 = CALLPRIVATE vf35(0x125a), ve7c_0, vf33, vef1(0xf39)

    Begin block 0xf39
    prev=[0xeef], succ=[0x44f]
    =================================
    0xf3a: vf3a(0x6) = CONST 
    0xf3c: vf3c(0x0) = CONST 
    0xf3e: vf3e = CALLER 
    0xf3f: vf3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf54: vf54 = AND vf3f(0xffffffffffffffffffffffffffffffffffffffff), vf3e
    0xf55: vf55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6a: vf6a = AND vf55(0xffffffffffffffffffffffffffffffffffffffff), vf54
    0xf6c: MSTORE vf3c(0x0), vf6a
    0xf6d: vf6d(0x20) = CONST 
    0xf6f: vf6f(0x20) = ADD vf6d(0x20), vf3c(0x0)
    0xf72: MSTORE vf6f(0x20), vf3a(0x6)
    0xf73: vf73(0x20) = CONST 
    0xf75: vf75(0x40) = ADD vf73(0x20), vf6f(0x20)
    0xf76: vf76(0x0) = CONST 
    0xf78: vf78 = SHA3 vf76(0x0), vf75(0x40)
    0xf7b: SSTORE vf78, vf38_0
    0xf7e: JUMP v448(0x44f)

    Begin block 0x44f
    prev=[0xf39], succ=[]
    =================================
    0x450: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x451
    prev=[], succ=[0x459, 0x45d]
    =================================
    0x452: v452 = CALLVALUE 
    0x454: v454 = ISZERO v452
    0x455: v455(0x45d) = CONST 
    0x458: JUMPI v455(0x45d), v454

    Begin block 0x459
    prev=[0x451], succ=[]
    =================================
    0x459: v459(0x0) = CONST 
    0x45c: REVERT v459(0x0), v459(0x0)

    Begin block 0x45d
    prev=[0x451], succ=[0xf7f]
    =================================
    0x45f: v45f(0x492) = CONST 
    0x462: v462(0x4) = CONST 
    0x465: v465 = CALLDATASIZE 
    0x466: v466 = SUB v465, v462(0x4)
    0x468: v468 = ADD v462(0x4), v466
    0x46c: v46c = CALLDATALOAD v462(0x4)
    0x46d: v46d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x482: v482 = AND v46d(0xffffffffffffffffffffffffffffffffffffffff), v46c
    0x484: v484(0x20) = CONST 
    0x486: v486(0x24) = ADD v484(0x20), v462(0x4)
    0x48e: v48e(0xf7f) = CONST 
    0x491: JUMP v48e(0xf7f)

    Begin block 0xf7f
    prev=[0x45d], succ=[0x492]
    =================================
    0xf80: vf80(0x6) = CONST 
    0xf82: vf82(0x20) = CONST 
    0xf84: MSTORE vf82(0x20), vf80(0x6)
    0xf86: vf86(0x0) = CONST 
    0xf88: MSTORE vf86(0x0), v482
    0xf89: vf89(0x40) = CONST 
    0xf8b: vf8b(0x0) = CONST 
    0xf8d: vf8d = SHA3 vf8b(0x0), vf89(0x40)
    0xf8e: vf8e(0x0) = CONST 
    0xf94: vf94 = SLOAD vf8d
    0xf96: JUMP v45f(0x492)

    Begin block 0x492
    prev=[0xf7f], succ=[]
    =================================
    0x493: v493(0x40) = CONST 
    0x495: v495 = MLOAD v493(0x40)
    0x499: MSTORE v495, vf94
    0x49a: v49a(0x20) = CONST 
    0x49c: v49c = ADD v49a(0x20), v495
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5 = SUB v49c, v4a2
    0x4a7: RETURN v4a2, v4a5

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x4a8
    prev=[], succ=[0x4b0, 0x4b4]
    =================================
    0x4a9: v4a9 = CALLVALUE 
    0x4ab: v4ab = ISZERO v4a9
    0x4ac: v4ac(0x4b4) = CONST 
    0x4af: JUMPI v4ac(0x4b4), v4ab

    Begin block 0x4b0
    prev=[0x4a8], succ=[]
    =================================
    0x4b0: v4b0(0x0) = CONST 
    0x4b3: REVERT v4b0(0x0), v4b0(0x0)

    Begin block 0x4b4
    prev=[0x4a8], succ=[0x4d3]
    =================================
    0x4b6: v4b6(0x4d3) = CONST 
    0x4b9: v4b9(0x4) = CONST 
    0x4bc: v4bc = CALLDATASIZE 
    0x4bd: v4bd = SUB v4bc, v4b9(0x4)
    0x4bf: v4bf = ADD v4b9(0x4), v4bd
    0x4c3: v4c3 = CALLDATALOAD v4b9(0x4)
    0x4c5: v4c5(0x20) = CONST 
    0x4c7: v4c7(0x24) = ADD v4c5(0x20), v4b9(0x4)
    0x4cf: v4cf(0xf97) = CONST 
    0x4d2: v4d2_0 = CALLPRIVATE v4cf(0xf97), v4c3, v4b6(0x4d3)

    Begin block 0x4d3
    prev=[0x4b4], succ=[]
    =================================
    0x4d4: v4d4(0x40) = CONST 
    0x4d6: v4d6 = MLOAD v4d4(0x40)
    0x4da: MSTORE v4d6, v4d2_0
    0x4db: v4db(0x20) = CONST 
    0x4dd: v4dd = ADD v4db(0x20), v4d6
    0x4e1: v4e1(0x40) = CONST 
    0x4e3: v4e3 = MLOAD v4e1(0x40)
    0x4e6: v4e6 = SUB v4dd, v4e3
    0x4e8: RETURN v4e3, v4e6

}

function calculateEggSell(uint256)() public {
    Begin block 0x4e9
    prev=[], succ=[0x4f1, 0x4f5]
    =================================
    0x4ea: v4ea = CALLVALUE 
    0x4ec: v4ec = ISZERO v4ea
    0x4ed: v4ed(0x4f5) = CONST 
    0x4f0: JUMPI v4ed(0x4f5), v4ec

    Begin block 0x4f1
    prev=[0x4e9], succ=[]
    =================================
    0x4f1: v4f1(0x0) = CONST 
    0x4f4: REVERT v4f1(0x0), v4f1(0x0)

    Begin block 0x4f5
    prev=[0x4e9], succ=[0x514]
    =================================
    0x4f7: v4f7(0x514) = CONST 
    0x4fa: v4fa(0x4) = CONST 
    0x4fd: v4fd = CALLDATASIZE 
    0x4fe: v4fe = SUB v4fd, v4fa(0x4)
    0x500: v500 = ADD v4fa(0x4), v4fe
    0x504: v504 = CALLDATALOAD v4fa(0x4)
    0x506: v506(0x20) = CONST 
    0x508: v508(0x24) = ADD v506(0x20), v4fa(0x4)
    0x510: v510(0xfc1) = CONST 
    0x513: v513_0 = CALLPRIVATE v510(0xfc1), v504, v4f7(0x514)

    Begin block 0x514
    prev=[0x4f5], succ=[]
    =================================
    0x515: v515(0x40) = CONST 
    0x517: v517 = MLOAD v515(0x40)
    0x51b: MSTORE v517, v513_0
    0x51c: v51c(0x20) = CONST 
    0x51e: v51e = ADD v51c(0x20), v517
    0x522: v522(0x40) = CONST 
    0x524: v524 = MLOAD v522(0x40)
    0x527: v527 = SUB v51e, v524
    0x529: RETURN v524, v527

}

function referrals(address)() public {
    Begin block 0x52a
    prev=[], succ=[0x532, 0x536]
    =================================
    0x52b: v52b = CALLVALUE 
    0x52d: v52d = ISZERO v52b
    0x52e: v52e(0x536) = CONST 
    0x531: JUMPI v52e(0x536), v52d

    Begin block 0x532
    prev=[0x52a], succ=[]
    =================================
    0x532: v532(0x0) = CONST 
    0x535: REVERT v532(0x0), v532(0x0)

    Begin block 0x536
    prev=[0x52a], succ=[0xfee]
    =================================
    0x538: v538(0x56b) = CONST 
    0x53b: v53b(0x4) = CONST 
    0x53e: v53e = CALLDATASIZE 
    0x53f: v53f = SUB v53e, v53b(0x4)
    0x541: v541 = ADD v53b(0x4), v53f
    0x545: v545 = CALLDATALOAD v53b(0x4)
    0x546: v546(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55b: v55b = AND v546(0xffffffffffffffffffffffffffffffffffffffff), v545
    0x55d: v55d(0x20) = CONST 
    0x55f: v55f(0x24) = ADD v55d(0x20), v53b(0x4)
    0x567: v567(0xfee) = CONST 
    0x56a: JUMP v567(0xfee)

    Begin block 0xfee
    prev=[0x536], succ=[0x56b]
    =================================
    0xfef: vfef(0x8) = CONST 
    0xff1: vff1(0x20) = CONST 
    0xff3: MSTORE vff1(0x20), vfef(0x8)
    0xff5: vff5(0x0) = CONST 
    0xff7: MSTORE vff5(0x0), v55b
    0xff8: vff8(0x40) = CONST 
    0xffa: vffa(0x0) = CONST 
    0xffc: vffc = SHA3 vffa(0x0), vff8(0x40)
    0xffd: vffd(0x0) = CONST 
    0x1001: v1001 = SLOAD vffc
    0x1003: v1003(0x100) = CONST 
    0x1006: v1006(0x1) = EXP v1003(0x100), vffd(0x0)
    0x1008: v1008 = DIV v1001, v1006(0x1)
    0x1009: v1009(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101e: v101e = AND v1009(0xffffffffffffffffffffffffffffffffffffffff), v1008
    0x1020: JUMP v538(0x56b)

    Begin block 0x56b
    prev=[0xfee], succ=[]
    =================================
    0x56c: v56c(0x40) = CONST 
    0x56e: v56e = MLOAD v56c(0x40)
    0x571: v571(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x586: v586 = AND v571(0xffffffffffffffffffffffffffffffffffffffff), v101e
    0x587: v587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59c: v59c = AND v587(0xffffffffffffffffffffffffffffffffffffffff), v586
    0x59e: MSTORE v56e, v59c
    0x59f: v59f(0x20) = CONST 
    0x5a1: v5a1 = ADD v59f(0x20), v56e
    0x5a5: v5a5(0x40) = CONST 
    0x5a7: v5a7 = MLOAD v5a5(0x40)
    0x5aa: v5aa = SUB v5a1, v5a7
    0x5ac: RETURN v5a7, v5aa

}

function getMyCat()() public {
    Begin block 0x5ad
    prev=[], succ=[0x5b5, 0x5b9]
    =================================
    0x5ae: v5ae = CALLVALUE 
    0x5b0: v5b0 = ISZERO v5ae
    0x5b1: v5b1(0x5b9) = CONST 
    0x5b4: JUMPI v5b1(0x5b9), v5b0

    Begin block 0x5b5
    prev=[0x5ad], succ=[]
    =================================
    0x5b5: v5b5(0x0) = CONST 
    0x5b8: REVERT v5b5(0x0), v5b5(0x0)

    Begin block 0x5b9
    prev=[0x5ad], succ=[0x1021]
    =================================
    0x5bb: v5bb(0x5c2) = CONST 
    0x5be: v5be(0x1021) = CONST 
    0x5c1: JUMP v5be(0x1021)

    Begin block 0x1021
    prev=[0x5b9], succ=[0x5c2]
    =================================
    0x1022: v1022(0x0) = CONST 
    0x1024: v1024(0x5) = CONST 
    0x1026: v1026(0x0) = CONST 
    0x1028: v1028 = CALLER 
    0x1029: v1029(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103e: v103e = AND v1029(0xffffffffffffffffffffffffffffffffffffffff), v1028
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1054: v1054 = AND v103f(0xffffffffffffffffffffffffffffffffffffffff), v103e
    0x1056: MSTORE v1026(0x0), v1054
    0x1057: v1057(0x20) = CONST 
    0x1059: v1059(0x20) = ADD v1057(0x20), v1026(0x0)
    0x105c: MSTORE v1059(0x20), v1024(0x5)
    0x105d: v105d(0x20) = CONST 
    0x105f: v105f(0x40) = ADD v105d(0x20), v1059(0x20)
    0x1060: v1060(0x0) = CONST 
    0x1062: v1062 = SHA3 v1060(0x0), v105f(0x40)
    0x1063: v1063 = SLOAD v1062
    0x1067: JUMP v5bb(0x5c2)

    Begin block 0x5c2
    prev=[0x1021], succ=[]
    =================================
    0x5c3: v5c3(0x40) = CONST 
    0x5c5: v5c5 = MLOAD v5c3(0x40)
    0x5c9: MSTORE v5c5, v1063
    0x5ca: v5ca(0x20) = CONST 
    0x5cc: v5cc = ADD v5ca(0x20), v5c5
    0x5d0: v5d0(0x40) = CONST 
    0x5d2: v5d2 = MLOAD v5d0(0x40)
    0x5d5: v5d5 = SUB v5cc, v5d2
    0x5d7: RETURN v5d2, v5d5

}

function hatcheryCat(address)() public {
    Begin block 0x5d8
    prev=[], succ=[0x5e0, 0x5e4]
    =================================
    0x5d9: v5d9 = CALLVALUE 
    0x5db: v5db = ISZERO v5d9
    0x5dc: v5dc(0x5e4) = CONST 
    0x5df: JUMPI v5dc(0x5e4), v5db

    Begin block 0x5e0
    prev=[0x5d8], succ=[]
    =================================
    0x5e0: v5e0(0x0) = CONST 
    0x5e3: REVERT v5e0(0x0), v5e0(0x0)

    Begin block 0x5e4
    prev=[0x5d8], succ=[0x1068]
    =================================
    0x5e6: v5e6(0x619) = CONST 
    0x5e9: v5e9(0x4) = CONST 
    0x5ec: v5ec = CALLDATASIZE 
    0x5ed: v5ed = SUB v5ec, v5e9(0x4)
    0x5ef: v5ef = ADD v5e9(0x4), v5ed
    0x5f3: v5f3 = CALLDATALOAD v5e9(0x4)
    0x5f4: v5f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x609: v609 = AND v5f4(0xffffffffffffffffffffffffffffffffffffffff), v5f3
    0x60b: v60b(0x20) = CONST 
    0x60d: v60d(0x24) = ADD v60b(0x20), v5e9(0x4)
    0x615: v615(0x1068) = CONST 
    0x618: JUMP v615(0x1068)

    Begin block 0x1068
    prev=[0x5e4], succ=[0x619]
    =================================
    0x1069: v1069(0x5) = CONST 
    0x106b: v106b(0x20) = CONST 
    0x106d: MSTORE v106b(0x20), v1069(0x5)
    0x106f: v106f(0x0) = CONST 
    0x1071: MSTORE v106f(0x0), v609
    0x1072: v1072(0x40) = CONST 
    0x1074: v1074(0x0) = CONST 
    0x1076: v1076 = SHA3 v1074(0x0), v1072(0x40)
    0x1077: v1077(0x0) = CONST 
    0x107d: v107d = SLOAD v1076
    0x107f: JUMP v5e6(0x619)

    Begin block 0x619
    prev=[0x1068], succ=[]
    =================================
    0x61a: v61a(0x40) = CONST 
    0x61c: v61c = MLOAD v61a(0x40)
    0x620: MSTORE v61c, v107d
    0x621: v621(0x20) = CONST 
    0x623: v623 = ADD v621(0x20), v61c
    0x627: v627(0x40) = CONST 
    0x629: v629 = MLOAD v627(0x40)
    0x62c: v62c = SUB v623, v629
    0x62e: RETURN v629, v62c

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x62f
    prev=[], succ=[0x637, 0x63b]
    =================================
    0x630: v630 = CALLVALUE 
    0x632: v632 = ISZERO v630
    0x633: v633(0x63b) = CONST 
    0x636: JUMPI v633(0x63b), v632

    Begin block 0x637
    prev=[0x62f], succ=[]
    =================================
    0x637: v637(0x0) = CONST 
    0x63a: REVERT v637(0x0), v637(0x0)

    Begin block 0x63b
    prev=[0x62f], succ=[0x670]
    =================================
    0x63d: v63d(0x670) = CONST 
    0x640: v640(0x4) = CONST 
    0x643: v643 = CALLDATASIZE 
    0x644: v644 = SUB v643, v640(0x4)
    0x646: v646 = ADD v640(0x4), v644
    0x64a: v64a = CALLDATALOAD v640(0x4)
    0x64b: v64b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x660: v660 = AND v64b(0xffffffffffffffffffffffffffffffffffffffff), v64a
    0x662: v662(0x20) = CONST 
    0x664: v664(0x24) = ADD v662(0x20), v640(0x4)
    0x66c: v66c(0x1080) = CONST 
    0x66f: v66f_0 = CALLPRIVATE v66c(0x1080), v660, v63d(0x670)

    Begin block 0x670
    prev=[0x63b], succ=[]
    =================================
    0x671: v671(0x40) = CONST 
    0x673: v673 = MLOAD v671(0x40)
    0x677: MSTORE v673, v66f_0
    0x678: v678(0x20) = CONST 
    0x67a: v67a = ADD v678(0x20), v673
    0x67e: v67e(0x40) = CONST 
    0x680: v680 = MLOAD v67e(0x40)
    0x683: v683 = SUB v67a, v680
    0x685: RETURN v680, v683

}

function getFreeCat()() public {
    Begin block 0x686
    prev=[], succ=[0x68e, 0x692]
    =================================
    0x687: v687 = CALLVALUE 
    0x689: v689 = ISZERO v687
    0x68a: v68a(0x692) = CONST 
    0x68d: JUMPI v68a(0x692), v689

    Begin block 0x68e
    prev=[0x686], succ=[]
    =================================
    0x68e: v68e(0x0) = CONST 
    0x691: REVERT v68e(0x0), v68e(0x0)

    Begin block 0x692
    prev=[0x686], succ=[0x112a]
    =================================
    0x694: v694(0x69b) = CONST 
    0x697: v697(0x112a) = CONST 
    0x69a: JUMP v697(0x112a)

    Begin block 0x112a
    prev=[0x692], succ=[0x1141, 0x1145]
    =================================
    0x112b: v112b(0x4) = CONST 
    0x112d: v112d(0x0) = CONST 
    0x1130: v1130 = SLOAD v112b(0x4)
    0x1132: v1132(0x100) = CONST 
    0x1135: v1135(0x1) = EXP v1132(0x100), v112d(0x0)
    0x1137: v1137 = DIV v1130, v1135(0x1)
    0x1138: v1138(0xff) = CONST 
    0x113a: v113a = AND v1138(0xff), v1137
    0x113b: v113b = ISZERO v113a
    0x113c: v113c = ISZERO v113b
    0x113d: v113d(0x1145) = CONST 
    0x1140: JUMPI v113d(0x1145), v113c

    Begin block 0x1141
    prev=[0x112a], succ=[]
    =================================
    0x1141: v1141(0x0) = CONST 
    0x1144: REVERT v1141(0x0), v1141(0x0)

    Begin block 0x1145
    prev=[0x112a], succ=[0x118f, 0x1193]
    =================================
    0x1146: v1146(0x0) = CONST 
    0x1148: v1148(0x5) = CONST 
    0x114a: v114a(0x0) = CONST 
    0x114c: v114c = CALLER 
    0x114d: v114d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1162: v1162 = AND v114d(0xffffffffffffffffffffffffffffffffffffffff), v114c
    0x1163: v1163(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1178: v1178 = AND v1163(0xffffffffffffffffffffffffffffffffffffffff), v1162
    0x117a: MSTORE v114a(0x0), v1178
    0x117b: v117b(0x20) = CONST 
    0x117d: v117d(0x20) = ADD v117b(0x20), v114a(0x0)
    0x1180: MSTORE v117d(0x20), v1148(0x5)
    0x1181: v1181(0x20) = CONST 
    0x1183: v1183(0x40) = ADD v1181(0x20), v117d(0x20)
    0x1184: v1184(0x0) = CONST 
    0x1186: v1186 = SHA3 v1184(0x0), v1183(0x40)
    0x1187: v1187 = SLOAD v1186
    0x1188: v1188 = EQ v1187, v1146(0x0)
    0x1189: v1189 = ISZERO v1188
    0x118a: v118a = ISZERO v1189
    0x118b: v118b(0x1193) = CONST 
    0x118e: JUMPI v118b(0x1193), v118a

    Begin block 0x118f
    prev=[0x1145], succ=[]
    =================================
    0x118f: v118f(0x0) = CONST 
    0x1192: REVERT v118f(0x0), v118f(0x0)

    Begin block 0x1193
    prev=[0x1145], succ=[0x69b]
    =================================
    0x1194: v1194 = TIMESTAMP 
    0x1195: v1195(0x7) = CONST 
    0x1197: v1197(0x0) = CONST 
    0x1199: v1199 = CALLER 
    0x119a: v119a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11af: v11af = AND v119a(0xffffffffffffffffffffffffffffffffffffffff), v1199
    0x11b0: v11b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c5: v11c5 = AND v11b0(0xffffffffffffffffffffffffffffffffffffffff), v11af
    0x11c7: MSTORE v1197(0x0), v11c5
    0x11c8: v11c8(0x20) = CONST 
    0x11ca: v11ca(0x20) = ADD v11c8(0x20), v1197(0x0)
    0x11cd: MSTORE v11ca(0x20), v1195(0x7)
    0x11ce: v11ce(0x20) = CONST 
    0x11d0: v11d0(0x40) = ADD v11ce(0x20), v11ca(0x20)
    0x11d1: v11d1(0x0) = CONST 
    0x11d3: v11d3 = SHA3 v11d1(0x0), v11d0(0x40)
    0x11d6: SSTORE v11d3, v1194
    0x11d8: v11d8(0x1) = CONST 
    0x11da: v11da = SLOAD v11d8(0x1)
    0x11db: v11db(0x5) = CONST 
    0x11dd: v11dd(0x0) = CONST 
    0x11df: v11df = CALLER 
    0x11e0: v11e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f5: v11f5 = AND v11e0(0xffffffffffffffffffffffffffffffffffffffff), v11df
    0x11f6: v11f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120b: v120b = AND v11f6(0xffffffffffffffffffffffffffffffffffffffff), v11f5
    0x120d: MSTORE v11dd(0x0), v120b
    0x120e: v120e(0x20) = CONST 
    0x1210: v1210(0x20) = ADD v120e(0x20), v11dd(0x0)
    0x1213: MSTORE v1210(0x20), v11db(0x5)
    0x1214: v1214(0x20) = CONST 
    0x1216: v1216(0x40) = ADD v1214(0x20), v1210(0x20)
    0x1217: v1217(0x0) = CONST 
    0x1219: v1219 = SHA3 v1217(0x0), v1216(0x40)
    0x121c: SSTORE v1219, v11da
    0x121e: JUMP v694(0x69b)

    Begin block 0x69b
    prev=[0x1193], succ=[]
    =================================
    0x69c: STOP 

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

function 0x748(v748arg0, v748arg1, v748arg2) private {
    Begin block 0x748
    prev=[], succ=[0x757]
    =================================
    0x749: v749(0x0) = CONST 
    0x74b: v74b(0x757) = CONST 
    0x750: v750(0x9) = CONST 
    0x752: v752 = SLOAD v750(0x9)
    0x753: v753(0x6f5) = CONST 
    0x756: v756_0 = CALLPRIVATE v753(0x6f5), v752, v748arg0, v748arg1, v74b(0x757)

    Begin block 0x757
    prev=[0x748], succ=[]
    =================================
    0x75e: RETURNPRIVATE v748arg2, v756_0

}

function 0x76b(v76barg0) private {
    Begin block 0x76b
    prev=[], succ=[0x787, 0x78b]
    =================================
    0x76c: v76c(0x0) = CONST 
    0x76f: v76f(0x0) = CONST 
    0x771: v771(0x4) = CONST 
    0x773: v773(0x0) = CONST 
    0x776: v776 = SLOAD v771(0x4)
    0x778: v778(0x100) = CONST 
    0x77b: v77b(0x1) = EXP v778(0x100), v773(0x0)
    0x77d: v77d = DIV v776, v77b(0x1)
    0x77e: v77e(0xff) = CONST 
    0x780: v780 = AND v77e(0xff), v77d
    0x781: v781 = ISZERO v780
    0x782: v782 = ISZERO v781
    0x783: v783(0x78b) = CONST 
    0x786: JUMPI v783(0x78b), v782

    Begin block 0x787
    prev=[0x76b], succ=[]
    =================================
    0x787: v787(0x0) = CONST 
    0x78a: REVERT v787(0x0), v787(0x0)

    Begin block 0x78b
    prev=[0x76b], succ=[0x793]
    =================================
    0x78c: v78c(0x793) = CONST 
    0x78f: v78f(0xdac) = CONST 
    0x792: v792_0 = CALLPRIVATE v78f(0xdac), v78c(0x793)

    Begin block 0x793
    prev=[0x78b], succ=[0x79e]
    =================================
    0x796: v796(0x79e) = CONST 
    0x79a: v79a(0xfc1) = CONST 
    0x79d: v79d_0 = CALLPRIVATE v79a(0xfc1), v792_0, v796(0x79e)

    Begin block 0x79e
    prev=[0x793], succ=[0x7a9]
    =================================
    0x7a1: v7a1(0x7a9) = CONST 
    0x7a5: v7a5(0x93a) = CONST 
    0x7a8: v7a8_0 = CALLPRIVATE v7a5(0x93a), v79d_0, v7a1(0x7a9)

    Begin block 0x7a9
    prev=[0x79e], succ=[0x840]
    =================================
    0x7ac: v7ac(0x0) = CONST 
    0x7ae: v7ae(0x6) = CONST 
    0x7b0: v7b0(0x0) = CONST 
    0x7b2: v7b2 = CALLER 
    0x7b3: v7b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c8: v7c8 = AND v7b3(0xffffffffffffffffffffffffffffffffffffffff), v7b2
    0x7c9: v7c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7de: v7de = AND v7c9(0xffffffffffffffffffffffffffffffffffffffff), v7c8
    0x7e0: MSTORE v7b0(0x0), v7de
    0x7e1: v7e1(0x20) = CONST 
    0x7e3: v7e3(0x20) = ADD v7e1(0x20), v7b0(0x0)
    0x7e6: MSTORE v7e3(0x20), v7ae(0x6)
    0x7e7: v7e7(0x20) = CONST 
    0x7e9: v7e9(0x40) = ADD v7e7(0x20), v7e3(0x20)
    0x7ea: v7ea(0x0) = CONST 
    0x7ec: v7ec = SHA3 v7ea(0x0), v7e9(0x40)
    0x7ef: SSTORE v7ec, v7ac(0x0)
    0x7f1: v7f1 = TIMESTAMP 
    0x7f2: v7f2(0x7) = CONST 
    0x7f4: v7f4(0x0) = CONST 
    0x7f6: v7f6 = CALLER 
    0x7f7: v7f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80c: v80c = AND v7f7(0xffffffffffffffffffffffffffffffffffffffff), v7f6
    0x80d: v80d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x822: v822 = AND v80d(0xffffffffffffffffffffffffffffffffffffffff), v80c
    0x824: MSTORE v7f4(0x0), v822
    0x825: v825(0x20) = CONST 
    0x827: v827(0x20) = ADD v825(0x20), v7f4(0x0)
    0x82a: MSTORE v827(0x20), v7f2(0x7)
    0x82b: v82b(0x20) = CONST 
    0x82d: v82d(0x40) = ADD v82b(0x20), v827(0x20)
    0x82e: v82e(0x0) = CONST 
    0x830: v830 = SHA3 v82e(0x0), v82d(0x40)
    0x833: SSTORE v830, v7f1
    0x835: v835(0x840) = CONST 
    0x838: v838(0x9) = CONST 
    0x83a: v83a = SLOAD v838(0x9)
    0x83c: v83c(0x125a) = CONST 
    0x83f: v83f_0 = CALLPRIVATE v83c(0x125a), v792_0, v83a, v835(0x840)

    Begin block 0x840
    prev=[0x7a9], succ=[0x8a5, 0x8ae]
    =================================
    0x841: v841(0x9) = CONST 
    0x845: SSTORE v841(0x9), v83f_0
    0x847: v847(0x4) = CONST 
    0x849: v849(0x1) = CONST 
    0x84c: v84c = SLOAD v847(0x4)
    0x84e: v84e(0x100) = CONST 
    0x851: v851(0x100) = EXP v84e(0x100), v849(0x1)
    0x853: v853 = DIV v84c, v851(0x100)
    0x854: v854(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x869: v869 = AND v854(0xffffffffffffffffffffffffffffffffffffffff), v853
    0x86a: v86a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x87f: v87f = AND v86a(0xffffffffffffffffffffffffffffffffffffffff), v869
    0x880: v880(0x8fc) = CONST 
    0x886: v886 = ISZERO v7a8_0
    0x887: v887 = MUL v886, v880(0x8fc)
    0x889: v889(0x40) = CONST 
    0x88b: v88b = MLOAD v889(0x40)
    0x88c: v88c(0x0) = CONST 
    0x88e: v88e(0x40) = CONST 
    0x890: v890 = MLOAD v88e(0x40)
    0x893: v893 = SUB v88b, v890
    0x898: v898 = CALL v887, v87f, v7a8_0, v890, v893, v890, v88c(0x0)
    0x89e: v89e = ISZERO v898
    0x8a0: v8a0 = ISZERO v89e
    0x8a1: v8a1(0x8ae) = CONST 
    0x8a4: JUMPI v8a1(0x8ae), v8a0

    Begin block 0x8a5
    prev=[0x840], succ=[]
    =================================
    0x8a5: v8a5 = RETURNDATASIZE 
    0x8a6: v8a6(0x0) = CONST 
    0x8a9: RETURNDATACOPY v8a6(0x0), v8a6(0x0), v8a5
    0x8aa: v8aa = RETURNDATASIZE 
    0x8ab: v8ab(0x0) = CONST 
    0x8ad: REVERT v8ab(0x0), v8aa

    Begin block 0x8ae
    prev=[0x840], succ=[0x8d3]
    =================================
    0x8b0: v8b0 = CALLER 
    0x8b1: v8b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c6: v8c6 = AND v8b1(0xffffffffffffffffffffffffffffffffffffffff), v8b0
    0x8c7: v8c7(0x8fc) = CONST 
    0x8ca: v8ca(0x8d3) = CONST 
    0x8cf: v8cf(0x1293) = CONST 
    0x8d2: v8d2_0 = CALLPRIVATE v8cf(0x1293), v7a8_0, v79d_0, v8ca(0x8d3)

    Begin block 0x8d3
    prev=[0x8ae], succ=[0x8f5, 0x8fe]
    =================================
    0x8d6: v8d6 = ISZERO v8d2_0
    0x8d7: v8d7 = MUL v8d6, v8c7(0x8fc)
    0x8d9: v8d9(0x40) = CONST 
    0x8db: v8db = MLOAD v8d9(0x40)
    0x8dc: v8dc(0x0) = CONST 
    0x8de: v8de(0x40) = CONST 
    0x8e0: v8e0 = MLOAD v8de(0x40)
    0x8e3: v8e3 = SUB v8db, v8e0
    0x8e8: v8e8 = CALL v8d7, v8c6, v8d2_0, v8e0, v8e3, v8e0, v8dc(0x0)
    0x8ee: v8ee = ISZERO v8e8
    0x8f0: v8f0 = ISZERO v8ee
    0x8f1: v8f1(0x8fe) = CONST 
    0x8f4: JUMPI v8f1(0x8fe), v8f0

    Begin block 0x8f5
    prev=[0x8d3], succ=[]
    =================================
    0x8f5: v8f5 = RETURNDATASIZE 
    0x8f6: v8f6(0x0) = CONST 
    0x8f9: RETURNDATACOPY v8f6(0x0), v8f6(0x0), v8f5
    0x8fa: v8fa = RETURNDATASIZE 
    0x8fb: v8fb(0x0) = CONST 
    0x8fd: REVERT v8fb(0x0), v8fa

    Begin block 0x8fe
    prev=[0x8d3], succ=[]
    =================================
    0x903: RETURNPRIVATE v76barg0

}

function 0x93a(v93aarg0, v93aarg1) private {
    Begin block 0x93a
    prev=[], succ=[0x94a]
    =================================
    0x93b: v93b(0x0) = CONST 
    0x93d: v93d(0x951) = CONST 
    0x940: v940(0x94a) = CONST 
    0x944: v944(0x4) = CONST 
    0x946: v946(0x121f) = CONST 
    0x949: v949_0 = CALLPRIVATE v946(0x121f), v944(0x4), v93aarg0, v940(0x94a)

    Begin block 0x94a
    prev=[0x93a], succ=[0x951]
    =================================
    0x94b: v94b(0x64) = CONST 
    0x94d: v94d(0x1278) = CONST 
    0x950: v950_0 = CALLPRIVATE v94d(0x1278), v94b(0x64), v949_0, v93d(0x951)

    Begin block 0x951
    prev=[0x94a], succ=[]
    =================================
    0x957: RETURNPRIVATE v93aarg1, v950_0

}

function 0xdac(vdacarg0) private {
    Begin block 0xdac
    prev=[], succ=[0xdfa]
    =================================
    0xdad: vdad(0x0) = CONST 
    0xdaf: vdaf(0xdff) = CONST 
    0xdb2: vdb2(0x6) = CONST 
    0xdb4: vdb4(0x0) = CONST 
    0xdb6: vdb6 = CALLER 
    0xdb7: vdb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdcc: vdcc = AND vdb7(0xffffffffffffffffffffffffffffffffffffffff), vdb6
    0xdcd: vdcd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde2: vde2 = AND vdcd(0xffffffffffffffffffffffffffffffffffffffff), vdcc
    0xde4: MSTORE vdb4(0x0), vde2
    0xde5: vde5(0x20) = CONST 
    0xde7: vde7(0x20) = ADD vde5(0x20), vdb4(0x0)
    0xdea: MSTORE vde7(0x20), vdb2(0x6)
    0xdeb: vdeb(0x20) = CONST 
    0xded: vded(0x40) = ADD vdeb(0x20), vde7(0x20)
    0xdee: vdee(0x0) = CONST 
    0xdf0: vdf0 = SHA3 vdee(0x0), vded(0x40)
    0xdf1: vdf1 = SLOAD vdf0
    0xdf2: vdf2(0xdfa) = CONST 
    0xdf5: vdf5 = CALLER 
    0xdf6: vdf6(0x1080) = CONST 
    0xdf9: vdf9_0 = CALLPRIVATE vdf6(0x1080), vdf5, vdf2(0xdfa)

    Begin block 0xdfa
    prev=[0xdac], succ=[0xdff]
    =================================
    0xdfb: vdfb(0x125a) = CONST 
    0xdfe: vdfe_0 = CALLPRIVATE vdfb(0x125a), vdf9_0, vdf1, vdaf(0xdff)

    Begin block 0xdff
    prev=[0xdfa], succ=[]
    =================================
    0xe03: RETURNPRIVATE vdacarg0, vdfe_0

}

function 0xf97(vf97arg0, vf97arg1) private {
    Begin block 0xf97
    prev=[], succ=[0xfba]
    =================================
    0xf98: vf98(0x0) = CONST 
    0xf9a: vf9a(0xfba) = CONST 
    0xf9e: vf9e = ADDRESS 
    0xf9f: vf9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb4: vfb4 = AND vf9f(0xffffffffffffffffffffffffffffffffffffffff), vf9e
    0xfb5: vfb5 = BALANCE vfb4
    0xfb6: vfb6(0x748) = CONST 
    0xfb9: vfb9_0 = CALLPRIVATE vfb6(0x748), vfb5, vf97arg0, vf9a(0xfba)

    Begin block 0xfba
    prev=[0xf97], succ=[]
    =================================
    0xfc0: RETURNPRIVATE vf97arg1, vfb9_0

}

function 0xfc1(vfc1arg0, vfc1arg1) private {
    Begin block 0xfc1
    prev=[], succ=[0xfe7]
    =================================
    0xfc2: vfc2(0x0) = CONST 
    0xfc4: vfc4(0xfe7) = CONST 
    0xfc8: vfc8(0x9) = CONST 
    0xfca: vfca = SLOAD vfc8(0x9)
    0xfcb: vfcb = ADDRESS 
    0xfcc: vfcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe1: vfe1 = AND vfcc(0xffffffffffffffffffffffffffffffffffffffff), vfcb
    0xfe2: vfe2 = BALANCE vfe1
    0xfe3: vfe3(0x6f5) = CONST 
    0xfe6: vfe6_0 = CALLPRIVATE vfe3(0x6f5), vfe2, vfca, vfc1arg0, vfc4(0xfe7)

    Begin block 0xfe7
    prev=[0xfc1], succ=[]
    =================================
    0xfed: RETURNPRIVATE vfc1arg1, vfe6_0

}

