// ---- Gigahorse recovered facts ----
// Contract: b05_contract_112
// Public functions (23):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   buy()  [0xa6f2ae3a]
//   buyPrice()  [0x8620410b]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   mintToken(address,uint256)  [0x79c65068]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sell(uint256)  [0xe4849b32]
//   sellPrice()  [0x4b750334]
//   setPrices(uint256,uint256)  [0x5fefda7]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (7):
//   burn(uint256) guarded by 0x5
//   burnFrom(address,uint256) guarded by 0x6
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   mintToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPrices(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2a79e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1c19e: v1c19e(0x2a79e) = CONST 
    0x1c1be: JUMPI v1c19e(0x2a79e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2b19e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5fefda7) = CONST 
    0x3b: v3b = EQ v34, v35(0x5fefda7)
    0x1cb9e: v1cb9e(0x2b19e) = CONST 
    0x1cbbe: JUMPI v1cb9e(0x2b19e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2bb9e]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x1d59e: v1d59e(0x2bb9e) = CONST 
    0x1d5be: JUMPI v1d59e(0x2bb9e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2c59e]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x1df9e: v1df9e(0x2c59e) = CONST 
    0x1dfbe: JUMPI v1df9e(0x2c59e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2cf9e]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x1e99e: v1e99e(0x2cf9e) = CONST 
    0x1e9be: JUMPI v1e99e(0x2cf9e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2d99e]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x1f39e: v1f39e(0x2d99e) = CONST 
    0x1f3be: JUMPI v1f39e(0x2d99e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2e39e]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x1fd9e: v1fd9e(0x2e39e) = CONST 
    0x1fdbe: JUMPI v1fd9e(0x2e39e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2ed9e]
    =================================
    0x78: v78(0x42966c68) = CONST 
    0x7d: v7d = EQ v78(0x42966c68), v34
    0x2079e: v2079e(0x2ed9e) = CONST 
    0x207be: JUMPI v2079e(0x2ed9e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2f79e]
    =================================
    0x83: v83(0x4b750334) = CONST 
    0x88: v88 = EQ v83(0x4b750334), v34
    0x2119e: v2119e(0x2f79e) = CONST 
    0x211be: JUMPI v2119e(0x2f79e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x3019e]
    =================================
    0x8e: v8e(0x70a08231) = CONST 
    0x93: v93 = EQ v8e(0x70a08231), v34
    0x21b9e: v21b9e(0x3019e) = CONST 
    0x21bbe: JUMPI v21b9e(0x3019e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x30b9e]
    =================================
    0x99: v99(0x79c65068) = CONST 
    0x9e: v9e = EQ v99(0x79c65068), v34
    0x2259e: v2259e(0x30b9e) = CONST 
    0x225be: JUMPI v2259e(0x30b9e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x3159e]
    =================================
    0xa4: va4(0x79cc6790) = CONST 
    0xa9: va9 = EQ va4(0x79cc6790), v34
    0x22f9e: v22f9e(0x3159e) = CONST 
    0x22fbe: JUMPI v22f9e(0x3159e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x31f9e]
    =================================
    0xaf: vaf(0x8620410b) = CONST 
    0xb4: vb4 = EQ vaf(0x8620410b), v34
    0x2399e: v2399e(0x31f9e) = CONST 
    0x239be: JUMPI v2399e(0x31f9e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x3299e]
    =================================
    0xba: vba(0x8da5cb5b) = CONST 
    0xbf: vbf = EQ vba(0x8da5cb5b), v34
    0x2439e: v2439e(0x3299e) = CONST 
    0x243be: JUMPI v2439e(0x3299e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x3339e]
    =================================
    0xc5: vc5(0x95d89b41) = CONST 
    0xca: vca = EQ vc5(0x95d89b41), v34
    0x24d9e: v24d9e(0x3339e) = CONST 
    0x24dbe: JUMPI v24d9e(0x3339e), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x33d9e]
    =================================
    0xd0: vd0(0xa6f2ae3a) = CONST 
    0xd5: vd5 = EQ vd0(0xa6f2ae3a), v34
    0x2579e: v2579e(0x33d9e) = CONST 
    0x257be: JUMPI v2579e(0x33d9e), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3479e]
    =================================
    0xdb: vdb(0xa9059cbb) = CONST 
    0xe0: ve0 = EQ vdb(0xa9059cbb), v34
    0x2619e: v2619e(0x3479e) = CONST 
    0x261be: JUMPI v2619e(0x3479e), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x3519e]
    =================================
    0xe6: ve6(0xb414d4b6) = CONST 
    0xeb: veb = EQ ve6(0xb414d4b6), v34
    0x26b9e: v26b9e(0x3519e) = CONST 
    0x26bbe: JUMPI v26b9e(0x3519e), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x35b9e]
    =================================
    0xf1: vf1(0xcae9ca51) = CONST 
    0xf6: vf6 = EQ vf1(0xcae9ca51), v34
    0x2759e: v2759e(0x35b9e) = CONST 
    0x275be: JUMPI v2759e(0x35b9e), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x3659e]
    =================================
    0xfc: vfc(0xdd62ed3e) = CONST 
    0x101: v101 = EQ vfc(0xdd62ed3e), v34
    0x27f9e: v27f9e(0x3659e) = CONST 
    0x27fbe: JUMPI v27f9e(0x3659e), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x36f9e]
    =================================
    0x107: v107(0xe4849b32) = CONST 
    0x10c: v10c = EQ v107(0xe4849b32), v34
    0x2899e: v2899e(0x36f9e) = CONST 
    0x289be: JUMPI v2899e(0x36f9e), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x3799e]
    =================================
    0x112: v112(0xe724529c) = CONST 
    0x117: v117 = EQ v112(0xe724529c), v34
    0x2939e: v2939e(0x3799e) = CONST 
    0x293be: JUMPI v2939e(0x3799e), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x2a79e, 0x3839e]
    =================================
    0x11d: v11d(0xf2fde38b) = CONST 
    0x122: v122 = EQ v11d(0xf2fde38b), v34
    0x29d9e: v29d9e(0x3839e) = CONST 
    0x29dbe: JUMPI v29d9e(0x3839e), v122

    Begin block 0x2a79e
    prev=[0x0, 0x11c], succ=[]
    =================================
    0x2a7be: v2a7be(0x127) = CONST 
    0x2a7de: CALLPRIVATE v2a7be(0x127)

    Begin block 0x3839e
    prev=[0x11c], succ=[]
    =================================
    0x383be: v383be(0x46b) = CONST 
    0x383de: CALLPRIVATE v383be(0x46b)

    Begin block 0x3799e
    prev=[0x111], succ=[]
    =================================
    0x379be: v379be(0x447) = CONST 
    0x379de: CALLPRIVATE v379be(0x447)

    Begin block 0x36f9e
    prev=[0x106], succ=[]
    =================================
    0x36fbe: v36fbe(0x431) = CONST 
    0x36fde: CALLPRIVATE v36fbe(0x431)

    Begin block 0x3659e
    prev=[0xfb], succ=[]
    =================================
    0x365be: v365be(0x40c) = CONST 
    0x365de: CALLPRIVATE v365be(0x40c)

    Begin block 0x35b9e
    prev=[0xf0], succ=[]
    =================================
    0x35bbe: v35bbe(0x3a7) = CONST 
    0x35bde: CALLPRIVATE v35bbe(0x3a7)

    Begin block 0x3519e
    prev=[0xe5], succ=[]
    =================================
    0x351be: v351be(0x388) = CONST 
    0x351de: CALLPRIVATE v351be(0x388)

    Begin block 0x3479e
    prev=[0xda], succ=[]
    =================================
    0x347be: v347be(0x366) = CONST 
    0x347de: CALLPRIVATE v347be(0x366)

    Begin block 0x33d9e
    prev=[0xcf], succ=[]
    =================================
    0x33dbe: v33dbe(0x35e) = CONST 
    0x33dde: CALLPRIVATE v33dbe(0x35e)

    Begin block 0x3339e
    prev=[0xc4], succ=[]
    =================================
    0x333be: v333be(0x34b) = CONST 
    0x333de: CALLPRIVATE v333be(0x34b)

    Begin block 0x3299e
    prev=[0xb9], succ=[]
    =================================
    0x329be: v329be(0x31c) = CONST 
    0x329de: CALLPRIVATE v329be(0x31c)

    Begin block 0x31f9e
    prev=[0xae], succ=[]
    =================================
    0x31fbe: v31fbe(0x309) = CONST 
    0x31fde: CALLPRIVATE v31fbe(0x309)

    Begin block 0x3159e
    prev=[0xa3], succ=[]
    =================================
    0x315be: v315be(0x2e7) = CONST 
    0x315de: CALLPRIVATE v315be(0x2e7)

    Begin block 0x30b9e
    prev=[0x98], succ=[]
    =================================
    0x30bbe: v30bbe(0x2c5) = CONST 
    0x30bde: CALLPRIVATE v30bbe(0x2c5)

    Begin block 0x3019e
    prev=[0x8d], succ=[]
    =================================
    0x301be: v301be(0x2a6) = CONST 
    0x301de: CALLPRIVATE v301be(0x2a6)

    Begin block 0x2f79e
    prev=[0x82], succ=[]
    =================================
    0x2f7be: v2f7be(0x293) = CONST 
    0x2f7de: CALLPRIVATE v2f7be(0x293)

    Begin block 0x2ed9e
    prev=[0x77], succ=[]
    =================================
    0x2edbe: v2edbe(0x27d) = CONST 
    0x2edde: CALLPRIVATE v2edbe(0x27d)

    Begin block 0x2e39e
    prev=[0x6c], succ=[]
    =================================
    0x2e3be: v2e3be(0x254) = CONST 
    0x2e3de: CALLPRIVATE v2e3be(0x254)

    Begin block 0x2d99e
    prev=[0x61], succ=[]
    =================================
    0x2d9be: v2d9be(0x22c) = CONST 
    0x2d9de: CALLPRIVATE v2d9be(0x22c)

    Begin block 0x2cf9e
    prev=[0x56], succ=[]
    =================================
    0x2cfbe: v2cfbe(0x207) = CONST 
    0x2cfde: CALLPRIVATE v2cfbe(0x207)

    Begin block 0x2c59e
    prev=[0x4b], succ=[]
    =================================
    0x2c5be: v2c5be(0x1d1) = CONST 
    0x2c5de: CALLPRIVATE v2c5be(0x1d1)

    Begin block 0x2bb9e
    prev=[0x40], succ=[]
    =================================
    0x2bbbe: v2bbbe(0x147) = CONST 
    0x2bbde: CALLPRIVATE v2bbbe(0x147)

    Begin block 0x2b19e
    prev=[0xd], succ=[]
    =================================
    0x2b1be: v2b1be(0x12c) = CONST 
    0x2b1de: CALLPRIVATE v2b1be(0x12c)

}

function fallback()() public {
    Begin block 0x127
    prev=[], succ=[]
    =================================
    0x128: v128(0x0) = CONST 
    0x12b: REVERT v128(0x0), v128(0x0)

}

function setPrices(uint256,uint256)() public {
    Begin block 0x12c
    prev=[], succ=[0x133, 0x137]
    =================================
    0x12d: v12d = CALLVALUE 
    0x12e: v12e = ISZERO v12d
    0x12f: v12f(0x137) = CONST 
    0x132: JUMPI v12f(0x137), v12e

    Begin block 0x133
    prev=[0x12c], succ=[]
    =================================
    0x133: v133(0x0) = CONST 
    0x136: REVERT v133(0x0), v133(0x0)

    Begin block 0x137
    prev=[0x12c], succ=[0x48a]
    =================================
    0x138: v138(0xab88) = CONST 
    0x13b: v13b(0x4) = CONST 
    0x13d: v13d = CALLDATALOAD v13b(0x4)
    0x13e: v13e(0x24) = CONST 
    0x140: v140 = CALLDATALOAD v13e(0x24)
    0x141: v141(0x48a) = CONST 
    0x144: JUMP v141(0x48a)

    Begin block 0x48a
    prev=[0x137], succ=[0x4a1, 0x4a5]
    =================================
    0x48b: v48b(0x0) = CONST 
    0x48d: v48d = SLOAD v48b(0x0)
    0x48e: v48e = CALLER 
    0x48f: v48f(0x1) = CONST 
    0x491: v491(0xa0) = CONST 
    0x493: v493(0x2) = CONST 
    0x495: v495(0x10000000000000000000000000000000000000000) = EXP v493(0x2), v491(0xa0)
    0x496: v496(0xffffffffffffffffffffffffffffffffffffffff) = SUB v495(0x10000000000000000000000000000000000000000), v48f(0x1)
    0x499: v499 = AND v496(0xffffffffffffffffffffffffffffffffffffffff), v48e
    0x49b: v49b = AND v48d, v496(0xffffffffffffffffffffffffffffffffffffffff)
    0x49c: v49c = EQ v49b, v499
    0x49d: v49d(0x4a5) = CONST 
    0x4a0: JUMPI v49d(0x4a5), v49c

    Begin block 0x4a1
    prev=[0x48a], succ=[]
    =================================
    0x4a1: v4a1(0x0) = CONST 
    0x4a4: REVERT v4a1(0x0), v4a1(0x0)

    Begin block 0x4a5
    prev=[0x48a], succ=[0xab88]
    =================================
    0x4a6: v4a6(0x7) = CONST 
    0x4ab: SSTORE v4a6(0x7), v13d
    0x4ac: v4ac(0x8) = CONST 
    0x4ae: SSTORE v4ac(0x8), v140
    0x4af: JUMP v138(0xab88)

    Begin block 0xab88
    prev=[0x4a5], succ=[]
    =================================
    0xab89: STOP 

}

