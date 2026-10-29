// ---- Gigahorse recovered facts ----
// Contract: b04_contract_103
// Public functions (8):
//   atBlock(address)  [0x8aac1362]
//   calculatedLow()  [0x4ca896ad]
//   fallback()  [0x00000000]
//   interestRate()  [0x7c3a00fd]
//   invested(address)  [0x66b3f6bf]
//   investedTotal()  [0x5e7dc7c1]
//   nextBlock()  [0x83788fce]
//   previousBalance()  [0xb113e7ce]
// Storage (7 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
//   fallback() guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x10964]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xb964: vb964(0x10964) = CONST 
    0xb984: JUMPI vb964(0x10964), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x11364]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x4ca896ad) = CONST 
    0x3c: v3c = EQ v37(0x4ca896ad), v35
    0xc364: vc364(0x11364) = CONST 
    0xc384: JUMPI vc364(0x11364), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x11d64]
    =================================
    0x42: v42(0x5e7dc7c1) = CONST 
    0x47: v47 = EQ v42(0x5e7dc7c1), v35
    0xcd64: vcd64(0x11d64) = CONST 
    0xcd84: JUMPI vcd64(0x11d64), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x12764]
    =================================
    0x4d: v4d(0x66b3f6bf) = CONST 
    0x52: v52 = EQ v4d(0x66b3f6bf), v35
    0xd764: vd764(0x12764) = CONST 
    0xd784: JUMPI vd764(0x12764), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x13164]
    =================================
    0x58: v58(0x7c3a00fd) = CONST 
    0x5d: v5d = EQ v58(0x7c3a00fd), v35
    0xe164: ve164(0x13164) = CONST 
    0xe184: JUMPI ve164(0x13164), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x13b64]
    =================================
    0x63: v63(0x83788fce) = CONST 
    0x68: v68 = EQ v63(0x83788fce), v35
    0xeb64: veb64(0x13b64) = CONST 
    0xeb84: JUMPI veb64(0x13b64), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x14564]
    =================================
    0x6e: v6e(0x8aac1362) = CONST 
    0x73: v73 = EQ v6e(0x8aac1362), v35
    0xf564: vf564(0x14564) = CONST 
    0xf584: JUMPI vf564(0x14564), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x14f64, 0x10964]
    =================================
    0x79: v79(0xb113e7ce) = CONST 
    0x7e: v7e = EQ v79(0xb113e7ce), v35
    0xff64: vff64(0x14f64) = CONST 
    0xff84: JUMPI vff64(0x14f64), v7e

    Begin block 0x14f64
    prev=[0x78], succ=[]
    =================================
    0x14f84: v14f84(0x58d) = CONST 
    0x14fa4: CALLPRIVATE v14f84(0x58d)

    Begin block 0x10964
    prev=[0x0, 0x78], succ=[]
    =================================
    0x10984: v10984(0x83) = CONST 
    0x109a4: CALLPRIVATE v10984(0x83)

    Begin block 0x14564
    prev=[0x6d], succ=[]
    =================================
    0x14584: v14584(0x536) = CONST 
    0x145a4: CALLPRIVATE v14584(0x536)

    Begin block 0x13b64
    prev=[0x62], succ=[]
    =================================
    0x13b84: v13b84(0x50b) = CONST 
    0x13ba4: CALLPRIVATE v13b84(0x50b)

    Begin block 0x13164
    prev=[0x57], succ=[]
    =================================
    0x13184: v13184(0x4e0) = CONST 
    0x131a4: CALLPRIVATE v13184(0x4e0)

    Begin block 0x12764
    prev=[0x4c], succ=[]
    =================================
    0x12784: v12784(0x489) = CONST 
    0x127a4: CALLPRIVATE v12784(0x489)

    Begin block 0x11d64
    prev=[0x41], succ=[]
    =================================
    0x11d84: v11d84(0x45e) = CONST 
    0x11da4: CALLPRIVATE v11d84(0x45e)

    Begin block 0x11364
    prev=[0xd], succ=[]
    =================================
    0x11384: v11384(0x433) = CONST 
    0x113a4: CALLPRIVATE v11384(0x433)

}

function calculatedLow()() public {
    Begin block 0x433
    prev=[], succ=[0x43b, 0x43f]
    =================================
    0x434: v434 = CALLVALUE 
    0x436: v436 = ISZERO v434
    0x437: v437(0x43f) = CONST 
    0x43a: JUMPI v437(0x43f), v436

    Begin block 0x43b
    prev=[0x433], succ=[]
    =================================
    0x43b: v43b(0x0) = CONST 
    0x43e: REVERT v43b(0x0), v43b(0x0)

    Begin block 0x43f
    prev=[0x433], succ=[0x5b8]
    =================================
    0x441: v441(0x448) = CONST 
    0x444: v444(0x5b8) = CONST 
    0x447: JUMP v444(0x5b8)

    Begin block 0x5b8
    prev=[0x43f], succ=[0x448]
    =================================
    0x5b9: v5b9(0x3) = CONST 
    0x5bb: v5bb = SLOAD v5b9(0x3)
    0x5bd: JUMP v441(0x448)

    Begin block 0x448
    prev=[0x5b8], succ=[]
    =================================
    0x449: v449(0x40) = CONST 
    0x44b: v44b = MLOAD v449(0x40)
    0x44f: MSTORE v44b, v5bb
    0x450: v450(0x20) = CONST 
    0x452: v452 = ADD v450(0x20), v44b
    0x456: v456(0x40) = CONST 
    0x458: v458 = MLOAD v456(0x40)
    0x45b: v45b = SUB v452, v458
    0x45d: RETURN v458, v45b

}

