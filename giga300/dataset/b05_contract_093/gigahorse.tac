// ---- Gigahorse recovered facts ----
// Contract: b05_contract_093
// Public functions (8):
//   _last_create_address()  [0x25765f82]
//   fallback()  [0x00000000]
//   getCapital(address,uint256)  [0xa681c59]
//   getMarginAddress(address)  [0x37286752]
//   isMarginSetup(address)  [0x47acfaf]
//   managerPropose(address)  [0x3f843bae]
//   managerSet()  [0x4bb8596e]
//   setupMargin()  [0x58d7c97]
// Storage (5 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x10000000000000000000000000000000000000004, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x10000000000000000000000000000000000000004]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x56c5c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x51c5c: v51c5c(0x56c5c) = CONST 
    0x51c7c: JUMPI v51c5c(0x56c5c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x4e]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x25765f82) = CONST 
    0x19: v19 = GT v14(0x25765f82), v12
    0x1a: v1a(0x4e) = CONST 
    0x1d: JUMPI v1a(0x4e), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x58a5c]
    =================================
    0x1f: v1f(0x25765f82) = CONST 
    0x24: v24 = EQ v1f(0x25765f82), v12
    0x5265c: v5265c(0x58a5c) = CONST 
    0x5267c: JUMPI v5265c(0x58a5c), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x5945c]
    =================================
    0x2a: v2a(0x37286752) = CONST 
    0x2f: v2f = EQ v2a(0x37286752), v12
    0x5305c: v5305c(0x5945c) = CONST 
    0x5307c: JUMPI v5305c(0x5945c), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x59e5c]
    =================================
    0x35: v35(0x3f843bae) = CONST 
    0x3a: v3a = EQ v35(0x3f843bae), v12
    0x53a5c: v53a5c(0x59e5c) = CONST 
    0x53a7c: JUMPI v53a5c(0x59e5c), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x5a85c]
    =================================
    0x40: v40(0x4bb8596e) = CONST 
    0x45: v45 = EQ v40(0x4bb8596e), v12
    0x5445c: v5445c(0x5a85c) = CONST 
    0x5447c: JUMPI v5445c(0x5a85c), v45

    Begin block 0x4a
    prev=[0x3f], succ=[]
    =================================
    0x4a: v4a(0x70) = CONST 
    0x4d: JUMP v4a(0x70)

    Begin block 0x5a85c
    prev=[0x3f], succ=[]
    =================================
    0x5a87c: v5a87c(0x2f9) = CONST 
    0x5a89c: CALLPRIVATE v5a87c(0x2f9)

    Begin block 0x59e5c
    prev=[0x34], succ=[]
    =================================
    0x59e7c: v59e7c(0x2a8) = CONST 
    0x59e9c: CALLPRIVATE v59e7c(0x2a8)

    Begin block 0x5945c
    prev=[0x29], succ=[]
    =================================
    0x5947c: v5947c(0x217) = CONST 
    0x5949c: CALLPRIVATE v5947c(0x217)

    Begin block 0x58a5c
    prev=[0x1e], succ=[]
    =================================
    0x58a7c: v58a7c(0x1c0) = CONST 
    0x58a9c: CALLPRIVATE v58a7c(0x1c0)

    Begin block 0x4e
    prev=[0xd], succ=[0x5a, 0x9e05c]
    =================================
    0x50: v50(0x47acfaf) = CONST 
    0x55: v55 = EQ v50(0x47acfaf), v12
    0x54e5c: v54e5c(0x9e05c) = CONST 
    0x54e7c: JUMPI v54e5c(0x9e05c), v55

    Begin block 0x5a
    prev=[0x4e], succ=[0x65, 0x5765c]
    =================================
    0x5b: v5b(0x58d7c97) = CONST 
    0x60: v60 = EQ v5b(0x58d7c97), v12
    0x5585c: v5585c(0x5765c) = CONST 
    0x5587c: JUMPI v5585c(0x5765c), v60

    Begin block 0x65
    prev=[0x5a], succ=[0x5805c, 0x56c5c]
    =================================
    0x66: v66(0xa681c59) = CONST 
    0x6b: v6b = EQ v66(0xa681c59), v12
    0x5625c: v5625c(0x5805c) = CONST 
    0x5627c: JUMPI v5625c(0x5805c), v6b

    Begin block 0x5805c
    prev=[0x65], succ=[]
    =================================
    0x5807c: v5807c(0x165) = CONST 
    0x5809c: CALLPRIVATE v5807c(0x165)

    Begin block 0x56c5c
    prev=[0x0, 0x65], succ=[]
    =================================
    0x56c7c: v56c7c(0x70) = CONST 
    0x56c9c: CALLPRIVATE v56c7c(0x70)

    Begin block 0x5765c
    prev=[0x5a], succ=[]
    =================================
    0x5767c: v5767c(0x10e) = CONST 
    0x5769c: CALLPRIVATE v5767c(0x10e)

    Begin block 0x9e05c
    prev=[0x4e], succ=[]
    =================================
    0x9e07c: v9e07c(0x23758) = CONST 
    0x9e09c: CALLPRIVATE v9e07c(0x23758)

}

