// ---- Gigahorse recovered facts ----
// Contract: b05_contract_042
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
    prev=[], succ=[0xd, 0x2a5ba]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1bfba: v1bfba(0x2a5ba) = CONST 
    0x1bfda: JUMPI v1bfba(0x2a5ba), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2afba]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5fefda7) = CONST 
    0x3b: v3b = EQ v34, v35(0x5fefda7)
    0x1c9ba: v1c9ba(0x2afba) = CONST 
    0x1c9da: JUMPI v1c9ba(0x2afba), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2b9ba]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x1d3ba: v1d3ba(0x2b9ba) = CONST 
    0x1d3da: JUMPI v1d3ba(0x2b9ba), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2c3ba]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x1ddba: v1ddba(0x2c3ba) = CONST 
    0x1ddda: JUMPI v1ddba(0x2c3ba), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2cdba]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x1e7ba: v1e7ba(0x2cdba) = CONST 
    0x1e7da: JUMPI v1e7ba(0x2cdba), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2d7ba]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x1f1ba: v1f1ba(0x2d7ba) = CONST 
    0x1f1da: JUMPI v1f1ba(0x2d7ba), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2e1ba]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x1fbba: v1fbba(0x2e1ba) = CONST 
    0x1fbda: JUMPI v1fbba(0x2e1ba), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2ebba]
    =================================
    0x78: v78(0x42966c68) = CONST 
    0x7d: v7d = EQ v78(0x42966c68), v34
    0x205ba: v205ba(0x2ebba) = CONST 
    0x205da: JUMPI v205ba(0x2ebba), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2f5ba]
    =================================
    0x83: v83(0x4b750334) = CONST 
    0x88: v88 = EQ v83(0x4b750334), v34
    0x20fba: v20fba(0x2f5ba) = CONST 
    0x20fda: JUMPI v20fba(0x2f5ba), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2ffba]
    =================================
    0x8e: v8e(0x70a08231) = CONST 
    0x93: v93 = EQ v8e(0x70a08231), v34
    0x219ba: v219ba(0x2ffba) = CONST 
    0x219da: JUMPI v219ba(0x2ffba), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x309ba]
    =================================
    0x99: v99(0x79c65068) = CONST 
    0x9e: v9e = EQ v99(0x79c65068), v34
    0x223ba: v223ba(0x309ba) = CONST 
    0x223da: JUMPI v223ba(0x309ba), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x313ba]
    =================================
    0xa4: va4(0x79cc6790) = CONST 
    0xa9: va9 = EQ va4(0x79cc6790), v34
    0x22dba: v22dba(0x313ba) = CONST 
    0x22dda: JUMPI v22dba(0x313ba), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x31dba]
    =================================
    0xaf: vaf(0x8620410b) = CONST 
    0xb4: vb4 = EQ vaf(0x8620410b), v34
    0x237ba: v237ba(0x31dba) = CONST 
    0x237da: JUMPI v237ba(0x31dba), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x327ba]
    =================================
    0xba: vba(0x8da5cb5b) = CONST 
    0xbf: vbf = EQ vba(0x8da5cb5b), v34
    0x241ba: v241ba(0x327ba) = CONST 
    0x241da: JUMPI v241ba(0x327ba), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x331ba]
    =================================
    0xc5: vc5(0x95d89b41) = CONST 
    0xca: vca = EQ vc5(0x95d89b41), v34
    0x24bba: v24bba(0x331ba) = CONST 
    0x24bda: JUMPI v24bba(0x331ba), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x33bba]
    =================================
    0xd0: vd0(0xa6f2ae3a) = CONST 
    0xd5: vd5 = EQ vd0(0xa6f2ae3a), v34
    0x255ba: v255ba(0x33bba) = CONST 
    0x255da: JUMPI v255ba(0x33bba), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x345ba]
    =================================
    0xdb: vdb(0xa9059cbb) = CONST 
    0xe0: ve0 = EQ vdb(0xa9059cbb), v34
    0x25fba: v25fba(0x345ba) = CONST 
    0x25fda: JUMPI v25fba(0x345ba), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x34fba]
    =================================
    0xe6: ve6(0xb414d4b6) = CONST 
    0xeb: veb = EQ ve6(0xb414d4b6), v34
    0x269ba: v269ba(0x34fba) = CONST 
    0x269da: JUMPI v269ba(0x34fba), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x359ba]
    =================================
    0xf1: vf1(0xcae9ca51) = CONST 
    0xf6: vf6 = EQ vf1(0xcae9ca51), v34
    0x273ba: v273ba(0x359ba) = CONST 
    0x273da: JUMPI v273ba(0x359ba), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x363ba]
    =================================
    0xfc: vfc(0xdd62ed3e) = CONST 
    0x101: v101 = EQ vfc(0xdd62ed3e), v34
    0x27dba: v27dba(0x363ba) = CONST 
    0x27dda: JUMPI v27dba(0x363ba), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x36dba]
    =================================
    0x107: v107(0xe4849b32) = CONST 
    0x10c: v10c = EQ v107(0xe4849b32), v34
    0x287ba: v287ba(0x36dba) = CONST 
    0x287da: JUMPI v287ba(0x36dba), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x377ba]
    =================================
    0x112: v112(0xe724529c) = CONST 
    0x117: v117 = EQ v112(0xe724529c), v34
    0x291ba: v291ba(0x377ba) = CONST 
    0x291da: JUMPI v291ba(0x377ba), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x2a5ba, 0x381ba]
    =================================
    0x11d: v11d(0xf2fde38b) = CONST 
    0x122: v122 = EQ v11d(0xf2fde38b), v34
    0x29bba: v29bba(0x381ba) = CONST 
    0x29bda: JUMPI v29bba(0x381ba), v122

    Begin block 0x2a5ba
    prev=[0x0, 0x11c], succ=[]
    =================================
    0x2a5da: v2a5da(0x127) = CONST 
    0x2a5fa: CALLPRIVATE v2a5da(0x127)

    Begin block 0x381ba
    prev=[0x11c], succ=[]
    =================================
    0x381da: v381da(0x493) = CONST 
    0x381fa: CALLPRIVATE v381da(0x493)

    Begin block 0x377ba
    prev=[0x111], succ=[]
    =================================
    0x377da: v377da(0x46d) = CONST 
    0x377fa: CALLPRIVATE v377da(0x46d)

    Begin block 0x36dba
    prev=[0x106], succ=[]
    =================================
    0x36dda: v36dda(0x455) = CONST 
    0x36dfa: CALLPRIVATE v36dda(0x455)

    Begin block 0x363ba
    prev=[0xfb], succ=[]
    =================================
    0x363da: v363da(0x42e) = CONST 
    0x363fa: CALLPRIVATE v363da(0x42e)

    Begin block 0x359ba
    prev=[0xf0], succ=[]
    =================================
    0x359da: v359da(0x3c5) = CONST 
    0x359fa: CALLPRIVATE v359da(0x3c5)

    Begin block 0x34fba
    prev=[0xe5], succ=[]
    =================================
    0x34fda: v34fda(0x3a4) = CONST 
    0x34ffa: CALLPRIVATE v34fda(0x3a4)

    Begin block 0x345ba
    prev=[0xda], succ=[]
    =================================
    0x345da: v345da(0x380) = CONST 
    0x345fa: CALLPRIVATE v345da(0x380)

    Begin block 0x33bba
    prev=[0xcf], succ=[]
    =================================
    0x33bda: v33bda(0x378) = CONST 
    0x33bfa: CALLPRIVATE v33bda(0x378)

    Begin block 0x331ba
    prev=[0xc4], succ=[]
    =================================
    0x331da: v331da(0x363) = CONST 
    0x331fa: CALLPRIVATE v331da(0x363)

    Begin block 0x327ba
    prev=[0xb9], succ=[]
    =================================
    0x327da: v327da(0x332) = CONST 
    0x327fa: CALLPRIVATE v327da(0x332)

    Begin block 0x31dba
    prev=[0xae], succ=[]
    =================================
    0x31dda: v31dda(0x31d) = CONST 
    0x31dfa: CALLPRIVATE v31dda(0x31d)

    Begin block 0x313ba
    prev=[0xa3], succ=[]
    =================================
    0x313da: v313da(0x2f9) = CONST 
    0x313fa: CALLPRIVATE v313da(0x2f9)

    Begin block 0x309ba
    prev=[0x98], succ=[]
    =================================
    0x309da: v309da(0x2d5) = CONST 
    0x309fa: CALLPRIVATE v309da(0x2d5)

    Begin block 0x2ffba
    prev=[0x8d], succ=[]
    =================================
    0x2ffda: v2ffda(0x2b4) = CONST 
    0x2fffa: CALLPRIVATE v2ffda(0x2b4)

    Begin block 0x2f5ba
    prev=[0x82], succ=[]
    =================================
    0x2f5da: v2f5da(0x29f) = CONST 
    0x2f5fa: CALLPRIVATE v2f5da(0x29f)

    Begin block 0x2ebba
    prev=[0x77], succ=[]
    =================================
    0x2ebda: v2ebda(0x287) = CONST 
    0x2ebfa: CALLPRIVATE v2ebda(0x287)

    Begin block 0x2e1ba
    prev=[0x6c], succ=[]
    =================================
    0x2e1da: v2e1da(0x25c) = CONST 
    0x2e1fa: CALLPRIVATE v2e1da(0x25c)

    Begin block 0x2d7ba
    prev=[0x61], succ=[]
    =================================
    0x2d7da: v2d7da(0x232) = CONST 
    0x2d7fa: CALLPRIVATE v2d7da(0x232)

    Begin block 0x2cdba
    prev=[0x56], succ=[]
    =================================
    0x2cdda: v2cdda(0x20b) = CONST 
    0x2cdfa: CALLPRIVATE v2cdda(0x20b)

    Begin block 0x2c3ba
    prev=[0x4b], succ=[]
    =================================
    0x2c3da: v2c3da(0x1d3) = CONST 
    0x2c3fa: CALLPRIVATE v2c3da(0x1d3)

    Begin block 0x2b9ba
    prev=[0x40], succ=[]
    =================================
    0x2b9da: v2b9da(0x149) = CONST 
    0x2b9fa: CALLPRIVATE v2b9da(0x149)

    Begin block 0x2afba
    prev=[0xd], succ=[]
    =================================
    0x2afda: v2afda(0x12c) = CONST 
    0x2affa: CALLPRIVATE v2afda(0x12c)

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
    prev=[], succ=[0x134, 0x138]
    =================================
    0x12d: v12d = CALLVALUE 
    0x12f: v12f = ISZERO v12d
    0x130: v130(0x138) = CONST 
    0x133: JUMPI v130(0x138), v12f

    Begin block 0x134
    prev=[0x12c], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

    Begin block 0x138
    prev=[0x12c], succ=[0x4b4]
    =================================
    0x13a: v13a(0xab2c) = CONST 
    0x13d: v13d(0x4) = CONST 
    0x13f: v13f = CALLDATALOAD v13d(0x4)
    0x140: v140(0x24) = CONST 
    0x142: v142 = CALLDATALOAD v140(0x24)
    0x143: v143(0x4b4) = CONST 
    0x146: JUMP v143(0x4b4)

    Begin block 0x4b4
    prev=[0x138], succ=[0x4c7, 0x4cb]
    =================================
    0x4b5: v4b5(0x0) = CONST 
    0x4b7: v4b7 = SLOAD v4b5(0x0)
    0x4b8: v4b8(0x1) = CONST 
    0x4ba: v4ba(0xa0) = CONST 
    0x4bc: v4bc(0x2) = CONST 
    0x4be: v4be(0x10000000000000000000000000000000000000000) = EXP v4bc(0x2), v4ba(0xa0)
    0x4bf: v4bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4be(0x10000000000000000000000000000000000000000), v4b8(0x1)
    0x4c0: v4c0 = AND v4bf(0xffffffffffffffffffffffffffffffffffffffff), v4b7
    0x4c1: v4c1 = CALLER 
    0x4c2: v4c2 = EQ v4c1, v4c0
    0x4c3: v4c3(0x4cb) = CONST 
    0x4c6: JUMPI v4c3(0x4cb), v4c2

    Begin block 0x4c7
    prev=[0x4b4], succ=[]
    =================================
    0x4c7: v4c7(0x0) = CONST 
    0x4ca: REVERT v4c7(0x0), v4c7(0x0)

    Begin block 0x4cb
    prev=[0x4b4], succ=[0xab2c]
    =================================
    0x4cc: v4cc(0x7) = CONST 
    0x4d1: SSTORE v4cc(0x7), v13f
    0x4d2: v4d2(0x8) = CONST 
    0x4d4: SSTORE v4d2(0x8), v142
    0x4d5: JUMP v13a(0xab2c)

    Begin block 0xab2c
    prev=[0x4cb], succ=[]
    =================================
    0xab2d: STOP 

}

