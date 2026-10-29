// ---- Gigahorse recovered facts ----
// Contract: b04_contract_186
// Public functions (7):
//   addTime()  [0x8941db65]
//   bid()  [0x1998aeef]
//   endTime()  [0x3197cbb6]
//   fallback()  [0x00000000]
//   latestBidder()  [0x67a884e5]
//   latestWinner()  [0x6ef53e0]
//   owner()  [0x8da5cb5b]
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x11bd4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xd5d4: vd5d4(0x11bd4) = CONST 
    0xd5f4: JUMPI vd5d4(0x11bd4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x125d4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6ef53e0) = CONST 
    0x3c: v3c = EQ v37(0x6ef53e0), v35
    0xdfd4: vdfd4(0x125d4) = CONST 
    0xdff4: JUMPI vdfd4(0x125d4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x12fd4]
    =================================
    0x42: v42(0x1998aeef) = CONST 
    0x47: v47 = EQ v42(0x1998aeef), v35
    0xe9d4: ve9d4(0x12fd4) = CONST 
    0xe9f4: JUMPI ve9d4(0x12fd4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x139d4]
    =================================
    0x4d: v4d(0x3197cbb6) = CONST 
    0x52: v52 = EQ v4d(0x3197cbb6), v35
    0xf3d4: vf3d4(0x139d4) = CONST 
    0xf3f4: JUMPI vf3d4(0x139d4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x143d4]
    =================================
    0x58: v58(0x67a884e5) = CONST 
    0x5d: v5d = EQ v58(0x67a884e5), v35
    0xfdd4: vfdd4(0x143d4) = CONST 
    0xfdf4: JUMPI vfdd4(0x143d4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x14dd4]
    =================================
    0x63: v63(0x8941db65) = CONST 
    0x68: v68 = EQ v63(0x8941db65), v35
    0x107d4: v107d4(0x14dd4) = CONST 
    0x107f4: JUMPI v107d4(0x14dd4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x157d4, 0x11bd4]
    =================================
    0x6e: v6e(0x8da5cb5b) = CONST 
    0x73: v73 = EQ v6e(0x8da5cb5b), v35
    0x111d4: v111d4(0x157d4) = CONST 
    0x111f4: JUMPI v111d4(0x157d4), v73

    Begin block 0x157d4
    prev=[0x6d], succ=[]
    =================================
    0x157f4: v157f4(0x180) = CONST 
    0x15814: CALLPRIVATE v157f4(0x180)

    Begin block 0x11bd4
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x11bf4: v11bf4(0x78) = CONST 
    0x11c14: CALLPRIVATE v11bf4(0x78)

    Begin block 0x14dd4
    prev=[0x62], succ=[]
    =================================
    0x14df4: v14df4(0x157) = CONST 
    0x14e14: CALLPRIVATE v14df4(0x157)

    Begin block 0x143d4
    prev=[0x57], succ=[]
    =================================
    0x143f4: v143f4(0x102) = CONST 
    0x14414: CALLPRIVATE v143f4(0x102)

    Begin block 0x139d4
    prev=[0x4c], succ=[]
    =================================
    0x139f4: v139f4(0xd9) = CONST 
    0x13a14: CALLPRIVATE v139f4(0xd9)

    Begin block 0x12fd4
    prev=[0x41], succ=[]
    =================================
    0x12ff4: v12ff4(0xcf) = CONST 
    0x13014: CALLPRIVATE v12ff4(0xcf)

    Begin block 0x125d4
    prev=[0xd], succ=[]
    =================================
    0x125f4: v125f4(0x7a) = CONST 
    0x12614: CALLPRIVATE v125f4(0x7a)

}

