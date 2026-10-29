// ---- Gigahorse recovered facts ----
// Contract: b05_contract_100
// Public functions (21):
//   ETHBalance(address)  [0xa815119d]
//   affiliateAddress()  [0xac76260e]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   contract_owner_address()  [0xfa47b8e6]
//   decimals()  [0x313ce567]
//   depositContrac(uint256)  [0x46ff7eac]
//   fallback()  [0x00000000]
//   maxAmountPresale_USD()  [0x21b1f5d5]
//   name()  [0x6fdde03]
//   presalePeriod()  [0xe10cc836]
//   refund(address)  [0xfa89401a]
//   soldAmount_USD()  [0x7da6ffba]
//   start_sale()  [0x425ef709]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferSale(address,uint256,uint256,uint256)  [0x1f8e6fb3]
// Storage (11 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x4, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x4_20_20]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
// Access-guarded functions (2):
//   burn(uint256) guarded by 0x0
//   transferFrom(address,address,uint256) guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2a754]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1d554: v1d554(0x2a754) = CONST 
    0x1d574: JUMPI v1d554(0x2a754), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2b154]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x1df54: v1df54(0x2b154) = CONST 
    0x1df74: JUMPI v1df54(0x2b154), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2bb54]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x1e954: v1e954(0x2bb54) = CONST 
    0x1e974: JUMPI v1e954(0x2bb54), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2c554]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x1f354: v1f354(0x2c554) = CONST 
    0x1f374: JUMPI v1f354(0x2c554), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2cf54]
    =================================
    0x57: v57(0x1f8e6fb3) = CONST 
    0x5c: v5c = EQ v57(0x1f8e6fb3), v34
    0x1fd54: v1fd54(0x2cf54) = CONST 
    0x1fd74: JUMPI v1fd54(0x2cf54), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2d954]
    =================================
    0x62: v62(0x21b1f5d5) = CONST 
    0x67: v67 = EQ v62(0x21b1f5d5), v34
    0x20754: v20754(0x2d954) = CONST 
    0x20774: JUMPI v20754(0x2d954), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2e354]
    =================================
    0x6d: v6d(0x23b872dd) = CONST 
    0x72: v72 = EQ v6d(0x23b872dd), v34
    0x21154: v21154(0x2e354) = CONST 
    0x21174: JUMPI v21154(0x2e354), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2ed54]
    =================================
    0x78: v78(0x313ce567) = CONST 
    0x7d: v7d = EQ v78(0x313ce567), v34
    0x21b54: v21b54(0x2ed54) = CONST 
    0x21b74: JUMPI v21b54(0x2ed54), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2f754]
    =================================
    0x83: v83(0x425ef709) = CONST 
    0x88: v88 = EQ v83(0x425ef709), v34
    0x22554: v22554(0x2f754) = CONST 
    0x22574: JUMPI v22554(0x2f754), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x30154]
    =================================
    0x8e: v8e(0x42966c68) = CONST 
    0x93: v93 = EQ v8e(0x42966c68), v34
    0x22f54: v22f54(0x30154) = CONST 
    0x22f74: JUMPI v22f54(0x30154), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x30b54]
    =================================
    0x99: v99(0x46ff7eac) = CONST 
    0x9e: v9e = EQ v99(0x46ff7eac), v34
    0x23954: v23954(0x30b54) = CONST 
    0x23974: JUMPI v23954(0x30b54), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x31554]
    =================================
    0xa4: va4(0x70a08231) = CONST 
    0xa9: va9 = EQ va4(0x70a08231), v34
    0x24354: v24354(0x31554) = CONST 
    0x24374: JUMPI v24354(0x31554), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x31f54]
    =================================
    0xaf: vaf(0x7da6ffba) = CONST 
    0xb4: vb4 = EQ vaf(0x7da6ffba), v34
    0x24d54: v24d54(0x31f54) = CONST 
    0x24d74: JUMPI v24d54(0x31f54), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x32954]
    =================================
    0xba: vba(0x95d89b41) = CONST 
    0xbf: vbf = EQ vba(0x95d89b41), v34
    0x25754: v25754(0x32954) = CONST 
    0x25774: JUMPI v25754(0x32954), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x33354]
    =================================
    0xc5: vc5(0xa815119d) = CONST 
    0xca: vca = EQ vc5(0xa815119d), v34
    0x26154: v26154(0x33354) = CONST 
    0x26174: JUMPI v26154(0x33354), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x33d54]
    =================================
    0xd0: vd0(0xa9059cbb) = CONST 
    0xd5: vd5 = EQ vd0(0xa9059cbb), v34
    0x26b54: v26b54(0x33d54) = CONST 
    0x26b74: JUMPI v26b54(0x33d54), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x34754]
    =================================
    0xdb: vdb(0xac76260e) = CONST 
    0xe0: ve0 = EQ vdb(0xac76260e), v34
    0x27554: v27554(0x34754) = CONST 
    0x27574: JUMPI v27554(0x34754), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x35154]
    =================================
    0xe6: ve6(0xdd62ed3e) = CONST 
    0xeb: veb = EQ ve6(0xdd62ed3e), v34
    0x27f54: v27f54(0x35154) = CONST 
    0x27f74: JUMPI v27f54(0x35154), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x35b54]
    =================================
    0xf1: vf1(0xe10cc836) = CONST 
    0xf6: vf6 = EQ vf1(0xe10cc836), v34
    0x28954: v28954(0x35b54) = CONST 
    0x28974: JUMPI v28954(0x35b54), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x36554]
    =================================
    0xfc: vfc(0xfa47b8e6) = CONST 
    0x101: v101 = EQ vfc(0xfa47b8e6), v34
    0x29354: v29354(0x36554) = CONST 
    0x29374: JUMPI v29354(0x36554), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x2a754, 0x36f54]
    =================================
    0x107: v107(0xfa89401a) = CONST 
    0x10c: v10c = EQ v107(0xfa89401a), v34
    0x29d54: v29d54(0x36f54) = CONST 
    0x29d74: JUMPI v29d54(0x36f54), v10c

    Begin block 0x2a754
    prev=[0x0, 0x106], succ=[]
    =================================
    0x2a774: v2a774(0x111) = CONST 
    0x2a794: CALLPRIVATE v2a774(0x111)

    Begin block 0x36f54
    prev=[0x106], succ=[]
    =================================
    0x36f74: v36f74(0x3df) = CONST 
    0x36f94: CALLPRIVATE v36f74(0x3df)

    Begin block 0x36554
    prev=[0xfb], succ=[]
    =================================
    0x36574: v36574(0x3ca) = CONST 
    0x36594: CALLPRIVATE v36574(0x3ca)

    Begin block 0x35b54
    prev=[0xf0], succ=[]
    =================================
    0x35b74: v35b74(0x3b5) = CONST 
    0x35b94: CALLPRIVATE v35b74(0x3b5)

    Begin block 0x35154
    prev=[0xe5], succ=[]
    =================================
    0x35174: v35174(0x38e) = CONST 
    0x35194: CALLPRIVATE v35174(0x38e)

    Begin block 0x34754
    prev=[0xda], succ=[]
    =================================
    0x34774: v34774(0x35d) = CONST 
    0x34794: CALLPRIVATE v34774(0x35d)

    Begin block 0x33d54
    prev=[0xcf], succ=[]
    =================================
    0x33d74: v33d74(0x339) = CONST 
    0x33d94: CALLPRIVATE v33d74(0x339)

    Begin block 0x33354
    prev=[0xc4], succ=[]
    =================================
    0x33374: v33374(0x318) = CONST 
    0x33394: CALLPRIVATE v33374(0x318)

    Begin block 0x32954
    prev=[0xb9], succ=[]
    =================================
    0x32974: v32974(0x303) = CONST 
    0x32994: CALLPRIVATE v32974(0x303)

    Begin block 0x31f54
    prev=[0xae], succ=[]
    =================================
    0x31f74: v31f74(0x2ee) = CONST 
    0x31f94: CALLPRIVATE v31f74(0x2ee)

    Begin block 0x31554
    prev=[0xa3], succ=[]
    =================================
    0x31574: v31574(0x2cd) = CONST 
    0x31594: CALLPRIVATE v31574(0x2cd)

    Begin block 0x30b54
    prev=[0x98], succ=[]
    =================================
    0x30b74: v30b74(0x2c2) = CONST 
    0x30b94: CALLPRIVATE v30b74(0x2c2)

    Begin block 0x30154
    prev=[0x8d], succ=[]
    =================================
    0x30174: v30174(0x2a8) = CONST 
    0x30194: CALLPRIVATE v30174(0x2a8)

    Begin block 0x2f754
    prev=[0x82], succ=[]
    =================================
    0x2f774: v2f774(0x293) = CONST 
    0x2f794: CALLPRIVATE v2f774(0x293)

    Begin block 0x2ed54
    prev=[0x77], succ=[]
    =================================
    0x2ed74: v2ed74(0x268) = CONST 
    0x2ed94: CALLPRIVATE v2ed74(0x268)

    Begin block 0x2e354
    prev=[0x6c], succ=[]
    =================================
    0x2e374: v2e374(0x23e) = CONST 
    0x2e394: CALLPRIVATE v2e374(0x23e)

    Begin block 0x2d954
    prev=[0x61], succ=[]
    =================================
    0x2d974: v2d974(0x229) = CONST 
    0x2d994: CALLPRIVATE v2d974(0x229)

    Begin block 0x2cf54
    prev=[0x56], succ=[]
    =================================
    0x2cf74: v2cf74(0x1ff) = CONST 
    0x2cf94: CALLPRIVATE v2cf74(0x1ff)

    Begin block 0x2c554
    prev=[0x4b], succ=[]
    =================================
    0x2c574: v2c574(0x1d8) = CONST 
    0x2c594: CALLPRIVATE v2c574(0x1d8)

    Begin block 0x2bb54
    prev=[0x40], succ=[]
    =================================
    0x2bb74: v2bb74(0x1a0) = CONST 
    0x2bb94: CALLPRIVATE v2bb74(0x1a0)

    Begin block 0x2b154
    prev=[0xd], succ=[]
    =================================
    0x2b174: v2b174(0x116) = CONST 
    0x2b194: CALLPRIVATE v2b174(0x116)

}

function fallback()() public {
    Begin block 0x111
    prev=[], succ=[]
    =================================
    0x112: v112(0x0) = CONST 
    0x115: REVERT v112(0x0), v112(0x0)

}

