// ---- Gigahorse recovered facts ----
// Contract: b05_contract_044
// Public functions (8):
//   auctionEnd()  [0x2a24f46c]
//   auctionStart()  [0x4f245ef7]
//   beneficiary()  [0x38af3eed]
//   bid()  [0x1998aeef]
//   biddingTime()  [0xd074a38d]
//   highestBid()  [0xd57bde79]
//   highestBidder()  [0x91f90157]
//   withdraw()  [0x3ccfd60b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x8c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x8c) = CONST 
    0xa: JUMPI v7(0x8c), v6

    Begin block 0xb
    prev=[0x0], succ=[0x3f, 0x2362e]
    =================================
    0xb: vb(0x0) = CONST 
    0xd: vd = CALLDATALOAD vb(0x0)
    0xe: ve(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d: v2d = DIV vd, ve(0x100000000000000000000000000000000000000000000000000000000)
    0x2e: v2e(0xffffffff) = CONST 
    0x33: v33 = AND v2e(0xffffffff), v2d
    0x35: v35(0x1998aeef) = CONST 
    0x3a: v3a = EQ v35(0x1998aeef), v33
    0x1e62e: v1e62e(0x2362e) = CONST 
    0x1e64e: JUMPI v1e62e(0x2362e), v3a

    Begin block 0x3f
    prev=[0xb], succ=[0x4a, 0x2402e]
    =================================
    0x40: v40(0x2a24f46c) = CONST 
    0x45: v45 = EQ v40(0x2a24f46c), v33
    0x1f02e: v1f02e(0x2402e) = CONST 
    0x1f04e: JUMPI v1f02e(0x2402e), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x24a2e]
    =================================
    0x4b: v4b(0x38af3eed) = CONST 
    0x50: v50 = EQ v4b(0x38af3eed), v33
    0x1fa2e: v1fa2e(0x24a2e) = CONST 
    0x1fa4e: JUMPI v1fa2e(0x24a2e), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x2542e]
    =================================
    0x56: v56(0x3ccfd60b) = CONST 
    0x5b: v5b = EQ v56(0x3ccfd60b), v33
    0x2042e: v2042e(0x2542e) = CONST 
    0x2044e: JUMPI v2042e(0x2542e), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x25e2e]
    =================================
    0x61: v61(0x4f245ef7) = CONST 
    0x66: v66 = EQ v61(0x4f245ef7), v33
    0x20e2e: v20e2e(0x25e2e) = CONST 
    0x20e4e: JUMPI v20e2e(0x25e2e), v66

    Begin block 0x6b
    prev=[0x60], succ=[0x76, 0x2682e]
    =================================
    0x6c: v6c(0x91f90157) = CONST 
    0x71: v71 = EQ v6c(0x91f90157), v33
    0x2182e: v2182e(0x2682e) = CONST 
    0x2184e: JUMPI v2182e(0x2682e), v71

    Begin block 0x76
    prev=[0x6b], succ=[0x81, 0x2722e]
    =================================
    0x77: v77(0xd074a38d) = CONST 
    0x7c: v7c = EQ v77(0xd074a38d), v33
    0x2222e: v2222e(0x2722e) = CONST 
    0x2224e: JUMPI v2222e(0x2722e), v7c

    Begin block 0x81
    prev=[0x76], succ=[0x8c, 0x27c2e]
    =================================
    0x82: v82(0xd57bde79) = CONST 
    0x87: v87 = EQ v82(0xd57bde79), v33
    0x22c2e: v22c2e(0x27c2e) = CONST 
    0x22c4e: JUMPI v22c2e(0x27c2e), v87

    Begin block 0x8c
    prev=[0x0, 0x81], succ=[]
    =================================
    0x8d: v8d(0x0) = CONST 
    0x90: REVERT v8d(0x0), v8d(0x0)

    Begin block 0x27c2e
    prev=[0x81], succ=[]
    =================================
    0x27c4e: v27c4e(0x1d9) = CONST 
    0x27c6e: CALLPRIVATE v27c4e(0x1d9)

    Begin block 0x2722e
    prev=[0x76], succ=[]
    =================================
    0x2724e: v2724e(0x1b0) = CONST 
    0x2726e: CALLPRIVATE v2724e(0x1b0)

    Begin block 0x2682e
    prev=[0x6b], succ=[]
    =================================
    0x2684e: v2684e(0x15b) = CONST 
    0x2686e: CALLPRIVATE v2684e(0x15b)

    Begin block 0x25e2e
    prev=[0x60], succ=[]
    =================================
    0x25e4e: v25e4e(0x132) = CONST 
    0x25e6e: CALLPRIVATE v25e4e(0x132)

    Begin block 0x2542e
    prev=[0x55], succ=[]
    =================================
    0x2544e: v2544e(0x105) = CONST 
    0x2546e: CALLPRIVATE v2544e(0x105)

    Begin block 0x24a2e
    prev=[0x4a], succ=[]
    =================================
    0x24a4e: v24a4e(0xb0) = CONST 
    0x24a6e: CALLPRIVATE v24a4e(0xb0)

    Begin block 0x2402e
    prev=[0x3f], succ=[]
    =================================
    0x2404e: v2404e(0x9b) = CONST 
    0x2406e: CALLPRIVATE v2404e(0x9b)

    Begin block 0x2362e
    prev=[0xb], succ=[]
    =================================
    0x2364e: v2364e(0x91) = CONST 
    0x2366e: CALLPRIVATE v2364e(0x91)

}

