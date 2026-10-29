// ---- Gigahorse recovered facts ----
// Contract: b05_contract_129
// Public functions (11):
//   balance(address)  [0xe3d670d7]
//   buyBlock(uint256,uint256)  [0xd3481bd0]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   price(uint256)  [0x26a49e37]
//   rowQuiter()  [0xfface4a3]
//   setRowQuiter(bool)  [0x7e33e361]
//   st4ckCount()  [0x275e2d3f]
//   st4ckHeight(uint256)  [0x9d3aee8d]
//   wereld(uint256,uint256)  [0xae7385a5]
//   withdraw()  [0x3ccfd60b]
// Storage (4 entries):
//   slot 0x0, type: address[][]   [from StorageOffset_Type]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
// Access-guarded functions (1):
//   setRowQuiter(bool) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1190e]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xab0e: vab0e(0x1190e) = CONST 
    0xab2e: JUMPI vab0e(0x1190e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1230e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x26a49e37) = CONST 
    0x3b: v3b = EQ v34, v35(0x26a49e37)
    0xb50e: vb50e(0x1230e) = CONST 
    0xb52e: JUMPI vb50e(0x1230e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x12d0e]
    =================================
    0x41: v41(0x275e2d3f) = CONST 
    0x46: v46 = EQ v41(0x275e2d3f), v34
    0xbf0e: vbf0e(0x12d0e) = CONST 
    0xbf2e: JUMPI vbf0e(0x12d0e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1370e]
    =================================
    0x4c: v4c(0x3ccfd60b) = CONST 
    0x51: v51 = EQ v4c(0x3ccfd60b), v34
    0xc90e: vc90e(0x1370e) = CONST 
    0xc92e: JUMPI vc90e(0x1370e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x1410e]
    =================================
    0x57: v57(0x7e33e361) = CONST 
    0x5c: v5c = EQ v57(0x7e33e361), v34
    0xd30e: vd30e(0x1410e) = CONST 
    0xd32e: JUMPI vd30e(0x1410e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x14b0e]
    =================================
    0x62: v62(0x8da5cb5b) = CONST 
    0x67: v67 = EQ v62(0x8da5cb5b), v34
    0xdd0e: vdd0e(0x14b0e) = CONST 
    0xdd2e: JUMPI vdd0e(0x14b0e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1550e]
    =================================
    0x6d: v6d(0x9d3aee8d) = CONST 
    0x72: v72 = EQ v6d(0x9d3aee8d), v34
    0xe70e: ve70e(0x1550e) = CONST 
    0xe72e: JUMPI ve70e(0x1550e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x15f0e]
    =================================
    0x78: v78(0xae7385a5) = CONST 
    0x7d: v7d = EQ v78(0xae7385a5), v34
    0xf10e: vf10e(0x15f0e) = CONST 
    0xf12e: JUMPI vf10e(0x15f0e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1690e]
    =================================
    0x83: v83(0xd3481bd0) = CONST 
    0x88: v88 = EQ v83(0xd3481bd0), v34
    0xfb0e: vfb0e(0x1690e) = CONST 
    0xfb2e: JUMPI vfb0e(0x1690e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x1730e]
    =================================
    0x8e: v8e(0xe3d670d7) = CONST 
    0x93: v93 = EQ v8e(0xe3d670d7), v34
    0x1050e: v1050e(0x1730e) = CONST 
    0x1052e: JUMPI v1050e(0x1730e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0x1190e, 0x17d0e]
    =================================
    0x99: v99(0xfface4a3) = CONST 
    0x9e: v9e = EQ v99(0xfface4a3), v34
    0x10f0e: v10f0e(0x17d0e) = CONST 
    0x10f2e: JUMPI v10f0e(0x17d0e), v9e

    Begin block 0x1190e
    prev=[0x0, 0x98], succ=[]
    =================================
    0x1192e: v1192e(0xa3) = CONST 
    0x1194e: CALLPRIVATE v1192e(0xa3)

    Begin block 0x17d0e
    prev=[0x98], succ=[]
    =================================
    0x17d2e: v17d2e(0x1ab) = CONST 
    0x17d4e: CALLPRIVATE v17d2e(0x1ab)

    Begin block 0x1730e
    prev=[0x8d], succ=[]
    =================================
    0x1732e: v1732e(0x18a) = CONST 
    0x1734e: CALLPRIVATE v1732e(0x18a)

    Begin block 0x1690e
    prev=[0x82], succ=[]
    =================================
    0x1692e: v1692e(0x17c) = CONST 
    0x1694e: CALLPRIVATE v1692e(0x17c)

    Begin block 0x15f0e
    prev=[0x77], succ=[]
    =================================
    0x15f2e: v15f2e(0x161) = CONST 
    0x15f4e: CALLPRIVATE v15f2e(0x161)

    Begin block 0x1550e
    prev=[0x6c], succ=[]
    =================================
    0x1552e: v1552e(0x149) = CONST 
    0x1554e: CALLPRIVATE v1552e(0x149)

    Begin block 0x14b0e
    prev=[0x61], succ=[]
    =================================
    0x14b2e: v14b2e(0x118) = CONST 
    0x14b4e: CALLPRIVATE v14b2e(0x118)

    Begin block 0x1410e
    prev=[0x56], succ=[]
    =================================
    0x1412e: v1412e(0xfe) = CONST 
    0x1414e: CALLPRIVATE v1412e(0xfe)

    Begin block 0x1370e
    prev=[0x4b], succ=[]
    =================================
    0x1372e: v1372e(0xe7) = CONST 
    0x1374e: CALLPRIVATE v1372e(0xe7)

    Begin block 0x12d0e
    prev=[0x40], succ=[]
    =================================
    0x12d2e: v12d2e(0xd2) = CONST 
    0x12d4e: CALLPRIVATE v12d2e(0xd2)

    Begin block 0x1230e
    prev=[0xd], succ=[]
    =================================
    0x1232e: v1232e(0xa8) = CONST 
    0x1234e: CALLPRIVATE v1232e(0xa8)

}

