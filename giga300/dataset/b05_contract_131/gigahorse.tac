// ---- Gigahorse recovered facts ----
// Contract: b05_contract_131
// Public functions (7):
//   fallback()  [0x00000000]
//   register(uint256,address)  [0xdbbdf083]
//   tipToEther()  [0x27acbc20]
//   used(uint256)  [0x20fe6e5]
//   users(uint256)  [0x365b98b2]
//   validator()  [0x3a5381b5]
//   withdraw(uint256,uint256,bytes)  [0x744fb6ca]
// Storage (4 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
// Access-guarded functions (1):
//   register(uint256,address) guarded by stor0x2_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xab7c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x657c: v657c(0xab7c) = CONST 
    0x659c: JUMPI v657c(0xab7c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xb57c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x20fe6e5) = CONST 
    0x3c: v3c = EQ v37(0x20fe6e5), v35
    0x6f7c: v6f7c(0xb57c) = CONST 
    0x6f9c: JUMPI v6f7c(0xb57c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xbf7c]
    =================================
    0x42: v42(0x27acbc20) = CONST 
    0x47: v47 = EQ v42(0x27acbc20), v35
    0x797c: v797c(0xbf7c) = CONST 
    0x799c: JUMPI v797c(0xbf7c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xc97c]
    =================================
    0x4d: v4d(0x365b98b2) = CONST 
    0x52: v52 = EQ v4d(0x365b98b2), v35
    0x837c: v837c(0xc97c) = CONST 
    0x839c: JUMPI v837c(0xc97c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xd37c]
    =================================
    0x58: v58(0x3a5381b5) = CONST 
    0x5d: v5d = EQ v58(0x3a5381b5), v35
    0x8d7c: v8d7c(0xd37c) = CONST 
    0x8d9c: JUMPI v8d7c(0xd37c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xdd7c]
    =================================
    0x63: v63(0x744fb6ca) = CONST 
    0x68: v68 = EQ v63(0x744fb6ca), v35
    0x977c: v977c(0xdd7c) = CONST 
    0x979c: JUMPI v977c(0xdd7c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0xab7c, 0xe77c]
    =================================
    0x6e: v6e(0xdbbdf083) = CONST 
    0x73: v73 = EQ v6e(0xdbbdf083), v35
    0xa17c: va17c(0xe77c) = CONST 
    0xa19c: JUMPI va17c(0xe77c), v73

    Begin block 0xab7c
    prev=[0x0, 0x6d], succ=[]
    =================================
    0xab9c: vab9c(0x78) = CONST 
    0xabbc: CALLPRIVATE vab9c(0x78)

    Begin block 0xe77c
    prev=[0x6d], succ=[]
    =================================
    0xe79c: ve79c(0x275) = CONST 
    0xe7bc: CALLPRIVATE ve79c(0x275)

    Begin block 0xdd7c
    prev=[0x62], succ=[]
    =================================
    0xdd9c: vdd9c(0x1f8) = CONST 
    0xddbc: CALLPRIVATE vdd9c(0x1f8)

    Begin block 0xd37c
    prev=[0x57], succ=[]
    =================================
    0xd39c: vd39c(0x1a1) = CONST 
    0xd3bc: CALLPRIVATE vd39c(0x1a1)

    Begin block 0xc97c
    prev=[0x4c], succ=[]
    =================================
    0xc99c: vc99c(0x134) = CONST 
    0xc9bc: CALLPRIVATE vc99c(0x134)

    Begin block 0xbf7c
    prev=[0x41], succ=[]
    =================================
    0xbf9c: vbf9c(0x109) = CONST 
    0xbfbc: CALLPRIVATE vbf9c(0x109)

    Begin block 0xb57c
    prev=[0xd], succ=[]
    =================================
    0xb59c: vb59c(0xc8) = CONST 
    0xb5bc: CALLPRIVATE vb59c(0xc8)

}

function tipToEther()() public {
    Begin block 0x109
    prev=[], succ=[0x111, 0x115]
    =================================
    0x10a: v10a = CALLVALUE 
    0x10c: v10c = ISZERO v10a
    0x10d: v10d(0x115) = CONST 
    0x110: JUMPI v10d(0x115), v10c

    Begin block 0x111
    prev=[0x109], succ=[]
    =================================
    0x111: v111(0x0) = CONST 
    0x114: REVERT v111(0x0), v111(0x0)

    Begin block 0x115
    prev=[0x109], succ=[0x2da]
    =================================
    0x117: v117(0x11e) = CONST 
    0x11a: v11a(0x2da) = CONST 
    0x11d: JUMP v11a(0x2da)

    Begin block 0x2da
    prev=[0x115], succ=[0x11e]
    =================================
    0x2db: v2db(0x3) = CONST 
    0x2dd: v2dd = SLOAD v2db(0x3)
    0x2df: JUMP v117(0x11e)

    Begin block 0x11e
    prev=[0x2da], succ=[]
    =================================
    0x11f: v11f(0x40) = CONST 
    0x121: v121 = MLOAD v11f(0x40)
    0x125: MSTORE v121, v2dd
    0x126: v126(0x20) = CONST 
    0x128: v128 = ADD v126(0x20), v121
    0x12c: v12c(0x40) = CONST 
    0x12e: v12e = MLOAD v12c(0x40)
    0x131: v131 = SUB v128, v12e
    0x133: RETURN v12e, v131

}