function investedTotal()() public {
    Begin block 0x45e
    prev=[], succ=[0x466, 0x46a]
    =================================
    0x45f: v45f = CALLVALUE 
    0x461: v461 = ISZERO v45f
    0x462: v462(0x46a) = CONST 
    0x465: JUMPI v462(0x46a), v461

    Begin block 0x466
    prev=[0x45e], succ=[]
    =================================
    0x466: v466(0x0) = CONST 
    0x469: REVERT v466(0x0), v466(0x0)

    Begin block 0x46a
    prev=[0x45e], succ=[0x5be]
    =================================
    0x46c: v46c(0x473) = CONST 
    0x46f: v46f(0x5be) = CONST 
    0x472: JUMP v46f(0x5be)

    Begin block 0x5be
    prev=[0x46a], succ=[0x473]
    =================================
    0x5bf: v5bf(0x4) = CONST 
    0x5c1: v5c1 = SLOAD v5bf(0x4)
    0x5c3: JUMP v46c(0x473)

    Begin block 0x473
    prev=[0x5be], succ=[]
    =================================
    0x474: v474(0x40) = CONST 
    0x476: v476 = MLOAD v474(0x40)
    0x47a: MSTORE v476, v5c1
    0x47b: v47b(0x20) = CONST 
    0x47d: v47d = ADD v47b(0x20), v476
    0x481: v481(0x40) = CONST 
    0x483: v483 = MLOAD v481(0x40)
    0x486: v486 = SUB v47d, v483
    0x488: RETURN v483, v486

}

function invested(address)() public {
    Begin block 0x489
    prev=[], succ=[0x491, 0x495]
    =================================
    0x48a: v48a = CALLVALUE 
    0x48c: v48c = ISZERO v48a
    0x48d: v48d(0x495) = CONST 
    0x490: JUMPI v48d(0x495), v48c

    Begin block 0x491
    prev=[0x489], succ=[]
    =================================
    0x491: v491(0x0) = CONST 
    0x494: REVERT v491(0x0), v491(0x0)

    Begin block 0x495
    prev=[0x489], succ=[0x5c4]
    =================================
    0x497: v497(0x4ca) = CONST 
    0x49a: v49a(0x4) = CONST 
    0x49d: v49d = CALLDATASIZE 
    0x49e: v49e = SUB v49d, v49a(0x4)
    0x4a0: v4a0 = ADD v49a(0x4), v49e
    0x4a4: v4a4 = CALLDATALOAD v49a(0x4)
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ba: v4ba = AND v4a5(0xffffffffffffffffffffffffffffffffffffffff), v4a4
    0x4bc: v4bc(0x20) = CONST 
    0x4be: v4be(0x24) = ADD v4bc(0x20), v49a(0x4)
    0x4c6: v4c6(0x5c4) = CONST 
    0x4c9: JUMP v4c6(0x5c4)

    Begin block 0x5c4
    prev=[0x495], succ=[0x4ca]
    =================================
    0x5c5: v5c5(0x0) = CONST 
    0x5c7: v5c7(0x20) = CONST 
    0x5c9: MSTORE v5c7(0x20), v5c5(0x0)
    0x5cb: v5cb(0x0) = CONST 
    0x5cd: MSTORE v5cb(0x0), v4ba
    0x5ce: v5ce(0x40) = CONST 
    0x5d0: v5d0(0x0) = CONST 
    0x5d2: v5d2 = SHA3 v5d0(0x0), v5ce(0x40)
    0x5d3: v5d3(0x0) = CONST 
    0x5d9: v5d9 = SLOAD v5d2
    0x5db: JUMP v497(0x4ca)

    Begin block 0x4ca
    prev=[0x5c4], succ=[]
    =================================
    0x4cb: v4cb(0x40) = CONST 
    0x4cd: v4cd = MLOAD v4cb(0x40)
    0x4d1: MSTORE v4cd, v5d9
    0x4d2: v4d2(0x20) = CONST 
    0x4d4: v4d4 = ADD v4d2(0x20), v4cd
    0x4d8: v4d8(0x40) = CONST 
    0x4da: v4da = MLOAD v4d8(0x40)
    0x4dd: v4dd = SUB v4d4, v4da
    0x4df: RETURN v4da, v4dd

}

