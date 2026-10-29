// ---- Gigahorse recovered facts ----
// Contract: b05_contract_063
// Public functions (10):
//   amountRaised()  [0x7b3e5e7b]
//   amountRaisedPhase()  [0xfab4969f]
//   balanceOf(address)  [0x70a08231]
//   destroy()  [0x83197ef0]
//   destroyAndSend(address)  [0xf5074f41]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   price()  [0xa035b1fe]
//   safeWithdrawal()  [0xfd6b7ef8]
//   tokenReward()  [0x6e66f6e9]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (2):
//   destroy() guarded by stor0x0_0_19 [owner/access-guarded]
//   destroyAndSend(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x8eea]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2aea: v2aea(0x8eea) = CONST 
    0x2b0a: JUMPI v2aea(0x8eea), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x98ea]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6e66f6e9) = CONST 
    0x3b: v3b = EQ v34, v35(0x6e66f6e9)
    0x34ea: v34ea(0x98ea) = CONST 
    0x350a: JUMPI v34ea(0x98ea), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0xa2ea]
    =================================
    0x41: v41(0x70a08231) = CONST 
    0x46: v46 = EQ v41(0x70a08231), v34
    0x3eea: v3eea(0xa2ea) = CONST 
    0x3f0a: JUMPI v3eea(0xa2ea), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xacea]
    =================================
    0x4c: v4c(0x7b3e5e7b) = CONST 
    0x51: v51 = EQ v4c(0x7b3e5e7b), v34
    0x48ea: v48ea(0xacea) = CONST 
    0x490a: JUMPI v48ea(0xacea), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xb6ea]
    =================================
    0x57: v57(0x83197ef0) = CONST 
    0x5c: v5c = EQ v57(0x83197ef0), v34
    0x52ea: v52ea(0xb6ea) = CONST 
    0x530a: JUMPI v52ea(0xb6ea), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0xc0ea]
    =================================
    0x62: v62(0x8da5cb5b) = CONST 
    0x67: v67 = EQ v62(0x8da5cb5b), v34
    0x5cea: v5cea(0xc0ea) = CONST 
    0x5d0a: JUMPI v5cea(0xc0ea), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0xcaea]
    =================================
    0x6d: v6d(0xa035b1fe) = CONST 
    0x72: v72 = EQ v6d(0xa035b1fe), v34
    0x66ea: v66ea(0xcaea) = CONST 
    0x670a: JUMPI v66ea(0xcaea), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0xd4ea]
    =================================
    0x78: v78(0xf5074f41) = CONST 
    0x7d: v7d = EQ v78(0xf5074f41), v34
    0x70ea: v70ea(0xd4ea) = CONST 
    0x710a: JUMPI v70ea(0xd4ea), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0xdeea]
    =================================
    0x83: v83(0xfab4969f) = CONST 
    0x88: v88 = EQ v83(0xfab4969f), v34
    0x7aea: v7aea(0xdeea) = CONST 
    0x7b0a: JUMPI v7aea(0xdeea), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x8eea, 0xe8ea]
    =================================
    0x8e: v8e(0xfd6b7ef8) = CONST 
    0x93: v93 = EQ v8e(0xfd6b7ef8), v34
    0x84ea: v84ea(0xe8ea) = CONST 
    0x850a: JUMPI v84ea(0xe8ea), v93

    Begin block 0x8eea
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x8f0a: v8f0a(0x98) = CONST 
    0x8f2a: CALLPRIVATE v8f0a(0x98)

    Begin block 0xe8ea
    prev=[0x8d], succ=[]
    =================================
    0xe90a: ve90a(0x2eb) = CONST 
    0xe92a: CALLPRIVATE ve90a(0x2eb)

    Begin block 0xdeea
    prev=[0x82], succ=[]
    =================================
    0xdf0a: vdf0a(0x2d8) = CONST 
    0xdf2a: CALLPRIVATE vdf0a(0x2d8)

    Begin block 0xd4ea
    prev=[0x77], succ=[]
    =================================
    0xd50a: vd50a(0x2b9) = CONST 
    0xd52a: CALLPRIVATE vd50a(0x2b9)

    Begin block 0xcaea
    prev=[0x6c], succ=[]
    =================================
    0xcb0a: vcb0a(0x2a6) = CONST 
    0xcb2a: CALLPRIVATE vcb0a(0x2a6)

    Begin block 0xc0ea
    prev=[0x61], succ=[]
    =================================
    0xc10a: vc10a(0x293) = CONST 
    0xc12a: CALLPRIVATE vc10a(0x293)

    Begin block 0xb6ea
    prev=[0x56], succ=[]
    =================================
    0xb70a: vb70a(0x27e) = CONST 
    0xb72a: CALLPRIVATE vb70a(0x27e)

    Begin block 0xacea
    prev=[0x4b], succ=[]
    =================================
    0xad0a: vad0a(0x26b) = CONST 
    0xad2a: CALLPRIVATE vad0a(0x26b)

    Begin block 0xa2ea
    prev=[0x40], succ=[]
    =================================
    0xa30a: va30a(0x23a) = CONST 
    0xa32a: CALLPRIVATE va30a(0x23a)

    Begin block 0x98ea
    prev=[0xd], succ=[]
    =================================
    0x990a: v990a(0x20b) = CONST 
    0x992a: CALLPRIVATE v990a(0x20b)

}

