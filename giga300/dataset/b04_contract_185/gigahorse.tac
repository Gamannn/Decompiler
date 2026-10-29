// ---- Gigahorse recovered facts ----
// Contract: b04_contract_185
// Public functions (12):
//   balanceOf(address)  [0x70a08231]
//   changeOwner(address)  [0xa6f9dae1]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   killMe()  [0xb603cd80]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   standard()  [0x5a3b7e42]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   withdraw()  [0x3ccfd60b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
// Access-guarded functions (3):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   killMe() guarded by stor0x0_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x17364]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xfb64: vfb64(0x17364) = CONST 
    0xfb84: JUMPI vfb64(0x17364), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x17d64]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x10564: v10564(0x17d64) = CONST 
    0x10584: JUMPI v10564(0x17d64), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x18764]
    =================================
    0x41: v41(0x18160ddd) = CONST 
    0x46: v46 = EQ v41(0x18160ddd), v34
    0x10f64: v10f64(0x18764) = CONST 
    0x10f84: JUMPI v10f64(0x18764), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x19164]
    =================================
    0x4c: v4c(0x313ce567) = CONST 
    0x51: v51 = EQ v4c(0x313ce567), v34
    0x11964: v11964(0x19164) = CONST 
    0x11984: JUMPI v11964(0x19164), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x19b64]
    =================================
    0x57: v57(0x3ccfd60b) = CONST 
    0x5c: v5c = EQ v57(0x3ccfd60b), v34
    0x12364: v12364(0x19b64) = CONST 
    0x12384: JUMPI v12364(0x19b64), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x1a564]
    =================================
    0x62: v62(0x5a3b7e42) = CONST 
    0x67: v67 = EQ v62(0x5a3b7e42), v34
    0x12d64: v12d64(0x1a564) = CONST 
    0x12d84: JUMPI v12d64(0x1a564), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1af64]
    =================================
    0x6d: v6d(0x70a08231) = CONST 
    0x72: v72 = EQ v6d(0x70a08231), v34
    0x13764: v13764(0x1af64) = CONST 
    0x13784: JUMPI v13764(0x1af64), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1b964]
    =================================
    0x78: v78(0x8da5cb5b) = CONST 
    0x7d: v7d = EQ v78(0x8da5cb5b), v34
    0x14164: v14164(0x1b964) = CONST 
    0x14184: JUMPI v14164(0x1b964), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1c364]
    =================================
    0x83: v83(0x95d89b41) = CONST 
    0x88: v88 = EQ v83(0x95d89b41), v34
    0x14b64: v14b64(0x1c364) = CONST 
    0x14b84: JUMPI v14b64(0x1c364), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x1cd64]
    =================================
    0x8e: v8e(0xa6f9dae1) = CONST 
    0x93: v93 = EQ v8e(0xa6f9dae1), v34
    0x15564: v15564(0x1cd64) = CONST 
    0x15584: JUMPI v15564(0x1cd64), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x1d764]
    =================================
    0x99: v99(0xa9059cbb) = CONST 
    0x9e: v9e = EQ v99(0xa9059cbb), v34
    0x15f64: v15f64(0x1d764) = CONST 
    0x15f84: JUMPI v15f64(0x1d764), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0x1e164, 0x17364]
    =================================
    0xa4: va4(0xb603cd80) = CONST 
    0xa9: va9 = EQ va4(0xb603cd80), v34
    0x16964: v16964(0x1e164) = CONST 
    0x16984: JUMPI v16964(0x1e164), va9

    Begin block 0x1e164
    prev=[0xa3], succ=[]
    =================================
    0x1e184: v1e184(0x396) = CONST 
    0x1e1a4: CALLPRIVATE v1e184(0x396)

    Begin block 0x17364
    prev=[0x0, 0xa3], succ=[]
    =================================
    0x17384: v17384(0xae) = CONST 
    0x173a4: CALLPRIVATE v17384(0xae)

    Begin block 0x1d764
    prev=[0x98], succ=[]
    =================================
    0x1d784: v1d784(0x374) = CONST 
    0x1d7a4: CALLPRIVATE v1d784(0x374)

    Begin block 0x1cd64
    prev=[0x8d], succ=[]
    =================================
    0x1cd84: v1cd84(0x355) = CONST 
    0x1cda4: CALLPRIVATE v1cd84(0x355)

    Begin block 0x1c364
    prev=[0x82], succ=[]
    =================================
    0x1c384: v1c384(0x342) = CONST 
    0x1c3a4: CALLPRIVATE v1c384(0x342)

    Begin block 0x1b964
    prev=[0x77], succ=[]
    =================================
    0x1b984: v1b984(0x313) = CONST 
    0x1b9a4: CALLPRIVATE v1b984(0x313)

    Begin block 0x1af64
    prev=[0x6c], succ=[]
    =================================
    0x1af84: v1af84(0x2f4) = CONST 
    0x1afa4: CALLPRIVATE v1af84(0x2f4)

    Begin block 0x1a564
    prev=[0x61], succ=[]
    =================================
    0x1a584: v1a584(0x2e1) = CONST 
    0x1a5a4: CALLPRIVATE v1a584(0x2e1)

    Begin block 0x19b64
    prev=[0x56], succ=[]
    =================================
    0x19b84: v19b84(0x2cc) = CONST 
    0x19ba4: CALLPRIVATE v19b84(0x2cc)

    Begin block 0x19164
    prev=[0x4b], succ=[]
    =================================
    0x19184: v19184(0x2a3) = CONST 
    0x191a4: CALLPRIVATE v19184(0x2a3)

    Begin block 0x18764
    prev=[0x40], succ=[]
    =================================
    0x18784: v18784(0x27e) = CONST 
    0x187a4: CALLPRIVATE v18784(0x27e)

    Begin block 0x17d64
    prev=[0xd], succ=[]
    =================================
    0x17d84: v17d84(0x1f4) = CONST 
    0x17da4: CALLPRIVATE v17d84(0x1f4)

}

function name()() public {
    Begin block 0x1f4
    prev=[], succ=[0x1fb, 0x1ff]
    =================================
    0x1f5: v1f5 = CALLVALUE 
    0x1f6: v1f6 = ISZERO v1f5
    0x1f7: v1f7(0x1ff) = CONST 
    0x1fa: JUMPI v1f7(0x1ff), v1f6

    Begin block 0x1fb
    prev=[0x1f4], succ=[]
    =================================
    0x1fb: v1fb(0x0) = CONST 
    0x1fe: REVERT v1fb(0x0), v1fb(0x0)

    Begin block 0x1ff
    prev=[0x1f4], succ=[0x57e0]
    =================================
    0x200: v200(0x57e0) = CONST 
    0x203: v203(0x3a9) = CONST 
    0x206: v206_0, v206_1 = CALLPRIVATE v203(0x3a9), v200(0x57e0)

    Begin block 0x57e0
    prev=[0x1ff], succ=[0x22b0x1f4]
    =================================
    0x57e1: v57e1(0x40) = CONST 
    0x57e3: v57e3 = MLOAD v57e1(0x40)
    0x57e4: v57e4(0x20) = CONST 
    0x57e8: MSTORE v57e3, v57e4(0x20)
    0x57ec: v57ec = ADD v57e3, v57e4(0x20)
    0x57f0: v57f0 = MLOAD v206_0
    0x57f2: MSTORE v57ec, v57f0
    0x57f3: v57f3(0x20) = CONST 
    0x57f5: v57f5 = ADD v57f3(0x20), v57ec
    0x57f9: v57f9 = MLOAD v206_0
    0x57fb: v57fb(0x20) = CONST 
    0x57fd: v57fd = ADD v57fb(0x20), v206_0
    0x5802: v5802(0x0) = CONST 
    0x6399: v6399(0x22b) = CONST 
    0x63b9: JUMP v6399(0x22b)

    Begin block 0x22b0x1f4
    prev=[0x57e0, 0x2340x1f4], succ=[0x2340x1f4, 0x2430x1f4]
    =================================
    0x22b0x1f4_0x0: v22b1f4_0 = PHI v5802(0x0), v1f423e
    0x22e0x1f4: v1f422e = LT v22b1f4_0, v57f9
    0x22f0x1f4: v1f422f = ISZERO v1f422e
    0x2300x1f4: v1f4230(0x243) = CONST 
    0x2330x1f4: JUMPI v1f4230(0x243), v1f422f

    Begin block 0x2340x1f4
    prev=[0x22b0x1f4], succ=[0x22b0x1f4]
    =================================
    0x2340x1f4_0x0: v2341f4_0 = PHI v5802(0x0), v1f423e
    0x2360x1f4: v1f4236 = ADD v57fd, v2341f4_0
    0x2370x1f4: v1f4237 = MLOAD v1f4236
    0x23a0x1f4: v1f423a = ADD v2341f4_0, v57f5
    0x23b0x1f4: MSTORE v1f423a, v1f4237
    0x23c0x1f4: v1f423c(0x20) = CONST 
    0x23e0x1f4: v1f423e = ADD v1f423c(0x20), v2341f4_0
    0x23f0x1f4: v1f423f(0x22b) = CONST 
    0x2420x1f4: JUMP v1f423f(0x22b)

    Begin block 0x2430x1f4
    prev=[0x22b0x1f4], succ=[0x2570x1f4, 0x2700x1f4]
    =================================
    0x24c0x1f4: v1f424c = ADD v57f9, v57f5
    0x24e0x1f4: v1f424e(0x1f) = CONST 
    0x2500x1f4: v1f4250 = AND v1f424e(0x1f), v57f9
    0x2520x1f4: v1f4252 = ISZERO v1f4250
    0x2530x1f4: v1f4253(0x270) = CONST 
    0x2560x1f4: JUMPI v1f4253(0x270), v1f4252

    Begin block 0x2570x1f4
    prev=[0x2430x1f4], succ=[0x2700x1f4]
    =================================
    0x2590x1f4: v1f4259 = SUB v1f424c, v1f4250
    0x25b0x1f4: v1f425b = MLOAD v1f4259
    0x25c0x1f4: v1f425c(0x1) = CONST 
    0x25f0x1f4: v1f425f(0x20) = CONST 
    0x2610x1f4: v1f4261 = SUB v1f425f(0x20), v1f4250
    0x2620x1f4: v1f4262(0x100) = CONST 
    0x2650x1f4: v1f4265 = EXP v1f4262(0x100), v1f4261
    0x2660x1f4: v1f4266 = SUB v1f4265, v1f425c(0x1)
    0x2670x1f4: v1f4267 = NOT v1f4266
    0x2680x1f4: v1f4268 = AND v1f4267, v1f425b
    0x26a0x1f4: MSTORE v1f4259, v1f4268
    0x26b0x1f4: v1f426b(0x20) = CONST 
    0x26d0x1f4: v1f426d = ADD v1f426b(0x20), v1f4259
    0x17c00x1f4: v1f417c0(0x270) = CONST 
    0x17e00x1f4: JUMP v1f417c0(0x270)

    Begin block 0x2700x1f4
    prev=[0x2430x1f4, 0x2570x1f4], succ=[]
    =================================
    0x2700x1f4_0x1: v2701f4_1 = PHI v1f424c, v1f426d
    0x2760x1f4: v1f4276(0x40) = CONST 
    0x2780x1f4: v1f4278 = MLOAD v1f4276(0x40)
    0x27b0x1f4: v1f427b = SUB v2701f4_1, v1f4278
    0x27d0x1f4: RETURN v1f4278, v1f427b

}

