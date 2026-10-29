// ---- Gigahorse recovered facts ----
// Contract: b04_contract_110
// Public functions (7):
//   fallback()  [0x00000000]
//   getFinalBlock()  [0xd31cca93]
//   getMiner()  [0x302c11ca]
//   getPayment()  [0xbb328a7d]
//   getTarget()  [0xf00e6a2a]
//   getTargetAmount()  [0x91ac4b88]
//   payout()  [0x63bd1d4a]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x10466]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xbe66: vbe66(0x10466) = CONST 
    0xbe86: JUMPI vbe66(0x10466), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x10e66]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x302c11ca) = CONST 
    0x3c: v3c = EQ v37(0x302c11ca), v35
    0xc866: vc866(0x10e66) = CONST 
    0xc886: JUMPI vc866(0x10e66), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x11866]
    =================================
    0x42: v42(0x63bd1d4a) = CONST 
    0x47: v47 = EQ v42(0x63bd1d4a), v35
    0xd266: vd266(0x11866) = CONST 
    0xd286: JUMPI vd266(0x11866), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x12266]
    =================================
    0x4d: v4d(0x91ac4b88) = CONST 
    0x52: v52 = EQ v4d(0x91ac4b88), v35
    0xdc66: vdc66(0x12266) = CONST 
    0xdc86: JUMPI vdc66(0x12266), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x12c66]
    =================================
    0x58: v58(0xbb328a7d) = CONST 
    0x5d: v5d = EQ v58(0xbb328a7d), v35
    0xe666: ve666(0x12c66) = CONST 
    0xe686: JUMPI ve666(0x12c66), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x13666]
    =================================
    0x63: v63(0xd31cca93) = CONST 
    0x68: v68 = EQ v63(0xd31cca93), v35
    0xf066: vf066(0x13666) = CONST 
    0xf086: JUMPI vf066(0x13666), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x10466, 0x14066]
    =================================
    0x6e: v6e(0xf00e6a2a) = CONST 
    0x73: v73 = EQ v6e(0xf00e6a2a), v35
    0xfa66: vfa66(0x14066) = CONST 
    0xfa86: JUMPI vfa66(0x14066), v73

    Begin block 0x10466
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x10486: v10486(0x78) = CONST 
    0x104a6: CALLPRIVATE v10486(0x78)

    Begin block 0x14066
    prev=[0x6d], succ=[]
    =================================
    0x14086: v14086(0x3e5) = CONST 
    0x140a6: CALLPRIVATE v14086(0x3e5)

    Begin block 0x13666
    prev=[0x62], succ=[]
    =================================
    0x13686: v13686(0x3ba) = CONST 
    0x136a6: CALLPRIVATE v13686(0x3ba)

    Begin block 0x12c66
    prev=[0x57], succ=[]
    =================================
    0x12c86: v12c86(0x38f) = CONST 
    0x12ca6: CALLPRIVATE v12c86(0x38f)

    Begin block 0x12266
    prev=[0x4c], succ=[]
    =================================
    0x12286: v12286(0x364) = CONST 
    0x122a6: CALLPRIVATE v12286(0x364)

    Begin block 0x11866
    prev=[0x41], succ=[]
    =================================
    0x11886: v11886(0x34d) = CONST 
    0x118a6: CALLPRIVATE v11886(0x34d)

    Begin block 0x10e66
    prev=[0xd], succ=[]
    =================================
    0x10e86: v10e86(0x2f6) = CONST 
    0x10ea6: CALLPRIVATE v10e86(0x2f6)

}