function tokenReward()() public {
    Begin block 0x20b
    prev=[], succ=[0x212, 0x216]
    =================================
    0x20c: v20c = CALLVALUE 
    0x20d: v20d = ISZERO v20c
    0x20e: v20e(0x216) = CONST 
    0x211: JUMPI v20e(0x216), v20d

    Begin block 0x212
    prev=[0x20b], succ=[]
    =================================
    0x212: v212(0x0) = CONST 
    0x215: REVERT v212(0x0), v212(0x0)

    Begin block 0x216
    prev=[0x20b], succ=[0x34f]
    =================================
    0x217: v217(0x139c) = CONST 
    0x21a: v21a(0x34f) = CONST 
    0x21d: JUMP v21a(0x34f)

    Begin block 0x34f
    prev=[0x216], succ=[0x139c]
    =================================
    0x350: v350(0x4) = CONST 
    0x352: v352 = SLOAD v350(0x4)
    0x353: v353(0x1) = CONST 
    0x355: v355(0xa0) = CONST 
    0x357: v357(0x2) = CONST 
    0x359: v359(0x10000000000000000000000000000000000000000) = EXP v357(0x2), v355(0xa0)
    0x35a: v35a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v359(0x10000000000000000000000000000000000000000), v353(0x1)
    0x35b: v35b = AND v35a(0xffffffffffffffffffffffffffffffffffffffff), v352
    0x35d: JUMP v217(0x139c)

    Begin block 0x139c
    prev=[0x34f], succ=[]
    =================================
    0x139d: v139d(0x40) = CONST 
    0x139f: v139f = MLOAD v139d(0x40)
    0x13a0: v13a0(0x1) = CONST 
    0x13a2: v13a2(0xa0) = CONST 
    0x13a4: v13a4(0x2) = CONST 
    0x13a6: v13a6(0x10000000000000000000000000000000000000000) = EXP v13a4(0x2), v13a2(0xa0)
    0x13a7: v13a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13a6(0x10000000000000000000000000000000000000000), v13a0(0x1)
    0x13aa: v13aa = AND v35b, v13a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x13ac: MSTORE v139f, v13aa
    0x13ad: v13ad(0x20) = CONST 
    0x13af: v13af = ADD v13ad(0x20), v139f
    0x13b0: v13b0(0x40) = CONST 
    0x13b2: v13b2 = MLOAD v13b0(0x40)
    0x13b5: v13b5 = SUB v13af, v13b2
    0x13b7: RETURN v13b2, v13b5

}

function balanceOf(address)() public {
    Begin block 0x23a
    prev=[], succ=[0x241, 0x245]
    =================================
    0x23b: v23b = CALLVALUE 
    0x23c: v23c = ISZERO v23b
    0x23d: v23d(0x245) = CONST 
    0x240: JUMPI v23d(0x245), v23c

    Begin block 0x241
    prev=[0x23a], succ=[]
    =================================
    0x241: v241(0x0) = CONST 
    0x244: REVERT v241(0x0), v241(0x0)

    Begin block 0x245
    prev=[0x23a], succ=[0x35e]
    =================================
    0x246: v246(0x13d7) = CONST 
    0x249: v249(0x1) = CONST 
    0x24b: v24b(0xa0) = CONST 
    0x24d: v24d(0x2) = CONST 
    0x24f: v24f(0x10000000000000000000000000000000000000000) = EXP v24d(0x2), v24b(0xa0)
    0x250: v250(0xffffffffffffffffffffffffffffffffffffffff) = SUB v24f(0x10000000000000000000000000000000000000000), v249(0x1)
    0x251: v251(0x4) = CONST 
    0x253: v253 = CALLDATALOAD v251(0x4)
    0x254: v254 = AND v253, v250(0xffffffffffffffffffffffffffffffffffffffff)
    0x255: v255(0x35e) = CONST 
    0x258: JUMP v255(0x35e)

    Begin block 0x35e
    prev=[0x245], succ=[0x13d7]
    =================================
    0x35f: v35f(0x5) = CONST 
    0x361: v361(0x20) = CONST 
    0x363: MSTORE v361(0x20), v35f(0x5)
    0x364: v364(0x0) = CONST 
    0x368: MSTORE v364(0x0), v254
    0x369: v369(0x40) = CONST 
    0x36c: v36c = SHA3 v364(0x0), v369(0x40)
    0x36d: v36d = SLOAD v36c
    0x36f: JUMP v246(0x13d7)

    Begin block 0x13d7
    prev=[0x35e], succ=[]
    =================================
    0x13d8: v13d8(0x40) = CONST 
    0x13da: v13da = MLOAD v13d8(0x40)
    0x13dd: MSTORE v13da, v36d
    0x13de: v13de(0x20) = CONST 
    0x13e0: v13e0 = ADD v13de(0x20), v13da
    0x13e1: v13e1(0x40) = CONST 
    0x13e3: v13e3 = MLOAD v13e1(0x40)
    0x13e6: v13e6 = SUB v13e0, v13e3
    0x13e8: RETURN v13e3, v13e6

}