function totalSupply()() public {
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
    prev=[0x27e], succ=[0x447]
    =================================
    0x28a: v28a(0x63d9) = CONST 
    0x28d: v28d(0x447) = CONST 
    0x290: JUMP v28d(0x447)

    Begin block 0x447
    prev=[0x289], succ=[0x63d9]
    =================================
    0x448: v448(0x1) = CONST 
    0x44a: v44a = SLOAD v448(0x1)
    0x44c: JUMP v28a(0x63d9)

    Begin block 0x63d9
    prev=[0x447], succ=[]
    =================================
    0x63da: v63da(0x40) = CONST 
    0x63dc: v63dc = MLOAD v63da(0x40)
    0x63df: MSTORE v63dc, v44a
    0x63e0: v63e0(0x20) = CONST 
    0x63e2: v63e2 = ADD v63e0(0x20), v63dc
    0x63e3: v63e3(0x40) = CONST 
    0x63e5: v63e5 = MLOAD v63e3(0x40)
    0x63e8: v63e8 = SUB v63e2, v63e5
    0x63ea: RETURN v63e5, v63e8

}

function decimals()() public {
    Begin block 0x2a3
    prev=[], succ=[0x2aa, 0x2ae]
    =================================
    0x2a4: v2a4 = CALLVALUE 
    0x2a5: v2a5 = ISZERO v2a4
    0x2a6: v2a6(0x2ae) = CONST 
    0x2a9: JUMPI v2a6(0x2ae), v2a5

    Begin block 0x2aa
    prev=[0x2a3], succ=[]
    =================================
    0x2aa: v2aa(0x0) = CONST 
    0x2ad: REVERT v2aa(0x0), v2aa(0x0)

    Begin block 0x2ae
    prev=[0x2a3], succ=[0x44d]
    =================================
    0x2af: v2af(0x2b6) = CONST 
    0x2b2: v2b2(0x44d) = CONST 
    0x2b5: JUMP v2b2(0x44d)

    Begin block 0x44d
    prev=[0x2ae], succ=[0x2b6]
    =================================
    0x44e: v44e(0x6) = CONST 
    0x450: v450 = SLOAD v44e(0x6)
    0x451: v451(0xff) = CONST 
    0x453: v453 = AND v451(0xff), v450
    0x455: JUMP v2af(0x2b6)

    Begin block 0x2b6
    prev=[0x44d], succ=[]
    =================================
    0x2b7: v2b7(0x40) = CONST 
    0x2b9: v2b9 = MLOAD v2b7(0x40)
    0x2ba: v2ba(0xff) = CONST 
    0x2be: v2be = AND v453, v2ba(0xff)
    0x2c0: MSTORE v2b9, v2be
    0x2c1: v2c1(0x20) = CONST 
    0x2c3: v2c3 = ADD v2c1(0x20), v2b9
    0x2c4: v2c4(0x40) = CONST 
    0x2c6: v2c6 = MLOAD v2c4(0x40)
    0x2c9: v2c9 = SUB v2c3, v2c6
    0x2cb: RETURN v2c6, v2c9

}

function withdraw()() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d3, 0x2d7]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2ce: v2ce = ISZERO v2cd
    0x2cf: v2cf(0x2d7) = CONST 
    0x2d2: JUMPI v2cf(0x2d7), v2ce

    Begin block 0x2d3
    prev=[0x2cc], succ=[]
    =================================
    0x2d3: v2d3(0x0) = CONST 
    0x2d6: REVERT v2d3(0x0), v2d3(0x0)

    Begin block 0x2d7
    prev=[0x2cc], succ=[0x640a]
    =================================
    0x2d8: v2d8(0x640a) = CONST 
    0x2db: v2db(0x456) = CONST 
    0x2de: CALLPRIVATE v2db(0x456), v2d8(0x640a)

    Begin block 0x640a
    prev=[0x2d7], succ=[]
    =================================
    0x640b: STOP 

}

function standard()() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e8, 0x2ec]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e3: v2e3 = ISZERO v2e2
    0x2e4: v2e4(0x2ec) = CONST 
    0x2e7: JUMPI v2e4(0x2ec), v2e3

    Begin block 0x2e8
    prev=[0x2e1], succ=[]
    =================================
    0x2e8: v2e8(0x0) = CONST 
    0x2eb: REVERT v2e8(0x0), v2e8(0x0)

    Begin block 0x2ec
    prev=[0x2e1], succ=[0x642b]
    =================================
    0x2ed: v2ed(0x642b) = CONST 
    0x2f0: v2f0(0x4ac) = CONST 
    0x2f3: v2f3_0, v2f3_1 = CALLPRIVATE v2f0(0x4ac), v2ed(0x642b)

    Begin block 0x642b
    prev=[0x2ec], succ=[0x22b0x2e1]
    =================================
    0x642c: v642c(0x40) = CONST 
    0x642e: v642e = MLOAD v642c(0x40)
    0x642f: v642f(0x20) = CONST 
    0x6433: MSTORE v642e, v642f(0x20)
    0x6437: v6437 = ADD v642e, v642f(0x20)
    0x643b: v643b = MLOAD v2f3_0
    0x643d: MSTORE v6437, v643b
    0x643e: v643e(0x20) = CONST 
    0x6440: v6440 = ADD v643e(0x20), v6437
    0x6444: v6444 = MLOAD v2f3_0
    0x6446: v6446(0x20) = CONST 
    0x6448: v6448 = ADD v6446(0x20), v2f3_0
    0x644d: v644d(0x0) = CONST 
    0x6fe4: v6fe4(0x22b) = CONST 
    0x7004: JUMP v6fe4(0x22b)

    Begin block 0x22b0x2e1
    prev=[0x642b, 0x2340x2e1], succ=[0x2430x2e1, 0x2340x2e1]
    =================================
    0x22b0x2e1_0x0: v22b2e1_0 = PHI v644d(0x0), v2e123e
    0x22e0x2e1: v2e122e = LT v22b2e1_0, v6444
    0x22f0x2e1: v2e122f = ISZERO v2e122e
    0x2300x2e1: v2e1230(0x243) = CONST 
    0x2330x2e1: JUMPI v2e1230(0x243), v2e122f

    Begin block 0x2430x2e1
    prev=[0x22b0x2e1], succ=[0x2570x2e1, 0x2700x2e1]
    =================================
    0x24c0x2e1: v2e124c = ADD v6444, v6440
    0x24e0x2e1: v2e124e(0x1f) = CONST 
    0x2500x2e1: v2e1250 = AND v2e124e(0x1f), v6444
    0x2520x2e1: v2e1252 = ISZERO v2e1250
    0x2530x2e1: v2e1253(0x270) = CONST 
    0x2560x2e1: JUMPI v2e1253(0x270), v2e1252

    Begin block 0x2570x2e1
    prev=[0x2430x2e1], succ=[0x2700x2e1]
    =================================
    0x2590x2e1: v2e1259 = SUB v2e124c, v2e1250
    0x25b0x2e1: v2e125b = MLOAD v2e1259
    0x25c0x2e1: v2e125c(0x1) = CONST 
    0x25f0x2e1: v2e125f(0x20) = CONST 
    0x2610x2e1: v2e1261 = SUB v2e125f(0x20), v2e1250
    0x2620x2e1: v2e1262(0x100) = CONST 
    0x2650x2e1: v2e1265 = EXP v2e1262(0x100), v2e1261
    0x2660x2e1: v2e1266 = SUB v2e1265, v2e125c(0x1)
    0x2670x2e1: v2e1267 = NOT v2e1266
    0x2680x2e1: v2e1268 = AND v2e1267, v2e125b
    0x26a0x2e1: MSTORE v2e1259, v2e1268
    0x26b0x2e1: v2e126b(0x20) = CONST 
    0x26d0x2e1: v2e126d = ADD v2e126b(0x20), v2e1259
    0x17c00x2e1: v2e117c0(0x270) = CONST 
    0x17e00x2e1: JUMP v2e117c0(0x270)

    Begin block 0x2700x2e1
    prev=[0x2430x2e1, 0x2570x2e1], succ=[]
    =================================
    0x2700x2e1_0x1: v2702e1_1 = PHI v2e126d, v2e124c
    0x2760x2e1: v2e1276(0x40) = CONST 
    0x2780x2e1: v2e1278 = MLOAD v2e1276(0x40)
    0x27b0x2e1: v2e127b = SUB v2702e1_1, v2e1278
    0x27d0x2e1: RETURN v2e1278, v2e127b

    Begin block 0x2340x2e1
    prev=[0x22b0x2e1], succ=[0x22b0x2e1]
    =================================
    0x2340x2e1_0x0: v2342e1_0 = PHI v644d(0x0), v2e123e
    0x2360x2e1: v2e1236 = ADD v6448, v2342e1_0
    0x2370x2e1: v2e1237 = MLOAD v2e1236
    0x23a0x2e1: v2e123a = ADD v2342e1_0, v6440
    0x23b0x2e1: MSTORE v2e123a, v2e1237
    0x23c0x2e1: v2e123c(0x20) = CONST 
    0x23e0x2e1: v2e123e = ADD v2e123c(0x20), v2342e1_0
    0x23f0x2e1: v2e123f(0x22b) = CONST 
    0x2420x2e1: JUMP v2e123f(0x22b)

}

