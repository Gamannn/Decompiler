// ---- Gigahorse recovered facts ----
// Contract: b04_contract_188
// Public functions (8):
//   active()  [0x2fb0c5e]
//   contractbalance()  [0x30e4f9aa]
//   fallback()  [0x00000000]
//   price()  [0xa035b1fe]
//   price(uint256)  [0x26a49e37]
//   settings(uint256,uint256)  [0x1fe45e1]
//   used(address)  [0xc497da8d]
//   withdrawAdmin()  [0x4c76af0]
// Storage (4 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (2):
//   fallback() guarded by 0x3
//   withdrawAdmin() guarded by CONSTANT_0x67dc443aecece8353fe158e5f562873808f12c11
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x14890]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xf890: vf890(0x14890) = CONST 
    0xf8b0: JUMPI vf890(0x14890), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x15290]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1fe45e1) = CONST 
    0x3c: v3c = EQ v37(0x1fe45e1), v35
    0x10290: v10290(0x15290) = CONST 
    0x102b0: JUMPI v10290(0x15290), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x15c90]
    =================================
    0x42: v42(0x2fb0c5e) = CONST 
    0x47: v47 = EQ v42(0x2fb0c5e), v35
    0x10c90: v10c90(0x15c90) = CONST 
    0x10cb0: JUMPI v10c90(0x15c90), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x16690]
    =================================
    0x4d: v4d(0x4c76af0) = CONST 
    0x52: v52 = EQ v4d(0x4c76af0), v35
    0x11690: v11690(0x16690) = CONST 
    0x116b0: JUMPI v11690(0x16690), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x17090]
    =================================
    0x58: v58(0x26a49e37) = CONST 
    0x5d: v5d = EQ v58(0x26a49e37), v35
    0x12090: v12090(0x17090) = CONST 
    0x120b0: JUMPI v12090(0x17090), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x17a90]
    =================================
    0x63: v63(0x30e4f9aa) = CONST 
    0x68: v68 = EQ v63(0x30e4f9aa), v35
    0x12a90: v12a90(0x17a90) = CONST 
    0x12ab0: JUMPI v12a90(0x17a90), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x18490]
    =================================
    0x6e: v6e(0xa035b1fe) = CONST 
    0x73: v73 = EQ v6e(0xa035b1fe), v35
    0x13490: v13490(0x18490) = CONST 
    0x134b0: JUMPI v13490(0x18490), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x14890, 0x18e90]
    =================================
    0x79: v79(0xc497da8d) = CONST 
    0x7e: v7e = EQ v79(0xc497da8d), v35
    0x13e90: v13e90(0x18e90) = CONST 
    0x13eb0: JUMPI v13e90(0x18e90), v7e

    Begin block 0x14890
    prev=[0x0, 0x78], succ=[]
    =================================
    0x148b0: v148b0(0x83) = CONST 
    0x148d0: CALLPRIVATE v148b0(0x83)

    Begin block 0x18e90
    prev=[0x78], succ=[]
    =================================
    0x18eb0: v18eb0(0x475) = CONST 
    0x18ed0: CALLPRIVATE v18eb0(0x475)

    Begin block 0x18490
    prev=[0x6d], succ=[]
    =================================
    0x184b0: v184b0(0x44a) = CONST 
    0x184d0: CALLPRIVATE v184b0(0x44a)

    Begin block 0x17a90
    prev=[0x62], succ=[]
    =================================
    0x17ab0: v17ab0(0x41f) = CONST 
    0x17ad0: CALLPRIVATE v17ab0(0x41f)

    Begin block 0x17090
    prev=[0x57], succ=[]
    =================================
    0x170b0: v170b0(0x3da) = CONST 
    0x170d0: CALLPRIVATE v170b0(0x3da)

    Begin block 0x16690
    prev=[0x4c], succ=[]
    =================================
    0x166b0: v166b0(0x3ab) = CONST 
    0x166d0: CALLPRIVATE v166b0(0x3ab)

    Begin block 0x15c90
    prev=[0x41], succ=[]
    =================================
    0x15cb0: v15cb0(0x380) = CONST 
    0x15cd0: CALLPRIVATE v15cb0(0x380)

    Begin block 0x15290
    prev=[0xd], succ=[]
    =================================
    0x152b0: v152b0(0x331) = CONST 
    0x152d0: CALLPRIVATE v152b0(0x331)

}

function settings(uint256,uint256)() public {
    Begin block 0x331
    prev=[], succ=[0x339, 0x33d]
    =================================
    0x332: v332 = CALLVALUE 
    0x334: v334 = ISZERO v332
    0x335: v335(0x33d) = CONST 
    0x338: JUMPI v335(0x33d), v334

    Begin block 0x339
    prev=[0x331], succ=[]
    =================================
    0x339: v339(0x0) = CONST 
    0x33c: REVERT v339(0x0), v339(0x0)

    Begin block 0x33d
    prev=[0x331], succ=[0x366]
    =================================
    0x33f: v33f(0x366) = CONST 
    0x342: v342(0x4) = CONST 
    0x345: v345 = CALLDATASIZE 
    0x346: v346 = SUB v345, v342(0x4)
    0x348: v348 = ADD v342(0x4), v346
    0x34c: v34c = CALLDATALOAD v342(0x4)
    0x34e: v34e(0x20) = CONST 
    0x350: v350(0x24) = ADD v34e(0x20), v342(0x4)
    0x356: v356 = CALLDATALOAD v350(0x24)
    0x358: v358(0x20) = CONST 
    0x35a: v35a(0x44) = ADD v358(0x20), v350(0x24)
    0x362: v362(0x4cc) = CONST 
    0x365: v365_0 = CALLPRIVATE v362(0x4cc), v356, v34c, v33f(0x366)

    Begin block 0x366
    prev=[0x33d], succ=[]
    =================================
    0x367: v367(0x40) = CONST 
    0x369: v369 = MLOAD v367(0x40)
    0x36c: v36c = ISZERO v365_0
    0x36d: v36d = ISZERO v36c
    0x36e: v36e = ISZERO v36d
    0x36f: v36f = ISZERO v36e
    0x371: MSTORE v369, v36f
    0x372: v372(0x20) = CONST 
    0x374: v374 = ADD v372(0x20), v369
    0x378: v378(0x40) = CONST 
    0x37a: v37a = MLOAD v378(0x40)
    0x37d: v37d = SUB v374, v37a
    0x37f: RETURN v37a, v37d

}

