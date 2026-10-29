// ---- Gigahorse recovered facts ----
// Contract: b04_contract_179
// Public functions (22):
//   _totalSupply()  [0x3eaaf86b]
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   safeAdd(uint256,uint256)  [0xe6cb9013]
//   safeDiv(uint256,uint256)  [0xb5931f7c]
//   safeMul(uint256,uint256)  [0xd05c78da]
//   safeSub(uint256,uint256)  [0xa293d1e8]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawEther(uint256)  [0x3bed33ce]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (3):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x32b3c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x24f3c: v24f3c(0x32b3c) = CONST 
    0x24f5c: JUMPI v24f3c(0x32b3c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3353c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2593c: v2593c(0x3353c) = CONST 
    0x2595c: JUMPI v2593c(0x3353c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x33f3c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x2633c: v2633c(0x33f3c) = CONST 
    0x2635c: JUMPI v2633c(0x33f3c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x3493c]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x26d3c: v26d3c(0x3493c) = CONST 
    0x26d5c: JUMPI v26d3c(0x3493c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3533c]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x2773c: v2773c(0x3533c) = CONST 
    0x2775c: JUMPI v2773c(0x3533c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x35d3c]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x2813c: v2813c(0x35d3c) = CONST 
    0x2815c: JUMPI v2813c(0x35d3c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x3673c]
    =================================
    0x6e: v6e(0x3bed33ce) = CONST 
    0x73: v73 = EQ v6e(0x3bed33ce), v35
    0x28b3c: v28b3c(0x3673c) = CONST 
    0x28b5c: JUMPI v28b3c(0x3673c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3713c]
    =================================
    0x79: v79(0x3eaaf86b) = CONST 
    0x7e: v7e = EQ v79(0x3eaaf86b), v35
    0x2953c: v2953c(0x3713c) = CONST 
    0x2955c: JUMPI v2953c(0x3713c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x37b3c]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x29f3c: v29f3c(0x37b3c) = CONST 
    0x29f5c: JUMPI v29f3c(0x37b3c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3853c]
    =================================
    0x8f: v8f(0x79ba5097) = CONST 
    0x94: v94 = EQ v8f(0x79ba5097), v35
    0x2a93c: v2a93c(0x3853c) = CONST 
    0x2a95c: JUMPI v2a93c(0x3853c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x38f3c]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x2b33c: v2b33c(0x38f3c) = CONST 
    0x2b35c: JUMPI v2b33c(0x38f3c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3993c]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x2bd3c: v2bd3c(0x3993c) = CONST 
    0x2bd5c: JUMPI v2bd3c(0x3993c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3a33c]
    =================================
    0xb0: vb0(0xa293d1e8) = CONST 
    0xb5: vb5 = EQ vb0(0xa293d1e8), v35
    0x2c73c: v2c73c(0x3a33c) = CONST 
    0x2c75c: JUMPI v2c73c(0x3a33c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3ad3c]
    =================================
    0xbb: vbb(0xa9059cbb) = CONST 
    0xc0: vc0 = EQ vbb(0xa9059cbb), v35
    0x2d13c: v2d13c(0x3ad3c) = CONST 
    0x2d15c: JUMPI v2d13c(0x3ad3c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3b73c]
    =================================
    0xc6: vc6(0xb5931f7c) = CONST 
    0xcb: vcb = EQ vc6(0xb5931f7c), v35
    0x2db3c: v2db3c(0x3b73c) = CONST 
    0x2db5c: JUMPI v2db3c(0x3b73c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3c13c]
    =================================
    0xd1: vd1(0xcae9ca51) = CONST 
    0xd6: vd6 = EQ vd1(0xcae9ca51), v35
    0x2e53c: v2e53c(0x3c13c) = CONST 
    0x2e55c: JUMPI v2e53c(0x3c13c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3cb3c]
    =================================
    0xdc: vdc(0xd05c78da) = CONST 
    0xe1: ve1 = EQ vdc(0xd05c78da), v35
    0x2ef3c: v2ef3c(0x3cb3c) = CONST 
    0x2ef5c: JUMPI v2ef3c(0x3cb3c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x3d53c]
    =================================
    0xe7: ve7(0xd4ee1d90) = CONST 
    0xec: vec = EQ ve7(0xd4ee1d90), v35
    0x2f93c: v2f93c(0x3d53c) = CONST 
    0x2f95c: JUMPI v2f93c(0x3d53c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x3df3c]
    =================================
    0xf2: vf2(0xdc39d06d) = CONST 
    0xf7: vf7 = EQ vf2(0xdc39d06d), v35
    0x3033c: v3033c(0x3df3c) = CONST 
    0x3035c: JUMPI v3033c(0x3df3c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x3e93c]
    =================================
    0xfd: vfd(0xdd62ed3e) = CONST 
    0x102: v102 = EQ vfd(0xdd62ed3e), v35
    0x30d3c: v30d3c(0x3e93c) = CONST 
    0x30d5c: JUMPI v30d3c(0x3e93c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x3f33c]
    =================================
    0x108: v108(0xe6cb9013) = CONST 
    0x10d: v10d = EQ v108(0xe6cb9013), v35
    0x3173c: v3173c(0x3f33c) = CONST 
    0x3175c: JUMPI v3173c(0x3f33c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x32b3c, 0x3fd3c]
    =================================
    0x113: v113(0xf2fde38b) = CONST 
    0x118: v118 = EQ v113(0xf2fde38b), v35
    0x3213c: v3213c(0x3fd3c) = CONST 
    0x3215c: JUMPI v3213c(0x3fd3c), v118

    Begin block 0x32b3c
    prev=[0x0, 0x112], succ=[]
    =================================
    0x32b5c: v32b5c(0x11d) = CONST 
    0x32b7c: CALLPRIVATE v32b5c(0x11d)

    Begin block 0x3fd3c
    prev=[0x112], succ=[]
    =================================
    0x3fd5c: v3fd5c(0x811) = CONST 
    0x3fd7c: CALLPRIVATE v3fd5c(0x811)

    Begin block 0x3f33c
    prev=[0x107], succ=[]
    =================================
    0x3f35c: v3f35c(0x7c6) = CONST 
    0x3f37c: CALLPRIVATE v3f35c(0x7c6)

    Begin block 0x3e93c
    prev=[0xfc], succ=[]
    =================================
    0x3e95c: v3e95c(0x74f) = CONST 
    0x3e97c: CALLPRIVATE v3e95c(0x74f)

    Begin block 0x3df3c
    prev=[0xf1], succ=[]
    =================================
    0x3df5c: v3df5c(0x6ea) = CONST 
    0x3df7c: CALLPRIVATE v3df5c(0x6ea)

    Begin block 0x3d53c
    prev=[0xe6], succ=[]
    =================================
    0x3d55c: v3d55c(0x693) = CONST 
    0x3d57c: CALLPRIVATE v3d55c(0x693)

    Begin block 0x3cb3c
    prev=[0xdb], succ=[]
    =================================
    0x3cb5c: v3cb5c(0x648) = CONST 
    0x3cb7c: CALLPRIVATE v3cb5c(0x648)

    Begin block 0x3c13c
    prev=[0xd0], succ=[]
    =================================
    0x3c15c: v3c15c(0x59d) = CONST 
    0x3c17c: CALLPRIVATE v3c15c(0x59d)

    Begin block 0x3b73c
    prev=[0xc5], succ=[]
    =================================
    0x3b75c: v3b75c(0x552) = CONST 
    0x3b77c: CALLPRIVATE v3b75c(0x552)

    Begin block 0x3ad3c
    prev=[0xba], succ=[]
    =================================
    0x3ad5c: v3ad5c(0x4ed) = CONST 
    0x3ad7c: CALLPRIVATE v3ad5c(0x4ed)

    Begin block 0x3a33c
    prev=[0xaf], succ=[]
    =================================
    0x3a35c: v3a35c(0x4a2) = CONST 
    0x3a37c: CALLPRIVATE v3a35c(0x4a2)

    Begin block 0x3993c
    prev=[0xa4], succ=[]
    =================================
    0x3995c: v3995c(0x412) = CONST 
    0x3997c: CALLPRIVATE v3995c(0x412)

    Begin block 0x38f3c
    prev=[0x99], succ=[]
    =================================
    0x38f5c: v38f5c(0x3bb) = CONST 
    0x38f7c: CALLPRIVATE v38f5c(0x3bb)

    Begin block 0x3853c
    prev=[0x8e], succ=[]
    =================================
    0x3855c: v3855c(0x3a4) = CONST 
    0x3857c: CALLPRIVATE v3855c(0x3a4)

    Begin block 0x37b3c
    prev=[0x83], succ=[]
    =================================
    0x37b5c: v37b5c(0x34d) = CONST 
    0x37b7c: CALLPRIVATE v37b5c(0x34d)

    Begin block 0x3713c
    prev=[0x78], succ=[]
    =================================
    0x3715c: v3715c(0x322) = CONST 
    0x3717c: CALLPRIVATE v3715c(0x322)

    Begin block 0x3673c
    prev=[0x6d], succ=[]
    =================================
    0x3675c: v3675c(0x2f5) = CONST 
    0x3677c: CALLPRIVATE v3675c(0x2f5)

    Begin block 0x35d3c
    prev=[0x62], succ=[]
    =================================
    0x35d5c: v35d5c(0x2c4) = CONST 
    0x35d7c: CALLPRIVATE v35d5c(0x2c4)

    Begin block 0x3533c
    prev=[0x57], succ=[]
    =================================
    0x3535c: v3535c(0x23f) = CONST 
    0x3537c: CALLPRIVATE v3535c(0x23f)

    Begin block 0x3493c
    prev=[0x4c], succ=[]
    =================================
    0x3495c: v3495c(0x214) = CONST 
    0x3497c: CALLPRIVATE v3495c(0x214)

    Begin block 0x33f3c
    prev=[0x41], succ=[]
    =================================
    0x33f5c: v33f5c(0x1af) = CONST 
    0x33f7c: CALLPRIVATE v33f5c(0x1af)

    Begin block 0x3353c
    prev=[0xd], succ=[]
    =================================
    0x3355c: v3355c(0x11f) = CONST 
    0x3357c: CALLPRIVATE v3355c(0x11f)

}

function 0x1049(v1049arg0, v1049arg1, v1049arg2) private {
    Begin block 0x1049
    prev=[], succ=[0x1056, 0x105a]
    =================================
    0x104a: v104a(0x0) = CONST 
    0x104e: v104e = GT v1049arg0, v1049arg1
    0x104f: v104f = ISZERO v104e
    0x1050: v1050 = ISZERO v104f
    0x1051: v1051 = ISZERO v1050
    0x1052: v1052(0x105a) = CONST 
    0x1055: JUMPI v1052(0x105a), v1051

    Begin block 0x1056
    prev=[0x1049], succ=[]
    =================================
    0x1056: v1056(0x0) = CONST 
    0x1059: REVERT v1056(0x0), v1056(0x0)

    Begin block 0x105a
    prev=[0x1049], succ=[]
    =================================
    0x105d: v105d = SUB v1049arg1, v1049arg0
    0x1064: RETURNPRIVATE v1049arg2, v105d

}

function fallback()() public {
    Begin block 0x11d
    prev=[], succ=[]
    =================================
    0x11e: STOP 

}

function name()() public {
    Begin block 0x11f
    prev=[], succ=[0x127, 0x12b]
    =================================
    0x120: v120 = CALLVALUE 
    0x122: v122 = ISZERO v120
    0x123: v123(0x12b) = CONST 
    0x126: JUMPI v123(0x12b), v122

    Begin block 0x127
    prev=[0x11f], succ=[]
    =================================
    0x127: v127(0x0) = CONST 
    0x12a: REVERT v127(0x0), v127(0x0)

    Begin block 0x12b
    prev=[0x11f], succ=[0x134]
    =================================
    0x12d: v12d(0x134) = CONST 
    0x130: v130(0x854) = CONST 
    0x133: v133_0, v133_1 = CALLPRIVATE v130(0x854), v12d(0x134)

    Begin block 0x134
    prev=[0x12b], succ=[0x159]
    =================================
    0x135: v135(0x40) = CONST 
    0x137: v137 = MLOAD v135(0x40)
    0x13a: v13a(0x20) = CONST 
    0x13c: v13c = ADD v13a(0x20), v137
    0x13f: v13f = SUB v13c, v137
    0x141: MSTORE v137, v13f
    0x145: v145 = MLOAD v133_0
    0x147: MSTORE v13c, v145
    0x148: v148(0x20) = CONST 
    0x14a: v14a = ADD v148(0x20), v13c
    0x14e: v14e = MLOAD v133_0
    0x150: v150(0x20) = CONST 
    0x152: v152 = ADD v150(0x20), v133_0
    0x157: v157(0x0) = CONST 
    0x2f32: v2f32(0x159) = CONST 
    0x2f52: JUMP v2f32(0x159)

    Begin block 0x159
    prev=[0x134, 0x162], succ=[0x162, 0x174]
    =================================
    0x159_0x0: v159_0 = PHI v157(0x0), v16d
    0x15c: v15c = LT v159_0, v14e
    0x15d: v15d = ISZERO v15c
    0x15e: v15e(0x174) = CONST 
    0x161: JUMPI v15e(0x174), v15d

    Begin block 0x162
    prev=[0x159], succ=[0x159]
    =================================
    0x162_0x0: v162_0 = PHI v157(0x0), v16d
    0x164: v164 = ADD v152, v162_0
    0x165: v165 = MLOAD v164
    0x168: v168 = ADD v14a, v162_0
    0x169: MSTORE v168, v165
    0x16a: v16a(0x20) = CONST 
    0x16d: v16d = ADD v162_0, v16a(0x20)
    0x170: v170(0x159) = CONST 
    0x173: JUMP v170(0x159)

    Begin block 0x174
    prev=[0x159], succ=[0x188, 0x1a1]
    =================================
    0x17d: v17d = ADD v14e, v14a
    0x17f: v17f(0x1f) = CONST 
    0x181: v181 = AND v17f(0x1f), v14e
    0x183: v183 = ISZERO v181
    0x184: v184(0x1a1) = CONST 
    0x187: JUMPI v184(0x1a1), v183

    Begin block 0x188
    prev=[0x174], succ=[0x1a1]
    =================================
    0x18a: v18a = SUB v17d, v181
    0x18c: v18c = MLOAD v18a
    0x18d: v18d(0x1) = CONST 
    0x190: v190(0x20) = CONST 
    0x192: v192 = SUB v190(0x20), v181
    0x193: v193(0x100) = CONST 
    0x196: v196 = EXP v193(0x100), v192
    0x197: v197 = SUB v196, v18d(0x1)
    0x198: v198 = NOT v197
    0x199: v199 = AND v198, v18c
    0x19b: MSTORE v18a, v199
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e = ADD v19c(0x20), v18a
    0x3932: v3932(0x1a1) = CONST 
    0x3952: JUMP v3932(0x1a1)

    Begin block 0x1a1
    prev=[0x174, 0x188], succ=[]
    =================================
    0x1a1_0x1: v1a1_1 = PHI v17d, v19e
    0x1a7: v1a7(0x40) = CONST 
    0x1a9: v1a9 = MLOAD v1a7(0x40)
    0x1ac: v1ac = SUB v1a1_1, v1a9
    0x1ae: RETURN v1a9, v1ac

}

function 0x1461(v1461arg0, v1461arg1, v1461arg2) private {
    Begin block 0x1461
    prev=[], succ=[0x1472, 0x1481]
    =================================
    0x1462: v1462(0x0) = CONST 
    0x1466: v1466 = MUL v1461arg1, v1461arg0
    0x1469: v1469(0x0) = CONST 
    0x146c: v146c = EQ v1461arg1, v1469(0x0)
    0x146e: v146e(0x1481) = CONST 
    0x1471: JUMPI v146e(0x1481), v146c

    Begin block 0x1472
    prev=[0x1461], succ=[0x147d, 0x147e]
    =================================
    0x1477: v1477 = ISZERO v1461arg1
    0x1478: v1478 = ISZERO v1477
    0x1479: v1479(0x147e) = CONST 
    0x147c: JUMPI v1479(0x147e), v1478

    Begin block 0x147d
    prev=[0x1472], succ=[]
    =================================
    0x147d: THROW 

    Begin block 0x147e
    prev=[0x1472], succ=[0x1481]
    =================================
    0x147f: v147f = DIV v1466, v1461arg1
    0x1480: v1480 = EQ v147f, v1461arg0
    0x9332: v9332(0x1481) = CONST 
    0x9352: JUMP v9332(0x1481)

    Begin block 0x1481
    prev=[0x1461, 0x147e], succ=[0x1488, 0x148c]
    =================================
    0x1481_0x0: v1481_0 = PHI v146c, v1480
    0x1482: v1482 = ISZERO v1481_0
    0x1483: v1483 = ISZERO v1482
    0x1484: v1484(0x148c) = CONST 
    0x1487: JUMPI v1484(0x148c), v1483

    Begin block 0x1488
    prev=[0x1481], succ=[]
    =================================
    0x1488: v1488(0x0) = CONST 
    0x148b: REVERT v1488(0x0), v1488(0x0)

    Begin block 0x148c
    prev=[0x1481], succ=[]
    =================================
    0x1491: RETURNPRIVATE v1461arg2, v1466

}

function 0x16a3(v16a3arg0, v16a3arg1, v16a3arg2) private {
    Begin block 0x16a3
    prev=[], succ=[0x16b5, 0x16b9]
    =================================
    0x16a4: v16a4(0x0) = CONST 
    0x16a8: v16a8 = ADD v16a3arg1, v16a3arg0
    0x16ad: v16ad = LT v16a8, v16a3arg1
    0x16ae: v16ae = ISZERO v16ad
    0x16af: v16af = ISZERO v16ae
    0x16b0: v16b0 = ISZERO v16af
    0x16b1: v16b1(0x16b9) = CONST 
    0x16b4: JUMPI v16b1(0x16b9), v16b0

    Begin block 0x16b5
    prev=[0x16a3], succ=[]
    =================================
    0x16b5: v16b5(0x0) = CONST 
    0x16b8: REVERT v16b5(0x0), v16b5(0x0)

    Begin block 0x16b9
    prev=[0x16a3], succ=[]
    =================================
    0x16be: RETURNPRIVATE v16a3arg2, v16a8

}

function approve(address,uint256)() public {
    Begin block 0x1af
    prev=[], succ=[0x1b7, 0x1bb]
    =================================
    0x1b0: v1b0 = CALLVALUE 
    0x1b2: v1b2 = ISZERO v1b0
    0x1b3: v1b3(0x1bb) = CONST 
    0x1b6: JUMPI v1b3(0x1bb), v1b2

    Begin block 0x1b7
    prev=[0x1af], succ=[]
    =================================
    0x1b7: v1b7(0x0) = CONST 
    0x1ba: REVERT v1b7(0x0), v1b7(0x0)

    Begin block 0x1bb
    prev=[0x1af], succ=[0x8f2]
    =================================
    0x1bd: v1bd(0x1fa) = CONST 
    0x1c0: v1c0(0x4) = CONST 
    0x1c3: v1c3 = CALLDATASIZE 
    0x1c4: v1c4 = SUB v1c3, v1c0(0x4)
    0x1c6: v1c6 = ADD v1c0(0x4), v1c4
    0x1ca: v1ca = CALLDATALOAD v1c0(0x4)
    0x1cb: v1cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e0: v1e0 = AND v1cb(0xffffffffffffffffffffffffffffffffffffffff), v1ca
    0x1e2: v1e2(0x20) = CONST 
    0x1e4: v1e4(0x24) = ADD v1e2(0x20), v1c0(0x4)
    0x1ea: v1ea = CALLDATALOAD v1e4(0x24)
    0x1ec: v1ec(0x20) = CONST 
    0x1ee: v1ee(0x44) = ADD v1ec(0x20), v1e4(0x24)
    0x1f6: v1f6(0x8f2) = CONST 
    0x1f9: JUMP v1f6(0x8f2)

    Begin block 0x8f2
    prev=[0x1bb], succ=[0x1fa]
    =================================
    0x8f3: v8f3(0x0) = CONST 
    0x8f6: v8f6(0x7) = CONST 
    0x8f8: v8f8(0x0) = CONST 
    0x8fa: v8fa = CALLER 
    0x8fb: v8fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x910: v910 = AND v8fb(0xffffffffffffffffffffffffffffffffffffffff), v8fa
    0x911: v911(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x926: v926 = AND v911(0xffffffffffffffffffffffffffffffffffffffff), v910
    0x928: MSTORE v8f8(0x0), v926
    0x929: v929(0x20) = CONST 
    0x92b: v92b(0x20) = ADD v929(0x20), v8f8(0x0)
    0x92e: MSTORE v92b(0x20), v8f6(0x7)
    0x92f: v92f(0x20) = CONST 
    0x931: v931(0x40) = ADD v92f(0x20), v92b(0x20)
    0x932: v932(0x0) = CONST 
    0x934: v934 = SHA3 v932(0x0), v931(0x40)
    0x935: v935(0x0) = CONST 
    0x938: v938(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94d: v94d = AND v938(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x94e: v94e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x963: v963 = AND v94e(0xffffffffffffffffffffffffffffffffffffffff), v94d
    0x965: MSTORE v935(0x0), v963
    0x966: v966(0x20) = CONST 
    0x968: v968(0x20) = ADD v966(0x20), v935(0x0)
    0x96b: MSTORE v968(0x20), v934
    0x96c: v96c(0x20) = CONST 
    0x96e: v96e(0x40) = ADD v96c(0x20), v968(0x20)
    0x96f: v96f(0x0) = CONST 
    0x971: v971 = SHA3 v96f(0x0), v96e(0x40)
    0x974: SSTORE v971, v1ea
    0x977: v977(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98c: v98c = AND v977(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x98d: v98d = CALLER 
    0x98e: v98e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a3: v9a3 = AND v98e(0xffffffffffffffffffffffffffffffffffffffff), v98d
    0x9a4: v9a4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x9c6: v9c6(0x40) = CONST 
    0x9c8: v9c8 = MLOAD v9c6(0x40)
    0x9cc: MSTORE v9c8, v1ea
    0x9cd: v9cd(0x20) = CONST 
    0x9cf: v9cf = ADD v9cd(0x20), v9c8
    0x9d3: v9d3(0x40) = CONST 
    0x9d5: v9d5 = MLOAD v9d3(0x40)
    0x9d8: v9d8 = SUB v9cf, v9d5
    0x9da: LOG3 v9d5, v9d8, v9a4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v9a3, v98c
    0x9db: v9db(0x1) = CONST 
    0x9e3: JUMP v1bd(0x1fa)

    Begin block 0x1fa
    prev=[0x8f2], succ=[]
    =================================
    0x1fb: v1fb(0x40) = CONST 
    0x1fd: v1fd = MLOAD v1fb(0x40)
    0x200: v200 = ISZERO v9db(0x1)
    0x201: v201 = ISZERO v200
    0x202: v202 = ISZERO v201
    0x203: v203 = ISZERO v202
    0x205: MSTORE v1fd, v203
    0x206: v206(0x20) = CONST 
    0x208: v208 = ADD v206(0x20), v1fd
    0x20c: v20c(0x40) = CONST 
    0x20e: v20e = MLOAD v20c(0x40)
    0x211: v211 = SUB v208, v20e
    0x213: RETURN v20e, v211

}

function totalSupply()() public {
    Begin block 0x214
    prev=[], succ=[0x21c, 0x220]
    =================================
    0x215: v215 = CALLVALUE 
    0x217: v217 = ISZERO v215
    0x218: v218(0x220) = CONST 
    0x21b: JUMPI v218(0x220), v217

    Begin block 0x21c
    prev=[0x214], succ=[]
    =================================
    0x21c: v21c(0x0) = CONST 
    0x21f: REVERT v21c(0x0), v21c(0x0)

    Begin block 0x220
    prev=[0x214], succ=[0x9e4]
    =================================
    0x222: v222(0x229) = CONST 
    0x225: v225(0x9e4) = CONST 
    0x228: JUMP v225(0x9e4)

    Begin block 0x9e4
    prev=[0x220], succ=[0x229]
    =================================
    0x9e5: v9e5(0x0) = CONST 
    0x9e7: v9e7(0x6) = CONST 
    0x9e9: v9e9(0x0) = CONST 
    0x9ec: v9ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa01: va01(0x0) = AND v9ec(0xffffffffffffffffffffffffffffffffffffffff), v9e9(0x0)
    0xa02: va02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa17: va17(0x0) = AND va02(0xffffffffffffffffffffffffffffffffffffffff), va01(0x0)
    0xa19: MSTORE v9e9(0x0), va17(0x0)
    0xa1a: va1a(0x20) = CONST 
    0xa1c: va1c(0x20) = ADD va1a(0x20), v9e9(0x0)
    0xa1f: MSTORE va1c(0x20), v9e7(0x6)
    0xa20: va20(0x20) = CONST 
    0xa22: va22(0x40) = ADD va20(0x20), va1c(0x20)
    0xa23: va23(0x0) = CONST 
    0xa25: va25 = SHA3 va23(0x0), va22(0x40)
    0xa26: va26 = SLOAD va25
    0xa27: va27(0x5) = CONST 
    0xa29: va29 = SLOAD va27(0x5)
    0xa2a: va2a = SUB va29, va26
    0xa2e: JUMP v222(0x229)

    Begin block 0x229
    prev=[0x9e4], succ=[]
    =================================
    0x22a: v22a(0x40) = CONST 
    0x22c: v22c = MLOAD v22a(0x40)
    0x230: MSTORE v22c, va2a
    0x231: v231(0x20) = CONST 
    0x233: v233 = ADD v231(0x20), v22c
    0x237: v237(0x40) = CONST 
    0x239: v239 = MLOAD v237(0x40)
    0x23c: v23c = SUB v233, v239
    0x23e: RETURN v239, v23c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x23f
    prev=[], succ=[0x247, 0x24b]
    =================================
    0x240: v240 = CALLVALUE 
    0x242: v242 = ISZERO v240
    0x243: v243(0x24b) = CONST 
    0x246: JUMPI v243(0x24b), v242

    Begin block 0x247
    prev=[0x23f], succ=[]
    =================================
    0x247: v247(0x0) = CONST 
    0x24a: REVERT v247(0x0), v247(0x0)

    Begin block 0x24b
    prev=[0x23f], succ=[0xa2f]
    =================================
    0x24d: v24d(0x2aa) = CONST 
    0x250: v250(0x4) = CONST 
    0x253: v253 = CALLDATASIZE 
    0x254: v254 = SUB v253, v250(0x4)
    0x256: v256 = ADD v250(0x4), v254
    0x25a: v25a = CALLDATALOAD v250(0x4)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x270: v270 = AND v25b(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x272: v272(0x20) = CONST 
    0x274: v274(0x24) = ADD v272(0x20), v250(0x4)
    0x27a: v27a = CALLDATALOAD v274(0x24)
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x292: v292(0x20) = CONST 
    0x294: v294(0x44) = ADD v292(0x20), v274(0x24)
    0x29a: v29a = CALLDATALOAD v294(0x44)
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e(0x64) = ADD v29c(0x20), v294(0x44)
    0x2a6: v2a6(0xa2f) = CONST 
    0x2a9: JUMP v2a6(0xa2f)

    Begin block 0xa2f
    prev=[0x24b], succ=[0xa7a]
    =================================
    0xa30: va30(0x0) = CONST 
    0xa32: va32(0xa7a) = CONST 
    0xa35: va35(0x6) = CONST 
    0xa37: va37(0x0) = CONST 
    0xa3a: va3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4f: va4f = AND va3a(0xffffffffffffffffffffffffffffffffffffffff), v270
    0xa50: va50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa65: va65 = AND va50(0xffffffffffffffffffffffffffffffffffffffff), va4f
    0xa67: MSTORE va37(0x0), va65
    0xa68: va68(0x20) = CONST 
    0xa6a: va6a(0x20) = ADD va68(0x20), va37(0x0)
    0xa6d: MSTORE va6a(0x20), va35(0x6)
    0xa6e: va6e(0x20) = CONST 
    0xa70: va70(0x40) = ADD va6e(0x20), va6a(0x20)
    0xa71: va71(0x0) = CONST 
    0xa73: va73 = SHA3 va71(0x0), va70(0x40)
    0xa74: va74 = SLOAD va73
    0xa76: va76(0x1049) = CONST 
    0xa79: va79_0 = CALLPRIVATE va76(0x1049), v29a, va74, va32(0xa7a)

    Begin block 0xa7a
    prev=[0xa2f], succ=[0xb43]
    =================================
    0xa7b: va7b(0x6) = CONST 
    0xa7d: va7d(0x0) = CONST 
    0xa80: va80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa95: va95 = AND va80(0xffffffffffffffffffffffffffffffffffffffff), v270
    0xa96: va96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaab: vaab = AND va96(0xffffffffffffffffffffffffffffffffffffffff), va95
    0xaad: MSTORE va7d(0x0), vaab
    0xaae: vaae(0x20) = CONST 
    0xab0: vab0(0x20) = ADD vaae(0x20), va7d(0x0)
    0xab3: MSTORE vab0(0x20), va7b(0x6)
    0xab4: vab4(0x20) = CONST 
    0xab6: vab6(0x40) = ADD vab4(0x20), vab0(0x20)
    0xab7: vab7(0x0) = CONST 
    0xab9: vab9 = SHA3 vab7(0x0), vab6(0x40)
    0xabc: SSTORE vab9, va79_0
    0xabe: vabe(0xb43) = CONST 
    0xac1: vac1(0x7) = CONST 
    0xac3: vac3(0x0) = CONST 
    0xac6: vac6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadb: vadb = AND vac6(0xffffffffffffffffffffffffffffffffffffffff), v270
    0xadc: vadc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf1: vaf1 = AND vadc(0xffffffffffffffffffffffffffffffffffffffff), vadb
    0xaf3: MSTORE vac3(0x0), vaf1
    0xaf4: vaf4(0x20) = CONST 
    0xaf6: vaf6(0x20) = ADD vaf4(0x20), vac3(0x0)
    0xaf9: MSTORE vaf6(0x20), vac1(0x7)
    0xafa: vafa(0x20) = CONST 
    0xafc: vafc(0x40) = ADD vafa(0x20), vaf6(0x20)
    0xafd: vafd(0x0) = CONST 
    0xaff: vaff = SHA3 vafd(0x0), vafc(0x40)
    0xb00: vb00(0x0) = CONST 
    0xb02: vb02 = CALLER 
    0xb03: vb03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb18: vb18 = AND vb03(0xffffffffffffffffffffffffffffffffffffffff), vb02
    0xb19: vb19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2e: vb2e = AND vb19(0xffffffffffffffffffffffffffffffffffffffff), vb18
    0xb30: MSTORE vb00(0x0), vb2e
    0xb31: vb31(0x20) = CONST 
    0xb33: vb33(0x20) = ADD vb31(0x20), vb00(0x0)
    0xb36: MSTORE vb33(0x20), vaff
    0xb37: vb37(0x20) = CONST 
    0xb39: vb39(0x40) = ADD vb37(0x20), vb33(0x20)
    0xb3a: vb3a(0x0) = CONST 
    0xb3c: vb3c = SHA3 vb3a(0x0), vb39(0x40)
    0xb3d: vb3d = SLOAD vb3c
    0xb3f: vb3f(0x1049) = CONST 
    0xb42: vb42_0 = CALLPRIVATE vb3f(0x1049), v29a, vb3d, vabe(0xb43)

    Begin block 0xb43
    prev=[0xa7a], succ=[0xc0c]
    =================================
    0xb44: vb44(0x7) = CONST 
    0xb46: vb46(0x0) = CONST 
    0xb49: vb49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5e: vb5e = AND vb49(0xffffffffffffffffffffffffffffffffffffffff), v270
    0xb5f: vb5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb74: vb74 = AND vb5f(0xffffffffffffffffffffffffffffffffffffffff), vb5e
    0xb76: MSTORE vb46(0x0), vb74
    0xb77: vb77(0x20) = CONST 
    0xb79: vb79(0x20) = ADD vb77(0x20), vb46(0x0)
    0xb7c: MSTORE vb79(0x20), vb44(0x7)
    0xb7d: vb7d(0x20) = CONST 
    0xb7f: vb7f(0x40) = ADD vb7d(0x20), vb79(0x20)
    0xb80: vb80(0x0) = CONST 
    0xb82: vb82 = SHA3 vb80(0x0), vb7f(0x40)
    0xb83: vb83(0x0) = CONST 
    0xb85: vb85 = CALLER 
    0xb86: vb86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9b: vb9b = AND vb86(0xffffffffffffffffffffffffffffffffffffffff), vb85
    0xb9c: vb9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb1: vbb1 = AND vb9c(0xffffffffffffffffffffffffffffffffffffffff), vb9b
    0xbb3: MSTORE vb83(0x0), vbb1
    0xbb4: vbb4(0x20) = CONST 
    0xbb6: vbb6(0x20) = ADD vbb4(0x20), vb83(0x0)
    0xbb9: MSTORE vbb6(0x20), vb82
    0xbba: vbba(0x20) = CONST 
    0xbbc: vbbc(0x40) = ADD vbba(0x20), vbb6(0x20)
    0xbbd: vbbd(0x0) = CONST 
    0xbbf: vbbf = SHA3 vbbd(0x0), vbbc(0x40)
    0xbc2: SSTORE vbbf, vb42_0
    0xbc4: vbc4(0xc0c) = CONST 
    0xbc7: vbc7(0x6) = CONST 
    0xbc9: vbc9(0x0) = CONST 
    0xbcc: vbcc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe1: vbe1 = AND vbcc(0xffffffffffffffffffffffffffffffffffffffff), v290
    0xbe2: vbe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf7: vbf7 = AND vbe2(0xffffffffffffffffffffffffffffffffffffffff), vbe1
    0xbf9: MSTORE vbc9(0x0), vbf7
    0xbfa: vbfa(0x20) = CONST 
    0xbfc: vbfc(0x20) = ADD vbfa(0x20), vbc9(0x0)
    0xbff: MSTORE vbfc(0x20), vbc7(0x6)
    0xc00: vc00(0x20) = CONST 
    0xc02: vc02(0x40) = ADD vc00(0x20), vbfc(0x20)
    0xc03: vc03(0x0) = CONST 
    0xc05: vc05 = SHA3 vc03(0x0), vc02(0x40)
    0xc06: vc06 = SLOAD vc05
    0xc08: vc08(0x16a3) = CONST 
    0xc0b: vc0b_0 = CALLPRIVATE vc08(0x16a3), v29a, vc06, vbc4(0xc0c)

    Begin block 0xc0c
    prev=[0xb43], succ=[0x2aa]
    =================================
    0xc0d: vc0d(0x6) = CONST 
    0xc0f: vc0f(0x0) = CONST 
    0xc12: vc12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc27: vc27 = AND vc12(0xffffffffffffffffffffffffffffffffffffffff), v290
    0xc28: vc28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3d: vc3d = AND vc28(0xffffffffffffffffffffffffffffffffffffffff), vc27
    0xc3f: MSTORE vc0f(0x0), vc3d
    0xc40: vc40(0x20) = CONST 
    0xc42: vc42(0x20) = ADD vc40(0x20), vc0f(0x0)
    0xc45: MSTORE vc42(0x20), vc0d(0x6)
    0xc46: vc46(0x20) = CONST 
    0xc48: vc48(0x40) = ADD vc46(0x20), vc42(0x20)
    0xc49: vc49(0x0) = CONST 
    0xc4b: vc4b = SHA3 vc49(0x0), vc48(0x40)
    0xc4e: SSTORE vc4b, vc0b_0
    0xc51: vc51(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc66: vc66 = AND vc51(0xffffffffffffffffffffffffffffffffffffffff), v290
    0xc68: vc68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7d: vc7d = AND vc68(0xffffffffffffffffffffffffffffffffffffffff), v270
    0xc7e: vc7e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xca0: vca0(0x40) = CONST 
    0xca2: vca2 = MLOAD vca0(0x40)
    0xca6: MSTORE vca2, v29a
    0xca7: vca7(0x20) = CONST 
    0xca9: vca9 = ADD vca7(0x20), vca2
    0xcad: vcad(0x40) = CONST 
    0xcaf: vcaf = MLOAD vcad(0x40)
    0xcb2: vcb2 = SUB vca9, vcaf
    0xcb4: LOG3 vcaf, vcb2, vc7e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc7d, vc66
    0xcb5: vcb5(0x1) = CONST 
    0xcbe: JUMP v24d(0x2aa)

    Begin block 0x2aa
    prev=[0xc0c], succ=[]
    =================================
    0x2ab: v2ab(0x40) = CONST 
    0x2ad: v2ad = MLOAD v2ab(0x40)
    0x2b0: v2b0 = ISZERO vcb5(0x1)
    0x2b1: v2b1 = ISZERO v2b0
    0x2b2: v2b2 = ISZERO v2b1
    0x2b3: v2b3 = ISZERO v2b2
    0x2b5: MSTORE v2ad, v2b3
    0x2b6: v2b6(0x20) = CONST 
    0x2b8: v2b8 = ADD v2b6(0x20), v2ad
    0x2bc: v2bc(0x40) = CONST 
    0x2be: v2be = MLOAD v2bc(0x40)
    0x2c1: v2c1 = SUB v2b8, v2be
    0x2c3: RETURN v2be, v2c1

}

function decimals()() public {
    Begin block 0x2c4
    prev=[], succ=[0x2cc, 0x2d0]
    =================================
    0x2c5: v2c5 = CALLVALUE 
    0x2c7: v2c7 = ISZERO v2c5
    0x2c8: v2c8(0x2d0) = CONST 
    0x2cb: JUMPI v2c8(0x2d0), v2c7

    Begin block 0x2cc
    prev=[0x2c4], succ=[]
    =================================
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: REVERT v2cc(0x0), v2cc(0x0)

    Begin block 0x2d0
    prev=[0x2c4], succ=[0xcbf]
    =================================
    0x2d2: v2d2(0x2d9) = CONST 
    0x2d5: v2d5(0xcbf) = CONST 
    0x2d8: JUMP v2d5(0xcbf)

    Begin block 0xcbf
    prev=[0x2d0], succ=[0x2d9]
    =================================
    0xcc0: vcc0(0x4) = CONST 
    0xcc2: vcc2(0x0) = CONST 
    0xcc5: vcc5 = SLOAD vcc0(0x4)
    0xcc7: vcc7(0x100) = CONST 
    0xcca: vcca(0x1) = EXP vcc7(0x100), vcc2(0x0)
    0xccc: vccc = DIV vcc5, vcca(0x1)
    0xccd: vccd(0xff) = CONST 
    0xccf: vccf = AND vccd(0xff), vccc
    0xcd1: JUMP v2d2(0x2d9)

    Begin block 0x2d9
    prev=[0xcbf], succ=[]
    =================================
    0x2da: v2da(0x40) = CONST 
    0x2dc: v2dc = MLOAD v2da(0x40)
    0x2df: v2df(0xff) = CONST 
    0x2e1: v2e1 = AND v2df(0xff), vccf
    0x2e2: v2e2(0xff) = CONST 
    0x2e4: v2e4 = AND v2e2(0xff), v2e1
    0x2e6: MSTORE v2dc, v2e4
    0x2e7: v2e7(0x20) = CONST 
    0x2e9: v2e9 = ADD v2e7(0x20), v2dc
    0x2ed: v2ed(0x40) = CONST 
    0x2ef: v2ef = MLOAD v2ed(0x40)
    0x2f2: v2f2 = SUB v2e9, v2ef
    0x2f4: RETURN v2ef, v2f2

}

function withdrawEther(uint256)() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x2f5], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x2f5], succ=[0x320]
    =================================
    0x303: v303(0x320) = CONST 
    0x306: v306(0x4) = CONST 
    0x309: v309 = CALLDATASIZE 
    0x30a: v30a = SUB v309, v306(0x4)
    0x30c: v30c = ADD v306(0x4), v30a
    0x310: v310 = CALLDATALOAD v306(0x4)
    0x312: v312(0x20) = CONST 
    0x314: v314(0x24) = ADD v312(0x20), v306(0x4)
    0x31c: v31c(0xcd2) = CONST 
    0x31f: CALLPRIVATE v31c(0xcd2), v310, v303(0x320)

    Begin block 0x320
    prev=[0x301], succ=[]
    =================================
    0x321: STOP 

}

function _totalSupply()() public {
    Begin block 0x322
    prev=[], succ=[0x32a, 0x32e]
    =================================
    0x323: v323 = CALLVALUE 
    0x325: v325 = ISZERO v323
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x322], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x322], succ=[0xd98]
    =================================
    0x330: v330(0x337) = CONST 
    0x333: v333(0xd98) = CONST 
    0x336: JUMP v333(0xd98)

    Begin block 0xd98
    prev=[0x32e], succ=[0x337]
    =================================
    0xd99: vd99(0x5) = CONST 
    0xd9b: vd9b = SLOAD vd99(0x5)
    0xd9d: JUMP v330(0x337)

    Begin block 0x337
    prev=[0xd98], succ=[]
    =================================
    0x338: v338(0x40) = CONST 
    0x33a: v33a = MLOAD v338(0x40)
    0x33e: MSTORE v33a, vd9b
    0x33f: v33f(0x20) = CONST 
    0x341: v341 = ADD v33f(0x20), v33a
    0x345: v345(0x40) = CONST 
    0x347: v347 = MLOAD v345(0x40)
    0x34a: v34a = SUB v341, v347
    0x34c: RETURN v347, v34a

}

function balanceOf(address)() public {
    Begin block 0x34d
    prev=[], succ=[0x355, 0x359]
    =================================
    0x34e: v34e = CALLVALUE 
    0x350: v350 = ISZERO v34e
    0x351: v351(0x359) = CONST 
    0x354: JUMPI v351(0x359), v350

    Begin block 0x355
    prev=[0x34d], succ=[]
    =================================
    0x355: v355(0x0) = CONST 
    0x358: REVERT v355(0x0), v355(0x0)

    Begin block 0x359
    prev=[0x34d], succ=[0xd9e]
    =================================
    0x35b: v35b(0x38e) = CONST 
    0x35e: v35e(0x4) = CONST 
    0x361: v361 = CALLDATASIZE 
    0x362: v362 = SUB v361, v35e(0x4)
    0x364: v364 = ADD v35e(0x4), v362
    0x368: v368 = CALLDATALOAD v35e(0x4)
    0x369: v369(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37e: v37e = AND v369(0xffffffffffffffffffffffffffffffffffffffff), v368
    0x380: v380(0x20) = CONST 
    0x382: v382(0x24) = ADD v380(0x20), v35e(0x4)
    0x38a: v38a(0xd9e) = CONST 
    0x38d: JUMP v38a(0xd9e)

    Begin block 0xd9e
    prev=[0x359], succ=[0x38e]
    =================================
    0xd9f: vd9f(0x0) = CONST 
    0xda1: vda1(0x6) = CONST 
    0xda3: vda3(0x0) = CONST 
    0xda6: vda6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbb: vdbb = AND vda6(0xffffffffffffffffffffffffffffffffffffffff), v37e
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
    0xde0: vde0 = SLOAD vddf
    0xde6: JUMP v35b(0x38e)

    Begin block 0x38e
    prev=[0xd9e], succ=[]
    =================================
    0x38f: v38f(0x40) = CONST 
    0x391: v391 = MLOAD v38f(0x40)
    0x395: MSTORE v391, vde0
    0x396: v396(0x20) = CONST 
    0x398: v398 = ADD v396(0x20), v391
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a1: v3a1 = SUB v398, v39e
    0x3a3: RETURN v39e, v3a1

}

function acceptOwnership()() public {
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
    prev=[0x3a4], succ=[0xde7]
    =================================
    0x3b2: v3b2(0x3b9) = CONST 
    0x3b5: v3b5(0xde7) = CONST 
    0x3b8: JUMP v3b5(0xde7)

    Begin block 0xde7
    prev=[0x3b0], succ=[0xe3f, 0xe43]
    =================================
    0xde8: vde8(0x1) = CONST 
    0xdea: vdea(0x0) = CONST 
    0xded: vded = SLOAD vde8(0x1)
    0xdef: vdef(0x100) = CONST 
    0xdf2: vdf2(0x1) = EXP vdef(0x100), vdea(0x0)
    0xdf4: vdf4 = DIV vded, vdf2(0x1)
    0xdf5: vdf5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0a: ve0a = AND vdf5(0xffffffffffffffffffffffffffffffffffffffff), vdf4
    0xe0b: ve0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe20: ve20 = AND ve0b(0xffffffffffffffffffffffffffffffffffffffff), ve0a
    0xe21: ve21 = CALLER 
    0xe22: ve22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe37: ve37 = AND ve22(0xffffffffffffffffffffffffffffffffffffffff), ve21
    0xe38: ve38 = EQ ve37, ve20
    0xe39: ve39 = ISZERO ve38
    0xe3a: ve3a = ISZERO ve39
    0xe3b: ve3b(0xe43) = CONST 
    0xe3e: JUMPI ve3b(0xe43), ve3a

    Begin block 0xe3f
    prev=[0xde7], succ=[]
    =================================
    0xe3f: ve3f(0x0) = CONST 
    0xe42: REVERT ve3f(0x0), ve3f(0x0)

    Begin block 0xe43
    prev=[0xde7], succ=[0x3b9]
    =================================
    0xe44: ve44(0x1) = CONST 
    0xe46: ve46(0x0) = CONST 
    0xe49: ve49 = SLOAD ve44(0x1)
    0xe4b: ve4b(0x100) = CONST 
    0xe4e: ve4e(0x1) = EXP ve4b(0x100), ve46(0x0)
    0xe50: ve50 = DIV ve49, ve4e(0x1)
    0xe51: ve51(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe66: ve66 = AND ve51(0xffffffffffffffffffffffffffffffffffffffff), ve50
    0xe67: ve67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7c: ve7c = AND ve67(0xffffffffffffffffffffffffffffffffffffffff), ve66
    0xe7d: ve7d(0x0) = CONST 
    0xe81: ve81 = SLOAD ve7d(0x0)
    0xe83: ve83(0x100) = CONST 
    0xe86: ve86(0x1) = EXP ve83(0x100), ve7d(0x0)
    0xe88: ve88 = DIV ve81, ve86(0x1)
    0xe89: ve89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9e: ve9e = AND ve89(0xffffffffffffffffffffffffffffffffffffffff), ve88
    0xe9f: ve9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb4: veb4 = AND ve9f(0xffffffffffffffffffffffffffffffffffffffff), ve9e
    0xeb5: veb5(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xed6: ved6(0x40) = CONST 
    0xed8: ved8 = MLOAD ved6(0x40)
    0xed9: ved9(0x40) = CONST 
    0xedb: vedb = MLOAD ved9(0x40)
    0xede: vede = SUB ved8, vedb
    0xee0: LOG3 vedb, vede, veb5(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), veb4, ve7c
    0xee1: vee1(0x1) = CONST 
    0xee3: vee3(0x0) = CONST 
    0xee6: vee6 = SLOAD vee1(0x1)
    0xee8: vee8(0x100) = CONST 
    0xeeb: veeb(0x1) = EXP vee8(0x100), vee3(0x0)
    0xeed: veed = DIV vee6, veeb(0x1)
    0xeee: veee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf03: vf03 = AND veee(0xffffffffffffffffffffffffffffffffffffffff), veed
    0xf04: vf04(0x0) = CONST 
    0xf07: vf07(0x100) = CONST 
    0xf0a: vf0a(0x1) = EXP vf07(0x100), vf04(0x0)
    0xf0c: vf0c = SLOAD vf04(0x0)
    0xf0e: vf0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf23: vf23(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf0e(0xffffffffffffffffffffffffffffffffffffffff), vf0a(0x1)
    0xf24: vf24(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf23(0xffffffffffffffffffffffffffffffffffffffff)
    0xf25: vf25 = AND vf24(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf0c
    0xf28: vf28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3d: vf3d = AND vf28(0xffffffffffffffffffffffffffffffffffffffff), vf03
    0xf3e: vf3e = MUL vf3d, vf0a(0x1)
    0xf3f: vf3f = OR vf3e, vf25
    0xf41: SSTORE vf04(0x0), vf3f
    0xf43: vf43(0x0) = CONST 
    0xf45: vf45(0x1) = CONST 
    0xf47: vf47(0x0) = CONST 
    0xf49: vf49(0x100) = CONST 
    0xf4c: vf4c(0x1) = EXP vf49(0x100), vf47(0x0)
    0xf4e: vf4e = SLOAD vf45(0x1)
    0xf50: vf50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf65: vf65(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf50(0xffffffffffffffffffffffffffffffffffffffff), vf4c(0x1)
    0xf66: vf66(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf65(0xffffffffffffffffffffffffffffffffffffffff)
    0xf67: vf67 = AND vf66(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf4e
    0xf6a: vf6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7f: vf7f(0x0) = AND vf6a(0xffffffffffffffffffffffffffffffffffffffff), vf43(0x0)
    0xf80: vf80(0x0) = MUL vf7f(0x0), vf4c(0x1)
    0xf81: vf81 = OR vf80(0x0), vf67
    0xf83: SSTORE vf45(0x1), vf81
    0xf85: JUMP v3b2(0x3b9)

    Begin block 0x3b9
    prev=[0xe43], succ=[]
    =================================
    0x3ba: STOP 

}

function owner()() public {
    Begin block 0x3bb
    prev=[], succ=[0x3c3, 0x3c7]
    =================================
    0x3bc: v3bc = CALLVALUE 
    0x3be: v3be = ISZERO v3bc
    0x3bf: v3bf(0x3c7) = CONST 
    0x3c2: JUMPI v3bf(0x3c7), v3be

    Begin block 0x3c3
    prev=[0x3bb], succ=[]
    =================================
    0x3c3: v3c3(0x0) = CONST 
    0x3c6: REVERT v3c3(0x0), v3c3(0x0)

    Begin block 0x3c7
    prev=[0x3bb], succ=[0xf86]
    =================================
    0x3c9: v3c9(0x3d0) = CONST 
    0x3cc: v3cc(0xf86) = CONST 
    0x3cf: JUMP v3cc(0xf86)

    Begin block 0xf86
    prev=[0x3c7], succ=[0x3d0]
    =================================
    0xf87: vf87(0x0) = CONST 
    0xf8b: vf8b = SLOAD vf87(0x0)
    0xf8d: vf8d(0x100) = CONST 
    0xf90: vf90(0x1) = EXP vf8d(0x100), vf87(0x0)
    0xf92: vf92 = DIV vf8b, vf90(0x1)
    0xf93: vf93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa8: vfa8 = AND vf93(0xffffffffffffffffffffffffffffffffffffffff), vf92
    0xfaa: JUMP v3c9(0x3d0)

    Begin block 0x3d0
    prev=[0xf86], succ=[]
    =================================
    0x3d1: v3d1(0x40) = CONST 
    0x3d3: v3d3 = MLOAD v3d1(0x40)
    0x3d6: v3d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3eb: v3eb = AND v3d6(0xffffffffffffffffffffffffffffffffffffffff), vfa8
    0x3ec: v3ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x401: v401 = AND v3ec(0xffffffffffffffffffffffffffffffffffffffff), v3eb
    0x403: MSTORE v3d3, v401
    0x404: v404(0x20) = CONST 
    0x406: v406 = ADD v404(0x20), v3d3
    0x40a: v40a(0x40) = CONST 
    0x40c: v40c = MLOAD v40a(0x40)
    0x40f: v40f = SUB v406, v40c
    0x411: RETURN v40c, v40f

}

function symbol()() public {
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
    prev=[0x412], succ=[0x427]
    =================================
    0x420: v420(0x427) = CONST 
    0x423: v423(0xfab) = CONST 
    0x426: v426_0, v426_1 = CALLPRIVATE v423(0xfab), v420(0x427)

    Begin block 0x427
    prev=[0x41e], succ=[0x44c]
    =================================
    0x428: v428(0x40) = CONST 
    0x42a: v42a = MLOAD v428(0x40)
    0x42d: v42d(0x20) = CONST 
    0x42f: v42f = ADD v42d(0x20), v42a
    0x432: v432 = SUB v42f, v42a
    0x434: MSTORE v42a, v432
    0x438: v438 = MLOAD v426_0
    0x43a: MSTORE v42f, v438
    0x43b: v43b(0x20) = CONST 
    0x43d: v43d = ADD v43b(0x20), v42f
    0x441: v441 = MLOAD v426_0
    0x443: v443(0x20) = CONST 
    0x445: v445 = ADD v443(0x20), v426_0
    0x44a: v44a(0x0) = CONST 
    0x4332: v4332(0x44c) = CONST 
    0x4352: JUMP v4332(0x44c)

    Begin block 0x44c
    prev=[0x427, 0x455], succ=[0x455, 0x467]
    =================================
    0x44c_0x0: v44c_0 = PHI v44a(0x0), v460
    0x44f: v44f = LT v44c_0, v441
    0x450: v450 = ISZERO v44f
    0x451: v451(0x467) = CONST 
    0x454: JUMPI v451(0x467), v450

    Begin block 0x455
    prev=[0x44c], succ=[0x44c]
    =================================
    0x455_0x0: v455_0 = PHI v44a(0x0), v460
    0x457: v457 = ADD v445, v455_0
    0x458: v458 = MLOAD v457
    0x45b: v45b = ADD v43d, v455_0
    0x45c: MSTORE v45b, v458
    0x45d: v45d(0x20) = CONST 
    0x460: v460 = ADD v455_0, v45d(0x20)
    0x463: v463(0x44c) = CONST 
    0x466: JUMP v463(0x44c)

    Begin block 0x467
    prev=[0x44c], succ=[0x47b, 0x494]
    =================================
    0x470: v470 = ADD v441, v43d
    0x472: v472(0x1f) = CONST 
    0x474: v474 = AND v472(0x1f), v441
    0x476: v476 = ISZERO v474
    0x477: v477(0x494) = CONST 
    0x47a: JUMPI v477(0x494), v476

    Begin block 0x47b
    prev=[0x467], succ=[0x494]
    =================================
    0x47d: v47d = SUB v470, v474
    0x47f: v47f = MLOAD v47d
    0x480: v480(0x1) = CONST 
    0x483: v483(0x20) = CONST 
    0x485: v485 = SUB v483(0x20), v474
    0x486: v486(0x100) = CONST 
    0x489: v489 = EXP v486(0x100), v485
    0x48a: v48a = SUB v489, v480(0x1)
    0x48b: v48b = NOT v48a
    0x48c: v48c = AND v48b, v47f
    0x48e: MSTORE v47d, v48c
    0x48f: v48f(0x20) = CONST 
    0x491: v491 = ADD v48f(0x20), v47d
    0x4d32: v4d32(0x494) = CONST 
    0x4d52: JUMP v4d32(0x494)

    Begin block 0x494
    prev=[0x467, 0x47b], succ=[]
    =================================
    0x494_0x1: v494_1 = PHI v470, v491
    0x49a: v49a(0x40) = CONST 
    0x49c: v49c = MLOAD v49a(0x40)
    0x49f: v49f = SUB v494_1, v49c
    0x4a1: RETURN v49c, v49f

}

function safeSub(uint256,uint256)() public {
    Begin block 0x4a2
    prev=[], succ=[0x4aa, 0x4ae]
    =================================
    0x4a3: v4a3 = CALLVALUE 
    0x4a5: v4a5 = ISZERO v4a3
    0x4a6: v4a6(0x4ae) = CONST 
    0x4a9: JUMPI v4a6(0x4ae), v4a5

    Begin block 0x4aa
    prev=[0x4a2], succ=[]
    =================================
    0x4aa: v4aa(0x0) = CONST 
    0x4ad: REVERT v4aa(0x0), v4aa(0x0)

    Begin block 0x4ae
    prev=[0x4a2], succ=[0x4d7]
    =================================
    0x4b0: v4b0(0x4d7) = CONST 
    0x4b3: v4b3(0x4) = CONST 
    0x4b6: v4b6 = CALLDATASIZE 
    0x4b7: v4b7 = SUB v4b6, v4b3(0x4)
    0x4b9: v4b9 = ADD v4b3(0x4), v4b7
    0x4bd: v4bd = CALLDATALOAD v4b3(0x4)
    0x4bf: v4bf(0x20) = CONST 
    0x4c1: v4c1(0x24) = ADD v4bf(0x20), v4b3(0x4)
    0x4c7: v4c7 = CALLDATALOAD v4c1(0x24)
    0x4c9: v4c9(0x20) = CONST 
    0x4cb: v4cb(0x44) = ADD v4c9(0x20), v4c1(0x24)
    0x4d3: v4d3(0x1049) = CONST 
    0x4d6: v4d6_0 = CALLPRIVATE v4d3(0x1049), v4c7, v4bd, v4b0(0x4d7)

    Begin block 0x4d7
    prev=[0x4ae], succ=[]
    =================================
    0x4d8: v4d8(0x40) = CONST 
    0x4da: v4da = MLOAD v4d8(0x40)
    0x4de: MSTORE v4da, v4d6_0
    0x4df: v4df(0x20) = CONST 
    0x4e1: v4e1 = ADD v4df(0x20), v4da
    0x4e5: v4e5(0x40) = CONST 
    0x4e7: v4e7 = MLOAD v4e5(0x40)
    0x4ea: v4ea = SUB v4e1, v4e7
    0x4ec: RETURN v4e7, v4ea

}

function transfer(address,uint256)() public {
    Begin block 0x4ed
    prev=[], succ=[0x4f5, 0x4f9]
    =================================
    0x4ee: v4ee = CALLVALUE 
    0x4f0: v4f0 = ISZERO v4ee
    0x4f1: v4f1(0x4f9) = CONST 
    0x4f4: JUMPI v4f1(0x4f9), v4f0

    Begin block 0x4f5
    prev=[0x4ed], succ=[]
    =================================
    0x4f5: v4f5(0x0) = CONST 
    0x4f8: REVERT v4f5(0x0), v4f5(0x0)

    Begin block 0x4f9
    prev=[0x4ed], succ=[0x1065]
    =================================
    0x4fb: v4fb(0x538) = CONST 
    0x4fe: v4fe(0x4) = CONST 
    0x501: v501 = CALLDATASIZE 
    0x502: v502 = SUB v501, v4fe(0x4)
    0x504: v504 = ADD v4fe(0x4), v502
    0x508: v508 = CALLDATALOAD v4fe(0x4)
    0x509: v509(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x51e: v51e = AND v509(0xffffffffffffffffffffffffffffffffffffffff), v508
    0x520: v520(0x20) = CONST 
    0x522: v522(0x24) = ADD v520(0x20), v4fe(0x4)
    0x528: v528 = CALLDATALOAD v522(0x24)
    0x52a: v52a(0x20) = CONST 
    0x52c: v52c(0x44) = ADD v52a(0x20), v522(0x24)
    0x534: v534(0x1065) = CONST 
    0x537: JUMP v534(0x1065)

    Begin block 0x1065
    prev=[0x4f9], succ=[0x10b0]
    =================================
    0x1066: v1066(0x0) = CONST 
    0x1068: v1068(0x10b0) = CONST 
    0x106b: v106b(0x6) = CONST 
    0x106d: v106d(0x0) = CONST 
    0x106f: v106f = CALLER 
    0x1070: v1070(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1085: v1085 = AND v1070(0xffffffffffffffffffffffffffffffffffffffff), v106f
    0x1086: v1086(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x109b: v109b = AND v1086(0xffffffffffffffffffffffffffffffffffffffff), v1085
    0x109d: MSTORE v106d(0x0), v109b
    0x109e: v109e(0x20) = CONST 
    0x10a0: v10a0(0x20) = ADD v109e(0x20), v106d(0x0)
    0x10a3: MSTORE v10a0(0x20), v106b(0x6)
    0x10a4: v10a4(0x20) = CONST 
    0x10a6: v10a6(0x40) = ADD v10a4(0x20), v10a0(0x20)
    0x10a7: v10a7(0x0) = CONST 
    0x10a9: v10a9 = SHA3 v10a7(0x0), v10a6(0x40)
    0x10aa: v10aa = SLOAD v10a9
    0x10ac: v10ac(0x1049) = CONST 
    0x10af: v10af_0 = CALLPRIVATE v10ac(0x1049), v528, v10aa, v1068(0x10b0)

    Begin block 0x10b0
    prev=[0x1065], succ=[0x113c]
    =================================
    0x10b1: v10b1(0x6) = CONST 
    0x10b3: v10b3(0x0) = CONST 
    0x10b5: v10b5 = CALLER 
    0x10b6: v10b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cb: v10cb = AND v10b6(0xffffffffffffffffffffffffffffffffffffffff), v10b5
    0x10cc: v10cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e1: v10e1 = AND v10cc(0xffffffffffffffffffffffffffffffffffffffff), v10cb
    0x10e3: MSTORE v10b3(0x0), v10e1
    0x10e4: v10e4(0x20) = CONST 
    0x10e6: v10e6(0x20) = ADD v10e4(0x20), v10b3(0x0)
    0x10e9: MSTORE v10e6(0x20), v10b1(0x6)
    0x10ea: v10ea(0x20) = CONST 
    0x10ec: v10ec(0x40) = ADD v10ea(0x20), v10e6(0x20)
    0x10ed: v10ed(0x0) = CONST 
    0x10ef: v10ef = SHA3 v10ed(0x0), v10ec(0x40)
    0x10f2: SSTORE v10ef, v10af_0
    0x10f4: v10f4(0x113c) = CONST 
    0x10f7: v10f7(0x6) = CONST 
    0x10f9: v10f9(0x0) = CONST 
    0x10fc: v10fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1111: v1111 = AND v10fc(0xffffffffffffffffffffffffffffffffffffffff), v51e
    0x1112: v1112(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1127: v1127 = AND v1112(0xffffffffffffffffffffffffffffffffffffffff), v1111
    0x1129: MSTORE v10f9(0x0), v1127
    0x112a: v112a(0x20) = CONST 
    0x112c: v112c(0x20) = ADD v112a(0x20), v10f9(0x0)
    0x112f: MSTORE v112c(0x20), v10f7(0x6)
    0x1130: v1130(0x20) = CONST 
    0x1132: v1132(0x40) = ADD v1130(0x20), v112c(0x20)
    0x1133: v1133(0x0) = CONST 
    0x1135: v1135 = SHA3 v1133(0x0), v1132(0x40)
    0x1136: v1136 = SLOAD v1135
    0x1138: v1138(0x16a3) = CONST 
    0x113b: v113b_0 = CALLPRIVATE v1138(0x16a3), v528, v1136, v10f4(0x113c)

    Begin block 0x113c
    prev=[0x10b0], succ=[0x538]
    =================================
    0x113d: v113d(0x6) = CONST 
    0x113f: v113f(0x0) = CONST 
    0x1142: v1142(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1157: v1157 = AND v1142(0xffffffffffffffffffffffffffffffffffffffff), v51e
    0x1158: v1158(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116d: v116d = AND v1158(0xffffffffffffffffffffffffffffffffffffffff), v1157
    0x116f: MSTORE v113f(0x0), v116d
    0x1170: v1170(0x20) = CONST 
    0x1172: v1172(0x20) = ADD v1170(0x20), v113f(0x0)
    0x1175: MSTORE v1172(0x20), v113d(0x6)
    0x1176: v1176(0x20) = CONST 
    0x1178: v1178(0x40) = ADD v1176(0x20), v1172(0x20)
    0x1179: v1179(0x0) = CONST 
    0x117b: v117b = SHA3 v1179(0x0), v1178(0x40)
    0x117e: SSTORE v117b, v113b_0
    0x1181: v1181(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1196: v1196 = AND v1181(0xffffffffffffffffffffffffffffffffffffffff), v51e
    0x1197: v1197 = CALLER 
    0x1198: v1198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ad: v11ad = AND v1198(0xffffffffffffffffffffffffffffffffffffffff), v1197
    0x11ae: v11ae(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x11d0: v11d0(0x40) = CONST 
    0x11d2: v11d2 = MLOAD v11d0(0x40)
    0x11d6: MSTORE v11d2, v528
    0x11d7: v11d7(0x20) = CONST 
    0x11d9: v11d9 = ADD v11d7(0x20), v11d2
    0x11dd: v11dd(0x40) = CONST 
    0x11df: v11df = MLOAD v11dd(0x40)
    0x11e2: v11e2 = SUB v11d9, v11df
    0x11e4: LOG3 v11df, v11e2, v11ae(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v11ad, v1196
    0x11e5: v11e5(0x1) = CONST 
    0x11ed: JUMP v4fb(0x538)

    Begin block 0x538
    prev=[0x113c], succ=[]
    =================================
    0x539: v539(0x40) = CONST 
    0x53b: v53b = MLOAD v539(0x40)
    0x53e: v53e = ISZERO v11e5(0x1)
    0x53f: v53f = ISZERO v53e
    0x540: v540 = ISZERO v53f
    0x541: v541 = ISZERO v540
    0x543: MSTORE v53b, v541
    0x544: v544(0x20) = CONST 
    0x546: v546 = ADD v544(0x20), v53b
    0x54a: v54a(0x40) = CONST 
    0x54c: v54c = MLOAD v54a(0x40)
    0x54f: v54f = SUB v546, v54c
    0x551: RETURN v54c, v54f

}

function safeDiv(uint256,uint256)() public {
    Begin block 0x552
    prev=[], succ=[0x55a, 0x55e]
    =================================
    0x553: v553 = CALLVALUE 
    0x555: v555 = ISZERO v553
    0x556: v556(0x55e) = CONST 
    0x559: JUMPI v556(0x55e), v555

    Begin block 0x55a
    prev=[0x552], succ=[]
    =================================
    0x55a: v55a(0x0) = CONST 
    0x55d: REVERT v55a(0x0), v55a(0x0)

    Begin block 0x55e
    prev=[0x552], succ=[0x11ee]
    =================================
    0x560: v560(0x587) = CONST 
    0x563: v563(0x4) = CONST 
    0x566: v566 = CALLDATASIZE 
    0x567: v567 = SUB v566, v563(0x4)
    0x569: v569 = ADD v563(0x4), v567
    0x56d: v56d = CALLDATALOAD v563(0x4)
    0x56f: v56f(0x20) = CONST 
    0x571: v571(0x24) = ADD v56f(0x20), v563(0x4)
    0x577: v577 = CALLDATALOAD v571(0x24)
    0x579: v579(0x20) = CONST 
    0x57b: v57b(0x44) = ADD v579(0x20), v571(0x24)
    0x583: v583(0x11ee) = CONST 
    0x586: JUMP v583(0x11ee)

    Begin block 0x11ee
    prev=[0x55e], succ=[0x11fa, 0x11fe]
    =================================
    0x11ef: v11ef(0x0) = CONST 
    0x11f3: v11f3 = GT v577, v11ef(0x0)
    0x11f4: v11f4 = ISZERO v11f3
    0x11f5: v11f5 = ISZERO v11f4
    0x11f6: v11f6(0x11fe) = CONST 
    0x11f9: JUMPI v11f6(0x11fe), v11f5

    Begin block 0x11fa
    prev=[0x11ee], succ=[]
    =================================
    0x11fa: v11fa(0x0) = CONST 
    0x11fd: REVERT v11fa(0x0), v11fa(0x0)

    Begin block 0x11fe
    prev=[0x11ee], succ=[0x1208, 0x1209]
    =================================
    0x1202: v1202 = ISZERO v577
    0x1203: v1203 = ISZERO v1202
    0x1204: v1204(0x1209) = CONST 
    0x1207: JUMPI v1204(0x1209), v1203

    Begin block 0x1208
    prev=[0x11fe], succ=[]
    =================================
    0x1208: THROW 

    Begin block 0x1209
    prev=[0x11fe], succ=[0x587]
    =================================
    0x120a: v120a = DIV v56d, v577
    0x1211: JUMP v560(0x587)

    Begin block 0x587
    prev=[0x1209], succ=[]
    =================================
    0x588: v588(0x40) = CONST 
    0x58a: v58a = MLOAD v588(0x40)
    0x58e: MSTORE v58a, v120a
    0x58f: v58f(0x20) = CONST 
    0x591: v591 = ADD v58f(0x20), v58a
    0x595: v595(0x40) = CONST 
    0x597: v597 = MLOAD v595(0x40)
    0x59a: v59a = SUB v591, v597
    0x59c: RETURN v597, v59a

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x59d
    prev=[], succ=[0x5a5, 0x5a9]
    =================================
    0x59e: v59e = CALLVALUE 
    0x5a0: v5a0 = ISZERO v59e
    0x5a1: v5a1(0x5a9) = CONST 
    0x5a4: JUMPI v5a1(0x5a9), v5a0

    Begin block 0x5a5
    prev=[0x59d], succ=[]
    =================================
    0x5a5: v5a5(0x0) = CONST 
    0x5a8: REVERT v5a5(0x0), v5a5(0x0)

    Begin block 0x5a9
    prev=[0x59d], succ=[0x1212]
    =================================
    0x5ab: v5ab(0x62e) = CONST 
    0x5ae: v5ae(0x4) = CONST 
    0x5b1: v5b1 = CALLDATASIZE 
    0x5b2: v5b2 = SUB v5b1, v5ae(0x4)
    0x5b4: v5b4 = ADD v5ae(0x4), v5b2
    0x5b8: v5b8 = CALLDATALOAD v5ae(0x4)
    0x5b9: v5b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ce: v5ce = AND v5b9(0xffffffffffffffffffffffffffffffffffffffff), v5b8
    0x5d0: v5d0(0x20) = CONST 
    0x5d2: v5d2(0x24) = ADD v5d0(0x20), v5ae(0x4)
    0x5d8: v5d8 = CALLDATALOAD v5d2(0x24)
    0x5da: v5da(0x20) = CONST 
    0x5dc: v5dc(0x44) = ADD v5da(0x20), v5d2(0x24)
    0x5e2: v5e2 = CALLDATALOAD v5dc(0x44)
    0x5e4: v5e4(0x20) = CONST 
    0x5e6: v5e6(0x64) = ADD v5e4(0x20), v5dc(0x44)
    0x5e9: v5e9 = ADD v5ae(0x4), v5e2
    0x5eb: v5eb = CALLDATALOAD v5e9
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef = ADD v5ed(0x20), v5e9
    0x5f3: v5f3(0x1f) = CONST 
    0x5f5: v5f5 = ADD v5f3(0x1f), v5eb
    0x5f6: v5f6(0x20) = CONST 
    0x5fa: v5fa = DIV v5f5, v5f6(0x20)
    0x5fb: v5fb = MUL v5fa, v5f6(0x20)
    0x5fc: v5fc(0x20) = CONST 
    0x5fe: v5fe = ADD v5fc(0x20), v5fb
    0x5ff: v5ff(0x40) = CONST 
    0x601: v601 = MLOAD v5ff(0x40)
    0x604: v604 = ADD v601, v5fe
    0x605: v605(0x40) = CONST 
    0x607: MSTORE v605(0x40), v604
    0x60f: MSTORE v601, v5eb
    0x610: v610(0x20) = CONST 
    0x612: v612 = ADD v610(0x20), v601
    0x618: CALLDATACOPY v612, v5ef, v5eb
    0x61a: v61a = ADD v612, v5eb
    0x62a: v62a(0x1212) = CONST 
    0x62d: JUMP v62a(0x1212)

    Begin block 0x1212
    prev=[0x5a9], succ=[0x13d4]
    =================================
    0x1213: v1213(0x0) = CONST 
    0x1216: v1216(0x7) = CONST 
    0x1218: v1218(0x0) = CONST 
    0x121a: v121a = CALLER 
    0x121b: v121b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1230: v1230 = AND v121b(0xffffffffffffffffffffffffffffffffffffffff), v121a
    0x1231: v1231(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1246: v1246 = AND v1231(0xffffffffffffffffffffffffffffffffffffffff), v1230
    0x1248: MSTORE v1218(0x0), v1246
    0x1249: v1249(0x20) = CONST 
    0x124b: v124b(0x20) = ADD v1249(0x20), v1218(0x0)
    0x124e: MSTORE v124b(0x20), v1216(0x7)
    0x124f: v124f(0x20) = CONST 
    0x1251: v1251(0x40) = ADD v124f(0x20), v124b(0x20)
    0x1252: v1252(0x0) = CONST 
    0x1254: v1254 = SHA3 v1252(0x0), v1251(0x40)
    0x1255: v1255(0x0) = CONST 
    0x1258: v1258(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126d: v126d = AND v1258(0xffffffffffffffffffffffffffffffffffffffff), v5ce
    0x126e: v126e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1283: v1283 = AND v126e(0xffffffffffffffffffffffffffffffffffffffff), v126d
    0x1285: MSTORE v1255(0x0), v1283
    0x1286: v1286(0x20) = CONST 
    0x1288: v1288(0x20) = ADD v1286(0x20), v1255(0x0)
    0x128b: MSTORE v1288(0x20), v1254
    0x128c: v128c(0x20) = CONST 
    0x128e: v128e(0x40) = ADD v128c(0x20), v1288(0x20)
    0x128f: v128f(0x0) = CONST 
    0x1291: v1291 = SHA3 v128f(0x0), v128e(0x40)
    0x1294: SSTORE v1291, v5d8
    0x1297: v1297(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ac: v12ac = AND v1297(0xffffffffffffffffffffffffffffffffffffffff), v5ce
    0x12ad: v12ad = CALLER 
    0x12ae: v12ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c3: v12c3 = AND v12ae(0xffffffffffffffffffffffffffffffffffffffff), v12ad
    0x12c4: v12c4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x12e6: v12e6(0x40) = CONST 
    0x12e8: v12e8 = MLOAD v12e6(0x40)
    0x12ec: MSTORE v12e8, v5d8
    0x12ed: v12ed(0x20) = CONST 
    0x12ef: v12ef = ADD v12ed(0x20), v12e8
    0x12f3: v12f3(0x40) = CONST 
    0x12f5: v12f5 = MLOAD v12f3(0x40)
    0x12f8: v12f8 = SUB v12ef, v12f5
    0x12fa: LOG3 v12f5, v12f8, v12c4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v12c3, v12ac
    0x12fc: v12fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1311: v1311 = AND v12fc(0xffffffffffffffffffffffffffffffffffffffff), v5ce
    0x1312: v1312(0x8f4ffcb1) = CONST 
    0x1317: v1317 = CALLER 
    0x1319: v1319 = ADDRESS 
    0x131b: v131b(0x40) = CONST 
    0x131d: v131d = MLOAD v131b(0x40)
    0x131f: v131f(0xffffffff) = CONST 
    0x1324: v1324(0x8f4ffcb1) = AND v131f(0xffffffff), v1312(0x8f4ffcb1)
    0x1325: v1325(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1343: v1343(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v1325(0x100000000000000000000000000000000000000000000000000000000), v1324(0x8f4ffcb1)
    0x1345: MSTORE v131d, v1343(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x1346: v1346(0x4) = CONST 
    0x1348: v1348 = ADD v1346(0x4), v131d
    0x134b: v134b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1360: v1360 = AND v134b(0xffffffffffffffffffffffffffffffffffffffff), v1317
    0x1361: v1361(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1376: v1376 = AND v1361(0xffffffffffffffffffffffffffffffffffffffff), v1360
    0x1378: MSTORE v1348, v1376
    0x1379: v1379(0x20) = CONST 
    0x137b: v137b = ADD v1379(0x20), v1348
    0x137e: MSTORE v137b, v5d8
    0x137f: v137f(0x20) = CONST 
    0x1381: v1381 = ADD v137f(0x20), v137b
    0x1383: v1383(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1398: v1398 = AND v1383(0xffffffffffffffffffffffffffffffffffffffff), v1319
    0x1399: v1399(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ae: v13ae = AND v1399(0xffffffffffffffffffffffffffffffffffffffff), v1398
    0x13b0: MSTORE v1381, v13ae
    0x13b1: v13b1(0x20) = CONST 
    0x13b3: v13b3 = ADD v13b1(0x20), v1381
    0x13b5: v13b5(0x20) = CONST 
    0x13b7: v13b7 = ADD v13b5(0x20), v13b3
    0x13ba: v13ba = SUB v13b7, v1348
    0x13bc: MSTORE v13b3, v13ba
    0x13c0: v13c0 = MLOAD v601
    0x13c2: MSTORE v13b7, v13c0
    0x13c3: v13c3(0x20) = CONST 
    0x13c5: v13c5 = ADD v13c3(0x20), v13b7
    0x13c9: v13c9 = MLOAD v601
    0x13cb: v13cb(0x20) = CONST 
    0x13cd: v13cd = ADD v13cb(0x20), v601
    0x13d2: v13d2(0x0) = CONST 
    0x7f32: v7f32(0x13d4) = CONST 
    0x7f52: JUMP v7f32(0x13d4)

    Begin block 0x13d4
    prev=[0x1212, 0x13dd], succ=[0x13dd, 0x13ef]
    =================================
    0x13d4_0x0: v13d4_0 = PHI v13d2(0x0), v13e8
    0x13d7: v13d7 = LT v13d4_0, v13c9
    0x13d8: v13d8 = ISZERO v13d7
    0x13d9: v13d9(0x13ef) = CONST 
    0x13dc: JUMPI v13d9(0x13ef), v13d8

    Begin block 0x13dd
    prev=[0x13d4], succ=[0x13d4]
    =================================
    0x13dd_0x0: v13dd_0 = PHI v13d2(0x0), v13e8
    0x13df: v13df = ADD v13cd, v13dd_0
    0x13e0: v13e0 = MLOAD v13df
    0x13e3: v13e3 = ADD v13c5, v13dd_0
    0x13e4: MSTORE v13e3, v13e0
    0x13e5: v13e5(0x20) = CONST 
    0x13e8: v13e8 = ADD v13dd_0, v13e5(0x20)
    0x13eb: v13eb(0x13d4) = CONST 
    0x13ee: JUMP v13eb(0x13d4)

    Begin block 0x13ef
    prev=[0x13d4], succ=[0x1403, 0x141c]
    =================================
    0x13f8: v13f8 = ADD v13c9, v13c5
    0x13fa: v13fa(0x1f) = CONST 
    0x13fc: v13fc = AND v13fa(0x1f), v13c9
    0x13fe: v13fe = ISZERO v13fc
    0x13ff: v13ff(0x141c) = CONST 
    0x1402: JUMPI v13ff(0x141c), v13fe

    Begin block 0x1403
    prev=[0x13ef], succ=[0x141c]
    =================================
    0x1405: v1405 = SUB v13f8, v13fc
    0x1407: v1407 = MLOAD v1405
    0x1408: v1408(0x1) = CONST 
    0x140b: v140b(0x20) = CONST 
    0x140d: v140d = SUB v140b(0x20), v13fc
    0x140e: v140e(0x100) = CONST 
    0x1411: v1411 = EXP v140e(0x100), v140d
    0x1412: v1412 = SUB v1411, v1408(0x1)
    0x1413: v1413 = NOT v1412
    0x1414: v1414 = AND v1413, v1407
    0x1416: MSTORE v1405, v1414
    0x1417: v1417(0x20) = CONST 
    0x1419: v1419 = ADD v1417(0x20), v1405
    0x8932: v8932(0x141c) = CONST 
    0x8952: JUMP v8932(0x141c)

    Begin block 0x141c
    prev=[0x13ef, 0x1403], succ=[0x143a, 0x143e]
    =================================
    0x141c_0x1: v141c_1 = PHI v13f8, v1419
    0x1425: v1425(0x0) = CONST 
    0x1427: v1427(0x40) = CONST 
    0x1429: v1429 = MLOAD v1427(0x40)
    0x142c: v142c = SUB v141c_1, v1429
    0x142e: v142e(0x0) = CONST 
    0x1432: v1432 = EXTCODESIZE v1311
    0x1433: v1433 = ISZERO v1432
    0x1435: v1435 = ISZERO v1433
    0x1436: v1436(0x143e) = CONST 
    0x1439: JUMPI v1436(0x143e), v1435

    Begin block 0x143a
    prev=[0x141c], succ=[]
    =================================
    0x143a: v143a(0x0) = CONST 
    0x143d: REVERT v143a(0x0), v143a(0x0)

    Begin block 0x143e
    prev=[0x141c], succ=[0x1449, 0x1452]
    =================================
    0x1440: v1440 = GAS 
    0x1441: v1441 = CALL v1440, v1311, v142e(0x0), v1429, v142c, v1429, v1425(0x0)
    0x1442: v1442 = ISZERO v1441
    0x1444: v1444 = ISZERO v1442
    0x1445: v1445(0x1452) = CONST 
    0x1448: JUMPI v1445(0x1452), v1444

    Begin block 0x1449
    prev=[0x143e], succ=[]
    =================================
    0x1449: v1449 = RETURNDATASIZE 
    0x144a: v144a(0x0) = CONST 
    0x144d: RETURNDATACOPY v144a(0x0), v144a(0x0), v1449
    0x144e: v144e = RETURNDATASIZE 
    0x144f: v144f(0x0) = CONST 
    0x1451: REVERT v144f(0x0), v144e

    Begin block 0x1452
    prev=[0x143e], succ=[0x62e]
    =================================
    0x1457: v1457(0x1) = CONST 
    0x1460: JUMP v5ab(0x62e)

    Begin block 0x62e
    prev=[0x1452], succ=[]
    =================================
    0x62f: v62f(0x40) = CONST 
    0x631: v631 = MLOAD v62f(0x40)
    0x634: v634 = ISZERO v1457(0x1)
    0x635: v635 = ISZERO v634
    0x636: v636 = ISZERO v635
    0x637: v637 = ISZERO v636
    0x639: MSTORE v631, v637
    0x63a: v63a(0x20) = CONST 
    0x63c: v63c = ADD v63a(0x20), v631
    0x640: v640(0x40) = CONST 
    0x642: v642 = MLOAD v640(0x40)
    0x645: v645 = SUB v63c, v642
    0x647: RETURN v642, v645

}

function safeMul(uint256,uint256)() public {
    Begin block 0x648
    prev=[], succ=[0x650, 0x654]
    =================================
    0x649: v649 = CALLVALUE 
    0x64b: v64b = ISZERO v649
    0x64c: v64c(0x654) = CONST 
    0x64f: JUMPI v64c(0x654), v64b

    Begin block 0x650
    prev=[0x648], succ=[]
    =================================
    0x650: v650(0x0) = CONST 
    0x653: REVERT v650(0x0), v650(0x0)

    Begin block 0x654
    prev=[0x648], succ=[0x67d]
    =================================
    0x656: v656(0x67d) = CONST 
    0x659: v659(0x4) = CONST 
    0x65c: v65c = CALLDATASIZE 
    0x65d: v65d = SUB v65c, v659(0x4)
    0x65f: v65f = ADD v659(0x4), v65d
    0x663: v663 = CALLDATALOAD v659(0x4)
    0x665: v665(0x20) = CONST 
    0x667: v667(0x24) = ADD v665(0x20), v659(0x4)
    0x66d: v66d = CALLDATALOAD v667(0x24)
    0x66f: v66f(0x20) = CONST 
    0x671: v671(0x44) = ADD v66f(0x20), v667(0x24)
    0x679: v679(0x1461) = CONST 
    0x67c: v67c_0 = CALLPRIVATE v679(0x1461), v66d, v663, v656(0x67d)

    Begin block 0x67d
    prev=[0x654], succ=[]
    =================================
    0x67e: v67e(0x40) = CONST 
    0x680: v680 = MLOAD v67e(0x40)
    0x684: MSTORE v680, v67c_0
    0x685: v685(0x20) = CONST 
    0x687: v687 = ADD v685(0x20), v680
    0x68b: v68b(0x40) = CONST 
    0x68d: v68d = MLOAD v68b(0x40)
    0x690: v690 = SUB v687, v68d
    0x692: RETURN v68d, v690

}

function newOwner()() public {
    Begin block 0x693
    prev=[], succ=[0x69b, 0x69f]
    =================================
    0x694: v694 = CALLVALUE 
    0x696: v696 = ISZERO v694
    0x697: v697(0x69f) = CONST 
    0x69a: JUMPI v697(0x69f), v696

    Begin block 0x69b
    prev=[0x693], succ=[]
    =================================
    0x69b: v69b(0x0) = CONST 
    0x69e: REVERT v69b(0x0), v69b(0x0)

    Begin block 0x69f
    prev=[0x693], succ=[0x1492]
    =================================
    0x6a1: v6a1(0x6a8) = CONST 
    0x6a4: v6a4(0x1492) = CONST 
    0x6a7: JUMP v6a4(0x1492)

    Begin block 0x1492
    prev=[0x69f], succ=[0x6a8]
    =================================
    0x1493: v1493(0x1) = CONST 
    0x1495: v1495(0x0) = CONST 
    0x1498: v1498 = SLOAD v1493(0x1)
    0x149a: v149a(0x100) = CONST 
    0x149d: v149d(0x1) = EXP v149a(0x100), v1495(0x0)
    0x149f: v149f = DIV v1498, v149d(0x1)
    0x14a0: v14a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b5: v14b5 = AND v14a0(0xffffffffffffffffffffffffffffffffffffffff), v149f
    0x14b7: JUMP v6a1(0x6a8)

    Begin block 0x6a8
    prev=[0x1492], succ=[]
    =================================
    0x6a9: v6a9(0x40) = CONST 
    0x6ab: v6ab = MLOAD v6a9(0x40)
    0x6ae: v6ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c3: v6c3 = AND v6ae(0xffffffffffffffffffffffffffffffffffffffff), v14b5
    0x6c4: v6c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d9: v6d9 = AND v6c4(0xffffffffffffffffffffffffffffffffffffffff), v6c3
    0x6db: MSTORE v6ab, v6d9
    0x6dc: v6dc(0x20) = CONST 
    0x6de: v6de = ADD v6dc(0x20), v6ab
    0x6e2: v6e2(0x40) = CONST 
    0x6e4: v6e4 = MLOAD v6e2(0x40)
    0x6e7: v6e7 = SUB v6de, v6e4
    0x6e9: RETURN v6e4, v6e7

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x6ea
    prev=[], succ=[0x6f2, 0x6f6]
    =================================
    0x6eb: v6eb = CALLVALUE 
    0x6ed: v6ed = ISZERO v6eb
    0x6ee: v6ee(0x6f6) = CONST 
    0x6f1: JUMPI v6ee(0x6f6), v6ed

    Begin block 0x6f2
    prev=[0x6ea], succ=[]
    =================================
    0x6f2: v6f2(0x0) = CONST 
    0x6f5: REVERT v6f2(0x0), v6f2(0x0)

    Begin block 0x6f6
    prev=[0x6ea], succ=[0x14b8]
    =================================
    0x6f8: v6f8(0x735) = CONST 
    0x6fb: v6fb(0x4) = CONST 
    0x6fe: v6fe = CALLDATASIZE 
    0x6ff: v6ff = SUB v6fe, v6fb(0x4)
    0x701: v701 = ADD v6fb(0x4), v6ff
    0x705: v705 = CALLDATALOAD v6fb(0x4)
    0x706: v706(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x71b: v71b = AND v706(0xffffffffffffffffffffffffffffffffffffffff), v705
    0x71d: v71d(0x20) = CONST 
    0x71f: v71f(0x24) = ADD v71d(0x20), v6fb(0x4)
    0x725: v725 = CALLDATALOAD v71f(0x24)
    0x727: v727(0x20) = CONST 
    0x729: v729(0x44) = ADD v727(0x20), v71f(0x24)
    0x731: v731(0x14b8) = CONST 
    0x734: JUMP v731(0x14b8)

    Begin block 0x14b8
    prev=[0x6f6], succ=[0x1511, 0x1515]
    =================================
    0x14b9: v14b9(0x0) = CONST 
    0x14bc: v14bc(0x0) = CONST 
    0x14bf: v14bf = SLOAD v14b9(0x0)
    0x14c1: v14c1(0x100) = CONST 
    0x14c4: v14c4(0x1) = EXP v14c1(0x100), v14bc(0x0)
    0x14c6: v14c6 = DIV v14bf, v14c4(0x1)
    0x14c7: v14c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14dc: v14dc = AND v14c7(0xffffffffffffffffffffffffffffffffffffffff), v14c6
    0x14dd: v14dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f2: v14f2 = AND v14dd(0xffffffffffffffffffffffffffffffffffffffff), v14dc
    0x14f3: v14f3 = CALLER 
    0x14f4: v14f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1509: v1509 = AND v14f4(0xffffffffffffffffffffffffffffffffffffffff), v14f3
    0x150a: v150a = EQ v1509, v14f2
    0x150b: v150b = ISZERO v150a
    0x150c: v150c = ISZERO v150b
    0x150d: v150d(0x1515) = CONST 
    0x1510: JUMPI v150d(0x1515), v150c

    Begin block 0x1511
    prev=[0x14b8], succ=[]
    =================================
    0x1511: v1511(0x0) = CONST 
    0x1514: REVERT v1511(0x0), v1511(0x0)

    Begin block 0x1515
    prev=[0x14b8], succ=[0x15d5, 0x15d9]
    =================================
    0x1517: v1517(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152c: v152c = AND v1517(0xffffffffffffffffffffffffffffffffffffffff), v71b
    0x152d: v152d(0xa9059cbb) = CONST 
    0x1532: v1532(0x0) = CONST 
    0x1536: v1536 = SLOAD v1532(0x0)
    0x1538: v1538(0x100) = CONST 
    0x153b: v153b(0x1) = EXP v1538(0x100), v1532(0x0)
    0x153d: v153d = DIV v1536, v153b(0x1)
    0x153e: v153e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1553: v1553 = AND v153e(0xffffffffffffffffffffffffffffffffffffffff), v153d
    0x1555: v1555(0x40) = CONST 
    0x1557: v1557 = MLOAD v1555(0x40)
    0x1559: v1559(0xffffffff) = CONST 
    0x155e: v155e(0xa9059cbb) = AND v1559(0xffffffff), v152d(0xa9059cbb)
    0x155f: v155f(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x157d: v157d(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v155f(0x100000000000000000000000000000000000000000000000000000000), v155e(0xa9059cbb)
    0x157f: MSTORE v1557, v157d(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1580: v1580(0x4) = CONST 
    0x1582: v1582 = ADD v1580(0x4), v1557
    0x1585: v1585(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159a: v159a = AND v1585(0xffffffffffffffffffffffffffffffffffffffff), v1553
    0x159b: v159b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b0: v15b0 = AND v159b(0xffffffffffffffffffffffffffffffffffffffff), v159a
    0x15b2: MSTORE v1582, v15b0
    0x15b3: v15b3(0x20) = CONST 
    0x15b5: v15b5 = ADD v15b3(0x20), v1582
    0x15b8: MSTORE v15b5, v725
    0x15b9: v15b9(0x20) = CONST 
    0x15bb: v15bb = ADD v15b9(0x20), v15b5
    0x15c0: v15c0(0x20) = CONST 
    0x15c2: v15c2(0x40) = CONST 
    0x15c4: v15c4 = MLOAD v15c2(0x40)
    0x15c7: v15c7 = SUB v15bb, v15c4
    0x15c9: v15c9(0x0) = CONST 
    0x15cd: v15cd = EXTCODESIZE v152c
    0x15ce: v15ce = ISZERO v15cd
    0x15d0: v15d0 = ISZERO v15ce
    0x15d1: v15d1(0x15d9) = CONST 
    0x15d4: JUMPI v15d1(0x15d9), v15d0

    Begin block 0x15d5
    prev=[0x1515], succ=[]
    =================================
    0x15d5: v15d5(0x0) = CONST 
    0x15d8: REVERT v15d5(0x0), v15d5(0x0)

    Begin block 0x15d9
    prev=[0x1515], succ=[0x15e4, 0x15ed]
    =================================
    0x15db: v15db = GAS 
    0x15dc: v15dc = CALL v15db, v152c, v15c9(0x0), v15c4, v15c7, v15c4, v15c0(0x20)
    0x15dd: v15dd = ISZERO v15dc
    0x15df: v15df = ISZERO v15dd
    0x15e0: v15e0(0x15ed) = CONST 
    0x15e3: JUMPI v15e0(0x15ed), v15df

    Begin block 0x15e4
    prev=[0x15d9], succ=[]
    =================================
    0x15e4: v15e4 = RETURNDATASIZE 
    0x15e5: v15e5(0x0) = CONST 
    0x15e8: RETURNDATACOPY v15e5(0x0), v15e5(0x0), v15e4
    0x15e9: v15e9 = RETURNDATASIZE 
    0x15ea: v15ea(0x0) = CONST 
    0x15ec: REVERT v15ea(0x0), v15e9

    Begin block 0x15ed
    prev=[0x15d9], succ=[0x15ff, 0x1603]
    =================================
    0x15f2: v15f2(0x40) = CONST 
    0x15f4: v15f4 = MLOAD v15f2(0x40)
    0x15f5: v15f5 = RETURNDATASIZE 
    0x15f6: v15f6(0x20) = CONST 
    0x15f9: v15f9 = LT v15f5, v15f6(0x20)
    0x15fa: v15fa = ISZERO v15f9
    0x15fb: v15fb(0x1603) = CONST 
    0x15fe: JUMPI v15fb(0x1603), v15fa

    Begin block 0x15ff
    prev=[0x15ed], succ=[]
    =================================
    0x15ff: v15ff(0x0) = CONST 
    0x1602: REVERT v15ff(0x0), v15ff(0x0)

    Begin block 0x1603
    prev=[0x15ed], succ=[0x735]
    =================================
    0x1605: v1605 = ADD v15f4, v15f5
    0x1609: v1609 = MLOAD v15f4
    0x160b: v160b(0x20) = CONST 
    0x160d: v160d = ADD v160b(0x20), v15f4
    0x161b: JUMP v6f8(0x735)

    Begin block 0x735
    prev=[0x1603], succ=[]
    =================================
    0x736: v736(0x40) = CONST 
    0x738: v738 = MLOAD v736(0x40)
    0x73b: v73b = ISZERO v1609
    0x73c: v73c = ISZERO v73b
    0x73d: v73d = ISZERO v73c
    0x73e: v73e = ISZERO v73d
    0x740: MSTORE v738, v73e
    0x741: v741(0x20) = CONST 
    0x743: v743 = ADD v741(0x20), v738
    0x747: v747(0x40) = CONST 
    0x749: v749 = MLOAD v747(0x40)
    0x74c: v74c = SUB v743, v749
    0x74e: RETURN v749, v74c

}

function allowance(address,address)() public {
    Begin block 0x74f
    prev=[], succ=[0x757, 0x75b]
    =================================
    0x750: v750 = CALLVALUE 
    0x752: v752 = ISZERO v750
    0x753: v753(0x75b) = CONST 
    0x756: JUMPI v753(0x75b), v752

    Begin block 0x757
    prev=[0x74f], succ=[]
    =================================
    0x757: v757(0x0) = CONST 
    0x75a: REVERT v757(0x0), v757(0x0)

    Begin block 0x75b
    prev=[0x74f], succ=[0x161c]
    =================================
    0x75d: v75d(0x7b0) = CONST 
    0x760: v760(0x4) = CONST 
    0x763: v763 = CALLDATASIZE 
    0x764: v764 = SUB v763, v760(0x4)
    0x766: v766 = ADD v760(0x4), v764
    0x76a: v76a = CALLDATALOAD v760(0x4)
    0x76b: v76b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x780: v780 = AND v76b(0xffffffffffffffffffffffffffffffffffffffff), v76a
    0x782: v782(0x20) = CONST 
    0x784: v784(0x24) = ADD v782(0x20), v760(0x4)
    0x78a: v78a = CALLDATALOAD v784(0x24)
    0x78b: v78b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a0: v7a0 = AND v78b(0xffffffffffffffffffffffffffffffffffffffff), v78a
    0x7a2: v7a2(0x20) = CONST 
    0x7a4: v7a4(0x44) = ADD v7a2(0x20), v784(0x24)
    0x7ac: v7ac(0x161c) = CONST 
    0x7af: JUMP v7ac(0x161c)

    Begin block 0x161c
    prev=[0x75b], succ=[0x7b0]
    =================================
    0x161d: v161d(0x0) = CONST 
    0x161f: v161f(0x7) = CONST 
    0x1621: v1621(0x0) = CONST 
    0x1624: v1624(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1639: v1639 = AND v1624(0xffffffffffffffffffffffffffffffffffffffff), v780
    0x163a: v163a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164f: v164f = AND v163a(0xffffffffffffffffffffffffffffffffffffffff), v1639
    0x1651: MSTORE v1621(0x0), v164f
    0x1652: v1652(0x20) = CONST 
    0x1654: v1654(0x20) = ADD v1652(0x20), v1621(0x0)
    0x1657: MSTORE v1654(0x20), v161f(0x7)
    0x1658: v1658(0x20) = CONST 
    0x165a: v165a(0x40) = ADD v1658(0x20), v1654(0x20)
    0x165b: v165b(0x0) = CONST 
    0x165d: v165d = SHA3 v165b(0x0), v165a(0x40)
    0x165e: v165e(0x0) = CONST 
    0x1661: v1661(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1676: v1676 = AND v1661(0xffffffffffffffffffffffffffffffffffffffff), v7a0
    0x1677: v1677(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168c: v168c = AND v1677(0xffffffffffffffffffffffffffffffffffffffff), v1676
    0x168e: MSTORE v165e(0x0), v168c
    0x168f: v168f(0x20) = CONST 
    0x1691: v1691(0x20) = ADD v168f(0x20), v165e(0x0)
    0x1694: MSTORE v1691(0x20), v165d
    0x1695: v1695(0x20) = CONST 
    0x1697: v1697(0x40) = ADD v1695(0x20), v1691(0x20)
    0x1698: v1698(0x0) = CONST 
    0x169a: v169a = SHA3 v1698(0x0), v1697(0x40)
    0x169b: v169b = SLOAD v169a
    0x16a2: JUMP v75d(0x7b0)

    Begin block 0x7b0
    prev=[0x161c], succ=[]
    =================================
    0x7b1: v7b1(0x40) = CONST 
    0x7b3: v7b3 = MLOAD v7b1(0x40)
    0x7b7: MSTORE v7b3, v169b
    0x7b8: v7b8(0x20) = CONST 
    0x7ba: v7ba = ADD v7b8(0x20), v7b3
    0x7be: v7be(0x40) = CONST 
    0x7c0: v7c0 = MLOAD v7be(0x40)
    0x7c3: v7c3 = SUB v7ba, v7c0
    0x7c5: RETURN v7c0, v7c3

}

function safeAdd(uint256,uint256)() public {
    Begin block 0x7c6
    prev=[], succ=[0x7ce, 0x7d2]
    =================================
    0x7c7: v7c7 = CALLVALUE 
    0x7c9: v7c9 = ISZERO v7c7
    0x7ca: v7ca(0x7d2) = CONST 
    0x7cd: JUMPI v7ca(0x7d2), v7c9

    Begin block 0x7ce
    prev=[0x7c6], succ=[]
    =================================
    0x7ce: v7ce(0x0) = CONST 
    0x7d1: REVERT v7ce(0x0), v7ce(0x0)

    Begin block 0x7d2
    prev=[0x7c6], succ=[0x7fb]
    =================================
    0x7d4: v7d4(0x7fb) = CONST 
    0x7d7: v7d7(0x4) = CONST 
    0x7da: v7da = CALLDATASIZE 
    0x7db: v7db = SUB v7da, v7d7(0x4)
    0x7dd: v7dd = ADD v7d7(0x4), v7db
    0x7e1: v7e1 = CALLDATALOAD v7d7(0x4)
    0x7e3: v7e3(0x20) = CONST 
    0x7e5: v7e5(0x24) = ADD v7e3(0x20), v7d7(0x4)
    0x7eb: v7eb = CALLDATALOAD v7e5(0x24)
    0x7ed: v7ed(0x20) = CONST 
    0x7ef: v7ef(0x44) = ADD v7ed(0x20), v7e5(0x24)
    0x7f7: v7f7(0x16a3) = CONST 
    0x7fa: v7fa_0 = CALLPRIVATE v7f7(0x16a3), v7eb, v7e1, v7d4(0x7fb)

    Begin block 0x7fb
    prev=[0x7d2], succ=[]
    =================================
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x802: MSTORE v7fe, v7fa_0
    0x803: v803(0x20) = CONST 
    0x805: v805 = ADD v803(0x20), v7fe
    0x809: v809(0x40) = CONST 
    0x80b: v80b = MLOAD v809(0x40)
    0x80e: v80e = SUB v805, v80b
    0x810: RETURN v80b, v80e

}

function transferOwnership(address)() public {
    Begin block 0x811
    prev=[], succ=[0x819, 0x81d]
    =================================
    0x812: v812 = CALLVALUE 
    0x814: v814 = ISZERO v812
    0x815: v815(0x81d) = CONST 
    0x818: JUMPI v815(0x81d), v814

    Begin block 0x819
    prev=[0x811], succ=[]
    =================================
    0x819: v819(0x0) = CONST 
    0x81c: REVERT v819(0x0), v819(0x0)

    Begin block 0x81d
    prev=[0x811], succ=[0x16bf]
    =================================
    0x81f: v81f(0x852) = CONST 
    0x822: v822(0x4) = CONST 
    0x825: v825 = CALLDATASIZE 
    0x826: v826 = SUB v825, v822(0x4)
    0x828: v828 = ADD v822(0x4), v826
    0x82c: v82c = CALLDATALOAD v822(0x4)
    0x82d: v82d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x842: v842 = AND v82d(0xffffffffffffffffffffffffffffffffffffffff), v82c
    0x844: v844(0x20) = CONST 
    0x846: v846(0x24) = ADD v844(0x20), v822(0x4)
    0x84e: v84e(0x16bf) = CONST 
    0x851: JUMP v84e(0x16bf)

    Begin block 0x16bf
    prev=[0x81d], succ=[0x1716, 0x171a]
    =================================
    0x16c0: v16c0(0x0) = CONST 
    0x16c4: v16c4 = SLOAD v16c0(0x0)
    0x16c6: v16c6(0x100) = CONST 
    0x16c9: v16c9(0x1) = EXP v16c6(0x100), v16c0(0x0)
    0x16cb: v16cb = DIV v16c4, v16c9(0x1)
    0x16cc: v16cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e1: v16e1 = AND v16cc(0xffffffffffffffffffffffffffffffffffffffff), v16cb
    0x16e2: v16e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f7: v16f7 = AND v16e2(0xffffffffffffffffffffffffffffffffffffffff), v16e1
    0x16f8: v16f8 = CALLER 
    0x16f9: v16f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170e: v170e = AND v16f9(0xffffffffffffffffffffffffffffffffffffffff), v16f8
    0x170f: v170f = EQ v170e, v16f7
    0x1710: v1710 = ISZERO v170f
    0x1711: v1711 = ISZERO v1710
    0x1712: v1712(0x171a) = CONST 
    0x1715: JUMPI v1712(0x171a), v1711

    Begin block 0x1716
    prev=[0x16bf], succ=[]
    =================================
    0x1716: v1716(0x0) = CONST 
    0x1719: REVERT v1716(0x0), v1716(0x0)

    Begin block 0x171a
    prev=[0x16bf], succ=[0x852]
    =================================
    0x171c: v171c(0x1) = CONST 
    0x171e: v171e(0x0) = CONST 
    0x1720: v1720(0x100) = CONST 
    0x1723: v1723(0x1) = EXP v1720(0x100), v171e(0x0)
    0x1725: v1725 = SLOAD v171c(0x1)
    0x1727: v1727(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173c: v173c(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1727(0xffffffffffffffffffffffffffffffffffffffff), v1723(0x1)
    0x173d: v173d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v173c(0xffffffffffffffffffffffffffffffffffffffff)
    0x173e: v173e = AND v173d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1725
    0x1741: v1741(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1756: v1756 = AND v1741(0xffffffffffffffffffffffffffffffffffffffff), v842
    0x1757: v1757 = MUL v1756, v1723(0x1)
    0x1758: v1758 = OR v1757, v173e
    0x175a: SSTORE v171c(0x1), v1758
    0x175d: JUMP v81f(0x852)

    Begin block 0x852
    prev=[0x171a], succ=[]
    =================================
    0x853: STOP 

}

function 0x854(v854arg0) private {
    Begin block 0x854
    prev=[], succ=[0x8a4, 0x126c4]
    =================================
    0x855: v855(0x3) = CONST 
    0x858: v858 = SLOAD v855(0x3)
    0x859: v859(0x1) = CONST 
    0x85c: v85c(0x1) = CONST 
    0x85e: v85e = AND v85c(0x1), v858
    0x85f: v85f = ISZERO v85e
    0x860: v860(0x100) = CONST 
    0x863: v863 = MUL v860(0x100), v85f
    0x864: v864 = SUB v863, v859(0x1)
    0x865: v865 = AND v864, v858
    0x866: v866(0x2) = CONST 
    0x869: v869 = DIV v865, v866(0x2)
    0x86b: v86b(0x1f) = CONST 
    0x86d: v86d = ADD v86b(0x1f), v869
    0x86e: v86e(0x20) = CONST 
    0x872: v872 = DIV v86d, v86e(0x20)
    0x873: v873 = MUL v872, v86e(0x20)
    0x874: v874(0x20) = CONST 
    0x876: v876 = ADD v874(0x20), v873
    0x877: v877(0x40) = CONST 
    0x879: v879 = MLOAD v877(0x40)
    0x87c: v87c = ADD v879, v876
    0x87d: v87d(0x40) = CONST 
    0x87f: MSTORE v87d(0x40), v87c
    0x886: MSTORE v879, v869
    0x887: v887(0x20) = CONST 
    0x889: v889 = ADD v887(0x20), v879
    0x88c: v88c = SLOAD v855(0x3)
    0x88d: v88d(0x1) = CONST 
    0x890: v890(0x1) = CONST 
    0x892: v892 = AND v890(0x1), v88c
    0x893: v893 = ISZERO v892
    0x894: v894(0x100) = CONST 
    0x897: v897 = MUL v894(0x100), v893
    0x898: v898 = SUB v897, v88d(0x1)
    0x899: v899 = AND v898, v88c
    0x89a: v89a(0x2) = CONST 
    0x89d: v89d = DIV v899, v89a(0x2)
    0x89f: v89f = ISZERO v89d
    0x8a0: v8a0(0x126c4) = CONST 
    0x8a3: JUMPI v8a0(0x126c4), v89f

    Begin block 0x8a4
    prev=[0x854], succ=[0x8ac, 0x8bf]
    =================================
    0x8a5: v8a5(0x1f) = CONST 
    0x8a7: v8a7 = LT v8a5(0x1f), v89d
    0x8a8: v8a8(0x8bf) = CONST 
    0x8ab: JUMPI v8a8(0x8bf), v8a7

    Begin block 0x8ac
    prev=[0x8a4], succ=[0x126eb]
    =================================
    0x8ac: v8ac(0x100) = CONST 
    0x8b1: v8b1 = SLOAD v855(0x3)
    0x8b2: v8b2 = DIV v8b1, v8ac(0x100)
    0x8b3: v8b3 = MUL v8b2, v8ac(0x100)
    0x8b5: MSTORE v889, v8b3
    0x8b7: v8b7(0x20) = CONST 
    0x8b9: v8b9 = ADD v8b7(0x20), v889
    0x8bb: v8bb(0x126eb) = CONST 
    0x8be: JUMP v8bb(0x126eb)

    Begin block 0x126eb
    prev=[0x8ac], succ=[]
    =================================
    0x126f2: RETURNPRIVATE v854arg0, v879, v854arg0

    Begin block 0x8bf
    prev=[0x8a4], succ=[0x8cd]
    =================================
    0x8c1: v8c1 = ADD v889, v89d
    0x8c4: v8c4(0x0) = CONST 
    0x8c6: MSTORE v8c4(0x0), v855(0x3)
    0x8c7: v8c7(0x20) = CONST 
    0x8c9: v8c9(0x0) = CONST 
    0x8cb: v8cb = SHA3 v8c9(0x0), v8c7(0x20)
    0x5732: v5732(0x8cd) = CONST 
    0x5752: JUMP v5732(0x8cd)

    Begin block 0x8cd
    prev=[0x8bf, 0x8cd], succ=[0x8cd, 0x8e1]
    =================================
    0x8cd_0x0: v8cd_0 = PHI v889, v8d9
    0x8cd_0x1: v8cd_1 = PHI v8cb, v8d5
    0x8cf: v8cf = SLOAD v8cd_1
    0x8d1: MSTORE v8cd_0, v8cf
    0x8d3: v8d3(0x1) = CONST 
    0x8d5: v8d5 = ADD v8d3(0x1), v8cd_1
    0x8d7: v8d7(0x20) = CONST 
    0x8d9: v8d9 = ADD v8d7(0x20), v8cd_0
    0x8dc: v8dc = GT v8c1, v8d9
    0x8dd: v8dd(0x8cd) = CONST 
    0x8e0: JUMPI v8dd(0x8cd), v8dc

    Begin block 0x8e1
    prev=[0x8cd], succ=[0x12760]
    =================================
    0x8e3: v8e3 = SUB v8d9, v8c1
    0x8e4: v8e4(0x1f) = CONST 
    0x8e6: v8e6 = AND v8e4(0x1f), v8e3
    0x8e8: v8e8 = ADD v8c1, v8e6
    0x6132: v6132(0x12760) = CONST 
    0x6152: JUMP v6132(0x12760)

    Begin block 0x12760
    prev=[0x8e1], succ=[]
    =================================
    0x12767: RETURNPRIVATE v854arg0, v879, v854arg0

    Begin block 0x126c4
    prev=[0x854], succ=[]
    =================================
    0x126cb: RETURNPRIVATE v854arg0, v879, v854arg0

}

function 0xcd2(vcd2arg0, vcd2arg1) private {
    Begin block 0xcd2
    prev=[], succ=[0xd29, 0xd2d]
    =================================
    0xcd3: vcd3(0x0) = CONST 
    0xcd7: vcd7 = SLOAD vcd3(0x0)
    0xcd9: vcd9(0x100) = CONST 
    0xcdc: vcdc(0x1) = EXP vcd9(0x100), vcd3(0x0)
    0xcde: vcde = DIV vcd7, vcdc(0x1)
    0xcdf: vcdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf4: vcf4 = AND vcdf(0xffffffffffffffffffffffffffffffffffffffff), vcde
    0xcf5: vcf5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0a: vd0a = AND vcf5(0xffffffffffffffffffffffffffffffffffffffff), vcf4
    0xd0b: vd0b = CALLER 
    0xd0c: vd0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd21: vd21 = AND vd0c(0xffffffffffffffffffffffffffffffffffffffff), vd0b
    0xd22: vd22 = EQ vd21, vd0a
    0xd23: vd23 = ISZERO vd22
    0xd24: vd24 = ISZERO vd23
    0xd25: vd25(0xd2d) = CONST 
    0xd28: JUMPI vd25(0xd2d), vd24

    Begin block 0xd29
    prev=[0xcd2], succ=[]
    =================================
    0xd29: vd29(0x0) = CONST 
    0xd2c: REVERT vd29(0x0), vd29(0x0)

    Begin block 0xd2d
    prev=[0xcd2], succ=[0xd8b, 0xd94]
    =================================
    0xd2e: vd2e(0x0) = CONST 
    0xd32: vd32 = SLOAD vd2e(0x0)
    0xd34: vd34(0x100) = CONST 
    0xd37: vd37(0x1) = EXP vd34(0x100), vd2e(0x0)
    0xd39: vd39 = DIV vd32, vd37(0x1)
    0xd3a: vd3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4f: vd4f = AND vd3a(0xffffffffffffffffffffffffffffffffffffffff), vd39
    0xd50: vd50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd65: vd65 = AND vd50(0xffffffffffffffffffffffffffffffffffffffff), vd4f
    0xd66: vd66(0x8fc) = CONST 
    0xd6c: vd6c = ISZERO vcd2arg0
    0xd6d: vd6d = MUL vd6c, vd66(0x8fc)
    0xd6f: vd6f(0x40) = CONST 
    0xd71: vd71 = MLOAD vd6f(0x40)
    0xd72: vd72(0x0) = CONST 
    0xd74: vd74(0x40) = CONST 
    0xd76: vd76 = MLOAD vd74(0x40)
    0xd79: vd79 = SUB vd71, vd76
    0xd7e: vd7e = CALL vd6d, vd65, vcd2arg0, vd76, vd79, vd76, vd72(0x0)
    0xd84: vd84 = ISZERO vd7e
    0xd86: vd86 = ISZERO vd84
    0xd87: vd87(0xd94) = CONST 
    0xd8a: JUMPI vd87(0xd94), vd86

    Begin block 0xd8b
    prev=[0xd2d], succ=[]
    =================================
    0xd8b: vd8b = RETURNDATASIZE 
    0xd8c: vd8c(0x0) = CONST 
    0xd8f: RETURNDATACOPY vd8c(0x0), vd8c(0x0), vd8b
    0xd90: vd90 = RETURNDATASIZE 
    0xd91: vd91(0x0) = CONST 
    0xd93: REVERT vd91(0x0), vd90

    Begin block 0xd94
    prev=[0xd2d], succ=[]
    =================================
    0xd97: RETURNPRIVATE vcd2arg1

}

function 0xfab(vfabarg0) private {
    Begin block 0xfab
    prev=[], succ=[0xffb, 0x12712]
    =================================
    0xfac: vfac(0x2) = CONST 
    0xfaf: vfaf = SLOAD vfac(0x2)
    0xfb0: vfb0(0x1) = CONST 
    0xfb3: vfb3(0x1) = CONST 
    0xfb5: vfb5 = AND vfb3(0x1), vfaf
    0xfb6: vfb6 = ISZERO vfb5
    0xfb7: vfb7(0x100) = CONST 
    0xfba: vfba = MUL vfb7(0x100), vfb6
    0xfbb: vfbb = SUB vfba, vfb0(0x1)
    0xfbc: vfbc = AND vfbb, vfaf
    0xfbd: vfbd(0x2) = CONST 
    0xfc0: vfc0 = DIV vfbc, vfbd(0x2)
    0xfc2: vfc2(0x1f) = CONST 
    0xfc4: vfc4 = ADD vfc2(0x1f), vfc0
    0xfc5: vfc5(0x20) = CONST 
    0xfc9: vfc9 = DIV vfc4, vfc5(0x20)
    0xfca: vfca = MUL vfc9, vfc5(0x20)
    0xfcb: vfcb(0x20) = CONST 
    0xfcd: vfcd = ADD vfcb(0x20), vfca
    0xfce: vfce(0x40) = CONST 
    0xfd0: vfd0 = MLOAD vfce(0x40)
    0xfd3: vfd3 = ADD vfd0, vfcd
    0xfd4: vfd4(0x40) = CONST 
    0xfd6: MSTORE vfd4(0x40), vfd3
    0xfdd: MSTORE vfd0, vfc0
    0xfde: vfde(0x20) = CONST 
    0xfe0: vfe0 = ADD vfde(0x20), vfd0
    0xfe3: vfe3 = SLOAD vfac(0x2)
    0xfe4: vfe4(0x1) = CONST 
    0xfe7: vfe7(0x1) = CONST 
    0xfe9: vfe9 = AND vfe7(0x1), vfe3
    0xfea: vfea = ISZERO vfe9
    0xfeb: vfeb(0x100) = CONST 
    0xfee: vfee = MUL vfeb(0x100), vfea
    0xfef: vfef = SUB vfee, vfe4(0x1)
    0xff0: vff0 = AND vfef, vfe3
    0xff1: vff1(0x2) = CONST 
    0xff4: vff4 = DIV vff0, vff1(0x2)
    0xff6: vff6 = ISZERO vff4
    0xff7: vff7(0x12712) = CONST 
    0xffa: JUMPI vff7(0x12712), vff6

    Begin block 0xffb
    prev=[0xfab], succ=[0x1003, 0x1016]
    =================================
    0xffc: vffc(0x1f) = CONST 
    0xffe: vffe = LT vffc(0x1f), vff4
    0xfff: vfff(0x1016) = CONST 
    0x1002: JUMPI vfff(0x1016), vffe

    Begin block 0x1003
    prev=[0xffb], succ=[0x12739]
    =================================
    0x1003: v1003(0x100) = CONST 
    0x1008: v1008 = SLOAD vfac(0x2)
    0x1009: v1009 = DIV v1008, v1003(0x100)
    0x100a: v100a = MUL v1009, v1003(0x100)
    0x100c: MSTORE vfe0, v100a
    0x100e: v100e(0x20) = CONST 
    0x1010: v1010 = ADD v100e(0x20), vfe0
    0x1012: v1012(0x12739) = CONST 
    0x1015: JUMP v1012(0x12739)

    Begin block 0x12739
    prev=[0x1003], succ=[]
    =================================
    0x12740: RETURNPRIVATE vfabarg0, vfd0, vfabarg0

    Begin block 0x1016
    prev=[0xffb], succ=[0x1024]
    =================================
    0x1018: v1018 = ADD vfe0, vff4
    0x101b: v101b(0x0) = CONST 
    0x101d: MSTORE v101b(0x0), vfac(0x2)
    0x101e: v101e(0x20) = CONST 
    0x1020: v1020(0x0) = CONST 
    0x1022: v1022 = SHA3 v1020(0x0), v101e(0x20)
    0x6b32: v6b32(0x1024) = CONST 
    0x6b52: JUMP v6b32(0x1024)

    Begin block 0x1024
    prev=[0x1016, 0x1024], succ=[0x1024, 0x1038]
    =================================
    0x1024_0x0: v1024_0 = PHI vfe0, v1030
    0x1024_0x1: v1024_1 = PHI v1022, v102c
    0x1026: v1026 = SLOAD v1024_1
    0x1028: MSTORE v1024_0, v1026
    0x102a: v102a(0x1) = CONST 
    0x102c: v102c = ADD v102a(0x1), v1024_1
    0x102e: v102e(0x20) = CONST 
    0x1030: v1030 = ADD v102e(0x20), v1024_0
    0x1033: v1033 = GT v1018, v1030
    0x1034: v1034(0x1024) = CONST 
    0x1037: JUMPI v1034(0x1024), v1033

    Begin block 0x1038
    prev=[0x1024], succ=[0x12787]
    =================================
    0x103a: v103a = SUB v1030, v1018
    0x103b: v103b(0x1f) = CONST 
    0x103d: v103d = AND v103b(0x1f), v103a
    0x103f: v103f = ADD v1018, v103d
    0x7532: v7532(0x12787) = CONST 
    0x7552: JUMP v7532(0x12787)

    Begin block 0x12787
    prev=[0x1038], succ=[]
    =================================
    0x1278e: RETURNPRIVATE vfabarg0, vfd0, vfabarg0

    Begin block 0x12712
    prev=[0xfab], succ=[]
    =================================
    0x12719: RETURNPRIVATE vfabarg0, vfd0, vfabarg0

}