function balanceOf(address)() public {
    Begin block 0x2f4
    prev=[], succ=[0x2fb, 0x2ff]
    =================================
    0x2f5: v2f5 = CALLVALUE 
    0x2f6: v2f6 = ISZERO v2f5
    0x2f7: v2f7(0x2ff) = CONST 
    0x2fa: JUMPI v2f7(0x2ff), v2f6

    Begin block 0x2fb
    prev=[0x2f4], succ=[]
    =================================
    0x2fb: v2fb(0x0) = CONST 
    0x2fe: REVERT v2fb(0x0), v2fb(0x0)

    Begin block 0x2ff
    prev=[0x2f4], succ=[0x517]
    =================================
    0x300: v300(0x7024) = CONST 
    0x303: v303(0x1) = CONST 
    0x305: v305(0xa0) = CONST 
    0x307: v307(0x2) = CONST 
    0x309: v309(0x10000000000000000000000000000000000000000) = EXP v307(0x2), v305(0xa0)
    0x30a: v30a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v309(0x10000000000000000000000000000000000000000), v303(0x1)
    0x30b: v30b(0x4) = CONST 
    0x30d: v30d = CALLDATALOAD v30b(0x4)
    0x30e: v30e = AND v30d, v30a(0xffffffffffffffffffffffffffffffffffffffff)
    0x30f: v30f(0x517) = CONST 
    0x312: JUMP v30f(0x517)

    Begin block 0x517
    prev=[0x2ff], succ=[0x7024]
    =================================
    0x518: v518(0x2) = CONST 
    0x51a: v51a(0x20) = CONST 
    0x51c: MSTORE v51a(0x20), v518(0x2)
    0x51d: v51d(0x0) = CONST 
    0x521: MSTORE v51d(0x0), v30e
    0x522: v522(0x40) = CONST 
    0x525: v525 = SHA3 v51d(0x0), v522(0x40)
    0x526: v526 = SLOAD v525
    0x528: JUMP v300(0x7024)

    Begin block 0x7024
    prev=[0x517], succ=[]
    =================================
    0x7025: v7025(0x40) = CONST 
    0x7027: v7027 = MLOAD v7025(0x40)
    0x702a: MSTORE v7027, v526
    0x702b: v702b(0x20) = CONST 
    0x702d: v702d = ADD v702b(0x20), v7027
    0x702e: v702e(0x40) = CONST 
    0x7030: v7030 = MLOAD v702e(0x40)
    0x7033: v7033 = SUB v702d, v7030
    0x7035: RETURN v7030, v7033

}

function owner()() public {
    Begin block 0x313
    prev=[], succ=[0x31a, 0x31e]
    =================================
    0x314: v314 = CALLVALUE 
    0x315: v315 = ISZERO v314
    0x316: v316(0x31e) = CONST 
    0x319: JUMPI v316(0x31e), v315

    Begin block 0x31a
    prev=[0x313], succ=[]
    =================================
    0x31a: v31a(0x0) = CONST 
    0x31d: REVERT v31a(0x0), v31a(0x0)

    Begin block 0x31e
    prev=[0x313], succ=[0x529]
    =================================
    0x31f: v31f(0x326) = CONST 
    0x322: v322(0x529) = CONST 
    0x325: JUMP v322(0x529)

    Begin block 0x529
    prev=[0x31e], succ=[0x326]
    =================================
    0x52a: v52a(0x0) = CONST 
    0x52c: v52c = SLOAD v52a(0x0)
    0x52d: v52d(0x1) = CONST 
    0x52f: v52f(0xa0) = CONST 
    0x531: v531(0x2) = CONST 
    0x533: v533(0x10000000000000000000000000000000000000000) = EXP v531(0x2), v52f(0xa0)
    0x534: v534(0xffffffffffffffffffffffffffffffffffffffff) = SUB v533(0x10000000000000000000000000000000000000000), v52d(0x1)
    0x535: v535 = AND v534(0xffffffffffffffffffffffffffffffffffffffff), v52c
    0x537: JUMP v31f(0x326)

    Begin block 0x326
    prev=[0x529], succ=[]
    =================================
    0x327: v327(0x40) = CONST 
    0x329: v329 = MLOAD v327(0x40)
    0x32a: v32a(0x1) = CONST 
    0x32c: v32c(0xa0) = CONST 
    0x32e: v32e(0x2) = CONST 
    0x330: v330(0x10000000000000000000000000000000000000000) = EXP v32e(0x2), v32c(0xa0)
    0x331: v331(0xffffffffffffffffffffffffffffffffffffffff) = SUB v330(0x10000000000000000000000000000000000000000), v32a(0x1)
    0x334: v334 = AND v535, v331(0xffffffffffffffffffffffffffffffffffffffff)
    0x336: MSTORE v329, v334
    0x337: v337(0x20) = CONST 
    0x339: v339 = ADD v337(0x20), v329
    0x33a: v33a(0x40) = CONST 
    0x33c: v33c = MLOAD v33a(0x40)
    0x33f: v33f = SUB v339, v33c
    0x341: RETURN v33c, v33f

}

