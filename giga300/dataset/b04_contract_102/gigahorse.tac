// ---- Gigahorse recovered facts ----
// Contract: b04_contract_102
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
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x42d32]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x39732: v39732(0x42d32) = CONST 
    0x39752: JUMPI v39732(0x42d32), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x43732]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x3a132: v3a132(0x43732) = CONST 
    0x3a152: JUMPI v3a132(0x43732), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x44132]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x3ab32: v3ab32(0x44132) = CONST 
    0x3ab52: JUMPI v3ab32(0x44132), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x44b32]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x3b532: v3b532(0x44b32) = CONST 
    0x3b552: JUMPI v3b532(0x44b32), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x45532]
    =================================
    0x58: v58(0x2194f3a2) = CONST 
    0x5d: v5d = EQ v58(0x2194f3a2), v35
    0x3bf32: v3bf32(0x45532) = CONST 
    0x3bf52: JUMPI v3bf32(0x45532), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x45f32]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x3c932: v3c932(0x45f32) = CONST 
    0x3c952: JUMPI v3c932(0x45f32), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x46932]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x3d332: v3d332(0x46932) = CONST 
    0x3d352: JUMPI v3d332(0x46932), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x47332]
    =================================
    0x79: v79(0x54fd4d50) = CONST 
    0x7e: v7e = EQ v79(0x54fd4d50), v35
    0x3dd32: v3dd32(0x47332) = CONST 
    0x3dd52: JUMPI v3dd32(0x47332), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x47d32]
    =================================
    0x84: v84(0x65f2bc2e) = CONST 
    0x89: v89 = EQ v84(0x65f2bc2e), v35
    0x3e732: v3e732(0x47d32) = CONST 
    0x3e752: JUMPI v3e732(0x47d32), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x48732]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x3f132: v3f132(0x48732) = CONST 
    0x3f152: JUMPI v3f132(0x48732), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x49132]
    =================================
    0x9a: v9a(0x933ba413) = CONST 
    0x9f: v9f = EQ v9a(0x933ba413), v35
    0x3fb32: v3fb32(0x49132) = CONST 
    0x3fb52: JUMPI v3fb32(0x49132), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x49b32]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x40532: v40532(0x49b32) = CONST 
    0x40552: JUMPI v40532(0x49b32), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4a532]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x40f32: v40f32(0x4a532) = CONST 
    0x40f52: JUMPI v40f32(0x4a532), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4af32]
    =================================
    0xbb: vbb(0xcae9ca51) = CONST 
    0xc0: vc0 = EQ vbb(0xcae9ca51), v35
    0x41932: v41932(0x4af32) = CONST 
    0x41952: JUMPI v41932(0x4af32), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x42d32, 0x4b932]
    =================================
    0xc6: vc6(0xdd62ed3e) = CONST 
    0xcb: vcb = EQ vc6(0xdd62ed3e), v35
    0x42332: v42332(0x4b932) = CONST 
    0x42352: JUMPI v42332(0x4b932), vcb

    Begin block 0x42d32
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x42d52: v42d52(0xd0) = CONST 
    0x42d72: CALLPRIVATE v42d52(0xd0)

    Begin block 0x4b932
    prev=[0xc5], succ=[]
    =================================
    0x4b952: v4b952(0x848) = CONST 
    0x4b972: CALLPRIVATE v4b952(0x848)

    Begin block 0x4af32
    prev=[0xba], succ=[]
    =================================
    0x4af52: v4af52(0x7ab) = CONST 
    0x4af72: CALLPRIVATE v4af52(0x7ab)

    Begin block 0x4a532
    prev=[0xaf], succ=[]
    =================================
    0x4a552: v4a552(0x751) = CONST 
    0x4a572: CALLPRIVATE v4a552(0x751)

    Begin block 0x49b32
    prev=[0xa4], succ=[]
    =================================
    0x49b52: v49b52(0x6c3) = CONST 
    0x49b72: CALLPRIVATE v49b52(0x6c3)

    Begin block 0x49132
    prev=[0x99], succ=[]
    =================================
    0x49152: v49152(0x69a) = CONST 
    0x49172: CALLPRIVATE v49152(0x69a)

    Begin block 0x48732
    prev=[0x8e], succ=[]
    =================================
    0x48752: v48752(0x64d) = CONST 
    0x48772: CALLPRIVATE v48752(0x64d)

    Begin block 0x47d32
    prev=[0x83], succ=[]
    =================================
    0x47d52: v47d52(0x624) = CONST 
    0x47d72: CALLPRIVATE v47d52(0x624)

    Begin block 0x47332
    prev=[0x78], succ=[]
    =================================
    0x47352: v47352(0x596) = CONST 
    0x47372: CALLPRIVATE v47352(0x596)

    Begin block 0x46932
    prev=[0x6d], succ=[]
    =================================
    0x46952: v46952(0x567) = CONST 
    0x46972: CALLPRIVATE v46952(0x567)

    Begin block 0x45f32
    prev=[0x62], succ=[]
    =================================
    0x45f52: v45f52(0x4ee) = CONST 
    0x45f72: CALLPRIVATE v45f52(0x4ee)

    Begin block 0x45532
    prev=[0x57], succ=[]
    =================================
    0x45552: v45552(0x499) = CONST 
    0x45572: CALLPRIVATE v45552(0x499)

    Begin block 0x44b32
    prev=[0x4c], succ=[]
    =================================
    0x44b52: v44b52(0x470) = CONST 
    0x44b72: CALLPRIVATE v44b52(0x470)

    Begin block 0x44132
    prev=[0x41], succ=[]
    =================================
    0x44152: v44152(0x416) = CONST 
    0x44172: CALLPRIVATE v44152(0x416)

    Begin block 0x43732
    prev=[0xd], succ=[]
    =================================
    0x43752: v43752(0x388) = CONST 
    0x43772: CALLPRIVATE v43752(0x388)

}

function name()() public {
    Begin block 0x388
    prev=[], succ=[0x38f, 0x393]
    =================================
    0x389: v389 = CALLVALUE 
    0x38a: v38a = ISZERO v389
    0x38b: v38b(0x393) = CONST 
    0x38e: JUMPI v38b(0x393), v38a

    Begin block 0x38f
    prev=[0x388], succ=[]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: REVERT v38f(0x0), v38f(0x0)

    Begin block 0x393
    prev=[0x388], succ=[0x39b]
    =================================
    0x394: v394(0x39b) = CONST 
    0x397: v397(0x8b4) = CONST 
    0x39a: v39a_0, v39a_1 = CALLPRIVATE v397(0x8b4), v394(0x39b)

    Begin block 0x39b
    prev=[0x393], succ=[0x3c0]
    =================================
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a1: v3a1(0x20) = CONST 
    0x3a3: v3a3 = ADD v3a1(0x20), v39e
    0x3a6: v3a6 = SUB v3a3, v39e
    0x3a8: MSTORE v39e, v3a6
    0x3ac: v3ac = MLOAD v39a_0
    0x3ae: MSTORE v3a3, v3ac
    0x3af: v3af(0x20) = CONST 
    0x3b1: v3b1 = ADD v3af(0x20), v3a3
    0x3b5: v3b5 = MLOAD v39a_0
    0x3b7: v3b7(0x20) = CONST 
    0x3b9: v3b9 = ADD v3b7(0x20), v39a_0
    0x3be: v3be(0x0) = CONST 
    0x30aa: v30aa(0x3c0) = CONST 
    0x30ca: JUMP v30aa(0x3c0)

    Begin block 0x3c0
    prev=[0x39b, 0x3c9], succ=[0x3c9, 0x3db]
    =================================
    0x3c0_0x0: v3c0_0 = PHI v3be(0x0), v3d4
    0x3c3: v3c3 = LT v3c0_0, v3b5
    0x3c4: v3c4 = ISZERO v3c3
    0x3c5: v3c5(0x3db) = CONST 
    0x3c8: JUMPI v3c5(0x3db), v3c4

    Begin block 0x3c9
    prev=[0x3c0], succ=[0x3c0]
    =================================
    0x3c9_0x0: v3c9_0 = PHI v3be(0x0), v3d4
    0x3cb: v3cb = ADD v3b9, v3c9_0
    0x3cc: v3cc = MLOAD v3cb
    0x3cf: v3cf = ADD v3b1, v3c9_0
    0x3d0: MSTORE v3cf, v3cc
    0x3d1: v3d1(0x20) = CONST 
    0x3d4: v3d4 = ADD v3c9_0, v3d1(0x20)
    0x3d7: v3d7(0x3c0) = CONST 
    0x3da: JUMP v3d7(0x3c0)

    Begin block 0x3db
    prev=[0x3c0], succ=[0x3ef, 0x408]
    =================================
    0x3e4: v3e4 = ADD v3b5, v3b1
    0x3e6: v3e6(0x1f) = CONST 
    0x3e8: v3e8 = AND v3e6(0x1f), v3b5
    0x3ea: v3ea = ISZERO v3e8
    0x3eb: v3eb(0x408) = CONST 
    0x3ee: JUMPI v3eb(0x408), v3ea

    Begin block 0x3ef
    prev=[0x3db], succ=[0x408]
    =================================
    0x3f1: v3f1 = SUB v3e4, v3e8
    0x3f3: v3f3 = MLOAD v3f1
    0x3f4: v3f4(0x1) = CONST 
    0x3f7: v3f7(0x20) = CONST 
    0x3f9: v3f9 = SUB v3f7(0x20), v3e8
    0x3fa: v3fa(0x100) = CONST 
    0x3fd: v3fd = EXP v3fa(0x100), v3f9
    0x3fe: v3fe = SUB v3fd, v3f4(0x1)
    0x3ff: v3ff = NOT v3fe
    0x400: v400 = AND v3ff, v3f3
    0x402: MSTORE v3f1, v400
    0x403: v403(0x20) = CONST 
    0x405: v405 = ADD v403(0x20), v3f1
    0x3aaa: v3aaa(0x408) = CONST 
    0x3aca: JUMP v3aaa(0x408)

    Begin block 0x408
    prev=[0x3db, 0x3ef], succ=[]
    =================================
    0x408_0x1: v408_1 = PHI v3e4, v405
    0x40e: v40e(0x40) = CONST 
    0x410: v410 = MLOAD v40e(0x40)
    0x413: v413 = SUB v408_1, v410
    0x415: RETURN v410, v413

}