function owner()() public {
    Begin block 0x118
    prev=[], succ=[0x120, 0x124]
    =================================
    0x119: v119 = CALLVALUE 
    0x11b: v11b = ISZERO v119
    0x11c: v11c(0x124) = CONST 
    0x11f: JUMPI v11c(0x124), v11b

    Begin block 0x120
    prev=[0x118], succ=[]
    =================================
    0x120: v120(0x0) = CONST 
    0x123: REVERT v120(0x0), v120(0x0)

    Begin block 0x124
    prev=[0x118], succ=[0x25e]
    =================================
    0x126: v126(0x5364) = CONST 
    0x129: v129(0x25e) = CONST 
    0x12c: JUMP v129(0x25e)

    Begin block 0x25e
    prev=[0x124], succ=[0x5364]
    =================================
    0x25f: v25f(0x1) = CONST 
    0x261: v261 = SLOAD v25f(0x1)
    0x262: v262(0x1) = CONST 
    0x264: v264(0xa0) = CONST 
    0x266: v266(0x2) = CONST 
    0x268: v268(0x10000000000000000000000000000000000000000) = EXP v266(0x2), v264(0xa0)
    0x269: v269(0xffffffffffffffffffffffffffffffffffffffff) = SUB v268(0x10000000000000000000000000000000000000000), v262(0x1)
    0x26a: v26a = AND v269(0xffffffffffffffffffffffffffffffffffffffff), v261
    0x26c: JUMP v126(0x5364)

    Begin block 0x5364
    prev=[0x25e], succ=[]
    =================================
    0x5365: v5365(0x40) = CONST 
    0x5368: v5368 = MLOAD v5365(0x40)
    0x5369: v5369(0x1) = CONST 
    0x536b: v536b(0xa0) = CONST 
    0x536d: v536d(0x2) = CONST 
    0x536f: v536f(0x10000000000000000000000000000000000000000) = EXP v536d(0x2), v536b(0xa0)
    0x5370: v5370(0xffffffffffffffffffffffffffffffffffffffff) = SUB v536f(0x10000000000000000000000000000000000000000), v5369(0x1)
    0x5373: v5373 = AND v26a, v5370(0xffffffffffffffffffffffffffffffffffffffff)
    0x5375: MSTORE v5368, v5373
    0x5376: v5376 = MLOAD v5365(0x40)
    0x537a: v537a = SUB v5368, v5376
    0x537b: v537b(0x20) = CONST 
    0x537d: v537d = ADD v537b(0x20), v537a
    0x537f: RETURN v5376, v537d

}

function st4ckHeight(uint256)() public {
    Begin block 0x149
    prev=[], succ=[0x151, 0x155]
    =================================
    0x14a: v14a = CALLVALUE 
    0x14c: v14c = ISZERO v14a
    0x14d: v14d(0x155) = CONST 
    0x150: JUMPI v14d(0x155), v14c

    Begin block 0x151
    prev=[0x149], succ=[]
    =================================
    0x151: v151(0x0) = CONST 
    0x154: REVERT v151(0x0), v151(0x0)

    Begin block 0x155
    prev=[0x149], succ=[0x26d]
    =================================
    0x157: v157(0x539f) = CONST 
    0x15a: v15a(0x4) = CONST 
    0x15c: v15c = CALLDATALOAD v15a(0x4)
    0x15d: v15d(0x26d) = CONST 
    0x160: JUMP v15d(0x26d)

    Begin block 0x26d
    prev=[0x155], succ=[0x27c, 0x27d]
    =================================
    0x26e: v26e(0x0) = CONST 
    0x273: v273 = SLOAD v26e(0x0)
    0x275: v275 = LT v15c, v273
    0x276: v276 = ISZERO v275
    0x277: v277 = ISZERO v276
    0x278: v278(0x27d) = CONST 
    0x27b: JUMPI v278(0x27d), v277

    Begin block 0x27c
    prev=[0x26d], succ=[]
    =================================
    0x27c: THROW 

    Begin block 0x27d
    prev=[0x26d], succ=[0x539f]
    =================================
    0x27e: v27e(0x0) = CONST 
    0x282: MSTORE v27e(0x0), v26e(0x0)
    0x283: v283(0x20) = CONST 
    0x287: v287 = SHA3 v27e(0x0), v283(0x20)
    0x288: v288 = ADD v287, v15c
    0x289: v289 = SLOAD v288
    0x28e: JUMP v157(0x539f)

    Begin block 0x539f
    prev=[0x27d], succ=[]
    =================================
    0x53a0: v53a0(0x40) = CONST 
    0x53a3: v53a3 = MLOAD v53a0(0x40)
    0x53a6: MSTORE v53a3, v289
    0x53a7: v53a7 = MLOAD v53a0(0x40)
    0x53ab: v53ab = SUB v53a3, v53a7
    0x53ac: v53ac(0x20) = CONST 
    0x53ae: v53ae = ADD v53ac(0x20), v53ab
    0x53b0: RETURN v53a7, v53ae

}

function wereld(uint256,uint256)() public {
    Begin block 0x161
    prev=[], succ=[0x169, 0x16d]
    =================================
    0x162: v162 = CALLVALUE 
    0x164: v164 = ISZERO v162
    0x165: v165(0x16d) = CONST 
    0x168: JUMPI v165(0x16d), v164

    Begin block 0x169
    prev=[0x161], succ=[]
    =================================
    0x169: v169(0x0) = CONST 
    0x16c: REVERT v169(0x0), v169(0x0)

    Begin block 0x16d
    prev=[0x161], succ=[0x28f]
    =================================
    0x16f: v16f(0x53d0) = CONST 
    0x172: v172(0x4) = CONST 
    0x174: v174 = CALLDATALOAD v172(0x4)
    0x175: v175(0x24) = CONST 
    0x177: v177 = CALLDATALOAD v175(0x24)
    0x178: v178(0x28f) = CONST 
    0x17b: JUMP v178(0x28f)

    Begin block 0x28f
    prev=[0x16d], succ=[0x29c, 0x29d]
    =================================
    0x290: v290(0x0) = CONST 
    0x293: v293 = SLOAD v290(0x0)
    0x297: v297 = LT v174, v293
    0x298: v298(0x29d) = CONST 
    0x29b: JUMPI v298(0x29d), v297

    Begin block 0x29c
    prev=[0x28f], succ=[]
    =================================
    0x29c: THROW 

    Begin block 0x29d
    prev=[0x28f], succ=[0x2b3, 0x2b4]
    =================================
    0x29f: v29f(0x0) = CONST 
    0x2a1: MSTORE v29f(0x0), v290(0x0)
    0x2a2: v2a2(0x20) = CONST 
    0x2a4: v2a4(0x0) = CONST 
    0x2a6: v2a6 = SHA3 v2a4(0x0), v2a2(0x20)
    0x2a7: v2a7 = ADD v2a6, v174
    0x2aa: v2aa = SLOAD v2a7
    0x2ac: v2ac = LT v177, v2aa
    0x2ad: v2ad = ISZERO v2ac
    0x2ae: v2ae = ISZERO v2ad
    0x2af: v2af(0x2b4) = CONST 
    0x2b2: JUMPI v2af(0x2b4), v2ae

    Begin block 0x2b3
    prev=[0x29d], succ=[]
    =================================
    0x2b3: THROW 

    Begin block 0x2b4
    prev=[0x29d], succ=[0x53d0]
    =================================
    0x2b5: v2b5(0x0) = CONST 
    0x2b9: MSTORE v2b5(0x0), v2a7
    0x2ba: v2ba(0x20) = CONST 
    0x2be: v2be = SHA3 v2b5(0x0), v2ba(0x20)
    0x2bf: v2bf = ADD v2be, v177
    0x2c0: v2c0 = SLOAD v2bf
    0x2c1: v2c1(0x1) = CONST 
    0x2c3: v2c3(0xa0) = CONST 
    0x2c5: v2c5(0x2) = CONST 
    0x2c7: v2c7(0x10000000000000000000000000000000000000000) = EXP v2c5(0x2), v2c3(0xa0)
    0x2c8: v2c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c7(0x10000000000000000000000000000000000000000), v2c1(0x1)
    0x2c9: v2c9 = AND v2c8(0xffffffffffffffffffffffffffffffffffffffff), v2c0
    0x2cf: JUMP v16f(0x53d0)

    Begin block 0x53d0
    prev=[0x2b4], succ=[]
    =================================
    0x53d1: v53d1(0x40) = CONST 
    0x53d4: v53d4 = MLOAD v53d1(0x40)
    0x53d5: v53d5(0x1) = CONST 
    0x53d7: v53d7(0xa0) = CONST 
    0x53d9: v53d9(0x2) = CONST 
    0x53db: v53db(0x10000000000000000000000000000000000000000) = EXP v53d9(0x2), v53d7(0xa0)
    0x53dc: v53dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53db(0x10000000000000000000000000000000000000000), v53d5(0x1)
    0x53df: v53df = AND v2c9, v53dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x53e1: MSTORE v53d4, v53df
    0x53e2: v53e2 = MLOAD v53d1(0x40)
    0x53e6: v53e6 = SUB v53d4, v53e2
    0x53e7: v53e7(0x20) = CONST 
    0x53e9: v53e9 = ADD v53e7(0x20), v53e6
    0x53eb: RETURN v53e2, v53e9

}

