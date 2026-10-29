// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1135
// Public functions (6):
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   postGood(bytes32,uint256)  [0xea3146]
//   tokenContract()  [0x55a373d6]
//   transferOwnership(address)  [0xf2fde38b]
//   transfertokenContract(address)  [0xe7f0a865]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// Access-guarded functions (1):
//   postGood(bytes32,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x5d46]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2146: v2146(0x5d46) = CONST 
    0x2166: JUMPI v2146(0x5d46), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3f, 0x6746]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xea3146) = CONST 
    0x3a: v3a = EQ v34, v35(0xea3146)
    0x2b46: v2b46(0x6746) = CONST 
    0x2b66: JUMPI v2b46(0x6746), v3a

    Begin block 0x3f
    prev=[0xd], succ=[0x4a, 0x7146]
    =================================
    0x40: v40(0x55a373d6) = CONST 
    0x45: v45 = EQ v40(0x55a373d6), v34
    0x3546: v3546(0x7146) = CONST 
    0x3566: JUMPI v3546(0x7146), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x7b46]
    =================================
    0x4b: v4b(0x8da5cb5b) = CONST 
    0x50: v50 = EQ v4b(0x8da5cb5b), v34
    0x3f46: v3f46(0x7b46) = CONST 
    0x3f66: JUMPI v3f46(0x7b46), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x8546]
    =================================
    0x56: v56(0xe7f0a865) = CONST 
    0x5b: v5b = EQ v56(0xe7f0a865), v34
    0x4946: v4946(0x8546) = CONST 
    0x4966: JUMPI v4946(0x8546), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x5d46, 0x8f46]
    =================================
    0x61: v61(0xf2fde38b) = CONST 
    0x66: v66 = EQ v61(0xf2fde38b), v34
    0x5346: v5346(0x8f46) = CONST 
    0x5366: JUMPI v5346(0x8f46), v66

    Begin block 0x5d46
    prev=[0x0, 0x60], succ=[]
    =================================
    0x5d66: v5d66(0x6b) = CONST 
    0x5d86: CALLPRIVATE v5d66(0x6b)

    Begin block 0x8f46
    prev=[0x60], succ=[]
    =================================
    0x8f66: v8f66(0xf4) = CONST 
    0x8f86: CALLPRIVATE v8f66(0xf4)

    Begin block 0x8546
    prev=[0x55], succ=[]
    =================================
    0x8566: v8566(0xd3) = CONST 
    0x8586: CALLPRIVATE v8566(0xd3)

    Begin block 0x7b46
    prev=[0x4a], succ=[]
    =================================
    0x7b66: v7b66(0xbe) = CONST 
    0x7b86: CALLPRIVATE v7b66(0xbe)

    Begin block 0x7146
    prev=[0x3f], succ=[]
    =================================
    0x7166: v7166(0x8d) = CONST 
    0x7186: CALLPRIVATE v7166(0x8d)

    Begin block 0x6746
    prev=[0xd], succ=[]
    =================================
    0x6766: v6766(0x70) = CONST 
    0x6786: CALLPRIVATE v6766(0x70)

}

