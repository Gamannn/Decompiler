// ---- Gigahorse recovered facts ----
// Contract: b04_contract_181
// Public functions (4):
//   changeOwner(address)  [0xa6f9dae1]
//   fallback()  [0x00000000]
//   makeWish(string)  [0x859a8bc]
//   withdrawAll()  [0x853828b6]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// Access-guarded functions (1):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x4ed8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x26d8: v26d8(0x4ed8) = CONST 
    0x26f8: JUMPI v26d8(0x4ed8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x58d8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x859a8bc) = CONST 
    0x3c: v3c = EQ v37(0x859a8bc), v35
    0x30d8: v30d8(0x58d8) = CONST 
    0x30f8: JUMPI v30d8(0x58d8), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x62d8]
    =================================
    0x42: v42(0x853828b6) = CONST 
    0x47: v47 = EQ v42(0x853828b6), v35
    0x3ad8: v3ad8(0x62d8) = CONST 
    0x3af8: JUMPI v3ad8(0x62d8), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x4ed8, 0x6cd8]
    =================================
    0x4d: v4d(0xa6f9dae1) = CONST 
    0x52: v52 = EQ v4d(0xa6f9dae1), v35
    0x44d8: v44d8(0x6cd8) = CONST 
    0x44f8: JUMPI v44d8(0x6cd8), v52

    Begin block 0x4ed8
    prev=[0x0, 0x4c], succ=[]
    =================================
    0x4ef8: v4ef8(0x57) = CONST 
    0x4f18: CALLPRIVATE v4ef8(0x57)

    Begin block 0x6cd8
    prev=[0x4c], succ=[]
    =================================
    0x6cf8: v6cf8(0xcf) = CONST 
    0x6d18: CALLPRIVATE v6cf8(0xcf)

    Begin block 0x62d8
    prev=[0x41], succ=[]
    =================================
    0x62f8: v62f8(0xb8) = CONST 
    0x6318: CALLPRIVATE v62f8(0xb8)

    Begin block 0x58d8
    prev=[0xd], succ=[]
    =================================
    0x58f8: v58f8(0x5c) = CONST 
    0x5918: CALLPRIVATE v58f8(0x5c)

}

