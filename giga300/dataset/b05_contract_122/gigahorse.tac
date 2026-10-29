// ---- Gigahorse recovered facts ----
// Contract: b05_contract_122
// Public functions (19):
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
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   selfdestructs()  [0x4ed0efd1]
//   setPrices(uint256)  [0xa3201daa]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (6):
//   burn(uint256) guarded by 0x5
//   burnFrom(address,uint256) guarded by 0x6
//   selfdestructs() guarded by stor0x0_0_19 [owner/access-guarded]
//   setPrices(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x252fe]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x194fe: v194fe(0x252fe) = CONST 
    0x1951e: JUMPI v194fe(0x252fe), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x25cfe]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x19efe: v19efe(0x25cfe) = CONST 
    0x19f1e: JUMPI v19efe(0x25cfe), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x266fe]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x1a8fe: v1a8fe(0x266fe) = CONST 
    0x1a91e: JUMPI v1a8fe(0x266fe), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x270fe]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1b2fe: v1b2fe(0x270fe) = CONST 
    0x1b31e: JUMPI v1b2fe(0x270fe), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x27afe]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x1bcfe: v1bcfe(0x27afe) = CONST 
    0x1bd1e: JUMPI v1bcfe(0x27afe), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x284fe]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x1c6fe: v1c6fe(0x284fe) = CONST 
    0x1c71e: JUMPI v1c6fe(0x284fe), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x28efe]
    =================================
    0x6d: v6d(0x42966c68) = CONST 
    0x72: v72 = EQ v6d(0x42966c68), v34
    0x1d0fe: v1d0fe(0x28efe) = CONST 
    0x1d11e: JUMPI v1d0fe(0x28efe), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x298fe]
    =================================
    0x78: v78(0x4ed0efd1) = CONST 
    0x7d: v7d = EQ v78(0x4ed0efd1), v34
    0x1dafe: v1dafe(0x298fe) = CONST 
    0x1db1e: JUMPI v1dafe(0x298fe), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2a2fe]
    =================================
    0x83: v83(0x70a08231) = CONST 
    0x88: v88 = EQ v83(0x70a08231), v34
    0x1e4fe: v1e4fe(0x2a2fe) = CONST 
    0x1e51e: JUMPI v1e4fe(0x2a2fe), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2acfe]
    =================================
    0x8e: v8e(0x79cc6790) = CONST 
    0x93: v93 = EQ v8e(0x79cc6790), v34
    0x1eefe: v1eefe(0x2acfe) = CONST 
    0x1ef1e: JUMPI v1eefe(0x2acfe), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2b6fe]
    =================================
    0x99: v99(0x8620410b) = CONST 
    0x9e: v9e = EQ v99(0x8620410b), v34
    0x1f8fe: v1f8fe(0x2b6fe) = CONST 
    0x1f91e: JUMPI v1f8fe(0x2b6fe), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2c0fe]
    =================================
    0xa4: va4(0x8da5cb5b) = CONST 
    0xa9: va9 = EQ va4(0x8da5cb5b), v34
    0x202fe: v202fe(0x2c0fe) = CONST 
    0x2031e: JUMPI v202fe(0x2c0fe), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2cafe]
    =================================
    0xaf: vaf(0x95d89b41) = CONST 
    0xb4: vb4 = EQ vaf(0x95d89b41), v34
    0x20cfe: v20cfe(0x2cafe) = CONST 
    0x20d1e: JUMPI v20cfe(0x2cafe), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2d4fe]
    =================================
    0xba: vba(0xa3201daa) = CONST 
    0xbf: vbf = EQ vba(0xa3201daa), v34
    0x216fe: v216fe(0x2d4fe) = CONST 
    0x2171e: JUMPI v216fe(0x2d4fe), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2defe]
    =================================
    0xc5: vc5(0xa6f2ae3a) = CONST 
    0xca: vca = EQ vc5(0xa6f2ae3a), v34
    0x220fe: v220fe(0x2defe) = CONST 
    0x2211e: JUMPI v220fe(0x2defe), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2e8fe]
    =================================
    0xd0: vd0(0xa9059cbb) = CONST 
    0xd5: vd5 = EQ vd0(0xa9059cbb), v34
    0x22afe: v22afe(0x2e8fe) = CONST 
    0x22b1e: JUMPI v22afe(0x2e8fe), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2f2fe]
    =================================
    0xdb: vdb(0xcae9ca51) = CONST 
    0xe0: ve0 = EQ vdb(0xcae9ca51), v34
    0x234fe: v234fe(0x2f2fe) = CONST 
    0x2351e: JUMPI v234fe(0x2f2fe), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2fcfe]
    =================================
    0xe6: ve6(0xdd62ed3e) = CONST 
    0xeb: veb = EQ ve6(0xdd62ed3e), v34
    0x23efe: v23efe(0x2fcfe) = CONST 
    0x23f1e: JUMPI v23efe(0x2fcfe), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0x252fe, 0x306fe]
    =================================
    0xf1: vf1(0xf2fde38b) = CONST 
    0xf6: vf6 = EQ vf1(0xf2fde38b), v34
    0x248fe: v248fe(0x306fe) = CONST 
    0x2491e: JUMPI v248fe(0x306fe), vf6

    Begin block 0x252fe
    prev=[0x0, 0xf0], succ=[]
    =================================
    0x2531e: v2531e(0xfb) = CONST 
    0x2533e: CALLPRIVATE v2531e(0xfb)

    Begin block 0x306fe
    prev=[0xf0], succ=[]
    =================================
    0x3071e: v3071e(0x41c) = CONST 
    0x3073e: CALLPRIVATE v3071e(0x41c)

    Begin block 0x2fcfe
    prev=[0xe5], succ=[]
    =================================
    0x2fd1e: v2fd1e(0x3f5) = CONST 
    0x2fd3e: CALLPRIVATE v2fd1e(0x3f5)

    Begin block 0x2f2fe
    prev=[0xda], succ=[]
    =================================
    0x2f31e: v2f31e(0x38c) = CONST 
    0x2f33e: CALLPRIVATE v2f31e(0x38c)

    Begin block 0x2e8fe
    prev=[0xcf], succ=[]
    =================================
    0x2e91e: v2e91e(0x368) = CONST 
    0x2e93e: CALLPRIVATE v2e91e(0x368)

    Begin block 0x2defe
    prev=[0xc4], succ=[]
    =================================
    0x2df1e: v2df1e(0x360) = CONST 
    0x2df3e: CALLPRIVATE v2df1e(0x360)

    Begin block 0x2d4fe
    prev=[0xb9], succ=[]
    =================================
    0x2d51e: v2d51e(0x348) = CONST 
    0x2d53e: CALLPRIVATE v2d51e(0x348)

    Begin block 0x2cafe
    prev=[0xae], succ=[]
    =================================
    0x2cb1e: v2cb1e(0x333) = CONST 
    0x2cb3e: CALLPRIVATE v2cb1e(0x333)

    Begin block 0x2c0fe
    prev=[0xa3], succ=[]
    =================================
    0x2c11e: v2c11e(0x302) = CONST 
    0x2c13e: CALLPRIVATE v2c11e(0x302)

    Begin block 0x2b6fe
    prev=[0x98], succ=[]
    =================================
    0x2b71e: v2b71e(0x2ed) = CONST 
    0x2b73e: CALLPRIVATE v2b71e(0x2ed)

    Begin block 0x2acfe
    prev=[0x8d], succ=[]
    =================================
    0x2ad1e: v2ad1e(0x2c9) = CONST 
    0x2ad3e: CALLPRIVATE v2ad1e(0x2c9)

    Begin block 0x2a2fe
    prev=[0x82], succ=[]
    =================================
    0x2a31e: v2a31e(0x2a8) = CONST 
    0x2a33e: CALLPRIVATE v2a31e(0x2a8)

    Begin block 0x298fe
    prev=[0x77], succ=[]
    =================================
    0x2991e: v2991e(0x29e) = CONST 
    0x2993e: CALLPRIVATE v2991e(0x29e)

    Begin block 0x28efe
    prev=[0x6c], succ=[]
    =================================
    0x28f1e: v28f1e(0x286) = CONST 
    0x28f3e: CALLPRIVATE v28f1e(0x286)

    Begin block 0x284fe
    prev=[0x61], succ=[]
    =================================
    0x2851e: v2851e(0x25b) = CONST 
    0x2853e: CALLPRIVATE v2851e(0x25b)

    Begin block 0x27afe
    prev=[0x56], succ=[]
    =================================
    0x27b1e: v27b1e(0x231) = CONST 
    0x27b3e: CALLPRIVATE v27b1e(0x231)

    Begin block 0x270fe
    prev=[0x4b], succ=[]
    =================================
    0x2711e: v2711e(0x20a) = CONST 
    0x2713e: CALLPRIVATE v2711e(0x20a)

    Begin block 0x266fe
    prev=[0x40], succ=[]
    =================================
    0x2671e: v2671e(0x1d2) = CONST 
    0x2673e: CALLPRIVATE v2671e(0x1d2)

    Begin block 0x25cfe
    prev=[0xd], succ=[]
    =================================
    0x25d1e: v25d1e(0x148) = CONST 
    0x25d3e: CALLPRIVATE v25d1e(0x148)

}

