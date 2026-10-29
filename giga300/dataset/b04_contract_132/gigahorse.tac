// ---- Gigahorse recovered facts ----
// Contract: b04_contract_132
// Public functions (20):
//   TRANSFER_PROXY()  [0x96d6401d]
//   addSigner(address)  [0xeb12d61e]
//   allowance(address,address)  [0xdd62ed3e]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   decimals()  [0x313ce567]
//   deposit(uint256,uint256)  [0xe2bbb158]
//   depositLock(address)  [0xcc891023]
//   fallback()  [0x00000000]
//   isValidSignature(bytes32,uint8,bytes32,bytes32)  [0x8b257d3d]
//   keccak(address,address,uint256)  [0x74f1d6ce]
//   name()  [0x6fdde03]
//   originalToken()  [0xe7c1cb5]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(uint8,bytes32,bytes32,uint256,uint256)  [0x9a0d6247]
// Storage (10 entries):
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (5):
//   addSigner(address) guarded by 0x4
//   deposit(uint256,uint256) guarded by 0x9
//   transferFrom(address,address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   withdraw(uint8,bytes32,bytes32,uint256,uint256) guarded by 0x9
//   withdraw(uint8,bytes32,bytes32,uint256,uint256) guarded by 0xa
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x246aa]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x17eaa: v17eaa(0x246aa) = CONST 
    0x17eca: JUMPI v17eaa(0x246aa), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x250aa]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x188aa: v188aa(0x250aa) = CONST 
    0x188ca: JUMPI v188aa(0x250aa), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x25aaa]
    =================================
    0x41: v41(0xe7c1cb5) = CONST 
    0x46: v46 = EQ v41(0xe7c1cb5), v34
    0x192aa: v192aa(0x25aaa) = CONST 
    0x192ca: JUMPI v192aa(0x25aaa), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x264aa]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x19caa: v19caa(0x264aa) = CONST 
    0x19cca: JUMPI v19caa(0x264aa), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x26eaa]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x1a6aa: v1a6aa(0x26eaa) = CONST 
    0x1a6ca: JUMPI v1a6aa(0x26eaa), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x278aa]
    =================================
    0x62: v62(0x27e235e3) = CONST 
    0x67: v67 = EQ v62(0x27e235e3), v34
    0x1b0aa: v1b0aa(0x278aa) = CONST 
    0x1b0ca: JUMPI v1b0aa(0x278aa), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x282aa]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x1baaa: v1baaa(0x282aa) = CONST 
    0x1baca: JUMPI v1baaa(0x282aa), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x28caa]
    =================================
    0x78: v78(0x70a08231) = CONST 
    0x7d: v7d = EQ v78(0x70a08231), v34
    0x1c4aa: v1c4aa(0x28caa) = CONST 
    0x1c4ca: JUMPI v1c4aa(0x28caa), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x296aa]
    =================================
    0x83: v83(0x74f1d6ce) = CONST 
    0x88: v88 = EQ v83(0x74f1d6ce), v34
    0x1ceaa: v1ceaa(0x296aa) = CONST 
    0x1ceca: JUMPI v1ceaa(0x296aa), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2a0aa]
    =================================
    0x8e: v8e(0x8b257d3d) = CONST 
    0x93: v93 = EQ v8e(0x8b257d3d), v34
    0x1d8aa: v1d8aa(0x2a0aa) = CONST 
    0x1d8ca: JUMPI v1d8aa(0x2a0aa), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2aaaa]
    =================================
    0x99: v99(0x8da5cb5b) = CONST 
    0x9e: v9e = EQ v99(0x8da5cb5b), v34
    0x1e2aa: v1e2aa(0x2aaaa) = CONST 
    0x1e2ca: JUMPI v1e2aa(0x2aaaa), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2b4aa]
    =================================
    0xa4: va4(0x95d89b41) = CONST 
    0xa9: va9 = EQ va4(0x95d89b41), v34
    0x1ecaa: v1ecaa(0x2b4aa) = CONST 
    0x1ecca: JUMPI v1ecaa(0x2b4aa), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2beaa]
    =================================
    0xaf: vaf(0x96d6401d) = CONST 
    0xb4: vb4 = EQ vaf(0x96d6401d), v34
    0x1f6aa: v1f6aa(0x2beaa) = CONST 
    0x1f6ca: JUMPI v1f6aa(0x2beaa), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2c8aa]
    =================================
    0xba: vba(0x9a0d6247) = CONST 
    0xbf: vbf = EQ vba(0x9a0d6247), v34
    0x200aa: v200aa(0x2c8aa) = CONST 
    0x200ca: JUMPI v200aa(0x2c8aa), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2d2aa]
    =================================
    0xc5: vc5(0xa9059cbb) = CONST 
    0xca: vca = EQ vc5(0xa9059cbb), v34
    0x20aaa: v20aaa(0x2d2aa) = CONST 
    0x20aca: JUMPI v20aaa(0x2d2aa), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2dcaa]
    =================================
    0xd0: vd0(0xcc891023) = CONST 
    0xd5: vd5 = EQ vd0(0xcc891023), v34
    0x214aa: v214aa(0x2dcaa) = CONST 
    0x214ca: JUMPI v214aa(0x2dcaa), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2e6aa]
    =================================
    0xdb: vdb(0xdd62ed3e) = CONST 
    0xe0: ve0 = EQ vdb(0xdd62ed3e), v34
    0x21eaa: v21eaa(0x2e6aa) = CONST 
    0x21eca: JUMPI v21eaa(0x2e6aa), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2f0aa]
    =================================
    0xe6: ve6(0xe2bbb158) = CONST 
    0xeb: veb = EQ ve6(0xe2bbb158), v34
    0x228aa: v228aa(0x2f0aa) = CONST 
    0x228ca: JUMPI v228aa(0x2f0aa), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2faaa]
    =================================
    0xf1: vf1(0xeb12d61e) = CONST 
    0xf6: vf6 = EQ vf1(0xeb12d61e), v34
    0x232aa: v232aa(0x2faaa) = CONST 
    0x232ca: JUMPI v232aa(0x2faaa), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x246aa, 0x304aa]
    =================================
    0xfc: vfc(0xf2fde38b) = CONST 
    0x101: v101 = EQ vfc(0xf2fde38b), v34
    0x23caa: v23caa(0x304aa) = CONST 
    0x23cca: JUMPI v23caa(0x304aa), v101

    Begin block 0x246aa
    prev=[0x0, 0xfb], succ=[]
    =================================
    0x246ca: v246ca(0x106) = CONST 
    0x246ea: CALLPRIVATE v246ca(0x106)

    Begin block 0x304aa
    prev=[0xfb], succ=[]
    =================================
    0x304ca: v304ca(0x3b3) = CONST 
    0x304ea: CALLPRIVATE v304ca(0x3b3)

    Begin block 0x2faaa
    prev=[0xf0], succ=[]
    =================================
    0x2faca: v2faca(0x394) = CONST 
    0x2faea: CALLPRIVATE v2faca(0x394)

    Begin block 0x2f0aa
    prev=[0xe5], succ=[]
    =================================
    0x2f0ca: v2f0ca(0x386) = CONST 
    0x2f0ea: CALLPRIVATE v2f0ca(0x386)

    Begin block 0x2e6aa
    prev=[0xda], succ=[]
    =================================
    0x2e6ca: v2e6ca(0x361) = CONST 
    0x2e6ea: CALLPRIVATE v2e6ca(0x361)

    Begin block 0x2dcaa
    prev=[0xcf], succ=[]
    =================================
    0x2dcca: v2dcca(0x342) = CONST 
    0x2dcea: CALLPRIVATE v2dcca(0x342)

    Begin block 0x2d2aa
    prev=[0xc4], succ=[]
    =================================
    0x2d2ca: v2d2ca(0x320) = CONST 
    0x2d2ea: CALLPRIVATE v2d2ca(0x320)

    Begin block 0x2c8aa
    prev=[0xb9], succ=[]
    =================================
    0x2c8ca: v2c8ca(0x2fb) = CONST 
    0x2c8ea: CALLPRIVATE v2c8ca(0x2fb)

    Begin block 0x2beaa
    prev=[0xae], succ=[]
    =================================
    0x2beca: v2beca(0x2e8) = CONST 
    0x2beea: CALLPRIVATE v2beca(0x2e8)

    Begin block 0x2b4aa
    prev=[0xa3], succ=[]
    =================================
    0x2b4ca: v2b4ca(0x2d5) = CONST 
    0x2b4ea: CALLPRIVATE v2b4ca(0x2d5)

    Begin block 0x2aaaa
    prev=[0x98], succ=[]
    =================================
    0x2aaca: v2aaca(0x2c2) = CONST 
    0x2aaea: CALLPRIVATE v2aaca(0x2c2)

    Begin block 0x2a0aa
    prev=[0x8d], succ=[]
    =================================
    0x2a0ca: v2a0ca(0x28c) = CONST 
    0x2a0ea: CALLPRIVATE v2a0ca(0x28c)

    Begin block 0x296aa
    prev=[0x82], succ=[]
    =================================
    0x296ca: v296ca(0x264) = CONST 
    0x296ea: CALLPRIVATE v296ca(0x264)

    Begin block 0x28caa
    prev=[0x77], succ=[]
    =================================
    0x28cca: v28cca(0x245) = CONST 
    0x28cea: CALLPRIVATE v28cca(0x245)

    Begin block 0x282aa
    prev=[0x6c], succ=[]
    =================================
    0x282ca: v282ca(0x232) = CONST 
    0x282ea: CALLPRIVATE v282ca(0x232)

    Begin block 0x278aa
    prev=[0x61], succ=[]
    =================================
    0x278ca: v278ca(0x213) = CONST 
    0x278ea: CALLPRIVATE v278ca(0x213)

    Begin block 0x26eaa
    prev=[0x56], succ=[]
    =================================
    0x26eca: v26eca(0x1e9) = CONST 
    0x26eea: CALLPRIVATE v26eca(0x1e9)

    Begin block 0x264aa
    prev=[0x4b], succ=[]
    =================================
    0x264ca: v264ca(0x1c4) = CONST 
    0x264ea: CALLPRIVATE v264ca(0x1c4)

    Begin block 0x25aaa
    prev=[0x40], succ=[]
    =================================
    0x25aca: v25aca(0x195) = CONST 
    0x25aea: CALLPRIVATE v25aca(0x195)

    Begin block 0x250aa
    prev=[0xd], succ=[]
    =================================
    0x250ca: v250ca(0x10b) = CONST 
    0x250ea: CALLPRIVATE v250ca(0x10b)

}

function fallback()() public {
    Begin block 0x106
    prev=[], succ=[]
    =================================
    0x107: v107(0x0) = CONST 
    0x10a: REVERT v107(0x0), v107(0x0)

}

function name()() public {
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
    prev=[0x10b], succ=[0x908c]
    =================================
    0x117: v117(0x908c) = CONST 
    0x11a: v11a(0x3d2) = CONST 
    0x11d: v11d_0, v11d_1 = CALLPRIVATE v11a(0x3d2), v117(0x908c)

    Begin block 0x908c
    prev=[0x116], succ=[0x1420x10b]
    =================================
    0x908d: v908d(0x40) = CONST 
    0x908f: v908f = MLOAD v908d(0x40)
    0x9090: v9090(0x20) = CONST 
    0x9094: MSTORE v908f, v9090(0x20)
    0x9098: v9098 = ADD v908f, v9090(0x20)
    0x909c: v909c = MLOAD v11d_0
    0x909e: MSTORE v9098, v909c
    0x909f: v909f(0x20) = CONST 
    0x90a1: v90a1 = ADD v909f(0x20), v9098
    0x90a5: v90a5 = MLOAD v11d_0
    0x90a7: v90a7(0x20) = CONST 
    0x90a9: v90a9 = ADD v90a7(0x20), v11d_0
    0x90ae: v90ae(0x0) = CONST 
    0xa584: va584(0x142) = CONST 
    0xa5a4: JUMP va584(0x142)

    Begin block 0x1420x10b
    prev=[0x908c, 0x14b0x10b], succ=[0x15a0x10b, 0x14b0x10b]
    =================================
    0x1420x10b_0x0: v14210b_0 = PHI v90ae(0x0), v10b155
    0x1450x10b: v10b145 = LT v14210b_0, v90a5
    0x1460x10b: v10b146 = ISZERO v10b145
    0x1470x10b: v10b147(0x15a) = CONST 
    0x14a0x10b: JUMPI v10b147(0x15a), v10b146

    Begin block 0x15a0x10b
    prev=[0x1420x10b], succ=[0x16e0x10b, 0x1870x10b]
    =================================
    0x1630x10b: v10b163 = ADD v90a5, v90a1
    0x1650x10b: v10b165(0x1f) = CONST 
    0x1670x10b: v10b167 = AND v10b165(0x1f), v90a5
    0x1690x10b: v10b169 = ISZERO v10b167
    0x16a0x10b: v10b16a(0x187) = CONST 
    0x16d0x10b: JUMPI v10b16a(0x187), v10b169

    Begin block 0x16e0x10b
    prev=[0x15a0x10b], succ=[0x1870x10b]
    =================================
    0x1700x10b: v10b170 = SUB v10b163, v10b167
    0x1720x10b: v10b172 = MLOAD v10b170
    0x1730x10b: v10b173(0x1) = CONST 
    0x1760x10b: v10b176(0x20) = CONST 
    0x1780x10b: v10b178 = SUB v10b176(0x20), v10b167
    0x1790x10b: v10b179(0x100) = CONST 
    0x17c0x10b: v10b17c = EXP v10b179(0x100), v10b178
    0x17d0x10b: v10b17d = SUB v10b17c, v10b173(0x1)
    0x17e0x10b: v10b17e = NOT v10b17d
    0x17f0x10b: v10b17f = AND v10b17e, v10b172
    0x1810x10b: MSTORE v10b170, v10b17f
    0x1820x10b: v10b182(0x20) = CONST 
    0x1840x10b: v10b184 = ADD v10b182(0x20), v10b170
    0x20160x10b: v10b2016(0x187) = CONST 
    0x20360x10b: JUMP v10b2016(0x187)

    Begin block 0x1870x10b
    prev=[0x15a0x10b, 0x16e0x10b], succ=[]
    =================================
    0x1870x10b_0x1: v18710b_1 = PHI v10b184, v10b163
    0x18d0x10b: v10b18d(0x40) = CONST 
    0x18f0x10b: v10b18f = MLOAD v10b18d(0x40)
    0x1920x10b: v10b192 = SUB v18710b_1, v10b18f
    0x1940x10b: RETURN v10b18f, v10b192

    Begin block 0x14b0x10b
    prev=[0x1420x10b], succ=[0x1420x10b]
    =================================
    0x14b0x10b_0x0: v14b10b_0 = PHI v90ae(0x0), v10b155
    0x14d0x10b: v10b14d = ADD v90a9, v14b10b_0
    0x14e0x10b: v10b14e = MLOAD v10b14d
    0x1510x10b: v10b151 = ADD v14b10b_0, v90a1
    0x1520x10b: MSTORE v10b151, v10b14e
    0x1530x10b: v10b153(0x20) = CONST 
    0x1550x10b: v10b155 = ADD v10b153(0x20), v14b10b_0
    0x1560x10b: v10b156(0x142) = CONST 
    0x1590x10b: JUMP v10b156(0x142)

}

