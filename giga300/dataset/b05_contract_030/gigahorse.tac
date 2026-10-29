// ---- Gigahorse recovered facts ----
// Contract: b05_contract_030
// Public functions (7):
//   AddTicket()  [0xb204bb5d]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getLastTicketTime()  [0x19c97154]
//   lottoIndex()  [0x7a15eb8d]
//   ticketPrice()  [0x1209b1f6]
//   withdraw()  [0x3ccfd60b]
// Storage (8 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1e024]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x19a24: v19a24(0x1e024) = CONST 
    0x19a44: JUMPI v19a24(0x1e024), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1ea24]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x12065fe0) = CONST 
    0x3c: v3c = EQ v37(0x12065fe0), v35
    0x1a424: v1a424(0x1ea24) = CONST 
    0x1a444: JUMPI v1a424(0x1ea24), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1f424]
    =================================
    0x42: v42(0x1209b1f6) = CONST 
    0x47: v47 = EQ v42(0x1209b1f6), v35
    0x1ae24: v1ae24(0x1f424) = CONST 
    0x1ae44: JUMPI v1ae24(0x1f424), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1fe24]
    =================================
    0x4d: v4d(0x19c97154) = CONST 
    0x52: v52 = EQ v4d(0x19c97154), v35
    0x1b824: v1b824(0x1fe24) = CONST 
    0x1b844: JUMPI v1b824(0x1fe24), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x20824]
    =================================
    0x58: v58(0x3ccfd60b) = CONST 
    0x5d: v5d = EQ v58(0x3ccfd60b), v35
    0x1c224: v1c224(0x20824) = CONST 
    0x1c244: JUMPI v1c224(0x20824), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x21224]
    =================================
    0x63: v63(0x7a15eb8d) = CONST 
    0x68: v68 = EQ v63(0x7a15eb8d), v35
    0x1cc24: v1cc24(0x21224) = CONST 
    0x1cc44: JUMPI v1cc24(0x21224), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x1e024, 0x21c24]
    =================================
    0x6e: v6e(0xb204bb5d) = CONST 
    0x73: v73 = EQ v6e(0xb204bb5d), v35
    0x1d624: v1d624(0x21c24) = CONST 
    0x1d644: JUMPI v1d624(0x21c24), v73

    Begin block 0x1e024
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x1e044: v1e044(0x78) = CONST 
    0x1e064: CALLPRIVATE v1e044(0x78)

    Begin block 0x21c24
    prev=[0x6d], succ=[]
    =================================
    0x21c44: v21c44(0x136) = CONST 
    0x21c64: CALLPRIVATE v21c44(0x136)

    Begin block 0x21224
    prev=[0x62], succ=[]
    =================================
    0x21244: v21244(0x10d) = CONST 
    0x21264: CALLPRIVATE v21244(0x10d)

    Begin block 0x20824
    prev=[0x57], succ=[]
    =================================
    0x20844: v20844(0xf8) = CONST 
    0x20864: CALLPRIVATE v20844(0xf8)

    Begin block 0x1fe24
    prev=[0x4c], succ=[]
    =================================
    0x1fe44: v1fe44(0xcf) = CONST 
    0x1fe64: CALLPRIVATE v1fe44(0xcf)

    Begin block 0x1f424
    prev=[0x41], succ=[]
    =================================
    0x1f444: v1f444(0xa6) = CONST 
    0x1f464: CALLPRIVATE v1f444(0xa6)

    Begin block 0x1ea24
    prev=[0xd], succ=[]
    =================================
    0x1ea44: v1ea44(0x7d) = CONST 
    0x1ea64: CALLPRIVATE v1ea44(0x7d)

}

function lottoIndex()() public {
    Begin block 0x10d
    prev=[], succ=[0x114, 0x118]
    =================================
    0x10e: v10e = CALLVALUE 
    0x10f: v10f = ISZERO v10e
    0x110: v110(0x118) = CONST 
    0x113: JUMPI v110(0x118), v10f

    Begin block 0x114
    prev=[0x10d], succ=[]
    =================================
    0x114: v114(0x0) = CONST 
    0x117: REVERT v114(0x0), v114(0x0)

    Begin block 0x118
    prev=[0x10d], succ=[0x2c7]
    =================================
    0x119: v119(0x120) = CONST 
    0x11c: v11c(0x2c7) = CONST 
    0x11f: JUMP v11c(0x2c7)

    Begin block 0x2c7
    prev=[0x118], succ=[0x120]
    =================================
    0x2c8: v2c8(0x2) = CONST 
    0x2ca: v2ca = SLOAD v2c8(0x2)
    0x2cc: JUMP v119(0x120)

    Begin block 0x120
    prev=[0x2c7], succ=[]
    =================================
    0x121: v121(0x40) = CONST 
    0x123: v123 = MLOAD v121(0x40)
    0x127: MSTORE v123, v2ca
    0x128: v128(0x20) = CONST 
    0x12a: v12a = ADD v128(0x20), v123
    0x12e: v12e(0x40) = CONST 
    0x130: v130 = MLOAD v12e(0x40)
    0x133: v133 = SUB v12a, v130
    0x135: RETURN v130, v133

}