function name()() public {
    Begin block 0x148
    prev=[], succ=[0x150, 0x154]
    =================================
    0x149: v149 = CALLVALUE 
    0x14b: v14b = ISZERO v149
    0x14c: v14c(0x154) = CONST 
    0x14f: JUMPI v14c(0x154), v14b

    Begin block 0x150
    prev=[0x148], succ=[]
    =================================
    0x150: v150(0x0) = CONST 
    0x153: REVERT v150(0x0), v150(0x0)

    Begin block 0x154
    prev=[0x148], succ=[0xa0d8]
    =================================
    0x156: v156(0xa0d8) = CONST 
    0x159: v159(0x509) = CONST 
    0x15c: v15c_0, v15c_1 = CALLPRIVATE v159(0x509), v156(0xa0d8)

    Begin block 0xa0d8
    prev=[0x154], succ=[0x17f0x148]
    =================================
    0xa0d9: va0d9(0x40) = CONST 
    0xa0dc: va0dc = MLOAD va0d9(0x40)
    0xa0dd: va0dd(0x20) = CONST 
    0xa0e1: MSTORE va0dc, va0dd(0x20)
    0xa0e3: va0e3 = MLOAD v15c_0
    0xa0e6: va0e6 = ADD va0dc, va0dd(0x20)
    0xa0e7: MSTORE va0e6, va0e3
    0xa0e9: va0e9 = MLOAD v15c_0
    0xa0f0: va0f0 = ADD va0dc, va0d9(0x40)
    0xa0f3: va0f3 = ADD v15c_0, va0dd(0x20)
    0xa0f8: va0f8(0x0) = CONST 
    0xb3b7: vb3b7(0x17f) = CONST 
    0xb3d7: JUMP vb3b7(0x17f)

    Begin block 0x17f0x148
    prev=[0xa0d8, 0x1880x148], succ=[0x1880x148, 0x1970x148]
    =================================
    0x17f0x148_0x0: v17f148_0 = PHI va0f8(0x0), v148192
    0x1820x148: v148182 = LT v17f148_0, va0e9
    0x1830x148: v148183 = ISZERO v148182
    0x1840x148: v148184(0x197) = CONST 
    0x1870x148: JUMPI v148184(0x197), v148183

    Begin block 0x1880x148
    prev=[0x17f0x148], succ=[0x17f0x148]
    =================================
    0x1880x148_0x0: v188148_0 = PHI va0f8(0x0), v148192
    0x18a0x148: v14818a = ADD v188148_0, va0f3
    0x18b0x148: v14818b = MLOAD v14818a
    0x18e0x148: v14818e = ADD v188148_0, va0f0
    0x18f0x148: MSTORE v14818e, v14818b
    0x1900x148: v148190(0x20) = CONST 
    0x1920x148: v148192 = ADD v148190(0x20), v188148_0
    0x1930x148: v148193(0x17f) = CONST 
    0x1960x148: JUMP v148193(0x17f)

    Begin block 0x1970x148
    prev=[0x17f0x148], succ=[0x1c40x148, 0x1ab0x148]
    =================================
    0x1a00x148: v1481a0 = ADD va0e9, va0f0
    0x1a20x148: v1481a2(0x1f) = CONST 
    0x1a40x148: v1481a4 = AND v1481a2(0x1f), va0e9
    0x1a60x148: v1481a6 = ISZERO v1481a4
    0x1a70x148: v1481a7(0x1c4) = CONST 
    0x1aa0x148: JUMPI v1481a7(0x1c4), v1481a6

    Begin block 0x1c40x148
    prev=[0x1970x148, 0x1ab0x148], succ=[]
    =================================
    0x1c40x148_0x1: v1c4148_1 = PHI v1481a0, v1481c1
    0x1ca0x148: v1481ca(0x40) = CONST 
    0x1cc0x148: v1481cc = MLOAD v1481ca(0x40)
    0x1cf0x148: v1481cf = SUB v1c4148_1, v1481cc
    0x1d10x148: RETURN v1481cc, v1481cf

    Begin block 0x1ab0x148
    prev=[0x1970x148], succ=[0x1c40x148]
    =================================
    0x1ad0x148: v1481ad = SUB v1481a0, v1481a4
    0x1af0x148: v1481af = MLOAD v1481ad
    0x1b00x148: v1481b0(0x1) = CONST 
    0x1b30x148: v1481b3(0x20) = CONST 
    0x1b50x148: v1481b5 = SUB v1481b3(0x20), v1481a4
    0x1b60x148: v1481b6(0x100) = CONST 
    0x1b90x148: v1481b9 = EXP v1481b6(0x100), v1481b5
    0x1ba0x148: v1481ba = SUB v1481b9, v1481b0(0x1)
    0x1bb0x148: v1481bb = NOT v1481ba
    0x1bc0x148: v1481bc = AND v1481bb, v1481af
    0x1be0x148: MSTORE v1481ad, v1481bc
    0x1bf0x148: v1481bf(0x20) = CONST 
    0x1c10x148: v1481c1 = ADD v1481bf(0x20), v1481ad
    0x1e3c0x148: v1481e3c(0x1c4) = CONST 
    0x1e5c0x148: JUMP v1481e3c(0x1c4)

}

function approve(address,uint256)() public {
    Begin block 0x1d2
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1d3: v1d3 = CALLVALUE 
    0x1d5: v1d5 = ISZERO v1d3
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d2], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d2], succ=[0xb3f7]
    =================================
    0x1e0: v1e0(0xb3f7) = CONST 
    0x1e3: v1e3(0x1) = CONST 
    0x1e5: v1e5(0xa0) = CONST 
    0x1e7: v1e7(0x2) = CONST 
    0x1e9: v1e9(0x10000000000000000000000000000000000000000) = EXP v1e7(0x2), v1e5(0xa0)
    0x1ea: v1ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e9(0x10000000000000000000000000000000000000000), v1e3(0x1)
    0x1eb: v1eb(0x4) = CONST 
    0x1ed: v1ed = CALLDATALOAD v1eb(0x4)
    0x1ee: v1ee = AND v1ed, v1ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ef: v1ef(0x24) = CONST 
    0x1f1: v1f1 = CALLDATALOAD v1ef(0x24)
    0x1f2: v1f2(0x596) = CONST 
    0x1f5: v1f5_0 = CALLPRIVATE v1f2(0x596), v1f1, v1ee, v1e0(0xb3f7)

    Begin block 0xb3f7
    prev=[0x1de], succ=[]
    =================================
    0xb3f8: vb3f8(0x40) = CONST 
    0xb3fb: vb3fb = MLOAD vb3f8(0x40)
    0xb3fd: vb3fd = ISZERO v1f5_0
    0xb3fe: vb3fe = ISZERO vb3fd
    0xb400: MSTORE vb3fb, vb3fe
    0xb401: vb401 = MLOAD vb3f8(0x40)
    0xb405: vb405 = SUB vb3fb, vb401
    0xb406: vb406(0x20) = CONST 
    0xb408: vb408 = ADD vb406(0x20), vb405
    0xb40a: RETURN vb401, vb408

}

function totalSupply()() public {
    Begin block 0x20a
    prev=[], succ=[0x212, 0x216]
    =================================
    0x20b: v20b = CALLVALUE 
    0x20d: v20d = ISZERO v20b
    0x20e: v20e(0x216) = CONST 
    0x211: JUMPI v20e(0x216), v20d

    Begin block 0x212
    prev=[0x20a], succ=[]
    =================================
    0x212: v212(0x0) = CONST 
    0x215: REVERT v212(0x0), v212(0x0)

    Begin block 0x216
    prev=[0x20a], succ=[0x5c3]
    =================================
    0x218: v218(0xb42a) = CONST 
    0x21b: v21b(0x5c3) = CONST 
    0x21e: JUMP v21b(0x5c3)

    Begin block 0x5c3
    prev=[0x216], succ=[0xb42a]
    =================================
    0x5c4: v5c4(0x4) = CONST 
    0x5c6: v5c6 = SLOAD v5c4(0x4)
    0x5c8: JUMP v218(0xb42a)

    Begin block 0xb42a
    prev=[0x5c3], succ=[]
    =================================
    0xb42b: vb42b(0x40) = CONST 
    0xb42e: vb42e = MLOAD vb42b(0x40)
    0xb431: MSTORE vb42e, v5c6
    0xb432: vb432 = MLOAD vb42b(0x40)
    0xb436: vb436 = SUB vb42e, vb432
    0xb437: vb437(0x20) = CONST 
    0xb439: vb439 = ADD vb437(0x20), vb436
    0xb43b: RETURN vb432, vb439

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x231
    prev=[], succ=[0x239, 0x23d]
    =================================
    0x232: v232 = CALLVALUE 
    0x234: v234 = ISZERO v232
    0x235: v235(0x23d) = CONST 
    0x238: JUMPI v235(0x23d), v234

    Begin block 0x239
    prev=[0x231], succ=[]
    =================================
    0x239: v239(0x0) = CONST 
    0x23c: REVERT v239(0x0), v239(0x0)

    Begin block 0x23d
    prev=[0x231], succ=[0x5c9]
    =================================
    0x23f: v23f(0xb45b) = CONST 
    0x242: v242(0x1) = CONST 
    0x244: v244(0xa0) = CONST 
    0x246: v246(0x2) = CONST 
    0x248: v248(0x10000000000000000000000000000000000000000) = EXP v246(0x2), v244(0xa0)
    0x249: v249(0xffffffffffffffffffffffffffffffffffffffff) = SUB v248(0x10000000000000000000000000000000000000000), v242(0x1)
    0x24a: v24a(0x4) = CONST 
    0x24c: v24c = CALLDATALOAD v24a(0x4)
    0x24e: v24e = AND v249(0xffffffffffffffffffffffffffffffffffffffff), v24c
    0x250: v250(0x24) = CONST 
    0x252: v252 = CALLDATALOAD v250(0x24)
    0x253: v253 = AND v252, v249(0xffffffffffffffffffffffffffffffffffffffff)
    0x254: v254(0x44) = CONST 
    0x256: v256 = CALLDATALOAD v254(0x44)
    0x257: v257(0x5c9) = CONST 
    0x25a: JUMP v257(0x5c9)

    Begin block 0x5c9
    prev=[0x23d], succ=[0x5f5, 0x5f9]
    =================================
    0x5ca: v5ca(0x1) = CONST 
    0x5cc: v5cc(0xa0) = CONST 
    0x5ce: v5ce(0x2) = CONST 
    0x5d0: v5d0(0x10000000000000000000000000000000000000000) = EXP v5ce(0x2), v5cc(0xa0)
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d0(0x10000000000000000000000000000000000000000), v5ca(0x1)
    0x5d3: v5d3 = AND v24e, v5d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d4: v5d4(0x0) = CONST 
    0x5d8: MSTORE v5d4(0x0), v5d3
    0x5d9: v5d9(0x6) = CONST 
    0x5db: v5db(0x20) = CONST 
    0x5df: MSTORE v5db(0x20), v5d9(0x6)
    0x5e0: v5e0(0x40) = CONST 
    0x5e4: v5e4 = SHA3 v5d4(0x0), v5e0(0x40)
    0x5e5: v5e5 = CALLER 
    0x5e7: MSTORE v5d4(0x0), v5e5
    0x5ea: MSTORE v5db(0x20), v5e4
    0x5ec: v5ec = SHA3 v5d4(0x0), v5e0(0x40)
    0x5ed: v5ed = SLOAD v5ec
    0x5ef: v5ef = GT v256, v5ed
    0x5f0: v5f0 = ISZERO v5ef
    0x5f1: v5f1(0x5f9) = CONST 
    0x5f4: JUMPI v5f1(0x5f9), v5f0

    Begin block 0x5f5
    prev=[0x5c9], succ=[]
    =================================
    0x5f5: v5f5(0x0) = CONST 
    0x5f8: REVERT v5f5(0x0), v5f5(0x0)

    Begin block 0x5f9
    prev=[0x5c9], succ=[0x62e]
    =================================
    0x5fa: v5fa(0x1) = CONST 
    0x5fc: v5fc(0xa0) = CONST 
    0x5fe: v5fe(0x2) = CONST 
    0x600: v600(0x10000000000000000000000000000000000000000) = EXP v5fe(0x2), v5fc(0xa0)
    0x601: v601(0xffffffffffffffffffffffffffffffffffffffff) = SUB v600(0x10000000000000000000000000000000000000000), v5fa(0x1)
    0x603: v603 = AND v24e, v601(0xffffffffffffffffffffffffffffffffffffffff)
    0x604: v604(0x0) = CONST 
    0x608: MSTORE v604(0x0), v603
    0x609: v609(0x6) = CONST 
    0x60b: v60b(0x20) = CONST 
    0x60f: MSTORE v60b(0x20), v609(0x6)
    0x610: v610(0x40) = CONST 
    0x614: v614 = SHA3 v604(0x0), v610(0x40)
    0x615: v615 = CALLER 
    0x617: MSTORE v604(0x0), v615
    0x61a: MSTORE v60b(0x20), v614
    0x61c: v61c = SHA3 v604(0x0), v610(0x40)
    0x61e: v61e = SLOAD v61c
    0x621: v621 = SUB v61e, v256
    0x623: SSTORE v61c, v621
    0x624: v624(0x62e) = CONST 
    0x62a: v62a(0x43d) = CONST 
    0x62d: CALLPRIVATE v62a(0x43d), v256, v253, v24e, v624(0x62e)

    Begin block 0x62e
    prev=[0x5f9], succ=[0xb45b]
    =================================
    0x630: v630(0x1) = CONST 
    0x637: JUMP v23f(0xb45b)

    Begin block 0xb45b
    prev=[0x62e], succ=[]
    =================================
    0xb45c: vb45c(0x40) = CONST 
    0xb45f: vb45f = MLOAD vb45c(0x40)
    0xb461: vb461 = ISZERO v630(0x1)
    0xb462: vb462 = ISZERO vb461
    0xb464: MSTORE vb45f, vb462
    0xb465: vb465 = MLOAD vb45c(0x40)
    0xb469: vb469 = SUB vb45f, vb465
    0xb46a: vb46a(0x20) = CONST 
    0xb46c: vb46c = ADD vb46a(0x20), vb469
    0xb46e: RETURN vb465, vb46c

}

