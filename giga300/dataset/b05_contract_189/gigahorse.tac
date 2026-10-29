// ---- Gigahorse recovered facts ----
// Contract: b05_contract_189
// Public functions (3):
//   buyTokensWithProperEvent(address,uint8)  [0x5fc2cb39]
//   fallback()  [0x00000000]
//   withdrawMicroDivs()  [0x725da7b4]
// Storage (2 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x28ac]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xaac: vaac(0x28ac) = CONST 
    0xacc: JUMPI vaac(0x28ac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x32ac]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x5fc2cb39) = CONST 
    0x3c: v3c = EQ v37(0x5fc2cb39), v35
    0x14ac: v14ac(0x32ac) = CONST 
    0x14cc: JUMPI v14ac(0x32ac), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x28ac, 0x3cac]
    =================================
    0x42: v42(0x725da7b4) = CONST 
    0x47: v47 = EQ v42(0x725da7b4), v35
    0x1eac: v1eac(0x3cac) = CONST 
    0x1ecc: JUMPI v1eac(0x3cac), v47

    Begin block 0x28ac
    prev=[0x0, 0x41], succ=[]
    =================================
    0x28cc: v28cc(0x4c) = CONST 
    0x28ec: CALLPRIVATE v28cc(0x4c)

    Begin block 0x3cac
    prev=[0x41], succ=[]
    =================================
    0x3ccc: v3ccc(0x91) = CONST 
    0x3cec: CALLPRIVATE v3ccc(0x91)

    Begin block 0x32ac
    prev=[0xd], succ=[]
    =================================
    0x32cc: v32cc(0x4e) = CONST 
    0x32ec: CALLPRIVATE v32cc(0x4e)

}

