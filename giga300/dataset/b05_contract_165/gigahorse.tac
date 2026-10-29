// ---- Gigahorse recovered facts ----
// Contract: b05_contract_165
// Public functions (10):
//   countOfCharity()  [0xa36ce52d]
//   countOfInvestors()  [0xf3f7d633]
//   fallback()  [0x00000000]
//   holderAdvPercent(address)  [0x48e624eb]
//   payoutAmount(address)  [0x8271bd99]
//   percentRate()  [0x8090114f]
//   percentWithdrawn(address)  [0xc4b47ec8]
//   percentWithdrawnPure(address)  [0x8dcaa47]
//   userDeposit(address)  [0xd1260edd]
//   userTime(address)  [0xaa66bfb9]
// Storage (6 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x15724]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xf324: vf324(0x15724) = CONST 
    0xf344: JUMPI vf324(0x15724), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x16124]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x8dcaa47) = CONST 
    0x3b: v3b = EQ v34, v35(0x8dcaa47)
    0xfd24: vfd24(0x16124) = CONST 
    0xfd44: JUMPI vfd24(0x16124), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x16b24]
    =================================
    0x41: v41(0x48e624eb) = CONST 
    0x46: v46 = EQ v41(0x48e624eb), v34
    0x10724: v10724(0x16b24) = CONST 
    0x10744: JUMPI v10724(0x16b24), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x17524]
    =================================
    0x4c: v4c(0x8090114f) = CONST 
    0x51: v51 = EQ v4c(0x8090114f), v34
    0x11124: v11124(0x17524) = CONST 
    0x11144: JUMPI v11124(0x17524), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x17f24]
    =================================
    0x57: v57(0x8271bd99) = CONST 
    0x5c: v5c = EQ v57(0x8271bd99), v34
    0x11b24: v11b24(0x17f24) = CONST 
    0x11b44: JUMPI v11b24(0x17f24), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x18924]
    =================================
    0x62: v62(0xa36ce52d) = CONST 
    0x67: v67 = EQ v62(0xa36ce52d), v34
    0x12524: v12524(0x18924) = CONST 
    0x12544: JUMPI v12524(0x18924), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x19324]
    =================================
    0x6d: v6d(0xaa66bfb9) = CONST 
    0x72: v72 = EQ v6d(0xaa66bfb9), v34
    0x12f24: v12f24(0x19324) = CONST 
    0x12f44: JUMPI v12f24(0x19324), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x19d24]
    =================================
    0x78: v78(0xc4b47ec8) = CONST 
    0x7d: v7d = EQ v78(0xc4b47ec8), v34
    0x13924: v13924(0x19d24) = CONST 
    0x13944: JUMPI v13924(0x19d24), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1a724]
    =================================
    0x83: v83(0xd1260edd) = CONST 
    0x88: v88 = EQ v83(0xd1260edd), v34
    0x14324: v14324(0x1a724) = CONST 
    0x14344: JUMPI v14324(0x1a724), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x15724, 0x1b124]
    =================================
    0x8e: v8e(0xf3f7d633) = CONST 
    0x93: v93 = EQ v8e(0xf3f7d633), v34
    0x14d24: v14d24(0x1b124) = CONST 
    0x14d44: JUMPI v14d24(0x1b124), v93

    Begin block 0x15724
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x15744: v15744(0x98) = CONST 
    0x15764: CALLPRIVATE v15744(0x98)

    Begin block 0x1b124
    prev=[0x8d], succ=[]
    =================================
    0x1b144: v1b144(0x1bf) = CONST 
    0x1b164: CALLPRIVATE v1b144(0x1bf)

    Begin block 0x1a724
    prev=[0x82], succ=[]
    =================================
    0x1a744: v1a744(0x19e) = CONST 
    0x1a764: CALLPRIVATE v1a744(0x19e)

    Begin block 0x19d24
    prev=[0x77], succ=[]
    =================================
    0x19d44: v19d44(0x17d) = CONST 
    0x19d64: CALLPRIVATE v19d44(0x17d)

    Begin block 0x19324
    prev=[0x6c], succ=[]
    =================================
    0x19344: v19344(0x15c) = CONST 
    0x19364: CALLPRIVATE v19344(0x15c)

    Begin block 0x18924
    prev=[0x61], succ=[]
    =================================
    0x18944: v18944(0x147) = CONST 
    0x18964: CALLPRIVATE v18944(0x147)

    Begin block 0x17f24
    prev=[0x56], succ=[]
    =================================
    0x17f44: v17f44(0x126) = CONST 
    0x17f64: CALLPRIVATE v17f44(0x126)

    Begin block 0x17524
    prev=[0x4b], succ=[]
    =================================
    0x17544: v17544(0x111) = CONST 
    0x17564: CALLPRIVATE v17544(0x111)

    Begin block 0x16b24
    prev=[0x40], succ=[]
    =================================
    0x16b44: v16b44(0xf0) = CONST 
    0x16b64: CALLPRIVATE v16b44(0xf0)

    Begin block 0x16124
    prev=[0xd], succ=[]
    =================================
    0x16144: v16144(0xbd) = CONST 
    0x16164: CALLPRIVATE v16144(0xbd)

}

function percentRate()() public {
    Begin block 0x111
    prev=[], succ=[0x119, 0x11d]
    =================================
    0x112: v112 = CALLVALUE 
    0x114: v114 = ISZERO v112
    0x115: v115(0x11d) = CONST 
    0x118: JUMPI v115(0x11d), v114

    Begin block 0x119
    prev=[0x111], succ=[]
    =================================
    0x119: v119(0x0) = CONST 
    0x11c: REVERT v119(0x0), v119(0x0)

    Begin block 0x11d
    prev=[0x111], succ=[0x7452]
    =================================
    0x11f: v11f(0x7452) = CONST 
    0x122: v122(0x3ed) = CONST 
    0x125: v125_0 = CALLPRIVATE v122(0x3ed), v11f(0x7452)

    Begin block 0x7452
    prev=[0x11d], succ=[]
    =================================
    0x7453: v7453(0x40) = CONST 
    0x7456: v7456 = MLOAD v7453(0x40)
    0x7459: MSTORE v7456, v125_0
    0x745a: v745a = MLOAD v7453(0x40)
    0x745e: v745e = SUB v7456, v745a
    0x745f: v745f(0x20) = CONST 
    0x7461: v7461 = ADD v745f(0x20), v745e
    0x7463: RETURN v745a, v7461

}

function payoutAmount(address)() public {
    Begin block 0x126
    prev=[], succ=[0x12e, 0x132]
    =================================
    0x127: v127 = CALLVALUE 
    0x129: v129 = ISZERO v127
    0x12a: v12a(0x132) = CONST 
    0x12d: JUMPI v12a(0x132), v129

    Begin block 0x12e
    prev=[0x126], succ=[]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: REVERT v12e(0x0), v12e(0x0)

    Begin block 0x132
    prev=[0x126], succ=[0x7483]
    =================================
    0x134: v134(0x7483) = CONST 
    0x137: v137(0x1) = CONST 
    0x139: v139(0xa0) = CONST 
    0x13b: v13b(0x2) = CONST 
    0x13d: v13d(0x10000000000000000000000000000000000000000) = EXP v13b(0x2), v139(0xa0)
    0x13e: v13e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d(0x10000000000000000000000000000000000000000), v137(0x1)
    0x13f: v13f(0x4) = CONST 
    0x141: v141 = CALLDATALOAD v13f(0x4)
    0x142: v142 = AND v141, v13e(0xffffffffffffffffffffffffffffffffffffffff)
    0x143: v143(0x44d) = CONST 
    0x146: v146_0 = CALLPRIVATE v143(0x44d), v142, v134(0x7483)

    Begin block 0x7483
    prev=[0x132], succ=[]
    =================================
    0x7484: v7484(0x40) = CONST 
    0x7487: v7487 = MLOAD v7484(0x40)
    0x748a: MSTORE v7487, v146_0
    0x748b: v748b = MLOAD v7484(0x40)
    0x748f: v748f = SUB v7487, v748b
    0x7490: v7490(0x20) = CONST 
    0x7492: v7492 = ADD v7490(0x20), v748f
    0x7494: RETURN v748b, v7492

}

function countOfCharity()() public {
    Begin block 0x147
    prev=[], succ=[0x14f, 0x153]
    =================================
    0x148: v148 = CALLVALUE 
    0x14a: v14a = ISZERO v148
    0x14b: v14b(0x153) = CONST 
    0x14e: JUMPI v14b(0x153), v14a

    Begin block 0x14f
    prev=[0x147], succ=[]
    =================================
    0x14f: v14f(0x0) = CONST 
    0x152: REVERT v14f(0x0), v14f(0x0)

    Begin block 0x153
    prev=[0x147], succ=[0x4ef]
    =================================
    0x155: v155(0x74b4) = CONST 
    0x158: v158(0x4ef) = CONST 
    0x15b: JUMP v158(0x4ef)

    Begin block 0x4ef
    prev=[0x153], succ=[0x74b4]
    =================================
    0x4f0: v4f0(0x5) = CONST 
    0x4f2: v4f2 = SLOAD v4f0(0x5)
    0x4f4: JUMP v155(0x74b4)

    Begin block 0x74b4
    prev=[0x4ef], succ=[]
    =================================
    0x74b5: v74b5(0x40) = CONST 
    0x74b8: v74b8 = MLOAD v74b5(0x40)
    0x74bb: MSTORE v74b8, v4f2
    0x74bc: v74bc = MLOAD v74b5(0x40)
    0x74c0: v74c0 = SUB v74b8, v74bc
    0x74c1: v74c1(0x20) = CONST 
    0x74c3: v74c3 = ADD v74c1(0x20), v74c0
    0x74c5: RETURN v74bc, v74c3

}

