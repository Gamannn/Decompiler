// ---- Gigahorse recovered facts ----
// Contract: b05_contract_113
// Public functions (10):
//   burnAddress()  [0x70d5ae05]
//   changeOwner(address)  [0xa6f9dae1]
//   exchangeTokens(uint256)  [0x40477126]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   tokenDecimals()  [0x3b97e856]
//   typeToken()  [0xac5d2dbf]
//   unburnedTypeTokens()  [0x2078166]
//   updateWeiPerWholeToken(uint256)  [0xc97ca645]
//   weiPerWholeToken()  [0x82fa7f8b]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// Access-guarded functions (2):
//   changeOwner(address) guarded by stor0x1_0_19 [owner/access-guarded]
//   updateWeiPerWholeToken(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xab0c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x470c: v470c(0xab0c) = CONST 
    0x472c: JUMPI v470c(0xab0c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xb50c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2078166) = CONST 
    0x3c: v3c = EQ v37(0x2078166), v35
    0x510c: v510c(0xb50c) = CONST 
    0x512c: JUMPI v510c(0xb50c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xbf0c]
    =================================
    0x42: v42(0x3b97e856) = CONST 
    0x47: v47 = EQ v42(0x3b97e856), v35
    0x5b0c: v5b0c(0xbf0c) = CONST 
    0x5b2c: JUMPI v5b0c(0xbf0c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xc90c]
    =================================
    0x4d: v4d(0x40477126) = CONST 
    0x52: v52 = EQ v4d(0x40477126), v35
    0x650c: v650c(0xc90c) = CONST 
    0x652c: JUMPI v650c(0xc90c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xd30c]
    =================================
    0x58: v58(0x70d5ae05) = CONST 
    0x5d: v5d = EQ v58(0x70d5ae05), v35
    0x6f0c: v6f0c(0xd30c) = CONST 
    0x6f2c: JUMPI v6f0c(0xd30c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xdd0c]
    =================================
    0x63: v63(0x82fa7f8b) = CONST 
    0x68: v68 = EQ v63(0x82fa7f8b), v35
    0x790c: v790c(0xdd0c) = CONST 
    0x792c: JUMPI v790c(0xdd0c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xe70c]
    =================================
    0x6e: v6e(0x8da5cb5b) = CONST 
    0x73: v73 = EQ v6e(0x8da5cb5b), v35
    0x830c: v830c(0xe70c) = CONST 
    0x832c: JUMPI v830c(0xe70c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0xf10c]
    =================================
    0x79: v79(0xa6f9dae1) = CONST 
    0x7e: v7e = EQ v79(0xa6f9dae1), v35
    0x8d0c: v8d0c(0xf10c) = CONST 
    0x8d2c: JUMPI v8d0c(0xf10c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0xfb0c]
    =================================
    0x84: v84(0xac5d2dbf) = CONST 
    0x89: v89 = EQ v84(0xac5d2dbf), v35
    0x970c: v970c(0xfb0c) = CONST 
    0x972c: JUMPI v970c(0xfb0c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0xab0c, 0x1050c]
    =================================
    0x8f: v8f(0xc97ca645) = CONST 
    0x94: v94 = EQ v8f(0xc97ca645), v35
    0xa10c: va10c(0x1050c) = CONST 
    0xa12c: JUMPI va10c(0x1050c), v94

    Begin block 0xab0c
    prev=[0x0, 0x8e], succ=[]
    =================================
    0xab2c: vab2c(0x99) = CONST 
    0xab4c: CALLPRIVATE vab2c(0x99)

    Begin block 0x1050c
    prev=[0x8e], succ=[]
    =================================
    0x1052c: v1052c(0x291) = CONST 
    0x1054c: CALLPRIVATE v1052c(0x291)

    Begin block 0xfb0c
    prev=[0x83], succ=[]
    =================================
    0xfb2c: vfb2c(0x23a) = CONST 
    0xfb4c: CALLPRIVATE vfb2c(0x23a)

    Begin block 0xf10c
    prev=[0x78], succ=[]
    =================================
    0xf12c: vf12c(0x1f7) = CONST 
    0xf14c: CALLPRIVATE vf12c(0x1f7)

    Begin block 0xe70c
    prev=[0x6d], succ=[]
    =================================
    0xe72c: ve72c(0x1a0) = CONST 
    0xe74c: CALLPRIVATE ve72c(0x1a0)

    Begin block 0xdd0c
    prev=[0x62], succ=[]
    =================================
    0xdd2c: vdd2c(0x175) = CONST 
    0xdd4c: CALLPRIVATE vdd2c(0x175)

    Begin block 0xd30c
    prev=[0x57], succ=[]
    =================================
    0xd32c: vd32c(0x11e) = CONST 
    0xd34c: CALLPRIVATE vd32c(0x11e)

    Begin block 0xc90c
    prev=[0x4c], succ=[]
    =================================
    0xc92c: vc92c(0xf1) = CONST 
    0xc94c: CALLPRIVATE vc92c(0xf1)

    Begin block 0xbf0c
    prev=[0x41], succ=[]
    =================================
    0xbf2c: vbf2c(0xc6) = CONST 
    0xbf4c: CALLPRIVATE vbf2c(0xc6)

    Begin block 0xb50c
    prev=[0xd], succ=[]
    =================================
    0xb52c: vb52c(0x9b) = CONST 
    0xb54c: CALLPRIVATE vb52c(0x9b)

}