function name()() public {
    Begin block 0x149
    prev=[], succ=[0x151, 0x155]
    =================================
    0x14a: v14a = CALLVALUE 
    0x14c: v14c = ISZERO v14a
    0x14d: v14d(0x155) = CONST 
    0x150: JUMPI v14d(0x155), v14c

    Begin block 0x151
    prev=[0x149], succ=[]
    =================================
    0x151: v151(0x0) = CONST 
    0x154: REVERT v151(0x0), v151(0x0)

    Begin block 0x155
    prev=[0x149], succ=[0xab4d]
    =================================
    0x157: v157(0xab4d) = CONST 
    0x15a: v15a(0x4d6) = CONST 
    0x15d: v15d_0, v15d_1 = CALLPRIVATE v15a(0x4d6), v157(0xab4d)

    Begin block 0xab4d
    prev=[0x155], succ=[0x1800x149]
    =================================
    0xab4e: vab4e(0x40) = CONST 
    0xab51: vab51 = MLOAD vab4e(0x40)
    0xab52: vab52(0x20) = CONST 
    0xab56: MSTORE vab51, vab52(0x20)
    0xab58: vab58 = MLOAD v15d_0
    0xab5b: vab5b = ADD vab51, vab52(0x20)
    0xab5c: MSTORE vab5b, vab58
    0xab5e: vab5e = MLOAD v15d_0
    0xab65: vab65 = ADD vab51, vab4e(0x40)
    0xab68: vab68 = ADD v15d_0, vab52(0x20)
    0xab6d: vab6d(0x0) = CONST 
    0xc355: vc355(0x180) = CONST 
    0xc375: JUMP vc355(0x180)

    Begin block 0x1800x149
    prev=[0xab4d, 0x1890x149], succ=[0x1890x149, 0x1980x149]
    =================================
    0x1800x149_0x0: v180149_0 = PHI vab6d(0x0), v149193
    0x1830x149: v149183 = LT v180149_0, vab5e
    0x1840x149: v149184 = ISZERO v149183
    0x1850x149: v149185(0x198) = CONST 
    0x1880x149: JUMPI v149185(0x198), v149184

    Begin block 0x1890x149
    prev=[0x1800x149], succ=[0x1800x149]
    =================================
    0x1890x149_0x0: v189149_0 = PHI vab6d(0x0), v149193
    0x18b0x149: v14918b = ADD v189149_0, vab68
    0x18c0x149: v14918c = MLOAD v14918b
    0x18f0x149: v14918f = ADD v189149_0, vab65
    0x1900x149: MSTORE v14918f, v14918c
    0x1910x149: v149191(0x20) = CONST 
    0x1930x149: v149193 = ADD v149191(0x20), v189149_0
    0x1940x149: v149194(0x180) = CONST 
    0x1970x149: JUMP v149194(0x180)

    Begin block 0x1980x149
    prev=[0x1800x149], succ=[0x1ac0x149, 0x1c50x149]
    =================================
    0x1a10x149: v1491a1 = ADD vab5e, vab65
    0x1a30x149: v1491a3(0x1f) = CONST 
    0x1a50x149: v1491a5 = AND v1491a3(0x1f), vab5e
    0x1a70x149: v1491a7 = ISZERO v1491a5
    0x1a80x149: v1491a8(0x1c5) = CONST 
    0x1ab0x149: JUMPI v1491a8(0x1c5), v1491a7

    Begin block 0x1ac0x149
    prev=[0x1980x149], succ=[0x1c50x149]
    =================================
    0x1ae0x149: v1491ae = SUB v1491a1, v1491a5
    0x1b00x149: v1491b0 = MLOAD v1491ae
    0x1b10x149: v1491b1(0x1) = CONST 
    0x1b40x149: v1491b4(0x20) = CONST 
    0x1b60x149: v1491b6 = SUB v1491b4(0x20), v1491a5
    0x1b70x149: v1491b7(0x100) = CONST 
    0x1ba0x149: v1491ba = EXP v1491b7(0x100), v1491b6
    0x1bb0x149: v1491bb = SUB v1491ba, v1491b1(0x1)
    0x1bc0x149: v1491bc = NOT v1491bb
    0x1bd0x149: v1491bd = AND v1491bc, v1491b0
    0x1bf0x149: MSTORE v1491ae, v1491bd
    0x1c00x149: v1491c0(0x20) = CONST 
    0x1c20x149: v1491c2 = ADD v1491c0(0x20), v1491ae
    0x23660x149: v1492366(0x1c5) = CONST 
    0x23860x149: JUMP v1492366(0x1c5)

    Begin block 0x1c50x149
    prev=[0x1980x149, 0x1ac0x149], succ=[]
    =================================
    0x1c50x149_0x1: v1c5149_1 = PHI v1491c2, v1491a1
    0x1cb0x149: v1491cb(0x40) = CONST 
    0x1cd0x149: v1491cd = MLOAD v1491cb(0x40)
    0x1d00x149: v1491d0 = SUB v1c5149_1, v1491cd
    0x1d20x149: RETURN v1491cd, v1491d0

}