function symbol()() public {
    Begin block 0x342
    prev=[], succ=[0x349, 0x34d]
    =================================
    0x343: v343 = CALLVALUE 
    0x344: v344 = ISZERO v343
    0x345: v345(0x34d) = CONST 
    0x348: JUMPI v345(0x34d), v344

    Begin block 0x349
    prev=[0x342], succ=[]
    =================================
    0x349: v349(0x0) = CONST 
    0x34c: REVERT v349(0x0), v349(0x0)

    Begin block 0x34d
    prev=[0x342], succ=[0x7055]
    =================================
    0x34e: v34e(0x7055) = CONST 
    0x351: v351(0x538) = CONST 
    0x354: v354_0, v354_1 = CALLPRIVATE v351(0x538), v34e(0x7055)

    Begin block 0x7055
    prev=[0x34d], succ=[0x22b0x342]
    =================================
    0x7056: v7056(0x40) = CONST 
    0x7058: v7058 = MLOAD v7056(0x40)
    0x7059: v7059(0x20) = CONST 
    0x705d: MSTORE v7058, v7059(0x20)
    0x7061: v7061 = ADD v7058, v7059(0x20)
    0x7065: v7065 = MLOAD v354_0
    0x7067: MSTORE v7061, v7065
    0x7068: v7068(0x20) = CONST 
    0x706a: v706a = ADD v7068(0x20), v7061
    0x706e: v706e = MLOAD v354_0
    0x7070: v7070(0x20) = CONST 
    0x7072: v7072 = ADD v7070(0x20), v354_0
    0x7077: v7077(0x0) = CONST 
    0x7c0e: v7c0e(0x22b) = CONST 
    0x7c2e: JUMP v7c0e(0x22b)

    Begin block 0x22b0x342
    prev=[0x7055, 0x2340x342], succ=[0x2430x342, 0x2340x342]
    =================================
    0x22b0x342_0x0: v22b342_0 = PHI v7077(0x0), v34223e
    0x22e0x342: v34222e = LT v22b342_0, v706e
    0x22f0x342: v34222f = ISZERO v34222e
    0x2300x342: v342230(0x243) = CONST 
    0x2330x342: JUMPI v342230(0x243), v34222f

    Begin block 0x2430x342
    prev=[0x22b0x342], succ=[0x2570x342, 0x2700x342]
    =================================
    0x24c0x342: v34224c = ADD v706e, v706a
    0x24e0x342: v34224e(0x1f) = CONST 
    0x2500x342: v342250 = AND v34224e(0x1f), v706e
    0x2520x342: v342252 = ISZERO v342250
    0x2530x342: v342253(0x270) = CONST 
    0x2560x342: JUMPI v342253(0x270), v342252

    Begin block 0x2570x342
    prev=[0x2430x342], succ=[0x2700x342]
    =================================
    0x2590x342: v342259 = SUB v34224c, v342250
    0x25b0x342: v34225b = MLOAD v342259
    0x25c0x342: v34225c(0x1) = CONST 
    0x25f0x342: v34225f(0x20) = CONST 
    0x2610x342: v342261 = SUB v34225f(0x20), v342250
    0x2620x342: v342262(0x100) = CONST 
    0x2650x342: v342265 = EXP v342262(0x100), v342261
    0x2660x342: v342266 = SUB v342265, v34225c(0x1)
    0x2670x342: v342267 = NOT v342266
    0x2680x342: v342268 = AND v342267, v34225b
    0x26a0x342: MSTORE v342259, v342268
    0x26b0x342: v34226b(0x20) = CONST 
    0x26d0x342: v34226d = ADD v34226b(0x20), v342259
    0x17c00x342: v34217c0(0x270) = CONST 
    0x17e00x342: JUMP v34217c0(0x270)

    Begin block 0x2700x342
    prev=[0x2430x342, 0x2570x342], succ=[]
    =================================
    0x2700x342_0x1: v270342_1 = PHI v34226d, v34224c
    0x2760x342: v342276(0x40) = CONST 
    0x2780x342: v342278 = MLOAD v342276(0x40)
    0x27b0x342: v34227b = SUB v270342_1, v342278
    0x27d0x342: RETURN v342278, v34227b

    Begin block 0x2340x342
    prev=[0x22b0x342], succ=[0x22b0x342]
    =================================
    0x2340x342_0x0: v234342_0 = PHI v7077(0x0), v34223e
    0x2360x342: v342236 = ADD v7072, v234342_0
    0x2370x342: v342237 = MLOAD v342236
    0x23a0x342: v34223a = ADD v234342_0, v706a
    0x23b0x342: MSTORE v34223a, v342237
    0x23c0x342: v34223c(0x20) = CONST 
    0x23e0x342: v34223e = ADD v34223c(0x20), v234342_0
    0x23f0x342: v34223f(0x22b) = CONST 
    0x2420x342: JUMP v34223f(0x22b)

}

