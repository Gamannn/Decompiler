// ---- Gigahorse recovered facts ----
// Contract: b05_contract_130
// Public functions (7):
//   TechnicalRise()  [0x1be22528]
//   fallback()  [0x00000000]
//   feeRate()  [0x978bbdb9]
//   fund()  [0xb60d4288]
//   kBalance()  [0xbfbfa8e4]
//   lastBidder()  [0x8547af30]
//   timeOut()  [0x614d85e1]
// Storage (5 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x8e2c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x482c: v482c(0x8e2c) = CONST 
    0x484c: JUMPI v482c(0x8e2c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x982c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1be22528) = CONST 
    0x3c: v3c = EQ v37(0x1be22528), v35
    0x522c: v522c(0x982c) = CONST 
    0x524c: JUMPI v522c(0x982c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xa22c]
    =================================
    0x42: v42(0x614d85e1) = CONST 
    0x47: v47 = EQ v42(0x614d85e1), v35
    0x5c2c: v5c2c(0xa22c) = CONST 
    0x5c4c: JUMPI v5c2c(0xa22c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xac2c]
    =================================
    0x4d: v4d(0x8547af30) = CONST 
    0x52: v52 = EQ v4d(0x8547af30), v35
    0x662c: v662c(0xac2c) = CONST 
    0x664c: JUMPI v662c(0xac2c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xb62c]
    =================================
    0x58: v58(0x978bbdb9) = CONST 
    0x5d: v5d = EQ v58(0x978bbdb9), v35
    0x702c: v702c(0xb62c) = CONST 
    0x704c: JUMPI v702c(0xb62c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xc02c]
    =================================
    0x63: v63(0xb60d4288) = CONST 
    0x68: v68 = EQ v63(0xb60d4288), v35
    0x7a2c: v7a2c(0xc02c) = CONST 
    0x7a4c: JUMPI v7a2c(0xc02c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x8e2c, 0xca2c]
    =================================
    0x6e: v6e(0xbfbfa8e4) = CONST 
    0x73: v73 = EQ v6e(0xbfbfa8e4), v35
    0x842c: v842c(0xca2c) = CONST 
    0x844c: JUMPI v842c(0xca2c), v73

    Begin block 0x8e2c
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x8e4c: v8e4c(0x78) = CONST 
    0x8e6c: CALLPRIVATE v8e4c(0x78)

    Begin block 0xca2c
    prev=[0x6d], succ=[]
    =================================
    0xca4c: vca4c(0x188) = CONST 
    0xca6c: CALLPRIVATE vca4c(0x188)

    Begin block 0xc02c
    prev=[0x62], succ=[]
    =================================
    0xc04c: vc04c(0x17e) = CONST 
    0xc06c: CALLPRIVATE vc04c(0x17e)

    Begin block 0xb62c
    prev=[0x57], succ=[]
    =================================
    0xb64c: vb64c(0x155) = CONST 
    0xb66c: CALLPRIVATE vb64c(0x155)

    Begin block 0xac2c
    prev=[0x4c], succ=[]
    =================================
    0xac4c: vac4c(0x100) = CONST 
    0xac6c: CALLPRIVATE vac4c(0x100)

    Begin block 0xa22c
    prev=[0x41], succ=[]
    =================================
    0xa24c: va24c(0xd7) = CONST 
    0xa26c: CALLPRIVATE va24c(0xd7)

    Begin block 0x982c
    prev=[0xd], succ=[]
    =================================
    0x984c: v984c(0x82) = CONST 
    0x986c: CALLPRIVATE v984c(0x82)

}