function approve(address,uint256)() public {
    Begin block 0x1d3
    prev=[], succ=[0x1db, 0x1df]
    =================================
    0x1d4: v1d4 = CALLVALUE 
    0x1d6: v1d6 = ISZERO v1d4
    0x1d7: v1d7(0x1df) = CONST 
    0x1da: JUMPI v1d7(0x1df), v1d6

    Begin block 0x1db
    prev=[0x1d3], succ=[]
    =================================
    0x1db: v1db(0x0) = CONST 
    0x1de: REVERT v1db(0x0), v1db(0x0)

    Begin block 0x1df
    prev=[0x1d3], succ=[0xc395]
    =================================
    0x1e1: v1e1(0xc395) = CONST 
    0x1e4: v1e4(0x1) = CONST 
    0x1e6: v1e6(0xa0) = CONST 
    0x1e8: v1e8(0x2) = CONST 
    0x1ea: v1ea(0x10000000000000000000000000000000000000000) = EXP v1e8(0x2), v1e6(0xa0)
    0x1eb: v1eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ea(0x10000000000000000000000000000000000000000), v1e4(0x1)
    0x1ec: v1ec(0x4) = CONST 
    0x1ee: v1ee = CALLDATALOAD v1ec(0x4)
    0x1ef: v1ef = AND v1ee, v1eb(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f0: v1f0(0x24) = CONST 
    0x1f2: v1f2 = CALLDATALOAD v1f0(0x24)
    0x1f3: v1f3(0x563) = CONST 
    0x1f6: v1f6_0 = CALLPRIVATE v1f3(0x563), v1f2, v1ef, v1e1(0xc395)

    Begin block 0xc395
    prev=[0x1df], succ=[]
    =================================
    0xc396: vc396(0x40) = CONST 
    0xc399: vc399 = MLOAD vc396(0x40)
    0xc39b: vc39b = ISZERO v1f6_0
    0xc39c: vc39c = ISZERO vc39b
    0xc39e: MSTORE vc399, vc39c
    0xc39f: vc39f = MLOAD vc396(0x40)
    0xc3a3: vc3a3 = SUB vc399, vc39f
    0xc3a4: vc3a4(0x20) = CONST 
    0xc3a6: vc3a6 = ADD vc3a4(0x20), vc3a3
    0xc3a8: RETURN vc39f, vc3a6

}

function totalSupply()() public {
    Begin block 0x20b
    prev=[], succ=[0x213, 0x217]
    =================================
    0x20c: v20c = CALLVALUE 
    0x20e: v20e = ISZERO v20c
    0x20f: v20f(0x217) = CONST 
    0x212: JUMPI v20f(0x217), v20e

    Begin block 0x213
    prev=[0x20b], succ=[]
    =================================
    0x213: v213(0x0) = CONST 
    0x216: REVERT v213(0x0), v213(0x0)

    Begin block 0x217
    prev=[0x20b], succ=[0x5c9]
    =================================
    0x219: v219(0xc3c8) = CONST 
    0x21c: v21c(0x5c9) = CONST 
    0x21f: JUMP v21c(0x5c9)

    Begin block 0x5c9
    prev=[0x217], succ=[0xc3c8]
    =================================
    0x5ca: v5ca(0x4) = CONST 
    0x5cc: v5cc = SLOAD v5ca(0x4)
    0x5ce: JUMP v219(0xc3c8)

    Begin block 0xc3c8
    prev=[0x5c9], succ=[]
    =================================
    0xc3c9: vc3c9(0x40) = CONST 
    0xc3cc: vc3cc = MLOAD vc3c9(0x40)
    0xc3cf: MSTORE vc3cc, v5cc
    0xc3d0: vc3d0 = MLOAD vc3c9(0x40)
    0xc3d4: vc3d4 = SUB vc3cc, vc3d0
    0xc3d5: vc3d5(0x20) = CONST 
    0xc3d7: vc3d7 = ADD vc3d5(0x20), vc3d4
    0xc3d9: RETURN vc3d0, vc3d7

}

function transferFrom(address,address,uint256)() public {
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
    prev=[0x232], succ=[0x5cf]
    =================================
    0x240: v240(0xc3f9) = CONST 
    0x243: v243(0x1) = CONST 
    0x245: v245(0xa0) = CONST 
    0x247: v247(0x2) = CONST 
    0x249: v249(0x10000000000000000000000000000000000000000) = EXP v247(0x2), v245(0xa0)
    0x24a: v24a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v249(0x10000000000000000000000000000000000000000), v243(0x1)
    0x24b: v24b(0x4) = CONST 
    0x24d: v24d = CALLDATALOAD v24b(0x4)
    0x24f: v24f = AND v24a(0xffffffffffffffffffffffffffffffffffffffff), v24d
    0x251: v251(0x24) = CONST 
    0x253: v253 = CALLDATALOAD v251(0x24)
    0x254: v254 = AND v253, v24a(0xffffffffffffffffffffffffffffffffffffffff)
    0x255: v255(0x44) = CONST 
    0x257: v257 = CALLDATALOAD v255(0x44)
    0x258: v258(0x5cf) = CONST 
    0x25b: JUMP v258(0x5cf)

    Begin block 0x5cf
    prev=[0x23e], succ=[0x5fb, 0x5ff]
    =================================
    0x5d0: v5d0(0x1) = CONST 
    0x5d2: v5d2(0xa0) = CONST 
    0x5d4: v5d4(0x2) = CONST 
    0x5d6: v5d6(0x10000000000000000000000000000000000000000) = EXP v5d4(0x2), v5d2(0xa0)
    0x5d7: v5d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d6(0x10000000000000000000000000000000000000000), v5d0(0x1)
    0x5d9: v5d9 = AND v24f, v5d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x5da: v5da(0x0) = CONST 
    0x5de: MSTORE v5da(0x0), v5d9
    0x5df: v5df(0x6) = CONST 
    0x5e1: v5e1(0x20) = CONST 
    0x5e5: MSTORE v5e1(0x20), v5df(0x6)
    0x5e6: v5e6(0x40) = CONST 
    0x5ea: v5ea = SHA3 v5da(0x0), v5e6(0x40)
    0x5eb: v5eb = CALLER 
    0x5ed: MSTORE v5da(0x0), v5eb
    0x5f0: MSTORE v5e1(0x20), v5ea
    0x5f2: v5f2 = SHA3 v5da(0x0), v5e6(0x40)
    0x5f3: v5f3 = SLOAD v5f2
    0x5f5: v5f5 = GT v257, v5f3
    0x5f6: v5f6 = ISZERO v5f5
    0x5f7: v5f7(0x5ff) = CONST 
    0x5fa: JUMPI v5f7(0x5ff), v5f6

    Begin block 0x5fb
    prev=[0x5cf], succ=[]
    =================================
    0x5fb: v5fb(0x0) = CONST 
    0x5fe: REVERT v5fb(0x0), v5fb(0x0)

    Begin block 0x5ff
    prev=[0x5cf], succ=[0x634]
    =================================
    0x600: v600(0x1) = CONST 
    0x602: v602(0xa0) = CONST 
    0x604: v604(0x2) = CONST 
    0x606: v606(0x10000000000000000000000000000000000000000) = EXP v604(0x2), v602(0xa0)
    0x607: v607(0xffffffffffffffffffffffffffffffffffffffff) = SUB v606(0x10000000000000000000000000000000000000000), v600(0x1)
    0x609: v609 = AND v24f, v607(0xffffffffffffffffffffffffffffffffffffffff)
    0x60a: v60a(0x0) = CONST 
    0x60e: MSTORE v60a(0x0), v609
    0x60f: v60f(0x6) = CONST 
    0x611: v611(0x20) = CONST 
    0x615: MSTORE v611(0x20), v60f(0x6)
    0x616: v616(0x40) = CONST 
    0x61a: v61a = SHA3 v60a(0x0), v616(0x40)
    0x61b: v61b = CALLER 
    0x61d: MSTORE v60a(0x0), v61b
    0x620: MSTORE v611(0x20), v61a
    0x622: v622 = SHA3 v60a(0x0), v616(0x40)
    0x624: v624 = SLOAD v622
    0x627: v627 = SUB v624, v257
    0x629: SSTORE v622, v627
    0x62a: v62a(0x634) = CONST 
    0x630: v630(0xb61) = CONST 
    0x633: CALLPRIVATE v630(0xb61), v257, v254, v24f, v62a(0x634)

    Begin block 0x634
    prev=[0x5ff], succ=[0xc3f9]
    =================================
    0x636: v636(0x1) = CONST 
    0x63d: JUMP v240(0xc3f9)

    Begin block 0xc3f9
    prev=[0x634], succ=[]
    =================================
    0xc3fa: vc3fa(0x40) = CONST 
    0xc3fd: vc3fd = MLOAD vc3fa(0x40)
    0xc3ff: vc3ff = ISZERO v636(0x1)
    0xc400: vc400 = ISZERO vc3ff
    0xc402: MSTORE vc3fd, vc400
    0xc403: vc403 = MLOAD vc3fa(0x40)
    0xc407: vc407 = SUB vc3fd, vc403
    0xc408: vc408(0x20) = CONST 
    0xc40a: vc40a = ADD vc408(0x20), vc407
    0xc40c: RETURN vc403, vc40a

}

function decimals()() public {
    Begin block 0x25c
    prev=[], succ=[0x264, 0x268]
    =================================
    0x25d: v25d = CALLVALUE 
    0x25f: v25f = ISZERO v25d
    0x260: v260(0x268) = CONST 
    0x263: JUMPI v260(0x268), v25f

    Begin block 0x264
    prev=[0x25c], succ=[]
    =================================
    0x264: v264(0x0) = CONST 
    0x267: REVERT v264(0x0), v264(0x0)

    Begin block 0x268
    prev=[0x25c], succ=[0x63e]
    =================================
    0x26a: v26a(0x271) = CONST 
    0x26d: v26d(0x63e) = CONST 
    0x270: JUMP v26d(0x63e)

    Begin block 0x63e
    prev=[0x268], succ=[0x271]
    =================================
    0x63f: v63f(0x3) = CONST 
    0x641: v641 = SLOAD v63f(0x3)
    0x642: v642(0xff) = CONST 
    0x644: v644 = AND v642(0xff), v641
    0x646: JUMP v26a(0x271)

    Begin block 0x271
    prev=[0x63e], succ=[]
    =================================
    0x272: v272(0x40) = CONST 
    0x275: v275 = MLOAD v272(0x40)
    0x276: v276(0xff) = CONST 
    0x27a: v27a = AND v644, v276(0xff)
    0x27c: MSTORE v275, v27a
    0x27d: v27d = MLOAD v272(0x40)
    0x281: v281 = SUB v275, v27d
    0x282: v282(0x20) = CONST 
    0x284: v284 = ADD v282(0x20), v281
    0x286: RETURN v27d, v284

}

function burn(uint256)() public {
    Begin block 0x287
    prev=[], succ=[0x28f, 0x293]
    =================================
    0x288: v288 = CALLVALUE 
    0x28a: v28a = ISZERO v288
    0x28b: v28b(0x293) = CONST 
    0x28e: JUMPI v28b(0x293), v28a

    Begin block 0x28f
    prev=[0x287], succ=[]
    =================================
    0x28f: v28f(0x0) = CONST 
    0x292: REVERT v28f(0x0), v28f(0x0)

    Begin block 0x293
    prev=[0x287], succ=[0x647]
    =================================
    0x295: v295(0xc42c) = CONST 
    0x298: v298(0x4) = CONST 
    0x29a: v29a = CALLDATALOAD v298(0x4)
    0x29b: v29b(0x647) = CONST 
    0x29e: JUMP v29b(0x647)

    Begin block 0x647
    prev=[0x293], succ=[0x65f, 0x663]
    =================================
    0x648: v648 = CALLER 
    0x649: v649(0x0) = CONST 
    0x64d: MSTORE v649(0x0), v648
    0x64e: v64e(0x5) = CONST 
    0x650: v650(0x20) = CONST 
    0x652: MSTORE v650(0x20), v64e(0x5)
    0x653: v653(0x40) = CONST 
    0x656: v656 = SHA3 v649(0x0), v653(0x40)
    0x657: v657 = SLOAD v656
    0x659: v659 = GT v29a, v657
    0x65a: v65a = ISZERO v659
    0x65b: v65b(0x663) = CONST 
    0x65e: JUMPI v65b(0x663), v65a

    Begin block 0x65f
    prev=[0x647], succ=[]
    =================================
    0x65f: v65f(0x0) = CONST 
    0x662: REVERT v65f(0x0), v65f(0x0)

    Begin block 0x663
    prev=[0x647], succ=[0xc42c]
    =================================
    0x664: v664 = CALLER 
    0x665: v665(0x0) = CONST 
    0x669: MSTORE v665(0x0), v664
    0x66a: v66a(0x5) = CONST 
    0x66c: v66c(0x20) = CONST 
    0x670: MSTORE v66c(0x20), v66a(0x5)
    0x671: v671(0x40) = CONST 
    0x676: v676 = SHA3 v665(0x0), v671(0x40)
    0x678: v678 = SLOAD v676
    0x67b: v67b = SUB v678, v29a
    0x67d: SSTORE v676, v67b
    0x67e: v67e(0x4) = CONST 
    0x681: v681 = SLOAD v67e(0x4)
    0x684: v684 = SUB v681, v29a
    0x686: SSTORE v67e(0x4), v684
    0x688: v688 = MLOAD v671(0x40)
    0x68b: MSTORE v688, v29a
    0x68d: v68d = MLOAD v671(0x40)
    0x68e: v68e(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x6b2: v6b2 = SUB v688, v68d
    0x6b5: v6b5 = ADD v66c(0x20), v6b2
    0x6b7: LOG2 v68d, v6b5, v68e(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v664
    0x6b9: v6b9(0x1) = CONST 
    0x6be: JUMP v295(0xc42c)

    Begin block 0xc42c
    prev=[0x663], succ=[]
    =================================
    0xc42d: vc42d(0x40) = CONST 
    0xc430: vc430 = MLOAD vc42d(0x40)
    0xc432: vc432 = ISZERO v6b9(0x1)
    0xc433: vc433 = ISZERO vc432
    0xc435: MSTORE vc430, vc433
    0xc436: vc436 = MLOAD vc42d(0x40)
    0xc43a: vc43a = SUB vc430, vc436
    0xc43b: vc43b(0x20) = CONST 
    0xc43d: vc43d = ADD vc43b(0x20), vc43a
    0xc43f: RETURN vc436, vc43d

}

function sellPrice()() public {
    Begin block 0x29f
    prev=[], succ=[0x2a7, 0x2ab]
    =================================
    0x2a0: v2a0 = CALLVALUE 
    0x2a2: v2a2 = ISZERO v2a0
    0x2a3: v2a3(0x2ab) = CONST 
    0x2a6: JUMPI v2a3(0x2ab), v2a2

    Begin block 0x2a7
    prev=[0x29f], succ=[]
    =================================
    0x2a7: v2a7(0x0) = CONST 
    0x2aa: REVERT v2a7(0x0), v2a7(0x0)

    Begin block 0x2ab
    prev=[0x29f], succ=[0x6bf]
    =================================
    0x2ad: v2ad(0xc45f) = CONST 
    0x2b0: v2b0(0x6bf) = CONST 
    0x2b3: JUMP v2b0(0x6bf)

    Begin block 0x6bf
    prev=[0x2ab], succ=[0xc45f]
    =================================
    0x6c0: v6c0(0x7) = CONST 
    0x6c2: v6c2 = SLOAD v6c0(0x7)
    0x6c4: JUMP v2ad(0xc45f)

    Begin block 0xc45f
    prev=[0x6bf], succ=[]
    =================================
    0xc460: vc460(0x40) = CONST 
    0xc463: vc463 = MLOAD vc460(0x40)
    0xc466: MSTORE vc463, v6c2
    0xc467: vc467 = MLOAD vc460(0x40)
    0xc46b: vc46b = SUB vc463, vc467
    0xc46c: vc46c(0x20) = CONST 
    0xc46e: vc46e = ADD vc46c(0x20), vc46b
    0xc470: RETURN vc467, vc46e

}

function balanceOf(address)() public {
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
    prev=[0x2b4], succ=[0x6c5]
    =================================
    0x2c2: v2c2(0xc490) = CONST 
    0x2c5: v2c5(0x1) = CONST 
    0x2c7: v2c7(0xa0) = CONST 
    0x2c9: v2c9(0x2) = CONST 
    0x2cb: v2cb(0x10000000000000000000000000000000000000000) = EXP v2c9(0x2), v2c7(0xa0)
    0x2cc: v2cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cb(0x10000000000000000000000000000000000000000), v2c5(0x1)
    0x2cd: v2cd(0x4) = CONST 
    0x2cf: v2cf = CALLDATALOAD v2cd(0x4)
    0x2d0: v2d0 = AND v2cf, v2cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d1: v2d1(0x6c5) = CONST 
    0x2d4: JUMP v2d1(0x6c5)

    Begin block 0x6c5
    prev=[0x2c0], succ=[0xc490]
    =================================
    0x6c6: v6c6(0x5) = CONST 
    0x6c8: v6c8(0x20) = CONST 
    0x6ca: MSTORE v6c8(0x20), v6c6(0x5)
    0x6cb: v6cb(0x0) = CONST 
    0x6cf: MSTORE v6cb(0x0), v2d0
    0x6d0: v6d0(0x40) = CONST 
    0x6d3: v6d3 = SHA3 v6cb(0x0), v6d0(0x40)
    0x6d4: v6d4 = SLOAD v6d3
    0x6d6: JUMP v2c2(0xc490)

    Begin block 0xc490
    prev=[0x6c5], succ=[]
    =================================
    0xc491: vc491(0x40) = CONST 
    0xc494: vc494 = MLOAD vc491(0x40)
    0xc497: MSTORE vc494, v6d4
    0xc498: vc498 = MLOAD vc491(0x40)
    0xc49c: vc49c = SUB vc494, vc498
    0xc49d: vc49d(0x20) = CONST 
    0xc49f: vc49f = ADD vc49d(0x20), vc49c
    0xc4a1: RETURN vc498, vc49f

}

function mintToken(address,uint256)() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dd, 0x2e1]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d8: v2d8 = ISZERO v2d6
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x2d5], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x2d5], succ=[0x6d7]
    =================================
    0x2e3: v2e3(0xc4c1) = CONST 
    0x2e6: v2e6(0x1) = CONST 
    0x2e8: v2e8(0xa0) = CONST 
    0x2ea: v2ea(0x2) = CONST 
    0x2ec: v2ec(0x10000000000000000000000000000000000000000) = EXP v2ea(0x2), v2e8(0xa0)
    0x2ed: v2ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ec(0x10000000000000000000000000000000000000000), v2e6(0x1)
    0x2ee: v2ee(0x4) = CONST 
    0x2f0: v2f0 = CALLDATALOAD v2ee(0x4)
    0x2f1: v2f1 = AND v2f0, v2ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f2: v2f2(0x24) = CONST 
    0x2f4: v2f4 = CALLDATALOAD v2f2(0x24)
    0x2f5: v2f5(0x6d7) = CONST 
    0x2f8: JUMP v2f5(0x6d7)

    Begin block 0x6d7
    prev=[0x2e1], succ=[0x6ea, 0x6ee]
    =================================
    0x6d8: v6d8(0x0) = CONST 
    0x6da: v6da = SLOAD v6d8(0x0)
    0x6db: v6db(0x1) = CONST 
    0x6dd: v6dd(0xa0) = CONST 
    0x6df: v6df(0x2) = CONST 
    0x6e1: v6e1(0x10000000000000000000000000000000000000000) = EXP v6df(0x2), v6dd(0xa0)
    0x6e2: v6e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e1(0x10000000000000000000000000000000000000000), v6db(0x1)
    0x6e3: v6e3 = AND v6e2(0xffffffffffffffffffffffffffffffffffffffff), v6da
    0x6e4: v6e4 = CALLER 
    0x6e5: v6e5 = EQ v6e4, v6e3
    0x6e6: v6e6(0x6ee) = CONST 
    0x6e9: JUMPI v6e6(0x6ee), v6e5

    Begin block 0x6ea
    prev=[0x6d7], succ=[]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ed: REVERT v6ea(0x0), v6ea(0x0)

    Begin block 0x6ee
    prev=[0x6d7], succ=[0xc4c1]
    =================================
    0x6ef: v6ef(0x1) = CONST 
    0x6f1: v6f1(0xa0) = CONST 
    0x6f3: v6f3(0x2) = CONST 
    0x6f5: v6f5(0x10000000000000000000000000000000000000000) = EXP v6f3(0x2), v6f1(0xa0)
    0x6f6: v6f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f5(0x10000000000000000000000000000000000000000), v6ef(0x1)
    0x6f8: v6f8 = AND v2f1, v6f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x6f9: v6f9(0x0) = CONST 
    0x6fd: MSTORE v6f9(0x0), v6f8
    0x6fe: v6fe(0x5) = CONST 
    0x700: v700(0x20) = CONST 
    0x704: MSTORE v700(0x20), v6fe(0x5)
    0x705: v705(0x40) = CONST 
    0x709: v709 = SHA3 v6f9(0x0), v705(0x40)
    0x70b: v70b = SLOAD v709
    0x70d: v70d = ADD v2f4, v70b
    0x70f: SSTORE v709, v70d
    0x710: v710(0x4) = CONST 
    0x713: v713 = SLOAD v710(0x4)
    0x715: v715 = ADD v2f4, v713
    0x717: SSTORE v710(0x4), v715
    0x719: v719 = MLOAD v705(0x40)
    0x71c: MSTORE v719, v2f4
    0x71e: v71e = MLOAD v705(0x40)
    0x71f: v71f = ADDRESS 
    0x722: v722(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x746: v746 = SUB v719, v71e
    0x747: v747 = ADD v746, v700(0x20)
    0x749: LOG3 v71e, v747, v722(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v6f9(0x0), v71f
    0x74a: v74a(0x40) = CONST 
    0x74d: v74d = MLOAD v74a(0x40)
    0x750: MSTORE v74d, v2f4
    0x752: v752 = MLOAD v74a(0x40)
    0x753: v753(0x1) = CONST 
    0x755: v755(0xa0) = CONST 
    0x757: v757(0x2) = CONST 
    0x759: v759(0x10000000000000000000000000000000000000000) = EXP v757(0x2), v755(0xa0)
    0x75a: v75a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v759(0x10000000000000000000000000000000000000000), v753(0x1)
    0x75c: v75c = AND v2f1, v75a(0xffffffffffffffffffffffffffffffffffffffff)
    0x75e: v75e = ADDRESS 
    0x760: v760(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x784: v784 = SUB v74d, v752
    0x785: v785(0x20) = CONST 
    0x787: v787 = ADD v785(0x20), v784
    0x789: LOG3 v752, v787, v760(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v75e, v75c
    0x78c: JUMP v2e3(0xc4c1)

    Begin block 0xc4c1
    prev=[0x6ee], succ=[]
    =================================
    0xc4c2: STOP 

}

function burnFrom(address,uint256)() public {
    Begin block 0x2f9
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fa: v2fa = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fa
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2f9], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2f9], succ=[0x78d]
    =================================
    0x307: v307(0xc4e2) = CONST 
    0x30a: v30a(0x1) = CONST 
    0x30c: v30c(0xa0) = CONST 
    0x30e: v30e(0x2) = CONST 
    0x310: v310(0x10000000000000000000000000000000000000000) = EXP v30e(0x2), v30c(0xa0)
    0x311: v311(0xffffffffffffffffffffffffffffffffffffffff) = SUB v310(0x10000000000000000000000000000000000000000), v30a(0x1)
    0x312: v312(0x4) = CONST 
    0x314: v314 = CALLDATALOAD v312(0x4)
    0x315: v315 = AND v314, v311(0xffffffffffffffffffffffffffffffffffffffff)
    0x316: v316(0x24) = CONST 
    0x318: v318 = CALLDATALOAD v316(0x24)
    0x319: v319(0x78d) = CONST 
    0x31c: JUMP v319(0x78d)

    Begin block 0x78d
    prev=[0x305], succ=[0x7ae, 0x7b2]
    =================================
    0x78e: v78e(0x1) = CONST 
    0x790: v790(0xa0) = CONST 
    0x792: v792(0x2) = CONST 
    0x794: v794(0x10000000000000000000000000000000000000000) = EXP v792(0x2), v790(0xa0)
    0x795: v795(0xffffffffffffffffffffffffffffffffffffffff) = SUB v794(0x10000000000000000000000000000000000000000), v78e(0x1)
    0x797: v797 = AND v315, v795(0xffffffffffffffffffffffffffffffffffffffff)
    0x798: v798(0x0) = CONST 
    0x79c: MSTORE v798(0x0), v797
    0x79d: v79d(0x5) = CONST 
    0x79f: v79f(0x20) = CONST 
    0x7a1: MSTORE v79f(0x20), v79d(0x5)
    0x7a2: v7a2(0x40) = CONST 
    0x7a5: v7a5 = SHA3 v798(0x0), v7a2(0x40)
    0x7a6: v7a6 = SLOAD v7a5
    0x7a8: v7a8 = GT v318, v7a6
    0x7a9: v7a9 = ISZERO v7a8
    0x7aa: v7aa(0x7b2) = CONST 
    0x7ad: JUMPI v7aa(0x7b2), v7a9

    Begin block 0x7ae
    prev=[0x78d], succ=[]
    =================================
    0x7ae: v7ae(0x0) = CONST 
    0x7b1: REVERT v7ae(0x0), v7ae(0x0)

    Begin block 0x7b2
    prev=[0x78d], succ=[0x7de, 0x7e2]
    =================================
    0x7b3: v7b3(0x1) = CONST 
    0x7b5: v7b5(0xa0) = CONST 
    0x7b7: v7b7(0x2) = CONST 
    0x7b9: v7b9(0x10000000000000000000000000000000000000000) = EXP v7b7(0x2), v7b5(0xa0)
    0x7ba: v7ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b9(0x10000000000000000000000000000000000000000), v7b3(0x1)
    0x7bc: v7bc = AND v315, v7ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x7bd: v7bd(0x0) = CONST 
    0x7c1: MSTORE v7bd(0x0), v7bc
    0x7c2: v7c2(0x6) = CONST 
    0x7c4: v7c4(0x20) = CONST 
    0x7c8: MSTORE v7c4(0x20), v7c2(0x6)
    0x7c9: v7c9(0x40) = CONST 
    0x7cd: v7cd = SHA3 v7bd(0x0), v7c9(0x40)
    0x7ce: v7ce = CALLER 
    0x7d0: MSTORE v7bd(0x0), v7ce
    0x7d3: MSTORE v7c4(0x20), v7cd
    0x7d5: v7d5 = SHA3 v7bd(0x0), v7c9(0x40)
    0x7d6: v7d6 = SLOAD v7d5
    0x7d8: v7d8 = GT v318, v7d6
    0x7d9: v7d9 = ISZERO v7d8
    0x7da: v7da(0x7e2) = CONST 
    0x7dd: JUMPI v7da(0x7e2), v7d9

    Begin block 0x7de
    prev=[0x7b2], succ=[]
    =================================
    0x7de: v7de(0x0) = CONST 
    0x7e1: REVERT v7de(0x0), v7de(0x0)

    Begin block 0x7e2
    prev=[0x7b2], succ=[0xc4e2]
    =================================
    0x7e3: v7e3(0x1) = CONST 
    0x7e5: v7e5(0xa0) = CONST 
    0x7e7: v7e7(0x2) = CONST 
    0x7e9: v7e9(0x10000000000000000000000000000000000000000) = EXP v7e7(0x2), v7e5(0xa0)
    0x7ea: v7ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e9(0x10000000000000000000000000000000000000000), v7e3(0x1)
    0x7ec: v7ec = AND v315, v7ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ed: v7ed(0x0) = CONST 
    0x7f1: MSTORE v7ed(0x0), v7ec
    0x7f2: v7f2(0x5) = CONST 
    0x7f4: v7f4(0x20) = CONST 
    0x7f8: MSTORE v7f4(0x20), v7f2(0x5)
    0x7f9: v7f9(0x40) = CONST 
    0x7fd: v7fd = SHA3 v7ed(0x0), v7f9(0x40)
    0x7ff: v7ff = SLOAD v7fd
    0x802: v802 = SUB v7ff, v318
    0x804: SSTORE v7fd, v802
    0x805: v805(0x6) = CONST 
    0x808: MSTORE v7f4(0x20), v805(0x6)
    0x80b: v80b = SHA3 v7ed(0x0), v7f9(0x40)
    0x80c: v80c = CALLER 
    0x80e: MSTORE v7ed(0x0), v80c
    0x810: MSTORE v7f4(0x20), v80b
    0x814: v814 = SHA3 v7ed(0x0), v7f9(0x40)
    0x816: v816 = SLOAD v814
    0x819: v819 = SUB v816, v318
    0x81b: SSTORE v814, v819
    0x81c: v81c(0x4) = CONST 
    0x81f: v81f = SLOAD v81c(0x4)
    0x822: v822 = SUB v81f, v318
    0x824: SSTORE v81c(0x4), v822
    0x826: v826 = MLOAD v7f9(0x40)
    0x829: MSTORE v826, v318
    0x82b: v82b = MLOAD v7f9(0x40)
    0x82c: v82c(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x850: v850 = SUB v826, v82b
    0x853: v853 = ADD v7f4(0x20), v850
    0x855: LOG2 v82b, v853, v82c(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v7ec
    0x857: v857(0x1) = CONST 
    0x85d: JUMP v307(0xc4e2)

    Begin block 0xc4e2
    prev=[0x7e2], succ=[]
    =================================
    0xc4e3: vc4e3(0x40) = CONST 
    0xc4e6: vc4e6 = MLOAD vc4e3(0x40)
    0xc4e8: vc4e8 = ISZERO v857(0x1)
    0xc4e9: vc4e9 = ISZERO vc4e8
    0xc4eb: MSTORE vc4e6, vc4e9
    0xc4ec: vc4ec = MLOAD vc4e3(0x40)
    0xc4f0: vc4f0 = SUB vc4e6, vc4ec
    0xc4f1: vc4f1(0x20) = CONST 
    0xc4f3: vc4f3 = ADD vc4f1(0x20), vc4f0
    0xc4f5: RETURN vc4ec, vc4f3

}

function buyPrice()() public {
    Begin block 0x31d
    prev=[], succ=[0x325, 0x329]
    =================================
    0x31e: v31e = CALLVALUE 
    0x320: v320 = ISZERO v31e
    0x321: v321(0x329) = CONST 
    0x324: JUMPI v321(0x329), v320

    Begin block 0x325
    prev=[0x31d], succ=[]
    =================================
    0x325: v325(0x0) = CONST 
    0x328: REVERT v325(0x0), v325(0x0)

    Begin block 0x329
    prev=[0x31d], succ=[0x85e]
    =================================
    0x32b: v32b(0xc515) = CONST 
    0x32e: v32e(0x85e) = CONST 
    0x331: JUMP v32e(0x85e)

    Begin block 0x85e
    prev=[0x329], succ=[0xc515]
    =================================
    0x85f: v85f(0x8) = CONST 
    0x861: v861 = SLOAD v85f(0x8)
    0x863: JUMP v32b(0xc515)

    Begin block 0xc515
    prev=[0x85e], succ=[]
    =================================
    0xc516: vc516(0x40) = CONST 
    0xc519: vc519 = MLOAD vc516(0x40)
    0xc51c: MSTORE vc519, v861
    0xc51d: vc51d = MLOAD vc516(0x40)
    0xc521: vc521 = SUB vc519, vc51d
    0xc522: vc522(0x20) = CONST 
    0xc524: vc524 = ADD vc522(0x20), vc521
    0xc526: RETURN vc51d, vc524

}

function owner()() public {
    Begin block 0x332
    prev=[], succ=[0x33a, 0x33e]
    =================================
    0x333: v333 = CALLVALUE 
    0x335: v335 = ISZERO v333
    0x336: v336(0x33e) = CONST 
    0x339: JUMPI v336(0x33e), v335

    Begin block 0x33a
    prev=[0x332], succ=[]
    =================================
    0x33a: v33a(0x0) = CONST 
    0x33d: REVERT v33a(0x0), v33a(0x0)

    Begin block 0x33e
    prev=[0x332], succ=[0x864]
    =================================
    0x340: v340(0x347) = CONST 
    0x343: v343(0x864) = CONST 
    0x346: JUMP v343(0x864)

    Begin block 0x864
    prev=[0x33e], succ=[0x347]
    =================================
    0x865: v865(0x0) = CONST 
    0x867: v867 = SLOAD v865(0x0)
    0x868: v868(0x1) = CONST 
    0x86a: v86a(0xa0) = CONST 
    0x86c: v86c(0x2) = CONST 
    0x86e: v86e(0x10000000000000000000000000000000000000000) = EXP v86c(0x2), v86a(0xa0)
    0x86f: v86f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v86e(0x10000000000000000000000000000000000000000), v868(0x1)
    0x870: v870 = AND v86f(0xffffffffffffffffffffffffffffffffffffffff), v867
    0x872: JUMP v340(0x347)

    Begin block 0x347
    prev=[0x864], succ=[]
    =================================
    0x348: v348(0x40) = CONST 
    0x34b: v34b = MLOAD v348(0x40)
    0x34c: v34c(0x1) = CONST 
    0x34e: v34e(0xa0) = CONST 
    0x350: v350(0x2) = CONST 
    0x352: v352(0x10000000000000000000000000000000000000000) = EXP v350(0x2), v34e(0xa0)
    0x353: v353(0xffffffffffffffffffffffffffffffffffffffff) = SUB v352(0x10000000000000000000000000000000000000000), v34c(0x1)
    0x356: v356 = AND v870, v353(0xffffffffffffffffffffffffffffffffffffffff)
    0x358: MSTORE v34b, v356
    0x359: v359 = MLOAD v348(0x40)
    0x35d: v35d = SUB v34b, v359
    0x35e: v35e(0x20) = CONST 
    0x360: v360 = ADD v35e(0x20), v35d
    0x362: RETURN v359, v360

}

function symbol()() public {
    Begin block 0x363
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x364: v364 = CALLVALUE 
    0x366: v366 = ISZERO v364
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x363], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x363], succ=[0xc546]
    =================================
    0x371: v371(0xc546) = CONST 
    0x374: v374(0x873) = CONST 
    0x377: v377_0, v377_1 = CALLPRIVATE v374(0x873), v371(0xc546)

    Begin block 0xc546
    prev=[0x36f], succ=[0x1800x363]
    =================================
    0xc547: vc547(0x40) = CONST 
    0xc54a: vc54a = MLOAD vc547(0x40)
    0xc54b: vc54b(0x20) = CONST 
    0xc54f: MSTORE vc54a, vc54b(0x20)
    0xc551: vc551 = MLOAD v377_0
    0xc554: vc554 = ADD vc54a, vc54b(0x20)
    0xc555: MSTORE vc554, vc551
    0xc557: vc557 = MLOAD v377_0
    0xc55e: vc55e = ADD vc54a, vc547(0x40)
    0xc561: vc561 = ADD v377_0, vc54b(0x20)
    0xc566: vc566(0x0) = CONST 
    0xdd4e: vdd4e(0x180) = CONST 
    0xdd6e: JUMP vdd4e(0x180)

    Begin block 0x1800x363
    prev=[0xc546, 0x1890x363], succ=[0x1980x363, 0x1890x363]
    =================================
    0x1800x363_0x0: v180363_0 = PHI vc566(0x0), v363193
    0x1830x363: v363183 = LT v180363_0, vc557
    0x1840x363: v363184 = ISZERO v363183
    0x1850x363: v363185(0x198) = CONST 
    0x1880x363: JUMPI v363185(0x198), v363184

    Begin block 0x1980x363
    prev=[0x1800x363], succ=[0x1ac0x363, 0x1c50x363]
    =================================
    0x1a10x363: v3631a1 = ADD vc557, vc55e
    0x1a30x363: v3631a3(0x1f) = CONST 
    0x1a50x363: v3631a5 = AND v3631a3(0x1f), vc557
    0x1a70x363: v3631a7 = ISZERO v3631a5
    0x1a80x363: v3631a8(0x1c5) = CONST 
    0x1ab0x363: JUMPI v3631a8(0x1c5), v3631a7

    Begin block 0x1ac0x363
    prev=[0x1980x363], succ=[0x1c50x363]
    =================================
    0x1ae0x363: v3631ae = SUB v3631a1, v3631a5
    0x1b00x363: v3631b0 = MLOAD v3631ae
    0x1b10x363: v3631b1(0x1) = CONST 
    0x1b40x363: v3631b4(0x20) = CONST 
    0x1b60x363: v3631b6 = SUB v3631b4(0x20), v3631a5
    0x1b70x363: v3631b7(0x100) = CONST 
    0x1ba0x363: v3631ba = EXP v3631b7(0x100), v3631b6
    0x1bb0x363: v3631bb = SUB v3631ba, v3631b1(0x1)
    0x1bc0x363: v3631bc = NOT v3631bb
    0x1bd0x363: v3631bd = AND v3631bc, v3631b0
    0x1bf0x363: MSTORE v3631ae, v3631bd
    0x1c00x363: v3631c0(0x20) = CONST 
    0x1c20x363: v3631c2 = ADD v3631c0(0x20), v3631ae
    0x23660x363: v3632366(0x1c5) = CONST 
    0x23860x363: JUMP v3632366(0x1c5)

    Begin block 0x1c50x363
    prev=[0x1980x363, 0x1ac0x363], succ=[]
    =================================
    0x1c50x363_0x1: v1c5363_1 = PHI v3631c2, v3631a1
    0x1cb0x363: v3631cb(0x40) = CONST 
    0x1cd0x363: v3631cd = MLOAD v3631cb(0x40)
    0x1d00x363: v3631d0 = SUB v1c5363_1, v3631cd
    0x1d20x363: RETURN v3631cd, v3631d0

    Begin block 0x1890x363
    prev=[0x1800x363], succ=[0x1800x363]
    =================================
    0x1890x363_0x0: v189363_0 = PHI vc566(0x0), v363193
    0x18b0x363: v36318b = ADD v189363_0, vc561
    0x18c0x363: v36318c = MLOAD v36318b
    0x18f0x363: v36318f = ADD v189363_0, vc55e
    0x1900x363: MSTORE v36318f, v36318c
    0x1910x363: v363191(0x20) = CONST 
    0x1930x363: v363193 = ADD v363191(0x20), v189363_0
    0x1940x363: v363194(0x180) = CONST 
    0x1970x363: JUMP v363194(0x180)

}

function buy()() public {
    Begin block 0x378
    prev=[], succ=[0xdd8e]
    =================================
    0x379: v379(0xdd8e) = CONST 
    0x37c: v37c(0x8cb) = CONST 
    0x37f: CALLPRIVATE v37c(0x8cb), v379(0xdd8e)

    Begin block 0xdd8e
    prev=[0x378], succ=[]
    =================================
    0xdd8f: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x380
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x381: v381 = CALLVALUE 
    0x383: v383 = ISZERO v381
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x380], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x380], succ=[0x8eb]
    =================================
    0x38e: v38e(0xddaf) = CONST 
    0x391: v391(0x1) = CONST 
    0x393: v393(0xa0) = CONST 
    0x395: v395(0x2) = CONST 
    0x397: v397(0x10000000000000000000000000000000000000000) = EXP v395(0x2), v393(0xa0)
    0x398: v398(0xffffffffffffffffffffffffffffffffffffffff) = SUB v397(0x10000000000000000000000000000000000000000), v391(0x1)
    0x399: v399(0x4) = CONST 
    0x39b: v39b = CALLDATALOAD v399(0x4)
    0x39c: v39c = AND v39b, v398(0xffffffffffffffffffffffffffffffffffffffff)
    0x39d: v39d(0x24) = CONST 
    0x39f: v39f = CALLDATALOAD v39d(0x24)
    0x3a0: v3a0(0x8eb) = CONST 
    0x3a3: JUMP v3a0(0x8eb)

    Begin block 0x8eb
    prev=[0x38c], succ=[0x8f8]
    =================================
    0x8ec: v8ec(0x0) = CONST 
    0x8ee: v8ee(0x8f8) = CONST 
    0x8f1: v8f1 = CALLER 
    0x8f4: v8f4(0xb61) = CONST 
    0x8f7: CALLPRIVATE v8f4(0xb61), v39f, v39c, v8f1, v8ee(0x8f8)

    Begin block 0x8f8
    prev=[0x8eb], succ=[0xddaf]
    =================================
    0x8fa: v8fa(0x1) = CONST 
    0x900: JUMP v38e(0xddaf)

    Begin block 0xddaf
    prev=[0x8f8], succ=[]
    =================================
    0xddb0: vddb0(0x40) = CONST 
    0xddb3: vddb3 = MLOAD vddb0(0x40)
    0xddb5: vddb5 = ISZERO v8fa(0x1)
    0xddb6: vddb6 = ISZERO vddb5
    0xddb8: MSTORE vddb3, vddb6
    0xddb9: vddb9 = MLOAD vddb0(0x40)
    0xddbd: vddbd = SUB vddb3, vddb9
    0xddbe: vddbe(0x20) = CONST 
    0xddc0: vddc0 = ADD vddbe(0x20), vddbd
    0xddc2: RETURN vddb9, vddc0

}