function decimals()() public {
    Begin block 0x25b
    prev=[], succ=[0x263, 0x267]
    =================================
    0x25c: v25c = CALLVALUE 
    0x25e: v25e = ISZERO v25c
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x25b], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x25b], succ=[0x638]
    =================================
    0x269: v269(0x270) = CONST 
    0x26c: v26c(0x638) = CONST 
    0x26f: JUMP v26c(0x638)

    Begin block 0x638
    prev=[0x267], succ=[0x270]
    =================================
    0x639: v639(0x3) = CONST 
    0x63b: v63b = SLOAD v639(0x3)
    0x63c: v63c(0xff) = CONST 
    0x63e: v63e = AND v63c(0xff), v63b
    0x640: JUMP v269(0x270)

    Begin block 0x270
    prev=[0x638], succ=[]
    =================================
    0x271: v271(0x40) = CONST 
    0x274: v274 = MLOAD v271(0x40)
    0x275: v275(0xff) = CONST 
    0x279: v279 = AND v63e, v275(0xff)
    0x27b: MSTORE v274, v279
    0x27c: v27c = MLOAD v271(0x40)
    0x280: v280 = SUB v274, v27c
    0x281: v281(0x20) = CONST 
    0x283: v283 = ADD v281(0x20), v280
    0x285: RETURN v27c, v283

}

function burn(uint256)() public {
    Begin block 0x286
    prev=[], succ=[0x28e, 0x292]
    =================================
    0x287: v287 = CALLVALUE 
    0x289: v289 = ISZERO v287
    0x28a: v28a(0x292) = CONST 
    0x28d: JUMPI v28a(0x292), v289

    Begin block 0x28e
    prev=[0x286], succ=[]
    =================================
    0x28e: v28e(0x0) = CONST 
    0x291: REVERT v28e(0x0), v28e(0x0)

    Begin block 0x292
    prev=[0x286], succ=[0x641]
    =================================
    0x294: v294(0xb48e) = CONST 
    0x297: v297(0x4) = CONST 
    0x299: v299 = CALLDATALOAD v297(0x4)
    0x29a: v29a(0x641) = CONST 
    0x29d: JUMP v29a(0x641)

    Begin block 0x641
    prev=[0x292], succ=[0x659, 0x65d]
    =================================
    0x642: v642 = CALLER 
    0x643: v643(0x0) = CONST 
    0x647: MSTORE v643(0x0), v642
    0x648: v648(0x5) = CONST 
    0x64a: v64a(0x20) = CONST 
    0x64c: MSTORE v64a(0x20), v648(0x5)
    0x64d: v64d(0x40) = CONST 
    0x650: v650 = SHA3 v643(0x0), v64d(0x40)
    0x651: v651 = SLOAD v650
    0x653: v653 = GT v299, v651
    0x654: v654 = ISZERO v653
    0x655: v655(0x65d) = CONST 
    0x658: JUMPI v655(0x65d), v654

    Begin block 0x659
    prev=[0x641], succ=[]
    =================================
    0x659: v659(0x0) = CONST 
    0x65c: REVERT v659(0x0), v659(0x0)

    Begin block 0x65d
    prev=[0x641], succ=[0xb48e]
    =================================
    0x65e: v65e = CALLER 
    0x65f: v65f(0x0) = CONST 
    0x663: MSTORE v65f(0x0), v65e
    0x664: v664(0x5) = CONST 
    0x666: v666(0x20) = CONST 
    0x66a: MSTORE v666(0x20), v664(0x5)
    0x66b: v66b(0x40) = CONST 
    0x670: v670 = SHA3 v65f(0x0), v66b(0x40)
    0x672: v672 = SLOAD v670
    0x675: v675 = SUB v672, v299
    0x677: SSTORE v670, v675
    0x678: v678(0x4) = CONST 
    0x67b: v67b = SLOAD v678(0x4)
    0x67e: v67e = SUB v67b, v299
    0x680: SSTORE v678(0x4), v67e
    0x682: v682 = MLOAD v66b(0x40)
    0x685: MSTORE v682, v299
    0x687: v687 = MLOAD v66b(0x40)
    0x688: v688(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x6ac: v6ac = SUB v682, v687
    0x6af: v6af = ADD v666(0x20), v6ac
    0x6b1: LOG2 v687, v6af, v688(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v65e
    0x6b3: v6b3(0x1) = CONST 
    0x6b8: JUMP v294(0xb48e)

    Begin block 0xb48e
    prev=[0x65d], succ=[]
    =================================
    0xb48f: vb48f(0x40) = CONST 
    0xb492: vb492 = MLOAD vb48f(0x40)
    0xb494: vb494 = ISZERO v6b3(0x1)
    0xb495: vb495 = ISZERO vb494
    0xb497: MSTORE vb492, vb495
    0xb498: vb498 = MLOAD vb48f(0x40)
    0xb49c: vb49c = SUB vb492, vb498
    0xb49d: vb49d(0x20) = CONST 
    0xb49f: vb49f = ADD vb49d(0x20), vb49c
    0xb4a1: RETURN vb498, vb49f

}

function selfdestructs()() public {
    Begin block 0x29e
    prev=[], succ=[0x6b9]
    =================================
    0x29f: v29f(0xb4c1) = CONST 
    0x2a2: v2a2(0x6b9) = CONST 
    0x2a5: JUMP v2a2(0x6b9)

    Begin block 0x6b9
    prev=[0x29e], succ=[0x6cc, 0x6d0]
    =================================
    0x6ba: v6ba(0x0) = CONST 
    0x6bc: v6bc = SLOAD v6ba(0x0)
    0x6bd: v6bd(0x1) = CONST 
    0x6bf: v6bf(0xa0) = CONST 
    0x6c1: v6c1(0x2) = CONST 
    0x6c3: v6c3(0x10000000000000000000000000000000000000000) = EXP v6c1(0x2), v6bf(0xa0)
    0x6c4: v6c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c3(0x10000000000000000000000000000000000000000), v6bd(0x1)
    0x6c5: v6c5 = AND v6c4(0xffffffffffffffffffffffffffffffffffffffff), v6bc
    0x6c6: v6c6 = CALLER 
    0x6c7: v6c7 = EQ v6c6, v6c5
    0x6c8: v6c8(0x6d0) = CONST 
    0x6cb: JUMPI v6c8(0x6d0), v6c7

    Begin block 0x6cc
    prev=[0x6b9], succ=[]
    =================================
    0x6cc: v6cc(0x0) = CONST 
    0x6cf: REVERT v6cc(0x0), v6cc(0x0)

    Begin block 0x6d0
    prev=[0x6b9], succ=[]
    =================================
    0x6d1: v6d1(0x0) = CONST 
    0x6d3: v6d3 = SLOAD v6d1(0x0)
    0x6d4: v6d4(0x1) = CONST 
    0x6d6: v6d6(0xa0) = CONST 
    0x6d8: v6d8(0x2) = CONST 
    0x6da: v6da(0x10000000000000000000000000000000000000000) = EXP v6d8(0x2), v6d6(0xa0)
    0x6db: v6db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6da(0x10000000000000000000000000000000000000000), v6d4(0x1)
    0x6dc: v6dc = AND v6db(0xffffffffffffffffffffffffffffffffffffffff), v6d3
    0x6dd: SELFDESTRUCT v6dc

}

function balanceOf(address)() public {
    Begin block 0x2a8
    prev=[], succ=[0x2b0, 0x2b4]
    =================================
    0x2a9: v2a9 = CALLVALUE 
    0x2ab: v2ab = ISZERO v2a9
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x2a8], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x2a8], succ=[0x6de]
    =================================
    0x2b6: v2b6(0xb4e2) = CONST 
    0x2b9: v2b9(0x1) = CONST 
    0x2bb: v2bb(0xa0) = CONST 
    0x2bd: v2bd(0x2) = CONST 
    0x2bf: v2bf(0x10000000000000000000000000000000000000000) = EXP v2bd(0x2), v2bb(0xa0)
    0x2c0: v2c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bf(0x10000000000000000000000000000000000000000), v2b9(0x1)
    0x2c1: v2c1(0x4) = CONST 
    0x2c3: v2c3 = CALLDATALOAD v2c1(0x4)
    0x2c4: v2c4 = AND v2c3, v2c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c5: v2c5(0x6de) = CONST 
    0x2c8: JUMP v2c5(0x6de)

    Begin block 0x6de
    prev=[0x2b4], succ=[0xb4e2]
    =================================
    0x6df: v6df(0x5) = CONST 
    0x6e1: v6e1(0x20) = CONST 
    0x6e3: MSTORE v6e1(0x20), v6df(0x5)
    0x6e4: v6e4(0x0) = CONST 
    0x6e8: MSTORE v6e4(0x0), v2c4
    0x6e9: v6e9(0x40) = CONST 
    0x6ec: v6ec = SHA3 v6e4(0x0), v6e9(0x40)
    0x6ed: v6ed = SLOAD v6ec
    0x6ef: JUMP v2b6(0xb4e2)

    Begin block 0xb4e2
    prev=[0x6de], succ=[]
    =================================
    0xb4e3: vb4e3(0x40) = CONST 
    0xb4e6: vb4e6 = MLOAD vb4e3(0x40)
    0xb4e9: MSTORE vb4e6, v6ed
    0xb4ea: vb4ea = MLOAD vb4e3(0x40)
    0xb4ee: vb4ee = SUB vb4e6, vb4ea
    0xb4ef: vb4ef(0x20) = CONST 
    0xb4f1: vb4f1 = ADD vb4ef(0x20), vb4ee
    0xb4f3: RETURN vb4ea, vb4f1

}