function buyBlock(uint256,uint256)() public {
    Begin block 0x17c
    prev=[], succ=[0x540b]
    =================================
    0x17d: v17d(0x540b) = CONST 
    0x180: v180(0x4) = CONST 
    0x182: v182 = CALLDATALOAD v180(0x4)
    0x183: v183(0x24) = CONST 
    0x185: v185 = CALLDATALOAD v183(0x24)
    0x186: v186(0x2d0) = CONST 
    0x189: CALLPRIVATE v186(0x2d0), v185, v182, v17d(0x540b)

    Begin block 0x540b
    prev=[0x17c], succ=[]
    =================================
    0x540c: STOP 

}

function balance(address)() public {
    Begin block 0x18a
    prev=[], succ=[0x192, 0x196]
    =================================
    0x18b: v18b = CALLVALUE 
    0x18d: v18d = ISZERO v18b
    0x18e: v18e(0x196) = CONST 
    0x191: JUMPI v18e(0x196), v18d

    Begin block 0x192
    prev=[0x18a], succ=[]
    =================================
    0x192: v192(0x0) = CONST 
    0x195: REVERT v192(0x0), v192(0x0)

    Begin block 0x196
    prev=[0x18a], succ=[0x4b7]
    =================================
    0x198: v198(0x542c) = CONST 
    0x19b: v19b(0x1) = CONST 
    0x19d: v19d(0xa0) = CONST 
    0x19f: v19f(0x2) = CONST 
    0x1a1: v1a1(0x10000000000000000000000000000000000000000) = EXP v19f(0x2), v19d(0xa0)
    0x1a2: v1a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a1(0x10000000000000000000000000000000000000000), v19b(0x1)
    0x1a3: v1a3(0x4) = CONST 
    0x1a5: v1a5 = CALLDATALOAD v1a3(0x4)
    0x1a6: v1a6 = AND v1a5, v1a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a7: v1a7(0x4b7) = CONST 
    0x1aa: JUMP v1a7(0x4b7)

    Begin block 0x4b7
    prev=[0x196], succ=[0x542c]
    =================================
    0x4b8: v4b8(0x2) = CONST 
    0x4ba: v4ba(0x20) = CONST 
    0x4bc: MSTORE v4ba(0x20), v4b8(0x2)
    0x4bd: v4bd(0x0) = CONST 
    0x4c1: MSTORE v4bd(0x0), v1a6
    0x4c2: v4c2(0x40) = CONST 
    0x4c5: v4c5 = SHA3 v4bd(0x0), v4c2(0x40)
    0x4c6: v4c6 = SLOAD v4c5
    0x4c8: JUMP v198(0x542c)

    Begin block 0x542c
    prev=[0x4b7], succ=[]
    =================================
    0x542d: v542d(0x40) = CONST 
    0x5430: v5430 = MLOAD v542d(0x40)
    0x5433: MSTORE v5430, v4c6
    0x5434: v5434 = MLOAD v542d(0x40)
    0x5438: v5438 = SUB v5430, v5434
    0x5439: v5439(0x20) = CONST 
    0x543b: v543b = ADD v5439(0x20), v5438
    0x543d: RETURN v5434, v543b

}

function rowQuiter()() public {
    Begin block 0x1ab
    prev=[], succ=[0x1b3, 0x1b7]
    =================================
    0x1ac: v1ac = CALLVALUE 
    0x1ae: v1ae = ISZERO v1ac
    0x1af: v1af(0x1b7) = CONST 
    0x1b2: JUMPI v1af(0x1b7), v1ae

    Begin block 0x1b3
    prev=[0x1ab], succ=[]
    =================================
    0x1b3: v1b3(0x0) = CONST 
    0x1b6: REVERT v1b3(0x0), v1b3(0x0)

    Begin block 0x1b7
    prev=[0x1ab], succ=[0x4c9]
    =================================
    0x1b9: v1b9(0x1c0) = CONST 
    0x1bc: v1bc(0x4c9) = CONST 
    0x1bf: JUMP v1bc(0x4c9)

    Begin block 0x4c9
    prev=[0x1b7], succ=[0x1c0]
    =================================
    0x4ca: v4ca(0x3) = CONST 
    0x4cc: v4cc = SLOAD v4ca(0x3)
    0x4cd: v4cd(0xff) = CONST 
    0x4cf: v4cf = AND v4cd(0xff), v4cc
    0x4d1: JUMP v1b9(0x1c0)

    Begin block 0x1c0
    prev=[0x4c9], succ=[]
    =================================
    0x1c1: v1c1(0x40) = CONST 
    0x1c4: v1c4 = MLOAD v1c1(0x40)
    0x1c6: v1c6 = ISZERO v4cf
    0x1c7: v1c7 = ISZERO v1c6
    0x1c9: MSTORE v1c4, v1c7
    0x1ca: v1ca = MLOAD v1c1(0x40)
    0x1ce: v1ce = SUB v1c4, v1ca
    0x1cf: v1cf(0x20) = CONST 
    0x1d1: v1d1 = ADD v1cf(0x20), v1ce
    0x1d3: RETURN v1ca, v1d1

}