function interestRate()() public {
    Begin block 0x4e0
    prev=[], succ=[0x4e8, 0x4ec]
    =================================
    0x4e1: v4e1 = CALLVALUE 
    0x4e3: v4e3 = ISZERO v4e1
    0x4e4: v4e4(0x4ec) = CONST 
    0x4e7: JUMPI v4e4(0x4ec), v4e3

    Begin block 0x4e8
    prev=[0x4e0], succ=[]
    =================================
    0x4e8: v4e8(0x0) = CONST 
    0x4eb: REVERT v4e8(0x0), v4e8(0x0)

    Begin block 0x4ec
    prev=[0x4e0], succ=[0x5dc]
    =================================
    0x4ee: v4ee(0x4f5) = CONST 
    0x4f1: v4f1(0x5dc) = CONST 
    0x4f4: JUMP v4f1(0x5dc)

    Begin block 0x5dc
    prev=[0x4ec], succ=[0x4f5]
    =================================
    0x5dd: v5dd(0x5) = CONST 
    0x5df: v5df = SLOAD v5dd(0x5)
    0x5e1: JUMP v4ee(0x4f5)

    Begin block 0x4f5
    prev=[0x5dc], succ=[]
    =================================
    0x4f6: v4f6(0x40) = CONST 
    0x4f8: v4f8 = MLOAD v4f6(0x40)
    0x4fc: MSTORE v4f8, v5df
    0x4fd: v4fd(0x20) = CONST 
    0x4ff: v4ff = ADD v4fd(0x20), v4f8
    0x503: v503(0x40) = CONST 
    0x505: v505 = MLOAD v503(0x40)
    0x508: v508 = SUB v4ff, v505
    0x50a: RETURN v505, v508

}

function nextBlock()() public {
    Begin block 0x50b
    prev=[], succ=[0x513, 0x517]
    =================================
    0x50c: v50c = CALLVALUE 
    0x50e: v50e = ISZERO v50c
    0x50f: v50f(0x517) = CONST 
    0x512: JUMPI v50f(0x517), v50e

    Begin block 0x513
    prev=[0x50b], succ=[]
    =================================
    0x513: v513(0x0) = CONST 
    0x516: REVERT v513(0x0), v513(0x0)

    Begin block 0x517
    prev=[0x50b], succ=[0x5e2]
    =================================
    0x519: v519(0x520) = CONST 
    0x51c: v51c(0x5e2) = CONST 
    0x51f: JUMP v51c(0x5e2)

    Begin block 0x5e2
    prev=[0x517], succ=[0x520]
    =================================
    0x5e3: v5e3(0x6) = CONST 
    0x5e5: v5e5 = SLOAD v5e3(0x6)
    0x5e7: JUMP v519(0x520)

    Begin block 0x520
    prev=[0x5e2], succ=[]
    =================================
    0x521: v521(0x40) = CONST 
    0x523: v523 = MLOAD v521(0x40)
    0x527: MSTORE v523, v5e5
    0x528: v528(0x20) = CONST 
    0x52a: v52a = ADD v528(0x20), v523
    0x52e: v52e(0x40) = CONST 
    0x530: v530 = MLOAD v52e(0x40)
    0x533: v533 = SUB v52a, v530
    0x535: RETURN v530, v533

}