function users(uint256)() public {
    Begin block 0x134
    prev=[], succ=[0x13c, 0x140]
    =================================
    0x135: v135 = CALLVALUE 
    0x137: v137 = ISZERO v135
    0x138: v138(0x140) = CONST 
    0x13b: JUMPI v138(0x140), v137

    Begin block 0x13c
    prev=[0x134], succ=[]
    =================================
    0x13c: v13c(0x0) = CONST 
    0x13f: REVERT v13c(0x0), v13c(0x0)

    Begin block 0x140
    prev=[0x134], succ=[0x2e0]
    =================================
    0x142: v142(0x15f) = CONST 
    0x145: v145(0x4) = CONST 
    0x148: v148 = CALLDATASIZE 
    0x149: v149 = SUB v148, v145(0x4)
    0x14b: v14b = ADD v145(0x4), v149
    0x14f: v14f = CALLDATALOAD v145(0x4)
    0x151: v151(0x20) = CONST 
    0x153: v153(0x24) = ADD v151(0x20), v145(0x4)
    0x15b: v15b(0x2e0) = CONST 
    0x15e: JUMP v15b(0x2e0)

    Begin block 0x2e0
    prev=[0x140], succ=[0x15f]
    =================================
    0x2e1: v2e1(0x1) = CONST 
    0x2e3: v2e3(0x20) = CONST 
    0x2e5: MSTORE v2e3(0x20), v2e1(0x1)
    0x2e7: v2e7(0x0) = CONST 
    0x2e9: MSTORE v2e7(0x0), v14f
    0x2ea: v2ea(0x40) = CONST 
    0x2ec: v2ec(0x0) = CONST 
    0x2ee: v2ee = SHA3 v2ec(0x0), v2ea(0x40)
    0x2ef: v2ef(0x0) = CONST 
    0x2f3: v2f3 = SLOAD v2ee
    0x2f5: v2f5(0x100) = CONST 
    0x2f8: v2f8(0x1) = EXP v2f5(0x100), v2ef(0x0)
    0x2fa: v2fa = DIV v2f3, v2f8(0x1)
    0x2fb: v2fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x310: v310 = AND v2fb(0xffffffffffffffffffffffffffffffffffffffff), v2fa
    0x312: JUMP v142(0x15f)

    Begin block 0x15f
    prev=[0x2e0], succ=[]
    =================================
    0x160: v160(0x40) = CONST 
    0x162: v162 = MLOAD v160(0x40)
    0x165: v165(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17a: v17a = AND v165(0xffffffffffffffffffffffffffffffffffffffff), v310
    0x17b: v17b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x190: v190 = AND v17b(0xffffffffffffffffffffffffffffffffffffffff), v17a
    0x192: MSTORE v162, v190
    0x193: v193(0x20) = CONST 
    0x195: v195 = ADD v193(0x20), v162
    0x199: v199(0x40) = CONST 
    0x19b: v19b = MLOAD v199(0x40)
    0x19e: v19e = SUB v195, v19b
    0x1a0: RETURN v19b, v19e

}

function validator()() public {
    Begin block 0x1a1
    prev=[], succ=[0x1a9, 0x1ad]
    =================================
    0x1a2: v1a2 = CALLVALUE 
    0x1a4: v1a4 = ISZERO v1a2
    0x1a5: v1a5(0x1ad) = CONST 
    0x1a8: JUMPI v1a5(0x1ad), v1a4

    Begin block 0x1a9
    prev=[0x1a1], succ=[]
    =================================
    0x1a9: v1a9(0x0) = CONST 
    0x1ac: REVERT v1a9(0x0), v1a9(0x0)

    Begin block 0x1ad
    prev=[0x1a1], succ=[0x313]
    =================================
    0x1af: v1af(0x1b6) = CONST 
    0x1b2: v1b2(0x313) = CONST 
    0x1b5: JUMP v1b2(0x313)

    Begin block 0x313
    prev=[0x1ad], succ=[0x1b6]
    =================================
    0x314: v314(0x2) = CONST 
    0x316: v316(0x0) = CONST 
    0x319: v319 = SLOAD v314(0x2)
    0x31b: v31b(0x100) = CONST 
    0x31e: v31e(0x1) = EXP v31b(0x100), v316(0x0)
    0x320: v320 = DIV v319, v31e(0x1)
    0x321: v321(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x336: v336 = AND v321(0xffffffffffffffffffffffffffffffffffffffff), v320
    0x338: JUMP v1af(0x1b6)

    Begin block 0x1b6
    prev=[0x313], succ=[]
    =================================
    0x1b7: v1b7(0x40) = CONST 
    0x1b9: v1b9 = MLOAD v1b7(0x40)
    0x1bc: v1bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d1: v1d1 = AND v1bc(0xffffffffffffffffffffffffffffffffffffffff), v336
    0x1d2: v1d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e7: v1e7 = AND v1d2(0xffffffffffffffffffffffffffffffffffffffff), v1d1
    0x1e9: MSTORE v1b9, v1e7
    0x1ea: v1ea(0x20) = CONST 
    0x1ec: v1ec = ADD v1ea(0x20), v1b9
    0x1f0: v1f0(0x40) = CONST 
    0x1f2: v1f2 = MLOAD v1f0(0x40)
    0x1f5: v1f5 = SUB v1ec, v1f2
    0x1f7: RETURN v1f2, v1f5

}

function withdraw(uint256,uint256,bytes)() public {
    Begin block 0x1f8
    prev=[], succ=[0x200, 0x204]
    =================================
    0x1f9: v1f9 = CALLVALUE 
    0x1fb: v1fb = ISZERO v1f9
    0x1fc: v1fc(0x204) = CONST 
    0x1ff: JUMPI v1fc(0x204), v1fb

    Begin block 0x200
    prev=[0x1f8], succ=[]
    =================================
    0x200: v200(0x0) = CONST 
    0x203: REVERT v200(0x0), v200(0x0)

    Begin block 0x204
    prev=[0x1f8], succ=[0x339]
    =================================
    0x206: v206(0x273) = CONST 
    0x209: v209(0x4) = CONST 
    0x20c: v20c = CALLDATASIZE 
    0x20d: v20d = SUB v20c, v209(0x4)
    0x20f: v20f = ADD v209(0x4), v20d
    0x213: v213 = CALLDATALOAD v209(0x4)
    0x215: v215(0x20) = CONST 
    0x217: v217(0x24) = ADD v215(0x20), v209(0x4)
    0x21d: v21d = CALLDATALOAD v217(0x24)
    0x21f: v21f(0x20) = CONST 
    0x221: v221(0x44) = ADD v21f(0x20), v217(0x24)
    0x227: v227 = CALLDATALOAD v221(0x44)
    0x229: v229(0x20) = CONST 
    0x22b: v22b(0x64) = ADD v229(0x20), v221(0x44)
    0x22e: v22e = ADD v209(0x4), v227
    0x230: v230 = CALLDATALOAD v22e
    0x232: v232(0x20) = CONST 
    0x234: v234 = ADD v232(0x20), v22e
    0x238: v238(0x1f) = CONST 
    0x23a: v23a = ADD v238(0x1f), v230
    0x23b: v23b(0x20) = CONST 
    0x23f: v23f = DIV v23a, v23b(0x20)
    0x240: v240 = MUL v23f, v23b(0x20)
    0x241: v241(0x20) = CONST 
    0x243: v243 = ADD v241(0x20), v240
    0x244: v244(0x40) = CONST 
    0x246: v246 = MLOAD v244(0x40)
    0x249: v249 = ADD v246, v243
    0x24a: v24a(0x40) = CONST 
    0x24c: MSTORE v24a(0x40), v249
    0x254: MSTORE v246, v230
    0x255: v255(0x20) = CONST 
    0x257: v257 = ADD v255(0x20), v246
    0x25d: CALLDATACOPY v257, v234, v230
    0x25f: v25f = ADD v257, v230
    0x26f: v26f(0x339) = CONST 
    0x272: JUMP v26f(0x339)

    Begin block 0x339
    prev=[0x204], succ=[0x416]
    =================================
    0x33a: v33a(0x0) = CONST 
    0x33d: v33d(0x0) = CONST 
    0x340: v340(0x2) = CONST 
    0x342: v342(0x0) = CONST 
    0x345: v345 = SLOAD v340(0x2)
    0x347: v347(0x100) = CONST 
    0x34a: v34a(0x1) = EXP v347(0x100), v342(0x0)
    0x34c: v34c = DIV v345, v34a(0x1)
    0x34d: v34d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x362: v362 = AND v34d(0xffffffffffffffffffffffffffffffffffffffff), v34c
    0x365: v365(0x40) = CONST 
    0x367: v367 = MLOAD v365(0x40)
    0x36a: v36a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37f: v37f = AND v36a(0xffffffffffffffffffffffffffffffffffffffff), v362
    0x380: v380(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x395: v395 = AND v380(0xffffffffffffffffffffffffffffffffffffffff), v37f
    0x396: v396(0x1000000000000000000000000) = CONST 
    0x3a4: v3a4 = MUL v396(0x1000000000000000000000000), v395
    0x3a6: MSTORE v367, v3a4
    0x3a7: v3a7(0x14) = CONST 
    0x3a9: v3a9 = ADD v3a7(0x14), v367
    0x3ac: MSTORE v3a9, v213
    0x3ad: v3ad(0x20) = CONST 
    0x3af: v3af = ADD v3ad(0x20), v3a9
    0x3b2: MSTORE v3af, v21d
    0x3b3: v3b3(0x20) = CONST 
    0x3b5: v3b5 = ADD v3b3(0x20), v3af
    0x3bb: v3bb(0x40) = CONST 
    0x3bd: v3bd = MLOAD v3bb(0x40)
    0x3c0: v3c0 = SUB v3b5, v3bd
    0x3c2: v3c2 = SHA3 v3bd, v3c0
    0x3c6: v3c6(0x40) = CONST 
    0x3c8: v3c8 = MLOAD v3c6(0x40)
    0x3cb: v3cb(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000) = CONST 
    0x3ed: MSTORE v3c8, v3cb(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000)
    0x3ef: v3ef(0x1c) = CONST 
    0x3f1: v3f1 = ADD v3ef(0x1c), v3c8
    0x3f3: v3f3(0x0) = CONST 
    0x3f5: v3f5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3f3(0x0)
    0x3f6: v3f6 = AND v3f5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3c2
    0x3f7: v3f7(0x0) = CONST 
    0x3f9: v3f9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3f7(0x0)
    0x3fa: v3fa = AND v3f9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3f6
    0x3fc: MSTORE v3f1, v3fa
    0x3fd: v3fd(0x20) = CONST 
    0x3ff: v3ff = ADD v3fd(0x20), v3f1
    0x403: v403(0x40) = CONST 
    0x405: v405 = MLOAD v403(0x40)
    0x408: v408 = SUB v3ff, v405
    0x40a: v40a = SHA3 v405, v408
    0x40d: v40d(0x416) = CONST 
    0x412: v412(0x683) = CONST 
    0x415: v415_0 = CALLPRIVATE v412(0x683), v40a, v246, v40d(0x416)

    Begin block 0x416
    prev=[0x339], succ=[0x470, 0x474]
    =================================
    0x41a: v41a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42f: v42f = AND v41a(0xffffffffffffffffffffffffffffffffffffffff), v415_0
    0x430: v430(0x2) = CONST 
    0x432: v432(0x0) = CONST 
    0x435: v435 = SLOAD v430(0x2)
    0x437: v437(0x100) = CONST 
    0x43a: v43a(0x1) = EXP v437(0x100), v432(0x0)
    0x43c: v43c = DIV v435, v43a(0x1)
    0x43d: v43d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x452: v452 = AND v43d(0xffffffffffffffffffffffffffffffffffffffff), v43c
    0x453: v453(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x468: v468 = AND v453(0xffffffffffffffffffffffffffffffffffffffff), v452
    0x469: v469 = EQ v468, v42f
    0x46a: v46a = ISZERO v469
    0x46b: v46b = ISZERO v46a
    0x46c: v46c(0x474) = CONST 
    0x46f: JUMPI v46c(0x474), v46b

    Begin block 0x470
    prev=[0x416], succ=[]
    =================================
    0x470: v470(0x0) = CONST 
    0x473: REVERT v470(0x0), v470(0x0)

    Begin block 0x474
    prev=[0x416], succ=[0x4dd, 0x4e1]
    =================================
    0x475: v475 = CALLER 
    0x476: v476(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48b: v48b = AND v476(0xffffffffffffffffffffffffffffffffffffffff), v475
    0x48c: v48c(0x1) = CONST 
    0x48e: v48e(0x0) = CONST 
    0x492: MSTORE v48e(0x0), v213
    0x493: v493(0x20) = CONST 
    0x495: v495(0x20) = ADD v493(0x20), v48e(0x0)
    0x498: MSTORE v495(0x20), v48c(0x1)
    0x499: v499(0x20) = CONST 
    0x49b: v49b(0x40) = ADD v499(0x20), v495(0x20)
    0x49c: v49c(0x0) = CONST 
    0x49e: v49e = SHA3 v49c(0x0), v49b(0x40)
    0x49f: v49f(0x0) = CONST 
    0x4a2: v4a2 = SLOAD v49e
    0x4a4: v4a4(0x100) = CONST 
    0x4a7: v4a7(0x1) = EXP v4a4(0x100), v49f(0x0)
    0x4a9: v4a9 = DIV v4a2, v4a7(0x1)
    0x4aa: v4aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bf: v4bf = AND v4aa(0xffffffffffffffffffffffffffffffffffffffff), v4a9
    0x4c0: v4c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d5: v4d5 = AND v4c0(0xffffffffffffffffffffffffffffffffffffffff), v4bf
    0x4d6: v4d6 = EQ v4d5, v48b
    0x4d7: v4d7 = ISZERO v4d6
    0x4d8: v4d8 = ISZERO v4d7
    0x4d9: v4d9(0x4e1) = CONST 
    0x4dc: JUMPI v4d9(0x4e1), v4d8

    Begin block 0x4dd
    prev=[0x474], succ=[]
    =================================
    0x4dd: v4dd(0x0) = CONST 
    0x4e0: REVERT v4dd(0x0), v4dd(0x0)

    Begin block 0x4e1
    prev=[0x474], succ=[0x4fd, 0x501]
    =================================
    0x4e3: v4e3(0x0) = CONST 
    0x4e8: MSTORE v4e3(0x0), v213
    0x4e9: v4e9(0x20) = CONST 
    0x4eb: v4eb(0x20) = ADD v4e9(0x20), v4e3(0x0)
    0x4ee: MSTORE v4eb(0x20), v4e3(0x0)
    0x4ef: v4ef(0x20) = CONST 
    0x4f1: v4f1(0x40) = ADD v4ef(0x20), v4eb(0x20)
    0x4f2: v4f2(0x0) = CONST 
    0x4f4: v4f4 = SHA3 v4f2(0x0), v4f1(0x40)
    0x4f5: v4f5 = SLOAD v4f4
    0x4f6: v4f6 = LT v4f5, v21d
    0x4f7: v4f7 = ISZERO v4f6
    0x4f8: v4f8 = ISZERO v4f7
    0x4f9: v4f9(0x501) = CONST 
    0x4fc: JUMPI v4f9(0x501), v4f8

    Begin block 0x4fd
    prev=[0x4e1], succ=[]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x500: REVERT v4fd(0x0), v4fd(0x0)

    Begin block 0x501
    prev=[0x4e1], succ=[0x570, 0x579]
    =================================
    0x502: v502(0x3) = CONST 
    0x504: v504 = SLOAD v502(0x3)
    0x505: v505(0x0) = CONST 
    0x50a: MSTORE v505(0x0), v213
    0x50b: v50b(0x20) = CONST 
    0x50d: v50d(0x20) = ADD v50b(0x20), v505(0x0)
    0x510: MSTORE v50d(0x20), v505(0x0)
    0x511: v511(0x20) = CONST 
    0x513: v513(0x40) = ADD v511(0x20), v50d(0x20)
    0x514: v514(0x0) = CONST 
    0x516: v516 = SHA3 v514(0x0), v513(0x40)
    0x517: v517 = SLOAD v516
    0x519: v519 = SUB v21d, v517
    0x51a: v51a = MUL v519, v504
    0x51e: v51e(0x0) = CONST 
    0x523: MSTORE v51e(0x0), v213
    0x524: v524(0x20) = CONST 
    0x526: v526(0x20) = ADD v524(0x20), v51e(0x0)
    0x529: MSTORE v526(0x20), v51e(0x0)
    0x52a: v52a(0x20) = CONST 
    0x52c: v52c(0x40) = ADD v52a(0x20), v526(0x20)
    0x52d: v52d(0x0) = CONST 
    0x52f: v52f = SHA3 v52d(0x0), v52c(0x40)
    0x532: SSTORE v52f, v21d
    0x534: v534 = CALLER 
    0x535: v535(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54a: v54a = AND v535(0xffffffffffffffffffffffffffffffffffffffff), v534
    0x54b: v54b(0x8fc) = CONST 
    0x551: v551 = ISZERO v51a
    0x552: v552 = MUL v551, v54b(0x8fc)
    0x554: v554(0x40) = CONST 
    0x556: v556 = MLOAD v554(0x40)
    0x557: v557(0x0) = CONST 
    0x559: v559(0x40) = CONST 
    0x55b: v55b = MLOAD v559(0x40)
    0x55e: v55e = SUB v556, v55b
    0x563: v563 = CALL v552, v54a, v51a, v55b, v55e, v55b, v557(0x0)
    0x569: v569 = ISZERO v563
    0x56b: v56b = ISZERO v569
    0x56c: v56c(0x579) = CONST 
    0x56f: JUMPI v56c(0x579), v56b

    Begin block 0x570
    prev=[0x501], succ=[]
    =================================
    0x570: v570 = RETURNDATASIZE 
    0x571: v571(0x0) = CONST 
    0x574: RETURNDATACOPY v571(0x0), v571(0x0), v570
    0x575: v575 = RETURNDATASIZE 
    0x576: v576(0x0) = CONST 
    0x578: REVERT v576(0x0), v575

    Begin block 0x579
    prev=[0x501], succ=[0x273]
    =================================
    0x57b: v57b = CALLER 
    0x57c: v57c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x591: v591 = AND v57c(0xffffffffffffffffffffffffffffffffffffffff), v57b
    0x592: v592(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x5b4: v5b4(0x40) = CONST 
    0x5b6: v5b6 = MLOAD v5b4(0x40)
    0x5ba: MSTORE v5b6, v51a
    0x5bb: v5bb(0x20) = CONST 
    0x5bd: v5bd = ADD v5bb(0x20), v5b6
    0x5c1: v5c1(0x40) = CONST 
    0x5c3: v5c3 = MLOAD v5c1(0x40)
    0x5c6: v5c6 = SUB v5bd, v5c3
    0x5c8: LOG2 v5c3, v5c6, v592(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364), v591
    0x5d0: JUMP v206(0x273)

    Begin block 0x273
    prev=[0x579], succ=[]
    =================================
    0x274: STOP 

}

function register(uint256,address)() public {
    Begin block 0x275
    prev=[], succ=[0x27d, 0x281]
    =================================
    0x276: v276 = CALLVALUE 
    0x278: v278 = ISZERO v276
    0x279: v279(0x281) = CONST 
    0x27c: JUMPI v279(0x281), v278

    Begin block 0x27d
    prev=[0x275], succ=[]
    =================================
    0x27d: v27d(0x0) = CONST 
    0x280: REVERT v27d(0x0), v27d(0x0)

    Begin block 0x281
    prev=[0x275], succ=[0x5d1]
    =================================
    0x283: v283(0x2c0) = CONST 
    0x286: v286(0x4) = CONST 
    0x289: v289 = CALLDATASIZE 
    0x28a: v28a = SUB v289, v286(0x4)
    0x28c: v28c = ADD v286(0x4), v28a
    0x290: v290 = CALLDATALOAD v286(0x4)
    0x292: v292(0x20) = CONST 
    0x294: v294(0x24) = ADD v292(0x20), v286(0x4)
    0x29a: v29a = CALLDATALOAD v294(0x24)
    0x29b: v29b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b0: v2b0 = AND v29b(0xffffffffffffffffffffffffffffffffffffffff), v29a
    0x2b2: v2b2(0x20) = CONST 
    0x2b4: v2b4(0x44) = ADD v2b2(0x20), v294(0x24)
    0x2bc: v2bc(0x5d1) = CONST 
    0x2bf: JUMP v2bc(0x5d1)

    Begin block 0x5d1
    prev=[0x281], succ=[0x629, 0x62d]
    =================================
    0x5d2: v5d2(0x2) = CONST 
    0x5d4: v5d4(0x0) = CONST 
    0x5d7: v5d7 = SLOAD v5d2(0x2)
    0x5d9: v5d9(0x100) = CONST 
    0x5dc: v5dc(0x1) = EXP v5d9(0x100), v5d4(0x0)
    0x5de: v5de = DIV v5d7, v5dc(0x1)
    0x5df: v5df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f4: v5f4 = AND v5df(0xffffffffffffffffffffffffffffffffffffffff), v5de
    0x5f5: v5f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x60a: v60a = AND v5f5(0xffffffffffffffffffffffffffffffffffffffff), v5f4
    0x60b: v60b = CALLER 
    0x60c: v60c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x621: v621 = AND v60c(0xffffffffffffffffffffffffffffffffffffffff), v60b
    0x622: v622 = EQ v621, v60a
    0x623: v623 = ISZERO v622
    0x624: v624 = ISZERO v623
    0x625: v625(0x62d) = CONST 
    0x628: JUMPI v625(0x62d), v624

    Begin block 0x629
    prev=[0x5d1], succ=[]
    =================================
    0x629: v629(0x0) = CONST 
    0x62c: REVERT v629(0x0), v629(0x0)

    Begin block 0x62d
    prev=[0x5d1], succ=[0x2c0]
    =================================
    0x62f: v62f(0x1) = CONST 
    0x631: v631(0x0) = CONST 
    0x635: MSTORE v631(0x0), v290
    0x636: v636(0x20) = CONST 
    0x638: v638(0x20) = ADD v636(0x20), v631(0x0)
    0x63b: MSTORE v638(0x20), v62f(0x1)
    0x63c: v63c(0x20) = CONST 
    0x63e: v63e(0x40) = ADD v63c(0x20), v638(0x20)
    0x63f: v63f(0x0) = CONST 
    0x641: v641 = SHA3 v63f(0x0), v63e(0x40)
    0x642: v642(0x0) = CONST 
    0x644: v644(0x100) = CONST 
    0x647: v647(0x1) = EXP v644(0x100), v642(0x0)
    0x649: v649 = SLOAD v641
    0x64b: v64b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x660: v660(0xffffffffffffffffffffffffffffffffffffffff) = MUL v64b(0xffffffffffffffffffffffffffffffffffffffff), v647(0x1)
    0x661: v661(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v660(0xffffffffffffffffffffffffffffffffffffffff)
    0x662: v662 = AND v661(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v649
    0x665: v665(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x67a: v67a = AND v665(0xffffffffffffffffffffffffffffffffffffffff), v2b0
    0x67b: v67b = MUL v67a, v647(0x1)
    0x67c: v67c = OR v67b, v662
    0x67e: SSTORE v641, v67c
    0x682: JUMP v283(0x2c0)

    Begin block 0x2c0
    prev=[0x62d], succ=[]
    =================================
    0x2c1: STOP 

}

function 0x683(v683arg0, v683arg1, v683arg2) private {
    Begin block 0x683
    prev=[], succ=[0x697, 0x69f]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: v687(0x0) = CONST 
    0x68a: v68a(0x0) = CONST 
    0x68c: v68c(0x41) = CONST 
    0x68f: v68f = MLOAD v683arg1
    0x690: v690 = EQ v68f, v68c(0x41)
    0x691: v691 = ISZERO v690
    0x692: v692 = ISZERO v691
    0x693: v693(0x69f) = CONST 
    0x696: JUMPI v693(0x69f), v692

    Begin block 0x697
    prev=[0x683], succ=[0x327c]
    =================================
    0x697: v697(0x0) = CONST 
    0x69b: v69b(0x327c) = CONST 
    0x69e: JUMP v69b(0x327c)

    Begin block 0x327c
    prev=[0x697], succ=[]
    =================================
    0x3285: RETURNPRIVATE v683arg2, v697(0x0)

    Begin block 0x69f
    prev=[0x683], succ=[0x6c4, 0x6ca]
    =================================
    0x6a0: v6a0(0x20) = CONST 
    0x6a3: v6a3 = ADD v683arg1, v6a0(0x20)
    0x6a4: v6a4 = MLOAD v6a3
    0x6a7: v6a7(0x40) = CONST 
    0x6aa: v6aa = ADD v683arg1, v6a7(0x40)
    0x6ab: v6ab = MLOAD v6aa
    0x6ae: v6ae(0x60) = CONST 
    0x6b1: v6b1 = ADD v683arg1, v6ae(0x60)
    0x6b2: v6b2 = MLOAD v6b1
    0x6b3: v6b3(0x0) = CONST 
    0x6b5: v6b5 = BYTE v6b3(0x0), v6b2
    0x6b8: v6b8(0x1b) = CONST 
    0x6bb: v6bb(0xff) = CONST 
    0x6bd: v6bd = AND v6bb(0xff), v6b5
    0x6be: v6be = LT v6bd, v6b8(0x1b)
    0x6bf: v6bf = ISZERO v6be
    0x6c0: v6c0(0x6ca) = CONST 
    0x6c3: JUMPI v6c0(0x6ca), v6bf

    Begin block 0x6c4
    prev=[0x69f], succ=[0x6ca]
    =================================
    0x6c4: v6c4(0x1b) = CONST 
    0x6c7: v6c7 = ADD v6b5, v6c4(0x1b)
    0xf0e: vf0e(0x6ca) = CONST 
    0xf2e: JUMP vf0e(0x6ca)

    Begin block 0x6ca
    prev=[0x69f, 0x6c4], succ=[0x738, 0x741]
    =================================
    0x6ca_0x1: v6ca_1 = PHI v6b5, v6c7
    0x6cb: v6cb(0x1) = CONST 
    0x6d1: v6d1(0x40) = CONST 
    0x6d3: v6d3 = MLOAD v6d1(0x40)
    0x6d4: v6d4(0x0) = CONST 
    0x6d7: MSTORE v6d3, v6d4(0x0)
    0x6d8: v6d8(0x20) = CONST 
    0x6da: v6da = ADD v6d8(0x20), v6d3
    0x6db: v6db(0x40) = CONST 
    0x6dd: MSTORE v6db(0x40), v6da
    0x6de: v6de(0x40) = CONST 
    0x6e0: v6e0 = MLOAD v6de(0x40)
    0x6e3: v6e3(0x0) = CONST 
    0x6e5: v6e5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v6e3(0x0)
    0x6e6: v6e6 = AND v6e5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v683arg0
    0x6e7: v6e7(0x0) = CONST 
    0x6e9: v6e9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v6e7(0x0)
    0x6ea: v6ea = AND v6e9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6e6
    0x6ec: MSTORE v6e0, v6ea
    0x6ed: v6ed(0x20) = CONST 
    0x6ef: v6ef = ADD v6ed(0x20), v6e0
    0x6f1: v6f1(0xff) = CONST 
    0x6f3: v6f3 = AND v6f1(0xff), v6ca_1
    0x6f4: v6f4(0xff) = CONST 
    0x6f6: v6f6 = AND v6f4(0xff), v6f3
    0x6f8: MSTORE v6ef, v6f6
    0x6f9: v6f9(0x20) = CONST 
    0x6fb: v6fb = ADD v6f9(0x20), v6ef
    0x6fd: v6fd(0x0) = CONST 
    0x6ff: v6ff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v6fd(0x0)
    0x700: v700 = AND v6ff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6a4
    0x701: v701(0x0) = CONST 
    0x703: v703(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v701(0x0)
    0x704: v704 = AND v703(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v700
    0x706: MSTORE v6fb, v704
    0x707: v707(0x20) = CONST 
    0x709: v709 = ADD v707(0x20), v6fb
    0x70b: v70b(0x0) = CONST 
    0x70d: v70d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v70b(0x0)
    0x70e: v70e = AND v70d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6ab
    0x70f: v70f(0x0) = CONST 
    0x711: v711(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v70f(0x0)
    0x712: v712 = AND v711(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v70e
    0x714: MSTORE v709, v712
    0x715: v715(0x20) = CONST 
    0x717: v717 = ADD v715(0x20), v709
    0x71e: v71e(0x20) = CONST 
    0x720: v720(0x40) = CONST 
    0x722: v722 = MLOAD v720(0x40)
    0x723: v723(0x20) = CONST 
    0x726: v726 = SUB v722, v723(0x20)
    0x72a: v72a = SUB v717, v722
    0x72c: v72c(0x0) = CONST 
    0x72f: v72f = GAS 
    0x730: v730 = CALL v72f, v6cb(0x1), v72c(0x0), v722, v72a, v726, v71e(0x20)
    0x731: v731 = ISZERO v730
    0x733: v733 = ISZERO v731
    0x734: v734(0x741) = CONST 
    0x737: JUMPI v734(0x741), v733

    Begin block 0x738
    prev=[0x6ca], succ=[]
    =================================
    0x738: v738 = RETURNDATASIZE 
    0x739: v739(0x0) = CONST 
    0x73c: RETURNDATACOPY v739(0x0), v739(0x0), v738
    0x73d: v73d = RETURNDATASIZE 
    0x73e: v73e(0x0) = CONST 
    0x740: REVERT v73e(0x0), v73d

    Begin block 0x741
    prev=[0x6ca], succ=[0x32a5]
    =================================
    0x745: v745(0x20) = CONST 
    0x747: v747(0x40) = CONST 
    0x749: v749 = MLOAD v747(0x40)
    0x74a: v74a = SUB v749, v745(0x20)
    0x74b: v74b = MLOAD v74a
    0x190e: v190e(0x32a5) = CONST 
    0x192e: JUMP v190e(0x32a5)

    Begin block 0x32a5
    prev=[0x741], succ=[]
    =================================
    0x32ae: RETURNPRIVATE v683arg2, v74b

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[]
    =================================
    0x79: v79 = CALLER 
    0x7a: v7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f: v8f = AND v7a(0xffffffffffffffffffffffffffffffffffffffff), v79
    0x90: v90(0xe1fffcc4923d04b559f4d29a8bfc6cda04eb5b0d3c460751c2402c5c5cc9109c) = CONST 
    0xb1: vb1 = CALLVALUE 
    0xb2: vb2(0x40) = CONST 
    0xb4: vb4 = MLOAD vb2(0x40)
    0xb8: MSTORE vb4, vb1
    0xb9: vb9(0x20) = CONST 
    0xbb: vbb = ADD vb9(0x20), vb4
    0xbf: vbf(0x40) = CONST 
    0xc1: vc1 = MLOAD vbf(0x40)
    0xc4: vc4 = SUB vbb, vc1
    0xc6: LOG2 vc1, vc4, v90(0xe1fffcc4923d04b559f4d29a8bfc6cda04eb5b0d3c460751c2402c5c5cc9109c), v8f
    0xc7: STOP 

}

function used(uint256)() public {
    Begin block 0xc8
    prev=[], succ=[0xd0, 0xd4]
    =================================
    0xc9: vc9 = CALLVALUE 
    0xcb: vcb = ISZERO vc9
    0xcc: vcc(0xd4) = CONST 
    0xcf: JUMPI vcc(0xd4), vcb

    Begin block 0xd0
    prev=[0xc8], succ=[]
    =================================
    0xd0: vd0(0x0) = CONST 
    0xd3: REVERT vd0(0x0), vd0(0x0)

    Begin block 0xd4
    prev=[0xc8], succ=[0x2c2]
    =================================
    0xd6: vd6(0xf3) = CONST 
    0xd9: vd9(0x4) = CONST 
    0xdc: vdc = CALLDATASIZE 
    0xdd: vdd = SUB vdc, vd9(0x4)
    0xdf: vdf = ADD vd9(0x4), vdd
    0xe3: ve3 = CALLDATALOAD vd9(0x4)
    0xe5: ve5(0x20) = CONST 
    0xe7: ve7(0x24) = ADD ve5(0x20), vd9(0x4)
    0xef: vef(0x2c2) = CONST 
    0xf2: JUMP vef(0x2c2)

    Begin block 0x2c2
    prev=[0xd4], succ=[0xf3]
    =================================
    0x2c3: v2c3(0x0) = CONST 
    0x2c5: v2c5(0x20) = CONST 
    0x2c7: MSTORE v2c5(0x20), v2c3(0x0)
    0x2c9: v2c9(0x0) = CONST 
    0x2cb: MSTORE v2c9(0x0), ve3
    0x2cc: v2cc(0x40) = CONST 
    0x2ce: v2ce(0x0) = CONST 
    0x2d0: v2d0 = SHA3 v2ce(0x0), v2cc(0x40)
    0x2d1: v2d1(0x0) = CONST 
    0x2d7: v2d7 = SLOAD v2d0
    0x2d9: JUMP vd6(0xf3)

    Begin block 0xf3
    prev=[0x2c2], succ=[]
    =================================
    0xf4: vf4(0x40) = CONST 
    0xf6: vf6 = MLOAD vf4(0x40)
    0xfa: MSTORE vf6, v2d7
    0xfb: vfb(0x20) = CONST 
    0xfd: vfd = ADD vfb(0x20), vf6
    0x101: v101(0x40) = CONST 
    0x103: v103 = MLOAD v101(0x40)
    0x106: v106 = SUB vfd, v103
    0x108: RETURN v103, v106

}