function AddTicket()() public {
    Begin block 0x136
    prev=[], succ=[0x13e]
    =================================
    0x137: v137(0x13e) = CONST 
    0x13a: v13a(0x2cd) = CONST 
    0x13d: CALLPRIVATE v13a(0x2cd), v137(0x13e)

    Begin block 0x13e
    prev=[0x136], succ=[]
    =================================
    0x13f: STOP 

}

function 0x140(v140arg0) private {
    Begin block 0x140
    prev=[], succ=[0x19c, 0xcc94]
    =================================
    0x141: v141(0x0) = CONST 
    0x146: v146 = CALLER 
    0x147: v147(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c: v15c = AND v147(0xffffffffffffffffffffffffffffffffffffffff), v146
    0x15d: v15d(0x7) = CONST 
    0x15f: v15f(0x0) = CONST 
    0x162: v162 = SLOAD v15d(0x7)
    0x164: v164(0x100) = CONST 
    0x167: v167(0x1) = EXP v164(0x100), v15f(0x0)
    0x169: v169 = DIV v162, v167(0x1)
    0x16a: v16a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17f: v17f = AND v16a(0xffffffffffffffffffffffffffffffffffffffff), v169
    0x180: v180(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195: v195 = AND v180(0xffffffffffffffffffffffffffffffffffffffff), v17f
    0x196: v196 = EQ v195, v15c
    0x197: v197 = ISZERO v196
    0x198: v198(0xcc94) = CONST 
    0x19b: JUMPI v198(0xcc94), v197

    Begin block 0x19c
    prev=[0x140], succ=[0xccdb]
    =================================
    0x19c: v19c = ADDRESS 
    0x19d: v19d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b2: v1b2 = AND v19d(0xffffffffffffffffffffffffffffffffffffffff), v19c
    0x1b3: v1b3 = BALANCE v1b2
    0xc1a: vc1a(0xccdb) = CONST 
    0xc3a: JUMP vc1a(0xccdb)

    Begin block 0xccdb
    prev=[0x19c], succ=[]
    =================================
    0xcce0: RETURNPRIVATE v140arg0, v1b3

    Begin block 0xcc94
    prev=[0x140], succ=[]
    =================================
    0xcc99: RETURNPRIVATE v140arg0, v141(0x0)

}

function 0x1cf(v1cfarg0) private {
    Begin block 0x1cf
    prev=[], succ=[0x227, 0x22b]
    =================================
    0x1d0: v1d0 = CALLER 
    0x1d1: v1d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e6: v1e6 = AND v1d1(0xffffffffffffffffffffffffffffffffffffffff), v1d0
    0x1e7: v1e7(0x7) = CONST 
    0x1e9: v1e9(0x0) = CONST 
    0x1ec: v1ec = SLOAD v1e7(0x7)
    0x1ee: v1ee(0x100) = CONST 
    0x1f1: v1f1(0x1) = EXP v1ee(0x100), v1e9(0x0)
    0x1f3: v1f3 = DIV v1ec, v1f1(0x1)
    0x1f4: v1f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x209: v209 = AND v1f4(0xffffffffffffffffffffffffffffffffffffffff), v1f3
    0x20a: v20a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f: v21f = AND v20a(0xffffffffffffffffffffffffffffffffffffffff), v209
    0x220: v220 = EQ v21f, v1e6
    0x221: v221 = ISZERO v220
    0x222: v222 = ISZERO v221
    0x223: v223(0x22b) = CONST 
    0x226: JUMPI v223(0x22b), v222

    Begin block 0x227
    prev=[0x1cf], succ=[]
    =================================
    0x227: v227(0x0) = CONST 
    0x22a: REVERT v227(0x0), v227(0x0)

    Begin block 0x22b
    prev=[0x1cf], succ=[0x2c1, 0x2c5]
    =================================
    0x22c: v22c(0x1) = CONST 
    0x22e: v22e(0x2) = CONST 
    0x230: v230(0x0) = CONST 
    0x234: v234 = SLOAD v22e(0x2)
    0x235: v235 = ADD v234, v22c(0x1)
    0x23b: SSTORE v22e(0x2), v235
    0x23d: v23d(0x0) = CONST 
    0x23f: v23f(0x5) = CONST 
    0x243: SSTORE v23f(0x5), v23d(0x0)
    0x245: v245(0x0) = CONST 
    0x247: v247(0x6) = CONST 
    0x24b: SSTORE v247(0x6), v245(0x0)
    0x24d: v24d(0x7) = CONST 
    0x24f: v24f(0x0) = CONST 
    0x252: v252 = SLOAD v24d(0x7)
    0x254: v254(0x100) = CONST 
    0x257: v257(0x1) = EXP v254(0x100), v24f(0x0)
    0x259: v259 = DIV v252, v257(0x1)
    0x25a: v25a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26f: v26f = AND v25a(0xffffffffffffffffffffffffffffffffffffffff), v259
    0x270: v270(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x285: v285 = AND v270(0xffffffffffffffffffffffffffffffffffffffff), v26f
    0x286: v286(0x8fc) = CONST 
    0x289: v289 = ADDRESS 
    0x28a: v28a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29f: v29f = AND v28a(0xffffffffffffffffffffffffffffffffffffffff), v289
    0x2a0: v2a0 = BALANCE v29f
    0x2a3: v2a3 = ISZERO v2a0
    0x2a4: v2a4 = MUL v2a3, v286(0x8fc)
    0x2a6: v2a6(0x40) = CONST 
    0x2a8: v2a8 = MLOAD v2a6(0x40)
    0x2a9: v2a9(0x0) = CONST 
    0x2ab: v2ab(0x40) = CONST 
    0x2ad: v2ad = MLOAD v2ab(0x40)
    0x2b0: v2b0 = SUB v2a8, v2ad
    0x2b5: v2b5 = CALL v2a4, v285, v2a0, v2ad, v2b0, v2ad, v2a9(0x0)
    0x2bb: v2bb = ISZERO v2b5
    0x2bc: v2bc = ISZERO v2bb
    0x2bd: v2bd(0x2c5) = CONST 
    0x2c0: JUMPI v2bd(0x2c5), v2bc

    Begin block 0x2c1
    prev=[0x22b], succ=[]
    =================================
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: REVERT v2c1(0x0), v2c1(0x0)

    Begin block 0x2c5
    prev=[0x22b], succ=[]
    =================================
    0x2c6: RETURNPRIVATE v1cfarg0

}

function 0x2cd(v2cdarg0) private {
    Begin block 0x2cd
    prev=[], succ=[0x2db, 0x2df]
    =================================
    0x2ce: v2ce(0x0) = CONST 
    0x2d0: v2d0(0x1) = CONST 
    0x2d2: v2d2 = SLOAD v2d0(0x1)
    0x2d3: v2d3 = CALLVALUE 
    0x2d4: v2d4 = EQ v2d3, v2d2
    0x2d5: v2d5 = ISZERO v2d4
    0x2d6: v2d6 = ISZERO v2d5
    0x2d7: v2d7(0x2df) = CONST 
    0x2da: JUMPI v2d7(0x2df), v2d6

    Begin block 0x2db
    prev=[0x2cd], succ=[]
    =================================
    0x2db: v2db(0x0) = CONST 
    0x2de: REVERT v2db(0x0), v2db(0x0)

    Begin block 0x2df
    prev=[0x2cd], succ=[0x2ed, 0x2f1]
    =================================
    0x2e0: v2e0(0x0) = CONST 
    0x2e2: v2e2 = SLOAD v2e0(0x0)
    0x2e3: v2e3(0x5) = CONST 
    0x2e5: v2e5 = SLOAD v2e3(0x5)
    0x2e6: v2e6 = LT v2e5, v2e2
    0x2e7: v2e7 = ISZERO v2e6
    0x2e8: v2e8 = ISZERO v2e7
    0x2e9: v2e9(0x2f1) = CONST 
    0x2ec: JUMPI v2e9(0x2f1), v2e8

    Begin block 0x2ed
    prev=[0x2df], succ=[]
    =================================
    0x2ed: v2ed(0x0) = CONST 
    0x2f0: REVERT v2ed(0x0), v2ed(0x0)

    Begin block 0x2f1
    prev=[0x2df], succ=[0x37d, 0xccb9]
    =================================
    0x2f2: v2f2 = TIMESTAMP 
    0x2f3: v2f3(0x3) = CONST 
    0x2f7: SSTORE v2f3(0x3), v2f2
    0x2f9: v2f9(0x1) = CONST 
    0x2fb: v2fb(0x5) = CONST 
    0x2fd: v2fd(0x0) = CONST 
    0x301: v301 = SLOAD v2fb(0x5)
    0x302: v302 = ADD v301, v2f9(0x1)
    0x308: SSTORE v2fb(0x5), v302
    0x30a: v30a(0x1) = CONST 
    0x30c: v30c = SLOAD v30a(0x1)
    0x30d: v30d(0x6) = CONST 
    0x30f: v30f(0x0) = CONST 
    0x313: v313 = SLOAD v30d(0x6)
    0x314: v314 = ADD v313, v30c
    0x31a: SSTORE v30d(0x6), v314
    0x31c: v31c(0x0) = CONST 
    0x31e: v31e = SLOAD v31c(0x0)
    0x31f: v31f(0x5) = CONST 
    0x321: v321 = SLOAD v31f(0x5)
    0x322: v322 = EQ v321, v31e
    0x325: v325 = CALLER 
    0x326: v326(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33b: v33b = AND v326(0xffffffffffffffffffffffffffffffffffffffff), v325
    0x33c: v33c(0x23de19158786940de5dda06fd0b7b6cb38f4a275de8e5aa97841291762e9892c) = CONST 
    0x35e: v35e(0x40) = CONST 
    0x360: v360 = MLOAD v35e(0x40)
    0x363: v363 = ISZERO v322
    0x364: v364 = ISZERO v363
    0x365: v365 = ISZERO v364
    0x366: v366 = ISZERO v365
    0x368: MSTORE v360, v366
    0x369: v369(0x20) = CONST 
    0x36b: v36b = ADD v369(0x20), v360
    0x36f: v36f(0x40) = CONST 
    0x371: v371 = MLOAD v36f(0x40)
    0x374: v374 = SUB v36b, v371
    0x376: LOG2 v371, v374, v33c(0x23de19158786940de5dda06fd0b7b6cb38f4a275de8e5aa97841291762e9892c), v33b
    0x378: v378 = ISZERO v322
    0x379: v379(0xccb9) = CONST 
    0x37c: JUMPI v379(0xccb9), v378

    Begin block 0x37d
    prev=[0x2f1], succ=[0x385]
    =================================
    0x37d: v37d(0x385) = CONST 
    0x380: v380 = CALLER 
    0x381: v381(0x389) = CONST 
    0x384: CALLPRIVATE v381(0x389), v380, v37d(0x385)

    Begin block 0x385
    prev=[0x37d], succ=[0xcd00]
    =================================
    0x161a: v161a(0xcd00) = CONST 
    0x163a: JUMP v161a(0xcd00)

    Begin block 0xcd00
    prev=[0x385], succ=[]
    =================================
    0xcd02: RETURNPRIVATE v2cdarg0

    Begin block 0xccb9
    prev=[0x2f1], succ=[]
    =================================
    0xccbb: RETURNPRIVATE v2cdarg0

}

function 0x389(v389arg0, v389arg1) private {
    Begin block 0x389
    prev=[], succ=[0x39a, 0x39e]
    =================================
    0x38a: v38a(0x0) = CONST 
    0x38d: v38d(0x0) = CONST 
    0x38f: v38f = SLOAD v38d(0x0)
    0x390: v390(0x5) = CONST 
    0x392: v392 = SLOAD v390(0x5)
    0x393: v393 = EQ v392, v38f
    0x394: v394 = ISZERO v393
    0x395: v395 = ISZERO v394
    0x396: v396(0x39e) = CONST 
    0x399: JUMPI v396(0x39e), v395

    Begin block 0x39a
    prev=[0x389], succ=[]
    =================================
    0x39a: v39a(0x0) = CONST 
    0x39d: REVERT v39a(0x0), v39a(0x0)

    Begin block 0x39e
    prev=[0x389], succ=[0x3ae, 0x3af]
    =================================
    0x39f: v39f(0x64) = CONST 
    0x3a1: v3a1(0x6) = CONST 
    0x3a3: v3a3 = SLOAD v3a1(0x6)
    0x3a4: v3a4(0x6) = CONST 
    0x3a6: v3a6 = MUL v3a4(0x6), v3a3
    0x3a8: v3a8(0x0) = ISZERO v39f(0x64)
    0x3a9: v3a9(0x1) = ISZERO v3a8(0x0)
    0x3aa: v3aa(0x3af) = CONST 
    0x3ad: JUMPI v3aa(0x3af), v3a9(0x1)

    Begin block 0x3ae
    prev=[0x39e], succ=[]
    =================================
    0x3ae: THROW 

    Begin block 0x3af
    prev=[0x39e], succ=[0x448, 0x44f]
    =================================
    0x3b0: v3b0 = DIV v3a6, v39f(0x64)
    0x3b4: v3b4(0x6) = CONST 
    0x3b6: v3b6 = SLOAD v3b4(0x6)
    0x3b7: v3b7 = SUB v3b6, v3b0
    0x3ba: v3ba(0x2) = CONST 
    0x3bc: v3bc = SLOAD v3ba(0x2)
    0x3bd: v3bd = CALLER 
    0x3be: v3be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d3: v3d3 = AND v3be(0xffffffffffffffffffffffffffffffffffffffff), v3bd
    0x3d4: v3d4(0xdc5dff36369474a27c3e9316fd6e5682d3eed3a3c023aa2a2ebcb553c954d387) = CONST 
    0x3f6: v3f6(0x40) = CONST 
    0x3f8: v3f8 = MLOAD v3f6(0x40)
    0x3fc: MSTORE v3f8, v3b7
    0x3fd: v3fd(0x20) = CONST 
    0x3ff: v3ff = ADD v3fd(0x20), v3f8
    0x403: v403(0x40) = CONST 
    0x405: v405 = MLOAD v403(0x40)
    0x408: v408 = SUB v3ff, v405
    0x40a: LOG3 v405, v408, v3d4(0xdc5dff36369474a27c3e9316fd6e5682d3eed3a3c023aa2a2ebcb553c954d387), v3d3, v3bc
    0x40b: v40b(0x1) = CONST 
    0x40d: v40d(0x2) = CONST 
    0x40f: v40f(0x0) = CONST 
    0x413: v413 = SLOAD v40d(0x2)
    0x414: v414 = ADD v413, v40b(0x1)
    0x41a: SSTORE v40d(0x2), v414
    0x41c: v41c(0x0) = CONST 
    0x41e: v41e(0x5) = CONST 
    0x422: SSTORE v41e(0x5), v41c(0x0)
    0x424: v424(0x0) = CONST 
    0x426: v426(0x6) = CONST 
    0x42a: SSTORE v426(0x6), v424(0x0)
    0x42c: v42c(0x0) = CONST 
    0x42e: v42e(0x4) = CONST 
    0x430: v430(0x0) = CONST 
    0x433: v433 = SLOAD v42e(0x4)
    0x435: v435(0x100) = CONST 
    0x438: v438(0x1) = EXP v435(0x100), v430(0x0)
    0x43a: v43a = DIV v433, v438(0x1)
    0x43b: v43b(0xff) = CONST 
    0x43d: v43d = AND v43b(0xff), v43a
    0x43e: v43e(0xff) = CONST 
    0x440: v440 = AND v43e(0xff), v43d
    0x441: v441 = EQ v440, v42c(0x0)
    0x443: v443 = ISZERO v441
    0x444: v444(0x44f) = CONST 
    0x447: JUMPI v444(0x44f), v443

    Begin block 0x448
    prev=[0x3af], succ=[0x44f]
    =================================
    0x449: v449(0x14) = CONST 
    0x44b: v44b(0x0) = CONST 
    0x44d: v44d = SLOAD v44b(0x0)
    0x44e: v44e = LT v44d, v449(0x14)
    0x201a: v201a(0x44f) = CONST 
    0x203a: JUMP v201a(0x44f)

    Begin block 0x44f
    prev=[0x3af, 0x448], succ=[0x455, 0x465]
    =================================
    0x44f_0x0: v44f_0 = PHI v441, v44e
    0x450: v450 = ISZERO v44f_0
    0x451: v451(0x465) = CONST 
    0x454: JUMPI v451(0x465), v450

    Begin block 0x455
    prev=[0x44f], succ=[0x465]
    =================================
    0x455: v455(0x1) = CONST 
    0x457: v457(0x0) = CONST 
    0x45c: v45c = SLOAD v457(0x0)
    0x45d: v45d = ADD v45c, v455(0x1)
    0x463: SSTORE v457(0x0), v45d
    0x2a1a: v2a1a(0x465) = CONST 
    0x2a3a: JUMP v2a1a(0x465)

    Begin block 0x465
    prev=[0x44f, 0x455], succ=[0x482, 0x489]
    =================================
    0x466: v466(0x1) = CONST 
    0x468: v468(0x4) = CONST 
    0x46a: v46a(0x0) = CONST 
    0x46d: v46d = SLOAD v468(0x4)
    0x46f: v46f(0x100) = CONST 
    0x472: v472(0x1) = EXP v46f(0x100), v46a(0x0)
    0x474: v474 = DIV v46d, v472(0x1)
    0x475: v475(0xff) = CONST 
    0x477: v477 = AND v475(0xff), v474
    0x478: v478(0xff) = CONST 
    0x47a: v47a = AND v478(0xff), v477
    0x47b: v47b = EQ v47a, v466(0x1)
    0x47d: v47d = ISZERO v47b
    0x47e: v47e(0x489) = CONST 
    0x481: JUMPI v47e(0x489), v47d

    Begin block 0x482
    prev=[0x465], succ=[0x489]
    =================================
    0x483: v483(0xa) = CONST 
    0x485: v485(0x0) = CONST 
    0x487: v487 = SLOAD v485(0x0)
    0x488: v488 = GT v487, v483(0xa)
    0x341a: v341a(0x489) = CONST 
    0x343a: JUMP v341a(0x489)

    Begin block 0x489
    prev=[0x465, 0x482], succ=[0x48f, 0x49f]
    =================================
    0x489_0x0: v489_0 = PHI v47b, v488
    0x48a: v48a = ISZERO v489_0
    0x48b: v48b(0x49f) = CONST 
    0x48e: JUMPI v48b(0x49f), v48a

    Begin block 0x48f
    prev=[0x489], succ=[0x49f]
    =================================
    0x48f: v48f(0x1) = CONST 
    0x491: v491(0x0) = CONST 
    0x496: v496 = SLOAD v491(0x0)
    0x497: v497 = SUB v496, v48f(0x1)
    0x49d: SSTORE v491(0x0), v497
    0x3e1a: v3e1a(0x49f) = CONST 
    0x3e3a: JUMP v3e1a(0x49f)

    Begin block 0x49f
    prev=[0x489, 0x48f], succ=[0x4bc, 0x4c3]
    =================================
    0x4a0: v4a0(0x0) = CONST 
    0x4a2: v4a2(0x4) = CONST 
    0x4a4: v4a4(0x0) = CONST 
    0x4a7: v4a7 = SLOAD v4a2(0x4)
    0x4a9: v4a9(0x100) = CONST 
    0x4ac: v4ac(0x1) = EXP v4a9(0x100), v4a4(0x0)
    0x4ae: v4ae = DIV v4a7, v4ac(0x1)
    0x4af: v4af(0xff) = CONST 
    0x4b1: v4b1 = AND v4af(0xff), v4ae
    0x4b2: v4b2(0xff) = CONST 
    0x4b4: v4b4 = AND v4b2(0xff), v4b1
    0x4b5: v4b5 = EQ v4b4, v4a0(0x0)
    0x4b7: v4b7 = ISZERO v4b5
    0x4b8: v4b8(0x4c3) = CONST 
    0x4bb: JUMPI v4b8(0x4c3), v4b7

    Begin block 0x4bc
    prev=[0x49f], succ=[0x4c3]
    =================================
    0x4bd: v4bd(0x14) = CONST 
    0x4bf: v4bf(0x0) = CONST 
    0x4c1: v4c1 = SLOAD v4bf(0x0)
    0x4c2: v4c2 = EQ v4c1, v4bd(0x14)
    0x481a: v481a(0x4c3) = CONST 
    0x483a: JUMP v481a(0x4c3)

    Begin block 0x4c3
    prev=[0x49f, 0x4bc], succ=[0x4c9, 0x4e5]
    =================================
    0x4c3_0x0: v4c3_0 = PHI v4b5, v4c2
    0x4c4: v4c4 = ISZERO v4c3_0
    0x4c5: v4c5(0x4e5) = CONST 
    0x4c8: JUMPI v4c5(0x4e5), v4c4

    Begin block 0x4c9
    prev=[0x4c3], succ=[0x4e5]
    =================================
    0x4c9: v4c9(0x1) = CONST 
    0x4cb: v4cb(0x4) = CONST 
    0x4cd: v4cd(0x0) = CONST 
    0x4cf: v4cf(0x100) = CONST 
    0x4d2: v4d2(0x1) = EXP v4cf(0x100), v4cd(0x0)
    0x4d4: v4d4 = SLOAD v4cb(0x4)
    0x4d6: v4d6(0xff) = CONST 
    0x4d8: v4d8(0xff) = MUL v4d6(0xff), v4d2(0x1)
    0x4d9: v4d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v4d8(0xff)
    0x4da: v4da = AND v4d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v4d4
    0x4dd: v4dd(0xff) = CONST 
    0x4df: v4df(0x1) = AND v4dd(0xff), v4c9(0x1)
    0x4e0: v4e0(0x1) = MUL v4df(0x1), v4d2(0x1)
    0x4e1: v4e1 = OR v4e0(0x1), v4da
    0x4e3: SSTORE v4cb(0x4), v4e1
    0x521a: v521a(0x4e5) = CONST 
    0x523a: JUMP v521a(0x4e5)

    Begin block 0x4e5
    prev=[0x4c3, 0x4c9], succ=[0x502, 0x509]
    =================================
    0x4e6: v4e6(0x1) = CONST 
    0x4e8: v4e8(0x4) = CONST 
    0x4ea: v4ea(0x0) = CONST 
    0x4ed: v4ed = SLOAD v4e8(0x4)
    0x4ef: v4ef(0x100) = CONST 
    0x4f2: v4f2(0x1) = EXP v4ef(0x100), v4ea(0x0)
    0x4f4: v4f4 = DIV v4ed, v4f2(0x1)
    0x4f5: v4f5(0xff) = CONST 
    0x4f7: v4f7 = AND v4f5(0xff), v4f4
    0x4f8: v4f8(0xff) = CONST 
    0x4fa: v4fa = AND v4f8(0xff), v4f7
    0x4fb: v4fb = EQ v4fa, v4e6(0x1)
    0x4fd: v4fd = ISZERO v4fb
    0x4fe: v4fe(0x509) = CONST 
    0x501: JUMPI v4fe(0x509), v4fd

    Begin block 0x502
    prev=[0x4e5], succ=[0x509]
    =================================
    0x503: v503(0xa) = CONST 
    0x505: v505(0x0) = CONST 
    0x507: v507 = SLOAD v505(0x0)
    0x508: v508 = EQ v507, v503(0xa)
    0x5c1a: v5c1a(0x509) = CONST 
    0x5c3a: JUMP v5c1a(0x509)

    Begin block 0x509
    prev=[0x4e5, 0x502], succ=[0x50f, 0x52b]
    =================================
    0x509_0x0: v509_0 = PHI v4fb, v508
    0x50a: v50a = ISZERO v509_0
    0x50b: v50b(0x52b) = CONST 
    0x50e: JUMPI v50b(0x52b), v50a

    Begin block 0x50f
    prev=[0x509], succ=[0x52b]
    =================================
    0x50f: v50f(0x0) = CONST 
    0x511: v511(0x4) = CONST 
    0x513: v513(0x0) = CONST 
    0x515: v515(0x100) = CONST 
    0x518: v518(0x1) = EXP v515(0x100), v513(0x0)
    0x51a: v51a = SLOAD v511(0x4)
    0x51c: v51c(0xff) = CONST 
    0x51e: v51e(0xff) = MUL v51c(0xff), v518(0x1)
    0x51f: v51f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v51e(0xff)
    0x520: v520 = AND v51f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v51a
    0x523: v523(0xff) = CONST 
    0x525: v525(0x0) = AND v523(0xff), v50f(0x0)
    0x526: v526(0x0) = MUL v525(0x0), v518(0x1)
    0x527: v527 = OR v526(0x0), v520
    0x529: SSTORE v511(0x4), v527
    0x661a: v661a(0x52b) = CONST 
    0x663a: JUMP v661a(0x52b)

    Begin block 0x52b
    prev=[0x509, 0x50f], succ=[0x589, 0x58d]
    =================================
    0x52c: v52c(0x7) = CONST 
    0x52e: v52e(0x0) = CONST 
    0x531: v531 = SLOAD v52c(0x7)
    0x533: v533(0x100) = CONST 
    0x536: v536(0x1) = EXP v533(0x100), v52e(0x0)
    0x538: v538 = DIV v531, v536(0x1)
    0x539: v539(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54e: v54e = AND v539(0xffffffffffffffffffffffffffffffffffffffff), v538
    0x54f: v54f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x564: v564 = AND v54f(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x565: v565(0x8fc) = CONST 
    0x56b: v56b = ISZERO v3b0
    0x56c: v56c = MUL v56b, v565(0x8fc)
    0x56e: v56e(0x40) = CONST 
    0x570: v570 = MLOAD v56e(0x40)
    0x571: v571(0x0) = CONST 
    0x573: v573(0x40) = CONST 
    0x575: v575 = MLOAD v573(0x40)
    0x578: v578 = SUB v570, v575
    0x57d: v57d = CALL v56c, v564, v3b0, v575, v578, v575, v571(0x0)
    0x583: v583 = ISZERO v57d
    0x584: v584 = ISZERO v583
    0x585: v585(0x58d) = CONST 
    0x588: JUMPI v585(0x58d), v584

    Begin block 0x589
    prev=[0x52b], succ=[]
    =================================
    0x589: v589(0x0) = CONST 
    0x58c: REVERT v589(0x0), v589(0x0)

    Begin block 0x58d
    prev=[0x52b], succ=[0x5c9, 0x5cd]
    =================================
    0x58f: v58f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a4: v5a4 = AND v58f(0xffffffffffffffffffffffffffffffffffffffff), v389arg0
    0x5a5: v5a5(0x8fc) = CONST 
    0x5ab: v5ab = ISZERO v3b7
    0x5ac: v5ac = MUL v5ab, v5a5(0x8fc)
    0x5ae: v5ae(0x40) = CONST 
    0x5b0: v5b0 = MLOAD v5ae(0x40)
    0x5b1: v5b1(0x0) = CONST 
    0x5b3: v5b3(0x40) = CONST 
    0x5b5: v5b5 = MLOAD v5b3(0x40)
    0x5b8: v5b8 = SUB v5b0, v5b5
    0x5bd: v5bd = CALL v5ac, v5a4, v3b7, v5b5, v5b8, v5b5, v5b1(0x0)
    0x5c3: v5c3 = ISZERO v5bd
    0x5c4: v5c4 = ISZERO v5c3
    0x5c5: v5c5(0x5cd) = CONST 
    0x5c8: JUMPI v5c5(0x5cd), v5c4

    Begin block 0x5c9
    prev=[0x58d], succ=[]
    =================================
    0x5c9: v5c9(0x0) = CONST 
    0x5cc: REVERT v5c9(0x0), v5c9(0x0)

    Begin block 0x5cd
    prev=[0x58d], succ=[]
    =================================
    0x5d1: RETURNPRIVATE v389arg1

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[]
    =================================
    0x79: v79(0x0) = CONST 
    0x7c: REVERT v79(0x0), v79(0x0)

}

function getBalance()() public {
    Begin block 0x7d
    prev=[], succ=[0x84, 0x88]
    =================================
    0x7e: v7e = CALLVALUE 
    0x7f: v7f = ISZERO v7e
    0x80: v80(0x88) = CONST 
    0x83: JUMPI v80(0x88), v7f

    Begin block 0x84
    prev=[0x7d], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

    Begin block 0x88
    prev=[0x7d], succ=[0x90]
    =================================
    0x89: v89(0x90) = CONST 
    0x8c: v8c(0x140) = CONST 
    0x8f: v8f_0 = CALLPRIVATE v8c(0x140), v89(0x90)

    Begin block 0x90
    prev=[0x88], succ=[]
    =================================
    0x91: v91(0x40) = CONST 
    0x93: v93 = MLOAD v91(0x40)
    0x97: MSTORE v93, v8f_0
    0x98: v98(0x20) = CONST 
    0x9a: v9a = ADD v98(0x20), v93
    0x9e: v9e(0x40) = CONST 
    0xa0: va0 = MLOAD v9e(0x40)
    0xa3: va3 = SUB v9a, va0
    0xa5: RETURN va0, va3

}

function ticketPrice()() public {
    Begin block 0xa6
    prev=[], succ=[0xad, 0xb1]
    =================================
    0xa7: va7 = CALLVALUE 
    0xa8: va8 = ISZERO va7
    0xa9: va9(0xb1) = CONST 
    0xac: JUMPI va9(0xb1), va8

    Begin block 0xad
    prev=[0xa6], succ=[]
    =================================
    0xad: vad(0x0) = CONST 
    0xb0: REVERT vad(0x0), vad(0x0)

    Begin block 0xb1
    prev=[0xa6], succ=[0x1bc]
    =================================
    0xb2: vb2(0xb9) = CONST 
    0xb5: vb5(0x1bc) = CONST 
    0xb8: JUMP vb5(0x1bc)

    Begin block 0x1bc
    prev=[0xb1], succ=[0xb9]
    =================================
    0x1bd: v1bd(0x1) = CONST 
    0x1bf: v1bf = SLOAD v1bd(0x1)
    0x1c1: JUMP vb2(0xb9)

    Begin block 0xb9
    prev=[0x1bc], succ=[]
    =================================
    0xba: vba(0x40) = CONST 
    0xbc: vbc = MLOAD vba(0x40)
    0xc0: MSTORE vbc, v1bf
    0xc1: vc1(0x20) = CONST 
    0xc3: vc3 = ADD vc1(0x20), vbc
    0xc7: vc7(0x40) = CONST 
    0xc9: vc9 = MLOAD vc7(0x40)
    0xcc: vcc = SUB vc3, vc9
    0xce: RETURN vc9, vcc

}

function getLastTicketTime()() public {
    Begin block 0xcf
    prev=[], succ=[0xd6, 0xda]
    =================================
    0xd0: vd0 = CALLVALUE 
    0xd1: vd1 = ISZERO vd0
    0xd2: vd2(0xda) = CONST 
    0xd5: JUMPI vd2(0xda), vd1

    Begin block 0xd6
    prev=[0xcf], succ=[]
    =================================
    0xd6: vd6(0x0) = CONST 
    0xd9: REVERT vd6(0x0), vd6(0x0)

    Begin block 0xda
    prev=[0xcf], succ=[0x1c2]
    =================================
    0xdb: vdb(0xe2) = CONST 
    0xde: vde(0x1c2) = CONST 
    0xe1: JUMP vde(0x1c2)

    Begin block 0x1c2
    prev=[0xda], succ=[0xe2]
    =================================
    0x1c3: v1c3(0x0) = CONST 
    0x1c5: v1c5(0x3) = CONST 
    0x1c7: v1c7 = SLOAD v1c5(0x3)
    0x1ce: JUMP vdb(0xe2)

    Begin block 0xe2
    prev=[0x1c2], succ=[]
    =================================
    0xe3: ve3(0x40) = CONST 
    0xe5: ve5 = MLOAD ve3(0x40)
    0xe9: MSTORE ve5, v1c7
    0xea: vea(0x20) = CONST 
    0xec: vec = ADD vea(0x20), ve5
    0xf0: vf0(0x40) = CONST 
    0xf2: vf2 = MLOAD vf0(0x40)
    0xf5: vf5 = SUB vec, vf2
    0xf7: RETURN vf2, vf5

}

function withdraw()() public {
    Begin block 0xf8
    prev=[], succ=[0xff, 0x103]
    =================================
    0xf9: vf9 = CALLVALUE 
    0xfa: vfa = ISZERO vf9
    0xfb: vfb(0x103) = CONST 
    0xfe: JUMPI vfb(0x103), vfa

    Begin block 0xff
    prev=[0xf8], succ=[]
    =================================
    0xff: vff(0x0) = CONST 
    0x102: REVERT vff(0x0), vff(0x0)

    Begin block 0x103
    prev=[0xf8], succ=[0x10b]
    =================================
    0x104: v104(0x10b) = CONST 
    0x107: v107(0x1cf) = CONST 
    0x10a: CALLPRIVATE v107(0x1cf), v104(0x10b)

    Begin block 0x10b
    prev=[0x103], succ=[]
    =================================
    0x10c: STOP 

}