function amountRaised()() public {
    Begin block 0x26b
    prev=[], succ=[0x272, 0x276]
    =================================
    0x26c: v26c = CALLVALUE 
    0x26d: v26d = ISZERO v26c
    0x26e: v26e(0x276) = CONST 
    0x271: JUMPI v26e(0x276), v26d

    Begin block 0x272
    prev=[0x26b], succ=[]
    =================================
    0x272: v272(0x0) = CONST 
    0x275: REVERT v272(0x0), v272(0x0)

    Begin block 0x276
    prev=[0x26b], succ=[0x370]
    =================================
    0x277: v277(0x1408) = CONST 
    0x27a: v27a(0x370) = CONST 
    0x27d: JUMP v27a(0x370)

    Begin block 0x370
    prev=[0x276], succ=[0x1408]
    =================================
    0x371: v371(0x1) = CONST 
    0x373: v373 = SLOAD v371(0x1)
    0x375: JUMP v277(0x1408)

    Begin block 0x1408
    prev=[0x370], succ=[]
    =================================
    0x1409: v1409(0x40) = CONST 
    0x140b: v140b = MLOAD v1409(0x40)
    0x140e: MSTORE v140b, v373
    0x140f: v140f(0x20) = CONST 
    0x1411: v1411 = ADD v140f(0x20), v140b
    0x1412: v1412(0x40) = CONST 
    0x1414: v1414 = MLOAD v1412(0x40)
    0x1417: v1417 = SUB v1411, v1414
    0x1419: RETURN v1414, v1417

}

function destroy()() public {
    Begin block 0x27e
    prev=[], succ=[0x285, 0x289]
    =================================
    0x27f: v27f = CALLVALUE 
    0x280: v280 = ISZERO v27f
    0x281: v281(0x289) = CONST 
    0x284: JUMPI v281(0x289), v280

    Begin block 0x285
    prev=[0x27e], succ=[]
    =================================
    0x285: v285(0x0) = CONST 
    0x288: REVERT v285(0x0), v285(0x0)

    Begin block 0x289
    prev=[0x27e], succ=[0x376]
    =================================
    0x28a: v28a(0x1439) = CONST 
    0x28d: v28d(0x376) = CONST 
    0x290: JUMP v28d(0x376)

    Begin block 0x376
    prev=[0x289], succ=[0x38d, 0x391]
    =================================
    0x377: v377(0x0) = CONST 
    0x379: v379 = SLOAD v377(0x0)
    0x37a: v37a = CALLER 
    0x37b: v37b(0x1) = CONST 
    0x37d: v37d(0xa0) = CONST 
    0x37f: v37f(0x2) = CONST 
    0x381: v381(0x10000000000000000000000000000000000000000) = EXP v37f(0x2), v37d(0xa0)
    0x382: v382(0xffffffffffffffffffffffffffffffffffffffff) = SUB v381(0x10000000000000000000000000000000000000000), v37b(0x1)
    0x385: v385 = AND v382(0xffffffffffffffffffffffffffffffffffffffff), v37a
    0x387: v387 = AND v379, v382(0xffffffffffffffffffffffffffffffffffffffff)
    0x388: v388 = EQ v387, v385
    0x389: v389(0x391) = CONST 
    0x38c: JUMPI v389(0x391), v388

    Begin block 0x38d
    prev=[0x376], succ=[]
    =================================
    0x38d: v38d(0x0) = CONST 
    0x390: REVERT v38d(0x0), v38d(0x0)

    Begin block 0x391
    prev=[0x376], succ=[]
    =================================
    0x392: v392(0x0) = CONST 
    0x394: v394 = SLOAD v392(0x0)
    0x395: v395(0x1) = CONST 
    0x397: v397(0xa0) = CONST 
    0x399: v399(0x2) = CONST 
    0x39b: v39b(0x10000000000000000000000000000000000000000) = EXP v399(0x2), v397(0xa0)
    0x39c: v39c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39b(0x10000000000000000000000000000000000000000), v395(0x1)
    0x39d: v39d = AND v39c(0xffffffffffffffffffffffffffffffffffffffff), v394
    0x39e: SELFDESTRUCT v39d

}

