// ---- Gigahorse recovered facts ----
// Contract: b05_contract_180
// Public functions (17):
//   amountRaised()  [0x7b3e5e7b]
//   balanceOf(address)  [0x70a08231]
//   beneficiary()  [0x38af3eed]
//   crowdsaleClosed()  [0xccb07cef]
//   deadline()  [0x29dcb0cf]
//   fallback()  [0x00000000]
//   goalInEthers()  [0x942ac303]
//   goalReached()  [0x7d3d6522]
//   oferta()  [0x2541edcc]
//   recalcFlags()  [0x53c3a57d]
//   recalcTokenPrice()  [0x7102f74d]
//   receiveApproval(address,uint256,address,bytes)  [0x8f4ffcb1]
//   token()  [0xfc0c546a]
//   tokenBalanceOf(address)  [0xe42c08f2]
//   tokenPrice()  [0x7ff9b596]
//   transferGainedEther()  [0xd43948ee]
//   transferRemainingTokens()  [0x63cc4aa2]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x8_0_0]
//   slot 0x8, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x8_1_1]
// Access-guarded functions (1):
//   transferRemainingTokens() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x50460]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x45a60: v45a60(0x50460) = CONST 
    0x45a80: JUMPI v45a60(0x50460), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x50e60]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2541edcc) = CONST 
    0x3c: v3c = EQ v37(0x2541edcc), v35
    0x46460: v46460(0x50e60) = CONST 
    0x46480: JUMPI v46460(0x50e60), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x51860]
    =================================
    0x42: v42(0x29dcb0cf) = CONST 
    0x47: v47 = EQ v42(0x29dcb0cf), v35
    0x46e60: v46e60(0x51860) = CONST 
    0x46e80: JUMPI v46e60(0x51860), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x52260]
    =================================
    0x4d: v4d(0x38af3eed) = CONST 
    0x52: v52 = EQ v4d(0x38af3eed), v35
    0x47860: v47860(0x52260) = CONST 
    0x47880: JUMPI v47860(0x52260), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x52c60]
    =================================
    0x58: v58(0x53c3a57d) = CONST 
    0x5d: v5d = EQ v58(0x53c3a57d), v35
    0x48260: v48260(0x52c60) = CONST 
    0x48280: JUMPI v48260(0x52c60), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x53660]
    =================================
    0x63: v63(0x63cc4aa2) = CONST 
    0x68: v68 = EQ v63(0x63cc4aa2), v35
    0x48c60: v48c60(0x53660) = CONST 
    0x48c80: JUMPI v48c60(0x53660), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x54060]
    =================================
    0x6e: v6e(0x70a08231) = CONST 
    0x73: v73 = EQ v6e(0x70a08231), v35
    0x49660: v49660(0x54060) = CONST 
    0x49680: JUMPI v49660(0x54060), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x54a60]
    =================================
    0x79: v79(0x7102f74d) = CONST 
    0x7e: v7e = EQ v79(0x7102f74d), v35
    0x4a060: v4a060(0x54a60) = CONST 
    0x4a080: JUMPI v4a060(0x54a60), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x55460]
    =================================
    0x84: v84(0x7b3e5e7b) = CONST 
    0x89: v89 = EQ v84(0x7b3e5e7b), v35
    0x4aa60: v4aa60(0x55460) = CONST 
    0x4aa80: JUMPI v4aa60(0x55460), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x55e60]
    =================================
    0x8f: v8f(0x7d3d6522) = CONST 
    0x94: v94 = EQ v8f(0x7d3d6522), v35
    0x4b460: v4b460(0x55e60) = CONST 
    0x4b480: JUMPI v4b460(0x55e60), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x56860]
    =================================
    0x9a: v9a(0x7ff9b596) = CONST 
    0x9f: v9f = EQ v9a(0x7ff9b596), v35
    0x4be60: v4be60(0x56860) = CONST 
    0x4be80: JUMPI v4be60(0x56860), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x57260]
    =================================
    0xa5: va5(0x8f4ffcb1) = CONST 
    0xaa: vaa = EQ va5(0x8f4ffcb1), v35
    0x4c860: v4c860(0x57260) = CONST 
    0x4c880: JUMPI v4c860(0x57260), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x57c60]
    =================================
    0xb0: vb0(0x942ac303) = CONST 
    0xb5: vb5 = EQ vb0(0x942ac303), v35
    0x4d260: v4d260(0x57c60) = CONST 
    0x4d280: JUMPI v4d260(0x57c60), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x58660]
    =================================
    0xbb: vbb(0xccb07cef) = CONST 
    0xc0: vc0 = EQ vbb(0xccb07cef), v35
    0x4dc60: v4dc60(0x58660) = CONST 
    0x4dc80: JUMPI v4dc60(0x58660), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x59060]
    =================================
    0xc6: vc6(0xd43948ee) = CONST 
    0xcb: vcb = EQ vc6(0xd43948ee), v35
    0x4e660: v4e660(0x59060) = CONST 
    0x4e680: JUMPI v4e660(0x59060), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x59a60]
    =================================
    0xd1: vd1(0xe42c08f2) = CONST 
    0xd6: vd6 = EQ vd1(0xe42c08f2), v35
    0x4f060: v4f060(0x59a60) = CONST 
    0x4f080: JUMPI v4f060(0x59a60), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x50460, 0x5a460]
    =================================
    0xdc: vdc(0xfc0c546a) = CONST 
    0xe1: ve1 = EQ vdc(0xfc0c546a), v35
    0x4fa60: v4fa60(0x5a460) = CONST 
    0x4fa80: JUMPI v4fa60(0x5a460), ve1

    Begin block 0x50460
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x50480: v50480(0xe6) = CONST 
    0x504a0: CALLPRIVATE v50480(0xe6)

    Begin block 0x5a460
    prev=[0xdb], succ=[]
    =================================
    0x5a480: v5a480(0x84a) = CONST 
    0x5a4a0: CALLPRIVATE v5a480(0x84a)

    Begin block 0x59a60
    prev=[0xd0], succ=[]
    =================================
    0x59a80: v59a80(0x7fd) = CONST 
    0x59aa0: CALLPRIVATE v59a80(0x7fd)

    Begin block 0x59060
    prev=[0xc5], succ=[]
    =================================
    0x59080: v59080(0x7e8) = CONST 
    0x590a0: CALLPRIVATE v59080(0x7e8)

    Begin block 0x58660
    prev=[0xba], succ=[]
    =================================
    0x58680: v58680(0x7bb) = CONST 
    0x586a0: CALLPRIVATE v58680(0x7bb)

    Begin block 0x57c60
    prev=[0xaf], succ=[]
    =================================
    0x57c80: v57c80(0x792) = CONST 
    0x57ca0: CALLPRIVATE v57c80(0x792)

    Begin block 0x57260
    prev=[0xa4], succ=[]
    =================================
    0x57280: v57280(0x6ee) = CONST 
    0x572a0: CALLPRIVATE v57280(0x6ee)

    Begin block 0x56860
    prev=[0x99], succ=[]
    =================================
    0x56880: v56880(0x6c5) = CONST 
    0x568a0: CALLPRIVATE v56880(0x6c5)

    Begin block 0x55e60
    prev=[0x8e], succ=[]
    =================================
    0x55e80: v55e80(0x698) = CONST 
    0x55ea0: CALLPRIVATE v55e80(0x698)

    Begin block 0x55460
    prev=[0x83], succ=[]
    =================================
    0x55480: v55480(0x66f) = CONST 
    0x554a0: CALLPRIVATE v55480(0x66f)

    Begin block 0x54a60
    prev=[0x78], succ=[]
    =================================
    0x54a80: v54a80(0x65a) = CONST 
    0x54aa0: CALLPRIVATE v54a80(0x65a)

    Begin block 0x54060
    prev=[0x6d], succ=[]
    =================================
    0x54080: v54080(0x60d) = CONST 
    0x540a0: CALLPRIVATE v54080(0x60d)

    Begin block 0x53660
    prev=[0x62], succ=[]
    =================================
    0x53680: v53680(0x5f8) = CONST 
    0x536a0: CALLPRIVATE v53680(0x5f8)

    Begin block 0x52c60
    prev=[0x57], succ=[]
    =================================
    0x52c80: v52c80(0x5e3) = CONST 
    0x52ca0: CALLPRIVATE v52c80(0x5e3)

    Begin block 0x52260
    prev=[0x4c], succ=[]
    =================================
    0x52280: v52280(0x58e) = CONST 
    0x522a0: CALLPRIVATE v52280(0x58e)

    Begin block 0x51860
    prev=[0x41], succ=[]
    =================================
    0x51880: v51880(0x565) = CONST 
    0x518a0: CALLPRIVATE v51880(0x565)

    Begin block 0x50e60
    prev=[0xd], succ=[]
    =================================
    0x50e80: v50e80(0x4d7) = CONST 
    0x50ea0: CALLPRIVATE v50e80(0x4d7)

}