function 0x1d4(v1d4arg0, v1d4arg1) private {
    Begin block 0x1d4
    prev=[], succ=[]
    =================================
    0x1d5: v1d5(0x2) = CONST 
    0x1d7: v1d7 = EXP v1d5(0x2), v1d4arg0
    0x1d8: v1d8(0x11c37937e08000) = CONST 
    0x1e0: v1e0 = MUL v1d8(0x11c37937e08000), v1d7
    0x1e2: RETURNPRIVATE v1d4arg1, v1e0

}

function 0x1e3(v1e3arg0) private {
    Begin block 0x1e3
    prev=[], succ=[0x5575]
    =================================
    0x1e4: v1e4(0x0) = CONST 
    0x1e6: v1e6 = SLOAD v1e4(0x0)
    0xb30: vb30(0x5575) = CONST 
    0xb50: JUMP vb30(0x5575)

    Begin block 0x5575
    prev=[0x1e3], succ=[]
    =================================
    0x5577: RETURNPRIVATE v1e3arg0, v1e6

}

function 0x2d0(v2d0arg0, v2d0arg1, v2d0arg2) private {
    Begin block 0x2d0
    prev=[], succ=[0x2ee]
    =================================
    0x2d1: v2d1 = CALLER 
    0x2d2: v2d2(0x0) = CONST 
    0x2d6: MSTORE v2d2(0x0), v2d1
    0x2d7: v2d7(0x2) = CONST 
    0x2d9: v2d9(0x20) = CONST 
    0x2db: MSTORE v2d9(0x20), v2d7(0x2)
    0x2dc: v2dc(0x40) = CONST 
    0x2df: v2df = SHA3 v2d2(0x0), v2dc(0x40)
    0x2e1: v2e1 = SLOAD v2df
    0x2e2: v2e2 = CALLVALUE 
    0x2e3: v2e3 = ADD v2e2, v2e1
    0x2e5: SSTORE v2df, v2e3
    0x2e6: v2e6(0x2ee) = CONST 
    0x2ea: v2ea(0x1d4) = CONST 
    0x2ed: v2ed_0 = CALLPRIVATE v2ea(0x1d4), v2d0arg0, v2e6(0x2ee)

    Begin block 0x2ee
    prev=[0x2d0], succ=[0x305, 0x309]
    =================================
    0x2ef: v2ef = CALLER 
    0x2f0: v2f0(0x0) = CONST 
    0x2f4: MSTORE v2f0(0x0), v2ef
    0x2f5: v2f5(0x2) = CONST 
    0x2f7: v2f7(0x20) = CONST 
    0x2f9: MSTORE v2f7(0x20), v2f5(0x2)
    0x2fa: v2fa(0x40) = CONST 
    0x2fd: v2fd = SHA3 v2f0(0x0), v2fa(0x40)
    0x2fe: v2fe = SLOAD v2fd
    0x2ff: v2ff = LT v2fe, v2ed_0
    0x300: v300 = ISZERO v2ff
    0x301: v301(0x309) = CONST 
    0x304: JUMPI v301(0x309), v300

    Begin block 0x305
    prev=[0x2ee], succ=[]
    =================================
    0x305: v305(0x0) = CONST 
    0x308: REVERT v305(0x0), v305(0x0)

    Begin block 0x309
    prev=[0x2ee], succ=[0x312]
    =================================
    0x30a: v30a(0x312) = CONST 
    0x30e: v30e(0x1d4) = CONST 
    0x311: v311_0 = CALLPRIVATE v30e(0x1d4), v2d0arg0, v30a(0x312)

    Begin block 0x312
    prev=[0x309], succ=[0x333, 0x35a]
    =================================
    0x313: v313 = CALLER 
    0x314: v314(0x0) = CONST 
    0x318: MSTORE v314(0x0), v313
    0x319: v319(0x2) = CONST 
    0x31b: v31b(0x20) = CONST 
    0x31d: MSTORE v31b(0x20), v319(0x2)
    0x31e: v31e(0x40) = CONST 
    0x321: v321 = SHA3 v314(0x0), v31e(0x40)
    0x323: v323 = SLOAD v321
    0x327: v327 = SUB v323, v311_0
    0x32a: SSTORE v321, v327
    0x32b: v32b = SLOAD v314(0x0)
    0x32d: v32d = EQ v2d0arg1, v32b
    0x32e: v32e = ISZERO v32d
    0x32f: v32f(0x35a) = CONST 
    0x332: JUMPI v32f(0x35a), v32e

    Begin block 0x333
    prev=[0x312], succ=[0x33e, 0x342]
    =================================
    0x333: v333(0x3) = CONST 
    0x335: v335 = SLOAD v333(0x3)
    0x336: v336(0xff) = CONST 
    0x338: v338 = AND v336(0xff), v335
    0x339: v339 = ISZERO v338
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x333], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x333], succ=[0x354]
    =================================
    0x343: v343(0x0) = CONST 
    0x346: v346 = SLOAD v343(0x0)
    0x348: v348(0x354) = CONST 
    0x34c: v34c(0x1) = CONST 
    0x34f: v34f = ADD v346, v34c(0x1)
    0x350: v350(0x4d2) = CONST 
    0x353: CALLPRIVATE v350(0x4d2), v34f, v343(0x0), v348(0x354)

    Begin block 0x354
    prev=[0x342], succ=[0x369]
    =================================
    0x356: v356(0x369) = CONST 
    0x359: JUMP v356(0x369)

    Begin block 0x369
    prev=[0x35a, 0x354], succ=[0x376, 0x377]
    =================================
    0x36a: v36a(0x0) = CONST 
    0x36d: v36d = SLOAD v36a(0x0)
    0x371: v371 = LT v2d0arg1, v36d
    0x372: v372(0x377) = CONST 
    0x375: JUMPI v372(0x377), v371

    Begin block 0x376
    prev=[0x369], succ=[]
    =================================
    0x376: THROW 

    Begin block 0x377
    prev=[0x369], succ=[0x38a, 0x38e]
    =================================
    0x378: v378(0x0) = CONST 
    0x37c: MSTORE v378(0x0), v36a(0x0)
    0x37d: v37d(0x20) = CONST 
    0x381: v381 = SHA3 v378(0x0), v37d(0x20)
    0x382: v382 = ADD v381, v2d0arg1
    0x383: v383 = SLOAD v382
    0x385: v385 = EQ v2d0arg0, v383
    0x386: v386(0x38e) = CONST 
    0x389: JUMPI v386(0x38e), v385

    Begin block 0x38a
    prev=[0x377], succ=[]
    =================================
    0x38a: v38a(0x0) = CONST 
    0x38d: REVERT v38a(0x0), v38a(0x0)

    Begin block 0x38e
    prev=[0x377], succ=[0x39b, 0x39c]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: v392 = SLOAD v38f(0x0)
    0x396: v396 = LT v2d0arg1, v392
    0x397: v397(0x39c) = CONST 
    0x39a: JUMPI v397(0x39c), v396

    Begin block 0x39b
    prev=[0x38e], succ=[]
    =================================
    0x39b: THROW 

    Begin block 0x39c
    prev=[0x38e], succ=[0x3dc, 0x40a]
    =================================
    0x39d: v39d(0x0) = CONST 
    0x3a1: MSTORE v39d(0x0), v38f(0x0)
    0x3a2: v3a2(0x20) = CONST 
    0x3a6: v3a6 = SHA3 v39d(0x0), v3a2(0x20)
    0x3a9: v3a9 = ADD v2d0arg1, v3a6
    0x3ab: v3ab = SLOAD v3a9
    0x3ac: v3ac(0x1) = CONST 
    0x3af: v3af = ADD v3ab, v3ac(0x1)
    0x3b1: SSTORE v3a9, v3af
    0x3b4: MSTORE v39d(0x0), v3a9
    0x3b6: v3b6 = SHA3 v39d(0x0), v3a2(0x20)
    0x3b7: v3b7 = ADD v3b6, v3ab
    0x3b9: v3b9 = SLOAD v3b7
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3cf: v3cf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d0: v3d0 = AND v3cf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3b9
    0x3d1: v3d1 = CALLER 
    0x3d2: v3d2 = OR v3d1, v3d0
    0x3d4: SSTORE v3b7, v3d2
    0x3d6: v3d6 = ISZERO v2d0arg0
    0x3d7: v3d7 = ISZERO v3d6
    0x3d8: v3d8(0x40a) = CONST 
    0x3db: JUMPI v3d8(0x40a), v3d7

    Begin block 0x3dc
    prev=[0x39c], succ=[0x3e4]
    =================================
    0x3dc: v3dc(0x3e4) = CONST 
    0x3e0: v3e0(0x1d4) = CONST 
    0x3e3: v3e3_0 = CALLPRIVATE v3e0(0x1d4), v2d0arg0, v3dc(0x3e4)

    Begin block 0x3e4
    prev=[0x3dc], succ=[0x545d]
    =================================
    0x3e5: v3e5(0x1) = CONST 
    0x3e7: v3e7 = SLOAD v3e5(0x1)
    0x3e8: v3e8(0x1) = CONST 
    0x3ea: v3ea(0xa0) = CONST 
    0x3ec: v3ec(0x2) = CONST 
    0x3ee: v3ee(0x10000000000000000000000000000000000000000) = EXP v3ec(0x2), v3ea(0xa0)
    0x3ef: v3ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ee(0x10000000000000000000000000000000000000000), v3e8(0x1)
    0x3f0: v3f0 = AND v3ef(0xffffffffffffffffffffffffffffffffffffffff), v3e7
    0x3f1: v3f1(0x0) = CONST 
    0x3f5: MSTORE v3f1(0x0), v3f0
    0x3f6: v3f6(0x2) = CONST 
    0x3f8: v3f8(0x20) = CONST 
    0x3fa: MSTORE v3f8(0x20), v3f6(0x2)
    0x3fb: v3fb(0x40) = CONST 
    0x3fe: v3fe = SHA3 v3f1(0x0), v3fb(0x40)
    0x400: v400 = SLOAD v3fe
    0x403: v403 = ADD v3e3_0, v400
    0x405: SSTORE v3fe, v403
    0x406: v406(0x545d) = CONST 
    0x409: JUMP v406(0x545d)

    Begin block 0x545d
    prev=[0x3e4], succ=[]
    =================================
    0x5460: RETURNPRIVATE v2d0arg2

    Begin block 0x40a
    prev=[0x39c], succ=[0x415]
    =================================
    0x40b: v40b(0x64) = CONST 
    0x40d: v40d(0x415) = CONST 
    0x411: v411(0x1d4) = CONST 
    0x414: v414_0 = CALLPRIVATE v411(0x1d4), v2d0arg0, v40d(0x415)

    Begin block 0x415
    prev=[0x40a], succ=[0x420, 0x421]
    =================================
    0x416: v416(0x63) = CONST 
    0x418: v418 = MUL v416(0x63), v414_0
    0x41a: v41a = ISZERO v40b(0x64)
    0x41b: v41b = ISZERO v41a
    0x41c: v41c(0x421) = CONST 
    0x41f: JUMPI v41c(0x421), v41b

    Begin block 0x420
    prev=[0x415], succ=[]
    =================================
    0x420: THROW 

    Begin block 0x421
    prev=[0x415], succ=[0x433, 0x434]
    =================================
    0x422: v422 = DIV v418, v40b(0x64)
    0x423: v423(0x2) = CONST 
    0x425: v425(0x0) = CONST 
    0x42a: v42a = SLOAD v425(0x0)
    0x42c: v42c = LT v2d0arg1, v42a
    0x42d: v42d = ISZERO v42c
    0x42e: v42e = ISZERO v42d
    0x42f: v42f(0x434) = CONST 
    0x432: JUMPI v42f(0x434), v42e

    Begin block 0x433
    prev=[0x421], succ=[]
    =================================
    0x433: THROW 

    Begin block 0x434
    prev=[0x421], succ=[0x44d, 0x44e]
    =================================
    0x436: v436(0x0) = CONST 
    0x438: MSTORE v436(0x0), v425(0x0)
    0x439: v439(0x20) = CONST 
    0x43b: v43b(0x0) = CONST 
    0x43d: v43d = SHA3 v43b(0x0), v439(0x20)
    0x43e: v43e = ADD v43d, v2d0arg1
    0x43f: v43f(0x1) = CONST 
    0x442: v442 = SUB v2d0arg0, v43f(0x1)
    0x444: v444 = SLOAD v43e
    0x446: v446 = LT v442, v444
    0x447: v447 = ISZERO v446
    0x448: v448 = ISZERO v447
    0x449: v449(0x44e) = CONST 
    0x44c: JUMPI v449(0x44e), v448

    Begin block 0x44d
    prev=[0x434], succ=[]
    =================================
    0x44d: THROW 

    Begin block 0x44e
    prev=[0x434], succ=[0x484]
    =================================
    0x44f: v44f(0x0) = CONST 
    0x453: MSTORE v44f(0x0), v43e
    0x454: v454(0x20) = CONST 
    0x458: v458 = SHA3 v44f(0x0), v454(0x20)
    0x45b: v45b = ADD v442, v458
    0x45c: v45c = SLOAD v45b
    0x45d: v45d(0x1) = CONST 
    0x45f: v45f(0xa0) = CONST 
    0x461: v461(0x2) = CONST 
    0x463: v463(0x10000000000000000000000000000000000000000) = EXP v461(0x2), v45f(0xa0)
    0x464: v464(0xffffffffffffffffffffffffffffffffffffffff) = SUB v463(0x10000000000000000000000000000000000000000), v45d(0x1)
    0x465: v465 = AND v464(0xffffffffffffffffffffffffffffffffffffffff), v45c
    0x467: MSTORE v425(0x0), v465
    0x469: v469 = ADD v425(0x0), v454(0x20)
    0x46d: MSTORE v469, v423(0x2)
    0x46e: v46e(0x40) = CONST 
    0x470: v470 = ADD v46e(0x40), v425(0x0)
    0x472: v472 = SHA3 v44f(0x0), v470
    0x474: v474 = SLOAD v472
    0x477: v477 = ADD v422, v474
    0x479: SSTORE v472, v477
    0x47a: v47a(0x64) = CONST 
    0x47c: v47c(0x484) = CONST 
    0x480: v480(0x1d4) = CONST 
    0x483: v483_0 = CALLPRIVATE v480(0x1d4), v2d0arg0, v47c(0x484)

    Begin block 0x484
    prev=[0x44e], succ=[0x48c, 0x48d]
    =================================
    0x486: v486 = ISZERO v47a(0x64)
    0x487: v487 = ISZERO v486
    0x488: v488(0x48d) = CONST 
    0x48b: JUMPI v488(0x48d), v487

    Begin block 0x48c
    prev=[0x484], succ=[]
    =================================
    0x48c: THROW 

    Begin block 0x48d
    prev=[0x484], succ=[0x5552]
    =================================
    0x48e: v48e(0x1) = CONST 
    0x490: v490 = SLOAD v48e(0x1)
    0x491: v491(0x1) = CONST 
    0x493: v493(0xa0) = CONST 
    0x495: v495(0x2) = CONST 
    0x497: v497(0x10000000000000000000000000000000000000000) = EXP v495(0x2), v493(0xa0)
    0x498: v498(0xffffffffffffffffffffffffffffffffffffffff) = SUB v497(0x10000000000000000000000000000000000000000), v491(0x1)
    0x499: v499 = AND v498(0xffffffffffffffffffffffffffffffffffffffff), v490
    0x49a: v49a(0x0) = CONST 
    0x49e: MSTORE v49a(0x0), v499
    0x49f: v49f(0x2) = CONST 
    0x4a1: v4a1(0x20) = CONST 
    0x4a3: MSTORE v4a1(0x20), v49f(0x2)
    0x4a4: v4a4(0x40) = CONST 
    0x4a7: v4a7 = SHA3 v49a(0x0), v4a4(0x40)
    0x4a9: v4a9 = SLOAD v4a7
    0x4ad: v4ad = DIV v483_0, v47a(0x64)
    0x4b0: v4b0 = ADD v4a9, v4ad
    0x4b2: SSTORE v4a7, v4b0
    0x1530: v1530(0x5552) = CONST 
    0x1550: JUMP v1530(0x5552)

    Begin block 0x5552
    prev=[0x48d], succ=[]
    =================================
    0x5555: RETURNPRIVATE v2d0arg2

    Begin block 0x35a
    prev=[0x312], succ=[0x365, 0x369]
    =================================
    0x35b: v35b(0x0) = CONST 
    0x35d: v35d = SLOAD v35b(0x0)
    0x35f: v35f = GT v2d0arg1, v35d
    0x360: v360 = ISZERO v35f
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x35a], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

}