function name()() public {
    Begin block 0x147
    prev=[], succ=[0x14e, 0x152]
    =================================
    0x148: v148 = CALLVALUE 
    0x149: v149 = ISZERO v148
    0x14a: v14a(0x152) = CONST 
    0x14d: JUMPI v14a(0x152), v149

    Begin block 0x14e
    prev=[0x147], succ=[]
    =================================
    0x14e: v14e(0x0) = CONST 
    0x151: REVERT v14e(0x0), v14e(0x0)

    Begin block 0x152
    prev=[0x147], succ=[0xaba9]
    =================================
    0x153: v153(0xaba9) = CONST 
    0x156: v156(0x4b0) = CONST 
    0x159: v159_0, v159_1 = CALLPRIVATE v156(0x4b0), v153(0xaba9)

    Begin block 0xaba9
    prev=[0x152], succ=[0x17e0x147]
    =================================
    0xabaa: vabaa(0x40) = CONST 
    0xabac: vabac = MLOAD vabaa(0x40)
    0xabad: vabad(0x20) = CONST 
    0xabb1: MSTORE vabac, vabad(0x20)
    0xabb5: vabb5 = ADD vabac, vabad(0x20)
    0xabb9: vabb9 = MLOAD v159_0
    0xabbb: MSTORE vabb5, vabb9
    0xabbc: vabbc(0x20) = CONST 
    0xabbe: vabbe = ADD vabbc(0x20), vabb5
    0xabc2: vabc2 = MLOAD v159_0
    0xabc4: vabc4(0x20) = CONST 
    0xabc6: vabc6 = ADD vabc4(0x20), v159_0
    0xabcb: vabcb(0x0) = CONST 
    0xc3e3: vc3e3(0x17e) = CONST 
    0xc403: JUMP vc3e3(0x17e)

    Begin block 0x17e0x147
    prev=[0xaba9, 0x1870x147], succ=[0x1960x147, 0x1870x147]
    =================================
    0x17e0x147_0x0: v17e147_0 = PHI vabcb(0x0), v147191
    0x1810x147: v147181 = LT v17e147_0, vabc2
    0x1820x147: v147182 = ISZERO v147181
    0x1830x147: v147183(0x196) = CONST 
    0x1860x147: JUMPI v147183(0x196), v147182

    Begin block 0x1960x147
    prev=[0x17e0x147], succ=[0x1aa0x147, 0x1c30x147]
    =================================
    0x19f0x147: v14719f = ADD vabc2, vabbe
    0x1a10x147: v1471a1(0x1f) = CONST 
    0x1a30x147: v1471a3 = AND v1471a1(0x1f), vabc2
    0x1a50x147: v1471a5 = ISZERO v1471a3
    0x1a60x147: v1471a6(0x1c3) = CONST 
    0x1a90x147: JUMPI v1471a6(0x1c3), v1471a5

    Begin block 0x1aa0x147
    prev=[0x1960x147], succ=[0x1c30x147]
    =================================
    0x1ac0x147: v1471ac = SUB v14719f, v1471a3
    0x1ae0x147: v1471ae = MLOAD v1471ac
    0x1af0x147: v1471af(0x1) = CONST 
    0x1b20x147: v1471b2(0x20) = CONST 
    0x1b40x147: v1471b4 = SUB v1471b2(0x20), v1471a3
    0x1b50x147: v1471b5(0x100) = CONST 
    0x1b80x147: v1471b8 = EXP v1471b5(0x100), v1471b4
    0x1b90x147: v1471b9 = SUB v1471b8, v1471af(0x1)
    0x1ba0x147: v1471ba = NOT v1471b9
    0x1bb0x147: v1471bb = AND v1471ba, v1471ae
    0x1bd0x147: MSTORE v1471ac, v1471bb
    0x1be0x147: v1471be(0x20) = CONST 
    0x1c00x147: v1471c0 = ADD v1471be(0x20), v1471ac
    0x23940x147: v1472394(0x1c3) = CONST 
    0x23b40x147: JUMP v1472394(0x1c3)

    Begin block 0x1c30x147
    prev=[0x1960x147, 0x1aa0x147], succ=[]
    =================================
    0x1c30x147_0x1: v1c3147_1 = PHI v1471c0, v14719f
    0x1c90x147: v1471c9(0x40) = CONST 
    0x1cb0x147: v1471cb = MLOAD v1471c9(0x40)
    0x1ce0x147: v1471ce = SUB v1c3147_1, v1471cb
    0x1d00x147: RETURN v1471cb, v1471ce

    Begin block 0x1870x147
    prev=[0x17e0x147], succ=[0x17e0x147]
    =================================
    0x1870x147_0x0: v187147_0 = PHI vabcb(0x0), v147191
    0x1890x147: v147189 = ADD vabc6, v187147_0
    0x18a0x147: v14718a = MLOAD v147189
    0x18d0x147: v14718d = ADD v187147_0, vabbe
    0x18e0x147: MSTORE v14718d, v14718a
    0x18f0x147: v14718f(0x20) = CONST 
    0x1910x147: v147191 = ADD v14718f(0x20), v187147_0
    0x1920x147: v147192(0x17e) = CONST 
    0x1950x147: JUMP v147192(0x17e)

}

function approve(address,uint256)() public {
    Begin block 0x1d1
    prev=[], succ=[0x1d8, 0x1dc]
    =================================
    0x1d2: v1d2 = CALLVALUE 
    0x1d3: v1d3 = ISZERO v1d2
    0x1d4: v1d4(0x1dc) = CONST 
    0x1d7: JUMPI v1d4(0x1dc), v1d3

    Begin block 0x1d8
    prev=[0x1d1], succ=[]
    =================================
    0x1d8: v1d8(0x0) = CONST 
    0x1db: REVERT v1d8(0x0), v1d8(0x0)

    Begin block 0x1dc
    prev=[0x1d1], succ=[0xc423]
    =================================
    0x1dd: v1dd(0xc423) = CONST 
    0x1e0: v1e0(0x1) = CONST 
    0x1e2: v1e2(0xa0) = CONST 
    0x1e4: v1e4(0x2) = CONST 
    0x1e6: v1e6(0x10000000000000000000000000000000000000000) = EXP v1e4(0x2), v1e2(0xa0)
    0x1e7: v1e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e6(0x10000000000000000000000000000000000000000), v1e0(0x1)
    0x1e8: v1e8(0x4) = CONST 
    0x1ea: v1ea = CALLDATALOAD v1e8(0x4)
    0x1eb: v1eb = AND v1ea, v1e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ec: v1ec(0x24) = CONST 
    0x1ee: v1ee = CALLDATALOAD v1ec(0x24)
    0x1ef: v1ef(0x54e) = CONST 
    0x1f2: v1f2_0 = CALLPRIVATE v1ef(0x54e), v1ee, v1eb, v1dd(0xc423)

    Begin block 0xc423
    prev=[0x1dc], succ=[]
    =================================
    0xc424: vc424(0x40) = CONST 
    0xc426: vc426 = MLOAD vc424(0x40)
    0xc428: vc428 = ISZERO v1f2_0
    0xc429: vc429 = ISZERO vc428
    0xc42b: MSTORE vc426, vc429
    0xc42c: vc42c(0x20) = CONST 
    0xc42e: vc42e = ADD vc42c(0x20), vc426
    0xc42f: vc42f(0x40) = CONST 
    0xc431: vc431 = MLOAD vc42f(0x40)
    0xc434: vc434 = SUB vc42e, vc431
    0xc436: RETURN vc431, vc434

}

function totalSupply()() public {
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
    prev=[0x207], succ=[0x57e]
    =================================
    0x213: v213(0xc456) = CONST 
    0x216: v216(0x57e) = CONST 
    0x219: JUMP v216(0x57e)

    Begin block 0x57e
    prev=[0x212], succ=[0xc456]
    =================================
    0x57f: v57f(0x4) = CONST 
    0x581: v581 = SLOAD v57f(0x4)
    0x583: JUMP v213(0xc456)

    Begin block 0xc456
    prev=[0x57e], succ=[]
    =================================
    0xc457: vc457(0x40) = CONST 
    0xc459: vc459 = MLOAD vc457(0x40)
    0xc45c: MSTORE vc459, v581
    0xc45d: vc45d(0x20) = CONST 
    0xc45f: vc45f = ADD vc45d(0x20), vc459
    0xc460: vc460(0x40) = CONST 
    0xc462: vc462 = MLOAD vc460(0x40)
    0xc465: vc465 = SUB vc45f, vc462
    0xc467: RETURN vc462, vc465

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x22c
    prev=[], succ=[0x233, 0x237]
    =================================
    0x22d: v22d = CALLVALUE 
    0x22e: v22e = ISZERO v22d
    0x22f: v22f(0x237) = CONST 
    0x232: JUMPI v22f(0x237), v22e

    Begin block 0x233
    prev=[0x22c], succ=[]
    =================================
    0x233: v233(0x0) = CONST 
    0x236: REVERT v233(0x0), v233(0x0)

    Begin block 0x237
    prev=[0x22c], succ=[0x584]
    =================================
    0x238: v238(0xc487) = CONST 
    0x23b: v23b(0x1) = CONST 
    0x23d: v23d(0xa0) = CONST 
    0x23f: v23f(0x2) = CONST 
    0x241: v241(0x10000000000000000000000000000000000000000) = EXP v23f(0x2), v23d(0xa0)
    0x242: v242(0xffffffffffffffffffffffffffffffffffffffff) = SUB v241(0x10000000000000000000000000000000000000000), v23b(0x1)
    0x243: v243(0x4) = CONST 
    0x245: v245 = CALLDATALOAD v243(0x4)
    0x247: v247 = AND v242(0xffffffffffffffffffffffffffffffffffffffff), v245
    0x249: v249(0x24) = CONST 
    0x24b: v24b = CALLDATALOAD v249(0x24)
    0x24c: v24c = AND v24b, v242(0xffffffffffffffffffffffffffffffffffffffff)
    0x24d: v24d(0x44) = CONST 
    0x24f: v24f = CALLDATALOAD v24d(0x44)
    0x250: v250(0x584) = CONST 
    0x253: JUMP v250(0x584)

    Begin block 0x584
    prev=[0x237], succ=[0x5b5, 0x5b9]
    =================================
    0x585: v585(0x1) = CONST 
    0x587: v587(0xa0) = CONST 
    0x589: v589(0x2) = CONST 
    0x58b: v58b(0x10000000000000000000000000000000000000000) = EXP v589(0x2), v587(0xa0)
    0x58c: v58c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v58b(0x10000000000000000000000000000000000000000), v585(0x1)
    0x58f: v58f = AND v247, v58c(0xffffffffffffffffffffffffffffffffffffffff)
    0x590: v590(0x0) = CONST 
    0x594: MSTORE v590(0x0), v58f
    0x595: v595(0x6) = CONST 
    0x597: v597(0x20) = CONST 
    0x59b: MSTORE v597(0x20), v595(0x6)
    0x59c: v59c(0x40) = CONST 
    0x5a0: v5a0 = SHA3 v590(0x0), v59c(0x40)
    0x5a1: v5a1 = CALLER 
    0x5a4: v5a4 = AND v58c(0xffffffffffffffffffffffffffffffffffffffff), v5a1
    0x5a6: MSTORE v590(0x0), v5a4
    0x5a9: MSTORE v597(0x20), v5a0
    0x5ac: v5ac = SHA3 v590(0x0), v59c(0x40)
    0x5ad: v5ad = SLOAD v5ac
    0x5af: v5af = GT v24f, v5ad
    0x5b0: v5b0 = ISZERO v5af
    0x5b1: v5b1(0x5b9) = CONST 
    0x5b4: JUMPI v5b1(0x5b9), v5b0

    Begin block 0x5b5
    prev=[0x584], succ=[]
    =================================
    0x5b5: v5b5(0x0) = CONST 
    0x5b8: REVERT v5b5(0x0), v5b5(0x0)

    Begin block 0x5b9
    prev=[0x584], succ=[0x5f1]
    =================================
    0x5ba: v5ba(0x1) = CONST 
    0x5bc: v5bc(0xa0) = CONST 
    0x5be: v5be(0x2) = CONST 
    0x5c0: v5c0(0x10000000000000000000000000000000000000000) = EXP v5be(0x2), v5bc(0xa0)
    0x5c1: v5c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c0(0x10000000000000000000000000000000000000000), v5ba(0x1)
    0x5c4: v5c4 = AND v247, v5c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c5: v5c5(0x0) = CONST 
    0x5c9: MSTORE v5c5(0x0), v5c4
    0x5ca: v5ca(0x6) = CONST 
    0x5cc: v5cc(0x20) = CONST 
    0x5d0: MSTORE v5cc(0x20), v5ca(0x6)
    0x5d1: v5d1(0x40) = CONST 
    0x5d5: v5d5 = SHA3 v5c5(0x0), v5d1(0x40)
    0x5d6: v5d6 = CALLER 
    0x5d9: v5d9 = AND v5c1(0xffffffffffffffffffffffffffffffffffffffff), v5d6
    0x5db: MSTORE v5c5(0x0), v5d9
    0x5de: MSTORE v5cc(0x20), v5d5
    0x5df: v5df = SHA3 v5c5(0x0), v5d1(0x40)
    0x5e1: v5e1 = SLOAD v5df
    0x5e4: v5e4 = SUB v5e1, v24f
    0x5e6: SSTORE v5df, v5e4
    0x5e7: v5e7(0x5f1) = CONST 
    0x5ed: v5ed(0xb87) = CONST 
    0x5f0: CALLPRIVATE v5ed(0xb87), v24f, v24c, v247, v5e7(0x5f1)

    Begin block 0x5f1
    prev=[0x5b9], succ=[0xc487]
    =================================
    0x5f3: v5f3(0x1) = CONST 
    0x5fa: JUMP v238(0xc487)

    Begin block 0xc487
    prev=[0x5f1], succ=[]
    =================================
    0xc488: vc488(0x40) = CONST 
    0xc48a: vc48a = MLOAD vc488(0x40)
    0xc48c: vc48c = ISZERO v5f3(0x1)
    0xc48d: vc48d = ISZERO vc48c
    0xc48f: MSTORE vc48a, vc48d
    0xc490: vc490(0x20) = CONST 
    0xc492: vc492 = ADD vc490(0x20), vc48a
    0xc493: vc493(0x40) = CONST 
    0xc495: vc495 = MLOAD vc493(0x40)
    0xc498: vc498 = SUB vc492, vc495
    0xc49a: RETURN vc495, vc498

}

function decimals()() public {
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
    prev=[0x254], succ=[0x5fb]
    =================================
    0x260: v260(0x267) = CONST 
    0x263: v263(0x5fb) = CONST 
    0x266: JUMP v263(0x5fb)

    Begin block 0x5fb
    prev=[0x25f], succ=[0x267]
    =================================
    0x5fc: v5fc(0x3) = CONST 
    0x5fe: v5fe = SLOAD v5fc(0x3)
    0x5ff: v5ff(0xff) = CONST 
    0x601: v601 = AND v5ff(0xff), v5fe
    0x603: JUMP v260(0x267)

    Begin block 0x267
    prev=[0x5fb], succ=[]
    =================================
    0x268: v268(0x40) = CONST 
    0x26a: v26a = MLOAD v268(0x40)
    0x26b: v26b(0xff) = CONST 
    0x26f: v26f = AND v601, v26b(0xff)
    0x271: MSTORE v26a, v26f
    0x272: v272(0x20) = CONST 
    0x274: v274 = ADD v272(0x20), v26a
    0x275: v275(0x40) = CONST 
    0x277: v277 = MLOAD v275(0x40)
    0x27a: v27a = SUB v274, v277
    0x27c: RETURN v277, v27a

}