function burnFrom(address,uint256)() public {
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
    prev=[0x2c9], succ=[0x6f0]
    =================================
    0x2d7: v2d7(0xb513) = CONST 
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
    0x2e9: v2e9(0x6f0) = CONST 
    0x2ec: JUMP v2e9(0x6f0)

    Begin block 0x6f0
    prev=[0x2d5], succ=[0x711, 0x715]
    =================================
    0x6f1: v6f1(0x1) = CONST 
    0x6f3: v6f3(0xa0) = CONST 
    0x6f5: v6f5(0x2) = CONST 
    0x6f7: v6f7(0x10000000000000000000000000000000000000000) = EXP v6f5(0x2), v6f3(0xa0)
    0x6f8: v6f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f7(0x10000000000000000000000000000000000000000), v6f1(0x1)
    0x6fa: v6fa = AND v2e5, v6f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x6fb: v6fb(0x0) = CONST 
    0x6ff: MSTORE v6fb(0x0), v6fa
    0x700: v700(0x5) = CONST 
    0x702: v702(0x20) = CONST 
    0x704: MSTORE v702(0x20), v700(0x5)
    0x705: v705(0x40) = CONST 
    0x708: v708 = SHA3 v6fb(0x0), v705(0x40)
    0x709: v709 = SLOAD v708
    0x70b: v70b = GT v2e8, v709
    0x70c: v70c = ISZERO v70b
    0x70d: v70d(0x715) = CONST 
    0x710: JUMPI v70d(0x715), v70c

    Begin block 0x711
    prev=[0x6f0], succ=[]
    =================================
    0x711: v711(0x0) = CONST 
    0x714: REVERT v711(0x0), v711(0x0)

    Begin block 0x715
    prev=[0x6f0], succ=[0x741, 0x745]
    =================================
    0x716: v716(0x1) = CONST 
    0x718: v718(0xa0) = CONST 
    0x71a: v71a(0x2) = CONST 
    0x71c: v71c(0x10000000000000000000000000000000000000000) = EXP v71a(0x2), v718(0xa0)
    0x71d: v71d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71c(0x10000000000000000000000000000000000000000), v716(0x1)
    0x71f: v71f = AND v2e5, v71d(0xffffffffffffffffffffffffffffffffffffffff)
    0x720: v720(0x0) = CONST 
    0x724: MSTORE v720(0x0), v71f
    0x725: v725(0x6) = CONST 
    0x727: v727(0x20) = CONST 
    0x72b: MSTORE v727(0x20), v725(0x6)
    0x72c: v72c(0x40) = CONST 
    0x730: v730 = SHA3 v720(0x0), v72c(0x40)
    0x731: v731 = CALLER 
    0x733: MSTORE v720(0x0), v731
    0x736: MSTORE v727(0x20), v730
    0x738: v738 = SHA3 v720(0x0), v72c(0x40)
    0x739: v739 = SLOAD v738
    0x73b: v73b = GT v2e8, v739
    0x73c: v73c = ISZERO v73b
    0x73d: v73d(0x745) = CONST 
    0x740: JUMPI v73d(0x745), v73c

    Begin block 0x741
    prev=[0x715], succ=[]
    =================================
    0x741: v741(0x0) = CONST 
    0x744: REVERT v741(0x0), v741(0x0)

    Begin block 0x745
    prev=[0x715], succ=[0xb513]
    =================================
    0x746: v746(0x1) = CONST 
    0x748: v748(0xa0) = CONST 
    0x74a: v74a(0x2) = CONST 
    0x74c: v74c(0x10000000000000000000000000000000000000000) = EXP v74a(0x2), v748(0xa0)
    0x74d: v74d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74c(0x10000000000000000000000000000000000000000), v746(0x1)
    0x74f: v74f = AND v2e5, v74d(0xffffffffffffffffffffffffffffffffffffffff)
    0x750: v750(0x0) = CONST 
    0x754: MSTORE v750(0x0), v74f
    0x755: v755(0x5) = CONST 
    0x757: v757(0x20) = CONST 
    0x75b: MSTORE v757(0x20), v755(0x5)
    0x75c: v75c(0x40) = CONST 
    0x760: v760 = SHA3 v750(0x0), v75c(0x40)
    0x762: v762 = SLOAD v760
    0x765: v765 = SUB v762, v2e8
    0x767: SSTORE v760, v765
    0x768: v768(0x6) = CONST 
    0x76b: MSTORE v757(0x20), v768(0x6)
    0x76e: v76e = SHA3 v750(0x0), v75c(0x40)
    0x76f: v76f = CALLER 
    0x771: MSTORE v750(0x0), v76f
    0x773: MSTORE v757(0x20), v76e
    0x777: v777 = SHA3 v750(0x0), v75c(0x40)
    0x779: v779 = SLOAD v777
    0x77c: v77c = SUB v779, v2e8
    0x77e: SSTORE v777, v77c
    0x77f: v77f(0x4) = CONST 
    0x782: v782 = SLOAD v77f(0x4)
    0x785: v785 = SUB v782, v2e8
    0x787: SSTORE v77f(0x4), v785
    0x789: v789 = MLOAD v75c(0x40)
    0x78c: MSTORE v789, v2e8
    0x78e: v78e = MLOAD v75c(0x40)
    0x78f: v78f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x7b3: v7b3 = SUB v789, v78e
    0x7b6: v7b6 = ADD v757(0x20), v7b3
    0x7b8: LOG2 v78e, v7b6, v78f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v74f
    0x7ba: v7ba(0x1) = CONST 
    0x7c0: JUMP v2d7(0xb513)

    Begin block 0xb513
    prev=[0x745], succ=[]
    =================================
    0xb514: vb514(0x40) = CONST 
    0xb517: vb517 = MLOAD vb514(0x40)
    0xb519: vb519 = ISZERO v7ba(0x1)
    0xb51a: vb51a = ISZERO vb519
    0xb51c: MSTORE vb517, vb51a
    0xb51d: vb51d = MLOAD vb514(0x40)
    0xb521: vb521 = SUB vb517, vb51d
    0xb522: vb522(0x20) = CONST 
    0xb524: vb524 = ADD vb522(0x20), vb521
    0xb526: RETURN vb51d, vb524

}

function buyPrice()() public {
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
    prev=[0x2ed], succ=[0x7c1]
    =================================
    0x2fb: v2fb(0xb546) = CONST 
    0x2fe: v2fe(0x7c1) = CONST 
    0x301: JUMP v2fe(0x7c1)

    Begin block 0x7c1
    prev=[0x2f9], succ=[0xb546]
    =================================
    0x7c2: v7c2(0x8) = CONST 
    0x7c4: v7c4 = SLOAD v7c2(0x8)
    0x7c6: JUMP v2fb(0xb546)

    Begin block 0xb546
    prev=[0x7c1], succ=[]
    =================================
    0xb547: vb547(0x40) = CONST 
    0xb54a: vb54a = MLOAD vb547(0x40)
    0xb54d: MSTORE vb54a, v7c4
    0xb54e: vb54e = MLOAD vb547(0x40)
    0xb552: vb552 = SUB vb54a, vb54e
    0xb553: vb553(0x20) = CONST 
    0xb555: vb555 = ADD vb553(0x20), vb552
    0xb557: RETURN vb54e, vb555

}

function owner()() public {
    Begin block 0x302
    prev=[], succ=[0x30a, 0x30e]
    =================================
    0x303: v303 = CALLVALUE 
    0x305: v305 = ISZERO v303
    0x306: v306(0x30e) = CONST 
    0x309: JUMPI v306(0x30e), v305

    Begin block 0x30a
    prev=[0x302], succ=[]
    =================================
    0x30a: v30a(0x0) = CONST 
    0x30d: REVERT v30a(0x0), v30a(0x0)

    Begin block 0x30e
    prev=[0x302], succ=[0x7c7]
    =================================
    0x310: v310(0x317) = CONST 
    0x313: v313(0x7c7) = CONST 
    0x316: JUMP v313(0x7c7)

    Begin block 0x7c7
    prev=[0x30e], succ=[0x317]
    =================================
    0x7c8: v7c8(0x0) = CONST 
    0x7ca: v7ca = SLOAD v7c8(0x0)
    0x7cb: v7cb(0x1) = CONST 
    0x7cd: v7cd(0xa0) = CONST 
    0x7cf: v7cf(0x2) = CONST 
    0x7d1: v7d1(0x10000000000000000000000000000000000000000) = EXP v7cf(0x2), v7cd(0xa0)
    0x7d2: v7d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d1(0x10000000000000000000000000000000000000000), v7cb(0x1)
    0x7d3: v7d3 = AND v7d2(0xffffffffffffffffffffffffffffffffffffffff), v7ca
    0x7d5: JUMP v310(0x317)

    Begin block 0x317
    prev=[0x7c7], succ=[]
    =================================
    0x318: v318(0x40) = CONST 
    0x31b: v31b = MLOAD v318(0x40)
    0x31c: v31c(0x1) = CONST 
    0x31e: v31e(0xa0) = CONST 
    0x320: v320(0x2) = CONST 
    0x322: v322(0x10000000000000000000000000000000000000000) = EXP v320(0x2), v31e(0xa0)
    0x323: v323(0xffffffffffffffffffffffffffffffffffffffff) = SUB v322(0x10000000000000000000000000000000000000000), v31c(0x1)
    0x326: v326 = AND v7d3, v323(0xffffffffffffffffffffffffffffffffffffffff)
    0x328: MSTORE v31b, v326
    0x329: v329 = MLOAD v318(0x40)
    0x32d: v32d = SUB v31b, v329
    0x32e: v32e(0x20) = CONST 
    0x330: v330 = ADD v32e(0x20), v32d
    0x332: RETURN v329, v330

}

function symbol()() public {
    Begin block 0x333
    prev=[], succ=[0x33b, 0x33f]
    =================================
    0x334: v334 = CALLVALUE 
    0x336: v336 = ISZERO v334
    0x337: v337(0x33f) = CONST 
    0x33a: JUMPI v337(0x33f), v336

    Begin block 0x33b
    prev=[0x333], succ=[]
    =================================
    0x33b: v33b(0x0) = CONST 
    0x33e: REVERT v33b(0x0), v33b(0x0)

    Begin block 0x33f
    prev=[0x333], succ=[0xb577]
    =================================
    0x341: v341(0xb577) = CONST 
    0x344: v344(0x7d6) = CONST 
    0x347: v347_0, v347_1 = CALLPRIVATE v344(0x7d6), v341(0xb577)

    Begin block 0xb577
    prev=[0x33f], succ=[0x17f0x333]
    =================================
    0xb578: vb578(0x40) = CONST 
    0xb57b: vb57b = MLOAD vb578(0x40)
    0xb57c: vb57c(0x20) = CONST 
    0xb580: MSTORE vb57b, vb57c(0x20)
    0xb582: vb582 = MLOAD v347_0
    0xb585: vb585 = ADD vb57b, vb57c(0x20)
    0xb586: MSTORE vb585, vb582
    0xb588: vb588 = MLOAD v347_0
    0xb58f: vb58f = ADD vb57b, vb578(0x40)
    0xb592: vb592 = ADD v347_0, vb57c(0x20)
    0xb597: vb597(0x0) = CONST 
    0xc856: vc856(0x17f) = CONST 
    0xc876: JUMP vc856(0x17f)

    Begin block 0x17f0x333
    prev=[0xb577, 0x1880x333], succ=[0x1970x333, 0x1880x333]
    =================================
    0x17f0x333_0x0: v17f333_0 = PHI vb597(0x0), v333192
    0x1820x333: v333182 = LT v17f333_0, vb588
    0x1830x333: v333183 = ISZERO v333182
    0x1840x333: v333184(0x197) = CONST 
    0x1870x333: JUMPI v333184(0x197), v333183

    Begin block 0x1970x333
    prev=[0x17f0x333], succ=[0x1ab0x333, 0x1c40x333]
    =================================
    0x1a00x333: v3331a0 = ADD vb588, vb58f
    0x1a20x333: v3331a2(0x1f) = CONST 
    0x1a40x333: v3331a4 = AND v3331a2(0x1f), vb588
    0x1a60x333: v3331a6 = ISZERO v3331a4
    0x1a70x333: v3331a7(0x1c4) = CONST 
    0x1aa0x333: JUMPI v3331a7(0x1c4), v3331a6

    Begin block 0x1ab0x333
    prev=[0x1970x333], succ=[0x1c40x333]
    =================================
    0x1ad0x333: v3331ad = SUB v3331a0, v3331a4
    0x1af0x333: v3331af = MLOAD v3331ad
    0x1b00x333: v3331b0(0x1) = CONST 
    0x1b30x333: v3331b3(0x20) = CONST 
    0x1b50x333: v3331b5 = SUB v3331b3(0x20), v3331a4
    0x1b60x333: v3331b6(0x100) = CONST 
    0x1b90x333: v3331b9 = EXP v3331b6(0x100), v3331b5
    0x1ba0x333: v3331ba = SUB v3331b9, v3331b0(0x1)
    0x1bb0x333: v3331bb = NOT v3331ba
    0x1bc0x333: v3331bc = AND v3331bb, v3331af
    0x1be0x333: MSTORE v3331ad, v3331bc
    0x1bf0x333: v3331bf(0x20) = CONST 
    0x1c10x333: v3331c1 = ADD v3331bf(0x20), v3331ad
    0x1e3c0x333: v3331e3c(0x1c4) = CONST 
    0x1e5c0x333: JUMP v3331e3c(0x1c4)

    Begin block 0x1c40x333
    prev=[0x1970x333, 0x1ab0x333], succ=[]
    =================================
    0x1c40x333_0x1: v1c4333_1 = PHI v3331c1, v3331a0
    0x1ca0x333: v3331ca(0x40) = CONST 
    0x1cc0x333: v3331cc = MLOAD v3331ca(0x40)
    0x1cf0x333: v3331cf = SUB v1c4333_1, v3331cc
    0x1d10x333: RETURN v3331cc, v3331cf

    Begin block 0x1880x333
    prev=[0x17f0x333], succ=[0x17f0x333]
    =================================
    0x1880x333_0x0: v188333_0 = PHI vb597(0x0), v333192
    0x18a0x333: v33318a = ADD v188333_0, vb592
    0x18b0x333: v33318b = MLOAD v33318a
    0x18e0x333: v33318e = ADD v188333_0, vb58f
    0x18f0x333: MSTORE v33318e, v33318b
    0x1900x333: v333190(0x20) = CONST 
    0x1920x333: v333192 = ADD v333190(0x20), v188333_0
    0x1930x333: v333193(0x17f) = CONST 
    0x1960x333: JUMP v333193(0x17f)

}