function frozenAccount(address)() public {
    Begin block 0x3a4
    prev=[], succ=[0x3ac, 0x3b0]
    =================================
    0x3a5: v3a5 = CALLVALUE 
    0x3a7: v3a7 = ISZERO v3a5
    0x3a8: v3a8(0x3b0) = CONST 
    0x3ab: JUMPI v3a8(0x3b0), v3a7

    Begin block 0x3ac
    prev=[0x3a4], succ=[]
    =================================
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

    Begin block 0x3b0
    prev=[0x3a4], succ=[0x901]
    =================================
    0x3b2: v3b2(0xdde2) = CONST 
    0x3b5: v3b5(0x1) = CONST 
    0x3b7: v3b7(0xa0) = CONST 
    0x3b9: v3b9(0x2) = CONST 
    0x3bb: v3bb(0x10000000000000000000000000000000000000000) = EXP v3b9(0x2), v3b7(0xa0)
    0x3bc: v3bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bb(0x10000000000000000000000000000000000000000), v3b5(0x1)
    0x3bd: v3bd(0x4) = CONST 
    0x3bf: v3bf = CALLDATALOAD v3bd(0x4)
    0x3c0: v3c0 = AND v3bf, v3bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c1: v3c1(0x901) = CONST 
    0x3c4: JUMP v3c1(0x901)

    Begin block 0x901
    prev=[0x3b0], succ=[0xdde2]
    =================================
    0x902: v902(0x9) = CONST 
    0x904: v904(0x20) = CONST 
    0x906: MSTORE v904(0x20), v902(0x9)
    0x907: v907(0x0) = CONST 
    0x90b: MSTORE v907(0x0), v3c0
    0x90c: v90c(0x40) = CONST 
    0x90f: v90f = SHA3 v907(0x0), v90c(0x40)
    0x910: v910 = SLOAD v90f
    0x911: v911(0xff) = CONST 
    0x913: v913 = AND v911(0xff), v910
    0x915: JUMP v3b2(0xdde2)

    Begin block 0xdde2
    prev=[0x901], succ=[]
    =================================
    0xdde3: vdde3(0x40) = CONST 
    0xdde6: vdde6 = MLOAD vdde3(0x40)
    0xdde8: vdde8 = ISZERO v913
    0xdde9: vdde9 = ISZERO vdde8
    0xddeb: MSTORE vdde6, vdde9
    0xddec: vddec = MLOAD vdde3(0x40)
    0xddf0: vddf0 = SUB vdde6, vddec
    0xddf1: vddf1(0x20) = CONST 
    0xddf3: vddf3 = ADD vddf1(0x20), vddf0
    0xddf5: RETURN vddec, vddf3

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x3c5
    prev=[], succ=[0x3cd, 0x3d1]
    =================================
    0x3c6: v3c6 = CALLVALUE 
    0x3c8: v3c8 = ISZERO v3c6
    0x3c9: v3c9(0x3d1) = CONST 
    0x3cc: JUMPI v3c9(0x3d1), v3c8

    Begin block 0x3cd
    prev=[0x3c5], succ=[]
    =================================
    0x3cd: v3cd(0x0) = CONST 
    0x3d0: REVERT v3cd(0x0), v3cd(0x0)

    Begin block 0x3d1
    prev=[0x3c5], succ=[0xde15]
    =================================
    0x3d3: v3d3(0x40) = CONST 
    0x3d6: v3d6 = MLOAD v3d3(0x40)
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9(0x4) = CONST 
    0x3db: v3db(0x44) = CONST 
    0x3dd: v3dd = CALLDATALOAD v3db(0x44)
    0x3e0: v3e0 = ADD v3dd, v3d9(0x4)
    0x3e1: v3e1 = CALLDATALOAD v3e0
    0x3e2: v3e2(0x1f) = CONST 
    0x3e5: v3e5 = ADD v3e1, v3e2(0x1f)
    0x3e8: v3e8 = DIV v3e5, v3d7(0x20)
    0x3ea: v3ea = MUL v3d7(0x20), v3e8
    0x3ec: v3ec = ADD v3d6, v3ea
    0x3ee: v3ee = ADD v3d7(0x20), v3ec
    0x3f1: MSTORE v3d3(0x40), v3ee
    0x3f4: MSTORE v3d6, v3e1
    0x3f5: v3f5(0xde15) = CONST 
    0x3fa: v3fa = CALLDATALOAD v3d9(0x4)
    0x3fb: v3fb(0x1) = CONST 
    0x3fd: v3fd(0xa0) = CONST 
    0x3ff: v3ff(0x2) = CONST 
    0x401: v401(0x10000000000000000000000000000000000000000) = EXP v3ff(0x2), v3fd(0xa0)
    0x402: v402(0xffffffffffffffffffffffffffffffffffffffff) = SUB v401(0x10000000000000000000000000000000000000000), v3fb(0x1)
    0x403: v403 = AND v402(0xffffffffffffffffffffffffffffffffffffffff), v3fa
    0x405: v405(0x24) = CONST 
    0x408: v408 = CALLDATALOAD v405(0x24)
    0x40a: v40a = CALLDATASIZE 
    0x40d: v40d(0x64) = CONST 
    0x411: v411 = ADD v405(0x24), v3dd
    0x417: v417 = ADD v3d6, v3d7(0x20)
    0x41d: CALLDATACOPY v417, v411, v3e1
    0x422: v422(0x916) = CONST 
    0x42d: v42d_0 = CALLPRIVATE v422(0x916), v3d6, v408, v403, v3f5(0xde15)

    Begin block 0xde15
    prev=[0x3d1], succ=[]
    =================================
    0xde16: vde16(0x40) = CONST 
    0xde19: vde19 = MLOAD vde16(0x40)
    0xde1b: vde1b = ISZERO v42d_0
    0xde1c: vde1c = ISZERO vde1b
    0xde1e: MSTORE vde19, vde1c
    0xde1f: vde1f = MLOAD vde16(0x40)
    0xde23: vde23 = SUB vde19, vde1f
    0xde24: vde24(0x20) = CONST 
    0xde26: vde26 = ADD vde24(0x20), vde23
    0xde28: RETURN vde1f, vde26

}

