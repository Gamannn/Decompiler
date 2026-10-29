// ---- Gigahorse recovered facts ----
// Contract: b05_contract_074
// Public functions (10):
//   BANCOR_ETHER_ADDRESS()  [0x3c050b7e]
//   KYBER_ETHER_ADDRESS()  [0xe1657e0e]
//   bancorConverter()  [0x7548adf6]
//   bntTokenAddress()  [0x8c958f53]
//   daiBntTokenAddress()  [0x14a27d4c]
//   daiTokenAddress()  [0x2eaee35e]
//   fallback()  [0x00000000]
//   getRateFromBancor(address,address,uint256)  [0x25d89026]
//   getRateFromKyber(address,address,uint256)  [0x2d23102d]
//   kyberNetworkProxy()  [0xd77366a4]
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x9dea]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x39ea: v39ea(0x9dea) = CONST 
    0x3a0a: JUMPI v39ea(0x9dea), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xf7ea]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x14a27d4c) = CONST 
    0x3b: v3b = EQ v34, v35(0x14a27d4c)
    0x43ea: v43ea(0xf7ea) = CONST 
    0x440a: JUMPI v43ea(0xf7ea), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x101ea]
    =================================
    0x41: v41(0x25d89026) = CONST 
    0x46: v46 = EQ v41(0x25d89026), v34
    0x4dea: v4dea(0x101ea) = CONST 
    0x4e0a: JUMPI v4dea(0x101ea), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x10bea]
    =================================
    0x4c: v4c(0x2d23102d) = CONST 
    0x51: v51 = EQ v4c(0x2d23102d), v34
    0x57ea: v57ea(0x10bea) = CONST 
    0x580a: JUMPI v57ea(0x10bea), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x115ea]
    =================================
    0x57: v57(0x2eaee35e) = CONST 
    0x5c: v5c = EQ v57(0x2eaee35e), v34
    0x61ea: v61ea(0x115ea) = CONST 
    0x620a: JUMPI v61ea(0x115ea), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x11fea]
    =================================
    0x62: v62(0x3c050b7e) = CONST 
    0x67: v67 = EQ v62(0x3c050b7e), v34
    0x6bea: v6bea(0x11fea) = CONST 
    0x6c0a: JUMPI v6bea(0x11fea), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x129ea]
    =================================
    0x6d: v6d(0x7548adf6) = CONST 
    0x72: v72 = EQ v6d(0x7548adf6), v34
    0x75ea: v75ea(0x129ea) = CONST 
    0x760a: JUMPI v75ea(0x129ea), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x133ea]
    =================================
    0x78: v78(0x8c958f53) = CONST 
    0x7d: v7d = EQ v78(0x8c958f53), v34
    0x7fea: v7fea(0x133ea) = CONST 
    0x800a: JUMPI v7fea(0x133ea), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x13dea]
    =================================
    0x83: v83(0xd77366a4) = CONST 
    0x88: v88 = EQ v83(0xd77366a4), v34
    0x89ea: v89ea(0x13dea) = CONST 
    0x8a0a: JUMPI v89ea(0x13dea), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x9dea, 0x147ea]
    =================================
    0x8e: v8e(0xe1657e0e) = CONST 
    0x93: v93 = EQ v8e(0xe1657e0e), v34
    0x93ea: v93ea(0x147ea) = CONST 
    0x940a: JUMPI v93ea(0x147ea), v93

    Begin block 0x9dea
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x9e0a: v9e0a(0x98) = CONST 
    0x9e2a: CALLPRIVATE v9e0a(0x98)

    Begin block 0x147ea
    prev=[0x8d], succ=[]
    =================================
    0x1480a: v1480a(0x4a4) = CONST 
    0x1482a: CALLPRIVATE v1480a(0x4a4)

    Begin block 0x13dea
    prev=[0x82], succ=[]
    =================================
    0x13e0a: v13e0a(0x48f) = CONST 
    0x13e2a: CALLPRIVATE v13e0a(0x48f)

    Begin block 0x133ea
    prev=[0x77], succ=[]
    =================================
    0x1340a: v1340a(0x47a) = CONST 
    0x1342a: CALLPRIVATE v1340a(0x47a)

    Begin block 0x129ea
    prev=[0x6c], succ=[]
    =================================
    0x12a0a: v12a0a(0x465) = CONST 
    0x12a2a: CALLPRIVATE v12a0a(0x465)

    Begin block 0x11fea
    prev=[0x61], succ=[]
    =================================
    0x1200a: v1200a(0x450) = CONST 
    0x1202a: CALLPRIVATE v1200a(0x450)

    Begin block 0x115ea
    prev=[0x56], succ=[]
    =================================
    0x1160a: v1160a(0x43b) = CONST 
    0x1162a: CALLPRIVATE v1160a(0x43b)

    Begin block 0x10bea
    prev=[0x4b], succ=[]
    =================================
    0x10c0a: v10c0a(0x411) = CONST 
    0x10c2a: CALLPRIVATE v10c0a(0x411)

    Begin block 0x101ea
    prev=[0x40], succ=[]
    =================================
    0x1020a: v1020a(0x3ce) = CONST 
    0x1022a: CALLPRIVATE v1020a(0x3ce)

    Begin block 0xf7ea
    prev=[0xd], succ=[]
    =================================
    0xf80a: vf80a(0x39d) = CONST 
    0xf82a: CALLPRIVATE vf80a(0x39d)

}