function lastBidder()() public {
    Begin block 0x100
    prev=[], succ=[0x107, 0x10b]
    =================================
    0x101: v101 = CALLVALUE 
    0x102: v102 = ISZERO v101
    0x103: v103(0x10b) = CONST 
    0x106: JUMPI v103(0x10b), v102

    Begin block 0x107
    prev=[0x100], succ=[]
    =================================
    0x107: v107(0x0) = CONST 
    0x10a: REVERT v107(0x0), v107(0x0)

    Begin block 0x10b
    prev=[0x100], succ=[0x373]
    =================================
    0x10c: v10c(0x113) = CONST 
    0x10f: v10f(0x373) = CONST 
    0x112: JUMP v10f(0x373)

    Begin block 0x373
    prev=[0x10b], succ=[0x113]
    =================================
    0x374: v374(0x4) = CONST 
    0x376: v376(0x0) = CONST 
    0x379: v379 = SLOAD v374(0x4)
    0x37b: v37b(0x100) = CONST 
    0x37e: v37e(0x1) = EXP v37b(0x100), v376(0x0)
    0x380: v380 = DIV v379, v37e(0x1)
    0x381: v381(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x396: v396 = AND v381(0xffffffffffffffffffffffffffffffffffffffff), v380
    0x398: JUMP v10c(0x113)

    Begin block 0x113
    prev=[0x373], succ=[]
    =================================
    0x114: v114(0x40) = CONST 
    0x116: v116 = MLOAD v114(0x40)
    0x119: v119(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e: v12e = AND v119(0xffffffffffffffffffffffffffffffffffffffff), v396
    0x12f: v12f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144: v144 = AND v12f(0xffffffffffffffffffffffffffffffffffffffff), v12e
    0x146: MSTORE v116, v144
    0x147: v147(0x20) = CONST 
    0x149: v149 = ADD v147(0x20), v116
    0x14d: v14d(0x40) = CONST 
    0x14f: v14f = MLOAD v14d(0x40)
    0x152: v152 = SUB v149, v14f
    0x154: RETURN v14f, v152

}

function feeRate()() public {
    Begin block 0x155
    prev=[], succ=[0x15c, 0x160]
    =================================
    0x156: v156 = CALLVALUE 
    0x157: v157 = ISZERO v156
    0x158: v158(0x160) = CONST 
    0x15b: JUMPI v158(0x160), v157

    Begin block 0x15c
    prev=[0x155], succ=[]
    =================================
    0x15c: v15c(0x0) = CONST 
    0x15f: REVERT v15c(0x0), v15c(0x0)

    Begin block 0x160
    prev=[0x155], succ=[0x399]
    =================================
    0x161: v161(0x168) = CONST 
    0x164: v164(0x399) = CONST 
    0x167: JUMP v164(0x399)

    Begin block 0x399
    prev=[0x160], succ=[0x168]
    =================================
    0x39a: v39a(0x2) = CONST 
    0x39c: v39c = SLOAD v39a(0x2)
    0x39e: JUMP v161(0x168)

    Begin block 0x168
    prev=[0x399], succ=[]
    =================================
    0x169: v169(0x40) = CONST 
    0x16b: v16b = MLOAD v169(0x40)
    0x16f: MSTORE v16b, v39c
    0x170: v170(0x20) = CONST 
    0x172: v172 = ADD v170(0x20), v16b
    0x176: v176(0x40) = CONST 
    0x178: v178 = MLOAD v176(0x40)
    0x17b: v17b = SUB v172, v178
    0x17d: RETURN v178, v17b

}

function fund()() public {
    Begin block 0x17e
    prev=[], succ=[0x186]
    =================================
    0x17f: v17f(0x186) = CONST 
    0x182: v182(0x1b1) = CONST 
    0x185: CALLPRIVATE v182(0x1b1), v17f(0x186)

    Begin block 0x186
    prev=[0x17e], succ=[]
    =================================
    0x187: STOP 

}

function kBalance()() public {
    Begin block 0x188
    prev=[], succ=[0x18f, 0x193]
    =================================
    0x189: v189 = CALLVALUE 
    0x18a: v18a = ISZERO v189
    0x18b: v18b(0x193) = CONST 
    0x18e: JUMPI v18b(0x193), v18a

    Begin block 0x18f
    prev=[0x188], succ=[]
    =================================
    0x18f: v18f(0x0) = CONST 
    0x192: REVERT v18f(0x0), v18f(0x0)

    Begin block 0x193
    prev=[0x188], succ=[0x39f]
    =================================
    0x194: v194(0x19b) = CONST 
    0x197: v197(0x39f) = CONST 
    0x19a: JUMP v197(0x39f)

    Begin block 0x39f
    prev=[0x193], succ=[0x19b]
    =================================
    0x3a0: v3a0(0x1) = CONST 
    0x3a2: v3a2 = SLOAD v3a0(0x1)
    0x3a4: JUMP v194(0x19b)

    Begin block 0x19b
    prev=[0x39f], succ=[]
    =================================
    0x19c: v19c(0x40) = CONST 
    0x19e: v19e = MLOAD v19c(0x40)
    0x1a2: MSTORE v19e, v3a2
    0x1a3: v1a3(0x20) = CONST 
    0x1a5: v1a5 = ADD v1a3(0x20), v19e
    0x1a9: v1a9(0x40) = CONST 
    0x1ab: v1ab = MLOAD v1a9(0x40)
    0x1ae: v1ae = SUB v1a5, v1ab
    0x1b0: RETURN v1ab, v1ae

}

function 0x1b1(v1b1arg0) private {
    Begin block 0x1b1
    prev=[], succ=[0x1c0, 0x1c1]
    =================================
    0x1b2: v1b2(0x0) = CONST 
    0x1b5: v1b5(0x2) = CONST 
    0x1b7: v1b7 = SLOAD v1b5(0x2)
    0x1b8: v1b8 = CALLVALUE 
    0x1ba: v1ba = ISZERO v1b7
    0x1bb: v1bb = ISZERO v1ba
    0x1bc: v1bc(0x1c1) = CONST 
    0x1bf: JUMPI v1bc(0x1c1), v1bb

    Begin block 0x1c0
    prev=[0x1b1], succ=[]
    =================================
    0x1c0: THROW 

    Begin block 0x1c1
    prev=[0x1b1], succ=[0x237, 0x23b]
    =================================
    0x1c2: v1c2 = DIV v1b8, v1b7
    0x1c6: v1c6 = CALLVALUE 
    0x1c7: v1c7 = SUB v1c6, v1c2
    0x1cb: v1cb(0x1) = CONST 
    0x1cd: v1cd(0x0) = CONST 
    0x1d1: v1d1 = SLOAD v1cb(0x1)
    0x1d2: v1d2 = ADD v1d1, v1c7
    0x1d8: SSTORE v1cb(0x1), v1d2
    0x1da: v1da(0x3) = CONST 
    0x1dc: v1dc(0x0) = CONST 
    0x1df: v1df = SLOAD v1da(0x3)
    0x1e1: v1e1(0x100) = CONST 
    0x1e4: v1e4(0x1) = EXP v1e1(0x100), v1dc(0x0)
    0x1e6: v1e6 = DIV v1df, v1e4(0x1)
    0x1e7: v1e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fc: v1fc = AND v1e7(0xffffffffffffffffffffffffffffffffffffffff), v1e6
    0x1fd: v1fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x212: v212 = AND v1fd(0xffffffffffffffffffffffffffffffffffffffff), v1fc
    0x213: v213(0x8fc) = CONST 
    0x219: v219 = ISZERO v1c2
    0x21a: v21a = MUL v219, v213(0x8fc)
    0x21c: v21c(0x40) = CONST 
    0x21e: v21e = MLOAD v21c(0x40)
    0x21f: v21f(0x0) = CONST 
    0x221: v221(0x40) = CONST 
    0x223: v223 = MLOAD v221(0x40)
    0x226: v226 = SUB v21e, v223
    0x22b: v22b = CALL v21a, v212, v1c2, v223, v226, v223, v21f(0x0)
    0x231: v231 = ISZERO v22b
    0x232: v232 = ISZERO v231
    0x233: v233(0x23b) = CONST 
    0x236: JUMPI v233(0x23b), v232

    Begin block 0x237
    prev=[0x1c1], succ=[]
    =================================
    0x237: v237(0x0) = CONST 
    0x23a: REVERT v237(0x0), v237(0x0)

    Begin block 0x23b
    prev=[0x1c1], succ=[0x24b, 0x25f]
    =================================
    0x23c: v23c(0x232bff5f46c000) = CONST 
    0x245: v245 = LT v1c7, v23c(0x232bff5f46c000)
    0x246: v246 = ISZERO v245
    0x247: v247(0x25f) = CONST 
    0x24a: JUMPI v247(0x25f), v246

    Begin block 0x24b
    prev=[0x23b], succ=[0x23e0]
    =================================
    0x24b: v24b(0x78) = CONST 
    0x24d: v24d(0x0) = CONST 
    0x252: v252 = SLOAD v24d(0x0)
    0x253: v253 = ADD v252, v24b(0x78)
    0x259: SSTORE v24d(0x0), v253
    0x25b: v25b(0x23e0) = CONST 
    0x25e: JUMP v25b(0x23e0)

    Begin block 0x23e0
    prev=[0x24b], succ=[]
    =================================
    0x23e3: RETURNPRIVATE v1b1arg0

    Begin block 0x25f
    prev=[0x23b], succ=[0x26b, 0x2df]
    =================================
    0x260: v260 = TIMESTAMP 
    0x261: v261(0x0) = CONST 
    0x263: v263 = SLOAD v261(0x0)
    0x264: v264 = GT v263, v260
    0x265: v265 = ISZERO v264
    0x266: v266 = ISZERO v265
    0x267: v267(0x2df) = CONST 
    0x26a: JUMPI v267(0x2df), v266

    Begin block 0x26b
    prev=[0x25f], succ=[0x2cc, 0x2d0]
    =================================
    0x26b: v26b(0x4) = CONST 
    0x26d: v26d(0x0) = CONST 
    0x270: v270 = SLOAD v26b(0x4)
    0x272: v272(0x100) = CONST 
    0x275: v275(0x1) = EXP v272(0x100), v26d(0x0)
    0x277: v277 = DIV v270, v275(0x1)
    0x278: v278(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28d: v28d = AND v278(0xffffffffffffffffffffffffffffffffffffffff), v277
    0x28e: v28e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a3: v2a3 = AND v28e(0xffffffffffffffffffffffffffffffffffffffff), v28d
    0x2a4: v2a4(0x8fc) = CONST 
    0x2a8: v2a8(0x1) = CONST 
    0x2aa: v2aa = SLOAD v2a8(0x1)
    0x2ab: v2ab = SUB v2aa, v1c7
    0x2ae: v2ae = ISZERO v2ab
    0x2af: v2af = MUL v2ae, v2a4(0x8fc)
    0x2b1: v2b1(0x40) = CONST 
    0x2b3: v2b3 = MLOAD v2b1(0x40)
    0x2b4: v2b4(0x0) = CONST 
    0x2b6: v2b6(0x40) = CONST 
    0x2b8: v2b8 = MLOAD v2b6(0x40)
    0x2bb: v2bb = SUB v2b3, v2b8
    0x2c0: v2c0 = CALL v2af, v2a3, v2ab, v2b8, v2bb, v2b8, v2b4(0x0)
    0x2c6: v2c6 = ISZERO v2c0
    0x2c7: v2c7 = ISZERO v2c6
    0x2c8: v2c8(0x2d0) = CONST 
    0x2cb: JUMPI v2c8(0x2d0), v2c7

    Begin block 0x2cc
    prev=[0x26b], succ=[]
    =================================
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: REVERT v2cc(0x0), v2cc(0x0)

    Begin block 0x2d0
    prev=[0x26b], succ=[0x2df]
    =================================
    0x2d2: v2d2(0x1) = CONST 
    0x2d6: SSTORE v2d2(0x1), v1c7
    0x2d8: v2d8 = TIMESTAMP 
    0x2d9: v2d9(0x0) = CONST 
    0x2dd: SSTORE v2d9(0x0), v2d8
    0x7c0: v7c0(0x2df) = CONST 
    0x7e0: JUMP v7c0(0x2df)

    Begin block 0x2df
    prev=[0x25f, 0x2d0], succ=[0x2f1, 0x2f2]
    =================================
    0x2e1: v2e1(0x526f1e874dd20000) = CONST 
    0x2eb: v2eb = ISZERO v1c7
    0x2ec: v2ec = ISZERO v2eb
    0x2ed: v2ed(0x2f2) = CONST 
    0x2f0: JUMPI v2ed(0x2f2), v2ec

    Begin block 0x2f1
    prev=[0x2df], succ=[]
    =================================
    0x2f1: THROW 

    Begin block 0x2f2
    prev=[0x2df], succ=[0x2403]
    =================================
    0x2f3: v2f3 = DIV v2e1(0x526f1e874dd20000), v1c7
    0x2f4: v2f4(0x0) = CONST 
    0x2f9: v2f9 = SLOAD v2f4(0x0)
    0x2fa: v2fa = ADD v2f9, v2f3
    0x300: SSTORE v2f4(0x0), v2fa
    0x302: v302 = CALLER 
    0x303: v303(0x4) = CONST 
    0x305: v305(0x0) = CONST 
    0x307: v307(0x100) = CONST 
    0x30a: v30a(0x1) = EXP v307(0x100), v305(0x0)
    0x30c: v30c = SLOAD v303(0x4)
    0x30e: v30e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x323: v323(0xffffffffffffffffffffffffffffffffffffffff) = MUL v30e(0xffffffffffffffffffffffffffffffffffffffff), v30a(0x1)
    0x324: v324(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v323(0xffffffffffffffffffffffffffffffffffffffff)
    0x325: v325 = AND v324(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v30c
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33d: v33d = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v302
    0x33e: v33e = MUL v33d, v30a(0x1)
    0x33f: v33f = OR v33e, v325
    0x341: SSTORE v303(0x4), v33f
    0x11c0: v11c0(0x2403) = CONST 
    0x11e0: JUMP v11c0(0x2403)

    Begin block 0x2403
    prev=[0x2f2], succ=[]
    =================================
    0x2406: RETURNPRIVATE v1b1arg0

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[0x80]
    =================================
    0x79: v79(0x80) = CONST 
    0x7c: v7c(0x1b1) = CONST 
    0x7f: CALLPRIVATE v7c(0x1b1), v79(0x80)

    Begin block 0x80
    prev=[0x78], succ=[]
    =================================
    0x81: STOP 

}

function TechnicalRise()() public {
    Begin block 0x82
    prev=[], succ=[0x89, 0x8d]
    =================================
    0x83: v83 = CALLVALUE 
    0x84: v84 = ISZERO v83
    0x85: v85(0x8d) = CONST 
    0x88: JUMPI v85(0x8d), v84

    Begin block 0x89
    prev=[0x82], succ=[]
    =================================
    0x89: v89(0x0) = CONST 
    0x8c: REVERT v89(0x0), v89(0x0)

    Begin block 0x8d
    prev=[0x82], succ=[0x347]
    =================================
    0x8e: v8e(0x95) = CONST 
    0x91: v91(0x347) = CONST 
    0x94: JUMP v91(0x347)

    Begin block 0x347
    prev=[0x8d], succ=[0x95]
    =================================
    0x348: v348(0x3) = CONST 
    0x34a: v34a(0x0) = CONST 
    0x34d: v34d = SLOAD v348(0x3)
    0x34f: v34f(0x100) = CONST 
    0x352: v352(0x1) = EXP v34f(0x100), v34a(0x0)
    0x354: v354 = DIV v34d, v352(0x1)
    0x355: v355(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36a: v36a = AND v355(0xffffffffffffffffffffffffffffffffffffffff), v354
    0x36c: JUMP v8e(0x95)

    Begin block 0x95
    prev=[0x347], succ=[]
    =================================
    0x96: v96(0x40) = CONST 
    0x98: v98 = MLOAD v96(0x40)
    0x9b: v9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0: vb0 = AND v9b(0xffffffffffffffffffffffffffffffffffffffff), v36a
    0xb1: vb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6: vc6 = AND vb1(0xffffffffffffffffffffffffffffffffffffffff), vb0
    0xc8: MSTORE v98, vc6
    0xc9: vc9(0x20) = CONST 
    0xcb: vcb = ADD vc9(0x20), v98
    0xcf: vcf(0x40) = CONST 
    0xd1: vd1 = MLOAD vcf(0x40)
    0xd4: vd4 = SUB vcb, vd1
    0xd6: RETURN vd1, vd4

}

function timeOut()() public {
    Begin block 0xd7
    prev=[], succ=[0xde, 0xe2]
    =================================
    0xd8: vd8 = CALLVALUE 
    0xd9: vd9 = ISZERO vd8
    0xda: vda(0xe2) = CONST 
    0xdd: JUMPI vda(0xe2), vd9

    Begin block 0xde
    prev=[0xd7], succ=[]
    =================================
    0xde: vde(0x0) = CONST 
    0xe1: REVERT vde(0x0), vde(0x0)

    Begin block 0xe2
    prev=[0xd7], succ=[0x36d]
    =================================
    0xe3: ve3(0xea) = CONST 
    0xe6: ve6(0x36d) = CONST 
    0xe9: JUMP ve6(0x36d)

    Begin block 0x36d
    prev=[0xe2], succ=[0xea]
    =================================
    0x36e: v36e(0x0) = CONST 
    0x370: v370 = SLOAD v36e(0x0)
    0x372: JUMP ve3(0xea)

    Begin block 0xea
    prev=[0x36d], succ=[]
    =================================
    0xeb: veb(0x40) = CONST 
    0xed: ved = MLOAD veb(0x40)
    0xf1: MSTORE ved, v370
    0xf2: vf2(0x20) = CONST 
    0xf4: vf4 = ADD vf2(0x20), ved
    0xf8: vf8(0x40) = CONST 
    0xfa: vfa = MLOAD vf8(0x40)
    0xfd: vfd = SUB vf4, vfa
    0xff: RETURN vfa, vfd

}

