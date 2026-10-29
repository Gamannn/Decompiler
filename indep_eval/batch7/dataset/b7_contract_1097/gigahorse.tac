// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1097
// Public functions (17):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   mintToken(address,uint256)  [0x79c65068]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (3):
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   mintToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2ee4e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1544e: v1544e(0x2ee4e) = CONST 
    0x1546e: JUMPI v1544e(0x2ee4e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1fe4e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x15e4e: v15e4e(0x1fe4e) = CONST 
    0x15e6e: JUMPI v15e4e(0x1fe4e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2084e]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x1684e: v1684e(0x2084e) = CONST 
    0x1686e: JUMPI v1684e(0x2084e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2124e]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1724e: v1724e(0x2124e) = CONST 
    0x1726e: JUMPI v1724e(0x2124e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x21c4e]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x17c4e: v17c4e(0x21c4e) = CONST 
    0x17c6e: JUMPI v17c4e(0x21c4e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2264e]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x1864e: v1864e(0x2264e) = CONST 
    0x1866e: JUMPI v1864e(0x2264e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2304e]
    =================================
    0x6d: v6d(0x42966c68) = CONST 
    0x72: v72 = EQ v6d(0x42966c68), v34
    0x1904e: v1904e(0x2304e) = CONST 
    0x1906e: JUMPI v1904e(0x2304e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x23a4e]
    =================================
    0x78: v78(0x70a08231) = CONST 
    0x7d: v7d = EQ v78(0x70a08231), v34
    0x19a4e: v19a4e(0x23a4e) = CONST 
    0x19a6e: JUMPI v19a4e(0x23a4e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2444e]
    =================================
    0x83: v83(0x79c65068) = CONST 
    0x88: v88 = EQ v83(0x79c65068), v34
    0x1a44e: v1a44e(0x2444e) = CONST 
    0x1a46e: JUMPI v1a44e(0x2444e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x24e4e]
    =================================
    0x8e: v8e(0x8da5cb5b) = CONST 
    0x93: v93 = EQ v8e(0x8da5cb5b), v34
    0x1ae4e: v1ae4e(0x24e4e) = CONST 
    0x1ae6e: JUMPI v1ae4e(0x24e4e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2584e]
    =================================
    0x99: v99(0x95d89b41) = CONST 
    0x9e: v9e = EQ v99(0x95d89b41), v34
    0x1b84e: v1b84e(0x2584e) = CONST 
    0x1b86e: JUMPI v1b84e(0x2584e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2624e]
    =================================
    0xa4: va4(0xa9059cbb) = CONST 
    0xa9: va9 = EQ va4(0xa9059cbb), v34
    0x1c24e: v1c24e(0x2624e) = CONST 
    0x1c26e: JUMPI v1c24e(0x2624e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x26c4e]
    =================================
    0xaf: vaf(0xb414d4b6) = CONST 
    0xb4: vb4 = EQ vaf(0xb414d4b6), v34
    0x1cc4e: v1cc4e(0x26c4e) = CONST 
    0x1cc6e: JUMPI v1cc4e(0x26c4e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2764e]
    =================================
    0xba: vba(0xdc39d06d) = CONST 
    0xbf: vbf = EQ vba(0xdc39d06d), v34
    0x1d64e: v1d64e(0x2764e) = CONST 
    0x1d66e: JUMPI v1d64e(0x2764e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2804e]
    =================================
    0xc5: vc5(0xdd62ed3e) = CONST 
    0xca: vca = EQ vc5(0xdd62ed3e), v34
    0x1e04e: v1e04e(0x2804e) = CONST 
    0x1e06e: JUMPI v1e04e(0x2804e), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x28a4e]
    =================================
    0xd0: vd0(0xe724529c) = CONST 
    0xd5: vd5 = EQ vd0(0xe724529c), v34
    0x1ea4e: v1ea4e(0x28a4e) = CONST 
    0x1ea6e: JUMPI v1ea4e(0x28a4e), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2944e]
    =================================
    0xdb: vdb(0xf2fde38b) = CONST 
    0xe0: ve0 = EQ vdb(0xf2fde38b), v34
    0x1f44e: v1f44e(0x2944e) = CONST 
    0x1f46e: JUMPI v1f44e(0x2944e), ve0

    Begin block 0xe5
    prev=[0xda], succ=[]
    =================================
    0xe6: STOP 

    Begin block 0x2944e
    prev=[0xda], succ=[]
    =================================
    0x2946e: v2946e(0x34c) = CONST 
    0x2948e: CALLPRIVATE v2946e(0x34c)

    Begin block 0x28a4e
    prev=[0xcf], succ=[]
    =================================
    0x28a6e: v28a6e(0x328) = CONST 
    0x28a8e: CALLPRIVATE v28a6e(0x328)

    Begin block 0x2804e
    prev=[0xc4], succ=[]
    =================================
    0x2806e: v2806e(0x303) = CONST 
    0x2808e: CALLPRIVATE v2806e(0x303)

    Begin block 0x2764e
    prev=[0xb9], succ=[]
    =================================
    0x2766e: v2766e(0x2e1) = CONST 
    0x2768e: CALLPRIVATE v2766e(0x2e1)

    Begin block 0x26c4e
    prev=[0xae], succ=[]
    =================================
    0x26c6e: v26c6e(0x2c2) = CONST 
    0x26c8e: CALLPRIVATE v26c6e(0x2c2)

    Begin block 0x2624e
    prev=[0xa3], succ=[]
    =================================
    0x2626e: v2626e(0x2a0) = CONST 
    0x2628e: CALLPRIVATE v2626e(0x2a0)

    Begin block 0x2584e
    prev=[0x98], succ=[]
    =================================
    0x2586e: v2586e(0x28d) = CONST 
    0x2588e: CALLPRIVATE v2586e(0x28d)

    Begin block 0x24e4e
    prev=[0x8d], succ=[]
    =================================
    0x24e6e: v24e6e(0x25e) = CONST 
    0x24e8e: CALLPRIVATE v24e6e(0x25e)

    Begin block 0x2444e
    prev=[0x82], succ=[]
    =================================
    0x2446e: v2446e(0x23c) = CONST 
    0x2448e: CALLPRIVATE v2446e(0x23c)

    Begin block 0x23a4e
    prev=[0x77], succ=[]
    =================================
    0x23a6e: v23a6e(0x21d) = CONST 
    0x23a8e: CALLPRIVATE v23a6e(0x21d)

    Begin block 0x2304e
    prev=[0x6c], succ=[]
    =================================
    0x2306e: v2306e(0x207) = CONST 
    0x2308e: CALLPRIVATE v2306e(0x207)

    Begin block 0x2264e
    prev=[0x61], succ=[]
    =================================
    0x2266e: v2266e(0x1f4) = CONST 
    0x2268e: CALLPRIVATE v2266e(0x1f4)

    Begin block 0x21c4e
    prev=[0x56], succ=[]
    =================================
    0x21c6e: v21c6e(0x1cc) = CONST 
    0x21c8e: CALLPRIVATE v21c6e(0x1cc)

    Begin block 0x2124e
    prev=[0x4b], succ=[]
    =================================
    0x2126e: v2126e(0x1a7) = CONST 
    0x2128e: CALLPRIVATE v2126e(0x1a7)

    Begin block 0x2084e
    prev=[0x40], succ=[]
    =================================
    0x2086e: v2086e(0x171) = CONST 
    0x2088e: CALLPRIVATE v2086e(0x171)

    Begin block 0x1fe4e
    prev=[0xd], succ=[]
    =================================
    0x1fe6e: v1fe6e(0xe7) = CONST 
    0x1fe8e: CALLPRIVATE v1fe6e(0xe7)

    Begin block 0x2ee4e
    prev=[0x0], succ=[]
    =================================
    0x2ee6e: v2ee6e(0x7c56) = CONST 
    0x2ee8e: CALLPRIVATE v2ee6e(0x7c56)

}

function approve(address,uint256)() public {
    Begin block 0x171
    prev=[], succ=[0x178, 0x17c]
    =================================
    0x172: v172 = CALLVALUE 
    0x173: v173 = ISZERO v172
    0x174: v174(0x17c) = CONST 
    0x177: JUMPI v174(0x17c), v173

    Begin block 0x178
    prev=[0x171], succ=[]
    =================================
    0x178: v178(0x0) = CONST 
    0x17b: REVERT v178(0x0), v178(0x0)

    Begin block 0x17c
    prev=[0x171], succ=[0x409]
    =================================
    0x17d: v17d(0x91a7) = CONST 
    0x180: v180(0x1) = CONST 
    0x182: v182(0xa0) = CONST 
    0x184: v184(0x2) = CONST 
    0x186: v186(0x10000000000000000000000000000000000000000) = EXP v184(0x2), v182(0xa0)
    0x187: v187(0xffffffffffffffffffffffffffffffffffffffff) = SUB v186(0x10000000000000000000000000000000000000000), v180(0x1)
    0x188: v188(0x4) = CONST 
    0x18a: v18a = CALLDATALOAD v188(0x4)
    0x18b: v18b = AND v18a, v187(0xffffffffffffffffffffffffffffffffffffffff)
    0x18c: v18c(0x24) = CONST 
    0x18e: v18e = CALLDATALOAD v18c(0x24)
    0x18f: v18f(0x409) = CONST 
    0x192: JUMP v18f(0x409)

    Begin block 0x409
    prev=[0x17c], succ=[0x91a7]
    =================================
    0x40a: v40a(0x1) = CONST 
    0x40c: v40c(0xa0) = CONST 
    0x40e: v40e(0x2) = CONST 
    0x410: v410(0x10000000000000000000000000000000000000000) = EXP v40e(0x2), v40c(0xa0)
    0x411: v411(0xffffffffffffffffffffffffffffffffffffffff) = SUB v410(0x10000000000000000000000000000000000000000), v40a(0x1)
    0x412: v412 = CALLER 
    0x414: v414 = AND v411(0xffffffffffffffffffffffffffffffffffffffff), v412
    0x415: v415(0x0) = CONST 
    0x419: MSTORE v415(0x0), v414
    0x41a: v41a(0x3) = CONST 
    0x41c: v41c(0x20) = CONST 
    0x420: MSTORE v41c(0x20), v41a(0x3)
    0x421: v421(0x40) = CONST 
    0x425: v425 = SHA3 v415(0x0), v421(0x40)
    0x428: v428 = AND v18b, v411(0xffffffffffffffffffffffffffffffffffffffff)
    0x42b: MSTORE v415(0x0), v428
    0x42f: MSTORE v41c(0x20), v425
    0x432: v432 = SHA3 v415(0x0), v421(0x40)
    0x435: SSTORE v432, v18e
    0x43a: v43a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x45e: v45e = MLOAD v421(0x40)
    0x461: MSTORE v45e, v18e
    0x462: v462(0x20) = CONST 
    0x464: v464 = ADD v462(0x20), v45e
    0x465: v465(0x40) = CONST 
    0x467: v467 = MLOAD v465(0x40)
    0x46a: v46a = SUB v464, v467
    0x46c: LOG3 v467, v46a, v43a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v414, v428
    0x46e: v46e(0x1) = CONST 
    0x474: JUMP v17d(0x91a7)

    Begin block 0x91a7
    prev=[0x409], succ=[]
    =================================
    0x91a8: v91a8(0x40) = CONST 
    0x91aa: v91aa = MLOAD v91a8(0x40)
    0x91ac: v91ac = ISZERO v46e(0x1)
    0x91ad: v91ad = ISZERO v91ac
    0x91af: MSTORE v91aa, v91ad
    0x91b0: v91b0(0x20) = CONST 
    0x91b2: v91b2 = ADD v91b0(0x20), v91aa
    0x91b3: v91b3(0x40) = CONST 
    0x91b5: v91b5 = MLOAD v91b3(0x40)
    0x91b8: v91b8 = SUB v91b2, v91b5
    0x91ba: RETURN v91b5, v91b8

}

