// ---- Gigahorse recovered facts ----
// Contract: b04_contract_178
// Public functions (11):
//   burnUnsold()  [0xb52a5851]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   price()  [0xa035b1fe]
//   priceWithBonus()  [0xfc3880ae]
//   sendTokens(address,uint256)  [0x5ab421d]
//   token()  [0xfc0c546a]
//   tokensToSale()  [0x1d211d74]
//   totalRise()  [0x2099186]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
// Access-guarded functions (3):
//   sendTokens(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   withdraw() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x13316]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xc516: vc516(0x13316) = CONST 
    0xc536: JUMPI vc516(0x13316), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x13d16]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x2099186) = CONST 
    0x22: v22 = EQ v1b, v1c(0x2099186)
    0xcf16: vcf16(0x13d16) = CONST 
    0xcf36: JUMPI vcf16(0x13d16), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x14716]
    =================================
    0x28: v28(0x5ab421d) = CONST 
    0x2d: v2d = EQ v28(0x5ab421d), v1b
    0xd916: vd916(0x14716) = CONST 
    0xd936: JUMPI vd916(0x14716), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x15116]
    =================================
    0x33: v33(0x1d211d74) = CONST 
    0x38: v38 = EQ v33(0x1d211d74), v1b
    0xe316: ve316(0x15116) = CONST 
    0xe336: JUMPI ve316(0x15116), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x15b16]
    =================================
    0x3e: v3e(0x3ccfd60b) = CONST 
    0x43: v43 = EQ v3e(0x3ccfd60b), v1b
    0xed16: ved16(0x15b16) = CONST 
    0xed36: JUMPI ved16(0x15b16), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x16516]
    =================================
    0x49: v49(0x8da5cb5b) = CONST 
    0x4e: v4e = EQ v49(0x8da5cb5b), v1b
    0xf716: vf716(0x16516) = CONST 
    0xf736: JUMPI vf716(0x16516), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x16f16]
    =================================
    0x54: v54(0xa035b1fe) = CONST 
    0x59: v59 = EQ v54(0xa035b1fe), v1b
    0x10116: v10116(0x16f16) = CONST 
    0x10136: JUMPI v10116(0x16f16), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x17916]
    =================================
    0x5f: v5f(0xb52a5851) = CONST 
    0x64: v64 = EQ v5f(0xb52a5851), v1b
    0x10b16: v10b16(0x17916) = CONST 
    0x10b36: JUMPI v10b16(0x17916), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x18316]
    =================================
    0x6a: v6a(0xf2fde38b) = CONST 
    0x6f: v6f = EQ v6a(0xf2fde38b), v1b
    0x11516: v11516(0x18316) = CONST 
    0x11536: JUMPI v11516(0x18316), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x18d16]
    =================================
    0x75: v75(0xfc0c546a) = CONST 
    0x7a: v7a = EQ v75(0xfc0c546a), v1b
    0x11f16: v11f16(0x18d16) = CONST 
    0x11f36: JUMPI v11f16(0x18d16), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x13316, 0x19716]
    =================================
    0x80: v80(0xfc3880ae) = CONST 
    0x85: v85 = EQ v80(0xfc3880ae), v1b
    0x12916: v12916(0x19716) = CONST 
    0x12936: JUMPI v12916(0x19716), v85

    Begin block 0x13316
    prev=[0x0, 0x7f], succ=[]
    =================================
    0x13336: v13336(0x8a) = CONST 
    0x13356: CALLPRIVATE v13336(0x8a)

    Begin block 0x19716
    prev=[0x7f], succ=[]
    =================================
    0x19736: v19736(0x2da) = CONST 
    0x19756: CALLPRIVATE v19736(0x2da)

    Begin block 0x18d16
    prev=[0x74], succ=[]
    =================================
    0x18d36: v18d36(0x2c7) = CONST 
    0x18d56: CALLPRIVATE v18d36(0x2c7)

    Begin block 0x18316
    prev=[0x69], succ=[]
    =================================
    0x18336: v18336(0x2a8) = CONST 
    0x18356: CALLPRIVATE v18336(0x2a8)

    Begin block 0x17916
    prev=[0x5e], succ=[]
    =================================
    0x17936: v17936(0x295) = CONST 
    0x17956: CALLPRIVATE v17936(0x295)

    Begin block 0x16f16
    prev=[0x53], succ=[]
    =================================
    0x16f36: v16f36(0x282) = CONST 
    0x16f56: CALLPRIVATE v16f36(0x282)

    Begin block 0x16516
    prev=[0x48], succ=[]
    =================================
    0x16536: v16536(0x253) = CONST 
    0x16556: CALLPRIVATE v16536(0x253)

    Begin block 0x15b16
    prev=[0x3d], succ=[]
    =================================
    0x15b36: v15b36(0x22c) = CONST 
    0x15b56: CALLPRIVATE v15b36(0x22c)

    Begin block 0x15116
    prev=[0x32], succ=[]
    =================================
    0x15136: v15136(0x219) = CONST 
    0x15156: CALLPRIVATE v15136(0x219)

    Begin block 0x14716
    prev=[0x27], succ=[]
    =================================
    0x14736: v14736(0x1f5) = CONST 
    0x14756: CALLPRIVATE v14736(0x1f5)

    Begin block 0x13d16
    prev=[0xd], succ=[]
    =================================
    0x13d36: v13d36(0x1d0) = CONST 
    0x13d56: CALLPRIVATE v13d36(0x1d0)

}

function totalRise()() public {
    Begin block 0x1d0
    prev=[], succ=[0x1d7, 0x1db]
    =================================
    0x1d1: v1d1 = CALLVALUE 
    0x1d2: v1d2 = ISZERO v1d1
    0x1d3: v1d3(0x1db) = CONST 
    0x1d6: JUMPI v1d3(0x1db), v1d2

    Begin block 0x1d7
    prev=[0x1d0], succ=[]
    =================================
    0x1d7: v1d7(0x0) = CONST 
    0x1da: REVERT v1d7(0x0), v1d7(0x0)

    Begin block 0x1db
    prev=[0x1d0], succ=[0x3ae]
    =================================
    0x1dc: v1dc(0x3398) = CONST 
    0x1df: v1df(0x3ae) = CONST 
    0x1e2: JUMP v1df(0x3ae)

    Begin block 0x3ae
    prev=[0x1db], succ=[0x3398]
    =================================
    0x3af: v3af(0x3) = CONST 
    0x3b1: v3b1 = SLOAD v3af(0x3)
    0x3b3: JUMP v1dc(0x3398)

    Begin block 0x3398
    prev=[0x3ae], succ=[]
    =================================
    0x3399: v3399(0x40) = CONST 
    0x339b: v339b = MLOAD v3399(0x40)
    0x339e: MSTORE v339b, v3b1
    0x339f: v339f(0x20) = CONST 
    0x33a1: v33a1 = ADD v339f(0x20), v339b
    0x33a2: v33a2(0x40) = CONST 
    0x33a4: v33a4 = MLOAD v33a2(0x40)
    0x33a7: v33a7 = SUB v33a1, v33a4
    0x33a9: RETURN v33a4, v33a7

}