function setPrices(uint256)() public {
    Begin block 0x348
    prev=[], succ=[0x350, 0x354]
    =================================
    0x349: v349 = CALLVALUE 
    0x34b: v34b = ISZERO v349
    0x34c: v34c(0x354) = CONST 
    0x34f: JUMPI v34c(0x354), v34b

    Begin block 0x350
    prev=[0x348], succ=[]
    =================================
    0x350: v350(0x0) = CONST 
    0x353: REVERT v350(0x0), v350(0x0)

    Begin block 0x354
    prev=[0x348], succ=[0x82e]
    =================================
    0x356: v356(0xc896) = CONST 
    0x359: v359(0x4) = CONST 
    0x35b: v35b = CALLDATALOAD v359(0x4)
    0x35c: v35c(0x82e) = CONST 
    0x35f: JUMP v35c(0x82e)

    Begin block 0x82e
    prev=[0x354], succ=[0x841, 0x845]
    =================================
    0x82f: v82f(0x0) = CONST 
    0x831: v831 = SLOAD v82f(0x0)
    0x832: v832(0x1) = CONST 
    0x834: v834(0xa0) = CONST 
    0x836: v836(0x2) = CONST 
    0x838: v838(0x10000000000000000000000000000000000000000) = EXP v836(0x2), v834(0xa0)
    0x839: v839(0xffffffffffffffffffffffffffffffffffffffff) = SUB v838(0x10000000000000000000000000000000000000000), v832(0x1)
    0x83a: v83a = AND v839(0xffffffffffffffffffffffffffffffffffffffff), v831
    0x83b: v83b = CALLER 
    0x83c: v83c = EQ v83b, v83a
    0x83d: v83d(0x845) = CONST 
    0x840: JUMPI v83d(0x845), v83c

    Begin block 0x841
    prev=[0x82e], succ=[]
    =================================
    0x841: v841(0x0) = CONST 
    0x844: REVERT v841(0x0), v841(0x0)

    Begin block 0x845
    prev=[0x82e], succ=[0xc896]
    =================================
    0x846: v846(0x8) = CONST 
    0x848: SSTORE v846(0x8), v35b
    0x849: JUMP v356(0xc896)

    Begin block 0xc896
    prev=[0x845], succ=[]
    =================================
    0xc897: STOP 

}

