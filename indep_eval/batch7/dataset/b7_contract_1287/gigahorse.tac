// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1287
// Public functions (3):
//   flush()  [0x6b9f96ea]
//   flushTokens(address)  [0x3ef13367]
//   parentAddress()  [0x821de3]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x3a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x3a) = CONST 
    0xa: JUMPI v7(0x3a), v6

    Begin block 0xb
    prev=[0x0], succ=[0x24, 0x16280]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x821de3) = CONST 
    0x1f: v1f = EQ v19, v1a(0x821de3)
    0x14480: v14480(0x16280) = CONST 
    0x144a0: JUMPI v14480(0x16280), v1f

    Begin block 0x24
    prev=[0xb], succ=[0x2f, 0x16c80]
    =================================
    0x25: v25(0x3ef13367) = CONST 
    0x2a: v2a = EQ v25(0x3ef13367), v19
    0x14e80: v14e80(0x16c80) = CONST 
    0x14ea0: JUMPI v14e80(0x16c80), v2a

    Begin block 0x2f
    prev=[0x24], succ=[0x3a, 0x17680]
    =================================
    0x30: v30(0x6b9f96ea) = CONST 
    0x35: v35 = EQ v30(0x6b9f96ea), v19
    0x15880: v15880(0x17680) = CONST 
    0x158a0: JUMPI v15880(0x17680), v35

    Begin block 0x3a
    prev=[0x0, 0x2f], succ=[0x3b]
    =================================
    0x692: v692(0x3b) = CONST 
    0x6b2: JUMP v692(0x3b)

    Begin block 0x3b
    prev=[0x3a], succ=[0x7b, 0x7f]
    =================================
    0x3c: v3c(0x0) = CONST 
    0x3f: v3f = SLOAD v3c(0x0)
    0x40: v40(0x1) = CONST 
    0x42: v42(0xa0) = CONST 
    0x44: v44(0x2) = CONST 
    0x46: v46(0x10000000000000000000000000000000000000000) = EXP v44(0x2), v42(0xa0)
    0x47: v47(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46(0x10000000000000000000000000000000000000000), v40(0x1)
    0x48: v48 = AND v47(0xffffffffffffffffffffffffffffffffffffffff), v3f
    0x4a: v4a = CALLVALUE 
    0x4c: v4c = CALLDATASIZE 
    0x4d: v4d(0x40) = CONST 
    0x4f: v4f = MLOAD v4d(0x40)
    0x56: CALLDATACOPY v4f, v3c(0x0), v4c
    0x58: v58 = ADD v4f, v4c
    0x60: v60(0x0) = CONST 
    0x62: v62(0x40) = CONST 
    0x64: v64 = MLOAD v62(0x40)
    0x67: v67 = SUB v58, v64
    0x6b: v6b(0x8796) = CONST 
    0x6e: v6e = GAS 
    0x6f: v6f = SUB v6e, v6b(0x8796)
    0x70: v70 = CALL v6f, v48, v4a, v64, v67, v64, v60(0x0)
    0x75: v75 = ISZERO v70
    0x76: v76 = ISZERO v75
    0x77: v77(0x7f) = CONST 
    0x7a: JUMPI v77(0x7f), v76

    Begin block 0x7b
    prev=[0x3b], succ=[]
    =================================
    0x7b: v7b(0x0) = CONST 
    0x7e: REVERT v7b(0x0), v7b(0x0)

    Begin block 0x7f
    prev=[0x3b], succ=[0xa1c0]
    =================================
    0x80: v80(0x69b31548dea9b3b707b4dff357d326e3e9348b24e7a6080a218a6edeeec48f9b) = CONST 
    0xa1: va1 = CALLER 
    0xa2: va2 = CALLVALUE 
    0xa3: va3(0x0) = CONST 
    0xa5: va5 = CALLDATASIZE 
    0xa6: va6(0x40) = CONST 
    0xa8: va8 = MLOAD va6(0x40)
    0xa9: va9(0x1) = CONST 
    0xab: vab(0xa0) = CONST 
    0xad: vad(0x2) = CONST 
    0xaf: vaf(0x10000000000000000000000000000000000000000) = EXP vad(0x2), vab(0xa0)
    0xb0: vb0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf(0x10000000000000000000000000000000000000000), va9(0x1)
    0xb2: vb2 = AND va1, vb0(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4: MSTORE va8, vb2
    0xb5: vb5(0x20) = CONST 
    0xb8: vb8 = ADD va8, vb5(0x20)
    0xbb: MSTORE vb8, va2
    0xbc: vbc(0x60) = CONST 
    0xbe: vbe(0x40) = CONST 
    0xc1: vc1 = ADD va8, vbe(0x40)
    0xc4: MSTORE vc1, vbc(0x60)
    0xc7: vc7 = ADD va8, vbc(0x60)
    0xca: MSTORE vc7, va5
    0xcb: vcb(0x80) = CONST 
    0xce: vce = ADD va8, vcb(0x80)
    0xd4: CALLDATACOPY vce, va3(0x0), va5
    0xd6: vd6 = ADD vce, va5
    0xe1: ve1(0x40) = CONST 
    0xe3: ve3 = MLOAD ve1(0x40)
    0xe6: ve6 = SUB vd6, ve3
    0xe8: LOG1 ve3, ve6, v80(0x69b31548dea9b3b707b4dff357d326e3e9348b24e7a6080a218a6edeeec48f9b)
    0x1092: v1092(0xa1c0) = CONST 
    0x10b2: JUMP v1092(0xa1c0)

    Begin block 0xa1c0
    prev=[0x7f], succ=[]
    =================================
    0xa1c1: STOP 

    Begin block 0x17680
    prev=[0x2f], succ=[]
    =================================
    0x176a0: v176a0(0x13b) = CONST 
    0x176c0: CALLPRIVATE v176a0(0x13b)

    Begin block 0x16c80
    prev=[0x24], succ=[]
    =================================
    0x16ca0: v16ca0(0x11a) = CONST 
    0x16cc0: CALLPRIVATE v16ca0(0x11a)

    Begin block 0x16280
    prev=[0xb], succ=[]
    =================================
    0x162a0: v162a0(0xeb) = CONST 
    0x162c0: CALLPRIVATE v162a0(0xeb)

}

function flushTokens(address)() public {
    Begin block 0x11a
    prev=[], succ=[0x121, 0x125]
    =================================
    0x11b: v11b = CALLVALUE 
    0x11c: v11c = ISZERO v11b
    0x11d: v11d(0x125) = CONST 
    0x120: JUMPI v11d(0x125), v11c

    Begin block 0x121
    prev=[0x11a], succ=[]
    =================================
    0x121: v121(0x0) = CONST 
    0x124: REVERT v121(0x0), v121(0x0)

    Begin block 0x125
    prev=[0x11a], succ=[0x5d84]
    =================================
    0x126: v126(0x5d84) = CONST 
    0x129: v129(0x1) = CONST 
    0x12b: v12b(0xa0) = CONST 
    0x12d: v12d(0x2) = CONST 
    0x12f: v12f(0x10000000000000000000000000000000000000000) = EXP v12d(0x2), v12b(0xa0)
    0x130: v130(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f(0x10000000000000000000000000000000000000000), v129(0x1)
    0x131: v131(0x4) = CONST 
    0x133: v133 = CALLDATALOAD v131(0x4)
    0x134: v134 = AND v133, v130(0xffffffffffffffffffffffffffffffffffffffff)
    0x135: v135(0x15f) = CONST 
    0x138: CALLPRIVATE v135(0x15f), v134, v126(0x5d84)

    Begin block 0x5d84
    prev=[0x125], succ=[]
    =================================
    0x5d85: STOP 

}

function flush()() public {
    Begin block 0x13b
    prev=[], succ=[0x142, 0x146]
    =================================
    0x13c: v13c = CALLVALUE 
    0x13d: v13d = ISZERO v13c
    0x13e: v13e(0x146) = CONST 
    0x141: JUMPI v13e(0x146), v13d

    Begin block 0x142
    prev=[0x13b], succ=[]
    =================================
    0x142: v142(0x0) = CONST 
    0x145: REVERT v142(0x0), v142(0x0)

    Begin block 0x146
    prev=[0x13b], succ=[0x5da5]
    =================================
    0x147: v147(0x5da5) = CONST 
    0x14a: v14a(0x2dc) = CONST 
    0x14d: CALLPRIVATE v14a(0x2dc), v147(0x5da5)

    Begin block 0x5da5
    prev=[0x146], succ=[]
    =================================
    0x5da6: STOP 

}

function 0x15f(v15farg0, v15farg1) private {
    Begin block 0x15f
    prev=[], succ=[0x17b, 0x17f]
    =================================
    0x160: v160(0x0) = CONST 
    0x163: v163 = SLOAD v160(0x0)
    0x168: v168 = CALLER 
    0x169: v169(0x1) = CONST 
    0x16b: v16b(0xa0) = CONST 
    0x16d: v16d(0x2) = CONST 
    0x16f: v16f(0x10000000000000000000000000000000000000000) = EXP v16d(0x2), v16b(0xa0)
    0x170: v170(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f(0x10000000000000000000000000000000000000000), v169(0x1)
    0x173: v173 = AND v170(0xffffffffffffffffffffffffffffffffffffffff), v168
    0x175: v175 = AND v163, v170(0xffffffffffffffffffffffffffffffffffffffff)
    0x176: v176 = EQ v175, v173
    0x177: v177(0x17f) = CONST 
    0x17a: JUMPI v177(0x17f), v176

    Begin block 0x17b
    prev=[0x15f], succ=[]
    =================================
    0x17b: v17b(0x0) = CONST 
    0x17e: REVERT v17b(0x0), v17b(0x0)

    Begin block 0x17f
    prev=[0x15f], succ=[0x1d8, 0x1dc]
    =================================
    0x183: v183 = ADDRESS 
    0x187: v187(0x1) = CONST 
    0x189: v189(0xa0) = CONST 
    0x18b: v18b(0x2) = CONST 
    0x18d: v18d(0x10000000000000000000000000000000000000000) = EXP v18b(0x2), v189(0xa0)
    0x18e: v18e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18d(0x10000000000000000000000000000000000000000), v187(0x1)
    0x18f: v18f = AND v18e(0xffffffffffffffffffffffffffffffffffffffff), v15farg0
    0x190: v190(0x70a08231) = CONST 
    0x196: v196(0x0) = CONST 
    0x198: v198(0x40) = CONST 
    0x19a: v19a = MLOAD v198(0x40)
    0x19b: v19b(0x20) = CONST 
    0x19d: v19d = ADD v19b(0x20), v19a
    0x19e: MSTORE v19d, v196(0x0)
    0x19f: v19f(0x40) = CONST 
    0x1a1: v1a1 = MLOAD v19f(0x40)
    0x1a2: v1a2(0xe0) = CONST 
    0x1a4: v1a4(0x2) = CONST 
    0x1a6: v1a6(0x100000000000000000000000000000000000000000000000000000000) = EXP v1a4(0x2), v1a2(0xe0)
    0x1a7: v1a7(0xffffffff) = CONST 
    0x1ad: v1ad(0x70a08231) = AND v190(0x70a08231), v1a7(0xffffffff)
    0x1ae: v1ae(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1ad(0x70a08231), v1a6(0x100000000000000000000000000000000000000000000000000000000)
    0x1b0: MSTORE v1a1, v1ae(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1b1: v1b1(0x1) = CONST 
    0x1b3: v1b3(0xa0) = CONST 
    0x1b5: v1b5(0x2) = CONST 
    0x1b7: v1b7(0x10000000000000000000000000000000000000000) = EXP v1b5(0x2), v1b3(0xa0)
    0x1b8: v1b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b7(0x10000000000000000000000000000000000000000), v1b1(0x1)
    0x1bb: v1bb = AND v183, v1b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bc: v1bc(0x4) = CONST 
    0x1bf: v1bf = ADD v1a1, v1bc(0x4)
    0x1c0: MSTORE v1bf, v1bb
    0x1c1: v1c1(0x24) = CONST 
    0x1c3: v1c3 = ADD v1c1(0x24), v1a1
    0x1c4: v1c4(0x20) = CONST 
    0x1c6: v1c6(0x40) = CONST 
    0x1c8: v1c8 = MLOAD v1c6(0x40)
    0x1cb: v1cb = SUB v1c3, v1c8
    0x1cd: v1cd(0x0) = CONST 
    0x1d1: v1d1 = EXTCODESIZE v18f
    0x1d2: v1d2 = ISZERO v1d1
    0x1d3: v1d3 = ISZERO v1d2
    0x1d4: v1d4(0x1dc) = CONST 
    0x1d7: JUMPI v1d4(0x1dc), v1d3

    Begin block 0x1d8
    prev=[0x17f], succ=[]
    =================================
    0x1d8: v1d8(0x0) = CONST 
    0x1db: REVERT v1d8(0x0), v1d8(0x0)

    Begin block 0x1dc
    prev=[0x17f], succ=[0x1e9, 0x1ed]
    =================================
    0x1dd: v1dd(0x2c6) = CONST 
    0x1e0: v1e0 = GAS 
    0x1e1: v1e1 = SUB v1e0, v1dd(0x2c6)
    0x1e2: v1e2 = CALL v1e1, v18f, v1cd(0x0), v1c8, v1cb, v1c8, v1c4(0x20)
    0x1e3: v1e3 = ISZERO v1e2
    0x1e4: v1e4 = ISZERO v1e3
    0x1e5: v1e5(0x1ed) = CONST 
    0x1e8: JUMPI v1e5(0x1ed), v1e4

    Begin block 0x1e9
    prev=[0x1dc], succ=[]
    =================================
    0x1e9: v1e9(0x0) = CONST 
    0x1ec: REVERT v1e9(0x0), v1e9(0x0)

    Begin block 0x1ed
    prev=[0x1dc], succ=[0x200, 0x204]
    =================================
    0x1f1: v1f1(0x40) = CONST 
    0x1f3: v1f3 = MLOAD v1f1(0x40)
    0x1f5: v1f5 = MLOAD v1f3
    0x1fa: v1fa = ISZERO v1f5
    0x1fb: v1fb = ISZERO v1fa
    0x1fc: v1fc(0x204) = CONST 
    0x1ff: JUMPI v1fc(0x204), v1fb

    Begin block 0x200
    prev=[0x1ed], succ=[0x5dc6]
    =================================
    0x200: v200(0x5dc6) = CONST 
    0x203: JUMP v200(0x5dc6)

    Begin block 0x5dc6
    prev=[0x200], succ=[0xa206]
    =================================
    0x7f83: v7f83(0xa206) = CONST 
    0x7fa3: JUMP v7f83(0xa206)

    Begin block 0xa206
    prev=[0x5dc6], succ=[]
    =================================
    0xa20b: RETURNPRIVATE v15farg1

    Begin block 0x204
    prev=[0x1ed], succ=[0x266, 0x26a]
    =================================
    0x205: v205(0x0) = CONST 
    0x208: v208 = SLOAD v205(0x0)
    0x209: v209(0x1) = CONST 
    0x20b: v20b(0xa0) = CONST 
    0x20d: v20d(0x2) = CONST 
    0x20f: v20f(0x10000000000000000000000000000000000000000) = EXP v20d(0x2), v20b(0xa0)
    0x210: v210(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20f(0x10000000000000000000000000000000000000000), v209(0x1)
    0x213: v213 = AND v15farg0, v210(0xffffffffffffffffffffffffffffffffffffffff)
    0x215: v215(0xa9059cbb) = CONST 
    0x21d: v21d = AND v210(0xffffffffffffffffffffffffffffffffffffffff), v208
    0x221: v221(0x40) = CONST 
    0x223: v223 = MLOAD v221(0x40)
    0x224: v224(0x20) = CONST 
    0x226: v226 = ADD v224(0x20), v223
    0x227: MSTORE v226, v205(0x0)
    0x228: v228(0x40) = CONST 
    0x22a: v22a = MLOAD v228(0x40)
    0x22b: v22b(0xe0) = CONST 
    0x22d: v22d(0x2) = CONST 
    0x22f: v22f(0x100000000000000000000000000000000000000000000000000000000) = EXP v22d(0x2), v22b(0xe0)
    0x230: v230(0xffffffff) = CONST 
    0x236: v236(0xa9059cbb) = AND v215(0xa9059cbb), v230(0xffffffff)
    0x237: v237(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v236(0xa9059cbb), v22f(0x100000000000000000000000000000000000000000000000000000000)
    0x239: MSTORE v22a, v237(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x23a: v23a(0x1) = CONST 
    0x23c: v23c(0xa0) = CONST 
    0x23e: v23e(0x2) = CONST 
    0x240: v240(0x10000000000000000000000000000000000000000) = EXP v23e(0x2), v23c(0xa0)
    0x241: v241(0xffffffffffffffffffffffffffffffffffffffff) = SUB v240(0x10000000000000000000000000000000000000000), v23a(0x1)
    0x244: v244 = AND v21d, v241(0xffffffffffffffffffffffffffffffffffffffff)
    0x245: v245(0x4) = CONST 
    0x248: v248 = ADD v22a, v245(0x4)
    0x249: MSTORE v248, v244
    0x24a: v24a(0x24) = CONST 
    0x24d: v24d = ADD v22a, v24a(0x24)
    0x24e: MSTORE v24d, v1f5
    0x24f: v24f(0x44) = CONST 
    0x251: v251 = ADD v24f(0x44), v22a
    0x252: v252(0x20) = CONST 
    0x254: v254(0x40) = CONST 
    0x256: v256 = MLOAD v254(0x40)
    0x259: v259 = SUB v251, v256
    0x25b: v25b(0x0) = CONST 
    0x25f: v25f = EXTCODESIZE v213
    0x260: v260 = ISZERO v25f
    0x261: v261 = ISZERO v260
    0x262: v262(0x26a) = CONST 
    0x265: JUMPI v262(0x26a), v261

    Begin block 0x266
    prev=[0x204], succ=[]
    =================================
    0x266: v266(0x0) = CONST 
    0x269: REVERT v266(0x0), v266(0x0)

    Begin block 0x26a
    prev=[0x204], succ=[0x277, 0x27b]
    =================================
    0x26b: v26b(0x2c6) = CONST 
    0x26e: v26e = GAS 
    0x26f: v26f = SUB v26e, v26b(0x2c6)
    0x270: v270 = CALL v26f, v213, v25b(0x0), v256, v259, v256, v252(0x20)
    0x271: v271 = ISZERO v270
    0x272: v272 = ISZERO v271
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x26a], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x26a], succ=[0x28c, 0x290]
    =================================
    0x27f: v27f(0x40) = CONST 
    0x281: v281 = MLOAD v27f(0x40)
    0x283: v283 = MLOAD v281
    0x286: v286 = ISZERO v283
    0x287: v287 = ISZERO v286
    0x288: v288(0x290) = CONST 
    0x28b: JUMPI v288(0x290), v287

    Begin block 0x28c
    prev=[0x27b], succ=[]
    =================================
    0x28c: v28c(0x0) = CONST 
    0x28f: REVERT v28c(0x0), v28c(0x0)

    Begin block 0x290
    prev=[0x27b], succ=[0x7fc3]
    =================================
    0x291: v291(0x9401e4e79c19cbe2bd774cb70a94ba660e6718be1bac1298ab3b07f454a60821) = CONST 
    0x2b4: v2b4(0x40) = CONST 
    0x2b6: v2b6 = MLOAD v2b4(0x40)
    0x2b7: v2b7(0x1) = CONST 
    0x2b9: v2b9(0xa0) = CONST 
    0x2bb: v2bb(0x2) = CONST 
    0x2bd: v2bd(0x10000000000000000000000000000000000000000) = EXP v2bb(0x2), v2b9(0xa0)
    0x2be: v2be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bd(0x10000000000000000000000000000000000000000), v2b7(0x1)
    0x2c1: v2c1 = AND v15farg0, v2be(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c3: MSTORE v2b6, v2c1
    0x2c4: v2c4(0x20) = CONST 
    0x2c7: v2c7 = ADD v2b6, v2c4(0x20)
    0x2c8: MSTORE v2c7, v1f5
    0x2c9: v2c9(0x40) = CONST 
    0x2cd: v2cd = ADD v2c9(0x40), v2b6
    0x2cf: v2cf = MLOAD v2c9(0x40)
    0x2d2: v2d2 = SUB v2cd, v2cf
    0x2d4: LOG1 v2cf, v2d2, v291(0x9401e4e79c19cbe2bd774cb70a94ba660e6718be1bac1298ab3b07f454a60821)
    0x1a92: v1a92(0x7fc3) = CONST 
    0x1ab2: JUMP v1a92(0x7fc3)

    Begin block 0x7fc3
    prev=[0x290], succ=[0xa22b]
    =================================
    0xa180: va180(0xa22b) = CONST 
    0xa1a0: JUMP va180(0xa22b)

    Begin block 0xa22b
    prev=[0x7fc3], succ=[]
    =================================
    0xa230: RETURNPRIVATE v15farg1

}

function 0x2dc(v2dcarg0) private {
    Begin block 0x2dc
    prev=[], succ=[0x30d, 0x311]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2df: v2df = SLOAD v2dd(0x0)
    0x2e0: v2e0(0x1) = CONST 
    0x2e2: v2e2(0xa0) = CONST 
    0x2e4: v2e4(0x2) = CONST 
    0x2e6: v2e6(0x10000000000000000000000000000000000000000) = EXP v2e4(0x2), v2e2(0xa0)
    0x2e7: v2e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e6(0x10000000000000000000000000000000000000000), v2e0(0x1)
    0x2ea: v2ea = AND v2e7(0xffffffffffffffffffffffffffffffffffffffff), v2df
    0x2ec: v2ec = ADDRESS 
    0x2ed: v2ed = AND v2ec, v2e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ee: v2ee = BALANCE v2ed
    0x2ef: v2ef(0x40) = CONST 
    0x2f1: v2f1 = MLOAD v2ef(0x40)
    0x2f2: v2f2(0x0) = CONST 
    0x2f4: v2f4(0x40) = CONST 
    0x2f6: v2f6 = MLOAD v2f4(0x40)
    0x2f9: v2f9 = SUB v2f1, v2f6
    0x2fd: v2fd(0x8796) = CONST 
    0x300: v300 = GAS 
    0x301: v301 = SUB v300, v2fd(0x8796)
    0x302: v302 = CALL v301, v2ea, v2ee, v2f6, v2f9, v2f6, v2f2(0x0)
    0x307: v307 = ISZERO v302
    0x308: v308 = ISZERO v307
    0x309: v309(0x311) = CONST 
    0x30c: JUMPI v309(0x311), v308

    Begin block 0x30d
    prev=[0x2dc], succ=[]
    =================================
    0x30d: v30d(0x0) = CONST 
    0x310: REVERT v30d(0x0), v30d(0x0)

    Begin block 0x311
    prev=[0x2dc], succ=[0x312]
    =================================
    0x2e92: v2e92(0x312) = CONST 
    0x2eb2: JUMP v2e92(0x312)

    Begin block 0x312
    prev=[0x311], succ=[]
    =================================
    0x313: RETURNPRIVATE v2dcarg0

}

function parentAddress()() public {
    Begin block 0xeb
    prev=[], succ=[0xf2, 0xf6]
    =================================
    0xec: vec = CALLVALUE 
    0xed: ved = ISZERO vec
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xeb], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xeb], succ=[0x150]
    =================================
    0xf7: vf7(0xfe) = CONST 
    0xfa: vfa(0x150) = CONST 
    0xfd: JUMP vfa(0x150)

    Begin block 0x150
    prev=[0xf6], succ=[0xfe]
    =================================
    0x151: v151(0x0) = CONST 
    0x153: v153 = SLOAD v151(0x0)
    0x154: v154(0x1) = CONST 
    0x156: v156(0xa0) = CONST 
    0x158: v158(0x2) = CONST 
    0x15a: v15a(0x10000000000000000000000000000000000000000) = EXP v158(0x2), v156(0xa0)
    0x15b: v15b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15a(0x10000000000000000000000000000000000000000), v154(0x1)
    0x15c: v15c = AND v15b(0xffffffffffffffffffffffffffffffffffffffff), v153
    0x15e: JUMP vf7(0xfe)

    Begin block 0xfe
    prev=[0x150], succ=[]
    =================================
    0xff: vff(0x40) = CONST 
    0x101: v101 = MLOAD vff(0x40)
    0x102: v102(0x1) = CONST 
    0x104: v104(0xa0) = CONST 
    0x106: v106(0x2) = CONST 
    0x108: v108(0x10000000000000000000000000000000000000000) = EXP v106(0x2), v104(0xa0)
    0x109: v109(0xffffffffffffffffffffffffffffffffffffffff) = SUB v108(0x10000000000000000000000000000000000000000), v102(0x1)
    0x10c: v10c = AND v15c, v109(0xffffffffffffffffffffffffffffffffffffffff)
    0x10e: MSTORE v101, v10c
    0x10f: v10f(0x20) = CONST 
    0x111: v111 = ADD v10f(0x20), v101
    0x112: v112(0x40) = CONST 
    0x114: v114 = MLOAD v112(0x40)
    0x117: v117 = SUB v111, v114
    0x119: RETURN v114, v117

}

