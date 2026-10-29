// ---- Gigahorse recovered facts ----
// Contract: b04_contract_127
// Public functions (4):
//   fallback()  [0x00000000]
//   hodlers(address)  [0x4a3f17e7]
//   party()  [0x354284f2]
//   withdrawForeignTokens(address)  [0xe58fc54c]
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
// Access-guarded functions (2):
//   party() guarded by 0x0
//   withdrawForeignTokens(address) guarded by CONSTANT_0x239c09c910ea910994b320ebdc6bb159e71d0b30
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3df4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x15f4: v15f4(0x3df4) = CONST 
    0x1614: JUMPI v15f4(0x3df4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x47f4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x354284f2) = CONST 
    0x3c: v3c = EQ v37(0x354284f2), v35
    0x1ff4: v1ff4(0x47f4) = CONST 
    0x2014: JUMPI v1ff4(0x47f4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x51f4]
    =================================
    0x42: v42(0x4a3f17e7) = CONST 
    0x47: v47 = EQ v42(0x4a3f17e7), v35
    0x29f4: v29f4(0x51f4) = CONST 
    0x2a14: JUMPI v29f4(0x51f4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x3df4, 0x5bf4]
    =================================
    0x4d: v4d(0xe58fc54c) = CONST 
    0x52: v52 = EQ v4d(0xe58fc54c), v35
    0x33f4: v33f4(0x5bf4) = CONST 
    0x3414: JUMPI v33f4(0x5bf4), v52

    Begin block 0x3df4
    prev=[0x0, 0x4c], succ=[]
    =================================
    0x3e14: v3e14(0x57) = CONST 
    0x3e34: CALLPRIVATE v3e14(0x57)

    Begin block 0x5bf4
    prev=[0x4c], succ=[]
    =================================
    0x5c14: v5c14(0x14b) = CONST 
    0x5c34: CALLPRIVATE v5c14(0x14b)

    Begin block 0x51f4
    prev=[0x41], succ=[]
    =================================
    0x5214: v5214(0xfe) = CONST 
    0x5234: CALLPRIVATE v5214(0xfe)

    Begin block 0x47f4
    prev=[0xd], succ=[]
    =================================
    0x4814: v4814(0xe9) = CONST 
    0x4834: CALLPRIVATE v4814(0xe9)

}