function daiBntTokenAddress()() public {
    Begin block 0x39d
    prev=[], succ=[0x3a5, 0x3a9]
    =================================
    0x39e: v39e = CALLVALUE 
    0x3a0: v3a0 = ISZERO v39e
    0x3a1: v3a1(0x3a9) = CONST 
    0x3a4: JUMPI v3a1(0x3a9), v3a0

    Begin block 0x3a5
    prev=[0x39d], succ=[]
    =================================
    0x3a5: v3a5(0x0) = CONST 
    0x3a8: REVERT v3a5(0x0), v3a5(0x0)

    Begin block 0x3a9
    prev=[0x39d], succ=[0x5e3]
    =================================
    0x3ab: v3ab(0x1af8) = CONST 
    0x3ae: v3ae(0x5e3) = CONST 
    0x3b1: JUMP v3ae(0x5e3)

    Begin block 0x5e3
    prev=[0x3a9], succ=[0x1af8]
    =================================
    0x5e4: v5e4(0x3) = CONST 
    0x5e6: v5e6 = SLOAD v5e4(0x3)
    0x5e7: v5e7(0x1) = CONST 
    0x5e9: v5e9(0xa0) = CONST 
    0x5eb: v5eb(0x2) = CONST 
    0x5ed: v5ed(0x10000000000000000000000000000000000000000) = EXP v5eb(0x2), v5e9(0xa0)
    0x5ee: v5ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ed(0x10000000000000000000000000000000000000000), v5e7(0x1)
    0x5ef: v5ef = AND v5ee(0xffffffffffffffffffffffffffffffffffffffff), v5e6
    0x5f1: JUMP v3ab(0x1af8)

    Begin block 0x1af8
    prev=[0x5e3], succ=[]
    =================================
    0x1af9: v1af9(0x40) = CONST 
    0x1afc: v1afc = MLOAD v1af9(0x40)
    0x1afd: v1afd(0x1) = CONST 
    0x1aff: v1aff(0xa0) = CONST 
    0x1b01: v1b01(0x2) = CONST 
    0x1b03: v1b03(0x10000000000000000000000000000000000000000) = EXP v1b01(0x2), v1aff(0xa0)
    0x1b04: v1b04(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b03(0x10000000000000000000000000000000000000000), v1afd(0x1)
    0x1b07: v1b07 = AND v5ef, v1b04(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b09: MSTORE v1afc, v1b07
    0x1b0a: v1b0a = MLOAD v1af9(0x40)
    0x1b0e: v1b0e = SUB v1afc, v1b0a
    0x1b0f: v1b0f(0x20) = CONST 
    0x1b11: v1b11 = ADD v1b0f(0x20), v1b0e
    0x1b13: RETURN v1b0a, v1b11

}

function getRateFromBancor(address,address,uint256)() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d1: v3d1 = ISZERO v3cf
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3ce], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3ce], succ=[0x1b33]
    =================================
    0x3dc: v3dc(0x1b33) = CONST 
    0x3df: v3df(0x1) = CONST 
    0x3e1: v3e1(0xa0) = CONST 
    0x3e3: v3e3(0x2) = CONST 
    0x3e5: v3e5(0x10000000000000000000000000000000000000000) = EXP v3e3(0x2), v3e1(0xa0)
    0x3e6: v3e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e5(0x10000000000000000000000000000000000000000), v3df(0x1)
    0x3e7: v3e7(0x4) = CONST 
    0x3e9: v3e9 = CALLDATALOAD v3e7(0x4)
    0x3eb: v3eb = AND v3e6(0xffffffffffffffffffffffffffffffffffffffff), v3e9
    0x3ed: v3ed(0x24) = CONST 
    0x3ef: v3ef = CALLDATALOAD v3ed(0x24)
    0x3f0: v3f0 = AND v3ef, v3e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f1: v3f1(0x44) = CONST 
    0x3f3: v3f3 = CALLDATALOAD v3f1(0x44)
    0x3f4: v3f4(0x56d) = CONST 
    0x3f7: v3f7_0, v3f7_1 = CALLPRIVATE v3f4(0x56d), v3f3, v3f0, v3eb, v3dc(0x1b33)

    Begin block 0x1b33
    prev=[0x3da], succ=[]
    =================================
    0x1b34: v1b34(0x40) = CONST 
    0x1b37: v1b37 = MLOAD v1b34(0x40)
    0x1b3a: MSTORE v1b37, v3f7_1
    0x1b3b: v1b3b(0x20) = CONST 
    0x1b3e: v1b3e = ADD v1b37, v1b3b(0x20)
    0x1b42: MSTORE v1b3e, v3f7_0
    0x1b44: v1b44 = MLOAD v1b34(0x40)
    0x1b48: v1b48 = SUB v1b37, v1b44
    0x1b49: v1b49 = ADD v1b48, v1b34(0x40)
    0x1b4b: RETURN v1b44, v1b49

}

function getRateFromKyber(address,address,uint256)() public {
    Begin block 0x411
    prev=[], succ=[0x419, 0x41d]
    =================================
    0x412: v412 = CALLVALUE 
    0x414: v414 = ISZERO v412
    0x415: v415(0x41d) = CONST 
    0x418: JUMPI v415(0x41d), v414

    Begin block 0x419
    prev=[0x411], succ=[]
    =================================
    0x419: v419(0x0) = CONST 
    0x41c: REVERT v419(0x0), v419(0x0)

    Begin block 0x41d
    prev=[0x411], succ=[0x1b6b]
    =================================
    0x41f: v41f(0x1b6b) = CONST 
    0x422: v422(0x1) = CONST 
    0x424: v424(0xa0) = CONST 
    0x426: v426(0x2) = CONST 
    0x428: v428(0x10000000000000000000000000000000000000000) = EXP v426(0x2), v424(0xa0)
    0x429: v429(0xffffffffffffffffffffffffffffffffffffffff) = SUB v428(0x10000000000000000000000000000000000000000), v422(0x1)
    0x42a: v42a(0x4) = CONST 
    0x42c: v42c = CALLDATALOAD v42a(0x4)
    0x42e: v42e = AND v429(0xffffffffffffffffffffffffffffffffffffffff), v42c
    0x430: v430(0x24) = CONST 
    0x432: v432 = CALLDATALOAD v430(0x24)
    0x433: v433 = AND v432, v429(0xffffffffffffffffffffffffffffffffffffffff)
    0x434: v434(0x44) = CONST 
    0x436: v436 = CALLDATALOAD v434(0x44)
    0x437: v437(0x4b9) = CONST 
    0x43a: v43a_0, v43a_1 = CALLPRIVATE v437(0x4b9), v436, v433, v42e, v41f(0x1b6b)

    Begin block 0x1b6b
    prev=[0x41d], succ=[]
    =================================
    0x1b6c: v1b6c(0x40) = CONST 
    0x1b6f: v1b6f = MLOAD v1b6c(0x40)
    0x1b72: MSTORE v1b6f, v43a_1
    0x1b73: v1b73(0x20) = CONST 
    0x1b76: v1b76 = ADD v1b6f, v1b73(0x20)
    0x1b7a: MSTORE v1b76, v43a_0
    0x1b7c: v1b7c = MLOAD v1b6c(0x40)
    0x1b80: v1b80 = SUB v1b6f, v1b7c
    0x1b81: v1b81 = ADD v1b80, v1b6c(0x40)
    0x1b83: RETURN v1b7c, v1b81

}

