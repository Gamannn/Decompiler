// ---- Gigahorse recovered facts ----
// Contract: b04_contract_152
// Public functions (15):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   fundsWallet()  [0x2194f3a2]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalEthInWei()  [0x933ba413]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unitsOneEthCanBuy()  [0x65f2bc2e]
//   version()  [0x54fd4d50]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x42f62]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x39962: v39962(0x42f62) = CONST 
    0x39982: JUMPI v39962(0x42f62), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x43962]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x3a362: v3a362(0x43962) = CONST 
    0x3a382: JUMPI v3a362(0x43962), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x44362]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x3ad62: v3ad62(0x44362) = CONST 
    0x3ad82: JUMPI v3ad62(0x44362), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x44d62]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x3b762: v3b762(0x44d62) = CONST 
    0x3b782: JUMPI v3b762(0x44d62), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x45762]
    =================================
    0x58: v58(0x2194f3a2) = CONST 
    0x5d: v5d = EQ v58(0x2194f3a2), v35
    0x3c162: v3c162(0x45762) = CONST 
    0x3c182: JUMPI v3c162(0x45762), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x46162]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x3cb62: v3cb62(0x46162) = CONST 
    0x3cb82: JUMPI v3cb62(0x46162), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x46b62]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x3d562: v3d562(0x46b62) = CONST 
    0x3d582: JUMPI v3d562(0x46b62), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x47562]
    =================================
    0x79: v79(0x54fd4d50) = CONST 
    0x7e: v7e = EQ v79(0x54fd4d50), v35
    0x3df62: v3df62(0x47562) = CONST 
    0x3df82: JUMPI v3df62(0x47562), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x47f62]
    =================================
    0x84: v84(0x65f2bc2e) = CONST 
    0x89: v89 = EQ v84(0x65f2bc2e), v35
    0x3e962: v3e962(0x47f62) = CONST 
    0x3e982: JUMPI v3e962(0x47f62), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x48962]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x3f362: v3f362(0x48962) = CONST 
    0x3f382: JUMPI v3f362(0x48962), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x49362]
    =================================
    0x9a: v9a(0x933ba413) = CONST 
    0x9f: v9f = EQ v9a(0x933ba413), v35
    0x3fd62: v3fd62(0x49362) = CONST 
    0x3fd82: JUMPI v3fd62(0x49362), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x49d62]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x40762: v40762(0x49d62) = CONST 
    0x40782: JUMPI v40762(0x49d62), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4a762]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x41162: v41162(0x4a762) = CONST 
    0x41182: JUMPI v41162(0x4a762), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4b162]
    =================================
    0xbb: vbb(0xcae9ca51) = CONST 
    0xc0: vc0 = EQ vbb(0xcae9ca51), v35
    0x41b62: v41b62(0x4b162) = CONST 
    0x41b82: JUMPI v41b62(0x4b162), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x42f62, 0x4bb62]
    =================================
    0xc6: vc6(0xdd62ed3e) = CONST 
    0xcb: vcb = EQ vc6(0xdd62ed3e), v35
    0x42562: v42562(0x4bb62) = CONST 
    0x42582: JUMPI v42562(0x4bb62), vcb

    Begin block 0x42f62
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x42f82: v42f82(0xd0) = CONST 
    0x42fa2: CALLPRIVATE v42f82(0xd0)

    Begin block 0x4bb62
    prev=[0xc5], succ=[]
    =================================
    0x4bb82: v4bb82(0x899) = CONST 
    0x4bba2: CALLPRIVATE v4bb82(0x899)

    Begin block 0x4b162
    prev=[0xba], succ=[]
    =================================
    0x4b182: v4b182(0x7ee) = CONST 
    0x4b1a2: CALLPRIVATE v4b182(0x7ee)

    Begin block 0x4a762
    prev=[0xaf], succ=[]
    =================================
    0x4a782: v4a782(0x789) = CONST 
    0x4a7a2: CALLPRIVATE v4a782(0x789)

    Begin block 0x49d62
    prev=[0xa4], succ=[]
    =================================
    0x49d82: v49d82(0x6f9) = CONST 
    0x49da2: CALLPRIVATE v49d82(0x6f9)

    Begin block 0x49362
    prev=[0x99], succ=[]
    =================================
    0x49382: v49382(0x6ce) = CONST 
    0x493a2: CALLPRIVATE v49382(0x6ce)

    Begin block 0x48962
    prev=[0x8e], succ=[]
    =================================
    0x48982: v48982(0x677) = CONST 
    0x489a2: CALLPRIVATE v48982(0x677)

    Begin block 0x47f62
    prev=[0x83], succ=[]
    =================================
    0x47f82: v47f82(0x64c) = CONST 
    0x47fa2: CALLPRIVATE v47f82(0x64c)

    Begin block 0x47562
    prev=[0x78], succ=[]
    =================================
    0x47582: v47582(0x5bc) = CONST 
    0x475a2: CALLPRIVATE v47582(0x5bc)

    Begin block 0x46b62
    prev=[0x6d], succ=[]
    =================================
    0x46b82: v46b82(0x58b) = CONST 
    0x46ba2: CALLPRIVATE v46b82(0x58b)

    Begin block 0x46162
    prev=[0x62], succ=[]
    =================================
    0x46182: v46182(0x506) = CONST 
    0x461a2: CALLPRIVATE v46182(0x506)

    Begin block 0x45762
    prev=[0x57], succ=[]
    =================================
    0x45782: v45782(0x4af) = CONST 
    0x457a2: CALLPRIVATE v45782(0x4af)

    Begin block 0x44d62
    prev=[0x4c], succ=[]
    =================================
    0x44d82: v44d82(0x484) = CONST 
    0x44da2: CALLPRIVATE v44d82(0x484)

    Begin block 0x44362
    prev=[0x41], succ=[]
    =================================
    0x44382: v44382(0x41f) = CONST 
    0x443a2: CALLPRIVATE v44382(0x41f)

    Begin block 0x43962
    prev=[0xd], succ=[]
    =================================
    0x43982: v43982(0x38f) = CONST 
    0x439a2: CALLPRIVATE v43982(0x38f)

}

function name()() public {
    Begin block 0x38f
    prev=[], succ=[0x397, 0x39b]
    =================================
    0x390: v390 = CALLVALUE 
    0x392: v392 = ISZERO v390
    0x393: v393(0x39b) = CONST 
    0x396: JUMPI v393(0x39b), v392

    Begin block 0x397
    prev=[0x38f], succ=[]
    =================================
    0x397: v397(0x0) = CONST 
    0x39a: REVERT v397(0x0), v397(0x0)

    Begin block 0x39b
    prev=[0x38f], succ=[0x3a4]
    =================================
    0x39d: v39d(0x3a4) = CONST 
    0x3a0: v3a0(0x910) = CONST 
    0x3a3: v3a3_0, v3a3_1 = CALLPRIVATE v3a0(0x910), v39d(0x3a4)

    Begin block 0x3a4
    prev=[0x39b], succ=[0x3c9]
    =================================
    0x3a5: v3a5(0x40) = CONST 
    0x3a7: v3a7 = MLOAD v3a5(0x40)
    0x3aa: v3aa(0x20) = CONST 
    0x3ac: v3ac = ADD v3aa(0x20), v3a7
    0x3af: v3af = SUB v3ac, v3a7
    0x3b1: MSTORE v3a7, v3af
    0x3b5: v3b5 = MLOAD v3a3_0
    0x3b7: MSTORE v3ac, v3b5
    0x3b8: v3b8(0x20) = CONST 
    0x3ba: v3ba = ADD v3b8(0x20), v3ac
    0x3be: v3be = MLOAD v3a3_0
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v3a3_0
    0x3c7: v3c7(0x0) = CONST 
    0x3136: v3136(0x3c9) = CONST 
    0x3156: JUMP v3136(0x3c9)

    Begin block 0x3c9
    prev=[0x3a4, 0x3d2], succ=[0x3d2, 0x3e4]
    =================================
    0x3c9_0x0: v3c9_0 = PHI v3c7(0x0), v3dd
    0x3cc: v3cc = LT v3c9_0, v3be
    0x3cd: v3cd = ISZERO v3cc
    0x3ce: v3ce(0x3e4) = CONST 
    0x3d1: JUMPI v3ce(0x3e4), v3cd

    Begin block 0x3d2
    prev=[0x3c9], succ=[0x3c9]
    =================================
    0x3d2_0x0: v3d2_0 = PHI v3c7(0x0), v3dd
    0x3d4: v3d4 = ADD v3c2, v3d2_0
    0x3d5: v3d5 = MLOAD v3d4
    0x3d8: v3d8 = ADD v3ba, v3d2_0
    0x3d9: MSTORE v3d8, v3d5
    0x3da: v3da(0x20) = CONST 
    0x3dd: v3dd = ADD v3d2_0, v3da(0x20)
    0x3e0: v3e0(0x3c9) = CONST 
    0x3e3: JUMP v3e0(0x3c9)

    Begin block 0x3e4
    prev=[0x3c9], succ=[0x3f8, 0x411]
    =================================
    0x3ed: v3ed = ADD v3be, v3ba
    0x3ef: v3ef(0x1f) = CONST 
    0x3f1: v3f1 = AND v3ef(0x1f), v3be
    0x3f3: v3f3 = ISZERO v3f1
    0x3f4: v3f4(0x411) = CONST 
    0x3f7: JUMPI v3f4(0x411), v3f3

    Begin block 0x3f8
    prev=[0x3e4], succ=[0x411]
    =================================
    0x3fa: v3fa = SUB v3ed, v3f1
    0x3fc: v3fc = MLOAD v3fa
    0x3fd: v3fd(0x1) = CONST 
    0x400: v400(0x20) = CONST 
    0x402: v402 = SUB v400(0x20), v3f1
    0x403: v403(0x100) = CONST 
    0x406: v406 = EXP v403(0x100), v402
    0x407: v407 = SUB v406, v3fd(0x1)
    0x408: v408 = NOT v407
    0x409: v409 = AND v408, v3fc
    0x40b: MSTORE v3fa, v409
    0x40c: v40c(0x20) = CONST 
    0x40e: v40e = ADD v40c(0x20), v3fa
    0x3b36: v3b36(0x411) = CONST 
    0x3b56: JUMP v3b36(0x411)

    Begin block 0x411
    prev=[0x3e4, 0x3f8], succ=[]
    =================================
    0x411_0x1: v411_1 = PHI v3ed, v40e
    0x417: v417(0x40) = CONST 
    0x419: v419 = MLOAD v417(0x40)
    0x41c: v41c = SUB v411_1, v419
    0x41e: RETURN v419, v41c

}

