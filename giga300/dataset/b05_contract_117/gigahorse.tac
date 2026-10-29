// ---- Gigahorse recovered facts ----
// Contract: b05_contract_117
// Public functions (14):
//   amountRaised()  [0x7b3e5e7b]
//   balanceOf(address)  [0x70a08231]
//   beneficiary()  [0x38af3eed]
//   checkGoalReached()  [0x1cb3b20]
//   deadline()  [0x29dcb0cf]
//   fallback()  [0x00000000]
//   fundingGoal()  [0x7a3a0e84]
//   priceT1()  [0xa9ea1896]
//   priceT2()  [0x45f988a4]
//   priceT3()  [0xfbd7c5f1]
//   priceT4()  [0xaba61514]
//   safeWithdrawal()  [0xfd6b7ef8]
//   startDate()  [0xb97bc86]
//   tokenReward()  [0x6e66f6e9]
// Storage (13 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xb_0_0]
//   slot 0xb, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0xb_1_1]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x559d4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4cdd4: v4cdd4(0x559d4) = CONST 
    0x4cdf4: JUMPI v4cdd4(0x559d4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x563d4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1cb3b20) = CONST 
    0x3c: v3c = EQ v37(0x1cb3b20), v35
    0x4d7d4: v4d7d4(0x563d4) = CONST 
    0x4d7f4: JUMPI v4d7d4(0x563d4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x56dd4]
    =================================
    0x42: v42(0xb97bc86) = CONST 
    0x47: v47 = EQ v42(0xb97bc86), v35
    0x4e1d4: v4e1d4(0x56dd4) = CONST 
    0x4e1f4: JUMPI v4e1d4(0x56dd4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x577d4]
    =================================
    0x4d: v4d(0x29dcb0cf) = CONST 
    0x52: v52 = EQ v4d(0x29dcb0cf), v35
    0x4ebd4: v4ebd4(0x577d4) = CONST 
    0x4ebf4: JUMPI v4ebd4(0x577d4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x581d4]
    =================================
    0x58: v58(0x38af3eed) = CONST 
    0x5d: v5d = EQ v58(0x38af3eed), v35
    0x4f5d4: v4f5d4(0x581d4) = CONST 
    0x4f5f4: JUMPI v4f5d4(0x581d4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x58bd4]
    =================================
    0x63: v63(0x45f988a4) = CONST 
    0x68: v68 = EQ v63(0x45f988a4), v35
    0x4ffd4: v4ffd4(0x58bd4) = CONST 
    0x4fff4: JUMPI v4ffd4(0x58bd4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x595d4]
    =================================
    0x6e: v6e(0x6e66f6e9) = CONST 
    0x73: v73 = EQ v6e(0x6e66f6e9), v35
    0x509d4: v509d4(0x595d4) = CONST 
    0x509f4: JUMPI v509d4(0x595d4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x59fd4]
    =================================
    0x79: v79(0x70a08231) = CONST 
    0x7e: v7e = EQ v79(0x70a08231), v35
    0x513d4: v513d4(0x59fd4) = CONST 
    0x513f4: JUMPI v513d4(0x59fd4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x5a9d4]
    =================================
    0x84: v84(0x7a3a0e84) = CONST 
    0x89: v89 = EQ v84(0x7a3a0e84), v35
    0x51dd4: v51dd4(0x5a9d4) = CONST 
    0x51df4: JUMPI v51dd4(0x5a9d4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x5b3d4]
    =================================
    0x8f: v8f(0x7b3e5e7b) = CONST 
    0x94: v94 = EQ v8f(0x7b3e5e7b), v35
    0x527d4: v527d4(0x5b3d4) = CONST 
    0x527f4: JUMPI v527d4(0x5b3d4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x5bdd4]
    =================================
    0x9a: v9a(0xa9ea1896) = CONST 
    0x9f: v9f = EQ v9a(0xa9ea1896), v35
    0x531d4: v531d4(0x5bdd4) = CONST 
    0x531f4: JUMPI v531d4(0x5bdd4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x5c7d4]
    =================================
    0xa5: va5(0xaba61514) = CONST 
    0xaa: vaa = EQ va5(0xaba61514), v35
    0x53bd4: v53bd4(0x5c7d4) = CONST 
    0x53bf4: JUMPI v53bd4(0x5c7d4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x5d1d4]
    =================================
    0xb0: vb0(0xfbd7c5f1) = CONST 
    0xb5: vb5 = EQ vb0(0xfbd7c5f1), v35
    0x545d4: v545d4(0x5d1d4) = CONST 
    0x545f4: JUMPI v545d4(0x5d1d4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0x559d4, 0x5dbd4]
    =================================
    0xbb: vbb(0xfd6b7ef8) = CONST 
    0xc0: vc0 = EQ vbb(0xfd6b7ef8), v35
    0x54fd4: v54fd4(0x5dbd4) = CONST 
    0x54ff4: JUMPI v54fd4(0x5dbd4), vc0

    Begin block 0x559d4
    prev=[0x0, 0xba], succ=[]
    =================================
    0x559f4: v559f4(0xc5) = CONST 
    0x55a14: CALLPRIVATE v559f4(0xc5)

    Begin block 0x5dbd4
    prev=[0xba], succ=[]
    =================================
    0x5dbf4: v5dbf4(0x577) = CONST 
    0x5dc14: CALLPRIVATE v5dbf4(0x577)

    Begin block 0x5d1d4
    prev=[0xaf], succ=[]
    =================================
    0x5d1f4: v5d1f4(0x54c) = CONST 
    0x5d214: CALLPRIVATE v5d1f4(0x54c)

    Begin block 0x5c7d4
    prev=[0xa4], succ=[]
    =================================
    0x5c7f4: v5c7f4(0x521) = CONST 
    0x5c814: CALLPRIVATE v5c7f4(0x521)

    Begin block 0x5bdd4
    prev=[0x99], succ=[]
    =================================
    0x5bdf4: v5bdf4(0x4f6) = CONST 
    0x5be14: CALLPRIVATE v5bdf4(0x4f6)

    Begin block 0x5b3d4
    prev=[0x8e], succ=[]
    =================================
    0x5b3f4: v5b3f4(0x4cb) = CONST 
    0x5b414: CALLPRIVATE v5b3f4(0x4cb)

    Begin block 0x5a9d4
    prev=[0x83], succ=[]
    =================================
    0x5a9f4: v5a9f4(0x4a0) = CONST 
    0x5aa14: CALLPRIVATE v5a9f4(0x4a0)

    Begin block 0x59fd4
    prev=[0x78], succ=[]
    =================================
    0x59ff4: v59ff4(0x449) = CONST 
    0x5a014: CALLPRIVATE v59ff4(0x449)

    Begin block 0x595d4
    prev=[0x6d], succ=[]
    =================================
    0x595f4: v595f4(0x3f2) = CONST 
    0x59614: CALLPRIVATE v595f4(0x3f2)

    Begin block 0x58bd4
    prev=[0x62], succ=[]
    =================================
    0x58bf4: v58bf4(0x3c7) = CONST 
    0x58c14: CALLPRIVATE v58bf4(0x3c7)

    Begin block 0x581d4
    prev=[0x57], succ=[]
    =================================
    0x581f4: v581f4(0x370) = CONST 
    0x58214: CALLPRIVATE v581f4(0x370)

    Begin block 0x577d4
    prev=[0x4c], succ=[]
    =================================
    0x577f4: v577f4(0x345) = CONST 
    0x57814: CALLPRIVATE v577f4(0x345)

    Begin block 0x56dd4
    prev=[0x41], succ=[]
    =================================
    0x56df4: v56df4(0x31a) = CONST 
    0x56e14: CALLPRIVATE v56df4(0x31a)

    Begin block 0x563d4
    prev=[0xd], succ=[]
    =================================
    0x563f4: v563f4(0x303) = CONST 
    0x56414: CALLPRIVATE v563f4(0x303)

}

