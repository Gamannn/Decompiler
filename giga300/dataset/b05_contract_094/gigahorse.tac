// ---- Gigahorse recovered facts ----
// Contract: b05_contract_094
// Public functions (4):
//   fallback()  [0x00000000]
//   kill()  [0x41c0e1b5]
//   wcf(address,uint256)  [0x56131736]
//   withdraw()  [0x3ccfd60b]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x30d8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x8d8: v8d8(0x30d8) = CONST 
    0x8f8: JUMPI v8d8(0x30d8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3ad8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3ccfd60b) = CONST 
    0x3c: v3c = EQ v37(0x3ccfd60b), v35
    0x12d8: v12d8(0x3ad8) = CONST 
    0x12f8: JUMPI v12d8(0x3ad8), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x44d8]
    =================================
    0x42: v42(0x41c0e1b5) = CONST 
    0x47: v47 = EQ v42(0x41c0e1b5), v35
    0x1cd8: v1cd8(0x44d8) = CONST 
    0x1cf8: JUMPI v1cd8(0x44d8), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x30d8, 0x4ed8]
    =================================
    0x4d: v4d(0x56131736) = CONST 
    0x52: v52 = EQ v4d(0x56131736), v35
    0x26d8: v26d8(0x4ed8) = CONST 
    0x26f8: JUMPI v26d8(0x4ed8), v52

    Begin block 0x30d8
    prev=[0x0, 0x4c], succ=[]
    =================================
    0x30f8: v30f8(0x57) = CONST 
    0x3118: CALLPRIVATE v30f8(0x57)

    Begin block 0x4ed8
    prev=[0x4c], succ=[]
    =================================
    0x4ef8: v4ef8(0x87) = CONST 
    0x4f18: CALLPRIVATE v4ef8(0x87)

    Begin block 0x44d8
    prev=[0x41], succ=[]
    =================================
    0x44f8: v44f8(0x70) = CONST 
    0x4518: CALLPRIVATE v44f8(0x70)

    Begin block 0x3ad8
    prev=[0xd], succ=[]
    =================================
    0x3af8: v3af8(0x59) = CONST 
    0x3b18: CALLPRIVATE v3af8(0x59)

}