function userTime(address)() public {
    Begin block 0x15c
    prev=[], succ=[0x164, 0x168]
    =================================
    0x15d: v15d = CALLVALUE 
    0x15f: v15f = ISZERO v15d
    0x160: v160(0x168) = CONST 
    0x163: JUMPI v160(0x168), v15f

    Begin block 0x164
    prev=[0x15c], succ=[]
    =================================
    0x164: v164(0x0) = CONST 
    0x167: REVERT v164(0x0), v164(0x0)

    Begin block 0x168
    prev=[0x15c], succ=[0x4f5]
    =================================
    0x16a: v16a(0x74e5) = CONST 
    0x16d: v16d(0x1) = CONST 
    0x16f: v16f(0xa0) = CONST 
    0x171: v171(0x2) = CONST 
    0x173: v173(0x10000000000000000000000000000000000000000) = EXP v171(0x2), v16f(0xa0)
    0x174: v174(0xffffffffffffffffffffffffffffffffffffffff) = SUB v173(0x10000000000000000000000000000000000000000), v16d(0x1)
    0x175: v175(0x4) = CONST 
    0x177: v177 = CALLDATALOAD v175(0x4)
    0x178: v178 = AND v177, v174(0xffffffffffffffffffffffffffffffffffffffff)
    0x179: v179(0x4f5) = CONST 
    0x17c: JUMP v179(0x4f5)

    Begin block 0x4f5
    prev=[0x168], succ=[0x74e5]
    =================================
    0x4f6: v4f6(0x1) = CONST 
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: MSTORE v4f8(0x20), v4f6(0x1)
    0x4fb: v4fb(0x0) = CONST 
    0x4ff: MSTORE v4fb(0x0), v178
    0x500: v500(0x40) = CONST 
    0x503: v503 = SHA3 v4fb(0x0), v500(0x40)
    0x504: v504 = SLOAD v503
    0x506: JUMP v16a(0x74e5)

    Begin block 0x74e5
    prev=[0x4f5], succ=[]
    =================================
    0x74e6: v74e6(0x40) = CONST 
    0x74e9: v74e9 = MLOAD v74e6(0x40)
    0x74ec: MSTORE v74e9, v504
    0x74ed: v74ed = MLOAD v74e6(0x40)
    0x74f1: v74f1 = SUB v74e9, v74ed
    0x74f2: v74f2(0x20) = CONST 
    0x74f4: v74f4 = ADD v74f2(0x20), v74f1
    0x74f6: RETURN v74ed, v74f4

}

function percentWithdrawn(address)() public {
    Begin block 0x17d
    prev=[], succ=[0x185, 0x189]
    =================================
    0x17e: v17e = CALLVALUE 
    0x180: v180 = ISZERO v17e
    0x181: v181(0x189) = CONST 
    0x184: JUMPI v181(0x189), v180

    Begin block 0x185
    prev=[0x17d], succ=[]
    =================================
    0x185: v185(0x0) = CONST 
    0x188: REVERT v185(0x0), v185(0x0)

    Begin block 0x189
    prev=[0x17d], succ=[0x507]
    =================================
    0x18b: v18b(0x7516) = CONST 
    0x18e: v18e(0x1) = CONST 
    0x190: v190(0xa0) = CONST 
    0x192: v192(0x2) = CONST 
    0x194: v194(0x10000000000000000000000000000000000000000) = EXP v192(0x2), v190(0xa0)
    0x195: v195(0xffffffffffffffffffffffffffffffffffffffff) = SUB v194(0x10000000000000000000000000000000000000000), v18e(0x1)
    0x196: v196(0x4) = CONST 
    0x198: v198 = CALLDATALOAD v196(0x4)
    0x199: v199 = AND v198, v195(0xffffffffffffffffffffffffffffffffffffffff)
    0x19a: v19a(0x507) = CONST 
    0x19d: JUMP v19a(0x507)

    Begin block 0x507
    prev=[0x189], succ=[0x7516]
    =================================
    0x508: v508(0x2) = CONST 
    0x50a: v50a(0x20) = CONST 
    0x50c: MSTORE v50a(0x20), v508(0x2)
    0x50d: v50d(0x0) = CONST 
    0x511: MSTORE v50d(0x0), v199
    0x512: v512(0x40) = CONST 
    0x515: v515 = SHA3 v50d(0x0), v512(0x40)
    0x516: v516 = SLOAD v515
    0x518: JUMP v18b(0x7516)

    Begin block 0x7516
    prev=[0x507], succ=[]
    =================================
    0x7517: v7517(0x40) = CONST 
    0x751a: v751a = MLOAD v7517(0x40)
    0x751d: MSTORE v751a, v516
    0x751e: v751e = MLOAD v7517(0x40)
    0x7522: v7522 = SUB v751a, v751e
    0x7523: v7523(0x20) = CONST 
    0x7525: v7525 = ADD v7523(0x20), v7522
    0x7527: RETURN v751e, v7525

}

function userDeposit(address)() public {
    Begin block 0x19e
    prev=[], succ=[0x1a6, 0x1aa]
    =================================
    0x19f: v19f = CALLVALUE 
    0x1a1: v1a1 = ISZERO v19f
    0x1a2: v1a2(0x1aa) = CONST 
    0x1a5: JUMPI v1a2(0x1aa), v1a1

    Begin block 0x1a6
    prev=[0x19e], succ=[]
    =================================
    0x1a6: v1a6(0x0) = CONST 
    0x1a9: REVERT v1a6(0x0), v1a6(0x0)

    Begin block 0x1aa
    prev=[0x19e], succ=[0x519]
    =================================
    0x1ac: v1ac(0x7547) = CONST 
    0x1af: v1af(0x1) = CONST 
    0x1b1: v1b1(0xa0) = CONST 
    0x1b3: v1b3(0x2) = CONST 
    0x1b5: v1b5(0x10000000000000000000000000000000000000000) = EXP v1b3(0x2), v1b1(0xa0)
    0x1b6: v1b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b5(0x10000000000000000000000000000000000000000), v1af(0x1)
    0x1b7: v1b7(0x4) = CONST 
    0x1b9: v1b9 = CALLDATALOAD v1b7(0x4)
    0x1ba: v1ba = AND v1b9, v1b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bb: v1bb(0x519) = CONST 
    0x1be: JUMP v1bb(0x519)

    Begin block 0x519
    prev=[0x1aa], succ=[0x7547]
    =================================
    0x51a: v51a(0x0) = CONST 
    0x51c: v51c(0x20) = CONST 
    0x520: MSTORE v51c(0x20), v51a(0x0)
    0x523: MSTORE v51a(0x0), v1ba
    0x524: v524(0x40) = CONST 
    0x527: v527 = SHA3 v51a(0x0), v524(0x40)
    0x528: v528 = SLOAD v527
    0x52a: JUMP v1ac(0x7547)

    Begin block 0x7547
    prev=[0x519], succ=[]
    =================================
    0x7548: v7548(0x40) = CONST 
    0x754b: v754b = MLOAD v7548(0x40)
    0x754e: MSTORE v754b, v528
    0x754f: v754f = MLOAD v7548(0x40)
    0x7553: v7553 = SUB v754b, v754f
    0x7554: v7554(0x20) = CONST 
    0x7556: v7556 = ADD v7554(0x20), v7553
    0x7558: RETURN v754f, v7556

}

function countOfInvestors()() public {
    Begin block 0x1bf
    prev=[], succ=[0x1c7, 0x1cb]
    =================================
    0x1c0: v1c0 = CALLVALUE 
    0x1c2: v1c2 = ISZERO v1c0
    0x1c3: v1c3(0x1cb) = CONST 
    0x1c6: JUMPI v1c3(0x1cb), v1c2

    Begin block 0x1c7
    prev=[0x1bf], succ=[]
    =================================
    0x1c7: v1c7(0x0) = CONST 
    0x1ca: REVERT v1c7(0x0), v1c7(0x0)

    Begin block 0x1cb
    prev=[0x1bf], succ=[0x52b]
    =================================
    0x1cd: v1cd(0x7578) = CONST 
    0x1d0: v1d0(0x52b) = CONST 
    0x1d3: JUMP v1d0(0x52b)

    Begin block 0x52b
    prev=[0x1cb], succ=[0x7578]
    =================================
    0x52c: v52c(0x4) = CONST 
    0x52e: v52e = SLOAD v52c(0x4)
    0x530: JUMP v1cd(0x7578)

    Begin block 0x7578
    prev=[0x52b], succ=[]
    =================================
    0x7579: v7579(0x40) = CONST 
    0x757c: v757c = MLOAD v7579(0x40)
    0x757f: MSTORE v757c, v52e
    0x7580: v7580 = MLOAD v7579(0x40)
    0x7584: v7584 = SUB v757c, v7580
    0x7585: v7585(0x20) = CONST 
    0x7587: v7587 = ADD v7585(0x20), v7584
    0x7589: RETURN v7580, v7587

}