function owner()() public {
    Begin block 0x293
    prev=[], succ=[0x29a, 0x29e]
    =================================
    0x294: v294 = CALLVALUE 
    0x295: v295 = ISZERO v294
    0x296: v296(0x29e) = CONST 
    0x299: JUMPI v296(0x29e), v295

    Begin block 0x29a
    prev=[0x293], succ=[]
    =================================
    0x29a: v29a(0x0) = CONST 
    0x29d: REVERT v29a(0x0), v29a(0x0)

    Begin block 0x29e
    prev=[0x293], succ=[0x39f]
    =================================
    0x29f: v29f(0x145a) = CONST 
    0x2a2: v2a2(0x39f) = CONST 
    0x2a5: JUMP v2a2(0x39f)

    Begin block 0x39f
    prev=[0x29e], succ=[0x145a]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a2: v3a2 = SLOAD v3a0(0x0)
    0x3a3: v3a3(0x1) = CONST 
    0x3a5: v3a5(0xa0) = CONST 
    0x3a7: v3a7(0x2) = CONST 
    0x3a9: v3a9(0x10000000000000000000000000000000000000000) = EXP v3a7(0x2), v3a5(0xa0)
    0x3aa: v3aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a9(0x10000000000000000000000000000000000000000), v3a3(0x1)
    0x3ab: v3ab = AND v3aa(0xffffffffffffffffffffffffffffffffffffffff), v3a2
    0x3ad: JUMP v29f(0x145a)

    Begin block 0x145a
    prev=[0x39f], succ=[]
    =================================
    0x145b: v145b(0x40) = CONST 
    0x145d: v145d = MLOAD v145b(0x40)
    0x145e: v145e(0x1) = CONST 
    0x1460: v1460(0xa0) = CONST 
    0x1462: v1462(0x2) = CONST 
    0x1464: v1464(0x10000000000000000000000000000000000000000) = EXP v1462(0x2), v1460(0xa0)
    0x1465: v1465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1464(0x10000000000000000000000000000000000000000), v145e(0x1)
    0x1468: v1468 = AND v3ab, v1465(0xffffffffffffffffffffffffffffffffffffffff)
    0x146a: MSTORE v145d, v1468
    0x146b: v146b(0x20) = CONST 
    0x146d: v146d = ADD v146b(0x20), v145d
    0x146e: v146e(0x40) = CONST 
    0x1470: v1470 = MLOAD v146e(0x40)
    0x1473: v1473 = SUB v146d, v1470
    0x1475: RETURN v1470, v1473

}

function price()() public {
    Begin block 0x2a6
    prev=[], succ=[0x2ad, 0x2b1]
    =================================
    0x2a7: v2a7 = CALLVALUE 
    0x2a8: v2a8 = ISZERO v2a7
    0x2a9: v2a9(0x2b1) = CONST 
    0x2ac: JUMPI v2a9(0x2b1), v2a8

    Begin block 0x2ad
    prev=[0x2a6], succ=[]
    =================================
    0x2ad: v2ad(0x0) = CONST 
    0x2b0: REVERT v2ad(0x0), v2ad(0x0)

    Begin block 0x2b1
    prev=[0x2a6], succ=[0x3ae]
    =================================
    0x2b2: v2b2(0x1495) = CONST 
    0x2b5: v2b5(0x3ae) = CONST 
    0x2b8: JUMP v2b5(0x3ae)

    Begin block 0x3ae
    prev=[0x2b1], succ=[0x1495]
    =================================
    0x3af: v3af(0x3) = CONST 
    0x3b1: v3b1 = SLOAD v3af(0x3)
    0x3b3: JUMP v2b2(0x1495)

    Begin block 0x1495
    prev=[0x3ae], succ=[]
    =================================
    0x1496: v1496(0x40) = CONST 
    0x1498: v1498 = MLOAD v1496(0x40)
    0x149b: MSTORE v1498, v3b1
    0x149c: v149c(0x20) = CONST 
    0x149e: v149e = ADD v149c(0x20), v1498
    0x149f: v149f(0x40) = CONST 
    0x14a1: v14a1 = MLOAD v149f(0x40)
    0x14a4: v14a4 = SUB v149e, v14a1
    0x14a6: RETURN v14a1, v14a4

}

function destroyAndSend(address)() public {
    Begin block 0x2b9
    prev=[], succ=[0x2c0, 0x2c4]
    =================================
    0x2ba: v2ba = CALLVALUE 
    0x2bb: v2bb = ISZERO v2ba
    0x2bc: v2bc(0x2c4) = CONST 
    0x2bf: JUMPI v2bc(0x2c4), v2bb

    Begin block 0x2c0
    prev=[0x2b9], succ=[]
    =================================
    0x2c0: v2c0(0x0) = CONST 
    0x2c3: REVERT v2c0(0x0), v2c0(0x0)

    Begin block 0x2c4
    prev=[0x2b9], succ=[0x3b4]
    =================================
    0x2c5: v2c5(0x14c6) = CONST 
    0x2c8: v2c8(0x1) = CONST 
    0x2ca: v2ca(0xa0) = CONST 
    0x2cc: v2cc(0x2) = CONST 
    0x2ce: v2ce(0x10000000000000000000000000000000000000000) = EXP v2cc(0x2), v2ca(0xa0)
    0x2cf: v2cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ce(0x10000000000000000000000000000000000000000), v2c8(0x1)
    0x2d0: v2d0(0x4) = CONST 
    0x2d2: v2d2 = CALLDATALOAD v2d0(0x4)
    0x2d3: v2d3 = AND v2d2, v2cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d4: v2d4(0x3b4) = CONST 
    0x2d7: JUMP v2d4(0x3b4)

    Begin block 0x3b4
    prev=[0x2c4], succ=[0x3cb, 0x3cf]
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
    prev=[0x3b4], succ=[]
    =================================
    0x3d1: v3d1(0x1) = CONST 
    0x3d3: v3d3(0xa0) = CONST 
    0x3d5: v3d5(0x2) = CONST 
    0x3d7: v3d7(0x10000000000000000000000000000000000000000) = EXP v3d5(0x2), v3d3(0xa0)
    0x3d8: v3d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d7(0x10000000000000000000000000000000000000000), v3d1(0x1)
    0x3d9: v3d9 = AND v3d8(0xffffffffffffffffffffffffffffffffffffffff), v2d3
    0x3da: SELFDESTRUCT v3d9

}

