// ---- Gigahorse recovered facts ----
// Contract: b05_contract_105
// Public functions (8):
//   balances(address)  [0x27e235e3]
//   fallback()  [0x00000000]
//   mintarget()  [0x977ab3c2]
//   owner()  [0x8da5cb5b]
//   setMinTarget(uint256)  [0x248e1993]
//   setTarget(uint256)  [0xb480eac0]
//   targets(address)  [0x562c4784]
//   withdrawMoney(uint256)  [0x54876921]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (3):
//   setMinTarget(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setTarget(uint256) guarded by 0x2
//   withdrawMoney(uint256) guarded by 0x2
//   withdrawMoney(uint256) guarded by 0x3
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x94e0]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x44e0: v44e0(0x94e0) = CONST 
    0x4500: JUMPI v44e0(0x94e0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x9ee0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x248e1993) = CONST 
    0x3c: v3c = EQ v37(0x248e1993), v35
    0x4ee0: v4ee0(0x9ee0) = CONST 
    0x4f00: JUMPI v4ee0(0x9ee0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xa8e0]
    =================================
    0x42: v42(0x27e235e3) = CONST 
    0x47: v47 = EQ v42(0x27e235e3), v35
    0x58e0: v58e0(0xa8e0) = CONST 
    0x5900: JUMPI v58e0(0xa8e0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xb2e0]
    =================================
    0x4d: v4d(0x54876921) = CONST 
    0x52: v52 = EQ v4d(0x54876921), v35
    0x62e0: v62e0(0xb2e0) = CONST 
    0x6300: JUMPI v62e0(0xb2e0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xbce0]
    =================================
    0x58: v58(0x562c4784) = CONST 
    0x5d: v5d = EQ v58(0x562c4784), v35
    0x6ce0: v6ce0(0xbce0) = CONST 
    0x6d00: JUMPI v6ce0(0xbce0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xc6e0]
    =================================
    0x63: v63(0x8da5cb5b) = CONST 
    0x68: v68 = EQ v63(0x8da5cb5b), v35
    0x76e0: v76e0(0xc6e0) = CONST 
    0x7700: JUMPI v76e0(0xc6e0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xd0e0]
    =================================
    0x6e: v6e(0x977ab3c2) = CONST 
    0x73: v73 = EQ v6e(0x977ab3c2), v35
    0x80e0: v80e0(0xd0e0) = CONST 
    0x8100: JUMPI v80e0(0xd0e0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x94e0, 0xdae0]
    =================================
    0x79: v79(0xb480eac0) = CONST 
    0x7e: v7e = EQ v79(0xb480eac0), v35
    0x8ae0: v8ae0(0xdae0) = CONST 
    0x8b00: JUMPI v8ae0(0xdae0), v7e

    Begin block 0x94e0
    prev=[0x0, 0x78], succ=[]
    =================================
    0x9500: v9500(0x83) = CONST 
    0x9520: CALLPRIVATE v9500(0x83)

    Begin block 0xdae0
    prev=[0x78], succ=[]
    =================================
    0xdb00: vdb00(0x21b) = CONST 
    0xdb20: CALLPRIVATE vdb00(0x21b)

    Begin block 0xd0e0
    prev=[0x6d], succ=[]
    =================================
    0xd100: vd100(0x1f2) = CONST 
    0xd120: CALLPRIVATE vd100(0x1f2)

    Begin block 0xc6e0
    prev=[0x62], succ=[]
    =================================
    0xc700: vc700(0x19d) = CONST 
    0xc720: CALLPRIVATE vc700(0x19d)

    Begin block 0xbce0
    prev=[0x57], succ=[]
    =================================
    0xbd00: vbd00(0x150) = CONST 
    0xbd20: CALLPRIVATE vbd00(0x150)

    Begin block 0xb2e0
    prev=[0x4c], succ=[]
    =================================
    0xb300: vb300(0x115) = CONST 
    0xb320: CALLPRIVATE vb300(0x115)

    Begin block 0xa8e0
    prev=[0x41], succ=[]
    =================================
    0xa900: va900(0xc8) = CONST 
    0xa920: CALLPRIVATE va900(0xc8)

    Begin block 0x9ee0
    prev=[0xd], succ=[]
    =================================
    0x9f00: v9f00(0x8d) = CONST 
    0x9f20: CALLPRIVATE v9f00(0x8d)

}