function burnAddress()() public {
    Begin block 0x11e
    prev=[], succ=[0x126, 0x12a]
    =================================
    0x11f: v11f = CALLVALUE 
    0x121: v121 = ISZERO v11f
    0x122: v122(0x12a) = CONST 
    0x125: JUMPI v122(0x12a), v121

    Begin block 0x126
    prev=[0x11e], succ=[]
    =================================
    0x126: v126(0x0) = CONST 
    0x129: REVERT v126(0x0), v126(0x0)

    Begin block 0x12a
    prev=[0x11e], succ=[0x512]
    =================================
    0x12c: v12c(0x133) = CONST 
    0x12f: v12f(0x512) = CONST 
    0x132: JUMP v12f(0x512)

    Begin block 0x512
    prev=[0x12a], succ=[0x133]
    =================================
    0x513: v513(0x2) = CONST 
    0x515: v515(0x0) = CONST 
    0x518: v518 = SLOAD v513(0x2)
    0x51a: v51a(0x100) = CONST 
    0x51d: v51d(0x1) = EXP v51a(0x100), v515(0x0)
    0x51f: v51f = DIV v518, v51d(0x1)
    0x520: v520(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x535: v535 = AND v520(0xffffffffffffffffffffffffffffffffffffffff), v51f
    0x537: JUMP v12c(0x133)

    Begin block 0x133
    prev=[0x512], succ=[]
    =================================
    0x134: v134(0x40) = CONST 
    0x136: v136 = MLOAD v134(0x40)
    0x139: v139(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e: v14e = AND v139(0xffffffffffffffffffffffffffffffffffffffff), v535
    0x14f: v14f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164: v164 = AND v14f(0xffffffffffffffffffffffffffffffffffffffff), v14e
    0x166: MSTORE v136, v164
    0x167: v167(0x20) = CONST 
    0x169: v169 = ADD v167(0x20), v136
    0x16d: v16d(0x40) = CONST 
    0x16f: v16f = MLOAD v16d(0x40)
    0x172: v172 = SUB v169, v16f
    0x174: RETURN v16f, v172

}

function weiPerWholeToken()() public {
    Begin block 0x175
    prev=[], succ=[0x17d, 0x181]
    =================================
    0x176: v176 = CALLVALUE 
    0x178: v178 = ISZERO v176
    0x179: v179(0x181) = CONST 
    0x17c: JUMPI v179(0x181), v178

    Begin block 0x17d
    prev=[0x175], succ=[]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x180: REVERT v17d(0x0), v17d(0x0)

    Begin block 0x181
    prev=[0x175], succ=[0x538]
    =================================
    0x183: v183(0x18a) = CONST 
    0x186: v186(0x538) = CONST 
    0x189: JUMP v186(0x538)

    Begin block 0x538
    prev=[0x181], succ=[0x18a]
    =================================
    0x539: v539(0x5) = CONST 
    0x53b: v53b = SLOAD v539(0x5)
    0x53d: JUMP v183(0x18a)

    Begin block 0x18a
    prev=[0x538], succ=[]
    =================================
    0x18b: v18b(0x40) = CONST 
    0x18d: v18d = MLOAD v18b(0x40)
    0x191: MSTORE v18d, v53b
    0x192: v192(0x20) = CONST 
    0x194: v194 = ADD v192(0x20), v18d
    0x198: v198(0x40) = CONST 
    0x19a: v19a = MLOAD v198(0x40)
    0x19d: v19d = SUB v194, v19a
    0x19f: RETURN v19a, v19d

}

function owner()() public {
    Begin block 0x1a0
    prev=[], succ=[0x1a8, 0x1ac]
    =================================
    0x1a1: v1a1 = CALLVALUE 
    0x1a3: v1a3 = ISZERO v1a1
    0x1a4: v1a4(0x1ac) = CONST 
    0x1a7: JUMPI v1a4(0x1ac), v1a3

    Begin block 0x1a8
    prev=[0x1a0], succ=[]
    =================================
    0x1a8: v1a8(0x0) = CONST 
    0x1ab: REVERT v1a8(0x0), v1a8(0x0)

    Begin block 0x1ac
    prev=[0x1a0], succ=[0x53e]
    =================================
    0x1ae: v1ae(0x1b5) = CONST 
    0x1b1: v1b1(0x53e) = CONST 
    0x1b4: JUMP v1b1(0x53e)

    Begin block 0x53e
    prev=[0x1ac], succ=[0x1b5]
    =================================
    0x53f: v53f(0x1) = CONST 
    0x541: v541(0x0) = CONST 
    0x544: v544 = SLOAD v53f(0x1)
    0x546: v546(0x100) = CONST 
    0x549: v549(0x1) = EXP v546(0x100), v541(0x0)
    0x54b: v54b = DIV v544, v549(0x1)
    0x54c: v54c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x561: v561 = AND v54c(0xffffffffffffffffffffffffffffffffffffffff), v54b
    0x563: JUMP v1ae(0x1b5)

    Begin block 0x1b5
    prev=[0x53e], succ=[]
    =================================
    0x1b6: v1b6(0x40) = CONST 
    0x1b8: v1b8 = MLOAD v1b6(0x40)
    0x1bb: v1bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d0: v1d0 = AND v1bb(0xffffffffffffffffffffffffffffffffffffffff), v561
    0x1d1: v1d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e6: v1e6 = AND v1d1(0xffffffffffffffffffffffffffffffffffffffff), v1d0
    0x1e8: MSTORE v1b8, v1e6
    0x1e9: v1e9(0x20) = CONST 
    0x1eb: v1eb = ADD v1e9(0x20), v1b8
    0x1ef: v1ef(0x40) = CONST 
    0x1f1: v1f1 = MLOAD v1ef(0x40)
    0x1f4: v1f4 = SUB v1eb, v1f1
    0x1f6: RETURN v1f1, v1f4

}

function changeOwner(address)() public {
    Begin block 0x1f7
    prev=[], succ=[0x1ff, 0x203]
    =================================
    0x1f8: v1f8 = CALLVALUE 
    0x1fa: v1fa = ISZERO v1f8
    0x1fb: v1fb(0x203) = CONST 
    0x1fe: JUMPI v1fb(0x203), v1fa

    Begin block 0x1ff
    prev=[0x1f7], succ=[]
    =================================
    0x1ff: v1ff(0x0) = CONST 
    0x202: REVERT v1ff(0x0), v1ff(0x0)

    Begin block 0x203
    prev=[0x1f7], succ=[0x564]
    =================================
    0x205: v205(0x238) = CONST 
    0x208: v208(0x4) = CONST 
    0x20b: v20b = CALLDATASIZE 
    0x20c: v20c = SUB v20b, v208(0x4)
    0x20e: v20e = ADD v208(0x4), v20c
    0x212: v212 = CALLDATALOAD v208(0x4)
    0x213: v213(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x228: v228 = AND v213(0xffffffffffffffffffffffffffffffffffffffff), v212
    0x22a: v22a(0x20) = CONST 
    0x22c: v22c(0x24) = ADD v22a(0x20), v208(0x4)
    0x234: v234(0x564) = CONST 
    0x237: JUMP v234(0x564)

    Begin block 0x564
    prev=[0x203], succ=[0x5bc, 0x5c0]
    =================================
    0x565: v565(0x1) = CONST 
    0x567: v567(0x0) = CONST 
    0x56a: v56a = SLOAD v565(0x1)
    0x56c: v56c(0x100) = CONST 
    0x56f: v56f(0x1) = EXP v56c(0x100), v567(0x0)
    0x571: v571 = DIV v56a, v56f(0x1)
    0x572: v572(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x587: v587 = AND v572(0xffffffffffffffffffffffffffffffffffffffff), v571
    0x588: v588(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59d: v59d = AND v588(0xffffffffffffffffffffffffffffffffffffffff), v587
    0x59e: v59e = CALLER 
    0x59f: v59f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b4: v5b4 = AND v59f(0xffffffffffffffffffffffffffffffffffffffff), v59e
    0x5b5: v5b5 = EQ v5b4, v59d
    0x5b6: v5b6 = ISZERO v5b5
    0x5b7: v5b7 = ISZERO v5b6
    0x5b8: v5b8(0x5c0) = CONST 
    0x5bb: JUMPI v5b8(0x5c0), v5b7

    Begin block 0x5bc
    prev=[0x564], succ=[]
    =================================
    0x5bc: v5bc(0x0) = CONST 
    0x5bf: REVERT v5bc(0x0), v5bc(0x0)

    Begin block 0x5c0
    prev=[0x564], succ=[0x238]
    =================================
    0x5c2: v5c2(0x1) = CONST 
    0x5c4: v5c4(0x0) = CONST 
    0x5c6: v5c6(0x100) = CONST 
    0x5c9: v5c9(0x1) = EXP v5c6(0x100), v5c4(0x0)
    0x5cb: v5cb = SLOAD v5c2(0x1)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e2: v5e2(0xffffffffffffffffffffffffffffffffffffffff) = MUL v5cd(0xffffffffffffffffffffffffffffffffffffffff), v5c9(0x1)
    0x5e3: v5e3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v5e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e4: v5e4 = AND v5e3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v5cb
    0x5e7: v5e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5fc: v5fc = AND v5e7(0xffffffffffffffffffffffffffffffffffffffff), v228
    0x5fd: v5fd = MUL v5fc, v5c9(0x1)
    0x5fe: v5fe = OR v5fd, v5e4
    0x600: SSTORE v5c2(0x1), v5fe
    0x603: JUMP v205(0x238)

    Begin block 0x238
    prev=[0x5c0], succ=[]
    =================================
    0x239: STOP 

}

function typeToken()() public {
    Begin block 0x23a
    prev=[], succ=[0x242, 0x246]
    =================================
    0x23b: v23b = CALLVALUE 
    0x23d: v23d = ISZERO v23b
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x23a], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x23a], succ=[0x604]
    =================================
    0x248: v248(0x24f) = CONST 
    0x24b: v24b(0x604) = CONST 
    0x24e: JUMP v24b(0x604)

    Begin block 0x604
    prev=[0x246], succ=[0x24f]
    =================================
    0x605: v605(0x0) = CONST 
    0x609: v609 = SLOAD v605(0x0)
    0x60b: v60b(0x100) = CONST 
    0x60e: v60e(0x1) = EXP v60b(0x100), v605(0x0)
    0x610: v610 = DIV v609, v60e(0x1)
    0x611: v611(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x626: v626 = AND v611(0xffffffffffffffffffffffffffffffffffffffff), v610
    0x628: JUMP v248(0x24f)

    Begin block 0x24f
    prev=[0x604], succ=[]
    =================================
    0x250: v250(0x40) = CONST 
    0x252: v252 = MLOAD v250(0x40)
    0x255: v255(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26a: v26a = AND v255(0xffffffffffffffffffffffffffffffffffffffff), v626
    0x26b: v26b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x280: v280 = AND v26b(0xffffffffffffffffffffffffffffffffffffffff), v26a
    0x282: MSTORE v252, v280
    0x283: v283(0x20) = CONST 
    0x285: v285 = ADD v283(0x20), v252
    0x289: v289(0x40) = CONST 
    0x28b: v28b = MLOAD v289(0x40)
    0x28e: v28e = SUB v285, v28b
    0x290: RETURN v28b, v28e

}

function updateWeiPerWholeToken(uint256)() public {
    Begin block 0x291
    prev=[], succ=[0x299, 0x29d]
    =================================
    0x292: v292 = CALLVALUE 
    0x294: v294 = ISZERO v292
    0x295: v295(0x29d) = CONST 
    0x298: JUMPI v295(0x29d), v294

    Begin block 0x299
    prev=[0x291], succ=[]
    =================================
    0x299: v299(0x0) = CONST 
    0x29c: REVERT v299(0x0), v299(0x0)

    Begin block 0x29d
    prev=[0x291], succ=[0x629]
    =================================
    0x29f: v29f(0x2bc) = CONST 
    0x2a2: v2a2(0x4) = CONST 
    0x2a5: v2a5 = CALLDATASIZE 
    0x2a6: v2a6 = SUB v2a5, v2a2(0x4)
    0x2a8: v2a8 = ADD v2a2(0x4), v2a6
    0x2ac: v2ac = CALLDATALOAD v2a2(0x4)
    0x2ae: v2ae(0x20) = CONST 
    0x2b0: v2b0(0x24) = ADD v2ae(0x20), v2a2(0x4)
    0x2b8: v2b8(0x629) = CONST 
    0x2bb: JUMP v2b8(0x629)

    Begin block 0x629
    prev=[0x29d], succ=[0x681, 0x685]
    =================================
    0x62a: v62a(0x1) = CONST 
    0x62c: v62c(0x0) = CONST 
    0x62f: v62f = SLOAD v62a(0x1)
    0x631: v631(0x100) = CONST 
    0x634: v634(0x1) = EXP v631(0x100), v62c(0x0)
    0x636: v636 = DIV v62f, v634(0x1)
    0x637: v637(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64c: v64c = AND v637(0xffffffffffffffffffffffffffffffffffffffff), v636
    0x64d: v64d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x662: v662 = AND v64d(0xffffffffffffffffffffffffffffffffffffffff), v64c
    0x663: v663 = CALLER 
    0x664: v664(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x679: v679 = AND v664(0xffffffffffffffffffffffffffffffffffffffff), v663
    0x67a: v67a = EQ v679, v662
    0x67b: v67b = ISZERO v67a
    0x67c: v67c = ISZERO v67b
    0x67d: v67d(0x685) = CONST 
    0x680: JUMPI v67d(0x685), v67c

    Begin block 0x681
    prev=[0x629], succ=[]
    =================================
    0x681: v681(0x0) = CONST 
    0x684: REVERT v681(0x0), v681(0x0)

    Begin block 0x685
    prev=[0x629], succ=[0x2bc]
    =================================
    0x687: v687(0x5) = CONST 
    0x68b: SSTORE v687(0x5), v2ac
    0x68e: JUMP v29f(0x2bc)

    Begin block 0x2bc
    prev=[0x685], succ=[]
    =================================
    0x2bd: STOP 

}

function 0x6ee(v6eearg0, v6eearg1, v6eearg2) private {
    Begin block 0x6ee
    prev=[], succ=[0x6f9, 0x701]
    =================================
    0x6ef: v6ef(0x0) = CONST 
    0x6f3: v6f3 = EQ v6eearg1, v6ef(0x0)
    0x6f4: v6f4 = ISZERO v6f3
    0x6f5: v6f5(0x701) = CONST 
    0x6f8: JUMPI v6f5(0x701), v6f4

    Begin block 0x6f9
    prev=[0x6ee], succ=[0x234c]
    =================================
    0x6f9: v6f9(0x0) = CONST 
    0x6fd: v6fd(0x234c) = CONST 
    0x700: JUMP v6fd(0x234c)

    Begin block 0x234c
    prev=[0x6f9], succ=[]
    =================================
    0x2351: RETURNPRIVATE v6eearg2, v6f9(0x0)

    Begin block 0x701
    prev=[0x6ee], succ=[0x711, 0x712]
    =================================
    0x704: v704 = MUL v6eearg1, v6eearg0
    0x70b: v70b = ISZERO v6eearg1
    0x70c: v70c = ISZERO v70b
    0x70d: v70d(0x712) = CONST 
    0x710: JUMPI v70d(0x712), v70c

    Begin block 0x711
    prev=[0x701], succ=[]
    =================================
    0x711: THROW 

    Begin block 0x712
    prev=[0x701], succ=[0x71b, 0x71c]
    =================================
    0x713: v713 = DIV v704, v6eearg1
    0x714: v714 = EQ v713, v6eearg0
    0x715: v715 = ISZERO v714
    0x716: v716 = ISZERO v715
    0x717: v717(0x71c) = CONST 
    0x71a: JUMPI v717(0x71c), v716

    Begin block 0x71b
    prev=[0x712], succ=[]
    =================================
    0x71b: THROW 

    Begin block 0x71c
    prev=[0x712], succ=[0x2371]
    =================================
    0x1176: v1176(0x2371) = CONST 
    0x1196: JUMP v1176(0x2371)

    Begin block 0x2371
    prev=[0x71c], succ=[]
    =================================
    0x2376: RETURNPRIVATE v6eearg2, v704

}

function fallback()() public {
    Begin block 0x99
    prev=[], succ=[]
    =================================
    0x9a: STOP 

}

function unburnedTypeTokens()() public {
    Begin block 0x9b
    prev=[], succ=[0xa3, 0xa7]
    =================================
    0x9c: v9c = CALLVALUE 
    0x9e: v9e = ISZERO v9c
    0x9f: v9f(0xa7) = CONST 
    0xa2: JUMPI v9f(0xa7), v9e

    Begin block 0xa3
    prev=[0x9b], succ=[]
    =================================
    0xa3: va3(0x0) = CONST 
    0xa6: REVERT va3(0x0), va3(0x0)

    Begin block 0xa7
    prev=[0x9b], succ=[0x2be]
    =================================
    0xa9: va9(0xb0) = CONST 
    0xac: vac(0x2be) = CONST 
    0xaf: JUMP vac(0x2be)

    Begin block 0x2be
    prev=[0xa7], succ=[0xb0]
    =================================
    0x2bf: v2bf(0x4) = CONST 
    0x2c1: v2c1 = SLOAD v2bf(0x4)
    0x2c3: JUMP va9(0xb0)

    Begin block 0xb0
    prev=[0x2be], succ=[]
    =================================
    0xb1: vb1(0x40) = CONST 
    0xb3: vb3 = MLOAD vb1(0x40)
    0xb7: MSTORE vb3, v2c1
    0xb8: vb8(0x20) = CONST 
    0xba: vba = ADD vb8(0x20), vb3
    0xbe: vbe(0x40) = CONST 
    0xc0: vc0 = MLOAD vbe(0x40)
    0xc3: vc3 = SUB vba, vc0
    0xc5: RETURN vc0, vc3

}

function tokenDecimals()() public {
    Begin block 0xc6
    prev=[], succ=[0xce, 0xd2]
    =================================
    0xc7: vc7 = CALLVALUE 
    0xc9: vc9 = ISZERO vc7
    0xca: vca(0xd2) = CONST 
    0xcd: JUMPI vca(0xd2), vc9

    Begin block 0xce
    prev=[0xc6], succ=[]
    =================================
    0xce: vce(0x0) = CONST 
    0xd1: REVERT vce(0x0), vce(0x0)

    Begin block 0xd2
    prev=[0xc6], succ=[0x2c4]
    =================================
    0xd4: vd4(0xdb) = CONST 
    0xd7: vd7(0x2c4) = CONST 
    0xda: JUMP vd7(0x2c4)

    Begin block 0x2c4
    prev=[0xd2], succ=[0xdb]
    =================================
    0x2c5: v2c5(0x3) = CONST 
    0x2c7: v2c7 = SLOAD v2c5(0x3)
    0x2c9: JUMP vd4(0xdb)

    Begin block 0xdb
    prev=[0x2c4], succ=[]
    =================================
    0xdc: vdc(0x40) = CONST 
    0xde: vde = MLOAD vdc(0x40)
    0xe2: MSTORE vde, v2c7
    0xe3: ve3(0x20) = CONST 
    0xe5: ve5 = ADD ve3(0x20), vde
    0xe9: ve9(0x40) = CONST 
    0xeb: veb = MLOAD ve9(0x40)
    0xee: vee = SUB ve5, veb
    0xf0: RETURN veb, vee

}

function exchangeTokens(uint256)() public {
    Begin block 0xf1
    prev=[], succ=[0xf9, 0xfd]
    =================================
    0xf2: vf2 = CALLVALUE 
    0xf4: vf4 = ISZERO vf2
    0xf5: vf5(0xfd) = CONST 
    0xf8: JUMPI vf5(0xfd), vf4

    Begin block 0xf9
    prev=[0xf1], succ=[]
    =================================
    0xf9: vf9(0x0) = CONST 
    0xfc: REVERT vf9(0x0), vf9(0x0)

    Begin block 0xfd
    prev=[0xf1], succ=[0x2ca]
    =================================
    0xff: vff(0x11c) = CONST 
    0x102: v102(0x4) = CONST 
    0x105: v105 = CALLDATASIZE 
    0x106: v106 = SUB v105, v102(0x4)
    0x108: v108 = ADD v102(0x4), v106
    0x10c: v10c = CALLDATALOAD v102(0x4)
    0x10e: v10e(0x20) = CONST 
    0x110: v110(0x24) = ADD v10e(0x20), v102(0x4)
    0x118: v118(0x2ca) = CONST 
    0x11b: JUMP v118(0x2ca)

    Begin block 0x2ca
    prev=[0xfd], succ=[0x3c1, 0x3c5]
    =================================
    0x2cb: v2cb(0x0) = CONST 
    0x2ce: v2ce(0x0) = CONST 
    0x2d2: v2d2 = SLOAD v2ce(0x0)
    0x2d4: v2d4(0x100) = CONST 
    0x2d7: v2d7(0x1) = EXP v2d4(0x100), v2ce(0x0)
    0x2d9: v2d9 = DIV v2d2, v2d7(0x1)
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ef: v2ef = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2d9
    0x2f0: v2f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x305: v305 = AND v2f0(0xffffffffffffffffffffffffffffffffffffffff), v2ef
    0x306: v306(0x23b872dd) = CONST 
    0x30b: v30b = CALLER 
    0x30c: v30c = ADDRESS 
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x312: v312(0xffffffff) = CONST 
    0x317: v317(0x23b872dd) = AND v312(0xffffffff), v306(0x23b872dd)
    0x318: v318(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x336: v336(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v318(0x100000000000000000000000000000000000000000000000000000000), v317(0x23b872dd)
    0x338: MSTORE v310, v336(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x339: v339(0x4) = CONST 
    0x33b: v33b = ADD v339(0x4), v310
    0x33e: v33e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x353: v353 = AND v33e(0xffffffffffffffffffffffffffffffffffffffff), v30b
    0x354: v354(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x369: v369 = AND v354(0xffffffffffffffffffffffffffffffffffffffff), v353
    0x36b: MSTORE v33b, v369
    0x36c: v36c(0x20) = CONST 
    0x36e: v36e = ADD v36c(0x20), v33b
    0x370: v370(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x385: v385 = AND v370(0xffffffffffffffffffffffffffffffffffffffff), v30c
    0x386: v386(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39b: v39b = AND v386(0xffffffffffffffffffffffffffffffffffffffff), v385
    0x39d: MSTORE v36e, v39b
    0x39e: v39e(0x20) = CONST 
    0x3a0: v3a0 = ADD v39e(0x20), v36e
    0x3a3: MSTORE v3a0, v10c
    0x3a4: v3a4(0x20) = CONST 
    0x3a6: v3a6 = ADD v3a4(0x20), v3a0
    0x3ac: v3ac(0x20) = CONST 
    0x3ae: v3ae(0x40) = CONST 
    0x3b0: v3b0 = MLOAD v3ae(0x40)
    0x3b3: v3b3 = SUB v3a6, v3b0
    0x3b5: v3b5(0x0) = CONST 
    0x3b9: v3b9 = EXTCODESIZE v305
    0x3ba: v3ba = ISZERO v3b9
    0x3bc: v3bc = ISZERO v3ba
    0x3bd: v3bd(0x3c5) = CONST 
    0x3c0: JUMPI v3bd(0x3c5), v3bc

    Begin block 0x3c1
    prev=[0x2ca], succ=[]
    =================================
    0x3c1: v3c1(0x0) = CONST 
    0x3c4: REVERT v3c1(0x0), v3c1(0x0)

    Begin block 0x3c5
    prev=[0x2ca], succ=[0x3d0, 0x3d9]
    =================================
    0x3c7: v3c7 = GAS 
    0x3c8: v3c8 = CALL v3c7, v305, v3b5(0x0), v3b0, v3b3, v3b0, v3ac(0x20)
    0x3c9: v3c9 = ISZERO v3c8
    0x3cb: v3cb = ISZERO v3c9
    0x3cc: v3cc(0x3d9) = CONST 
    0x3cf: JUMPI v3cc(0x3d9), v3cb

    Begin block 0x3d0
    prev=[0x3c5], succ=[]
    =================================
    0x3d0: v3d0 = RETURNDATASIZE 
    0x3d1: v3d1(0x0) = CONST 
    0x3d4: RETURNDATACOPY v3d1(0x0), v3d1(0x0), v3d0
    0x3d5: v3d5 = RETURNDATASIZE 
    0x3d6: v3d6(0x0) = CONST 
    0x3d8: REVERT v3d6(0x0), v3d5

    Begin block 0x3d9
    prev=[0x3c5], succ=[0x3eb, 0x3ef]
    =================================
    0x3de: v3de(0x40) = CONST 
    0x3e0: v3e0 = MLOAD v3de(0x40)
    0x3e1: v3e1 = RETURNDATASIZE 
    0x3e2: v3e2(0x20) = CONST 
    0x3e5: v3e5 = LT v3e1, v3e2(0x20)
    0x3e6: v3e6 = ISZERO v3e5
    0x3e7: v3e7(0x3ef) = CONST 
    0x3ea: JUMPI v3e7(0x3ef), v3e6

    Begin block 0x3eb
    prev=[0x3d9], succ=[]
    =================================
    0x3eb: v3eb(0x0) = CONST 
    0x3ee: REVERT v3eb(0x0), v3eb(0x0)

    Begin block 0x3ef
    prev=[0x3d9], succ=[0x407, 0x40b]
    =================================
    0x3f1: v3f1 = ADD v3e0, v3e1
    0x3f5: v3f5 = MLOAD v3e0
    0x3f7: v3f7(0x20) = CONST 
    0x3f9: v3f9 = ADD v3f7(0x20), v3e0
    0x401: v401 = ISZERO v3f5
    0x402: v402 = ISZERO v401
    0x403: v403(0x40b) = CONST 
    0x406: JUMPI v403(0x40b), v402

    Begin block 0x407
    prev=[0x3ef], succ=[]
    =================================
    0x407: v407(0x0) = CONST 
    0x40a: REVERT v407(0x0), v407(0x0)

    Begin block 0x40b
    prev=[0x3ef], succ=[0x68f]
    =================================
    0x40c: v40c(0x419) = CONST 
    0x410: v410(0x4) = CONST 
    0x412: v412 = SLOAD v410(0x4)
    0x413: v413(0x8) = CONST 
    0x415: v415(0x68f) = CONST 
    0x418: JUMP v415(0x68f)

    Begin block 0x68f
    prev=[0x40b], succ=[0x6ad]
    =================================
    0x690: v690(0x0) = CONST 
    0x693: v693(0x0) = CONST 
    0x695: v695(0x6ad) = CONST 
    0x698: v698(0x1) = CONST 
    0x69b: v69b = ADD v413(0x8), v698(0x1)
    0x69c: v69c(0xa) = CONST 
    0x69e: v69e = EXP v69c(0xa), v69b
    0x6a0: v6a0(0x6ee) = CONST 
    0x6a6: v6a6(0xffffffff) = CONST 
    0x6ab: v6ab(0x6ee) = AND v6a6(0xffffffff), v6a0(0x6ee)
    0x6ac: v6ac_0 = CALLPRIVATE v6ab(0x6ee), v69e, v10c, v695(0x6ad)

    Begin block 0x6ad
    prev=[0x68f], succ=[0x6bd, 0x6be]
    =================================
    0x6b0: v6b0(0xa) = CONST 
    0x6b2: v6b2(0x5) = CONST 
    0x6b7: v6b7 = ISZERO v412
    0x6b8: v6b8 = ISZERO v6b7
    0x6b9: v6b9(0x6be) = CONST 
    0x6bc: JUMPI v6b9(0x6be), v6b8

    Begin block 0x6bd
    prev=[0x6ad], succ=[]
    =================================
    0x6bd: THROW 

    Begin block 0x6be
    prev=[0x6ad], succ=[0x6c8, 0x6c9]
    =================================
    0x6bf: v6bf = DIV v6ac_0, v412
    0x6c0: v6c0 = ADD v6bf, v6b2(0x5)
    0x6c2: v6c2 = ISZERO v6b0(0xa)
    0x6c3: v6c3 = ISZERO v6c2
    0x6c4: v6c4(0x6c9) = CONST 
    0x6c7: JUMPI v6c4(0x6c9), v6c3

    Begin block 0x6c8
    prev=[0x6be], succ=[]
    =================================
    0x6c8: THROW 

    Begin block 0x6c9
    prev=[0x6be], succ=[0x419]
    =================================
    0x6ca: v6ca = DIV v6c0, v6b0(0xa)
    0x6d7: JUMP v40c(0x419)

    Begin block 0x419
    prev=[0x6c9], succ=[0x6d8]
    =================================
    0x41c: v41c(0x45b) = CONST 
    0x420: v420(0x44d) = CONST 
    0x423: v423(0x5f5e100) = CONST 
    0x428: v428 = ADDRESS 
    0x429: v429(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43e: v43e = AND v429(0xffffffffffffffffffffffffffffffffffffffff), v428
    0x43f: v43f = BALANCE v43e
    0x440: v440(0x6d8) = CONST 
    0x446: v446(0xffffffff) = CONST 
    0x44b: v44b(0x6d8) = AND v446(0xffffffff), v440(0x6d8)
    0x44c: JUMP v44b(0x6d8)

    Begin block 0x6d8
    prev=[0x419], succ=[0x6e4, 0x6e5]
    =================================
    0x6d9: v6d9(0x0) = CONST 
    0x6de: v6de = ISZERO v423(0x5f5e100)
    0x6df: v6df = ISZERO v6de
    0x6e0: v6e0(0x6e5) = CONST 
    0x6e3: JUMPI v6e0(0x6e5), v6df

    Begin block 0x6e4
    prev=[0x6d8], succ=[]
    =================================
    0x6e4: THROW 

    Begin block 0x6e5
    prev=[0x6d8], succ=[0x44d]
    =================================
    0x6e6: v6e6 = DIV v43f, v423(0x5f5e100)
    0x6ed: JUMP v420(0x44d)

    Begin block 0x44d
    prev=[0x6e5], succ=[0x45b]
    =================================
    0x44e: v44e(0x6ee) = CONST 
    0x454: v454(0xffffffff) = CONST 
    0x459: v459(0x6ee) = AND v454(0xffffffff), v44e(0x6ee)
    0x45a: v45a_0 = CALLPRIVATE v459(0x6ee), v6ca, v6e6, v41c(0x45b)

    Begin block 0x45b
    prev=[0x44d], succ=[0x49a, 0x4a3]
    =================================
    0x45e: v45e = CALLER 
    0x45f: v45f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x474: v474 = AND v45f(0xffffffffffffffffffffffffffffffffffffffff), v45e
    0x475: v475(0x8fc) = CONST 
    0x47b: v47b = ISZERO v45a_0
    0x47c: v47c = MUL v47b, v475(0x8fc)
    0x47e: v47e(0x40) = CONST 
    0x480: v480 = MLOAD v47e(0x40)
    0x481: v481(0x0) = CONST 
    0x483: v483(0x40) = CONST 
    0x485: v485 = MLOAD v483(0x40)
    0x488: v488 = SUB v480, v485
    0x48d: v48d = CALL v47c, v474, v45a_0, v485, v488, v485, v481(0x0)
    0x493: v493 = ISZERO v48d
    0x495: v495 = ISZERO v493
    0x496: v496(0x4a3) = CONST 
    0x499: JUMPI v496(0x4a3), v495

    Begin block 0x49a
    prev=[0x45b], succ=[]
    =================================
    0x49a: v49a = RETURNDATASIZE 
    0x49b: v49b(0x0) = CONST 
    0x49e: RETURNDATACOPY v49b(0x0), v49b(0x0), v49a
    0x49f: v49f = RETURNDATASIZE 
    0x4a0: v4a0(0x0) = CONST 
    0x4a2: REVERT v4a0(0x0), v49f

    Begin block 0x4a3
    prev=[0x45b], succ=[0x726]
    =================================
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a9: v4a9(0x726) = CONST 
    0x4ac: JUMP v4a9(0x726)

    Begin block 0x726
    prev=[0x4a3], succ=[0x808, 0x80c]
    =================================
    0x727: v727(0x0) = CONST 
    0x72b: v72b = SLOAD v727(0x0)
    0x72d: v72d(0x100) = CONST 
    0x730: v730(0x1) = EXP v72d(0x100), v727(0x0)
    0x732: v732 = DIV v72b, v730(0x1)
    0x733: v733(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x748: v748 = AND v733(0xffffffffffffffffffffffffffffffffffffffff), v732
    0x749: v749(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75e: v75e = AND v749(0xffffffffffffffffffffffffffffffffffffffff), v748
    0x75f: v75f(0xa9059cbb) = CONST 
    0x764: v764(0x2) = CONST 
    0x766: v766(0x0) = CONST 
    0x769: v769 = SLOAD v764(0x2)
    0x76b: v76b(0x100) = CONST 
    0x76e: v76e(0x1) = EXP v76b(0x100), v766(0x0)
    0x770: v770 = DIV v769, v76e(0x1)
    0x771: v771(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x786: v786 = AND v771(0xffffffffffffffffffffffffffffffffffffffff), v770
    0x788: v788(0x40) = CONST 
    0x78a: v78a = MLOAD v788(0x40)
    0x78c: v78c(0xffffffff) = CONST 
    0x791: v791(0xa9059cbb) = AND v78c(0xffffffff), v75f(0xa9059cbb)
    0x792: v792(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x7b0: v7b0(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v792(0x100000000000000000000000000000000000000000000000000000000), v791(0xa9059cbb)
    0x7b2: MSTORE v78a, v7b0(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x7b3: v7b3(0x4) = CONST 
    0x7b5: v7b5 = ADD v7b3(0x4), v78a
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cd: v7cd = AND v7b8(0xffffffffffffffffffffffffffffffffffffffff), v786
    0x7ce: v7ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e3: v7e3 = AND v7ce(0xffffffffffffffffffffffffffffffffffffffff), v7cd
    0x7e5: MSTORE v7b5, v7e3
    0x7e6: v7e6(0x20) = CONST 
    0x7e8: v7e8 = ADD v7e6(0x20), v7b5
    0x7eb: MSTORE v7e8, v10c
    0x7ec: v7ec(0x20) = CONST 
    0x7ee: v7ee = ADD v7ec(0x20), v7e8
    0x7f3: v7f3(0x20) = CONST 
    0x7f5: v7f5(0x40) = CONST 
    0x7f7: v7f7 = MLOAD v7f5(0x40)
    0x7fa: v7fa = SUB v7ee, v7f7
    0x7fc: v7fc(0x0) = CONST 
    0x800: v800 = EXTCODESIZE v75e
    0x801: v801 = ISZERO v800
    0x803: v803 = ISZERO v801
    0x804: v804(0x80c) = CONST 
    0x807: JUMPI v804(0x80c), v803

    Begin block 0x808
    prev=[0x726], succ=[]
    =================================
    0x808: v808(0x0) = CONST 
    0x80b: REVERT v808(0x0), v808(0x0)

    Begin block 0x80c
    prev=[0x726], succ=[0x817, 0x820]
    =================================
    0x80e: v80e = GAS 
    0x80f: v80f = CALL v80e, v75e, v7fc(0x0), v7f7, v7fa, v7f7, v7f3(0x20)
    0x810: v810 = ISZERO v80f
    0x812: v812 = ISZERO v810
    0x813: v813(0x820) = CONST 
    0x816: JUMPI v813(0x820), v812

    Begin block 0x817
    prev=[0x80c], succ=[]
    =================================
    0x817: v817 = RETURNDATASIZE 
    0x818: v818(0x0) = CONST 
    0x81b: RETURNDATACOPY v818(0x0), v818(0x0), v817
    0x81c: v81c = RETURNDATASIZE 
    0x81d: v81d(0x0) = CONST 
    0x81f: REVERT v81d(0x0), v81c

    Begin block 0x820
    prev=[0x80c], succ=[0x832, 0x836]
    =================================
    0x825: v825(0x40) = CONST 
    0x827: v827 = MLOAD v825(0x40)
    0x828: v828 = RETURNDATASIZE 
    0x829: v829(0x20) = CONST 
    0x82c: v82c = LT v828, v829(0x20)
    0x82d: v82d = ISZERO v82c
    0x82e: v82e(0x836) = CONST 
    0x831: JUMPI v82e(0x836), v82d

    Begin block 0x832
    prev=[0x820], succ=[]
    =================================
    0x832: v832(0x0) = CONST 
    0x835: REVERT v832(0x0), v832(0x0)

    Begin block 0x836
    prev=[0x820], succ=[0x84e, 0x852]
    =================================
    0x838: v838 = ADD v827, v828
    0x83c: v83c = MLOAD v827
    0x83e: v83e(0x20) = CONST 
    0x840: v840 = ADD v83e(0x20), v827
    0x848: v848 = ISZERO v83c
    0x849: v849 = ISZERO v848
    0x84a: v84a(0x852) = CONST 
    0x84d: JUMPI v84a(0x852), v849

    Begin block 0x84e
    prev=[0x836], succ=[]
    =================================
    0x84e: v84e(0x0) = CONST 
    0x851: REVERT v84e(0x0), v84e(0x0)

    Begin block 0x852
    prev=[0x836], succ=[0x870]
    =================================
    0x853: v853(0x867) = CONST 
    0x857: v857(0x4) = CONST 
    0x859: v859 = SLOAD v857(0x4)
    0x85a: v85a(0x870) = CONST 
    0x860: v860(0xffffffff) = CONST 
    0x865: v865(0x870) = AND v860(0xffffffff), v85a(0x870)
    0x866: JUMP v865(0x870)

    Begin block 0x870
    prev=[0x852], succ=[0x87d, 0x87e]
    =================================
    0x871: v871(0x0) = CONST 
    0x875: v875 = GT v10c, v859
    0x876: v876 = ISZERO v875
    0x877: v877 = ISZERO v876
    0x878: v878 = ISZERO v877
    0x879: v879(0x87e) = CONST 
    0x87c: JUMPI v879(0x87e), v878

    Begin block 0x87d
    prev=[0x870], succ=[]
    =================================
    0x87d: THROW 

    Begin block 0x87e
    prev=[0x870], succ=[0x867]
    =================================
    0x881: v881 = SUB v859, v10c
    0x888: JUMP v853(0x867)

    Begin block 0x867
    prev=[0x87e], succ=[0x4ad]
    =================================
    0x868: v868(0x4) = CONST 
    0x86c: SSTORE v868(0x4), v881
    0x86f: JUMP v4a5(0x4ad)

    Begin block 0x4ad
    prev=[0x867], succ=[0x11c]
    =================================
    0x4ae: v4ae = CALLER 
    0x4af: v4af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c4: v4c4 = AND v4af(0xffffffffffffffffffffffffffffffffffffffff), v4ae
    0x4c5: v4c5(0xc3466849f492c9641815e2a16b9e59c161a482b83d26b7ff12d1b69222a266c0) = CONST 
    0x4e8: v4e8(0x4) = CONST 
    0x4ea: v4ea = SLOAD v4e8(0x4)
    0x4eb: v4eb(0x40) = CONST 
    0x4ed: v4ed = MLOAD v4eb(0x40)
    0x4f1: MSTORE v4ed, v10c
    0x4f2: v4f2(0x20) = CONST 
    0x4f4: v4f4 = ADD v4f2(0x20), v4ed
    0x4f7: MSTORE v4f4, v45a_0
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4f4
    0x4fd: MSTORE v4fa, v4ea
    0x4fe: v4fe(0x20) = CONST 
    0x500: v500 = ADD v4fe(0x20), v4fa
    0x506: v506(0x40) = CONST 
    0x508: v508 = MLOAD v506(0x40)
    0x50b: v50b = SUB v500, v508
    0x50d: LOG2 v508, v50b, v4c5(0xc3466849f492c9641815e2a16b9e59c161a482b83d26b7ff12d1b69222a266c0), v4c4
    0x511: JUMP vff(0x11c)

    Begin block 0x11c
    prev=[0x4ad], succ=[]
    =================================
    0x11d: STOP 

}