function approve(address,uint256)() public {
    Begin block 0x416
    prev=[], succ=[0x41d, 0x421]
    =================================
    0x417: v417 = CALLVALUE 
    0x418: v418 = ISZERO v417
    0x419: v419(0x421) = CONST 
    0x41c: JUMPI v419(0x421), v418

    Begin block 0x41d
    prev=[0x416], succ=[]
    =================================
    0x41d: v41d(0x0) = CONST 
    0x420: REVERT v41d(0x0), v41d(0x0)

    Begin block 0x421
    prev=[0x416], succ=[0x952]
    =================================
    0x422: v422(0x456) = CONST 
    0x425: v425(0x4) = CONST 
    0x429: v429 = CALLDATALOAD v425(0x4)
    0x42a: v42a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43f: v43f = AND v42a(0xffffffffffffffffffffffffffffffffffffffff), v429
    0x441: v441(0x20) = CONST 
    0x443: v443(0x24) = ADD v441(0x20), v425(0x4)
    0x448: v448 = CALLDATALOAD v443(0x24)
    0x44a: v44a(0x20) = CONST 
    0x44c: v44c(0x44) = ADD v44a(0x20), v443(0x24)
    0x452: v452(0x952) = CONST 
    0x455: JUMP v452(0x952)

    Begin block 0x952
    prev=[0x421], succ=[0x456]
    =================================
    0x953: v953(0x0) = CONST 
    0x956: v956(0x1) = CONST 
    0x958: v958(0x0) = CONST 
    0x95a: v95a = CALLER 
    0x95b: v95b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x970: v970 = AND v95b(0xffffffffffffffffffffffffffffffffffffffff), v95a
    0x971: v971(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x986: v986 = AND v971(0xffffffffffffffffffffffffffffffffffffffff), v970
    0x988: MSTORE v958(0x0), v986
    0x989: v989(0x20) = CONST 
    0x98b: v98b(0x20) = ADD v989(0x20), v958(0x0)
    0x98e: MSTORE v98b(0x20), v956(0x1)
    0x98f: v98f(0x20) = CONST 
    0x991: v991(0x40) = ADD v98f(0x20), v98b(0x20)
    0x992: v992(0x0) = CONST 
    0x994: v994 = SHA3 v992(0x0), v991(0x40)
    0x995: v995(0x0) = CONST 
    0x998: v998(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ad: v9ad = AND v998(0xffffffffffffffffffffffffffffffffffffffff), v43f
    0x9ae: v9ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c3: v9c3 = AND v9ae(0xffffffffffffffffffffffffffffffffffffffff), v9ad
    0x9c5: MSTORE v995(0x0), v9c3
    0x9c6: v9c6(0x20) = CONST 
    0x9c8: v9c8(0x20) = ADD v9c6(0x20), v995(0x0)
    0x9cb: MSTORE v9c8(0x20), v994
    0x9cc: v9cc(0x20) = CONST 
    0x9ce: v9ce(0x40) = ADD v9cc(0x20), v9c8(0x20)
    0x9cf: v9cf(0x0) = CONST 
    0x9d1: v9d1 = SHA3 v9cf(0x0), v9ce(0x40)
    0x9d4: SSTORE v9d1, v448
    0x9d7: v9d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ec: v9ec = AND v9d7(0xffffffffffffffffffffffffffffffffffffffff), v43f
    0x9ed: v9ed = CALLER 
    0x9ee: v9ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa03: va03 = AND v9ee(0xffffffffffffffffffffffffffffffffffffffff), v9ed
    0xa04: va04(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa26: va26(0x40) = CONST 
    0xa28: va28 = MLOAD va26(0x40)
    0xa2c: MSTORE va28, v448
    0xa2d: va2d(0x20) = CONST 
    0xa2f: va2f = ADD va2d(0x20), va28
    0xa33: va33(0x40) = CONST 
    0xa35: va35 = MLOAD va33(0x40)
    0xa38: va38 = SUB va2f, va35
    0xa3a: LOG3 va35, va38, va04(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va03, v9ec
    0xa3b: va3b(0x1) = CONST 
    0xa43: JUMP v422(0x456)

    Begin block 0x456
    prev=[0x952], succ=[]
    =================================
    0x457: v457(0x40) = CONST 
    0x459: v459 = MLOAD v457(0x40)
    0x45c: v45c = ISZERO va3b(0x1)
    0x45d: v45d = ISZERO v45c
    0x45e: v45e = ISZERO v45d
    0x45f: v45f = ISZERO v45e
    0x461: MSTORE v459, v45f
    0x462: v462(0x20) = CONST 
    0x464: v464 = ADD v462(0x20), v459
    0x468: v468(0x40) = CONST 
    0x46a: v46a = MLOAD v468(0x40)
    0x46d: v46d = SUB v464, v46a
    0x46f: RETURN v46a, v46d

}

function totalSupply()() public {
    Begin block 0x470
    prev=[], succ=[0x477, 0x47b]
    =================================
    0x471: v471 = CALLVALUE 
    0x472: v472 = ISZERO v471
    0x473: v473(0x47b) = CONST 
    0x476: JUMPI v473(0x47b), v472

    Begin block 0x477
    prev=[0x470], succ=[]
    =================================
    0x477: v477(0x0) = CONST 
    0x47a: REVERT v477(0x0), v477(0x0)

    Begin block 0x47b
    prev=[0x470], succ=[0xa44]
    =================================
    0x47c: v47c(0x483) = CONST 
    0x47f: v47f(0xa44) = CONST 
    0x482: JUMP v47f(0xa44)

    Begin block 0xa44
    prev=[0x47b], succ=[0x483]
    =================================
    0xa45: va45(0x2) = CONST 
    0xa47: va47 = SLOAD va45(0x2)
    0xa49: JUMP v47c(0x483)

    Begin block 0x483
    prev=[0xa44], succ=[]
    =================================
    0x484: v484(0x40) = CONST 
    0x486: v486 = MLOAD v484(0x40)
    0x48a: MSTORE v486, va47
    0x48b: v48b(0x20) = CONST 
    0x48d: v48d = ADD v48b(0x20), v486
    0x491: v491(0x40) = CONST 
    0x493: v493 = MLOAD v491(0x40)
    0x496: v496 = SUB v48d, v493
    0x498: RETURN v493, v496

}

function fundsWallet()() public {
    Begin block 0x499
    prev=[], succ=[0x4a0, 0x4a4]
    =================================
    0x49a: v49a = CALLVALUE 
    0x49b: v49b = ISZERO v49a
    0x49c: v49c(0x4a4) = CONST 
    0x49f: JUMPI v49c(0x4a4), v49b

    Begin block 0x4a0
    prev=[0x499], succ=[]
    =================================
    0x4a0: v4a0(0x0) = CONST 
    0x4a3: REVERT v4a0(0x0), v4a0(0x0)

    Begin block 0x4a4
    prev=[0x499], succ=[0xa4a]
    =================================
    0x4a5: v4a5(0x4ac) = CONST 
    0x4a8: v4a8(0xa4a) = CONST 
    0x4ab: JUMP v4a8(0xa4a)

    Begin block 0xa4a
    prev=[0x4a4], succ=[0x4ac]
    =================================
    0xa4b: va4b(0x9) = CONST 
    0xa4d: va4d(0x0) = CONST 
    0xa50: va50 = SLOAD va4b(0x9)
    0xa52: va52(0x100) = CONST 
    0xa55: va55(0x1) = EXP va52(0x100), va4d(0x0)
    0xa57: va57 = DIV va50, va55(0x1)
    0xa58: va58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6d: va6d = AND va58(0xffffffffffffffffffffffffffffffffffffffff), va57
    0xa6f: JUMP v4a5(0x4ac)

    Begin block 0x4ac
    prev=[0xa4a], succ=[]
    =================================
    0x4ad: v4ad(0x40) = CONST 
    0x4af: v4af = MLOAD v4ad(0x40)
    0x4b2: v4b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c7: v4c7 = AND v4b2(0xffffffffffffffffffffffffffffffffffffffff), va6d
    0x4c8: v4c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4dd: v4dd = AND v4c8(0xffffffffffffffffffffffffffffffffffffffff), v4c7
    0x4df: MSTORE v4af, v4dd
    0x4e0: v4e0(0x20) = CONST 
    0x4e2: v4e2 = ADD v4e0(0x20), v4af
    0x4e6: v4e6(0x40) = CONST 
    0x4e8: v4e8 = MLOAD v4e6(0x40)
    0x4eb: v4eb = SUB v4e2, v4e8
    0x4ed: RETURN v4e8, v4eb

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x4ee
    prev=[], succ=[0x4f5, 0x4f9]
    =================================
    0x4ef: v4ef = CALLVALUE 
    0x4f0: v4f0 = ISZERO v4ef
    0x4f1: v4f1(0x4f9) = CONST 
    0x4f4: JUMPI v4f1(0x4f9), v4f0

    Begin block 0x4f5
    prev=[0x4ee], succ=[]
    =================================
    0x4f5: v4f5(0x0) = CONST 
    0x4f8: REVERT v4f5(0x0), v4f5(0x0)

    Begin block 0x4f9
    prev=[0x4ee], succ=[0x54d]
    =================================
    0x4fa: v4fa(0x54d) = CONST 
    0x4fd: v4fd(0x4) = CONST 
    0x501: v501 = CALLDATALOAD v4fd(0x4)
    0x502: v502(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x517: v517 = AND v502(0xffffffffffffffffffffffffffffffffffffffff), v501
    0x519: v519(0x20) = CONST 
    0x51b: v51b(0x24) = ADD v519(0x20), v4fd(0x4)
    0x520: v520 = CALLDATALOAD v51b(0x24)
    0x521: v521(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x536: v536 = AND v521(0xffffffffffffffffffffffffffffffffffffffff), v520
    0x538: v538(0x20) = CONST 
    0x53a: v53a(0x44) = ADD v538(0x20), v51b(0x24)
    0x53f: v53f = CALLDATALOAD v53a(0x44)
    0x541: v541(0x20) = CONST 
    0x543: v543(0x64) = ADD v541(0x20), v53a(0x44)
    0x549: v549(0xa70) = CONST 
    0x54c: v54c_0 = CALLPRIVATE v549(0xa70), v53f, v536, v517, v4fa(0x54d)

    Begin block 0x54d
    prev=[0x4f9], succ=[]
    =================================
    0x54e: v54e(0x40) = CONST 
    0x550: v550 = MLOAD v54e(0x40)
    0x553: v553 = ISZERO v54c_0
    0x554: v554 = ISZERO v553
    0x555: v555 = ISZERO v554
    0x556: v556 = ISZERO v555
    0x558: MSTORE v550, v556
    0x559: v559(0x20) = CONST 
    0x55b: v55b = ADD v559(0x20), v550
    0x55f: v55f(0x40) = CONST 
    0x561: v561 = MLOAD v55f(0x40)
    0x564: v564 = SUB v55b, v561
    0x566: RETURN v561, v564

}

function decimals()() public {
    Begin block 0x567
    prev=[], succ=[0x56e, 0x572]
    =================================
    0x568: v568 = CALLVALUE 
    0x569: v569 = ISZERO v568
    0x56a: v56a(0x572) = CONST 
    0x56d: JUMPI v56a(0x572), v569

    Begin block 0x56e
    prev=[0x567], succ=[]
    =================================
    0x56e: v56e(0x0) = CONST 
    0x571: REVERT v56e(0x0), v56e(0x0)

    Begin block 0x572
    prev=[0x567], succ=[0xce9]
    =================================
    0x573: v573(0x57a) = CONST 
    0x576: v576(0xce9) = CONST 
    0x579: JUMP v576(0xce9)

    Begin block 0xce9
    prev=[0x572], succ=[0x57a]
    =================================
    0xcea: vcea(0x4) = CONST 
    0xcec: vcec(0x0) = CONST 
    0xcef: vcef = SLOAD vcea(0x4)
    0xcf1: vcf1(0x100) = CONST 
    0xcf4: vcf4(0x1) = EXP vcf1(0x100), vcec(0x0)
    0xcf6: vcf6 = DIV vcef, vcf4(0x1)
    0xcf7: vcf7(0xff) = CONST 
    0xcf9: vcf9 = AND vcf7(0xff), vcf6
    0xcfb: JUMP v573(0x57a)

    Begin block 0x57a
    prev=[0xce9], succ=[]
    =================================
    0x57b: v57b(0x40) = CONST 
    0x57d: v57d = MLOAD v57b(0x40)
    0x580: v580(0xff) = CONST 
    0x582: v582 = AND v580(0xff), vcf9
    0x583: v583(0xff) = CONST 
    0x585: v585 = AND v583(0xff), v582
    0x587: MSTORE v57d, v585
    0x588: v588(0x20) = CONST 
    0x58a: v58a = ADD v588(0x20), v57d
    0x58e: v58e(0x40) = CONST 
    0x590: v590 = MLOAD v58e(0x40)
    0x593: v593 = SUB v58a, v590
    0x595: RETURN v590, v593

}

function version()() public {
    Begin block 0x596
    prev=[], succ=[0x59d, 0x5a1]
    =================================
    0x597: v597 = CALLVALUE 
    0x598: v598 = ISZERO v597
    0x599: v599(0x5a1) = CONST 
    0x59c: JUMPI v599(0x5a1), v598

    Begin block 0x59d
    prev=[0x596], succ=[]
    =================================
    0x59d: v59d(0x0) = CONST 
    0x5a0: REVERT v59d(0x0), v59d(0x0)

    Begin block 0x5a1
    prev=[0x596], succ=[0x5a9]
    =================================
    0x5a2: v5a2(0x5a9) = CONST 
    0x5a5: v5a5(0xcfc) = CONST 
    0x5a8: v5a8_0, v5a8_1 = CALLPRIVATE v5a5(0xcfc), v5a2(0x5a9)

    Begin block 0x5a9
    prev=[0x5a1], succ=[0x5ce]
    =================================
    0x5aa: v5aa(0x40) = CONST 
    0x5ac: v5ac = MLOAD v5aa(0x40)
    0x5af: v5af(0x20) = CONST 
    0x5b1: v5b1 = ADD v5af(0x20), v5ac
    0x5b4: v5b4 = SUB v5b1, v5ac
    0x5b6: MSTORE v5ac, v5b4
    0x5ba: v5ba = MLOAD v5a8_0
    0x5bc: MSTORE v5b1, v5ba
    0x5bd: v5bd(0x20) = CONST 
    0x5bf: v5bf = ADD v5bd(0x20), v5b1
    0x5c3: v5c3 = MLOAD v5a8_0
    0x5c5: v5c5(0x20) = CONST 
    0x5c7: v5c7 = ADD v5c5(0x20), v5a8_0
    0x5cc: v5cc(0x0) = CONST 
    0x44aa: v44aa(0x5ce) = CONST 
    0x44ca: JUMP v44aa(0x5ce)

    Begin block 0x5ce
    prev=[0x5a9, 0x5d7], succ=[0x5d7, 0x5e9]
    =================================
    0x5ce_0x0: v5ce_0 = PHI v5cc(0x0), v5e2
    0x5d1: v5d1 = LT v5ce_0, v5c3
    0x5d2: v5d2 = ISZERO v5d1
    0x5d3: v5d3(0x5e9) = CONST 
    0x5d6: JUMPI v5d3(0x5e9), v5d2

    Begin block 0x5d7
    prev=[0x5ce], succ=[0x5ce]
    =================================
    0x5d7_0x0: v5d7_0 = PHI v5cc(0x0), v5e2
    0x5d9: v5d9 = ADD v5c7, v5d7_0
    0x5da: v5da = MLOAD v5d9
    0x5dd: v5dd = ADD v5bf, v5d7_0
    0x5de: MSTORE v5dd, v5da
    0x5df: v5df(0x20) = CONST 
    0x5e2: v5e2 = ADD v5d7_0, v5df(0x20)
    0x5e5: v5e5(0x5ce) = CONST 
    0x5e8: JUMP v5e5(0x5ce)

    Begin block 0x5e9
    prev=[0x5ce], succ=[0x5fd, 0x616]
    =================================
    0x5f2: v5f2 = ADD v5c3, v5bf
    0x5f4: v5f4(0x1f) = CONST 
    0x5f6: v5f6 = AND v5f4(0x1f), v5c3
    0x5f8: v5f8 = ISZERO v5f6
    0x5f9: v5f9(0x616) = CONST 
    0x5fc: JUMPI v5f9(0x616), v5f8

    Begin block 0x5fd
    prev=[0x5e9], succ=[0x616]
    =================================
    0x5ff: v5ff = SUB v5f2, v5f6
    0x601: v601 = MLOAD v5ff
    0x602: v602(0x1) = CONST 
    0x605: v605(0x20) = CONST 
    0x607: v607 = SUB v605(0x20), v5f6
    0x608: v608(0x100) = CONST 
    0x60b: v60b = EXP v608(0x100), v607
    0x60c: v60c = SUB v60b, v602(0x1)
    0x60d: v60d = NOT v60c
    0x60e: v60e = AND v60d, v601
    0x610: MSTORE v5ff, v60e
    0x611: v611(0x20) = CONST 
    0x613: v613 = ADD v611(0x20), v5ff
    0x4eaa: v4eaa(0x616) = CONST 
    0x4eca: JUMP v4eaa(0x616)

    Begin block 0x616
    prev=[0x5e9, 0x5fd], succ=[]
    =================================
    0x616_0x1: v616_1 = PHI v5f2, v613
    0x61c: v61c(0x40) = CONST 
    0x61e: v61e = MLOAD v61c(0x40)
    0x621: v621 = SUB v616_1, v61e
    0x623: RETURN v61e, v621

}

function unitsOneEthCanBuy()() public {
    Begin block 0x624
    prev=[], succ=[0x62b, 0x62f]
    =================================
    0x625: v625 = CALLVALUE 
    0x626: v626 = ISZERO v625
    0x627: v627(0x62f) = CONST 
    0x62a: JUMPI v627(0x62f), v626

    Begin block 0x62b
    prev=[0x624], succ=[]
    =================================
    0x62b: v62b(0x0) = CONST 
    0x62e: REVERT v62b(0x0), v62b(0x0)

    Begin block 0x62f
    prev=[0x624], succ=[0xd9a]
    =================================
    0x630: v630(0x637) = CONST 
    0x633: v633(0xd9a) = CONST 
    0x636: JUMP v633(0xd9a)

    Begin block 0xd9a
    prev=[0x62f], succ=[0x637]
    =================================
    0xd9b: vd9b(0x7) = CONST 
    0xd9d: vd9d = SLOAD vd9b(0x7)
    0xd9f: JUMP v630(0x637)

    Begin block 0x637
    prev=[0xd9a], succ=[]
    =================================
    0x638: v638(0x40) = CONST 
    0x63a: v63a = MLOAD v638(0x40)
    0x63e: MSTORE v63a, vd9d
    0x63f: v63f(0x20) = CONST 
    0x641: v641 = ADD v63f(0x20), v63a
    0x645: v645(0x40) = CONST 
    0x647: v647 = MLOAD v645(0x40)
    0x64a: v64a = SUB v641, v647
    0x64c: RETURN v647, v64a

}

function balanceOf(address)() public {
    Begin block 0x64d
    prev=[], succ=[0x654, 0x658]
    =================================
    0x64e: v64e = CALLVALUE 
    0x64f: v64f = ISZERO v64e
    0x650: v650(0x658) = CONST 
    0x653: JUMPI v650(0x658), v64f

    Begin block 0x654
    prev=[0x64d], succ=[]
    =================================
    0x654: v654(0x0) = CONST 
    0x657: REVERT v654(0x0), v654(0x0)

    Begin block 0x658
    prev=[0x64d], succ=[0xda0]
    =================================
    0x659: v659(0x684) = CONST 
    0x65c: v65c(0x4) = CONST 
    0x660: v660 = CALLDATALOAD v65c(0x4)
    0x661: v661(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x676: v676 = AND v661(0xffffffffffffffffffffffffffffffffffffffff), v660
    0x678: v678(0x20) = CONST 
    0x67a: v67a(0x24) = ADD v678(0x20), v65c(0x4)
    0x680: v680(0xda0) = CONST 
    0x683: JUMP v680(0xda0)

    Begin block 0xda0
    prev=[0x658], succ=[0x684]
    =================================
    0xda1: vda1(0x0) = CONST 
    0xda4: vda4(0x0) = CONST 
    0xda7: vda7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbc: vdbc = AND vda7(0xffffffffffffffffffffffffffffffffffffffff), v676
    0xdbd: vdbd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd2: vdd2 = AND vdbd(0xffffffffffffffffffffffffffffffffffffffff), vdbc
    0xdd4: MSTORE vda4(0x0), vdd2
    0xdd5: vdd5(0x20) = CONST 
    0xdd7: vdd7(0x20) = ADD vdd5(0x20), vda4(0x0)
    0xdda: MSTORE vdd7(0x20), vda1(0x0)
    0xddb: vddb(0x20) = CONST 
    0xddd: vddd(0x40) = ADD vddb(0x20), vdd7(0x20)
    0xdde: vdde(0x0) = CONST 
    0xde0: vde0 = SHA3 vdde(0x0), vddd(0x40)
    0xde1: vde1 = SLOAD vde0
    0xde7: JUMP v659(0x684)

    Begin block 0x684
    prev=[0xda0], succ=[]
    =================================
    0x685: v685(0x40) = CONST 
    0x687: v687 = MLOAD v685(0x40)
    0x68b: MSTORE v687, vde1
    0x68c: v68c(0x20) = CONST 
    0x68e: v68e = ADD v68c(0x20), v687
    0x692: v692(0x40) = CONST 
    0x694: v694 = MLOAD v692(0x40)
    0x697: v697 = SUB v68e, v694
    0x699: RETURN v694, v697

}

function totalEthInWei()() public {
    Begin block 0x69a
    prev=[], succ=[0x6a1, 0x6a5]
    =================================
    0x69b: v69b = CALLVALUE 
    0x69c: v69c = ISZERO v69b
    0x69d: v69d(0x6a5) = CONST 
    0x6a0: JUMPI v69d(0x6a5), v69c

    Begin block 0x6a1
    prev=[0x69a], succ=[]
    =================================
    0x6a1: v6a1(0x0) = CONST 
    0x6a4: REVERT v6a1(0x0), v6a1(0x0)

    Begin block 0x6a5
    prev=[0x69a], succ=[0xde8]
    =================================
    0x6a6: v6a6(0x6ad) = CONST 
    0x6a9: v6a9(0xde8) = CONST 
    0x6ac: JUMP v6a9(0xde8)

    Begin block 0xde8
    prev=[0x6a5], succ=[0x6ad]
    =================================
    0xde9: vde9(0x8) = CONST 
    0xdeb: vdeb = SLOAD vde9(0x8)
    0xded: JUMP v6a6(0x6ad)

    Begin block 0x6ad
    prev=[0xde8], succ=[]
    =================================
    0x6ae: v6ae(0x40) = CONST 
    0x6b0: v6b0 = MLOAD v6ae(0x40)
    0x6b4: MSTORE v6b0, vdeb
    0x6b5: v6b5(0x20) = CONST 
    0x6b7: v6b7 = ADD v6b5(0x20), v6b0
    0x6bb: v6bb(0x40) = CONST 
    0x6bd: v6bd = MLOAD v6bb(0x40)
    0x6c0: v6c0 = SUB v6b7, v6bd
    0x6c2: RETURN v6bd, v6c0

}

function symbol()() public {
    Begin block 0x6c3
    prev=[], succ=[0x6ca, 0x6ce]
    =================================
    0x6c4: v6c4 = CALLVALUE 
    0x6c5: v6c5 = ISZERO v6c4
    0x6c6: v6c6(0x6ce) = CONST 
    0x6c9: JUMPI v6c6(0x6ce), v6c5

    Begin block 0x6ca
    prev=[0x6c3], succ=[]
    =================================
    0x6ca: v6ca(0x0) = CONST 
    0x6cd: REVERT v6ca(0x0), v6ca(0x0)

    Begin block 0x6ce
    prev=[0x6c3], succ=[0x6d6]
    =================================
    0x6cf: v6cf(0x6d6) = CONST 
    0x6d2: v6d2(0xdee) = CONST 
    0x6d5: v6d5_0, v6d5_1 = CALLPRIVATE v6d2(0xdee), v6cf(0x6d6)

    Begin block 0x6d6
    prev=[0x6ce], succ=[0x6fb]
    =================================
    0x6d7: v6d7(0x40) = CONST 
    0x6d9: v6d9 = MLOAD v6d7(0x40)
    0x6dc: v6dc(0x20) = CONST 
    0x6de: v6de = ADD v6dc(0x20), v6d9
    0x6e1: v6e1 = SUB v6de, v6d9
    0x6e3: MSTORE v6d9, v6e1
    0x6e7: v6e7 = MLOAD v6d5_0
    0x6e9: MSTORE v6de, v6e7
    0x6ea: v6ea(0x20) = CONST 
    0x6ec: v6ec = ADD v6ea(0x20), v6de
    0x6f0: v6f0 = MLOAD v6d5_0
    0x6f2: v6f2(0x20) = CONST 
    0x6f4: v6f4 = ADD v6f2(0x20), v6d5_0
    0x6f9: v6f9(0x0) = CONST 
    0x58aa: v58aa(0x6fb) = CONST 
    0x58ca: JUMP v58aa(0x6fb)

    Begin block 0x6fb
    prev=[0x6d6, 0x704], succ=[0x704, 0x716]
    =================================
    0x6fb_0x0: v6fb_0 = PHI v6f9(0x0), v70f
    0x6fe: v6fe = LT v6fb_0, v6f0
    0x6ff: v6ff = ISZERO v6fe
    0x700: v700(0x716) = CONST 
    0x703: JUMPI v700(0x716), v6ff

    Begin block 0x704
    prev=[0x6fb], succ=[0x6fb]
    =================================
    0x704_0x0: v704_0 = PHI v6f9(0x0), v70f
    0x706: v706 = ADD v6f4, v704_0
    0x707: v707 = MLOAD v706
    0x70a: v70a = ADD v6ec, v704_0
    0x70b: MSTORE v70a, v707
    0x70c: v70c(0x20) = CONST 
    0x70f: v70f = ADD v704_0, v70c(0x20)
    0x712: v712(0x6fb) = CONST 
    0x715: JUMP v712(0x6fb)

    Begin block 0x716
    prev=[0x6fb], succ=[0x72a, 0x743]
    =================================
    0x71f: v71f = ADD v6f0, v6ec
    0x721: v721(0x1f) = CONST 
    0x723: v723 = AND v721(0x1f), v6f0
    0x725: v725 = ISZERO v723
    0x726: v726(0x743) = CONST 
    0x729: JUMPI v726(0x743), v725

    Begin block 0x72a
    prev=[0x716], succ=[0x743]
    =================================
    0x72c: v72c = SUB v71f, v723
    0x72e: v72e = MLOAD v72c
    0x72f: v72f(0x1) = CONST 
    0x732: v732(0x20) = CONST 
    0x734: v734 = SUB v732(0x20), v723
    0x735: v735(0x100) = CONST 
    0x738: v738 = EXP v735(0x100), v734
    0x739: v739 = SUB v738, v72f(0x1)
    0x73a: v73a = NOT v739
    0x73b: v73b = AND v73a, v72e
    0x73d: MSTORE v72c, v73b
    0x73e: v73e(0x20) = CONST 
    0x740: v740 = ADD v73e(0x20), v72c
    0x62aa: v62aa(0x743) = CONST 
    0x62ca: JUMP v62aa(0x743)

    Begin block 0x743
    prev=[0x716, 0x72a], succ=[]
    =================================
    0x743_0x1: v743_1 = PHI v71f, v740
    0x749: v749(0x40) = CONST 
    0x74b: v74b = MLOAD v749(0x40)
    0x74e: v74e = SUB v743_1, v74b
    0x750: RETURN v74b, v74e

}

function transfer(address,uint256)() public {
    Begin block 0x751
    prev=[], succ=[0x758, 0x75c]
    =================================
    0x752: v752 = CALLVALUE 
    0x753: v753 = ISZERO v752
    0x754: v754(0x75c) = CONST 
    0x757: JUMPI v754(0x75c), v753

    Begin block 0x758
    prev=[0x751], succ=[]
    =================================
    0x758: v758(0x0) = CONST 
    0x75b: REVERT v758(0x0), v758(0x0)

    Begin block 0x75c
    prev=[0x751], succ=[0x791]
    =================================
    0x75d: v75d(0x791) = CONST 
    0x760: v760(0x4) = CONST 
    0x764: v764 = CALLDATALOAD v760(0x4)
    0x765: v765(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77a: v77a = AND v765(0xffffffffffffffffffffffffffffffffffffffff), v764
    0x77c: v77c(0x20) = CONST 
    0x77e: v77e(0x24) = ADD v77c(0x20), v760(0x4)
    0x783: v783 = CALLDATALOAD v77e(0x24)
    0x785: v785(0x20) = CONST 
    0x787: v787(0x44) = ADD v785(0x20), v77e(0x24)
    0x78d: v78d(0xe8c) = CONST 
    0x790: v790_0 = CALLPRIVATE v78d(0xe8c), v783, v77a, v75d(0x791)

    Begin block 0x791
    prev=[0x75c], succ=[]
    =================================
    0x792: v792(0x40) = CONST 
    0x794: v794 = MLOAD v792(0x40)
    0x797: v797 = ISZERO v790_0
    0x798: v798 = ISZERO v797
    0x799: v799 = ISZERO v798
    0x79a: v79a = ISZERO v799
    0x79c: MSTORE v794, v79a
    0x79d: v79d(0x20) = CONST 
    0x79f: v79f = ADD v79d(0x20), v794
    0x7a3: v7a3(0x40) = CONST 
    0x7a5: v7a5 = MLOAD v7a3(0x40)
    0x7a8: v7a8 = SUB v79f, v7a5
    0x7aa: RETURN v7a5, v7a8

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x7ab
    prev=[], succ=[0x7b2, 0x7b6]
    =================================
    0x7ac: v7ac = CALLVALUE 
    0x7ad: v7ad = ISZERO v7ac
    0x7ae: v7ae(0x7b6) = CONST 
    0x7b1: JUMPI v7ae(0x7b6), v7ad

    Begin block 0x7b2
    prev=[0x7ab], succ=[]
    =================================
    0x7b2: v7b2(0x0) = CONST 
    0x7b5: REVERT v7b2(0x0), v7b2(0x0)

    Begin block 0x7b6
    prev=[0x7ab], succ=[0xff2]
    =================================
    0x7b7: v7b7(0x82e) = CONST 
    0x7ba: v7ba(0x4) = CONST 
    0x7be: v7be = CALLDATALOAD v7ba(0x4)
    0x7bf: v7bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d4: v7d4 = AND v7bf(0xffffffffffffffffffffffffffffffffffffffff), v7be
    0x7d6: v7d6(0x20) = CONST 
    0x7d8: v7d8(0x24) = ADD v7d6(0x20), v7ba(0x4)
    0x7dd: v7dd = CALLDATALOAD v7d8(0x24)
    0x7df: v7df(0x20) = CONST 
    0x7e1: v7e1(0x44) = ADD v7df(0x20), v7d8(0x24)
    0x7e6: v7e6 = CALLDATALOAD v7e1(0x44)
    0x7e8: v7e8(0x20) = CONST 
    0x7ea: v7ea(0x64) = ADD v7e8(0x20), v7e1(0x44)
    0x7ed: v7ed = ADD v7ba(0x4), v7e6
    0x7ef: v7ef = CALLDATALOAD v7ed
    0x7f1: v7f1(0x20) = CONST 
    0x7f3: v7f3 = ADD v7f1(0x20), v7ed
    0x7f7: v7f7(0x1f) = CONST 
    0x7f9: v7f9 = ADD v7f7(0x1f), v7ef
    0x7fa: v7fa(0x20) = CONST 
    0x7fe: v7fe = DIV v7f9, v7fa(0x20)
    0x7ff: v7ff = MUL v7fe, v7fa(0x20)
    0x800: v800(0x20) = CONST 
    0x802: v802 = ADD v800(0x20), v7ff
    0x803: v803(0x40) = CONST 
    0x805: v805 = MLOAD v803(0x40)
    0x808: v808 = ADD v805, v802
    0x809: v809(0x40) = CONST 
    0x80b: MSTORE v809(0x40), v808
    0x813: MSTORE v805, v7ef
    0x814: v814(0x20) = CONST 
    0x816: v816 = ADD v814(0x20), v805
    0x81c: CALLDATACOPY v816, v7f3, v7ef
    0x81e: v81e = ADD v816, v7ef
    0x82a: v82a(0xff2) = CONST 
    0x82d: JUMP v82a(0xff2)

    Begin block 0xff2
    prev=[0x7b6], succ=[0x1218]
    =================================
    0xff3: vff3(0x0) = CONST 
    0xff6: vff6(0x1) = CONST 
    0xff8: vff8(0x0) = CONST 
    0xffa: vffa = CALLER 
    0xffb: vffb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1010: v1010 = AND vffb(0xffffffffffffffffffffffffffffffffffffffff), vffa
    0x1011: v1011(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1026: v1026 = AND v1011(0xffffffffffffffffffffffffffffffffffffffff), v1010
    0x1028: MSTORE vff8(0x0), v1026
    0x1029: v1029(0x20) = CONST 
    0x102b: v102b(0x20) = ADD v1029(0x20), vff8(0x0)
    0x102e: MSTORE v102b(0x20), vff6(0x1)
    0x102f: v102f(0x20) = CONST 
    0x1031: v1031(0x40) = ADD v102f(0x20), v102b(0x20)
    0x1032: v1032(0x0) = CONST 
    0x1034: v1034 = SHA3 v1032(0x0), v1031(0x40)
    0x1035: v1035(0x0) = CONST 
    0x1038: v1038(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104d: v104d = AND v1038(0xffffffffffffffffffffffffffffffffffffffff), v7d4
    0x104e: v104e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1063: v1063 = AND v104e(0xffffffffffffffffffffffffffffffffffffffff), v104d
    0x1065: MSTORE v1035(0x0), v1063
    0x1066: v1066(0x20) = CONST 
    0x1068: v1068(0x20) = ADD v1066(0x20), v1035(0x0)
    0x106b: MSTORE v1068(0x20), v1034
    0x106c: v106c(0x20) = CONST 
    0x106e: v106e(0x40) = ADD v106c(0x20), v1068(0x20)
    0x106f: v106f(0x0) = CONST 
    0x1071: v1071 = SHA3 v106f(0x0), v106e(0x40)
    0x1074: SSTORE v1071, v7dd
    0x1077: v1077(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108c: v108c = AND v1077(0xffffffffffffffffffffffffffffffffffffffff), v7d4
    0x108d: v108d = CALLER 
    0x108e: v108e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a3: v10a3 = AND v108e(0xffffffffffffffffffffffffffffffffffffffff), v108d
    0x10a4: v10a4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x10c6: v10c6(0x40) = CONST 
    0x10c8: v10c8 = MLOAD v10c6(0x40)
    0x10cc: MSTORE v10c8, v7dd
    0x10cd: v10cd(0x20) = CONST 
    0x10cf: v10cf = ADD v10cd(0x20), v10c8
    0x10d3: v10d3(0x40) = CONST 
    0x10d5: v10d5 = MLOAD v10d3(0x40)
    0x10d8: v10d8 = SUB v10cf, v10d5
    0x10da: LOG3 v10d5, v10d8, v10a4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v10a3, v108c
    0x10dc: v10dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f1: v10f1 = AND v10dc(0xffffffffffffffffffffffffffffffffffffffff), v7d4
    0x10f2: v10f2(0x40) = CONST 
    0x10f4: v10f4 = MLOAD v10f2(0x40)
    0x10f7: v10f7(0x72656365697665417070726f76616c28616464726573732c75696e743235362c) = CONST 
    0x1119: MSTORE v10f4, v10f7(0x72656365697665417070726f76616c28616464726573732c75696e743235362c)
    0x111a: v111a(0x20) = CONST 
    0x111c: v111c = ADD v111a(0x20), v10f4
    0x111d: v111d(0x616464726573732c627974657329000000000000000000000000000000000000) = CONST 
    0x113f: MSTORE v111c, v111d(0x616464726573732c627974657329000000000000000000000000000000000000)
    0x1141: v1141(0x2e) = CONST 
    0x1143: v1143 = ADD v1141(0x2e), v10f4
    0x1146: v1146(0x40) = CONST 
    0x1148: v1148 = MLOAD v1146(0x40)
    0x114b: v114b = SUB v1143, v1148
    0x114d: v114d = SHA3 v1148, v114b
    0x114e: v114e(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x116d: v116d = DIV v114d, v114e(0x100000000000000000000000000000000000000000000000000000000)
    0x116e: v116e = CALLER 
    0x1170: v1170 = ADDRESS 
    0x1172: v1172(0x40) = CONST 
    0x1174: v1174 = MLOAD v1172(0x40)
    0x1176: v1176(0xffffffff) = CONST 
    0x117b: v117b = AND v1176(0xffffffff), v116d
    0x117c: v117c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x119a: v119a = MUL v117c(0x100000000000000000000000000000000000000000000000000000000), v117b
    0x119c: MSTORE v1174, v119a
    0x119d: v119d(0x4) = CONST 
    0x119f: v119f = ADD v119d(0x4), v1174
    0x11a2: v11a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b7: v11b7 = AND v11a2(0xffffffffffffffffffffffffffffffffffffffff), v116e
    0x11b8: v11b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11cd: v11cd = AND v11b8(0xffffffffffffffffffffffffffffffffffffffff), v11b7
    0x11cf: MSTORE v119f, v11cd
    0x11d0: v11d0(0x20) = CONST 
    0x11d2: v11d2 = ADD v11d0(0x20), v119f
    0x11d5: MSTORE v11d2, v7dd
    0x11d6: v11d6(0x20) = CONST 
    0x11d8: v11d8 = ADD v11d6(0x20), v11d2
    0x11da: v11da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ef: v11ef = AND v11da(0xffffffffffffffffffffffffffffffffffffffff), v1170
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1205: v1205 = AND v11f0(0xffffffffffffffffffffffffffffffffffffffff), v11ef
    0x1207: MSTORE v11d8, v1205
    0x1208: v1208(0x20) = CONST 
    0x120a: v120a = ADD v1208(0x20), v11d8
    0x120d: v120d = MLOAD v805
    0x120f: v120f(0x20) = CONST 
    0x1211: v1211 = ADD v120f(0x20), v805
    0x1216: v1216(0x0) = CONST 
    0xdaaa: vdaaa(0x1218) = CONST 
    0xdaca: JUMP vdaaa(0x1218)

    Begin block 0x1218
    prev=[0xff2, 0x1221], succ=[0x1221, 0x1233]
    =================================
    0x1218_0x0: v1218_0 = PHI v1216(0x0), v122c
    0x121b: v121b = LT v1218_0, v120d
    0x121c: v121c = ISZERO v121b
    0x121d: v121d(0x1233) = CONST 
    0x1220: JUMPI v121d(0x1233), v121c

    Begin block 0x1221
    prev=[0x1218], succ=[0x1218]
    =================================
    0x1221_0x0: v1221_0 = PHI v1216(0x0), v122c
    0x1223: v1223 = ADD v1211, v1221_0
    0x1224: v1224 = MLOAD v1223
    0x1227: v1227 = ADD v120a, v1221_0
    0x1228: MSTORE v1227, v1224
    0x1229: v1229(0x20) = CONST 
    0x122c: v122c = ADD v1221_0, v1229(0x20)
    0x122f: v122f(0x1218) = CONST 
    0x1232: JUMP v122f(0x1218)

    Begin block 0x1233
    prev=[0x1218], succ=[0x1247, 0x1260]
    =================================
    0x123c: v123c = ADD v120d, v120a
    0x123e: v123e(0x1f) = CONST 
    0x1240: v1240 = AND v123e(0x1f), v120d
    0x1242: v1242 = ISZERO v1240
    0x1243: v1243(0x1260) = CONST 
    0x1246: JUMPI v1243(0x1260), v1242

    Begin block 0x1247
    prev=[0x1233], succ=[0x1260]
    =================================
    0x1249: v1249 = SUB v123c, v1240
    0x124b: v124b = MLOAD v1249
    0x124c: v124c(0x1) = CONST 
    0x124f: v124f(0x20) = CONST 
    0x1251: v1251 = SUB v124f(0x20), v1240
    0x1252: v1252(0x100) = CONST 
    0x1255: v1255 = EXP v1252(0x100), v1251
    0x1256: v1256 = SUB v1255, v124c(0x1)
    0x1257: v1257 = NOT v1256
    0x1258: v1258 = AND v1257, v124b
    0x125a: MSTORE v1249, v1258
    0x125b: v125b(0x20) = CONST 
    0x125d: v125d = ADD v125b(0x20), v1249
    0xe4aa: ve4aa(0x1260) = CONST 
    0xe4ca: JUMP ve4aa(0x1260)

    Begin block 0x1260
    prev=[0x1233, 0x1247], succ=[0x1284, 0x1288]
    =================================
    0x1260_0x1: v1260_1 = PHI v123c, v125d
    0x1268: v1268(0x0) = CONST 
    0x126a: v126a(0x40) = CONST 
    0x126c: v126c = MLOAD v126a(0x40)
    0x126f: v126f = SUB v1260_1, v126c
    0x1271: v1271(0x0) = CONST 
    0x1274: v1274(0x646e) = CONST 
    0x1277: v1277 = GAS 
    0x1278: v1278 = SUB v1277, v1274(0x646e)
    0x1279: v1279 = CALL v1278, v10f1, v1271(0x0), v126c, v126f, v126c, v1268(0x0)
    0x127e: v127e = ISZERO v1279
    0x127f: v127f = ISZERO v127e
    0x1280: v1280(0x1288) = CONST 
    0x1283: JUMPI v1280(0x1288), v127f

    Begin block 0x1284
    prev=[0x1260], succ=[]
    =================================
    0x1284: v1284(0x0) = CONST 
    0x1287: REVERT v1284(0x0), v1284(0x0)

    Begin block 0x1288
    prev=[0x1260], succ=[0x82e]
    =================================
    0x1289: v1289(0x1) = CONST 
    0x1292: JUMP v7b7(0x82e)

    Begin block 0x82e
    prev=[0x1288], succ=[]
    =================================
    0x82f: v82f(0x40) = CONST 
    0x831: v831 = MLOAD v82f(0x40)
    0x834: v834 = ISZERO v1289(0x1)
    0x835: v835 = ISZERO v834
    0x836: v836 = ISZERO v835
    0x837: v837 = ISZERO v836
    0x839: MSTORE v831, v837
    0x83a: v83a(0x20) = CONST 
    0x83c: v83c = ADD v83a(0x20), v831
    0x840: v840(0x40) = CONST 
    0x842: v842 = MLOAD v840(0x40)
    0x845: v845 = SUB v83c, v842
    0x847: RETURN v842, v845

}

function allowance(address,address)() public {
    Begin block 0x848
    prev=[], succ=[0x84f, 0x853]
    =================================
    0x849: v849 = CALLVALUE 
    0x84a: v84a = ISZERO v849
    0x84b: v84b(0x853) = CONST 
    0x84e: JUMPI v84b(0x853), v84a

    Begin block 0x84f
    prev=[0x848], succ=[]
    =================================
    0x84f: v84f(0x0) = CONST 
    0x852: REVERT v84f(0x0), v84f(0x0)

    Begin block 0x853
    prev=[0x848], succ=[0x1293]
    =================================
    0x854: v854(0x89e) = CONST 
    0x857: v857(0x4) = CONST 
    0x85b: v85b = CALLDATALOAD v857(0x4)
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v85b
    0x873: v873(0x20) = CONST 
    0x875: v875(0x24) = ADD v873(0x20), v857(0x4)
    0x87a: v87a = CALLDATALOAD v875(0x24)
    0x87b: v87b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x890: v890 = AND v87b(0xffffffffffffffffffffffffffffffffffffffff), v87a
    0x892: v892(0x20) = CONST 
    0x894: v894(0x44) = ADD v892(0x20), v875(0x24)
    0x89a: v89a(0x1293) = CONST 
    0x89d: JUMP v89a(0x1293)

    Begin block 0x1293
    prev=[0x853], succ=[0x89e]
    =================================
    0x1294: v1294(0x0) = CONST 
    0x1296: v1296(0x1) = CONST 
    0x1298: v1298(0x0) = CONST 
    0x129b: v129b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b0: v12b0 = AND v129b(0xffffffffffffffffffffffffffffffffffffffff), v871
    0x12b1: v12b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c6: v12c6 = AND v12b1(0xffffffffffffffffffffffffffffffffffffffff), v12b0
    0x12c8: MSTORE v1298(0x0), v12c6
    0x12c9: v12c9(0x20) = CONST 
    0x12cb: v12cb(0x20) = ADD v12c9(0x20), v1298(0x0)
    0x12ce: MSTORE v12cb(0x20), v1296(0x1)
    0x12cf: v12cf(0x20) = CONST 
    0x12d1: v12d1(0x40) = ADD v12cf(0x20), v12cb(0x20)
    0x12d2: v12d2(0x0) = CONST 
    0x12d4: v12d4 = SHA3 v12d2(0x0), v12d1(0x40)
    0x12d5: v12d5(0x0) = CONST 
    0x12d8: v12d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ed: v12ed = AND v12d8(0xffffffffffffffffffffffffffffffffffffffff), v890
    0x12ee: v12ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1303: v1303 = AND v12ee(0xffffffffffffffffffffffffffffffffffffffff), v12ed
    0x1305: MSTORE v12d5(0x0), v1303
    0x1306: v1306(0x20) = CONST 
    0x1308: v1308(0x20) = ADD v1306(0x20), v12d5(0x0)
    0x130b: MSTORE v1308(0x20), v12d4
    0x130c: v130c(0x20) = CONST 
    0x130e: v130e(0x40) = ADD v130c(0x20), v1308(0x20)
    0x130f: v130f(0x0) = CONST 
    0x1311: v1311 = SHA3 v130f(0x0), v130e(0x40)
    0x1312: v1312 = SLOAD v1311
    0x1319: JUMP v854(0x89e)

    Begin block 0x89e
    prev=[0x1293], succ=[]
    =================================
    0x89f: v89f(0x40) = CONST 
    0x8a1: v8a1 = MLOAD v89f(0x40)
    0x8a5: MSTORE v8a1, v1312
    0x8a6: v8a6(0x20) = CONST 
    0x8a8: v8a8 = ADD v8a6(0x20), v8a1
    0x8ac: v8ac(0x40) = CONST 
    0x8ae: v8ae = MLOAD v8ac(0x40)
    0x8b1: v8b1 = SUB v8a8, v8ae
    0x8b3: RETURN v8ae, v8b1

}

function 0x8b4(v8b4arg0) private {
    Begin block 0x8b4
    prev=[], succ=[0x904, 0x1c9b4]
    =================================
    0x8b5: v8b5(0x3) = CONST 
    0x8b8: v8b8 = SLOAD v8b5(0x3)
    0x8b9: v8b9(0x1) = CONST 
    0x8bc: v8bc(0x1) = CONST 
    0x8be: v8be = AND v8bc(0x1), v8b8
    0x8bf: v8bf = ISZERO v8be
    0x8c0: v8c0(0x100) = CONST 
    0x8c3: v8c3 = MUL v8c0(0x100), v8bf
    0x8c4: v8c4 = SUB v8c3, v8b9(0x1)
    0x8c5: v8c5 = AND v8c4, v8b8
    0x8c6: v8c6(0x2) = CONST 
    0x8c9: v8c9 = DIV v8c5, v8c6(0x2)
    0x8cb: v8cb(0x1f) = CONST 
    0x8cd: v8cd = ADD v8cb(0x1f), v8c9
    0x8ce: v8ce(0x20) = CONST 
    0x8d2: v8d2 = DIV v8cd, v8ce(0x20)
    0x8d3: v8d3 = MUL v8d2, v8ce(0x20)
    0x8d4: v8d4(0x20) = CONST 
    0x8d6: v8d6 = ADD v8d4(0x20), v8d3
    0x8d7: v8d7(0x40) = CONST 
    0x8d9: v8d9 = MLOAD v8d7(0x40)
    0x8dc: v8dc = ADD v8d9, v8d6
    0x8dd: v8dd(0x40) = CONST 
    0x8df: MSTORE v8dd(0x40), v8dc
    0x8e6: MSTORE v8d9, v8c9
    0x8e7: v8e7(0x20) = CONST 
    0x8e9: v8e9 = ADD v8e7(0x20), v8d9
    0x8ec: v8ec = SLOAD v8b5(0x3)
    0x8ed: v8ed(0x1) = CONST 
    0x8f0: v8f0(0x1) = CONST 
    0x8f2: v8f2 = AND v8f0(0x1), v8ec
    0x8f3: v8f3 = ISZERO v8f2
    0x8f4: v8f4(0x100) = CONST 
    0x8f7: v8f7 = MUL v8f4(0x100), v8f3
    0x8f8: v8f8 = SUB v8f7, v8ed(0x1)
    0x8f9: v8f9 = AND v8f8, v8ec
    0x8fa: v8fa(0x2) = CONST 
    0x8fd: v8fd = DIV v8f9, v8fa(0x2)
    0x8ff: v8ff = ISZERO v8fd
    0x900: v900(0x1c9b4) = CONST 
    0x903: JUMPI v900(0x1c9b4), v8ff

    Begin block 0x904
    prev=[0x8b4], succ=[0x90c, 0x91f]
    =================================
    0x905: v905(0x1f) = CONST 
    0x907: v907 = LT v905(0x1f), v8fd
    0x908: v908(0x91f) = CONST 
    0x90b: JUMPI v908(0x91f), v907

    Begin block 0x90c
    prev=[0x904], succ=[0x1c9db]
    =================================
    0x90c: v90c(0x100) = CONST 
    0x911: v911 = SLOAD v8b5(0x3)
    0x912: v912 = DIV v911, v90c(0x100)
    0x913: v913 = MUL v912, v90c(0x100)
    0x915: MSTORE v8e9, v913
    0x917: v917(0x20) = CONST 
    0x919: v919 = ADD v917(0x20), v8e9
    0x91b: v91b(0x1c9db) = CONST 
    0x91e: JUMP v91b(0x1c9db)

    Begin block 0x1c9db
    prev=[0x90c], succ=[]
    =================================
    0x1c9e2: RETURNPRIVATE v8b4arg0, v8d9, v8b4arg0

    Begin block 0x91f
    prev=[0x904], succ=[0x92d]
    =================================
    0x921: v921 = ADD v8e9, v8fd
    0x924: v924(0x0) = CONST 
    0x926: MSTORE v924(0x0), v8b5(0x3)
    0x927: v927(0x20) = CONST 
    0x929: v929(0x0) = CONST 
    0x92b: v92b = SHA3 v929(0x0), v927(0x20)
    0x6caa: v6caa(0x92d) = CONST 
    0x6cca: JUMP v6caa(0x92d)

    Begin block 0x92d
    prev=[0x91f, 0x92d], succ=[0x92d, 0x941]
    =================================
    0x92d_0x0: v92d_0 = PHI v8e9, v939
    0x92d_0x1: v92d_1 = PHI v92b, v935
    0x92f: v92f = SLOAD v92d_1
    0x931: MSTORE v92d_0, v92f
    0x933: v933(0x1) = CONST 
    0x935: v935 = ADD v933(0x1), v92d_1
    0x937: v937(0x20) = CONST 
    0x939: v939 = ADD v937(0x20), v92d_0
    0x93c: v93c = GT v921, v939
    0x93d: v93d(0x92d) = CONST 
    0x940: JUMPI v93d(0x92d), v93c

    Begin block 0x941
    prev=[0x92d], succ=[0x1cae9]
    =================================
    0x943: v943 = SUB v939, v921
    0x944: v944(0x1f) = CONST 
    0x946: v946 = AND v944(0x1f), v943
    0x948: v948 = ADD v921, v946
    0x76aa: v76aa(0x1cae9) = CONST 
    0x76ca: JUMP v76aa(0x1cae9)

    Begin block 0x1cae9
    prev=[0x941], succ=[]
    =================================
    0x1caf0: RETURNPRIVATE v8b4arg0, v8d9, v8b4arg0

    Begin block 0x1c9b4
    prev=[0x8b4], succ=[]
    =================================
    0x1c9bb: RETURNPRIVATE v8b4arg0, v8d9, v8b4arg0

}

function 0xa70(va70arg0, va70arg1, va70arg2, va70arg3) private {
    Begin block 0xa70
    prev=[], succ=[0xabb, 0xb3c]
    =================================
    0xa71: va71(0x0) = CONST 
    0xa74: va74(0x0) = CONST 
    0xa78: va78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8d: va8d = AND va78(0xffffffffffffffffffffffffffffffffffffffff), va70arg2
    0xa8e: va8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa3: vaa3 = AND va8e(0xffffffffffffffffffffffffffffffffffffffff), va8d
    0xaa5: MSTORE va74(0x0), vaa3
    0xaa6: vaa6(0x20) = CONST 
    0xaa8: vaa8(0x20) = ADD vaa6(0x20), va74(0x0)
    0xaab: MSTORE vaa8(0x20), va74(0x0)
    0xaac: vaac(0x20) = CONST 
    0xaae: vaae(0x40) = ADD vaac(0x20), vaa8(0x20)
    0xaaf: vaaf(0x0) = CONST 
    0xab1: vab1 = SHA3 vaaf(0x0), vaae(0x40)
    0xab2: vab2 = SLOAD vab1
    0xab3: vab3 = LT vab2, va70arg0
    0xab4: vab4 = ISZERO vab3
    0xab6: vab6 = ISZERO vab4
    0xab7: vab7(0xb3c) = CONST 
    0xaba: JUMPI vab7(0xb3c), vab6

    Begin block 0xabb
    prev=[0xa70], succ=[0xb3c]
    =================================
    0xabd: vabd(0x1) = CONST 
    0xabf: vabf(0x0) = CONST 
    0xac2: vac2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad7: vad7 = AND vac2(0xffffffffffffffffffffffffffffffffffffffff), va70arg2
    0xad8: vad8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaed: vaed = AND vad8(0xffffffffffffffffffffffffffffffffffffffff), vad7
    0xaef: MSTORE vabf(0x0), vaed
    0xaf0: vaf0(0x20) = CONST 
    0xaf2: vaf2(0x20) = ADD vaf0(0x20), vabf(0x0)
    0xaf5: MSTORE vaf2(0x20), vabd(0x1)
    0xaf6: vaf6(0x20) = CONST 
    0xaf8: vaf8(0x40) = ADD vaf6(0x20), vaf2(0x20)
    0xaf9: vaf9(0x0) = CONST 
    0xafb: vafb = SHA3 vaf9(0x0), vaf8(0x40)
    0xafc: vafc(0x0) = CONST 
    0xafe: vafe = CALLER 
    0xaff: vaff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb14: vb14 = AND vaff(0xffffffffffffffffffffffffffffffffffffffff), vafe
    0xb15: vb15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2a: vb2a = AND vb15(0xffffffffffffffffffffffffffffffffffffffff), vb14
    0xb2c: MSTORE vafc(0x0), vb2a
    0xb2d: vb2d(0x20) = CONST 
    0xb2f: vb2f(0x20) = ADD vb2d(0x20), vafc(0x0)
    0xb32: MSTORE vb2f(0x20), vafb
    0xb33: vb33(0x20) = CONST 
    0xb35: vb35(0x40) = ADD vb33(0x20), vb2f(0x20)
    0xb36: vb36(0x0) = CONST 
    0xb38: vb38 = SHA3 vb36(0x0), vb35(0x40)
    0xb39: vb39 = SLOAD vb38
    0xb3a: vb3a = LT vb39, va70arg0
    0xb3b: vb3b = ISZERO vb3a
    0x80aa: v80aa(0xb3c) = CONST 
    0x80ca: JUMP v80aa(0xb3c)

    Begin block 0xb3c
    prev=[0xa70, 0xabb], succ=[0xb43, 0xb48]
    =================================
    0xb3c_0x0: vb3c_0 = PHI vab4, vb3b
    0xb3e: vb3e = ISZERO vb3c_0
    0xb3f: vb3f(0xb48) = CONST 
    0xb42: JUMPI vb3f(0xb48), vb3e

    Begin block 0xb43
    prev=[0xb3c], succ=[0xb48]
    =================================
    0xb44: vb44(0x0) = CONST 
    0xb47: vb47 = GT va70arg0, vb44(0x0)
    0x8aaa: v8aaa(0xb48) = CONST 
    0x8aca: JUMP v8aaa(0xb48)

    Begin block 0xb48
    prev=[0xb3c, 0xb43], succ=[0xb4e, 0xcdd]
    =================================
    0xb48_0x0: vb48_0 = PHI vab4, vb3b, vb47
    0xb49: vb49 = ISZERO vb48_0
    0xb4a: vb4a(0xcdd) = CONST 
    0xb4d: JUMPI vb4a(0xcdd), vb49

    Begin block 0xb4e
    prev=[0xb48], succ=[0x1ca02]
    =================================
    0xb4f: vb4f(0x0) = CONST 
    0xb53: vb53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb68: vb68 = AND vb53(0xffffffffffffffffffffffffffffffffffffffff), va70arg1
    0xb69: vb69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7e: vb7e = AND vb69(0xffffffffffffffffffffffffffffffffffffffff), vb68
    0xb80: MSTORE vb4f(0x0), vb7e
    0xb81: vb81(0x20) = CONST 
    0xb83: vb83(0x20) = ADD vb81(0x20), vb4f(0x0)
    0xb86: MSTORE vb83(0x20), vb4f(0x0)
    0xb87: vb87(0x20) = CONST 
    0xb89: vb89(0x40) = ADD vb87(0x20), vb83(0x20)
    0xb8a: vb8a(0x0) = CONST 
    0xb8c: vb8c = SHA3 vb8a(0x0), vb89(0x40)
    0xb8d: vb8d(0x0) = CONST 
    0xb91: vb91 = SLOAD vb8c
    0xb92: vb92 = ADD vb91, va70arg0
    0xb98: SSTORE vb8c, vb92
    0xb9b: vb9b(0x0) = CONST 
    0xb9f: vb9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb4: vbb4 = AND vb9f(0xffffffffffffffffffffffffffffffffffffffff), va70arg2
    0xbb5: vbb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbca: vbca = AND vbb5(0xffffffffffffffffffffffffffffffffffffffff), vbb4
    0xbcc: MSTORE vb9b(0x0), vbca
    0xbcd: vbcd(0x20) = CONST 
    0xbcf: vbcf(0x20) = ADD vbcd(0x20), vb9b(0x0)
    0xbd2: MSTORE vbcf(0x20), vb9b(0x0)
    0xbd3: vbd3(0x20) = CONST 
    0xbd5: vbd5(0x40) = ADD vbd3(0x20), vbcf(0x20)
    0xbd6: vbd6(0x0) = CONST 
    0xbd8: vbd8 = SHA3 vbd6(0x0), vbd5(0x40)
    0xbd9: vbd9(0x0) = CONST 
    0xbdd: vbdd = SLOAD vbd8
    0xbde: vbde = SUB vbdd, va70arg0
    0xbe4: SSTORE vbd8, vbde
    0xbe7: vbe7(0x1) = CONST 
    0xbe9: vbe9(0x0) = CONST 
    0xbec: vbec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc01: vc01 = AND vbec(0xffffffffffffffffffffffffffffffffffffffff), va70arg2
    0xc02: vc02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc17: vc17 = AND vc02(0xffffffffffffffffffffffffffffffffffffffff), vc01
    0xc19: MSTORE vbe9(0x0), vc17
    0xc1a: vc1a(0x20) = CONST 
    0xc1c: vc1c(0x20) = ADD vc1a(0x20), vbe9(0x0)
    0xc1f: MSTORE vc1c(0x20), vbe7(0x1)
    0xc20: vc20(0x20) = CONST 
    0xc22: vc22(0x40) = ADD vc20(0x20), vc1c(0x20)
    0xc23: vc23(0x0) = CONST 
    0xc25: vc25 = SHA3 vc23(0x0), vc22(0x40)
    0xc26: vc26(0x0) = CONST 
    0xc28: vc28 = CALLER 
    0xc29: vc29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3e: vc3e = AND vc29(0xffffffffffffffffffffffffffffffffffffffff), vc28
    0xc3f: vc3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc54: vc54 = AND vc3f(0xffffffffffffffffffffffffffffffffffffffff), vc3e
    0xc56: MSTORE vc26(0x0), vc54
    0xc57: vc57(0x20) = CONST 
    0xc59: vc59(0x20) = ADD vc57(0x20), vc26(0x0)
    0xc5c: MSTORE vc59(0x20), vc25
    0xc5d: vc5d(0x20) = CONST 
    0xc5f: vc5f(0x40) = ADD vc5d(0x20), vc59(0x20)
    0xc60: vc60(0x0) = CONST 
    0xc62: vc62 = SHA3 vc60(0x0), vc5f(0x40)
    0xc63: vc63(0x0) = CONST 
    0xc67: vc67 = SLOAD vc62
    0xc68: vc68 = SUB vc67, va70arg0
    0xc6e: SSTORE vc62, vc68
    0xc71: vc71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc86: vc86 = AND vc71(0xffffffffffffffffffffffffffffffffffffffff), va70arg1
    0xc88: vc88(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9d: vc9d = AND vc88(0xffffffffffffffffffffffffffffffffffffffff), va70arg2
    0xc9e: vc9e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xcc0: vcc0(0x40) = CONST 
    0xcc2: vcc2 = MLOAD vcc0(0x40)
    0xcc6: MSTORE vcc2, va70arg0
    0xcc7: vcc7(0x20) = CONST 
    0xcc9: vcc9 = ADD vcc7(0x20), vcc2
    0xccd: vccd(0x40) = CONST 
    0xccf: vccf = MLOAD vccd(0x40)
    0xcd2: vcd2 = SUB vcc9, vccf
    0xcd4: LOG3 vccf, vcd2, vc9e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc9d, vc86
    0xcd5: vcd5(0x1) = CONST 
    0xcd9: vcd9(0x1ca02) = CONST 
    0xcdc: JUMP vcd9(0x1ca02)

    Begin block 0x1ca02
    prev=[0xb4e], succ=[]
    =================================
    0x1ca08: RETURNPRIVATE va70arg3, vcd5(0x1)

    Begin block 0xcdd
    prev=[0xb48], succ=[0x1cb10]
    =================================
    0xcde: vcde(0x0) = CONST 
    0x94aa: v94aa(0x1cb10) = CONST 
    0x94ca: JUMP v94aa(0x1cb10)

    Begin block 0x1cb10
    prev=[0xcdd], succ=[]
    =================================
    0x1cb16: RETURNPRIVATE va70arg3, vcde(0x0)

}

function 0xcfc(vcfcarg0) private {
    Begin block 0xcfc
    prev=[], succ=[0xd4c, 0x1ca28]
    =================================
    0xcfd: vcfd(0x6) = CONST 
    0xd00: vd00 = SLOAD vcfd(0x6)
    0xd01: vd01(0x1) = CONST 
    0xd04: vd04(0x1) = CONST 
    0xd06: vd06 = AND vd04(0x1), vd00
    0xd07: vd07 = ISZERO vd06
    0xd08: vd08(0x100) = CONST 
    0xd0b: vd0b = MUL vd08(0x100), vd07
    0xd0c: vd0c = SUB vd0b, vd01(0x1)
    0xd0d: vd0d = AND vd0c, vd00
    0xd0e: vd0e(0x2) = CONST 
    0xd11: vd11 = DIV vd0d, vd0e(0x2)
    0xd13: vd13(0x1f) = CONST 
    0xd15: vd15 = ADD vd13(0x1f), vd11
    0xd16: vd16(0x20) = CONST 
    0xd1a: vd1a = DIV vd15, vd16(0x20)
    0xd1b: vd1b = MUL vd1a, vd16(0x20)
    0xd1c: vd1c(0x20) = CONST 
    0xd1e: vd1e = ADD vd1c(0x20), vd1b
    0xd1f: vd1f(0x40) = CONST 
    0xd21: vd21 = MLOAD vd1f(0x40)
    0xd24: vd24 = ADD vd21, vd1e
    0xd25: vd25(0x40) = CONST 
    0xd27: MSTORE vd25(0x40), vd24
    0xd2e: MSTORE vd21, vd11
    0xd2f: vd2f(0x20) = CONST 
    0xd31: vd31 = ADD vd2f(0x20), vd21
    0xd34: vd34 = SLOAD vcfd(0x6)
    0xd35: vd35(0x1) = CONST 
    0xd38: vd38(0x1) = CONST 
    0xd3a: vd3a = AND vd38(0x1), vd34
    0xd3b: vd3b = ISZERO vd3a
    0xd3c: vd3c(0x100) = CONST 
    0xd3f: vd3f = MUL vd3c(0x100), vd3b
    0xd40: vd40 = SUB vd3f, vd35(0x1)
    0xd41: vd41 = AND vd40, vd34
    0xd42: vd42(0x2) = CONST 
    0xd45: vd45 = DIV vd41, vd42(0x2)
    0xd47: vd47 = ISZERO vd45
    0xd48: vd48(0x1ca28) = CONST 
    0xd4b: JUMPI vd48(0x1ca28), vd47

    Begin block 0xd4c
    prev=[0xcfc], succ=[0xd54, 0xd67]
    =================================
    0xd4d: vd4d(0x1f) = CONST 
    0xd4f: vd4f = LT vd4d(0x1f), vd45
    0xd50: vd50(0xd67) = CONST 
    0xd53: JUMPI vd50(0xd67), vd4f

    Begin block 0xd54
    prev=[0xd4c], succ=[0x1ca4f]
    =================================
    0xd54: vd54(0x100) = CONST 
    0xd59: vd59 = SLOAD vcfd(0x6)
    0xd5a: vd5a = DIV vd59, vd54(0x100)
    0xd5b: vd5b = MUL vd5a, vd54(0x100)
    0xd5d: MSTORE vd31, vd5b
    0xd5f: vd5f(0x20) = CONST 
    0xd61: vd61 = ADD vd5f(0x20), vd31
    0xd63: vd63(0x1ca4f) = CONST 
    0xd66: JUMP vd63(0x1ca4f)

    Begin block 0x1ca4f
    prev=[0xd54], succ=[]
    =================================
    0x1ca56: RETURNPRIVATE vcfcarg0, vd21, vcfcarg0

    Begin block 0xd67
    prev=[0xd4c], succ=[0xd75]
    =================================
    0xd69: vd69 = ADD vd31, vd45
    0xd6c: vd6c(0x0) = CONST 
    0xd6e: MSTORE vd6c(0x0), vcfd(0x6)
    0xd6f: vd6f(0x20) = CONST 
    0xd71: vd71(0x0) = CONST 
    0xd73: vd73 = SHA3 vd71(0x0), vd6f(0x20)
    0x9eaa: v9eaa(0xd75) = CONST 
    0x9eca: JUMP v9eaa(0xd75)

    Begin block 0xd75
    prev=[0xd67, 0xd75], succ=[0xd75, 0xd89]
    =================================
    0xd75_0x0: vd75_0 = PHI vd31, vd81
    0xd75_0x1: vd75_1 = PHI vd73, vd7d
    0xd77: vd77 = SLOAD vd75_1
    0xd79: MSTORE vd75_0, vd77
    0xd7b: vd7b(0x1) = CONST 
    0xd7d: vd7d = ADD vd7b(0x1), vd75_1
    0xd7f: vd7f(0x20) = CONST 
    0xd81: vd81 = ADD vd7f(0x20), vd75_0
    0xd84: vd84 = GT vd69, vd81
    0xd85: vd85(0xd75) = CONST 
    0xd88: JUMPI vd85(0xd75), vd84

    Begin block 0xd89
    prev=[0xd75], succ=[0x1cb36]
    =================================
    0xd8b: vd8b = SUB vd81, vd69
    0xd8c: vd8c(0x1f) = CONST 
    0xd8e: vd8e = AND vd8c(0x1f), vd8b
    0xd90: vd90 = ADD vd69, vd8e
    0xa8aa: va8aa(0x1cb36) = CONST 
    0xa8ca: JUMP va8aa(0x1cb36)

    Begin block 0x1cb36
    prev=[0xd89], succ=[]
    =================================
    0x1cb3d: RETURNPRIVATE vcfcarg0, vd21, vcfcarg0

    Begin block 0x1ca28
    prev=[0xcfc], succ=[]
    =================================
    0x1ca2f: RETURNPRIVATE vcfcarg0, vd21, vcfcarg0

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
    prev=[0xd0], succ=[0x385]
    =================================
    0x14d: v14d(0x385) = CONST 
    0x150: JUMP v14d(0x385)

    Begin block 0x385
    prev=[0x14d, 0x384], succ=[]
    =================================
    0x387: STOP 

    Begin block 0x151
    prev=[0xd0], succ=[0x380, 0x384]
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
    0x37b: v37b = ISZERO v37a
    0x37c: v37c(0x384) = CONST 
    0x37f: JUMPI v37c(0x384), v37b

    Begin block 0x380
    prev=[0x151], succ=[]
    =================================
    0x380: v380(0x0) = CONST 
    0x383: REVERT v380(0x0), v380(0x0)

    Begin block 0x384
    prev=[0x151], succ=[0x385]
    =================================
    0x26aa: v26aa(0x385) = CONST 
    0x26ca: JUMP v26aa(0x385)

}

function 0xdee(vdeearg0) private {
    Begin block 0xdee
    prev=[], succ=[0xe3e, 0x1ca76]
    =================================
    0xdef: vdef(0x5) = CONST 
    0xdf2: vdf2 = SLOAD vdef(0x5)
    0xdf3: vdf3(0x1) = CONST 
    0xdf6: vdf6(0x1) = CONST 
    0xdf8: vdf8 = AND vdf6(0x1), vdf2
    0xdf9: vdf9 = ISZERO vdf8
    0xdfa: vdfa(0x100) = CONST 
    0xdfd: vdfd = MUL vdfa(0x100), vdf9
    0xdfe: vdfe = SUB vdfd, vdf3(0x1)
    0xdff: vdff = AND vdfe, vdf2
    0xe00: ve00(0x2) = CONST 
    0xe03: ve03 = DIV vdff, ve00(0x2)
    0xe05: ve05(0x1f) = CONST 
    0xe07: ve07 = ADD ve05(0x1f), ve03
    0xe08: ve08(0x20) = CONST 
    0xe0c: ve0c = DIV ve07, ve08(0x20)
    0xe0d: ve0d = MUL ve0c, ve08(0x20)
    0xe0e: ve0e(0x20) = CONST 
    0xe10: ve10 = ADD ve0e(0x20), ve0d
    0xe11: ve11(0x40) = CONST 
    0xe13: ve13 = MLOAD ve11(0x40)
    0xe16: ve16 = ADD ve13, ve10
    0xe17: ve17(0x40) = CONST 
    0xe19: MSTORE ve17(0x40), ve16
    0xe20: MSTORE ve13, ve03
    0xe21: ve21(0x20) = CONST 
    0xe23: ve23 = ADD ve21(0x20), ve13
    0xe26: ve26 = SLOAD vdef(0x5)
    0xe27: ve27(0x1) = CONST 
    0xe2a: ve2a(0x1) = CONST 
    0xe2c: ve2c = AND ve2a(0x1), ve26
    0xe2d: ve2d = ISZERO ve2c
    0xe2e: ve2e(0x100) = CONST 
    0xe31: ve31 = MUL ve2e(0x100), ve2d
    0xe32: ve32 = SUB ve31, ve27(0x1)
    0xe33: ve33 = AND ve32, ve26
    0xe34: ve34(0x2) = CONST 
    0xe37: ve37 = DIV ve33, ve34(0x2)
    0xe39: ve39 = ISZERO ve37
    0xe3a: ve3a(0x1ca76) = CONST 
    0xe3d: JUMPI ve3a(0x1ca76), ve39

    Begin block 0xe3e
    prev=[0xdee], succ=[0xe46, 0xe59]
    =================================
    0xe3f: ve3f(0x1f) = CONST 
    0xe41: ve41 = LT ve3f(0x1f), ve37
    0xe42: ve42(0xe59) = CONST 
    0xe45: JUMPI ve42(0xe59), ve41

    Begin block 0xe46
    prev=[0xe3e], succ=[0x1ca9d]
    =================================
    0xe46: ve46(0x100) = CONST 
    0xe4b: ve4b = SLOAD vdef(0x5)
    0xe4c: ve4c = DIV ve4b, ve46(0x100)
    0xe4d: ve4d = MUL ve4c, ve46(0x100)
    0xe4f: MSTORE ve23, ve4d
    0xe51: ve51(0x20) = CONST 
    0xe53: ve53 = ADD ve51(0x20), ve23
    0xe55: ve55(0x1ca9d) = CONST 
    0xe58: JUMP ve55(0x1ca9d)

    Begin block 0x1ca9d
    prev=[0xe46], succ=[]
    =================================
    0x1caa4: RETURNPRIVATE vdeearg0, ve13, vdeearg0

    Begin block 0xe59
    prev=[0xe3e], succ=[0xe67]
    =================================
    0xe5b: ve5b = ADD ve23, ve37
    0xe5e: ve5e(0x0) = CONST 
    0xe60: MSTORE ve5e(0x0), vdef(0x5)
    0xe61: ve61(0x20) = CONST 
    0xe63: ve63(0x0) = CONST 
    0xe65: ve65 = SHA3 ve63(0x0), ve61(0x20)
    0xb2aa: vb2aa(0xe67) = CONST 
    0xb2ca: JUMP vb2aa(0xe67)

    Begin block 0xe67
    prev=[0xe59, 0xe67], succ=[0xe67, 0xe7b]
    =================================
    0xe67_0x0: ve67_0 = PHI ve23, ve73
    0xe67_0x1: ve67_1 = PHI ve65, ve6f
    0xe69: ve69 = SLOAD ve67_1
    0xe6b: MSTORE ve67_0, ve69
    0xe6d: ve6d(0x1) = CONST 
    0xe6f: ve6f = ADD ve6d(0x1), ve67_1
    0xe71: ve71(0x20) = CONST 
    0xe73: ve73 = ADD ve71(0x20), ve67_0
    0xe76: ve76 = GT ve5b, ve73
    0xe77: ve77(0xe67) = CONST 
    0xe7a: JUMPI ve77(0xe67), ve76

    Begin block 0xe7b
    prev=[0xe67], succ=[0x1cb82]
    =================================
    0xe7d: ve7d = SUB ve73, ve5b
    0xe7e: ve7e(0x1f) = CONST 
    0xe80: ve80 = AND ve7e(0x1f), ve7d
    0xe82: ve82 = ADD ve5b, ve80
    0xbcaa: vbcaa(0x1cb82) = CONST 
    0xbcca: JUMP vbcaa(0x1cb82)

    Begin block 0x1cb82
    prev=[0xe7b], succ=[]
    =================================
    0x1cb89: RETURNPRIVATE vdeearg0, ve13, vdeearg0

    Begin block 0x1ca76
    prev=[0xdee], succ=[]
    =================================
    0x1ca7d: RETURNPRIVATE vdeearg0, ve13, vdeearg0

}

function 0xe8c(ve8carg0, ve8carg1, ve8carg2) private {
    Begin block 0xe8c
    prev=[], succ=[0xed7, 0xedc]
    =================================
    0xe8d: ve8d(0x0) = CONST 
    0xe90: ve90(0x0) = CONST 
    0xe93: ve93 = CALLER 
    0xe94: ve94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea9: vea9 = AND ve94(0xffffffffffffffffffffffffffffffffffffffff), ve93
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebf: vebf = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), vea9
    0xec1: MSTORE ve90(0x0), vebf
    0xec2: vec2(0x20) = CONST 
    0xec4: vec4(0x20) = ADD vec2(0x20), ve90(0x0)
    0xec7: MSTORE vec4(0x20), ve90(0x0)
    0xec8: vec8(0x20) = CONST 
    0xeca: veca(0x40) = ADD vec8(0x20), vec4(0x20)
    0xecb: vecb(0x0) = CONST 
    0xecd: vecd = SHA3 vecb(0x0), veca(0x40)
    0xece: vece = SLOAD vecd
    0xecf: vecf = LT vece, ve8carg0
    0xed0: ved0 = ISZERO vecf
    0xed2: ved2 = ISZERO ved0
    0xed3: ved3(0xedc) = CONST 
    0xed6: JUMPI ved3(0xedc), ved2

    Begin block 0xed7
    prev=[0xe8c], succ=[0xedc]
    =================================
    0xed8: ved8(0x0) = CONST 
    0xedb: vedb = GT ve8carg0, ved8(0x0)
    0xc6aa: vc6aa(0xedc) = CONST 
    0xc6ca: JUMP vc6aa(0xedc)

    Begin block 0xedc
    prev=[0xe8c, 0xed7], succ=[0xee2, 0xfe7]
    =================================
    0xedc_0x0: vedc_0 = PHI ved0, vedb
    0xedd: vedd = ISZERO vedc_0
    0xede: vede(0xfe7) = CONST 
    0xee1: JUMPI vede(0xfe7), vedd

    Begin block 0xee2
    prev=[0xedc], succ=[0x1cac4]
    =================================
    0xee3: vee3(0x0) = CONST 
    0xee6: vee6 = CALLER 
    0xee7: vee7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefc: vefc = AND vee7(0xffffffffffffffffffffffffffffffffffffffff), vee6
    0xefd: vefd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf12: vf12 = AND vefd(0xffffffffffffffffffffffffffffffffffffffff), vefc
    0xf14: MSTORE vee3(0x0), vf12
    0xf15: vf15(0x20) = CONST 
    0xf17: vf17(0x20) = ADD vf15(0x20), vee3(0x0)
    0xf1a: MSTORE vf17(0x20), vee3(0x0)
    0xf1b: vf1b(0x20) = CONST 
    0xf1d: vf1d(0x40) = ADD vf1b(0x20), vf17(0x20)
    0xf1e: vf1e(0x0) = CONST 
    0xf20: vf20 = SHA3 vf1e(0x0), vf1d(0x40)
    0xf21: vf21(0x0) = CONST 
    0xf25: vf25 = SLOAD vf20
    0xf26: vf26 = SUB vf25, ve8carg0
    0xf2c: SSTORE vf20, vf26
    0xf2f: vf2f(0x0) = CONST 
    0xf33: vf33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf48: vf48 = AND vf33(0xffffffffffffffffffffffffffffffffffffffff), ve8carg1
    0xf49: vf49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5e: vf5e = AND vf49(0xffffffffffffffffffffffffffffffffffffffff), vf48
    0xf60: MSTORE vf2f(0x0), vf5e
    0xf61: vf61(0x20) = CONST 
    0xf63: vf63(0x20) = ADD vf61(0x20), vf2f(0x0)
    0xf66: MSTORE vf63(0x20), vf2f(0x0)
    0xf67: vf67(0x20) = CONST 
    0xf69: vf69(0x40) = ADD vf67(0x20), vf63(0x20)
    0xf6a: vf6a(0x0) = CONST 
    0xf6c: vf6c = SHA3 vf6a(0x0), vf69(0x40)
    0xf6d: vf6d(0x0) = CONST 
    0xf71: vf71 = SLOAD vf6c
    0xf72: vf72 = ADD vf71, ve8carg0
    0xf78: SSTORE vf6c, vf72
    0xf7b: vf7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf90: vf90 = AND vf7b(0xffffffffffffffffffffffffffffffffffffffff), ve8carg1
    0xf91: vf91 = CALLER 
    0xf92: vf92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa7: vfa7 = AND vf92(0xffffffffffffffffffffffffffffffffffffffff), vf91
    0xfa8: vfa8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xfca: vfca(0x40) = CONST 
    0xfcc: vfcc = MLOAD vfca(0x40)
    0xfd0: MSTORE vfcc, ve8carg0
    0xfd1: vfd1(0x20) = CONST 
    0xfd3: vfd3 = ADD vfd1(0x20), vfcc
    0xfd7: vfd7(0x40) = CONST 
    0xfd9: vfd9 = MLOAD vfd7(0x40)
    0xfdc: vfdc = SUB vfd3, vfd9
    0xfde: LOG3 vfd9, vfdc, vfa8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfa7, vf90
    0xfdf: vfdf(0x1) = CONST 
    0xfe3: vfe3(0x1cac4) = CONST 
    0xfe6: JUMP vfe3(0x1cac4)

    Begin block 0x1cac4
    prev=[0xee2], succ=[]
    =================================
    0x1cac9: RETURNPRIVATE ve8carg2, vfdf(0x1)

    Begin block 0xfe7
    prev=[0xedc], succ=[0x1cb5d]
    =================================
    0xfe8: vfe8(0x0) = CONST 
    0xd0aa: vd0aa(0x1cb5d) = CONST 
    0xd0ca: JUMP vd0aa(0x1cb5d)

    Begin block 0x1cb5d
    prev=[0xfe7], succ=[]
    =================================
    0x1cb62: RETURNPRIVATE ve8carg2, vfe8(0x0)

}