function withdrawForeignTokens(address)() public {
    Begin block 0x14b
    prev=[], succ=[0x152, 0x156]
    =================================
    0x14c: v14c = CALLVALUE 
    0x14d: v14d = ISZERO v14c
    0x14e: v14e(0x156) = CONST 
    0x151: JUMPI v14e(0x156), v14d

    Begin block 0x152
    prev=[0x14b], succ=[]
    =================================
    0x152: v152(0x0) = CONST 
    0x155: REVERT v152(0x0), v152(0x0)

    Begin block 0x156
    prev=[0x14b], succ=[0x339]
    =================================
    0x157: v157(0x182) = CONST 
    0x15a: v15a(0x4) = CONST 
    0x15e: v15e = CALLDATALOAD v15a(0x4)
    0x15f: v15f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174: v174 = AND v15f(0xffffffffffffffffffffffffffffffffffffffff), v15e
    0x176: v176(0x20) = CONST 
    0x178: v178(0x24) = ADD v176(0x20), v15a(0x4)
    0x17e: v17e(0x339) = CONST 
    0x181: JUMP v17e(0x339)

    Begin block 0x339
    prev=[0x156], succ=[0x388, 0x38c]
    =================================
    0x33a: v33a(0x0) = CONST 
    0x33d: v33d(0x0) = CONST 
    0x33f: v33f(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = CONST 
    0x354: v354(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x369: v369(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = AND v354(0xffffffffffffffffffffffffffffffffffffffff), v33f(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x36a: v36a = CALLER 
    0x36b: v36b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x380: v380 = AND v36b(0xffffffffffffffffffffffffffffffffffffffff), v36a
    0x381: v381 = EQ v380, v369(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x382: v382 = ISZERO v381
    0x383: v383 = ISZERO v382
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x339], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x339], succ=[0x398, 0x39c]
    =================================
    0x38d: v38d(0x1) = CONST 
    0x38f: v38f = SLOAD v38d(0x1)
    0x390: v390 = TIMESTAMP 
    0x391: v391 = GT v390, v38f
    0x392: v392 = ISZERO v391
    0x393: v393 = ISZERO v392
    0x394: v394(0x39c) = CONST 
    0x397: JUMPI v394(0x39c), v393

    Begin block 0x398
    prev=[0x38c], succ=[]
    =================================
    0x398: v398(0x0) = CONST 
    0x39b: REVERT v398(0x0), v398(0x0)

    Begin block 0x39c
    prev=[0x38c], succ=[0x437, 0x43b]
    =================================
    0x3a0: v3a0(0x64) = CONST 
    0x3a3: v3a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b8: v3b8 = AND v3a3(0xffffffffffffffffffffffffffffffffffffffff), v174
    0x3b9: v3b9(0x70a08231) = CONST 
    0x3be: v3be = ADDRESS 
    0x3bf: v3bf(0x40) = CONST 
    0x3c1: v3c1 = MLOAD v3bf(0x40)
    0x3c3: v3c3(0xffffffff) = CONST 
    0x3c8: v3c8(0x70a08231) = AND v3c3(0xffffffff), v3b9(0x70a08231)
    0x3c9: v3c9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3e7: v3e7(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v3c9(0x100000000000000000000000000000000000000000000000000000000), v3c8(0x70a08231)
    0x3e9: MSTORE v3c1, v3e7(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3ea: v3ea(0x4) = CONST 
    0x3ec: v3ec = ADD v3ea(0x4), v3c1
    0x3ef: v3ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x404: v404 = AND v3ef(0xffffffffffffffffffffffffffffffffffffffff), v3be
    0x405: v405(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41a: v41a = AND v405(0xffffffffffffffffffffffffffffffffffffffff), v404
    0x41c: MSTORE v3ec, v41a
    0x41d: v41d(0x20) = CONST 
    0x41f: v41f = ADD v41d(0x20), v3ec
    0x423: v423(0x20) = CONST 
    0x425: v425(0x40) = CONST 
    0x427: v427 = MLOAD v425(0x40)
    0x42a: v42a = SUB v41f, v427
    0x42c: v42c(0x0) = CONST 
    0x430: v430 = EXTCODESIZE v3b8
    0x431: v431 = ISZERO v430
    0x432: v432 = ISZERO v431
    0x433: v433(0x43b) = CONST 
    0x436: JUMPI v433(0x43b), v432

    Begin block 0x437
    prev=[0x39c], succ=[]
    =================================
    0x437: v437(0x0) = CONST 
    0x43a: REVERT v437(0x0), v437(0x0)

    Begin block 0x43b
    prev=[0x39c], succ=[0x444, 0x448]
    =================================
    0x43c: v43c = GAS 
    0x43d: v43d = CALL v43c, v3b8, v42c(0x0), v427, v42a, v427, v423(0x20)
    0x43e: v43e = ISZERO v43d
    0x43f: v43f = ISZERO v43e
    0x440: v440(0x448) = CONST 
    0x443: JUMPI v440(0x448), v43f

    Begin block 0x444
    prev=[0x43b], succ=[]
    =================================
    0x444: v444(0x0) = CONST 
    0x447: REVERT v444(0x0), v444(0x0)

    Begin block 0x448
    prev=[0x43b], succ=[0x45a, 0x45b]
    =================================
    0x44c: v44c(0x40) = CONST 
    0x44e: v44e = MLOAD v44c(0x40)
    0x450: v450 = MLOAD v44e
    0x454: v454 = ISZERO v3a0(0x64)
    0x455: v455 = ISZERO v454
    0x456: v456(0x45b) = CONST 
    0x459: JUMPI v456(0x45b), v455

    Begin block 0x45a
    prev=[0x448], succ=[]
    =================================
    0x45a: THROW 

    Begin block 0x45b
    prev=[0x448], succ=[0x510, 0x514]
    =================================
    0x45c: v45c = DIV v450, v3a0(0x64)
    0x460: v460(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x475: v475 = AND v460(0xffffffffffffffffffffffffffffffffffffffff), v174
    0x476: v476(0xa9059cbb) = CONST 
    0x47b: v47b(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = CONST 
    0x491: v491(0x40) = CONST 
    0x493: v493 = MLOAD v491(0x40)
    0x495: v495(0xffffffff) = CONST 
    0x49a: v49a(0xa9059cbb) = AND v495(0xffffffff), v476(0xa9059cbb)
    0x49b: v49b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x4b9: v4b9(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v49b(0x100000000000000000000000000000000000000000000000000000000), v49a(0xa9059cbb)
    0x4bb: MSTORE v493, v4b9(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x4bc: v4bc(0x4) = CONST 
    0x4be: v4be = ADD v4bc(0x4), v493
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d6: v4d6(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = AND v4c1(0xffffffffffffffffffffffffffffffffffffffff), v47b(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x4d7: v4d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ec: v4ec(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = AND v4d7(0xffffffffffffffffffffffffffffffffffffffff), v4d6(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x4ee: MSTORE v4be, v4ec(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x4ef: v4ef(0x20) = CONST 
    0x4f1: v4f1 = ADD v4ef(0x20), v4be
    0x4f4: MSTORE v4f1, v45c
    0x4f5: v4f5(0x20) = CONST 
    0x4f7: v4f7 = ADD v4f5(0x20), v4f1
    0x4fc: v4fc(0x20) = CONST 
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4f7, v500
    0x505: v505(0x0) = CONST 
    0x509: v509 = EXTCODESIZE v475
    0x50a: v50a = ISZERO v509
    0x50b: v50b = ISZERO v50a
    0x50c: v50c(0x514) = CONST 
    0x50f: JUMPI v50c(0x514), v50b

    Begin block 0x510
    prev=[0x45b], succ=[]
    =================================
    0x510: v510(0x0) = CONST 
    0x513: REVERT v510(0x0), v510(0x0)

    Begin block 0x514
    prev=[0x45b], succ=[0x51d, 0x521]
    =================================
    0x515: v515 = GAS 
    0x516: v516 = CALL v515, v475, v505(0x0), v500, v503, v500, v4fc(0x20)
    0x517: v517 = ISZERO v516
    0x518: v518 = ISZERO v517
    0x519: v519(0x521) = CONST 
    0x51c: JUMPI v519(0x521), v518

    Begin block 0x51d
    prev=[0x514], succ=[]
    =================================
    0x51d: v51d(0x0) = CONST 
    0x520: REVERT v51d(0x0), v51d(0x0)

    Begin block 0x521
    prev=[0x514], succ=[0x182]
    =================================
    0x525: v525(0x40) = CONST 
    0x527: v527 = MLOAD v525(0x40)
    0x529: v529 = MLOAD v527
    0x533: JUMP v157(0x182)

    Begin block 0x182
    prev=[0x521], succ=[]
    =================================
    0x183: v183(0x40) = CONST 
    0x185: v185 = MLOAD v183(0x40)
    0x188: v188 = ISZERO v529
    0x189: v189 = ISZERO v188
    0x18a: v18a = ISZERO v189
    0x18b: v18b = ISZERO v18a
    0x18d: MSTORE v185, v18b
    0x18e: v18e(0x20) = CONST 
    0x190: v190 = ADD v18e(0x20), v185
    0x194: v194(0x40) = CONST 
    0x196: v196 = MLOAD v194(0x40)
    0x199: v199 = SUB v190, v196
    0x19b: RETURN v196, v199

}

function fallback()() public {
    Begin block 0x57
    prev=[], succ=[]
    =================================
    0x58: v58 = CALLVALUE 
    0x59: v59(0x0) = CONST 
    0x5c: v5c = CALLER 
    0x5d: v5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72: v72 = AND v5d(0xffffffffffffffffffffffffffffffffffffffff), v5c
    0x73: v73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88: v88 = AND v73(0xffffffffffffffffffffffffffffffffffffffff), v72
    0x8a: MSTORE v59(0x0), v88
    0x8b: v8b(0x20) = CONST 
    0x8d: v8d(0x20) = ADD v8b(0x20), v59(0x0)
    0x90: MSTORE v8d(0x20), v59(0x0)
    0x91: v91(0x20) = CONST 
    0x93: v93(0x40) = ADD v91(0x20), v8d(0x20)
    0x94: v94(0x0) = CONST 
    0x96: v96 = SHA3 v94(0x0), v93(0x40)
    0x97: v97(0x0) = CONST 
    0x9b: v9b = SLOAD v96
    0x9c: v9c = ADD v9b, v58
    0xa2: SSTORE v96, v9c
    0xa4: va4 = CALLVALUE 
    0xa5: va5 = CALLER 
    0xa6: va6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb: vbb = AND va6(0xffffffffffffffffffffffffffffffffffffffff), va5
    0xbc: vbc(0x115522125a340a348d82c36b243d9dcbb357931a24824ddbe1d13179155e3091) = CONST 
    0xdd: vdd(0x40) = CONST 
    0xdf: vdf = MLOAD vdd(0x40)
    0xe0: ve0(0x40) = CONST 
    0xe2: ve2 = MLOAD ve0(0x40)
    0xe5: ve5 = SUB vdf, ve2
    0xe7: LOG3 ve2, ve5, vbc(0x115522125a340a348d82c36b243d9dcbb357931a24824ddbe1d13179155e3091), vbb, va4
    0xe8: STOP 

}

function party()() public {
    Begin block 0xe9
    prev=[], succ=[0xf0, 0xf4]
    =================================
    0xea: vea = CALLVALUE 
    0xeb: veb = ISZERO vea
    0xec: vec(0xf4) = CONST 
    0xef: JUMPI vec(0xf4), veb

    Begin block 0xf0
    prev=[0xe9], succ=[]
    =================================
    0xf0: vf0(0x0) = CONST 
    0xf3: REVERT vf0(0x0), vf0(0x0)

    Begin block 0xf4
    prev=[0xe9], succ=[0x19c]
    =================================
    0xf5: vf5(0xfc) = CONST 
    0xf8: vf8(0x19c) = CONST 
    0xfb: JUMP vf8(0x19c)

    Begin block 0x19c
    prev=[0xf4], succ=[0x1ab, 0x1ee]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: v1a0(0x1) = CONST 
    0x1a2: v1a2 = SLOAD v1a0(0x1)
    0x1a3: v1a3 = TIMESTAMP 
    0x1a4: v1a4 = GT v1a3, v1a2
    0x1a6: v1a6 = ISZERO v1a4
    0x1a7: v1a7(0x1ee) = CONST 
    0x1aa: JUMPI v1a7(0x1ee), v1a6

    Begin block 0x1ab
    prev=[0x19c], succ=[0x1ee]
    =================================
    0x1ac: v1ac(0x0) = CONST 
    0x1af: v1af(0x0) = CONST 
    0x1b1: v1b1 = CALLER 
    0x1b2: v1b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c7: v1c7 = AND v1b2(0xffffffffffffffffffffffffffffffffffffffff), v1b1
    0x1c8: v1c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd: v1dd = AND v1c8(0xffffffffffffffffffffffffffffffffffffffff), v1c7
    0x1df: MSTORE v1af(0x0), v1dd
    0x1e0: v1e0(0x20) = CONST 
    0x1e2: v1e2(0x20) = ADD v1e0(0x20), v1af(0x0)
    0x1e5: MSTORE v1e2(0x20), v1ac(0x0)
    0x1e6: v1e6(0x20) = CONST 
    0x1e8: v1e8(0x40) = ADD v1e6(0x20), v1e2(0x20)
    0x1e9: v1e9(0x0) = CONST 
    0x1eb: v1eb = SHA3 v1e9(0x0), v1e8(0x40)
    0x1ec: v1ec = SLOAD v1eb
    0x1ed: v1ed = GT v1ec, v1ac(0x0)
    0xaca: vaca(0x1ee) = CONST 
    0xaea: JUMP vaca(0x1ee)

    Begin block 0x1ee
    prev=[0x19c, 0x1ab], succ=[0x1f5, 0x1f9]
    =================================
    0x1ee_0x0: v1ee_0 = PHI v1a4, v1ed
    0x1ef: v1ef = ISZERO v1ee_0
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ee], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ee], succ=[0x245, 0x246]
    =================================
    0x1fa: v1fa(0x0) = CONST 
    0x1fd: v1fd = CALLER 
    0x1fe: v1fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x213: v213 = AND v1fe(0xffffffffffffffffffffffffffffffffffffffff), v1fd
    0x214: v214(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x229: v229 = AND v214(0xffffffffffffffffffffffffffffffffffffffff), v213
    0x22b: MSTORE v1fa(0x0), v229
    0x22c: v22c(0x20) = CONST 
    0x22e: v22e(0x20) = ADD v22c(0x20), v1fa(0x0)
    0x231: MSTORE v22e(0x20), v1fa(0x0)
    0x232: v232(0x20) = CONST 
    0x234: v234(0x40) = ADD v232(0x20), v22e(0x20)
    0x235: v235(0x0) = CONST 
    0x237: v237 = SHA3 v235(0x0), v234(0x40)
    0x238: v238 = SLOAD v237
    0x23b: v23b(0x64) = CONST 
    0x23f: v23f(0x0) = ISZERO v23b(0x64)
    0x240: v240(0x1) = ISZERO v23f(0x0)
    0x241: v241(0x246) = CONST 
    0x244: JUMPI v241(0x246), v240(0x1)

    Begin block 0x245
    prev=[0x1f9], succ=[]
    =================================
    0x245: THROW 

    Begin block 0x246
    prev=[0x1f9], succ=[0x2c9, 0x2cd]
    =================================
    0x247: v247 = DIV v238, v23b(0x64)
    0x24a: v24a(0x0) = CONST 
    0x24d: v24d(0x0) = CONST 
    0x24f: v24f = CALLER 
    0x250: v250(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x265: v265 = AND v250(0xffffffffffffffffffffffffffffffffffffffff), v24f
    0x266: v266(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27b: v27b = AND v266(0xffffffffffffffffffffffffffffffffffffffff), v265
    0x27d: MSTORE v24d(0x0), v27b
    0x27e: v27e(0x20) = CONST 
    0x280: v280(0x20) = ADD v27e(0x20), v24d(0x0)
    0x283: MSTORE v280(0x20), v24a(0x0)
    0x284: v284(0x20) = CONST 
    0x286: v286(0x40) = ADD v284(0x20), v280(0x20)
    0x287: v287(0x0) = CONST 
    0x289: v289 = SHA3 v287(0x0), v286(0x40)
    0x28c: SSTORE v289, v24a(0x0)
    0x28e: v28e = CALLER 
    0x28f: v28f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a4: v2a4 = AND v28f(0xffffffffffffffffffffffffffffffffffffffff), v28e
    0x2a5: v2a5(0x8fc) = CONST 
    0x2ab: v2ab = ISZERO v247
    0x2ac: v2ac = MUL v2ab, v2a5(0x8fc)
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b1: v2b1(0x0) = CONST 
    0x2b3: v2b3(0x40) = CONST 
    0x2b5: v2b5 = MLOAD v2b3(0x40)
    0x2b8: v2b8 = SUB v2b0, v2b5
    0x2bd: v2bd = CALL v2ac, v2a4, v247, v2b5, v2b8, v2b5, v2b1(0x0)
    0x2c3: v2c3 = ISZERO v2bd
    0x2c4: v2c4 = ISZERO v2c3
    0x2c5: v2c5(0x2cd) = CONST 
    0x2c8: JUMPI v2c5(0x2cd), v2c4

    Begin block 0x2c9
    prev=[0x246], succ=[]
    =================================
    0x2c9: v2c9(0x0) = CONST 
    0x2cc: REVERT v2c9(0x0), v2c9(0x0)

    Begin block 0x2cd
    prev=[0x246], succ=[0xfc]
    =================================
    0x2cf: v2cf = CALLER 
    0x2d0: v2d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e5: v2e5 = AND v2d0(0xffffffffffffffffffffffffffffffffffffffff), v2cf
    0x2e6: v2e6(0xdc8f43545dbeec87c6f54e44dac2d8889f2a4b3bf0f62683cd7e1c6346128e7) = CONST 
    0x307: v307(0x40) = CONST 
    0x309: v309 = MLOAD v307(0x40)
    0x30a: v30a(0x40) = CONST 
    0x30c: v30c = MLOAD v30a(0x40)
    0x30f: v30f = SUB v309, v30c
    0x311: LOG3 v30c, v30f, v2e6(0xdc8f43545dbeec87c6f54e44dac2d8889f2a4b3bf0f62683cd7e1c6346128e7), v2e5, v247
    0x312: v312(0x78) = CONST 
    0x314: v314(0x1) = CONST 
    0x316: v316 = SLOAD v314(0x1)
    0x317: v317 = ADD v316, v312(0x78)
    0x318: v318(0x1) = CONST 
    0x31c: SSTORE v318(0x1), v317
    0x320: JUMP vf5(0xfc)

    Begin block 0xfc
    prev=[0x2cd], succ=[]
    =================================
    0xfd: STOP 

}

function hodlers(address)() public {
    Begin block 0xfe
    prev=[], succ=[0x105, 0x109]
    =================================
    0xff: vff = CALLVALUE 
    0x100: v100 = ISZERO vff
    0x101: v101(0x109) = CONST 
    0x104: JUMPI v101(0x109), v100

    Begin block 0x105
    prev=[0xfe], succ=[]
    =================================
    0x105: v105(0x0) = CONST 
    0x108: REVERT v105(0x0), v105(0x0)

    Begin block 0x109
    prev=[0xfe], succ=[0x321]
    =================================
    0x10a: v10a(0x135) = CONST 
    0x10d: v10d(0x4) = CONST 
    0x111: v111 = CALLDATALOAD v10d(0x4)
    0x112: v112(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127: v127 = AND v112(0xffffffffffffffffffffffffffffffffffffffff), v111
    0x129: v129(0x20) = CONST 
    0x12b: v12b(0x24) = ADD v129(0x20), v10d(0x4)
    0x131: v131(0x321) = CONST 
    0x134: JUMP v131(0x321)

    Begin block 0x321
    prev=[0x109], succ=[0x135]
    =================================
    0x322: v322(0x0) = CONST 
    0x324: v324(0x20) = CONST 
    0x326: MSTORE v324(0x20), v322(0x0)
    0x328: v328(0x0) = CONST 
    0x32a: MSTORE v328(0x0), v127
    0x32b: v32b(0x40) = CONST 
    0x32d: v32d(0x0) = CONST 
    0x32f: v32f = SHA3 v32d(0x0), v32b(0x40)
    0x330: v330(0x0) = CONST 
    0x336: v336 = SLOAD v32f
    0x338: JUMP v10a(0x135)

    Begin block 0x135
    prev=[0x321], succ=[]
    =================================
    0x136: v136(0x40) = CONST 
    0x138: v138 = MLOAD v136(0x40)
    0x13c: MSTORE v138, v336
    0x13d: v13d(0x20) = CONST 
    0x13f: v13f = ADD v13d(0x20), v138
    0x143: v143(0x40) = CONST 
    0x145: v145 = MLOAD v143(0x40)
    0x148: v148 = SUB v13f, v145
    0x14a: RETURN v145, v148

}