function sendTokens(address,uint256)() public {
    Begin block 0x1f5
    prev=[], succ=[0x1fc, 0x200]
    =================================
    0x1f6: v1f6 = CALLVALUE 
    0x1f7: v1f7 = ISZERO v1f6
    0x1f8: v1f8(0x200) = CONST 
    0x1fb: JUMPI v1f8(0x200), v1f7

    Begin block 0x1fc
    prev=[0x1f5], succ=[]
    =================================
    0x1fc: v1fc(0x0) = CONST 
    0x1ff: REVERT v1fc(0x0), v1fc(0x0)

    Begin block 0x200
    prev=[0x1f5], succ=[0x3b4]
    =================================
    0x201: v201(0x33c9) = CONST 
    0x204: v204(0x1) = CONST 
    0x206: v206(0xa0) = CONST 
    0x208: v208(0x2) = CONST 
    0x20a: v20a(0x10000000000000000000000000000000000000000) = EXP v208(0x2), v206(0xa0)
    0x20b: v20b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20a(0x10000000000000000000000000000000000000000), v204(0x1)
    0x20c: v20c(0x4) = CONST 
    0x20e: v20e = CALLDATALOAD v20c(0x4)
    0x20f: v20f = AND v20e, v20b(0xffffffffffffffffffffffffffffffffffffffff)
    0x210: v210(0x24) = CONST 
    0x212: v212 = CALLDATALOAD v210(0x24)
    0x213: v213(0x3b4) = CONST 
    0x216: JUMP v213(0x3b4)

    Begin block 0x3b4
    prev=[0x200], succ=[0x3cb, 0x3cf]
    =================================
    0x3b5: v3b5(0x0) = CONST 
    0x3b7: v3b7 = SLOAD v3b5(0x0)
    0x3b8: v3b8 = CALLER 
    0x3b9: v3b9(0x1) = CONST 
    0x3bb: v3bb(0xa0) = CONST 
    0x3bd: v3bd(0x2) = CONST 
    0x3bf: v3bf(0x10000000000000000000000000000000000000000) = EXP v3bd(0x2), v3bb(0xa0)
    0x3c0: v3c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bf(0x10000000000000000000000000000000000000000), v3b9(0x1)
    0x3c3: v3c3 = AND v3c0(0xffffffffffffffffffffffffffffffffffffffff), v3b8
    0x3c5: v3c5 = AND v3b7, v3c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c6: v3c6 = EQ v3c5, v3c3
    0x3c7: v3c7(0x3cf) = CONST 
    0x3ca: JUMPI v3c7(0x3cf), v3c6

    Begin block 0x3cb
    prev=[0x3b4], succ=[]
    =================================
    0x3cb: v3cb(0x0) = CONST 
    0x3ce: REVERT v3cb(0x0), v3cb(0x0)

    Begin block 0x3cf
    prev=[0x3b4], succ=[0x426, 0x42a]
    =================================
    0x3d0: v3d0(0x2) = CONST 
    0x3d2: v3d2 = SLOAD v3d0(0x2)
    0x3d5: v3d5(0x1) = CONST 
    0x3d7: v3d7(0xa0) = CONST 
    0x3d9: v3d9(0x2) = CONST 
    0x3db: v3db(0x10000000000000000000000000000000000000000) = EXP v3d9(0x2), v3d7(0xa0)
    0x3dc: v3dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3db(0x10000000000000000000000000000000000000000), v3d5(0x1)
    0x3dd: v3dd = AND v3dc(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x3de: v3de(0x70a08231) = CONST 
    0x3e3: v3e3 = ADDRESS 
    0x3e4: v3e4(0x0) = CONST 
    0x3e6: v3e6(0x40) = CONST 
    0x3e8: v3e8 = MLOAD v3e6(0x40)
    0x3e9: v3e9(0x20) = CONST 
    0x3eb: v3eb = ADD v3e9(0x20), v3e8
    0x3ec: MSTORE v3eb, v3e4(0x0)
    0x3ed: v3ed(0x40) = CONST 
    0x3ef: v3ef = MLOAD v3ed(0x40)
    0x3f0: v3f0(0xe0) = CONST 
    0x3f2: v3f2(0x2) = CONST 
    0x3f4: v3f4(0x100000000000000000000000000000000000000000000000000000000) = EXP v3f2(0x2), v3f0(0xe0)
    0x3f5: v3f5(0xffffffff) = CONST 
    0x3fb: v3fb(0x70a08231) = AND v3de(0x70a08231), v3f5(0xffffffff)
    0x3fc: v3fc(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v3fb(0x70a08231), v3f4(0x100000000000000000000000000000000000000000000000000000000)
    0x3fe: MSTORE v3ef, v3fc(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3ff: v3ff(0x1) = CONST 
    0x401: v401(0xa0) = CONST 
    0x403: v403(0x2) = CONST 
    0x405: v405(0x10000000000000000000000000000000000000000) = EXP v403(0x2), v401(0xa0)
    0x406: v406(0xffffffffffffffffffffffffffffffffffffffff) = SUB v405(0x10000000000000000000000000000000000000000), v3ff(0x1)
    0x409: v409 = AND v3e3, v406(0xffffffffffffffffffffffffffffffffffffffff)
    0x40a: v40a(0x4) = CONST 
    0x40d: v40d = ADD v3ef, v40a(0x4)
    0x40e: MSTORE v40d, v409
    0x40f: v40f(0x24) = CONST 
    0x411: v411 = ADD v40f(0x24), v3ef
    0x412: v412(0x20) = CONST 
    0x414: v414(0x40) = CONST 
    0x416: v416 = MLOAD v414(0x40)
    0x419: v419 = SUB v411, v416
    0x41b: v41b(0x0) = CONST 
    0x41f: v41f = EXTCODESIZE v3dd
    0x420: v420 = ISZERO v41f
    0x421: v421 = ISZERO v420
    0x422: v422(0x42a) = CONST 
    0x425: JUMPI v422(0x42a), v421

    Begin block 0x426
    prev=[0x3cf], succ=[]
    =================================
    0x426: v426(0x0) = CONST 
    0x429: REVERT v426(0x0), v426(0x0)

    Begin block 0x42a
    prev=[0x3cf], succ=[0x437, 0x43b]
    =================================
    0x42b: v42b(0x2c6) = CONST 
    0x42e: v42e = GAS 
    0x42f: v42f = SUB v42e, v42b(0x2c6)
    0x430: v430 = CALL v42f, v3dd, v41b(0x0), v416, v419, v416, v412(0x20)
    0x431: v431 = ISZERO v430
    0x432: v432 = ISZERO v431
    0x433: v433(0x43b) = CONST 
    0x436: JUMPI v433(0x43b), v432

    Begin block 0x437
    prev=[0x42a], succ=[]
    =================================
    0x437: v437(0x0) = CONST 
    0x43a: REVERT v437(0x0), v437(0x0)

    Begin block 0x43b
    prev=[0x42a], succ=[0x44d, 0x44e]
    =================================
    0x43f: v43f(0x40) = CONST 
    0x441: v441 = MLOAD v43f(0x40)
    0x443: v443 = MLOAD v441
    0x446: v446 = GT v443, v212
    0x447: v447 = ISZERO v446
    0x448: v448 = ISZERO v447
    0x449: v449(0x44e) = CONST 
    0x44c: JUMPI v449(0x44e), v448

    Begin block 0x44d
    prev=[0x43b], succ=[]
    =================================
    0x44d: THROW 

    Begin block 0x44e
    prev=[0x43b], succ=[0x4a9, 0x4ad]
    =================================
    0x44f: v44f(0x2) = CONST 
    0x451: v451 = SLOAD v44f(0x2)
    0x452: v452(0x1) = CONST 
    0x454: v454(0xa0) = CONST 
    0x456: v456(0x2) = CONST 
    0x458: v458(0x10000000000000000000000000000000000000000) = EXP v456(0x2), v454(0xa0)
    0x459: v459(0xffffffffffffffffffffffffffffffffffffffff) = SUB v458(0x10000000000000000000000000000000000000000), v452(0x1)
    0x45a: v45a = AND v459(0xffffffffffffffffffffffffffffffffffffffff), v451
    0x45b: v45b(0xa9059cbb) = CONST 
    0x462: v462(0x0) = CONST 
    0x464: v464(0x40) = CONST 
    0x466: v466 = MLOAD v464(0x40)
    0x467: v467(0x20) = CONST 
    0x469: v469 = ADD v467(0x20), v466
    0x46a: MSTORE v469, v462(0x0)
    0x46b: v46b(0x40) = CONST 
    0x46d: v46d = MLOAD v46b(0x40)
    0x46e: v46e(0xe0) = CONST 
    0x470: v470(0x2) = CONST 
    0x472: v472(0x100000000000000000000000000000000000000000000000000000000) = EXP v470(0x2), v46e(0xe0)
    0x473: v473(0xffffffff) = CONST 
    0x479: v479(0xa9059cbb) = AND v45b(0xa9059cbb), v473(0xffffffff)
    0x47a: v47a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v479(0xa9059cbb), v472(0x100000000000000000000000000000000000000000000000000000000)
    0x47c: MSTORE v46d, v47a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x47d: v47d(0x1) = CONST 
    0x47f: v47f(0xa0) = CONST 
    0x481: v481(0x2) = CONST 
    0x483: v483(0x10000000000000000000000000000000000000000) = EXP v481(0x2), v47f(0xa0)
    0x484: v484(0xffffffffffffffffffffffffffffffffffffffff) = SUB v483(0x10000000000000000000000000000000000000000), v47d(0x1)
    0x487: v487 = AND v20f, v484(0xffffffffffffffffffffffffffffffffffffffff)
    0x488: v488(0x4) = CONST 
    0x48b: v48b = ADD v46d, v488(0x4)
    0x48c: MSTORE v48b, v487
    0x48d: v48d(0x24) = CONST 
    0x490: v490 = ADD v46d, v48d(0x24)
    0x491: MSTORE v490, v212
    0x492: v492(0x44) = CONST 
    0x494: v494 = ADD v492(0x44), v46d
    0x495: v495(0x20) = CONST 
    0x497: v497(0x40) = CONST 
    0x499: v499 = MLOAD v497(0x40)
    0x49c: v49c = SUB v494, v499
    0x49e: v49e(0x0) = CONST 
    0x4a2: v4a2 = EXTCODESIZE v45a
    0x4a3: v4a3 = ISZERO v4a2
    0x4a4: v4a4 = ISZERO v4a3
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a8: JUMPI v4a5(0x4ad), v4a4

    Begin block 0x4a9
    prev=[0x44e], succ=[]
    =================================
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: REVERT v4a9(0x0), v4a9(0x0)

    Begin block 0x4ad
    prev=[0x44e], succ=[0x4ba, 0x4be]
    =================================
    0x4ae: v4ae(0x2c6) = CONST 
    0x4b1: v4b1 = GAS 
    0x4b2: v4b2 = SUB v4b1, v4ae(0x2c6)
    0x4b3: v4b3 = CALL v4b2, v45a, v49e(0x0), v499, v49c, v499, v495(0x20)
    0x4b4: v4b4 = ISZERO v4b3
    0x4b5: v4b5 = ISZERO v4b4
    0x4b6: v4b6(0x4be) = CONST 
    0x4b9: JUMPI v4b6(0x4be), v4b5

    Begin block 0x4ba
    prev=[0x4ad], succ=[]
    =================================
    0x4ba: v4ba(0x0) = CONST 
    0x4bd: REVERT v4ba(0x0), v4ba(0x0)

    Begin block 0x4be
    prev=[0x4ad], succ=[0x4d7]
    =================================
    0x4c2: v4c2(0x40) = CONST 
    0x4c4: v4c4 = MLOAD v4c2(0x40)
    0x4c6: v4c6 = MLOAD v4c4
    0x4ca: v4ca(0x4f3) = CONST 
    0x4cd: v4cd(0x4e4) = CONST 
    0x4d0: v4d0(0x4d7) = CONST 
    0x4d3: v4d3(0x2e9) = CONST 
    0x4d6: v4d6_0 = CALLPRIVATE v4d3(0x2e9), v4d0(0x4d7)

    Begin block 0x4d7
    prev=[0x4be], succ=[0x4e4]
    =================================
    0x4da: v4da(0xffffffff) = CONST 
    0x4df: v4df(0x352) = CONST 
    0x4e2: v4e2(0x352) = AND v4df(0x352), v4da(0xffffffff)
    0x4e3: v4e3_0 = CALLPRIVATE v4e2(0x352), v4d6_0, v212, v4cd(0x4e4)

    Begin block 0x4e4
    prev=[0x4d7], succ=[0x4f3]
    =================================
    0x4e5: v4e5(0x3) = CONST 
    0x4e7: v4e7 = SLOAD v4e5(0x3)
    0x4e9: v4e9(0xffffffff) = CONST 
    0x4ee: v4ee(0x39f) = CONST 
    0x4f1: v4f1(0x39f) = AND v4ee(0x39f), v4e9(0xffffffff)
    0x4f2: v4f2_0 = CALLPRIVATE v4f1(0x39f), v4e3_0, v4e7, v4ca(0x4f3)

    Begin block 0x4f3
    prev=[0x4e4], succ=[0x33c9]
    =================================
    0x4f4: v4f4(0x3) = CONST 
    0x4f6: SSTORE v4f4(0x3), v4f2_0
    0x4f9: JUMP v201(0x33c9)

    Begin block 0x33c9
    prev=[0x4f3], succ=[]
    =================================
    0x33ca: STOP 

}

function tokensToSale()() public {
    Begin block 0x219
    prev=[], succ=[0x220, 0x224]
    =================================
    0x21a: v21a = CALLVALUE 
    0x21b: v21b = ISZERO v21a
    0x21c: v21c(0x224) = CONST 
    0x21f: JUMPI v21c(0x224), v21b

    Begin block 0x220
    prev=[0x219], succ=[]
    =================================
    0x220: v220(0x0) = CONST 
    0x223: REVERT v220(0x0), v220(0x0)

    Begin block 0x224
    prev=[0x219], succ=[0x33ea]
    =================================
    0x225: v225(0x33ea) = CONST 
    0x228: v228(0x4fa) = CONST 
    0x22b: v22b_0 = CALLPRIVATE v228(0x4fa), v225(0x33ea)

    Begin block 0x33ea
    prev=[0x224], succ=[]
    =================================
    0x33eb: v33eb(0x40) = CONST 
    0x33ed: v33ed = MLOAD v33eb(0x40)
    0x33f0: MSTORE v33ed, v22b_0
    0x33f1: v33f1(0x20) = CONST 
    0x33f3: v33f3 = ADD v33f1(0x20), v33ed
    0x33f4: v33f4(0x40) = CONST 
    0x33f6: v33f6 = MLOAD v33f4(0x40)
    0x33f9: v33f9 = SUB v33f3, v33f6
    0x33fb: RETURN v33f6, v33f9

}

function withdraw()() public {
    Begin block 0x22c
    prev=[], succ=[0x233, 0x237]
    =================================
    0x22d: v22d = CALLVALUE 
    0x22e: v22e = ISZERO v22d
    0x22f: v22f(0x237) = CONST 
    0x232: JUMPI v22f(0x237), v22e

    Begin block 0x233
    prev=[0x22c], succ=[]
    =================================
    0x233: v233(0x0) = CONST 
    0x236: REVERT v233(0x0), v233(0x0)

    Begin block 0x237
    prev=[0x22c], succ=[0x555]
    =================================
    0x238: v238(0x23f) = CONST 
    0x23b: v23b(0x555) = CONST 
    0x23e: JUMP v23b(0x555)

    Begin block 0x555
    prev=[0x237], succ=[0x56d, 0x571]
    =================================
    0x556: v556(0x0) = CONST 
    0x559: v559 = SLOAD v556(0x0)
    0x55a: v55a = CALLER 
    0x55b: v55b(0x1) = CONST 
    0x55d: v55d(0xa0) = CONST 
    0x55f: v55f(0x2) = CONST 
    0x561: v561(0x10000000000000000000000000000000000000000) = EXP v55f(0x2), v55d(0xa0)
    0x562: v562(0xffffffffffffffffffffffffffffffffffffffff) = SUB v561(0x10000000000000000000000000000000000000000), v55b(0x1)
    0x565: v565 = AND v562(0xffffffffffffffffffffffffffffffffffffffff), v55a
    0x567: v567 = AND v559, v562(0xffffffffffffffffffffffffffffffffffffffff)
    0x568: v568 = EQ v567, v565
    0x569: v569(0x571) = CONST 
    0x56c: JUMPI v569(0x571), v568

    Begin block 0x56d
    prev=[0x555], succ=[]
    =================================
    0x56d: v56d(0x0) = CONST 
    0x570: REVERT v56d(0x0), v56d(0x0)

    Begin block 0x571
    prev=[0x555], succ=[0x23f]
    =================================
    0x572: v572(0x1) = CONST 
    0x574: v574 = SLOAD v572(0x1)
    0x575: v575(0x1) = CONST 
    0x577: v577(0xa0) = CONST 
    0x579: v579(0x2) = CONST 
    0x57b: v57b(0x10000000000000000000000000000000000000000) = EXP v579(0x2), v577(0xa0)
    0x57c: v57c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v57b(0x10000000000000000000000000000000000000000), v575(0x1)
    0x57f: v57f = AND v57c(0xffffffffffffffffffffffffffffffffffffffff), v574
    0x581: v581 = ADDRESS 
    0x582: v582 = AND v581, v57c(0xffffffffffffffffffffffffffffffffffffffff)
    0x583: v583 = BALANCE v582
    0x585: v585 = ISZERO v583
    0x586: v586(0x8fc) = CONST 
    0x589: v589 = MUL v586(0x8fc), v585
    0x58b: v58b(0x40) = CONST 
    0x58d: v58d = MLOAD v58b(0x40)
    0x58e: v58e(0x0) = CONST 
    0x590: v590(0x40) = CONST 
    0x592: v592 = MLOAD v590(0x40)
    0x595: v595 = SUB v58d, v592
    0x59a: v59a = CALL v589, v57f, v583, v592, v595, v592, v58e(0x0)
    0x5a2: JUMP v238(0x23f)

    Begin block 0x23f
    prev=[0x571], succ=[]
    =================================
    0x240: v240(0x40) = CONST 
    0x242: v242 = MLOAD v240(0x40)
    0x244: v244 = ISZERO v59a
    0x245: v245 = ISZERO v244
    0x247: MSTORE v242, v245
    0x248: v248(0x20) = CONST 
    0x24a: v24a = ADD v248(0x20), v242
    0x24b: v24b(0x40) = CONST 
    0x24d: v24d = MLOAD v24b(0x40)
    0x250: v250 = SUB v24a, v24d
    0x252: RETURN v24d, v250

}

function owner()() public {
    Begin block 0x253
    prev=[], succ=[0x25a, 0x25e]
    =================================
    0x254: v254 = CALLVALUE 
    0x255: v255 = ISZERO v254
    0x256: v256(0x25e) = CONST 
    0x259: JUMPI v256(0x25e), v255

    Begin block 0x25a
    prev=[0x253], succ=[]
    =================================
    0x25a: v25a(0x0) = CONST 
    0x25d: REVERT v25a(0x0), v25a(0x0)

    Begin block 0x25e
    prev=[0x253], succ=[0x5a3]
    =================================
    0x25f: v25f(0x341b) = CONST 
    0x262: v262(0x5a3) = CONST 
    0x265: JUMP v262(0x5a3)

    Begin block 0x5a3
    prev=[0x25e], succ=[0x341b]
    =================================
    0x5a4: v5a4(0x0) = CONST 
    0x5a6: v5a6 = SLOAD v5a4(0x0)
    0x5a7: v5a7(0x1) = CONST 
    0x5a9: v5a9(0xa0) = CONST 
    0x5ab: v5ab(0x2) = CONST 
    0x5ad: v5ad(0x10000000000000000000000000000000000000000) = EXP v5ab(0x2), v5a9(0xa0)
    0x5ae: v5ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ad(0x10000000000000000000000000000000000000000), v5a7(0x1)
    0x5af: v5af = AND v5ae(0xffffffffffffffffffffffffffffffffffffffff), v5a6
    0x5b1: JUMP v25f(0x341b)

    Begin block 0x341b
    prev=[0x5a3], succ=[]
    =================================
    0x341c: v341c(0x40) = CONST 
    0x341e: v341e = MLOAD v341c(0x40)
    0x341f: v341f(0x1) = CONST 
    0x3421: v3421(0xa0) = CONST 
    0x3423: v3423(0x2) = CONST 
    0x3425: v3425(0x10000000000000000000000000000000000000000) = EXP v3423(0x2), v3421(0xa0)
    0x3426: v3426(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3425(0x10000000000000000000000000000000000000000), v341f(0x1)
    0x3429: v3429 = AND v5af, v3426(0xffffffffffffffffffffffffffffffffffffffff)
    0x342b: MSTORE v341e, v3429
    0x342c: v342c(0x20) = CONST 
    0x342e: v342e = ADD v342c(0x20), v341e
    0x342f: v342f(0x40) = CONST 
    0x3431: v3431 = MLOAD v342f(0x40)
    0x3434: v3434 = SUB v342e, v3431
    0x3436: RETURN v3431, v3434

}

function price()() public {
    Begin block 0x282
    prev=[], succ=[0x289, 0x28d]
    =================================
    0x283: v283 = CALLVALUE 
    0x284: v284 = ISZERO v283
    0x285: v285(0x28d) = CONST 
    0x288: JUMPI v285(0x28d), v284

    Begin block 0x289
    prev=[0x282], succ=[]
    =================================
    0x289: v289(0x0) = CONST 
    0x28c: REVERT v289(0x0), v289(0x0)

    Begin block 0x28d
    prev=[0x282], succ=[0x3456]
    =================================
    0x28e: v28e(0x3456) = CONST 
    0x291: v291(0x5b2) = CONST 
    0x294: v294_0 = CALLPRIVATE v291(0x5b2), v28e(0x3456)

    Begin block 0x3456
    prev=[0x28d], succ=[]
    =================================
    0x3457: v3457(0x40) = CONST 
    0x3459: v3459 = MLOAD v3457(0x40)
    0x345c: MSTORE v3459, v294_0
    0x345d: v345d(0x20) = CONST 
    0x345f: v345f = ADD v345d(0x20), v3459
    0x3460: v3460(0x40) = CONST 
    0x3462: v3462 = MLOAD v3460(0x40)
    0x3465: v3465 = SUB v345f, v3462
    0x3467: RETURN v3462, v3465

}

function burnUnsold()() public {
    Begin block 0x295
    prev=[], succ=[0x29c, 0x2a0]
    =================================
    0x296: v296 = CALLVALUE 
    0x297: v297 = ISZERO v296
    0x298: v298(0x2a0) = CONST 
    0x29b: JUMPI v298(0x2a0), v297

    Begin block 0x29c
    prev=[0x295], succ=[]
    =================================
    0x29c: v29c(0x0) = CONST 
    0x29f: REVERT v29c(0x0), v29c(0x0)

    Begin block 0x2a0
    prev=[0x295], succ=[0x3487]
    =================================
    0x2a1: v2a1(0x3487) = CONST 
    0x2a4: v2a4(0x5fc) = CONST 
    0x2a7: v2a7_0 = CALLPRIVATE v2a4(0x5fc), v2a1(0x3487)

    Begin block 0x3487
    prev=[0x2a0], succ=[]
    =================================
    0x3488: v3488(0x40) = CONST 
    0x348a: v348a = MLOAD v3488(0x40)
    0x348d: MSTORE v348a, v2a7_0
    0x348e: v348e(0x20) = CONST 
    0x3490: v3490 = ADD v348e(0x20), v348a
    0x3491: v3491(0x40) = CONST 
    0x3493: v3493 = MLOAD v3491(0x40)
    0x3496: v3496 = SUB v3490, v3493
    0x3498: RETURN v3493, v3496

}

function transferOwnership(address)() public {
    Begin block 0x2a8
    prev=[], succ=[0x2af, 0x2b3]
    =================================
    0x2a9: v2a9 = CALLVALUE 
    0x2aa: v2aa = ISZERO v2a9
    0x2ab: v2ab(0x2b3) = CONST 
    0x2ae: JUMPI v2ab(0x2b3), v2aa

    Begin block 0x2af
    prev=[0x2a8], succ=[]
    =================================
    0x2af: v2af(0x0) = CONST 
    0x2b2: REVERT v2af(0x0), v2af(0x0)

    Begin block 0x2b3
    prev=[0x2a8], succ=[0x6f3]
    =================================
    0x2b4: v2b4(0x34b8) = CONST 
    0x2b7: v2b7(0x1) = CONST 
    0x2b9: v2b9(0xa0) = CONST 
    0x2bb: v2bb(0x2) = CONST 
    0x2bd: v2bd(0x10000000000000000000000000000000000000000) = EXP v2bb(0x2), v2b9(0xa0)
    0x2be: v2be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bd(0x10000000000000000000000000000000000000000), v2b7(0x1)
    0x2bf: v2bf(0x4) = CONST 
    0x2c1: v2c1 = CALLDATALOAD v2bf(0x4)
    0x2c2: v2c2 = AND v2c1, v2be(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c3: v2c3(0x6f3) = CONST 
    0x2c6: JUMP v2c3(0x6f3)

    Begin block 0x6f3
    prev=[0x2b3], succ=[0x70a, 0x70e]
    =================================
    0x6f4: v6f4(0x0) = CONST 
    0x6f6: v6f6 = SLOAD v6f4(0x0)
    0x6f7: v6f7 = CALLER 
    0x6f8: v6f8(0x1) = CONST 
    0x6fa: v6fa(0xa0) = CONST 
    0x6fc: v6fc(0x2) = CONST 
    0x6fe: v6fe(0x10000000000000000000000000000000000000000) = EXP v6fc(0x2), v6fa(0xa0)
    0x6ff: v6ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fe(0x10000000000000000000000000000000000000000), v6f8(0x1)
    0x702: v702 = AND v6ff(0xffffffffffffffffffffffffffffffffffffffff), v6f7
    0x704: v704 = AND v6f6, v6ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x705: v705 = EQ v704, v702
    0x706: v706(0x70e) = CONST 
    0x709: JUMPI v706(0x70e), v705

    Begin block 0x70a
    prev=[0x6f3], succ=[]
    =================================
    0x70a: v70a(0x0) = CONST 
    0x70d: REVERT v70a(0x0), v70a(0x0)

    Begin block 0x70e
    prev=[0x6f3], succ=[0x71f, 0x723]
    =================================
    0x70f: v70f(0x1) = CONST 
    0x711: v711(0xa0) = CONST 
    0x713: v713(0x2) = CONST 
    0x715: v715(0x10000000000000000000000000000000000000000) = EXP v713(0x2), v711(0xa0)
    0x716: v716(0xffffffffffffffffffffffffffffffffffffffff) = SUB v715(0x10000000000000000000000000000000000000000), v70f(0x1)
    0x718: v718 = AND v2c2, v716(0xffffffffffffffffffffffffffffffffffffffff)
    0x719: v719 = ISZERO v718
    0x71a: v71a = ISZERO v719
    0x71b: v71b(0x723) = CONST 
    0x71e: JUMPI v71b(0x723), v71a

    Begin block 0x71f
    prev=[0x70e], succ=[]
    =================================
    0x71f: v71f(0x0) = CONST 
    0x722: REVERT v71f(0x0), v71f(0x0)

    Begin block 0x723
    prev=[0x70e], succ=[0x34b8]
    =================================
    0x724: v724(0x0) = CONST 
    0x726: v726 = SLOAD v724(0x0)
    0x727: v727(0x1) = CONST 
    0x729: v729(0xa0) = CONST 
    0x72b: v72b(0x2) = CONST 
    0x72d: v72d(0x10000000000000000000000000000000000000000) = EXP v72b(0x2), v729(0xa0)
    0x72e: v72e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72d(0x10000000000000000000000000000000000000000), v727(0x1)
    0x731: v731 = AND v2c2, v72e(0xffffffffffffffffffffffffffffffffffffffff)
    0x733: v733 = AND v726, v72e(0xffffffffffffffffffffffffffffffffffffffff)
    0x734: v734(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x755: v755(0x40) = CONST 
    0x757: v757 = MLOAD v755(0x40)
    0x758: v758(0x40) = CONST 
    0x75a: v75a = MLOAD v758(0x40)
    0x75d: v75d = SUB v757, v75a
    0x75f: LOG3 v75a, v75d, v734(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v733, v731
    0x760: v760(0x0) = CONST 
    0x763: v763 = SLOAD v760(0x0)
    0x764: v764(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x779: v779(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v764(0xffffffffffffffffffffffffffffffffffffffff)
    0x77a: v77a = AND v779(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v763
    0x77b: v77b(0x1) = CONST 
    0x77d: v77d(0xa0) = CONST 
    0x77f: v77f(0x2) = CONST 
    0x781: v781(0x10000000000000000000000000000000000000000) = EXP v77f(0x2), v77d(0xa0)
    0x782: v782(0xffffffffffffffffffffffffffffffffffffffff) = SUB v781(0x10000000000000000000000000000000000000000), v77b(0x1)
    0x786: v786 = AND v782(0xffffffffffffffffffffffffffffffffffffffff), v2c2
    0x78a: v78a = OR v786, v77a
    0x78c: SSTORE v760(0x0), v78a
    0x78d: JUMP v2b4(0x34b8)

    Begin block 0x34b8
    prev=[0x723], succ=[]
    =================================
    0x34b9: STOP 

}

function token()() public {
    Begin block 0x2c7
    prev=[], succ=[0x2ce, 0x2d2]
    =================================
    0x2c8: v2c8 = CALLVALUE 
    0x2c9: v2c9 = ISZERO v2c8
    0x2ca: v2ca(0x2d2) = CONST 
    0x2cd: JUMPI v2ca(0x2d2), v2c9

    Begin block 0x2ce
    prev=[0x2c7], succ=[]
    =================================
    0x2ce: v2ce(0x0) = CONST 
    0x2d1: REVERT v2ce(0x0), v2ce(0x0)

    Begin block 0x2d2
    prev=[0x2c7], succ=[0x78e]
    =================================
    0x2d3: v2d3(0x34d9) = CONST 
    0x2d6: v2d6(0x78e) = CONST 
    0x2d9: JUMP v2d6(0x78e)

    Begin block 0x78e
    prev=[0x2d2], succ=[0x34d9]
    =================================
    0x78f: v78f(0x2) = CONST 
    0x791: v791 = SLOAD v78f(0x2)
    0x792: v792(0x1) = CONST 
    0x794: v794(0xa0) = CONST 
    0x796: v796(0x2) = CONST 
    0x798: v798(0x10000000000000000000000000000000000000000) = EXP v796(0x2), v794(0xa0)
    0x799: v799(0xffffffffffffffffffffffffffffffffffffffff) = SUB v798(0x10000000000000000000000000000000000000000), v792(0x1)
    0x79a: v79a = AND v799(0xffffffffffffffffffffffffffffffffffffffff), v791
    0x79c: JUMP v2d3(0x34d9)

    Begin block 0x34d9
    prev=[0x78e], succ=[]
    =================================
    0x34da: v34da(0x40) = CONST 
    0x34dc: v34dc = MLOAD v34da(0x40)
    0x34dd: v34dd(0x1) = CONST 
    0x34df: v34df(0xa0) = CONST 
    0x34e1: v34e1(0x2) = CONST 
    0x34e3: v34e3(0x10000000000000000000000000000000000000000) = EXP v34e1(0x2), v34df(0xa0)
    0x34e4: v34e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34e3(0x10000000000000000000000000000000000000000), v34dd(0x1)
    0x34e7: v34e7 = AND v79a, v34e4(0xffffffffffffffffffffffffffffffffffffffff)
    0x34e9: MSTORE v34dc, v34e7
    0x34ea: v34ea(0x20) = CONST 
    0x34ec: v34ec = ADD v34ea(0x20), v34dc
    0x34ed: v34ed(0x40) = CONST 
    0x34ef: v34ef = MLOAD v34ed(0x40)
    0x34f2: v34f2 = SUB v34ec, v34ef
    0x34f4: RETURN v34ef, v34f2

}

function priceWithBonus()() public {
    Begin block 0x2da
    prev=[], succ=[0x2e1, 0x2e5]
    =================================
    0x2db: v2db = CALLVALUE 
    0x2dc: v2dc = ISZERO v2db
    0x2dd: v2dd(0x2e5) = CONST 
    0x2e0: JUMPI v2dd(0x2e5), v2dc

    Begin block 0x2e1
    prev=[0x2da], succ=[]
    =================================
    0x2e1: v2e1(0x0) = CONST 
    0x2e4: REVERT v2e1(0x0), v2e1(0x0)

    Begin block 0x2e5
    prev=[0x2da], succ=[0x3514]
    =================================
    0x2e6: v2e6(0x3514) = CONST 
    0xf9c: vf9c(0x2e9) = CONST 
    0xfbc: vfbc_0 = CALLPRIVATE vf9c(0x2e9), v2e6(0x3514)

    Begin block 0x3514
    prev=[0x2e5], succ=[]
    =================================
    0x3515: v3515(0x40) = CONST 
    0x3517: v3517 = MLOAD v3515(0x40)
    0x351a: MSTORE v3517, vfbc_0
    0x351b: v351b(0x20) = CONST 
    0x351d: v351d = ADD v351b(0x20), v3517
    0x351e: v351e(0x40) = CONST 
    0x3520: v3520 = MLOAD v351e(0x40)
    0x3523: v3523 = SUB v351d, v3520
    0x3525: RETURN v3520, v3523

}

function 0x2e9(v2e9arg0) private {
    Begin block 0x2e9
    prev=[], succ=[0x32f, 0x3330x2e9]
    =================================
    0x2ea: v2ea(0x1) = CONST 
    0x2ec: v2ec = SLOAD v2ea(0x1)
    0x2ed: v2ed(0x0) = CONST 
    0x2f0: v2f0(0x1) = CONST 
    0x2f2: v2f2(0xa0) = CONST 
    0x2f4: v2f4(0x2) = CONST 
    0x2f6: v2f6(0x10000000000000000000000000000000000000000) = EXP v2f4(0x2), v2f2(0xa0)
    0x2f7: v2f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f6(0x10000000000000000000000000000000000000000), v2f0(0x1)
    0x2f8: v2f8 = AND v2f7(0xffffffffffffffffffffffffffffffffffffffff), v2ec
    0x2f9: v2f9(0x26ddaebc) = CONST 
    0x2ff: v2ff(0x40) = CONST 
    0x301: v301 = MLOAD v2ff(0x40)
    0x302: v302(0x20) = CONST 
    0x304: v304 = ADD v302(0x20), v301
    0x305: MSTORE v304, v2ed(0x0)
    0x306: v306(0x40) = CONST 
    0x308: v308 = MLOAD v306(0x40)
    0x30a: v30a(0xffffffff) = CONST 
    0x30f: v30f(0x26ddaebc) = AND v30a(0xffffffff), v2f9(0x26ddaebc)
    0x310: v310(0xe0) = CONST 
    0x312: v312(0x2) = CONST 
    0x314: v314(0x100000000000000000000000000000000000000000000000000000000) = EXP v312(0x2), v310(0xe0)
    0x315: v315(0x26ddaebc00000000000000000000000000000000000000000000000000000000) = MUL v314(0x100000000000000000000000000000000000000000000000000000000), v30f(0x26ddaebc)
    0x317: MSTORE v308, v315(0x26ddaebc00000000000000000000000000000000000000000000000000000000)
    0x318: v318(0x4) = CONST 
    0x31a: v31a = ADD v318(0x4), v308
    0x31b: v31b(0x20) = CONST 
    0x31d: v31d(0x40) = CONST 
    0x31f: v31f = MLOAD v31d(0x40)
    0x322: v322 = SUB v31a, v31f
    0x324: v324(0x0) = CONST 
    0x328: v328 = EXTCODESIZE v2f8
    0x329: v329 = ISZERO v328
    0x32a: v32a = ISZERO v329
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x2e9], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x3330x2e9
    prev=[0x2e9], succ=[0x3400x2e9, 0x3440x2e9]
    =================================
    0x3340x2e9: v2e9334(0x2c6) = CONST 
    0x3370x2e9: v2e9337 = GAS 
    0x3380x2e9: v2e9338 = SUB v2e9337, v2e9334(0x2c6)
    0x3390x2e9: v2e9339 = CALL v2e9338, v2f8, v324(0x0), v31f, v322, v31f, v31b(0x20)
    0x33a0x2e9: v2e933a = ISZERO v2e9339
    0x33b0x2e9: v2e933b = ISZERO v2e933a
    0x33c0x2e9: v2e933c(0x344) = CONST 
    0x33f0x2e9: JUMPI v2e933c(0x344), v2e933b

    Begin block 0x3400x2e9
    prev=[0x3330x2e9], succ=[]
    =================================
    0x3400x2e9: v2e9340(0x0) = CONST 
    0x3430x2e9: REVERT v2e9340(0x0), v2e9340(0x0)

    Begin block 0x3440x2e9
    prev=[0x3330x2e9], succ=[]
    =================================
    0x3480x2e9: v2e9348(0x40) = CONST 
    0x34a0x2e9: v2e934a = MLOAD v2e9348(0x40)
    0x34c0x2e9: v2e934c = MLOAD v2e934a
    0x3510x2e9: RETURNPRIVATE v2e9arg0, v2e934c

}

function 0x352(v352arg0, v352arg1, v352arg2) private {
    Begin block 0x352
    prev=[], succ=[0x35d, 0x365]
    =================================
    0x353: v353(0x0) = CONST 
    0x357: v357 = ISZERO v352arg1
    0x358: v358 = ISZERO v357
    0x359: v359(0x365) = CONST 
    0x35c: JUMPI v359(0x365), v358

    Begin block 0x35d
    prev=[0x352], succ=[0x3545]
    =================================
    0x35d: v35d(0x0) = CONST 
    0x361: v361(0x3545) = CONST 
    0x364: JUMP v361(0x3545)

    Begin block 0x3545
    prev=[0x35d], succ=[]
    =================================
    0x354b: RETURNPRIVATE v352arg2, v35d(0x0)

    Begin block 0x365
    prev=[0x352], succ=[0x374, 0x375]
    =================================
    0x369: v369 = MUL v352arg0, v352arg1
    0x36e: v36e = ISZERO v352arg1
    0x36f: v36f = ISZERO v36e
    0x370: v370(0x375) = CONST 
    0x373: JUMPI v370(0x375), v36f

    Begin block 0x374
    prev=[0x365], succ=[]
    =================================
    0x374: THROW 

    Begin block 0x375
    prev=[0x365], succ=[0x37c, 0x356b]
    =================================
    0x376: v376 = DIV v369, v352arg1
    0x377: v377 = EQ v376, v352arg0
    0x378: v378(0x356b) = CONST 
    0x37b: JUMPI v378(0x356b), v377

    Begin block 0x37c
    prev=[0x375], succ=[]
    =================================
    0x37c: THROW 

    Begin block 0x356b
    prev=[0x375], succ=[0x624f]
    =================================
    0x4b8a: v4b8a(0x624f) = CONST 
    0x4baa: JUMP v4b8a(0x624f)

    Begin block 0x624f
    prev=[0x356b], succ=[]
    =================================
    0x6255: RETURNPRIVATE v352arg2, v369

}

function 0x39f(v39farg0, v39farg1, v39farg2) private {
    Begin block 0x39f
    prev=[], succ=[0x3ad, 0x4bca]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a4: v3a4 = ADD v39farg0, v39farg1
    0x3a7: v3a7 = LT v3a4, v39farg1
    0x3a8: v3a8 = ISZERO v3a7
    0x3a9: v3a9(0x4bca) = CONST 
    0x3ac: JUMPI v3a9(0x4bca), v3a8

    Begin block 0x3ad
    prev=[0x39f], succ=[]
    =================================
    0x3ad: THROW 

    Begin block 0x4bca
    prev=[0x39f], succ=[0x6275]
    =================================
    0x61e9: v61e9(0x6275) = CONST 
    0x6209: JUMP v61e9(0x6275)

    Begin block 0x6275
    prev=[0x4bca], succ=[]
    =================================
    0x627b: RETURNPRIVATE v39farg2, v3a4

}

function 0x4fa(v4faarg0) private {
    Begin block 0x4fa
    prev=[], succ=[0x551, 0x3330x4fa]
    =================================
    0x4fb: v4fb(0x2) = CONST 
    0x4fd: v4fd = SLOAD v4fb(0x2)
    0x4fe: v4fe(0x0) = CONST 
    0x501: v501(0x1) = CONST 
    0x503: v503(0xa0) = CONST 
    0x505: v505(0x2) = CONST 
    0x507: v507(0x10000000000000000000000000000000000000000) = EXP v505(0x2), v503(0xa0)
    0x508: v508(0xffffffffffffffffffffffffffffffffffffffff) = SUB v507(0x10000000000000000000000000000000000000000), v501(0x1)
    0x509: v509 = AND v508(0xffffffffffffffffffffffffffffffffffffffff), v4fd
    0x50a: v50a(0x70a08231) = CONST 
    0x50f: v50f = ADDRESS 
    0x511: v511(0x40) = CONST 
    0x513: v513 = MLOAD v511(0x40)
    0x514: v514(0x20) = CONST 
    0x516: v516 = ADD v514(0x20), v513
    0x517: MSTORE v516, v4fe(0x0)
    0x518: v518(0x40) = CONST 
    0x51a: v51a = MLOAD v518(0x40)
    0x51b: v51b(0xe0) = CONST 
    0x51d: v51d(0x2) = CONST 
    0x51f: v51f(0x100000000000000000000000000000000000000000000000000000000) = EXP v51d(0x2), v51b(0xe0)
    0x520: v520(0xffffffff) = CONST 
    0x526: v526(0x70a08231) = AND v50a(0x70a08231), v520(0xffffffff)
    0x527: v527(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v526(0x70a08231), v51f(0x100000000000000000000000000000000000000000000000000000000)
    0x529: MSTORE v51a, v527(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x52a: v52a(0x1) = CONST 
    0x52c: v52c(0xa0) = CONST 
    0x52e: v52e(0x2) = CONST 
    0x530: v530(0x10000000000000000000000000000000000000000) = EXP v52e(0x2), v52c(0xa0)
    0x531: v531(0xffffffffffffffffffffffffffffffffffffffff) = SUB v530(0x10000000000000000000000000000000000000000), v52a(0x1)
    0x534: v534 = AND v50f, v531(0xffffffffffffffffffffffffffffffffffffffff)
    0x535: v535(0x4) = CONST 
    0x538: v538 = ADD v51a, v535(0x4)
    0x539: MSTORE v538, v534
    0x53a: v53a(0x24) = CONST 
    0x53c: v53c = ADD v53a(0x24), v51a
    0x53d: v53d(0x20) = CONST 
    0x53f: v53f(0x40) = CONST 
    0x541: v541 = MLOAD v53f(0x40)
    0x544: v544 = SUB v53c, v541
    0x546: v546(0x0) = CONST 
    0x54a: v54a = EXTCODESIZE v509
    0x54b: v54b = ISZERO v54a
    0x54c: v54c = ISZERO v54b
    0x54d: v54d(0x333) = CONST 
    0x550: JUMPI v54d(0x333), v54c

    Begin block 0x551
    prev=[0x4fa], succ=[]
    =================================
    0x551: v551(0x0) = CONST 
    0x554: REVERT v551(0x0), v551(0x0)

    Begin block 0x3330x4fa
    prev=[0x4fa], succ=[0x3440x4fa, 0x3400x4fa]
    =================================
    0x3340x4fa: v4fa334(0x2c6) = CONST 
    0x3370x4fa: v4fa337 = GAS 
    0x3380x4fa: v4fa338 = SUB v4fa337, v4fa334(0x2c6)
    0x3390x4fa: v4fa339 = CALL v4fa338, v509, v546(0x0), v541, v544, v541, v53d(0x20)
    0x33a0x4fa: v4fa33a = ISZERO v4fa339
    0x33b0x4fa: v4fa33b = ISZERO v4fa33a
    0x33c0x4fa: v4fa33c(0x344) = CONST 
    0x33f0x4fa: JUMPI v4fa33c(0x344), v4fa33b

    Begin block 0x3440x4fa
    prev=[0x3330x4fa], succ=[]
    =================================
    0x3480x4fa: v4fa348(0x40) = CONST 
    0x34a0x4fa: v4fa34a = MLOAD v4fa348(0x40)
    0x34c0x4fa: v4fa34c = MLOAD v4fa34a
    0x3510x4fa: RETURNPRIVATE v4faarg0, v4fa34c

    Begin block 0x3400x4fa
    prev=[0x3330x4fa], succ=[]
    =================================
    0x3400x4fa: v4fa340(0x0) = CONST 
    0x3430x4fa: REVERT v4fa340(0x0), v4fa340(0x0)

}

function 0x5b2(v5b2arg0) private {
    Begin block 0x5b2
    prev=[], succ=[0x5f8, 0x3330x5b2]
    =================================
    0x5b3: v5b3(0x1) = CONST 
    0x5b5: v5b5 = SLOAD v5b3(0x1)
    0x5b6: v5b6(0x0) = CONST 
    0x5b9: v5b9(0x1) = CONST 
    0x5bb: v5bb(0xa0) = CONST 
    0x5bd: v5bd(0x2) = CONST 
    0x5bf: v5bf(0x10000000000000000000000000000000000000000) = EXP v5bd(0x2), v5bb(0xa0)
    0x5c0: v5c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5bf(0x10000000000000000000000000000000000000000), v5b9(0x1)
    0x5c1: v5c1 = AND v5c0(0xffffffffffffffffffffffffffffffffffffffff), v5b5
    0x5c2: v5c2(0x98d5fdca) = CONST 
    0x5c8: v5c8(0x40) = CONST 
    0x5ca: v5ca = MLOAD v5c8(0x40)
    0x5cb: v5cb(0x20) = CONST 
    0x5cd: v5cd = ADD v5cb(0x20), v5ca
    0x5ce: MSTORE v5cd, v5b6(0x0)
    0x5cf: v5cf(0x40) = CONST 
    0x5d1: v5d1 = MLOAD v5cf(0x40)
    0x5d3: v5d3(0xffffffff) = CONST 
    0x5d8: v5d8(0x98d5fdca) = AND v5d3(0xffffffff), v5c2(0x98d5fdca)
    0x5d9: v5d9(0xe0) = CONST 
    0x5db: v5db(0x2) = CONST 
    0x5dd: v5dd(0x100000000000000000000000000000000000000000000000000000000) = EXP v5db(0x2), v5d9(0xe0)
    0x5de: v5de(0x98d5fdca00000000000000000000000000000000000000000000000000000000) = MUL v5dd(0x100000000000000000000000000000000000000000000000000000000), v5d8(0x98d5fdca)
    0x5e0: MSTORE v5d1, v5de(0x98d5fdca00000000000000000000000000000000000000000000000000000000)
    0x5e1: v5e1(0x4) = CONST 
    0x5e3: v5e3 = ADD v5e1(0x4), v5d1
    0x5e4: v5e4(0x20) = CONST 
    0x5e6: v5e6(0x40) = CONST 
    0x5e8: v5e8 = MLOAD v5e6(0x40)
    0x5eb: v5eb = SUB v5e3, v5e8
    0x5ed: v5ed(0x0) = CONST 
    0x5f1: v5f1 = EXTCODESIZE v5c1
    0x5f2: v5f2 = ISZERO v5f1
    0x5f3: v5f3 = ISZERO v5f2
    0x5f4: v5f4(0x333) = CONST 
    0x5f7: JUMPI v5f4(0x333), v5f3

    Begin block 0x5f8
    prev=[0x5b2], succ=[]
    =================================
    0x5f8: v5f8(0x0) = CONST 
    0x5fb: REVERT v5f8(0x0), v5f8(0x0)

    Begin block 0x3330x5b2
    prev=[0x5b2], succ=[0x3440x5b2, 0x3400x5b2]
    =================================
    0x3340x5b2: v5b2334(0x2c6) = CONST 
    0x3370x5b2: v5b2337 = GAS 
    0x3380x5b2: v5b2338 = SUB v5b2337, v5b2334(0x2c6)
    0x3390x5b2: v5b2339 = CALL v5b2338, v5c1, v5ed(0x0), v5e8, v5eb, v5e8, v5e4(0x20)
    0x33a0x5b2: v5b233a = ISZERO v5b2339
    0x33b0x5b2: v5b233b = ISZERO v5b233a
    0x33c0x5b2: v5b233c(0x344) = CONST 
    0x33f0x5b2: JUMPI v5b233c(0x344), v5b233b

    Begin block 0x3440x5b2
    prev=[0x3330x5b2], succ=[]
    =================================
    0x3480x5b2: v5b2348(0x40) = CONST 
    0x34a0x5b2: v5b234a = MLOAD v5b2348(0x40)
    0x34c0x5b2: v5b234c = MLOAD v5b234a
    0x3510x5b2: RETURNPRIVATE v5b2arg0, v5b234c

    Begin block 0x3400x5b2
    prev=[0x3330x5b2], succ=[]
    =================================
    0x3400x5b2: v5b2340(0x0) = CONST 
    0x3430x5b2: REVERT v5b2340(0x0), v5b2340(0x0)

}

function 0x5fc(v5fcarg0) private {
    Begin block 0x5fc
    prev=[], succ=[0x616, 0x61a]
    =================================
    0x5fd: v5fd(0x0) = CONST 
    0x600: v600 = SLOAD v5fd(0x0)
    0x603: v603 = CALLER 
    0x604: v604(0x1) = CONST 
    0x606: v606(0xa0) = CONST 
    0x608: v608(0x2) = CONST 
    0x60a: v60a(0x10000000000000000000000000000000000000000) = EXP v608(0x2), v606(0xa0)
    0x60b: v60b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v60a(0x10000000000000000000000000000000000000000), v604(0x1)
    0x60e: v60e = AND v60b(0xffffffffffffffffffffffffffffffffffffffff), v603
    0x610: v610 = AND v600, v60b(0xffffffffffffffffffffffffffffffffffffffff)
    0x611: v611 = EQ v610, v60e
    0x612: v612(0x61a) = CONST 
    0x615: JUMPI v612(0x61a), v611

    Begin block 0x616
    prev=[0x5fc], succ=[]
    =================================
    0x616: v616(0x0) = CONST 
    0x619: REVERT v616(0x0), v616(0x0)

    Begin block 0x61a
    prev=[0x5fc], succ=[0x66f, 0x673]
    =================================
    0x61b: v61b(0x2) = CONST 
    0x61d: v61d = SLOAD v61b(0x2)
    0x61e: v61e(0x1) = CONST 
    0x620: v620(0xa0) = CONST 
    0x622: v622(0x2) = CONST 
    0x624: v624(0x10000000000000000000000000000000000000000) = EXP v622(0x2), v620(0xa0)
    0x625: v625(0xffffffffffffffffffffffffffffffffffffffff) = SUB v624(0x10000000000000000000000000000000000000000), v61e(0x1)
    0x626: v626 = AND v625(0xffffffffffffffffffffffffffffffffffffffff), v61d
    0x627: v627(0x70a08231) = CONST 
    0x62c: v62c = ADDRESS 
    0x62d: v62d(0x0) = CONST 
    0x62f: v62f(0x40) = CONST 
    0x631: v631 = MLOAD v62f(0x40)
    0x632: v632(0x20) = CONST 
    0x634: v634 = ADD v632(0x20), v631
    0x635: MSTORE v634, v62d(0x0)
    0x636: v636(0x40) = CONST 
    0x638: v638 = MLOAD v636(0x40)
    0x639: v639(0xe0) = CONST 
    0x63b: v63b(0x2) = CONST 
    0x63d: v63d(0x100000000000000000000000000000000000000000000000000000000) = EXP v63b(0x2), v639(0xe0)
    0x63e: v63e(0xffffffff) = CONST 
    0x644: v644(0x70a08231) = AND v627(0x70a08231), v63e(0xffffffff)
    0x645: v645(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v644(0x70a08231), v63d(0x100000000000000000000000000000000000000000000000000000000)
    0x647: MSTORE v638, v645(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x648: v648(0x1) = CONST 
    0x64a: v64a(0xa0) = CONST 
    0x64c: v64c(0x2) = CONST 
    0x64e: v64e(0x10000000000000000000000000000000000000000) = EXP v64c(0x2), v64a(0xa0)
    0x64f: v64f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64e(0x10000000000000000000000000000000000000000), v648(0x1)
    0x652: v652 = AND v62c, v64f(0xffffffffffffffffffffffffffffffffffffffff)
    0x653: v653(0x4) = CONST 
    0x656: v656 = ADD v638, v653(0x4)
    0x657: MSTORE v656, v652
    0x658: v658(0x24) = CONST 
    0x65a: v65a = ADD v658(0x24), v638
    0x65b: v65b(0x20) = CONST 
    0x65d: v65d(0x40) = CONST 
    0x65f: v65f = MLOAD v65d(0x40)
    0x662: v662 = SUB v65a, v65f
    0x664: v664(0x0) = CONST 
    0x668: v668 = EXTCODESIZE v626
    0x669: v669 = ISZERO v668
    0x66a: v66a = ISZERO v669
    0x66b: v66b(0x673) = CONST 
    0x66e: JUMPI v66b(0x673), v66a

    Begin block 0x66f
    prev=[0x61a], succ=[]
    =================================
    0x66f: v66f(0x0) = CONST 
    0x672: REVERT v66f(0x0), v66f(0x0)

    Begin block 0x673
    prev=[0x61a], succ=[0x680, 0x684]
    =================================
    0x674: v674(0x2c6) = CONST 
    0x677: v677 = GAS 
    0x678: v678 = SUB v677, v674(0x2c6)
    0x679: v679 = CALL v678, v626, v664(0x0), v65f, v662, v65f, v65b(0x20)
    0x67a: v67a = ISZERO v679
    0x67b: v67b = ISZERO v67a
    0x67c: v67c(0x684) = CONST 
    0x67f: JUMPI v67c(0x684), v67b

    Begin block 0x680
    prev=[0x673], succ=[]
    =================================
    0x680: v680(0x0) = CONST 
    0x683: REVERT v680(0x0), v680(0x0)

    Begin block 0x684
    prev=[0x673], succ=[0x6d5, 0x6d9]
    =================================
    0x688: v688(0x40) = CONST 
    0x68a: v68a = MLOAD v688(0x40)
    0x68c: v68c = MLOAD v68a
    0x68d: v68d(0x2) = CONST 
    0x68f: v68f = SLOAD v68d(0x2)
    0x693: v693(0x1) = CONST 
    0x695: v695(0xa0) = CONST 
    0x697: v697(0x2) = CONST 
    0x699: v699(0x10000000000000000000000000000000000000000) = EXP v697(0x2), v695(0xa0)
    0x69a: v69a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v699(0x10000000000000000000000000000000000000000), v693(0x1)
    0x69b: v69b = AND v69a(0xffffffffffffffffffffffffffffffffffffffff), v68f
    0x69e: v69e(0x42966c68) = CONST 
    0x6a4: v6a4(0x40) = CONST 
    0x6a6: v6a6 = MLOAD v6a4(0x40)
    0x6a7: v6a7(0xe0) = CONST 
    0x6a9: v6a9(0x2) = CONST 
    0x6ab: v6ab(0x100000000000000000000000000000000000000000000000000000000) = EXP v6a9(0x2), v6a7(0xe0)
    0x6ac: v6ac(0xffffffff) = CONST 
    0x6b2: v6b2(0x42966c68) = AND v69e(0x42966c68), v6ac(0xffffffff)
    0x6b3: v6b3(0x42966c6800000000000000000000000000000000000000000000000000000000) = MUL v6b2(0x42966c68), v6ab(0x100000000000000000000000000000000000000000000000000000000)
    0x6b5: MSTORE v6a6, v6b3(0x42966c6800000000000000000000000000000000000000000000000000000000)
    0x6b6: v6b6(0x4) = CONST 
    0x6b9: v6b9 = ADD v6a6, v6b6(0x4)
    0x6bd: MSTORE v6b9, v68c
    0x6be: v6be(0x24) = CONST 
    0x6c0: v6c0 = ADD v6be(0x24), v6a6
    0x6c1: v6c1(0x0) = CONST 
    0x6c3: v6c3(0x40) = CONST 
    0x6c5: v6c5 = MLOAD v6c3(0x40)
    0x6c8: v6c8 = SUB v6c0, v6c5
    0x6ca: v6ca(0x0) = CONST 
    0x6ce: v6ce = EXTCODESIZE v69b
    0x6cf: v6cf = ISZERO v6ce
    0x6d0: v6d0 = ISZERO v6cf
    0x6d1: v6d1(0x6d9) = CONST 
    0x6d4: JUMPI v6d1(0x6d9), v6d0

    Begin block 0x6d5
    prev=[0x684], succ=[]
    =================================
    0x6d5: v6d5(0x0) = CONST 
    0x6d8: REVERT v6d5(0x0), v6d5(0x0)

    Begin block 0x6d9
    prev=[0x684], succ=[0x6e6, 0x6ea]
    =================================
    0x6da: v6da(0x2c6) = CONST 
    0x6dd: v6dd = GAS 
    0x6de: v6de = SUB v6dd, v6da(0x2c6)
    0x6df: v6df = CALL v6de, v69b, v6ca(0x0), v6c5, v6c8, v6c5, v6c1(0x0)
    0x6e0: v6e0 = ISZERO v6df
    0x6e1: v6e1 = ISZERO v6e0
    0x6e2: v6e2(0x6ea) = CONST 
    0x6e5: JUMPI v6e2(0x6ea), v6e1

    Begin block 0x6e6
    prev=[0x6d9], succ=[]
    =================================
    0x6e6: v6e6(0x0) = CONST 
    0x6e9: REVERT v6e6(0x0), v6e6(0x0)

    Begin block 0x6ea
    prev=[0x6d9], succ=[]
    =================================
    0x6f2: RETURNPRIVATE v5fcarg0, v68c

}

function fallback()() public {
    Begin block 0x8a
    prev=[], succ=[0x97]
    =================================
    0x8b: v8b(0x0) = CONST 
    0x8d: v8d(0xbb) = CONST 
    0x90: v90(0x97) = CONST 
    0x93: v93(0x2e9) = CONST 
    0x96: v96_0 = CALLPRIVATE v93(0x2e9), v90(0x97)

    Begin block 0x97
    prev=[0x8a], succ=[0xaf]
    =================================
    0x98: v98(0xaf) = CONST 
    0x9b: v9b = CALLVALUE 
    0x9c: v9c(0xde0b6b3a7640000) = CONST 
    0xa5: va5(0xffffffff) = CONST 
    0xaa: vaa(0x352) = CONST 
    0xad: vad(0x352) = AND vaa(0x352), va5(0xffffffff)
    0xae: vae_0 = CALLPRIVATE vad(0x352), v9c(0xde0b6b3a7640000), v9b, v98(0xaf)

    Begin block 0xaf
    prev=[0x97], succ=[0x388]
    =================================
    0xb1: vb1(0xffffffff) = CONST 
    0xb6: vb6(0x388) = CONST 
    0xb9: vb9(0x388) = AND vb6(0x388), vb1(0xffffffff)
    0xba: JUMP vb9(0x388)

    Begin block 0x388
    prev=[0xaf], succ=[0x395, 0x396]
    =================================
    0x389: v389(0x0) = CONST 
    0x38f: v38f = ISZERO v96_0
    0x390: v390 = ISZERO v38f
    0x391: v391(0x396) = CONST 
    0x394: JUMPI v391(0x396), v390

    Begin block 0x395
    prev=[0x388], succ=[]
    =================================
    0x395: THROW 

    Begin block 0x396
    prev=[0x388], succ=[0xbb]
    =================================
    0x397: v397 = DIV vae_0, v96_0
    0x39e: JUMP v8d(0xbb)

    Begin block 0xbb
    prev=[0x396], succ=[0x115, 0x119]
    =================================
    0xbc: vbc(0x2) = CONST 
    0xbe: vbe = SLOAD vbc(0x2)
    0xc4: vc4(0x1) = CONST 
    0xc6: vc6(0xa0) = CONST 
    0xc8: vc8(0x2) = CONST 
    0xca: vca(0x10000000000000000000000000000000000000000) = EXP vc8(0x2), vc6(0xa0)
    0xcb: vcb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca(0x10000000000000000000000000000000000000000), vc4(0x1)
    0xcc: vcc = AND vcb(0xffffffffffffffffffffffffffffffffffffffff), vbe
    0xcd: vcd(0x70a08231) = CONST 
    0xd2: vd2 = ADDRESS 
    0xd3: vd3(0x0) = CONST 
    0xd5: vd5(0x40) = CONST 
    0xd7: vd7 = MLOAD vd5(0x40)
    0xd8: vd8(0x20) = CONST 
    0xda: vda = ADD vd8(0x20), vd7
    0xdb: MSTORE vda, vd3(0x0)
    0xdc: vdc(0x40) = CONST 
    0xde: vde = MLOAD vdc(0x40)
    0xdf: vdf(0xe0) = CONST 
    0xe1: ve1(0x2) = CONST 
    0xe3: ve3(0x100000000000000000000000000000000000000000000000000000000) = EXP ve1(0x2), vdf(0xe0)
    0xe4: ve4(0xffffffff) = CONST 
    0xea: vea(0x70a08231) = AND vcd(0x70a08231), ve4(0xffffffff)
    0xeb: veb(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vea(0x70a08231), ve3(0x100000000000000000000000000000000000000000000000000000000)
    0xed: MSTORE vde, veb(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xee: vee(0x1) = CONST 
    0xf0: vf0(0xa0) = CONST 
    0xf2: vf2(0x2) = CONST 
    0xf4: vf4(0x10000000000000000000000000000000000000000) = EXP vf2(0x2), vf0(0xa0)
    0xf5: vf5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf4(0x10000000000000000000000000000000000000000), vee(0x1)
    0xf8: vf8 = AND vd2, vf5(0xffffffffffffffffffffffffffffffffffffffff)
    0xf9: vf9(0x4) = CONST 
    0xfc: vfc = ADD vde, vf9(0x4)
    0xfd: MSTORE vfc, vf8
    0xfe: vfe(0x24) = CONST 
    0x100: v100 = ADD vfe(0x24), vde
    0x101: v101(0x20) = CONST 
    0x103: v103(0x40) = CONST 
    0x105: v105 = MLOAD v103(0x40)
    0x108: v108 = SUB v100, v105
    0x10a: v10a(0x0) = CONST 
    0x10e: v10e = EXTCODESIZE vcc
    0x10f: v10f = ISZERO v10e
    0x110: v110 = ISZERO v10f
    0x111: v111(0x119) = CONST 
    0x114: JUMPI v111(0x119), v110

    Begin block 0x115
    prev=[0xbb], succ=[]
    =================================
    0x115: v115(0x0) = CONST 
    0x118: REVERT v115(0x0), v115(0x0)

    Begin block 0x119
    prev=[0xbb], succ=[0x126, 0x12a]
    =================================
    0x11a: v11a(0x2c6) = CONST 
    0x11d: v11d = GAS 
    0x11e: v11e = SUB v11d, v11a(0x2c6)
    0x11f: v11f = CALL v11e, vcc, v10a(0x0), v105, v108, v105, v101(0x20)
    0x120: v120 = ISZERO v11f
    0x121: v121 = ISZERO v120
    0x122: v122(0x12a) = CONST 
    0x125: JUMPI v122(0x12a), v121

    Begin block 0x126
    prev=[0x119], succ=[]
    =================================
    0x126: v126(0x0) = CONST 
    0x129: REVERT v126(0x0), v126(0x0)

    Begin block 0x12a
    prev=[0x119], succ=[0x13c, 0x13d]
    =================================
    0x12e: v12e(0x40) = CONST 
    0x130: v130 = MLOAD v12e(0x40)
    0x132: v132 = MLOAD v130
    0x135: v135 = GT v132, v397
    0x136: v136 = ISZERO v135
    0x137: v137 = ISZERO v136
    0x138: v138(0x13d) = CONST 
    0x13b: JUMPI v138(0x13d), v137

    Begin block 0x13c
    prev=[0x12a], succ=[]
    =================================
    0x13c: THROW 

    Begin block 0x13d
    prev=[0x12a], succ=[0x198, 0x19c]
    =================================
    0x13e: v13e(0x2) = CONST 
    0x140: v140 = SLOAD v13e(0x2)
    0x141: v141(0x1) = CONST 
    0x143: v143(0xa0) = CONST 
    0x145: v145(0x2) = CONST 
    0x147: v147(0x10000000000000000000000000000000000000000) = EXP v145(0x2), v143(0xa0)
    0x148: v148(0xffffffffffffffffffffffffffffffffffffffff) = SUB v147(0x10000000000000000000000000000000000000000), v141(0x1)
    0x149: v149 = AND v148(0xffffffffffffffffffffffffffffffffffffffff), v140
    0x14a: v14a(0xa9059cbb) = CONST 
    0x14f: v14f = CALLER 
    0x151: v151(0x0) = CONST 
    0x153: v153(0x40) = CONST 
    0x155: v155 = MLOAD v153(0x40)
    0x156: v156(0x20) = CONST 
    0x158: v158 = ADD v156(0x20), v155
    0x159: MSTORE v158, v151(0x0)
    0x15a: v15a(0x40) = CONST 
    0x15c: v15c = MLOAD v15a(0x40)
    0x15d: v15d(0xe0) = CONST 
    0x15f: v15f(0x2) = CONST 
    0x161: v161(0x100000000000000000000000000000000000000000000000000000000) = EXP v15f(0x2), v15d(0xe0)
    0x162: v162(0xffffffff) = CONST 
    0x168: v168(0xa9059cbb) = AND v14a(0xa9059cbb), v162(0xffffffff)
    0x169: v169(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v168(0xa9059cbb), v161(0x100000000000000000000000000000000000000000000000000000000)
    0x16b: MSTORE v15c, v169(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x16c: v16c(0x1) = CONST 
    0x16e: v16e(0xa0) = CONST 
    0x170: v170(0x2) = CONST 
    0x172: v172(0x10000000000000000000000000000000000000000) = EXP v170(0x2), v16e(0xa0)
    0x173: v173(0xffffffffffffffffffffffffffffffffffffffff) = SUB v172(0x10000000000000000000000000000000000000000), v16c(0x1)
    0x176: v176 = AND v14f, v173(0xffffffffffffffffffffffffffffffffffffffff)
    0x177: v177(0x4) = CONST 
    0x17a: v17a = ADD v15c, v177(0x4)
    0x17b: MSTORE v17a, v176
    0x17c: v17c(0x24) = CONST 
    0x17f: v17f = ADD v15c, v17c(0x24)
    0x180: MSTORE v17f, v397
    0x181: v181(0x44) = CONST 
    0x183: v183 = ADD v181(0x44), v15c
    0x184: v184(0x20) = CONST 
    0x186: v186(0x40) = CONST 
    0x188: v188 = MLOAD v186(0x40)
    0x18b: v18b = SUB v183, v188
    0x18d: v18d(0x0) = CONST 
    0x191: v191 = EXTCODESIZE v149
    0x192: v192 = ISZERO v191
    0x193: v193 = ISZERO v192
    0x194: v194(0x19c) = CONST 
    0x197: JUMPI v194(0x19c), v193

    Begin block 0x198
    prev=[0x13d], succ=[]
    =================================
    0x198: v198(0x0) = CONST 
    0x19b: REVERT v198(0x0), v198(0x0)

    Begin block 0x19c
    prev=[0x13d], succ=[0x1a9, 0x1ad]
    =================================
    0x19d: v19d(0x2c6) = CONST 
    0x1a0: v1a0 = GAS 
    0x1a1: v1a1 = SUB v1a0, v19d(0x2c6)
    0x1a2: v1a2 = CALL v1a1, v149, v18d(0x0), v188, v18b, v188, v184(0x20)
    0x1a3: v1a3 = ISZERO v1a2
    0x1a4: v1a4 = ISZERO v1a3
    0x1a5: v1a5(0x1ad) = CONST 
    0x1a8: JUMPI v1a5(0x1ad), v1a4

    Begin block 0x1a9
    prev=[0x19c], succ=[]
    =================================
    0x1a9: v1a9(0x0) = CONST 
    0x1ac: REVERT v1a9(0x0), v1a9(0x0)

    Begin block 0x1ad
    prev=[0x19c], succ=[0x1ca]
    =================================
    0x1b1: v1b1(0x40) = CONST 
    0x1b3: v1b3 = MLOAD v1b1(0x40)
    0x1b5: v1b5 = MLOAD v1b3
    0x1b8: v1b8(0x3) = CONST 
    0x1ba: v1ba = SLOAD v1b8(0x3)
    0x1bb: v1bb(0x1ca) = CONST 
    0x1bf: v1bf = CALLVALUE 
    0x1c0: v1c0(0xffffffff) = CONST 
    0x1c5: v1c5(0x39f) = CONST 
    0x1c8: v1c8(0x39f) = AND v1c5(0x39f), v1c0(0xffffffff)
    0x1c9: v1c9_0 = CALLPRIVATE v1c8(0x39f), v1bf, v1ba, v1bb(0x1ca)

    Begin block 0x1ca
    prev=[0x1ad], succ=[]
    =================================
    0x1cb: v1cb(0x3) = CONST 
    0x1cd: SSTORE v1cb(0x3), v1c9_0
    0x1cf: STOP 

}

