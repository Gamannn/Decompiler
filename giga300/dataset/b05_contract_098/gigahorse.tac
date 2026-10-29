// ---- Gigahorse recovered facts ----
// Contract: b05_contract_098
// Public functions (3):
//   fallback()  [0x00000000]
//   sweep(address,uint256)  [0x6ea056a9]
//   tokenFallback(address,uint256,bytes)  [0xc0ee0b8a]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2384]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x584: v584(0x2384) = CONST 
    0x5a4: JUMPI v584(0x2384), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2d84]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6ea056a9) = CONST 
    0x3b: v3b = EQ v34, v35(0x6ea056a9)
    0xf84: vf84(0x2d84) = CONST 
    0xfa4: JUMPI vf84(0x2d84), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x3784, 0x2384]
    =================================
    0x41: v41(0xc0ee0b8a) = CONST 
    0x46: v46 = EQ v41(0xc0ee0b8a), v34
    0x1984: v1984(0x3784) = CONST 
    0x19a4: JUMPI v1984(0x3784), v46

    Begin block 0x3784
    prev=[0x40], succ=[]
    =================================
    0x37a4: v37a4(0x123) = CONST 
    0x37c4: CALLPRIVATE v37a4(0x123)

    Begin block 0x2384
    prev=[0x0, 0x40], succ=[]
    =================================
    0x23a4: v23a4(0x4b) = CONST 
    0x23c4: CALLPRIVATE v23a4(0x4b)

    Begin block 0x2d84
    prev=[0xd], succ=[]
    =================================
    0x2da4: v2da4(0xde) = CONST 
    0x2dc4: CALLPRIVATE v2da4(0xde)

}