function 0x1d0(v1d0arg0) private {
    Begin block 0x1d0
    prev=[], succ=[0x227, 0x2ba]
    =================================
    0x1d1: v1d1(0x0) = CONST 
    0x1d5: v1d5 = SLOAD v1d1(0x0)
    0x1d7: v1d7(0x100) = CONST 
    0x1da: v1da(0x1) = EXP v1d7(0x100), v1d1(0x0)
    0x1dc: v1dc = DIV v1d5, v1da(0x1)
    0x1dd: v1dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f2: v1f2 = AND v1dd(0xffffffffffffffffffffffffffffffffffffffff), v1dc
    0x1f3: v1f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x208: v208 = AND v1f3(0xffffffffffffffffffffffffffffffffffffffff), v1f2
    0x209: v209 = CALLER 
    0x20a: v20a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f: v21f = AND v20a(0xffffffffffffffffffffffffffffffffffffffff), v209
    0x220: v220 = EQ v21f, v208
    0x221: v221 = ISZERO v220
    0x222: v222 = ISZERO v221
    0x223: v223(0x2ba) = CONST 
    0x226: JUMPI v223(0x2ba), v222

    Begin block 0x227
    prev=[0x1d0], succ=[]
    =================================
    0x227: v227(0x40) = CONST 
    0x229: v229 = MLOAD v227(0x40)
    0x22a: v22a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x24c: MSTORE v229, v22a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x24d: v24d(0x4) = CONST 
    0x24f: v24f = ADD v24d(0x4), v229
    0x252: v252(0x20) = CONST 
    0x254: v254 = ADD v252(0x20), v24f
    0x257: v257 = SUB v254, v24f
    0x259: MSTORE v24f, v257
    0x25a: v25a(0x22) = CONST 
    0x25d: MSTORE v254, v25a(0x22)
    0x25e: v25e(0x20) = CONST 
    0x260: v260 = ADD v25e(0x20), v254
    0x262: v262(0x4f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f) = CONST 
    0x284: MSTORE v260, v262(0x4f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f)
    0x285: v285(0x20) = CONST 
    0x287: v287 = ADD v285(0x20), v260
    0x288: v288(0x6e2e000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2aa: MSTORE v287, v288(0x6e2e000000000000000000000000000000000000000000000000000000000000)
    0x2ac: v2ac(0x40) = CONST 
    0x2ae: v2ae = ADD v2ac(0x40), v260
    0x2b2: v2b2(0x40) = CONST 
    0x2b4: v2b4 = MLOAD v2b2(0x40)
    0x2b7: v2b7 = SUB v2ae, v2b4
    0x2b9: REVERT v2b4, v2b7

    Begin block 0x2ba
    prev=[0x1d0], succ=[0x32f, 0x338]
    =================================
    0x2bb: v2bb(0x0) = CONST 
    0x2bf: v2bf = SLOAD v2bb(0x0)
    0x2c1: v2c1(0x100) = CONST 
    0x2c4: v2c4(0x1) = EXP v2c1(0x100), v2bb(0x0)
    0x2c6: v2c6 = DIV v2bf, v2c4(0x1)
    0x2c7: v2c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dc: v2dc = AND v2c7(0xffffffffffffffffffffffffffffffffffffffff), v2c6
    0x2dd: v2dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f2: v2f2 = AND v2dd(0xffffffffffffffffffffffffffffffffffffffff), v2dc
    0x2f3: v2f3(0x8fc) = CONST 
    0x2f6: v2f6 = ADDRESS 
    0x2f7: v2f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30c: v30c = AND v2f7(0xffffffffffffffffffffffffffffffffffffffff), v2f6
    0x30d: v30d = BALANCE v30c
    0x310: v310 = ISZERO v30d
    0x311: v311 = MUL v310, v2f3(0x8fc)
    0x313: v313(0x40) = CONST 
    0x315: v315 = MLOAD v313(0x40)
    0x316: v316(0x0) = CONST 
    0x318: v318(0x40) = CONST 
    0x31a: v31a = MLOAD v318(0x40)
    0x31d: v31d = SUB v315, v31a
    0x322: v322 = CALL v311, v2f2, v30d, v31a, v31d, v31a, v316(0x0)
    0x328: v328 = ISZERO v322
    0x32a: v32a = ISZERO v328
    0x32b: v32b(0x338) = CONST 
    0x32e: JUMPI v32b(0x338), v32a

    Begin block 0x32f
    prev=[0x2ba], succ=[]
    =================================
    0x32f: v32f = RETURNDATASIZE 
    0x330: v330(0x0) = CONST 
    0x333: RETURNDATACOPY v330(0x0), v330(0x0), v32f
    0x334: v334 = RETURNDATASIZE 
    0x335: v335(0x0) = CONST 
    0x337: REVERT v335(0x0), v334

    Begin block 0x338
    prev=[0x2ba], succ=[]
    =================================
    0x33a: RETURNPRIVATE v1d0arg0

}

function fallback()() public {
    Begin block 0x57
    prev=[], succ=[]
    =================================
    0x58: v58(0x0) = CONST 
    0x5b: REVERT v58(0x0), v58(0x0)

}

function makeWish(string)() public {
    Begin block 0x5c
    prev=[], succ=[0x112]
    =================================
    0x5d: v5d(0xb6) = CONST 
    0x60: v60(0x4) = CONST 
    0x63: v63 = CALLDATASIZE 
    0x64: v64 = SUB v63, v60(0x4)
    0x66: v66 = ADD v60(0x4), v64
    0x6a: v6a = CALLDATALOAD v60(0x4)
    0x6c: v6c(0x20) = CONST 
    0x6e: v6e(0x24) = ADD v6c(0x20), v60(0x4)
    0x71: v71 = ADD v60(0x4), v6a
    0x73: v73 = CALLDATALOAD v71
    0x75: v75(0x20) = CONST 
    0x77: v77 = ADD v75(0x20), v71
    0x7b: v7b(0x1f) = CONST 
    0x7d: v7d = ADD v7b(0x1f), v73
    0x7e: v7e(0x20) = CONST 
    0x82: v82 = DIV v7d, v7e(0x20)
    0x83: v83 = MUL v82, v7e(0x20)
    0x84: v84(0x20) = CONST 
    0x86: v86 = ADD v84(0x20), v83
    0x87: v87(0x40) = CONST 
    0x89: v89 = MLOAD v87(0x40)
    0x8c: v8c = ADD v89, v86
    0x8d: v8d(0x40) = CONST 
    0x8f: MSTORE v8d(0x40), v8c
    0x97: MSTORE v89, v73
    0x98: v98(0x20) = CONST 
    0x9a: v9a = ADD v98(0x20), v89
    0xa0: CALLDATACOPY v9a, v77, v73
    0xa2: va2 = ADD v9a, v73
    0xb2: vb2(0x112) = CONST 
    0xb5: JUMP vb2(0x112)

    Begin block 0x112
    prev=[0x5c], succ=[0x177]
    =================================
    0x113: v113 = CALLER 
    0x114: v114(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129: v129 = AND v114(0xffffffffffffffffffffffffffffffffffffffff), v113
    0x12a: v12a(0xd4783d8bc80b8551d529f89121fef5e20156a6ee377c61fced817f0872d87110) = CONST 
    0x14c: v14c = CALLVALUE 
    0x14d: v14d(0x40) = CONST 
    0x14f: v14f = MLOAD v14d(0x40)
    0x152: v152(0x20) = CONST 
    0x154: v154 = ADD v152(0x20), v14f
    0x157: MSTORE v154, v14c
    0x158: v158(0x20) = CONST 
    0x15a: v15a = ADD v158(0x20), v154
    0x15d: v15d = SUB v15a, v14f
    0x15f: MSTORE v14f, v15d
    0x163: v163 = MLOAD v89
    0x165: MSTORE v15a, v163
    0x166: v166(0x20) = CONST 
    0x168: v168 = ADD v166(0x20), v15a
    0x16c: v16c = MLOAD v89
    0x16e: v16e(0x20) = CONST 
    0x170: v170 = ADD v16e(0x20), v89
    0x175: v175(0x0) = CONST 
    0x93c: v93c(0x177) = CONST 
    0x95c: JUMP v93c(0x177)

    Begin block 0x177
    prev=[0x112, 0x180], succ=[0x180, 0x192]
    =================================
    0x177_0x0: v177_0 = PHI v175(0x0), v18b
    0x17a: v17a = LT v177_0, v16c
    0x17b: v17b = ISZERO v17a
    0x17c: v17c(0x192) = CONST 
    0x17f: JUMPI v17c(0x192), v17b

    Begin block 0x180
    prev=[0x177], succ=[0x177]
    =================================
    0x180_0x0: v180_0 = PHI v175(0x0), v18b
    0x182: v182 = ADD v170, v180_0
    0x183: v183 = MLOAD v182
    0x186: v186 = ADD v168, v180_0
    0x187: MSTORE v186, v183
    0x188: v188(0x20) = CONST 
    0x18b: v18b = ADD v180_0, v188(0x20)
    0x18e: v18e(0x177) = CONST 
    0x191: JUMP v18e(0x177)

    Begin block 0x192
    prev=[0x177], succ=[0x1a6, 0x1bf]
    =================================
    0x19b: v19b = ADD v16c, v168
    0x19d: v19d(0x1f) = CONST 
    0x19f: v19f = AND v19d(0x1f), v16c
    0x1a1: v1a1 = ISZERO v19f
    0x1a2: v1a2(0x1bf) = CONST 
    0x1a5: JUMPI v1a2(0x1bf), v1a1

    Begin block 0x1a6
    prev=[0x192], succ=[0x1bf]
    =================================
    0x1a8: v1a8 = SUB v19b, v19f
    0x1aa: v1aa = MLOAD v1a8
    0x1ab: v1ab(0x1) = CONST 
    0x1ae: v1ae(0x20) = CONST 
    0x1b0: v1b0 = SUB v1ae(0x20), v19f
    0x1b1: v1b1(0x100) = CONST 
    0x1b4: v1b4 = EXP v1b1(0x100), v1b0
    0x1b5: v1b5 = SUB v1b4, v1ab(0x1)
    0x1b6: v1b6 = NOT v1b5
    0x1b7: v1b7 = AND v1b6, v1aa
    0x1b9: MSTORE v1a8, v1b7
    0x1ba: v1ba(0x20) = CONST 
    0x1bc: v1bc = ADD v1ba(0x20), v1a8
    0x133c: v133c(0x1bf) = CONST 
    0x135c: JUMP v133c(0x1bf)

    Begin block 0x1bf
    prev=[0x192, 0x1a6], succ=[0xb6]
    =================================
    0x1bf_0x1: v1bf_1 = PHI v19b, v1bc
    0x1c6: v1c6(0x40) = CONST 
    0x1c8: v1c8 = MLOAD v1c6(0x40)
    0x1cb: v1cb = SUB v1bf_1, v1c8
    0x1cd: LOG2 v1c8, v1cb, v12a(0xd4783d8bc80b8551d529f89121fef5e20156a6ee377c61fced817f0872d87110), v129
    0x1cf: JUMP v5d(0xb6)

    Begin block 0xb6
    prev=[0x1bf], succ=[]
    =================================
    0xb7: STOP 

}

function withdrawAll()() public {
    Begin block 0xb8
    prev=[], succ=[0xc0, 0xc4]
    =================================
    0xb9: vb9 = CALLVALUE 
    0xbb: vbb = ISZERO vb9
    0xbc: vbc(0xc4) = CONST 
    0xbf: JUMPI vbc(0xc4), vbb

    Begin block 0xc0
    prev=[0xb8], succ=[]
    =================================
    0xc0: vc0(0x0) = CONST 
    0xc3: REVERT vc0(0x0), vc0(0x0)

    Begin block 0xc4
    prev=[0xb8], succ=[0xcd]
    =================================
    0xc6: vc6(0xcd) = CONST 
    0xc9: vc9(0x1d0) = CONST 
    0xcc: CALLPRIVATE vc9(0x1d0), vc6(0xcd)

    Begin block 0xcd
    prev=[0xc4], succ=[]
    =================================
    0xce: STOP 

}

function changeOwner(address)() public {
    Begin block 0xcf
    prev=[], succ=[0xd7, 0xdb]
    =================================
    0xd0: vd0 = CALLVALUE 
    0xd2: vd2 = ISZERO vd0
    0xd3: vd3(0xdb) = CONST 
    0xd6: JUMPI vd3(0xdb), vd2

    Begin block 0xd7
    prev=[0xcf], succ=[]
    =================================
    0xd7: vd7(0x0) = CONST 
    0xda: REVERT vd7(0x0), vd7(0x0)

    Begin block 0xdb
    prev=[0xcf], succ=[0x33b]
    =================================
    0xdd: vdd(0x110) = CONST 
    0xe0: ve0(0x4) = CONST 
    0xe3: ve3 = CALLDATASIZE 
    0xe4: ve4 = SUB ve3, ve0(0x4)
    0xe6: ve6 = ADD ve0(0x4), ve4
    0xea: vea = CALLDATALOAD ve0(0x4)
    0xeb: veb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100: v100 = AND veb(0xffffffffffffffffffffffffffffffffffffffff), vea
    0x102: v102(0x20) = CONST 
    0x104: v104(0x24) = ADD v102(0x20), ve0(0x4)
    0x10c: v10c(0x33b) = CONST 
    0x10f: JUMP v10c(0x33b)

    Begin block 0x33b
    prev=[0xdb], succ=[0x392, 0x425]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x340: v340 = SLOAD v33c(0x0)
    0x342: v342(0x100) = CONST 
    0x345: v345(0x1) = EXP v342(0x100), v33c(0x0)
    0x347: v347 = DIV v340, v345(0x1)
    0x348: v348(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35d: v35d = AND v348(0xffffffffffffffffffffffffffffffffffffffff), v347
    0x35e: v35e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x373: v373 = AND v35e(0xffffffffffffffffffffffffffffffffffffffff), v35d
    0x374: v374 = CALLER 
    0x375: v375(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38a: v38a = AND v375(0xffffffffffffffffffffffffffffffffffffffff), v374
    0x38b: v38b = EQ v38a, v373
    0x38c: v38c = ISZERO v38b
    0x38d: v38d = ISZERO v38c
    0x38e: v38e(0x425) = CONST 
    0x391: JUMPI v38e(0x425), v38d

    Begin block 0x392
    prev=[0x33b], succ=[]
    =================================
    0x392: v392(0x40) = CONST 
    0x394: v394 = MLOAD v392(0x40)
    0x395: v395(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3b7: MSTORE v394, v395(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3b8: v3b8(0x4) = CONST 
    0x3ba: v3ba = ADD v3b8(0x4), v394
    0x3bd: v3bd(0x20) = CONST 
    0x3bf: v3bf = ADD v3bd(0x20), v3ba
    0x3c2: v3c2 = SUB v3bf, v3ba
    0x3c4: MSTORE v3ba, v3c2
    0x3c5: v3c5(0x22) = CONST 
    0x3c8: MSTORE v3bf, v3c5(0x22)
    0x3c9: v3c9(0x20) = CONST 
    0x3cb: v3cb = ADD v3c9(0x20), v3bf
    0x3cd: v3cd(0x4f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f) = CONST 
    0x3ef: MSTORE v3cb, v3cd(0x4f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f)
    0x3f0: v3f0(0x20) = CONST 
    0x3f2: v3f2 = ADD v3f0(0x20), v3cb
    0x3f3: v3f3(0x6e2e000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x415: MSTORE v3f2, v3f3(0x6e2e000000000000000000000000000000000000000000000000000000000000)
    0x417: v417(0x40) = CONST 
    0x419: v419 = ADD v417(0x40), v3cb
    0x41d: v41d(0x40) = CONST 
    0x41f: v41f = MLOAD v41d(0x40)
    0x422: v422 = SUB v419, v41f
    0x424: REVERT v41f, v422

    Begin block 0x425
    prev=[0x33b], succ=[0x110]
    =================================
    0x427: v427(0x0) = CONST 
    0x42a: v42a(0x100) = CONST 
    0x42d: v42d(0x1) = EXP v42a(0x100), v427(0x0)
    0x42f: v42f = SLOAD v427(0x0)
    0x431: v431(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x446: v446(0xffffffffffffffffffffffffffffffffffffffff) = MUL v431(0xffffffffffffffffffffffffffffffffffffffff), v42d(0x1)
    0x447: v447(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v446(0xffffffffffffffffffffffffffffffffffffffff)
    0x448: v448 = AND v447(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v42f
    0x44b: v44b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x460: v460 = AND v44b(0xffffffffffffffffffffffffffffffffffffffff), v100
    0x461: v461 = MUL v460, v42d(0x1)
    0x462: v462 = OR v461, v448
    0x464: SSTORE v427(0x0), v462
    0x467: JUMP vdd(0x110)

    Begin block 0x110
    prev=[0x425], succ=[]
    =================================
    0x111: STOP 

}