function 0x4d2(v4d2arg0, v4d2arg1, v4d2arg2) private {
    Begin block 0x4d2
    prev=[], succ=[0x4e0, 0x5480]
    =================================
    0x4d4: v4d4 = SLOAD v4d2arg1
    0x4d7: SSTORE v4d2arg1, v4d2arg0
    0x4da: v4da = GT v4d4, v4d2arg0
    0x4db: v4db = ISZERO v4da
    0x4dc: v4dc(0x5480) = CONST 
    0x4df: JUMPI v4dc(0x5480), v4db

    Begin block 0x4e0
    prev=[0x4d2], succ=[0x54a4]
    =================================
    0x4e0: v4e0(0x0) = CONST 
    0x4e4: MSTORE v4e0(0x0), v4d2arg1
    0x4e5: v4e5(0x20) = CONST 
    0x4e8: v4e8 = SHA3 v4e0(0x0), v4e5(0x20)
    0x4e9: v4e9(0x54a4) = CONST 
    0x4ee: v4ee = ADD v4e8, v4d4
    0x4f1: v4f1 = ADD v4d2arg0, v4e8
    0x4f2: v4f2(0x4fb) = CONST 
    0x4f5: v4f5_0 = CALLPRIVATE v4f2(0x4fb), v4f1, v4ee, v4e9(0x54a4)

    Begin block 0x54a4
    prev=[0x4e0], succ=[]
    =================================
    0x54a8: RETURNPRIVATE v4d2arg2

    Begin block 0x5480
    prev=[0x4d2], succ=[]
    =================================
    0x5484: RETURNPRIVATE v4d2arg2

}

