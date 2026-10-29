// ---- Gigahorse recovered facts ----
// Contract: b05_contract_005
// Public functions (23):
//   BASE_DURATION()  [0x11997dc6]
//   DEVELOPER_FEE_FRAC_BOT()  [0xe338a490]
//   DEVELOPER_FEE_FRAC_TOP()  [0x5ed75366]
//   DIVIDEND_FUND_FRAC_BOT()  [0xb74e825e]
//   DIVIDEND_FUND_FRAC_TOP()  [0xd90025d1]
//   DURATION_DECREASE_PER_ETHER()  [0xf141d076]
//   MINIMUM_DURATION()  [0x2d28e89d]
//   MIN_LEADER_FRAC_BOT()  [0xfd4c5c9f]
//   MIN_LEADER_FRAC_TOP()  [0x3f6ea2a8]
//   NEXT_POT_FRAC_BOT()  [0xa681f7f]
//   NEXT_POT_FRAC_TOP()  [0x9af28b65]
//   bid()  [0x1998aeef]
//   deadline()  [0x29dcb0cf]
//   dividendFund()  [0x1a06008a]
//   dividendShares(address)  [0xfc9774c1]
//   earnings(address)  [0x543fd313]
//   fallback()  [0x00000000]
//   leader()  [0x40eedabb]
//   pot()  [0x4ba2363a]
//   round()  [0x146ca531]
//   totalDividendShares()  [0xc64fa2e4]
//   withdrawDividends()  [0x2e92abdd]
//   withdrawEarnings()  [0xb73c6ce9]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (2):
//   withdrawDividends() guarded by 0x2
//   withdrawEarnings() guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x23390]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x14d90: v14d90(0x23390) = CONST 
    0x14db0: JUMPI v14d90(0x23390), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x23d90]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa681f7f) = CONST 
    0x3c: v3c = EQ v37(0xa681f7f), v35
    0x15790: v15790(0x23d90) = CONST 
    0x157b0: JUMPI v15790(0x23d90), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x24790]
    =================================
    0x42: v42(0x11997dc6) = CONST 
    0x47: v47 = EQ v42(0x11997dc6), v35
    0x16190: v16190(0x24790) = CONST 
    0x161b0: JUMPI v16190(0x24790), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x25190]
    =================================
    0x4d: v4d(0x146ca531) = CONST 
    0x52: v52 = EQ v4d(0x146ca531), v35
    0x16b90: v16b90(0x25190) = CONST 
    0x16bb0: JUMPI v16b90(0x25190), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x25b90]
    =================================
    0x58: v58(0x1998aeef) = CONST 
    0x5d: v5d = EQ v58(0x1998aeef), v35
    0x17590: v17590(0x25b90) = CONST 
    0x175b0: JUMPI v17590(0x25b90), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x26590]
    =================================
    0x63: v63(0x1a06008a) = CONST 
    0x68: v68 = EQ v63(0x1a06008a), v35
    0x17f90: v17f90(0x26590) = CONST 
    0x17fb0: JUMPI v17f90(0x26590), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x26f90]
    =================================
    0x6e: v6e(0x29dcb0cf) = CONST 
    0x73: v73 = EQ v6e(0x29dcb0cf), v35
    0x18990: v18990(0x26f90) = CONST 
    0x189b0: JUMPI v18990(0x26f90), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x27990]
    =================================
    0x79: v79(0x2d28e89d) = CONST 
    0x7e: v7e = EQ v79(0x2d28e89d), v35
    0x19390: v19390(0x27990) = CONST 
    0x193b0: JUMPI v19390(0x27990), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x28390]
    =================================
    0x84: v84(0x2e92abdd) = CONST 
    0x89: v89 = EQ v84(0x2e92abdd), v35
    0x19d90: v19d90(0x28390) = CONST 
    0x19db0: JUMPI v19d90(0x28390), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x28d90]
    =================================
    0x8f: v8f(0x3f6ea2a8) = CONST 
    0x94: v94 = EQ v8f(0x3f6ea2a8), v35
    0x1a790: v1a790(0x28d90) = CONST 
    0x1a7b0: JUMPI v1a790(0x28d90), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x29790]
    =================================
    0x9a: v9a(0x40eedabb) = CONST 
    0x9f: v9f = EQ v9a(0x40eedabb), v35
    0x1b190: v1b190(0x29790) = CONST 
    0x1b1b0: JUMPI v1b190(0x29790), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2a190]
    =================================
    0xa5: va5(0x4ba2363a) = CONST 
    0xaa: vaa = EQ va5(0x4ba2363a), v35
    0x1bb90: v1bb90(0x2a190) = CONST 
    0x1bbb0: JUMPI v1bb90(0x2a190), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2ab90]
    =================================
    0xb0: vb0(0x543fd313) = CONST 
    0xb5: vb5 = EQ vb0(0x543fd313), v35
    0x1c590: v1c590(0x2ab90) = CONST 
    0x1c5b0: JUMPI v1c590(0x2ab90), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2b590]
    =================================
    0xbb: vbb(0x5ed75366) = CONST 
    0xc0: vc0 = EQ vbb(0x5ed75366), v35
    0x1cf90: v1cf90(0x2b590) = CONST 
    0x1cfb0: JUMPI v1cf90(0x2b590), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2bf90]
    =================================
    0xc6: vc6(0x9af28b65) = CONST 
    0xcb: vcb = EQ vc6(0x9af28b65), v35
    0x1d990: v1d990(0x2bf90) = CONST 
    0x1d9b0: JUMPI v1d990(0x2bf90), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2c990]
    =================================
    0xd1: vd1(0xb73c6ce9) = CONST 
    0xd6: vd6 = EQ vd1(0xb73c6ce9), v35
    0x1e390: v1e390(0x2c990) = CONST 
    0x1e3b0: JUMPI v1e390(0x2c990), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2d390]
    =================================
    0xdc: vdc(0xb74e825e) = CONST 
    0xe1: ve1 = EQ vdc(0xb74e825e), v35
    0x1ed90: v1ed90(0x2d390) = CONST 
    0x1edb0: JUMPI v1ed90(0x2d390), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2dd90]
    =================================
    0xe7: ve7(0xc64fa2e4) = CONST 
    0xec: vec = EQ ve7(0xc64fa2e4), v35
    0x1f790: v1f790(0x2dd90) = CONST 
    0x1f7b0: JUMPI v1f790(0x2dd90), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2e790]
    =================================
    0xf2: vf2(0xd90025d1) = CONST 
    0xf7: vf7 = EQ vf2(0xd90025d1), v35
    0x20190: v20190(0x2e790) = CONST 
    0x201b0: JUMPI v20190(0x2e790), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2f190]
    =================================
    0xfd: vfd(0xe338a490) = CONST 
    0x102: v102 = EQ vfd(0xe338a490), v35
    0x20b90: v20b90(0x2f190) = CONST 
    0x20bb0: JUMPI v20b90(0x2f190), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2fb90]
    =================================
    0x108: v108(0xf141d076) = CONST 
    0x10d: v10d = EQ v108(0xf141d076), v35
    0x21590: v21590(0x2fb90) = CONST 
    0x215b0: JUMPI v21590(0x2fb90), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x30590]
    =================================
    0x113: v113(0xfc9774c1) = CONST 
    0x118: v118 = EQ v113(0xfc9774c1), v35
    0x21f90: v21f90(0x30590) = CONST 
    0x21fb0: JUMPI v21f90(0x30590), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x23390, 0x30f90]
    =================================
    0x11e: v11e(0xfd4c5c9f) = CONST 
    0x123: v123 = EQ v11e(0xfd4c5c9f), v35
    0x22990: v22990(0x30f90) = CONST 
    0x229b0: JUMPI v22990(0x30f90), v123

    Begin block 0x23390
    prev=[0x0, 0x11d], succ=[]
    =================================
    0x233b0: v233b0(0x128) = CONST 
    0x233d0: CALLPRIVATE v233b0(0x128)

    Begin block 0x30f90
    prev=[0x11d], succ=[]
    =================================
    0x30fb0: v30fb0(0x4b7) = CONST 
    0x30fd0: CALLPRIVATE v30fb0(0x4b7)

    Begin block 0x30590
    prev=[0x112], succ=[]
    =================================
    0x305b0: v305b0(0x46a) = CONST 
    0x305d0: CALLPRIVATE v305b0(0x46a)

    Begin block 0x2fb90
    prev=[0x107], succ=[]
    =================================
    0x2fbb0: v2fbb0(0x441) = CONST 
    0x2fbd0: CALLPRIVATE v2fbb0(0x441)

    Begin block 0x2f190
    prev=[0xfc], succ=[]
    =================================
    0x2f1b0: v2f1b0(0x418) = CONST 
    0x2f1d0: CALLPRIVATE v2f1b0(0x418)

    Begin block 0x2e790
    prev=[0xf1], succ=[]
    =================================
    0x2e7b0: v2e7b0(0x3ef) = CONST 
    0x2e7d0: CALLPRIVATE v2e7b0(0x3ef)

    Begin block 0x2dd90
    prev=[0xe6], succ=[]
    =================================
    0x2ddb0: v2ddb0(0x3c6) = CONST 
    0x2ddd0: CALLPRIVATE v2ddb0(0x3c6)

    Begin block 0x2d390
    prev=[0xdb], succ=[]
    =================================
    0x2d3b0: v2d3b0(0x39d) = CONST 
    0x2d3d0: CALLPRIVATE v2d3b0(0x39d)

    Begin block 0x2c990
    prev=[0xd0], succ=[]
    =================================
    0x2c9b0: v2c9b0(0x388) = CONST 
    0x2c9d0: CALLPRIVATE v2c9b0(0x388)

    Begin block 0x2bf90
    prev=[0xc5], succ=[]
    =================================
    0x2bfb0: v2bfb0(0x35f) = CONST 
    0x2bfd0: CALLPRIVATE v2bfb0(0x35f)

    Begin block 0x2b590
    prev=[0xba], succ=[]
    =================================
    0x2b5b0: v2b5b0(0x336) = CONST 
    0x2b5d0: CALLPRIVATE v2b5b0(0x336)

    Begin block 0x2ab90
    prev=[0xaf], succ=[]
    =================================
    0x2abb0: v2abb0(0x2e9) = CONST 
    0x2abd0: CALLPRIVATE v2abb0(0x2e9)

    Begin block 0x2a190
    prev=[0xa4], succ=[]
    =================================
    0x2a1b0: v2a1b0(0x2c0) = CONST 
    0x2a1d0: CALLPRIVATE v2a1b0(0x2c0)

    Begin block 0x29790
    prev=[0x99], succ=[]
    =================================
    0x297b0: v297b0(0x26b) = CONST 
    0x297d0: CALLPRIVATE v297b0(0x26b)

    Begin block 0x28d90
    prev=[0x8e], succ=[]
    =================================
    0x28db0: v28db0(0x242) = CONST 
    0x28dd0: CALLPRIVATE v28db0(0x242)

    Begin block 0x28390
    prev=[0x83], succ=[]
    =================================
    0x283b0: v283b0(0x22d) = CONST 
    0x283d0: CALLPRIVATE v283b0(0x22d)

    Begin block 0x27990
    prev=[0x78], succ=[]
    =================================
    0x279b0: v279b0(0x204) = CONST 
    0x279d0: CALLPRIVATE v279b0(0x204)

    Begin block 0x26f90
    prev=[0x6d], succ=[]
    =================================
    0x26fb0: v26fb0(0x1db) = CONST 
    0x26fd0: CALLPRIVATE v26fb0(0x1db)

    Begin block 0x26590
    prev=[0x62], succ=[]
    =================================
    0x265b0: v265b0(0x1b2) = CONST 
    0x265d0: CALLPRIVATE v265b0(0x1b2)

    Begin block 0x25b90
    prev=[0x57], succ=[]
    =================================
    0x25bb0: v25bb0(0x1a8) = CONST 
    0x25bd0: CALLPRIVATE v25bb0(0x1a8)

    Begin block 0x25190
    prev=[0x4c], succ=[]
    =================================
    0x251b0: v251b0(0x17f) = CONST 
    0x251d0: CALLPRIVATE v251b0(0x17f)

    Begin block 0x24790
    prev=[0x41], succ=[]
    =================================
    0x247b0: v247b0(0x156) = CONST 
    0x247d0: CALLPRIVATE v247b0(0x156)

    Begin block 0x23d90
    prev=[0xd], succ=[]
    =================================
    0x23db0: v23db0(0x12d) = CONST 
    0x23dd0: CALLPRIVATE v23db0(0x12d)

}

function fallback()() public {
    Begin block 0x128
    prev=[], succ=[]
    =================================
    0x129: v129(0x0) = CONST 
    0x12c: REVERT v129(0x0), v129(0x0)

}

function NEXT_POT_FRAC_BOT()() public {
    Begin block 0x12d
    prev=[], succ=[0x134, 0x138]
    =================================
    0x12e: v12e = CALLVALUE 
    0x12f: v12f = ISZERO v12e
    0x130: v130(0x138) = CONST 
    0x133: JUMPI v130(0x138), v12f

    Begin block 0x134
    prev=[0x12d], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

    Begin block 0x138
    prev=[0x12d], succ=[0x4e0]
    =================================
    0x139: v139(0x140) = CONST 
    0x13c: v13c(0x4e0) = CONST 
    0x13f: JUMP v13c(0x4e0)

    Begin block 0x4e0
    prev=[0x138], succ=[0x140]
    =================================
    0x4e1: v4e1(0x2) = CONST 
    0x4e4: JUMP v139(0x140)

    Begin block 0x140
    prev=[0x4e0], succ=[]
    =================================
    0x141: v141(0x40) = CONST 
    0x143: v143 = MLOAD v141(0x40)
    0x147: MSTORE v143, v4e1(0x2)
    0x148: v148(0x20) = CONST 
    0x14a: v14a = ADD v148(0x20), v143
    0x14e: v14e(0x40) = CONST 
    0x150: v150 = MLOAD v14e(0x40)
    0x153: v153 = SUB v14a, v150
    0x155: RETURN v150, v153

}

function 0x1435(v1435arg0, v1435arg1, v1435arg2) private {
    Begin block 0x1435
    prev=[], succ=[0x1442, 0x144a]
    =================================
    0x1436: v1436(0x0) = CONST 
    0x1439: v1439(0x0) = CONST 
    0x143c: v143c = EQ v1435arg1, v1439(0x0)
    0x143d: v143d = ISZERO v143c
    0x143e: v143e(0x144a) = CONST 
    0x1441: JUMPI v143e(0x144a), v143d

    Begin block 0x1442
    prev=[0x1435], succ=[0xa664]
    =================================
    0x1442: v1442(0x0) = CONST 
    0x1446: v1446(0xa664) = CONST 
    0x1449: JUMP v1446(0xa664)

    Begin block 0xa664
    prev=[0x1442], succ=[]
    =================================
    0xa66a: RETURNPRIVATE v1435arg2, v1442(0x0)

    Begin block 0x144a
    prev=[0x1435], succ=[0x145a, 0x145b]
    =================================
    0x144d: v144d = MUL v1435arg1, v1435arg0
    0x1454: v1454 = ISZERO v1435arg1
    0x1455: v1455 = ISZERO v1454
    0x1456: v1456(0x145b) = CONST 
    0x1459: JUMPI v1456(0x145b), v1455

    Begin block 0x145a
    prev=[0x144a], succ=[]
    =================================
    0x145a: THROW 

    Begin block 0x145b
    prev=[0x144a], succ=[0x1464, 0x1465]
    =================================
    0x145c: v145c = DIV v144d, v1435arg1
    0x145d: v145d = EQ v145c, v1435arg0
    0x145e: v145e = ISZERO v145d
    0x145f: v145f = ISZERO v145e
    0x1460: v1460(0x1465) = CONST 
    0x1463: JUMPI v1460(0x1465), v145f

    Begin block 0x1464
    prev=[0x145b], succ=[]
    =================================
    0x1464: THROW 

    Begin block 0x1465
    prev=[0x145b], succ=[0xa6b2]
    =================================
    0x48ee: v48ee(0xa6b2) = CONST 
    0x490e: JUMP v48ee(0xa6b2)

    Begin block 0xa6b2
    prev=[0x1465], succ=[]
    =================================
    0xa6b8: RETURNPRIVATE v1435arg2, v144d

}

