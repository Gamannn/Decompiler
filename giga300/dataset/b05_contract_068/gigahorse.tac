// ---- Gigahorse recovered facts ----
// Contract: b05_contract_068
// Public functions (9):
//   buyTokens()  [0xd0febe4c]
//   calculateTokenBuy(uint256,uint256)  [0x8ebb5aee]
//   calculateTokenBuySimple(uint256)  [0xf49e8135]
//   calculateTokenSell(uint256)  [0x93d5825e]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getTokenBalance()  [0x82b2e257]
//   receiveApproval(address,uint256,address,bytes)  [0x8f4ffcb1]
// Storage (4 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
// Access-guarded functions (1):
//   receiveApproval(address,uint256,address,bytes) guarded by stor0x2_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x11256]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x6856: v6856(0x11256) = CONST 
    0x6876: JUMPI v6856(0x11256), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xc256]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x12065fe0) = CONST 
    0x3b: v3b = EQ v34, v35(0x12065fe0)
    0x7256: v7256(0xc256) = CONST 
    0x7276: JUMPI v7256(0xc256), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0xcc56]
    =================================
    0x41: v41(0x229824c4) = CONST 
    0x46: v46 = EQ v41(0x229824c4), v34
    0x7c56: v7c56(0xcc56) = CONST 
    0x7c76: JUMPI v7c56(0xcc56), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xd656]
    =================================
    0x4c: v4c(0x82b2e257) = CONST 
    0x51: v51 = EQ v4c(0x82b2e257), v34
    0x8656: v8656(0xd656) = CONST 
    0x8676: JUMPI v8656(0xd656), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xe056]
    =================================
    0x57: v57(0x8ebb5aee) = CONST 
    0x5c: v5c = EQ v57(0x8ebb5aee), v34
    0x9056: v9056(0xe056) = CONST 
    0x9076: JUMPI v9056(0xe056), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0xea56]
    =================================
    0x62: v62(0x8f4ffcb1) = CONST 
    0x67: v67 = EQ v62(0x8f4ffcb1), v34
    0x9a56: v9a56(0xea56) = CONST 
    0x9a76: JUMPI v9a56(0xea56), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0xf456]
    =================================
    0x6d: v6d(0x93d5825e) = CONST 
    0x72: v72 = EQ v6d(0x93d5825e), v34
    0xa456: va456(0xf456) = CONST 
    0xa476: JUMPI va456(0xf456), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0xfe56]
    =================================
    0x78: v78(0xd0febe4c) = CONST 
    0x7d: v7d = EQ v78(0xd0febe4c), v34
    0xae56: vae56(0xfe56) = CONST 
    0xae76: JUMPI vae56(0xfe56), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x10856]
    =================================
    0x83: v83(0xf49e8135) = CONST 
    0x88: v88 = EQ v83(0xf49e8135), v34
    0xb856: vb856(0x10856) = CONST 
    0xb876: JUMPI vb856(0x10856), v88

    Begin block 0x8d
    prev=[0x82], succ=[]
    =================================
    0x8e: STOP 

    Begin block 0x10856
    prev=[0x82], succ=[]
    =================================
    0x10876: v10876(0x194) = CONST 
    0x10896: CALLPRIVATE v10876(0x194)

    Begin block 0xfe56
    prev=[0x77], succ=[]
    =================================
    0xfe76: vfe76(0x18c) = CONST 
    0xfe96: CALLPRIVATE vfe76(0x18c)

    Begin block 0xf456
    prev=[0x6c], succ=[]
    =================================
    0xf476: vf476(0x174) = CONST 
    0xf496: CALLPRIVATE vf476(0x174)

    Begin block 0xea56
    prev=[0x61], succ=[]
    =================================
    0xea76: vea76(0x104) = CONST 
    0xea96: CALLPRIVATE vea76(0x104)

    Begin block 0xe056
    prev=[0x56], succ=[]
    =================================
    0xe076: ve076(0xe9) = CONST 
    0xe096: CALLPRIVATE ve076(0xe9)

    Begin block 0xd656
    prev=[0x4b], succ=[]
    =================================
    0xd676: vd676(0xd4) = CONST 
    0xd696: CALLPRIVATE vd676(0xd4)

    Begin block 0xcc56
    prev=[0x40], succ=[]
    =================================
    0xcc76: vcc76(0xb6) = CONST 
    0xcc96: CALLPRIVATE vcc76(0xb6)

    Begin block 0xc256
    prev=[0xd], succ=[]
    =================================
    0xc276: vc276(0x8f) = CONST 
    0xc296: CALLPRIVATE vc276(0x8f)

    Begin block 0x11256
    prev=[0x0], succ=[]
    =================================
    0x11276: v11276(0x2028) = CONST 
    0x11296: CALLPRIVATE v11276(0x2028)

}