function allowance(address,address)() public {
    Begin block 0x42e
    prev=[], succ=[0x436, 0x43a]
    =================================
    0x42f: v42f = CALLVALUE 
    0x431: v431 = ISZERO v42f
    0x432: v432(0x43a) = CONST 
    0x435: JUMPI v432(0x43a), v431

    Begin block 0x436
    prev=[0x42e], succ=[]
    =================================
    0x436: v436(0x0) = CONST 
    0x439: REVERT v436(0x0), v436(0x0)

    Begin block 0x43a
    prev=[0x42e], succ=[0xa2f]
    =================================
    0x43c: v43c(0xde48) = CONST 
    0x43f: v43f(0x1) = CONST 
    0x441: v441(0xa0) = CONST 
    0x443: v443(0x2) = CONST 
    0x445: v445(0x10000000000000000000000000000000000000000) = EXP v443(0x2), v441(0xa0)
    0x446: v446(0xffffffffffffffffffffffffffffffffffffffff) = SUB v445(0x10000000000000000000000000000000000000000), v43f(0x1)
    0x447: v447(0x4) = CONST 
    0x449: v449 = CALLDATALOAD v447(0x4)
    0x44b: v44b = AND v446(0xffffffffffffffffffffffffffffffffffffffff), v449
    0x44d: v44d(0x24) = CONST 
    0x44f: v44f = CALLDATALOAD v44d(0x24)
    0x450: v450 = AND v44f, v446(0xffffffffffffffffffffffffffffffffffffffff)
    0x451: v451(0xa2f) = CONST 
    0x454: JUMP v451(0xa2f)

    Begin block 0xa2f
    prev=[0x43a], succ=[0xde48]
    =================================
    0xa30: va30(0x6) = CONST 
    0xa32: va32(0x20) = CONST 
    0xa36: MSTORE va32(0x20), va30(0x6)
    0xa37: va37(0x0) = CONST 
    0xa3b: MSTORE va37(0x0), v44b
    0xa3c: va3c(0x40) = CONST 
    0xa40: va40 = SHA3 va37(0x0), va3c(0x40)
    0xa43: MSTORE va32(0x20), va40
    0xa46: MSTORE va37(0x0), v450
    0xa48: va48 = SHA3 va37(0x0), va3c(0x40)
    0xa49: va49 = SLOAD va48
    0xa4b: JUMP v43c(0xde48)

    Begin block 0xde48
    prev=[0xa2f], succ=[]
    =================================
    0xde49: vde49(0x40) = CONST 
    0xde4c: vde4c = MLOAD vde49(0x40)
    0xde4f: MSTORE vde4c, va49
    0xde50: vde50 = MLOAD vde49(0x40)
    0xde54: vde54 = SUB vde4c, vde50
    0xde55: vde55(0x20) = CONST 
    0xde57: vde57 = ADD vde55(0x20), vde54
    0xde59: RETURN vde50, vde57

}

function sell(uint256)() public {
    Begin block 0x455
    prev=[], succ=[0x45d, 0x461]
    =================================
    0x456: v456 = CALLVALUE 
    0x458: v458 = ISZERO v456
    0x459: v459(0x461) = CONST 
    0x45c: JUMPI v459(0x461), v458

    Begin block 0x45d
    prev=[0x455], succ=[]
    =================================
    0x45d: v45d(0x0) = CONST 
    0x460: REVERT v45d(0x0), v45d(0x0)

    Begin block 0x461
    prev=[0x455], succ=[0xde79]
    =================================
    0x463: v463(0xde79) = CONST 
    0x466: v466(0x4) = CONST 
    0x468: v468 = CALLDATALOAD v466(0x4)
    0x469: v469(0xa4c) = CONST 
    0x46c: CALLPRIVATE v469(0xa4c), v468, v463(0xde79)

    Begin block 0xde79
    prev=[0x461], succ=[]
    =================================
    0xde7a: STOP 

}