function atBlock(address)() public {
    Begin block 0x536
    prev=[], succ=[0x53e, 0x542]
    =================================
    0x537: v537 = CALLVALUE 
    0x539: v539 = ISZERO v537
    0x53a: v53a(0x542) = CONST 
    0x53d: JUMPI v53a(0x542), v539

    Begin block 0x53e
    prev=[0x536], succ=[]
    =================================
    0x53e: v53e(0x0) = CONST 
    0x541: REVERT v53e(0x0), v53e(0x0)

    Begin block 0x542
    prev=[0x536], succ=[0x5e8]
    =================================
    0x544: v544(0x577) = CONST 
    0x547: v547(0x4) = CONST 
    0x54a: v54a = CALLDATASIZE 
    0x54b: v54b = SUB v54a, v547(0x4)
    0x54d: v54d = ADD v547(0x4), v54b
    0x551: v551 = CALLDATALOAD v547(0x4)
    0x552: v552(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x567: v567 = AND v552(0xffffffffffffffffffffffffffffffffffffffff), v551
    0x569: v569(0x20) = CONST 
    0x56b: v56b(0x24) = ADD v569(0x20), v547(0x4)
    0x573: v573(0x5e8) = CONST 
    0x576: JUMP v573(0x5e8)

    Begin block 0x5e8
    prev=[0x542], succ=[0x577]
    =================================
    0x5e9: v5e9(0x1) = CONST 
    0x5eb: v5eb(0x20) = CONST 
    0x5ed: MSTORE v5eb(0x20), v5e9(0x1)
    0x5ef: v5ef(0x0) = CONST 
    0x5f1: MSTORE v5ef(0x0), v567
    0x5f2: v5f2(0x40) = CONST 
    0x5f4: v5f4(0x0) = CONST 
    0x5f6: v5f6 = SHA3 v5f4(0x0), v5f2(0x40)
    0x5f7: v5f7(0x0) = CONST 
    0x5fd: v5fd = SLOAD v5f6
    0x5ff: JUMP v544(0x577)

    Begin block 0x577
    prev=[0x5e8], succ=[]
    =================================
    0x578: v578(0x40) = CONST 
    0x57a: v57a = MLOAD v578(0x40)
    0x57e: MSTORE v57a, v5fd
    0x57f: v57f(0x20) = CONST 
    0x581: v581 = ADD v57f(0x20), v57a
    0x585: v585(0x40) = CONST 
    0x587: v587 = MLOAD v585(0x40)
    0x58a: v58a = SUB v581, v587
    0x58c: RETURN v587, v58a

}

function previousBalance()() public {
    Begin block 0x58d
    prev=[], succ=[0x595, 0x599]
    =================================
    0x58e: v58e = CALLVALUE 
    0x590: v590 = ISZERO v58e
    0x591: v591(0x599) = CONST 
    0x594: JUMPI v591(0x599), v590

    Begin block 0x595
    prev=[0x58d], succ=[]
    =================================
    0x595: v595(0x0) = CONST 
    0x598: REVERT v595(0x0), v595(0x0)

    Begin block 0x599
    prev=[0x58d], succ=[0x600]
    =================================
    0x59b: v59b(0x5a2) = CONST 
    0x59e: v59e(0x600) = CONST 
    0x5a1: JUMP v59e(0x600)

    Begin block 0x600
    prev=[0x599], succ=[0x5a2]
    =================================
    0x601: v601(0x2) = CONST 
    0x603: v603 = SLOAD v601(0x2)
    0x605: JUMP v59b(0x5a2)

    Begin block 0x5a2
    prev=[0x600], succ=[]
    =================================
    0x5a3: v5a3(0x40) = CONST 
    0x5a5: v5a5 = MLOAD v5a3(0x40)
    0x5a9: MSTORE v5a5, v603
    0x5aa: v5aa(0x20) = CONST 
    0x5ac: v5ac = ADD v5aa(0x20), v5a5
    0x5b0: v5b0(0x40) = CONST 
    0x5b2: v5b2 = MLOAD v5b0(0x40)
    0x5b5: v5b5 = SUB v5ac, v5b2
    0x5b7: RETURN v5b2, v5b5

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[0xa4, 0x1c7]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: v87(0x0) = CONST 
    0x89: v89 = CALLVALUE 
    0x8a: v8a(0x4) = CONST 
    0x8c: v8c(0x0) = CONST 
    0x90: v90 = SLOAD v8a(0x4)
    0x91: v91 = ADD v90, v89
    0x97: SSTORE v8a(0x4), v91
    0x99: v99(0x6) = CONST 
    0x9b: v9b = SLOAD v99(0x6)
    0x9c: v9c = NUMBER 
    0x9d: v9d = LT v9c, v9b
    0x9e: v9e = ISZERO v9d
    0x9f: v9f = ISZERO v9e
    0xa0: va0(0x1c7) = CONST 
    0xa3: JUMPI va0(0x1c7), v9f

    Begin block 0xa4
    prev=[0x83], succ=[0xc8, 0xd1]
    =================================
    0xa4: va4 = ADDRESS 
    0xa5: va5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba: vba = AND va5(0xffffffffffffffffffffffffffffffffffffffff), va4
    0xbb: vbb = BALANCE vba
    0xbe: vbe(0x2) = CONST 
    0xc0: vc0 = SLOAD vbe(0x2)
    0xc2: vc2 = LT vbb, vc0
    0xc3: vc3 = ISZERO vc2
    0xc4: vc4(0xd1) = CONST 
    0xc7: JUMPI vc4(0xd1), vc3

    Begin block 0xc8
    prev=[0xa4], succ=[0xda]
    =================================
    0xc8: vc8(0x2) = CONST 
    0xca: vca = SLOAD vc8(0x2)
    0xcd: vcd(0xda) = CONST 
    0xd0: JUMP vcd(0xda)

    Begin block 0xda
    prev=[0xc8, 0xd1], succ=[0xf2, 0xf3]
    =================================
    0xda_0x2: vda_2 = PHI vbb, vca
    0xdb: vdb(0x64) = CONST 
    0xdd: vdd(0x16345785d8a0000) = CONST 
    0xe6: ve6(0x2) = CONST 
    0xe8: ve8 = SLOAD ve6(0x2)
    0xea: vea = SUB vda_2, ve8
    0xec: vec(0x0) = ISZERO vdd(0x16345785d8a0000)
    0xed: ved(0x1) = ISZERO vec(0x0)
    0xee: vee(0xf3) = CONST 
    0xf1: JUMPI vee(0xf3), ved(0x1)

    Begin block 0xf2
    prev=[0xda], succ=[]
    =================================
    0xf2: THROW 

    Begin block 0xf3
    prev=[0xda], succ=[0x107, 0x10e]
    =================================
    0xf4: vf4 = DIV vea, vdd(0x16345785d8a0000)
    0xf5: vf5 = ADD vf4, vdb(0x64)
    0xf6: vf6(0x5) = CONST 
    0xfa: SSTORE vf6(0x5), vf5
    0xfc: vfc(0x3e8) = CONST 
    0xff: vff(0x5) = CONST 
    0x101: v101 = SLOAD vff(0x5)
    0x102: v102 = GT v101, vfc(0x3e8)
    0x103: v103(0x10e) = CONST 
    0x106: JUMPI v103(0x10e), v102

    Begin block 0x107
    prev=[0xf3], succ=[0x112]
    =================================
    0x107: v107(0x5) = CONST 
    0x109: v109 = SLOAD v107(0x5)
    0x10a: v10a(0x112) = CONST 
    0x10d: JUMP v10a(0x112)

    Begin block 0x112
    prev=[0x107, 0x10e], succ=[0x12b, 0x147]
    =================================
    0x112_0x0: v112_0 = PHI v109, v10f(0x3e8)
    0x112_0x3: v112_3 = PHI vbb, vca
    0x113: v113(0x5) = CONST 
    0x117: SSTORE v113(0x5), v112_0
    0x11a: v11a(0x2) = CONST 
    0x11e: SSTORE v11a(0x2), v112_3
    0x120: v120(0x0) = CONST 
    0x122: v122(0x3) = CONST 
    0x124: v124 = SLOAD v122(0x3)
    0x125: v125 = EQ v124, v120(0x0)
    0x126: v126 = ISZERO v125
    0x127: v127(0x147) = CONST 
    0x12a: JUMPI v127(0x147), v126

    Begin block 0x12b
    prev=[0x112], succ=[0x13c, 0x13d]
    =================================
    0x12b: v12b(0x2710) = CONST 
    0x12e: v12e(0x5) = CONST 
    0x130: v130 = SLOAD v12e(0x5)
    0x131: v131(0x4) = CONST 
    0x133: v133 = SLOAD v131(0x4)
    0x134: v134 = MUL v133, v130
    0x136: v136(0x0) = ISZERO v12b(0x2710)
    0x137: v137(0x1) = ISZERO v136(0x0)
    0x138: v138(0x13d) = CONST 
    0x13b: JUMPI v138(0x13d), v137(0x1)

    Begin block 0x13c
    prev=[0x12b], succ=[]
    =================================
    0x13c: THROW 

    Begin block 0x13d
    prev=[0x12b], succ=[0x147]
    =================================
    0x13d_0x4: v13d_4 = PHI vbb, vca
    0x13e: v13e = DIV v134, v12b(0x2710)
    0x140: v140 = SUB v13d_4, v13e
    0x141: v141(0x3) = CONST 
    0x145: SSTORE v141(0x3), v140
    0x2082: v2082(0x147) = CONST 
    0x20a2: JUMP v2082(0x147)

    Begin block 0x147
    prev=[0x112, 0x13d], succ=[0x156, 0x15d]
    =================================
    0x147_0x2: v147_2 = PHI vbb, vca
    0x148: v148(0x0) = CONST 
    0x14c: v14c(0x3) = CONST 
    0x14e: v14e = SLOAD v14c(0x3)
    0x150: v150 = GT v147_2, v14e
    0x151: v151 = ISZERO v150
    0x152: v152(0x15d) = CONST 
    0x155: JUMPI v152(0x15d), v151

    Begin block 0x156
    prev=[0x147], succ=[0x15d]
    =================================
    0x156: v156(0x3) = CONST 
    0x156_0x2: v156_2 = PHI vbb, vca
    0x158: v158 = SLOAD v156(0x3)
    0x15a: v15a = SUB v156_2, v158
    0x2a82: v2a82(0x15d) = CONST 
    0x2aa2: JUMP v2a82(0x15d)

    Begin block 0x15d
    prev=[0x147, 0x156], succ=[0x169, 0x184]
    =================================
    0x15e: v15e(0x64) = CONST 
    0x160: v160(0x5) = CONST 
    0x162: v162 = SLOAD v160(0x5)
    0x163: v163 = EQ v162, v15e(0x64)
    0x164: v164 = ISZERO v163
    0x165: v165(0x184) = CONST 
    0x168: JUMPI v165(0x184), v164

    Begin block 0x169
    prev=[0x15d], succ=[0x17b, 0x17c]
    =================================
    0x169: v169(0x3) = CONST 
    0x169_0x1: v169_1 = PHI v148(0x0), v15a
    0x16b: v16b = SLOAD v169(0x3)
    0x16c: v16c(0x2) = CONST 
    0x16e: v16e = SLOAD v16c(0x2)
    0x16f: v16f = SUB v16e, v16b
    0x171: v171(0x64) = CONST 
    0x173: v173 = MUL v171(0x64), v169_1
    0x175: v175 = ISZERO v16f
    0x176: v176 = ISZERO v175
    0x177: v177(0x17c) = CONST 
    0x17a: JUMPI v177(0x17c), v176

    Begin block 0x17b
    prev=[0x169], succ=[]
    =================================
    0x17b: THROW 

    Begin block 0x17c
    prev=[0x169], succ=[0x184]
    =================================
    0x17d: v17d = DIV v173, v16f
    0x17e: v17e(0x5) = CONST 
    0x182: SSTORE v17e(0x5), v17d
    0x3482: v3482(0x184) = CONST 
    0x34a2: JUMP v3482(0x184)

    Begin block 0x184
    prev=[0x15d, 0x17c], succ=[0x18e, 0x195]
    =================================
    0x185: v185(0x5) = CONST 
    0x188: v188 = SLOAD v185(0x5)
    0x189: v189 = LT v188, v185(0x5)
    0x18a: v18a(0x195) = CONST 
    0x18d: JUMPI v18a(0x195), v189

    Begin block 0x18e
    prev=[0x184], succ=[0x198]
    =================================
    0x18e: v18e(0x5) = CONST 
    0x190: v190 = SLOAD v18e(0x5)
    0x191: v191(0x198) = CONST 
    0x194: JUMP v191(0x198)

    Begin block 0x198
    prev=[0x18e, 0x195], succ=[0x1b0, 0x1b1]
    =================================
    0x198_0x0: v198_0 = PHI v190, v196(0x5)
    0x199: v199(0x5) = CONST 
    0x19d: SSTORE v199(0x5), v198_0
    0x19f: v19f(0x1) = CONST 
    0x1a1: v1a1(0x170c) = CONST 
    0x1a4: v1a4(0x6) = CONST 
    0x1a6: v1a6 = SLOAD v1a4(0x6)
    0x1a7: v1a7 = NUMBER 
    0x1a8: v1a8 = SUB v1a7, v1a6
    0x1aa: v1aa(0x0) = ISZERO v1a1(0x170c)
    0x1ab: v1ab(0x1) = ISZERO v1aa(0x0)
    0x1ac: v1ac(0x1b1) = CONST 
    0x1af: JUMPI v1ac(0x1b1), v1ab(0x1)

    Begin block 0x1b0
    prev=[0x198], succ=[]
    =================================
    0x1b0: THROW 

    Begin block 0x1b1
    prev=[0x198], succ=[0x1c7]
    =================================
    0x1b2: v1b2 = DIV v1a8, v1a1(0x170c)
    0x1b3: v1b3 = ADD v1b2, v19f(0x1)
    0x1b4: v1b4(0x170c) = CONST 
    0x1b7: v1b7 = MUL v1b4(0x170c), v1b3
    0x1b8: v1b8(0x6) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1be: v1be = SLOAD v1b8(0x6)
    0x1bf: v1bf = ADD v1be, v1b7
    0x1c5: SSTORE v1b8(0x6), v1bf
    0x4882: v4882(0x1c7) = CONST 
    0x48a2: JUMP v4882(0x1c7)

    Begin block 0x1c7
    prev=[0x83, 0x1b1], succ=[0x210, 0x39e]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: v1cb(0x0) = CONST 
    0x1cd: v1cd = CALLER 
    0x1ce: v1ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e3: v1e3 = AND v1ce(0xffffffffffffffffffffffffffffffffffffffff), v1cd
    0x1e4: v1e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f9: v1f9 = AND v1e4(0xffffffffffffffffffffffffffffffffffffffff), v1e3
    0x1fb: MSTORE v1cb(0x0), v1f9
    0x1fc: v1fc(0x20) = CONST 
    0x1fe: v1fe(0x20) = ADD v1fc(0x20), v1cb(0x0)
    0x201: MSTORE v1fe(0x20), v1c8(0x0)
    0x202: v202(0x20) = CONST 
    0x204: v204(0x40) = ADD v202(0x20), v1fe(0x20)
    0x205: v205(0x0) = CONST 
    0x207: v207 = SHA3 v205(0x0), v204(0x40)
    0x208: v208 = SLOAD v207
    0x209: v209 = EQ v208, v1c8(0x0)
    0x20a: v20a = ISZERO v209
    0x20b: v20b = ISZERO v20a
    0x20c: v20c(0x39e) = CONST 
    0x20f: JUMPI v20c(0x39e), v20b

    Begin block 0x210
    prev=[0x1c7], succ=[0x2a2, 0x2a3]
    =================================
    0x210: v210(0x170c) = CONST 
    0x213: v213(0x1) = CONST 
    0x215: v215(0x0) = CONST 
    0x217: v217 = CALLER 
    0x218: v218(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22d: v22d = AND v218(0xffffffffffffffffffffffffffffffffffffffff), v217
    0x22e: v22e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x243: v243 = AND v22e(0xffffffffffffffffffffffffffffffffffffffff), v22d
    0x245: MSTORE v215(0x0), v243
    0x246: v246(0x20) = CONST 
    0x248: v248(0x20) = ADD v246(0x20), v215(0x0)
    0x24b: MSTORE v248(0x20), v213(0x1)
    0x24c: v24c(0x20) = CONST 
    0x24e: v24e(0x40) = ADD v24c(0x20), v248(0x20)
    0x24f: v24f(0x0) = CONST 
    0x251: v251 = SHA3 v24f(0x0), v24e(0x40)
    0x252: v252 = SLOAD v251
    0x253: v253 = NUMBER 
    0x254: v254 = SUB v253, v252
    0x255: v255(0x2710) = CONST 
    0x258: v258(0x5) = CONST 
    0x25a: v25a = SLOAD v258(0x5)
    0x25b: v25b(0x0) = CONST 
    0x25e: v25e = CALLER 
    0x25f: v25f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x274: v274 = AND v25f(0xffffffffffffffffffffffffffffffffffffffff), v25e
    0x275: v275(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28a: v28a = AND v275(0xffffffffffffffffffffffffffffffffffffffff), v274
    0x28c: MSTORE v25b(0x0), v28a
    0x28d: v28d(0x20) = CONST 
    0x28f: v28f(0x20) = ADD v28d(0x20), v25b(0x0)
    0x292: MSTORE v28f(0x20), v25b(0x0)
    0x293: v293(0x20) = CONST 
    0x295: v295(0x40) = ADD v293(0x20), v28f(0x20)
    0x296: v296(0x0) = CONST 
    0x298: v298 = SHA3 v296(0x0), v295(0x40)
    0x299: v299 = SLOAD v298
    0x29a: v29a = MUL v299, v25a
    0x29c: v29c(0x0) = ISZERO v255(0x2710)
    0x29d: v29d(0x1) = ISZERO v29c(0x0)
    0x29e: v29e(0x2a3) = CONST 
    0x2a1: JUMPI v29e(0x2a3), v29d(0x1)

    Begin block 0x2a2
    prev=[0x210], succ=[]
    =================================
    0x2a2: THROW 

    Begin block 0x2a3
    prev=[0x210], succ=[0x2ad, 0x2ae]
    =================================
    0x2a4: v2a4 = DIV v29a, v255(0x2710)
    0x2a5: v2a5 = MUL v2a4, v254
    0x2a7: v2a7 = ISZERO v210(0x170c)
    0x2a8: v2a8 = ISZERO v2a7
    0x2a9: v2a9(0x2ae) = CONST 
    0x2ac: JUMPI v2a9(0x2ae), v2a8

    Begin block 0x2ad
    prev=[0x2a3], succ=[]
    =================================
    0x2ad: THROW 

    Begin block 0x2ae
    prev=[0x2a3], succ=[0x2fa, 0x2fb]
    =================================
    0x2af: v2af = DIV v2a5, v210(0x170c)
    0x2b2: v2b2(0xa) = CONST 
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: v2b7 = CALLER 
    0x2b8: v2b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2cd: v2cd = AND v2b8(0xffffffffffffffffffffffffffffffffffffffff), v2b7
    0x2ce: v2ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e3: v2e3 = AND v2ce(0xffffffffffffffffffffffffffffffffffffffff), v2cd
    0x2e5: MSTORE v2b4(0x0), v2e3
    0x2e6: v2e6(0x20) = CONST 
    0x2e8: v2e8(0x20) = ADD v2e6(0x20), v2b4(0x0)
    0x2eb: MSTORE v2e8(0x20), v2b4(0x0)
    0x2ec: v2ec(0x20) = CONST 
    0x2ee: v2ee(0x40) = ADD v2ec(0x20), v2e8(0x20)
    0x2ef: v2ef(0x0) = CONST 
    0x2f1: v2f1 = SHA3 v2ef(0x0), v2ee(0x40)
    0x2f2: v2f2 = SLOAD v2f1
    0x2f4: v2f4(0x0) = ISZERO v2b2(0xa)
    0x2f5: v2f5(0x1) = ISZERO v2f4(0x0)
    0x2f6: v2f6(0x2fb) = CONST 
    0x2f9: JUMPI v2f6(0x2fb), v2f5(0x1)

    Begin block 0x2fa
    prev=[0x2ae], succ=[]
    =================================
    0x2fa: THROW 

    Begin block 0x2fb
    prev=[0x2ae], succ=[0x303, 0x308]
    =================================
    0x2fc: v2fc = DIV v2f2, v2b2(0xa)
    0x2fe: v2fe = GT v2af, v2fc
    0x2ff: v2ff(0x308) = CONST 
    0x302: JUMPI v2ff(0x308), v2fe

    Begin block 0x303
    prev=[0x2fb], succ=[0x354]
    =================================
    0x304: v304(0x354) = CONST 
    0x307: JUMP v304(0x354)

    Begin block 0x354
    prev=[0x303, 0x352], succ=[0x393, 0x39c]
    =================================
    0x354_0x0: v354_0 = PHI v2af, v353
    0x357: v357 = CALLER 
    0x358: v358(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36d: v36d = AND v358(0xffffffffffffffffffffffffffffffffffffffff), v357
    0x36e: v36e(0x8fc) = CONST 
    0x374: v374 = ISZERO v354_0
    0x375: v375 = MUL v374, v36e(0x8fc)
    0x377: v377(0x40) = CONST 
    0x379: v379 = MLOAD v377(0x40)
    0x37a: v37a(0x0) = CONST 
    0x37c: v37c(0x40) = CONST 
    0x37e: v37e = MLOAD v37c(0x40)
    0x381: v381 = SUB v379, v37e
    0x386: v386 = CALL v375, v36d, v354_0, v37e, v381, v37e, v37a(0x0)
    0x38c: v38c = ISZERO v386
    0x38e: v38e = ISZERO v38c
    0x38f: v38f(0x39c) = CONST 
    0x392: JUMPI v38f(0x39c), v38e

    Begin block 0x393
    prev=[0x354], succ=[]
    =================================
    0x393: v393 = RETURNDATASIZE 
    0x394: v394(0x0) = CONST 
    0x397: RETURNDATACOPY v394(0x0), v394(0x0), v393
    0x398: v398 = RETURNDATASIZE 
    0x399: v399(0x0) = CONST 
    0x39b: REVERT v399(0x0), v398

    Begin block 0x39c
    prev=[0x354], succ=[0x39e]
    =================================
    0x5c82: v5c82(0x39e) = CONST 
    0x5ca2: JUMP v5c82(0x39e)

    Begin block 0x39e
    prev=[0x1c7, 0x39c], succ=[]
    =================================
    0x39f: v39f = NUMBER 
    0x3a0: v3a0(0x1) = CONST 
    0x3a2: v3a2(0x0) = CONST 
    0x3a4: v3a4 = CALLER 
    0x3a5: v3a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ba: v3ba = AND v3a5(0xffffffffffffffffffffffffffffffffffffffff), v3a4
    0x3bb: v3bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d0: v3d0 = AND v3bb(0xffffffffffffffffffffffffffffffffffffffff), v3ba
    0x3d2: MSTORE v3a2(0x0), v3d0
    0x3d3: v3d3(0x20) = CONST 
    0x3d5: v3d5(0x20) = ADD v3d3(0x20), v3a2(0x0)
    0x3d8: MSTORE v3d5(0x20), v3a0(0x1)
    0x3d9: v3d9(0x20) = CONST 
    0x3db: v3db(0x40) = ADD v3d9(0x20), v3d5(0x20)
    0x3dc: v3dc(0x0) = CONST 
    0x3de: v3de = SHA3 v3dc(0x0), v3db(0x40)
    0x3e1: SSTORE v3de, v39f
    0x3e3: v3e3 = CALLVALUE 
    0x3e4: v3e4(0x0) = CONST 
    0x3e7: v3e7 = CALLER 
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fd: v3fd = AND v3e8(0xffffffffffffffffffffffffffffffffffffffff), v3e7
    0x3fe: v3fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x413: v413 = AND v3fe(0xffffffffffffffffffffffffffffffffffffffff), v3fd
    0x415: MSTORE v3e4(0x0), v413
    0x416: v416(0x20) = CONST 
    0x418: v418(0x20) = ADD v416(0x20), v3e4(0x0)
    0x41b: MSTORE v418(0x20), v3e4(0x0)
    0x41c: v41c(0x20) = CONST 
    0x41e: v41e(0x40) = ADD v41c(0x20), v418(0x20)
    0x41f: v41f(0x0) = CONST 
    0x421: v421 = SHA3 v41f(0x0), v41e(0x40)
    0x422: v422(0x0) = CONST 
    0x426: v426 = SLOAD v421
    0x427: v427 = ADD v426, v3e3
    0x42d: SSTORE v421, v427
    0x432: STOP 

    Begin block 0x308
    prev=[0x2fb], succ=[0x351, 0x352]
    =================================
    0x309: v309(0xa) = CONST 
    0x30b: v30b(0x0) = CONST 
    0x30e: v30e = CALLER 
    0x30f: v30f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x324: v324 = AND v30f(0xffffffffffffffffffffffffffffffffffffffff), v30e
    0x325: v325(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33a: v33a = AND v325(0xffffffffffffffffffffffffffffffffffffffff), v324
    0x33c: MSTORE v30b(0x0), v33a
    0x33d: v33d(0x20) = CONST 
    0x33f: v33f(0x20) = ADD v33d(0x20), v30b(0x0)
    0x342: MSTORE v33f(0x20), v30b(0x0)
    0x343: v343(0x20) = CONST 
    0x345: v345(0x40) = ADD v343(0x20), v33f(0x20)
    0x346: v346(0x0) = CONST 
    0x348: v348 = SHA3 v346(0x0), v345(0x40)
    0x349: v349 = SLOAD v348
    0x34b: v34b(0x0) = ISZERO v309(0xa)
    0x34c: v34c(0x1) = ISZERO v34b(0x0)
    0x34d: v34d(0x352) = CONST 
    0x350: JUMPI v34d(0x352), v34c(0x1)

    Begin block 0x351
    prev=[0x308], succ=[]
    =================================
    0x351: THROW 

    Begin block 0x352
    prev=[0x308], succ=[0x354]
    =================================
    0x353: v353 = DIV v349, v309(0xa)
    0x5282: v5282(0x354) = CONST 
    0x52a2: JUMP v5282(0x354)

    Begin block 0x195
    prev=[0x184], succ=[0x198]
    =================================
    0x196: v196(0x5) = CONST 
    0x3e82: v3e82(0x198) = CONST 
    0x3ea2: JUMP v3e82(0x198)

    Begin block 0x10e
    prev=[0xf3], succ=[0x112]
    =================================
    0x10f: v10f(0x3e8) = CONST 
    0x1682: v1682(0x112) = CONST 
    0x16a2: JUMP v1682(0x112)

    Begin block 0xd1
    prev=[0xa4], succ=[0xda]
    =================================
    0xd2: vd2(0x0) = CONST 
    0xd4: vd4(0x3) = CONST 
    0xd8: SSTORE vd4(0x3), vd2(0x0)
    0xc82: vc82(0xda) = CONST 
    0xca2: JUMP vc82(0xda)

}