function setupMargin()() public {
    Begin block 0x10e
    prev=[], succ=[0x116, 0x11a]
    =================================
    0x10f: v10f = CALLVALUE 
    0x111: v111 = ISZERO v10f
    0x112: v112(0x11a) = CONST 
    0x115: JUMPI v112(0x11a), v111

    Begin block 0x116
    prev=[0x10e], succ=[]
    =================================
    0x116: v116(0x0) = CONST 
    0x119: REVERT v116(0x0), v116(0x0)

    Begin block 0x11a
    prev=[0x10e], succ=[0x32a]
    =================================
    0x11c: v11c(0x123) = CONST 
    0x11f: v11f(0x32a) = CONST 
    0x122: JUMP v11f(0x32a)

    Begin block 0x32a
    prev=[0x11a], succ=[0x392, 0x39c]
    =================================
    0x32b: v32b(0x0) = CONST 
    0x32d: v32d(0x60) = CONST 
    0x32f: v32f(0x40) = CONST 
    0x331: v331 = MLOAD v32f(0x40)
    0x333: v333(0xfe0) = CONST 
    0x336: v336 = ADD v333(0xfe0), v331
    0x337: v337(0x40) = CONST 
    0x339: MSTORE v337(0x40), v336
    0x33b: v33b(0xfaf) = CONST 
    0x33f: MSTORE v331, v33b(0xfaf)
    0x340: v340(0x20) = CONST 
    0x342: v342 = ADD v340(0x20), v331
    0x343: v343(0x5cc) = CONST 
    0x346: v346(0xfaf) = CONST 
    0x34a: CODECOPY v342, v343(0x5cc), v346(0xfaf)
    0x34e: v34e = MLOAD v331
    0x34f: v34f(0x20) = CONST 
    0x352: v352 = ADD v331, v34f(0x20)
    0x355: v355 = ADD v352, v34e
    0x356: v356 = CALLER 
    0x358: MSTORE v355, v356
    0x359: v359(0x20) = CONST 
    0x35c: v35c = ADD v355, v359(0x20)
    0x35f: v35f = ADDRESS 
    0x361: MSTORE v35c, v35f
    0x362: v362(0x20) = CONST 
    0x365: v365 = ADD v35c, v362(0x20)
    0x368: v368(0x2) = CONST 
    0x36a: v36a = SLOAD v368(0x2)
    0x36c: MSTORE v365, v36a
    0x36d: v36d(0x20) = CONST 
    0x370: v370 = ADD v365, v36d(0x20)
    0x373: v373(0x3) = CONST 
    0x375: v375 = SLOAD v373(0x3)
    0x377: MSTORE v370, v375
    0x378: v378(0x20) = CONST 
    0x37b: v37b = ADD v370, v378(0x20)
    0x37f: v37f(0x40) = CONST 
    0x381: MSTORE v37f(0x40), v37b
    0x384: v384 = SUB v37b, v352
    0x385: v385 = CALLER 
    0x388: v388(0x0) = CONST 
    0x38a: v38a = CREATE2 v388(0x0), v352, v384, v385
    0x38e: v38e(0x39c) = CONST 
    0x391: JUMPI v38e(0x39c), v38a

    Begin block 0x392
    prev=[0x32a], succ=[]
    =================================
    0x392: v392(0x1) = CONST 
    0x394: v394(0x20) = CONST 
    0x396: MSTORE v394(0x20), v392(0x1)
    0x397: v397(0x1) = CONST 
    0x399: v399(0x3f) = CONST 
    0x39b: REVERT v399(0x3f), v397(0x1)

    Begin block 0x39c
    prev=[0x32a], succ=[0x123]
    =================================
    0x39e: v39e(0x10000000000000000000000000000000000000004) = CONST 
    0x3b4: SSTORE v39e(0x10000000000000000000000000000000000000004), v38a
    0x3b5: v3b5(0x1) = CONST 
    0x3b8: v3b8(0x4) = CONST 
    0x3ba: v3ba = ADD v3b8(0x4), v38a
    0x3bb: SSTORE v3ba, v3b5(0x1)
    0x3c2: JUMP v11c(0x123)

    Begin block 0x123
    prev=[0x39c], succ=[]
    =================================
    0x124: v124(0x40) = CONST 
    0x126: v126 = MLOAD v124(0x40)
    0x129: v129(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e: v13e = AND v129(0xffffffffffffffffffffffffffffffffffffffff), v38a
    0x13f: v13f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154: v154 = AND v13f(0xffffffffffffffffffffffffffffffffffffffff), v13e
    0x156: MSTORE v126, v154
    0x157: v157(0x20) = CONST 
    0x159: v159 = ADD v157(0x20), v126
    0x15d: v15d(0x40) = CONST 
    0x15f: v15f = MLOAD v15d(0x40)
    0x162: v162 = SUB v159, v15f
    0x164: RETURN v15f, v162

}

function getCapital(address,uint256)() public {
    Begin block 0x165
    prev=[], succ=[0x16d, 0x171]
    =================================
    0x166: v166 = CALLVALUE 
    0x168: v168 = ISZERO v166
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0x165], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0x165], succ=[0x184, 0x188]
    =================================
    0x173: v173(0x1be) = CONST 
    0x176: v176(0x4) = CONST 
    0x179: v179 = CALLDATASIZE 
    0x17a: v17a = SUB v179, v176(0x4)
    0x17b: v17b(0x40) = CONST 
    0x17e: v17e = LT v17a, v17b(0x40)
    0x17f: v17f = ISZERO v17e
    0x180: v180(0x188) = CONST 
    0x183: JUMPI v180(0x188), v17f

    Begin block 0x184
    prev=[0x171], succ=[]
    =================================
    0x184: v184(0x0) = CONST 
    0x187: REVERT v184(0x0), v184(0x0)

    Begin block 0x188
    prev=[0x171], succ=[0x1be]
    =================================
    0x18a: v18a = ADD v176(0x4), v17a
    0x18e: v18e = CALLDATALOAD v176(0x4)
    0x18f: v18f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4: v1a4 = AND v18f(0xffffffffffffffffffffffffffffffffffffffff), v18e
    0x1a6: v1a6(0x20) = CONST 
    0x1a8: v1a8 = ADD v1a6(0x20), v176(0x4)
    0x1ae: v1ae = CALLDATALOAD v1a8
    0x1b0: v1b0(0x20) = CONST 
    0x1b2: v1b2 = ADD v1b0(0x20), v1a8
    0x1ba: v1ba(0x3c3) = CONST 
    0x1bd: CALLPRIVATE v1ba(0x3c3), v1ae, v1a4, v173(0x1be)

    Begin block 0x1be
    prev=[0x188], succ=[]
    =================================
    0x1bf: STOP 

}

