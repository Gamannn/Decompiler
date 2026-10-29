// ---- Gigahorse recovered facts ----
// Contract: b05_contract_183
// Public functions (24):
//   EGGS_TO_HATCH_1TURTLE()  [0x8d5dee05]
//   STARTING_TURTLES()  [0xe3ea67d4]
//   buyEggs()  [0x4f74acfe]
//   calculateEggBuy(uint256,uint256)  [0x26fd8422]
//   calculateEggBuySimple(uint256)  [0x7e56fde5]
//   calculateEggSell(uint256)  [0x8e316327]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   claimedEggs(address)  [0x72670361]
//   creatorAddress()  [0xe927fc5c]
//   devFee(uint256)  [0x3bc0461a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getEggsSinceLastHatch(address)  [0xd7c8843b]
//   getFreeTurtles()  [0x8df8c008]
//   getMyEggs()  [0x43ce7422]
//   getMyTurtles()  [0xed0668fb]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryTurtles(address)  [0xca93068e]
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
//   getFreeTurtles() guarded by 0x5
//   hatchEggs(address) guarded by 0x8
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2015c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1115c: v1115c(0x2015c) = CONST 
    0x1117c: JUMPI v1115c(0x2015c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x20b5c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x12065fe0) = CONST 
    0x3c: v3c = EQ v37(0x12065fe0), v35
    0x11b5c: v11b5c(0x20b5c) = CONST 
    0x11b7c: JUMPI v11b5c(0x20b5c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2155c]
    =================================
    0x42: v42(0x158ef93e) = CONST 
    0x47: v47 = EQ v42(0x158ef93e), v35
    0x1255c: v1255c(0x2155c) = CONST 
    0x1257c: JUMPI v1255c(0x2155c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x21f5c]
    =================================
    0x4d: v4d(0x229824c4) = CONST 
    0x52: v52 = EQ v4d(0x229824c4), v35
    0x12f5c: v12f5c(0x21f5c) = CONST 
    0x12f7c: JUMPI v12f5c(0x21f5c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2295c]
    =================================
    0x58: v58(0x26fd8422) = CONST 
    0x5d: v5d = EQ v58(0x26fd8422), v35
    0x1395c: v1395c(0x2295c) = CONST 
    0x1397c: JUMPI v1395c(0x2295c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2335c]
    =================================
    0x63: v63(0x2e9392bb) = CONST 
    0x68: v68 = EQ v63(0x2e9392bb), v35
    0x1435c: v1435c(0x2335c) = CONST 
    0x1437c: JUMPI v1435c(0x2335c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x23d5c]
    =================================
    0x6e: v6e(0x3955f0fe) = CONST 
    0x73: v73 = EQ v6e(0x3955f0fe), v35
    0x14d5c: v14d5c(0x23d5c) = CONST 
    0x14d7c: JUMPI v14d5c(0x23d5c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2475c]
    =================================
    0x79: v79(0x3b653755) = CONST 
    0x7e: v7e = EQ v79(0x3b653755), v35
    0x1575c: v1575c(0x2475c) = CONST 
    0x1577c: JUMPI v1575c(0x2475c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2515c]
    =================================
    0x84: v84(0x3bc0461a) = CONST 
    0x89: v89 = EQ v84(0x3bc0461a), v35
    0x1615c: v1615c(0x2515c) = CONST 
    0x1617c: JUMPI v1615c(0x2515c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x25b5c]
    =================================
    0x8f: v8f(0x3ec862a8) = CONST 
    0x94: v94 = EQ v8f(0x3ec862a8), v35
    0x16b5c: v16b5c(0x25b5c) = CONST 
    0x16b7c: JUMPI v16b5c(0x25b5c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2655c]
    =================================
    0x9a: v9a(0x43ce7422) = CONST 
    0x9f: v9f = EQ v9a(0x43ce7422), v35
    0x1755c: v1755c(0x2655c) = CONST 
    0x1757c: JUMPI v1755c(0x2655c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x26f5c]
    =================================
    0xa5: va5(0x467ece79) = CONST 
    0xaa: vaa = EQ va5(0x467ece79), v35
    0x17f5c: v17f5c(0x26f5c) = CONST 
    0x17f7c: JUMPI v17f5c(0x26f5c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2795c]
    =================================
    0xb0: vb0(0x4f74acfe) = CONST 
    0xb5: vb5 = EQ vb0(0x4f74acfe), v35
    0x1895c: v1895c(0x2795c) = CONST 
    0x1897c: JUMPI v1895c(0x2795c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2835c]
    =================================
    0xbb: vbb(0x72670361) = CONST 
    0xc0: vc0 = EQ vbb(0x72670361), v35
    0x1935c: v1935c(0x2835c) = CONST 
    0x1937c: JUMPI v1935c(0x2835c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x28d5c]
    =================================
    0xc6: vc6(0x7e56fde5) = CONST 
    0xcb: vcb = EQ vc6(0x7e56fde5), v35
    0x19d5c: v19d5c(0x28d5c) = CONST 
    0x19d7c: JUMPI v19d5c(0x28d5c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2975c]
    =================================
    0xd1: vd1(0x8d5dee05) = CONST 
    0xd6: vd6 = EQ vd1(0x8d5dee05), v35
    0x1a75c: v1a75c(0x2975c) = CONST 
    0x1a77c: JUMPI v1a75c(0x2975c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2a15c]
    =================================
    0xdc: vdc(0x8df8c008) = CONST 
    0xe1: ve1 = EQ vdc(0x8df8c008), v35
    0x1b15c: v1b15c(0x2a15c) = CONST 
    0x1b17c: JUMPI v1b15c(0x2a15c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2ab5c]
    =================================
    0xe7: ve7(0x8e316327) = CONST 
    0xec: vec = EQ ve7(0x8e316327), v35
    0x1bb5c: v1bb5c(0x2ab5c) = CONST 
    0x1bb7c: JUMPI v1bb5c(0x2ab5c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2b55c]
    =================================
    0xf2: vf2(0x9ca423b3) = CONST 
    0xf7: vf7 = EQ vf2(0x9ca423b3), v35
    0x1c55c: v1c55c(0x2b55c) = CONST 
    0x1c57c: JUMPI v1c55c(0x2b55c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2bf5c]
    =================================
    0xfd: vfd(0xca93068e) = CONST 
    0x102: v102 = EQ vfd(0xca93068e), v35
    0x1cf5c: v1cf5c(0x2bf5c) = CONST 
    0x1cf7c: JUMPI v1cf5c(0x2bf5c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2c95c]
    =================================
    0x108: v108(0xd7c8843b) = CONST 
    0x10d: v10d = EQ v108(0xd7c8843b), v35
    0x1d95c: v1d95c(0x2c95c) = CONST 
    0x1d97c: JUMPI v1d95c(0x2c95c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x2d35c]
    =================================
    0x113: v113(0xe3ea67d4) = CONST 
    0x118: v118 = EQ v113(0xe3ea67d4), v35
    0x1e35c: v1e35c(0x2d35c) = CONST 
    0x1e37c: JUMPI v1e35c(0x2d35c), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x2dd5c]
    =================================
    0x11e: v11e(0xe927fc5c) = CONST 
    0x123: v123 = EQ v11e(0xe927fc5c), v35
    0x1ed5c: v1ed5c(0x2dd5c) = CONST 
    0x1ed7c: JUMPI v1ed5c(0x2dd5c), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x2015c, 0x2e75c]
    =================================
    0x129: v129(0xed0668fb) = CONST 
    0x12e: v12e = EQ v129(0xed0668fb), v35
    0x1f75c: v1f75c(0x2e75c) = CONST 
    0x1f77c: JUMPI v1f75c(0x2e75c), v12e

    Begin block 0x2015c
    prev=[0x0, 0x128], succ=[]
    =================================
    0x2017c: v2017c(0x133) = CONST 
    0x2019c: CALLPRIVATE v2017c(0x133)

    Begin block 0x2e75c
    prev=[0x128], succ=[]
    =================================
    0x2e77c: v2e77c(0x672) = CONST 
    0x2e79c: CALLPRIVATE v2e77c(0x672)

    Begin block 0x2dd5c
    prev=[0x11d], succ=[]
    =================================
    0x2dd7c: v2dd7c(0x61b) = CONST 
    0x2dd9c: CALLPRIVATE v2dd7c(0x61b)

    Begin block 0x2d35c
    prev=[0x112], succ=[]
    =================================
    0x2d37c: v2d37c(0x5f0) = CONST 
    0x2d39c: CALLPRIVATE v2d37c(0x5f0)

    Begin block 0x2c95c
    prev=[0x107], succ=[]
    =================================
    0x2c97c: v2c97c(0x599) = CONST 
    0x2c99c: CALLPRIVATE v2c97c(0x599)

    Begin block 0x2bf5c
    prev=[0xfc], succ=[]
    =================================
    0x2bf7c: v2bf7c(0x542) = CONST 
    0x2bf9c: CALLPRIVATE v2bf7c(0x542)

    Begin block 0x2b55c
    prev=[0xf1], succ=[]
    =================================
    0x2b57c: v2b57c(0x4bf) = CONST 
    0x2b59c: CALLPRIVATE v2b57c(0x4bf)

    Begin block 0x2ab5c
    prev=[0xe6], succ=[]
    =================================
    0x2ab7c: v2ab7c(0x47e) = CONST 
    0x2ab9c: CALLPRIVATE v2ab7c(0x47e)

    Begin block 0x2a15c
    prev=[0xdb], succ=[]
    =================================
    0x2a17c: v2a17c(0x467) = CONST 
    0x2a19c: CALLPRIVATE v2a17c(0x467)

    Begin block 0x2975c
    prev=[0xd0], succ=[]
    =================================
    0x2977c: v2977c(0x43c) = CONST 
    0x2979c: CALLPRIVATE v2977c(0x43c)

    Begin block 0x28d5c
    prev=[0xc5], succ=[]
    =================================
    0x28d7c: v28d7c(0x3fb) = CONST 
    0x28d9c: CALLPRIVATE v28d7c(0x3fb)

    Begin block 0x2835c
    prev=[0xba], succ=[]
    =================================
    0x2837c: v2837c(0x3a4) = CONST 
    0x2839c: CALLPRIVATE v2837c(0x3a4)

    Begin block 0x2795c
    prev=[0xaf], succ=[]
    =================================
    0x2797c: v2797c(0x39a) = CONST 
    0x2799c: CALLPRIVATE v2797c(0x39a)

    Begin block 0x26f5c
    prev=[0xa4], succ=[]
    =================================
    0x26f7c: v26f7c(0x343) = CONST 
    0x26f9c: CALLPRIVATE v26f7c(0x343)

    Begin block 0x2655c
    prev=[0x99], succ=[]
    =================================
    0x2657c: v2657c(0x318) = CONST 
    0x2659c: CALLPRIVATE v2657c(0x318)

    Begin block 0x25b5c
    prev=[0x8e], succ=[]
    =================================
    0x25b7c: v25b7c(0x2d5) = CONST 
    0x25b9c: CALLPRIVATE v25b7c(0x2d5)

    Begin block 0x2515c
    prev=[0x83], succ=[]
    =================================
    0x2517c: v2517c(0x294) = CONST 
    0x2519c: CALLPRIVATE v2517c(0x294)

    Begin block 0x2475c
    prev=[0x78], succ=[]
    =================================
    0x2477c: v2477c(0x274) = CONST 
    0x2479c: CALLPRIVATE v2477c(0x274)

    Begin block 0x23d5c
    prev=[0x6d], succ=[]
    =================================
    0x23d7c: v23d7c(0x25d) = CONST 
    0x23d9c: CALLPRIVATE v23d7c(0x25d)

    Begin block 0x2335c
    prev=[0x62], succ=[]
    =================================
    0x2337c: v2337c(0x232) = CONST 
    0x2339c: CALLPRIVATE v2337c(0x232)

    Begin block 0x2295c
    prev=[0x57], succ=[]
    =================================
    0x2297c: v2297c(0x1e7) = CONST 
    0x2299c: CALLPRIVATE v2297c(0x1e7)

    Begin block 0x21f5c
    prev=[0x4c], succ=[]
    =================================
    0x21f7c: v21f7c(0x192) = CONST 
    0x21f9c: CALLPRIVATE v21f7c(0x192)

    Begin block 0x2155c
    prev=[0x41], succ=[]
    =================================
    0x2157c: v2157c(0x163) = CONST 
    0x2159c: CALLPRIVATE v2157c(0x163)

    Begin block 0x20b5c
    prev=[0xd], succ=[]
    =================================
    0x20b7c: v20b7c(0x138) = CONST 
    0x20b9c: CALLPRIVATE v20b7c(0x138)

}