function originalToken()() public {
    Begin block 0x195
    prev=[], succ=[0x19c, 0x1a0]
    =================================
    0x196: v196 = CALLVALUE 
    0x197: v197 = ISZERO v196
    0x198: v198(0x1a0) = CONST 
    0x19b: JUMPI v198(0x1a0), v197

    Begin block 0x19c
    prev=[0x195], succ=[]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: REVERT v19c(0x0), v19c(0x0)

    Begin block 0x1a0
    prev=[0x195], succ=[0x470]
    =================================
    0x1a1: v1a1(0xa5c4) = CONST 
    0x1a4: v1a4(0x470) = CONST 
    0x1a7: JUMP v1a4(0x470)

    Begin block 0x470
    prev=[0x1a0], succ=[0xa5c4]
    =================================
    0x471: v471(0x8) = CONST 
    0x473: v473 = SLOAD v471(0x8)
    0x474: v474(0x1) = CONST 
    0x476: v476(0xa0) = CONST 
    0x478: v478(0x2) = CONST 
    0x47a: v47a(0x10000000000000000000000000000000000000000) = EXP v478(0x2), v476(0xa0)
    0x47b: v47b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v47a(0x10000000000000000000000000000000000000000), v474(0x1)
    0x47c: v47c = AND v47b(0xffffffffffffffffffffffffffffffffffffffff), v473
    0x47e: JUMP v1a1(0xa5c4)

    Begin block 0xa5c4
    prev=[0x470], succ=[]
    =================================
    0xa5c5: va5c5(0x40) = CONST 
    0xa5c7: va5c7 = MLOAD va5c5(0x40)
    0xa5c8: va5c8(0x1) = CONST 
    0xa5ca: va5ca(0xa0) = CONST 
    0xa5cc: va5cc(0x2) = CONST 
    0xa5ce: va5ce(0x10000000000000000000000000000000000000000) = EXP va5cc(0x2), va5ca(0xa0)
    0xa5cf: va5cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5ce(0x10000000000000000000000000000000000000000), va5c8(0x1)
    0xa5d2: va5d2 = AND v47c, va5cf(0xffffffffffffffffffffffffffffffffffffffff)
    0xa5d4: MSTORE va5c7, va5d2
    0xa5d5: va5d5(0x20) = CONST 
    0xa5d7: va5d7 = ADD va5d5(0x20), va5c7
    0xa5d8: va5d8(0x40) = CONST 
    0xa5da: va5da = MLOAD va5d8(0x40)
    0xa5dd: va5dd = SUB va5d7, va5da
    0xa5df: RETURN va5da, va5dd

}