function _last_create_address()() public {
    Begin block 0x1c0
    prev=[], succ=[0x1c8, 0x1cc]
    =================================
    0x1c1: v1c1 = CALLVALUE 
    0x1c3: v1c3 = ISZERO v1c1
    0x1c4: v1c4(0x1cc) = CONST 
    0x1c7: JUMPI v1c4(0x1cc), v1c3

    Begin block 0x1c8
    prev=[0x1c0], succ=[]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: REVERT v1c8(0x0), v1c8(0x0)

    Begin block 0x1cc
    prev=[0x1c0], succ=[0x467]
    =================================
    0x1ce: v1ce(0x1d5) = CONST 
    0x1d1: v1d1(0x467) = CONST 
    0x1d4: JUMP v1d1(0x467)

    Begin block 0x467
    prev=[0x1cc], succ=[0x1d5]
    =================================
    0x468: v468(0x10000000000000000000000000000000000000004) = CONST 
    0x47e: v47e(0x0) = CONST 
    0x481: v481 = SLOAD v468(0x10000000000000000000000000000000000000004)
    0x483: v483(0x100) = CONST 
    0x486: v486(0x1) = EXP v483(0x100), v47e(0x0)
    0x488: v488 = DIV v481, v486(0x1)
    0x489: v489(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49e: v49e = AND v489(0xffffffffffffffffffffffffffffffffffffffff), v488
    0x4a0: JUMP v1ce(0x1d5)

    Begin block 0x1d5
    prev=[0x467], succ=[]
    =================================
    0x1d6: v1d6(0x40) = CONST 
    0x1d8: v1d8 = MLOAD v1d6(0x40)
    0x1db: v1db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f0: v1f0 = AND v1db(0xffffffffffffffffffffffffffffffffffffffff), v49e
    0x1f1: v1f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x206: v206 = AND v1f1(0xffffffffffffffffffffffffffffffffffffffff), v1f0
    0x208: MSTORE v1d8, v206
    0x209: v209(0x20) = CONST 
    0x20b: v20b = ADD v209(0x20), v1d8
    0x20f: v20f(0x40) = CONST 
    0x211: v211 = MLOAD v20f(0x40)
    0x214: v214 = SUB v20b, v211
    0x216: RETURN v211, v214

}

function getMarginAddress(address)() public {
    Begin block 0x217
    prev=[], succ=[0x21f, 0x223]
    =================================
    0x218: v218 = CALLVALUE 
    0x21a: v21a = ISZERO v218
    0x21b: v21b(0x223) = CONST 
    0x21e: JUMPI v21b(0x223), v21a

    Begin block 0x21f
    prev=[0x217], succ=[]
    =================================
    0x21f: v21f(0x0) = CONST 
    0x222: REVERT v21f(0x0), v21f(0x0)

    Begin block 0x223
    prev=[0x217], succ=[0x236, 0x23a]
    =================================
    0x225: v225(0x266) = CONST 
    0x228: v228(0x4) = CONST 
    0x22b: v22b = CALLDATASIZE 
    0x22c: v22c = SUB v22b, v228(0x4)
    0x22d: v22d(0x20) = CONST 
    0x230: v230 = LT v22c, v22d(0x20)
    0x231: v231 = ISZERO v230
    0x232: v232(0x23a) = CONST 
    0x235: JUMPI v232(0x23a), v231

    Begin block 0x236
    prev=[0x223], succ=[]
    =================================
    0x236: v236(0x0) = CONST 
    0x239: REVERT v236(0x0), v236(0x0)

    Begin block 0x23a
    prev=[0x223], succ=[0x266]
    =================================
    0x23c: v23c = ADD v228(0x4), v22c
    0x240: v240 = CALLDATALOAD v228(0x4)
    0x241: v241(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x256: v256 = AND v241(0xffffffffffffffffffffffffffffffffffffffff), v240
    0x258: v258(0x20) = CONST 
    0x25a: v25a = ADD v258(0x20), v228(0x4)
    0x262: v262(0x4a1) = CONST 
    0x265: v265_0 = CALLPRIVATE v262(0x4a1), v256, v225(0x266)

    Begin block 0x266
    prev=[0x23a], succ=[]
    =================================
    0x267: v267(0x40) = CONST 
    0x269: v269 = MLOAD v267(0x40)
    0x26c: v26c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x281: v281 = AND v26c(0xffffffffffffffffffffffffffffffffffffffff), v265_0
    0x282: v282(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x297: v297 = AND v282(0xffffffffffffffffffffffffffffffffffffffff), v281
    0x299: MSTORE v269, v297
    0x29a: v29a(0x20) = CONST 
    0x29c: v29c = ADD v29a(0x20), v269
    0x2a0: v2a0(0x40) = CONST 
    0x2a2: v2a2 = MLOAD v2a0(0x40)
    0x2a5: v2a5 = SUB v29c, v2a2
    0x2a7: RETURN v2a2, v2a5

}

function isMarginSetup(address)() public {
    Begin block 0x23758
    prev=[], succ=[0x2bbc]
    =================================
    0x26262: v26262(0x2bbc) = CONST 
    0x26282: JUMP v26262(0x2bbc)

    Begin block 0x2bbc
    prev=[0x23758], succ=[0x7a, 0x7e]
    =================================
    0x73: v73 = CALLVALUE 
    0x75: v75 = ISZERO v73
    0x76: v76(0x7e) = CONST 
    0x79: JUMPI v76(0x7e), v75

    Begin block 0x7a
    prev=[0x2bbc], succ=[]
    =================================
    0x7a: v7a(0x0) = CONST 
    0x7d: REVERT v7a(0x0), v7a(0x0)

    Begin block 0x7e
    prev=[0x2bbc], succ=[0x91, 0x95]
    =================================
    0x80: v80(0xc1) = CONST 
    0x83: v83(0x4) = CONST 
    0x86: v86 = CALLDATASIZE 
    0x87: v87 = SUB v86, v83(0x4)
    0x88: v88(0x20) = CONST 
    0x8b: v8b = LT v87, v88(0x20)
    0x8c: v8c = ISZERO v8b
    0x8d: v8d(0x95) = CONST 
    0x90: JUMPI v8d(0x95), v8c

    Begin block 0x91
    prev=[0x7e], succ=[]
    =================================
    0x91: v91(0x0) = CONST 
    0x94: REVERT v91(0x0), v91(0x0)

    Begin block 0x95
    prev=[0x7e], succ=[0x310]
    =================================
    0x97: v97 = ADD v83(0x4), v87
    0x9b: v9b = CALLDATALOAD v83(0x4)
    0x9c: v9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1: vb1 = AND v9c(0xffffffffffffffffffffffffffffffffffffffff), v9b
    0xb3: vb3(0x20) = CONST 
    0xb5: vb5 = ADD vb3(0x20), v83(0x4)
    0xbd: vbd(0x310) = CONST 
    0xc0: JUMP vbd(0x310)

    Begin block 0x310
    prev=[0x95], succ=[0x31c]
    =================================
    0x311: v311(0x0) = CONST 
    0x314: v314(0x31c) = CONST 
    0x318: v318(0x4a1) = CONST 
    0x31b: v31b_0 = CALLPRIVATE v318(0x4a1), vb1, v314(0x31c)

    Begin block 0x31c
    prev=[0x310], succ=[0xc1]
    =================================
    0x320: v320(0x4) = CONST 
    0x322: v322 = ADD v320(0x4), v31b_0
    0x323: v323 = SLOAD v322
    0x329: JUMP v80(0xc1)

    Begin block 0xc1
    prev=[0x31c], succ=[]
    =================================
    0xc2: vc2(0x40) = CONST 
    0xc4: vc4 = MLOAD vc2(0x40)
    0xc7: vc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc: vdc = AND vc7(0xffffffffffffffffffffffffffffffffffffffff), v31b_0
    0xdd: vdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2: vf2 = AND vdd(0xffffffffffffffffffffffffffffffffffffffff), vdc
    0xf4: MSTORE vc4, vf2
    0xf5: vf5(0x20) = CONST 
    0xf7: vf7 = ADD vf5(0x20), vc4
    0xf9: vf9 = ISZERO v323
    0xfa: vfa = ISZERO vf9
    0xfb: vfb = ISZERO vfa
    0xfc: vfc = ISZERO vfb
    0xfe: MSTORE vf7, vfc
    0xff: vff(0x20) = CONST 
    0x101: v101 = ADD vff(0x20), vf7
    0x106: v106(0x40) = CONST 
    0x108: v108 = MLOAD v106(0x40)
    0x10b: v10b = SUB v101, v108
    0x10d: RETURN v108, v10b

}

function managerPropose(address)() public {
    Begin block 0x2a8
    prev=[], succ=[0x2b0, 0x2b4]
    =================================
    0x2a9: v2a9 = CALLVALUE 
    0x2ab: v2ab = ISZERO v2a9
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x2a8], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x2a8], succ=[0x2c7, 0x2cb]
    =================================
    0x2b6: v2b6(0x2f7) = CONST 
    0x2b9: v2b9(0x4) = CONST 
    0x2bc: v2bc = CALLDATASIZE 
    0x2bd: v2bd = SUB v2bc, v2b9(0x4)
    0x2be: v2be(0x20) = CONST 
    0x2c1: v2c1 = LT v2bd, v2be(0x20)
    0x2c2: v2c2 = ISZERO v2c1
    0x2c3: v2c3(0x2cb) = CONST 
    0x2c6: JUMPI v2c3(0x2cb), v2c2

    Begin block 0x2c7
    prev=[0x2b4], succ=[]
    =================================
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: REVERT v2c7(0x0), v2c7(0x0)

    Begin block 0x2cb
    prev=[0x2b4], succ=[0x53f]
    =================================
    0x2cd: v2cd = ADD v2b9(0x4), v2bd
    0x2d1: v2d1 = CALLDATALOAD v2b9(0x4)
    0x2d2: v2d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e7: v2e7 = AND v2d2(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0x2e9: v2e9(0x20) = CONST 
    0x2eb: v2eb = ADD v2e9(0x20), v2b9(0x4)
    0x2f3: v2f3(0x53f) = CONST 
    0x2f6: JUMP v2f3(0x53f)

    Begin block 0x53f
    prev=[0x2cb], succ=[0x54a, 0x554]
    =================================
    0x540: v540(0x0) = CONST 
    0x542: v542 = SLOAD v540(0x0)
    0x543: v543 = CALLER 
    0x544: v544 = XOR v543, v542
    0x545: v545 = ISZERO v544
    0x546: v546(0x554) = CONST 
    0x549: JUMPI v546(0x554), v545

    Begin block 0x54a
    prev=[0x53f], succ=[]
    =================================
    0x54a: v54a(0x1) = CONST 
    0x54c: v54c(0x20) = CONST 
    0x54e: MSTORE v54c(0x20), v54a(0x1)
    0x54f: v54f(0x1) = CONST 
    0x551: v551(0x3f) = CONST 
    0x553: REVERT v551(0x3f), v54f(0x1)

    Begin block 0x554
    prev=[0x53f], succ=[0x2f7]
    =================================
    0x556: v556(0x1) = CONST 
    0x558: SSTORE v556(0x1), v2e7
    0x55a: JUMP v2b6(0x2f7)

    Begin block 0x2f7
    prev=[0x554], succ=[]
    =================================
    0x2f8: STOP 

}

function managerSet()() public {
    Begin block 0x2f9
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fa: v2fa = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fa
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2f9], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2f9], succ=[0x55b]
    =================================
    0x307: v307(0x30e) = CONST 
    0x30a: v30a(0x55b) = CONST 
    0x30d: JUMP v30a(0x55b)

    Begin block 0x55b
    prev=[0x305], succ=[0x567, 0x571]
    =================================
    0x55c: v55c(0x1) = CONST 
    0x55e: v55e = SLOAD v55c(0x1)
    0x560: v560 = CALLER 
    0x561: v561 = XOR v560, v55e
    0x562: v562 = ISZERO v561
    0x563: v563(0x571) = CONST 
    0x566: JUMPI v563(0x571), v562

    Begin block 0x567
    prev=[0x55b], succ=[]
    =================================
    0x567: v567(0x1) = CONST 
    0x569: v569(0x20) = CONST 
    0x56b: MSTORE v569(0x20), v567(0x1)
    0x56c: v56c(0x1) = CONST 
    0x56e: v56e(0x3f) = CONST 
    0x570: REVERT v56e(0x3f), v56c(0x1)

    Begin block 0x571
    prev=[0x55b], succ=[0x30e]
    =================================
    0x572: v572(0x0) = CONST 
    0x575: v575 = SLOAD v572(0x0)
    0x576: v576(0x4) = CONST 
    0x578: v578 = ADD v576(0x4), v575
    0x579: SSTORE v578, v572(0x0)
    0x57a: v57a(0x1) = CONST 
    0x57d: v57d(0x4) = CONST 
    0x57f: v57f = ADD v57d(0x4), v55e
    0x580: SSTORE v57f, v57a(0x1)
    0x582: v582(0x0) = CONST 
    0x584: SSTORE v582(0x0), v55e
    0x586: JUMP v307(0x30e)

    Begin block 0x30e
    prev=[0x571], succ=[]
    =================================
    0x30f: STOP 

}