function checkGoalReached()() public {
    Begin block 0x303
    prev=[], succ=[0x30b, 0x30f]
    =================================
    0x304: v304 = CALLVALUE 
    0x306: v306 = ISZERO v304
    0x307: v307(0x30f) = CONST 
    0x30a: JUMPI v307(0x30f), v306

    Begin block 0x30b
    prev=[0x303], succ=[]
    =================================
    0x30b: v30b(0x0) = CONST 
    0x30e: REVERT v30b(0x0), v30b(0x0)

    Begin block 0x30f
    prev=[0x303], succ=[0x318]
    =================================
    0x311: v311(0x318) = CONST 
    0x314: v314(0x58e) = CONST 
    0x317: CALLPRIVATE v314(0x58e), v311(0x318)

    Begin block 0x318
    prev=[0x30f], succ=[]
    =================================
    0x319: STOP 

}

function startDate()() public {
    Begin block 0x31a
    prev=[], succ=[0x322, 0x326]
    =================================
    0x31b: v31b = CALLVALUE 
    0x31d: v31d = ISZERO v31b
    0x31e: v31e(0x326) = CONST 
    0x321: JUMPI v31e(0x326), v31d

    Begin block 0x322
    prev=[0x31a], succ=[]
    =================================
    0x322: v322(0x0) = CONST 
    0x325: REVERT v322(0x0), v322(0x0)

    Begin block 0x326
    prev=[0x31a], succ=[0x66e]
    =================================
    0x328: v328(0x32f) = CONST 
    0x32b: v32b(0x66e) = CONST 
    0x32e: JUMP v32b(0x66e)

    Begin block 0x66e
    prev=[0x326], succ=[0x32f]
    =================================
    0x66f: v66f(0x8) = CONST 
    0x671: v671 = SLOAD v66f(0x8)
    0x673: JUMP v328(0x32f)

    Begin block 0x32f
    prev=[0x66e], succ=[]
    =================================
    0x330: v330(0x40) = CONST 
    0x332: v332 = MLOAD v330(0x40)
    0x336: MSTORE v332, v671
    0x337: v337(0x20) = CONST 
    0x339: v339 = ADD v337(0x20), v332
    0x33d: v33d(0x40) = CONST 
    0x33f: v33f = MLOAD v33d(0x40)
    0x342: v342 = SUB v339, v33f
    0x344: RETURN v33f, v342

}

function deadline()() public {
    Begin block 0x345
    prev=[], succ=[0x34d, 0x351]
    =================================
    0x346: v346 = CALLVALUE 
    0x348: v348 = ISZERO v346
    0x349: v349(0x351) = CONST 
    0x34c: JUMPI v349(0x351), v348

    Begin block 0x34d
    prev=[0x345], succ=[]
    =================================
    0x34d: v34d(0x0) = CONST 
    0x350: REVERT v34d(0x0), v34d(0x0)

    Begin block 0x351
    prev=[0x345], succ=[0x674]
    =================================
    0x353: v353(0x35a) = CONST 
    0x356: v356(0x674) = CONST 
    0x359: JUMP v356(0x674)

    Begin block 0x674
    prev=[0x351], succ=[0x35a]
    =================================
    0x675: v675(0x3) = CONST 
    0x677: v677 = SLOAD v675(0x3)
    0x679: JUMP v353(0x35a)

    Begin block 0x35a
    prev=[0x674], succ=[]
    =================================
    0x35b: v35b(0x40) = CONST 
    0x35d: v35d = MLOAD v35b(0x40)
    0x361: MSTORE v35d, v677
    0x362: v362(0x20) = CONST 
    0x364: v364 = ADD v362(0x20), v35d
    0x368: v368(0x40) = CONST 
    0x36a: v36a = MLOAD v368(0x40)
    0x36d: v36d = SUB v364, v36a
    0x36f: RETURN v36a, v36d

}