function burn(uint256)() public {
    Begin block 0x27d
    prev=[], succ=[0x284, 0x288]
    =================================
    0x27e: v27e = CALLVALUE 
    0x27f: v27f = ISZERO v27e
    0x280: v280(0x288) = CONST 
    0x283: JUMPI v280(0x288), v27f

    Begin block 0x284
    prev=[0x27d], succ=[]
    =================================
    0x284: v284(0x0) = CONST 
    0x287: REVERT v284(0x0), v284(0x0)

    Begin block 0x288
    prev=[0x27d], succ=[0x604]
    =================================
    0x289: v289(0xc4ba) = CONST 
    0x28c: v28c(0x4) = CONST 
    0x28e: v28e = CALLDATALOAD v28c(0x4)
    0x28f: v28f(0x604) = CONST 
    0x292: JUMP v28f(0x604)

    Begin block 0x604
    prev=[0x288], succ=[0x626, 0x62a]
    =================================
    0x605: v605(0x1) = CONST 
    0x607: v607(0xa0) = CONST 
    0x609: v609(0x2) = CONST 
    0x60b: v60b(0x10000000000000000000000000000000000000000) = EXP v609(0x2), v607(0xa0)
    0x60c: v60c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v60b(0x10000000000000000000000000000000000000000), v605(0x1)
    0x60d: v60d = CALLER 
    0x60e: v60e = AND v60d, v60c(0xffffffffffffffffffffffffffffffffffffffff)
    0x60f: v60f(0x0) = CONST 
    0x613: MSTORE v60f(0x0), v60e
    0x614: v614(0x5) = CONST 
    0x616: v616(0x20) = CONST 
    0x618: MSTORE v616(0x20), v614(0x5)
    0x619: v619(0x40) = CONST 
    0x61c: v61c = SHA3 v60f(0x0), v619(0x40)
    0x61d: v61d = SLOAD v61c
    0x620: v620 = LT v61d, v28e
    0x621: v621 = ISZERO v620
    0x622: v622(0x62a) = CONST 
    0x625: JUMPI v622(0x62a), v621

    Begin block 0x626
    prev=[0x604], succ=[]
    =================================
    0x626: v626(0x0) = CONST 
    0x629: REVERT v626(0x0), v626(0x0)

    Begin block 0x62a
    prev=[0x604], succ=[0xc4ba]
    =================================
    0x62b: v62b(0x1) = CONST 
    0x62d: v62d(0xa0) = CONST 
    0x62f: v62f(0x2) = CONST 
    0x631: v631(0x10000000000000000000000000000000000000000) = EXP v62f(0x2), v62d(0xa0)
    0x632: v632(0xffffffffffffffffffffffffffffffffffffffff) = SUB v631(0x10000000000000000000000000000000000000000), v62b(0x1)
    0x633: v633 = CALLER 
    0x634: v634 = AND v633, v632(0xffffffffffffffffffffffffffffffffffffffff)
    0x635: v635(0x0) = CONST 
    0x639: MSTORE v635(0x0), v634
    0x63a: v63a(0x5) = CONST 
    0x63c: v63c(0x20) = CONST 
    0x63e: MSTORE v63c(0x20), v63a(0x5)
    0x63f: v63f(0x40) = CONST 
    0x644: v644 = SHA3 v635(0x0), v63f(0x40)
    0x646: v646 = SLOAD v644
    0x649: v649 = SUB v646, v28e
    0x64b: SSTORE v644, v649
    0x64c: v64c(0x4) = CONST 
    0x64f: v64f = SLOAD v64c(0x4)
    0x652: v652 = SUB v64f, v28e
    0x654: SSTORE v64c(0x4), v652
    0x655: v655(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x679: v679 = MLOAD v63f(0x40)
    0x67c: MSTORE v679, v28e
    0x67d: v67d(0x20) = CONST 
    0x67f: v67f = ADD v67d(0x20), v679
    0x680: v680(0x40) = CONST 
    0x682: v682 = MLOAD v680(0x40)
    0x685: v685 = SUB v67f, v682
    0x687: LOG2 v682, v685, v655(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v634
    0x689: v689(0x1) = CONST 
    0x68e: JUMP v289(0xc4ba)

    Begin block 0xc4ba
    prev=[0x62a], succ=[]
    =================================
    0xc4bb: vc4bb(0x40) = CONST 
    0xc4bd: vc4bd = MLOAD vc4bb(0x40)
    0xc4bf: vc4bf = ISZERO v689(0x1)
    0xc4c0: vc4c0 = ISZERO vc4bf
    0xc4c2: MSTORE vc4bd, vc4c0
    0xc4c3: vc4c3(0x20) = CONST 
    0xc4c5: vc4c5 = ADD vc4c3(0x20), vc4bd
    0xc4c6: vc4c6(0x40) = CONST 
    0xc4c8: vc4c8 = MLOAD vc4c6(0x40)
    0xc4cb: vc4cb = SUB vc4c5, vc4c8
    0xc4cd: RETURN vc4c8, vc4cb

}

function sellPrice()() public {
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
    prev=[0x293], succ=[0x68f]
    =================================
    0x29f: v29f(0xc4ed) = CONST 
    0x2a2: v2a2(0x68f) = CONST 
    0x2a5: JUMP v2a2(0x68f)

    Begin block 0x68f
    prev=[0x29e], succ=[0xc4ed]
    =================================
    0x690: v690(0x7) = CONST 
    0x692: v692 = SLOAD v690(0x7)
    0x694: JUMP v29f(0xc4ed)

    Begin block 0xc4ed
    prev=[0x68f], succ=[]
    =================================
    0xc4ee: vc4ee(0x40) = CONST 
    0xc4f0: vc4f0 = MLOAD vc4ee(0x40)
    0xc4f3: MSTORE vc4f0, v692
    0xc4f4: vc4f4(0x20) = CONST 
    0xc4f6: vc4f6 = ADD vc4f4(0x20), vc4f0
    0xc4f7: vc4f7(0x40) = CONST 
    0xc4f9: vc4f9 = MLOAD vc4f7(0x40)
    0xc4fc: vc4fc = SUB vc4f6, vc4f9
    0xc4fe: RETURN vc4f9, vc4fc

}

function balanceOf(address)() public {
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
    prev=[0x2a6], succ=[0x695]
    =================================
    0x2b2: v2b2(0xc51e) = CONST 
    0x2b5: v2b5(0x1) = CONST 
    0x2b7: v2b7(0xa0) = CONST 
    0x2b9: v2b9(0x2) = CONST 
    0x2bb: v2bb(0x10000000000000000000000000000000000000000) = EXP v2b9(0x2), v2b7(0xa0)
    0x2bc: v2bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bb(0x10000000000000000000000000000000000000000), v2b5(0x1)
    0x2bd: v2bd(0x4) = CONST 
    0x2bf: v2bf = CALLDATALOAD v2bd(0x4)
    0x2c0: v2c0 = AND v2bf, v2bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c1: v2c1(0x695) = CONST 
    0x2c4: JUMP v2c1(0x695)

    Begin block 0x695
    prev=[0x2b1], succ=[0xc51e]
    =================================
    0x696: v696(0x5) = CONST 
    0x698: v698(0x20) = CONST 
    0x69a: MSTORE v698(0x20), v696(0x5)
    0x69b: v69b(0x0) = CONST 
    0x69f: MSTORE v69b(0x0), v2c0
    0x6a0: v6a0(0x40) = CONST 
    0x6a3: v6a3 = SHA3 v69b(0x0), v6a0(0x40)
    0x6a4: v6a4 = SLOAD v6a3
    0x6a6: JUMP v2b2(0xc51e)

    Begin block 0xc51e
    prev=[0x695], succ=[]
    =================================
    0xc51f: vc51f(0x40) = CONST 
    0xc521: vc521 = MLOAD vc51f(0x40)
    0xc524: MSTORE vc521, v6a4
    0xc525: vc525(0x20) = CONST 
    0xc527: vc527 = ADD vc525(0x20), vc521
    0xc528: vc528(0x40) = CONST 
    0xc52a: vc52a = MLOAD vc528(0x40)
    0xc52d: vc52d = SUB vc527, vc52a
    0xc52f: RETURN vc52a, vc52d

}

function mintToken(address,uint256)() public {
    Begin block 0x2c5
    prev=[], succ=[0x2cc, 0x2d0]
    =================================
    0x2c6: v2c6 = CALLVALUE 
    0x2c7: v2c7 = ISZERO v2c6
    0x2c8: v2c8(0x2d0) = CONST 
    0x2cb: JUMPI v2c8(0x2d0), v2c7

    Begin block 0x2cc
    prev=[0x2c5], succ=[]
    =================================
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: REVERT v2cc(0x0), v2cc(0x0)

    Begin block 0x2d0
    prev=[0x2c5], succ=[0x6a7]
    =================================
    0x2d1: v2d1(0xc54f) = CONST 
    0x2d4: v2d4(0x1) = CONST 
    0x2d6: v2d6(0xa0) = CONST 
    0x2d8: v2d8(0x2) = CONST 
    0x2da: v2da(0x10000000000000000000000000000000000000000) = EXP v2d8(0x2), v2d6(0xa0)
    0x2db: v2db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2da(0x10000000000000000000000000000000000000000), v2d4(0x1)
    0x2dc: v2dc(0x4) = CONST 
    0x2de: v2de = CALLDATALOAD v2dc(0x4)
    0x2df: v2df = AND v2de, v2db(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e0: v2e0(0x24) = CONST 
    0x2e2: v2e2 = CALLDATALOAD v2e0(0x24)
    0x2e3: v2e3(0x6a7) = CONST 
    0x2e6: JUMP v2e3(0x6a7)

    Begin block 0x6a7
    prev=[0x2d0], succ=[0x6be, 0x6c2]
    =================================
    0x6a8: v6a8(0x0) = CONST 
    0x6aa: v6aa = SLOAD v6a8(0x0)
    0x6ab: v6ab = CALLER 
    0x6ac: v6ac(0x1) = CONST 
    0x6ae: v6ae(0xa0) = CONST 
    0x6b0: v6b0(0x2) = CONST 
    0x6b2: v6b2(0x10000000000000000000000000000000000000000) = EXP v6b0(0x2), v6ae(0xa0)
    0x6b3: v6b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b2(0x10000000000000000000000000000000000000000), v6ac(0x1)
    0x6b6: v6b6 = AND v6b3(0xffffffffffffffffffffffffffffffffffffffff), v6ab
    0x6b8: v6b8 = AND v6aa, v6b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b9: v6b9 = EQ v6b8, v6b6
    0x6ba: v6ba(0x6c2) = CONST 
    0x6bd: JUMPI v6ba(0x6c2), v6b9

    Begin block 0x6be
    prev=[0x6a7], succ=[]
    =================================
    0x6be: v6be(0x0) = CONST 
    0x6c1: REVERT v6be(0x0), v6be(0x0)

    Begin block 0x6c2
    prev=[0x6a7], succ=[0xc54f]
    =================================
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5(0xa0) = CONST 
    0x6c7: v6c7(0x2) = CONST 
    0x6c9: v6c9(0x10000000000000000000000000000000000000000) = EXP v6c7(0x2), v6c5(0xa0)
    0x6ca: v6ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c9(0x10000000000000000000000000000000000000000), v6c3(0x1)
    0x6cd: v6cd = AND v2df, v6ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ce: v6ce(0x0) = CONST 
    0x6d2: MSTORE v6ce(0x0), v6cd
    0x6d3: v6d3(0x5) = CONST 
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: MSTORE v6d5(0x20), v6d3(0x5)
    0x6d8: v6d8(0x40) = CONST 
    0x6dc: v6dc = SHA3 v6ce(0x0), v6d8(0x40)
    0x6de: v6de = SLOAD v6dc
    0x6e0: v6e0 = ADD v2e2, v6de
    0x6e2: SSTORE v6dc, v6e0
    0x6e3: v6e3(0x4) = CONST 
    0x6e6: v6e6 = SLOAD v6e3(0x4)
    0x6e8: v6e8 = ADD v2e2, v6e6
    0x6ea: SSTORE v6e3(0x4), v6e8
    0x6eb: v6eb = ADDRESS 
    0x6ee: v6ee = AND v6ca(0xffffffffffffffffffffffffffffffffffffffff), v6eb
    0x6f0: v6f0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x714: v714 = MLOAD v6d8(0x40)
    0x717: MSTORE v714, v2e2
    0x718: v718(0x20) = CONST 
    0x71a: v71a = ADD v718(0x20), v714
    0x71b: v71b(0x40) = CONST 
    0x71d: v71d = MLOAD v71b(0x40)
    0x720: v720 = SUB v71a, v71d
    0x722: LOG3 v71d, v720, v6f0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v6ce(0x0), v6ee
    0x724: v724(0x1) = CONST 
    0x726: v726(0xa0) = CONST 
    0x728: v728(0x2) = CONST 
    0x72a: v72a(0x10000000000000000000000000000000000000000) = EXP v728(0x2), v726(0xa0)
    0x72b: v72b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72a(0x10000000000000000000000000000000000000000), v724(0x1)
    0x72c: v72c = AND v72b(0xffffffffffffffffffffffffffffffffffffffff), v2df
    0x72d: v72d = ADDRESS 
    0x72e: v72e(0x1) = CONST 
    0x730: v730(0xa0) = CONST 
    0x732: v732(0x2) = CONST 
    0x734: v734(0x10000000000000000000000000000000000000000) = EXP v732(0x2), v730(0xa0)
    0x735: v735(0xffffffffffffffffffffffffffffffffffffffff) = SUB v734(0x10000000000000000000000000000000000000000), v72e(0x1)
    0x736: v736 = AND v735(0xffffffffffffffffffffffffffffffffffffffff), v72d
    0x737: v737(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x759: v759(0x40) = CONST 
    0x75b: v75b = MLOAD v759(0x40)
    0x75e: MSTORE v75b, v2e2
    0x75f: v75f(0x20) = CONST 
    0x761: v761 = ADD v75f(0x20), v75b
    0x762: v762(0x40) = CONST 
    0x764: v764 = MLOAD v762(0x40)
    0x767: v767 = SUB v761, v764
    0x769: LOG3 v764, v767, v737(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v736, v72c
    0x76c: JUMP v2d1(0xc54f)

    Begin block 0xc54f
    prev=[0x6c2], succ=[]
    =================================
    0xc550: STOP 

}

function burnFrom(address,uint256)() public {
    Begin block 0x2e7
    prev=[], succ=[0x2ee, 0x2f2]
    =================================
    0x2e8: v2e8 = CALLVALUE 
    0x2e9: v2e9 = ISZERO v2e8
    0x2ea: v2ea(0x2f2) = CONST 
    0x2ed: JUMPI v2ea(0x2f2), v2e9

    Begin block 0x2ee
    prev=[0x2e7], succ=[]
    =================================
    0x2ee: v2ee(0x0) = CONST 
    0x2f1: REVERT v2ee(0x0), v2ee(0x0)

    Begin block 0x2f2
    prev=[0x2e7], succ=[0x76d]
    =================================
    0x2f3: v2f3(0xc570) = CONST 
    0x2f6: v2f6(0x1) = CONST 
    0x2f8: v2f8(0xa0) = CONST 
    0x2fa: v2fa(0x2) = CONST 
    0x2fc: v2fc(0x10000000000000000000000000000000000000000) = EXP v2fa(0x2), v2f8(0xa0)
    0x2fd: v2fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fc(0x10000000000000000000000000000000000000000), v2f6(0x1)
    0x2fe: v2fe(0x4) = CONST 
    0x300: v300 = CALLDATALOAD v2fe(0x4)
    0x301: v301 = AND v300, v2fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x302: v302(0x24) = CONST 
    0x304: v304 = CALLDATALOAD v302(0x24)
    0x305: v305(0x76d) = CONST 
    0x308: JUMP v305(0x76d)

    Begin block 0x76d
    prev=[0x2f2], succ=[0x78f, 0x793]
    =================================
    0x76e: v76e(0x1) = CONST 
    0x770: v770(0xa0) = CONST 
    0x772: v772(0x2) = CONST 
    0x774: v774(0x10000000000000000000000000000000000000000) = EXP v772(0x2), v770(0xa0)
    0x775: v775(0xffffffffffffffffffffffffffffffffffffffff) = SUB v774(0x10000000000000000000000000000000000000000), v76e(0x1)
    0x777: v777 = AND v301, v775(0xffffffffffffffffffffffffffffffffffffffff)
    0x778: v778(0x0) = CONST 
    0x77c: MSTORE v778(0x0), v777
    0x77d: v77d(0x5) = CONST 
    0x77f: v77f(0x20) = CONST 
    0x781: MSTORE v77f(0x20), v77d(0x5)
    0x782: v782(0x40) = CONST 
    0x785: v785 = SHA3 v778(0x0), v782(0x40)
    0x786: v786 = SLOAD v785
    0x789: v789 = LT v786, v304
    0x78a: v78a = ISZERO v789
    0x78b: v78b(0x793) = CONST 
    0x78e: JUMPI v78b(0x793), v78a

    Begin block 0x78f
    prev=[0x76d], succ=[]
    =================================
    0x78f: v78f(0x0) = CONST 
    0x792: REVERT v78f(0x0), v78f(0x0)

    Begin block 0x793
    prev=[0x76d], succ=[0x7c2, 0x7c6]
    =================================
    0x794: v794(0x1) = CONST 
    0x796: v796(0xa0) = CONST 
    0x798: v798(0x2) = CONST 
    0x79a: v79a(0x10000000000000000000000000000000000000000) = EXP v798(0x2), v796(0xa0)
    0x79b: v79b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v79a(0x10000000000000000000000000000000000000000), v794(0x1)
    0x79e: v79e = AND v301, v79b(0xffffffffffffffffffffffffffffffffffffffff)
    0x79f: v79f(0x0) = CONST 
    0x7a3: MSTORE v79f(0x0), v79e
    0x7a4: v7a4(0x6) = CONST 
    0x7a6: v7a6(0x20) = CONST 
    0x7aa: MSTORE v7a6(0x20), v7a4(0x6)
    0x7ab: v7ab(0x40) = CONST 
    0x7af: v7af = SHA3 v79f(0x0), v7ab(0x40)
    0x7b0: v7b0 = CALLER 
    0x7b3: v7b3 = AND v79b(0xffffffffffffffffffffffffffffffffffffffff), v7b0
    0x7b5: MSTORE v79f(0x0), v7b3
    0x7b8: MSTORE v7a6(0x20), v7af
    0x7b9: v7b9 = SHA3 v79f(0x0), v7ab(0x40)
    0x7ba: v7ba = SLOAD v7b9
    0x7bc: v7bc = GT v304, v7ba
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be(0x7c6) = CONST 
    0x7c1: JUMPI v7be(0x7c6), v7bd

    Begin block 0x7c2
    prev=[0x793], succ=[]
    =================================
    0x7c2: v7c2(0x0) = CONST 
    0x7c5: REVERT v7c2(0x0), v7c2(0x0)

    Begin block 0x7c6
    prev=[0x793], succ=[0xc570]
    =================================
    0x7c7: v7c7(0x1) = CONST 
    0x7c9: v7c9(0xa0) = CONST 
    0x7cb: v7cb(0x2) = CONST 
    0x7cd: v7cd(0x10000000000000000000000000000000000000000) = EXP v7cb(0x2), v7c9(0xa0)
    0x7ce: v7ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7cd(0x10000000000000000000000000000000000000000), v7c7(0x1)
    0x7d1: v7d1 = AND v301, v7ce(0xffffffffffffffffffffffffffffffffffffffff)
    0x7d2: v7d2(0x0) = CONST 
    0x7d6: MSTORE v7d2(0x0), v7d1
    0x7d7: v7d7(0x5) = CONST 
    0x7d9: v7d9(0x20) = CONST 
    0x7dd: MSTORE v7d9(0x20), v7d7(0x5)
    0x7de: v7de(0x40) = CONST 
    0x7e2: v7e2 = SHA3 v7d2(0x0), v7de(0x40)
    0x7e4: v7e4 = SLOAD v7e2
    0x7e7: v7e7 = SUB v7e4, v304
    0x7e9: SSTORE v7e2, v7e7
    0x7ea: v7ea(0x6) = CONST 
    0x7ed: MSTORE v7d9(0x20), v7ea(0x6)
    0x7f0: v7f0 = SHA3 v7d2(0x0), v7de(0x40)
    0x7f1: v7f1 = CALLER 
    0x7f4: v7f4 = AND v7ce(0xffffffffffffffffffffffffffffffffffffffff), v7f1
    0x7f6: MSTORE v7d2(0x0), v7f4
    0x7f9: MSTORE v7d9(0x20), v7f0
    0x7fc: v7fc = SHA3 v7d2(0x0), v7de(0x40)
    0x7fe: v7fe = SLOAD v7fc
    0x801: v801 = SUB v7fe, v304
    0x803: SSTORE v7fc, v801
    0x804: v804(0x4) = CONST 
    0x807: v807 = SLOAD v804(0x4)
    0x80a: v80a = SUB v807, v304
    0x80c: SSTORE v804(0x4), v80a
    0x80e: v80e(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x832: v832 = MLOAD v7de(0x40)
    0x835: MSTORE v832, v304
    0x836: v836(0x20) = CONST 
    0x838: v838 = ADD v836(0x20), v832
    0x839: v839(0x40) = CONST 
    0x83b: v83b = MLOAD v839(0x40)
    0x83e: v83e = SUB v838, v83b
    0x840: LOG2 v83b, v83e, v80e(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v7d1
    0x842: v842(0x1) = CONST 
    0x848: JUMP v2f3(0xc570)

    Begin block 0xc570
    prev=[0x7c6], succ=[]
    =================================
    0xc571: vc571(0x40) = CONST 
    0xc573: vc573 = MLOAD vc571(0x40)
    0xc575: vc575 = ISZERO v842(0x1)
    0xc576: vc576 = ISZERO vc575
    0xc578: MSTORE vc573, vc576
    0xc579: vc579(0x20) = CONST 
    0xc57b: vc57b = ADD vc579(0x20), vc573
    0xc57c: vc57c(0x40) = CONST 
    0xc57e: vc57e = MLOAD vc57c(0x40)
    0xc581: vc581 = SUB vc57b, vc57e
    0xc583: RETURN vc57e, vc581

}

function buyPrice()() public {
    Begin block 0x309
    prev=[], succ=[0x310, 0x314]
    =================================
    0x30a: v30a = CALLVALUE 
    0x30b: v30b = ISZERO v30a
    0x30c: v30c(0x314) = CONST 
    0x30f: JUMPI v30c(0x314), v30b

    Begin block 0x310
    prev=[0x309], succ=[]
    =================================
    0x310: v310(0x0) = CONST 
    0x313: REVERT v310(0x0), v310(0x0)

    Begin block 0x314
    prev=[0x309], succ=[0x849]
    =================================
    0x315: v315(0xc5a3) = CONST 
    0x318: v318(0x849) = CONST 
    0x31b: JUMP v318(0x849)

    Begin block 0x849
    prev=[0x314], succ=[0xc5a3]
    =================================
    0x84a: v84a(0x8) = CONST 
    0x84c: v84c = SLOAD v84a(0x8)
    0x84e: JUMP v315(0xc5a3)

    Begin block 0xc5a3
    prev=[0x849], succ=[]
    =================================
    0xc5a4: vc5a4(0x40) = CONST 
    0xc5a6: vc5a6 = MLOAD vc5a4(0x40)
    0xc5a9: MSTORE vc5a6, v84c
    0xc5aa: vc5aa(0x20) = CONST 
    0xc5ac: vc5ac = ADD vc5aa(0x20), vc5a6
    0xc5ad: vc5ad(0x40) = CONST 
    0xc5af: vc5af = MLOAD vc5ad(0x40)
    0xc5b2: vc5b2 = SUB vc5ac, vc5af
    0xc5b4: RETURN vc5af, vc5b2

}

function owner()() public {
    Begin block 0x31c
    prev=[], succ=[0x323, 0x327]
    =================================
    0x31d: v31d = CALLVALUE 
    0x31e: v31e = ISZERO v31d
    0x31f: v31f(0x327) = CONST 
    0x322: JUMPI v31f(0x327), v31e

    Begin block 0x323
    prev=[0x31c], succ=[]
    =================================
    0x323: v323(0x0) = CONST 
    0x326: REVERT v323(0x0), v323(0x0)

    Begin block 0x327
    prev=[0x31c], succ=[0x84f]
    =================================
    0x328: v328(0x32f) = CONST 
    0x32b: v32b(0x84f) = CONST 
    0x32e: JUMP v32b(0x84f)

    Begin block 0x84f
    prev=[0x327], succ=[0x32f]
    =================================
    0x850: v850(0x0) = CONST 
    0x852: v852 = SLOAD v850(0x0)
    0x853: v853(0x1) = CONST 
    0x855: v855(0xa0) = CONST 
    0x857: v857(0x2) = CONST 
    0x859: v859(0x10000000000000000000000000000000000000000) = EXP v857(0x2), v855(0xa0)
    0x85a: v85a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v859(0x10000000000000000000000000000000000000000), v853(0x1)
    0x85b: v85b = AND v85a(0xffffffffffffffffffffffffffffffffffffffff), v852
    0x85d: JUMP v328(0x32f)

    Begin block 0x32f
    prev=[0x84f], succ=[]
    =================================
    0x330: v330(0x40) = CONST 
    0x332: v332 = MLOAD v330(0x40)
    0x333: v333(0x1) = CONST 
    0x335: v335(0xa0) = CONST 
    0x337: v337(0x2) = CONST 
    0x339: v339(0x10000000000000000000000000000000000000000) = EXP v337(0x2), v335(0xa0)
    0x33a: v33a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v339(0x10000000000000000000000000000000000000000), v333(0x1)
    0x33d: v33d = AND v85b, v33a(0xffffffffffffffffffffffffffffffffffffffff)
    0x33f: MSTORE v332, v33d
    0x340: v340(0x20) = CONST 
    0x342: v342 = ADD v340(0x20), v332
    0x343: v343(0x40) = CONST 
    0x345: v345 = MLOAD v343(0x40)
    0x348: v348 = SUB v342, v345
    0x34a: RETURN v345, v348

}

function symbol()() public {
    Begin block 0x34b
    prev=[], succ=[0x352, 0x356]
    =================================
    0x34c: v34c = CALLVALUE 
    0x34d: v34d = ISZERO v34c
    0x34e: v34e(0x356) = CONST 
    0x351: JUMPI v34e(0x356), v34d

    Begin block 0x352
    prev=[0x34b], succ=[]
    =================================
    0x352: v352(0x0) = CONST 
    0x355: REVERT v352(0x0), v352(0x0)

    Begin block 0x356
    prev=[0x34b], succ=[0xc5d4]
    =================================
    0x357: v357(0xc5d4) = CONST 
    0x35a: v35a(0x85e) = CONST 
    0x35d: v35d_0, v35d_1 = CALLPRIVATE v35a(0x85e), v357(0xc5d4)

    Begin block 0xc5d4
    prev=[0x356], succ=[0x17e0x34b]
    =================================
    0xc5d5: vc5d5(0x40) = CONST 
    0xc5d7: vc5d7 = MLOAD vc5d5(0x40)
    0xc5d8: vc5d8(0x20) = CONST 
    0xc5dc: MSTORE vc5d7, vc5d8(0x20)
    0xc5e0: vc5e0 = ADD vc5d7, vc5d8(0x20)
    0xc5e4: vc5e4 = MLOAD v35d_0
    0xc5e6: MSTORE vc5e0, vc5e4
    0xc5e7: vc5e7(0x20) = CONST 
    0xc5e9: vc5e9 = ADD vc5e7(0x20), vc5e0
    0xc5ed: vc5ed = MLOAD v35d_0
    0xc5ef: vc5ef(0x20) = CONST 
    0xc5f1: vc5f1 = ADD vc5ef(0x20), v35d_0
    0xc5f6: vc5f6(0x0) = CONST 
    0xde0e: vde0e(0x17e) = CONST 
    0xde2e: JUMP vde0e(0x17e)

    Begin block 0x17e0x34b
    prev=[0xc5d4, 0x1870x34b], succ=[0x1960x34b, 0x1870x34b]
    =================================
    0x17e0x34b_0x0: v17e34b_0 = PHI vc5f6(0x0), v34b191
    0x1810x34b: v34b181 = LT v17e34b_0, vc5ed
    0x1820x34b: v34b182 = ISZERO v34b181
    0x1830x34b: v34b183(0x196) = CONST 
    0x1860x34b: JUMPI v34b183(0x196), v34b182

    Begin block 0x1960x34b
    prev=[0x17e0x34b], succ=[0x1c30x34b, 0x1aa0x34b]
    =================================
    0x19f0x34b: v34b19f = ADD vc5ed, vc5e9
    0x1a10x34b: v34b1a1(0x1f) = CONST 
    0x1a30x34b: v34b1a3 = AND v34b1a1(0x1f), vc5ed
    0x1a50x34b: v34b1a5 = ISZERO v34b1a3
    0x1a60x34b: v34b1a6(0x1c3) = CONST 
    0x1a90x34b: JUMPI v34b1a6(0x1c3), v34b1a5

    Begin block 0x1c30x34b
    prev=[0x1960x34b, 0x1aa0x34b], succ=[]
    =================================
    0x1c30x34b_0x1: v1c334b_1 = PHI v34b1c0, v34b19f
    0x1c90x34b: v34b1c9(0x40) = CONST 
    0x1cb0x34b: v34b1cb = MLOAD v34b1c9(0x40)
    0x1ce0x34b: v34b1ce = SUB v1c334b_1, v34b1cb
    0x1d00x34b: RETURN v34b1cb, v34b1ce

    Begin block 0x1aa0x34b
    prev=[0x1960x34b], succ=[0x1c30x34b]
    =================================
    0x1ac0x34b: v34b1ac = SUB v34b19f, v34b1a3
    0x1ae0x34b: v34b1ae = MLOAD v34b1ac
    0x1af0x34b: v34b1af(0x1) = CONST 
    0x1b20x34b: v34b1b2(0x20) = CONST 
    0x1b40x34b: v34b1b4 = SUB v34b1b2(0x20), v34b1a3
    0x1b50x34b: v34b1b5(0x100) = CONST 
    0x1b80x34b: v34b1b8 = EXP v34b1b5(0x100), v34b1b4
    0x1b90x34b: v34b1b9 = SUB v34b1b8, v34b1af(0x1)
    0x1ba0x34b: v34b1ba = NOT v34b1b9
    0x1bb0x34b: v34b1bb = AND v34b1ba, v34b1ae
    0x1bd0x34b: MSTORE v34b1ac, v34b1bb
    0x1be0x34b: v34b1be(0x20) = CONST 
    0x1c00x34b: v34b1c0 = ADD v34b1be(0x20), v34b1ac
    0x23940x34b: v34b2394(0x1c3) = CONST 
    0x23b40x34b: JUMP v34b2394(0x1c3)

    Begin block 0x1870x34b
    prev=[0x17e0x34b], succ=[0x17e0x34b]
    =================================
    0x1870x34b_0x0: v18734b_0 = PHI vc5f6(0x0), v34b191
    0x1890x34b: v34b189 = ADD vc5f1, v18734b_0
    0x18a0x34b: v34b18a = MLOAD v34b189
    0x18d0x34b: v34b18d = ADD v18734b_0, vc5e9
    0x18e0x34b: MSTORE v34b18d, v34b18a
    0x18f0x34b: v34b18f(0x20) = CONST 
    0x1910x34b: v34b191 = ADD v34b18f(0x20), v18734b_0
    0x1920x34b: v34b192(0x17e) = CONST 
    0x1950x34b: JUMP v34b192(0x17e)

}

function buy()() public {
    Begin block 0x35e
    prev=[], succ=[0xde4e]
    =================================
    0x35f: v35f(0xde4e) = CONST 
    0x362: v362(0x8c9) = CONST 
    0x365: CALLPRIVATE v362(0x8c9), v35f(0xde4e)

    Begin block 0xde4e
    prev=[0x35e], succ=[]
    =================================
    0xde4f: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x366
    prev=[], succ=[0x36d, 0x371]
    =================================
    0x367: v367 = CALLVALUE 
    0x368: v368 = ISZERO v367
    0x369: v369(0x371) = CONST 
    0x36c: JUMPI v369(0x371), v368

    Begin block 0x36d
    prev=[0x366], succ=[]
    =================================
    0x36d: v36d(0x0) = CONST 
    0x370: REVERT v36d(0x0), v36d(0x0)

    Begin block 0x371
    prev=[0x366], succ=[0xde6f]
    =================================
    0x372: v372(0xde6f) = CONST 
    0x375: v375(0x1) = CONST 
    0x377: v377(0xa0) = CONST 
    0x379: v379(0x2) = CONST 
    0x37b: v37b(0x10000000000000000000000000000000000000000) = EXP v379(0x2), v377(0xa0)
    0x37c: v37c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37b(0x10000000000000000000000000000000000000000), v375(0x1)
    0x37d: v37d(0x4) = CONST 
    0x37f: v37f = CALLDATALOAD v37d(0x4)
    0x380: v380 = AND v37f, v37c(0xffffffffffffffffffffffffffffffffffffffff)
    0x381: v381(0x24) = CONST 
    0x383: v383 = CALLDATALOAD v381(0x24)
    0x384: v384(0x8dc) = CONST 
    0x387: CALLPRIVATE v384(0x8dc), v383, v380, v372(0xde6f)

    Begin block 0xde6f
    prev=[0x371], succ=[]
    =================================
    0xde70: STOP 

}

function frozenAccount(address)() public {
    Begin block 0x388
    prev=[], succ=[0x38f, 0x393]
    =================================
    0x389: v389 = CALLVALUE 
    0x38a: v38a = ISZERO v389
    0x38b: v38b(0x393) = CONST 
    0x38e: JUMPI v38b(0x393), v38a

    Begin block 0x38f
    prev=[0x388], succ=[]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: REVERT v38f(0x0), v38f(0x0)

    Begin block 0x393
    prev=[0x388], succ=[0x8eb]
    =================================
    0x394: v394(0xde90) = CONST 
    0x397: v397(0x1) = CONST 
    0x399: v399(0xa0) = CONST 
    0x39b: v39b(0x2) = CONST 
    0x39d: v39d(0x10000000000000000000000000000000000000000) = EXP v39b(0x2), v399(0xa0)
    0x39e: v39e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39d(0x10000000000000000000000000000000000000000), v397(0x1)
    0x39f: v39f(0x4) = CONST 
    0x3a1: v3a1 = CALLDATALOAD v39f(0x4)
    0x3a2: v3a2 = AND v3a1, v39e(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a3: v3a3(0x8eb) = CONST 
    0x3a6: JUMP v3a3(0x8eb)

    Begin block 0x8eb
    prev=[0x393], succ=[0xde90]
    =================================
    0x8ec: v8ec(0x9) = CONST 
    0x8ee: v8ee(0x20) = CONST 
    0x8f0: MSTORE v8ee(0x20), v8ec(0x9)
    0x8f1: v8f1(0x0) = CONST 
    0x8f5: MSTORE v8f1(0x0), v3a2
    0x8f6: v8f6(0x40) = CONST 
    0x8f9: v8f9 = SHA3 v8f1(0x0), v8f6(0x40)
    0x8fa: v8fa = SLOAD v8f9
    0x8fb: v8fb(0xff) = CONST 
    0x8fd: v8fd = AND v8fb(0xff), v8fa
    0x8ff: JUMP v394(0xde90)

    Begin block 0xde90
    prev=[0x8eb], succ=[]
    =================================
    0xde91: vde91(0x40) = CONST 
    0xde93: vde93 = MLOAD vde91(0x40)
    0xde95: vde95 = ISZERO v8fd
    0xde96: vde96 = ISZERO vde95
    0xde98: MSTORE vde93, vde96
    0xde99: vde99(0x20) = CONST 
    0xde9b: vde9b = ADD vde99(0x20), vde93
    0xde9c: vde9c(0x40) = CONST 
    0xde9e: vde9e = MLOAD vde9c(0x40)
    0xdea1: vdea1 = SUB vde9b, vde9e
    0xdea3: RETURN vde9e, vdea1

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x3a7
    prev=[], succ=[0x3ae, 0x3b2]
    =================================
    0x3a8: v3a8 = CALLVALUE 
    0x3a9: v3a9 = ISZERO v3a8
    0x3aa: v3aa(0x3b2) = CONST 
    0x3ad: JUMPI v3aa(0x3b2), v3a9

    Begin block 0x3ae
    prev=[0x3a7], succ=[]
    =================================
    0x3ae: v3ae(0x0) = CONST 
    0x3b1: REVERT v3ae(0x0), v3ae(0x0)

    Begin block 0x3b2
    prev=[0x3a7], succ=[0xdec3]
    =================================
    0x3b3: v3b3(0xdec3) = CONST 
    0x3b6: v3b6(0x4) = CONST 
    0x3b9: v3b9 = CALLDATALOAD v3b6(0x4)
    0x3ba: v3ba(0x1) = CONST 
    0x3bc: v3bc(0xa0) = CONST 
    0x3be: v3be(0x2) = CONST 
    0x3c0: v3c0(0x10000000000000000000000000000000000000000) = EXP v3be(0x2), v3bc(0xa0)
    0x3c1: v3c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c0(0x10000000000000000000000000000000000000000), v3ba(0x1)
    0x3c2: v3c2 = AND v3c1(0xffffffffffffffffffffffffffffffffffffffff), v3b9
    0x3c4: v3c4(0x24) = CONST 
    0x3c7: v3c7 = CALLDATALOAD v3c4(0x24)
    0x3ca: v3ca(0x64) = CONST 
    0x3cd: v3cd(0x44) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cd(0x44)
    0x3d2: v3d2 = ADD v3cf, v3c4(0x24)
    0x3d5: v3d5 = ADD v3b6(0x4), v3cf
    0x3d6: v3d6 = CALLDATALOAD v3d5
    0x3d8: v3d8(0x20) = CONST 
    0x3da: v3da(0x1f) = CONST 
    0x3dd: v3dd = ADD v3d6, v3da(0x1f)
    0x3e0: v3e0 = DIV v3dd, v3d8(0x20)
    0x3e2: v3e2 = MUL v3d8(0x20), v3e0
    0x3e3: v3e3 = ADD v3e2, v3d8(0x20)
    0x3e4: v3e4(0x40) = CONST 
    0x3e6: v3e6 = MLOAD v3e4(0x40)
    0x3e9: v3e9 = ADD v3e6, v3e3
    0x3ea: v3ea(0x40) = CONST 
    0x3ec: MSTORE v3ea(0x40), v3e9
    0x3ef: MSTORE v3e6, v3d6
    0x3f3: v3f3(0x20) = CONST 
    0x3f6: v3f6 = ADD v3e6, v3f3(0x20)
    0x3fc: CALLDATACOPY v3f6, v3d2, v3d6
    0x401: v401(0x900) = CONST 
    0x40b: v40b_0 = CALLPRIVATE v401(0x900), v3e6, v3c7, v3c2, v3b3(0xdec3)

    Begin block 0xdec3
    prev=[0x3b2], succ=[]
    =================================
    0xdec4: vdec4(0x40) = CONST 
    0xdec6: vdec6 = MLOAD vdec4(0x40)
    0xdec8: vdec8 = ISZERO v40b_0
    0xdec9: vdec9 = ISZERO vdec8
    0xdecb: MSTORE vdec6, vdec9
    0xdecc: vdecc(0x20) = CONST 
    0xdece: vdece = ADD vdecc(0x20), vdec6
    0xdecf: vdecf(0x40) = CONST 
    0xded1: vded1 = MLOAD vdecf(0x40)
    0xded4: vded4 = SUB vdece, vded1
    0xded6: RETURN vded1, vded4

}

function allowance(address,address)() public {
    Begin block 0x40c
    prev=[], succ=[0x413, 0x417]
    =================================
    0x40d: v40d = CALLVALUE 
    0x40e: v40e = ISZERO v40d
    0x40f: v40f(0x417) = CONST 
    0x412: JUMPI v40f(0x417), v40e

    Begin block 0x413
    prev=[0x40c], succ=[]
    =================================
    0x413: v413(0x0) = CONST 
    0x416: REVERT v413(0x0), v413(0x0)

    Begin block 0x417
    prev=[0x40c], succ=[0xa2e]
    =================================
    0x418: v418(0xdef6) = CONST 
    0x41b: v41b(0x1) = CONST 
    0x41d: v41d(0xa0) = CONST 
    0x41f: v41f(0x2) = CONST 
    0x421: v421(0x10000000000000000000000000000000000000000) = EXP v41f(0x2), v41d(0xa0)
    0x422: v422(0xffffffffffffffffffffffffffffffffffffffff) = SUB v421(0x10000000000000000000000000000000000000000), v41b(0x1)
    0x423: v423(0x4) = CONST 
    0x425: v425 = CALLDATALOAD v423(0x4)
    0x427: v427 = AND v422(0xffffffffffffffffffffffffffffffffffffffff), v425
    0x429: v429(0x24) = CONST 
    0x42b: v42b = CALLDATALOAD v429(0x24)
    0x42c: v42c = AND v42b, v422(0xffffffffffffffffffffffffffffffffffffffff)
    0x42d: v42d(0xa2e) = CONST 
    0x430: JUMP v42d(0xa2e)

    Begin block 0xa2e
    prev=[0x417], succ=[0xdef6]
    =================================
    0xa2f: va2f(0x6) = CONST 
    0xa31: va31(0x20) = CONST 
    0xa35: MSTORE va31(0x20), va2f(0x6)
    0xa36: va36(0x0) = CONST 
    0xa3a: MSTORE va36(0x0), v427
    0xa3b: va3b(0x40) = CONST 
    0xa3f: va3f = SHA3 va36(0x0), va3b(0x40)
    0xa42: MSTORE va31(0x20), va3f
    0xa45: MSTORE va36(0x0), v42c
    0xa47: va47 = SHA3 va36(0x0), va3b(0x40)
    0xa48: va48 = SLOAD va47
    0xa4a: JUMP v418(0xdef6)

    Begin block 0xdef6
    prev=[0xa2e], succ=[]
    =================================
    0xdef7: vdef7(0x40) = CONST 
    0xdef9: vdef9 = MLOAD vdef7(0x40)
    0xdefc: MSTORE vdef9, va48
    0xdefd: vdefd(0x20) = CONST 
    0xdeff: vdeff = ADD vdefd(0x20), vdef9
    0xdf00: vdf00(0x40) = CONST 
    0xdf02: vdf02 = MLOAD vdf00(0x40)
    0xdf05: vdf05 = SUB vdeff, vdf02
    0xdf07: RETURN vdf02, vdf05

}

function sell(uint256)() public {
    Begin block 0x431
    prev=[], succ=[0x438, 0x43c]
    =================================
    0x432: v432 = CALLVALUE 
    0x433: v433 = ISZERO v432
    0x434: v434(0x43c) = CONST 
    0x437: JUMPI v434(0x43c), v433

    Begin block 0x438
    prev=[0x431], succ=[]
    =================================
    0x438: v438(0x0) = CONST 
    0x43b: REVERT v438(0x0), v438(0x0)

    Begin block 0x43c
    prev=[0x431], succ=[0xdf27]
    =================================
    0x43d: v43d(0xdf27) = CONST 
    0x440: v440(0x4) = CONST 
    0x442: v442 = CALLDATALOAD v440(0x4)
    0x443: v443(0xa4b) = CONST 
    0x446: CALLPRIVATE v443(0xa4b), v442, v43d(0xdf27)

    Begin block 0xdf27
    prev=[0x43c], succ=[]
    =================================
    0xdf28: STOP 

}

function freezeAccount(address,bool)() public {
    Begin block 0x447
    prev=[], succ=[0x44e, 0x452]
    =================================
    0x448: v448 = CALLVALUE 
    0x449: v449 = ISZERO v448
    0x44a: v44a(0x452) = CONST 
    0x44d: JUMPI v44a(0x452), v449

    Begin block 0x44e
    prev=[0x447], succ=[]
    =================================
    0x44e: v44e(0x0) = CONST 
    0x451: REVERT v44e(0x0), v44e(0x0)

    Begin block 0x452
    prev=[0x447], succ=[0xab1]
    =================================
    0x453: v453(0xdf48) = CONST 
    0x456: v456(0x1) = CONST 
    0x458: v458(0xa0) = CONST 
    0x45a: v45a(0x2) = CONST 
    0x45c: v45c(0x10000000000000000000000000000000000000000) = EXP v45a(0x2), v458(0xa0)
    0x45d: v45d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45c(0x10000000000000000000000000000000000000000), v456(0x1)
    0x45e: v45e(0x4) = CONST 
    0x460: v460 = CALLDATALOAD v45e(0x4)
    0x461: v461 = AND v460, v45d(0xffffffffffffffffffffffffffffffffffffffff)
    0x462: v462(0x24) = CONST 
    0x464: v464 = CALLDATALOAD v462(0x24)
    0x465: v465 = ISZERO v464
    0x466: v466 = ISZERO v465
    0x467: v467(0xab1) = CONST 
    0x46a: JUMP v467(0xab1)

    Begin block 0xab1
    prev=[0x452], succ=[0xac8, 0xacc]
    =================================
    0xab2: vab2(0x0) = CONST 
    0xab4: vab4 = SLOAD vab2(0x0)
    0xab5: vab5 = CALLER 
    0xab6: vab6(0x1) = CONST 
    0xab8: vab8(0xa0) = CONST 
    0xaba: vaba(0x2) = CONST 
    0xabc: vabc(0x10000000000000000000000000000000000000000) = EXP vaba(0x2), vab8(0xa0)
    0xabd: vabd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vabc(0x10000000000000000000000000000000000000000), vab6(0x1)
    0xac0: vac0 = AND vabd(0xffffffffffffffffffffffffffffffffffffffff), vab5
    0xac2: vac2 = AND vab4, vabd(0xffffffffffffffffffffffffffffffffffffffff)
    0xac3: vac3 = EQ vac2, vac0
    0xac4: vac4(0xacc) = CONST 
    0xac7: JUMPI vac4(0xacc), vac3

    Begin block 0xac8
    prev=[0xab1], succ=[]
    =================================
    0xac8: vac8(0x0) = CONST 
    0xacb: REVERT vac8(0x0), vac8(0x0)

    Begin block 0xacc
    prev=[0xab1], succ=[0xdf48]
    =================================
    0xacd: vacd(0x1) = CONST 
    0xacf: vacf(0xa0) = CONST 
    0xad1: vad1(0x2) = CONST 
    0xad3: vad3(0x10000000000000000000000000000000000000000) = EXP vad1(0x2), vacf(0xa0)
    0xad4: vad4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad3(0x10000000000000000000000000000000000000000), vacd(0x1)
    0xad6: vad6 = AND v461, vad4(0xffffffffffffffffffffffffffffffffffffffff)
    0xad7: vad7(0x0) = CONST 
    0xadb: MSTORE vad7(0x0), vad6
    0xadc: vadc(0x9) = CONST 
    0xade: vade(0x20) = CONST 
    0xae0: MSTORE vade(0x20), vadc(0x9)
    0xae1: vae1(0x40) = CONST 
    0xae6: vae6 = SHA3 vad7(0x0), vae1(0x40)
    0xae8: vae8 = SLOAD vae6
    0xae9: vae9(0xff) = CONST 
    0xaeb: vaeb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vae9(0xff)
    0xaec: vaec = AND vaeb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vae8
    0xaee: vaee = ISZERO v466
    0xaef: vaef = ISZERO vaee
    0xaf0: vaf0 = OR vaef, vaec
    0xaf2: SSTORE vae6, vaf0
    0xaf3: vaf3(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0xb19: vb19 = MLOAD vae1(0x40)
    0xb1a: vb1a(0x1) = CONST 
    0xb1c: vb1c(0xa0) = CONST 
    0xb1e: vb1e(0x2) = CONST 
    0xb20: vb20(0x10000000000000000000000000000000000000000) = EXP vb1e(0x2), vb1c(0xa0)
    0xb21: vb21(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb20(0x10000000000000000000000000000000000000000), vb1a(0x1)
    0xb24: vb24 = AND v461, vb21(0xffffffffffffffffffffffffffffffffffffffff)
    0xb26: MSTORE vb19, vb24
    0xb27: vb27 = ISZERO v466
    0xb28: vb28 = ISZERO vb27
    0xb29: vb29(0x20) = CONST 
    0xb2c: vb2c = ADD vb19, vb29(0x20)
    0xb2d: MSTORE vb2c, vb28
    0xb2e: vb2e(0x40) = CONST 
    0xb32: vb32 = ADD vb2e(0x40), vb19
    0xb34: vb34 = MLOAD vb2e(0x40)
    0xb37: vb37 = SUB vb32, vb34
    0xb39: LOG1 vb34, vb37, vaf3(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0xb3c: JUMP v453(0xdf48)

    Begin block 0xdf48
    prev=[0xacc], succ=[]
    =================================
    0xdf49: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x46b
    prev=[], succ=[0x472, 0x476]
    =================================
    0x46c: v46c = CALLVALUE 
    0x46d: v46d = ISZERO v46c
    0x46e: v46e(0x476) = CONST 
    0x471: JUMPI v46e(0x476), v46d

    Begin block 0x472
    prev=[0x46b], succ=[]
    =================================
    0x472: v472(0x0) = CONST 
    0x475: REVERT v472(0x0), v472(0x0)

    Begin block 0x476
    prev=[0x46b], succ=[0xb3d]
    =================================
    0x477: v477(0xdf69) = CONST 
    0x47a: v47a(0x1) = CONST 
    0x47c: v47c(0xa0) = CONST 
    0x47e: v47e(0x2) = CONST 
    0x480: v480(0x10000000000000000000000000000000000000000) = EXP v47e(0x2), v47c(0xa0)
    0x481: v481(0xffffffffffffffffffffffffffffffffffffffff) = SUB v480(0x10000000000000000000000000000000000000000), v47a(0x1)
    0x482: v482(0x4) = CONST 
    0x484: v484 = CALLDATALOAD v482(0x4)
    0x485: v485 = AND v484, v481(0xffffffffffffffffffffffffffffffffffffffff)
    0x486: v486(0xb3d) = CONST 
    0x489: JUMP v486(0xb3d)

    Begin block 0xb3d
    prev=[0x476], succ=[0xb54, 0xb58]
    =================================
    0xb3e: vb3e(0x0) = CONST 
    0xb40: vb40 = SLOAD vb3e(0x0)
    0xb41: vb41 = CALLER 
    0xb42: vb42(0x1) = CONST 
    0xb44: vb44(0xa0) = CONST 
    0xb46: vb46(0x2) = CONST 
    0xb48: vb48(0x10000000000000000000000000000000000000000) = EXP vb46(0x2), vb44(0xa0)
    0xb49: vb49(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb48(0x10000000000000000000000000000000000000000), vb42(0x1)
    0xb4c: vb4c = AND vb49(0xffffffffffffffffffffffffffffffffffffffff), vb41
    0xb4e: vb4e = AND vb40, vb49(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4f: vb4f = EQ vb4e, vb4c
    0xb50: vb50(0xb58) = CONST 
    0xb53: JUMPI vb50(0xb58), vb4f

    Begin block 0xb54
    prev=[0xb3d], succ=[]
    =================================
    0xb54: vb54(0x0) = CONST 
    0xb57: REVERT vb54(0x0), vb54(0x0)

    Begin block 0xb58
    prev=[0xb3d], succ=[0xdf69]
    =================================
    0xb59: vb59(0x0) = CONST 
    0xb5c: vb5c = SLOAD vb59(0x0)
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb5d(0xffffffffffffffffffffffffffffffffffffffff)
    0xb73: vb73 = AND vb72(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb5c
    0xb74: vb74(0x1) = CONST 
    0xb76: vb76(0xa0) = CONST 
    0xb78: vb78(0x2) = CONST 
    0xb7a: vb7a(0x10000000000000000000000000000000000000000) = EXP vb78(0x2), vb76(0xa0)
    0xb7b: vb7b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7a(0x10000000000000000000000000000000000000000), vb74(0x1)
    0xb7f: vb7f = AND vb7b(0xffffffffffffffffffffffffffffffffffffffff), v485
    0xb83: vb83 = OR vb7f, vb73
    0xb85: SSTORE vb59(0x0), vb83
    0xb86: JUMP v477(0xdf69)

    Begin block 0xdf69
    prev=[0xb58], succ=[]
    =================================
    0xdf6a: STOP 

}

function 0x4b0(v4b0arg0) private {
    Begin block 0x4b0
    prev=[], succ=[0x500, 0xdf8a]
    =================================
    0x4b1: v4b1(0x1) = CONST 
    0x4b4: v4b4 = SLOAD v4b1(0x1)
    0x4b5: v4b5(0x1) = CONST 
    0x4b8: v4b8(0x1) = CONST 
    0x4ba: v4ba = AND v4b8(0x1), v4b4
    0x4bb: v4bb = ISZERO v4ba
    0x4bc: v4bc(0x100) = CONST 
    0x4bf: v4bf = MUL v4bc(0x100), v4bb
    0x4c0: v4c0 = SUB v4bf, v4b5(0x1)
    0x4c1: v4c1 = AND v4c0, v4b4
    0x4c2: v4c2(0x2) = CONST 
    0x4c5: v4c5 = DIV v4c1, v4c2(0x2)
    0x4c7: v4c7(0x1f) = CONST 
    0x4c9: v4c9 = ADD v4c7(0x1f), v4c5
    0x4ca: v4ca(0x20) = CONST 
    0x4ce: v4ce = DIV v4c9, v4ca(0x20)
    0x4cf: v4cf = MUL v4ce, v4ca(0x20)
    0x4d0: v4d0(0x20) = CONST 
    0x4d2: v4d2 = ADD v4d0(0x20), v4cf
    0x4d3: v4d3(0x40) = CONST 
    0x4d5: v4d5 = MLOAD v4d3(0x40)
    0x4d8: v4d8 = ADD v4d5, v4d2
    0x4d9: v4d9(0x40) = CONST 
    0x4db: MSTORE v4d9(0x40), v4d8
    0x4e2: MSTORE v4d5, v4c5
    0x4e3: v4e3(0x20) = CONST 
    0x4e5: v4e5 = ADD v4e3(0x20), v4d5
    0x4e8: v4e8 = SLOAD v4b1(0x1)
    0x4e9: v4e9(0x1) = CONST 
    0x4ec: v4ec(0x1) = CONST 
    0x4ee: v4ee = AND v4ec(0x1), v4e8
    0x4ef: v4ef = ISZERO v4ee
    0x4f0: v4f0(0x100) = CONST 
    0x4f3: v4f3 = MUL v4f0(0x100), v4ef
    0x4f4: v4f4 = SUB v4f3, v4e9(0x1)
    0x4f5: v4f5 = AND v4f4, v4e8
    0x4f6: v4f6(0x2) = CONST 
    0x4f9: v4f9 = DIV v4f5, v4f6(0x2)
    0x4fb: v4fb = ISZERO v4f9
    0x4fc: v4fc(0xdf8a) = CONST 
    0x4ff: JUMPI v4fc(0xdf8a), v4fb

    Begin block 0x500
    prev=[0x4b0], succ=[0x508, 0x51b0x4b0]
    =================================
    0x501: v501(0x1f) = CONST 
    0x503: v503 = LT v501(0x1f), v4f9
    0x504: v504(0x51b) = CONST 
    0x507: JUMPI v504(0x51b), v503

    Begin block 0x508
    prev=[0x500], succ=[0xdfb1]
    =================================
    0x508: v508(0x100) = CONST 
    0x50d: v50d = SLOAD v4b1(0x1)
    0x50e: v50e = DIV v50d, v508(0x100)
    0x50f: v50f = MUL v50e, v508(0x100)
    0x511: MSTORE v4e5, v50f
    0x513: v513(0x20) = CONST 
    0x515: v515 = ADD v513(0x20), v4e5
    0x517: v517(0xdfb1) = CONST 
    0x51a: JUMP v517(0xdfb1)

    Begin block 0xdfb1
    prev=[0x508], succ=[]
    =================================
    0xdfb8: RETURNPRIVATE v4b0arg0, v4d5, v4b0arg0

    Begin block 0x51b0x4b0
    prev=[0x500], succ=[0x5290x4b0]
    =================================
    0x51d0x4b0: v4b051d = ADD v4e5, v4f9
    0x5200x4b0: v4b0520(0x0) = CONST 
    0x5220x4b0: MSTORE v4b0520(0x0), v4b1(0x1)
    0x5230x4b0: v4b0523(0x20) = CONST 
    0x5250x4b0: v4b0525(0x0) = CONST 
    0x5270x4b0: v4b0527 = SHA3 v4b0525(0x0), v4b0523(0x20)
    0x2d940x4b0: v4b02d94(0x529) = CONST 
    0x2db40x4b0: JUMP v4b02d94(0x529)

    Begin block 0x5290x4b0
    prev=[0x5290x4b0, 0x51b0x4b0], succ=[0x5290x4b0, 0x53d0x4b0]
    =================================
    0x5290x4b0_0x0: v5294b0_0 = PHI v4e5, v4b0535
    0x5290x4b0_0x1: v5294b0_1 = PHI v4b0531, v4b0527
    0x52b0x4b0: v4b052b = SLOAD v5294b0_1
    0x52d0x4b0: MSTORE v5294b0_0, v4b052b
    0x52f0x4b0: v4b052f(0x1) = CONST 
    0x5310x4b0: v4b0531 = ADD v4b052f(0x1), v5294b0_1
    0x5330x4b0: v4b0533(0x20) = CONST 
    0x5350x4b0: v4b0535 = ADD v4b0533(0x20), v5294b0_0
    0x5380x4b0: v4b0538 = GT v4b051d, v4b0535
    0x5390x4b0: v4b0539(0x529) = CONST 
    0x53c0x4b0: JUMPI v4b0539(0x529), v4b0538

    Begin block 0x53d0x4b0
    prev=[0x5290x4b0], succ=[0xe0910x4b0]
    =================================
    0x53f0x4b0: v4b053f = SUB v4b0535, v4b051d
    0x5400x4b0: v4b0540(0x1f) = CONST 
    0x5420x4b0: v4b0542 = AND v4b0540(0x1f), v4b053f
    0x5440x4b0: v4b0544 = ADD v4b051d, v4b0542
    0x37940x4b0: v4b03794(0xe091) = CONST 
    0x37b40x4b0: JUMP v4b03794(0xe091)

    Begin block 0xe0910x4b0
    prev=[0x53d0x4b0], succ=[]
    =================================
    0xe0980x4b0: RETURNPRIVATE v4b0arg0, v4d5, v4b0arg0

    Begin block 0xdf8a
    prev=[0x4b0], succ=[]
    =================================
    0xdf91: RETURNPRIVATE v4b0arg0, v4d5, v4b0arg0

}

function 0x54e(v54earg0, v54earg1, v54earg2) private {
    Begin block 0x54e
    prev=[], succ=[]
    =================================
    0x54f: v54f(0x1) = CONST 
    0x551: v551(0xa0) = CONST 
    0x553: v553(0x2) = CONST 
    0x555: v555(0x10000000000000000000000000000000000000000) = EXP v553(0x2), v551(0xa0)
    0x556: v556(0xffffffffffffffffffffffffffffffffffffffff) = SUB v555(0x10000000000000000000000000000000000000000), v54f(0x1)
    0x557: v557 = CALLER 
    0x559: v559 = AND v556(0xffffffffffffffffffffffffffffffffffffffff), v557
    0x55a: v55a(0x0) = CONST 
    0x55e: MSTORE v55a(0x0), v559
    0x55f: v55f(0x6) = CONST 
    0x561: v561(0x20) = CONST 
    0x565: MSTORE v561(0x20), v55f(0x6)
    0x566: v566(0x40) = CONST 
    0x56a: v56a = SHA3 v55a(0x0), v566(0x40)
    0x56d: v56d = AND v54earg1, v556(0xffffffffffffffffffffffffffffffffffffffff)
    0x56f: MSTORE v55a(0x0), v56d
    0x572: MSTORE v561(0x20), v56a
    0x573: v573 = SHA3 v55a(0x0), v566(0x40)
    0x576: SSTORE v573, v54earg0
    0x577: v577(0x1) = CONST 
    0x57d: RETURNPRIVATE v54earg2, v577(0x1)

}

function 0x85e(v85earg0) private {
    Begin block 0x85e
    prev=[], succ=[0x8ae, 0xdfd8]
    =================================
    0x85f: v85f(0x2) = CONST 
    0x862: v862 = SLOAD v85f(0x2)
    0x863: v863(0x1) = CONST 
    0x866: v866(0x1) = CONST 
    0x868: v868 = AND v866(0x1), v862
    0x869: v869 = ISZERO v868
    0x86a: v86a(0x100) = CONST 
    0x86d: v86d = MUL v86a(0x100), v869
    0x86e: v86e = SUB v86d, v863(0x1)
    0x86f: v86f = AND v86e, v862
    0x870: v870(0x2) = CONST 
    0x873: v873 = DIV v86f, v870(0x2)
    0x875: v875(0x1f) = CONST 
    0x877: v877 = ADD v875(0x1f), v873
    0x878: v878(0x20) = CONST 
    0x87c: v87c = DIV v877, v878(0x20)
    0x87d: v87d = MUL v87c, v878(0x20)
    0x87e: v87e(0x20) = CONST 
    0x880: v880 = ADD v87e(0x20), v87d
    0x881: v881(0x40) = CONST 
    0x883: v883 = MLOAD v881(0x40)
    0x886: v886 = ADD v883, v880
    0x887: v887(0x40) = CONST 
    0x889: MSTORE v887(0x40), v886
    0x890: MSTORE v883, v873
    0x891: v891(0x20) = CONST 
    0x893: v893 = ADD v891(0x20), v883
    0x896: v896 = SLOAD v85f(0x2)
    0x897: v897(0x1) = CONST 
    0x89a: v89a(0x1) = CONST 
    0x89c: v89c = AND v89a(0x1), v896
    0x89d: v89d = ISZERO v89c
    0x89e: v89e(0x100) = CONST 
    0x8a1: v8a1 = MUL v89e(0x100), v89d
    0x8a2: v8a2 = SUB v8a1, v897(0x1)
    0x8a3: v8a3 = AND v8a2, v896
    0x8a4: v8a4(0x2) = CONST 
    0x8a7: v8a7 = DIV v8a3, v8a4(0x2)
    0x8a9: v8a9 = ISZERO v8a7
    0x8aa: v8aa(0xdfd8) = CONST 
    0x8ad: JUMPI v8aa(0xdfd8), v8a9

    Begin block 0x8ae
    prev=[0x85e], succ=[0x8b6, 0x51b0x85e]
    =================================
    0x8af: v8af(0x1f) = CONST 
    0x8b1: v8b1 = LT v8af(0x1f), v8a7
    0x8b2: v8b2(0x51b) = CONST 
    0x8b5: JUMPI v8b2(0x51b), v8b1

    Begin block 0x8b6
    prev=[0x8ae], succ=[0xdfff]
    =================================
    0x8b6: v8b6(0x100) = CONST 
    0x8bb: v8bb = SLOAD v85f(0x2)
    0x8bc: v8bc = DIV v8bb, v8b6(0x100)
    0x8bd: v8bd = MUL v8bc, v8b6(0x100)
    0x8bf: MSTORE v893, v8bd
    0x8c1: v8c1(0x20) = CONST 
    0x8c3: v8c3 = ADD v8c1(0x20), v893
    0x8c5: v8c5(0xdfff) = CONST 
    0x8c8: JUMP v8c5(0xdfff)

    Begin block 0xdfff
    prev=[0x8b6], succ=[]
    =================================
    0xe006: RETURNPRIVATE v85earg0, v883, v85earg0

    Begin block 0x51b0x85e
    prev=[0x8ae], succ=[0x5290x85e]
    =================================
    0x51d0x85e: v85e51d = ADD v893, v8a7
    0x5200x85e: v85e520(0x0) = CONST 
    0x5220x85e: MSTORE v85e520(0x0), v85f(0x2)
    0x5230x85e: v85e523(0x20) = CONST 
    0x5250x85e: v85e525(0x0) = CONST 
    0x5270x85e: v85e527 = SHA3 v85e525(0x0), v85e523(0x20)
    0x2d940x85e: v85e2d94(0x529) = CONST 
    0x2db40x85e: JUMP v85e2d94(0x529)

    Begin block 0x5290x85e
    prev=[0x5290x85e, 0x51b0x85e], succ=[0x53d0x85e, 0x5290x85e]
    =================================
    0x5290x85e_0x0: v52985e_0 = PHI v893, v85e535
    0x5290x85e_0x1: v52985e_1 = PHI v85e531, v85e527
    0x52b0x85e: v85e52b = SLOAD v52985e_1
    0x52d0x85e: MSTORE v52985e_0, v85e52b
    0x52f0x85e: v85e52f(0x1) = CONST 
    0x5310x85e: v85e531 = ADD v85e52f(0x1), v52985e_1
    0x5330x85e: v85e533(0x20) = CONST 
    0x5350x85e: v85e535 = ADD v85e533(0x20), v52985e_0
    0x5380x85e: v85e538 = GT v85e51d, v85e535
    0x5390x85e: v85e539(0x529) = CONST 
    0x53c0x85e: JUMPI v85e539(0x529), v85e538

    Begin block 0x53d0x85e
    prev=[0x5290x85e], succ=[0xe0910x85e]
    =================================
    0x53f0x85e: v85e53f = SUB v85e535, v85e51d
    0x5400x85e: v85e540(0x1f) = CONST 
    0x5420x85e: v85e542 = AND v85e540(0x1f), v85e53f
    0x5440x85e: v85e544 = ADD v85e51d, v85e542
    0x37940x85e: v85e3794(0xe091) = CONST 
    0x37b40x85e: JUMP v85e3794(0xe091)

    Begin block 0xe0910x85e
    prev=[0x53d0x85e], succ=[]
    =================================
    0xe0980x85e: RETURNPRIVATE v85earg0, v883, v85earg0

    Begin block 0xdfd8
    prev=[0x85e], succ=[]
    =================================
    0xdfdf: RETURNPRIVATE v85earg0, v883, v85earg0

}

function 0x8c9(v8c9arg0) private {
    Begin block 0x8c9
    prev=[], succ=[0xe026]
    =================================
    0x8ca: v8ca(0x8) = CONST 
    0x8cc: v8cc = SLOAD v8ca(0x8)
    0x8cd: v8cd = CALLVALUE 
    0x8ce: v8ce = MUL v8cd, v8cc
    0x8cf: v8cf(0xe026) = CONST 
    0x8d2: v8d2 = ADDRESS 
    0x8d3: v8d3 = CALLER 
    0x8d5: v8d5(0xb87) = CONST 
    0x8d8: CALLPRIVATE v8d5(0xb87), v8ce, v8d3, v8d2, v8cf(0xe026)

    Begin block 0xe026
    prev=[0x8c9], succ=[]
    =================================
    0xe028: RETURNPRIVATE v8c9arg0

}

function 0x8dc(v8dcarg0, v8dcarg1, v8dcarg2) private {
    Begin block 0x8dc
    prev=[], succ=[0x8e7]
    =================================
    0x8dd: v8dd(0x8e7) = CONST 
    0x8e0: v8e0 = CALLER 
    0x8e3: v8e3(0xb87) = CONST 
    0x8e6: CALLPRIVATE v8e3(0xb87), v8dcarg0, v8dcarg1, v8e0, v8dd(0x8e7)

    Begin block 0x8e7
    prev=[0x8dc], succ=[]
    =================================
    0x8ea: RETURNPRIVATE v8dcarg2

}

function 0x900(v900arg0, v900arg1, v900arg2, v900arg3) private {
    Begin block 0x900
    prev=[], succ=[0x90d]
    =================================
    0x901: v901(0x0) = CONST 
    0x904: v904(0x90d) = CONST 
    0x909: v909(0x54e) = CONST 
    0x90c: v90c_0 = CALLPRIVATE v909(0x54e), v900arg1, v900arg2, v904(0x90d)

    Begin block 0x90d
    prev=[0x900], succ=[0x913, 0xe048]
    =================================
    0x90e: v90e = ISZERO v90c_0
    0x90f: v90f(0xe048) = CONST 
    0x912: JUMPI v90f(0xe048), v90e

    Begin block 0x913
    prev=[0x90d], succ=[0x9ab]
    =================================
    0x914: v914(0x1) = CONST 
    0x916: v916(0xa0) = CONST 
    0x918: v918(0x2) = CONST 
    0x91a: v91a(0x10000000000000000000000000000000000000000) = EXP v918(0x2), v916(0xa0)
    0x91b: v91b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91a(0x10000000000000000000000000000000000000000), v914(0x1)
    0x91c: v91c = AND v91b(0xffffffffffffffffffffffffffffffffffffffff), v900arg2
    0x91d: v91d(0x8f4ffcb1) = CONST 
    0x922: v922 = CALLER 
    0x924: v924 = ADDRESS 
    0x926: v926(0x40) = CONST 
    0x928: v928 = MLOAD v926(0x40)
    0x92a: v92a(0xffffffff) = CONST 
    0x92f: v92f(0x8f4ffcb1) = AND v92a(0xffffffff), v91d(0x8f4ffcb1)
    0x930: v930(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x94e: v94e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v930(0x100000000000000000000000000000000000000000000000000000000), v92f(0x8f4ffcb1)
    0x950: MSTORE v928, v94e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x951: v951(0x4) = CONST 
    0x953: v953 = ADD v951(0x4), v928
    0x956: v956(0x1) = CONST 
    0x958: v958(0xa0) = CONST 
    0x95a: v95a(0x2) = CONST 
    0x95c: v95c(0x10000000000000000000000000000000000000000) = EXP v95a(0x2), v958(0xa0)
    0x95d: v95d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95c(0x10000000000000000000000000000000000000000), v956(0x1)
    0x95e: v95e = AND v95d(0xffffffffffffffffffffffffffffffffffffffff), v922
    0x95f: v95f(0x1) = CONST 
    0x961: v961(0xa0) = CONST 
    0x963: v963(0x2) = CONST 
    0x965: v965(0x10000000000000000000000000000000000000000) = EXP v963(0x2), v961(0xa0)
    0x966: v966(0xffffffffffffffffffffffffffffffffffffffff) = SUB v965(0x10000000000000000000000000000000000000000), v95f(0x1)
    0x967: v967 = AND v966(0xffffffffffffffffffffffffffffffffffffffff), v95e
    0x969: MSTORE v953, v967
    0x96a: v96a(0x20) = CONST 
    0x96c: v96c = ADD v96a(0x20), v953
    0x96f: MSTORE v96c, v900arg1
    0x970: v970(0x20) = CONST 
    0x972: v972 = ADD v970(0x20), v96c
    0x974: v974(0x1) = CONST 
    0x976: v976(0xa0) = CONST 
    0x978: v978(0x2) = CONST 
    0x97a: v97a(0x10000000000000000000000000000000000000000) = EXP v978(0x2), v976(0xa0)
    0x97b: v97b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v97a(0x10000000000000000000000000000000000000000), v974(0x1)
    0x97c: v97c = AND v97b(0xffffffffffffffffffffffffffffffffffffffff), v924
    0x97d: v97d(0x1) = CONST 
    0x97f: v97f(0xa0) = CONST 
    0x981: v981(0x2) = CONST 
    0x983: v983(0x10000000000000000000000000000000000000000) = EXP v981(0x2), v97f(0xa0)
    0x984: v984(0xffffffffffffffffffffffffffffffffffffffff) = SUB v983(0x10000000000000000000000000000000000000000), v97d(0x1)
    0x985: v985 = AND v984(0xffffffffffffffffffffffffffffffffffffffff), v97c
    0x987: MSTORE v972, v985
    0x988: v988(0x20) = CONST 
    0x98a: v98a = ADD v988(0x20), v972
    0x98c: v98c(0x20) = CONST 
    0x98e: v98e = ADD v98c(0x20), v98a
    0x991: v991 = SUB v98e, v953
    0x993: MSTORE v98a, v991
    0x997: v997 = MLOAD v900arg0
    0x999: MSTORE v98e, v997
    0x99a: v99a(0x20) = CONST 
    0x99c: v99c = ADD v99a(0x20), v98e
    0x9a0: v9a0 = MLOAD v900arg0
    0x9a2: v9a2(0x20) = CONST 
    0x9a4: v9a4 = ADD v9a2(0x20), v900arg0
    0x9a9: v9a9(0x0) = CONST 
    0x4194: v4194(0x9ab) = CONST 
    0x41b4: JUMP v4194(0x9ab)

    Begin block 0x9ab
    prev=[0x913, 0x9b4], succ=[0x9b4, 0x9c3]
    =================================
    0x9ab_0x0: v9ab_0 = PHI v9a9(0x0), v9be
    0x9ae: v9ae = LT v9ab_0, v9a0
    0x9af: v9af = ISZERO v9ae
    0x9b0: v9b0(0x9c3) = CONST 
    0x9b3: JUMPI v9b0(0x9c3), v9af

    Begin block 0x9b4
    prev=[0x9ab], succ=[0x9ab]
    =================================
    0x9b4_0x0: v9b4_0 = PHI v9a9(0x0), v9be
    0x9b6: v9b6 = ADD v9a4, v9b4_0
    0x9b7: v9b7 = MLOAD v9b6
    0x9ba: v9ba = ADD v9b4_0, v99c
    0x9bb: MSTORE v9ba, v9b7
    0x9bc: v9bc(0x20) = CONST 
    0x9be: v9be = ADD v9bc(0x20), v9b4_0
    0x9bf: v9bf(0x9ab) = CONST 
    0x9c2: JUMP v9bf(0x9ab)

    Begin block 0x9c3
    prev=[0x9ab], succ=[0x9d7, 0x9f0]
    =================================
    0x9cc: v9cc = ADD v9a0, v99c
    0x9ce: v9ce(0x1f) = CONST 
    0x9d0: v9d0 = AND v9ce(0x1f), v9a0
    0x9d2: v9d2 = ISZERO v9d0
    0x9d3: v9d3(0x9f0) = CONST 
    0x9d6: JUMPI v9d3(0x9f0), v9d2

    Begin block 0x9d7
    prev=[0x9c3], succ=[0x9f0]
    =================================
    0x9d9: v9d9 = SUB v9cc, v9d0
    0x9db: v9db = MLOAD v9d9
    0x9dc: v9dc(0x1) = CONST 
    0x9df: v9df(0x20) = CONST 
    0x9e1: v9e1 = SUB v9df(0x20), v9d0
    0x9e2: v9e2(0x100) = CONST 
    0x9e5: v9e5 = EXP v9e2(0x100), v9e1
    0x9e6: v9e6 = SUB v9e5, v9dc(0x1)
    0x9e7: v9e7 = NOT v9e6
    0x9e8: v9e8 = AND v9e7, v9db
    0x9ea: MSTORE v9d9, v9e8
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: v9ed = ADD v9eb(0x20), v9d9
    0x4b94: v4b94(0x9f0) = CONST 
    0x4bb4: JUMP v4b94(0x9f0)

    Begin block 0x9f0
    prev=[0x9c3, 0x9d7], succ=[0xa0d, 0xa11]
    =================================
    0x9f0_0x1: v9f0_1 = PHI v9cc, v9ed
    0x9f9: v9f9(0x0) = CONST 
    0x9fb: v9fb(0x40) = CONST 
    0x9fd: v9fd = MLOAD v9fb(0x40)
    0xa00: va00 = SUB v9f0_1, v9fd
    0xa02: va02(0x0) = CONST 
    0xa06: va06 = EXTCODESIZE v91c
    0xa07: va07 = ISZERO va06
    0xa08: va08 = ISZERO va07
    0xa09: va09(0xa11) = CONST 
    0xa0c: JUMPI va09(0xa11), va08

    Begin block 0xa0d
    prev=[0x9f0], succ=[]
    =================================
    0xa0d: va0d(0x0) = CONST 
    0xa10: REVERT va0d(0x0), va0d(0x0)

    Begin block 0xa11
    prev=[0x9f0], succ=[0xa1a, 0xa1e]
    =================================
    0xa12: va12 = GAS 
    0xa13: va13 = CALL va12, v91c, va02(0x0), v9fd, va00, v9fd, v9f9(0x0)
    0xa14: va14 = ISZERO va13
    0xa15: va15 = ISZERO va14
    0xa16: va16(0xa1e) = CONST 
    0xa19: JUMPI va16(0xa1e), va15

    Begin block 0xa1a
    prev=[0xa11], succ=[]
    =================================
    0xa1a: va1a(0x0) = CONST 
    0xa1d: REVERT va1a(0x0), va1a(0x0)

    Begin block 0xa1e
    prev=[0xa11], succ=[0xe0b8]
    =================================
    0xa22: va22(0x1) = CONST 
    0x5594: v5594(0xe0b8) = CONST 
    0x55b4: JUMP v5594(0xe0b8)

    Begin block 0xe0b8
    prev=[0xa1e], succ=[]
    =================================
    0xe0bf: RETURNPRIVATE v900arg3, va22(0x1)

    Begin block 0xe048
    prev=[0x90d], succ=[]
    =================================
    0xe04f: RETURNPRIVATE v900arg3, v901(0x0)

}

function 0xa4b(va4barg0, va4barg1) private {
    Begin block 0xa4b
    prev=[], succ=[0xa62, 0xa66]
    =================================
    0xa4c: va4c(0x7) = CONST 
    0xa4e: va4e = SLOAD va4c(0x7)
    0xa50: va50 = MUL va4barg0, va4e
    0xa51: va51(0x1) = CONST 
    0xa53: va53(0xa0) = CONST 
    0xa55: va55(0x2) = CONST 
    0xa57: va57(0x10000000000000000000000000000000000000000) = EXP va55(0x2), va53(0xa0)
    0xa58: va58(0xffffffffffffffffffffffffffffffffffffffff) = SUB va57(0x10000000000000000000000000000000000000000), va51(0x1)
    0xa59: va59 = ADDRESS 
    0xa5a: va5a = AND va59, va58(0xffffffffffffffffffffffffffffffffffffffff)
    0xa5b: va5b = BALANCE va5a
    0xa5c: va5c = LT va5b, va50
    0xa5d: va5d = ISZERO va5c
    0xa5e: va5e(0xa66) = CONST 
    0xa61: JUMPI va5e(0xa66), va5d

    Begin block 0xa62
    prev=[0xa4b], succ=[]
    =================================
    0xa62: va62(0x0) = CONST 
    0xa65: REVERT va62(0x0), va62(0x0)

    Begin block 0xa66
    prev=[0xa4b], succ=[0xa71]
    =================================
    0xa67: va67(0xa71) = CONST 
    0xa6a: va6a = CALLER 
    0xa6b: va6b = ADDRESS 
    0xa6d: va6d(0xb87) = CONST 
    0xa70: CALLPRIVATE va6d(0xb87), va4barg0, va6b, va6a, va67(0xa71)

    Begin block 0xa71
    prev=[0xa66], succ=[0xa8a, 0xa8b]
    =================================
    0xa72: va72 = CALLER 
    0xa73: va73(0x1) = CONST 
    0xa75: va75(0xa0) = CONST 
    0xa77: va77(0x2) = CONST 
    0xa79: va79(0x10000000000000000000000000000000000000000) = EXP va77(0x2), va75(0xa0)
    0xa7a: va7a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va79(0x10000000000000000000000000000000000000000), va73(0x1)
    0xa7b: va7b = AND va7a(0xffffffffffffffffffffffffffffffffffffffff), va72
    0xa7c: va7c(0x8fc) = CONST 
    0xa7f: va7f(0x7) = CONST 
    0xa81: va81 = SLOAD va7f(0x7)
    0xa84: va84 = ISZERO va81
    0xa85: va85 = ISZERO va84
    0xa86: va86(0xa8b) = CONST 
    0xa89: JUMPI va86(0xa8b), va85

    Begin block 0xa8a
    prev=[0xa71], succ=[]
    =================================
    0xa8a: THROW 

    Begin block 0xa8b
    prev=[0xa71], succ=[0xaad, 0xe06f]
    =================================
    0xa8c: va8c = DIV va4barg0, va81
    0xa8f: va8f = ISZERO va8c
    0xa90: va90 = MUL va8f, va7c(0x8fc)
    0xa92: va92(0x40) = CONST 
    0xa94: va94 = MLOAD va92(0x40)
    0xa95: va95(0x0) = CONST 
    0xa97: va97(0x40) = CONST 
    0xa99: va99 = MLOAD va97(0x40)
    0xa9c: va9c = SUB va94, va99
    0xaa1: vaa1 = CALL va90, va7b, va8c, va99, va9c, va99, va95(0x0)
    0xaa7: vaa7 = ISZERO vaa1
    0xaa8: vaa8 = ISZERO vaa7
    0xaa9: vaa9(0xe06f) = CONST 
    0xaac: JUMPI vaa9(0xe06f), vaa8

    Begin block 0xaad
    prev=[0xa8b], succ=[]
    =================================
    0xaad: vaad(0x0) = CONST 
    0xab0: REVERT vaad(0x0), vaad(0x0)

    Begin block 0xe06f
    prev=[0xa8b], succ=[]
    =================================
    0xe071: RETURNPRIVATE va4barg1

}

function 0xb87(vb87arg0, vb87arg1, vb87arg2, vb87arg3) private {
    Begin block 0xb87
    prev=[], succ=[0xb98, 0xb9c]
    =================================
    0xb88: vb88(0x1) = CONST 
    0xb8a: vb8a(0xa0) = CONST 
    0xb8c: vb8c(0x2) = CONST 
    0xb8e: vb8e(0x10000000000000000000000000000000000000000) = EXP vb8c(0x2), vb8a(0xa0)
    0xb8f: vb8f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb8e(0x10000000000000000000000000000000000000000), vb88(0x1)
    0xb91: vb91 = AND vb87arg1, vb8f(0xffffffffffffffffffffffffffffffffffffffff)
    0xb92: vb92 = ISZERO vb91
    0xb93: vb93 = ISZERO vb92
    0xb94: vb94(0xb9c) = CONST 
    0xb97: JUMPI vb94(0xb9c), vb93

    Begin block 0xb98
    prev=[0xb87], succ=[]
    =================================
    0xb98: vb98(0x0) = CONST 
    0xb9b: REVERT vb98(0x0), vb98(0x0)

    Begin block 0xb9c
    prev=[0xb87], succ=[0xbbe, 0xbc2]
    =================================
    0xb9d: vb9d(0x1) = CONST 
    0xb9f: vb9f(0xa0) = CONST 
    0xba1: vba1(0x2) = CONST 
    0xba3: vba3(0x10000000000000000000000000000000000000000) = EXP vba1(0x2), vb9f(0xa0)
    0xba4: vba4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba3(0x10000000000000000000000000000000000000000), vb9d(0x1)
    0xba6: vba6 = AND vb87arg2, vba4(0xffffffffffffffffffffffffffffffffffffffff)
    0xba7: vba7(0x0) = CONST 
    0xbab: MSTORE vba7(0x0), vba6
    0xbac: vbac(0x5) = CONST 
    0xbae: vbae(0x20) = CONST 
    0xbb0: MSTORE vbae(0x20), vbac(0x5)
    0xbb1: vbb1(0x40) = CONST 
    0xbb4: vbb4 = SHA3 vba7(0x0), vbb1(0x40)
    0xbb5: vbb5 = SLOAD vbb4
    0xbb8: vbb8 = LT vbb5, vb87arg0
    0xbb9: vbb9 = ISZERO vbb8
    0xbba: vbba(0xbc2) = CONST 
    0xbbd: JUMPI vbba(0xbc2), vbb9

    Begin block 0xbbe
    prev=[0xb9c], succ=[]
    =================================
    0xbbe: vbbe(0x0) = CONST 
    0xbc1: REVERT vbbe(0x0), vbbe(0x0)

    Begin block 0xbc2
    prev=[0xb9c], succ=[0xbe5, 0xbe9]
    =================================
    0xbc3: vbc3(0x1) = CONST 
    0xbc5: vbc5(0xa0) = CONST 
    0xbc7: vbc7(0x2) = CONST 
    0xbc9: vbc9(0x10000000000000000000000000000000000000000) = EXP vbc7(0x2), vbc5(0xa0)
    0xbca: vbca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc9(0x10000000000000000000000000000000000000000), vbc3(0x1)
    0xbcc: vbcc = AND vb87arg1, vbca(0xffffffffffffffffffffffffffffffffffffffff)
    0xbcd: vbcd(0x0) = CONST 
    0xbd1: MSTORE vbcd(0x0), vbcc
    0xbd2: vbd2(0x5) = CONST 
    0xbd4: vbd4(0x20) = CONST 
    0xbd6: MSTORE vbd4(0x20), vbd2(0x5)
    0xbd7: vbd7(0x40) = CONST 
    0xbda: vbda = SHA3 vbcd(0x0), vbd7(0x40)
    0xbdb: vbdb = SLOAD vbda
    0xbde: vbde = ADD vbdb, vb87arg0
    0xbdf: vbdf = LT vbde, vbdb
    0xbe0: vbe0 = ISZERO vbdf
    0xbe1: vbe1(0xbe9) = CONST 
    0xbe4: JUMPI vbe1(0xbe9), vbe0

    Begin block 0xbe5
    prev=[0xbc2], succ=[]
    =================================
    0xbe5: vbe5(0x0) = CONST 
    0xbe8: REVERT vbe5(0x0), vbe5(0x0)

    Begin block 0xbe9
    prev=[0xbc2], succ=[0xc0b, 0xc0f]
    =================================
    0xbea: vbea(0x1) = CONST 
    0xbec: vbec(0xa0) = CONST 
    0xbee: vbee(0x2) = CONST 
    0xbf0: vbf0(0x10000000000000000000000000000000000000000) = EXP vbee(0x2), vbec(0xa0)
    0xbf1: vbf1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbf0(0x10000000000000000000000000000000000000000), vbea(0x1)
    0xbf3: vbf3 = AND vb87arg2, vbf1(0xffffffffffffffffffffffffffffffffffffffff)
    0xbf4: vbf4(0x0) = CONST 
    0xbf8: MSTORE vbf4(0x0), vbf3
    0xbf9: vbf9(0x9) = CONST 
    0xbfb: vbfb(0x20) = CONST 
    0xbfd: MSTORE vbfb(0x20), vbf9(0x9)
    0xbfe: vbfe(0x40) = CONST 
    0xc01: vc01 = SHA3 vbf4(0x0), vbfe(0x40)
    0xc02: vc02 = SLOAD vc01
    0xc03: vc03(0xff) = CONST 
    0xc05: vc05 = AND vc03(0xff), vc02
    0xc06: vc06 = ISZERO vc05
    0xc07: vc07(0xc0f) = CONST 
    0xc0a: JUMPI vc07(0xc0f), vc06

    Begin block 0xc0b
    prev=[0xbe9], succ=[]
    =================================
    0xc0b: vc0b(0x0) = CONST 
    0xc0e: REVERT vc0b(0x0), vc0b(0x0)

    Begin block 0xc0f
    prev=[0xbe9], succ=[0xc31, 0xc35]
    =================================
    0xc10: vc10(0x1) = CONST 
    0xc12: vc12(0xa0) = CONST 
    0xc14: vc14(0x2) = CONST 
    0xc16: vc16(0x10000000000000000000000000000000000000000) = EXP vc14(0x2), vc12(0xa0)
    0xc17: vc17(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc16(0x10000000000000000000000000000000000000000), vc10(0x1)
    0xc19: vc19 = AND vb87arg1, vc17(0xffffffffffffffffffffffffffffffffffffffff)
    0xc1a: vc1a(0x0) = CONST 
    0xc1e: MSTORE vc1a(0x0), vc19
    0xc1f: vc1f(0x9) = CONST 
    0xc21: vc21(0x20) = CONST 
    0xc23: MSTORE vc21(0x20), vc1f(0x9)
    0xc24: vc24(0x40) = CONST 
    0xc27: vc27 = SHA3 vc1a(0x0), vc24(0x40)
    0xc28: vc28 = SLOAD vc27
    0xc29: vc29(0xff) = CONST 
    0xc2b: vc2b = AND vc29(0xff), vc28
    0xc2c: vc2c = ISZERO vc2b
    0xc2d: vc2d(0xc35) = CONST 
    0xc30: JUMPI vc2d(0xc35), vc2c

    Begin block 0xc31
    prev=[0xc0f], succ=[]
    =================================
    0xc31: vc31(0x0) = CONST 
    0xc34: REVERT vc31(0x0), vc31(0x0)

    Begin block 0xc35
    prev=[0xc0f], succ=[]
    =================================
    0xc36: vc36(0x1) = CONST 
    0xc38: vc38(0xa0) = CONST 
    0xc3a: vc3a(0x2) = CONST 
    0xc3c: vc3c(0x10000000000000000000000000000000000000000) = EXP vc3a(0x2), vc38(0xa0)
    0xc3d: vc3d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc3c(0x10000000000000000000000000000000000000000), vc36(0x1)
    0xc40: vc40 = AND vb87arg2, vc3d(0xffffffffffffffffffffffffffffffffffffffff)
    0xc41: vc41(0x0) = CONST 
    0xc45: MSTORE vc41(0x0), vc40
    0xc46: vc46(0x5) = CONST 
    0xc48: vc48(0x20) = CONST 
    0xc4a: MSTORE vc48(0x20), vc46(0x5)
    0xc4b: vc4b(0x40) = CONST 
    0xc4f: vc4f = SHA3 vc41(0x0), vc4b(0x40)
    0xc51: vc51 = SLOAD vc4f
    0xc54: vc54 = SUB vc51, vb87arg0
    0xc56: SSTORE vc4f, vc54
    0xc59: vc59 = AND vb87arg1, vc3d(0xffffffffffffffffffffffffffffffffffffffff)
    0xc5c: MSTORE vc41(0x0), vc59
    0xc60: vc60 = SHA3 vc41(0x0), vc4b(0x40)
    0xc62: vc62 = SLOAD vc60
    0xc64: vc64 = ADD vb87arg0, vc62
    0xc66: SSTORE vc60, vc64
    0xc68: vc68(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xc8c: vc8c = MLOAD vc4b(0x40)
    0xc8f: MSTORE vc8c, vb87arg0
    0xc90: vc90(0x20) = CONST 
    0xc92: vc92 = ADD vc90(0x20), vc8c
    0xc93: vc93(0x40) = CONST 
    0xc95: vc95 = MLOAD vc93(0x40)
    0xc98: vc98 = SUB vc92, vc95
    0xc9a: LOG3 vc95, vc98, vc68(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc40, vc59
    0xc9e: RETURNPRIVATE vb87arg3

}