function buy()() public {
    Begin block 0x360
    prev=[], succ=[0xc8b7]
    =================================
    0x361: v361(0xc8b7) = CONST 
    0x364: v364(0x84a) = CONST 
    0x367: CALLPRIVATE v364(0x84a), v361(0xc8b7)

    Begin block 0xc8b7
    prev=[0x360], succ=[]
    =================================
    0xc8b8: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x368
    prev=[], succ=[0x370, 0x374]
    =================================
    0x369: v369 = CALLVALUE 
    0x36b: v36b = ISZERO v369
    0x36c: v36c(0x374) = CONST 
    0x36f: JUMPI v36c(0x374), v36b

    Begin block 0x370
    prev=[0x368], succ=[]
    =================================
    0x370: v370(0x0) = CONST 
    0x373: REVERT v370(0x0), v370(0x0)

    Begin block 0x374
    prev=[0x368], succ=[0xc8d8]
    =================================
    0x376: v376(0xc8d8) = CONST 
    0x379: v379(0x1) = CONST 
    0x37b: v37b(0xa0) = CONST 
    0x37d: v37d(0x2) = CONST 
    0x37f: v37f(0x10000000000000000000000000000000000000000) = EXP v37d(0x2), v37b(0xa0)
    0x380: v380(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37f(0x10000000000000000000000000000000000000000), v379(0x1)
    0x381: v381(0x4) = CONST 
    0x383: v383 = CALLDATALOAD v381(0x4)
    0x384: v384 = AND v383, v380(0xffffffffffffffffffffffffffffffffffffffff)
    0x385: v385(0x24) = CONST 
    0x387: v387 = CALLDATALOAD v385(0x24)
    0x388: v388(0x86a) = CONST 
    0x38b: CALLPRIVATE v388(0x86a), v387, v384, v376(0xc8d8)

    Begin block 0xc8d8
    prev=[0x374], succ=[]
    =================================
    0xc8d9: STOP 

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x38c
    prev=[], succ=[0x394, 0x398]
    =================================
    0x38d: v38d = CALLVALUE 
    0x38f: v38f = ISZERO v38d
    0x390: v390(0x398) = CONST 
    0x393: JUMPI v390(0x398), v38f

    Begin block 0x394
    prev=[0x38c], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x397: REVERT v394(0x0), v394(0x0)

    Begin block 0x398
    prev=[0x38c], succ=[0xc8f9]
    =================================
    0x39a: v39a(0x40) = CONST 
    0x39d: v39d = MLOAD v39a(0x40)
    0x39e: v39e(0x20) = CONST 
    0x3a0: v3a0(0x4) = CONST 
    0x3a2: v3a2(0x44) = CONST 
    0x3a4: v3a4 = CALLDATALOAD v3a2(0x44)
    0x3a7: v3a7 = ADD v3a4, v3a0(0x4)
    0x3a8: v3a8 = CALLDATALOAD v3a7
    0x3a9: v3a9(0x1f) = CONST 
    0x3ac: v3ac = ADD v3a8, v3a9(0x1f)
    0x3af: v3af = DIV v3ac, v39e(0x20)
    0x3b1: v3b1 = MUL v39e(0x20), v3af
    0x3b3: v3b3 = ADD v39d, v3b1
    0x3b5: v3b5 = ADD v39e(0x20), v3b3
    0x3b8: MSTORE v39a(0x40), v3b5
    0x3bb: MSTORE v39d, v3a8
    0x3bc: v3bc(0xc8f9) = CONST 
    0x3c1: v3c1 = CALLDATALOAD v3a0(0x4)
    0x3c2: v3c2(0x1) = CONST 
    0x3c4: v3c4(0xa0) = CONST 
    0x3c6: v3c6(0x2) = CONST 
    0x3c8: v3c8(0x10000000000000000000000000000000000000000) = EXP v3c6(0x2), v3c4(0xa0)
    0x3c9: v3c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c8(0x10000000000000000000000000000000000000000), v3c2(0x1)
    0x3ca: v3ca = AND v3c9(0xffffffffffffffffffffffffffffffffffffffff), v3c1
    0x3cc: v3cc(0x24) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cc(0x24)
    0x3d1: v3d1 = CALLDATASIZE 
    0x3d4: v3d4(0x64) = CONST 
    0x3d8: v3d8 = ADD v3cc(0x24), v3a4
    0x3de: v3de = ADD v39d, v39e(0x20)
    0x3e4: CALLDATACOPY v3de, v3d8, v3a8
    0x3e9: v3e9(0x879) = CONST 
    0x3f4: v3f4_0 = CALLPRIVATE v3e9(0x879), v39d, v3cf, v3ca, v3bc(0xc8f9)

    Begin block 0xc8f9
    prev=[0x398], succ=[]
    =================================
    0xc8fa: vc8fa(0x40) = CONST 
    0xc8fd: vc8fd = MLOAD vc8fa(0x40)
    0xc8ff: vc8ff = ISZERO v3f4_0
    0xc900: vc900 = ISZERO vc8ff
    0xc902: MSTORE vc8fd, vc900
    0xc903: vc903 = MLOAD vc8fa(0x40)
    0xc907: vc907 = SUB vc8fd, vc903
    0xc908: vc908(0x20) = CONST 
    0xc90a: vc90a = ADD vc908(0x20), vc907
    0xc90c: RETURN vc903, vc90a

}

function allowance(address,address)() public {
    Begin block 0x3f5
    prev=[], succ=[0x3fd, 0x401]
    =================================
    0x3f6: v3f6 = CALLVALUE 
    0x3f8: v3f8 = ISZERO v3f6
    0x3f9: v3f9(0x401) = CONST 
    0x3fc: JUMPI v3f9(0x401), v3f8

    Begin block 0x3fd
    prev=[0x3f5], succ=[]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x400: REVERT v3fd(0x0), v3fd(0x0)

    Begin block 0x401
    prev=[0x3f5], succ=[0x992]
    =================================
    0x403: v403(0xc92c) = CONST 
    0x406: v406(0x1) = CONST 
    0x408: v408(0xa0) = CONST 
    0x40a: v40a(0x2) = CONST 
    0x40c: v40c(0x10000000000000000000000000000000000000000) = EXP v40a(0x2), v408(0xa0)
    0x40d: v40d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40c(0x10000000000000000000000000000000000000000), v406(0x1)
    0x40e: v40e(0x4) = CONST 
    0x410: v410 = CALLDATALOAD v40e(0x4)
    0x412: v412 = AND v40d(0xffffffffffffffffffffffffffffffffffffffff), v410
    0x414: v414(0x24) = CONST 
    0x416: v416 = CALLDATALOAD v414(0x24)
    0x417: v417 = AND v416, v40d(0xffffffffffffffffffffffffffffffffffffffff)
    0x418: v418(0x992) = CONST 
    0x41b: JUMP v418(0x992)

    Begin block 0x992
    prev=[0x401], succ=[0xc92c]
    =================================
    0x993: v993(0x6) = CONST 
    0x995: v995(0x20) = CONST 
    0x999: MSTORE v995(0x20), v993(0x6)
    0x99a: v99a(0x0) = CONST 
    0x99e: MSTORE v99a(0x0), v412
    0x99f: v99f(0x40) = CONST 
    0x9a3: v9a3 = SHA3 v99a(0x0), v99f(0x40)
    0x9a6: MSTORE v995(0x20), v9a3
    0x9a9: MSTORE v99a(0x0), v417
    0x9ab: v9ab = SHA3 v99a(0x0), v99f(0x40)
    0x9ac: v9ac = SLOAD v9ab
    0x9ae: JUMP v403(0xc92c)

    Begin block 0xc92c
    prev=[0x992], succ=[]
    =================================
    0xc92d: vc92d(0x40) = CONST 
    0xc930: vc930 = MLOAD vc92d(0x40)
    0xc933: MSTORE vc930, v9ac
    0xc934: vc934 = MLOAD vc92d(0x40)
    0xc938: vc938 = SUB vc930, vc934
    0xc939: vc939(0x20) = CONST 
    0xc93b: vc93b = ADD vc939(0x20), vc938
    0xc93d: RETURN vc934, vc93b

}

function transferOwnership(address)() public {
    Begin block 0x41c
    prev=[], succ=[0x424, 0x428]
    =================================
    0x41d: v41d = CALLVALUE 
    0x41f: v41f = ISZERO v41d
    0x420: v420(0x428) = CONST 
    0x423: JUMPI v420(0x428), v41f

    Begin block 0x424
    prev=[0x41c], succ=[]
    =================================
    0x424: v424(0x0) = CONST 
    0x427: REVERT v424(0x0), v424(0x0)

    Begin block 0x428
    prev=[0x41c], succ=[0x9af]
    =================================
    0x42a: v42a(0xc95d) = CONST 
    0x42d: v42d(0x1) = CONST 
    0x42f: v42f(0xa0) = CONST 
    0x431: v431(0x2) = CONST 
    0x433: v433(0x10000000000000000000000000000000000000000) = EXP v431(0x2), v42f(0xa0)
    0x434: v434(0xffffffffffffffffffffffffffffffffffffffff) = SUB v433(0x10000000000000000000000000000000000000000), v42d(0x1)
    0x435: v435(0x4) = CONST 
    0x437: v437 = CALLDATALOAD v435(0x4)
    0x438: v438 = AND v437, v434(0xffffffffffffffffffffffffffffffffffffffff)
    0x439: v439(0x9af) = CONST 
    0x43c: JUMP v439(0x9af)

    Begin block 0x9af
    prev=[0x428], succ=[0x9c2, 0x9c6]
    =================================
    0x9b0: v9b0(0x0) = CONST 
    0x9b2: v9b2 = SLOAD v9b0(0x0)
    0x9b3: v9b3(0x1) = CONST 
    0x9b5: v9b5(0xa0) = CONST 
    0x9b7: v9b7(0x2) = CONST 
    0x9b9: v9b9(0x10000000000000000000000000000000000000000) = EXP v9b7(0x2), v9b5(0xa0)
    0x9ba: v9ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b9(0x10000000000000000000000000000000000000000), v9b3(0x1)
    0x9bb: v9bb = AND v9ba(0xffffffffffffffffffffffffffffffffffffffff), v9b2
    0x9bc: v9bc = CALLER 
    0x9bd: v9bd = EQ v9bc, v9bb
    0x9be: v9be(0x9c6) = CONST 
    0x9c1: JUMPI v9be(0x9c6), v9bd

    Begin block 0x9c2
    prev=[0x9af], succ=[]
    =================================
    0x9c2: v9c2(0x0) = CONST 
    0x9c5: REVERT v9c2(0x0), v9c2(0x0)

    Begin block 0x9c6
    prev=[0x9af], succ=[0xc95d]
    =================================
    0x9c7: v9c7(0x0) = CONST 
    0x9ca: v9ca = SLOAD v9c7(0x0)
    0x9cb: v9cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e0: v9e0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v9cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x9e1: v9e1 = AND v9e0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v9ca
    0x9e2: v9e2(0x1) = CONST 
    0x9e4: v9e4(0xa0) = CONST 
    0x9e6: v9e6(0x2) = CONST 
    0x9e8: v9e8(0x10000000000000000000000000000000000000000) = EXP v9e6(0x2), v9e4(0xa0)
    0x9e9: v9e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9e8(0x10000000000000000000000000000000000000000), v9e2(0x1)
    0x9ed: v9ed = AND v9e9(0xffffffffffffffffffffffffffffffffffffffff), v438
    0x9f1: v9f1 = OR v9ed, v9e1
    0x9f3: SSTORE v9c7(0x0), v9f1
    0x9f4: JUMP v42a(0xc95d)

    Begin block 0xc95d
    prev=[0x9c6], succ=[]
    =================================
    0xc95e: STOP 

}

function 0x43d(v43darg0, v43darg1, v43darg2, v43darg3) private {
    Begin block 0x43d
    prev=[], succ=[0x44e, 0x452]
    =================================
    0x43e: v43e(0x1) = CONST 
    0x440: v440(0xa0) = CONST 
    0x442: v442(0x2) = CONST 
    0x444: v444(0x10000000000000000000000000000000000000000) = EXP v442(0x2), v440(0xa0)
    0x445: v445(0xffffffffffffffffffffffffffffffffffffffff) = SUB v444(0x10000000000000000000000000000000000000000), v43e(0x1)
    0x447: v447 = AND v43darg1, v445(0xffffffffffffffffffffffffffffffffffffffff)
    0x448: v448 = ISZERO v447
    0x449: v449 = ISZERO v448
    0x44a: v44a(0x452) = CONST 
    0x44d: JUMPI v44a(0x452), v449

    Begin block 0x44e
    prev=[0x43d], succ=[]
    =================================
    0x44e: v44e(0x0) = CONST 
    0x451: REVERT v44e(0x0), v44e(0x0)

    Begin block 0x452
    prev=[0x43d], succ=[0x473, 0x477]
    =================================
    0x453: v453(0x1) = CONST 
    0x455: v455(0xa0) = CONST 
    0x457: v457(0x2) = CONST 
    0x459: v459(0x10000000000000000000000000000000000000000) = EXP v457(0x2), v455(0xa0)
    0x45a: v45a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v459(0x10000000000000000000000000000000000000000), v453(0x1)
    0x45c: v45c = AND v43darg2, v45a(0xffffffffffffffffffffffffffffffffffffffff)
    0x45d: v45d(0x0) = CONST 
    0x461: MSTORE v45d(0x0), v45c
    0x462: v462(0x5) = CONST 
    0x464: v464(0x20) = CONST 
    0x466: MSTORE v464(0x20), v462(0x5)
    0x467: v467(0x40) = CONST 
    0x46a: v46a = SHA3 v45d(0x0), v467(0x40)
    0x46b: v46b = SLOAD v46a
    0x46d: v46d = GT v43darg0, v46b
    0x46e: v46e = ISZERO v46d
    0x46f: v46f(0x477) = CONST 
    0x472: JUMPI v46f(0x477), v46e

    Begin block 0x473
    prev=[0x452], succ=[]
    =================================
    0x473: v473(0x0) = CONST 
    0x476: REVERT v473(0x0), v473(0x0)

    Begin block 0x477
    prev=[0x452], succ=[0x499, 0x49d]
    =================================
    0x478: v478(0x1) = CONST 
    0x47a: v47a(0xa0) = CONST 
    0x47c: v47c(0x2) = CONST 
    0x47e: v47e(0x10000000000000000000000000000000000000000) = EXP v47c(0x2), v47a(0xa0)
    0x47f: v47f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v47e(0x10000000000000000000000000000000000000000), v478(0x1)
    0x481: v481 = AND v43darg1, v47f(0xffffffffffffffffffffffffffffffffffffffff)
    0x482: v482(0x0) = CONST 
    0x486: MSTORE v482(0x0), v481
    0x487: v487(0x5) = CONST 
    0x489: v489(0x20) = CONST 
    0x48b: MSTORE v489(0x20), v487(0x5)
    0x48c: v48c(0x40) = CONST 
    0x48f: v48f = SHA3 v482(0x0), v48c(0x40)
    0x490: v490 = SLOAD v48f
    0x493: v493 = ADD v490, v43darg0
    0x494: v494 = GT v493, v490
    0x495: v495(0x49d) = CONST 
    0x498: JUMPI v495(0x49d), v494

    Begin block 0x499
    prev=[0x477], succ=[]
    =================================
    0x499: v499(0x0) = CONST 
    0x49c: REVERT v499(0x0), v499(0x0)

    Begin block 0x49d
    prev=[0x477], succ=[]
    =================================
    0x49e: v49e(0x1) = CONST 
    0x4a0: v4a0(0xa0) = CONST 
    0x4a2: v4a2(0x2) = CONST 
    0x4a4: v4a4(0x10000000000000000000000000000000000000000) = EXP v4a2(0x2), v4a0(0xa0)
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a4(0x10000000000000000000000000000000000000000), v49e(0x1)
    0x4a8: v4a8 = AND v43darg2, v4a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a9: v4a9(0x0) = CONST 
    0x4ad: MSTORE v4a9(0x0), v4a8
    0x4ae: v4ae(0x5) = CONST 
    0x4b0: v4b0(0x20) = CONST 
    0x4b4: MSTORE v4b0(0x20), v4ae(0x5)
    0x4b5: v4b5(0x40) = CONST 
    0x4b9: v4b9 = SHA3 v4a9(0x0), v4b5(0x40)
    0x4bb: v4bb = SLOAD v4b9
    0x4be: v4be = SUB v4bb, v43darg0
    0x4c0: SSTORE v4b9, v4be
    0x4c3: v4c3 = AND v43darg1, v4a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c6: MSTORE v4a9(0x0), v4c3
    0x4ca: v4ca = SHA3 v4a9(0x0), v4b5(0x40)
    0x4cc: v4cc = SLOAD v4ca
    0x4ce: v4ce = ADD v43darg0, v4cc
    0x4d0: SSTORE v4ca, v4ce
    0x4d2: v4d2 = MLOAD v4b5(0x40)
    0x4d5: MSTORE v4d2, v43darg0
    0x4d7: v4d7 = MLOAD v4b5(0x40)
    0x4da: v4da(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x4ff: v4ff = SUB v4d2, v4d7
    0x502: v502 = ADD v4b0(0x20), v4ff
    0x504: LOG3 v4d7, v502, v4da(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v4a8, v4c3
    0x508: RETURNPRIVATE v43darg3

}

function 0x509(v509arg0) private {
    Begin block 0x509
    prev=[], succ=[0x548, 0xc97e]
    =================================
    0x50a: v50a(0x1) = CONST 
    0x50d: v50d = SLOAD v50a(0x1)
    0x50e: v50e(0x40) = CONST 
    0x511: v511 = MLOAD v50e(0x40)
    0x512: v512(0x20) = CONST 
    0x514: v514(0x2) = CONST 
    0x518: v518 = AND v50a(0x1), v50d
    0x519: v519 = ISZERO v518
    0x51a: v51a(0x100) = CONST 
    0x51d: v51d = MUL v51a(0x100), v519
    0x51e: v51e(0x0) = CONST 
    0x520: v520(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v51e(0x0)
    0x521: v521 = ADD v520(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v51d
    0x524: v524 = AND v50d, v521
    0x528: v528 = DIV v524, v514(0x2)
    0x529: v529(0x1f) = CONST 
    0x52c: v52c = ADD v528, v529(0x1f)
    0x52f: v52f = DIV v52c, v512(0x20)
    0x531: v531 = MUL v512(0x20), v52f
    0x533: v533 = ADD v511, v531
    0x535: v535 = ADD v512(0x20), v533
    0x538: MSTORE v50e(0x40), v535
    0x53b: MSTORE v511, v528
    0x53f: v53f = ADD v511, v512(0x20)
    0x543: v543 = ISZERO v528
    0x544: v544(0xc97e) = CONST 
    0x547: JUMPI v544(0xc97e), v543

    Begin block 0x548
    prev=[0x509], succ=[0x550, 0x5630x509]
    =================================
    0x549: v549(0x1f) = CONST 
    0x54b: v54b = LT v549(0x1f), v528
    0x54c: v54c(0x563) = CONST 
    0x54f: JUMPI v54c(0x563), v54b

    Begin block 0x550
    prev=[0x548], succ=[0xc9a5]
    =================================
    0x550: v550(0x100) = CONST 
    0x555: v555 = SLOAD v50a(0x1)
    0x556: v556 = DIV v555, v550(0x100)
    0x557: v557 = MUL v556, v550(0x100)
    0x559: MSTORE v53f, v557
    0x55b: v55b(0x20) = CONST 
    0x55d: v55d = ADD v55b(0x20), v53f
    0x55f: v55f(0xc9a5) = CONST 
    0x562: JUMP v55f(0xc9a5)

    Begin block 0xc9a5
    prev=[0x550], succ=[]
    =================================
    0xc9ac: RETURNPRIVATE v509arg0, v511, v509arg0

    Begin block 0x5630x509
    prev=[0x548], succ=[0x5710x509]
    =================================
    0x5650x509: v509565 = ADD v53f, v528
    0x5680x509: v509568(0x0) = CONST 
    0x56a0x509: MSTORE v509568(0x0), v50a(0x1)
    0x56b0x509: v50956b(0x20) = CONST 
    0x56d0x509: v50956d(0x0) = CONST 
    0x56f0x509: v50956f = SHA3 v50956d(0x0), v50956b(0x20)
    0x283c0x509: v509283c(0x571) = CONST 
    0x285c0x509: JUMP v509283c(0x571)

    Begin block 0x5710x509
    prev=[0x5710x509, 0x5630x509], succ=[0x5710x509, 0x5850x509]
    =================================
    0x5710x509_0x0: v571509_0 = PHI v53f, v50957d
    0x5710x509_0x1: v571509_1 = PHI v509579, v50956f
    0x5730x509: v509573 = SLOAD v571509_1
    0x5750x509: MSTORE v571509_0, v509573
    0x5770x509: v509577(0x1) = CONST 
    0x5790x509: v509579 = ADD v509577(0x1), v571509_1
    0x57b0x509: v50957b(0x20) = CONST 
    0x57d0x509: v50957d = ADD v50957b(0x20), v571509_0
    0x5800x509: v509580 = GT v509565, v50957d
    0x5810x509: v509581(0x571) = CONST 
    0x5840x509: JUMPI v509581(0x571), v509580

    Begin block 0x5850x509
    prev=[0x5710x509], succ=[0xca410x509]
    =================================
    0x5870x509: v509587 = SUB v50957d, v509565
    0x5880x509: v509588(0x1f) = CONST 
    0x58a0x509: v50958a = AND v509588(0x1f), v509587
    0x58c0x509: v50958c = ADD v509565, v50958a
    0x323c0x509: v509323c(0xca41) = CONST 
    0x325c0x509: JUMP v509323c(0xca41)

    Begin block 0xca410x509
    prev=[0x5850x509], succ=[]
    =================================
    0xca480x509: RETURNPRIVATE v509arg0, v511, v509arg0

    Begin block 0xc97e
    prev=[0x509], succ=[]
    =================================
    0xc985: RETURNPRIVATE v509arg0, v511, v509arg0

}

function 0x596(v596arg0, v596arg1, v596arg2) private {
    Begin block 0x596
    prev=[], succ=[]
    =================================
    0x597: v597 = CALLER 
    0x598: v598(0x0) = CONST 
    0x59c: MSTORE v598(0x0), v597
    0x59d: v59d(0x6) = CONST 
    0x59f: v59f(0x20) = CONST 
    0x5a3: MSTORE v59f(0x20), v59d(0x6)
    0x5a4: v5a4(0x40) = CONST 
    0x5a8: v5a8 = SHA3 v598(0x0), v5a4(0x40)
    0x5a9: v5a9(0x1) = CONST 
    0x5ab: v5ab(0xa0) = CONST 
    0x5ad: v5ad(0x2) = CONST 
    0x5af: v5af(0x10000000000000000000000000000000000000000) = EXP v5ad(0x2), v5ab(0xa0)
    0x5b0: v5b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5af(0x10000000000000000000000000000000000000000), v5a9(0x1)
    0x5b4: v5b4 = AND v5b0(0xffffffffffffffffffffffffffffffffffffffff), v596arg1
    0x5b6: MSTORE v598(0x0), v5b4
    0x5b9: MSTORE v59f(0x20), v5a8
    0x5bd: v5bd = SHA3 v598(0x0), v5a4(0x40)
    0x5be: SSTORE v5bd, v596arg0
    0x5bf: v5bf(0x1) = CONST 
    0x5c2: RETURNPRIVATE v596arg2, v5bf(0x1)

}

function 0x7d6(v7d6arg0) private {
    Begin block 0x7d6
    prev=[], succ=[0x813, 0xc9cc]
    =================================
    0x7d7: v7d7(0x2) = CONST 
    0x7da: v7da = SLOAD v7d7(0x2)
    0x7db: v7db(0x40) = CONST 
    0x7de: v7de = MLOAD v7db(0x40)
    0x7df: v7df(0x20) = CONST 
    0x7e1: v7e1(0x1) = CONST 
    0x7e4: v7e4 = AND v7da, v7e1(0x1)
    0x7e5: v7e5 = ISZERO v7e4
    0x7e6: v7e6(0x100) = CONST 
    0x7e9: v7e9 = MUL v7e6(0x100), v7e5
    0x7ea: v7ea(0x0) = CONST 
    0x7ec: v7ec(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v7ea(0x0)
    0x7ed: v7ed = ADD v7ec(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v7e9
    0x7f0: v7f0 = AND v7da, v7ed
    0x7f3: v7f3 = DIV v7f0, v7d7(0x2)
    0x7f4: v7f4(0x1f) = CONST 
    0x7f7: v7f7 = ADD v7f3, v7f4(0x1f)
    0x7fa: v7fa = DIV v7f7, v7df(0x20)
    0x7fc: v7fc = MUL v7df(0x20), v7fa
    0x7fe: v7fe = ADD v7de, v7fc
    0x800: v800 = ADD v7df(0x20), v7fe
    0x803: MSTORE v7db(0x40), v800
    0x806: MSTORE v7de, v7f3
    0x80a: v80a = ADD v7de, v7df(0x20)
    0x80e: v80e = ISZERO v7f3
    0x80f: v80f(0xc9cc) = CONST 
    0x812: JUMPI v80f(0xc9cc), v80e

    Begin block 0x813
    prev=[0x7d6], succ=[0x81b, 0x5630x7d6]
    =================================
    0x814: v814(0x1f) = CONST 
    0x816: v816 = LT v814(0x1f), v7f3
    0x817: v817(0x563) = CONST 
    0x81a: JUMPI v817(0x563), v816

    Begin block 0x81b
    prev=[0x813], succ=[0xc9f3]
    =================================
    0x81b: v81b(0x100) = CONST 
    0x820: v820 = SLOAD v7d7(0x2)
    0x821: v821 = DIV v820, v81b(0x100)
    0x822: v822 = MUL v821, v81b(0x100)
    0x824: MSTORE v80a, v822
    0x826: v826(0x20) = CONST 
    0x828: v828 = ADD v826(0x20), v80a
    0x82a: v82a(0xc9f3) = CONST 
    0x82d: JUMP v82a(0xc9f3)

    Begin block 0xc9f3
    prev=[0x81b], succ=[]
    =================================
    0xc9fa: RETURNPRIVATE v7d6arg0, v7de, v7d6arg0

    Begin block 0x5630x7d6
    prev=[0x813], succ=[0x5710x7d6]
    =================================
    0x5650x7d6: v7d6565 = ADD v80a, v7f3
    0x5680x7d6: v7d6568(0x0) = CONST 
    0x56a0x7d6: MSTORE v7d6568(0x0), v7d7(0x2)
    0x56b0x7d6: v7d656b(0x20) = CONST 
    0x56d0x7d6: v7d656d(0x0) = CONST 
    0x56f0x7d6: v7d656f = SHA3 v7d656d(0x0), v7d656b(0x20)
    0x283c0x7d6: v7d6283c(0x571) = CONST 
    0x285c0x7d6: JUMP v7d6283c(0x571)

    Begin block 0x5710x7d6
    prev=[0x5710x7d6, 0x5630x7d6], succ=[0x5710x7d6, 0x5850x7d6]
    =================================
    0x5710x7d6_0x0: v5717d6_0 = PHI v80a, v7d657d
    0x5710x7d6_0x1: v5717d6_1 = PHI v7d6579, v7d656f
    0x5730x7d6: v7d6573 = SLOAD v5717d6_1
    0x5750x7d6: MSTORE v5717d6_0, v7d6573
    0x5770x7d6: v7d6577(0x1) = CONST 
    0x5790x7d6: v7d6579 = ADD v7d6577(0x1), v5717d6_1
    0x57b0x7d6: v7d657b(0x20) = CONST 
    0x57d0x7d6: v7d657d = ADD v7d657b(0x20), v5717d6_0
    0x5800x7d6: v7d6580 = GT v7d6565, v7d657d
    0x5810x7d6: v7d6581(0x571) = CONST 
    0x5840x7d6: JUMPI v7d6581(0x571), v7d6580

    Begin block 0x5850x7d6
    prev=[0x5710x7d6], succ=[0xca410x7d6]
    =================================
    0x5870x7d6: v7d6587 = SUB v7d657d, v7d6565
    0x5880x7d6: v7d6588(0x1f) = CONST 
    0x58a0x7d6: v7d658a = AND v7d6588(0x1f), v7d6587
    0x58c0x7d6: v7d658c = ADD v7d6565, v7d658a
    0x323c0x7d6: v7d6323c(0xca41) = CONST 
    0x325c0x7d6: JUMP v7d6323c(0xca41)

    Begin block 0xca410x7d6
    prev=[0x5850x7d6], succ=[]
    =================================
    0xca480x7d6: RETURNPRIVATE v7d6arg0, v7de, v7d6arg0

    Begin block 0xc9cc
    prev=[0x7d6], succ=[]
    =================================
    0xc9d3: RETURNPRIVATE v7d6arg0, v7de, v7d6arg0

}

function 0x84a(v84aarg0) private {
    Begin block 0x84a
    prev=[], succ=[0x858, 0x859]
    =================================
    0x84b: v84b(0x0) = CONST 
    0x84d: v84d(0x8) = CONST 
    0x84f: v84f = SLOAD v84d(0x8)
    0x850: v850 = CALLVALUE 
    0x852: v852 = ISZERO v84f
    0x853: v853 = ISZERO v852
    0x854: v854(0x859) = CONST 
    0x857: JUMPI v854(0x859), v853

    Begin block 0x858
    prev=[0x84a], succ=[]
    =================================
    0x858: THROW 

    Begin block 0x859
    prev=[0x84a], succ=[0x867]
    =================================
    0x85a: v85a = DIV v850, v84f
    0x85d: v85d(0x867) = CONST 
    0x860: v860 = ADDRESS 
    0x861: v861 = CALLER 
    0x863: v863(0x43d) = CONST 
    0x866: CALLPRIVATE v863(0x43d), v85a, v861, v860, v85d(0x867)

    Begin block 0x867
    prev=[0x859], succ=[]
    =================================
    0x869: RETURNPRIVATE v84aarg0

}

function 0x86a(v86aarg0, v86aarg1, v86aarg2) private {
    Begin block 0x86a
    prev=[], succ=[0x875]
    =================================
    0x86b: v86b(0x875) = CONST 
    0x86e: v86e = CALLER 
    0x871: v871(0x43d) = CONST 
    0x874: CALLPRIVATE v871(0x43d), v86aarg0, v86aarg1, v86e, v86b(0x875)

    Begin block 0x875
    prev=[0x86a], succ=[]
    =================================
    0x878: RETURNPRIVATE v86aarg2

}

function 0x879(v879arg0, v879arg1, v879arg2, v879arg3) private {
    Begin block 0x879
    prev=[], succ=[0x886]
    =================================
    0x87a: v87a(0x0) = CONST 
    0x87d: v87d(0x886) = CONST 
    0x882: v882(0x596) = CONST 
    0x885: v885_0 = CALLPRIVATE v882(0x596), v879arg1, v879arg2, v87d(0x886)

    Begin block 0x886
    prev=[0x879], succ=[0x88c, 0xca1a]
    =================================
    0x887: v887 = ISZERO v885_0
    0x888: v888(0xca1a) = CONST 
    0x88b: JUMPI v888(0xca1a), v887

    Begin block 0x88c
    prev=[0x886], succ=[0x906]
    =================================
    0x88c: v88c(0x40) = CONST 
    0x88e: v88e = MLOAD v88c(0x40)
    0x88f: v88f(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = CONST 
    0x8b1: MSTORE v88e, v88f(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x8b2: v8b2 = CALLER 
    0x8b3: v8b3(0x4) = CONST 
    0x8b6: v8b6 = ADD v88e, v8b3(0x4)
    0x8b9: MSTORE v8b6, v8b2
    0x8ba: v8ba(0x24) = CONST 
    0x8bd: v8bd = ADD v88e, v8ba(0x24)
    0x8c0: MSTORE v8bd, v879arg1
    0x8c1: v8c1 = ADDRESS 
    0x8c2: v8c2(0x44) = CONST 
    0x8c5: v8c5 = ADD v88e, v8c2(0x44)
    0x8c8: MSTORE v8c5, v8c1
    0x8c9: v8c9(0x80) = CONST 
    0x8cb: v8cb(0x64) = CONST 
    0x8ce: v8ce = ADD v88e, v8cb(0x64)
    0x8d1: MSTORE v8ce, v8c9(0x80)
    0x8d3: v8d3 = MLOAD v879arg0
    0x8d4: v8d4(0x84) = CONST 
    0x8d7: v8d7 = ADD v88e, v8d4(0x84)
    0x8d8: MSTORE v8d7, v8d3
    0x8da: v8da = MLOAD v879arg0
    0x8db: v8db(0x1) = CONST 
    0x8dd: v8dd(0xa0) = CONST 
    0x8df: v8df(0x2) = CONST 
    0x8e1: v8e1(0x10000000000000000000000000000000000000000) = EXP v8df(0x2), v8dd(0xa0)
    0x8e2: v8e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e1(0x10000000000000000000000000000000000000000), v8db(0x1)
    0x8e4: v8e4 = AND v879arg2, v8e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e6: v8e6(0x8f4ffcb1) = CONST 
    0x8f6: v8f6(0xa4) = CONST 
    0x8fa: v8fa = ADD v88e, v8f6(0xa4)
    0x8fc: v8fc(0x20) = CONST 
    0x8ff: v8ff = ADD v879arg0, v8fc(0x20)
    0x904: v904(0x0) = CONST 
    0x3c3c: v3c3c(0x906) = CONST 
    0x3c5c: JUMP v3c3c(0x906)

    Begin block 0x906
    prev=[0x88c, 0x90f], succ=[0x90f, 0x91e]
    =================================
    0x906_0x0: v906_0 = PHI v904(0x0), v919
    0x909: v909 = LT v906_0, v8da
    0x90a: v90a = ISZERO v909
    0x90b: v90b(0x91e) = CONST 
    0x90e: JUMPI v90b(0x91e), v90a

    Begin block 0x90f
    prev=[0x906], succ=[0x906]
    =================================
    0x90f_0x0: v90f_0 = PHI v904(0x0), v919
    0x911: v911 = ADD v90f_0, v8ff
    0x912: v912 = MLOAD v911
    0x915: v915 = ADD v90f_0, v8fa
    0x916: MSTORE v915, v912
    0x917: v917(0x20) = CONST 
    0x919: v919 = ADD v917(0x20), v90f_0
    0x91a: v91a(0x906) = CONST 
    0x91d: JUMP v91a(0x906)

    Begin block 0x91e
    prev=[0x906], succ=[0x932, 0x94b]
    =================================
    0x927: v927 = ADD v8da, v8fa
    0x929: v929(0x1f) = CONST 
    0x92b: v92b = AND v929(0x1f), v8da
    0x92d: v92d = ISZERO v92b
    0x92e: v92e(0x94b) = CONST 
    0x931: JUMPI v92e(0x94b), v92d

    Begin block 0x932
    prev=[0x91e], succ=[0x94b]
    =================================
    0x934: v934 = SUB v927, v92b
    0x936: v936 = MLOAD v934
    0x937: v937(0x1) = CONST 
    0x93a: v93a(0x20) = CONST 
    0x93c: v93c = SUB v93a(0x20), v92b
    0x93d: v93d(0x100) = CONST 
    0x940: v940 = EXP v93d(0x100), v93c
    0x941: v941 = SUB v940, v937(0x1)
    0x942: v942 = NOT v941
    0x943: v943 = AND v942, v936
    0x945: MSTORE v934, v943
    0x946: v946(0x20) = CONST 
    0x948: v948 = ADD v946(0x20), v934
    0x463c: v463c(0x94b) = CONST 
    0x465c: JUMP v463c(0x94b)

    Begin block 0x94b
    prev=[0x91e, 0x932], succ=[0x969, 0x96d]
    =================================
    0x94b_0x1: v94b_1 = PHI v927, v948
    0x954: v954(0x0) = CONST 
    0x956: v956(0x40) = CONST 
    0x958: v958 = MLOAD v956(0x40)
    0x95b: v95b = SUB v94b_1, v958
    0x95d: v95d(0x0) = CONST 
    0x961: v961 = EXTCODESIZE v8e4
    0x962: v962 = ISZERO v961
    0x964: v964 = ISZERO v962
    0x965: v965(0x96d) = CONST 
    0x968: JUMPI v965(0x96d), v964

    Begin block 0x969
    prev=[0x94b], succ=[]
    =================================
    0x969: v969(0x0) = CONST 
    0x96c: REVERT v969(0x0), v969(0x0)

    Begin block 0x96d
    prev=[0x94b], succ=[0x978, 0x981]
    =================================
    0x96f: v96f = GAS 
    0x970: v970 = CALL v96f, v8e4, v95d(0x0), v958, v95b, v958, v954(0x0)
    0x971: v971 = ISZERO v970
    0x973: v973 = ISZERO v971
    0x974: v974(0x981) = CONST 
    0x977: JUMPI v974(0x981), v973

    Begin block 0x978
    prev=[0x96d], succ=[]
    =================================
    0x978: v978 = RETURNDATASIZE 
    0x979: v979(0x0) = CONST 
    0x97c: RETURNDATACOPY v979(0x0), v979(0x0), v978
    0x97d: v97d = RETURNDATASIZE 
    0x97e: v97e(0x0) = CONST 
    0x980: REVERT v97e(0x0), v97d

    Begin block 0x981
    prev=[0x96d], succ=[0xca68]
    =================================
    0x986: v986(0x1) = CONST 
    0x503c: v503c(0xca68) = CONST 
    0x505c: JUMP v503c(0xca68)

    Begin block 0xca68
    prev=[0x981], succ=[]
    =================================
    0xca6f: RETURNPRIVATE v879arg3, v986(0x1)

    Begin block 0xca1a
    prev=[0x886], succ=[]
    =================================
    0xca21: RETURNPRIVATE v879arg3, v87a(0x0)

}

function fallback()() public {
    Begin block 0xfb
    prev=[], succ=[0x145]
    =================================
    0xfc: vfc(0x0) = CONST 
    0xff: vff = SLOAD vfc(0x0)
    0x100: v100(0x40) = CONST 
    0x102: v102 = MLOAD v100(0x40)
    0x103: v103(0x1) = CONST 
    0x105: v105(0xa0) = CONST 
    0x107: v107(0x2) = CONST 
    0x109: v109(0x10000000000000000000000000000000000000000) = EXP v107(0x2), v105(0xa0)
    0x10a: v10a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v109(0x10000000000000000000000000000000000000000), v103(0x1)
    0x10d: v10d = AND vff, v10a(0xffffffffffffffffffffffffffffffffffffffff)
    0x10f: v10f = CALLVALUE 
    0x111: v111 = ISZERO v10f
    0x112: v112(0x8fc) = CONST 
    0x115: v115 = MUL v112(0x8fc), v111
    0x11e: v11e = CALL v115, v10d, v10f, v102, vfc(0x0), v102, vfc(0x0)
    0x121: v121(0x8) = CONST 
    0x123: v123 = SLOAD v121(0x8)
    0x124: v124(0x0) = CONST 
    0x126: v126 = SLOAD v124(0x0)
    0x127: v127 = CALLVALUE 
    0x12a: v12a = MUL v123, v127
    0x12d: v12d(0x145) = CONST 
    0x132: v132(0x1) = CONST 
    0x134: v134(0xa0) = CONST 
    0x136: v136(0x2) = CONST 
    0x138: v138(0x10000000000000000000000000000000000000000) = EXP v136(0x2), v134(0xa0)
    0x139: v139(0xffffffffffffffffffffffffffffffffffffffff) = SUB v138(0x10000000000000000000000000000000000000000), v132(0x1)
    0x13a: v13a = AND v139(0xffffffffffffffffffffffffffffffffffffffff), v126
    0x13d: v13d = CALLER 
    0x141: v141(0x43d) = CONST 
    0x144: CALLPRIVATE v141(0x43d), v12a, v13d, v13a, v12d(0x145)

    Begin block 0x145
    prev=[0xfb], succ=[]
    =================================
    0x147: STOP 

}