function 0x108a(v108aarg0, v108aarg1) private {
    Begin block 0x108a
    prev=[], succ=[0x10b0]
    =================================
    0x108b: v108b(0x0) = CONST 
    0x108d: v108d(0x10b0) = CONST 
    0x1091: v1091(0x9) = CONST 
    0x1093: v1093 = SLOAD v1091(0x9)
    0x1094: v1094 = ADDRESS 
    0x1095: v1095(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10aa: v10aa = AND v1095(0xffffffffffffffffffffffffffffffffffffffff), v1094
    0x10ab: v10ab = BALANCE v10aa
    0x10ac: v10ac(0x6cf) = CONST 
    0x10af: v10af_0 = CALLPRIVATE v10ac(0x6cf), v10ab, v1093, v108aarg0, v108d(0x10b0)

    Begin block 0x10b0
    prev=[0x108a], succ=[]
    =================================
    0x10b6: RETURNPRIVATE v108aarg1, v10af_0

}

function 0x1102(v1102arg0, v1102arg1) private {
    Begin block 0x1102
    prev=[], succ=[0x1154]
    =================================
    0x1103: v1103(0x0) = CONST 
    0x1106: v1106(0x1159) = CONST 
    0x1109: v1109(0x0) = CONST 
    0x110b: v110b = SLOAD v1109(0x0)
    0x110c: v110c(0x1154) = CONST 
    0x110f: v110f = TIMESTAMP 
    0x1110: v1110(0x7) = CONST 
    0x1112: v1112(0x0) = CONST 
    0x1115: v1115(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112a: v112a = AND v1115(0xffffffffffffffffffffffffffffffffffffffff), v1102arg0
    0x112b: v112b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1140: v1140 = AND v112b(0xffffffffffffffffffffffffffffffffffffffff), v112a
    0x1142: MSTORE v1112(0x0), v1140
    0x1143: v1143(0x20) = CONST 
    0x1145: v1145(0x20) = ADD v1143(0x20), v1112(0x0)
    0x1148: MSTORE v1145(0x20), v1110(0x7)
    0x1149: v1149(0x20) = CONST 
    0x114b: v114b(0x40) = ADD v1149(0x20), v1145(0x20)
    0x114c: v114c(0x0) = CONST 
    0x114e: v114e = SHA3 v114c(0x0), v114b(0x40)
    0x114f: v114f = SLOAD v114e
    0x1150: v1150(0x1293) = CONST 
    0x1153: v1153_0 = CALLPRIVATE v1150(0x1293), v114f, v110f, v110c(0x1154)

    Begin block 0x1154
    prev=[0x1102], succ=[0x1159]
    =================================
    0x1155: v1155(0x12ac) = CONST 
    0x1158: v1158_0 = CALLPRIVATE v1155(0x12ac), v1153_0, v110b, v1106(0x1159)

    Begin block 0x1159
    prev=[0x1154], succ=[0x11a4]
    =================================
    0x115c: v115c(0x11a4) = CONST 
    0x1160: v1160(0x5) = CONST 
    0x1162: v1162(0x0) = CONST 
    0x1165: v1165(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117a: v117a = AND v1165(0xffffffffffffffffffffffffffffffffffffffff), v1102arg0
    0x117b: v117b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1190: v1190 = AND v117b(0xffffffffffffffffffffffffffffffffffffffff), v117a
    0x1192: MSTORE v1162(0x0), v1190
    0x1193: v1193(0x20) = CONST 
    0x1195: v1195(0x20) = ADD v1193(0x20), v1162(0x0)
    0x1198: MSTORE v1195(0x20), v1160(0x5)
    0x1199: v1199(0x20) = CONST 
    0x119b: v119b(0x40) = ADD v1199(0x20), v1195(0x20)
    0x119c: v119c(0x0) = CONST 
    0x119e: v119e = SHA3 v119c(0x0), v119b(0x40)
    0x119f: v119f = SLOAD v119e
    0x11a0: v11a0(0x121f) = CONST 
    0x11a3: v11a3_0 = CALLPRIVATE v11a0(0x121f), v119f, v1158_0, v115c(0x11a4)

    Begin block 0x11a4
    prev=[0x1159], succ=[]
    =================================
    0x11ab: RETURNPRIVATE v1102arg1, v11a3_0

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
    prev=[0x121f], succ=[0x8824]
    =================================
    0x122c: v122c(0x0) = CONST 
    0x1230: v1230(0x8824) = CONST 
    0x1233: JUMP v1230(0x8824)

    Begin block 0x8824
    prev=[0x122c], succ=[]
    =================================
    0x882a: RETURNPRIVATE v121farg2, v122c(0x0)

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
    prev=[0x1245], succ=[0x8871]
    =================================
    0x39e2: v39e2(0x8871) = CONST 
    0x3a02: JUMP v39e2(0x8871)

    Begin block 0x8871
    prev=[0x124f], succ=[]
    =================================
    0x8877: RETURNPRIVATE v121farg2, v1237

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
    prev=[0x12ac], succ=[0x884a]
    =================================
    0x12b7: v12b7(0x884a) = CONST 
    0x12ba: JUMP v12b7(0x884a)

    Begin block 0x884a
    prev=[0x12b6], succ=[]
    =================================
    0x8851: RETURNPRIVATE v12acarg2, v12acarg0

    Begin block 0x12bb
    prev=[0x12ac], succ=[0x8897]
    =================================
    0x43e2: v43e2(0x8897) = CONST 
    0x4402: JUMP v43e2(0x8897)

    Begin block 0x8897
    prev=[0x12bb], succ=[]
    =================================
    0x889e: RETURNPRIVATE v12acarg2, v12acarg1

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

}

function getBalance()() public {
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
    0x69e: v69e(0x0) = CONST 
    0x6a0: v6a0 = ADDRESS 
    0x6a1: v6a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b6: v6b6 = AND v6a1(0xffffffffffffffffffffffffffffffffffffffff), v6a0
    0x6b7: v6b7 = BALANCE v6b6
    0x6bb: JUMP v146(0x14d)

    Begin block 0x14d
    prev=[0x69d], succ=[]
    =================================
    0x14e: v14e(0x40) = CONST 
    0x150: v150 = MLOAD v14e(0x40)
    0x154: MSTORE v150, v6b7
    0x155: v155(0x20) = CONST 
    0x157: v157 = ADD v155(0x20), v150
    0x15b: v15b(0x40) = CONST 
    0x15d: v15d = MLOAD v15b(0x40)
    0x160: v160 = SUB v157, v15d
    0x162: RETURN v15d, v160

}

function initialized()() public {
    Begin block 0x163
    prev=[], succ=[0x16b, 0x16f]
    =================================
    0x164: v164 = CALLVALUE 
    0x166: v166 = ISZERO v164
    0x167: v167(0x16f) = CONST 
    0x16a: JUMPI v167(0x16f), v166

    Begin block 0x16b
    prev=[0x163], succ=[]
    =================================
    0x16b: v16b(0x0) = CONST 
    0x16e: REVERT v16b(0x0), v16b(0x0)

    Begin block 0x16f
    prev=[0x163], succ=[0x6bc]
    =================================
    0x171: v171(0x178) = CONST 
    0x174: v174(0x6bc) = CONST 
    0x177: JUMP v174(0x6bc)

    Begin block 0x6bc
    prev=[0x16f], succ=[0x178]
    =================================
    0x6bd: v6bd(0x4) = CONST 
    0x6bf: v6bf(0x0) = CONST 
    0x6c2: v6c2 = SLOAD v6bd(0x4)
    0x6c4: v6c4(0x100) = CONST 
    0x6c7: v6c7(0x1) = EXP v6c4(0x100), v6bf(0x0)
    0x6c9: v6c9 = DIV v6c2, v6c7(0x1)
    0x6ca: v6ca(0xff) = CONST 
    0x6cc: v6cc = AND v6ca(0xff), v6c9
    0x6ce: JUMP v171(0x178)

    Begin block 0x178
    prev=[0x6bc], succ=[]
    =================================
    0x179: v179(0x40) = CONST 
    0x17b: v17b = MLOAD v179(0x40)
    0x17e: v17e = ISZERO v6cc
    0x17f: v17f = ISZERO v17e
    0x180: v180 = ISZERO v17f
    0x181: v181 = ISZERO v180
    0x183: MSTORE v17b, v181
    0x184: v184(0x20) = CONST 
    0x186: v186 = ADD v184(0x20), v17b
    0x18a: v18a(0x40) = CONST 
    0x18c: v18c = MLOAD v18a(0x40)
    0x18f: v18f = SUB v186, v18c
    0x191: RETURN v18c, v18f

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x192
    prev=[], succ=[0x19a, 0x19e]
    =================================
    0x193: v193 = CALLVALUE 
    0x195: v195 = ISZERO v193
    0x196: v196(0x19e) = CONST 
    0x199: JUMPI v196(0x19e), v195

    Begin block 0x19a
    prev=[0x192], succ=[]
    =================================
    0x19a: v19a(0x0) = CONST 
    0x19d: REVERT v19a(0x0), v19a(0x0)

    Begin block 0x19e
    prev=[0x192], succ=[0x1d1]
    =================================
    0x1a0: v1a0(0x1d1) = CONST 
    0x1a3: v1a3(0x4) = CONST 
    0x1a6: v1a6 = CALLDATASIZE 
    0x1a7: v1a7 = SUB v1a6, v1a3(0x4)
    0x1a9: v1a9 = ADD v1a3(0x4), v1a7
    0x1ad: v1ad = CALLDATALOAD v1a3(0x4)
    0x1af: v1af(0x20) = CONST 
    0x1b1: v1b1(0x24) = ADD v1af(0x20), v1a3(0x4)
    0x1b7: v1b7 = CALLDATALOAD v1b1(0x24)
    0x1b9: v1b9(0x20) = CONST 
    0x1bb: v1bb(0x44) = ADD v1b9(0x20), v1b1(0x24)
    0x1c1: v1c1 = CALLDATALOAD v1bb(0x44)
    0x1c3: v1c3(0x20) = CONST 
    0x1c5: v1c5(0x64) = ADD v1c3(0x20), v1bb(0x44)
    0x1cd: v1cd(0x6cf) = CONST 
    0x1d0: v1d0_0 = CALLPRIVATE v1cd(0x6cf), v1c1, v1b7, v1ad, v1a0(0x1d1)

    Begin block 0x1d1
    prev=[0x19e], succ=[]
    =================================
    0x1d2: v1d2(0x40) = CONST 
    0x1d4: v1d4 = MLOAD v1d2(0x40)
    0x1d8: MSTORE v1d4, v1d0_0
    0x1d9: v1d9(0x20) = CONST 
    0x1db: v1db = ADD v1d9(0x20), v1d4
    0x1df: v1df(0x40) = CONST 
    0x1e1: v1e1 = MLOAD v1df(0x40)
    0x1e4: v1e4 = SUB v1db, v1e1
    0x1e6: RETURN v1e1, v1e4

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x1e7
    prev=[], succ=[0x1ef, 0x1f3]
    =================================
    0x1e8: v1e8 = CALLVALUE 
    0x1ea: v1ea = ISZERO v1e8
    0x1eb: v1eb(0x1f3) = CONST 
    0x1ee: JUMPI v1eb(0x1f3), v1ea

    Begin block 0x1ef
    prev=[0x1e7], succ=[]
    =================================
    0x1ef: v1ef(0x0) = CONST 
    0x1f2: REVERT v1ef(0x0), v1ef(0x0)

    Begin block 0x1f3
    prev=[0x1e7], succ=[0x21c]
    =================================
    0x1f5: v1f5(0x21c) = CONST 
    0x1f8: v1f8(0x4) = CONST 
    0x1fb: v1fb = CALLDATASIZE 
    0x1fc: v1fc = SUB v1fb, v1f8(0x4)
    0x1fe: v1fe = ADD v1f8(0x4), v1fc
    0x202: v202 = CALLDATALOAD v1f8(0x4)
    0x204: v204(0x20) = CONST 
    0x206: v206(0x24) = ADD v204(0x20), v1f8(0x4)
    0x20c: v20c = CALLDATALOAD v206(0x24)
    0x20e: v20e(0x20) = CONST 
    0x210: v210(0x44) = ADD v20e(0x20), v206(0x24)
    0x218: v218(0x722) = CONST 
    0x21b: v21b_0 = CALLPRIVATE v218(0x722), v20c, v202, v1f5(0x21c)

    Begin block 0x21c
    prev=[0x1f3], succ=[]
    =================================
    0x21d: v21d(0x40) = CONST 
    0x21f: v21f = MLOAD v21d(0x40)
    0x223: MSTORE v21f, v21b_0
    0x224: v224(0x20) = CONST 
    0x226: v226 = ADD v224(0x20), v21f
    0x22a: v22a(0x40) = CONST 
    0x22c: v22c = MLOAD v22a(0x40)
    0x22f: v22f = SUB v226, v22c
    0x231: RETURN v22c, v22f

}

function marketEggs()() public {
    Begin block 0x232
    prev=[], succ=[0x23a, 0x23e]
    =================================
    0x233: v233 = CALLVALUE 
    0x235: v235 = ISZERO v233
    0x236: v236(0x23e) = CONST 
    0x239: JUMPI v236(0x23e), v235

    Begin block 0x23a
    prev=[0x232], succ=[]
    =================================
    0x23a: v23a(0x0) = CONST 
    0x23d: REVERT v23a(0x0), v23a(0x0)

    Begin block 0x23e
    prev=[0x232], succ=[0x739]
    =================================
    0x240: v240(0x247) = CONST 
    0x243: v243(0x739) = CONST 
    0x246: JUMP v243(0x739)

    Begin block 0x739
    prev=[0x23e], succ=[0x247]
    =================================
    0x73a: v73a(0x9) = CONST 
    0x73c: v73c = SLOAD v73a(0x9)
    0x73e: JUMP v240(0x247)

    Begin block 0x247
    prev=[0x739], succ=[]
    =================================
    0x248: v248(0x40) = CONST 
    0x24a: v24a = MLOAD v248(0x40)
    0x24e: MSTORE v24a, v73c
    0x24f: v24f(0x20) = CONST 
    0x251: v251 = ADD v24f(0x20), v24a
    0x255: v255(0x40) = CONST 
    0x257: v257 = MLOAD v255(0x40)
    0x25a: v25a = SUB v251, v257
    0x25c: RETURN v257, v25a

}

function sellEggs()() public {
    Begin block 0x25d
    prev=[], succ=[0x265, 0x269]
    =================================
    0x25e: v25e = CALLVALUE 
    0x260: v260 = ISZERO v25e
    0x261: v261(0x269) = CONST 
    0x264: JUMPI v261(0x269), v260

    Begin block 0x265
    prev=[0x25d], succ=[]
    =================================
    0x265: v265(0x0) = CONST 
    0x268: REVERT v265(0x0), v265(0x0)

    Begin block 0x269
    prev=[0x25d], succ=[0x272]
    =================================
    0x26b: v26b(0x272) = CONST 
    0x26e: v26e(0x73f) = CONST 
    0x271: CALLPRIVATE v26e(0x73f), v26b(0x272)

    Begin block 0x272
    prev=[0x269], succ=[]
    =================================
    0x273: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x274
    prev=[], succ=[0x8d8]
    =================================
    0x275: v275(0x292) = CONST 
    0x278: v278(0x4) = CONST 
    0x27b: v27b = CALLDATASIZE 
    0x27c: v27c = SUB v27b, v278(0x4)
    0x27e: v27e = ADD v278(0x4), v27c
    0x282: v282 = CALLDATALOAD v278(0x4)
    0x284: v284(0x20) = CONST 
    0x286: v286(0x24) = ADD v284(0x20), v278(0x4)
    0x28e: v28e(0x8d8) = CONST 
    0x291: JUMP v28e(0x8d8)

    Begin block 0x8d8
    prev=[0x274], succ=[0x8e5, 0x8e9]
    =================================
    0x8d9: v8d9(0x0) = CONST 
    0x8db: v8db(0x9) = CONST 
    0x8dd: v8dd = SLOAD v8db(0x9)
    0x8de: v8de = EQ v8dd, v8d9(0x0)
    0x8df: v8df = ISZERO v8de
    0x8e0: v8e0 = ISZERO v8df
    0x8e1: v8e1(0x8e9) = CONST 
    0x8e4: JUMPI v8e1(0x8e9), v8e0

    Begin block 0x8e5
    prev=[0x8d8], succ=[]
    =================================
    0x8e5: v8e5(0x0) = CONST 
    0x8e8: REVERT v8e5(0x0), v8e5(0x0)

    Begin block 0x8e9
    prev=[0x8d8], succ=[0x292]
    =================================
    0x8ea: v8ea(0x1) = CONST 
    0x8ec: v8ec(0x4) = CONST 
    0x8ee: v8ee(0x0) = CONST 
    0x8f0: v8f0(0x100) = CONST 
    0x8f3: v8f3(0x1) = EXP v8f0(0x100), v8ee(0x0)
    0x8f5: v8f5 = SLOAD v8ec(0x4)
    0x8f7: v8f7(0xff) = CONST 
    0x8f9: v8f9(0xff) = MUL v8f7(0xff), v8f3(0x1)
    0x8fa: v8fa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8f9(0xff)
    0x8fb: v8fb = AND v8fa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8f5
    0x8fe: v8fe(0x0) = ISZERO v8ea(0x1)
    0x8ff: v8ff(0x1) = ISZERO v8fe(0x0)
    0x900: v900(0x1) = MUL v8ff(0x1), v8f3(0x1)
    0x901: v901 = OR v900(0x1), v8fb
    0x903: SSTORE v8ec(0x4), v901
    0x906: v906(0x9) = CONST 
    0x90a: SSTORE v906(0x9), v282
    0x90d: JUMP v275(0x292)

    Begin block 0x292
    prev=[0x8e9], succ=[]
    =================================
    0x293: STOP 

}

function devFee(uint256)() public {
    Begin block 0x294
    prev=[], succ=[0x29c, 0x2a0]
    =================================
    0x295: v295 = CALLVALUE 
    0x297: v297 = ISZERO v295
    0x298: v298(0x2a0) = CONST 
    0x29b: JUMPI v298(0x2a0), v297

    Begin block 0x29c
    prev=[0x294], succ=[]
    =================================
    0x29c: v29c(0x0) = CONST 
    0x29f: REVERT v29c(0x0), v29c(0x0)

    Begin block 0x2a0
    prev=[0x294], succ=[0x2bf]
    =================================
    0x2a2: v2a2(0x2bf) = CONST 
    0x2a5: v2a5(0x4) = CONST 
    0x2a8: v2a8 = CALLDATASIZE 
    0x2a9: v2a9 = SUB v2a8, v2a5(0x4)
    0x2ab: v2ab = ADD v2a5(0x4), v2a9
    0x2af: v2af = CALLDATALOAD v2a5(0x4)
    0x2b1: v2b1(0x20) = CONST 
    0x2b3: v2b3(0x24) = ADD v2b1(0x20), v2a5(0x4)
    0x2bb: v2bb(0x90e) = CONST 
    0x2be: v2be_0 = CALLPRIVATE v2bb(0x90e), v2af, v2a2(0x2bf)

    Begin block 0x2bf
    prev=[0x2a0], succ=[]
    =================================
    0x2c0: v2c0(0x40) = CONST 
    0x2c2: v2c2 = MLOAD v2c0(0x40)
    0x2c6: MSTORE v2c2, v2be_0
    0x2c7: v2c7(0x20) = CONST 
    0x2c9: v2c9 = ADD v2c7(0x20), v2c2
    0x2cd: v2cd(0x40) = CONST 
    0x2cf: v2cf = MLOAD v2cd(0x40)
    0x2d2: v2d2 = SUB v2c9, v2cf
    0x2d4: RETURN v2cf, v2d2

}

function hatchEggs(address)() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dd, 0x2e1]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d8: v2d8 = ISZERO v2d6
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x2d5], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x2d5], succ=[0x92c]
    =================================
    0x2e3: v2e3(0x316) = CONST 
    0x2e6: v2e6(0x4) = CONST 
    0x2e9: v2e9 = CALLDATASIZE 
    0x2ea: v2ea = SUB v2e9, v2e6(0x4)
    0x2ec: v2ec = ADD v2e6(0x4), v2ea
    0x2f0: v2f0 = CALLDATALOAD v2e6(0x4)
    0x2f1: v2f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x306: v306 = AND v2f1(0xffffffffffffffffffffffffffffffffffffffff), v2f0
    0x308: v308(0x20) = CONST 
    0x30a: v30a(0x24) = ADD v308(0x20), v2e6(0x4)
    0x312: v312(0x92c) = CONST 
    0x315: JUMP v312(0x92c)

    Begin block 0x92c
    prev=[0x2e1], succ=[0x946, 0x94a]
    =================================
    0x92d: v92d(0x0) = CONST 
    0x930: v930(0x4) = CONST 
    0x932: v932(0x0) = CONST 
    0x935: v935 = SLOAD v930(0x4)
    0x937: v937(0x100) = CONST 
    0x93a: v93a(0x1) = EXP v937(0x100), v932(0x0)
    0x93c: v93c = DIV v935, v93a(0x1)
    0x93d: v93d(0xff) = CONST 
    0x93f: v93f = AND v93d(0xff), v93c
    0x940: v940 = ISZERO v93f
    0x941: v941 = ISZERO v940
    0x942: v942(0x94a) = CONST 
    0x945: JUMPI v942(0x94a), v941

    Begin block 0x946
    prev=[0x92c], succ=[]
    =================================
    0x946: v946(0x0) = CONST 
    0x949: REVERT v946(0x0), v946(0x0)

    Begin block 0x94a
    prev=[0x92c], succ=[0x9ca, 0xa5a]
    =================================
    0x94b: v94b(0x0) = CONST 
    0x94d: v94d(0x8) = CONST 
    0x94f: v94f(0x0) = CONST 
    0x951: v951 = CALLER 
    0x952: v952(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x967: v967 = AND v952(0xffffffffffffffffffffffffffffffffffffffff), v951
    0x968: v968(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x97d: v97d = AND v968(0xffffffffffffffffffffffffffffffffffffffff), v967
    0x97f: MSTORE v94f(0x0), v97d
    0x980: v980(0x20) = CONST 
    0x982: v982(0x20) = ADD v980(0x20), v94f(0x0)
    0x985: MSTORE v982(0x20), v94d(0x8)
    0x986: v986(0x20) = CONST 
    0x988: v988(0x40) = ADD v986(0x20), v982(0x20)
    0x989: v989(0x0) = CONST 
    0x98b: v98b = SHA3 v989(0x0), v988(0x40)
    0x98c: v98c(0x0) = CONST 
    0x98f: v98f = SLOAD v98b
    0x991: v991(0x100) = CONST 
    0x994: v994(0x1) = EXP v991(0x100), v98c(0x0)
    0x996: v996 = DIV v98f, v994(0x1)
    0x997: v997(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ac: v9ac = AND v997(0xffffffffffffffffffffffffffffffffffffffff), v996
    0x9ad: v9ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c2: v9c2 = AND v9ad(0xffffffffffffffffffffffffffffffffffffffff), v9ac
    0x9c3: v9c3 = EQ v9c2, v94b(0x0)
    0x9c5: v9c5 = ISZERO v9c3
    0x9c6: v9c6(0xa5a) = CONST 
    0x9c9: JUMPI v9c6(0xa5a), v9c5

    Begin block 0x9ca
    prev=[0x94a], succ=[0xa5a]
    =================================
    0x9cb: v9cb = CALLER 
    0x9cc: v9cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e1: v9e1 = AND v9cc(0xffffffffffffffffffffffffffffffffffffffff), v9cb
    0x9e2: v9e2(0x8) = CONST 
    0x9e4: v9e4(0x0) = CONST 
    0x9e6: v9e6 = CALLER 
    0x9e7: v9e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fc: v9fc = AND v9e7(0xffffffffffffffffffffffffffffffffffffffff), v9e6
    0x9fd: v9fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa12: va12 = AND v9fd(0xffffffffffffffffffffffffffffffffffffffff), v9fc
    0xa14: MSTORE v9e4(0x0), va12
    0xa15: va15(0x20) = CONST 
    0xa17: va17(0x20) = ADD va15(0x20), v9e4(0x0)
    0xa1a: MSTORE va17(0x20), v9e2(0x8)
    0xa1b: va1b(0x20) = CONST 
    0xa1d: va1d(0x40) = ADD va1b(0x20), va17(0x20)
    0xa1e: va1e(0x0) = CONST 
    0xa20: va20 = SHA3 va1e(0x0), va1d(0x40)
    0xa21: va21(0x0) = CONST 
    0xa24: va24 = SLOAD va20
    0xa26: va26(0x100) = CONST 
    0xa29: va29(0x1) = EXP va26(0x100), va21(0x0)
    0xa2b: va2b = DIV va24, va29(0x1)
    0xa2c: va2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa41: va41 = AND va2c(0xffffffffffffffffffffffffffffffffffffffff), va2b
    0xa42: va42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa57: va57 = AND va42(0xffffffffffffffffffffffffffffffffffffffff), va41
    0xa58: va58 = EQ va57, v9e1
    0xa59: va59 = ISZERO va58
    0x25e2: v25e2(0xa5a) = CONST 
    0x2602: JUMP v25e2(0xa5a)

    Begin block 0xa5a
    prev=[0x94a, 0x9ca], succ=[0xa60, 0xade]
    =================================
    0xa5a_0x0: va5a_0 = PHI v9c3, va59
    0xa5b: va5b = ISZERO va5a_0
    0xa5c: va5c(0xade) = CONST 
    0xa5f: JUMPI va5c(0xade), va5b

    Begin block 0xa60
    prev=[0xa5a], succ=[0xade]
    =================================
    0xa61: va61(0x8) = CONST 
    0xa63: va63(0x0) = CONST 
    0xa65: va65 = CALLER 
    0xa66: va66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7b: va7b = AND va66(0xffffffffffffffffffffffffffffffffffffffff), va65
    0xa7c: va7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa91: va91 = AND va7c(0xffffffffffffffffffffffffffffffffffffffff), va7b
    0xa93: MSTORE va63(0x0), va91
    0xa94: va94(0x20) = CONST 
    0xa96: va96(0x20) = ADD va94(0x20), va63(0x0)
    0xa99: MSTORE va96(0x20), va61(0x8)
    0xa9a: va9a(0x20) = CONST 
    0xa9c: va9c(0x40) = ADD va9a(0x20), va96(0x20)
    0xa9d: va9d(0x0) = CONST 
    0xa9f: va9f = SHA3 va9d(0x0), va9c(0x40)
    0xaa0: vaa0(0x0) = CONST 
    0xaa2: vaa2(0x100) = CONST 
    0xaa5: vaa5(0x1) = EXP vaa2(0x100), vaa0(0x0)
    0xaa7: vaa7 = SLOAD va9f
    0xaa9: vaa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabe: vabe(0xffffffffffffffffffffffffffffffffffffffff) = MUL vaa9(0xffffffffffffffffffffffffffffffffffffffff), vaa5(0x1)
    0xabf: vabf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vabe(0xffffffffffffffffffffffffffffffffffffffff)
    0xac0: vac0 = AND vabf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaa7
    0xac3: vac3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad8: vad8 = AND vac3(0xffffffffffffffffffffffffffffffffffffffff), v306
    0xad9: vad9 = MUL vad8, vaa5(0x1)
    0xada: vada = OR vad9, vac0
    0xadc: SSTORE va9f, vada
    0x2fe2: v2fe2(0xade) = CONST 
    0x3002: JUMP v2fe2(0xade)

    Begin block 0xade
    prev=[0xa5a, 0xa60], succ=[0xae6]
    =================================
    0xadf: vadf(0xae6) = CONST 
    0xae2: vae2(0xd80) = CONST 
    0xae5: vae5_0 = CALLPRIVATE vae2(0xd80), vadf(0xae6)

    Begin block 0xae6
    prev=[0xade], succ=[0xaf4]
    =================================
    0xae9: vae9(0xaf4) = CONST 
    0xaed: vaed(0x0) = CONST 
    0xaef: vaef = SLOAD vaed(0x0)
    0xaf0: vaf0(0x1278) = CONST 
    0xaf3: vaf3_0 = CALLPRIVATE vaf0(0x1278), vaef, vae5_0, vae9(0xaf4)

    Begin block 0xaf4
    prev=[0xae6], succ=[0xb3f]
    =================================
    0xaf7: vaf7(0xb3f) = CONST 
    0xafa: vafa(0x5) = CONST 
    0xafc: vafc(0x0) = CONST 
    0xafe: vafe = CALLER 
    0xaff: vaff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb14: vb14 = AND vaff(0xffffffffffffffffffffffffffffffffffffffff), vafe
    0xb15: vb15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2a: vb2a = AND vb15(0xffffffffffffffffffffffffffffffffffffffff), vb14
    0xb2c: MSTORE vafc(0x0), vb2a
    0xb2d: vb2d(0x20) = CONST 
    0xb2f: vb2f(0x20) = ADD vb2d(0x20), vafc(0x0)
    0xb32: MSTORE vb2f(0x20), vafa(0x5)
    0xb33: vb33(0x20) = CONST 
    0xb35: vb35(0x40) = ADD vb33(0x20), vb2f(0x20)
    0xb36: vb36(0x0) = CONST 
    0xb38: vb38 = SHA3 vb36(0x0), vb35(0x40)
    0xb39: vb39 = SLOAD vb38
    0xb3b: vb3b(0x125a) = CONST 
    0xb3e: vb3e_0 = CALLPRIVATE vb3b(0x125a), vaf3_0, vb39, vaf7(0xb3f)

    Begin block 0xb3f
    prev=[0xaf4], succ=[0xcb8]
    =================================
    0xb40: vb40(0x5) = CONST 
    0xb42: vb42(0x0) = CONST 
    0xb44: vb44 = CALLER 
    0xb45: vb45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5a: vb5a = AND vb45(0xffffffffffffffffffffffffffffffffffffffff), vb44
    0xb5b: vb5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb70: vb70 = AND vb5b(0xffffffffffffffffffffffffffffffffffffffff), vb5a
    0xb72: MSTORE vb42(0x0), vb70
    0xb73: vb73(0x20) = CONST 
    0xb75: vb75(0x20) = ADD vb73(0x20), vb42(0x0)
    0xb78: MSTORE vb75(0x20), vb40(0x5)
    0xb79: vb79(0x20) = CONST 
    0xb7b: vb7b(0x40) = ADD vb79(0x20), vb75(0x20)
    0xb7c: vb7c(0x0) = CONST 
    0xb7e: vb7e = SHA3 vb7c(0x0), vb7b(0x40)
    0xb81: SSTORE vb7e, vb3e_0
    0xb83: vb83(0x0) = CONST 
    0xb85: vb85(0x6) = CONST 
    0xb87: vb87(0x0) = CONST 
    0xb89: vb89 = CALLER 
    0xb8a: vb8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9f: vb9f = AND vb8a(0xffffffffffffffffffffffffffffffffffffffff), vb89
    0xba0: vba0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb5: vbb5 = AND vba0(0xffffffffffffffffffffffffffffffffffffffff), vb9f
    0xbb7: MSTORE vb87(0x0), vbb5
    0xbb8: vbb8(0x20) = CONST 
    0xbba: vbba(0x20) = ADD vbb8(0x20), vb87(0x0)
    0xbbd: MSTORE vbba(0x20), vb85(0x6)
    0xbbe: vbbe(0x20) = CONST 
    0xbc0: vbc0(0x40) = ADD vbbe(0x20), vbba(0x20)
    0xbc1: vbc1(0x0) = CONST 
    0xbc3: vbc3 = SHA3 vbc1(0x0), vbc0(0x40)
    0xbc6: SSTORE vbc3, vb83(0x0)
    0xbc8: vbc8 = TIMESTAMP 
    0xbc9: vbc9(0x7) = CONST 
    0xbcb: vbcb(0x0) = CONST 
    0xbcd: vbcd = CALLER 
    0xbce: vbce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe3: vbe3 = AND vbce(0xffffffffffffffffffffffffffffffffffffffff), vbcd
    0xbe4: vbe4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf9: vbf9 = AND vbe4(0xffffffffffffffffffffffffffffffffffffffff), vbe3
    0xbfb: MSTORE vbcb(0x0), vbf9
    0xbfc: vbfc(0x20) = CONST 
    0xbfe: vbfe(0x20) = ADD vbfc(0x20), vbcb(0x0)
    0xc01: MSTORE vbfe(0x20), vbc9(0x7)
    0xc02: vc02(0x20) = CONST 
    0xc04: vc04(0x40) = ADD vc02(0x20), vbfe(0x20)
    0xc05: vc05(0x0) = CONST 
    0xc07: vc07 = SHA3 vc05(0x0), vc04(0x40)
    0xc0a: SSTORE vc07, vbc8
    0xc0c: vc0c(0xcbd) = CONST 
    0xc0f: vc0f(0x6) = CONST 
    0xc11: vc11(0x0) = CONST 
    0xc13: vc13(0x8) = CONST 
    0xc15: vc15(0x0) = CONST 
    0xc17: vc17 = CALLER 
    0xc18: vc18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2d: vc2d = AND vc18(0xffffffffffffffffffffffffffffffffffffffff), vc17
    0xc2e: vc2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc43: vc43 = AND vc2e(0xffffffffffffffffffffffffffffffffffffffff), vc2d
    0xc45: MSTORE vc15(0x0), vc43
    0xc46: vc46(0x20) = CONST 
    0xc48: vc48(0x20) = ADD vc46(0x20), vc15(0x0)
    0xc4b: MSTORE vc48(0x20), vc13(0x8)
    0xc4c: vc4c(0x20) = CONST 
    0xc4e: vc4e(0x40) = ADD vc4c(0x20), vc48(0x20)
    0xc4f: vc4f(0x0) = CONST 
    0xc51: vc51 = SHA3 vc4f(0x0), vc4e(0x40)
    0xc52: vc52(0x0) = CONST 
    0xc55: vc55 = SLOAD vc51
    0xc57: vc57(0x100) = CONST 
    0xc5a: vc5a(0x1) = EXP vc57(0x100), vc52(0x0)
    0xc5c: vc5c = DIV vc55, vc5a(0x1)
    0xc5d: vc5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc72: vc72 = AND vc5d(0xffffffffffffffffffffffffffffffffffffffff), vc5c
    0xc73: vc73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc88: vc88 = AND vc73(0xffffffffffffffffffffffffffffffffffffffff), vc72
    0xc89: vc89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9e: vc9e = AND vc89(0xffffffffffffffffffffffffffffffffffffffff), vc88
    0xca0: MSTORE vc11(0x0), vc9e
    0xca1: vca1(0x20) = CONST 
    0xca3: vca3(0x20) = ADD vca1(0x20), vc11(0x0)
    0xca6: MSTORE vca3(0x20), vc0f(0x6)
    0xca7: vca7(0x20) = CONST 
    0xca9: vca9(0x40) = ADD vca7(0x20), vca3(0x20)
    0xcaa: vcaa(0x0) = CONST 
    0xcac: vcac = SHA3 vcaa(0x0), vca9(0x40)
    0xcad: vcad = SLOAD vcac
    0xcae: vcae(0xcb8) = CONST 
    0xcb2: vcb2(0x5) = CONST 
    0xcb4: vcb4(0x1278) = CONST 
    0xcb7: vcb7_0 = CALLPRIVATE vcb4(0x1278), vcb2(0x5), vae5_0, vcae(0xcb8)

    Begin block 0xcb8
    prev=[0xb3f], succ=[0xcbd]
    =================================
    0xcb9: vcb9(0x125a) = CONST 
    0xcbc: vcbc_0 = CALLPRIVATE vcb9(0x125a), vcb7_0, vcad, vc0c(0xcbd)

    Begin block 0xcbd
    prev=[0xcb8], succ=[0xd70]
    =================================
    0xcbe: vcbe(0x6) = CONST 
    0xcc0: vcc0(0x0) = CONST 
    0xcc2: vcc2(0x8) = CONST 
    0xcc4: vcc4(0x0) = CONST 
    0xcc6: vcc6 = CALLER 
    0xcc7: vcc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcdc: vcdc = AND vcc7(0xffffffffffffffffffffffffffffffffffffffff), vcc6
    0xcdd: vcdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf2: vcf2 = AND vcdd(0xffffffffffffffffffffffffffffffffffffffff), vcdc
    0xcf4: MSTORE vcc4(0x0), vcf2
    0xcf5: vcf5(0x20) = CONST 
    0xcf7: vcf7(0x20) = ADD vcf5(0x20), vcc4(0x0)
    0xcfa: MSTORE vcf7(0x20), vcc2(0x8)
    0xcfb: vcfb(0x20) = CONST 
    0xcfd: vcfd(0x40) = ADD vcfb(0x20), vcf7(0x20)
    0xcfe: vcfe(0x0) = CONST 
    0xd00: vd00 = SHA3 vcfe(0x0), vcfd(0x40)
    0xd01: vd01(0x0) = CONST 
    0xd04: vd04 = SLOAD vd00
    0xd06: vd06(0x100) = CONST 
    0xd09: vd09(0x1) = EXP vd06(0x100), vd01(0x0)
    0xd0b: vd0b = DIV vd04, vd09(0x1)
    0xd0c: vd0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd21: vd21 = AND vd0c(0xffffffffffffffffffffffffffffffffffffffff), vd0b
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), vd21
    0xd38: vd38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4d: vd4d = AND vd38(0xffffffffffffffffffffffffffffffffffffffff), vd37
    0xd4f: MSTORE vcc0(0x0), vd4d
    0xd50: vd50(0x20) = CONST 
    0xd52: vd52(0x20) = ADD vd50(0x20), vcc0(0x0)
    0xd55: MSTORE vd52(0x20), vcbe(0x6)
    0xd56: vd56(0x20) = CONST 
    0xd58: vd58(0x40) = ADD vd56(0x20), vd52(0x20)
    0xd59: vd59(0x0) = CONST 
    0xd5b: vd5b = SHA3 vd59(0x0), vd58(0x40)
    0xd5e: SSTORE vd5b, vcbc_0
    0xd60: vd60(0xd75) = CONST 
    0xd63: vd63(0x9) = CONST 
    0xd65: vd65 = SLOAD vd63(0x9)
    0xd66: vd66(0xd70) = CONST 
    0xd6a: vd6a(0xa) = CONST 
    0xd6c: vd6c(0x1278) = CONST 
    0xd6f: vd6f_0 = CALLPRIVATE vd6c(0x1278), vd6a(0xa), vae5_0, vd66(0xd70)

    Begin block 0xd70
    prev=[0xcbd], succ=[0xd75]
    =================================
    0xd71: vd71(0x125a) = CONST 
    0xd74: vd74_0 = CALLPRIVATE vd71(0x125a), vd6f_0, vd65, vd60(0xd75)

    Begin block 0xd75
    prev=[0xd70], succ=[0x316]
    =================================
    0xd76: vd76(0x9) = CONST 
    0xd7a: SSTORE vd76(0x9), vd74_0
    0xd7f: JUMP v2e3(0x316)

    Begin block 0x316
    prev=[0xd75], succ=[]
    =================================
    0x317: STOP 

}

function getMyEggs()() public {
    Begin block 0x318
    prev=[], succ=[0x320, 0x324]
    =================================
    0x319: v319 = CALLVALUE 
    0x31b: v31b = ISZERO v319
    0x31c: v31c(0x324) = CONST 
    0x31f: JUMPI v31c(0x324), v31b

    Begin block 0x320
    prev=[0x318], succ=[]
    =================================
    0x320: v320(0x0) = CONST 
    0x323: REVERT v320(0x0), v320(0x0)

    Begin block 0x324
    prev=[0x318], succ=[0x32d]
    =================================
    0x326: v326(0x32d) = CONST 
    0x329: v329(0xd80) = CONST 
    0x32c: v32c_0 = CALLPRIVATE v329(0xd80), v326(0x32d)

    Begin block 0x32d
    prev=[0x324], succ=[]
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

function lastHatch(address)() public {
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
    prev=[0x343], succ=[0xdd8]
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
    0x380: v380(0xdd8) = CONST 
    0x383: JUMP v380(0xdd8)

    Begin block 0xdd8
    prev=[0x34f], succ=[0x384]
    =================================
    0xdd9: vdd9(0x7) = CONST 
    0xddb: vddb(0x20) = CONST 
    0xddd: MSTORE vddb(0x20), vdd9(0x7)
    0xddf: vddf(0x0) = CONST 
    0xde1: MSTORE vddf(0x0), v374
    0xde2: vde2(0x40) = CONST 
    0xde4: vde4(0x0) = CONST 
    0xde6: vde6 = SHA3 vde4(0x0), vde2(0x40)
    0xde7: vde7(0x0) = CONST 
    0xded: vded = SLOAD vde6
    0xdef: JUMP v351(0x384)

    Begin block 0x384
    prev=[0xdd8], succ=[]
    =================================
    0x385: v385(0x40) = CONST 
    0x387: v387 = MLOAD v385(0x40)
    0x38b: MSTORE v387, vded
    0x38c: v38c(0x20) = CONST 
    0x38e: v38e = ADD v38c(0x20), v387
    0x392: v392(0x40) = CONST 
    0x394: v394 = MLOAD v392(0x40)
    0x397: v397 = SUB v38e, v394
    0x399: RETURN v394, v397

}

function buyEggs()() public {
    Begin block 0x39a
    prev=[], succ=[0xdf0]
    =================================
    0x39b: v39b(0x3a2) = CONST 
    0x39e: v39e(0xdf0) = CONST 
    0x3a1: JUMP v39e(0xdf0)

    Begin block 0xdf0
    prev=[0x39a], succ=[0xe09, 0xe0d]
    =================================
    0xdf1: vdf1(0x0) = CONST 
    0xdf3: vdf3(0x4) = CONST 
    0xdf5: vdf5(0x0) = CONST 
    0xdf8: vdf8 = SLOAD vdf3(0x4)
    0xdfa: vdfa(0x100) = CONST 
    0xdfd: vdfd(0x1) = EXP vdfa(0x100), vdf5(0x0)
    0xdff: vdff = DIV vdf8, vdfd(0x1)
    0xe00: ve00(0xff) = CONST 
    0xe02: ve02 = AND ve00(0xff), vdff
    0xe03: ve03 = ISZERO ve02
    0xe04: ve04 = ISZERO ve03
    0xe05: ve05(0xe0d) = CONST 
    0xe08: JUMPI ve05(0xe0d), ve04

    Begin block 0xe09
    prev=[0xdf0], succ=[]
    =================================
    0xe09: ve09(0x0) = CONST 
    0xe0c: REVERT ve09(0x0), ve09(0x0)

    Begin block 0xe0d
    prev=[0xdf0], succ=[0xe32]
    =================================
    0xe0e: ve0e(0xe37) = CONST 
    0xe11: ve11 = CALLVALUE 
    0xe12: ve12(0xe32) = CONST 
    0xe15: ve15 = ADDRESS 
    0xe16: ve16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2b: ve2b = AND ve16(0xffffffffffffffffffffffffffffffffffffffff), ve15
    0xe2c: ve2c = BALANCE ve2b
    0xe2d: ve2d = CALLVALUE 
    0xe2e: ve2e(0x1293) = CONST 
    0xe31: ve31_0 = CALLPRIVATE ve2e(0x1293), ve2d, ve2c, ve12(0xe32)

    Begin block 0xe32
    prev=[0xe0d], succ=[0xe37]
    =================================
    0xe33: ve33(0x722) = CONST 
    0xe36: ve36_0 = CALLPRIVATE ve33(0x722), ve31_0, ve11, ve0e(0xe37)

    Begin block 0xe37
    prev=[0xe32], succ=[0xe46]
    =================================
    0xe3a: ve3a(0xe4b) = CONST 
    0xe3e: ve3e(0xe46) = CONST 
    0xe42: ve42(0x90e) = CONST 
    0xe45: ve45_0 = CALLPRIVATE ve42(0x90e), ve36_0, ve3e(0xe46)

    Begin block 0xe46
    prev=[0xe37], succ=[0xe4b]
    =================================
    0xe47: ve47(0x1293) = CONST 
    0xe4a: ve4a_0 = CALLPRIVATE ve47(0x1293), ve45_0, ve36_0, ve3a(0xe4b)

    Begin block 0xe4b
    prev=[0xe46], succ=[0xe92]
    =================================
    0xe4e: ve4e(0x4) = CONST 
    0xe50: ve50(0x1) = CONST 
    0xe53: ve53 = SLOAD ve4e(0x4)
    0xe55: ve55(0x100) = CONST 
    0xe58: ve58(0x100) = EXP ve55(0x100), ve50(0x1)
    0xe5a: ve5a = DIV ve53, ve58(0x100)
    0xe5b: ve5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe70: ve70 = AND ve5b(0xffffffffffffffffffffffffffffffffffffffff), ve5a
    0xe71: ve71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe86: ve86 = AND ve71(0xffffffffffffffffffffffffffffffffffffffff), ve70
    0xe87: ve87(0x8fc) = CONST 
    0xe8a: ve8a(0xe92) = CONST 
    0xe8d: ve8d = CALLVALUE 
    0xe8e: ve8e(0x90e) = CONST 
    0xe91: ve91_0 = CALLPRIVATE ve8e(0x90e), ve8d, ve8a(0xe92)

    Begin block 0xe92
    prev=[0xe4b], succ=[0xeb4, 0xebd]
    =================================
    0xe95: ve95 = ISZERO ve91_0
    0xe96: ve96 = MUL ve95, ve87(0x8fc)
    0xe98: ve98(0x40) = CONST 
    0xe9a: ve9a = MLOAD ve98(0x40)
    0xe9b: ve9b(0x0) = CONST 
    0xe9d: ve9d(0x40) = CONST 
    0xe9f: ve9f = MLOAD ve9d(0x40)
    0xea2: vea2 = SUB ve9a, ve9f
    0xea7: vea7 = CALL ve96, ve86, ve91_0, ve9f, vea2, ve9f, ve9b(0x0)
    0xead: vead = ISZERO vea7
    0xeaf: veaf = ISZERO vead
    0xeb0: veb0(0xebd) = CONST 
    0xeb3: JUMPI veb0(0xebd), veaf

    Begin block 0xeb4
    prev=[0xe92], succ=[]
    =================================
    0xeb4: veb4 = RETURNDATASIZE 
    0xeb5: veb5(0x0) = CONST 
    0xeb8: RETURNDATACOPY veb5(0x0), veb5(0x0), veb4
    0xeb9: veb9 = RETURNDATASIZE 
    0xeba: veba(0x0) = CONST 
    0xebc: REVERT veba(0x0), veb9

    Begin block 0xebd
    prev=[0xe92], succ=[0xf07]
    =================================
    0xebf: vebf(0xf07) = CONST 
    0xec2: vec2(0x6) = CONST 
    0xec4: vec4(0x0) = CONST 
    0xec6: vec6 = CALLER 
    0xec7: vec7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedc: vedc = AND vec7(0xffffffffffffffffffffffffffffffffffffffff), vec6
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef2: vef2 = AND vedd(0xffffffffffffffffffffffffffffffffffffffff), vedc
    0xef4: MSTORE vec4(0x0), vef2
    0xef5: vef5(0x20) = CONST 
    0xef7: vef7(0x20) = ADD vef5(0x20), vec4(0x0)
    0xefa: MSTORE vef7(0x20), vec2(0x6)
    0xefb: vefb(0x20) = CONST 
    0xefd: vefd(0x40) = ADD vefb(0x20), vef7(0x20)
    0xefe: vefe(0x0) = CONST 
    0xf00: vf00 = SHA3 vefe(0x0), vefd(0x40)
    0xf01: vf01 = SLOAD vf00
    0xf03: vf03(0x125a) = CONST 
    0xf06: vf06_0 = CALLPRIVATE vf03(0x125a), ve4a_0, vf01, vebf(0xf07)

    Begin block 0xf07
    prev=[0xebd], succ=[0x3a2]
    =================================
    0xf08: vf08(0x6) = CONST 
    0xf0a: vf0a(0x0) = CONST 
    0xf0c: vf0c = CALLER 
    0xf0d: vf0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf22: vf22 = AND vf0d(0xffffffffffffffffffffffffffffffffffffffff), vf0c
    0xf23: vf23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf38: vf38 = AND vf23(0xffffffffffffffffffffffffffffffffffffffff), vf22
    0xf3a: MSTORE vf0a(0x0), vf38
    0xf3b: vf3b(0x20) = CONST 
    0xf3d: vf3d(0x20) = ADD vf3b(0x20), vf0a(0x0)
    0xf40: MSTORE vf3d(0x20), vf08(0x6)
    0xf41: vf41(0x20) = CONST 
    0xf43: vf43(0x40) = ADD vf41(0x20), vf3d(0x20)
    0xf44: vf44(0x0) = CONST 
    0xf46: vf46 = SHA3 vf44(0x0), vf43(0x40)
    0xf49: SSTORE vf46, vf06_0
    0xf4c: JUMP v39b(0x3a2)

    Begin block 0x3a2
    prev=[0xf07], succ=[]
    =================================
    0x3a3: STOP 

}

function claimedEggs(address)() public {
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
    prev=[0x3a4], succ=[0xf4d]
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
    0x3e1: v3e1(0xf4d) = CONST 
    0x3e4: JUMP v3e1(0xf4d)

    Begin block 0xf4d
    prev=[0x3b0], succ=[0x3e5]
    =================================
    0xf4e: vf4e(0x6) = CONST 
    0xf50: vf50(0x20) = CONST 
    0xf52: MSTORE vf50(0x20), vf4e(0x6)
    0xf54: vf54(0x0) = CONST 
    0xf56: MSTORE vf54(0x0), v3d5
    0xf57: vf57(0x40) = CONST 
    0xf59: vf59(0x0) = CONST 
    0xf5b: vf5b = SHA3 vf59(0x0), vf57(0x40)
    0xf5c: vf5c(0x0) = CONST 
    0xf62: vf62 = SLOAD vf5b
    0xf64: JUMP v3b2(0x3e5)

    Begin block 0x3e5
    prev=[0xf4d], succ=[]
    =================================
    0x3e6: v3e6(0x40) = CONST 
    0x3e8: v3e8 = MLOAD v3e6(0x40)
    0x3ec: MSTORE v3e8, vf62
    0x3ed: v3ed(0x20) = CONST 
    0x3ef: v3ef = ADD v3ed(0x20), v3e8
    0x3f3: v3f3(0x40) = CONST 
    0x3f5: v3f5 = MLOAD v3f3(0x40)
    0x3f8: v3f8 = SUB v3ef, v3f5
    0x3fa: RETURN v3f5, v3f8

}

function calculateEggBuySimple(uint256)() public {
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
    prev=[0x3fb], succ=[0x426]
    =================================
    0x409: v409(0x426) = CONST 
    0x40c: v40c(0x4) = CONST 
    0x40f: v40f = CALLDATASIZE 
    0x410: v410 = SUB v40f, v40c(0x4)
    0x412: v412 = ADD v40c(0x4), v410
    0x416: v416 = CALLDATALOAD v40c(0x4)
    0x418: v418(0x20) = CONST 
    0x41a: v41a(0x24) = ADD v418(0x20), v40c(0x4)
    0x422: v422(0xf65) = CONST 
    0x425: v425_0 = CALLPRIVATE v422(0xf65), v416, v409(0x426)

    Begin block 0x426
    prev=[0x407], succ=[]
    =================================
    0x427: v427(0x40) = CONST 
    0x429: v429 = MLOAD v427(0x40)
    0x42d: MSTORE v429, v425_0
    0x42e: v42e(0x20) = CONST 
    0x430: v430 = ADD v42e(0x20), v429
    0x434: v434(0x40) = CONST 
    0x436: v436 = MLOAD v434(0x40)
    0x439: v439 = SUB v430, v436
    0x43b: RETURN v436, v439

}

function EGGS_TO_HATCH_1TURTLE()() public {
    Begin block 0x43c
    prev=[], succ=[0x444, 0x448]
    =================================
    0x43d: v43d = CALLVALUE 
    0x43f: v43f = ISZERO v43d
    0x440: v440(0x448) = CONST 
    0x443: JUMPI v440(0x448), v43f

    Begin block 0x444
    prev=[0x43c], succ=[]
    =================================
    0x444: v444(0x0) = CONST 
    0x447: REVERT v444(0x0), v444(0x0)

    Begin block 0x448
    prev=[0x43c], succ=[0xf8f]
    =================================
    0x44a: v44a(0x451) = CONST 
    0x44d: v44d(0xf8f) = CONST 
    0x450: JUMP v44d(0xf8f)

    Begin block 0xf8f
    prev=[0x448], succ=[0x451]
    =================================
    0xf90: vf90(0x0) = CONST 
    0xf92: vf92 = SLOAD vf90(0x0)
    0xf94: JUMP v44a(0x451)

    Begin block 0x451
    prev=[0xf8f], succ=[]
    =================================
    0x452: v452(0x40) = CONST 
    0x454: v454 = MLOAD v452(0x40)
    0x458: MSTORE v454, vf92
    0x459: v459(0x20) = CONST 
    0x45b: v45b = ADD v459(0x20), v454
    0x45f: v45f(0x40) = CONST 
    0x461: v461 = MLOAD v45f(0x40)
    0x464: v464 = SUB v45b, v461
    0x466: RETURN v461, v464

}

function getFreeTurtles()() public {
    Begin block 0x467
    prev=[], succ=[0x46f, 0x473]
    =================================
    0x468: v468 = CALLVALUE 
    0x46a: v46a = ISZERO v468
    0x46b: v46b(0x473) = CONST 
    0x46e: JUMPI v46b(0x473), v46a

    Begin block 0x46f
    prev=[0x467], succ=[]
    =================================
    0x46f: v46f(0x0) = CONST 
    0x472: REVERT v46f(0x0), v46f(0x0)

    Begin block 0x473
    prev=[0x467], succ=[0xf95]
    =================================
    0x475: v475(0x47c) = CONST 
    0x478: v478(0xf95) = CONST 
    0x47b: JUMP v478(0xf95)

    Begin block 0xf95
    prev=[0x473], succ=[0xfac, 0xfb0]
    =================================
    0xf96: vf96(0x4) = CONST 
    0xf98: vf98(0x0) = CONST 
    0xf9b: vf9b = SLOAD vf96(0x4)
    0xf9d: vf9d(0x100) = CONST 
    0xfa0: vfa0(0x1) = EXP vf9d(0x100), vf98(0x0)
    0xfa2: vfa2 = DIV vf9b, vfa0(0x1)
    0xfa3: vfa3(0xff) = CONST 
    0xfa5: vfa5 = AND vfa3(0xff), vfa2
    0xfa6: vfa6 = ISZERO vfa5
    0xfa7: vfa7 = ISZERO vfa6
    0xfa8: vfa8(0xfb0) = CONST 
    0xfab: JUMPI vfa8(0xfb0), vfa7

    Begin block 0xfac
    prev=[0xf95], succ=[]
    =================================
    0xfac: vfac(0x0) = CONST 
    0xfaf: REVERT vfac(0x0), vfac(0x0)

    Begin block 0xfb0
    prev=[0xf95], succ=[0xffa, 0xffe]
    =================================
    0xfb1: vfb1(0x0) = CONST 
    0xfb3: vfb3(0x5) = CONST 
    0xfb5: vfb5(0x0) = CONST 
    0xfb7: vfb7 = CALLER 
    0xfb8: vfb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfcd: vfcd = AND vfb8(0xffffffffffffffffffffffffffffffffffffffff), vfb7
    0xfce: vfce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe3: vfe3 = AND vfce(0xffffffffffffffffffffffffffffffffffffffff), vfcd
    0xfe5: MSTORE vfb5(0x0), vfe3
    0xfe6: vfe6(0x20) = CONST 
    0xfe8: vfe8(0x20) = ADD vfe6(0x20), vfb5(0x0)
    0xfeb: MSTORE vfe8(0x20), vfb3(0x5)
    0xfec: vfec(0x20) = CONST 
    0xfee: vfee(0x40) = ADD vfec(0x20), vfe8(0x20)
    0xfef: vfef(0x0) = CONST 
    0xff1: vff1 = SHA3 vfef(0x0), vfee(0x40)
    0xff2: vff2 = SLOAD vff1
    0xff3: vff3 = EQ vff2, vfb1(0x0)
    0xff4: vff4 = ISZERO vff3
    0xff5: vff5 = ISZERO vff4
    0xff6: vff6(0xffe) = CONST 
    0xff9: JUMPI vff6(0xffe), vff5

    Begin block 0xffa
    prev=[0xfb0], succ=[]
    =================================
    0xffa: vffa(0x0) = CONST 
    0xffd: REVERT vffa(0x0), vffa(0x0)

    Begin block 0xffe
    prev=[0xfb0], succ=[0x47c]
    =================================
    0xfff: vfff = TIMESTAMP 
    0x1000: v1000(0x7) = CONST 
    0x1002: v1002(0x0) = CONST 
    0x1004: v1004 = CALLER 
    0x1005: v1005(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101a: v101a = AND v1005(0xffffffffffffffffffffffffffffffffffffffff), v1004
    0x101b: v101b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1030: v1030 = AND v101b(0xffffffffffffffffffffffffffffffffffffffff), v101a
    0x1032: MSTORE v1002(0x0), v1030
    0x1033: v1033(0x20) = CONST 
    0x1035: v1035(0x20) = ADD v1033(0x20), v1002(0x0)
    0x1038: MSTORE v1035(0x20), v1000(0x7)
    0x1039: v1039(0x20) = CONST 
    0x103b: v103b(0x40) = ADD v1039(0x20), v1035(0x20)
    0x103c: v103c(0x0) = CONST 
    0x103e: v103e = SHA3 v103c(0x0), v103b(0x40)
    0x1041: SSTORE v103e, vfff
    0x1043: v1043(0x1) = CONST 
    0x1045: v1045 = SLOAD v1043(0x1)
    0x1046: v1046(0x5) = CONST 
    0x1048: v1048(0x0) = CONST 
    0x104a: v104a = CALLER 
    0x104b: v104b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1060: v1060 = AND v104b(0xffffffffffffffffffffffffffffffffffffffff), v104a
    0x1061: v1061(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1076: v1076 = AND v1061(0xffffffffffffffffffffffffffffffffffffffff), v1060
    0x1078: MSTORE v1048(0x0), v1076
    0x1079: v1079(0x20) = CONST 
    0x107b: v107b(0x20) = ADD v1079(0x20), v1048(0x0)
    0x107e: MSTORE v107b(0x20), v1046(0x5)
    0x107f: v107f(0x20) = CONST 
    0x1081: v1081(0x40) = ADD v107f(0x20), v107b(0x20)
    0x1082: v1082(0x0) = CONST 
    0x1084: v1084 = SHA3 v1082(0x0), v1081(0x40)
    0x1087: SSTORE v1084, v1045
    0x1089: JUMP v475(0x47c)

    Begin block 0x47c
    prev=[0xffe], succ=[]
    =================================
    0x47d: STOP 

}

function calculateEggSell(uint256)() public {
    Begin block 0x47e
    prev=[], succ=[0x486, 0x48a]
    =================================
    0x47f: v47f = CALLVALUE 
    0x481: v481 = ISZERO v47f
    0x482: v482(0x48a) = CONST 
    0x485: JUMPI v482(0x48a), v481

    Begin block 0x486
    prev=[0x47e], succ=[]
    =================================
    0x486: v486(0x0) = CONST 
    0x489: REVERT v486(0x0), v486(0x0)

    Begin block 0x48a
    prev=[0x47e], succ=[0x4a9]
    =================================
    0x48c: v48c(0x4a9) = CONST 
    0x48f: v48f(0x4) = CONST 
    0x492: v492 = CALLDATASIZE 
    0x493: v493 = SUB v492, v48f(0x4)
    0x495: v495 = ADD v48f(0x4), v493
    0x499: v499 = CALLDATALOAD v48f(0x4)
    0x49b: v49b(0x20) = CONST 
    0x49d: v49d(0x24) = ADD v49b(0x20), v48f(0x4)
    0x4a5: v4a5(0x108a) = CONST 
    0x4a8: v4a8_0 = CALLPRIVATE v4a5(0x108a), v499, v48c(0x4a9)

    Begin block 0x4a9
    prev=[0x48a], succ=[]
    =================================
    0x4aa: v4aa(0x40) = CONST 
    0x4ac: v4ac = MLOAD v4aa(0x40)
    0x4b0: MSTORE v4ac, v4a8_0
    0x4b1: v4b1(0x20) = CONST 
    0x4b3: v4b3 = ADD v4b1(0x20), v4ac
    0x4b7: v4b7(0x40) = CONST 
    0x4b9: v4b9 = MLOAD v4b7(0x40)
    0x4bc: v4bc = SUB v4b3, v4b9
    0x4be: RETURN v4b9, v4bc

}

function referrals(address)() public {
    Begin block 0x4bf
    prev=[], succ=[0x4c7, 0x4cb]
    =================================
    0x4c0: v4c0 = CALLVALUE 
    0x4c2: v4c2 = ISZERO v4c0
    0x4c3: v4c3(0x4cb) = CONST 
    0x4c6: JUMPI v4c3(0x4cb), v4c2

    Begin block 0x4c7
    prev=[0x4bf], succ=[]
    =================================
    0x4c7: v4c7(0x0) = CONST 
    0x4ca: REVERT v4c7(0x0), v4c7(0x0)

    Begin block 0x4cb
    prev=[0x4bf], succ=[0x10b7]
    =================================
    0x4cd: v4cd(0x500) = CONST 
    0x4d0: v4d0(0x4) = CONST 
    0x4d3: v4d3 = CALLDATASIZE 
    0x4d4: v4d4 = SUB v4d3, v4d0(0x4)
    0x4d6: v4d6 = ADD v4d0(0x4), v4d4
    0x4da: v4da = CALLDATALOAD v4d0(0x4)
    0x4db: v4db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f0: v4f0 = AND v4db(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0x4f2: v4f2(0x20) = CONST 
    0x4f4: v4f4(0x24) = ADD v4f2(0x20), v4d0(0x4)
    0x4fc: v4fc(0x10b7) = CONST 
    0x4ff: JUMP v4fc(0x10b7)

    Begin block 0x10b7
    prev=[0x4cb], succ=[0x500]
    =================================
    0x10b8: v10b8(0x8) = CONST 
    0x10ba: v10ba(0x20) = CONST 
    0x10bc: MSTORE v10ba(0x20), v10b8(0x8)
    0x10be: v10be(0x0) = CONST 
    0x10c0: MSTORE v10be(0x0), v4f0
    0x10c1: v10c1(0x40) = CONST 
    0x10c3: v10c3(0x0) = CONST 
    0x10c5: v10c5 = SHA3 v10c3(0x0), v10c1(0x40)
    0x10c6: v10c6(0x0) = CONST 
    0x10ca: v10ca = SLOAD v10c5
    0x10cc: v10cc(0x100) = CONST 
    0x10cf: v10cf(0x1) = EXP v10cc(0x100), v10c6(0x0)
    0x10d1: v10d1 = DIV v10ca, v10cf(0x1)
    0x10d2: v10d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e7: v10e7 = AND v10d2(0xffffffffffffffffffffffffffffffffffffffff), v10d1
    0x10e9: JUMP v4cd(0x500)

    Begin block 0x500
    prev=[0x10b7], succ=[]
    =================================
    0x501: v501(0x40) = CONST 
    0x503: v503 = MLOAD v501(0x40)
    0x506: v506(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x51b: v51b = AND v506(0xffffffffffffffffffffffffffffffffffffffff), v10e7
    0x51c: v51c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x531: v531 = AND v51c(0xffffffffffffffffffffffffffffffffffffffff), v51b
    0x533: MSTORE v503, v531
    0x534: v534(0x20) = CONST 
    0x536: v536 = ADD v534(0x20), v503
    0x53a: v53a(0x40) = CONST 
    0x53c: v53c = MLOAD v53a(0x40)
    0x53f: v53f = SUB v536, v53c
    0x541: RETURN v53c, v53f

}

function hatcheryTurtles(address)() public {
    Begin block 0x542
    prev=[], succ=[0x54a, 0x54e]
    =================================
    0x543: v543 = CALLVALUE 
    0x545: v545 = ISZERO v543
    0x546: v546(0x54e) = CONST 
    0x549: JUMPI v546(0x54e), v545

    Begin block 0x54a
    prev=[0x542], succ=[]
    =================================
    0x54a: v54a(0x0) = CONST 
    0x54d: REVERT v54a(0x0), v54a(0x0)

    Begin block 0x54e
    prev=[0x542], succ=[0x10ea]
    =================================
    0x550: v550(0x583) = CONST 
    0x553: v553(0x4) = CONST 
    0x556: v556 = CALLDATASIZE 
    0x557: v557 = SUB v556, v553(0x4)
    0x559: v559 = ADD v553(0x4), v557
    0x55d: v55d = CALLDATALOAD v553(0x4)
    0x55e: v55e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x573: v573 = AND v55e(0xffffffffffffffffffffffffffffffffffffffff), v55d
    0x575: v575(0x20) = CONST 
    0x577: v577(0x24) = ADD v575(0x20), v553(0x4)
    0x57f: v57f(0x10ea) = CONST 
    0x582: JUMP v57f(0x10ea)

    Begin block 0x10ea
    prev=[0x54e], succ=[0x583]
    =================================
    0x10eb: v10eb(0x5) = CONST 
    0x10ed: v10ed(0x20) = CONST 
    0x10ef: MSTORE v10ed(0x20), v10eb(0x5)
    0x10f1: v10f1(0x0) = CONST 
    0x10f3: MSTORE v10f1(0x0), v573
    0x10f4: v10f4(0x40) = CONST 
    0x10f6: v10f6(0x0) = CONST 
    0x10f8: v10f8 = SHA3 v10f6(0x0), v10f4(0x40)
    0x10f9: v10f9(0x0) = CONST 
    0x10ff: v10ff = SLOAD v10f8
    0x1101: JUMP v550(0x583)

    Begin block 0x583
    prev=[0x10ea], succ=[]
    =================================
    0x584: v584(0x40) = CONST 
    0x586: v586 = MLOAD v584(0x40)
    0x58a: MSTORE v586, v10ff
    0x58b: v58b(0x20) = CONST 
    0x58d: v58d = ADD v58b(0x20), v586
    0x591: v591(0x40) = CONST 
    0x593: v593 = MLOAD v591(0x40)
    0x596: v596 = SUB v58d, v593
    0x598: RETURN v593, v596

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x599
    prev=[], succ=[0x5a1, 0x5a5]
    =================================
    0x59a: v59a = CALLVALUE 
    0x59c: v59c = ISZERO v59a
    0x59d: v59d(0x5a5) = CONST 
    0x5a0: JUMPI v59d(0x5a5), v59c

    Begin block 0x5a1
    prev=[0x599], succ=[]
    =================================
    0x5a1: v5a1(0x0) = CONST 
    0x5a4: REVERT v5a1(0x0), v5a1(0x0)

    Begin block 0x5a5
    prev=[0x599], succ=[0x5da]
    =================================
    0x5a7: v5a7(0x5da) = CONST 
    0x5aa: v5aa(0x4) = CONST 
    0x5ad: v5ad = CALLDATASIZE 
    0x5ae: v5ae = SUB v5ad, v5aa(0x4)
    0x5b0: v5b0 = ADD v5aa(0x4), v5ae
    0x5b4: v5b4 = CALLDATALOAD v5aa(0x4)
    0x5b5: v5b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ca: v5ca = AND v5b5(0xffffffffffffffffffffffffffffffffffffffff), v5b4
    0x5cc: v5cc(0x20) = CONST 
    0x5ce: v5ce(0x24) = ADD v5cc(0x20), v5aa(0x4)
    0x5d6: v5d6(0x1102) = CONST 
    0x5d9: v5d9_0 = CALLPRIVATE v5d6(0x1102), v5ca, v5a7(0x5da)

    Begin block 0x5da
    prev=[0x5a5], succ=[]
    =================================
    0x5db: v5db(0x40) = CONST 
    0x5dd: v5dd = MLOAD v5db(0x40)
    0x5e1: MSTORE v5dd, v5d9_0
    0x5e2: v5e2(0x20) = CONST 
    0x5e4: v5e4 = ADD v5e2(0x20), v5dd
    0x5e8: v5e8(0x40) = CONST 
    0x5ea: v5ea = MLOAD v5e8(0x40)
    0x5ed: v5ed = SUB v5e4, v5ea
    0x5ef: RETURN v5ea, v5ed

}

function STARTING_TURTLES()() public {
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
    prev=[0x5f0], succ=[0x11ac]
    =================================
    0x5fe: v5fe(0x605) = CONST 
    0x601: v601(0x11ac) = CONST 
    0x604: JUMP v601(0x11ac)

    Begin block 0x11ac
    prev=[0x5fc], succ=[0x605]
    =================================
    0x11ad: v11ad(0x1) = CONST 
    0x11af: v11af = SLOAD v11ad(0x1)
    0x11b1: JUMP v5fe(0x605)

    Begin block 0x605
    prev=[0x11ac], succ=[]
    =================================
    0x606: v606(0x40) = CONST 
    0x608: v608 = MLOAD v606(0x40)
    0x60c: MSTORE v608, v11af
    0x60d: v60d(0x20) = CONST 
    0x60f: v60f = ADD v60d(0x20), v608
    0x613: v613(0x40) = CONST 
    0x615: v615 = MLOAD v613(0x40)
    0x618: v618 = SUB v60f, v615
    0x61a: RETURN v615, v618

}

function creatorAddress()() public {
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
    prev=[0x61b], succ=[0x11b2]
    =================================
    0x629: v629(0x630) = CONST 
    0x62c: v62c(0x11b2) = CONST 
    0x62f: JUMP v62c(0x11b2)

    Begin block 0x11b2
    prev=[0x627], succ=[0x630]
    =================================
    0x11b3: v11b3(0x4) = CONST 
    0x11b5: v11b5(0x1) = CONST 
    0x11b8: v11b8 = SLOAD v11b3(0x4)
    0x11ba: v11ba(0x100) = CONST 
    0x11bd: v11bd(0x100) = EXP v11ba(0x100), v11b5(0x1)
    0x11bf: v11bf = DIV v11b8, v11bd(0x100)
    0x11c0: v11c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d5: v11d5 = AND v11c0(0xffffffffffffffffffffffffffffffffffffffff), v11bf
    0x11d7: JUMP v629(0x630)

    Begin block 0x630
    prev=[0x11b2], succ=[]
    =================================
    0x631: v631(0x40) = CONST 
    0x633: v633 = MLOAD v631(0x40)
    0x636: v636(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64b: v64b = AND v636(0xffffffffffffffffffffffffffffffffffffffff), v11d5
    0x64c: v64c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x661: v661 = AND v64c(0xffffffffffffffffffffffffffffffffffffffff), v64b
    0x663: MSTORE v633, v661
    0x664: v664(0x20) = CONST 
    0x666: v666 = ADD v664(0x20), v633
    0x66a: v66a(0x40) = CONST 
    0x66c: v66c = MLOAD v66a(0x40)
    0x66f: v66f = SUB v666, v66c
    0x671: RETURN v66c, v66f

}

function getMyTurtles()() public {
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
    prev=[0x672], succ=[0x11d8]
    =================================
    0x680: v680(0x687) = CONST 
    0x683: v683(0x11d8) = CONST 
    0x686: JUMP v683(0x11d8)

    Begin block 0x11d8
    prev=[0x67e], succ=[0x687]
    =================================
    0x11d9: v11d9(0x0) = CONST 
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
    0x121a: v121a = SLOAD v1219
    0x121e: JUMP v680(0x687)

    Begin block 0x687
    prev=[0x11d8], succ=[]
    =================================
    0x688: v688(0x40) = CONST 
    0x68a: v68a = MLOAD v688(0x40)
    0x68e: MSTORE v68a, v121a
    0x68f: v68f(0x20) = CONST 
    0x691: v691 = ADD v68f(0x20), v68a
    0x695: v695(0x40) = CONST 
    0x697: v697 = MLOAD v695(0x40)
    0x69a: v69a = SUB v691, v697
    0x69c: RETURN v697, v69a

}

function 0x6cf(v6cfarg0, v6cfarg1, v6cfarg2, v6cfarg3) private {
    Begin block 0x6cf
    prev=[], succ=[0x6e0]
    =================================
    0x6d0: v6d0(0x0) = CONST 
    0x6d2: v6d2(0x719) = CONST 
    0x6d5: v6d5(0x6e0) = CONST 
    0x6d8: v6d8(0x2) = CONST 
    0x6da: v6da = SLOAD v6d8(0x2)
    0x6dc: v6dc(0x121f) = CONST 
    0x6df: v6df_0 = CALLPRIVATE v6dc(0x121f), v6cfarg0, v6da, v6d5(0x6e0)

    Begin block 0x6e0
    prev=[0x6cf], succ=[0x6f8]
    =================================
    0x6e1: v6e1(0x714) = CONST 
    0x6e4: v6e4(0x3) = CONST 
    0x6e6: v6e6 = SLOAD v6e4(0x3)
    0x6e7: v6e7(0x70f) = CONST 
    0x6ea: v6ea(0x709) = CONST 
    0x6ed: v6ed(0x6f8) = CONST 
    0x6f0: v6f0(0x2) = CONST 
    0x6f2: v6f2 = SLOAD v6f0(0x2)
    0x6f4: v6f4(0x121f) = CONST 
    0x6f7: v6f7_0 = CALLPRIVATE v6f4(0x121f), v6cfarg1, v6f2, v6ed(0x6f8)

    Begin block 0x6f8
    prev=[0x6e0], succ=[0x704]
    =================================
    0x6f9: v6f9(0x704) = CONST 
    0x6fc: v6fc(0x3) = CONST 
    0x6fe: v6fe = SLOAD v6fc(0x3)
    0x700: v700(0x121f) = CONST 
    0x703: v703_0 = CALLPRIVATE v700(0x121f), v6cfarg2, v6fe, v6f9(0x704)

    Begin block 0x704
    prev=[0x6f8], succ=[0x709]
    =================================
    0x705: v705(0x125a) = CONST 
    0x708: v708_0 = CALLPRIVATE v705(0x125a), v703_0, v6f7_0, v6ea(0x709)

    Begin block 0x709
    prev=[0x704], succ=[0x70f]
    =================================
    0x70b: v70b(0x1278) = CONST 
    0x70e: v70e_0 = CALLPRIVATE v70b(0x1278), v6cfarg2, v708_0, v6e7(0x70f)

    Begin block 0x70f
    prev=[0x709], succ=[0x714]
    =================================
    0x710: v710(0x125a) = CONST 
    0x713: v713_0 = CALLPRIVATE v710(0x125a), v70e_0, v6e6, v6e1(0x714)

    Begin block 0x714
    prev=[0x70f], succ=[0x719]
    =================================
    0x715: v715(0x1278) = CONST 
    0x718: v718_0 = CALLPRIVATE v715(0x1278), v713_0, v6df_0, v6d2(0x719)

    Begin block 0x719
    prev=[0x714], succ=[]
    =================================
    0x721: RETURNPRIVATE v6cfarg3, v718_0

}

function 0x722(v722arg0, v722arg1, v722arg2) private {
    Begin block 0x722
    prev=[], succ=[0x731]
    =================================
    0x723: v723(0x0) = CONST 
    0x725: v725(0x731) = CONST 
    0x72a: v72a(0x9) = CONST 
    0x72c: v72c = SLOAD v72a(0x9)
    0x72d: v72d(0x6cf) = CONST 
    0x730: v730_0 = CALLPRIVATE v72d(0x6cf), v72c, v722arg0, v722arg1, v725(0x731)

    Begin block 0x731
    prev=[0x722], succ=[]
    =================================
    0x738: RETURNPRIVATE v722arg2, v730_0

}

function 0x73f(v73farg0) private {
    Begin block 0x73f
    prev=[], succ=[0x75b, 0x75f]
    =================================
    0x740: v740(0x0) = CONST 
    0x743: v743(0x0) = CONST 
    0x745: v745(0x4) = CONST 
    0x747: v747(0x0) = CONST 
    0x74a: v74a = SLOAD v745(0x4)
    0x74c: v74c(0x100) = CONST 
    0x74f: v74f(0x1) = EXP v74c(0x100), v747(0x0)
    0x751: v751 = DIV v74a, v74f(0x1)
    0x752: v752(0xff) = CONST 
    0x754: v754 = AND v752(0xff), v751
    0x755: v755 = ISZERO v754
    0x756: v756 = ISZERO v755
    0x757: v757(0x75f) = CONST 
    0x75a: JUMPI v757(0x75f), v756

    Begin block 0x75b
    prev=[0x73f], succ=[]
    =================================
    0x75b: v75b(0x0) = CONST 
    0x75e: REVERT v75b(0x0), v75b(0x0)

    Begin block 0x75f
    prev=[0x73f], succ=[0x767]
    =================================
    0x760: v760(0x767) = CONST 
    0x763: v763(0xd80) = CONST 
    0x766: v766_0 = CALLPRIVATE v763(0xd80), v760(0x767)

    Begin block 0x767
    prev=[0x75f], succ=[0x772]
    =================================
    0x76a: v76a(0x772) = CONST 
    0x76e: v76e(0x108a) = CONST 
    0x771: v771_0 = CALLPRIVATE v76e(0x108a), v766_0, v76a(0x772)

    Begin block 0x772
    prev=[0x767], succ=[0x77d]
    =================================
    0x775: v775(0x77d) = CONST 
    0x779: v779(0x90e) = CONST 
    0x77c: v77c_0 = CALLPRIVATE v779(0x90e), v771_0, v775(0x77d)

    Begin block 0x77d
    prev=[0x772], succ=[0x814]
    =================================
    0x780: v780(0x0) = CONST 
    0x782: v782(0x6) = CONST 
    0x784: v784(0x0) = CONST 
    0x786: v786 = CALLER 
    0x787: v787(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79c: v79c = AND v787(0xffffffffffffffffffffffffffffffffffffffff), v786
    0x79d: v79d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b2: v7b2 = AND v79d(0xffffffffffffffffffffffffffffffffffffffff), v79c
    0x7b4: MSTORE v784(0x0), v7b2
    0x7b5: v7b5(0x20) = CONST 
    0x7b7: v7b7(0x20) = ADD v7b5(0x20), v784(0x0)
    0x7ba: MSTORE v7b7(0x20), v782(0x6)
    0x7bb: v7bb(0x20) = CONST 
    0x7bd: v7bd(0x40) = ADD v7bb(0x20), v7b7(0x20)
    0x7be: v7be(0x0) = CONST 
    0x7c0: v7c0 = SHA3 v7be(0x0), v7bd(0x40)
    0x7c3: SSTORE v7c0, v780(0x0)
    0x7c5: v7c5 = TIMESTAMP 
    0x7c6: v7c6(0x7) = CONST 
    0x7c8: v7c8(0x0) = CONST 
    0x7ca: v7ca = CALLER 
    0x7cb: v7cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e0: v7e0 = AND v7cb(0xffffffffffffffffffffffffffffffffffffffff), v7ca
    0x7e1: v7e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f6: v7f6 = AND v7e1(0xffffffffffffffffffffffffffffffffffffffff), v7e0
    0x7f8: MSTORE v7c8(0x0), v7f6
    0x7f9: v7f9(0x20) = CONST 
    0x7fb: v7fb(0x20) = ADD v7f9(0x20), v7c8(0x0)
    0x7fe: MSTORE v7fb(0x20), v7c6(0x7)
    0x7ff: v7ff(0x20) = CONST 
    0x801: v801(0x40) = ADD v7ff(0x20), v7fb(0x20)
    0x802: v802(0x0) = CONST 
    0x804: v804 = SHA3 v802(0x0), v801(0x40)
    0x807: SSTORE v804, v7c5
    0x809: v809(0x814) = CONST 
    0x80c: v80c(0x9) = CONST 
    0x80e: v80e = SLOAD v80c(0x9)
    0x810: v810(0x125a) = CONST 
    0x813: v813_0 = CALLPRIVATE v810(0x125a), v766_0, v80e, v809(0x814)

    Begin block 0x814
    prev=[0x77d], succ=[0x879, 0x882]
    =================================
    0x815: v815(0x9) = CONST 
    0x819: SSTORE v815(0x9), v813_0
    0x81b: v81b(0x4) = CONST 
    0x81d: v81d(0x1) = CONST 
    0x820: v820 = SLOAD v81b(0x4)
    0x822: v822(0x100) = CONST 
    0x825: v825(0x100) = EXP v822(0x100), v81d(0x1)
    0x827: v827 = DIV v820, v825(0x100)
    0x828: v828(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x83d: v83d = AND v828(0xffffffffffffffffffffffffffffffffffffffff), v827
    0x83e: v83e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x853: v853 = AND v83e(0xffffffffffffffffffffffffffffffffffffffff), v83d
    0x854: v854(0x8fc) = CONST 
    0x85a: v85a = ISZERO v77c_0
    0x85b: v85b = MUL v85a, v854(0x8fc)
    0x85d: v85d(0x40) = CONST 
    0x85f: v85f = MLOAD v85d(0x40)
    0x860: v860(0x0) = CONST 
    0x862: v862(0x40) = CONST 
    0x864: v864 = MLOAD v862(0x40)
    0x867: v867 = SUB v85f, v864
    0x86c: v86c = CALL v85b, v853, v77c_0, v864, v867, v864, v860(0x0)
    0x872: v872 = ISZERO v86c
    0x874: v874 = ISZERO v872
    0x875: v875(0x882) = CONST 
    0x878: JUMPI v875(0x882), v874

    Begin block 0x879
    prev=[0x814], succ=[]
    =================================
    0x879: v879 = RETURNDATASIZE 
    0x87a: v87a(0x0) = CONST 
    0x87d: RETURNDATACOPY v87a(0x0), v87a(0x0), v879
    0x87e: v87e = RETURNDATASIZE 
    0x87f: v87f(0x0) = CONST 
    0x881: REVERT v87f(0x0), v87e

    Begin block 0x882
    prev=[0x814], succ=[0x8a7]
    =================================
    0x884: v884 = CALLER 
    0x885: v885(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89a: v89a = AND v885(0xffffffffffffffffffffffffffffffffffffffff), v884
    0x89b: v89b(0x8fc) = CONST 
    0x89e: v89e(0x8a7) = CONST 
    0x8a3: v8a3(0x1293) = CONST 
    0x8a6: v8a6_0 = CALLPRIVATE v8a3(0x1293), v77c_0, v771_0, v89e(0x8a7)

    Begin block 0x8a7
    prev=[0x882], succ=[0x8c9, 0x8d2]
    =================================
    0x8aa: v8aa = ISZERO v8a6_0
    0x8ab: v8ab = MUL v8aa, v89b(0x8fc)
    0x8ad: v8ad(0x40) = CONST 
    0x8af: v8af = MLOAD v8ad(0x40)
    0x8b0: v8b0(0x0) = CONST 
    0x8b2: v8b2(0x40) = CONST 
    0x8b4: v8b4 = MLOAD v8b2(0x40)
    0x8b7: v8b7 = SUB v8af, v8b4
    0x8bc: v8bc = CALL v8ab, v89a, v8a6_0, v8b4, v8b7, v8b4, v8b0(0x0)
    0x8c2: v8c2 = ISZERO v8bc
    0x8c4: v8c4 = ISZERO v8c2
    0x8c5: v8c5(0x8d2) = CONST 
    0x8c8: JUMPI v8c5(0x8d2), v8c4

    Begin block 0x8c9
    prev=[0x8a7], succ=[]
    =================================
    0x8c9: v8c9 = RETURNDATASIZE 
    0x8ca: v8ca(0x0) = CONST 
    0x8cd: RETURNDATACOPY v8ca(0x0), v8ca(0x0), v8c9
    0x8ce: v8ce = RETURNDATASIZE 
    0x8cf: v8cf(0x0) = CONST 
    0x8d1: REVERT v8cf(0x0), v8ce

    Begin block 0x8d2
    prev=[0x8a7], succ=[]
    =================================
    0x8d7: RETURNPRIVATE v73farg0

}

function 0x90e(v90earg0, v90earg1) private {
    Begin block 0x90e
    prev=[], succ=[0x91e]
    =================================
    0x90f: v90f(0x0) = CONST 
    0x911: v911(0x925) = CONST 
    0x914: v914(0x91e) = CONST 
    0x918: v918(0x4) = CONST 
    0x91a: v91a(0x121f) = CONST 
    0x91d: v91d_0 = CALLPRIVATE v91a(0x121f), v918(0x4), v90earg0, v914(0x91e)

    Begin block 0x91e
    prev=[0x90e], succ=[0x925]
    =================================
    0x91f: v91f(0x64) = CONST 
    0x921: v921(0x1278) = CONST 
    0x924: v924_0 = CALLPRIVATE v921(0x1278), v91f(0x64), v91d_0, v911(0x925)

    Begin block 0x925
    prev=[0x91e], succ=[]
    =================================
    0x92b: RETURNPRIVATE v90earg1, v924_0

}

function 0xd80(vd80arg0) private {
    Begin block 0xd80
    prev=[], succ=[0xdce]
    =================================
    0xd81: vd81(0x0) = CONST 
    0xd83: vd83(0xdd3) = CONST 
    0xd86: vd86(0x6) = CONST 
    0xd88: vd88(0x0) = CONST 
    0xd8a: vd8a = CALLER 
    0xd8b: vd8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda0: vda0 = AND vd8b(0xffffffffffffffffffffffffffffffffffffffff), vd8a
    0xda1: vda1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb6: vdb6 = AND vda1(0xffffffffffffffffffffffffffffffffffffffff), vda0
    0xdb8: MSTORE vd88(0x0), vdb6
    0xdb9: vdb9(0x20) = CONST 
    0xdbb: vdbb(0x20) = ADD vdb9(0x20), vd88(0x0)
    0xdbe: MSTORE vdbb(0x20), vd86(0x6)
    0xdbf: vdbf(0x20) = CONST 
    0xdc1: vdc1(0x40) = ADD vdbf(0x20), vdbb(0x20)
    0xdc2: vdc2(0x0) = CONST 
    0xdc4: vdc4 = SHA3 vdc2(0x0), vdc1(0x40)
    0xdc5: vdc5 = SLOAD vdc4
    0xdc6: vdc6(0xdce) = CONST 
    0xdc9: vdc9 = CALLER 
    0xdca: vdca(0x1102) = CONST 
    0xdcd: vdcd_0 = CALLPRIVATE vdca(0x1102), vdc9, vdc6(0xdce)

    Begin block 0xdce
    prev=[0xd80], succ=[0xdd3]
    =================================
    0xdcf: vdcf(0x125a) = CONST 
    0xdd2: vdd2_0 = CALLPRIVATE vdcf(0x125a), vdcd_0, vdc5, vd83(0xdd3)

    Begin block 0xdd3
    prev=[0xdce], succ=[]
    =================================
    0xdd7: RETURNPRIVATE vd80arg0, vdd2_0

}

function 0xf65(vf65arg0, vf65arg1) private {
    Begin block 0xf65
    prev=[], succ=[0xf88]
    =================================
    0xf66: vf66(0x0) = CONST 
    0xf68: vf68(0xf88) = CONST 
    0xf6c: vf6c = ADDRESS 
    0xf6d: vf6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf82: vf82 = AND vf6d(0xffffffffffffffffffffffffffffffffffffffff), vf6c
    0xf83: vf83 = BALANCE vf82
    0xf84: vf84(0x722) = CONST 
    0xf87: vf87_0 = CALLPRIVATE vf84(0x722), vf83, vf65arg0, vf68(0xf88)

    Begin block 0xf88
    prev=[0xf65], succ=[]
    =================================
    0xf8e: RETURNPRIVATE vf65arg1, vf87_0

}