function name()() public {
    Begin block 0x116
    prev=[], succ=[0x11e, 0x122]
    =================================
    0x117: v117 = CALLVALUE 
    0x119: v119 = ISZERO v117
    0x11a: v11a(0x122) = CONST 
    0x11d: JUMPI v11a(0x122), v119

    Begin block 0x11e
    prev=[0x116], succ=[]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x121: REVERT v11e(0x0), v11e(0x0)

    Begin block 0x122
    prev=[0x116], succ=[0x3f3]
    =================================
    0x124: v124(0x68a8) = CONST 
    0x127: v127(0x3f3) = CONST 
    0x12a: JUMP v127(0x3f3)

    Begin block 0x3f3
    prev=[0x122], succ=[0x68a8]
    =================================
    0x3f4: v3f4(0x40) = CONST 
    0x3f7: v3f7 = MLOAD v3f4(0x40)
    0x3fa: v3fa = ADD v3f4(0x40), v3f7
    0x3fd: MSTORE v3f4(0x40), v3fa
    0x3fe: v3fe(0x16) = CONST 
    0x401: MSTORE v3f7, v3fe(0x16)
    0x402: v402(0x4469676974616c2048756d616e69747920546f6b656e00000000000000000000) = CONST 
    0x423: v423(0x20) = CONST 
    0x426: v426 = ADD v3f7, v423(0x20)
    0x427: MSTORE v426, v402(0x4469676974616c2048756d616e69747920546f6b656e00000000000000000000)
    0x429: JUMP v124(0x68a8)

    Begin block 0x68a8
    prev=[0x3f3], succ=[0x14d0x116]
    =================================
    0x68a9: v68a9(0x40) = CONST 
    0x68ac: v68ac = MLOAD v68a9(0x40)
    0x68ad: v68ad(0x20) = CONST 
    0x68b1: MSTORE v68ac, v68ad(0x20)
    0x68b3: v68b3 = MLOAD v3f7
    0x68b6: v68b6 = ADD v68ac, v68ad(0x20)
    0x68b7: MSTORE v68b6, v68b3
    0x68b9: v68b9 = MLOAD v3f7
    0x68c0: v68c0 = ADD v68ac, v68a9(0x40)
    0x68c3: v68c3 = ADD v3f7, v68ad(0x20)
    0x68c8: v68c8(0x0) = CONST 
    0x7da1: v7da1(0x14d) = CONST 
    0x7dc1: JUMP v7da1(0x14d)

    Begin block 0x14d0x116
    prev=[0x68a8, 0x1560x116], succ=[0x1650x116, 0x1560x116]
    =================================
    0x14d0x116_0x0: v14d116_0 = PHI v68c8(0x0), v116160
    0x1500x116: v116150 = LT v14d116_0, v68b9
    0x1510x116: v116151 = ISZERO v116150
    0x1520x116: v116152(0x165) = CONST 
    0x1550x116: JUMPI v116152(0x165), v116151

    Begin block 0x1650x116
    prev=[0x14d0x116], succ=[0x1790x116, 0x1920x116]
    =================================
    0x16e0x116: v11616e = ADD v68b9, v68c0
    0x1700x116: v116170(0x1f) = CONST 
    0x1720x116: v116172 = AND v116170(0x1f), v68b9
    0x1740x116: v116174 = ISZERO v116172
    0x1750x116: v116175(0x192) = CONST 
    0x1780x116: JUMPI v116175(0x192), v116174

    Begin block 0x1790x116
    prev=[0x1650x116], succ=[0x1920x116]
    =================================
    0x17b0x116: v11617b = SUB v11616e, v116172
    0x17d0x116: v11617d = MLOAD v11617b
    0x17e0x116: v11617e(0x1) = CONST 
    0x1810x116: v116181(0x20) = CONST 
    0x1830x116: v116183 = SUB v116181(0x20), v116172
    0x1840x116: v116184(0x100) = CONST 
    0x1870x116: v116187 = EXP v116184(0x100), v116183
    0x1880x116: v116188 = SUB v116187, v11617e(0x1)
    0x1890x116: v116189 = NOT v116188
    0x18a0x116: v11618a = AND v116189, v11617d
    0x18c0x116: MSTORE v11617b, v11618a
    0x18d0x116: v11618d(0x20) = CONST 
    0x18f0x116: v11618f = ADD v11618d(0x20), v11617b
    0x20240x116: v1162024(0x192) = CONST 
    0x20440x116: JUMP v1162024(0x192)

    Begin block 0x1920x116
    prev=[0x1650x116, 0x1790x116], succ=[]
    =================================
    0x1920x116_0x1: v192116_1 = PHI v11616e, v11618f
    0x1980x116: v116198(0x40) = CONST 
    0x19a0x116: v11619a = MLOAD v116198(0x40)
    0x19d0x116: v11619d = SUB v192116_1, v11619a
    0x19f0x116: RETURN v11619a, v11619d

    Begin block 0x1560x116
    prev=[0x14d0x116], succ=[0x14d0x116]
    =================================
    0x1560x116_0x0: v156116_0 = PHI v68c8(0x0), v116160
    0x1580x116: v116158 = ADD v156116_0, v68c3
    0x1590x116: v116159 = MLOAD v116158
    0x15c0x116: v11615c = ADD v156116_0, v68c0
    0x15d0x116: MSTORE v11615c, v116159
    0x15e0x116: v11615e(0x20) = CONST 
    0x1600x116: v116160 = ADD v11615e(0x20), v156116_0
    0x1610x116: v116161(0x14d) = CONST 
    0x1640x116: JUMP v116161(0x14d)

}

function approve(address,uint256)() public {
    Begin block 0x1a0
    prev=[], succ=[0x1a8, 0x1ac]
    =================================
    0x1a1: v1a1 = CALLVALUE 
    0x1a3: v1a3 = ISZERO v1a1
    0x1a4: v1a4(0x1ac) = CONST 
    0x1a7: JUMPI v1a4(0x1ac), v1a3

    Begin block 0x1a8
    prev=[0x1a0], succ=[]
    =================================
    0x1a8: v1a8(0x0) = CONST 
    0x1ab: REVERT v1a8(0x0), v1a8(0x0)

    Begin block 0x1ac
    prev=[0x1a0], succ=[0x7de1]
    =================================
    0x1ae: v1ae(0x7de1) = CONST 
    0x1b1: v1b1(0x1) = CONST 
    0x1b3: v1b3(0xa0) = CONST 
    0x1b5: v1b5(0x2) = CONST 
    0x1b7: v1b7(0x10000000000000000000000000000000000000000) = EXP v1b5(0x2), v1b3(0xa0)
    0x1b8: v1b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b7(0x10000000000000000000000000000000000000000), v1b1(0x1)
    0x1b9: v1b9(0x4) = CONST 
    0x1bb: v1bb = CALLDATALOAD v1b9(0x4)
    0x1bc: v1bc = AND v1bb, v1b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bd: v1bd(0x24) = CONST 
    0x1bf: v1bf = CALLDATALOAD v1bd(0x24)
    0x1c0: v1c0(0x42a) = CONST 
    0x1c3: v1c3_0 = CALLPRIVATE v1c0(0x42a), v1bf, v1bc, v1ae(0x7de1)

    Begin block 0x7de1
    prev=[0x1ac], succ=[]
    =================================
    0x7de2: v7de2(0x40) = CONST 
    0x7de5: v7de5 = MLOAD v7de2(0x40)
    0x7de7: v7de7 = ISZERO v1c3_0
    0x7de8: v7de8 = ISZERO v7de7
    0x7dea: MSTORE v7de5, v7de8
    0x7deb: v7deb = MLOAD v7de2(0x40)
    0x7def: v7def = SUB v7de5, v7deb
    0x7df0: v7df0(0x20) = CONST 
    0x7df2: v7df2 = ADD v7df0(0x20), v7def
    0x7df4: RETURN v7deb, v7df2

}

function totalSupply()() public {
    Begin block 0x1d8
    prev=[], succ=[0x1e0, 0x1e4]
    =================================
    0x1d9: v1d9 = CALLVALUE 
    0x1db: v1db = ISZERO v1d9
    0x1dc: v1dc(0x1e4) = CONST 
    0x1df: JUMPI v1dc(0x1e4), v1db

    Begin block 0x1e0
    prev=[0x1d8], succ=[]
    =================================
    0x1e0: v1e0(0x0) = CONST 
    0x1e3: REVERT v1e0(0x0), v1e0(0x0)

    Begin block 0x1e4
    prev=[0x1d8], succ=[0x490]
    =================================
    0x1e6: v1e6(0x7e14) = CONST 
    0x1e9: v1e9(0x490) = CONST 
    0x1ec: JUMP v1e9(0x490)

    Begin block 0x490
    prev=[0x1e4], succ=[0x7e14]
    =================================
    0x491: v491(0x3) = CONST 
    0x493: v493 = SLOAD v491(0x3)
    0x495: JUMP v1e6(0x7e14)

    Begin block 0x7e14
    prev=[0x490], succ=[]
    =================================
    0x7e15: v7e15(0x40) = CONST 
    0x7e18: v7e18 = MLOAD v7e15(0x40)
    0x7e1b: MSTORE v7e18, v493
    0x7e1c: v7e1c = MLOAD v7e15(0x40)
    0x7e20: v7e20 = SUB v7e18, v7e1c
    0x7e21: v7e21(0x20) = CONST 
    0x7e23: v7e23 = ADD v7e21(0x20), v7e20
    0x7e25: RETURN v7e1c, v7e23

}

function transferSale(address,uint256,uint256,uint256)() public {
    Begin block 0x1ff
    prev=[], succ=[0x207, 0x20b]
    =================================
    0x200: v200 = CALLVALUE 
    0x202: v202 = ISZERO v200
    0x203: v203(0x20b) = CONST 
    0x206: JUMPI v203(0x20b), v202

    Begin block 0x207
    prev=[0x1ff], succ=[]
    =================================
    0x207: v207(0x0) = CONST 
    0x20a: REVERT v207(0x0), v207(0x0)

    Begin block 0x20b
    prev=[0x1ff], succ=[0x496]
    =================================
    0x20d: v20d(0x7e45) = CONST 
    0x210: v210(0x1) = CONST 
    0x212: v212(0xa0) = CONST 
    0x214: v214(0x2) = CONST 
    0x216: v216(0x10000000000000000000000000000000000000000) = EXP v214(0x2), v212(0xa0)
    0x217: v217(0xffffffffffffffffffffffffffffffffffffffff) = SUB v216(0x10000000000000000000000000000000000000000), v210(0x1)
    0x218: v218(0x4) = CONST 
    0x21a: v21a = CALLDATALOAD v218(0x4)
    0x21b: v21b = AND v21a, v217(0xffffffffffffffffffffffffffffffffffffffff)
    0x21c: v21c(0x24) = CONST 
    0x21e: v21e = CALLDATALOAD v21c(0x24)
    0x21f: v21f(0x44) = CONST 
    0x221: v221 = CALLDATALOAD v21f(0x44)
    0x222: v222(0x64) = CONST 
    0x224: v224 = CALLDATALOAD v222(0x64)
    0x225: v225(0x496) = CONST 
    0x228: JUMP v225(0x496)

    Begin block 0x496
    prev=[0x20b], succ=[0x4a2]
    =================================
    0x497: v497(0x0) = CONST 
    0x499: v499(0x4a2) = CONST 
    0x49e: v49e(0x7e3) = CONST 
    0x4a1: v4a1_0 = CALLPRIVATE v49e(0x7e3), v21e, v21b, v499(0x4a2)

    Begin block 0x4a2
    prev=[0x496], succ=[0x4cc]
    =================================
    0x4a4: v4a4(0x1) = CONST 
    0x4a6: v4a6(0xa0) = CONST 
    0x4a8: v4a8(0x2) = CONST 
    0x4aa: v4aa(0x10000000000000000000000000000000000000000) = EXP v4a8(0x2), v4a6(0xa0)
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4aa(0x10000000000000000000000000000000000000000), v4a4(0x1)
    0x4ad: v4ad = AND v21b, v4ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ae: v4ae(0x0) = CONST 
    0x4b2: MSTORE v4ae(0x0), v4ad
    0x4b3: v4b3(0x2) = CONST 
    0x4b5: v4b5(0x20) = CONST 
    0x4b7: MSTORE v4b5(0x20), v4b3(0x2)
    0x4b8: v4b8(0x40) = CONST 
    0x4bb: v4bb = SHA3 v4ae(0x0), v4b8(0x40)
    0x4bc: v4bc = SLOAD v4bb
    0x4bd: v4bd(0x4cc) = CONST 
    0x4c2: v4c2(0xffffffff) = CONST 
    0x4c7: v4c7(0xa69) = CONST 
    0x4ca: v4ca(0xa69) = AND v4c7(0xa69), v4c2(0xffffffff)
    0x4cb: v4cb_0 = CALLPRIVATE v4ca(0xa69), v221, v4bc, v4bd(0x4cc)

    Begin block 0x4cc
    prev=[0x4a2], succ=[0x7e45]
    =================================
    0x4cd: v4cd(0x1) = CONST 
    0x4cf: v4cf(0xa0) = CONST 
    0x4d1: v4d1(0x2) = CONST 
    0x4d3: v4d3(0x10000000000000000000000000000000000000000) = EXP v4d1(0x2), v4cf(0xa0)
    0x4d4: v4d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d3(0x10000000000000000000000000000000000000000), v4cd(0x1)
    0x4d6: v4d6 = AND v21b, v4d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d7: v4d7(0x0) = CONST 
    0x4db: MSTORE v4d7(0x0), v4d6
    0x4dc: v4dc(0x2) = CONST 
    0x4de: v4de(0x20) = CONST 
    0x4e0: MSTORE v4de(0x20), v4dc(0x2)
    0x4e1: v4e1(0x40) = CONST 
    0x4e4: v4e4 = SHA3 v4d7(0x0), v4e1(0x40)
    0x4e5: SSTORE v4e4, v4cb_0
    0x4e7: v4e7(0x9) = CONST 
    0x4ea: v4ea = SLOAD v4e7(0x9)
    0x4ec: v4ec = ADD v224, v4ea
    0x4ee: SSTORE v4e7(0x9), v4ec
    0x4ef: v4ef(0x1) = CONST 
    0x4f7: JUMP v20d(0x7e45)

    Begin block 0x7e45
    prev=[0x4cc], succ=[]
    =================================
    0x7e46: v7e46(0x40) = CONST 
    0x7e49: v7e49 = MLOAD v7e46(0x40)
    0x7e4b: v7e4b = ISZERO v4ef(0x1)
    0x7e4c: v7e4c = ISZERO v7e4b
    0x7e4e: MSTORE v7e49, v7e4c
    0x7e4f: v7e4f = MLOAD v7e46(0x40)
    0x7e53: v7e53 = SUB v7e49, v7e4f
    0x7e54: v7e54(0x20) = CONST 
    0x7e56: v7e56 = ADD v7e54(0x20), v7e53
    0x7e58: RETURN v7e4f, v7e56

}