function withdraw()() public {
    Begin block 0x105
    prev=[], succ=[0x10c, 0x110]
    =================================
    0x106: v106 = CALLVALUE 
    0x107: v107 = ISZERO v106
    0x108: v108(0x110) = CONST 
    0x10b: JUMPI v108(0x110), v107

    Begin block 0x10c
    prev=[0x105], succ=[]
    =================================
    0x10c: v10c(0x0) = CONST 
    0x10f: REVERT v10c(0x0), v10c(0x0)

    Begin block 0x110
    prev=[0x105], succ=[0x118]
    =================================
    0x111: v111(0x118) = CONST 
    0x114: v114(0x4f7) = CONST 
    0x117: v117_0 = CALLPRIVATE v114(0x4f7), v111(0x118)

    Begin block 0x118
    prev=[0x110], succ=[]
    =================================
    0x119: v119(0x40) = CONST 
    0x11b: v11b = MLOAD v119(0x40)
    0x11e: v11e = ISZERO v117_0
    0x11f: v11f = ISZERO v11e
    0x120: v120 = ISZERO v11f
    0x121: v121 = ISZERO v120
    0x123: MSTORE v11b, v121
    0x124: v124(0x20) = CONST 
    0x126: v126 = ADD v124(0x20), v11b
    0x12a: v12a(0x40) = CONST 
    0x12c: v12c = MLOAD v12a(0x40)
    0x12f: v12f = SUB v126, v12c
    0x131: RETURN v12c, v12f

}

function auctionStart()() public {
    Begin block 0x132
    prev=[], succ=[0x139, 0x13d]
    =================================
    0x133: v133 = CALLVALUE 
    0x134: v134 = ISZERO v133
    0x135: v135(0x13d) = CONST 
    0x138: JUMPI v135(0x13d), v134

    Begin block 0x139
    prev=[0x132], succ=[]
    =================================
    0x139: v139(0x0) = CONST 
    0x13c: REVERT v139(0x0), v139(0x0)

    Begin block 0x13d
    prev=[0x132], succ=[0x61c]
    =================================
    0x13e: v13e(0x145) = CONST 
    0x141: v141(0x61c) = CONST 
    0x144: JUMP v141(0x61c)

    Begin block 0x61c
    prev=[0x13d], succ=[0x145]
    =================================
    0x61d: v61d(0x1) = CONST 
    0x61f: v61f = SLOAD v61d(0x1)
    0x621: JUMP v13e(0x145)

    Begin block 0x145
    prev=[0x61c], succ=[]
    =================================
    0x146: v146(0x40) = CONST 
    0x148: v148 = MLOAD v146(0x40)
    0x14c: MSTORE v148, v61f
    0x14d: v14d(0x20) = CONST 
    0x14f: v14f = ADD v14d(0x20), v148
    0x153: v153(0x40) = CONST 
    0x155: v155 = MLOAD v153(0x40)
    0x158: v158 = SUB v14f, v155
    0x15a: RETURN v155, v158

}