function amountRaisedPhase()() public {
    Begin block 0x2d8
    prev=[], succ=[0x2df, 0x2e3]
    =================================
    0x2d9: v2d9 = CALLVALUE 
    0x2da: v2da = ISZERO v2d9
    0x2db: v2db(0x2e3) = CONST 
    0x2de: JUMPI v2db(0x2e3), v2da

    Begin block 0x2df
    prev=[0x2d8], succ=[]
    =================================
    0x2df: v2df(0x0) = CONST 
    0x2e2: REVERT v2df(0x0), v2df(0x0)

    Begin block 0x2e3
    prev=[0x2d8], succ=[0x3db]
    =================================
    0x2e4: v2e4(0x14e7) = CONST 
    0x2e7: v2e7(0x3db) = CONST 
    0x2ea: JUMP v2e7(0x3db)

    Begin block 0x3db
    prev=[0x2e3], succ=[0x14e7]
    =================================
    0x3dc: v3dc(0x2) = CONST 
    0x3de: v3de = SLOAD v3dc(0x2)
    0x3e0: JUMP v2e4(0x14e7)

    Begin block 0x14e7
    prev=[0x3db], succ=[]
    =================================
    0x14e8: v14e8(0x40) = CONST 
    0x14ea: v14ea = MLOAD v14e8(0x40)
    0x14ed: MSTORE v14ea, v3de
    0x14ee: v14ee(0x20) = CONST 
    0x14f0: v14f0 = ADD v14ee(0x20), v14ea
    0x14f1: v14f1(0x40) = CONST 
    0x14f3: v14f3 = MLOAD v14f1(0x40)
    0x14f6: v14f6 = SUB v14f0, v14f3
    0x14f8: RETURN v14f3, v14f6

}

function safeWithdrawal()() public {
    Begin block 0x2eb
    prev=[], succ=[0x2f2, 0x2f6]
    =================================
    0x2ec: v2ec = CALLVALUE 
    0x2ed: v2ed = ISZERO v2ec
    0x2ee: v2ee(0x2f6) = CONST 
    0x2f1: JUMPI v2ee(0x2f6), v2ed

    Begin block 0x2f2
    prev=[0x2eb], succ=[]
    =================================
    0x2f2: v2f2(0x0) = CONST 
    0x2f5: REVERT v2f2(0x0), v2f2(0x0)

    Begin block 0x2f6
    prev=[0x2eb], succ=[0x1518]
    =================================
    0x2f7: v2f7(0x1518) = CONST 
    0x2fa: v2fa(0x3e1) = CONST 
    0x2fd: CALLPRIVATE v2fa(0x3e1), v2f7(0x1518)

    Begin block 0x1518
    prev=[0x2f6], succ=[]
    =================================
    0x1519: STOP 

}

function 0x2fe(v2fearg0, v2fearg1, v2fearg2) private {
    Begin block 0x2fe
    prev=[], succ=[0x30c, 0x1539]
    =================================
    0x2ff: v2ff(0x0) = CONST 
    0x303: v303 = ADD v2fearg0, v2fearg1
    0x306: v306 = LT v303, v2fearg1
    0x307: v307 = ISZERO v306
    0x308: v308(0x1539) = CONST 
    0x30b: JUMPI v308(0x1539), v307

    Begin block 0x30c
    prev=[0x2fe], succ=[]
    =================================
    0x30c: THROW 

    Begin block 0x1539
    prev=[0x2fe], succ=[]
    =================================
    0x153f: RETURNPRIVATE v2fearg2, v303

}

function 0x314(v314arg0, v314arg1, v314arg2) private {
    Begin block 0x314
    prev=[], succ=[0x321, 0x330]
    =================================
    0x315: v315(0x0) = CONST 
    0x319: v319 = MUL v314arg0, v314arg1
    0x31b: v31b = ISZERO v314arg1
    0x31d: v31d(0x330) = CONST 
    0x320: JUMPI v31d(0x330), v31b

    Begin block 0x321
    prev=[0x314], succ=[0x32c, 0x32d]
    =================================
    0x326: v326 = ISZERO v314arg1
    0x327: v327 = ISZERO v326
    0x328: v328(0x32d) = CONST 
    0x32b: JUMPI v328(0x32d), v327

    Begin block 0x32c
    prev=[0x321], succ=[]
    =================================
    0x32c: THROW 

    Begin block 0x32d
    prev=[0x321], succ=[0x330]
    =================================
    0x32e: v32e = DIV v319, v314arg1
    0x32f: v32f = EQ v32e, v314arg0
    0x99e: v99e(0x330) = CONST 
    0x9be: JUMP v99e(0x330)

    Begin block 0x330
    prev=[0x314, 0x32d], succ=[0x337, 0x155f]
    =================================
    0x330_0x0: v330_0 = PHI v31b, v32f
    0x331: v331 = ISZERO v330_0
    0x332: v332 = ISZERO v331
    0x333: v333(0x155f) = CONST 
    0x336: JUMPI v333(0x155f), v332

    Begin block 0x337
    prev=[0x330], succ=[]
    =================================
    0x337: THROW 

    Begin block 0x155f
    prev=[0x330], succ=[]
    =================================
    0x1565: RETURNPRIVATE v314arg2, v319

}