function receiveApproval(address,uint256,address,bytes)() public {
    Begin block 0x104
    prev=[], succ=[0x10c, 0x110]
    =================================
    0x105: v105 = CALLVALUE 
    0x107: v107 = ISZERO v105
    0x108: v108(0x110) = CONST 
    0x10b: JUMPI v108(0x110), v107

    Begin block 0x10c
    prev=[0x104], succ=[]
    =================================
    0x10c: v10c(0x0) = CONST 
    0x10f: REVERT v10c(0x0), v10c(0x0)

    Begin block 0x110
    prev=[0x104], succ=[0x339]
    =================================
    0x112: v112(0x40) = CONST 
    0x115: v115 = MLOAD v112(0x40)
    0x116: v116(0x20) = CONST 
    0x118: v118(0x1f) = CONST 
    0x11a: v11a(0x64) = CONST 
    0x11c: v11c = CALLDATALOAD v11a(0x64)
    0x11d: v11d(0x4) = CONST 
    0x121: v121 = ADD v11d(0x4), v11c
    0x122: v122 = CALLDATALOAD v121
    0x125: v125 = ADD v122, v118(0x1f)
    0x128: v128 = DIV v125, v116(0x20)
    0x12a: v12a = MUL v116(0x20), v128
    0x12c: v12c = ADD v115, v12a
    0x12e: v12e = ADD v116(0x20), v12c
    0x131: MSTORE v112(0x40), v12e
    0x134: MSTORE v115, v122
    0x135: v135(0x210d) = CONST 
    0x139: v139(0x1) = CONST 
    0x13b: v13b(0xa0) = CONST 
    0x13d: v13d(0x2) = CONST 
    0x13f: v13f(0x10000000000000000000000000000000000000000) = EXP v13d(0x2), v13b(0xa0)
    0x140: v140(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13f(0x10000000000000000000000000000000000000000), v139(0x1)
    0x142: v142 = CALLDATALOAD v11d(0x4)
    0x144: v144 = AND v140(0xffffffffffffffffffffffffffffffffffffffff), v142
    0x146: v146(0x24) = CONST 
    0x149: v149 = CALLDATALOAD v146(0x24)
    0x14b: v14b(0x44) = CONST 
    0x14d: v14d = CALLDATALOAD v14b(0x44)
    0x150: v150 = AND v140(0xffffffffffffffffffffffffffffffffffffffff), v14d
    0x152: v152 = CALLDATASIZE 
    0x154: v154(0x84) = CONST 
    0x158: v158 = ADD v146(0x24), v11c
    0x15d: v15d = ADD v115, v116(0x20)
    0x163: CALLDATACOPY v15d, v158, v122
    0x168: v168(0x339) = CONST 
    0x173: JUMP v168(0x339)

    Begin block 0x339
    prev=[0x110], succ=[0x394, 0x398]
    =================================
    0x33a: v33a(0x3) = CONST 
    0x33c: v33c = SLOAD v33a(0x3)
    0x33d: v33d(0x40) = CONST 
    0x340: v340 = MLOAD v33d(0x40)
    0x341: v341(0x186601ca00000000000000000000000000000000000000000000000000000000) = CONST 
    0x363: MSTORE v340, v341(0x186601ca00000000000000000000000000000000000000000000000000000000)
    0x365: v365 = MLOAD v33d(0x40)
    0x366: v366(0x0) = CONST 
    0x369: v369(0x1) = CONST 
    0x36b: v36b(0xa0) = CONST 
    0x36d: v36d(0x2) = CONST 
    0x36f: v36f(0x10000000000000000000000000000000000000000) = EXP v36d(0x2), v36b(0xa0)
    0x370: v370(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36f(0x10000000000000000000000000000000000000000), v369(0x1)
    0x371: v371 = AND v370(0xffffffffffffffffffffffffffffffffffffffff), v33c
    0x373: v373(0x186601ca) = CONST 
    0x379: v379(0x4) = CONST 
    0x37d: v37d = ADD v340, v379(0x4)
    0x37f: v37f(0x20) = CONST 
    0x386: v386 = SUB v340, v365
    0x387: v387 = ADD v386, v379(0x4)
    0x38c: v38c = EXTCODESIZE v371
    0x38d: v38d = ISZERO v38c
    0x38f: v38f = ISZERO v38d
    0x390: v390(0x398) = CONST 
    0x393: JUMPI v390(0x398), v38f

    Begin block 0x394
    prev=[0x339], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x397: REVERT v394(0x0), v394(0x0)

    Begin block 0x398
    prev=[0x339], succ=[0x3a3, 0x3ac]
    =================================
    0x39a: v39a = GAS 
    0x39b: v39b = CALL v39a, v371, v366(0x0), v365, v387, v365, v37f(0x20)
    0x39c: v39c = ISZERO v39b
    0x39e: v39e = ISZERO v39c
    0x39f: v39f(0x3ac) = CONST 
    0x3a2: JUMPI v39f(0x3ac), v39e

    Begin block 0x3a3
    prev=[0x398], succ=[]
    =================================
    0x3a3: v3a3 = RETURNDATASIZE 
    0x3a4: v3a4(0x0) = CONST 
    0x3a7: RETURNDATACOPY v3a4(0x0), v3a4(0x0), v3a3
    0x3a8: v3a8 = RETURNDATASIZE 
    0x3a9: v3a9(0x0) = CONST 
    0x3ab: REVERT v3a9(0x0), v3a8

    Begin block 0x3ac
    prev=[0x398], succ=[0x3be, 0x3c2]
    =================================
    0x3b1: v3b1(0x40) = CONST 
    0x3b3: v3b3 = MLOAD v3b1(0x40)
    0x3b4: v3b4 = RETURNDATASIZE 
    0x3b5: v3b5(0x20) = CONST 
    0x3b8: v3b8 = LT v3b4, v3b5(0x20)
    0x3b9: v3b9 = ISZERO v3b8
    0x3ba: v3ba(0x3c2) = CONST 
    0x3bd: JUMPI v3ba(0x3c2), v3b9

    Begin block 0x3be
    prev=[0x3ac], succ=[]
    =================================
    0x3be: v3be(0x0) = CONST 
    0x3c1: REVERT v3be(0x0), v3be(0x0)

    Begin block 0x3c2
    prev=[0x3ac], succ=[0x3cb, 0x3cf]
    =================================
    0x3c4: v3c4 = MLOAD v3b3
    0x3c5: v3c5 = ISZERO v3c4
    0x3c6: v3c6 = ISZERO v3c5
    0x3c7: v3c7(0x3cf) = CONST 
    0x3ca: JUMPI v3c7(0x3cf), v3c6

    Begin block 0x3cb
    prev=[0x3c2], succ=[]
    =================================
    0x3cb: v3cb(0x0) = CONST 
    0x3ce: REVERT v3cb(0x0), v3cb(0x0)

    Begin block 0x3cf
    prev=[0x3c2], succ=[0x3e2, 0x3e6]
    =================================
    0x3d0: v3d0(0x2) = CONST 
    0x3d2: v3d2 = SLOAD v3d0(0x2)
    0x3d3: v3d3(0x1) = CONST 
    0x3d5: v3d5(0xa0) = CONST 
    0x3d7: v3d7(0x2) = CONST 
    0x3d9: v3d9(0x10000000000000000000000000000000000000000) = EXP v3d7(0x2), v3d5(0xa0)
    0x3da: v3da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d9(0x10000000000000000000000000000000000000000), v3d3(0x1)
    0x3db: v3db = AND v3da(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x3dc: v3dc = CALLER 
    0x3dd: v3dd = EQ v3dc, v3db
    0x3de: v3de(0x3e6) = CONST 
    0x3e1: JUMPI v3de(0x3e6), v3dd

    Begin block 0x3e2
    prev=[0x3cf], succ=[]
    =================================
    0x3e2: v3e2(0x0) = CONST 
    0x3e5: REVERT v3e2(0x0), v3e2(0x0)

    Begin block 0x3e6
    prev=[0x3cf], succ=[0x3ef]
    =================================
    0x3e7: v3e7(0x3ef) = CONST 
    0x3eb: v3eb(0x513) = CONST 
    0x3ee: v3ee_0 = CALLPRIVATE v3eb(0x513), v149, v3e7(0x3ef)

    Begin block 0x3ef
    prev=[0x3e6], succ=[0x462, 0x466]
    =================================
    0x3f0: v3f0(0x3) = CONST 
    0x3f2: v3f2 = SLOAD v3f0(0x3)
    0x3f3: v3f3(0x40) = CONST 
    0x3f6: v3f6 = MLOAD v3f3(0x40)
    0x3f7: v3f7(0x23b872dd00000000000000000000000000000000000000000000000000000000) = CONST 
    0x419: MSTORE v3f6, v3f7(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x41a: v41a(0x1) = CONST 
    0x41c: v41c(0xa0) = CONST 
    0x41e: v41e(0x2) = CONST 
    0x420: v420(0x10000000000000000000000000000000000000000) = EXP v41e(0x2), v41c(0xa0)
    0x421: v421(0xffffffffffffffffffffffffffffffffffffffff) = SUB v420(0x10000000000000000000000000000000000000000), v41a(0x1)
    0x424: v424 = AND v421(0xffffffffffffffffffffffffffffffffffffffff), v144
    0x425: v425(0x4) = CONST 
    0x428: v428 = ADD v3f6, v425(0x4)
    0x429: MSTORE v428, v424
    0x42a: v42a = ADDRESS 
    0x42b: v42b(0x24) = CONST 
    0x42e: v42e = ADD v3f6, v42b(0x24)
    0x42f: MSTORE v42e, v42a
    0x430: v430(0x44) = CONST 
    0x433: v433 = ADD v3f6, v430(0x44)
    0x436: MSTORE v433, v149
    0x438: v438 = MLOAD v3f3(0x40)
    0x43d: v43d = AND v3f2, v421(0xffffffffffffffffffffffffffffffffffffffff)
    0x43f: v43f(0x23b872dd) = CONST 
    0x445: v445(0x64) = CONST 
    0x449: v449 = ADD v3f6, v445(0x64)
    0x44b: v44b(0x20) = CONST 
    0x453: v453 = SUB v3f6, v438
    0x454: v454 = ADD v453, v445(0x64)
    0x456: v456(0x0) = CONST 
    0x45a: v45a = EXTCODESIZE v43d
    0x45b: v45b = ISZERO v45a
    0x45d: v45d = ISZERO v45b
    0x45e: v45e(0x466) = CONST 
    0x461: JUMPI v45e(0x466), v45d

    Begin block 0x462
    prev=[0x3ef], succ=[]
    =================================
    0x462: v462(0x0) = CONST 
    0x465: REVERT v462(0x0), v462(0x0)

    Begin block 0x466
    prev=[0x3ef], succ=[0x471, 0x47a]
    =================================
    0x468: v468 = GAS 
    0x469: v469 = CALL v468, v43d, v456(0x0), v438, v454, v438, v44b(0x20)
    0x46a: v46a = ISZERO v469
    0x46c: v46c = ISZERO v46a
    0x46d: v46d(0x47a) = CONST 
    0x470: JUMPI v46d(0x47a), v46c

    Begin block 0x471
    prev=[0x466], succ=[]
    =================================
    0x471: v471 = RETURNDATASIZE 
    0x472: v472(0x0) = CONST 
    0x475: RETURNDATACOPY v472(0x0), v472(0x0), v471
    0x476: v476 = RETURNDATASIZE 
    0x477: v477(0x0) = CONST 
    0x479: REVERT v477(0x0), v476

    Begin block 0x47a
    prev=[0x466], succ=[0x48c, 0x490]
    =================================
    0x47f: v47f(0x40) = CONST 
    0x481: v481 = MLOAD v47f(0x40)
    0x482: v482 = RETURNDATASIZE 
    0x483: v483(0x20) = CONST 
    0x486: v486 = LT v482, v483(0x20)
    0x487: v487 = ISZERO v486
    0x488: v488(0x490) = CONST 
    0x48b: JUMPI v488(0x490), v487

    Begin block 0x48c
    prev=[0x47a], succ=[]
    =================================
    0x48c: v48c(0x0) = CONST 
    0x48f: REVERT v48c(0x0), v48c(0x0)

    Begin block 0x490
    prev=[0x47a], succ=[0x4bf, 0x4c8]
    =================================
    0x493: v493(0x40) = CONST 
    0x495: v495 = MLOAD v493(0x40)
    0x496: v496(0x1) = CONST 
    0x498: v498(0xa0) = CONST 
    0x49a: v49a(0x2) = CONST 
    0x49c: v49c(0x10000000000000000000000000000000000000000) = EXP v49a(0x2), v498(0xa0)
    0x49d: v49d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49c(0x10000000000000000000000000000000000000000), v496(0x1)
    0x49f: v49f = AND v144, v49d(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a2: v4a2 = ISZERO v3ee_0
    0x4a3: v4a3(0x8fc) = CONST 
    0x4a6: v4a6 = MUL v4a3(0x8fc), v4a2
    0x4aa: v4aa(0x0) = CONST 
    0x4b2: v4b2 = CALL v4a6, v49f, v3ee_0, v495, v4aa(0x0), v495, v4aa(0x0)
    0x4b8: v4b8 = ISZERO v4b2
    0x4ba: v4ba = ISZERO v4b8
    0x4bb: v4bb(0x4c8) = CONST 
    0x4be: JUMPI v4bb(0x4c8), v4ba

    Begin block 0x4bf
    prev=[0x490], succ=[]
    =================================
    0x4bf: v4bf = RETURNDATASIZE 
    0x4c0: v4c0(0x0) = CONST 
    0x4c3: RETURNDATACOPY v4c0(0x0), v4c0(0x0), v4bf
    0x4c4: v4c4 = RETURNDATASIZE 
    0x4c5: v4c5(0x0) = CONST 
    0x4c7: REVERT v4c5(0x0), v4c4

    Begin block 0x4c8
    prev=[0x490], succ=[0x210d]
    =================================
    0x4ca: v4ca(0x40) = CONST 
    0x4cd: v4cd = MLOAD v4ca(0x40)
    0x4d0: MSTORE v4cd, v149
    0x4d1: v4d1(0x20) = CONST 
    0x4d4: v4d4 = ADD v4cd, v4d1(0x20)
    0x4d7: MSTORE v4d4, v3ee_0
    0x4d9: v4d9 = MLOAD v4ca(0x40)
    0x4da: v4da(0x1) = CONST 
    0x4dc: v4dc(0xa0) = CONST 
    0x4de: v4de(0x2) = CONST 
    0x4e0: v4e0(0x10000000000000000000000000000000000000000) = EXP v4de(0x2), v4dc(0xa0)
    0x4e1: v4e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e0(0x10000000000000000000000000000000000000000), v4da(0x1)
    0x4e3: v4e3 = AND v144, v4e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e5: v4e5(0xd5d5539761850188fc637cfad56e1a6ceae162789c9d022ad7384c5de589e55b) = CONST 
    0x509: v509 = SUB v4cd, v4d9
    0x50a: v50a = ADD v509, v4ca(0x40)
    0x50c: LOG2 v4d9, v50a, v4e5(0xd5d5539761850188fc637cfad56e1a6ceae162789c9d022ad7384c5de589e55b), v4e3
    0x512: JUMP v135(0x210d)

    Begin block 0x210d
    prev=[0x4c8], succ=[]
    =================================
    0x210e: STOP 

}

function calculateTokenSell(uint256)() public {
    Begin block 0x174
    prev=[], succ=[0x17c, 0x180]
    =================================
    0x175: v175 = CALLVALUE 
    0x177: v177 = ISZERO v175
    0x178: v178(0x180) = CONST 
    0x17b: JUMPI v178(0x180), v177

    Begin block 0x17c
    prev=[0x174], succ=[]
    =================================
    0x17c: v17c(0x0) = CONST 
    0x17f: REVERT v17c(0x0), v17c(0x0)

    Begin block 0x180
    prev=[0x174], succ=[0x212e]
    =================================
    0x182: v182(0x212e) = CONST 
    0x185: v185(0x4) = CONST 
    0x187: v187 = CALLDATALOAD v185(0x4)
    0x188: v188(0x513) = CONST 
    0x18b: v18b_0 = CALLPRIVATE v188(0x513), v187, v182(0x212e)

    Begin block 0x212e
    prev=[0x180], succ=[]
    =================================
    0x212f: v212f(0x40) = CONST 
    0x2132: v2132 = MLOAD v212f(0x40)
    0x2135: MSTORE v2132, v18b_0
    0x2136: v2136 = MLOAD v212f(0x40)
    0x213a: v213a = SUB v2132, v2136
    0x213b: v213b(0x20) = CONST 
    0x213d: v213d = ADD v213b(0x20), v213a
    0x213f: RETURN v2136, v213d

}

function buyTokens()() public {
    Begin block 0x18c
    prev=[], succ=[0x5ba]
    =================================
    0x18d: v18d(0x215f) = CONST 
    0x190: v190(0x5ba) = CONST 
    0x193: JUMP v190(0x5ba)

    Begin block 0x5ba
    prev=[0x18c], succ=[0x615, 0x619]
    =================================
    0x5bb: v5bb(0x3) = CONST 
    0x5bd: v5bd = SLOAD v5bb(0x3)
    0x5be: v5be(0x40) = CONST 
    0x5c1: v5c1 = MLOAD v5be(0x40)
    0x5c2: v5c2(0x186601ca00000000000000000000000000000000000000000000000000000000) = CONST 
    0x5e4: MSTORE v5c1, v5c2(0x186601ca00000000000000000000000000000000000000000000000000000000)
    0x5e6: v5e6 = MLOAD v5be(0x40)
    0x5e7: v5e7(0x0) = CONST 
    0x5ea: v5ea(0x1) = CONST 
    0x5ec: v5ec(0xa0) = CONST 
    0x5ee: v5ee(0x2) = CONST 
    0x5f0: v5f0(0x10000000000000000000000000000000000000000) = EXP v5ee(0x2), v5ec(0xa0)
    0x5f1: v5f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f0(0x10000000000000000000000000000000000000000), v5ea(0x1)
    0x5f2: v5f2 = AND v5f1(0xffffffffffffffffffffffffffffffffffffffff), v5bd
    0x5f4: v5f4(0x186601ca) = CONST 
    0x5fa: v5fa(0x4) = CONST 
    0x5fe: v5fe = ADD v5c1, v5fa(0x4)
    0x600: v600(0x20) = CONST 
    0x607: v607 = SUB v5c1, v5e6
    0x608: v608 = ADD v607, v5fa(0x4)
    0x60d: v60d = EXTCODESIZE v5f2
    0x60e: v60e = ISZERO v60d
    0x610: v610 = ISZERO v60e
    0x611: v611(0x619) = CONST 
    0x614: JUMPI v611(0x619), v610

    Begin block 0x615
    prev=[0x5ba], succ=[]
    =================================
    0x615: v615(0x0) = CONST 
    0x618: REVERT v615(0x0), v615(0x0)

    Begin block 0x619
    prev=[0x5ba], succ=[0x624, 0x62d]
    =================================
    0x61b: v61b = GAS 
    0x61c: v61c = CALL v61b, v5f2, v5e7(0x0), v5e6, v608, v5e6, v600(0x20)
    0x61d: v61d = ISZERO v61c
    0x61f: v61f = ISZERO v61d
    0x620: v620(0x62d) = CONST 
    0x623: JUMPI v620(0x62d), v61f

    Begin block 0x624
    prev=[0x619], succ=[]
    =================================
    0x624: v624 = RETURNDATASIZE 
    0x625: v625(0x0) = CONST 
    0x628: RETURNDATACOPY v625(0x0), v625(0x0), v624
    0x629: v629 = RETURNDATASIZE 
    0x62a: v62a(0x0) = CONST 
    0x62c: REVERT v62a(0x0), v629

    Begin block 0x62d
    prev=[0x619], succ=[0x63f, 0x643]
    =================================
    0x632: v632(0x40) = CONST 
    0x634: v634 = MLOAD v632(0x40)
    0x635: v635 = RETURNDATASIZE 
    0x636: v636(0x20) = CONST 
    0x639: v639 = LT v635, v636(0x20)
    0x63a: v63a = ISZERO v639
    0x63b: v63b(0x643) = CONST 
    0x63e: JUMPI v63b(0x643), v63a

    Begin block 0x63f
    prev=[0x62d], succ=[]
    =================================
    0x63f: v63f(0x0) = CONST 
    0x642: REVERT v63f(0x0), v63f(0x0)

    Begin block 0x643
    prev=[0x62d], succ=[0x64c, 0x650]
    =================================
    0x645: v645 = MLOAD v634
    0x646: v646 = ISZERO v645
    0x647: v647 = ISZERO v646
    0x648: v648(0x650) = CONST 
    0x64b: JUMPI v648(0x650), v647

    Begin block 0x64c
    prev=[0x643], succ=[]
    =================================
    0x64c: v64c(0x0) = CONST 
    0x64f: REVERT v64c(0x0), v64c(0x0)

    Begin block 0x650
    prev=[0x643], succ=[0x7a5]
    =================================
    0x651: v651(0x664) = CONST 
    0x654: v654 = CALLVALUE 
    0x655: v655(0x65f) = CONST 
    0x658: v658 = ADDRESS 
    0x659: v659 = BALANCE v658
    0x65b: v65b(0x7a5) = CONST 
    0x65e: JUMP v65b(0x7a5)

    Begin block 0x7a5
    prev=[0x650], succ=[0x7b0, 0x7b1]
    =================================
    0x7a6: v7a6(0x0) = CONST 
    0x7aa: v7aa = GT v654, v659
    0x7ab: v7ab = ISZERO v7aa
    0x7ac: v7ac(0x7b1) = CONST 
    0x7af: JUMPI v7ac(0x7b1), v7ab

    Begin block 0x7b0
    prev=[0x7a5], succ=[]
    =================================
    0x7b0: THROW 

    Begin block 0x7b1
    prev=[0x7a5], succ=[0x65f]
    =================================
    0x7b4: v7b4 = SUB v659, v654
    0x7b6: JUMP v655(0x65f)

    Begin block 0x65f
    prev=[0x7b1], succ=[0x664]
    =================================
    0x660: v660(0x294) = CONST 
    0x663: v663_0 = CALLPRIVATE v660(0x294), v7b4, v654, v651(0x664)

    Begin block 0x664
    prev=[0x65f], succ=[0x6d0, 0x6d4]
    =================================
    0x665: v665(0x3) = CONST 
    0x667: v667 = SLOAD v665(0x3)
    0x668: v668(0x40) = CONST 
    0x66b: v66b = MLOAD v668(0x40)
    0x66c: v66c(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x68e: MSTORE v66b, v66c(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x68f: v68f = CALLER 
    0x690: v690(0x4) = CONST 
    0x693: v693 = ADD v66b, v690(0x4)
    0x694: MSTORE v693, v68f
    0x695: v695(0x24) = CONST 
    0x698: v698 = ADD v66b, v695(0x24)
    0x69b: MSTORE v698, v663_0
    0x69d: v69d = MLOAD v668(0x40)
    0x6a1: v6a1(0x1) = CONST 
    0x6a3: v6a3(0xa0) = CONST 
    0x6a5: v6a5(0x2) = CONST 
    0x6a7: v6a7(0x10000000000000000000000000000000000000000) = EXP v6a5(0x2), v6a3(0xa0)
    0x6a8: v6a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a7(0x10000000000000000000000000000000000000000), v6a1(0x1)
    0x6ab: v6ab = AND v667, v6a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ad: v6ad(0xa9059cbb) = CONST 
    0x6b3: v6b3(0x44) = CONST 
    0x6b7: v6b7 = ADD v66b, v6b3(0x44)
    0x6b9: v6b9(0x20) = CONST 
    0x6c1: v6c1 = SUB v66b, v69d
    0x6c2: v6c2 = ADD v6c1, v6b3(0x44)
    0x6c4: v6c4(0x0) = CONST 
    0x6c8: v6c8 = EXTCODESIZE v6ab
    0x6c9: v6c9 = ISZERO v6c8
    0x6cb: v6cb = ISZERO v6c9
    0x6cc: v6cc(0x6d4) = CONST 
    0x6cf: JUMPI v6cc(0x6d4), v6cb

    Begin block 0x6d0
    prev=[0x664], succ=[]
    =================================
    0x6d0: v6d0(0x0) = CONST 
    0x6d3: REVERT v6d0(0x0), v6d0(0x0)

    Begin block 0x6d4
    prev=[0x664], succ=[0x6df, 0x6e8]
    =================================
    0x6d6: v6d6 = GAS 
    0x6d7: v6d7 = CALL v6d6, v6ab, v6c4(0x0), v69d, v6c2, v69d, v6b9(0x20)
    0x6d8: v6d8 = ISZERO v6d7
    0x6da: v6da = ISZERO v6d8
    0x6db: v6db(0x6e8) = CONST 
    0x6de: JUMPI v6db(0x6e8), v6da

    Begin block 0x6df
    prev=[0x6d4], succ=[]
    =================================
    0x6df: v6df = RETURNDATASIZE 
    0x6e0: v6e0(0x0) = CONST 
    0x6e3: RETURNDATACOPY v6e0(0x0), v6e0(0x0), v6df
    0x6e4: v6e4 = RETURNDATASIZE 
    0x6e5: v6e5(0x0) = CONST 
    0x6e7: REVERT v6e5(0x0), v6e4

    Begin block 0x6e8
    prev=[0x6d4], succ=[0x6fa, 0x6fe]
    =================================
    0x6ed: v6ed(0x40) = CONST 
    0x6ef: v6ef = MLOAD v6ed(0x40)
    0x6f0: v6f0 = RETURNDATASIZE 
    0x6f1: v6f1(0x20) = CONST 
    0x6f4: v6f4 = LT v6f0, v6f1(0x20)
    0x6f5: v6f5 = ISZERO v6f4
    0x6f6: v6f6(0x6fe) = CONST 
    0x6f9: JUMPI v6f6(0x6fe), v6f5

    Begin block 0x6fa
    prev=[0x6e8], succ=[]
    =================================
    0x6fa: v6fa(0x0) = CONST 
    0x6fd: REVERT v6fa(0x0), v6fa(0x0)

    Begin block 0x6fe
    prev=[0x6e8], succ=[0x215f]
    =================================
    0x701: v701(0x40) = CONST 
    0x704: v704 = MLOAD v701(0x40)
    0x707: MSTORE v704, v663_0
    0x708: v708 = CALLVALUE 
    0x709: v709(0x20) = CONST 
    0x70c: v70c = ADD v704, v709(0x20)
    0x70d: MSTORE v70c, v708
    0x70f: v70f = MLOAD v701(0x40)
    0x710: v710 = CALLER 
    0x712: v712(0x6225b686c15c0ef445fcba7af600cf84b102a1204d513a74a5f72e2f52f6e9c) = CONST 
    0x736: v736 = SUB v704, v70f
    0x737: v737 = ADD v736, v701(0x40)
    0x739: LOG2 v70f, v737, v712(0x6225b686c15c0ef445fcba7af600cf84b102a1204d513a74a5f72e2f52f6e9c), v710
    0x73b: JUMP v18d(0x215f)

    Begin block 0x215f
    prev=[0x6fe], succ=[]
    =================================
    0x2160: STOP 

}

function calculateTokenBuySimple(uint256)() public {
    Begin block 0x194
    prev=[], succ=[0x19c, 0x1a0]
    =================================
    0x195: v195 = CALLVALUE 
    0x197: v197 = ISZERO v195
    0x198: v198(0x1a0) = CONST 
    0x19b: JUMPI v198(0x1a0), v197

    Begin block 0x19c
    prev=[0x194], succ=[]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: REVERT v19c(0x0), v19c(0x0)

    Begin block 0x1a0
    prev=[0x194], succ=[0x2180]
    =================================
    0x1a2: v1a2(0x2180) = CONST 
    0x1a5: v1a5(0x4) = CONST 
    0x1a7: v1a7 = CALLDATALOAD v1a5(0x4)
    0x1a8: v1a8(0x73c) = CONST 
    0x1ab: v1ab_0 = CALLPRIVATE v1a8(0x73c), v1a7, v1a2(0x2180)

    Begin block 0x2180
    prev=[0x1a0], succ=[]
    =================================
    0x2181: v2181(0x40) = CONST 
    0x2184: v2184 = MLOAD v2181(0x40)
    0x2187: MSTORE v2184, v1ab_0
    0x2188: v2188 = MLOAD v2181(0x40)
    0x218c: v218c = SUB v2184, v2188
    0x218d: v218d(0x20) = CONST 
    0x218f: v218f = ADD v218d(0x20), v218c
    0x2191: RETURN v2188, v218f

}

function 0x1b1(v1b1arg0, v1b1arg1, v1b1arg2, v1b1arg3) private {
    Begin block 0x1b1
    prev=[], succ=[0x1c20x1b1]
    =================================
    0x1b2: v1b2(0x0) = CONST 
    0x1b4: v1b4(0x1f6) = CONST 
    0x1b7: v1b7(0x1c2) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1bc: v1bc = SLOAD v1ba(0x0)
    0x1be: v1be(0x749) = CONST 
    0x1c1: v1c1_0 = CALLPRIVATE v1be(0x749), v1b1arg0, v1bc, v1b7(0x1c2)

    Begin block 0x1c20x1b1
    prev=[0x1b1], succ=[0x1da0x1b1]
    =================================
    0x1c30x1b1: v1b11c3(0x1f1) = CONST 
    0x1c60x1b1: v1b11c6(0x1) = CONST 
    0x1c80x1b1: v1b11c8 = SLOAD v1b11c6(0x1)
    0x1c90x1b1: v1b11c9(0x21b1) = CONST 
    0x1cc0x1b1: v1b11cc(0x1eb) = CONST 
    0x1cf0x1b1: v1b11cf(0x1da) = CONST 
    0x1d20x1b1: v1b11d2(0x0) = CONST 
    0x1d40x1b1: v1b11d4 = SLOAD v1b11d2(0x0)
    0x1d60x1b1: v1b11d6(0x749) = CONST 
    0x1d90x1b1: v1b11d9_0 = CALLPRIVATE v1b11d6(0x749), v1b1arg1, v1b11d4, v1b11cf(0x1da)

    Begin block 0x1da0x1b1
    prev=[0x1c20x1b1], succ=[0x21d50x1b1]
    =================================
    0x1db0x1b1: v1b11db(0x21d5) = CONST 
    0x1de0x1b1: v1b11de(0x1) = CONST 
    0x1e00x1b1: v1b11e0 = SLOAD v1b11de(0x1)
    0x1e20x1b1: v1b11e2(0x749) = CONST 
    0x1e50x1b1: v1b11e5_0 = CALLPRIVATE v1b11e2(0x749), v1b1arg2, v1b11e0, v1b11db(0x21d5)

    Begin block 0x21d50x1b1
    prev=[0x1da0x1b1], succ=[0x1eb0x1b1]
    =================================
    0x21d60x1b1: v1b121d6(0x77f) = CONST 
    0x21d90x1b1: v1b121d9_0 = CALLPRIVATE v1b121d6(0x77f), v1b11e5_0, v1b11d9_0, v1b11cc(0x1eb)

    Begin block 0x1eb0x1b1
    prev=[0x21d50x1b1], succ=[0x21b10x1b1]
    =================================
    0x1ed0x1b1: v1b11ed(0x78e) = CONST 
    0x1f00x1b1: v1b11f0_0 = CALLPRIVATE v1b11ed(0x78e), v1b1arg2, v1b121d9_0, v1b11c9(0x21b1)

    Begin block 0x21b10x1b1
    prev=[0x1eb0x1b1], succ=[0x1f10x1b1]
    =================================
    0x21b20x1b1: v1b121b2(0x77f) = CONST 
    0x21b50x1b1: v1b121b5_0 = CALLPRIVATE v1b121b2(0x77f), v1b11f0_0, v1b11c8, v1b11c3(0x1f1)

    Begin block 0x1f10x1b1
    prev=[0x21b10x1b1], succ=[0x1f60x1b1]
    =================================
    0x1f20x1b1: v1b11f2(0x78e) = CONST 
    0x1f50x1b1: v1b11f5_0 = CALLPRIVATE v1b11f2(0x78e), v1b121b5_0, v1c1_0, v1b4(0x1f6)

    Begin block 0x1f60x1b1
    prev=[0x1f10x1b1], succ=[]
    =================================
    0x1fd0x1b1: RETURNPRIVATE v1b1arg3, v1b11f5_0

}

function fallback()() public {
    Begin block 0x2028
    prev=[], succ=[]
    =================================
    0x2029: STOP 

}

function 0x294(v294arg0, v294arg1, v294arg2) private {
    Begin block 0x294
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x295: v295(0x3) = CONST 
    0x297: v297 = SLOAD v295(0x3)
    0x298: v298(0x40) = CONST 
    0x29b: v29b = MLOAD v298(0x40)
    0x29c: v29c(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2be: MSTORE v29b, v29c(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x2bf: v2bf = ADDRESS 
    0x2c0: v2c0(0x4) = CONST 
    0x2c3: v2c3 = ADD v29b, v2c0(0x4)
    0x2c4: MSTORE v2c3, v2bf
    0x2c6: v2c6 = MLOAD v298(0x40)
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: v2ca(0x332) = CONST 
    0x2d2: v2d2(0x1) = CONST 
    0x2d4: v2d4(0xa0) = CONST 
    0x2d6: v2d6(0x2) = CONST 
    0x2d8: v2d8(0x10000000000000000000000000000000000000000) = EXP v2d6(0x2), v2d4(0xa0)
    0x2d9: v2d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d8(0x10000000000000000000000000000000000000000), v2d2(0x1)
    0x2da: v2da = AND v2d9(0xffffffffffffffffffffffffffffffffffffffff), v297
    0x2dc: v2dc(0x70a08231) = CONST 
    0x2e2: v2e2(0x24) = CONST 
    0x2e6: v2e6 = ADD v29b, v2e2(0x24)
    0x2e8: v2e8(0x20) = CONST 
    0x2ef: v2ef = SUB v29b, v2c6
    0x2f0: v2f0 = ADD v2ef, v2e2(0x24)
    0x2f5: v2f5 = EXTCODESIZE v2da
    0x2f6: v2f6 = ISZERO v2f5
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x294], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x294], succ=[0x30c, 0x315]
    =================================
    0x303: v303 = GAS 
    0x304: v304 = CALL v303, v2da, v2c7(0x0), v2c6, v2f0, v2c6, v2e8(0x20)
    0x305: v305 = ISZERO v304
    0x307: v307 = ISZERO v305
    0x308: v308(0x315) = CONST 
    0x30b: JUMPI v308(0x315), v307

    Begin block 0x30c
    prev=[0x301], succ=[]
    =================================
    0x30c: v30c = RETURNDATASIZE 
    0x30d: v30d(0x0) = CONST 
    0x310: RETURNDATACOPY v30d(0x0), v30d(0x0), v30c
    0x311: v311 = RETURNDATASIZE 
    0x312: v312(0x0) = CONST 
    0x314: REVERT v312(0x0), v311

    Begin block 0x315
    prev=[0x301], succ=[0x327, 0x32b]
    =================================
    0x31a: v31a(0x40) = CONST 
    0x31c: v31c = MLOAD v31a(0x40)
    0x31d: v31d = RETURNDATASIZE 
    0x31e: v31e(0x20) = CONST 
    0x321: v321 = LT v31d, v31e(0x20)
    0x322: v322 = ISZERO v321
    0x323: v323(0x32b) = CONST 
    0x326: JUMPI v323(0x32b), v322

    Begin block 0x327
    prev=[0x315], succ=[]
    =================================
    0x327: v327(0x0) = CONST 
    0x32a: REVERT v327(0x0), v327(0x0)

    Begin block 0x32b
    prev=[0x315], succ=[0x1b10x294]
    =================================
    0x32d: v32d = MLOAD v31c
    0x32e: v32e(0x1b1) = CONST 
    0x331: JUMP v32e(0x1b1)

    Begin block 0x1b10x294
    prev=[0x32b], succ=[0x1c20x294]
    =================================
    0x1b20x294: v2941b2(0x0) = CONST 
    0x1b40x294: v2941b4(0x1f6) = CONST 
    0x1b70x294: v2941b7(0x1c2) = CONST 
    0x1ba0x294: v2941ba(0x0) = CONST 
    0x1bc0x294: v2941bc = SLOAD v2941ba(0x0)
    0x1be0x294: v2941be(0x749) = CONST 
    0x1c10x294: v2941c1_0 = CALLPRIVATE v2941be(0x749), v32d, v2941bc, v2941b7(0x1c2)

    Begin block 0x1c20x294
    prev=[0x1b10x294], succ=[0x1da0x294]
    =================================
    0x1c30x294: v2941c3(0x1f1) = CONST 
    0x1c60x294: v2941c6(0x1) = CONST 
    0x1c80x294: v2941c8 = SLOAD v2941c6(0x1)
    0x1c90x294: v2941c9(0x21b1) = CONST 
    0x1cc0x294: v2941cc(0x1eb) = CONST 
    0x1cf0x294: v2941cf(0x1da) = CONST 
    0x1d20x294: v2941d2(0x0) = CONST 
    0x1d40x294: v2941d4 = SLOAD v2941d2(0x0)
    0x1d60x294: v2941d6(0x749) = CONST 
    0x1d90x294: v2941d9_0 = CALLPRIVATE v2941d6(0x749), v294arg0, v2941d4, v2941cf(0x1da)

    Begin block 0x1da0x294
    prev=[0x1c20x294], succ=[0x21d50x294]
    =================================
    0x1db0x294: v2941db(0x21d5) = CONST 
    0x1de0x294: v2941de(0x1) = CONST 
    0x1e00x294: v2941e0 = SLOAD v2941de(0x1)
    0x1e20x294: v2941e2(0x749) = CONST 
    0x1e50x294: v2941e5_0 = CALLPRIVATE v2941e2(0x749), v294arg1, v2941e0, v2941db(0x21d5)

    Begin block 0x21d50x294
    prev=[0x1da0x294], succ=[0x1eb0x294]
    =================================
    0x21d60x294: v29421d6(0x77f) = CONST 
    0x21d90x294: v29421d9_0 = CALLPRIVATE v29421d6(0x77f), v2941e5_0, v2941d9_0, v2941cc(0x1eb)

    Begin block 0x1eb0x294
    prev=[0x21d50x294], succ=[0x21b10x294]
    =================================
    0x1ed0x294: v2941ed(0x78e) = CONST 
    0x1f00x294: v2941f0_0 = CALLPRIVATE v2941ed(0x78e), v294arg1, v29421d9_0, v2941c9(0x21b1)

    Begin block 0x21b10x294
    prev=[0x1eb0x294], succ=[0x1f10x294]
    =================================
    0x21b20x294: v29421b2(0x77f) = CONST 
    0x21b50x294: v29421b5_0 = CALLPRIVATE v29421b2(0x77f), v2941f0_0, v2941c8, v2941c3(0x1f1)

    Begin block 0x1f10x294
    prev=[0x21b10x294], succ=[0x1f60x294]
    =================================
    0x1f20x294: v2941f2(0x78e) = CONST 
    0x1f50x294: v2941f5_0 = CALLPRIVATE v2941f2(0x78e), v29421b5_0, v2941c1_0, v2941b4(0x1f6)

    Begin block 0x1f60x294
    prev=[0x1f10x294], succ=[0x332]
    =================================
    0x1fd0x294: JUMP v2ca(0x332)

    Begin block 0x332
    prev=[0x1f60x294], succ=[]
    =================================
    0x338: RETURNPRIVATE v294arg2, v2941f5_0

}

function 0x513(v513arg0, v513arg1) private {
    Begin block 0x513
    prev=[], succ=[0x57d, 0x581]
    =================================
    0x514: v514(0x3) = CONST 
    0x516: v516 = SLOAD v514(0x3)
    0x517: v517(0x40) = CONST 
    0x51a: v51a = MLOAD v517(0x40)
    0x51b: v51b(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x53d: MSTORE v51a, v51b(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x53e: v53e = ADDRESS 
    0x53f: v53f(0x4) = CONST 
    0x542: v542 = ADD v51a, v53f(0x4)
    0x543: MSTORE v542, v53e
    0x545: v545 = MLOAD v517(0x40)
    0x546: v546(0x0) = CONST 
    0x549: v549(0x21f9) = CONST 
    0x54f: v54f(0x1) = CONST 
    0x551: v551(0xa0) = CONST 
    0x553: v553(0x2) = CONST 
    0x555: v555(0x10000000000000000000000000000000000000000) = EXP v553(0x2), v551(0xa0)
    0x556: v556(0xffffffffffffffffffffffffffffffffffffffff) = SUB v555(0x10000000000000000000000000000000000000000), v54f(0x1)
    0x559: v559 = AND v516, v556(0xffffffffffffffffffffffffffffffffffffffff)
    0x55b: v55b(0x70a08231) = CONST 
    0x561: v561(0x24) = CONST 
    0x565: v565 = ADD v51a, v561(0x24)
    0x567: v567(0x20) = CONST 
    0x56f: v56f = SUB v51a, v545
    0x570: v570 = ADD v56f, v561(0x24)
    0x575: v575 = EXTCODESIZE v559
    0x576: v576 = ISZERO v575
    0x578: v578 = ISZERO v576
    0x579: v579(0x581) = CONST 
    0x57c: JUMPI v579(0x581), v578

    Begin block 0x57d
    prev=[0x513], succ=[]
    =================================
    0x57d: v57d(0x0) = CONST 
    0x580: REVERT v57d(0x0), v57d(0x0)

    Begin block 0x581
    prev=[0x513], succ=[0x58c, 0x595]
    =================================
    0x583: v583 = GAS 
    0x584: v584 = CALL v583, v559, v546(0x0), v545, v570, v545, v567(0x20)
    0x585: v585 = ISZERO v584
    0x587: v587 = ISZERO v585
    0x588: v588(0x595) = CONST 
    0x58b: JUMPI v588(0x595), v587

    Begin block 0x58c
    prev=[0x581], succ=[]
    =================================
    0x58c: v58c = RETURNDATASIZE 
    0x58d: v58d(0x0) = CONST 
    0x590: RETURNDATACOPY v58d(0x0), v58d(0x0), v58c
    0x591: v591 = RETURNDATASIZE 
    0x592: v592(0x0) = CONST 
    0x594: REVERT v592(0x0), v591

    Begin block 0x595
    prev=[0x581], succ=[0x5a7, 0x5ab]
    =================================
    0x59a: v59a(0x40) = CONST 
    0x59c: v59c = MLOAD v59a(0x40)
    0x59d: v59d = RETURNDATASIZE 
    0x59e: v59e(0x20) = CONST 
    0x5a1: v5a1 = LT v59d, v59e(0x20)
    0x5a2: v5a2 = ISZERO v5a1
    0x5a3: v5a3(0x5ab) = CONST 
    0x5a6: JUMPI v5a3(0x5ab), v5a2

    Begin block 0x5a7
    prev=[0x595], succ=[]
    =================================
    0x5a7: v5a7(0x0) = CONST 
    0x5aa: REVERT v5a7(0x0), v5a7(0x0)

    Begin block 0x5ab
    prev=[0x595], succ=[0x1b10x513]
    =================================
    0x5ad: v5ad = MLOAD v59c
    0x5ae: v5ae = ADDRESS 
    0x5af: v5af = BALANCE v5ae
    0x5b0: v5b0(0x1b1) = CONST 
    0x5b3: JUMP v5b0(0x1b1)

    Begin block 0x1b10x513
    prev=[0x5ab], succ=[0x1c20x513]
    =================================
    0x1b20x513: v5131b2(0x0) = CONST 
    0x1b40x513: v5131b4(0x1f6) = CONST 
    0x1b70x513: v5131b7(0x1c2) = CONST 
    0x1ba0x513: v5131ba(0x0) = CONST 
    0x1bc0x513: v5131bc = SLOAD v5131ba(0x0)
    0x1be0x513: v5131be(0x749) = CONST 
    0x1c10x513: v5131c1_0 = CALLPRIVATE v5131be(0x749), v5af, v5131bc, v5131b7(0x1c2)

    Begin block 0x1c20x513
    prev=[0x1b10x513], succ=[0x1da0x513]
    =================================
    0x1c30x513: v5131c3(0x1f1) = CONST 
    0x1c60x513: v5131c6(0x1) = CONST 
    0x1c80x513: v5131c8 = SLOAD v5131c6(0x1)
    0x1c90x513: v5131c9(0x21b1) = CONST 
    0x1cc0x513: v5131cc(0x1eb) = CONST 
    0x1cf0x513: v5131cf(0x1da) = CONST 
    0x1d20x513: v5131d2(0x0) = CONST 
    0x1d40x513: v5131d4 = SLOAD v5131d2(0x0)
    0x1d60x513: v5131d6(0x749) = CONST 
    0x1d90x513: v5131d9_0 = CALLPRIVATE v5131d6(0x749), v5ad, v5131d4, v5131cf(0x1da)

    Begin block 0x1da0x513
    prev=[0x1c20x513], succ=[0x21d50x513]
    =================================
    0x1db0x513: v5131db(0x21d5) = CONST 
    0x1de0x513: v5131de(0x1) = CONST 
    0x1e00x513: v5131e0 = SLOAD v5131de(0x1)
    0x1e20x513: v5131e2(0x749) = CONST 
    0x1e50x513: v5131e5_0 = CALLPRIVATE v5131e2(0x749), v513arg0, v5131e0, v5131db(0x21d5)

    Begin block 0x21d50x513
    prev=[0x1da0x513], succ=[0x1eb0x513]
    =================================
    0x21d60x513: v51321d6(0x77f) = CONST 
    0x21d90x513: v51321d9_0 = CALLPRIVATE v51321d6(0x77f), v5131e5_0, v5131d9_0, v5131cc(0x1eb)

    Begin block 0x1eb0x513
    prev=[0x21d50x513], succ=[0x21b10x513]
    =================================
    0x1ed0x513: v5131ed(0x78e) = CONST 
    0x1f00x513: v5131f0_0 = CALLPRIVATE v5131ed(0x78e), v513arg0, v51321d9_0, v5131c9(0x21b1)

    Begin block 0x21b10x513
    prev=[0x1eb0x513], succ=[0x1f10x513]
    =================================
    0x21b20x513: v51321b2(0x77f) = CONST 
    0x21b50x513: v51321b5_0 = CALLPRIVATE v51321b2(0x77f), v5131f0_0, v5131c8, v5131c3(0x1f1)

    Begin block 0x1f10x513
    prev=[0x21b10x513], succ=[0x1f60x513]
    =================================
    0x1f20x513: v5131f2(0x78e) = CONST 
    0x1f50x513: v5131f5_0 = CALLPRIVATE v5131f2(0x78e), v51321b5_0, v5131c1_0, v5131b4(0x1f6)

    Begin block 0x1f60x513
    prev=[0x1f10x513], succ=[0x21f9]
    =================================
    0x1fd0x513: JUMP v549(0x21f9)

    Begin block 0x21f9
    prev=[0x1f60x513], succ=[]
    =================================
    0x21fe: RETURNPRIVATE v513arg1, v5131f5_0

}

function 0x73c(v73carg0, v73carg1) private {
    Begin block 0x73c
    prev=[], succ=[0x221e]
    =================================
    0x73d: v73d(0x0) = CONST 
    0x73f: v73f(0x221e) = CONST 
    0x743: v743 = ADDRESS 
    0x744: v744 = BALANCE v743
    0x745: v745(0x294) = CONST 
    0x748: v748_0 = CALLPRIVATE v745(0x294), v744, v73carg0, v73f(0x221e)

    Begin block 0x221e
    prev=[0x73c], succ=[]
    =================================
    0x2223: RETURNPRIVATE v73carg1, v748_0

}

function 0x749(v749arg0, v749arg1, v749arg2) private {
    Begin block 0x749
    prev=[], succ=[0x754, 0x75c]
    =================================
    0x74a: v74a(0x0) = CONST 
    0x74e: v74e = ISZERO v749arg1
    0x74f: v74f = ISZERO v74e
    0x750: v750(0x75c) = CONST 
    0x753: JUMPI v750(0x75c), v74f

    Begin block 0x754
    prev=[0x749], succ=[0x2243]
    =================================
    0x754: v754(0x0) = CONST 
    0x758: v758(0x2243) = CONST 
    0x75b: JUMP v758(0x2243)

    Begin block 0x2243
    prev=[0x754], succ=[]
    =================================
    0x2249: RETURNPRIVATE v749arg2, v754(0x0)

    Begin block 0x75c
    prev=[0x749], succ=[0x76b, 0x76c]
    =================================
    0x760: v760 = MUL v749arg0, v749arg1
    0x765: v765 = ISZERO v749arg1
    0x766: v766 = ISZERO v765
    0x767: v767(0x76c) = CONST 
    0x76a: JUMPI v767(0x76c), v766

    Begin block 0x76b
    prev=[0x75c], succ=[]
    =================================
    0x76b: THROW 

    Begin block 0x76c
    prev=[0x75c], succ=[0x773, 0x2269]
    =================================
    0x76d: v76d = DIV v760, v749arg1
    0x76e: v76e = EQ v76d, v749arg0
    0x76f: v76f(0x2269) = CONST 
    0x772: JUMPI v76f(0x2269), v76e

    Begin block 0x773
    prev=[0x76c], succ=[]
    =================================
    0x773: THROW 

    Begin block 0x2269
    prev=[0x76c], succ=[0x3415]
    =================================
    0x2ad9: v2ad9(0x3415) = CONST 
    0x2af9: JUMP v2ad9(0x3415)

    Begin block 0x3415
    prev=[0x2269], succ=[]
    =================================
    0x341b: RETURNPRIVATE v749arg2, v760

}

function 0x77f(v77farg0, v77farg1, v77farg2) private {
    Begin block 0x77f
    prev=[], succ=[0x78d, 0x2b19]
    =================================
    0x780: v780(0x0) = CONST 
    0x784: v784 = ADD v77farg0, v77farg1
    0x787: v787 = LT v784, v77farg1
    0x788: v788 = ISZERO v787
    0x789: v789(0x2b19) = CONST 
    0x78c: JUMPI v789(0x2b19), v788

    Begin block 0x78d
    prev=[0x77f], succ=[]
    =================================
    0x78d: THROW 

    Begin block 0x2b19
    prev=[0x77f], succ=[0x33ef]
    =================================
    0x3389: v3389(0x33ef) = CONST 
    0x33a9: JUMP v3389(0x33ef)

    Begin block 0x33ef
    prev=[0x2b19], succ=[]
    =================================
    0x33f5: RETURNPRIVATE v77farg2, v784

}

function 0x78e(v78earg0, v78earg1, v78earg2) private {
    Begin block 0x78e
    prev=[], succ=[0x79b, 0x79c]
    =================================
    0x78f: v78f(0x0) = CONST 
    0x795: v795 = ISZERO v78earg0
    0x796: v796 = ISZERO v795
    0x797: v797(0x79c) = CONST 
    0x79a: JUMPI v797(0x79c), v796

    Begin block 0x79b
    prev=[0x78e], succ=[]
    =================================
    0x79b: THROW 

    Begin block 0x79c
    prev=[0x78e], succ=[]
    =================================
    0x79d: v79d = DIV v78earg1, v78earg0
    0x7a4: RETURNPRIVATE v78earg2, v79d

}

function getBalance()() public {
    Begin block 0x8f
    prev=[], succ=[0x97, 0x9b]
    =================================
    0x90: v90 = CALLVALUE 
    0x92: v92 = ISZERO v90
    0x93: v93(0x9b) = CONST 
    0x96: JUMPI v93(0x9b), v92

    Begin block 0x97
    prev=[0x8f], succ=[]
    =================================
    0x97: v97(0x0) = CONST 
    0x9a: REVERT v97(0x0), v97(0x0)

    Begin block 0x9b
    prev=[0x8f], succ=[0x1ac]
    =================================
    0x9d: v9d(0x2049) = CONST 
    0xa0: va0(0x1ac) = CONST 
    0xa3: JUMP va0(0x1ac)

    Begin block 0x1ac
    prev=[0x9b], succ=[0x2049]
    =================================
    0x1ad: v1ad = ADDRESS 
    0x1ae: v1ae = BALANCE v1ad
    0x1b0: JUMP v9d(0x2049)

    Begin block 0x2049
    prev=[0x1ac], succ=[]
    =================================
    0x204a: v204a(0x40) = CONST 
    0x204d: v204d = MLOAD v204a(0x40)
    0x2050: MSTORE v204d, v1ae
    0x2051: v2051 = MLOAD v204a(0x40)
    0x2055: v2055 = SUB v204d, v2051
    0x2056: v2056(0x20) = CONST 
    0x2058: v2058 = ADD v2056(0x20), v2055
    0x205a: RETURN v2051, v2058

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0xb6
    prev=[], succ=[0xbe, 0xc2]
    =================================
    0xb7: vb7 = CALLVALUE 
    0xb9: vb9 = ISZERO vb7
    0xba: vba(0xc2) = CONST 
    0xbd: JUMPI vba(0xc2), vb9

    Begin block 0xbe
    prev=[0xb6], succ=[]
    =================================
    0xbe: vbe(0x0) = CONST 
    0xc1: REVERT vbe(0x0), vbe(0x0)

    Begin block 0xc2
    prev=[0xb6], succ=[0x207a]
    =================================
    0xc4: vc4(0x207a) = CONST 
    0xc7: vc7(0x4) = CONST 
    0xc9: vc9 = CALLDATALOAD vc7(0x4)
    0xca: vca(0x24) = CONST 
    0xcc: vcc = CALLDATALOAD vca(0x24)
    0xcd: vcd(0x44) = CONST 
    0xcf: vcf = CALLDATALOAD vcd(0x44)
    0xd0: vd0(0x1b1) = CONST 
    0xd3: vd3_0 = CALLPRIVATE vd0(0x1b1), vcf, vcc, vc9, vc4(0x207a)

    Begin block 0x207a
    prev=[0xc2], succ=[]
    =================================
    0x207b: v207b(0x40) = CONST 
    0x207e: v207e = MLOAD v207b(0x40)
    0x2081: MSTORE v207e, vd3_0
    0x2082: v2082 = MLOAD v207b(0x40)
    0x2086: v2086 = SUB v207e, v2082
    0x2087: v2087(0x20) = CONST 
    0x2089: v2089 = ADD v2087(0x20), v2086
    0x208b: RETURN v2082, v2089

}

function getTokenBalance()() public {
    Begin block 0xd4
    prev=[], succ=[0xe0, 0xdc]
    =================================
    0xd5: vd5 = CALLVALUE 
    0xd7: vd7 = ISZERO vd5
    0xd8: vd8(0xe0) = CONST 
    0xdb: JUMPI vd8(0xe0), vd7

    Begin block 0xe0
    prev=[0xd4], succ=[0x1fe]
    =================================
    0xe2: ve2(0x20ab) = CONST 
    0xe5: ve5(0x1fe) = CONST 
    0xe8: JUMP ve5(0x1fe)

    Begin block 0x1fe
    prev=[0xe0], succ=[0x25f, 0x263]
    =================================
    0x1ff: v1ff(0x3) = CONST 
    0x201: v201 = SLOAD v1ff(0x3)
    0x202: v202(0x40) = CONST 
    0x205: v205 = MLOAD v202(0x40)
    0x206: v206(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x228: MSTORE v205, v206(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x229: v229 = ADDRESS 
    0x22a: v22a(0x4) = CONST 
    0x22d: v22d = ADD v205, v22a(0x4)
    0x22e: MSTORE v22d, v229
    0x230: v230 = MLOAD v202(0x40)
    0x231: v231(0x0) = CONST 
    0x234: v234(0x1) = CONST 
    0x236: v236(0xa0) = CONST 
    0x238: v238(0x2) = CONST 
    0x23a: v23a(0x10000000000000000000000000000000000000000) = EXP v238(0x2), v236(0xa0)
    0x23b: v23b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23a(0x10000000000000000000000000000000000000000), v234(0x1)
    0x23c: v23c = AND v23b(0xffffffffffffffffffffffffffffffffffffffff), v201
    0x23e: v23e(0x70a08231) = CONST 
    0x244: v244(0x24) = CONST 
    0x248: v248 = ADD v205, v244(0x24)
    0x24a: v24a(0x20) = CONST 
    0x251: v251 = SUB v205, v230
    0x252: v252 = ADD v251, v244(0x24)
    0x257: v257 = EXTCODESIZE v23c
    0x258: v258 = ISZERO v257
    0x25a: v25a = ISZERO v258
    0x25b: v25b(0x263) = CONST 
    0x25e: JUMPI v25b(0x263), v25a

    Begin block 0x25f
    prev=[0x1fe], succ=[]
    =================================
    0x25f: v25f(0x0) = CONST 
    0x262: REVERT v25f(0x0), v25f(0x0)

    Begin block 0x263
    prev=[0x1fe], succ=[0x26e, 0x277]
    =================================
    0x265: v265 = GAS 
    0x266: v266 = CALL v265, v23c, v231(0x0), v230, v252, v230, v24a(0x20)
    0x267: v267 = ISZERO v266
    0x269: v269 = ISZERO v267
    0x26a: v26a(0x277) = CONST 
    0x26d: JUMPI v26a(0x277), v269

    Begin block 0x26e
    prev=[0x263], succ=[]
    =================================
    0x26e: v26e = RETURNDATASIZE 
    0x26f: v26f(0x0) = CONST 
    0x272: RETURNDATACOPY v26f(0x0), v26f(0x0), v26e
    0x273: v273 = RETURNDATASIZE 
    0x274: v274(0x0) = CONST 
    0x276: REVERT v274(0x0), v273

    Begin block 0x277
    prev=[0x263], succ=[0x289, 0x28d]
    =================================
    0x27c: v27c(0x40) = CONST 
    0x27e: v27e = MLOAD v27c(0x40)
    0x27f: v27f = RETURNDATASIZE 
    0x280: v280(0x20) = CONST 
    0x283: v283 = LT v27f, v280(0x20)
    0x284: v284 = ISZERO v283
    0x285: v285(0x28d) = CONST 
    0x288: JUMPI v285(0x28d), v284

    Begin block 0x289
    prev=[0x277], succ=[]
    =================================
    0x289: v289(0x0) = CONST 
    0x28c: REVERT v289(0x0), v289(0x0)

    Begin block 0x28d
    prev=[0x277], succ=[0x20ab]
    =================================
    0x28f: v28f = MLOAD v27e
    0x293: JUMP ve2(0x20ab)

    Begin block 0x20ab
    prev=[0x28d], succ=[]
    =================================
    0x20ac: v20ac(0x40) = CONST 
    0x20af: v20af = MLOAD v20ac(0x40)
    0x20b2: MSTORE v20af, v28f
    0x20b3: v20b3 = MLOAD v20ac(0x40)
    0x20b7: v20b7 = SUB v20af, v20b3
    0x20b8: v20b8(0x20) = CONST 
    0x20ba: v20ba = ADD v20b8(0x20), v20b7
    0x20bc: RETURN v20b3, v20ba

    Begin block 0xdc
    prev=[0xd4], succ=[]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xdf: REVERT vdc(0x0), vdc(0x0)

}

function calculateTokenBuy(uint256,uint256)() public {
    Begin block 0xe9
    prev=[], succ=[0xf1, 0xf5]
    =================================
    0xea: vea = CALLVALUE 
    0xec: vec = ISZERO vea
    0xed: ved(0xf5) = CONST 
    0xf0: JUMPI ved(0xf5), vec

    Begin block 0xf1
    prev=[0xe9], succ=[]
    =================================
    0xf1: vf1(0x0) = CONST 
    0xf4: REVERT vf1(0x0), vf1(0x0)

    Begin block 0xf5
    prev=[0xe9], succ=[0x20dc]
    =================================
    0xf7: vf7(0x20dc) = CONST 
    0xfa: vfa(0x4) = CONST 
    0xfc: vfc = CALLDATALOAD vfa(0x4)
    0xfd: vfd(0x24) = CONST 
    0xff: vff = CALLDATALOAD vfd(0x24)
    0x100: v100(0x294) = CONST 
    0x103: v103_0 = CALLPRIVATE v100(0x294), vff, vfc, vf7(0x20dc)

    Begin block 0x20dc
    prev=[0xf5], succ=[]
    =================================
    0x20dd: v20dd(0x40) = CONST 
    0x20e0: v20e0 = MLOAD v20dd(0x40)
    0x20e3: MSTORE v20e0, v103_0
    0x20e4: v20e4 = MLOAD v20dd(0x40)
    0x20e8: v20e8 = SUB v20e0, v20e4
    0x20e9: v20e9(0x20) = CONST 
    0x20eb: v20eb = ADD v20e9(0x20), v20e8
    0x20ed: RETURN v20e4, v20eb

}