function beneficiary()() public {
    Begin block 0x370
    prev=[], succ=[0x378, 0x37c]
    =================================
    0x371: v371 = CALLVALUE 
    0x373: v373 = ISZERO v371
    0x374: v374(0x37c) = CONST 
    0x377: JUMPI v374(0x37c), v373

    Begin block 0x378
    prev=[0x370], succ=[]
    =================================
    0x378: v378(0x0) = CONST 
    0x37b: REVERT v378(0x0), v378(0x0)

    Begin block 0x37c
    prev=[0x370], succ=[0x67a]
    =================================
    0x37e: v37e(0x385) = CONST 
    0x381: v381(0x67a) = CONST 
    0x384: JUMP v381(0x67a)

    Begin block 0x67a
    prev=[0x37c], succ=[0x385]
    =================================
    0x67b: v67b(0x0) = CONST 
    0x67f: v67f = SLOAD v67b(0x0)
    0x681: v681(0x100) = CONST 
    0x684: v684(0x1) = EXP v681(0x100), v67b(0x0)
    0x686: v686 = DIV v67f, v684(0x1)
    0x687: v687(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69c: v69c = AND v687(0xffffffffffffffffffffffffffffffffffffffff), v686
    0x69e: JUMP v37e(0x385)

    Begin block 0x385
    prev=[0x67a], succ=[]
    =================================
    0x386: v386(0x40) = CONST 
    0x388: v388 = MLOAD v386(0x40)
    0x38b: v38b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a0: v3a0 = AND v38b(0xffffffffffffffffffffffffffffffffffffffff), v69c
    0x3a1: v3a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b6: v3b6 = AND v3a1(0xffffffffffffffffffffffffffffffffffffffff), v3a0
    0x3b8: MSTORE v388, v3b6
    0x3b9: v3b9(0x20) = CONST 
    0x3bb: v3bb = ADD v3b9(0x20), v388
    0x3bf: v3bf(0x40) = CONST 
    0x3c1: v3c1 = MLOAD v3bf(0x40)
    0x3c4: v3c4 = SUB v3bb, v3c1
    0x3c6: RETURN v3c1, v3c4

}

function priceT2()() public {
    Begin block 0x3c7
    prev=[], succ=[0x3cf, 0x3d3]
    =================================
    0x3c8: v3c8 = CALLVALUE 
    0x3ca: v3ca = ISZERO v3c8
    0x3cb: v3cb(0x3d3) = CONST 
    0x3ce: JUMPI v3cb(0x3d3), v3ca

    Begin block 0x3cf
    prev=[0x3c7], succ=[]
    =================================
    0x3cf: v3cf(0x0) = CONST 
    0x3d2: REVERT v3cf(0x0), v3cf(0x0)

    Begin block 0x3d3
    prev=[0x3c7], succ=[0x69f]
    =================================
    0x3d5: v3d5(0x3dc) = CONST 
    0x3d8: v3d8(0x69f) = CONST 
    0x3db: JUMP v3d8(0x69f)

    Begin block 0x69f
    prev=[0x3d3], succ=[0x3dc]
    =================================
    0x6a0: v6a0(0x5) = CONST 
    0x6a2: v6a2 = SLOAD v6a0(0x5)
    0x6a4: JUMP v3d5(0x3dc)

    Begin block 0x3dc
    prev=[0x69f], succ=[]
    =================================
    0x3dd: v3dd(0x40) = CONST 
    0x3df: v3df = MLOAD v3dd(0x40)
    0x3e3: MSTORE v3df, v6a2
    0x3e4: v3e4(0x20) = CONST 
    0x3e6: v3e6 = ADD v3e4(0x20), v3df
    0x3ea: v3ea(0x40) = CONST 
    0x3ec: v3ec = MLOAD v3ea(0x40)
    0x3ef: v3ef = SUB v3e6, v3ec
    0x3f1: RETURN v3ec, v3ef

}

function tokenReward()() public {
    Begin block 0x3f2
    prev=[], succ=[0x3fa, 0x3fe]
    =================================
    0x3f3: v3f3 = CALLVALUE 
    0x3f5: v3f5 = ISZERO v3f3
    0x3f6: v3f6(0x3fe) = CONST 
    0x3f9: JUMPI v3f6(0x3fe), v3f5

    Begin block 0x3fa
    prev=[0x3f2], succ=[]
    =================================
    0x3fa: v3fa(0x0) = CONST 
    0x3fd: REVERT v3fa(0x0), v3fa(0x0)

    Begin block 0x3fe
    prev=[0x3f2], succ=[0x6a5]
    =================================
    0x400: v400(0x407) = CONST 
    0x403: v403(0x6a5) = CONST 
    0x406: JUMP v403(0x6a5)

    Begin block 0x6a5
    prev=[0x3fe], succ=[0x407]
    =================================
    0x6a6: v6a6(0x9) = CONST 
    0x6a8: v6a8(0x0) = CONST 
    0x6ab: v6ab = SLOAD v6a6(0x9)
    0x6ad: v6ad(0x100) = CONST 
    0x6b0: v6b0(0x1) = EXP v6ad(0x100), v6a8(0x0)
    0x6b2: v6b2 = DIV v6ab, v6b0(0x1)
    0x6b3: v6b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c8: v6c8 = AND v6b3(0xffffffffffffffffffffffffffffffffffffffff), v6b2
    0x6ca: JUMP v400(0x407)

    Begin block 0x407
    prev=[0x6a5], succ=[]
    =================================
    0x408: v408(0x40) = CONST 
    0x40a: v40a = MLOAD v408(0x40)
    0x40d: v40d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x422: v422 = AND v40d(0xffffffffffffffffffffffffffffffffffffffff), v6c8
    0x423: v423(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x438: v438 = AND v423(0xffffffffffffffffffffffffffffffffffffffff), v422
    0x43a: MSTORE v40a, v438
    0x43b: v43b(0x20) = CONST 
    0x43d: v43d = ADD v43b(0x20), v40a
    0x441: v441(0x40) = CONST 
    0x443: v443 = MLOAD v441(0x40)
    0x446: v446 = SUB v43d, v443
    0x448: RETURN v443, v446

}

function balanceOf(address)() public {
    Begin block 0x449
    prev=[], succ=[0x451, 0x455]
    =================================
    0x44a: v44a = CALLVALUE 
    0x44c: v44c = ISZERO v44a
    0x44d: v44d(0x455) = CONST 
    0x450: JUMPI v44d(0x455), v44c

    Begin block 0x451
    prev=[0x449], succ=[]
    =================================
    0x451: v451(0x0) = CONST 
    0x454: REVERT v451(0x0), v451(0x0)

    Begin block 0x455
    prev=[0x449], succ=[0x6cb]
    =================================
    0x457: v457(0x48a) = CONST 
    0x45a: v45a(0x4) = CONST 
    0x45d: v45d = CALLDATASIZE 
    0x45e: v45e = SUB v45d, v45a(0x4)
    0x460: v460 = ADD v45a(0x4), v45e
    0x464: v464 = CALLDATALOAD v45a(0x4)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x47a: v47a = AND v465(0xffffffffffffffffffffffffffffffffffffffff), v464
    0x47c: v47c(0x20) = CONST 
    0x47e: v47e(0x24) = ADD v47c(0x20), v45a(0x4)
    0x486: v486(0x6cb) = CONST 
    0x489: JUMP v486(0x6cb)

    Begin block 0x6cb
    prev=[0x455], succ=[0x48a]
    =================================
    0x6cc: v6cc(0xa) = CONST 
    0x6ce: v6ce(0x20) = CONST 
    0x6d0: MSTORE v6ce(0x20), v6cc(0xa)
    0x6d2: v6d2(0x0) = CONST 
    0x6d4: MSTORE v6d2(0x0), v47a
    0x6d5: v6d5(0x40) = CONST 
    0x6d7: v6d7(0x0) = CONST 
    0x6d9: v6d9 = SHA3 v6d7(0x0), v6d5(0x40)
    0x6da: v6da(0x0) = CONST 
    0x6e0: v6e0 = SLOAD v6d9
    0x6e2: JUMP v457(0x48a)

    Begin block 0x48a
    prev=[0x6cb], succ=[]
    =================================
    0x48b: v48b(0x40) = CONST 
    0x48d: v48d = MLOAD v48b(0x40)
    0x491: MSTORE v48d, v6e0
    0x492: v492(0x20) = CONST 
    0x494: v494 = ADD v492(0x20), v48d
    0x498: v498(0x40) = CONST 
    0x49a: v49a = MLOAD v498(0x40)
    0x49d: v49d = SUB v494, v49a
    0x49f: RETURN v49a, v49d

}

function fundingGoal()() public {
    Begin block 0x4a0
    prev=[], succ=[0x4a8, 0x4ac]
    =================================
    0x4a1: v4a1 = CALLVALUE 
    0x4a3: v4a3 = ISZERO v4a1
    0x4a4: v4a4(0x4ac) = CONST 
    0x4a7: JUMPI v4a4(0x4ac), v4a3

    Begin block 0x4a8
    prev=[0x4a0], succ=[]
    =================================
    0x4a8: v4a8(0x0) = CONST 
    0x4ab: REVERT v4a8(0x0), v4a8(0x0)

    Begin block 0x4ac
    prev=[0x4a0], succ=[0x6e3]
    =================================
    0x4ae: v4ae(0x4b5) = CONST 
    0x4b1: v4b1(0x6e3) = CONST 
    0x4b4: JUMP v4b1(0x6e3)

    Begin block 0x6e3
    prev=[0x4ac], succ=[0x4b5]
    =================================
    0x6e4: v6e4(0x1) = CONST 
    0x6e6: v6e6 = SLOAD v6e4(0x1)
    0x6e8: JUMP v4ae(0x4b5)

    Begin block 0x4b5
    prev=[0x6e3], succ=[]
    =================================
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: v4b8 = MLOAD v4b6(0x40)
    0x4bc: MSTORE v4b8, v6e6
    0x4bd: v4bd(0x20) = CONST 
    0x4bf: v4bf = ADD v4bd(0x20), v4b8
    0x4c3: v4c3(0x40) = CONST 
    0x4c5: v4c5 = MLOAD v4c3(0x40)
    0x4c8: v4c8 = SUB v4bf, v4c5
    0x4ca: RETURN v4c5, v4c8

}

function amountRaised()() public {
    Begin block 0x4cb
    prev=[], succ=[0x4d3, 0x4d7]
    =================================
    0x4cc: v4cc = CALLVALUE 
    0x4ce: v4ce = ISZERO v4cc
    0x4cf: v4cf(0x4d7) = CONST 
    0x4d2: JUMPI v4cf(0x4d7), v4ce

    Begin block 0x4d3
    prev=[0x4cb], succ=[]
    =================================
    0x4d3: v4d3(0x0) = CONST 
    0x4d6: REVERT v4d3(0x0), v4d3(0x0)

    Begin block 0x4d7
    prev=[0x4cb], succ=[0x6e9]
    =================================
    0x4d9: v4d9(0x4e0) = CONST 
    0x4dc: v4dc(0x6e9) = CONST 
    0x4df: JUMP v4dc(0x6e9)

    Begin block 0x6e9
    prev=[0x4d7], succ=[0x4e0]
    =================================
    0x6ea: v6ea(0x2) = CONST 
    0x6ec: v6ec = SLOAD v6ea(0x2)
    0x6ee: JUMP v4d9(0x4e0)

    Begin block 0x4e0
    prev=[0x6e9], succ=[]
    =================================
    0x4e1: v4e1(0x40) = CONST 
    0x4e3: v4e3 = MLOAD v4e1(0x40)
    0x4e7: MSTORE v4e3, v6ec
    0x4e8: v4e8(0x20) = CONST 
    0x4ea: v4ea = ADD v4e8(0x20), v4e3
    0x4ee: v4ee(0x40) = CONST 
    0x4f0: v4f0 = MLOAD v4ee(0x40)
    0x4f3: v4f3 = SUB v4ea, v4f0
    0x4f5: RETURN v4f0, v4f3

}

function priceT1()() public {
    Begin block 0x4f6
    prev=[], succ=[0x4fe, 0x502]
    =================================
    0x4f7: v4f7 = CALLVALUE 
    0x4f9: v4f9 = ISZERO v4f7
    0x4fa: v4fa(0x502) = CONST 
    0x4fd: JUMPI v4fa(0x502), v4f9

    Begin block 0x4fe
    prev=[0x4f6], succ=[]
    =================================
    0x4fe: v4fe(0x0) = CONST 
    0x501: REVERT v4fe(0x0), v4fe(0x0)

    Begin block 0x502
    prev=[0x4f6], succ=[0x6ef]
    =================================
    0x504: v504(0x50b) = CONST 
    0x507: v507(0x6ef) = CONST 
    0x50a: JUMP v507(0x6ef)

    Begin block 0x6ef
    prev=[0x502], succ=[0x50b]
    =================================
    0x6f0: v6f0(0x4) = CONST 
    0x6f2: v6f2 = SLOAD v6f0(0x4)
    0x6f4: JUMP v504(0x50b)

    Begin block 0x50b
    prev=[0x6ef], succ=[]
    =================================
    0x50c: v50c(0x40) = CONST 
    0x50e: v50e = MLOAD v50c(0x40)
    0x512: MSTORE v50e, v6f2
    0x513: v513(0x20) = CONST 
    0x515: v515 = ADD v513(0x20), v50e
    0x519: v519(0x40) = CONST 
    0x51b: v51b = MLOAD v519(0x40)
    0x51e: v51e = SUB v515, v51b
    0x520: RETURN v51b, v51e

}

function priceT4()() public {
    Begin block 0x521
    prev=[], succ=[0x529, 0x52d]
    =================================
    0x522: v522 = CALLVALUE 
    0x524: v524 = ISZERO v522
    0x525: v525(0x52d) = CONST 
    0x528: JUMPI v525(0x52d), v524

    Begin block 0x529
    prev=[0x521], succ=[]
    =================================
    0x529: v529(0x0) = CONST 
    0x52c: REVERT v529(0x0), v529(0x0)

    Begin block 0x52d
    prev=[0x521], succ=[0x6f5]
    =================================
    0x52f: v52f(0x536) = CONST 
    0x532: v532(0x6f5) = CONST 
    0x535: JUMP v532(0x6f5)

    Begin block 0x6f5
    prev=[0x52d], succ=[0x536]
    =================================
    0x6f6: v6f6(0x7) = CONST 
    0x6f8: v6f8 = SLOAD v6f6(0x7)
    0x6fa: JUMP v52f(0x536)

    Begin block 0x536
    prev=[0x6f5], succ=[]
    =================================
    0x537: v537(0x40) = CONST 
    0x539: v539 = MLOAD v537(0x40)
    0x53d: MSTORE v539, v6f8
    0x53e: v53e(0x20) = CONST 
    0x540: v540 = ADD v53e(0x20), v539
    0x544: v544(0x40) = CONST 
    0x546: v546 = MLOAD v544(0x40)
    0x549: v549 = SUB v540, v546
    0x54b: RETURN v546, v549

}

function priceT3()() public {
    Begin block 0x54c
    prev=[], succ=[0x554, 0x558]
    =================================
    0x54d: v54d = CALLVALUE 
    0x54f: v54f = ISZERO v54d
    0x550: v550(0x558) = CONST 
    0x553: JUMPI v550(0x558), v54f

    Begin block 0x554
    prev=[0x54c], succ=[]
    =================================
    0x554: v554(0x0) = CONST 
    0x557: REVERT v554(0x0), v554(0x0)

    Begin block 0x558
    prev=[0x54c], succ=[0x6fb]
    =================================
    0x55a: v55a(0x561) = CONST 
    0x55d: v55d(0x6fb) = CONST 
    0x560: JUMP v55d(0x6fb)

    Begin block 0x6fb
    prev=[0x558], succ=[0x561]
    =================================
    0x6fc: v6fc(0x6) = CONST 
    0x6fe: v6fe = SLOAD v6fc(0x6)
    0x700: JUMP v55a(0x561)

    Begin block 0x561
    prev=[0x6fb], succ=[]
    =================================
    0x562: v562(0x40) = CONST 
    0x564: v564 = MLOAD v562(0x40)
    0x568: MSTORE v564, v6fe
    0x569: v569(0x20) = CONST 
    0x56b: v56b = ADD v569(0x20), v564
    0x56f: v56f(0x40) = CONST 
    0x571: v571 = MLOAD v56f(0x40)
    0x574: v574 = SUB v56b, v571
    0x576: RETURN v571, v574

}

function safeWithdrawal()() public {
    Begin block 0x577
    prev=[], succ=[0x57f, 0x583]
    =================================
    0x578: v578 = CALLVALUE 
    0x57a: v57a = ISZERO v578
    0x57b: v57b(0x583) = CONST 
    0x57e: JUMPI v57b(0x583), v57a

    Begin block 0x57f
    prev=[0x577], succ=[]
    =================================
    0x57f: v57f(0x0) = CONST 
    0x582: REVERT v57f(0x0), v57f(0x0)

    Begin block 0x583
    prev=[0x577], succ=[0x58c]
    =================================
    0x585: v585(0x58c) = CONST 
    0x588: v588(0x701) = CONST 
    0x58b: CALLPRIVATE v588(0x701), v585(0x58c)

    Begin block 0x58c
    prev=[0x583], succ=[]
    =================================
    0x58d: STOP 

}

function 0x58e(v58earg0) private {
    Begin block 0x58e
    prev=[], succ=[0x59a, 0x10640]
    =================================
    0x58f: v58f(0x3) = CONST 
    0x591: v591 = SLOAD v58f(0x3)
    0x592: v592 = TIMESTAMP 
    0x593: v593 = LT v592, v591
    0x594: v594 = ISZERO v593
    0x595: v595 = ISZERO v594
    0x596: v596(0x10640) = CONST 
    0x599: JUMPI v596(0x10640), v595

    Begin block 0x59a
    prev=[0x58e], succ=[0x5a7, 0x10661]
    =================================
    0x59a: v59a(0x1) = CONST 
    0x59c: v59c = SLOAD v59a(0x1)
    0x59d: v59d(0x2) = CONST 
    0x59f: v59f = SLOAD v59d(0x2)
    0x5a0: v5a0 = LT v59f, v59c
    0x5a1: v5a1 = ISZERO v5a0
    0x5a2: v5a2 = ISZERO v5a1
    0x5a3: v5a3(0x10661) = CONST 
    0x5a6: JUMPI v5a3(0x10661), v5a2

    Begin block 0x5a7
    prev=[0x59a], succ=[0x1b67b]
    =================================
    0x5a7: v5a7(0x1) = CONST 
    0x5a9: v5a9(0xb) = CONST 
    0x5ab: v5ab(0x0) = CONST 
    0x5ad: v5ad(0x100) = CONST 
    0x5b0: v5b0(0x1) = EXP v5ad(0x100), v5ab(0x0)
    0x5b2: v5b2 = SLOAD v5a9(0xb)
    0x5b4: v5b4(0xff) = CONST 
    0x5b6: v5b6(0xff) = MUL v5b4(0xff), v5b0(0x1)
    0x5b7: v5b7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v5b6(0xff)
    0x5b8: v5b8 = AND v5b7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v5b2
    0x5bb: v5bb(0x0) = ISZERO v5a7(0x1)
    0x5bc: v5bc(0x1) = ISZERO v5bb(0x0)
    0x5bd: v5bd(0x1) = MUL v5bc(0x1), v5b0(0x1)
    0x5be: v5be = OR v5bd(0x1), v5b8
    0x5c0: SSTORE v5a9(0xb), v5be
    0x5c2: v5c2(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85) = CONST 
    0x5e3: v5e3(0x0) = CONST 
    0x5e7: v5e7 = SLOAD v5e3(0x0)
    0x5e9: v5e9(0x100) = CONST 
    0x5ec: v5ec(0x1) = EXP v5e9(0x100), v5e3(0x0)
    0x5ee: v5ee = DIV v5e7, v5ec(0x1)
    0x5ef: v5ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x604: v604 = AND v5ef(0xffffffffffffffffffffffffffffffffffffffff), v5ee
    0x605: v605(0x2) = CONST 
    0x607: v607 = SLOAD v605(0x2)
    0x608: v608(0x40) = CONST 
    0x60a: v60a = MLOAD v608(0x40)
    0x60d: v60d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x622: v622 = AND v60d(0xffffffffffffffffffffffffffffffffffffffff), v604
    0x623: v623(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x638: v638 = AND v623(0xffffffffffffffffffffffffffffffffffffffff), v622
    0x63a: MSTORE v60a, v638
    0x63b: v63b(0x20) = CONST 
    0x63d: v63d = ADD v63b(0x20), v60a
    0x640: MSTORE v63d, v607
    0x641: v641(0x20) = CONST 
    0x643: v643 = ADD v641(0x20), v63d
    0x648: v648(0x40) = CONST 
    0x64a: v64a = MLOAD v648(0x40)
    0x64d: v64d = SUB v643, v64a
    0x64f: LOG1 v64a, v64d, v5c2(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85)
    0x32f0: v32f0(0x1b67b) = CONST 
    0x3310: JUMP v32f0(0x1b67b)

    Begin block 0x1b67b
    prev=[0x5a7], succ=[0x266d9]
    =================================
    0x1b67c: v1b67c(0x1) = CONST 
    0x1b67e: v1b67e(0xb) = CONST 
    0x1b680: v1b680(0x1) = CONST 
    0x1b682: v1b682(0x100) = CONST 
    0x1b685: v1b685(0x100) = EXP v1b682(0x100), v1b680(0x1)
    0x1b687: v1b687 = SLOAD v1b67e(0xb)
    0x1b689: v1b689(0xff) = CONST 
    0x1b68b: v1b68b(0xff00) = MUL v1b689(0xff), v1b685(0x100)
    0x1b68c: v1b68c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1b68b(0xff00)
    0x1b68d: v1b68d = AND v1b68c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1b687
    0x1b690: v1b690(0x0) = ISZERO v1b67c(0x1)
    0x1b691: v1b691(0x1) = ISZERO v1b690(0x0)
    0x1b692: v1b692(0x100) = MUL v1b691(0x1), v1b685(0x100)
    0x1b693: v1b693 = OR v1b692(0x100), v1b68d
    0x1b695: SSTORE v1b67e(0xb), v1b693
    0x1ed1b: v1ed1b(0x266d9) = CONST 
    0x1ed3b: JUMP v1ed1b(0x266d9)

    Begin block 0x266d9
    prev=[0x1b67b], succ=[]
    =================================
    0x266da: RETURNPRIVATE v58earg0

    Begin block 0x10661
    prev=[0x59a], succ=[0x26696]
    =================================
    0x10662: v10662(0x1) = CONST 
    0x10664: v10664(0xb) = CONST 
    0x10666: v10666(0x1) = CONST 
    0x10668: v10668(0x100) = CONST 
    0x1066b: v1066b(0x100) = EXP v10668(0x100), v10666(0x1)
    0x1066d: v1066d = SLOAD v10664(0xb)
    0x1066f: v1066f(0xff) = CONST 
    0x10671: v10671(0xff00) = MUL v1066f(0xff), v1066b(0x100)
    0x10672: v10672(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v10671(0xff00)
    0x10673: v10673 = AND v10672(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1066d
    0x10676: v10676(0x0) = ISZERO v10662(0x1)
    0x10677: v10677(0x1) = ISZERO v10676(0x0)
    0x10678: v10678(0x100) = MUL v10677(0x1), v1066b(0x100)
    0x10679: v10679 = OR v10678(0x100), v10673
    0x1067b: SSTORE v10664(0xb), v10679
    0x13d01: v13d01(0x26696) = CONST 
    0x13d21: JUMP v13d01(0x26696)

    Begin block 0x26696
    prev=[0x10661], succ=[]
    =================================
    0x26697: RETURNPRIVATE v58earg0

    Begin block 0x10640
    prev=[0x58e], succ=[]
    =================================
    0x10641: RETURNPRIVATE v58earg0

}

function 0x701(v701arg0) private {
    Begin block 0x701
    prev=[], succ=[0x70f, 0x13d41]
    =================================
    0x702: v702(0x0) = CONST 
    0x704: v704(0x3) = CONST 
    0x706: v706 = SLOAD v704(0x3)
    0x707: v707 = TIMESTAMP 
    0x708: v708 = LT v707, v706
    0x709: v709 = ISZERO v708
    0x70a: v70a = ISZERO v709
    0x70b: v70b(0x13d41) = CONST 
    0x70e: JUMPI v70b(0x13d41), v70a

    Begin block 0x70f
    prev=[0x701], succ=[0x725, 0x8b2]
    =================================
    0x70f: v70f(0xb) = CONST 
    0x711: v711(0x0) = CONST 
    0x714: v714 = SLOAD v70f(0xb)
    0x716: v716(0x100) = CONST 
    0x719: v719(0x1) = EXP v716(0x100), v711(0x0)
    0x71b: v71b = DIV v714, v719(0x1)
    0x71c: v71c(0xff) = CONST 
    0x71e: v71e = AND v71c(0xff), v71b
    0x71f: v71f = ISZERO v71e
    0x720: v720 = ISZERO v71f
    0x721: v721(0x8b2) = CONST 
    0x724: JUMPI v721(0x8b2), v720

    Begin block 0x725
    prev=[0x70f], succ=[0x7b5, 0x8b1]
    =================================
    0x725: v725(0xa) = CONST 
    0x727: v727(0x0) = CONST 
    0x729: v729 = CALLER 
    0x72a: v72a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x73f: v73f = AND v72a(0xffffffffffffffffffffffffffffffffffffffff), v729
    0x740: v740(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x755: v755 = AND v740(0xffffffffffffffffffffffffffffffffffffffff), v73f
    0x757: MSTORE v727(0x0), v755
    0x758: v758(0x20) = CONST 
    0x75a: v75a(0x20) = ADD v758(0x20), v727(0x0)
    0x75d: MSTORE v75a(0x20), v725(0xa)
    0x75e: v75e(0x20) = CONST 
    0x760: v760(0x40) = ADD v75e(0x20), v75a(0x20)
    0x761: v761(0x0) = CONST 
    0x763: v763 = SHA3 v761(0x0), v760(0x40)
    0x764: v764 = SLOAD v763
    0x767: v767(0x0) = CONST 
    0x769: v769(0xa) = CONST 
    0x76b: v76b(0x0) = CONST 
    0x76d: v76d = CALLER 
    0x76e: v76e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x783: v783 = AND v76e(0xffffffffffffffffffffffffffffffffffffffff), v76d
    0x784: v784(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x799: v799 = AND v784(0xffffffffffffffffffffffffffffffffffffffff), v783
    0x79b: MSTORE v76b(0x0), v799
    0x79c: v79c(0x20) = CONST 
    0x79e: v79e(0x20) = ADD v79c(0x20), v76b(0x0)
    0x7a1: MSTORE v79e(0x20), v769(0xa)
    0x7a2: v7a2(0x20) = CONST 
    0x7a4: v7a4(0x40) = ADD v7a2(0x20), v79e(0x20)
    0x7a5: v7a5(0x0) = CONST 
    0x7a7: v7a7 = SHA3 v7a5(0x0), v7a4(0x40)
    0x7aa: SSTORE v7a7, v767(0x0)
    0x7ac: v7ac(0x0) = CONST 
    0x7af: v7af = GT v764, v7ac(0x0)
    0x7b0: v7b0 = ISZERO v7af
    0x7b1: v7b1(0x8b1) = CONST 
    0x7b4: JUMPI v7b1(0x8b1), v7b0

    Begin block 0x7b5
    prev=[0x725], succ=[0x7ef, 0x86b]
    =================================
    0x7b5: v7b5 = CALLER 
    0x7b6: v7b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cb: v7cb = AND v7b6(0xffffffffffffffffffffffffffffffffffffffff), v7b5
    0x7cc: v7cc(0x8fc) = CONST 
    0x7d2: v7d2 = ISZERO v764
    0x7d3: v7d3 = MUL v7d2, v7cc(0x8fc)
    0x7d5: v7d5(0x40) = CONST 
    0x7d7: v7d7 = MLOAD v7d5(0x40)
    0x7d8: v7d8(0x0) = CONST 
    0x7da: v7da(0x40) = CONST 
    0x7dc: v7dc = MLOAD v7da(0x40)
    0x7df: v7df = SUB v7d7, v7dc
    0x7e4: v7e4 = CALL v7d3, v7cb, v764, v7dc, v7df, v7dc, v7d8(0x0)
    0x7ea: v7ea = ISZERO v7e4
    0x7eb: v7eb(0x86b) = CONST 
    0x7ee: JUMPI v7eb(0x86b), v7ea

    Begin block 0x7ef
    prev=[0x7b5], succ=[0x8b0]
    =================================
    0x7ef: v7ef(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x810: v810 = CALLER 
    0x812: v812(0x0) = CONST 
    0x814: v814(0x40) = CONST 
    0x816: v816 = MLOAD v814(0x40)
    0x819: v819(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82e: v82e = AND v819(0xffffffffffffffffffffffffffffffffffffffff), v810
    0x82f: v82f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x844: v844 = AND v82f(0xffffffffffffffffffffffffffffffffffffffff), v82e
    0x846: MSTORE v816, v844
    0x847: v847(0x20) = CONST 
    0x849: v849 = ADD v847(0x20), v816
    0x84c: MSTORE v849, v764
    0x84d: v84d(0x20) = CONST 
    0x84f: v84f = ADD v84d(0x20), v849
    0x851: v851(0x1) = ISZERO v812(0x0)
    0x852: v852(0x0) = ISZERO v851(0x1)
    0x853: v853(0x1) = ISZERO v852(0x0)
    0x854: v854(0x0) = ISZERO v853(0x1)
    0x856: MSTORE v84f, v854(0x0)
    0x857: v857(0x20) = CONST 
    0x859: v859 = ADD v857(0x20), v84f
    0x85f: v85f(0x40) = CONST 
    0x861: v861 = MLOAD v85f(0x40)
    0x864: v864 = SUB v859, v861
    0x866: LOG1 v861, v864, v7ef(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x867: v867(0x8b0) = CONST 
    0x86a: JUMP v867(0x8b0)

    Begin block 0x8b0
    prev=[0x7ef, 0x86b], succ=[0x8b1]
    =================================
    0x50f0: v50f0(0x8b1) = CONST 
    0x5110: JUMP v50f0(0x8b1)

    Begin block 0x8b1
    prev=[0x725, 0x8b0], succ=[0x8b2]
    =================================
    0x5af0: v5af0(0x8b2) = CONST 
    0x5b10: JUMP v5af0(0x8b2)

    Begin block 0x8b2
    prev=[0x70f, 0x8b1], succ=[0x8c9, 0x91a]
    =================================
    0x8b3: v8b3(0xb) = CONST 
    0x8b5: v8b5(0x0) = CONST 
    0x8b8: v8b8 = SLOAD v8b3(0xb)
    0x8ba: v8ba(0x100) = CONST 
    0x8bd: v8bd(0x1) = EXP v8ba(0x100), v8b5(0x0)
    0x8bf: v8bf = DIV v8b8, v8bd(0x1)
    0x8c0: v8c0(0xff) = CONST 
    0x8c2: v8c2 = AND v8c0(0xff), v8bf
    0x8c4: v8c4 = ISZERO v8c2
    0x8c5: v8c5(0x91a) = CONST 
    0x8c8: JUMPI v8c5(0x91a), v8c4

    Begin block 0x8c9
    prev=[0x8b2], succ=[0x91a]
    =================================
    0x8ca: v8ca = CALLER 
    0x8cb: v8cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e0: v8e0 = AND v8cb(0xffffffffffffffffffffffffffffffffffffffff), v8ca
    0x8e1: v8e1(0x0) = CONST 
    0x8e5: v8e5 = SLOAD v8e1(0x0)
    0x8e7: v8e7(0x100) = CONST 
    0x8ea: v8ea(0x1) = EXP v8e7(0x100), v8e1(0x0)
    0x8ec: v8ec = DIV v8e5, v8ea(0x1)
    0x8ed: v8ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x902: v902 = AND v8ed(0xffffffffffffffffffffffffffffffffffffffff), v8ec
    0x903: v903(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x918: v918 = AND v903(0xffffffffffffffffffffffffffffffffffffffff), v902
    0x919: v919 = EQ v918, v8e0
    0x64f0: v64f0(0x91a) = CONST 
    0x6510: JUMP v64f0(0x91a)

    Begin block 0x91a
    prev=[0x8b2, 0x8c9], succ=[0x920, 0x13d63]
    =================================
    0x91a_0x0: v91a_0 = PHI v8c2, v919
    0x91b: v91b = ISZERO v91a_0
    0x91c: v91c(0x13d63) = CONST 
    0x91f: JUMPI v91c(0x13d63), v91b

    Begin block 0x920
    prev=[0x91a], succ=[0x97d, 0xa1c]
    =================================
    0x920: v920(0x0) = CONST 
    0x924: v924 = SLOAD v920(0x0)
    0x926: v926(0x100) = CONST 
    0x929: v929(0x1) = EXP v926(0x100), v920(0x0)
    0x92b: v92b = DIV v924, v929(0x1)
    0x92c: v92c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x941: v941 = AND v92c(0xffffffffffffffffffffffffffffffffffffffff), v92b
    0x942: v942(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x957: v957 = AND v942(0xffffffffffffffffffffffffffffffffffffffff), v941
    0x958: v958(0x8fc) = CONST 
    0x95b: v95b(0x2) = CONST 
    0x95d: v95d = SLOAD v95b(0x2)
    0x960: v960 = ISZERO v95d
    0x961: v961 = MUL v960, v958(0x8fc)
    0x963: v963(0x40) = CONST 
    0x965: v965 = MLOAD v963(0x40)
    0x966: v966(0x0) = CONST 
    0x968: v968(0x40) = CONST 
    0x96a: v96a = MLOAD v968(0x40)
    0x96d: v96d = SUB v965, v96a
    0x972: v972 = CALL v961, v957, v95d, v96a, v96d, v96a, v966(0x0)
    0x978: v978 = ISZERO v972
    0x979: v979(0xa1c) = CONST 
    0x97c: JUMPI v979(0xa1c), v978

    Begin block 0x97d
    prev=[0x920], succ=[0xa38]
    =================================
    0x97d: v97d(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x99e: v99e(0x0) = CONST 
    0x9a2: v9a2 = SLOAD v99e(0x0)
    0x9a4: v9a4(0x100) = CONST 
    0x9a7: v9a7(0x1) = EXP v9a4(0x100), v99e(0x0)
    0x9a9: v9a9 = DIV v9a2, v9a7(0x1)
    0x9aa: v9aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bf: v9bf = AND v9aa(0xffffffffffffffffffffffffffffffffffffffff), v9a9
    0x9c0: v9c0(0x2) = CONST 
    0x9c2: v9c2 = SLOAD v9c0(0x2)
    0x9c3: v9c3(0x0) = CONST 
    0x9c5: v9c5(0x40) = CONST 
    0x9c7: v9c7 = MLOAD v9c5(0x40)
    0x9ca: v9ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9df: v9df = AND v9ca(0xffffffffffffffffffffffffffffffffffffffff), v9bf
    0x9e0: v9e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f5: v9f5 = AND v9e0(0xffffffffffffffffffffffffffffffffffffffff), v9df
    0x9f7: MSTORE v9c7, v9f5
    0x9f8: v9f8(0x20) = CONST 
    0x9fa: v9fa = ADD v9f8(0x20), v9c7
    0x9fd: MSTORE v9fa, v9c2
    0x9fe: v9fe(0x20) = CONST 
    0xa00: va00 = ADD v9fe(0x20), v9fa
    0xa02: va02(0x1) = ISZERO v9c3(0x0)
    0xa03: va03(0x0) = ISZERO va02(0x1)
    0xa04: va04(0x1) = ISZERO va03(0x0)
    0xa05: va05(0x0) = ISZERO va04(0x1)
    0xa07: MSTORE va00, va05(0x0)
    0xa08: va08(0x20) = CONST 
    0xa0a: va0a = ADD va08(0x20), va00
    0xa10: va10(0x40) = CONST 
    0xa12: va12 = MLOAD va10(0x40)
    0xa15: va15 = SUB va0a, va12
    0xa17: LOG1 va12, va15, v97d(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0xa18: va18(0xa38) = CONST 
    0xa1b: JUMP va18(0xa38)

    Begin block 0xa38
    prev=[0x97d, 0xa1c], succ=[0x1ed5b]
    =================================
    0x78f0: v78f0(0x1ed5b) = CONST 
    0x7910: JUMP v78f0(0x1ed5b)

    Begin block 0x1ed5b
    prev=[0xa38], succ=[0x266b7]
    =================================
    0x26612: v26612(0x266b7) = CONST 
    0x26632: JUMP v26612(0x266b7)

    Begin block 0x266b7
    prev=[0x1ed5b], succ=[]
    =================================
    0x266b9: RETURNPRIVATE v701arg0

    Begin block 0xa1c
    prev=[0x920], succ=[0xa38]
    =================================
    0xa1d: va1d(0x0) = CONST 
    0xa1f: va1f(0xb) = CONST 
    0xa21: va21(0x0) = CONST 
    0xa23: va23(0x100) = CONST 
    0xa26: va26(0x1) = EXP va23(0x100), va21(0x0)
    0xa28: va28 = SLOAD va1f(0xb)
    0xa2a: va2a(0xff) = CONST 
    0xa2c: va2c(0xff) = MUL va2a(0xff), va26(0x1)
    0xa2d: va2d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va2c(0xff)
    0xa2e: va2e = AND va2d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va28
    0xa31: va31(0x1) = ISZERO va1d(0x0)
    0xa32: va32(0x0) = ISZERO va31(0x1)
    0xa33: va33(0x0) = MUL va32(0x0), va26(0x1)
    0xa34: va34 = OR va33(0x0), va2e
    0xa36: SSTORE va1f(0xb), va34
    0x6ef0: v6ef0(0xa38) = CONST 
    0x6f10: JUMP v6ef0(0xa38)

    Begin block 0x13d63
    prev=[0x91a], succ=[0x26674]
    =================================
    0x1b61a: v1b61a(0x26674) = CONST 
    0x1b63a: JUMP v1b61a(0x26674)

    Begin block 0x26674
    prev=[0x13d63], succ=[]
    =================================
    0x26676: RETURNPRIVATE v701arg0

    Begin block 0x86b
    prev=[0x7b5], succ=[0x8b0]
    =================================
    0x86d: v86d(0xa) = CONST 
    0x86f: v86f(0x0) = CONST 
    0x871: v871 = CALLER 
    0x872: v872(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x887: v887 = AND v872(0xffffffffffffffffffffffffffffffffffffffff), v871
    0x888: v888(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89d: v89d = AND v888(0xffffffffffffffffffffffffffffffffffffffff), v887
    0x89f: MSTORE v86f(0x0), v89d
    0x8a0: v8a0(0x20) = CONST 
    0x8a2: v8a2(0x20) = ADD v8a0(0x20), v86f(0x0)
    0x8a5: MSTORE v8a2(0x20), v86d(0xa)
    0x8a6: v8a6(0x20) = CONST 
    0x8a8: v8a8(0x40) = ADD v8a6(0x20), v8a2(0x20)
    0x8a9: v8a9(0x0) = CONST 
    0x8ab: v8ab = SHA3 v8a9(0x0), v8a8(0x40)
    0x8ae: SSTORE v8ab, v764
    0x46f0: v46f0(0x8b0) = CONST 
    0x4710: JUMP v46f0(0x8b0)

    Begin block 0x13d41
    prev=[0x701], succ=[]
    =================================
    0x13d43: RETURNPRIVATE v701arg0

}

function fallback()() public {
    Begin block 0xc5
    prev=[], succ=[0xe0, 0xe4]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: vc9(0xb) = CONST 
    0xcb: vcb(0x1) = CONST 
    0xce: vce = SLOAD vc9(0xb)
    0xd0: vd0(0x100) = CONST 
    0xd3: vd3(0x100) = EXP vd0(0x100), vcb(0x1)
    0xd5: vd5 = DIV vce, vd3(0x100)
    0xd6: vd6(0xff) = CONST 
    0xd8: vd8 = AND vd6(0xff), vd5
    0xd9: vd9 = ISZERO vd8
    0xda: vda = ISZERO vd9
    0xdb: vdb = ISZERO vda
    0xdc: vdc(0xe4) = CONST 
    0xdf: JUMPI vdc(0xe4), vdb

    Begin block 0xe0
    prev=[0xc5], succ=[]
    =================================
    0xe0: ve0(0x0) = CONST 
    0xe3: REVERT ve0(0x0), ve0(0x0)

    Begin block 0xe4
    prev=[0xc5], succ=[0x15a, 0x163]
    =================================
    0xe5: ve5 = CALLVALUE 
    0xe9: ve9(0xa) = CONST 
    0xeb: veb(0x0) = CONST 
    0xed: ved = CALLER 
    0xee: vee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103: v103 = AND vee(0xffffffffffffffffffffffffffffffffffffffff), ved
    0x104: v104(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x119: v119 = AND v104(0xffffffffffffffffffffffffffffffffffffffff), v103
    0x11b: MSTORE veb(0x0), v119
    0x11c: v11c(0x20) = CONST 
    0x11e: v11e(0x20) = ADD v11c(0x20), veb(0x0)
    0x121: MSTORE v11e(0x20), ve9(0xa)
    0x122: v122(0x20) = CONST 
    0x124: v124(0x40) = ADD v122(0x20), v11e(0x20)
    0x125: v125(0x0) = CONST 
    0x127: v127 = SHA3 v125(0x0), v124(0x40)
    0x128: v128(0x0) = CONST 
    0x12c: v12c = SLOAD v127
    0x12d: v12d = ADD v12c, ve5
    0x133: SSTORE v127, v12d
    0x136: v136(0x2) = CONST 
    0x138: v138(0x0) = CONST 
    0x13c: v13c = SLOAD v136(0x2)
    0x13d: v13d = ADD v13c, ve5
    0x143: SSTORE v136(0x2), v13d
    0x145: v145(0x4) = CONST 
    0x147: v147 = SLOAD v145(0x4)
    0x14a: v14a = TIMESTAMP 
    0x14b: v14b(0x93a80) = CONST 
    0x14f: v14f(0x8) = CONST 
    0x151: v151 = SLOAD v14f(0x8)
    0x152: v152 = ADD v151, v14b(0x93a80)
    0x153: v153 = GT v152, v14a
    0x154: v154 = ISZERO v153
    0x155: v155 = ISZERO v154
    0x156: v156(0x163) = CONST 
    0x159: JUMPI v156(0x163), v155

    Begin block 0x15a
    prev=[0xe4], succ=[0x195]
    =================================
    0x15a: v15a(0x7) = CONST 
    0x15c: v15c = SLOAD v15a(0x7)
    0x15f: v15f(0x195) = CONST 
    0x162: JUMP v15f(0x195)

    Begin block 0x195
    prev=[0x15a, 0x194], succ=[0x1e7, 0x1e8]
    =================================
    0x195_0x0: v195_0 = PHI v147, v15c, v176, v190
    0x196: v196(0x9) = CONST 
    0x198: v198(0x0) = CONST 
    0x19b: v19b = SLOAD v196(0x9)
    0x19d: v19d(0x100) = CONST 
    0x1a0: v1a0(0x1) = EXP v19d(0x100), v198(0x0)
    0x1a2: v1a2 = DIV v19b, v1a0(0x1)
    0x1a3: v1a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b8: v1b8 = AND v1a3(0xffffffffffffffffffffffffffffffffffffffff), v1a2
    0x1b9: v1b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ce: v1ce = AND v1b9(0xffffffffffffffffffffffffffffffffffffffff), v1b8
    0x1cf: v1cf(0xa9059cbb) = CONST 
    0x1d4: v1d4 = CALLER 
    0x1d5: v1d5(0xde0b6b3a7640000) = CONST 
    0x1e1: v1e1 = ISZERO v195_0
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3(0x1e8) = CONST 
    0x1e6: JUMPI v1e3(0x1e8), v1e2

    Begin block 0x1e7
    prev=[0x195], succ=[]
    =================================
    0x1e7: THROW 

    Begin block 0x1e8
    prev=[0x195], succ=[0x26b, 0x26f]
    =================================
    0x1e8_0x1: v1e8_1 = PHI v147, v15c, v176, v190
    0x1e9: v1e9 = DIV ve5, v1e8_1
    0x1ea: v1ea = MUL v1e9, v1d5(0xde0b6b3a7640000)
    0x1eb: v1eb(0x40) = CONST 
    0x1ed: v1ed = MLOAD v1eb(0x40)
    0x1ef: v1ef(0xffffffff) = CONST 
    0x1f4: v1f4 = AND v1ef(0xffffffff), v1cf(0xa9059cbb)
    0x1f5: v1f5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x213: v213 = MUL v1f5(0x100000000000000000000000000000000000000000000000000000000), v1f4
    0x215: MSTORE v1ed, v213
    0x216: v216(0x4) = CONST 
    0x218: v218 = ADD v216(0x4), v1ed
    0x21b: v21b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x230: v230 = AND v21b(0xffffffffffffffffffffffffffffffffffffffff), v1d4
    0x231: v231(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x246: v246 = AND v231(0xffffffffffffffffffffffffffffffffffffffff), v230
    0x248: MSTORE v218, v246
    0x249: v249(0x20) = CONST 
    0x24b: v24b = ADD v249(0x20), v218
    0x24e: MSTORE v24b, v1ea
    0x24f: v24f(0x20) = CONST 
    0x251: v251 = ADD v24f(0x20), v24b
    0x256: v256(0x0) = CONST 
    0x258: v258(0x40) = CONST 
    0x25a: v25a = MLOAD v258(0x40)
    0x25d: v25d = SUB v251, v25a
    0x25f: v25f(0x0) = CONST 
    0x263: v263 = EXTCODESIZE v1ce
    0x264: v264 = ISZERO v263
    0x266: v266 = ISZERO v264
    0x267: v267(0x26f) = CONST 
    0x26a: JUMPI v267(0x26f), v266

    Begin block 0x26b
    prev=[0x1e8], succ=[]
    =================================
    0x26b: v26b(0x0) = CONST 
    0x26e: REVERT v26b(0x0), v26b(0x0)

    Begin block 0x26f
    prev=[0x1e8], succ=[0x27a, 0x283]
    =================================
    0x271: v271 = GAS 
    0x272: v272 = CALL v271, v1ce, v25f(0x0), v25a, v25d, v25a, v256(0x0)
    0x273: v273 = ISZERO v272
    0x275: v275 = ISZERO v273
    0x276: v276(0x283) = CONST 
    0x279: JUMPI v276(0x283), v275

    Begin block 0x27a
    prev=[0x26f], succ=[]
    =================================
    0x27a: v27a = RETURNDATASIZE 
    0x27b: v27b(0x0) = CONST 
    0x27e: RETURNDATACOPY v27b(0x0), v27b(0x0), v27a
    0x27f: v27f = RETURNDATASIZE 
    0x280: v280(0x0) = CONST 
    0x282: REVERT v280(0x0), v27f

    Begin block 0x283
    prev=[0x26f], succ=[]
    =================================
    0x288: v288(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x2a9: v2a9 = CALLER 
    0x2ab: v2ab(0x1) = CONST 
    0x2ad: v2ad(0x40) = CONST 
    0x2af: v2af = MLOAD v2ad(0x40)
    0x2b2: v2b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c7: v2c7 = AND v2b2(0xffffffffffffffffffffffffffffffffffffffff), v2a9
    0x2c8: v2c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dd: v2dd = AND v2c8(0xffffffffffffffffffffffffffffffffffffffff), v2c7
    0x2df: MSTORE v2af, v2dd
    0x2e0: v2e0(0x20) = CONST 
    0x2e2: v2e2 = ADD v2e0(0x20), v2af
    0x2e5: MSTORE v2e2, ve5
    0x2e6: v2e6(0x20) = CONST 
    0x2e8: v2e8 = ADD v2e6(0x20), v2e2
    0x2ea: v2ea(0x0) = ISZERO v2ab(0x1)
    0x2eb: v2eb(0x1) = ISZERO v2ea(0x0)
    0x2ec: v2ec(0x0) = ISZERO v2eb(0x1)
    0x2ed: v2ed(0x1) = ISZERO v2ec(0x0)
    0x2ef: MSTORE v2e8, v2ed(0x1)
    0x2f0: v2f0(0x20) = CONST 
    0x2f2: v2f2 = ADD v2f0(0x20), v2e8
    0x2f8: v2f8(0x40) = CONST 
    0x2fa: v2fa = MLOAD v2f8(0x40)
    0x2fd: v2fd = SUB v2f2, v2fa
    0x2ff: LOG1 v2fa, v2fd, v288(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x302: STOP 

    Begin block 0x163
    prev=[0xe4], succ=[0x174, 0x17d]
    =================================
    0x164: v164 = TIMESTAMP 
    0x165: v165(0x127500) = CONST 
    0x169: v169(0x8) = CONST 
    0x16b: v16b = SLOAD v169(0x8)
    0x16c: v16c = ADD v16b, v165(0x127500)
    0x16d: v16d = GT v16c, v164
    0x16e: v16e = ISZERO v16d
    0x16f: v16f = ISZERO v16e
    0x170: v170(0x17d) = CONST 
    0x173: JUMPI v170(0x17d), v16f

    Begin block 0x174
    prev=[0x163], succ=[0x194]
    =================================
    0x174: v174(0x6) = CONST 
    0x176: v176 = SLOAD v174(0x6)
    0x179: v179(0x194) = CONST 
    0x17c: JUMP v179(0x194)

    Begin block 0x194
    prev=[0x174, 0x193], succ=[0x195]
    =================================
    0x28f0: v28f0(0x195) = CONST 
    0x2910: JUMP v28f0(0x195)

    Begin block 0x17d
    prev=[0x163], succ=[0x18e, 0x193]
    =================================
    0x17e: v17e = TIMESTAMP 
    0x17f: v17f(0x76a700) = CONST 
    0x183: v183(0x8) = CONST 
    0x185: v185 = SLOAD v183(0x8)
    0x186: v186 = ADD v185, v17f(0x76a700)
    0x187: v187 = GT v186, v17e
    0x188: v188 = ISZERO v187
    0x189: v189 = ISZERO v188
    0x18a: v18a(0x193) = CONST 
    0x18d: JUMPI v18a(0x193), v189

    Begin block 0x18e
    prev=[0x17d], succ=[0x193]
    =================================
    0x18e: v18e(0x5) = CONST 
    0x190: v190 = SLOAD v18e(0x5)
    0x14f0: v14f0(0x193) = CONST 
    0x1510: JUMP v14f0(0x193)

    Begin block 0x193
    prev=[0x17d, 0x18e], succ=[0x194]
    =================================
    0x1ef0: v1ef0(0x194) = CONST 
    0x1f10: JUMP v1ef0(0x194)

}