function 0x1470(v1470arg0, v1470arg1, v1470arg2) private {
    Begin block 0x1470
    prev=[], succ=[0x147d, 0x147e]
    =================================
    0x1471: v1471(0x0) = CONST 
    0x1477: v1477 = ISZERO v1470arg0
    0x1478: v1478 = ISZERO v1477
    0x1479: v1479(0x147e) = CONST 
    0x147c: JUMPI v1479(0x147e), v1478

    Begin block 0x147d
    prev=[0x1470], succ=[]
    =================================
    0x147d: THROW 

    Begin block 0x147e
    prev=[0x1470], succ=[]
    =================================
    0x147f: v147f = DIV v1470arg1, v1470arg0
    0x148a: RETURNPRIVATE v1470arg2, v147f

}

function 0x148b(v148barg0, v148barg1, v148barg2) private {
    Begin block 0x148b
    prev=[], succ=[0x1498, 0x1499]
    =================================
    0x148c: v148c(0x0) = CONST 
    0x1490: v1490 = GT v148barg0, v148barg1
    0x1491: v1491 = ISZERO v1490
    0x1492: v1492 = ISZERO v1491
    0x1493: v1493 = ISZERO v1492
    0x1494: v1494(0x1499) = CONST 
    0x1497: JUMPI v1494(0x1499), v1493

    Begin block 0x1498
    prev=[0x148b], succ=[]
    =================================
    0x1498: THROW 

    Begin block 0x1499
    prev=[0x148b], succ=[]
    =================================
    0x149c: v149c = SUB v148barg1, v148barg0
    0x14a3: RETURNPRIVATE v148barg2, v149c

}

function 0x14a4(v14a4arg0, v14a4arg1, v14a4arg2) private {
    Begin block 0x14a4
    prev=[], succ=[0x14b7, 0x14b8]
    =================================
    0x14a5: v14a5(0x0) = CONST 
    0x14aa: v14aa = ADD v14a4arg1, v14a4arg0
    0x14af: v14af = LT v14aa, v14a4arg1
    0x14b0: v14b0 = ISZERO v14af
    0x14b1: v14b1 = ISZERO v14b0
    0x14b2: v14b2 = ISZERO v14b1
    0x14b3: v14b3(0x14b8) = CONST 
    0x14b6: JUMPI v14b3(0x14b8), v14b2

    Begin block 0x14b7
    prev=[0x14a4], succ=[]
    =================================
    0x14b7: THROW 

    Begin block 0x14b8
    prev=[0x14a4], succ=[]
    =================================
    0x14c1: RETURNPRIVATE v14a4arg2, v14aa

}

function 0x14c2(v14c2arg0) private {
    Begin block 0x14c2
    prev=[], succ=[0x14e7]
    =================================
    0x14c3: v14c3(0x0) = CONST 
    0x14c6: v14c6(0x0) = CONST 
    0x14c8: v14c8(0x14f7) = CONST 
    0x14cb: v14cb(0x14e7) = CONST 
    0x14ce: v14ce(0xde0b6b3a7640000) = CONST 
    0x14d7: v14d7(0x6) = CONST 
    0x14d9: v14d9 = SLOAD v14d7(0x6)
    0x14da: v14da(0x1470) = CONST 
    0x14e0: v14e0(0xffffffff) = CONST 
    0x14e5: v14e5(0x1470) = AND v14e0(0xffffffff), v14da(0x1470)
    0x14e6: v14e6_0 = CALLPRIVATE v14e5(0x1470), v14ce(0xde0b6b3a7640000), v14d9, v14cb(0x14e7)

    Begin block 0x14e7
    prev=[0x14c2], succ=[0x14f7]
    =================================
    0x14e8: v14e8(0x78) = CONST 
    0x14ea: v14ea(0x1435) = CONST 
    0x14f0: v14f0(0xffffffff) = CONST 
    0x14f5: v14f5(0x1435) = AND v14f0(0xffffffff), v14ea(0x1435)
    0x14f6: v14f6_0 = CALLPRIVATE v14f5(0x1435), v14e6_0, v14e8(0x78), v14c8(0x14f7)

    Begin block 0x14f7
    prev=[0x14e7], succ=[0x1511]
    =================================
    0x14fa: v14fa(0x1518) = CONST 
    0x14fd: v14fd(0x1511) = CONST 
    0x1501: v1501(0x708) = CONST 
    0x1504: v1504(0x14a4) = CONST 
    0x150a: v150a(0xffffffff) = CONST 
    0x150f: v150f(0x14a4) = AND v150a(0xffffffff), v1504(0x14a4)
    0x1510: v1510_0 = CALLPRIVATE v150f(0x14a4), v14f6_0, v1501(0x708), v14fd(0x1511)

    Begin block 0x1511
    prev=[0x14f7], succ=[0x1518, 0x1521]
    =================================
    0x1512: v1512 = GT v1510_0, v14fa(0x1518)
    0x1513: v1513 = ISZERO v1512
    0x1514: v1514(0x1521) = CONST 
    0x1517: JUMPI v1514(0x1521), v1513

    Begin block 0x1518
    prev=[0x1511], succ=[0x1539]
    =================================
    0x1518: v1518(0x708) = CONST 
    0x151d: v151d(0x1539) = CONST 
    0x1520: JUMP v151d(0x1539)

    Begin block 0x1539
    prev=[0x1518, 0x1536], succ=[0x154c]
    =================================
    0x1539_0x0: v1539_0 = PHI v1518(0x708), v1535_0
    0x153a: v153a(0x154c) = CONST 
    0x153e: v153e = TIMESTAMP 
    0x153f: v153f(0x14a4) = CONST 
    0x1545: v1545(0xffffffff) = CONST 
    0x154a: v154a(0x14a4) = AND v1545(0xffffffff), v153f(0x14a4)
    0x154b: v154b_0 = CALLPRIVATE v154a(0x14a4), v1539_0, v153e, v153a(0x154c)

    Begin block 0x154c
    prev=[0x1539], succ=[]
    =================================
    0x1552: RETURNPRIVATE v14c2arg0, v154b_0

    Begin block 0x1521
    prev=[0x1511], succ=[0x1536]
    =================================
    0x1522: v1522(0x1536) = CONST 
    0x1526: v1526(0x1518) = CONST 
    0x1529: v1529(0x148b) = CONST 
    0x152f: v152f(0xffffffff) = CONST 
    0x1534: v1534(0x148b) = AND v152f(0xffffffff), v1529(0x148b)
    0x1535: v1535_0 = CALLPRIVATE v1534(0x148b), v14f6_0, v1526(0x1518), v1522(0x1536)

    Begin block 0x1536
    prev=[0x1521], succ=[0x1539]
    =================================
    0x52ee: v52ee(0x1539) = CONST 
    0x530e: JUMP v52ee(0x1539)

}

function BASE_DURATION()() public {
    Begin block 0x156
    prev=[], succ=[0x15d, 0x161]
    =================================
    0x157: v157 = CALLVALUE 
    0x158: v158 = ISZERO v157
    0x159: v159(0x161) = CONST 
    0x15c: JUMPI v159(0x161), v158

    Begin block 0x15d
    prev=[0x156], succ=[]
    =================================
    0x15d: v15d(0x0) = CONST 
    0x160: REVERT v15d(0x0), v15d(0x0)

    Begin block 0x161
    prev=[0x156], succ=[0x4e5]
    =================================
    0x162: v162(0x169) = CONST 
    0x165: v165(0x4e5) = CONST 
    0x168: JUMP v165(0x4e5)

    Begin block 0x4e5
    prev=[0x161], succ=[0x169]
    =================================
    0x4e6: v4e6(0x1518) = CONST 
    0x4ea: JUMP v162(0x169)

    Begin block 0x169
    prev=[0x4e5], succ=[]
    =================================
    0x16a: v16a(0x40) = CONST 
    0x16c: v16c = MLOAD v16a(0x40)
    0x170: MSTORE v16c, v4e6(0x1518)
    0x171: v171(0x20) = CONST 
    0x173: v173 = ADD v171(0x20), v16c
    0x177: v177(0x40) = CONST 
    0x179: v179 = MLOAD v177(0x40)
    0x17c: v17c = SUB v173, v179
    0x17e: RETURN v179, v17c

}

function round()() public {
    Begin block 0x17f
    prev=[], succ=[0x186, 0x18a]
    =================================
    0x180: v180 = CALLVALUE 
    0x181: v181 = ISZERO v180
    0x182: v182(0x18a) = CONST 
    0x185: JUMPI v182(0x18a), v181

    Begin block 0x186
    prev=[0x17f], succ=[]
    =================================
    0x186: v186(0x0) = CONST 
    0x189: REVERT v186(0x0), v186(0x0)

    Begin block 0x18a
    prev=[0x17f], succ=[0x4eb]
    =================================
    0x18b: v18b(0x192) = CONST 
    0x18e: v18e(0x4eb) = CONST 
    0x191: JUMP v18e(0x4eb)

    Begin block 0x4eb
    prev=[0x18a], succ=[0x192]
    =================================
    0x4ec: v4ec(0x5) = CONST 
    0x4ee: v4ee = SLOAD v4ec(0x5)
    0x4f0: JUMP v18b(0x192)

    Begin block 0x192
    prev=[0x4eb], succ=[]
    =================================
    0x193: v193(0x40) = CONST 
    0x195: v195 = MLOAD v193(0x40)
    0x199: MSTORE v195, v4ee
    0x19a: v19a(0x20) = CONST 
    0x19c: v19c = ADD v19a(0x20), v195
    0x1a0: v1a0(0x40) = CONST 
    0x1a2: v1a2 = MLOAD v1a0(0x40)
    0x1a5: v1a5 = SUB v19c, v1a2
    0x1a7: RETURN v1a2, v1a5

}

function bid()() public {
    Begin block 0x1a8
    prev=[], succ=[0x1b0]
    =================================
    0x1a9: v1a9(0x1b0) = CONST 
    0x1ac: v1ac(0x4f1) = CONST 
    0x1af: CALLPRIVATE v1ac(0x4f1), v1a9(0x1b0)

    Begin block 0x1b0
    prev=[0x1a8], succ=[]
    =================================
    0x1b1: STOP 

}

function dividendFund()() public {
    Begin block 0x1b2
    prev=[], succ=[0x1b9, 0x1bd]
    =================================
    0x1b3: v1b3 = CALLVALUE 
    0x1b4: v1b4 = ISZERO v1b3
    0x1b5: v1b5(0x1bd) = CONST 
    0x1b8: JUMPI v1b5(0x1bd), v1b4

    Begin block 0x1b9
    prev=[0x1b2], succ=[]
    =================================
    0x1b9: v1b9(0x0) = CONST 
    0x1bc: REVERT v1b9(0x0), v1b9(0x0)

    Begin block 0x1bd
    prev=[0x1b2], succ=[0xc2d]
    =================================
    0x1be: v1be(0x1c5) = CONST 
    0x1c1: v1c1(0xc2d) = CONST 
    0x1c4: JUMP v1c1(0xc2d)

    Begin block 0xc2d
    prev=[0x1bd], succ=[0x1c5]
    =================================
    0xc2e: vc2e(0x4) = CONST 
    0xc30: vc30 = SLOAD vc2e(0x4)
    0xc32: JUMP v1be(0x1c5)

    Begin block 0x1c5
    prev=[0xc2d], succ=[]
    =================================
    0x1c6: v1c6(0x40) = CONST 
    0x1c8: v1c8 = MLOAD v1c6(0x40)
    0x1cc: MSTORE v1c8, vc30
    0x1cd: v1cd(0x20) = CONST 
    0x1cf: v1cf = ADD v1cd(0x20), v1c8
    0x1d3: v1d3(0x40) = CONST 
    0x1d5: v1d5 = MLOAD v1d3(0x40)
    0x1d8: v1d8 = SUB v1cf, v1d5
    0x1da: RETURN v1d5, v1d8

}

function deadline()() public {
    Begin block 0x1db
    prev=[], succ=[0x1e2, 0x1e6]
    =================================
    0x1dc: v1dc = CALLVALUE 
    0x1dd: v1dd = ISZERO v1dc
    0x1de: v1de(0x1e6) = CONST 
    0x1e1: JUMPI v1de(0x1e6), v1dd

    Begin block 0x1e2
    prev=[0x1db], succ=[]
    =================================
    0x1e2: v1e2(0x0) = CONST 
    0x1e5: REVERT v1e2(0x0), v1e2(0x0)

    Begin block 0x1e6
    prev=[0x1db], succ=[0xc33]
    =================================
    0x1e7: v1e7(0x1ee) = CONST 
    0x1ea: v1ea(0xc33) = CONST 
    0x1ed: JUMP v1ea(0xc33)

    Begin block 0xc33
    prev=[0x1e6], succ=[0x1ee]
    =================================
    0xc34: vc34(0x8) = CONST 
    0xc36: vc36 = SLOAD vc34(0x8)
    0xc38: JUMP v1e7(0x1ee)

    Begin block 0x1ee
    prev=[0xc33], succ=[]
    =================================
    0x1ef: v1ef(0x40) = CONST 
    0x1f1: v1f1 = MLOAD v1ef(0x40)
    0x1f5: MSTORE v1f1, vc36
    0x1f6: v1f6(0x20) = CONST 
    0x1f8: v1f8 = ADD v1f6(0x20), v1f1
    0x1fc: v1fc(0x40) = CONST 
    0x1fe: v1fe = MLOAD v1fc(0x40)
    0x201: v201 = SUB v1f8, v1fe
    0x203: RETURN v1fe, v201

}