function approve(address,uint256)() public {
    Begin block 0x41f
    prev=[], succ=[0x427, 0x42b]
    =================================
    0x420: v420 = CALLVALUE 
    0x422: v422 = ISZERO v420
    0x423: v423(0x42b) = CONST 
    0x426: JUMPI v423(0x42b), v422

    Begin block 0x427
    prev=[0x41f], succ=[]
    =================================
    0x427: v427(0x0) = CONST 
    0x42a: REVERT v427(0x0), v427(0x0)

    Begin block 0x42b
    prev=[0x41f], succ=[0x9ae]
    =================================
    0x42d: v42d(0x46a) = CONST 
    0x430: v430(0x4) = CONST 
    0x433: v433 = CALLDATASIZE 
    0x434: v434 = SUB v433, v430(0x4)
    0x436: v436 = ADD v430(0x4), v434
    0x43a: v43a = CALLDATALOAD v430(0x4)
    0x43b: v43b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x450: v450 = AND v43b(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x452: v452(0x20) = CONST 
    0x454: v454(0x24) = ADD v452(0x20), v430(0x4)
    0x45a: v45a = CALLDATALOAD v454(0x24)
    0x45c: v45c(0x20) = CONST 
    0x45e: v45e(0x44) = ADD v45c(0x20), v454(0x24)
    0x466: v466(0x9ae) = CONST 
    0x469: JUMP v466(0x9ae)

    Begin block 0x9ae
    prev=[0x42b], succ=[0x46a]
    =================================
    0x9af: v9af(0x0) = CONST 
    0x9b2: v9b2(0x1) = CONST 
    0x9b4: v9b4(0x0) = CONST 
    0x9b6: v9b6 = CALLER 
    0x9b7: v9b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cc: v9cc = AND v9b7(0xffffffffffffffffffffffffffffffffffffffff), v9b6
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e2: v9e2 = AND v9cd(0xffffffffffffffffffffffffffffffffffffffff), v9cc
    0x9e4: MSTORE v9b4(0x0), v9e2
    0x9e5: v9e5(0x20) = CONST 
    0x9e7: v9e7(0x20) = ADD v9e5(0x20), v9b4(0x0)
    0x9ea: MSTORE v9e7(0x20), v9b2(0x1)
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: v9ed(0x40) = ADD v9eb(0x20), v9e7(0x20)
    0x9ee: v9ee(0x0) = CONST 
    0x9f0: v9f0 = SHA3 v9ee(0x0), v9ed(0x40)
    0x9f1: v9f1(0x0) = CONST 
    0x9f4: v9f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa09: va09 = AND v9f4(0xffffffffffffffffffffffffffffffffffffffff), v450
    0xa0a: va0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1f: va1f = AND va0a(0xffffffffffffffffffffffffffffffffffffffff), va09
    0xa21: MSTORE v9f1(0x0), va1f
    0xa22: va22(0x20) = CONST 
    0xa24: va24(0x20) = ADD va22(0x20), v9f1(0x0)
    0xa27: MSTORE va24(0x20), v9f0
    0xa28: va28(0x20) = CONST 
    0xa2a: va2a(0x40) = ADD va28(0x20), va24(0x20)
    0xa2b: va2b(0x0) = CONST 
    0xa2d: va2d = SHA3 va2b(0x0), va2a(0x40)
    0xa30: SSTORE va2d, v45a
    0xa33: va33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa48: va48 = AND va33(0xffffffffffffffffffffffffffffffffffffffff), v450
    0xa49: va49 = CALLER 
    0xa4a: va4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5f: va5f = AND va4a(0xffffffffffffffffffffffffffffffffffffffff), va49
    0xa60: va60(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa82: va82(0x40) = CONST 
    0xa84: va84 = MLOAD va82(0x40)
    0xa88: MSTORE va84, v45a
    0xa89: va89(0x20) = CONST 
    0xa8b: va8b = ADD va89(0x20), va84
    0xa8f: va8f(0x40) = CONST 
    0xa91: va91 = MLOAD va8f(0x40)
    0xa94: va94 = SUB va8b, va91
    0xa96: LOG3 va91, va94, va60(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va5f, va48
    0xa97: va97(0x1) = CONST 
    0xa9f: JUMP v42d(0x46a)

    Begin block 0x46a
    prev=[0x9ae], succ=[]
    =================================
    0x46b: v46b(0x40) = CONST 
    0x46d: v46d = MLOAD v46b(0x40)
    0x470: v470 = ISZERO va97(0x1)
    0x471: v471 = ISZERO v470
    0x472: v472 = ISZERO v471
    0x473: v473 = ISZERO v472
    0x475: MSTORE v46d, v473
    0x476: v476(0x20) = CONST 
    0x478: v478 = ADD v476(0x20), v46d
    0x47c: v47c(0x40) = CONST 
    0x47e: v47e = MLOAD v47c(0x40)
    0x481: v481 = SUB v478, v47e
    0x483: RETURN v47e, v481

}

function totalSupply()() public {
    Begin block 0x484
    prev=[], succ=[0x48c, 0x490]
    =================================
    0x485: v485 = CALLVALUE 
    0x487: v487 = ISZERO v485
    0x488: v488(0x490) = CONST 
    0x48b: JUMPI v488(0x490), v487

    Begin block 0x48c
    prev=[0x484], succ=[]
    =================================
    0x48c: v48c(0x0) = CONST 
    0x48f: REVERT v48c(0x0), v48c(0x0)

    Begin block 0x490
    prev=[0x484], succ=[0xaa0]
    =================================
    0x492: v492(0x499) = CONST 
    0x495: v495(0xaa0) = CONST 
    0x498: JUMP v495(0xaa0)

    Begin block 0xaa0
    prev=[0x490], succ=[0x499]
    =================================
    0xaa1: vaa1(0xa) = CONST 
    0xaa3: vaa3 = SLOAD vaa1(0xa)
    0xaa5: JUMP v492(0x499)

    Begin block 0x499
    prev=[0xaa0], succ=[]
    =================================
    0x49a: v49a(0x40) = CONST 
    0x49c: v49c = MLOAD v49a(0x40)
    0x4a0: MSTORE v49c, vaa3
    0x4a1: v4a1(0x20) = CONST 
    0x4a3: v4a3 = ADD v4a1(0x20), v49c
    0x4a7: v4a7(0x40) = CONST 
    0x4a9: v4a9 = MLOAD v4a7(0x40)
    0x4ac: v4ac = SUB v4a3, v4a9
    0x4ae: RETURN v4a9, v4ac

}

function fundsWallet()() public {
    Begin block 0x4af
    prev=[], succ=[0x4b7, 0x4bb]
    =================================
    0x4b0: v4b0 = CALLVALUE 
    0x4b2: v4b2 = ISZERO v4b0
    0x4b3: v4b3(0x4bb) = CONST 
    0x4b6: JUMPI v4b3(0x4bb), v4b2

    Begin block 0x4b7
    prev=[0x4af], succ=[]
    =================================
    0x4b7: v4b7(0x0) = CONST 
    0x4ba: REVERT v4b7(0x0), v4b7(0x0)

    Begin block 0x4bb
    prev=[0x4af], succ=[0xaa6]
    =================================
    0x4bd: v4bd(0x4c4) = CONST 
    0x4c0: v4c0(0xaa6) = CONST 
    0x4c3: JUMP v4c0(0xaa6)

    Begin block 0xaa6
    prev=[0x4bb], succ=[0x4c4]
    =================================
    0xaa7: vaa7(0x9) = CONST 
    0xaa9: vaa9(0x0) = CONST 
    0xaac: vaac = SLOAD vaa7(0x9)
    0xaae: vaae(0x100) = CONST 
    0xab1: vab1(0x1) = EXP vaae(0x100), vaa9(0x0)
    0xab3: vab3 = DIV vaac, vab1(0x1)
    0xab4: vab4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac9: vac9 = AND vab4(0xffffffffffffffffffffffffffffffffffffffff), vab3
    0xacb: JUMP v4bd(0x4c4)

    Begin block 0x4c4
    prev=[0xaa6], succ=[]
    =================================
    0x4c5: v4c5(0x40) = CONST 
    0x4c7: v4c7 = MLOAD v4c5(0x40)
    0x4ca: v4ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4df: v4df = AND v4ca(0xffffffffffffffffffffffffffffffffffffffff), vac9
    0x4e0: v4e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f5: v4f5 = AND v4e0(0xffffffffffffffffffffffffffffffffffffffff), v4df
    0x4f7: MSTORE v4c7, v4f5
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4c7
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4fa, v500
    0x505: RETURN v500, v503

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x506
    prev=[], succ=[0x50e, 0x512]
    =================================
    0x507: v507 = CALLVALUE 
    0x509: v509 = ISZERO v507
    0x50a: v50a(0x512) = CONST 
    0x50d: JUMPI v50a(0x512), v509

    Begin block 0x50e
    prev=[0x506], succ=[]
    =================================
    0x50e: v50e(0x0) = CONST 
    0x511: REVERT v50e(0x0), v50e(0x0)

    Begin block 0x512
    prev=[0x506], succ=[0x571]
    =================================
    0x514: v514(0x571) = CONST 
    0x517: v517(0x4) = CONST 
    0x51a: v51a = CALLDATASIZE 
    0x51b: v51b = SUB v51a, v517(0x4)
    0x51d: v51d = ADD v517(0x4), v51b
    0x521: v521 = CALLDATALOAD v517(0x4)
    0x522: v522(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x537: v537 = AND v522(0xffffffffffffffffffffffffffffffffffffffff), v521
    0x539: v539(0x20) = CONST 
    0x53b: v53b(0x24) = ADD v539(0x20), v517(0x4)
    0x541: v541 = CALLDATALOAD v53b(0x24)
    0x542: v542(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x557: v557 = AND v542(0xffffffffffffffffffffffffffffffffffffffff), v541
    0x559: v559(0x20) = CONST 
    0x55b: v55b(0x44) = ADD v559(0x20), v53b(0x24)
    0x561: v561 = CALLDATALOAD v55b(0x44)
    0x563: v563(0x20) = CONST 
    0x565: v565(0x64) = ADD v563(0x20), v55b(0x44)
    0x56d: v56d(0xacc) = CONST 
    0x570: v570_0 = CALLPRIVATE v56d(0xacc), v561, v557, v537, v514(0x571)

    Begin block 0x571
    prev=[0x512], succ=[]
    =================================
    0x572: v572(0x40) = CONST 
    0x574: v574 = MLOAD v572(0x40)
    0x577: v577 = ISZERO v570_0
    0x578: v578 = ISZERO v577
    0x579: v579 = ISZERO v578
    0x57a: v57a = ISZERO v579
    0x57c: MSTORE v574, v57a
    0x57d: v57d(0x20) = CONST 
    0x57f: v57f = ADD v57d(0x20), v574
    0x583: v583(0x40) = CONST 
    0x585: v585 = MLOAD v583(0x40)
    0x588: v588 = SUB v57f, v585
    0x58a: RETURN v585, v588

}

function decimals()() public {
    Begin block 0x58b
    prev=[], succ=[0x593, 0x597]
    =================================
    0x58c: v58c = CALLVALUE 
    0x58e: v58e = ISZERO v58c
    0x58f: v58f(0x597) = CONST 
    0x592: JUMPI v58f(0x597), v58e

    Begin block 0x593
    prev=[0x58b], succ=[]
    =================================
    0x593: v593(0x0) = CONST 
    0x596: REVERT v593(0x0), v593(0x0)

    Begin block 0x597
    prev=[0x58b], succ=[0xd45]
    =================================
    0x599: v599(0x5a0) = CONST 
    0x59c: v59c(0xd45) = CONST 
    0x59f: JUMP v59c(0xd45)

    Begin block 0xd45
    prev=[0x597], succ=[0x5a0]
    =================================
    0xd46: vd46(0x4) = CONST 
    0xd48: vd48(0x0) = CONST 
    0xd4b: vd4b = SLOAD vd46(0x4)
    0xd4d: vd4d(0x100) = CONST 
    0xd50: vd50(0x1) = EXP vd4d(0x100), vd48(0x0)
    0xd52: vd52 = DIV vd4b, vd50(0x1)
    0xd53: vd53(0xff) = CONST 
    0xd55: vd55 = AND vd53(0xff), vd52
    0xd57: JUMP v599(0x5a0)

    Begin block 0x5a0
    prev=[0xd45], succ=[]
    =================================
    0x5a1: v5a1(0x40) = CONST 
    0x5a3: v5a3 = MLOAD v5a1(0x40)
    0x5a6: v5a6(0xff) = CONST 
    0x5a8: v5a8 = AND v5a6(0xff), vd55
    0x5a9: v5a9(0xff) = CONST 
    0x5ab: v5ab = AND v5a9(0xff), v5a8
    0x5ad: MSTORE v5a3, v5ab
    0x5ae: v5ae(0x20) = CONST 
    0x5b0: v5b0 = ADD v5ae(0x20), v5a3
    0x5b4: v5b4(0x40) = CONST 
    0x5b6: v5b6 = MLOAD v5b4(0x40)
    0x5b9: v5b9 = SUB v5b0, v5b6
    0x5bb: RETURN v5b6, v5b9

}

function version()() public {
    Begin block 0x5bc
    prev=[], succ=[0x5c4, 0x5c8]
    =================================
    0x5bd: v5bd = CALLVALUE 
    0x5bf: v5bf = ISZERO v5bd
    0x5c0: v5c0(0x5c8) = CONST 
    0x5c3: JUMPI v5c0(0x5c8), v5bf

    Begin block 0x5c4
    prev=[0x5bc], succ=[]
    =================================
    0x5c4: v5c4(0x0) = CONST 
    0x5c7: REVERT v5c4(0x0), v5c4(0x0)

    Begin block 0x5c8
    prev=[0x5bc], succ=[0x5d1]
    =================================
    0x5ca: v5ca(0x5d1) = CONST 
    0x5cd: v5cd(0xd58) = CONST 
    0x5d0: v5d0_0, v5d0_1 = CALLPRIVATE v5cd(0xd58), v5ca(0x5d1)

    Begin block 0x5d1
    prev=[0x5c8], succ=[0x5f6]
    =================================
    0x5d2: v5d2(0x40) = CONST 
    0x5d4: v5d4 = MLOAD v5d2(0x40)
    0x5d7: v5d7(0x20) = CONST 
    0x5d9: v5d9 = ADD v5d7(0x20), v5d4
    0x5dc: v5dc = SUB v5d9, v5d4
    0x5de: MSTORE v5d4, v5dc
    0x5e2: v5e2 = MLOAD v5d0_0
    0x5e4: MSTORE v5d9, v5e2
    0x5e5: v5e5(0x20) = CONST 
    0x5e7: v5e7 = ADD v5e5(0x20), v5d9
    0x5eb: v5eb = MLOAD v5d0_0
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef = ADD v5ed(0x20), v5d0_0
    0x5f4: v5f4(0x0) = CONST 
    0x4536: v4536(0x5f6) = CONST 
    0x4556: JUMP v4536(0x5f6)

    Begin block 0x5f6
    prev=[0x5d1, 0x5ff], succ=[0x5ff, 0x611]
    =================================
    0x5f6_0x0: v5f6_0 = PHI v5f4(0x0), v60a
    0x5f9: v5f9 = LT v5f6_0, v5eb
    0x5fa: v5fa = ISZERO v5f9
    0x5fb: v5fb(0x611) = CONST 
    0x5fe: JUMPI v5fb(0x611), v5fa

    Begin block 0x5ff
    prev=[0x5f6], succ=[0x5f6]
    =================================
    0x5ff_0x0: v5ff_0 = PHI v5f4(0x0), v60a
    0x601: v601 = ADD v5ef, v5ff_0
    0x602: v602 = MLOAD v601
    0x605: v605 = ADD v5e7, v5ff_0
    0x606: MSTORE v605, v602
    0x607: v607(0x20) = CONST 
    0x60a: v60a = ADD v5ff_0, v607(0x20)
    0x60d: v60d(0x5f6) = CONST 
    0x610: JUMP v60d(0x5f6)

    Begin block 0x611
    prev=[0x5f6], succ=[0x625, 0x63e]
    =================================
    0x61a: v61a = ADD v5eb, v5e7
    0x61c: v61c(0x1f) = CONST 
    0x61e: v61e = AND v61c(0x1f), v5eb
    0x620: v620 = ISZERO v61e
    0x621: v621(0x63e) = CONST 
    0x624: JUMPI v621(0x63e), v620

    Begin block 0x625
    prev=[0x611], succ=[0x63e]
    =================================
    0x627: v627 = SUB v61a, v61e
    0x629: v629 = MLOAD v627
    0x62a: v62a(0x1) = CONST 
    0x62d: v62d(0x20) = CONST 
    0x62f: v62f = SUB v62d(0x20), v61e
    0x630: v630(0x100) = CONST 
    0x633: v633 = EXP v630(0x100), v62f
    0x634: v634 = SUB v633, v62a(0x1)
    0x635: v635 = NOT v634
    0x636: v636 = AND v635, v629
    0x638: MSTORE v627, v636
    0x639: v639(0x20) = CONST 
    0x63b: v63b = ADD v639(0x20), v627
    0x4f36: v4f36(0x63e) = CONST 
    0x4f56: JUMP v4f36(0x63e)

    Begin block 0x63e
    prev=[0x611, 0x625], succ=[]
    =================================
    0x63e_0x1: v63e_1 = PHI v61a, v63b
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x649: v649 = SUB v63e_1, v646
    0x64b: RETURN v646, v649

}

function unitsOneEthCanBuy()() public {
    Begin block 0x64c
    prev=[], succ=[0x654, 0x658]
    =================================
    0x64d: v64d = CALLVALUE 
    0x64f: v64f = ISZERO v64d
    0x650: v650(0x658) = CONST 
    0x653: JUMPI v650(0x658), v64f

    Begin block 0x654
    prev=[0x64c], succ=[]
    =================================
    0x654: v654(0x0) = CONST 
    0x657: REVERT v654(0x0), v654(0x0)

    Begin block 0x658
    prev=[0x64c], succ=[0xdf6]
    =================================
    0x65a: v65a(0x661) = CONST 
    0x65d: v65d(0xdf6) = CONST 
    0x660: JUMP v65d(0xdf6)

    Begin block 0xdf6
    prev=[0x658], succ=[0x661]
    =================================
    0xdf7: vdf7(0x7) = CONST 
    0xdf9: vdf9 = SLOAD vdf7(0x7)
    0xdfb: JUMP v65a(0x661)

    Begin block 0x661
    prev=[0xdf6], succ=[]
    =================================
    0x662: v662(0x40) = CONST 
    0x664: v664 = MLOAD v662(0x40)
    0x668: MSTORE v664, vdf9
    0x669: v669(0x20) = CONST 
    0x66b: v66b = ADD v669(0x20), v664
    0x66f: v66f(0x40) = CONST 
    0x671: v671 = MLOAD v66f(0x40)
    0x674: v674 = SUB v66b, v671
    0x676: RETURN v671, v674

}

function balanceOf(address)() public {
    Begin block 0x677
    prev=[], succ=[0x67f, 0x683]
    =================================
    0x678: v678 = CALLVALUE 
    0x67a: v67a = ISZERO v678
    0x67b: v67b(0x683) = CONST 
    0x67e: JUMPI v67b(0x683), v67a

    Begin block 0x67f
    prev=[0x677], succ=[]
    =================================
    0x67f: v67f(0x0) = CONST 
    0x682: REVERT v67f(0x0), v67f(0x0)

    Begin block 0x683
    prev=[0x677], succ=[0xdfc]
    =================================
    0x685: v685(0x6b8) = CONST 
    0x688: v688(0x4) = CONST 
    0x68b: v68b = CALLDATASIZE 
    0x68c: v68c = SUB v68b, v688(0x4)
    0x68e: v68e = ADD v688(0x4), v68c
    0x692: v692 = CALLDATALOAD v688(0x4)
    0x693: v693(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a8: v6a8 = AND v693(0xffffffffffffffffffffffffffffffffffffffff), v692
    0x6aa: v6aa(0x20) = CONST 
    0x6ac: v6ac(0x24) = ADD v6aa(0x20), v688(0x4)
    0x6b4: v6b4(0xdfc) = CONST 
    0x6b7: JUMP v6b4(0xdfc)

    Begin block 0xdfc
    prev=[0x683], succ=[0x6b8]
    =================================
    0xdfd: vdfd(0x0) = CONST 
    0xe00: ve00(0x0) = CONST 
    0xe03: ve03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe18: ve18 = AND ve03(0xffffffffffffffffffffffffffffffffffffffff), v6a8
    0xe19: ve19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2e: ve2e = AND ve19(0xffffffffffffffffffffffffffffffffffffffff), ve18
    0xe30: MSTORE ve00(0x0), ve2e
    0xe31: ve31(0x20) = CONST 
    0xe33: ve33(0x20) = ADD ve31(0x20), ve00(0x0)
    0xe36: MSTORE ve33(0x20), vdfd(0x0)
    0xe37: ve37(0x20) = CONST 
    0xe39: ve39(0x40) = ADD ve37(0x20), ve33(0x20)
    0xe3a: ve3a(0x0) = CONST 
    0xe3c: ve3c = SHA3 ve3a(0x0), ve39(0x40)
    0xe3d: ve3d = SLOAD ve3c
    0xe43: JUMP v685(0x6b8)

    Begin block 0x6b8
    prev=[0xdfc], succ=[]
    =================================
    0x6b9: v6b9(0x40) = CONST 
    0x6bb: v6bb = MLOAD v6b9(0x40)
    0x6bf: MSTORE v6bb, ve3d
    0x6c0: v6c0(0x20) = CONST 
    0x6c2: v6c2 = ADD v6c0(0x20), v6bb
    0x6c6: v6c6(0x40) = CONST 
    0x6c8: v6c8 = MLOAD v6c6(0x40)
    0x6cb: v6cb = SUB v6c2, v6c8
    0x6cd: RETURN v6c8, v6cb

}

function totalEthInWei()() public {
    Begin block 0x6ce
    prev=[], succ=[0x6d6, 0x6da]
    =================================
    0x6cf: v6cf = CALLVALUE 
    0x6d1: v6d1 = ISZERO v6cf
    0x6d2: v6d2(0x6da) = CONST 
    0x6d5: JUMPI v6d2(0x6da), v6d1

    Begin block 0x6d6
    prev=[0x6ce], succ=[]
    =================================
    0x6d6: v6d6(0x0) = CONST 
    0x6d9: REVERT v6d6(0x0), v6d6(0x0)

    Begin block 0x6da
    prev=[0x6ce], succ=[0xe44]
    =================================
    0x6dc: v6dc(0x6e3) = CONST 
    0x6df: v6df(0xe44) = CONST 
    0x6e2: JUMP v6df(0xe44)

    Begin block 0xe44
    prev=[0x6da], succ=[0x6e3]
    =================================
    0xe45: ve45(0x8) = CONST 
    0xe47: ve47 = SLOAD ve45(0x8)
    0xe49: JUMP v6dc(0x6e3)

    Begin block 0x6e3
    prev=[0xe44], succ=[]
    =================================
    0x6e4: v6e4(0x40) = CONST 
    0x6e6: v6e6 = MLOAD v6e4(0x40)
    0x6ea: MSTORE v6e6, ve47
    0x6eb: v6eb(0x20) = CONST 
    0x6ed: v6ed = ADD v6eb(0x20), v6e6
    0x6f1: v6f1(0x40) = CONST 
    0x6f3: v6f3 = MLOAD v6f1(0x40)
    0x6f6: v6f6 = SUB v6ed, v6f3
    0x6f8: RETURN v6f3, v6f6

}

function symbol()() public {
    Begin block 0x6f9
    prev=[], succ=[0x701, 0x705]
    =================================
    0x6fa: v6fa = CALLVALUE 
    0x6fc: v6fc = ISZERO v6fa
    0x6fd: v6fd(0x705) = CONST 
    0x700: JUMPI v6fd(0x705), v6fc

    Begin block 0x701
    prev=[0x6f9], succ=[]
    =================================
    0x701: v701(0x0) = CONST 
    0x704: REVERT v701(0x0), v701(0x0)

    Begin block 0x705
    prev=[0x6f9], succ=[0x70e]
    =================================
    0x707: v707(0x70e) = CONST 
    0x70a: v70a(0xe4a) = CONST 
    0x70d: v70d_0, v70d_1 = CALLPRIVATE v70a(0xe4a), v707(0x70e)

    Begin block 0x70e
    prev=[0x705], succ=[0x733]
    =================================
    0x70f: v70f(0x40) = CONST 
    0x711: v711 = MLOAD v70f(0x40)
    0x714: v714(0x20) = CONST 
    0x716: v716 = ADD v714(0x20), v711
    0x719: v719 = SUB v716, v711
    0x71b: MSTORE v711, v719
    0x71f: v71f = MLOAD v70d_0
    0x721: MSTORE v716, v71f
    0x722: v722(0x20) = CONST 
    0x724: v724 = ADD v722(0x20), v716
    0x728: v728 = MLOAD v70d_0
    0x72a: v72a(0x20) = CONST 
    0x72c: v72c = ADD v72a(0x20), v70d_0
    0x731: v731(0x0) = CONST 
    0x5936: v5936(0x733) = CONST 
    0x5956: JUMP v5936(0x733)

    Begin block 0x733
    prev=[0x70e, 0x73c], succ=[0x73c, 0x74e]
    =================================
    0x733_0x0: v733_0 = PHI v731(0x0), v747
    0x736: v736 = LT v733_0, v728
    0x737: v737 = ISZERO v736
    0x738: v738(0x74e) = CONST 
    0x73b: JUMPI v738(0x74e), v737

    Begin block 0x73c
    prev=[0x733], succ=[0x733]
    =================================
    0x73c_0x0: v73c_0 = PHI v731(0x0), v747
    0x73e: v73e = ADD v72c, v73c_0
    0x73f: v73f = MLOAD v73e
    0x742: v742 = ADD v724, v73c_0
    0x743: MSTORE v742, v73f
    0x744: v744(0x20) = CONST 
    0x747: v747 = ADD v73c_0, v744(0x20)
    0x74a: v74a(0x733) = CONST 
    0x74d: JUMP v74a(0x733)

    Begin block 0x74e
    prev=[0x733], succ=[0x762, 0x77b]
    =================================
    0x757: v757 = ADD v728, v724
    0x759: v759(0x1f) = CONST 
    0x75b: v75b = AND v759(0x1f), v728
    0x75d: v75d = ISZERO v75b
    0x75e: v75e(0x77b) = CONST 
    0x761: JUMPI v75e(0x77b), v75d

    Begin block 0x762
    prev=[0x74e], succ=[0x77b]
    =================================
    0x764: v764 = SUB v757, v75b
    0x766: v766 = MLOAD v764
    0x767: v767(0x1) = CONST 
    0x76a: v76a(0x20) = CONST 
    0x76c: v76c = SUB v76a(0x20), v75b
    0x76d: v76d(0x100) = CONST 
    0x770: v770 = EXP v76d(0x100), v76c
    0x771: v771 = SUB v770, v767(0x1)
    0x772: v772 = NOT v771
    0x773: v773 = AND v772, v766
    0x775: MSTORE v764, v773
    0x776: v776(0x20) = CONST 
    0x778: v778 = ADD v776(0x20), v764
    0x6336: v6336(0x77b) = CONST 
    0x6356: JUMP v6336(0x77b)

    Begin block 0x77b
    prev=[0x74e, 0x762], succ=[]
    =================================
    0x77b_0x1: v77b_1 = PHI v757, v778
    0x781: v781(0x40) = CONST 
    0x783: v783 = MLOAD v781(0x40)
    0x786: v786 = SUB v77b_1, v783
    0x788: RETURN v783, v786

}

function transfer(address,uint256)() public {
    Begin block 0x789
    prev=[], succ=[0x791, 0x795]
    =================================
    0x78a: v78a = CALLVALUE 
    0x78c: v78c = ISZERO v78a
    0x78d: v78d(0x795) = CONST 
    0x790: JUMPI v78d(0x795), v78c

    Begin block 0x791
    prev=[0x789], succ=[]
    =================================
    0x791: v791(0x0) = CONST 
    0x794: REVERT v791(0x0), v791(0x0)

    Begin block 0x795
    prev=[0x789], succ=[0x7d4]
    =================================
    0x797: v797(0x7d4) = CONST 
    0x79a: v79a(0x4) = CONST 
    0x79d: v79d = CALLDATASIZE 
    0x79e: v79e = SUB v79d, v79a(0x4)
    0x7a0: v7a0 = ADD v79a(0x4), v79e
    0x7a4: v7a4 = CALLDATALOAD v79a(0x4)
    0x7a5: v7a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ba: v7ba = AND v7a5(0xffffffffffffffffffffffffffffffffffffffff), v7a4
    0x7bc: v7bc(0x20) = CONST 
    0x7be: v7be(0x24) = ADD v7bc(0x20), v79a(0x4)
    0x7c4: v7c4 = CALLDATALOAD v7be(0x24)
    0x7c6: v7c6(0x20) = CONST 
    0x7c8: v7c8(0x44) = ADD v7c6(0x20), v7be(0x24)
    0x7d0: v7d0(0xee8) = CONST 
    0x7d3: v7d3_0 = CALLPRIVATE v7d0(0xee8), v7c4, v7ba, v797(0x7d4)

    Begin block 0x7d4
    prev=[0x795], succ=[]
    =================================
    0x7d5: v7d5(0x40) = CONST 
    0x7d7: v7d7 = MLOAD v7d5(0x40)
    0x7da: v7da = ISZERO v7d3_0
    0x7db: v7db = ISZERO v7da
    0x7dc: v7dc = ISZERO v7db
    0x7dd: v7dd = ISZERO v7dc
    0x7df: MSTORE v7d7, v7dd
    0x7e0: v7e0(0x20) = CONST 
    0x7e2: v7e2 = ADD v7e0(0x20), v7d7
    0x7e6: v7e6(0x40) = CONST 
    0x7e8: v7e8 = MLOAD v7e6(0x40)
    0x7eb: v7eb = SUB v7e2, v7e8
    0x7ed: RETURN v7e8, v7eb

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x7ee
    prev=[], succ=[0x7f6, 0x7fa]
    =================================
    0x7ef: v7ef = CALLVALUE 
    0x7f1: v7f1 = ISZERO v7ef
    0x7f2: v7f2(0x7fa) = CONST 
    0x7f5: JUMPI v7f2(0x7fa), v7f1

    Begin block 0x7f6
    prev=[0x7ee], succ=[]
    =================================
    0x7f6: v7f6(0x0) = CONST 
    0x7f9: REVERT v7f6(0x0), v7f6(0x0)

    Begin block 0x7fa
    prev=[0x7ee], succ=[0x104e]
    =================================
    0x7fc: v7fc(0x87f) = CONST 
    0x7ff: v7ff(0x4) = CONST 
    0x802: v802 = CALLDATASIZE 
    0x803: v803 = SUB v802, v7ff(0x4)
    0x805: v805 = ADD v7ff(0x4), v803
    0x809: v809 = CALLDATALOAD v7ff(0x4)
    0x80a: v80a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81f: v81f = AND v80a(0xffffffffffffffffffffffffffffffffffffffff), v809
    0x821: v821(0x20) = CONST 
    0x823: v823(0x24) = ADD v821(0x20), v7ff(0x4)
    0x829: v829 = CALLDATALOAD v823(0x24)
    0x82b: v82b(0x20) = CONST 
    0x82d: v82d(0x44) = ADD v82b(0x20), v823(0x24)
    0x833: v833 = CALLDATALOAD v82d(0x44)
    0x835: v835(0x20) = CONST 
    0x837: v837(0x64) = ADD v835(0x20), v82d(0x44)
    0x83a: v83a = ADD v7ff(0x4), v833
    0x83c: v83c = CALLDATALOAD v83a
    0x83e: v83e(0x20) = CONST 
    0x840: v840 = ADD v83e(0x20), v83a
    0x844: v844(0x1f) = CONST 
    0x846: v846 = ADD v844(0x1f), v83c
    0x847: v847(0x20) = CONST 
    0x84b: v84b = DIV v846, v847(0x20)
    0x84c: v84c = MUL v84b, v847(0x20)
    0x84d: v84d(0x20) = CONST 
    0x84f: v84f = ADD v84d(0x20), v84c
    0x850: v850(0x40) = CONST 
    0x852: v852 = MLOAD v850(0x40)
    0x855: v855 = ADD v852, v84f
    0x856: v856(0x40) = CONST 
    0x858: MSTORE v856(0x40), v855
    0x860: MSTORE v852, v83c
    0x861: v861(0x20) = CONST 
    0x863: v863 = ADD v861(0x20), v852
    0x869: CALLDATACOPY v863, v840, v83c
    0x86b: v86b = ADD v863, v83c
    0x87b: v87b(0x104e) = CONST 
    0x87e: JUMP v87b(0x104e)

    Begin block 0x104e
    prev=[0x7fa], succ=[0x1274]
    =================================
    0x104f: v104f(0x0) = CONST 
    0x1052: v1052(0x1) = CONST 
    0x1054: v1054(0x0) = CONST 
    0x1056: v1056 = CALLER 
    0x1057: v1057(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x106c: v106c = AND v1057(0xffffffffffffffffffffffffffffffffffffffff), v1056
    0x106d: v106d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1082: v1082 = AND v106d(0xffffffffffffffffffffffffffffffffffffffff), v106c
    0x1084: MSTORE v1054(0x0), v1082
    0x1085: v1085(0x20) = CONST 
    0x1087: v1087(0x20) = ADD v1085(0x20), v1054(0x0)
    0x108a: MSTORE v1087(0x20), v1052(0x1)
    0x108b: v108b(0x20) = CONST 
    0x108d: v108d(0x40) = ADD v108b(0x20), v1087(0x20)
    0x108e: v108e(0x0) = CONST 
    0x1090: v1090 = SHA3 v108e(0x0), v108d(0x40)
    0x1091: v1091(0x0) = CONST 
    0x1094: v1094(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a9: v10a9 = AND v1094(0xffffffffffffffffffffffffffffffffffffffff), v81f
    0x10aa: v10aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bf: v10bf = AND v10aa(0xffffffffffffffffffffffffffffffffffffffff), v10a9
    0x10c1: MSTORE v1091(0x0), v10bf
    0x10c2: v10c2(0x20) = CONST 
    0x10c4: v10c4(0x20) = ADD v10c2(0x20), v1091(0x0)
    0x10c7: MSTORE v10c4(0x20), v1090
    0x10c8: v10c8(0x20) = CONST 
    0x10ca: v10ca(0x40) = ADD v10c8(0x20), v10c4(0x20)
    0x10cb: v10cb(0x0) = CONST 
    0x10cd: v10cd = SHA3 v10cb(0x0), v10ca(0x40)
    0x10d0: SSTORE v10cd, v829
    0x10d3: v10d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e8: v10e8 = AND v10d3(0xffffffffffffffffffffffffffffffffffffffff), v81f
    0x10e9: v10e9 = CALLER 
    0x10ea: v10ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ff: v10ff = AND v10ea(0xffffffffffffffffffffffffffffffffffffffff), v10e9
    0x1100: v1100(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1122: v1122(0x40) = CONST 
    0x1124: v1124 = MLOAD v1122(0x40)
    0x1128: MSTORE v1124, v829
    0x1129: v1129(0x20) = CONST 
    0x112b: v112b = ADD v1129(0x20), v1124
    0x112f: v112f(0x40) = CONST 
    0x1131: v1131 = MLOAD v112f(0x40)
    0x1134: v1134 = SUB v112b, v1131
    0x1136: LOG3 v1131, v1134, v1100(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v10ff, v10e8
    0x1138: v1138(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114d: v114d = AND v1138(0xffffffffffffffffffffffffffffffffffffffff), v81f
    0x114e: v114e(0x40) = CONST 
    0x1150: v1150 = MLOAD v114e(0x40)
    0x1153: v1153(0x72656365697665417070726f76616c28616464726573732c75696e743235362c) = CONST 
    0x1175: MSTORE v1150, v1153(0x72656365697665417070726f76616c28616464726573732c75696e743235362c)
    0x1176: v1176(0x20) = CONST 
    0x1178: v1178 = ADD v1176(0x20), v1150
    0x1179: v1179(0x616464726573732c627974657329000000000000000000000000000000000000) = CONST 
    0x119b: MSTORE v1178, v1179(0x616464726573732c627974657329000000000000000000000000000000000000)
    0x119d: v119d(0x2e) = CONST 
    0x119f: v119f = ADD v119d(0x2e), v1150
    0x11a2: v11a2(0x40) = CONST 
    0x11a4: v11a4 = MLOAD v11a2(0x40)
    0x11a7: v11a7 = SUB v119f, v11a4
    0x11a9: v11a9 = SHA3 v11a4, v11a7
    0x11aa: v11aa(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11c9: v11c9 = DIV v11a9, v11aa(0x100000000000000000000000000000000000000000000000000000000)
    0x11ca: v11ca = CALLER 
    0x11cc: v11cc = ADDRESS 
    0x11ce: v11ce(0x40) = CONST 
    0x11d0: v11d0 = MLOAD v11ce(0x40)
    0x11d2: v11d2(0xffffffff) = CONST 
    0x11d7: v11d7 = AND v11d2(0xffffffff), v11c9
    0x11d8: v11d8(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11f6: v11f6 = MUL v11d8(0x100000000000000000000000000000000000000000000000000000000), v11d7
    0x11f8: MSTORE v11d0, v11f6
    0x11f9: v11f9(0x4) = CONST 
    0x11fb: v11fb = ADD v11f9(0x4), v11d0
    0x11fe: v11fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1213: v1213 = AND v11fe(0xffffffffffffffffffffffffffffffffffffffff), v11ca
    0x1214: v1214(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1229: v1229 = AND v1214(0xffffffffffffffffffffffffffffffffffffffff), v1213
    0x122b: MSTORE v11fb, v1229
    0x122c: v122c(0x20) = CONST 
    0x122e: v122e = ADD v122c(0x20), v11fb
    0x1231: MSTORE v122e, v829
    0x1232: v1232(0x20) = CONST 
    0x1234: v1234 = ADD v1232(0x20), v122e
    0x1236: v1236(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124b: v124b = AND v1236(0xffffffffffffffffffffffffffffffffffffffff), v11cc
    0x124c: v124c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1261: v1261 = AND v124c(0xffffffffffffffffffffffffffffffffffffffff), v124b
    0x1263: MSTORE v1234, v1261
    0x1264: v1264(0x20) = CONST 
    0x1266: v1266 = ADD v1264(0x20), v1234
    0x1269: v1269 = MLOAD v852
    0x126b: v126b(0x20) = CONST 
    0x126d: v126d = ADD v126b(0x20), v852
    0x1272: v1272(0x0) = CONST 
    0xdb36: vdb36(0x1274) = CONST 
    0xdb56: JUMP vdb36(0x1274)

    Begin block 0x1274
    prev=[0x104e, 0x127d], succ=[0x127d, 0x128f]
    =================================
    0x1274_0x0: v1274_0 = PHI v1272(0x0), v1288
    0x1277: v1277 = LT v1274_0, v1269
    0x1278: v1278 = ISZERO v1277
    0x1279: v1279(0x128f) = CONST 
    0x127c: JUMPI v1279(0x128f), v1278

    Begin block 0x127d
    prev=[0x1274], succ=[0x1274]
    =================================
    0x127d_0x0: v127d_0 = PHI v1272(0x0), v1288
    0x127f: v127f = ADD v126d, v127d_0
    0x1280: v1280 = MLOAD v127f
    0x1283: v1283 = ADD v1266, v127d_0
    0x1284: MSTORE v1283, v1280
    0x1285: v1285(0x20) = CONST 
    0x1288: v1288 = ADD v127d_0, v1285(0x20)
    0x128b: v128b(0x1274) = CONST 
    0x128e: JUMP v128b(0x1274)

    Begin block 0x128f
    prev=[0x1274], succ=[0x12a3, 0x12bc]
    =================================
    0x1298: v1298 = ADD v1269, v1266
    0x129a: v129a(0x1f) = CONST 
    0x129c: v129c = AND v129a(0x1f), v1269
    0x129e: v129e = ISZERO v129c
    0x129f: v129f(0x12bc) = CONST 
    0x12a2: JUMPI v129f(0x12bc), v129e

    Begin block 0x12a3
    prev=[0x128f], succ=[0x12bc]
    =================================
    0x12a5: v12a5 = SUB v1298, v129c
    0x12a7: v12a7 = MLOAD v12a5
    0x12a8: v12a8(0x1) = CONST 
    0x12ab: v12ab(0x20) = CONST 
    0x12ad: v12ad = SUB v12ab(0x20), v129c
    0x12ae: v12ae(0x100) = CONST 
    0x12b1: v12b1 = EXP v12ae(0x100), v12ad
    0x12b2: v12b2 = SUB v12b1, v12a8(0x1)
    0x12b3: v12b3 = NOT v12b2
    0x12b4: v12b4 = AND v12b3, v12a7
    0x12b6: MSTORE v12a5, v12b4
    0x12b7: v12b7(0x20) = CONST 
    0x12b9: v12b9 = ADD v12b7(0x20), v12a5
    0xe536: ve536(0x12bc) = CONST 
    0xe556: JUMP ve536(0x12bc)

    Begin block 0x12bc
    prev=[0x128f, 0x12a3], succ=[0x12dc, 0x12e0]
    =================================
    0x12bc_0x1: v12bc_1 = PHI v1298, v12b9
    0x12c4: v12c4(0x0) = CONST 
    0x12c6: v12c6(0x40) = CONST 
    0x12c8: v12c8 = MLOAD v12c6(0x40)
    0x12cb: v12cb = SUB v12bc_1, v12c8
    0x12cd: v12cd(0x0) = CONST 
    0x12d0: v12d0 = GAS 
    0x12d1: v12d1 = CALL v12d0, v114d, v12cd(0x0), v12c8, v12cb, v12c8, v12c4(0x0)
    0x12d6: v12d6 = ISZERO v12d1
    0x12d7: v12d7 = ISZERO v12d6
    0x12d8: v12d8(0x12e0) = CONST 
    0x12db: JUMPI v12d8(0x12e0), v12d7

    Begin block 0x12dc
    prev=[0x12bc], succ=[]
    =================================
    0x12dc: v12dc(0x0) = CONST 
    0x12df: REVERT v12dc(0x0), v12dc(0x0)

    Begin block 0x12e0
    prev=[0x12bc], succ=[0x87f]
    =================================
    0x12e1: v12e1(0x1) = CONST 
    0x12ea: JUMP v7fc(0x87f)

    Begin block 0x87f
    prev=[0x12e0], succ=[]
    =================================
    0x880: v880(0x40) = CONST 
    0x882: v882 = MLOAD v880(0x40)
    0x885: v885 = ISZERO v12e1(0x1)
    0x886: v886 = ISZERO v885
    0x887: v887 = ISZERO v886
    0x888: v888 = ISZERO v887
    0x88a: MSTORE v882, v888
    0x88b: v88b(0x20) = CONST 
    0x88d: v88d = ADD v88b(0x20), v882
    0x891: v891(0x40) = CONST 
    0x893: v893 = MLOAD v891(0x40)
    0x896: v896 = SUB v88d, v893
    0x898: RETURN v893, v896

}

function allowance(address,address)() public {
    Begin block 0x899
    prev=[], succ=[0x8a1, 0x8a5]
    =================================
    0x89a: v89a = CALLVALUE 
    0x89c: v89c = ISZERO v89a
    0x89d: v89d(0x8a5) = CONST 
    0x8a0: JUMPI v89d(0x8a5), v89c

    Begin block 0x8a1
    prev=[0x899], succ=[]
    =================================
    0x8a1: v8a1(0x0) = CONST 
    0x8a4: REVERT v8a1(0x0), v8a1(0x0)

    Begin block 0x8a5
    prev=[0x899], succ=[0x12eb]
    =================================
    0x8a7: v8a7(0x8fa) = CONST 
    0x8aa: v8aa(0x4) = CONST 
    0x8ad: v8ad = CALLDATASIZE 
    0x8ae: v8ae = SUB v8ad, v8aa(0x4)
    0x8b0: v8b0 = ADD v8aa(0x4), v8ae
    0x8b4: v8b4 = CALLDATALOAD v8aa(0x4)
    0x8b5: v8b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ca: v8ca = AND v8b5(0xffffffffffffffffffffffffffffffffffffffff), v8b4
    0x8cc: v8cc(0x20) = CONST 
    0x8ce: v8ce(0x24) = ADD v8cc(0x20), v8aa(0x4)
    0x8d4: v8d4 = CALLDATALOAD v8ce(0x24)
    0x8d5: v8d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ea: v8ea = AND v8d5(0xffffffffffffffffffffffffffffffffffffffff), v8d4
    0x8ec: v8ec(0x20) = CONST 
    0x8ee: v8ee(0x44) = ADD v8ec(0x20), v8ce(0x24)
    0x8f6: v8f6(0x12eb) = CONST 
    0x8f9: JUMP v8f6(0x12eb)

    Begin block 0x12eb
    prev=[0x8a5], succ=[0x8fa]
    =================================
    0x12ec: v12ec(0x0) = CONST 
    0x12ee: v12ee(0x1) = CONST 
    0x12f0: v12f0(0x0) = CONST 
    0x12f3: v12f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1308: v1308 = AND v12f3(0xffffffffffffffffffffffffffffffffffffffff), v8ca
    0x1309: v1309(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131e: v131e = AND v1309(0xffffffffffffffffffffffffffffffffffffffff), v1308
    0x1320: MSTORE v12f0(0x0), v131e
    0x1321: v1321(0x20) = CONST 
    0x1323: v1323(0x20) = ADD v1321(0x20), v12f0(0x0)
    0x1326: MSTORE v1323(0x20), v12ee(0x1)
    0x1327: v1327(0x20) = CONST 
    0x1329: v1329(0x40) = ADD v1327(0x20), v1323(0x20)
    0x132a: v132a(0x0) = CONST 
    0x132c: v132c = SHA3 v132a(0x0), v1329(0x40)
    0x132d: v132d(0x0) = CONST 
    0x1330: v1330(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1345: v1345 = AND v1330(0xffffffffffffffffffffffffffffffffffffffff), v8ea
    0x1346: v1346(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135b: v135b = AND v1346(0xffffffffffffffffffffffffffffffffffffffff), v1345
    0x135d: MSTORE v132d(0x0), v135b
    0x135e: v135e(0x20) = CONST 
    0x1360: v1360(0x20) = ADD v135e(0x20), v132d(0x0)
    0x1363: MSTORE v1360(0x20), v132c
    0x1364: v1364(0x20) = CONST 
    0x1366: v1366(0x40) = ADD v1364(0x20), v1360(0x20)
    0x1367: v1367(0x0) = CONST 
    0x1369: v1369 = SHA3 v1367(0x0), v1366(0x40)
    0x136a: v136a = SLOAD v1369
    0x1371: JUMP v8a7(0x8fa)

    Begin block 0x8fa
    prev=[0x12eb], succ=[]
    =================================
    0x8fb: v8fb(0x40) = CONST 
    0x8fd: v8fd = MLOAD v8fb(0x40)
    0x901: MSTORE v8fd, v136a
    0x902: v902(0x20) = CONST 
    0x904: v904 = ADD v902(0x20), v8fd
    0x908: v908(0x40) = CONST 
    0x90a: v90a = MLOAD v908(0x40)
    0x90d: v90d = SUB v904, v90a
    0x90f: RETURN v90a, v90d

}

function 0x910(v910arg0) private {
    Begin block 0x910
    prev=[], succ=[0x960, 0x1cacc]
    =================================
    0x911: v911(0x3) = CONST 
    0x914: v914 = SLOAD v911(0x3)
    0x915: v915(0x1) = CONST 
    0x918: v918(0x1) = CONST 
    0x91a: v91a = AND v918(0x1), v914
    0x91b: v91b = ISZERO v91a
    0x91c: v91c(0x100) = CONST 
    0x91f: v91f = MUL v91c(0x100), v91b
    0x920: v920 = SUB v91f, v915(0x1)
    0x921: v921 = AND v920, v914
    0x922: v922(0x2) = CONST 
    0x925: v925 = DIV v921, v922(0x2)
    0x927: v927(0x1f) = CONST 
    0x929: v929 = ADD v927(0x1f), v925
    0x92a: v92a(0x20) = CONST 
    0x92e: v92e = DIV v929, v92a(0x20)
    0x92f: v92f = MUL v92e, v92a(0x20)
    0x930: v930(0x20) = CONST 
    0x932: v932 = ADD v930(0x20), v92f
    0x933: v933(0x40) = CONST 
    0x935: v935 = MLOAD v933(0x40)
    0x938: v938 = ADD v935, v932
    0x939: v939(0x40) = CONST 
    0x93b: MSTORE v939(0x40), v938
    0x942: MSTORE v935, v925
    0x943: v943(0x20) = CONST 
    0x945: v945 = ADD v943(0x20), v935
    0x948: v948 = SLOAD v911(0x3)
    0x949: v949(0x1) = CONST 
    0x94c: v94c(0x1) = CONST 
    0x94e: v94e = AND v94c(0x1), v948
    0x94f: v94f = ISZERO v94e
    0x950: v950(0x100) = CONST 
    0x953: v953 = MUL v950(0x100), v94f
    0x954: v954 = SUB v953, v949(0x1)
    0x955: v955 = AND v954, v948
    0x956: v956(0x2) = CONST 
    0x959: v959 = DIV v955, v956(0x2)
    0x95b: v95b = ISZERO v959
    0x95c: v95c(0x1cacc) = CONST 
    0x95f: JUMPI v95c(0x1cacc), v95b

    Begin block 0x960
    prev=[0x910], succ=[0x968, 0x97b]
    =================================
    0x961: v961(0x1f) = CONST 
    0x963: v963 = LT v961(0x1f), v959
    0x964: v964(0x97b) = CONST 
    0x967: JUMPI v964(0x97b), v963

    Begin block 0x968
    prev=[0x960], succ=[0x1caf3]
    =================================
    0x968: v968(0x100) = CONST 
    0x96d: v96d = SLOAD v911(0x3)
    0x96e: v96e = DIV v96d, v968(0x100)
    0x96f: v96f = MUL v96e, v968(0x100)
    0x971: MSTORE v945, v96f
    0x973: v973(0x20) = CONST 
    0x975: v975 = ADD v973(0x20), v945
    0x977: v977(0x1caf3) = CONST 
    0x97a: JUMP v977(0x1caf3)

    Begin block 0x1caf3
    prev=[0x968], succ=[]
    =================================
    0x1cafa: RETURNPRIVATE v910arg0, v935, v910arg0

    Begin block 0x97b
    prev=[0x960], succ=[0x989]
    =================================
    0x97d: v97d = ADD v945, v959
    0x980: v980(0x0) = CONST 
    0x982: MSTORE v980(0x0), v911(0x3)
    0x983: v983(0x20) = CONST 
    0x985: v985(0x0) = CONST 
    0x987: v987 = SHA3 v985(0x0), v983(0x20)
    0x6d36: v6d36(0x989) = CONST 
    0x6d56: JUMP v6d36(0x989)

    Begin block 0x989
    prev=[0x97b, 0x989], succ=[0x989, 0x99d]
    =================================
    0x989_0x0: v989_0 = PHI v945, v995
    0x989_0x1: v989_1 = PHI v987, v991
    0x98b: v98b = SLOAD v989_1
    0x98d: MSTORE v989_0, v98b
    0x98f: v98f(0x1) = CONST 
    0x991: v991 = ADD v98f(0x1), v989_1
    0x993: v993(0x20) = CONST 
    0x995: v995 = ADD v993(0x20), v989_0
    0x998: v998 = GT v97d, v995
    0x999: v999(0x989) = CONST 
    0x99c: JUMPI v999(0x989), v998

    Begin block 0x99d
    prev=[0x989], succ=[0x1cc01]
    =================================
    0x99f: v99f = SUB v995, v97d
    0x9a0: v9a0(0x1f) = CONST 
    0x9a2: v9a2 = AND v9a0(0x1f), v99f
    0x9a4: v9a4 = ADD v97d, v9a2
    0x7736: v7736(0x1cc01) = CONST 
    0x7756: JUMP v7736(0x1cc01)

    Begin block 0x1cc01
    prev=[0x99d], succ=[]
    =================================
    0x1cc08: RETURNPRIVATE v910arg0, v935, v910arg0

    Begin block 0x1cacc
    prev=[0x910], succ=[]
    =================================
    0x1cad3: RETURNPRIVATE v910arg0, v935, v910arg0

}

function 0xacc(vaccarg0, vaccarg1, vaccarg2, vaccarg3) private {
    Begin block 0xacc
    prev=[], succ=[0xb17, 0xb98]
    =================================
    0xacd: vacd(0x0) = CONST 
    0xad0: vad0(0x0) = CONST 
    0xad4: vad4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae9: vae9 = AND vad4(0xffffffffffffffffffffffffffffffffffffffff), vaccarg2
    0xaea: vaea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaff: vaff = AND vaea(0xffffffffffffffffffffffffffffffffffffffff), vae9
    0xb01: MSTORE vad0(0x0), vaff
    0xb02: vb02(0x20) = CONST 
    0xb04: vb04(0x20) = ADD vb02(0x20), vad0(0x0)
    0xb07: MSTORE vb04(0x20), vad0(0x0)
    0xb08: vb08(0x20) = CONST 
    0xb0a: vb0a(0x40) = ADD vb08(0x20), vb04(0x20)
    0xb0b: vb0b(0x0) = CONST 
    0xb0d: vb0d = SHA3 vb0b(0x0), vb0a(0x40)
    0xb0e: vb0e = SLOAD vb0d
    0xb0f: vb0f = LT vb0e, vaccarg0
    0xb10: vb10 = ISZERO vb0f
    0xb12: vb12 = ISZERO vb10
    0xb13: vb13(0xb98) = CONST 
    0xb16: JUMPI vb13(0xb98), vb12

    Begin block 0xb17
    prev=[0xacc], succ=[0xb98]
    =================================
    0xb19: vb19(0x1) = CONST 
    0xb1b: vb1b(0x0) = CONST 
    0xb1e: vb1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb33: vb33 = AND vb1e(0xffffffffffffffffffffffffffffffffffffffff), vaccarg2
    0xb34: vb34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb49: vb49 = AND vb34(0xffffffffffffffffffffffffffffffffffffffff), vb33
    0xb4b: MSTORE vb1b(0x0), vb49
    0xb4c: vb4c(0x20) = CONST 
    0xb4e: vb4e(0x20) = ADD vb4c(0x20), vb1b(0x0)
    0xb51: MSTORE vb4e(0x20), vb19(0x1)
    0xb52: vb52(0x20) = CONST 
    0xb54: vb54(0x40) = ADD vb52(0x20), vb4e(0x20)
    0xb55: vb55(0x0) = CONST 
    0xb57: vb57 = SHA3 vb55(0x0), vb54(0x40)
    0xb58: vb58(0x0) = CONST 
    0xb5a: vb5a = CALLER 
    0xb5b: vb5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb70: vb70 = AND vb5b(0xffffffffffffffffffffffffffffffffffffffff), vb5a
    0xb71: vb71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb86: vb86 = AND vb71(0xffffffffffffffffffffffffffffffffffffffff), vb70
    0xb88: MSTORE vb58(0x0), vb86
    0xb89: vb89(0x20) = CONST 
    0xb8b: vb8b(0x20) = ADD vb89(0x20), vb58(0x0)
    0xb8e: MSTORE vb8b(0x20), vb57
    0xb8f: vb8f(0x20) = CONST 
    0xb91: vb91(0x40) = ADD vb8f(0x20), vb8b(0x20)
    0xb92: vb92(0x0) = CONST 
    0xb94: vb94 = SHA3 vb92(0x0), vb91(0x40)
    0xb95: vb95 = SLOAD vb94
    0xb96: vb96 = LT vb95, vaccarg0
    0xb97: vb97 = ISZERO vb96
    0x8136: v8136(0xb98) = CONST 
    0x8156: JUMP v8136(0xb98)

    Begin block 0xb98
    prev=[0xacc, 0xb17], succ=[0xb9f, 0xba4]
    =================================
    0xb98_0x0: vb98_0 = PHI vb10, vb97
    0xb9a: vb9a = ISZERO vb98_0
    0xb9b: vb9b(0xba4) = CONST 
    0xb9e: JUMPI vb9b(0xba4), vb9a

    Begin block 0xb9f
    prev=[0xb98], succ=[0xba4]
    =================================
    0xba0: vba0(0x0) = CONST 
    0xba3: vba3 = GT vaccarg0, vba0(0x0)
    0x8b36: v8b36(0xba4) = CONST 
    0x8b56: JUMP v8b36(0xba4)

    Begin block 0xba4
    prev=[0xb98, 0xb9f], succ=[0xbaa, 0xd39]
    =================================
    0xba4_0x0: vba4_0 = PHI vb10, vb97, vba3
    0xba5: vba5 = ISZERO vba4_0
    0xba6: vba6(0xd39) = CONST 
    0xba9: JUMPI vba6(0xd39), vba5

    Begin block 0xbaa
    prev=[0xba4], succ=[0x1cb1a]
    =================================
    0xbab: vbab(0x0) = CONST 
    0xbaf: vbaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc4: vbc4 = AND vbaf(0xffffffffffffffffffffffffffffffffffffffff), vaccarg1
    0xbc5: vbc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbda: vbda = AND vbc5(0xffffffffffffffffffffffffffffffffffffffff), vbc4
    0xbdc: MSTORE vbab(0x0), vbda
    0xbdd: vbdd(0x20) = CONST 
    0xbdf: vbdf(0x20) = ADD vbdd(0x20), vbab(0x0)
    0xbe2: MSTORE vbdf(0x20), vbab(0x0)
    0xbe3: vbe3(0x20) = CONST 
    0xbe5: vbe5(0x40) = ADD vbe3(0x20), vbdf(0x20)
    0xbe6: vbe6(0x0) = CONST 
    0xbe8: vbe8 = SHA3 vbe6(0x0), vbe5(0x40)
    0xbe9: vbe9(0x0) = CONST 
    0xbed: vbed = SLOAD vbe8
    0xbee: vbee = ADD vbed, vaccarg0
    0xbf4: SSTORE vbe8, vbee
    0xbf7: vbf7(0x0) = CONST 
    0xbfb: vbfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc10: vc10 = AND vbfb(0xffffffffffffffffffffffffffffffffffffffff), vaccarg2
    0xc11: vc11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc26: vc26 = AND vc11(0xffffffffffffffffffffffffffffffffffffffff), vc10
    0xc28: MSTORE vbf7(0x0), vc26
    0xc29: vc29(0x20) = CONST 
    0xc2b: vc2b(0x20) = ADD vc29(0x20), vbf7(0x0)
    0xc2e: MSTORE vc2b(0x20), vbf7(0x0)
    0xc2f: vc2f(0x20) = CONST 
    0xc31: vc31(0x40) = ADD vc2f(0x20), vc2b(0x20)
    0xc32: vc32(0x0) = CONST 
    0xc34: vc34 = SHA3 vc32(0x0), vc31(0x40)
    0xc35: vc35(0x0) = CONST 
    0xc39: vc39 = SLOAD vc34
    0xc3a: vc3a = SUB vc39, vaccarg0
    0xc40: SSTORE vc34, vc3a
    0xc43: vc43(0x1) = CONST 
    0xc45: vc45(0x0) = CONST 
    0xc48: vc48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5d: vc5d = AND vc48(0xffffffffffffffffffffffffffffffffffffffff), vaccarg2
    0xc5e: vc5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc73: vc73 = AND vc5e(0xffffffffffffffffffffffffffffffffffffffff), vc5d
    0xc75: MSTORE vc45(0x0), vc73
    0xc76: vc76(0x20) = CONST 
    0xc78: vc78(0x20) = ADD vc76(0x20), vc45(0x0)
    0xc7b: MSTORE vc78(0x20), vc43(0x1)
    0xc7c: vc7c(0x20) = CONST 
    0xc7e: vc7e(0x40) = ADD vc7c(0x20), vc78(0x20)
    0xc7f: vc7f(0x0) = CONST 
    0xc81: vc81 = SHA3 vc7f(0x0), vc7e(0x40)
    0xc82: vc82(0x0) = CONST 
    0xc84: vc84 = CALLER 
    0xc85: vc85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9a: vc9a = AND vc85(0xffffffffffffffffffffffffffffffffffffffff), vc84
    0xc9b: vc9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb0: vcb0 = AND vc9b(0xffffffffffffffffffffffffffffffffffffffff), vc9a
    0xcb2: MSTORE vc82(0x0), vcb0
    0xcb3: vcb3(0x20) = CONST 
    0xcb5: vcb5(0x20) = ADD vcb3(0x20), vc82(0x0)
    0xcb8: MSTORE vcb5(0x20), vc81
    0xcb9: vcb9(0x20) = CONST 
    0xcbb: vcbb(0x40) = ADD vcb9(0x20), vcb5(0x20)
    0xcbc: vcbc(0x0) = CONST 
    0xcbe: vcbe = SHA3 vcbc(0x0), vcbb(0x40)
    0xcbf: vcbf(0x0) = CONST 
    0xcc3: vcc3 = SLOAD vcbe
    0xcc4: vcc4 = SUB vcc3, vaccarg0
    0xcca: SSTORE vcbe, vcc4
    0xccd: vccd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce2: vce2 = AND vccd(0xffffffffffffffffffffffffffffffffffffffff), vaccarg1
    0xce4: vce4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf9: vcf9 = AND vce4(0xffffffffffffffffffffffffffffffffffffffff), vaccarg2
    0xcfa: vcfa(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd1c: vd1c(0x40) = CONST 
    0xd1e: vd1e = MLOAD vd1c(0x40)
    0xd22: MSTORE vd1e, vaccarg0
    0xd23: vd23(0x20) = CONST 
    0xd25: vd25 = ADD vd23(0x20), vd1e
    0xd29: vd29(0x40) = CONST 
    0xd2b: vd2b = MLOAD vd29(0x40)
    0xd2e: vd2e = SUB vd25, vd2b
    0xd30: LOG3 vd2b, vd2e, vcfa(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vcf9, vce2
    0xd31: vd31(0x1) = CONST 
    0xd35: vd35(0x1cb1a) = CONST 
    0xd38: JUMP vd35(0x1cb1a)

    Begin block 0x1cb1a
    prev=[0xbaa], succ=[]
    =================================
    0x1cb20: RETURNPRIVATE vaccarg3, vd31(0x1)

    Begin block 0xd39
    prev=[0xba4], succ=[0x1cc28]
    =================================
    0xd3a: vd3a(0x0) = CONST 
    0x9536: v9536(0x1cc28) = CONST 
    0x9556: JUMP v9536(0x1cc28)

    Begin block 0x1cc28
    prev=[0xd39], succ=[]
    =================================
    0x1cc2e: RETURNPRIVATE vaccarg3, vd3a(0x0)

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[0x14d, 0x151]
    =================================
    0xd1: vd1(0x0) = CONST 
    0xd3: vd3 = CALLVALUE 
    0xd4: vd4(0x8) = CONST 
    0xd6: vd6 = SLOAD vd4(0x8)
    0xd7: vd7 = ADD vd6, vd3
    0xd8: vd8(0x8) = CONST 
    0xdc: SSTORE vd8(0x8), vd7
    0xde: vde(0x7) = CONST 
    0xe0: ve0 = SLOAD vde(0x7)
    0xe1: ve1 = CALLVALUE 
    0xe2: ve2 = MUL ve1, ve0
    0xe6: ve6(0x0) = CONST 
    0xe9: ve9(0x9) = CONST 
    0xeb: veb(0x0) = CONST 
    0xee: vee = SLOAD ve9(0x9)
    0xf0: vf0(0x100) = CONST 
    0xf3: vf3(0x1) = EXP vf0(0x100), veb(0x0)
    0xf5: vf5 = DIV vee, vf3(0x1)
    0xf6: vf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b: v10b = AND vf6(0xffffffffffffffffffffffffffffffffffffffff), vf5
    0x10c: v10c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121: v121 = AND v10c(0xffffffffffffffffffffffffffffffffffffffff), v10b
    0x122: v122(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137: v137 = AND v122(0xffffffffffffffffffffffffffffffffffffffff), v121
    0x139: MSTORE ve6(0x0), v137
    0x13a: v13a(0x20) = CONST 
    0x13c: v13c(0x20) = ADD v13a(0x20), ve6(0x0)
    0x13f: MSTORE v13c(0x20), ve6(0x0)
    0x140: v140(0x20) = CONST 
    0x142: v142(0x40) = ADD v140(0x20), v13c(0x20)
    0x143: v143(0x0) = CONST 
    0x145: v145 = SHA3 v143(0x0), v142(0x40)
    0x146: v146 = SLOAD v145
    0x147: v147 = LT v146, ve2
    0x148: v148 = ISZERO v147
    0x149: v149(0x151) = CONST 
    0x14c: JUMPI v149(0x151), v148

    Begin block 0x14d
    prev=[0xd0], succ=[0x38c]
    =================================
    0x14d: v14d(0x38c) = CONST 
    0x150: JUMP v14d(0x38c)

    Begin block 0x38c
    prev=[0x14d, 0x38a], succ=[]
    =================================
    0x38e: STOP 

    Begin block 0x151
    prev=[0xd0], succ=[0x381, 0x38a]
    =================================
    0x153: v153(0x0) = CONST 
    0x156: v156(0x9) = CONST 
    0x158: v158(0x0) = CONST 
    0x15b: v15b = SLOAD v156(0x9)
    0x15d: v15d(0x100) = CONST 
    0x160: v160(0x1) = EXP v15d(0x100), v158(0x0)
    0x162: v162 = DIV v15b, v160(0x1)
    0x163: v163(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x178: v178 = AND v163(0xffffffffffffffffffffffffffffffffffffffff), v162
    0x179: v179(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e: v18e = AND v179(0xffffffffffffffffffffffffffffffffffffffff), v178
    0x18f: v18f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4: v1a4 = AND v18f(0xffffffffffffffffffffffffffffffffffffffff), v18e
    0x1a6: MSTORE v153(0x0), v1a4
    0x1a7: v1a7(0x20) = CONST 
    0x1a9: v1a9(0x20) = ADD v1a7(0x20), v153(0x0)
    0x1ac: MSTORE v1a9(0x20), v153(0x0)
    0x1ad: v1ad(0x20) = CONST 
    0x1af: v1af(0x40) = ADD v1ad(0x20), v1a9(0x20)
    0x1b0: v1b0(0x0) = CONST 
    0x1b2: v1b2 = SHA3 v1b0(0x0), v1af(0x40)
    0x1b3: v1b3 = SLOAD v1b2
    0x1b4: v1b4 = SUB v1b3, ve2
    0x1b5: v1b5(0x0) = CONST 
    0x1b8: v1b8(0x9) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: v1bd = SLOAD v1b8(0x9)
    0x1bf: v1bf(0x100) = CONST 
    0x1c2: v1c2(0x1) = EXP v1bf(0x100), v1ba(0x0)
    0x1c4: v1c4 = DIV v1bd, v1c2(0x1)
    0x1c5: v1c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da: v1da = AND v1c5(0xffffffffffffffffffffffffffffffffffffffff), v1c4
    0x1db: v1db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f0: v1f0 = AND v1db(0xffffffffffffffffffffffffffffffffffffffff), v1da
    0x1f1: v1f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x206: v206 = AND v1f1(0xffffffffffffffffffffffffffffffffffffffff), v1f0
    0x208: MSTORE v1b5(0x0), v206
    0x209: v209(0x20) = CONST 
    0x20b: v20b(0x20) = ADD v209(0x20), v1b5(0x0)
    0x20e: MSTORE v20b(0x20), v1b5(0x0)
    0x20f: v20f(0x20) = CONST 
    0x211: v211(0x40) = ADD v20f(0x20), v20b(0x20)
    0x212: v212(0x0) = CONST 
    0x214: v214 = SHA3 v212(0x0), v211(0x40)
    0x217: SSTORE v214, v1b4
    0x21a: v21a(0x0) = CONST 
    0x21d: v21d = CALLER 
    0x21e: v21e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x233: v233 = AND v21e(0xffffffffffffffffffffffffffffffffffffffff), v21d
    0x234: v234(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x249: v249 = AND v234(0xffffffffffffffffffffffffffffffffffffffff), v233
    0x24b: MSTORE v21a(0x0), v249
    0x24c: v24c(0x20) = CONST 
    0x24e: v24e(0x20) = ADD v24c(0x20), v21a(0x0)
    0x251: MSTORE v24e(0x20), v21a(0x0)
    0x252: v252(0x20) = CONST 
    0x254: v254(0x40) = ADD v252(0x20), v24e(0x20)
    0x255: v255(0x0) = CONST 
    0x257: v257 = SHA3 v255(0x0), v254(0x40)
    0x258: v258 = SLOAD v257
    0x259: v259 = ADD v258, ve2
    0x25a: v25a(0x0) = CONST 
    0x25d: v25d = CALLER 
    0x25e: v25e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x273: v273 = AND v25e(0xffffffffffffffffffffffffffffffffffffffff), v25d
    0x274: v274(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x289: v289 = AND v274(0xffffffffffffffffffffffffffffffffffffffff), v273
    0x28b: MSTORE v25a(0x0), v289
    0x28c: v28c(0x20) = CONST 
    0x28e: v28e(0x20) = ADD v28c(0x20), v25a(0x0)
    0x291: MSTORE v28e(0x20), v25a(0x0)
    0x292: v292(0x20) = CONST 
    0x294: v294(0x40) = ADD v292(0x20), v28e(0x20)
    0x295: v295(0x0) = CONST 
    0x297: v297 = SHA3 v295(0x0), v294(0x40)
    0x29a: SSTORE v297, v259
    0x29c: v29c = CALLER 
    0x29d: v29d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b2: v2b2 = AND v29d(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0x2b3: v2b3(0x9) = CONST 
    0x2b5: v2b5(0x0) = CONST 
    0x2b8: v2b8 = SLOAD v2b3(0x9)
    0x2ba: v2ba(0x100) = CONST 
    0x2bd: v2bd(0x1) = EXP v2ba(0x100), v2b5(0x0)
    0x2bf: v2bf = DIV v2b8, v2bd(0x1)
    0x2c0: v2c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d5: v2d5 = AND v2c0(0xffffffffffffffffffffffffffffffffffffffff), v2bf
    0x2d6: v2d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2eb: v2eb = AND v2d6(0xffffffffffffffffffffffffffffffffffffffff), v2d5
    0x2ec: v2ec(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x314: MSTORE v310, ve2
    0x315: v315(0x20) = CONST 
    0x317: v317 = ADD v315(0x20), v310
    0x31b: v31b(0x40) = CONST 
    0x31d: v31d = MLOAD v31b(0x40)
    0x320: v320 = SUB v317, v31d
    0x322: LOG3 v31d, v320, v2ec(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2eb, v2b2
    0x323: v323(0x9) = CONST 
    0x325: v325(0x0) = CONST 
    0x328: v328 = SLOAD v323(0x9)
    0x32a: v32a(0x100) = CONST 
    0x32d: v32d(0x1) = EXP v32a(0x100), v325(0x0)
    0x32f: v32f = DIV v328, v32d(0x1)
    0x330: v330(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x345: v345 = AND v330(0xffffffffffffffffffffffffffffffffffffffff), v32f
    0x346: v346(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35b: v35b = AND v346(0xffffffffffffffffffffffffffffffffffffffff), v345
    0x35c: v35c(0x8fc) = CONST 
    0x35f: v35f = CALLVALUE 
    0x362: v362 = ISZERO v35f
    0x363: v363 = MUL v362, v35c(0x8fc)
    0x365: v365(0x40) = CONST 
    0x367: v367 = MLOAD v365(0x40)
    0x368: v368(0x0) = CONST 
    0x36a: v36a(0x40) = CONST 
    0x36c: v36c = MLOAD v36a(0x40)
    0x36f: v36f = SUB v367, v36c
    0x374: v374 = CALL v363, v35b, v35f, v36c, v36f, v36c, v368(0x0)
    0x37a: v37a = ISZERO v374
    0x37c: v37c = ISZERO v37a
    0x37d: v37d(0x38a) = CONST 
    0x380: JUMPI v37d(0x38a), v37c

    Begin block 0x381
    prev=[0x151], succ=[]
    =================================
    0x381: v381 = RETURNDATASIZE 
    0x382: v382(0x0) = CONST 
    0x385: RETURNDATACOPY v382(0x0), v382(0x0), v381
    0x386: v386 = RETURNDATASIZE 
    0x387: v387(0x0) = CONST 
    0x389: REVERT v387(0x0), v386

    Begin block 0x38a
    prev=[0x151], succ=[0x38c]
    =================================
    0x2736: v2736(0x38c) = CONST 
    0x2756: JUMP v2736(0x38c)

}

function 0xd58(vd58arg0) private {
    Begin block 0xd58
    prev=[], succ=[0xda8, 0x1cb40]
    =================================
    0xd59: vd59(0x6) = CONST 
    0xd5c: vd5c = SLOAD vd59(0x6)
    0xd5d: vd5d(0x1) = CONST 
    0xd60: vd60(0x1) = CONST 
    0xd62: vd62 = AND vd60(0x1), vd5c
    0xd63: vd63 = ISZERO vd62
    0xd64: vd64(0x100) = CONST 
    0xd67: vd67 = MUL vd64(0x100), vd63
    0xd68: vd68 = SUB vd67, vd5d(0x1)
    0xd69: vd69 = AND vd68, vd5c
    0xd6a: vd6a(0x2) = CONST 
    0xd6d: vd6d = DIV vd69, vd6a(0x2)
    0xd6f: vd6f(0x1f) = CONST 
    0xd71: vd71 = ADD vd6f(0x1f), vd6d
    0xd72: vd72(0x20) = CONST 
    0xd76: vd76 = DIV vd71, vd72(0x20)
    0xd77: vd77 = MUL vd76, vd72(0x20)
    0xd78: vd78(0x20) = CONST 
    0xd7a: vd7a = ADD vd78(0x20), vd77
    0xd7b: vd7b(0x40) = CONST 
    0xd7d: vd7d = MLOAD vd7b(0x40)
    0xd80: vd80 = ADD vd7d, vd7a
    0xd81: vd81(0x40) = CONST 
    0xd83: MSTORE vd81(0x40), vd80
    0xd8a: MSTORE vd7d, vd6d
    0xd8b: vd8b(0x20) = CONST 
    0xd8d: vd8d = ADD vd8b(0x20), vd7d
    0xd90: vd90 = SLOAD vd59(0x6)
    0xd91: vd91(0x1) = CONST 
    0xd94: vd94(0x1) = CONST 
    0xd96: vd96 = AND vd94(0x1), vd90
    0xd97: vd97 = ISZERO vd96
    0xd98: vd98(0x100) = CONST 
    0xd9b: vd9b = MUL vd98(0x100), vd97
    0xd9c: vd9c = SUB vd9b, vd91(0x1)
    0xd9d: vd9d = AND vd9c, vd90
    0xd9e: vd9e(0x2) = CONST 
    0xda1: vda1 = DIV vd9d, vd9e(0x2)
    0xda3: vda3 = ISZERO vda1
    0xda4: vda4(0x1cb40) = CONST 
    0xda7: JUMPI vda4(0x1cb40), vda3

    Begin block 0xda8
    prev=[0xd58], succ=[0xdb0, 0xdc3]
    =================================
    0xda9: vda9(0x1f) = CONST 
    0xdab: vdab = LT vda9(0x1f), vda1
    0xdac: vdac(0xdc3) = CONST 
    0xdaf: JUMPI vdac(0xdc3), vdab

    Begin block 0xdb0
    prev=[0xda8], succ=[0x1cb67]
    =================================
    0xdb0: vdb0(0x100) = CONST 
    0xdb5: vdb5 = SLOAD vd59(0x6)
    0xdb6: vdb6 = DIV vdb5, vdb0(0x100)
    0xdb7: vdb7 = MUL vdb6, vdb0(0x100)
    0xdb9: MSTORE vd8d, vdb7
    0xdbb: vdbb(0x20) = CONST 
    0xdbd: vdbd = ADD vdbb(0x20), vd8d
    0xdbf: vdbf(0x1cb67) = CONST 
    0xdc2: JUMP vdbf(0x1cb67)

    Begin block 0x1cb67
    prev=[0xdb0], succ=[]
    =================================
    0x1cb6e: RETURNPRIVATE vd58arg0, vd7d, vd58arg0

    Begin block 0xdc3
    prev=[0xda8], succ=[0xdd1]
    =================================
    0xdc5: vdc5 = ADD vd8d, vda1
    0xdc8: vdc8(0x0) = CONST 
    0xdca: MSTORE vdc8(0x0), vd59(0x6)
    0xdcb: vdcb(0x20) = CONST 
    0xdcd: vdcd(0x0) = CONST 
    0xdcf: vdcf = SHA3 vdcd(0x0), vdcb(0x20)
    0x9f36: v9f36(0xdd1) = CONST 
    0x9f56: JUMP v9f36(0xdd1)

    Begin block 0xdd1
    prev=[0xdc3, 0xdd1], succ=[0xdd1, 0xde5]
    =================================
    0xdd1_0x0: vdd1_0 = PHI vd8d, vddd
    0xdd1_0x1: vdd1_1 = PHI vdcf, vdd9
    0xdd3: vdd3 = SLOAD vdd1_1
    0xdd5: MSTORE vdd1_0, vdd3
    0xdd7: vdd7(0x1) = CONST 
    0xdd9: vdd9 = ADD vdd7(0x1), vdd1_1
    0xddb: vddb(0x20) = CONST 
    0xddd: vddd = ADD vddb(0x20), vdd1_0
    0xde0: vde0 = GT vdc5, vddd
    0xde1: vde1(0xdd1) = CONST 
    0xde4: JUMPI vde1(0xdd1), vde0

    Begin block 0xde5
    prev=[0xdd1], succ=[0x1cc75]
    =================================
    0xde7: vde7 = SUB vddd, vdc5
    0xde8: vde8(0x1f) = CONST 
    0xdea: vdea = AND vde8(0x1f), vde7
    0xdec: vdec = ADD vdc5, vdea
    0xa936: va936(0x1cc75) = CONST 
    0xa956: JUMP va936(0x1cc75)

    Begin block 0x1cc75
    prev=[0xde5], succ=[]
    =================================
    0x1cc7c: RETURNPRIVATE vd58arg0, vd7d, vd58arg0

    Begin block 0x1cb40
    prev=[0xd58], succ=[]
    =================================
    0x1cb47: RETURNPRIVATE vd58arg0, vd7d, vd58arg0

}

function 0xe4a(ve4aarg0) private {
    Begin block 0xe4a
    prev=[], succ=[0xe9a, 0x1cb8e]
    =================================
    0xe4b: ve4b(0x5) = CONST 
    0xe4e: ve4e = SLOAD ve4b(0x5)
    0xe4f: ve4f(0x1) = CONST 
    0xe52: ve52(0x1) = CONST 
    0xe54: ve54 = AND ve52(0x1), ve4e
    0xe55: ve55 = ISZERO ve54
    0xe56: ve56(0x100) = CONST 
    0xe59: ve59 = MUL ve56(0x100), ve55
    0xe5a: ve5a = SUB ve59, ve4f(0x1)
    0xe5b: ve5b = AND ve5a, ve4e
    0xe5c: ve5c(0x2) = CONST 
    0xe5f: ve5f = DIV ve5b, ve5c(0x2)
    0xe61: ve61(0x1f) = CONST 
    0xe63: ve63 = ADD ve61(0x1f), ve5f
    0xe64: ve64(0x20) = CONST 
    0xe68: ve68 = DIV ve63, ve64(0x20)
    0xe69: ve69 = MUL ve68, ve64(0x20)
    0xe6a: ve6a(0x20) = CONST 
    0xe6c: ve6c = ADD ve6a(0x20), ve69
    0xe6d: ve6d(0x40) = CONST 
    0xe6f: ve6f = MLOAD ve6d(0x40)
    0xe72: ve72 = ADD ve6f, ve6c
    0xe73: ve73(0x40) = CONST 
    0xe75: MSTORE ve73(0x40), ve72
    0xe7c: MSTORE ve6f, ve5f
    0xe7d: ve7d(0x20) = CONST 
    0xe7f: ve7f = ADD ve7d(0x20), ve6f
    0xe82: ve82 = SLOAD ve4b(0x5)
    0xe83: ve83(0x1) = CONST 
    0xe86: ve86(0x1) = CONST 
    0xe88: ve88 = AND ve86(0x1), ve82
    0xe89: ve89 = ISZERO ve88
    0xe8a: ve8a(0x100) = CONST 
    0xe8d: ve8d = MUL ve8a(0x100), ve89
    0xe8e: ve8e = SUB ve8d, ve83(0x1)
    0xe8f: ve8f = AND ve8e, ve82
    0xe90: ve90(0x2) = CONST 
    0xe93: ve93 = DIV ve8f, ve90(0x2)
    0xe95: ve95 = ISZERO ve93
    0xe96: ve96(0x1cb8e) = CONST 
    0xe99: JUMPI ve96(0x1cb8e), ve95

    Begin block 0xe9a
    prev=[0xe4a], succ=[0xea2, 0xeb5]
    =================================
    0xe9b: ve9b(0x1f) = CONST 
    0xe9d: ve9d = LT ve9b(0x1f), ve93
    0xe9e: ve9e(0xeb5) = CONST 
    0xea1: JUMPI ve9e(0xeb5), ve9d

    Begin block 0xea2
    prev=[0xe9a], succ=[0x1cbb5]
    =================================
    0xea2: vea2(0x100) = CONST 
    0xea7: vea7 = SLOAD ve4b(0x5)
    0xea8: vea8 = DIV vea7, vea2(0x100)
    0xea9: vea9 = MUL vea8, vea2(0x100)
    0xeab: MSTORE ve7f, vea9
    0xead: vead(0x20) = CONST 
    0xeaf: veaf = ADD vead(0x20), ve7f
    0xeb1: veb1(0x1cbb5) = CONST 
    0xeb4: JUMP veb1(0x1cbb5)

    Begin block 0x1cbb5
    prev=[0xea2], succ=[]
    =================================
    0x1cbbc: RETURNPRIVATE ve4aarg0, ve6f, ve4aarg0

    Begin block 0xeb5
    prev=[0xe9a], succ=[0xec3]
    =================================
    0xeb7: veb7 = ADD ve7f, ve93
    0xeba: veba(0x0) = CONST 
    0xebc: MSTORE veba(0x0), ve4b(0x5)
    0xebd: vebd(0x20) = CONST 
    0xebf: vebf(0x0) = CONST 
    0xec1: vec1 = SHA3 vebf(0x0), vebd(0x20)
    0xb336: vb336(0xec3) = CONST 
    0xb356: JUMP vb336(0xec3)

    Begin block 0xec3
    prev=[0xeb5, 0xec3], succ=[0xec3, 0xed7]
    =================================
    0xec3_0x0: vec3_0 = PHI ve7f, vecf
    0xec3_0x1: vec3_1 = PHI vec1, vecb
    0xec5: vec5 = SLOAD vec3_1
    0xec7: MSTORE vec3_0, vec5
    0xec9: vec9(0x1) = CONST 
    0xecb: vecb = ADD vec9(0x1), vec3_1
    0xecd: vecd(0x20) = CONST 
    0xecf: vecf = ADD vecd(0x20), vec3_0
    0xed2: ved2 = GT veb7, vecf
    0xed3: ved3(0xec3) = CONST 
    0xed6: JUMPI ved3(0xec3), ved2

    Begin block 0xed7
    prev=[0xec3], succ=[0x1cc4e]
    =================================
    0xed9: ved9 = SUB vecf, veb7
    0xeda: veda(0x1f) = CONST 
    0xedc: vedc = AND veda(0x1f), ved9
    0xede: vede = ADD veb7, vedc
    0xbd36: vbd36(0x1cc4e) = CONST 
    0xbd56: JUMP vbd36(0x1cc4e)

    Begin block 0x1cc4e
    prev=[0xed7], succ=[]
    =================================
    0x1cc55: RETURNPRIVATE ve4aarg0, ve6f, ve4aarg0

    Begin block 0x1cb8e
    prev=[0xe4a], succ=[]
    =================================
    0x1cb95: RETURNPRIVATE ve4aarg0, ve6f, ve4aarg0

}

function 0xee8(vee8arg0, vee8arg1, vee8arg2) private {
    Begin block 0xee8
    prev=[], succ=[0xf33, 0xf38]
    =================================
    0xee9: vee9(0x0) = CONST 
    0xeec: veec(0x0) = CONST 
    0xeef: veef = CALLER 
    0xef0: vef0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf05: vf05 = AND vef0(0xffffffffffffffffffffffffffffffffffffffff), veef
    0xf06: vf06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1b: vf1b = AND vf06(0xffffffffffffffffffffffffffffffffffffffff), vf05
    0xf1d: MSTORE veec(0x0), vf1b
    0xf1e: vf1e(0x20) = CONST 
    0xf20: vf20(0x20) = ADD vf1e(0x20), veec(0x0)
    0xf23: MSTORE vf20(0x20), veec(0x0)
    0xf24: vf24(0x20) = CONST 
    0xf26: vf26(0x40) = ADD vf24(0x20), vf20(0x20)
    0xf27: vf27(0x0) = CONST 
    0xf29: vf29 = SHA3 vf27(0x0), vf26(0x40)
    0xf2a: vf2a = SLOAD vf29
    0xf2b: vf2b = LT vf2a, vee8arg0
    0xf2c: vf2c = ISZERO vf2b
    0xf2e: vf2e = ISZERO vf2c
    0xf2f: vf2f(0xf38) = CONST 
    0xf32: JUMPI vf2f(0xf38), vf2e

    Begin block 0xf33
    prev=[0xee8], succ=[0xf38]
    =================================
    0xf34: vf34(0x0) = CONST 
    0xf37: vf37 = GT vee8arg0, vf34(0x0)
    0xc736: vc736(0xf38) = CONST 
    0xc756: JUMP vc736(0xf38)

    Begin block 0xf38
    prev=[0xee8, 0xf33], succ=[0xf3e, 0x1043]
    =================================
    0xf38_0x0: vf38_0 = PHI vf2c, vf37
    0xf39: vf39 = ISZERO vf38_0
    0xf3a: vf3a(0x1043) = CONST 
    0xf3d: JUMPI vf3a(0x1043), vf39

    Begin block 0xf3e
    prev=[0xf38], succ=[0x1cbdc]
    =================================
    0xf3f: vf3f(0x0) = CONST 
    0xf42: vf42 = CALLER 
    0xf43: vf43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf58: vf58 = AND vf43(0xffffffffffffffffffffffffffffffffffffffff), vf42
    0xf59: vf59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6e: vf6e = AND vf59(0xffffffffffffffffffffffffffffffffffffffff), vf58
    0xf70: MSTORE vf3f(0x0), vf6e
    0xf71: vf71(0x20) = CONST 
    0xf73: vf73(0x20) = ADD vf71(0x20), vf3f(0x0)
    0xf76: MSTORE vf73(0x20), vf3f(0x0)
    0xf77: vf77(0x20) = CONST 
    0xf79: vf79(0x40) = ADD vf77(0x20), vf73(0x20)
    0xf7a: vf7a(0x0) = CONST 
    0xf7c: vf7c = SHA3 vf7a(0x0), vf79(0x40)
    0xf7d: vf7d(0x0) = CONST 
    0xf81: vf81 = SLOAD vf7c
    0xf82: vf82 = SUB vf81, vee8arg0
    0xf88: SSTORE vf7c, vf82
    0xf8b: vf8b(0x0) = CONST 
    0xf8f: vf8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa4: vfa4 = AND vf8f(0xffffffffffffffffffffffffffffffffffffffff), vee8arg1
    0xfa5: vfa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfba: vfba = AND vfa5(0xffffffffffffffffffffffffffffffffffffffff), vfa4
    0xfbc: MSTORE vf8b(0x0), vfba
    0xfbd: vfbd(0x20) = CONST 
    0xfbf: vfbf(0x20) = ADD vfbd(0x20), vf8b(0x0)
    0xfc2: MSTORE vfbf(0x20), vf8b(0x0)
    0xfc3: vfc3(0x20) = CONST 
    0xfc5: vfc5(0x40) = ADD vfc3(0x20), vfbf(0x20)
    0xfc6: vfc6(0x0) = CONST 
    0xfc8: vfc8 = SHA3 vfc6(0x0), vfc5(0x40)
    0xfc9: vfc9(0x0) = CONST 
    0xfcd: vfcd = SLOAD vfc8
    0xfce: vfce = ADD vfcd, vee8arg0
    0xfd4: SSTORE vfc8, vfce
    0xfd7: vfd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfec: vfec = AND vfd7(0xffffffffffffffffffffffffffffffffffffffff), vee8arg1
    0xfed: vfed = CALLER 
    0xfee: vfee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1003: v1003 = AND vfee(0xffffffffffffffffffffffffffffffffffffffff), vfed
    0x1004: v1004(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1026: v1026(0x40) = CONST 
    0x1028: v1028 = MLOAD v1026(0x40)
    0x102c: MSTORE v1028, vee8arg0
    0x102d: v102d(0x20) = CONST 
    0x102f: v102f = ADD v102d(0x20), v1028
    0x1033: v1033(0x40) = CONST 
    0x1035: v1035 = MLOAD v1033(0x40)
    0x1038: v1038 = SUB v102f, v1035
    0x103a: LOG3 v1035, v1038, v1004(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1003, vfec
    0x103b: v103b(0x1) = CONST 
    0x103f: v103f(0x1cbdc) = CONST 
    0x1042: JUMP v103f(0x1cbdc)

    Begin block 0x1cbdc
    prev=[0xf3e], succ=[]
    =================================
    0x1cbe1: RETURNPRIVATE vee8arg2, v103b(0x1)

    Begin block 0x1043
    prev=[0xf38], succ=[0x1cc9c]
    =================================
    0x1044: v1044(0x0) = CONST 
    0xd136: vd136(0x1cc9c) = CONST 
    0xd156: JUMP vd136(0x1cc9c)

    Begin block 0x1cc9c
    prev=[0x1043], succ=[]
    =================================
    0x1cca1: RETURNPRIVATE vee8arg2, v1044(0x0)

}