function 0x3c3(v3c3arg0, v3c3arg1, v3c3arg2) private {
    Begin block 0x3c3
    prev=[], succ=[0x587]
    =================================
    0x3c4: v3c4(0x3cb) = CONST 
    0x3c7: v3c7(0x587) = CONST 
    0x3ca: JUMP v3c7(0x587)

    Begin block 0x587
    prev=[0x3c3], succ=[0x3cb]
    =================================
    0x588: v588(0x40) = CONST 
    0x58a: v58a = MLOAD v588(0x40)
    0x58c: v58c(0x60) = CONST 
    0x58e: v58e = ADD v58c(0x60), v58a
    0x58f: v58f(0x40) = CONST 
    0x591: MSTORE v58f(0x40), v58e
    0x593: v593(0x3) = CONST 
    0x596: v596(0x20) = CONST 
    0x599: v599(0x60) = MUL v593(0x3), v596(0x20)
    0x59b: v59b = CODESIZE 
    0x59d: CODECOPY v58a, v59b, v599(0x60)
    0x5a0: v5a0 = ADD v58a, v599(0x60)
    0x5a8: JUMP v3c4(0x3cb)

    Begin block 0x3cb
    prev=[0x587], succ=[0x5a9]
    =================================
    0x3cc: v3cc(0x3d3) = CONST 
    0x3cf: v3cf(0x5a9) = CONST 
    0x3d2: JUMP v3cf(0x5a9)

    Begin block 0x5a9
    prev=[0x3cb], succ=[0x3d3]
    =================================
    0x5aa: v5aa(0x40) = CONST 
    0x5ac: v5ac = MLOAD v5aa(0x40)
    0x5ae: v5ae(0x20) = CONST 
    0x5b0: v5b0 = ADD v5ae(0x20), v5ac
    0x5b1: v5b1(0x40) = CONST 
    0x5b3: MSTORE v5b1(0x40), v5b0
    0x5b5: v5b5(0x1) = CONST 
    0x5b8: v5b8(0x20) = CONST 
    0x5bb: v5bb(0x20) = MUL v5b5(0x1), v5b8(0x20)
    0x5bd: v5bd = CODESIZE 
    0x5bf: CODECOPY v5ac, v5bd, v5bb(0x20)
    0x5c2: v5c2 = ADD v5ac, v5bb(0x20)
    0x5ca: JUMP v3cc(0x3d3)

    Begin block 0x3d3
    prev=[0x5a9], succ=[0x3dd, 0x3e7]
    =================================
    0x3d4: v3d4 = CALLER 
    0x3d5: v3d5(0x4) = CONST 
    0x3d7: v3d7 = ADD v3d5(0x4), v3d4
    0x3d8: v3d8 = SLOAD v3d7
    0x3d9: v3d9(0x3e7) = CONST 
    0x3dc: JUMPI v3d9(0x3e7), v3d8

    Begin block 0x3dd
    prev=[0x3d3], succ=[]
    =================================
    0x3dd: v3dd(0x1) = CONST 
    0x3df: v3df(0x20) = CONST 
    0x3e1: MSTORE v3df(0x20), v3dd(0x1)
    0x3e2: v3e2(0x1) = CONST 
    0x3e4: v3e4(0x3f) = CONST 
    0x3e6: REVERT v3e4(0x3f), v3e2(0x1)

    Begin block 0x3e7
    prev=[0x3d3], succ=[0x3f2, 0x42c]
    =================================
    0x3e8: v3e8(0x0) = CONST 
    0x3eb: v3eb = CALLER 
    0x3ed: v3ed = ISZERO v3c3arg1
    0x3ee: v3ee(0x42c) = CONST 
    0x3f1: JUMPI v3ee(0x42c), v3ed

    Begin block 0x3f2
    prev=[0x3e7], succ=[0x42c]
    =================================
    0x3f2: v3f2(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x414: MSTORE v58a, v3f2(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x415: v415 = CALLER 
    0x416: v416(0x4) = CONST 
    0x419: v419 = ADD v58a, v416(0x4)
    0x41a: MSTORE v419, v415
    0x41c: v41c(0x24) = CONST 
    0x41f: v41f = ADD v58a, v41c(0x24)
    0x420: MSTORE v41f, v3c3arg0
    0x424: v424(0x44) = CONST 
    0x428: v428(0x0) = CONST 
    0x357c: v357c(0x42c) = CONST 
    0x359c: JUMP v357c(0x42c)

    Begin block 0x42c
    prev=[0x3e7, 0x3f2], succ=[0x43b, 0x445]
    =================================
    0x42c_0x0: v42c_0 = PHI v3eb, v3c3arg1
    0x42c_0x1: v42c_1 = PHI v428(0x0), v3c3arg0
    0x42c_0x2: v42c_2 = PHI v3e8(0x0), v424(0x44)
    0x42d: v42d(0x20) = CONST 
    0x434: v434 = GAS 
    0x435: v435 = CALL v434, v42c_0, v42c_1, v58a, v42c_2, v5ac, v42d(0x20)
    0x437: v437(0x445) = CONST 
    0x43a: JUMPI v437(0x445), v435

    Begin block 0x43b
    prev=[0x42c], succ=[]
    =================================
    0x43b: v43b(0x2) = CONST 
    0x43d: v43d(0x20) = CONST 
    0x43f: MSTORE v43d(0x20), v43b(0x2)
    0x440: v440(0x1) = CONST 
    0x442: v442(0x3f) = CONST 
    0x444: REVERT v442(0x3f), v440(0x1)

    Begin block 0x445
    prev=[0x42c], succ=[0x44c, 0x262a2]
    =================================
    0x447: v447 = ISZERO v3c3arg1
    0x448: v448(0x262a2) = CONST 
    0x44b: JUMPI v448(0x262a2), v447

    Begin block 0x44c
    prev=[0x445], succ=[0x452, 0x45c]
    =================================
    0x44d: v44d = MLOAD v5ac
    0x44e: v44e(0x45c) = CONST 
    0x451: JUMPI v44e(0x45c), v44d

    Begin block 0x452
    prev=[0x44c], succ=[]
    =================================
    0x452: v452(0x3) = CONST 
    0x454: v454(0x20) = CONST 
    0x456: MSTORE v454(0x20), v452(0x3)
    0x457: v457(0x1) = CONST 
    0x459: v459(0x3f) = CONST 
    0x45b: REVERT v459(0x3f), v457(0x1)

    Begin block 0x45c
    prev=[0x44c], succ=[0x28e15]
    =================================
    0x3f7c: v3f7c(0x28e15) = CONST 
    0x3f9c: JUMP v3f7c(0x28e15)

    Begin block 0x28e15
    prev=[0x45c], succ=[]
    =================================
    0x28e1e: RETURNPRIVATE v3c3arg2

    Begin block 0x262a2
    prev=[0x445], succ=[]
    =================================
    0x262ab: RETURNPRIVATE v3c3arg2

}

function 0x4a1(v4a1arg0, v4a1arg1) private {
    Begin block 0x4a1
    prev=[], succ=[]
    =================================
    0x4a2: v4a2(0x0) = CONST 
    0x4a4: v4a4(0x60) = CONST 
    0x4a6: v4a6(0x40) = CONST 
    0x4a8: v4a8 = MLOAD v4a6(0x40)
    0x4aa: v4aa(0xfe0) = CONST 
    0x4ad: v4ad = ADD v4aa(0xfe0), v4a8
    0x4ae: v4ae(0x40) = CONST 
    0x4b0: MSTORE v4ae(0x40), v4ad
    0x4b2: v4b2(0xfaf) = CONST 
    0x4b6: MSTORE v4a8, v4b2(0xfaf)
    0x4b7: v4b7(0x20) = CONST 
    0x4b9: v4b9 = ADD v4b7(0x20), v4a8
    0x4ba: v4ba(0x5cc) = CONST 
    0x4bd: v4bd(0xfaf) = CONST 
    0x4c1: CODECOPY v4b9, v4ba(0x5cc), v4bd(0xfaf)
    0x4c5: v4c5 = MLOAD v4a8
    0x4c6: v4c6(0x20) = CONST 
    0x4c9: v4c9 = ADD v4a8, v4c6(0x20)
    0x4cc: v4cc = ADD v4c9, v4c5
    0x4cf: MSTORE v4cc, v4a1arg0
    0x4d0: v4d0(0x20) = CONST 
    0x4d3: v4d3 = ADD v4cc, v4d0(0x20)
    0x4d6: v4d6 = ADDRESS 
    0x4d8: MSTORE v4d3, v4d6
    0x4d9: v4d9(0x20) = CONST 
    0x4dc: v4dc = ADD v4d3, v4d9(0x20)
    0x4df: v4df(0x2) = CONST 
    0x4e1: v4e1 = SLOAD v4df(0x2)
    0x4e3: MSTORE v4dc, v4e1
    0x4e4: v4e4(0x20) = CONST 
    0x4e7: v4e7 = ADD v4dc, v4e4(0x20)
    0x4ea: v4ea(0x3) = CONST 
    0x4ec: v4ec = SLOAD v4ea(0x3)
    0x4ee: MSTORE v4e7, v4ec
    0x4ef: v4ef(0x20) = CONST 
    0x4f2: v4f2 = ADD v4e7, v4ef(0x20)
    0x4f6: v4f6(0x40) = CONST 
    0x4f8: MSTORE v4f6(0x40), v4f2
    0x4fb: v4fb = SUB v4f2, v4c9
    0x4fe: v4fe = SHA3 v4c9, v4fb
    0x4ff: v4ff = ADDRESS 
    0x500: v500(0xff) = CONST 
    0x502: v502(0xa0) = CONST 
    0x504: v504(0xff0000000000000000000000000000000000000000) = SHL v502(0xa0), v500(0xff)
    0x505: v505 = OR v504(0xff0000000000000000000000000000000000000000), v4ff
    0x507: MSTORE v4a8, v505
    0x509: v509(0x20) = CONST 
    0x50c: v50c = ADD v4a8, v509(0x20)
    0x50d: MSTORE v50c, v4a1arg0
    0x50f: v50f(0x40) = CONST 
    0x512: v512 = ADD v4a8, v50f(0x40)
    0x513: MSTORE v512, v4fe
    0x514: v514(0x55) = CONST 
    0x516: v516(0xb) = CONST 
    0x519: v519 = ADD v4a8, v516(0xb)
    0x51a: v51a = SHA3 v519, v514(0x55)
    0x51b: v51b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x531: v531 = AND v51a, v51b(0xffffffffffffffffffffffffffffffffffffffff)
    0x53e: RETURNPRIVATE v4a1arg1, v531

}

function fallback()() public {
    Begin block 0x70
    prev=[], succ=[]
    =================================
    0x71: STOP 

}