function totalSupply()() public {
    Begin block 0x1a7
    prev=[], succ=[0x1ae, 0x1b2]
    =================================
    0x1a8: v1a8 = CALLVALUE 
    0x1a9: v1a9 = ISZERO v1a8
    0x1aa: v1aa(0x1b2) = CONST 
    0x1ad: JUMPI v1aa(0x1b2), v1a9

    Begin block 0x1ae
    prev=[0x1a7], succ=[]
    =================================
    0x1ae: v1ae(0x0) = CONST 
    0x1b1: REVERT v1ae(0x0), v1ae(0x0)

    Begin block 0x1b2
    prev=[0x1a7], succ=[0x475]
    =================================
    0x1b3: v1b3(0x91da) = CONST 
    0x1b6: v1b6(0x475) = CONST 
    0x1b9: JUMP v1b6(0x475)

    Begin block 0x475
    prev=[0x1b2], succ=[0x91da]
    =================================
    0x476: v476(0x8) = CONST 
    0x478: v478 = SLOAD v476(0x8)
    0x47a: JUMP v1b3(0x91da)

    Begin block 0x91da
    prev=[0x475], succ=[]
    =================================
    0x91db: v91db(0x40) = CONST 
    0x91dd: v91dd = MLOAD v91db(0x40)
    0x91e0: MSTORE v91dd, v478
    0x91e1: v91e1(0x20) = CONST 
    0x91e3: v91e3 = ADD v91e1(0x20), v91dd
    0x91e4: v91e4(0x40) = CONST 
    0x91e6: v91e6 = MLOAD v91e4(0x40)
    0x91e9: v91e9 = SUB v91e3, v91e6
    0x91eb: RETURN v91e6, v91e9

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1cc
    prev=[], succ=[0x1d3, 0x1d7]
    =================================
    0x1cd: v1cd = CALLVALUE 
    0x1ce: v1ce = ISZERO v1cd
    0x1cf: v1cf(0x1d7) = CONST 
    0x1d2: JUMPI v1cf(0x1d7), v1ce

    Begin block 0x1d3
    prev=[0x1cc], succ=[]
    =================================
    0x1d3: v1d3(0x0) = CONST 
    0x1d6: REVERT v1d3(0x0), v1d3(0x0)

    Begin block 0x1d7
    prev=[0x1cc], succ=[0x47b]
    =================================
    0x1d8: v1d8(0x920b) = CONST 
    0x1db: v1db(0x1) = CONST 
    0x1dd: v1dd(0xa0) = CONST 
    0x1df: v1df(0x2) = CONST 
    0x1e1: v1e1(0x10000000000000000000000000000000000000000) = EXP v1df(0x2), v1dd(0xa0)
    0x1e2: v1e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e1(0x10000000000000000000000000000000000000000), v1db(0x1)
    0x1e3: v1e3(0x4) = CONST 
    0x1e5: v1e5 = CALLDATALOAD v1e3(0x4)
    0x1e7: v1e7 = AND v1e2(0xffffffffffffffffffffffffffffffffffffffff), v1e5
    0x1e9: v1e9(0x24) = CONST 
    0x1eb: v1eb = CALLDATALOAD v1e9(0x24)
    0x1ec: v1ec = AND v1eb, v1e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ed: v1ed(0x44) = CONST 
    0x1ef: v1ef = CALLDATALOAD v1ed(0x44)
    0x1f0: v1f0(0x47b) = CONST 
    0x1f3: JUMP v1f0(0x47b)

    Begin block 0x47b
    prev=[0x1d7], succ=[0x4bc]
    =================================
    0x47c: v47c(0x1) = CONST 
    0x47e: v47e(0xa0) = CONST 
    0x480: v480(0x2) = CONST 
    0x482: v482(0x10000000000000000000000000000000000000000) = EXP v480(0x2), v47e(0xa0)
    0x483: v483(0xffffffffffffffffffffffffffffffffffffffff) = SUB v482(0x10000000000000000000000000000000000000000), v47c(0x1)
    0x486: v486 = AND v1e7, v483(0xffffffffffffffffffffffffffffffffffffffff)
    0x487: v487(0x0) = CONST 
    0x48b: MSTORE v487(0x0), v486
    0x48c: v48c(0x3) = CONST 
    0x48e: v48e(0x20) = CONST 
    0x492: MSTORE v48e(0x20), v48c(0x3)
    0x493: v493(0x40) = CONST 
    0x497: v497 = SHA3 v487(0x0), v493(0x40)
    0x498: v498 = CALLER 
    0x49a: v49a = AND v483(0xffffffffffffffffffffffffffffffffffffffff), v498
    0x49c: MSTORE v487(0x0), v49a
    0x49e: MSTORE v48e(0x20), v497
    0x4a1: v4a1 = SHA3 v487(0x0), v493(0x40)
    0x4a2: v4a2 = SLOAD v4a1
    0x4a5: v4a5 = AND v1ec, v483(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a7: MSTORE v487(0x0), v4a5
    0x4a8: v4a8(0x2) = CONST 
    0x4ac: MSTORE v48e(0x20), v4a8(0x2)
    0x4ae: v4ae = SHA3 v487(0x0), v493(0x40)
    0x4af: v4af = SLOAD v4ae
    0x4b3: v4b3(0x4bc) = CONST 
    0x4b8: v4b8(0xa0b) = CONST 
    0x4bb: v4bb_0 = CALLPRIVATE v4b8(0xa0b), v1ef, v4af, v4b3(0x4bc)

    Begin block 0x4bc
    prev=[0x47b], succ=[0x4eb]
    =================================
    0x4bd: v4bd(0x1) = CONST 
    0x4bf: v4bf(0xa0) = CONST 
    0x4c1: v4c1(0x2) = CONST 
    0x4c3: v4c3(0x10000000000000000000000000000000000000000) = EXP v4c1(0x2), v4bf(0xa0)
    0x4c4: v4c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c3(0x10000000000000000000000000000000000000000), v4bd(0x1)
    0x4c7: v4c7 = AND v1ec, v4c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c8: v4c8(0x0) = CONST 
    0x4cc: MSTORE v4c8(0x0), v4c7
    0x4cd: v4cd(0x2) = CONST 
    0x4cf: v4cf(0x20) = CONST 
    0x4d1: MSTORE v4cf(0x20), v4cd(0x2)
    0x4d2: v4d2(0x40) = CONST 
    0x4d6: v4d6 = SHA3 v4c8(0x0), v4d2(0x40)
    0x4da: SSTORE v4d6, v4bb_0
    0x4dd: v4dd = AND v1e7, v4c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x4df: MSTORE v4c8(0x0), v4dd
    0x4e0: v4e0 = SHA3 v4c8(0x0), v4d2(0x40)
    0x4e1: v4e1 = SLOAD v4e0
    0x4e2: v4e2(0x4eb) = CONST 
    0x4e7: v4e7(0xa2f) = CONST 
    0x4ea: v4ea_0 = CALLPRIVATE v4e7(0xa2f), v1ef, v4e1, v4e2(0x4eb)

    Begin block 0x4eb
    prev=[0x4bc], succ=[0x50e]
    =================================
    0x4ec: v4ec(0x1) = CONST 
    0x4ee: v4ee(0xa0) = CONST 
    0x4f0: v4f0(0x2) = CONST 
    0x4f2: v4f2(0x10000000000000000000000000000000000000000) = EXP v4f0(0x2), v4ee(0xa0)
    0x4f3: v4f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f2(0x10000000000000000000000000000000000000000), v4ec(0x1)
    0x4f5: v4f5 = AND v1e7, v4f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f6: v4f6(0x0) = CONST 
    0x4fa: MSTORE v4f6(0x0), v4f5
    0x4fb: v4fb(0x2) = CONST 
    0x4fd: v4fd(0x20) = CONST 
    0x4ff: MSTORE v4fd(0x20), v4fb(0x2)
    0x500: v500(0x40) = CONST 
    0x503: v503 = SHA3 v4f6(0x0), v500(0x40)
    0x504: SSTORE v503, v4ea_0
    0x505: v505(0x50e) = CONST 
    0x50a: v50a(0xa2f) = CONST 
    0x50d: v50d_0 = CALLPRIVATE v50a(0xa2f), v1ef, v4a2, v505(0x50e)

    Begin block 0x50e
    prev=[0x4eb], succ=[0x920b]
    =================================
    0x50f: v50f(0x1) = CONST 
    0x511: v511(0xa0) = CONST 
    0x513: v513(0x2) = CONST 
    0x515: v515(0x10000000000000000000000000000000000000000) = EXP v513(0x2), v511(0xa0)
    0x516: v516(0xffffffffffffffffffffffffffffffffffffffff) = SUB v515(0x10000000000000000000000000000000000000000), v50f(0x1)
    0x519: v519 = AND v1e7, v516(0xffffffffffffffffffffffffffffffffffffffff)
    0x51a: v51a(0x0) = CONST 
    0x51e: MSTORE v51a(0x0), v519
    0x51f: v51f(0x3) = CONST 
    0x521: v521(0x20) = CONST 
    0x525: MSTORE v521(0x20), v51f(0x3)
    0x526: v526(0x40) = CONST 
    0x52a: v52a = SHA3 v51a(0x0), v526(0x40)
    0x52b: v52b = CALLER 
    0x52d: v52d = AND v516(0xffffffffffffffffffffffffffffffffffffffff), v52b
    0x52f: MSTORE v51a(0x0), v52d
    0x532: MSTORE v521(0x20), v52a
    0x536: v536 = SHA3 v51a(0x0), v526(0x40)
    0x53a: SSTORE v536, v50d_0
    0x53d: v53d = AND v1ec, v516(0xffffffffffffffffffffffffffffffffffffffff)
    0x53f: v53f(0x0) = CONST 
    0x542: v542 = MLOAD v53f(0x0)
    0x543: v543(0x20) = CONST 
    0x545: v545(0xaa7) = CONST 
    0x54d: MSTORE v53f(0x0), v542
    0x551: v551 = MLOAD v526(0x40)
    0x554: MSTORE v551, v1ef
    0x555: v555(0x20) = CONST 
    0x557: v557 = ADD v555(0x20), v551
    0x558: v558(0x40) = CONST 
    0x55a: v55a = MLOAD v558(0x40)
    0x55d: v55d = SUB v557, v55a
    0x55f: LOG3 v55a, v55d, v2a86e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v519, v53d
    0x561: v561(0x1) = CONST 
    0x569: JUMP v1d8(0x920b)
    0x2a86e: v2a86e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x920b
    prev=[0x50e], succ=[]
    =================================
    0x920c: v920c(0x40) = CONST 
    0x920e: v920e = MLOAD v920c(0x40)
    0x9210: v9210 = ISZERO v561(0x1)
    0x9211: v9211 = ISZERO v9210
    0x9213: MSTORE v920e, v9211
    0x9214: v9214(0x20) = CONST 
    0x9216: v9216 = ADD v9214(0x20), v920e
    0x9217: v9217(0x40) = CONST 
    0x9219: v9219 = MLOAD v9217(0x40)
    0x921c: v921c = SUB v9216, v9219
    0x921e: RETURN v9219, v921c

}

function decimals()() public {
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
    prev=[0x1f4], succ=[0x56a]
    =================================
    0x200: v200(0x923e) = CONST 
    0x203: v203(0x56a) = CONST 
    0x206: JUMP v203(0x56a)

    Begin block 0x56a
    prev=[0x1ff], succ=[0x923e]
    =================================
    0x56b: v56b(0x7) = CONST 
    0x56d: v56d = SLOAD v56b(0x7)
    0x56f: JUMP v200(0x923e)

    Begin block 0x923e
    prev=[0x56a], succ=[]
    =================================
    0x923f: v923f(0x40) = CONST 
    0x9241: v9241 = MLOAD v923f(0x40)
    0x9244: MSTORE v9241, v56d
    0x9245: v9245(0x20) = CONST 
    0x9247: v9247 = ADD v9245(0x20), v9241
    0x9248: v9248(0x40) = CONST 
    0x924a: v924a = MLOAD v9248(0x40)
    0x924d: v924d = SUB v9247, v924a
    0x924f: RETURN v924a, v924d

}

function burn(uint256)() public {
    Begin block 0x207
    prev=[], succ=[0x20e, 0x212]
    =================================
    0x208: v208 = CALLVALUE 
    0x209: v209 = ISZERO v208
    0x20a: v20a(0x212) = CONST 
    0x20d: JUMPI v20a(0x212), v209

    Begin block 0x20e
    prev=[0x207], succ=[]
    =================================
    0x20e: v20e(0x0) = CONST 
    0x211: REVERT v20e(0x0), v20e(0x0)

    Begin block 0x212
    prev=[0x207], succ=[0x570]
    =================================
    0x213: v213(0x926f) = CONST 
    0x216: v216(0x4) = CONST 
    0x218: v218 = CALLDATALOAD v216(0x4)
    0x219: v219(0x570) = CONST 
    0x21c: JUMP v219(0x570)

    Begin block 0x570
    prev=[0x212], succ=[0x593]
    =================================
    0x571: v571(0x1) = CONST 
    0x573: v573(0xa0) = CONST 
    0x575: v575(0x2) = CONST 
    0x577: v577(0x10000000000000000000000000000000000000000) = EXP v575(0x2), v573(0xa0)
    0x578: v578(0xffffffffffffffffffffffffffffffffffffffff) = SUB v577(0x10000000000000000000000000000000000000000), v571(0x1)
    0x579: v579 = CALLER 
    0x57a: v57a = AND v579, v578(0xffffffffffffffffffffffffffffffffffffffff)
    0x57b: v57b(0x0) = CONST 
    0x57f: MSTORE v57b(0x0), v57a
    0x580: v580(0x2) = CONST 
    0x582: v582(0x20) = CONST 
    0x584: MSTORE v582(0x20), v580(0x2)
    0x585: v585(0x40) = CONST 
    0x588: v588 = SHA3 v57b(0x0), v585(0x40)
    0x589: v589 = SLOAD v588
    0x58a: v58a(0x593) = CONST 
    0x58f: v58f(0xa2f) = CONST 
    0x592: v592_0 = CALLPRIVATE v58f(0xa2f), v218, v589, v58a(0x593)

    Begin block 0x593
    prev=[0x570], succ=[0x5b9]
    =================================
    0x594: v594(0x1) = CONST 
    0x596: v596(0xa0) = CONST 
    0x598: v598(0x2) = CONST 
    0x59a: v59a(0x10000000000000000000000000000000000000000) = EXP v598(0x2), v596(0xa0)
    0x59b: v59b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59a(0x10000000000000000000000000000000000000000), v594(0x1)
    0x59c: v59c = CALLER 
    0x59d: v59d = AND v59c, v59b(0xffffffffffffffffffffffffffffffffffffffff)
    0x59e: v59e(0x0) = CONST 
    0x5a2: MSTORE v59e(0x0), v59d
    0x5a3: v5a3(0x2) = CONST 
    0x5a5: v5a5(0x20) = CONST 
    0x5a7: MSTORE v5a5(0x20), v5a3(0x2)
    0x5a8: v5a8(0x40) = CONST 
    0x5ab: v5ab = SHA3 v59e(0x0), v5a8(0x40)
    0x5ac: SSTORE v5ab, v592_0
    0x5ad: v5ad(0x1) = CONST 
    0x5af: v5af = SLOAD v5ad(0x1)
    0x5b0: v5b0(0x5b9) = CONST 
    0x5b5: v5b5(0xa2f) = CONST 
    0x5b8: v5b8_0 = CALLPRIVATE v5b5(0xa2f), v218, v5af, v5b0(0x5b9)

    Begin block 0x5b9
    prev=[0x593], succ=[0x926f]
    =================================
    0x5ba: v5ba(0x1) = CONST 
    0x5bc: SSTORE v5ba(0x1), v5b8_0
    0x5bd: v5bd(0x1) = CONST 
    0x5bf: v5bf(0xa0) = CONST 
    0x5c1: v5c1(0x2) = CONST 
    0x5c3: v5c3(0x10000000000000000000000000000000000000000) = EXP v5c1(0x2), v5bf(0xa0)
    0x5c4: v5c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c3(0x10000000000000000000000000000000000000000), v5bd(0x1)
    0x5c5: v5c5 = CALLER 
    0x5c6: v5c6 = AND v5c5, v5c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c7: v5c7(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x5e9: v5e9(0x40) = CONST 
    0x5eb: v5eb = MLOAD v5e9(0x40)
    0x5ee: MSTORE v5eb, v218
    0x5ef: v5ef(0x20) = CONST 
    0x5f1: v5f1 = ADD v5ef(0x20), v5eb
    0x5f2: v5f2(0x40) = CONST 
    0x5f4: v5f4 = MLOAD v5f2(0x40)
    0x5f7: v5f7 = SUB v5f1, v5f4
    0x5f9: LOG2 v5f4, v5f7, v5c7(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v5c6
    0x5fb: v5fb(0x1) = CONST 
    0x600: JUMP v213(0x926f)

    Begin block 0x926f
    prev=[0x5b9], succ=[]
    =================================
    0x9270: v9270(0x40) = CONST 
    0x9272: v9272 = MLOAD v9270(0x40)
    0x9274: v9274 = ISZERO v5fb(0x1)
    0x9275: v9275 = ISZERO v9274
    0x9277: MSTORE v9272, v9275
    0x9278: v9278(0x20) = CONST 
    0x927a: v927a = ADD v9278(0x20), v9272
    0x927b: v927b(0x40) = CONST 
    0x927d: v927d = MLOAD v927b(0x40)
    0x9280: v9280 = SUB v927a, v927d
    0x9282: RETURN v927d, v9280

}

function balanceOf(address)() public {
    Begin block 0x21d
    prev=[], succ=[0x224, 0x228]
    =================================
    0x21e: v21e = CALLVALUE 
    0x21f: v21f = ISZERO v21e
    0x220: v220(0x228) = CONST 
    0x223: JUMPI v220(0x228), v21f

    Begin block 0x224
    prev=[0x21d], succ=[]
    =================================
    0x224: v224(0x0) = CONST 
    0x227: REVERT v224(0x0), v224(0x0)

    Begin block 0x228
    prev=[0x21d], succ=[0x601]
    =================================
    0x229: v229(0x92a2) = CONST 
    0x22c: v22c(0x1) = CONST 
    0x22e: v22e(0xa0) = CONST 
    0x230: v230(0x2) = CONST 
    0x232: v232(0x10000000000000000000000000000000000000000) = EXP v230(0x2), v22e(0xa0)
    0x233: v233(0xffffffffffffffffffffffffffffffffffffffff) = SUB v232(0x10000000000000000000000000000000000000000), v22c(0x1)
    0x234: v234(0x4) = CONST 
    0x236: v236 = CALLDATALOAD v234(0x4)
    0x237: v237 = AND v236, v233(0xffffffffffffffffffffffffffffffffffffffff)
    0x238: v238(0x601) = CONST 
    0x23b: JUMP v238(0x601)

    Begin block 0x601
    prev=[0x228], succ=[0x92a2]
    =================================
    0x602: v602(0x1) = CONST 
    0x604: v604(0xa0) = CONST 
    0x606: v606(0x2) = CONST 
    0x608: v608(0x10000000000000000000000000000000000000000) = EXP v606(0x2), v604(0xa0)
    0x609: v609(0xffffffffffffffffffffffffffffffffffffffff) = SUB v608(0x10000000000000000000000000000000000000000), v602(0x1)
    0x60a: v60a = AND v609(0xffffffffffffffffffffffffffffffffffffffff), v237
    0x60b: v60b(0x0) = CONST 
    0x60f: MSTORE v60b(0x0), v60a
    0x610: v610(0x2) = CONST 
    0x612: v612(0x20) = CONST 
    0x614: MSTORE v612(0x20), v610(0x2)
    0x615: v615(0x40) = CONST 
    0x618: v618 = SHA3 v60b(0x0), v615(0x40)
    0x619: v619 = SLOAD v618
    0x61b: JUMP v229(0x92a2)

    Begin block 0x92a2
    prev=[0x601], succ=[]
    =================================
    0x92a3: v92a3(0x40) = CONST 
    0x92a5: v92a5 = MLOAD v92a3(0x40)
    0x92a8: MSTORE v92a5, v619
    0x92a9: v92a9(0x20) = CONST 
    0x92ab: v92ab = ADD v92a9(0x20), v92a5
    0x92ac: v92ac(0x40) = CONST 
    0x92ae: v92ae = MLOAD v92ac(0x40)
    0x92b1: v92b1 = SUB v92ab, v92ae
    0x92b3: RETURN v92ae, v92b1

}

function mintToken(address,uint256)() public {
    Begin block 0x23c
    prev=[], succ=[0x243, 0x247]
    =================================
    0x23d: v23d = CALLVALUE 
    0x23e: v23e = ISZERO v23d
    0x23f: v23f(0x247) = CONST 
    0x242: JUMPI v23f(0x247), v23e

    Begin block 0x243
    prev=[0x23c], succ=[]
    =================================
    0x243: v243(0x0) = CONST 
    0x246: REVERT v243(0x0), v243(0x0)

    Begin block 0x247
    prev=[0x23c], succ=[0x61c]
    =================================
    0x248: v248(0x92d3) = CONST 
    0x24b: v24b(0x1) = CONST 
    0x24d: v24d(0xa0) = CONST 
    0x24f: v24f(0x2) = CONST 
    0x251: v251(0x10000000000000000000000000000000000000000) = EXP v24f(0x2), v24d(0xa0)
    0x252: v252(0xffffffffffffffffffffffffffffffffffffffff) = SUB v251(0x10000000000000000000000000000000000000000), v24b(0x1)
    0x253: v253(0x4) = CONST 
    0x255: v255 = CALLDATALOAD v253(0x4)
    0x256: v256 = AND v255, v252(0xffffffffffffffffffffffffffffffffffffffff)
    0x257: v257(0x24) = CONST 
    0x259: v259 = CALLDATALOAD v257(0x24)
    0x25a: v25a(0x61c) = CONST 
    0x25d: JUMP v25a(0x61c)

    Begin block 0x61c
    prev=[0x247], succ=[0x633, 0x637]
    =================================
    0x61d: v61d(0x0) = CONST 
    0x61f: v61f = SLOAD v61d(0x0)
    0x620: v620 = CALLER 
    0x621: v621(0x1) = CONST 
    0x623: v623(0xa0) = CONST 
    0x625: v625(0x2) = CONST 
    0x627: v627(0x10000000000000000000000000000000000000000) = EXP v625(0x2), v623(0xa0)
    0x628: v628(0xffffffffffffffffffffffffffffffffffffffff) = SUB v627(0x10000000000000000000000000000000000000000), v621(0x1)
    0x62b: v62b = AND v628(0xffffffffffffffffffffffffffffffffffffffff), v620
    0x62d: v62d = AND v61f, v628(0xffffffffffffffffffffffffffffffffffffffff)
    0x62e: v62e = EQ v62d, v62b
    0x62f: v62f(0x637) = CONST 
    0x632: JUMPI v62f(0x637), v62e

    Begin block 0x633
    prev=[0x61c], succ=[]
    =================================
    0x633: v633(0x0) = CONST 
    0x636: REVERT v633(0x0), v633(0x0)

    Begin block 0x637
    prev=[0x61c], succ=[0x65a]
    =================================
    0x638: v638(0x1) = CONST 
    0x63a: v63a(0xa0) = CONST 
    0x63c: v63c(0x2) = CONST 
    0x63e: v63e(0x10000000000000000000000000000000000000000) = EXP v63c(0x2), v63a(0xa0)
    0x63f: v63f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63e(0x10000000000000000000000000000000000000000), v638(0x1)
    0x641: v641 = AND v256, v63f(0xffffffffffffffffffffffffffffffffffffffff)
    0x642: v642(0x0) = CONST 
    0x646: MSTORE v642(0x0), v641
    0x647: v647(0x2) = CONST 
    0x649: v649(0x20) = CONST 
    0x64b: MSTORE v649(0x20), v647(0x2)
    0x64c: v64c(0x40) = CONST 
    0x64f: v64f = SHA3 v642(0x0), v64c(0x40)
    0x650: v650 = SLOAD v64f
    0x651: v651(0x65a) = CONST 
    0x656: v656(0xa0b) = CONST 
    0x659: v659_0 = CALLPRIVATE v656(0xa0b), v259, v650, v651(0x65a)

    Begin block 0x65a
    prev=[0x637], succ=[0x680]
    =================================
    0x65b: v65b(0x1) = CONST 
    0x65d: v65d(0xa0) = CONST 
    0x65f: v65f(0x2) = CONST 
    0x661: v661(0x10000000000000000000000000000000000000000) = EXP v65f(0x2), v65d(0xa0)
    0x662: v662(0xffffffffffffffffffffffffffffffffffffffff) = SUB v661(0x10000000000000000000000000000000000000000), v65b(0x1)
    0x664: v664 = AND v256, v662(0xffffffffffffffffffffffffffffffffffffffff)
    0x665: v665(0x0) = CONST 
    0x669: MSTORE v665(0x0), v664
    0x66a: v66a(0x2) = CONST 
    0x66c: v66c(0x20) = CONST 
    0x66e: MSTORE v66c(0x20), v66a(0x2)
    0x66f: v66f(0x40) = CONST 
    0x672: v672 = SHA3 v665(0x0), v66f(0x40)
    0x673: SSTORE v672, v659_0
    0x674: v674(0x8) = CONST 
    0x676: v676 = SLOAD v674(0x8)
    0x677: v677(0x680) = CONST 
    0x67c: v67c(0xa0b) = CONST 
    0x67f: v67f_0 = CALLPRIVATE v67c(0xa0b), v259, v676, v677(0x680)

    Begin block 0x680
    prev=[0x65a], succ=[0x92d3]
    =================================
    0x681: v681(0x8) = CONST 
    0x683: SSTORE v681(0x8), v67f_0
    0x684: v684(0x1) = CONST 
    0x686: v686(0xa0) = CONST 
    0x688: v688(0x2) = CONST 
    0x68a: v68a(0x10000000000000000000000000000000000000000) = EXP v688(0x2), v686(0xa0)
    0x68b: v68b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68a(0x10000000000000000000000000000000000000000), v684(0x1)
    0x68c: v68c = ADDRESS 
    0x68d: v68d = AND v68c, v68b(0xffffffffffffffffffffffffffffffffffffffff)
    0x68e: v68e(0x0) = CONST 
    0x690: v690(0x0) = CONST 
    0x693: v693 = MLOAD v690(0x0)
    0x694: v694(0x20) = CONST 
    0x696: v696(0xaa7) = CONST 
    0x69e: MSTORE v690(0x0), v693
    0x6a0: v6a0(0x40) = CONST 
    0x6a2: v6a2 = MLOAD v6a0(0x40)
    0x6a5: MSTORE v6a2, v259
    0x6a6: v6a6(0x20) = CONST 
    0x6a8: v6a8 = ADD v6a6(0x20), v6a2
    0x6a9: v6a9(0x40) = CONST 
    0x6ab: v6ab = MLOAD v6a9(0x40)
    0x6ae: v6ae = SUB v6a8, v6ab
    0x6b0: LOG3 v6ab, v6ae, v2bc6e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v68e(0x0), v68d
    0x6b2: v6b2(0x1) = CONST 
    0x6b4: v6b4(0xa0) = CONST 
    0x6b6: v6b6(0x2) = CONST 
    0x6b8: v6b8(0x10000000000000000000000000000000000000000) = EXP v6b6(0x2), v6b4(0xa0)
    0x6b9: v6b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b8(0x10000000000000000000000000000000000000000), v6b2(0x1)
    0x6ba: v6ba = AND v6b9(0xffffffffffffffffffffffffffffffffffffffff), v256
    0x6bb: v6bb = ADDRESS 
    0x6bc: v6bc(0x1) = CONST 
    0x6be: v6be(0xa0) = CONST 
    0x6c0: v6c0(0x2) = CONST 
    0x6c2: v6c2(0x10000000000000000000000000000000000000000) = EXP v6c0(0x2), v6be(0xa0)
    0x6c3: v6c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c2(0x10000000000000000000000000000000000000000), v6bc(0x1)
    0x6c4: v6c4 = AND v6c3(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x6c5: v6c5(0x0) = CONST 
    0x6c8: v6c8 = MLOAD v6c5(0x0)
    0x6c9: v6c9(0x20) = CONST 
    0x6cb: v6cb(0xaa7) = CONST 
    0x6d3: MSTORE v6c5(0x0), v6c8
    0x6d5: v6d5(0x40) = CONST 
    0x6d7: v6d7 = MLOAD v6d5(0x40)
    0x6da: MSTORE v6d7, v259
    0x6db: v6db(0x20) = CONST 
    0x6dd: v6dd = ADD v6db(0x20), v6d7
    0x6de: v6de(0x40) = CONST 
    0x6e0: v6e0 = MLOAD v6de(0x40)
    0x6e3: v6e3 = SUB v6dd, v6e0
    0x6e5: LOG3 v6e0, v6e3, v2d06e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v6c4, v6ba
    0x6e8: JUMP v248(0x92d3)
    0x2bc6e: v2bc6e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2d06e: v2d06e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x92d3
    prev=[0x680], succ=[]
    =================================
    0x92d4: STOP 

}

function owner()() public {
    Begin block 0x25e
    prev=[], succ=[0x265, 0x269]
    =================================
    0x25f: v25f = CALLVALUE 
    0x260: v260 = ISZERO v25f
    0x261: v261(0x269) = CONST 
    0x264: JUMPI v261(0x269), v260

    Begin block 0x265
    prev=[0x25e], succ=[]
    =================================
    0x265: v265(0x0) = CONST 
    0x268: REVERT v265(0x0), v265(0x0)

    Begin block 0x269
    prev=[0x25e], succ=[0x6e9]
    =================================
    0x26a: v26a(0x271) = CONST 
    0x26d: v26d(0x6e9) = CONST 
    0x270: JUMP v26d(0x6e9)

    Begin block 0x6e9
    prev=[0x269], succ=[0x271]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ec: v6ec = SLOAD v6ea(0x0)
    0x6ed: v6ed(0x1) = CONST 
    0x6ef: v6ef(0xa0) = CONST 
    0x6f1: v6f1(0x2) = CONST 
    0x6f3: v6f3(0x10000000000000000000000000000000000000000) = EXP v6f1(0x2), v6ef(0xa0)
    0x6f4: v6f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f3(0x10000000000000000000000000000000000000000), v6ed(0x1)
    0x6f5: v6f5 = AND v6f4(0xffffffffffffffffffffffffffffffffffffffff), v6ec
    0x6f7: JUMP v26a(0x271)

    Begin block 0x271
    prev=[0x6e9], succ=[]
    =================================
    0x272: v272(0x40) = CONST 
    0x274: v274 = MLOAD v272(0x40)
    0x275: v275(0x1) = CONST 
    0x277: v277(0xa0) = CONST 
    0x279: v279(0x2) = CONST 
    0x27b: v27b(0x10000000000000000000000000000000000000000) = EXP v279(0x2), v277(0xa0)
    0x27c: v27c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v27b(0x10000000000000000000000000000000000000000), v275(0x1)
    0x27f: v27f = AND v6f5, v27c(0xffffffffffffffffffffffffffffffffffffffff)
    0x281: MSTORE v274, v27f
    0x282: v282(0x20) = CONST 
    0x284: v284 = ADD v282(0x20), v274
    0x285: v285(0x40) = CONST 
    0x287: v287 = MLOAD v285(0x40)
    0x28a: v28a = SUB v284, v287
    0x28c: RETURN v287, v28a

}

function symbol()() public {
    Begin block 0x28d
    prev=[], succ=[0x294, 0x298]
    =================================
    0x28e: v28e = CALLVALUE 
    0x28f: v28f = ISZERO v28e
    0x290: v290(0x298) = CONST 
    0x293: JUMPI v290(0x298), v28f

    Begin block 0x294
    prev=[0x28d], succ=[]
    =================================
    0x294: v294(0x0) = CONST 
    0x297: REVERT v294(0x0), v294(0x0)

    Begin block 0x298
    prev=[0x28d], succ=[0x92f4]
    =================================
    0x299: v299(0x92f4) = CONST 
    0x29c: v29c(0x6f8) = CONST 
    0x29f: v29f_0, v29f_1 = CALLPRIVATE v29c(0x6f8), v299(0x92f4)

    Begin block 0x92f4
    prev=[0x298], succ=[0x11e0x28d]
    =================================
    0x92f5: v92f5(0x40) = CONST 
    0x92f7: v92f7 = MLOAD v92f5(0x40)
    0x92f8: v92f8(0x20) = CONST 
    0x92fc: MSTORE v92f7, v92f8(0x20)
    0x9300: v9300 = ADD v92f7, v92f8(0x20)
    0x9304: v9304 = MLOAD v29f_0
    0x9306: MSTORE v9300, v9304
    0x9307: v9307(0x20) = CONST 
    0x9309: v9309 = ADD v9307(0x20), v9300
    0x930d: v930d = MLOAD v29f_0
    0x930f: v930f(0x20) = CONST 
    0x9311: v9311 = ADD v930f(0x20), v29f_0
    0x9316: v9316(0x0) = CONST 
    0xa7e4: va7e4(0x11e) = CONST 
    0xa804: JUMP va7e4(0x11e)

    Begin block 0x11e0x28d
    prev=[0x92f4, 0x1270x28d], succ=[0x1360x28d, 0x1270x28d]
    =================================
    0x11e0x28d_0x0: v11e28d_0 = PHI v9316(0x0), v28d131
    0x1210x28d: v28d121 = LT v11e28d_0, v930d
    0x1220x28d: v28d122 = ISZERO v28d121
    0x1230x28d: v28d123(0x136) = CONST 
    0x1260x28d: JUMPI v28d123(0x136), v28d122

    Begin block 0x1360x28d
    prev=[0x11e0x28d], succ=[0x14a0x28d, 0x1630x28d]
    =================================
    0x13f0x28d: v28d13f = ADD v930d, v9309
    0x1410x28d: v28d141(0x1f) = CONST 
    0x1430x28d: v28d143 = AND v28d141(0x1f), v930d
    0x1450x28d: v28d145 = ISZERO v28d143
    0x1460x28d: v28d146(0x163) = CONST 
    0x1490x28d: JUMPI v28d146(0x163), v28d145

    Begin block 0x14a0x28d
    prev=[0x1360x28d], succ=[0x1630x28d]
    =================================
    0x14c0x28d: v28d14c = SUB v28d13f, v28d143
    0x14e0x28d: v28d14e = MLOAD v28d14c
    0x14f0x28d: v28d14f(0x1) = CONST 
    0x1520x28d: v28d152(0x20) = CONST 
    0x1540x28d: v28d154 = SUB v28d152(0x20), v28d143
    0x1550x28d: v28d155(0x100) = CONST 
    0x1580x28d: v28d158 = EXP v28d155(0x100), v28d154
    0x1590x28d: v28d159 = SUB v28d158, v28d14f(0x1)
    0x15a0x28d: v28d15a = NOT v28d159
    0x15b0x28d: v28d15b = AND v28d15a, v28d14e
    0x15d0x28d: MSTORE v28d14c, v28d15b
    0x15e0x28d: v28d15e(0x20) = CONST 
    0x1600x28d: v28d160 = ADD v28d15e(0x20), v28d14c
    0x1fea0x28d: v28d1fea(0x163) = CONST 
    0x200a0x28d: JUMP v28d1fea(0x163)

    Begin block 0x1630x28d
    prev=[0x1360x28d, 0x14a0x28d], succ=[]
    =================================
    0x1630x28d_0x1: v16328d_1 = PHI v28d13f, v28d160
    0x1690x28d: v28d169(0x40) = CONST 
    0x16b0x28d: v28d16b = MLOAD v28d169(0x40)
    0x16e0x28d: v28d16e = SUB v16328d_1, v28d16b
    0x1700x28d: RETURN v28d16b, v28d16e

    Begin block 0x1270x28d
    prev=[0x11e0x28d], succ=[0x11e0x28d]
    =================================
    0x1270x28d_0x0: v12728d_0 = PHI v9316(0x0), v28d131
    0x1290x28d: v28d129 = ADD v9311, v12728d_0
    0x12a0x28d: v28d12a = MLOAD v28d129
    0x12d0x28d: v28d12d = ADD v12728d_0, v9309
    0x12e0x28d: MSTORE v28d12d, v28d12a
    0x12f0x28d: v28d12f(0x20) = CONST 
    0x1310x28d: v28d131 = ADD v28d12f(0x20), v12728d_0
    0x1320x28d: v28d132(0x11e) = CONST 
    0x1350x28d: JUMP v28d132(0x11e)

}

function transfer(address,uint256)() public {
    Begin block 0x2a0
    prev=[], succ=[0x2a7, 0x2ab]
    =================================
    0x2a1: v2a1 = CALLVALUE 
    0x2a2: v2a2 = ISZERO v2a1
    0x2a3: v2a3(0x2ab) = CONST 
    0x2a6: JUMPI v2a3(0x2ab), v2a2

    Begin block 0x2a7
    prev=[0x2a0], succ=[]
    =================================
    0x2a7: v2a7(0x0) = CONST 
    0x2aa: REVERT v2a7(0x0), v2a7(0x0)

    Begin block 0x2ab
    prev=[0x2a0], succ=[0x763]
    =================================
    0x2ac: v2ac(0xa824) = CONST 
    0x2af: v2af(0x1) = CONST 
    0x2b1: v2b1(0xa0) = CONST 
    0x2b3: v2b3(0x2) = CONST 
    0x2b5: v2b5(0x10000000000000000000000000000000000000000) = EXP v2b3(0x2), v2b1(0xa0)
    0x2b6: v2b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b5(0x10000000000000000000000000000000000000000), v2af(0x1)
    0x2b7: v2b7(0x4) = CONST 
    0x2b9: v2b9 = CALLDATALOAD v2b7(0x4)
    0x2ba: v2ba = AND v2b9, v2b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x2bb: v2bb(0x24) = CONST 
    0x2bd: v2bd = CALLDATALOAD v2bb(0x24)
    0x2be: v2be(0x763) = CONST 
    0x2c1: JUMP v2be(0x763)

    Begin block 0x763
    prev=[0x2ab], succ=[0x786]
    =================================
    0x764: v764(0x1) = CONST 
    0x766: v766(0xa0) = CONST 
    0x768: v768(0x2) = CONST 
    0x76a: v76a(0x10000000000000000000000000000000000000000) = EXP v768(0x2), v766(0xa0)
    0x76b: v76b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v76a(0x10000000000000000000000000000000000000000), v764(0x1)
    0x76c: v76c = CALLER 
    0x76d: v76d = AND v76c, v76b(0xffffffffffffffffffffffffffffffffffffffff)
    0x76e: v76e(0x0) = CONST 
    0x772: MSTORE v76e(0x0), v76d
    0x773: v773(0x2) = CONST 
    0x775: v775(0x20) = CONST 
    0x777: MSTORE v775(0x20), v773(0x2)
    0x778: v778(0x40) = CONST 
    0x77b: v77b = SHA3 v76e(0x0), v778(0x40)
    0x77c: v77c = SLOAD v77b
    0x77d: v77d(0x786) = CONST 
    0x782: v782(0xa2f) = CONST 
    0x785: v785_0 = CALLPRIVATE v782(0xa2f), v2bd, v77c, v77d(0x786)

    Begin block 0x786
    prev=[0x763], succ=[0x7b5]
    =================================
    0x787: v787(0x1) = CONST 
    0x789: v789(0xa0) = CONST 
    0x78b: v78b(0x2) = CONST 
    0x78d: v78d(0x10000000000000000000000000000000000000000) = EXP v78b(0x2), v789(0xa0)
    0x78e: v78e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78d(0x10000000000000000000000000000000000000000), v787(0x1)
    0x78f: v78f = CALLER 
    0x791: v791 = AND v78e(0xffffffffffffffffffffffffffffffffffffffff), v78f
    0x792: v792(0x0) = CONST 
    0x796: MSTORE v792(0x0), v791
    0x797: v797(0x2) = CONST 
    0x799: v799(0x20) = CONST 
    0x79b: MSTORE v799(0x20), v797(0x2)
    0x79c: v79c(0x40) = CONST 
    0x7a0: v7a0 = SHA3 v792(0x0), v79c(0x40)
    0x7a4: SSTORE v7a0, v785_0
    0x7a7: v7a7 = AND v2ba, v78e(0xffffffffffffffffffffffffffffffffffffffff)
    0x7a9: MSTORE v792(0x0), v7a7
    0x7aa: v7aa = SHA3 v792(0x0), v79c(0x40)
    0x7ab: v7ab = SLOAD v7aa
    0x7ac: v7ac(0x7b5) = CONST 
    0x7b1: v7b1(0xa0b) = CONST 
    0x7b4: v7b4_0 = CALLPRIVATE v7b1(0xa0b), v2bd, v7ab, v7ac(0x7b5)

    Begin block 0x7b5
    prev=[0x786], succ=[0xa824]
    =================================
    0x7b6: v7b6(0x1) = CONST 
    0x7b8: v7b8(0xa0) = CONST 
    0x7ba: v7ba(0x2) = CONST 
    0x7bc: v7bc(0x10000000000000000000000000000000000000000) = EXP v7ba(0x2), v7b8(0xa0)
    0x7bd: v7bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7bc(0x10000000000000000000000000000000000000000), v7b6(0x1)
    0x7c0: v7c0 = AND v2ba, v7bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x7c1: v7c1(0x0) = CONST 
    0x7c5: MSTORE v7c1(0x0), v7c0
    0x7c6: v7c6(0x2) = CONST 
    0x7c8: v7c8(0x20) = CONST 
    0x7ca: MSTORE v7c8(0x20), v7c6(0x2)
    0x7cb: v7cb(0x40) = CONST 
    0x7d0: v7d0 = SHA3 v7c1(0x0), v7cb(0x40)
    0x7d4: SSTORE v7d0, v7b4_0
    0x7d6: v7d6 = CALLER 
    0x7d9: v7d9 = AND v7bd(0xffffffffffffffffffffffffffffffffffffffff), v7d6
    0x7db: v7db(0x0) = CONST 
    0x7de: v7de = MLOAD v7db(0x0)
    0x7df: v7df(0x20) = CONST 
    0x7e1: v7e1(0xaa7) = CONST 
    0x7e9: MSTORE v7db(0x0), v7de
    0x7ed: v7ed = MLOAD v7cb(0x40)
    0x7f0: MSTORE v7ed, v2bd
    0x7f1: v7f1(0x20) = CONST 
    0x7f3: v7f3 = ADD v7f1(0x20), v7ed
    0x7f4: v7f4(0x40) = CONST 
    0x7f6: v7f6 = MLOAD v7f4(0x40)
    0x7f9: v7f9 = SUB v7f3, v7f6
    0x7fb: LOG3 v7f6, v7f9, v2e46e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7d9, v7c0
    0x7fd: v7fd(0x1) = CONST 
    0x803: JUMP v2ac(0xa824)
    0x2e46e: v2e46e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xa824
    prev=[0x7b5], succ=[]
    =================================
    0xa825: va825(0x40) = CONST 
    0xa827: va827 = MLOAD va825(0x40)
    0xa829: va829 = ISZERO v7fd(0x1)
    0xa82a: va82a = ISZERO va829
    0xa82c: MSTORE va827, va82a
    0xa82d: va82d(0x20) = CONST 
    0xa82f: va82f = ADD va82d(0x20), va827
    0xa830: va830(0x40) = CONST 
    0xa832: va832 = MLOAD va830(0x40)
    0xa835: va835 = SUB va82f, va832
    0xa837: RETURN va832, va835

}

function frozenAccount(address)() public {
    Begin block 0x2c2
    prev=[], succ=[0x2c9, 0x2cd]
    =================================
    0x2c3: v2c3 = CALLVALUE 
    0x2c4: v2c4 = ISZERO v2c3
    0x2c5: v2c5(0x2cd) = CONST 
    0x2c8: JUMPI v2c5(0x2cd), v2c4

    Begin block 0x2c9
    prev=[0x2c2], succ=[]
    =================================
    0x2c9: v2c9(0x0) = CONST 
    0x2cc: REVERT v2c9(0x0), v2c9(0x0)

    Begin block 0x2cd
    prev=[0x2c2], succ=[0x804]
    =================================
    0x2ce: v2ce(0xa857) = CONST 
    0x2d1: v2d1(0x1) = CONST 
    0x2d3: v2d3(0xa0) = CONST 
    0x2d5: v2d5(0x2) = CONST 
    0x2d7: v2d7(0x10000000000000000000000000000000000000000) = EXP v2d5(0x2), v2d3(0xa0)
    0x2d8: v2d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d7(0x10000000000000000000000000000000000000000), v2d1(0x1)
    0x2d9: v2d9(0x4) = CONST 
    0x2db: v2db = CALLDATALOAD v2d9(0x4)
    0x2dc: v2dc = AND v2db, v2d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2dd: v2dd(0x804) = CONST 
    0x2e0: JUMP v2dd(0x804)

    Begin block 0x804
    prev=[0x2cd], succ=[0xa857]
    =================================
    0x805: v805(0x4) = CONST 
    0x807: v807(0x20) = CONST 
    0x809: MSTORE v807(0x20), v805(0x4)
    0x80a: v80a(0x0) = CONST 
    0x80e: MSTORE v80a(0x0), v2dc
    0x80f: v80f(0x40) = CONST 
    0x812: v812 = SHA3 v80a(0x0), v80f(0x40)
    0x813: v813 = SLOAD v812
    0x814: v814(0xff) = CONST 
    0x816: v816 = AND v814(0xff), v813
    0x818: JUMP v2ce(0xa857)

    Begin block 0xa857
    prev=[0x804], succ=[]
    =================================
    0xa858: va858(0x40) = CONST 
    0xa85a: va85a = MLOAD va858(0x40)
    0xa85c: va85c = ISZERO v816
    0xa85d: va85d = ISZERO va85c
    0xa85f: MSTORE va85a, va85d
    0xa860: va860(0x20) = CONST 
    0xa862: va862 = ADD va860(0x20), va85a
    0xa863: va863(0x40) = CONST 
    0xa865: va865 = MLOAD va863(0x40)
    0xa868: va868 = SUB va862, va865
    0xa86a: RETURN va865, va868

}

function transferAnyERC20Token(address,uint256)() public {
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
    prev=[0x2e1], succ=[0x819]
    =================================
    0x2ed: v2ed(0xa88a) = CONST 
    0x2f0: v2f0(0x1) = CONST 
    0x2f2: v2f2(0xa0) = CONST 
    0x2f4: v2f4(0x2) = CONST 
    0x2f6: v2f6(0x10000000000000000000000000000000000000000) = EXP v2f4(0x2), v2f2(0xa0)
    0x2f7: v2f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f6(0x10000000000000000000000000000000000000000), v2f0(0x1)
    0x2f8: v2f8(0x4) = CONST 
    0x2fa: v2fa = CALLDATALOAD v2f8(0x4)
    0x2fb: v2fb = AND v2fa, v2f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2fc: v2fc(0x24) = CONST 
    0x2fe: v2fe = CALLDATALOAD v2fc(0x24)
    0x2ff: v2ff(0x819) = CONST 
    0x302: JUMP v2ff(0x819)

    Begin block 0x819
    prev=[0x2ec], succ=[0x831, 0x835]
    =================================
    0x81a: v81a(0x0) = CONST 
    0x81d: v81d = SLOAD v81a(0x0)
    0x81e: v81e = CALLER 
    0x81f: v81f(0x1) = CONST 
    0x821: v821(0xa0) = CONST 
    0x823: v823(0x2) = CONST 
    0x825: v825(0x10000000000000000000000000000000000000000) = EXP v823(0x2), v821(0xa0)
    0x826: v826(0xffffffffffffffffffffffffffffffffffffffff) = SUB v825(0x10000000000000000000000000000000000000000), v81f(0x1)
    0x829: v829 = AND v826(0xffffffffffffffffffffffffffffffffffffffff), v81e
    0x82b: v82b = AND v81d, v826(0xffffffffffffffffffffffffffffffffffffffff)
    0x82c: v82c = EQ v82b, v829
    0x82d: v82d(0x835) = CONST 
    0x830: JUMPI v82d(0x835), v82c

    Begin block 0x831
    prev=[0x819], succ=[]
    =================================
    0x831: v831(0x0) = CONST 
    0x834: REVERT v831(0x0), v831(0x0)

    Begin block 0x835
    prev=[0x819], succ=[0x8b0, 0x8b4]
    =================================
    0x836: v836(0x0) = CONST 
    0x839: v839 = SLOAD v836(0x0)
    0x83a: v83a(0x1) = CONST 
    0x83c: v83c(0xa0) = CONST 
    0x83e: v83e(0x2) = CONST 
    0x840: v840(0x10000000000000000000000000000000000000000) = EXP v83e(0x2), v83c(0xa0)
    0x841: v841(0xffffffffffffffffffffffffffffffffffffffff) = SUB v840(0x10000000000000000000000000000000000000000), v83a(0x1)
    0x844: v844 = AND v2fb, v841(0xffffffffffffffffffffffffffffffffffffffff)
    0x846: v846(0xa9059cbb) = CONST 
    0x84e: v84e = AND v841(0xffffffffffffffffffffffffffffffffffffffff), v839
    0x852: v852(0x40) = CONST 
    0x854: v854 = MLOAD v852(0x40)
    0x855: v855(0x20) = CONST 
    0x857: v857 = ADD v855(0x20), v854
    0x858: MSTORE v857, v836(0x0)
    0x859: v859(0x40) = CONST 
    0x85b: v85b = MLOAD v859(0x40)
    0x85c: v85c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x87a: v87a(0xffffffff) = CONST 
    0x880: v880(0xa9059cbb) = AND v846(0xa9059cbb), v87a(0xffffffff)
    0x881: v881(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v880(0xa9059cbb), v85c(0x100000000000000000000000000000000000000000000000000000000)
    0x883: MSTORE v85b, v881(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x884: v884(0x1) = CONST 
    0x886: v886(0xa0) = CONST 
    0x888: v888(0x2) = CONST 
    0x88a: v88a(0x10000000000000000000000000000000000000000) = EXP v888(0x2), v886(0xa0)
    0x88b: v88b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v88a(0x10000000000000000000000000000000000000000), v884(0x1)
    0x88e: v88e = AND v84e, v88b(0xffffffffffffffffffffffffffffffffffffffff)
    0x88f: v88f(0x4) = CONST 
    0x892: v892 = ADD v85b, v88f(0x4)
    0x893: MSTORE v892, v88e
    0x894: v894(0x24) = CONST 
    0x897: v897 = ADD v85b, v894(0x24)
    0x898: MSTORE v897, v2fe
    0x899: v899(0x44) = CONST 
    0x89b: v89b = ADD v899(0x44), v85b
    0x89c: v89c(0x20) = CONST 
    0x89e: v89e(0x40) = CONST 
    0x8a0: v8a0 = MLOAD v89e(0x40)
    0x8a3: v8a3 = SUB v89b, v8a0
    0x8a5: v8a5(0x0) = CONST 
    0x8a9: v8a9 = EXTCODESIZE v844
    0x8aa: v8aa = ISZERO v8a9
    0x8ab: v8ab = ISZERO v8aa
    0x8ac: v8ac(0x8b4) = CONST 
    0x8af: JUMPI v8ac(0x8b4), v8ab

    Begin block 0x8b0
    prev=[0x835], succ=[]
    =================================
    0x8b0: v8b0(0x0) = CONST 
    0x8b3: REVERT v8b0(0x0), v8b0(0x0)

    Begin block 0x8b4
    prev=[0x835], succ=[0x8c1, 0x8c5]
    =================================
    0x8b5: v8b5(0x2c6) = CONST 
    0x8b8: v8b8 = GAS 
    0x8b9: v8b9 = SUB v8b8, v8b5(0x2c6)
    0x8ba: v8ba = CALL v8b9, v844, v8a5(0x0), v8a0, v8a3, v8a0, v89c(0x20)
    0x8bb: v8bb = ISZERO v8ba
    0x8bc: v8bc = ISZERO v8bb
    0x8bd: v8bd(0x8c5) = CONST 
    0x8c0: JUMPI v8bd(0x8c5), v8bc

    Begin block 0x8c1
    prev=[0x8b4], succ=[]
    =================================
    0x8c1: v8c1(0x0) = CONST 
    0x8c4: REVERT v8c1(0x0), v8c1(0x0)

    Begin block 0x8c5
    prev=[0x8b4], succ=[0xa88a]
    =================================
    0x8c9: v8c9(0x40) = CONST 
    0x8cb: v8cb = MLOAD v8c9(0x40)
    0x8cd: v8cd = MLOAD v8cb
    0x8d4: JUMP v2ed(0xa88a)

    Begin block 0xa88a
    prev=[0x8c5], succ=[]
    =================================
    0xa88b: va88b(0x40) = CONST 
    0xa88d: va88d = MLOAD va88b(0x40)
    0xa88f: va88f = ISZERO v8cd
    0xa890: va890 = ISZERO va88f
    0xa892: MSTORE va88d, va890
    0xa893: va893(0x20) = CONST 
    0xa895: va895 = ADD va893(0x20), va88d
    0xa896: va896(0x40) = CONST 
    0xa898: va898 = MLOAD va896(0x40)
    0xa89b: va89b = SUB va895, va898
    0xa89d: RETURN va898, va89b

}

function allowance(address,address)() public {
    Begin block 0x303
    prev=[], succ=[0x30a, 0x30e]
    =================================
    0x304: v304 = CALLVALUE 
    0x305: v305 = ISZERO v304
    0x306: v306(0x30e) = CONST 
    0x309: JUMPI v306(0x30e), v305

    Begin block 0x30a
    prev=[0x303], succ=[]
    =================================
    0x30a: v30a(0x0) = CONST 
    0x30d: REVERT v30a(0x0), v30a(0x0)

    Begin block 0x30e
    prev=[0x303], succ=[0x8d5]
    =================================
    0x30f: v30f(0xa8bd) = CONST 
    0x312: v312(0x1) = CONST 
    0x314: v314(0xa0) = CONST 
    0x316: v316(0x2) = CONST 
    0x318: v318(0x10000000000000000000000000000000000000000) = EXP v316(0x2), v314(0xa0)
    0x319: v319(0xffffffffffffffffffffffffffffffffffffffff) = SUB v318(0x10000000000000000000000000000000000000000), v312(0x1)
    0x31a: v31a(0x4) = CONST 
    0x31c: v31c = CALLDATALOAD v31a(0x4)
    0x31e: v31e = AND v319(0xffffffffffffffffffffffffffffffffffffffff), v31c
    0x320: v320(0x24) = CONST 
    0x322: v322 = CALLDATALOAD v320(0x24)
    0x323: v323 = AND v322, v319(0xffffffffffffffffffffffffffffffffffffffff)
    0x324: v324(0x8d5) = CONST 
    0x327: JUMP v324(0x8d5)

    Begin block 0x8d5
    prev=[0x30e], succ=[0xa8bd]
    =================================
    0x8d6: v8d6(0x1) = CONST 
    0x8d8: v8d8(0xa0) = CONST 
    0x8da: v8da(0x2) = CONST 
    0x8dc: v8dc(0x10000000000000000000000000000000000000000) = EXP v8da(0x2), v8d8(0xa0)
    0x8dd: v8dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8dc(0x10000000000000000000000000000000000000000), v8d6(0x1)
    0x8e0: v8e0 = AND v8dd(0xffffffffffffffffffffffffffffffffffffffff), v31e
    0x8e1: v8e1(0x0) = CONST 
    0x8e5: MSTORE v8e1(0x0), v8e0
    0x8e6: v8e6(0x3) = CONST 
    0x8e8: v8e8(0x20) = CONST 
    0x8ec: MSTORE v8e8(0x20), v8e6(0x3)
    0x8ed: v8ed(0x40) = CONST 
    0x8f1: v8f1 = SHA3 v8e1(0x0), v8ed(0x40)
    0x8f5: v8f5 = AND v8dd(0xffffffffffffffffffffffffffffffffffffffff), v323
    0x8f7: MSTORE v8e1(0x0), v8f5
    0x8fb: MSTORE v8e8(0x20), v8f1
    0x8fc: v8fc = SHA3 v8e1(0x0), v8ed(0x40)
    0x8fd: v8fd = SLOAD v8fc
    0x8ff: JUMP v30f(0xa8bd)

    Begin block 0xa8bd
    prev=[0x8d5], succ=[]
    =================================
    0xa8be: va8be(0x40) = CONST 
    0xa8c0: va8c0 = MLOAD va8be(0x40)
    0xa8c3: MSTORE va8c0, v8fd
    0xa8c4: va8c4(0x20) = CONST 
    0xa8c6: va8c6 = ADD va8c4(0x20), va8c0
    0xa8c7: va8c7(0x40) = CONST 
    0xa8c9: va8c9 = MLOAD va8c7(0x40)
    0xa8cc: va8cc = SUB va8c6, va8c9
    0xa8ce: RETURN va8c9, va8cc

}

function freezeAccount(address,bool)() public {
    Begin block 0x328
    prev=[], succ=[0x32f, 0x333]
    =================================
    0x329: v329 = CALLVALUE 
    0x32a: v32a = ISZERO v329
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x328], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x328], succ=[0x900]
    =================================
    0x334: v334(0xa8ee) = CONST 
    0x337: v337(0x1) = CONST 
    0x339: v339(0xa0) = CONST 
    0x33b: v33b(0x2) = CONST 
    0x33d: v33d(0x10000000000000000000000000000000000000000) = EXP v33b(0x2), v339(0xa0)
    0x33e: v33e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33d(0x10000000000000000000000000000000000000000), v337(0x1)
    0x33f: v33f(0x4) = CONST 
    0x341: v341 = CALLDATALOAD v33f(0x4)
    0x342: v342 = AND v341, v33e(0xffffffffffffffffffffffffffffffffffffffff)
    0x343: v343(0x24) = CONST 
    0x345: v345 = CALLDATALOAD v343(0x24)
    0x346: v346 = ISZERO v345
    0x347: v347 = ISZERO v346
    0x348: v348(0x900) = CONST 
    0x34b: JUMP v348(0x900)

    Begin block 0x900
    prev=[0x333], succ=[0x917, 0x91b]
    =================================
    0x901: v901(0x0) = CONST 
    0x903: v903 = SLOAD v901(0x0)
    0x904: v904 = CALLER 
    0x905: v905(0x1) = CONST 
    0x907: v907(0xa0) = CONST 
    0x909: v909(0x2) = CONST 
    0x90b: v90b(0x10000000000000000000000000000000000000000) = EXP v909(0x2), v907(0xa0)
    0x90c: v90c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v90b(0x10000000000000000000000000000000000000000), v905(0x1)
    0x90f: v90f = AND v90c(0xffffffffffffffffffffffffffffffffffffffff), v904
    0x911: v911 = AND v903, v90c(0xffffffffffffffffffffffffffffffffffffffff)
    0x912: v912 = EQ v911, v90f
    0x913: v913(0x91b) = CONST 
    0x916: JUMPI v913(0x91b), v912

    Begin block 0x917
    prev=[0x900], succ=[]
    =================================
    0x917: v917(0x0) = CONST 
    0x91a: REVERT v917(0x0), v917(0x0)

    Begin block 0x91b
    prev=[0x900], succ=[0xa8ee]
    =================================
    0x91c: v91c(0x1) = CONST 
    0x91e: v91e(0xa0) = CONST 
    0x920: v920(0x2) = CONST 
    0x922: v922(0x10000000000000000000000000000000000000000) = EXP v920(0x2), v91e(0xa0)
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffff) = SUB v922(0x10000000000000000000000000000000000000000), v91c(0x1)
    0x925: v925 = AND v342, v923(0xffffffffffffffffffffffffffffffffffffffff)
    0x926: v926(0x0) = CONST 
    0x92a: MSTORE v926(0x0), v925
    0x92b: v92b(0x4) = CONST 
    0x92d: v92d(0x20) = CONST 
    0x92f: MSTORE v92d(0x20), v92b(0x4)
    0x930: v930(0x40) = CONST 
    0x935: v935 = SHA3 v926(0x0), v930(0x40)
    0x937: v937 = SLOAD v935
    0x938: v938(0xff) = CONST 
    0x93a: v93a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v938(0xff)
    0x93b: v93b = AND v93a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v937
    0x93d: v93d = ISZERO v347
    0x93e: v93e = ISZERO v93d
    0x93f: v93f = OR v93e, v93b
    0x941: SSTORE v935, v93f
    0x942: v942(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0x968: v968 = MLOAD v930(0x40)
    0x969: v969(0x1) = CONST 
    0x96b: v96b(0xa0) = CONST 
    0x96d: v96d(0x2) = CONST 
    0x96f: v96f(0x10000000000000000000000000000000000000000) = EXP v96d(0x2), v96b(0xa0)
    0x970: v970(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96f(0x10000000000000000000000000000000000000000), v969(0x1)
    0x973: v973 = AND v342, v970(0xffffffffffffffffffffffffffffffffffffffff)
    0x975: MSTORE v968, v973
    0x976: v976 = ISZERO v347
    0x977: v977 = ISZERO v976
    0x978: v978(0x20) = CONST 
    0x97b: v97b = ADD v968, v978(0x20)
    0x97c: MSTORE v97b, v977
    0x97d: v97d(0x40) = CONST 
    0x981: v981 = ADD v97d(0x40), v968
    0x983: v983 = MLOAD v97d(0x40)
    0x986: v986 = SUB v981, v983
    0x988: LOG1 v983, v986, v942(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0x98b: JUMP v334(0xa8ee)

    Begin block 0xa8ee
    prev=[0x91b], succ=[]
    =================================
    0xa8ef: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x34c
    prev=[], succ=[0x353, 0x357]
    =================================
    0x34d: v34d = CALLVALUE 
    0x34e: v34e = ISZERO v34d
    0x34f: v34f(0x357) = CONST 
    0x352: JUMPI v34f(0x357), v34e

    Begin block 0x353
    prev=[0x34c], succ=[]
    =================================
    0x353: v353(0x0) = CONST 
    0x356: REVERT v353(0x0), v353(0x0)

    Begin block 0x357
    prev=[0x34c], succ=[0xa90f]
    =================================
    0x358: v358(0xa90f) = CONST 
    0x35b: v35b(0x1) = CONST 
    0x35d: v35d(0xa0) = CONST 
    0x35f: v35f(0x2) = CONST 
    0x361: v361(0x10000000000000000000000000000000000000000) = EXP v35f(0x2), v35d(0xa0)
    0x362: v362(0xffffffffffffffffffffffffffffffffffffffff) = SUB v361(0x10000000000000000000000000000000000000000), v35b(0x1)
    0x363: v363(0x4) = CONST 
    0x365: v365 = CALLDATALOAD v363(0x4)
    0x366: v366 = AND v365, v362(0xffffffffffffffffffffffffffffffffffffffff)
    0x367: v367(0x98c) = CONST 
    0x36a: CALLPRIVATE v367(0x98c), v366, v358(0xa90f)

    Begin block 0xa90f
    prev=[0x357], succ=[]
    =================================
    0xa910: STOP 

}

function 0x36b(v36barg0) private {
    Begin block 0x36b
    prev=[], succ=[0x3bb, 0xa930]
    =================================
    0x36c: v36c(0x5) = CONST 
    0x36f: v36f = SLOAD v36c(0x5)
    0x370: v370(0x1) = CONST 
    0x373: v373(0x1) = CONST 
    0x375: v375 = AND v373(0x1), v36f
    0x376: v376 = ISZERO v375
    0x377: v377(0x100) = CONST 
    0x37a: v37a = MUL v377(0x100), v376
    0x37b: v37b = SUB v37a, v370(0x1)
    0x37c: v37c = AND v37b, v36f
    0x37d: v37d(0x2) = CONST 
    0x380: v380 = DIV v37c, v37d(0x2)
    0x382: v382(0x1f) = CONST 
    0x384: v384 = ADD v382(0x1f), v380
    0x385: v385(0x20) = CONST 
    0x389: v389 = DIV v384, v385(0x20)
    0x38a: v38a = MUL v389, v385(0x20)
    0x38b: v38b(0x20) = CONST 
    0x38d: v38d = ADD v38b(0x20), v38a
    0x38e: v38e(0x40) = CONST 
    0x390: v390 = MLOAD v38e(0x40)
    0x393: v393 = ADD v390, v38d
    0x394: v394(0x40) = CONST 
    0x396: MSTORE v394(0x40), v393
    0x39d: MSTORE v390, v380
    0x39e: v39e(0x20) = CONST 
    0x3a0: v3a0 = ADD v39e(0x20), v390
    0x3a3: v3a3 = SLOAD v36c(0x5)
    0x3a4: v3a4(0x1) = CONST 
    0x3a7: v3a7(0x1) = CONST 
    0x3a9: v3a9 = AND v3a7(0x1), v3a3
    0x3aa: v3aa = ISZERO v3a9
    0x3ab: v3ab(0x100) = CONST 
    0x3ae: v3ae = MUL v3ab(0x100), v3aa
    0x3af: v3af = SUB v3ae, v3a4(0x1)
    0x3b0: v3b0 = AND v3af, v3a3
    0x3b1: v3b1(0x2) = CONST 
    0x3b4: v3b4 = DIV v3b0, v3b1(0x2)
    0x3b6: v3b6 = ISZERO v3b4
    0x3b7: v3b7(0xa930) = CONST 
    0x3ba: JUMPI v3b7(0xa930), v3b6

    Begin block 0x3bb
    prev=[0x36b], succ=[0x3c3, 0x3d60x36b]
    =================================
    0x3bc: v3bc(0x1f) = CONST 
    0x3be: v3be = LT v3bc(0x1f), v3b4
    0x3bf: v3bf(0x3d6) = CONST 
    0x3c2: JUMPI v3bf(0x3d6), v3be

    Begin block 0x3c3
    prev=[0x3bb], succ=[0xa957]
    =================================
    0x3c3: v3c3(0x100) = CONST 
    0x3c8: v3c8 = SLOAD v36c(0x5)
    0x3c9: v3c9 = DIV v3c8, v3c3(0x100)
    0x3ca: v3ca = MUL v3c9, v3c3(0x100)
    0x3cc: MSTORE v3a0, v3ca
    0x3ce: v3ce(0x20) = CONST 
    0x3d0: v3d0 = ADD v3ce(0x20), v3a0
    0x3d2: v3d2(0xa957) = CONST 
    0x3d5: JUMP v3d2(0xa957)

    Begin block 0xa957
    prev=[0x3c3], succ=[]
    =================================
    0xa95e: RETURNPRIVATE v36barg0, v390, v36barg0

    Begin block 0x3d60x36b
    prev=[0x3bb], succ=[0x3e40x36b]
    =================================
    0x3d80x36b: v36b3d8 = ADD v3a0, v3b4
    0x3db0x36b: v36b3db(0x0) = CONST 
    0x3dd0x36b: MSTORE v36b3db(0x0), v36c(0x5)
    0x3de0x36b: v36b3de(0x20) = CONST 
    0x3e00x36b: v36b3e0(0x0) = CONST 
    0x3e20x36b: v36b3e2 = SHA3 v36b3e0(0x0), v36b3de(0x20)
    0x29ea0x36b: v36b29ea(0x3e4) = CONST 
    0x2a0a0x36b: JUMP v36b29ea(0x3e4)

    Begin block 0x3e40x36b
    prev=[0x3d60x36b, 0x3e40x36b], succ=[0x3e40x36b, 0x3f80x36b]
    =================================
    0x3e40x36b_0x0: v3e436b_0 = PHI v3a0, v36b3f0
    0x3e40x36b_0x1: v3e436b_1 = PHI v36b3e2, v36b3ec
    0x3e60x36b: v36b3e6 = SLOAD v3e436b_1
    0x3e80x36b: MSTORE v3e436b_0, v36b3e6
    0x3ea0x36b: v36b3ea(0x1) = CONST 
    0x3ec0x36b: v36b3ec = ADD v36b3ea(0x1), v3e436b_1
    0x3ee0x36b: v36b3ee(0x20) = CONST 
    0x3f00x36b: v36b3f0 = ADD v36b3ee(0x20), v3e436b_0
    0x3f30x36b: v36b3f3 = GT v36b3d8, v36b3f0
    0x3f40x36b: v36b3f4(0x3e4) = CONST 
    0x3f70x36b: JUMPI v36b3f4(0x3e4), v36b3f3

    Begin block 0x3f80x36b
    prev=[0x3e40x36b], succ=[0xaa100x36b]
    =================================
    0x3fa0x36b: v36b3fa = SUB v36b3f0, v36b3d8
    0x3fb0x36b: v36b3fb(0x1f) = CONST 
    0x3fd0x36b: v36b3fd = AND v36b3fb(0x1f), v36b3fa
    0x3ff0x36b: v36b3ff = ADD v36b3d8, v36b3fd
    0x33ea0x36b: v36b33ea(0xaa10) = CONST 
    0x340a0x36b: JUMP v36b33ea(0xaa10)

    Begin block 0xaa100x36b
    prev=[0x3f80x36b], succ=[]
    =================================
    0xaa170x36b: RETURNPRIVATE v36barg0, v390, v36barg0

    Begin block 0xa930
    prev=[0x36b], succ=[]
    =================================
    0xa937: RETURNPRIVATE v36barg0, v390, v36barg0

}

function 0x6f8(v6f8arg0) private {
    Begin block 0x6f8
    prev=[], succ=[0x748, 0xa97e]
    =================================
    0x6f9: v6f9(0x6) = CONST 
    0x6fc: v6fc = SLOAD v6f9(0x6)
    0x6fd: v6fd(0x1) = CONST 
    0x700: v700(0x1) = CONST 
    0x702: v702 = AND v700(0x1), v6fc
    0x703: v703 = ISZERO v702
    0x704: v704(0x100) = CONST 
    0x707: v707 = MUL v704(0x100), v703
    0x708: v708 = SUB v707, v6fd(0x1)
    0x709: v709 = AND v708, v6fc
    0x70a: v70a(0x2) = CONST 
    0x70d: v70d = DIV v709, v70a(0x2)
    0x70f: v70f(0x1f) = CONST 
    0x711: v711 = ADD v70f(0x1f), v70d
    0x712: v712(0x20) = CONST 
    0x716: v716 = DIV v711, v712(0x20)
    0x717: v717 = MUL v716, v712(0x20)
    0x718: v718(0x20) = CONST 
    0x71a: v71a = ADD v718(0x20), v717
    0x71b: v71b(0x40) = CONST 
    0x71d: v71d = MLOAD v71b(0x40)
    0x720: v720 = ADD v71d, v71a
    0x721: v721(0x40) = CONST 
    0x723: MSTORE v721(0x40), v720
    0x72a: MSTORE v71d, v70d
    0x72b: v72b(0x20) = CONST 
    0x72d: v72d = ADD v72b(0x20), v71d
    0x730: v730 = SLOAD v6f9(0x6)
    0x731: v731(0x1) = CONST 
    0x734: v734(0x1) = CONST 
    0x736: v736 = AND v734(0x1), v730
    0x737: v737 = ISZERO v736
    0x738: v738(0x100) = CONST 
    0x73b: v73b = MUL v738(0x100), v737
    0x73c: v73c = SUB v73b, v731(0x1)
    0x73d: v73d = AND v73c, v730
    0x73e: v73e(0x2) = CONST 
    0x741: v741 = DIV v73d, v73e(0x2)
    0x743: v743 = ISZERO v741
    0x744: v744(0xa97e) = CONST 
    0x747: JUMPI v744(0xa97e), v743

    Begin block 0x748
    prev=[0x6f8], succ=[0x750, 0x3d60x6f8]
    =================================
    0x749: v749(0x1f) = CONST 
    0x74b: v74b = LT v749(0x1f), v741
    0x74c: v74c(0x3d6) = CONST 
    0x74f: JUMPI v74c(0x3d6), v74b

    Begin block 0x750
    prev=[0x748], succ=[0xa9a5]
    =================================
    0x750: v750(0x100) = CONST 
    0x755: v755 = SLOAD v6f9(0x6)
    0x756: v756 = DIV v755, v750(0x100)
    0x757: v757 = MUL v756, v750(0x100)
    0x759: MSTORE v72d, v757
    0x75b: v75b(0x20) = CONST 
    0x75d: v75d = ADD v75b(0x20), v72d
    0x75f: v75f(0xa9a5) = CONST 
    0x762: JUMP v75f(0xa9a5)

    Begin block 0xa9a5
    prev=[0x750], succ=[]
    =================================
    0xa9ac: RETURNPRIVATE v6f8arg0, v71d, v6f8arg0

    Begin block 0x3d60x6f8
    prev=[0x748], succ=[0x3e40x6f8]
    =================================
    0x3d80x6f8: v6f83d8 = ADD v72d, v741
    0x3db0x6f8: v6f83db(0x0) = CONST 
    0x3dd0x6f8: MSTORE v6f83db(0x0), v6f9(0x6)
    0x3de0x6f8: v6f83de(0x20) = CONST 
    0x3e00x6f8: v6f83e0(0x0) = CONST 
    0x3e20x6f8: v6f83e2 = SHA3 v6f83e0(0x0), v6f83de(0x20)
    0x29ea0x6f8: v6f829ea(0x3e4) = CONST 
    0x2a0a0x6f8: JUMP v6f829ea(0x3e4)

    Begin block 0x3e40x6f8
    prev=[0x3e40x6f8, 0x3d60x6f8], succ=[0x3e40x6f8, 0x3f80x6f8]
    =================================
    0x3e40x6f8_0x0: v3e46f8_0 = PHI v72d, v6f83f0
    0x3e40x6f8_0x1: v3e46f8_1 = PHI v6f83e2, v6f83ec
    0x3e60x6f8: v6f83e6 = SLOAD v3e46f8_1
    0x3e80x6f8: MSTORE v3e46f8_0, v6f83e6
    0x3ea0x6f8: v6f83ea(0x1) = CONST 
    0x3ec0x6f8: v6f83ec = ADD v6f83ea(0x1), v3e46f8_1
    0x3ee0x6f8: v6f83ee(0x20) = CONST 
    0x3f00x6f8: v6f83f0 = ADD v6f83ee(0x20), v3e46f8_0
    0x3f30x6f8: v6f83f3 = GT v6f83d8, v6f83f0
    0x3f40x6f8: v6f83f4(0x3e4) = CONST 
    0x3f70x6f8: JUMPI v6f83f4(0x3e4), v6f83f3

    Begin block 0x3f80x6f8
    prev=[0x3e40x6f8], succ=[0xaa100x6f8]
    =================================
    0x3fa0x6f8: v6f83fa = SUB v6f83f0, v6f83d8
    0x3fb0x6f8: v6f83fb(0x1f) = CONST 
    0x3fd0x6f8: v6f83fd = AND v6f83fb(0x1f), v6f83fa
    0x3ff0x6f8: v6f83ff = ADD v6f83d8, v6f83fd
    0x33ea0x6f8: v6f833ea(0xaa10) = CONST 
    0x340a0x6f8: JUMP v6f833ea(0xaa10)

    Begin block 0xaa100x6f8
    prev=[0x3f80x6f8], succ=[]
    =================================
    0xaa170x6f8: RETURNPRIVATE v6f8arg0, v71d, v6f8arg0

    Begin block 0xa97e
    prev=[0x6f8], succ=[]
    =================================
    0xa985: RETURNPRIVATE v6f8arg0, v71d, v6f8arg0

}

function fallback()() public {
    Begin block 0x7c56
    prev=[], succ=[]
    =================================
    0x7c57: STOP 

}

function 0x98c(v98carg0, v98carg1) private {
    Begin block 0x98c
    prev=[], succ=[0x9a3, 0x9a7]
    =================================
    0x98d: v98d(0x0) = CONST 
    0x98f: v98f = SLOAD v98d(0x0)
    0x990: v990 = CALLER 
    0x991: v991(0x1) = CONST 
    0x993: v993(0xa0) = CONST 
    0x995: v995(0x2) = CONST 
    0x997: v997(0x10000000000000000000000000000000000000000) = EXP v995(0x2), v993(0xa0)
    0x998: v998(0xffffffffffffffffffffffffffffffffffffffff) = SUB v997(0x10000000000000000000000000000000000000000), v991(0x1)
    0x99b: v99b = AND v998(0xffffffffffffffffffffffffffffffffffffffff), v990
    0x99d: v99d = AND v98f, v998(0xffffffffffffffffffffffffffffffffffffffff)
    0x99e: v99e = EQ v99d, v99b
    0x99f: v99f(0x9a7) = CONST 
    0x9a2: JUMPI v99f(0x9a7), v99e

    Begin block 0x9a3
    prev=[0x98c], succ=[]
    =================================
    0x9a3: v9a3(0x0) = CONST 
    0x9a6: REVERT v9a3(0x0), v9a3(0x0)

    Begin block 0x9a7
    prev=[0x98c], succ=[0x9d6]
    =================================
    0x9a8: v9a8(0x0) = CONST 
    0x9ab: v9ab = SLOAD v9a8(0x0)
    0x9ac: v9ac(0x1) = CONST 
    0x9ae: v9ae(0xa0) = CONST 
    0x9b0: v9b0(0x2) = CONST 
    0x9b2: v9b2(0x10000000000000000000000000000000000000000) = EXP v9b0(0x2), v9ae(0xa0)
    0x9b3: v9b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b2(0x10000000000000000000000000000000000000000), v9ac(0x1)
    0x9b6: v9b6 = AND v9b3(0xffffffffffffffffffffffffffffffffffffffff), v9ab
    0x9b8: MSTORE v9a8(0x0), v9b6
    0x9b9: v9b9(0x2) = CONST 
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: MSTORE v9bb(0x20), v9b9(0x2)
    0x9be: v9be(0x40) = CONST 
    0x9c2: v9c2 = SHA3 v9a8(0x0), v9be(0x40)
    0x9c3: v9c3 = SLOAD v9c2
    0x9c6: v9c6 = AND v98carg0, v9b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x9c8: MSTORE v9a8(0x0), v9c6
    0x9cb: v9cb = SHA3 v9a8(0x0), v9be(0x40)
    0x9cc: v9cc = SLOAD v9cb
    0x9cd: v9cd(0x9d6) = CONST 
    0x9d2: v9d2(0xa0b) = CONST 
    0x9d5: v9d5_0 = CALLPRIVATE v9d2(0xa0b), v9cc, v9c3, v9cd(0x9d6)

    Begin block 0x9d6
    prev=[0x9a7], succ=[0x7c34]
    =================================
    0x9d7: v9d7(0x1) = CONST 
    0x9d9: v9d9(0xa0) = CONST 
    0x9db: v9db(0x2) = CONST 
    0x9dd: v9dd(0x10000000000000000000000000000000000000000) = EXP v9db(0x2), v9d9(0xa0)
    0x9de: v9de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9dd(0x10000000000000000000000000000000000000000), v9d7(0x1)
    0x9e1: v9e1 = AND v98carg0, v9de(0xffffffffffffffffffffffffffffffffffffffff)
    0x9e2: v9e2(0x0) = CONST 
    0x9e6: MSTORE v9e2(0x0), v9e1
    0x9e7: v9e7(0x2) = CONST 
    0x9e9: v9e9(0x20) = CONST 
    0x9eb: MSTORE v9e9(0x20), v9e7(0x2)
    0x9ec: v9ec(0x40) = CONST 
    0x9f0: v9f0 = SHA3 v9e2(0x0), v9ec(0x40)
    0x9f4: SSTORE v9f0, v9d5_0
    0x9f6: v9f6 = SLOAD v9e2(0x0)
    0x9f9: v9f9 = AND v9de(0xffffffffffffffffffffffffffffffffffffffff), v9f6
    0x9fb: MSTORE v9e2(0x0), v9f9
    0x9fe: v9fe = SHA3 v9e2(0x0), v9ec(0x40)
    0x9ff: SSTORE v9fe, v9e2(0x0)
    0xa00: va00(0x7c34) = CONST 
    0xa04: va04(0xa43) = CONST 
    0xa07: CALLPRIVATE va04(0xa43), v98carg0, va00(0x7c34)

    Begin block 0x7c34
    prev=[0x9d6], succ=[]
    =================================
    0x7c36: RETURNPRIVATE v98carg1

}

function 0xa0b(va0barg0, va0barg1, va0barg2) private {
    Begin block 0xa0b
    prev=[], succ=[0xa1e, 0xa23]
    =================================
    0xa0c: va0c(0x0) = CONST 
    0xa10: va10 = ADD va0barg0, va0barg1
    0xa11: va11(0xa28) = CONST 
    0xa16: va16 = LT va10, va0barg1
    0xa18: va18 = ISZERO va16
    0xa1a: va1a(0xa23) = CONST 
    0xa1d: JUMPI va1a(0xa23), va16

    Begin block 0xa1e
    prev=[0xa0b], succ=[0xa23]
    =================================
    0xa21: va21 = LT va10, va0barg0
    0xa22: va22 = ISZERO va21
    0x3dea: v3dea(0xa23) = CONST 
    0x3e0a: JUMP v3dea(0xa23)

    Begin block 0xa23
    prev=[0xa0b, 0xa1e], succ=[0xa9a0xa0b]
    =================================
    0xa24: va24(0xa9a) = CONST 
    0xa27: JUMP va24(0xa9a)

    Begin block 0xa9a0xa0b
    prev=[0xa23], succ=[0xa9ee0xa0b, 0xaa20xa0b]
    =================================
    0xa9a0xa0b_0x0: va9aa0b_0 = PHI va18, va22
    0xa9c0xa0b: va0ba9c = ISZERO va9aa0b_0
    0xa9d0xa0b: va0ba9d = ISZERO va0ba9c
    0xa9e0xa0b: va0ba9e(0xa9ee) = CONST 
    0xaa10xa0b: JUMPI va0ba9e(0xa9ee), va0ba9d

    Begin block 0xa9ee0xa0b
    prev=[0xa9a0xa0b], succ=[0xa28]
    =================================
    0xa9f00xa0b: JUMP va11(0xa28)

    Begin block 0xa28
    prev=[0xa9ee0xa0b], succ=[]
    =================================
    0xa2e: RETURNPRIVATE va0barg2, va10

    Begin block 0xaa20xa0b
    prev=[0xa9a0xa0b], succ=[]
    =================================
    0xaa20xa0b: va0baa2(0x0) = CONST 
    0xaa50xa0b: REVERT va0baa2(0x0), va0baa2(0x0)

}

function 0xa2f(va2farg0, va2farg1, va2farg2) private {
    Begin block 0xa2f
    prev=[], succ=[0xa3d]
    =================================
    0xa30: va30(0x0) = CONST 
    0xa32: va32(0xa3d) = CONST 
    0xa37: va37 = GT va2farg0, va2farg1
    0xa38: va38 = ISZERO va37
    0xa39: va39(0xa9a) = CONST 
    0xa3c: CALLPRIVATE va39(0xa9a), va38, va32(0xa3d)

    Begin block 0xa3d
    prev=[0xa2f], succ=[]
    =================================
    0xa40: va40 = SUB va2farg1, va2farg0
    0xa42: RETURNPRIVATE va2farg2, va40

}

function 0xa43(va43arg0, va43arg1) private {
    Begin block 0xa43
    prev=[], succ=[0xa5a, 0xa5e]
    =================================
    0xa44: va44(0x0) = CONST 
    0xa46: va46 = SLOAD va44(0x0)
    0xa47: va47 = CALLER 
    0xa48: va48(0x1) = CONST 
    0xa4a: va4a(0xa0) = CONST 
    0xa4c: va4c(0x2) = CONST 
    0xa4e: va4e(0x10000000000000000000000000000000000000000) = EXP va4c(0x2), va4a(0xa0)
    0xa4f: va4f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va4e(0x10000000000000000000000000000000000000000), va48(0x1)
    0xa52: va52 = AND va4f(0xffffffffffffffffffffffffffffffffffffffff), va47
    0xa54: va54 = AND va46, va4f(0xffffffffffffffffffffffffffffffffffffffff)
    0xa55: va55 = EQ va54, va52
    0xa56: va56(0xa5e) = CONST 
    0xa59: JUMPI va56(0xa5e), va55

    Begin block 0xa5a
    prev=[0xa43], succ=[]
    =================================
    0xa5a: va5a(0x0) = CONST 
    0xa5d: REVERT va5a(0x0), va5a(0x0)

    Begin block 0xa5e
    prev=[0xa43], succ=[0xa6e, 0xa9cc]
    =================================
    0xa5f: va5f(0x1) = CONST 
    0xa61: va61(0xa0) = CONST 
    0xa63: va63(0x2) = CONST 
    0xa65: va65(0x10000000000000000000000000000000000000000) = EXP va63(0x2), va61(0xa0)
    0xa66: va66(0xffffffffffffffffffffffffffffffffffffffff) = SUB va65(0x10000000000000000000000000000000000000000), va5f(0x1)
    0xa68: va68 = AND va43arg0, va66(0xffffffffffffffffffffffffffffffffffffffff)
    0xa69: va69 = ISZERO va68
    0xa6a: va6a(0xa9cc) = CONST 
    0xa6d: JUMPI va6a(0xa9cc), va69

    Begin block 0xa6e
    prev=[0xa5e], succ=[]
    =================================
    0xa6e: va6e(0x0) = CONST 
    0xa71: va71 = SLOAD va6e(0x0)
    0xa72: va72(0x1) = CONST 
    0xa74: va74(0xa0) = CONST 
    0xa76: va76(0x2) = CONST 
    0xa78: va78(0x10000000000000000000000000000000000000000) = EXP va76(0x2), va74(0xa0)
    0xa79: va79(0xffffffffffffffffffffffffffffffffffffffff) = SUB va78(0x10000000000000000000000000000000000000000), va72(0x1)
    0xa7b: va7b = AND va43arg0, va79(0xffffffffffffffffffffffffffffffffffffffff)
    0xa7c: va7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa91: va91(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va7c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa94: va94 = AND va71, va91(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xa95: va95 = OR va94, va7b
    0xa97: SSTORE va6e(0x0), va95
    0xa99: RETURNPRIVATE va43arg1

    Begin block 0xa9cc
    prev=[0xa5e], succ=[]
    =================================
    0xa9ce: RETURNPRIVATE va43arg1

}

function 0xa9a(va9aarg0, va9aarg1) private {
    Begin block 0xa9a
    prev=[], succ=[0xa9ee0xa9a, 0xaa20xa9a]
    =================================
    0xa9c: va9c = ISZERO va9aarg0
    0xa9d: va9d = ISZERO va9c
    0xa9e: va9e(0xa9ee) = CONST 
    0xaa1: JUMPI va9e(0xa9ee), va9d

    Begin block 0xa9ee0xa9a
    prev=[0xa9a], succ=[]
    =================================
    0xa9f00xa9a: RETURNPRIVATE va9aarg1

    Begin block 0xaa20xa9a
    prev=[0xa9a], succ=[]
    =================================
    0xaa20xa9a: va9aaa2(0x0) = CONST 
    0xaa50xa9a: REVERT va9aaa2(0x0), va9aaa2(0x0)

}

function name()() public {
    Begin block 0xe7
    prev=[], succ=[0xee, 0xf2]
    =================================
    0xe8: ve8 = CALLVALUE 
    0xe9: ve9 = ISZERO ve8
    0xea: vea(0xf2) = CONST 
    0xed: JUMPI vea(0xf2), ve9

    Begin block 0xee
    prev=[0xe7], succ=[]
    =================================
    0xee: vee(0x0) = CONST 
    0xf1: REVERT vee(0x0), vee(0x0)

    Begin block 0xf2
    prev=[0xe7], succ=[0x7c77]
    =================================
    0xf3: vf3(0x7c77) = CONST 
    0xf6: vf6(0x36b) = CONST 
    0xf9: vf9_0, vf9_1 = CALLPRIVATE vf6(0x36b), vf3(0x7c77)

    Begin block 0x7c77
    prev=[0xf2], succ=[0x11e0xe7]
    =================================
    0x7c78: v7c78(0x40) = CONST 
    0x7c7a: v7c7a = MLOAD v7c78(0x40)
    0x7c7b: v7c7b(0x20) = CONST 
    0x7c7f: MSTORE v7c7a, v7c7b(0x20)
    0x7c83: v7c83 = ADD v7c7a, v7c7b(0x20)
    0x7c87: v7c87 = MLOAD vf9_0
    0x7c89: MSTORE v7c83, v7c87
    0x7c8a: v7c8a(0x20) = CONST 
    0x7c8c: v7c8c = ADD v7c8a(0x20), v7c83
    0x7c90: v7c90 = MLOAD vf9_0
    0x7c92: v7c92(0x20) = CONST 
    0x7c94: v7c94 = ADD v7c92(0x20), vf9_0
    0x7c99: v7c99(0x0) = CONST 
    0x9167: v9167(0x11e) = CONST 
    0x9187: JUMP v9167(0x11e)

    Begin block 0x11e0xe7
    prev=[0x7c77, 0x1270xe7], succ=[0x1270xe7, 0x1360xe7]
    =================================
    0x11e0xe7_0x0: v11ee7_0 = PHI v7c99(0x0), ve7131
    0x1210xe7: ve7121 = LT v11ee7_0, v7c90
    0x1220xe7: ve7122 = ISZERO ve7121
    0x1230xe7: ve7123(0x136) = CONST 
    0x1260xe7: JUMPI ve7123(0x136), ve7122

    Begin block 0x1270xe7
    prev=[0x11e0xe7], succ=[0x11e0xe7]
    =================================
    0x1270xe7_0x0: v127e7_0 = PHI v7c99(0x0), ve7131
    0x1290xe7: ve7129 = ADD v7c94, v127e7_0
    0x12a0xe7: ve712a = MLOAD ve7129
    0x12d0xe7: ve712d = ADD v127e7_0, v7c8c
    0x12e0xe7: MSTORE ve712d, ve712a
    0x12f0xe7: ve712f(0x20) = CONST 
    0x1310xe7: ve7131 = ADD ve712f(0x20), v127e7_0
    0x1320xe7: ve7132(0x11e) = CONST 
    0x1350xe7: JUMP ve7132(0x11e)

    Begin block 0x1360xe7
    prev=[0x11e0xe7], succ=[0x14a0xe7, 0x1630xe7]
    =================================
    0x13f0xe7: ve713f = ADD v7c90, v7c8c
    0x1410xe7: ve7141(0x1f) = CONST 
    0x1430xe7: ve7143 = AND ve7141(0x1f), v7c90
    0x1450xe7: ve7145 = ISZERO ve7143
    0x1460xe7: ve7146(0x163) = CONST 
    0x1490xe7: JUMPI ve7146(0x163), ve7145

    Begin block 0x14a0xe7
    prev=[0x1360xe7], succ=[0x1630xe7]
    =================================
    0x14c0xe7: ve714c = SUB ve713f, ve7143
    0x14e0xe7: ve714e = MLOAD ve714c
    0x14f0xe7: ve714f(0x1) = CONST 
    0x1520xe7: ve7152(0x20) = CONST 
    0x1540xe7: ve7154 = SUB ve7152(0x20), ve7143
    0x1550xe7: ve7155(0x100) = CONST 
    0x1580xe7: ve7158 = EXP ve7155(0x100), ve7154
    0x1590xe7: ve7159 = SUB ve7158, ve714f(0x1)
    0x15a0xe7: ve715a = NOT ve7159
    0x15b0xe7: ve715b = AND ve715a, ve714e
    0x15d0xe7: MSTORE ve714c, ve715b
    0x15e0xe7: ve715e(0x20) = CONST 
    0x1600xe7: ve7160 = ADD ve715e(0x20), ve714c
    0x1fea0xe7: ve71fea(0x163) = CONST 
    0x200a0xe7: JUMP ve71fea(0x163)

    Begin block 0x1630xe7
    prev=[0x1360xe7, 0x14a0xe7], succ=[]
    =================================
    0x1630xe7_0x1: v163e7_1 = PHI ve713f, ve7160
    0x1690xe7: ve7169(0x40) = CONST 
    0x16b0xe7: ve716b = MLOAD ve7169(0x40)
    0x16e0xe7: ve716e = SUB v163e7_1, ve716b
    0x1700xe7: RETURN ve716b, ve716e

}

