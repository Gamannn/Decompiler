// ---- Gigahorse recovered facts ----
// Contract: b04_contract_133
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
    prev=[], succ=[0xd, 0x20634]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x11634: v11634(0x20634) = CONST 
    0x11654: JUMPI v11634(0x20634), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x21034]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa0f8168) = CONST 
    0x3c: v3c = EQ v37(0xa0f8168), v35
    0x12034: v12034(0x21034) = CONST 
    0x12054: JUMPI v12034(0x21034), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x21a34]
    =================================
    0x42: v42(0x12065fe0) = CONST 
    0x47: v47 = EQ v42(0x12065fe0), v35
    0x12a34: v12a34(0x21a34) = CONST 
    0x12a54: JUMPI v12a34(0x21a34), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x22434]
    =================================
    0x4d: v4d(0x158ef93e) = CONST 
    0x52: v52 = EQ v4d(0x158ef93e), v35
    0x13434: v13434(0x22434) = CONST 
    0x13454: JUMPI v13434(0x22434), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x22e34]
    =================================
    0x58: v58(0x229824c4) = CONST 
    0x5d: v5d = EQ v58(0x229824c4), v35
    0x13e34: v13e34(0x22e34) = CONST 
    0x13e54: JUMPI v13e34(0x22e34), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x23834]
    =================================
    0x63: v63(0x23b3c771) = CONST 
    0x68: v68 = EQ v63(0x23b3c771), v35
    0x14834: v14834(0x23834) = CONST 
    0x14854: JUMPI v14834(0x23834), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x24234]
    =================================
    0x6e: v6e(0x26fd8422) = CONST 
    0x73: v73 = EQ v6e(0x26fd8422), v35
    0x15234: v15234(0x24234) = CONST 
    0x15254: JUMPI v15234(0x24234), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x24c34]
    =================================
    0x79: v79(0x2e9392bb) = CONST 
    0x7e: v7e = EQ v79(0x2e9392bb), v35
    0x15c34: v15c34(0x24c34) = CONST 
    0x15c54: JUMPI v15c34(0x24c34), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x25634]
    =================================
    0x84: v84(0x3955f0fe) = CONST 
    0x89: v89 = EQ v84(0x3955f0fe), v35
    0x16634: v16634(0x25634) = CONST 
    0x16654: JUMPI v16634(0x25634), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x26034]
    =================================
    0x8f: v8f(0x3b653755) = CONST 
    0x94: v94 = EQ v8f(0x3b653755), v35
    0x17034: v17034(0x26034) = CONST 
    0x17054: JUMPI v17034(0x26034), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x26a34]
    =================================
    0x9a: v9a(0x3bc0461a) = CONST 
    0x9f: v9f = EQ v9a(0x3bc0461a), v35
    0x17a34: v17a34(0x26a34) = CONST 
    0x17a54: JUMPI v17a34(0x26a34), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x27434]
    =================================
    0xa5: va5(0x3ec862a8) = CONST 
    0xaa: vaa = EQ va5(0x3ec862a8), v35
    0x18434: v18434(0x27434) = CONST 
    0x18454: JUMPI v18434(0x27434), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x27e34]
    =================================
    0xb0: vb0(0x43ce7422) = CONST 
    0xb5: vb5 = EQ vb0(0x43ce7422), v35
    0x18e34: v18e34(0x27e34) = CONST 
    0x18e54: JUMPI v18e34(0x27e34), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x28834]
    =================================
    0xbb: vbb(0x467ece79) = CONST 
    0xc0: vc0 = EQ vbb(0x467ece79), v35
    0x19834: v19834(0x28834) = CONST 
    0x19854: JUMPI v19834(0x28834), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x29234]
    =================================
    0xc6: vc6(0x4f74acfe) = CONST 
    0xcb: vcb = EQ vc6(0x4f74acfe), v35
    0x1a234: v1a234(0x29234) = CONST 
    0x1a254: JUMPI v1a234(0x29234), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x29c34]
    =================================
    0xd1: vd1(0x72670361) = CONST 
    0xd6: vd6 = EQ vd1(0x72670361), v35
    0x1ac34: v1ac34(0x29c34) = CONST 
    0x1ac54: JUMPI v1ac34(0x29c34), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2a634]
    =================================
    0xdc: vdc(0x732e77d0) = CONST 
    0xe1: ve1 = EQ vdc(0x732e77d0), v35
    0x1b634: v1b634(0x2a634) = CONST 
    0x1b654: JUMPI v1b634(0x2a634), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2b034]
    =================================
    0xe7: ve7(0x7e2cb974) = CONST 
    0xec: vec = EQ ve7(0x7e2cb974), v35
    0x1c034: v1c034(0x2b034) = CONST 
    0x1c054: JUMPI v1c034(0x2b034), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2ba34]
    =================================
    0xf2: vf2(0x7e56fde5) = CONST 
    0xf7: vf7 = EQ vf2(0x7e56fde5), v35
    0x1ca34: v1ca34(0x2ba34) = CONST 
    0x1ca54: JUMPI v1ca34(0x2ba34), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2c434]
    =================================
    0xfd: vfd(0x8e316327) = CONST 
    0x102: v102 = EQ vfd(0x8e316327), v35
    0x1d434: v1d434(0x2c434) = CONST 
    0x1d454: JUMPI v1d434(0x2c434), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2ce34]
    =================================
    0x108: v108(0x9ca423b3) = CONST 
    0x10d: v10d = EQ v108(0x9ca423b3), v35
    0x1de34: v1de34(0x2ce34) = CONST 
    0x1de54: JUMPI v1de34(0x2ce34), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x2d834]
    =================================
    0x113: v113(0xc2127e03) = CONST 
    0x118: v118 = EQ v113(0xc2127e03), v35
    0x1e834: v1e834(0x2d834) = CONST 
    0x1e854: JUMPI v1e834(0x2d834), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x2e234]
    =================================
    0x11e: v11e(0xd7c8843b) = CONST 
    0x123: v123 = EQ v11e(0xd7c8843b), v35
    0x1f234: v1f234(0x2e234) = CONST 
    0x1f254: JUMPI v1f234(0x2e234), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x20634, 0x2ec34]
    =================================
    0x129: v129(0xfb05594f) = CONST 
    0x12e: v12e = EQ v129(0xfb05594f), v35
    0x1fc34: v1fc34(0x2ec34) = CONST 
    0x1fc54: JUMPI v1fc34(0x2ec34), v12e

    Begin block 0x20634
    prev=[0x0, 0x128], succ=[]
    =================================
    0x20654: v20654(0x133) = CONST 
    0x20674: CALLPRIVATE v20654(0x133)

    Begin block 0x2ec34
    prev=[0x128], succ=[]
    =================================
    0x2ec54: v2ec54(0x672) = CONST 
    0x2ec74: CALLPRIVATE v2ec54(0x672)

    Begin block 0x2e234
    prev=[0x11d], succ=[]
    =================================
    0x2e254: v2e254(0x61b) = CONST 
    0x2e274: CALLPRIVATE v2e254(0x61b)

    Begin block 0x2d834
    prev=[0x112], succ=[]
    =================================
    0x2d854: v2d854(0x5f0) = CONST 
    0x2d874: CALLPRIVATE v2d854(0x5f0)

    Begin block 0x2ce34
    prev=[0x107], succ=[]
    =================================
    0x2ce54: v2ce54(0x56d) = CONST 
    0x2ce74: CALLPRIVATE v2ce54(0x56d)

    Begin block 0x2c434
    prev=[0xfc], succ=[]
    =================================
    0x2c454: v2c454(0x52c) = CONST 
    0x2c474: CALLPRIVATE v2c454(0x52c)

    Begin block 0x2ba34
    prev=[0xf1], succ=[]
    =================================
    0x2ba54: v2ba54(0x4eb) = CONST 
    0x2ba74: CALLPRIVATE v2ba54(0x4eb)

    Begin block 0x2b034
    prev=[0xe6], succ=[]
    =================================
    0x2b054: v2b054(0x494) = CONST 
    0x2b074: CALLPRIVATE v2b054(0x494)

    Begin block 0x2a634
    prev=[0xdb], succ=[]
    =================================
    0x2a654: v2a654(0x469) = CONST 
    0x2a674: CALLPRIVATE v2a654(0x469)

    Begin block 0x29c34
    prev=[0xd0], succ=[]
    =================================
    0x29c54: v29c54(0x412) = CONST 
    0x29c74: CALLPRIVATE v29c54(0x412)

    Begin block 0x29234
    prev=[0xc5], succ=[]
    =================================
    0x29254: v29254(0x408) = CONST 
    0x29274: CALLPRIVATE v29254(0x408)

    Begin block 0x28834
    prev=[0xba], succ=[]
    =================================
    0x28854: v28854(0x3b1) = CONST 
    0x28874: CALLPRIVATE v28854(0x3b1)

    Begin block 0x27e34
    prev=[0xaf], succ=[]
    =================================
    0x27e54: v27e54(0x386) = CONST 
    0x27e74: CALLPRIVATE v27e54(0x386)

    Begin block 0x27434
    prev=[0xa4], succ=[]
    =================================
    0x27454: v27454(0x343) = CONST 
    0x27474: CALLPRIVATE v27454(0x343)

    Begin block 0x26a34
    prev=[0x99], succ=[]
    =================================
    0x26a54: v26a54(0x302) = CONST 
    0x26a74: CALLPRIVATE v26a54(0x302)

    Begin block 0x26034
    prev=[0x8e], succ=[]
    =================================
    0x26054: v26054(0x2e2) = CONST 
    0x26074: CALLPRIVATE v26054(0x2e2)

    Begin block 0x25634
    prev=[0x83], succ=[]
    =================================
    0x25654: v25654(0x2cb) = CONST 
    0x25674: CALLPRIVATE v25654(0x2cb)

    Begin block 0x24c34
    prev=[0x78], succ=[]
    =================================
    0x24c54: v24c54(0x2a0) = CONST 
    0x24c74: CALLPRIVATE v24c54(0x2a0)

    Begin block 0x24234
    prev=[0x6d], succ=[]
    =================================
    0x24254: v24254(0x255) = CONST 
    0x24274: CALLPRIVATE v24254(0x255)

    Begin block 0x23834
    prev=[0x62], succ=[]
    =================================
    0x23854: v23854(0x23e) = CONST 
    0x23874: CALLPRIVATE v23854(0x23e)

    Begin block 0x22e34
    prev=[0x57], succ=[]
    =================================
    0x22e54: v22e54(0x1e9) = CONST 
    0x22e74: CALLPRIVATE v22e54(0x1e9)

    Begin block 0x22434
    prev=[0x4c], succ=[]
    =================================
    0x22454: v22454(0x1ba) = CONST 
    0x22474: CALLPRIVATE v22454(0x1ba)

    Begin block 0x21a34
    prev=[0x41], succ=[]
    =================================
    0x21a54: v21a54(0x18f) = CONST 
    0x21a74: CALLPRIVATE v21a54(0x18f)

    Begin block 0x21034
    prev=[0xd], succ=[]
    =================================
    0x21054: v21054(0x138) = CONST 
    0x21074: CALLPRIVATE v21054(0x138)

}