function changeOwner(address)() public {
    Begin block 0x355
    prev=[], succ=[0x35c, 0x360]
    =================================
    0x356: v356 = CALLVALUE 
    0x357: v357 = ISZERO v356
    0x358: v358(0x360) = CONST 
    0x35b: JUMPI v358(0x360), v357

    Begin block 0x35c
    prev=[0x355], succ=[]
    =================================
    0x35c: v35c(0x0) = CONST 
    0x35f: REVERT v35c(0x0), v35c(0x0)

    Begin block 0x360
    prev=[0x355], succ=[0x5a3]
    =================================
    0x361: v361(0x7c4e) = CONST 
    0x364: v364(0x1) = CONST 
    0x366: v366(0xa0) = CONST 
    0x368: v368(0x2) = CONST 
    0x36a: v36a(0x10000000000000000000000000000000000000000) = EXP v368(0x2), v366(0xa0)
    0x36b: v36b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36a(0x10000000000000000000000000000000000000000), v364(0x1)
    0x36c: v36c(0x4) = CONST 
    0x36e: v36e = CALLDATALOAD v36c(0x4)
    0x36f: v36f = AND v36e, v36b(0xffffffffffffffffffffffffffffffffffffffff)
    0x370: v370(0x5a3) = CONST 
    0x373: JUMP v370(0x5a3)

    Begin block 0x5a3
    prev=[0x360], succ=[0x5ba, 0x5be]
    =================================
    0x5a4: v5a4(0x0) = CONST 
    0x5a6: v5a6 = SLOAD v5a4(0x0)
    0x5a7: v5a7 = CALLER 
    0x5a8: v5a8(0x1) = CONST 
    0x5aa: v5aa(0xa0) = CONST 
    0x5ac: v5ac(0x2) = CONST 
    0x5ae: v5ae(0x10000000000000000000000000000000000000000) = EXP v5ac(0x2), v5aa(0xa0)
    0x5af: v5af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ae(0x10000000000000000000000000000000000000000), v5a8(0x1)
    0x5b2: v5b2 = AND v5af(0xffffffffffffffffffffffffffffffffffffffff), v5a7
    0x5b4: v5b4 = AND v5a6, v5af(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b5: v5b5 = EQ v5b4, v5b2
    0x5b6: v5b6(0x5be) = CONST 
    0x5b9: JUMPI v5b6(0x5be), v5b5

    Begin block 0x5ba
    prev=[0x5a3], succ=[]
    =================================
    0x5ba: v5ba(0x0) = CONST 
    0x5bd: REVERT v5ba(0x0), v5ba(0x0)

    Begin block 0x5be
    prev=[0x5a3], succ=[0x7c4e]
    =================================
    0x5bf: v5bf(0x0) = CONST 
    0x5c2: v5c2 = SLOAD v5bf(0x0)
    0x5c3: v5c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d8: v5d8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v5c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d9: v5d9 = AND v5d8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v5c2
    0x5da: v5da(0x1) = CONST 
    0x5dc: v5dc(0xa0) = CONST 
    0x5de: v5de(0x2) = CONST 
    0x5e0: v5e0(0x10000000000000000000000000000000000000000) = EXP v5de(0x2), v5dc(0xa0)
    0x5e1: v5e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e0(0x10000000000000000000000000000000000000000), v5da(0x1)
    0x5e5: v5e5 = AND v5e1(0xffffffffffffffffffffffffffffffffffffffff), v36f
    0x5e9: v5e9 = OR v5e5, v5d9
    0x5eb: SSTORE v5bf(0x0), v5e9
    0x5ec: JUMP v361(0x7c4e)

    Begin block 0x7c4e
    prev=[0x5be], succ=[]
    =================================
    0x7c4f: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x374
    prev=[], succ=[0x37b, 0x37f]
    =================================
    0x375: v375 = CALLVALUE 
    0x376: v376 = ISZERO v375
    0x377: v377(0x37f) = CONST 
    0x37a: JUMPI v377(0x37f), v376

    Begin block 0x37b
    prev=[0x374], succ=[]
    =================================
    0x37b: v37b(0x0) = CONST 
    0x37e: REVERT v37b(0x0), v37b(0x0)

    Begin block 0x37f
    prev=[0x374], succ=[0x5ed]
    =================================
    0x380: v380(0x7c6f) = CONST 
    0x383: v383(0x1) = CONST 
    0x385: v385(0xa0) = CONST 
    0x387: v387(0x2) = CONST 
    0x389: v389(0x10000000000000000000000000000000000000000) = EXP v387(0x2), v385(0xa0)
    0x38a: v38a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v389(0x10000000000000000000000000000000000000000), v383(0x1)
    0x38b: v38b(0x4) = CONST 
    0x38d: v38d = CALLDATALOAD v38b(0x4)
    0x38e: v38e = AND v38d, v38a(0xffffffffffffffffffffffffffffffffffffffff)
    0x38f: v38f(0x24) = CONST 
    0x391: v391 = CALLDATALOAD v38f(0x24)
    0x392: v392(0x5ed) = CONST 
    0x395: JUMP v392(0x5ed)

    Begin block 0x5ed
    prev=[0x37f], succ=[0x60f, 0x613]
    =================================
    0x5ee: v5ee(0x1) = CONST 
    0x5f0: v5f0(0xa0) = CONST 
    0x5f2: v5f2(0x2) = CONST 
    0x5f4: v5f4(0x10000000000000000000000000000000000000000) = EXP v5f2(0x2), v5f0(0xa0)
    0x5f5: v5f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f4(0x10000000000000000000000000000000000000000), v5ee(0x1)
    0x5f6: v5f6 = CALLER 
    0x5f7: v5f7 = AND v5f6, v5f5(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f8: v5f8(0x0) = CONST 
    0x5fc: MSTORE v5f8(0x0), v5f7
    0x5fd: v5fd(0x2) = CONST 
    0x5ff: v5ff(0x20) = CONST 
    0x601: MSTORE v5ff(0x20), v5fd(0x2)
    0x602: v602(0x40) = CONST 
    0x605: v605 = SHA3 v5f8(0x0), v602(0x40)
    0x606: v606 = SLOAD v605
    0x609: v609 = LT v606, v391
    0x60a: v60a = ISZERO v609
    0x60b: v60b(0x613) = CONST 
    0x60e: JUMPI v60b(0x613), v60a

    Begin block 0x60f
    prev=[0x5ed], succ=[]
    =================================
    0x60f: v60f(0x0) = CONST 
    0x612: REVERT v60f(0x0), v60f(0x0)

    Begin block 0x613
    prev=[0x5ed], succ=[0x7c6f]
    =================================
    0x614: v614(0x1) = CONST 
    0x616: v616(0xa0) = CONST 
    0x618: v618(0x2) = CONST 
    0x61a: v61a(0x10000000000000000000000000000000000000000) = EXP v618(0x2), v616(0xa0)
    0x61b: v61b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61a(0x10000000000000000000000000000000000000000), v614(0x1)
    0x61c: v61c = CALLER 
    0x61e: v61e = AND v61b(0xffffffffffffffffffffffffffffffffffffffff), v61c
    0x61f: v61f(0x0) = CONST 
    0x623: MSTORE v61f(0x0), v61e
    0x624: v624(0x2) = CONST 
    0x626: v626(0x20) = CONST 
    0x628: MSTORE v626(0x20), v624(0x2)
    0x629: v629(0x40) = CONST 
    0x62d: v62d = SHA3 v61f(0x0), v629(0x40)
    0x62f: v62f = SLOAD v62d
    0x632: v632 = SUB v62f, v391
    0x634: SSTORE v62d, v632
    0x637: v637 = AND v38e, v61b(0xffffffffffffffffffffffffffffffffffffffff)
    0x63a: MSTORE v61f(0x0), v637
    0x63e: v63e = SHA3 v61f(0x0), v629(0x40)
    0x640: v640 = SLOAD v63e
    0x642: v642 = ADD v391, v640
    0x644: SSTORE v63e, v642
    0x646: v646(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x66a: v66a = MLOAD v629(0x40)
    0x66d: MSTORE v66a, v391
    0x66e: v66e(0x20) = CONST 
    0x670: v670 = ADD v66e(0x20), v66a
    0x671: v671(0x40) = CONST 
    0x673: v673 = MLOAD v671(0x40)
    0x676: v676 = SUB v670, v673
    0x678: LOG3 v673, v676, v646(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v61e, v637
    0x67b: JUMP v380(0x7c6f)

    Begin block 0x7c6f
    prev=[0x613], succ=[]
    =================================
    0x7c70: STOP 

}

function killMe()() public {
    Begin block 0x396
    prev=[], succ=[0x39d, 0x3a1]
    =================================
    0x397: v397 = CALLVALUE 
    0x398: v398 = ISZERO v397
    0x399: v399(0x3a1) = CONST 
    0x39c: JUMPI v399(0x3a1), v398

    Begin block 0x39d
    prev=[0x396], succ=[]
    =================================
    0x39d: v39d(0x0) = CONST 
    0x3a0: REVERT v39d(0x0), v39d(0x0)

    Begin block 0x3a1
    prev=[0x396], succ=[0x67c]
    =================================
    0x3a2: v3a2(0x7c90) = CONST 
    0x3a5: v3a5(0x67c) = CONST 
    0x3a8: JUMP v3a5(0x67c)

    Begin block 0x67c
    prev=[0x3a1], succ=[0x693, 0x697]
    =================================
    0x67d: v67d(0x0) = CONST 
    0x67f: v67f = SLOAD v67d(0x0)
    0x680: v680 = CALLER 
    0x681: v681(0x1) = CONST 
    0x683: v683(0xa0) = CONST 
    0x685: v685(0x2) = CONST 
    0x687: v687(0x10000000000000000000000000000000000000000) = EXP v685(0x2), v683(0xa0)
    0x688: v688(0xffffffffffffffffffffffffffffffffffffffff) = SUB v687(0x10000000000000000000000000000000000000000), v681(0x1)
    0x68b: v68b = AND v688(0xffffffffffffffffffffffffffffffffffffffff), v680
    0x68d: v68d = AND v67f, v688(0xffffffffffffffffffffffffffffffffffffffff)
    0x68e: v68e = EQ v68d, v68b
    0x68f: v68f(0x697) = CONST 
    0x692: JUMPI v68f(0x697), v68e

    Begin block 0x693
    prev=[0x67c], succ=[]
    =================================
    0x693: v693(0x0) = CONST 
    0x696: REVERT v693(0x0), v693(0x0)

    Begin block 0x697
    prev=[0x67c], succ=[]
    =================================
    0x698: v698(0x0) = CONST 
    0x69a: v69a = SLOAD v698(0x0)
    0x69b: v69b(0x1) = CONST 
    0x69d: v69d(0xa0) = CONST 
    0x69f: v69f(0x2) = CONST 
    0x6a1: v6a1(0x10000000000000000000000000000000000000000) = EXP v69f(0x2), v69d(0xa0)
    0x6a2: v6a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a1(0x10000000000000000000000000000000000000000), v69b(0x1)
    0x6a3: v6a3 = AND v6a2(0xffffffffffffffffffffffffffffffffffffffff), v69a
    0x6a4: SELFDESTRUCT v6a3

}

function 0x3a9(v3a9arg0) private {
    Begin block 0x3a9
    prev=[], succ=[0x3f9, 0x7cb1]
    =================================
    0x3aa: v3aa(0x3) = CONST 
    0x3ad: v3ad = SLOAD v3aa(0x3)
    0x3ae: v3ae(0x1) = CONST 
    0x3b1: v3b1(0x1) = CONST 
    0x3b3: v3b3 = AND v3b1(0x1), v3ad
    0x3b4: v3b4 = ISZERO v3b3
    0x3b5: v3b5(0x100) = CONST 
    0x3b8: v3b8 = MUL v3b5(0x100), v3b4
    0x3b9: v3b9 = SUB v3b8, v3ae(0x1)
    0x3ba: v3ba = AND v3b9, v3ad
    0x3bb: v3bb(0x2) = CONST 
    0x3be: v3be = DIV v3ba, v3bb(0x2)
    0x3c0: v3c0(0x1f) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x1f), v3be
    0x3c3: v3c3(0x20) = CONST 
    0x3c7: v3c7 = DIV v3c2, v3c3(0x20)
    0x3c8: v3c8 = MUL v3c7, v3c3(0x20)
    0x3c9: v3c9(0x20) = CONST 
    0x3cb: v3cb = ADD v3c9(0x20), v3c8
    0x3cc: v3cc(0x40) = CONST 
    0x3ce: v3ce = MLOAD v3cc(0x40)
    0x3d1: v3d1 = ADD v3ce, v3cb
    0x3d2: v3d2(0x40) = CONST 
    0x3d4: MSTORE v3d2(0x40), v3d1
    0x3db: MSTORE v3ce, v3be
    0x3dc: v3dc(0x20) = CONST 
    0x3de: v3de = ADD v3dc(0x20), v3ce
    0x3e1: v3e1 = SLOAD v3aa(0x3)
    0x3e2: v3e2(0x1) = CONST 
    0x3e5: v3e5(0x1) = CONST 
    0x3e7: v3e7 = AND v3e5(0x1), v3e1
    0x3e8: v3e8 = ISZERO v3e7
    0x3e9: v3e9(0x100) = CONST 
    0x3ec: v3ec = MUL v3e9(0x100), v3e8
    0x3ed: v3ed = SUB v3ec, v3e2(0x1)
    0x3ee: v3ee = AND v3ed, v3e1
    0x3ef: v3ef(0x2) = CONST 
    0x3f2: v3f2 = DIV v3ee, v3ef(0x2)
    0x3f4: v3f4 = ISZERO v3f2
    0x3f5: v3f5(0x7cb1) = CONST 
    0x3f8: JUMPI v3f5(0x7cb1), v3f4

    Begin block 0x3f9
    prev=[0x3a9], succ=[0x401, 0x4140x3a9]
    =================================
    0x3fa: v3fa(0x1f) = CONST 
    0x3fc: v3fc = LT v3fa(0x1f), v3f2
    0x3fd: v3fd(0x414) = CONST 
    0x400: JUMPI v3fd(0x414), v3fc

    Begin block 0x401
    prev=[0x3f9], succ=[0x7cd8]
    =================================
    0x401: v401(0x100) = CONST 
    0x406: v406 = SLOAD v3aa(0x3)
    0x407: v407 = DIV v406, v401(0x100)
    0x408: v408 = MUL v407, v401(0x100)
    0x40a: MSTORE v3de, v408
    0x40c: v40c(0x20) = CONST 
    0x40e: v40e = ADD v40c(0x20), v3de
    0x410: v410(0x7cd8) = CONST 
    0x413: JUMP v410(0x7cd8)

    Begin block 0x7cd8
    prev=[0x401], succ=[]
    =================================
    0x7cdf: RETURNPRIVATE v3a9arg0, v3ce, v3a9arg0

    Begin block 0x4140x3a9
    prev=[0x3f9], succ=[0x4220x3a9]
    =================================
    0x4160x3a9: v3a9416 = ADD v3de, v3f2
    0x4190x3a9: v3a9419(0x0) = CONST 
    0x41b0x3a9: MSTORE v3a9419(0x0), v3aa(0x3)
    0x41c0x3a9: v3a941c(0x20) = CONST 
    0x41e0x3a9: v3a941e(0x0) = CONST 
    0x4200x3a9: v3a9420 = SHA3 v3a941e(0x0), v3a941c(0x20)
    0x21c00x3a9: v3a921c0(0x422) = CONST 
    0x21e00x3a9: JUMP v3a921c0(0x422)

    Begin block 0x4220x3a9
    prev=[0x4220x3a9, 0x4140x3a9], succ=[0x4360x3a9, 0x4220x3a9]
    =================================
    0x4220x3a9_0x0: v4223a9_0 = PHI v3de, v3a942e
    0x4220x3a9_0x1: v4223a9_1 = PHI v3a942a, v3a9420
    0x4240x3a9: v3a9424 = SLOAD v4223a9_1
    0x4260x3a9: MSTORE v4223a9_0, v3a9424
    0x4280x3a9: v3a9428(0x1) = CONST 
    0x42a0x3a9: v3a942a = ADD v3a9428(0x1), v4223a9_1
    0x42c0x3a9: v3a942c(0x20) = CONST 
    0x42e0x3a9: v3a942e = ADD v3a942c(0x20), v4223a9_0
    0x4310x3a9: v3a9431 = GT v3a9416, v3a942e
    0x4320x3a9: v3a9432(0x422) = CONST 
    0x4350x3a9: JUMPI v3a9432(0x422), v3a9431

    Begin block 0x4360x3a9
    prev=[0x4220x3a9], succ=[0x7d9b0x3a9]
    =================================
    0x4380x3a9: v3a9438 = SUB v3a942e, v3a9416
    0x4390x3a9: v3a9439(0x1f) = CONST 
    0x43b0x3a9: v3a943b = AND v3a9439(0x1f), v3a9438
    0x43d0x3a9: v3a943d = ADD v3a9416, v3a943b
    0x2bc00x3a9: v3a92bc0(0x7d9b) = CONST 
    0x2be00x3a9: JUMP v3a92bc0(0x7d9b)

    Begin block 0x7d9b0x3a9
    prev=[0x4360x3a9], succ=[]
    =================================
    0x7da20x3a9: RETURNPRIVATE v3a9arg0, v3ce, v3a9arg0

    Begin block 0x7cb1
    prev=[0x3a9], succ=[]
    =================================
    0x7cb8: RETURNPRIVATE v3a9arg0, v3ce, v3a9arg0

}

function 0x456(v456arg0) private {
    Begin block 0x456
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x457: v457(0x0) = CONST 
    0x459: v459 = SLOAD v457(0x0)
    0x45a: v45a = CALLER 
    0x45b: v45b(0x1) = CONST 
    0x45d: v45d(0xa0) = CONST 
    0x45f: v45f(0x2) = CONST 
    0x461: v461(0x10000000000000000000000000000000000000000) = EXP v45f(0x2), v45d(0xa0)
    0x462: v462(0xffffffffffffffffffffffffffffffffffffffff) = SUB v461(0x10000000000000000000000000000000000000000), v45b(0x1)
    0x465: v465 = AND v462(0xffffffffffffffffffffffffffffffffffffffff), v45a
    0x467: v467 = AND v459, v462(0xffffffffffffffffffffffffffffffffffffffff)
    0x468: v468 = EQ v467, v465
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x456], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x456], succ=[0x4a6, 0x4aa]
    =================================
    0x472: v472(0x0) = CONST 
    0x474: v474 = SLOAD v472(0x0)
    0x475: v475(0x1) = CONST 
    0x477: v477(0xa0) = CONST 
    0x479: v479(0x2) = CONST 
    0x47b: v47b(0x10000000000000000000000000000000000000000) = EXP v479(0x2), v477(0xa0)
    0x47c: v47c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v47b(0x10000000000000000000000000000000000000000), v475(0x1)
    0x47f: v47f = AND v47c(0xffffffffffffffffffffffffffffffffffffffff), v474
    0x481: v481 = ADDRESS 
    0x482: v482 = AND v481, v47c(0xffffffffffffffffffffffffffffffffffffffff)
    0x483: v483 = BALANCE v482
    0x485: v485 = ISZERO v483
    0x486: v486(0x8fc) = CONST 
    0x489: v489 = MUL v486(0x8fc), v485
    0x48b: v48b(0x40) = CONST 
    0x48d: v48d = MLOAD v48b(0x40)
    0x48e: v48e(0x0) = CONST 
    0x490: v490(0x40) = CONST 
    0x492: v492 = MLOAD v490(0x40)
    0x495: v495 = SUB v48d, v492
    0x49a: v49a = CALL v489, v47f, v483, v492, v495, v492, v48e(0x0)
    0x4a0: v4a0 = ISZERO v49a
    0x4a1: v4a1 = ISZERO v4a0
    0x4a2: v4a2(0x4aa) = CONST 
    0x4a5: JUMPI v4a2(0x4aa), v4a1

    Begin block 0x4a6
    prev=[0x471], succ=[]
    =================================
    0x4a6: v4a6(0x0) = CONST 
    0x4a9: REVERT v4a6(0x0), v4a6(0x0)

    Begin block 0x4aa
    prev=[0x471], succ=[]
    =================================
    0x4ab: RETURNPRIVATE v456arg0

}

function 0x4ac(v4acarg0) private {
    Begin block 0x4ac
    prev=[], succ=[0x4fc, 0x7cff]
    =================================
    0x4ad: v4ad(0x5) = CONST 
    0x4b0: v4b0 = SLOAD v4ad(0x5)
    0x4b1: v4b1(0x1) = CONST 
    0x4b4: v4b4(0x1) = CONST 
    0x4b6: v4b6 = AND v4b4(0x1), v4b0
    0x4b7: v4b7 = ISZERO v4b6
    0x4b8: v4b8(0x100) = CONST 
    0x4bb: v4bb = MUL v4b8(0x100), v4b7
    0x4bc: v4bc = SUB v4bb, v4b1(0x1)
    0x4bd: v4bd = AND v4bc, v4b0
    0x4be: v4be(0x2) = CONST 
    0x4c1: v4c1 = DIV v4bd, v4be(0x2)
    0x4c3: v4c3(0x1f) = CONST 
    0x4c5: v4c5 = ADD v4c3(0x1f), v4c1
    0x4c6: v4c6(0x20) = CONST 
    0x4ca: v4ca = DIV v4c5, v4c6(0x20)
    0x4cb: v4cb = MUL v4ca, v4c6(0x20)
    0x4cc: v4cc(0x20) = CONST 
    0x4ce: v4ce = ADD v4cc(0x20), v4cb
    0x4cf: v4cf(0x40) = CONST 
    0x4d1: v4d1 = MLOAD v4cf(0x40)
    0x4d4: v4d4 = ADD v4d1, v4ce
    0x4d5: v4d5(0x40) = CONST 
    0x4d7: MSTORE v4d5(0x40), v4d4
    0x4de: MSTORE v4d1, v4c1
    0x4df: v4df(0x20) = CONST 
    0x4e1: v4e1 = ADD v4df(0x20), v4d1
    0x4e4: v4e4 = SLOAD v4ad(0x5)
    0x4e5: v4e5(0x1) = CONST 
    0x4e8: v4e8(0x1) = CONST 
    0x4ea: v4ea = AND v4e8(0x1), v4e4
    0x4eb: v4eb = ISZERO v4ea
    0x4ec: v4ec(0x100) = CONST 
    0x4ef: v4ef = MUL v4ec(0x100), v4eb
    0x4f0: v4f0 = SUB v4ef, v4e5(0x1)
    0x4f1: v4f1 = AND v4f0, v4e4
    0x4f2: v4f2(0x2) = CONST 
    0x4f5: v4f5 = DIV v4f1, v4f2(0x2)
    0x4f7: v4f7 = ISZERO v4f5
    0x4f8: v4f8(0x7cff) = CONST 
    0x4fb: JUMPI v4f8(0x7cff), v4f7

    Begin block 0x4fc
    prev=[0x4ac], succ=[0x504, 0x4140x4ac]
    =================================
    0x4fd: v4fd(0x1f) = CONST 
    0x4ff: v4ff = LT v4fd(0x1f), v4f5
    0x500: v500(0x414) = CONST 
    0x503: JUMPI v500(0x414), v4ff

    Begin block 0x504
    prev=[0x4fc], succ=[0x7d26]
    =================================
    0x504: v504(0x100) = CONST 
    0x509: v509 = SLOAD v4ad(0x5)
    0x50a: v50a = DIV v509, v504(0x100)
    0x50b: v50b = MUL v50a, v504(0x100)
    0x50d: MSTORE v4e1, v50b
    0x50f: v50f(0x20) = CONST 
    0x511: v511 = ADD v50f(0x20), v4e1
    0x513: v513(0x7d26) = CONST 
    0x516: JUMP v513(0x7d26)

    Begin block 0x7d26
    prev=[0x504], succ=[]
    =================================
    0x7d2d: RETURNPRIVATE v4acarg0, v4d1, v4acarg0

    Begin block 0x4140x4ac
    prev=[0x4fc], succ=[0x4220x4ac]
    =================================
    0x4160x4ac: v4ac416 = ADD v4e1, v4f5
    0x4190x4ac: v4ac419(0x0) = CONST 
    0x41b0x4ac: MSTORE v4ac419(0x0), v4ad(0x5)
    0x41c0x4ac: v4ac41c(0x20) = CONST 
    0x41e0x4ac: v4ac41e(0x0) = CONST 
    0x4200x4ac: v4ac420 = SHA3 v4ac41e(0x0), v4ac41c(0x20)
    0x21c00x4ac: v4ac21c0(0x422) = CONST 
    0x21e00x4ac: JUMP v4ac21c0(0x422)

    Begin block 0x4220x4ac
    prev=[0x4140x4ac, 0x4220x4ac], succ=[0x4220x4ac, 0x4360x4ac]
    =================================
    0x4220x4ac_0x0: v4224ac_0 = PHI v4e1, v4ac42e
    0x4220x4ac_0x1: v4224ac_1 = PHI v4ac42a, v4ac420
    0x4240x4ac: v4ac424 = SLOAD v4224ac_1
    0x4260x4ac: MSTORE v4224ac_0, v4ac424
    0x4280x4ac: v4ac428(0x1) = CONST 
    0x42a0x4ac: v4ac42a = ADD v4ac428(0x1), v4224ac_1
    0x42c0x4ac: v4ac42c(0x20) = CONST 
    0x42e0x4ac: v4ac42e = ADD v4ac42c(0x20), v4224ac_0
    0x4310x4ac: v4ac431 = GT v4ac416, v4ac42e
    0x4320x4ac: v4ac432(0x422) = CONST 
    0x4350x4ac: JUMPI v4ac432(0x422), v4ac431

    Begin block 0x4360x4ac
    prev=[0x4220x4ac], succ=[0x7d9b0x4ac]
    =================================
    0x4380x4ac: v4ac438 = SUB v4ac42e, v4ac416
    0x4390x4ac: v4ac439(0x1f) = CONST 
    0x43b0x4ac: v4ac43b = AND v4ac439(0x1f), v4ac438
    0x43d0x4ac: v4ac43d = ADD v4ac416, v4ac43b
    0x2bc00x4ac: v4ac2bc0(0x7d9b) = CONST 
    0x2be00x4ac: JUMP v4ac2bc0(0x7d9b)

    Begin block 0x7d9b0x4ac
    prev=[0x4360x4ac], succ=[]
    =================================
    0x7da20x4ac: RETURNPRIVATE v4acarg0, v4d1, v4acarg0

    Begin block 0x7cff
    prev=[0x4ac], succ=[]
    =================================
    0x7d06: RETURNPRIVATE v4acarg0, v4d1, v4acarg0

}

function 0x538(v538arg0) private {
    Begin block 0x538
    prev=[], succ=[0x588, 0x7d4d]
    =================================
    0x539: v539(0x4) = CONST 
    0x53c: v53c = SLOAD v539(0x4)
    0x53d: v53d(0x1) = CONST 
    0x540: v540(0x1) = CONST 
    0x542: v542 = AND v540(0x1), v53c
    0x543: v543 = ISZERO v542
    0x544: v544(0x100) = CONST 
    0x547: v547 = MUL v544(0x100), v543
    0x548: v548 = SUB v547, v53d(0x1)
    0x549: v549 = AND v548, v53c
    0x54a: v54a(0x2) = CONST 
    0x54d: v54d = DIV v549, v54a(0x2)
    0x54f: v54f(0x1f) = CONST 
    0x551: v551 = ADD v54f(0x1f), v54d
    0x552: v552(0x20) = CONST 
    0x556: v556 = DIV v551, v552(0x20)
    0x557: v557 = MUL v556, v552(0x20)
    0x558: v558(0x20) = CONST 
    0x55a: v55a = ADD v558(0x20), v557
    0x55b: v55b(0x40) = CONST 
    0x55d: v55d = MLOAD v55b(0x40)
    0x560: v560 = ADD v55d, v55a
    0x561: v561(0x40) = CONST 
    0x563: MSTORE v561(0x40), v560
    0x56a: MSTORE v55d, v54d
    0x56b: v56b(0x20) = CONST 
    0x56d: v56d = ADD v56b(0x20), v55d
    0x570: v570 = SLOAD v539(0x4)
    0x571: v571(0x1) = CONST 
    0x574: v574(0x1) = CONST 
    0x576: v576 = AND v574(0x1), v570
    0x577: v577 = ISZERO v576
    0x578: v578(0x100) = CONST 
    0x57b: v57b = MUL v578(0x100), v577
    0x57c: v57c = SUB v57b, v571(0x1)
    0x57d: v57d = AND v57c, v570
    0x57e: v57e(0x2) = CONST 
    0x581: v581 = DIV v57d, v57e(0x2)
    0x583: v583 = ISZERO v581
    0x584: v584(0x7d4d) = CONST 
    0x587: JUMPI v584(0x7d4d), v583

    Begin block 0x588
    prev=[0x538], succ=[0x590, 0x4140x538]
    =================================
    0x589: v589(0x1f) = CONST 
    0x58b: v58b = LT v589(0x1f), v581
    0x58c: v58c(0x414) = CONST 
    0x58f: JUMPI v58c(0x414), v58b

    Begin block 0x590
    prev=[0x588], succ=[0x7d74]
    =================================
    0x590: v590(0x100) = CONST 
    0x595: v595 = SLOAD v539(0x4)
    0x596: v596 = DIV v595, v590(0x100)
    0x597: v597 = MUL v596, v590(0x100)
    0x599: MSTORE v56d, v597
    0x59b: v59b(0x20) = CONST 
    0x59d: v59d = ADD v59b(0x20), v56d
    0x59f: v59f(0x7d74) = CONST 
    0x5a2: JUMP v59f(0x7d74)

    Begin block 0x7d74
    prev=[0x590], succ=[]
    =================================
    0x7d7b: RETURNPRIVATE v538arg0, v55d, v538arg0

    Begin block 0x4140x538
    prev=[0x588], succ=[0x4220x538]
    =================================
    0x4160x538: v538416 = ADD v56d, v581
    0x4190x538: v538419(0x0) = CONST 
    0x41b0x538: MSTORE v538419(0x0), v539(0x4)
    0x41c0x538: v53841c(0x20) = CONST 
    0x41e0x538: v53841e(0x0) = CONST 
    0x4200x538: v538420 = SHA3 v53841e(0x0), v53841c(0x20)
    0x21c00x538: v53821c0(0x422) = CONST 
    0x21e00x538: JUMP v53821c0(0x422)

    Begin block 0x4220x538
    prev=[0x4220x538, 0x4140x538], succ=[0x4220x538, 0x4360x538]
    =================================
    0x4220x538_0x0: v422538_0 = PHI v56d, v53842e
    0x4220x538_0x1: v422538_1 = PHI v53842a, v538420
    0x4240x538: v538424 = SLOAD v422538_1
    0x4260x538: MSTORE v422538_0, v538424
    0x4280x538: v538428(0x1) = CONST 
    0x42a0x538: v53842a = ADD v538428(0x1), v422538_1
    0x42c0x538: v53842c(0x20) = CONST 
    0x42e0x538: v53842e = ADD v53842c(0x20), v422538_0
    0x4310x538: v538431 = GT v538416, v53842e
    0x4320x538: v538432(0x422) = CONST 
    0x4350x538: JUMPI v538432(0x422), v538431

    Begin block 0x4360x538
    prev=[0x4220x538], succ=[0x7d9b0x538]
    =================================
    0x4380x538: v538438 = SUB v53842e, v538416
    0x4390x538: v538439(0x1f) = CONST 
    0x43b0x538: v53843b = AND v538439(0x1f), v538438
    0x43d0x538: v53843d = ADD v538416, v53843b
    0x2bc00x538: v5382bc0(0x7d9b) = CONST 
    0x2be00x538: JUMP v5382bc0(0x7d9b)

    Begin block 0x7d9b0x538
    prev=[0x4360x538], succ=[]
    =================================
    0x7da20x538: RETURNPRIVATE v538arg0, v55d, v538arg0

    Begin block 0x7d4d
    prev=[0x538], succ=[]
    =================================
    0x7d54: RETURNPRIVATE v538arg0, v55d, v538arg0

}

function fallback()() public {
    Begin block 0xae
    prev=[], succ=[0xd3, 0xd7]
    =================================
    0xaf: vaf(0x1) = CONST 
    0xb1: vb1(0xa0) = CONST 
    0xb3: vb3(0x2) = CONST 
    0xb5: vb5(0x10000000000000000000000000000000000000000) = EXP vb3(0x2), vb1(0xa0)
    0xb6: vb6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5(0x10000000000000000000000000000000000000000), vaf(0x1)
    0xb7: vb7 = ADDRESS 
    0xb8: vb8 = AND vb7, vb6(0xffffffffffffffffffffffffffffffffffffffff)
    0xb9: vb9(0x0) = CONST 
    0xbd: MSTORE vb9(0x0), vb8
    0xbe: vbe(0x2) = CONST 
    0xc0: vc0(0x20) = CONST 
    0xc2: MSTORE vc0(0x20), vbe(0x2)
    0xc3: vc3(0x40) = CONST 
    0xc6: vc6 = SHA3 vb9(0x0), vc3(0x40)
    0xc7: vc7 = SLOAD vc6
    0xce: vce = GT vc7, vb9(0x0)
    0xcf: vcf(0xd7) = CONST 
    0xd2: JUMPI vcf(0xd7), vce

    Begin block 0xd3
    prev=[0xae], succ=[]
    =================================
    0xd3: vd3(0x0) = CONST 
    0xd6: REVERT vd3(0x0), vd3(0x0)

    Begin block 0xd7
    prev=[0xae], succ=[0x114, 0x17b]
    =================================
    0xd8: vd8 = ADDRESS 
    0xd9: vd9(0x1) = CONST 
    0xdb: vdb(0xa0) = CONST 
    0xdd: vdd(0x2) = CONST 
    0xdf: vdf(0x10000000000000000000000000000000000000000) = EXP vdd(0x2), vdb(0xa0)
    0xe0: ve0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdf(0x10000000000000000000000000000000000000000), vd9(0x1)
    0xe1: ve1 = AND ve0(0xffffffffffffffffffffffffffffffffffffffff), vd8
    0xe2: ve2(0x0) = CONST 
    0xe6: MSTORE ve2(0x0), ve1
    0xe7: ve7(0x2) = CONST 
    0xe9: ve9(0x20) = CONST 
    0xeb: MSTORE ve9(0x20), ve7(0x2)
    0xec: vec(0x40) = CONST 
    0xef: vef = SHA3 ve2(0x0), vec(0x40)
    0xf0: vf0 = SLOAD vef
    0xf1: vf1(0x152d02c7e14af6800000) = CONST 
    0xfe: vfe(0xde0b6b3a7640000) = CONST 
    0x107: v107 = CALLVALUE 
    0x109: v109 = MUL vf1(0x152d02c7e14af6800000), v107
    0x10a: v10a = DIV v109, vfe(0xde0b6b3a7640000)
    0x10e: v10e = GT v10a, vf0
    0x10f: v10f = ISZERO v10e
    0x110: v110(0x17b) = CONST 
    0x113: JUMPI v110(0x17b), v10f

    Begin block 0x114
    prev=[0xd7], succ=[0x142, 0x143]
    =================================
    0x114: v114(0x1) = CONST 
    0x116: v116(0xa0) = CONST 
    0x118: v118(0x2) = CONST 
    0x11a: v11a(0x10000000000000000000000000000000000000000) = EXP v118(0x2), v116(0xa0)
    0x11b: v11b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11a(0x10000000000000000000000000000000000000000), v114(0x1)
    0x11c: v11c = ADDRESS 
    0x11d: v11d = AND v11c, v11b(0xffffffffffffffffffffffffffffffffffffffff)
    0x11e: v11e(0x0) = CONST 
    0x122: MSTORE v11e(0x0), v11d
    0x123: v123(0x2) = CONST 
    0x125: v125(0x20) = CONST 
    0x127: MSTORE v125(0x20), v123(0x2)
    0x128: v128(0x40) = CONST 
    0x12b: v12b = SHA3 v11e(0x0), v128(0x40)
    0x12c: v12c = SLOAD v12b
    0x130: v130(0xde0b6b3a7640000) = CONST 
    0x13a: v13a = MUL v12c, v130(0xde0b6b3a7640000)
    0x13c: v13c = ISZERO vf1(0x152d02c7e14af6800000)
    0x13d: v13d = ISZERO v13c
    0x13e: v13e(0x143) = CONST 
    0x141: JUMPI v13e(0x143), v13d

    Begin block 0x142
    prev=[0x114], succ=[]
    =================================
    0x142: THROW 

    Begin block 0x143
    prev=[0x114], succ=[0x177, 0x17b]
    =================================
    0x144: v144 = DIV v13a, vf1(0x152d02c7e14af6800000)
    0x147: v147 = CALLER 
    0x148: v148(0x1) = CONST 
    0x14a: v14a(0xa0) = CONST 
    0x14c: v14c(0x2) = CONST 
    0x14e: v14e(0x10000000000000000000000000000000000000000) = EXP v14c(0x2), v14a(0xa0)
    0x14f: v14f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14e(0x10000000000000000000000000000000000000000), v148(0x1)
    0x150: v150 = AND v14f(0xffffffffffffffffffffffffffffffffffffffff), v147
    0x151: v151(0x8fc) = CONST 
    0x155: v155 = CALLVALUE 
    0x156: v156 = SUB v155, v144
    0x159: v159 = ISZERO v156
    0x15a: v15a = MUL v159, v151(0x8fc)
    0x15c: v15c(0x40) = CONST 
    0x15e: v15e = MLOAD v15c(0x40)
    0x15f: v15f(0x0) = CONST 
    0x161: v161(0x40) = CONST 
    0x163: v163 = MLOAD v161(0x40)
    0x166: v166 = SUB v15e, v163
    0x16b: v16b = CALL v15a, v150, v156, v163, v166, v163, v15f(0x0)
    0x171: v171 = ISZERO v16b
    0x172: v172 = ISZERO v171
    0x173: v173(0x17b) = CONST 
    0x176: JUMPI v173(0x17b), v172

    Begin block 0x177
    prev=[0x143], succ=[]
    =================================
    0x177: v177(0x0) = CONST 
    0x17a: REVERT v177(0x0), v177(0x0)

    Begin block 0x17b
    prev=[0xd7, 0x143], succ=[0x184, 0x188]
    =================================
    0x17b_0x1: v17b_1 = PHI v10a, v12c
    0x17c: v17c(0x0) = CONST 
    0x17f: v17f = GT v17b_1, v17c(0x0)
    0x180: v180(0x188) = CONST 
    0x183: JUMPI v180(0x188), v17f

    Begin block 0x184
    prev=[0x17b], succ=[]
    =================================
    0x184: v184(0x0) = CONST 
    0x187: REVERT v184(0x0), v184(0x0)

    Begin block 0x188
    prev=[0x17b], succ=[]
    =================================
    0x188_0x1: v188_1 = PHI v10a, v12c
    0x189: v189(0x1) = CONST 
    0x18b: v18b(0xa0) = CONST 
    0x18d: v18d(0x2) = CONST 
    0x18f: v18f(0x10000000000000000000000000000000000000000) = EXP v18d(0x2), v18b(0xa0)
    0x190: v190(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18f(0x10000000000000000000000000000000000000000), v189(0x1)
    0x191: v191 = CALLER 
    0x193: v193 = AND v190(0xffffffffffffffffffffffffffffffffffffffff), v191
    0x194: v194(0x0) = CONST 
    0x198: MSTORE v194(0x0), v193
    0x199: v199(0x2) = CONST 
    0x19b: v19b(0x20) = CONST 
    0x19d: MSTORE v19b(0x20), v199(0x2)
    0x19e: v19e(0x40) = CONST 
    0x1a2: v1a2 = SHA3 v194(0x0), v19e(0x40)
    0x1a4: v1a4 = SLOAD v1a2
    0x1a6: v1a6 = ADD v188_1, v1a4
    0x1a8: SSTORE v1a2, v1a6
    0x1a9: v1a9 = ADDRESS 
    0x1ac: v1ac = AND v190(0xffffffffffffffffffffffffffffffffffffffff), v1a9
    0x1af: MSTORE v194(0x0), v1ac
    0x1b3: v1b3 = SHA3 v194(0x0), v19e(0x40)
    0x1b5: v1b5 = SLOAD v1b3
    0x1b8: v1b8 = SUB v1b5, v188_1
    0x1ba: SSTORE v1b3, v1b8
    0x1bd: v1bd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1e1: v1e1 = MLOAD v19e(0x40)
    0x1e4: MSTORE v1e1, v188_1
    0x1e5: v1e5(0x20) = CONST 
    0x1e7: v1e7 = ADD v1e5(0x20), v1e1
    0x1e8: v1e8(0x40) = CONST 
    0x1ea: v1ea = MLOAD v1e8(0x40)
    0x1ed: v1ed = SUB v1e7, v1ea
    0x1ef: LOG3 v1ea, v1ed, v1bd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1ac, v193
    0x1f3: STOP 

}

