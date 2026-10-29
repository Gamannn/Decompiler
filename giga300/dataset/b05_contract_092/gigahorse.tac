// ---- Gigahorse recovered facts ----
// Contract: b05_contract_092
// Public functions (16):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freeze(uint256)  [0xd7a78db8]
//   freezeOf(address)  [0xcd4217c1]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unfreeze(uint256)  [0x6623fc46]
//   withdrawEther(uint256)  [0x3bed33ce]
// Storage (8 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (5):
//   burn(uint256) guarded by 0x5
//   freeze(uint256) guarded by 0x5
//   transfer(address,uint256) guarded by 0x5
//   transferFrom(address,address,uint256) guarded by 0x7
//   unfreeze(uint256) guarded by 0x6
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x27d9e]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1479e: v1479e(0x27d9e) = CONST 
    0x147be: JUMPI v1479e(0x27d9e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1e79e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x1519e: v1519e(0x1e79e) = CONST 
    0x151be: JUMPI v1519e(0x1e79e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x1f19e]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x15b9e: v15b9e(0x1f19e) = CONST 
    0x15bbe: JUMPI v15b9e(0x1f19e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1fb9e]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1659e: v1659e(0x1fb9e) = CONST 
    0x165be: JUMPI v1659e(0x1fb9e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2059e]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x16f9e: v16f9e(0x2059e) = CONST 
    0x16fbe: JUMPI v16f9e(0x2059e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x20f9e]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x1799e: v1799e(0x20f9e) = CONST 
    0x179be: JUMPI v1799e(0x20f9e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2199e]
    =================================
    0x6d: v6d(0x3bed33ce) = CONST 
    0x72: v72 = EQ v6d(0x3bed33ce), v34
    0x1839e: v1839e(0x2199e) = CONST 
    0x183be: JUMPI v1839e(0x2199e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2239e]
    =================================
    0x78: v78(0x42966c68) = CONST 
    0x7d: v7d = EQ v78(0x42966c68), v34
    0x18d9e: v18d9e(0x2239e) = CONST 
    0x18dbe: JUMPI v18d9e(0x2239e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x22d9e]
    =================================
    0x83: v83(0x6623fc46) = CONST 
    0x88: v88 = EQ v83(0x6623fc46), v34
    0x1979e: v1979e(0x22d9e) = CONST 
    0x197be: JUMPI v1979e(0x22d9e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2379e]
    =================================
    0x8e: v8e(0x70a08231) = CONST 
    0x93: v93 = EQ v8e(0x70a08231), v34
    0x1a19e: v1a19e(0x2379e) = CONST 
    0x1a1be: JUMPI v1a19e(0x2379e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2419e]
    =================================
    0x99: v99(0x8da5cb5b) = CONST 
    0x9e: v9e = EQ v99(0x8da5cb5b), v34
    0x1ab9e: v1ab9e(0x2419e) = CONST 
    0x1abbe: JUMPI v1ab9e(0x2419e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x24b9e]
    =================================
    0xa4: va4(0x95d89b41) = CONST 
    0xa9: va9 = EQ va4(0x95d89b41), v34
    0x1b59e: v1b59e(0x24b9e) = CONST 
    0x1b5be: JUMPI v1b59e(0x24b9e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2559e]
    =================================
    0xaf: vaf(0xa9059cbb) = CONST 
    0xb4: vb4 = EQ vaf(0xa9059cbb), v34
    0x1bf9e: v1bf9e(0x2559e) = CONST 
    0x1bfbe: JUMPI v1bf9e(0x2559e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x25f9e]
    =================================
    0xba: vba(0xcd4217c1) = CONST 
    0xbf: vbf = EQ vba(0xcd4217c1), v34
    0x1c99e: v1c99e(0x25f9e) = CONST 
    0x1c9be: JUMPI v1c99e(0x25f9e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2699e]
    =================================
    0xc5: vc5(0xd7a78db8) = CONST 
    0xca: vca = EQ vc5(0xd7a78db8), v34
    0x1d39e: v1d39e(0x2699e) = CONST 
    0x1d3be: JUMPI v1d39e(0x2699e), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2739e]
    =================================
    0xd0: vd0(0xdd62ed3e) = CONST 
    0xd5: vd5 = EQ vd0(0xdd62ed3e), v34
    0x1dd9e: v1dd9e(0x2739e) = CONST 
    0x1ddbe: JUMPI v1dd9e(0x2739e), vd5

    Begin block 0xda
    prev=[0xcf], succ=[]
    =================================
    0xdb: STOP 

    Begin block 0x2739e
    prev=[0xcf], succ=[]
    =================================
    0x273be: v273be(0x326) = CONST 
    0x273de: CALLPRIVATE v273be(0x326)

    Begin block 0x2699e
    prev=[0xc4], succ=[]
    =================================
    0x269be: v269be(0x30e) = CONST 
    0x269de: CALLPRIVATE v269be(0x30e)

    Begin block 0x25f9e
    prev=[0xb9], succ=[]
    =================================
    0x25fbe: v25fbe(0x2ed) = CONST 
    0x25fde: CALLPRIVATE v25fbe(0x2ed)

    Begin block 0x2559e
    prev=[0xae], succ=[]
    =================================
    0x255be: v255be(0x2c9) = CONST 
    0x255de: CALLPRIVATE v255be(0x2c9)

    Begin block 0x24b9e
    prev=[0xa3], succ=[]
    =================================
    0x24bbe: v24bbe(0x2b4) = CONST 
    0x24bde: CALLPRIVATE v24bbe(0x2b4)

    Begin block 0x2419e
    prev=[0x98], succ=[]
    =================================
    0x241be: v241be(0x283) = CONST 
    0x241de: CALLPRIVATE v241be(0x283)

    Begin block 0x2379e
    prev=[0x8d], succ=[]
    =================================
    0x237be: v237be(0x262) = CONST 
    0x237de: CALLPRIVATE v237be(0x262)

    Begin block 0x22d9e
    prev=[0x82], succ=[]
    =================================
    0x22dbe: v22dbe(0x24a) = CONST 
    0x22dde: CALLPRIVATE v22dbe(0x24a)

    Begin block 0x2239e
    prev=[0x77], succ=[]
    =================================
    0x223be: v223be(0x232) = CONST 
    0x223de: CALLPRIVATE v223be(0x232)

    Begin block 0x2199e
    prev=[0x6c], succ=[]
    =================================
    0x219be: v219be(0x21a) = CONST 
    0x219de: CALLPRIVATE v219be(0x21a)

    Begin block 0x20f9e
    prev=[0x61], succ=[]
    =================================
    0x20fbe: v20fbe(0x1ef) = CONST 
    0x20fde: CALLPRIVATE v20fbe(0x1ef)

    Begin block 0x2059e
    prev=[0x56], succ=[]
    =================================
    0x205be: v205be(0x1c5) = CONST 
    0x205de: CALLPRIVATE v205be(0x1c5)

    Begin block 0x1fb9e
    prev=[0x4b], succ=[]
    =================================
    0x1fbbe: v1fbbe(0x19e) = CONST 
    0x1fbde: CALLPRIVATE v1fbbe(0x19e)

    Begin block 0x1f19e
    prev=[0x40], succ=[]
    =================================
    0x1f1be: v1f1be(0x166) = CONST 
    0x1f1de: CALLPRIVATE v1f1be(0x166)

    Begin block 0x1e79e
    prev=[0xd], succ=[]
    =================================
    0x1e7be: v1e7be(0xdc) = CONST 
    0x1e7de: CALLPRIVATE v1e7be(0xdc)

    Begin block 0x27d9e
    prev=[0x0], succ=[]
    =================================
    0x27dbe: v27dbe(0x795c) = CONST 
    0x27dde: CALLPRIVATE v27dbe(0x795c)

}

function approve(address,uint256)() public {
    Begin block 0x166
    prev=[], succ=[0x16e, 0x172]
    =================================
    0x167: v167 = CALLVALUE 
    0x169: v169 = ISZERO v167
    0x16a: v16a(0x172) = CONST 
    0x16d: JUMPI v16a(0x172), v169

    Begin block 0x16e
    prev=[0x166], succ=[]
    =================================
    0x16e: v16e(0x0) = CONST 
    0x171: REVERT v16e(0x0), v16e(0x0)

    Begin block 0x172
    prev=[0x166], succ=[0x3db]
    =================================
    0x174: v174(0x8d4a) = CONST 
    0x177: v177(0x1) = CONST 
    0x179: v179(0xa0) = CONST 
    0x17b: v17b(0x2) = CONST 
    0x17d: v17d(0x10000000000000000000000000000000000000000) = EXP v17b(0x2), v179(0xa0)
    0x17e: v17e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17d(0x10000000000000000000000000000000000000000), v177(0x1)
    0x17f: v17f(0x4) = CONST 
    0x181: v181 = CALLDATALOAD v17f(0x4)
    0x182: v182 = AND v181, v17e(0xffffffffffffffffffffffffffffffffffffffff)
    0x183: v183(0x24) = CONST 
    0x185: v185 = CALLDATALOAD v183(0x24)
    0x186: v186(0x3db) = CONST 
    0x189: JUMP v186(0x3db)

    Begin block 0x3db
    prev=[0x172], succ=[0x3e5, 0x3e9]
    =================================
    0x3dc: v3dc(0x0) = CONST 
    0x3e0: v3e0 = GT v185, v3dc(0x0)
    0x3e1: v3e1(0x3e9) = CONST 
    0x3e4: JUMPI v3e1(0x3e9), v3e0

    Begin block 0x3e5
    prev=[0x3db], succ=[]
    =================================
    0x3e5: v3e5(0x0) = CONST 
    0x3e8: REVERT v3e5(0x0), v3e5(0x0)

    Begin block 0x3e9
    prev=[0x3db], succ=[0x8d4a]
    =================================
    0x3eb: v3eb = CALLER 
    0x3ec: v3ec(0x0) = CONST 
    0x3f0: MSTORE v3ec(0x0), v3eb
    0x3f1: v3f1(0x7) = CONST 
    0x3f3: v3f3(0x20) = CONST 
    0x3f7: MSTORE v3f3(0x20), v3f1(0x7)
    0x3f8: v3f8(0x40) = CONST 
    0x3fc: v3fc = SHA3 v3ec(0x0), v3f8(0x40)
    0x3fd: v3fd(0x1) = CONST 
    0x3ff: v3ff(0xa0) = CONST 
    0x401: v401(0x2) = CONST 
    0x403: v403(0x10000000000000000000000000000000000000000) = EXP v401(0x2), v3ff(0xa0)
    0x404: v404(0xffffffffffffffffffffffffffffffffffffffff) = SUB v403(0x10000000000000000000000000000000000000000), v3fd(0x1)
    0x408: v408 = AND v404(0xffffffffffffffffffffffffffffffffffffffff), v182
    0x40a: MSTORE v3ec(0x0), v408
    0x40d: MSTORE v3f3(0x20), v3fc
    0x411: v411 = SHA3 v3ec(0x0), v3f8(0x40)
    0x412: SSTORE v411, v185
    0x413: v413(0x1) = CONST 
    0x416: JUMP v174(0x8d4a)

    Begin block 0x8d4a
    prev=[0x3e9], succ=[]
    =================================
    0x8d4b: v8d4b(0x40) = CONST 
    0x8d4e: v8d4e = MLOAD v8d4b(0x40)
    0x8d50: v8d50 = ISZERO v413(0x1)
    0x8d51: v8d51 = ISZERO v8d50
    0x8d53: MSTORE v8d4e, v8d51
    0x8d54: v8d54 = MLOAD v8d4b(0x40)
    0x8d58: v8d58 = SUB v8d4e, v8d54
    0x8d59: v8d59(0x20) = CONST 
    0x8d5b: v8d5b = ADD v8d59(0x20), v8d58
    0x8d5d: RETURN v8d54, v8d5b

}

