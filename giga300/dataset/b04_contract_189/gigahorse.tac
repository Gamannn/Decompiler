// ---- Gigahorse recovered facts ----
// Contract: b04_contract_189
// Public functions (7):
//   Play(uint8)  [0xb2c3609b]
//   StartRoulette(uint8)  [0xf1b6315e]
//   StopGame(uint8)  [0xab5783c4]
//   fallback()  [0x00000000]
//   finished()  [0xbef4876b]
//   result()  [0x65372147]
//   rouletteOwner()  [0x3999795]
// Storage (3 entries):
//   slot 0x0, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x0_0_0]
//   slot 0x0, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x0_1_1]
//   slot 0x0, bytes 2-21, width 20 bytes (address-sized)   [stor0x0_2_21]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x10bf8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xc5f8: vc5f8(0x10bf8) = CONST 
    0xc618: JUMPI vc5f8(0x10bf8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x115f8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3999795) = CONST 
    0x3c: v3c = EQ v37(0x3999795), v35
    0xcff8: vcff8(0x115f8) = CONST 
    0xd018: JUMPI vcff8(0x115f8), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x11ff8]
    =================================
    0x42: v42(0x65372147) = CONST 
    0x47: v47 = EQ v42(0x65372147), v35
    0xd9f8: vd9f8(0x11ff8) = CONST 
    0xda18: JUMPI vd9f8(0x11ff8), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x129f8]
    =================================
    0x4d: v4d(0xab5783c4) = CONST 
    0x52: v52 = EQ v4d(0xab5783c4), v35
    0xe3f8: ve3f8(0x129f8) = CONST 
    0xe418: JUMPI ve3f8(0x129f8), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x133f8]
    =================================
    0x58: v58(0xb2c3609b) = CONST 
    0x5d: v5d = EQ v58(0xb2c3609b), v35
    0xedf8: vedf8(0x133f8) = CONST 
    0xee18: JUMPI vedf8(0x133f8), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x13df8]
    =================================
    0x63: v63(0xbef4876b) = CONST 
    0x68: v68 = EQ v63(0xbef4876b), v35
    0xf7f8: vf7f8(0x13df8) = CONST 
    0xf818: JUMPI vf7f8(0x13df8), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x10bf8, 0x147f8]
    =================================
    0x6e: v6e(0xf1b6315e) = CONST 
    0x73: v73 = EQ v6e(0xf1b6315e), v35
    0x101f8: v101f8(0x147f8) = CONST 
    0x10218: JUMPI v101f8(0x147f8), v73

    Begin block 0x10bf8
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x10c18: v10c18(0x78) = CONST 
    0x10c38: CALLPRIVATE v10c18(0x78)

    Begin block 0x147f8
    prev=[0x6d], succ=[]
    =================================
    0x14818: v14818(0x177) = CONST 
    0x14838: CALLPRIVATE v14818(0x177)

    Begin block 0x13df8
    prev=[0x62], succ=[]
    =================================
    0x13e18: v13e18(0x148) = CONST 
    0x13e38: CALLPRIVATE v13e18(0x148)

    Begin block 0x133f8
    prev=[0x57], succ=[]
    =================================
    0x13418: v13418(0x125) = CONST 
    0x13438: CALLPRIVATE v13418(0x125)

    Begin block 0x129f8
    prev=[0x4c], succ=[]
    =================================
    0x12a18: v12a18(0x102) = CONST 
    0x12a38: CALLPRIVATE v12a18(0x102)

    Begin block 0x11ff8
    prev=[0x41], succ=[]
    =================================
    0x12018: v12018(0xd1) = CONST 
    0x12038: CALLPRIVATE v12018(0xd1)

    Begin block 0x115f8
    prev=[0xd], succ=[]
    =================================
    0x11618: v11618(0x7a) = CONST 
    0x11638: CALLPRIVATE v11618(0x7a)

}