function daiTokenAddress()() public {
    Begin block 0x43b
    prev=[], succ=[0x443, 0x447]
    =================================
    0x43c: v43c = CALLVALUE 
    0x43e: v43e = ISZERO v43c
    0x43f: v43f(0x447) = CONST 
    0x442: JUMPI v43f(0x447), v43e

    Begin block 0x443
    prev=[0x43b], succ=[]
    =================================
    0x443: v443(0x0) = CONST 
    0x446: REVERT v443(0x0), v443(0x0)

    Begin block 0x447
    prev=[0x43b], succ=[0x5f2]
    =================================
    0x449: v449(0x1ba3) = CONST 
    0x44c: v44c(0x5f2) = CONST 
    0x44f: JUMP v44c(0x5f2)

    Begin block 0x5f2
    prev=[0x447], succ=[0x1ba3]
    =================================
    0x5f3: v5f3(0x2) = CONST 
    0x5f5: v5f5 = SLOAD v5f3(0x2)
    0x5f6: v5f6(0x1) = CONST 
    0x5f8: v5f8(0xa0) = CONST 
    0x5fa: v5fa(0x2) = CONST 
    0x5fc: v5fc(0x10000000000000000000000000000000000000000) = EXP v5fa(0x2), v5f8(0xa0)
    0x5fd: v5fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5fc(0x10000000000000000000000000000000000000000), v5f6(0x1)
    0x5fe: v5fe = AND v5fd(0xffffffffffffffffffffffffffffffffffffffff), v5f5
    0x600: JUMP v449(0x1ba3)

    Begin block 0x1ba3
    prev=[0x5f2], succ=[]
    =================================
    0x1ba4: v1ba4(0x40) = CONST 
    0x1ba7: v1ba7 = MLOAD v1ba4(0x40)
    0x1ba8: v1ba8(0x1) = CONST 
    0x1baa: v1baa(0xa0) = CONST 
    0x1bac: v1bac(0x2) = CONST 
    0x1bae: v1bae(0x10000000000000000000000000000000000000000) = EXP v1bac(0x2), v1baa(0xa0)
    0x1baf: v1baf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bae(0x10000000000000000000000000000000000000000), v1ba8(0x1)
    0x1bb2: v1bb2 = AND v5fe, v1baf(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bb4: MSTORE v1ba7, v1bb2
    0x1bb5: v1bb5 = MLOAD v1ba4(0x40)
    0x1bb9: v1bb9 = SUB v1ba7, v1bb5
    0x1bba: v1bba(0x20) = CONST 
    0x1bbc: v1bbc = ADD v1bba(0x20), v1bb9
    0x1bbe: RETURN v1bb5, v1bbc

}

function BANCOR_ETHER_ADDRESS()() public {
    Begin block 0x450
    prev=[], succ=[0x458, 0x45c]
    =================================
    0x451: v451 = CALLVALUE 
    0x453: v453 = ISZERO v451
    0x454: v454(0x45c) = CONST 
    0x457: JUMPI v454(0x45c), v453

    Begin block 0x458
    prev=[0x450], succ=[]
    =================================
    0x458: v458(0x0) = CONST 
    0x45b: REVERT v458(0x0), v458(0x0)

    Begin block 0x45c
    prev=[0x450], succ=[0x601]
    =================================
    0x45e: v45e(0x1bde) = CONST 
    0x461: v461(0x601) = CONST 
    0x464: JUMP v461(0x601)

    Begin block 0x601
    prev=[0x45c], succ=[0x1bde]
    =================================
    0x602: v602(0xc0829421c1d260bd3cb3e0f06cfe2d52db2ce315) = CONST 
    0x618: JUMP v45e(0x1bde)

    Begin block 0x1bde
    prev=[0x601], succ=[]
    =================================
    0x1bdf: v1bdf(0x40) = CONST 
    0x1be2: v1be2 = MLOAD v1bdf(0x40)
    0x1be3: v1be3(0x1) = CONST 
    0x1be5: v1be5(0xa0) = CONST 
    0x1be7: v1be7(0x2) = CONST 
    0x1be9: v1be9(0x10000000000000000000000000000000000000000) = EXP v1be7(0x2), v1be5(0xa0)
    0x1bea: v1bea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1be9(0x10000000000000000000000000000000000000000), v1be3(0x1)
    0x1bed: v1bed = AND v602(0xc0829421c1d260bd3cb3e0f06cfe2d52db2ce315), v1bea(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bef: MSTORE v1be2, v1bed
    0x1bf0: v1bf0 = MLOAD v1bdf(0x40)
    0x1bf4: v1bf4 = SUB v1be2, v1bf0
    0x1bf5: v1bf5(0x20) = CONST 
    0x1bf7: v1bf7 = ADD v1bf5(0x20), v1bf4
    0x1bf9: RETURN v1bf0, v1bf7

}

function bancorConverter()() public {
    Begin block 0x465
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x466: v466 = CALLVALUE 
    0x468: v468 = ISZERO v466
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x465], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x465], succ=[0x619]
    =================================
    0x473: v473(0x1c19) = CONST 
    0x476: v476(0x619) = CONST 
    0x479: JUMP v476(0x619)

    Begin block 0x619
    prev=[0x471], succ=[0x1c19]
    =================================
    0x61a: v61a(0x1) = CONST 
    0x61c: v61c = SLOAD v61a(0x1)
    0x61d: v61d(0x1) = CONST 
    0x61f: v61f(0xa0) = CONST 
    0x621: v621(0x2) = CONST 
    0x623: v623(0x10000000000000000000000000000000000000000) = EXP v621(0x2), v61f(0xa0)
    0x624: v624(0xffffffffffffffffffffffffffffffffffffffff) = SUB v623(0x10000000000000000000000000000000000000000), v61d(0x1)
    0x625: v625 = AND v624(0xffffffffffffffffffffffffffffffffffffffff), v61c
    0x627: JUMP v473(0x1c19)

    Begin block 0x1c19
    prev=[0x619], succ=[]
    =================================
    0x1c1a: v1c1a(0x40) = CONST 
    0x1c1d: v1c1d = MLOAD v1c1a(0x40)
    0x1c1e: v1c1e(0x1) = CONST 
    0x1c20: v1c20(0xa0) = CONST 
    0x1c22: v1c22(0x2) = CONST 
    0x1c24: v1c24(0x10000000000000000000000000000000000000000) = EXP v1c22(0x2), v1c20(0xa0)
    0x1c25: v1c25(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c24(0x10000000000000000000000000000000000000000), v1c1e(0x1)
    0x1c28: v1c28 = AND v625, v1c25(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c2a: MSTORE v1c1d, v1c28
    0x1c2b: v1c2b = MLOAD v1c1a(0x40)
    0x1c2f: v1c2f = SUB v1c1d, v1c2b
    0x1c30: v1c30(0x20) = CONST 
    0x1c32: v1c32 = ADD v1c30(0x20), v1c2f
    0x1c34: RETURN v1c2b, v1c32

}

function bntTokenAddress()() public {
    Begin block 0x47a
    prev=[], succ=[0x482, 0x486]
    =================================
    0x47b: v47b = CALLVALUE 
    0x47d: v47d = ISZERO v47b
    0x47e: v47e(0x486) = CONST 
    0x481: JUMPI v47e(0x486), v47d

    Begin block 0x482
    prev=[0x47a], succ=[]
    =================================
    0x482: v482(0x0) = CONST 
    0x485: REVERT v482(0x0), v482(0x0)

    Begin block 0x486
    prev=[0x47a], succ=[0x628]
    =================================
    0x488: v488(0x1c54) = CONST 
    0x48b: v48b(0x628) = CONST 
    0x48e: JUMP v48b(0x628)

    Begin block 0x628
    prev=[0x486], succ=[0x1c54]
    =================================
    0x629: v629(0x4) = CONST 
    0x62b: v62b = SLOAD v629(0x4)
    0x62c: v62c(0x1) = CONST 
    0x62e: v62e(0xa0) = CONST 
    0x630: v630(0x2) = CONST 
    0x632: v632(0x10000000000000000000000000000000000000000) = EXP v630(0x2), v62e(0xa0)
    0x633: v633(0xffffffffffffffffffffffffffffffffffffffff) = SUB v632(0x10000000000000000000000000000000000000000), v62c(0x1)
    0x634: v634 = AND v633(0xffffffffffffffffffffffffffffffffffffffff), v62b
    0x636: JUMP v488(0x1c54)

    Begin block 0x1c54
    prev=[0x628], succ=[]
    =================================
    0x1c55: v1c55(0x40) = CONST 
    0x1c58: v1c58 = MLOAD v1c55(0x40)
    0x1c59: v1c59(0x1) = CONST 
    0x1c5b: v1c5b(0xa0) = CONST 
    0x1c5d: v1c5d(0x2) = CONST 
    0x1c5f: v1c5f(0x10000000000000000000000000000000000000000) = EXP v1c5d(0x2), v1c5b(0xa0)
    0x1c60: v1c60(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c5f(0x10000000000000000000000000000000000000000), v1c59(0x1)
    0x1c63: v1c63 = AND v634, v1c60(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c65: MSTORE v1c58, v1c63
    0x1c66: v1c66 = MLOAD v1c55(0x40)
    0x1c6a: v1c6a = SUB v1c58, v1c66
    0x1c6b: v1c6b(0x20) = CONST 
    0x1c6d: v1c6d = ADD v1c6b(0x20), v1c6a
    0x1c6f: RETURN v1c66, v1c6d

}

function kyberNetworkProxy()() public {
    Begin block 0x48f
    prev=[], succ=[0x497, 0x49b]
    =================================
    0x490: v490 = CALLVALUE 
    0x492: v492 = ISZERO v490
    0x493: v493(0x49b) = CONST 
    0x496: JUMPI v493(0x49b), v492

    Begin block 0x497
    prev=[0x48f], succ=[]
    =================================
    0x497: v497(0x0) = CONST 
    0x49a: REVERT v497(0x0), v497(0x0)

    Begin block 0x49b
    prev=[0x48f], succ=[0x637]
    =================================
    0x49d: v49d(0x1c8f) = CONST 
    0x4a0: v4a0(0x637) = CONST 
    0x4a3: JUMP v4a0(0x637)

    Begin block 0x637
    prev=[0x49b], succ=[0x1c8f]
    =================================
    0x638: v638(0x0) = CONST 
    0x63a: v63a = SLOAD v638(0x0)
    0x63b: v63b(0x1) = CONST 
    0x63d: v63d(0xa0) = CONST 
    0x63f: v63f(0x2) = CONST 
    0x641: v641(0x10000000000000000000000000000000000000000) = EXP v63f(0x2), v63d(0xa0)
    0x642: v642(0xffffffffffffffffffffffffffffffffffffffff) = SUB v641(0x10000000000000000000000000000000000000000), v63b(0x1)
    0x643: v643 = AND v642(0xffffffffffffffffffffffffffffffffffffffff), v63a
    0x645: JUMP v49d(0x1c8f)

    Begin block 0x1c8f
    prev=[0x637], succ=[]
    =================================
    0x1c90: v1c90(0x40) = CONST 
    0x1c93: v1c93 = MLOAD v1c90(0x40)
    0x1c94: v1c94(0x1) = CONST 
    0x1c96: v1c96(0xa0) = CONST 
    0x1c98: v1c98(0x2) = CONST 
    0x1c9a: v1c9a(0x10000000000000000000000000000000000000000) = EXP v1c98(0x2), v1c96(0xa0)
    0x1c9b: v1c9b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c9a(0x10000000000000000000000000000000000000000), v1c94(0x1)
    0x1c9e: v1c9e = AND v643, v1c9b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ca0: MSTORE v1c93, v1c9e
    0x1ca1: v1ca1 = MLOAD v1c90(0x40)
    0x1ca5: v1ca5 = SUB v1c93, v1ca1
    0x1ca6: v1ca6(0x20) = CONST 
    0x1ca8: v1ca8 = ADD v1ca6(0x20), v1ca5
    0x1caa: RETURN v1ca1, v1ca8

}

function KYBER_ETHER_ADDRESS()() public {
    Begin block 0x4a4
    prev=[], succ=[0x4ac, 0x4b0]
    =================================
    0x4a5: v4a5 = CALLVALUE 
    0x4a7: v4a7 = ISZERO v4a5
    0x4a8: v4a8(0x4b0) = CONST 
    0x4ab: JUMPI v4a8(0x4b0), v4a7

    Begin block 0x4ac
    prev=[0x4a4], succ=[]
    =================================
    0x4ac: v4ac(0x0) = CONST 
    0x4af: REVERT v4ac(0x0), v4ac(0x0)

    Begin block 0x4b0
    prev=[0x4a4], succ=[0x646]
    =================================
    0x4b2: v4b2(0x1cca) = CONST 
    0x4b5: v4b5(0x646) = CONST 
    0x4b8: JUMP v4b5(0x646)

    Begin block 0x646
    prev=[0x4b0], succ=[0x1cca]
    =================================
    0x647: v647(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee) = CONST 
    0x65d: JUMP v4b2(0x1cca)

    Begin block 0x1cca
    prev=[0x646], succ=[]
    =================================
    0x1ccb: v1ccb(0x40) = CONST 
    0x1cce: v1cce = MLOAD v1ccb(0x40)
    0x1ccf: v1ccf(0x1) = CONST 
    0x1cd1: v1cd1(0xa0) = CONST 
    0x1cd3: v1cd3(0x2) = CONST 
    0x1cd5: v1cd5(0x10000000000000000000000000000000000000000) = EXP v1cd3(0x2), v1cd1(0xa0)
    0x1cd6: v1cd6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cd5(0x10000000000000000000000000000000000000000), v1ccf(0x1)
    0x1cd9: v1cd9 = AND v647(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee), v1cd6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cdb: MSTORE v1cce, v1cd9
    0x1cdc: v1cdc = MLOAD v1ccb(0x40)
    0x1ce0: v1ce0 = SUB v1cce, v1cdc
    0x1ce1: v1ce1(0x20) = CONST 
    0x1ce3: v1ce3 = ADD v1ce1(0x20), v1ce0
    0x1ce5: RETURN v1cdc, v1ce3

}

function 0x4b9(v4b9arg0, v4b9arg1, v4b9arg2, v4b9arg3) private {
    Begin block 0x4b9
    prev=[], succ=[0x52a, 0x52e0x4b9]
    =================================
    0x4ba: v4ba(0x0) = CONST 
    0x4bd: v4bd = SLOAD v4ba(0x0)
    0x4be: v4be(0x40) = CONST 
    0x4c1: v4c1 = MLOAD v4be(0x40)
    0x4c2: v4c2(0x809a9e5500000000000000000000000000000000000000000000000000000000) = CONST 
    0x4e4: MSTORE v4c1, v4c2(0x809a9e5500000000000000000000000000000000000000000000000000000000)
    0x4e5: v4e5(0x1) = CONST 
    0x4e7: v4e7(0xa0) = CONST 
    0x4e9: v4e9(0x2) = CONST 
    0x4eb: v4eb(0x10000000000000000000000000000000000000000) = EXP v4e9(0x2), v4e7(0xa0)
    0x4ec: v4ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4eb(0x10000000000000000000000000000000000000000), v4e5(0x1)
    0x4ef: v4ef = AND v4ec(0xffffffffffffffffffffffffffffffffffffffff), v4b9arg2
    0x4f0: v4f0(0x4) = CONST 
    0x4f3: v4f3 = ADD v4c1, v4f0(0x4)
    0x4f4: MSTORE v4f3, v4ef
    0x4f7: v4f7 = AND v4ec(0xffffffffffffffffffffffffffffffffffffffff), v4b9arg1
    0x4f8: v4f8(0x24) = CONST 
    0x4fb: v4fb = ADD v4c1, v4f8(0x24)
    0x4fc: MSTORE v4fb, v4f7
    0x4fd: v4fd(0x44) = CONST 
    0x500: v500 = ADD v4c1, v4fd(0x44)
    0x503: MSTORE v500, v4b9arg0
    0x505: v505 = MLOAD v4be(0x40)
    0x50b: v50b = AND v4bd, v4ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x50d: v50d(0x809a9e55) = CONST 
    0x513: v513(0x64) = CONST 
    0x517: v517 = ADD v4c1, v513(0x64)
    0x51c: v51c = SUB v4c1, v505
    0x51d: v51d = ADD v51c, v513(0x64)
    0x522: v522 = EXTCODESIZE v50b
    0x523: v523 = ISZERO v522
    0x525: v525 = ISZERO v523
    0x526: v526(0x52e) = CONST 
    0x529: JUMPI v526(0x52e), v525

    Begin block 0x52a
    prev=[0x4b9], succ=[]
    =================================
    0x52a: v52a(0x0) = CONST 
    0x52d: REVERT v52a(0x0), v52a(0x0)

    Begin block 0x52e0x4b9
    prev=[0x4b9], succ=[0x5390x4b9, 0x5420x4b9]
    =================================
    0x5300x4b9: v4b9530 = GAS 
    0x5310x4b9: v4b9531 = CALL v4b9530, v50b, v4ba(0x0), v505, v51d, v505, v4be(0x40)
    0x5320x4b9: v4b9532 = ISZERO v4b9531
    0x5340x4b9: v4b9534 = ISZERO v4b9532
    0x5350x4b9: v4b9535(0x542) = CONST 
    0x5380x4b9: JUMPI v4b9535(0x542), v4b9534

    Begin block 0x5390x4b9
    prev=[0x52e0x4b9], succ=[]
    =================================
    0x5390x4b9: v4b9539 = RETURNDATASIZE 
    0x53a0x4b9: v4b953a(0x0) = CONST 
    0x53d0x4b9: RETURNDATACOPY v4b953a(0x0), v4b953a(0x0), v4b9539
    0x53e0x4b9: v4b953e = RETURNDATASIZE 
    0x53f0x4b9: v4b953f(0x0) = CONST 
    0x5410x4b9: REVERT v4b953f(0x0), v4b953e

    Begin block 0x5420x4b9
    prev=[0x52e0x4b9], succ=[0x5540x4b9, 0x5580x4b9]
    =================================
    0x5470x4b9: v4b9547(0x40) = CONST 
    0x5490x4b9: v4b9549 = MLOAD v4b9547(0x40)
    0x54a0x4b9: v4b954a = RETURNDATASIZE 
    0x54b0x4b9: v4b954b(0x40) = CONST 
    0x54e0x4b9: v4b954e = LT v4b954a, v4b954b(0x40)
    0x54f0x4b9: v4b954f = ISZERO v4b954e
    0x5500x4b9: v4b9550(0x558) = CONST 
    0x5530x4b9: JUMPI v4b9550(0x558), v4b954f

    Begin block 0x5540x4b9
    prev=[0x5420x4b9], succ=[]
    =================================
    0x5540x4b9: v4b9554(0x0) = CONST 
    0x5570x4b9: REVERT v4b9554(0x0), v4b9554(0x0)

    Begin block 0x5580x4b9
    prev=[0x5420x4b9], succ=[]
    =================================
    0x55b0x4b9: v4b955b = MLOAD v4b9549
    0x55c0x4b9: v4b955c(0x20) = CONST 
    0x5600x4b9: v4b9560 = ADD v4b9549, v4b955c(0x20)
    0x5610x4b9: v4b9561 = MLOAD v4b9560
    0x56c0x4b9: RETURNPRIVATE v4b9arg3, v4b9561, v4b955b

}

function 0x56d(v56darg0, v56darg1, v56darg2, v56darg3) private {
    Begin block 0x56d
    prev=[], succ=[0x5df, 0x52e0x56d]
    =================================
    0x56e: v56e(0x1) = CONST 
    0x570: v570 = SLOAD v56e(0x1)
    0x571: v571(0x40) = CONST 
    0x574: v574 = MLOAD v571(0x40)
    0x575: v575(0x1e1401f800000000000000000000000000000000000000000000000000000000) = CONST 
    0x597: MSTORE v574, v575(0x1e1401f800000000000000000000000000000000000000000000000000000000)
    0x598: v598(0x1) = CONST 
    0x59a: v59a(0xa0) = CONST 
    0x59c: v59c(0x2) = CONST 
    0x59e: v59e(0x10000000000000000000000000000000000000000) = EXP v59c(0x2), v59a(0xa0)
    0x59f: v59f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59e(0x10000000000000000000000000000000000000000), v598(0x1)
    0x5a2: v5a2 = AND v59f(0xffffffffffffffffffffffffffffffffffffffff), v56darg2
    0x5a3: v5a3(0x4) = CONST 
    0x5a6: v5a6 = ADD v574, v5a3(0x4)
    0x5a7: MSTORE v5a6, v5a2
    0x5aa: v5aa = AND v59f(0xffffffffffffffffffffffffffffffffffffffff), v56darg1
    0x5ab: v5ab(0x24) = CONST 
    0x5ae: v5ae = ADD v574, v5ab(0x24)
    0x5af: MSTORE v5ae, v5aa
    0x5b0: v5b0(0x44) = CONST 
    0x5b3: v5b3 = ADD v574, v5b0(0x44)
    0x5b6: MSTORE v5b3, v56darg0
    0x5b8: v5b8 = MLOAD v571(0x40)
    0x5b9: v5b9(0x0) = CONST 
    0x5bf: v5bf = AND v59f(0xffffffffffffffffffffffffffffffffffffffff), v570
    0x5c1: v5c1(0x1e1401f8) = CONST 
    0x5c7: v5c7(0x64) = CONST 
    0x5cb: v5cb = ADD v574, v5c7(0x64)
    0x5d1: v5d1 = SUB v574, v5b8
    0x5d2: v5d2 = ADD v5d1, v5c7(0x64)
    0x5d7: v5d7 = EXTCODESIZE v5bf
    0x5d8: v5d8 = ISZERO v5d7
    0x5da: v5da = ISZERO v5d8
    0x5db: v5db(0x52e) = CONST 
    0x5de: JUMPI v5db(0x52e), v5da

    Begin block 0x5df
    prev=[0x56d], succ=[]
    =================================
    0x5df: v5df(0x0) = CONST 
    0x5e2: REVERT v5df(0x0), v5df(0x0)

    Begin block 0x52e0x56d
    prev=[0x56d], succ=[0x5420x56d, 0x5390x56d]
    =================================
    0x5300x56d: v56d530 = GAS 
    0x5310x56d: v56d531 = CALL v56d530, v5bf, v5b9(0x0), v5b8, v5d2, v5b8, v571(0x40)
    0x5320x56d: v56d532 = ISZERO v56d531
    0x5340x56d: v56d534 = ISZERO v56d532
    0x5350x56d: v56d535(0x542) = CONST 
    0x5380x56d: JUMPI v56d535(0x542), v56d534

    Begin block 0x5420x56d
    prev=[0x52e0x56d], succ=[0x5580x56d, 0x5540x56d]
    =================================
    0x5470x56d: v56d547(0x40) = CONST 
    0x5490x56d: v56d549 = MLOAD v56d547(0x40)
    0x54a0x56d: v56d54a = RETURNDATASIZE 
    0x54b0x56d: v56d54b(0x40) = CONST 
    0x54e0x56d: v56d54e = LT v56d54a, v56d54b(0x40)
    0x54f0x56d: v56d54f = ISZERO v56d54e
    0x5500x56d: v56d550(0x558) = CONST 
    0x5530x56d: JUMPI v56d550(0x558), v56d54f

    Begin block 0x5580x56d
    prev=[0x5420x56d], succ=[]
    =================================
    0x55b0x56d: v56d55b = MLOAD v56d549
    0x55c0x56d: v56d55c(0x20) = CONST 
    0x5600x56d: v56d560 = ADD v56d549, v56d55c(0x20)
    0x5610x56d: v56d561 = MLOAD v56d560
    0x56c0x56d: RETURNPRIVATE v56darg3, v56d561, v56d55b

    Begin block 0x5540x56d
    prev=[0x5420x56d], succ=[]
    =================================
    0x5540x56d: v56d554(0x0) = CONST 
    0x5570x56d: REVERT v56d554(0x0), v56d554(0x0)

    Begin block 0x5390x56d
    prev=[0x52e0x56d], succ=[]
    =================================
    0x5390x56d: v56d539 = RETURNDATASIZE 
    0x53a0x56d: v56d53a(0x0) = CONST 
    0x53d0x56d: RETURNDATACOPY v56d53a(0x0), v56d53a(0x0), v56d539
    0x53e0x56d: v56d53e = RETURNDATASIZE 
    0x53f0x56d: v56d53f(0x0) = CONST 
    0x5410x56d: REVERT v56d53f(0x0), v56d53e

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xb9, 0x11f]
    =================================
    0x99: v99(0x0) = CONST 
    0x9c: v9c(0x0) = CONST 
    0x9f: v9f(0x0) = CONST 
    0xa2: va2(0x0) = CONST 
    0xa5: va5(0x0) = CONST 
    0xa8: va8 = GAS 
    0xab: vab(0x5af3107a4000) = CONST 
    0xb2: vb2 = CALLVALUE 
    0xb3: vb3 = LT vb2, vab(0x5af3107a4000)
    0xb4: vb4 = ISZERO vb3
    0xb5: vb5(0x11f) = CONST 
    0xb8: JUMPI vb5(0x11f), vb4

    Begin block 0xb9
    prev=[0x98], succ=[]
    =================================
    0xb9: vb9(0x40) = CONST 
    0xbc: vbc = MLOAD vb9(0x40)
    0xbd: vbd(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xdf: MSTORE vbc, vbd(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xe0: ve0(0x20) = CONST 
    0xe2: ve2(0x4) = CONST 
    0xe5: ve5 = ADD vbc, ve2(0x4)
    0xe6: MSTORE ve5, ve0(0x20)
    0xe7: ve7(0x1f) = CONST 
    0xe9: ve9(0x24) = CONST 
    0xec: vec = ADD vbc, ve9(0x24)
    0xed: MSTORE vec, ve7(0x1f)
    0xee: vee(0x4d696e2074726164696e6720616d6f756e74206e6f7420726561636865642e00) = CONST 
    0x10f: v10f(0x44) = CONST 
    0x112: v112 = ADD vbc, v10f(0x44)
    0x113: MSTORE v112, vee(0x4d696e2074726164696e6720616d6f756e74206e6f7420726561636865642e00)
    0x115: v115 = MLOAD vb9(0x40)
    0x119: v119 = SUB vbc, v115
    0x11a: v11a(0x64) = CONST 
    0x11c: v11c = ADD v11a(0x64), v119
    0x11e: REVERT v115, v11c

    Begin block 0x11f
    prev=[0x98], succ=[0x15b]
    =================================
    0x120: v120(0x2) = CONST 
    0x122: v122 = SLOAD v120(0x2)
    0x123: v123(0x3) = CONST 
    0x125: v125 = SLOAD v123(0x3)
    0x126: v126(0x4) = CONST 
    0x128: v128 = SLOAD v126(0x4)
    0x129: v129(0x1) = CONST 
    0x12b: v12b(0xa0) = CONST 
    0x12d: v12d(0x2) = CONST 
    0x12f: v12f(0x10000000000000000000000000000000000000000) = EXP v12d(0x2), v12b(0xa0)
    0x130: v130(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f(0x10000000000000000000000000000000000000000), v129(0x1)
    0x133: v133 = AND v130(0xffffffffffffffffffffffffffffffffffffffff), v122
    0x138: v138 = AND v130(0xffffffffffffffffffffffffffffffffffffffff), v125
    0x13b: v13b(0x15b) = CONST 
    0x13f: v13f(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee) = CONST 
    0x155: v155 = AND v128, v130(0xffffffffffffffffffffffffffffffffffffffff)
    0x156: v156 = CALLVALUE 
    0x157: v157(0x4b9) = CONST 
    0x15a: v15a_0, v15a_1 = CALLPRIVATE v157(0x4b9), v156, v155, v13f(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee), v13b(0x15b)

    Begin block 0x15b
    prev=[0x11f], succ=[0x18c]
    =================================
    0x15c: v15c(0x4) = CONST 
    0x15e: v15e = SLOAD v15c(0x4)
    0x164: v164(0x18c) = CONST 
    0x168: v168(0xc0829421c1d260bd3cb3e0f06cfe2d52db2ce315) = CONST 
    0x17e: v17e(0x1) = CONST 
    0x180: v180(0xa0) = CONST 
    0x182: v182(0x2) = CONST 
    0x184: v184(0x10000000000000000000000000000000000000000) = EXP v182(0x2), v180(0xa0)
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = SUB v184(0x10000000000000000000000000000000000000000), v17e(0x1)
    0x186: v186 = AND v185(0xffffffffffffffffffffffffffffffffffffffff), v15e
    0x187: v187 = CALLVALUE 
    0x188: v188(0x56d) = CONST 
    0x18b: v18b_0, v18b_1 = CALLPRIVATE v188(0x56d), v187, v186, v168(0xc0829421c1d260bd3cb3e0f06cfe2d52db2ce315), v164(0x18c)

    Begin block 0x18c
    prev=[0x15b], succ=[0x1a6, 0x29d]
    =================================
    0x194: v194 = CALLVALUE 
    0x196: v196 = MUL v15a_1, v194
    0x19b: v19b = ADD v18b_0, v18b_1
    0x19c: v19c(0x0) = CONST 
    0x1a0: v1a0 = GT v196, v19b
    0x1a1: v1a1 = ISZERO v1a0
    0x1a2: v1a2(0x29d) = CONST 
    0x1a5: JUMPI v1a2(0x29d), v1a1

    Begin block 0x1a6
    prev=[0x18c], succ=[0x391]
    =================================
    0x1a7: v1a7(0x40) = CONST 
    0x1aa: v1aa = MLOAD v1a7(0x40)
    0x1ab: v1ab(0x62616e636f720000000000000000000000000000000000000000000000000000) = CONST 
    0x1cd: MSTORE v1aa, v1ab(0x62616e636f720000000000000000000000000000000000000000000000000000)
    0x1cf: v1cf = MLOAD v1a7(0x40)
    0x1d3: v1d3 = SUB v1aa, v1cf
    0x1d4: v1d4(0x6) = CONST 
    0x1d6: v1d6 = ADD v1d4(0x6), v1d3
    0x1d8: v1d8 = SHA3 v1cf, v1d6
    0x1d9: v1d9(0x6275790000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1fb: MSTORE v1cf, v1d9(0x6275790000000000000000000000000000000000000000000000000000000000)
    0x1fd: v1fd = MLOAD v1a7(0x40)
    0x201: v201 = SUB v1cf, v1fd
    0x202: v202(0x3) = CONST 
    0x204: v204 = ADD v202(0x3), v201
    0x206: v206 = SHA3 v1fd, v204
    0x209: v209 = SUB v196, v19b
    0x20f: v20f(0x0) = CONST 
    0x212: v212 = MLOAD v20f(0x0)
    0x213: v213(0x20) = CONST 
    0x215: v215(0x65f) = CONST 
    0x21d: MSTORE v20f(0x0), v212
    0x21f: v21f(0x0) = CONST 
    0x222: LOG4 v1fd, v21f(0x0), vb20a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4), v206, v19b, v1d8
    0x223: v223(0x40) = CONST 
    0x226: v226 = MLOAD v223(0x40)
    0x227: v227(0x6b79626572000000000000000000000000000000000000000000000000000000) = CONST 
    0x249: MSTORE v226, v227(0x6b79626572000000000000000000000000000000000000000000000000000000)
    0x24b: v24b = MLOAD v223(0x40)
    0x24f: v24f = SUB v226, v24b
    0x250: v250(0x5) = CONST 
    0x252: v252 = ADD v250(0x5), v24f
    0x254: v254 = SHA3 v24b, v252
    0x255: v255(0x73656c6c00000000000000000000000000000000000000000000000000000000) = CONST 
    0x277: MSTORE v24b, v255(0x73656c6c00000000000000000000000000000000000000000000000000000000)
    0x279: v279 = MLOAD v223(0x40)
    0x27d: v27d = SUB v24b, v279
    0x27e: v27e(0x4) = CONST 
    0x280: v280 = ADD v27e(0x4), v27d
    0x282: v282 = SHA3 v279, v280
    0x285: v285(0x0) = CONST 
    0x288: v288 = MLOAD v285(0x0)
    0x289: v289(0x20) = CONST 
    0x28b: v28b(0x65f) = CONST 
    0x293: MSTORE v285(0x0), v288
    0x295: v295(0x0) = CONST 
    0x298: LOG4 v279, v295(0x0), vc60a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4), v282, v196, v254
    0x299: v299(0x391) = CONST 
    0x29c: JUMP v299(0x391)
    0xb20a: vb20a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4) = CONST 
    0xc60a: vc60a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4) = CONST 

    Begin block 0x391
    prev=[0x1a6, 0x29d], succ=[]
    =================================
    0x39c: STOP 

    Begin block 0x29d
    prev=[0x18c], succ=[0x391]
    =================================
    0x29f: v29f(0x40) = CONST 
    0x2a2: v2a2 = MLOAD v29f(0x40)
    0x2a3: v2a3(0x6b79626572000000000000000000000000000000000000000000000000000000) = CONST 
    0x2c5: MSTORE v2a2, v2a3(0x6b79626572000000000000000000000000000000000000000000000000000000)
    0x2c7: v2c7 = MLOAD v29f(0x40)
    0x2cb: v2cb = SUB v2a2, v2c7
    0x2cc: v2cc(0x5) = CONST 
    0x2ce: v2ce = ADD v2cc(0x5), v2cb
    0x2d0: v2d0 = SHA3 v2c7, v2ce
    0x2d1: v2d1(0x6275790000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f3: MSTORE v2c7, v2d1(0x6275790000000000000000000000000000000000000000000000000000000000)
    0x2f5: v2f5 = MLOAD v29f(0x40)
    0x2f9: v2f9 = SUB v2c7, v2f5
    0x2fa: v2fa(0x3) = CONST 
    0x2fc: v2fc = ADD v2fa(0x3), v2f9
    0x2fe: v2fe = SHA3 v2f5, v2fc
    0x301: v301 = SUB v19b, v196
    0x307: v307(0x0) = CONST 
    0x30a: v30a = MLOAD v307(0x0)
    0x30b: v30b(0x20) = CONST 
    0x30d: v30d(0x65f) = CONST 
    0x315: MSTORE v307(0x0), v30a
    0x317: v317(0x0) = CONST 
    0x31a: LOG4 v2f5, v317(0x0), vda0a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4), v2fe, v196, v2d0
    0x31b: v31b(0x40) = CONST 
    0x31e: v31e = MLOAD v31b(0x40)
    0x31f: v31f(0x62616e636f720000000000000000000000000000000000000000000000000000) = CONST 
    0x341: MSTORE v31e, v31f(0x62616e636f720000000000000000000000000000000000000000000000000000)
    0x343: v343 = MLOAD v31b(0x40)
    0x347: v347 = SUB v31e, v343
    0x348: v348(0x6) = CONST 
    0x34a: v34a = ADD v348(0x6), v347
    0x34c: v34c = SHA3 v343, v34a
    0x34d: v34d(0x73656c6c00000000000000000000000000000000000000000000000000000000) = CONST 
    0x36f: MSTORE v343, v34d(0x73656c6c00000000000000000000000000000000000000000000000000000000)
    0x371: v371 = MLOAD v31b(0x40)
    0x375: v375 = SUB v343, v371
    0x376: v376(0x4) = CONST 
    0x378: v378 = ADD v376(0x4), v375
    0x37a: v37a = SHA3 v371, v378
    0x37d: v37d(0x0) = CONST 
    0x380: v380 = MLOAD v37d(0x0)
    0x381: v381(0x20) = CONST 
    0x383: v383(0x65f) = CONST 
    0x38b: MSTORE v37d(0x0), v380
    0x38d: v38d(0x0) = CONST 
    0x390: LOG4 v371, v38d(0x0), vee0a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4), v37a, v19b, v34c
    0xd4c: vd4c(0x391) = CONST 
    0xd6c: JUMP vd4c(0x391)
    0xda0a: vda0a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4) = CONST 
    0xee0a: vee0a(0xdb4bc9ea615a9e368a71da13b9465c8120b16364fb544634cc2db9a1ecc371b4) = CONST 

}