function 0x2ef(v2efarg0, v2efarg1) private {
    Begin block 0x2ef
    prev=[], succ=[0x302, 0x306]
    =================================
    0x2f0: v2f0(0x0) = CONST 
    0x2f2: v2f2 = SLOAD v2f0(0x0)
    0x2f3: v2f3(0x1) = CONST 
    0x2f5: v2f5(0xa0) = CONST 
    0x2f7: v2f7(0x2) = CONST 
    0x2f9: v2f9(0x10000000000000000000000000000000000000000) = EXP v2f7(0x2), v2f5(0xa0)
    0x2fa: v2fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f9(0x10000000000000000000000000000000000000000), v2f3(0x1)
    0x2fb: v2fb = AND v2fa(0xffffffffffffffffffffffffffffffffffffffff), v2f2
    0x2fc: v2fc = CALLER 
    0x2fd: v2fd = EQ v2fc, v2fb
    0x2fe: v2fe(0x306) = CONST 
    0x301: JUMPI v2fe(0x306), v2fd

    Begin block 0x302
    prev=[0x2ef], succ=[]
    =================================
    0x302: v302(0x0) = CONST 
    0x305: REVERT v302(0x0), v302(0x0)

    Begin block 0x306
    prev=[0x2ef], succ=[0x316, 0x104d]
    =================================
    0x307: v307(0x1) = CONST 
    0x309: v309(0xa0) = CONST 
    0x30b: v30b(0x2) = CONST 
    0x30d: v30d(0x10000000000000000000000000000000000000000) = EXP v30b(0x2), v309(0xa0)
    0x30e: v30e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30d(0x10000000000000000000000000000000000000000), v307(0x1)
    0x310: v310 = AND v2efarg0, v30e(0xffffffffffffffffffffffffffffffffffffffff)
    0x311: v311 = ISZERO v310
    0x312: v312(0x104d) = CONST 
    0x315: JUMPI v312(0x104d), v311

    Begin block 0x316
    prev=[0x306], succ=[0x1091]
    =================================
    0x316: v316(0x1) = CONST 
    0x319: v319 = SLOAD v316(0x1)
    0x31a: v31a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x32f: v32f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v31a(0xffffffffffffffffffffffffffffffffffffffff)
    0x330: v330 = AND v32f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v319
    0x331: v331(0x1) = CONST 
    0x333: v333(0xa0) = CONST 
    0x335: v335(0x2) = CONST 
    0x337: v337(0x10000000000000000000000000000000000000000) = EXP v335(0x2), v333(0xa0)
    0x338: v338(0xffffffffffffffffffffffffffffffffffffffff) = SUB v337(0x10000000000000000000000000000000000000000), v331(0x1)
    0x33a: v33a = AND v2efarg0, v338(0xffffffffffffffffffffffffffffffffffffffff)
    0x33b: v33b = OR v33a, v330
    0x33d: SSTORE v316(0x1), v33b
    0x78a: v78a(0x1091) = CONST 
    0x7aa: JUMP v78a(0x1091)

    Begin block 0x1091
    prev=[0x316], succ=[]
    =================================
    0x1093: RETURNPRIVATE v2efarg1

    Begin block 0x104d
    prev=[0x306], succ=[]
    =================================
    0x104f: RETURNPRIVATE v2efarg1

}