function 0x4fb(v4fbarg0, v4fbarg1, v4fbarg2) private {
    Begin block 0x4fb
    prev=[], succ=[0x54c8]
    =================================
    0x4fc: v4fc(0x54c8) = CONST 
    0x1f30: v1f30(0x501) = CONST 
    0x1f50: v1f50_0 = CALLPRIVATE v1f30(0x501), v4fbarg0, v4fbarg1, v4fc(0x54c8)

    Begin block 0x54c8
    prev=[0x4fb], succ=[]
    =================================
    0x54ca: RETURNPRIVATE v4fbarg2, v1f50_0

}

function 0x501(v501arg0, v501arg1, v501arg2) private {
    Begin block 0x501
    prev=[0x515], succ=[0x50a, 0x54ea]
    =================================
    0x501_0x0: v501_0 = PHI v519, v501arg0
    0x504: v504 = GT v501arg1, v501_0
    0x505: v505 = ISZERO v504
    0x506: v506(0x54ea) = CONST 
    0x509: JUMPI v506(0x54ea), v505

    Begin block 0x50a
    prev=[0x501], succ=[0x515]
    =================================
    0x50a: v50a(0x0) = CONST 
    0x50a_0x0: v50a_0 = PHI v519, v501arg0
    0x50c: v50c(0x515) = CONST 
    0x511: v511(0x522) = CONST 
    0x514: CALLPRIVATE v511(0x522), v50a(0x0), v50a_0, v50c(0x515)

    Begin block 0x515
    prev=[0x50a], succ=[0x501]
    =================================
    0x515_0x1: v515_1 = PHI v519, v501arg0
    0x517: v517(0x1) = CONST 
    0x519: v519 = ADD v517(0x1), v515_1
    0x51a: v51a(0x501) = CONST 
    0x51d: JUMP v51a(0x501)

    Begin block 0x501
    prev=[0x515], succ=[0x50a, 0x54ea]
    =================================
    0x501_0x0: v501_0 = PHI v519, v501arg0
    0x504: v504 = GT v501arg1, v501_0
    0x505: v505 = ISZERO v504
    0x506: v506(0x54ea) = CONST 
    0x509: JUMPI v506(0x54ea), v505

    Begin block 0x54ea
    prev=[0x501], succ=[]
    =================================
    0x54ed: RETURNPRIVATE v501arg2, v501arg1

}