function latestBidder()() public {
    Begin block 0x102
    prev=[], succ=[0x109, 0x10d]
    =================================
    0x103: v103 = CALLVALUE 
    0x104: v104 = ISZERO v103
    0x105: v105(0x10d) = CONST 
    0x108: JUMPI v105(0x10d), v104

    Begin block 0x109
    prev=[0x102], succ=[]
    =================================
    0x109: v109(0x0) = CONST 
    0x10c: REVERT v109(0x0), v109(0x0)

    Begin block 0x10d
    prev=[0x102], succ=[0x617]
    =================================
    0x10e: v10e(0x115) = CONST 
    0x111: v111(0x617) = CONST 
    0x114: JUMP v111(0x617)

    Begin block 0x617
    prev=[0x10d], succ=[0x115]
    =================================
    0x618: v618(0x1) = CONST 
    0x61a: v61a(0x0) = CONST 
    0x61d: v61d = SLOAD v618(0x1)
    0x61f: v61f(0x100) = CONST 
    0x622: v622(0x1) = EXP v61f(0x100), v61a(0x0)
    0x624: v624 = DIV v61d, v622(0x1)
    0x625: v625(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63a: v63a = AND v625(0xffffffffffffffffffffffffffffffffffffffff), v624
    0x63c: JUMP v10e(0x115)

    Begin block 0x115
    prev=[0x617], succ=[]
    =================================
    0x116: v116(0x40) = CONST 
    0x118: v118 = MLOAD v116(0x40)
    0x11b: v11b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130: v130 = AND v11b(0xffffffffffffffffffffffffffffffffffffffff), v63a
    0x131: v131(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146: v146 = AND v131(0xffffffffffffffffffffffffffffffffffffffff), v130
    0x148: MSTORE v118, v146
    0x149: v149(0x20) = CONST 
    0x14b: v14b = ADD v149(0x20), v118
    0x14f: v14f(0x40) = CONST 
    0x151: v151 = MLOAD v14f(0x40)
    0x154: v154 = SUB v14b, v151
    0x156: RETURN v151, v154

}

function addTime()() public {
    Begin block 0x157
    prev=[], succ=[0x15e, 0x162]
    =================================
    0x158: v158 = CALLVALUE 
    0x159: v159 = ISZERO v158
    0x15a: v15a(0x162) = CONST 
    0x15d: JUMPI v15a(0x162), v159

    Begin block 0x15e
    prev=[0x157], succ=[]
    =================================
    0x15e: v15e(0x0) = CONST 
    0x161: REVERT v15e(0x0), v15e(0x0)

    Begin block 0x162
    prev=[0x157], succ=[0x63d]
    =================================
    0x163: v163(0x16a) = CONST 
    0x166: v166(0x63d) = CONST 
    0x169: JUMP v166(0x63d)

    Begin block 0x63d
    prev=[0x162], succ=[0x16a]
    =================================
    0x63e: v63e(0x4) = CONST 
    0x640: v640 = SLOAD v63e(0x4)
    0x642: JUMP v163(0x16a)

    Begin block 0x16a
    prev=[0x63d], succ=[]
    =================================
    0x16b: v16b(0x40) = CONST 
    0x16d: v16d = MLOAD v16b(0x40)
    0x171: MSTORE v16d, v640
    0x172: v172(0x20) = CONST 
    0x174: v174 = ADD v172(0x20), v16d
    0x178: v178(0x40) = CONST 
    0x17a: v17a = MLOAD v178(0x40)
    0x17d: v17d = SUB v174, v17a
    0x17f: RETURN v17a, v17d

}

function owner()() public {
    Begin block 0x180
    prev=[], succ=[0x187, 0x18b]
    =================================
    0x181: v181 = CALLVALUE 
    0x182: v182 = ISZERO v181
    0x183: v183(0x18b) = CONST 
    0x186: JUMPI v183(0x18b), v182

    Begin block 0x187
    prev=[0x180], succ=[]
    =================================
    0x187: v187(0x0) = CONST 
    0x18a: REVERT v187(0x0), v187(0x0)

    Begin block 0x18b
    prev=[0x180], succ=[0x643]
    =================================
    0x18c: v18c(0x193) = CONST 
    0x18f: v18f(0x643) = CONST 
    0x192: JUMP v18f(0x643)

    Begin block 0x643
    prev=[0x18b], succ=[0x193]
    =================================
    0x644: v644(0x0) = CONST 
    0x648: v648 = SLOAD v644(0x0)
    0x64a: v64a(0x100) = CONST 
    0x64d: v64d(0x1) = EXP v64a(0x100), v644(0x0)
    0x64f: v64f = DIV v648, v64d(0x1)
    0x650: v650(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x665: v665 = AND v650(0xffffffffffffffffffffffffffffffffffffffff), v64f
    0x667: JUMP v18c(0x193)

    Begin block 0x193
    prev=[0x643], succ=[]
    =================================
    0x194: v194(0x40) = CONST 
    0x196: v196 = MLOAD v194(0x40)
    0x199: v199(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae: v1ae = AND v199(0xffffffffffffffffffffffffffffffffffffffff), v665
    0x1af: v1af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c4: v1c4 = AND v1af(0xffffffffffffffffffffffffffffffffffffffff), v1ae
    0x1c6: MSTORE v196, v1c4
    0x1c7: v1c7(0x20) = CONST 
    0x1c9: v1c9 = ADD v1c7(0x20), v196
    0x1cd: v1cd(0x40) = CONST 
    0x1cf: v1cf = MLOAD v1cd(0x40)
    0x1d2: v1d2 = SUB v1c9, v1cf
    0x1d4: RETURN v1cf, v1d2

}

function 0x1fb(v1fbarg0) private {
    Begin block 0x1fb
    prev=[], succ=[0x20c, 0x210]
    =================================
    0x1fc: v1fc(0x11c37937e08000) = CONST 
    0x204: v204 = CALLVALUE 
    0x205: v205 = EQ v204, v1fc(0x11c37937e08000)
    0x206: v206 = ISZERO v205
    0x207: v207 = ISZERO v206
    0x208: v208(0x210) = CONST 
    0x20b: JUMPI v208(0x210), v207

    Begin block 0x20c
    prev=[0x1fb], succ=[]
    =================================
    0x20c: v20c(0x0) = CONST 
    0x20f: REVERT v20c(0x0), v20c(0x0)

    Begin block 0x210
    prev=[0x1fb], succ=[0x21c, 0x227]
    =================================
    0x211: v211(0x0) = CONST 
    0x213: v213(0x3) = CONST 
    0x215: v215 = SLOAD v213(0x3)
    0x216: v216 = EQ v215, v211(0x0)
    0x217: v217 = ISZERO v216
    0x218: v218(0x227) = CONST 
    0x21b: JUMPI v218(0x227), v217

    Begin block 0x21c
    prev=[0x210], succ=[0x227]
    =================================
    0x21c: v21c(0x4) = CONST 
    0x21e: v21e = SLOAD v21c(0x4)
    0x21f: v21f = TIMESTAMP 
    0x220: v220 = ADD v21f, v21e
    0x221: v221(0x3) = CONST 
    0x225: SSTORE v221(0x3), v220
    0xd2c: vd2c(0x227) = CONST 
    0xd4c: JUMP vd2c(0x227)

    Begin block 0x227
    prev=[0x210, 0x21c], succ=[0x235, 0x23b]
    =================================
    0x228: v228(0x0) = CONST 
    0x22a: v22a(0x3) = CONST 
    0x22c: v22c = SLOAD v22a(0x3)
    0x22d: v22d = EQ v22c, v228(0x0)
    0x22e: v22e = ISZERO v22d
    0x230: v230 = ISZERO v22e
    0x231: v231(0x23b) = CONST 
    0x234: JUMPI v231(0x23b), v230

    Begin block 0x235
    prev=[0x227], succ=[0x23b]
    =================================
    0x236: v236 = TIMESTAMP 
    0x237: v237(0x3) = CONST 
    0x239: v239 = SLOAD v237(0x3)
    0x23a: v23a = GT v239, v236
    0x172c: v172c(0x23b) = CONST 
    0x174c: JUMP v172c(0x23b)

    Begin block 0x23b
    prev=[0x227, 0x235], succ=[0x241, 0x356]
    =================================
    0x23b_0x0: v23b_0 = PHI v22e, v23a
    0x23c: v23c = ISZERO v23b_0
    0x23d: v23d(0x356) = CONST 
    0x240: JUMPI v23d(0x356), v23c

    Begin block 0x241
    prev=[0x23b], succ=[0x356]
    =================================
    0x241: v241(0xa) = CONST 
    0x243: v243(0x4) = CONST 
    0x245: v245(0x0) = CONST 
    0x249: v249 = SLOAD v243(0x4)
    0x24a: v24a = SUB v249, v241(0xa)
    0x250: SSTORE v243(0x4), v24a
    0x252: v252(0x4) = CONST 
    0x254: v254 = SLOAD v252(0x4)
    0x255: v255 = TIMESTAMP 
    0x256: v256 = ADD v255, v254
    0x257: v257(0x3) = CONST 
    0x25b: SSTORE v257(0x3), v256
    0x25d: v25d = CALLER 
    0x25e: v25e(0x1) = CONST 
    0x260: v260(0x0) = CONST 
    0x262: v262(0x100) = CONST 
    0x265: v265(0x1) = EXP v262(0x100), v260(0x0)
    0x267: v267 = SLOAD v25e(0x1)
    0x269: v269(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27e: v27e(0xffffffffffffffffffffffffffffffffffffffff) = MUL v269(0xffffffffffffffffffffffffffffffffffffffff), v265(0x1)
    0x27f: v27f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v27e(0xffffffffffffffffffffffffffffffffffffffff)
    0x280: v280 = AND v27f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v267
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298: v298 = AND v283(0xffffffffffffffffffffffffffffffffffffffff), v25d
    0x299: v299 = MUL v298, v265(0x1)
    0x29a: v29a = OR v299, v280
    0x29c: SSTORE v25e(0x1), v29a
    0x29e: v29e(0x4dcc013473324698bfbe263facec4ea4b1bc43624236542deabec62c2122b305) = CONST 
    0x2bf: v2bf(0x1) = CONST 
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: v2c4 = SLOAD v2bf(0x1)
    0x2c6: v2c6(0x100) = CONST 
    0x2c9: v2c9(0x1) = EXP v2c6(0x100), v2c1(0x0)
    0x2cb: v2cb = DIV v2c4, v2c9(0x1)
    0x2cc: v2cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e1: v2e1 = AND v2cc(0xffffffffffffffffffffffffffffffffffffffff), v2cb
    0x2e2: v2e2(0x3) = CONST 
    0x2e4: v2e4 = SLOAD v2e2(0x3)
    0x2e5: v2e5(0x4) = CONST 
    0x2e7: v2e7 = SLOAD v2e5(0x4)
    0x2e8: v2e8 = ADDRESS 
    0x2e9: v2e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fe: v2fe = AND v2e9(0xffffffffffffffffffffffffffffffffffffffff), v2e8
    0x2ff: v2ff = BALANCE v2fe
    0x300: v300(0x40) = CONST 
    0x302: v302 = MLOAD v300(0x40)
    0x305: v305(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31a: v31a = AND v305(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0x31b: v31b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x330: v330 = AND v31b(0xffffffffffffffffffffffffffffffffffffffff), v31a
    0x332: MSTORE v302, v330
    0x333: v333(0x20) = CONST 
    0x335: v335 = ADD v333(0x20), v302
    0x338: MSTORE v335, v2e4
    0x339: v339(0x20) = CONST 
    0x33b: v33b = ADD v339(0x20), v335
    0x33e: MSTORE v33b, v2e7
    0x33f: v33f(0x20) = CONST 
    0x341: v341 = ADD v33f(0x20), v33b
    0x344: MSTORE v341, v2ff
    0x345: v345(0x20) = CONST 
    0x347: v347 = ADD v345(0x20), v341
    0x34e: v34e(0x40) = CONST 
    0x350: v350 = MLOAD v34e(0x40)
    0x353: v353 = SUB v347, v350
    0x355: LOG1 v350, v353, v29e(0x4dcc013473324698bfbe263facec4ea4b1bc43624236542deabec62c2122b305)
    0x212c: v212c(0x356) = CONST 
    0x214c: JUMP v212c(0x356)

    Begin block 0x356
    prev=[0x23b, 0x241], succ=[0x362, 0x369]
    =================================
    0x357: v357(0x0) = CONST 
    0x359: v359(0x4) = CONST 
    0x35b: v35b = SLOAD v359(0x4)
    0x35c: v35c = EQ v35b, v357(0x0)
    0x35e: v35e(0x369) = CONST 
    0x361: JUMPI v35e(0x369), v35c

    Begin block 0x362
    prev=[0x356], succ=[0x369]
    =================================
    0x363: v363 = TIMESTAMP 
    0x364: v364(0x3) = CONST 
    0x366: v366 = SLOAD v364(0x3)
    0x367: v367 = GT v366, v363
    0x368: v368 = ISZERO v367
    0x2b2c: v2b2c(0x369) = CONST 
    0x2b4c: JUMP v2b2c(0x369)

    Begin block 0x369
    prev=[0x356, 0x362], succ=[0x36f, 0x6ab8]
    =================================
    0x369_0x0: v369_0 = PHI v35c, v368
    0x36a: v36a = ISZERO v369_0
    0x36b: v36b(0x6ab8) = CONST 
    0x36e: JUMPI v36b(0x6ab8), v36a

    Begin block 0x36f
    prev=[0x369], succ=[0x49c, 0x49d]
    =================================
    0x36f: v36f(0x1) = CONST 
    0x371: v371(0x0) = CONST 
    0x374: v374 = SLOAD v36f(0x1)
    0x376: v376(0x100) = CONST 
    0x379: v379(0x1) = EXP v376(0x100), v371(0x0)
    0x37b: v37b = DIV v374, v379(0x1)
    0x37c: v37c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x391: v391 = AND v37c(0xffffffffffffffffffffffffffffffffffffffff), v37b
    0x392: v392(0x2) = CONST 
    0x394: v394(0x0) = CONST 
    0x396: v396(0x100) = CONST 
    0x399: v399(0x1) = EXP v396(0x100), v394(0x0)
    0x39b: v39b = SLOAD v392(0x2)
    0x39d: v39d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b2: v3b2(0xffffffffffffffffffffffffffffffffffffffff) = MUL v39d(0xffffffffffffffffffffffffffffffffffffffff), v399(0x1)
    0x3b3: v3b3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b4: v3b4 = AND v3b3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v39b
    0x3b7: v3b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3cc: v3cc = AND v3b7(0xffffffffffffffffffffffffffffffffffffffff), v391
    0x3cd: v3cd = MUL v3cc, v399(0x1)
    0x3ce: v3ce = OR v3cd, v3b4
    0x3d0: SSTORE v392(0x2), v3ce
    0x3d2: v3d2(0x1c20) = CONST 
    0x3d5: v3d5(0x4) = CONST 
    0x3d9: SSTORE v3d5(0x4), v3d2(0x1c20)
    0x3db: v3db(0x4) = CONST 
    0x3dd: v3dd = SLOAD v3db(0x4)
    0x3de: v3de = TIMESTAMP 
    0x3df: v3df = ADD v3de, v3dd
    0x3e0: v3e0(0x3) = CONST 
    0x3e4: SSTORE v3e0(0x3), v3df
    0x3e6: v3e6 = CALLER 
    0x3e7: v3e7(0x1) = CONST 
    0x3e9: v3e9(0x0) = CONST 
    0x3eb: v3eb(0x100) = CONST 
    0x3ee: v3ee(0x1) = EXP v3eb(0x100), v3e9(0x0)
    0x3f0: v3f0 = SLOAD v3e7(0x1)
    0x3f2: v3f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x407: v407(0xffffffffffffffffffffffffffffffffffffffff) = MUL v3f2(0xffffffffffffffffffffffffffffffffffffffff), v3ee(0x1)
    0x408: v408(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v407(0xffffffffffffffffffffffffffffffffffffffff)
    0x409: v409 = AND v408(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3f0
    0x40c: v40c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x421: v421 = AND v40c(0xffffffffffffffffffffffffffffffffffffffff), v3e6
    0x422: v422 = MUL v421, v3ee(0x1)
    0x423: v423 = OR v422, v409
    0x425: SSTORE v3e7(0x1), v423
    0x427: v427(0x4dcc013473324698bfbe263facec4ea4b1bc43624236542deabec62c2122b305) = CONST 
    0x448: v448(0x1) = CONST 
    0x44a: v44a(0x0) = CONST 
    0x44d: v44d = SLOAD v448(0x1)
    0x44f: v44f(0x100) = CONST 
    0x452: v452(0x1) = EXP v44f(0x100), v44a(0x0)
    0x454: v454 = DIV v44d, v452(0x1)
    0x455: v455(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x46a: v46a = AND v455(0xffffffffffffffffffffffffffffffffffffffff), v454
    0x46b: v46b(0x3) = CONST 
    0x46d: v46d = SLOAD v46b(0x3)
    0x46e: v46e(0x4) = CONST 
    0x470: v470 = SLOAD v46e(0x4)
    0x471: v471(0x11c37937e08000) = CONST 
    0x479: v479(0x11) = CONST 
    0x47b: v47b(0x14) = CONST 
    0x47d: v47d = ADDRESS 
    0x47e: v47e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x493: v493 = AND v47e(0xffffffffffffffffffffffffffffffffffffffff), v47d
    0x494: v494 = BALANCE v493
    0x496: v496(0x0) = ISZERO v47b(0x14)
    0x497: v497(0x1) = ISZERO v496(0x0)
    0x498: v498(0x49d) = CONST 
    0x49b: JUMPI v498(0x49d), v497(0x1)

    Begin block 0x49c
    prev=[0x36f], succ=[]
    =================================
    0x49c: THROW 

    Begin block 0x49d
    prev=[0x36f], succ=[0x555, 0x556]
    =================================
    0x49e: v49e = DIV v494, v47b(0x14)
    0x49f: v49f = MUL v49e, v479(0x11)
    0x4a0: v4a0 = ADD v49f, v471(0x11c37937e08000)
    0x4a1: v4a1(0x40) = CONST 
    0x4a3: v4a3 = MLOAD v4a1(0x40)
    0x4a6: v4a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bb: v4bb = AND v4a6(0xffffffffffffffffffffffffffffffffffffffff), v46a
    0x4bc: v4bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d1: v4d1 = AND v4bc(0xffffffffffffffffffffffffffffffffffffffff), v4bb
    0x4d3: MSTORE v4a3, v4d1
    0x4d4: v4d4(0x20) = CONST 
    0x4d6: v4d6 = ADD v4d4(0x20), v4a3
    0x4d9: MSTORE v4d6, v46d
    0x4da: v4da(0x20) = CONST 
    0x4dc: v4dc = ADD v4da(0x20), v4d6
    0x4df: MSTORE v4dc, v470
    0x4e0: v4e0(0x20) = CONST 
    0x4e2: v4e2 = ADD v4e0(0x20), v4dc
    0x4e5: MSTORE v4e2, v4a0
    0x4e6: v4e6(0x20) = CONST 
    0x4e8: v4e8 = ADD v4e6(0x20), v4e2
    0x4ef: v4ef(0x40) = CONST 
    0x4f1: v4f1 = MLOAD v4ef(0x40)
    0x4f4: v4f4 = SUB v4e8, v4f1
    0x4f6: LOG1 v4f1, v4f4, v427(0x4dcc013473324698bfbe263facec4ea4b1bc43624236542deabec62c2122b305)
    0x4f7: v4f7(0x0) = CONST 
    0x4fb: v4fb = SLOAD v4f7(0x0)
    0x4fd: v4fd(0x100) = CONST 
    0x500: v500(0x1) = EXP v4fd(0x100), v4f7(0x0)
    0x502: v502 = DIV v4fb, v500(0x1)
    0x503: v503(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x518: v518 = AND v503(0xffffffffffffffffffffffffffffffffffffffff), v502
    0x519: v519(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x52e: v52e = AND v519(0xffffffffffffffffffffffffffffffffffffffff), v518
    0x52f: v52f(0x8fc) = CONST 
    0x532: v532(0x1) = CONST 
    0x534: v534(0x14) = CONST 
    0x536: v536 = ADDRESS 
    0x537: v537(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54c: v54c = AND v537(0xffffffffffffffffffffffffffffffffffffffff), v536
    0x54d: v54d = BALANCE v54c
    0x54f: v54f(0x0) = ISZERO v534(0x14)
    0x550: v550(0x1) = ISZERO v54f(0x0)
    0x551: v551(0x556) = CONST 
    0x554: JUMPI v551(0x556), v550(0x1)

    Begin block 0x555
    prev=[0x49d], succ=[]
    =================================
    0x555: THROW 

    Begin block 0x556
    prev=[0x49d], succ=[0x579, 0x57d]
    =================================
    0x557: v557 = DIV v54d, v534(0x14)
    0x558: v558 = MUL v557, v532(0x1)
    0x55b: v55b = ISZERO v558
    0x55c: v55c = MUL v55b, v52f(0x8fc)
    0x55e: v55e(0x40) = CONST 
    0x560: v560 = MLOAD v55e(0x40)
    0x561: v561(0x0) = CONST 
    0x563: v563(0x40) = CONST 
    0x565: v565 = MLOAD v563(0x40)
    0x568: v568 = SUB v560, v565
    0x56d: v56d = CALL v55c, v52e, v558, v565, v568, v565, v561(0x0)
    0x573: v573 = ISZERO v56d
    0x574: v574 = ISZERO v573
    0x575: v575(0x57d) = CONST 
    0x578: JUMPI v575(0x57d), v574

    Begin block 0x579
    prev=[0x556], succ=[]
    =================================
    0x579: v579(0x0) = CONST 
    0x57c: REVERT v579(0x0), v579(0x0)

    Begin block 0x57d
    prev=[0x556], succ=[0x5e6, 0x5e7]
    =================================
    0x57e: v57e(0x2) = CONST 
    0x580: v580(0x0) = CONST 
    0x583: v583 = SLOAD v57e(0x2)
    0x585: v585(0x100) = CONST 
    0x588: v588(0x1) = EXP v585(0x100), v580(0x0)
    0x58a: v58a = DIV v583, v588(0x1)
    0x58b: v58b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a0: v5a0 = AND v58b(0xffffffffffffffffffffffffffffffffffffffff), v58a
    0x5a1: v5a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b6: v5b6 = AND v5a1(0xffffffffffffffffffffffffffffffffffffffff), v5a0
    0x5b7: v5b7(0x8fc) = CONST 
    0x5ba: v5ba(0x8) = CONST 
    0x5bc: v5bc(0xa) = CONST 
    0x5be: v5be(0x11c37937e08000) = CONST 
    0x5c6: v5c6 = ADDRESS 
    0x5c7: v5c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5dc: v5dc = AND v5c7(0xffffffffffffffffffffffffffffffffffffffff), v5c6
    0x5dd: v5dd = BALANCE v5dc
    0x5de: v5de = SUB v5dd, v5be(0x11c37937e08000)
    0x5e0: v5e0(0x0) = ISZERO v5bc(0xa)
    0x5e1: v5e1(0x1) = ISZERO v5e0(0x0)
    0x5e2: v5e2(0x5e7) = CONST 
    0x5e5: JUMPI v5e2(0x5e7), v5e1(0x1)

    Begin block 0x5e6
    prev=[0x57d], succ=[]
    =================================
    0x5e6: THROW 

    Begin block 0x5e7
    prev=[0x57d], succ=[0x60a, 0x60e]
    =================================
    0x5e8: v5e8 = DIV v5de, v5bc(0xa)
    0x5e9: v5e9 = MUL v5e8, v5ba(0x8)
    0x5ec: v5ec = ISZERO v5e9
    0x5ed: v5ed = MUL v5ec, v5b7(0x8fc)
    0x5ef: v5ef(0x40) = CONST 
    0x5f1: v5f1 = MLOAD v5ef(0x40)
    0x5f2: v5f2(0x0) = CONST 
    0x5f4: v5f4(0x40) = CONST 
    0x5f6: v5f6 = MLOAD v5f4(0x40)
    0x5f9: v5f9 = SUB v5f1, v5f6
    0x5fe: v5fe = CALL v5ed, v5b6, v5e9, v5f6, v5f9, v5f6, v5f2(0x0)
    0x604: v604 = ISZERO v5fe
    0x605: v605 = ISZERO v604
    0x606: v606(0x60e) = CONST 
    0x609: JUMPI v606(0x60e), v605

    Begin block 0x60a
    prev=[0x5e7], succ=[]
    =================================
    0x60a: v60a(0x0) = CONST 
    0x60d: REVERT v60a(0x0), v60a(0x0)

    Begin block 0x60e
    prev=[0x5e7], succ=[0x6ad9]
    =================================
    0x352c: v352c(0x6ad9) = CONST 
    0x354c: JUMP v352c(0x6ad9)

    Begin block 0x6ad9
    prev=[0x60e], succ=[]
    =================================
    0x6ada: RETURNPRIVATE v1fbarg0

    Begin block 0x6ab8
    prev=[0x369], succ=[]
    =================================
    0x6ab9: RETURNPRIVATE v1fbarg0

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[]
    =================================
    0x79: STOP 

}

function latestWinner()() public {
    Begin block 0x7a
    prev=[], succ=[0x81, 0x85]
    =================================
    0x7b: v7b = CALLVALUE 
    0x7c: v7c = ISZERO v7b
    0x7d: v7d(0x85) = CONST 
    0x80: JUMPI v7d(0x85), v7c

    Begin block 0x81
    prev=[0x7a], succ=[]
    =================================
    0x81: v81(0x0) = CONST 
    0x84: REVERT v81(0x0), v81(0x0)

    Begin block 0x85
    prev=[0x7a], succ=[0x1d5]
    =================================
    0x86: v86(0x8d) = CONST 
    0x89: v89(0x1d5) = CONST 
    0x8c: JUMP v89(0x1d5)

    Begin block 0x1d5
    prev=[0x85], succ=[0x8d]
    =================================
    0x1d6: v1d6(0x2) = CONST 
    0x1d8: v1d8(0x0) = CONST 
    0x1db: v1db = SLOAD v1d6(0x2)
    0x1dd: v1dd(0x100) = CONST 
    0x1e0: v1e0(0x1) = EXP v1dd(0x100), v1d8(0x0)
    0x1e2: v1e2 = DIV v1db, v1e0(0x1)
    0x1e3: v1e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f8: v1f8 = AND v1e3(0xffffffffffffffffffffffffffffffffffffffff), v1e2
    0x1fa: JUMP v86(0x8d)

    Begin block 0x8d
    prev=[0x1d5], succ=[]
    =================================
    0x8e: v8e(0x40) = CONST 
    0x90: v90 = MLOAD v8e(0x40)
    0x93: v93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8: va8 = AND v93(0xffffffffffffffffffffffffffffffffffffffff), v1f8
    0xa9: va9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe: vbe = AND va9(0xffffffffffffffffffffffffffffffffffffffff), va8
    0xc0: MSTORE v90, vbe
    0xc1: vc1(0x20) = CONST 
    0xc3: vc3 = ADD vc1(0x20), v90
    0xc7: vc7(0x40) = CONST 
    0xc9: vc9 = MLOAD vc7(0x40)
    0xcc: vcc = SUB vc3, vc9
    0xce: RETURN vc9, vcc

}

function bid()() public {
    Begin block 0xcf
    prev=[], succ=[0xd7]
    =================================
    0xd0: vd0(0xd7) = CONST 
    0xd3: vd3(0x1fb) = CONST 
    0xd6: CALLPRIVATE vd3(0x1fb), vd0(0xd7)

    Begin block 0xd7
    prev=[0xcf], succ=[]
    =================================
    0xd8: STOP 

}

function endTime()() public {
    Begin block 0xd9
    prev=[], succ=[0xe0, 0xe4]
    =================================
    0xda: vda = CALLVALUE 
    0xdb: vdb = ISZERO vda
    0xdc: vdc(0xe4) = CONST 
    0xdf: JUMPI vdc(0xe4), vdb

    Begin block 0xe0
    prev=[0xd9], succ=[]
    =================================
    0xe0: ve0(0x0) = CONST 
    0xe3: REVERT ve0(0x0), ve0(0x0)

    Begin block 0xe4
    prev=[0xd9], succ=[0x611]
    =================================
    0xe5: ve5(0xec) = CONST 
    0xe8: ve8(0x611) = CONST 
    0xeb: JUMP ve8(0x611)

    Begin block 0x611
    prev=[0xe4], succ=[0xec]
    =================================
    0x612: v612(0x3) = CONST 
    0x614: v614 = SLOAD v612(0x3)
    0x616: JUMP ve5(0xec)

    Begin block 0xec
    prev=[0x611], succ=[]
    =================================
    0xed: ved(0x40) = CONST 
    0xef: vef = MLOAD ved(0x40)
    0xf3: MSTORE vef, v614
    0xf4: vf4(0x20) = CONST 
    0xf6: vf6 = ADD vf4(0x20), vef
    0xfa: vfa(0x40) = CONST 
    0xfc: vfc = MLOAD vfa(0x40)
    0xff: vff = SUB vf6, vfc
    0x101: RETURN vfc, vff

}