function getMiner()() public {
    Begin block 0x2f6
    prev=[], succ=[0x2fe, 0x302]
    =================================
    0x2f7: v2f7 = CALLVALUE 
    0x2f9: v2f9 = ISZERO v2f7
    0x2fa: v2fa(0x302) = CONST 
    0x2fd: JUMPI v2fa(0x302), v2f9

    Begin block 0x2fe
    prev=[0x2f6], succ=[]
    =================================
    0x2fe: v2fe(0x0) = CONST 
    0x301: REVERT v2fe(0x0), v2fe(0x0)

    Begin block 0x302
    prev=[0x2f6], succ=[0x7d3]
    =================================
    0x304: v304(0x30b) = CONST 
    0x307: v307(0x7d3) = CONST 
    0x30a: JUMP v307(0x7d3)

    Begin block 0x7d3
    prev=[0x302], succ=[0x30b]
    =================================
    0x7d4: v7d4(0x0) = CONST 
    0x7d6: v7d6(0x4) = CONST 
    0x7d8: v7d8(0x0) = CONST 
    0x7db: v7db = SLOAD v7d6(0x4)
    0x7dd: v7dd(0x100) = CONST 
    0x7e0: v7e0(0x1) = EXP v7dd(0x100), v7d8(0x0)
    0x7e2: v7e2 = DIV v7db, v7e0(0x1)
    0x7e3: v7e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f8: v7f8 = AND v7e3(0xffffffffffffffffffffffffffffffffffffffff), v7e2
    0x7fc: JUMP v304(0x30b)

    Begin block 0x30b
    prev=[0x7d3], succ=[]
    =================================
    0x30c: v30c(0x40) = CONST 
    0x30e: v30e = MLOAD v30c(0x40)
    0x311: v311(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x326: v326 = AND v311(0xffffffffffffffffffffffffffffffffffffffff), v7f8
    0x327: v327(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33c: v33c = AND v327(0xffffffffffffffffffffffffffffffffffffffff), v326
    0x33e: MSTORE v30e, v33c
    0x33f: v33f(0x20) = CONST 
    0x341: v341 = ADD v33f(0x20), v30e
    0x345: v345(0x40) = CONST 
    0x347: v347 = MLOAD v345(0x40)
    0x34a: v34a = SUB v341, v347
    0x34c: RETURN v347, v34a

}

function payout()() public {
    Begin block 0x34d
    prev=[], succ=[0x355, 0x359]
    =================================
    0x34e: v34e = CALLVALUE 
    0x350: v350 = ISZERO v34e
    0x351: v351(0x359) = CONST 
    0x354: JUMPI v351(0x359), v350

    Begin block 0x355
    prev=[0x34d], succ=[]
    =================================
    0x355: v355(0x0) = CONST 
    0x358: REVERT v355(0x0), v355(0x0)

    Begin block 0x359
    prev=[0x34d], succ=[0x362]
    =================================
    0x35b: v35b(0x362) = CONST 
    0x35e: v35e(0x410) = CONST 
    0x361: CALLPRIVATE v35e(0x410), v35b(0x362)

    Begin block 0x362
    prev=[0x359], succ=[]
    =================================
    0x363: STOP 

}

function getTargetAmount()() public {
    Begin block 0x364
    prev=[], succ=[0x36c, 0x370]
    =================================
    0x365: v365 = CALLVALUE 
    0x367: v367 = ISZERO v365
    0x368: v368(0x370) = CONST 
    0x36b: JUMPI v368(0x370), v367

    Begin block 0x36c
    prev=[0x364], succ=[]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36f: REVERT v36c(0x0), v36c(0x0)

    Begin block 0x370
    prev=[0x364], succ=[0x7fd]
    =================================
    0x372: v372(0x379) = CONST 
    0x375: v375(0x7fd) = CONST 
    0x378: JUMP v375(0x7fd)

    Begin block 0x7fd
    prev=[0x370], succ=[0x379]
    =================================
    0x7fe: v7fe(0x0) = CONST 
    0x800: v800(0x1) = CONST 
    0x802: v802 = SLOAD v800(0x1)
    0x806: JUMP v372(0x379)

    Begin block 0x379
    prev=[0x7fd], succ=[]
    =================================
    0x37a: v37a(0x40) = CONST 
    0x37c: v37c = MLOAD v37a(0x40)
    0x380: MSTORE v37c, v802
    0x381: v381(0x20) = CONST 
    0x383: v383 = ADD v381(0x20), v37c
    0x387: v387(0x40) = CONST 
    0x389: v389 = MLOAD v387(0x40)
    0x38c: v38c = SUB v383, v389
    0x38e: RETURN v389, v38c

}

function getPayment()() public {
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
    0x3a0: v3a0(0x807) = CONST 
    0x3a3: v3a3_0 = CALLPRIVATE v3a0(0x807), v39d(0x3a4)

    Begin block 0x3a4
    prev=[0x39b], succ=[]
    =================================
    0x3a5: v3a5(0x40) = CONST 
    0x3a7: v3a7 = MLOAD v3a5(0x40)
    0x3ab: MSTORE v3a7, v3a3_0
    0x3ac: v3ac(0x20) = CONST 
    0x3ae: v3ae = ADD v3ac(0x20), v3a7
    0x3b2: v3b2(0x40) = CONST 
    0x3b4: v3b4 = MLOAD v3b2(0x40)
    0x3b7: v3b7 = SUB v3ae, v3b4
    0x3b9: RETURN v3b4, v3b7

}

function getFinalBlock()() public {
    Begin block 0x3ba
    prev=[], succ=[0x3c2, 0x3c6]
    =================================
    0x3bb: v3bb = CALLVALUE 
    0x3bd: v3bd = ISZERO v3bb
    0x3be: v3be(0x3c6) = CONST 
    0x3c1: JUMPI v3be(0x3c6), v3bd

    Begin block 0x3c2
    prev=[0x3ba], succ=[]
    =================================
    0x3c2: v3c2(0x0) = CONST 
    0x3c5: REVERT v3c2(0x0), v3c2(0x0)

    Begin block 0x3c6
    prev=[0x3ba], succ=[0x3cf]
    =================================
    0x3c8: v3c8(0x3cf) = CONST 
    0x3cb: v3cb(0x835) = CONST 
    0x3ce: v3ce_0 = CALLPRIVATE v3cb(0x835), v3c8(0x3cf)

    Begin block 0x3cf
    prev=[0x3c6], succ=[]
    =================================
    0x3d0: v3d0(0x40) = CONST 
    0x3d2: v3d2 = MLOAD v3d0(0x40)
    0x3d6: MSTORE v3d2, v3ce_0
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9 = ADD v3d7(0x20), v3d2
    0x3dd: v3dd(0x40) = CONST 
    0x3df: v3df = MLOAD v3dd(0x40)
    0x3e2: v3e2 = SUB v3d9, v3df
    0x3e4: RETURN v3df, v3e2

}

function getTarget()() public {
    Begin block 0x3e5
    prev=[], succ=[0x3ed, 0x3f1]
    =================================
    0x3e6: v3e6 = CALLVALUE 
    0x3e8: v3e8 = ISZERO v3e6
    0x3e9: v3e9(0x3f1) = CONST 
    0x3ec: JUMPI v3e9(0x3f1), v3e8

    Begin block 0x3ed
    prev=[0x3e5], succ=[]
    =================================
    0x3ed: v3ed(0x0) = CONST 
    0x3f0: REVERT v3ed(0x0), v3ed(0x0)

    Begin block 0x3f1
    prev=[0x3e5], succ=[0x83f]
    =================================
    0x3f3: v3f3(0x3fa) = CONST 
    0x3f6: v3f6(0x83f) = CONST 
    0x3f9: JUMP v3f6(0x83f)

    Begin block 0x83f
    prev=[0x3f1], succ=[0x3fa]
    =================================
    0x840: v840(0x0) = CONST 
    0x842: v842(0x5) = CONST 
    0x844: v844 = SLOAD v842(0x5)
    0x848: JUMP v3f3(0x3fa)

    Begin block 0x3fa
    prev=[0x83f], succ=[]
    =================================
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x401: MSTORE v3fd, v844
    0x402: v402(0x20) = CONST 
    0x404: v404 = ADD v402(0x20), v3fd
    0x408: v408(0x40) = CONST 
    0x40a: v40a = MLOAD v408(0x40)
    0x40d: v40d = SUB v404, v40a
    0x40f: RETURN v40a, v40d

}

function 0x410(v410arg0) private {
    Begin block 0x410
    prev=[], succ=[0x849]
    =================================
    0x411: v411(0x418) = CONST 
    0x414: v414(0x849) = CONST 
    0x417: JUMP v414(0x849)

    Begin block 0x849
    prev=[0x410], succ=[0x853]
    =================================
    0x84a: v84a(0x0) = CONST 
    0x84c: v84c(0x853) = CONST 
    0x84f: v84f(0x835) = CONST 
    0x852: v852_0 = CALLPRIVATE v84f(0x835), v84c(0x853)

    Begin block 0x853
    prev=[0x849], succ=[0x418]
    =================================
    0x854: v854 = NUMBER 
    0x855: v855 = LT v854, v852_0
    0x856: v856 = ISZERO v855
    0x85a: JUMP v411(0x418)

    Begin block 0x418
    prev=[0x853], succ=[0x41f, 0x423]
    =================================
    0x419: v419 = ISZERO v856
    0x41a: v41a = ISZERO v419
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x418], succ=[0x5ee0]
    =================================
    0x41f: v41f(0x5ee0) = CONST 
    0x422: JUMP v41f(0x5ee0)

    Begin block 0x5ee0
    prev=[0x41f], succ=[]
    =================================
    0x5ee1: RETURNPRIVATE v410arg0

    Begin block 0x423
    prev=[0x418], succ=[0x85b]
    =================================
    0x424: v424(0x42b) = CONST 
    0x427: v427(0x85b) = CONST 
    0x42a: JUMP v427(0x85b)

    Begin block 0x85b
    prev=[0x423], succ=[0x868]
    =================================
    0x85c: v85c(0x0) = CONST 
    0x85e: v85e(0x2af8) = CONST 
    0x861: v861(0x868) = CONST 
    0x864: v864(0x835) = CONST 
    0x867: v867_0 = CALLPRIVATE v864(0x835), v861(0x868)

    Begin block 0x868
    prev=[0x85b], succ=[0x42b]
    =================================
    0x869: v869 = ADD v867_0, v85e(0x2af8)
    0x86a: v86a = NUMBER 
    0x86b: v86b = LT v86a, v869
    0x86c: v86c = ISZERO v86b
    0x870: JUMP v424(0x42b)

    Begin block 0x42b
    prev=[0x868], succ=[0x431, 0x502]
    =================================
    0x42c: v42c = ISZERO v86c
    0x42d: v42d(0x502) = CONST 
    0x430: JUMPI v42d(0x502), v42c

    Begin block 0x431
    prev=[0x42b], succ=[0x475]
    =================================
    0x431: v431(0x0) = CONST 
    0x435: v435 = SLOAD v431(0x0)
    0x437: v437(0x100) = CONST 
    0x43a: v43a(0x1) = EXP v437(0x100), v431(0x0)
    0x43c: v43c = DIV v435, v43a(0x1)
    0x43d: v43d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x452: v452 = AND v43d(0xffffffffffffffffffffffffffffffffffffffff), v43c
    0x453: v453(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x468: v468 = AND v453(0xffffffffffffffffffffffffffffffffffffffff), v452
    0x469: v469(0x8fc) = CONST 
    0x46c: v46c(0x2) = CONST 
    0x46e: v46e(0x475) = CONST 
    0x471: v471(0x72c) = CONST 
    0x474: v474_0 = CALLPRIVATE v471(0x72c), v46e(0x475)

    Begin block 0x475
    prev=[0x431], succ=[0x47d, 0x47e]
    =================================
    0x477: v477 = ISZERO v46c(0x2)
    0x478: v478 = ISZERO v477
    0x479: v479(0x47e) = CONST 
    0x47c: JUMPI v479(0x47e), v478

    Begin block 0x47d
    prev=[0x475], succ=[]
    =================================
    0x47d: THROW 

    Begin block 0x47e
    prev=[0x475], succ=[0x4a1, 0x4aa]
    =================================
    0x47f: v47f = DIV v474_0, v46c(0x2)
    0x482: v482 = ISZERO v47f
    0x483: v483 = MUL v482, v469(0x8fc)
    0x485: v485(0x40) = CONST 
    0x487: v487 = MLOAD v485(0x40)
    0x488: v488(0x0) = CONST 
    0x48a: v48a(0x40) = CONST 
    0x48c: v48c = MLOAD v48a(0x40)
    0x48f: v48f = SUB v487, v48c
    0x494: v494 = CALL v483, v468, v47f, v48c, v48f, v48c, v488(0x0)
    0x49a: v49a = ISZERO v494
    0x49c: v49c = ISZERO v49a
    0x49d: v49d(0x4aa) = CONST 
    0x4a0: JUMPI v49d(0x4aa), v49c

    Begin block 0x4a1
    prev=[0x47e], succ=[]
    =================================
    0x4a1: v4a1 = RETURNDATASIZE 
    0x4a2: v4a2(0x0) = CONST 
    0x4a5: RETURNDATACOPY v4a2(0x0), v4a2(0x0), v4a1
    0x4a6: v4a6 = RETURNDATASIZE 
    0x4a7: v4a7(0x0) = CONST 
    0x4a9: REVERT v4a7(0x0), v4a6

    Begin block 0x4aa
    prev=[0x47e], succ=[0x4b8, 0x4b9]
    =================================
    0x4ac: v4ac(0x2) = CONST 
    0x4ae: v4ae(0x1) = CONST 
    0x4b0: v4b0 = SLOAD v4ae(0x1)
    0x4b2: v4b2(0x0) = ISZERO v4ac(0x2)
    0x4b3: v4b3(0x1) = ISZERO v4b2(0x0)
    0x4b4: v4b4(0x4b9) = CONST 
    0x4b7: JUMPI v4b4(0x4b9), v4b3(0x1)

    Begin block 0x4b8
    prev=[0x4aa], succ=[]
    =================================
    0x4b8: THROW 

    Begin block 0x4b9
    prev=[0x4aa], succ=[0x5f01]
    =================================
    0x4ba: v4ba = DIV v4b0, v4ac(0x2)
    0x4bb: v4bb(0x1) = CONST 
    0x4bf: SSTORE v4bb(0x1), v4ba
    0x4c1: v4c1(0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e2: v4e2(0x5) = CONST 
    0x4e6: SSTORE v4e2(0x5), v4c1(0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x4e8: v4e8(0x2af8) = CONST 
    0x4eb: v4eb = NUMBER 
    0x4ec: v4ec = SUB v4eb, v4e8(0x2af8)
    0x4ed: v4ed(0x3) = CONST 
    0x4f1: SSTORE v4ed(0x3), v4ec
    0x4f3: v4f3(0x2af8) = CONST 
    0x4f6: v4f6 = NUMBER 
    0x4f7: v4f7 = ADD v4f6, v4f3(0x2af8)
    0x4f8: v4f8(0x2) = CONST 
    0x4fc: SSTORE v4f8(0x2), v4f7
    0x4fe: v4fe(0x5f01) = CONST 
    0x501: JUMP v4fe(0x5f01)

    Begin block 0x5f01
    prev=[0x4b9], succ=[]
    =================================
    0x5f02: RETURNPRIVATE v410arg0

    Begin block 0x502
    prev=[0x42b], succ=[0x50c]
    =================================
    0x503: v503(0x0) = CONST 
    0x505: v505(0x50c) = CONST 
    0x508: v508(0x72c) = CONST 
    0x50b: v50b_0 = CALLPRIVATE v508(0x72c), v505(0x50c)

    Begin block 0x50c
    prev=[0x502], succ=[0x518]
    =================================
    0x50f: v50f(0x0) = CONST 
    0x511: v511(0x518) = CONST 
    0x514: v514(0x807) = CONST 
    0x517: v517_0 = CALLPRIVATE v514(0x807), v511(0x518)

    Begin block 0x518
    prev=[0x50c], succ=[0x527, 0x528]
    =================================
    0x51b: v51b(0x0) = CONST 
    0x51d: v51d(0x8) = CONST 
    0x521: v521(0x0) = ISZERO v51d(0x8)
    0x522: v522(0x1) = ISZERO v521(0x0)
    0x523: v523(0x528) = CONST 
    0x526: JUMPI v523(0x528), v522(0x1)

    Begin block 0x527
    prev=[0x518], succ=[]
    =================================
    0x527: THROW 

    Begin block 0x528
    prev=[0x518], succ=[0x58a, 0x593]
    =================================
    0x529: v529 = DIV v50b_0, v51d(0x8)
    0x52c: v52c(0x4) = CONST 
    0x52e: v52e(0x0) = CONST 
    0x531: v531 = SLOAD v52c(0x4)
    0x533: v533(0x100) = CONST 
    0x536: v536(0x1) = EXP v533(0x100), v52e(0x0)
    0x538: v538 = DIV v531, v536(0x1)
    0x539: v539(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54e: v54e = AND v539(0xffffffffffffffffffffffffffffffffffffffff), v538
    0x54f: v54f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x564: v564 = AND v54f(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x565: v565(0x8fc) = CONST 
    0x56b: v56b = ISZERO v517_0
    0x56c: v56c = MUL v56b, v565(0x8fc)
    0x56e: v56e(0x40) = CONST 
    0x570: v570 = MLOAD v56e(0x40)
    0x571: v571(0x0) = CONST 
    0x573: v573(0x40) = CONST 
    0x575: v575 = MLOAD v573(0x40)
    0x578: v578 = SUB v570, v575
    0x57d: v57d = CALL v56c, v564, v517_0, v575, v578, v575, v571(0x0)
    0x583: v583 = ISZERO v57d
    0x585: v585 = ISZERO v583
    0x586: v586(0x593) = CONST 
    0x589: JUMPI v586(0x593), v585

    Begin block 0x58a
    prev=[0x528], succ=[]
    =================================
    0x58a: v58a = RETURNDATASIZE 
    0x58b: v58b(0x0) = CONST 
    0x58e: RETURNDATACOPY v58b(0x0), v58b(0x0), v58a
    0x58f: v58f = RETURNDATASIZE 
    0x590: v590(0x0) = CONST 
    0x592: REVERT v590(0x0), v58f

    Begin block 0x593
    prev=[0x528], succ=[0x5f2, 0x5fb]
    =================================
    0x595: v595(0x0) = CONST 
    0x599: v599 = SLOAD v595(0x0)
    0x59b: v59b(0x100) = CONST 
    0x59e: v59e(0x1) = EXP v59b(0x100), v595(0x0)
    0x5a0: v5a0 = DIV v599, v59e(0x1)
    0x5a1: v5a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b6: v5b6 = AND v5a1(0xffffffffffffffffffffffffffffffffffffffff), v5a0
    0x5b7: v5b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5cc: v5cc = AND v5b7(0xffffffffffffffffffffffffffffffffffffffff), v5b6
    0x5cd: v5cd(0x8fc) = CONST 
    0x5d3: v5d3 = ISZERO v529
    0x5d4: v5d4 = MUL v5d3, v5cd(0x8fc)
    0x5d6: v5d6(0x40) = CONST 
    0x5d8: v5d8 = MLOAD v5d6(0x40)
    0x5d9: v5d9(0x0) = CONST 
    0x5db: v5db(0x40) = CONST 
    0x5dd: v5dd = MLOAD v5db(0x40)
    0x5e0: v5e0 = SUB v5d8, v5dd
    0x5e5: v5e5 = CALL v5d4, v5cc, v529, v5dd, v5e0, v5dd, v5d9(0x0)
    0x5eb: v5eb = ISZERO v5e5
    0x5ed: v5ed = ISZERO v5eb
    0x5ee: v5ee(0x5fb) = CONST 
    0x5f1: JUMPI v5ee(0x5fb), v5ed

    Begin block 0x5f2
    prev=[0x593], succ=[]
    =================================
    0x5f2: v5f2 = RETURNDATASIZE 
    0x5f3: v5f3(0x0) = CONST 
    0x5f6: RETURNDATACOPY v5f3(0x0), v5f3(0x0), v5f2
    0x5f7: v5f7 = RETURNDATASIZE 
    0x5f8: v5f8(0x0) = CONST 
    0x5fa: REVERT v5f8(0x0), v5f7

    Begin block 0x5fb
    prev=[0x593], succ=[0x694, 0x695]
    =================================
    0x5fd: v5fd(0x85614384dd52aa71c3b02d6986abe55274cb38b9b13fc323db17de1b950c2727) = CONST 
    0x61e: v61e(0x4) = CONST 
    0x620: v620(0x0) = CONST 
    0x623: v623 = SLOAD v61e(0x4)
    0x625: v625(0x100) = CONST 
    0x628: v628(0x1) = EXP v625(0x100), v620(0x0)
    0x62a: v62a = DIV v623, v628(0x1)
    0x62b: v62b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x640: v640 = AND v62b(0xffffffffffffffffffffffffffffffffffffffff), v62a
    0x642: v642(0x40) = CONST 
    0x644: v644 = MLOAD v642(0x40)
    0x647: v647(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x65c: v65c = AND v647(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x65d: v65d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x672: v672 = AND v65d(0xffffffffffffffffffffffffffffffffffffffff), v65c
    0x674: MSTORE v644, v672
    0x675: v675(0x20) = CONST 
    0x677: v677 = ADD v675(0x20), v644
    0x67a: MSTORE v677, v517_0
    0x67b: v67b(0x20) = CONST 
    0x67d: v67d = ADD v67b(0x20), v677
    0x682: v682(0x40) = CONST 
    0x684: v684 = MLOAD v682(0x40)
    0x687: v687 = SUB v67d, v684
    0x689: LOG1 v684, v687, v5fd(0x85614384dd52aa71c3b02d6986abe55274cb38b9b13fc323db17de1b950c2727)
    0x68a: v68a(0x40) = CONST 
    0x68e: v68e(0x0) = ISZERO v68a(0x40)
    0x68f: v68f(0x1) = ISZERO v68e(0x0)
    0x690: v690(0x695) = CONST 
    0x693: JUMPI v690(0x695), v68f(0x1)

    Begin block 0x694
    prev=[0x5fb], succ=[]
    =================================
    0x694: THROW 

    Begin block 0x695
    prev=[0x5fb], succ=[0x5f22]
    =================================
    0x696: v696 = DIV v50b_0, v68a(0x40)
    0x697: v697(0x1) = CONST 
    0x69b: SSTORE v697(0x1), v696
    0x69d: v69d(0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6be: v6be(0x5) = CONST 
    0x6c2: SSTORE v6be(0x5), v69d(0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x6c4: v6c4(0x2af8) = CONST 
    0x6c7: v6c7 = NUMBER 
    0x6c8: v6c8 = SUB v6c7, v6c4(0x2af8)
    0x6c9: v6c9(0x3) = CONST 
    0x6cd: SSTORE v6c9(0x3), v6c8
    0x6cf: v6cf(0x2af8) = CONST 
    0x6d2: v6d2 = NUMBER 
    0x6d3: v6d3 = ADD v6d2, v6cf(0x2af8)
    0x6d4: v6d4(0x2) = CONST 
    0x6d8: SSTORE v6d4(0x2), v6d3
    0x6da: v6da(0xd42cacab4700e77b08a2d33cc97d95a9cb985cdfca3a206cfa4990da46dd1813) = CONST 
    0x6fb: v6fb(0x1) = CONST 
    0x6fd: v6fd = SLOAD v6fb(0x1)
    0x6fe: v6fe(0x5) = CONST 
    0x700: v700 = SLOAD v6fe(0x5)
    0x701: v701(0x2) = CONST 
    0x703: v703 = SLOAD v701(0x2)
    0x704: v704(0x40) = CONST 
    0x706: v706 = MLOAD v704(0x40)
    0x70a: MSTORE v706, v6fd
    0x70b: v70b(0x20) = CONST 
    0x70d: v70d = ADD v70b(0x20), v706
    0x710: MSTORE v70d, v700
    0x711: v711(0x20) = CONST 
    0x713: v713 = ADD v711(0x20), v70d
    0x716: MSTORE v713, v703
    0x717: v717(0x20) = CONST 
    0x719: v719 = ADD v717(0x20), v713
    0x71f: v71f(0x40) = CONST 
    0x721: v721 = MLOAD v71f(0x40)
    0x724: v724 = SUB v719, v721
    0x726: LOG1 v721, v724, v6da(0xd42cacab4700e77b08a2d33cc97d95a9cb985cdfca3a206cfa4990da46dd1813)
    0x2f40: v2f40(0x5f22) = CONST 
    0x2f60: JUMP v2f40(0x5f22)

    Begin block 0x5f22
    prev=[0x695], succ=[]
    =================================
    0x5f23: RETURNPRIVATE v410arg0

}

function 0x72c(v72carg0) private {
    Begin block 0x72c
    prev=[], succ=[]
    =================================
    0x72d: v72d(0x0) = CONST 
    0x72f: v72f = CALLVALUE 
    0x730: v730 = ADDRESS 
    0x731: v731(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x746: v746 = AND v731(0xffffffffffffffffffffffffffffffffffffffff), v730
    0x747: v747 = BALANCE v746
    0x748: v748 = SUB v747, v72f
    0x74c: RETURNPRIVATE v72carg0, v748

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[0xae, 0xb2]
    =================================
    0x79: v79 = ORIGIN 
    0x7a: v7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f: v8f = AND v7a(0xffffffffffffffffffffffffffffffffffffffff), v79
    0x90: v90 = CALLER 
    0x91: v91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6: va6 = AND v91(0xffffffffffffffffffffffffffffffffffffffff), v90
    0xa7: va7 = EQ va6, v8f
    0xa8: va8 = ISZERO va7
    0xa9: va9 = ISZERO va8
    0xaa: vaa(0xb2) = CONST 
    0xad: JUMPI vaa(0xb2), va9

    Begin block 0xae
    prev=[0x78], succ=[0x2f4]
    =================================
    0xae: vae(0x2f4) = CONST 
    0xb1: JUMP vae(0x2f4)

    Begin block 0x2f4
    prev=[0xae, 0x178, 0x2ef], succ=[]
    =================================
    0x2f5: STOP 

    Begin block 0xb2
    prev=[0x78], succ=[0xba]
    =================================
    0xb3: vb3(0xba) = CONST 
    0xb6: vb6(0x410) = CONST 
    0xb9: CALLPRIVATE vb6(0x410), vb3(0xba)

    Begin block 0xba
    prev=[0xb2], succ=[0xc4]
    =================================
    0xbb: vbb(0x0) = CONST 
    0xbd: vbd(0xc4) = CONST 
    0xc0: vc0(0x72c) = CONST 
    0xc3: vc3_0 = CALLPRIVATE vc0(0x72c), vbd(0xc4)

    Begin block 0xc4
    prev=[0xba], succ=[0x74d]
    =================================
    0xc7: vc7(0x0) = CONST 
    0xc9: vc9(0xd0) = CONST 
    0xcc: vcc(0x74d) = CONST 
    0xcf: JUMP vcc(0x74d)

    Begin block 0x74d
    prev=[0xc4], succ=[0x775, 0x776]
    =================================
    0x74e: v74e(0x0) = CONST 
    0x751: v751 = ADDRESS 
    0x752: v752(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x767: v767 = AND v752(0xffffffffffffffffffffffffffffffffffffffff), v751
    0x768: v768 = BALANCE v767
    0x76b: v76b(0x4) = CONST 
    0x76f: v76f(0x0) = ISZERO v76b(0x4)
    0x770: v770(0x1) = ISZERO v76f(0x0)
    0x771: v771(0x776) = CONST 
    0x774: JUMPI v771(0x776), v770(0x1)

    Begin block 0x775
    prev=[0x74d], succ=[]
    =================================
    0x775: THROW 

    Begin block 0x776
    prev=[0x74d], succ=[0x782, 0x783]
    =================================
    0x777: v777 = DIV v768, v76b(0x4)
    0x778: v778(0x2) = CONST 
    0x77c: v77c(0x0) = ISZERO v778(0x2)
    0x77d: v77d(0x1) = ISZERO v77c(0x0)
    0x77e: v77e(0x783) = CONST 
    0x781: JUMPI v77e(0x783), v77d(0x1)

    Begin block 0x782
    prev=[0x776], succ=[]
    =================================
    0x782: THROW 

    Begin block 0x783
    prev=[0x776], succ=[0xd0]
    =================================
    0x784: v784 = DIV v768, v778(0x2)
    0x785: v785 = ADD v784, v777
    0x78a: JUMP vc9(0xd0)

    Begin block 0xd0
    prev=[0x783], succ=[0x78b]
    =================================
    0xd3: vd3(0x0) = CONST 
    0xd5: vd5(0xe1) = CONST 
    0xd8: vd8(0x5) = CONST 
    0xda: vda = SLOAD vd8(0x5)
    0xdc: vdc = CALLVALUE 
    0xdd: vdd(0x78b) = CONST 
    0xe0: JUMP vdd(0x78b)

    Begin block 0x78b
    prev=[0xd0], succ=[0xe1]
    =================================
    0x78c: v78c(0x0) = CONST 
    0x792: v792(0x40) = CONST 
    0x794: v794 = MLOAD v792(0x40)
    0x795: v795(0x20) = CONST 
    0x797: v797 = ADD v795(0x20), v794
    0x79b: MSTORE v797, vda
    0x79c: v79c(0x20) = CONST 
    0x79e: v79e = ADD v79c(0x20), v797
    0x7a1: MSTORE v79e, vc3_0
    0x7a2: v7a2(0x20) = CONST 
    0x7a4: v7a4 = ADD v7a2(0x20), v79e
    0x7a7: MSTORE v7a4, vdc
    0x7a8: v7a8(0x20) = CONST 
    0x7aa: v7aa = ADD v7a8(0x20), v7a4
    0x7b0: v7b0(0x40) = CONST 
    0x7b2: v7b2 = MLOAD v7b0(0x40)
    0x7b3: v7b3(0x20) = CONST 
    0x7b7: v7b7 = SUB v7aa, v7b2
    0x7b8: v7b8 = SUB v7b7, v7b3(0x20)
    0x7ba: MSTORE v7b2, v7b8
    0x7bc: v7bc(0x40) = CONST 
    0x7be: MSTORE v7bc(0x40), v7aa
    0x7c0: v7c0 = MLOAD v7b2
    0x7c2: v7c2(0x20) = CONST 
    0x7c4: v7c4 = ADD v7c2(0x20), v7b2
    0x7c5: v7c5 = SHA3 v7c4, v7c0
    0x7c6: v7c6(0x1) = CONST 
    0x7c9: v7c9 = DIV v7c5, v7c6(0x1)
    0x7ca: v7ca = SUB v7c9, vdc
    0x7d2: JUMP vd5(0xe1)

    Begin block 0xe1
    prev=[0x78b], succ=[0x178, 0x180]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe6: ve6 = CALLVALUE 
    0xe9: ve9(0x3cd01c2058c2b0d3a8d3e58ece55745b3f6e47ecf7b462f1a057fce69c4c8685) = CONST 
    0x10a: v10a = CALLER 
    0x10c: v10c = CALLVALUE 
    0x10d: v10d(0x5) = CONST 
    0x10f: v10f = SLOAD v10d(0x5)
    0x111: v111(0x40) = CONST 
    0x113: v113 = MLOAD v111(0x40)
    0x116: v116(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b: v12b = AND v116(0xffffffffffffffffffffffffffffffffffffffff), v10a
    0x12c: v12c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141: v141 = AND v12c(0xffffffffffffffffffffffffffffffffffffffff), v12b
    0x143: MSTORE v113, v141
    0x144: v144(0x20) = CONST 
    0x146: v146 = ADD v144(0x20), v113
    0x149: MSTORE v146, v7ca
    0x14a: v14a(0x20) = CONST 
    0x14c: v14c = ADD v14a(0x20), v146
    0x14f: MSTORE v14c, v10c
    0x150: v150(0x20) = CONST 
    0x152: v152 = ADD v150(0x20), v14c
    0x155: MSTORE v152, v10f
    0x156: v156(0x20) = CONST 
    0x158: v158 = ADD v156(0x20), v152
    0x15b: MSTORE v158, v785
    0x15c: v15c(0x20) = CONST 
    0x15e: v15e = ADD v15c(0x20), v158
    0x166: v166(0x40) = CONST 
    0x168: v168 = MLOAD v166(0x40)
    0x16b: v16b = SUB v15e, v168
    0x16d: LOG1 v168, v16b, ve9(0x3cd01c2058c2b0d3a8d3e58ece55745b3f6e47ecf7b462f1a057fce69c4c8685)
    0x16e: v16e(0x1) = CONST 
    0x170: v170 = SLOAD v16e(0x1)
    0x172: v172 = LT ve6, v170
    0x173: v173 = ISZERO v172
    0x174: v174(0x180) = CONST 
    0x177: JUMPI v174(0x180), v173

    Begin block 0x178
    prev=[0xe1], succ=[0x2f4]
    =================================
    0x17c: v17c(0x2f4) = CONST 
    0x17f: JUMP v17c(0x2f4)

    Begin block 0x180
    prev=[0xe1], succ=[0x18b, 0x2ef]
    =================================
    0x181: v181(0x5) = CONST 
    0x183: v183 = SLOAD v181(0x5)
    0x185: v185 = LT v7ca, v183
    0x186: v186 = ISZERO v185
    0x187: v187(0x2ef) = CONST 
    0x18a: JUMPI v187(0x2ef), v186

    Begin block 0x18b
    prev=[0x180], succ=[0x1f8, 0x203]
    =================================
    0x18c: v18c(0x5) = CONST 
    0x190: SSTORE v18c(0x5), v7ca
    0x192: v192 = CALLER 
    0x193: v193(0x4) = CONST 
    0x195: v195(0x0) = CONST 
    0x197: v197(0x100) = CONST 
    0x19a: v19a(0x1) = EXP v197(0x100), v195(0x0)
    0x19c: v19c = SLOAD v193(0x4)
    0x19e: v19e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b3: v1b3(0xffffffffffffffffffffffffffffffffffffffff) = MUL v19e(0xffffffffffffffffffffffffffffffffffffffff), v19a(0x1)
    0x1b4: v1b4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b5: v1b5 = AND v1b4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v19c
    0x1b8: v1b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cd: v1cd = AND v1b8(0xffffffffffffffffffffffffffffffffffffffff), v192
    0x1ce: v1ce = MUL v1cd, v19a(0x1)
    0x1cf: v1cf = OR v1ce, v1b5
    0x1d1: SSTORE v193(0x4), v1cf
    0x1d4: v1d4(0x1) = CONST 
    0x1d8: SSTORE v1d4(0x1), ve6
    0x1da: v1da(0x2a) = CONST 
    0x1dc: v1dc(0x3) = CONST 
    0x1de: v1de = SLOAD v1dc(0x3)
    0x1df: v1df = NUMBER 
    0x1e0: v1e0 = SUB v1df, v1de
    0x1e1: v1e1 = NUMBER 
    0x1e2: v1e2 = ADD v1e1, v1e0
    0x1e3: v1e3 = ADD v1e2, v1da(0x2a)
    0x1e4: v1e4(0x2) = CONST 
    0x1e8: SSTORE v1e4(0x2), v1e3
    0x1ea: v1ea(0x2af8) = CONST 
    0x1ed: v1ed = NUMBER 
    0x1ee: v1ee = ADD v1ed, v1ea(0x2af8)
    0x1ef: v1ef(0x2) = CONST 
    0x1f1: v1f1 = SLOAD v1ef(0x2)
    0x1f2: v1f2 = GT v1f1, v1ee
    0x1f3: v1f3 = ISZERO v1f2
    0x1f4: v1f4(0x203) = CONST 
    0x1f7: JUMPI v1f4(0x203), v1f3

    Begin block 0x1f8
    prev=[0x18b], succ=[0x203]
    =================================
    0x1f8: v1f8(0x2af8) = CONST 
    0x1fb: v1fb = NUMBER 
    0x1fc: v1fc = ADD v1fb, v1f8(0x2af8)
    0x1fd: v1fd(0x2) = CONST 
    0x201: SSTORE v1fd(0x2), v1fc
    0x1140: v1140(0x203) = CONST 
    0x1160: JUMP v1140(0x203)

    Begin block 0x203
    prev=[0x18b, 0x1f8], succ=[0x2ef]
    =================================
    0x204: v204 = NUMBER 
    0x205: v205(0x3) = CONST 
    0x209: SSTORE v205(0x3), v204
    0x20b: v20b(0x54645b2905a66da31b2ef0ecbd0ee8bce8810a2ef9ae30f7cd199a3eb222e6f4) = CONST 
    0x22c: v22c(0x4) = CONST 
    0x22e: v22e(0x0) = CONST 
    0x231: v231 = SLOAD v22c(0x4)
    0x233: v233(0x100) = CONST 
    0x236: v236(0x1) = EXP v233(0x100), v22e(0x0)
    0x238: v238 = DIV v231, v236(0x1)
    0x239: v239(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24e: v24e = AND v239(0xffffffffffffffffffffffffffffffffffffffff), v238
    0x24f: v24f(0x5) = CONST 
    0x251: v251 = SLOAD v24f(0x5)
    0x253: v253(0x40) = CONST 
    0x255: v255 = MLOAD v253(0x40)
    0x258: v258(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26d: v26d = AND v258(0xffffffffffffffffffffffffffffffffffffffff), v24e
    0x26e: v26e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x283: v283 = AND v26e(0xffffffffffffffffffffffffffffffffffffffff), v26d
    0x285: MSTORE v255, v283
    0x286: v286(0x20) = CONST 
    0x288: v288 = ADD v286(0x20), v255
    0x28b: MSTORE v288, v251
    0x28c: v28c(0x20) = CONST 
    0x28e: v28e = ADD v28c(0x20), v288
    0x291: MSTORE v28e, v785
    0x292: v292(0x20) = CONST 
    0x294: v294 = ADD v292(0x20), v28e
    0x29a: v29a(0x40) = CONST 
    0x29c: v29c = MLOAD v29a(0x40)
    0x29f: v29f = SUB v294, v29c
    0x2a1: LOG1 v29c, v29f, v20b(0x54645b2905a66da31b2ef0ecbd0ee8bce8810a2ef9ae30f7cd199a3eb222e6f4)
    0x2a2: v2a2(0xd42cacab4700e77b08a2d33cc97d95a9cb985cdfca3a206cfa4990da46dd1813) = CONST 
    0x2c3: v2c3(0x1) = CONST 
    0x2c5: v2c5 = SLOAD v2c3(0x1)
    0x2c6: v2c6(0x5) = CONST 
    0x2c8: v2c8 = SLOAD v2c6(0x5)
    0x2c9: v2c9(0x2) = CONST 
    0x2cb: v2cb = SLOAD v2c9(0x2)
    0x2cc: v2cc(0x40) = CONST 
    0x2ce: v2ce = MLOAD v2cc(0x40)
    0x2d2: MSTORE v2ce, v2c5
    0x2d3: v2d3(0x20) = CONST 
    0x2d5: v2d5 = ADD v2d3(0x20), v2ce
    0x2d8: MSTORE v2d5, v2c8
    0x2d9: v2d9(0x20) = CONST 
    0x2db: v2db = ADD v2d9(0x20), v2d5
    0x2de: MSTORE v2db, v2cb
    0x2df: v2df(0x20) = CONST 
    0x2e1: v2e1 = ADD v2df(0x20), v2db
    0x2e7: v2e7(0x40) = CONST 
    0x2e9: v2e9 = MLOAD v2e7(0x40)
    0x2ec: v2ec = SUB v2e1, v2e9
    0x2ee: LOG1 v2e9, v2ec, v2a2(0xd42cacab4700e77b08a2d33cc97d95a9cb985cdfca3a206cfa4990da46dd1813)
    0x1b40: v1b40(0x2ef) = CONST 
    0x1b60: JUMP v1b40(0x2ef)

    Begin block 0x2ef
    prev=[0x180, 0x203], succ=[0x2f4]
    =================================
    0x2540: v2540(0x2f4) = CONST 
    0x2560: JUMP v2540(0x2f4)

}

function 0x807(v807arg0) private {
    Begin block 0x807
    prev=[], succ=[0x812]
    =================================
    0x808: v808(0x0) = CONST 
    0x80b: v80b(0x812) = CONST 
    0x80e: v80e(0x72c) = CONST 
    0x811: v811_0 = CALLPRIVATE v80e(0x72c), v80b(0x812)

    Begin block 0x812
    prev=[0x807], succ=[0x81f, 0x820]
    =================================
    0x815: v815(0x4) = CONST 
    0x819: v819(0x0) = ISZERO v815(0x4)
    0x81a: v81a(0x1) = ISZERO v819(0x0)
    0x81b: v81b(0x820) = CONST 
    0x81e: JUMPI v81b(0x820), v81a(0x1)

    Begin block 0x81f
    prev=[0x812], succ=[]
    =================================
    0x81f: THROW 

    Begin block 0x820
    prev=[0x812], succ=[0x82c, 0x82d]
    =================================
    0x821: v821 = DIV v811_0, v815(0x4)
    0x822: v822(0x2) = CONST 
    0x826: v826(0x0) = ISZERO v822(0x2)
    0x827: v827(0x1) = ISZERO v826(0x0)
    0x828: v828(0x82d) = CONST 
    0x82b: JUMPI v828(0x82d), v827(0x1)

    Begin block 0x82c
    prev=[0x820], succ=[]
    =================================
    0x82c: THROW 

    Begin block 0x82d
    prev=[0x820], succ=[]
    =================================
    0x82e: v82e = DIV v811_0, v822(0x2)
    0x82f: v82f = ADD v82e, v821
    0x834: RETURNPRIVATE v807arg0, v82f

}

function 0x835(v835arg0) private {
    Begin block 0x835
    prev=[], succ=[]
    =================================
    0x836: v836(0x0) = CONST 
    0x838: v838(0x2) = CONST 
    0x83a: v83a = SLOAD v838(0x2)
    0x83e: RETURNPRIVATE v835arg0, v83a

}