function MINIMUM_DURATION()() public {
    Begin block 0x204
    prev=[], succ=[0x20b, 0x20f]
    =================================
    0x205: v205 = CALLVALUE 
    0x206: v206 = ISZERO v205
    0x207: v207(0x20f) = CONST 
    0x20a: JUMPI v207(0x20f), v206

    Begin block 0x20b
    prev=[0x204], succ=[]
    =================================
    0x20b: v20b(0x0) = CONST 
    0x20e: REVERT v20b(0x0), v20b(0x0)

    Begin block 0x20f
    prev=[0x204], succ=[0xc39]
    =================================
    0x210: v210(0x217) = CONST 
    0x213: v213(0xc39) = CONST 
    0x216: JUMP v213(0xc39)

    Begin block 0xc39
    prev=[0x20f], succ=[0x217]
    =================================
    0xc3a: vc3a(0x708) = CONST 
    0xc3e: JUMP v210(0x217)

    Begin block 0x217
    prev=[0xc39], succ=[]
    =================================
    0x218: v218(0x40) = CONST 
    0x21a: v21a = MLOAD v218(0x40)
    0x21e: MSTORE v21a, vc3a(0x708)
    0x21f: v21f(0x20) = CONST 
    0x221: v221 = ADD v21f(0x20), v21a
    0x225: v225(0x40) = CONST 
    0x227: v227 = MLOAD v225(0x40)
    0x22a: v22a = SUB v221, v227
    0x22c: RETURN v227, v22a

}

function withdrawDividends()() public {
    Begin block 0x22d
    prev=[], succ=[0x234, 0x238]
    =================================
    0x22e: v22e = CALLVALUE 
    0x22f: v22f = ISZERO v22e
    0x230: v230(0x238) = CONST 
    0x233: JUMPI v230(0x238), v22f

    Begin block 0x234
    prev=[0x22d], succ=[]
    =================================
    0x234: v234(0x0) = CONST 
    0x237: REVERT v234(0x0), v234(0x0)

    Begin block 0x238
    prev=[0x22d], succ=[0xc3f]
    =================================
    0x239: v239(0x240) = CONST 
    0x23c: v23c(0xc3f) = CONST 
    0x23f: JUMP v23c(0xc3f)

    Begin block 0xc3f
    prev=[0x238], succ=[0xc8c, 0xc90]
    =================================
    0xc40: vc40(0x0) = CONST 
    0xc43: vc43(0x0) = CONST 
    0xc45: vc45(0x2) = CONST 
    0xc47: vc47(0x0) = CONST 
    0xc49: vc49 = CALLER 
    0xc4a: vc4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5f: vc5f = AND vc4a(0xffffffffffffffffffffffffffffffffffffffff), vc49
    0xc60: vc60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc75: vc75 = AND vc60(0xffffffffffffffffffffffffffffffffffffffff), vc5f
    0xc77: MSTORE vc47(0x0), vc75
    0xc78: vc78(0x20) = CONST 
    0xc7a: vc7a(0x20) = ADD vc78(0x20), vc47(0x0)
    0xc7d: MSTORE vc7a(0x20), vc45(0x2)
    0xc7e: vc7e(0x20) = CONST 
    0xc80: vc80(0x40) = ADD vc7e(0x20), vc7a(0x20)
    0xc81: vc81(0x0) = CONST 
    0xc83: vc83 = SHA3 vc81(0x0), vc80(0x40)
    0xc84: vc84 = SLOAD vc83
    0xc85: vc85 = GT vc84, vc43(0x0)
    0xc86: vc86 = ISZERO vc85
    0xc87: vc87 = ISZERO vc86
    0xc88: vc88(0xc90) = CONST 
    0xc8b: JUMPI vc88(0xc90), vc87

    Begin block 0xc8c
    prev=[0xc3f], succ=[]
    =================================
    0xc8c: vc8c(0x0) = CONST 
    0xc8f: REVERT vc8c(0x0), vc8c(0x0)

    Begin block 0xc90
    prev=[0xc3f], succ=[0xcdf, 0xce0]
    =================================
    0xc91: vc91(0x2) = CONST 
    0xc93: vc93(0x0) = CONST 
    0xc95: vc95 = CALLER 
    0xc96: vc96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcab: vcab = AND vc96(0xffffffffffffffffffffffffffffffffffffffff), vc95
    0xcac: vcac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc1: vcc1 = AND vcac(0xffffffffffffffffffffffffffffffffffffffff), vcab
    0xcc3: MSTORE vc93(0x0), vcc1
    0xcc4: vcc4(0x20) = CONST 
    0xcc6: vcc6(0x20) = ADD vcc4(0x20), vc93(0x0)
    0xcc9: MSTORE vcc6(0x20), vc91(0x2)
    0xcca: vcca(0x20) = CONST 
    0xccc: vccc(0x40) = ADD vcca(0x20), vcc6(0x20)
    0xccd: vccd(0x0) = CONST 
    0xccf: vccf = SHA3 vccd(0x0), vccc(0x40)
    0xcd0: vcd0 = SLOAD vccf
    0xcd3: vcd3(0x3) = CONST 
    0xcd5: vcd5 = SLOAD vcd3(0x3)
    0xcd7: vcd7 = GT vcd0, vcd5
    0xcd8: vcd8 = ISZERO vcd7
    0xcd9: vcd9 = ISZERO vcd8
    0xcda: vcda = ISZERO vcd9
    0xcdb: vcdb(0xce0) = CONST 
    0xcde: JUMPI vcdb(0xce0), vcda

    Begin block 0xcdf
    prev=[0xc90], succ=[]
    =================================
    0xcdf: THROW 

    Begin block 0xce0
    prev=[0xc90], succ=[0xcfb]
    =================================
    0xce1: vce1(0xd09) = CONST 
    0xce4: vce4(0x3) = CONST 
    0xce6: vce6 = SLOAD vce4(0x3)
    0xce7: vce7(0xcfb) = CONST 
    0xceb: vceb(0x4) = CONST 
    0xced: vced = SLOAD vceb(0x4)
    0xcee: vcee(0x1435) = CONST 
    0xcf4: vcf4(0xffffffff) = CONST 
    0xcf9: vcf9(0x1435) = AND vcf4(0xffffffff), vcee(0x1435)
    0xcfa: vcfa_0 = CALLPRIVATE vcf9(0x1435), vcd0, vced, vce7(0xcfb)

    Begin block 0xcfb
    prev=[0xce0], succ=[0xd09]
    =================================
    0xcfc: vcfc(0x1470) = CONST 
    0xd02: vd02(0xffffffff) = CONST 
    0xd07: vd07(0x1470) = AND vd02(0xffffffff), vcfc(0x1470)
    0xd08: vd08_0 = CALLPRIVATE vd07(0x1470), vce6, vcfa_0, vce1(0xd09)

    Begin block 0xd09
    prev=[0xcfb], succ=[0xd2d, 0xd2e]
    =================================
    0xd0c: vd0c = ADDRESS 
    0xd0d: vd0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd22: vd22 = AND vd0d(0xffffffffffffffffffffffffffffffffffffffff), vd0c
    0xd23: vd23 = BALANCE vd22
    0xd25: vd25 = GT vd08_0, vd23
    0xd26: vd26 = ISZERO vd25
    0xd27: vd27 = ISZERO vd26
    0xd28: vd28 = ISZERO vd27
    0xd29: vd29(0xd2e) = CONST 
    0xd2c: JUMPI vd29(0xd2e), vd28

    Begin block 0xd2d
    prev=[0xd09], succ=[]
    =================================
    0xd2d: THROW 

    Begin block 0xd2e
    prev=[0xd09], succ=[0xd88]
    =================================
    0xd2f: vd2f(0x0) = CONST 
    0xd31: vd31(0x2) = CONST 
    0xd33: vd33(0x0) = CONST 
    0xd35: vd35 = CALLER 
    0xd36: vd36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4b: vd4b = AND vd36(0xffffffffffffffffffffffffffffffffffffffff), vd35
    0xd4c: vd4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd61: vd61 = AND vd4c(0xffffffffffffffffffffffffffffffffffffffff), vd4b
    0xd63: MSTORE vd33(0x0), vd61
    0xd64: vd64(0x20) = CONST 
    0xd66: vd66(0x20) = ADD vd64(0x20), vd33(0x0)
    0xd69: MSTORE vd66(0x20), vd31(0x2)
    0xd6a: vd6a(0x20) = CONST 
    0xd6c: vd6c(0x40) = ADD vd6a(0x20), vd66(0x20)
    0xd6d: vd6d(0x0) = CONST 
    0xd6f: vd6f = SHA3 vd6d(0x0), vd6c(0x40)
    0xd72: SSTORE vd6f, vd2f(0x0)
    0xd74: vd74(0xd88) = CONST 
    0xd78: vd78(0x3) = CONST 
    0xd7a: vd7a = SLOAD vd78(0x3)
    0xd7b: vd7b(0x148b) = CONST 
    0xd81: vd81(0xffffffff) = CONST 
    0xd86: vd86(0x148b) = AND vd81(0xffffffff), vd7b(0x148b)
    0xd87: vd87_0 = CALLPRIVATE vd86(0x148b), vcd0, vd7a, vd74(0xd88)

    Begin block 0xd88
    prev=[0xd2e], succ=[0xda3]
    =================================
    0xd89: vd89(0x3) = CONST 
    0xd8d: SSTORE vd89(0x3), vd87_0
    0xd8f: vd8f(0xda3) = CONST 
    0xd93: vd93(0x4) = CONST 
    0xd95: vd95 = SLOAD vd93(0x4)
    0xd96: vd96(0x148b) = CONST 
    0xd9c: vd9c(0xffffffff) = CONST 
    0xda1: vda1(0x148b) = AND vd9c(0xffffffff), vd96(0x148b)
    0xda2: vda2_0 = CALLPRIVATE vda1(0x148b), vd08_0, vd95, vd8f(0xda3)

    Begin block 0xda3
    prev=[0xd88], succ=[0xde5, 0xde9]
    =================================
    0xda4: vda4(0x4) = CONST 
    0xda8: SSTORE vda4(0x4), vda2_0
    0xdaa: vdaa = CALLER 
    0xdab: vdab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc0: vdc0 = AND vdab(0xffffffffffffffffffffffffffffffffffffffff), vdaa
    0xdc1: vdc1(0x8fc) = CONST 
    0xdc7: vdc7 = ISZERO vd08_0
    0xdc8: vdc8 = MUL vdc7, vdc1(0x8fc)
    0xdca: vdca(0x40) = CONST 
    0xdcc: vdcc = MLOAD vdca(0x40)
    0xdcd: vdcd(0x0) = CONST 
    0xdcf: vdcf(0x40) = CONST 
    0xdd1: vdd1 = MLOAD vdcf(0x40)
    0xdd4: vdd4 = SUB vdcc, vdd1
    0xdd9: vdd9 = CALL vdc8, vdc0, vd08_0, vdd1, vdd4, vdd1, vdcd(0x0)
    0xddf: vddf = ISZERO vdd9
    0xde0: vde0 = ISZERO vddf
    0xde1: vde1(0xde9) = CONST 
    0xde4: JUMPI vde1(0xde9), vde0

    Begin block 0xde5
    prev=[0xda3], succ=[]
    =================================
    0xde5: vde5(0x0) = CONST 
    0xde8: REVERT vde5(0x0), vde5(0x0)

    Begin block 0xde9
    prev=[0xda3], succ=[0x240]
    =================================
    0xdea: vdea(0xcce21eda251c851dfe62c325d090fc0ad5c64a451311792b95157a0cc3fa199d) = CONST 
    0xe0b: ve0b = TIMESTAMP 
    0xe0c: ve0c = CALLER 
    0xe0f: ve0f(0x3) = CONST 
    0xe11: ve11 = SLOAD ve0f(0x3)
    0xe12: ve12(0x4) = CONST 
    0xe14: ve14 = SLOAD ve12(0x4)
    0xe15: ve15(0x40) = CONST 
    0xe17: ve17 = MLOAD ve15(0x40)
    0xe1b: MSTORE ve17, ve0b
    0xe1c: ve1c(0x20) = CONST 
    0xe1e: ve1e = ADD ve1c(0x20), ve17
    0xe20: ve20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe35: ve35 = AND ve20(0xffffffffffffffffffffffffffffffffffffffff), ve0c
    0xe36: ve36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4b: ve4b = AND ve36(0xffffffffffffffffffffffffffffffffffffffff), ve35
    0xe4d: MSTORE ve1e, ve4b
    0xe4e: ve4e(0x20) = CONST 
    0xe50: ve50 = ADD ve4e(0x20), ve1e
    0xe53: MSTORE ve50, vcd0
    0xe54: ve54(0x20) = CONST 
    0xe56: ve56 = ADD ve54(0x20), ve50
    0xe59: MSTORE ve56, vd08_0
    0xe5a: ve5a(0x20) = CONST 
    0xe5c: ve5c = ADD ve5a(0x20), ve56
    0xe5f: MSTORE ve5c, ve11
    0xe60: ve60(0x20) = CONST 
    0xe62: ve62 = ADD ve60(0x20), ve5c
    0xe65: MSTORE ve62, ve14
    0xe66: ve66(0x20) = CONST 
    0xe68: ve68 = ADD ve66(0x20), ve62
    0xe71: ve71(0x40) = CONST 
    0xe73: ve73 = MLOAD ve71(0x40)
    0xe76: ve76 = SUB ve68, ve73
    0xe78: LOG1 ve73, ve76, vdea(0xcce21eda251c851dfe62c325d090fc0ad5c64a451311792b95157a0cc3fa199d)
    0xe7b: JUMP v239(0x240)

    Begin block 0x240
    prev=[0xde9], succ=[]
    =================================
    0x241: STOP 

}

function MIN_LEADER_FRAC_TOP()() public {
    Begin block 0x242
    prev=[], succ=[0x249, 0x24d]
    =================================
    0x243: v243 = CALLVALUE 
    0x244: v244 = ISZERO v243
    0x245: v245(0x24d) = CONST 
    0x248: JUMPI v245(0x24d), v244

    Begin block 0x249
    prev=[0x242], succ=[]
    =================================
    0x249: v249(0x0) = CONST 
    0x24c: REVERT v249(0x0), v249(0x0)

    Begin block 0x24d
    prev=[0x242], succ=[0xe7c]
    =================================
    0x24e: v24e(0x255) = CONST 
    0x251: v251(0xe7c) = CONST 
    0x254: JUMP v251(0xe7c)

    Begin block 0xe7c
    prev=[0x24d], succ=[0x255]
    =================================
    0xe7d: ve7d(0x5) = CONST 
    0xe80: JUMP v24e(0x255)

    Begin block 0x255
    prev=[0xe7c], succ=[]
    =================================
    0x256: v256(0x40) = CONST 
    0x258: v258 = MLOAD v256(0x40)
    0x25c: MSTORE v258, ve7d(0x5)
    0x25d: v25d(0x20) = CONST 
    0x25f: v25f = ADD v25d(0x20), v258
    0x263: v263(0x40) = CONST 
    0x265: v265 = MLOAD v263(0x40)
    0x268: v268 = SUB v25f, v265
    0x26a: RETURN v265, v268

}

