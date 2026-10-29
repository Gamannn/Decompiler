// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1119
// Public functions (20):
//   allowTransfer(address)  [0xb3490bfc]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   candidate()  [0x6c8381f8]
//   confirmOwnership()  [0xd5d1e770]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   finishMinting()  [0x7d64bcb4]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   mint(address,uint256)  [0x40c10f19]
//   mintingFinished()  [0x5d2035b]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   requestOwnership(address)  [0x8753b16e]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (7 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x4, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x4_20_20]
//   slot 0x5, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (6):
//   allowTransfer(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   confirmOwnership() guarded by stor0x4_0_19 [owner/access-guarded]
//   decreaseApproval(address,uint256) guarded by 0x2
//   finishMinting() guarded by stor0x3_0_19 [owner/access-guarded]
//   mint(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   requestOwnership(address) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2405c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1785c: v1785c(0x2405c) = CONST 
    0x1787c: JUMPI v1785c(0x2405c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x24a5c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5d2035b) = CONST 
    0x3b: v3b = EQ v34, v35(0x5d2035b)
    0x1825c: v1825c(0x24a5c) = CONST 
    0x1827c: JUMPI v1825c(0x24a5c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2545c]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x18c5c: v18c5c(0x2545c) = CONST 
    0x18c7c: JUMPI v18c5c(0x2545c), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x25e5c]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x1965c: v1965c(0x25e5c) = CONST 
    0x1967c: JUMPI v1965c(0x25e5c), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2685c]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x1a05c: v1a05c(0x2685c) = CONST 
    0x1a07c: JUMPI v1a05c(0x2685c), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2725c]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x1aa5c: v1aa5c(0x2725c) = CONST 
    0x1aa7c: JUMPI v1aa5c(0x2725c), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x27c5c]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x1b45c: v1b45c(0x27c5c) = CONST 
    0x1b47c: JUMPI v1b45c(0x27c5c), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2865c]
    =================================
    0x78: v78(0x40c10f19) = CONST 
    0x7d: v7d = EQ v78(0x40c10f19), v34
    0x1be5c: v1be5c(0x2865c) = CONST 
    0x1be7c: JUMPI v1be5c(0x2865c), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2905c]
    =================================
    0x83: v83(0x66188463) = CONST 
    0x88: v88 = EQ v83(0x66188463), v34
    0x1c85c: v1c85c(0x2905c) = CONST 
    0x1c87c: JUMPI v1c85c(0x2905c), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x29a5c]
    =================================
    0x8e: v8e(0x6c8381f8) = CONST 
    0x93: v93 = EQ v8e(0x6c8381f8), v34
    0x1d25c: v1d25c(0x29a5c) = CONST 
    0x1d27c: JUMPI v1d25c(0x29a5c), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2a45c]
    =================================
    0x99: v99(0x70a08231) = CONST 
    0x9e: v9e = EQ v99(0x70a08231), v34
    0x1dc5c: v1dc5c(0x2a45c) = CONST 
    0x1dc7c: JUMPI v1dc5c(0x2a45c), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2ae5c]
    =================================
    0xa4: va4(0x7d64bcb4) = CONST 
    0xa9: va9 = EQ va4(0x7d64bcb4), v34
    0x1e65c: v1e65c(0x2ae5c) = CONST 
    0x1e67c: JUMPI v1e65c(0x2ae5c), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2b85c]
    =================================
    0xaf: vaf(0x8753b16e) = CONST 
    0xb4: vb4 = EQ vaf(0x8753b16e), v34
    0x1f05c: v1f05c(0x2b85c) = CONST 
    0x1f07c: JUMPI v1f05c(0x2b85c), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2c25c]
    =================================
    0xba: vba(0x8da5cb5b) = CONST 
    0xbf: vbf = EQ vba(0x8da5cb5b), v34
    0x1fa5c: v1fa5c(0x2c25c) = CONST 
    0x1fa7c: JUMPI v1fa5c(0x2c25c), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2cc5c]
    =================================
    0xc5: vc5(0x95d89b41) = CONST 
    0xca: vca = EQ vc5(0x95d89b41), v34
    0x2045c: v2045c(0x2cc5c) = CONST 
    0x2047c: JUMPI v2045c(0x2cc5c), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2d65c]
    =================================
    0xd0: vd0(0xa9059cbb) = CONST 
    0xd5: vd5 = EQ vd0(0xa9059cbb), v34
    0x20e5c: v20e5c(0x2d65c) = CONST 
    0x20e7c: JUMPI v20e5c(0x2d65c), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2e05c]
    =================================
    0xdb: vdb(0xb3490bfc) = CONST 
    0xe0: ve0 = EQ vdb(0xb3490bfc), v34
    0x2185c: v2185c(0x2e05c) = CONST 
    0x2187c: JUMPI v2185c(0x2e05c), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2ea5c]
    =================================
    0xe6: ve6(0xd5d1e770) = CONST 
    0xeb: veb = EQ ve6(0xd5d1e770), v34
    0x2225c: v2225c(0x2ea5c) = CONST 
    0x2227c: JUMPI v2225c(0x2ea5c), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2f45c]
    =================================
    0xf1: vf1(0xd73dd623) = CONST 
    0xf6: vf6 = EQ vf1(0xd73dd623), v34
    0x22c5c: v22c5c(0x2f45c) = CONST 
    0x22c7c: JUMPI v22c5c(0x2f45c), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x2405c, 0x2fe5c]
    =================================
    0xfc: vfc(0xdd62ed3e) = CONST 
    0x101: v101 = EQ vfc(0xdd62ed3e), v34
    0x2365c: v2365c(0x2fe5c) = CONST 
    0x2367c: JUMPI v2365c(0x2fe5c), v101

    Begin block 0x2405c
    prev=[0x0, 0xfb], succ=[]
    =================================
    0x2407c: v2407c(0x106) = CONST 
    0x2409c: CALLPRIVATE v2407c(0x106)

    Begin block 0x2fe5c
    prev=[0xfb], succ=[]
    =================================
    0x2fe7c: v2fe7c(0x3b6) = CONST 
    0x2fe9c: CALLPRIVATE v2fe7c(0x3b6)

    Begin block 0x2f45c
    prev=[0xf0], succ=[]
    =================================
    0x2f47c: v2f47c(0x394) = CONST 
    0x2f49c: CALLPRIVATE v2f47c(0x394)

    Begin block 0x2ea5c
    prev=[0xe5], succ=[]
    =================================
    0x2ea7c: v2ea7c(0x381) = CONST 
    0x2ea9c: CALLPRIVATE v2ea7c(0x381)

    Begin block 0x2e05c
    prev=[0xda], succ=[]
    =================================
    0x2e07c: v2e07c(0x362) = CONST 
    0x2e09c: CALLPRIVATE v2e07c(0x362)

    Begin block 0x2d65c
    prev=[0xcf], succ=[]
    =================================
    0x2d67c: v2d67c(0x340) = CONST 
    0x2d69c: CALLPRIVATE v2d67c(0x340)

    Begin block 0x2cc5c
    prev=[0xc4], succ=[]
    =================================
    0x2cc7c: v2cc7c(0x32d) = CONST 
    0x2cc9c: CALLPRIVATE v2cc7c(0x32d)

    Begin block 0x2c25c
    prev=[0xb9], succ=[]
    =================================
    0x2c27c: v2c27c(0x31a) = CONST 
    0x2c29c: CALLPRIVATE v2c27c(0x31a)

    Begin block 0x2b85c
    prev=[0xae], succ=[]
    =================================
    0x2b87c: v2b87c(0x2f9) = CONST 
    0x2b89c: CALLPRIVATE v2b87c(0x2f9)

    Begin block 0x2ae5c
    prev=[0xa3], succ=[]
    =================================
    0x2ae7c: v2ae7c(0x2e6) = CONST 
    0x2ae9c: CALLPRIVATE v2ae7c(0x2e6)

    Begin block 0x2a45c
    prev=[0x98], succ=[]
    =================================
    0x2a47c: v2a47c(0x2c7) = CONST 
    0x2a49c: CALLPRIVATE v2a47c(0x2c7)

    Begin block 0x29a5c
    prev=[0x8d], succ=[]
    =================================
    0x29a7c: v29a7c(0x298) = CONST 
    0x29a9c: CALLPRIVATE v29a7c(0x298)

    Begin block 0x2905c
    prev=[0x82], succ=[]
    =================================
    0x2907c: v2907c(0x276) = CONST 
    0x2909c: CALLPRIVATE v2907c(0x276)

    Begin block 0x2865c
    prev=[0x77], succ=[]
    =================================
    0x2867c: v2867c(0x254) = CONST 
    0x2869c: CALLPRIVATE v2867c(0x254)

    Begin block 0x27c5c
    prev=[0x6c], succ=[]
    =================================
    0x27c7c: v27c7c(0x22b) = CONST 
    0x27c9c: CALLPRIVATE v27c7c(0x22b)

    Begin block 0x2725c
    prev=[0x61], succ=[]
    =================================
    0x2727c: v2727c(0x203) = CONST 
    0x2729c: CALLPRIVATE v2727c(0x203)

    Begin block 0x2685c
    prev=[0x56], succ=[]
    =================================
    0x2687c: v2687c(0x1de) = CONST 
    0x2689c: CALLPRIVATE v2687c(0x1de)

    Begin block 0x25e5c
    prev=[0x4b], succ=[]
    =================================
    0x25e7c: v25e7c(0x1bc) = CONST 
    0x25e9c: CALLPRIVATE v25e7c(0x1bc)

    Begin block 0x2545c
    prev=[0x40], succ=[]
    =================================
    0x2547c: v2547c(0x132) = CONST 
    0x2549c: CALLPRIVATE v2547c(0x132)

    Begin block 0x24a5c
    prev=[0xd], succ=[]
    =================================
    0x24a7c: v24a7c(0x10b) = CONST 
    0x24a9c: CALLPRIVATE v24a7c(0x10b)

}

function fallback()() public {
    Begin block 0x106
    prev=[], succ=[]
    =================================
    0x107: v107(0x0) = CONST 
    0x10a: REVERT v107(0x0), v107(0x0)

}

function mintingFinished()() public {
    Begin block 0x10b
    prev=[], succ=[0x112, 0x116]
    =================================
    0x10c: v10c = CALLVALUE 
    0x10d: v10d = ISZERO v10c
    0x10e: v10e(0x116) = CONST 
    0x111: JUMPI v10e(0x116), v10d

    Begin block 0x112
    prev=[0x10b], succ=[]
    =================================
    0x112: v112(0x0) = CONST 
    0x115: REVERT v112(0x0), v112(0x0)

    Begin block 0x116
    prev=[0x10b], succ=[0x3db]
    =================================
    0x117: v117(0x85ac) = CONST 
    0x11a: v11a(0x3db) = CONST 
    0x11d: JUMP v11a(0x3db)

    Begin block 0x3db
    prev=[0x116], succ=[0x85ac]
    =================================
    0x3dc: v3dc(0x4) = CONST 
    0x3de: v3de = SLOAD v3dc(0x4)
    0x3df: v3df(0xa0) = CONST 
    0x3e1: v3e1(0x2) = CONST 
    0x3e3: v3e3(0x10000000000000000000000000000000000000000) = EXP v3e1(0x2), v3df(0xa0)
    0x3e5: v3e5 = DIV v3de, v3e3(0x10000000000000000000000000000000000000000)
    0x3e6: v3e6(0xff) = CONST 
    0x3e8: v3e8 = AND v3e6(0xff), v3e5
    0x3ea: JUMP v117(0x85ac)

    Begin block 0x85ac
    prev=[0x3db], succ=[]
    =================================
    0x85ad: v85ad(0x40) = CONST 
    0x85af: v85af = MLOAD v85ad(0x40)
    0x85b1: v85b1 = ISZERO v3e8
    0x85b2: v85b2 = ISZERO v85b1
    0x85b4: MSTORE v85af, v85b2
    0x85b5: v85b5(0x20) = CONST 
    0x85b7: v85b7 = ADD v85b5(0x20), v85af
    0x85b8: v85b8(0x40) = CONST 
    0x85ba: v85ba = MLOAD v85b8(0x40)
    0x85bd: v85bd = SUB v85b7, v85ba
    0x85bf: RETURN v85ba, v85bd

}