function totalSupply()() public {
    Begin block 0x1c4
    prev=[], succ=[0x1cb, 0x1cf]
    =================================
    0x1c5: v1c5 = CALLVALUE 
    0x1c6: v1c6 = ISZERO v1c5
    0x1c7: v1c7(0x1cf) = CONST 
    0x1ca: JUMPI v1c7(0x1cf), v1c6

    Begin block 0x1cb
    prev=[0x1c4], succ=[]
    =================================
    0x1cb: v1cb(0x0) = CONST 
    0x1ce: REVERT v1cb(0x0), v1cb(0x0)

    Begin block 0x1cf
    prev=[0x1c4], succ=[0x47f]
    =================================
    0x1d0: v1d0(0xa5ff) = CONST 
    0x1d3: v1d3(0x47f) = CONST 
    0x1d6: JUMP v1d3(0x47f)

    Begin block 0x47f
    prev=[0x1cf], succ=[0xa5ff]
    =================================
    0x480: v480(0x1) = CONST 
    0x482: v482 = SLOAD v480(0x1)
    0x484: JUMP v1d0(0xa5ff)

    Begin block 0xa5ff
    prev=[0x47f], succ=[]
    =================================
    0xa600: va600(0x40) = CONST 
    0xa602: va602 = MLOAD va600(0x40)
    0xa605: MSTORE va602, v482
    0xa606: va606(0x20) = CONST 
    0xa608: va608 = ADD va606(0x20), va602
    0xa609: va609(0x40) = CONST 
    0xa60b: va60b = MLOAD va609(0x40)
    0xa60e: va60e = SUB va608, va60b
    0xa610: RETURN va60b, va60e

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1e9
    prev=[], succ=[0x1f0, 0x1f4]
    =================================
    0x1ea: v1ea = CALLVALUE 
    0x1eb: v1eb = ISZERO v1ea
    0x1ec: v1ec(0x1f4) = CONST 
    0x1ef: JUMPI v1ec(0x1f4), v1eb

    Begin block 0x1f0
    prev=[0x1e9], succ=[]
    =================================
    0x1f0: v1f0(0x0) = CONST 
    0x1f3: REVERT v1f0(0x0), v1f0(0x0)

    Begin block 0x1f4
    prev=[0x1e9], succ=[0x485]
    =================================
    0x1f5: v1f5(0xa630) = CONST 
    0x1f8: v1f8(0x1) = CONST 
    0x1fa: v1fa(0xa0) = CONST 
    0x1fc: v1fc(0x2) = CONST 
    0x1fe: v1fe(0x10000000000000000000000000000000000000000) = EXP v1fc(0x2), v1fa(0xa0)
    0x1ff: v1ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1fe(0x10000000000000000000000000000000000000000), v1f8(0x1)
    0x200: v200(0x4) = CONST 
    0x202: v202 = CALLDATALOAD v200(0x4)
    0x204: v204 = AND v1ff(0xffffffffffffffffffffffffffffffffffffffff), v202
    0x206: v206(0x24) = CONST 
    0x208: v208 = CALLDATALOAD v206(0x24)
    0x209: v209 = AND v208, v1ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x20a: v20a(0x44) = CONST 
    0x20c: v20c = CALLDATALOAD v20a(0x44)
    0x20d: v20d(0x485) = CONST 
    0x210: JUMP v20d(0x485)

    Begin block 0x485
    prev=[0x1f4], succ=[0x49c, 0x4ae]
    =================================
    0x486: v486(0x2) = CONST 
    0x488: v488 = SLOAD v486(0x2)
    0x489: v489(0x1) = CONST 
    0x48b: v48b(0xa0) = CONST 
    0x48d: v48d(0x2) = CONST 
    0x48f: v48f(0x10000000000000000000000000000000000000000) = EXP v48d(0x2), v48b(0xa0)
    0x490: v490(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48f(0x10000000000000000000000000000000000000000), v489(0x1)
    0x493: v493 = AND v490(0xffffffffffffffffffffffffffffffffffffffff), v209
    0x495: v495 = AND v488, v490(0xffffffffffffffffffffffffffffffffffffffff)
    0x496: v496 = EQ v495, v493
    0x498: v498(0x4ae) = CONST 
    0x49b: JUMPI v498(0x4ae), v496

    Begin block 0x49c
    prev=[0x485], succ=[0x4ae]
    =================================
    0x49d: v49d(0x2) = CONST 
    0x49f: v49f = SLOAD v49d(0x2)
    0x4a0: v4a0(0x1) = CONST 
    0x4a2: v4a2(0xa0) = CONST 
    0x4a4: v4a4(0x2) = CONST 
    0x4a6: v4a6(0x10000000000000000000000000000000000000000) = EXP v4a4(0x2), v4a2(0xa0)
    0x4a7: v4a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a6(0x10000000000000000000000000000000000000000), v4a0(0x1)
    0x4aa: v4aa = AND v4a7(0xffffffffffffffffffffffffffffffffffffffff), v204
    0x4ac: v4ac = AND v49f, v4a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ad: v4ad = EQ v4ac, v4aa
    0x3e16: v3e16(0x4ae) = CONST 
    0x3e36: JUMP v3e16(0x4ae)

    Begin block 0x4ae
    prev=[0x485, 0x49c], succ=[0x4b5, 0x4b9]
    =================================
    0x4ae_0x0: v4ae_0 = PHI v496, v4ad
    0x4af: v4af = ISZERO v4ae_0
    0x4b0: v4b0 = ISZERO v4af
    0x4b1: v4b1(0x4b9) = CONST 
    0x4b4: JUMPI v4b1(0x4b9), v4b0

    Begin block 0x4b5
    prev=[0x4ae], succ=[]
    =================================
    0x4b5: v4b5(0x0) = CONST 
    0x4b8: REVERT v4b5(0x0), v4b5(0x0)

    Begin block 0x4b9
    prev=[0x4ae], succ=[0x4d0, 0x4d1]
    =================================
    0x4ba: v4ba(0x3) = CONST 
    0x4bc: v4bc = SLOAD v4ba(0x3)
    0x4bd: v4bd = CALLER 
    0x4be: v4be(0x1) = CONST 
    0x4c0: v4c0(0xa0) = CONST 
    0x4c2: v4c2(0x2) = CONST 
    0x4c4: v4c4(0x10000000000000000000000000000000000000000) = EXP v4c2(0x2), v4c0(0xa0)
    0x4c5: v4c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c4(0x10000000000000000000000000000000000000000), v4be(0x1)
    0x4c8: v4c8 = AND v4c5(0xffffffffffffffffffffffffffffffffffffffff), v4bd
    0x4ca: v4ca = AND v4bc, v4c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4cb: v4cb = EQ v4ca, v4c8
    0x4cc: v4cc(0x4d1) = CONST 
    0x4cf: JUMPI v4cc(0x4d1), v4cb

    Begin block 0x4d0
    prev=[0x4b9], succ=[]
    =================================
    0x4d0: THROW 

    Begin block 0x4d1
    prev=[0x4b9], succ=[0x4fa]
    =================================
    0x4d2: v4d2(0x1) = CONST 
    0x4d4: v4d4(0xa0) = CONST 
    0x4d6: v4d6(0x2) = CONST 
    0x4d8: v4d8(0x10000000000000000000000000000000000000000) = EXP v4d6(0x2), v4d4(0xa0)
    0x4d9: v4d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d8(0x10000000000000000000000000000000000000000), v4d2(0x1)
    0x4db: v4db = AND v209, v4d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4dc: v4dc(0x0) = CONST 
    0x4e0: MSTORE v4dc(0x0), v4db
    0x4e1: v4e1(0xa) = CONST 
    0x4e3: v4e3(0x20) = CONST 
    0x4e5: MSTORE v4e3(0x20), v4e1(0xa)
    0x4e6: v4e6(0x40) = CONST 
    0x4e9: v4e9 = SHA3 v4dc(0x0), v4e6(0x40)
    0x4ea: v4ea = SLOAD v4e9
    0x4eb: v4eb(0x4fa) = CONST 
    0x4f0: v4f0(0xffffffff) = CONST 
    0x4f5: v4f5(0xaa8) = CONST 
    0x4f8: v4f8(0xaa8) = AND v4f5(0xaa8), v4f0(0xffffffff)
    0x4f9: v4f9_0 = CALLPRIVATE v4f8(0xaa8), v20c, v4ea, v4eb(0x4fa)

    Begin block 0x4fa
    prev=[0x4d1], succ=[0x52f]
    =================================
    0x4fb: v4fb(0x1) = CONST 
    0x4fd: v4fd(0xa0) = CONST 
    0x4ff: v4ff(0x2) = CONST 
    0x501: v501(0x10000000000000000000000000000000000000000) = EXP v4ff(0x2), v4fd(0xa0)
    0x502: v502(0xffffffffffffffffffffffffffffffffffffffff) = SUB v501(0x10000000000000000000000000000000000000000), v4fb(0x1)
    0x505: v505 = AND v209, v502(0xffffffffffffffffffffffffffffffffffffffff)
    0x506: v506(0x0) = CONST 
    0x50a: MSTORE v506(0x0), v505
    0x50b: v50b(0xa) = CONST 
    0x50d: v50d(0x20) = CONST 
    0x50f: MSTORE v50d(0x20), v50b(0xa)
    0x510: v510(0x40) = CONST 
    0x514: v514 = SHA3 v506(0x0), v510(0x40)
    0x518: SSTORE v514, v4f9_0
    0x51b: v51b = AND v204, v502(0xffffffffffffffffffffffffffffffffffffffff)
    0x51d: MSTORE v506(0x0), v51b
    0x51e: v51e = SHA3 v506(0x0), v510(0x40)
    0x51f: v51f = SLOAD v51e
    0x520: v520(0x52f) = CONST 
    0x525: v525(0xffffffff) = CONST 
    0x52a: v52a(0xabe) = CONST 
    0x52d: v52d(0xabe) = AND v52a(0xabe), v525(0xffffffff)
    0x52e: v52e_0 = CALLPRIVATE v52d(0xabe), v20c, v51f, v520(0x52f)

    Begin block 0x52f
    prev=[0x4fa], succ=[0xa630]
    =================================
    0x530: v530(0x1) = CONST 
    0x532: v532(0xa0) = CONST 
    0x534: v534(0x2) = CONST 
    0x536: v536(0x10000000000000000000000000000000000000000) = EXP v534(0x2), v532(0xa0)
    0x537: v537(0xffffffffffffffffffffffffffffffffffffffff) = SUB v536(0x10000000000000000000000000000000000000000), v530(0x1)
    0x53a: v53a = AND v204, v537(0xffffffffffffffffffffffffffffffffffffffff)
    0x53b: v53b(0x0) = CONST 
    0x53f: MSTORE v53b(0x0), v53a
    0x540: v540(0xa) = CONST 
    0x542: v542(0x20) = CONST 
    0x544: MSTORE v542(0x20), v540(0xa)
    0x545: v545(0x40) = CONST 
    0x54a: v54a = SHA3 v53b(0x0), v545(0x40)
    0x54e: SSTORE v54a, v52e_0
    0x551: v551 = AND v209, v537(0xffffffffffffffffffffffffffffffffffffffff)
    0x553: v553(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x577: v577 = MLOAD v545(0x40)
    0x57a: MSTORE v577, v20c
    0x57b: v57b(0x20) = CONST 
    0x57d: v57d = ADD v57b(0x20), v577
    0x57e: v57e(0x40) = CONST 
    0x580: v580 = MLOAD v57e(0x40)
    0x583: v583 = SUB v57d, v580
    0x585: LOG3 v580, v583, v553(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v53a, v551
    0x589: JUMP v1f5(0xa630)

    Begin block 0xa630
    prev=[0x52f], succ=[]
    =================================
    0xa631: STOP 

}

function balances(address)() public {
    Begin block 0x213
    prev=[], succ=[0x21a, 0x21e]
    =================================
    0x214: v214 = CALLVALUE 
    0x215: v215 = ISZERO v214
    0x216: v216(0x21e) = CONST 
    0x219: JUMPI v216(0x21e), v215

    Begin block 0x21a
    prev=[0x213], succ=[]
    =================================
    0x21a: v21a(0x0) = CONST 
    0x21d: REVERT v21a(0x0), v21a(0x0)

    Begin block 0x21e
    prev=[0x213], succ=[0x58a]
    =================================
    0x21f: v21f(0xa651) = CONST 
    0x222: v222(0x1) = CONST 
    0x224: v224(0xa0) = CONST 
    0x226: v226(0x2) = CONST 
    0x228: v228(0x10000000000000000000000000000000000000000) = EXP v226(0x2), v224(0xa0)
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = SUB v228(0x10000000000000000000000000000000000000000), v222(0x1)
    0x22a: v22a(0x4) = CONST 
    0x22c: v22c = CALLDATALOAD v22a(0x4)
    0x22d: v22d = AND v22c, v229(0xffffffffffffffffffffffffffffffffffffffff)
    0x22e: v22e(0x58a) = CONST 
    0x231: JUMP v22e(0x58a)

    Begin block 0x58a
    prev=[0x21e], succ=[0xa651]
    =================================
    0x58b: v58b(0xa) = CONST 
    0x58d: v58d(0x20) = CONST 
    0x58f: MSTORE v58d(0x20), v58b(0xa)
    0x590: v590(0x0) = CONST 
    0x594: MSTORE v590(0x0), v22d
    0x595: v595(0x40) = CONST 
    0x598: v598 = SHA3 v590(0x0), v595(0x40)
    0x599: v599 = SLOAD v598
    0x59b: JUMP v21f(0xa651)

    Begin block 0xa651
    prev=[0x58a], succ=[]
    =================================
    0xa652: va652(0x40) = CONST 
    0xa654: va654 = MLOAD va652(0x40)
    0xa657: MSTORE va654, v599
    0xa658: va658(0x20) = CONST 
    0xa65a: va65a = ADD va658(0x20), va654
    0xa65b: va65b(0x40) = CONST 
    0xa65d: va65d = MLOAD va65b(0x40)
    0xa660: va660 = SUB va65a, va65d
    0xa662: RETURN va65d, va660

}

function decimals()() public {
    Begin block 0x232
    prev=[], succ=[0x239, 0x23d]
    =================================
    0x233: v233 = CALLVALUE 
    0x234: v234 = ISZERO v233
    0x235: v235(0x23d) = CONST 
    0x238: JUMPI v235(0x23d), v234

    Begin block 0x239
    prev=[0x232], succ=[]
    =================================
    0x239: v239(0x0) = CONST 
    0x23c: REVERT v239(0x0), v239(0x0)

    Begin block 0x23d
    prev=[0x232], succ=[0x59c]
    =================================
    0x23e: v23e(0xa682) = CONST 
    0x241: v241(0x59c) = CONST 
    0x244: JUMP v241(0x59c)

    Begin block 0x59c
    prev=[0x23d], succ=[0xa682]
    =================================
    0x59d: v59d(0x7) = CONST 
    0x59f: v59f = SLOAD v59d(0x7)
    0x5a1: JUMP v23e(0xa682)

    Begin block 0xa682
    prev=[0x59c], succ=[]
    =================================
    0xa683: va683(0x40) = CONST 
    0xa685: va685 = MLOAD va683(0x40)
    0xa688: MSTORE va685, v59f
    0xa689: va689(0x20) = CONST 
    0xa68b: va68b = ADD va689(0x20), va685
    0xa68c: va68c(0x40) = CONST 
    0xa68e: va68e = MLOAD va68c(0x40)
    0xa691: va691 = SUB va68b, va68e
    0xa693: RETURN va68e, va691

}

function balanceOf(address)() public {
    Begin block 0x245
    prev=[], succ=[0x24c, 0x250]
    =================================
    0x246: v246 = CALLVALUE 
    0x247: v247 = ISZERO v246
    0x248: v248(0x250) = CONST 
    0x24b: JUMPI v248(0x250), v247

    Begin block 0x24c
    prev=[0x245], succ=[]
    =================================
    0x24c: v24c(0x0) = CONST 
    0x24f: REVERT v24c(0x0), v24c(0x0)

    Begin block 0x250
    prev=[0x245], succ=[0xa6b3]
    =================================
    0x251: v251(0xa6b3) = CONST 
    0x254: v254(0x1) = CONST 
    0x256: v256(0xa0) = CONST 
    0x258: v258(0x2) = CONST 
    0x25a: v25a(0x10000000000000000000000000000000000000000) = EXP v258(0x2), v256(0xa0)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25a(0x10000000000000000000000000000000000000000), v254(0x1)
    0x25c: v25c(0x4) = CONST 
    0x25e: v25e = CALLDATALOAD v25c(0x4)
    0x25f: v25f = AND v25e, v25b(0xffffffffffffffffffffffffffffffffffffffff)
    0x260: v260(0x5a2) = CONST 
    0x263: v263_0 = CALLPRIVATE v260(0x5a2), v25f, v251(0xa6b3)

    Begin block 0xa6b3
    prev=[0x250], succ=[]
    =================================
    0xa6b4: va6b4(0x40) = CONST 
    0xa6b6: va6b6 = MLOAD va6b4(0x40)
    0xa6b9: MSTORE va6b6, v263_0
    0xa6ba: va6ba(0x20) = CONST 
    0xa6bc: va6bc = ADD va6ba(0x20), va6b6
    0xa6bd: va6bd(0x40) = CONST 
    0xa6bf: va6bf = MLOAD va6bd(0x40)
    0xa6c2: va6c2 = SUB va6bc, va6bf
    0xa6c4: RETURN va6bf, va6c2

}

function keccak(address,address,uint256)() public {
    Begin block 0x264
    prev=[], succ=[0x26b, 0x26f]
    =================================
    0x265: v265 = CALLVALUE 
    0x266: v266 = ISZERO v265
    0x267: v267(0x26f) = CONST 
    0x26a: JUMPI v267(0x26f), v266

    Begin block 0x26b
    prev=[0x264], succ=[]
    =================================
    0x26b: v26b(0x0) = CONST 
    0x26e: REVERT v26b(0x0), v26b(0x0)

    Begin block 0x26f
    prev=[0x264], succ=[0x5bd]
    =================================
    0x270: v270(0xa6e4) = CONST 
    0x273: v273(0x1) = CONST 
    0x275: v275(0xa0) = CONST 
    0x277: v277(0x2) = CONST 
    0x279: v279(0x10000000000000000000000000000000000000000) = EXP v277(0x2), v275(0xa0)
    0x27a: v27a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v279(0x10000000000000000000000000000000000000000), v273(0x1)
    0x27b: v27b(0x4) = CONST 
    0x27d: v27d = CALLDATALOAD v27b(0x4)
    0x27f: v27f = AND v27a(0xffffffffffffffffffffffffffffffffffffffff), v27d
    0x281: v281(0x24) = CONST 
    0x283: v283 = CALLDATALOAD v281(0x24)
    0x284: v284 = AND v283, v27a(0xffffffffffffffffffffffffffffffffffffffff)
    0x285: v285(0x44) = CONST 
    0x287: v287 = CALLDATALOAD v285(0x44)
    0x288: v288(0x5bd) = CONST 
    0x28b: JUMP v288(0x5bd)

    Begin block 0x5bd
    prev=[0x26f], succ=[0xa6e4]
    =================================
    0x5be: v5be(0x0) = CONST 
    0x5c3: v5c3(0x40) = CONST 
    0x5c5: v5c5 = MLOAD v5c3(0x40)
    0x5c6: v5c6(0x1000000000000000000000000) = CONST 
    0x5d4: v5d4(0x1) = CONST 
    0x5d6: v5d6(0xa0) = CONST 
    0x5d8: v5d8(0x2) = CONST 
    0x5da: v5da(0x10000000000000000000000000000000000000000) = EXP v5d8(0x2), v5d6(0xa0)
    0x5db: v5db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5da(0x10000000000000000000000000000000000000000), v5d4(0x1)
    0x5de: v5de = AND v5db(0xffffffffffffffffffffffffffffffffffffffff), v27f
    0x5e0: v5e0 = MUL v5c6(0x1000000000000000000000000), v5de
    0x5e2: MSTORE v5c5, v5e0
    0x5e6: v5e6 = AND v5db(0xffffffffffffffffffffffffffffffffffffffff), v284
    0x5e9: v5e9 = MUL v5c6(0x1000000000000000000000000), v5e6
    0x5ea: v5ea(0x14) = CONST 
    0x5ed: v5ed = ADD v5c5, v5ea(0x14)
    0x5ee: MSTORE v5ed, v5e9
    0x5ef: v5ef(0x28) = CONST 
    0x5f2: v5f2 = ADD v5c5, v5ef(0x28)
    0x5f3: MSTORE v5f2, v287
    0x5f4: v5f4(0x48) = CONST 
    0x5f6: v5f6 = ADD v5f4(0x48), v5c5
    0x5f7: v5f7(0x40) = CONST 
    0x5f9: v5f9 = MLOAD v5f7(0x40)
    0x5fc: v5fc = SUB v5f6, v5f9
    0x5fe: v5fe = SHA3 v5f9, v5fc
    0x606: JUMP v270(0xa6e4)

    Begin block 0xa6e4
    prev=[0x5bd], succ=[]
    =================================
    0xa6e5: va6e5(0x40) = CONST 
    0xa6e7: va6e7 = MLOAD va6e5(0x40)
    0xa6ea: MSTORE va6e7, v5fe
    0xa6eb: va6eb(0x20) = CONST 
    0xa6ed: va6ed = ADD va6eb(0x20), va6e7
    0xa6ee: va6ee(0x40) = CONST 
    0xa6f0: va6f0 = MLOAD va6ee(0x40)
    0xa6f3: va6f3 = SUB va6ed, va6f0
    0xa6f5: RETURN va6f0, va6f3

}

function isValidSignature(bytes32,uint8,bytes32,bytes32)() public {
    Begin block 0x28c
    prev=[], succ=[0x293, 0x297]
    =================================
    0x28d: v28d = CALLVALUE 
    0x28e: v28e = ISZERO v28d
    0x28f: v28f(0x297) = CONST 
    0x292: JUMPI v28f(0x297), v28e

    Begin block 0x293
    prev=[0x28c], succ=[]
    =================================
    0x293: v293(0x0) = CONST 
    0x296: REVERT v293(0x0), v293(0x0)

    Begin block 0x297
    prev=[0x28c], succ=[0xa715]
    =================================
    0x298: v298(0xa715) = CONST 
    0x29b: v29b(0x4) = CONST 
    0x29d: v29d = CALLDATALOAD v29b(0x4)
    0x29e: v29e(0xff) = CONST 
    0x2a0: v2a0(0x24) = CONST 
    0x2a2: v2a2 = CALLDATALOAD v2a0(0x24)
    0x2a3: v2a3 = AND v2a2, v29e(0xff)
    0x2a4: v2a4(0x44) = CONST 
    0x2a6: v2a6 = CALLDATALOAD v2a4(0x44)
    0x2a7: v2a7(0x64) = CONST 
    0x2a9: v2a9 = CALLDATALOAD v2a7(0x64)
    0x2aa: v2aa(0x607) = CONST 
    0x2ad: v2ad_0 = CALLPRIVATE v2aa(0x607), v2a9, v2a6, v2a3, v29d, v298(0xa715)

    Begin block 0xa715
    prev=[0x297], succ=[]
    =================================
    0xa716: va716(0x40) = CONST 
    0xa718: va718 = MLOAD va716(0x40)
    0xa71a: va71a = ISZERO v2ad_0
    0xa71b: va71b = ISZERO va71a
    0xa71d: MSTORE va718, va71b
    0xa71e: va71e(0x20) = CONST 
    0xa720: va720 = ADD va71e(0x20), va718
    0xa721: va721(0x40) = CONST 
    0xa723: va723 = MLOAD va721(0x40)
    0xa726: va726 = SUB va720, va723
    0xa728: RETURN va723, va726

}

function owner()() public {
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
    prev=[0x2c2], succ=[0x6da]
    =================================
    0x2ce: v2ce(0xa748) = CONST 
    0x2d1: v2d1(0x6da) = CONST 
    0x2d4: JUMP v2d1(0x6da)

    Begin block 0x6da
    prev=[0x2cd], succ=[0xa748]
    =================================
    0x6db: v6db(0x2) = CONST 
    0x6dd: v6dd = SLOAD v6db(0x2)
    0x6de: v6de(0x1) = CONST 
    0x6e0: v6e0(0xa0) = CONST 
    0x6e2: v6e2(0x2) = CONST 
    0x6e4: v6e4(0x10000000000000000000000000000000000000000) = EXP v6e2(0x2), v6e0(0xa0)
    0x6e5: v6e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e4(0x10000000000000000000000000000000000000000), v6de(0x1)
    0x6e6: v6e6 = AND v6e5(0xffffffffffffffffffffffffffffffffffffffff), v6dd
    0x6e8: JUMP v2ce(0xa748)

    Begin block 0xa748
    prev=[0x6da], succ=[]
    =================================
    0xa749: va749(0x40) = CONST 
    0xa74b: va74b = MLOAD va749(0x40)
    0xa74c: va74c(0x1) = CONST 
    0xa74e: va74e(0xa0) = CONST 
    0xa750: va750(0x2) = CONST 
    0xa752: va752(0x10000000000000000000000000000000000000000) = EXP va750(0x2), va74e(0xa0)
    0xa753: va753(0xffffffffffffffffffffffffffffffffffffffff) = SUB va752(0x10000000000000000000000000000000000000000), va74c(0x1)
    0xa756: va756 = AND v6e6, va753(0xffffffffffffffffffffffffffffffffffffffff)
    0xa758: MSTORE va74b, va756
    0xa759: va759(0x20) = CONST 
    0xa75b: va75b = ADD va759(0x20), va74b
    0xa75c: va75c(0x40) = CONST 
    0xa75e: va75e = MLOAD va75c(0x40)
    0xa761: va761 = SUB va75b, va75e
    0xa763: RETURN va75e, va761

}

function symbol()() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dc, 0x2e0]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d7: v2d7 = ISZERO v2d6
    0x2d8: v2d8(0x2e0) = CONST 
    0x2db: JUMPI v2d8(0x2e0), v2d7

    Begin block 0x2dc
    prev=[0x2d5], succ=[]
    =================================
    0x2dc: v2dc(0x0) = CONST 
    0x2df: REVERT v2dc(0x0), v2dc(0x0)

    Begin block 0x2e0
    prev=[0x2d5], succ=[0xa783]
    =================================
    0x2e1: v2e1(0xa783) = CONST 
    0x2e4: v2e4(0x6e9) = CONST 
    0x2e7: v2e7_0, v2e7_1 = CALLPRIVATE v2e4(0x6e9), v2e1(0xa783)

    Begin block 0xa783
    prev=[0x2e0], succ=[0x1420x2d5]
    =================================
    0xa784: va784(0x40) = CONST 
    0xa786: va786 = MLOAD va784(0x40)
    0xa787: va787(0x20) = CONST 
    0xa78b: MSTORE va786, va787(0x20)
    0xa78f: va78f = ADD va786, va787(0x20)
    0xa793: va793 = MLOAD v2e7_0
    0xa795: MSTORE va78f, va793
    0xa796: va796(0x20) = CONST 
    0xa798: va798 = ADD va796(0x20), va78f
    0xa79c: va79c = MLOAD v2e7_0
    0xa79e: va79e(0x20) = CONST 
    0xa7a0: va7a0 = ADD va79e(0x20), v2e7_0
    0xa7a5: va7a5(0x0) = CONST 
    0xbc7b: vbc7b(0x142) = CONST 
    0xbc9b: JUMP vbc7b(0x142)

    Begin block 0x1420x2d5
    prev=[0xa783, 0x14b0x2d5], succ=[0x14b0x2d5, 0x15a0x2d5]
    =================================
    0x1420x2d5_0x0: v1422d5_0 = PHI va7a5(0x0), v2d5155
    0x1450x2d5: v2d5145 = LT v1422d5_0, va79c
    0x1460x2d5: v2d5146 = ISZERO v2d5145
    0x1470x2d5: v2d5147(0x15a) = CONST 
    0x14a0x2d5: JUMPI v2d5147(0x15a), v2d5146

    Begin block 0x14b0x2d5
    prev=[0x1420x2d5], succ=[0x1420x2d5]
    =================================
    0x14b0x2d5_0x0: v14b2d5_0 = PHI va7a5(0x0), v2d5155
    0x14d0x2d5: v2d514d = ADD va7a0, v14b2d5_0
    0x14e0x2d5: v2d514e = MLOAD v2d514d
    0x1510x2d5: v2d5151 = ADD v14b2d5_0, va798
    0x1520x2d5: MSTORE v2d5151, v2d514e
    0x1530x2d5: v2d5153(0x20) = CONST 
    0x1550x2d5: v2d5155 = ADD v2d5153(0x20), v14b2d5_0
    0x1560x2d5: v2d5156(0x142) = CONST 
    0x1590x2d5: JUMP v2d5156(0x142)

    Begin block 0x15a0x2d5
    prev=[0x1420x2d5], succ=[0x1870x2d5, 0x16e0x2d5]
    =================================
    0x1630x2d5: v2d5163 = ADD va79c, va798
    0x1650x2d5: v2d5165(0x1f) = CONST 
    0x1670x2d5: v2d5167 = AND v2d5165(0x1f), va79c
    0x1690x2d5: v2d5169 = ISZERO v2d5167
    0x16a0x2d5: v2d516a(0x187) = CONST 
    0x16d0x2d5: JUMPI v2d516a(0x187), v2d5169

    Begin block 0x1870x2d5
    prev=[0x15a0x2d5, 0x16e0x2d5], succ=[]
    =================================
    0x1870x2d5_0x1: v1872d5_1 = PHI v2d5184, v2d5163
    0x18d0x2d5: v2d518d(0x40) = CONST 
    0x18f0x2d5: v2d518f = MLOAD v2d518d(0x40)
    0x1920x2d5: v2d5192 = SUB v1872d5_1, v2d518f
    0x1940x2d5: RETURN v2d518f, v2d5192

    Begin block 0x16e0x2d5
    prev=[0x15a0x2d5], succ=[0x1870x2d5]
    =================================
    0x1700x2d5: v2d5170 = SUB v2d5163, v2d5167
    0x1720x2d5: v2d5172 = MLOAD v2d5170
    0x1730x2d5: v2d5173(0x1) = CONST 
    0x1760x2d5: v2d5176(0x20) = CONST 
    0x1780x2d5: v2d5178 = SUB v2d5176(0x20), v2d5167
    0x1790x2d5: v2d5179(0x100) = CONST 
    0x17c0x2d5: v2d517c = EXP v2d5179(0x100), v2d5178
    0x17d0x2d5: v2d517d = SUB v2d517c, v2d5173(0x1)
    0x17e0x2d5: v2d517e = NOT v2d517d
    0x17f0x2d5: v2d517f = AND v2d517e, v2d5172
    0x1810x2d5: MSTORE v2d5170, v2d517f
    0x1820x2d5: v2d5182(0x20) = CONST 
    0x1840x2d5: v2d5184 = ADD v2d5182(0x20), v2d5170
    0x20160x2d5: v2d52016(0x187) = CONST 
    0x20360x2d5: JUMP v2d52016(0x187)

}

function TRANSFER_PROXY()() public {
    Begin block 0x2e8
    prev=[], succ=[0x2ef, 0x2f3]
    =================================
    0x2e9: v2e9 = CALLVALUE 
    0x2ea: v2ea = ISZERO v2e9
    0x2eb: v2eb(0x2f3) = CONST 
    0x2ee: JUMPI v2eb(0x2f3), v2ea

    Begin block 0x2ef
    prev=[0x2e8], succ=[]
    =================================
    0x2ef: v2ef(0x0) = CONST 
    0x2f2: REVERT v2ef(0x0), v2ef(0x0)

    Begin block 0x2f3
    prev=[0x2e8], succ=[0x754]
    =================================
    0x2f4: v2f4(0xbcbb) = CONST 
    0x2f7: v2f7(0x754) = CONST 
    0x2fa: JUMP v2f7(0x754)

    Begin block 0x754
    prev=[0x2f3], succ=[0xbcbb]
    =================================
    0x755: v755(0x3) = CONST 
    0x757: v757 = SLOAD v755(0x3)
    0x758: v758(0x1) = CONST 
    0x75a: v75a(0xa0) = CONST 
    0x75c: v75c(0x2) = CONST 
    0x75e: v75e(0x10000000000000000000000000000000000000000) = EXP v75c(0x2), v75a(0xa0)
    0x75f: v75f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v75e(0x10000000000000000000000000000000000000000), v758(0x1)
    0x760: v760 = AND v75f(0xffffffffffffffffffffffffffffffffffffffff), v757
    0x762: JUMP v2f4(0xbcbb)

    Begin block 0xbcbb
    prev=[0x754], succ=[]
    =================================
    0xbcbc: vbcbc(0x40) = CONST 
    0xbcbe: vbcbe = MLOAD vbcbc(0x40)
    0xbcbf: vbcbf(0x1) = CONST 
    0xbcc1: vbcc1(0xa0) = CONST 
    0xbcc3: vbcc3(0x2) = CONST 
    0xbcc5: vbcc5(0x10000000000000000000000000000000000000000) = EXP vbcc3(0x2), vbcc1(0xa0)
    0xbcc6: vbcc6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbcc5(0x10000000000000000000000000000000000000000), vbcbf(0x1)
    0xbcc9: vbcc9 = AND v760, vbcc6(0xffffffffffffffffffffffffffffffffffffffff)
    0xbccb: MSTORE vbcbe, vbcc9
    0xbccc: vbccc(0x20) = CONST 
    0xbcce: vbcce = ADD vbccc(0x20), vbcbe
    0xbccf: vbccf(0x40) = CONST 
    0xbcd1: vbcd1 = MLOAD vbccf(0x40)
    0xbcd4: vbcd4 = SUB vbcce, vbcd1
    0xbcd6: RETURN vbcd1, vbcd4

}

function withdraw(uint8,bytes32,bytes32,uint256,uint256)() public {
    Begin block 0x2fb
    prev=[], succ=[0x302, 0x306]
    =================================
    0x2fc: v2fc = CALLVALUE 
    0x2fd: v2fd = ISZERO v2fc
    0x2fe: v2fe(0x306) = CONST 
    0x301: JUMPI v2fe(0x306), v2fd

    Begin block 0x302
    prev=[0x2fb], succ=[]
    =================================
    0x302: v302(0x0) = CONST 
    0x305: REVERT v302(0x0), v302(0x0)

    Begin block 0x306
    prev=[0x2fb], succ=[0x763]
    =================================
    0x307: v307(0xbcf6) = CONST 
    0x30a: v30a(0xff) = CONST 
    0x30c: v30c(0x4) = CONST 
    0x30e: v30e = CALLDATALOAD v30c(0x4)
    0x30f: v30f = AND v30e, v30a(0xff)
    0x310: v310(0x24) = CONST 
    0x312: v312 = CALLDATALOAD v310(0x24)
    0x313: v313(0x44) = CONST 
    0x315: v315 = CALLDATALOAD v313(0x44)
    0x316: v316(0x64) = CONST 
    0x318: v318 = CALLDATALOAD v316(0x64)
    0x319: v319(0x84) = CONST 
    0x31b: v31b = CALLDATALOAD v319(0x84)
    0x31c: v31c(0x763) = CONST 
    0x31f: JUMP v31c(0x763)

    Begin block 0x763
    prev=[0x306], succ=[0x76f]
    =================================
    0x764: v764(0x0) = CONST 
    0x767: v767(0x76f) = CONST 
    0x76a: v76a = CALLER 
    0x76b: v76b(0x5a2) = CONST 
    0x76e: v76e_0 = CALLPRIVATE v76b(0x5a2), v76a, v767(0x76f)

    Begin block 0x76f
    prev=[0x763], succ=[0x776, 0x77a]
    =================================
    0x770: v770 = LT v76e_0, v318
    0x771: v771 = ISZERO v770
    0x772: v772(0x77a) = CONST 
    0x775: JUMPI v772(0x77a), v771

    Begin block 0x776
    prev=[0x76f], succ=[]
    =================================
    0x776: v776(0x0) = CONST 
    0x779: REVERT v776(0x0), v776(0x0)

    Begin block 0x77a
    prev=[0x76f], succ=[0x79b, 0x80e]
    =================================
    0x77b: v77b(0x1) = CONST 
    0x77d: v77d(0xa0) = CONST 
    0x77f: v77f(0x2) = CONST 
    0x781: v781(0x10000000000000000000000000000000000000000) = EXP v77f(0x2), v77d(0xa0)
    0x782: v782(0xffffffffffffffffffffffffffffffffffffffff) = SUB v781(0x10000000000000000000000000000000000000000), v77b(0x1)
    0x783: v783 = CALLER 
    0x784: v784 = AND v783, v782(0xffffffffffffffffffffffffffffffffffffffff)
    0x785: v785(0x0) = CONST 
    0x789: MSTORE v785(0x0), v784
    0x78a: v78a(0x9) = CONST 
    0x78c: v78c(0x20) = CONST 
    0x78e: MSTORE v78c(0x20), v78a(0x9)
    0x78f: v78f(0x40) = CONST 
    0x792: v792 = SHA3 v785(0x0), v78f(0x40)
    0x793: v793 = SLOAD v792
    0x794: v794 = TIMESTAMP 
    0x795: v795 = GT v794, v793
    0x796: v796 = ISZERO v795
    0x797: v797(0x80e) = CONST 
    0x79a: JUMPI v797(0x80e), v796

    Begin block 0x79b
    prev=[0x77a], succ=[0x7c3]
    =================================
    0x79b: v79b(0x1) = CONST 
    0x79d: v79d(0xa0) = CONST 
    0x79f: v79f(0x2) = CONST 
    0x7a1: v7a1(0x10000000000000000000000000000000000000000) = EXP v79f(0x2), v79d(0xa0)
    0x7a2: v7a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a1(0x10000000000000000000000000000000000000000), v79b(0x1)
    0x7a3: v7a3 = CALLER 
    0x7a4: v7a4 = AND v7a3, v7a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x7a5: v7a5(0x0) = CONST 
    0x7a9: MSTORE v7a5(0x0), v7a4
    0x7aa: v7aa(0xa) = CONST 
    0x7ac: v7ac(0x20) = CONST 
    0x7ae: MSTORE v7ac(0x20), v7aa(0xa)
    0x7af: v7af(0x40) = CONST 
    0x7b2: v7b2 = SHA3 v7a5(0x0), v7af(0x40)
    0x7b3: v7b3 = SLOAD v7b2
    0x7b4: v7b4(0x7c3) = CONST 
    0x7b9: v7b9(0xffffffff) = CONST 
    0x7be: v7be(0xabe) = CONST 
    0x7c1: v7c1(0xabe) = AND v7be(0xabe), v7b9(0xffffffff)
    0x7c2: v7c2_0 = CALLPRIVATE v7c1(0xabe), v318, v7b3, v7b4(0x7c3)

    Begin block 0x7c3
    prev=[0x79b], succ=[0x805, 0x809]
    =================================
    0x7c4: v7c4(0x1) = CONST 
    0x7c6: v7c6(0xa0) = CONST 
    0x7c8: v7c8(0x2) = CONST 
    0x7ca: v7ca(0x10000000000000000000000000000000000000000) = EXP v7c8(0x2), v7c6(0xa0)
    0x7cb: v7cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ca(0x10000000000000000000000000000000000000000), v7c4(0x1)
    0x7cc: v7cc = CALLER 
    0x7cd: v7cd = AND v7cc, v7cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ce: v7ce(0x0) = CONST 
    0x7d2: MSTORE v7ce(0x0), v7cd
    0x7d3: v7d3(0xa) = CONST 
    0x7d5: v7d5(0x20) = CONST 
    0x7d7: MSTORE v7d5(0x20), v7d3(0xa)
    0x7d8: v7d8(0x40) = CONST 
    0x7dd: v7dd = SHA3 v7ce(0x0), v7d8(0x40)
    0x7e1: SSTORE v7dd, v7c2_0
    0x7e4: v7e4 = ISZERO v318
    0x7e5: v7e5(0x8fc) = CONST 
    0x7e8: v7e8 = MUL v7e5(0x8fc), v7e4
    0x7ec: v7ec = MLOAD v7d8(0x40)
    0x7ed: v7ed(0x0) = CONST 
    0x7ef: v7ef(0x40) = CONST 
    0x7f1: v7f1 = MLOAD v7ef(0x40)
    0x7f4: v7f4 = SUB v7ec, v7f1
    0x7f9: v7f9 = CALL v7e8, v7cd, v318, v7f1, v7f4, v7f1, v7ed(0x0)
    0x7ff: v7ff = ISZERO v7f9
    0x800: v800 = ISZERO v7ff
    0x801: v801(0x809) = CONST 
    0x804: JUMPI v801(0x809), v800

    Begin block 0x805
    prev=[0x7c3], succ=[]
    =================================
    0x805: v805(0x0) = CONST 
    0x808: REVERT v805(0x0), v805(0x0)

    Begin block 0x809
    prev=[0x7c3], succ=[0x8df]
    =================================
    0x80a: v80a(0x8df) = CONST 
    0x80d: JUMP v80a(0x8df)

    Begin block 0x8df
    prev=[0x899, 0x809], succ=[0xbcf6]
    =================================
    0x8e1: v8e1(0x1) = CONST 
    0x8ea: JUMP v307(0xbcf6)

    Begin block 0xbcf6
    prev=[0x8df], succ=[]
    =================================
    0xbcf7: vbcf7(0x40) = CONST 
    0xbcf9: vbcf9 = MLOAD vbcf7(0x40)
    0xbcfb: vbcfb = ISZERO v8e1(0x1)
    0xbcfc: vbcfc = ISZERO vbcfb
    0xbcfe: MSTORE vbcf9, vbcfc
    0xbcff: vbcff(0x20) = CONST 
    0xbd01: vbd01 = ADD vbcff(0x20), vbcf9
    0xbd02: vbd02(0x40) = CONST 
    0xbd04: vbd04 = MLOAD vbd02(0x40)
    0xbd07: vbd07 = SUB vbd01, vbd04
    0xbd09: RETURN vbd04, vbd07

    Begin block 0x80e
    prev=[0x77a], succ=[0x817, 0x81b]
    =================================
    0x80f: v80f = NUMBER 
    0x812: v812 = LT v80f, v31b
    0x813: v813(0x81b) = CONST 
    0x816: JUMPI v813(0x81b), v812

    Begin block 0x817
    prev=[0x80e], succ=[]
    =================================
    0x817: v817(0x0) = CONST 
    0x81a: REVERT v817(0x0), v817(0x0)

    Begin block 0x81b
    prev=[0x80e], succ=[0x865]
    =================================
    0x81c: v81c(0x865) = CONST 
    0x81f: v81f = CALLER 
    0x820: v820 = ADDRESS 
    0x822: v822(0x40) = CONST 
    0x824: v824 = MLOAD v822(0x40)
    0x825: v825(0x1000000000000000000000000) = CONST 
    0x833: v833(0x1) = CONST 
    0x835: v835(0xa0) = CONST 
    0x837: v837(0x2) = CONST 
    0x839: v839(0x10000000000000000000000000000000000000000) = EXP v837(0x2), v835(0xa0)
    0x83a: v83a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v839(0x10000000000000000000000000000000000000000), v833(0x1)
    0x83d: v83d = AND v83a(0xffffffffffffffffffffffffffffffffffffffff), v81f
    0x83f: v83f = MUL v825(0x1000000000000000000000000), v83d
    0x841: MSTORE v824, v83f
    0x845: v845 = AND v83a(0xffffffffffffffffffffffffffffffffffffffff), v820
    0x848: v848 = MUL v825(0x1000000000000000000000000), v845
    0x849: v849(0x14) = CONST 
    0x84c: v84c = ADD v824, v849(0x14)
    0x84d: MSTORE v84c, v848
    0x84e: v84e(0x28) = CONST 
    0x851: v851 = ADD v824, v84e(0x28)
    0x852: MSTORE v851, v31b
    0x853: v853(0x48) = CONST 
    0x855: v855 = ADD v853(0x48), v824
    0x856: v856(0x40) = CONST 
    0x858: v858 = MLOAD v856(0x40)
    0x85b: v85b = SUB v855, v858
    0x85d: v85d = SHA3 v858, v85b
    0x861: v861(0x607) = CONST 
    0x864: v864_0 = CALLPRIVATE v861(0x607), v315, v312, v30f, v85d, v81c(0x865)

    Begin block 0x865
    prev=[0x81b], succ=[0x86c, 0x870]
    =================================
    0x866: v866 = ISZERO v864_0
    0x867: v867 = ISZERO v866
    0x868: v868(0x870) = CONST 
    0x86b: JUMPI v868(0x870), v867

    Begin block 0x86c
    prev=[0x865], succ=[]
    =================================
    0x86c: v86c(0x0) = CONST 
    0x86f: REVERT v86c(0x0), v86c(0x0)

    Begin block 0x870
    prev=[0x865], succ=[0x899]
    =================================
    0x871: v871(0x1) = CONST 
    0x873: v873(0xa0) = CONST 
    0x875: v875(0x2) = CONST 
    0x877: v877(0x10000000000000000000000000000000000000000) = EXP v875(0x2), v873(0xa0)
    0x878: v878(0xffffffffffffffffffffffffffffffffffffffff) = SUB v877(0x10000000000000000000000000000000000000000), v871(0x1)
    0x879: v879 = CALLER 
    0x87a: v87a = AND v879, v878(0xffffffffffffffffffffffffffffffffffffffff)
    0x87b: v87b(0x0) = CONST 
    0x87f: MSTORE v87b(0x0), v87a
    0x880: v880(0xa) = CONST 
    0x882: v882(0x20) = CONST 
    0x884: MSTORE v882(0x20), v880(0xa)
    0x885: v885(0x40) = CONST 
    0x888: v888 = SHA3 v87b(0x0), v885(0x40)
    0x889: v889 = SLOAD v888
    0x88a: v88a(0x899) = CONST 
    0x88f: v88f(0xffffffff) = CONST 
    0x894: v894(0xabe) = CONST 
    0x897: v897(0xabe) = AND v894(0xabe), v88f(0xffffffff)
    0x898: v898_0 = CALLPRIVATE v897(0xabe), v318, v889, v88a(0x899)

    Begin block 0x899
    prev=[0x870], succ=[0x8db, 0x8df]
    =================================
    0x89a: v89a(0x1) = CONST 
    0x89c: v89c(0xa0) = CONST 
    0x89e: v89e(0x2) = CONST 
    0x8a0: v8a0(0x10000000000000000000000000000000000000000) = EXP v89e(0x2), v89c(0xa0)
    0x8a1: v8a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a0(0x10000000000000000000000000000000000000000), v89a(0x1)
    0x8a2: v8a2 = CALLER 
    0x8a3: v8a3 = AND v8a2, v8a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a4: v8a4(0x0) = CONST 
    0x8a8: MSTORE v8a4(0x0), v8a3
    0x8a9: v8a9(0xa) = CONST 
    0x8ab: v8ab(0x20) = CONST 
    0x8ad: MSTORE v8ab(0x20), v8a9(0xa)
    0x8ae: v8ae(0x40) = CONST 
    0x8b3: v8b3 = SHA3 v8a4(0x0), v8ae(0x40)
    0x8b7: SSTORE v8b3, v898_0
    0x8ba: v8ba = ISZERO v318
    0x8bb: v8bb(0x8fc) = CONST 
    0x8be: v8be = MUL v8bb(0x8fc), v8ba
    0x8c2: v8c2 = MLOAD v8ae(0x40)
    0x8c3: v8c3(0x0) = CONST 
    0x8c5: v8c5(0x40) = CONST 
    0x8c7: v8c7 = MLOAD v8c5(0x40)
    0x8ca: v8ca = SUB v8c2, v8c7
    0x8cf: v8cf = CALL v8be, v8a3, v318, v8c7, v8ca, v8c7, v8c3(0x0)
    0x8d5: v8d5 = ISZERO v8cf
    0x8d6: v8d6 = ISZERO v8d5
    0x8d7: v8d7(0x8df) = CONST 
    0x8da: JUMPI v8d7(0x8df), v8d6

    Begin block 0x8db
    prev=[0x899], succ=[]
    =================================
    0x8db: v8db(0x0) = CONST 
    0x8de: REVERT v8db(0x0), v8db(0x0)

}

function transfer(address,uint256)() public {
    Begin block 0x320
    prev=[], succ=[0x327, 0x32b]
    =================================
    0x321: v321 = CALLVALUE 
    0x322: v322 = ISZERO v321
    0x323: v323(0x32b) = CONST 
    0x326: JUMPI v323(0x32b), v322

    Begin block 0x327
    prev=[0x320], succ=[]
    =================================
    0x327: v327(0x0) = CONST 
    0x32a: REVERT v327(0x0), v327(0x0)

    Begin block 0x32b
    prev=[0x320], succ=[0xbd29]
    =================================
    0x32c: v32c(0xbd29) = CONST 
    0x32f: v32f(0x1) = CONST 
    0x331: v331(0xa0) = CONST 
    0x333: v333(0x2) = CONST 
    0x335: v335(0x10000000000000000000000000000000000000000) = EXP v333(0x2), v331(0xa0)
    0x336: v336(0xffffffffffffffffffffffffffffffffffffffff) = SUB v335(0x10000000000000000000000000000000000000000), v32f(0x1)
    0x337: v337(0x4) = CONST 
    0x339: v339 = CALLDATALOAD v337(0x4)
    0x33a: v33a = AND v339, v336(0xffffffffffffffffffffffffffffffffffffffff)
    0x33b: v33b(0x24) = CONST 
    0x33d: v33d = CALLDATALOAD v33b(0x24)
    0x33e: v33e(0x8eb) = CONST 
    0x341: v341_0 = CALLPRIVATE v33e(0x8eb), v33d, v33a, v32c(0xbd29)

    Begin block 0xbd29
    prev=[0x32b], succ=[]
    =================================
    0xbd2a: vbd2a(0x40) = CONST 
    0xbd2c: vbd2c = MLOAD vbd2a(0x40)
    0xbd2e: vbd2e = ISZERO v341_0
    0xbd2f: vbd2f = ISZERO vbd2e
    0xbd31: MSTORE vbd2c, vbd2f
    0xbd32: vbd32(0x20) = CONST 
    0xbd34: vbd34 = ADD vbd32(0x20), vbd2c
    0xbd35: vbd35(0x40) = CONST 
    0xbd37: vbd37 = MLOAD vbd35(0x40)
    0xbd3a: vbd3a = SUB vbd34, vbd37
    0xbd3c: RETURN vbd37, vbd3a

}

function depositLock(address)() public {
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
    prev=[0x342], succ=[0x8f4]
    =================================
    0x34e: v34e(0xbd5c) = CONST 
    0x351: v351(0x1) = CONST 
    0x353: v353(0xa0) = CONST 
    0x355: v355(0x2) = CONST 
    0x357: v357(0x10000000000000000000000000000000000000000) = EXP v355(0x2), v353(0xa0)
    0x358: v358(0xffffffffffffffffffffffffffffffffffffffff) = SUB v357(0x10000000000000000000000000000000000000000), v351(0x1)
    0x359: v359(0x4) = CONST 
    0x35b: v35b = CALLDATALOAD v359(0x4)
    0x35c: v35c = AND v35b, v358(0xffffffffffffffffffffffffffffffffffffffff)
    0x35d: v35d(0x8f4) = CONST 
    0x360: JUMP v35d(0x8f4)

    Begin block 0x8f4
    prev=[0x34d], succ=[0xbd5c]
    =================================
    0x8f5: v8f5(0x9) = CONST 
    0x8f7: v8f7(0x20) = CONST 
    0x8f9: MSTORE v8f7(0x20), v8f5(0x9)
    0x8fa: v8fa(0x0) = CONST 
    0x8fe: MSTORE v8fa(0x0), v35c
    0x8ff: v8ff(0x40) = CONST 
    0x902: v902 = SHA3 v8fa(0x0), v8ff(0x40)
    0x903: v903 = SLOAD v902
    0x905: JUMP v34e(0xbd5c)

    Begin block 0xbd5c
    prev=[0x8f4], succ=[]
    =================================
    0xbd5d: vbd5d(0x40) = CONST 
    0xbd5f: vbd5f = MLOAD vbd5d(0x40)
    0xbd62: MSTORE vbd5f, v903
    0xbd63: vbd63(0x20) = CONST 
    0xbd65: vbd65 = ADD vbd63(0x20), vbd5f
    0xbd66: vbd66(0x40) = CONST 
    0xbd68: vbd68 = MLOAD vbd66(0x40)
    0xbd6b: vbd6b = SUB vbd65, vbd68
    0xbd6d: RETURN vbd68, vbd6b

}

function allowance(address,address)() public {
    Begin block 0x361
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x362: v362 = CALLVALUE 
    0x363: v363 = ISZERO v362
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x361], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x361], succ=[0xbd8d]
    =================================
    0x36d: v36d(0xbd8d) = CONST 
    0x370: v370(0x1) = CONST 
    0x372: v372(0xa0) = CONST 
    0x374: v374(0x2) = CONST 
    0x376: v376(0x10000000000000000000000000000000000000000) = EXP v374(0x2), v372(0xa0)
    0x377: v377(0xffffffffffffffffffffffffffffffffffffffff) = SUB v376(0x10000000000000000000000000000000000000000), v370(0x1)
    0x378: v378(0x4) = CONST 
    0x37a: v37a = CALLDATALOAD v378(0x4)
    0x37c: v37c = AND v377(0xffffffffffffffffffffffffffffffffffffffff), v37a
    0x37e: v37e(0x24) = CONST 
    0x380: v380 = CALLDATALOAD v37e(0x24)
    0x381: v381 = AND v380, v377(0xffffffffffffffffffffffffffffffffffffffff)
    0x382: v382(0x906) = CONST 
    0x385: v385_0 = CALLPRIVATE v382(0x906), v381, v37c, v36d(0xbd8d)

    Begin block 0xbd8d
    prev=[0x36c], succ=[]
    =================================
    0xbd8e: vbd8e(0x40) = CONST 
    0xbd90: vbd90 = MLOAD vbd8e(0x40)
    0xbd93: MSTORE vbd90, v385_0
    0xbd94: vbd94(0x20) = CONST 
    0xbd96: vbd96 = ADD vbd94(0x20), vbd90
    0xbd97: vbd97(0x40) = CONST 
    0xbd99: vbd99 = MLOAD vbd97(0x40)
    0xbd9c: vbd9c = SUB vbd96, vbd99
    0xbd9e: RETURN vbd99, vbd9c

}