function StopGame(uint8)() public {
    Begin block 0x102
    prev=[], succ=[0x123]
    =================================
    0x103: v103(0x123) = CONST 
    0x106: v106(0x4) = CONST 
    0x109: v109 = CALLDATASIZE 
    0x10a: v10a = SUB v109, v106(0x4)
    0x10c: v10c = ADD v106(0x4), v10a
    0x110: v110 = CALLDATALOAD v106(0x4)
    0x111: v111(0xff) = CONST 
    0x113: v113 = AND v111(0xff), v110
    0x115: v115(0x20) = CONST 
    0x117: v117(0x24) = ADD v115(0x20), v106(0x4)
    0x11f: v11f(0x1d2) = CONST 
    0x122: CALLPRIVATE v11f(0x1d2), v113, v103(0x123)

    Begin block 0x123
    prev=[0x102], succ=[]
    =================================
    0x124: STOP 

}

function Play(uint8)() public {
    Begin block 0x125
    prev=[], succ=[0x146]
    =================================
    0x126: v126(0x146) = CONST 
    0x129: v129(0x4) = CONST 
    0x12c: v12c = CALLDATASIZE 
    0x12d: v12d = SUB v12c, v129(0x4)
    0x12f: v12f = ADD v129(0x4), v12d
    0x133: v133 = CALLDATALOAD v129(0x4)
    0x134: v134(0xff) = CONST 
    0x136: v136 = AND v134(0xff), v133
    0x138: v138(0x20) = CONST 
    0x13a: v13a(0x24) = ADD v138(0x20), v129(0x4)
    0x142: v142(0x2c1) = CONST 
    0x145: CALLPRIVATE v142(0x2c1), v136, v126(0x146)

    Begin block 0x146
    prev=[0x125], succ=[]
    =================================
    0x147: STOP 

}

function finished()() public {
    Begin block 0x148
    prev=[], succ=[0x150, 0x154]
    =================================
    0x149: v149 = CALLVALUE 
    0x14b: v14b = ISZERO v149
    0x14c: v14c(0x154) = CONST 
    0x14f: JUMPI v14c(0x154), v14b

    Begin block 0x150
    prev=[0x148], succ=[]
    =================================
    0x150: v150(0x0) = CONST 
    0x153: REVERT v150(0x0), v150(0x0)

    Begin block 0x154
    prev=[0x148], succ=[0x3ac]
    =================================
    0x156: v156(0x15d) = CONST 
    0x159: v159(0x3ac) = CONST 
    0x15c: JUMP v159(0x3ac)

    Begin block 0x3ac
    prev=[0x154], succ=[0x15d]
    =================================
    0x3ad: v3ad(0x0) = CONST 
    0x3af: v3af(0x1) = CONST 
    0x3b2: v3b2 = SLOAD v3ad(0x0)
    0x3b4: v3b4(0x100) = CONST 
    0x3b7: v3b7(0x100) = EXP v3b4(0x100), v3af(0x1)
    0x3b9: v3b9 = DIV v3b2, v3b7(0x100)
    0x3ba: v3ba(0xff) = CONST 
    0x3bc: v3bc = AND v3ba(0xff), v3b9
    0x3be: JUMP v156(0x15d)

    Begin block 0x15d
    prev=[0x3ac], succ=[]
    =================================
    0x15e: v15e(0x40) = CONST 
    0x160: v160 = MLOAD v15e(0x40)
    0x163: v163 = ISZERO v3bc
    0x164: v164 = ISZERO v163
    0x165: v165 = ISZERO v164
    0x166: v166 = ISZERO v165
    0x168: MSTORE v160, v166
    0x169: v169(0x20) = CONST 
    0x16b: v16b = ADD v169(0x20), v160
    0x16f: v16f(0x40) = CONST 
    0x171: v171 = MLOAD v16f(0x40)
    0x174: v174 = SUB v16b, v171
    0x176: RETURN v171, v174

}

function StartRoulette(uint8)() public {
    Begin block 0x177
    prev=[], succ=[0x198]
    =================================
    0x178: v178(0x198) = CONST 
    0x17b: v17b(0x4) = CONST 
    0x17e: v17e = CALLDATASIZE 
    0x17f: v17f = SUB v17e, v17b(0x4)
    0x181: v181 = ADD v17b(0x4), v17f
    0x185: v185 = CALLDATALOAD v17b(0x4)
    0x186: v186(0xff) = CONST 
    0x188: v188 = AND v186(0xff), v185
    0x18a: v18a(0x20) = CONST 
    0x18c: v18c(0x24) = ADD v18a(0x20), v17b(0x4)
    0x194: v194(0x3bf) = CONST 
    0x197: CALLPRIVATE v194(0x3bf), v188, v178(0x198)

    Begin block 0x198
    prev=[0x177], succ=[]
    =================================
    0x199: STOP 

}