function active()() public {
    Begin block 0x380
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x381: v381 = CALLVALUE 
    0x383: v383 = ISZERO v381
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x380], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x380], succ=[0x58f]
    =================================
    0x38e: v38e(0x395) = CONST 
    0x391: v391(0x58f) = CONST 
    0x394: JUMP v391(0x58f)

    Begin block 0x58f
    prev=[0x38c], succ=[0x395]
    =================================
    0x590: v590(0x1) = CONST 
    0x592: v592 = SLOAD v590(0x1)
    0x594: JUMP v38e(0x395)

    Begin block 0x395
    prev=[0x58f], succ=[]
    =================================
    0x396: v396(0x40) = CONST 
    0x398: v398 = MLOAD v396(0x40)
    0x39c: MSTORE v398, v592
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f = ADD v39d(0x20), v398
    0x3a3: v3a3(0x40) = CONST 
    0x3a5: v3a5 = MLOAD v3a3(0x40)
    0x3a8: v3a8 = SUB v39f, v3a5
    0x3aa: RETURN v3a5, v3a8

}

function withdrawAdmin()() public {
    Begin block 0x3ab
    prev=[], succ=[0x3b3, 0x3b7]
    =================================
    0x3ac: v3ac = CALLVALUE 
    0x3ae: v3ae = ISZERO v3ac
    0x3af: v3af(0x3b7) = CONST 
    0x3b2: JUMPI v3af(0x3b7), v3ae

    Begin block 0x3b3
    prev=[0x3ab], succ=[]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b6: REVERT v3b3(0x0), v3b3(0x0)

    Begin block 0x3b7
    prev=[0x3ab], succ=[0x595]
    =================================
    0x3b9: v3b9(0x3c0) = CONST 
    0x3bc: v3bc(0x595) = CONST 
    0x3bf: JUMP v3bc(0x595)

    Begin block 0x595
    prev=[0x3b7], succ=[0x5e5, 0x5e9]
    =================================
    0x596: v596(0x0) = CONST 
    0x599: v599(0x0) = CONST 
    0x59c: v59c(0x67dc443aecece8353fe158e5f562873808f12c11) = CONST 
    0x5b1: v5b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c6: v5c6(0x67dc443aecece8353fe158e5f562873808f12c11) = AND v5b1(0xffffffffffffffffffffffffffffffffffffffff), v59c(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x5c7: v5c7 = CALLER 
    0x5c8: v5c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5dd: v5dd = AND v5c8(0xffffffffffffffffffffffffffffffffffffffff), v5c7
    0x5de: v5de = EQ v5dd, v5c6(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x5df: v5df = ISZERO v5de
    0x5e0: v5e0 = ISZERO v5df
    0x5e1: v5e1(0x5e9) = CONST 
    0x5e4: JUMPI v5e1(0x5e9), v5e0

    Begin block 0x5e5
    prev=[0x595], succ=[]
    =================================
    0x5e5: v5e5(0x0) = CONST 
    0x5e8: REVERT v5e5(0x0), v5e5(0x0)

    Begin block 0x5e9
    prev=[0x595], succ=[0x69a, 0x69e]
    =================================
    0x5ea: v5ea(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8) = CONST 
    0x605: v605(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61a: v61a(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8) = AND v605(0xffffffffffffffffffffffffffffffffffffffff), v5ea(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x61b: v61b(0x70a08231) = CONST 
    0x620: v620 = ADDRESS 
    0x621: v621(0x40) = CONST 
    0x623: v623 = MLOAD v621(0x40)
    0x625: v625(0xffffffff) = CONST 
    0x62a: v62a(0x70a08231) = AND v625(0xffffffff), v61b(0x70a08231)
    0x62b: v62b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x649: v649(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v62b(0x100000000000000000000000000000000000000000000000000000000), v62a(0x70a08231)
    0x64b: MSTORE v623, v649(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x64c: v64c(0x4) = CONST 
    0x64e: v64e = ADD v64c(0x4), v623
    0x651: v651(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x666: v666 = AND v651(0xffffffffffffffffffffffffffffffffffffffff), v620
    0x667: v667(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x67c: v67c = AND v667(0xffffffffffffffffffffffffffffffffffffffff), v666
    0x67e: MSTORE v64e, v67c
    0x67f: v67f(0x20) = CONST 
    0x681: v681 = ADD v67f(0x20), v64e
    0x685: v685(0x20) = CONST 
    0x687: v687(0x40) = CONST 
    0x689: v689 = MLOAD v687(0x40)
    0x68c: v68c = SUB v681, v689
    0x68e: v68e(0x0) = CONST 
    0x692: v692 = EXTCODESIZE v61a(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x693: v693 = ISZERO v692
    0x695: v695 = ISZERO v693
    0x696: v696(0x69e) = CONST 
    0x699: JUMPI v696(0x69e), v695

    Begin block 0x69a
    prev=[0x5e9], succ=[]
    =================================
    0x69a: v69a(0x0) = CONST 
    0x69d: REVERT v69a(0x0), v69a(0x0)

    Begin block 0x69e
    prev=[0x5e9], succ=[0x6a9, 0x6b2]
    =================================
    0x6a0: v6a0 = GAS 
    0x6a1: v6a1 = CALL v6a0, v61a(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8), v68e(0x0), v689, v68c, v689, v685(0x20)
    0x6a2: v6a2 = ISZERO v6a1
    0x6a4: v6a4 = ISZERO v6a2
    0x6a5: v6a5(0x6b2) = CONST 
    0x6a8: JUMPI v6a5(0x6b2), v6a4

    Begin block 0x6a9
    prev=[0x69e], succ=[]
    =================================
    0x6a9: v6a9 = RETURNDATASIZE 
    0x6aa: v6aa(0x0) = CONST 
    0x6ad: RETURNDATACOPY v6aa(0x0), v6aa(0x0), v6a9
    0x6ae: v6ae = RETURNDATASIZE 
    0x6af: v6af(0x0) = CONST 
    0x6b1: REVERT v6af(0x0), v6ae

    Begin block 0x6b2
    prev=[0x69e], succ=[0x6c4, 0x6c8]
    =================================
    0x6b7: v6b7(0x40) = CONST 
    0x6b9: v6b9 = MLOAD v6b7(0x40)
    0x6ba: v6ba = RETURNDATASIZE 
    0x6bb: v6bb(0x20) = CONST 
    0x6be: v6be = LT v6ba, v6bb(0x20)
    0x6bf: v6bf = ISZERO v6be
    0x6c0: v6c0(0x6c8) = CONST 
    0x6c3: JUMPI v6c0(0x6c8), v6bf

    Begin block 0x6c4
    prev=[0x6b2], succ=[]
    =================================
    0x6c4: v6c4(0x0) = CONST 
    0x6c7: REVERT v6c4(0x0), v6c4(0x0)

    Begin block 0x6c8
    prev=[0x6b2], succ=[0x6e7, 0x6eb]
    =================================
    0x6ca: v6ca = ADD v6b9, v6ba
    0x6ce: v6ce = MLOAD v6b9
    0x6d0: v6d0(0x20) = CONST 
    0x6d2: v6d2 = ADD v6d0(0x20), v6b9
    0x6dc: v6dc(0x0) = CONST 
    0x6df: v6df = EQ v6ce, v6dc(0x0)
    0x6e0: v6e0 = ISZERO v6df
    0x6e1: v6e1 = ISZERO v6e0
    0x6e2: v6e2 = ISZERO v6e1
    0x6e3: v6e3(0x6eb) = CONST 
    0x6e6: JUMPI v6e3(0x6eb), v6e2

    Begin block 0x6e7
    prev=[0x6c8], succ=[]
    =================================
    0x6e7: v6e7(0x0) = CONST 
    0x6ea: REVERT v6e7(0x0), v6e7(0x0)

    Begin block 0x6eb
    prev=[0x6c8], succ=[0x734, 0x81d]
    =================================
    0x6ec: v6ec(0x67dc443aecece8353fe158e5f562873808f12c11) = CONST 
    0x701: v701(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x716: v716(0x67dc443aecece8353fe158e5f562873808f12c11) = AND v701(0xffffffffffffffffffffffffffffffffffffffff), v6ec(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x717: v717 = CALLER 
    0x718: v718(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72d: v72d = AND v718(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x72e: v72e = EQ v72d, v716(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x72f: v72f = ISZERO v72e
    0x730: v730(0x81d) = CONST 
    0x733: JUMPI v730(0x81d), v72f

    Begin block 0x734
    prev=[0x6eb], succ=[0x7d2, 0x7d6]
    =================================
    0x735: v735(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x74a: v74a = AND v735(0xffffffffffffffffffffffffffffffffffffffff), v5ea(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x74b: v74b(0xa9059cbb) = CONST 
    0x750: v750 = CALLER 
    0x752: v752(0x40) = CONST 
    0x754: v754 = MLOAD v752(0x40)
    0x756: v756(0xffffffff) = CONST 
    0x75b: v75b(0xa9059cbb) = AND v756(0xffffffff), v74b(0xa9059cbb)
    0x75c: v75c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x77a: v77a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v75c(0x100000000000000000000000000000000000000000000000000000000), v75b(0xa9059cbb)
    0x77c: MSTORE v754, v77a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x77d: v77d(0x4) = CONST 
    0x77f: v77f = ADD v77d(0x4), v754
    0x782: v782(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x797: v797 = AND v782(0xffffffffffffffffffffffffffffffffffffffff), v750
    0x798: v798(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ad: v7ad = AND v798(0xffffffffffffffffffffffffffffffffffffffff), v797
    0x7af: MSTORE v77f, v7ad
    0x7b0: v7b0(0x20) = CONST 
    0x7b2: v7b2 = ADD v7b0(0x20), v77f
    0x7b5: MSTORE v7b2, v6ce
    0x7b6: v7b6(0x20) = CONST 
    0x7b8: v7b8 = ADD v7b6(0x20), v7b2
    0x7bd: v7bd(0x20) = CONST 
    0x7bf: v7bf(0x40) = CONST 
    0x7c1: v7c1 = MLOAD v7bf(0x40)
    0x7c4: v7c4 = SUB v7b8, v7c1
    0x7c6: v7c6(0x0) = CONST 
    0x7ca: v7ca = EXTCODESIZE v74a
    0x7cb: v7cb = ISZERO v7ca
    0x7cd: v7cd = ISZERO v7cb
    0x7ce: v7ce(0x7d6) = CONST 
    0x7d1: JUMPI v7ce(0x7d6), v7cd

    Begin block 0x7d2
    prev=[0x734], succ=[]
    =================================
    0x7d2: v7d2(0x0) = CONST 
    0x7d5: REVERT v7d2(0x0), v7d2(0x0)

    Begin block 0x7d6
    prev=[0x734], succ=[0x7e1, 0x7ea]
    =================================
    0x7d8: v7d8 = GAS 
    0x7d9: v7d9 = CALL v7d8, v74a, v7c6(0x0), v7c1, v7c4, v7c1, v7bd(0x20)
    0x7da: v7da = ISZERO v7d9
    0x7dc: v7dc = ISZERO v7da
    0x7dd: v7dd(0x7ea) = CONST 
    0x7e0: JUMPI v7dd(0x7ea), v7dc

    Begin block 0x7e1
    prev=[0x7d6], succ=[]
    =================================
    0x7e1: v7e1 = RETURNDATASIZE 
    0x7e2: v7e2(0x0) = CONST 
    0x7e5: RETURNDATACOPY v7e2(0x0), v7e2(0x0), v7e1
    0x7e6: v7e6 = RETURNDATASIZE 
    0x7e7: v7e7(0x0) = CONST 
    0x7e9: REVERT v7e7(0x0), v7e6

    Begin block 0x7ea
    prev=[0x7d6], succ=[0x7fc, 0x800]
    =================================
    0x7ef: v7ef(0x40) = CONST 
    0x7f1: v7f1 = MLOAD v7ef(0x40)
    0x7f2: v7f2 = RETURNDATASIZE 
    0x7f3: v7f3(0x20) = CONST 
    0x7f6: v7f6 = LT v7f2, v7f3(0x20)
    0x7f7: v7f7 = ISZERO v7f6
    0x7f8: v7f8(0x800) = CONST 
    0x7fb: JUMPI v7f8(0x800), v7f7

    Begin block 0x7fc
    prev=[0x7ea], succ=[]
    =================================
    0x7fc: v7fc(0x0) = CONST 
    0x7ff: REVERT v7fc(0x0), v7fc(0x0)

    Begin block 0x800
    prev=[0x7ea], succ=[0x818, 0x81c]
    =================================
    0x802: v802 = ADD v7f1, v7f2
    0x806: v806 = MLOAD v7f1
    0x808: v808(0x20) = CONST 
    0x80a: v80a = ADD v808(0x20), v7f1
    0x812: v812 = ISZERO v806
    0x813: v813 = ISZERO v812
    0x814: v814(0x81c) = CONST 
    0x817: JUMPI v814(0x81c), v813

    Begin block 0x818
    prev=[0x800], succ=[]
    =================================
    0x818: v818(0x0) = CONST 
    0x81b: REVERT v818(0x0), v818(0x0)

    Begin block 0x81c
    prev=[0x800], succ=[0x81d]
    =================================
    0x295c: v295c(0x81d) = CONST 
    0x297c: JUMP v295c(0x81d)

    Begin block 0x81d
    prev=[0x6eb, 0x81c], succ=[0x83e, 0x89c]
    =================================
    0x81e: v81e(0x0) = CONST 
    0x820: v820 = ADDRESS 
    0x821: v821(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x836: v836 = AND v821(0xffffffffffffffffffffffffffffffffffffffff), v820
    0x837: v837 = BALANCE v836
    0x838: v838 = GT v837, v81e(0x0)
    0x839: v839 = ISZERO v838
    0x83a: v83a(0x89c) = CONST 
    0x83d: JUMPI v83a(0x89c), v839

    Begin block 0x83e
    prev=[0x81d], succ=[0x891, 0x89a]
    =================================
    0x83e: v83e = CALLER 
    0x83f: v83f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x854: v854 = AND v83f(0xffffffffffffffffffffffffffffffffffffffff), v83e
    0x855: v855(0x8fc) = CONST 
    0x858: v858 = ADDRESS 
    0x859: v859(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86e: v86e = AND v859(0xffffffffffffffffffffffffffffffffffffffff), v858
    0x86f: v86f = BALANCE v86e
    0x872: v872 = ISZERO v86f
    0x873: v873 = MUL v872, v855(0x8fc)
    0x875: v875(0x40) = CONST 
    0x877: v877 = MLOAD v875(0x40)
    0x878: v878(0x0) = CONST 
    0x87a: v87a(0x40) = CONST 
    0x87c: v87c = MLOAD v87a(0x40)
    0x87f: v87f = SUB v877, v87c
    0x884: v884 = CALL v873, v854, v86f, v87c, v87f, v87c, v878(0x0)
    0x88a: v88a = ISZERO v884
    0x88c: v88c = ISZERO v88a
    0x88d: v88d(0x89a) = CONST 
    0x890: JUMPI v88d(0x89a), v88c

    Begin block 0x891
    prev=[0x83e], succ=[]
    =================================
    0x891: v891 = RETURNDATASIZE 
    0x892: v892(0x0) = CONST 
    0x895: RETURNDATACOPY v892(0x0), v892(0x0), v891
    0x896: v896 = RETURNDATASIZE 
    0x897: v897(0x0) = CONST 
    0x899: REVERT v897(0x0), v896

    Begin block 0x89a
    prev=[0x83e], succ=[0x89c]
    =================================
    0x335c: v335c(0x89c) = CONST 
    0x337c: JUMP v335c(0x89c)

    Begin block 0x89c
    prev=[0x81d, 0x89a], succ=[0x3c0]
    =================================
    0x89d: v89d(0x1) = CONST 
    0x8a8: JUMP v3b9(0x3c0)

    Begin block 0x3c0
    prev=[0x89c], succ=[]
    =================================
    0x3c1: v3c1(0x40) = CONST 
    0x3c3: v3c3 = MLOAD v3c1(0x40)
    0x3c6: v3c6 = ISZERO v89d(0x1)
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9 = ISZERO v3c8
    0x3cb: MSTORE v3c3, v3c9
    0x3cc: v3cc(0x20) = CONST 
    0x3ce: v3ce = ADD v3cc(0x20), v3c3
    0x3d2: v3d2(0x40) = CONST 
    0x3d4: v3d4 = MLOAD v3d2(0x40)
    0x3d7: v3d7 = SUB v3ce, v3d4
    0x3d9: RETURN v3d4, v3d7

}

function price(uint256)() public {
    Begin block 0x3da
    prev=[], succ=[0x3e2, 0x3e6]
    =================================
    0x3db: v3db = CALLVALUE 
    0x3dd: v3dd = ISZERO v3db
    0x3de: v3de(0x3e6) = CONST 
    0x3e1: JUMPI v3de(0x3e6), v3dd

    Begin block 0x3e2
    prev=[0x3da], succ=[]
    =================================
    0x3e2: v3e2(0x0) = CONST 
    0x3e5: REVERT v3e2(0x0), v3e2(0x0)

    Begin block 0x3e6
    prev=[0x3da], succ=[0x405]
    =================================
    0x3e8: v3e8(0x405) = CONST 
    0x3eb: v3eb(0x4) = CONST 
    0x3ee: v3ee = CALLDATASIZE 
    0x3ef: v3ef = SUB v3ee, v3eb(0x4)
    0x3f1: v3f1 = ADD v3eb(0x4), v3ef
    0x3f5: v3f5 = CALLDATALOAD v3eb(0x4)
    0x3f7: v3f7(0x20) = CONST 
    0x3f9: v3f9(0x24) = ADD v3f7(0x20), v3eb(0x4)
    0x401: v401(0x8a9) = CONST 
    0x404: v404_0 = CALLPRIVATE v401(0x8a9), v3f5, v3e8(0x405)

    Begin block 0x405
    prev=[0x3e6], succ=[]
    =================================
    0x406: v406(0x40) = CONST 
    0x408: v408 = MLOAD v406(0x40)
    0x40b: v40b = ISZERO v404_0
    0x40c: v40c = ISZERO v40b
    0x40d: v40d = ISZERO v40c
    0x40e: v40e = ISZERO v40d
    0x410: MSTORE v408, v40e
    0x411: v411(0x20) = CONST 
    0x413: v413 = ADD v411(0x20), v408
    0x417: v417(0x40) = CONST 
    0x419: v419 = MLOAD v417(0x40)
    0x41c: v41c = SUB v413, v419
    0x41e: RETURN v419, v41c

}

function contractbalance()() public {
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
    prev=[0x41f], succ=[0x95a]
    =================================
    0x42d: v42d(0x434) = CONST 
    0x430: v430(0x95a) = CONST 
    0x433: JUMP v430(0x95a)

    Begin block 0x95a
    prev=[0x42b], succ=[0xa11, 0xa15]
    =================================
    0x95b: v95b(0x0) = CONST 
    0x95e: v95e(0x0) = CONST 
    0x961: v961(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8) = CONST 
    0x97c: v97c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x991: v991(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8) = AND v97c(0xffffffffffffffffffffffffffffffffffffffff), v961(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x992: v992(0x70a08231) = CONST 
    0x997: v997 = ADDRESS 
    0x998: v998(0x40) = CONST 
    0x99a: v99a = MLOAD v998(0x40)
    0x99c: v99c(0xffffffff) = CONST 
    0x9a1: v9a1(0x70a08231) = AND v99c(0xffffffff), v992(0x70a08231)
    0x9a2: v9a2(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x9c0: v9c0(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v9a2(0x100000000000000000000000000000000000000000000000000000000), v9a1(0x70a08231)
    0x9c2: MSTORE v99a, v9c0(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x9c3: v9c3(0x4) = CONST 
    0x9c5: v9c5 = ADD v9c3(0x4), v99a
    0x9c8: v9c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9dd: v9dd = AND v9c8(0xffffffffffffffffffffffffffffffffffffffff), v997
    0x9de: v9de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f3: v9f3 = AND v9de(0xffffffffffffffffffffffffffffffffffffffff), v9dd
    0x9f5: MSTORE v9c5, v9f3
    0x9f6: v9f6(0x20) = CONST 
    0x9f8: v9f8 = ADD v9f6(0x20), v9c5
    0x9fc: v9fc(0x20) = CONST 
    0x9fe: v9fe(0x40) = CONST 
    0xa00: va00 = MLOAD v9fe(0x40)
    0xa03: va03 = SUB v9f8, va00
    0xa05: va05(0x0) = CONST 
    0xa09: va09 = EXTCODESIZE v991(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0xa0a: va0a = ISZERO va09
    0xa0c: va0c = ISZERO va0a
    0xa0d: va0d(0xa15) = CONST 
    0xa10: JUMPI va0d(0xa15), va0c

    Begin block 0xa11
    prev=[0x95a], succ=[]
    =================================
    0xa11: va11(0x0) = CONST 
    0xa14: REVERT va11(0x0), va11(0x0)

    Begin block 0xa15
    prev=[0x95a], succ=[0xa20, 0xa29]
    =================================
    0xa17: va17 = GAS 
    0xa18: va18 = CALL va17, v991(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8), va05(0x0), va00, va03, va00, v9fc(0x20)
    0xa19: va19 = ISZERO va18
    0xa1b: va1b = ISZERO va19
    0xa1c: va1c(0xa29) = CONST 
    0xa1f: JUMPI va1c(0xa29), va1b

    Begin block 0xa20
    prev=[0xa15], succ=[]
    =================================
    0xa20: va20 = RETURNDATASIZE 
    0xa21: va21(0x0) = CONST 
    0xa24: RETURNDATACOPY va21(0x0), va21(0x0), va20
    0xa25: va25 = RETURNDATASIZE 
    0xa26: va26(0x0) = CONST 
    0xa28: REVERT va26(0x0), va25

    Begin block 0xa29
    prev=[0xa15], succ=[0xa3b, 0xa3f]
    =================================
    0xa2e: va2e(0x40) = CONST 
    0xa30: va30 = MLOAD va2e(0x40)
    0xa31: va31 = RETURNDATASIZE 
    0xa32: va32(0x20) = CONST 
    0xa35: va35 = LT va31, va32(0x20)
    0xa36: va36 = ISZERO va35
    0xa37: va37(0xa3f) = CONST 
    0xa3a: JUMPI va37(0xa3f), va36

    Begin block 0xa3b
    prev=[0xa29], succ=[]
    =================================
    0xa3b: va3b(0x0) = CONST 
    0xa3e: REVERT va3b(0x0), va3b(0x0)

    Begin block 0xa3f
    prev=[0xa29], succ=[0x434]
    =================================
    0xa41: va41 = ADD va30, va31
    0xa45: va45 = MLOAD va30
    0xa47: va47(0x20) = CONST 
    0xa49: va49 = ADD va47(0x20), va30
    0xa5a: JUMP v42d(0x434)

    Begin block 0x434
    prev=[0xa3f], succ=[]
    =================================
    0x435: v435(0x40) = CONST 
    0x437: v437 = MLOAD v435(0x40)
    0x43b: MSTORE v437, va45
    0x43c: v43c(0x20) = CONST 
    0x43e: v43e = ADD v43c(0x20), v437
    0x442: v442(0x40) = CONST 
    0x444: v444 = MLOAD v442(0x40)
    0x447: v447 = SUB v43e, v444
    0x449: RETURN v444, v447

}

function price()() public {
    Begin block 0x44a
    prev=[], succ=[0x452, 0x456]
    =================================
    0x44b: v44b = CALLVALUE 
    0x44d: v44d = ISZERO v44b
    0x44e: v44e(0x456) = CONST 
    0x451: JUMPI v44e(0x456), v44d

    Begin block 0x452
    prev=[0x44a], succ=[]
    =================================
    0x452: v452(0x0) = CONST 
    0x455: REVERT v452(0x0), v452(0x0)

    Begin block 0x456
    prev=[0x44a], succ=[0xa5b]
    =================================
    0x458: v458(0x45f) = CONST 
    0x45b: v45b(0xa5b) = CONST 
    0x45e: JUMP v45b(0xa5b)

    Begin block 0xa5b
    prev=[0x456], succ=[0x45f]
    =================================
    0xa5c: va5c(0x2) = CONST 
    0xa5e: va5e = SLOAD va5c(0x2)
    0xa60: JUMP v458(0x45f)

    Begin block 0x45f
    prev=[0xa5b], succ=[]
    =================================
    0x460: v460(0x40) = CONST 
    0x462: v462 = MLOAD v460(0x40)
    0x466: MSTORE v462, va5e
    0x467: v467(0x20) = CONST 
    0x469: v469 = ADD v467(0x20), v462
    0x46d: v46d(0x40) = CONST 
    0x46f: v46f = MLOAD v46d(0x40)
    0x472: v472 = SUB v469, v46f
    0x474: RETURN v46f, v472

}

function used(address)() public {
    Begin block 0x475
    prev=[], succ=[0x47d, 0x481]
    =================================
    0x476: v476 = CALLVALUE 
    0x478: v478 = ISZERO v476
    0x479: v479(0x481) = CONST 
    0x47c: JUMPI v479(0x481), v478

    Begin block 0x47d
    prev=[0x475], succ=[]
    =================================
    0x47d: v47d(0x0) = CONST 
    0x480: REVERT v47d(0x0), v47d(0x0)

    Begin block 0x481
    prev=[0x475], succ=[0xa61]
    =================================
    0x483: v483(0x4b6) = CONST 
    0x486: v486(0x4) = CONST 
    0x489: v489 = CALLDATASIZE 
    0x48a: v48a = SUB v489, v486(0x4)
    0x48c: v48c = ADD v486(0x4), v48a
    0x490: v490 = CALLDATALOAD v486(0x4)
    0x491: v491(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a6: v4a6 = AND v491(0xffffffffffffffffffffffffffffffffffffffff), v490
    0x4a8: v4a8(0x20) = CONST 
    0x4aa: v4aa(0x24) = ADD v4a8(0x20), v486(0x4)
    0x4b2: v4b2(0xa61) = CONST 
    0x4b5: JUMP v4b2(0xa61)

    Begin block 0xa61
    prev=[0x481], succ=[0x4b6]
    =================================
    0xa62: va62(0x3) = CONST 
    0xa64: va64(0x20) = CONST 
    0xa66: MSTORE va64(0x20), va62(0x3)
    0xa68: va68(0x0) = CONST 
    0xa6a: MSTORE va68(0x0), v4a6
    0xa6b: va6b(0x40) = CONST 
    0xa6d: va6d(0x0) = CONST 
    0xa6f: va6f = SHA3 va6d(0x0), va6b(0x40)
    0xa70: va70(0x0) = CONST 
    0xa76: va76 = SLOAD va6f
    0xa78: JUMP v483(0x4b6)

    Begin block 0x4b6
    prev=[0xa61], succ=[]
    =================================
    0x4b7: v4b7(0x40) = CONST 
    0x4b9: v4b9 = MLOAD v4b7(0x40)
    0x4bd: MSTORE v4b9, va76
    0x4be: v4be(0x20) = CONST 
    0x4c0: v4c0 = ADD v4be(0x20), v4b9
    0x4c4: v4c4(0x40) = CONST 
    0x4c6: v4c6 = MLOAD v4c4(0x40)
    0x4c9: v4c9 = SUB v4c0, v4c6
    0x4cb: RETURN v4c6, v4c9

}

function 0x4cc(v4ccarg0, v4ccarg1, v4ccarg2) private {
    Begin block 0x4cc
    prev=[], succ=[0x518, 0x51c]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4cf: v4cf(0x67dc443aecece8353fe158e5f562873808f12c11) = CONST 
    0x4e4: v4e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f9: v4f9(0x67dc443aecece8353fe158e5f562873808f12c11) = AND v4e4(0xffffffffffffffffffffffffffffffffffffffff), v4cf(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x4fa: v4fa = CALLER 
    0x4fb: v4fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x510: v510 = AND v4fb(0xffffffffffffffffffffffffffffffffffffffff), v4fa
    0x511: v511 = EQ v510, v4f9(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x512: v512 = ISZERO v511
    0x513: v513 = ISZERO v512
    0x514: v514(0x51c) = CONST 
    0x517: JUMPI v514(0x51c), v513

    Begin block 0x518
    prev=[0x4cc], succ=[]
    =================================
    0x518: v518(0x0) = CONST 
    0x51b: REVERT v518(0x0), v518(0x0)

    Begin block 0x51c
    prev=[0x4cc], succ=[0x565, 0x588]
    =================================
    0x51d: v51d(0x67dc443aecece8353fe158e5f562873808f12c11) = CONST 
    0x532: v532(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x547: v547(0x67dc443aecece8353fe158e5f562873808f12c11) = AND v532(0xffffffffffffffffffffffffffffffffffffffff), v51d(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x548: v548 = CALLER 
    0x549: v549(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55e: v55e = AND v549(0xffffffffffffffffffffffffffffffffffffffff), v548
    0x55f: v55f = EQ v55e, v547(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x560: v560 = ISZERO v55f
    0x561: v561(0x588) = CONST 
    0x564: JUMPI v561(0x588), v560

    Begin block 0x565
    prev=[0x51c], succ=[0x56e, 0x7b18]
    =================================
    0x565: v565(0x0) = CONST 
    0x568: v568 = GT v4ccarg1, v565(0x0)
    0x569: v569 = ISZERO v568
    0x56a: v56a(0x7b18) = CONST 
    0x56d: JUMPI v56a(0x7b18), v569

    Begin block 0x56e
    prev=[0x565], succ=[0x7bb8]
    =================================
    0x56f: v56f(0x0) = CONST 
    0x573: SSTORE v56f(0x0), v4ccarg1
    0x155c: v155c(0x7bb8) = CONST 
    0x157c: JUMP v155c(0x7bb8)

    Begin block 0x7bb8
    prev=[0x56e], succ=[0x7c33]
    =================================
    0x7bba: v7bba(0x1) = CONST 
    0x7bbe: SSTORE v7bba(0x1), v4ccarg0
    0x7bc0: v7bc0(0x1) = CONST 
    0x7bc7: v7bc7(0x7c33) = CONST 
    0x7bca: JUMP v7bc7(0x7c33)

    Begin block 0x7c33
    prev=[0x7bb8], succ=[]
    =================================
    0x7c38: RETURNPRIVATE v4ccarg2, v7bc0(0x1)

    Begin block 0x7b18
    prev=[0x565], succ=[0x7c0e]
    =================================
    0x7b1a: v7b1a(0x1) = CONST 
    0x7b1e: SSTORE v7b1a(0x1), v4ccarg0
    0x7b20: v7b20(0x1) = CONST 
    0x7b27: v7b27(0x7c0e) = CONST 
    0x7b2a: JUMP v7b27(0x7c0e)

    Begin block 0x7c0e
    prev=[0x7b18], succ=[]
    =================================
    0x7c13: RETURNPRIVATE v4ccarg2, v7b20(0x1)

    Begin block 0x588
    prev=[0x51c], succ=[0x7b93]
    =================================
    0x1f5c: v1f5c(0x7b93) = CONST 
    0x1f7c: JUMP v1f5c(0x7b93)

    Begin block 0x7b93
    prev=[0x588], succ=[]
    =================================
    0x7b98: RETURNPRIVATE v4ccarg2, v4cd(0x0)

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[0x94, 0x98]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: v87(0x0) = CONST 
    0x8a: v8a(0x1) = CONST 
    0x8c: v8c = SLOAD v8a(0x1)
    0x8d: v8d = GT v8c, v87(0x0)
    0x8e: v8e = ISZERO v8d
    0x8f: v8f = ISZERO v8e
    0x90: v90(0x98) = CONST 
    0x93: JUMPI v90(0x98), v8f

    Begin block 0x94
    prev=[0x83], succ=[]
    =================================
    0x94: v94(0x0) = CONST 
    0x97: REVERT v94(0x0), v94(0x0)

    Begin block 0x98
    prev=[0x83], succ=[0xe4, 0xe8]
    =================================
    0x99: v99(0x1) = CONST 
    0x9b: v9b = SLOAD v99(0x1)
    0x9c: v9c(0x3) = CONST 
    0x9e: v9e(0x0) = CONST 
    0xa0: va0 = CALLER 
    0xa1: va1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6: vb6 = AND va1(0xffffffffffffffffffffffffffffffffffffffff), va0
    0xb7: vb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc: vcc = AND vb7(0xffffffffffffffffffffffffffffffffffffffff), vb6
    0xce: MSTORE v9e(0x0), vcc
    0xcf: vcf(0x20) = CONST 
    0xd1: vd1(0x20) = ADD vcf(0x20), v9e(0x0)
    0xd4: MSTORE vd1(0x20), v9c(0x3)
    0xd5: vd5(0x20) = CONST 
    0xd7: vd7(0x40) = ADD vd5(0x20), vd1(0x20)
    0xd8: vd8(0x0) = CONST 
    0xda: vda = SHA3 vd8(0x0), vd7(0x40)
    0xdb: vdb = SLOAD vda
    0xdc: vdc = EQ vdb, v9b
    0xdd: vdd = ISZERO vdc
    0xde: vde = ISZERO vdd
    0xdf: vdf = ISZERO vde
    0xe0: ve0(0xe8) = CONST 
    0xe3: JUMPI ve0(0xe8), vdf

    Begin block 0xe4
    prev=[0x98], succ=[]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe7: REVERT ve4(0x0), ve4(0x0)

    Begin block 0xe8
    prev=[0x98], succ=[0xf5, 0xf9]
    =================================
    0xe9: ve9(0x2) = CONST 
    0xeb: veb = SLOAD ve9(0x2)
    0xec: vec = CALLVALUE 
    0xed: ved = LT vec, veb
    0xee: vee = ISZERO ved
    0xef: vef = ISZERO vee
    0xf0: vf0 = ISZERO vef
    0xf1: vf1(0xf9) = CONST 
    0xf4: JUMPI vf1(0xf9), vf0

    Begin block 0xf5
    prev=[0xe8], succ=[]
    =================================
    0xf5: vf5(0x0) = CONST 
    0xf8: REVERT vf5(0x0), vf5(0x0)

    Begin block 0xf9
    prev=[0xe8], succ=[0x1aa, 0x1ae]
    =================================
    0xfa: vfa(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8) = CONST 
    0x115: v115(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a: v12a(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8) = AND v115(0xffffffffffffffffffffffffffffffffffffffff), vfa(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x12b: v12b(0x70a08231) = CONST 
    0x130: v130 = ADDRESS 
    0x131: v131(0x40) = CONST 
    0x133: v133 = MLOAD v131(0x40)
    0x135: v135(0xffffffff) = CONST 
    0x13a: v13a(0x70a08231) = AND v135(0xffffffff), v12b(0x70a08231)
    0x13b: v13b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x159: v159(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v13b(0x100000000000000000000000000000000000000000000000000000000), v13a(0x70a08231)
    0x15b: MSTORE v133, v159(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x15c: v15c(0x4) = CONST 
    0x15e: v15e = ADD v15c(0x4), v133
    0x161: v161(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176: v176 = AND v161(0xffffffffffffffffffffffffffffffffffffffff), v130
    0x177: v177(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c: v18c = AND v177(0xffffffffffffffffffffffffffffffffffffffff), v176
    0x18e: MSTORE v15e, v18c
    0x18f: v18f(0x20) = CONST 
    0x191: v191 = ADD v18f(0x20), v15e
    0x195: v195(0x20) = CONST 
    0x197: v197(0x40) = CONST 
    0x199: v199 = MLOAD v197(0x40)
    0x19c: v19c = SUB v191, v199
    0x19e: v19e(0x0) = CONST 
    0x1a2: v1a2 = EXTCODESIZE v12a(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x1a3: v1a3 = ISZERO v1a2
    0x1a5: v1a5 = ISZERO v1a3
    0x1a6: v1a6(0x1ae) = CONST 
    0x1a9: JUMPI v1a6(0x1ae), v1a5

    Begin block 0x1aa
    prev=[0xf9], succ=[]
    =================================
    0x1aa: v1aa(0x0) = CONST 
    0x1ad: REVERT v1aa(0x0), v1aa(0x0)

    Begin block 0x1ae
    prev=[0xf9], succ=[0x1b9, 0x1c2]
    =================================
    0x1b0: v1b0 = GAS 
    0x1b1: v1b1 = CALL v1b0, v12a(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8), v19e(0x0), v199, v19c, v199, v195(0x20)
    0x1b2: v1b2 = ISZERO v1b1
    0x1b4: v1b4 = ISZERO v1b2
    0x1b5: v1b5(0x1c2) = CONST 
    0x1b8: JUMPI v1b5(0x1c2), v1b4

    Begin block 0x1b9
    prev=[0x1ae], succ=[]
    =================================
    0x1b9: v1b9 = RETURNDATASIZE 
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: RETURNDATACOPY v1ba(0x0), v1ba(0x0), v1b9
    0x1be: v1be = RETURNDATASIZE 
    0x1bf: v1bf(0x0) = CONST 
    0x1c1: REVERT v1bf(0x0), v1be

    Begin block 0x1c2
    prev=[0x1ae], succ=[0x1d4, 0x1d8]
    =================================
    0x1c7: v1c7(0x40) = CONST 
    0x1c9: v1c9 = MLOAD v1c7(0x40)
    0x1ca: v1ca = RETURNDATASIZE 
    0x1cb: v1cb(0x20) = CONST 
    0x1ce: v1ce = LT v1ca, v1cb(0x20)
    0x1cf: v1cf = ISZERO v1ce
    0x1d0: v1d0(0x1d8) = CONST 
    0x1d3: JUMPI v1d0(0x1d8), v1cf

    Begin block 0x1d4
    prev=[0x1c2], succ=[]
    =================================
    0x1d4: v1d4(0x0) = CONST 
    0x1d7: REVERT v1d4(0x0), v1d4(0x0)

    Begin block 0x1d8
    prev=[0x1c2], succ=[0x1f7, 0x1fb]
    =================================
    0x1da: v1da = ADD v1c9, v1ca
    0x1de: v1de = MLOAD v1c9
    0x1e0: v1e0(0x20) = CONST 
    0x1e2: v1e2 = ADD v1e0(0x20), v1c9
    0x1ec: v1ec(0x0) = CONST 
    0x1ef: v1ef = EQ v1de, v1ec(0x0)
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1 = ISZERO v1f0
    0x1f2: v1f2 = ISZERO v1f1
    0x1f3: v1f3(0x1fb) = CONST 
    0x1f6: JUMPI v1f3(0x1fb), v1f2

    Begin block 0x1f7
    prev=[0x1d8], succ=[]
    =================================
    0x1f7: v1f7(0x0) = CONST 
    0x1fa: REVERT v1f7(0x0), v1f7(0x0)

    Begin block 0x1fb
    prev=[0x1d8], succ=[0x29c, 0x2a0]
    =================================
    0x1fd: v1fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x212: v212 = AND v1fd(0xffffffffffffffffffffffffffffffffffffffff), vfa(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
    0x213: v213(0xa9059cbb) = CONST 
    0x218: v218 = CALLER 
    0x219: v219(0x0) = CONST 
    0x21b: v21b = SLOAD v219(0x0)
    0x21c: v21c(0x40) = CONST 
    0x21e: v21e = MLOAD v21c(0x40)
    0x220: v220(0xffffffff) = CONST 
    0x225: v225(0xa9059cbb) = AND v220(0xffffffff), v213(0xa9059cbb)
    0x226: v226(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x244: v244(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v226(0x100000000000000000000000000000000000000000000000000000000), v225(0xa9059cbb)
    0x246: MSTORE v21e, v244(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x247: v247(0x4) = CONST 
    0x249: v249 = ADD v247(0x4), v21e
    0x24c: v24c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x261: v261 = AND v24c(0xffffffffffffffffffffffffffffffffffffffff), v218
    0x262: v262(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x277: v277 = AND v262(0xffffffffffffffffffffffffffffffffffffffff), v261
    0x279: MSTORE v249, v277
    0x27a: v27a(0x20) = CONST 
    0x27c: v27c = ADD v27a(0x20), v249
    0x27f: MSTORE v27c, v21b
    0x280: v280(0x20) = CONST 
    0x282: v282 = ADD v280(0x20), v27c
    0x287: v287(0x20) = CONST 
    0x289: v289(0x40) = CONST 
    0x28b: v28b = MLOAD v289(0x40)
    0x28e: v28e = SUB v282, v28b
    0x290: v290(0x0) = CONST 
    0x294: v294 = EXTCODESIZE v212
    0x295: v295 = ISZERO v294
    0x297: v297 = ISZERO v295
    0x298: v298(0x2a0) = CONST 
    0x29b: JUMPI v298(0x2a0), v297

    Begin block 0x29c
    prev=[0x1fb], succ=[]
    =================================
    0x29c: v29c(0x0) = CONST 
    0x29f: REVERT v29c(0x0), v29c(0x0)

    Begin block 0x2a0
    prev=[0x1fb], succ=[0x2ab, 0x2b4]
    =================================
    0x2a2: v2a2 = GAS 
    0x2a3: v2a3 = CALL v2a2, v212, v290(0x0), v28b, v28e, v28b, v287(0x20)
    0x2a4: v2a4 = ISZERO v2a3
    0x2a6: v2a6 = ISZERO v2a4
    0x2a7: v2a7(0x2b4) = CONST 
    0x2aa: JUMPI v2a7(0x2b4), v2a6

    Begin block 0x2ab
    prev=[0x2a0], succ=[]
    =================================
    0x2ab: v2ab = RETURNDATASIZE 
    0x2ac: v2ac(0x0) = CONST 
    0x2af: RETURNDATACOPY v2ac(0x0), v2ac(0x0), v2ab
    0x2b0: v2b0 = RETURNDATASIZE 
    0x2b1: v2b1(0x0) = CONST 
    0x2b3: REVERT v2b1(0x0), v2b0

    Begin block 0x2b4
    prev=[0x2a0], succ=[0x2c6, 0x2ca]
    =================================
    0x2b9: v2b9(0x40) = CONST 
    0x2bb: v2bb = MLOAD v2b9(0x40)
    0x2bc: v2bc = RETURNDATASIZE 
    0x2bd: v2bd(0x20) = CONST 
    0x2c0: v2c0 = LT v2bc, v2bd(0x20)
    0x2c1: v2c1 = ISZERO v2c0
    0x2c2: v2c2(0x2ca) = CONST 
    0x2c5: JUMPI v2c2(0x2ca), v2c1

    Begin block 0x2c6
    prev=[0x2b4], succ=[]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c9: REVERT v2c6(0x0), v2c6(0x0)

    Begin block 0x2ca
    prev=[0x2b4], succ=[0x2e2, 0x2e6]
    =================================
    0x2cc: v2cc = ADD v2bb, v2bc
    0x2d0: v2d0 = MLOAD v2bb
    0x2d2: v2d2(0x20) = CONST 
    0x2d4: v2d4 = ADD v2d2(0x20), v2bb
    0x2dc: v2dc = ISZERO v2d0
    0x2dd: v2dd = ISZERO v2dc
    0x2de: v2de(0x2e6) = CONST 
    0x2e1: JUMPI v2de(0x2e6), v2dd

    Begin block 0x2e2
    prev=[0x2ca], succ=[]
    =================================
    0x2e2: v2e2(0x0) = CONST 
    0x2e5: REVERT v2e2(0x0), v2e2(0x0)

    Begin block 0x2e6
    prev=[0x2ca], succ=[]
    =================================
    0x2e7: v2e7(0x1) = CONST 
    0x2e9: v2e9 = SLOAD v2e7(0x1)
    0x2ea: v2ea(0x3) = CONST 
    0x2ec: v2ec(0x0) = CONST 
    0x2ee: v2ee = CALLER 
    0x2ef: v2ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x304: v304 = AND v2ef(0xffffffffffffffffffffffffffffffffffffffff), v2ee
    0x305: v305(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31a: v31a = AND v305(0xffffffffffffffffffffffffffffffffffffffff), v304
    0x31c: MSTORE v2ec(0x0), v31a
    0x31d: v31d(0x20) = CONST 
    0x31f: v31f(0x20) = ADD v31d(0x20), v2ec(0x0)
    0x322: MSTORE v31f(0x20), v2ea(0x3)
    0x323: v323(0x20) = CONST 
    0x325: v325(0x40) = ADD v323(0x20), v31f(0x20)
    0x326: v326(0x0) = CONST 
    0x328: v328 = SHA3 v326(0x0), v325(0x40)
    0x32b: SSTORE v328, v2e9
    0x330: STOP 

}

function 0x8a9(v8a9arg0, v8a9arg1) private {
    Begin block 0x8a9
    prev=[], succ=[0x8f5, 0x8f9]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ac: v8ac(0x67dc443aecece8353fe158e5f562873808f12c11) = CONST 
    0x8c1: v8c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d6: v8d6(0x67dc443aecece8353fe158e5f562873808f12c11) = AND v8c1(0xffffffffffffffffffffffffffffffffffffffff), v8ac(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x8d7: v8d7 = CALLER 
    0x8d8: v8d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ed: v8ed = AND v8d8(0xffffffffffffffffffffffffffffffffffffffff), v8d7
    0x8ee: v8ee = EQ v8ed, v8d6(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x8ef: v8ef = ISZERO v8ee
    0x8f0: v8f0 = ISZERO v8ef
    0x8f1: v8f1(0x8f9) = CONST 
    0x8f4: JUMPI v8f1(0x8f9), v8f0

    Begin block 0x8f5
    prev=[0x8a9], succ=[]
    =================================
    0x8f5: v8f5(0x0) = CONST 
    0x8f8: REVERT v8f5(0x0), v8f5(0x0)

    Begin block 0x8f9
    prev=[0x8a9], succ=[0x942, 0x954]
    =================================
    0x8fa: v8fa(0x67dc443aecece8353fe158e5f562873808f12c11) = CONST 
    0x90f: v90f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x924: v924(0x67dc443aecece8353fe158e5f562873808f12c11) = AND v90f(0xffffffffffffffffffffffffffffffffffffffff), v8fa(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x925: v925 = CALLER 
    0x926: v926(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93b: v93b = AND v926(0xffffffffffffffffffffffffffffffffffffffff), v925
    0x93c: v93c = EQ v93b, v924(0x67dc443aecece8353fe158e5f562873808f12c11)
    0x93d: v93d = ISZERO v93c
    0x93e: v93e(0x954) = CONST 
    0x941: JUMPI v93e(0x954), v93d

    Begin block 0x942
    prev=[0x8f9], succ=[0x7b6f]
    =================================
    0x943: v943(0x2) = CONST 
    0x947: SSTORE v943(0x2), v8a9arg0
    0x949: v949(0x1) = CONST 
    0x950: v950(0x7b6f) = CONST 
    0x953: JUMP v950(0x7b6f)

    Begin block 0x7b6f
    prev=[0x942], succ=[]
    =================================
    0x7b73: RETURNPRIVATE v8a9arg1, v949(0x1)

    Begin block 0x954
    prev=[0x8f9], succ=[0x7bea]
    =================================
    0x3d5c: v3d5c(0x7bea) = CONST 
    0x3d7c: JUMP v3d5c(0x7bea)

    Begin block 0x7bea
    prev=[0x954], succ=[]
    =================================
    0x7bee: RETURNPRIVATE v8a9arg1, v8aa(0x0)

}