function freezeAccount(address,bool)() public {
    Begin block 0x46d
    prev=[], succ=[0x475, 0x479]
    =================================
    0x46e: v46e = CALLVALUE 
    0x470: v470 = ISZERO v46e
    0x471: v471(0x479) = CONST 
    0x474: JUMPI v471(0x479), v470

    Begin block 0x475
    prev=[0x46d], succ=[]
    =================================
    0x475: v475(0x0) = CONST 
    0x478: REVERT v475(0x0), v475(0x0)

    Begin block 0x479
    prev=[0x46d], succ=[0xaa0]
    =================================
    0x47b: v47b(0xde9a) = CONST 
    0x47e: v47e(0x1) = CONST 
    0x480: v480(0xa0) = CONST 
    0x482: v482(0x2) = CONST 
    0x484: v484(0x10000000000000000000000000000000000000000) = EXP v482(0x2), v480(0xa0)
    0x485: v485(0xffffffffffffffffffffffffffffffffffffffff) = SUB v484(0x10000000000000000000000000000000000000000), v47e(0x1)
    0x486: v486(0x4) = CONST 
    0x488: v488 = CALLDATALOAD v486(0x4)
    0x489: v489 = AND v488, v485(0xffffffffffffffffffffffffffffffffffffffff)
    0x48a: v48a(0x24) = CONST 
    0x48c: v48c = CALLDATALOAD v48a(0x24)
    0x48d: v48d = ISZERO v48c
    0x48e: v48e = ISZERO v48d
    0x48f: v48f(0xaa0) = CONST 
    0x492: JUMP v48f(0xaa0)

    Begin block 0xaa0
    prev=[0x479], succ=[0xab3, 0xab7]
    =================================
    0xaa1: vaa1(0x0) = CONST 
    0xaa3: vaa3 = SLOAD vaa1(0x0)
    0xaa4: vaa4(0x1) = CONST 
    0xaa6: vaa6(0xa0) = CONST 
    0xaa8: vaa8(0x2) = CONST 
    0xaaa: vaaa(0x10000000000000000000000000000000000000000) = EXP vaa8(0x2), vaa6(0xa0)
    0xaab: vaab(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaaa(0x10000000000000000000000000000000000000000), vaa4(0x1)
    0xaac: vaac = AND vaab(0xffffffffffffffffffffffffffffffffffffffff), vaa3
    0xaad: vaad = CALLER 
    0xaae: vaae = EQ vaad, vaac
    0xaaf: vaaf(0xab7) = CONST 
    0xab2: JUMPI vaaf(0xab7), vaae

    Begin block 0xab3
    prev=[0xaa0], succ=[]
    =================================
    0xab3: vab3(0x0) = CONST 
    0xab6: REVERT vab3(0x0), vab3(0x0)

    Begin block 0xab7
    prev=[0xaa0], succ=[0xde9a]
    =================================
    0xab8: vab8(0x1) = CONST 
    0xaba: vaba(0xa0) = CONST 
    0xabc: vabc(0x2) = CONST 
    0xabe: vabe(0x10000000000000000000000000000000000000000) = EXP vabc(0x2), vaba(0xa0)
    0xabf: vabf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vabe(0x10000000000000000000000000000000000000000), vab8(0x1)
    0xac1: vac1 = AND v489, vabf(0xffffffffffffffffffffffffffffffffffffffff)
    0xac2: vac2(0x0) = CONST 
    0xac6: MSTORE vac2(0x0), vac1
    0xac7: vac7(0x9) = CONST 
    0xac9: vac9(0x20) = CONST 
    0xacd: MSTORE vac9(0x20), vac7(0x9)
    0xace: vace(0x40) = CONST 
    0xad3: vad3 = SHA3 vac2(0x0), vace(0x40)
    0xad5: vad5 = SLOAD vad3
    0xad6: vad6(0xff) = CONST 
    0xad8: vad8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vad6(0xff)
    0xad9: vad9 = AND vad8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vad5
    0xadb: vadb = ISZERO v48e
    0xadc: vadc = ISZERO vadb
    0xadf: vadf = OR vadc, vad9
    0xae2: SSTORE vad3, vadf
    0xae4: vae4 = MLOAD vace(0x40)
    0xae7: MSTORE vae4, vac1
    0xaea: vaea = ADD vae4, vac9(0x20)
    0xaeb: MSTORE vaea, vadc
    0xaed: vaed = MLOAD vace(0x40)
    0xaee: vaee(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0xb12: vb12 = SUB vae4, vaed
    0xb15: vb15 = ADD vace(0x40), vb12
    0xb17: LOG1 vaed, vb15, vaee(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0xb1a: JUMP v47b(0xde9a)

    Begin block 0xde9a
    prev=[0xab7], succ=[]
    =================================
    0xde9b: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x493
    prev=[], succ=[0x49b, 0x49f]
    =================================
    0x494: v494 = CALLVALUE 
    0x496: v496 = ISZERO v494
    0x497: v497(0x49f) = CONST 
    0x49a: JUMPI v497(0x49f), v496

    Begin block 0x49b
    prev=[0x493], succ=[]
    =================================
    0x49b: v49b(0x0) = CONST 
    0x49e: REVERT v49b(0x0), v49b(0x0)

    Begin block 0x49f
    prev=[0x493], succ=[0xb1b]
    =================================
    0x4a1: v4a1(0xdebb) = CONST 
    0x4a4: v4a4(0x1) = CONST 
    0x4a6: v4a6(0xa0) = CONST 
    0x4a8: v4a8(0x2) = CONST 
    0x4aa: v4aa(0x10000000000000000000000000000000000000000) = EXP v4a8(0x2), v4a6(0xa0)
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4aa(0x10000000000000000000000000000000000000000), v4a4(0x1)
    0x4ac: v4ac(0x4) = CONST 
    0x4ae: v4ae = CALLDATALOAD v4ac(0x4)
    0x4af: v4af = AND v4ae, v4ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b0: v4b0(0xb1b) = CONST 
    0x4b3: JUMP v4b0(0xb1b)

    Begin block 0xb1b
    prev=[0x49f], succ=[0xb2e, 0xb32]
    =================================
    0xb1c: vb1c(0x0) = CONST 
    0xb1e: vb1e = SLOAD vb1c(0x0)
    0xb1f: vb1f(0x1) = CONST 
    0xb21: vb21(0xa0) = CONST 
    0xb23: vb23(0x2) = CONST 
    0xb25: vb25(0x10000000000000000000000000000000000000000) = EXP vb23(0x2), vb21(0xa0)
    0xb26: vb26(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb25(0x10000000000000000000000000000000000000000), vb1f(0x1)
    0xb27: vb27 = AND vb26(0xffffffffffffffffffffffffffffffffffffffff), vb1e
    0xb28: vb28 = CALLER 
    0xb29: vb29 = EQ vb28, vb27
    0xb2a: vb2a(0xb32) = CONST 
    0xb2d: JUMPI vb2a(0xb32), vb29

    Begin block 0xb2e
    prev=[0xb1b], succ=[]
    =================================
    0xb2e: vb2e(0x0) = CONST 
    0xb31: REVERT vb2e(0x0), vb2e(0x0)

    Begin block 0xb32
    prev=[0xb1b], succ=[0xdebb]
    =================================
    0xb33: vb33(0x0) = CONST 
    0xb36: vb36 = SLOAD vb33(0x0)
    0xb37: vb37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4c: vb4c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb37(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4d: vb4d = AND vb4c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb36
    0xb4e: vb4e(0x1) = CONST 
    0xb50: vb50(0xa0) = CONST 
    0xb52: vb52(0x2) = CONST 
    0xb54: vb54(0x10000000000000000000000000000000000000000) = EXP vb52(0x2), vb50(0xa0)
    0xb55: vb55(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb54(0x10000000000000000000000000000000000000000), vb4e(0x1)
    0xb59: vb59 = AND vb55(0xffffffffffffffffffffffffffffffffffffffff), v4af
    0xb5d: vb5d = OR vb59, vb4d
    0xb5f: SSTORE vb33(0x0), vb5d
    0xb60: JUMP v4a1(0xdebb)

    Begin block 0xdebb
    prev=[0xb32], succ=[]
    =================================
    0xdebc: STOP 

}

function 0x4d6(v4d6arg0) private {
    Begin block 0x4d6
    prev=[], succ=[0x515, 0xdedc]
    =================================
    0x4d7: v4d7(0x1) = CONST 
    0x4da: v4da = SLOAD v4d7(0x1)
    0x4db: v4db(0x40) = CONST 
    0x4de: v4de = MLOAD v4db(0x40)
    0x4df: v4df(0x20) = CONST 
    0x4e1: v4e1(0x2) = CONST 
    0x4e5: v4e5 = AND v4d7(0x1), v4da
    0x4e6: v4e6 = ISZERO v4e5
    0x4e7: v4e7(0x100) = CONST 
    0x4ea: v4ea = MUL v4e7(0x100), v4e6
    0x4eb: v4eb(0x0) = CONST 
    0x4ed: v4ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4eb(0x0)
    0x4ee: v4ee = ADD v4ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v4ea
    0x4f1: v4f1 = AND v4da, v4ee
    0x4f5: v4f5 = DIV v4f1, v4e1(0x2)
    0x4f6: v4f6(0x1f) = CONST 
    0x4f9: v4f9 = ADD v4f5, v4f6(0x1f)
    0x4fc: v4fc = DIV v4f9, v4df(0x20)
    0x4fe: v4fe = MUL v4df(0x20), v4fc
    0x500: v500 = ADD v4de, v4fe
    0x502: v502 = ADD v4df(0x20), v500
    0x505: MSTORE v4db(0x40), v502
    0x508: MSTORE v4de, v4f5
    0x50c: v50c = ADD v4de, v4df(0x20)
    0x510: v510 = ISZERO v4f5
    0x511: v511(0xdedc) = CONST 
    0x514: JUMPI v511(0xdedc), v510

    Begin block 0x515
    prev=[0x4d6], succ=[0x51d, 0x5300x4d6]
    =================================
    0x516: v516(0x1f) = CONST 
    0x518: v518 = LT v516(0x1f), v4f5
    0x519: v519(0x530) = CONST 
    0x51c: JUMPI v519(0x530), v518

    Begin block 0x51d
    prev=[0x515], succ=[0xdf03]
    =================================
    0x51d: v51d(0x100) = CONST 
    0x522: v522 = SLOAD v4d7(0x1)
    0x523: v523 = DIV v522, v51d(0x100)
    0x524: v524 = MUL v523, v51d(0x100)
    0x526: MSTORE v50c, v524
    0x528: v528(0x20) = CONST 
    0x52a: v52a = ADD v528(0x20), v50c
    0x52c: v52c(0xdf03) = CONST 
    0x52f: JUMP v52c(0xdf03)

    Begin block 0xdf03
    prev=[0x51d], succ=[]
    =================================
    0xdf0a: RETURNPRIVATE v4d6arg0, v4de, v4d6arg0

    Begin block 0x5300x4d6
    prev=[0x515], succ=[0x53e0x4d6]
    =================================
    0x5320x4d6: v4d6532 = ADD v50c, v4f5
    0x5350x4d6: v4d6535(0x0) = CONST 
    0x5370x4d6: MSTORE v4d6535(0x0), v4d7(0x1)
    0x5380x4d6: v4d6538(0x20) = CONST 
    0x53a0x4d6: v4d653a(0x0) = CONST 
    0x53c0x4d6: v4d653c = SHA3 v4d653a(0x0), v4d6538(0x20)
    0x2d660x4d6: v4d62d66(0x53e) = CONST 
    0x2d860x4d6: JUMP v4d62d66(0x53e)

    Begin block 0x53e0x4d6
    prev=[0x53e0x4d6, 0x5300x4d6], succ=[0x5520x4d6, 0x53e0x4d6]
    =================================
    0x53e0x4d6_0x0: v53e4d6_0 = PHI v50c, v4d654a
    0x53e0x4d6_0x1: v53e4d6_1 = PHI v4d6546, v4d653c
    0x5400x4d6: v4d6540 = SLOAD v53e4d6_1
    0x5420x4d6: MSTORE v53e4d6_0, v4d6540
    0x5440x4d6: v4d6544(0x1) = CONST 
    0x5460x4d6: v4d6546 = ADD v4d6544(0x1), v53e4d6_1
    0x5480x4d6: v4d6548(0x20) = CONST 
    0x54a0x4d6: v4d654a = ADD v4d6548(0x20), v53e4d6_0
    0x54d0x4d6: v4d654d = GT v4d6532, v4d654a
    0x54e0x4d6: v4d654e(0x53e) = CONST 
    0x5510x4d6: JUMPI v4d654e(0x53e), v4d654d

    Begin block 0x5520x4d6
    prev=[0x53e0x4d6], succ=[0xdf9f0x4d6]
    =================================
    0x5540x4d6: v4d6554 = SUB v4d654a, v4d6532
    0x5550x4d6: v4d6555(0x1f) = CONST 
    0x5570x4d6: v4d6557 = AND v4d6555(0x1f), v4d6554
    0x5590x4d6: v4d6559 = ADD v4d6532, v4d6557
    0x37660x4d6: v4d63766(0xdf9f) = CONST 
    0x37860x4d6: JUMP v4d63766(0xdf9f)

    Begin block 0xdf9f0x4d6
    prev=[0x5520x4d6], succ=[]
    =================================
    0xdfa60x4d6: RETURNPRIVATE v4d6arg0, v4de, v4d6arg0

    Begin block 0xdedc
    prev=[0x4d6], succ=[]
    =================================
    0xdee3: RETURNPRIVATE v4d6arg0, v4de, v4d6arg0

}

function 0x563(v563arg0, v563arg1, v563arg2) private {
    Begin block 0x563
    prev=[], succ=[]
    =================================
    0x564: v564 = CALLER 
    0x565: v565(0x0) = CONST 
    0x569: MSTORE v565(0x0), v564
    0x56a: v56a(0x6) = CONST 
    0x56c: v56c(0x20) = CONST 
    0x570: MSTORE v56c(0x20), v56a(0x6)
    0x571: v571(0x40) = CONST 
    0x575: v575 = SHA3 v565(0x0), v571(0x40)
    0x576: v576(0x1) = CONST 
    0x578: v578(0xa0) = CONST 
    0x57a: v57a(0x2) = CONST 
    0x57c: v57c(0x10000000000000000000000000000000000000000) = EXP v57a(0x2), v578(0xa0)
    0x57d: v57d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v57c(0x10000000000000000000000000000000000000000), v576(0x1)
    0x57f: v57f = AND v563arg1, v57d(0xffffffffffffffffffffffffffffffffffffffff)
    0x582: MSTORE v565(0x0), v57f
    0x585: MSTORE v56c(0x20), v575
    0x588: v588 = SHA3 v565(0x0), v571(0x40)
    0x58b: SSTORE v588, v563arg0
    0x58d: v58d = MLOAD v571(0x40)
    0x590: MSTORE v58d, v563arg0
    0x592: v592 = MLOAD v571(0x40)
    0x599: v599(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x5bd: v5bd = SUB v58d, v592
    0x5be: v5be = ADD v5bd, v56c(0x20)
    0x5c0: LOG3 v592, v5be, v599(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v564, v57f
    0x5c2: v5c2(0x1) = CONST 
    0x5c8: RETURNPRIVATE v563arg2, v5c2(0x1)

}

function 0x873(v873arg0) private {
    Begin block 0x873
    prev=[], succ=[0x8b0, 0xdf2a]
    =================================
    0x874: v874(0x2) = CONST 
    0x877: v877 = SLOAD v874(0x2)
    0x878: v878(0x40) = CONST 
    0x87b: v87b = MLOAD v878(0x40)
    0x87c: v87c(0x20) = CONST 
    0x87e: v87e(0x1) = CONST 
    0x881: v881 = AND v877, v87e(0x1)
    0x882: v882 = ISZERO v881
    0x883: v883(0x100) = CONST 
    0x886: v886 = MUL v883(0x100), v882
    0x887: v887(0x0) = CONST 
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v887(0x0)
    0x88a: v88a = ADD v889(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v886
    0x88d: v88d = AND v877, v88a
    0x890: v890 = DIV v88d, v874(0x2)
    0x891: v891(0x1f) = CONST 
    0x894: v894 = ADD v890, v891(0x1f)
    0x897: v897 = DIV v894, v87c(0x20)
    0x899: v899 = MUL v87c(0x20), v897
    0x89b: v89b = ADD v87b, v899
    0x89d: v89d = ADD v87c(0x20), v89b
    0x8a0: MSTORE v878(0x40), v89d
    0x8a3: MSTORE v87b, v890
    0x8a7: v8a7 = ADD v87b, v87c(0x20)
    0x8ab: v8ab = ISZERO v890
    0x8ac: v8ac(0xdf2a) = CONST 
    0x8af: JUMPI v8ac(0xdf2a), v8ab

    Begin block 0x8b0
    prev=[0x873], succ=[0x8b8, 0x5300x873]
    =================================
    0x8b1: v8b1(0x1f) = CONST 
    0x8b3: v8b3 = LT v8b1(0x1f), v890
    0x8b4: v8b4(0x530) = CONST 
    0x8b7: JUMPI v8b4(0x530), v8b3

    Begin block 0x8b8
    prev=[0x8b0], succ=[0xdf51]
    =================================
    0x8b8: v8b8(0x100) = CONST 
    0x8bd: v8bd = SLOAD v874(0x2)
    0x8be: v8be = DIV v8bd, v8b8(0x100)
    0x8bf: v8bf = MUL v8be, v8b8(0x100)
    0x8c1: MSTORE v8a7, v8bf
    0x8c3: v8c3(0x20) = CONST 
    0x8c5: v8c5 = ADD v8c3(0x20), v8a7
    0x8c7: v8c7(0xdf51) = CONST 
    0x8ca: JUMP v8c7(0xdf51)

    Begin block 0xdf51
    prev=[0x8b8], succ=[]
    =================================
    0xdf58: RETURNPRIVATE v873arg0, v87b, v873arg0

    Begin block 0x5300x873
    prev=[0x8b0], succ=[0x53e0x873]
    =================================
    0x5320x873: v873532 = ADD v8a7, v890
    0x5350x873: v873535(0x0) = CONST 
    0x5370x873: MSTORE v873535(0x0), v874(0x2)
    0x5380x873: v873538(0x20) = CONST 
    0x53a0x873: v87353a(0x0) = CONST 
    0x53c0x873: v87353c = SHA3 v87353a(0x0), v873538(0x20)
    0x2d660x873: v8732d66(0x53e) = CONST 
    0x2d860x873: JUMP v8732d66(0x53e)

    Begin block 0x53e0x873
    prev=[0x53e0x873, 0x5300x873], succ=[0x5520x873, 0x53e0x873]
    =================================
    0x53e0x873_0x0: v53e873_0 = PHI v8a7, v87354a
    0x53e0x873_0x1: v53e873_1 = PHI v873546, v87353c
    0x5400x873: v873540 = SLOAD v53e873_1
    0x5420x873: MSTORE v53e873_0, v873540
    0x5440x873: v873544(0x1) = CONST 
    0x5460x873: v873546 = ADD v873544(0x1), v53e873_1
    0x5480x873: v873548(0x20) = CONST 
    0x54a0x873: v87354a = ADD v873548(0x20), v53e873_0
    0x54d0x873: v87354d = GT v873532, v87354a
    0x54e0x873: v87354e(0x53e) = CONST 
    0x5510x873: JUMPI v87354e(0x53e), v87354d

    Begin block 0x5520x873
    prev=[0x53e0x873], succ=[0xdf9f0x873]
    =================================
    0x5540x873: v873554 = SUB v87354a, v873532
    0x5550x873: v873555(0x1f) = CONST 
    0x5570x873: v873557 = AND v873555(0x1f), v873554
    0x5590x873: v873559 = ADD v873532, v873557
    0x37660x873: v8733766(0xdf9f) = CONST 
    0x37860x873: JUMP v8733766(0xdf9f)

    Begin block 0xdf9f0x873
    prev=[0x5520x873], succ=[]
    =================================
    0xdfa60x873: RETURNPRIVATE v873arg0, v87b, v873arg0

    Begin block 0xdf2a
    prev=[0x873], succ=[]
    =================================
    0xdf31: RETURNPRIVATE v873arg0, v87b, v873arg0

}

function 0x8cb(v8cbarg0) private {
    Begin block 0x8cb
    prev=[], succ=[0x8d9, 0x8da]
    =================================
    0x8cc: v8cc(0x0) = CONST 
    0x8ce: v8ce(0x8) = CONST 
    0x8d0: v8d0 = SLOAD v8ce(0x8)
    0x8d1: v8d1 = CALLVALUE 
    0x8d3: v8d3 = ISZERO v8d0
    0x8d4: v8d4 = ISZERO v8d3
    0x8d5: v8d5(0x8da) = CONST 
    0x8d8: JUMPI v8d5(0x8da), v8d4

    Begin block 0x8d9
    prev=[0x8cb], succ=[]
    =================================
    0x8d9: THROW 

    Begin block 0x8da
    prev=[0x8cb], succ=[0x8e8]
    =================================
    0x8db: v8db = DIV v8d1, v8d0
    0x8de: v8de(0x8e8) = CONST 
    0x8e1: v8e1 = ADDRESS 
    0x8e2: v8e2 = CALLER 
    0x8e4: v8e4(0xb61) = CONST 
    0x8e7: CALLPRIVATE v8e4(0xb61), v8db, v8e2, v8e1, v8de(0x8e8)

    Begin block 0x8e8
    prev=[0x8da], succ=[]
    =================================
    0x8ea: RETURNPRIVATE v8cbarg0

}

function 0x916(v916arg0, v916arg1, v916arg2, v916arg3) private {
    Begin block 0x916
    prev=[], succ=[0x923]
    =================================
    0x917: v917(0x0) = CONST 
    0x91a: v91a(0x923) = CONST 
    0x91f: v91f(0x563) = CONST 
    0x922: v922_0 = CALLPRIVATE v91f(0x563), v916arg1, v916arg2, v91a(0x923)

    Begin block 0x923
    prev=[0x916], succ=[0x929, 0xdf78]
    =================================
    0x924: v924 = ISZERO v922_0
    0x925: v925(0xdf78) = CONST 
    0x928: JUMPI v925(0xdf78), v924

    Begin block 0x929
    prev=[0x923], succ=[0x9a3]
    =================================
    0x929: v929(0x40) = CONST 
    0x92b: v92b = MLOAD v929(0x40)
    0x92c: v92c(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = CONST 
    0x94e: MSTORE v92b, v92c(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x94f: v94f = CALLER 
    0x950: v950(0x4) = CONST 
    0x953: v953 = ADD v92b, v950(0x4)
    0x956: MSTORE v953, v94f
    0x957: v957(0x24) = CONST 
    0x95a: v95a = ADD v92b, v957(0x24)
    0x95d: MSTORE v95a, v916arg1
    0x95e: v95e = ADDRESS 
    0x95f: v95f(0x44) = CONST 
    0x962: v962 = ADD v92b, v95f(0x44)
    0x965: MSTORE v962, v95e
    0x966: v966(0x80) = CONST 
    0x968: v968(0x64) = CONST 
    0x96b: v96b = ADD v92b, v968(0x64)
    0x96e: MSTORE v96b, v966(0x80)
    0x970: v970 = MLOAD v916arg0
    0x971: v971(0x84) = CONST 
    0x974: v974 = ADD v92b, v971(0x84)
    0x975: MSTORE v974, v970
    0x977: v977 = MLOAD v916arg0
    0x978: v978(0x1) = CONST 
    0x97a: v97a(0xa0) = CONST 
    0x97c: v97c(0x2) = CONST 
    0x97e: v97e(0x10000000000000000000000000000000000000000) = EXP v97c(0x2), v97a(0xa0)
    0x97f: v97f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v97e(0x10000000000000000000000000000000000000000), v978(0x1)
    0x981: v981 = AND v916arg2, v97f(0xffffffffffffffffffffffffffffffffffffffff)
    0x983: v983(0x8f4ffcb1) = CONST 
    0x993: v993(0xa4) = CONST 
    0x997: v997 = ADD v92b, v993(0xa4)
    0x999: v999(0x20) = CONST 
    0x99c: v99c = ADD v916arg0, v999(0x20)
    0x9a1: v9a1(0x0) = CONST 
    0x4166: v4166(0x9a3) = CONST 
    0x4186: JUMP v4166(0x9a3)

    Begin block 0x9a3
    prev=[0x929, 0x9ac], succ=[0x9ac, 0x9bb]
    =================================
    0x9a3_0x0: v9a3_0 = PHI v9a1(0x0), v9b6
    0x9a6: v9a6 = LT v9a3_0, v977
    0x9a7: v9a7 = ISZERO v9a6
    0x9a8: v9a8(0x9bb) = CONST 
    0x9ab: JUMPI v9a8(0x9bb), v9a7

    Begin block 0x9ac
    prev=[0x9a3], succ=[0x9a3]
    =================================
    0x9ac_0x0: v9ac_0 = PHI v9a1(0x0), v9b6
    0x9ae: v9ae = ADD v9ac_0, v99c
    0x9af: v9af = MLOAD v9ae
    0x9b2: v9b2 = ADD v9ac_0, v997
    0x9b3: MSTORE v9b2, v9af
    0x9b4: v9b4(0x20) = CONST 
    0x9b6: v9b6 = ADD v9b4(0x20), v9ac_0
    0x9b7: v9b7(0x9a3) = CONST 
    0x9ba: JUMP v9b7(0x9a3)

    Begin block 0x9bb
    prev=[0x9a3], succ=[0x9cf, 0x9e8]
    =================================
    0x9c4: v9c4 = ADD v977, v997
    0x9c6: v9c6(0x1f) = CONST 
    0x9c8: v9c8 = AND v9c6(0x1f), v977
    0x9ca: v9ca = ISZERO v9c8
    0x9cb: v9cb(0x9e8) = CONST 
    0x9ce: JUMPI v9cb(0x9e8), v9ca

    Begin block 0x9cf
    prev=[0x9bb], succ=[0x9e8]
    =================================
    0x9d1: v9d1 = SUB v9c4, v9c8
    0x9d3: v9d3 = MLOAD v9d1
    0x9d4: v9d4(0x1) = CONST 
    0x9d7: v9d7(0x20) = CONST 
    0x9d9: v9d9 = SUB v9d7(0x20), v9c8
    0x9da: v9da(0x100) = CONST 
    0x9dd: v9dd = EXP v9da(0x100), v9d9
    0x9de: v9de = SUB v9dd, v9d4(0x1)
    0x9df: v9df = NOT v9de
    0x9e0: v9e0 = AND v9df, v9d3
    0x9e2: MSTORE v9d1, v9e0
    0x9e3: v9e3(0x20) = CONST 
    0x9e5: v9e5 = ADD v9e3(0x20), v9d1
    0x4b66: v4b66(0x9e8) = CONST 
    0x4b86: JUMP v4b66(0x9e8)

    Begin block 0x9e8
    prev=[0x9bb, 0x9cf], succ=[0xa06, 0xa0a]
    =================================
    0x9e8_0x1: v9e8_1 = PHI v9c4, v9e5
    0x9f1: v9f1(0x0) = CONST 
    0x9f3: v9f3(0x40) = CONST 
    0x9f5: v9f5 = MLOAD v9f3(0x40)
    0x9f8: v9f8 = SUB v9e8_1, v9f5
    0x9fa: v9fa(0x0) = CONST 
    0x9fe: v9fe = EXTCODESIZE v981
    0x9ff: v9ff = ISZERO v9fe
    0xa01: va01 = ISZERO v9ff
    0xa02: va02(0xa0a) = CONST 
    0xa05: JUMPI va02(0xa0a), va01

    Begin block 0xa06
    prev=[0x9e8], succ=[]
    =================================
    0xa06: va06(0x0) = CONST 
    0xa09: REVERT va06(0x0), va06(0x0)

    Begin block 0xa0a
    prev=[0x9e8], succ=[0xa15, 0xa1e]
    =================================
    0xa0c: va0c = GAS 
    0xa0d: va0d = CALL va0c, v981, v9fa(0x0), v9f5, v9f8, v9f5, v9f1(0x0)
    0xa0e: va0e = ISZERO va0d
    0xa10: va10 = ISZERO va0e
    0xa11: va11(0xa1e) = CONST 
    0xa14: JUMPI va11(0xa1e), va10

    Begin block 0xa15
    prev=[0xa0a], succ=[]
    =================================
    0xa15: va15 = RETURNDATASIZE 
    0xa16: va16(0x0) = CONST 
    0xa19: RETURNDATACOPY va16(0x0), va16(0x0), va15
    0xa1a: va1a = RETURNDATASIZE 
    0xa1b: va1b(0x0) = CONST 
    0xa1d: REVERT va1b(0x0), va1a

    Begin block 0xa1e
    prev=[0xa0a], succ=[0xdfc6]
    =================================
    0xa23: va23(0x1) = CONST 
    0x5566: v5566(0xdfc6) = CONST 
    0x5586: JUMP v5566(0xdfc6)

    Begin block 0xdfc6
    prev=[0xa1e], succ=[]
    =================================
    0xdfcd: RETURNPRIVATE v916arg3, va23(0x1)

    Begin block 0xdf78
    prev=[0x923], succ=[]
    =================================
    0xdf7f: RETURNPRIVATE v916arg3, v917(0x0)

}

function 0xa4c(va4carg0, va4carg1) private {
    Begin block 0xa4c
    prev=[], succ=[0xa5c, 0xa60]
    =================================
    0xa4d: va4d(0x7) = CONST 
    0xa4f: va4f = SLOAD va4d(0x7)
    0xa50: va50 = ADDRESS 
    0xa53: va53 = MUL va4carg0, va4f
    0xa55: va55 = BALANCE va50
    0xa56: va56 = LT va55, va53
    0xa57: va57 = ISZERO va56
    0xa58: va58(0xa60) = CONST 
    0xa5b: JUMPI va58(0xa60), va57

    Begin block 0xa5c
    prev=[0xa4c], succ=[]
    =================================
    0xa5c: va5c(0x0) = CONST 
    0xa5f: REVERT va5c(0x0), va5c(0x0)

    Begin block 0xa60
    prev=[0xa4c], succ=[0xa6b]
    =================================
    0xa61: va61(0xa6b) = CONST 
    0xa64: va64 = CALLER 
    0xa65: va65 = ADDRESS 
    0xa67: va67(0xb61) = CONST 
    0xa6a: CALLPRIVATE va67(0xb61), va4carg0, va65, va64, va61(0xa6b)

    Begin block 0xa6b
    prev=[0xa60], succ=[0xa92, 0xa9b]
    =================================
    0xa6c: va6c(0x7) = CONST 
    0xa6e: va6e = SLOAD va6c(0x7)
    0xa6f: va6f(0x40) = CONST 
    0xa71: va71 = MLOAD va6f(0x40)
    0xa72: va72 = CALLER 
    0xa75: va75 = MUL va4carg0, va6e
    0xa77: va77 = ISZERO va75
    0xa78: va78(0x8fc) = CONST 
    0xa7b: va7b = MUL va78(0x8fc), va77
    0xa7d: va7d(0x0) = CONST 
    0xa85: va85 = CALL va7b, va72, va75, va71, va7d(0x0), va71, va7d(0x0)
    0xa8b: va8b = ISZERO va85
    0xa8d: va8d = ISZERO va8b
    0xa8e: va8e(0xa9b) = CONST 
    0xa91: JUMPI va8e(0xa9b), va8d

    Begin block 0xa92
    prev=[0xa6b], succ=[]
    =================================
    0xa92: va92 = RETURNDATASIZE 
    0xa93: va93(0x0) = CONST 
    0xa96: RETURNDATACOPY va93(0x0), va93(0x0), va92
    0xa97: va97 = RETURNDATASIZE 
    0xa98: va98(0x0) = CONST 
    0xa9a: REVERT va98(0x0), va97

    Begin block 0xa9b
    prev=[0xa6b], succ=[]
    =================================
    0xa9f: RETURNPRIVATE va4carg1

}

function 0xb61(vb61arg0, vb61arg1, vb61arg2, vb61arg3) private {
    Begin block 0xb61
    prev=[], succ=[0xb72, 0xb76]
    =================================
    0xb62: vb62(0x1) = CONST 
    0xb64: vb64(0xa0) = CONST 
    0xb66: vb66(0x2) = CONST 
    0xb68: vb68(0x10000000000000000000000000000000000000000) = EXP vb66(0x2), vb64(0xa0)
    0xb69: vb69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb68(0x10000000000000000000000000000000000000000), vb62(0x1)
    0xb6b: vb6b = AND vb61arg1, vb69(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6c: vb6c = ISZERO vb6b
    0xb6d: vb6d = ISZERO vb6c
    0xb6e: vb6e(0xb76) = CONST 
    0xb71: JUMPI vb6e(0xb76), vb6d

    Begin block 0xb72
    prev=[0xb61], succ=[]
    =================================
    0xb72: vb72(0x0) = CONST 
    0xb75: REVERT vb72(0x0), vb72(0x0)

    Begin block 0xb76
    prev=[0xb61], succ=[0xb97, 0xb9b]
    =================================
    0xb77: vb77(0x1) = CONST 
    0xb79: vb79(0xa0) = CONST 
    0xb7b: vb7b(0x2) = CONST 
    0xb7d: vb7d(0x10000000000000000000000000000000000000000) = EXP vb7b(0x2), vb79(0xa0)
    0xb7e: vb7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7d(0x10000000000000000000000000000000000000000), vb77(0x1)
    0xb80: vb80 = AND vb61arg2, vb7e(0xffffffffffffffffffffffffffffffffffffffff)
    0xb81: vb81(0x0) = CONST 
    0xb85: MSTORE vb81(0x0), vb80
    0xb86: vb86(0x5) = CONST 
    0xb88: vb88(0x20) = CONST 
    0xb8a: MSTORE vb88(0x20), vb86(0x5)
    0xb8b: vb8b(0x40) = CONST 
    0xb8e: vb8e = SHA3 vb81(0x0), vb8b(0x40)
    0xb8f: vb8f = SLOAD vb8e
    0xb91: vb91 = GT vb61arg0, vb8f
    0xb92: vb92 = ISZERO vb91
    0xb93: vb93(0xb9b) = CONST 
    0xb96: JUMPI vb93(0xb9b), vb92

    Begin block 0xb97
    prev=[0xb76], succ=[]
    =================================
    0xb97: vb97(0x0) = CONST 
    0xb9a: REVERT vb97(0x0), vb97(0x0)

    Begin block 0xb9b
    prev=[0xb76], succ=[0xbbe, 0xbc2]
    =================================
    0xb9c: vb9c(0x1) = CONST 
    0xb9e: vb9e(0xa0) = CONST 
    0xba0: vba0(0x2) = CONST 
    0xba2: vba2(0x10000000000000000000000000000000000000000) = EXP vba0(0x2), vb9e(0xa0)
    0xba3: vba3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba2(0x10000000000000000000000000000000000000000), vb9c(0x1)
    0xba5: vba5 = AND vb61arg1, vba3(0xffffffffffffffffffffffffffffffffffffffff)
    0xba6: vba6(0x0) = CONST 
    0xbaa: MSTORE vba6(0x0), vba5
    0xbab: vbab(0x5) = CONST 
    0xbad: vbad(0x20) = CONST 
    0xbaf: MSTORE vbad(0x20), vbab(0x5)
    0xbb0: vbb0(0x40) = CONST 
    0xbb3: vbb3 = SHA3 vba6(0x0), vbb0(0x40)
    0xbb4: vbb4 = SLOAD vbb3
    0xbb7: vbb7 = ADD vbb4, vb61arg0
    0xbb8: vbb8 = LT vbb7, vbb4
    0xbb9: vbb9 = ISZERO vbb8
    0xbba: vbba(0xbc2) = CONST 
    0xbbd: JUMPI vbba(0xbc2), vbb9

    Begin block 0xbbe
    prev=[0xb9b], succ=[]
    =================================
    0xbbe: vbbe(0x0) = CONST 
    0xbc1: REVERT vbbe(0x0), vbbe(0x0)

    Begin block 0xbc2
    prev=[0xb9b], succ=[0xbe4, 0xbe8]
    =================================
    0xbc3: vbc3(0x1) = CONST 
    0xbc5: vbc5(0xa0) = CONST 
    0xbc7: vbc7(0x2) = CONST 
    0xbc9: vbc9(0x10000000000000000000000000000000000000000) = EXP vbc7(0x2), vbc5(0xa0)
    0xbca: vbca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc9(0x10000000000000000000000000000000000000000), vbc3(0x1)
    0xbcc: vbcc = AND vb61arg2, vbca(0xffffffffffffffffffffffffffffffffffffffff)
    0xbcd: vbcd(0x0) = CONST 
    0xbd1: MSTORE vbcd(0x0), vbcc
    0xbd2: vbd2(0x9) = CONST 
    0xbd4: vbd4(0x20) = CONST 
    0xbd6: MSTORE vbd4(0x20), vbd2(0x9)
    0xbd7: vbd7(0x40) = CONST 
    0xbda: vbda = SHA3 vbcd(0x0), vbd7(0x40)
    0xbdb: vbdb = SLOAD vbda
    0xbdc: vbdc(0xff) = CONST 
    0xbde: vbde = AND vbdc(0xff), vbdb
    0xbdf: vbdf = ISZERO vbde
    0xbe0: vbe0(0xbe8) = CONST 
    0xbe3: JUMPI vbe0(0xbe8), vbdf

    Begin block 0xbe4
    prev=[0xbc2], succ=[]
    =================================
    0xbe4: vbe4(0x0) = CONST 
    0xbe7: REVERT vbe4(0x0), vbe4(0x0)

    Begin block 0xbe8
    prev=[0xbc2], succ=[0xc0a, 0xc0e]
    =================================
    0xbe9: vbe9(0x1) = CONST 
    0xbeb: vbeb(0xa0) = CONST 
    0xbed: vbed(0x2) = CONST 
    0xbef: vbef(0x10000000000000000000000000000000000000000) = EXP vbed(0x2), vbeb(0xa0)
    0xbf0: vbf0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbef(0x10000000000000000000000000000000000000000), vbe9(0x1)
    0xbf2: vbf2 = AND vb61arg1, vbf0(0xffffffffffffffffffffffffffffffffffffffff)
    0xbf3: vbf3(0x0) = CONST 
    0xbf7: MSTORE vbf3(0x0), vbf2
    0xbf8: vbf8(0x9) = CONST 
    0xbfa: vbfa(0x20) = CONST 
    0xbfc: MSTORE vbfa(0x20), vbf8(0x9)
    0xbfd: vbfd(0x40) = CONST 
    0xc00: vc00 = SHA3 vbf3(0x0), vbfd(0x40)
    0xc01: vc01 = SLOAD vc00
    0xc02: vc02(0xff) = CONST 
    0xc04: vc04 = AND vc02(0xff), vc01
    0xc05: vc05 = ISZERO vc04
    0xc06: vc06(0xc0e) = CONST 
    0xc09: JUMPI vc06(0xc0e), vc05

    Begin block 0xc0a
    prev=[0xbe8], succ=[]
    =================================
    0xc0a: vc0a(0x0) = CONST 
    0xc0d: REVERT vc0a(0x0), vc0a(0x0)

    Begin block 0xc0e
    prev=[0xbe8], succ=[]
    =================================
    0xc0f: vc0f(0x1) = CONST 
    0xc11: vc11(0xa0) = CONST 
    0xc13: vc13(0x2) = CONST 
    0xc15: vc15(0x10000000000000000000000000000000000000000) = EXP vc13(0x2), vc11(0xa0)
    0xc16: vc16(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc15(0x10000000000000000000000000000000000000000), vc0f(0x1)
    0xc19: vc19 = AND vb61arg2, vc16(0xffffffffffffffffffffffffffffffffffffffff)
    0xc1a: vc1a(0x0) = CONST 
    0xc1e: MSTORE vc1a(0x0), vc19
    0xc1f: vc1f(0x5) = CONST 
    0xc21: vc21(0x20) = CONST 
    0xc25: MSTORE vc21(0x20), vc1f(0x5)
    0xc26: vc26(0x40) = CONST 
    0xc2a: vc2a = SHA3 vc1a(0x0), vc26(0x40)
    0xc2c: vc2c = SLOAD vc2a
    0xc2f: vc2f = SUB vc2c, vb61arg0
    0xc31: SSTORE vc2a, vc2f
    0xc34: vc34 = AND vb61arg1, vc16(0xffffffffffffffffffffffffffffffffffffffff)
    0xc37: MSTORE vc1a(0x0), vc34
    0xc3b: vc3b = SHA3 vc1a(0x0), vc26(0x40)
    0xc3d: vc3d = SLOAD vc3b
    0xc3f: vc3f = ADD vb61arg0, vc3d
    0xc41: SSTORE vc3b, vc3f
    0xc43: vc43 = MLOAD vc26(0x40)
    0xc46: MSTORE vc43, vb61arg0
    0xc48: vc48 = MLOAD vc26(0x40)
    0xc4b: vc4b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xc70: vc70 = SUB vc43, vc48
    0xc73: vc73 = ADD vc21(0x20), vc70
    0xc75: LOG3 vc48, vc73, vc4b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc19, vc34
    0xc79: RETURNPRIVATE vb61arg3

}

