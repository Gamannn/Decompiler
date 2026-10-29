// ---- Gigahorse recovered facts ----
// Contract: b04_contract_183
// Public functions (22):
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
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
// Storage (10 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x3, bytes 1-20, width 20 bytes (address-sized)   [stor0x3_1_20]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (1):
//   hatchEggs(address) guarded by 0x7
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1e33c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1073c: v1073c(0x1e33c) = CONST 
    0x1075c: JUMPI v1073c(0x1e33c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1ed3c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa0f8168) = CONST 
    0x3c: v3c = EQ v37(0xa0f8168), v35
    0x1113c: v1113c(0x1ed3c) = CONST 
    0x1115c: JUMPI v1113c(0x1ed3c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1f73c]
    =================================
    0x42: v42(0x12065fe0) = CONST 
    0x47: v47 = EQ v42(0x12065fe0), v35
    0x11b3c: v11b3c(0x1f73c) = CONST 
    0x11b5c: JUMPI v11b3c(0x1f73c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2013c]
    =================================
    0x4d: v4d(0x158ef93e) = CONST 
    0x52: v52 = EQ v4d(0x158ef93e), v35
    0x1253c: v1253c(0x2013c) = CONST 
    0x1255c: JUMPI v1253c(0x2013c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x20b3c]
    =================================
    0x58: v58(0x229824c4) = CONST 
    0x5d: v5d = EQ v58(0x229824c4), v35
    0x12f3c: v12f3c(0x20b3c) = CONST 
    0x12f5c: JUMPI v12f3c(0x20b3c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2153c]
    =================================
    0x63: v63(0x26fd8422) = CONST 
    0x68: v68 = EQ v63(0x26fd8422), v35
    0x1393c: v1393c(0x2153c) = CONST 
    0x1395c: JUMPI v1393c(0x2153c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x21f3c]
    =================================
    0x6e: v6e(0x2e9392bb) = CONST 
    0x73: v73 = EQ v6e(0x2e9392bb), v35
    0x1433c: v1433c(0x21f3c) = CONST 
    0x1435c: JUMPI v1433c(0x21f3c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2293c]
    =================================
    0x79: v79(0x3955f0fe) = CONST 
    0x7e: v7e = EQ v79(0x3955f0fe), v35
    0x14d3c: v14d3c(0x2293c) = CONST 
    0x14d5c: JUMPI v14d3c(0x2293c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2333c]
    =================================
    0x84: v84(0x3b653755) = CONST 
    0x89: v89 = EQ v84(0x3b653755), v35
    0x1573c: v1573c(0x2333c) = CONST 
    0x1575c: JUMPI v1573c(0x2333c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x23d3c]
    =================================
    0x8f: v8f(0x3bc0461a) = CONST 
    0x94: v94 = EQ v8f(0x3bc0461a), v35
    0x1613c: v1613c(0x23d3c) = CONST 
    0x1615c: JUMPI v1613c(0x23d3c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2473c]
    =================================
    0x9a: v9a(0x3ec862a8) = CONST 
    0x9f: v9f = EQ v9a(0x3ec862a8), v35
    0x16b3c: v16b3c(0x2473c) = CONST 
    0x16b5c: JUMPI v16b3c(0x2473c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2513c]
    =================================
    0xa5: va5(0x43ce7422) = CONST 
    0xaa: vaa = EQ va5(0x43ce7422), v35
    0x1753c: v1753c(0x2513c) = CONST 
    0x1755c: JUMPI v1753c(0x2513c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x25b3c]
    =================================
    0xb0: vb0(0x467ece79) = CONST 
    0xb5: vb5 = EQ vb0(0x467ece79), v35
    0x17f3c: v17f3c(0x25b3c) = CONST 
    0x17f5c: JUMPI v17f3c(0x25b3c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2653c]
    =================================
    0xbb: vbb(0x4f74acfe) = CONST 
    0xc0: vc0 = EQ vbb(0x4f74acfe), v35
    0x1893c: v1893c(0x2653c) = CONST 
    0x1895c: JUMPI v1893c(0x2653c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x26f3c]
    =================================
    0xc6: vc6(0x72670361) = CONST 
    0xcb: vcb = EQ vc6(0x72670361), v35
    0x1933c: v1933c(0x26f3c) = CONST 
    0x1935c: JUMPI v1933c(0x26f3c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2793c]
    =================================
    0xd1: vd1(0x732e77d0) = CONST 
    0xd6: vd6 = EQ vd1(0x732e77d0), v35
    0x19d3c: v19d3c(0x2793c) = CONST 
    0x19d5c: JUMPI v19d3c(0x2793c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2833c]
    =================================
    0xdc: vdc(0x7e2cb974) = CONST 
    0xe1: ve1 = EQ vdc(0x7e2cb974), v35
    0x1a73c: v1a73c(0x2833c) = CONST 
    0x1a75c: JUMPI v1a73c(0x2833c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x28d3c]
    =================================
    0xe7: ve7(0x7e56fde5) = CONST 
    0xec: vec = EQ ve7(0x7e56fde5), v35
    0x1b13c: v1b13c(0x28d3c) = CONST 
    0x1b15c: JUMPI v1b13c(0x28d3c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2973c]
    =================================
    0xf2: vf2(0x8e316327) = CONST 
    0xf7: vf7 = EQ vf2(0x8e316327), v35
    0x1bb3c: v1bb3c(0x2973c) = CONST 
    0x1bb5c: JUMPI v1bb3c(0x2973c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2a13c]
    =================================
    0xfd: vfd(0x9ca423b3) = CONST 
    0x102: v102 = EQ vfd(0x9ca423b3), v35
    0x1c53c: v1c53c(0x2a13c) = CONST 
    0x1c55c: JUMPI v1c53c(0x2a13c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2ab3c]
    =================================
    0x108: v108(0xc2127e03) = CONST 
    0x10d: v10d = EQ v108(0xc2127e03), v35
    0x1cf3c: v1cf3c(0x2ab3c) = CONST 
    0x1cf5c: JUMPI v1cf3c(0x2ab3c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x1e33c, 0x2b53c]
    =================================
    0x113: v113(0xd7c8843b) = CONST 
    0x118: v118 = EQ v113(0xd7c8843b), v35
    0x1d93c: v1d93c(0x2b53c) = CONST 
    0x1d95c: JUMPI v1d93c(0x2b53c), v118

    Begin block 0x1e33c
    prev=[0x0, 0x112], succ=[]
    =================================
    0x1e35c: v1e35c(0x11d) = CONST 
    0x1e37c: CALLPRIVATE v1e35c(0x11d)

    Begin block 0x2b53c
    prev=[0x112], succ=[]
    =================================
    0x2b55c: v2b55c(0x5ee) = CONST 
    0x2b57c: CALLPRIVATE v2b55c(0x5ee)

    Begin block 0x2ab3c
    prev=[0x107], succ=[]
    =================================
    0x2ab5c: v2ab5c(0x5c3) = CONST 
    0x2ab7c: CALLPRIVATE v2ab5c(0x5c3)

    Begin block 0x2a13c
    prev=[0xfc], succ=[]
    =================================
    0x2a15c: v2a15c(0x540) = CONST 
    0x2a17c: CALLPRIVATE v2a15c(0x540)

    Begin block 0x2973c
    prev=[0xf1], succ=[]
    =================================
    0x2975c: v2975c(0x4ff) = CONST 
    0x2977c: CALLPRIVATE v2975c(0x4ff)

    Begin block 0x28d3c
    prev=[0xe6], succ=[]
    =================================
    0x28d5c: v28d5c(0x4be) = CONST 
    0x28d7c: CALLPRIVATE v28d5c(0x4be)

    Begin block 0x2833c
    prev=[0xdb], succ=[]
    =================================
    0x2835c: v2835c(0x467) = CONST 
    0x2837c: CALLPRIVATE v2835c(0x467)

    Begin block 0x2793c
    prev=[0xd0], succ=[]
    =================================
    0x2795c: v2795c(0x43c) = CONST 
    0x2797c: CALLPRIVATE v2795c(0x43c)

    Begin block 0x26f3c
    prev=[0xc5], succ=[]
    =================================
    0x26f5c: v26f5c(0x3e5) = CONST 
    0x26f7c: CALLPRIVATE v26f5c(0x3e5)

    Begin block 0x2653c
    prev=[0xba], succ=[]
    =================================
    0x2655c: v2655c(0x3db) = CONST 
    0x2657c: CALLPRIVATE v2655c(0x3db)

    Begin block 0x25b3c
    prev=[0xaf], succ=[]
    =================================
    0x25b5c: v25b5c(0x384) = CONST 
    0x25b7c: CALLPRIVATE v25b5c(0x384)

    Begin block 0x2513c
    prev=[0xa4], succ=[]
    =================================
    0x2515c: v2515c(0x359) = CONST 
    0x2517c: CALLPRIVATE v2515c(0x359)

    Begin block 0x2473c
    prev=[0x99], succ=[]
    =================================
    0x2475c: v2475c(0x316) = CONST 
    0x2477c: CALLPRIVATE v2475c(0x316)

    Begin block 0x23d3c
    prev=[0x8e], succ=[]
    =================================
    0x23d5c: v23d5c(0x2d5) = CONST 
    0x23d7c: CALLPRIVATE v23d5c(0x2d5)

    Begin block 0x2333c
    prev=[0x83], succ=[]
    =================================
    0x2335c: v2335c(0x2b5) = CONST 
    0x2337c: CALLPRIVATE v2335c(0x2b5)

    Begin block 0x2293c
    prev=[0x78], succ=[]
    =================================
    0x2295c: v2295c(0x29e) = CONST 
    0x2297c: CALLPRIVATE v2295c(0x29e)

    Begin block 0x21f3c
    prev=[0x6d], succ=[]
    =================================
    0x21f5c: v21f5c(0x273) = CONST 
    0x21f7c: CALLPRIVATE v21f5c(0x273)

    Begin block 0x2153c
    prev=[0x62], succ=[]
    =================================
    0x2155c: v2155c(0x228) = CONST 
    0x2157c: CALLPRIVATE v2155c(0x228)

    Begin block 0x20b3c
    prev=[0x57], succ=[]
    =================================
    0x20b5c: v20b5c(0x1d3) = CONST 
    0x20b7c: CALLPRIVATE v20b5c(0x1d3)

    Begin block 0x2013c
    prev=[0x4c], succ=[]
    =================================
    0x2015c: v2015c(0x1a4) = CONST 
    0x2017c: CALLPRIVATE v2015c(0x1a4)

    Begin block 0x1f73c
    prev=[0x41], succ=[]
    =================================
    0x1f75c: v1f75c(0x179) = CONST 
    0x1f77c: CALLPRIVATE v1f75c(0x179)

    Begin block 0x1ed3c
    prev=[0xd], succ=[]
    =================================
    0x1ed5c: v1ed5c(0x122) = CONST 
    0x1ed7c: CALLPRIVATE v1ed5c(0x122)

}