function tokenFallback(address,uint256,bytes)() public {
    Begin block 0x123
    prev=[], succ=[0x12b, 0x12f]
    =================================
    0x124: v124 = CALLVALUE 
    0x126: v126 = ISZERO v124
    0x127: v127(0x12f) = CONST 
    0x12a: JUMPI v127(0x12f), v126

    Begin block 0x12b
    prev=[0x123], succ=[]
    =================================
    0x12b: v12b(0x0) = CONST 
    0x12e: REVERT v12b(0x0), v12b(0x0)

    Begin block 0x12f
    prev=[0x123], succ=[0x199]
    =================================
    0x131: v131(0x40) = CONST 
    0x134: v134 = MLOAD v131(0x40)
    0x135: v135(0x20) = CONST 
    0x137: v137(0x4) = CONST 
    0x139: v139(0x44) = CONST 
    0x13b: v13b = CALLDATALOAD v139(0x44)
    0x13e: v13e = ADD v13b, v137(0x4)
    0x13f: v13f = CALLDATALOAD v13e
    0x140: v140(0x1f) = CONST 
    0x143: v143 = ADD v13f, v140(0x1f)
    0x146: v146 = DIV v143, v135(0x20)
    0x148: v148 = MUL v135(0x20), v146
    0x14a: v14a = ADD v134, v148
    0x14c: v14c = ADD v135(0x20), v14a
    0x14f: MSTORE v131(0x40), v14c
    0x152: MSTORE v134, v13f
    0x153: v153(0x199) = CONST 
    0x158: v158 = CALLDATALOAD v137(0x4)
    0x159: v159(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e: v16e = AND v159(0xffffffffffffffffffffffffffffffffffffffff), v158
    0x170: v170(0x24) = CONST 
    0x173: v173 = CALLDATALOAD v170(0x24)
    0x175: v175 = CALLDATASIZE 
    0x178: v178(0x64) = CONST 
    0x17c: v17c = ADD v170(0x24), v13b
    0x182: v182 = ADD v134, v135(0x20)
    0x188: CALLDATACOPY v182, v17c, v13f
    0x18d: v18d(0x282) = CONST 
    0x198: CALLPRIVATE v18d(0x282), v134, v173, v16e, v153(0x199)

    Begin block 0x199
    prev=[0x12f], succ=[]
    =================================
    0x19a: STOP 

}

function 0x282(v282arg0, v282arg1, v282arg2, v282arg3) private {
    Begin block 0x282
    prev=[], succ=[]
    =================================
    0x286: RETURNPRIVATE v282arg3

}

function fallback()() public {
    Begin block 0x4b
    prev=[], succ=[0xc0, 0xc4]
    =================================
    0x4c: v4c(0x0) = CONST 
    0x4f: v4f = SLOAD v4c(0x0)
    0x50: v50(0x40) = CONST 
    0x53: v53 = MLOAD v50(0x40)
    0x54: v54(0x3128012a00000000000000000000000000000000000000000000000000000000) = CONST 
    0x76: MSTORE v53, v54(0x3128012a00000000000000000000000000000000000000000000000000000000)
    0x77: v77 = CALLER 
    0x78: v78(0x4) = CONST 
    0x7b: v7b = ADD v53, v78(0x4)
    0x7c: MSTORE v7b, v77
    0x7d: v7d = ADDRESS 
    0x7e: v7e(0x24) = CONST 
    0x81: v81 = ADD v53, v7e(0x24)
    0x82: MSTORE v81, v7d
    0x83: v83 = CALLVALUE 
    0x84: v84(0x44) = CONST 
    0x87: v87 = ADD v53, v84(0x44)
    0x88: MSTORE v87, v83
    0x8a: v8a = MLOAD v50(0x40)
    0x8b: v8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2: va2 = AND v4f, v8b(0xffffffffffffffffffffffffffffffffffffffff)
    0xa4: va4(0x3128012a) = CONST 
    0xaa: vaa(0x64) = CONST 
    0xae: vae = ADD v53, vaa(0x64)
    0xb2: vb2 = SUB v53, v8a
    0xb3: vb3 = ADD vb2, vaa(0x64)
    0xb8: vb8 = EXTCODESIZE va2
    0xb9: vb9 = ISZERO vb8
    0xbb: vbb = ISZERO vb9
    0xbc: vbc(0xc4) = CONST 
    0xbf: JUMPI vbc(0xc4), vbb

    Begin block 0xc0
    prev=[0x4b], succ=[]
    =================================
    0xc0: vc0(0x0) = CONST 
    0xc3: REVERT vc0(0x0), vc0(0x0)

    Begin block 0xc4
    prev=[0x4b], succ=[0xcf, 0xd8]
    =================================
    0xc6: vc6 = GAS 
    0xc7: vc7 = CALL vc6, va2, v4c(0x0), v8a, vb3, v8a, v4c(0x0)
    0xc8: vc8 = ISZERO vc7
    0xca: vca = ISZERO vc8
    0xcb: vcb(0xd8) = CONST 
    0xce: JUMPI vcb(0xd8), vca

    Begin block 0xcf
    prev=[0xc4], succ=[]
    =================================
    0xcf: vcf = RETURNDATASIZE 
    0xd0: vd0(0x0) = CONST 
    0xd3: RETURNDATACOPY vd0(0x0), vd0(0x0), vcf
    0xd4: vd4 = RETURNDATASIZE 
    0xd5: vd5(0x0) = CONST 
    0xd7: REVERT vd5(0x0), vd4

    Begin block 0xd8
    prev=[0xc4], succ=[]
    =================================
    0xdd: STOP 

}

function sweep(address,uint256)() public {
    Begin block 0xde
    prev=[], succ=[0xe6, 0xea]
    =================================
    0xdf: vdf = CALLVALUE 
    0xe1: ve1 = ISZERO vdf
    0xe2: ve2(0xea) = CONST 
    0xe5: JUMPI ve2(0xea), ve1

    Begin block 0xe6
    prev=[0xde], succ=[]
    =================================
    0xe6: ve6(0x0) = CONST 
    0xe9: REVERT ve6(0x0), ve6(0x0)

    Begin block 0xea
    prev=[0xde], succ=[0x19b]
    =================================
    0xec: vec(0x10f) = CONST 
    0xef: vef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104: v104(0x4) = CONST 
    0x106: v106 = CALLDATALOAD v104(0x4)
    0x107: v107 = AND v106, vef(0xffffffffffffffffffffffffffffffffffffffff)
    0x108: v108(0x24) = CONST 
    0x10a: v10a = CALLDATALOAD v108(0x24)
    0x10b: v10b(0x19b) = CONST 
    0x10e: JUMP v10b(0x19b)

    Begin block 0x19b
    prev=[0xea], succ=[0x20c, 0x210]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: v19f = SLOAD v19c(0x0)
    0x1a0: v1a0(0x40) = CONST 
    0x1a3: v1a3 = MLOAD v1a0(0x40)
    0x1a4: v1a4(0x3c18d31800000000000000000000000000000000000000000000000000000000) = CONST 
    0x1c6: MSTORE v1a3, v1a4(0x3c18d31800000000000000000000000000000000000000000000000000000000)
    0x1c7: v1c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1de: v1de = AND v1c7(0xffffffffffffffffffffffffffffffffffffffff), v107
    0x1df: v1df(0x4) = CONST 
    0x1e2: v1e2 = ADD v1a3, v1df(0x4)
    0x1e3: MSTORE v1e2, v1de
    0x1e5: v1e5 = MLOAD v1a0(0x40)
    0x1e9: v1e9 = AND v19f, v1c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1eb: v1eb(0x3c18d318) = CONST 
    0x1f1: v1f1(0x24) = CONST 
    0x1f5: v1f5 = ADD v1a3, v1f1(0x24)
    0x1f7: v1f7(0x20) = CONST 
    0x1fe: v1fe = SUB v1a3, v1e5
    0x1ff: v1ff = ADD v1fe, v1f1(0x24)
    0x204: v204 = EXTCODESIZE v1e9
    0x205: v205 = ISZERO v204
    0x207: v207 = ISZERO v205
    0x208: v208(0x210) = CONST 
    0x20b: JUMPI v208(0x210), v207

    Begin block 0x20c
    prev=[0x19b], succ=[]
    =================================
    0x20c: v20c(0x0) = CONST 
    0x20f: REVERT v20c(0x0), v20c(0x0)

    Begin block 0x210
    prev=[0x19b], succ=[0x21b, 0x224]
    =================================
    0x212: v212 = GAS 
    0x213: v213 = CALL v212, v1e9, v19c(0x0), v1e5, v1ff, v1e5, v1f7(0x20)
    0x214: v214 = ISZERO v213
    0x216: v216 = ISZERO v214
    0x217: v217(0x224) = CONST 
    0x21a: JUMPI v217(0x224), v216

    Begin block 0x21b
    prev=[0x210], succ=[]
    =================================
    0x21b: v21b = RETURNDATASIZE 
    0x21c: v21c(0x0) = CONST 
    0x21f: RETURNDATACOPY v21c(0x0), v21c(0x0), v21b
    0x220: v220 = RETURNDATASIZE 
    0x221: v221(0x0) = CONST 
    0x223: REVERT v221(0x0), v220

    Begin block 0x224
    prev=[0x210], succ=[0x236, 0x23a]
    =================================
    0x229: v229(0x40) = CONST 
    0x22b: v22b = MLOAD v229(0x40)
    0x22c: v22c = RETURNDATASIZE 
    0x22d: v22d(0x20) = CONST 
    0x230: v230 = LT v22c, v22d(0x20)
    0x231: v231 = ISZERO v230
    0x232: v232(0x23a) = CONST 
    0x235: JUMPI v232(0x23a), v231

    Begin block 0x236
    prev=[0x224], succ=[]
    =================================
    0x236: v236(0x0) = CONST 
    0x239: REVERT v236(0x0), v236(0x0)

    Begin block 0x23a
    prev=[0x224], succ=[0x10f]
    =================================
    0x23c: v23c = MLOAD v22b
    0x23d: v23d(0x40) = CONST 
    0x23f: v23f = MLOAD v23d(0x40)
    0x240: v240(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x257: v257 = AND v23c, v240(0xffffffffffffffffffffffffffffffffffffffff)
    0x259: v259(0x0) = CONST 
    0x25c: v25c = CALLDATASIZE 
    0x264: CALLDATACOPY v23f, v259(0x0), v25c
    0x266: v266 = ADD v23f, v25c
    0x26e: v26e(0x0) = CONST 
    0x270: v270(0x40) = CONST 
    0x272: v272 = MLOAD v270(0x40)
    0x275: v275 = SUB v266, v272
    0x278: v278 = GAS 
    0x279: v279 = DELEGATECALL v278, v257, v272, v275, v272, v26e(0x0)
    0x281: JUMP vec(0x10f)

    Begin block 0x10f
    prev=[0x23a], succ=[]
    =================================
    0x110: v110(0x40) = CONST 
    0x113: v113 = MLOAD v110(0x40)
    0x115: v115 = ISZERO v279
    0x116: v116 = ISZERO v115
    0x118: MSTORE v113, v116
    0x119: v119 = MLOAD v110(0x40)
    0x11d: v11d = SUB v113, v119
    0x11e: v11e(0x20) = CONST 
    0x120: v120 = ADD v11e(0x20), v11d
    0x122: RETURN v119, v120

}