function 0x43d(v43darg0) private {
    Begin block 0x43d
    prev=[], succ=[0x495, 0x499]
    =================================
    0x43e: v43e(0x1) = CONST 
    0x440: v440(0x0) = CONST 
    0x443: v443 = SLOAD v43e(0x1)
    0x445: v445(0x100) = CONST 
    0x448: v448(0x1) = EXP v445(0x100), v440(0x0)
    0x44a: v44a = DIV v443, v448(0x1)
    0x44b: v44b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x460: v460 = AND v44b(0xffffffffffffffffffffffffffffffffffffffff), v44a
    0x461: v461(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x476: v476 = AND v461(0xffffffffffffffffffffffffffffffffffffffff), v460
    0x477: v477 = CALLER 
    0x478: v478(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48d: v48d = AND v478(0xffffffffffffffffffffffffffffffffffffffff), v477
    0x48e: v48e = EQ v48d, v476
    0x48f: v48f = ISZERO v48e
    0x490: v490 = ISZERO v48f
    0x491: v491(0x499) = CONST 
    0x494: JUMPI v491(0x499), v490

    Begin block 0x495
    prev=[0x43d], succ=[]
    =================================
    0x495: v495(0x0) = CONST 
    0x498: REVERT v495(0x0), v495(0x0)

    Begin block 0x499
    prev=[0x43d], succ=[0x50f, 0x518]
    =================================
    0x49a: v49a(0x1) = CONST 
    0x49c: v49c(0x0) = CONST 
    0x49f: v49f = SLOAD v49a(0x1)
    0x4a1: v4a1(0x100) = CONST 
    0x4a4: v4a4(0x1) = EXP v4a1(0x100), v49c(0x0)
    0x4a6: v4a6 = DIV v49f, v4a4(0x1)
    0x4a7: v4a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bc: v4bc = AND v4a7(0xffffffffffffffffffffffffffffffffffffffff), v4a6
    0x4bd: v4bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d2: v4d2 = AND v4bd(0xffffffffffffffffffffffffffffffffffffffff), v4bc
    0x4d3: v4d3(0x8fc) = CONST 
    0x4d6: v4d6 = ADDRESS 
    0x4d7: v4d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ec: v4ec = AND v4d7(0xffffffffffffffffffffffffffffffffffffffff), v4d6
    0x4ed: v4ed = BALANCE v4ec
    0x4f0: v4f0 = ISZERO v4ed
    0x4f1: v4f1 = MUL v4f0, v4d3(0x8fc)
    0x4f3: v4f3(0x40) = CONST 
    0x4f5: v4f5 = MLOAD v4f3(0x40)
    0x4f6: v4f6(0x0) = CONST 
    0x4f8: v4f8(0x40) = CONST 
    0x4fa: v4fa = MLOAD v4f8(0x40)
    0x4fd: v4fd = SUB v4f5, v4fa
    0x502: v502 = CALL v4f1, v4d2, v4ed, v4fa, v4fd, v4fa, v4f6(0x0)
    0x508: v508 = ISZERO v502
    0x50a: v50a = ISZERO v508
    0x50b: v50b(0x518) = CONST 
    0x50e: JUMPI v50b(0x518), v50a

    Begin block 0x50f
    prev=[0x499], succ=[]
    =================================
    0x50f: v50f = RETURNDATASIZE 
    0x510: v510(0x0) = CONST 
    0x513: RETURNDATACOPY v510(0x0), v510(0x0), v50f
    0x514: v514 = RETURNDATASIZE 
    0x515: v515(0x0) = CONST 
    0x517: REVERT v515(0x0), v514

    Begin block 0x518
    prev=[0x499], succ=[]
    =================================
    0x51a: RETURNPRIVATE v43darg0

}

function fallback()() public {
    Begin block 0x4c
    prev=[], succ=[]
    =================================
    0x4d: STOP 

}

function buyTokensWithProperEvent(address,uint8)() public {
    Begin block 0x4e
    prev=[], succ=[0xa8]
    =================================
    0x4f: v4f(0x8f) = CONST 
    0x52: v52(0x4) = CONST 
    0x55: v55 = CALLDATASIZE 
    0x56: v56 = SUB v55, v52(0x4)
    0x58: v58 = ADD v52(0x4), v56
    0x5c: v5c = CALLDATALOAD v52(0x4)
    0x5d: v5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72: v72 = AND v5d(0xffffffffffffffffffffffffffffffffffffffff), v5c
    0x74: v74(0x20) = CONST 
    0x76: v76(0x24) = ADD v74(0x20), v52(0x4)
    0x7c: v7c = CALLDATALOAD v76(0x24)
    0x7d: v7d(0xff) = CONST 
    0x7f: v7f = AND v7d(0xff), v7c
    0x81: v81(0x20) = CONST 
    0x83: v83(0x44) = ADD v81(0x20), v76(0x24)
    0x8b: v8b(0xa8) = CONST 
    0x8e: JUMP v8b(0xa8)

    Begin block 0xa8
    prev=[0x4e], succ=[0x163, 0x167]
    =================================
    0xa9: va9(0x0) = CONST 
    0xac: vac(0x0) = CONST 
    0xb0: vb0 = SLOAD vac(0x0)
    0xb2: vb2(0x100) = CONST 
    0xb5: vb5(0x1) = EXP vb2(0x100), vac(0x0)
    0xb7: vb7 = DIV vb0, vb5(0x1)
    0xb8: vb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd: vcd = AND vb8(0xffffffffffffffffffffffffffffffffffffffff), vb7
    0xce: vce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3: ve3 = AND vce(0xffffffffffffffffffffffffffffffffffffffff), vcd
    0xe4: ve4(0x70a08231) = CONST 
    0xe9: ve9 = CALLER 
    0xea: vea(0x40) = CONST 
    0xec: vec = MLOAD vea(0x40)
    0xee: vee(0xffffffff) = CONST 
    0xf3: vf3(0x70a08231) = AND vee(0xffffffff), ve4(0x70a08231)
    0xf4: vf4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x112: v112(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vf4(0x100000000000000000000000000000000000000000000000000000000), vf3(0x70a08231)
    0x114: MSTORE vec, v112(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x115: v115(0x4) = CONST 
    0x117: v117 = ADD v115(0x4), vec
    0x11a: v11a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f: v12f = AND v11a(0xffffffffffffffffffffffffffffffffffffffff), ve9
    0x130: v130(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145: v145 = AND v130(0xffffffffffffffffffffffffffffffffffffffff), v12f
    0x147: MSTORE v117, v145
    0x148: v148(0x20) = CONST 
    0x14a: v14a = ADD v148(0x20), v117
    0x14e: v14e(0x20) = CONST 
    0x150: v150(0x40) = CONST 
    0x152: v152 = MLOAD v150(0x40)
    0x155: v155 = SUB v14a, v152
    0x157: v157(0x0) = CONST 
    0x15b: v15b = EXTCODESIZE ve3
    0x15c: v15c = ISZERO v15b
    0x15e: v15e = ISZERO v15c
    0x15f: v15f(0x167) = CONST 
    0x162: JUMPI v15f(0x167), v15e

    Begin block 0x163
    prev=[0xa8], succ=[]
    =================================
    0x163: v163(0x0) = CONST 
    0x166: REVERT v163(0x0), v163(0x0)

    Begin block 0x167
    prev=[0xa8], succ=[0x172, 0x17b]
    =================================
    0x169: v169 = GAS 
    0x16a: v16a = CALL v169, ve3, v157(0x0), v152, v155, v152, v14e(0x20)
    0x16b: v16b = ISZERO v16a
    0x16d: v16d = ISZERO v16b
    0x16e: v16e(0x17b) = CONST 
    0x171: JUMPI v16e(0x17b), v16d

    Begin block 0x172
    prev=[0x167], succ=[]
    =================================
    0x172: v172 = RETURNDATASIZE 
    0x173: v173(0x0) = CONST 
    0x176: RETURNDATACOPY v173(0x0), v173(0x0), v172
    0x177: v177 = RETURNDATASIZE 
    0x178: v178(0x0) = CONST 
    0x17a: REVERT v178(0x0), v177

    Begin block 0x17b
    prev=[0x167], succ=[0x18d, 0x191]
    =================================
    0x180: v180(0x40) = CONST 
    0x182: v182 = MLOAD v180(0x40)
    0x183: v183 = RETURNDATASIZE 
    0x184: v184(0x20) = CONST 
    0x187: v187 = LT v183, v184(0x20)
    0x188: v188 = ISZERO v187
    0x189: v189(0x191) = CONST 
    0x18c: JUMPI v189(0x191), v188

    Begin block 0x18d
    prev=[0x17b], succ=[]
    =================================
    0x18d: v18d(0x0) = CONST 
    0x190: REVERT v18d(0x0), v18d(0x0)

    Begin block 0x191
    prev=[0x17b], succ=[0x2b2, 0x2b6]
    =================================
    0x193: v193 = ADD v182, v183
    0x197: v197 = MLOAD v182
    0x199: v199(0x20) = CONST 
    0x19b: v19b = ADD v199(0x20), v182
    0x1a5: v1a5(0x0) = CONST 
    0x1a9: v1a9 = SLOAD v1a5(0x0)
    0x1ab: v1ab(0x100) = CONST 
    0x1ae: v1ae(0x1) = EXP v1ab(0x100), v1a5(0x0)
    0x1b0: v1b0 = DIV v1a9, v1ae(0x1)
    0x1b1: v1b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c6: v1c6 = AND v1b1(0xffffffffffffffffffffffffffffffffffffffff), v1b0
    0x1c7: v1c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dc: v1dc = AND v1c7(0xffffffffffffffffffffffffffffffffffffffff), v1c6
    0x1dd: v1dd(0x627aa6d2) = CONST 
    0x1e2: v1e2 = CALLVALUE 
    0x1e4: v1e4 = CALLER 
    0x1e6: v1e6(0x40) = CONST 
    0x1e8: v1e8 = MLOAD v1e6(0x40)
    0x1ea: v1ea(0xffffffff) = CONST 
    0x1ef: v1ef(0x627aa6d2) = AND v1ea(0xffffffff), v1dd(0x627aa6d2)
    0x1f0: v1f0(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x20e: v20e(0x627aa6d200000000000000000000000000000000000000000000000000000000) = MUL v1f0(0x100000000000000000000000000000000000000000000000000000000), v1ef(0x627aa6d2)
    0x210: MSTORE v1e8, v20e(0x627aa6d200000000000000000000000000000000000000000000000000000000)
    0x211: v211(0x4) = CONST 
    0x213: v213 = ADD v211(0x4), v1e8
    0x216: v216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b: v22b = AND v216(0xffffffffffffffffffffffffffffffffffffffff), v72
    0x22c: v22c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x241: v241 = AND v22c(0xffffffffffffffffffffffffffffffffffffffff), v22b
    0x243: MSTORE v213, v241
    0x244: v244(0x20) = CONST 
    0x246: v246 = ADD v244(0x20), v213
    0x248: v248(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25d: v25d = AND v248(0xffffffffffffffffffffffffffffffffffffffff), v1e4
    0x25e: v25e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x273: v273 = AND v25e(0xffffffffffffffffffffffffffffffffffffffff), v25d
    0x275: MSTORE v246, v273
    0x276: v276(0x20) = CONST 
    0x278: v278 = ADD v276(0x20), v246
    0x27a: v27a(0x20) = CONST 
    0x27c: v27c = ADD v27a(0x20), v278
    0x27e: v27e(0xff) = CONST 
    0x280: v280 = AND v27e(0xff), v7f
    0x281: v281(0xff) = CONST 
    0x283: v283 = AND v281(0xff), v280
    0x285: MSTORE v27c, v283
    0x286: v286(0x20) = CONST 
    0x288: v288 = ADD v286(0x20), v27c
    0x28b: v28b = SUB v288, v213
    0x28d: MSTORE v278, v28b
    0x28e: v28e(0x0) = CONST 
    0x291: MSTORE v288, v28e(0x0)
    0x292: v292(0x20) = CONST 
    0x294: v294 = ADD v292(0x20), v288
    0x295: v295(0x20) = CONST 
    0x297: v297 = ADD v295(0x20), v294
    0x29e: v29e(0x0) = CONST 
    0x2a0: v2a0(0x40) = CONST 
    0x2a2: v2a2 = MLOAD v2a0(0x40)
    0x2a5: v2a5 = SUB v297, v2a2
    0x2aa: v2aa = EXTCODESIZE v1dc
    0x2ab: v2ab = ISZERO v2aa
    0x2ad: v2ad = ISZERO v2ab
    0x2ae: v2ae(0x2b6) = CONST 
    0x2b1: JUMPI v2ae(0x2b6), v2ad

    Begin block 0x2b2
    prev=[0x191], succ=[]
    =================================
    0x2b2: v2b2(0x0) = CONST 
    0x2b5: REVERT v2b2(0x0), v2b2(0x0)

    Begin block 0x2b6
    prev=[0x191], succ=[0x2c1, 0x2ca]
    =================================
    0x2b8: v2b8 = GAS 
    0x2b9: v2b9 = CALL v2b8, v1dc, v1e2, v2a2, v2a5, v2a2, v29e(0x0)
    0x2ba: v2ba = ISZERO v2b9
    0x2bc: v2bc = ISZERO v2ba
    0x2bd: v2bd(0x2ca) = CONST 
    0x2c0: JUMPI v2bd(0x2ca), v2bc

    Begin block 0x2c1
    prev=[0x2b6], succ=[]
    =================================
    0x2c1: v2c1 = RETURNDATASIZE 
    0x2c2: v2c2(0x0) = CONST 
    0x2c5: RETURNDATACOPY v2c2(0x0), v2c2(0x0), v2c1
    0x2c6: v2c6 = RETURNDATASIZE 
    0x2c7: v2c7(0x0) = CONST 
    0x2c9: REVERT v2c7(0x0), v2c6

    Begin block 0x2ca
    prev=[0x2b6], succ=[0x387, 0x38b]
    =================================
    0x2d0: v2d0(0x0) = CONST 
    0x2d4: v2d4 = SLOAD v2d0(0x0)
    0x2d6: v2d6(0x100) = CONST 
    0x2d9: v2d9(0x1) = EXP v2d6(0x100), v2d0(0x0)
    0x2db: v2db = DIV v2d4, v2d9(0x1)
    0x2dc: v2dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f1: v2f1 = AND v2dc(0xffffffffffffffffffffffffffffffffffffffff), v2db
    0x2f2: v2f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x307: v307 = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v2f1
    0x308: v308(0x70a08231) = CONST 
    0x30d: v30d = CALLER 
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x312: v312(0xffffffff) = CONST 
    0x317: v317(0x70a08231) = AND v312(0xffffffff), v308(0x70a08231)
    0x318: v318(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x336: v336(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v318(0x100000000000000000000000000000000000000000000000000000000), v317(0x70a08231)
    0x338: MSTORE v310, v336(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x339: v339(0x4) = CONST 
    0x33b: v33b = ADD v339(0x4), v310
    0x33e: v33e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x353: v353 = AND v33e(0xffffffffffffffffffffffffffffffffffffffff), v30d
    0x354: v354(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x369: v369 = AND v354(0xffffffffffffffffffffffffffffffffffffffff), v353
    0x36b: MSTORE v33b, v369
    0x36c: v36c(0x20) = CONST 
    0x36e: v36e = ADD v36c(0x20), v33b
    0x372: v372(0x20) = CONST 
    0x374: v374(0x40) = CONST 
    0x376: v376 = MLOAD v374(0x40)
    0x379: v379 = SUB v36e, v376
    0x37b: v37b(0x0) = CONST 
    0x37f: v37f = EXTCODESIZE v307
    0x380: v380 = ISZERO v37f
    0x382: v382 = ISZERO v380
    0x383: v383(0x38b) = CONST 
    0x386: JUMPI v383(0x38b), v382

    Begin block 0x387
    prev=[0x2ca], succ=[]
    =================================
    0x387: v387(0x0) = CONST 
    0x38a: REVERT v387(0x0), v387(0x0)

    Begin block 0x38b
    prev=[0x2ca], succ=[0x396, 0x39f]
    =================================
    0x38d: v38d = GAS 
    0x38e: v38e = CALL v38d, v307, v37b(0x0), v376, v379, v376, v372(0x20)
    0x38f: v38f = ISZERO v38e
    0x391: v391 = ISZERO v38f
    0x392: v392(0x39f) = CONST 
    0x395: JUMPI v392(0x39f), v391

    Begin block 0x396
    prev=[0x38b], succ=[]
    =================================
    0x396: v396 = RETURNDATASIZE 
    0x397: v397(0x0) = CONST 
    0x39a: RETURNDATACOPY v397(0x0), v397(0x0), v396
    0x39b: v39b = RETURNDATASIZE 
    0x39c: v39c(0x0) = CONST 
    0x39e: REVERT v39c(0x0), v39b

    Begin block 0x39f
    prev=[0x38b], succ=[0x3b1, 0x3b5]
    =================================
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: v3a6 = MLOAD v3a4(0x40)
    0x3a7: v3a7 = RETURNDATASIZE 
    0x3a8: v3a8(0x20) = CONST 
    0x3ab: v3ab = LT v3a7, v3a8(0x20)
    0x3ac: v3ac = ISZERO v3ab
    0x3ad: v3ad(0x3b5) = CONST 
    0x3b0: JUMPI v3ad(0x3b5), v3ac

    Begin block 0x3b1
    prev=[0x39f], succ=[]
    =================================
    0x3b1: v3b1(0x0) = CONST 
    0x3b4: REVERT v3b1(0x0), v3b1(0x0)

    Begin block 0x3b5
    prev=[0x39f], succ=[0x8f]
    =================================
    0x3b7: v3b7 = ADD v3a6, v3a7
    0x3bb: v3bb = MLOAD v3a6
    0x3bd: v3bd(0x20) = CONST 
    0x3bf: v3bf = ADD v3bd(0x20), v3a6
    0x3ca: v3ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3df: v3df = AND v3ca(0xffffffffffffffffffffffffffffffffffffffff), v72
    0x3e0: v3e0 = CALLER 
    0x3e1: v3e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f6: v3f6 = AND v3e1(0xffffffffffffffffffffffffffffffffffffffff), v3e0
    0x3f7: v3f7(0x22c0d992e4d873a3748436d960d5140c1f9721cf73f7ca5ec679d3d9f4fe2d5) = CONST 
    0x418: v418 = CALLVALUE 
    0x41b: v41b = SUB v3bb, v197
    0x41c: v41c(0x40) = CONST 
    0x41e: v41e = MLOAD v41c(0x40)
    0x422: MSTORE v41e, v418
    0x423: v423(0x20) = CONST 
    0x425: v425 = ADD v423(0x20), v41e
    0x428: MSTORE v425, v41b
    0x429: v429(0x20) = CONST 
    0x42b: v42b = ADD v429(0x20), v425
    0x430: v430(0x40) = CONST 
    0x432: v432 = MLOAD v430(0x40)
    0x435: v435 = SUB v42b, v432
    0x437: LOG3 v432, v435, v3f7(0x22c0d992e4d873a3748436d960d5140c1f9721cf73f7ca5ec679d3d9f4fe2d5), v3f6, v3df
    0x43c: JUMP v4f(0x8f)

    Begin block 0x8f
    prev=[0x3b5], succ=[]
    =================================
    0x90: STOP 

}

function withdrawMicroDivs()() public {
    Begin block 0x91
    prev=[], succ=[0x99, 0x9d]
    =================================
    0x92: v92 = CALLVALUE 
    0x94: v94 = ISZERO v92
    0x95: v95(0x9d) = CONST 
    0x98: JUMPI v95(0x9d), v94

    Begin block 0x99
    prev=[0x91], succ=[]
    =================================
    0x99: v99(0x0) = CONST 
    0x9c: REVERT v99(0x0), v99(0x0)

    Begin block 0x9d
    prev=[0x91], succ=[0xa6]
    =================================
    0x9f: v9f(0xa6) = CONST 
    0xa2: va2(0x43d) = CONST 
    0xa5: CALLPRIVATE va2(0x43d), v9f(0xa6)

    Begin block 0xa6
    prev=[0x9d], succ=[]
    =================================
    0xa7: STOP 

}