function 0x1135(v1135arg0, v1135arg1) private {
    Begin block 0x1135
    prev=[], succ=[0x1158]
    =================================
    0x1136: v1136(0x0) = CONST 
    0x1138: v1138(0x1158) = CONST 
    0x113c: v113c = ADDRESS 
    0x113d: v113d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1152: v1152 = AND v113d(0xffffffffffffffffffffffffffffffffffffffff), v113c
    0x1153: v1153 = BALANCE v1152
    0x1154: v1154(0x83d) = CONST 
    0x1157: v1157_0 = CALLPRIVATE v1154(0x83d), v1153, v1135arg0, v1138(0x1158)

    Begin block 0x1158
    prev=[0x1135], succ=[]
    =================================
    0x115e: RETURNPRIVATE v1135arg1, v1157_0

}

function 0x115f(v115farg0, v115farg1) private {
    Begin block 0x115f
    prev=[], succ=[0x1185]
    =================================
    0x1160: v1160(0x0) = CONST 
    0x1162: v1162(0x1185) = CONST 
    0x1166: v1166(0x9) = CONST 
    0x1168: v1168 = SLOAD v1166(0x9)
    0x1169: v1169 = ADDRESS 
    0x116a: v116a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117f: v117f = AND v116a(0xffffffffffffffffffffffffffffffffffffffff), v1169
    0x1180: v1180 = BALANCE v117f
    0x1181: v1181(0x6f5) = CONST 
    0x1184: v1184_0 = CALLPRIVATE v1181(0x6f5), v1180, v1168, v115farg0, v1162(0x1185)

    Begin block 0x1185
    prev=[0x115f], succ=[]
    =================================
    0x118b: RETURNPRIVATE v115farg1, v1184_0

}