function maxAmountPresale_USD()() public {
    Begin block 0x229
    prev=[], succ=[0x231, 0x235]
    =================================
    0x22a: v22a = CALLVALUE 
    0x22c: v22c = ISZERO v22a
    0x22d: v22d(0x235) = CONST 
    0x230: JUMPI v22d(0x235), v22c

    Begin block 0x231
    prev=[0x229], succ=[]
    =================================
    0x231: v231(0x0) = CONST 
    0x234: REVERT v231(0x0), v231(0x0)

    Begin block 0x235
    prev=[0x229], succ=[0x4f8]
    =================================
    0x237: v237(0x7e78) = CONST 
    0x23a: v23a(0x4f8) = CONST 
    0x23d: JUMP v23a(0x4f8)

    Begin block 0x4f8
    prev=[0x235], succ=[0x7e78]
    =================================
    0x4f9: v4f9(0x8) = CONST 
    0x4fb: v4fb = SLOAD v4f9(0x8)
    0x4fd: JUMP v237(0x7e78)

    Begin block 0x7e78
    prev=[0x4f8], succ=[]
    =================================
    0x7e79: v7e79(0x40) = CONST 
    0x7e7c: v7e7c = MLOAD v7e79(0x40)
    0x7e7f: MSTORE v7e7c, v4fb
    0x7e80: v7e80 = MLOAD v7e79(0x40)
    0x7e84: v7e84 = SUB v7e7c, v7e80
    0x7e85: v7e85(0x20) = CONST 
    0x7e87: v7e87 = ADD v7e85(0x20), v7e84
    0x7e89: RETURN v7e80, v7e87

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x23e
    prev=[], succ=[0x246, 0x24a]
    =================================
    0x23f: v23f = CALLVALUE 
    0x241: v241 = ISZERO v23f
    0x242: v242(0x24a) = CONST 
    0x245: JUMPI v242(0x24a), v241

    Begin block 0x246
    prev=[0x23e], succ=[]
    =================================
    0x246: v246(0x0) = CONST 
    0x249: REVERT v246(0x0), v246(0x0)

    Begin block 0x24a
    prev=[0x23e], succ=[0x4fe]
    =================================
    0x24c: v24c(0x7ea9) = CONST 
    0x24f: v24f(0x1) = CONST 
    0x251: v251(0xa0) = CONST 
    0x253: v253(0x2) = CONST 
    0x255: v255(0x10000000000000000000000000000000000000000) = EXP v253(0x2), v251(0xa0)
    0x256: v256(0xffffffffffffffffffffffffffffffffffffffff) = SUB v255(0x10000000000000000000000000000000000000000), v24f(0x1)
    0x257: v257(0x4) = CONST 
    0x259: v259 = CALLDATALOAD v257(0x4)
    0x25b: v25b = AND v256(0xffffffffffffffffffffffffffffffffffffffff), v259
    0x25d: v25d(0x24) = CONST 
    0x25f: v25f = CALLDATALOAD v25d(0x24)
    0x260: v260 = AND v25f, v256(0xffffffffffffffffffffffffffffffffffffffff)
    0x261: v261(0x44) = CONST 
    0x263: v263 = CALLDATALOAD v261(0x44)
    0x264: v264(0x4fe) = CONST 
    0x267: JUMP v264(0x4fe)

    Begin block 0x4fe
    prev=[0x24a], succ=[0x511, 0x515]
    =================================
    0x4ff: v4ff(0x0) = CONST 
    0x501: v501(0x1) = CONST 
    0x503: v503(0xa0) = CONST 
    0x505: v505(0x2) = CONST 
    0x507: v507(0x10000000000000000000000000000000000000000) = EXP v505(0x2), v503(0xa0)
    0x508: v508(0xffffffffffffffffffffffffffffffffffffffff) = SUB v507(0x10000000000000000000000000000000000000000), v501(0x1)
    0x50a: v50a = AND v260, v508(0xffffffffffffffffffffffffffffffffffffffff)
    0x50b: v50b = ISZERO v50a
    0x50c: v50c = ISZERO v50b
    0x50d: v50d(0x515) = CONST 
    0x510: JUMPI v50d(0x515), v50c

    Begin block 0x511
    prev=[0x4fe], succ=[]
    =================================
    0x511: v511(0x0) = CONST 
    0x514: REVERT v511(0x0), v511(0x0)

    Begin block 0x515
    prev=[0x4fe], succ=[0x536, 0x53a]
    =================================
    0x516: v516(0x1) = CONST 
    0x518: v518(0xa0) = CONST 
    0x51a: v51a(0x2) = CONST 
    0x51c: v51c(0x10000000000000000000000000000000000000000) = EXP v51a(0x2), v518(0xa0)
    0x51d: v51d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51c(0x10000000000000000000000000000000000000000), v516(0x1)
    0x51f: v51f = AND v25b, v51d(0xffffffffffffffffffffffffffffffffffffffff)
    0x520: v520(0x0) = CONST 
    0x524: MSTORE v520(0x0), v51f
    0x525: v525(0x20) = CONST 
    0x529: MSTORE v525(0x20), v520(0x0)
    0x52a: v52a(0x40) = CONST 
    0x52d: v52d = SHA3 v520(0x0), v52a(0x40)
    0x52e: v52e = SLOAD v52d
    0x530: v530 = GT v263, v52e
    0x531: v531 = ISZERO v530
    0x532: v532(0x53a) = CONST 
    0x535: JUMPI v532(0x53a), v531

    Begin block 0x536
    prev=[0x515], succ=[]
    =================================
    0x536: v536(0x0) = CONST 
    0x539: REVERT v536(0x0), v536(0x0)

    Begin block 0x53a
    prev=[0x515], succ=[0x566, 0x56a]
    =================================
    0x53b: v53b(0x1) = CONST 
    0x53d: v53d(0xa0) = CONST 
    0x53f: v53f(0x2) = CONST 
    0x541: v541(0x10000000000000000000000000000000000000000) = EXP v53f(0x2), v53d(0xa0)
    0x542: v542(0xffffffffffffffffffffffffffffffffffffffff) = SUB v541(0x10000000000000000000000000000000000000000), v53b(0x1)
    0x544: v544 = AND v25b, v542(0xffffffffffffffffffffffffffffffffffffffff)
    0x545: v545(0x0) = CONST 
    0x549: MSTORE v545(0x0), v544
    0x54a: v54a(0x1) = CONST 
    0x54c: v54c(0x20) = CONST 
    0x550: MSTORE v54c(0x20), v54a(0x1)
    0x551: v551(0x40) = CONST 
    0x555: v555 = SHA3 v545(0x0), v551(0x40)
    0x556: v556 = CALLER 
    0x558: MSTORE v545(0x0), v556
    0x55b: MSTORE v54c(0x20), v555
    0x55d: v55d = SHA3 v545(0x0), v551(0x40)
    0x55e: v55e = SLOAD v55d
    0x560: v560 = GT v263, v55e
    0x561: v561 = ISZERO v560
    0x562: v562(0x56a) = CONST 
    0x565: JUMPI v562(0x56a), v561

    Begin block 0x566
    prev=[0x53a], succ=[]
    =================================
    0x566: v566(0x0) = CONST 
    0x569: REVERT v566(0x0), v566(0x0)

    Begin block 0x56a
    prev=[0x53a], succ=[0x593]
    =================================
    0x56b: v56b(0x1) = CONST 
    0x56d: v56d(0xa0) = CONST 
    0x56f: v56f(0x2) = CONST 
    0x571: v571(0x10000000000000000000000000000000000000000) = EXP v56f(0x2), v56d(0xa0)
    0x572: v572(0xffffffffffffffffffffffffffffffffffffffff) = SUB v571(0x10000000000000000000000000000000000000000), v56b(0x1)
    0x574: v574 = AND v25b, v572(0xffffffffffffffffffffffffffffffffffffffff)
    0x575: v575(0x0) = CONST 
    0x579: MSTORE v575(0x0), v574
    0x57a: v57a(0x20) = CONST 
    0x57e: MSTORE v57a(0x20), v575(0x0)
    0x57f: v57f(0x40) = CONST 
    0x582: v582 = SHA3 v575(0x0), v57f(0x40)
    0x583: v583 = SLOAD v582
    0x584: v584(0x593) = CONST 
    0x589: v589(0xffffffff) = CONST 
    0x58e: v58e(0xa83) = CONST 
    0x591: v591(0xa83) = AND v58e(0xa83), v589(0xffffffff)
    0x592: v592_0 = CALLPRIVATE v591(0xa83), v263, v583, v584(0x593)

    Begin block 0x593
    prev=[0x56a], succ=[0x5c8]
    =================================
    0x594: v594(0x1) = CONST 
    0x596: v596(0xa0) = CONST 
    0x598: v598(0x2) = CONST 
    0x59a: v59a(0x10000000000000000000000000000000000000000) = EXP v598(0x2), v596(0xa0)
    0x59b: v59b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59a(0x10000000000000000000000000000000000000000), v594(0x1)
    0x59e: v59e = AND v25b, v59b(0xffffffffffffffffffffffffffffffffffffffff)
    0x59f: v59f(0x0) = CONST 
    0x5a3: MSTORE v59f(0x0), v59e
    0x5a4: v5a4(0x20) = CONST 
    0x5a8: MSTORE v5a4(0x20), v59f(0x0)
    0x5a9: v5a9(0x40) = CONST 
    0x5ad: v5ad = SHA3 v59f(0x0), v5a9(0x40)
    0x5b1: SSTORE v5ad, v592_0
    0x5b4: v5b4 = AND v260, v59b(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b6: MSTORE v59f(0x0), v5b4
    0x5b7: v5b7 = SHA3 v59f(0x0), v5a9(0x40)
    0x5b8: v5b8 = SLOAD v5b7
    0x5b9: v5b9(0x5c8) = CONST 
    0x5be: v5be(0xffffffff) = CONST 
    0x5c3: v5c3(0xa69) = CONST 
    0x5c6: v5c6(0xa69) = AND v5c3(0xa69), v5be(0xffffffff)
    0x5c7: v5c7_0 = CALLPRIVATE v5c6(0xa69), v263, v5b8, v5b9(0x5c8)

    Begin block 0x5c8
    prev=[0x593], succ=[0x60a]
    =================================
    0x5c9: v5c9(0x1) = CONST 
    0x5cb: v5cb(0xa0) = CONST 
    0x5cd: v5cd(0x2) = CONST 
    0x5cf: v5cf(0x10000000000000000000000000000000000000000) = EXP v5cd(0x2), v5cb(0xa0)
    0x5d0: v5d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cf(0x10000000000000000000000000000000000000000), v5c9(0x1)
    0x5d3: v5d3 = AND v260, v5d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d4: v5d4(0x0) = CONST 
    0x5d8: MSTORE v5d4(0x0), v5d3
    0x5d9: v5d9(0x20) = CONST 
    0x5dd: MSTORE v5d9(0x20), v5d4(0x0)
    0x5de: v5de(0x40) = CONST 
    0x5e2: v5e2 = SHA3 v5d4(0x0), v5de(0x40)
    0x5e6: SSTORE v5e2, v5c7_0
    0x5e9: v5e9 = AND v25b, v5d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5eb: MSTORE v5d4(0x0), v5e9
    0x5ec: v5ec(0x1) = CONST 
    0x5ef: MSTORE v5d9(0x20), v5ec(0x1)
    0x5f2: v5f2 = SHA3 v5d4(0x0), v5de(0x40)
    0x5f3: v5f3 = CALLER 
    0x5f5: MSTORE v5d4(0x0), v5f3
    0x5f8: MSTORE v5d9(0x20), v5f2
    0x5f9: v5f9 = SHA3 v5d4(0x0), v5de(0x40)
    0x5fa: v5fa = SLOAD v5f9
    0x5fb: v5fb(0x60a) = CONST 
    0x600: v600(0xffffffff) = CONST 
    0x605: v605(0xa83) = CONST 
    0x608: v608(0xa83) = AND v605(0xa83), v600(0xffffffff)
    0x609: v609_0 = CALLPRIVATE v608(0xa83), v263, v5fa, v5fb(0x60a)

    Begin block 0x60a
    prev=[0x5c8], succ=[0x7ea9]
    =================================
    0x60b: v60b(0x1) = CONST 
    0x60d: v60d(0xa0) = CONST 
    0x60f: v60f(0x2) = CONST 
    0x611: v611(0x10000000000000000000000000000000000000000) = EXP v60f(0x2), v60d(0xa0)
    0x612: v612(0xffffffffffffffffffffffffffffffffffffffff) = SUB v611(0x10000000000000000000000000000000000000000), v60b(0x1)
    0x615: v615 = AND v25b, v612(0xffffffffffffffffffffffffffffffffffffffff)
    0x616: v616(0x0) = CONST 
    0x61a: MSTORE v616(0x0), v615
    0x61b: v61b(0x1) = CONST 
    0x61d: v61d(0x20) = CONST 
    0x621: MSTORE v61d(0x20), v61b(0x1)
    0x622: v622(0x40) = CONST 
    0x626: v626 = SHA3 v616(0x0), v622(0x40)
    0x627: v627 = CALLER 
    0x629: MSTORE v616(0x0), v627
    0x62b: MSTORE v61d(0x20), v626
    0x62f: v62f = SHA3 v616(0x0), v622(0x40)
    0x633: SSTORE v62f, v609_0
    0x635: v635 = MLOAD v622(0x40)
    0x638: MSTORE v635, v263
    0x63a: v63a = MLOAD v622(0x40)
    0x63d: v63d = AND v260, v612(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: v641(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x666: v666 = SUB v635, v63a
    0x669: v669 = ADD v61d(0x20), v666
    0x66b: LOG3 v63a, v669, v641(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v615, v63d
    0x66d: v66d(0x1) = CONST 
    0x674: JUMP v24c(0x7ea9)

    Begin block 0x7ea9
    prev=[0x60a], succ=[]
    =================================
    0x7eaa: v7eaa(0x40) = CONST 
    0x7ead: v7ead = MLOAD v7eaa(0x40)
    0x7eaf: v7eaf = ISZERO v66d(0x1)
    0x7eb0: v7eb0 = ISZERO v7eaf
    0x7eb2: MSTORE v7ead, v7eb0
    0x7eb3: v7eb3 = MLOAD v7eaa(0x40)
    0x7eb7: v7eb7 = SUB v7ead, v7eb3
    0x7eb8: v7eb8(0x20) = CONST 
    0x7eba: v7eba = ADD v7eb8(0x20), v7eb7
    0x7ebc: RETURN v7eb3, v7eba

}

function decimals()() public {
    Begin block 0x268
    prev=[], succ=[0x270, 0x274]
    =================================
    0x269: v269 = CALLVALUE 
    0x26b: v26b = ISZERO v269
    0x26c: v26c(0x274) = CONST 
    0x26f: JUMPI v26c(0x274), v26b

    Begin block 0x270
    prev=[0x268], succ=[]
    =================================
    0x270: v270(0x0) = CONST 
    0x273: REVERT v270(0x0), v270(0x0)

    Begin block 0x274
    prev=[0x268], succ=[0x675]
    =================================
    0x276: v276(0x27d) = CONST 
    0x279: v279(0x675) = CONST 
    0x27c: JUMP v279(0x675)

    Begin block 0x675
    prev=[0x274], succ=[0x27d]
    =================================
    0x676: v676(0x4) = CONST 
    0x678: v678 = SLOAD v676(0x4)
    0x679: v679(0x10000000000000000000000000000000000000000) = CONST 
    0x690: v690 = DIV v678, v679(0x10000000000000000000000000000000000000000)
    0x691: v691(0xff) = CONST 
    0x693: v693 = AND v691(0xff), v690
    0x695: JUMP v276(0x27d)

    Begin block 0x27d
    prev=[0x675], succ=[]
    =================================
    0x27e: v27e(0x40) = CONST 
    0x281: v281 = MLOAD v27e(0x40)
    0x282: v282(0xff) = CONST 
    0x286: v286 = AND v693, v282(0xff)
    0x288: MSTORE v281, v286
    0x289: v289 = MLOAD v27e(0x40)
    0x28d: v28d = SUB v281, v289
    0x28e: v28e(0x20) = CONST 
    0x290: v290 = ADD v28e(0x20), v28d
    0x292: RETURN v289, v290

}

function start_sale()() public {
    Begin block 0x293
    prev=[], succ=[0x29b, 0x29f]
    =================================
    0x294: v294 = CALLVALUE 
    0x296: v296 = ISZERO v294
    0x297: v297(0x29f) = CONST 
    0x29a: JUMPI v297(0x29f), v296

    Begin block 0x29b
    prev=[0x293], succ=[]
    =================================
    0x29b: v29b(0x0) = CONST 
    0x29e: REVERT v29b(0x0), v29b(0x0)

    Begin block 0x29f
    prev=[0x293], succ=[0x696]
    =================================
    0x2a1: v2a1(0x7edc) = CONST 
    0x2a4: v2a4(0x696) = CONST 
    0x2a7: JUMP v2a4(0x696)

    Begin block 0x696
    prev=[0x29f], succ=[0x7edc]
    =================================
    0x697: v697(0x5) = CONST 
    0x699: v699 = SLOAD v697(0x5)
    0x69b: JUMP v2a1(0x7edc)

    Begin block 0x7edc
    prev=[0x696], succ=[]
    =================================
    0x7edd: v7edd(0x40) = CONST 
    0x7ee0: v7ee0 = MLOAD v7edd(0x40)
    0x7ee3: MSTORE v7ee0, v699
    0x7ee4: v7ee4 = MLOAD v7edd(0x40)
    0x7ee8: v7ee8 = SUB v7ee0, v7ee4
    0x7ee9: v7ee9(0x20) = CONST 
    0x7eeb: v7eeb = ADD v7ee9(0x20), v7ee8
    0x7eed: RETURN v7ee4, v7eeb

}

function burn(uint256)() public {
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
    prev=[0x2a8], succ=[0x69c]
    =================================
    0x2b6: v2b6(0x2c0) = CONST 
    0x2b9: v2b9(0x4) = CONST 
    0x2bb: v2bb = CALLDATALOAD v2b9(0x4)
    0x2bc: v2bc(0x69c) = CONST 
    0x2bf: JUMP v2bc(0x69c)

    Begin block 0x69c
    prev=[0x2b4], succ=[0x6b4, 0x6b8]
    =================================
    0x69d: v69d = CALLER 
    0x69e: v69e(0x0) = CONST 
    0x6a2: MSTORE v69e(0x0), v69d
    0x6a3: v6a3(0x20) = CONST 
    0x6a7: MSTORE v6a3(0x20), v69e(0x0)
    0x6a8: v6a8(0x40) = CONST 
    0x6ab: v6ab = SHA3 v69e(0x0), v6a8(0x40)
    0x6ac: v6ac = SLOAD v6ab
    0x6ae: v6ae = GT v2bb, v6ac
    0x6af: v6af = ISZERO v6ae
    0x6b0: v6b0(0x6b8) = CONST 
    0x6b3: JUMPI v6b0(0x6b8), v6af

    Begin block 0x6b4
    prev=[0x69c], succ=[]
    =================================
    0x6b4: v6b4(0x0) = CONST 
    0x6b7: REVERT v6b4(0x0), v6b4(0x0)

    Begin block 0x6b8
    prev=[0x69c], succ=[0x6d9]
    =================================
    0x6ba: v6ba = CALLER 
    0x6bb: v6bb(0x0) = CONST 
    0x6bf: MSTORE v6bb(0x0), v6ba
    0x6c0: v6c0(0x20) = CONST 
    0x6c4: MSTORE v6c0(0x20), v6bb(0x0)
    0x6c5: v6c5(0x40) = CONST 
    0x6c8: v6c8 = SHA3 v6bb(0x0), v6c5(0x40)
    0x6c9: v6c9 = SLOAD v6c8
    0x6ca: v6ca(0x6d9) = CONST 
    0x6cf: v6cf(0xffffffff) = CONST 
    0x6d4: v6d4(0xa83) = CONST 
    0x6d7: v6d7(0xa83) = AND v6d4(0xa83), v6cf(0xffffffff)
    0x6d8: v6d8_0 = CALLPRIVATE v6d7(0xa83), v2bb, v6c9, v6ca(0x6d9)

    Begin block 0x6d9
    prev=[0x6b8], succ=[0x705]
    =================================
    0x6da: v6da(0x1) = CONST 
    0x6dc: v6dc(0xa0) = CONST 
    0x6de: v6de(0x2) = CONST 
    0x6e0: v6e0(0x10000000000000000000000000000000000000000) = EXP v6de(0x2), v6dc(0xa0)
    0x6e1: v6e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e0(0x10000000000000000000000000000000000000000), v6da(0x1)
    0x6e3: v6e3 = AND v6ba, v6e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x6e4: v6e4(0x0) = CONST 
    0x6e8: MSTORE v6e4(0x0), v6e3
    0x6e9: v6e9(0x20) = CONST 
    0x6ed: MSTORE v6e9(0x20), v6e4(0x0)
    0x6ee: v6ee(0x40) = CONST 
    0x6f1: v6f1 = SHA3 v6e4(0x0), v6ee(0x40)
    0x6f2: SSTORE v6f1, v6d8_0
    0x6f3: v6f3(0x3) = CONST 
    0x6f5: v6f5 = SLOAD v6f3(0x3)
    0x6f6: v6f6(0x705) = CONST 
    0x6fb: v6fb(0xffffffff) = CONST 
    0x700: v700(0xa83) = CONST 
    0x703: v703(0xa83) = AND v700(0xa83), v6fb(0xffffffff)
    0x704: v704_0 = CALLPRIVATE v703(0xa83), v2bb, v6f5, v6f6(0x705)

    Begin block 0x705
    prev=[0x6d9], succ=[0x2c0]
    =================================
    0x706: v706(0x3) = CONST 
    0x708: SSTORE v706(0x3), v704_0
    0x709: v709(0x40) = CONST 
    0x70c: v70c = MLOAD v709(0x40)
    0x70f: MSTORE v70c, v2bb
    0x711: v711 = MLOAD v709(0x40)
    0x712: v712(0x1) = CONST 
    0x714: v714(0xa0) = CONST 
    0x716: v716(0x2) = CONST 
    0x718: v718(0x10000000000000000000000000000000000000000) = EXP v716(0x2), v714(0xa0)
    0x719: v719(0xffffffffffffffffffffffffffffffffffffffff) = SUB v718(0x10000000000000000000000000000000000000000), v712(0x1)
    0x71b: v71b = AND v6ba, v719(0xffffffffffffffffffffffffffffffffffffffff)
    0x71d: v71d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x742: v742 = SUB v70c, v711
    0x743: v743(0x20) = CONST 
    0x745: v745 = ADD v743(0x20), v742
    0x747: LOG2 v711, v745, v71d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v71b
    0x74a: JUMP v2b6(0x2c0)

    Begin block 0x2c0
    prev=[0x705], succ=[]
    =================================
    0x2c1: STOP 

}

function depositContrac(uint256)() public {
    Begin block 0x2c2
    prev=[], succ=[0x74b]
    =================================
    0x2c3: v2c3(0x7f0d) = CONST 
    0x2c6: v2c6(0x4) = CONST 
    0x2c8: v2c8 = CALLDATALOAD v2c6(0x4)
    0x2c9: v2c9(0x74b) = CONST 
    0x2cc: JUMP v2c9(0x74b)

    Begin block 0x74b
    prev=[0x2c2], succ=[0x757]
    =================================
    0x74c: v74c(0x0) = CONST 
    0x74e: v74e(0x757) = CONST 
    0x751: v751 = ADDRESS 
    0x753: v753(0x42a) = CONST 
    0x756: v756_0 = CALLPRIVATE v753(0x42a), v2c8, v751, v74e(0x757)

    Begin block 0x757
    prev=[0x74b], succ=[0x7f0d]
    =================================
    0x759: v759(0x40) = CONST 
    0x75b: v75b = MLOAD v759(0x40)
    0x75c: v75c = ADDRESS 
    0x75f: v75f = ISZERO v2c8
    0x760: v760(0x8fc) = CONST 
    0x763: v763 = MUL v760(0x8fc), v75f
    0x767: v767(0x0) = CONST 
    0x76f: v76f = CALL v763, v75c, v2c8, v75b, v767(0x0), v75b, v767(0x0)
    0x778: JUMP v2c3(0x7f0d)

    Begin block 0x7f0d
    prev=[0x757], succ=[]
    =================================
    0x7f0e: v7f0e(0x40) = CONST 
    0x7f11: v7f11 = MLOAD v7f0e(0x40)
    0x7f13: v7f13 = ISZERO v76f
    0x7f14: v7f14 = ISZERO v7f13
    0x7f16: MSTORE v7f11, v7f14
    0x7f17: v7f17 = MLOAD v7f0e(0x40)
    0x7f1b: v7f1b = SUB v7f11, v7f17
    0x7f1c: v7f1c(0x20) = CONST 
    0x7f1e: v7f1e = ADD v7f1c(0x20), v7f1b
    0x7f20: RETURN v7f17, v7f1e

}

function balanceOf(address)() public {
    Begin block 0x2cd
    prev=[], succ=[0x2d5, 0x2d9]
    =================================
    0x2ce: v2ce = CALLVALUE 
    0x2d0: v2d0 = ISZERO v2ce
    0x2d1: v2d1(0x2d9) = CONST 
    0x2d4: JUMPI v2d1(0x2d9), v2d0

    Begin block 0x2d5
    prev=[0x2cd], succ=[]
    =================================
    0x2d5: v2d5(0x0) = CONST 
    0x2d8: REVERT v2d5(0x0), v2d5(0x0)

    Begin block 0x2d9
    prev=[0x2cd], succ=[0x779]
    =================================
    0x2db: v2db(0x7f40) = CONST 
    0x2de: v2de(0x1) = CONST 
    0x2e0: v2e0(0xa0) = CONST 
    0x2e2: v2e2(0x2) = CONST 
    0x2e4: v2e4(0x10000000000000000000000000000000000000000) = EXP v2e2(0x2), v2e0(0xa0)
    0x2e5: v2e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e4(0x10000000000000000000000000000000000000000), v2de(0x1)
    0x2e6: v2e6(0x4) = CONST 
    0x2e8: v2e8 = CALLDATALOAD v2e6(0x4)
    0x2e9: v2e9 = AND v2e8, v2e5(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ea: v2ea(0x779) = CONST 
    0x2ed: JUMP v2ea(0x779)

    Begin block 0x779
    prev=[0x2d9], succ=[0x7f40]
    =================================
    0x77a: v77a(0x1) = CONST 
    0x77c: v77c(0xa0) = CONST 
    0x77e: v77e(0x2) = CONST 
    0x780: v780(0x10000000000000000000000000000000000000000) = EXP v77e(0x2), v77c(0xa0)
    0x781: v781(0xffffffffffffffffffffffffffffffffffffffff) = SUB v780(0x10000000000000000000000000000000000000000), v77a(0x1)
    0x782: v782 = AND v781(0xffffffffffffffffffffffffffffffffffffffff), v2e9
    0x783: v783(0x0) = CONST 
    0x787: MSTORE v783(0x0), v782
    0x788: v788(0x20) = CONST 
    0x78c: MSTORE v788(0x20), v783(0x0)
    0x78d: v78d(0x40) = CONST 
    0x790: v790 = SHA3 v783(0x0), v78d(0x40)
    0x791: v791 = SLOAD v790
    0x793: JUMP v2db(0x7f40)

    Begin block 0x7f40
    prev=[0x779], succ=[]
    =================================
    0x7f41: v7f41(0x40) = CONST 
    0x7f44: v7f44 = MLOAD v7f41(0x40)
    0x7f47: MSTORE v7f44, v791
    0x7f48: v7f48 = MLOAD v7f41(0x40)
    0x7f4c: v7f4c = SUB v7f44, v7f48
    0x7f4d: v7f4d(0x20) = CONST 
    0x7f4f: v7f4f = ADD v7f4d(0x20), v7f4c
    0x7f51: RETURN v7f48, v7f4f

}

function soldAmount_USD()() public {
    Begin block 0x2ee
    prev=[], succ=[0x2f6, 0x2fa]
    =================================
    0x2ef: v2ef = CALLVALUE 
    0x2f1: v2f1 = ISZERO v2ef
    0x2f2: v2f2(0x2fa) = CONST 
    0x2f5: JUMPI v2f2(0x2fa), v2f1

    Begin block 0x2f6
    prev=[0x2ee], succ=[]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: REVERT v2f6(0x0), v2f6(0x0)

    Begin block 0x2fa
    prev=[0x2ee], succ=[0x794]
    =================================
    0x2fc: v2fc(0x7f71) = CONST 
    0x2ff: v2ff(0x794) = CONST 
    0x302: JUMP v2ff(0x794)

    Begin block 0x794
    prev=[0x2fa], succ=[0x7f71]
    =================================
    0x795: v795(0x9) = CONST 
    0x797: v797 = SLOAD v795(0x9)
    0x799: JUMP v2fc(0x7f71)

    Begin block 0x7f71
    prev=[0x794], succ=[]
    =================================
    0x7f72: v7f72(0x40) = CONST 
    0x7f75: v7f75 = MLOAD v7f72(0x40)
    0x7f78: MSTORE v7f75, v797
    0x7f79: v7f79 = MLOAD v7f72(0x40)
    0x7f7d: v7f7d = SUB v7f75, v7f79
    0x7f7e: v7f7e(0x20) = CONST 
    0x7f80: v7f80 = ADD v7f7e(0x20), v7f7d
    0x7f82: RETURN v7f79, v7f80

}

function symbol()() public {
    Begin block 0x303
    prev=[], succ=[0x30b, 0x30f]
    =================================
    0x304: v304 = CALLVALUE 
    0x306: v306 = ISZERO v304
    0x307: v307(0x30f) = CONST 
    0x30a: JUMPI v307(0x30f), v306

    Begin block 0x30b
    prev=[0x303], succ=[]
    =================================
    0x30b: v30b(0x0) = CONST 
    0x30e: REVERT v30b(0x0), v30b(0x0)

    Begin block 0x30f
    prev=[0x303], succ=[0x79a]
    =================================
    0x311: v311(0x7fa2) = CONST 
    0x314: v314(0x79a) = CONST 
    0x317: JUMP v314(0x79a)

    Begin block 0x79a
    prev=[0x30f], succ=[0x7fa2]
    =================================
    0x79b: v79b(0x40) = CONST 
    0x79e: v79e = MLOAD v79b(0x40)
    0x7a1: v7a1 = ADD v79b(0x40), v79e
    0x7a4: MSTORE v79b(0x40), v7a1
    0x7a5: v7a5(0x3) = CONST 
    0x7a8: MSTORE v79e, v7a5(0x3)
    0x7a9: v7a9(0x4448540000000000000000000000000000000000000000000000000000000000) = CONST 
    0x7ca: v7ca(0x20) = CONST 
    0x7cd: v7cd = ADD v79e, v7ca(0x20)
    0x7ce: MSTORE v7cd, v7a9(0x4448540000000000000000000000000000000000000000000000000000000000)
    0x7d0: JUMP v311(0x7fa2)

    Begin block 0x7fa2
    prev=[0x79a], succ=[0x14d0x303]
    =================================
    0x7fa3: v7fa3(0x40) = CONST 
    0x7fa6: v7fa6 = MLOAD v7fa3(0x40)
    0x7fa7: v7fa7(0x20) = CONST 
    0x7fab: MSTORE v7fa6, v7fa7(0x20)
    0x7fad: v7fad = MLOAD v79e
    0x7fb0: v7fb0 = ADD v7fa6, v7fa7(0x20)
    0x7fb1: MSTORE v7fb0, v7fad
    0x7fb3: v7fb3 = MLOAD v79e
    0x7fba: v7fba = ADD v7fa6, v7fa3(0x40)
    0x7fbd: v7fbd = ADD v79e, v7fa7(0x20)
    0x7fc2: v7fc2(0x0) = CONST 
    0x949b: v949b(0x14d) = CONST 
    0x94bb: JUMP v949b(0x14d)

    Begin block 0x14d0x303
    prev=[0x7fa2, 0x1560x303], succ=[0x1560x303, 0x1650x303]
    =================================
    0x14d0x303_0x0: v14d303_0 = PHI v7fc2(0x0), v303160
    0x1500x303: v303150 = LT v14d303_0, v7fb3
    0x1510x303: v303151 = ISZERO v303150
    0x1520x303: v303152(0x165) = CONST 
    0x1550x303: JUMPI v303152(0x165), v303151

    Begin block 0x1560x303
    prev=[0x14d0x303], succ=[0x14d0x303]
    =================================
    0x1560x303_0x0: v156303_0 = PHI v7fc2(0x0), v303160
    0x1580x303: v303158 = ADD v156303_0, v7fbd
    0x1590x303: v303159 = MLOAD v303158
    0x15c0x303: v30315c = ADD v156303_0, v7fba
    0x15d0x303: MSTORE v30315c, v303159
    0x15e0x303: v30315e(0x20) = CONST 
    0x1600x303: v303160 = ADD v30315e(0x20), v156303_0
    0x1610x303: v303161(0x14d) = CONST 
    0x1640x303: JUMP v303161(0x14d)

    Begin block 0x1650x303
    prev=[0x14d0x303], succ=[0x1920x303, 0x1790x303]
    =================================
    0x16e0x303: v30316e = ADD v7fb3, v7fba
    0x1700x303: v303170(0x1f) = CONST 
    0x1720x303: v303172 = AND v303170(0x1f), v7fb3
    0x1740x303: v303174 = ISZERO v303172
    0x1750x303: v303175(0x192) = CONST 
    0x1780x303: JUMPI v303175(0x192), v303174

    Begin block 0x1920x303
    prev=[0x1650x303, 0x1790x303], succ=[]
    =================================
    0x1920x303_0x1: v192303_1 = PHI v30318f, v30316e
    0x1980x303: v303198(0x40) = CONST 
    0x19a0x303: v30319a = MLOAD v303198(0x40)
    0x19d0x303: v30319d = SUB v192303_1, v30319a
    0x19f0x303: RETURN v30319a, v30319d

    Begin block 0x1790x303
    prev=[0x1650x303], succ=[0x1920x303]
    =================================
    0x17b0x303: v30317b = SUB v30316e, v303172
    0x17d0x303: v30317d = MLOAD v30317b
    0x17e0x303: v30317e(0x1) = CONST 
    0x1810x303: v303181(0x20) = CONST 
    0x1830x303: v303183 = SUB v303181(0x20), v303172
    0x1840x303: v303184(0x100) = CONST 
    0x1870x303: v303187 = EXP v303184(0x100), v303183
    0x1880x303: v303188 = SUB v303187, v30317e(0x1)
    0x1890x303: v303189 = NOT v303188
    0x18a0x303: v30318a = AND v303189, v30317d
    0x18c0x303: MSTORE v30317b, v30318a
    0x18d0x303: v30318d(0x20) = CONST 
    0x18f0x303: v30318f = ADD v30318d(0x20), v30317b
    0x20240x303: v3032024(0x192) = CONST 
    0x20440x303: JUMP v3032024(0x192)

}

function ETHBalance(address)() public {
    Begin block 0x318
    prev=[], succ=[0x320, 0x324]
    =================================
    0x319: v319 = CALLVALUE 
    0x31b: v31b = ISZERO v319
    0x31c: v31c(0x324) = CONST 
    0x31f: JUMPI v31c(0x324), v31b

    Begin block 0x320
    prev=[0x318], succ=[]
    =================================
    0x320: v320(0x0) = CONST 
    0x323: REVERT v320(0x0), v320(0x0)

    Begin block 0x324
    prev=[0x318], succ=[0x7d1]
    =================================
    0x326: v326(0x94db) = CONST 
    0x329: v329(0x1) = CONST 
    0x32b: v32b(0xa0) = CONST 
    0x32d: v32d(0x2) = CONST 
    0x32f: v32f(0x10000000000000000000000000000000000000000) = EXP v32d(0x2), v32b(0xa0)
    0x330: v330(0xffffffffffffffffffffffffffffffffffffffff) = SUB v32f(0x10000000000000000000000000000000000000000), v329(0x1)
    0x331: v331(0x4) = CONST 
    0x333: v333 = CALLDATALOAD v331(0x4)
    0x334: v334 = AND v333, v330(0xffffffffffffffffffffffffffffffffffffffff)
    0x335: v335(0x7d1) = CONST 
    0x338: JUMP v335(0x7d1)

    Begin block 0x7d1
    prev=[0x324], succ=[0x94db]
    =================================
    0x7d2: v7d2(0x2) = CONST 
    0x7d4: v7d4(0x20) = CONST 
    0x7d6: MSTORE v7d4(0x20), v7d2(0x2)
    0x7d7: v7d7(0x0) = CONST 
    0x7db: MSTORE v7d7(0x0), v334
    0x7dc: v7dc(0x40) = CONST 
    0x7df: v7df = SHA3 v7d7(0x0), v7dc(0x40)
    0x7e0: v7e0 = SLOAD v7df
    0x7e2: JUMP v326(0x94db)

    Begin block 0x94db
    prev=[0x7d1], succ=[]
    =================================
    0x94dc: v94dc(0x40) = CONST 
    0x94df: v94df = MLOAD v94dc(0x40)
    0x94e2: MSTORE v94df, v7e0
    0x94e3: v94e3 = MLOAD v94dc(0x40)
    0x94e7: v94e7 = SUB v94df, v94e3
    0x94e8: v94e8(0x20) = CONST 
    0x94ea: v94ea = ADD v94e8(0x20), v94e7
    0x94ec: RETURN v94e3, v94ea

}

function transfer(address,uint256)() public {
    Begin block 0x339
    prev=[], succ=[0x341, 0x345]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33c: v33c = ISZERO v33a
    0x33d: v33d(0x345) = CONST 
    0x340: JUMPI v33d(0x345), v33c

    Begin block 0x341
    prev=[0x339], succ=[]
    =================================
    0x341: v341(0x0) = CONST 
    0x344: REVERT v341(0x0), v341(0x0)

    Begin block 0x345
    prev=[0x339], succ=[0x950c]
    =================================
    0x347: v347(0x950c) = CONST 
    0x34a: v34a(0x1) = CONST 
    0x34c: v34c(0xa0) = CONST 
    0x34e: v34e(0x2) = CONST 
    0x350: v350(0x10000000000000000000000000000000000000000) = EXP v34e(0x2), v34c(0xa0)
    0x351: v351(0xffffffffffffffffffffffffffffffffffffffff) = SUB v350(0x10000000000000000000000000000000000000000), v34a(0x1)
    0x352: v352(0x4) = CONST 
    0x354: v354 = CALLDATALOAD v352(0x4)
    0x355: v355 = AND v354, v351(0xffffffffffffffffffffffffffffffffffffffff)
    0x356: v356(0x24) = CONST 
    0x358: v358 = CALLDATALOAD v356(0x24)
    0x359: v359(0x7e3) = CONST 
    0x35c: v35c_0 = CALLPRIVATE v359(0x7e3), v358, v355, v347(0x950c)

    Begin block 0x950c
    prev=[0x345], succ=[]
    =================================
    0x950d: v950d(0x40) = CONST 
    0x9510: v9510 = MLOAD v950d(0x40)
    0x9512: v9512 = ISZERO v35c_0
    0x9513: v9513 = ISZERO v9512
    0x9515: MSTORE v9510, v9513
    0x9516: v9516 = MLOAD v950d(0x40)
    0x951a: v951a = SUB v9510, v9516
    0x951b: v951b(0x20) = CONST 
    0x951d: v951d = ADD v951b(0x20), v951a
    0x951f: RETURN v9516, v951d

}

function affiliateAddress()() public {
    Begin block 0x35d
    prev=[], succ=[0x365, 0x369]
    =================================
    0x35e: v35e = CALLVALUE 
    0x360: v360 = ISZERO v35e
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x35d], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

    Begin block 0x369
    prev=[0x35d], succ=[0x8c4]
    =================================
    0x36b: v36b(0x953f) = CONST 
    0x36e: v36e(0x8c4) = CONST 
    0x371: JUMP v36e(0x8c4)

    Begin block 0x8c4
    prev=[0x369], succ=[0x953f]
    =================================
    0x8c5: v8c5(0x7) = CONST 
    0x8c7: v8c7 = SLOAD v8c5(0x7)
    0x8c8: v8c8(0x1) = CONST 
    0x8ca: v8ca(0xa0) = CONST 
    0x8cc: v8cc(0x2) = CONST 
    0x8ce: v8ce(0x10000000000000000000000000000000000000000) = EXP v8cc(0x2), v8ca(0xa0)
    0x8cf: v8cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ce(0x10000000000000000000000000000000000000000), v8c8(0x1)
    0x8d0: v8d0 = AND v8cf(0xffffffffffffffffffffffffffffffffffffffff), v8c7
    0x8d2: JUMP v36b(0x953f)

    Begin block 0x953f
    prev=[0x8c4], succ=[]
    =================================
    0x9540: v9540(0x40) = CONST 
    0x9543: v9543 = MLOAD v9540(0x40)
    0x9544: v9544(0x1) = CONST 
    0x9546: v9546(0xa0) = CONST 
    0x9548: v9548(0x2) = CONST 
    0x954a: v954a(0x10000000000000000000000000000000000000000) = EXP v9548(0x2), v9546(0xa0)
    0x954b: v954b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v954a(0x10000000000000000000000000000000000000000), v9544(0x1)
    0x954e: v954e = AND v8d0, v954b(0xffffffffffffffffffffffffffffffffffffffff)
    0x9550: MSTORE v9543, v954e
    0x9551: v9551 = MLOAD v9540(0x40)
    0x9555: v9555 = SUB v9543, v9551
    0x9556: v9556(0x20) = CONST 
    0x9558: v9558 = ADD v9556(0x20), v9555
    0x955a: RETURN v9551, v9558

}

function allowance(address,address)() public {
    Begin block 0x38e
    prev=[], succ=[0x396, 0x39a]
    =================================
    0x38f: v38f = CALLVALUE 
    0x391: v391 = ISZERO v38f
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x38e], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x38e], succ=[0x8d3]
    =================================
    0x39c: v39c(0x957a) = CONST 
    0x39f: v39f(0x1) = CONST 
    0x3a1: v3a1(0xa0) = CONST 
    0x3a3: v3a3(0x2) = CONST 
    0x3a5: v3a5(0x10000000000000000000000000000000000000000) = EXP v3a3(0x2), v3a1(0xa0)
    0x3a6: v3a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a5(0x10000000000000000000000000000000000000000), v39f(0x1)
    0x3a7: v3a7(0x4) = CONST 
    0x3a9: v3a9 = CALLDATALOAD v3a7(0x4)
    0x3ab: v3ab = AND v3a6(0xffffffffffffffffffffffffffffffffffffffff), v3a9
    0x3ad: v3ad(0x24) = CONST 
    0x3af: v3af = CALLDATALOAD v3ad(0x24)
    0x3b0: v3b0 = AND v3af, v3a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b1: v3b1(0x8d3) = CONST 
    0x3b4: JUMP v3b1(0x8d3)

    Begin block 0x8d3
    prev=[0x39a], succ=[0x957a]
    =================================
    0x8d4: v8d4(0x1) = CONST 
    0x8d6: v8d6(0xa0) = CONST 
    0x8d8: v8d8(0x2) = CONST 
    0x8da: v8da(0x10000000000000000000000000000000000000000) = EXP v8d8(0x2), v8d6(0xa0)
    0x8db: v8db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8da(0x10000000000000000000000000000000000000000), v8d4(0x1)
    0x8de: v8de = AND v8db(0xffffffffffffffffffffffffffffffffffffffff), v3ab
    0x8df: v8df(0x0) = CONST 
    0x8e3: MSTORE v8df(0x0), v8de
    0x8e4: v8e4(0x1) = CONST 
    0x8e6: v8e6(0x20) = CONST 
    0x8ea: MSTORE v8e6(0x20), v8e4(0x1)
    0x8eb: v8eb(0x40) = CONST 
    0x8ef: v8ef = SHA3 v8df(0x0), v8eb(0x40)
    0x8f3: v8f3 = AND v8db(0xffffffffffffffffffffffffffffffffffffffff), v3b0
    0x8f5: MSTORE v8df(0x0), v8f3
    0x8f9: MSTORE v8e6(0x20), v8ef
    0x8fa: v8fa = SHA3 v8df(0x0), v8eb(0x40)
    0x8fb: v8fb = SLOAD v8fa
    0x8fd: JUMP v39c(0x957a)

    Begin block 0x957a
    prev=[0x8d3], succ=[]
    =================================
    0x957b: v957b(0x40) = CONST 
    0x957e: v957e = MLOAD v957b(0x40)
    0x9581: MSTORE v957e, v8fb
    0x9582: v9582 = MLOAD v957b(0x40)
    0x9586: v9586 = SUB v957e, v9582
    0x9587: v9587(0x20) = CONST 
    0x9589: v9589 = ADD v9587(0x20), v9586
    0x958b: RETURN v9582, v9589

}

function presalePeriod()() public {
    Begin block 0x3b5
    prev=[], succ=[0x3bd, 0x3c1]
    =================================
    0x3b6: v3b6 = CALLVALUE 
    0x3b8: v3b8 = ISZERO v3b6
    0x3b9: v3b9(0x3c1) = CONST 
    0x3bc: JUMPI v3b9(0x3c1), v3b8

    Begin block 0x3bd
    prev=[0x3b5], succ=[]
    =================================
    0x3bd: v3bd(0x0) = CONST 
    0x3c0: REVERT v3bd(0x0), v3bd(0x0)

    Begin block 0x3c1
    prev=[0x3b5], succ=[0x8fe]
    =================================
    0x3c3: v3c3(0x95ab) = CONST 
    0x3c6: v3c6(0x8fe) = CONST 
    0x3c9: JUMP v3c6(0x8fe)

    Begin block 0x8fe
    prev=[0x3c1], succ=[0x95ab]
    =================================
    0x8ff: v8ff(0x6) = CONST 
    0x901: v901 = SLOAD v8ff(0x6)
    0x903: JUMP v3c3(0x95ab)

    Begin block 0x95ab
    prev=[0x8fe], succ=[]
    =================================
    0x95ac: v95ac(0x40) = CONST 
    0x95af: v95af = MLOAD v95ac(0x40)
    0x95b2: MSTORE v95af, v901
    0x95b3: v95b3 = MLOAD v95ac(0x40)
    0x95b7: v95b7 = SUB v95af, v95b3
    0x95b8: v95b8(0x20) = CONST 
    0x95ba: v95ba = ADD v95b8(0x20), v95b7
    0x95bc: RETURN v95b3, v95ba

}

function contract_owner_address()() public {
    Begin block 0x3ca
    prev=[], succ=[0x3d2, 0x3d6]
    =================================
    0x3cb: v3cb = CALLVALUE 
    0x3cd: v3cd = ISZERO v3cb
    0x3ce: v3ce(0x3d6) = CONST 
    0x3d1: JUMPI v3ce(0x3d6), v3cd

    Begin block 0x3d2
    prev=[0x3ca], succ=[]
    =================================
    0x3d2: v3d2(0x0) = CONST 
    0x3d5: REVERT v3d2(0x0), v3d2(0x0)

    Begin block 0x3d6
    prev=[0x3ca], succ=[0x904]
    =================================
    0x3d8: v3d8(0x95dc) = CONST 
    0x3db: v3db(0x904) = CONST 
    0x3de: JUMP v3db(0x904)

    Begin block 0x904
    prev=[0x3d6], succ=[0x95dc]
    =================================
    0x905: v905(0x4) = CONST 
    0x907: v907 = SLOAD v905(0x4)
    0x908: v908(0x1) = CONST 
    0x90a: v90a(0xa0) = CONST 
    0x90c: v90c(0x2) = CONST 
    0x90e: v90e(0x10000000000000000000000000000000000000000) = EXP v90c(0x2), v90a(0xa0)
    0x90f: v90f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v90e(0x10000000000000000000000000000000000000000), v908(0x1)
    0x910: v910 = AND v90f(0xffffffffffffffffffffffffffffffffffffffff), v907
    0x912: JUMP v3d8(0x95dc)

    Begin block 0x95dc
    prev=[0x904], succ=[]
    =================================
    0x95dd: v95dd(0x40) = CONST 
    0x95e0: v95e0 = MLOAD v95dd(0x40)
    0x95e1: v95e1(0x1) = CONST 
    0x95e3: v95e3(0xa0) = CONST 
    0x95e5: v95e5(0x2) = CONST 
    0x95e7: v95e7(0x10000000000000000000000000000000000000000) = EXP v95e5(0x2), v95e3(0xa0)
    0x95e8: v95e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95e7(0x10000000000000000000000000000000000000000), v95e1(0x1)
    0x95eb: v95eb = AND v910, v95e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x95ed: MSTORE v95e0, v95eb
    0x95ee: v95ee = MLOAD v95dd(0x40)
    0x95f2: v95f2 = SUB v95e0, v95ee
    0x95f3: v95f3(0x20) = CONST 
    0x95f5: v95f5 = ADD v95f3(0x20), v95f2
    0x95f7: RETURN v95ee, v95f5

}

function refund(address)() public {
    Begin block 0x3df
    prev=[], succ=[0x913]
    =================================
    0x3e0: v3e0(0x9617) = CONST 
    0x3e3: v3e3(0x1) = CONST 
    0x3e5: v3e5(0xa0) = CONST 
    0x3e7: v3e7(0x2) = CONST 
    0x3e9: v3e9(0x10000000000000000000000000000000000000000) = EXP v3e7(0x2), v3e5(0xa0)
    0x3ea: v3ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e9(0x10000000000000000000000000000000000000000), v3e3(0x1)
    0x3eb: v3eb(0x4) = CONST 
    0x3ed: v3ed = CALLDATALOAD v3eb(0x4)
    0x3ee: v3ee = AND v3ed, v3ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ef: v3ef(0x913) = CONST 
    0x3f2: JUMP v3ef(0x913)

    Begin block 0x913
    prev=[0x3df], succ=[0x920, 0x924]
    =================================
    0x914: v914(0x0) = CONST 
    0x918: v918 = ADDRESS 
    0x919: v919 = BALANCE v918
    0x91b: v91b = LT v914(0x0), v919
    0x91c: v91c(0x924) = CONST 
    0x91f: JUMPI v91c(0x924), v91b

    Begin block 0x920
    prev=[0x913], succ=[]
    =================================
    0x920: v920(0x0) = CONST 
    0x923: REVERT v920(0x0), v920(0x0)

    Begin block 0x924
    prev=[0x913], succ=[0x960, 0x968]
    =================================
    0x927: v927(0x1) = CONST 
    0x929: v929(0xa0) = CONST 
    0x92b: v92b(0x2) = CONST 
    0x92d: v92d(0x10000000000000000000000000000000000000000) = EXP v92b(0x2), v929(0xa0)
    0x92e: v92e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v92d(0x10000000000000000000000000000000000000000), v927(0x1)
    0x930: v930 = AND v3ee, v92e(0xffffffffffffffffffffffffffffffffffffffff)
    0x931: v931(0x0) = CONST 
    0x935: MSTORE v931(0x0), v930
    0x936: v936(0x20) = CONST 
    0x93a: MSTORE v936(0x20), v931(0x0)
    0x93b: v93b(0x40) = CONST 
    0x93f: v93f = SHA3 v931(0x0), v93b(0x40)
    0x940: v940 = SLOAD v93f
    0x941: v941(0x2) = CONST 
    0x945: MSTORE v936(0x20), v941(0x2)
    0x948: v948 = SHA3 v931(0x0), v93b(0x40)
    0x949: v949 = SLOAD v948
    0x94a: v94a(0x6) = CONST 
    0x94c: v94c = SLOAD v94a(0x6)
    0x94d: v94d(0x5) = CONST 
    0x94f: v94f = SLOAD v94d(0x5)
    0x950: v950(0x15180) = CONST 
    0x956: v956 = MUL v94c, v950(0x15180)
    0x957: v957 = ADD v956, v94f
    0x958: v958 = TIMESTAMP 
    0x959: v959 = GT v958, v957
    0x95b: v95b = ISZERO v959
    0x95c: v95c(0x968) = CONST 
    0x95f: JUMPI v95c(0x968), v95b

    Begin block 0x960
    prev=[0x924], succ=[0x968]
    =================================
    0x961: v961(0x8) = CONST 
    0x963: v963 = SLOAD v961(0x8)
    0x964: v964(0x9) = CONST 
    0x966: v966 = SLOAD v964(0x9)
    0x967: v967 = LT v966, v963
    0x2a24: v2a24(0x968) = CONST 
    0x2a44: JUMP v2a24(0x968)

    Begin block 0x968
    prev=[0x924, 0x960], succ=[0x96f, 0x973]
    =================================
    0x968_0x0: v968_0 = PHI v959, v967
    0x969: v969 = ISZERO v968_0
    0x96a: v96a = ISZERO v969
    0x96b: v96b(0x973) = CONST 
    0x96e: JUMPI v96b(0x973), v96a

    Begin block 0x96f
    prev=[0x968], succ=[]
    =================================
    0x96f: v96f(0x0) = CONST 
    0x972: REVERT v96f(0x0), v96f(0x0)

    Begin block 0x973
    prev=[0x968], succ=[0x97c, 0x980]
    =================================
    0x974: v974(0x0) = CONST 
    0x977: v977 = GT v940, v974(0x0)
    0x978: v978(0x980) = CONST 
    0x97b: JUMPI v978(0x980), v977

    Begin block 0x97c
    prev=[0x973], succ=[]
    =================================
    0x97c: v97c(0x0) = CONST 
    0x97f: REVERT v97c(0x0), v97c(0x0)

    Begin block 0x980
    prev=[0x973], succ=[0x989, 0x98d]
    =================================
    0x981: v981(0x0) = CONST 
    0x984: v984 = GT v949, v981(0x0)
    0x985: v985(0x98d) = CONST 
    0x988: JUMPI v985(0x98d), v984

    Begin block 0x989
    prev=[0x980], succ=[]
    =================================
    0x989: v989(0x0) = CONST 
    0x98c: REVERT v989(0x0), v989(0x0)

    Begin block 0x98d
    prev=[0x980], succ=[0x9b6]
    =================================
    0x98e: v98e(0x1) = CONST 
    0x990: v990(0xa0) = CONST 
    0x992: v992(0x2) = CONST 
    0x994: v994(0x10000000000000000000000000000000000000000) = EXP v992(0x2), v990(0xa0)
    0x995: v995(0xffffffffffffffffffffffffffffffffffffffff) = SUB v994(0x10000000000000000000000000000000000000000), v98e(0x1)
    0x997: v997 = AND v3ee, v995(0xffffffffffffffffffffffffffffffffffffffff)
    0x998: v998(0x0) = CONST 
    0x99c: MSTORE v998(0x0), v997
    0x99d: v99d(0x20) = CONST 
    0x9a1: MSTORE v99d(0x20), v998(0x0)
    0x9a2: v9a2(0x40) = CONST 
    0x9a5: v9a5 = SHA3 v998(0x0), v9a2(0x40)
    0x9a6: v9a6 = SLOAD v9a5
    0x9a7: v9a7(0x9b6) = CONST 
    0x9ac: v9ac(0xffffffff) = CONST 
    0x9b1: v9b1(0xa83) = CONST 
    0x9b4: v9b4(0xa83) = AND v9b1(0xa83), v9ac(0xffffffff)
    0x9b5: v9b5_0 = CALLPRIVATE v9b4(0xa83), v940, v9a6, v9a7(0x9b6)

    Begin block 0x9b6
    prev=[0x98d], succ=[0x9ee]
    =================================
    0x9b7: v9b7(0x1) = CONST 
    0x9b9: v9b9(0xa0) = CONST 
    0x9bb: v9bb(0x2) = CONST 
    0x9bd: v9bd(0x10000000000000000000000000000000000000000) = EXP v9bb(0x2), v9b9(0xa0)
    0x9be: v9be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9bd(0x10000000000000000000000000000000000000000), v9b7(0x1)
    0x9c1: v9c1 = AND v3ee, v9be(0xffffffffffffffffffffffffffffffffffffffff)
    0x9c2: v9c2(0x0) = CONST 
    0x9c6: MSTORE v9c2(0x0), v9c1
    0x9c7: v9c7(0x20) = CONST 
    0x9cb: MSTORE v9c7(0x20), v9c2(0x0)
    0x9cc: v9cc(0x40) = CONST 
    0x9d0: v9d0 = SHA3 v9c2(0x0), v9cc(0x40)
    0x9d4: SSTORE v9d0, v9b5_0
    0x9d5: v9d5(0x4) = CONST 
    0x9d7: v9d7 = SLOAD v9d5(0x4)
    0x9da: v9da = AND v9be(0xffffffffffffffffffffffffffffffffffffffff), v9d7
    0x9dc: MSTORE v9c2(0x0), v9da
    0x9dd: v9dd = SHA3 v9c2(0x0), v9cc(0x40)
    0x9de: v9de = SLOAD v9dd
    0x9df: v9df(0x9ee) = CONST 
    0x9e4: v9e4(0xffffffff) = CONST 
    0x9e9: v9e9(0xa69) = CONST 
    0x9ec: v9ec(0xa69) = AND v9e9(0xa69), v9e4(0xffffffff)
    0x9ed: v9ed_0 = CALLPRIVATE v9ec(0xa69), v940, v9de, v9df(0x9ee)

    Begin block 0x9ee
    prev=[0x9b6], succ=[0xa27]
    =================================
    0x9ef: v9ef(0x4) = CONST 
    0x9f1: v9f1 = SLOAD v9ef(0x4)
    0x9f2: v9f2(0x1) = CONST 
    0x9f4: v9f4(0xa0) = CONST 
    0x9f6: v9f6(0x2) = CONST 
    0x9f8: v9f8(0x10000000000000000000000000000000000000000) = EXP v9f6(0x2), v9f4(0xa0)
    0x9f9: v9f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f8(0x10000000000000000000000000000000000000000), v9f2(0x1)
    0x9fc: v9fc = AND v9f9(0xffffffffffffffffffffffffffffffffffffffff), v9f1
    0x9fd: v9fd(0x0) = CONST 
    0xa01: MSTORE v9fd(0x0), v9fc
    0xa02: va02(0x20) = CONST 
    0xa06: MSTORE va02(0x20), v9fd(0x0)
    0xa07: va07(0x40) = CONST 
    0xa0b: va0b = SHA3 v9fd(0x0), va07(0x40)
    0xa0f: SSTORE va0b, v9ed_0
    0xa12: va12 = AND v3ee, v9f9(0xffffffffffffffffffffffffffffffffffffffff)
    0xa14: MSTORE v9fd(0x0), va12
    0xa15: va15(0x2) = CONST 
    0xa19: MSTORE va02(0x20), va15(0x2)
    0xa1c: va1c = SHA3 v9fd(0x0), va07(0x40)
    0xa1d: SSTORE va1c, v9fd(0x0)
    0xa1e: va1e(0xa27) = CONST 
    0xa23: va23(0x42a) = CONST 
    0xa26: va26_0 = CALLPRIVATE va23(0x42a), v949, v3ee, va1e(0xa27)

    Begin block 0xa27
    prev=[0x9ee], succ=[0xa55, 0xa5e]
    =================================
    0xa29: va29(0x40) = CONST 
    0xa2b: va2b = MLOAD va29(0x40)
    0xa2c: va2c(0x1) = CONST 
    0xa2e: va2e(0xa0) = CONST 
    0xa30: va30(0x2) = CONST 
    0xa32: va32(0x10000000000000000000000000000000000000000) = EXP va30(0x2), va2e(0xa0)
    0xa33: va33(0xffffffffffffffffffffffffffffffffffffffff) = SUB va32(0x10000000000000000000000000000000000000000), va2c(0x1)
    0xa35: va35 = AND v3ee, va33(0xffffffffffffffffffffffffffffffffffffffff)
    0xa38: va38 = ISZERO v949
    0xa39: va39(0x8fc) = CONST 
    0xa3c: va3c = MUL va39(0x8fc), va38
    0xa40: va40(0x0) = CONST 
    0xa48: va48 = CALL va3c, va35, v949, va2b, va40(0x0), va2b, va40(0x0)
    0xa4e: va4e = ISZERO va48
    0xa50: va50 = ISZERO va4e
    0xa51: va51(0xa5e) = CONST 
    0xa54: JUMPI va51(0xa5e), va50

    Begin block 0xa55
    prev=[0xa27], succ=[]
    =================================
    0xa55: va55 = RETURNDATASIZE 
    0xa56: va56(0x0) = CONST 
    0xa59: RETURNDATACOPY va56(0x0), va56(0x0), va55
    0xa5a: va5a = RETURNDATASIZE 
    0xa5b: va5b(0x0) = CONST 
    0xa5d: REVERT va5b(0x0), va5a

    Begin block 0xa5e
    prev=[0xa27], succ=[0x9617]
    =================================
    0xa60: va60(0x1) = CONST 
    0xa68: JUMP v3e0(0x9617)

    Begin block 0x9617
    prev=[0xa5e], succ=[]
    =================================
    0x9618: v9618(0x40) = CONST 
    0x961b: v961b = MLOAD v9618(0x40)
    0x961d: v961d = ISZERO va60(0x1)
    0x961e: v961e = ISZERO v961d
    0x9620: MSTORE v961b, v961e
    0x9621: v9621 = MLOAD v9618(0x40)
    0x9625: v9625 = SUB v961b, v9621
    0x9626: v9626(0x20) = CONST 
    0x9628: v9628 = ADD v9626(0x20), v9625
    0x962a: RETURN v9621, v9628

}

function 0x42a(v42aarg0, v42aarg1, v42aarg2) private {
    Begin block 0x42a
    prev=[], succ=[]
    =================================
    0x42b: v42b = CALLER 
    0x42c: v42c(0x0) = CONST 
    0x430: MSTORE v42c(0x0), v42b
    0x431: v431(0x1) = CONST 
    0x433: v433(0x20) = CONST 
    0x437: MSTORE v433(0x20), v431(0x1)
    0x438: v438(0x40) = CONST 
    0x43c: v43c = SHA3 v42c(0x0), v438(0x40)
    0x43d: v43d(0x1) = CONST 
    0x43f: v43f(0xa0) = CONST 
    0x441: v441(0x2) = CONST 
    0x443: v443(0x10000000000000000000000000000000000000000) = EXP v441(0x2), v43f(0xa0)
    0x444: v444(0xffffffffffffffffffffffffffffffffffffffff) = SUB v443(0x10000000000000000000000000000000000000000), v43d(0x1)
    0x446: v446 = AND v42aarg1, v444(0xffffffffffffffffffffffffffffffffffffffff)
    0x449: MSTORE v42c(0x0), v446
    0x44c: MSTORE v433(0x20), v43c
    0x44f: v44f = SHA3 v42c(0x0), v438(0x40)
    0x452: SSTORE v44f, v42aarg0
    0x454: v454 = MLOAD v438(0x40)
    0x457: MSTORE v454, v42aarg0
    0x459: v459 = MLOAD v438(0x40)
    0x460: v460(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x484: v484 = SUB v454, v459
    0x485: v485 = ADD v484, v433(0x20)
    0x487: LOG3 v459, v485, v460(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v42b, v446
    0x489: v489(0x1) = CONST 
    0x48f: RETURNPRIVATE v42aarg2, v489(0x1)

}

function 0x7e3(v7e3arg0, v7e3arg1, v7e3arg2) private {
    Begin block 0x7e3
    prev=[], succ=[0x7f6, 0x7fa]
    =================================
    0x7e4: v7e4(0x0) = CONST 
    0x7e6: v7e6(0x1) = CONST 
    0x7e8: v7e8(0xa0) = CONST 
    0x7ea: v7ea(0x2) = CONST 
    0x7ec: v7ec(0x10000000000000000000000000000000000000000) = EXP v7ea(0x2), v7e8(0xa0)
    0x7ed: v7ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ec(0x10000000000000000000000000000000000000000), v7e6(0x1)
    0x7ef: v7ef = AND v7e3arg1, v7ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f0: v7f0 = ISZERO v7ef
    0x7f1: v7f1 = ISZERO v7f0
    0x7f2: v7f2(0x7fa) = CONST 
    0x7f5: JUMPI v7f2(0x7fa), v7f1

    Begin block 0x7f6
    prev=[0x7e3], succ=[]
    =================================
    0x7f6: v7f6(0x0) = CONST 
    0x7f9: REVERT v7f6(0x0), v7f6(0x0)

    Begin block 0x7fa
    prev=[0x7e3], succ=[0x812, 0x816]
    =================================
    0x7fb: v7fb = CALLER 
    0x7fc: v7fc(0x0) = CONST 
    0x800: MSTORE v7fc(0x0), v7fb
    0x801: v801(0x20) = CONST 
    0x805: MSTORE v801(0x20), v7fc(0x0)
    0x806: v806(0x40) = CONST 
    0x809: v809 = SHA3 v7fc(0x0), v806(0x40)
    0x80a: v80a = SLOAD v809
    0x80c: v80c = GT v7e3arg0, v80a
    0x80d: v80d = ISZERO v80c
    0x80e: v80e(0x816) = CONST 
    0x811: JUMPI v80e(0x816), v80d

    Begin block 0x812
    prev=[0x7fa], succ=[]
    =================================
    0x812: v812(0x0) = CONST 
    0x815: REVERT v812(0x0), v812(0x0)

    Begin block 0x816
    prev=[0x7fa], succ=[0x836]
    =================================
    0x817: v817 = CALLER 
    0x818: v818(0x0) = CONST 
    0x81c: MSTORE v818(0x0), v817
    0x81d: v81d(0x20) = CONST 
    0x821: MSTORE v81d(0x20), v818(0x0)
    0x822: v822(0x40) = CONST 
    0x825: v825 = SHA3 v818(0x0), v822(0x40)
    0x826: v826 = SLOAD v825
    0x827: v827(0x836) = CONST 
    0x82c: v82c(0xffffffff) = CONST 
    0x831: v831(0xa83) = CONST 
    0x834: v834(0xa83) = AND v831(0xa83), v82c(0xffffffff)
    0x835: v835_0 = CALLPRIVATE v834(0xa83), v7e3arg0, v826, v827(0x836)

    Begin block 0x836
    prev=[0x816], succ=[0x868]
    =================================
    0x837: v837 = CALLER 
    0x838: v838(0x0) = CONST 
    0x83c: MSTORE v838(0x0), v837
    0x83d: v83d(0x20) = CONST 
    0x841: MSTORE v83d(0x20), v838(0x0)
    0x842: v842(0x40) = CONST 
    0x846: v846 = SHA3 v838(0x0), v842(0x40)
    0x84a: SSTORE v846, v835_0
    0x84b: v84b(0x1) = CONST 
    0x84d: v84d(0xa0) = CONST 
    0x84f: v84f(0x2) = CONST 
    0x851: v851(0x10000000000000000000000000000000000000000) = EXP v84f(0x2), v84d(0xa0)
    0x852: v852(0xffffffffffffffffffffffffffffffffffffffff) = SUB v851(0x10000000000000000000000000000000000000000), v84b(0x1)
    0x854: v854 = AND v7e3arg1, v852(0xffffffffffffffffffffffffffffffffffffffff)
    0x856: MSTORE v838(0x0), v854
    0x857: v857 = SHA3 v838(0x0), v842(0x40)
    0x858: v858 = SLOAD v857
    0x859: v859(0x868) = CONST 
    0x85e: v85e(0xffffffff) = CONST 
    0x863: v863(0xa69) = CONST 
    0x866: v866(0xa69) = AND v863(0xa69), v85e(0xffffffff)
    0x867: v867_0 = CALLPRIVATE v866(0xa69), v7e3arg0, v858, v859(0x868)

    Begin block 0x868
    prev=[0x836], succ=[]
    =================================
    0x869: v869(0x1) = CONST 
    0x86b: v86b(0xa0) = CONST 
    0x86d: v86d(0x2) = CONST 
    0x86f: v86f(0x10000000000000000000000000000000000000000) = EXP v86d(0x2), v86b(0xa0)
    0x870: v870(0xffffffffffffffffffffffffffffffffffffffff) = SUB v86f(0x10000000000000000000000000000000000000000), v869(0x1)
    0x872: v872 = AND v7e3arg1, v870(0xffffffffffffffffffffffffffffffffffffffff)
    0x873: v873(0x0) = CONST 
    0x877: MSTORE v873(0x0), v872
    0x878: v878(0x20) = CONST 
    0x87c: MSTORE v878(0x20), v873(0x0)
    0x87d: v87d(0x40) = CONST 
    0x882: v882 = SHA3 v873(0x0), v87d(0x40)
    0x886: SSTORE v882, v867_0
    0x888: v888 = MLOAD v87d(0x40)
    0x88b: MSTORE v888, v7e3arg0
    0x88d: v88d = MLOAD v87d(0x40)
    0x890: v890 = CALLER 
    0x892: v892(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x8b6: v8b6 = SUB v888, v88d
    0x8b9: v8b9 = ADD v878(0x20), v8b6
    0x8bb: LOG3 v88d, v8b9, v892(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v890, v872
    0x8bd: v8bd(0x1) = CONST 
    0x8c3: RETURNPRIVATE v7e3arg2, v8bd(0x1)

}

function 0xa69(va69arg0, va69arg1, va69arg2) private {
    Begin block 0xa69
    prev=[], succ=[0xa77, 0x964a]
    =================================
    0xa6a: va6a(0x0) = CONST 
    0xa6e: va6e = ADD va69arg0, va69arg1
    0xa71: va71 = LT va6e, va69arg1
    0xa72: va72 = ISZERO va71
    0xa73: va73(0x964a) = CONST 
    0xa76: JUMPI va73(0x964a), va72

    Begin block 0xa77
    prev=[0xa69], succ=[]
    =================================
    0xa77: THROW 

    Begin block 0x964a
    prev=[0xa69], succ=[0xea6e]
    =================================
    0xbff6: vbff6(0xea6e) = CONST 
    0xc016: JUMP vbff6(0xea6e)

    Begin block 0xea6e
    prev=[0x964a], succ=[]
    =================================
    0xea74: RETURNPRIVATE va69arg2, va6e

}

function 0xa83(va83arg0, va83arg1, va83arg2) private {
    Begin block 0xa83
    prev=[], succ=[0xa8e, 0xa8f]
    =================================
    0xa84: va84(0x0) = CONST 
    0xa88: va88 = GT va83arg0, va83arg1
    0xa89: va89 = ISZERO va88
    0xa8a: va8a(0xa8f) = CONST 
    0xa8d: JUMPI va8a(0xa8f), va89

    Begin block 0xa8e
    prev=[0xa83], succ=[]
    =================================
    0xa8e: THROW 

    Begin block 0xa8f
    prev=[0xa83], succ=[]
    =================================
    0xa92: va92 = SUB va83arg1, va83arg0
    0xa94: RETURNPRIVATE va83arg2, va92

}