function 0x522(v522arg0, v522arg1, v522arg2) private {
    Begin block 0x522
    prev=[], succ=[0x540]
    =================================
    0x525: v525 = SLOAD v522arg1
    0x526: v526(0x0) = CONST 
    0x529: SSTORE v522arg1, v526(0x0)
    0x52b: v52b(0x0) = CONST 
    0x52d: MSTORE v52b(0x0), v522arg1
    0x52e: v52e(0x20) = CONST 
    0x530: v530(0x0) = CONST 
    0x532: v532 = SHA3 v530(0x0), v52e(0x20)
    0x535: v535 = ADD v532, v525
    0x537: v537(0x540) = CONST 
    0x53c: v53c(0x543) = CONST 
    0x53f: v53f_0 = CALLPRIVATE v53c(0x543), v532, v535, v537(0x540)

    Begin block 0x540
    prev=[0x522], succ=[]
    =================================
    0x542: RETURNPRIVATE v522arg2

}

function 0x543(v543arg0, v543arg1, v543arg2) private {
    Begin block 0x543
    prev=[], succ=[0x550d]
    =================================
    0x544: v544(0x550d) = CONST 
    0x2930: v2930(0x549) = CONST 
    0x2950: v2950_0 = CALLPRIVATE v2930(0x549), v543arg0, v543arg1, v544(0x550d)

    Begin block 0x550d
    prev=[0x543], succ=[]
    =================================
    0x550f: RETURNPRIVATE v543arg2, v2950_0

}

function 0x549(v549arg0, v549arg1, v549arg2) private {
    Begin block 0x549
    prev=[0x552], succ=[0x552, 0x552f]
    =================================
    0x549_0x0: v549_0 = PHI v558, v549arg0
    0x54c: v54c = GT v549arg1, v549_0
    0x54d: v54d = ISZERO v54c
    0x54e: v54e(0x552f) = CONST 
    0x551: JUMPI v54e(0x552f), v54d

    Begin block 0x552
    prev=[0x549], succ=[0x549]
    =================================
    0x552: v552(0x0) = CONST 
    0x552_0x0: v552_0 = PHI v558, v549arg0
    0x555: SSTORE v552_0, v552(0x0)
    0x556: v556(0x1) = CONST 
    0x558: v558 = ADD v556(0x1), v552_0
    0x559: v559(0x549) = CONST 
    0x55c: JUMP v559(0x549)

    Begin block 0x549
    prev=[0x552], succ=[0x552, 0x552f]
    =================================
    0x549_0x0: v549_0 = PHI v558, v549arg0
    0x54c: v54c = GT v549arg1, v549_0
    0x54d: v54d = ISZERO v54c
    0x54e: v54e(0x552f) = CONST 
    0x551: JUMPI v54e(0x552f), v54d

    Begin block 0x552f
    prev=[0x549], succ=[]
    =================================
    0x5532: RETURNPRIVATE v549arg2, v549arg1

}

function fallback()() public {
    Begin block 0xa3
    prev=[], succ=[]
    =================================
    0xa4: va4(0x0) = CONST 
    0xa7: REVERT va4(0x0), va4(0x0)

}

function price(uint256)() public {
    Begin block 0xa8
    prev=[], succ=[0xb0, 0xb4]
    =================================
    0xa9: va9 = CALLVALUE 
    0xab: vab = ISZERO va9
    0xac: vac(0xb4) = CONST 
    0xaf: JUMPI vac(0xb4), vab

    Begin block 0xb0
    prev=[0xa8], succ=[]
    =================================
    0xb0: vb0(0x0) = CONST 
    0xb3: REVERT vb0(0x0), vb0(0x0)

    Begin block 0xb4
    prev=[0xa8], succ=[0x52f1]
    =================================
    0xb6: vb6(0x52f1) = CONST 
    0xb9: vb9(0x4) = CONST 
    0xbb: vbb = CALLDATALOAD vb9(0x4)
    0xbc: vbc(0x1d4) = CONST 
    0xbf: vbf_0 = CALLPRIVATE vbc(0x1d4), vbb, vb6(0x52f1)

    Begin block 0x52f1
    prev=[0xb4], succ=[]
    =================================
    0x52f2: v52f2(0x40) = CONST 
    0x52f5: v52f5 = MLOAD v52f2(0x40)
    0x52f8: MSTORE v52f5, vbf_0
    0x52f9: v52f9 = MLOAD v52f2(0x40)
    0x52fd: v52fd = SUB v52f5, v52f9
    0x52fe: v52fe(0x20) = CONST 
    0x5300: v5300 = ADD v52fe(0x20), v52fd
    0x5302: RETURN v52f9, v5300

}