function deposit(uint256,uint256)() public {
    Begin block 0x386
    prev=[], succ=[0x928]
    =================================
    0x387: v387(0xbdbe) = CONST 
    0x38a: v38a(0x4) = CONST 
    0x38c: v38c = CALLDATALOAD v38a(0x4)
    0x38d: v38d(0x24) = CONST 
    0x38f: v38f = CALLDATALOAD v38d(0x24)
    0x390: v390(0x928) = CONST 
    0x393: JUMP v390(0x928)

    Begin block 0x928
    prev=[0x386], succ=[0x934, 0x938]
    =================================
    0x929: v929(0x0) = CONST 
    0x92b: v92b(0x1) = CONST 
    0x92e: v92e = LT v38f, v92b(0x1)
    0x92f: v92f = ISZERO v92e
    0x930: v930(0x938) = CONST 
    0x933: JUMPI v930(0x938), v92f

    Begin block 0x934
    prev=[0x928], succ=[]
    =================================
    0x934: v934(0x0) = CONST 
    0x937: REVERT v934(0x0), v934(0x0)

    Begin block 0x938
    prev=[0x928], succ=[0x95f, 0x963]
    =================================
    0x939: v939(0x1) = CONST 
    0x93b: v93b(0xa0) = CONST 
    0x93d: v93d(0x2) = CONST 
    0x93f: v93f(0x10000000000000000000000000000000000000000) = EXP v93d(0x2), v93b(0xa0)
    0x940: v940(0xffffffffffffffffffffffffffffffffffffffff) = SUB v93f(0x10000000000000000000000000000000000000000), v939(0x1)
    0x941: v941 = CALLER 
    0x942: v942 = AND v941, v940(0xffffffffffffffffffffffffffffffffffffffff)
    0x943: v943(0x0) = CONST 
    0x947: MSTORE v943(0x0), v942
    0x948: v948(0x9) = CONST 
    0x94a: v94a(0x20) = CONST 
    0x94c: MSTORE v94a(0x20), v948(0x9)
    0x94d: v94d(0x40) = CONST 
    0x950: v950 = SHA3 v943(0x0), v94d(0x40)
    0x951: v951 = SLOAD v950
    0x952: v952 = TIMESTAMP 
    0x953: v953(0xe10) = CONST 
    0x957: v957 = MUL v38f, v953(0xe10)
    0x958: v958 = ADD v957, v952
    0x959: v959 = LT v958, v951
    0x95a: v95a = ISZERO v959
    0x95b: v95b(0x963) = CONST 
    0x95e: JUMPI v95b(0x963), v95a

    Begin block 0x95f
    prev=[0x938], succ=[]
    =================================
    0x95f: v95f(0x0) = CONST 
    0x962: REVERT v95f(0x0), v95f(0x0)

    Begin block 0x963
    prev=[0x938], succ=[0x98c]
    =================================
    0x964: v964(0x1) = CONST 
    0x966: v966(0xa0) = CONST 
    0x968: v968(0x2) = CONST 
    0x96a: v96a(0x10000000000000000000000000000000000000000) = EXP v968(0x2), v966(0xa0)
    0x96b: v96b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96a(0x10000000000000000000000000000000000000000), v964(0x1)
    0x96c: v96c = CALLER 
    0x96d: v96d = AND v96c, v96b(0xffffffffffffffffffffffffffffffffffffffff)
    0x96e: v96e(0x0) = CONST 
    0x972: MSTORE v96e(0x0), v96d
    0x973: v973(0xa) = CONST 
    0x975: v975(0x20) = CONST 
    0x977: MSTORE v975(0x20), v973(0xa)
    0x978: v978(0x40) = CONST 
    0x97b: v97b = SHA3 v96e(0x0), v978(0x40)
    0x97c: v97c = SLOAD v97b
    0x97d: v97d(0x98c) = CONST 
    0x981: v981 = CALLVALUE 
    0x982: v982(0xffffffff) = CONST 
    0x987: v987(0xaa8) = CONST 
    0x98a: v98a(0xaa8) = AND v987(0xaa8), v982(0xffffffff)
    0x98b: v98b_0 = CALLPRIVATE v98a(0xaa8), v981, v97c, v97d(0x98c)

    Begin block 0x98c
    prev=[0x963], succ=[0xbdbe]
    =================================
    0x98d: v98d(0x1) = CONST 
    0x98f: v98f(0xa0) = CONST 
    0x991: v991(0x2) = CONST 
    0x993: v993(0x10000000000000000000000000000000000000000) = EXP v991(0x2), v98f(0xa0)
    0x994: v994(0xffffffffffffffffffffffffffffffffffffffff) = SUB v993(0x10000000000000000000000000000000000000000), v98d(0x1)
    0x995: v995 = CALLER 
    0x996: v996 = AND v995, v994(0xffffffffffffffffffffffffffffffffffffffff)
    0x997: v997(0x0) = CONST 
    0x99b: MSTORE v997(0x0), v996
    0x99c: v99c(0xa) = CONST 
    0x99e: v99e(0x20) = CONST 
    0x9a2: MSTORE v99e(0x20), v99c(0xa)
    0x9a3: v9a3(0x40) = CONST 
    0x9a7: v9a7 = SHA3 v997(0x0), v9a3(0x40)
    0x9ab: SSTORE v9a7, v98b_0
    0x9ac: v9ac(0x9) = CONST 
    0x9af: MSTORE v99e(0x20), v9ac(0x9)
    0x9b0: v9b0 = SHA3 v997(0x0), v9a3(0x40)
    0x9b1: v9b1 = TIMESTAMP 
    0x9b2: v9b2(0xe10) = CONST 
    0x9b6: v9b6 = MUL v38f, v9b2(0xe10)
    0x9b7: v9b7 = ADD v9b6, v9b1
    0x9b9: SSTORE v9b0, v9b7
    0x9bb: v9bb(0x1) = CONST 
    0x9c1: JUMP v387(0xbdbe)

    Begin block 0xbdbe
    prev=[0x98c], succ=[]
    =================================
    0xbdbf: vbdbf(0x40) = CONST 
    0xbdc1: vbdc1 = MLOAD vbdbf(0x40)
    0xbdc3: vbdc3 = ISZERO v9bb(0x1)
    0xbdc4: vbdc4 = ISZERO vbdc3
    0xbdc6: MSTORE vbdc1, vbdc4
    0xbdc7: vbdc7(0x20) = CONST 
    0xbdc9: vbdc9 = ADD vbdc7(0x20), vbdc1
    0xbdca: vbdca(0x40) = CONST 
    0xbdcc: vbdcc = MLOAD vbdca(0x40)
    0xbdcf: vbdcf = SUB vbdc9, vbdcc
    0xbdd1: RETURN vbdcc, vbdcf

}