function totalSupply()() public {
    Begin block 0x19e
    prev=[], succ=[0x1a6, 0x1aa]
    =================================
    0x19f: v19f = CALLVALUE 
    0x1a1: v1a1 = ISZERO v19f
    0x1a2: v1a2(0x1aa) = CONST 
    0x1a5: JUMPI v1a2(0x1aa), v1a1

    Begin block 0x1a6
    prev=[0x19e], succ=[]
    =================================
    0x1a6: v1a6(0x0) = CONST 
    0x1a9: REVERT v1a6(0x0), v1a6(0x0)

    Begin block 0x1aa
    prev=[0x19e], succ=[0x417]
    =================================
    0x1ac: v1ac(0x8d7d) = CONST 
    0x1af: v1af(0x417) = CONST 
    0x1b2: JUMP v1af(0x417)

    Begin block 0x417
    prev=[0x1aa], succ=[0x8d7d]
    =================================
    0x418: v418(0x3) = CONST 
    0x41a: v41a = SLOAD v418(0x3)
    0x41c: JUMP v1ac(0x8d7d)

    Begin block 0x8d7d
    prev=[0x417], succ=[]
    =================================
    0x8d7e: v8d7e(0x40) = CONST 
    0x8d81: v8d81 = MLOAD v8d7e(0x40)
    0x8d84: MSTORE v8d81, v41a
    0x8d85: v8d85 = MLOAD v8d7e(0x40)
    0x8d89: v8d89 = SUB v8d81, v8d85
    0x8d8a: v8d8a(0x20) = CONST 
    0x8d8c: v8d8c = ADD v8d8a(0x20), v8d89
    0x8d8e: RETURN v8d85, v8d8c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1c5
    prev=[], succ=[0x1cd, 0x1d1]
    =================================
    0x1c6: v1c6 = CALLVALUE 
    0x1c8: v1c8 = ISZERO v1c6
    0x1c9: v1c9(0x1d1) = CONST 
    0x1cc: JUMPI v1c9(0x1d1), v1c8

    Begin block 0x1cd
    prev=[0x1c5], succ=[]
    =================================
    0x1cd: v1cd(0x0) = CONST 
    0x1d0: REVERT v1cd(0x0), v1cd(0x0)

    Begin block 0x1d1
    prev=[0x1c5], succ=[0x41d]
    =================================
    0x1d3: v1d3(0x8dae) = CONST 
    0x1d6: v1d6(0x1) = CONST 
    0x1d8: v1d8(0xa0) = CONST 
    0x1da: v1da(0x2) = CONST 
    0x1dc: v1dc(0x10000000000000000000000000000000000000000) = EXP v1da(0x2), v1d8(0xa0)
    0x1dd: v1dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1dc(0x10000000000000000000000000000000000000000), v1d6(0x1)
    0x1de: v1de(0x4) = CONST 
    0x1e0: v1e0 = CALLDATALOAD v1de(0x4)
    0x1e2: v1e2 = AND v1dd(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x1e4: v1e4(0x24) = CONST 
    0x1e6: v1e6 = CALLDATALOAD v1e4(0x24)
    0x1e7: v1e7 = AND v1e6, v1dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e8: v1e8(0x44) = CONST 
    0x1ea: v1ea = CALLDATALOAD v1e8(0x44)
    0x1eb: v1eb(0x41d) = CONST 
    0x1ee: JUMP v1eb(0x41d)

    Begin block 0x41d
    prev=[0x1d1], succ=[0x430, 0x434]
    =================================
    0x41e: v41e(0x0) = CONST 
    0x420: v420(0x1) = CONST 
    0x422: v422(0xa0) = CONST 
    0x424: v424(0x2) = CONST 
    0x426: v426(0x10000000000000000000000000000000000000000) = EXP v424(0x2), v422(0xa0)
    0x427: v427(0xffffffffffffffffffffffffffffffffffffffff) = SUB v426(0x10000000000000000000000000000000000000000), v420(0x1)
    0x429: v429 = AND v1e7, v427(0xffffffffffffffffffffffffffffffffffffffff)
    0x42a: v42a = ISZERO v429
    0x42b: v42b = ISZERO v42a
    0x42c: v42c(0x434) = CONST 
    0x42f: JUMPI v42c(0x434), v42b

    Begin block 0x430
    prev=[0x41d], succ=[]
    =================================
    0x430: v430(0x0) = CONST 
    0x433: REVERT v430(0x0), v430(0x0)

    Begin block 0x434
    prev=[0x41d], succ=[0x43d, 0x441]
    =================================
    0x435: v435(0x0) = CONST 
    0x438: v438 = GT v1ea, v435(0x0)
    0x439: v439(0x441) = CONST 
    0x43c: JUMPI v439(0x441), v438

    Begin block 0x43d
    prev=[0x434], succ=[]
    =================================
    0x43d: v43d(0x0) = CONST 
    0x440: REVERT v43d(0x0), v43d(0x0)

    Begin block 0x441
    prev=[0x434], succ=[0x462, 0x466]
    =================================
    0x442: v442(0x1) = CONST 
    0x444: v444(0xa0) = CONST 
    0x446: v446(0x2) = CONST 
    0x448: v448(0x10000000000000000000000000000000000000000) = EXP v446(0x2), v444(0xa0)
    0x449: v449(0xffffffffffffffffffffffffffffffffffffffff) = SUB v448(0x10000000000000000000000000000000000000000), v442(0x1)
    0x44b: v44b = AND v1e2, v449(0xffffffffffffffffffffffffffffffffffffffff)
    0x44c: v44c(0x0) = CONST 
    0x450: MSTORE v44c(0x0), v44b
    0x451: v451(0x5) = CONST 
    0x453: v453(0x20) = CONST 
    0x455: MSTORE v453(0x20), v451(0x5)
    0x456: v456(0x40) = CONST 
    0x459: v459 = SHA3 v44c(0x0), v456(0x40)
    0x45a: v45a = SLOAD v459
    0x45c: v45c = GT v1ea, v45a
    0x45d: v45d = ISZERO v45c
    0x45e: v45e(0x466) = CONST 
    0x461: JUMPI v45e(0x466), v45d

    Begin block 0x462
    prev=[0x441], succ=[]
    =================================
    0x462: v462(0x0) = CONST 
    0x465: REVERT v462(0x0), v462(0x0)

    Begin block 0x466
    prev=[0x441], succ=[0x489, 0x48d]
    =================================
    0x467: v467(0x1) = CONST 
    0x469: v469(0xa0) = CONST 
    0x46b: v46b(0x2) = CONST 
    0x46d: v46d(0x10000000000000000000000000000000000000000) = EXP v46b(0x2), v469(0xa0)
    0x46e: v46e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46d(0x10000000000000000000000000000000000000000), v467(0x1)
    0x470: v470 = AND v1e7, v46e(0xffffffffffffffffffffffffffffffffffffffff)
    0x471: v471(0x0) = CONST 
    0x475: MSTORE v471(0x0), v470
    0x476: v476(0x5) = CONST 
    0x478: v478(0x20) = CONST 
    0x47a: MSTORE v478(0x20), v476(0x5)
    0x47b: v47b(0x40) = CONST 
    0x47e: v47e = SHA3 v471(0x0), v47b(0x40)
    0x47f: v47f = SLOAD v47e
    0x482: v482 = ADD v47f, v1ea
    0x483: v483 = LT v482, v47f
    0x484: v484 = ISZERO v483
    0x485: v485(0x48d) = CONST 
    0x488: JUMPI v485(0x48d), v484

    Begin block 0x489
    prev=[0x466], succ=[]
    =================================
    0x489: v489(0x0) = CONST 
    0x48c: REVERT v489(0x0), v489(0x0)

    Begin block 0x48d
    prev=[0x466], succ=[0x4b9, 0x4bd]
    =================================
    0x48e: v48e(0x1) = CONST 
    0x490: v490(0xa0) = CONST 
    0x492: v492(0x2) = CONST 
    0x494: v494(0x10000000000000000000000000000000000000000) = EXP v492(0x2), v490(0xa0)
    0x495: v495(0xffffffffffffffffffffffffffffffffffffffff) = SUB v494(0x10000000000000000000000000000000000000000), v48e(0x1)
    0x497: v497 = AND v1e2, v495(0xffffffffffffffffffffffffffffffffffffffff)
    0x498: v498(0x0) = CONST 
    0x49c: MSTORE v498(0x0), v497
    0x49d: v49d(0x7) = CONST 
    0x49f: v49f(0x20) = CONST 
    0x4a3: MSTORE v49f(0x20), v49d(0x7)
    0x4a4: v4a4(0x40) = CONST 
    0x4a8: v4a8 = SHA3 v498(0x0), v4a4(0x40)
    0x4a9: v4a9 = CALLER 
    0x4ab: MSTORE v498(0x0), v4a9
    0x4ae: MSTORE v49f(0x20), v4a8
    0x4b0: v4b0 = SHA3 v498(0x0), v4a4(0x40)
    0x4b1: v4b1 = SLOAD v4b0
    0x4b3: v4b3 = GT v1ea, v4b1
    0x4b4: v4b4 = ISZERO v4b3
    0x4b5: v4b5(0x4bd) = CONST 
    0x4b8: JUMPI v4b5(0x4bd), v4b4

    Begin block 0x4b9
    prev=[0x48d], succ=[]
    =================================
    0x4b9: v4b9(0x0) = CONST 
    0x4bc: REVERT v4b9(0x0), v4b9(0x0)

    Begin block 0x4bd
    prev=[0x48d], succ=[0x4e0]
    =================================
    0x4be: v4be(0x1) = CONST 
    0x4c0: v4c0(0xa0) = CONST 
    0x4c2: v4c2(0x2) = CONST 
    0x4c4: v4c4(0x10000000000000000000000000000000000000000) = EXP v4c2(0x2), v4c0(0xa0)
    0x4c5: v4c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c4(0x10000000000000000000000000000000000000000), v4be(0x1)
    0x4c7: v4c7 = AND v1e2, v4c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c8: v4c8(0x0) = CONST 
    0x4cc: MSTORE v4c8(0x0), v4c7
    0x4cd: v4cd(0x5) = CONST 
    0x4cf: v4cf(0x20) = CONST 
    0x4d1: MSTORE v4cf(0x20), v4cd(0x5)
    0x4d2: v4d2(0x40) = CONST 
    0x4d5: v4d5 = SHA3 v4c8(0x0), v4d2(0x40)
    0x4d6: v4d6 = SLOAD v4d5
    0x4d7: v4d7(0x4e0) = CONST 
    0x4dc: v4dc(0x9d9) = CONST 
    0x4df: v4df_0 = CALLPRIVATE v4dc(0x9d9), v1ea, v4d6, v4d7(0x4e0)

    Begin block 0x4e0
    prev=[0x4bd], succ=[0x50f]
    =================================
    0x4e1: v4e1(0x1) = CONST 
    0x4e3: v4e3(0xa0) = CONST 
    0x4e5: v4e5(0x2) = CONST 
    0x4e7: v4e7(0x10000000000000000000000000000000000000000) = EXP v4e5(0x2), v4e3(0xa0)
    0x4e8: v4e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e7(0x10000000000000000000000000000000000000000), v4e1(0x1)
    0x4eb: v4eb = AND v1e2, v4e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ec: v4ec(0x0) = CONST 
    0x4f0: MSTORE v4ec(0x0), v4eb
    0x4f1: v4f1(0x5) = CONST 
    0x4f3: v4f3(0x20) = CONST 
    0x4f5: MSTORE v4f3(0x20), v4f1(0x5)
    0x4f6: v4f6(0x40) = CONST 
    0x4fa: v4fa = SHA3 v4ec(0x0), v4f6(0x40)
    0x4fe: SSTORE v4fa, v4df_0
    0x501: v501 = AND v1e7, v4e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x503: MSTORE v4ec(0x0), v501
    0x504: v504 = SHA3 v4ec(0x0), v4f6(0x40)
    0x505: v505 = SLOAD v504
    0x506: v506(0x50f) = CONST 
    0x50b: v50b(0x9ed) = CONST 
    0x50e: v50e_0 = CALLPRIVATE v50b(0x9ed), v1ea, v505, v506(0x50f)

    Begin block 0x50f
    prev=[0x4e0], succ=[0x54d]
    =================================
    0x510: v510(0x1) = CONST 
    0x512: v512(0xa0) = CONST 
    0x514: v514(0x2) = CONST 
    0x516: v516(0x10000000000000000000000000000000000000000) = EXP v514(0x2), v512(0xa0)
    0x517: v517(0xffffffffffffffffffffffffffffffffffffffff) = SUB v516(0x10000000000000000000000000000000000000000), v510(0x1)
    0x51a: v51a = AND v1e7, v517(0xffffffffffffffffffffffffffffffffffffffff)
    0x51b: v51b(0x0) = CONST 
    0x51f: MSTORE v51b(0x0), v51a
    0x520: v520(0x5) = CONST 
    0x522: v522(0x20) = CONST 
    0x526: MSTORE v522(0x20), v520(0x5)
    0x527: v527(0x40) = CONST 
    0x52b: v52b = SHA3 v51b(0x0), v527(0x40)
    0x52f: SSTORE v52b, v50e_0
    0x532: v532 = AND v1e2, v517(0xffffffffffffffffffffffffffffffffffffffff)
    0x534: MSTORE v51b(0x0), v532
    0x535: v535(0x7) = CONST 
    0x538: MSTORE v522(0x20), v535(0x7)
    0x53b: v53b = SHA3 v51b(0x0), v527(0x40)
    0x53c: v53c = CALLER 
    0x53e: MSTORE v51b(0x0), v53c
    0x541: MSTORE v522(0x20), v53b
    0x542: v542 = SHA3 v51b(0x0), v527(0x40)
    0x543: v543 = SLOAD v542
    0x544: v544(0x54d) = CONST 
    0x549: v549(0x9d9) = CONST 
    0x54c: v54c_0 = CALLPRIVATE v549(0x9d9), v1ea, v543, v544(0x54d)

    Begin block 0x54d
    prev=[0x50f], succ=[0x8dae]
    =================================
    0x54e: v54e(0x1) = CONST 
    0x550: v550(0xa0) = CONST 
    0x552: v552(0x2) = CONST 
    0x554: v554(0x10000000000000000000000000000000000000000) = EXP v552(0x2), v550(0xa0)
    0x555: v555(0xffffffffffffffffffffffffffffffffffffffff) = SUB v554(0x10000000000000000000000000000000000000000), v54e(0x1)
    0x558: v558 = AND v1e2, v555(0xffffffffffffffffffffffffffffffffffffffff)
    0x559: v559(0x0) = CONST 
    0x55d: MSTORE v559(0x0), v558
    0x55e: v55e(0x7) = CONST 
    0x560: v560(0x20) = CONST 
    0x564: MSTORE v560(0x20), v55e(0x7)
    0x565: v565(0x40) = CONST 
    0x569: v569 = SHA3 v559(0x0), v565(0x40)
    0x56a: v56a = CALLER 
    0x56c: MSTORE v559(0x0), v56a
    0x56e: MSTORE v560(0x20), v569
    0x572: v572 = SHA3 v559(0x0), v565(0x40)
    0x576: SSTORE v572, v54c_0
    0x578: v578 = MLOAD v565(0x40)
    0x57b: MSTORE v578, v1ea
    0x57d: v57d = MLOAD v565(0x40)
    0x580: v580 = AND v1e7, v555(0xffffffffffffffffffffffffffffffffffffffff)
    0x584: v584(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x5a9: v5a9 = SUB v578, v57d
    0x5ac: v5ac = ADD v560(0x20), v5a9
    0x5ae: LOG3 v57d, v5ac, v584(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v558, v580
    0x5b0: v5b0(0x1) = CONST 
    0x5b7: JUMP v1d3(0x8dae)

    Begin block 0x8dae
    prev=[0x54d], succ=[]
    =================================
    0x8daf: v8daf(0x40) = CONST 
    0x8db2: v8db2 = MLOAD v8daf(0x40)
    0x8db4: v8db4 = ISZERO v5b0(0x1)
    0x8db5: v8db5 = ISZERO v8db4
    0x8db7: MSTORE v8db2, v8db5
    0x8db8: v8db8 = MLOAD v8daf(0x40)
    0x8dbc: v8dbc = SUB v8db2, v8db8
    0x8dbd: v8dbd(0x20) = CONST 
    0x8dbf: v8dbf = ADD v8dbd(0x20), v8dbc
    0x8dc1: RETURN v8db8, v8dbf

}

function decimals()() public {
    Begin block 0x1ef
    prev=[], succ=[0x1f7, 0x1fb]
    =================================
    0x1f0: v1f0 = CALLVALUE 
    0x1f2: v1f2 = ISZERO v1f0
    0x1f3: v1f3(0x1fb) = CONST 
    0x1f6: JUMPI v1f3(0x1fb), v1f2

    Begin block 0x1f7
    prev=[0x1ef], succ=[]
    =================================
    0x1f7: v1f7(0x0) = CONST 
    0x1fa: REVERT v1f7(0x0), v1f7(0x0)

    Begin block 0x1fb
    prev=[0x1ef], succ=[0x5b8]
    =================================
    0x1fd: v1fd(0x204) = CONST 
    0x200: v200(0x5b8) = CONST 
    0x203: JUMP v200(0x5b8)

    Begin block 0x5b8
    prev=[0x1fb], succ=[0x204]
    =================================
    0x5b9: v5b9(0x2) = CONST 
    0x5bb: v5bb = SLOAD v5b9(0x2)
    0x5bc: v5bc(0xff) = CONST 
    0x5be: v5be = AND v5bc(0xff), v5bb
    0x5c0: JUMP v1fd(0x204)

    Begin block 0x204
    prev=[0x5b8], succ=[]
    =================================
    0x205: v205(0x40) = CONST 
    0x208: v208 = MLOAD v205(0x40)
    0x209: v209(0xff) = CONST 
    0x20d: v20d = AND v5be, v209(0xff)
    0x20f: MSTORE v208, v20d
    0x210: v210 = MLOAD v205(0x40)
    0x214: v214 = SUB v208, v210
    0x215: v215(0x20) = CONST 
    0x217: v217 = ADD v215(0x20), v214
    0x219: RETURN v210, v217

}

function withdrawEther(uint256)() public {
    Begin block 0x21a
    prev=[], succ=[0x222, 0x226]
    =================================
    0x21b: v21b = CALLVALUE 
    0x21d: v21d = ISZERO v21b
    0x21e: v21e(0x226) = CONST 
    0x221: JUMPI v21e(0x226), v21d

    Begin block 0x222
    prev=[0x21a], succ=[]
    =================================
    0x222: v222(0x0) = CONST 
    0x225: REVERT v222(0x0), v222(0x0)

    Begin block 0x226
    prev=[0x21a], succ=[0x8de1]
    =================================
    0x228: v228(0x8de1) = CONST 
    0x22b: v22b(0x4) = CONST 
    0x22d: v22d = CALLDATALOAD v22b(0x4)
    0x22e: v22e(0x5c1) = CONST 
    0x231: CALLPRIVATE v22e(0x5c1), v22d, v228(0x8de1)

    Begin block 0x8de1
    prev=[0x226], succ=[]
    =================================
    0x8de2: STOP 

}

function burn(uint256)() public {
    Begin block 0x232
    prev=[], succ=[0x23a, 0x23e]
    =================================
    0x233: v233 = CALLVALUE 
    0x235: v235 = ISZERO v233
    0x236: v236(0x23e) = CONST 
    0x239: JUMPI v236(0x23e), v235

    Begin block 0x23a
    prev=[0x232], succ=[]
    =================================
    0x23a: v23a(0x0) = CONST 
    0x23d: REVERT v23a(0x0), v23a(0x0)

    Begin block 0x23e
    prev=[0x232], succ=[0x616]
    =================================
    0x240: v240(0x8e02) = CONST 
    0x243: v243(0x4) = CONST 
    0x245: v245 = CALLDATALOAD v243(0x4)
    0x246: v246(0x616) = CONST 
    0x249: JUMP v246(0x616)

    Begin block 0x616
    prev=[0x23e], succ=[0x62e, 0x632]
    =================================
    0x617: v617 = CALLER 
    0x618: v618(0x0) = CONST 
    0x61c: MSTORE v618(0x0), v617
    0x61d: v61d(0x5) = CONST 
    0x61f: v61f(0x20) = CONST 
    0x621: MSTORE v61f(0x20), v61d(0x5)
    0x622: v622(0x40) = CONST 
    0x625: v625 = SHA3 v618(0x0), v622(0x40)
    0x626: v626 = SLOAD v625
    0x628: v628 = GT v245, v626
    0x629: v629 = ISZERO v628
    0x62a: v62a(0x632) = CONST 
    0x62d: JUMPI v62a(0x632), v629

    Begin block 0x62e
    prev=[0x616], succ=[]
    =================================
    0x62e: v62e(0x0) = CONST 
    0x631: REVERT v62e(0x0), v62e(0x0)

    Begin block 0x632
    prev=[0x616], succ=[0x63b, 0x63f]
    =================================
    0x633: v633(0x0) = CONST 
    0x636: v636 = GT v245, v633(0x0)
    0x637: v637(0x63f) = CONST 
    0x63a: JUMPI v637(0x63f), v636

    Begin block 0x63b
    prev=[0x632], succ=[]
    =================================
    0x63b: v63b(0x0) = CONST 
    0x63e: REVERT v63b(0x0), v63b(0x0)

    Begin block 0x63f
    prev=[0x632], succ=[0x659]
    =================================
    0x640: v640 = CALLER 
    0x641: v641(0x0) = CONST 
    0x645: MSTORE v641(0x0), v640
    0x646: v646(0x5) = CONST 
    0x648: v648(0x20) = CONST 
    0x64a: MSTORE v648(0x20), v646(0x5)
    0x64b: v64b(0x40) = CONST 
    0x64e: v64e = SHA3 v641(0x0), v64b(0x40)
    0x64f: v64f = SLOAD v64e
    0x650: v650(0x659) = CONST 
    0x655: v655(0x9d9) = CONST 
    0x658: v658_0 = CALLPRIVATE v655(0x9d9), v245, v64f, v650(0x659)

    Begin block 0x659
    prev=[0x63f], succ=[0x676]
    =================================
    0x65a: v65a = CALLER 
    0x65b: v65b(0x0) = CONST 
    0x65f: MSTORE v65b(0x0), v65a
    0x660: v660(0x5) = CONST 
    0x662: v662(0x20) = CONST 
    0x664: MSTORE v662(0x20), v660(0x5)
    0x665: v665(0x40) = CONST 
    0x668: v668 = SHA3 v65b(0x0), v665(0x40)
    0x669: SSTORE v668, v658_0
    0x66a: v66a(0x3) = CONST 
    0x66c: v66c = SLOAD v66a(0x3)
    0x66d: v66d(0x676) = CONST 
    0x672: v672(0x9d9) = CONST 
    0x675: v675_0 = CALLPRIVATE v672(0x9d9), v245, v66c, v66d(0x676)

    Begin block 0x676
    prev=[0x659], succ=[0x8e02]
    =================================
    0x677: v677(0x3) = CONST 
    0x679: SSTORE v677(0x3), v675_0
    0x67a: v67a(0x40) = CONST 
    0x67d: v67d = MLOAD v67a(0x40)
    0x680: MSTORE v67d, v245
    0x682: v682 = MLOAD v67a(0x40)
    0x683: v683 = CALLER 
    0x685: v685(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x6aa: v6aa = SUB v67d, v682
    0x6ab: v6ab(0x20) = CONST 
    0x6ad: v6ad = ADD v6ab(0x20), v6aa
    0x6af: LOG2 v682, v6ad, v685(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v683
    0x6b1: v6b1(0x1) = CONST 
    0x6b6: JUMP v240(0x8e02)

    Begin block 0x8e02
    prev=[0x676], succ=[]
    =================================
    0x8e03: v8e03(0x40) = CONST 
    0x8e06: v8e06 = MLOAD v8e03(0x40)
    0x8e08: v8e08 = ISZERO v6b1(0x1)
    0x8e09: v8e09 = ISZERO v8e08
    0x8e0b: MSTORE v8e06, v8e09
    0x8e0c: v8e0c = MLOAD v8e03(0x40)
    0x8e10: v8e10 = SUB v8e06, v8e0c
    0x8e11: v8e11(0x20) = CONST 
    0x8e13: v8e13 = ADD v8e11(0x20), v8e10
    0x8e15: RETURN v8e0c, v8e13

}

function unfreeze(uint256)() public {
    Begin block 0x24a
    prev=[], succ=[0x252, 0x256]
    =================================
    0x24b: v24b = CALLVALUE 
    0x24d: v24d = ISZERO v24b
    0x24e: v24e(0x256) = CONST 
    0x251: JUMPI v24e(0x256), v24d

    Begin block 0x252
    prev=[0x24a], succ=[]
    =================================
    0x252: v252(0x0) = CONST 
    0x255: REVERT v252(0x0), v252(0x0)

    Begin block 0x256
    prev=[0x24a], succ=[0x6b7]
    =================================
    0x258: v258(0x8e35) = CONST 
    0x25b: v25b(0x4) = CONST 
    0x25d: v25d = CALLDATALOAD v25b(0x4)
    0x25e: v25e(0x6b7) = CONST 
    0x261: JUMP v25e(0x6b7)

    Begin block 0x6b7
    prev=[0x256], succ=[0x6cf, 0x6d3]
    =================================
    0x6b8: v6b8 = CALLER 
    0x6b9: v6b9(0x0) = CONST 
    0x6bd: MSTORE v6b9(0x0), v6b8
    0x6be: v6be(0x6) = CONST 
    0x6c0: v6c0(0x20) = CONST 
    0x6c2: MSTORE v6c0(0x20), v6be(0x6)
    0x6c3: v6c3(0x40) = CONST 
    0x6c6: v6c6 = SHA3 v6b9(0x0), v6c3(0x40)
    0x6c7: v6c7 = SLOAD v6c6
    0x6c9: v6c9 = GT v25d, v6c7
    0x6ca: v6ca = ISZERO v6c9
    0x6cb: v6cb(0x6d3) = CONST 
    0x6ce: JUMPI v6cb(0x6d3), v6ca

    Begin block 0x6cf
    prev=[0x6b7], succ=[]
    =================================
    0x6cf: v6cf(0x0) = CONST 
    0x6d2: REVERT v6cf(0x0), v6cf(0x0)

    Begin block 0x6d3
    prev=[0x6b7], succ=[0x6dc, 0x6e0]
    =================================
    0x6d4: v6d4(0x0) = CONST 
    0x6d7: v6d7 = GT v25d, v6d4(0x0)
    0x6d8: v6d8(0x6e0) = CONST 
    0x6db: JUMPI v6d8(0x6e0), v6d7

    Begin block 0x6dc
    prev=[0x6d3], succ=[]
    =================================
    0x6dc: v6dc(0x0) = CONST 
    0x6df: REVERT v6dc(0x0), v6dc(0x0)

    Begin block 0x6e0
    prev=[0x6d3], succ=[0x6fa]
    =================================
    0x6e1: v6e1 = CALLER 
    0x6e2: v6e2(0x0) = CONST 
    0x6e6: MSTORE v6e2(0x0), v6e1
    0x6e7: v6e7(0x6) = CONST 
    0x6e9: v6e9(0x20) = CONST 
    0x6eb: MSTORE v6e9(0x20), v6e7(0x6)
    0x6ec: v6ec(0x40) = CONST 
    0x6ef: v6ef = SHA3 v6e2(0x0), v6ec(0x40)
    0x6f0: v6f0 = SLOAD v6ef
    0x6f1: v6f1(0x6fa) = CONST 
    0x6f6: v6f6(0x9d9) = CONST 
    0x6f9: v6f9_0 = CALLPRIVATE v6f6(0x9d9), v25d, v6f0, v6f1(0x6fa)

    Begin block 0x6fa
    prev=[0x6e0], succ=[0x720]
    =================================
    0x6fb: v6fb = CALLER 
    0x6fc: v6fc(0x0) = CONST 
    0x700: MSTORE v6fc(0x0), v6fb
    0x701: v701(0x6) = CONST 
    0x703: v703(0x20) = CONST 
    0x707: MSTORE v703(0x20), v701(0x6)
    0x708: v708(0x40) = CONST 
    0x70c: v70c = SHA3 v6fc(0x0), v708(0x40)
    0x710: SSTORE v70c, v6f9_0
    0x711: v711(0x5) = CONST 
    0x714: MSTORE v703(0x20), v711(0x5)
    0x715: v715 = SHA3 v6fc(0x0), v708(0x40)
    0x716: v716 = SLOAD v715
    0x717: v717(0x720) = CONST 
    0x71c: v71c(0x9ed) = CONST 
    0x71f: v71f_0 = CALLPRIVATE v71c(0x9ed), v25d, v716, v717(0x720)

    Begin block 0x720
    prev=[0x6fa], succ=[0x8e35]
    =================================
    0x721: v721 = CALLER 
    0x722: v722(0x0) = CONST 
    0x726: MSTORE v722(0x0), v721
    0x727: v727(0x5) = CONST 
    0x729: v729(0x20) = CONST 
    0x72d: MSTORE v729(0x20), v727(0x5)
    0x72e: v72e(0x40) = CONST 
    0x733: v733 = SHA3 v722(0x0), v72e(0x40)
    0x737: SSTORE v733, v71f_0
    0x739: v739 = MLOAD v72e(0x40)
    0x73c: MSTORE v739, v25d
    0x73e: v73e = MLOAD v72e(0x40)
    0x741: v741(0x2cfce4af01bcb9d6cf6c84ee1b7c491100b8695368264146a94d71e10a63083f) = CONST 
    0x766: v766 = SUB v739, v73e
    0x767: v767 = ADD v766, v729(0x20)
    0x769: LOG2 v73e, v767, v741(0x2cfce4af01bcb9d6cf6c84ee1b7c491100b8695368264146a94d71e10a63083f), v721
    0x76b: v76b(0x1) = CONST 
    0x770: JUMP v258(0x8e35)

    Begin block 0x8e35
    prev=[0x720], succ=[]
    =================================
    0x8e36: v8e36(0x40) = CONST 
    0x8e39: v8e39 = MLOAD v8e36(0x40)
    0x8e3b: v8e3b = ISZERO v76b(0x1)
    0x8e3c: v8e3c = ISZERO v8e3b
    0x8e3e: MSTORE v8e39, v8e3c
    0x8e3f: v8e3f = MLOAD v8e36(0x40)
    0x8e43: v8e43 = SUB v8e39, v8e3f
    0x8e44: v8e44(0x20) = CONST 
    0x8e46: v8e46 = ADD v8e44(0x20), v8e43
    0x8e48: RETURN v8e3f, v8e46

}

function balanceOf(address)() public {
    Begin block 0x262
    prev=[], succ=[0x26a, 0x26e]
    =================================
    0x263: v263 = CALLVALUE 
    0x265: v265 = ISZERO v263
    0x266: v266(0x26e) = CONST 
    0x269: JUMPI v266(0x26e), v265

    Begin block 0x26a
    prev=[0x262], succ=[]
    =================================
    0x26a: v26a(0x0) = CONST 
    0x26d: REVERT v26a(0x0), v26a(0x0)

    Begin block 0x26e
    prev=[0x262], succ=[0x771]
    =================================
    0x270: v270(0x8e68) = CONST 
    0x273: v273(0x1) = CONST 
    0x275: v275(0xa0) = CONST 
    0x277: v277(0x2) = CONST 
    0x279: v279(0x10000000000000000000000000000000000000000) = EXP v277(0x2), v275(0xa0)
    0x27a: v27a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v279(0x10000000000000000000000000000000000000000), v273(0x1)
    0x27b: v27b(0x4) = CONST 
    0x27d: v27d = CALLDATALOAD v27b(0x4)
    0x27e: v27e = AND v27d, v27a(0xffffffffffffffffffffffffffffffffffffffff)
    0x27f: v27f(0x771) = CONST 
    0x282: JUMP v27f(0x771)

    Begin block 0x771
    prev=[0x26e], succ=[0x8e68]
    =================================
    0x772: v772(0x5) = CONST 
    0x774: v774(0x20) = CONST 
    0x776: MSTORE v774(0x20), v772(0x5)
    0x777: v777(0x0) = CONST 
    0x77b: MSTORE v777(0x0), v27e
    0x77c: v77c(0x40) = CONST 
    0x77f: v77f = SHA3 v777(0x0), v77c(0x40)
    0x780: v780 = SLOAD v77f
    0x782: JUMP v270(0x8e68)

    Begin block 0x8e68
    prev=[0x771], succ=[]
    =================================
    0x8e69: v8e69(0x40) = CONST 
    0x8e6c: v8e6c = MLOAD v8e69(0x40)
    0x8e6f: MSTORE v8e6c, v780
    0x8e70: v8e70 = MLOAD v8e69(0x40)
    0x8e74: v8e74 = SUB v8e6c, v8e70
    0x8e75: v8e75(0x20) = CONST 
    0x8e77: v8e77 = ADD v8e75(0x20), v8e74
    0x8e79: RETURN v8e70, v8e77

}

function owner()() public {
    Begin block 0x283
    prev=[], succ=[0x28b, 0x28f]
    =================================
    0x284: v284 = CALLVALUE 
    0x286: v286 = ISZERO v284
    0x287: v287(0x28f) = CONST 
    0x28a: JUMPI v287(0x28f), v286

    Begin block 0x28b
    prev=[0x283], succ=[]
    =================================
    0x28b: v28b(0x0) = CONST 
    0x28e: REVERT v28b(0x0), v28b(0x0)

    Begin block 0x28f
    prev=[0x283], succ=[0x783]
    =================================
    0x291: v291(0x298) = CONST 
    0x294: v294(0x783) = CONST 
    0x297: JUMP v294(0x783)

    Begin block 0x783
    prev=[0x28f], succ=[0x298]
    =================================
    0x784: v784(0x4) = CONST 
    0x786: v786 = SLOAD v784(0x4)
    0x787: v787(0x1) = CONST 
    0x789: v789(0xa0) = CONST 
    0x78b: v78b(0x2) = CONST 
    0x78d: v78d(0x10000000000000000000000000000000000000000) = EXP v78b(0x2), v789(0xa0)
    0x78e: v78e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78d(0x10000000000000000000000000000000000000000), v787(0x1)
    0x78f: v78f = AND v78e(0xffffffffffffffffffffffffffffffffffffffff), v786
    0x791: JUMP v291(0x298)

    Begin block 0x298
    prev=[0x783], succ=[]
    =================================
    0x299: v299(0x40) = CONST 
    0x29c: v29c = MLOAD v299(0x40)
    0x29d: v29d(0x1) = CONST 
    0x29f: v29f(0xa0) = CONST 
    0x2a1: v2a1(0x2) = CONST 
    0x2a3: v2a3(0x10000000000000000000000000000000000000000) = EXP v2a1(0x2), v29f(0xa0)
    0x2a4: v2a4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a3(0x10000000000000000000000000000000000000000), v29d(0x1)
    0x2a7: v2a7 = AND v78f, v2a4(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a9: MSTORE v29c, v2a7
    0x2aa: v2aa = MLOAD v299(0x40)
    0x2ae: v2ae = SUB v29c, v2aa
    0x2af: v2af(0x20) = CONST 
    0x2b1: v2b1 = ADD v2af(0x20), v2ae
    0x2b3: RETURN v2aa, v2b1

}

function symbol()() public {
    Begin block 0x2b4
    prev=[], succ=[0x2bc, 0x2c0]
    =================================
    0x2b5: v2b5 = CALLVALUE 
    0x2b7: v2b7 = ISZERO v2b5
    0x2b8: v2b8(0x2c0) = CONST 
    0x2bb: JUMPI v2b8(0x2c0), v2b7

    Begin block 0x2bc
    prev=[0x2b4], succ=[]
    =================================
    0x2bc: v2bc(0x0) = CONST 
    0x2bf: REVERT v2bc(0x0), v2bc(0x0)

    Begin block 0x2c0
    prev=[0x2b4], succ=[0x8e99]
    =================================
    0x2c2: v2c2(0x8e99) = CONST 
    0x2c5: v2c5(0x792) = CONST 
    0x2c8: v2c8_0, v2c8_1 = CALLPRIVATE v2c5(0x792), v2c2(0x8e99)

    Begin block 0x8e99
    prev=[0x2c0], succ=[0x1130x2b4]
    =================================
    0x8e9a: v8e9a(0x40) = CONST 
    0x8e9d: v8e9d = MLOAD v8e9a(0x40)
    0x8e9e: v8e9e(0x20) = CONST 
    0x8ea2: MSTORE v8e9d, v8e9e(0x20)
    0x8ea4: v8ea4 = MLOAD v2c8_0
    0x8ea7: v8ea7 = ADD v8e9d, v8e9e(0x20)
    0x8ea8: MSTORE v8ea7, v8ea4
    0x8eaa: v8eaa = MLOAD v2c8_0
    0x8eb1: v8eb1 = ADD v8e9d, v8e9a(0x40)
    0x8eb4: v8eb4 = ADD v2c8_0, v8e9e(0x20)
    0x8eb9: v8eb9(0x0) = CONST 
    0xa226: va226(0x113) = CONST 
    0xa246: JUMP va226(0x113)

    Begin block 0x1130x2b4
    prev=[0x8e99, 0x11c0x2b4], succ=[0x12b0x2b4, 0x11c0x2b4]
    =================================
    0x1130x2b4_0x0: v1132b4_0 = PHI v8eb9(0x0), v2b4126
    0x1160x2b4: v2b4116 = LT v1132b4_0, v8eaa
    0x1170x2b4: v2b4117 = ISZERO v2b4116
    0x1180x2b4: v2b4118(0x12b) = CONST 
    0x11b0x2b4: JUMPI v2b4118(0x12b), v2b4117

    Begin block 0x12b0x2b4
    prev=[0x1130x2b4], succ=[0x13f0x2b4, 0x1580x2b4]
    =================================
    0x1340x2b4: v2b4134 = ADD v8eaa, v8eb1
    0x1360x2b4: v2b4136(0x1f) = CONST 
    0x1380x2b4: v2b4138 = AND v2b4136(0x1f), v8eaa
    0x13a0x2b4: v2b413a = ISZERO v2b4138
    0x13b0x2b4: v2b413b(0x158) = CONST 
    0x13e0x2b4: JUMPI v2b413b(0x158), v2b413a

    Begin block 0x13f0x2b4
    prev=[0x12b0x2b4], succ=[0x1580x2b4]
    =================================
    0x1410x2b4: v2b4141 = SUB v2b4134, v2b4138
    0x1430x2b4: v2b4143 = MLOAD v2b4141
    0x1440x2b4: v2b4144(0x1) = CONST 
    0x1470x2b4: v2b4147(0x20) = CONST 
    0x1490x2b4: v2b4149 = SUB v2b4147(0x20), v2b4138
    0x14a0x2b4: v2b414a(0x100) = CONST 
    0x14d0x2b4: v2b414d = EXP v2b414a(0x100), v2b4149
    0x14e0x2b4: v2b414e = SUB v2b414d, v2b4144(0x1)
    0x14f0x2b4: v2b414f = NOT v2b414e
    0x1500x2b4: v2b4150 = AND v2b414f, v2b4143
    0x1520x2b4: MSTORE v2b4141, v2b4150
    0x1530x2b4: v2b4153(0x20) = CONST 
    0x1550x2b4: v2b4155 = ADD v2b4153(0x20), v2b4141
    0x1e7e0x2b4: v2b41e7e(0x158) = CONST 
    0x1e9e0x2b4: JUMP v2b41e7e(0x158)

    Begin block 0x1580x2b4
    prev=[0x12b0x2b4, 0x13f0x2b4], succ=[]
    =================================
    0x1580x2b4_0x1: v1582b4_1 = PHI v2b4155, v2b4134
    0x15e0x2b4: v2b415e(0x40) = CONST 
    0x1600x2b4: v2b4160 = MLOAD v2b415e(0x40)
    0x1630x2b4: v2b4163 = SUB v1582b4_1, v2b4160
    0x1650x2b4: RETURN v2b4160, v2b4163

    Begin block 0x11c0x2b4
    prev=[0x1130x2b4], succ=[0x1130x2b4]
    =================================
    0x11c0x2b4_0x0: v11c2b4_0 = PHI v8eb9(0x0), v2b4126
    0x11e0x2b4: v2b411e = ADD v11c2b4_0, v8eb4
    0x11f0x2b4: v2b411f = MLOAD v2b411e
    0x1220x2b4: v2b4122 = ADD v11c2b4_0, v8eb1
    0x1230x2b4: MSTORE v2b4122, v2b411f
    0x1240x2b4: v2b4124(0x20) = CONST 
    0x1260x2b4: v2b4126 = ADD v2b4124(0x20), v11c2b4_0
    0x1270x2b4: v2b4127(0x113) = CONST 
    0x12a0x2b4: JUMP v2b4127(0x113)

}

function transfer(address,uint256)() public {
    Begin block 0x2c9
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2ca: v2ca = CALLVALUE 
    0x2cc: v2cc = ISZERO v2ca
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2c9], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2c9], succ=[0x7ec]
    =================================
    0x2d7: v2d7(0xa266) = CONST 
    0x2da: v2da(0x1) = CONST 
    0x2dc: v2dc(0xa0) = CONST 
    0x2de: v2de(0x2) = CONST 
    0x2e0: v2e0(0x10000000000000000000000000000000000000000) = EXP v2de(0x2), v2dc(0xa0)
    0x2e1: v2e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e0(0x10000000000000000000000000000000000000000), v2da(0x1)
    0x2e2: v2e2(0x4) = CONST 
    0x2e4: v2e4 = CALLDATALOAD v2e2(0x4)
    0x2e5: v2e5 = AND v2e4, v2e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e6: v2e6(0x24) = CONST 
    0x2e8: v2e8 = CALLDATALOAD v2e6(0x24)
    0x2e9: v2e9(0x7ec) = CONST 
    0x2ec: JUMP v2e9(0x7ec)

    Begin block 0x7ec
    prev=[0x2d5], succ=[0x7fd, 0x801]
    =================================
    0x7ed: v7ed(0x1) = CONST 
    0x7ef: v7ef(0xa0) = CONST 
    0x7f1: v7f1(0x2) = CONST 
    0x7f3: v7f3(0x10000000000000000000000000000000000000000) = EXP v7f1(0x2), v7ef(0xa0)
    0x7f4: v7f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f3(0x10000000000000000000000000000000000000000), v7ed(0x1)
    0x7f6: v7f6 = AND v2e5, v7f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f7: v7f7 = ISZERO v7f6
    0x7f8: v7f8 = ISZERO v7f7
    0x7f9: v7f9(0x801) = CONST 
    0x7fc: JUMPI v7f9(0x801), v7f8

    Begin block 0x7fd
    prev=[0x7ec], succ=[]
    =================================
    0x7fd: v7fd(0x0) = CONST 
    0x800: REVERT v7fd(0x0), v7fd(0x0)

    Begin block 0x801
    prev=[0x7ec], succ=[0x80a, 0x80e]
    =================================
    0x802: v802(0x0) = CONST 
    0x805: v805 = GT v2e8, v802(0x0)
    0x806: v806(0x80e) = CONST 
    0x809: JUMPI v806(0x80e), v805

    Begin block 0x80a
    prev=[0x801], succ=[]
    =================================
    0x80a: v80a(0x0) = CONST 
    0x80d: REVERT v80a(0x0), v80a(0x0)

    Begin block 0x80e
    prev=[0x801], succ=[0x826, 0x82a]
    =================================
    0x80f: v80f = CALLER 
    0x810: v810(0x0) = CONST 
    0x814: MSTORE v810(0x0), v80f
    0x815: v815(0x5) = CONST 
    0x817: v817(0x20) = CONST 
    0x819: MSTORE v817(0x20), v815(0x5)
    0x81a: v81a(0x40) = CONST 
    0x81d: v81d = SHA3 v810(0x0), v81a(0x40)
    0x81e: v81e = SLOAD v81d
    0x820: v820 = GT v2e8, v81e
    0x821: v821 = ISZERO v820
    0x822: v822(0x82a) = CONST 
    0x825: JUMPI v822(0x82a), v821

    Begin block 0x826
    prev=[0x80e], succ=[]
    =================================
    0x826: v826(0x0) = CONST 
    0x829: REVERT v826(0x0), v826(0x0)

    Begin block 0x82a
    prev=[0x80e], succ=[0x84d, 0x851]
    =================================
    0x82b: v82b(0x1) = CONST 
    0x82d: v82d(0xa0) = CONST 
    0x82f: v82f(0x2) = CONST 
    0x831: v831(0x10000000000000000000000000000000000000000) = EXP v82f(0x2), v82d(0xa0)
    0x832: v832(0xffffffffffffffffffffffffffffffffffffffff) = SUB v831(0x10000000000000000000000000000000000000000), v82b(0x1)
    0x834: v834 = AND v2e5, v832(0xffffffffffffffffffffffffffffffffffffffff)
    0x835: v835(0x0) = CONST 
    0x839: MSTORE v835(0x0), v834
    0x83a: v83a(0x5) = CONST 
    0x83c: v83c(0x20) = CONST 
    0x83e: MSTORE v83c(0x20), v83a(0x5)
    0x83f: v83f(0x40) = CONST 
    0x842: v842 = SHA3 v835(0x0), v83f(0x40)
    0x843: v843 = SLOAD v842
    0x846: v846 = ADD v843, v2e8
    0x847: v847 = LT v846, v843
    0x848: v848 = ISZERO v847
    0x849: v849(0x851) = CONST 
    0x84c: JUMPI v849(0x851), v848

    Begin block 0x84d
    prev=[0x82a], succ=[]
    =================================
    0x84d: v84d(0x0) = CONST 
    0x850: REVERT v84d(0x0), v84d(0x0)

    Begin block 0x851
    prev=[0x82a], succ=[0x86b]
    =================================
    0x852: v852 = CALLER 
    0x853: v853(0x0) = CONST 
    0x857: MSTORE v853(0x0), v852
    0x858: v858(0x5) = CONST 
    0x85a: v85a(0x20) = CONST 
    0x85c: MSTORE v85a(0x20), v858(0x5)
    0x85d: v85d(0x40) = CONST 
    0x860: v860 = SHA3 v853(0x0), v85d(0x40)
    0x861: v861 = SLOAD v860
    0x862: v862(0x86b) = CONST 
    0x867: v867(0x9d9) = CONST 
    0x86a: v86a_0 = CALLPRIVATE v867(0x9d9), v2e8, v861, v862(0x86b)

    Begin block 0x86b
    prev=[0x851], succ=[0x897]
    =================================
    0x86c: v86c = CALLER 
    0x86d: v86d(0x0) = CONST 
    0x871: MSTORE v86d(0x0), v86c
    0x872: v872(0x5) = CONST 
    0x874: v874(0x20) = CONST 
    0x876: MSTORE v874(0x20), v872(0x5)
    0x877: v877(0x40) = CONST 
    0x87b: v87b = SHA3 v86d(0x0), v877(0x40)
    0x87f: SSTORE v87b, v86a_0
    0x880: v880(0x1) = CONST 
    0x882: v882(0xa0) = CONST 
    0x884: v884(0x2) = CONST 
    0x886: v886(0x10000000000000000000000000000000000000000) = EXP v884(0x2), v882(0xa0)
    0x887: v887(0xffffffffffffffffffffffffffffffffffffffff) = SUB v886(0x10000000000000000000000000000000000000000), v880(0x1)
    0x889: v889 = AND v2e5, v887(0xffffffffffffffffffffffffffffffffffffffff)
    0x88b: MSTORE v86d(0x0), v889
    0x88c: v88c = SHA3 v86d(0x0), v877(0x40)
    0x88d: v88d = SLOAD v88c
    0x88e: v88e(0x897) = CONST 
    0x893: v893(0x9ed) = CONST 
    0x896: v896_0 = CALLPRIVATE v893(0x9ed), v2e8, v88d, v88e(0x897)

    Begin block 0x897
    prev=[0x86b], succ=[0xa266]
    =================================
    0x898: v898(0x1) = CONST 
    0x89a: v89a(0xa0) = CONST 
    0x89c: v89c(0x2) = CONST 
    0x89e: v89e(0x10000000000000000000000000000000000000000) = EXP v89c(0x2), v89a(0xa0)
    0x89f: v89f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v89e(0x10000000000000000000000000000000000000000), v898(0x1)
    0x8a1: v8a1 = AND v2e5, v89f(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a2: v8a2(0x0) = CONST 
    0x8a6: MSTORE v8a2(0x0), v8a1
    0x8a7: v8a7(0x5) = CONST 
    0x8a9: v8a9(0x20) = CONST 
    0x8ad: MSTORE v8a9(0x20), v8a7(0x5)
    0x8ae: v8ae(0x40) = CONST 
    0x8b3: v8b3 = SHA3 v8a2(0x0), v8ae(0x40)
    0x8b7: SSTORE v8b3, v896_0
    0x8b9: v8b9 = MLOAD v8ae(0x40)
    0x8bc: MSTORE v8b9, v2e8
    0x8be: v8be = MLOAD v8ae(0x40)
    0x8c1: v8c1 = CALLER 
    0x8c3: v8c3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x8e7: v8e7 = SUB v8b9, v8be
    0x8ea: v8ea = ADD v8a9(0x20), v8e7
    0x8ec: LOG3 v8be, v8ea, v8c3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v8c1, v8a1
    0x8ef: JUMP v2d7(0xa266)

    Begin block 0xa266
    prev=[0x897], succ=[]
    =================================
    0xa267: STOP 

}

function freezeOf(address)() public {
    Begin block 0x2ed
    prev=[], succ=[0x2f5, 0x2f9]
    =================================
    0x2ee: v2ee = CALLVALUE 
    0x2f0: v2f0 = ISZERO v2ee
    0x2f1: v2f1(0x2f9) = CONST 
    0x2f4: JUMPI v2f1(0x2f9), v2f0

    Begin block 0x2f5
    prev=[0x2ed], succ=[]
    =================================
    0x2f5: v2f5(0x0) = CONST 
    0x2f8: REVERT v2f5(0x0), v2f5(0x0)

    Begin block 0x2f9
    prev=[0x2ed], succ=[0x8f0]
    =================================
    0x2fb: v2fb(0xa287) = CONST 
    0x2fe: v2fe(0x1) = CONST 
    0x300: v300(0xa0) = CONST 
    0x302: v302(0x2) = CONST 
    0x304: v304(0x10000000000000000000000000000000000000000) = EXP v302(0x2), v300(0xa0)
    0x305: v305(0xffffffffffffffffffffffffffffffffffffffff) = SUB v304(0x10000000000000000000000000000000000000000), v2fe(0x1)
    0x306: v306(0x4) = CONST 
    0x308: v308 = CALLDATALOAD v306(0x4)
    0x309: v309 = AND v308, v305(0xffffffffffffffffffffffffffffffffffffffff)
    0x30a: v30a(0x8f0) = CONST 
    0x30d: JUMP v30a(0x8f0)

    Begin block 0x8f0
    prev=[0x2f9], succ=[0xa287]
    =================================
    0x8f1: v8f1(0x6) = CONST 
    0x8f3: v8f3(0x20) = CONST 
    0x8f5: MSTORE v8f3(0x20), v8f1(0x6)
    0x8f6: v8f6(0x0) = CONST 
    0x8fa: MSTORE v8f6(0x0), v309
    0x8fb: v8fb(0x40) = CONST 
    0x8fe: v8fe = SHA3 v8f6(0x0), v8fb(0x40)
    0x8ff: v8ff = SLOAD v8fe
    0x901: JUMP v2fb(0xa287)

    Begin block 0xa287
    prev=[0x8f0], succ=[]
    =================================
    0xa288: va288(0x40) = CONST 
    0xa28b: va28b = MLOAD va288(0x40)
    0xa28e: MSTORE va28b, v8ff
    0xa28f: va28f = MLOAD va288(0x40)
    0xa293: va293 = SUB va28b, va28f
    0xa294: va294(0x20) = CONST 
    0xa296: va296 = ADD va294(0x20), va293
    0xa298: RETURN va28f, va296

}

function freeze(uint256)() public {
    Begin block 0x30e
    prev=[], succ=[0x316, 0x31a]
    =================================
    0x30f: v30f = CALLVALUE 
    0x311: v311 = ISZERO v30f
    0x312: v312(0x31a) = CONST 
    0x315: JUMPI v312(0x31a), v311

    Begin block 0x316
    prev=[0x30e], succ=[]
    =================================
    0x316: v316(0x0) = CONST 
    0x319: REVERT v316(0x0), v316(0x0)

    Begin block 0x31a
    prev=[0x30e], succ=[0x902]
    =================================
    0x31c: v31c(0xa2b8) = CONST 
    0x31f: v31f(0x4) = CONST 
    0x321: v321 = CALLDATALOAD v31f(0x4)
    0x322: v322(0x902) = CONST 
    0x325: JUMP v322(0x902)

    Begin block 0x902
    prev=[0x31a], succ=[0x91a, 0x91e]
    =================================
    0x903: v903 = CALLER 
    0x904: v904(0x0) = CONST 
    0x908: MSTORE v904(0x0), v903
    0x909: v909(0x5) = CONST 
    0x90b: v90b(0x20) = CONST 
    0x90d: MSTORE v90b(0x20), v909(0x5)
    0x90e: v90e(0x40) = CONST 
    0x911: v911 = SHA3 v904(0x0), v90e(0x40)
    0x912: v912 = SLOAD v911
    0x914: v914 = GT v321, v912
    0x915: v915 = ISZERO v914
    0x916: v916(0x91e) = CONST 
    0x919: JUMPI v916(0x91e), v915

    Begin block 0x91a
    prev=[0x902], succ=[]
    =================================
    0x91a: v91a(0x0) = CONST 
    0x91d: REVERT v91a(0x0), v91a(0x0)

    Begin block 0x91e
    prev=[0x902], succ=[0x927, 0x92b]
    =================================
    0x91f: v91f(0x0) = CONST 
    0x922: v922 = GT v321, v91f(0x0)
    0x923: v923(0x92b) = CONST 
    0x926: JUMPI v923(0x92b), v922

    Begin block 0x927
    prev=[0x91e], succ=[]
    =================================
    0x927: v927(0x0) = CONST 
    0x92a: REVERT v927(0x0), v927(0x0)

    Begin block 0x92b
    prev=[0x91e], succ=[0x945]
    =================================
    0x92c: v92c = CALLER 
    0x92d: v92d(0x0) = CONST 
    0x931: MSTORE v92d(0x0), v92c
    0x932: v932(0x5) = CONST 
    0x934: v934(0x20) = CONST 
    0x936: MSTORE v934(0x20), v932(0x5)
    0x937: v937(0x40) = CONST 
    0x93a: v93a = SHA3 v92d(0x0), v937(0x40)
    0x93b: v93b = SLOAD v93a
    0x93c: v93c(0x945) = CONST 
    0x941: v941(0x9d9) = CONST 
    0x944: v944_0 = CALLPRIVATE v941(0x9d9), v321, v93b, v93c(0x945)

    Begin block 0x945
    prev=[0x92b], succ=[0x96b]
    =================================
    0x946: v946 = CALLER 
    0x947: v947(0x0) = CONST 
    0x94b: MSTORE v947(0x0), v946
    0x94c: v94c(0x5) = CONST 
    0x94e: v94e(0x20) = CONST 
    0x952: MSTORE v94e(0x20), v94c(0x5)
    0x953: v953(0x40) = CONST 
    0x957: v957 = SHA3 v947(0x0), v953(0x40)
    0x95b: SSTORE v957, v944_0
    0x95c: v95c(0x6) = CONST 
    0x95f: MSTORE v94e(0x20), v95c(0x6)
    0x960: v960 = SHA3 v947(0x0), v953(0x40)
    0x961: v961 = SLOAD v960
    0x962: v962(0x96b) = CONST 
    0x967: v967(0x9ed) = CONST 
    0x96a: v96a_0 = CALLPRIVATE v967(0x9ed), v321, v961, v962(0x96b)

    Begin block 0x96b
    prev=[0x945], succ=[0xa2b8]
    =================================
    0x96c: v96c = CALLER 
    0x96d: v96d(0x0) = CONST 
    0x971: MSTORE v96d(0x0), v96c
    0x972: v972(0x6) = CONST 
    0x974: v974(0x20) = CONST 
    0x978: MSTORE v974(0x20), v972(0x6)
    0x979: v979(0x40) = CONST 
    0x97e: v97e = SHA3 v96d(0x0), v979(0x40)
    0x982: SSTORE v97e, v96a_0
    0x984: v984 = MLOAD v979(0x40)
    0x987: MSTORE v984, v321
    0x989: v989 = MLOAD v979(0x40)
    0x98c: v98c(0xf97a274face0b5517365ad396b1fdba6f68bd3135ef603e44272adba3af5a1e0) = CONST 
    0x9b1: v9b1 = SUB v984, v989
    0x9b2: v9b2 = ADD v9b1, v974(0x20)
    0x9b4: LOG2 v989, v9b2, v98c(0xf97a274face0b5517365ad396b1fdba6f68bd3135ef603e44272adba3af5a1e0), v96c
    0x9b6: v9b6(0x1) = CONST 
    0x9bb: JUMP v31c(0xa2b8)

    Begin block 0xa2b8
    prev=[0x96b], succ=[]
    =================================
    0xa2b9: va2b9(0x40) = CONST 
    0xa2bc: va2bc = MLOAD va2b9(0x40)
    0xa2be: va2be = ISZERO v9b6(0x1)
    0xa2bf: va2bf = ISZERO va2be
    0xa2c1: MSTORE va2bc, va2bf
    0xa2c2: va2c2 = MLOAD va2b9(0x40)
    0xa2c6: va2c6 = SUB va2bc, va2c2
    0xa2c7: va2c7(0x20) = CONST 
    0xa2c9: va2c9 = ADD va2c7(0x20), va2c6
    0xa2cb: RETURN va2c2, va2c9

}

function allowance(address,address)() public {
    Begin block 0x326
    prev=[], succ=[0x32e, 0x332]
    =================================
    0x327: v327 = CALLVALUE 
    0x329: v329 = ISZERO v327
    0x32a: v32a(0x332) = CONST 
    0x32d: JUMPI v32a(0x332), v329

    Begin block 0x32e
    prev=[0x326], succ=[]
    =================================
    0x32e: v32e(0x0) = CONST 
    0x331: REVERT v32e(0x0), v32e(0x0)

    Begin block 0x332
    prev=[0x326], succ=[0x9bc]
    =================================
    0x334: v334(0xa2eb) = CONST 
    0x337: v337(0x1) = CONST 
    0x339: v339(0xa0) = CONST 
    0x33b: v33b(0x2) = CONST 
    0x33d: v33d(0x10000000000000000000000000000000000000000) = EXP v33b(0x2), v339(0xa0)
    0x33e: v33e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33d(0x10000000000000000000000000000000000000000), v337(0x1)
    0x33f: v33f(0x4) = CONST 
    0x341: v341 = CALLDATALOAD v33f(0x4)
    0x343: v343 = AND v33e(0xffffffffffffffffffffffffffffffffffffffff), v341
    0x345: v345(0x24) = CONST 
    0x347: v347 = CALLDATALOAD v345(0x24)
    0x348: v348 = AND v347, v33e(0xffffffffffffffffffffffffffffffffffffffff)
    0x349: v349(0x9bc) = CONST 
    0x34c: JUMP v349(0x9bc)

    Begin block 0x9bc
    prev=[0x332], succ=[0xa2eb]
    =================================
    0x9bd: v9bd(0x7) = CONST 
    0x9bf: v9bf(0x20) = CONST 
    0x9c3: MSTORE v9bf(0x20), v9bd(0x7)
    0x9c4: v9c4(0x0) = CONST 
    0x9c8: MSTORE v9c4(0x0), v343
    0x9c9: v9c9(0x40) = CONST 
    0x9cd: v9cd = SHA3 v9c4(0x0), v9c9(0x40)
    0x9d0: MSTORE v9bf(0x20), v9cd
    0x9d3: MSTORE v9c4(0x0), v348
    0x9d5: v9d5 = SHA3 v9c4(0x0), v9c9(0x40)
    0x9d6: v9d6 = SLOAD v9d5
    0x9d8: JUMP v334(0xa2eb)

    Begin block 0xa2eb
    prev=[0x9bc], succ=[]
    =================================
    0xa2ec: va2ec(0x40) = CONST 
    0xa2ef: va2ef = MLOAD va2ec(0x40)
    0xa2f2: MSTORE va2ef, v9d6
    0xa2f3: va2f3 = MLOAD va2ec(0x40)
    0xa2f7: va2f7 = SUB va2ef, va2f3
    0xa2f8: va2f8(0x20) = CONST 
    0xa2fa: va2fa = ADD va2f8(0x20), va2f7
    0xa2fc: RETURN va2f3, va2fa

}

function 0x34d(v34darg0) private {
    Begin block 0x34d
    prev=[], succ=[0x38d, 0xa31c]
    =================================
    0x34e: v34e(0x0) = CONST 
    0x351: v351 = SLOAD v34e(0x0)
    0x352: v352(0x40) = CONST 
    0x355: v355 = MLOAD v352(0x40)
    0x356: v356(0x20) = CONST 
    0x358: v358(0x2) = CONST 
    0x35a: v35a(0x1) = CONST 
    0x35d: v35d = AND v351, v35a(0x1)
    0x35e: v35e = ISZERO v35d
    0x35f: v35f(0x100) = CONST 
    0x362: v362 = MUL v35f(0x100), v35e
    0x363: v363(0x0) = CONST 
    0x365: v365(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v363(0x0)
    0x366: v366 = ADD v365(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v362
    0x369: v369 = AND v351, v366
    0x36d: v36d = DIV v369, v358(0x2)
    0x36e: v36e(0x1f) = CONST 
    0x371: v371 = ADD v36d, v36e(0x1f)
    0x374: v374 = DIV v371, v356(0x20)
    0x376: v376 = MUL v356(0x20), v374
    0x378: v378 = ADD v355, v376
    0x37a: v37a = ADD v356(0x20), v378
    0x37d: MSTORE v352(0x40), v37a
    0x380: MSTORE v355, v36d
    0x384: v384 = ADD v355, v356(0x20)
    0x388: v388 = ISZERO v36d
    0x389: v389(0xa31c) = CONST 
    0x38c: JUMPI v389(0xa31c), v388

    Begin block 0x38d
    prev=[0x34d], succ=[0x395, 0x3a80x34d]
    =================================
    0x38e: v38e(0x1f) = CONST 
    0x390: v390 = LT v38e(0x1f), v36d
    0x391: v391(0x3a8) = CONST 
    0x394: JUMPI v391(0x3a8), v390

    Begin block 0x395
    prev=[0x38d], succ=[0xa343]
    =================================
    0x395: v395(0x100) = CONST 
    0x39a: v39a = SLOAD v34e(0x0)
    0x39b: v39b = DIV v39a, v395(0x100)
    0x39c: v39c = MUL v39b, v395(0x100)
    0x39e: MSTORE v384, v39c
    0x3a0: v3a0(0x20) = CONST 
    0x3a2: v3a2 = ADD v3a0(0x20), v384
    0x3a4: v3a4(0xa343) = CONST 
    0x3a7: JUMP v3a4(0xa343)

    Begin block 0xa343
    prev=[0x395], succ=[]
    =================================
    0xa34a: RETURNPRIVATE v34darg0, v355, v34darg0

    Begin block 0x3a80x34d
    prev=[0x38d], succ=[0x3b60x34d]
    =================================
    0x3aa0x34d: v34d3aa = ADD v384, v36d
    0x3ad0x34d: v34d3ad(0x0) = CONST 
    0x3af0x34d: MSTORE v34d3ad(0x0), v34e(0x0)
    0x3b00x34d: v34d3b0(0x20) = CONST 
    0x3b20x34d: v34d3b2(0x0) = CONST 
    0x3b40x34d: v34d3b4 = SHA3 v34d3b2(0x0), v34d3b0(0x20)
    0x287e0x34d: v34d287e(0x3b6) = CONST 
    0x289e0x34d: JUMP v34d287e(0x3b6)

    Begin block 0x3b60x34d
    prev=[0x3b60x34d, 0x3a80x34d], succ=[0x3ca0x34d, 0x3b60x34d]
    =================================
    0x3b60x34d_0x0: v3b634d_0 = PHI v384, v34d3c2
    0x3b60x34d_0x1: v3b634d_1 = PHI v34d3be, v34d3b4
    0x3b80x34d: v34d3b8 = SLOAD v3b634d_1
    0x3ba0x34d: MSTORE v3b634d_0, v34d3b8
    0x3bc0x34d: v34d3bc(0x1) = CONST 
    0x3be0x34d: v34d3be = ADD v34d3bc(0x1), v3b634d_1
    0x3c00x34d: v34d3c0(0x20) = CONST 
    0x3c20x34d: v34d3c2 = ADD v34d3c0(0x20), v3b634d_0
    0x3c50x34d: v34d3c5 = GT v34d3aa, v34d3c2
    0x3c60x34d: v34d3c6(0x3b6) = CONST 
    0x3c90x34d: JUMPI v34d3c6(0x3b6), v34d3c5

    Begin block 0x3ca0x34d
    prev=[0x3b60x34d], succ=[0xa3b80x34d]
    =================================
    0x3cc0x34d: v34d3cc = SUB v34d3c2, v34d3aa
    0x3cd0x34d: v34d3cd(0x1f) = CONST 
    0x3cf0x34d: v34d3cf = AND v34d3cd(0x1f), v34d3cc
    0x3d10x34d: v34d3d1 = ADD v34d3aa, v34d3cf
    0x327e0x34d: v34d327e(0xa3b8) = CONST 
    0x329e0x34d: JUMP v34d327e(0xa3b8)

    Begin block 0xa3b80x34d
    prev=[0x3ca0x34d], succ=[]
    =================================
    0xa3bf0x34d: RETURNPRIVATE v34darg0, v355, v34darg0

    Begin block 0xa31c
    prev=[0x34d], succ=[]
    =================================
    0xa323: RETURNPRIVATE v34darg0, v355, v34darg0

}

function 0x5c1(v5c1arg0, v5c1arg1) private {
    Begin block 0x5c1
    prev=[], succ=[0x5d4, 0x5d8]
    =================================
    0x5c2: v5c2(0x4) = CONST 
    0x5c4: v5c4 = SLOAD v5c2(0x4)
    0x5c5: v5c5(0x1) = CONST 
    0x5c7: v5c7(0xa0) = CONST 
    0x5c9: v5c9(0x2) = CONST 
    0x5cb: v5cb(0x10000000000000000000000000000000000000000) = EXP v5c9(0x2), v5c7(0xa0)
    0x5cc: v5cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cb(0x10000000000000000000000000000000000000000), v5c5(0x1)
    0x5cd: v5cd = AND v5cc(0xffffffffffffffffffffffffffffffffffffffff), v5c4
    0x5ce: v5ce = CALLER 
    0x5cf: v5cf = EQ v5ce, v5cd
    0x5d0: v5d0(0x5d8) = CONST 
    0x5d3: JUMPI v5d0(0x5d8), v5cf

    Begin block 0x5d4
    prev=[0x5c1], succ=[]
    =================================
    0x5d4: v5d4(0x0) = CONST 
    0x5d7: REVERT v5d4(0x0), v5d4(0x0)

    Begin block 0x5d8
    prev=[0x5c1], succ=[0x609, 0x612]
    =================================
    0x5d9: v5d9(0x4) = CONST 
    0x5db: v5db = SLOAD v5d9(0x4)
    0x5dc: v5dc(0x40) = CONST 
    0x5de: v5de = MLOAD v5dc(0x40)
    0x5df: v5df(0x1) = CONST 
    0x5e1: v5e1(0xa0) = CONST 
    0x5e3: v5e3(0x2) = CONST 
    0x5e5: v5e5(0x10000000000000000000000000000000000000000) = EXP v5e3(0x2), v5e1(0xa0)
    0x5e6: v5e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e5(0x10000000000000000000000000000000000000000), v5df(0x1)
    0x5e9: v5e9 = AND v5db, v5e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ec: v5ec = ISZERO v5c1arg0
    0x5ed: v5ed(0x8fc) = CONST 
    0x5f0: v5f0 = MUL v5ed(0x8fc), v5ec
    0x5f4: v5f4(0x0) = CONST 
    0x5fc: v5fc = CALL v5f0, v5e9, v5c1arg0, v5de, v5f4(0x0), v5de, v5f4(0x0)
    0x602: v602 = ISZERO v5fc
    0x604: v604 = ISZERO v602
    0x605: v605(0x612) = CONST 
    0x608: JUMPI v605(0x612), v604

    Begin block 0x609
    prev=[0x5d8], succ=[]
    =================================
    0x609: v609 = RETURNDATASIZE 
    0x60a: v60a(0x0) = CONST 
    0x60d: RETURNDATACOPY v60a(0x0), v60a(0x0), v609
    0x60e: v60e = RETURNDATASIZE 
    0x60f: v60f(0x0) = CONST 
    0x611: REVERT v60f(0x0), v60e

    Begin block 0x612
    prev=[0x5d8], succ=[]
    =================================
    0x615: RETURNPRIVATE v5c1arg1

}

function 0x792(v792arg0) private {
    Begin block 0x792
    prev=[], succ=[0x7d1, 0xa36a]
    =================================
    0x793: v793(0x1) = CONST 
    0x796: v796 = SLOAD v793(0x1)
    0x797: v797(0x40) = CONST 
    0x79a: v79a = MLOAD v797(0x40)
    0x79b: v79b(0x20) = CONST 
    0x79d: v79d(0x2) = CONST 
    0x7a1: v7a1 = AND v793(0x1), v796
    0x7a2: v7a2 = ISZERO v7a1
    0x7a3: v7a3(0x100) = CONST 
    0x7a6: v7a6 = MUL v7a3(0x100), v7a2
    0x7a7: v7a7(0x0) = CONST 
    0x7a9: v7a9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v7a7(0x0)
    0x7aa: v7aa = ADD v7a9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v7a6
    0x7ad: v7ad = AND v796, v7aa
    0x7b1: v7b1 = DIV v7ad, v79d(0x2)
    0x7b2: v7b2(0x1f) = CONST 
    0x7b5: v7b5 = ADD v7b1, v7b2(0x1f)
    0x7b8: v7b8 = DIV v7b5, v79b(0x20)
    0x7ba: v7ba = MUL v79b(0x20), v7b8
    0x7bc: v7bc = ADD v79a, v7ba
    0x7be: v7be = ADD v79b(0x20), v7bc
    0x7c1: MSTORE v797(0x40), v7be
    0x7c4: MSTORE v79a, v7b1
    0x7c8: v7c8 = ADD v79a, v79b(0x20)
    0x7cc: v7cc = ISZERO v7b1
    0x7cd: v7cd(0xa36a) = CONST 
    0x7d0: JUMPI v7cd(0xa36a), v7cc

    Begin block 0x7d1
    prev=[0x792], succ=[0x7d9, 0x3a80x792]
    =================================
    0x7d2: v7d2(0x1f) = CONST 
    0x7d4: v7d4 = LT v7d2(0x1f), v7b1
    0x7d5: v7d5(0x3a8) = CONST 
    0x7d8: JUMPI v7d5(0x3a8), v7d4

    Begin block 0x7d9
    prev=[0x7d1], succ=[0xa391]
    =================================
    0x7d9: v7d9(0x100) = CONST 
    0x7de: v7de = SLOAD v793(0x1)
    0x7df: v7df = DIV v7de, v7d9(0x100)
    0x7e0: v7e0 = MUL v7df, v7d9(0x100)
    0x7e2: MSTORE v7c8, v7e0
    0x7e4: v7e4(0x20) = CONST 
    0x7e6: v7e6 = ADD v7e4(0x20), v7c8
    0x7e8: v7e8(0xa391) = CONST 
    0x7eb: JUMP v7e8(0xa391)

    Begin block 0xa391
    prev=[0x7d9], succ=[]
    =================================
    0xa398: RETURNPRIVATE v792arg0, v79a, v792arg0

    Begin block 0x3a80x792
    prev=[0x7d1], succ=[0x3b60x792]
    =================================
    0x3aa0x792: v7923aa = ADD v7c8, v7b1
    0x3ad0x792: v7923ad(0x0) = CONST 
    0x3af0x792: MSTORE v7923ad(0x0), v793(0x1)
    0x3b00x792: v7923b0(0x20) = CONST 
    0x3b20x792: v7923b2(0x0) = CONST 
    0x3b40x792: v7923b4 = SHA3 v7923b2(0x0), v7923b0(0x20)
    0x287e0x792: v792287e(0x3b6) = CONST 
    0x289e0x792: JUMP v792287e(0x3b6)

    Begin block 0x3b60x792
    prev=[0x3b60x792, 0x3a80x792], succ=[0x3b60x792, 0x3ca0x792]
    =================================
    0x3b60x792_0x0: v3b6792_0 = PHI v7c8, v7923c2
    0x3b60x792_0x1: v3b6792_1 = PHI v7923be, v7923b4
    0x3b80x792: v7923b8 = SLOAD v3b6792_1
    0x3ba0x792: MSTORE v3b6792_0, v7923b8
    0x3bc0x792: v7923bc(0x1) = CONST 
    0x3be0x792: v7923be = ADD v7923bc(0x1), v3b6792_1
    0x3c00x792: v7923c0(0x20) = CONST 
    0x3c20x792: v7923c2 = ADD v7923c0(0x20), v3b6792_0
    0x3c50x792: v7923c5 = GT v7923aa, v7923c2
    0x3c60x792: v7923c6(0x3b6) = CONST 
    0x3c90x792: JUMPI v7923c6(0x3b6), v7923c5

    Begin block 0x3ca0x792
    prev=[0x3b60x792], succ=[0xa3b80x792]
    =================================
    0x3cc0x792: v7923cc = SUB v7923c2, v7923aa
    0x3cd0x792: v7923cd(0x1f) = CONST 
    0x3cf0x792: v7923cf = AND v7923cd(0x1f), v7923cc
    0x3d10x792: v7923d1 = ADD v7923aa, v7923cf
    0x327e0x792: v792327e(0xa3b8) = CONST 
    0x329e0x792: JUMP v792327e(0xa3b8)

    Begin block 0xa3b80x792
    prev=[0x3ca0x792], succ=[]
    =================================
    0xa3bf0x792: RETURNPRIVATE v792arg0, v79a, v792arg0

    Begin block 0xa36a
    prev=[0x792], succ=[]
    =================================
    0xa371: RETURNPRIVATE v792arg0, v79a, v792arg0

}

function fallback()() public {
    Begin block 0x795c
    prev=[], succ=[]
    =================================
    0x795d: STOP 

}

function 0x9d9(v9d9arg0, v9d9arg1, v9d9arg2) private {
    Begin block 0x9d9
    prev=[], succ=[0x9e7]
    =================================
    0x9da: v9da(0x0) = CONST 
    0x9dc: v9dc(0x9e7) = CONST 
    0x9e1: v9e1 = GT v9d9arg0, v9d9arg1
    0x9e2: v9e2 = ISZERO v9e1
    0x9e3: v9e3(0xa11) = CONST 
    0x9e6: CALLPRIVATE v9e3(0xa11), v9e2, v9dc(0x9e7)

    Begin block 0x9e7
    prev=[0x9d9], succ=[]
    =================================
    0x9ea: v9ea = SUB v9d9arg1, v9d9arg0
    0x9ec: RETURNPRIVATE v9d9arg2, v9ea

}

function 0x9ed(v9edarg0, v9edarg1, v9edarg2) private {
    Begin block 0x9ed
    prev=[], succ=[0xa00, 0xa05]
    =================================
    0x9ee: v9ee(0x0) = CONST 
    0x9f2: v9f2 = ADD v9edarg0, v9edarg1
    0x9f3: v9f3(0xa0a) = CONST 
    0x9f8: v9f8 = LT v9f2, v9edarg1
    0x9fa: v9fa = ISZERO v9f8
    0x9fc: v9fc(0xa05) = CONST 
    0x9ff: JUMPI v9fc(0xa05), v9f8

    Begin block 0xa00
    prev=[0x9ed], succ=[0xa05]
    =================================
    0xa03: va03 = LT v9f2, v9edarg0
    0xa04: va04 = ISZERO va03
    0x3c7e: v3c7e(0xa05) = CONST 
    0x3c9e: JUMP v3c7e(0xa05)

    Begin block 0xa05
    prev=[0x9ed, 0xa00], succ=[0xa110x9ed]
    =================================
    0xa06: va06(0xa11) = CONST 
    0xa09: JUMP va06(0xa11)

    Begin block 0xa110x9ed
    prev=[0xa05], succ=[0xa190x9ed, 0xa1d0x9ed]
    =================================
    0xa110x9ed_0x0: va119ed_0 = PHI v9fa, va04
    0xa130x9ed: v9eda13 = ISZERO va119ed_0
    0xa140x9ed: v9eda14 = ISZERO v9eda13
    0xa150x9ed: v9eda15(0xa1d) = CONST 
    0xa180x9ed: JUMPI v9eda15(0xa1d), v9eda14

    Begin block 0xa190x9ed
    prev=[0xa110x9ed], succ=[]
    =================================
    0xa190x9ed: v9eda19(0x0) = CONST 
    0xa1c0x9ed: REVERT v9eda19(0x0), v9eda19(0x0)

    Begin block 0xa1d0x9ed
    prev=[0xa110x9ed], succ=[0xa0a]
    =================================
    0xa1f0x9ed: JUMP v9f3(0xa0a)

    Begin block 0xa0a
    prev=[0xa1d0x9ed], succ=[]
    =================================
    0xa10: RETURNPRIVATE v9edarg2, v9f2

}

function 0xa11(va11arg0, va11arg1) private {
    Begin block 0xa11
    prev=[], succ=[0xa1d0xa11, 0xa190xa11]
    =================================
    0xa13: va13 = ISZERO va11arg0
    0xa14: va14 = ISZERO va13
    0xa15: va15(0xa1d) = CONST 
    0xa18: JUMPI va15(0xa1d), va14

    Begin block 0xa1d0xa11
    prev=[0xa11], succ=[]
    =================================
    0xa1f0xa11: RETURNPRIVATE va11arg1

    Begin block 0xa190xa11
    prev=[0xa11], succ=[]
    =================================
    0xa190xa11: va11a19(0x0) = CONST 
    0xa1c0xa11: REVERT va11a19(0x0), va11a19(0x0)

}

function name()() public {
    Begin block 0xdc
    prev=[], succ=[0xe4, 0xe8]
    =================================
    0xdd: vdd = CALLVALUE 
    0xdf: vdf = ISZERO vdd
    0xe0: ve0(0xe8) = CONST 
    0xe3: JUMPI ve0(0xe8), vdf

    Begin block 0xe4
    prev=[0xdc], succ=[]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe7: REVERT ve4(0x0), ve4(0x0)

    Begin block 0xe8
    prev=[0xdc], succ=[0x797d]
    =================================
    0xea: vea(0x797d) = CONST 
    0xed: ved(0x34d) = CONST 
    0xf0: vf0_0, vf0_1 = CALLPRIVATE ved(0x34d), vea(0x797d)

    Begin block 0x797d
    prev=[0xe8], succ=[0x1130xdc]
    =================================
    0x797e: v797e(0x40) = CONST 
    0x7981: v7981 = MLOAD v797e(0x40)
    0x7982: v7982(0x20) = CONST 
    0x7986: MSTORE v7981, v7982(0x20)
    0x7988: v7988 = MLOAD vf0_0
    0x798b: v798b = ADD v7981, v7982(0x20)
    0x798c: MSTORE v798b, v7988
    0x798e: v798e = MLOAD vf0_0
    0x7995: v7995 = ADD v7981, v797e(0x40)
    0x7998: v7998 = ADD vf0_0, v7982(0x20)
    0x799d: v799d(0x0) = CONST 
    0x8d0a: v8d0a(0x113) = CONST 
    0x8d2a: JUMP v8d0a(0x113)

    Begin block 0x1130xdc
    prev=[0x797d, 0x11c0xdc], succ=[0x12b0xdc, 0x11c0xdc]
    =================================
    0x1130xdc_0x0: v113dc_0 = PHI v799d(0x0), vdc126
    0x1160xdc: vdc116 = LT v113dc_0, v798e
    0x1170xdc: vdc117 = ISZERO vdc116
    0x1180xdc: vdc118(0x12b) = CONST 
    0x11b0xdc: JUMPI vdc118(0x12b), vdc117

    Begin block 0x12b0xdc
    prev=[0x1130xdc], succ=[0x13f0xdc, 0x1580xdc]
    =================================
    0x1340xdc: vdc134 = ADD v798e, v7995
    0x1360xdc: vdc136(0x1f) = CONST 
    0x1380xdc: vdc138 = AND vdc136(0x1f), v798e
    0x13a0xdc: vdc13a = ISZERO vdc138
    0x13b0xdc: vdc13b(0x158) = CONST 
    0x13e0xdc: JUMPI vdc13b(0x158), vdc13a

    Begin block 0x13f0xdc
    prev=[0x12b0xdc], succ=[0x1580xdc]
    =================================
    0x1410xdc: vdc141 = SUB vdc134, vdc138
    0x1430xdc: vdc143 = MLOAD vdc141
    0x1440xdc: vdc144(0x1) = CONST 
    0x1470xdc: vdc147(0x20) = CONST 
    0x1490xdc: vdc149 = SUB vdc147(0x20), vdc138
    0x14a0xdc: vdc14a(0x100) = CONST 
    0x14d0xdc: vdc14d = EXP vdc14a(0x100), vdc149
    0x14e0xdc: vdc14e = SUB vdc14d, vdc144(0x1)
    0x14f0xdc: vdc14f = NOT vdc14e
    0x1500xdc: vdc150 = AND vdc14f, vdc143
    0x1520xdc: MSTORE vdc141, vdc150
    0x1530xdc: vdc153(0x20) = CONST 
    0x1550xdc: vdc155 = ADD vdc153(0x20), vdc141
    0x1e7e0xdc: vdc1e7e(0x158) = CONST 
    0x1e9e0xdc: JUMP vdc1e7e(0x158)

    Begin block 0x1580xdc
    prev=[0x12b0xdc, 0x13f0xdc], succ=[]
    =================================
    0x1580xdc_0x1: v158dc_1 = PHI vdc155, vdc134
    0x15e0xdc: vdc15e(0x40) = CONST 
    0x1600xdc: vdc160 = MLOAD vdc15e(0x40)
    0x1630xdc: vdc163 = SUB v158dc_1, vdc160
    0x1650xdc: RETURN vdc160, vdc163

    Begin block 0x11c0xdc
    prev=[0x1130xdc], succ=[0x1130xdc]
    =================================
    0x11c0xdc_0x0: v11cdc_0 = PHI v799d(0x0), vdc126
    0x11e0xdc: vdc11e = ADD v11cdc_0, v7998
    0x11f0xdc: vdc11f = MLOAD vdc11e
    0x1220xdc: vdc122 = ADD v11cdc_0, v7995
    0x1230xdc: MSTORE vdc122, vdc11f
    0x1240xdc: vdc124(0x20) = CONST 
    0x1260xdc: vdc126 = ADD vdc124(0x20), v11cdc_0
    0x1270xdc: vdc127(0x113) = CONST 
    0x12a0xdc: JUMP vdc127(0x113)

}