function name()() public {
    Begin block 0x132
    prev=[], succ=[0x139, 0x13d]
    =================================
    0x133: v133 = CALLVALUE 
    0x134: v134 = ISZERO v133
    0x135: v135(0x13d) = CONST 
    0x138: JUMPI v135(0x13d), v134

    Begin block 0x139
    prev=[0x132], succ=[]
    =================================
    0x139: v139(0x0) = CONST 
    0x13c: REVERT v139(0x0), v139(0x0)

    Begin block 0x13d
    prev=[0x132], succ=[0x3eb]
    =================================
    0x13e: v13e(0x85df) = CONST 
    0x141: v141(0x3eb) = CONST 
    0x144: JUMP v141(0x3eb)

    Begin block 0x3eb
    prev=[0x13d], succ=[0x85df]
    =================================
    0x3ec: v3ec(0x40) = CONST 
    0x3ef: v3ef = MLOAD v3ec(0x40)
    0x3f2: v3f2 = ADD v3ef, v3ec(0x40)
    0x3f3: v3f3(0x40) = CONST 
    0x3f5: MSTORE v3f3(0x40), v3f2
    0x3f6: v3f6(0xa) = CONST 
    0x3f9: MSTORE v3ef, v3f6(0xa)
    0x3fa: v3fa(0x4d63466c79546f6b656e00000000000000000000000000000000000000000000) = CONST 
    0x41b: v41b(0x20) = CONST 
    0x41e: v41e = ADD v3ef, v41b(0x20)
    0x41f: MSTORE v41e, v3fa(0x4d63466c79546f6b656e00000000000000000000000000000000000000000000)
    0x421: JUMP v13e(0x85df)

    Begin block 0x85df
    prev=[0x3eb], succ=[0x1690x132]
    =================================
    0x85e0: v85e0(0x40) = CONST 
    0x85e2: v85e2 = MLOAD v85e0(0x40)
    0x85e3: v85e3(0x20) = CONST 
    0x85e7: MSTORE v85e2, v85e3(0x20)
    0x85eb: v85eb = ADD v85e2, v85e3(0x20)
    0x85ef: v85ef = MLOAD v3ef
    0x85f1: MSTORE v85eb, v85ef
    0x85f2: v85f2(0x20) = CONST 
    0x85f4: v85f4 = ADD v85f2(0x20), v85eb
    0x85f8: v85f8 = MLOAD v3ef
    0x85fa: v85fa(0x20) = CONST 
    0x85fc: v85fc = ADD v85fa(0x20), v3ef
    0x8601: v8601(0x0) = CONST 
    0x9f40: v9f40(0x169) = CONST 
    0x9f60: JUMP v9f40(0x169)

    Begin block 0x1690x132
    prev=[0x85df, 0x1720x132], succ=[0x1720x132, 0x1810x132]
    =================================
    0x1690x132_0x0: v169132_0 = PHI v8601(0x0), v13217c
    0x16c0x132: v13216c = LT v169132_0, v85f8
    0x16d0x132: v13216d = ISZERO v13216c
    0x16e0x132: v13216e(0x181) = CONST 
    0x1710x132: JUMPI v13216e(0x181), v13216d

    Begin block 0x1720x132
    prev=[0x1690x132], succ=[0x1690x132]
    =================================
    0x1720x132_0x0: v172132_0 = PHI v8601(0x0), v13217c
    0x1740x132: v132174 = ADD v85fc, v172132_0
    0x1750x132: v132175 = MLOAD v132174
    0x1780x132: v132178 = ADD v172132_0, v85f4
    0x1790x132: MSTORE v132178, v132175
    0x17a0x132: v13217a(0x20) = CONST 
    0x17c0x132: v13217c = ADD v13217a(0x20), v172132_0
    0x17d0x132: v13217d(0x169) = CONST 
    0x1800x132: JUMP v13217d(0x169)

    Begin block 0x1810x132
    prev=[0x1690x132], succ=[0x1950x132, 0x1ae0x132]
    =================================
    0x18a0x132: v13218a = ADD v85f8, v85f4
    0x18c0x132: v13218c(0x1f) = CONST 
    0x18e0x132: v13218e = AND v13218c(0x1f), v85f8
    0x1900x132: v132190 = ISZERO v13218e
    0x1910x132: v132191(0x1ae) = CONST 
    0x1940x132: JUMPI v132191(0x1ae), v132190

    Begin block 0x1950x132
    prev=[0x1810x132], succ=[0x1ae0x132]
    =================================
    0x1970x132: v132197 = SUB v13218a, v13218e
    0x1990x132: v132199 = MLOAD v132197
    0x19a0x132: v13219a(0x1) = CONST 
    0x19d0x132: v13219d(0x20) = CONST 
    0x19f0x132: v13219f = SUB v13219d(0x20), v13218e
    0x1a00x132: v1321a0(0x100) = CONST 
    0x1a30x132: v1321a3 = EXP v1321a0(0x100), v13219f
    0x1a40x132: v1321a4 = SUB v1321a3, v13219a(0x1)
    0x1a50x132: v1321a5 = NOT v1321a4
    0x1a60x132: v1321a6 = AND v1321a5, v132199
    0x1a80x132: MSTORE v132197, v1321a6
    0x1a90x132: v1321a9(0x20) = CONST 
    0x1ab0x132: v1321ab = ADD v1321a9(0x20), v132197
    0x24a60x132: v13224a6(0x1ae) = CONST 
    0x24c60x132: JUMP v13224a6(0x1ae)

    Begin block 0x1ae0x132
    prev=[0x1810x132, 0x1950x132], succ=[]
    =================================
    0x1ae0x132_0x1: v1ae132_1 = PHI v13218a, v1321ab
    0x1b40x132: v1321b4(0x40) = CONST 
    0x1b60x132: v1321b6 = MLOAD v1321b4(0x40)
    0x1b90x132: v1321b9 = SUB v1ae132_1, v1321b6
    0x1bb0x132: RETURN v1321b6, v1321b9

}