function addSigner(address)() public {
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
    prev=[0x394], succ=[0x9c2]
    =================================
    0x3a0: v3a0(0xbdf1) = CONST 
    0x3a3: v3a3(0x1) = CONST 
    0x3a5: v3a5(0xa0) = CONST 
    0x3a7: v3a7(0x2) = CONST 
    0x3a9: v3a9(0x10000000000000000000000000000000000000000) = EXP v3a7(0x2), v3a5(0xa0)
    0x3aa: v3aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a9(0x10000000000000000000000000000000000000000), v3a3(0x1)
    0x3ab: v3ab(0x4) = CONST 
    0x3ad: v3ad = CALLDATALOAD v3ab(0x4)
    0x3ae: v3ae = AND v3ad, v3aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x3af: v3af(0x9c2) = CONST 
    0x3b2: JUMP v3af(0x9c2)

    Begin block 0x9c2
    prev=[0x39f], succ=[0x9e5, 0x9e9]
    =================================
    0x9c3: v9c3(0x1) = CONST 
    0x9c5: v9c5(0xa0) = CONST 
    0x9c7: v9c7(0x2) = CONST 
    0x9c9: v9c9(0x10000000000000000000000000000000000000000) = EXP v9c7(0x2), v9c5(0xa0)
    0x9ca: v9ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c9(0x10000000000000000000000000000000000000000), v9c3(0x1)
    0x9cb: v9cb = CALLER 
    0x9cc: v9cc = AND v9cb, v9ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x9cd: v9cd(0x0) = CONST 
    0x9d1: MSTORE v9cd(0x0), v9cc
    0x9d2: v9d2(0x4) = CONST 
    0x9d4: v9d4(0x20) = CONST 
    0x9d6: MSTORE v9d4(0x20), v9d2(0x4)
    0x9d7: v9d7(0x40) = CONST 
    0x9da: v9da = SHA3 v9cd(0x0), v9d7(0x40)
    0x9db: v9db = SLOAD v9da
    0x9dc: v9dc(0xff) = CONST 
    0x9de: v9de = AND v9dc(0xff), v9db
    0x9df: v9df = ISZERO v9de
    0x9e0: v9e0 = ISZERO v9df
    0x9e1: v9e1(0x9e9) = CONST 
    0x9e4: JUMPI v9e1(0x9e9), v9e0

    Begin block 0x9e5
    prev=[0x9c2], succ=[]
    =================================
    0x9e5: v9e5(0x0) = CONST 
    0x9e8: REVERT v9e5(0x0), v9e5(0x0)

    Begin block 0x9e9
    prev=[0x9c2], succ=[0xbdf1]
    =================================
    0x9ea: v9ea(0x1) = CONST 
    0x9ec: v9ec(0xa0) = CONST 
    0x9ee: v9ee(0x2) = CONST 
    0x9f0: v9f0(0x10000000000000000000000000000000000000000) = EXP v9ee(0x2), v9ec(0xa0)
    0x9f1: v9f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f0(0x10000000000000000000000000000000000000000), v9ea(0x1)
    0x9f2: v9f2 = AND v9f1(0xffffffffffffffffffffffffffffffffffffffff), v3ae
    0x9f3: v9f3(0x0) = CONST 
    0x9f7: MSTORE v9f3(0x0), v9f2
    0x9f8: v9f8(0x4) = CONST 
    0x9fa: v9fa(0x20) = CONST 
    0x9fc: MSTORE v9fa(0x20), v9f8(0x4)
    0x9fd: v9fd(0x40) = CONST 
    0xa00: va00 = SHA3 v9f3(0x0), v9fd(0x40)
    0xa02: va02 = SLOAD va00
    0xa03: va03(0xff) = CONST 
    0xa05: va05(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va03(0xff)
    0xa06: va06 = AND va05(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va02
    0xa07: va07(0x1) = CONST 
    0xa09: va09 = OR va07(0x1), va06
    0xa0b: SSTORE va00, va09
    0xa0c: JUMP v3a0(0xbdf1)

    Begin block 0xbdf1
    prev=[0x9e9], succ=[]
    =================================
    0xbdf2: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x3b3
    prev=[], succ=[0x3ba, 0x3be]
    =================================
    0x3b4: v3b4 = CALLVALUE 
    0x3b5: v3b5 = ISZERO v3b4
    0x3b6: v3b6(0x3be) = CONST 
    0x3b9: JUMPI v3b6(0x3be), v3b5

    Begin block 0x3ba
    prev=[0x3b3], succ=[]
    =================================
    0x3ba: v3ba(0x0) = CONST 
    0x3bd: REVERT v3ba(0x0), v3ba(0x0)

    Begin block 0x3be
    prev=[0x3b3], succ=[0xa0d]
    =================================
    0x3bf: v3bf(0xbe12) = CONST 
    0x3c2: v3c2(0x1) = CONST 
    0x3c4: v3c4(0xa0) = CONST 
    0x3c6: v3c6(0x2) = CONST 
    0x3c8: v3c8(0x10000000000000000000000000000000000000000) = EXP v3c6(0x2), v3c4(0xa0)
    0x3c9: v3c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c8(0x10000000000000000000000000000000000000000), v3c2(0x1)
    0x3ca: v3ca(0x4) = CONST 
    0x3cc: v3cc = CALLDATALOAD v3ca(0x4)
    0x3cd: v3cd = AND v3cc, v3c9(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ce: v3ce(0xa0d) = CONST 
    0x3d1: JUMP v3ce(0xa0d)

    Begin block 0xa0d
    prev=[0x3be], succ=[0xa24, 0xa28]
    =================================
    0xa0e: va0e(0x2) = CONST 
    0xa10: va10 = SLOAD va0e(0x2)
    0xa11: va11 = CALLER 
    0xa12: va12(0x1) = CONST 
    0xa14: va14(0xa0) = CONST 
    0xa16: va16(0x2) = CONST 
    0xa18: va18(0x10000000000000000000000000000000000000000) = EXP va16(0x2), va14(0xa0)
    0xa19: va19(0xffffffffffffffffffffffffffffffffffffffff) = SUB va18(0x10000000000000000000000000000000000000000), va12(0x1)
    0xa1c: va1c = AND va19(0xffffffffffffffffffffffffffffffffffffffff), va11
    0xa1e: va1e = AND va10, va19(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1f: va1f = EQ va1e, va1c
    0xa20: va20(0xa28) = CONST 
    0xa23: JUMPI va20(0xa28), va1f

    Begin block 0xa24
    prev=[0xa0d], succ=[]
    =================================
    0xa24: va24(0x0) = CONST 
    0xa27: REVERT va24(0x0), va24(0x0)

    Begin block 0xa28
    prev=[0xa0d], succ=[0xa39, 0xa3d]
    =================================
    0xa29: va29(0x1) = CONST 
    0xa2b: va2b(0xa0) = CONST 
    0xa2d: va2d(0x2) = CONST 
    0xa2f: va2f(0x10000000000000000000000000000000000000000) = EXP va2d(0x2), va2b(0xa0)
    0xa30: va30(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2f(0x10000000000000000000000000000000000000000), va29(0x1)
    0xa32: va32 = AND v3cd, va30(0xffffffffffffffffffffffffffffffffffffffff)
    0xa33: va33 = ISZERO va32
    0xa34: va34 = ISZERO va33
    0xa35: va35(0xa3d) = CONST 
    0xa38: JUMPI va35(0xa3d), va34

    Begin block 0xa39
    prev=[0xa28], succ=[]
    =================================
    0xa39: va39(0x0) = CONST 
    0xa3c: REVERT va39(0x0), va39(0x0)

    Begin block 0xa3d
    prev=[0xa28], succ=[0xbe12]
    =================================
    0xa3e: va3e(0x2) = CONST 
    0xa40: va40 = SLOAD va3e(0x2)
    0xa41: va41(0x1) = CONST 
    0xa43: va43(0xa0) = CONST 
    0xa45: va45(0x2) = CONST 
    0xa47: va47(0x10000000000000000000000000000000000000000) = EXP va45(0x2), va43(0xa0)
    0xa48: va48(0xffffffffffffffffffffffffffffffffffffffff) = SUB va47(0x10000000000000000000000000000000000000000), va41(0x1)
    0xa4b: va4b = AND v3cd, va48(0xffffffffffffffffffffffffffffffffffffffff)
    0xa4d: va4d = AND va40, va48(0xffffffffffffffffffffffffffffffffffffffff)
    0xa4e: va4e(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xa6f: va6f(0x40) = CONST 
    0xa71: va71 = MLOAD va6f(0x40)
    0xa72: va72(0x40) = CONST 
    0xa74: va74 = MLOAD va72(0x40)
    0xa77: va77 = SUB va71, va74
    0xa79: LOG3 va74, va77, va4e(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), va4d, va4b
    0xa7a: va7a(0x2) = CONST 
    0xa7d: va7d = SLOAD va7a(0x2)
    0xa7e: va7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa93: va93(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va7e(0xffffffffffffffffffffffffffffffffffffffff)
    0xa94: va94 = AND va93(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va7d
    0xa95: va95(0x1) = CONST 
    0xa97: va97(0xa0) = CONST 
    0xa99: va99(0x2) = CONST 
    0xa9b: va9b(0x10000000000000000000000000000000000000000) = EXP va99(0x2), va97(0xa0)
    0xa9c: va9c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9b(0x10000000000000000000000000000000000000000), va95(0x1)
    0xaa0: vaa0 = AND va9c(0xffffffffffffffffffffffffffffffffffffffff), v3cd
    0xaa4: vaa4 = OR vaa0, va94
    0xaa6: SSTORE va7a(0x2), vaa4
    0xaa7: JUMP v3bf(0xbe12)

    Begin block 0xbe12
    prev=[0xa3d], succ=[]
    =================================
    0xbe13: STOP 

}

function 0x3d2(v3d2arg0) private {
    Begin block 0x3d2
    prev=[], succ=[0x422, 0xbe33]
    =================================
    0x3d3: v3d3(0x5) = CONST 
    0x3d6: v3d6 = SLOAD v3d3(0x5)
    0x3d7: v3d7(0x1) = CONST 
    0x3da: v3da(0x1) = CONST 
    0x3dc: v3dc = AND v3da(0x1), v3d6
    0x3dd: v3dd = ISZERO v3dc
    0x3de: v3de(0x100) = CONST 
    0x3e1: v3e1 = MUL v3de(0x100), v3dd
    0x3e2: v3e2 = SUB v3e1, v3d7(0x1)
    0x3e3: v3e3 = AND v3e2, v3d6
    0x3e4: v3e4(0x2) = CONST 
    0x3e7: v3e7 = DIV v3e3, v3e4(0x2)
    0x3e9: v3e9(0x1f) = CONST 
    0x3eb: v3eb = ADD v3e9(0x1f), v3e7
    0x3ec: v3ec(0x20) = CONST 
    0x3f0: v3f0 = DIV v3eb, v3ec(0x20)
    0x3f1: v3f1 = MUL v3f0, v3ec(0x20)
    0x3f2: v3f2(0x20) = CONST 
    0x3f4: v3f4 = ADD v3f2(0x20), v3f1
    0x3f5: v3f5(0x40) = CONST 
    0x3f7: v3f7 = MLOAD v3f5(0x40)
    0x3fa: v3fa = ADD v3f7, v3f4
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: MSTORE v3fb(0x40), v3fa
    0x404: MSTORE v3f7, v3e7
    0x405: v405(0x20) = CONST 
    0x407: v407 = ADD v405(0x20), v3f7
    0x40a: v40a = SLOAD v3d3(0x5)
    0x40b: v40b(0x1) = CONST 
    0x40e: v40e(0x1) = CONST 
    0x410: v410 = AND v40e(0x1), v40a
    0x411: v411 = ISZERO v410
    0x412: v412(0x100) = CONST 
    0x415: v415 = MUL v412(0x100), v411
    0x416: v416 = SUB v415, v40b(0x1)
    0x417: v417 = AND v416, v40a
    0x418: v418(0x2) = CONST 
    0x41b: v41b = DIV v417, v418(0x2)
    0x41d: v41d = ISZERO v41b
    0x41e: v41e(0xbe33) = CONST 
    0x421: JUMPI v41e(0xbe33), v41d

    Begin block 0x422
    prev=[0x3d2], succ=[0x42a, 0x43d0x3d2]
    =================================
    0x423: v423(0x1f) = CONST 
    0x425: v425 = LT v423(0x1f), v41b
    0x426: v426(0x43d) = CONST 
    0x429: JUMPI v426(0x43d), v425

    Begin block 0x42a
    prev=[0x422], succ=[0xbe5a]
    =================================
    0x42a: v42a(0x100) = CONST 
    0x42f: v42f = SLOAD v3d3(0x5)
    0x430: v430 = DIV v42f, v42a(0x100)
    0x431: v431 = MUL v430, v42a(0x100)
    0x433: MSTORE v407, v431
    0x435: v435(0x20) = CONST 
    0x437: v437 = ADD v435(0x20), v407
    0x439: v439(0xbe5a) = CONST 
    0x43c: JUMP v439(0xbe5a)

    Begin block 0xbe5a
    prev=[0x42a], succ=[]
    =================================
    0xbe61: RETURNPRIVATE v3d2arg0, v3f7, v3d2arg0

    Begin block 0x43d0x3d2
    prev=[0x422], succ=[0x44b0x3d2]
    =================================
    0x43f0x3d2: v3d243f = ADD v407, v41b
    0x4420x3d2: v3d2442(0x0) = CONST 
    0x4440x3d2: MSTORE v3d2442(0x0), v3d3(0x5)
    0x4450x3d2: v3d2445(0x20) = CONST 
    0x4470x3d2: v3d2447(0x0) = CONST 
    0x4490x3d2: v3d2449 = SHA3 v3d2447(0x0), v3d2445(0x20)
    0x2a160x3d2: v3d22a16(0x44b) = CONST 
    0x2a360x3d2: JUMP v3d22a16(0x44b)

    Begin block 0x44b0x3d2
    prev=[0x44b0x3d2, 0x43d0x3d2], succ=[0x45f0x3d2, 0x44b0x3d2]
    =================================
    0x44b0x3d2_0x0: v44b3d2_0 = PHI v407, v3d2457
    0x44b0x3d2_0x1: v44b3d2_1 = PHI v3d2449, v3d2453
    0x44d0x3d2: v3d244d = SLOAD v44b3d2_1
    0x44f0x3d2: MSTORE v44b3d2_0, v3d244d
    0x4510x3d2: v3d2451(0x1) = CONST 
    0x4530x3d2: v3d2453 = ADD v3d2451(0x1), v44b3d2_1
    0x4550x3d2: v3d2455(0x20) = CONST 
    0x4570x3d2: v3d2457 = ADD v3d2455(0x20), v44b3d2_0
    0x45a0x3d2: v3d245a = GT v3d243f, v3d2457
    0x45b0x3d2: v3d245b(0x44b) = CONST 
    0x45e0x3d2: JUMPI v3d245b(0x44b), v3d245a

    Begin block 0x45f0x3d2
    prev=[0x44b0x3d2], succ=[0xbf190x3d2]
    =================================
    0x4610x3d2: v3d2461 = SUB v3d2457, v3d243f
    0x4620x3d2: v3d2462(0x1f) = CONST 
    0x4640x3d2: v3d2464 = AND v3d2462(0x1f), v3d2461
    0x4660x3d2: v3d2466 = ADD v3d243f, v3d2464
    0x34160x3d2: v3d23416(0xbf19) = CONST 
    0x34360x3d2: JUMP v3d23416(0xbf19)

    Begin block 0xbf190x3d2
    prev=[0x45f0x3d2], succ=[]
    =================================
    0xbf200x3d2: RETURNPRIVATE v3d2arg0, v3f7, v3d2arg0

    Begin block 0xbe33
    prev=[0x3d2], succ=[]
    =================================
    0xbe3a: RETURNPRIVATE v3d2arg0, v3f7, v3d2arg0

}

function 0x5a2(v5a2arg0, v5a2arg1) private {
    Begin block 0x5a2
    prev=[], succ=[]
    =================================
    0x5a3: v5a3(0x1) = CONST 
    0x5a5: v5a5(0xa0) = CONST 
    0x5a7: v5a7(0x2) = CONST 
    0x5a9: v5a9(0x10000000000000000000000000000000000000000) = EXP v5a7(0x2), v5a5(0xa0)
    0x5aa: v5aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a9(0x10000000000000000000000000000000000000000), v5a3(0x1)
    0x5ab: v5ab = AND v5aa(0xffffffffffffffffffffffffffffffffffffffff), v5a2arg0
    0x5ac: v5ac(0x0) = CONST 
    0x5b0: MSTORE v5ac(0x0), v5ab
    0x5b1: v5b1(0xa) = CONST 
    0x5b3: v5b3(0x20) = CONST 
    0x5b5: MSTORE v5b3(0x20), v5b1(0xa)
    0x5b6: v5b6(0x40) = CONST 
    0x5b9: v5b9 = SHA3 v5ac(0x0), v5b6(0x40)
    0x5ba: v5ba = SLOAD v5b9
    0x5bc: RETURNPRIVATE v5a2arg1, v5ba

}

function 0x607(v607arg0, v607arg1, v607arg2, v607arg3, v607arg4) private {
    Begin block 0x607
    prev=[], succ=[0x6a7, 0x6ab]
    =================================
    0x608: v608(0x0) = CONST 
    0x60a: v60a(0x4) = CONST 
    0x60c: v60c(0x0) = CONST 
    0x60e: v60e(0x1) = CONST 
    0x611: v611(0x40) = CONST 
    0x613: v613 = MLOAD v611(0x40)
    0x614: v614(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000) = CONST 
    0x636: MSTORE v613, v614(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000)
    0x637: v637(0x1c) = CONST 
    0x63a: v63a = ADD v613, v637(0x1c)
    0x63e: MSTORE v63a, v607arg3
    0x63f: v63f(0x3c) = CONST 
    0x641: v641 = ADD v63f(0x3c), v613
    0x642: v642(0x40) = CONST 
    0x644: v644 = MLOAD v642(0x40)
    0x647: v647 = SUB v641, v644
    0x649: v649 = SHA3 v644, v647
    0x64d: v64d(0x40) = CONST 
    0x64f: v64f = MLOAD v64d(0x40)
    0x650: v650(0x0) = CONST 
    0x653: MSTORE v64f, v650(0x0)
    0x654: v654(0x20) = CONST 
    0x656: v656 = ADD v654(0x20), v64f
    0x657: v657(0x40) = CONST 
    0x659: MSTORE v657(0x40), v656
    0x65a: v65a(0x0) = CONST 
    0x65c: v65c(0x40) = CONST 
    0x65e: v65e = MLOAD v65c(0x40)
    0x65f: v65f(0x20) = CONST 
    0x661: v661 = ADD v65f(0x20), v65e
    0x662: MSTORE v661, v65a(0x0)
    0x663: v663(0x40) = CONST 
    0x665: v665 = MLOAD v663(0x40)
    0x668: MSTORE v665, v649
    0x669: v669(0xff) = CONST 
    0x66d: v66d = AND v607arg2, v669(0xff)
    0x66e: v66e(0x20) = CONST 
    0x672: v672 = ADD v665, v66e(0x20)
    0x676: MSTORE v672, v66d
    0x677: v677(0x40) = CONST 
    0x67b: v67b = ADD v665, v677(0x40)
    0x67f: MSTORE v67b, v607arg1
    0x680: v680(0x60) = CONST 
    0x683: v683 = ADD v665, v680(0x60)
    0x687: MSTORE v683, v607arg0
    0x688: v688(0x80) = CONST 
    0x68c: v68c = ADD v665, v688(0x80)
    0x68e: v68e = MLOAD v677(0x40)
    0x68f: v68f(0x20) = CONST 
    0x692: v692 = SUB v68e, v68f(0x20)
    0x696: v696 = SUB v68c, v68e
    0x698: v698(0x0) = CONST 
    0x69b: v69b(0x646e) = CONST 
    0x69e: v69e = GAS 
    0x69f: v69f = SUB v69e, v69b(0x646e)
    0x6a0: v6a0 = CALL v69f, v60e(0x1), v698(0x0), v68e, v696, v692, v66e(0x20)
    0x6a1: v6a1 = ISZERO v6a0
    0x6a2: v6a2 = ISZERO v6a1
    0x6a3: v6a3(0x6ab) = CONST 
    0x6a6: JUMPI v6a3(0x6ab), v6a2

    Begin block 0x6a7
    prev=[0x607], succ=[]
    =================================
    0x6a7: v6a7(0x0) = CONST 
    0x6aa: REVERT v6a7(0x0), v6a7(0x0)

    Begin block 0x6ab
    prev=[0x607], succ=[]
    =================================
    0x6ae: v6ae(0x20) = CONST 
    0x6b0: v6b0(0x40) = CONST 
    0x6b2: v6b2 = MLOAD v6b0(0x40)
    0x6b3: v6b3 = SUB v6b2, v6ae(0x20)
    0x6b4: v6b4 = MLOAD v6b3
    0x6b5: v6b5(0x1) = CONST 
    0x6b7: v6b7(0xa0) = CONST 
    0x6b9: v6b9(0x2) = CONST 
    0x6bb: v6bb(0x10000000000000000000000000000000000000000) = EXP v6b9(0x2), v6b7(0xa0)
    0x6bc: v6bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6bb(0x10000000000000000000000000000000000000000), v6b5(0x1)
    0x6bd: v6bd = AND v6bc(0xffffffffffffffffffffffffffffffffffffffff), v6b4
    0x6bf: MSTORE v60c(0x0), v6bd
    0x6c0: v6c0(0x20) = CONST 
    0x6c3: v6c3 = ADD v60c(0x0), v6c0(0x20)
    0x6c7: MSTORE v6c3, v60a(0x4)
    0x6c8: v6c8(0x40) = CONST 
    0x6ca: v6ca = ADD v6c8(0x40), v60c(0x0)
    0x6cb: v6cb(0x0) = CONST 
    0x6cd: v6cd = SHA3 v6cb(0x0), v6ca
    0x6ce: v6ce = SLOAD v6cd
    0x6cf: v6cf(0xff) = CONST 
    0x6d1: v6d1 = AND v6cf(0xff), v6ce
    0x6d9: RETURNPRIVATE v607arg4, v6d1

}

function 0x6e9(v6e9arg0) private {
    Begin block 0x6e9
    prev=[], succ=[0x739, 0xbe81]
    =================================
    0x6ea: v6ea(0x6) = CONST 
    0x6ed: v6ed = SLOAD v6ea(0x6)
    0x6ee: v6ee(0x1) = CONST 
    0x6f1: v6f1(0x1) = CONST 
    0x6f3: v6f3 = AND v6f1(0x1), v6ed
    0x6f4: v6f4 = ISZERO v6f3
    0x6f5: v6f5(0x100) = CONST 
    0x6f8: v6f8 = MUL v6f5(0x100), v6f4
    0x6f9: v6f9 = SUB v6f8, v6ee(0x1)
    0x6fa: v6fa = AND v6f9, v6ed
    0x6fb: v6fb(0x2) = CONST 
    0x6fe: v6fe = DIV v6fa, v6fb(0x2)
    0x700: v700(0x1f) = CONST 
    0x702: v702 = ADD v700(0x1f), v6fe
    0x703: v703(0x20) = CONST 
    0x707: v707 = DIV v702, v703(0x20)
    0x708: v708 = MUL v707, v703(0x20)
    0x709: v709(0x20) = CONST 
    0x70b: v70b = ADD v709(0x20), v708
    0x70c: v70c(0x40) = CONST 
    0x70e: v70e = MLOAD v70c(0x40)
    0x711: v711 = ADD v70e, v70b
    0x712: v712(0x40) = CONST 
    0x714: MSTORE v712(0x40), v711
    0x71b: MSTORE v70e, v6fe
    0x71c: v71c(0x20) = CONST 
    0x71e: v71e = ADD v71c(0x20), v70e
    0x721: v721 = SLOAD v6ea(0x6)
    0x722: v722(0x1) = CONST 
    0x725: v725(0x1) = CONST 
    0x727: v727 = AND v725(0x1), v721
    0x728: v728 = ISZERO v727
    0x729: v729(0x100) = CONST 
    0x72c: v72c = MUL v729(0x100), v728
    0x72d: v72d = SUB v72c, v722(0x1)
    0x72e: v72e = AND v72d, v721
    0x72f: v72f(0x2) = CONST 
    0x732: v732 = DIV v72e, v72f(0x2)
    0x734: v734 = ISZERO v732
    0x735: v735(0xbe81) = CONST 
    0x738: JUMPI v735(0xbe81), v734

    Begin block 0x739
    prev=[0x6e9], succ=[0x741, 0x43d0x6e9]
    =================================
    0x73a: v73a(0x1f) = CONST 
    0x73c: v73c = LT v73a(0x1f), v732
    0x73d: v73d(0x43d) = CONST 
    0x740: JUMPI v73d(0x43d), v73c

    Begin block 0x741
    prev=[0x739], succ=[0xbea8]
    =================================
    0x741: v741(0x100) = CONST 
    0x746: v746 = SLOAD v6ea(0x6)
    0x747: v747 = DIV v746, v741(0x100)
    0x748: v748 = MUL v747, v741(0x100)
    0x74a: MSTORE v71e, v748
    0x74c: v74c(0x20) = CONST 
    0x74e: v74e = ADD v74c(0x20), v71e
    0x750: v750(0xbea8) = CONST 
    0x753: JUMP v750(0xbea8)

    Begin block 0xbea8
    prev=[0x741], succ=[]
    =================================
    0xbeaf: RETURNPRIVATE v6e9arg0, v70e, v6e9arg0

    Begin block 0x43d0x6e9
    prev=[0x739], succ=[0x44b0x6e9]
    =================================
    0x43f0x6e9: v6e943f = ADD v71e, v732
    0x4420x6e9: v6e9442(0x0) = CONST 
    0x4440x6e9: MSTORE v6e9442(0x0), v6ea(0x6)
    0x4450x6e9: v6e9445(0x20) = CONST 
    0x4470x6e9: v6e9447(0x0) = CONST 
    0x4490x6e9: v6e9449 = SHA3 v6e9447(0x0), v6e9445(0x20)
    0x2a160x6e9: v6e92a16(0x44b) = CONST 
    0x2a360x6e9: JUMP v6e92a16(0x44b)

    Begin block 0x44b0x6e9
    prev=[0x44b0x6e9, 0x43d0x6e9], succ=[0x45f0x6e9, 0x44b0x6e9]
    =================================
    0x44b0x6e9_0x0: v44b6e9_0 = PHI v71e, v6e9457
    0x44b0x6e9_0x1: v44b6e9_1 = PHI v6e9449, v6e9453
    0x44d0x6e9: v6e944d = SLOAD v44b6e9_1
    0x44f0x6e9: MSTORE v44b6e9_0, v6e944d
    0x4510x6e9: v6e9451(0x1) = CONST 
    0x4530x6e9: v6e9453 = ADD v6e9451(0x1), v44b6e9_1
    0x4550x6e9: v6e9455(0x20) = CONST 
    0x4570x6e9: v6e9457 = ADD v6e9455(0x20), v44b6e9_0
    0x45a0x6e9: v6e945a = GT v6e943f, v6e9457
    0x45b0x6e9: v6e945b(0x44b) = CONST 
    0x45e0x6e9: JUMPI v6e945b(0x44b), v6e945a

    Begin block 0x45f0x6e9
    prev=[0x44b0x6e9], succ=[0xbf190x6e9]
    =================================
    0x4610x6e9: v6e9461 = SUB v6e9457, v6e943f
    0x4620x6e9: v6e9462(0x1f) = CONST 
    0x4640x6e9: v6e9464 = AND v6e9462(0x1f), v6e9461
    0x4660x6e9: v6e9466 = ADD v6e943f, v6e9464
    0x34160x6e9: v6e93416(0xbf19) = CONST 
    0x34360x6e9: JUMP v6e93416(0xbf19)

    Begin block 0xbf190x6e9
    prev=[0x45f0x6e9], succ=[]
    =================================
    0xbf200x6e9: RETURNPRIVATE v6e9arg0, v70e, v6e9arg0

    Begin block 0xbe81
    prev=[0x6e9], succ=[]
    =================================
    0xbe88: RETURNPRIVATE v6e9arg0, v70e, v6e9arg0

}

function 0x8eb(v8ebarg0, v8ebarg1, v8ebarg2) private {
    Begin block 0x8eb
    prev=[], succ=[0xbf40]
    =================================
    0x8ec: v8ec(0x0) = CONST 
    0x4816: v4816(0xbf40) = CONST 
    0x4836: JUMP v4816(0xbf40)

    Begin block 0xbf40
    prev=[0x8eb], succ=[]
    =================================
    0xbf45: RETURNPRIVATE v8ebarg2, v8ec(0x0)

}

function 0x906(v906arg0, v906arg1, v906arg2) private {
    Begin block 0x906
    prev=[], succ=[0x920, 0xbecf]
    =================================
    0x907: v907(0x3) = CONST 
    0x909: v909 = SLOAD v907(0x3)
    0x90a: v90a(0x0) = CONST 
    0x90d: v90d(0x1) = CONST 
    0x90f: v90f(0xa0) = CONST 
    0x911: v911(0x2) = CONST 
    0x913: v913(0x10000000000000000000000000000000000000000) = EXP v911(0x2), v90f(0xa0)
    0x914: v914(0xffffffffffffffffffffffffffffffffffffffff) = SUB v913(0x10000000000000000000000000000000000000000), v90d(0x1)
    0x917: v917 = AND v914(0xffffffffffffffffffffffffffffffffffffffff), v906arg0
    0x919: v919 = AND v909, v914(0xffffffffffffffffffffffffffffffffffffffff)
    0x91a: v91a = EQ v919, v917
    0x91b: v91b = ISZERO v91a
    0x91c: v91c(0xbecf) = CONST 
    0x91f: JUMPI v91c(0xbecf), v91b

    Begin block 0x920
    prev=[0x906], succ=[0xbef4]
    =================================
    0x921: v921(0x0) = CONST 
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v921(0x0)
    0x924: v924(0xbef4) = CONST 
    0x927: JUMP v924(0xbef4)

    Begin block 0xbef4
    prev=[0x920], succ=[]
    =================================
    0xbef9: RETURNPRIVATE v906arg2, v923(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)

    Begin block 0xbecf
    prev=[0x906], succ=[]
    =================================
    0xbed4: RETURNPRIVATE v906arg2, v90a(0x0)

}

function 0xaa8(vaa8arg0, vaa8arg1, vaa8arg2) private {
    Begin block 0xaa8
    prev=[], succ=[0xab6, 0xab7]
    =================================
    0xaa9: vaa9(0x0) = CONST 
    0xaad: vaad = ADD vaa8arg0, vaa8arg1
    0xab0: vab0 = LT vaad, vaa8arg1
    0xab1: vab1 = ISZERO vab0
    0xab2: vab2(0xab7) = CONST 
    0xab5: JUMPI vab2(0xab7), vab1

    Begin block 0xab6
    prev=[0xaa8], succ=[]
    =================================
    0xab6: THROW 

    Begin block 0xab7
    prev=[0xaa8], succ=[]
    =================================
    0xabd: RETURNPRIVATE vaa8arg2, vaad

}

function 0xabe(vabearg0, vabearg1, vabearg2) private {
    Begin block 0xabe
    prev=[], succ=[0xac9, 0xaca]
    =================================
    0xabf: vabf(0x0) = CONST 
    0xac3: vac3 = GT vabearg0, vabearg1
    0xac4: vac4 = ISZERO vac3
    0xac5: vac5(0xaca) = CONST 
    0xac8: JUMPI vac5(0xaca), vac4

    Begin block 0xac9
    prev=[0xabe], succ=[]
    =================================
    0xac9: THROW 

    Begin block 0xaca
    prev=[0xabe], succ=[]
    =================================
    0xacd: vacd = SUB vabearg1, vabearg0
    0xacf: RETURNPRIVATE vabearg2, vacd

}

