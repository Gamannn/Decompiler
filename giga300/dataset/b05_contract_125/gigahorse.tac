// ---- Gigahorse recovered facts ----
// Contract: b05_contract_125
// Public functions (3):
//   fallback()  [0x00000000]
//   sweep(address,uint256)  [0x6ea056a9]
//   tokenFallback(address,uint256,bytes)  [0xc0ee0b8a]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2592]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x792: v792(0x2592) = CONST 
    0x7b2: JUMPI v792(0x2592), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2f92]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6ea056a9) = CONST 
    0x3c: v3c = EQ v37(0x6ea056a9), v35
    0x1192: v1192(0x2f92) = CONST 
    0x11b2: JUMPI v1192(0x2f92), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x2592, 0x3992]
    =================================
    0x42: v42(0xc0ee0b8a) = CONST 
    0x47: v47 = EQ v42(0xc0ee0b8a), v35
    0x1b92: v1b92(0x3992) = CONST 
    0x1bb2: JUMPI v1b92(0x3992), v47

    Begin block 0x2592
    prev=[0x0, 0x41], succ=[]
    =================================
    0x25b2: v25b2(0x4c) = CONST 
    0x25d2: CALLPRIVATE v25b2(0x4c)

    Begin block 0x3992
    prev=[0x41], succ=[]
    =================================
    0x39b2: v39b2(0x1c3) = CONST 
    0x39d2: CALLPRIVATE v39b2(0x1c3)

    Begin block 0x2f92
    prev=[0xd], succ=[]
    =================================
    0x2fb2: v2fb2(0x15e) = CONST 
    0x2fd2: CALLPRIVATE v2fb2(0x15e)

}