function leader()() public {
    Begin block 0x26b
    prev=[], succ=[0x272, 0x276]
    =================================
    0x26c: v26c = CALLVALUE 
    0x26d: v26d = ISZERO v26c
    0x26e: v26e(0x276) = CONST 
    0x271: JUMPI v26e(0x276), v26d

    Begin block 0x272
    prev=[0x26b], succ=[]
    =================================
    0x272: v272(0x0) = CONST 
    0x275: REVERT v272(0x0), v272(0x0)

    Begin block 0x276
    prev=[0x26b], succ=[0xe81]
    =================================
    0x277: v277(0x27e) = CONST 
    0x27a: v27a(0xe81) = CONST 
    0x27d: JUMP v27a(0xe81)

    Begin block 0xe81
    prev=[0x276], succ=[0x27e]
    =================================
    0xe82: ve82(0x7) = CONST 
    0xe84: ve84(0x0) = CONST 
    0xe87: ve87 = SLOAD ve82(0x7)
    0xe89: ve89(0x100) = CONST 
    0xe8c: ve8c(0x1) = EXP ve89(0x100), ve84(0x0)
    0xe8e: ve8e = DIV ve87, ve8c(0x1)
    0xe8f: ve8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea4: vea4 = AND ve8f(0xffffffffffffffffffffffffffffffffffffffff), ve8e
    0xea6: JUMP v277(0x27e)

    Begin block 0x27e
    prev=[0xe81], succ=[]
    =================================
    0x27f: v27f(0x40) = CONST 
    0x281: v281 = MLOAD v27f(0x40)
    0x284: v284(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x299: v299 = AND v284(0xffffffffffffffffffffffffffffffffffffffff), vea4
    0x29a: v29a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2af: v2af = AND v29a(0xffffffffffffffffffffffffffffffffffffffff), v299
    0x2b1: MSTORE v281, v2af
    0x2b2: v2b2(0x20) = CONST 
    0x2b4: v2b4 = ADD v2b2(0x20), v281
    0x2b8: v2b8(0x40) = CONST 
    0x2ba: v2ba = MLOAD v2b8(0x40)
    0x2bd: v2bd = SUB v2b4, v2ba
    0x2bf: RETURN v2ba, v2bd

}

function pot()() public {
    Begin block 0x2c0
    prev=[], succ=[0x2c7, 0x2cb]
    =================================
    0x2c1: v2c1 = CALLVALUE 
    0x2c2: v2c2 = ISZERO v2c1
    0x2c3: v2c3(0x2cb) = CONST 
    0x2c6: JUMPI v2c3(0x2cb), v2c2

    Begin block 0x2c7
    prev=[0x2c0], succ=[]
    =================================
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: REVERT v2c7(0x0), v2c7(0x0)

    Begin block 0x2cb
    prev=[0x2c0], succ=[0xea7]
    =================================
    0x2cc: v2cc(0x2d3) = CONST 
    0x2cf: v2cf(0xea7) = CONST 
    0x2d2: JUMP v2cf(0xea7)

    Begin block 0xea7
    prev=[0x2cb], succ=[0x2d3]
    =================================
    0xea8: vea8(0x6) = CONST 
    0xeaa: veaa = SLOAD vea8(0x6)
    0xeac: JUMP v2cc(0x2d3)

    Begin block 0x2d3
    prev=[0xea7], succ=[]
    =================================
    0x2d4: v2d4(0x40) = CONST 
    0x2d6: v2d6 = MLOAD v2d4(0x40)
    0x2da: MSTORE v2d6, veaa
    0x2db: v2db(0x20) = CONST 
    0x2dd: v2dd = ADD v2db(0x20), v2d6
    0x2e1: v2e1(0x40) = CONST 
    0x2e3: v2e3 = MLOAD v2e1(0x40)
    0x2e6: v2e6 = SUB v2dd, v2e3
    0x2e8: RETURN v2e3, v2e6

}

function earnings(address)() public {
    Begin block 0x2e9
    prev=[], succ=[0x2f0, 0x2f4]
    =================================
    0x2ea: v2ea = CALLVALUE 
    0x2eb: v2eb = ISZERO v2ea
    0x2ec: v2ec(0x2f4) = CONST 
    0x2ef: JUMPI v2ec(0x2f4), v2eb

    Begin block 0x2f0
    prev=[0x2e9], succ=[]
    =================================
    0x2f0: v2f0(0x0) = CONST 
    0x2f3: REVERT v2f0(0x0), v2f0(0x0)

    Begin block 0x2f4
    prev=[0x2e9], succ=[0xead]
    =================================
    0x2f5: v2f5(0x320) = CONST 
    0x2f8: v2f8(0x4) = CONST 
    0x2fc: v2fc = CALLDATALOAD v2f8(0x4)
    0x2fd: v2fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x312: v312 = AND v2fd(0xffffffffffffffffffffffffffffffffffffffff), v2fc
    0x314: v314(0x20) = CONST 
    0x316: v316(0x24) = ADD v314(0x20), v2f8(0x4)
    0x31c: v31c(0xead) = CONST 
    0x31f: JUMP v31c(0xead)

    Begin block 0xead
    prev=[0x2f4], succ=[0x320]
    =================================
    0xeae: veae(0x1) = CONST 
    0xeb0: veb0(0x20) = CONST 
    0xeb2: MSTORE veb0(0x20), veae(0x1)
    0xeb4: veb4(0x0) = CONST 
    0xeb6: MSTORE veb4(0x0), v312
    0xeb7: veb7(0x40) = CONST 
    0xeb9: veb9(0x0) = CONST 
    0xebb: vebb = SHA3 veb9(0x0), veb7(0x40)
    0xebc: vebc(0x0) = CONST 
    0xec2: vec2 = SLOAD vebb
    0xec4: JUMP v2f5(0x320)

    Begin block 0x320
    prev=[0xead], succ=[]
    =================================
    0x321: v321(0x40) = CONST 
    0x323: v323 = MLOAD v321(0x40)
    0x327: MSTORE v323, vec2
    0x328: v328(0x20) = CONST 
    0x32a: v32a = ADD v328(0x20), v323
    0x32e: v32e(0x40) = CONST 
    0x330: v330 = MLOAD v32e(0x40)
    0x333: v333 = SUB v32a, v330
    0x335: RETURN v330, v333

}

function DEVELOPER_FEE_FRAC_TOP()() public {
    Begin block 0x336
    prev=[], succ=[0x33d, 0x341]
    =================================
    0x337: v337 = CALLVALUE 
    0x338: v338 = ISZERO v337
    0x339: v339(0x341) = CONST 
    0x33c: JUMPI v339(0x341), v338

    Begin block 0x33d
    prev=[0x336], succ=[]
    =================================
    0x33d: v33d(0x0) = CONST 
    0x340: REVERT v33d(0x0), v33d(0x0)

    Begin block 0x341
    prev=[0x336], succ=[0xec5]
    =================================
    0x342: v342(0x349) = CONST 
    0x345: v345(0xec5) = CONST 
    0x348: JUMP v345(0xec5)

    Begin block 0xec5
    prev=[0x341], succ=[0x349]
    =================================
    0xec6: vec6(0x5) = CONST 
    0xec9: JUMP v342(0x349)

    Begin block 0x349
    prev=[0xec5], succ=[]
    =================================
    0x34a: v34a(0x40) = CONST 
    0x34c: v34c = MLOAD v34a(0x40)
    0x350: MSTORE v34c, vec6(0x5)
    0x351: v351(0x20) = CONST 
    0x353: v353 = ADD v351(0x20), v34c
    0x357: v357(0x40) = CONST 
    0x359: v359 = MLOAD v357(0x40)
    0x35c: v35c = SUB v353, v359
    0x35e: RETURN v359, v35c

}

function NEXT_POT_FRAC_TOP()() public {
    Begin block 0x35f
    prev=[], succ=[0x366, 0x36a]
    =================================
    0x360: v360 = CALLVALUE 
    0x361: v361 = ISZERO v360
    0x362: v362(0x36a) = CONST 
    0x365: JUMPI v362(0x36a), v361

    Begin block 0x366
    prev=[0x35f], succ=[]
    =================================
    0x366: v366(0x0) = CONST 
    0x369: REVERT v366(0x0), v366(0x0)

    Begin block 0x36a
    prev=[0x35f], succ=[0xeca]
    =================================
    0x36b: v36b(0x372) = CONST 
    0x36e: v36e(0xeca) = CONST 
    0x371: JUMP v36e(0xeca)

    Begin block 0xeca
    prev=[0x36a], succ=[0x372]
    =================================
    0xecb: vecb(0x1) = CONST 
    0xece: JUMP v36b(0x372)

    Begin block 0x372
    prev=[0xeca], succ=[]
    =================================
    0x373: v373(0x40) = CONST 
    0x375: v375 = MLOAD v373(0x40)
    0x379: MSTORE v375, vecb(0x1)
    0x37a: v37a(0x20) = CONST 
    0x37c: v37c = ADD v37a(0x20), v375
    0x380: v380(0x40) = CONST 
    0x382: v382 = MLOAD v380(0x40)
    0x385: v385 = SUB v37c, v382
    0x387: RETURN v382, v385

}

function withdrawEarnings()() public {
    Begin block 0x388
    prev=[], succ=[0x38f, 0x393]
    =================================
    0x389: v389 = CALLVALUE 
    0x38a: v38a = ISZERO v389
    0x38b: v38b(0x393) = CONST 
    0x38e: JUMPI v38b(0x393), v38a

    Begin block 0x38f
    prev=[0x388], succ=[]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: REVERT v38f(0x0), v38f(0x0)

    Begin block 0x393
    prev=[0x388], succ=[0xecf]
    =================================
    0x394: v394(0x39b) = CONST 
    0x397: v397(0xecf) = CONST 
    0x39a: JUMP v397(0xecf)

    Begin block 0xecf
    prev=[0x393], succ=[0xedf, 0x120e]
    =================================
    0xed0: ved0(0x0) = CONST 
    0xed3: ved3(0x0) = CONST 
    0xed5: ved5(0x8) = CONST 
    0xed7: ved7 = SLOAD ved5(0x8)
    0xed8: ved8 = TIMESTAMP 
    0xed9: ved9 = GT ved8, ved7
    0xeda: veda = ISZERO ved9
    0xedb: vedb(0x120e) = CONST 
    0xede: JUMPI vedb(0x120e), veda

    Begin block 0xedf
    prev=[0xecf], succ=[0xef9]
    =================================
    0xedf: vedf(0xf07) = CONST 
    0xee2: vee2(0x2) = CONST 
    0xee4: vee4(0xef9) = CONST 
    0xee7: vee7(0x1) = CONST 
    0xee9: vee9(0x6) = CONST 
    0xeeb: veeb = SLOAD vee9(0x6)
    0xeec: veec(0x1435) = CONST 
    0xef2: vef2(0xffffffff) = CONST 
    0xef7: vef7(0x1435) = AND vef2(0xffffffff), veec(0x1435)
    0xef8: vef8_0 = CALLPRIVATE vef7(0x1435), vee7(0x1), veeb, vee4(0xef9)

    Begin block 0xef9
    prev=[0xedf], succ=[0xf07]
    =================================
    0xefa: vefa(0x1470) = CONST 
    0xf00: vf00(0xffffffff) = CONST 
    0xf05: vf05(0x1470) = AND vf00(0xffffffff), vefa(0x1470)
    0xf06: vf06_0 = CALLPRIVATE vf05(0x1470), vee2(0x2), vef8_0, vedf(0xf07)

    Begin block 0xf07
    prev=[0xef9], succ=[0xf1e]
    =================================
    0xf0a: vf0a(0xf1e) = CONST 
    0xf0e: vf0e(0x6) = CONST 
    0xf10: vf10 = SLOAD vf0e(0x6)
    0xf11: vf11(0x148b) = CONST 
    0xf17: vf17(0xffffffff) = CONST 
    0xf1c: vf1c(0x148b) = AND vf17(0xffffffff), vf11(0x148b)
    0xf1d: vf1d_0 = CALLPRIVATE vf1c(0x148b), vf06_0, vf10, vf0a(0xf1e)

    Begin block 0xf1e
    prev=[0xf07], succ=[0x1033]
    =================================
    0xf21: vf21(0x747ab2ac74ec95954e98cea8fc4b09755205627c287492552ef5428beec693d) = CONST 
    0xf42: vf42 = TIMESTAMP 
    0xf43: vf43(0x7) = CONST 
    0xf45: vf45(0x0) = CONST 
    0xf48: vf48 = SLOAD vf43(0x7)
    0xf4a: vf4a(0x100) = CONST 
    0xf4d: vf4d(0x1) = EXP vf4a(0x100), vf45(0x0)
    0xf4f: vf4f = DIV vf48, vf4d(0x1)
    0xf50: vf50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf65: vf65 = AND vf50(0xffffffffffffffffffffffffffffffffffffffff), vf4f
    0xf67: vf67(0x8) = CONST 
    0xf69: vf69 = SLOAD vf67(0x8)
    0xf6a: vf6a(0x40) = CONST 
    0xf6c: vf6c = MLOAD vf6a(0x40)
    0xf70: MSTORE vf6c, vf42
    0xf71: vf71(0x20) = CONST 
    0xf73: vf73 = ADD vf71(0x20), vf6c
    0xf75: vf75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8a: vf8a = AND vf75(0xffffffffffffffffffffffffffffffffffffffff), vf65
    0xf8b: vf8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa0: vfa0 = AND vf8b(0xffffffffffffffffffffffffffffffffffffffff), vf8a
    0xfa2: MSTORE vf73, vfa0
    0xfa3: vfa3(0x20) = CONST 
    0xfa5: vfa5 = ADD vfa3(0x20), vf73
    0xfa8: MSTORE vfa5, vf1d_0
    0xfa9: vfa9(0x20) = CONST 
    0xfab: vfab = ADD vfa9(0x20), vfa5
    0xfae: MSTORE vfab, vf69
    0xfaf: vfaf(0x20) = CONST 
    0xfb1: vfb1 = ADD vfaf(0x20), vfab
    0xfb8: vfb8(0x40) = CONST 
    0xfba: vfba = MLOAD vfb8(0x40)
    0xfbd: vfbd = SUB vfb1, vfba
    0xfbf: LOG1 vfba, vfbd, vf21(0x747ab2ac74ec95954e98cea8fc4b09755205627c287492552ef5428beec693d)
    0xfc0: vfc0(0x1033) = CONST 
    0xfc4: vfc4(0x1) = CONST 
    0xfc6: vfc6(0x0) = CONST 
    0xfc8: vfc8(0x7) = CONST 
    0xfca: vfca(0x0) = CONST 
    0xfcd: vfcd = SLOAD vfc8(0x7)
    0xfcf: vfcf(0x100) = CONST 
    0xfd2: vfd2(0x1) = EXP vfcf(0x100), vfca(0x0)
    0xfd4: vfd4 = DIV vfcd, vfd2(0x1)
    0xfd5: vfd5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfea: vfea = AND vfd5(0xffffffffffffffffffffffffffffffffffffffff), vfd4
    0xfeb: vfeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1000: v1000 = AND vfeb(0xffffffffffffffffffffffffffffffffffffffff), vfea
    0x1001: v1001(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1016: v1016 = AND v1001(0xffffffffffffffffffffffffffffffffffffffff), v1000
    0x1018: MSTORE vfc6(0x0), v1016
    0x1019: v1019(0x20) = CONST 
    0x101b: v101b(0x20) = ADD v1019(0x20), vfc6(0x0)
    0x101e: MSTORE v101b(0x20), vfc4(0x1)
    0x101f: v101f(0x20) = CONST 
    0x1021: v1021(0x40) = ADD v101f(0x20), v101b(0x20)
    0x1022: v1022(0x0) = CONST 
    0x1024: v1024 = SHA3 v1022(0x0), v1021(0x40)
    0x1025: v1025 = SLOAD v1024
    0x1026: v1026(0x14a4) = CONST 
    0x102c: v102c(0xffffffff) = CONST 
    0x1031: v1031(0x14a4) = AND v102c(0xffffffff), v1026(0x14a4)
    0x1032: v1032_0 = CALLPRIVATE v1031(0x14a4), vf1d_0, v1025, vfc0(0x1033)

    Begin block 0x1033
    prev=[0xf1e], succ=[0x111b]
    =================================
    0x1034: v1034(0x1) = CONST 
    0x1036: v1036(0x0) = CONST 
    0x1038: v1038(0x7) = CONST 
    0x103a: v103a(0x0) = CONST 
    0x103d: v103d = SLOAD v1038(0x7)
    0x103f: v103f(0x100) = CONST 
    0x1042: v1042(0x1) = EXP v103f(0x100), v103a(0x0)
    0x1044: v1044 = DIV v103d, v1042(0x1)
    0x1045: v1045(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105a: v105a = AND v1045(0xffffffffffffffffffffffffffffffffffffffff), v1044
    0x105b: v105b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1070: v1070 = AND v105b(0xffffffffffffffffffffffffffffffffffffffff), v105a
    0x1071: v1071(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1086: v1086 = AND v1071(0xffffffffffffffffffffffffffffffffffffffff), v1070
    0x1088: MSTORE v1036(0x0), v1086
    0x1089: v1089(0x20) = CONST 
    0x108b: v108b(0x20) = ADD v1089(0x20), v1036(0x0)
    0x108e: MSTORE v108b(0x20), v1034(0x1)
    0x108f: v108f(0x20) = CONST 
    0x1091: v1091(0x40) = ADD v108f(0x20), v108b(0x20)
    0x1092: v1092(0x0) = CONST 
    0x1094: v1094 = SHA3 v1092(0x0), v1091(0x40)
    0x1097: SSTORE v1094, v1032_0
    0x1099: v1099(0x5) = CONST 
    0x109b: v109b(0x0) = CONST 
    0x109e: v109e = SLOAD v1099(0x5)
    0x10a3: v10a3(0x1) = CONST 
    0x10a5: v10a5 = ADD v10a3(0x1), v109e
    0x10a9: SSTORE v1099(0x5), v10a5
    0x10ac: v10ac(0x6) = CONST 
    0x10b0: SSTORE v10ac(0x6), vf06_0
    0x10b2: v10b2(0x0) = CONST 
    0x10b6: v10b6 = SLOAD v10b2(0x0)
    0x10b8: v10b8(0x100) = CONST 
    0x10bb: v10bb(0x1) = EXP v10b8(0x100), v10b2(0x0)
    0x10bd: v10bd = DIV v10b6, v10bb(0x1)
    0x10be: v10be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d3: v10d3 = AND v10be(0xffffffffffffffffffffffffffffffffffffffff), v10bd
    0x10d4: v10d4(0x7) = CONST 
    0x10d6: v10d6(0x0) = CONST 
    0x10d8: v10d8(0x100) = CONST 
    0x10db: v10db(0x1) = EXP v10d8(0x100), v10d6(0x0)
    0x10dd: v10dd = SLOAD v10d4(0x7)
    0x10df: v10df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f4: v10f4(0xffffffffffffffffffffffffffffffffffffffff) = MUL v10df(0xffffffffffffffffffffffffffffffffffffffff), v10db(0x1)
    0x10f5: v10f5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v10f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x10f6: v10f6 = AND v10f5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v10dd
    0x10f9: v10f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110e: v110e = AND v10f9(0xffffffffffffffffffffffffffffffffffffffff), v10d3
    0x110f: v110f = MUL v110e, v10db(0x1)
    0x1110: v1110 = OR v110f, v10f6
    0x1112: SSTORE v10d4(0x7), v1110
    0x1114: v1114(0x111b) = CONST 
    0x1117: v1117(0x14c2) = CONST 
    0x111a: v111a_0 = CALLPRIVATE v1117(0x14c2), v1114(0x111b)

    Begin block 0x111b
    prev=[0x1033], succ=[0x120e]
    =================================
    0x111c: v111c(0x8) = CONST 
    0x1120: SSTORE v111c(0x8), v111a_0
    0x1122: v1122(0x5aec57d81928b24d30b1a2aec0d23d693412c37d7ec106b5d8259413716bb1f4) = CONST 
    0x1143: v1143 = TIMESTAMP 
    0x1144: v1144(0x5) = CONST 
    0x1146: v1146 = SLOAD v1144(0x5)
    0x1147: v1147(0x6) = CONST 
    0x1149: v1149 = SLOAD v1147(0x6)
    0x114a: v114a(0x40) = CONST 
    0x114c: v114c = MLOAD v114a(0x40)
    0x1150: MSTORE v114c, v1143
    0x1151: v1151(0x20) = CONST 
    0x1153: v1153 = ADD v1151(0x20), v114c
    0x1156: MSTORE v1153, v1146
    0x1157: v1157(0x20) = CONST 
    0x1159: v1159 = ADD v1157(0x20), v1153
    0x115c: MSTORE v1159, v1149
    0x115d: v115d(0x20) = CONST 
    0x115f: v115f = ADD v115d(0x20), v1159
    0x1165: v1165(0x40) = CONST 
    0x1167: v1167 = MLOAD v1165(0x40)
    0x116a: v116a = SUB v115f, v1167
    0x116c: LOG1 v1167, v116a, v1122(0x5aec57d81928b24d30b1a2aec0d23d693412c37d7ec106b5d8259413716bb1f4)
    0x116d: v116d(0xbd3bef4119f7e7b91bc2fa8eed6d40200c45e56c56baf269caf281361e7c4760) = CONST 
    0x118e: v118e = TIMESTAMP 
    0x118f: v118f(0x7) = CONST 
    0x1191: v1191(0x0) = CONST 
    0x1194: v1194 = SLOAD v118f(0x7)
    0x1196: v1196(0x100) = CONST 
    0x1199: v1199(0x1) = EXP v1196(0x100), v1191(0x0)
    0x119b: v119b = DIV v1194, v1199(0x1)
    0x119c: v119c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b1: v11b1 = AND v119c(0xffffffffffffffffffffffffffffffffffffffff), v119b
    0x11b2: v11b2(0x6) = CONST 
    0x11b4: v11b4 = SLOAD v11b2(0x6)
    0x11b5: v11b5(0x8) = CONST 
    0x11b7: v11b7 = SLOAD v11b5(0x8)
    0x11b8: v11b8(0x40) = CONST 
    0x11ba: v11ba = MLOAD v11b8(0x40)
    0x11be: MSTORE v11ba, v118e
    0x11bf: v11bf(0x20) = CONST 
    0x11c1: v11c1 = ADD v11bf(0x20), v11ba
    0x11c3: v11c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d8: v11d8 = AND v11c3(0xffffffffffffffffffffffffffffffffffffffff), v11b1
    0x11d9: v11d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ee: v11ee = AND v11d9(0xffffffffffffffffffffffffffffffffffffffff), v11d8
    0x11f0: MSTORE v11c1, v11ee
    0x11f1: v11f1(0x20) = CONST 
    0x11f3: v11f3 = ADD v11f1(0x20), v11c1
    0x11f6: MSTORE v11f3, v11b4
    0x11f7: v11f7(0x20) = CONST 
    0x11f9: v11f9 = ADD v11f7(0x20), v11f3
    0x11fc: MSTORE v11f9, v11b7
    0x11fd: v11fd(0x20) = CONST 
    0x11ff: v11ff = ADD v11fd(0x20), v11f9
    0x1206: v1206(0x40) = CONST 
    0x1208: v1208 = MLOAD v1206(0x40)
    0x120b: v120b = SUB v11ff, v1208
    0x120d: LOG1 v1208, v120b, v116d(0xbd3bef4119f7e7b91bc2fa8eed6d40200c45e56c56baf269caf281361e7c4760)
    0x3eee: v3eee(0x120e) = CONST 
    0x3f0e: JUMP v3eee(0x120e)

    Begin block 0x120e
    prev=[0xecf, 0x111b], succ=[0x1258, 0x125c]
    =================================
    0x120f: v120f(0x0) = CONST 
    0x1211: v1211(0x1) = CONST 
    0x1213: v1213(0x0) = CONST 
    0x1215: v1215 = CALLER 
    0x1216: v1216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122b: v122b = AND v1216(0xffffffffffffffffffffffffffffffffffffffff), v1215
    0x122c: v122c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1241: v1241 = AND v122c(0xffffffffffffffffffffffffffffffffffffffff), v122b
    0x1243: MSTORE v1213(0x0), v1241
    0x1244: v1244(0x20) = CONST 
    0x1246: v1246(0x20) = ADD v1244(0x20), v1213(0x0)
    0x1249: MSTORE v1246(0x20), v1211(0x1)
    0x124a: v124a(0x20) = CONST 
    0x124c: v124c(0x40) = ADD v124a(0x20), v1246(0x20)
    0x124d: v124d(0x0) = CONST 
    0x124f: v124f = SHA3 v124d(0x0), v124c(0x40)
    0x1250: v1250 = SLOAD v124f
    0x1251: v1251 = GT v1250, v120f(0x0)
    0x1252: v1252 = ISZERO v1251
    0x1253: v1253 = ISZERO v1252
    0x1254: v1254(0x125c) = CONST 
    0x1257: JUMPI v1254(0x125c), v1253

    Begin block 0x1258
    prev=[0x120e], succ=[]
    =================================
    0x1258: v1258(0x0) = CONST 
    0x125b: REVERT v1258(0x0), v1258(0x0)

    Begin block 0x125c
    prev=[0x120e], succ=[0x12bd, 0x12be]
    =================================
    0x125d: v125d = ADDRESS 
    0x125e: v125e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1273: v1273 = AND v125e(0xffffffffffffffffffffffffffffffffffffffff), v125d
    0x1274: v1274 = BALANCE v1273
    0x1275: v1275(0x1) = CONST 
    0x1277: v1277(0x0) = CONST 
    0x1279: v1279 = CALLER 
    0x127a: v127a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x128f: v128f = AND v127a(0xffffffffffffffffffffffffffffffffffffffff), v1279
    0x1290: v1290(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a5: v12a5 = AND v1290(0xffffffffffffffffffffffffffffffffffffffff), v128f
    0x12a7: MSTORE v1277(0x0), v12a5
    0x12a8: v12a8(0x20) = CONST 
    0x12aa: v12aa(0x20) = ADD v12a8(0x20), v1277(0x0)
    0x12ad: MSTORE v12aa(0x20), v1275(0x1)
    0x12ae: v12ae(0x20) = CONST 
    0x12b0: v12b0(0x40) = ADD v12ae(0x20), v12aa(0x20)
    0x12b1: v12b1(0x0) = CONST 
    0x12b3: v12b3 = SHA3 v12b1(0x0), v12b0(0x40)
    0x12b4: v12b4 = SLOAD v12b3
    0x12b5: v12b5 = GT v12b4, v1274
    0x12b6: v12b6 = ISZERO v12b5
    0x12b7: v12b7 = ISZERO v12b6
    0x12b8: v12b8 = ISZERO v12b7
    0x12b9: v12b9(0x12be) = CONST 
    0x12bc: JUMPI v12b9(0x12be), v12b8

    Begin block 0x12bd
    prev=[0x125c], succ=[]
    =================================
    0x12bd: THROW 

    Begin block 0x12be
    prev=[0x125c], succ=[0x1381, 0x1385]
    =================================
    0x12bf: v12bf(0x1) = CONST 
    0x12c1: v12c1(0x0) = CONST 
    0x12c3: v12c3 = CALLER 
    0x12c4: v12c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d9: v12d9 = AND v12c4(0xffffffffffffffffffffffffffffffffffffffff), v12c3
    0x12da: v12da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ef: v12ef = AND v12da(0xffffffffffffffffffffffffffffffffffffffff), v12d9
    0x12f1: MSTORE v12c1(0x0), v12ef
    0x12f2: v12f2(0x20) = CONST 
    0x12f4: v12f4(0x20) = ADD v12f2(0x20), v12c1(0x0)
    0x12f7: MSTORE v12f4(0x20), v12bf(0x1)
    0x12f8: v12f8(0x20) = CONST 
    0x12fa: v12fa(0x40) = ADD v12f8(0x20), v12f4(0x20)
    0x12fb: v12fb(0x0) = CONST 
    0x12fd: v12fd = SHA3 v12fb(0x0), v12fa(0x40)
    0x12fe: v12fe = SLOAD v12fd
    0x1301: v1301(0x0) = CONST 
    0x1303: v1303(0x1) = CONST 
    0x1305: v1305(0x0) = CONST 
    0x1307: v1307 = CALLER 
    0x1308: v1308(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131d: v131d = AND v1308(0xffffffffffffffffffffffffffffffffffffffff), v1307
    0x131e: v131e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1333: v1333 = AND v131e(0xffffffffffffffffffffffffffffffffffffffff), v131d
    0x1335: MSTORE v1305(0x0), v1333
    0x1336: v1336(0x20) = CONST 
    0x1338: v1338(0x20) = ADD v1336(0x20), v1305(0x0)
    0x133b: MSTORE v1338(0x20), v1303(0x1)
    0x133c: v133c(0x20) = CONST 
    0x133e: v133e(0x40) = ADD v133c(0x20), v1338(0x20)
    0x133f: v133f(0x0) = CONST 
    0x1341: v1341 = SHA3 v133f(0x0), v133e(0x40)
    0x1344: SSTORE v1341, v1301(0x0)
    0x1346: v1346 = CALLER 
    0x1347: v1347(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135c: v135c = AND v1347(0xffffffffffffffffffffffffffffffffffffffff), v1346
    0x135d: v135d(0x8fc) = CONST 
    0x1363: v1363 = ISZERO v12fe
    0x1364: v1364 = MUL v1363, v135d(0x8fc)
    0x1366: v1366(0x40) = CONST 
    0x1368: v1368 = MLOAD v1366(0x40)
    0x1369: v1369(0x0) = CONST 
    0x136b: v136b(0x40) = CONST 
    0x136d: v136d = MLOAD v136b(0x40)
    0x1370: v1370 = SUB v1368, v136d
    0x1375: v1375 = CALL v1364, v135c, v12fe, v136d, v1370, v136d, v1369(0x0)
    0x137b: v137b = ISZERO v1375
    0x137c: v137c = ISZERO v137b
    0x137d: v137d(0x1385) = CONST 
    0x1380: JUMPI v137d(0x1385), v137c

    Begin block 0x1381
    prev=[0x12be], succ=[]
    =================================
    0x1381: v1381(0x0) = CONST 
    0x1384: REVERT v1381(0x0), v1381(0x0)

    Begin block 0x1385
    prev=[0x12be], succ=[0x39b]
    =================================
    0x1386: v1386(0x9722cdc65dd852fc27a66eb73f3075ebafbfe00a914437ce1b7b8c8d9fcde127) = CONST 
    0x13a7: v13a7 = TIMESTAMP 
    0x13a8: v13a8 = CALLER 
    0x13aa: v13aa(0x40) = CONST 
    0x13ac: v13ac = MLOAD v13aa(0x40)
    0x13b0: MSTORE v13ac, v13a7
    0x13b1: v13b1(0x20) = CONST 
    0x13b3: v13b3 = ADD v13b1(0x20), v13ac
    0x13b5: v13b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ca: v13ca = AND v13b5(0xffffffffffffffffffffffffffffffffffffffff), v13a8
    0x13cb: v13cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e0: v13e0 = AND v13cb(0xffffffffffffffffffffffffffffffffffffffff), v13ca
    0x13e2: MSTORE v13b3, v13e0
    0x13e3: v13e3(0x20) = CONST 
    0x13e5: v13e5 = ADD v13e3(0x20), v13b3
    0x13e8: MSTORE v13e5, v12fe
    0x13e9: v13e9(0x20) = CONST 
    0x13eb: v13eb = ADD v13e9(0x20), v13e5
    0x13f1: v13f1(0x40) = CONST 
    0x13f3: v13f3 = MLOAD v13f1(0x40)
    0x13f6: v13f6 = SUB v13eb, v13f3
    0x13f8: LOG1 v13f3, v13f6, v1386(0x9722cdc65dd852fc27a66eb73f3075ebafbfe00a914437ce1b7b8c8d9fcde127)
    0x13fc: JUMP v394(0x39b)

    Begin block 0x39b
    prev=[0x1385], succ=[]
    =================================
    0x39c: STOP 

}

function DIVIDEND_FUND_FRAC_BOT()() public {
    Begin block 0x39d
    prev=[], succ=[0x3a4, 0x3a8]
    =================================
    0x39e: v39e = CALLVALUE 
    0x39f: v39f = ISZERO v39e
    0x3a0: v3a0(0x3a8) = CONST 
    0x3a3: JUMPI v3a0(0x3a8), v39f

    Begin block 0x3a4
    prev=[0x39d], succ=[]
    =================================
    0x3a4: v3a4(0x0) = CONST 
    0x3a7: REVERT v3a4(0x0), v3a4(0x0)

    Begin block 0x3a8
    prev=[0x39d], succ=[0x13fd]
    =================================
    0x3a9: v3a9(0x3b0) = CONST 
    0x3ac: v3ac(0x13fd) = CONST 
    0x3af: JUMP v3ac(0x13fd)

    Begin block 0x13fd
    prev=[0x3a8], succ=[0x3b0]
    =================================
    0x13fe: v13fe(0x64) = CONST 
    0x1401: JUMP v3a9(0x3b0)

    Begin block 0x3b0
    prev=[0x13fd], succ=[]
    =================================
    0x3b1: v3b1(0x40) = CONST 
    0x3b3: v3b3 = MLOAD v3b1(0x40)
    0x3b7: MSTORE v3b3, v13fe(0x64)
    0x3b8: v3b8(0x20) = CONST 
    0x3ba: v3ba = ADD v3b8(0x20), v3b3
    0x3be: v3be(0x40) = CONST 
    0x3c0: v3c0 = MLOAD v3be(0x40)
    0x3c3: v3c3 = SUB v3ba, v3c0
    0x3c5: RETURN v3c0, v3c3

}

function totalDividendShares()() public {
    Begin block 0x3c6
    prev=[], succ=[0x3cd, 0x3d1]
    =================================
    0x3c7: v3c7 = CALLVALUE 
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9(0x3d1) = CONST 
    0x3cc: JUMPI v3c9(0x3d1), v3c8

    Begin block 0x3cd
    prev=[0x3c6], succ=[]
    =================================
    0x3cd: v3cd(0x0) = CONST 
    0x3d0: REVERT v3cd(0x0), v3cd(0x0)

    Begin block 0x3d1
    prev=[0x3c6], succ=[0x1402]
    =================================
    0x3d2: v3d2(0x3d9) = CONST 
    0x3d5: v3d5(0x1402) = CONST 
    0x3d8: JUMP v3d5(0x1402)

    Begin block 0x1402
    prev=[0x3d1], succ=[0x3d9]
    =================================
    0x1403: v1403(0x3) = CONST 
    0x1405: v1405 = SLOAD v1403(0x3)
    0x1407: JUMP v3d2(0x3d9)

    Begin block 0x3d9
    prev=[0x1402], succ=[]
    =================================
    0x3da: v3da(0x40) = CONST 
    0x3dc: v3dc = MLOAD v3da(0x40)
    0x3e0: MSTORE v3dc, v1405
    0x3e1: v3e1(0x20) = CONST 
    0x3e3: v3e3 = ADD v3e1(0x20), v3dc
    0x3e7: v3e7(0x40) = CONST 
    0x3e9: v3e9 = MLOAD v3e7(0x40)
    0x3ec: v3ec = SUB v3e3, v3e9
    0x3ee: RETURN v3e9, v3ec

}

function DIVIDEND_FUND_FRAC_TOP()() public {
    Begin block 0x3ef
    prev=[], succ=[0x3f6, 0x3fa]
    =================================
    0x3f0: v3f0 = CALLVALUE 
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2(0x3fa) = CONST 
    0x3f5: JUMPI v3f2(0x3fa), v3f1

    Begin block 0x3f6
    prev=[0x3ef], succ=[]
    =================================
    0x3f6: v3f6(0x0) = CONST 
    0x3f9: REVERT v3f6(0x0), v3f6(0x0)

    Begin block 0x3fa
    prev=[0x3ef], succ=[0x1408]
    =================================
    0x3fb: v3fb(0x402) = CONST 
    0x3fe: v3fe(0x1408) = CONST 
    0x401: JUMP v3fe(0x1408)

    Begin block 0x1408
    prev=[0x3fa], succ=[0x402]
    =================================
    0x1409: v1409(0x14) = CONST 
    0x140c: JUMP v3fb(0x402)

    Begin block 0x402
    prev=[0x1408], succ=[]
    =================================
    0x403: v403(0x40) = CONST 
    0x405: v405 = MLOAD v403(0x40)
    0x409: MSTORE v405, v1409(0x14)
    0x40a: v40a(0x20) = CONST 
    0x40c: v40c = ADD v40a(0x20), v405
    0x410: v410(0x40) = CONST 
    0x412: v412 = MLOAD v410(0x40)
    0x415: v415 = SUB v40c, v412
    0x417: RETURN v412, v415

}

function DEVELOPER_FEE_FRAC_BOT()() public {
    Begin block 0x418
    prev=[], succ=[0x41f, 0x423]
    =================================
    0x419: v419 = CALLVALUE 
    0x41a: v41a = ISZERO v419
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x418], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x418], succ=[0x140d]
    =================================
    0x424: v424(0x42b) = CONST 
    0x427: v427(0x140d) = CONST 
    0x42a: JUMP v427(0x140d)

    Begin block 0x140d
    prev=[0x423], succ=[0x42b]
    =================================
    0x140e: v140e(0x64) = CONST 
    0x1411: JUMP v424(0x42b)

    Begin block 0x42b
    prev=[0x140d], succ=[]
    =================================
    0x42c: v42c(0x40) = CONST 
    0x42e: v42e = MLOAD v42c(0x40)
    0x432: MSTORE v42e, v140e(0x64)
    0x433: v433(0x20) = CONST 
    0x435: v435 = ADD v433(0x20), v42e
    0x439: v439(0x40) = CONST 
    0x43b: v43b = MLOAD v439(0x40)
    0x43e: v43e = SUB v435, v43b
    0x440: RETURN v43b, v43e

}

function DURATION_DECREASE_PER_ETHER()() public {
    Begin block 0x441
    prev=[], succ=[0x448, 0x44c]
    =================================
    0x442: v442 = CALLVALUE 
    0x443: v443 = ISZERO v442
    0x444: v444(0x44c) = CONST 
    0x447: JUMPI v444(0x44c), v443

    Begin block 0x448
    prev=[0x441], succ=[]
    =================================
    0x448: v448(0x0) = CONST 
    0x44b: REVERT v448(0x0), v448(0x0)

    Begin block 0x44c
    prev=[0x441], succ=[0x1412]
    =================================
    0x44d: v44d(0x454) = CONST 
    0x450: v450(0x1412) = CONST 
    0x453: JUMP v450(0x1412)

    Begin block 0x1412
    prev=[0x44c], succ=[0x454]
    =================================
    0x1413: v1413(0x78) = CONST 
    0x1416: JUMP v44d(0x454)

    Begin block 0x454
    prev=[0x1412], succ=[]
    =================================
    0x455: v455(0x40) = CONST 
    0x457: v457 = MLOAD v455(0x40)
    0x45b: MSTORE v457, v1413(0x78)
    0x45c: v45c(0x20) = CONST 
    0x45e: v45e = ADD v45c(0x20), v457
    0x462: v462(0x40) = CONST 
    0x464: v464 = MLOAD v462(0x40)
    0x467: v467 = SUB v45e, v464
    0x469: RETURN v464, v467

}

function dividendShares(address)() public {
    Begin block 0x46a
    prev=[], succ=[0x471, 0x475]
    =================================
    0x46b: v46b = CALLVALUE 
    0x46c: v46c = ISZERO v46b
    0x46d: v46d(0x475) = CONST 
    0x470: JUMPI v46d(0x475), v46c

    Begin block 0x471
    prev=[0x46a], succ=[]
    =================================
    0x471: v471(0x0) = CONST 
    0x474: REVERT v471(0x0), v471(0x0)

    Begin block 0x475
    prev=[0x46a], succ=[0x1417]
    =================================
    0x476: v476(0x4a1) = CONST 
    0x479: v479(0x4) = CONST 
    0x47d: v47d = CALLDATALOAD v479(0x4)
    0x47e: v47e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x493: v493 = AND v47e(0xffffffffffffffffffffffffffffffffffffffff), v47d
    0x495: v495(0x20) = CONST 
    0x497: v497(0x24) = ADD v495(0x20), v479(0x4)
    0x49d: v49d(0x1417) = CONST 
    0x4a0: JUMP v49d(0x1417)

    Begin block 0x1417
    prev=[0x475], succ=[0x4a1]
    =================================
    0x1418: v1418(0x2) = CONST 
    0x141a: v141a(0x20) = CONST 
    0x141c: MSTORE v141a(0x20), v1418(0x2)
    0x141e: v141e(0x0) = CONST 
    0x1420: MSTORE v141e(0x0), v493
    0x1421: v1421(0x40) = CONST 
    0x1423: v1423(0x0) = CONST 
    0x1425: v1425 = SHA3 v1423(0x0), v1421(0x40)
    0x1426: v1426(0x0) = CONST 
    0x142c: v142c = SLOAD v1425
    0x142e: JUMP v476(0x4a1)

    Begin block 0x4a1
    prev=[0x1417], succ=[]
    =================================
    0x4a2: v4a2(0x40) = CONST 
    0x4a4: v4a4 = MLOAD v4a2(0x40)
    0x4a8: MSTORE v4a4, v142c
    0x4a9: v4a9(0x20) = CONST 
    0x4ab: v4ab = ADD v4a9(0x20), v4a4
    0x4af: v4af(0x40) = CONST 
    0x4b1: v4b1 = MLOAD v4af(0x40)
    0x4b4: v4b4 = SUB v4ab, v4b1
    0x4b6: RETURN v4b1, v4b4

}

function MIN_LEADER_FRAC_BOT()() public {
    Begin block 0x4b7
    prev=[], succ=[0x4be, 0x4c2]
    =================================
    0x4b8: v4b8 = CALLVALUE 
    0x4b9: v4b9 = ISZERO v4b8
    0x4ba: v4ba(0x4c2) = CONST 
    0x4bd: JUMPI v4ba(0x4c2), v4b9

    Begin block 0x4be
    prev=[0x4b7], succ=[]
    =================================
    0x4be: v4be(0x0) = CONST 
    0x4c1: REVERT v4be(0x0), v4be(0x0)

    Begin block 0x4c2
    prev=[0x4b7], succ=[0x142f]
    =================================
    0x4c3: v4c3(0x4ca) = CONST 
    0x4c6: v4c6(0x142f) = CONST 
    0x4c9: JUMP v4c6(0x142f)

    Begin block 0x142f
    prev=[0x4c2], succ=[0x4ca]
    =================================
    0x1430: v1430(0x3e8) = CONST 
    0x1434: JUMP v4c3(0x4ca)

    Begin block 0x4ca
    prev=[0x142f], succ=[]
    =================================
    0x4cb: v4cb(0x40) = CONST 
    0x4cd: v4cd = MLOAD v4cb(0x40)
    0x4d1: MSTORE v4cd, v1430(0x3e8)
    0x4d2: v4d2(0x20) = CONST 
    0x4d4: v4d4 = ADD v4d2(0x20), v4cd
    0x4d8: v4d8(0x40) = CONST 
    0x4da: v4da = MLOAD v4d8(0x40)
    0x4dd: v4dd = SUB v4d4, v4da
    0x4df: RETURN v4da, v4dd

}

function 0x4f1(v4f1arg0) private {
    Begin block 0x4f1
    prev=[], succ=[0x507, 0x836]
    =================================
    0x4f2: v4f2(0x0) = CONST 
    0x4f5: v4f5(0x0) = CONST 
    0x4f8: v4f8(0x0) = CONST 
    0x4fb: v4fb(0x0) = CONST 
    0x4fd: v4fd(0x8) = CONST 
    0x4ff: v4ff = SLOAD v4fd(0x8)
    0x500: v500 = TIMESTAMP 
    0x501: v501 = GT v500, v4ff
    0x502: v502 = ISZERO v501
    0x503: v503(0x836) = CONST 
    0x506: JUMPI v503(0x836), v502

    Begin block 0x507
    prev=[0x4f1], succ=[0x521]
    =================================
    0x507: v507(0x52f) = CONST 
    0x50a: v50a(0x2) = CONST 
    0x50c: v50c(0x521) = CONST 
    0x50f: v50f(0x1) = CONST 
    0x511: v511(0x6) = CONST 
    0x513: v513 = SLOAD v511(0x6)
    0x514: v514(0x1435) = CONST 
    0x51a: v51a(0xffffffff) = CONST 
    0x51f: v51f(0x1435) = AND v51a(0xffffffff), v514(0x1435)
    0x520: v520_0 = CALLPRIVATE v51f(0x1435), v50f(0x1), v513, v50c(0x521)

    Begin block 0x521
    prev=[0x507], succ=[0x52f]
    =================================
    0x522: v522(0x1470) = CONST 
    0x528: v528(0xffffffff) = CONST 
    0x52d: v52d(0x1470) = AND v528(0xffffffff), v522(0x1470)
    0x52e: v52e_0 = CALLPRIVATE v52d(0x1470), v50a(0x2), v520_0, v507(0x52f)

    Begin block 0x52f
    prev=[0x521], succ=[0x546]
    =================================
    0x532: v532(0x546) = CONST 
    0x536: v536(0x6) = CONST 
    0x538: v538 = SLOAD v536(0x6)
    0x539: v539(0x148b) = CONST 
    0x53f: v53f(0xffffffff) = CONST 
    0x544: v544(0x148b) = AND v53f(0xffffffff), v539(0x148b)
    0x545: v545_0 = CALLPRIVATE v544(0x148b), v52e_0, v538, v532(0x546)

    Begin block 0x546
    prev=[0x52f], succ=[0x65b]
    =================================
    0x549: v549(0x747ab2ac74ec95954e98cea8fc4b09755205627c287492552ef5428beec693d) = CONST 
    0x56a: v56a = TIMESTAMP 
    0x56b: v56b(0x7) = CONST 
    0x56d: v56d(0x0) = CONST 
    0x570: v570 = SLOAD v56b(0x7)
    0x572: v572(0x100) = CONST 
    0x575: v575(0x1) = EXP v572(0x100), v56d(0x0)
    0x577: v577 = DIV v570, v575(0x1)
    0x578: v578(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58d: v58d = AND v578(0xffffffffffffffffffffffffffffffffffffffff), v577
    0x58f: v58f(0x8) = CONST 
    0x591: v591 = SLOAD v58f(0x8)
    0x592: v592(0x40) = CONST 
    0x594: v594 = MLOAD v592(0x40)
    0x598: MSTORE v594, v56a
    0x599: v599(0x20) = CONST 
    0x59b: v59b = ADD v599(0x20), v594
    0x59d: v59d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b2: v5b2 = AND v59d(0xffffffffffffffffffffffffffffffffffffffff), v58d
    0x5b3: v5b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c8: v5c8 = AND v5b3(0xffffffffffffffffffffffffffffffffffffffff), v5b2
    0x5ca: MSTORE v59b, v5c8
    0x5cb: v5cb(0x20) = CONST 
    0x5cd: v5cd = ADD v5cb(0x20), v59b
    0x5d0: MSTORE v5cd, v545_0
    0x5d1: v5d1(0x20) = CONST 
    0x5d3: v5d3 = ADD v5d1(0x20), v5cd
    0x5d6: MSTORE v5d3, v591
    0x5d7: v5d7(0x20) = CONST 
    0x5d9: v5d9 = ADD v5d7(0x20), v5d3
    0x5e0: v5e0(0x40) = CONST 
    0x5e2: v5e2 = MLOAD v5e0(0x40)
    0x5e5: v5e5 = SUB v5d9, v5e2
    0x5e7: LOG1 v5e2, v5e5, v549(0x747ab2ac74ec95954e98cea8fc4b09755205627c287492552ef5428beec693d)
    0x5e8: v5e8(0x65b) = CONST 
    0x5ec: v5ec(0x1) = CONST 
    0x5ee: v5ee(0x0) = CONST 
    0x5f0: v5f0(0x7) = CONST 
    0x5f2: v5f2(0x0) = CONST 
    0x5f5: v5f5 = SLOAD v5f0(0x7)
    0x5f7: v5f7(0x100) = CONST 
    0x5fa: v5fa(0x1) = EXP v5f7(0x100), v5f2(0x0)
    0x5fc: v5fc = DIV v5f5, v5fa(0x1)
    0x5fd: v5fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x612: v612 = AND v5fd(0xffffffffffffffffffffffffffffffffffffffff), v5fc
    0x613: v613(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x628: v628 = AND v613(0xffffffffffffffffffffffffffffffffffffffff), v612
    0x629: v629(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63e: v63e = AND v629(0xffffffffffffffffffffffffffffffffffffffff), v628
    0x640: MSTORE v5ee(0x0), v63e
    0x641: v641(0x20) = CONST 
    0x643: v643(0x20) = ADD v641(0x20), v5ee(0x0)
    0x646: MSTORE v643(0x20), v5ec(0x1)
    0x647: v647(0x20) = CONST 
    0x649: v649(0x40) = ADD v647(0x20), v643(0x20)
    0x64a: v64a(0x0) = CONST 
    0x64c: v64c = SHA3 v64a(0x0), v649(0x40)
    0x64d: v64d = SLOAD v64c
    0x64e: v64e(0x14a4) = CONST 
    0x654: v654(0xffffffff) = CONST 
    0x659: v659(0x14a4) = AND v654(0xffffffff), v64e(0x14a4)
    0x65a: v65a_0 = CALLPRIVATE v659(0x14a4), v545_0, v64d, v5e8(0x65b)

    Begin block 0x65b
    prev=[0x546], succ=[0x743]
    =================================
    0x65c: v65c(0x1) = CONST 
    0x65e: v65e(0x0) = CONST 
    0x660: v660(0x7) = CONST 
    0x662: v662(0x0) = CONST 
    0x665: v665 = SLOAD v660(0x7)
    0x667: v667(0x100) = CONST 
    0x66a: v66a(0x1) = EXP v667(0x100), v662(0x0)
    0x66c: v66c = DIV v665, v66a(0x1)
    0x66d: v66d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x682: v682 = AND v66d(0xffffffffffffffffffffffffffffffffffffffff), v66c
    0x683: v683(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x698: v698 = AND v683(0xffffffffffffffffffffffffffffffffffffffff), v682
    0x699: v699(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ae: v6ae = AND v699(0xffffffffffffffffffffffffffffffffffffffff), v698
    0x6b0: MSTORE v65e(0x0), v6ae
    0x6b1: v6b1(0x20) = CONST 
    0x6b3: v6b3(0x20) = ADD v6b1(0x20), v65e(0x0)
    0x6b6: MSTORE v6b3(0x20), v65c(0x1)
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9(0x40) = ADD v6b7(0x20), v6b3(0x20)
    0x6ba: v6ba(0x0) = CONST 
    0x6bc: v6bc = SHA3 v6ba(0x0), v6b9(0x40)
    0x6bf: SSTORE v6bc, v65a_0
    0x6c1: v6c1(0x5) = CONST 
    0x6c3: v6c3(0x0) = CONST 
    0x6c6: v6c6 = SLOAD v6c1(0x5)
    0x6cb: v6cb(0x1) = CONST 
    0x6cd: v6cd = ADD v6cb(0x1), v6c6
    0x6d1: SSTORE v6c1(0x5), v6cd
    0x6d4: v6d4(0x6) = CONST 
    0x6d8: SSTORE v6d4(0x6), v52e_0
    0x6da: v6da(0x0) = CONST 
    0x6de: v6de = SLOAD v6da(0x0)
    0x6e0: v6e0(0x100) = CONST 
    0x6e3: v6e3(0x1) = EXP v6e0(0x100), v6da(0x0)
    0x6e5: v6e5 = DIV v6de, v6e3(0x1)
    0x6e6: v6e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fb: v6fb = AND v6e6(0xffffffffffffffffffffffffffffffffffffffff), v6e5
    0x6fc: v6fc(0x7) = CONST 
    0x6fe: v6fe(0x0) = CONST 
    0x700: v700(0x100) = CONST 
    0x703: v703(0x1) = EXP v700(0x100), v6fe(0x0)
    0x705: v705 = SLOAD v6fc(0x7)
    0x707: v707(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x71c: v71c(0xffffffffffffffffffffffffffffffffffffffff) = MUL v707(0xffffffffffffffffffffffffffffffffffffffff), v703(0x1)
    0x71d: v71d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v71c(0xffffffffffffffffffffffffffffffffffffffff)
    0x71e: v71e = AND v71d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v705
    0x721: v721(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x736: v736 = AND v721(0xffffffffffffffffffffffffffffffffffffffff), v6fb
    0x737: v737 = MUL v736, v703(0x1)
    0x738: v738 = OR v737, v71e
    0x73a: SSTORE v6fc(0x7), v738
    0x73c: v73c(0x743) = CONST 
    0x73f: v73f(0x14c2) = CONST 
    0x742: v742_0 = CALLPRIVATE v73f(0x14c2), v73c(0x743)

    Begin block 0x743
    prev=[0x65b], succ=[0x836]
    =================================
    0x744: v744(0x8) = CONST 
    0x748: SSTORE v744(0x8), v742_0
    0x74a: v74a(0x5aec57d81928b24d30b1a2aec0d23d693412c37d7ec106b5d8259413716bb1f4) = CONST 
    0x76b: v76b = TIMESTAMP 
    0x76c: v76c(0x5) = CONST 
    0x76e: v76e = SLOAD v76c(0x5)
    0x76f: v76f(0x6) = CONST 
    0x771: v771 = SLOAD v76f(0x6)
    0x772: v772(0x40) = CONST 
    0x774: v774 = MLOAD v772(0x40)
    0x778: MSTORE v774, v76b
    0x779: v779(0x20) = CONST 
    0x77b: v77b = ADD v779(0x20), v774
    0x77e: MSTORE v77b, v76e
    0x77f: v77f(0x20) = CONST 
    0x781: v781 = ADD v77f(0x20), v77b
    0x784: MSTORE v781, v771
    0x785: v785(0x20) = CONST 
    0x787: v787 = ADD v785(0x20), v781
    0x78d: v78d(0x40) = CONST 
    0x78f: v78f = MLOAD v78d(0x40)
    0x792: v792 = SUB v787, v78f
    0x794: LOG1 v78f, v792, v74a(0x5aec57d81928b24d30b1a2aec0d23d693412c37d7ec106b5d8259413716bb1f4)
    0x795: v795(0xbd3bef4119f7e7b91bc2fa8eed6d40200c45e56c56baf269caf281361e7c4760) = CONST 
    0x7b6: v7b6 = TIMESTAMP 
    0x7b7: v7b7(0x7) = CONST 
    0x7b9: v7b9(0x0) = CONST 
    0x7bc: v7bc = SLOAD v7b7(0x7)
    0x7be: v7be(0x100) = CONST 
    0x7c1: v7c1(0x1) = EXP v7be(0x100), v7b9(0x0)
    0x7c3: v7c3 = DIV v7bc, v7c1(0x1)
    0x7c4: v7c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d9: v7d9 = AND v7c4(0xffffffffffffffffffffffffffffffffffffffff), v7c3
    0x7da: v7da(0x6) = CONST 
    0x7dc: v7dc = SLOAD v7da(0x6)
    0x7dd: v7dd(0x8) = CONST 
    0x7df: v7df = SLOAD v7dd(0x8)
    0x7e0: v7e0(0x40) = CONST 
    0x7e2: v7e2 = MLOAD v7e0(0x40)
    0x7e6: MSTORE v7e2, v7b6
    0x7e7: v7e7(0x20) = CONST 
    0x7e9: v7e9 = ADD v7e7(0x20), v7e2
    0x7eb: v7eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x800: v800 = AND v7eb(0xffffffffffffffffffffffffffffffffffffffff), v7d9
    0x801: v801(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x816: v816 = AND v801(0xffffffffffffffffffffffffffffffffffffffff), v800
    0x818: MSTORE v7e9, v816
    0x819: v819(0x20) = CONST 
    0x81b: v81b = ADD v819(0x20), v7e9
    0x81e: MSTORE v81b, v7dc
    0x81f: v81f(0x20) = CONST 
    0x821: v821 = ADD v81f(0x20), v81b
    0x824: MSTORE v821, v7df
    0x825: v825(0x20) = CONST 
    0x827: v827 = ADD v825(0x20), v821
    0x82e: v82e(0x40) = CONST 
    0x830: v830 = MLOAD v82e(0x40)
    0x833: v833 = SUB v827, v830
    0x835: LOG1 v830, v833, v795(0xbd3bef4119f7e7b91bc2fa8eed6d40200c45e56c56baf269caf281361e7c4760)
    0x2aee: v2aee(0x836) = CONST 
    0x2b0e: JUMP v2aee(0x836)

    Begin block 0x836
    prev=[0x4f1, 0x743], succ=[0x852]
    =================================
    0x837: v837(0x860) = CONST 
    0x83a: v83a(0x3e8) = CONST 
    0x83d: v83d(0x852) = CONST 
    0x840: v840(0x5) = CONST 
    0x842: v842(0x6) = CONST 
    0x844: v844 = SLOAD v842(0x6)
    0x845: v845(0x1435) = CONST 
    0x84b: v84b(0xffffffff) = CONST 
    0x850: v850(0x1435) = AND v84b(0xffffffff), v845(0x1435)
    0x851: v851_0 = CALLPRIVATE v850(0x1435), v840(0x5), v844, v83d(0x852)

    Begin block 0x852
    prev=[0x836], succ=[0x860]
    =================================
    0x853: v853(0x1470) = CONST 
    0x859: v859(0xffffffff) = CONST 
    0x85e: v85e(0x1470) = AND v859(0xffffffff), v853(0x1470)
    0x85f: v85f_0 = CALLPRIVATE v85e(0x1470), v83a(0x3e8), v851_0, v837(0x860)

    Begin block 0x860
    prev=[0x852], succ=[0x87b]
    =================================
    0x863: v863(0x889) = CONST 
    0x866: v866(0x64) = CONST 
    0x868: v868(0x87b) = CONST 
    0x86b: v86b(0x5) = CONST 
    0x86d: v86d = CALLVALUE 
    0x86e: v86e(0x1435) = CONST 
    0x874: v874(0xffffffff) = CONST 
    0x879: v879(0x1435) = AND v874(0xffffffff), v86e(0x1435)
    0x87a: v87a_0 = CALLPRIVATE v879(0x1435), v86b(0x5), v86d, v868(0x87b)

    Begin block 0x87b
    prev=[0x860], succ=[0x889]
    =================================
    0x87c: v87c(0x1470) = CONST 
    0x882: v882(0xffffffff) = CONST 
    0x887: v887(0x1470) = AND v882(0xffffffff), v87c(0x1470)
    0x888: v888_0 = CALLPRIVATE v887(0x1470), v866(0x64), v87a_0, v863(0x889)

    Begin block 0x889
    prev=[0x87b], succ=[0x8a4]
    =================================
    0x88c: v88c(0x8b2) = CONST 
    0x88f: v88f(0x64) = CONST 
    0x891: v891(0x8a4) = CONST 
    0x894: v894(0x14) = CONST 
    0x896: v896 = CALLVALUE 
    0x897: v897(0x1435) = CONST 
    0x89d: v89d(0xffffffff) = CONST 
    0x8a2: v8a2(0x1435) = AND v89d(0xffffffff), v897(0x1435)
    0x8a3: v8a3_0 = CALLPRIVATE v8a2(0x1435), v894(0x14), v896, v891(0x8a4)

    Begin block 0x8a4
    prev=[0x889], succ=[0x8b2]
    =================================
    0x8a5: v8a5(0x1470) = CONST 
    0x8ab: v8ab(0xffffffff) = CONST 
    0x8b0: v8b0(0x1470) = AND v8ab(0xffffffff), v8a5(0x1470)
    0x8b1: v8b1_0 = CALLPRIVATE v8b0(0x1470), v88f(0x64), v8a3_0, v88c(0x8b2)

    Begin block 0x8b2
    prev=[0x8a4], succ=[0x8cb]
    =================================
    0x8b5: v8b5(0x8d9) = CONST 
    0x8b9: v8b9(0x8cb) = CONST 
    0x8bd: v8bd = CALLVALUE 
    0x8be: v8be(0x148b) = CONST 
    0x8c4: v8c4(0xffffffff) = CONST 
    0x8c9: v8c9(0x148b) = AND v8c4(0xffffffff), v8be(0x148b)
    0x8ca: v8ca_0 = CALLPRIVATE v8c9(0x148b), v888_0, v8bd, v8b9(0x8cb)

    Begin block 0x8cb
    prev=[0x8b2], succ=[0x8d9]
    =================================
    0x8cc: v8cc(0x148b) = CONST 
    0x8d2: v8d2(0xffffffff) = CONST 
    0x8d7: v8d7(0x148b) = AND v8d2(0xffffffff), v8cc(0x148b)
    0x8d8: v8d8_0 = CALLPRIVATE v8d7(0x148b), v8b1_0, v8ca_0, v8b5(0x8d9)

    Begin block 0x8d9
    prev=[0x8cb], succ=[0x94e]
    =================================
    0x8dc: v8dc(0x94e) = CONST 
    0x8e0: v8e0(0x1) = CONST 
    0x8e2: v8e2(0x0) = CONST 
    0x8e5: v8e5(0x0) = CONST 
    0x8e8: v8e8 = SLOAD v8e2(0x0)
    0x8ea: v8ea(0x100) = CONST 
    0x8ed: v8ed(0x1) = EXP v8ea(0x100), v8e5(0x0)
    0x8ef: v8ef = DIV v8e8, v8ed(0x1)
    0x8f0: v8f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x905: v905 = AND v8f0(0xffffffffffffffffffffffffffffffffffffffff), v8ef
    0x906: v906(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91b: v91b = AND v906(0xffffffffffffffffffffffffffffffffffffffff), v905
    0x91c: v91c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x931: v931 = AND v91c(0xffffffffffffffffffffffffffffffffffffffff), v91b
    0x933: MSTORE v8e2(0x0), v931
    0x934: v934(0x20) = CONST 
    0x936: v936(0x20) = ADD v934(0x20), v8e2(0x0)
    0x939: MSTORE v936(0x20), v8e0(0x1)
    0x93a: v93a(0x20) = CONST 
    0x93c: v93c(0x40) = ADD v93a(0x20), v936(0x20)
    0x93d: v93d(0x0) = CONST 
    0x93f: v93f = SHA3 v93d(0x0), v93c(0x40)
    0x940: v940 = SLOAD v93f
    0x941: v941(0x14a4) = CONST 
    0x947: v947(0xffffffff) = CONST 
    0x94c: v94c(0x14a4) = AND v947(0xffffffff), v941(0x14a4)
    0x94d: v94d_0 = CALLPRIVATE v94c(0x14a4), v888_0, v940, v8dc(0x94e)

    Begin block 0x94e
    prev=[0x8d9], succ=[0x9c7]
    =================================
    0x94f: v94f(0x1) = CONST 
    0x951: v951(0x0) = CONST 
    0x954: v954(0x0) = CONST 
    0x957: v957 = SLOAD v951(0x0)
    0x959: v959(0x100) = CONST 
    0x95c: v95c(0x1) = EXP v959(0x100), v954(0x0)
    0x95e: v95e = DIV v957, v95c(0x1)
    0x95f: v95f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x974: v974 = AND v95f(0xffffffffffffffffffffffffffffffffffffffff), v95e
    0x975: v975(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98a: v98a = AND v975(0xffffffffffffffffffffffffffffffffffffffff), v974
    0x98b: v98b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a0: v9a0 = AND v98b(0xffffffffffffffffffffffffffffffffffffffff), v98a
    0x9a2: MSTORE v951(0x0), v9a0
    0x9a3: v9a3(0x20) = CONST 
    0x9a5: v9a5(0x20) = ADD v9a3(0x20), v951(0x0)
    0x9a8: MSTORE v9a5(0x20), v94f(0x1)
    0x9a9: v9a9(0x20) = CONST 
    0x9ab: v9ab(0x40) = ADD v9a9(0x20), v9a5(0x20)
    0x9ac: v9ac(0x0) = CONST 
    0x9ae: v9ae = SHA3 v9ac(0x0), v9ab(0x40)
    0x9b1: SSTORE v9ae, v94d_0
    0x9b3: v9b3(0x9c7) = CONST 
    0x9b7: v9b7(0x4) = CONST 
    0x9b9: v9b9 = SLOAD v9b7(0x4)
    0x9ba: v9ba(0x14a4) = CONST 
    0x9c0: v9c0(0xffffffff) = CONST 
    0x9c5: v9c5(0x14a4) = AND v9c0(0xffffffff), v9ba(0x14a4)
    0x9c6: v9c6_0 = CALLPRIVATE v9c5(0x14a4), v8b1_0, v9b9, v9b3(0x9c7)

    Begin block 0x9c7
    prev=[0x94e], succ=[0x9e2]
    =================================
    0x9c8: v9c8(0x4) = CONST 
    0x9cc: SSTORE v9c8(0x4), v9c6_0
    0x9ce: v9ce(0x9e2) = CONST 
    0x9d2: v9d2(0x6) = CONST 
    0x9d4: v9d4 = SLOAD v9d2(0x6)
    0x9d5: v9d5(0x14a4) = CONST 
    0x9db: v9db(0xffffffff) = CONST 
    0x9e0: v9e0(0x14a4) = AND v9db(0xffffffff), v9d5(0x14a4)
    0x9e1: v9e1_0 = CALLPRIVATE v9e0(0x14a4), v8d8_0, v9d4, v9ce(0x9e2)

    Begin block 0x9e2
    prev=[0x9c7], succ=[0xa6f, 0xa63c]
    =================================
    0x9e3: v9e3(0x6) = CONST 
    0x9e7: SSTORE v9e3(0x6), v9e1_0
    0x9e9: v9e9(0x3138d8d517460c959fb333d4e8d87ea984f1cf15d6742c02e2955dd27a622b70) = CONST 
    0xa0a: va0a = TIMESTAMP 
    0xa0b: va0b = CALLER 
    0xa0c: va0c = CALLVALUE 
    0xa0d: va0d(0x6) = CONST 
    0xa0f: va0f = SLOAD va0d(0x6)
    0xa10: va10(0x40) = CONST 
    0xa12: va12 = MLOAD va10(0x40)
    0xa16: MSTORE va12, va0a
    0xa17: va17(0x20) = CONST 
    0xa19: va19 = ADD va17(0x20), va12
    0xa1b: va1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa30: va30 = AND va1b(0xffffffffffffffffffffffffffffffffffffffff), va0b
    0xa31: va31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa46: va46 = AND va31(0xffffffffffffffffffffffffffffffffffffffff), va30
    0xa48: MSTORE va19, va46
    0xa49: va49(0x20) = CONST 
    0xa4b: va4b = ADD va49(0x20), va19
    0xa4e: MSTORE va4b, va0c
    0xa4f: va4f(0x20) = CONST 
    0xa51: va51 = ADD va4f(0x20), va4b
    0xa54: MSTORE va51, va0f
    0xa55: va55(0x20) = CONST 
    0xa57: va57 = ADD va55(0x20), va51
    0xa5e: va5e(0x40) = CONST 
    0xa60: va60 = MLOAD va5e(0x40)
    0xa63: va63 = SUB va57, va60
    0xa65: LOG1 va60, va63, v9e9(0x3138d8d517460c959fb333d4e8d87ea984f1cf15d6742c02e2955dd27a622b70)
    0xa67: va67 = CALLVALUE 
    0xa68: va68 = LT va67, v85f_0
    0xa69: va69 = ISZERO va68
    0xa6a: va6a = ISZERO va69
    0xa6b: va6b(0xa63c) = CONST 
    0xa6e: JUMPI va6b(0xa63c), va6a

    Begin block 0xa6f
    prev=[0x9e2], succ=[0xa81]
    =================================
    0xa6f: va6f(0xa81) = CONST 
    0xa73: va73 = CALLVALUE 
    0xa74: va74(0x1470) = CONST 
    0xa7a: va7a(0xffffffff) = CONST 
    0xa7f: va7f(0x1470) = AND va7a(0xffffffff), va74(0x1470)
    0xa80: va80_0 = CALLPRIVATE va7f(0x1470), v85f_0, va73, va6f(0xa81)

    Begin block 0xa81
    prev=[0xa6f], succ=[0xad5]
    =================================
    0xa84: va84(0xad5) = CONST 
    0xa88: va88(0x2) = CONST 
    0xa8a: va8a(0x0) = CONST 
    0xa8c: va8c = CALLER 
    0xa8d: va8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa2: vaa2 = AND va8d(0xffffffffffffffffffffffffffffffffffffffff), va8c
    0xaa3: vaa3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab8: vab8 = AND vaa3(0xffffffffffffffffffffffffffffffffffffffff), vaa2
    0xaba: MSTORE va8a(0x0), vab8
    0xabb: vabb(0x20) = CONST 
    0xabd: vabd(0x20) = ADD vabb(0x20), va8a(0x0)
    0xac0: MSTORE vabd(0x20), va88(0x2)
    0xac1: vac1(0x20) = CONST 
    0xac3: vac3(0x40) = ADD vac1(0x20), vabd(0x20)
    0xac4: vac4(0x0) = CONST 
    0xac6: vac6 = SHA3 vac4(0x0), vac3(0x40)
    0xac7: vac7 = SLOAD vac6
    0xac8: vac8(0x14a4) = CONST 
    0xace: vace(0xffffffff) = CONST 
    0xad3: vad3(0x14a4) = AND vace(0xffffffff), vac8(0x14a4)
    0xad4: vad4_0 = CALLPRIVATE vad3(0x14a4), va80_0, vac7, va84(0xad5)

    Begin block 0xad5
    prev=[0xa81], succ=[0xb2d]
    =================================
    0xad6: vad6(0x2) = CONST 
    0xad8: vad8(0x0) = CONST 
    0xada: vada = CALLER 
    0xadb: vadb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf0: vaf0 = AND vadb(0xffffffffffffffffffffffffffffffffffffffff), vada
    0xaf1: vaf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb06: vb06 = AND vaf1(0xffffffffffffffffffffffffffffffffffffffff), vaf0
    0xb08: MSTORE vad8(0x0), vb06
    0xb09: vb09(0x20) = CONST 
    0xb0b: vb0b(0x20) = ADD vb09(0x20), vad8(0x0)
    0xb0e: MSTORE vb0b(0x20), vad6(0x2)
    0xb0f: vb0f(0x20) = CONST 
    0xb11: vb11(0x40) = ADD vb0f(0x20), vb0b(0x20)
    0xb12: vb12(0x0) = CONST 
    0xb14: vb14 = SHA3 vb12(0x0), vb11(0x40)
    0xb17: SSTORE vb14, vad4_0
    0xb19: vb19(0xb2d) = CONST 
    0xb1d: vb1d(0x3) = CONST 
    0xb1f: vb1f = SLOAD vb1d(0x3)
    0xb20: vb20(0x14a4) = CONST 
    0xb26: vb26(0xffffffff) = CONST 
    0xb2b: vb2b(0x14a4) = AND vb26(0xffffffff), vb20(0x14a4)
    0xb2c: vb2c_0 = CALLPRIVATE vb2b(0x14a4), va80_0, vb1f, vb19(0xb2d)

    Begin block 0xb2d
    prev=[0xad5], succ=[0xb7c]
    =================================
    0xb2e: vb2e(0x3) = CONST 
    0xb32: SSTORE vb2e(0x3), vb2c_0
    0xb34: vb34 = CALLER 
    0xb35: vb35(0x7) = CONST 
    0xb37: vb37(0x0) = CONST 
    0xb39: vb39(0x100) = CONST 
    0xb3c: vb3c(0x1) = EXP vb39(0x100), vb37(0x0)
    0xb3e: vb3e = SLOAD vb35(0x7)
    0xb40: vb40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb55: vb55(0xffffffffffffffffffffffffffffffffffffffff) = MUL vb40(0xffffffffffffffffffffffffffffffffffffffff), vb3c(0x1)
    0xb56: vb56(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb55(0xffffffffffffffffffffffffffffffffffffffff)
    0xb57: vb57 = AND vb56(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb3e
    0xb5a: vb5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6f: vb6f = AND vb5a(0xffffffffffffffffffffffffffffffffffffffff), vb34
    0xb70: vb70 = MUL vb6f, vb3c(0x1)
    0xb71: vb71 = OR vb70, vb57
    0xb73: SSTORE vb35(0x7), vb71
    0xb75: vb75(0xb7c) = CONST 
    0xb78: vb78(0x14c2) = CONST 
    0xb7b: vb7b_0 = CALLPRIVATE vb78(0x14c2), vb75(0xb7c)

    Begin block 0xb7c
    prev=[0xb2d], succ=[0xa68a]
    =================================
    0xb7d: vb7d(0x8) = CONST 
    0xb81: SSTORE vb7d(0x8), vb7b_0
    0xb83: vb83(0xbd3bef4119f7e7b91bc2fa8eed6d40200c45e56c56baf269caf281361e7c4760) = CONST 
    0xba4: vba4 = TIMESTAMP 
    0xba5: vba5(0x7) = CONST 
    0xba7: vba7(0x0) = CONST 
    0xbaa: vbaa = SLOAD vba5(0x7)
    0xbac: vbac(0x100) = CONST 
    0xbaf: vbaf(0x1) = EXP vbac(0x100), vba7(0x0)
    0xbb1: vbb1 = DIV vbaa, vbaf(0x1)
    0xbb2: vbb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc7: vbc7 = AND vbb2(0xffffffffffffffffffffffffffffffffffffffff), vbb1
    0xbc8: vbc8(0x6) = CONST 
    0xbca: vbca = SLOAD vbc8(0x6)
    0xbcb: vbcb(0x8) = CONST 
    0xbcd: vbcd = SLOAD vbcb(0x8)
    0xbce: vbce(0x40) = CONST 
    0xbd0: vbd0 = MLOAD vbce(0x40)
    0xbd4: MSTORE vbd0, vba4
    0xbd5: vbd5(0x20) = CONST 
    0xbd7: vbd7 = ADD vbd5(0x20), vbd0
    0xbd9: vbd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbee: vbee = AND vbd9(0xffffffffffffffffffffffffffffffffffffffff), vbc7
    0xbef: vbef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc04: vc04 = AND vbef(0xffffffffffffffffffffffffffffffffffffffff), vbee
    0xc06: MSTORE vbd7, vc04
    0xc07: vc07(0x20) = CONST 
    0xc09: vc09 = ADD vc07(0x20), vbd7
    0xc0c: MSTORE vc09, vbca
    0xc0d: vc0d(0x20) = CONST 
    0xc0f: vc0f = ADD vc0d(0x20), vc09
    0xc12: MSTORE vc0f, vbcd
    0xc13: vc13(0x20) = CONST 
    0xc15: vc15 = ADD vc13(0x20), vc0f
    0xc1c: vc1c(0x40) = CONST 
    0xc1e: vc1e = MLOAD vc1c(0x40)
    0xc21: vc21 = SUB vc15, vc1e
    0xc23: LOG1 vc1e, vc21, vb83(0xbd3bef4119f7e7b91bc2fa8eed6d40200c45e56c56baf269caf281361e7c4760)
    0x34ee: v34ee(0xa68a) = CONST 
    0x350e: JUMP v34ee(0xa68a)

    Begin block 0xa68a
    prev=[0xb7c], succ=[]
    =================================
    0xa692: RETURNPRIVATE v4f1arg0

    Begin block 0xa63c
    prev=[0x9e2], succ=[]
    =================================
    0xa644: RETURNPRIVATE v4f1arg0

}