function 0x1022(v1022arg0, v1022arg1) private {
    Begin block 0x1022
    prev=[], succ=[0x1074]
    =================================
    0x1023: v1023(0x0) = CONST 
    0x1026: v1026(0x1079) = CONST 
    0x1029: v1029(0x0) = CONST 
    0x102b: v102b = SLOAD v1029(0x0)
    0x102c: v102c(0x1074) = CONST 
    0x102f: v102f = TIMESTAMP 
    0x1030: v1030(0x6) = CONST 
    0x1032: v1032(0x0) = CONST 
    0x1035: v1035(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104a: v104a = AND v1035(0xffffffffffffffffffffffffffffffffffffffff), v1022arg0
    0x104b: v104b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1060: v1060 = AND v104b(0xffffffffffffffffffffffffffffffffffffffff), v104a
    0x1062: MSTORE v1032(0x0), v1060
    0x1063: v1063(0x20) = CONST 
    0x1065: v1065(0x20) = ADD v1063(0x20), v1032(0x0)
    0x1068: MSTORE v1065(0x20), v1030(0x6)
    0x1069: v1069(0x20) = CONST 
    0x106b: v106b(0x40) = ADD v1069(0x20), v1065(0x20)
    0x106c: v106c(0x0) = CONST 
    0x106e: v106e = SHA3 v106c(0x0), v106b(0x40)
    0x106f: v106f = SLOAD v106e
    0x1070: v1070(0x1140) = CONST 
    0x1073: v1073_0 = CALLPRIVATE v1070(0x1140), v106f, v102f, v102c(0x1074)

    Begin block 0x1074
    prev=[0x1022], succ=[0x1079]
    =================================
    0x1075: v1075(0x1159) = CONST 
    0x1078: v1078_0 = CALLPRIVATE v1075(0x1159), v1073_0, v102b, v1026(0x1079)

    Begin block 0x1079
    prev=[0x1074], succ=[0x10c4]
    =================================
    0x107c: v107c(0x10c4) = CONST 
    0x1080: v1080(0x4) = CONST 
    0x1082: v1082(0x0) = CONST 
    0x1085: v1085(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x109a: v109a = AND v1085(0xffffffffffffffffffffffffffffffffffffffff), v1022arg0
    0x109b: v109b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b0: v10b0 = AND v109b(0xffffffffffffffffffffffffffffffffffffffff), v109a
    0x10b2: MSTORE v1082(0x0), v10b0
    0x10b3: v10b3(0x20) = CONST 
    0x10b5: v10b5(0x20) = ADD v10b3(0x20), v1082(0x0)
    0x10b8: MSTORE v10b5(0x20), v1080(0x4)
    0x10b9: v10b9(0x20) = CONST 
    0x10bb: v10bb(0x40) = ADD v10b9(0x20), v10b5(0x20)
    0x10bc: v10bc(0x0) = CONST 
    0x10be: v10be = SHA3 v10bc(0x0), v10bb(0x40)
    0x10bf: v10bf = SLOAD v10be
    0x10c0: v10c0(0x10cc) = CONST 
    0x10c3: v10c3_0 = CALLPRIVATE v10c0(0x10cc), v10bf, v1078_0, v107c(0x10c4)

    Begin block 0x10c4
    prev=[0x1079], succ=[]
    =================================
    0x10cb: RETURNPRIVATE v1022arg1, v10c3_0

}

function 0x10cc(v10ccarg0, v10ccarg1, v10ccarg2) private {
    Begin block 0x10cc
    prev=[], succ=[0x10d9, 0x10e1]
    =================================
    0x10cd: v10cd(0x0) = CONST 
    0x10d0: v10d0(0x0) = CONST 
    0x10d3: v10d3 = EQ v10ccarg1, v10d0(0x0)
    0x10d4: v10d4 = ISZERO v10d3
    0x10d5: v10d5(0x10e1) = CONST 
    0x10d8: JUMPI v10d5(0x10e1), v10d4

    Begin block 0x10d9
    prev=[0x10cc], succ=[0x8314]
    =================================
    0x10d9: v10d9(0x0) = CONST 
    0x10dd: v10dd(0x8314) = CONST 
    0x10e0: JUMP v10dd(0x8314)

    Begin block 0x8314
    prev=[0x10d9], succ=[]
    =================================
    0x831a: RETURNPRIVATE v10ccarg2, v10d9(0x0)

    Begin block 0x10e1
    prev=[0x10cc], succ=[0x10f1, 0x10f2]
    =================================
    0x10e4: v10e4 = MUL v10ccarg1, v10ccarg0
    0x10eb: v10eb = ISZERO v10ccarg1
    0x10ec: v10ec = ISZERO v10eb
    0x10ed: v10ed(0x10f2) = CONST 
    0x10f0: JUMPI v10ed(0x10f2), v10ec

    Begin block 0x10f1
    prev=[0x10e1], succ=[]
    =================================
    0x10f1: THROW 

    Begin block 0x10f2
    prev=[0x10e1], succ=[0x10fb, 0x10fc]
    =================================
    0x10f3: v10f3 = DIV v10e4, v10ccarg1
    0x10f4: v10f4 = EQ v10f3, v10ccarg0
    0x10f5: v10f5 = ISZERO v10f4
    0x10f6: v10f6 = ISZERO v10f5
    0x10f7: v10f7(0x10fc) = CONST 
    0x10fa: JUMPI v10f7(0x10fc), v10f6

    Begin block 0x10fb
    prev=[0x10f2], succ=[]
    =================================
    0x10fb: THROW 

    Begin block 0x10fc
    prev=[0x10f2], succ=[0x8388]
    =================================
    0x375a: v375a(0x8388) = CONST 
    0x377a: JUMP v375a(0x8388)

    Begin block 0x8388
    prev=[0x10fc], succ=[]
    =================================
    0x838e: RETURNPRIVATE v10ccarg2, v10e4

}

function 0x1107(v1107arg0, v1107arg1, v1107arg2) private {
    Begin block 0x1107
    prev=[], succ=[0x111a, 0x111b]
    =================================
    0x1108: v1108(0x0) = CONST 
    0x110d: v110d = ADD v1107arg1, v1107arg0
    0x1112: v1112 = LT v110d, v1107arg1
    0x1113: v1113 = ISZERO v1112
    0x1114: v1114 = ISZERO v1113
    0x1115: v1115 = ISZERO v1114
    0x1116: v1116(0x111b) = CONST 
    0x1119: JUMPI v1116(0x111b), v1115

    Begin block 0x111a
    prev=[0x1107], succ=[]
    =================================
    0x111a: THROW 

    Begin block 0x111b
    prev=[0x1107], succ=[]
    =================================
    0x1124: RETURNPRIVATE v1107arg2, v110d

}

function 0x1125(v1125arg0, v1125arg1, v1125arg2) private {
    Begin block 0x1125
    prev=[], succ=[0x1132, 0x1133]
    =================================
    0x1126: v1126(0x0) = CONST 
    0x112c: v112c = ISZERO v1125arg0
    0x112d: v112d = ISZERO v112c
    0x112e: v112e(0x1133) = CONST 
    0x1131: JUMPI v112e(0x1133), v112d

    Begin block 0x1132
    prev=[0x1125], succ=[]
    =================================
    0x1132: THROW 

    Begin block 0x1133
    prev=[0x1125], succ=[]
    =================================
    0x1134: v1134 = DIV v1125arg1, v1125arg0
    0x113f: RETURNPRIVATE v1125arg2, v1134

}

function 0x1140(v1140arg0, v1140arg1, v1140arg2) private {
    Begin block 0x1140
    prev=[], succ=[0x114d, 0x114e]
    =================================
    0x1141: v1141(0x0) = CONST 
    0x1145: v1145 = GT v1140arg0, v1140arg1
    0x1146: v1146 = ISZERO v1145
    0x1147: v1147 = ISZERO v1146
    0x1148: v1148 = ISZERO v1147
    0x1149: v1149(0x114e) = CONST 
    0x114c: JUMPI v1149(0x114e), v1148

    Begin block 0x114d
    prev=[0x1140], succ=[]
    =================================
    0x114d: THROW 

    Begin block 0x114e
    prev=[0x1140], succ=[]
    =================================
    0x1151: v1151 = SUB v1140arg1, v1140arg0
    0x1158: RETURNPRIVATE v1140arg2, v1151

}

function 0x1159(v1159arg0, v1159arg1, v1159arg2) private {
    Begin block 0x1159
    prev=[], succ=[0x1163, 0x1168]
    =================================
    0x115a: v115a(0x0) = CONST 
    0x115e: v115e = LT v1159arg1, v1159arg0
    0x115f: v115f(0x1168) = CONST 
    0x1162: JUMPI v115f(0x1168), v115e

    Begin block 0x1163
    prev=[0x1159], succ=[0x833a]
    =================================
    0x1164: v1164(0x833a) = CONST 
    0x1167: JUMP v1164(0x833a)

    Begin block 0x833a
    prev=[0x1163], succ=[]
    =================================
    0x8341: RETURNPRIVATE v1159arg2, v1159arg0

    Begin block 0x1168
    prev=[0x1159], succ=[0x8361]
    =================================
    0x415a: v415a(0x8361) = CONST 
    0x417a: JUMP v415a(0x8361)

    Begin block 0x8361
    prev=[0x1168], succ=[]
    =================================
    0x8368: RETURNPRIVATE v1159arg2, v1159arg1

}

function fallback()() public {
    Begin block 0x11d
    prev=[], succ=[]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x121: REVERT v11e(0x0), v11e(0x0)

}

function ceoAddress()() public {
    Begin block 0x122
    prev=[], succ=[0x12a, 0x12e]
    =================================
    0x123: v123 = CALLVALUE 
    0x125: v125 = ISZERO v123
    0x126: v126(0x12e) = CONST 
    0x129: JUMPI v126(0x12e), v125

    Begin block 0x12a
    prev=[0x122], succ=[]
    =================================
    0x12a: v12a(0x0) = CONST 
    0x12d: REVERT v12a(0x0), v12a(0x0)

    Begin block 0x12e
    prev=[0x122], succ=[0x645]
    =================================
    0x130: v130(0x137) = CONST 
    0x133: v133(0x645) = CONST 
    0x136: JUMP v133(0x645)

    Begin block 0x645
    prev=[0x12e], succ=[0x137]
    =================================
    0x646: v646(0x3) = CONST 
    0x648: v648(0x1) = CONST 
    0x64b: v64b = SLOAD v646(0x3)
    0x64d: v64d(0x100) = CONST 
    0x650: v650(0x100) = EXP v64d(0x100), v648(0x1)
    0x652: v652 = DIV v64b, v650(0x100)
    0x653: v653(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x668: v668 = AND v653(0xffffffffffffffffffffffffffffffffffffffff), v652
    0x66a: JUMP v130(0x137)

    Begin block 0x137
    prev=[0x645], succ=[]
    =================================
    0x138: v138(0x40) = CONST 
    0x13a: v13a = MLOAD v138(0x40)
    0x13d: v13d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152: v152 = AND v13d(0xffffffffffffffffffffffffffffffffffffffff), v668
    0x153: v153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168: v168 = AND v153(0xffffffffffffffffffffffffffffffffffffffff), v152
    0x16a: MSTORE v13a, v168
    0x16b: v16b(0x20) = CONST 
    0x16d: v16d = ADD v16b(0x20), v13a
    0x171: v171(0x40) = CONST 
    0x173: v173 = MLOAD v171(0x40)
    0x176: v176 = SUB v16d, v173
    0x178: RETURN v173, v176

}

function getBalance()() public {
    Begin block 0x179
    prev=[], succ=[0x181, 0x185]
    =================================
    0x17a: v17a = CALLVALUE 
    0x17c: v17c = ISZERO v17a
    0x17d: v17d(0x185) = CONST 
    0x180: JUMPI v17d(0x185), v17c

    Begin block 0x181
    prev=[0x179], succ=[]
    =================================
    0x181: v181(0x0) = CONST 
    0x184: REVERT v181(0x0), v181(0x0)

    Begin block 0x185
    prev=[0x179], succ=[0x66b]
    =================================
    0x187: v187(0x18e) = CONST 
    0x18a: v18a(0x66b) = CONST 
    0x18d: JUMP v18a(0x66b)

    Begin block 0x66b
    prev=[0x185], succ=[0x18e]
    =================================
    0x66c: v66c(0x0) = CONST 
    0x66e: v66e = ADDRESS 
    0x66f: v66f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x684: v684 = AND v66f(0xffffffffffffffffffffffffffffffffffffffff), v66e
    0x685: v685 = BALANCE v684
    0x689: JUMP v187(0x18e)

    Begin block 0x18e
    prev=[0x66b], succ=[]
    =================================
    0x18f: v18f(0x40) = CONST 
    0x191: v191 = MLOAD v18f(0x40)
    0x195: MSTORE v191, v685
    0x196: v196(0x20) = CONST 
    0x198: v198 = ADD v196(0x20), v191
    0x19c: v19c(0x40) = CONST 
    0x19e: v19e = MLOAD v19c(0x40)
    0x1a1: v1a1 = SUB v198, v19e
    0x1a3: RETURN v19e, v1a1

}

function initialized()() public {
    Begin block 0x1a4
    prev=[], succ=[0x1ac, 0x1b0]
    =================================
    0x1a5: v1a5 = CALLVALUE 
    0x1a7: v1a7 = ISZERO v1a5
    0x1a8: v1a8(0x1b0) = CONST 
    0x1ab: JUMPI v1a8(0x1b0), v1a7

    Begin block 0x1ac
    prev=[0x1a4], succ=[]
    =================================
    0x1ac: v1ac(0x0) = CONST 
    0x1af: REVERT v1ac(0x0), v1ac(0x0)

    Begin block 0x1b0
    prev=[0x1a4], succ=[0x68a]
    =================================
    0x1b2: v1b2(0x1b9) = CONST 
    0x1b5: v1b5(0x68a) = CONST 
    0x1b8: JUMP v1b5(0x68a)

    Begin block 0x68a
    prev=[0x1b0], succ=[0x1b9]
    =================================
    0x68b: v68b(0x3) = CONST 
    0x68d: v68d(0x0) = CONST 
    0x690: v690 = SLOAD v68b(0x3)
    0x692: v692(0x100) = CONST 
    0x695: v695(0x1) = EXP v692(0x100), v68d(0x0)
    0x697: v697 = DIV v690, v695(0x1)
    0x698: v698(0xff) = CONST 
    0x69a: v69a = AND v698(0xff), v697
    0x69c: JUMP v1b2(0x1b9)

    Begin block 0x1b9
    prev=[0x68a], succ=[]
    =================================
    0x1ba: v1ba(0x40) = CONST 
    0x1bc: v1bc = MLOAD v1ba(0x40)
    0x1bf: v1bf = ISZERO v69a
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

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x1d3
    prev=[], succ=[0x1db, 0x1df]
    =================================
    0x1d4: v1d4 = CALLVALUE 
    0x1d6: v1d6 = ISZERO v1d4
    0x1d7: v1d7(0x1df) = CONST 
    0x1da: JUMPI v1d7(0x1df), v1d6

    Begin block 0x1db
    prev=[0x1d3], succ=[]
    =================================
    0x1db: v1db(0x0) = CONST 
    0x1de: REVERT v1db(0x0), v1db(0x0)

    Begin block 0x1df
    prev=[0x1d3], succ=[0x212]
    =================================
    0x1e1: v1e1(0x212) = CONST 
    0x1e4: v1e4(0x4) = CONST 
    0x1e7: v1e7 = CALLDATASIZE 
    0x1e8: v1e8 = SUB v1e7, v1e4(0x4)
    0x1ea: v1ea = ADD v1e4(0x4), v1e8
    0x1ee: v1ee = CALLDATALOAD v1e4(0x4)
    0x1f0: v1f0(0x20) = CONST 
    0x1f2: v1f2(0x24) = ADD v1f0(0x20), v1e4(0x4)
    0x1f8: v1f8 = CALLDATALOAD v1f2(0x24)
    0x1fa: v1fa(0x20) = CONST 
    0x1fc: v1fc(0x44) = ADD v1fa(0x20), v1f2(0x24)
    0x202: v202 = CALLDATALOAD v1fc(0x44)
    0x204: v204(0x20) = CONST 
    0x206: v206(0x64) = ADD v204(0x20), v1fc(0x44)
    0x20e: v20e(0x69d) = CONST 
    0x211: v211_0 = CALLPRIVATE v20e(0x69d), v202, v1f8, v1ee, v1e1(0x212)

    Begin block 0x212
    prev=[0x1df], succ=[]
    =================================
    0x213: v213(0x40) = CONST 
    0x215: v215 = MLOAD v213(0x40)
    0x219: MSTORE v215, v211_0
    0x21a: v21a(0x20) = CONST 
    0x21c: v21c = ADD v21a(0x20), v215
    0x220: v220(0x40) = CONST 
    0x222: v222 = MLOAD v220(0x40)
    0x225: v225 = SUB v21c, v222
    0x227: RETURN v222, v225

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x228
    prev=[], succ=[0x230, 0x234]
    =================================
    0x229: v229 = CALLVALUE 
    0x22b: v22b = ISZERO v229
    0x22c: v22c(0x234) = CONST 
    0x22f: JUMPI v22c(0x234), v22b

    Begin block 0x230
    prev=[0x228], succ=[]
    =================================
    0x230: v230(0x0) = CONST 
    0x233: REVERT v230(0x0), v230(0x0)

    Begin block 0x234
    prev=[0x228], succ=[0x25d]
    =================================
    0x236: v236(0x25d) = CONST 
    0x239: v239(0x4) = CONST 
    0x23c: v23c = CALLDATASIZE 
    0x23d: v23d = SUB v23c, v239(0x4)
    0x23f: v23f = ADD v239(0x4), v23d
    0x243: v243 = CALLDATALOAD v239(0x4)
    0x245: v245(0x20) = CONST 
    0x247: v247(0x24) = ADD v245(0x20), v239(0x4)
    0x24d: v24d = CALLDATALOAD v247(0x24)
    0x24f: v24f(0x20) = CONST 
    0x251: v251(0x44) = ADD v24f(0x20), v247(0x24)
    0x259: v259(0x6f0) = CONST 
    0x25c: v25c_0 = CALLPRIVATE v259(0x6f0), v24d, v243, v236(0x25d)

    Begin block 0x25d
    prev=[0x234], succ=[]
    =================================
    0x25e: v25e(0x40) = CONST 
    0x260: v260 = MLOAD v25e(0x40)
    0x264: MSTORE v260, v25c_0
    0x265: v265(0x20) = CONST 
    0x267: v267 = ADD v265(0x20), v260
    0x26b: v26b(0x40) = CONST 
    0x26d: v26d = MLOAD v26b(0x40)
    0x270: v270 = SUB v267, v26d
    0x272: RETURN v26d, v270

}

function marketEggs()() public {
    Begin block 0x273
    prev=[], succ=[0x27b, 0x27f]
    =================================
    0x274: v274 = CALLVALUE 
    0x276: v276 = ISZERO v274
    0x277: v277(0x27f) = CONST 
    0x27a: JUMPI v277(0x27f), v276

    Begin block 0x27b
    prev=[0x273], succ=[]
    =================================
    0x27b: v27b(0x0) = CONST 
    0x27e: REVERT v27b(0x0), v27b(0x0)

    Begin block 0x27f
    prev=[0x273], succ=[0x707]
    =================================
    0x281: v281(0x288) = CONST 
    0x284: v284(0x707) = CONST 
    0x287: JUMP v284(0x707)

    Begin block 0x707
    prev=[0x27f], succ=[0x288]
    =================================
    0x708: v708(0x8) = CONST 
    0x70a: v70a = SLOAD v708(0x8)
    0x70c: JUMP v281(0x288)

    Begin block 0x288
    prev=[0x707], succ=[]
    =================================
    0x289: v289(0x40) = CONST 
    0x28b: v28b = MLOAD v289(0x40)
    0x28f: MSTORE v28b, v70a
    0x290: v290(0x20) = CONST 
    0x292: v292 = ADD v290(0x20), v28b
    0x296: v296(0x40) = CONST 
    0x298: v298 = MLOAD v296(0x40)
    0x29b: v29b = SUB v292, v298
    0x29d: RETURN v298, v29b

}

function sellEggs()() public {
    Begin block 0x29e
    prev=[], succ=[0x2a6, 0x2aa]
    =================================
    0x29f: v29f = CALLVALUE 
    0x2a1: v2a1 = ISZERO v29f
    0x2a2: v2a2(0x2aa) = CONST 
    0x2a5: JUMPI v2a2(0x2aa), v2a1

    Begin block 0x2a6
    prev=[0x29e], succ=[]
    =================================
    0x2a6: v2a6(0x0) = CONST 
    0x2a9: REVERT v2a6(0x0), v2a6(0x0)

    Begin block 0x2aa
    prev=[0x29e], succ=[0x2b3]
    =================================
    0x2ac: v2ac(0x2b3) = CONST 
    0x2af: v2af(0x70d) = CONST 
    0x2b2: CALLPRIVATE v2af(0x70d), v2ac(0x2b3)

    Begin block 0x2b3
    prev=[0x2aa], succ=[]
    =================================
    0x2b4: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x2b5
    prev=[], succ=[0x8a6]
    =================================
    0x2b6: v2b6(0x2d3) = CONST 
    0x2b9: v2b9(0x4) = CONST 
    0x2bc: v2bc = CALLDATASIZE 
    0x2bd: v2bd = SUB v2bc, v2b9(0x4)
    0x2bf: v2bf = ADD v2b9(0x4), v2bd
    0x2c3: v2c3 = CALLDATALOAD v2b9(0x4)
    0x2c5: v2c5(0x20) = CONST 
    0x2c7: v2c7(0x24) = ADD v2c5(0x20), v2b9(0x4)
    0x2cf: v2cf(0x8a6) = CONST 
    0x2d2: JUMP v2cf(0x8a6)

    Begin block 0x8a6
    prev=[0x2b5], succ=[0x8b3, 0x8b7]
    =================================
    0x8a7: v8a7(0x0) = CONST 
    0x8a9: v8a9(0x8) = CONST 
    0x8ab: v8ab = SLOAD v8a9(0x8)
    0x8ac: v8ac = EQ v8ab, v8a7(0x0)
    0x8ad: v8ad = ISZERO v8ac
    0x8ae: v8ae = ISZERO v8ad
    0x8af: v8af(0x8b7) = CONST 
    0x8b2: JUMPI v8af(0x8b7), v8ae

    Begin block 0x8b3
    prev=[0x8a6], succ=[]
    =================================
    0x8b3: v8b3(0x0) = CONST 
    0x8b6: REVERT v8b3(0x0), v8b3(0x0)

    Begin block 0x8b7
    prev=[0x8a6], succ=[0x2d3]
    =================================
    0x8b8: v8b8(0x1) = CONST 
    0x8ba: v8ba(0x3) = CONST 
    0x8bc: v8bc(0x0) = CONST 
    0x8be: v8be(0x100) = CONST 
    0x8c1: v8c1(0x1) = EXP v8be(0x100), v8bc(0x0)
    0x8c3: v8c3 = SLOAD v8ba(0x3)
    0x8c5: v8c5(0xff) = CONST 
    0x8c7: v8c7(0xff) = MUL v8c5(0xff), v8c1(0x1)
    0x8c8: v8c8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8c7(0xff)
    0x8c9: v8c9 = AND v8c8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8c3
    0x8cc: v8cc(0x0) = ISZERO v8b8(0x1)
    0x8cd: v8cd(0x1) = ISZERO v8cc(0x0)
    0x8ce: v8ce(0x1) = MUL v8cd(0x1), v8c1(0x1)
    0x8cf: v8cf = OR v8ce(0x1), v8c9
    0x8d1: SSTORE v8ba(0x3), v8cf
    0x8d4: v8d4(0x8) = CONST 
    0x8d8: SSTORE v8d4(0x8), v2c3
    0x8db: JUMP v2b6(0x2d3)

    Begin block 0x2d3
    prev=[0x8b7], succ=[]
    =================================
    0x2d4: STOP 

}

function devFee(uint256)() public {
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
    prev=[0x2d5], succ=[0x300]
    =================================
    0x2e3: v2e3(0x300) = CONST 
    0x2e6: v2e6(0x4) = CONST 
    0x2e9: v2e9 = CALLDATASIZE 
    0x2ea: v2ea = SUB v2e9, v2e6(0x4)
    0x2ec: v2ec = ADD v2e6(0x4), v2ea
    0x2f0: v2f0 = CALLDATALOAD v2e6(0x4)
    0x2f2: v2f2(0x20) = CONST 
    0x2f4: v2f4(0x24) = ADD v2f2(0x20), v2e6(0x4)
    0x2fc: v2fc(0x8dc) = CONST 
    0x2ff: v2ff_0 = CALLPRIVATE v2fc(0x8dc), v2f0, v2e3(0x300)

    Begin block 0x300
    prev=[0x2e1], succ=[]
    =================================
    0x301: v301(0x40) = CONST 
    0x303: v303 = MLOAD v301(0x40)
    0x307: MSTORE v303, v2ff_0
    0x308: v308(0x20) = CONST 
    0x30a: v30a = ADD v308(0x20), v303
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x313: v313 = SUB v30a, v310
    0x315: RETURN v310, v313

}

function hatchEggs(address)() public {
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
    prev=[0x316], succ=[0x8fa]
    =================================
    0x324: v324(0x357) = CONST 
    0x327: v327(0x4) = CONST 
    0x32a: v32a = CALLDATASIZE 
    0x32b: v32b = SUB v32a, v327(0x4)
    0x32d: v32d = ADD v327(0x4), v32b
    0x331: v331 = CALLDATALOAD v327(0x4)
    0x332: v332(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x347: v347 = AND v332(0xffffffffffffffffffffffffffffffffffffffff), v331
    0x349: v349(0x20) = CONST 
    0x34b: v34b(0x24) = ADD v349(0x20), v327(0x4)
    0x353: v353(0x8fa) = CONST 
    0x356: JUMP v353(0x8fa)

    Begin block 0x8fa
    prev=[0x322], succ=[0x914, 0x918]
    =================================
    0x8fb: v8fb(0x0) = CONST 
    0x8fe: v8fe(0x3) = CONST 
    0x900: v900(0x0) = CONST 
    0x903: v903 = SLOAD v8fe(0x3)
    0x905: v905(0x100) = CONST 
    0x908: v908(0x1) = EXP v905(0x100), v900(0x0)
    0x90a: v90a = DIV v903, v908(0x1)
    0x90b: v90b(0xff) = CONST 
    0x90d: v90d = AND v90b(0xff), v90a
    0x90e: v90e = ISZERO v90d
    0x90f: v90f = ISZERO v90e
    0x910: v910(0x918) = CONST 
    0x913: JUMPI v910(0x918), v90f

    Begin block 0x914
    prev=[0x8fa], succ=[]
    =================================
    0x914: v914(0x0) = CONST 
    0x917: REVERT v914(0x0), v914(0x0)

    Begin block 0x918
    prev=[0x8fa], succ=[0x998, 0xa28]
    =================================
    0x919: v919(0x0) = CONST 
    0x91b: v91b(0x7) = CONST 
    0x91d: v91d(0x0) = CONST 
    0x91f: v91f = CALLER 
    0x920: v920(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x935: v935 = AND v920(0xffffffffffffffffffffffffffffffffffffffff), v91f
    0x936: v936(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94b: v94b = AND v936(0xffffffffffffffffffffffffffffffffffffffff), v935
    0x94d: MSTORE v91d(0x0), v94b
    0x94e: v94e(0x20) = CONST 
    0x950: v950(0x20) = ADD v94e(0x20), v91d(0x0)
    0x953: MSTORE v950(0x20), v91b(0x7)
    0x954: v954(0x20) = CONST 
    0x956: v956(0x40) = ADD v954(0x20), v950(0x20)
    0x957: v957(0x0) = CONST 
    0x959: v959 = SHA3 v957(0x0), v956(0x40)
    0x95a: v95a(0x0) = CONST 
    0x95d: v95d = SLOAD v959
    0x95f: v95f(0x100) = CONST 
    0x962: v962(0x1) = EXP v95f(0x100), v95a(0x0)
    0x964: v964 = DIV v95d, v962(0x1)
    0x965: v965(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x97a: v97a = AND v965(0xffffffffffffffffffffffffffffffffffffffff), v964
    0x97b: v97b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x990: v990 = AND v97b(0xffffffffffffffffffffffffffffffffffffffff), v97a
    0x991: v991 = EQ v990, v919(0x0)
    0x993: v993 = ISZERO v991
    0x994: v994(0xa28) = CONST 
    0x997: JUMPI v994(0xa28), v993

    Begin block 0x998
    prev=[0x918], succ=[0xa28]
    =================================
    0x999: v999 = CALLER 
    0x99a: v99a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9af: v9af = AND v99a(0xffffffffffffffffffffffffffffffffffffffff), v999
    0x9b0: v9b0(0x7) = CONST 
    0x9b2: v9b2(0x0) = CONST 
    0x9b4: v9b4 = CALLER 
    0x9b5: v9b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ca: v9ca = AND v9b5(0xffffffffffffffffffffffffffffffffffffffff), v9b4
    0x9cb: v9cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e0: v9e0 = AND v9cb(0xffffffffffffffffffffffffffffffffffffffff), v9ca
    0x9e2: MSTORE v9b2(0x0), v9e0
    0x9e3: v9e3(0x20) = CONST 
    0x9e5: v9e5(0x20) = ADD v9e3(0x20), v9b2(0x0)
    0x9e8: MSTORE v9e5(0x20), v9b0(0x7)
    0x9e9: v9e9(0x20) = CONST 
    0x9eb: v9eb(0x40) = ADD v9e9(0x20), v9e5(0x20)
    0x9ec: v9ec(0x0) = CONST 
    0x9ee: v9ee = SHA3 v9ec(0x0), v9eb(0x40)
    0x9ef: v9ef(0x0) = CONST 
    0x9f2: v9f2 = SLOAD v9ee
    0x9f4: v9f4(0x100) = CONST 
    0x9f7: v9f7(0x1) = EXP v9f4(0x100), v9ef(0x0)
    0x9f9: v9f9 = DIV v9f2, v9f7(0x1)
    0x9fa: v9fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0f: va0f = AND v9fa(0xffffffffffffffffffffffffffffffffffffffff), v9f9
    0xa10: va10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa25: va25 = AND va10(0xffffffffffffffffffffffffffffffffffffffff), va0f
    0xa26: va26 = EQ va25, v9af
    0xa27: va27 = ISZERO va26
    0x235a: v235a(0xa28) = CONST 
    0x237a: JUMP v235a(0xa28)

    Begin block 0xa28
    prev=[0x918, 0x998], succ=[0xa2e, 0xaac]
    =================================
    0xa28_0x0: va28_0 = PHI v991, va27
    0xa29: va29 = ISZERO va28_0
    0xa2a: va2a(0xaac) = CONST 
    0xa2d: JUMPI va2a(0xaac), va29

    Begin block 0xa2e
    prev=[0xa28], succ=[0xaac]
    =================================
    0xa2f: va2f(0x7) = CONST 
    0xa31: va31(0x0) = CONST 
    0xa33: va33 = CALLER 
    0xa34: va34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa49: va49 = AND va34(0xffffffffffffffffffffffffffffffffffffffff), va33
    0xa4a: va4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5f: va5f = AND va4a(0xffffffffffffffffffffffffffffffffffffffff), va49
    0xa61: MSTORE va31(0x0), va5f
    0xa62: va62(0x20) = CONST 
    0xa64: va64(0x20) = ADD va62(0x20), va31(0x0)
    0xa67: MSTORE va64(0x20), va2f(0x7)
    0xa68: va68(0x20) = CONST 
    0xa6a: va6a(0x40) = ADD va68(0x20), va64(0x20)
    0xa6b: va6b(0x0) = CONST 
    0xa6d: va6d = SHA3 va6b(0x0), va6a(0x40)
    0xa6e: va6e(0x0) = CONST 
    0xa70: va70(0x100) = CONST 
    0xa73: va73(0x1) = EXP va70(0x100), va6e(0x0)
    0xa75: va75 = SLOAD va6d
    0xa77: va77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8c: va8c(0xffffffffffffffffffffffffffffffffffffffff) = MUL va77(0xffffffffffffffffffffffffffffffffffffffff), va73(0x1)
    0xa8d: va8d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va8c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa8e: va8e = AND va8d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va75
    0xa91: va91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa6: vaa6 = AND va91(0xffffffffffffffffffffffffffffffffffffffff), v347
    0xaa7: vaa7 = MUL vaa6, va73(0x1)
    0xaa8: vaa8 = OR vaa7, va8e
    0xaaa: SSTORE va6d, vaa8
    0x2d5a: v2d5a(0xaac) = CONST 
    0x2d7a: JUMP v2d5a(0xaac)

    Begin block 0xaac
    prev=[0xa28, 0xa2e], succ=[0xab4]
    =================================
    0xaad: vaad(0xab4) = CONST 
    0xab0: vab0(0xd4e) = CONST 
    0xab3: vab3_0 = CALLPRIVATE vab0(0xd4e), vaad(0xab4)

    Begin block 0xab4
    prev=[0xaac], succ=[0xac2]
    =================================
    0xab7: vab7(0xac2) = CONST 
    0xabb: vabb(0x0) = CONST 
    0xabd: vabd = SLOAD vabb(0x0)
    0xabe: vabe(0x1125) = CONST 
    0xac1: vac1_0 = CALLPRIVATE vabe(0x1125), vabd, vab3_0, vab7(0xac2)

    Begin block 0xac2
    prev=[0xab4], succ=[0xb0d]
    =================================
    0xac5: vac5(0xb0d) = CONST 
    0xac8: vac8(0x4) = CONST 
    0xaca: vaca(0x0) = CONST 
    0xacc: vacc = CALLER 
    0xacd: vacd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae2: vae2 = AND vacd(0xffffffffffffffffffffffffffffffffffffffff), vacc
    0xae3: vae3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf8: vaf8 = AND vae3(0xffffffffffffffffffffffffffffffffffffffff), vae2
    0xafa: MSTORE vaca(0x0), vaf8
    0xafb: vafb(0x20) = CONST 
    0xafd: vafd(0x20) = ADD vafb(0x20), vaca(0x0)
    0xb00: MSTORE vafd(0x20), vac8(0x4)
    0xb01: vb01(0x20) = CONST 
    0xb03: vb03(0x40) = ADD vb01(0x20), vafd(0x20)
    0xb04: vb04(0x0) = CONST 
    0xb06: vb06 = SHA3 vb04(0x0), vb03(0x40)
    0xb07: vb07 = SLOAD vb06
    0xb09: vb09(0x1107) = CONST 
    0xb0c: vb0c_0 = CALLPRIVATE vb09(0x1107), vac1_0, vb07, vac5(0xb0d)

    Begin block 0xb0d
    prev=[0xac2], succ=[0xc86]
    =================================
    0xb0e: vb0e(0x4) = CONST 
    0xb10: vb10(0x0) = CONST 
    0xb12: vb12 = CALLER 
    0xb13: vb13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb28: vb28 = AND vb13(0xffffffffffffffffffffffffffffffffffffffff), vb12
    0xb29: vb29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3e: vb3e = AND vb29(0xffffffffffffffffffffffffffffffffffffffff), vb28
    0xb40: MSTORE vb10(0x0), vb3e
    0xb41: vb41(0x20) = CONST 
    0xb43: vb43(0x20) = ADD vb41(0x20), vb10(0x0)
    0xb46: MSTORE vb43(0x20), vb0e(0x4)
    0xb47: vb47(0x20) = CONST 
    0xb49: vb49(0x40) = ADD vb47(0x20), vb43(0x20)
    0xb4a: vb4a(0x0) = CONST 
    0xb4c: vb4c = SHA3 vb4a(0x0), vb49(0x40)
    0xb4f: SSTORE vb4c, vb0c_0
    0xb51: vb51(0x0) = CONST 
    0xb53: vb53(0x5) = CONST 
    0xb55: vb55(0x0) = CONST 
    0xb57: vb57 = CALLER 
    0xb58: vb58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6d: vb6d = AND vb58(0xffffffffffffffffffffffffffffffffffffffff), vb57
    0xb6e: vb6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb83: vb83 = AND vb6e(0xffffffffffffffffffffffffffffffffffffffff), vb6d
    0xb85: MSTORE vb55(0x0), vb83
    0xb86: vb86(0x20) = CONST 
    0xb88: vb88(0x20) = ADD vb86(0x20), vb55(0x0)
    0xb8b: MSTORE vb88(0x20), vb53(0x5)
    0xb8c: vb8c(0x20) = CONST 
    0xb8e: vb8e(0x40) = ADD vb8c(0x20), vb88(0x20)
    0xb8f: vb8f(0x0) = CONST 
    0xb91: vb91 = SHA3 vb8f(0x0), vb8e(0x40)
    0xb94: SSTORE vb91, vb51(0x0)
    0xb96: vb96 = TIMESTAMP 
    0xb97: vb97(0x6) = CONST 
    0xb99: vb99(0x0) = CONST 
    0xb9b: vb9b = CALLER 
    0xb9c: vb9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb1: vbb1 = AND vb9c(0xffffffffffffffffffffffffffffffffffffffff), vb9b
    0xbb2: vbb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc7: vbc7 = AND vbb2(0xffffffffffffffffffffffffffffffffffffffff), vbb1
    0xbc9: MSTORE vb99(0x0), vbc7
    0xbca: vbca(0x20) = CONST 
    0xbcc: vbcc(0x20) = ADD vbca(0x20), vb99(0x0)
    0xbcf: MSTORE vbcc(0x20), vb97(0x6)
    0xbd0: vbd0(0x20) = CONST 
    0xbd2: vbd2(0x40) = ADD vbd0(0x20), vbcc(0x20)
    0xbd3: vbd3(0x0) = CONST 
    0xbd5: vbd5 = SHA3 vbd3(0x0), vbd2(0x40)
    0xbd8: SSTORE vbd5, vb96
    0xbda: vbda(0xc8b) = CONST 
    0xbdd: vbdd(0x5) = CONST 
    0xbdf: vbdf(0x0) = CONST 
    0xbe1: vbe1(0x7) = CONST 
    0xbe3: vbe3(0x0) = CONST 
    0xbe5: vbe5 = CALLER 
    0xbe6: vbe6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbfb: vbfb = AND vbe6(0xffffffffffffffffffffffffffffffffffffffff), vbe5
    0xbfc: vbfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc11: vc11 = AND vbfc(0xffffffffffffffffffffffffffffffffffffffff), vbfb
    0xc13: MSTORE vbe3(0x0), vc11
    0xc14: vc14(0x20) = CONST 
    0xc16: vc16(0x20) = ADD vc14(0x20), vbe3(0x0)
    0xc19: MSTORE vc16(0x20), vbe1(0x7)
    0xc1a: vc1a(0x20) = CONST 
    0xc1c: vc1c(0x40) = ADD vc1a(0x20), vc16(0x20)
    0xc1d: vc1d(0x0) = CONST 
    0xc1f: vc1f = SHA3 vc1d(0x0), vc1c(0x40)
    0xc20: vc20(0x0) = CONST 
    0xc23: vc23 = SLOAD vc1f
    0xc25: vc25(0x100) = CONST 
    0xc28: vc28(0x1) = EXP vc25(0x100), vc20(0x0)
    0xc2a: vc2a = DIV vc23, vc28(0x1)
    0xc2b: vc2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc40: vc40 = AND vc2b(0xffffffffffffffffffffffffffffffffffffffff), vc2a
    0xc41: vc41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc56: vc56 = AND vc41(0xffffffffffffffffffffffffffffffffffffffff), vc40
    0xc57: vc57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6c: vc6c = AND vc57(0xffffffffffffffffffffffffffffffffffffffff), vc56
    0xc6e: MSTORE vbdf(0x0), vc6c
    0xc6f: vc6f(0x20) = CONST 
    0xc71: vc71(0x20) = ADD vc6f(0x20), vbdf(0x0)
    0xc74: MSTORE vc71(0x20), vbdd(0x5)
    0xc75: vc75(0x20) = CONST 
    0xc77: vc77(0x40) = ADD vc75(0x20), vc71(0x20)
    0xc78: vc78(0x0) = CONST 
    0xc7a: vc7a = SHA3 vc78(0x0), vc77(0x40)
    0xc7b: vc7b = SLOAD vc7a
    0xc7c: vc7c(0xc86) = CONST 
    0xc80: vc80(0x5) = CONST 
    0xc82: vc82(0x1125) = CONST 
    0xc85: vc85_0 = CALLPRIVATE vc82(0x1125), vc80(0x5), vab3_0, vc7c(0xc86)

    Begin block 0xc86
    prev=[0xb0d], succ=[0xc8b]
    =================================
    0xc87: vc87(0x1107) = CONST 
    0xc8a: vc8a_0 = CALLPRIVATE vc87(0x1107), vc85_0, vc7b, vbda(0xc8b)

    Begin block 0xc8b
    prev=[0xc86], succ=[0xd3e]
    =================================
    0xc8c: vc8c(0x5) = CONST 
    0xc8e: vc8e(0x0) = CONST 
    0xc90: vc90(0x7) = CONST 
    0xc92: vc92(0x0) = CONST 
    0xc94: vc94 = CALLER 
    0xc95: vc95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcaa: vcaa = AND vc95(0xffffffffffffffffffffffffffffffffffffffff), vc94
    0xcab: vcab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc0: vcc0 = AND vcab(0xffffffffffffffffffffffffffffffffffffffff), vcaa
    0xcc2: MSTORE vc92(0x0), vcc0
    0xcc3: vcc3(0x20) = CONST 
    0xcc5: vcc5(0x20) = ADD vcc3(0x20), vc92(0x0)
    0xcc8: MSTORE vcc5(0x20), vc90(0x7)
    0xcc9: vcc9(0x20) = CONST 
    0xccb: vccb(0x40) = ADD vcc9(0x20), vcc5(0x20)
    0xccc: vccc(0x0) = CONST 
    0xcce: vcce = SHA3 vccc(0x0), vccb(0x40)
    0xccf: vccf(0x0) = CONST 
    0xcd2: vcd2 = SLOAD vcce
    0xcd4: vcd4(0x100) = CONST 
    0xcd7: vcd7(0x1) = EXP vcd4(0x100), vccf(0x0)
    0xcd9: vcd9 = DIV vcd2, vcd7(0x1)
    0xcda: vcda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcef: vcef = AND vcda(0xffffffffffffffffffffffffffffffffffffffff), vcd9
    0xcf0: vcf0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd05: vd05 = AND vcf0(0xffffffffffffffffffffffffffffffffffffffff), vcef
    0xd06: vd06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1b: vd1b = AND vd06(0xffffffffffffffffffffffffffffffffffffffff), vd05
    0xd1d: MSTORE vc8e(0x0), vd1b
    0xd1e: vd1e(0x20) = CONST 
    0xd20: vd20(0x20) = ADD vd1e(0x20), vc8e(0x0)
    0xd23: MSTORE vd20(0x20), vc8c(0x5)
    0xd24: vd24(0x20) = CONST 
    0xd26: vd26(0x40) = ADD vd24(0x20), vd20(0x20)
    0xd27: vd27(0x0) = CONST 
    0xd29: vd29 = SHA3 vd27(0x0), vd26(0x40)
    0xd2c: SSTORE vd29, vc8a_0
    0xd2e: vd2e(0xd43) = CONST 
    0xd31: vd31(0x8) = CONST 
    0xd33: vd33 = SLOAD vd31(0x8)
    0xd34: vd34(0xd3e) = CONST 
    0xd38: vd38(0xa) = CONST 
    0xd3a: vd3a(0x1125) = CONST 
    0xd3d: vd3d_0 = CALLPRIVATE vd3a(0x1125), vd38(0xa), vab3_0, vd34(0xd3e)

    Begin block 0xd3e
    prev=[0xc8b], succ=[0xd43]
    =================================
    0xd3f: vd3f(0x1107) = CONST 
    0xd42: vd42_0 = CALLPRIVATE vd3f(0x1107), vd3d_0, vd33, vd2e(0xd43)

    Begin block 0xd43
    prev=[0xd3e], succ=[0x357]
    =================================
    0xd44: vd44(0x8) = CONST 
    0xd48: SSTORE vd44(0x8), vd42_0
    0xd4d: JUMP v324(0x357)

    Begin block 0x357
    prev=[0xd43], succ=[]
    =================================
    0x358: STOP 

}

function getMyEggs()() public {
    Begin block 0x359
    prev=[], succ=[0x361, 0x365]
    =================================
    0x35a: v35a = CALLVALUE 
    0x35c: v35c = ISZERO v35a
    0x35d: v35d(0x365) = CONST 
    0x360: JUMPI v35d(0x365), v35c

    Begin block 0x361
    prev=[0x359], succ=[]
    =================================
    0x361: v361(0x0) = CONST 
    0x364: REVERT v361(0x0), v361(0x0)

    Begin block 0x365
    prev=[0x359], succ=[0x36e]
    =================================
    0x367: v367(0x36e) = CONST 
    0x36a: v36a(0xd4e) = CONST 
    0x36d: v36d_0 = CALLPRIVATE v36a(0xd4e), v367(0x36e)

    Begin block 0x36e
    prev=[0x365], succ=[]
    =================================
    0x36f: v36f(0x40) = CONST 
    0x371: v371 = MLOAD v36f(0x40)
    0x375: MSTORE v371, v36d_0
    0x376: v376(0x20) = CONST 
    0x378: v378 = ADD v376(0x20), v371
    0x37c: v37c(0x40) = CONST 
    0x37e: v37e = MLOAD v37c(0x40)
    0x381: v381 = SUB v378, v37e
    0x383: RETURN v37e, v381

}

function lastHatch(address)() public {
    Begin block 0x384
    prev=[], succ=[0x38c, 0x390]
    =================================
    0x385: v385 = CALLVALUE 
    0x387: v387 = ISZERO v385
    0x388: v388(0x390) = CONST 
    0x38b: JUMPI v388(0x390), v387

    Begin block 0x38c
    prev=[0x384], succ=[]
    =================================
    0x38c: v38c(0x0) = CONST 
    0x38f: REVERT v38c(0x0), v38c(0x0)

    Begin block 0x390
    prev=[0x384], succ=[0xda6]
    =================================
    0x392: v392(0x3c5) = CONST 
    0x395: v395(0x4) = CONST 
    0x398: v398 = CALLDATASIZE 
    0x399: v399 = SUB v398, v395(0x4)
    0x39b: v39b = ADD v395(0x4), v399
    0x39f: v39f = CALLDATALOAD v395(0x4)
    0x3a0: v3a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b5: v3b5 = AND v3a0(0xffffffffffffffffffffffffffffffffffffffff), v39f
    0x3b7: v3b7(0x20) = CONST 
    0x3b9: v3b9(0x24) = ADD v3b7(0x20), v395(0x4)
    0x3c1: v3c1(0xda6) = CONST 
    0x3c4: JUMP v3c1(0xda6)

    Begin block 0xda6
    prev=[0x390], succ=[0x3c5]
    =================================
    0xda7: vda7(0x6) = CONST 
    0xda9: vda9(0x20) = CONST 
    0xdab: MSTORE vda9(0x20), vda7(0x6)
    0xdad: vdad(0x0) = CONST 
    0xdaf: MSTORE vdad(0x0), v3b5
    0xdb0: vdb0(0x40) = CONST 
    0xdb2: vdb2(0x0) = CONST 
    0xdb4: vdb4 = SHA3 vdb2(0x0), vdb0(0x40)
    0xdb5: vdb5(0x0) = CONST 
    0xdbb: vdbb = SLOAD vdb4
    0xdbd: JUMP v392(0x3c5)

    Begin block 0x3c5
    prev=[0xda6], succ=[]
    =================================
    0x3c6: v3c6(0x40) = CONST 
    0x3c8: v3c8 = MLOAD v3c6(0x40)
    0x3cc: MSTORE v3c8, vdbb
    0x3cd: v3cd(0x20) = CONST 
    0x3cf: v3cf = ADD v3cd(0x20), v3c8
    0x3d3: v3d3(0x40) = CONST 
    0x3d5: v3d5 = MLOAD v3d3(0x40)
    0x3d8: v3d8 = SUB v3cf, v3d5
    0x3da: RETURN v3d5, v3d8

}

function buyEggs()() public {
    Begin block 0x3db
    prev=[], succ=[0xdbe]
    =================================
    0x3dc: v3dc(0x3e3) = CONST 
    0x3df: v3df(0xdbe) = CONST 
    0x3e2: JUMP v3df(0xdbe)

    Begin block 0xdbe
    prev=[0x3db], succ=[0xdd7, 0xddb]
    =================================
    0xdbf: vdbf(0x0) = CONST 
    0xdc1: vdc1(0x3) = CONST 
    0xdc3: vdc3(0x0) = CONST 
    0xdc6: vdc6 = SLOAD vdc1(0x3)
    0xdc8: vdc8(0x100) = CONST 
    0xdcb: vdcb(0x1) = EXP vdc8(0x100), vdc3(0x0)
    0xdcd: vdcd = DIV vdc6, vdcb(0x1)
    0xdce: vdce(0xff) = CONST 
    0xdd0: vdd0 = AND vdce(0xff), vdcd
    0xdd1: vdd1 = ISZERO vdd0
    0xdd2: vdd2 = ISZERO vdd1
    0xdd3: vdd3(0xddb) = CONST 
    0xdd6: JUMPI vdd3(0xddb), vdd2

    Begin block 0xdd7
    prev=[0xdbe], succ=[]
    =================================
    0xdd7: vdd7(0x0) = CONST 
    0xdda: REVERT vdd7(0x0), vdd7(0x0)

    Begin block 0xddb
    prev=[0xdbe], succ=[0xe00]
    =================================
    0xddc: vddc(0xe05) = CONST 
    0xddf: vddf = CALLVALUE 
    0xde0: vde0(0xe00) = CONST 
    0xde3: vde3 = ADDRESS 
    0xde4: vde4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf9: vdf9 = AND vde4(0xffffffffffffffffffffffffffffffffffffffff), vde3
    0xdfa: vdfa = BALANCE vdf9
    0xdfb: vdfb = CALLVALUE 
    0xdfc: vdfc(0x1140) = CONST 
    0xdff: vdff_0 = CALLPRIVATE vdfc(0x1140), vdfb, vdfa, vde0(0xe00)

    Begin block 0xe00
    prev=[0xddb], succ=[0xe05]
    =================================
    0xe01: ve01(0x6f0) = CONST 
    0xe04: ve04_0 = CALLPRIVATE ve01(0x6f0), vdff_0, vddf, vddc(0xe05)

    Begin block 0xe05
    prev=[0xe00], succ=[0xe14]
    =================================
    0xe08: ve08(0xe19) = CONST 
    0xe0c: ve0c(0xe14) = CONST 
    0xe10: ve10(0x8dc) = CONST 
    0xe13: ve13_0 = CALLPRIVATE ve10(0x8dc), ve04_0, ve0c(0xe14)

    Begin block 0xe14
    prev=[0xe05], succ=[0xe19]
    =================================
    0xe15: ve15(0x1140) = CONST 
    0xe18: ve18_0 = CALLPRIVATE ve15(0x1140), ve13_0, ve04_0, ve08(0xe19)

    Begin block 0xe19
    prev=[0xe14], succ=[0xe60]
    =================================
    0xe1c: ve1c(0x3) = CONST 
    0xe1e: ve1e(0x1) = CONST 
    0xe21: ve21 = SLOAD ve1c(0x3)
    0xe23: ve23(0x100) = CONST 
    0xe26: ve26(0x100) = EXP ve23(0x100), ve1e(0x1)
    0xe28: ve28 = DIV ve21, ve26(0x100)
    0xe29: ve29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3e: ve3e = AND ve29(0xffffffffffffffffffffffffffffffffffffffff), ve28
    0xe3f: ve3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe54: ve54 = AND ve3f(0xffffffffffffffffffffffffffffffffffffffff), ve3e
    0xe55: ve55(0x8fc) = CONST 
    0xe58: ve58(0xe60) = CONST 
    0xe5b: ve5b = CALLVALUE 
    0xe5c: ve5c(0x8dc) = CONST 
    0xe5f: ve5f_0 = CALLPRIVATE ve5c(0x8dc), ve5b, ve58(0xe60)

    Begin block 0xe60
    prev=[0xe19], succ=[0xe82, 0xe8b]
    =================================
    0xe63: ve63 = ISZERO ve5f_0
    0xe64: ve64 = MUL ve63, ve55(0x8fc)
    0xe66: ve66(0x40) = CONST 
    0xe68: ve68 = MLOAD ve66(0x40)
    0xe69: ve69(0x0) = CONST 
    0xe6b: ve6b(0x40) = CONST 
    0xe6d: ve6d = MLOAD ve6b(0x40)
    0xe70: ve70 = SUB ve68, ve6d
    0xe75: ve75 = CALL ve64, ve54, ve5f_0, ve6d, ve70, ve6d, ve69(0x0)
    0xe7b: ve7b = ISZERO ve75
    0xe7d: ve7d = ISZERO ve7b
    0xe7e: ve7e(0xe8b) = CONST 
    0xe81: JUMPI ve7e(0xe8b), ve7d

    Begin block 0xe82
    prev=[0xe60], succ=[]
    =================================
    0xe82: ve82 = RETURNDATASIZE 
    0xe83: ve83(0x0) = CONST 
    0xe86: RETURNDATACOPY ve83(0x0), ve83(0x0), ve82
    0xe87: ve87 = RETURNDATASIZE 
    0xe88: ve88(0x0) = CONST 
    0xe8a: REVERT ve88(0x0), ve87

    Begin block 0xe8b
    prev=[0xe60], succ=[0xed5]
    =================================
    0xe8d: ve8d(0xed5) = CONST 
    0xe90: ve90(0x5) = CONST 
    0xe92: ve92(0x0) = CONST 
    0xe94: ve94 = CALLER 
    0xe95: ve95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeaa: veaa = AND ve95(0xffffffffffffffffffffffffffffffffffffffff), ve94
    0xeab: veab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec0: vec0 = AND veab(0xffffffffffffffffffffffffffffffffffffffff), veaa
    0xec2: MSTORE ve92(0x0), vec0
    0xec3: vec3(0x20) = CONST 
    0xec5: vec5(0x20) = ADD vec3(0x20), ve92(0x0)
    0xec8: MSTORE vec5(0x20), ve90(0x5)
    0xec9: vec9(0x20) = CONST 
    0xecb: vecb(0x40) = ADD vec9(0x20), vec5(0x20)
    0xecc: vecc(0x0) = CONST 
    0xece: vece = SHA3 vecc(0x0), vecb(0x40)
    0xecf: vecf = SLOAD vece
    0xed1: ved1(0x1107) = CONST 
    0xed4: ved4_0 = CALLPRIVATE ved1(0x1107), ve18_0, vecf, ve8d(0xed5)

    Begin block 0xed5
    prev=[0xe8b], succ=[0x3e3]
    =================================
    0xed6: ved6(0x5) = CONST 
    0xed8: ved8(0x0) = CONST 
    0xeda: veda = CALLER 
    0xedb: vedb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef0: vef0 = AND vedb(0xffffffffffffffffffffffffffffffffffffffff), veda
    0xef1: vef1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf06: vf06 = AND vef1(0xffffffffffffffffffffffffffffffffffffffff), vef0
    0xf08: MSTORE ved8(0x0), vf06
    0xf09: vf09(0x20) = CONST 
    0xf0b: vf0b(0x20) = ADD vf09(0x20), ved8(0x0)
    0xf0e: MSTORE vf0b(0x20), ved6(0x5)
    0xf0f: vf0f(0x20) = CONST 
    0xf11: vf11(0x40) = ADD vf0f(0x20), vf0b(0x20)
    0xf12: vf12(0x0) = CONST 
    0xf14: vf14 = SHA3 vf12(0x0), vf11(0x40)
    0xf17: SSTORE vf14, ved4_0
    0xf1a: JUMP v3dc(0x3e3)

    Begin block 0x3e3
    prev=[0xed5], succ=[]
    =================================
    0x3e4: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x3e5
    prev=[], succ=[0x3ed, 0x3f1]
    =================================
    0x3e6: v3e6 = CALLVALUE 
    0x3e8: v3e8 = ISZERO v3e6
    0x3e9: v3e9(0x3f1) = CONST 
    0x3ec: JUMPI v3e9(0x3f1), v3e8

    Begin block 0x3ed
    prev=[0x3e5], succ=[]
    =================================
    0x3ed: v3ed(0x0) = CONST 
    0x3f0: REVERT v3ed(0x0), v3ed(0x0)

    Begin block 0x3f1
    prev=[0x3e5], succ=[0xf1b]
    =================================
    0x3f3: v3f3(0x426) = CONST 
    0x3f6: v3f6(0x4) = CONST 
    0x3f9: v3f9 = CALLDATASIZE 
    0x3fa: v3fa = SUB v3f9, v3f6(0x4)
    0x3fc: v3fc = ADD v3f6(0x4), v3fa
    0x400: v400 = CALLDATALOAD v3f6(0x4)
    0x401: v401(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x416: v416 = AND v401(0xffffffffffffffffffffffffffffffffffffffff), v400
    0x418: v418(0x20) = CONST 
    0x41a: v41a(0x24) = ADD v418(0x20), v3f6(0x4)
    0x422: v422(0xf1b) = CONST 
    0x425: JUMP v422(0xf1b)

    Begin block 0xf1b
    prev=[0x3f1], succ=[0x426]
    =================================
    0xf1c: vf1c(0x5) = CONST 
    0xf1e: vf1e(0x20) = CONST 
    0xf20: MSTORE vf1e(0x20), vf1c(0x5)
    0xf22: vf22(0x0) = CONST 
    0xf24: MSTORE vf22(0x0), v416
    0xf25: vf25(0x40) = CONST 
    0xf27: vf27(0x0) = CONST 
    0xf29: vf29 = SHA3 vf27(0x0), vf25(0x40)
    0xf2a: vf2a(0x0) = CONST 
    0xf30: vf30 = SLOAD vf29
    0xf32: JUMP v3f3(0x426)

    Begin block 0x426
    prev=[0xf1b], succ=[]
    =================================
    0x427: v427(0x40) = CONST 
    0x429: v429 = MLOAD v427(0x40)
    0x42d: MSTORE v429, vf30
    0x42e: v42e(0x20) = CONST 
    0x430: v430 = ADD v42e(0x20), v429
    0x434: v434(0x40) = CONST 
    0x436: v436 = MLOAD v434(0x40)
    0x439: v439 = SUB v430, v436
    0x43b: RETURN v436, v439

}

function EGGS_TO_HATCH_1SHRIMP()() public {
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
    prev=[0x43c], succ=[0xf33]
    =================================
    0x44a: v44a(0x451) = CONST 
    0x44d: v44d(0xf33) = CONST 
    0x450: JUMP v44d(0xf33)

    Begin block 0xf33
    prev=[0x448], succ=[0x451]
    =================================
    0xf34: vf34(0x0) = CONST 
    0xf36: vf36 = SLOAD vf34(0x0)
    0xf38: JUMP v44a(0x451)

    Begin block 0x451
    prev=[0xf33], succ=[]
    =================================
    0x452: v452(0x40) = CONST 
    0x454: v454 = MLOAD v452(0x40)
    0x458: MSTORE v454, vf36
    0x459: v459(0x20) = CONST 
    0x45b: v45b = ADD v459(0x20), v454
    0x45f: v45f(0x40) = CONST 
    0x461: v461 = MLOAD v45f(0x40)
    0x464: v464 = SUB v45b, v461
    0x466: RETURN v461, v464

}

function hatcheryShrimp(address)() public {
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
    prev=[0x467], succ=[0xf39]
    =================================
    0x475: v475(0x4a8) = CONST 
    0x478: v478(0x4) = CONST 
    0x47b: v47b = CALLDATASIZE 
    0x47c: v47c = SUB v47b, v478(0x4)
    0x47e: v47e = ADD v478(0x4), v47c
    0x482: v482 = CALLDATALOAD v478(0x4)
    0x483: v483(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x498: v498 = AND v483(0xffffffffffffffffffffffffffffffffffffffff), v482
    0x49a: v49a(0x20) = CONST 
    0x49c: v49c(0x24) = ADD v49a(0x20), v478(0x4)
    0x4a4: v4a4(0xf39) = CONST 
    0x4a7: JUMP v4a4(0xf39)

    Begin block 0xf39
    prev=[0x473], succ=[0x4a8]
    =================================
    0xf3a: vf3a(0x4) = CONST 
    0xf3c: vf3c(0x20) = CONST 
    0xf3e: MSTORE vf3c(0x20), vf3a(0x4)
    0xf40: vf40(0x0) = CONST 
    0xf42: MSTORE vf40(0x0), v498
    0xf43: vf43(0x40) = CONST 
    0xf45: vf45(0x0) = CONST 
    0xf47: vf47 = SHA3 vf45(0x0), vf43(0x40)
    0xf48: vf48(0x0) = CONST 
    0xf4e: vf4e = SLOAD vf47
    0xf50: JUMP v475(0x4a8)

    Begin block 0x4a8
    prev=[0xf39], succ=[]
    =================================
    0x4a9: v4a9(0x40) = CONST 
    0x4ab: v4ab = MLOAD v4a9(0x40)
    0x4af: MSTORE v4ab, vf4e
    0x4b0: v4b0(0x20) = CONST 
    0x4b2: v4b2 = ADD v4b0(0x20), v4ab
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: v4b8 = MLOAD v4b6(0x40)
    0x4bb: v4bb = SUB v4b2, v4b8
    0x4bd: RETURN v4b8, v4bb

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x4be
    prev=[], succ=[0x4c6, 0x4ca]
    =================================
    0x4bf: v4bf = CALLVALUE 
    0x4c1: v4c1 = ISZERO v4bf
    0x4c2: v4c2(0x4ca) = CONST 
    0x4c5: JUMPI v4c2(0x4ca), v4c1

    Begin block 0x4c6
    prev=[0x4be], succ=[]
    =================================
    0x4c6: v4c6(0x0) = CONST 
    0x4c9: REVERT v4c6(0x0), v4c6(0x0)

    Begin block 0x4ca
    prev=[0x4be], succ=[0x4e9]
    =================================
    0x4cc: v4cc(0x4e9) = CONST 
    0x4cf: v4cf(0x4) = CONST 
    0x4d2: v4d2 = CALLDATASIZE 
    0x4d3: v4d3 = SUB v4d2, v4cf(0x4)
    0x4d5: v4d5 = ADD v4cf(0x4), v4d3
    0x4d9: v4d9 = CALLDATALOAD v4cf(0x4)
    0x4db: v4db(0x20) = CONST 
    0x4dd: v4dd(0x24) = ADD v4db(0x20), v4cf(0x4)
    0x4e5: v4e5(0xf51) = CONST 
    0x4e8: v4e8_0 = CALLPRIVATE v4e5(0xf51), v4d9, v4cc(0x4e9)

    Begin block 0x4e9
    prev=[0x4ca], succ=[]
    =================================
    0x4ea: v4ea(0x40) = CONST 
    0x4ec: v4ec = MLOAD v4ea(0x40)
    0x4f0: MSTORE v4ec, v4e8_0
    0x4f1: v4f1(0x20) = CONST 
    0x4f3: v4f3 = ADD v4f1(0x20), v4ec
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fc: v4fc = SUB v4f3, v4f9
    0x4fe: RETURN v4f9, v4fc

}

function calculateEggSell(uint256)() public {
    Begin block 0x4ff
    prev=[], succ=[0x507, 0x50b]
    =================================
    0x500: v500 = CALLVALUE 
    0x502: v502 = ISZERO v500
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x4ff], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x4ff], succ=[0x52a]
    =================================
    0x50d: v50d(0x52a) = CONST 
    0x510: v510(0x4) = CONST 
    0x513: v513 = CALLDATASIZE 
    0x514: v514 = SUB v513, v510(0x4)
    0x516: v516 = ADD v510(0x4), v514
    0x51a: v51a = CALLDATALOAD v510(0x4)
    0x51c: v51c(0x20) = CONST 
    0x51e: v51e(0x24) = ADD v51c(0x20), v510(0x4)
    0x526: v526(0xf7b) = CONST 
    0x529: v529_0 = CALLPRIVATE v526(0xf7b), v51a, v50d(0x52a)

    Begin block 0x52a
    prev=[0x50b], succ=[]
    =================================
    0x52b: v52b(0x40) = CONST 
    0x52d: v52d = MLOAD v52b(0x40)
    0x531: MSTORE v52d, v529_0
    0x532: v532(0x20) = CONST 
    0x534: v534 = ADD v532(0x20), v52d
    0x538: v538(0x40) = CONST 
    0x53a: v53a = MLOAD v538(0x40)
    0x53d: v53d = SUB v534, v53a
    0x53f: RETURN v53a, v53d

}

function referrals(address)() public {
    Begin block 0x540
    prev=[], succ=[0x548, 0x54c]
    =================================
    0x541: v541 = CALLVALUE 
    0x543: v543 = ISZERO v541
    0x544: v544(0x54c) = CONST 
    0x547: JUMPI v544(0x54c), v543

    Begin block 0x548
    prev=[0x540], succ=[]
    =================================
    0x548: v548(0x0) = CONST 
    0x54b: REVERT v548(0x0), v548(0x0)

    Begin block 0x54c
    prev=[0x540], succ=[0xfa8]
    =================================
    0x54e: v54e(0x581) = CONST 
    0x551: v551(0x4) = CONST 
    0x554: v554 = CALLDATASIZE 
    0x555: v555 = SUB v554, v551(0x4)
    0x557: v557 = ADD v551(0x4), v555
    0x55b: v55b = CALLDATALOAD v551(0x4)
    0x55c: v55c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x571: v571 = AND v55c(0xffffffffffffffffffffffffffffffffffffffff), v55b
    0x573: v573(0x20) = CONST 
    0x575: v575(0x24) = ADD v573(0x20), v551(0x4)
    0x57d: v57d(0xfa8) = CONST 
    0x580: JUMP v57d(0xfa8)

    Begin block 0xfa8
    prev=[0x54c], succ=[0x581]
    =================================
    0xfa9: vfa9(0x7) = CONST 
    0xfab: vfab(0x20) = CONST 
    0xfad: MSTORE vfab(0x20), vfa9(0x7)
    0xfaf: vfaf(0x0) = CONST 
    0xfb1: MSTORE vfaf(0x0), v571
    0xfb2: vfb2(0x40) = CONST 
    0xfb4: vfb4(0x0) = CONST 
    0xfb6: vfb6 = SHA3 vfb4(0x0), vfb2(0x40)
    0xfb7: vfb7(0x0) = CONST 
    0xfbb: vfbb = SLOAD vfb6
    0xfbd: vfbd(0x100) = CONST 
    0xfc0: vfc0(0x1) = EXP vfbd(0x100), vfb7(0x0)
    0xfc2: vfc2 = DIV vfbb, vfc0(0x1)
    0xfc3: vfc3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd8: vfd8 = AND vfc3(0xffffffffffffffffffffffffffffffffffffffff), vfc2
    0xfda: JUMP v54e(0x581)

    Begin block 0x581
    prev=[0xfa8], succ=[]
    =================================
    0x582: v582(0x40) = CONST 
    0x584: v584 = MLOAD v582(0x40)
    0x587: v587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59c: v59c = AND v587(0xffffffffffffffffffffffffffffffffffffffff), vfd8
    0x59d: v59d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b2: v5b2 = AND v59d(0xffffffffffffffffffffffffffffffffffffffff), v59c
    0x5b4: MSTORE v584, v5b2
    0x5b5: v5b5(0x20) = CONST 
    0x5b7: v5b7 = ADD v5b5(0x20), v584
    0x5bb: v5bb(0x40) = CONST 
    0x5bd: v5bd = MLOAD v5bb(0x40)
    0x5c0: v5c0 = SUB v5b7, v5bd
    0x5c2: RETURN v5bd, v5c0

}

function getMyShrimp()() public {
    Begin block 0x5c3
    prev=[], succ=[0x5cb, 0x5cf]
    =================================
    0x5c4: v5c4 = CALLVALUE 
    0x5c6: v5c6 = ISZERO v5c4
    0x5c7: v5c7(0x5cf) = CONST 
    0x5ca: JUMPI v5c7(0x5cf), v5c6

    Begin block 0x5cb
    prev=[0x5c3], succ=[]
    =================================
    0x5cb: v5cb(0x0) = CONST 
    0x5ce: REVERT v5cb(0x0), v5cb(0x0)

    Begin block 0x5cf
    prev=[0x5c3], succ=[0xfdb]
    =================================
    0x5d1: v5d1(0x5d8) = CONST 
    0x5d4: v5d4(0xfdb) = CONST 
    0x5d7: JUMP v5d4(0xfdb)

    Begin block 0xfdb
    prev=[0x5cf], succ=[0x5d8]
    =================================
    0xfdc: vfdc(0x0) = CONST 
    0xfde: vfde(0x4) = CONST 
    0xfe0: vfe0(0x0) = CONST 
    0xfe2: vfe2 = CALLER 
    0xfe3: vfe3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff8: vff8 = AND vfe3(0xffffffffffffffffffffffffffffffffffffffff), vfe2
    0xff9: vff9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100e: v100e = AND vff9(0xffffffffffffffffffffffffffffffffffffffff), vff8
    0x1010: MSTORE vfe0(0x0), v100e
    0x1011: v1011(0x20) = CONST 
    0x1013: v1013(0x20) = ADD v1011(0x20), vfe0(0x0)
    0x1016: MSTORE v1013(0x20), vfde(0x4)
    0x1017: v1017(0x20) = CONST 
    0x1019: v1019(0x40) = ADD v1017(0x20), v1013(0x20)
    0x101a: v101a(0x0) = CONST 
    0x101c: v101c = SHA3 v101a(0x0), v1019(0x40)
    0x101d: v101d = SLOAD v101c
    0x1021: JUMP v5d1(0x5d8)

    Begin block 0x5d8
    prev=[0xfdb], succ=[]
    =================================
    0x5d9: v5d9(0x40) = CONST 
    0x5db: v5db = MLOAD v5d9(0x40)
    0x5df: MSTORE v5db, v101d
    0x5e0: v5e0(0x20) = CONST 
    0x5e2: v5e2 = ADD v5e0(0x20), v5db
    0x5e6: v5e6(0x40) = CONST 
    0x5e8: v5e8 = MLOAD v5e6(0x40)
    0x5eb: v5eb = SUB v5e2, v5e8
    0x5ed: RETURN v5e8, v5eb

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x5ee
    prev=[], succ=[0x5f6, 0x5fa]
    =================================
    0x5ef: v5ef = CALLVALUE 
    0x5f1: v5f1 = ISZERO v5ef
    0x5f2: v5f2(0x5fa) = CONST 
    0x5f5: JUMPI v5f2(0x5fa), v5f1

    Begin block 0x5f6
    prev=[0x5ee], succ=[]
    =================================
    0x5f6: v5f6(0x0) = CONST 
    0x5f9: REVERT v5f6(0x0), v5f6(0x0)

    Begin block 0x5fa
    prev=[0x5ee], succ=[0x62f]
    =================================
    0x5fc: v5fc(0x62f) = CONST 
    0x5ff: v5ff(0x4) = CONST 
    0x602: v602 = CALLDATASIZE 
    0x603: v603 = SUB v602, v5ff(0x4)
    0x605: v605 = ADD v5ff(0x4), v603
    0x609: v609 = CALLDATALOAD v5ff(0x4)
    0x60a: v60a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61f: v61f = AND v60a(0xffffffffffffffffffffffffffffffffffffffff), v609
    0x621: v621(0x20) = CONST 
    0x623: v623(0x24) = ADD v621(0x20), v5ff(0x4)
    0x62b: v62b(0x1022) = CONST 
    0x62e: v62e_0 = CALLPRIVATE v62b(0x1022), v61f, v5fc(0x62f)

    Begin block 0x62f
    prev=[0x5fa], succ=[]
    =================================
    0x630: v630(0x40) = CONST 
    0x632: v632 = MLOAD v630(0x40)
    0x636: MSTORE v632, v62e_0
    0x637: v637(0x20) = CONST 
    0x639: v639 = ADD v637(0x20), v632
    0x63d: v63d(0x40) = CONST 
    0x63f: v63f = MLOAD v63d(0x40)
    0x642: v642 = SUB v639, v63f
    0x644: RETURN v63f, v642

}

function 0x69d(v69darg0, v69darg1, v69darg2, v69darg3) private {
    Begin block 0x69d
    prev=[], succ=[0x6ae]
    =================================
    0x69e: v69e(0x0) = CONST 
    0x6a0: v6a0(0x6e7) = CONST 
    0x6a3: v6a3(0x6ae) = CONST 
    0x6a6: v6a6(0x1) = CONST 
    0x6a8: v6a8 = SLOAD v6a6(0x1)
    0x6aa: v6aa(0x10cc) = CONST 
    0x6ad: v6ad_0 = CALLPRIVATE v6aa(0x10cc), v69darg0, v6a8, v6a3(0x6ae)

    Begin block 0x6ae
    prev=[0x69d], succ=[0x6c6]
    =================================
    0x6af: v6af(0x6e2) = CONST 
    0x6b2: v6b2(0x2) = CONST 
    0x6b4: v6b4 = SLOAD v6b2(0x2)
    0x6b5: v6b5(0x6dd) = CONST 
    0x6b8: v6b8(0x6d7) = CONST 
    0x6bb: v6bb(0x6c6) = CONST 
    0x6be: v6be(0x1) = CONST 
    0x6c0: v6c0 = SLOAD v6be(0x1)
    0x6c2: v6c2(0x10cc) = CONST 
    0x6c5: v6c5_0 = CALLPRIVATE v6c2(0x10cc), v69darg1, v6c0, v6bb(0x6c6)

    Begin block 0x6c6
    prev=[0x6ae], succ=[0x6d2]
    =================================
    0x6c7: v6c7(0x6d2) = CONST 
    0x6ca: v6ca(0x2) = CONST 
    0x6cc: v6cc = SLOAD v6ca(0x2)
    0x6ce: v6ce(0x10cc) = CONST 
    0x6d1: v6d1_0 = CALLPRIVATE v6ce(0x10cc), v69darg2, v6cc, v6c7(0x6d2)

    Begin block 0x6d2
    prev=[0x6c6], succ=[0x6d7]
    =================================
    0x6d3: v6d3(0x1107) = CONST 
    0x6d6: v6d6_0 = CALLPRIVATE v6d3(0x1107), v6d1_0, v6c5_0, v6b8(0x6d7)

    Begin block 0x6d7
    prev=[0x6d2], succ=[0x6dd]
    =================================
    0x6d9: v6d9(0x1125) = CONST 
    0x6dc: v6dc_0 = CALLPRIVATE v6d9(0x1125), v69darg2, v6d6_0, v6b5(0x6dd)

    Begin block 0x6dd
    prev=[0x6d7], succ=[0x6e2]
    =================================
    0x6de: v6de(0x1107) = CONST 
    0x6e1: v6e1_0 = CALLPRIVATE v6de(0x1107), v6dc_0, v6b4, v6af(0x6e2)

    Begin block 0x6e2
    prev=[0x6dd], succ=[0x6e7]
    =================================
    0x6e3: v6e3(0x1125) = CONST 
    0x6e6: v6e6_0 = CALLPRIVATE v6e3(0x1125), v6e1_0, v6ad_0, v6a0(0x6e7)

    Begin block 0x6e7
    prev=[0x6e2], succ=[]
    =================================
    0x6ef: RETURNPRIVATE v69darg3, v6e6_0

}

function 0x6f0(v6f0arg0, v6f0arg1, v6f0arg2) private {
    Begin block 0x6f0
    prev=[], succ=[0x6ff]
    =================================
    0x6f1: v6f1(0x0) = CONST 
    0x6f3: v6f3(0x6ff) = CONST 
    0x6f8: v6f8(0x8) = CONST 
    0x6fa: v6fa = SLOAD v6f8(0x8)
    0x6fb: v6fb(0x69d) = CONST 
    0x6fe: v6fe_0 = CALLPRIVATE v6fb(0x69d), v6fa, v6f0arg0, v6f0arg1, v6f3(0x6ff)

    Begin block 0x6ff
    prev=[0x6f0], succ=[]
    =================================
    0x706: RETURNPRIVATE v6f0arg2, v6fe_0

}

function 0x70d(v70darg0) private {
    Begin block 0x70d
    prev=[], succ=[0x729, 0x72d]
    =================================
    0x70e: v70e(0x0) = CONST 
    0x711: v711(0x0) = CONST 
    0x713: v713(0x3) = CONST 
    0x715: v715(0x0) = CONST 
    0x718: v718 = SLOAD v713(0x3)
    0x71a: v71a(0x100) = CONST 
    0x71d: v71d(0x1) = EXP v71a(0x100), v715(0x0)
    0x71f: v71f = DIV v718, v71d(0x1)
    0x720: v720(0xff) = CONST 
    0x722: v722 = AND v720(0xff), v71f
    0x723: v723 = ISZERO v722
    0x724: v724 = ISZERO v723
    0x725: v725(0x72d) = CONST 
    0x728: JUMPI v725(0x72d), v724

    Begin block 0x729
    prev=[0x70d], succ=[]
    =================================
    0x729: v729(0x0) = CONST 
    0x72c: REVERT v729(0x0), v729(0x0)

    Begin block 0x72d
    prev=[0x70d], succ=[0x735]
    =================================
    0x72e: v72e(0x735) = CONST 
    0x731: v731(0xd4e) = CONST 
    0x734: v734_0 = CALLPRIVATE v731(0xd4e), v72e(0x735)

    Begin block 0x735
    prev=[0x72d], succ=[0x740]
    =================================
    0x738: v738(0x740) = CONST 
    0x73c: v73c(0xf7b) = CONST 
    0x73f: v73f_0 = CALLPRIVATE v73c(0xf7b), v734_0, v738(0x740)

    Begin block 0x740
    prev=[0x735], succ=[0x74b]
    =================================
    0x743: v743(0x74b) = CONST 
    0x747: v747(0x8dc) = CONST 
    0x74a: v74a_0 = CALLPRIVATE v747(0x8dc), v73f_0, v743(0x74b)

    Begin block 0x74b
    prev=[0x740], succ=[0x7e2]
    =================================
    0x74e: v74e(0x0) = CONST 
    0x750: v750(0x5) = CONST 
    0x752: v752(0x0) = CONST 
    0x754: v754 = CALLER 
    0x755: v755(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76a: v76a = AND v755(0xffffffffffffffffffffffffffffffffffffffff), v754
    0x76b: v76b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x780: v780 = AND v76b(0xffffffffffffffffffffffffffffffffffffffff), v76a
    0x782: MSTORE v752(0x0), v780
    0x783: v783(0x20) = CONST 
    0x785: v785(0x20) = ADD v783(0x20), v752(0x0)
    0x788: MSTORE v785(0x20), v750(0x5)
    0x789: v789(0x20) = CONST 
    0x78b: v78b(0x40) = ADD v789(0x20), v785(0x20)
    0x78c: v78c(0x0) = CONST 
    0x78e: v78e = SHA3 v78c(0x0), v78b(0x40)
    0x791: SSTORE v78e, v74e(0x0)
    0x793: v793 = TIMESTAMP 
    0x794: v794(0x6) = CONST 
    0x796: v796(0x0) = CONST 
    0x798: v798 = CALLER 
    0x799: v799(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ae: v7ae = AND v799(0xffffffffffffffffffffffffffffffffffffffff), v798
    0x7af: v7af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c4: v7c4 = AND v7af(0xffffffffffffffffffffffffffffffffffffffff), v7ae
    0x7c6: MSTORE v796(0x0), v7c4
    0x7c7: v7c7(0x20) = CONST 
    0x7c9: v7c9(0x20) = ADD v7c7(0x20), v796(0x0)
    0x7cc: MSTORE v7c9(0x20), v794(0x6)
    0x7cd: v7cd(0x20) = CONST 
    0x7cf: v7cf(0x40) = ADD v7cd(0x20), v7c9(0x20)
    0x7d0: v7d0(0x0) = CONST 
    0x7d2: v7d2 = SHA3 v7d0(0x0), v7cf(0x40)
    0x7d5: SSTORE v7d2, v793
    0x7d7: v7d7(0x7e2) = CONST 
    0x7da: v7da(0x8) = CONST 
    0x7dc: v7dc = SLOAD v7da(0x8)
    0x7de: v7de(0x1107) = CONST 
    0x7e1: v7e1_0 = CALLPRIVATE v7de(0x1107), v734_0, v7dc, v7d7(0x7e2)

    Begin block 0x7e2
    prev=[0x74b], succ=[0x847, 0x850]
    =================================
    0x7e3: v7e3(0x8) = CONST 
    0x7e7: SSTORE v7e3(0x8), v7e1_0
    0x7e9: v7e9(0x3) = CONST 
    0x7eb: v7eb(0x1) = CONST 
    0x7ee: v7ee = SLOAD v7e9(0x3)
    0x7f0: v7f0(0x100) = CONST 
    0x7f3: v7f3(0x100) = EXP v7f0(0x100), v7eb(0x1)
    0x7f5: v7f5 = DIV v7ee, v7f3(0x100)
    0x7f6: v7f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80b: v80b = AND v7f6(0xffffffffffffffffffffffffffffffffffffffff), v7f5
    0x80c: v80c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x821: v821 = AND v80c(0xffffffffffffffffffffffffffffffffffffffff), v80b
    0x822: v822(0x8fc) = CONST 
    0x828: v828 = ISZERO v74a_0
    0x829: v829 = MUL v828, v822(0x8fc)
    0x82b: v82b(0x40) = CONST 
    0x82d: v82d = MLOAD v82b(0x40)
    0x82e: v82e(0x0) = CONST 
    0x830: v830(0x40) = CONST 
    0x832: v832 = MLOAD v830(0x40)
    0x835: v835 = SUB v82d, v832
    0x83a: v83a = CALL v829, v821, v74a_0, v832, v835, v832, v82e(0x0)
    0x840: v840 = ISZERO v83a
    0x842: v842 = ISZERO v840
    0x843: v843(0x850) = CONST 
    0x846: JUMPI v843(0x850), v842

    Begin block 0x847
    prev=[0x7e2], succ=[]
    =================================
    0x847: v847 = RETURNDATASIZE 
    0x848: v848(0x0) = CONST 
    0x84b: RETURNDATACOPY v848(0x0), v848(0x0), v847
    0x84c: v84c = RETURNDATASIZE 
    0x84d: v84d(0x0) = CONST 
    0x84f: REVERT v84d(0x0), v84c

    Begin block 0x850
    prev=[0x7e2], succ=[0x875]
    =================================
    0x852: v852 = CALLER 
    0x853: v853(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x868: v868 = AND v853(0xffffffffffffffffffffffffffffffffffffffff), v852
    0x869: v869(0x8fc) = CONST 
    0x86c: v86c(0x875) = CONST 
    0x871: v871(0x1140) = CONST 
    0x874: v874_0 = CALLPRIVATE v871(0x1140), v74a_0, v73f_0, v86c(0x875)

    Begin block 0x875
    prev=[0x850], succ=[0x897, 0x8a0]
    =================================
    0x878: v878 = ISZERO v874_0
    0x879: v879 = MUL v878, v869(0x8fc)
    0x87b: v87b(0x40) = CONST 
    0x87d: v87d = MLOAD v87b(0x40)
    0x87e: v87e(0x0) = CONST 
    0x880: v880(0x40) = CONST 
    0x882: v882 = MLOAD v880(0x40)
    0x885: v885 = SUB v87d, v882
    0x88a: v88a = CALL v879, v868, v874_0, v882, v885, v882, v87e(0x0)
    0x890: v890 = ISZERO v88a
    0x892: v892 = ISZERO v890
    0x893: v893(0x8a0) = CONST 
    0x896: JUMPI v893(0x8a0), v892

    Begin block 0x897
    prev=[0x875], succ=[]
    =================================
    0x897: v897 = RETURNDATASIZE 
    0x898: v898(0x0) = CONST 
    0x89b: RETURNDATACOPY v898(0x0), v898(0x0), v897
    0x89c: v89c = RETURNDATASIZE 
    0x89d: v89d(0x0) = CONST 
    0x89f: REVERT v89d(0x0), v89c

    Begin block 0x8a0
    prev=[0x875], succ=[]
    =================================
    0x8a5: RETURNPRIVATE v70darg0

}

function 0x8dc(v8dcarg0, v8dcarg1) private {
    Begin block 0x8dc
    prev=[], succ=[0x8ec]
    =================================
    0x8dd: v8dd(0x0) = CONST 
    0x8df: v8df(0x8f3) = CONST 
    0x8e2: v8e2(0x8ec) = CONST 
    0x8e6: v8e6(0x4) = CONST 
    0x8e8: v8e8(0x10cc) = CONST 
    0x8eb: v8eb_0 = CALLPRIVATE v8e8(0x10cc), v8e6(0x4), v8dcarg0, v8e2(0x8ec)

    Begin block 0x8ec
    prev=[0x8dc], succ=[0x8f3]
    =================================
    0x8ed: v8ed(0x64) = CONST 
    0x8ef: v8ef(0x1125) = CONST 
    0x8f2: v8f2_0 = CALLPRIVATE v8ef(0x1125), v8ed(0x64), v8eb_0, v8df(0x8f3)

    Begin block 0x8f3
    prev=[0x8ec], succ=[]
    =================================
    0x8f9: RETURNPRIVATE v8dcarg1, v8f2_0

}

function 0xd4e(vd4earg0) private {
    Begin block 0xd4e
    prev=[], succ=[0xd9c]
    =================================
    0xd4f: vd4f(0x0) = CONST 
    0xd51: vd51(0xda1) = CONST 
    0xd54: vd54(0x5) = CONST 
    0xd56: vd56(0x0) = CONST 
    0xd58: vd58 = CALLER 
    0xd59: vd59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6e: vd6e = AND vd59(0xffffffffffffffffffffffffffffffffffffffff), vd58
    0xd6f: vd6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd84: vd84 = AND vd6f(0xffffffffffffffffffffffffffffffffffffffff), vd6e
    0xd86: MSTORE vd56(0x0), vd84
    0xd87: vd87(0x20) = CONST 
    0xd89: vd89(0x20) = ADD vd87(0x20), vd56(0x0)
    0xd8c: MSTORE vd89(0x20), vd54(0x5)
    0xd8d: vd8d(0x20) = CONST 
    0xd8f: vd8f(0x40) = ADD vd8d(0x20), vd89(0x20)
    0xd90: vd90(0x0) = CONST 
    0xd92: vd92 = SHA3 vd90(0x0), vd8f(0x40)
    0xd93: vd93 = SLOAD vd92
    0xd94: vd94(0xd9c) = CONST 
    0xd97: vd97 = CALLER 
    0xd98: vd98(0x1022) = CONST 
    0xd9b: vd9b_0 = CALLPRIVATE vd98(0x1022), vd97, vd94(0xd9c)

    Begin block 0xd9c
    prev=[0xd4e], succ=[0xda1]
    =================================
    0xd9d: vd9d(0x1107) = CONST 
    0xda0: vda0_0 = CALLPRIVATE vd9d(0x1107), vd9b_0, vd93, vd51(0xda1)

    Begin block 0xda1
    prev=[0xd9c], succ=[]
    =================================
    0xda5: RETURNPRIVATE vd4earg0, vda0_0

}

function 0xf51(vf51arg0, vf51arg1) private {
    Begin block 0xf51
    prev=[], succ=[0xf74]
    =================================
    0xf52: vf52(0x0) = CONST 
    0xf54: vf54(0xf74) = CONST 
    0xf58: vf58 = ADDRESS 
    0xf59: vf59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6e: vf6e = AND vf59(0xffffffffffffffffffffffffffffffffffffffff), vf58
    0xf6f: vf6f = BALANCE vf6e
    0xf70: vf70(0x6f0) = CONST 
    0xf73: vf73_0 = CALLPRIVATE vf70(0x6f0), vf6f, vf51arg0, vf54(0xf74)

    Begin block 0xf74
    prev=[0xf51], succ=[]
    =================================
    0xf7a: RETURNPRIVATE vf51arg1, vf73_0

}

function 0xf7b(vf7barg0, vf7barg1) private {
    Begin block 0xf7b
    prev=[], succ=[0xfa1]
    =================================
    0xf7c: vf7c(0x0) = CONST 
    0xf7e: vf7e(0xfa1) = CONST 
    0xf82: vf82(0x8) = CONST 
    0xf84: vf84 = SLOAD vf82(0x8)
    0xf85: vf85 = ADDRESS 
    0xf86: vf86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9b: vf9b = AND vf86(0xffffffffffffffffffffffffffffffffffffffff), vf85
    0xf9c: vf9c = BALANCE vf9b
    0xf9d: vf9d(0x69d) = CONST 
    0xfa0: vfa0_0 = CALLPRIVATE vf9d(0x69d), vf9c, vf84, vf7barg0, vf7e(0xfa1)

    Begin block 0xfa1
    prev=[0xf7b], succ=[]
    =================================
    0xfa7: RETURNPRIVATE vf7barg1, vfa0_0

}