function highestBidder()() public {
    Begin block 0x15b
    prev=[], succ=[0x162, 0x166]
    =================================
    0x15c: v15c = CALLVALUE 
    0x15d: v15d = ISZERO v15c
    0x15e: v15e(0x166) = CONST 
    0x161: JUMPI v15e(0x166), v15d

    Begin block 0x162
    prev=[0x15b], succ=[]
    =================================
    0x162: v162(0x0) = CONST 
    0x165: REVERT v162(0x0), v162(0x0)

    Begin block 0x166
    prev=[0x15b], succ=[0x622]
    =================================
    0x167: v167(0x16e) = CONST 
    0x16a: v16a(0x622) = CONST 
    0x16d: JUMP v16a(0x622)

    Begin block 0x622
    prev=[0x166], succ=[0x16e]
    =================================
    0x623: v623(0x3) = CONST 
    0x625: v625(0x0) = CONST 
    0x628: v628 = SLOAD v623(0x3)
    0x62a: v62a(0x100) = CONST 
    0x62d: v62d(0x1) = EXP v62a(0x100), v625(0x0)
    0x62f: v62f = DIV v628, v62d(0x1)
    0x630: v630(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x645: v645 = AND v630(0xffffffffffffffffffffffffffffffffffffffff), v62f
    0x647: JUMP v167(0x16e)

    Begin block 0x16e
    prev=[0x622], succ=[]
    =================================
    0x16f: v16f(0x40) = CONST 
    0x171: v171 = MLOAD v16f(0x40)
    0x174: v174(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x189: v189 = AND v174(0xffffffffffffffffffffffffffffffffffffffff), v645
    0x18a: v18a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f: v19f = AND v18a(0xffffffffffffffffffffffffffffffffffffffff), v189
    0x1a1: MSTORE v171, v19f
    0x1a2: v1a2(0x20) = CONST 
    0x1a4: v1a4 = ADD v1a2(0x20), v171
    0x1a8: v1a8(0x40) = CONST 
    0x1aa: v1aa = MLOAD v1a8(0x40)
    0x1ad: v1ad = SUB v1a4, v1aa
    0x1af: RETURN v1aa, v1ad

}

function biddingTime()() public {
    Begin block 0x1b0
    prev=[], succ=[0x1b7, 0x1bb]
    =================================
    0x1b1: v1b1 = CALLVALUE 
    0x1b2: v1b2 = ISZERO v1b1
    0x1b3: v1b3(0x1bb) = CONST 
    0x1b6: JUMPI v1b3(0x1bb), v1b2

    Begin block 0x1b7
    prev=[0x1b0], succ=[]
    =================================
    0x1b7: v1b7(0x0) = CONST 
    0x1ba: REVERT v1b7(0x0), v1b7(0x0)

    Begin block 0x1bb
    prev=[0x1b0], succ=[0x648]
    =================================
    0x1bc: v1bc(0x1c3) = CONST 
    0x1bf: v1bf(0x648) = CONST 
    0x1c2: JUMP v1bf(0x648)

    Begin block 0x648
    prev=[0x1bb], succ=[0x1c3]
    =================================
    0x649: v649(0x2) = CONST 
    0x64b: v64b = SLOAD v649(0x2)
    0x64d: JUMP v1bc(0x1c3)

    Begin block 0x1c3
    prev=[0x648], succ=[]
    =================================
    0x1c4: v1c4(0x40) = CONST 
    0x1c6: v1c6 = MLOAD v1c4(0x40)
    0x1ca: MSTORE v1c6, v64b
    0x1cb: v1cb(0x20) = CONST 
    0x1cd: v1cd = ADD v1cb(0x20), v1c6
    0x1d1: v1d1(0x40) = CONST 
    0x1d3: v1d3 = MLOAD v1d1(0x40)
    0x1d6: v1d6 = SUB v1cd, v1d3
    0x1d8: RETURN v1d3, v1d6

}

function highestBid()() public {
    Begin block 0x1d9
    prev=[], succ=[0x1e0, 0x1e4]
    =================================
    0x1da: v1da = CALLVALUE 
    0x1db: v1db = ISZERO v1da
    0x1dc: v1dc(0x1e4) = CONST 
    0x1df: JUMPI v1dc(0x1e4), v1db

    Begin block 0x1e0
    prev=[0x1d9], succ=[]
    =================================
    0x1e0: v1e0(0x0) = CONST 
    0x1e3: REVERT v1e0(0x0), v1e0(0x0)

    Begin block 0x1e4
    prev=[0x1d9], succ=[0x64e]
    =================================
    0x1e5: v1e5(0x1ec) = CONST 
    0x1e8: v1e8(0x64e) = CONST 
    0x1eb: JUMP v1e8(0x64e)

    Begin block 0x64e
    prev=[0x1e4], succ=[0x1ec]
    =================================
    0x64f: v64f(0x4) = CONST 
    0x651: v651 = SLOAD v64f(0x4)
    0x653: JUMP v1e5(0x1ec)

    Begin block 0x1ec
    prev=[0x64e], succ=[]
    =================================
    0x1ed: v1ed(0x40) = CONST 
    0x1ef: v1ef = MLOAD v1ed(0x40)
    0x1f3: MSTORE v1ef, v651
    0x1f4: v1f4(0x20) = CONST 
    0x1f6: v1f6 = ADD v1f4(0x20), v1ef
    0x1fa: v1fa(0x40) = CONST 
    0x1fc: v1fc = MLOAD v1fa(0x40)
    0x1ff: v1ff = SUB v1f6, v1fc
    0x201: RETURN v1fc, v1ff

}

function 0x202(v202arg0) private {
    Begin block 0x202
    prev=[], succ=[0x213, 0x217]
    =================================
    0x203: v203(0x2) = CONST 
    0x205: v205 = SLOAD v203(0x2)
    0x206: v206(0x1) = CONST 
    0x208: v208 = SLOAD v206(0x1)
    0x209: v209 = ADD v208, v205
    0x20a: v20a = TIMESTAMP 
    0x20b: v20b = GT v20a, v209
    0x20c: v20c = ISZERO v20b
    0x20d: v20d = ISZERO v20c
    0x20e: v20e = ISZERO v20d
    0x20f: v20f(0x217) = CONST 
    0x212: JUMPI v20f(0x217), v20e

    Begin block 0x213
    prev=[0x202], succ=[]
    =================================
    0x213: v213(0x0) = CONST 
    0x216: REVERT v213(0x0), v213(0x0)

    Begin block 0x217
    prev=[0x202], succ=[0x223, 0x227]
    =================================
    0x218: v218(0x4) = CONST 
    0x21a: v21a = SLOAD v218(0x4)
    0x21b: v21b = CALLVALUE 
    0x21c: v21c = GT v21b, v21a
    0x21d: v21d = ISZERO v21c
    0x21e: v21e = ISZERO v21d
    0x21f: v21f(0x227) = CONST 
    0x222: JUMPI v21f(0x227), v21e

    Begin block 0x223
    prev=[0x217], succ=[]
    =================================
    0x223: v223(0x0) = CONST 
    0x226: REVERT v223(0x0), v223(0x0)

    Begin block 0x227
    prev=[0x217], succ=[0x26a, 0x6a9c]
    =================================
    0x228: v228(0x0) = CONST 
    0x22a: v22a(0x3) = CONST 
    0x22c: v22c(0x0) = CONST 
    0x22f: v22f = SLOAD v22a(0x3)
    0x231: v231(0x100) = CONST 
    0x234: v234(0x1) = EXP v231(0x100), v22c(0x0)
    0x236: v236 = DIV v22f, v234(0x1)
    0x237: v237(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24c: v24c = AND v237(0xffffffffffffffffffffffffffffffffffffffff), v236
    0x24d: v24d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x262: v262 = AND v24d(0xffffffffffffffffffffffffffffffffffffffff), v24c
    0x263: v263 = EQ v262, v228(0x0)
    0x264: v264 = ISZERO v263
    0x265: v265 = ISZERO v264
    0x266: v266(0x6a9c) = CONST 
    0x269: JUMPI v266(0x6a9c), v265

    Begin block 0x26a
    prev=[0x227], succ=[0xaeae]
    =================================
    0x26a: v26a(0x4) = CONST 
    0x26c: v26c = SLOAD v26a(0x4)
    0x26d: v26d(0x5) = CONST 
    0x26f: v26f(0x0) = CONST 
    0x271: v271(0x3) = CONST 
    0x273: v273(0x0) = CONST 
    0x276: v276 = SLOAD v271(0x3)
    0x278: v278(0x100) = CONST 
    0x27b: v27b(0x1) = EXP v278(0x100), v273(0x0)
    0x27d: v27d = DIV v276, v27b(0x1)
    0x27e: v27e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x293: v293 = AND v27e(0xffffffffffffffffffffffffffffffffffffffff), v27d
    0x294: v294(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a9: v2a9 = AND v294(0xffffffffffffffffffffffffffffffffffffffff), v293
    0x2aa: v2aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bf: v2bf = AND v2aa(0xffffffffffffffffffffffffffffffffffffffff), v2a9
    0x2c1: MSTORE v26f(0x0), v2bf
    0x2c2: v2c2(0x20) = CONST 
    0x2c4: v2c4(0x20) = ADD v2c2(0x20), v26f(0x0)
    0x2c7: MSTORE v2c4(0x20), v26d(0x5)
    0x2c8: v2c8(0x20) = CONST 
    0x2ca: v2ca(0x40) = ADD v2c8(0x20), v2c4(0x20)
    0x2cb: v2cb(0x0) = CONST 
    0x2cd: v2cd = SHA3 v2cb(0x0), v2ca(0x40)
    0x2ce: v2ce(0x0) = CONST 
    0x2d2: v2d2 = SLOAD v2cd
    0x2d3: v2d3 = ADD v2d2, v26c
    0x2d9: SSTORE v2cd, v2d3
    0xd1e: vd1e(0xaeae) = CONST 
    0xd3e: JUMP vd1e(0xaeae)

    Begin block 0xaeae
    prev=[0x26a], succ=[0xf306]
    =================================
    0xaeaf: vaeaf = CALLER 
    0xaeb0: vaeb0(0x3) = CONST 
    0xaeb2: vaeb2(0x0) = CONST 
    0xaeb4: vaeb4(0x100) = CONST 
    0xaeb7: vaeb7(0x1) = EXP vaeb4(0x100), vaeb2(0x0)
    0xaeb9: vaeb9 = SLOAD vaeb0(0x3)
    0xaebb: vaebb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaed0: vaed0(0xffffffffffffffffffffffffffffffffffffffff) = MUL vaebb(0xffffffffffffffffffffffffffffffffffffffff), vaeb7(0x1)
    0xaed1: vaed1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaed0(0xffffffffffffffffffffffffffffffffffffffff)
    0xaed2: vaed2 = AND vaed1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaeb9
    0xaed5: vaed5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaeea: vaeea = AND vaed5(0xffffffffffffffffffffffffffffffffffffffff), vaeaf
    0xaeeb: vaeeb = MUL vaeea, vaeb7(0x1)
    0xaeec: vaeec = OR vaeeb, vaed2
    0xaeee: SSTORE vaeb0(0x3), vaeec
    0xaef0: vaef0 = CALLVALUE 
    0xaef1: vaef1(0x4) = CONST 
    0xaef5: SSTORE vaef1(0x4), vaef0
    0xaef7: vaef7(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300) = CONST 
    0xaf18: vaf18 = CALLER 
    0xaf19: vaf19 = CALLVALUE 
    0xaf1a: vaf1a(0x40) = CONST 
    0xaf1c: vaf1c = MLOAD vaf1a(0x40)
    0xaf1f: vaf1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf34: vaf34 = AND vaf1f(0xffffffffffffffffffffffffffffffffffffffff), vaf18
    0xaf35: vaf35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf4a: vaf4a = AND vaf35(0xffffffffffffffffffffffffffffffffffffffff), vaf34
    0xaf4c: MSTORE vaf1c, vaf4a
    0xaf4d: vaf4d(0x20) = CONST 
    0xaf4f: vaf4f = ADD vaf4d(0x20), vaf1c
    0xaf52: MSTORE vaf4f, vaf19
    0xaf53: vaf53(0x20) = CONST 
    0xaf55: vaf55 = ADD vaf53(0x20), vaf4f
    0xaf5a: vaf5a(0x40) = CONST 
    0xaf5c: vaf5c = MLOAD vaf5a(0x40)
    0xaf5f: vaf5f = SUB vaf55, vaf5c
    0xaf61: LOG1 vaf5c, vaf5f, vaef7(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300)
    0xc2f1: vc2f1(0xf306) = CONST 
    0xc311: JUMP vc2f1(0xf306)

    Begin block 0xf306
    prev=[0xaeae], succ=[]
    =================================
    0xf307: RETURNPRIVATE v202arg0

    Begin block 0x6a9c
    prev=[0x227], succ=[0xf2c2]
    =================================
    0x6a9d: v6a9d = CALLER 
    0x6a9e: v6a9e(0x3) = CONST 
    0x6aa0: v6aa0(0x0) = CONST 
    0x6aa2: v6aa2(0x100) = CONST 
    0x6aa5: v6aa5(0x1) = EXP v6aa2(0x100), v6aa0(0x0)
    0x6aa7: v6aa7 = SLOAD v6a9e(0x3)
    0x6aa9: v6aa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6abe: v6abe(0xffffffffffffffffffffffffffffffffffffffff) = MUL v6aa9(0xffffffffffffffffffffffffffffffffffffffff), v6aa5(0x1)
    0x6abf: v6abf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v6abe(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ac0: v6ac0 = AND v6abf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v6aa7
    0x6ac3: v6ac3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ad8: v6ad8 = AND v6ac3(0xffffffffffffffffffffffffffffffffffffffff), v6a9d
    0x6ad9: v6ad9 = MUL v6ad8, v6aa5(0x1)
    0x6ada: v6ada = OR v6ad9, v6ac0
    0x6adc: SSTORE v6a9e(0x3), v6ada
    0x6ade: v6ade = CALLVALUE 
    0x6adf: v6adf(0x4) = CONST 
    0x6ae3: SSTORE v6adf(0x4), v6ade
    0x6ae5: v6ae5(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300) = CONST 
    0x6b06: v6b06 = CALLER 
    0x6b07: v6b07 = CALLVALUE 
    0x6b08: v6b08(0x40) = CONST 
    0x6b0a: v6b0a = MLOAD v6b08(0x40)
    0x6b0d: v6b0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b22: v6b22 = AND v6b0d(0xffffffffffffffffffffffffffffffffffffffff), v6b06
    0x6b23: v6b23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b38: v6b38 = AND v6b23(0xffffffffffffffffffffffffffffffffffffffff), v6b22
    0x6b3a: MSTORE v6b0a, v6b38
    0x6b3b: v6b3b(0x20) = CONST 
    0x6b3d: v6b3d = ADD v6b3b(0x20), v6b0a
    0x6b40: MSTORE v6b3d, v6b07
    0x6b41: v6b41(0x20) = CONST 
    0x6b43: v6b43 = ADD v6b41(0x20), v6b3d
    0x6b48: v6b48(0x40) = CONST 
    0x6b4a: v6b4a = MLOAD v6b48(0x40)
    0x6b4d: v6b4d = SUB v6b43, v6b4a
    0x6b4f: LOG1 v6b4a, v6b4d, v6ae5(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300)
    0x7edf: v7edf(0xf2c2) = CONST 
    0x7eff: JUMP v7edf(0xf2c2)

    Begin block 0xf2c2
    prev=[0x6a9c], succ=[]
    =================================
    0xf2c3: RETURNPRIVATE v202arg0

}

function 0x391(v391arg0) private {
    Begin block 0x391
    prev=[], succ=[0x3a2, 0x3a6]
    =================================
    0x392: v392(0x2) = CONST 
    0x394: v394 = SLOAD v392(0x2)
    0x395: v395(0x1) = CONST 
    0x397: v397 = SLOAD v395(0x1)
    0x398: v398 = ADD v397, v394
    0x399: v399 = TIMESTAMP 
    0x39a: v39a = LT v399, v398
    0x39b: v39b = ISZERO v39a
    0x39c: v39c = ISZERO v39b
    0x39d: v39d = ISZERO v39c
    0x39e: v39e(0x3a6) = CONST 
    0x3a1: JUMPI v39e(0x3a6), v39d

    Begin block 0x3a2
    prev=[0x391], succ=[]
    =================================
    0x3a2: v3a2(0x0) = CONST 
    0x3a5: REVERT v3a2(0x0), v3a2(0x0)

    Begin block 0x3a6
    prev=[0x391], succ=[0x3be, 0x3c2]
    =================================
    0x3a7: v3a7(0x6) = CONST 
    0x3a9: v3a9(0x0) = CONST 
    0x3ac: v3ac = SLOAD v3a7(0x6)
    0x3ae: v3ae(0x100) = CONST 
    0x3b1: v3b1(0x1) = EXP v3ae(0x100), v3a9(0x0)
    0x3b3: v3b3 = DIV v3ac, v3b1(0x1)
    0x3b4: v3b4(0xff) = CONST 
    0x3b6: v3b6 = AND v3b4(0xff), v3b3
    0x3b7: v3b7 = ISZERO v3b6
    0x3b8: v3b8 = ISZERO v3b7
    0x3b9: v3b9 = ISZERO v3b8
    0x3ba: v3ba(0x3c2) = CONST 
    0x3bd: JUMPI v3ba(0x3c2), v3b9

    Begin block 0x3be
    prev=[0x3a6], succ=[]
    =================================
    0x3be: v3be(0x0) = CONST 
    0x3c1: REVERT v3be(0x0), v3be(0x0)

    Begin block 0x3c2
    prev=[0x3a6], succ=[0x4cb, 0x4cf]
    =================================
    0x3c3: v3c3(0x1) = CONST 
    0x3c5: v3c5(0x6) = CONST 
    0x3c7: v3c7(0x0) = CONST 
    0x3c9: v3c9(0x100) = CONST 
    0x3cc: v3cc(0x1) = EXP v3c9(0x100), v3c7(0x0)
    0x3ce: v3ce = SLOAD v3c5(0x6)
    0x3d0: v3d0(0xff) = CONST 
    0x3d2: v3d2(0xff) = MUL v3d0(0xff), v3cc(0x1)
    0x3d3: v3d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3d2(0xff)
    0x3d4: v3d4 = AND v3d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3ce
    0x3d7: v3d7(0x0) = ISZERO v3c3(0x1)
    0x3d8: v3d8(0x1) = ISZERO v3d7(0x0)
    0x3d9: v3d9(0x1) = MUL v3d8(0x1), v3cc(0x1)
    0x3da: v3da = OR v3d9(0x1), v3d4
    0x3dc: SSTORE v3c5(0x6), v3da
    0x3de: v3de(0xdaec4582d5d9595688c8c98545fdd1c696d41c6aeaeb636737e84ed2f5c00eda) = CONST 
    0x3ff: v3ff(0x3) = CONST 
    0x401: v401(0x0) = CONST 
    0x404: v404 = SLOAD v3ff(0x3)
    0x406: v406(0x100) = CONST 
    0x409: v409(0x1) = EXP v406(0x100), v401(0x0)
    0x40b: v40b = DIV v404, v409(0x1)
    0x40c: v40c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x421: v421 = AND v40c(0xffffffffffffffffffffffffffffffffffffffff), v40b
    0x422: v422(0x4) = CONST 
    0x424: v424 = SLOAD v422(0x4)
    0x425: v425(0x40) = CONST 
    0x427: v427 = MLOAD v425(0x40)
    0x42a: v42a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43f: v43f = AND v42a(0xffffffffffffffffffffffffffffffffffffffff), v421
    0x440: v440(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x455: v455 = AND v440(0xffffffffffffffffffffffffffffffffffffffff), v43f
    0x457: MSTORE v427, v455
    0x458: v458(0x20) = CONST 
    0x45a: v45a = ADD v458(0x20), v427
    0x45d: MSTORE v45a, v424
    0x45e: v45e(0x20) = CONST 
    0x460: v460 = ADD v45e(0x20), v45a
    0x465: v465(0x40) = CONST 
    0x467: v467 = MLOAD v465(0x40)
    0x46a: v46a = SUB v460, v467
    0x46c: LOG1 v467, v46a, v3de(0xdaec4582d5d9595688c8c98545fdd1c696d41c6aeaeb636737e84ed2f5c00eda)
    0x46d: v46d(0x0) = CONST 
    0x471: v471 = SLOAD v46d(0x0)
    0x473: v473(0x100) = CONST 
    0x476: v476(0x1) = EXP v473(0x100), v46d(0x0)
    0x478: v478 = DIV v471, v476(0x1)
    0x479: v479(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48e: v48e = AND v479(0xffffffffffffffffffffffffffffffffffffffff), v478
    0x48f: v48f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a4: v4a4 = AND v48f(0xffffffffffffffffffffffffffffffffffffffff), v48e
    0x4a5: v4a5(0x8fc) = CONST 
    0x4a8: v4a8(0x4) = CONST 
    0x4aa: v4aa = SLOAD v4a8(0x4)
    0x4ad: v4ad = ISZERO v4aa
    0x4ae: v4ae = MUL v4ad, v4a5(0x8fc)
    0x4b0: v4b0(0x40) = CONST 
    0x4b2: v4b2 = MLOAD v4b0(0x40)
    0x4b3: v4b3(0x0) = CONST 
    0x4b5: v4b5(0x40) = CONST 
    0x4b7: v4b7 = MLOAD v4b5(0x40)
    0x4ba: v4ba = SUB v4b2, v4b7
    0x4bf: v4bf = CALL v4ae, v4a4, v4aa, v4b7, v4ba, v4b7, v4b3(0x0)
    0x4c5: v4c5 = ISZERO v4bf
    0x4c6: v4c6 = ISZERO v4c5
    0x4c7: v4c7(0x4cf) = CONST 
    0x4ca: JUMPI v4c7(0x4cf), v4c6

    Begin block 0x4cb
    prev=[0x3c2], succ=[]
    =================================
    0x4cb: v4cb(0x0) = CONST 
    0x4ce: REVERT v4cb(0x0), v4cb(0x0)

    Begin block 0x4cf
    prev=[0x3c2], succ=[0x4d0]
    =================================
    0x211e: v211e(0x4d0) = CONST 
    0x213e: JUMP v211e(0x4d0)

    Begin block 0x4d0
    prev=[0x4cf], succ=[]
    =================================
    0x4d1: RETURNPRIVATE v391arg0

}

function 0x4f7(v4f7arg0) private {
    Begin block 0x4f7
    prev=[], succ=[0x546, 0x7f1f]
    =================================
    0x4f8: v4f8(0x0) = CONST 
    0x4fb: v4fb(0x5) = CONST 
    0x4fd: v4fd(0x0) = CONST 
    0x4ff: v4ff = CALLER 
    0x500: v500(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x515: v515 = AND v500(0xffffffffffffffffffffffffffffffffffffffff), v4ff
    0x516: v516(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x52b: v52b = AND v516(0xffffffffffffffffffffffffffffffffffffffff), v515
    0x52d: MSTORE v4fd(0x0), v52b
    0x52e: v52e(0x20) = CONST 
    0x530: v530(0x20) = ADD v52e(0x20), v4fd(0x0)
    0x533: MSTORE v530(0x20), v4fb(0x5)
    0x534: v534(0x20) = CONST 
    0x536: v536(0x40) = ADD v534(0x20), v530(0x20)
    0x537: v537(0x0) = CONST 
    0x539: v539 = SHA3 v537(0x0), v536(0x40)
    0x53a: v53a = SLOAD v539
    0x53d: v53d(0x0) = CONST 
    0x540: v540 = GT v53a, v53d(0x0)
    0x541: v541 = ISZERO v540
    0x542: v542(0x7f1f) = CONST 
    0x545: JUMPI v542(0x7f1f), v541

    Begin block 0x546
    prev=[0x4f7], succ=[0x5c6, 0x612]
    =================================
    0x546: v546(0x0) = CONST 
    0x548: v548(0x5) = CONST 
    0x54a: v54a(0x0) = CONST 
    0x54c: v54c = CALLER 
    0x54d: v54d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x562: v562 = AND v54d(0xffffffffffffffffffffffffffffffffffffffff), v54c
    0x563: v563(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x578: v578 = AND v563(0xffffffffffffffffffffffffffffffffffffffff), v562
    0x57a: MSTORE v54a(0x0), v578
    0x57b: v57b(0x20) = CONST 
    0x57d: v57d(0x20) = ADD v57b(0x20), v54a(0x0)
    0x580: MSTORE v57d(0x20), v548(0x5)
    0x581: v581(0x20) = CONST 
    0x583: v583(0x40) = ADD v581(0x20), v57d(0x20)
    0x584: v584(0x0) = CONST 
    0x586: v586 = SHA3 v584(0x0), v583(0x40)
    0x589: SSTORE v586, v546(0x0)
    0x58b: v58b = CALLER 
    0x58c: v58c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a1: v5a1 = AND v58c(0xffffffffffffffffffffffffffffffffffffffff), v58b
    0x5a2: v5a2(0x8fc) = CONST 
    0x5a8: v5a8 = ISZERO v53a
    0x5a9: v5a9 = MUL v5a8, v5a2(0x8fc)
    0x5ab: v5ab(0x40) = CONST 
    0x5ad: v5ad = MLOAD v5ab(0x40)
    0x5ae: v5ae(0x0) = CONST 
    0x5b0: v5b0(0x40) = CONST 
    0x5b2: v5b2 = MLOAD v5b0(0x40)
    0x5b5: v5b5 = SUB v5ad, v5b2
    0x5ba: v5ba = CALL v5a9, v5a1, v53a, v5b2, v5b5, v5b2, v5ae(0x0)
    0x5c0: v5c0 = ISZERO v5ba
    0x5c1: v5c1 = ISZERO v5c0
    0x5c2: v5c2(0x612) = CONST 
    0x5c5: JUMPI v5c2(0x612), v5c1

    Begin block 0x5c6
    prev=[0x546], succ=[0xae6a]
    =================================
    0x5c7: v5c7(0x5) = CONST 
    0x5c9: v5c9(0x0) = CONST 
    0x5cb: v5cb = CALLER 
    0x5cc: v5cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e1: v5e1 = AND v5cc(0xffffffffffffffffffffffffffffffffffffffff), v5cb
    0x5e2: v5e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f7: v5f7 = AND v5e2(0xffffffffffffffffffffffffffffffffffffffff), v5e1
    0x5f9: MSTORE v5c9(0x0), v5f7
    0x5fa: v5fa(0x20) = CONST 
    0x5fc: v5fc(0x20) = ADD v5fa(0x20), v5c9(0x0)
    0x5ff: MSTORE v5fc(0x20), v5c7(0x5)
    0x600: v600(0x20) = CONST 
    0x602: v602(0x40) = ADD v600(0x20), v5fc(0x20)
    0x603: v603(0x0) = CONST 
    0x605: v605 = SHA3 v603(0x0), v602(0x40)
    0x608: SSTORE v605, v53a
    0x60a: v60a(0x0) = CONST 
    0x60e: v60e(0xae6a) = CONST 
    0x611: JUMP v60e(0xae6a)

    Begin block 0xae6a
    prev=[0x5c6], succ=[]
    =================================
    0xae6d: RETURNPRIVATE v4f7arg0, v60a(0x0)

    Begin block 0x612
    prev=[0x546], succ=[0xc331]
    =================================
    0x2b1e: v2b1e(0xc331) = CONST 
    0x2b3e: JUMP v2b1e(0xc331)

    Begin block 0xc331
    prev=[0x612], succ=[0xf29f]
    =================================
    0xc332: vc332(0x1) = CONST 
    0xf23c: vf23c(0xf29f) = CONST 
    0xf25c: JUMP vf23c(0xf29f)

    Begin block 0xf29f
    prev=[0xc331], succ=[]
    =================================
    0xf2a2: RETURNPRIVATE v4f7arg0, vc332(0x1)

    Begin block 0x7f1f
    prev=[0x4f7], succ=[0xf2e3]
    =================================
    0x7f20: v7f20(0x1) = CONST 
    0xae2a: vae2a(0xf2e3) = CONST 
    0xae4a: JUMP vae2a(0xf2e3)

    Begin block 0xf2e3
    prev=[0x7f1f], succ=[]
    =================================
    0xf2e6: RETURNPRIVATE v4f7arg0, v7f20(0x1)

}

function bid()() public {
    Begin block 0x91
    prev=[], succ=[0x99]
    =================================
    0x92: v92(0x99) = CONST 
    0x95: v95(0x202) = CONST 
    0x98: CALLPRIVATE v95(0x202), v92(0x99)

    Begin block 0x99
    prev=[0x91], succ=[]
    =================================
    0x9a: STOP 

}

function auctionEnd()() public {
    Begin block 0x9b
    prev=[], succ=[0xa2, 0xa6]
    =================================
    0x9c: v9c = CALLVALUE 
    0x9d: v9d = ISZERO v9c
    0x9e: v9e(0xa6) = CONST 
    0xa1: JUMPI v9e(0xa6), v9d

    Begin block 0xa2
    prev=[0x9b], succ=[]
    =================================
    0xa2: va2(0x0) = CONST 
    0xa5: REVERT va2(0x0), va2(0x0)

    Begin block 0xa6
    prev=[0x9b], succ=[0xae]
    =================================
    0xa7: va7(0xae) = CONST 
    0xaa: vaa(0x391) = CONST 
    0xad: CALLPRIVATE vaa(0x391), va7(0xae)

    Begin block 0xae
    prev=[0xa6], succ=[]
    =================================
    0xaf: STOP 

}

function beneficiary()() public {
    Begin block 0xb0
    prev=[], succ=[0xb7, 0xbb]
    =================================
    0xb1: vb1 = CALLVALUE 
    0xb2: vb2 = ISZERO vb1
    0xb3: vb3(0xbb) = CONST 
    0xb6: JUMPI vb3(0xbb), vb2

    Begin block 0xb7
    prev=[0xb0], succ=[]
    =================================
    0xb7: vb7(0x0) = CONST 
    0xba: REVERT vb7(0x0), vb7(0x0)

    Begin block 0xbb
    prev=[0xb0], succ=[0x4d2]
    =================================
    0xbc: vbc(0xc3) = CONST 
    0xbf: vbf(0x4d2) = CONST 
    0xc2: JUMP vbf(0x4d2)

    Begin block 0x4d2
    prev=[0xbb], succ=[0xc3]
    =================================
    0x4d3: v4d3(0x0) = CONST 
    0x4d7: v4d7 = SLOAD v4d3(0x0)
    0x4d9: v4d9(0x100) = CONST 
    0x4dc: v4dc(0x1) = EXP v4d9(0x100), v4d3(0x0)
    0x4de: v4de = DIV v4d7, v4dc(0x1)
    0x4df: v4df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f4: v4f4 = AND v4df(0xffffffffffffffffffffffffffffffffffffffff), v4de
    0x4f6: JUMP vbc(0xc3)

    Begin block 0xc3
    prev=[0x4d2], succ=[]
    =================================
    0xc4: vc4(0x40) = CONST 
    0xc6: vc6 = MLOAD vc4(0x40)
    0xc9: vc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde: vde = AND vc9(0xffffffffffffffffffffffffffffffffffffffff), v4f4
    0xdf: vdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4: vf4 = AND vdf(0xffffffffffffffffffffffffffffffffffffffff), vde
    0xf6: MSTORE vc6, vf4
    0xf7: vf7(0x20) = CONST 
    0xf9: vf9 = ADD vf7(0x20), vc6
    0xfd: vfd(0x40) = CONST 
    0xff: vff = MLOAD vfd(0x40)
    0x102: v102 = SUB vf9, vff
    0x104: RETURN vff, v102

}