function 0x341(v341arg0, v341arg1) private {
    Begin block 0x341
    prev=[], succ=[0x354, 0x358]
    =================================
    0x342: v342(0x0) = CONST 
    0x344: v344 = SLOAD v342(0x0)
    0x345: v345(0x1) = CONST 
    0x347: v347(0xa0) = CONST 
    0x349: v349(0x2) = CONST 
    0x34b: v34b(0x10000000000000000000000000000000000000000) = EXP v349(0x2), v347(0xa0)
    0x34c: v34c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34b(0x10000000000000000000000000000000000000000), v345(0x1)
    0x34d: v34d = AND v34c(0xffffffffffffffffffffffffffffffffffffffff), v344
    0x34e: v34e = CALLER 
    0x34f: v34f = EQ v34e, v34d
    0x350: v350(0x358) = CONST 
    0x353: JUMPI v350(0x358), v34f

    Begin block 0x354
    prev=[0x341], succ=[]
    =================================
    0x354: v354(0x0) = CONST 
    0x357: REVERT v354(0x0), v354(0x0)

    Begin block 0x358
    prev=[0x341], succ=[0x368, 0x106f]
    =================================
    0x359: v359(0x1) = CONST 
    0x35b: v35b(0xa0) = CONST 
    0x35d: v35d(0x2) = CONST 
    0x35f: v35f(0x10000000000000000000000000000000000000000) = EXP v35d(0x2), v35b(0xa0)
    0x360: v360(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35f(0x10000000000000000000000000000000000000000), v359(0x1)
    0x362: v362 = AND v341arg0, v360(0xffffffffffffffffffffffffffffffffffffffff)
    0x363: v363 = ISZERO v362
    0x364: v364(0x106f) = CONST 
    0x367: JUMPI v364(0x106f), v363

    Begin block 0x368
    prev=[0x358], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: v36b = SLOAD v368(0x0)
    0x36c: v36c(0x1) = CONST 
    0x36e: v36e(0xa0) = CONST 
    0x370: v370(0x2) = CONST 
    0x372: v372(0x10000000000000000000000000000000000000000) = EXP v370(0x2), v36e(0xa0)
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = SUB v372(0x10000000000000000000000000000000000000000), v36c(0x1)
    0x375: v375 = AND v341arg0, v373(0xffffffffffffffffffffffffffffffffffffffff)
    0x376: v376(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38b: v38b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v376(0xffffffffffffffffffffffffffffffffffffffff)
    0x38e: v38e = AND v36b, v38b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x38f: v38f = OR v38e, v375
    0x391: SSTORE v368(0x0), v38f
    0x393: RETURNPRIVATE v341arg1

    Begin block 0x106f
    prev=[0x358], succ=[]
    =================================
    0x1071: RETURNPRIVATE v341arg1

}

function fallback()() public {
    Begin block 0x6b
    prev=[], succ=[]
    =================================
    0x6c: v6c(0x0) = CONST 
    0x6f: REVERT v6c(0x0), v6c(0x0)

}

function postGood(bytes32,uint256)() public {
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
    prev=[0x70], succ=[0x115]
    =================================
    0x7e: v7e(0xf74) = CONST 
    0x81: v81(0x4) = CONST 
    0x83: v83 = CALLDATALOAD v81(0x4)
    0x84: v84(0x24) = CONST 
    0x86: v86 = CALLDATALOAD v84(0x24)
    0x87: v87(0x115) = CONST 
    0x8a: JUMP v87(0x115)

    Begin block 0x115
    prev=[0x7c], succ=[0x129, 0x12d]
    =================================
    0x116: v116(0x0) = CONST 
    0x119: v119 = SLOAD v116(0x0)
    0x11a: v11a(0x1) = CONST 
    0x11c: v11c(0xa0) = CONST 
    0x11e: v11e(0x2) = CONST 
    0x120: v120(0x10000000000000000000000000000000000000000) = EXP v11e(0x2), v11c(0xa0)
    0x121: v121(0xffffffffffffffffffffffffffffffffffffffff) = SUB v120(0x10000000000000000000000000000000000000000), v11a(0x1)
    0x122: v122 = AND v121(0xffffffffffffffffffffffffffffffffffffffff), v119
    0x123: v123 = CALLER 
    0x124: v124 = EQ v123, v122
    0x125: v125(0x12d) = CONST 
    0x128: JUMPI v125(0x12d), v124

    Begin block 0x129
    prev=[0x115], succ=[]
    =================================
    0x129: v129(0x0) = CONST 
    0x12c: REVERT v129(0x0), v129(0x0)

    Begin block 0x12d
    prev=[0x115], succ=[0x190, 0x194]
    =================================
    0x12e: v12e(0x2) = CONST 
    0x130: v130 = SLOAD v12e(0x2)
    0x131: v131(0x40) = CONST 
    0x134: v134 = MLOAD v131(0x40)
    0x135: v135(0x6ccde64000000000000000000000000000000000000000000000000000000000) = CONST 
    0x157: MSTORE v134, v135(0x6ccde64000000000000000000000000000000000000000000000000000000000)
    0x158: v158(0x4) = CONST 
    0x15b: v15b = ADD v134, v158(0x4)
    0x15e: MSTORE v15b, v83
    0x160: v160 = MLOAD v131(0x40)
    0x161: v161(0x1) = CONST 
    0x163: v163(0xa0) = CONST 
    0x165: v165(0x2) = CONST 
    0x167: v167(0x10000000000000000000000000000000000000000) = EXP v165(0x2), v163(0xa0)
    0x168: v168(0xffffffffffffffffffffffffffffffffffffffff) = SUB v167(0x10000000000000000000000000000000000000000), v161(0x1)
    0x16b: v16b = AND v130, v168(0xffffffffffffffffffffffffffffffffffffffff)
    0x16d: v16d(0x6ccde640) = CONST 
    0x173: v173(0x24) = CONST 
    0x177: v177 = ADD v134, v173(0x24)
    0x179: v179(0x20) = CONST 
    0x181: v181 = SUB v134, v160
    0x182: v182 = ADD v181, v173(0x24)
    0x184: v184(0x0) = CONST 
    0x188: v188 = EXTCODESIZE v16b
    0x189: v189 = ISZERO v188
    0x18b: v18b = ISZERO v189
    0x18c: v18c(0x194) = CONST 
    0x18f: JUMPI v18c(0x194), v18b

    Begin block 0x190
    prev=[0x12d], succ=[]
    =================================
    0x190: v190(0x0) = CONST 
    0x193: REVERT v190(0x0), v190(0x0)

    Begin block 0x194
    prev=[0x12d], succ=[0x19f, 0x1a8]
    =================================
    0x196: v196 = GAS 
    0x197: v197 = CALL v196, v16b, v184(0x0), v160, v182, v160, v179(0x20)
    0x198: v198 = ISZERO v197
    0x19a: v19a = ISZERO v198
    0x19b: v19b(0x1a8) = CONST 
    0x19e: JUMPI v19b(0x1a8), v19a

    Begin block 0x19f
    prev=[0x194], succ=[]
    =================================
    0x19f: v19f = RETURNDATASIZE 
    0x1a0: v1a0(0x0) = CONST 
    0x1a3: RETURNDATACOPY v1a0(0x0), v1a0(0x0), v19f
    0x1a4: v1a4 = RETURNDATASIZE 
    0x1a5: v1a5(0x0) = CONST 
    0x1a7: REVERT v1a5(0x0), v1a4

    Begin block 0x1a8
    prev=[0x194], succ=[0x1ba, 0x1be]
    =================================
    0x1ad: v1ad(0x40) = CONST 
    0x1af: v1af = MLOAD v1ad(0x40)
    0x1b0: v1b0 = RETURNDATASIZE 
    0x1b1: v1b1(0x20) = CONST 
    0x1b4: v1b4 = LT v1b0, v1b1(0x20)
    0x1b5: v1b5 = ISZERO v1b4
    0x1b6: v1b6(0x1be) = CONST 
    0x1b9: JUMPI v1b6(0x1be), v1b5

    Begin block 0x1ba
    prev=[0x1a8], succ=[]
    =================================
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: REVERT v1ba(0x0), v1ba(0x0)

    Begin block 0x1be
    prev=[0x1a8], succ=[0x1c6, 0x1ca]
    =================================
    0x1c0: v1c0 = MLOAD v1af
    0x1c1: v1c1 = ISZERO v1c0
    0x1c2: v1c2(0x1ca) = CONST 
    0x1c5: JUMPI v1c2(0x1ca), v1c1

    Begin block 0x1c6
    prev=[0x1be], succ=[]
    =================================
    0x1c6: v1c6(0x0) = CONST 
    0x1c9: REVERT v1c6(0x0), v1c6(0x0)

    Begin block 0x1ca
    prev=[0x1be], succ=[0x200, 0x201]
    =================================
    0x1cb: v1cb(0x40) = CONST 
    0x1ce: v1ce = MLOAD v1cb(0x40)
    0x1cf: v1cf = NUMBER 
    0x1d0: v1d0 = BLOCKHASH v1cf
    0x1d2: MSTORE v1ce, v1d0
    0x1d3: v1d3(0x20) = CONST 
    0x1d7: v1d7 = ADD v1ce, v1d3(0x20)
    0x1da: MSTORE v1d7, v83
    0x1dc: v1dc = MLOAD v1cb(0x40)
    0x1e0: v1e0 = SUB v1ce, v1dc
    0x1e2: v1e2 = ADD v1cb(0x40), v1e0
    0x1e4: v1e4 = SHA3 v1dc, v1e2
    0x1e6: MSTORE v1dc, v1e4
    0x1e7: v1e7 = TIMESTAMP 
    0x1ea: v1ea = ADD v1dc, v1d3(0x20)
    0x1eb: MSTORE v1ea, v1e7
    0x1ed: v1ed = MLOAD v1cb(0x40)
    0x1f1: v1f1 = SUB v1dc, v1ed
    0x1f4: v1f4 = ADD v1cb(0x40), v1f1
    0x1f6: v1f6 = SHA3 v1ed, v1f4
    0x1fa: v1fa = ISZERO v86
    0x1fb: v1fb = ISZERO v1fa
    0x1fc: v1fc(0x201) = CONST 
    0x1ff: JUMPI v1fc(0x201), v1fb

    Begin block 0x200
    prev=[0x1ca], succ=[]
    =================================
    0x200: THROW 

    Begin block 0x201
    prev=[0x1ca], succ=[0x275, 0x279]
    =================================
    0x202: v202(0x2) = CONST 
    0x204: v204 = SLOAD v202(0x2)
    0x205: v205(0x40) = CONST 
    0x208: v208 = MLOAD v205(0x40)
    0x209: v209(0xfffa9d0c00000000000000000000000000000000000000000000000000000000) = CONST 
    0x22b: MSTORE v208, v209(0xfffa9d0c00000000000000000000000000000000000000000000000000000000)
    0x22c: v22c(0x4) = CONST 
    0x22f: v22f = ADD v208, v22c(0x4)
    0x232: MSTORE v22f, v83
    0x233: v233(0x24) = CONST 
    0x236: v236 = ADD v208, v233(0x24)
    0x239: MSTORE v236, v86
    0x23d: v23d = MOD v1f6, v86
    0x23e: v23e(0x44) = CONST 
    0x241: v241 = ADD v208, v23e(0x44)
    0x244: MSTORE v241, v23d
    0x246: v246 = MLOAD v205(0x40)
    0x24a: v24a(0x1) = CONST 
    0x24c: v24c(0xa0) = CONST 
    0x24e: v24e(0x2) = CONST 
    0x250: v250(0x10000000000000000000000000000000000000000) = EXP v24e(0x2), v24c(0xa0)
    0x251: v251(0xffffffffffffffffffffffffffffffffffffffff) = SUB v250(0x10000000000000000000000000000000000000000), v24a(0x1)
    0x252: v252 = AND v251(0xffffffffffffffffffffffffffffffffffffffff), v204
    0x254: v254(0xfffa9d0c) = CONST 
    0x25a: v25a(0x64) = CONST 
    0x25e: v25e = ADD v208, v25a(0x64)
    0x260: v260(0x0) = CONST 
    0x267: v267 = SUB v208, v246
    0x268: v268 = ADD v267, v25a(0x64)
    0x26d: v26d = EXTCODESIZE v252
    0x26e: v26e = ISZERO v26d
    0x270: v270 = ISZERO v26e
    0x271: v271(0x279) = CONST 
    0x274: JUMPI v271(0x279), v270

    Begin block 0x275
    prev=[0x201], succ=[]
    =================================
    0x275: v275(0x0) = CONST 
    0x278: REVERT v275(0x0), v275(0x0)

    Begin block 0x279
    prev=[0x201], succ=[0x284, 0x28d]
    =================================
    0x27b: v27b = GAS 
    0x27c: v27c = CALL v27b, v252, v260(0x0), v246, v268, v246, v260(0x0)
    0x27d: v27d = ISZERO v27c
    0x27f: v27f = ISZERO v27d
    0x280: v280(0x28d) = CONST 
    0x283: JUMPI v280(0x28d), v27f

    Begin block 0x284
    prev=[0x279], succ=[]
    =================================
    0x284: v284 = RETURNDATASIZE 
    0x285: v285(0x0) = CONST 
    0x288: RETURNDATACOPY v285(0x0), v285(0x0), v284
    0x289: v289 = RETURNDATASIZE 
    0x28a: v28a(0x0) = CONST 
    0x28c: REVERT v28a(0x0), v289

    Begin block 0x28d
    prev=[0x279], succ=[0xf74]
    =================================
    0x290: v290(0x40) = CONST 
    0x293: v293 = MLOAD v290(0x40)
    0x296: MSTORE v293, v23d
    0x297: v297(0x20) = CONST 
    0x29a: v29a = ADD v293, v297(0x20)
    0x29d: MSTORE v29a, v83
    0x29f: v29f = MLOAD v290(0x40)
    0x2a0: v2a0(0xc730c54413565eb536631d0a809b3d46749118b061b1e99ea79388d662b6a3d0) = CONST 
    0x2c6: v2c6 = SUB v293, v29f
    0x2c9: v2c9 = ADD v290(0x40), v2c6
    0x2cc: LOG1 v29f, v2c9, v2a0(0xc730c54413565eb536631d0a809b3d46749118b061b1e99ea79388d662b6a3d0)
    0x2d0: JUMP v7e(0xf74)

    Begin block 0xf74
    prev=[0x28d], succ=[]
    =================================
    0xf75: STOP 

}

function tokenContract()() public {
    Begin block 0x8d
    prev=[], succ=[0x95, 0x99]
    =================================
    0x8e: v8e = CALLVALUE 
    0x90: v90 = ISZERO v8e
    0x91: v91(0x99) = CONST 
    0x94: JUMPI v91(0x99), v90

    Begin block 0x95
    prev=[0x8d], succ=[]
    =================================
    0x95: v95(0x0) = CONST 
    0x98: REVERT v95(0x0), v95(0x0)

    Begin block 0x99
    prev=[0x8d], succ=[0x2d1]
    =================================
    0x9b: v9b(0xf95) = CONST 
    0x9e: v9e(0x2d1) = CONST 
    0xa1: JUMP v9e(0x2d1)

    Begin block 0x2d1
    prev=[0x99], succ=[0xf95]
    =================================
    0x2d2: v2d2(0x1) = CONST 
    0x2d4: v2d4 = SLOAD v2d2(0x1)
    0x2d5: v2d5(0x1) = CONST 
    0x2d7: v2d7(0xa0) = CONST 
    0x2d9: v2d9(0x2) = CONST 
    0x2db: v2db(0x10000000000000000000000000000000000000000) = EXP v2d9(0x2), v2d7(0xa0)
    0x2dc: v2dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2db(0x10000000000000000000000000000000000000000), v2d5(0x1)
    0x2dd: v2dd = AND v2dc(0xffffffffffffffffffffffffffffffffffffffff), v2d4
    0x2df: JUMP v9b(0xf95)

    Begin block 0xf95
    prev=[0x2d1], succ=[]
    =================================
    0xf96: vf96(0x40) = CONST 
    0xf99: vf99 = MLOAD vf96(0x40)
    0xf9a: vf9a(0x1) = CONST 
    0xf9c: vf9c(0xa0) = CONST 
    0xf9e: vf9e(0x2) = CONST 
    0xfa0: vfa0(0x10000000000000000000000000000000000000000) = EXP vf9e(0x2), vf9c(0xa0)
    0xfa1: vfa1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa0(0x10000000000000000000000000000000000000000), vf9a(0x1)
    0xfa4: vfa4 = AND v2dd, vfa1(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa6: MSTORE vf99, vfa4
    0xfa7: vfa7 = MLOAD vf96(0x40)
    0xfab: vfab = SUB vf99, vfa7
    0xfac: vfac(0x20) = CONST 
    0xfae: vfae = ADD vfac(0x20), vfab
    0xfb0: RETURN vfa7, vfae

}

function owner()() public {
    Begin block 0xbe
    prev=[], succ=[0xc6, 0xca]
    =================================
    0xbf: vbf = CALLVALUE 
    0xc1: vc1 = ISZERO vbf
    0xc2: vc2(0xca) = CONST 
    0xc5: JUMPI vc2(0xca), vc1

    Begin block 0xc6
    prev=[0xbe], succ=[]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: REVERT vc6(0x0), vc6(0x0)

    Begin block 0xca
    prev=[0xbe], succ=[0x2e0]
    =================================
    0xcc: vcc(0xfd0) = CONST 
    0xcf: vcf(0x2e0) = CONST 
    0xd2: JUMP vcf(0x2e0)

    Begin block 0x2e0
    prev=[0xca], succ=[0xfd0]
    =================================
    0x2e1: v2e1(0x0) = CONST 
    0x2e3: v2e3 = SLOAD v2e1(0x0)
    0x2e4: v2e4(0x1) = CONST 
    0x2e6: v2e6(0xa0) = CONST 
    0x2e8: v2e8(0x2) = CONST 
    0x2ea: v2ea(0x10000000000000000000000000000000000000000) = EXP v2e8(0x2), v2e6(0xa0)
    0x2eb: v2eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ea(0x10000000000000000000000000000000000000000), v2e4(0x1)
    0x2ec: v2ec = AND v2eb(0xffffffffffffffffffffffffffffffffffffffff), v2e3
    0x2ee: JUMP vcc(0xfd0)

    Begin block 0xfd0
    prev=[0x2e0], succ=[]
    =================================
    0xfd1: vfd1(0x40) = CONST 
    0xfd4: vfd4 = MLOAD vfd1(0x40)
    0xfd5: vfd5(0x1) = CONST 
    0xfd7: vfd7(0xa0) = CONST 
    0xfd9: vfd9(0x2) = CONST 
    0xfdb: vfdb(0x10000000000000000000000000000000000000000) = EXP vfd9(0x2), vfd7(0xa0)
    0xfdc: vfdc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfdb(0x10000000000000000000000000000000000000000), vfd5(0x1)
    0xfdf: vfdf = AND v2ec, vfdc(0xffffffffffffffffffffffffffffffffffffffff)
    0xfe1: MSTORE vfd4, vfdf
    0xfe2: vfe2 = MLOAD vfd1(0x40)
    0xfe6: vfe6 = SUB vfd4, vfe2
    0xfe7: vfe7(0x20) = CONST 
    0xfe9: vfe9 = ADD vfe7(0x20), vfe6
    0xfeb: RETURN vfe2, vfe9

}

function transfertokenContract(address)() public {
    Begin block 0xd3
    prev=[], succ=[0xdb, 0xdf]
    =================================
    0xd4: vd4 = CALLVALUE 
    0xd6: vd6 = ISZERO vd4
    0xd7: vd7(0xdf) = CONST 
    0xda: JUMPI vd7(0xdf), vd6

    Begin block 0xdb
    prev=[0xd3], succ=[]
    =================================
    0xdb: vdb(0x0) = CONST 
    0xde: REVERT vdb(0x0), vdb(0x0)

    Begin block 0xdf
    prev=[0xd3], succ=[0x100b]
    =================================
    0xe1: ve1(0x100b) = CONST 
    0xe4: ve4(0x1) = CONST 
    0xe6: ve6(0xa0) = CONST 
    0xe8: ve8(0x2) = CONST 
    0xea: vea(0x10000000000000000000000000000000000000000) = EXP ve8(0x2), ve6(0xa0)
    0xeb: veb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vea(0x10000000000000000000000000000000000000000), ve4(0x1)
    0xec: vec(0x4) = CONST 
    0xee: vee = CALLDATALOAD vec(0x4)
    0xef: vef = AND vee, veb(0xffffffffffffffffffffffffffffffffffffffff)
    0xf0: vf0(0x2ef) = CONST 
    0xf3: CALLPRIVATE vf0(0x2ef), vef, ve1(0x100b)

    Begin block 0x100b
    prev=[0xdf], succ=[]
    =================================
    0x100c: STOP 

}

function transferOwnership(address)() public {
    Begin block 0xf4
    prev=[], succ=[0xfc, 0x100]
    =================================
    0xf5: vf5 = CALLVALUE 
    0xf7: vf7 = ISZERO vf5
    0xf8: vf8(0x100) = CONST 
    0xfb: JUMPI vf8(0x100), vf7

    Begin block 0xfc
    prev=[0xf4], succ=[]
    =================================
    0xfc: vfc(0x0) = CONST 
    0xff: REVERT vfc(0x0), vfc(0x0)

    Begin block 0x100
    prev=[0xf4], succ=[0x102c]
    =================================
    0x102: v102(0x102c) = CONST 
    0x105: v105(0x1) = CONST 
    0x107: v107(0xa0) = CONST 
    0x109: v109(0x2) = CONST 
    0x10b: v10b(0x10000000000000000000000000000000000000000) = EXP v109(0x2), v107(0xa0)
    0x10c: v10c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10b(0x10000000000000000000000000000000000000000), v105(0x1)
    0x10d: v10d(0x4) = CONST 
    0x10f: v10f = CALLDATALOAD v10d(0x4)
    0x110: v110 = AND v10f, v10c(0xffffffffffffffffffffffffffffffffffffffff)
    0x111: v111(0x341) = CONST 
    0x114: CALLPRIVATE v111(0x341), v110, v102(0x102c)

    Begin block 0x102c
    prev=[0x100], succ=[]
    =================================
    0x102d: STOP 

}