function sweep(address,uint256)() public {
    Begin block 0x15e
    prev=[], succ=[0x166, 0x16a]
    =================================
    0x15f: v15f = CALLVALUE 
    0x161: v161 = ISZERO v15f
    0x162: v162(0x16a) = CONST 
    0x165: JUMPI v162(0x16a), v161

    Begin block 0x166
    prev=[0x15e], succ=[]
    =================================
    0x166: v166(0x0) = CONST 
    0x169: REVERT v166(0x0), v166(0x0)

    Begin block 0x16a
    prev=[0x15e], succ=[0x256]
    =================================
    0x16c: v16c(0x1a9) = CONST 
    0x16f: v16f(0x4) = CONST 
    0x172: v172 = CALLDATASIZE 
    0x173: v173 = SUB v172, v16f(0x4)
    0x175: v175 = ADD v16f(0x4), v173
    0x179: v179 = CALLDATALOAD v16f(0x4)
    0x17a: v17a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f: v18f = AND v17a(0xffffffffffffffffffffffffffffffffffffffff), v179
    0x191: v191(0x20) = CONST 
    0x193: v193(0x24) = ADD v191(0x20), v16f(0x4)
    0x199: v199 = CALLDATALOAD v193(0x24)
    0x19b: v19b(0x20) = CONST 
    0x19d: v19d(0x44) = ADD v19b(0x20), v193(0x24)
    0x1a5: v1a5(0x256) = CONST 
    0x1a8: JUMP v1a5(0x256)

    Begin block 0x256
    prev=[0x16a], succ=[0x30f, 0x313]
    =================================
    0x257: v257(0x0) = CONST 
    0x25c: v25c = SLOAD v257(0x0)
    0x25e: v25e(0x100) = CONST 
    0x261: v261(0x1) = EXP v25e(0x100), v257(0x0)
    0x263: v263 = DIV v25c, v261(0x1)
    0x264: v264(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x279: v279 = AND v264(0xffffffffffffffffffffffffffffffffffffffff), v263
    0x27a: v27a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28f: v28f = AND v27a(0xffffffffffffffffffffffffffffffffffffffff), v279
    0x290: v290(0x3c18d318) = CONST 
    0x296: v296(0x40) = CONST 
    0x298: v298 = MLOAD v296(0x40)
    0x29a: v29a(0xffffffff) = CONST 
    0x29f: v29f(0x3c18d318) = AND v29a(0xffffffff), v290(0x3c18d318)
    0x2a0: v2a0(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2be: v2be(0x3c18d31800000000000000000000000000000000000000000000000000000000) = MUL v2a0(0x100000000000000000000000000000000000000000000000000000000), v29f(0x3c18d318)
    0x2c0: MSTORE v298, v2be(0x3c18d31800000000000000000000000000000000000000000000000000000000)
    0x2c1: v2c1(0x4) = CONST 
    0x2c3: v2c3 = ADD v2c1(0x4), v298
    0x2c6: v2c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2db: v2db = AND v2c6(0xffffffffffffffffffffffffffffffffffffffff), v18f
    0x2dc: v2dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f1: v2f1 = AND v2dc(0xffffffffffffffffffffffffffffffffffffffff), v2db
    0x2f3: MSTORE v2c3, v2f1
    0x2f4: v2f4(0x20) = CONST 
    0x2f6: v2f6 = ADD v2f4(0x20), v2c3
    0x2fa: v2fa(0x20) = CONST 
    0x2fc: v2fc(0x40) = CONST 
    0x2fe: v2fe = MLOAD v2fc(0x40)
    0x301: v301 = SUB v2f6, v2fe
    0x303: v303(0x0) = CONST 
    0x307: v307 = EXTCODESIZE v28f
    0x308: v308 = ISZERO v307
    0x30a: v30a = ISZERO v308
    0x30b: v30b(0x313) = CONST 
    0x30e: JUMPI v30b(0x313), v30a

    Begin block 0x30f
    prev=[0x256], succ=[]
    =================================
    0x30f: v30f(0x0) = CONST 
    0x312: REVERT v30f(0x0), v30f(0x0)

    Begin block 0x313
    prev=[0x256], succ=[0x31e, 0x327]
    =================================
    0x315: v315 = GAS 
    0x316: v316 = CALL v315, v28f, v303(0x0), v2fe, v301, v2fe, v2fa(0x20)
    0x317: v317 = ISZERO v316
    0x319: v319 = ISZERO v317
    0x31a: v31a(0x327) = CONST 
    0x31d: JUMPI v31a(0x327), v319

    Begin block 0x31e
    prev=[0x313], succ=[]
    =================================
    0x31e: v31e = RETURNDATASIZE 
    0x31f: v31f(0x0) = CONST 
    0x322: RETURNDATACOPY v31f(0x0), v31f(0x0), v31e
    0x323: v323 = RETURNDATASIZE 
    0x324: v324(0x0) = CONST 
    0x326: REVERT v324(0x0), v323

    Begin block 0x327
    prev=[0x313], succ=[0x339, 0x33d]
    =================================
    0x32c: v32c(0x40) = CONST 
    0x32e: v32e = MLOAD v32c(0x40)
    0x32f: v32f = RETURNDATASIZE 
    0x330: v330(0x20) = CONST 
    0x333: v333 = LT v32f, v330(0x20)
    0x334: v334 = ISZERO v333
    0x335: v335(0x33d) = CONST 
    0x338: JUMPI v335(0x33d), v334

    Begin block 0x339
    prev=[0x327], succ=[]
    =================================
    0x339: v339(0x0) = CONST 
    0x33c: REVERT v339(0x0), v339(0x0)

    Begin block 0x33d
    prev=[0x327], succ=[0x1a9]
    =================================
    0x33f: v33f = ADD v32e, v32f
    0x343: v343 = MLOAD v32e
    0x345: v345(0x20) = CONST 
    0x347: v347 = ADD v345(0x20), v32e
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x364: v364 = AND v34f(0xffffffffffffffffffffffffffffffffffffffff), v343
    0x365: v365(0x0) = CONST 
    0x367: v367 = CALLDATASIZE 
    0x368: v368(0x40) = CONST 
    0x36a: v36a = MLOAD v368(0x40)
    0x371: CALLDATACOPY v36a, v365(0x0), v367
    0x373: v373 = ADD v36a, v367
    0x37b: v37b(0x0) = CONST 
    0x37d: v37d(0x40) = CONST 
    0x37f: v37f = MLOAD v37d(0x40)
    0x382: v382 = SUB v373, v37f
    0x385: v385 = GAS 
    0x386: v386 = DELEGATECALL v385, v364, v37f, v382, v37f, v37b(0x0)
    0x390: JUMP v16c(0x1a9)

    Begin block 0x1a9
    prev=[0x33d], succ=[]
    =================================
    0x1aa: v1aa(0x40) = CONST 
    0x1ac: v1ac = MLOAD v1aa(0x40)
    0x1af: v1af = ISZERO v386
    0x1b0: v1b0 = ISZERO v1af
    0x1b1: v1b1 = ISZERO v1b0
    0x1b2: v1b2 = ISZERO v1b1
    0x1b4: MSTORE v1ac, v1b2
    0x1b5: v1b5(0x20) = CONST 
    0x1b7: v1b7 = ADD v1b5(0x20), v1ac
    0x1bb: v1bb(0x40) = CONST 
    0x1bd: v1bd = MLOAD v1bb(0x40)
    0x1c0: v1c0 = SUB v1b7, v1bd
    0x1c2: RETURN v1bd, v1c0

}

function tokenFallback(address,uint256,bytes)() public {
    Begin block 0x1c3
    prev=[], succ=[0x1cb, 0x1cf]
    =================================
    0x1c4: v1c4 = CALLVALUE 
    0x1c6: v1c6 = ISZERO v1c4
    0x1c7: v1c7(0x1cf) = CONST 
    0x1ca: JUMPI v1c7(0x1cf), v1c6

    Begin block 0x1cb
    prev=[0x1c3], succ=[]
    =================================
    0x1cb: v1cb(0x0) = CONST 
    0x1ce: REVERT v1cb(0x0), v1cb(0x0)

    Begin block 0x1cf
    prev=[0x1c3], succ=[0x254]
    =================================
    0x1d1: v1d1(0x254) = CONST 
    0x1d4: v1d4(0x4) = CONST 
    0x1d7: v1d7 = CALLDATASIZE 
    0x1d8: v1d8 = SUB v1d7, v1d4(0x4)
    0x1da: v1da = ADD v1d4(0x4), v1d8
    0x1de: v1de = CALLDATALOAD v1d4(0x4)
    0x1df: v1df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f4: v1f4 = AND v1df(0xffffffffffffffffffffffffffffffffffffffff), v1de
    0x1f6: v1f6(0x20) = CONST 
    0x1f8: v1f8(0x24) = ADD v1f6(0x20), v1d4(0x4)
    0x1fe: v1fe = CALLDATALOAD v1f8(0x24)
    0x200: v200(0x20) = CONST 
    0x202: v202(0x44) = ADD v200(0x20), v1f8(0x24)
    0x208: v208 = CALLDATALOAD v202(0x44)
    0x20a: v20a(0x20) = CONST 
    0x20c: v20c(0x64) = ADD v20a(0x20), v202(0x44)
    0x20f: v20f = ADD v1d4(0x4), v208
    0x211: v211 = CALLDATALOAD v20f
    0x213: v213(0x20) = CONST 
    0x215: v215 = ADD v213(0x20), v20f
    0x219: v219(0x1f) = CONST 
    0x21b: v21b = ADD v219(0x1f), v211
    0x21c: v21c(0x20) = CONST 
    0x220: v220 = DIV v21b, v21c(0x20)
    0x221: v221 = MUL v220, v21c(0x20)
    0x222: v222(0x20) = CONST 
    0x224: v224 = ADD v222(0x20), v221
    0x225: v225(0x40) = CONST 
    0x227: v227 = MLOAD v225(0x40)
    0x22a: v22a = ADD v227, v224
    0x22b: v22b(0x40) = CONST 
    0x22d: MSTORE v22b(0x40), v22a
    0x235: MSTORE v227, v211
    0x236: v236(0x20) = CONST 
    0x238: v238 = ADD v236(0x20), v227
    0x23e: CALLDATACOPY v238, v215, v211
    0x240: v240 = ADD v238, v211
    0x250: v250(0x391) = CONST 
    0x253: CALLPRIVATE v250(0x391), v227, v1fe, v1f4, v1d1(0x254)

    Begin block 0x254
    prev=[0x1cf], succ=[]
    =================================
    0x255: STOP 

}

function 0x391(v391arg0, v391arg1, v391arg2, v391arg3) private {
    Begin block 0x391
    prev=[], succ=[]
    =================================
    0x395: RETURNPRIVATE v391arg3

}

function fallback()() public {
    Begin block 0x4c
    prev=[], succ=[0x140, 0x144]
    =================================
    0x4d: v4d(0x0) = CONST 
    0x51: v51 = SLOAD v4d(0x0)
    0x53: v53(0x100) = CONST 
    0x56: v56(0x1) = EXP v53(0x100), v4d(0x0)
    0x58: v58 = DIV v51, v56(0x1)
    0x59: v59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e: v6e = AND v59(0xffffffffffffffffffffffffffffffffffffffff), v58
    0x6f: v6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84: v84 = AND v6f(0xffffffffffffffffffffffffffffffffffffffff), v6e
    0x85: v85(0x3128012a) = CONST 
    0x8a: v8a = CALLER 
    0x8b: v8b = ADDRESS 
    0x8c: v8c = CALLVALUE 
    0x8d: v8d(0x40) = CONST 
    0x8f: v8f = MLOAD v8d(0x40)
    0x91: v91(0xffffffff) = CONST 
    0x96: v96(0x3128012a) = AND v91(0xffffffff), v85(0x3128012a)
    0x97: v97(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xb5: vb5(0x3128012a00000000000000000000000000000000000000000000000000000000) = MUL v97(0x100000000000000000000000000000000000000000000000000000000), v96(0x3128012a)
    0xb7: MSTORE v8f, vb5(0x3128012a00000000000000000000000000000000000000000000000000000000)
    0xb8: vb8(0x4) = CONST 
    0xba: vba = ADD vb8(0x4), v8f
    0xbd: vbd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2: vd2 = AND vbd(0xffffffffffffffffffffffffffffffffffffffff), v8a
    0xd3: vd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8: ve8 = AND vd3(0xffffffffffffffffffffffffffffffffffffffff), vd2
    0xea: MSTORE vba, ve8
    0xeb: veb(0x20) = CONST 
    0xed: ved = ADD veb(0x20), vba
    0xef: vef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104: v104 = AND vef(0xffffffffffffffffffffffffffffffffffffffff), v8b
    0x105: v105(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a: v11a = AND v105(0xffffffffffffffffffffffffffffffffffffffff), v104
    0x11c: MSTORE ved, v11a
    0x11d: v11d(0x20) = CONST 
    0x11f: v11f = ADD v11d(0x20), ved
    0x122: MSTORE v11f, v8c
    0x123: v123(0x20) = CONST 
    0x125: v125 = ADD v123(0x20), v11f
    0x12b: v12b(0x0) = CONST 
    0x12d: v12d(0x40) = CONST 
    0x12f: v12f = MLOAD v12d(0x40)
    0x132: v132 = SUB v125, v12f
    0x134: v134(0x0) = CONST 
    0x138: v138 = EXTCODESIZE v84
    0x139: v139 = ISZERO v138
    0x13b: v13b = ISZERO v139
    0x13c: v13c(0x144) = CONST 
    0x13f: JUMPI v13c(0x144), v13b

    Begin block 0x140
    prev=[0x4c], succ=[]
    =================================
    0x140: v140(0x0) = CONST 
    0x143: REVERT v140(0x0), v140(0x0)

    Begin block 0x144
    prev=[0x4c], succ=[0x14f, 0x158]
    =================================
    0x146: v146 = GAS 
    0x147: v147 = CALL v146, v84, v134(0x0), v12f, v132, v12f, v12b(0x0)
    0x148: v148 = ISZERO v147
    0x14a: v14a = ISZERO v148
    0x14b: v14b(0x158) = CONST 
    0x14e: JUMPI v14b(0x158), v14a

    Begin block 0x14f
    prev=[0x144], succ=[]
    =================================
    0x14f: v14f = RETURNDATASIZE 
    0x150: v150(0x0) = CONST 
    0x153: RETURNDATACOPY v150(0x0), v150(0x0), v14f
    0x154: v154 = RETURNDATASIZE 
    0x155: v155(0x0) = CONST 
    0x157: REVERT v155(0x0), v154

    Begin block 0x158
    prev=[0x144], succ=[]
    =================================
    0x15d: STOP 

}