function 0x1206(v1206arg0, v1206arg1) private {
    Begin block 0x1206
    prev=[], succ=[0x1258]
    =================================
    0x1207: v1207(0x0) = CONST 
    0x120a: v120a(0x125d) = CONST 
    0x120d: v120d(0x0) = CONST 
    0x120f: v120f = SLOAD v120d(0x0)
    0x1210: v1210(0x1258) = CONST 
    0x1213: v1213 = TIMESTAMP 
    0x1214: v1214(0x7) = CONST 
    0x1216: v1216(0x0) = CONST 
    0x1219: v1219(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122e: v122e = AND v1219(0xffffffffffffffffffffffffffffffffffffffff), v1206arg0
    0x122f: v122f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1244: v1244 = AND v122f(0xffffffffffffffffffffffffffffffffffffffff), v122e
    0x1246: MSTORE v1216(0x0), v1244
    0x1247: v1247(0x20) = CONST 
    0x1249: v1249(0x20) = ADD v1247(0x20), v1216(0x0)
    0x124c: MSTORE v1249(0x20), v1214(0x7)
    0x124d: v124d(0x20) = CONST 
    0x124f: v124f(0x40) = ADD v124d(0x20), v1249(0x20)
    0x1250: v1250(0x0) = CONST 
    0x1252: v1252 = SHA3 v1250(0x0), v124f(0x40)
    0x1253: v1253 = SLOAD v1252
    0x1254: v1254(0x132a) = CONST 
    0x1257: v1257_0 = CALLPRIVATE v1254(0x132a), v1253, v1213, v1210(0x1258)

    Begin block 0x1258
    prev=[0x1206], succ=[0x125d]
    =================================
    0x1259: v1259(0x1343) = CONST 
    0x125c: v125c_0 = CALLPRIVATE v1259(0x1343), v1257_0, v120f, v120a(0x125d)

    Begin block 0x125d
    prev=[0x1258], succ=[0x12a8]
    =================================
    0x1260: v1260(0x12a8) = CONST 
    0x1264: v1264(0x5) = CONST 
    0x1266: v1266(0x0) = CONST 
    0x1269: v1269(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127e: v127e = AND v1269(0xffffffffffffffffffffffffffffffffffffffff), v1206arg0
    0x127f: v127f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1294: v1294 = AND v127f(0xffffffffffffffffffffffffffffffffffffffff), v127e
    0x1296: MSTORE v1266(0x0), v1294
    0x1297: v1297(0x20) = CONST 
    0x1299: v1299(0x20) = ADD v1297(0x20), v1266(0x0)
    0x129c: MSTORE v1299(0x20), v1264(0x5)
    0x129d: v129d(0x20) = CONST 
    0x129f: v129f(0x40) = ADD v129d(0x20), v1299(0x20)
    0x12a0: v12a0(0x0) = CONST 
    0x12a2: v12a2 = SHA3 v12a0(0x0), v129f(0x40)
    0x12a3: v12a3 = SLOAD v12a2
    0x12a4: v12a4(0x12b6) = CONST 
    0x12a7: v12a7_0 = CALLPRIVATE v12a4(0x12b6), v12a3, v125c_0, v1260(0x12a8)

    Begin block 0x12a8
    prev=[0x125d], succ=[]
    =================================
    0x12af: RETURNPRIVATE v1206arg1, v12a7_0

}

function 0x12b6(v12b6arg0, v12b6arg1, v12b6arg2) private {
    Begin block 0x12b6
    prev=[], succ=[0x12c3, 0x12cb]
    =================================
    0x12b7: v12b7(0x0) = CONST 
    0x12ba: v12ba(0x0) = CONST 
    0x12bd: v12bd = EQ v12b6arg1, v12ba(0x0)
    0x12be: v12be = ISZERO v12bd
    0x12bf: v12bf(0x12cb) = CONST 
    0x12c2: JUMPI v12bf(0x12cb), v12be

    Begin block 0x12c3
    prev=[0x12b6], succ=[0x8a90]
    =================================
    0x12c3: v12c3(0x0) = CONST 
    0x12c7: v12c7(0x8a90) = CONST 
    0x12ca: JUMP v12c7(0x8a90)

    Begin block 0x8a90
    prev=[0x12c3], succ=[]
    =================================
    0x8a96: RETURNPRIVATE v12b6arg2, v12c3(0x0)

    Begin block 0x12cb
    prev=[0x12b6], succ=[0x12db, 0x12dc]
    =================================
    0x12ce: v12ce = MUL v12b6arg1, v12b6arg0
    0x12d5: v12d5 = ISZERO v12b6arg1
    0x12d6: v12d6 = ISZERO v12d5
    0x12d7: v12d7(0x12dc) = CONST 
    0x12da: JUMPI v12d7(0x12dc), v12d6

    Begin block 0x12db
    prev=[0x12cb], succ=[]
    =================================
    0x12db: THROW 

    Begin block 0x12dc
    prev=[0x12cb], succ=[0x12e5, 0x12e6]
    =================================
    0x12dd: v12dd = DIV v12ce, v12b6arg1
    0x12de: v12de = EQ v12dd, v12b6arg0
    0x12df: v12df = ISZERO v12de
    0x12e0: v12e0 = ISZERO v12df
    0x12e1: v12e1(0x12e6) = CONST 
    0x12e4: JUMPI v12e1(0x12e6), v12e0

    Begin block 0x12e5
    prev=[0x12dc], succ=[]
    =================================
    0x12e5: THROW 

    Begin block 0x12e6
    prev=[0x12dc], succ=[0x8b04]
    =================================
    0x3b18: v3b18(0x8b04) = CONST 
    0x3b38: JUMP v3b18(0x8b04)

    Begin block 0x8b04
    prev=[0x12e6], succ=[]
    =================================
    0x8b0a: RETURNPRIVATE v12b6arg2, v12ce

}

function 0x12f1(v12f1arg0, v12f1arg1, v12f1arg2) private {
    Begin block 0x12f1
    prev=[], succ=[0x1304, 0x1305]
    =================================
    0x12f2: v12f2(0x0) = CONST 
    0x12f7: v12f7 = ADD v12f1arg1, v12f1arg0
    0x12fc: v12fc = LT v12f7, v12f1arg1
    0x12fd: v12fd = ISZERO v12fc
    0x12fe: v12fe = ISZERO v12fd
    0x12ff: v12ff = ISZERO v12fe
    0x1300: v1300(0x1305) = CONST 
    0x1303: JUMPI v1300(0x1305), v12ff

    Begin block 0x1304
    prev=[0x12f1], succ=[]
    =================================
    0x1304: THROW 

    Begin block 0x1305
    prev=[0x12f1], succ=[]
    =================================
    0x130e: RETURNPRIVATE v12f1arg2, v12f7

}

function 0x130f(v130farg0, v130farg1, v130farg2) private {
    Begin block 0x130f
    prev=[], succ=[0x131c, 0x131d]
    =================================
    0x1310: v1310(0x0) = CONST 
    0x1316: v1316 = ISZERO v130farg0
    0x1317: v1317 = ISZERO v1316
    0x1318: v1318(0x131d) = CONST 
    0x131b: JUMPI v1318(0x131d), v1317

    Begin block 0x131c
    prev=[0x130f], succ=[]
    =================================
    0x131c: THROW 

    Begin block 0x131d
    prev=[0x130f], succ=[]
    =================================
    0x131e: v131e = DIV v130farg1, v130farg0
    0x1329: RETURNPRIVATE v130farg2, v131e

}

function 0x132a(v132aarg0, v132aarg1, v132aarg2) private {
    Begin block 0x132a
    prev=[], succ=[0x1337, 0x1338]
    =================================
    0x132b: v132b(0x0) = CONST 
    0x132f: v132f = GT v132aarg0, v132aarg1
    0x1330: v1330 = ISZERO v132f
    0x1331: v1331 = ISZERO v1330
    0x1332: v1332 = ISZERO v1331
    0x1333: v1333(0x1338) = CONST 
    0x1336: JUMPI v1333(0x1338), v1332

    Begin block 0x1337
    prev=[0x132a], succ=[]
    =================================
    0x1337: THROW 

    Begin block 0x1338
    prev=[0x132a], succ=[]
    =================================
    0x133b: v133b = SUB v132aarg1, v132aarg0
    0x1342: RETURNPRIVATE v132aarg2, v133b

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

}

function 0x1343(v1343arg0, v1343arg1, v1343arg2) private {
    Begin block 0x1343
    prev=[], succ=[0x134d, 0x1352]
    =================================
    0x1344: v1344(0x0) = CONST 
    0x1348: v1348 = LT v1343arg1, v1343arg0
    0x1349: v1349(0x1352) = CONST 
    0x134c: JUMPI v1349(0x1352), v1348

    Begin block 0x134d
    prev=[0x1343], succ=[0x8ab6]
    =================================
    0x134e: v134e(0x8ab6) = CONST 
    0x1351: JUMP v134e(0x8ab6)

    Begin block 0x8ab6
    prev=[0x134d], succ=[]
    =================================
    0x8abd: RETURNPRIVATE v1343arg2, v1343arg0

    Begin block 0x1352
    prev=[0x1343], succ=[0x8add]
    =================================
    0x4518: v4518(0x8add) = CONST 
    0x4538: JUMP v4518(0x8add)

    Begin block 0x8add
    prev=[0x1352], succ=[]
    =================================
    0x8ae4: RETURNPRIVATE v1343arg2, v1343arg1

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
    prev=[], succ=[0xa8a]
    =================================
    0x2e3: v2e3(0x300) = CONST 
    0x2e6: v2e6(0x4) = CONST 
    0x2e9: v2e9 = CALLDATASIZE 
    0x2ea: v2ea = SUB v2e9, v2e6(0x4)
    0x2ec: v2ec = ADD v2e6(0x4), v2ea
    0x2f0: v2f0 = CALLDATALOAD v2e6(0x4)
    0x2f2: v2f2(0x20) = CONST 
    0x2f4: v2f4(0x24) = ADD v2f2(0x20), v2e6(0x4)
    0x2fc: v2fc(0xa8a) = CONST 
    0x2ff: JUMP v2fc(0xa8a)

    Begin block 0xa8a
    prev=[0x2e2], succ=[0xa97, 0xa9b]
    =================================
    0xa8b: va8b(0x0) = CONST 
    0xa8d: va8d(0x9) = CONST 
    0xa8f: va8f = SLOAD va8d(0x9)
    0xa90: va90 = EQ va8f, va8b(0x0)
    0xa91: va91 = ISZERO va90
    0xa92: va92 = ISZERO va91
    0xa93: va93(0xa9b) = CONST 
    0xa96: JUMPI va93(0xa9b), va92

    Begin block 0xa97
    prev=[0xa8a], succ=[]
    =================================
    0xa97: va97(0x0) = CONST 
    0xa9a: REVERT va97(0x0), va97(0x0)

    Begin block 0xa9b
    prev=[0xa8a], succ=[0x300]
    =================================
    0xa9c: va9c(0x1) = CONST 
    0xa9e: va9e(0x4) = CONST 
    0xaa0: vaa0(0x0) = CONST 
    0xaa2: vaa2(0x100) = CONST 
    0xaa5: vaa5(0x1) = EXP vaa2(0x100), vaa0(0x0)
    0xaa7: vaa7 = SLOAD va9e(0x4)
    0xaa9: vaa9(0xff) = CONST 
    0xaab: vaab(0xff) = MUL vaa9(0xff), vaa5(0x1)
    0xaac: vaac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaab(0xff)
    0xaad: vaad = AND vaac(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaa7
    0xab0: vab0(0x0) = ISZERO va9c(0x1)
    0xab1: vab1(0x1) = ISZERO vab0(0x0)
    0xab2: vab2(0x1) = MUL vab1(0x1), vaa5(0x1)
    0xab3: vab3 = OR vab2(0x1), vaad
    0xab5: SSTORE va9e(0x4), vab3
    0xab8: vab8(0x9) = CONST 
    0xabc: SSTORE vab8(0x9), v2f0
    0xabf: JUMP v2e3(0x300)

    Begin block 0x300
    prev=[0xa9b], succ=[]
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
    0x329: v329(0xac0) = CONST 
    0x32c: v32c_0 = CALLPRIVATE v329(0xac0), v31d, v310(0x32d)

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
    prev=[0x343], succ=[0xade]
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
    0x380: v380(0xade) = CONST 
    0x383: JUMP v380(0xade)

    Begin block 0xade
    prev=[0x34f], succ=[0xaf8, 0xafc]
    =================================
    0xadf: vadf(0x0) = CONST 
    0xae2: vae2(0x4) = CONST 
    0xae4: vae4(0x0) = CONST 
    0xae7: vae7 = SLOAD vae2(0x4)
    0xae9: vae9(0x100) = CONST 
    0xaec: vaec(0x1) = EXP vae9(0x100), vae4(0x0)
    0xaee: vaee = DIV vae7, vaec(0x1)
    0xaef: vaef(0xff) = CONST 
    0xaf1: vaf1 = AND vaef(0xff), vaee
    0xaf2: vaf2 = ISZERO vaf1
    0xaf3: vaf3 = ISZERO vaf2
    0xaf4: vaf4(0xafc) = CONST 
    0xaf7: JUMPI vaf4(0xafc), vaf3

    Begin block 0xaf8
    prev=[0xade], succ=[]
    =================================
    0xaf8: vaf8(0x0) = CONST 
    0xafb: REVERT vaf8(0x0), vaf8(0x0)

    Begin block 0xafc
    prev=[0xade], succ=[0xb7c, 0xc0c]
    =================================
    0xafd: vafd(0x0) = CONST 
    0xaff: vaff(0x8) = CONST 
    0xb01: vb01(0x0) = CONST 
    0xb03: vb03 = CALLER 
    0xb04: vb04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb19: vb19 = AND vb04(0xffffffffffffffffffffffffffffffffffffffff), vb03
    0xb1a: vb1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2f: vb2f = AND vb1a(0xffffffffffffffffffffffffffffffffffffffff), vb19
    0xb31: MSTORE vb01(0x0), vb2f
    0xb32: vb32(0x20) = CONST 
    0xb34: vb34(0x20) = ADD vb32(0x20), vb01(0x0)
    0xb37: MSTORE vb34(0x20), vaff(0x8)
    0xb38: vb38(0x20) = CONST 
    0xb3a: vb3a(0x40) = ADD vb38(0x20), vb34(0x20)
    0xb3b: vb3b(0x0) = CONST 
    0xb3d: vb3d = SHA3 vb3b(0x0), vb3a(0x40)
    0xb3e: vb3e(0x0) = CONST 
    0xb41: vb41 = SLOAD vb3d
    0xb43: vb43(0x100) = CONST 
    0xb46: vb46(0x1) = EXP vb43(0x100), vb3e(0x0)
    0xb48: vb48 = DIV vb41, vb46(0x1)
    0xb49: vb49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5e: vb5e = AND vb49(0xffffffffffffffffffffffffffffffffffffffff), vb48
    0xb5f: vb5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb74: vb74 = AND vb5f(0xffffffffffffffffffffffffffffffffffffffff), vb5e
    0xb75: vb75 = EQ vb74, vafd(0x0)
    0xb77: vb77 = ISZERO vb75
    0xb78: vb78(0xc0c) = CONST 
    0xb7b: JUMPI vb78(0xc0c), vb77

    Begin block 0xb7c
    prev=[0xafc], succ=[0xc0c]
    =================================
    0xb7d: vb7d = CALLER 
    0xb7e: vb7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb93: vb93 = AND vb7e(0xffffffffffffffffffffffffffffffffffffffff), vb7d
    0xb94: vb94(0x8) = CONST 
    0xb96: vb96(0x0) = CONST 
    0xb98: vb98 = CALLER 
    0xb99: vb99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbae: vbae = AND vb99(0xffffffffffffffffffffffffffffffffffffffff), vb98
    0xbaf: vbaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc4: vbc4 = AND vbaf(0xffffffffffffffffffffffffffffffffffffffff), vbae
    0xbc6: MSTORE vb96(0x0), vbc4
    0xbc7: vbc7(0x20) = CONST 
    0xbc9: vbc9(0x20) = ADD vbc7(0x20), vb96(0x0)
    0xbcc: MSTORE vbc9(0x20), vb94(0x8)
    0xbcd: vbcd(0x20) = CONST 
    0xbcf: vbcf(0x40) = ADD vbcd(0x20), vbc9(0x20)
    0xbd0: vbd0(0x0) = CONST 
    0xbd2: vbd2 = SHA3 vbd0(0x0), vbcf(0x40)
    0xbd3: vbd3(0x0) = CONST 
    0xbd6: vbd6 = SLOAD vbd2
    0xbd8: vbd8(0x100) = CONST 
    0xbdb: vbdb(0x1) = EXP vbd8(0x100), vbd3(0x0)
    0xbdd: vbdd = DIV vbd6, vbdb(0x1)
    0xbde: vbde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf3: vbf3 = AND vbde(0xffffffffffffffffffffffffffffffffffffffff), vbdd
    0xbf4: vbf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc09: vc09 = AND vbf4(0xffffffffffffffffffffffffffffffffffffffff), vbf3
    0xc0a: vc0a = EQ vc09, vb93
    0xc0b: vc0b = ISZERO vc0a
    0x2718: v2718(0xc0c) = CONST 
    0x2738: JUMP v2718(0xc0c)

    Begin block 0xc0c
    prev=[0xafc, 0xb7c], succ=[0xc12, 0xc90]
    =================================
    0xc0c_0x0: vc0c_0 = PHI vb75, vc0b
    0xc0d: vc0d = ISZERO vc0c_0
    0xc0e: vc0e(0xc90) = CONST 
    0xc11: JUMPI vc0e(0xc90), vc0d

    Begin block 0xc12
    prev=[0xc0c], succ=[0xc90]
    =================================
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
    0xc54: vc54(0x100) = CONST 
    0xc57: vc57(0x1) = EXP vc54(0x100), vc52(0x0)
    0xc59: vc59 = SLOAD vc51
    0xc5b: vc5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc70: vc70(0xffffffffffffffffffffffffffffffffffffffff) = MUL vc5b(0xffffffffffffffffffffffffffffffffffffffff), vc57(0x1)
    0xc71: vc71(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc70(0xffffffffffffffffffffffffffffffffffffffff)
    0xc72: vc72 = AND vc71(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc59
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8a: vc8a = AND vc75(0xffffffffffffffffffffffffffffffffffffffff), v374
    0xc8b: vc8b = MUL vc8a, vc57(0x1)
    0xc8c: vc8c = OR vc8b, vc72
    0xc8e: SSTORE vc51, vc8c
    0x3118: v3118(0xc90) = CONST 
    0x3138: JUMP v3118(0xc90)

    Begin block 0xc90
    prev=[0xc0c, 0xc12], succ=[0xc98]
    =================================
    0xc91: vc91(0xc98) = CONST 
    0xc94: vc94(0xf32) = CONST 
    0xc97: vc97_0 = CALLPRIVATE vc94(0xf32), vc91(0xc98)

    Begin block 0xc98
    prev=[0xc90], succ=[0xca6]
    =================================
    0xc9b: vc9b(0xca6) = CONST 
    0xc9f: vc9f(0x0) = CONST 
    0xca1: vca1 = SLOAD vc9f(0x0)
    0xca2: vca2(0x130f) = CONST 
    0xca5: vca5_0 = CALLPRIVATE vca2(0x130f), vca1, vc97_0, vc9b(0xca6)

    Begin block 0xca6
    prev=[0xc98], succ=[0xcf1]
    =================================
    0xca9: vca9(0xcf1) = CONST 
    0xcac: vcac(0x5) = CONST 
    0xcae: vcae(0x0) = CONST 
    0xcb0: vcb0 = CALLER 
    0xcb1: vcb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc6: vcc6 = AND vcb1(0xffffffffffffffffffffffffffffffffffffffff), vcb0
    0xcc7: vcc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcdc: vcdc = AND vcc7(0xffffffffffffffffffffffffffffffffffffffff), vcc6
    0xcde: MSTORE vcae(0x0), vcdc
    0xcdf: vcdf(0x20) = CONST 
    0xce1: vce1(0x20) = ADD vcdf(0x20), vcae(0x0)
    0xce4: MSTORE vce1(0x20), vcac(0x5)
    0xce5: vce5(0x20) = CONST 
    0xce7: vce7(0x40) = ADD vce5(0x20), vce1(0x20)
    0xce8: vce8(0x0) = CONST 
    0xcea: vcea = SHA3 vce8(0x0), vce7(0x40)
    0xceb: vceb = SLOAD vcea
    0xced: vced(0x12f1) = CONST 
    0xcf0: vcf0_0 = CALLPRIVATE vced(0x12f1), vca5_0, vceb, vca9(0xcf1)

    Begin block 0xcf1
    prev=[0xca6], succ=[0xe6a]
    =================================
    0xcf2: vcf2(0x5) = CONST 
    0xcf4: vcf4(0x0) = CONST 
    0xcf6: vcf6 = CALLER 
    0xcf7: vcf7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0c: vd0c = AND vcf7(0xffffffffffffffffffffffffffffffffffffffff), vcf6
    0xd0d: vd0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd22: vd22 = AND vd0d(0xffffffffffffffffffffffffffffffffffffffff), vd0c
    0xd24: MSTORE vcf4(0x0), vd22
    0xd25: vd25(0x20) = CONST 
    0xd27: vd27(0x20) = ADD vd25(0x20), vcf4(0x0)
    0xd2a: MSTORE vd27(0x20), vcf2(0x5)
    0xd2b: vd2b(0x20) = CONST 
    0xd2d: vd2d(0x40) = ADD vd2b(0x20), vd27(0x20)
    0xd2e: vd2e(0x0) = CONST 
    0xd30: vd30 = SHA3 vd2e(0x0), vd2d(0x40)
    0xd33: SSTORE vd30, vcf0_0
    0xd35: vd35(0x0) = CONST 
    0xd37: vd37(0x6) = CONST 
    0xd39: vd39(0x0) = CONST 
    0xd3b: vd3b = CALLER 
    0xd3c: vd3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd51: vd51 = AND vd3c(0xffffffffffffffffffffffffffffffffffffffff), vd3b
    0xd52: vd52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd67: vd67 = AND vd52(0xffffffffffffffffffffffffffffffffffffffff), vd51
    0xd69: MSTORE vd39(0x0), vd67
    0xd6a: vd6a(0x20) = CONST 
    0xd6c: vd6c(0x20) = ADD vd6a(0x20), vd39(0x0)
    0xd6f: MSTORE vd6c(0x20), vd37(0x6)
    0xd70: vd70(0x20) = CONST 
    0xd72: vd72(0x40) = ADD vd70(0x20), vd6c(0x20)
    0xd73: vd73(0x0) = CONST 
    0xd75: vd75 = SHA3 vd73(0x0), vd72(0x40)
    0xd78: SSTORE vd75, vd35(0x0)
    0xd7a: vd7a = TIMESTAMP 
    0xd7b: vd7b(0x7) = CONST 
    0xd7d: vd7d(0x0) = CONST 
    0xd7f: vd7f = CALLER 
    0xd80: vd80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd95: vd95 = AND vd80(0xffffffffffffffffffffffffffffffffffffffff), vd7f
    0xd96: vd96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdab: vdab = AND vd96(0xffffffffffffffffffffffffffffffffffffffff), vd95
    0xdad: MSTORE vd7d(0x0), vdab
    0xdae: vdae(0x20) = CONST 
    0xdb0: vdb0(0x20) = ADD vdae(0x20), vd7d(0x0)
    0xdb3: MSTORE vdb0(0x20), vd7b(0x7)
    0xdb4: vdb4(0x20) = CONST 
    0xdb6: vdb6(0x40) = ADD vdb4(0x20), vdb0(0x20)
    0xdb7: vdb7(0x0) = CONST 
    0xdb9: vdb9 = SHA3 vdb7(0x0), vdb6(0x40)
    0xdbc: SSTORE vdb9, vd7a
    0xdbe: vdbe(0xe6f) = CONST 
    0xdc1: vdc1(0x6) = CONST 
    0xdc3: vdc3(0x0) = CONST 
    0xdc5: vdc5(0x8) = CONST 
    0xdc7: vdc7(0x0) = CONST 
    0xdc9: vdc9 = CALLER 
    0xdca: vdca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddf: vddf = AND vdca(0xffffffffffffffffffffffffffffffffffffffff), vdc9
    0xde0: vde0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf5: vdf5 = AND vde0(0xffffffffffffffffffffffffffffffffffffffff), vddf
    0xdf7: MSTORE vdc7(0x0), vdf5
    0xdf8: vdf8(0x20) = CONST 
    0xdfa: vdfa(0x20) = ADD vdf8(0x20), vdc7(0x0)
    0xdfd: MSTORE vdfa(0x20), vdc5(0x8)
    0xdfe: vdfe(0x20) = CONST 
    0xe00: ve00(0x40) = ADD vdfe(0x20), vdfa(0x20)
    0xe01: ve01(0x0) = CONST 
    0xe03: ve03 = SHA3 ve01(0x0), ve00(0x40)
    0xe04: ve04(0x0) = CONST 
    0xe07: ve07 = SLOAD ve03
    0xe09: ve09(0x100) = CONST 
    0xe0c: ve0c(0x1) = EXP ve09(0x100), ve04(0x0)
    0xe0e: ve0e = DIV ve07, ve0c(0x1)
    0xe0f: ve0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe24: ve24 = AND ve0f(0xffffffffffffffffffffffffffffffffffffffff), ve0e
    0xe25: ve25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3a: ve3a = AND ve25(0xffffffffffffffffffffffffffffffffffffffff), ve24
    0xe3b: ve3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe50: ve50 = AND ve3b(0xffffffffffffffffffffffffffffffffffffffff), ve3a
    0xe52: MSTORE vdc3(0x0), ve50
    0xe53: ve53(0x20) = CONST 
    0xe55: ve55(0x20) = ADD ve53(0x20), vdc3(0x0)
    0xe58: MSTORE ve55(0x20), vdc1(0x6)
    0xe59: ve59(0x20) = CONST 
    0xe5b: ve5b(0x40) = ADD ve59(0x20), ve55(0x20)
    0xe5c: ve5c(0x0) = CONST 
    0xe5e: ve5e = SHA3 ve5c(0x0), ve5b(0x40)
    0xe5f: ve5f = SLOAD ve5e
    0xe60: ve60(0xe6a) = CONST 
    0xe64: ve64(0x5) = CONST 
    0xe66: ve66(0x130f) = CONST 
    0xe69: ve69_0 = CALLPRIVATE ve66(0x130f), ve64(0x5), vc97_0, ve60(0xe6a)

    Begin block 0xe6a
    prev=[0xcf1], succ=[0xe6f]
    =================================
    0xe6b: ve6b(0x12f1) = CONST 
    0xe6e: ve6e_0 = CALLPRIVATE ve6b(0x12f1), ve69_0, ve5f, vdbe(0xe6f)

    Begin block 0xe6f
    prev=[0xe6a], succ=[0xf22]
    =================================
    0xe70: ve70(0x6) = CONST 
    0xe72: ve72(0x0) = CONST 
    0xe74: ve74(0x8) = CONST 
    0xe76: ve76(0x0) = CONST 
    0xe78: ve78 = CALLER 
    0xe79: ve79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8e: ve8e = AND ve79(0xffffffffffffffffffffffffffffffffffffffff), ve78
    0xe8f: ve8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea4: vea4 = AND ve8f(0xffffffffffffffffffffffffffffffffffffffff), ve8e
    0xea6: MSTORE ve76(0x0), vea4
    0xea7: vea7(0x20) = CONST 
    0xea9: vea9(0x20) = ADD vea7(0x20), ve76(0x0)
    0xeac: MSTORE vea9(0x20), ve74(0x8)
    0xead: vead(0x20) = CONST 
    0xeaf: veaf(0x40) = ADD vead(0x20), vea9(0x20)
    0xeb0: veb0(0x0) = CONST 
    0xeb2: veb2 = SHA3 veb0(0x0), veaf(0x40)
    0xeb3: veb3(0x0) = CONST 
    0xeb6: veb6 = SLOAD veb2
    0xeb8: veb8(0x100) = CONST 
    0xebb: vebb(0x1) = EXP veb8(0x100), veb3(0x0)
    0xebd: vebd = DIV veb6, vebb(0x1)
    0xebe: vebe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed3: ved3 = AND vebe(0xffffffffffffffffffffffffffffffffffffffff), vebd
    0xed4: ved4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee9: vee9 = AND ved4(0xffffffffffffffffffffffffffffffffffffffff), ved3
    0xeea: veea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeff: veff = AND veea(0xffffffffffffffffffffffffffffffffffffffff), vee9
    0xf01: MSTORE ve72(0x0), veff
    0xf02: vf02(0x20) = CONST 
    0xf04: vf04(0x20) = ADD vf02(0x20), ve72(0x0)
    0xf07: MSTORE vf04(0x20), ve70(0x6)
    0xf08: vf08(0x20) = CONST 
    0xf0a: vf0a(0x40) = ADD vf08(0x20), vf04(0x20)
    0xf0b: vf0b(0x0) = CONST 
    0xf0d: vf0d = SHA3 vf0b(0x0), vf0a(0x40)
    0xf10: SSTORE vf0d, ve6e_0
    0xf12: vf12(0xf27) = CONST 
    0xf15: vf15(0x9) = CONST 
    0xf17: vf17 = SLOAD vf15(0x9)
    0xf18: vf18(0xf22) = CONST 
    0xf1c: vf1c(0xa) = CONST 
    0xf1e: vf1e(0x130f) = CONST 
    0xf21: vf21_0 = CALLPRIVATE vf1e(0x130f), vf1c(0xa), vc97_0, vf18(0xf22)

    Begin block 0xf22
    prev=[0xe6f], succ=[0xf27]
    =================================
    0xf23: vf23(0x12f1) = CONST 
    0xf26: vf26_0 = CALLPRIVATE vf23(0x12f1), vf21_0, vf17, vf12(0xf27)

    Begin block 0xf27
    prev=[0xf22], succ=[0x384]
    =================================
    0xf28: vf28(0x9) = CONST 
    0xf2c: SSTORE vf28(0x9), vf26_0
    0xf31: JUMP v351(0x384)

    Begin block 0x384
    prev=[0xf27], succ=[]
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
    0x397: v397(0xf32) = CONST 
    0x39a: v39a_0 = CALLPRIVATE v397(0xf32), v394(0x39b)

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
    prev=[0x3b1], succ=[0xf8a]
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
    0x3ee: v3ee(0xf8a) = CONST 
    0x3f1: JUMP v3ee(0xf8a)

    Begin block 0xf8a
    prev=[0x3bd], succ=[0x3f2]
    =================================
    0xf8b: vf8b(0x7) = CONST 
    0xf8d: vf8d(0x20) = CONST 
    0xf8f: MSTORE vf8d(0x20), vf8b(0x7)
    0xf91: vf91(0x0) = CONST 
    0xf93: MSTORE vf91(0x0), v3e2
    0xf94: vf94(0x40) = CONST 
    0xf96: vf96(0x0) = CONST 
    0xf98: vf98 = SHA3 vf96(0x0), vf94(0x40)
    0xf99: vf99(0x0) = CONST 
    0xf9f: vf9f = SLOAD vf98
    0xfa1: JUMP v3bf(0x3f2)

    Begin block 0x3f2
    prev=[0xf8a], succ=[]
    =================================
    0x3f3: v3f3(0x40) = CONST 
    0x3f5: v3f5 = MLOAD v3f3(0x40)
    0x3f9: MSTORE v3f5, vf9f
    0x3fa: v3fa(0x20) = CONST 
    0x3fc: v3fc = ADD v3fa(0x20), v3f5
    0x400: v400(0x40) = CONST 
    0x402: v402 = MLOAD v400(0x40)
    0x405: v405 = SUB v3fc, v402
    0x407: RETURN v402, v405

}

function buyEggs()() public {
    Begin block 0x408
    prev=[], succ=[0xfa2]
    =================================
    0x409: v409(0x410) = CONST 
    0x40c: v40c(0xfa2) = CONST 
    0x40f: JUMP v40c(0xfa2)

    Begin block 0xfa2
    prev=[0x408], succ=[0xfbb, 0xfbf]
    =================================
    0xfa3: vfa3(0x0) = CONST 
    0xfa5: vfa5(0x4) = CONST 
    0xfa7: vfa7(0x0) = CONST 
    0xfaa: vfaa = SLOAD vfa5(0x4)
    0xfac: vfac(0x100) = CONST 
    0xfaf: vfaf(0x1) = EXP vfac(0x100), vfa7(0x0)
    0xfb1: vfb1 = DIV vfaa, vfaf(0x1)
    0xfb2: vfb2(0xff) = CONST 
    0xfb4: vfb4 = AND vfb2(0xff), vfb1
    0xfb5: vfb5 = ISZERO vfb4
    0xfb6: vfb6 = ISZERO vfb5
    0xfb7: vfb7(0xfbf) = CONST 
    0xfba: JUMPI vfb7(0xfbf), vfb6

    Begin block 0xfbb
    prev=[0xfa2], succ=[]
    =================================
    0xfbb: vfbb(0x0) = CONST 
    0xfbe: REVERT vfbb(0x0), vfbb(0x0)

    Begin block 0xfbf
    prev=[0xfa2], succ=[0xfe4]
    =================================
    0xfc0: vfc0(0xfe9) = CONST 
    0xfc3: vfc3 = CALLVALUE 
    0xfc4: vfc4(0xfe4) = CONST 
    0xfc7: vfc7 = ADDRESS 
    0xfc8: vfc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfdd: vfdd = AND vfc8(0xffffffffffffffffffffffffffffffffffffffff), vfc7
    0xfde: vfde = BALANCE vfdd
    0xfdf: vfdf = CALLVALUE 
    0xfe0: vfe0(0x132a) = CONST 
    0xfe3: vfe3_0 = CALLPRIVATE vfe0(0x132a), vfdf, vfde, vfc4(0xfe4)

    Begin block 0xfe4
    prev=[0xfbf], succ=[0xfe9]
    =================================
    0xfe5: vfe5(0x83d) = CONST 
    0xfe8: vfe8_0 = CALLPRIVATE vfe5(0x83d), vfe3_0, vfc3, vfc0(0xfe9)

    Begin block 0xfe9
    prev=[0xfe4], succ=[0xff8]
    =================================
    0xfec: vfec(0xffd) = CONST 
    0xff0: vff0(0xff8) = CONST 
    0xff4: vff4(0xac0) = CONST 
    0xff7: vff7_0 = CALLPRIVATE vff4(0xac0), vfe8_0, vff0(0xff8)

    Begin block 0xff8
    prev=[0xfe9], succ=[0xffd]
    =================================
    0xff9: vff9(0x132a) = CONST 
    0xffc: vffc_0 = CALLPRIVATE vff9(0x132a), vff7_0, vfe8_0, vfec(0xffd)

    Begin block 0xffd
    prev=[0xff8], succ=[0x1044]
    =================================
    0x1000: v1000(0x4) = CONST 
    0x1002: v1002(0x1) = CONST 
    0x1005: v1005 = SLOAD v1000(0x4)
    0x1007: v1007(0x100) = CONST 
    0x100a: v100a(0x100) = EXP v1007(0x100), v1002(0x1)
    0x100c: v100c = DIV v1005, v100a(0x100)
    0x100d: v100d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1022: v1022 = AND v100d(0xffffffffffffffffffffffffffffffffffffffff), v100c
    0x1023: v1023(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1038: v1038 = AND v1023(0xffffffffffffffffffffffffffffffffffffffff), v1022
    0x1039: v1039(0x8fc) = CONST 
    0x103c: v103c(0x1044) = CONST 
    0x103f: v103f = CALLVALUE 
    0x1040: v1040(0xac0) = CONST 
    0x1043: v1043_0 = CALLPRIVATE v1040(0xac0), v103f, v103c(0x1044)

    Begin block 0x1044
    prev=[0xffd], succ=[0x1066, 0x106f]
    =================================
    0x1047: v1047 = ISZERO v1043_0
    0x1048: v1048 = MUL v1047, v1039(0x8fc)
    0x104a: v104a(0x40) = CONST 
    0x104c: v104c = MLOAD v104a(0x40)
    0x104d: v104d(0x0) = CONST 
    0x104f: v104f(0x40) = CONST 
    0x1051: v1051 = MLOAD v104f(0x40)
    0x1054: v1054 = SUB v104c, v1051
    0x1059: v1059 = CALL v1048, v1038, v1043_0, v1051, v1054, v1051, v104d(0x0)
    0x105f: v105f = ISZERO v1059
    0x1061: v1061 = ISZERO v105f
    0x1062: v1062(0x106f) = CONST 
    0x1065: JUMPI v1062(0x106f), v1061

    Begin block 0x1066
    prev=[0x1044], succ=[]
    =================================
    0x1066: v1066 = RETURNDATASIZE 
    0x1067: v1067(0x0) = CONST 
    0x106a: RETURNDATACOPY v1067(0x0), v1067(0x0), v1066
    0x106b: v106b = RETURNDATASIZE 
    0x106c: v106c(0x0) = CONST 
    0x106e: REVERT v106c(0x0), v106b

    Begin block 0x106f
    prev=[0x1044], succ=[0x10b9]
    =================================
    0x1071: v1071(0x10b9) = CONST 
    0x1074: v1074(0x6) = CONST 
    0x1076: v1076(0x0) = CONST 
    0x1078: v1078 = CALLER 
    0x1079: v1079(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108e: v108e = AND v1079(0xffffffffffffffffffffffffffffffffffffffff), v1078
    0x108f: v108f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a4: v10a4 = AND v108f(0xffffffffffffffffffffffffffffffffffffffff), v108e
    0x10a6: MSTORE v1076(0x0), v10a4
    0x10a7: v10a7(0x20) = CONST 
    0x10a9: v10a9(0x20) = ADD v10a7(0x20), v1076(0x0)
    0x10ac: MSTORE v10a9(0x20), v1074(0x6)
    0x10ad: v10ad(0x20) = CONST 
    0x10af: v10af(0x40) = ADD v10ad(0x20), v10a9(0x20)
    0x10b0: v10b0(0x0) = CONST 
    0x10b2: v10b2 = SHA3 v10b0(0x0), v10af(0x40)
    0x10b3: v10b3 = SLOAD v10b2
    0x10b5: v10b5(0x12f1) = CONST 
    0x10b8: v10b8_0 = CALLPRIVATE v10b5(0x12f1), vffc_0, v10b3, v1071(0x10b9)

    Begin block 0x10b9
    prev=[0x106f], succ=[0x410]
    =================================
    0x10ba: v10ba(0x6) = CONST 
    0x10bc: v10bc(0x0) = CONST 
    0x10be: v10be = CALLER 
    0x10bf: v10bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d4: v10d4 = AND v10bf(0xffffffffffffffffffffffffffffffffffffffff), v10be
    0x10d5: v10d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ea: v10ea = AND v10d5(0xffffffffffffffffffffffffffffffffffffffff), v10d4
    0x10ec: MSTORE v10bc(0x0), v10ea
    0x10ed: v10ed(0x20) = CONST 
    0x10ef: v10ef(0x20) = ADD v10ed(0x20), v10bc(0x0)
    0x10f2: MSTORE v10ef(0x20), v10ba(0x6)
    0x10f3: v10f3(0x20) = CONST 
    0x10f5: v10f5(0x40) = ADD v10f3(0x20), v10ef(0x20)
    0x10f6: v10f6(0x0) = CONST 
    0x10f8: v10f8 = SHA3 v10f6(0x0), v10f5(0x40)
    0x10fb: SSTORE v10f8, v10b8_0
    0x10fe: JUMP v409(0x410)

    Begin block 0x410
    prev=[0x10b9], succ=[]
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
    prev=[0x412], succ=[0x10ff]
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
    0x44f: v44f(0x10ff) = CONST 
    0x452: JUMP v44f(0x10ff)

    Begin block 0x10ff
    prev=[0x41e], succ=[0x453]
    =================================
    0x1100: v1100(0x6) = CONST 
    0x1102: v1102(0x20) = CONST 
    0x1104: MSTORE v1102(0x20), v1100(0x6)
    0x1106: v1106(0x0) = CONST 
    0x1108: MSTORE v1106(0x0), v443
    0x1109: v1109(0x40) = CONST 
    0x110b: v110b(0x0) = CONST 
    0x110d: v110d = SHA3 v110b(0x0), v1109(0x40)
    0x110e: v110e(0x0) = CONST 
    0x1114: v1114 = SLOAD v110d
    0x1116: JUMP v420(0x453)

    Begin block 0x453
    prev=[0x10ff], succ=[]
    =================================
    0x454: v454(0x40) = CONST 
    0x456: v456 = MLOAD v454(0x40)
    0x45a: MSTORE v456, v1114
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
    prev=[0x469], succ=[0x1117]
    =================================
    0x477: v477(0x47e) = CONST 
    0x47a: v47a(0x1117) = CONST 
    0x47d: JUMP v47a(0x1117)

    Begin block 0x1117
    prev=[0x475], succ=[0x47e]
    =================================
    0x1118: v1118(0x0) = CONST 
    0x111a: v111a = SLOAD v1118(0x0)
    0x111c: JUMP v477(0x47e)

    Begin block 0x47e
    prev=[0x1117], succ=[]
    =================================
    0x47f: v47f(0x40) = CONST 
    0x481: v481 = MLOAD v47f(0x40)
    0x485: MSTORE v481, v111a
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
    prev=[0x494], succ=[0x111d]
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
    0x4d1: v4d1(0x111d) = CONST 
    0x4d4: JUMP v4d1(0x111d)

    Begin block 0x111d
    prev=[0x4a0], succ=[0x4d5]
    =================================
    0x111e: v111e(0x5) = CONST 
    0x1120: v1120(0x20) = CONST 
    0x1122: MSTORE v1120(0x20), v111e(0x5)
    0x1124: v1124(0x0) = CONST 
    0x1126: MSTORE v1124(0x0), v4c5
    0x1127: v1127(0x40) = CONST 
    0x1129: v1129(0x0) = CONST 
    0x112b: v112b = SHA3 v1129(0x0), v1127(0x40)
    0x112c: v112c(0x0) = CONST 
    0x1132: v1132 = SLOAD v112b
    0x1134: JUMP v4a2(0x4d5)

    Begin block 0x4d5
    prev=[0x111d], succ=[]
    =================================
    0x4d6: v4d6(0x40) = CONST 
    0x4d8: v4d8 = MLOAD v4d6(0x40)
    0x4dc: MSTORE v4d8, v1132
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
    0x512: v512(0x1135) = CONST 
    0x515: v515_0 = CALLPRIVATE v512(0x1135), v506, v4f9(0x516)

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
    0x553: v553(0x115f) = CONST 
    0x556: v556_0 = CALLPRIVATE v553(0x115f), v547, v53a(0x557)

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
    prev=[0x56d], succ=[0x118c]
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
    0x5aa: v5aa(0x118c) = CONST 
    0x5ad: JUMP v5aa(0x118c)

    Begin block 0x118c
    prev=[0x579], succ=[0x5ae]
    =================================
    0x118d: v118d(0x8) = CONST 
    0x118f: v118f(0x20) = CONST 
    0x1191: MSTORE v118f(0x20), v118d(0x8)
    0x1193: v1193(0x0) = CONST 
    0x1195: MSTORE v1193(0x0), v59e
    0x1196: v1196(0x40) = CONST 
    0x1198: v1198(0x0) = CONST 
    0x119a: v119a = SHA3 v1198(0x0), v1196(0x40)
    0x119b: v119b(0x0) = CONST 
    0x119f: v119f = SLOAD v119a
    0x11a1: v11a1(0x100) = CONST 
    0x11a4: v11a4(0x1) = EXP v11a1(0x100), v119b(0x0)
    0x11a6: v11a6 = DIV v119f, v11a4(0x1)
    0x11a7: v11a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11bc: v11bc = AND v11a7(0xffffffffffffffffffffffffffffffffffffffff), v11a6
    0x11be: JUMP v57b(0x5ae)

    Begin block 0x5ae
    prev=[0x118c], succ=[]
    =================================
    0x5af: v5af(0x40) = CONST 
    0x5b1: v5b1 = MLOAD v5af(0x40)
    0x5b4: v5b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c9: v5c9 = AND v5b4(0xffffffffffffffffffffffffffffffffffffffff), v11bc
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
    prev=[0x5f0], succ=[0x11bf]
    =================================
    0x5fe: v5fe(0x605) = CONST 
    0x601: v601(0x11bf) = CONST 
    0x604: JUMP v601(0x11bf)

    Begin block 0x11bf
    prev=[0x5fc], succ=[0x605]
    =================================
    0x11c0: v11c0(0x0) = CONST 
    0x11c2: v11c2(0x5) = CONST 
    0x11c4: v11c4(0x0) = CONST 
    0x11c6: v11c6 = CALLER 
    0x11c7: v11c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11dc: v11dc = AND v11c7(0xffffffffffffffffffffffffffffffffffffffff), v11c6
    0x11dd: v11dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f2: v11f2 = AND v11dd(0xffffffffffffffffffffffffffffffffffffffff), v11dc
    0x11f4: MSTORE v11c4(0x0), v11f2
    0x11f5: v11f5(0x20) = CONST 
    0x11f7: v11f7(0x20) = ADD v11f5(0x20), v11c4(0x0)
    0x11fa: MSTORE v11f7(0x20), v11c2(0x5)
    0x11fb: v11fb(0x20) = CONST 
    0x11fd: v11fd(0x40) = ADD v11fb(0x20), v11f7(0x20)
    0x11fe: v11fe(0x0) = CONST 
    0x1200: v1200 = SHA3 v11fe(0x0), v11fd(0x40)
    0x1201: v1201 = SLOAD v1200
    0x1205: JUMP v5fe(0x605)

    Begin block 0x605
    prev=[0x11bf], succ=[]
    =================================
    0x606: v606(0x40) = CONST 
    0x608: v608 = MLOAD v606(0x40)
    0x60c: MSTORE v608, v1201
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
    0x658: v658(0x1206) = CONST 
    0x65b: v65b_0 = CALLPRIVATE v658(0x1206), v64c, v629(0x65c)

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
    prev=[0x672], succ=[0x12b0]
    =================================
    0x680: v680(0x687) = CONST 
    0x683: v683(0x12b0) = CONST 
    0x686: JUMP v683(0x12b0)

    Begin block 0x12b0
    prev=[0x67e], succ=[0x687]
    =================================
    0x12b1: v12b1(0x1) = CONST 
    0x12b3: v12b3 = SLOAD v12b1(0x1)
    0x12b5: JUMP v680(0x687)

    Begin block 0x687
    prev=[0x12b0], succ=[]
    =================================
    0x688: v688(0x40) = CONST 
    0x68a: v68a = MLOAD v688(0x40)
    0x68e: MSTORE v68a, v12b3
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
    0x702: v702(0x12b6) = CONST 
    0x705: v705_0 = CALLPRIVATE v702(0x12b6), v6f5arg0, v700, v6fb(0x706)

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
    0x71a: v71a(0x12b6) = CONST 
    0x71d: v71d_0 = CALLPRIVATE v71a(0x12b6), v6f5arg1, v718, v713(0x71e)

    Begin block 0x71e
    prev=[0x706], succ=[0x72a]
    =================================
    0x71f: v71f(0x72a) = CONST 
    0x722: v722(0x3) = CONST 
    0x724: v724 = SLOAD v722(0x3)
    0x726: v726(0x12b6) = CONST 
    0x729: v729_0 = CALLPRIVATE v726(0x12b6), v6f5arg2, v724, v71f(0x72a)

    Begin block 0x72a
    prev=[0x71e], succ=[0x72f]
    =================================
    0x72b: v72b(0x12f1) = CONST 
    0x72e: v72e_0 = CALLPRIVATE v72b(0x12f1), v729_0, v71d_0, v710(0x72f)

    Begin block 0x72f
    prev=[0x72a], succ=[0x735]
    =================================
    0x731: v731(0x130f) = CONST 
    0x734: v734_0 = CALLPRIVATE v731(0x130f), v6f5arg2, v72e_0, v70d(0x735)

    Begin block 0x735
    prev=[0x72f], succ=[0x73a]
    =================================
    0x736: v736(0x12f1) = CONST 
    0x739: v739_0 = CALLPRIVATE v736(0x12f1), v734_0, v70c, v707(0x73a)

    Begin block 0x73a
    prev=[0x735], succ=[0x73f]
    =================================
    0x73b: v73b(0x130f) = CONST 
    0x73e: v73e_0 = CALLPRIVATE v73b(0x130f), v739_0, v705_0, v6f8(0x73f)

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
    0x87e: v87e(0xf32) = CONST 
    0x881: v881_0 = CALLPRIVATE v87e(0xf32), v87b(0x882)

    Begin block 0x882
    prev=[0x87a], succ=[0x88d]
    =================================
    0x885: v885(0x88d) = CONST 
    0x889: v889(0x115f) = CONST 
    0x88c: v88c_0 = CALLPRIVATE v889(0x115f), v881_0, v885(0x88d)

    Begin block 0x88d
    prev=[0x882], succ=[0x898]
    =================================
    0x890: v890(0x898) = CONST 
    0x894: v894(0xac0) = CONST 
    0x897: v897_0 = CALLPRIVATE v894(0xac0), v88c_0, v890(0x898)

    Begin block 0x898
    prev=[0x88d], succ=[0x8e7]
    =================================
    0x89b: v89b(0x8ee) = CONST 
    0x89e: v89e(0x8e7) = CONST 
    0x8a1: v8a1(0x5) = CONST 
    0x8a3: v8a3(0x0) = CONST 
    0x8a5: v8a5 = CALLER 
    0x8a6: v8a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bb: v8bb = AND v8a6(0xffffffffffffffffffffffffffffffffffffffff), v8a5
    0x8bc: v8bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d1: v8d1 = AND v8bc(0xffffffffffffffffffffffffffffffffffffffff), v8bb
    0x8d3: MSTORE v8a3(0x0), v8d1
    0x8d4: v8d4(0x20) = CONST 
    0x8d6: v8d6(0x20) = ADD v8d4(0x20), v8a3(0x0)
    0x8d9: MSTORE v8d6(0x20), v8a1(0x5)
    0x8da: v8da(0x20) = CONST 
    0x8dc: v8dc(0x40) = ADD v8da(0x20), v8d6(0x20)
    0x8dd: v8dd(0x0) = CONST 
    0x8df: v8df = SHA3 v8dd(0x0), v8dc(0x40)
    0x8e0: v8e0 = SLOAD v8df
    0x8e1: v8e1(0x4) = CONST 
    0x8e3: v8e3(0x130f) = CONST 
    0x8e6: v8e6_0 = CALLPRIVATE v8e3(0x130f), v8e1(0x4), v8e0, v89e(0x8e7)

    Begin block 0x8e7
    prev=[0x898], succ=[0x8ee]
    =================================
    0x8e8: v8e8(0x3) = CONST 
    0x8ea: v8ea(0x12b6) = CONST 
    0x8ed: v8ed_0 = CALLPRIVATE v8ea(0x12b6), v8e8(0x3), v8e6_0, v89b(0x8ee)

    Begin block 0x8ee
    prev=[0x8e7], succ=[0x9c6]
    =================================
    0x8ef: v8ef(0x5) = CONST 
    0x8f1: v8f1(0x0) = CONST 
    0x8f3: v8f3 = CALLER 
    0x8f4: v8f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x909: v909 = AND v8f4(0xffffffffffffffffffffffffffffffffffffffff), v8f3
    0x90a: v90a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91f: v91f = AND v90a(0xffffffffffffffffffffffffffffffffffffffff), v909
    0x921: MSTORE v8f1(0x0), v91f
    0x922: v922(0x20) = CONST 
    0x924: v924(0x20) = ADD v922(0x20), v8f1(0x0)
    0x927: MSTORE v924(0x20), v8ef(0x5)
    0x928: v928(0x20) = CONST 
    0x92a: v92a(0x40) = ADD v928(0x20), v924(0x20)
    0x92b: v92b(0x0) = CONST 
    0x92d: v92d = SHA3 v92b(0x0), v92a(0x40)
    0x930: SSTORE v92d, v8ed_0
    0x932: v932(0x0) = CONST 
    0x934: v934(0x6) = CONST 
    0x936: v936(0x0) = CONST 
    0x938: v938 = CALLER 
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94e: v94e = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v938
    0x94f: v94f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x964: v964 = AND v94f(0xffffffffffffffffffffffffffffffffffffffff), v94e
    0x966: MSTORE v936(0x0), v964
    0x967: v967(0x20) = CONST 
    0x969: v969(0x20) = ADD v967(0x20), v936(0x0)
    0x96c: MSTORE v969(0x20), v934(0x6)
    0x96d: v96d(0x20) = CONST 
    0x96f: v96f(0x40) = ADD v96d(0x20), v969(0x20)
    0x970: v970(0x0) = CONST 
    0x972: v972 = SHA3 v970(0x0), v96f(0x40)
    0x975: SSTORE v972, v932(0x0)
    0x977: v977 = TIMESTAMP 
    0x978: v978(0x7) = CONST 
    0x97a: v97a(0x0) = CONST 
    0x97c: v97c = CALLER 
    0x97d: v97d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x992: v992 = AND v97d(0xffffffffffffffffffffffffffffffffffffffff), v97c
    0x993: v993(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a8: v9a8 = AND v993(0xffffffffffffffffffffffffffffffffffffffff), v992
    0x9aa: MSTORE v97a(0x0), v9a8
    0x9ab: v9ab(0x20) = CONST 
    0x9ad: v9ad(0x20) = ADD v9ab(0x20), v97a(0x0)
    0x9b0: MSTORE v9ad(0x20), v978(0x7)
    0x9b1: v9b1(0x20) = CONST 
    0x9b3: v9b3(0x40) = ADD v9b1(0x20), v9ad(0x20)
    0x9b4: v9b4(0x0) = CONST 
    0x9b6: v9b6 = SHA3 v9b4(0x0), v9b3(0x40)
    0x9b9: SSTORE v9b6, v977
    0x9bb: v9bb(0x9c6) = CONST 
    0x9be: v9be(0x9) = CONST 
    0x9c0: v9c0 = SLOAD v9be(0x9)
    0x9c2: v9c2(0x12f1) = CONST 
    0x9c5: v9c5_0 = CALLPRIVATE v9c2(0x12f1), v881_0, v9c0, v9bb(0x9c6)

    Begin block 0x9c6
    prev=[0x8ee], succ=[0xa2b, 0xa34]
    =================================
    0x9c7: v9c7(0x9) = CONST 
    0x9cb: SSTORE v9c7(0x9), v9c5_0
    0x9cd: v9cd(0x4) = CONST 
    0x9cf: v9cf(0x1) = CONST 
    0x9d2: v9d2 = SLOAD v9cd(0x4)
    0x9d4: v9d4(0x100) = CONST 
    0x9d7: v9d7(0x100) = EXP v9d4(0x100), v9cf(0x1)
    0x9d9: v9d9 = DIV v9d2, v9d7(0x100)
    0x9da: v9da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ef: v9ef = AND v9da(0xffffffffffffffffffffffffffffffffffffffff), v9d9
    0x9f0: v9f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa05: va05 = AND v9f0(0xffffffffffffffffffffffffffffffffffffffff), v9ef
    0xa06: va06(0x8fc) = CONST 
    0xa0c: va0c = ISZERO v897_0
    0xa0d: va0d = MUL va0c, va06(0x8fc)
    0xa0f: va0f(0x40) = CONST 
    0xa11: va11 = MLOAD va0f(0x40)
    0xa12: va12(0x0) = CONST 
    0xa14: va14(0x40) = CONST 
    0xa16: va16 = MLOAD va14(0x40)
    0xa19: va19 = SUB va11, va16
    0xa1e: va1e = CALL va0d, va05, v897_0, va16, va19, va16, va12(0x0)
    0xa24: va24 = ISZERO va1e
    0xa26: va26 = ISZERO va24
    0xa27: va27(0xa34) = CONST 
    0xa2a: JUMPI va27(0xa34), va26

    Begin block 0xa2b
    prev=[0x9c6], succ=[]
    =================================
    0xa2b: va2b = RETURNDATASIZE 
    0xa2c: va2c(0x0) = CONST 
    0xa2f: RETURNDATACOPY va2c(0x0), va2c(0x0), va2b
    0xa30: va30 = RETURNDATASIZE 
    0xa31: va31(0x0) = CONST 
    0xa33: REVERT va31(0x0), va30

    Begin block 0xa34
    prev=[0x9c6], succ=[0xa59]
    =================================
    0xa36: va36 = CALLER 
    0xa37: va37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4c: va4c = AND va37(0xffffffffffffffffffffffffffffffffffffffff), va36
    0xa4d: va4d(0x8fc) = CONST 
    0xa50: va50(0xa59) = CONST 
    0xa55: va55(0x132a) = CONST 
    0xa58: va58_0 = CALLPRIVATE va55(0x132a), v897_0, v88c_0, va50(0xa59)

    Begin block 0xa59
    prev=[0xa34], succ=[0xa7b, 0xa84]
    =================================
    0xa5c: va5c = ISZERO va58_0
    0xa5d: va5d = MUL va5c, va4d(0x8fc)
    0xa5f: va5f(0x40) = CONST 
    0xa61: va61 = MLOAD va5f(0x40)
    0xa62: va62(0x0) = CONST 
    0xa64: va64(0x40) = CONST 
    0xa66: va66 = MLOAD va64(0x40)
    0xa69: va69 = SUB va61, va66
    0xa6e: va6e = CALL va5d, va4c, va58_0, va66, va69, va66, va62(0x0)
    0xa74: va74 = ISZERO va6e
    0xa76: va76 = ISZERO va74
    0xa77: va77(0xa84) = CONST 
    0xa7a: JUMPI va77(0xa84), va76

    Begin block 0xa7b
    prev=[0xa59], succ=[]
    =================================
    0xa7b: va7b = RETURNDATASIZE 
    0xa7c: va7c(0x0) = CONST 
    0xa7f: RETURNDATACOPY va7c(0x0), va7c(0x0), va7b
    0xa80: va80 = RETURNDATASIZE 
    0xa81: va81(0x0) = CONST 
    0xa83: REVERT va81(0x0), va80

    Begin block 0xa84
    prev=[0xa59], succ=[]
    =================================
    0xa89: RETURNPRIVATE v85aarg0

}

function 0xac0(vac0arg0, vac0arg1) private {
    Begin block 0xac0
    prev=[], succ=[0xad0]
    =================================
    0xac1: vac1(0x0) = CONST 
    0xac3: vac3(0xad7) = CONST 
    0xac6: vac6(0xad0) = CONST 
    0xaca: vaca(0x5) = CONST 
    0xacc: vacc(0x12b6) = CONST 
    0xacf: vacf_0 = CALLPRIVATE vacc(0x12b6), vaca(0x5), vac0arg0, vac6(0xad0)

    Begin block 0xad0
    prev=[0xac0], succ=[0xad7]
    =================================
    0xad1: vad1(0x64) = CONST 
    0xad3: vad3(0x130f) = CONST 
    0xad6: vad6_0 = CALLPRIVATE vad3(0x130f), vad1(0x64), vacf_0, vac3(0xad7)

    Begin block 0xad7
    prev=[0xad0], succ=[]
    =================================
    0xadd: RETURNPRIVATE vac0arg1, vad6_0

}

function 0xf32(vf32arg0) private {
    Begin block 0xf32
    prev=[], succ=[0xf80]
    =================================
    0xf33: vf33(0x0) = CONST 
    0xf35: vf35(0xf85) = CONST 
    0xf38: vf38(0x6) = CONST 
    0xf3a: vf3a(0x0) = CONST 
    0xf3c: vf3c = CALLER 
    0xf3d: vf3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf52: vf52 = AND vf3d(0xffffffffffffffffffffffffffffffffffffffff), vf3c
    0xf53: vf53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf68: vf68 = AND vf53(0xffffffffffffffffffffffffffffffffffffffff), vf52
    0xf6a: MSTORE vf3a(0x0), vf68
    0xf6b: vf6b(0x20) = CONST 
    0xf6d: vf6d(0x20) = ADD vf6b(0x20), vf3a(0x0)
    0xf70: MSTORE vf6d(0x20), vf38(0x6)
    0xf71: vf71(0x20) = CONST 
    0xf73: vf73(0x40) = ADD vf71(0x20), vf6d(0x20)
    0xf74: vf74(0x0) = CONST 
    0xf76: vf76 = SHA3 vf74(0x0), vf73(0x40)
    0xf77: vf77 = SLOAD vf76
    0xf78: vf78(0xf80) = CONST 
    0xf7b: vf7b = CALLER 
    0xf7c: vf7c(0x1206) = CONST 
    0xf7f: vf7f_0 = CALLPRIVATE vf7c(0x1206), vf7b, vf78(0xf80)

    Begin block 0xf80
    prev=[0xf32], succ=[0xf85]
    =================================
    0xf81: vf81(0x12f1) = CONST 
    0xf84: vf84_0 = CALLPRIVATE vf81(0x12f1), vf7f_0, vf77, vf35(0xf85)

    Begin block 0xf85
    prev=[0xf80], succ=[]
    =================================
    0xf89: RETURNPRIVATE vf32arg0, vf84_0

}