function withdrawMoney(uint256)() public {
    Begin block 0x115
    prev=[], succ=[0x11c, 0x120]
    =================================
    0x116: v116 = CALLVALUE 
    0x117: v117 = ISZERO v116
    0x118: v118(0x120) = CONST 
    0x11b: JUMPI v118(0x120), v117

    Begin block 0x11c
    prev=[0x115], succ=[]
    =================================
    0x11c: v11c(0x0) = CONST 
    0x11f: REVERT v11c(0x0), v11c(0x0)

    Begin block 0x120
    prev=[0x115], succ=[0x3be]
    =================================
    0x121: v121(0x136) = CONST 
    0x124: v124(0x4) = CONST 
    0x128: v128 = CALLDATALOAD v124(0x4)
    0x12a: v12a(0x20) = CONST 
    0x12c: v12c(0x24) = ADD v12a(0x20), v124(0x4)
    0x132: v132(0x3be) = CONST 
    0x135: JUMP v132(0x3be)

    Begin block 0x3be
    prev=[0x120], succ=[0x3cc, 0x44e]
    =================================
    0x3bf: v3bf(0x0) = CONST 
    0x3c2: v3c2(0x0) = CONST 
    0x3c5: v3c5 = GT v128, v3c2(0x0)
    0x3c6: v3c6 = ISZERO v3c5
    0x3c8: v3c8(0x44e) = CONST 
    0x3cb: JUMPI v3c8(0x44e), v3c6

    Begin block 0x3cc
    prev=[0x3be], succ=[0x44e]
    =================================
    0x3cd: v3cd(0x3) = CONST 
    0x3cf: v3cf(0x0) = CONST 
    0x3d1: v3d1 = CALLER 
    0x3d2: v3d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e7: v3e7 = AND v3d2(0xffffffffffffffffffffffffffffffffffffffff), v3d1
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fd: v3fd = AND v3e8(0xffffffffffffffffffffffffffffffffffffffff), v3e7
    0x3ff: MSTORE v3cf(0x0), v3fd
    0x400: v400(0x20) = CONST 
    0x402: v402(0x20) = ADD v400(0x20), v3cf(0x0)
    0x405: MSTORE v402(0x20), v3cd(0x3)
    0x406: v406(0x20) = CONST 
    0x408: v408(0x40) = ADD v406(0x20), v402(0x20)
    0x409: v409(0x0) = CONST 
    0x40b: v40b = SHA3 v409(0x0), v408(0x40)
    0x40c: v40c = SLOAD v40b
    0x40d: v40d(0x2) = CONST 
    0x40f: v40f(0x0) = CONST 
    0x411: v411 = CALLER 
    0x412: v412(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x427: v427 = AND v412(0xffffffffffffffffffffffffffffffffffffffff), v411
    0x428: v428(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43d: v43d = AND v428(0xffffffffffffffffffffffffffffffffffffffff), v427
    0x43f: MSTORE v40f(0x0), v43d
    0x440: v440(0x20) = CONST 
    0x442: v442(0x20) = ADD v440(0x20), v40f(0x0)
    0x445: MSTORE v442(0x20), v40d(0x2)
    0x446: v446(0x20) = CONST 
    0x448: v448(0x40) = ADD v446(0x20), v442(0x20)
    0x449: v449(0x0) = CONST 
    0x44b: v44b = SHA3 v449(0x0), v448(0x40)
    0x44c: v44c = SLOAD v44b
    0x44d: v44d = LT v44c, v40c
    0xe40: ve40(0x44e) = CONST 
    0xe60: JUMP ve40(0x44e)

    Begin block 0x44e
    prev=[0x3be, 0x3cc], succ=[0x454, 0x497]
    =================================
    0x44e_0x0: v44e_0 = PHI v3c6, v44d
    0x450: v450(0x497) = CONST 
    0x453: JUMPI v450(0x497), v44e_0

    Begin block 0x454
    prev=[0x44e], succ=[0x497]
    =================================
    0x456: v456(0x2) = CONST 
    0x458: v458(0x0) = CONST 
    0x45a: v45a = CALLER 
    0x45b: v45b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x470: v470 = AND v45b(0xffffffffffffffffffffffffffffffffffffffff), v45a
    0x471: v471(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x486: v486 = AND v471(0xffffffffffffffffffffffffffffffffffffffff), v470
    0x488: MSTORE v458(0x0), v486
    0x489: v489(0x20) = CONST 
    0x48b: v48b(0x20) = ADD v489(0x20), v458(0x0)
    0x48e: MSTORE v48b(0x20), v456(0x2)
    0x48f: v48f(0x20) = CONST 
    0x491: v491(0x40) = ADD v48f(0x20), v48b(0x20)
    0x492: v492(0x0) = CONST 
    0x494: v494 = SHA3 v492(0x0), v491(0x40)
    0x495: v495 = SLOAD v494
    0x496: v496 = LT v495, v128
    0x1840: v1840(0x497) = CONST 
    0x1860: JUMP v1840(0x497)

    Begin block 0x497
    prev=[0x44e, 0x454], succ=[0x49d, 0x4a1]
    =================================
    0x497_0x0: v497_0 = PHI v3c6, v44d, v496
    0x498: v498 = ISZERO v497_0
    0x499: v499(0x4a1) = CONST 
    0x49c: JUMPI v499(0x4a1), v498

    Begin block 0x49d
    prev=[0x497], succ=[]
    =================================
    0x49d: v49d(0x0) = CONST 
    0x4a0: REVERT v49d(0x0), v49d(0x0)

    Begin block 0x4a1
    prev=[0x497], succ=[0x4fc, 0x4fd]
    =================================
    0x4a3: v4a3(0x2) = CONST 
    0x4a5: v4a5(0x0) = CONST 
    0x4a7: v4a7 = CALLER 
    0x4a8: v4a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bd: v4bd = AND v4a8(0xffffffffffffffffffffffffffffffffffffffff), v4a7
    0x4be: v4be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d3: v4d3 = AND v4be(0xffffffffffffffffffffffffffffffffffffffff), v4bd
    0x4d5: MSTORE v4a5(0x0), v4d3
    0x4d6: v4d6(0x20) = CONST 
    0x4d8: v4d8(0x20) = ADD v4d6(0x20), v4a5(0x0)
    0x4db: MSTORE v4d8(0x20), v4a3(0x2)
    0x4dc: v4dc(0x20) = CONST 
    0x4de: v4de(0x40) = ADD v4dc(0x20), v4d8(0x20)
    0x4df: v4df(0x0) = CONST 
    0x4e1: v4e1 = SHA3 v4df(0x0), v4de(0x40)
    0x4e2: v4e2(0x0) = CONST 
    0x4e6: v4e6 = SLOAD v4e1
    0x4e7: v4e7 = SUB v4e6, v128
    0x4ed: SSTORE v4e1, v4e7
    0x4ef: v4ef(0x64) = CONST 
    0x4f1: v4f1(0x2) = CONST 
    0x4f4: v4f4 = MUL v128, v4f1(0x2)
    0x4f6: v4f6(0x0) = ISZERO v4ef(0x64)
    0x4f7: v4f7(0x1) = ISZERO v4f6(0x0)
    0x4f8: v4f8(0x4fd) = CONST 
    0x4fb: JUMPI v4f8(0x4fd), v4f7(0x1)

    Begin block 0x4fc
    prev=[0x4a1], succ=[]
    =================================
    0x4fc: THROW 

    Begin block 0x4fd
    prev=[0x4a1], succ=[0x5ac, 0x5b0]
    =================================
    0x4fe: v4fe = DIV v4f4, v4ef(0x64)
    0x502: v502(0x2) = CONST 
    0x504: v504(0x0) = CONST 
    0x507: v507(0x0) = CONST 
    0x50a: v50a = SLOAD v504(0x0)
    0x50c: v50c(0x100) = CONST 
    0x50f: v50f(0x1) = EXP v50c(0x100), v507(0x0)
    0x511: v511 = DIV v50a, v50f(0x1)
    0x512: v512(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x527: v527 = AND v512(0xffffffffffffffffffffffffffffffffffffffff), v511
    0x528: v528(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x53d: v53d = AND v528(0xffffffffffffffffffffffffffffffffffffffff), v527
    0x53e: v53e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x553: v553 = AND v53e(0xffffffffffffffffffffffffffffffffffffffff), v53d
    0x555: MSTORE v504(0x0), v553
    0x556: v556(0x20) = CONST 
    0x558: v558(0x20) = ADD v556(0x20), v504(0x0)
    0x55b: MSTORE v558(0x20), v502(0x2)
    0x55c: v55c(0x20) = CONST 
    0x55e: v55e(0x40) = ADD v55c(0x20), v558(0x20)
    0x55f: v55f(0x0) = CONST 
    0x561: v561 = SHA3 v55f(0x0), v55e(0x40)
    0x562: v562(0x0) = CONST 
    0x566: v566 = SLOAD v561
    0x567: v567 = ADD v566, v4fe
    0x56d: SSTORE v561, v567
    0x56f: v56f = CALLER 
    0x570: v570(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x585: v585 = AND v570(0xffffffffffffffffffffffffffffffffffffffff), v56f
    0x586: v586(0x8fc) = CONST 
    0x58b: v58b = SUB v128, v4fe
    0x58e: v58e = ISZERO v58b
    0x58f: v58f = MUL v58e, v586(0x8fc)
    0x591: v591(0x40) = CONST 
    0x593: v593 = MLOAD v591(0x40)
    0x594: v594(0x0) = CONST 
    0x596: v596(0x40) = CONST 
    0x598: v598 = MLOAD v596(0x40)
    0x59b: v59b = SUB v593, v598
    0x5a0: v5a0 = CALL v58f, v585, v58b, v598, v59b, v598, v594(0x0)
    0x5a6: v5a6 = ISZERO v5a0
    0x5a7: v5a7 = ISZERO v5a6
    0x5a8: v5a8(0x5b0) = CONST 
    0x5ab: JUMPI v5a8(0x5b0), v5a7

    Begin block 0x5ac
    prev=[0x4fd], succ=[]
    =================================
    0x5ac: v5ac(0x0) = CONST 
    0x5af: REVERT v5ac(0x0), v5ac(0x0)

    Begin block 0x5b0
    prev=[0x4fd], succ=[0x136]
    =================================
    0x5b1: v5b1 = CALLER 
    0x5b2: v5b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c7: v5c7 = AND v5b2(0xffffffffffffffffffffffffffffffffffffffff), v5b1
    0x5c8: v5c8(0x7084f5476618d8e60b11ef0d7d3f06914655adb8793e28ff7f018d4c76d505d5) = CONST 
    0x5ea: v5ea(0x40) = CONST 
    0x5ec: v5ec = MLOAD v5ea(0x40)
    0x5f0: MSTORE v5ec, v128
    0x5f1: v5f1(0x20) = CONST 
    0x5f3: v5f3 = ADD v5f1(0x20), v5ec
    0x5f7: v5f7(0x40) = CONST 
    0x5f9: v5f9 = MLOAD v5f7(0x40)
    0x5fc: v5fc = SUB v5f3, v5f9
    0x5fe: LOG2 v5f9, v5fc, v5c8(0x7084f5476618d8e60b11ef0d7d3f06914655adb8793e28ff7f018d4c76d505d5), v5c7
    0x5ff: v5ff(0x1) = CONST 
    0x607: JUMP v121(0x136)

    Begin block 0x136
    prev=[0x5b0], succ=[]
    =================================
    0x137: v137(0x40) = CONST 
    0x139: v139 = MLOAD v137(0x40)
    0x13c: v13c = ISZERO v5ff(0x1)
    0x13d: v13d = ISZERO v13c
    0x13e: v13e = ISZERO v13d
    0x13f: v13f = ISZERO v13e
    0x141: MSTORE v139, v13f
    0x142: v142(0x20) = CONST 
    0x144: v144 = ADD v142(0x20), v139
    0x148: v148(0x40) = CONST 
    0x14a: v14a = MLOAD v148(0x40)
    0x14d: v14d = SUB v144, v14a
    0x14f: RETURN v14a, v14d

}

function targets(address)() public {
    Begin block 0x150
    prev=[], succ=[0x157, 0x15b]
    =================================
    0x151: v151 = CALLVALUE 
    0x152: v152 = ISZERO v151
    0x153: v153(0x15b) = CONST 
    0x156: JUMPI v153(0x15b), v152

    Begin block 0x157
    prev=[0x150], succ=[]
    =================================
    0x157: v157(0x0) = CONST 
    0x15a: REVERT v157(0x0), v157(0x0)

    Begin block 0x15b
    prev=[0x150], succ=[0x608]
    =================================
    0x15c: v15c(0x187) = CONST 
    0x15f: v15f(0x4) = CONST 
    0x163: v163 = CALLDATALOAD v15f(0x4)
    0x164: v164(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x179: v179 = AND v164(0xffffffffffffffffffffffffffffffffffffffff), v163
    0x17b: v17b(0x20) = CONST 
    0x17d: v17d(0x24) = ADD v17b(0x20), v15f(0x4)
    0x183: v183(0x608) = CONST 
    0x186: JUMP v183(0x608)

    Begin block 0x608
    prev=[0x15b], succ=[0x187]
    =================================
    0x609: v609(0x3) = CONST 
    0x60b: v60b(0x20) = CONST 
    0x60d: MSTORE v60b(0x20), v609(0x3)
    0x60f: v60f(0x0) = CONST 
    0x611: MSTORE v60f(0x0), v179
    0x612: v612(0x40) = CONST 
    0x614: v614(0x0) = CONST 
    0x616: v616 = SHA3 v614(0x0), v612(0x40)
    0x617: v617(0x0) = CONST 
    0x61d: v61d = SLOAD v616
    0x61f: JUMP v15c(0x187)

    Begin block 0x187
    prev=[0x608], succ=[]
    =================================
    0x188: v188(0x40) = CONST 
    0x18a: v18a = MLOAD v188(0x40)
    0x18e: MSTORE v18a, v61d
    0x18f: v18f(0x20) = CONST 
    0x191: v191 = ADD v18f(0x20), v18a
    0x195: v195(0x40) = CONST 
    0x197: v197 = MLOAD v195(0x40)
    0x19a: v19a = SUB v191, v197
    0x19c: RETURN v197, v19a

}

function owner()() public {
    Begin block 0x19d
    prev=[], succ=[0x1a4, 0x1a8]
    =================================
    0x19e: v19e = CALLVALUE 
    0x19f: v19f = ISZERO v19e
    0x1a0: v1a0(0x1a8) = CONST 
    0x1a3: JUMPI v1a0(0x1a8), v19f

    Begin block 0x1a4
    prev=[0x19d], succ=[]
    =================================
    0x1a4: v1a4(0x0) = CONST 
    0x1a7: REVERT v1a4(0x0), v1a4(0x0)

    Begin block 0x1a8
    prev=[0x19d], succ=[0x620]
    =================================
    0x1a9: v1a9(0x1b0) = CONST 
    0x1ac: v1ac(0x620) = CONST 
    0x1af: JUMP v1ac(0x620)

    Begin block 0x620
    prev=[0x1a8], succ=[0x1b0]
    =================================
    0x621: v621(0x0) = CONST 
    0x625: v625 = SLOAD v621(0x0)
    0x627: v627(0x100) = CONST 
    0x62a: v62a(0x1) = EXP v627(0x100), v621(0x0)
    0x62c: v62c = DIV v625, v62a(0x1)
    0x62d: v62d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x642: v642 = AND v62d(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x644: JUMP v1a9(0x1b0)

    Begin block 0x1b0
    prev=[0x620], succ=[]
    =================================
    0x1b1: v1b1(0x40) = CONST 
    0x1b3: v1b3 = MLOAD v1b1(0x40)
    0x1b6: v1b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cb: v1cb = AND v1b6(0xffffffffffffffffffffffffffffffffffffffff), v642
    0x1cc: v1cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e1: v1e1 = AND v1cc(0xffffffffffffffffffffffffffffffffffffffff), v1cb
    0x1e3: MSTORE v1b3, v1e1
    0x1e4: v1e4(0x20) = CONST 
    0x1e6: v1e6 = ADD v1e4(0x20), v1b3
    0x1ea: v1ea(0x40) = CONST 
    0x1ec: v1ec = MLOAD v1ea(0x40)
    0x1ef: v1ef = SUB v1e6, v1ec
    0x1f1: RETURN v1ec, v1ef

}

function mintarget()() public {
    Begin block 0x1f2
    prev=[], succ=[0x1f9, 0x1fd]
    =================================
    0x1f3: v1f3 = CALLVALUE 
    0x1f4: v1f4 = ISZERO v1f3
    0x1f5: v1f5(0x1fd) = CONST 
    0x1f8: JUMPI v1f5(0x1fd), v1f4

    Begin block 0x1f9
    prev=[0x1f2], succ=[]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: REVERT v1f9(0x0), v1f9(0x0)

    Begin block 0x1fd
    prev=[0x1f2], succ=[0x645]
    =================================
    0x1fe: v1fe(0x205) = CONST 
    0x201: v201(0x645) = CONST 
    0x204: JUMP v201(0x645)

    Begin block 0x645
    prev=[0x1fd], succ=[0x205]
    =================================
    0x646: v646(0x1) = CONST 
    0x648: v648 = SLOAD v646(0x1)
    0x64a: JUMP v1fe(0x205)

    Begin block 0x205
    prev=[0x645], succ=[]
    =================================
    0x206: v206(0x40) = CONST 
    0x208: v208 = MLOAD v206(0x40)
    0x20c: MSTORE v208, v648
    0x20d: v20d(0x20) = CONST 
    0x20f: v20f = ADD v20d(0x20), v208
    0x213: v213(0x40) = CONST 
    0x215: v215 = MLOAD v213(0x40)
    0x218: v218 = SUB v20f, v215
    0x21a: RETURN v215, v218

}

function setTarget(uint256)() public {
    Begin block 0x21b
    prev=[], succ=[0x222, 0x226]
    =================================
    0x21c: v21c = CALLVALUE 
    0x21d: v21d = ISZERO v21c
    0x21e: v21e(0x226) = CONST 
    0x221: JUMPI v21e(0x226), v21d

    Begin block 0x222
    prev=[0x21b], succ=[]
    =================================
    0x222: v222(0x0) = CONST 
    0x225: REVERT v222(0x0), v222(0x0)

    Begin block 0x226
    prev=[0x21b], succ=[0x64b]
    =================================
    0x227: v227(0x23c) = CONST 
    0x22a: v22a(0x4) = CONST 
    0x22e: v22e = CALLDATALOAD v22a(0x4)
    0x230: v230(0x20) = CONST 
    0x232: v232(0x24) = ADD v230(0x20), v22a(0x4)
    0x238: v238(0x64b) = CONST 
    0x23b: JUMP v238(0x64b)

    Begin block 0x64b
    prev=[0x226], succ=[0x658, 0x69d]
    =================================
    0x64c: v64c(0x0) = CONST 
    0x64e: v64e(0x1) = CONST 
    0x650: v650 = SLOAD v64e(0x1)
    0x652: v652 = LT v22e, v650
    0x654: v654(0x69d) = CONST 
    0x657: JUMPI v654(0x69d), v652

    Begin block 0x658
    prev=[0x64b], succ=[0x69d]
    =================================
    0x659: v659(0x0) = CONST 
    0x65b: v65b(0x2) = CONST 
    0x65d: v65d(0x0) = CONST 
    0x65f: v65f = CALLER 
    0x660: v660(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x675: v675 = AND v660(0xffffffffffffffffffffffffffffffffffffffff), v65f
    0x676: v676(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68b: v68b = AND v676(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x68d: MSTORE v65d(0x0), v68b
    0x68e: v68e(0x20) = CONST 
    0x690: v690(0x20) = ADD v68e(0x20), v65d(0x0)
    0x693: MSTORE v690(0x20), v65b(0x2)
    0x694: v694(0x20) = CONST 
    0x696: v696(0x40) = ADD v694(0x20), v690(0x20)
    0x697: v697(0x0) = CONST 
    0x699: v699 = SHA3 v697(0x0), v696(0x40)
    0x69a: v69a = SLOAD v699
    0x69b: v69b = GT v69a, v659(0x0)
    0x69c: v69c = ISZERO v69b
    0x2240: v2240(0x69d) = CONST 
    0x2260: JUMP v2240(0x69d)

    Begin block 0x69d
    prev=[0x64b, 0x658], succ=[0x6a3, 0x6a7]
    =================================
    0x69d_0x0: v69d_0 = PHI v652, v69c
    0x69e: v69e = ISZERO v69d_0
    0x69f: v69f(0x6a7) = CONST 
    0x6a2: JUMPI v69f(0x6a7), v69e

    Begin block 0x6a3
    prev=[0x69d], succ=[]
    =================================
    0x6a3: v6a3(0x0) = CONST 
    0x6a6: REVERT v6a3(0x0), v6a3(0x0)

    Begin block 0x6a7
    prev=[0x69d], succ=[0x23c]
    =================================
    0x6a9: v6a9(0x3) = CONST 
    0x6ab: v6ab(0x0) = CONST 
    0x6ad: v6ad = CALLER 
    0x6ae: v6ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c3: v6c3 = AND v6ae(0xffffffffffffffffffffffffffffffffffffffff), v6ad
    0x6c4: v6c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d9: v6d9 = AND v6c4(0xffffffffffffffffffffffffffffffffffffffff), v6c3
    0x6db: MSTORE v6ab(0x0), v6d9
    0x6dc: v6dc(0x20) = CONST 
    0x6de: v6de(0x20) = ADD v6dc(0x20), v6ab(0x0)
    0x6e1: MSTORE v6de(0x20), v6a9(0x3)
    0x6e2: v6e2(0x20) = CONST 
    0x6e4: v6e4(0x40) = ADD v6e2(0x20), v6de(0x20)
    0x6e5: v6e5(0x0) = CONST 
    0x6e7: v6e7 = SHA3 v6e5(0x0), v6e4(0x40)
    0x6ea: SSTORE v6e7, v22e
    0x6ec: v6ec(0x1) = CONST 
    0x6f3: JUMP v227(0x23c)

    Begin block 0x23c
    prev=[0x6a7], succ=[]
    =================================
    0x23d: v23d(0x40) = CONST 
    0x23f: v23f = MLOAD v23d(0x40)
    0x242: v242 = ISZERO v6ec(0x1)
    0x243: v243 = ISZERO v242
    0x244: v244 = ISZERO v243
    0x245: v245 = ISZERO v244
    0x247: MSTORE v23f, v245
    0x248: v248(0x20) = CONST 
    0x24a: v24a = ADD v248(0x20), v23f
    0x24e: v24e(0x40) = CONST 
    0x250: v250 = MLOAD v24e(0x40)
    0x253: v253 = SUB v24a, v250
    0x255: RETURN v250, v253

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[0x256]
    =================================
    0x84: v84(0x8b) = CONST 
    0x87: v87(0x256) = CONST 
    0x8a: JUMP v87(0x256)

    Begin block 0x256
    prev=[0x83], succ=[0x8b]
    =================================
    0x257: v257 = CALLVALUE 
    0x258: v258(0x2) = CONST 
    0x25a: v25a(0x0) = CONST 
    0x25c: v25c = CALLER 
    0x25d: v25d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x272: v272 = AND v25d(0xffffffffffffffffffffffffffffffffffffffff), v25c
    0x273: v273(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x288: v288 = AND v273(0xffffffffffffffffffffffffffffffffffffffff), v272
    0x28a: MSTORE v25a(0x0), v288
    0x28b: v28b(0x20) = CONST 
    0x28d: v28d(0x20) = ADD v28b(0x20), v25a(0x0)
    0x290: MSTORE v28d(0x20), v258(0x2)
    0x291: v291(0x20) = CONST 
    0x293: v293(0x40) = ADD v291(0x20), v28d(0x20)
    0x294: v294(0x0) = CONST 
    0x296: v296 = SHA3 v294(0x0), v293(0x40)
    0x297: v297(0x0) = CONST 
    0x29b: v29b = SLOAD v296
    0x29c: v29c = ADD v29b, v257
    0x2a2: SSTORE v296, v29c
    0x2a4: v2a4(0x1) = CONST 
    0x2a6: v2a6 = SLOAD v2a4(0x1)
    0x2a7: v2a7(0x3) = CONST 
    0x2a9: v2a9(0x0) = CONST 
    0x2ab: v2ab = CALLER 
    0x2ac: v2ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c1: v2c1 = AND v2ac(0xffffffffffffffffffffffffffffffffffffffff), v2ab
    0x2c2: v2c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d7: v2d7 = AND v2c2(0xffffffffffffffffffffffffffffffffffffffff), v2c1
    0x2d9: MSTORE v2a9(0x0), v2d7
    0x2da: v2da(0x20) = CONST 
    0x2dc: v2dc(0x20) = ADD v2da(0x20), v2a9(0x0)
    0x2df: MSTORE v2dc(0x20), v2a7(0x3)
    0x2e0: v2e0(0x20) = CONST 
    0x2e2: v2e2(0x40) = ADD v2e0(0x20), v2dc(0x20)
    0x2e3: v2e3(0x0) = CONST 
    0x2e5: v2e5 = SHA3 v2e3(0x0), v2e2(0x40)
    0x2e8: SSTORE v2e5, v2a6
    0x2ea: v2ea = CALLER 
    0x2eb: v2eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x300: v300 = AND v2eb(0xffffffffffffffffffffffffffffffffffffffff), v2ea
    0x301: v301(0x904dcdc411e931497b95b06ddf8f8184815dd3bedc3c7c7cd4aed3ccd30783d8) = CONST 
    0x322: v322 = CALLVALUE 
    0x323: v323(0x40) = CONST 
    0x325: v325 = MLOAD v323(0x40)
    0x329: MSTORE v325, v322
    0x32a: v32a(0x20) = CONST 
    0x32c: v32c = ADD v32a(0x20), v325
    0x330: v330(0x40) = CONST 
    0x332: v332 = MLOAD v330(0x40)
    0x335: v335 = SUB v32c, v332
    0x337: LOG2 v332, v335, v301(0x904dcdc411e931497b95b06ddf8f8184815dd3bedc3c7c7cd4aed3ccd30783d8), v300
    0x338: JUMP v84(0x8b)

    Begin block 0x8b
    prev=[0x256], succ=[]
    =================================
    0x8c: STOP 

}

function setMinTarget(uint256)() public {
    Begin block 0x8d
    prev=[], succ=[0x94, 0x98]
    =================================
    0x8e: v8e = CALLVALUE 
    0x8f: v8f = ISZERO v8e
    0x90: v90(0x98) = CONST 
    0x93: JUMPI v90(0x98), v8f

    Begin block 0x94
    prev=[0x8d], succ=[]
    =================================
    0x94: v94(0x0) = CONST 
    0x97: REVERT v94(0x0), v94(0x0)

    Begin block 0x98
    prev=[0x8d], succ=[0x339]
    =================================
    0x99: v99(0xae) = CONST 
    0x9c: v9c(0x4) = CONST 
    0xa0: va0 = CALLDATALOAD v9c(0x4)
    0xa2: va2(0x20) = CONST 
    0xa4: va4(0x24) = ADD va2(0x20), v9c(0x4)
    0xaa: vaa(0x339) = CONST 
    0xad: JUMP vaa(0x339)

    Begin block 0x339
    prev=[0x98], succ=[0x392, 0x396]
    =================================
    0x33a: v33a(0x0) = CONST 
    0x33d: v33d(0x0) = CONST 
    0x340: v340 = SLOAD v33a(0x0)
    0x342: v342(0x100) = CONST 
    0x345: v345(0x1) = EXP v342(0x100), v33d(0x0)
    0x347: v347 = DIV v340, v345(0x1)
    0x348: v348(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35d: v35d = AND v348(0xffffffffffffffffffffffffffffffffffffffff), v347
    0x35e: v35e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x373: v373 = AND v35e(0xffffffffffffffffffffffffffffffffffffffff), v35d
    0x374: v374 = CALLER 
    0x375: v375(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38a: v38a = AND v375(0xffffffffffffffffffffffffffffffffffffffff), v374
    0x38b: v38b = EQ v38a, v373
    0x38c: v38c = ISZERO v38b
    0x38d: v38d = ISZERO v38c
    0x38e: v38e(0x396) = CONST 
    0x391: JUMPI v38e(0x396), v38d

    Begin block 0x392
    prev=[0x339], succ=[]
    =================================
    0x392: v392(0x0) = CONST 
    0x395: REVERT v392(0x0), v392(0x0)

    Begin block 0x396
    prev=[0x339], succ=[0xae]
    =================================
    0x398: v398(0x1) = CONST 
    0x39c: SSTORE v398(0x1), va0
    0x39e: v39e(0x1) = CONST 
    0x3a5: JUMP v99(0xae)

    Begin block 0xae
    prev=[0x396], succ=[]
    =================================
    0xaf: vaf(0x40) = CONST 
    0xb1: vb1 = MLOAD vaf(0x40)
    0xb4: vb4 = ISZERO v39e(0x1)
    0xb5: vb5 = ISZERO vb4
    0xb6: vb6 = ISZERO vb5
    0xb7: vb7 = ISZERO vb6
    0xb9: MSTORE vb1, vb7
    0xba: vba(0x20) = CONST 
    0xbc: vbc = ADD vba(0x20), vb1
    0xc0: vc0(0x40) = CONST 
    0xc2: vc2 = MLOAD vc0(0x40)
    0xc5: vc5 = SUB vbc, vc2
    0xc7: RETURN vc2, vc5

}

function balances(address)() public {
    Begin block 0xc8
    prev=[], succ=[0xcf, 0xd3]
    =================================
    0xc9: vc9 = CALLVALUE 
    0xca: vca = ISZERO vc9
    0xcb: vcb(0xd3) = CONST 
    0xce: JUMPI vcb(0xd3), vca

    Begin block 0xcf
    prev=[0xc8], succ=[]
    =================================
    0xcf: vcf(0x0) = CONST 
    0xd2: REVERT vcf(0x0), vcf(0x0)

    Begin block 0xd3
    prev=[0xc8], succ=[0x3a6]
    =================================
    0xd4: vd4(0xff) = CONST 
    0xd7: vd7(0x4) = CONST 
    0xdb: vdb = CALLDATALOAD vd7(0x4)
    0xdc: vdc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1: vf1 = AND vdc(0xffffffffffffffffffffffffffffffffffffffff), vdb
    0xf3: vf3(0x20) = CONST 
    0xf5: vf5(0x24) = ADD vf3(0x20), vd7(0x4)
    0xfb: vfb(0x3a6) = CONST 
    0xfe: JUMP vfb(0x3a6)

    Begin block 0x3a6
    prev=[0xd3], succ=[0xff]
    =================================
    0x3a7: v3a7(0x2) = CONST 
    0x3a9: v3a9(0x20) = CONST 
    0x3ab: MSTORE v3a9(0x20), v3a7(0x2)
    0x3ad: v3ad(0x0) = CONST 
    0x3af: MSTORE v3ad(0x0), vf1
    0x3b0: v3b0(0x40) = CONST 
    0x3b2: v3b2(0x0) = CONST 
    0x3b4: v3b4 = SHA3 v3b2(0x0), v3b0(0x40)
    0x3b5: v3b5(0x0) = CONST 
    0x3bb: v3bb = SLOAD v3b4
    0x3bd: JUMP vd4(0xff)

    Begin block 0xff
    prev=[0x3a6], succ=[]
    =================================
    0x100: v100(0x40) = CONST 
    0x102: v102 = MLOAD v100(0x40)
    0x106: MSTORE v102, v3bb
    0x107: v107(0x20) = CONST 
    0x109: v109 = ADD v107(0x20), v102
    0x10d: v10d(0x40) = CONST 
    0x10f: v10f = MLOAD v10d(0x40)
    0x112: v112 = SUB v109, v10f
    0x114: RETURN v10f, v112

}