function 0x3e1(v3e1arg0) private {
    Begin block 0x3e1
    prev=[], succ=[0x3f9, 0x3fd]
    =================================
    0x3e2: v3e2(0x0) = CONST 
    0x3e5: v3e5 = SLOAD v3e2(0x0)
    0x3e6: v3e6 = CALLER 
    0x3e7: v3e7(0x1) = CONST 
    0x3e9: v3e9(0xa0) = CONST 
    0x3eb: v3eb(0x2) = CONST 
    0x3ed: v3ed(0x10000000000000000000000000000000000000000) = EXP v3eb(0x2), v3e9(0xa0)
    0x3ee: v3ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ed(0x10000000000000000000000000000000000000000), v3e7(0x1)
    0x3f1: v3f1 = AND v3ee(0xffffffffffffffffffffffffffffffffffffffff), v3e6
    0x3f3: v3f3 = AND v3e5, v3ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f4: v3f4 = EQ v3f3, v3f1
    0x3f5: v3f5(0x3fd) = CONST 
    0x3f8: JUMPI v3f5(0x3fd), v3f4

    Begin block 0x3f9
    prev=[0x3e1], succ=[]
    =================================
    0x3f9: v3f9(0x0) = CONST 
    0x3fc: REVERT v3f9(0x0), v3f9(0x0)

    Begin block 0x3fd
    prev=[0x3e1], succ=[0x498, 0x49c]
    =================================
    0x3ff: v3ff(0x2) = CONST 
    0x402: v402 = SLOAD v3ff(0x2)
    0x403: v403(0x0) = CONST 
    0x408: SSTORE v3ff(0x2), v403(0x0)
    0x40a: v40a = SLOAD v403(0x0)
    0x40d: v40d(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x42f: v42f(0x1) = CONST 
    0x431: v431(0xa0) = CONST 
    0x433: v433(0x2) = CONST 
    0x435: v435(0x10000000000000000000000000000000000000000) = EXP v433(0x2), v431(0xa0)
    0x436: v436(0xffffffffffffffffffffffffffffffffffffffff) = SUB v435(0x10000000000000000000000000000000000000000), v42f(0x1)
    0x437: v437 = AND v436(0xffffffffffffffffffffffffffffffffffffffff), v40a
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x43e: v43e(0x1) = CONST 
    0x440: v440(0xa0) = CONST 
    0x442: v442(0x2) = CONST 
    0x444: v444(0x10000000000000000000000000000000000000000) = EXP v442(0x2), v440(0xa0)
    0x445: v445(0xffffffffffffffffffffffffffffffffffffffff) = SUB v444(0x10000000000000000000000000000000000000000), v43e(0x1)
    0x448: v448 = AND v437, v445(0xffffffffffffffffffffffffffffffffffffffff)
    0x44a: MSTORE v43d, v448
    0x44b: v44b(0x20) = CONST 
    0x44e: v44e = ADD v43d, v44b(0x20)
    0x452: MSTORE v44e, v402
    0x453: v453(0x1) = ISZERO v403(0x0)
    0x454: v454(0x0) = ISZERO v453(0x1)
    0x455: v455(0x40) = CONST 
    0x459: v459 = ADD v43d, v455(0x40)
    0x45d: MSTORE v459, v454(0x0)
    0x45e: v45e(0x60) = CONST 
    0x462: v462 = ADD v43d, v45e(0x60)
    0x464: v464 = MLOAD v455(0x40)
    0x467: v467 = SUB v462, v464
    0x469: LOG1 v464, v467, v40d(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x46a: v46a(0x0) = CONST 
    0x46c: v46c = SLOAD v46a(0x0)
    0x46d: v46d(0x1) = CONST 
    0x46f: v46f(0xa0) = CONST 
    0x471: v471(0x2) = CONST 
    0x473: v473(0x10000000000000000000000000000000000000000) = EXP v471(0x2), v46f(0xa0)
    0x474: v474(0xffffffffffffffffffffffffffffffffffffffff) = SUB v473(0x10000000000000000000000000000000000000000), v46d(0x1)
    0x475: v475 = AND v474(0xffffffffffffffffffffffffffffffffffffffff), v46c
    0x477: v477 = ISZERO v402
    0x478: v478(0x8fc) = CONST 
    0x47b: v47b = MUL v478(0x8fc), v477
    0x47d: v47d(0x40) = CONST 
    0x47f: v47f = MLOAD v47d(0x40)
    0x480: v480(0x0) = CONST 
    0x482: v482(0x40) = CONST 
    0x484: v484 = MLOAD v482(0x40)
    0x487: v487 = SUB v47f, v484
    0x48c: v48c = CALL v47b, v475, v402, v484, v487, v484, v480(0x0)
    0x492: v492 = ISZERO v48c
    0x493: v493 = ISZERO v492
    0x494: v494(0x49c) = CONST 
    0x497: JUMPI v494(0x49c), v493

    Begin block 0x498
    prev=[0x3fd], succ=[]
    =================================
    0x498: v498(0x0) = CONST 
    0x49b: REVERT v498(0x0), v498(0x0)

    Begin block 0x49c
    prev=[0x3fd], succ=[]
    =================================
    0x49e: RETURNPRIVATE v3e1arg0

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xc3]
    =================================
    0x99: v99(0x1) = CONST 
    0x9b: v9b(0xa0) = CONST 
    0x9d: v9d(0x2) = CONST 
    0x9f: v9f(0x10000000000000000000000000000000000000000) = EXP v9d(0x2), v9b(0xa0)
    0xa0: va0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f(0x10000000000000000000000000000000000000000), v99(0x1)
    0xa1: va1 = CALLER 
    0xa2: va2 = AND va1, va0(0xffffffffffffffffffffffffffffffffffffffff)
    0xa3: va3(0x0) = CONST 
    0xa7: MSTORE va3(0x0), va2
    0xa8: va8(0x5) = CONST 
    0xaa: vaa(0x20) = CONST 
    0xac: MSTORE vaa(0x20), va8(0x5)
    0xad: vad(0x40) = CONST 
    0xb0: vb0 = SHA3 va3(0x0), vad(0x40)
    0xb1: vb1 = SLOAD vb0
    0xb2: vb2 = CALLVALUE 
    0xb4: vb4(0xc3) = CONST 
    0xb9: vb9(0xffffffff) = CONST 
    0xbe: vbe(0x2fe) = CONST 
    0xc1: vc1(0x2fe) = AND vbe(0x2fe), vb9(0xffffffff)
    0xc2: vc2_0 = CALLPRIVATE vc1(0x2fe), vb2, vb1, vb4(0xc3)

    Begin block 0xc3
    prev=[0x98], succ=[0xef]
    =================================
    0xc4: vc4(0x1) = CONST 
    0xc6: vc6(0xa0) = CONST 
    0xc8: vc8(0x2) = CONST 
    0xca: vca(0x10000000000000000000000000000000000000000) = EXP vc8(0x2), vc6(0xa0)
    0xcb: vcb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca(0x10000000000000000000000000000000000000000), vc4(0x1)
    0xcc: vcc = CALLER 
    0xcd: vcd = AND vcc, vcb(0xffffffffffffffffffffffffffffffffffffffff)
    0xce: vce(0x0) = CONST 
    0xd2: MSTORE vce(0x0), vcd
    0xd3: vd3(0x5) = CONST 
    0xd5: vd5(0x20) = CONST 
    0xd7: MSTORE vd5(0x20), vd3(0x5)
    0xd8: vd8(0x40) = CONST 
    0xdb: vdb = SHA3 vce(0x0), vd8(0x40)
    0xdc: SSTORE vdb, vc2_0
    0xdd: vdd(0x1) = CONST 
    0xdf: vdf = SLOAD vdd(0x1)
    0xe0: ve0(0xef) = CONST 
    0xe5: ve5(0xffffffff) = CONST 
    0xea: vea(0x2fe) = CONST 
    0xed: ved(0x2fe) = AND vea(0x2fe), ve5(0xffffffff)
    0xee: vee_0 = CALLPRIVATE ved(0x2fe), vb2, vdf, ve0(0xef)

    Begin block 0xef
    prev=[0xc3], succ=[0x105]
    =================================
    0xf0: vf0(0x1) = CONST 
    0xf2: SSTORE vf0(0x1), vee_0
    0xf3: vf3(0x2) = CONST 
    0xf5: vf5 = SLOAD vf3(0x2)
    0xf6: vf6(0x105) = CONST 
    0xfb: vfb(0xffffffff) = CONST 
    0x100: v100(0x2fe) = CONST 
    0x103: v103(0x2fe) = AND v100(0x2fe), vfb(0xffffffff)
    0x104: v104_0 = CALLPRIVATE v103(0x2fe), vb2, vf5, vf6(0x105)

    Begin block 0x105
    prev=[0xef], succ=[0x138]
    =================================
    0x106: v106(0x2) = CONST 
    0x108: SSTORE v106(0x2), v104_0
    0x109: v109(0x4) = CONST 
    0x10b: v10b = SLOAD v109(0x4)
    0x10c: v10c(0x3) = CONST 
    0x10e: v10e = SLOAD v10c(0x3)
    0x10f: v10f(0x1) = CONST 
    0x111: v111(0xa0) = CONST 
    0x113: v113(0x2) = CONST 
    0x115: v115(0x10000000000000000000000000000000000000000) = EXP v113(0x2), v111(0xa0)
    0x116: v116(0xffffffffffffffffffffffffffffffffffffffff) = SUB v115(0x10000000000000000000000000000000000000000), v10f(0x1)
    0x119: v119 = AND v10b, v116(0xffffffffffffffffffffffffffffffffffffffff)
    0x11b: v11b(0xa9059cbb) = CONST 
    0x121: v121 = CALLER 
    0x123: v123(0x144) = CONST 
    0x127: v127(0x138) = CONST 
    0x12b: v12b(0x2710) = CONST 
    0x12e: v12e(0xffffffff) = CONST 
    0x133: v133(0x314) = CONST 
    0x136: v136(0x314) = AND v133(0x314), v12e(0xffffffff)
    0x137: v137_0 = CALLPRIVATE v136(0x314), v12b(0x2710), vb2, v127(0x138)

    Begin block 0x138
    prev=[0x105], succ=[0x338]
    =================================
    0x13a: v13a(0xffffffff) = CONST 
    0x13f: v13f(0x338) = CONST 
    0x142: v142(0x338) = AND v13f(0x338), v13a(0xffffffff)
    0x143: JUMP v142(0x338)

    Begin block 0x338
    prev=[0x138], succ=[0x345, 0x346]
    =================================
    0x339: v339(0x0) = CONST 
    0x33f: v33f = ISZERO v10e
    0x340: v340 = ISZERO v33f
    0x341: v341(0x346) = CONST 
    0x344: JUMPI v341(0x346), v340

    Begin block 0x345
    prev=[0x338], succ=[]
    =================================
    0x345: THROW 

    Begin block 0x346
    prev=[0x338], succ=[0x144]
    =================================
    0x347: v347 = DIV v137_0, v10e
    0x34e: JUMP v123(0x144)

    Begin block 0x144
    prev=[0x346], succ=[0x19c, 0x1a0]
    =================================
    0x145: v145(0x40) = CONST 
    0x147: v147 = MLOAD v145(0x40)
    0x148: v148(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x166: v166(0xffffffff) = CONST 
    0x16c: v16c = AND v11b(0xa9059cbb), v166(0xffffffff)
    0x16d: v16d = MUL v16c, v148(0x100000000000000000000000000000000000000000000000000000000)
    0x16f: MSTORE v147, v16d
    0x170: v170(0x1) = CONST 
    0x172: v172(0xa0) = CONST 
    0x174: v174(0x2) = CONST 
    0x176: v176(0x10000000000000000000000000000000000000000) = EXP v174(0x2), v172(0xa0)
    0x177: v177(0xffffffffffffffffffffffffffffffffffffffff) = SUB v176(0x10000000000000000000000000000000000000000), v170(0x1)
    0x17a: v17a = AND v121, v177(0xffffffffffffffffffffffffffffffffffffffff)
    0x17b: v17b(0x4) = CONST 
    0x17e: v17e = ADD v147, v17b(0x4)
    0x17f: MSTORE v17e, v17a
    0x180: v180(0x24) = CONST 
    0x183: v183 = ADD v147, v180(0x24)
    0x184: MSTORE v183, v347
    0x185: v185(0x44) = CONST 
    0x187: v187 = ADD v185(0x44), v147
    0x188: v188(0x0) = CONST 
    0x18a: v18a(0x40) = CONST 
    0x18c: v18c = MLOAD v18a(0x40)
    0x18f: v18f = SUB v187, v18c
    0x191: v191(0x0) = CONST 
    0x195: v195 = EXTCODESIZE v119
    0x196: v196 = ISZERO v195
    0x197: v197 = ISZERO v196
    0x198: v198(0x1a0) = CONST 
    0x19b: JUMPI v198(0x1a0), v197

    Begin block 0x19c
    prev=[0x144], succ=[]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: REVERT v19c(0x0), v19c(0x0)

    Begin block 0x1a0
    prev=[0x144], succ=[0x1ad, 0x1b1]
    =================================
    0x1a1: v1a1(0x2c6) = CONST 
    0x1a4: v1a4 = GAS 
    0x1a5: v1a5 = SUB v1a4, v1a1(0x2c6)
    0x1a6: v1a6 = CALL v1a5, v119, v191(0x0), v18c, v18f, v18c, v188(0x0)
    0x1a7: v1a7 = ISZERO v1a6
    0x1a8: v1a8 = ISZERO v1a7
    0x1a9: v1a9(0x1b1) = CONST 
    0x1ac: JUMPI v1a9(0x1b1), v1a8

    Begin block 0x1ad
    prev=[0x1a0], succ=[]
    =================================
    0x1ad: v1ad(0x0) = CONST 
    0x1b0: REVERT v1ad(0x0), v1ad(0x0)

    Begin block 0x1b1
    prev=[0x1a0], succ=[]
    =================================
    0x1b5: v1b5(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x1d6: v1d6 = CALLER 
    0x1d8: v1d8(0x1) = CONST 
    0x1da: v1da(0x40) = CONST 
    0x1dc: v1dc = MLOAD v1da(0x40)
    0x1dd: v1dd(0x1) = CONST 
    0x1df: v1df(0xa0) = CONST 
    0x1e1: v1e1(0x2) = CONST 
    0x1e3: v1e3(0x10000000000000000000000000000000000000000) = EXP v1e1(0x2), v1df(0xa0)
    0x1e4: v1e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e3(0x10000000000000000000000000000000000000000), v1dd(0x1)
    0x1e7: v1e7 = AND v1d6, v1e4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e9: MSTORE v1dc, v1e7
    0x1ea: v1ea(0x20) = CONST 
    0x1ed: v1ed = ADD v1dc, v1ea(0x20)
    0x1f1: MSTORE v1ed, vb2
    0x1f2: v1f2(0x0) = ISZERO v1d8(0x1)
    0x1f3: v1f3(0x1) = ISZERO v1f2(0x0)
    0x1f4: v1f4(0x40) = CONST 
    0x1f8: v1f8 = ADD v1dc, v1f4(0x40)
    0x1fc: MSTORE v1f8, v1f3(0x1)
    0x1fd: v1fd(0x60) = CONST 
    0x201: v201 = ADD v1dc, v1fd(0x60)
    0x203: v203 = MLOAD v1f4(0x40)
    0x206: v206 = SUB v201, v203
    0x208: LOG1 v203, v206, v1b5(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x20a: STOP 

}