function 0x1d4(v1d4arg0) private {
    Begin block 0x1d4
    prev=[], succ=[0x1eb, 0x251]
    =================================
    0x1d5: v1d5 = CALLER 
    0x1d6: v1d6(0x0) = CONST 
    0x1da: MSTORE v1d6(0x0), v1d5
    0x1db: v1db(0x20) = CONST 
    0x1df: MSTORE v1db(0x20), v1d6(0x0)
    0x1e0: v1e0(0x40) = CONST 
    0x1e3: v1e3 = SHA3 v1d6(0x0), v1e0(0x40)
    0x1e4: v1e4 = SLOAD v1e3
    0x1e6: v1e6 = LT v1d6(0x0), v1e4
    0x1e7: v1e7(0x251) = CONST 
    0x1ea: JUMPI v1e7(0x251), v1e6

    Begin block 0x1eb
    prev=[0x1d4], succ=[]
    =================================
    0x1eb: v1eb(0x40) = CONST 
    0x1ee: v1ee = MLOAD v1eb(0x40)
    0x1ef: v1ef(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x211: MSTORE v1ee, v1ef(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x212: v212(0x20) = CONST 
    0x214: v214(0x4) = CONST 
    0x217: v217 = ADD v1ee, v214(0x4)
    0x218: MSTORE v217, v212(0x20)
    0x219: v219(0x11) = CONST 
    0x21b: v21b(0x24) = CONST 
    0x21e: v21e = ADD v1ee, v21b(0x24)
    0x21f: MSTORE v21e, v219(0x11)
    0x220: v220(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x241: v241(0x44) = CONST 
    0x244: v244 = ADD v1ee, v241(0x44)
    0x245: MSTORE v244, v220(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000)
    0x247: v247 = MLOAD v1eb(0x40)
    0x24b: v24b = SUB v1ee, v247
    0x24c: v24c(0x64) = CONST 
    0x24e: v24e = ADD v24c(0x64), v24b
    0x250: REVERT v247, v24e

    Begin block 0x251
    prev=[0x1d4], succ=[0x27b]
    =================================
    0x252: v252 = CALLER 
    0x253: v253(0x0) = CONST 
    0x257: MSTORE v253(0x0), v252
    0x258: v258(0x2) = CONST 
    0x25a: v25a(0x20) = CONST 
    0x25e: MSTORE v25a(0x20), v258(0x2)
    0x25f: v25f(0x40) = CONST 
    0x263: v263 = SHA3 v253(0x0), v25f(0x40)
    0x264: v264 = SLOAD v263
    0x268: MSTORE v25a(0x20), v253(0x0)
    0x26b: v26b = SHA3 v253(0x0), v25f(0x40)
    0x26c: v26c = SLOAD v26b
    0x26d: v26d(0x27b) = CONST 
    0x271: v271(0xffffffff) = CONST 
    0x276: v276(0x531) = CONST 
    0x279: v279(0x531) = AND v276(0x531), v271(0xffffffff)
    0x27a: v27a_0 = CALLPRIVATE v279(0x531), v264, v26c, v26d(0x27b)

    Begin block 0x27b
    prev=[0x251], succ=[0x287]
    =================================
    0x27e: v27e(0x287) = CONST 
    0x281: v281 = CALLER 
    0x283: v283(0x543) = CONST 
    0x286: CALLPRIVATE v283(0x543), v27a_0, v281, v27e(0x287)

    Begin block 0x287
    prev=[0x27b], succ=[0x75a9]
    =================================
    0x288: v288(0x75a9) = CONST 
    0x28b: v28b = CALLER 
    0x28c: v28c(0x6c2) = CONST 
    0x28f: CALLPRIVATE v28c(0x6c2), v28b, v288(0x75a9)

    Begin block 0x75a9
    prev=[0x287], succ=[]
    =================================
    0x75ab: RETURNPRIVATE v1d4arg0

}

function 0x293(v293arg0) private {
    Begin block 0x293
    prev=[], succ=[0x29d, 0x32c]
    =================================
    0x294: v294(0x0) = CONST 
    0x296: v296 = CALLVALUE 
    0x297: v297 = GT v296, v294(0x0)
    0x298: v298 = ISZERO v297
    0x299: v299(0x32c) = CONST 
    0x29c: JUMPI v299(0x32c), v298

    Begin block 0x29d
    prev=[0x293], succ=[0x2b3, 0x2bc]
    =================================
    0x29d: v29d = CALLER 
    0x29e: v29e(0x0) = CONST 
    0x2a2: MSTORE v29e(0x0), v29d
    0x2a3: v2a3(0x20) = CONST 
    0x2a7: MSTORE v2a3(0x20), v29e(0x0)
    0x2a8: v2a8(0x40) = CONST 
    0x2ab: v2ab = SHA3 v29e(0x0), v2a8(0x40)
    0x2ac: v2ac = SLOAD v2ab
    0x2ad: v2ad = ISZERO v2ac
    0x2ae: v2ae = ISZERO v2ad
    0x2af: v2af(0x2bc) = CONST 
    0x2b2: JUMPI v2af(0x2bc), v2ae

    Begin block 0x2b3
    prev=[0x29d], succ=[0x2bc]
    =================================
    0x2b3: v2b3(0x4) = CONST 
    0x2b6: v2b6 = SLOAD v2b3(0x4)
    0x2b7: v2b7(0x1) = CONST 
    0x2b9: v2b9 = ADD v2b7(0x1), v2b6
    0x2bb: SSTORE v2b3(0x4), v2b9
    0x11c8: v11c8(0x2bc) = CONST 
    0x11e8: JUMP v11c8(0x2bc)

    Begin block 0x2bc
    prev=[0x29d, 0x2b3], succ=[0x2d4, 0x2fa]
    =================================
    0x2bd: v2bd = CALLER 
    0x2be: v2be(0x0) = CONST 
    0x2c2: MSTORE v2be(0x0), v2bd
    0x2c3: v2c3(0x20) = CONST 
    0x2c7: MSTORE v2c3(0x20), v2be(0x0)
    0x2c8: v2c8(0x40) = CONST 
    0x2cb: v2cb = SHA3 v2be(0x0), v2c8(0x40)
    0x2cc: v2cc = SLOAD v2cb
    0x2cd: v2cd = GT v2cc, v2be(0x0)
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2fa) = CONST 
    0x2d3: JUMPI v2d0(0x2fa), v2cf

    Begin block 0x2d4
    prev=[0x2bc], succ=[0x2f6]
    =================================
    0x2d5: v2d5 = CALLER 
    0x2d6: v2d6(0x0) = CONST 
    0x2da: MSTORE v2d6(0x0), v2d5
    0x2db: v2db(0x1) = CONST 
    0x2dd: v2dd(0x20) = CONST 
    0x2df: MSTORE v2dd(0x20), v2db(0x1)
    0x2e0: v2e0(0x40) = CONST 
    0x2e3: v2e3 = SHA3 v2d6(0x0), v2e0(0x40)
    0x2e4: v2e4 = SLOAD v2e3
    0x2e5: v2e5(0x2f6) = CONST 
    0x2e9: v2e9(0xe10) = CONST 
    0x2ec: v2ec(0xffffffff) = CONST 
    0x2f1: v2f1(0x6fb) = CONST 
    0x2f4: v2f4(0x6fb) = AND v2f1(0x6fb), v2ec(0xffffffff)
    0x2f5: v2f5_0 = CALLPRIVATE v2f4(0x6fb), v2e9(0xe10), v2e4, v2e5(0x2f6)

    Begin block 0x2f6
    prev=[0x2d4], succ=[0x2fa]
    =================================
    0x2f7: v2f7 = TIMESTAMP 
    0x2f8: v2f8 = LT v2f7, v2f5_0
    0x2f9: v2f9 = ISZERO v2f8
    0x1bc8: v1bc8(0x2fa) = CONST 
    0x1be8: JUMP v1bc8(0x2fa)

    Begin block 0x2fa
    prev=[0x2bc, 0x2f6], succ=[0x300, 0x75cb]
    =================================
    0x2fa_0x0: v2fa_0 = PHI v2cd, v2f9
    0x2fb: v2fb = ISZERO v2fa_0
    0x2fc: v2fc(0x75cb) = CONST 
    0x2ff: JUMPI v2fc(0x75cb), v2fb

    Begin block 0x300
    prev=[0x2fa], succ=[0x760f]
    =================================
    0x300: v300(0x760f) = CONST 
    0x303: v303(0x711) = CONST 
    0x306: CALLPRIVATE v303(0x711), v300(0x760f)

    Begin block 0x760f
    prev=[0x300], succ=[0x7981]
    =================================
    0x7610: v7610 = CALLER 
    0x7611: v7611(0x0) = CONST 
    0x7615: MSTORE v7611(0x0), v7610
    0x7616: v7616(0x20) = CONST 
    0x761a: MSTORE v7616(0x20), v7611(0x0)
    0x761b: v761b(0x40) = CONST 
    0x761f: v761f = SHA3 v7611(0x0), v761b(0x40)
    0x7621: v7621 = SLOAD v761f
    0x7622: v7622 = CALLVALUE 
    0x7623: v7623 = ADD v7622, v7621
    0x7625: SSTORE v761f, v7623
    0x7626: v7626(0x1) = CONST 
    0x762a: MSTORE v7616(0x20), v7626(0x1)
    0x762c: v762c = SHA3 v7611(0x0), v761b(0x40)
    0x762d: v762d = TIMESTAMP 
    0x762f: SSTORE v762c, v762d
    0x7630: v7630(0x7981) = CONST 
    0x7633: JUMP v7630(0x7981)

    Begin block 0x7981
    prev=[0x760f], succ=[]
    =================================
    0x7982: RETURNPRIVATE v293arg0

    Begin block 0x75cb
    prev=[0x2fa], succ=[0x7960]
    =================================
    0x75cc: v75cc = CALLER 
    0x75cd: v75cd(0x0) = CONST 
    0x75d1: MSTORE v75cd(0x0), v75cc
    0x75d2: v75d2(0x20) = CONST 
    0x75d6: MSTORE v75d2(0x20), v75cd(0x0)
    0x75d7: v75d7(0x40) = CONST 
    0x75db: v75db = SHA3 v75cd(0x0), v75d7(0x40)
    0x75dd: v75dd = SLOAD v75db
    0x75de: v75de = CALLVALUE 
    0x75df: v75df = ADD v75de, v75dd
    0x75e1: SSTORE v75db, v75df
    0x75e2: v75e2(0x1) = CONST 
    0x75e6: MSTORE v75d2(0x20), v75e2(0x1)
    0x75e8: v75e8 = SHA3 v75cd(0x0), v75d7(0x40)
    0x75e9: v75e9 = TIMESTAMP 
    0x75eb: SSTORE v75e8, v75e9
    0x75ec: v75ec(0x7960) = CONST 
    0x75ef: JUMP v75ec(0x7960)

    Begin block 0x7960
    prev=[0x75cb], succ=[]
    =================================
    0x7961: RETURNPRIVATE v293arg0

    Begin block 0x32c
    prev=[0x293], succ=[0x7674]
    =================================
    0x32d: v32d(0x7674) = CONST 
    0x330: v330(0x711) = CONST 
    0x333: CALLPRIVATE v330(0x711), v32d(0x7674)

    Begin block 0x7674
    prev=[0x32c], succ=[]
    =================================
    0x7675: RETURNPRIVATE v293arg0

}

function 0x348(v348arg0, v348arg1) private {
    Begin block 0x348
    prev=[], succ=[0x36f, 0x378]
    =================================
    0x349: v349(0x1) = CONST 
    0x34b: v34b(0xa0) = CONST 
    0x34d: v34d(0x2) = CONST 
    0x34f: v34f(0x10000000000000000000000000000000000000000) = EXP v34d(0x2), v34b(0xa0)
    0x350: v350(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34f(0x10000000000000000000000000000000000000000), v349(0x1)
    0x352: v352 = AND v348arg0, v350(0xffffffffffffffffffffffffffffffffffffffff)
    0x353: v353(0x0) = CONST 
    0x357: MSTORE v353(0x0), v352
    0x358: v358(0x1) = CONST 
    0x35a: v35a(0x20) = CONST 
    0x35c: MSTORE v35a(0x20), v358(0x1)
    0x35d: v35d(0x40) = CONST 
    0x360: v360 = SHA3 v353(0x0), v35d(0x40)
    0x361: v361 = SLOAD v360
    0x362: v362 = TIMESTAMP 
    0x363: v363 = SUB v362, v361
    0x364: v364(0x15180) = CONST 
    0x369: v369 = LT v363, v364(0x15180)
    0x36a: v36a = ISZERO v369
    0x36b: v36b(0x378) = CONST 
    0x36e: JUMPI v36b(0x378), v36a

    Begin block 0x36f
    prev=[0x348], succ=[0x7695]
    =================================
    0x36f: v36f(0x2710) = CONST 
    0x374: v374(0x7695) = CONST 
    0x377: JUMP v374(0x7695)

    Begin block 0x7695
    prev=[0x36f], succ=[]
    =================================
    0x769a: RETURNPRIVATE v348arg1, v36f(0x2710)

    Begin block 0x378
    prev=[0x348], succ=[0x384, 0x38d]
    =================================
    0x379: v379(0x3f480) = CONST 
    0x37e: v37e = LT v363, v379(0x3f480)
    0x37f: v37f = ISZERO v37e
    0x380: v380(0x38d) = CONST 
    0x383: JUMPI v380(0x38d), v37f

    Begin block 0x384
    prev=[0x378], succ=[0x76ba]
    =================================
    0x384: v384(0x2328) = CONST 
    0x389: v389(0x76ba) = CONST 
    0x38c: JUMP v389(0x76ba)

    Begin block 0x76ba
    prev=[0x384], succ=[]
    =================================
    0x76bf: RETURNPRIVATE v348arg1, v384(0x2328)

    Begin block 0x38d
    prev=[0x378], succ=[0x399, 0x3a2]
    =================================
    0x38e: v38e(0x93a80) = CONST 
    0x393: v393 = LT v363, v38e(0x93a80)
    0x394: v394 = ISZERO v393
    0x395: v395(0x3a2) = CONST 
    0x398: JUMPI v395(0x3a2), v394

    Begin block 0x399
    prev=[0x38d], succ=[0x76df]
    =================================
    0x399: v399(0x1f40) = CONST 
    0x39e: v39e(0x76df) = CONST 
    0x3a1: JUMP v39e(0x76df)

    Begin block 0x76df
    prev=[0x399], succ=[]
    =================================
    0x76e4: RETURNPRIVATE v348arg1, v399(0x1f40)

    Begin block 0x3a2
    prev=[0x38d], succ=[0x3ae, 0x3b7]
    =================================
    0x3a3: v3a3(0x127500) = CONST 
    0x3a8: v3a8 = LT v363, v3a3(0x127500)
    0x3a9: v3a9 = ISZERO v3a8
    0x3aa: v3aa(0x3b7) = CONST 
    0x3ad: JUMPI v3aa(0x3b7), v3a9

    Begin block 0x3ae
    prev=[0x3a2], succ=[0x7704]
    =================================
    0x3ae: v3ae(0x1b58) = CONST 
    0x3b3: v3b3(0x7704) = CONST 
    0x3b6: JUMP v3b3(0x7704)

    Begin block 0x7704
    prev=[0x3ae], succ=[]
    =================================
    0x7709: RETURNPRIVATE v348arg1, v3ae(0x1b58)

    Begin block 0x3b7
    prev=[0x3a2], succ=[0x3c3, 0x3cc]
    =================================
    0x3b8: v3b8(0x1baf80) = CONST 
    0x3bd: v3bd = LT v363, v3b8(0x1baf80)
    0x3be: v3be = ISZERO v3bd
    0x3bf: v3bf(0x3cc) = CONST 
    0x3c2: JUMPI v3bf(0x3cc), v3be

    Begin block 0x3c3
    prev=[0x3b7], succ=[0x7729]
    =================================
    0x3c3: v3c3(0x1770) = CONST 
    0x3c8: v3c8(0x7729) = CONST 
    0x3cb: JUMP v3c8(0x7729)

    Begin block 0x7729
    prev=[0x3c3], succ=[]
    =================================
    0x772e: RETURNPRIVATE v348arg1, v3c3(0x1770)

    Begin block 0x3cc
    prev=[0x3b7], succ=[0x3d8, 0x3e1]
    =================================
    0x3cd: v3cd(0x24ea00) = CONST 
    0x3d2: v3d2 = LT v363, v3cd(0x24ea00)
    0x3d3: v3d3 = ISZERO v3d2
    0x3d4: v3d4(0x3e1) = CONST 
    0x3d7: JUMPI v3d4(0x3e1), v3d3

    Begin block 0x3d8
    prev=[0x3cc], succ=[0x774e]
    =================================
    0x3d8: v3d8(0x1388) = CONST 
    0x3dd: v3dd(0x774e) = CONST 
    0x3e0: JUMP v3dd(0x774e)

    Begin block 0x774e
    prev=[0x3d8], succ=[]
    =================================
    0x7753: RETURNPRIVATE v348arg1, v3d8(0x1388)

    Begin block 0x3e1
    prev=[0x3cc], succ=[0x7918]
    =================================
    0x3e2: v3e2(0xfa0) = CONST 
    0x25c8: v25c8(0x7918) = CONST 
    0x25e8: JUMP v25c8(0x7918)

    Begin block 0x7918
    prev=[0x3e1], succ=[]
    =================================
    0x791d: RETURNPRIVATE v348arg1, v3e2(0xfa0)

}

function 0x3ed(v3edarg0) private {
    Begin block 0x3ed
    prev=[], succ=[0x403, 0x40c]
    =================================
    0x3ee: v3ee(0x0) = CONST 
    0x3f0: v3f0 = ADDRESS 
    0x3f1: v3f1 = BALANCE v3f0
    0x3f2: v3f2(0x3635c9adc5dea00000) = CONST 
    0x3fd: v3fd = LT v3f1, v3f2(0x3635c9adc5dea00000)
    0x3fe: v3fe = ISZERO v3fd
    0x3ff: v3ff(0x40c) = CONST 
    0x402: JUMPI v3ff(0x40c), v3fe

    Begin block 0x403
    prev=[0x3ed], succ=[0x7773]
    =================================
    0x403: v403(0x10e) = CONST 
    0x408: v408(0x7773) = CONST 
    0x40b: JUMP v408(0x7773)

    Begin block 0x7773
    prev=[0x403], succ=[]
    =================================
    0x7776: RETURNPRIVATE v3edarg0, v403(0x10e)

    Begin block 0x40c
    prev=[0x3ed], succ=[0x41e, 0x427]
    =================================
    0x40d: v40d(0x878678326eac900000) = CONST 
    0x418: v418 = LT v3f1, v40d(0x878678326eac900000)
    0x419: v419 = ISZERO v418
    0x41a: v41a(0x427) = CONST 
    0x41d: JUMPI v41a(0x427), v419

    Begin block 0x41e
    prev=[0x40c], succ=[0x7796]
    =================================
    0x41e: v41e(0x140) = CONST 
    0x423: v423(0x7796) = CONST 
    0x426: JUMP v423(0x7796)

    Begin block 0x7796
    prev=[0x41e], succ=[]
    =================================
    0x7799: RETURNPRIVATE v3edarg0, v41e(0x140)

    Begin block 0x427
    prev=[0x40c], succ=[0x43a, 0x443]
    =================================
    0x428: v428(0x10f0cf064dd59200000) = CONST 
    0x434: v434 = LT v3f1, v428(0x10f0cf064dd59200000)
    0x435: v435 = ISZERO v434
    0x436: v436(0x443) = CONST 
    0x439: JUMPI v436(0x443), v435

    Begin block 0x43a
    prev=[0x427], succ=[0x77b9]
    =================================
    0x43a: v43a(0x17c) = CONST 
    0x43f: v43f(0x77b9) = CONST 
    0x442: JUMP v43f(0x77b9)

    Begin block 0x77b9
    prev=[0x43a], succ=[]
    =================================
    0x77bc: RETURNPRIVATE v3edarg0, v43a(0x17c)

    Begin block 0x443
    prev=[0x427], succ=[0x793d]
    =================================
    0x444: v444(0x190) = CONST 
    0x2fc8: v2fc8(0x793d) = CONST 
    0x2fe8: JUMP v2fc8(0x793d)

    Begin block 0x793d
    prev=[0x443], succ=[]
    =================================
    0x7940: RETURNPRIVATE v3edarg0, v444(0x190)

}

function 0x44d(v44darg0, v44darg1) private {
    Begin block 0x44d
    prev=[], succ=[0x45d]
    =================================
    0x44e: v44e(0x0) = CONST 
    0x451: v451(0x0) = CONST 
    0x454: v454(0x0) = CONST 
    0x456: v456(0x45d) = CONST 
    0x459: v459(0x3ed) = CONST 
    0x45c: v45c_0 = CALLPRIVATE v459(0x3ed), v456(0x45d)

    Begin block 0x45d
    prev=[0x44d], succ=[0x77dc]
    =================================
    0x45e: v45e(0x1) = CONST 
    0x460: v460(0xa0) = CONST 
    0x462: v462(0x2) = CONST 
    0x464: v464(0x10000000000000000000000000000000000000000) = EXP v462(0x2), v460(0xa0)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v464(0x10000000000000000000000000000000000000000), v45e(0x1)
    0x467: v467 = AND v44darg0, v465(0xffffffffffffffffffffffffffffffffffffffff)
    0x468: v468(0x0) = CONST 
    0x46c: MSTORE v468(0x0), v467
    0x46d: v46d(0x20) = CONST 
    0x471: MSTORE v46d(0x20), v468(0x0)
    0x472: v472(0x40) = CONST 
    0x475: v475 = SHA3 v468(0x0), v472(0x40)
    0x476: v476 = SLOAD v475
    0x47a: v47a(0x49e) = CONST 
    0x47e: v47e(0x186a0) = CONST 
    0x483: v483(0x77dc) = CONST 
    0x488: v488(0xffffffff) = CONST 
    0x48d: v48d(0x872) = CONST 
    0x490: v490(0x872) = AND v48d(0x872), v488(0xffffffff)
    0x491: v491_0 = CALLPRIVATE v490(0x872), v45c_0, v476, v483(0x77dc)

    Begin block 0x77dc
    prev=[0x45d], succ=[0x49e]
    =================================
    0x77de: v77de(0xffffffff) = CONST 
    0x77e3: v77e3(0x896) = CONST 
    0x77e6: v77e6(0x896) = AND v77e3(0x896), v77de(0xffffffff)
    0x77e7: v77e7_0 = CALLPRIVATE v77e6(0x896), v47e(0x186a0), v491_0, v47a(0x49e)

    Begin block 0x49e
    prev=[0x77dc], succ=[0x7807]
    =================================
    0x49f: v49f(0x1) = CONST 
    0x4a1: v4a1(0xa0) = CONST 
    0x4a3: v4a3(0x2) = CONST 
    0x4a5: v4a5(0x10000000000000000000000000000000000000000) = EXP v4a3(0x2), v4a1(0xa0)
    0x4a6: v4a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a5(0x10000000000000000000000000000000000000000), v49f(0x1)
    0x4a8: v4a8 = AND v44darg0, v4a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a9: v4a9(0x0) = CONST 
    0x4ad: MSTORE v4a9(0x0), v4a8
    0x4ae: v4ae(0x1) = CONST 
    0x4b0: v4b0(0x20) = CONST 
    0x4b2: MSTORE v4b0(0x20), v4ae(0x1)
    0x4b3: v4b3(0x40) = CONST 
    0x4b6: v4b6 = SHA3 v4a9(0x0), v4b3(0x40)
    0x4b7: v4b7 = SLOAD v4b6
    0x4bb: v4bb(0x4d3) = CONST 
    0x4bf: v4bf(0xe10) = CONST 
    0x4c3: v4c3(0x7807) = CONST 
    0x4c7: v4c7 = TIMESTAMP 
    0x4c9: v4c9(0xffffffff) = CONST 
    0x4ce: v4ce(0x531) = CONST 
    0x4d1: v4d1(0x531) = AND v4ce(0x531), v4c9(0xffffffff)
    0x4d2: v4d2_0 = CALLPRIVATE v4d1(0x531), v4b7, v4c7, v4c3(0x7807)

    Begin block 0x7807
    prev=[0x49e], succ=[0x4d3]
    =================================
    0x7809: v7809(0xffffffff) = CONST 
    0x780e: v780e(0x896) = CONST 
    0x7811: v7811(0x896) = AND v780e(0x896), v7809(0xffffffff)
    0x7812: v7812_0 = CALLPRIVATE v7811(0x896), v4bf(0xe10), v4d2_0, v4bb(0x4d3)

    Begin block 0x4d3
    prev=[0x7807], succ=[0x4e5]
    =================================
    0x4d6: v4d6(0x4e5) = CONST 
    0x4db: v4db(0xffffffff) = CONST 
    0x4e0: v4e0(0x872) = CONST 
    0x4e3: v4e3(0x872) = AND v4e0(0x872), v4db(0xffffffff)
    0x4e4: v4e4_0 = CALLPRIVATE v4e3(0x872), v7812_0, v77e7_0, v4d6(0x4e5)

    Begin block 0x4e5
    prev=[0x4d3], succ=[]
    =================================
    0x4ee: RETURNPRIVATE v44darg1, v4e4_0

}

function 0x531(v531arg0, v531arg1, v531arg2) private {
    Begin block 0x531
    prev=[], succ=[0x53c, 0x53d]
    =================================
    0x532: v532(0x0) = CONST 
    0x536: v536 = GT v531arg0, v531arg1
    0x537: v537 = ISZERO v536
    0x538: v538(0x53d) = CONST 
    0x53b: JUMPI v538(0x53d), v537

    Begin block 0x53c
    prev=[0x531], succ=[]
    =================================
    0x53c: THROW 

    Begin block 0x53d
    prev=[0x531], succ=[]
    =================================
    0x540: v540 = SUB v531arg1, v531arg0
    0x542: RETURNPRIVATE v531arg2, v540

}

function 0x543(v543arg0, v543arg1, v543arg2) private {
    Begin block 0x543
    prev=[], succ=[0x56d]
    =================================
    0x544: v544(0x1) = CONST 
    0x546: v546(0xa0) = CONST 
    0x548: v548(0x2) = CONST 
    0x54a: v54a(0x10000000000000000000000000000000000000000) = EXP v548(0x2), v546(0xa0)
    0x54b: v54b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v54a(0x10000000000000000000000000000000000000000), v544(0x1)
    0x54d: v54d = AND v543arg1, v54b(0xffffffffffffffffffffffffffffffffffffffff)
    0x54e: v54e(0x0) = CONST 
    0x552: MSTORE v54e(0x0), v54d
    0x553: v553(0x2) = CONST 
    0x555: v555(0x20) = CONST 
    0x557: MSTORE v555(0x20), v553(0x2)
    0x558: v558(0x40) = CONST 
    0x55b: v55b = SHA3 v54e(0x0), v558(0x40)
    0x55d: v55d = SLOAD v55b
    0x55f: v55f = ADD v543arg0, v55d
    0x561: SSTORE v55b, v55f
    0x565: v565(0x56d) = CONST 
    0x569: v569(0x348) = CONST 
    0x56c: v56c_0 = CALLPRIVATE v569(0x348), v543arg1, v565(0x56d)

    Begin block 0x56d
    prev=[0x543], succ=[0x7832]
    =================================
    0x570: v570(0x58c) = CONST 
    0x573: v573(0x186a0) = CONST 
    0x577: v577(0x7832) = CONST 
    0x57b: v57b(0x182b8) = CONST 
    0x581: v581 = SUB v57b(0x182b8), v56c_0
    0x582: v582(0xffffffff) = CONST 
    0x587: v587(0x872) = CONST 
    0x58a: v58a(0x872) = AND v587(0x872), v582(0xffffffff)
    0x58b: v58b_0 = CALLPRIVATE v58a(0x872), v581, v543arg0, v577(0x7832)

    Begin block 0x7832
    prev=[0x56d], succ=[0x58c]
    =================================
    0x7834: v7834(0xffffffff) = CONST 
    0x7839: v7839(0x896) = CONST 
    0x783c: v783c(0x896) = AND v7839(0x896), v7834(0xffffffff)
    0x783d: v783d_0 = CALLPRIVATE v783c(0x896), v573(0x186a0), v58b_0, v570(0x58c)

    Begin block 0x58c
    prev=[0x7832], succ=[0x785d]
    =================================
    0x58d: v58d(0x1) = CONST 
    0x58f: v58f(0xa0) = CONST 
    0x591: v591(0x2) = CONST 
    0x593: v593(0x10000000000000000000000000000000000000000) = EXP v591(0x2), v58f(0xa0)
    0x594: v594(0xffffffffffffffffffffffffffffffffffffffff) = SUB v593(0x10000000000000000000000000000000000000000), v58d(0x1)
    0x596: v596 = AND v543arg1, v594(0xffffffffffffffffffffffffffffffffffffffff)
    0x597: v597(0x0) = CONST 
    0x59b: MSTORE v597(0x0), v596
    0x59c: v59c(0x3) = CONST 
    0x59e: v59e(0x20) = CONST 
    0x5a2: MSTORE v59e(0x20), v59c(0x3)
    0x5a3: v5a3(0x40) = CONST 
    0x5a7: v5a7 = SHA3 v597(0x0), v5a3(0x40)
    0x5a9: v5a9 = SLOAD v5a7
    0x5ab: v5ab = ADD v783d_0, v5a9
    0x5ad: SSTORE v5a7, v5ab
    0x5ae: v5ae(0x1) = CONST 
    0x5b2: MSTORE v59e(0x20), v5ae(0x1)
    0x5b4: v5b4 = SHA3 v597(0x0), v5a3(0x40)
    0x5b5: v5b5 = TIMESTAMP 
    0x5b7: SSTORE v5b4, v5b5
    0x5ba: v5ba(0x5d2) = CONST 
    0x5bd: v5bd(0x186a0) = CONST 
    0x5c1: v5c1(0x785d) = CONST 
    0x5c5: v5c5(0x3e8) = CONST 
    0x5c8: v5c8(0xffffffff) = CONST 
    0x5cd: v5cd(0x872) = CONST 
    0x5d0: v5d0(0x872) = AND v5cd(0x872), v5c8(0xffffffff)
    0x5d1: v5d1_0 = CALLPRIVATE v5d0(0x872), v5c5(0x3e8), v543arg0, v5c1(0x785d)

    Begin block 0x785d
    prev=[0x58c], succ=[0x5d2]
    =================================
    0x785f: v785f(0xffffffff) = CONST 
    0x7864: v7864(0x896) = CONST 
    0x7867: v7867(0x896) = AND v7864(0x896), v785f(0xffffffff)
    0x7868: v7868_0 = CALLPRIVATE v7867(0x896), v5bd(0x186a0), v5d1_0, v5ba(0x5d2)

    Begin block 0x5d2
    prev=[0x785d], succ=[0x5f0]
    =================================
    0x5d3: v5d3(0x5) = CONST 
    0x5d6: v5d6 = SLOAD v5d3(0x5)
    0x5d8: v5d8 = ADD v7868_0, v5d6
    0x5da: SSTORE v5d3(0x5), v5d8
    0x5dd: v5dd(0x5fc) = CONST 
    0x5e1: v5e1(0x5f0) = CONST 
    0x5e6: v5e6(0xffffffff) = CONST 
    0x5eb: v5eb(0x531) = CONST 
    0x5ee: v5ee(0x531) = AND v5eb(0x531), v5e6(0xffffffff)
    0x5ef: v5ef_0 = CALLPRIVATE v5ee(0x531), v783d_0, v543arg0, v5e1(0x5f0)

    Begin block 0x5f0
    prev=[0x5d2], succ=[0x5fc]
    =================================
    0x5f2: v5f2(0xffffffff) = CONST 
    0x5f7: v5f7(0x531) = CONST 
    0x5fa: v5fa(0x531) = AND v5f7(0x531), v5f2(0xffffffff)
    0x5fb: v5fb_0 = CALLPRIVATE v5fa(0x531), v7868_0, v5ef_0, v5dd(0x5fc)

    Begin block 0x5fc
    prev=[0x5f0], succ=[0x637, 0x640]
    =================================
    0x5fd: v5fd(0x40) = CONST 
    0x5ff: v5ff = MLOAD v5fd(0x40)
    0x603: v603(0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e) = CONST 
    0x61a: v61a = ISZERO v5fb_0
    0x61b: v61b(0x8fc) = CONST 
    0x61e: v61e = MUL v61b(0x8fc), v61a
    0x622: v622(0x0) = CONST 
    0x62a: v62a = CALL v61e, v603(0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e), v5fb_0, v5ff, v622(0x0), v5ff, v622(0x0)
    0x630: v630 = ISZERO v62a
    0x632: v632 = ISZERO v630
    0x633: v633(0x640) = CONST 
    0x636: JUMPI v633(0x640), v632

    Begin block 0x637
    prev=[0x5fc], succ=[]
    =================================
    0x637: v637 = RETURNDATASIZE 
    0x638: v638(0x0) = CONST 
    0x63b: RETURNDATACOPY v638(0x0), v638(0x0), v637
    0x63c: v63c = RETURNDATASIZE 
    0x63d: v63d(0x0) = CONST 
    0x63f: REVERT v63d(0x0), v63c

    Begin block 0x640
    prev=[0x5fc], succ=[0x679, 0x682]
    =================================
    0x642: v642(0x40) = CONST 
    0x644: v644 = MLOAD v642(0x40)
    0x645: v645(0xc43cf609440b53e25cdffb4422efded78475c76b) = CONST 
    0x65c: v65c = ISZERO v7868_0
    0x65d: v65d(0x8fc) = CONST 
    0x660: v660 = MUL v65d(0x8fc), v65c
    0x664: v664(0x0) = CONST 
    0x66c: v66c = CALL v660, v645(0xc43cf609440b53e25cdffb4422efded78475c76b), v7868_0, v644, v664(0x0), v644, v664(0x0)
    0x672: v672 = ISZERO v66c
    0x674: v674 = ISZERO v672
    0x675: v675(0x682) = CONST 
    0x678: JUMPI v675(0x682), v674

    Begin block 0x679
    prev=[0x640], succ=[]
    =================================
    0x679: v679 = RETURNDATASIZE 
    0x67a: v67a(0x0) = CONST 
    0x67d: RETURNDATACOPY v67a(0x0), v67a(0x0), v679
    0x67e: v67e = RETURNDATASIZE 
    0x67f: v67f(0x0) = CONST 
    0x681: REVERT v67f(0x0), v67e

    Begin block 0x682
    prev=[0x640], succ=[0x6b0, 0x6b9]
    =================================
    0x684: v684(0x40) = CONST 
    0x686: v686 = MLOAD v684(0x40)
    0x687: v687(0x1) = CONST 
    0x689: v689(0xa0) = CONST 
    0x68b: v68b(0x2) = CONST 
    0x68d: v68d(0x10000000000000000000000000000000000000000) = EXP v68b(0x2), v689(0xa0)
    0x68e: v68e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68d(0x10000000000000000000000000000000000000000), v687(0x1)
    0x690: v690 = AND v543arg1, v68e(0xffffffffffffffffffffffffffffffffffffffff)
    0x693: v693 = ISZERO v783d_0
    0x694: v694(0x8fc) = CONST 
    0x697: v697 = MUL v694(0x8fc), v693
    0x69b: v69b(0x0) = CONST 
    0x6a3: v6a3 = CALL v697, v690, v783d_0, v686, v69b(0x0), v686, v69b(0x0)
    0x6a9: v6a9 = ISZERO v6a3
    0x6ab: v6ab = ISZERO v6a9
    0x6ac: v6ac(0x6b9) = CONST 
    0x6af: JUMPI v6ac(0x6b9), v6ab

    Begin block 0x6b0
    prev=[0x682], succ=[]
    =================================
    0x6b0: v6b0 = RETURNDATASIZE 
    0x6b1: v6b1(0x0) = CONST 
    0x6b4: RETURNDATACOPY v6b1(0x0), v6b1(0x0), v6b0
    0x6b5: v6b5 = RETURNDATASIZE 
    0x6b6: v6b6(0x0) = CONST 
    0x6b8: REVERT v6b6(0x0), v6b5

    Begin block 0x6b9
    prev=[0x682], succ=[]
    =================================
    0x6c1: RETURNPRIVATE v543arg2

}

function 0x6c2(v6c2arg0, v6c2arg1) private {
    Begin block 0x6c2
    prev=[], succ=[]
    =================================
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5(0xa0) = CONST 
    0x6c7: v6c7(0x2) = CONST 
    0x6c9: v6c9(0x10000000000000000000000000000000000000000) = EXP v6c7(0x2), v6c5(0xa0)
    0x6ca: v6ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c9(0x10000000000000000000000000000000000000000), v6c3(0x1)
    0x6cb: v6cb = AND v6ca(0xffffffffffffffffffffffffffffffffffffffff), v6c2arg0
    0x6cc: v6cc(0x0) = CONST 
    0x6d0: MSTORE v6cc(0x0), v6cb
    0x6d1: v6d1(0x20) = CONST 
    0x6d5: MSTORE v6d1(0x20), v6cc(0x0)
    0x6d6: v6d6(0x40) = CONST 
    0x6da: v6da = SHA3 v6cc(0x0), v6d6(0x40)
    0x6dd: SSTORE v6da, v6cc(0x0)
    0x6de: v6de(0x1) = CONST 
    0x6e1: MSTORE v6d1(0x20), v6de(0x1)
    0x6e4: v6e4 = SHA3 v6cc(0x0), v6d6(0x40)
    0x6e7: SSTORE v6e4, v6cc(0x0)
    0x6e8: v6e8(0x2) = CONST 
    0x6eb: MSTORE v6d1(0x20), v6e8(0x2)
    0x6ee: v6ee = SHA3 v6cc(0x0), v6d6(0x40)
    0x6f1: SSTORE v6ee, v6cc(0x0)
    0x6f2: v6f2(0x3) = CONST 
    0x6f6: MSTORE v6d1(0x20), v6f2(0x3)
    0x6f8: v6f8 = SHA3 v6cc(0x0), v6d6(0x40)
    0x6f9: SSTORE v6f8, v6cc(0x0)
    0x6fa: RETURNPRIVATE v6c2arg1

}

function 0x6fb(v6fbarg0, v6fbarg1, v6fbarg2) private {
    Begin block 0x6fb
    prev=[], succ=[0x709, 0x7888]
    =================================
    0x6fc: v6fc(0x0) = CONST 
    0x700: v700 = ADD v6fbarg0, v6fbarg1
    0x703: v703 = LT v700, v6fbarg1
    0x704: v704 = ISZERO v703
    0x705: v705(0x7888) = CONST 
    0x708: JUMPI v705(0x7888), v704

    Begin block 0x709
    prev=[0x6fb], succ=[]
    =================================
    0x709: THROW 

    Begin block 0x7888
    prev=[0x6fb], succ=[]
    =================================
    0x788e: RETURNPRIVATE v6fbarg2, v700

}

function 0x711(v711arg0) private {
    Begin block 0x711
    prev=[], succ=[0x728, 0x78e]
    =================================
    0x712: v712 = CALLER 
    0x713: v713(0x0) = CONST 
    0x717: MSTORE v713(0x0), v712
    0x718: v718(0x20) = CONST 
    0x71c: MSTORE v718(0x20), v713(0x0)
    0x71d: v71d(0x40) = CONST 
    0x720: v720 = SHA3 v713(0x0), v71d(0x40)
    0x721: v721 = SLOAD v720
    0x723: v723 = LT v713(0x0), v721
    0x724: v724(0x78e) = CONST 
    0x727: JUMPI v724(0x78e), v723

    Begin block 0x728
    prev=[0x711], succ=[]
    =================================
    0x728: v728(0x40) = CONST 
    0x72b: v72b = MLOAD v728(0x40)
    0x72c: v72c(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x74e: MSTORE v72b, v72c(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x74f: v74f(0x20) = CONST 
    0x751: v751(0x4) = CONST 
    0x754: v754 = ADD v72b, v751(0x4)
    0x755: MSTORE v754, v74f(0x20)
    0x756: v756(0x11) = CONST 
    0x758: v758(0x24) = CONST 
    0x75b: v75b = ADD v72b, v758(0x24)
    0x75c: MSTORE v75b, v756(0x11)
    0x75d: v75d(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x77e: v77e(0x44) = CONST 
    0x781: v781 = ADD v72b, v77e(0x44)
    0x782: MSTORE v781, v75d(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000)
    0x784: v784 = MLOAD v728(0x40)
    0x788: v788 = SUB v72b, v784
    0x789: v789(0x64) = CONST 
    0x78b: v78b = ADD v789(0x64), v788
    0x78d: REVERT v784, v78b

    Begin block 0x78e
    prev=[0x711], succ=[0x7b0]
    =================================
    0x78f: v78f = CALLER 
    0x790: v790(0x0) = CONST 
    0x794: MSTORE v790(0x0), v78f
    0x795: v795(0x1) = CONST 
    0x797: v797(0x20) = CONST 
    0x799: MSTORE v797(0x20), v795(0x1)
    0x79a: v79a(0x40) = CONST 
    0x79d: v79d = SHA3 v790(0x0), v79a(0x40)
    0x79e: v79e = SLOAD v79d
    0x79f: v79f(0x7b0) = CONST 
    0x7a3: v7a3(0xe10) = CONST 
    0x7a6: v7a6(0xffffffff) = CONST 
    0x7ab: v7ab(0x6fb) = CONST 
    0x7ae: v7ae(0x6fb) = AND v7ab(0x6fb), v7a6(0xffffffff)
    0x7af: v7af_0 = CALLPRIVATE v7ae(0x6fb), v7a3(0xe10), v79e, v79f(0x7b0)

    Begin block 0x7b0
    prev=[0x78e], succ=[0x7b8, 0x81e]
    =================================
    0x7b1: v7b1 = TIMESTAMP 
    0x7b2: v7b2 = LT v7b1, v7af_0
    0x7b3: v7b3 = ISZERO v7b2
    0x7b4: v7b4(0x81e) = CONST 
    0x7b7: JUMPI v7b4(0x81e), v7b3

    Begin block 0x7b8
    prev=[0x7b0], succ=[]
    =================================
    0x7b8: v7b8(0x40) = CONST 
    0x7bb: v7bb = MLOAD v7b8(0x40)
    0x7bc: v7bc(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x7de: MSTORE v7bb, v7bc(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x7df: v7df(0x20) = CONST 
    0x7e1: v7e1(0x4) = CONST 
    0x7e4: v7e4 = ADD v7bb, v7e1(0x4)
    0x7e5: MSTORE v7e4, v7df(0x20)
    0x7e6: v7e6(0x17) = CONST 
    0x7e8: v7e8(0x24) = CONST 
    0x7eb: v7eb = ADD v7bb, v7e8(0x24)
    0x7ec: MSTORE v7eb, v7e6(0x17)
    0x7ed: v7ed(0x546f6f2066617374207061796f75742072657175657374000000000000000000) = CONST 
    0x80e: v80e(0x44) = CONST 
    0x811: v811 = ADD v7bb, v80e(0x44)
    0x812: MSTORE v811, v7ed(0x546f6f2066617374207061796f75742072657175657374000000000000000000)
    0x814: v814 = MLOAD v7b8(0x40)
    0x818: v818 = SUB v7bb, v814
    0x819: v819(0x64) = CONST 
    0x81b: v81b = ADD v819(0x64), v818
    0x81d: REVERT v814, v81b

    Begin block 0x81e
    prev=[0x7b0], succ=[0x84a]
    =================================
    0x81f: v81f = CALLER 
    0x820: v820(0x0) = CONST 
    0x824: MSTORE v820(0x0), v81f
    0x825: v825(0x3) = CONST 
    0x827: v827(0x20) = CONST 
    0x82b: MSTORE v827(0x20), v825(0x3)
    0x82c: v82c(0x40) = CONST 
    0x830: v830 = SHA3 v820(0x0), v82c(0x40)
    0x831: v831 = SLOAD v830
    0x835: MSTORE v827(0x20), v820(0x0)
    0x838: v838 = SHA3 v820(0x0), v82c(0x40)
    0x839: v839 = SLOAD v838
    0x83a: v83a(0x84a) = CONST 
    0x83e: v83e(0x2) = CONST 
    0x840: v840(0xffffffff) = CONST 
    0x845: v845(0x872) = CONST 
    0x848: v848(0x872) = AND v845(0x872), v840(0xffffffff)
    0x849: v849_0 = CALLPRIVATE v848(0x872), v83e(0x2), v839, v83a(0x84a)

    Begin block 0x84a
    prev=[0x81e], succ=[0x850, 0x85d]
    =================================
    0x84b: v84b = GT v849_0, v831
    0x84c: v84c(0x85d) = CONST 
    0x84f: JUMPI v84c(0x85d), v84b

    Begin block 0x850
    prev=[0x84a], succ=[0x858]
    =================================
    0x850: v850(0x858) = CONST 
    0x853: v853 = CALLER 
    0x854: v854(0x6c2) = CONST 
    0x857: CALLPRIVATE v854(0x6c2), v853, v850(0x858)

    Begin block 0x858
    prev=[0x850], succ=[0x78ae]
    =================================
    0x859: v859(0x78ae) = CONST 
    0x85c: JUMP v859(0x78ae)

    Begin block 0x78ae
    prev=[0x858], succ=[]
    =================================
    0x78b0: RETURNPRIVATE v711arg0

    Begin block 0x85d
    prev=[0x84a], succ=[0x866]
    =================================
    0x85e: v85e(0x866) = CONST 
    0x861: v861 = CALLER 
    0x862: v862(0x44d) = CONST 
    0x865: v865_0 = CALLPRIVATE v862(0x44d), v861, v85e(0x866)

    Begin block 0x866
    prev=[0x85d], succ=[0x78d0]
    =================================
    0x869: v869(0x78d0) = CONST 
    0x86c: v86c = CALLER 
    0x86e: v86e(0x543) = CONST 
    0x871: CALLPRIVATE v86e(0x543), v865_0, v86c, v869(0x78d0)

    Begin block 0x78d0
    prev=[0x866], succ=[]
    =================================
    0x78d2: RETURNPRIVATE v711arg0

}

function 0x872(v872arg0, v872arg1, v872arg2) private {
    Begin block 0x872
    prev=[], succ=[0x87f, 0x88e]
    =================================
    0x873: v873(0x0) = CONST 
    0x877: v877 = MUL v872arg0, v872arg1
    0x879: v879 = ISZERO v872arg1
    0x87b: v87b(0x88e) = CONST 
    0x87e: JUMPI v87b(0x88e), v879

    Begin block 0x87f
    prev=[0x872], succ=[0x88a, 0x88b]
    =================================
    0x884: v884 = ISZERO v872arg1
    0x885: v885 = ISZERO v884
    0x886: v886(0x88b) = CONST 
    0x889: JUMPI v886(0x88b), v885

    Begin block 0x88a
    prev=[0x87f], succ=[]
    =================================
    0x88a: THROW 

    Begin block 0x88b
    prev=[0x87f], succ=[0x88e]
    =================================
    0x88c: v88c = DIV v877, v872arg1
    0x88d: v88d = EQ v88c, v872arg0
    0x39c8: v39c8(0x88e) = CONST 
    0x39e8: JUMP v39c8(0x88e)

    Begin block 0x88e
    prev=[0x872, 0x88b], succ=[0x895, 0x78f2]
    =================================
    0x88e_0x0: v88e_0 = PHI v879, v88d
    0x88f: v88f = ISZERO v88e_0
    0x890: v890 = ISZERO v88f
    0x891: v891(0x78f2) = CONST 
    0x894: JUMPI v891(0x78f2), v890

    Begin block 0x895
    prev=[0x88e], succ=[]
    =================================
    0x895: THROW 

    Begin block 0x78f2
    prev=[0x88e], succ=[]
    =================================
    0x78f8: RETURNPRIVATE v872arg2, v877

}

function 0x896(v896arg0, v896arg1, v896arg2) private {
    Begin block 0x896
    prev=[], succ=[0x8a3, 0x8a4]
    =================================
    0x897: v897(0x0) = CONST 
    0x89d: v89d = ISZERO v896arg0
    0x89e: v89e = ISZERO v89d
    0x89f: v89f(0x8a4) = CONST 
    0x8a2: JUMPI v89f(0x8a4), v89e

    Begin block 0x8a3
    prev=[0x896], succ=[]
    =================================
    0x8a3: THROW 

    Begin block 0x8a4
    prev=[0x896], succ=[]
    =================================
    0x8a5: v8a5 = DIV v896arg1, v896arg0
    0x8ac: RETURNPRIVATE v896arg2, v8a5

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xa7, 0xb3]
    =================================
    0x99: v99 = CALLVALUE 
    0x9a: v9a(0x104c533c000) = CONST 
    0xa1: va1 = EQ v9a(0x104c533c000), v99
    0xa2: va2 = ISZERO va1
    0xa3: va3(0xb3) = CONST 
    0xa6: JUMPI va3(0xb3), va2

    Begin block 0xa7
    prev=[0x98], succ=[0xae]
    =================================
    0xa7: va7(0xae) = CONST 
    0xaa: vaa(0x1d4) = CONST 
    0xad: CALLPRIVATE vaa(0x1d4), va7(0xae)

    Begin block 0xae
    prev=[0xa7], succ=[0xbb]
    =================================
    0xaf: vaf(0xbb) = CONST 
    0xb2: JUMP vaf(0xbb)

    Begin block 0xbb
    prev=[0xae, 0xb3], succ=[]
    =================================
    0xbc: STOP 

    Begin block 0xb3
    prev=[0x98], succ=[0xbb]
    =================================
    0xb4: vb4(0xbb) = CONST 
    0xb7: vb7(0x293) = CONST 
    0xba: CALLPRIVATE vb7(0x293), vb4(0xbb)

}

function percentWithdrawnPure(address)() public {
    Begin block 0xbd
    prev=[], succ=[0xc5, 0xc9]
    =================================
    0xbe: vbe = CALLVALUE 
    0xc0: vc0 = ISZERO vbe
    0xc1: vc1(0xc9) = CONST 
    0xc4: JUMPI vc1(0xc9), vc0

    Begin block 0xc5
    prev=[0xbd], succ=[]
    =================================
    0xc5: vc5(0x0) = CONST 
    0xc8: REVERT vc5(0x0), vc5(0x0)

    Begin block 0xc9
    prev=[0xbd], succ=[0x336]
    =================================
    0xcb: vcb(0x73f0) = CONST 
    0xce: vce(0x1) = CONST 
    0xd0: vd0(0xa0) = CONST 
    0xd2: vd2(0x2) = CONST 
    0xd4: vd4(0x10000000000000000000000000000000000000000) = EXP vd2(0x2), vd0(0xa0)
    0xd5: vd5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd4(0x10000000000000000000000000000000000000000), vce(0x1)
    0xd6: vd6(0x4) = CONST 
    0xd8: vd8 = CALLDATALOAD vd6(0x4)
    0xd9: vd9 = AND vd8, vd5(0xffffffffffffffffffffffffffffffffffffffff)
    0xda: vda(0x336) = CONST 
    0xdd: JUMP vda(0x336)

    Begin block 0x336
    prev=[0xc9], succ=[0x73f0]
    =================================
    0x337: v337(0x3) = CONST 
    0x339: v339(0x20) = CONST 
    0x33b: MSTORE v339(0x20), v337(0x3)
    0x33c: v33c(0x0) = CONST 
    0x340: MSTORE v33c(0x0), vd9
    0x341: v341(0x40) = CONST 
    0x344: v344 = SHA3 v33c(0x0), v341(0x40)
    0x345: v345 = SLOAD v344
    0x347: JUMP vcb(0x73f0)

    Begin block 0x73f0
    prev=[0x336], succ=[]
    =================================
    0x73f1: v73f1(0x40) = CONST 
    0x73f4: v73f4 = MLOAD v73f1(0x40)
    0x73f7: MSTORE v73f4, v345
    0x73f8: v73f8 = MLOAD v73f1(0x40)
    0x73fc: v73fc = SUB v73f4, v73f8
    0x73fd: v73fd(0x20) = CONST 
    0x73ff: v73ff = ADD v73fd(0x20), v73fc
    0x7401: RETURN v73f8, v73ff

}

function holderAdvPercent(address)() public {
    Begin block 0xf0
    prev=[], succ=[0xf8, 0xfc]
    =================================
    0xf1: vf1 = CALLVALUE 
    0xf3: vf3 = ISZERO vf1
    0xf4: vf4(0xfc) = CONST 
    0xf7: JUMPI vf4(0xfc), vf3

    Begin block 0xf8
    prev=[0xf0], succ=[]
    =================================
    0xf8: vf8(0x0) = CONST 
    0xfb: REVERT vf8(0x0), vf8(0x0)

    Begin block 0xfc
    prev=[0xf0], succ=[0x7421]
    =================================
    0xfe: vfe(0x7421) = CONST 
    0x101: v101(0x1) = CONST 
    0x103: v103(0xa0) = CONST 
    0x105: v105(0x2) = CONST 
    0x107: v107(0x10000000000000000000000000000000000000000) = EXP v105(0x2), v103(0xa0)
    0x108: v108(0xffffffffffffffffffffffffffffffffffffffff) = SUB v107(0x10000000000000000000000000000000000000000), v101(0x1)
    0x109: v109(0x4) = CONST 
    0x10b: v10b = CALLDATALOAD v109(0x4)
    0x10c: v10c = AND v10b, v108(0xffffffffffffffffffffffffffffffffffffffff)
    0x10d: v10d(0x348) = CONST 
    0x110: v110_0 = CALLPRIVATE v10d(0x348), v10c, vfe(0x7421)

    Begin block 0x7421
    prev=[0xfc], succ=[]
    =================================
    0x7422: v7422(0x40) = CONST 
    0x7425: v7425 = MLOAD v7422(0x40)
    0x7428: MSTORE v7425, v110_0
    0x7429: v7429 = MLOAD v7422(0x40)
    0x742d: v742d = SUB v7425, v7429
    0x742e: v742e(0x20) = CONST 
    0x7430: v7430 = ADD v742e(0x20), v742d
    0x7432: RETURN v7429, v7430

}