function st4ckCount()() public {
    Begin block 0xd2
    prev=[], succ=[0xda, 0xde]
    =================================
    0xd3: vd3 = CALLVALUE 
    0xd5: vd5 = ISZERO vd3
    0xd6: vd6(0xde) = CONST 
    0xd9: JUMPI vd6(0xde), vd5

    Begin block 0xda
    prev=[0xd2], succ=[]
    =================================
    0xda: vda(0x0) = CONST 
    0xdd: REVERT vda(0x0), vda(0x0)

    Begin block 0xde
    prev=[0xd2], succ=[0x52c0]
    =================================
    0xe0: ve0(0x52c0) = CONST 
    0xe3: ve3(0x1e3) = CONST 
    0xe6: ve6_0 = CALLPRIVATE ve3(0x1e3), ve0(0x52c0)

    Begin block 0x52c0
    prev=[0xde], succ=[]
    =================================
    0x52c1: v52c1(0x40) = CONST 
    0x52c4: v52c4 = MLOAD v52c1(0x40)
    0x52c7: MSTORE v52c4, ve6_0
    0x52c8: v52c8 = MLOAD v52c1(0x40)
    0x52cc: v52cc = SUB v52c4, v52c8
    0x52cd: v52cd(0x20) = CONST 
    0x52cf: v52cf = ADD v52cd(0x20), v52cc
    0x52d1: RETURN v52c8, v52cf

}

function withdraw()() public {
    Begin block 0xe7
    prev=[], succ=[0xef, 0xf3]
    =================================
    0xe8: ve8 = CALLVALUE 
    0xea: vea = ISZERO ve8
    0xeb: veb(0xf3) = CONST 
    0xee: JUMPI veb(0xf3), vea

    Begin block 0xef
    prev=[0xe7], succ=[]
    =================================
    0xef: vef(0x0) = CONST 
    0xf2: REVERT vef(0x0), vef(0x0)

    Begin block 0xf3
    prev=[0xe7], succ=[0x1ea]
    =================================
    0xf5: vf5(0x5322) = CONST 
    0xf8: vf8(0x1ea) = CONST 
    0xfb: JUMP vf8(0x1ea)

    Begin block 0x1ea
    prev=[0xf3], succ=[0x218, 0x221]
    =================================
    0x1eb: v1eb = CALLER 
    0x1ec: v1ec(0x0) = CONST 
    0x1f0: MSTORE v1ec(0x0), v1eb
    0x1f1: v1f1(0x2) = CONST 
    0x1f3: v1f3(0x20) = CONST 
    0x1f5: MSTORE v1f3(0x20), v1f1(0x2)
    0x1f6: v1f6(0x40) = CONST 
    0x1fa: v1fa = SHA3 v1ec(0x0), v1f6(0x40)
    0x1fb: v1fb = SLOAD v1fa
    0x1fd: v1fd = MLOAD v1f6(0x40)
    0x1ff: v1ff = ISZERO v1fb
    0x200: v200(0x8fc) = CONST 
    0x203: v203 = MUL v200(0x8fc), v1ff
    0x20b: v20b = CALL v203, v1eb, v1fb, v1fd, v1ec(0x0), v1fd, v1ec(0x0)
    0x211: v211 = ISZERO v20b
    0x213: v213 = ISZERO v211
    0x214: v214(0x221) = CONST 
    0x217: JUMPI v214(0x221), v213

    Begin block 0x218
    prev=[0x1ea], succ=[]
    =================================
    0x218: v218 = RETURNDATASIZE 
    0x219: v219(0x0) = CONST 
    0x21c: RETURNDATACOPY v219(0x0), v219(0x0), v218
    0x21d: v21d = RETURNDATASIZE 
    0x21e: v21e(0x0) = CONST 
    0x220: REVERT v21e(0x0), v21d

    Begin block 0x221
    prev=[0x1ea], succ=[0x5322]
    =================================
    0x223: v223 = CALLER 
    0x224: v224(0x0) = CONST 
    0x228: MSTORE v224(0x0), v223
    0x229: v229(0x2) = CONST 
    0x22b: v22b(0x20) = CONST 
    0x22d: MSTORE v22b(0x20), v229(0x2)
    0x22e: v22e(0x40) = CONST 
    0x231: v231 = SHA3 v224(0x0), v22e(0x40)
    0x232: SSTORE v231, v224(0x0)
    0x233: JUMP vf5(0x5322)

    Begin block 0x5322
    prev=[0x221], succ=[]
    =================================
    0x5323: STOP 

}

function setRowQuiter(bool)() public {
    Begin block 0xfe
    prev=[], succ=[0x106, 0x10a]
    =================================
    0xff: vff = CALLVALUE 
    0x101: v101 = ISZERO vff
    0x102: v102(0x10a) = CONST 
    0x105: JUMPI v102(0x10a), v101

    Begin block 0x106
    prev=[0xfe], succ=[]
    =================================
    0x106: v106(0x0) = CONST 
    0x109: REVERT v106(0x0), v106(0x0)

    Begin block 0x10a
    prev=[0xfe], succ=[0x234]
    =================================
    0x10c: v10c(0x5343) = CONST 
    0x10f: v10f(0x4) = CONST 
    0x111: v111 = CALLDATALOAD v10f(0x4)
    0x112: v112 = ISZERO v111
    0x113: v113 = ISZERO v112
    0x114: v114(0x234) = CONST 
    0x117: JUMP v114(0x234)

    Begin block 0x234
    prev=[0x10a], succ=[0x247, 0x24b]
    =================================
    0x235: v235(0x1) = CONST 
    0x237: v237 = SLOAD v235(0x1)
    0x238: v238(0x1) = CONST 
    0x23a: v23a(0xa0) = CONST 
    0x23c: v23c(0x2) = CONST 
    0x23e: v23e(0x10000000000000000000000000000000000000000) = EXP v23c(0x2), v23a(0xa0)
    0x23f: v23f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23e(0x10000000000000000000000000000000000000000), v238(0x1)
    0x240: v240 = AND v23f(0xffffffffffffffffffffffffffffffffffffffff), v237
    0x241: v241 = CALLER 
    0x242: v242 = EQ v241, v240
    0x243: v243(0x24b) = CONST 
    0x246: JUMPI v243(0x24b), v242

    Begin block 0x247
    prev=[0x234], succ=[]
    =================================
    0x247: v247(0x0) = CONST 
    0x24a: REVERT v247(0x0), v247(0x0)

    Begin block 0x24b
    prev=[0x234], succ=[0x5343]
    =================================
    0x24c: v24c(0x3) = CONST 
    0x24f: v24f = SLOAD v24c(0x3)
    0x250: v250(0xff) = CONST 
    0x252: v252(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v250(0xff)
    0x253: v253 = AND v252(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v24f
    0x255: v255 = ISZERO v113
    0x256: v256 = ISZERO v255
    0x25a: v25a = OR v256, v253
    0x25c: SSTORE v24c(0x3), v25a
    0x25d: JUMP v10c(0x5343)

    Begin block 0x5343
    prev=[0x24b], succ=[]
    =================================
    0x5344: STOP 

}