function 0x1c9(v1c9arg0) private {
    Begin block 0x1c9
    prev=[], succ=[0x21f, 0x258]
    =================================
    0x1ca: v1ca(0x0) = CONST 
    0x1ce: v1ce = SLOAD v1ca(0x0)
    0x1d0: v1d0(0x100) = CONST 
    0x1d3: v1d3(0x1) = EXP v1d0(0x100), v1ca(0x0)
    0x1d5: v1d5 = DIV v1ce, v1d3(0x1)
    0x1d6: v1d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1eb: v1eb = AND v1d6(0xffffffffffffffffffffffffffffffffffffffff), v1d5
    0x1ec: v1ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x201: v201 = AND v1ec(0xffffffffffffffffffffffffffffffffffffffff), v1eb
    0x202: v202 = CALLER 
    0x203: v203(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x218: v218 = AND v203(0xffffffffffffffffffffffffffffffffffffffff), v202
    0x219: v219 = EQ v218, v201
    0x21a: v21a = ISZERO v219
    0x21b: v21b(0x258) = CONST 
    0x21e: JUMPI v21b(0x258), v21a

    Begin block 0x21f
    prev=[0x1c9], succ=[]
    =================================
    0x21f: v21f(0x0) = CONST 
    0x223: v223 = SLOAD v21f(0x0)
    0x225: v225(0x100) = CONST 
    0x228: v228(0x1) = EXP v225(0x100), v21f(0x0)
    0x22a: v22a = DIV v223, v228(0x1)
    0x22b: v22b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x240: v240 = AND v22b(0xffffffffffffffffffffffffffffffffffffffff), v22a
    0x241: v241(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x256: v256 = AND v241(0xffffffffffffffffffffffffffffffffffffffff), v240
    0x257: SELFDESTRUCT v256

    Begin block 0x258
    prev=[0x1c9], succ=[]
    =================================
    0x259: RETURNPRIVATE v1c9arg0

}

function 0x25a(v25aarg0, v25aarg1, v25aarg2) private {
    Begin block 0x25a
    prev=[], succ=[0x2b3, 0x2b7]
    =================================
    0x25b: v25b(0x0) = CONST 
    0x25e: v25e(0x0) = CONST 
    0x261: v261 = SLOAD v25b(0x0)
    0x263: v263(0x100) = CONST 
    0x266: v266(0x1) = EXP v263(0x100), v25e(0x0)
    0x268: v268 = DIV v261, v266(0x1)
    0x269: v269(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27e: v27e = AND v269(0xffffffffffffffffffffffffffffffffffffffff), v268
    0x27f: v27f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x294: v294 = AND v27f(0xffffffffffffffffffffffffffffffffffffffff), v27e
    0x295: v295 = CALLER 
    0x296: v296(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ab: v2ab = AND v296(0xffffffffffffffffffffffffffffffffffffffff), v295
    0x2ac: v2ac = EQ v2ab, v294
    0x2ad: v2ad = ISZERO v2ac
    0x2ae: v2ae = ISZERO v2ad
    0x2af: v2af(0x2b7) = CONST 
    0x2b2: JUMPI v2af(0x2b7), v2ae

    Begin block 0x2b3
    prev=[0x25a], succ=[]
    =================================
    0x2b3: v2b3(0x0) = CONST 
    0x2b6: REVERT v2b3(0x0), v2b3(0x0)

    Begin block 0x2b7
    prev=[0x25a], succ=[0x3ad, 0x3b1]
    =================================
    0x2b8: v2b8 = ADDRESS 
    0x2b9: v2b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ce: v2ce = AND v2b9(0xffffffffffffffffffffffffffffffffffffffff), v2b8
    0x2cf: v2cf = BALANCE v2ce
    0x2d3: v2d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e8: v2e8 = AND v2d3(0xffffffffffffffffffffffffffffffffffffffff), v25aarg1
    0x2e9: v2e9 = CALLVALUE 
    0x2ea: v2ea(0x40) = CONST 
    0x2ec: v2ec = MLOAD v2ea(0x40)
    0x2ef: v2ef(0x706c61792875696e743235362900000000000000000000000000000000000000) = CONST 
    0x311: MSTORE v2ec, v2ef(0x706c61792875696e743235362900000000000000000000000000000000000000)
    0x313: v313(0xd) = CONST 
    0x315: v315 = ADD v313(0xd), v2ec
    0x318: v318(0x40) = CONST 
    0x31a: v31a = MLOAD v318(0x40)
    0x31d: v31d = SUB v315, v31a
    0x31f: v31f = SHA3 v31a, v31d
    0x320: v320(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x33f: v33f = DIV v31f, v320(0x100000000000000000000000000000000000000000000000000000000)
    0x342: v342(0x40) = CONST 
    0x344: v344 = MLOAD v342(0x40)
    0x346: v346(0xffffffff) = CONST 
    0x34b: v34b = AND v346(0xffffffff), v33f
    0x34c: v34c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x36a: v36a = MUL v34c(0x100000000000000000000000000000000000000000000000000000000), v34b
    0x36c: MSTORE v344, v36a
    0x36d: v36d(0x4) = CONST 
    0x36f: v36f = ADD v36d(0x4), v344
    0x373: MSTORE v36f, v25aarg0
    0x374: v374(0x20) = CONST 
    0x376: v376 = ADD v374(0x20), v36f
    0x37a: v37a(0x0) = CONST 
    0x37c: v37c(0x40) = CONST 
    0x37e: v37e = MLOAD v37c(0x40)
    0x381: v381 = SUB v376, v37e
    0x385: v385 = GAS 
    0x386: v386 = CALL v385, v2e8, v2e9, v37e, v381, v37e, v37a(0x0)
    0x38e: v38e = ADDRESS 
    0x38f: v38f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a4: v3a4 = AND v38f(0xffffffffffffffffffffffffffffffffffffffff), v38e
    0x3a5: v3a5 = BALANCE v3a4
    0x3a6: v3a6 = GT v3a5, v2cf
    0x3a7: v3a7 = ISZERO v3a6
    0x3a8: v3a8 = ISZERO v3a7
    0x3a9: v3a9(0x3b1) = CONST 
    0x3ac: JUMPI v3a9(0x3b1), v3a8

    Begin block 0x3ad
    prev=[0x2b7], succ=[]
    =================================
    0x3ad: v3ad(0x0) = CONST 
    0x3b0: REVERT v3ad(0x0), v3ad(0x0)

    Begin block 0x3b1
    prev=[0x2b7], succ=[0x426, 0x42f]
    =================================
    0x3b2: v3b2(0x0) = CONST 
    0x3b6: v3b6 = SLOAD v3b2(0x0)
    0x3b8: v3b8(0x100) = CONST 
    0x3bb: v3bb(0x1) = EXP v3b8(0x100), v3b2(0x0)
    0x3bd: v3bd = DIV v3b6, v3bb(0x1)
    0x3be: v3be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d3: v3d3 = AND v3be(0xffffffffffffffffffffffffffffffffffffffff), v3bd
    0x3d4: v3d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e9: v3e9 = AND v3d4(0xffffffffffffffffffffffffffffffffffffffff), v3d3
    0x3ea: v3ea(0x8fc) = CONST 
    0x3ed: v3ed = ADDRESS 
    0x3ee: v3ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x403: v403 = AND v3ee(0xffffffffffffffffffffffffffffffffffffffff), v3ed
    0x404: v404 = BALANCE v403
    0x407: v407 = ISZERO v404
    0x408: v408 = MUL v407, v3ea(0x8fc)
    0x40a: v40a(0x40) = CONST 
    0x40c: v40c = MLOAD v40a(0x40)
    0x40d: v40d(0x0) = CONST 
    0x40f: v40f(0x40) = CONST 
    0x411: v411 = MLOAD v40f(0x40)
    0x414: v414 = SUB v40c, v411
    0x419: v419 = CALL v408, v3e9, v404, v411, v414, v411, v40d(0x0)
    0x41f: v41f = ISZERO v419
    0x421: v421 = ISZERO v41f
    0x422: v422(0x42f) = CONST 
    0x425: JUMPI v422(0x42f), v421

    Begin block 0x426
    prev=[0x3b1], succ=[]
    =================================
    0x426: v426 = RETURNDATASIZE 
    0x427: v427(0x0) = CONST 
    0x42a: RETURNDATACOPY v427(0x0), v427(0x0), v426
    0x42b: v42b = RETURNDATASIZE 
    0x42c: v42c(0x0) = CONST 
    0x42e: REVERT v42c(0x0), v42b

    Begin block 0x42f
    prev=[0x3b1], succ=[]
    =================================
    0x434: RETURNPRIVATE v25aarg2

}

function fallback()() public {
    Begin block 0x57
    prev=[], succ=[]
    =================================
    0x58: STOP 

}

function withdraw()() public {
    Begin block 0x59
    prev=[], succ=[0x61, 0x65]
    =================================
    0x5a: v5a = CALLVALUE 
    0x5c: v5c = ISZERO v5a
    0x5d: v5d(0x65) = CONST 
    0x60: JUMPI v5d(0x65), v5c

    Begin block 0x61
    prev=[0x59], succ=[]
    =================================
    0x61: v61(0x0) = CONST 
    0x64: REVERT v61(0x0), v61(0x0)

    Begin block 0x65
    prev=[0x59], succ=[0x6e]
    =================================
    0x67: v67(0x6e) = CONST 
    0x6a: v6a(0xc7) = CONST 
    0x6d: CALLPRIVATE v6a(0xc7), v67(0x6e)

    Begin block 0x6e
    prev=[0x65], succ=[]
    =================================
    0x6f: STOP 

}

function kill()() public {
    Begin block 0x70
    prev=[], succ=[0x78, 0x7c]
    =================================
    0x71: v71 = CALLVALUE 
    0x73: v73 = ISZERO v71
    0x74: v74(0x7c) = CONST 
    0x77: JUMPI v74(0x7c), v73

    Begin block 0x78
    prev=[0x70], succ=[]
    =================================
    0x78: v78(0x0) = CONST 
    0x7b: REVERT v78(0x0), v78(0x0)

    Begin block 0x7c
    prev=[0x70], succ=[0x85]
    =================================
    0x7e: v7e(0x85) = CONST 
    0x81: v81(0x1c9) = CONST 
    0x84: CALLPRIVATE v81(0x1c9), v7e(0x85)

    Begin block 0x85
    prev=[0x7c], succ=[]
    =================================
    0x86: STOP 

}

function wcf(address,uint256)() public {
    Begin block 0x87
    prev=[], succ=[0xc5]
    =================================
    0x88: v88(0xc5) = CONST 
    0x8b: v8b(0x4) = CONST 
    0x8e: v8e = CALLDATASIZE 
    0x8f: v8f = SUB v8e, v8b(0x4)
    0x91: v91 = ADD v8b(0x4), v8f
    0x95: v95 = CALLDATALOAD v8b(0x4)
    0x96: v96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab: vab = AND v96(0xffffffffffffffffffffffffffffffffffffffff), v95
    0xad: vad(0x20) = CONST 
    0xaf: vaf(0x24) = ADD vad(0x20), v8b(0x4)
    0xb5: vb5 = CALLDATALOAD vaf(0x24)
    0xb7: vb7(0x20) = CONST 
    0xb9: vb9(0x44) = ADD vb7(0x20), vaf(0x24)
    0xc1: vc1(0x25a) = CONST 
    0xc4: CALLPRIVATE vc1(0x25a), vb5, vab, v88(0xc5)

    Begin block 0xc5
    prev=[0x87], succ=[]
    =================================
    0xc6: STOP 

}

function 0xc7(vc7arg0) private {
    Begin block 0xc7
    prev=[], succ=[0x11e, 0x122]
    =================================
    0xc8: vc8(0x0) = CONST 
    0xcc: vcc = SLOAD vc8(0x0)
    0xce: vce(0x100) = CONST 
    0xd1: vd1(0x1) = EXP vce(0x100), vc8(0x0)
    0xd3: vd3 = DIV vcc, vd1(0x1)
    0xd4: vd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9: ve9 = AND vd4(0xffffffffffffffffffffffffffffffffffffffff), vd3
    0xea: vea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff: vff = AND vea(0xffffffffffffffffffffffffffffffffffffffff), ve9
    0x100: v100 = CALLER 
    0x101: v101(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116: v116 = AND v101(0xffffffffffffffffffffffffffffffffffffffff), v100
    0x117: v117 = EQ v116, vff
    0x118: v118 = ISZERO v117
    0x119: v119 = ISZERO v118
    0x11a: v11a(0x122) = CONST 
    0x11d: JUMPI v11a(0x122), v119

    Begin block 0x11e
    prev=[0xc7], succ=[]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x121: REVERT v11e(0x0), v11e(0x0)

    Begin block 0x122
    prev=[0xc7], succ=[0x144, 0x148]
    =================================
    0x123: v123(0x0) = CONST 
    0x125: v125 = ADDRESS 
    0x126: v126(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b: v13b = AND v126(0xffffffffffffffffffffffffffffffffffffffff), v125
    0x13c: v13c = BALANCE v13b
    0x13d: v13d = GT v13c, v123(0x0)
    0x13e: v13e = ISZERO v13d
    0x13f: v13f = ISZERO v13e
    0x140: v140(0x148) = CONST 
    0x143: JUMPI v140(0x148), v13f

    Begin block 0x144
    prev=[0x122], succ=[]
    =================================
    0x144: v144(0x0) = CONST 
    0x147: REVERT v144(0x0), v144(0x0)

    Begin block 0x148
    prev=[0x122], succ=[0x1bd, 0x1c6]
    =================================
    0x149: v149(0x0) = CONST 
    0x14d: v14d = SLOAD v149(0x0)
    0x14f: v14f(0x100) = CONST 
    0x152: v152(0x1) = EXP v14f(0x100), v149(0x0)
    0x154: v154 = DIV v14d, v152(0x1)
    0x155: v155(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a: v16a = AND v155(0xffffffffffffffffffffffffffffffffffffffff), v154
    0x16b: v16b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180: v180 = AND v16b(0xffffffffffffffffffffffffffffffffffffffff), v16a
    0x181: v181(0x8fc) = CONST 
    0x184: v184 = ADDRESS 
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a: v19a = AND v185(0xffffffffffffffffffffffffffffffffffffffff), v184
    0x19b: v19b = BALANCE v19a
    0x19e: v19e = ISZERO v19b
    0x19f: v19f = MUL v19e, v181(0x8fc)
    0x1a1: v1a1(0x40) = CONST 
    0x1a3: v1a3 = MLOAD v1a1(0x40)
    0x1a4: v1a4(0x0) = CONST 
    0x1a6: v1a6(0x40) = CONST 
    0x1a8: v1a8 = MLOAD v1a6(0x40)
    0x1ab: v1ab = SUB v1a3, v1a8
    0x1b0: v1b0 = CALL v19f, v180, v19b, v1a8, v1ab, v1a8, v1a4(0x0)
    0x1b6: v1b6 = ISZERO v1b0
    0x1b8: v1b8 = ISZERO v1b6
    0x1b9: v1b9(0x1c6) = CONST 
    0x1bc: JUMPI v1b9(0x1c6), v1b8

    Begin block 0x1bd
    prev=[0x148], succ=[]
    =================================
    0x1bd: v1bd = RETURNDATASIZE 
    0x1be: v1be(0x0) = CONST 
    0x1c1: RETURNDATACOPY v1be(0x0), v1be(0x0), v1bd
    0x1c2: v1c2 = RETURNDATASIZE 
    0x1c3: v1c3(0x0) = CONST 
    0x1c5: REVERT v1c3(0x0), v1c2

    Begin block 0x1c6
    prev=[0x148], succ=[]
    =================================
    0x1c8: RETURNPRIVATE vc7arg0

}