function 0x1d2(v1d2arg0, v1d2arg1) private {
    Begin block 0x1d2
    prev=[], succ=[0x22a, 0x22e]
    =================================
    0x1d3: v1d3(0x0) = CONST 
    0x1d5: v1d5(0x2) = CONST 
    0x1d8: v1d8 = SLOAD v1d3(0x0)
    0x1da: v1da(0x100) = CONST 
    0x1dd: v1dd(0x10000) = EXP v1da(0x100), v1d5(0x2)
    0x1df: v1df = DIV v1d8, v1dd(0x10000)
    0x1e0: v1e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f5: v1f5 = AND v1e0(0xffffffffffffffffffffffffffffffffffffffff), v1df
    0x1f6: v1f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20b: v20b = AND v1f6(0xffffffffffffffffffffffffffffffffffffffff), v1f5
    0x20c: v20c = CALLER 
    0x20d: v20d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x222: v222 = AND v20d(0xffffffffffffffffffffffffffffffffffffffff), v20c
    0x223: v223 = EQ v222, v20b
    0x224: v224 = ISZERO v223
    0x225: v225 = ISZERO v224
    0x226: v226(0x22e) = CONST 
    0x229: JUMPI v226(0x22e), v225

    Begin block 0x22a
    prev=[0x1d2], succ=[]
    =================================
    0x22a: v22a(0x0) = CONST 
    0x22d: REVERT v22a(0x0), v22a(0x0)

    Begin block 0x22e
    prev=[0x1d2], succ=[0x236]
    =================================
    0x22f: v22f(0x236) = CONST 
    0x232: v232(0x438) = CONST 
    0x235: CALLPRIVATE v232(0x438), v22f(0x236)

    Begin block 0x236
    prev=[0x22e], succ=[0x260, 0x6240]
    =================================
    0x238: v238(0x0) = CONST 
    0x23b: v23b(0x100) = CONST 
    0x23e: v23e(0x1) = EXP v23b(0x100), v238(0x0)
    0x240: v240 = SLOAD v238(0x0)
    0x242: v242(0xff) = CONST 
    0x244: v244(0xff) = MUL v242(0xff), v23e(0x1)
    0x245: v245(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v244(0xff)
    0x246: v246 = AND v245(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v240
    0x249: v249(0xff) = CONST 
    0x24b: v24b = AND v249(0xff), v1d2arg0
    0x24c: v24c = MUL v24b, v23e(0x1)
    0x24d: v24d = OR v24c, v246
    0x24f: SSTORE v238(0x0), v24d
    0x251: v251(0x38d7ea4c68000) = CONST 
    0x259: v259 = CALLVALUE 
    0x25a: v25a = GT v259, v251(0x38d7ea4c68000)
    0x25b: v25b = ISZERO v25a
    0x25c: v25c(0x6240) = CONST 
    0x25f: JUMPI v25c(0x6240), v25b

    Begin block 0x260
    prev=[0x236], succ=[0x2b3, 0x2bc]
    =================================
    0x260: v260 = CALLER 
    0x261: v261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x276: v276 = AND v261(0xffffffffffffffffffffffffffffffffffffffff), v260
    0x277: v277(0x8fc) = CONST 
    0x27a: v27a = ADDRESS 
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x291: v291 = BALANCE v290
    0x294: v294 = ISZERO v291
    0x295: v295 = MUL v294, v277(0x8fc)
    0x297: v297(0x40) = CONST 
    0x299: v299 = MLOAD v297(0x40)
    0x29a: v29a(0x0) = CONST 
    0x29c: v29c(0x40) = CONST 
    0x29e: v29e = MLOAD v29c(0x40)
    0x2a1: v2a1 = SUB v299, v29e
    0x2a6: v2a6 = CALL v295, v276, v291, v29e, v2a1, v29e, v29a(0x0)
    0x2ac: v2ac = ISZERO v2a6
    0x2ae: v2ae = ISZERO v2ac
    0x2af: v2af(0x2bc) = CONST 
    0x2b2: JUMPI v2af(0x2bc), v2ae

    Begin block 0x2b3
    prev=[0x260], succ=[]
    =================================
    0x2b3: v2b3 = RETURNDATASIZE 
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: RETURNDATACOPY v2b4(0x0), v2b4(0x0), v2b3
    0x2b8: v2b8 = RETURNDATASIZE 
    0x2b9: v2b9(0x0) = CONST 
    0x2bb: REVERT v2b9(0x0), v2b8

    Begin block 0x2bc
    prev=[0x260], succ=[0x62a6]
    =================================
    0x8f0: v8f0(0x62a6) = CONST 
    0x910: JUMP v8f0(0x62a6)

    Begin block 0x62a6
    prev=[0x2bc], succ=[]
    =================================
    0x62a8: RETURNPRIVATE v1d2arg1

    Begin block 0x6240
    prev=[0x236], succ=[]
    =================================
    0x6242: RETURNPRIVATE v1d2arg1

}

function 0x2c1(v2c1arg0, v2c1arg1) private {
    Begin block 0x2c1
    prev=[], succ=[0x2f7, 0x2fb]
    =================================
    0x2c2: v2c2 = ORIGIN 
    0x2c3: v2c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d8: v2d8 = AND v2c3(0xffffffffffffffffffffffffffffffffffffffff), v2c2
    0x2d9: v2d9 = CALLER 
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ef: v2ef = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2d9
    0x2f0: v2f0 = EQ v2ef, v2d8
    0x2f1: v2f1 = ISZERO v2f0
    0x2f2: v2f2 = ISZERO v2f1
    0x2f3: v2f3(0x2fb) = CONST 
    0x2f6: JUMPI v2f3(0x2fb), v2f2

    Begin block 0x2f7
    prev=[0x2c1], succ=[]
    =================================
    0x2f7: v2f7(0x0) = CONST 
    0x2fa: REVERT v2f7(0x0), v2f7(0x0)

    Begin block 0x2fb
    prev=[0x2c1], succ=[0x319, 0x324]
    =================================
    0x2fd: v2fd(0xff) = CONST 
    0x2ff: v2ff = AND v2fd(0xff), v2c1arg0
    0x300: v300(0x0) = CONST 
    0x304: v304 = SLOAD v300(0x0)
    0x306: v306(0x100) = CONST 
    0x309: v309(0x1) = EXP v306(0x100), v300(0x0)
    0x30b: v30b = DIV v304, v309(0x1)
    0x30c: v30c(0xff) = CONST 
    0x30e: v30e = AND v30c(0xff), v30b
    0x30f: v30f(0xff) = CONST 
    0x311: v311 = AND v30f(0xff), v30e
    0x312: v312 = EQ v311, v2ff
    0x314: v314 = ISZERO v312
    0x315: v315(0x324) = CONST 
    0x318: JUMPI v315(0x324), v314

    Begin block 0x319
    prev=[0x2fb], succ=[0x324]
    =================================
    0x31a: v31a(0x38d7ea4c68000) = CONST 
    0x322: v322 = CALLVALUE 
    0x323: v323 = GT v322, v31a(0x38d7ea4c68000)
    0x12f0: v12f0(0x324) = CONST 
    0x1310: JUMP v12f0(0x324)

    Begin block 0x324
    prev=[0x2fb, 0x319], succ=[0x32b, 0x33d]
    =================================
    0x324_0x0: v324_0 = PHI v312, v323
    0x326: v326 = ISZERO v324_0
    0x327: v327(0x33d) = CONST 
    0x32a: JUMPI v327(0x33d), v326

    Begin block 0x32b
    prev=[0x324], succ=[0x33d]
    =================================
    0x32c: v32c(0x0) = CONST 
    0x32e: v32e(0x1) = CONST 
    0x331: v331 = SLOAD v32c(0x0)
    0x333: v333(0x100) = CONST 
    0x336: v336(0x100) = EXP v333(0x100), v32e(0x1)
    0x338: v338 = DIV v331, v336(0x100)
    0x339: v339(0xff) = CONST 
    0x33b: v33b = AND v339(0xff), v338
    0x33c: v33c = ISZERO v33b
    0x1cf0: v1cf0(0x33d) = CONST 
    0x1d10: JUMP v1cf0(0x33d)

    Begin block 0x33d
    prev=[0x324, 0x32b], succ=[0x343, 0x6262]
    =================================
    0x33d_0x0: v33d_0 = PHI v312, v323, v33c
    0x33e: v33e = ISZERO v33d_0
    0x33f: v33f(0x6262) = CONST 
    0x342: JUMPI v33f(0x6262), v33e

    Begin block 0x343
    prev=[0x33d], succ=[0x396, 0x39f]
    =================================
    0x343: v343 = CALLER 
    0x344: v344(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x359: v359 = AND v344(0xffffffffffffffffffffffffffffffffffffffff), v343
    0x35a: v35a(0x8fc) = CONST 
    0x35d: v35d = ADDRESS 
    0x35e: v35e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x373: v373 = AND v35e(0xffffffffffffffffffffffffffffffffffffffff), v35d
    0x374: v374 = BALANCE v373
    0x377: v377 = ISZERO v374
    0x378: v378 = MUL v377, v35a(0x8fc)
    0x37a: v37a(0x40) = CONST 
    0x37c: v37c = MLOAD v37a(0x40)
    0x37d: v37d(0x0) = CONST 
    0x37f: v37f(0x40) = CONST 
    0x381: v381 = MLOAD v37f(0x40)
    0x384: v384 = SUB v37c, v381
    0x389: v389 = CALL v378, v359, v374, v381, v384, v381, v37d(0x0)
    0x38f: v38f = ISZERO v389
    0x391: v391 = ISZERO v38f
    0x392: v392(0x39f) = CONST 
    0x395: JUMPI v392(0x39f), v391

    Begin block 0x396
    prev=[0x343], succ=[]
    =================================
    0x396: v396 = RETURNDATASIZE 
    0x397: v397(0x0) = CONST 
    0x39a: RETURNDATACOPY v397(0x0), v397(0x0), v396
    0x39b: v39b = RETURNDATASIZE 
    0x39c: v39c(0x0) = CONST 
    0x39e: REVERT v39c(0x0), v39b

    Begin block 0x39f
    prev=[0x343], succ=[0x3a8]
    =================================
    0x3a1: v3a1(0x3a8) = CONST 
    0x3a4: v3a4(0x438) = CONST 
    0x3a7: CALLPRIVATE v3a4(0x438), v3a1(0x3a8)

    Begin block 0x3a8
    prev=[0x39f], succ=[0x62c8]
    =================================
    0x26f0: v26f0(0x62c8) = CONST 
    0x2710: JUMP v26f0(0x62c8)

    Begin block 0x62c8
    prev=[0x3a8], succ=[]
    =================================
    0x62ca: RETURNPRIVATE v2c1arg1

    Begin block 0x6262
    prev=[0x33d], succ=[]
    =================================
    0x6264: RETURNPRIVATE v2c1arg1

}

function 0x3bf(v3bfarg0, v3bfarg1) private {
    Begin block 0x3bf
    prev=[], succ=[0x3da, 0x6284]
    =================================
    0x3c0: v3c0(0x0) = CONST 
    0x3c3: v3c3(0x0) = CONST 
    0x3c6: v3c6 = SLOAD v3c0(0x0)
    0x3c8: v3c8(0x100) = CONST 
    0x3cb: v3cb(0x1) = EXP v3c8(0x100), v3c3(0x0)
    0x3cd: v3cd = DIV v3c6, v3cb(0x1)
    0x3ce: v3ce(0xff) = CONST 
    0x3d0: v3d0 = AND v3ce(0xff), v3cd
    0x3d1: v3d1(0xff) = CONST 
    0x3d3: v3d3 = AND v3d1(0xff), v3d0
    0x3d4: v3d4 = EQ v3d3, v3c0(0x0)
    0x3d5: v3d5 = ISZERO v3d4
    0x3d6: v3d6(0x6284) = CONST 
    0x3d9: JUMPI v3d6(0x6284), v3d5

    Begin block 0x3da
    prev=[0x3bf], succ=[0x62ea]
    =================================
    0x3db: v3db(0x0) = CONST 
    0x3de: v3de(0x100) = CONST 
    0x3e1: v3e1(0x1) = EXP v3de(0x100), v3db(0x0)
    0x3e3: v3e3 = SLOAD v3db(0x0)
    0x3e5: v3e5(0xff) = CONST 
    0x3e7: v3e7(0xff) = MUL v3e5(0xff), v3e1(0x1)
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3e7(0xff)
    0x3e9: v3e9 = AND v3e8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3e3
    0x3ec: v3ec(0xff) = CONST 
    0x3ee: v3ee = AND v3ec(0xff), v3bfarg0
    0x3ef: v3ef = MUL v3ee, v3e1(0x1)
    0x3f0: v3f0 = OR v3ef, v3e9
    0x3f2: SSTORE v3db(0x0), v3f0
    0x3f4: v3f4 = CALLER 
    0x3f5: v3f5(0x0) = CONST 
    0x3f7: v3f7(0x2) = CONST 
    0x3f9: v3f9(0x100) = CONST 
    0x3fc: v3fc(0x10000) = EXP v3f9(0x100), v3f7(0x2)
    0x3fe: v3fe = SLOAD v3f5(0x0)
    0x400: v400(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x415: v415(0xffffffffffffffffffffffffffffffffffffffff0000) = MUL v400(0xffffffffffffffffffffffffffffffffffffffff), v3fc(0x10000)
    0x416: v416(0xffffffffffffffffffff0000000000000000000000000000000000000000ffff) = NOT v415(0xffffffffffffffffffffffffffffffffffffffff0000)
    0x417: v417 = AND v416(0xffffffffffffffffffff0000000000000000000000000000000000000000ffff), v3fe
    0x41a: v41a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42f: v42f = AND v41a(0xffffffffffffffffffffffffffffffffffffffff), v3f4
    0x430: v430 = MUL v42f, v3fc(0x10000)
    0x431: v431 = OR v430, v417
    0x433: SSTORE v3f5(0x0), v431
    0x30f0: v30f0(0x62ea) = CONST 
    0x3110: JUMP v30f0(0x62ea)

    Begin block 0x62ea
    prev=[0x3da], succ=[]
    =================================
    0x62ec: RETURNPRIVATE v3bfarg1

    Begin block 0x6284
    prev=[0x3bf], succ=[]
    =================================
    0x6286: RETURNPRIVATE v3bfarg1

}

function 0x438(v438arg0) private {
    Begin block 0x438
    prev=[], succ=[]
    =================================
    0x439: v439(0x1) = CONST 
    0x43b: v43b(0x0) = CONST 
    0x43d: v43d(0x1) = CONST 
    0x43f: v43f(0x100) = CONST 
    0x442: v442(0x100) = EXP v43f(0x100), v43d(0x1)
    0x444: v444 = SLOAD v43b(0x0)
    0x446: v446(0xff) = CONST 
    0x448: v448(0xff00) = MUL v446(0xff), v442(0x100)
    0x449: v449(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v448(0xff00)
    0x44a: v44a = AND v449(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v444
    0x44d: v44d(0x0) = ISZERO v439(0x1)
    0x44e: v44e(0x1) = ISZERO v44d(0x0)
    0x44f: v44f(0x100) = MUL v44e(0x1), v442(0x100)
    0x450: v450 = OR v44f(0x100), v44a
    0x452: SSTORE v43b(0x0), v450
    0x454: RETURNPRIVATE v438arg0

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[]
    =================================
    0x79: STOP 

}

function rouletteOwner()() public {
    Begin block 0x7a
    prev=[], succ=[0x82, 0x86]
    =================================
    0x7b: v7b = CALLVALUE 
    0x7d: v7d = ISZERO v7b
    0x7e: v7e(0x86) = CONST 
    0x81: JUMPI v7e(0x86), v7d

    Begin block 0x82
    prev=[0x7a], succ=[]
    =================================
    0x82: v82(0x0) = CONST 
    0x85: REVERT v82(0x0), v82(0x0)

    Begin block 0x86
    prev=[0x7a], succ=[0x19a]
    =================================
    0x88: v88(0x8f) = CONST 
    0x8b: v8b(0x19a) = CONST 
    0x8e: JUMP v8b(0x19a)

    Begin block 0x19a
    prev=[0x86], succ=[0x8f]
    =================================
    0x19b: v19b(0x0) = CONST 
    0x19d: v19d(0x2) = CONST 
    0x1a0: v1a0 = SLOAD v19b(0x0)
    0x1a2: v1a2(0x100) = CONST 
    0x1a5: v1a5(0x10000) = EXP v1a2(0x100), v19d(0x2)
    0x1a7: v1a7 = DIV v1a0, v1a5(0x10000)
    0x1a8: v1a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bd: v1bd = AND v1a8(0xffffffffffffffffffffffffffffffffffffffff), v1a7
    0x1bf: JUMP v88(0x8f)

    Begin block 0x8f
    prev=[0x19a], succ=[]
    =================================
    0x90: v90(0x40) = CONST 
    0x92: v92 = MLOAD v90(0x40)
    0x95: v95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa: vaa = AND v95(0xffffffffffffffffffffffffffffffffffffffff), v1bd
    0xab: vab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0: vc0 = AND vab(0xffffffffffffffffffffffffffffffffffffffff), vaa
    0xc2: MSTORE v92, vc0
    0xc3: vc3(0x20) = CONST 
    0xc5: vc5 = ADD vc3(0x20), v92
    0xc9: vc9(0x40) = CONST 
    0xcb: vcb = MLOAD vc9(0x40)
    0xce: vce = SUB vc5, vcb
    0xd0: RETURN vcb, vce

}

function result()() public {
    Begin block 0xd1
    prev=[], succ=[0xd9, 0xdd]
    =================================
    0xd2: vd2 = CALLVALUE 
    0xd4: vd4 = ISZERO vd2
    0xd5: vd5(0xdd) = CONST 
    0xd8: JUMPI vd5(0xdd), vd4

    Begin block 0xd9
    prev=[0xd1], succ=[]
    =================================
    0xd9: vd9(0x0) = CONST 
    0xdc: REVERT vd9(0x0), vd9(0x0)

    Begin block 0xdd
    prev=[0xd1], succ=[0x1c0]
    =================================
    0xdf: vdf(0xe6) = CONST 
    0xe2: ve2(0x1c0) = CONST 
    0xe5: JUMP ve2(0x1c0)

    Begin block 0x1c0
    prev=[0xdd], succ=[0xe6]
    =================================
    0x1c1: v1c1(0x0) = CONST 
    0x1c5: v1c5 = SLOAD v1c1(0x0)
    0x1c7: v1c7(0x100) = CONST 
    0x1ca: v1ca(0x1) = EXP v1c7(0x100), v1c1(0x0)
    0x1cc: v1cc = DIV v1c5, v1ca(0x1)
    0x1cd: v1cd(0xff) = CONST 
    0x1cf: v1cf = AND v1cd(0xff), v1cc
    0x1d1: JUMP vdf(0xe6)

    Begin block 0xe6
    prev=[0x1c0], succ=[]
    =================================
    0xe7: ve7(0x40) = CONST 
    0xe9: ve9 = MLOAD ve7(0x40)
    0xec: vec(0xff) = CONST 
    0xee: vee = AND vec(0xff), v1cf
    0xef: vef(0xff) = CONST 
    0xf1: vf1 = AND vef(0xff), vee
    0xf3: MSTORE ve9, vf1
    0xf4: vf4(0x20) = CONST 
    0xf6: vf6 = ADD vf4(0x20), ve9
    0xfa: vfa(0x40) = CONST 
    0xfc: vfc = MLOAD vfa(0x40)
    0xff: vff = SUB vf6, vfc
    0x101: RETURN vfc, vff

}