function 0x12fd(v12fdarg0) private {
    Begin block 0x12fd
    prev=[], succ=[0x1314, 0x1318]
    =================================
    0x12fe: v12fe(0x8) = CONST 
    0x1300: v1300(0x1) = CONST 
    0x1303: v1303 = SLOAD v12fe(0x8)
    0x1305: v1305(0x100) = CONST 
    0x1308: v1308(0x100) = EXP v1305(0x100), v1300(0x1)
    0x130a: v130a = DIV v1303, v1308(0x100)
    0x130b: v130b(0xff) = CONST 
    0x130d: v130d = AND v130b(0xff), v130a
    0x130e: v130e = ISZERO v130d
    0x130f: v130f = ISZERO v130e
    0x1310: v1310(0x1318) = CONST 
    0x1313: JUMPI v1310(0x1318), v130f

    Begin block 0x1314
    prev=[0x12fd], succ=[]
    =================================
    0x1314: v1314(0x0) = CONST 
    0x1317: REVERT v1314(0x0), v1314(0x0)

    Begin block 0x1318
    prev=[0x12fd], succ=[0x136f, 0x1373]
    =================================
    0x1319: v1319(0x0) = CONST 
    0x131d: v131d = SLOAD v1319(0x0)
    0x131f: v131f(0x100) = CONST 
    0x1322: v1322(0x1) = EXP v131f(0x100), v1319(0x0)
    0x1324: v1324 = DIV v131d, v1322(0x1)
    0x1325: v1325(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x133a: v133a = AND v1325(0xffffffffffffffffffffffffffffffffffffffff), v1324
    0x133b: v133b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1350: v1350 = AND v133b(0xffffffffffffffffffffffffffffffffffffffff), v133a
    0x1351: v1351 = CALLER 
    0x1352: v1352(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1367: v1367 = AND v1352(0xffffffffffffffffffffffffffffffffffffffff), v1351
    0x1368: v1368 = EQ v1367, v1350
    0x1369: v1369 = ISZERO v1368
    0x136a: v136a = ISZERO v1369
    0x136b: v136b(0x1373) = CONST 
    0x136e: JUMPI v136b(0x1373), v136a

    Begin block 0x136f
    prev=[0x1318], succ=[]
    =================================
    0x136f: v136f(0x0) = CONST 
    0x1372: REVERT v136f(0x0), v136f(0x0)

    Begin block 0x1373
    prev=[0x1318], succ=[0x13e6, 0x1ce79]
    =================================
    0x1374: v1374(0x0) = CONST 
    0x1378: v1378 = SLOAD v1374(0x0)
    0x137a: v137a(0x100) = CONST 
    0x137d: v137d(0x1) = EXP v137a(0x100), v1374(0x0)
    0x137f: v137f = DIV v1378, v137d(0x1)
    0x1380: v1380(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1395: v1395 = AND v1380(0xffffffffffffffffffffffffffffffffffffffff), v137f
    0x1396: v1396(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ab: v13ab = AND v1396(0xffffffffffffffffffffffffffffffffffffffff), v1395
    0x13ac: v13ac(0x8fc) = CONST 
    0x13af: v13af = ADDRESS 
    0x13b0: v13b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c5: v13c5 = AND v13b0(0xffffffffffffffffffffffffffffffffffffffff), v13af
    0x13c6: v13c6 = BALANCE v13c5
    0x13c9: v13c9 = ISZERO v13c6
    0x13ca: v13ca = MUL v13c9, v13ac(0x8fc)
    0x13cc: v13cc(0x40) = CONST 
    0x13ce: v13ce = MLOAD v13cc(0x40)
    0x13cf: v13cf(0x0) = CONST 
    0x13d1: v13d1(0x40) = CONST 
    0x13d3: v13d3 = MLOAD v13d1(0x40)
    0x13d6: v13d6 = SUB v13ce, v13d3
    0x13db: v13db = CALL v13ca, v13ab, v13c6, v13d3, v13d6, v13d3, v13cf(0x0)
    0x13e1: v13e1 = ISZERO v13db
    0x13e2: v13e2(0x1ce79) = CONST 
    0x13e5: JUMPI v13e2(0x1ce79), v13e1

    Begin block 0x13e6
    prev=[0x1373], succ=[0x22cdb]
    =================================
    0x13e6: v13e6(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x1407: v1407(0x0) = CONST 
    0x140b: v140b = SLOAD v1407(0x0)
    0x140d: v140d(0x100) = CONST 
    0x1410: v1410(0x1) = EXP v140d(0x100), v1407(0x0)
    0x1412: v1412 = DIV v140b, v1410(0x1)
    0x1413: v1413(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1428: v1428 = AND v1413(0xffffffffffffffffffffffffffffffffffffffff), v1412
    0x1429: v1429 = ADDRESS 
    0x142a: v142a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x143f: v143f = AND v142a(0xffffffffffffffffffffffffffffffffffffffff), v1429
    0x1440: v1440 = BALANCE v143f
    0x1441: v1441(0x0) = CONST 
    0x1443: v1443(0x40) = CONST 
    0x1445: v1445 = MLOAD v1443(0x40)
    0x1448: v1448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145d: v145d = AND v1448(0xffffffffffffffffffffffffffffffffffffffff), v1428
    0x145e: v145e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1473: v1473 = AND v145e(0xffffffffffffffffffffffffffffffffffffffff), v145d
    0x1475: MSTORE v1445, v1473
    0x1476: v1476(0x20) = CONST 
    0x1478: v1478 = ADD v1476(0x20), v1445
    0x147b: MSTORE v1478, v1440
    0x147c: v147c(0x20) = CONST 
    0x147e: v147e = ADD v147c(0x20), v1478
    0x1480: v1480(0x1) = ISZERO v1441(0x0)
    0x1481: v1481(0x0) = ISZERO v1480(0x1)
    0x1482: v1482(0x1) = ISZERO v1481(0x0)
    0x1483: v1483(0x0) = ISZERO v1482(0x1)
    0x1485: MSTORE v147e, v1483(0x0)
    0x1486: v1486(0x20) = CONST 
    0x1488: v1488 = ADD v1486(0x20), v147e
    0x148e: v148e(0x40) = CONST 
    0x1490: v1490 = MLOAD v148e(0x40)
    0x1493: v1493 = SUB v1488, v1490
    0x1495: LOG1 v1490, v1493, v13e6(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0xb7ec: vb7ec(0x22cdb) = CONST 
    0xb80c: JUMP vb7ec(0x22cdb)

    Begin block 0x22cdb
    prev=[0x13e6], succ=[]
    =================================
    0x22cdc: RETURNPRIVATE v12fdarg0

    Begin block 0x1ce79
    prev=[0x1373], succ=[]
    =================================
    0x1ce7a: RETURNPRIVATE v12fdarg0

}

function oferta()() public {
    Begin block 0x4d7
    prev=[], succ=[0x4de, 0x4e2]
    =================================
    0x4d8: v4d8 = CALLVALUE 
    0x4d9: v4d9 = ISZERO v4d8
    0x4da: v4da(0x4e2) = CONST 
    0x4dd: JUMPI v4da(0x4e2), v4d9

    Begin block 0x4de
    prev=[0x4d7], succ=[]
    =================================
    0x4de: v4de(0x0) = CONST 
    0x4e1: REVERT v4de(0x0), v4de(0x0)

    Begin block 0x4e2
    prev=[0x4d7], succ=[0xa32]
    =================================
    0x4e3: v4e3(0x4ea) = CONST 
    0x4e6: v4e6(0xa32) = CONST 
    0x4e9: JUMP v4e6(0xa32)

    Begin block 0xa32
    prev=[0x4e2], succ=[0x4ea]
    =================================
    0xa33: va33(0xb20) = CONST 
    0xa36: va36(0x40) = CONST 
    0xa38: va38 = MLOAD va36(0x40)
    0xa3b: va3b = ADD va38, va33(0xb20)
    0xa3c: va3c(0x40) = CONST 
    0xa3e: MSTORE va3c(0x40), va3b
    0xa40: va40(0xae5) = CONST 
    0xa44: MSTORE va38, va40(0xae5)
    0xa45: va45(0x20) = CONST 
    0xa47: va47 = ADD va45(0x20), va38
    0xa48: va48(0x14d7) = CONST 
    0xa4b: va4b(0xae5) = CONST 
    0xa4f: CODECOPY va47, va48(0x14d7), va4b(0xae5)
    0xa51: JUMP v4e3(0x4ea)

    Begin block 0x4ea
    prev=[0xa32], succ=[0x50f]
    =================================
    0x4eb: v4eb(0x40) = CONST 
    0x4ed: v4ed = MLOAD v4eb(0x40)
    0x4f0: v4f0(0x20) = CONST 
    0x4f2: v4f2 = ADD v4f0(0x20), v4ed
    0x4f5: v4f5 = SUB v4f2, v4ed
    0x4f7: MSTORE v4ed, v4f5
    0x4fb: v4fb = MLOAD va38
    0x4fd: MSTORE v4f2, v4fb
    0x4fe: v4fe(0x20) = CONST 
    0x500: v500 = ADD v4fe(0x20), v4f2
    0x504: v504 = MLOAD va38
    0x506: v506(0x20) = CONST 
    0x508: v508 = ADD v506(0x20), va38
    0x50d: v50d(0x0) = CONST 
    0x3fec: v3fec(0x50f) = CONST 
    0x400c: JUMP v3fec(0x50f)

    Begin block 0x50f
    prev=[0x4ea, 0x518], succ=[0x518, 0x52a]
    =================================
    0x50f_0x0: v50f_0 = PHI v50d(0x0), v523
    0x512: v512 = LT v50f_0, v504
    0x513: v513 = ISZERO v512
    0x514: v514(0x52a) = CONST 
    0x517: JUMPI v514(0x52a), v513

    Begin block 0x518
    prev=[0x50f], succ=[0x50f]
    =================================
    0x518_0x0: v518_0 = PHI v50d(0x0), v523
    0x51a: v51a = ADD v508, v518_0
    0x51b: v51b = MLOAD v51a
    0x51e: v51e = ADD v500, v518_0
    0x51f: MSTORE v51e, v51b
    0x520: v520(0x20) = CONST 
    0x523: v523 = ADD v518_0, v520(0x20)
    0x526: v526(0x50f) = CONST 
    0x529: JUMP v526(0x50f)

    Begin block 0x52a
    prev=[0x50f], succ=[0x53e, 0x557]
    =================================
    0x533: v533 = ADD v504, v500
    0x535: v535(0x1f) = CONST 
    0x537: v537 = AND v535(0x1f), v504
    0x539: v539 = ISZERO v537
    0x53a: v53a(0x557) = CONST 
    0x53d: JUMPI v53a(0x557), v539

    Begin block 0x53e
    prev=[0x52a], succ=[0x557]
    =================================
    0x540: v540 = SUB v533, v537
    0x542: v542 = MLOAD v540
    0x543: v543(0x1) = CONST 
    0x546: v546(0x20) = CONST 
    0x548: v548 = SUB v546(0x20), v537
    0x549: v549(0x100) = CONST 
    0x54c: v54c = EXP v549(0x100), v548
    0x54d: v54d = SUB v54c, v543(0x1)
    0x54e: v54e = NOT v54d
    0x54f: v54f = AND v54e, v542
    0x551: MSTORE v540, v54f
    0x552: v552(0x20) = CONST 
    0x554: v554 = ADD v552(0x20), v540
    0x49ec: v49ec(0x557) = CONST 
    0x4a0c: JUMP v49ec(0x557)

    Begin block 0x557
    prev=[0x52a, 0x53e], succ=[]
    =================================
    0x557_0x1: v557_1 = PHI v533, v554
    0x55d: v55d(0x40) = CONST 
    0x55f: v55f = MLOAD v55d(0x40)
    0x562: v562 = SUB v557_1, v55f
    0x564: RETURN v55f, v562

}

function deadline()() public {
    Begin block 0x565
    prev=[], succ=[0x56c, 0x570]
    =================================
    0x566: v566 = CALLVALUE 
    0x567: v567 = ISZERO v566
    0x568: v568(0x570) = CONST 
    0x56b: JUMPI v568(0x570), v567

    Begin block 0x56c
    prev=[0x565], succ=[]
    =================================
    0x56c: v56c(0x0) = CONST 
    0x56f: REVERT v56c(0x0), v56c(0x0)

    Begin block 0x570
    prev=[0x565], succ=[0xa52]
    =================================
    0x571: v571(0x578) = CONST 
    0x574: v574(0xa52) = CONST 
    0x577: JUMP v574(0xa52)

    Begin block 0xa52
    prev=[0x570], succ=[0x578]
    =================================
    0xa53: va53(0x3) = CONST 
    0xa55: va55 = SLOAD va53(0x3)
    0xa57: JUMP v571(0x578)

    Begin block 0x578
    prev=[0xa52], succ=[]
    =================================
    0x579: v579(0x40) = CONST 
    0x57b: v57b = MLOAD v579(0x40)
    0x57f: MSTORE v57b, va55
    0x580: v580(0x20) = CONST 
    0x582: v582 = ADD v580(0x20), v57b
    0x586: v586(0x40) = CONST 
    0x588: v588 = MLOAD v586(0x40)
    0x58b: v58b = SUB v582, v588
    0x58d: RETURN v588, v58b

}

function beneficiary()() public {
    Begin block 0x58e
    prev=[], succ=[0x595, 0x599]
    =================================
    0x58f: v58f = CALLVALUE 
    0x590: v590 = ISZERO v58f
    0x591: v591(0x599) = CONST 
    0x594: JUMPI v591(0x599), v590

    Begin block 0x595
    prev=[0x58e], succ=[]
    =================================
    0x595: v595(0x0) = CONST 
    0x598: REVERT v595(0x0), v595(0x0)

    Begin block 0x599
    prev=[0x58e], succ=[0xa58]
    =================================
    0x59a: v59a(0x5a1) = CONST 
    0x59d: v59d(0xa58) = CONST 
    0x5a0: JUMP v59d(0xa58)

    Begin block 0xa58
    prev=[0x599], succ=[0x5a1]
    =================================
    0xa59: va59(0x0) = CONST 
    0xa5d: va5d = SLOAD va59(0x0)
    0xa5f: va5f(0x100) = CONST 
    0xa62: va62(0x1) = EXP va5f(0x100), va59(0x0)
    0xa64: va64 = DIV va5d, va62(0x1)
    0xa65: va65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7a: va7a = AND va65(0xffffffffffffffffffffffffffffffffffffffff), va64
    0xa7c: JUMP v59a(0x5a1)

    Begin block 0x5a1
    prev=[0xa58], succ=[]
    =================================
    0x5a2: v5a2(0x40) = CONST 
    0x5a4: v5a4 = MLOAD v5a2(0x40)
    0x5a7: v5a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5bc: v5bc = AND v5a7(0xffffffffffffffffffffffffffffffffffffffff), va7a
    0x5bd: v5bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d2: v5d2 = AND v5bd(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x5d4: MSTORE v5a4, v5d2
    0x5d5: v5d5(0x20) = CONST 
    0x5d7: v5d7 = ADD v5d5(0x20), v5a4
    0x5db: v5db(0x40) = CONST 
    0x5dd: v5dd = MLOAD v5db(0x40)
    0x5e0: v5e0 = SUB v5d7, v5dd
    0x5e2: RETURN v5dd, v5e0

}

function recalcFlags()() public {
    Begin block 0x5e3
    prev=[], succ=[0x5ea, 0x5ee]
    =================================
    0x5e4: v5e4 = CALLVALUE 
    0x5e5: v5e5 = ISZERO v5e4
    0x5e6: v5e6(0x5ee) = CONST 
    0x5e9: JUMPI v5e6(0x5ee), v5e5

    Begin block 0x5ea
    prev=[0x5e3], succ=[]
    =================================
    0x5ea: v5ea(0x0) = CONST 
    0x5ed: REVERT v5ea(0x0), v5ea(0x0)

    Begin block 0x5ee
    prev=[0x5e3], succ=[0x5f6]
    =================================
    0x5ef: v5ef(0x5f6) = CONST 
    0x5f2: v5f2(0xa7d) = CONST 
    0x5f5: CALLPRIVATE v5f2(0xa7d), v5ef(0x5f6)

    Begin block 0x5f6
    prev=[0x5ee], succ=[]
    =================================
    0x5f7: STOP 

}

function transferRemainingTokens()() public {
    Begin block 0x5f8
    prev=[], succ=[0x5ff, 0x603]
    =================================
    0x5f9: v5f9 = CALLVALUE 
    0x5fa: v5fa = ISZERO v5f9
    0x5fb: v5fb(0x603) = CONST 
    0x5fe: JUMPI v5fb(0x603), v5fa

    Begin block 0x5ff
    prev=[0x5f8], succ=[]
    =================================
    0x5ff: v5ff(0x0) = CONST 
    0x602: REVERT v5ff(0x0), v5ff(0x0)

    Begin block 0x603
    prev=[0x5f8], succ=[0xbba]
    =================================
    0x604: v604(0x60b) = CONST 
    0x607: v607(0xbba) = CONST 
    0x60a: JUMP v607(0xbba)

    Begin block 0xbba
    prev=[0x603], succ=[0xbd1, 0xbd5]
    =================================
    0xbbb: vbbb(0x8) = CONST 
    0xbbd: vbbd(0x0) = CONST 
    0xbc0: vbc0 = SLOAD vbbb(0x8)
    0xbc2: vbc2(0x100) = CONST 
    0xbc5: vbc5(0x1) = EXP vbc2(0x100), vbbd(0x0)
    0xbc7: vbc7 = DIV vbc0, vbc5(0x1)
    0xbc8: vbc8(0xff) = CONST 
    0xbca: vbca = AND vbc8(0xff), vbc7
    0xbcb: vbcb = ISZERO vbca
    0xbcc: vbcc = ISZERO vbcb
    0xbcd: vbcd(0xbd5) = CONST 
    0xbd0: JUMPI vbcd(0xbd5), vbcc

    Begin block 0xbd1
    prev=[0xbba], succ=[]
    =================================
    0xbd1: vbd1(0x0) = CONST 
    0xbd4: REVERT vbd1(0x0), vbd1(0x0)

    Begin block 0xbd5
    prev=[0xbba], succ=[0xc2c, 0xc30]
    =================================
    0xbd6: vbd6(0x0) = CONST 
    0xbda: vbda = SLOAD vbd6(0x0)
    0xbdc: vbdc(0x100) = CONST 
    0xbdf: vbdf(0x1) = EXP vbdc(0x100), vbd6(0x0)
    0xbe1: vbe1 = DIV vbda, vbdf(0x1)
    0xbe2: vbe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf7: vbf7 = AND vbe2(0xffffffffffffffffffffffffffffffffffffffff), vbe1
    0xbf8: vbf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0d: vc0d = AND vbf8(0xffffffffffffffffffffffffffffffffffffffff), vbf7
    0xc0e: vc0e = CALLER 
    0xc0f: vc0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc24: vc24 = AND vc0f(0xffffffffffffffffffffffffffffffffffffffff), vc0e
    0xc25: vc25 = EQ vc24, vc0d
    0xc26: vc26 = ISZERO vc25
    0xc27: vc27 = ISZERO vc26
    0xc28: vc28(0xc30) = CONST 
    0xc2b: JUMPI vc28(0xc30), vc27

    Begin block 0xc2c
    prev=[0xbd5], succ=[]
    =================================
    0xc2c: vc2c(0x0) = CONST 
    0xc2f: REVERT vc2c(0x0), vc2c(0x0)

    Begin block 0xc30
    prev=[0xbd5], succ=[0xd51, 0xd55]
    =================================
    0xc31: vc31(0x1) = CONST 
    0xc33: vc33(0x0) = CONST 
    0xc36: vc36 = SLOAD vc31(0x1)
    0xc38: vc38(0x100) = CONST 
    0xc3b: vc3b(0x1) = EXP vc38(0x100), vc33(0x0)
    0xc3d: vc3d = DIV vc36, vc3b(0x1)
    0xc3e: vc3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc53: vc53 = AND vc3e(0xffffffffffffffffffffffffffffffffffffffff), vc3d
    0xc54: vc54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc69: vc69 = AND vc54(0xffffffffffffffffffffffffffffffffffffffff), vc53
    0xc6a: vc6a(0xa9059cbb) = CONST 
    0xc6f: vc6f(0x0) = CONST 
    0xc73: vc73 = SLOAD vc6f(0x0)
    0xc75: vc75(0x100) = CONST 
    0xc78: vc78(0x1) = EXP vc75(0x100), vc6f(0x0)
    0xc7a: vc7a = DIV vc73, vc78(0x1)
    0xc7b: vc7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc90: vc90 = AND vc7b(0xffffffffffffffffffffffffffffffffffffffff), vc7a
    0xc91: vc91(0x1) = CONST 
    0xc93: vc93(0x0) = CONST 
    0xc96: vc96 = SLOAD vc91(0x1)
    0xc98: vc98(0x100) = CONST 
    0xc9b: vc9b(0x1) = EXP vc98(0x100), vc93(0x0)
    0xc9d: vc9d = DIV vc96, vc9b(0x1)
    0xc9e: vc9e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb3: vcb3 = AND vc9e(0xffffffffffffffffffffffffffffffffffffffff), vc9d
    0xcb4: vcb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc9: vcc9 = AND vcb4(0xffffffffffffffffffffffffffffffffffffffff), vcb3
    0xcca: vcca(0x70a08231) = CONST 
    0xccf: vccf = ADDRESS 
    0xcd0: vcd0(0x0) = CONST 
    0xcd2: vcd2(0x40) = CONST 
    0xcd4: vcd4 = MLOAD vcd2(0x40)
    0xcd5: vcd5(0x20) = CONST 
    0xcd7: vcd7 = ADD vcd5(0x20), vcd4
    0xcd8: MSTORE vcd7, vcd0(0x0)
    0xcd9: vcd9(0x40) = CONST 
    0xcdb: vcdb = MLOAD vcd9(0x40)
    0xcdd: vcdd(0xffffffff) = CONST 
    0xce2: vce2(0x70a08231) = AND vcdd(0xffffffff), vcca(0x70a08231)
    0xce3: vce3(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xd01: vd01(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vce3(0x100000000000000000000000000000000000000000000000000000000), vce2(0x70a08231)
    0xd03: MSTORE vcdb, vd01(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xd04: vd04(0x4) = CONST 
    0xd06: vd06 = ADD vd04(0x4), vcdb
    0xd09: vd09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1e: vd1e = AND vd09(0xffffffffffffffffffffffffffffffffffffffff), vccf
    0xd1f: vd1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd34: vd34 = AND vd1f(0xffffffffffffffffffffffffffffffffffffffff), vd1e
    0xd36: MSTORE vd06, vd34
    0xd37: vd37(0x20) = CONST 
    0xd39: vd39 = ADD vd37(0x20), vd06
    0xd3d: vd3d(0x20) = CONST 
    0xd3f: vd3f(0x40) = CONST 
    0xd41: vd41 = MLOAD vd3f(0x40)
    0xd44: vd44 = SUB vd39, vd41
    0xd46: vd46(0x0) = CONST 
    0xd4a: vd4a = EXTCODESIZE vcc9
    0xd4b: vd4b = ISZERO vd4a
    0xd4c: vd4c = ISZERO vd4b
    0xd4d: vd4d(0xd55) = CONST 
    0xd50: JUMPI vd4d(0xd55), vd4c

    Begin block 0xd51
    prev=[0xc30], succ=[]
    =================================
    0xd51: vd51(0x0) = CONST 
    0xd54: REVERT vd51(0x0), vd51(0x0)

    Begin block 0xd55
    prev=[0xc30], succ=[0xd62, 0xd66]
    =================================
    0xd56: vd56(0x2c6) = CONST 
    0xd59: vd59 = GAS 
    0xd5a: vd5a = SUB vd59, vd56(0x2c6)
    0xd5b: vd5b = CALL vd5a, vcc9, vd46(0x0), vd41, vd44, vd41, vd3d(0x20)
    0xd5c: vd5c = ISZERO vd5b
    0xd5d: vd5d = ISZERO vd5c
    0xd5e: vd5e(0xd66) = CONST 
    0xd61: JUMPI vd5e(0xd66), vd5d

    Begin block 0xd62
    prev=[0xd55], succ=[]
    =================================
    0xd62: vd62(0x0) = CONST 
    0xd65: REVERT vd62(0x0), vd62(0x0)

    Begin block 0xd66
    prev=[0xd55], succ=[0xdf9, 0xdfd]
    =================================
    0xd6a: vd6a(0x40) = CONST 
    0xd6c: vd6c = MLOAD vd6a(0x40)
    0xd6e: vd6e = MLOAD vd6c
    0xd71: vd71(0x0) = CONST 
    0xd73: vd73(0x40) = CONST 
    0xd75: vd75 = MLOAD vd73(0x40)
    0xd76: vd76(0x20) = CONST 
    0xd78: vd78 = ADD vd76(0x20), vd75
    0xd79: MSTORE vd78, vd71(0x0)
    0xd7a: vd7a(0x40) = CONST 
    0xd7c: vd7c = MLOAD vd7a(0x40)
    0xd7e: vd7e(0xffffffff) = CONST 
    0xd83: vd83 = AND vd7e(0xffffffff), vc6a(0xa9059cbb)
    0xd84: vd84(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xda2: vda2 = MUL vd84(0x100000000000000000000000000000000000000000000000000000000), vd83
    0xda4: MSTORE vd7c, vda2
    0xda5: vda5(0x4) = CONST 
    0xda7: vda7 = ADD vda5(0x4), vd7c
    0xdaa: vdaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbf: vdbf = AND vdaa(0xffffffffffffffffffffffffffffffffffffffff), vc90
    0xdc0: vdc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd5: vdd5 = AND vdc0(0xffffffffffffffffffffffffffffffffffffffff), vdbf
    0xdd7: MSTORE vda7, vdd5
    0xdd8: vdd8(0x20) = CONST 
    0xdda: vdda = ADD vdd8(0x20), vda7
    0xddd: MSTORE vdda, vd6e
    0xdde: vdde(0x20) = CONST 
    0xde0: vde0 = ADD vdde(0x20), vdda
    0xde5: vde5(0x20) = CONST 
    0xde7: vde7(0x40) = CONST 
    0xde9: vde9 = MLOAD vde7(0x40)
    0xdec: vdec = SUB vde0, vde9
    0xdee: vdee(0x0) = CONST 
    0xdf2: vdf2 = EXTCODESIZE vc69
    0xdf3: vdf3 = ISZERO vdf2
    0xdf4: vdf4 = ISZERO vdf3
    0xdf5: vdf5(0xdfd) = CONST 
    0xdf8: JUMPI vdf5(0xdfd), vdf4

    Begin block 0xdf9
    prev=[0xd66], succ=[]
    =================================
    0xdf9: vdf9(0x0) = CONST 
    0xdfc: REVERT vdf9(0x0), vdf9(0x0)

    Begin block 0xdfd
    prev=[0xd66], succ=[0xe0a, 0xe0e]
    =================================
    0xdfe: vdfe(0x2c6) = CONST 
    0xe01: ve01 = GAS 
    0xe02: ve02 = SUB ve01, vdfe(0x2c6)
    0xe03: ve03 = CALL ve02, vc69, vdee(0x0), vde9, vdec, vde9, vde5(0x20)
    0xe04: ve04 = ISZERO ve03
    0xe05: ve05 = ISZERO ve04
    0xe06: ve06(0xe0e) = CONST 
    0xe09: JUMPI ve06(0xe0e), ve05

    Begin block 0xe0a
    prev=[0xdfd], succ=[]
    =================================
    0xe0a: ve0a(0x0) = CONST 
    0xe0d: REVERT ve0a(0x0), ve0a(0x0)

    Begin block 0xe0e
    prev=[0xdfd], succ=[0x60b]
    =================================
    0xe12: ve12(0x40) = CONST 
    0xe14: ve14 = MLOAD ve12(0x40)
    0xe16: ve16 = MLOAD ve14
    0xe1a: JUMP v604(0x60b)

    Begin block 0x60b
    prev=[0xe0e], succ=[]
    =================================
    0x60c: STOP 

}

function balanceOf(address)() public {
    Begin block 0x60d
    prev=[], succ=[0x614, 0x618]
    =================================
    0x60e: v60e = CALLVALUE 
    0x60f: v60f = ISZERO v60e
    0x610: v610(0x618) = CONST 
    0x613: JUMPI v610(0x618), v60f

    Begin block 0x614
    prev=[0x60d], succ=[]
    =================================
    0x614: v614(0x0) = CONST 
    0x617: REVERT v614(0x0), v614(0x0)

    Begin block 0x618
    prev=[0x60d], succ=[0xe1b]
    =================================
    0x619: v619(0x644) = CONST 
    0x61c: v61c(0x4) = CONST 
    0x620: v620 = CALLDATALOAD v61c(0x4)
    0x621: v621(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x636: v636 = AND v621(0xffffffffffffffffffffffffffffffffffffffff), v620
    0x638: v638(0x20) = CONST 
    0x63a: v63a(0x24) = ADD v638(0x20), v61c(0x4)
    0x640: v640(0xe1b) = CONST 
    0x643: JUMP v640(0xe1b)

    Begin block 0xe1b
    prev=[0x618], succ=[0x644]
    =================================
    0xe1c: ve1c(0x6) = CONST 
    0xe1e: ve1e(0x20) = CONST 
    0xe20: MSTORE ve1e(0x20), ve1c(0x6)
    0xe22: ve22(0x0) = CONST 
    0xe24: MSTORE ve22(0x0), v636
    0xe25: ve25(0x40) = CONST 
    0xe27: ve27(0x0) = CONST 
    0xe29: ve29 = SHA3 ve27(0x0), ve25(0x40)
    0xe2a: ve2a(0x0) = CONST 
    0xe30: ve30 = SLOAD ve29
    0xe32: JUMP v619(0x644)

    Begin block 0x644
    prev=[0xe1b], succ=[]
    =================================
    0x645: v645(0x40) = CONST 
    0x647: v647 = MLOAD v645(0x40)
    0x64b: MSTORE v647, ve30
    0x64c: v64c(0x20) = CONST 
    0x64e: v64e = ADD v64c(0x20), v647
    0x652: v652(0x40) = CONST 
    0x654: v654 = MLOAD v652(0x40)
    0x657: v657 = SUB v64e, v654
    0x659: RETURN v654, v657

}

function recalcTokenPrice()() public {
    Begin block 0x65a
    prev=[], succ=[0x661, 0x665]
    =================================
    0x65b: v65b = CALLVALUE 
    0x65c: v65c = ISZERO v65b
    0x65d: v65d(0x665) = CONST 
    0x660: JUMPI v65d(0x665), v65c

    Begin block 0x661
    prev=[0x65a], succ=[]
    =================================
    0x661: v661(0x0) = CONST 
    0x664: REVERT v661(0x0), v661(0x0)

    Begin block 0x665
    prev=[0x65a], succ=[0x66d]
    =================================
    0x666: v666(0x66d) = CONST 
    0x669: v669(0x90b) = CONST 
    0x66c: CALLPRIVATE v669(0x90b), v666(0x66d)

    Begin block 0x66d
    prev=[0x665], succ=[]
    =================================
    0x66e: STOP 

}

function amountRaised()() public {
    Begin block 0x66f
    prev=[], succ=[0x676, 0x67a]
    =================================
    0x670: v670 = CALLVALUE 
    0x671: v671 = ISZERO v670
    0x672: v672(0x67a) = CONST 
    0x675: JUMPI v672(0x67a), v671

    Begin block 0x676
    prev=[0x66f], succ=[]
    =================================
    0x676: v676(0x0) = CONST 
    0x679: REVERT v676(0x0), v676(0x0)

    Begin block 0x67a
    prev=[0x66f], succ=[0xe33]
    =================================
    0x67b: v67b(0x682) = CONST 
    0x67e: v67e(0xe33) = CONST 
    0x681: JUMP v67e(0xe33)

    Begin block 0xe33
    prev=[0x67a], succ=[0x682]
    =================================
    0xe34: ve34(0x5) = CONST 
    0xe36: ve36 = SLOAD ve34(0x5)
    0xe38: JUMP v67b(0x682)

    Begin block 0x682
    prev=[0xe33], succ=[]
    =================================
    0x683: v683(0x40) = CONST 
    0x685: v685 = MLOAD v683(0x40)
    0x689: MSTORE v685, ve36
    0x68a: v68a(0x20) = CONST 
    0x68c: v68c = ADD v68a(0x20), v685
    0x690: v690(0x40) = CONST 
    0x692: v692 = MLOAD v690(0x40)
    0x695: v695 = SUB v68c, v692
    0x697: RETURN v692, v695

}

function goalReached()() public {
    Begin block 0x698
    prev=[], succ=[0x69f, 0x6a3]
    =================================
    0x699: v699 = CALLVALUE 
    0x69a: v69a = ISZERO v699
    0x69b: v69b(0x6a3) = CONST 
    0x69e: JUMPI v69b(0x6a3), v69a

    Begin block 0x69f
    prev=[0x698], succ=[]
    =================================
    0x69f: v69f(0x0) = CONST 
    0x6a2: REVERT v69f(0x0), v69f(0x0)

    Begin block 0x6a3
    prev=[0x698], succ=[0xe39]
    =================================
    0x6a4: v6a4(0x6ab) = CONST 
    0x6a7: v6a7(0xe39) = CONST 
    0x6aa: JUMP v6a7(0xe39)

    Begin block 0xe39
    prev=[0x6a3], succ=[0x6ab]
    =================================
    0xe3a: ve3a(0x8) = CONST 
    0xe3c: ve3c(0x1) = CONST 
    0xe3f: ve3f = SLOAD ve3a(0x8)
    0xe41: ve41(0x100) = CONST 
    0xe44: ve44(0x100) = EXP ve41(0x100), ve3c(0x1)
    0xe46: ve46 = DIV ve3f, ve44(0x100)
    0xe47: ve47(0xff) = CONST 
    0xe49: ve49 = AND ve47(0xff), ve46
    0xe4b: JUMP v6a4(0x6ab)

    Begin block 0x6ab
    prev=[0xe39], succ=[]
    =================================
    0x6ac: v6ac(0x40) = CONST 
    0x6ae: v6ae = MLOAD v6ac(0x40)
    0x6b1: v6b1 = ISZERO ve49
    0x6b2: v6b2 = ISZERO v6b1
    0x6b3: v6b3 = ISZERO v6b2
    0x6b4: v6b4 = ISZERO v6b3
    0x6b6: MSTORE v6ae, v6b4
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9 = ADD v6b7(0x20), v6ae
    0x6bd: v6bd(0x40) = CONST 
    0x6bf: v6bf = MLOAD v6bd(0x40)
    0x6c2: v6c2 = SUB v6b9, v6bf
    0x6c4: RETURN v6bf, v6c2

}

function tokenPrice()() public {
    Begin block 0x6c5
    prev=[], succ=[0x6cc, 0x6d0]
    =================================
    0x6c6: v6c6 = CALLVALUE 
    0x6c7: v6c7 = ISZERO v6c6
    0x6c8: v6c8(0x6d0) = CONST 
    0x6cb: JUMPI v6c8(0x6d0), v6c7

    Begin block 0x6cc
    prev=[0x6c5], succ=[]
    =================================
    0x6cc: v6cc(0x0) = CONST 
    0x6cf: REVERT v6cc(0x0), v6cc(0x0)

    Begin block 0x6d0
    prev=[0x6c5], succ=[0xe4c]
    =================================
    0x6d1: v6d1(0x6d8) = CONST 
    0x6d4: v6d4(0xe4c) = CONST 
    0x6d7: JUMP v6d4(0xe4c)

    Begin block 0xe4c
    prev=[0x6d0], succ=[0x6d8]
    =================================
    0xe4d: ve4d(0x2) = CONST 
    0xe4f: ve4f = SLOAD ve4d(0x2)
    0xe51: JUMP v6d1(0x6d8)

    Begin block 0x6d8
    prev=[0xe4c], succ=[]
    =================================
    0x6d9: v6d9(0x40) = CONST 
    0x6db: v6db = MLOAD v6d9(0x40)
    0x6df: MSTORE v6db, ve4f
    0x6e0: v6e0(0x20) = CONST 
    0x6e2: v6e2 = ADD v6e0(0x20), v6db
    0x6e6: v6e6(0x40) = CONST 
    0x6e8: v6e8 = MLOAD v6e6(0x40)
    0x6eb: v6eb = SUB v6e2, v6e8
    0x6ed: RETURN v6e8, v6eb

}

function receiveApproval(address,uint256,address,bytes)() public {
    Begin block 0x6ee
    prev=[], succ=[0x6f5, 0x6f9]
    =================================
    0x6ef: v6ef = CALLVALUE 
    0x6f0: v6f0 = ISZERO v6ef
    0x6f1: v6f1(0x6f9) = CONST 
    0x6f4: JUMPI v6f1(0x6f9), v6f0

    Begin block 0x6f5
    prev=[0x6ee], succ=[]
    =================================
    0x6f5: v6f5(0x0) = CONST 
    0x6f8: REVERT v6f5(0x0), v6f5(0x0)

    Begin block 0x6f9
    prev=[0x6ee], succ=[0xe52]
    =================================
    0x6fa: v6fa(0x790) = CONST 
    0x6fd: v6fd(0x4) = CONST 
    0x701: v701 = CALLDATALOAD v6fd(0x4)
    0x702: v702(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x717: v717 = AND v702(0xffffffffffffffffffffffffffffffffffffffff), v701
    0x719: v719(0x20) = CONST 
    0x71b: v71b(0x24) = ADD v719(0x20), v6fd(0x4)
    0x720: v720 = CALLDATALOAD v71b(0x24)
    0x722: v722(0x20) = CONST 
    0x724: v724(0x44) = ADD v722(0x20), v71b(0x24)
    0x729: v729 = CALLDATALOAD v724(0x44)
    0x72a: v72a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x73f: v73f = AND v72a(0xffffffffffffffffffffffffffffffffffffffff), v729
    0x741: v741(0x20) = CONST 
    0x743: v743(0x64) = ADD v741(0x20), v724(0x44)
    0x748: v748 = CALLDATALOAD v743(0x64)
    0x74a: v74a(0x20) = CONST 
    0x74c: v74c(0x84) = ADD v74a(0x20), v743(0x64)
    0x74f: v74f = ADD v6fd(0x4), v748
    0x751: v751 = CALLDATALOAD v74f
    0x753: v753(0x20) = CONST 
    0x755: v755 = ADD v753(0x20), v74f
    0x759: v759(0x1f) = CONST 
    0x75b: v75b = ADD v759(0x1f), v751
    0x75c: v75c(0x20) = CONST 
    0x760: v760 = DIV v75b, v75c(0x20)
    0x761: v761 = MUL v760, v75c(0x20)
    0x762: v762(0x20) = CONST 
    0x764: v764 = ADD v762(0x20), v761
    0x765: v765(0x40) = CONST 
    0x767: v767 = MLOAD v765(0x40)
    0x76a: v76a = ADD v767, v764
    0x76b: v76b(0x40) = CONST 
    0x76d: MSTORE v76b(0x40), v76a
    0x775: MSTORE v767, v751
    0x776: v776(0x20) = CONST 
    0x778: v778 = ADD v776(0x20), v767
    0x77e: CALLDATACOPY v778, v755, v751
    0x780: v780 = ADD v778, v751
    0x78c: v78c(0xe52) = CONST 
    0x78f: JUMP v78c(0xe52)

    Begin block 0xe52
    prev=[0x6f9], succ=[0xe7f, 0xe91]
    =================================
    0xe53: ve53(0x0) = CONST 
    0xe56: ve56(0x20) = CONST 
    0xe58: ve58(0x40) = CONST 
    0xe5a: ve5a = MLOAD ve58(0x40)
    0xe5d: ve5d = ADD ve5a, ve56(0x20)
    0xe5e: ve5e(0x40) = CONST 
    0xe60: MSTORE ve5e(0x40), ve5d
    0xe62: ve62(0x0) = CONST 
    0xe65: MSTORE ve5a, ve62(0x0)
    0xe69: ve69(0x8) = CONST 
    0xe6b: ve6b(0x0) = CONST 
    0xe6e: ve6e = SLOAD ve69(0x8)
    0xe70: ve70(0x100) = CONST 
    0xe73: ve73(0x1) = EXP ve70(0x100), ve6b(0x0)
    0xe75: ve75 = DIV ve6e, ve73(0x1)
    0xe76: ve76(0xff) = CONST 
    0xe78: ve78 = AND ve76(0xff), ve75
    0xe7a: ve7a = ISZERO ve78
    0xe7b: ve7b(0xe91) = CONST 
    0xe7e: JUMPI ve7b(0xe91), ve7a

    Begin block 0xe7f
    prev=[0xe52], succ=[0xe91]
    =================================
    0xe80: ve80(0x8) = CONST 
    0xe82: ve82(0x1) = CONST 
    0xe85: ve85 = SLOAD ve80(0x8)
    0xe87: ve87(0x100) = CONST 
    0xe8a: ve8a(0x100) = EXP ve87(0x100), ve82(0x1)
    0xe8c: ve8c = DIV ve85, ve8a(0x100)
    0xe8d: ve8d(0xff) = CONST 
    0xe8f: ve8f = AND ve8d(0xff), ve8c
    0xe90: ve90 = ISZERO ve8f
    0x8fec: v8fec(0xe91) = CONST 
    0x900c: JUMP v8fec(0xe91)

    Begin block 0xe91
    prev=[0xe52, 0xe7f], succ=[0xe98, 0xe9c]
    =================================
    0xe91_0x0: ve91_0 = PHI ve78, ve90
    0xe92: ve92 = ISZERO ve91_0
    0xe93: ve93 = ISZERO ve92
    0xe94: ve94(0xe9c) = CONST 
    0xe97: JUMPI ve94(0xe9c), ve93

    Begin block 0xe98
    prev=[0xe91], succ=[]
    =================================
    0xe98: ve98(0x0) = CONST 
    0xe9b: REVERT ve98(0x0), ve98(0x0)

    Begin block 0xe9c
    prev=[0xe91], succ=[0xf78, 0xf7c]
    =================================
    0xe9d: ve9d(0x6) = CONST 
    0xe9f: ve9f(0x0) = CONST 
    0xea2: vea2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb7: veb7 = AND vea2(0xffffffffffffffffffffffffffffffffffffffff), v717
    0xeb8: veb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecd: vecd = AND veb8(0xffffffffffffffffffffffffffffffffffffffff), veb7
    0xecf: MSTORE ve9f(0x0), vecd
    0xed0: ved0(0x20) = CONST 
    0xed2: ved2(0x20) = ADD ved0(0x20), ve9f(0x0)
    0xed5: MSTORE ved2(0x20), ve9d(0x6)
    0xed6: ved6(0x20) = CONST 
    0xed8: ved8(0x40) = ADD ved6(0x20), ved2(0x20)
    0xed9: ved9(0x0) = CONST 
    0xedb: vedb = SHA3 ved9(0x0), ved8(0x40)
    0xedc: vedc = SLOAD vedb
    0xedf: vedf(0x7) = CONST 
    0xee1: vee1(0x0) = CONST 
    0xee4: vee4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef9: vef9 = AND vee4(0xffffffffffffffffffffffffffffffffffffffff), v717
    0xefa: vefa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0f: vf0f = AND vefa(0xffffffffffffffffffffffffffffffffffffffff), vef9
    0xf11: MSTORE vee1(0x0), vf0f
    0xf12: vf12(0x20) = CONST 
    0xf14: vf14(0x20) = ADD vf12(0x20), vee1(0x0)
    0xf17: MSTORE vf14(0x20), vedf(0x7)
    0xf18: vf18(0x20) = CONST 
    0xf1a: vf1a(0x40) = ADD vf18(0x20), vf14(0x20)
    0xf1b: vf1b(0x0) = CONST 
    0xf1d: vf1d = SHA3 vf1b(0x0), vf1a(0x40)
    0xf1e: vf1e = SLOAD vf1d
    0xf22: vf22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf37: vf37 = AND vf22(0xffffffffffffffffffffffffffffffffffffffff), v73f
    0xf38: vf38(0x1) = CONST 
    0xf3a: vf3a(0x0) = CONST 
    0xf3d: vf3d = SLOAD vf38(0x1)
    0xf3f: vf3f(0x100) = CONST 
    0xf42: vf42(0x1) = EXP vf3f(0x100), vf3a(0x0)
    0xf44: vf44 = DIV vf3d, vf42(0x1)
    0xf45: vf45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5a: vf5a = AND vf45(0xffffffffffffffffffffffffffffffffffffffff), vf44
    0xf5b: vf5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf70: vf70 = AND vf5b(0xffffffffffffffffffffffffffffffffffffffff), vf5a
    0xf71: vf71 = EQ vf70, vf37
    0xf73: vf73 = ISZERO vf71
    0xf74: vf74(0xf7c) = CONST 
    0xf77: JUMPI vf74(0xf7c), vf73

    Begin block 0xf78
    prev=[0xe9c], succ=[0xf7c]
    =================================
    0xf7b: vf7b = EQ vf1e, v720
    0x99ec: v99ec(0xf7c) = CONST 
    0x9a0c: JUMP v99ec(0xf7c)

    Begin block 0xf7c
    prev=[0xe9c, 0xf78], succ=[0xf83, 0x1066]
    =================================
    0xf7c_0x0: vf7c_0 = PHI vf71, vf7b
    0xf7e: vf7e = ISZERO vf7c_0
    0xf7f: vf7f(0x1066) = CONST 
    0xf82: JUMPI vf7f(0x1066), vf7e

    Begin block 0xf83
    prev=[0xf7c], succ=[0x1044, 0x1048]
    =================================
    0xf84: vf84(0x1) = CONST 
    0xf86: vf86(0x0) = CONST 
    0xf89: vf89 = SLOAD vf84(0x1)
    0xf8b: vf8b(0x100) = CONST 
    0xf8e: vf8e(0x1) = EXP vf8b(0x100), vf86(0x0)
    0xf90: vf90 = DIV vf89, vf8e(0x1)
    0xf91: vf91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa6: vfa6 = AND vf91(0xffffffffffffffffffffffffffffffffffffffff), vf90
    0xfa7: vfa7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbc: vfbc = AND vfa7(0xffffffffffffffffffffffffffffffffffffffff), vfa6
    0xfbd: vfbd(0x70a08231) = CONST 
    0xfc3: vfc3(0x0) = CONST 
    0xfc5: vfc5(0x40) = CONST 
    0xfc7: vfc7 = MLOAD vfc5(0x40)
    0xfc8: vfc8(0x20) = CONST 
    0xfca: vfca = ADD vfc8(0x20), vfc7
    0xfcb: MSTORE vfca, vfc3(0x0)
    0xfcc: vfcc(0x40) = CONST 
    0xfce: vfce = MLOAD vfcc(0x40)
    0xfd0: vfd0(0xffffffff) = CONST 
    0xfd5: vfd5(0x70a08231) = AND vfd0(0xffffffff), vfbd(0x70a08231)
    0xfd6: vfd6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xff4: vff4(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vfd6(0x100000000000000000000000000000000000000000000000000000000), vfd5(0x70a08231)
    0xff6: MSTORE vfce, vff4(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xff7: vff7(0x4) = CONST 
    0xff9: vff9 = ADD vff7(0x4), vfce
    0xffc: vffc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1011: v1011 = AND vffc(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x1012: v1012(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1027: v1027 = AND v1012(0xffffffffffffffffffffffffffffffffffffffff), v1011
    0x1029: MSTORE vff9, v1027
    0x102a: v102a(0x20) = CONST 
    0x102c: v102c = ADD v102a(0x20), vff9
    0x1030: v1030(0x20) = CONST 
    0x1032: v1032(0x40) = CONST 
    0x1034: v1034 = MLOAD v1032(0x40)
    0x1037: v1037 = SUB v102c, v1034
    0x1039: v1039(0x0) = CONST 
    0x103d: v103d = EXTCODESIZE vfbc
    0x103e: v103e = ISZERO v103d
    0x103f: v103f = ISZERO v103e
    0x1040: v1040(0x1048) = CONST 
    0x1043: JUMPI v1040(0x1048), v103f

    Begin block 0x1044
    prev=[0xf83], succ=[]
    =================================
    0x1044: v1044(0x0) = CONST 
    0x1047: REVERT v1044(0x0), v1044(0x0)

    Begin block 0x1048
    prev=[0xf83], succ=[0x1055, 0x1059]
    =================================
    0x1049: v1049(0x2c6) = CONST 
    0x104c: v104c = GAS 
    0x104d: v104d = SUB v104c, v1049(0x2c6)
    0x104e: v104e = CALL v104d, vfbc, v1039(0x0), v1034, v1037, v1034, v1030(0x20)
    0x104f: v104f = ISZERO v104e
    0x1050: v1050 = ISZERO v104f
    0x1051: v1051(0x1059) = CONST 
    0x1054: JUMPI v1051(0x1059), v1050

    Begin block 0x1055
    prev=[0x1048], succ=[]
    =================================
    0x1055: v1055(0x0) = CONST 
    0x1058: REVERT v1055(0x0), v1055(0x0)

    Begin block 0x1059
    prev=[0x1048], succ=[0x1066]
    =================================
    0x105d: v105d(0x40) = CONST 
    0x105f: v105f = MLOAD v105d(0x40)
    0x1061: v1061 = MLOAD v105f
    0x1065: v1065 = EQ vf1e, v1061
    0xa3ec: va3ec(0x1066) = CONST 
    0xa40c: JUMP va3ec(0x1066)

    Begin block 0x1066
    prev=[0xf7c, 0x1059], succ=[0x106d, 0x1072]
    =================================
    0x1066_0x0: v1066_0 = PHI vf71, vf7b, v1065
    0x1068: v1068 = ISZERO v1066_0
    0x1069: v1069(0x1072) = CONST 
    0x106c: JUMPI v1069(0x1072), v1068

    Begin block 0x106d
    prev=[0x1066], succ=[0x1072]
    =================================
    0x106e: v106e(0x0) = CONST 
    0x1071: v1071 = GT vedc, v106e(0x0)
    0xadec: vadec(0x1072) = CONST 
    0xae0c: JUMP vadec(0x1072)

    Begin block 0x1072
    prev=[0x1066, 0x106d], succ=[0x1079, 0x107d]
    =================================
    0x1072_0x0: v1072_0 = PHI vf71, vf7b, v1065, v1071
    0x1073: v1073 = ISZERO v1072_0
    0x1074: v1074 = ISZERO v1073
    0x1075: v1075(0x107d) = CONST 
    0x1078: JUMPI v1075(0x107d), v1074

    Begin block 0x1079
    prev=[0x1072], succ=[]
    =================================
    0x1079: v1079(0x0) = CONST 
    0x107c: REVERT v1079(0x0), v1079(0x0)

    Begin block 0x107d
    prev=[0x1072], succ=[0x117a, 0x117e]
    =================================
    0x107e: v107e(0x1) = CONST 
    0x1080: v1080(0x0) = CONST 
    0x1083: v1083 = SLOAD v107e(0x1)
    0x1085: v1085(0x100) = CONST 
    0x1088: v1088(0x1) = EXP v1085(0x100), v1080(0x0)
    0x108a: v108a = DIV v1083, v1088(0x1)
    0x108b: v108b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a0: v10a0 = AND v108b(0xffffffffffffffffffffffffffffffffffffffff), v108a
    0x10a1: v10a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b6: v10b6 = AND v10a1(0xffffffffffffffffffffffffffffffffffffffff), v10a0
    0x10b7: v10b7(0x23b872dd) = CONST 
    0x10bd: v10bd = ADDRESS 
    0x10bf: v10bf(0x0) = CONST 
    0x10c1: v10c1(0x40) = CONST 
    0x10c3: v10c3 = MLOAD v10c1(0x40)
    0x10c4: v10c4(0x20) = CONST 
    0x10c6: v10c6 = ADD v10c4(0x20), v10c3
    0x10c7: MSTORE v10c6, v10bf(0x0)
    0x10c8: v10c8(0x40) = CONST 
    0x10ca: v10ca = MLOAD v10c8(0x40)
    0x10cc: v10cc(0xffffffff) = CONST 
    0x10d1: v10d1(0x23b872dd) = AND v10cc(0xffffffff), v10b7(0x23b872dd)
    0x10d2: v10d2(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x10f0: v10f0(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v10d2(0x100000000000000000000000000000000000000000000000000000000), v10d1(0x23b872dd)
    0x10f2: MSTORE v10ca, v10f0(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x10f3: v10f3(0x4) = CONST 
    0x10f5: v10f5 = ADD v10f3(0x4), v10ca
    0x10f8: v10f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110d: v110d = AND v10f8(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x110e: v110e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1123: v1123 = AND v110e(0xffffffffffffffffffffffffffffffffffffffff), v110d
    0x1125: MSTORE v10f5, v1123
    0x1126: v1126(0x20) = CONST 
    0x1128: v1128 = ADD v1126(0x20), v10f5
    0x112a: v112a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113f: v113f = AND v112a(0xffffffffffffffffffffffffffffffffffffffff), v10bd
    0x1140: v1140(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1155: v1155 = AND v1140(0xffffffffffffffffffffffffffffffffffffffff), v113f
    0x1157: MSTORE v1128, v1155
    0x1158: v1158(0x20) = CONST 
    0x115a: v115a = ADD v1158(0x20), v1128
    0x115d: MSTORE v115a, vf1e
    0x115e: v115e(0x20) = CONST 
    0x1160: v1160 = ADD v115e(0x20), v115a
    0x1166: v1166(0x20) = CONST 
    0x1168: v1168(0x40) = CONST 
    0x116a: v116a = MLOAD v1168(0x40)
    0x116d: v116d = SUB v1160, v116a
    0x116f: v116f(0x0) = CONST 
    0x1173: v1173 = EXTCODESIZE v10b6
    0x1174: v1174 = ISZERO v1173
    0x1175: v1175 = ISZERO v1174
    0x1176: v1176(0x117e) = CONST 
    0x1179: JUMPI v1176(0x117e), v1175

    Begin block 0x117a
    prev=[0x107d], succ=[]
    =================================
    0x117a: v117a(0x0) = CONST 
    0x117d: REVERT v117a(0x0), v117a(0x0)

    Begin block 0x117e
    prev=[0x107d], succ=[0x118b, 0x118f]
    =================================
    0x117f: v117f(0x2c6) = CONST 
    0x1182: v1182 = GAS 
    0x1183: v1183 = SUB v1182, v117f(0x2c6)
    0x1184: v1184 = CALL v1183, v10b6, v116f(0x0), v116a, v116d, v116a, v1166(0x20)
    0x1185: v1185 = ISZERO v1184
    0x1186: v1186 = ISZERO v1185
    0x1187: v1187(0x118f) = CONST 
    0x118a: JUMPI v1187(0x118f), v1186

    Begin block 0x118b
    prev=[0x117e], succ=[]
    =================================
    0x118b: v118b(0x0) = CONST 
    0x118e: REVERT v118b(0x0), v118b(0x0)

    Begin block 0x118f
    prev=[0x117e], succ=[0x11d6, 0x11da]
    =================================
    0x1193: v1193(0x40) = CONST 
    0x1195: v1195 = MLOAD v1193(0x40)
    0x1197: v1197 = MLOAD v1195
    0x119c: v119c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b1: v11b1 = AND v119c(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x11b2: v11b2(0x8fc) = CONST 
    0x11b8: v11b8 = ISZERO vedc
    0x11b9: v11b9 = MUL v11b8, v11b2(0x8fc)
    0x11bb: v11bb(0x40) = CONST 
    0x11bd: v11bd = MLOAD v11bb(0x40)
    0x11be: v11be(0x0) = CONST 
    0x11c0: v11c0(0x40) = CONST 
    0x11c2: v11c2 = MLOAD v11c0(0x40)
    0x11c5: v11c5 = SUB v11bd, v11c2
    0x11ca: v11ca = CALL v11b9, v11b1, vedc, v11c2, v11c5, v11c2, v11be(0x0)
    0x11d0: v11d0 = ISZERO v11ca
    0x11d1: v11d1 = ISZERO v11d0
    0x11d2: v11d2(0x11da) = CONST 
    0x11d5: JUMPI v11d2(0x11da), v11d1

    Begin block 0x11d6
    prev=[0x118f], succ=[]
    =================================
    0x11d6: v11d6(0x0) = CONST 
    0x11d9: REVERT v11d6(0x0), v11d6(0x0)

    Begin block 0x11da
    prev=[0x118f], succ=[0x790]
    =================================
    0x11db: v11db(0x0) = CONST 
    0x11dd: v11dd(0x6) = CONST 
    0x11df: v11df(0x0) = CONST 
    0x11e2: v11e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f7: v11f7 = AND v11e2(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x11f8: v11f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120d: v120d = AND v11f8(0xffffffffffffffffffffffffffffffffffffffff), v11f7
    0x120f: MSTORE v11df(0x0), v120d
    0x1210: v1210(0x20) = CONST 
    0x1212: v1212(0x20) = ADD v1210(0x20), v11df(0x0)
    0x1215: MSTORE v1212(0x20), v11dd(0x6)
    0x1216: v1216(0x20) = CONST 
    0x1218: v1218(0x40) = ADD v1216(0x20), v1212(0x20)
    0x1219: v1219(0x0) = CONST 
    0x121b: v121b = SHA3 v1219(0x0), v1218(0x40)
    0x121e: SSTORE v121b, v11db(0x0)
    0x1220: v1220(0x0) = CONST 
    0x1222: v1222(0x7) = CONST 
    0x1224: v1224(0x0) = CONST 
    0x1227: v1227(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123c: v123c = AND v1227(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x123d: v123d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1252: v1252 = AND v123d(0xffffffffffffffffffffffffffffffffffffffff), v123c
    0x1254: MSTORE v1224(0x0), v1252
    0x1255: v1255(0x20) = CONST 
    0x1257: v1257(0x20) = ADD v1255(0x20), v1224(0x0)
    0x125a: MSTORE v1257(0x20), v1222(0x7)
    0x125b: v125b(0x20) = CONST 
    0x125d: v125d(0x40) = ADD v125b(0x20), v1257(0x20)
    0x125e: v125e(0x0) = CONST 
    0x1260: v1260 = SHA3 v125e(0x0), v125d(0x40)
    0x1263: SSTORE v1260, v1220(0x0)
    0x1265: v1265(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x1288: v1288(0x0) = CONST 
    0x128a: v128a(0x40) = CONST 
    0x128c: v128c = MLOAD v128a(0x40)
    0x128f: v128f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a4: v12a4 = AND v128f(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x12a5: v12a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ba: v12ba = AND v12a5(0xffffffffffffffffffffffffffffffffffffffff), v12a4
    0x12bc: MSTORE v128c, v12ba
    0x12bd: v12bd(0x20) = CONST 
    0x12bf: v12bf = ADD v12bd(0x20), v128c
    0x12c2: MSTORE v12bf, vedc
    0x12c3: v12c3(0x20) = CONST 
    0x12c5: v12c5 = ADD v12c3(0x20), v12bf
    0x12c7: v12c7(0x1) = ISZERO v1288(0x0)
    0x12c8: v12c8(0x0) = ISZERO v12c7(0x1)
    0x12c9: v12c9(0x1) = ISZERO v12c8(0x0)
    0x12ca: v12ca(0x0) = ISZERO v12c9(0x1)
    0x12cc: MSTORE v12c5, v12ca(0x0)
    0x12cd: v12cd(0x20) = CONST 
    0x12cf: v12cf = ADD v12cd(0x20), v12c5
    0x12d5: v12d5(0x40) = CONST 
    0x12d7: v12d7 = MLOAD v12d5(0x40)
    0x12da: v12da = SUB v12cf, v12d7
    0x12dc: LOG1 v12d7, v12da, v1265(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x12e3: JUMP v6fa(0x790)

    Begin block 0x790
    prev=[0x11da], succ=[]
    =================================
    0x791: STOP 

}

function goalInEthers()() public {
    Begin block 0x792
    prev=[], succ=[0x799, 0x79d]
    =================================
    0x793: v793 = CALLVALUE 
    0x794: v794 = ISZERO v793
    0x795: v795(0x79d) = CONST 
    0x798: JUMPI v795(0x79d), v794

    Begin block 0x799
    prev=[0x792], succ=[]
    =================================
    0x799: v799(0x0) = CONST 
    0x79c: REVERT v799(0x0), v799(0x0)

    Begin block 0x79d
    prev=[0x792], succ=[0x12e4]
    =================================
    0x79e: v79e(0x7a5) = CONST 
    0x7a1: v7a1(0x12e4) = CONST 
    0x7a4: JUMP v7a1(0x12e4)

    Begin block 0x12e4
    prev=[0x79d], succ=[0x7a5]
    =================================
    0x12e5: v12e5(0x4) = CONST 
    0x12e7: v12e7 = SLOAD v12e5(0x4)
    0x12e9: JUMP v79e(0x7a5)

    Begin block 0x7a5
    prev=[0x12e4], succ=[]
    =================================
    0x7a6: v7a6(0x40) = CONST 
    0x7a8: v7a8 = MLOAD v7a6(0x40)
    0x7ac: MSTORE v7a8, v12e7
    0x7ad: v7ad(0x20) = CONST 
    0x7af: v7af = ADD v7ad(0x20), v7a8
    0x7b3: v7b3(0x40) = CONST 
    0x7b5: v7b5 = MLOAD v7b3(0x40)
    0x7b8: v7b8 = SUB v7af, v7b5
    0x7ba: RETURN v7b5, v7b8

}

function crowdsaleClosed()() public {
    Begin block 0x7bb
    prev=[], succ=[0x7c2, 0x7c6]
    =================================
    0x7bc: v7bc = CALLVALUE 
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be(0x7c6) = CONST 
    0x7c1: JUMPI v7be(0x7c6), v7bd

    Begin block 0x7c2
    prev=[0x7bb], succ=[]
    =================================
    0x7c2: v7c2(0x0) = CONST 
    0x7c5: REVERT v7c2(0x0), v7c2(0x0)

    Begin block 0x7c6
    prev=[0x7bb], succ=[0x12ea]
    =================================
    0x7c7: v7c7(0x7ce) = CONST 
    0x7ca: v7ca(0x12ea) = CONST 
    0x7cd: JUMP v7ca(0x12ea)

    Begin block 0x12ea
    prev=[0x7c6], succ=[0x7ce]
    =================================
    0x12eb: v12eb(0x8) = CONST 
    0x12ed: v12ed(0x0) = CONST 
    0x12f0: v12f0 = SLOAD v12eb(0x8)
    0x12f2: v12f2(0x100) = CONST 
    0x12f5: v12f5(0x1) = EXP v12f2(0x100), v12ed(0x0)
    0x12f7: v12f7 = DIV v12f0, v12f5(0x1)
    0x12f8: v12f8(0xff) = CONST 
    0x12fa: v12fa = AND v12f8(0xff), v12f7
    0x12fc: JUMP v7c7(0x7ce)

    Begin block 0x7ce
    prev=[0x12ea], succ=[]
    =================================
    0x7cf: v7cf(0x40) = CONST 
    0x7d1: v7d1 = MLOAD v7cf(0x40)
    0x7d4: v7d4 = ISZERO v12fa
    0x7d5: v7d5 = ISZERO v7d4
    0x7d6: v7d6 = ISZERO v7d5
    0x7d7: v7d7 = ISZERO v7d6
    0x7d9: MSTORE v7d1, v7d7
    0x7da: v7da(0x20) = CONST 
    0x7dc: v7dc = ADD v7da(0x20), v7d1
    0x7e0: v7e0(0x40) = CONST 
    0x7e2: v7e2 = MLOAD v7e0(0x40)
    0x7e5: v7e5 = SUB v7dc, v7e2
    0x7e7: RETURN v7e2, v7e5

}

function transferGainedEther()() public {
    Begin block 0x7e8
    prev=[], succ=[0x7ef, 0x7f3]
    =================================
    0x7e9: v7e9 = CALLVALUE 
    0x7ea: v7ea = ISZERO v7e9
    0x7eb: v7eb(0x7f3) = CONST 
    0x7ee: JUMPI v7eb(0x7f3), v7ea

    Begin block 0x7ef
    prev=[0x7e8], succ=[]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: REVERT v7ef(0x0), v7ef(0x0)

    Begin block 0x7f3
    prev=[0x7e8], succ=[0x7fb]
    =================================
    0x7f4: v7f4(0x7fb) = CONST 
    0x7f7: v7f7(0x12fd) = CONST 
    0x7fa: CALLPRIVATE v7f7(0x12fd), v7f4(0x7fb)

    Begin block 0x7fb
    prev=[0x7f3], succ=[]
    =================================
    0x7fc: STOP 

}

function tokenBalanceOf(address)() public {
    Begin block 0x7fd
    prev=[], succ=[0x804, 0x808]
    =================================
    0x7fe: v7fe = CALLVALUE 
    0x7ff: v7ff = ISZERO v7fe
    0x800: v800(0x808) = CONST 
    0x803: JUMPI v800(0x808), v7ff

    Begin block 0x804
    prev=[0x7fd], succ=[]
    =================================
    0x804: v804(0x0) = CONST 
    0x807: REVERT v804(0x0), v804(0x0)

    Begin block 0x808
    prev=[0x7fd], succ=[0x1498]
    =================================
    0x809: v809(0x834) = CONST 
    0x80c: v80c(0x4) = CONST 
    0x810: v810 = CALLDATALOAD v80c(0x4)
    0x811: v811(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x826: v826 = AND v811(0xffffffffffffffffffffffffffffffffffffffff), v810
    0x828: v828(0x20) = CONST 
    0x82a: v82a(0x24) = ADD v828(0x20), v80c(0x4)
    0x830: v830(0x1498) = CONST 
    0x833: JUMP v830(0x1498)

    Begin block 0x1498
    prev=[0x808], succ=[0x834]
    =================================
    0x1499: v1499(0x7) = CONST 
    0x149b: v149b(0x20) = CONST 
    0x149d: MSTORE v149b(0x20), v1499(0x7)
    0x149f: v149f(0x0) = CONST 
    0x14a1: MSTORE v149f(0x0), v826
    0x14a2: v14a2(0x40) = CONST 
    0x14a4: v14a4(0x0) = CONST 
    0x14a6: v14a6 = SHA3 v14a4(0x0), v14a2(0x40)
    0x14a7: v14a7(0x0) = CONST 
    0x14ad: v14ad = SLOAD v14a6
    0x14af: JUMP v809(0x834)

    Begin block 0x834
    prev=[0x1498], succ=[]
    =================================
    0x835: v835(0x40) = CONST 
    0x837: v837 = MLOAD v835(0x40)
    0x83b: MSTORE v837, v14ad
    0x83c: v83c(0x20) = CONST 
    0x83e: v83e = ADD v83c(0x20), v837
    0x842: v842(0x40) = CONST 
    0x844: v844 = MLOAD v842(0x40)
    0x847: v847 = SUB v83e, v844
    0x849: RETURN v844, v847

}

function token()() public {
    Begin block 0x84a
    prev=[], succ=[0x851, 0x855]
    =================================
    0x84b: v84b = CALLVALUE 
    0x84c: v84c = ISZERO v84b
    0x84d: v84d(0x855) = CONST 
    0x850: JUMPI v84d(0x855), v84c

    Begin block 0x851
    prev=[0x84a], succ=[]
    =================================
    0x851: v851(0x0) = CONST 
    0x854: REVERT v851(0x0), v851(0x0)

    Begin block 0x855
    prev=[0x84a], succ=[0x14b0]
    =================================
    0x856: v856(0x85d) = CONST 
    0x859: v859(0x14b0) = CONST 
    0x85c: JUMP v859(0x14b0)

    Begin block 0x14b0
    prev=[0x855], succ=[0x85d]
    =================================
    0x14b1: v14b1(0x1) = CONST 
    0x14b3: v14b3(0x0) = CONST 
    0x14b6: v14b6 = SLOAD v14b1(0x1)
    0x14b8: v14b8(0x100) = CONST 
    0x14bb: v14bb(0x1) = EXP v14b8(0x100), v14b3(0x0)
    0x14bd: v14bd = DIV v14b6, v14bb(0x1)
    0x14be: v14be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d3: v14d3 = AND v14be(0xffffffffffffffffffffffffffffffffffffffff), v14bd
    0x14d5: JUMP v856(0x85d)

    Begin block 0x85d
    prev=[0x14b0], succ=[]
    =================================
    0x85e: v85e(0x40) = CONST 
    0x860: v860 = MLOAD v85e(0x40)
    0x863: v863(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x878: v878 = AND v863(0xffffffffffffffffffffffffffffffffffffffff), v14d3
    0x879: v879(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88e: v88e = AND v879(0xffffffffffffffffffffffffffffffffffffffff), v878
    0x890: MSTORE v860, v88e
    0x891: v891(0x20) = CONST 
    0x893: v893 = ADD v891(0x20), v860
    0x897: v897(0x40) = CONST 
    0x899: v899 = MLOAD v897(0x40)
    0x89c: v89c = SUB v893, v899
    0x89e: RETURN v899, v89c

}

function 0x89f(v89farg0, v89farg1, v89farg2) private {
    Begin block 0x89f
    prev=[], succ=[0x8b1, 0x8c0]
    =================================
    0x8a0: v8a0(0x0) = CONST 
    0x8a5: v8a5 = MUL v89farg1, v89farg0
    0x8a8: v8a8(0x0) = CONST 
    0x8ab: v8ab = EQ v89farg1, v8a8(0x0)
    0x8ad: v8ad(0x8c0) = CONST 
    0x8b0: JUMPI v8ad(0x8c0), v8ab

    Begin block 0x8b1
    prev=[0x89f], succ=[0x8bc, 0x8bd]
    =================================
    0x8b6: v8b6 = ISZERO v89farg1
    0x8b7: v8b7 = ISZERO v8b6
    0x8b8: v8b8(0x8bd) = CONST 
    0x8bb: JUMPI v8b8(0x8bd), v8b7

    Begin block 0x8bc
    prev=[0x8b1], succ=[]
    =================================
    0x8bc: THROW 

    Begin block 0x8bd
    prev=[0x8b1], succ=[0x8c0]
    =================================
    0x8be: v8be = DIV v8a5, v89farg1
    0x8bf: v8bf = EQ v8be, v89farg0
    0x53ec: v53ec(0x8c0) = CONST 
    0x540c: JUMP v53ec(0x8c0)

    Begin block 0x8c0
    prev=[0x89f, 0x8bd], succ=[0x8c7, 0x8c8]
    =================================
    0x8c0_0x0: v8c0_0 = PHI v8ab, v8bf
    0x8c1: v8c1 = ISZERO v8c0_0
    0x8c2: v8c2 = ISZERO v8c1
    0x8c3: v8c3(0x8c8) = CONST 
    0x8c6: JUMPI v8c3(0x8c8), v8c2

    Begin block 0x8c7
    prev=[0x8c0], succ=[]
    =================================
    0x8c7: THROW 

    Begin block 0x8c8
    prev=[0x8c0], succ=[]
    =================================
    0x8d1: RETURNPRIVATE v89farg2, v8a5

}

function 0x8ed(v8edarg0, v8edarg1, v8edarg2) private {
    Begin block 0x8ed
    prev=[], succ=[0x900, 0x901]
    =================================
    0x8ee: v8ee(0x0) = CONST 
    0x8f3: v8f3 = ADD v8edarg1, v8edarg0
    0x8f8: v8f8 = LT v8f3, v8edarg1
    0x8f9: v8f9 = ISZERO v8f8
    0x8fa: v8fa = ISZERO v8f9
    0x8fb: v8fb = ISZERO v8fa
    0x8fc: v8fc(0x901) = CONST 
    0x8ff: JUMPI v8fc(0x901), v8fb

    Begin block 0x900
    prev=[0x8ed], succ=[]
    =================================
    0x900: THROW 

    Begin block 0x901
    prev=[0x8ed], succ=[]
    =================================
    0x90a: RETURNPRIVATE v8edarg2, v8f3

}

function 0x90b(v90barg0) private {
    Begin block 0x90b
    prev=[], succ=[0x9ce, 0x9d2]
    =================================
    0x90c: v90c(0x0) = CONST 
    0x90e: v90e(0x1) = CONST 
    0x910: v910(0x0) = CONST 
    0x913: v913 = SLOAD v90e(0x1)
    0x915: v915(0x100) = CONST 
    0x918: v918(0x1) = EXP v915(0x100), v910(0x0)
    0x91a: v91a = DIV v913, v918(0x1)
    0x91b: v91b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x930: v930 = AND v91b(0xffffffffffffffffffffffffffffffffffffffff), v91a
    0x931: v931(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x946: v946 = AND v931(0xffffffffffffffffffffffffffffffffffffffff), v930
    0x947: v947(0x70a08231) = CONST 
    0x94c: v94c = ADDRESS 
    0x94d: v94d(0x0) = CONST 
    0x94f: v94f(0x40) = CONST 
    0x951: v951 = MLOAD v94f(0x40)
    0x952: v952(0x20) = CONST 
    0x954: v954 = ADD v952(0x20), v951
    0x955: MSTORE v954, v94d(0x0)
    0x956: v956(0x40) = CONST 
    0x958: v958 = MLOAD v956(0x40)
    0x95a: v95a(0xffffffff) = CONST 
    0x95f: v95f(0x70a08231) = AND v95a(0xffffffff), v947(0x70a08231)
    0x960: v960(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x97e: v97e(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v960(0x100000000000000000000000000000000000000000000000000000000), v95f(0x70a08231)
    0x980: MSTORE v958, v97e(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x981: v981(0x4) = CONST 
    0x983: v983 = ADD v981(0x4), v958
    0x986: v986(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99b: v99b = AND v986(0xffffffffffffffffffffffffffffffffffffffff), v94c
    0x99c: v99c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b1: v9b1 = AND v99c(0xffffffffffffffffffffffffffffffffffffffff), v99b
    0x9b3: MSTORE v983, v9b1
    0x9b4: v9b4(0x20) = CONST 
    0x9b6: v9b6 = ADD v9b4(0x20), v983
    0x9ba: v9ba(0x20) = CONST 
    0x9bc: v9bc(0x40) = CONST 
    0x9be: v9be = MLOAD v9bc(0x40)
    0x9c1: v9c1 = SUB v9b6, v9be
    0x9c3: v9c3(0x0) = CONST 
    0x9c7: v9c7 = EXTCODESIZE v946
    0x9c8: v9c8 = ISZERO v9c7
    0x9c9: v9c9 = ISZERO v9c8
    0x9ca: v9ca(0x9d2) = CONST 
    0x9cd: JUMPI v9ca(0x9d2), v9c9

    Begin block 0x9ce
    prev=[0x90b], succ=[]
    =================================
    0x9ce: v9ce(0x0) = CONST 
    0x9d1: REVERT v9ce(0x0), v9ce(0x0)

    Begin block 0x9d2
    prev=[0x90b], succ=[0x9df, 0x9e3]
    =================================
    0x9d3: v9d3(0x2c6) = CONST 
    0x9d6: v9d6 = GAS 
    0x9d7: v9d7 = SUB v9d6, v9d3(0x2c6)
    0x9d8: v9d8 = CALL v9d7, v946, v9c3(0x0), v9be, v9c1, v9be, v9ba(0x20)
    0x9d9: v9d9 = ISZERO v9d8
    0x9da: v9da = ISZERO v9d9
    0x9db: v9db(0x9e3) = CONST 
    0x9de: JUMPI v9db(0x9e3), v9da

    Begin block 0x9df
    prev=[0x9d2], succ=[]
    =================================
    0x9df: v9df(0x0) = CONST 
    0x9e2: REVERT v9df(0x0), v9df(0x0)

    Begin block 0x9e3
    prev=[0x9d2], succ=[0x9fe, 0xa10]
    =================================
    0x9e7: v9e7(0x40) = CONST 
    0x9e9: v9e9 = MLOAD v9e7(0x40)
    0x9eb: v9eb = MLOAD v9e9
    0x9f0: v9f0(0x5d21dba000) = CONST 
    0x9f7: v9f7 = GT v9eb, v9f0(0x5d21dba000)
    0x9f8: v9f8 = ISZERO v9f7
    0x9f9: v9f9 = ISZERO v9f8
    0x9fa: v9fa(0xa10) = CONST 
    0x9fd: JUMPI v9fa(0xa10), v9f9

    Begin block 0x9fe
    prev=[0x9e3], succ=[0x17038]
    =================================
    0x9fe: v9fe(0x11c37937e08000) = CONST 
    0xa06: va06(0x2) = CONST 
    0xa0a: SSTORE va06(0x2), v9fe(0x11c37937e08000)
    0xa0c: va0c(0x17038) = CONST 
    0xa0f: JUMP va0c(0x17038)

    Begin block 0x17038
    prev=[0x9fe], succ=[]
    =================================
    0x1703a: RETURNPRIVATE v90barg0

    Begin block 0xa10
    prev=[0x9e3], succ=[0xa20, 0x1705a]
    =================================
    0xa11: va11(0x1176592e000) = CONST 
    0xa19: va19 = GT v9eb, va11(0x1176592e000)
    0xa1a: va1a = ISZERO va19
    0xa1b: va1b = ISZERO va1a
    0xa1c: va1c(0x1705a) = CONST 
    0xa1f: JUMPI va1c(0x1705a), va1b

    Begin block 0xa20
    prev=[0xa10], succ=[0x1cebc]
    =================================
    0xa20: va20(0xf8f96381dc000) = CONST 
    0xa28: va28(0x2) = CONST 
    0xa2c: SSTORE va28(0x2), va20(0xf8f96381dc000)
    0x5dec: v5dec(0x1cebc) = CONST 
    0x5e0c: JUMP v5dec(0x1cebc)

    Begin block 0x1cebc
    prev=[0xa20], succ=[0x22d1e]
    =================================
    0x22c7a: v22c7a(0x22d1e) = CONST 
    0x22c9a: JUMP v22c7a(0x22d1e)

    Begin block 0x22d1e
    prev=[0x1cebc], succ=[]
    =================================
    0x22d20: RETURNPRIVATE v90barg0

    Begin block 0x1705a
    prev=[0xa10], succ=[0x22cfc]
    =================================
    0x1ce18: v1ce18(0x22cfc) = CONST 
    0x1ce38: JUMP v1ce18(0x22cfc)

    Begin block 0x22cfc
    prev=[0x1705a], succ=[]
    =================================
    0x22cfe: RETURNPRIVATE v90barg0

}

function 0xa7d(va7darg0) private {
    Begin block 0xa7d
    prev=[], succ=[0xa89, 0xb6e]
    =================================
    0xa7e: va7e(0x3) = CONST 
    0xa80: va80 = SLOAD va7e(0x3)
    0xa81: va81 = TIMESTAMP 
    0xa82: va82 = LT va81, va80
    0xa83: va83 = ISZERO va82
    0xa85: va85(0xb6e) = CONST 
    0xa88: JUMPI va85(0xb6e), va83

    Begin block 0xa89
    prev=[0xa7d], succ=[0xb4c, 0xb50]
    =================================
    0xa8a: va8a(0x0) = CONST 
    0xa8c: va8c(0x1) = CONST 
    0xa8e: va8e(0x0) = CONST 
    0xa91: va91 = SLOAD va8c(0x1)
    0xa93: va93(0x100) = CONST 
    0xa96: va96(0x1) = EXP va93(0x100), va8e(0x0)
    0xa98: va98 = DIV va91, va96(0x1)
    0xa99: va99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaae: vaae = AND va99(0xffffffffffffffffffffffffffffffffffffffff), va98
    0xaaf: vaaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac4: vac4 = AND vaaf(0xffffffffffffffffffffffffffffffffffffffff), vaae
    0xac5: vac5(0x70a08231) = CONST 
    0xaca: vaca = ADDRESS 
    0xacb: vacb(0x0) = CONST 
    0xacd: vacd(0x40) = CONST 
    0xacf: vacf = MLOAD vacd(0x40)
    0xad0: vad0(0x20) = CONST 
    0xad2: vad2 = ADD vad0(0x20), vacf
    0xad3: MSTORE vad2, vacb(0x0)
    0xad4: vad4(0x40) = CONST 
    0xad6: vad6 = MLOAD vad4(0x40)
    0xad8: vad8(0xffffffff) = CONST 
    0xadd: vadd(0x70a08231) = AND vad8(0xffffffff), vac5(0x70a08231)
    0xade: vade(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xafc: vafc(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vade(0x100000000000000000000000000000000000000000000000000000000), vadd(0x70a08231)
    0xafe: MSTORE vad6, vafc(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xaff: vaff(0x4) = CONST 
    0xb01: vb01 = ADD vaff(0x4), vad6
    0xb04: vb04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb19: vb19 = AND vb04(0xffffffffffffffffffffffffffffffffffffffff), vaca
    0xb1a: vb1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2f: vb2f = AND vb1a(0xffffffffffffffffffffffffffffffffffffffff), vb19
    0xb31: MSTORE vb01, vb2f
    0xb32: vb32(0x20) = CONST 
    0xb34: vb34 = ADD vb32(0x20), vb01
    0xb38: vb38(0x20) = CONST 
    0xb3a: vb3a(0x40) = CONST 
    0xb3c: vb3c = MLOAD vb3a(0x40)
    0xb3f: vb3f = SUB vb34, vb3c
    0xb41: vb41(0x0) = CONST 
    0xb45: vb45 = EXTCODESIZE vac4
    0xb46: vb46 = ISZERO vb45
    0xb47: vb47 = ISZERO vb46
    0xb48: vb48(0xb50) = CONST 
    0xb4b: JUMPI vb48(0xb50), vb47

    Begin block 0xb4c
    prev=[0xa89], succ=[]
    =================================
    0xb4c: vb4c(0x0) = CONST 
    0xb4f: REVERT vb4c(0x0), vb4c(0x0)

    Begin block 0xb50
    prev=[0xa89], succ=[0xb5d, 0xb61]
    =================================
    0xb51: vb51(0x2c6) = CONST 
    0xb54: vb54 = GAS 
    0xb55: vb55 = SUB vb54, vb51(0x2c6)
    0xb56: vb56 = CALL vb55, vac4, vb41(0x0), vb3c, vb3f, vb3c, vb38(0x20)
    0xb57: vb57 = ISZERO vb56
    0xb58: vb58 = ISZERO vb57
    0xb59: vb59(0xb61) = CONST 
    0xb5c: JUMPI vb59(0xb61), vb58

    Begin block 0xb5d
    prev=[0xb50], succ=[]
    =================================
    0xb5d: vb5d(0x0) = CONST 
    0xb60: REVERT vb5d(0x0), vb5d(0x0)

    Begin block 0xb61
    prev=[0xb50], succ=[0xb6e]
    =================================
    0xb65: vb65(0x40) = CONST 
    0xb67: vb67 = MLOAD vb65(0x40)
    0xb69: vb69 = MLOAD vb67
    0xb6c: vb6c = GT vb69, va8a(0x0)
    0xb6d: vb6d = ISZERO vb6c
    0x71ec: v71ec(0xb6e) = CONST 
    0x720c: JUMP v71ec(0xb6e)

    Begin block 0xb6e
    prev=[0xa7d, 0xb61], succ=[0xb74, 0xb8f]
    =================================
    0xb6e_0x0: vb6e_0 = PHI va83, vb6d
    0xb6f: vb6f = ISZERO vb6e_0
    0xb70: vb70(0xb8f) = CONST 
    0xb73: JUMPI vb70(0xb8f), vb6f

    Begin block 0xb74
    prev=[0xb6e], succ=[0xb8f]
    =================================
    0xb74: vb74(0x1) = CONST 
    0xb76: vb76(0x8) = CONST 
    0xb78: vb78(0x0) = CONST 
    0xb7a: vb7a(0x100) = CONST 
    0xb7d: vb7d(0x1) = EXP vb7a(0x100), vb78(0x0)
    0xb7f: vb7f = SLOAD vb76(0x8)
    0xb81: vb81(0xff) = CONST 
    0xb83: vb83(0xff) = MUL vb81(0xff), vb7d(0x1)
    0xb84: vb84(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb83(0xff)
    0xb85: vb85 = AND vb84(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb7f
    0xb88: vb88(0x0) = ISZERO vb74(0x1)
    0xb89: vb89(0x1) = ISZERO vb88(0x0)
    0xb8a: vb8a(0x1) = MUL vb89(0x1), vb7d(0x1)
    0xb8b: vb8b = OR vb8a(0x1), vb85
    0xb8d: SSTORE vb76(0x8), vb8b
    0x7bec: v7bec(0xb8f) = CONST 
    0x7c0c: JUMP v7bec(0xb8f)

    Begin block 0xb8f
    prev=[0xb6e, 0xb74], succ=[0xb9d, 0x1ce58]
    =================================
    0xb90: vb90(0x4) = CONST 
    0xb92: vb92 = SLOAD vb90(0x4)
    0xb93: vb93(0x5) = CONST 
    0xb95: vb95 = SLOAD vb93(0x5)
    0xb96: vb96 = LT vb95, vb92
    0xb97: vb97 = ISZERO vb96
    0xb98: vb98 = ISZERO vb97
    0xb99: vb99(0x1ce58) = CONST 
    0xb9c: JUMPI vb99(0x1ce58), vb98

    Begin block 0xb9d
    prev=[0xb8f], succ=[0x22cba]
    =================================
    0xb9d: vb9d(0x1) = CONST 
    0xb9f: vb9f(0x8) = CONST 
    0xba1: vba1(0x1) = CONST 
    0xba3: vba3(0x100) = CONST 
    0xba6: vba6(0x100) = EXP vba3(0x100), vba1(0x1)
    0xba8: vba8 = SLOAD vb9f(0x8)
    0xbaa: vbaa(0xff) = CONST 
    0xbac: vbac(0xff00) = MUL vbaa(0xff), vba6(0x100)
    0xbad: vbad(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT vbac(0xff00)
    0xbae: vbae = AND vbad(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vba8
    0xbb1: vbb1(0x0) = ISZERO vb9d(0x1)
    0xbb2: vbb2(0x1) = ISZERO vbb1(0x0)
    0xbb3: vbb3(0x100) = MUL vbb2(0x1), vba6(0x100)
    0xbb4: vbb4 = OR vbb3(0x100), vbae
    0xbb6: SSTORE vb9f(0x8), vbb4
    0x85ec: v85ec(0x22cba) = CONST 
    0x860c: JUMP v85ec(0x22cba)

    Begin block 0x22cba
    prev=[0xb9d], succ=[]
    =================================
    0x22cbb: RETURNPRIVATE va7darg0

    Begin block 0x1ce58
    prev=[0xb8f], succ=[]
    =================================
    0x1ce59: RETURNPRIVATE va7darg0

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[0x101, 0x105]
    =================================
    0xe7: ve7(0x0) = CONST 
    0xea: vea(0x8) = CONST 
    0xec: vec(0x0) = CONST 
    0xef: vef = SLOAD vea(0x8)
    0xf1: vf1(0x100) = CONST 
    0xf4: vf4(0x1) = EXP vf1(0x100), vec(0x0)
    0xf6: vf6 = DIV vef, vf4(0x1)
    0xf7: vf7(0xff) = CONST 
    0xf9: vf9 = AND vf7(0xff), vf6
    0xfa: vfa = ISZERO vf9
    0xfb: vfb = ISZERO vfa
    0xfc: vfc = ISZERO vfb
    0xfd: vfd(0x105) = CONST 
    0x100: JUMPI vfd(0x105), vfc

    Begin block 0x101
    prev=[0xe6], succ=[]
    =================================
    0x101: v101(0x0) = CONST 
    0x104: REVERT v101(0x0), v101(0x0)

    Begin block 0x105
    prev=[0xe6], succ=[0x11e]
    =================================
    0x106: v106 = CALLVALUE 
    0x109: v109(0x11e) = CONST 
    0x10c: v10c(0xf4240) = CONST 
    0x111: v111(0x89f) = CONST 
    0x117: v117(0xffffffff) = CONST 
    0x11c: v11c(0x89f) = AND v117(0xffffffff), v111(0x89f)
    0x11d: v11d_0 = CALLPRIVATE v11c(0x89f), v10c(0xf4240), v106, v109(0x11e)

    Begin block 0x11e
    prev=[0x105], succ=[0x8d2]
    =================================
    0x121: v121(0x135) = CONST 
    0x124: v124(0x2) = CONST 
    0x126: v126 = SLOAD v124(0x2)
    0x128: v128(0x8d2) = CONST 
    0x12e: v12e(0xffffffff) = CONST 
    0x133: v133(0x8d2) = AND v12e(0xffffffff), v128(0x8d2)
    0x134: JUMP v133(0x8d2)

    Begin block 0x8d2
    prev=[0x11e], succ=[0x8df, 0x8e0]
    =================================
    0x8d3: v8d3(0x0) = CONST 
    0x8d9: v8d9 = ISZERO v126
    0x8da: v8da = ISZERO v8d9
    0x8db: v8db(0x8e0) = CONST 
    0x8de: JUMPI v8db(0x8e0), v8da

    Begin block 0x8df
    prev=[0x8d2], succ=[]
    =================================
    0x8df: THROW 

    Begin block 0x8e0
    prev=[0x8d2], succ=[0x135]
    =================================
    0x8e1: v8e1 = DIV v11d_0, v126
    0x8ec: JUMP v121(0x135)

    Begin block 0x135
    prev=[0x8e0], succ=[0x1f9, 0x1fd]
    =================================
    0x139: v139(0x1) = CONST 
    0x13b: v13b(0x0) = CONST 
    0x13e: v13e = SLOAD v139(0x1)
    0x140: v140(0x100) = CONST 
    0x143: v143(0x1) = EXP v140(0x100), v13b(0x0)
    0x145: v145 = DIV v13e, v143(0x1)
    0x146: v146(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b: v15b = AND v146(0xffffffffffffffffffffffffffffffffffffffff), v145
    0x15c: v15c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171: v171 = AND v15c(0xffffffffffffffffffffffffffffffffffffffff), v15b
    0x172: v172(0x70a08231) = CONST 
    0x177: v177 = ADDRESS 
    0x178: v178(0x0) = CONST 
    0x17a: v17a(0x40) = CONST 
    0x17c: v17c = MLOAD v17a(0x40)
    0x17d: v17d(0x20) = CONST 
    0x17f: v17f = ADD v17d(0x20), v17c
    0x180: MSTORE v17f, v178(0x0)
    0x181: v181(0x40) = CONST 
    0x183: v183 = MLOAD v181(0x40)
    0x185: v185(0xffffffff) = CONST 
    0x18a: v18a(0x70a08231) = AND v185(0xffffffff), v172(0x70a08231)
    0x18b: v18b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1a9: v1a9(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v18b(0x100000000000000000000000000000000000000000000000000000000), v18a(0x70a08231)
    0x1ab: MSTORE v183, v1a9(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1ac: v1ac(0x4) = CONST 
    0x1ae: v1ae = ADD v1ac(0x4), v183
    0x1b1: v1b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c6: v1c6 = AND v1b1(0xffffffffffffffffffffffffffffffffffffffff), v177
    0x1c7: v1c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dc: v1dc = AND v1c7(0xffffffffffffffffffffffffffffffffffffffff), v1c6
    0x1de: MSTORE v1ae, v1dc
    0x1df: v1df(0x20) = CONST 
    0x1e1: v1e1 = ADD v1df(0x20), v1ae
    0x1e5: v1e5(0x20) = CONST 
    0x1e7: v1e7(0x40) = CONST 
    0x1e9: v1e9 = MLOAD v1e7(0x40)
    0x1ec: v1ec = SUB v1e1, v1e9
    0x1ee: v1ee(0x0) = CONST 
    0x1f2: v1f2 = EXTCODESIZE v171
    0x1f3: v1f3 = ISZERO v1f2
    0x1f4: v1f4 = ISZERO v1f3
    0x1f5: v1f5(0x1fd) = CONST 
    0x1f8: JUMPI v1f5(0x1fd), v1f4

    Begin block 0x1f9
    prev=[0x135], succ=[]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: REVERT v1f9(0x0), v1f9(0x0)

    Begin block 0x1fd
    prev=[0x135], succ=[0x20a, 0x20e]
    =================================
    0x1fe: v1fe(0x2c6) = CONST 
    0x201: v201 = GAS 
    0x202: v202 = SUB v201, v1fe(0x2c6)
    0x203: v203 = CALL v202, v171, v1ee(0x0), v1e9, v1ec, v1e9, v1e5(0x20)
    0x204: v204 = ISZERO v203
    0x205: v205 = ISZERO v204
    0x206: v206(0x20e) = CONST 
    0x209: JUMPI v206(0x20e), v205

    Begin block 0x20a
    prev=[0x1fd], succ=[]
    =================================
    0x20a: v20a(0x0) = CONST 
    0x20d: REVERT v20a(0x0), v20a(0x0)

    Begin block 0x20e
    prev=[0x1fd], succ=[0x221, 0x225]
    =================================
    0x212: v212(0x40) = CONST 
    0x214: v214 = MLOAD v212(0x40)
    0x216: v216 = MLOAD v214
    0x219: v219 = LT v216, v8e1
    0x21a: v21a = ISZERO v219
    0x21b: v21b = ISZERO v21a
    0x21c: v21c = ISZERO v21b
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x20e], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x20e], succ=[0x23a]
    =================================
    0x226: v226(0x23a) = CONST 
    0x22a: v22a(0x5) = CONST 
    0x22c: v22c = SLOAD v22a(0x5)
    0x22d: v22d(0x8ed) = CONST 
    0x233: v233(0xffffffff) = CONST 
    0x238: v238(0x8ed) = AND v233(0xffffffff), v22d(0x8ed)
    0x239: v239_0 = CALLPRIVATE v238(0x8ed), v106, v22c, v226(0x23a)

    Begin block 0x23a
    prev=[0x225], succ=[0x292]
    =================================
    0x23b: v23b(0x5) = CONST 
    0x23f: SSTORE v23b(0x5), v239_0
    0x241: v241(0x292) = CONST 
    0x245: v245(0x6) = CONST 
    0x247: v247(0x0) = CONST 
    0x249: v249 = CALLER 
    0x24a: v24a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25f: v25f = AND v24a(0xffffffffffffffffffffffffffffffffffffffff), v249
    0x260: v260(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x275: v275 = AND v260(0xffffffffffffffffffffffffffffffffffffffff), v25f
    0x277: MSTORE v247(0x0), v275
    0x278: v278(0x20) = CONST 
    0x27a: v27a(0x20) = ADD v278(0x20), v247(0x0)
    0x27d: MSTORE v27a(0x20), v245(0x6)
    0x27e: v27e(0x20) = CONST 
    0x280: v280(0x40) = ADD v27e(0x20), v27a(0x20)
    0x281: v281(0x0) = CONST 
    0x283: v283 = SHA3 v281(0x0), v280(0x40)
    0x284: v284 = SLOAD v283
    0x285: v285(0x8ed) = CONST 
    0x28b: v28b(0xffffffff) = CONST 
    0x290: v290(0x8ed) = AND v28b(0xffffffff), v285(0x8ed)
    0x291: v291_0 = CALLPRIVATE v290(0x8ed), v106, v284, v241(0x292)

    Begin block 0x292
    prev=[0x23a], succ=[0x327]
    =================================
    0x293: v293(0x6) = CONST 
    0x295: v295(0x0) = CONST 
    0x297: v297 = CALLER 
    0x298: v298(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ad: v2ad = AND v298(0xffffffffffffffffffffffffffffffffffffffff), v297
    0x2ae: v2ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c3: v2c3 = AND v2ae(0xffffffffffffffffffffffffffffffffffffffff), v2ad
    0x2c5: MSTORE v295(0x0), v2c3
    0x2c6: v2c6(0x20) = CONST 
    0x2c8: v2c8(0x20) = ADD v2c6(0x20), v295(0x0)
    0x2cb: MSTORE v2c8(0x20), v293(0x6)
    0x2cc: v2cc(0x20) = CONST 
    0x2ce: v2ce(0x40) = ADD v2cc(0x20), v2c8(0x20)
    0x2cf: v2cf(0x0) = CONST 
    0x2d1: v2d1 = SHA3 v2cf(0x0), v2ce(0x40)
    0x2d4: SSTORE v2d1, v291_0
    0x2d6: v2d6(0x327) = CONST 
    0x2da: v2da(0x7) = CONST 
    0x2dc: v2dc(0x0) = CONST 
    0x2de: v2de = CALLER 
    0x2df: v2df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f4: v2f4 = AND v2df(0xffffffffffffffffffffffffffffffffffffffff), v2de
    0x2f5: v2f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30a: v30a = AND v2f5(0xffffffffffffffffffffffffffffffffffffffff), v2f4
    0x30c: MSTORE v2dc(0x0), v30a
    0x30d: v30d(0x20) = CONST 
    0x30f: v30f(0x20) = ADD v30d(0x20), v2dc(0x0)
    0x312: MSTORE v30f(0x20), v2da(0x7)
    0x313: v313(0x20) = CONST 
    0x315: v315(0x40) = ADD v313(0x20), v30f(0x20)
    0x316: v316(0x0) = CONST 
    0x318: v318 = SHA3 v316(0x0), v315(0x40)
    0x319: v319 = SLOAD v318
    0x31a: v31a(0x8ed) = CONST 
    0x320: v320(0xffffffff) = CONST 
    0x325: v325(0x8ed) = AND v320(0xffffffff), v31a(0x8ed)
    0x326: v326_0 = CALLPRIVATE v325(0x8ed), v8e1, v319, v2d6(0x327)

    Begin block 0x327
    prev=[0x292], succ=[0x4ab, 0x4af]
    =================================
    0x328: v328(0x7) = CONST 
    0x32a: v32a(0x0) = CONST 
    0x32c: v32c = CALLER 
    0x32d: v32d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x342: v342 = AND v32d(0xffffffffffffffffffffffffffffffffffffffff), v32c
    0x343: v343(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x358: v358 = AND v343(0xffffffffffffffffffffffffffffffffffffffff), v342
    0x35a: MSTORE v32a(0x0), v358
    0x35b: v35b(0x20) = CONST 
    0x35d: v35d(0x20) = ADD v35b(0x20), v32a(0x0)
    0x360: MSTORE v35d(0x20), v328(0x7)
    0x361: v361(0x20) = CONST 
    0x363: v363(0x40) = ADD v361(0x20), v35d(0x20)
    0x364: v364(0x0) = CONST 
    0x366: v366 = SHA3 v364(0x0), v363(0x40)
    0x369: SSTORE v366, v326_0
    0x36b: v36b(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x38c: v38c = CALLER 
    0x38e: v38e(0x1) = CONST 
    0x390: v390(0x40) = CONST 
    0x392: v392 = MLOAD v390(0x40)
    0x395: v395(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aa: v3aa = AND v395(0xffffffffffffffffffffffffffffffffffffffff), v38c
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c0: v3c0 = AND v3ab(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0x3c2: MSTORE v392, v3c0
    0x3c3: v3c3(0x20) = CONST 
    0x3c5: v3c5 = ADD v3c3(0x20), v392
    0x3c8: MSTORE v3c5, v106
    0x3c9: v3c9(0x20) = CONST 
    0x3cb: v3cb = ADD v3c9(0x20), v3c5
    0x3cd: v3cd(0x0) = ISZERO v38e(0x1)
    0x3ce: v3ce(0x1) = ISZERO v3cd(0x0)
    0x3cf: v3cf(0x0) = ISZERO v3ce(0x1)
    0x3d0: v3d0(0x1) = ISZERO v3cf(0x0)
    0x3d2: MSTORE v3cb, v3d0(0x1)
    0x3d3: v3d3(0x20) = CONST 
    0x3d5: v3d5 = ADD v3d3(0x20), v3cb
    0x3db: v3db(0x40) = CONST 
    0x3dd: v3dd = MLOAD v3db(0x40)
    0x3e0: v3e0 = SUB v3d5, v3dd
    0x3e2: LOG1 v3dd, v3e0, v36b(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x3e3: v3e3(0x1) = CONST 
    0x3e5: v3e5(0x0) = CONST 
    0x3e8: v3e8 = SLOAD v3e3(0x1)
    0x3ea: v3ea(0x100) = CONST 
    0x3ed: v3ed(0x1) = EXP v3ea(0x100), v3e5(0x0)
    0x3ef: v3ef = DIV v3e8, v3ed(0x1)
    0x3f0: v3f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x405: v405 = AND v3f0(0xffffffffffffffffffffffffffffffffffffffff), v3ef
    0x406: v406(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41b: v41b = AND v406(0xffffffffffffffffffffffffffffffffffffffff), v405
    0x41c: v41c(0xa9059cbb) = CONST 
    0x421: v421 = CALLER 
    0x423: v423(0x0) = CONST 
    0x425: v425(0x40) = CONST 
    0x427: v427 = MLOAD v425(0x40)
    0x428: v428(0x20) = CONST 
    0x42a: v42a = ADD v428(0x20), v427
    0x42b: MSTORE v42a, v423(0x0)
    0x42c: v42c(0x40) = CONST 
    0x42e: v42e = MLOAD v42c(0x40)
    0x430: v430(0xffffffff) = CONST 
    0x435: v435(0xa9059cbb) = AND v430(0xffffffff), v41c(0xa9059cbb)
    0x436: v436(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x454: v454(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v436(0x100000000000000000000000000000000000000000000000000000000), v435(0xa9059cbb)
    0x456: MSTORE v42e, v454(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x457: v457(0x4) = CONST 
    0x459: v459 = ADD v457(0x4), v42e
    0x45c: v45c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x471: v471 = AND v45c(0xffffffffffffffffffffffffffffffffffffffff), v421
    0x472: v472(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x487: v487 = AND v472(0xffffffffffffffffffffffffffffffffffffffff), v471
    0x489: MSTORE v459, v487
    0x48a: v48a(0x20) = CONST 
    0x48c: v48c = ADD v48a(0x20), v459
    0x48f: MSTORE v48c, v8e1
    0x490: v490(0x20) = CONST 
    0x492: v492 = ADD v490(0x20), v48c
    0x497: v497(0x20) = CONST 
    0x499: v499(0x40) = CONST 
    0x49b: v49b = MLOAD v499(0x40)
    0x49e: v49e = SUB v492, v49b
    0x4a0: v4a0(0x0) = CONST 
    0x4a4: v4a4 = EXTCODESIZE v41b
    0x4a5: v4a5 = ISZERO v4a4
    0x4a6: v4a6 = ISZERO v4a5
    0x4a7: v4a7(0x4af) = CONST 
    0x4aa: JUMPI v4a7(0x4af), v4a6

    Begin block 0x4ab
    prev=[0x327], succ=[]
    =================================
    0x4ab: v4ab(0x0) = CONST 
    0x4ae: REVERT v4ab(0x0), v4ab(0x0)

    Begin block 0x4af
    prev=[0x327], succ=[0x4bc, 0x4c0]
    =================================
    0x4b0: v4b0(0x2c6) = CONST 
    0x4b3: v4b3 = GAS 
    0x4b4: v4b4 = SUB v4b3, v4b0(0x2c6)
    0x4b5: v4b5 = CALL v4b4, v41b, v4a0(0x0), v49b, v49e, v49b, v497(0x20)
    0x4b6: v4b6 = ISZERO v4b5
    0x4b7: v4b7 = ISZERO v4b6
    0x4b8: v4b8(0x4c0) = CONST 
    0x4bb: JUMPI v4b8(0x4c0), v4b7

    Begin block 0x4bc
    prev=[0x4af], succ=[]
    =================================
    0x4bc: v4bc(0x0) = CONST 
    0x4bf: REVERT v4bc(0x0), v4bc(0x0)

    Begin block 0x4c0
    prev=[0x4af], succ=[0x4d3]
    =================================
    0x4c4: v4c4(0x40) = CONST 
    0x4c6: v4c6 = MLOAD v4c4(0x40)
    0x4c8: v4c8 = MLOAD v4c6
    0x4cc: v4cc(0x4d3) = CONST 
    0x4cf: v4cf(0x90b) = CONST 
    0x4d2: CALLPRIVATE v4cf(0x90b), v4cc(0x4d3)

    Begin block 0x4d3
    prev=[0x4c0], succ=[]
    =================================
    0x4d6: STOP 

}