function approve(address,uint256)() public {
    Begin block 0x1bc
    prev=[], succ=[0x1c3, 0x1c7]
    =================================
    0x1bd: v1bd = CALLVALUE 
    0x1be: v1be = ISZERO v1bd
    0x1bf: v1bf(0x1c7) = CONST 
    0x1c2: JUMPI v1bf(0x1c7), v1be

    Begin block 0x1c3
    prev=[0x1bc], succ=[]
    =================================
    0x1c3: v1c3(0x0) = CONST 
    0x1c6: REVERT v1c3(0x0), v1c3(0x0)

    Begin block 0x1c7
    prev=[0x1bc], succ=[0x422]
    =================================
    0x1c8: v1c8(0x9f80) = CONST 
    0x1cb: v1cb(0x1) = CONST 
    0x1cd: v1cd(0xa0) = CONST 
    0x1cf: v1cf(0x2) = CONST 
    0x1d1: v1d1(0x10000000000000000000000000000000000000000) = EXP v1cf(0x2), v1cd(0xa0)
    0x1d2: v1d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d1(0x10000000000000000000000000000000000000000), v1cb(0x1)
    0x1d3: v1d3(0x4) = CONST 
    0x1d5: v1d5 = CALLDATALOAD v1d3(0x4)
    0x1d6: v1d6 = AND v1d5, v1d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d7: v1d7(0x24) = CONST 
    0x1d9: v1d9 = CALLDATALOAD v1d7(0x24)
    0x1da: v1da(0x422) = CONST 
    0x1dd: JUMP v1da(0x422)

    Begin block 0x422
    prev=[0x1c7], succ=[0x9f80]
    =================================
    0x423: v423(0x1) = CONST 
    0x425: v425(0xa0) = CONST 
    0x427: v427(0x2) = CONST 
    0x429: v429(0x10000000000000000000000000000000000000000) = EXP v427(0x2), v425(0xa0)
    0x42a: v42a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v429(0x10000000000000000000000000000000000000000), v423(0x1)
    0x42b: v42b = CALLER 
    0x42d: v42d = AND v42a(0xffffffffffffffffffffffffffffffffffffffff), v42b
    0x42e: v42e(0x0) = CONST 
    0x432: MSTORE v42e(0x0), v42d
    0x433: v433(0x2) = CONST 
    0x435: v435(0x20) = CONST 
    0x439: MSTORE v435(0x20), v433(0x2)
    0x43a: v43a(0x40) = CONST 
    0x43e: v43e = SHA3 v42e(0x0), v43a(0x40)
    0x441: v441 = AND v1d6, v42a(0xffffffffffffffffffffffffffffffffffffffff)
    0x444: MSTORE v42e(0x0), v441
    0x448: MSTORE v435(0x20), v43e
    0x44b: v44b = SHA3 v42e(0x0), v43a(0x40)
    0x44e: SSTORE v44b, v1d9
    0x453: v453(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x477: v477 = MLOAD v43a(0x40)
    0x47a: MSTORE v477, v1d9
    0x47b: v47b(0x20) = CONST 
    0x47d: v47d = ADD v47b(0x20), v477
    0x47e: v47e(0x40) = CONST 
    0x480: v480 = MLOAD v47e(0x40)
    0x483: v483 = SUB v47d, v480
    0x485: LOG3 v480, v483, v453(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v42d, v441
    0x487: v487(0x1) = CONST 
    0x48d: JUMP v1c8(0x9f80)

    Begin block 0x9f80
    prev=[0x422], succ=[]
    =================================
    0x9f81: v9f81(0x40) = CONST 
    0x9f83: v9f83 = MLOAD v9f81(0x40)
    0x9f85: v9f85 = ISZERO v487(0x1)
    0x9f86: v9f86 = ISZERO v9f85
    0x9f88: MSTORE v9f83, v9f86
    0x9f89: v9f89(0x20) = CONST 
    0x9f8b: v9f8b = ADD v9f89(0x20), v9f83
    0x9f8c: v9f8c(0x40) = CONST 
    0x9f8e: v9f8e = MLOAD v9f8c(0x40)
    0x9f91: v9f91 = SUB v9f8b, v9f8e
    0x9f93: RETURN v9f8e, v9f91

}

function totalSupply()() public {
    Begin block 0x1de
    prev=[], succ=[0x1e5, 0x1e9]
    =================================
    0x1df: v1df = CALLVALUE 
    0x1e0: v1e0 = ISZERO v1df
    0x1e1: v1e1(0x1e9) = CONST 
    0x1e4: JUMPI v1e1(0x1e9), v1e0

    Begin block 0x1e5
    prev=[0x1de], succ=[]
    =================================
    0x1e5: v1e5(0x0) = CONST 
    0x1e8: REVERT v1e5(0x0), v1e5(0x0)

    Begin block 0x1e9
    prev=[0x1de], succ=[0x48e]
    =================================
    0x1ea: v1ea(0x9fb3) = CONST 
    0x1ed: v1ed(0x48e) = CONST 
    0x1f0: JUMP v1ed(0x48e)

    Begin block 0x48e
    prev=[0x1e9], succ=[0x9fb3]
    =================================
    0x48f: v48f(0x1) = CONST 
    0x491: v491 = SLOAD v48f(0x1)
    0x493: JUMP v1ea(0x9fb3)

    Begin block 0x9fb3
    prev=[0x48e], succ=[]
    =================================
    0x9fb4: v9fb4(0x40) = CONST 
    0x9fb6: v9fb6 = MLOAD v9fb4(0x40)
    0x9fb9: MSTORE v9fb6, v491
    0x9fba: v9fba(0x20) = CONST 
    0x9fbc: v9fbc = ADD v9fba(0x20), v9fb6
    0x9fbd: v9fbd(0x40) = CONST 
    0x9fbf: v9fbf = MLOAD v9fbd(0x40)
    0x9fc2: v9fc2 = SUB v9fbc, v9fbf
    0x9fc4: RETURN v9fbf, v9fc2

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x203
    prev=[], succ=[0x20a, 0x20e]
    =================================
    0x204: v204 = CALLVALUE 
    0x205: v205 = ISZERO v204
    0x206: v206(0x20e) = CONST 
    0x209: JUMPI v206(0x20e), v205

    Begin block 0x20a
    prev=[0x203], succ=[]
    =================================
    0x20a: v20a(0x0) = CONST 
    0x20d: REVERT v20a(0x0), v20a(0x0)

    Begin block 0x20e
    prev=[0x203], succ=[0x9fe4]
    =================================
    0x20f: v20f(0x9fe4) = CONST 
    0x212: v212(0x1) = CONST 
    0x214: v214(0xa0) = CONST 
    0x216: v216(0x2) = CONST 
    0x218: v218(0x10000000000000000000000000000000000000000) = EXP v216(0x2), v214(0xa0)
    0x219: v219(0xffffffffffffffffffffffffffffffffffffffff) = SUB v218(0x10000000000000000000000000000000000000000), v212(0x1)
    0x21a: v21a(0x4) = CONST 
    0x21c: v21c = CALLDATALOAD v21a(0x4)
    0x21e: v21e = AND v219(0xffffffffffffffffffffffffffffffffffffffff), v21c
    0x220: v220(0x24) = CONST 
    0x222: v222 = CALLDATALOAD v220(0x24)
    0x223: v223 = AND v222, v219(0xffffffffffffffffffffffffffffffffffffffff)
    0x224: v224(0x44) = CONST 
    0x226: v226 = CALLDATALOAD v224(0x44)
    0x227: v227(0x494) = CONST 
    0x22a: v22a_0 = CALLPRIVATE v227(0x494), v226, v223, v21e, v20f(0x9fe4)

    Begin block 0x9fe4
    prev=[0x20e], succ=[]
    =================================
    0x9fe5: v9fe5(0x40) = CONST 
    0x9fe7: v9fe7 = MLOAD v9fe5(0x40)
    0x9fe9: v9fe9 = ISZERO v22a_0
    0x9fea: v9fea = ISZERO v9fe9
    0x9fec: MSTORE v9fe7, v9fea
    0x9fed: v9fed(0x20) = CONST 
    0x9fef: v9fef = ADD v9fed(0x20), v9fe7
    0x9ff0: v9ff0(0x40) = CONST 
    0x9ff2: v9ff2 = MLOAD v9ff0(0x40)
    0x9ff5: v9ff5 = SUB v9fef, v9ff2
    0x9ff7: RETURN v9ff2, v9ff5

}

function decimals()() public {
    Begin block 0x22b
    prev=[], succ=[0x232, 0x236]
    =================================
    0x22c: v22c = CALLVALUE 
    0x22d: v22d = ISZERO v22c
    0x22e: v22e(0x236) = CONST 
    0x231: JUMPI v22e(0x236), v22d

    Begin block 0x232
    prev=[0x22b], succ=[]
    =================================
    0x232: v232(0x0) = CONST 
    0x235: REVERT v232(0x0), v232(0x0)

    Begin block 0x236
    prev=[0x22b], succ=[0x4e5]
    =================================
    0x237: v237(0x23e) = CONST 
    0x23a: v23a(0x4e5) = CONST 
    0x23d: JUMP v23a(0x4e5)

    Begin block 0x4e5
    prev=[0x236], succ=[0x23e]
    =================================
    0x4e6: v4e6(0x12) = CONST 
    0x4e9: JUMP v237(0x23e)

    Begin block 0x23e
    prev=[0x4e5], succ=[]
    =================================
    0x23f: v23f(0x40) = CONST 
    0x241: v241 = MLOAD v23f(0x40)
    0x242: v242(0xff) = CONST 
    0x246: v246 = AND v4e6(0x12), v242(0xff)
    0x248: MSTORE v241, v246
    0x249: v249(0x20) = CONST 
    0x24b: v24b = ADD v249(0x20), v241
    0x24c: v24c(0x40) = CONST 
    0x24e: v24e = MLOAD v24c(0x40)
    0x251: v251 = SUB v24b, v24e
    0x253: RETURN v24e, v251

}

function mint(address,uint256)() public {
    Begin block 0x254
    prev=[], succ=[0x25b, 0x25f]
    =================================
    0x255: v255 = CALLVALUE 
    0x256: v256 = ISZERO v255
    0x257: v257(0x25f) = CONST 
    0x25a: JUMPI v257(0x25f), v256

    Begin block 0x25b
    prev=[0x254], succ=[]
    =================================
    0x25b: v25b(0x0) = CONST 
    0x25e: REVERT v25b(0x0), v25b(0x0)

    Begin block 0x25f
    prev=[0x254], succ=[0x4ea]
    =================================
    0x260: v260(0xa017) = CONST 
    0x263: v263(0x1) = CONST 
    0x265: v265(0xa0) = CONST 
    0x267: v267(0x2) = CONST 
    0x269: v269(0x10000000000000000000000000000000000000000) = EXP v267(0x2), v265(0xa0)
    0x26a: v26a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v269(0x10000000000000000000000000000000000000000), v263(0x1)
    0x26b: v26b(0x4) = CONST 
    0x26d: v26d = CALLDATALOAD v26b(0x4)
    0x26e: v26e = AND v26d, v26a(0xffffffffffffffffffffffffffffffffffffffff)
    0x26f: v26f(0x24) = CONST 
    0x271: v271 = CALLDATALOAD v26f(0x24)
    0x272: v272(0x4ea) = CONST 
    0x275: JUMP v272(0x4ea)

    Begin block 0x4ea
    prev=[0x25f], succ=[0x504, 0x508]
    =================================
    0x4eb: v4eb(0x3) = CONST 
    0x4ed: v4ed = SLOAD v4eb(0x3)
    0x4ee: v4ee(0x0) = CONST 
    0x4f1: v4f1 = CALLER 
    0x4f2: v4f2(0x1) = CONST 
    0x4f4: v4f4(0xa0) = CONST 
    0x4f6: v4f6(0x2) = CONST 
    0x4f8: v4f8(0x10000000000000000000000000000000000000000) = EXP v4f6(0x2), v4f4(0xa0)
    0x4f9: v4f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f8(0x10000000000000000000000000000000000000000), v4f2(0x1)
    0x4fc: v4fc = AND v4f9(0xffffffffffffffffffffffffffffffffffffffff), v4f1
    0x4fe: v4fe = AND v4ed, v4f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ff: v4ff = EQ v4fe, v4fc
    0x500: v500(0x508) = CONST 
    0x503: JUMPI v500(0x508), v4ff

    Begin block 0x504
    prev=[0x4ea], succ=[]
    =================================
    0x504: v504(0x0) = CONST 
    0x507: REVERT v504(0x0), v504(0x0)

    Begin block 0x508
    prev=[0x4ea], succ=[0x51b, 0x51f]
    =================================
    0x509: v509(0x4) = CONST 
    0x50b: v50b = SLOAD v509(0x4)
    0x50c: v50c(0xa0) = CONST 
    0x50e: v50e(0x2) = CONST 
    0x510: v510(0x10000000000000000000000000000000000000000) = EXP v50e(0x2), v50c(0xa0)
    0x512: v512 = DIV v50b, v510(0x10000000000000000000000000000000000000000)
    0x513: v513(0xff) = CONST 
    0x515: v515 = AND v513(0xff), v512
    0x516: v516 = ISZERO v515
    0x517: v517(0x51f) = CONST 
    0x51a: JUMPI v517(0x51f), v516

    Begin block 0x51b
    prev=[0x508], succ=[]
    =================================
    0x51b: v51b(0x0) = CONST 
    0x51e: REVERT v51b(0x0), v51b(0x0)

    Begin block 0x51f
    prev=[0x508], succ=[0x532]
    =================================
    0x520: v520(0x1) = CONST 
    0x522: v522 = SLOAD v520(0x1)
    0x523: v523(0x532) = CONST 
    0x528: v528(0xffffffff) = CONST 
    0x52d: v52d(0xbe5) = CONST 
    0x530: v530(0xbe5) = AND v52d(0xbe5), v528(0xffffffff)
    0x531: v531_0 = CALLPRIVATE v530(0xbe5), v271, v522, v523(0x532)

    Begin block 0x532
    prev=[0x51f], succ=[0x55e]
    =================================
    0x533: v533(0x1) = CONST 
    0x535: SSTORE v533(0x1), v531_0
    0x536: v536(0x1) = CONST 
    0x538: v538(0xa0) = CONST 
    0x53a: v53a(0x2) = CONST 
    0x53c: v53c(0x10000000000000000000000000000000000000000) = EXP v53a(0x2), v538(0xa0)
    0x53d: v53d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53c(0x10000000000000000000000000000000000000000), v536(0x1)
    0x53f: v53f = AND v26e, v53d(0xffffffffffffffffffffffffffffffffffffffff)
    0x540: v540(0x0) = CONST 
    0x544: MSTORE v540(0x0), v53f
    0x545: v545(0x20) = CONST 
    0x549: MSTORE v545(0x20), v540(0x0)
    0x54a: v54a(0x40) = CONST 
    0x54d: v54d = SHA3 v540(0x0), v54a(0x40)
    0x54e: v54e = SLOAD v54d
    0x54f: v54f(0x55e) = CONST 
    0x554: v554(0xffffffff) = CONST 
    0x559: v559(0xbe5) = CONST 
    0x55c: v55c(0xbe5) = AND v559(0xbe5), v554(0xffffffff)
    0x55d: v55d_0 = CALLPRIVATE v55c(0xbe5), v271, v54e, v54f(0x55e)

    Begin block 0x55e
    prev=[0x532], succ=[0xa017]
    =================================
    0x55f: v55f(0x1) = CONST 
    0x561: v561(0xa0) = CONST 
    0x563: v563(0x2) = CONST 
    0x565: v565(0x10000000000000000000000000000000000000000) = EXP v563(0x2), v561(0xa0)
    0x566: v566(0xffffffffffffffffffffffffffffffffffffffff) = SUB v565(0x10000000000000000000000000000000000000000), v55f(0x1)
    0x568: v568 = AND v26e, v566(0xffffffffffffffffffffffffffffffffffffffff)
    0x569: v569(0x0) = CONST 
    0x56d: MSTORE v569(0x0), v568
    0x56e: v56e(0x20) = CONST 
    0x572: MSTORE v56e(0x20), v569(0x0)
    0x573: v573(0x40) = CONST 
    0x578: v578 = SHA3 v569(0x0), v573(0x40)
    0x57c: SSTORE v578, v55d_0
    0x57e: v57e(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x5a2: v5a2 = MLOAD v573(0x40)
    0x5a5: MSTORE v5a2, v271
    0x5a6: v5a6(0x20) = CONST 
    0x5a8: v5a8 = ADD v5a6(0x20), v5a2
    0x5a9: v5a9(0x40) = CONST 
    0x5ab: v5ab = MLOAD v5a9(0x40)
    0x5ae: v5ae = SUB v5a8, v5ab
    0x5b0: LOG2 v5ab, v5ae, v57e(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v568
    0x5b1: v5b1(0x1) = CONST 
    0x5b3: v5b3(0xa0) = CONST 
    0x5b5: v5b5(0x2) = CONST 
    0x5b7: v5b7(0x10000000000000000000000000000000000000000) = EXP v5b5(0x2), v5b3(0xa0)
    0x5b8: v5b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b7(0x10000000000000000000000000000000000000000), v5b1(0x1)
    0x5ba: v5ba = AND v26e, v5b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x5bb: v5bb(0x0) = CONST 
    0x5bd: v5bd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x5df: v5df(0x40) = CONST 
    0x5e1: v5e1 = MLOAD v5df(0x40)
    0x5e4: MSTORE v5e1, v271
    0x5e5: v5e5(0x20) = CONST 
    0x5e7: v5e7 = ADD v5e5(0x20), v5e1
    0x5e8: v5e8(0x40) = CONST 
    0x5ea: v5ea = MLOAD v5e8(0x40)
    0x5ed: v5ed = SUB v5e7, v5ea
    0x5ef: LOG3 v5ea, v5ed, v5bd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v5bb(0x0), v5ba
    0x5f1: v5f1(0x1) = CONST 
    0x5f7: JUMP v260(0xa017)

    Begin block 0xa017
    prev=[0x55e], succ=[]
    =================================
    0xa018: va018(0x40) = CONST 
    0xa01a: va01a = MLOAD va018(0x40)
    0xa01c: va01c = ISZERO v5f1(0x1)
    0xa01d: va01d = ISZERO va01c
    0xa01f: MSTORE va01a, va01d
    0xa020: va020(0x20) = CONST 
    0xa022: va022 = ADD va020(0x20), va01a
    0xa023: va023(0x40) = CONST 
    0xa025: va025 = MLOAD va023(0x40)
    0xa028: va028 = SUB va022, va025
    0xa02a: RETURN va025, va028

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x276
    prev=[], succ=[0x27d, 0x281]
    =================================
    0x277: v277 = CALLVALUE 
    0x278: v278 = ISZERO v277
    0x279: v279(0x281) = CONST 
    0x27c: JUMPI v279(0x281), v278

    Begin block 0x27d
    prev=[0x276], succ=[]
    =================================
    0x27d: v27d(0x0) = CONST 
    0x280: REVERT v27d(0x0), v27d(0x0)

    Begin block 0x281
    prev=[0x276], succ=[0x5f8]
    =================================
    0x282: v282(0xa04a) = CONST 
    0x285: v285(0x1) = CONST 
    0x287: v287(0xa0) = CONST 
    0x289: v289(0x2) = CONST 
    0x28b: v28b(0x10000000000000000000000000000000000000000) = EXP v289(0x2), v287(0xa0)
    0x28c: v28c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28b(0x10000000000000000000000000000000000000000), v285(0x1)
    0x28d: v28d(0x4) = CONST 
    0x28f: v28f = CALLDATALOAD v28d(0x4)
    0x290: v290 = AND v28f, v28c(0xffffffffffffffffffffffffffffffffffffffff)
    0x291: v291(0x24) = CONST 
    0x293: v293 = CALLDATALOAD v291(0x24)
    0x294: v294(0x5f8) = CONST 
    0x297: JUMP v294(0x5f8)

    Begin block 0x5f8
    prev=[0x281], succ=[0x629, 0x655]
    =================================
    0x5f9: v5f9(0x1) = CONST 
    0x5fb: v5fb(0xa0) = CONST 
    0x5fd: v5fd(0x2) = CONST 
    0x5ff: v5ff(0x10000000000000000000000000000000000000000) = EXP v5fd(0x2), v5fb(0xa0)
    0x600: v600(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ff(0x10000000000000000000000000000000000000000), v5f9(0x1)
    0x601: v601 = CALLER 
    0x603: v603 = AND v600(0xffffffffffffffffffffffffffffffffffffffff), v601
    0x604: v604(0x0) = CONST 
    0x608: MSTORE v604(0x0), v603
    0x609: v609(0x2) = CONST 
    0x60b: v60b(0x20) = CONST 
    0x60f: MSTORE v60b(0x20), v609(0x2)
    0x610: v610(0x40) = CONST 
    0x614: v614 = SHA3 v604(0x0), v610(0x40)
    0x617: v617 = AND v290, v600(0xffffffffffffffffffffffffffffffffffffffff)
    0x619: MSTORE v604(0x0), v617
    0x61c: MSTORE v60b(0x20), v614
    0x61f: v61f = SHA3 v604(0x0), v610(0x40)
    0x620: v620 = SLOAD v61f
    0x623: v623 = GT v293, v620
    0x624: v624 = ISZERO v623
    0x625: v625(0x655) = CONST 
    0x628: JUMPI v625(0x655), v624

    Begin block 0x629
    prev=[0x5f8], succ=[0x68c]
    =================================
    0x629: v629(0x1) = CONST 
    0x62b: v62b(0xa0) = CONST 
    0x62d: v62d(0x2) = CONST 
    0x62f: v62f(0x10000000000000000000000000000000000000000) = EXP v62d(0x2), v62b(0xa0)
    0x630: v630(0xffffffffffffffffffffffffffffffffffffffff) = SUB v62f(0x10000000000000000000000000000000000000000), v629(0x1)
    0x631: v631 = CALLER 
    0x633: v633 = AND v630(0xffffffffffffffffffffffffffffffffffffffff), v631
    0x634: v634(0x0) = CONST 
    0x638: MSTORE v634(0x0), v633
    0x639: v639(0x2) = CONST 
    0x63b: v63b(0x20) = CONST 
    0x63f: MSTORE v63b(0x20), v639(0x2)
    0x640: v640(0x40) = CONST 
    0x644: v644 = SHA3 v634(0x0), v640(0x40)
    0x647: v647 = AND v290, v630(0xffffffffffffffffffffffffffffffffffffffff)
    0x649: MSTORE v634(0x0), v647
    0x64c: MSTORE v63b(0x20), v644
    0x64f: v64f = SHA3 v634(0x0), v640(0x40)
    0x650: SSTORE v64f, v634(0x0)
    0x651: v651(0x68c) = CONST 
    0x654: JUMP v651(0x68c)

    Begin block 0x68c
    prev=[0x629, 0x665], succ=[0xa04a]
    =================================
    0x68d: v68d(0x1) = CONST 
    0x68f: v68f(0xa0) = CONST 
    0x691: v691(0x2) = CONST 
    0x693: v693(0x10000000000000000000000000000000000000000) = EXP v691(0x2), v68f(0xa0)
    0x694: v694(0xffffffffffffffffffffffffffffffffffffffff) = SUB v693(0x10000000000000000000000000000000000000000), v68d(0x1)
    0x695: v695 = CALLER 
    0x697: v697 = AND v694(0xffffffffffffffffffffffffffffffffffffffff), v695
    0x698: v698(0x0) = CONST 
    0x69c: MSTORE v698(0x0), v697
    0x69d: v69d(0x2) = CONST 
    0x69f: v69f(0x20) = CONST 
    0x6a3: MSTORE v69f(0x20), v69d(0x2)
    0x6a4: v6a4(0x40) = CONST 
    0x6a8: v6a8 = SHA3 v698(0x0), v6a4(0x40)
    0x6ab: v6ab = AND v290, v694(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ae: MSTORE v698(0x0), v6ab
    0x6b2: MSTORE v69f(0x20), v6a8
    0x6b6: v6b6 = SHA3 v698(0x0), v6a4(0x40)
    0x6b7: v6b7 = SLOAD v6b6
    0x6b8: v6b8(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x6da: v6da = MLOAD v6a4(0x40)
    0x6dd: MSTORE v6da, v6b7
    0x6de: v6de(0x20) = CONST 
    0x6e0: v6e0 = ADD v6de(0x20), v6da
    0x6e1: v6e1(0x40) = CONST 
    0x6e3: v6e3 = MLOAD v6e1(0x40)
    0x6e6: v6e6 = SUB v6e0, v6e3
    0x6e8: LOG3 v6e3, v6e6, v6b8(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v697, v6ab
    0x6ea: v6ea(0x1) = CONST 
    0x6f1: JUMP v282(0xa04a)

    Begin block 0xa04a
    prev=[0x68c], succ=[]
    =================================
    0xa04b: va04b(0x40) = CONST 
    0xa04d: va04d = MLOAD va04b(0x40)
    0xa04f: va04f = ISZERO v6ea(0x1)
    0xa050: va050 = ISZERO va04f
    0xa052: MSTORE va04d, va050
    0xa053: va053(0x20) = CONST 
    0xa055: va055 = ADD va053(0x20), va04d
    0xa056: va056(0x40) = CONST 
    0xa058: va058 = MLOAD va056(0x40)
    0xa05b: va05b = SUB va055, va058
    0xa05d: RETURN va058, va05b

    Begin block 0x655
    prev=[0x5f8], succ=[0x665]
    =================================
    0x656: v656(0x665) = CONST 
    0x65b: v65b(0xffffffff) = CONST 
    0x660: v660(0xbf4) = CONST 
    0x663: v663(0xbf4) = AND v660(0xbf4), v65b(0xffffffff)
    0x664: v664_0 = CALLPRIVATE v663(0xbf4), v293, v620, v656(0x665)

    Begin block 0x665
    prev=[0x655], succ=[0x68c]
    =================================
    0x666: v666(0x1) = CONST 
    0x668: v668(0xa0) = CONST 
    0x66a: v66a(0x2) = CONST 
    0x66c: v66c(0x10000000000000000000000000000000000000000) = EXP v66a(0x2), v668(0xa0)
    0x66d: v66d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66c(0x10000000000000000000000000000000000000000), v666(0x1)
    0x66e: v66e = CALLER 
    0x670: v670 = AND v66d(0xffffffffffffffffffffffffffffffffffffffff), v66e
    0x671: v671(0x0) = CONST 
    0x675: MSTORE v671(0x0), v670
    0x676: v676(0x2) = CONST 
    0x678: v678(0x20) = CONST 
    0x67c: MSTORE v678(0x20), v676(0x2)
    0x67d: v67d(0x40) = CONST 
    0x681: v681 = SHA3 v671(0x0), v67d(0x40)
    0x684: v684 = AND v290, v66d(0xffffffffffffffffffffffffffffffffffffffff)
    0x686: MSTORE v671(0x0), v684
    0x689: MSTORE v678(0x20), v681
    0x68a: v68a = SHA3 v671(0x0), v67d(0x40)
    0x68b: SSTORE v68a, v664_0
    0x38a6: v38a6(0x68c) = CONST 
    0x38c6: JUMP v38a6(0x68c)

}

function candidate()() public {
    Begin block 0x298
    prev=[], succ=[0x29f, 0x2a3]
    =================================
    0x299: v299 = CALLVALUE 
    0x29a: v29a = ISZERO v299
    0x29b: v29b(0x2a3) = CONST 
    0x29e: JUMPI v29b(0x2a3), v29a

    Begin block 0x29f
    prev=[0x298], succ=[]
    =================================
    0x29f: v29f(0x0) = CONST 
    0x2a2: REVERT v29f(0x0), v29f(0x0)

    Begin block 0x2a3
    prev=[0x298], succ=[0x6f2]
    =================================
    0x2a4: v2a4(0xa07d) = CONST 
    0x2a7: v2a7(0x6f2) = CONST 
    0x2aa: JUMP v2a7(0x6f2)

    Begin block 0x6f2
    prev=[0x2a3], succ=[0xa07d]
    =================================
    0x6f3: v6f3(0x4) = CONST 
    0x6f5: v6f5 = SLOAD v6f3(0x4)
    0x6f6: v6f6(0x1) = CONST 
    0x6f8: v6f8(0xa0) = CONST 
    0x6fa: v6fa(0x2) = CONST 
    0x6fc: v6fc(0x10000000000000000000000000000000000000000) = EXP v6fa(0x2), v6f8(0xa0)
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fc(0x10000000000000000000000000000000000000000), v6f6(0x1)
    0x6fe: v6fe = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6f5
    0x700: JUMP v2a4(0xa07d)

    Begin block 0xa07d
    prev=[0x6f2], succ=[]
    =================================
    0xa07e: va07e(0x40) = CONST 
    0xa080: va080 = MLOAD va07e(0x40)
    0xa081: va081(0x1) = CONST 
    0xa083: va083(0xa0) = CONST 
    0xa085: va085(0x2) = CONST 
    0xa087: va087(0x10000000000000000000000000000000000000000) = EXP va085(0x2), va083(0xa0)
    0xa088: va088(0xffffffffffffffffffffffffffffffffffffffff) = SUB va087(0x10000000000000000000000000000000000000000), va081(0x1)
    0xa08b: va08b = AND v6fe, va088(0xffffffffffffffffffffffffffffffffffffffff)
    0xa08d: MSTORE va080, va08b
    0xa08e: va08e(0x20) = CONST 
    0xa090: va090 = ADD va08e(0x20), va080
    0xa091: va091(0x40) = CONST 
    0xa093: va093 = MLOAD va091(0x40)
    0xa096: va096 = SUB va090, va093
    0xa098: RETURN va093, va096

}

function balanceOf(address)() public {
    Begin block 0x2c7
    prev=[], succ=[0x2ce, 0x2d2]
    =================================
    0x2c8: v2c8 = CALLVALUE 
    0x2c9: v2c9 = ISZERO v2c8
    0x2ca: v2ca(0x2d2) = CONST 
    0x2cd: JUMPI v2ca(0x2d2), v2c9

    Begin block 0x2ce
    prev=[0x2c7], succ=[]
    =================================
    0x2ce: v2ce(0x0) = CONST 
    0x2d1: REVERT v2ce(0x0), v2ce(0x0)

    Begin block 0x2d2
    prev=[0x2c7], succ=[0x701]
    =================================
    0x2d3: v2d3(0xa0b8) = CONST 
    0x2d6: v2d6(0x1) = CONST 
    0x2d8: v2d8(0xa0) = CONST 
    0x2da: v2da(0x2) = CONST 
    0x2dc: v2dc(0x10000000000000000000000000000000000000000) = EXP v2da(0x2), v2d8(0xa0)
    0x2dd: v2dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2dc(0x10000000000000000000000000000000000000000), v2d6(0x1)
    0x2de: v2de(0x4) = CONST 
    0x2e0: v2e0 = CALLDATALOAD v2de(0x4)
    0x2e1: v2e1 = AND v2e0, v2dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e2: v2e2(0x701) = CONST 
    0x2e5: JUMP v2e2(0x701)

    Begin block 0x701
    prev=[0x2d2], succ=[0xa0b8]
    =================================
    0x702: v702(0x1) = CONST 
    0x704: v704(0xa0) = CONST 
    0x706: v706(0x2) = CONST 
    0x708: v708(0x10000000000000000000000000000000000000000) = EXP v706(0x2), v704(0xa0)
    0x709: v709(0xffffffffffffffffffffffffffffffffffffffff) = SUB v708(0x10000000000000000000000000000000000000000), v702(0x1)
    0x70a: v70a = AND v709(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0x70b: v70b(0x0) = CONST 
    0x70f: MSTORE v70b(0x0), v70a
    0x710: v710(0x20) = CONST 
    0x714: MSTORE v710(0x20), v70b(0x0)
    0x715: v715(0x40) = CONST 
    0x718: v718 = SHA3 v70b(0x0), v715(0x40)
    0x719: v719 = SLOAD v718
    0x71b: JUMP v2d3(0xa0b8)

    Begin block 0xa0b8
    prev=[0x701], succ=[]
    =================================
    0xa0b9: va0b9(0x40) = CONST 
    0xa0bb: va0bb = MLOAD va0b9(0x40)
    0xa0be: MSTORE va0bb, v719
    0xa0bf: va0bf(0x20) = CONST 
    0xa0c1: va0c1 = ADD va0bf(0x20), va0bb
    0xa0c2: va0c2(0x40) = CONST 
    0xa0c4: va0c4 = MLOAD va0c2(0x40)
    0xa0c7: va0c7 = SUB va0c1, va0c4
    0xa0c9: RETURN va0c4, va0c7

}

function finishMinting()() public {
    Begin block 0x2e6
    prev=[], succ=[0x2ed, 0x2f1]
    =================================
    0x2e7: v2e7 = CALLVALUE 
    0x2e8: v2e8 = ISZERO v2e7
    0x2e9: v2e9(0x2f1) = CONST 
    0x2ec: JUMPI v2e9(0x2f1), v2e8

    Begin block 0x2ed
    prev=[0x2e6], succ=[]
    =================================
    0x2ed: v2ed(0x0) = CONST 
    0x2f0: REVERT v2ed(0x0), v2ed(0x0)

    Begin block 0x2f1
    prev=[0x2e6], succ=[0x71c]
    =================================
    0x2f2: v2f2(0xa0e9) = CONST 
    0x2f5: v2f5(0x71c) = CONST 
    0x2f8: JUMP v2f5(0x71c)

    Begin block 0x71c
    prev=[0x2f1], succ=[0x736, 0x73a]
    =================================
    0x71d: v71d(0x3) = CONST 
    0x71f: v71f = SLOAD v71d(0x3)
    0x720: v720(0x0) = CONST 
    0x723: v723 = CALLER 
    0x724: v724(0x1) = CONST 
    0x726: v726(0xa0) = CONST 
    0x728: v728(0x2) = CONST 
    0x72a: v72a(0x10000000000000000000000000000000000000000) = EXP v728(0x2), v726(0xa0)
    0x72b: v72b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72a(0x10000000000000000000000000000000000000000), v724(0x1)
    0x72e: v72e = AND v72b(0xffffffffffffffffffffffffffffffffffffffff), v723
    0x730: v730 = AND v71f, v72b(0xffffffffffffffffffffffffffffffffffffffff)
    0x731: v731 = EQ v730, v72e
    0x732: v732(0x73a) = CONST 
    0x735: JUMPI v732(0x73a), v731

    Begin block 0x736
    prev=[0x71c], succ=[]
    =================================
    0x736: v736(0x0) = CONST 
    0x739: REVERT v736(0x0), v736(0x0)

    Begin block 0x73a
    prev=[0x71c], succ=[0x74d, 0x751]
    =================================
    0x73b: v73b(0x4) = CONST 
    0x73d: v73d = SLOAD v73b(0x4)
    0x73e: v73e(0xa0) = CONST 
    0x740: v740(0x2) = CONST 
    0x742: v742(0x10000000000000000000000000000000000000000) = EXP v740(0x2), v73e(0xa0)
    0x744: v744 = DIV v73d, v742(0x10000000000000000000000000000000000000000)
    0x745: v745(0xff) = CONST 
    0x747: v747 = AND v745(0xff), v744
    0x748: v748 = ISZERO v747
    0x749: v749(0x751) = CONST 
    0x74c: JUMPI v749(0x751), v748

    Begin block 0x74d
    prev=[0x73a], succ=[]
    =================================
    0x74d: v74d(0x0) = CONST 
    0x750: REVERT v74d(0x0), v74d(0x0)

    Begin block 0x751
    prev=[0x73a], succ=[0xa0e9]
    =================================
    0x752: v752(0x4) = CONST 
    0x755: v755 = SLOAD v752(0x4)
    0x756: v756(0xff0000000000000000000000000000000000000000) = CONST 
    0x76c: v76c(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v756(0xff0000000000000000000000000000000000000000)
    0x76d: v76d = AND v76c(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v755
    0x76e: v76e(0xa0) = CONST 
    0x770: v770(0x2) = CONST 
    0x772: v772(0x10000000000000000000000000000000000000000) = EXP v770(0x2), v76e(0xa0)
    0x773: v773 = OR v772(0x10000000000000000000000000000000000000000), v76d
    0x775: SSTORE v752(0x4), v773
    0x776: v776(0xae5184fba832cb2b1f702aca6117b8d265eaf03ad33eb133f19dde0f5920fa08) = CONST 
    0x797: v797(0x40) = CONST 
    0x799: v799 = MLOAD v797(0x40)
    0x79a: v79a(0x40) = CONST 
    0x79c: v79c = MLOAD v79a(0x40)
    0x79f: v79f = SUB v799, v79c
    0x7a1: LOG1 v79c, v79f, v776(0xae5184fba832cb2b1f702aca6117b8d265eaf03ad33eb133f19dde0f5920fa08)
    0x7a3: v7a3(0x1) = CONST 
    0x7a6: JUMP v2f2(0xa0e9)

    Begin block 0xa0e9
    prev=[0x751], succ=[]
    =================================
    0xa0ea: va0ea(0x40) = CONST 
    0xa0ec: va0ec = MLOAD va0ea(0x40)
    0xa0ee: va0ee = ISZERO v7a3(0x1)
    0xa0ef: va0ef = ISZERO va0ee
    0xa0f1: MSTORE va0ec, va0ef
    0xa0f2: va0f2(0x20) = CONST 
    0xa0f4: va0f4 = ADD va0f2(0x20), va0ec
    0xa0f5: va0f5(0x40) = CONST 
    0xa0f7: va0f7 = MLOAD va0f5(0x40)
    0xa0fa: va0fa = SUB va0f4, va0f7
    0xa0fc: RETURN va0f7, va0fa

}

function requestOwnership(address)() public {
    Begin block 0x2f9
    prev=[], succ=[0x300, 0x304]
    =================================
    0x2fa: v2fa = CALLVALUE 
    0x2fb: v2fb = ISZERO v2fa
    0x2fc: v2fc(0x304) = CONST 
    0x2ff: JUMPI v2fc(0x304), v2fb

    Begin block 0x300
    prev=[0x2f9], succ=[]
    =================================
    0x300: v300(0x0) = CONST 
    0x303: REVERT v300(0x0), v300(0x0)

    Begin block 0x304
    prev=[0x2f9], succ=[0x7a7]
    =================================
    0x305: v305(0xa11c) = CONST 
    0x308: v308(0x1) = CONST 
    0x30a: v30a(0xa0) = CONST 
    0x30c: v30c(0x2) = CONST 
    0x30e: v30e(0x10000000000000000000000000000000000000000) = EXP v30c(0x2), v30a(0xa0)
    0x30f: v30f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30e(0x10000000000000000000000000000000000000000), v308(0x1)
    0x310: v310(0x4) = CONST 
    0x312: v312 = CALLDATALOAD v310(0x4)
    0x313: v313 = AND v312, v30f(0xffffffffffffffffffffffffffffffffffffffff)
    0x314: v314(0x7a7) = CONST 
    0x317: JUMP v314(0x7a7)

    Begin block 0x7a7
    prev=[0x304], succ=[0x7be, 0x7c2]
    =================================
    0x7a8: v7a8(0x3) = CONST 
    0x7aa: v7aa = SLOAD v7a8(0x3)
    0x7ab: v7ab = CALLER 
    0x7ac: v7ac(0x1) = CONST 
    0x7ae: v7ae(0xa0) = CONST 
    0x7b0: v7b0(0x2) = CONST 
    0x7b2: v7b2(0x10000000000000000000000000000000000000000) = EXP v7b0(0x2), v7ae(0xa0)
    0x7b3: v7b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b2(0x10000000000000000000000000000000000000000), v7ac(0x1)
    0x7b6: v7b6 = AND v7b3(0xffffffffffffffffffffffffffffffffffffffff), v7ab
    0x7b8: v7b8 = AND v7aa, v7b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b9: v7b9 = EQ v7b8, v7b6
    0x7ba: v7ba(0x7c2) = CONST 
    0x7bd: JUMPI v7ba(0x7c2), v7b9

    Begin block 0x7be
    prev=[0x7a7], succ=[]
    =================================
    0x7be: v7be(0x0) = CONST 
    0x7c1: REVERT v7be(0x0), v7be(0x0)

    Begin block 0x7c2
    prev=[0x7a7], succ=[0x7d3, 0x7d7]
    =================================
    0x7c3: v7c3(0x1) = CONST 
    0x7c5: v7c5(0xa0) = CONST 
    0x7c7: v7c7(0x2) = CONST 
    0x7c9: v7c9(0x10000000000000000000000000000000000000000) = EXP v7c7(0x2), v7c5(0xa0)
    0x7ca: v7ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c9(0x10000000000000000000000000000000000000000), v7c3(0x1)
    0x7cc: v7cc = AND v313, v7ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x7cd: v7cd = ISZERO v7cc
    0x7ce: v7ce = ISZERO v7cd
    0x7cf: v7cf(0x7d7) = CONST 
    0x7d2: JUMPI v7cf(0x7d7), v7ce

    Begin block 0x7d3
    prev=[0x7c2], succ=[]
    =================================
    0x7d3: v7d3(0x0) = CONST 
    0x7d6: REVERT v7d3(0x0), v7d3(0x0)

    Begin block 0x7d7
    prev=[0x7c2], succ=[0xa11c]
    =================================
    0x7d8: v7d8(0x4) = CONST 
    0x7db: v7db = SLOAD v7d8(0x4)
    0x7dc: v7dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f1: v7f1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f2: v7f2 = AND v7f1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7db
    0x7f3: v7f3(0x1) = CONST 
    0x7f5: v7f5(0xa0) = CONST 
    0x7f7: v7f7(0x2) = CONST 
    0x7f9: v7f9(0x10000000000000000000000000000000000000000) = EXP v7f7(0x2), v7f5(0xa0)
    0x7fa: v7fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f9(0x10000000000000000000000000000000000000000), v7f3(0x1)
    0x7fe: v7fe = AND v7fa(0xffffffffffffffffffffffffffffffffffffffff), v313
    0x802: v802 = OR v7fe, v7f2
    0x804: SSTORE v7d8(0x4), v802
    0x805: JUMP v305(0xa11c)

    Begin block 0xa11c
    prev=[0x7d7], succ=[]
    =================================
    0xa11d: STOP 

}

function owner()() public {
    Begin block 0x31a
    prev=[], succ=[0x321, 0x325]
    =================================
    0x31b: v31b = CALLVALUE 
    0x31c: v31c = ISZERO v31b
    0x31d: v31d(0x325) = CONST 
    0x320: JUMPI v31d(0x325), v31c

    Begin block 0x321
    prev=[0x31a], succ=[]
    =================================
    0x321: v321(0x0) = CONST 
    0x324: REVERT v321(0x0), v321(0x0)

    Begin block 0x325
    prev=[0x31a], succ=[0x806]
    =================================
    0x326: v326(0xa13d) = CONST 
    0x329: v329(0x806) = CONST 
    0x32c: JUMP v329(0x806)

    Begin block 0x806
    prev=[0x325], succ=[0xa13d]
    =================================
    0x807: v807(0x3) = CONST 
    0x809: v809 = SLOAD v807(0x3)
    0x80a: v80a(0x1) = CONST 
    0x80c: v80c(0xa0) = CONST 
    0x80e: v80e(0x2) = CONST 
    0x810: v810(0x10000000000000000000000000000000000000000) = EXP v80e(0x2), v80c(0xa0)
    0x811: v811(0xffffffffffffffffffffffffffffffffffffffff) = SUB v810(0x10000000000000000000000000000000000000000), v80a(0x1)
    0x812: v812 = AND v811(0xffffffffffffffffffffffffffffffffffffffff), v809
    0x814: JUMP v326(0xa13d)

    Begin block 0xa13d
    prev=[0x806], succ=[]
    =================================
    0xa13e: va13e(0x40) = CONST 
    0xa140: va140 = MLOAD va13e(0x40)
    0xa141: va141(0x1) = CONST 
    0xa143: va143(0xa0) = CONST 
    0xa145: va145(0x2) = CONST 
    0xa147: va147(0x10000000000000000000000000000000000000000) = EXP va145(0x2), va143(0xa0)
    0xa148: va148(0xffffffffffffffffffffffffffffffffffffffff) = SUB va147(0x10000000000000000000000000000000000000000), va141(0x1)
    0xa14b: va14b = AND v812, va148(0xffffffffffffffffffffffffffffffffffffffff)
    0xa14d: MSTORE va140, va14b
    0xa14e: va14e(0x20) = CONST 
    0xa150: va150 = ADD va14e(0x20), va140
    0xa151: va151(0x40) = CONST 
    0xa153: va153 = MLOAD va151(0x40)
    0xa156: va156 = SUB va150, va153
    0xa158: RETURN va153, va156

}

function symbol()() public {
    Begin block 0x32d
    prev=[], succ=[0x334, 0x338]
    =================================
    0x32e: v32e = CALLVALUE 
    0x32f: v32f = ISZERO v32e
    0x330: v330(0x338) = CONST 
    0x333: JUMPI v330(0x338), v32f

    Begin block 0x334
    prev=[0x32d], succ=[]
    =================================
    0x334: v334(0x0) = CONST 
    0x337: REVERT v334(0x0), v334(0x0)

    Begin block 0x338
    prev=[0x32d], succ=[0x815]
    =================================
    0x339: v339(0xa178) = CONST 
    0x33c: v33c(0x815) = CONST 
    0x33f: JUMP v33c(0x815)

    Begin block 0x815
    prev=[0x338], succ=[0xa178]
    =================================
    0x816: v816(0x40) = CONST 
    0x819: v819 = MLOAD v816(0x40)
    0x81c: v81c = ADD v819, v816(0x40)
    0x81d: v81d(0x40) = CONST 
    0x81f: MSTORE v81d(0x40), v81c
    0x820: v820(0x5) = CONST 
    0x823: MSTORE v819, v820(0x5)
    0x824: v824(0x4d63464c59000000000000000000000000000000000000000000000000000000) = CONST 
    0x845: v845(0x20) = CONST 
    0x848: v848 = ADD v819, v845(0x20)
    0x849: MSTORE v848, v824(0x4d63464c59000000000000000000000000000000000000000000000000000000)
    0x84b: JUMP v339(0xa178)

    Begin block 0xa178
    prev=[0x815], succ=[0x1690x32d]
    =================================
    0xa179: va179(0x40) = CONST 
    0xa17b: va17b = MLOAD va179(0x40)
    0xa17c: va17c(0x20) = CONST 
    0xa180: MSTORE va17b, va17c(0x20)
    0xa184: va184 = ADD va17b, va17c(0x20)
    0xa188: va188 = MLOAD v819
    0xa18a: MSTORE va184, va188
    0xa18b: va18b(0x20) = CONST 
    0xa18d: va18d = ADD va18b(0x20), va184
    0xa191: va191 = MLOAD v819
    0xa193: va193(0x20) = CONST 
    0xa195: va195 = ADD va193(0x20), v819
    0xa19a: va19a(0x0) = CONST 
    0xbad9: vbad9(0x169) = CONST 
    0xbaf9: JUMP vbad9(0x169)

    Begin block 0x1690x32d
    prev=[0xa178, 0x1720x32d], succ=[0x1810x32d, 0x1720x32d]
    =================================
    0x1690x32d_0x0: v16932d_0 = PHI va19a(0x0), v32d17c
    0x16c0x32d: v32d16c = LT v16932d_0, va191
    0x16d0x32d: v32d16d = ISZERO v32d16c
    0x16e0x32d: v32d16e(0x181) = CONST 
    0x1710x32d: JUMPI v32d16e(0x181), v32d16d

    Begin block 0x1810x32d
    prev=[0x1690x32d], succ=[0x1950x32d, 0x1ae0x32d]
    =================================
    0x18a0x32d: v32d18a = ADD va191, va18d
    0x18c0x32d: v32d18c(0x1f) = CONST 
    0x18e0x32d: v32d18e = AND v32d18c(0x1f), va191
    0x1900x32d: v32d190 = ISZERO v32d18e
    0x1910x32d: v32d191(0x1ae) = CONST 
    0x1940x32d: JUMPI v32d191(0x1ae), v32d190

    Begin block 0x1950x32d
    prev=[0x1810x32d], succ=[0x1ae0x32d]
    =================================
    0x1970x32d: v32d197 = SUB v32d18a, v32d18e
    0x1990x32d: v32d199 = MLOAD v32d197
    0x19a0x32d: v32d19a(0x1) = CONST 
    0x19d0x32d: v32d19d(0x20) = CONST 
    0x19f0x32d: v32d19f = SUB v32d19d(0x20), v32d18e
    0x1a00x32d: v32d1a0(0x100) = CONST 
    0x1a30x32d: v32d1a3 = EXP v32d1a0(0x100), v32d19f
    0x1a40x32d: v32d1a4 = SUB v32d1a3, v32d19a(0x1)
    0x1a50x32d: v32d1a5 = NOT v32d1a4
    0x1a60x32d: v32d1a6 = AND v32d1a5, v32d199
    0x1a80x32d: MSTORE v32d197, v32d1a6
    0x1a90x32d: v32d1a9(0x20) = CONST 
    0x1ab0x32d: v32d1ab = ADD v32d1a9(0x20), v32d197
    0x24a60x32d: v32d24a6(0x1ae) = CONST 
    0x24c60x32d: JUMP v32d24a6(0x1ae)

    Begin block 0x1ae0x32d
    prev=[0x1810x32d, 0x1950x32d], succ=[]
    =================================
    0x1ae0x32d_0x1: v1ae32d_1 = PHI v32d1ab, v32d18a
    0x1b40x32d: v32d1b4(0x40) = CONST 
    0x1b60x32d: v32d1b6 = MLOAD v32d1b4(0x40)
    0x1b90x32d: v32d1b9 = SUB v1ae32d_1, v32d1b6
    0x1bb0x32d: RETURN v32d1b6, v32d1b9

    Begin block 0x1720x32d
    prev=[0x1690x32d], succ=[0x1690x32d]
    =================================
    0x1720x32d_0x0: v17232d_0 = PHI va19a(0x0), v32d17c
    0x1740x32d: v32d174 = ADD va195, v17232d_0
    0x1750x32d: v32d175 = MLOAD v32d174
    0x1780x32d: v32d178 = ADD v17232d_0, va18d
    0x1790x32d: MSTORE v32d178, v32d175
    0x17a0x32d: v32d17a(0x20) = CONST 
    0x17c0x32d: v32d17c = ADD v32d17a(0x20), v17232d_0
    0x17d0x32d: v32d17d(0x169) = CONST 
    0x1800x32d: JUMP v32d17d(0x169)

}

function transfer(address,uint256)() public {
    Begin block 0x340
    prev=[], succ=[0x347, 0x34b]
    =================================
    0x341: v341 = CALLVALUE 
    0x342: v342 = ISZERO v341
    0x343: v343(0x34b) = CONST 
    0x346: JUMPI v343(0x34b), v342

    Begin block 0x347
    prev=[0x340], succ=[]
    =================================
    0x347: v347(0x0) = CONST 
    0x34a: REVERT v347(0x0), v347(0x0)

    Begin block 0x34b
    prev=[0x340], succ=[0xbb19]
    =================================
    0x34c: v34c(0xbb19) = CONST 
    0x34f: v34f(0x1) = CONST 
    0x351: v351(0xa0) = CONST 
    0x353: v353(0x2) = CONST 
    0x355: v355(0x10000000000000000000000000000000000000000) = EXP v353(0x2), v351(0xa0)
    0x356: v356(0xffffffffffffffffffffffffffffffffffffffff) = SUB v355(0x10000000000000000000000000000000000000000), v34f(0x1)
    0x357: v357(0x4) = CONST 
    0x359: v359 = CALLDATALOAD v357(0x4)
    0x35a: v35a = AND v359, v356(0xffffffffffffffffffffffffffffffffffffffff)
    0x35b: v35b(0x24) = CONST 
    0x35d: v35d = CALLDATALOAD v35b(0x24)
    0x35e: v35e(0x84c) = CONST 
    0x361: v361_0 = CALLPRIVATE v35e(0x84c), v35d, v35a, v34c(0xbb19)

    Begin block 0xbb19
    prev=[0x34b], succ=[]
    =================================
    0xbb1a: vbb1a(0x40) = CONST 
    0xbb1c: vbb1c = MLOAD vbb1a(0x40)
    0xbb1e: vbb1e = ISZERO v361_0
    0xbb1f: vbb1f = ISZERO vbb1e
    0xbb21: MSTORE vbb1c, vbb1f
    0xbb22: vbb22(0x20) = CONST 
    0xbb24: vbb24 = ADD vbb22(0x20), vbb1c
    0xbb25: vbb25(0x40) = CONST 
    0xbb27: vbb27 = MLOAD vbb25(0x40)
    0xbb2a: vbb2a = SUB vbb24, vbb27
    0xbb2c: RETURN vbb27, vbb2a

}

function allowTransfer(address)() public {
    Begin block 0x362
    prev=[], succ=[0x369, 0x36d]
    =================================
    0x363: v363 = CALLVALUE 
    0x364: v364 = ISZERO v363
    0x365: v365(0x36d) = CONST 
    0x368: JUMPI v365(0x36d), v364

    Begin block 0x369
    prev=[0x362], succ=[]
    =================================
    0x369: v369(0x0) = CONST 
    0x36c: REVERT v369(0x0), v369(0x0)

    Begin block 0x36d
    prev=[0x362], succ=[0x89b]
    =================================
    0x36e: v36e(0xbb4c) = CONST 
    0x371: v371(0x1) = CONST 
    0x373: v373(0xa0) = CONST 
    0x375: v375(0x2) = CONST 
    0x377: v377(0x10000000000000000000000000000000000000000) = EXP v375(0x2), v373(0xa0)
    0x378: v378(0xffffffffffffffffffffffffffffffffffffffff) = SUB v377(0x10000000000000000000000000000000000000000), v371(0x1)
    0x379: v379(0x4) = CONST 
    0x37b: v37b = CALLDATALOAD v379(0x4)
    0x37c: v37c = AND v37b, v378(0xffffffffffffffffffffffffffffffffffffffff)
    0x37d: v37d(0x89b) = CONST 
    0x380: JUMP v37d(0x89b)

    Begin block 0x89b
    prev=[0x36d], succ=[0x8b2, 0x8b6]
    =================================
    0x89c: v89c(0x3) = CONST 
    0x89e: v89e = SLOAD v89c(0x3)
    0x89f: v89f = CALLER 
    0x8a0: v8a0(0x1) = CONST 
    0x8a2: v8a2(0xa0) = CONST 
    0x8a4: v8a4(0x2) = CONST 
    0x8a6: v8a6(0x10000000000000000000000000000000000000000) = EXP v8a4(0x2), v8a2(0xa0)
    0x8a7: v8a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a6(0x10000000000000000000000000000000000000000), v8a0(0x1)
    0x8aa: v8aa = AND v8a7(0xffffffffffffffffffffffffffffffffffffffff), v89f
    0x8ac: v8ac = AND v89e, v8a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x8ad: v8ad = EQ v8ac, v8aa
    0x8ae: v8ae(0x8b6) = CONST 
    0x8b1: JUMPI v8ae(0x8b6), v8ad

    Begin block 0x8b2
    prev=[0x89b], succ=[]
    =================================
    0x8b2: v8b2(0x0) = CONST 
    0x8b5: REVERT v8b2(0x0), v8b2(0x0)

    Begin block 0x8b6
    prev=[0x89b], succ=[0xbb4c]
    =================================
    0x8b7: v8b7(0x1) = CONST 
    0x8b9: v8b9(0xa0) = CONST 
    0x8bb: v8bb(0x2) = CONST 
    0x8bd: v8bd(0x10000000000000000000000000000000000000000) = EXP v8bb(0x2), v8b9(0xa0)
    0x8be: v8be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bd(0x10000000000000000000000000000000000000000), v8b7(0x1)
    0x8c0: v8c0 = AND v37c, v8be(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c1: v8c1(0x0) = CONST 
    0x8c5: MSTORE v8c1(0x0), v8c0
    0x8c6: v8c6(0x5) = CONST 
    0x8c8: v8c8(0x20) = CONST 
    0x8ca: MSTORE v8c8(0x20), v8c6(0x5)
    0x8cb: v8cb(0x40) = CONST 
    0x8d0: v8d0 = SHA3 v8c1(0x0), v8cb(0x40)
    0x8d2: v8d2 = SLOAD v8d0
    0x8d3: v8d3(0xff) = CONST 
    0x8d5: v8d5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8d3(0xff)
    0x8d6: v8d6 = AND v8d5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8d2
    0x8d7: v8d7(0x1) = CONST 
    0x8d9: v8d9 = OR v8d7(0x1), v8d6
    0x8db: SSTORE v8d0, v8d9
    0x8dc: v8dc(0xcc25b8a957df0a0b6c4413850c122a29ee10048018cd63f00e453e1bba64943a) = CONST 
    0x900: v900 = MLOAD v8cb(0x40)
    0x901: v901(0x1) = CONST 
    0x903: v903(0xa0) = CONST 
    0x905: v905(0x2) = CONST 
    0x907: v907(0x10000000000000000000000000000000000000000) = EXP v905(0x2), v903(0xa0)
    0x908: v908(0xffffffffffffffffffffffffffffffffffffffff) = SUB v907(0x10000000000000000000000000000000000000000), v901(0x1)
    0x90b: v90b = AND v37c, v908(0xffffffffffffffffffffffffffffffffffffffff)
    0x90d: MSTORE v900, v90b
    0x90e: v90e(0x20) = CONST 
    0x910: v910 = ADD v90e(0x20), v900
    0x911: v911(0x40) = CONST 
    0x913: v913 = MLOAD v911(0x40)
    0x916: v916 = SUB v910, v913
    0x918: LOG1 v913, v916, v8dc(0xcc25b8a957df0a0b6c4413850c122a29ee10048018cd63f00e453e1bba64943a)
    0x91a: JUMP v36e(0xbb4c)

    Begin block 0xbb4c
    prev=[0x8b6], succ=[]
    =================================
    0xbb4d: STOP 

}

function confirmOwnership()() public {
    Begin block 0x381
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x382: v382 = CALLVALUE 
    0x383: v383 = ISZERO v382
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x381], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x381], succ=[0x91b]
    =================================
    0x38d: v38d(0xbb6d) = CONST 
    0x390: v390(0x91b) = CONST 
    0x393: JUMP v390(0x91b)

    Begin block 0x91b
    prev=[0x38c], succ=[0x932, 0x936]
    =================================
    0x91c: v91c(0x4) = CONST 
    0x91e: v91e = SLOAD v91c(0x4)
    0x91f: v91f = CALLER 
    0x920: v920(0x1) = CONST 
    0x922: v922(0xa0) = CONST 
    0x924: v924(0x2) = CONST 
    0x926: v926(0x10000000000000000000000000000000000000000) = EXP v924(0x2), v922(0xa0)
    0x927: v927(0xffffffffffffffffffffffffffffffffffffffff) = SUB v926(0x10000000000000000000000000000000000000000), v920(0x1)
    0x92a: v92a = AND v927(0xffffffffffffffffffffffffffffffffffffffff), v91f
    0x92c: v92c = AND v91e, v927(0xffffffffffffffffffffffffffffffffffffffff)
    0x92d: v92d = EQ v92c, v92a
    0x92e: v92e(0x936) = CONST 
    0x931: JUMPI v92e(0x936), v92d

    Begin block 0x932
    prev=[0x91b], succ=[]
    =================================
    0x932: v932(0x0) = CONST 
    0x935: REVERT v932(0x0), v932(0x0)

    Begin block 0x936
    prev=[0x91b], succ=[0xbb6d]
    =================================
    0x937: v937(0x4) = CONST 
    0x939: v939 = SLOAD v937(0x4)
    0x93a: v93a(0x3) = CONST 
    0x93d: v93d = SLOAD v93a(0x3)
    0x93e: v93e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x953: v953(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v93e(0xffffffffffffffffffffffffffffffffffffffff)
    0x954: v954 = AND v953(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v93d
    0x955: v955(0x1) = CONST 
    0x957: v957(0xa0) = CONST 
    0x959: v959(0x2) = CONST 
    0x95b: v95b(0x10000000000000000000000000000000000000000) = EXP v959(0x2), v957(0xa0)
    0x95c: v95c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95b(0x10000000000000000000000000000000000000000), v955(0x1)
    0x95f: v95f = AND v95c(0xffffffffffffffffffffffffffffffffffffffff), v939
    0x962: v962 = OR v95f, v954
    0x966: SSTORE v93a(0x3), v962
    0x968: v968 = AND v95c(0xffffffffffffffffffffffffffffffffffffffff), v962
    0x969: v969(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x98a: v98a(0x40) = CONST 
    0x98c: v98c = MLOAD v98a(0x40)
    0x98d: v98d(0x40) = CONST 
    0x98f: v98f = MLOAD v98d(0x40)
    0x992: v992 = SUB v98c, v98f
    0x994: LOG3 v98f, v992, v969(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v968, v95f
    0x995: JUMP v38d(0xbb6d)

    Begin block 0xbb6d
    prev=[0x936], succ=[]
    =================================
    0xbb6e: STOP 

}

function increaseApproval(address,uint256)() public {
    Begin block 0x394
    prev=[], succ=[0x39b, 0x39f]
    =================================
    0x395: v395 = CALLVALUE 
    0x396: v396 = ISZERO v395
    0x397: v397(0x39f) = CONST 
    0x39a: JUMPI v397(0x39f), v396

    Begin block 0x39b
    prev=[0x394], succ=[]
    =================================
    0x39b: v39b(0x0) = CONST 
    0x39e: REVERT v39b(0x0), v39b(0x0)

    Begin block 0x39f
    prev=[0x394], succ=[0x996]
    =================================
    0x3a0: v3a0(0xbb8e) = CONST 
    0x3a3: v3a3(0x1) = CONST 
    0x3a5: v3a5(0xa0) = CONST 
    0x3a7: v3a7(0x2) = CONST 
    0x3a9: v3a9(0x10000000000000000000000000000000000000000) = EXP v3a7(0x2), v3a5(0xa0)
    0x3aa: v3aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a9(0x10000000000000000000000000000000000000000), v3a3(0x1)
    0x3ab: v3ab(0x4) = CONST 
    0x3ad: v3ad = CALLDATALOAD v3ab(0x4)
    0x3ae: v3ae = AND v3ad, v3aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x3af: v3af(0x24) = CONST 
    0x3b1: v3b1 = CALLDATALOAD v3af(0x24)
    0x3b2: v3b2(0x996) = CONST 
    0x3b5: JUMP v3b2(0x996)

    Begin block 0x996
    prev=[0x39f], succ=[0x9ce]
    =================================
    0x997: v997(0x1) = CONST 
    0x999: v999(0xa0) = CONST 
    0x99b: v99b(0x2) = CONST 
    0x99d: v99d(0x10000000000000000000000000000000000000000) = EXP v99b(0x2), v999(0xa0)
    0x99e: v99e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v99d(0x10000000000000000000000000000000000000000), v997(0x1)
    0x99f: v99f = CALLER 
    0x9a1: v9a1 = AND v99e(0xffffffffffffffffffffffffffffffffffffffff), v99f
    0x9a2: v9a2(0x0) = CONST 
    0x9a6: MSTORE v9a2(0x0), v9a1
    0x9a7: v9a7(0x2) = CONST 
    0x9a9: v9a9(0x20) = CONST 
    0x9ad: MSTORE v9a9(0x20), v9a7(0x2)
    0x9ae: v9ae(0x40) = CONST 
    0x9b2: v9b2 = SHA3 v9a2(0x0), v9ae(0x40)
    0x9b5: v9b5 = AND v3ae, v99e(0xffffffffffffffffffffffffffffffffffffffff)
    0x9b7: MSTORE v9a2(0x0), v9b5
    0x9ba: MSTORE v9a9(0x20), v9b2
    0x9bd: v9bd = SHA3 v9a2(0x0), v9ae(0x40)
    0x9be: v9be = SLOAD v9bd
    0x9bf: v9bf(0x9ce) = CONST 
    0x9c4: v9c4(0xffffffff) = CONST 
    0x9c9: v9c9(0xbe5) = CONST 
    0x9cc: v9cc(0xbe5) = AND v9c9(0xbe5), v9c4(0xffffffff)
    0x9cd: v9cd_0 = CALLPRIVATE v9cc(0xbe5), v3b1, v9be, v9bf(0x9ce)

    Begin block 0x9ce
    prev=[0x996], succ=[0xbb8e]
    =================================
    0x9cf: v9cf(0x1) = CONST 
    0x9d1: v9d1(0xa0) = CONST 
    0x9d3: v9d3(0x2) = CONST 
    0x9d5: v9d5(0x10000000000000000000000000000000000000000) = EXP v9d3(0x2), v9d1(0xa0)
    0x9d6: v9d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d5(0x10000000000000000000000000000000000000000), v9cf(0x1)
    0x9d7: v9d7 = CALLER 
    0x9d9: v9d9 = AND v9d6(0xffffffffffffffffffffffffffffffffffffffff), v9d7
    0x9da: v9da(0x0) = CONST 
    0x9de: MSTORE v9da(0x0), v9d9
    0x9df: v9df(0x2) = CONST 
    0x9e1: v9e1(0x20) = CONST 
    0x9e5: MSTORE v9e1(0x20), v9df(0x2)
    0x9e6: v9e6(0x40) = CONST 
    0x9ea: v9ea = SHA3 v9da(0x0), v9e6(0x40)
    0x9ed: v9ed = AND v3ae, v9d6(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f0: MSTORE v9da(0x0), v9ed
    0x9f4: MSTORE v9e1(0x20), v9ea
    0x9f8: v9f8 = SHA3 v9da(0x0), v9e6(0x40)
    0x9fb: SSTORE v9f8, v9cd_0
    0xa00: va00(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa23: va23 = MLOAD v9e6(0x40)
    0xa26: MSTORE va23, v9cd_0
    0xa27: va27(0x20) = CONST 
    0xa29: va29 = ADD va27(0x20), va23
    0xa2a: va2a(0x40) = CONST 
    0xa2c: va2c = MLOAD va2a(0x40)
    0xa2f: va2f = SUB va29, va2c
    0xa31: LOG3 va2c, va2f, va00(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v9d9, v9ed
    0xa33: va33(0x1) = CONST 
    0xa39: JUMP v3a0(0xbb8e)

    Begin block 0xbb8e
    prev=[0x9ce], succ=[]
    =================================
    0xbb8f: vbb8f(0x40) = CONST 
    0xbb91: vbb91 = MLOAD vbb8f(0x40)
    0xbb93: vbb93 = ISZERO va33(0x1)
    0xbb94: vbb94 = ISZERO vbb93
    0xbb96: MSTORE vbb91, vbb94
    0xbb97: vbb97(0x20) = CONST 
    0xbb99: vbb99 = ADD vbb97(0x20), vbb91
    0xbb9a: vbb9a(0x40) = CONST 
    0xbb9c: vbb9c = MLOAD vbb9a(0x40)
    0xbb9f: vbb9f = SUB vbb99, vbb9c
    0xbba1: RETURN vbb9c, vbb9f

}

function allowance(address,address)() public {
    Begin block 0x3b6
    prev=[], succ=[0x3bd, 0x3c1]
    =================================
    0x3b7: v3b7 = CALLVALUE 
    0x3b8: v3b8 = ISZERO v3b7
    0x3b9: v3b9(0x3c1) = CONST 
    0x3bc: JUMPI v3b9(0x3c1), v3b8

    Begin block 0x3bd
    prev=[0x3b6], succ=[]
    =================================
    0x3bd: v3bd(0x0) = CONST 
    0x3c0: REVERT v3bd(0x0), v3bd(0x0)

    Begin block 0x3c1
    prev=[0x3b6], succ=[0xa3a]
    =================================
    0x3c2: v3c2(0xbbc1) = CONST 
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0xa0) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xa0)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd(0x4) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cd(0x4)
    0x3d1: v3d1 = AND v3cc(0xffffffffffffffffffffffffffffffffffffffff), v3cf
    0x3d3: v3d3(0x24) = CONST 
    0x3d5: v3d5 = CALLDATALOAD v3d3(0x24)
    0x3d6: v3d6 = AND v3d5, v3cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d7: v3d7(0xa3a) = CONST 
    0x3da: JUMP v3d7(0xa3a)

    Begin block 0xa3a
    prev=[0x3c1], succ=[0xbbc1]
    =================================
    0xa3b: va3b(0x1) = CONST 
    0xa3d: va3d(0xa0) = CONST 
    0xa3f: va3f(0x2) = CONST 
    0xa41: va41(0x10000000000000000000000000000000000000000) = EXP va3f(0x2), va3d(0xa0)
    0xa42: va42(0xffffffffffffffffffffffffffffffffffffffff) = SUB va41(0x10000000000000000000000000000000000000000), va3b(0x1)
    0xa45: va45 = AND va42(0xffffffffffffffffffffffffffffffffffffffff), v3d1
    0xa46: va46(0x0) = CONST 
    0xa4a: MSTORE va46(0x0), va45
    0xa4b: va4b(0x2) = CONST 
    0xa4d: va4d(0x20) = CONST 
    0xa51: MSTORE va4d(0x20), va4b(0x2)
    0xa52: va52(0x40) = CONST 
    0xa56: va56 = SHA3 va46(0x0), va52(0x40)
    0xa5a: va5a = AND va42(0xffffffffffffffffffffffffffffffffffffffff), v3d6
    0xa5c: MSTORE va46(0x0), va5a
    0xa60: MSTORE va4d(0x20), va56
    0xa61: va61 = SHA3 va46(0x0), va52(0x40)
    0xa62: va62 = SLOAD va61
    0xa64: JUMP v3c2(0xbbc1)

    Begin block 0xbbc1
    prev=[0xa3a], succ=[]
    =================================
    0xbbc2: vbbc2(0x40) = CONST 
    0xbbc4: vbbc4 = MLOAD vbbc2(0x40)
    0xbbc7: MSTORE vbbc4, va62
    0xbbc8: vbbc8(0x20) = CONST 
    0xbbca: vbbca = ADD vbbc8(0x20), vbbc4
    0xbbcb: vbbcb(0x40) = CONST 
    0xbbcd: vbbcd = MLOAD vbbcb(0x40)
    0xbbd0: vbbd0 = SUB vbbca, vbbcd
    0xbbd2: RETURN vbbcd, vbbd0

}

function 0x494(v494arg0, v494arg1, v494arg2, v494arg3) private {
    Begin block 0x494
    prev=[], succ=[0x4aa, 0x4c7]
    =================================
    0x495: v495(0x4) = CONST 
    0x497: v497 = SLOAD v495(0x4)
    0x498: v498(0x0) = CONST 
    0x49b: v49b(0xa0) = CONST 
    0x49d: v49d(0x2) = CONST 
    0x49f: v49f(0x10000000000000000000000000000000000000000) = EXP v49d(0x2), v49b(0xa0)
    0x4a1: v4a1 = DIV v497, v49f(0x10000000000000000000000000000000000000000)
    0x4a2: v4a2(0xff) = CONST 
    0x4a4: v4a4 = AND v4a2(0xff), v4a1
    0x4a6: v4a6(0x4c7) = CONST 
    0x4a9: JUMPI v4a6(0x4c7), v4a4

    Begin block 0x4aa
    prev=[0x494], succ=[0x4c7]
    =================================
    0x4ab: v4ab(0x1) = CONST 
    0x4ad: v4ad(0xa0) = CONST 
    0x4af: v4af(0x2) = CONST 
    0x4b1: v4b1(0x10000000000000000000000000000000000000000) = EXP v4af(0x2), v4ad(0xa0)
    0x4b2: v4b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b1(0x10000000000000000000000000000000000000000), v4ab(0x1)
    0x4b3: v4b3 = CALLER 
    0x4b4: v4b4 = AND v4b3, v4b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b5: v4b5(0x0) = CONST 
    0x4b9: MSTORE v4b5(0x0), v4b4
    0x4ba: v4ba(0x5) = CONST 
    0x4bc: v4bc(0x20) = CONST 
    0x4be: MSTORE v4bc(0x20), v4ba(0x5)
    0x4bf: v4bf(0x40) = CONST 
    0x4c2: v4c2 = SHA3 v4b5(0x0), v4bf(0x40)
    0x4c3: v4c3 = SLOAD v4c2
    0x4c4: v4c4(0xff) = CONST 
    0x4c6: v4c6 = AND v4c4(0xff), v4c3
    0x2ea6: v2ea6(0x4c7) = CONST 
    0x2ec6: JUMP v2ea6(0x4c7)

    Begin block 0x4c7
    prev=[0x494, 0x4aa], succ=[0x4ce, 0x4d2]
    =================================
    0x4c7_0x0: v4c7_0 = PHI v4a4, v4c6
    0x4c8: v4c8 = ISZERO v4c7_0
    0x4c9: v4c9 = ISZERO v4c8
    0x4ca: v4ca(0x4d2) = CONST 
    0x4cd: JUMPI v4ca(0x4d2), v4c9

    Begin block 0x4ce
    prev=[0x4c7], succ=[]
    =================================
    0x4ce: v4ce(0x0) = CONST 
    0x4d1: REVERT v4ce(0x0), v4ce(0x0)

    Begin block 0x4d2
    prev=[0x4c7], succ=[0xa65]
    =================================
    0x4d3: v4d3(0x4dd) = CONST 
    0x4d9: v4d9(0xa65) = CONST 
    0x4dc: JUMP v4d9(0xa65)

    Begin block 0xa65
    prev=[0x4d2], succ=[0xa78, 0xa7c]
    =================================
    0xa66: va66(0x0) = CONST 
    0xa68: va68(0x1) = CONST 
    0xa6a: va6a(0xa0) = CONST 
    0xa6c: va6c(0x2) = CONST 
    0xa6e: va6e(0x10000000000000000000000000000000000000000) = EXP va6c(0x2), va6a(0xa0)
    0xa6f: va6f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6e(0x10000000000000000000000000000000000000000), va68(0x1)
    0xa71: va71 = AND v494arg1, va6f(0xffffffffffffffffffffffffffffffffffffffff)
    0xa72: va72 = ISZERO va71
    0xa73: va73 = ISZERO va72
    0xa74: va74(0xa7c) = CONST 
    0xa77: JUMPI va74(0xa7c), va73

    Begin block 0xa78
    prev=[0xa65], succ=[]
    =================================
    0xa78: va78(0x0) = CONST 
    0xa7b: REVERT va78(0x0), va78(0x0)

    Begin block 0xa7c
    prev=[0xa65], succ=[0xa9d, 0xaa1]
    =================================
    0xa7d: va7d(0x1) = CONST 
    0xa7f: va7f(0xa0) = CONST 
    0xa81: va81(0x2) = CONST 
    0xa83: va83(0x10000000000000000000000000000000000000000) = EXP va81(0x2), va7f(0xa0)
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = SUB va83(0x10000000000000000000000000000000000000000), va7d(0x1)
    0xa86: va86 = AND v494arg2, va84(0xffffffffffffffffffffffffffffffffffffffff)
    0xa87: va87(0x0) = CONST 
    0xa8b: MSTORE va87(0x0), va86
    0xa8c: va8c(0x20) = CONST 
    0xa90: MSTORE va8c(0x20), va87(0x0)
    0xa91: va91(0x40) = CONST 
    0xa94: va94 = SHA3 va87(0x0), va91(0x40)
    0xa95: va95 = SLOAD va94
    0xa97: va97 = GT v494arg0, va95
    0xa98: va98 = ISZERO va97
    0xa99: va99(0xaa1) = CONST 
    0xa9c: JUMPI va99(0xaa1), va98

    Begin block 0xa9d
    prev=[0xa7c], succ=[]
    =================================
    0xa9d: va9d(0x0) = CONST 
    0xaa0: REVERT va9d(0x0), va9d(0x0)

    Begin block 0xaa1
    prev=[0xa7c], succ=[0xad0, 0xad4]
    =================================
    0xaa2: vaa2(0x1) = CONST 
    0xaa4: vaa4(0xa0) = CONST 
    0xaa6: vaa6(0x2) = CONST 
    0xaa8: vaa8(0x10000000000000000000000000000000000000000) = EXP vaa6(0x2), vaa4(0xa0)
    0xaa9: vaa9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa8(0x10000000000000000000000000000000000000000), vaa2(0x1)
    0xaac: vaac = AND v494arg2, vaa9(0xffffffffffffffffffffffffffffffffffffffff)
    0xaad: vaad(0x0) = CONST 
    0xab1: MSTORE vaad(0x0), vaac
    0xab2: vab2(0x2) = CONST 
    0xab4: vab4(0x20) = CONST 
    0xab8: MSTORE vab4(0x20), vab2(0x2)
    0xab9: vab9(0x40) = CONST 
    0xabd: vabd = SHA3 vaad(0x0), vab9(0x40)
    0xabe: vabe = CALLER 
    0xac1: vac1 = AND vaa9(0xffffffffffffffffffffffffffffffffffffffff), vabe
    0xac3: MSTORE vaad(0x0), vac1
    0xac6: MSTORE vab4(0x20), vabd
    0xac7: vac7 = SHA3 vaad(0x0), vab9(0x40)
    0xac8: vac8 = SLOAD vac7
    0xaca: vaca = GT v494arg0, vac8
    0xacb: vacb = ISZERO vaca
    0xacc: vacc(0xad4) = CONST 
    0xacf: JUMPI vacc(0xad4), vacb

    Begin block 0xad0
    prev=[0xaa1], succ=[]
    =================================
    0xad0: vad0(0x0) = CONST 
    0xad3: REVERT vad0(0x0), vad0(0x0)

    Begin block 0xad4
    prev=[0xaa1], succ=[0xafd]
    =================================
    0xad5: vad5(0x1) = CONST 
    0xad7: vad7(0xa0) = CONST 
    0xad9: vad9(0x2) = CONST 
    0xadb: vadb(0x10000000000000000000000000000000000000000) = EXP vad9(0x2), vad7(0xa0)
    0xadc: vadc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vadb(0x10000000000000000000000000000000000000000), vad5(0x1)
    0xade: vade = AND v494arg2, vadc(0xffffffffffffffffffffffffffffffffffffffff)
    0xadf: vadf(0x0) = CONST 
    0xae3: MSTORE vadf(0x0), vade
    0xae4: vae4(0x20) = CONST 
    0xae8: MSTORE vae4(0x20), vadf(0x0)
    0xae9: vae9(0x40) = CONST 
    0xaec: vaec = SHA3 vadf(0x0), vae9(0x40)
    0xaed: vaed = SLOAD vaec
    0xaee: vaee(0xafd) = CONST 
    0xaf3: vaf3(0xffffffff) = CONST 
    0xaf8: vaf8(0xbf4) = CONST 
    0xafb: vafb(0xbf4) = AND vaf8(0xbf4), vaf3(0xffffffff)
    0xafc: vafc_0 = CALLPRIVATE vafb(0xbf4), v494arg0, vaed, vaee(0xafd)

    Begin block 0xafd
    prev=[0xad4], succ=[0xb32]
    =================================
    0xafe: vafe(0x1) = CONST 
    0xb00: vb00(0xa0) = CONST 
    0xb02: vb02(0x2) = CONST 
    0xb04: vb04(0x10000000000000000000000000000000000000000) = EXP vb02(0x2), vb00(0xa0)
    0xb05: vb05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb04(0x10000000000000000000000000000000000000000), vafe(0x1)
    0xb08: vb08 = AND v494arg2, vb05(0xffffffffffffffffffffffffffffffffffffffff)
    0xb09: vb09(0x0) = CONST 
    0xb0d: MSTORE vb09(0x0), vb08
    0xb0e: vb0e(0x20) = CONST 
    0xb12: MSTORE vb0e(0x20), vb09(0x0)
    0xb13: vb13(0x40) = CONST 
    0xb17: vb17 = SHA3 vb09(0x0), vb13(0x40)
    0xb1b: SSTORE vb17, vafc_0
    0xb1e: vb1e = AND v494arg1, vb05(0xffffffffffffffffffffffffffffffffffffffff)
    0xb20: MSTORE vb09(0x0), vb1e
    0xb21: vb21 = SHA3 vb09(0x0), vb13(0x40)
    0xb22: vb22 = SLOAD vb21
    0xb23: vb23(0xb32) = CONST 
    0xb28: vb28(0xffffffff) = CONST 
    0xb2d: vb2d(0xbe5) = CONST 
    0xb30: vb30(0xbe5) = AND vb2d(0xbe5), vb28(0xffffffff)
    0xb31: vb31_0 = CALLPRIVATE vb30(0xbe5), v494arg0, vb22, vb23(0xb32)

    Begin block 0xb32
    prev=[0xafd], succ=[0xb78]
    =================================
    0xb33: vb33(0x1) = CONST 
    0xb35: vb35(0xa0) = CONST 
    0xb37: vb37(0x2) = CONST 
    0xb39: vb39(0x10000000000000000000000000000000000000000) = EXP vb37(0x2), vb35(0xa0)
    0xb3a: vb3a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb39(0x10000000000000000000000000000000000000000), vb33(0x1)
    0xb3d: vb3d = AND v494arg1, vb3a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb3e: vb3e(0x0) = CONST 
    0xb42: MSTORE vb3e(0x0), vb3d
    0xb43: vb43(0x20) = CONST 
    0xb47: MSTORE vb43(0x20), vb3e(0x0)
    0xb48: vb48(0x40) = CONST 
    0xb4c: vb4c = SHA3 vb3e(0x0), vb48(0x40)
    0xb50: SSTORE vb4c, vb31_0
    0xb53: vb53 = AND vb3a(0xffffffffffffffffffffffffffffffffffffffff), v494arg2
    0xb55: MSTORE vb3e(0x0), vb53
    0xb56: vb56(0x2) = CONST 
    0xb59: MSTORE vb43(0x20), vb56(0x2)
    0xb5c: vb5c = SHA3 vb3e(0x0), vb48(0x40)
    0xb5d: vb5d = CALLER 
    0xb60: vb60 = AND vb3a(0xffffffffffffffffffffffffffffffffffffffff), vb5d
    0xb62: MSTORE vb3e(0x0), vb60
    0xb66: MSTORE vb43(0x20), vb5c
    0xb67: vb67 = SHA3 vb3e(0x0), vb48(0x40)
    0xb68: vb68 = SLOAD vb67
    0xb69: vb69(0xb78) = CONST 
    0xb6e: vb6e(0xffffffff) = CONST 
    0xb73: vb73(0xbf4) = CONST 
    0xb76: vb76(0xbf4) = AND vb73(0xbf4), vb6e(0xffffffff)
    0xb77: vb77_0 = CALLPRIVATE vb76(0xbf4), v494arg0, vb68, vb69(0xb78)

    Begin block 0xb78
    prev=[0xb32], succ=[0x4dd]
    =================================
    0xb79: vb79(0x1) = CONST 
    0xb7b: vb7b(0xa0) = CONST 
    0xb7d: vb7d(0x2) = CONST 
    0xb7f: vb7f(0x10000000000000000000000000000000000000000) = EXP vb7d(0x2), vb7b(0xa0)
    0xb80: vb80(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7f(0x10000000000000000000000000000000000000000), vb79(0x1)
    0xb83: vb83 = AND v494arg2, vb80(0xffffffffffffffffffffffffffffffffffffffff)
    0xb84: vb84(0x0) = CONST 
    0xb88: MSTORE vb84(0x0), vb83
    0xb89: vb89(0x2) = CONST 
    0xb8b: vb8b(0x20) = CONST 
    0xb8f: MSTORE vb8b(0x20), vb89(0x2)
    0xb90: vb90(0x40) = CONST 
    0xb94: vb94 = SHA3 vb84(0x0), vb90(0x40)
    0xb95: vb95 = CALLER 
    0xb97: vb97 = AND vb80(0xffffffffffffffffffffffffffffffffffffffff), vb95
    0xb99: MSTORE vb84(0x0), vb97
    0xb9c: MSTORE vb8b(0x20), vb94
    0xba0: vba0 = SHA3 vb84(0x0), vb90(0x40)
    0xba4: SSTORE vba0, vb77_0
    0xba7: vba7 = AND v494arg1, vb80(0xffffffffffffffffffffffffffffffffffffffff)
    0xba9: vba9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xbcd: vbcd = MLOAD vb90(0x40)
    0xbd0: MSTORE vbcd, v494arg0
    0xbd1: vbd1(0x20) = CONST 
    0xbd3: vbd3 = ADD vbd1(0x20), vbcd
    0xbd4: vbd4(0x40) = CONST 
    0xbd6: vbd6 = MLOAD vbd4(0x40)
    0xbd9: vbd9 = SUB vbd3, vbd6
    0xbdb: LOG3 vbd6, vbd9, vba9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb83, vba7
    0xbdd: vbdd(0x1) = CONST 
    0xbe4: JUMP v4d3(0x4dd)

    Begin block 0x4dd
    prev=[0xb78], succ=[]
    =================================
    0x4e4: RETURNPRIVATE v494arg3, vbdd(0x1)

}

function 0x84c(v84carg0, v84carg1, v84carg2) private {
    Begin block 0x84c
    prev=[], succ=[0x862, 0x87f]
    =================================
    0x84d: v84d(0x4) = CONST 
    0x84f: v84f = SLOAD v84d(0x4)
    0x850: v850(0x0) = CONST 
    0x853: v853(0xa0) = CONST 
    0x855: v855(0x2) = CONST 
    0x857: v857(0x10000000000000000000000000000000000000000) = EXP v855(0x2), v853(0xa0)
    0x859: v859 = DIV v84f, v857(0x10000000000000000000000000000000000000000)
    0x85a: v85a(0xff) = CONST 
    0x85c: v85c = AND v85a(0xff), v859
    0x85e: v85e(0x87f) = CONST 
    0x861: JUMPI v85e(0x87f), v85c

    Begin block 0x862
    prev=[0x84c], succ=[0x87f]
    =================================
    0x863: v863(0x1) = CONST 
    0x865: v865(0xa0) = CONST 
    0x867: v867(0x2) = CONST 
    0x869: v869(0x10000000000000000000000000000000000000000) = EXP v867(0x2), v865(0xa0)
    0x86a: v86a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v869(0x10000000000000000000000000000000000000000), v863(0x1)
    0x86b: v86b = CALLER 
    0x86c: v86c = AND v86b, v86a(0xffffffffffffffffffffffffffffffffffffffff)
    0x86d: v86d(0x0) = CONST 
    0x871: MSTORE v86d(0x0), v86c
    0x872: v872(0x5) = CONST 
    0x874: v874(0x20) = CONST 
    0x876: MSTORE v874(0x20), v872(0x5)
    0x877: v877(0x40) = CONST 
    0x87a: v87a = SHA3 v86d(0x0), v877(0x40)
    0x87b: v87b = SLOAD v87a
    0x87c: v87c(0xff) = CONST 
    0x87e: v87e = AND v87c(0xff), v87b
    0x42a6: v42a6(0x87f) = CONST 
    0x42c6: JUMP v42a6(0x87f)

    Begin block 0x87f
    prev=[0x84c, 0x862], succ=[0x886, 0x88a]
    =================================
    0x87f_0x0: v87f_0 = PHI v85c, v87e
    0x880: v880 = ISZERO v87f_0
    0x881: v881 = ISZERO v880
    0x882: v882(0x88a) = CONST 
    0x885: JUMPI v882(0x88a), v881

    Begin block 0x886
    prev=[0x87f], succ=[]
    =================================
    0x886: v886(0x0) = CONST 
    0x889: REVERT v886(0x0), v886(0x0)

    Begin block 0x88a
    prev=[0x87f], succ=[0xc06]
    =================================
    0x88b: v88b(0xbbf2) = CONST 
    0x890: v890(0xc06) = CONST 
    0x893: JUMP v890(0xc06)

    Begin block 0xc06
    prev=[0x88a], succ=[0xc19, 0xc1d]
    =================================
    0xc07: vc07(0x0) = CONST 
    0xc09: vc09(0x1) = CONST 
    0xc0b: vc0b(0xa0) = CONST 
    0xc0d: vc0d(0x2) = CONST 
    0xc0f: vc0f(0x10000000000000000000000000000000000000000) = EXP vc0d(0x2), vc0b(0xa0)
    0xc10: vc10(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc0f(0x10000000000000000000000000000000000000000), vc09(0x1)
    0xc12: vc12 = AND v84carg1, vc10(0xffffffffffffffffffffffffffffffffffffffff)
    0xc13: vc13 = ISZERO vc12
    0xc14: vc14 = ISZERO vc13
    0xc15: vc15(0xc1d) = CONST 
    0xc18: JUMPI vc15(0xc1d), vc14

    Begin block 0xc19
    prev=[0xc06], succ=[]
    =================================
    0xc19: vc19(0x0) = CONST 
    0xc1c: REVERT vc19(0x0), vc19(0x0)

    Begin block 0xc1d
    prev=[0xc06], succ=[0xc3e, 0xc42]
    =================================
    0xc1e: vc1e(0x1) = CONST 
    0xc20: vc20(0xa0) = CONST 
    0xc22: vc22(0x2) = CONST 
    0xc24: vc24(0x10000000000000000000000000000000000000000) = EXP vc22(0x2), vc20(0xa0)
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc24(0x10000000000000000000000000000000000000000), vc1e(0x1)
    0xc26: vc26 = CALLER 
    0xc27: vc27 = AND vc26, vc25(0xffffffffffffffffffffffffffffffffffffffff)
    0xc28: vc28(0x0) = CONST 
    0xc2c: MSTORE vc28(0x0), vc27
    0xc2d: vc2d(0x20) = CONST 
    0xc31: MSTORE vc2d(0x20), vc28(0x0)
    0xc32: vc32(0x40) = CONST 
    0xc35: vc35 = SHA3 vc28(0x0), vc32(0x40)
    0xc36: vc36 = SLOAD vc35
    0xc38: vc38 = GT v84carg0, vc36
    0xc39: vc39 = ISZERO vc38
    0xc3a: vc3a(0xc42) = CONST 
    0xc3d: JUMPI vc3a(0xc42), vc39

    Begin block 0xc3e
    prev=[0xc1d], succ=[]
    =================================
    0xc3e: vc3e(0x0) = CONST 
    0xc41: REVERT vc3e(0x0), vc3e(0x0)

    Begin block 0xc42
    prev=[0xc1d], succ=[0xc6b]
    =================================
    0xc43: vc43(0x1) = CONST 
    0xc45: vc45(0xa0) = CONST 
    0xc47: vc47(0x2) = CONST 
    0xc49: vc49(0x10000000000000000000000000000000000000000) = EXP vc47(0x2), vc45(0xa0)
    0xc4a: vc4a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc49(0x10000000000000000000000000000000000000000), vc43(0x1)
    0xc4b: vc4b = CALLER 
    0xc4c: vc4c = AND vc4b, vc4a(0xffffffffffffffffffffffffffffffffffffffff)
    0xc4d: vc4d(0x0) = CONST 
    0xc51: MSTORE vc4d(0x0), vc4c
    0xc52: vc52(0x20) = CONST 
    0xc56: MSTORE vc52(0x20), vc4d(0x0)
    0xc57: vc57(0x40) = CONST 
    0xc5a: vc5a = SHA3 vc4d(0x0), vc57(0x40)
    0xc5b: vc5b = SLOAD vc5a
    0xc5c: vc5c(0xc6b) = CONST 
    0xc61: vc61(0xffffffff) = CONST 
    0xc66: vc66(0xbf4) = CONST 
    0xc69: vc69(0xbf4) = AND vc66(0xbf4), vc61(0xffffffff)
    0xc6a: vc6a_0 = CALLPRIVATE vc69(0xbf4), v84carg0, vc5b, vc5c(0xc6b)

    Begin block 0xc6b
    prev=[0xc42], succ=[0xca0]
    =================================
    0xc6c: vc6c(0x1) = CONST 
    0xc6e: vc6e(0xa0) = CONST 
    0xc70: vc70(0x2) = CONST 
    0xc72: vc72(0x10000000000000000000000000000000000000000) = EXP vc70(0x2), vc6e(0xa0)
    0xc73: vc73(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc72(0x10000000000000000000000000000000000000000), vc6c(0x1)
    0xc74: vc74 = CALLER 
    0xc76: vc76 = AND vc73(0xffffffffffffffffffffffffffffffffffffffff), vc74
    0xc77: vc77(0x0) = CONST 
    0xc7b: MSTORE vc77(0x0), vc76
    0xc7c: vc7c(0x20) = CONST 
    0xc80: MSTORE vc7c(0x20), vc77(0x0)
    0xc81: vc81(0x40) = CONST 
    0xc85: vc85 = SHA3 vc77(0x0), vc81(0x40)
    0xc89: SSTORE vc85, vc6a_0
    0xc8c: vc8c = AND v84carg1, vc73(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8e: MSTORE vc77(0x0), vc8c
    0xc8f: vc8f = SHA3 vc77(0x0), vc81(0x40)
    0xc90: vc90 = SLOAD vc8f
    0xc91: vc91(0xca0) = CONST 
    0xc96: vc96(0xffffffff) = CONST 
    0xc9b: vc9b(0xbe5) = CONST 
    0xc9e: vc9e(0xbe5) = AND vc9b(0xbe5), vc96(0xffffffff)
    0xc9f: vc9f_0 = CALLPRIVATE vc9e(0xbe5), v84carg0, vc90, vc91(0xca0)

    Begin block 0xca0
    prev=[0xc6b], succ=[0xbbf2]
    =================================
    0xca1: vca1(0x0) = CONST 
    0xca5: vca5(0x1) = CONST 
    0xca7: vca7(0xa0) = CONST 
    0xca9: vca9(0x2) = CONST 
    0xcab: vcab(0x10000000000000000000000000000000000000000) = EXP vca9(0x2), vca7(0xa0)
    0xcac: vcac(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcab(0x10000000000000000000000000000000000000000), vca5(0x1)
    0xcad: vcad = AND vcac(0xffffffffffffffffffffffffffffffffffffffff), v84carg1
    0xcae: vcae(0x1) = CONST 
    0xcb0: vcb0(0xa0) = CONST 
    0xcb2: vcb2(0x2) = CONST 
    0xcb4: vcb4(0x10000000000000000000000000000000000000000) = EXP vcb2(0x2), vcb0(0xa0)
    0xcb5: vcb5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb4(0x10000000000000000000000000000000000000000), vcae(0x1)
    0xcb6: vcb6 = AND vcb5(0xffffffffffffffffffffffffffffffffffffffff), vcad
    0xcb8: MSTORE vca1(0x0), vcb6
    0xcb9: vcb9(0x20) = CONST 
    0xcbb: vcbb(0x20) = ADD vcb9(0x20), vca1(0x0)
    0xcbe: MSTORE vcbb(0x20), vca1(0x0)
    0xcbf: vcbf(0x20) = CONST 
    0xcc1: vcc1(0x40) = ADD vcbf(0x20), vcbb(0x20)
    0xcc2: vcc2(0x0) = CONST 
    0xcc4: vcc4 = SHA3 vcc2(0x0), vcc1(0x40)
    0xcc7: SSTORE vcc4, vc9f_0
    0xcca: vcca(0x1) = CONST 
    0xccc: vccc(0xa0) = CONST 
    0xcce: vcce(0x2) = CONST 
    0xcd0: vcd0(0x10000000000000000000000000000000000000000) = EXP vcce(0x2), vccc(0xa0)
    0xcd1: vcd1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcd0(0x10000000000000000000000000000000000000000), vcca(0x1)
    0xcd2: vcd2 = AND vcd1(0xffffffffffffffffffffffffffffffffffffffff), v84carg1
    0xcd3: vcd3 = CALLER 
    0xcd4: vcd4(0x1) = CONST 
    0xcd6: vcd6(0xa0) = CONST 
    0xcd8: vcd8(0x2) = CONST 
    0xcda: vcda(0x10000000000000000000000000000000000000000) = EXP vcd8(0x2), vcd6(0xa0)
    0xcdb: vcdb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcda(0x10000000000000000000000000000000000000000), vcd4(0x1)
    0xcdc: vcdc = AND vcdb(0xffffffffffffffffffffffffffffffffffffffff), vcd3
    0xcdd: vcdd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xcff: vcff(0x40) = CONST 
    0xd01: vd01 = MLOAD vcff(0x40)
    0xd04: MSTORE vd01, v84carg0
    0xd05: vd05(0x20) = CONST 
    0xd07: vd07 = ADD vd05(0x20), vd01
    0xd08: vd08(0x40) = CONST 
    0xd0a: vd0a = MLOAD vd08(0x40)
    0xd0d: vd0d = SUB vd07, vd0a
    0xd0f: LOG3 vd0a, vd0d, vcdd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vcdc, vcd2
    0xd11: vd11(0x1) = CONST 
    0xd17: JUMP v88b(0xbbf2)

    Begin block 0xbbf2
    prev=[0xca0], succ=[]
    =================================
    0xbbf8: RETURNPRIVATE v84carg2, vd11(0x1)

}

function 0xbe5(vbe5arg0, vbe5arg1, vbe5arg2) private {
    Begin block 0xbe5
    prev=[], succ=[0xbf3, 0xbc18]
    =================================
    0xbe6: vbe6(0x0) = CONST 
    0xbea: vbea = ADD vbe5arg0, vbe5arg1
    0xbed: vbed = LT vbea, vbe5arg1
    0xbee: vbee = ISZERO vbed
    0xbef: vbef(0xbc18) = CONST 
    0xbf2: JUMPI vbef(0xbc18), vbee

    Begin block 0xbf3
    prev=[0xbe5], succ=[]
    =================================
    0xbf3: THROW 

    Begin block 0xbc18
    prev=[0xbe5], succ=[]
    =================================
    0xbc1e: RETURNPRIVATE vbe5arg2, vbea

}

function 0xbf4(vbf4arg0, vbf4arg1, vbf4arg2) private {
    Begin block 0xbf4
    prev=[], succ=[0xbff, 0xc00]
    =================================
    0xbf5: vbf5(0x0) = CONST 
    0xbf9: vbf9 = GT vbf4arg0, vbf4arg1
    0xbfa: vbfa = ISZERO vbf9
    0xbfb: vbfb(0xc00) = CONST 
    0xbfe: JUMPI vbfb(0xc00), vbfa

    Begin block 0xbff
    prev=[0xbf4], succ=[]
    =================================
    0xbff: THROW 

    Begin block 0xc00
    prev=[0xbf4], succ=[]
    =================================
    0xc03: vc03 = SUB vbf4arg1, vbf4arg0
    0xc05: RETURNPRIVATE vbf4arg2, vc03

}

