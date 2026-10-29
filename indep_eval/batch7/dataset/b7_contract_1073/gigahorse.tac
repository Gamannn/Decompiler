// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1073
// Public functions (22):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeIn(address)  [0x9cf568c6]
//   freezeOut(address)  [0xb81180a3]
//   lock(address)  [0xf435f5a7]
//   mint(uint256)  [0xa0712d68]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   setFreezeIn(address[],bool)  [0xb0c39bbd]
//   setFreezeOut(address[],bool)  [0x40fe90d0]
//   setLock(address[],uint256[])  [0x3d724027]
//   setNameSymbol(string,string)  [0x504334c2]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawEther(uint256)  [0x3bed33ce]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (6):
//   approve(address,uint256) guarded by 0x6
//   mint(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setFreezeIn(address[],bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   setFreezeOut(address[],bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x482c6]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2d4c6: v2d4c6(0x482c6) = CONST 
    0x2d4e6: JUMPI v2d4c6(0x482c6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3b0c6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x2dec6: v2dec6(0x3b0c6) = CONST 
    0x2dee6: JUMPI v2dec6(0x3b0c6), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x3bac6]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x2e8c6: v2e8c6(0x3bac6) = CONST 
    0x2e8e6: JUMPI v2e8c6(0x3bac6), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x3c4c6]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x2f2c6: v2f2c6(0x3c4c6) = CONST 
    0x2f2e6: JUMPI v2f2c6(0x3c4c6), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x3cec6]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x2fcc6: v2fcc6(0x3cec6) = CONST 
    0x2fce6: JUMPI v2fcc6(0x3cec6), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x3d8c6]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x306c6: v306c6(0x3d8c6) = CONST 
    0x306e6: JUMPI v306c6(0x3d8c6), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x3e2c6]
    =================================
    0x6d: v6d(0x3bed33ce) = CONST 
    0x72: v72 = EQ v6d(0x3bed33ce), v34
    0x310c6: v310c6(0x3e2c6) = CONST 
    0x310e6: JUMPI v310c6(0x3e2c6), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x3ecc6]
    =================================
    0x78: v78(0x3d724027) = CONST 
    0x7d: v7d = EQ v78(0x3d724027), v34
    0x31ac6: v31ac6(0x3ecc6) = CONST 
    0x31ae6: JUMPI v31ac6(0x3ecc6), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x3f6c6]
    =================================
    0x83: v83(0x40fe90d0) = CONST 
    0x88: v88 = EQ v83(0x40fe90d0), v34
    0x324c6: v324c6(0x3f6c6) = CONST 
    0x324e6: JUMPI v324c6(0x3f6c6), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x400c6]
    =================================
    0x8e: v8e(0x42966c68) = CONST 
    0x93: v93 = EQ v8e(0x42966c68), v34
    0x32ec6: v32ec6(0x400c6) = CONST 
    0x32ee6: JUMPI v32ec6(0x400c6), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x40ac6]
    =================================
    0x99: v99(0x504334c2) = CONST 
    0x9e: v9e = EQ v99(0x504334c2), v34
    0x338c6: v338c6(0x40ac6) = CONST 
    0x338e6: JUMPI v338c6(0x40ac6), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x414c6]
    =================================
    0xa4: va4(0x70a08231) = CONST 
    0xa9: va9 = EQ va4(0x70a08231), v34
    0x342c6: v342c6(0x414c6) = CONST 
    0x342e6: JUMPI v342c6(0x414c6), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x41ec6]
    =================================
    0xaf: vaf(0x8da5cb5b) = CONST 
    0xb4: vb4 = EQ vaf(0x8da5cb5b), v34
    0x34cc6: v34cc6(0x41ec6) = CONST 
    0x34ce6: JUMPI v34cc6(0x41ec6), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x428c6]
    =================================
    0xba: vba(0x95d89b41) = CONST 
    0xbf: vbf = EQ vba(0x95d89b41), v34
    0x356c6: v356c6(0x428c6) = CONST 
    0x356e6: JUMPI v356c6(0x428c6), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x432c6]
    =================================
    0xc5: vc5(0x9cf568c6) = CONST 
    0xca: vca = EQ vc5(0x9cf568c6), v34
    0x360c6: v360c6(0x432c6) = CONST 
    0x360e6: JUMPI v360c6(0x432c6), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x43cc6]
    =================================
    0xd0: vd0(0xa0712d68) = CONST 
    0xd5: vd5 = EQ vd0(0xa0712d68), v34
    0x36ac6: v36ac6(0x43cc6) = CONST 
    0x36ae6: JUMPI v36ac6(0x43cc6), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x446c6]
    =================================
    0xdb: vdb(0xa9059cbb) = CONST 
    0xe0: ve0 = EQ vdb(0xa9059cbb), v34
    0x374c6: v374c6(0x446c6) = CONST 
    0x374e6: JUMPI v374c6(0x446c6), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x450c6]
    =================================
    0xe6: ve6(0xb0c39bbd) = CONST 
    0xeb: veb = EQ ve6(0xb0c39bbd), v34
    0x37ec6: v37ec6(0x450c6) = CONST 
    0x37ee6: JUMPI v37ec6(0x450c6), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x45ac6]
    =================================
    0xf1: vf1(0xb81180a3) = CONST 
    0xf6: vf6 = EQ vf1(0xb81180a3), v34
    0x388c6: v388c6(0x45ac6) = CONST 
    0x388e6: JUMPI v388c6(0x45ac6), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x464c6]
    =================================
    0xfc: vfc(0xdd62ed3e) = CONST 
    0x101: v101 = EQ vfc(0xdd62ed3e), v34
    0x392c6: v392c6(0x464c6) = CONST 
    0x392e6: JUMPI v392c6(0x464c6), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x46ec6]
    =================================
    0x107: v107(0xf2fde38b) = CONST 
    0x10c: v10c = EQ v107(0xf2fde38b), v34
    0x39cc6: v39cc6(0x46ec6) = CONST 
    0x39ce6: JUMPI v39cc6(0x46ec6), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x478c6]
    =================================
    0x112: v112(0xf435f5a7) = CONST 
    0x117: v117 = EQ v112(0xf435f5a7), v34
    0x3a6c6: v3a6c6(0x478c6) = CONST 
    0x3a6e6: JUMPI v3a6c6(0x478c6), v117

    Begin block 0x11c
    prev=[0x111], succ=[]
    =================================
    0x11d: STOP 

    Begin block 0x478c6
    prev=[0x111], succ=[]
    =================================
    0x478e6: v478e6(0x563) = CONST 
    0x47906: CALLPRIVATE v478e6(0x563)

    Begin block 0x46ec6
    prev=[0x106], succ=[]
    =================================
    0x46ee6: v46ee6(0x544) = CONST 
    0x46f06: CALLPRIVATE v46ee6(0x544)

    Begin block 0x464c6
    prev=[0xfb], succ=[]
    =================================
    0x464e6: v464e6(0x51f) = CONST 
    0x46506: CALLPRIVATE v464e6(0x51f)

    Begin block 0x45ac6
    prev=[0xf0], succ=[]
    =================================
    0x45ae6: v45ae6(0x500) = CONST 
    0x45b06: CALLPRIVATE v45ae6(0x500)

    Begin block 0x450c6
    prev=[0xe5], succ=[]
    =================================
    0x450e6: v450e6(0x4ad) = CONST 
    0x45106: CALLPRIVATE v450e6(0x4ad)

    Begin block 0x446c6
    prev=[0xda], succ=[]
    =================================
    0x446e6: v446e6(0x48b) = CONST 
    0x44706: CALLPRIVATE v446e6(0x48b)

    Begin block 0x43cc6
    prev=[0xcf], succ=[]
    =================================
    0x43ce6: v43ce6(0x475) = CONST 
    0x43d06: CALLPRIVATE v43ce6(0x475)

    Begin block 0x432c6
    prev=[0xc4], succ=[]
    =================================
    0x432e6: v432e6(0x456) = CONST 
    0x43306: CALLPRIVATE v432e6(0x456)

    Begin block 0x428c6
    prev=[0xb9], succ=[]
    =================================
    0x428e6: v428e6(0x443) = CONST 
    0x42906: CALLPRIVATE v428e6(0x443)

    Begin block 0x41ec6
    prev=[0xae], succ=[]
    =================================
    0x41ee6: v41ee6(0x414) = CONST 
    0x41f06: CALLPRIVATE v41ee6(0x414)

    Begin block 0x414c6
    prev=[0xa3], succ=[]
    =================================
    0x414e6: v414e6(0x3f5) = CONST 
    0x41506: CALLPRIVATE v414e6(0x3f5)

    Begin block 0x40ac6
    prev=[0x98], succ=[]
    =================================
    0x40ae6: v40ae6(0x362) = CONST 
    0x40b06: CALLPRIVATE v40ae6(0x362)

    Begin block 0x400c6
    prev=[0x8d], succ=[]
    =================================
    0x400e6: v400e6(0x34c) = CONST 
    0x40106: CALLPRIVATE v400e6(0x34c)

    Begin block 0x3f6c6
    prev=[0x82], succ=[]
    =================================
    0x3f6e6: v3f6e6(0x2f9) = CONST 
    0x3f706: CALLPRIVATE v3f6e6(0x2f9)

    Begin block 0x3ecc6
    prev=[0x77], succ=[]
    =================================
    0x3ece6: v3ece6(0x26a) = CONST 
    0x3ed06: CALLPRIVATE v3ece6(0x26a)

    Begin block 0x3e2c6
    prev=[0x6c], succ=[]
    =================================
    0x3e2e6: v3e2e6(0x254) = CONST 
    0x3e306: CALLPRIVATE v3e2e6(0x254)

    Begin block 0x3d8c6
    prev=[0x61], succ=[]
    =================================
    0x3d8e6: v3d8e6(0x22b) = CONST 
    0x3d906: CALLPRIVATE v3d8e6(0x22b)

    Begin block 0x3cec6
    prev=[0x56], succ=[]
    =================================
    0x3cee6: v3cee6(0x203) = CONST 
    0x3cf06: CALLPRIVATE v3cee6(0x203)

    Begin block 0x3c4c6
    prev=[0x4b], succ=[]
    =================================
    0x3c4e6: v3c4e6(0x1de) = CONST 
    0x3c506: CALLPRIVATE v3c4e6(0x1de)

    Begin block 0x3bac6
    prev=[0x40], succ=[]
    =================================
    0x3bae6: v3bae6(0x1a8) = CONST 
    0x3bb06: CALLPRIVATE v3bae6(0x1a8)

    Begin block 0x3b0c6
    prev=[0xd], succ=[]
    =================================
    0x3b0e6: v3b0e6(0x11e) = CONST 
    0x3b106: CALLPRIVATE v3b0e6(0x11e)

    Begin block 0x482c6
    prev=[0x0], succ=[]
    =================================
    0x482e6: v482e6(0x12c3c) = CONST 
    0x48306: CALLPRIVATE v482e6(0x12c3c)

}

function name()() public {
    Begin block 0x11e
    prev=[], succ=[0x125, 0x129]
    =================================
    0x11f: v11f = CALLVALUE 
    0x120: v120 = ISZERO v11f
    0x121: v121(0x129) = CONST 
    0x124: JUMPI v121(0x129), v120

    Begin block 0x125
    prev=[0x11e], succ=[]
    =================================
    0x125: v125(0x0) = CONST 
    0x128: REVERT v125(0x0), v125(0x0)

    Begin block 0x129
    prev=[0x11e], succ=[0x12c5d]
    =================================
    0x12a: v12a(0x12c5d) = CONST 
    0x12d: v12d(0x582) = CONST 
    0x130: v130_0, v130_1 = CALLPRIVATE v12d(0x582), v12a(0x12c5d)

    Begin block 0x12c5d
    prev=[0x129], succ=[0x1550x11e]
    =================================
    0x12c5e: v12c5e(0x40) = CONST 
    0x12c60: v12c60 = MLOAD v12c5e(0x40)
    0x12c61: v12c61(0x20) = CONST 
    0x12c65: MSTORE v12c60, v12c61(0x20)
    0x12c69: v12c69 = ADD v12c60, v12c61(0x20)
    0x12c6d: v12c6d = MLOAD v130_0
    0x12c6f: MSTORE v12c69, v12c6d
    0x12c70: v12c70(0x20) = CONST 
    0x12c72: v12c72 = ADD v12c70(0x20), v12c69
    0x12c76: v12c76 = MLOAD v130_0
    0x12c78: v12c78(0x20) = CONST 
    0x12c7a: v12c7a = ADD v12c78(0x20), v130_0
    0x12c7f: v12c7f(0x0) = CONST 
    0x1491a: v1491a(0x155) = CONST 
    0x1493a: JUMP v1491a(0x155)

    Begin block 0x1550x11e
    prev=[0x12c5d, 0x15e0x11e], succ=[0x16d0x11e, 0x15e0x11e]
    =================================
    0x1550x11e_0x0: v15511e_0 = PHI v12c7f(0x0), v11e168
    0x1580x11e: v11e158 = LT v15511e_0, v12c76
    0x1590x11e: v11e159 = ISZERO v11e158
    0x15a0x11e: v11e15a(0x16d) = CONST 
    0x15d0x11e: JUMPI v11e15a(0x16d), v11e159

    Begin block 0x16d0x11e
    prev=[0x1550x11e], succ=[0x19a0x11e, 0x1810x11e]
    =================================
    0x1760x11e: v11e176 = ADD v12c76, v12c72
    0x1780x11e: v11e178(0x1f) = CONST 
    0x17a0x11e: v11e17a = AND v11e178(0x1f), v12c76
    0x17c0x11e: v11e17c = ISZERO v11e17a
    0x17d0x11e: v11e17d(0x19a) = CONST 
    0x1800x11e: JUMPI v11e17d(0x19a), v11e17c

    Begin block 0x19a0x11e
    prev=[0x16d0x11e, 0x1810x11e], succ=[]
    =================================
    0x19a0x11e_0x1: v19a11e_1 = PHI v11e176, v11e197
    0x1a00x11e: v11e1a0(0x40) = CONST 
    0x1a20x11e: v11e1a2 = MLOAD v11e1a0(0x40)
    0x1a50x11e: v11e1a5 = SUB v19a11e_1, v11e1a2
    0x1a70x11e: RETURN v11e1a2, v11e1a5

    Begin block 0x1810x11e
    prev=[0x16d0x11e], succ=[0x19a0x11e]
    =================================
    0x1830x11e: v11e183 = SUB v11e176, v11e17a
    0x1850x11e: v11e185 = MLOAD v11e183
    0x1860x11e: v11e186(0x1) = CONST 
    0x1890x11e: v11e189(0x20) = CONST 
    0x18b0x11e: v11e18b = SUB v11e189(0x20), v11e17a
    0x18c0x11e: v11e18c(0x100) = CONST 
    0x18f0x11e: v11e18f = EXP v11e18c(0x100), v11e18b
    0x1900x11e: v11e190 = SUB v11e18f, v11e186(0x1)
    0x1910x11e: v11e191 = NOT v11e190
    0x1920x11e: v11e192 = AND v11e191, v11e185
    0x1940x11e: MSTORE v11e183, v11e192
    0x1950x11e: v11e195(0x20) = CONST 
    0x1970x11e: v11e197 = ADD v11e195(0x20), v11e183
    0x27ee0x11e: v11e27ee(0x19a) = CONST 
    0x280e0x11e: JUMP v11e27ee(0x19a)

    Begin block 0x15e0x11e
    prev=[0x1550x11e], succ=[0x1550x11e]
    =================================
    0x15e0x11e_0x0: v15e11e_0 = PHI v12c7f(0x0), v11e168
    0x1600x11e: v11e160 = ADD v12c7a, v15e11e_0
    0x1610x11e: v11e161 = MLOAD v11e160
    0x1640x11e: v11e164 = ADD v15e11e_0, v12c72
    0x1650x11e: MSTORE v11e164, v11e161
    0x1660x11e: v11e166(0x20) = CONST 
    0x1680x11e: v11e168 = ADD v11e166(0x20), v15e11e_0
    0x1690x11e: v11e169(0x155) = CONST 
    0x16c0x11e: JUMP v11e169(0x155)

}

function fallback()() public {
    Begin block 0x12c3c
    prev=[], succ=[]
    =================================
    0x12c3d: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x1a8
    prev=[], succ=[0x1af, 0x1b3]
    =================================
    0x1a9: v1a9 = CALLVALUE 
    0x1aa: v1aa = ISZERO v1a9
    0x1ab: v1ab(0x1b3) = CONST 
    0x1ae: JUMPI v1ab(0x1b3), v1aa

    Begin block 0x1af
    prev=[0x1a8], succ=[]
    =================================
    0x1af: v1af(0x0) = CONST 
    0x1b2: REVERT v1af(0x0), v1af(0x0)

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x620]
    =================================
    0x1b4: v1b4(0x1495a) = CONST 
    0x1b7: v1b7(0x1) = CONST 
    0x1b9: v1b9(0xa0) = CONST 
    0x1bb: v1bb(0x2) = CONST 
    0x1bd: v1bd(0x10000000000000000000000000000000000000000) = EXP v1bb(0x2), v1b9(0xa0)
    0x1be: v1be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bd(0x10000000000000000000000000000000000000000), v1b7(0x1)
    0x1bf: v1bf(0x4) = CONST 
    0x1c1: v1c1 = CALLDATALOAD v1bf(0x4)
    0x1c2: v1c2 = AND v1c1, v1be(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c3: v1c3(0x24) = CONST 
    0x1c5: v1c5 = CALLDATALOAD v1c3(0x24)
    0x1c6: v1c6(0x620) = CONST 
    0x1c9: JUMP v1c6(0x620)

    Begin block 0x620
    prev=[0x1b3], succ=[0x62a, 0x652]
    =================================
    0x621: v621(0x0) = CONST 
    0x624: v624 = ISZERO v1c5
    0x626: v626(0x652) = CONST 
    0x629: JUMPI v626(0x652), v624

    Begin block 0x62a
    prev=[0x620], succ=[0x652]
    =================================
    0x62b: v62b(0x1) = CONST 
    0x62d: v62d(0xa0) = CONST 
    0x62f: v62f(0x2) = CONST 
    0x631: v631(0x10000000000000000000000000000000000000000) = EXP v62f(0x2), v62d(0xa0)
    0x632: v632(0xffffffffffffffffffffffffffffffffffffffff) = SUB v631(0x10000000000000000000000000000000000000000), v62b(0x1)
    0x633: v633 = CALLER 
    0x635: v635 = AND v632(0xffffffffffffffffffffffffffffffffffffffff), v633
    0x636: v636(0x0) = CONST 
    0x63a: MSTORE v636(0x0), v635
    0x63b: v63b(0x6) = CONST 
    0x63d: v63d(0x20) = CONST 
    0x641: MSTORE v63d(0x20), v63b(0x6)
    0x642: v642(0x40) = CONST 
    0x646: v646 = SHA3 v636(0x0), v642(0x40)
    0x649: v649 = AND v1c2, v632(0xffffffffffffffffffffffffffffffffffffffff)
    0x64b: MSTORE v636(0x0), v649
    0x64e: MSTORE v63d(0x20), v646
    0x64f: v64f = SHA3 v636(0x0), v642(0x40)
    0x650: v650 = SLOAD v64f
    0x651: v651 = ISZERO v650
    0x45ee: v45ee(0x652) = CONST 
    0x460e: JUMP v45ee(0x652)

    Begin block 0x652
    prev=[0x620, 0x62a], succ=[0x659, 0x65d]
    =================================
    0x652_0x0: v652_0 = PHI v624, v651
    0x653: v653 = ISZERO v652_0
    0x654: v654 = ISZERO v653
    0x655: v655(0x65d) = CONST 
    0x658: JUMPI v655(0x65d), v654

    Begin block 0x659
    prev=[0x652], succ=[]
    =================================
    0x659: v659(0x0) = CONST 
    0x65c: REVERT v659(0x0), v659(0x0)

    Begin block 0x65d
    prev=[0x652], succ=[0x1495a]
    =================================
    0x65e: v65e(0x1) = CONST 
    0x660: v660(0xa0) = CONST 
    0x662: v662(0x2) = CONST 
    0x664: v664(0x10000000000000000000000000000000000000000) = EXP v662(0x2), v660(0xa0)
    0x665: v665(0xffffffffffffffffffffffffffffffffffffffff) = SUB v664(0x10000000000000000000000000000000000000000), v65e(0x1)
    0x666: v666 = CALLER 
    0x668: v668 = AND v665(0xffffffffffffffffffffffffffffffffffffffff), v666
    0x669: v669(0x0) = CONST 
    0x66d: MSTORE v669(0x0), v668
    0x66e: v66e(0x6) = CONST 
    0x670: v670(0x20) = CONST 
    0x674: MSTORE v670(0x20), v66e(0x6)
    0x675: v675(0x40) = CONST 
    0x679: v679 = SHA3 v669(0x0), v675(0x40)
    0x67c: v67c = AND v1c2, v665(0xffffffffffffffffffffffffffffffffffffffff)
    0x67f: MSTORE v669(0x0), v67c
    0x683: MSTORE v670(0x20), v679
    0x687: v687 = SHA3 v669(0x0), v675(0x40)
    0x68a: SSTORE v687, v1c5
    0x68b: v68b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x6af: v6af = MLOAD v675(0x40)
    0x6b2: MSTORE v6af, v1c5
    0x6b3: v6b3(0x20) = CONST 
    0x6b5: v6b5 = ADD v6b3(0x20), v6af
    0x6b6: v6b6(0x40) = CONST 
    0x6b8: v6b8 = MLOAD v6b6(0x40)
    0x6bb: v6bb = SUB v6b5, v6b8
    0x6bd: LOG3 v6b8, v6bb, v68b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v668, v67c
    0x6bf: v6bf(0x1) = CONST 
    0x6c5: JUMP v1b4(0x1495a)

    Begin block 0x1495a
    prev=[0x65d], succ=[]
    =================================
    0x1495b: v1495b(0x40) = CONST 
    0x1495d: v1495d = MLOAD v1495b(0x40)
    0x1495f: v1495f = ISZERO v6bf(0x1)
    0x14960: v14960 = ISZERO v1495f
    0x14962: MSTORE v1495d, v14960
    0x14963: v14963(0x20) = CONST 
    0x14965: v14965 = ADD v14963(0x20), v1495d
    0x14966: v14966(0x40) = CONST 
    0x14968: v14968 = MLOAD v14966(0x40)
    0x1496b: v1496b = SUB v14965, v14968
    0x1496d: RETURN v14968, v1496b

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
    prev=[0x1de], succ=[0x6c6]
    =================================
    0x1ea: v1ea(0x1498d) = CONST 
    0x1ed: v1ed(0x6c6) = CONST 
    0x1f0: JUMP v1ed(0x6c6)

    Begin block 0x6c6
    prev=[0x1e9], succ=[0x1498d]
    =================================
    0x6c7: v6c7(0x4) = CONST 
    0x6c9: v6c9 = SLOAD v6c7(0x4)
    0x6cb: JUMP v1ea(0x1498d)

    Begin block 0x1498d
    prev=[0x6c6], succ=[]
    =================================
    0x1498e: v1498e(0x40) = CONST 
    0x14990: v14990 = MLOAD v1498e(0x40)
    0x14993: MSTORE v14990, v6c9
    0x14994: v14994(0x20) = CONST 
    0x14996: v14996 = ADD v14994(0x20), v14990
    0x14997: v14997(0x40) = CONST 
    0x14999: v14999 = MLOAD v14997(0x40)
    0x1499c: v1499c = SUB v14996, v14999
    0x1499e: RETURN v14999, v1499c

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
    prev=[0x203], succ=[0x6cc]
    =================================
    0x20f: v20f(0x149be) = CONST 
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
    0x227: v227(0x6cc) = CONST 
    0x22a: JUMP v227(0x6cc)

    Begin block 0x6cc
    prev=[0x20e], succ=[0x6fe, 0x702]
    =================================
    0x6cd: v6cd(0x1) = CONST 
    0x6cf: v6cf(0xa0) = CONST 
    0x6d1: v6d1(0x2) = CONST 
    0x6d3: v6d3(0x10000000000000000000000000000000000000000) = EXP v6d1(0x2), v6cf(0xa0)
    0x6d4: v6d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d3(0x10000000000000000000000000000000000000000), v6cd(0x1)
    0x6d7: v6d7 = AND v21e, v6d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x6d8: v6d8(0x0) = CONST 
    0x6dc: MSTORE v6d8(0x0), v6d7
    0x6dd: v6dd(0x6) = CONST 
    0x6df: v6df(0x20) = CONST 
    0x6e3: MSTORE v6df(0x20), v6dd(0x6)
    0x6e4: v6e4(0x40) = CONST 
    0x6e8: v6e8 = SHA3 v6d8(0x0), v6e4(0x40)
    0x6e9: v6e9 = CALLER 
    0x6ec: v6ec = AND v6d4(0xffffffffffffffffffffffffffffffffffffffff), v6e9
    0x6ee: MSTORE v6d8(0x0), v6ec
    0x6f1: MSTORE v6df(0x20), v6e8
    0x6f4: v6f4 = SHA3 v6d8(0x0), v6e4(0x40)
    0x6f5: v6f5 = SLOAD v6f4
    0x6f8: v6f8 = LT v6f5, v226
    0x6f9: v6f9 = ISZERO v6f8
    0x6fa: v6fa(0x702) = CONST 
    0x6fd: JUMPI v6fa(0x702), v6f9

    Begin block 0x6fe
    prev=[0x6cc], succ=[]
    =================================
    0x6fe: v6fe(0x0) = CONST 
    0x701: REVERT v6fe(0x0), v6fe(0x0)

    Begin block 0x702
    prev=[0x6cc], succ=[0x733]
    =================================
    0x703: v703(0x1) = CONST 
    0x705: v705(0xa0) = CONST 
    0x707: v707(0x2) = CONST 
    0x709: v709(0x10000000000000000000000000000000000000000) = EXP v707(0x2), v705(0xa0)
    0x70a: v70a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v709(0x10000000000000000000000000000000000000000), v703(0x1)
    0x70d: v70d = AND v21e, v70a(0xffffffffffffffffffffffffffffffffffffffff)
    0x70e: v70e(0x0) = CONST 
    0x712: MSTORE v70e(0x0), v70d
    0x713: v713(0x6) = CONST 
    0x715: v715(0x20) = CONST 
    0x719: MSTORE v715(0x20), v713(0x6)
    0x71a: v71a(0x40) = CONST 
    0x71e: v71e = SHA3 v70e(0x0), v71a(0x40)
    0x71f: v71f = CALLER 
    0x722: v722 = AND v70a(0xffffffffffffffffffffffffffffffffffffffff), v71f
    0x724: MSTORE v70e(0x0), v722
    0x727: MSTORE v715(0x20), v71e
    0x728: v728 = SHA3 v70e(0x0), v71a(0x40)
    0x729: v729 = SLOAD v728
    0x72a: v72a(0x733) = CONST 
    0x72f: v72f(0xcb0) = CONST 
    0x732: v732_0 = CALLPRIVATE v72f(0xcb0), v226, v729, v72a(0x733)

    Begin block 0x733
    prev=[0x702], succ=[0x765]
    =================================
    0x734: v734(0x1) = CONST 
    0x736: v736(0xa0) = CONST 
    0x738: v738(0x2) = CONST 
    0x73a: v73a(0x10000000000000000000000000000000000000000) = EXP v738(0x2), v736(0xa0)
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73a(0x10000000000000000000000000000000000000000), v734(0x1)
    0x73e: v73e = AND v21e, v73b(0xffffffffffffffffffffffffffffffffffffffff)
    0x73f: v73f(0x0) = CONST 
    0x743: MSTORE v73f(0x0), v73e
    0x744: v744(0x6) = CONST 
    0x746: v746(0x20) = CONST 
    0x74a: MSTORE v746(0x20), v744(0x6)
    0x74b: v74b(0x40) = CONST 
    0x74f: v74f = SHA3 v73f(0x0), v74b(0x40)
    0x750: v750 = CALLER 
    0x753: v753 = AND v73b(0xffffffffffffffffffffffffffffffffffffffff), v750
    0x755: MSTORE v73f(0x0), v753
    0x758: MSTORE v746(0x20), v74f
    0x759: v759 = SHA3 v73f(0x0), v74b(0x40)
    0x75a: SSTORE v759, v732_0
    0x75b: v75b(0x765) = CONST 
    0x761: v761(0xcc2) = CONST 
    0x764: CALLPRIVATE v761(0xcc2), v226, v223, v21e, v75b(0x765)

    Begin block 0x765
    prev=[0x733], succ=[0x149be]
    =================================
    0x767: v767(0x1) = CONST 
    0x76e: JUMP v20f(0x149be)

    Begin block 0x149be
    prev=[0x765], succ=[]
    =================================
    0x149bf: v149bf(0x40) = CONST 
    0x149c1: v149c1 = MLOAD v149bf(0x40)
    0x149c3: v149c3 = ISZERO v767(0x1)
    0x149c4: v149c4 = ISZERO v149c3
    0x149c6: MSTORE v149c1, v149c4
    0x149c7: v149c7(0x20) = CONST 
    0x149c9: v149c9 = ADD v149c7(0x20), v149c1
    0x149ca: v149ca(0x40) = CONST 
    0x149cc: v149cc = MLOAD v149ca(0x40)
    0x149cf: v149cf = SUB v149c9, v149cc
    0x149d1: RETURN v149cc, v149cf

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
    prev=[0x22b], succ=[0x76f]
    =================================
    0x237: v237(0x23e) = CONST 
    0x23a: v23a(0x76f) = CONST 
    0x23d: JUMP v23a(0x76f)

    Begin block 0x76f
    prev=[0x236], succ=[0x23e]
    =================================
    0x770: v770(0x3) = CONST 
    0x772: v772 = SLOAD v770(0x3)
    0x773: v773(0xff) = CONST 
    0x775: v775 = AND v773(0xff), v772
    0x777: JUMP v237(0x23e)

    Begin block 0x23e
    prev=[0x76f], succ=[]
    =================================
    0x23f: v23f(0x40) = CONST 
    0x241: v241 = MLOAD v23f(0x40)
    0x242: v242(0xff) = CONST 
    0x246: v246 = AND v775, v242(0xff)
    0x248: MSTORE v241, v246
    0x249: v249(0x20) = CONST 
    0x24b: v24b = ADD v249(0x20), v241
    0x24c: v24c(0x40) = CONST 
    0x24e: v24e = MLOAD v24c(0x40)
    0x251: v251 = SUB v24b, v24e
    0x253: RETURN v24e, v251

}

function withdrawEther(uint256)() public {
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
    prev=[0x254], succ=[0x149f1]
    =================================
    0x260: v260(0x149f1) = CONST 
    0x263: v263(0x4) = CONST 
    0x265: v265 = CALLDATALOAD v263(0x4)
    0x266: v266(0x778) = CONST 
    0x269: CALLPRIVATE v266(0x778), v265, v260(0x149f1)

    Begin block 0x149f1
    prev=[0x25f], succ=[]
    =================================
    0x149f2: STOP 

}

function setLock(address[],uint256[])() public {
    Begin block 0x26a
    prev=[], succ=[0x271, 0x275]
    =================================
    0x26b: v26b = CALLVALUE 
    0x26c: v26c = ISZERO v26b
    0x26d: v26d(0x275) = CONST 
    0x270: JUMPI v26d(0x275), v26c

    Begin block 0x271
    prev=[0x26a], succ=[]
    =================================
    0x271: v271(0x0) = CONST 
    0x274: REVERT v271(0x0), v271(0x0)

    Begin block 0x275
    prev=[0x26a], succ=[0x14a12]
    =================================
    0x276: v276(0x14a12) = CONST 
    0x279: v279(0x4) = CONST 
    0x27b: v27b(0x24) = CONST 
    0x27e: v27e = CALLDATALOAD v279(0x4)
    0x281: v281 = ADD v27e, v27b(0x24)
    0x284: v284 = ADD v279(0x4), v27e
    0x285: v285 = CALLDATALOAD v284
    0x287: v287(0x20) = CONST 
    0x28b: v28b = MUL v287(0x20), v285
    0x28c: v28c = ADD v28b, v287(0x20)
    0x28d: v28d(0x40) = CONST 
    0x28f: v28f = MLOAD v28d(0x40)
    0x292: v292 = ADD v28f, v28c
    0x293: v293(0x40) = CONST 
    0x295: MSTORE v293(0x40), v292
    0x29d: MSTORE v28f, v285
    0x29e: v29e(0x20) = CONST 
    0x2a0: v2a0 = ADD v29e(0x20), v28f
    0x2a3: v2a3(0x20) = CONST 
    0x2a5: v2a5 = MUL v2a3(0x20), v285
    0x2a9: CALLDATACOPY v2a0, v281, v2a5
    0x2ab: v2ab = ADD v2a0, v2a5
    0x2b6: v2b6 = CALLDATALOAD v27b(0x24)
    0x2b8: v2b8(0x20) = CONST 
    0x2ba: v2ba(0x44) = ADD v2b8(0x20), v27b(0x24)
    0x2bd: v2bd = ADD v279(0x4), v2b6
    0x2bf: v2bf = CALLDATALOAD v2bd
    0x2c1: v2c1(0x20) = CONST 
    0x2c3: v2c3 = ADD v2c1(0x20), v2bd
    0x2c7: v2c7(0x20) = CONST 
    0x2c9: v2c9 = MUL v2c7(0x20), v2bf
    0x2ca: v2ca(0x20) = CONST 
    0x2cc: v2cc = ADD v2ca(0x20), v2c9
    0x2cd: v2cd(0x40) = CONST 
    0x2cf: v2cf = MLOAD v2cd(0x40)
    0x2d2: v2d2 = ADD v2cf, v2cc
    0x2d3: v2d3(0x40) = CONST 
    0x2d5: MSTORE v2d3(0x40), v2d2
    0x2dd: MSTORE v2cf, v2bf
    0x2de: v2de(0x20) = CONST 
    0x2e0: v2e0 = ADD v2de(0x20), v2cf
    0x2e3: v2e3(0x20) = CONST 
    0x2e5: v2e5 = MUL v2e3(0x20), v2bf
    0x2e9: CALLDATACOPY v2e0, v2c3, v2e5
    0x2ee: v2ee(0x7c9) = CONST 
    0x2f8: CALLPRIVATE v2ee(0x7c9), v2cf, v28f, v276(0x14a12)

    Begin block 0x14a12
    prev=[0x275], succ=[]
    =================================
    0x14a13: STOP 

}

function setFreezeOut(address[],bool)() public {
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
    prev=[0x2f9], succ=[0x857]
    =================================
    0x305: v305(0x14a33) = CONST 
    0x308: v308(0x4) = CONST 
    0x30a: v30a(0x24) = CONST 
    0x30d: v30d = CALLDATALOAD v308(0x4)
    0x310: v310 = ADD v30d, v30a(0x24)
    0x313: v313 = ADD v308(0x4), v30d
    0x314: v314 = CALLDATALOAD v313
    0x316: v316(0x20) = CONST 
    0x31a: v31a = MUL v316(0x20), v314
    0x31b: v31b = ADD v31a, v316(0x20)
    0x31c: v31c(0x40) = CONST 
    0x31e: v31e = MLOAD v31c(0x40)
    0x321: v321 = ADD v31e, v31b
    0x322: v322(0x40) = CONST 
    0x324: MSTORE v322(0x40), v321
    0x32c: MSTORE v31e, v314
    0x32d: v32d(0x20) = CONST 
    0x32f: v32f = ADD v32d(0x20), v31e
    0x332: v332(0x20) = CONST 
    0x334: v334 = MUL v332(0x20), v314
    0x338: CALLDATACOPY v32f, v310, v334
    0x341: v341 = CALLDATALOAD v30a(0x24)
    0x342: v342 = ISZERO v341
    0x343: v343 = ISZERO v342
    0x346: v346(0x857) = CONST 
    0x34b: JUMP v346(0x857)

    Begin block 0x857
    prev=[0x304], succ=[0x86f, 0x873]
    =================================
    0x858: v858(0x0) = CONST 
    0x85b: v85b = SLOAD v858(0x0)
    0x85c: v85c = CALLER 
    0x85d: v85d(0x1) = CONST 
    0x85f: v85f(0xa0) = CONST 
    0x861: v861(0x2) = CONST 
    0x863: v863(0x10000000000000000000000000000000000000000) = EXP v861(0x2), v85f(0xa0)
    0x864: v864(0xffffffffffffffffffffffffffffffffffffffff) = SUB v863(0x10000000000000000000000000000000000000000), v85d(0x1)
    0x867: v867 = AND v864(0xffffffffffffffffffffffffffffffffffffffff), v85c
    0x869: v869 = AND v85b, v864(0xffffffffffffffffffffffffffffffffffffffff)
    0x86a: v86a = EQ v869, v867
    0x86b: v86b(0x873) = CONST 
    0x86e: JUMPI v86b(0x873), v86a

    Begin block 0x86f
    prev=[0x857], succ=[]
    =================================
    0x86f: v86f(0x0) = CONST 
    0x872: REVERT v86f(0x0), v86f(0x0)

    Begin block 0x873
    prev=[0x857], succ=[0x877]
    =================================
    0x875: v875(0x0) = CONST 
    0x59ee: v59ee(0x877) = CONST 
    0x5a0e: JUMP v59ee(0x877)

    Begin block 0x877
    prev=[0x873, 0x891], succ=[0x881, 0x8cb]
    =================================
    0x877_0x0: v877_0 = PHI v875(0x0), v8c6
    0x879: v879 = MLOAD v31e
    0x87b: v87b = LT v877_0, v879
    0x87c: v87c = ISZERO v87b
    0x87d: v87d(0x8cb) = CONST 
    0x880: JUMPI v87d(0x8cb), v87c

    Begin block 0x881
    prev=[0x877], succ=[0x890, 0x891]
    =================================
    0x881_0x0: v881_0 = PHI v875(0x0), v8c6
    0x882: v882(0x9) = CONST 
    0x884: v884(0x0) = CONST 
    0x889: v889 = MLOAD v31e
    0x88b: v88b = LT v881_0, v889
    0x88c: v88c(0x891) = CONST 
    0x88f: JUMPI v88c(0x891), v88b

    Begin block 0x890
    prev=[0x881], succ=[]
    =================================
    0x890: THROW 

    Begin block 0x891
    prev=[0x881], succ=[0x877]
    =================================
    0x891_0x0: v891_0 = PHI v875(0x0), v8c6
    0x891_0x5: v891_5 = PHI v875(0x0), v8c6
    0x893: v893(0x20) = CONST 
    0x895: v895 = ADD v893(0x20), v31e
    0x897: v897(0x20) = CONST 
    0x899: v899 = MUL v897(0x20), v891_0
    0x89a: v89a = ADD v899, v895
    0x89b: v89b = MLOAD v89a
    0x89c: v89c(0x1) = CONST 
    0x89e: v89e(0xa0) = CONST 
    0x8a0: v8a0(0x2) = CONST 
    0x8a2: v8a2(0x10000000000000000000000000000000000000000) = EXP v8a0(0x2), v89e(0xa0)
    0x8a3: v8a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a2(0x10000000000000000000000000000000000000000), v89c(0x1)
    0x8a4: v8a4 = AND v8a3(0xffffffffffffffffffffffffffffffffffffffff), v89b
    0x8a6: MSTORE v884(0x0), v8a4
    0x8a7: v8a7(0x20) = CONST 
    0x8aa: v8aa = ADD v884(0x0), v8a7(0x20)
    0x8ae: MSTORE v8aa, v882(0x9)
    0x8af: v8af(0x40) = CONST 
    0x8b1: v8b1 = ADD v8af(0x40), v884(0x0)
    0x8b2: v8b2(0x0) = CONST 
    0x8b4: v8b4 = SHA3 v8b2(0x0), v8b1
    0x8b6: v8b6 = SLOAD v8b4
    0x8b7: v8b7(0xff) = CONST 
    0x8b9: v8b9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8b7(0xff)
    0x8ba: v8ba = AND v8b9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8b6
    0x8bc: v8bc = ISZERO v343
    0x8bd: v8bd = ISZERO v8bc
    0x8c1: v8c1 = OR v8bd, v8ba
    0x8c3: SSTORE v8b4, v8c1
    0x8c4: v8c4(0x1) = CONST 
    0x8c6: v8c6 = ADD v8c4(0x1), v891_5
    0x8c7: v8c7(0x877) = CONST 
    0x8ca: JUMP v8c7(0x877)

    Begin block 0x8cb
    prev=[0x877], succ=[0x8e1]
    =================================
    0x8cd: v8cd(0x40) = CONST 
    0x8cf: v8cf = MLOAD v8cd(0x40)
    0x8d3: v8d3 = MLOAD v31e
    0x8d5: v8d5(0x20) = CONST 
    0x8d7: v8d7 = ADD v8d5(0x20), v31e
    0x8d9: v8d9(0x20) = CONST 
    0x8db: v8db = MUL v8d9(0x20), v8d3
    0x8df: v8df(0x0) = CONST 
    0x63ee: v63ee(0x8e1) = CONST 
    0x640e: JUMP v63ee(0x8e1)

    Begin block 0x8e1
    prev=[0x8cb, 0x8ea], succ=[0x8ea, 0x8f9]
    =================================
    0x8e1_0x0: v8e1_0 = PHI v8df(0x0), v8f4
    0x8e4: v8e4 = LT v8e1_0, v8db
    0x8e5: v8e5 = ISZERO v8e4
    0x8e6: v8e6(0x8f9) = CONST 
    0x8e9: JUMPI v8e6(0x8f9), v8e5

    Begin block 0x8ea
    prev=[0x8e1], succ=[0x8e1]
    =================================
    0x8ea_0x0: v8ea_0 = PHI v8df(0x0), v8f4
    0x8ec: v8ec = ADD v8d7, v8ea_0
    0x8ed: v8ed = MLOAD v8ec
    0x8f0: v8f0 = ADD v8ea_0, v8cf
    0x8f1: MSTORE v8f0, v8ed
    0x8f2: v8f2(0x20) = CONST 
    0x8f4: v8f4 = ADD v8f2(0x20), v8ea_0
    0x8f5: v8f5(0x8e1) = CONST 
    0x8f8: JUMP v8f5(0x8e1)

    Begin block 0x8f9
    prev=[0x8e1], succ=[0x14a33]
    =================================
    0x900: v900 = ADD v8db, v8cf
    0x904: v904(0x40) = CONST 
    0x906: v906 = MLOAD v904(0x40)
    0x909: v909 = SUB v900, v906
    0x90b: v90b = SHA3 v906, v909
    0x90c: v90c(0x43654ecda0d123d59e6228d89cb8c1d65fe882ffb98133e49887736fcbbaed85) = CONST 
    0x92e: v92e(0x40) = CONST 
    0x930: v930 = MLOAD v92e(0x40)
    0x932: v932 = ISZERO v343
    0x933: v933 = ISZERO v932
    0x935: MSTORE v930, v933
    0x936: v936(0x20) = CONST 
    0x938: v938 = ADD v936(0x20), v930
    0x939: v939(0x40) = CONST 
    0x93b: v93b = MLOAD v939(0x40)
    0x93e: v93e = SUB v938, v93b
    0x940: LOG2 v93b, v93e, v90c(0x43654ecda0d123d59e6228d89cb8c1d65fe882ffb98133e49887736fcbbaed85), v90b
    0x944: JUMP v305(0x14a33)

    Begin block 0x14a33
    prev=[0x8f9], succ=[]
    =================================
    0x14a34: STOP 

}

function burn(uint256)() public {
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
    prev=[0x34c], succ=[0x945]
    =================================
    0x358: v358(0x14a54) = CONST 
    0x35b: v35b(0x4) = CONST 
    0x35d: v35d = CALLDATALOAD v35b(0x4)
    0x35e: v35e(0x945) = CONST 
    0x361: JUMP v35e(0x945)

    Begin block 0x945
    prev=[0x357], succ=[0x968]
    =================================
    0x946: v946(0x1) = CONST 
    0x948: v948(0xa0) = CONST 
    0x94a: v94a(0x2) = CONST 
    0x94c: v94c(0x10000000000000000000000000000000000000000) = EXP v94a(0x2), v948(0xa0)
    0x94d: v94d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94c(0x10000000000000000000000000000000000000000), v946(0x1)
    0x94e: v94e = CALLER 
    0x94f: v94f = AND v94e, v94d(0xffffffffffffffffffffffffffffffffffffffff)
    0x950: v950(0x0) = CONST 
    0x954: MSTORE v950(0x0), v94f
    0x955: v955(0x5) = CONST 
    0x957: v957(0x20) = CONST 
    0x959: MSTORE v957(0x20), v955(0x5)
    0x95a: v95a(0x40) = CONST 
    0x95d: v95d = SHA3 v950(0x0), v95a(0x40)
    0x95e: v95e = SLOAD v95d
    0x95f: v95f(0x968) = CONST 
    0x964: v964(0xcb0) = CONST 
    0x967: v967_0 = CALLPRIVATE v964(0xcb0), v35d, v95e, v95f(0x968)

    Begin block 0x968
    prev=[0x945], succ=[0x98e]
    =================================
    0x969: v969(0x1) = CONST 
    0x96b: v96b(0xa0) = CONST 
    0x96d: v96d(0x2) = CONST 
    0x96f: v96f(0x10000000000000000000000000000000000000000) = EXP v96d(0x2), v96b(0xa0)
    0x970: v970(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96f(0x10000000000000000000000000000000000000000), v969(0x1)
    0x971: v971 = CALLER 
    0x972: v972 = AND v971, v970(0xffffffffffffffffffffffffffffffffffffffff)
    0x973: v973(0x0) = CONST 
    0x977: MSTORE v973(0x0), v972
    0x978: v978(0x5) = CONST 
    0x97a: v97a(0x20) = CONST 
    0x97c: MSTORE v97a(0x20), v978(0x5)
    0x97d: v97d(0x40) = CONST 
    0x980: v980 = SHA3 v973(0x0), v97d(0x40)
    0x981: SSTORE v980, v967_0
    0x982: v982(0x4) = CONST 
    0x984: v984 = SLOAD v982(0x4)
    0x985: v985(0x98e) = CONST 
    0x98a: v98a(0xcb0) = CONST 
    0x98d: v98d_0 = CALLPRIVATE v98a(0xcb0), v35d, v984, v985(0x98e)

    Begin block 0x98e
    prev=[0x968], succ=[0x14a54]
    =================================
    0x98f: v98f(0x4) = CONST 
    0x991: SSTORE v98f(0x4), v98d_0
    0x992: v992(0x1) = CONST 
    0x994: v994(0xa0) = CONST 
    0x996: v996(0x2) = CONST 
    0x998: v998(0x10000000000000000000000000000000000000000) = EXP v996(0x2), v994(0xa0)
    0x999: v999(0xffffffffffffffffffffffffffffffffffffffff) = SUB v998(0x10000000000000000000000000000000000000000), v992(0x1)
    0x99a: v99a = CALLER 
    0x99b: v99b = AND v99a, v999(0xffffffffffffffffffffffffffffffffffffffff)
    0x99c: v99c(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x9be: v9be(0x40) = CONST 
    0x9c0: v9c0 = MLOAD v9be(0x40)
    0x9c3: MSTORE v9c0, v35d
    0x9c4: v9c4(0x20) = CONST 
    0x9c6: v9c6 = ADD v9c4(0x20), v9c0
    0x9c7: v9c7(0x40) = CONST 
    0x9c9: v9c9 = MLOAD v9c7(0x40)
    0x9cc: v9cc = SUB v9c6, v9c9
    0x9ce: LOG2 v9c9, v9cc, v99c(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v99b
    0x9d0: JUMP v358(0x14a54)

    Begin block 0x14a54
    prev=[0x98e], succ=[]
    =================================
    0x14a55: STOP 

}

function setNameSymbol(string,string)() public {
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
    prev=[0x362], succ=[0x14a75]
    =================================
    0x36e: v36e(0x14a75) = CONST 
    0x371: v371(0x4) = CONST 
    0x373: v373(0x24) = CONST 
    0x376: v376 = CALLDATALOAD v371(0x4)
    0x379: v379 = ADD v376, v373(0x24)
    0x37c: v37c = ADD v371(0x4), v376
    0x37d: v37d = CALLDATALOAD v37c
    0x37f: v37f(0x20) = CONST 
    0x381: v381(0x1f) = CONST 
    0x384: v384 = ADD v37d, v381(0x1f)
    0x387: v387 = DIV v384, v37f(0x20)
    0x389: v389 = MUL v37f(0x20), v387
    0x38a: v38a = ADD v389, v37f(0x20)
    0x38b: v38b(0x40) = CONST 
    0x38d: v38d = MLOAD v38b(0x40)
    0x390: v390 = ADD v38d, v38a
    0x391: v391(0x40) = CONST 
    0x393: MSTORE v391(0x40), v390
    0x396: MSTORE v38d, v37d
    0x39a: v39a(0x20) = CONST 
    0x39d: v39d = ADD v38d, v39a(0x20)
    0x3a3: CALLDATACOPY v39d, v379, v37d
    0x3a5: v3a5 = ADD v39d, v37d
    0x3b0: v3b0 = CALLDATALOAD v373(0x24)
    0x3b2: v3b2(0x20) = CONST 
    0x3b4: v3b4(0x44) = ADD v3b2(0x20), v373(0x24)
    0x3b7: v3b7 = ADD v371(0x4), v3b0
    0x3b9: v3b9 = CALLDATALOAD v3b7
    0x3bb: v3bb(0x20) = CONST 
    0x3bd: v3bd = ADD v3bb(0x20), v3b7
    0x3c1: v3c1(0x1f) = CONST 
    0x3c3: v3c3 = ADD v3c1(0x1f), v3b9
    0x3c4: v3c4(0x20) = CONST 
    0x3c8: v3c8 = DIV v3c3, v3c4(0x20)
    0x3c9: v3c9 = MUL v3c8, v3c4(0x20)
    0x3ca: v3ca(0x20) = CONST 
    0x3cc: v3cc = ADD v3ca(0x20), v3c9
    0x3cd: v3cd(0x40) = CONST 
    0x3cf: v3cf = MLOAD v3cd(0x40)
    0x3d2: v3d2 = ADD v3cf, v3cc
    0x3d3: v3d3(0x40) = CONST 
    0x3d5: MSTORE v3d3(0x40), v3d2
    0x3d8: MSTORE v3cf, v3b9
    0x3dc: v3dc(0x20) = CONST 
    0x3df: v3df = ADD v3cf, v3dc(0x20)
    0x3e5: CALLDATACOPY v3df, v3bd, v3b9
    0x3ea: v3ea(0x9d1) = CONST 
    0x3f4: CALLPRIVATE v3ea(0x9d1), v3cf, v38d, v36e(0x14a75)

    Begin block 0x14a75
    prev=[0x36d], succ=[]
    =================================
    0x14a76: STOP 

}

function balanceOf(address)() public {
    Begin block 0x3f5
    prev=[], succ=[0x3fc, 0x400]
    =================================
    0x3f6: v3f6 = CALLVALUE 
    0x3f7: v3f7 = ISZERO v3f6
    0x3f8: v3f8(0x400) = CONST 
    0x3fb: JUMPI v3f8(0x400), v3f7

    Begin block 0x3fc
    prev=[0x3f5], succ=[]
    =================================
    0x3fc: v3fc(0x0) = CONST 
    0x3ff: REVERT v3fc(0x0), v3fc(0x0)

    Begin block 0x400
    prev=[0x3f5], succ=[0xa13]
    =================================
    0x401: v401(0x14a96) = CONST 
    0x404: v404(0x1) = CONST 
    0x406: v406(0xa0) = CONST 
    0x408: v408(0x2) = CONST 
    0x40a: v40a(0x10000000000000000000000000000000000000000) = EXP v408(0x2), v406(0xa0)
    0x40b: v40b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40a(0x10000000000000000000000000000000000000000), v404(0x1)
    0x40c: v40c(0x4) = CONST 
    0x40e: v40e = CALLDATALOAD v40c(0x4)
    0x40f: v40f = AND v40e, v40b(0xffffffffffffffffffffffffffffffffffffffff)
    0x410: v410(0xa13) = CONST 
    0x413: JUMP v410(0xa13)

    Begin block 0xa13
    prev=[0x400], succ=[0x14a96]
    =================================
    0xa14: va14(0x5) = CONST 
    0xa16: va16(0x20) = CONST 
    0xa18: MSTORE va16(0x20), va14(0x5)
    0xa19: va19(0x0) = CONST 
    0xa1d: MSTORE va19(0x0), v40f
    0xa1e: va1e(0x40) = CONST 
    0xa21: va21 = SHA3 va19(0x0), va1e(0x40)
    0xa22: va22 = SLOAD va21
    0xa24: JUMP v401(0x14a96)

    Begin block 0x14a96
    prev=[0xa13], succ=[]
    =================================
    0x14a97: v14a97(0x40) = CONST 
    0x14a99: v14a99 = MLOAD v14a97(0x40)
    0x14a9c: MSTORE v14a99, va22
    0x14a9d: v14a9d(0x20) = CONST 
    0x14a9f: v14a9f = ADD v14a9d(0x20), v14a99
    0x14aa0: v14aa0(0x40) = CONST 
    0x14aa2: v14aa2 = MLOAD v14aa0(0x40)
    0x14aa5: v14aa5 = SUB v14a9f, v14aa2
    0x14aa7: RETURN v14aa2, v14aa5

}

function owner()() public {
    Begin block 0x414
    prev=[], succ=[0x41b, 0x41f]
    =================================
    0x415: v415 = CALLVALUE 
    0x416: v416 = ISZERO v415
    0x417: v417(0x41f) = CONST 
    0x41a: JUMPI v417(0x41f), v416

    Begin block 0x41b
    prev=[0x414], succ=[]
    =================================
    0x41b: v41b(0x0) = CONST 
    0x41e: REVERT v41b(0x0), v41b(0x0)

    Begin block 0x41f
    prev=[0x414], succ=[0xa25]
    =================================
    0x420: v420(0x427) = CONST 
    0x423: v423(0xa25) = CONST 
    0x426: JUMP v423(0xa25)

    Begin block 0xa25
    prev=[0x41f], succ=[0x427]
    =================================
    0xa26: va26(0x0) = CONST 
    0xa28: va28 = SLOAD va26(0x0)
    0xa29: va29(0x1) = CONST 
    0xa2b: va2b(0xa0) = CONST 
    0xa2d: va2d(0x2) = CONST 
    0xa2f: va2f(0x10000000000000000000000000000000000000000) = EXP va2d(0x2), va2b(0xa0)
    0xa30: va30(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2f(0x10000000000000000000000000000000000000000), va29(0x1)
    0xa31: va31 = AND va30(0xffffffffffffffffffffffffffffffffffffffff), va28
    0xa33: JUMP v420(0x427)

    Begin block 0x427
    prev=[0xa25], succ=[]
    =================================
    0x428: v428(0x40) = CONST 
    0x42a: v42a = MLOAD v428(0x40)
    0x42b: v42b(0x1) = CONST 
    0x42d: v42d(0xa0) = CONST 
    0x42f: v42f(0x2) = CONST 
    0x431: v431(0x10000000000000000000000000000000000000000) = EXP v42f(0x2), v42d(0xa0)
    0x432: v432(0xffffffffffffffffffffffffffffffffffffffff) = SUB v431(0x10000000000000000000000000000000000000000), v42b(0x1)
    0x435: v435 = AND va31, v432(0xffffffffffffffffffffffffffffffffffffffff)
    0x437: MSTORE v42a, v435
    0x438: v438(0x20) = CONST 
    0x43a: v43a = ADD v438(0x20), v42a
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x440: v440 = SUB v43a, v43d
    0x442: RETURN v43d, v440

}

function symbol()() public {
    Begin block 0x443
    prev=[], succ=[0x44a, 0x44e]
    =================================
    0x444: v444 = CALLVALUE 
    0x445: v445 = ISZERO v444
    0x446: v446(0x44e) = CONST 
    0x449: JUMPI v446(0x44e), v445

    Begin block 0x44a
    prev=[0x443], succ=[]
    =================================
    0x44a: v44a(0x0) = CONST 
    0x44d: REVERT v44a(0x0), v44a(0x0)

    Begin block 0x44e
    prev=[0x443], succ=[0x14ac7]
    =================================
    0x44f: v44f(0x14ac7) = CONST 
    0x452: v452(0xa34) = CONST 
    0x455: v455_0, v455_1 = CALLPRIVATE v452(0xa34), v44f(0x14ac7)

    Begin block 0x14ac7
    prev=[0x44e], succ=[0x1550x443]
    =================================
    0x14ac8: v14ac8(0x40) = CONST 
    0x14aca: v14aca = MLOAD v14ac8(0x40)
    0x14acb: v14acb(0x20) = CONST 
    0x14acf: MSTORE v14aca, v14acb(0x20)
    0x14ad3: v14ad3 = ADD v14aca, v14acb(0x20)
    0x14ad7: v14ad7 = MLOAD v455_0
    0x14ad9: MSTORE v14ad3, v14ad7
    0x14ada: v14ada(0x20) = CONST 
    0x14adc: v14adc = ADD v14ada(0x20), v14ad3
    0x14ae0: v14ae0 = MLOAD v455_0
    0x14ae2: v14ae2(0x20) = CONST 
    0x14ae4: v14ae4 = ADD v14ae2(0x20), v455_0
    0x14ae9: v14ae9(0x0) = CONST 
    0x16784: v16784(0x155) = CONST 
    0x167a4: JUMP v16784(0x155)

    Begin block 0x1550x443
    prev=[0x14ac7, 0x15e0x443], succ=[0x15e0x443, 0x16d0x443]
    =================================
    0x1550x443_0x0: v155443_0 = PHI v14ae9(0x0), v443168
    0x1580x443: v443158 = LT v155443_0, v14ae0
    0x1590x443: v443159 = ISZERO v443158
    0x15a0x443: v44315a(0x16d) = CONST 
    0x15d0x443: JUMPI v44315a(0x16d), v443159

    Begin block 0x15e0x443
    prev=[0x1550x443], succ=[0x1550x443]
    =================================
    0x15e0x443_0x0: v15e443_0 = PHI v14ae9(0x0), v443168
    0x1600x443: v443160 = ADD v14ae4, v15e443_0
    0x1610x443: v443161 = MLOAD v443160
    0x1640x443: v443164 = ADD v15e443_0, v14adc
    0x1650x443: MSTORE v443164, v443161
    0x1660x443: v443166(0x20) = CONST 
    0x1680x443: v443168 = ADD v443166(0x20), v15e443_0
    0x1690x443: v443169(0x155) = CONST 
    0x16c0x443: JUMP v443169(0x155)

    Begin block 0x16d0x443
    prev=[0x1550x443], succ=[0x1810x443, 0x19a0x443]
    =================================
    0x1760x443: v443176 = ADD v14ae0, v14adc
    0x1780x443: v443178(0x1f) = CONST 
    0x17a0x443: v44317a = AND v443178(0x1f), v14ae0
    0x17c0x443: v44317c = ISZERO v44317a
    0x17d0x443: v44317d(0x19a) = CONST 
    0x1800x443: JUMPI v44317d(0x19a), v44317c

    Begin block 0x1810x443
    prev=[0x16d0x443], succ=[0x19a0x443]
    =================================
    0x1830x443: v443183 = SUB v443176, v44317a
    0x1850x443: v443185 = MLOAD v443183
    0x1860x443: v443186(0x1) = CONST 
    0x1890x443: v443189(0x20) = CONST 
    0x18b0x443: v44318b = SUB v443189(0x20), v44317a
    0x18c0x443: v44318c(0x100) = CONST 
    0x18f0x443: v44318f = EXP v44318c(0x100), v44318b
    0x1900x443: v443190 = SUB v44318f, v443186(0x1)
    0x1910x443: v443191 = NOT v443190
    0x1920x443: v443192 = AND v443191, v443185
    0x1940x443: MSTORE v443183, v443192
    0x1950x443: v443195(0x20) = CONST 
    0x1970x443: v443197 = ADD v443195(0x20), v443183
    0x27ee0x443: v44327ee(0x19a) = CONST 
    0x280e0x443: JUMP v44327ee(0x19a)

    Begin block 0x19a0x443
    prev=[0x16d0x443, 0x1810x443], succ=[]
    =================================
    0x19a0x443_0x1: v19a443_1 = PHI v443197, v443176
    0x1a00x443: v4431a0(0x40) = CONST 
    0x1a20x443: v4431a2 = MLOAD v4431a0(0x40)
    0x1a50x443: v4431a5 = SUB v19a443_1, v4431a2
    0x1a70x443: RETURN v4431a2, v4431a5

}

function freezeIn(address)() public {
    Begin block 0x456
    prev=[], succ=[0x45d, 0x461]
    =================================
    0x457: v457 = CALLVALUE 
    0x458: v458 = ISZERO v457
    0x459: v459(0x461) = CONST 
    0x45c: JUMPI v459(0x461), v458

    Begin block 0x45d
    prev=[0x456], succ=[]
    =================================
    0x45d: v45d(0x0) = CONST 
    0x460: REVERT v45d(0x0), v45d(0x0)

    Begin block 0x461
    prev=[0x456], succ=[0xa9f]
    =================================
    0x462: v462(0x167c4) = CONST 
    0x465: v465(0x1) = CONST 
    0x467: v467(0xa0) = CONST 
    0x469: v469(0x2) = CONST 
    0x46b: v46b(0x10000000000000000000000000000000000000000) = EXP v469(0x2), v467(0xa0)
    0x46c: v46c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46b(0x10000000000000000000000000000000000000000), v465(0x1)
    0x46d: v46d(0x4) = CONST 
    0x46f: v46f = CALLDATALOAD v46d(0x4)
    0x470: v470 = AND v46f, v46c(0xffffffffffffffffffffffffffffffffffffffff)
    0x471: v471(0xa9f) = CONST 
    0x474: JUMP v471(0xa9f)

    Begin block 0xa9f
    prev=[0x461], succ=[0x167c4]
    =================================
    0xaa0: vaa0(0x8) = CONST 
    0xaa2: vaa2(0x20) = CONST 
    0xaa4: MSTORE vaa2(0x20), vaa0(0x8)
    0xaa5: vaa5(0x0) = CONST 
    0xaa9: MSTORE vaa5(0x0), v470
    0xaaa: vaaa(0x40) = CONST 
    0xaad: vaad = SHA3 vaa5(0x0), vaaa(0x40)
    0xaae: vaae = SLOAD vaad
    0xaaf: vaaf(0xff) = CONST 
    0xab1: vab1 = AND vaaf(0xff), vaae
    0xab3: JUMP v462(0x167c4)

    Begin block 0x167c4
    prev=[0xa9f], succ=[]
    =================================
    0x167c5: v167c5(0x40) = CONST 
    0x167c7: v167c7 = MLOAD v167c5(0x40)
    0x167c9: v167c9 = ISZERO vab1
    0x167ca: v167ca = ISZERO v167c9
    0x167cc: MSTORE v167c7, v167ca
    0x167cd: v167cd(0x20) = CONST 
    0x167cf: v167cf = ADD v167cd(0x20), v167c7
    0x167d0: v167d0(0x40) = CONST 
    0x167d2: v167d2 = MLOAD v167d0(0x40)
    0x167d5: v167d5 = SUB v167cf, v167d2
    0x167d7: RETURN v167d2, v167d5

}

function mint(uint256)() public {
    Begin block 0x475
    prev=[], succ=[0x47c, 0x480]
    =================================
    0x476: v476 = CALLVALUE 
    0x477: v477 = ISZERO v476
    0x478: v478(0x480) = CONST 
    0x47b: JUMPI v478(0x480), v477

    Begin block 0x47c
    prev=[0x475], succ=[]
    =================================
    0x47c: v47c(0x0) = CONST 
    0x47f: REVERT v47c(0x0), v47c(0x0)

    Begin block 0x480
    prev=[0x475], succ=[0xab4]
    =================================
    0x481: v481(0x167f7) = CONST 
    0x484: v484(0x4) = CONST 
    0x486: v486 = CALLDATALOAD v484(0x4)
    0x487: v487(0xab4) = CONST 
    0x48a: JUMP v487(0xab4)

    Begin block 0xab4
    prev=[0x480], succ=[0xacb, 0xacf]
    =================================
    0xab5: vab5(0x0) = CONST 
    0xab7: vab7 = SLOAD vab5(0x0)
    0xab8: vab8 = CALLER 
    0xab9: vab9(0x1) = CONST 
    0xabb: vabb(0xa0) = CONST 
    0xabd: vabd(0x2) = CONST 
    0xabf: vabf(0x10000000000000000000000000000000000000000) = EXP vabd(0x2), vabb(0xa0)
    0xac0: vac0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vabf(0x10000000000000000000000000000000000000000), vab9(0x1)
    0xac3: vac3 = AND vac0(0xffffffffffffffffffffffffffffffffffffffff), vab8
    0xac5: vac5 = AND vab7, vac0(0xffffffffffffffffffffffffffffffffffffffff)
    0xac6: vac6 = EQ vac5, vac3
    0xac7: vac7(0xacf) = CONST 
    0xaca: JUMPI vac7(0xacf), vac6

    Begin block 0xacb
    prev=[0xab4], succ=[]
    =================================
    0xacb: vacb(0x0) = CONST 
    0xace: REVERT vacb(0x0), vacb(0x0)

    Begin block 0xacf
    prev=[0xab4], succ=[0xaf2]
    =================================
    0xad0: vad0(0x0) = CONST 
    0xad3: vad3 = SLOAD vad0(0x0)
    0xad4: vad4(0x1) = CONST 
    0xad6: vad6(0xa0) = CONST 
    0xad8: vad8(0x2) = CONST 
    0xada: vada(0x10000000000000000000000000000000000000000) = EXP vad8(0x2), vad6(0xa0)
    0xadb: vadb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vada(0x10000000000000000000000000000000000000000), vad4(0x1)
    0xadc: vadc = AND vadb(0xffffffffffffffffffffffffffffffffffffffff), vad3
    0xade: MSTORE vad0(0x0), vadc
    0xadf: vadf(0x5) = CONST 
    0xae1: vae1(0x20) = CONST 
    0xae3: MSTORE vae1(0x20), vadf(0x5)
    0xae4: vae4(0x40) = CONST 
    0xae7: vae7 = SHA3 vad0(0x0), vae4(0x40)
    0xae8: vae8 = SLOAD vae7
    0xae9: vae9(0xaf2) = CONST 
    0xaee: vaee(0xe1c) = CONST 
    0xaf1: vaf1_0 = CALLPRIVATE vaee(0xe1c), v486, vae8, vae9(0xaf2)

    Begin block 0xaf2
    prev=[0xacf], succ=[0xb18]
    =================================
    0xaf3: vaf3(0x0) = CONST 
    0xaf6: vaf6 = SLOAD vaf3(0x0)
    0xaf7: vaf7(0x1) = CONST 
    0xaf9: vaf9(0xa0) = CONST 
    0xafb: vafb(0x2) = CONST 
    0xafd: vafd(0x10000000000000000000000000000000000000000) = EXP vafb(0x2), vaf9(0xa0)
    0xafe: vafe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vafd(0x10000000000000000000000000000000000000000), vaf7(0x1)
    0xaff: vaff = AND vafe(0xffffffffffffffffffffffffffffffffffffffff), vaf6
    0xb01: MSTORE vaf3(0x0), vaff
    0xb02: vb02(0x5) = CONST 
    0xb04: vb04(0x20) = CONST 
    0xb06: MSTORE vb04(0x20), vb02(0x5)
    0xb07: vb07(0x40) = CONST 
    0xb0a: vb0a = SHA3 vaf3(0x0), vb07(0x40)
    0xb0b: SSTORE vb0a, vaf1_0
    0xb0c: vb0c(0x4) = CONST 
    0xb0e: vb0e = SLOAD vb0c(0x4)
    0xb0f: vb0f(0xb18) = CONST 
    0xb14: vb14(0xe1c) = CONST 
    0xb17: vb17_0 = CALLPRIVATE vb14(0xe1c), v486, vb0e, vb0f(0xb18)

    Begin block 0xb18
    prev=[0xaf2], succ=[0x167f7]
    =================================
    0xb19: vb19(0x4) = CONST 
    0xb1b: SSTORE vb19(0x4), vb17_0
    0xb1d: JUMP v481(0x167f7)

    Begin block 0x167f7
    prev=[0xb18], succ=[]
    =================================
    0x167f8: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x48b
    prev=[], succ=[0x492, 0x496]
    =================================
    0x48c: v48c = CALLVALUE 
    0x48d: v48d = ISZERO v48c
    0x48e: v48e(0x496) = CONST 
    0x491: JUMPI v48e(0x496), v48d

    Begin block 0x492
    prev=[0x48b], succ=[]
    =================================
    0x492: v492(0x0) = CONST 
    0x495: REVERT v492(0x0), v492(0x0)

    Begin block 0x496
    prev=[0x48b], succ=[0xb1e]
    =================================
    0x497: v497(0x16818) = CONST 
    0x49a: v49a(0x1) = CONST 
    0x49c: v49c(0xa0) = CONST 
    0x49e: v49e(0x2) = CONST 
    0x4a0: v4a0(0x10000000000000000000000000000000000000000) = EXP v49e(0x2), v49c(0xa0)
    0x4a1: v4a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a0(0x10000000000000000000000000000000000000000), v49a(0x1)
    0x4a2: v4a2(0x4) = CONST 
    0x4a4: v4a4 = CALLDATALOAD v4a2(0x4)
    0x4a5: v4a5 = AND v4a4, v4a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a6: v4a6(0x24) = CONST 
    0x4a8: v4a8 = CALLDATALOAD v4a6(0x24)
    0x4a9: v4a9(0xb1e) = CONST 
    0x4ac: JUMP v4a9(0xb1e)

    Begin block 0xb1e
    prev=[0x496], succ=[0xb2b]
    =================================
    0xb1f: vb1f(0x0) = CONST 
    0xb21: vb21(0xb2b) = CONST 
    0xb24: vb24 = CALLER 
    0xb27: vb27(0xcc2) = CONST 
    0xb2a: CALLPRIVATE vb27(0xcc2), v4a8, v4a5, vb24, vb21(0xb2b)

    Begin block 0xb2b
    prev=[0xb1e], succ=[0x16818]
    =================================
    0xb2d: vb2d(0x1) = CONST 
    0xb33: JUMP v497(0x16818)

    Begin block 0x16818
    prev=[0xb2b], succ=[]
    =================================
    0x16819: v16819(0x40) = CONST 
    0x1681b: v1681b = MLOAD v16819(0x40)
    0x1681d: v1681d = ISZERO vb2d(0x1)
    0x1681e: v1681e = ISZERO v1681d
    0x16820: MSTORE v1681b, v1681e
    0x16821: v16821(0x20) = CONST 
    0x16823: v16823 = ADD v16821(0x20), v1681b
    0x16824: v16824(0x40) = CONST 
    0x16826: v16826 = MLOAD v16824(0x40)
    0x16829: v16829 = SUB v16823, v16826
    0x1682b: RETURN v16826, v16829

}

function setFreezeIn(address[],bool)() public {
    Begin block 0x4ad
    prev=[], succ=[0x4b4, 0x4b8]
    =================================
    0x4ae: v4ae = CALLVALUE 
    0x4af: v4af = ISZERO v4ae
    0x4b0: v4b0(0x4b8) = CONST 
    0x4b3: JUMPI v4b0(0x4b8), v4af

    Begin block 0x4b4
    prev=[0x4ad], succ=[]
    =================================
    0x4b4: v4b4(0x0) = CONST 
    0x4b7: REVERT v4b4(0x0), v4b4(0x0)

    Begin block 0x4b8
    prev=[0x4ad], succ=[0xb34]
    =================================
    0x4b9: v4b9(0x1684b) = CONST 
    0x4bc: v4bc(0x4) = CONST 
    0x4be: v4be(0x24) = CONST 
    0x4c1: v4c1 = CALLDATALOAD v4bc(0x4)
    0x4c4: v4c4 = ADD v4c1, v4be(0x24)
    0x4c7: v4c7 = ADD v4bc(0x4), v4c1
    0x4c8: v4c8 = CALLDATALOAD v4c7
    0x4ca: v4ca(0x20) = CONST 
    0x4ce: v4ce = MUL v4ca(0x20), v4c8
    0x4cf: v4cf = ADD v4ce, v4ca(0x20)
    0x4d0: v4d0(0x40) = CONST 
    0x4d2: v4d2 = MLOAD v4d0(0x40)
    0x4d5: v4d5 = ADD v4d2, v4cf
    0x4d6: v4d6(0x40) = CONST 
    0x4d8: MSTORE v4d6(0x40), v4d5
    0x4e0: MSTORE v4d2, v4c8
    0x4e1: v4e1(0x20) = CONST 
    0x4e3: v4e3 = ADD v4e1(0x20), v4d2
    0x4e6: v4e6(0x20) = CONST 
    0x4e8: v4e8 = MUL v4e6(0x20), v4c8
    0x4ec: CALLDATACOPY v4e3, v4c4, v4e8
    0x4f5: v4f5 = CALLDATALOAD v4be(0x24)
    0x4f6: v4f6 = ISZERO v4f5
    0x4f7: v4f7 = ISZERO v4f6
    0x4fa: v4fa(0xb34) = CONST 
    0x4ff: JUMP v4fa(0xb34)

    Begin block 0xb34
    prev=[0x4b8], succ=[0xb4c, 0xb50]
    =================================
    0xb35: vb35(0x0) = CONST 
    0xb38: vb38 = SLOAD vb35(0x0)
    0xb39: vb39 = CALLER 
    0xb3a: vb3a(0x1) = CONST 
    0xb3c: vb3c(0xa0) = CONST 
    0xb3e: vb3e(0x2) = CONST 
    0xb40: vb40(0x10000000000000000000000000000000000000000) = EXP vb3e(0x2), vb3c(0xa0)
    0xb41: vb41(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb40(0x10000000000000000000000000000000000000000), vb3a(0x1)
    0xb44: vb44 = AND vb41(0xffffffffffffffffffffffffffffffffffffffff), vb39
    0xb46: vb46 = AND vb38, vb41(0xffffffffffffffffffffffffffffffffffffffff)
    0xb47: vb47 = EQ vb46, vb44
    0xb48: vb48(0xb50) = CONST 
    0xb4b: JUMPI vb48(0xb50), vb47

    Begin block 0xb4c
    prev=[0xb34], succ=[]
    =================================
    0xb4c: vb4c(0x0) = CONST 
    0xb4f: REVERT vb4c(0x0), vb4c(0x0)

    Begin block 0xb50
    prev=[0xb34], succ=[0xb54]
    =================================
    0xb52: vb52(0x0) = CONST 
    0x6dee: v6dee(0xb54) = CONST 
    0x6e0e: JUMP v6dee(0xb54)

    Begin block 0xb54
    prev=[0xb50, 0xb6e], succ=[0xb5e, 0xba8]
    =================================
    0xb54_0x0: vb54_0 = PHI vb52(0x0), vba3
    0xb56: vb56 = MLOAD v4d2
    0xb58: vb58 = LT vb54_0, vb56
    0xb59: vb59 = ISZERO vb58
    0xb5a: vb5a(0xba8) = CONST 
    0xb5d: JUMPI vb5a(0xba8), vb59

    Begin block 0xb5e
    prev=[0xb54], succ=[0xb6d, 0xb6e]
    =================================
    0xb5e_0x0: vb5e_0 = PHI vb52(0x0), vba3
    0xb5f: vb5f(0x8) = CONST 
    0xb61: vb61(0x0) = CONST 
    0xb66: vb66 = MLOAD v4d2
    0xb68: vb68 = LT vb5e_0, vb66
    0xb69: vb69(0xb6e) = CONST 
    0xb6c: JUMPI vb69(0xb6e), vb68

    Begin block 0xb6d
    prev=[0xb5e], succ=[]
    =================================
    0xb6d: THROW 

    Begin block 0xb6e
    prev=[0xb5e], succ=[0xb54]
    =================================
    0xb6e_0x0: vb6e_0 = PHI vb52(0x0), vba3
    0xb6e_0x5: vb6e_5 = PHI vb52(0x0), vba3
    0xb70: vb70(0x20) = CONST 
    0xb72: vb72 = ADD vb70(0x20), v4d2
    0xb74: vb74(0x20) = CONST 
    0xb76: vb76 = MUL vb74(0x20), vb6e_0
    0xb77: vb77 = ADD vb76, vb72
    0xb78: vb78 = MLOAD vb77
    0xb79: vb79(0x1) = CONST 
    0xb7b: vb7b(0xa0) = CONST 
    0xb7d: vb7d(0x2) = CONST 
    0xb7f: vb7f(0x10000000000000000000000000000000000000000) = EXP vb7d(0x2), vb7b(0xa0)
    0xb80: vb80(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7f(0x10000000000000000000000000000000000000000), vb79(0x1)
    0xb81: vb81 = AND vb80(0xffffffffffffffffffffffffffffffffffffffff), vb78
    0xb83: MSTORE vb61(0x0), vb81
    0xb84: vb84(0x20) = CONST 
    0xb87: vb87 = ADD vb61(0x0), vb84(0x20)
    0xb8b: MSTORE vb87, vb5f(0x8)
    0xb8c: vb8c(0x40) = CONST 
    0xb8e: vb8e = ADD vb8c(0x40), vb61(0x0)
    0xb8f: vb8f(0x0) = CONST 
    0xb91: vb91 = SHA3 vb8f(0x0), vb8e
    0xb93: vb93 = SLOAD vb91
    0xb94: vb94(0xff) = CONST 
    0xb96: vb96(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb94(0xff)
    0xb97: vb97 = AND vb96(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb93
    0xb99: vb99 = ISZERO v4f7
    0xb9a: vb9a = ISZERO vb99
    0xb9e: vb9e = OR vb9a, vb97
    0xba0: SSTORE vb91, vb9e
    0xba1: vba1(0x1) = CONST 
    0xba3: vba3 = ADD vba1(0x1), vb6e_5
    0xba4: vba4(0xb54) = CONST 
    0xba7: JUMP vba4(0xb54)

    Begin block 0xba8
    prev=[0xb54], succ=[0xbbe]
    =================================
    0xbaa: vbaa(0x40) = CONST 
    0xbac: vbac = MLOAD vbaa(0x40)
    0xbb0: vbb0 = MLOAD v4d2
    0xbb2: vbb2(0x20) = CONST 
    0xbb4: vbb4 = ADD vbb2(0x20), v4d2
    0xbb6: vbb6(0x20) = CONST 
    0xbb8: vbb8 = MUL vbb6(0x20), vbb0
    0xbbc: vbbc(0x0) = CONST 
    0x77ee: v77ee(0xbbe) = CONST 
    0x780e: JUMP v77ee(0xbbe)

    Begin block 0xbbe
    prev=[0xba8, 0xbc7], succ=[0xbc7, 0xbd6]
    =================================
    0xbbe_0x0: vbbe_0 = PHI vbbc(0x0), vbd1
    0xbc1: vbc1 = LT vbbe_0, vbb8
    0xbc2: vbc2 = ISZERO vbc1
    0xbc3: vbc3(0xbd6) = CONST 
    0xbc6: JUMPI vbc3(0xbd6), vbc2

    Begin block 0xbc7
    prev=[0xbbe], succ=[0xbbe]
    =================================
    0xbc7_0x0: vbc7_0 = PHI vbbc(0x0), vbd1
    0xbc9: vbc9 = ADD vbb4, vbc7_0
    0xbca: vbca = MLOAD vbc9
    0xbcd: vbcd = ADD vbc7_0, vbac
    0xbce: MSTORE vbcd, vbca
    0xbcf: vbcf(0x20) = CONST 
    0xbd1: vbd1 = ADD vbcf(0x20), vbc7_0
    0xbd2: vbd2(0xbbe) = CONST 
    0xbd5: JUMP vbd2(0xbbe)

    Begin block 0xbd6
    prev=[0xbbe], succ=[0x1684b]
    =================================
    0xbdd: vbdd = ADD vbb8, vbac
    0xbe1: vbe1(0x40) = CONST 
    0xbe3: vbe3 = MLOAD vbe1(0x40)
    0xbe6: vbe6 = SUB vbdd, vbe3
    0xbe8: vbe8 = SHA3 vbe3, vbe6
    0xbe9: vbe9(0x110963bb3f5926815efaa21791f13d2e45cd09ee5a9903b7ef413526eb9acef1) = CONST 
    0xc0b: vc0b(0x40) = CONST 
    0xc0d: vc0d = MLOAD vc0b(0x40)
    0xc0f: vc0f = ISZERO v4f7
    0xc10: vc10 = ISZERO vc0f
    0xc12: MSTORE vc0d, vc10
    0xc13: vc13(0x20) = CONST 
    0xc15: vc15 = ADD vc13(0x20), vc0d
    0xc16: vc16(0x40) = CONST 
    0xc18: vc18 = MLOAD vc16(0x40)
    0xc1b: vc1b = SUB vc15, vc18
    0xc1d: LOG2 vc18, vc1b, vbe9(0x110963bb3f5926815efaa21791f13d2e45cd09ee5a9903b7ef413526eb9acef1), vbe8
    0xc21: JUMP v4b9(0x1684b)

    Begin block 0x1684b
    prev=[0xbd6], succ=[]
    =================================
    0x1684c: STOP 

}

function freezeOut(address)() public {
    Begin block 0x500
    prev=[], succ=[0x507, 0x50b]
    =================================
    0x501: v501 = CALLVALUE 
    0x502: v502 = ISZERO v501
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x500], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x500], succ=[0xc22]
    =================================
    0x50c: v50c(0x1686c) = CONST 
    0x50f: v50f(0x1) = CONST 
    0x511: v511(0xa0) = CONST 
    0x513: v513(0x2) = CONST 
    0x515: v515(0x10000000000000000000000000000000000000000) = EXP v513(0x2), v511(0xa0)
    0x516: v516(0xffffffffffffffffffffffffffffffffffffffff) = SUB v515(0x10000000000000000000000000000000000000000), v50f(0x1)
    0x517: v517(0x4) = CONST 
    0x519: v519 = CALLDATALOAD v517(0x4)
    0x51a: v51a = AND v519, v516(0xffffffffffffffffffffffffffffffffffffffff)
    0x51b: v51b(0xc22) = CONST 
    0x51e: JUMP v51b(0xc22)

    Begin block 0xc22
    prev=[0x50b], succ=[0x1686c]
    =================================
    0xc23: vc23(0x9) = CONST 
    0xc25: vc25(0x20) = CONST 
    0xc27: MSTORE vc25(0x20), vc23(0x9)
    0xc28: vc28(0x0) = CONST 
    0xc2c: MSTORE vc28(0x0), v51a
    0xc2d: vc2d(0x40) = CONST 
    0xc30: vc30 = SHA3 vc28(0x0), vc2d(0x40)
    0xc31: vc31 = SLOAD vc30
    0xc32: vc32(0xff) = CONST 
    0xc34: vc34 = AND vc32(0xff), vc31
    0xc36: JUMP v50c(0x1686c)

    Begin block 0x1686c
    prev=[0xc22], succ=[]
    =================================
    0x1686d: v1686d(0x40) = CONST 
    0x1686f: v1686f = MLOAD v1686d(0x40)
    0x16871: v16871 = ISZERO vc34
    0x16872: v16872 = ISZERO v16871
    0x16874: MSTORE v1686f, v16872
    0x16875: v16875(0x20) = CONST 
    0x16877: v16877 = ADD v16875(0x20), v1686f
    0x16878: v16878(0x40) = CONST 
    0x1687a: v1687a = MLOAD v16878(0x40)
    0x1687d: v1687d = SUB v16877, v1687a
    0x1687f: RETURN v1687a, v1687d

}

function allowance(address,address)() public {
    Begin block 0x51f
    prev=[], succ=[0x526, 0x52a]
    =================================
    0x520: v520 = CALLVALUE 
    0x521: v521 = ISZERO v520
    0x522: v522(0x52a) = CONST 
    0x525: JUMPI v522(0x52a), v521

    Begin block 0x526
    prev=[0x51f], succ=[]
    =================================
    0x526: v526(0x0) = CONST 
    0x529: REVERT v526(0x0), v526(0x0)

    Begin block 0x52a
    prev=[0x51f], succ=[0xc37]
    =================================
    0x52b: v52b(0x1689f) = CONST 
    0x52e: v52e(0x1) = CONST 
    0x530: v530(0xa0) = CONST 
    0x532: v532(0x2) = CONST 
    0x534: v534(0x10000000000000000000000000000000000000000) = EXP v532(0x2), v530(0xa0)
    0x535: v535(0xffffffffffffffffffffffffffffffffffffffff) = SUB v534(0x10000000000000000000000000000000000000000), v52e(0x1)
    0x536: v536(0x4) = CONST 
    0x538: v538 = CALLDATALOAD v536(0x4)
    0x53a: v53a = AND v535(0xffffffffffffffffffffffffffffffffffffffff), v538
    0x53c: v53c(0x24) = CONST 
    0x53e: v53e = CALLDATALOAD v53c(0x24)
    0x53f: v53f = AND v53e, v535(0xffffffffffffffffffffffffffffffffffffffff)
    0x540: v540(0xc37) = CONST 
    0x543: JUMP v540(0xc37)

    Begin block 0xc37
    prev=[0x52a], succ=[0x1689f]
    =================================
    0xc38: vc38(0x6) = CONST 
    0xc3a: vc3a(0x20) = CONST 
    0xc3e: MSTORE vc3a(0x20), vc38(0x6)
    0xc3f: vc3f(0x0) = CONST 
    0xc43: MSTORE vc3f(0x0), v53a
    0xc44: vc44(0x40) = CONST 
    0xc48: vc48 = SHA3 vc3f(0x0), vc44(0x40)
    0xc4b: MSTORE vc3a(0x20), vc48
    0xc4e: MSTORE vc3f(0x0), v53f
    0xc50: vc50 = SHA3 vc3f(0x0), vc44(0x40)
    0xc51: vc51 = SLOAD vc50
    0xc53: JUMP v52b(0x1689f)

    Begin block 0x1689f
    prev=[0xc37], succ=[]
    =================================
    0x168a0: v168a0(0x40) = CONST 
    0x168a2: v168a2 = MLOAD v168a0(0x40)
    0x168a5: MSTORE v168a2, vc51
    0x168a6: v168a6(0x20) = CONST 
    0x168a8: v168a8 = ADD v168a6(0x20), v168a2
    0x168a9: v168a9(0x40) = CONST 
    0x168ab: v168ab = MLOAD v168a9(0x40)
    0x168ae: v168ae = SUB v168a8, v168ab
    0x168b0: RETURN v168ab, v168ae

}

function transferOwnership(address)() public {
    Begin block 0x544
    prev=[], succ=[0x54b, 0x54f]
    =================================
    0x545: v545 = CALLVALUE 
    0x546: v546 = ISZERO v545
    0x547: v547(0x54f) = CONST 
    0x54a: JUMPI v547(0x54f), v546

    Begin block 0x54b
    prev=[0x544], succ=[]
    =================================
    0x54b: v54b(0x0) = CONST 
    0x54e: REVERT v54b(0x0), v54b(0x0)

    Begin block 0x54f
    prev=[0x544], succ=[0xc54]
    =================================
    0x550: v550(0x168d0) = CONST 
    0x553: v553(0x1) = CONST 
    0x555: v555(0xa0) = CONST 
    0x557: v557(0x2) = CONST 
    0x559: v559(0x10000000000000000000000000000000000000000) = EXP v557(0x2), v555(0xa0)
    0x55a: v55a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v559(0x10000000000000000000000000000000000000000), v553(0x1)
    0x55b: v55b(0x4) = CONST 
    0x55d: v55d = CALLDATALOAD v55b(0x4)
    0x55e: v55e = AND v55d, v55a(0xffffffffffffffffffffffffffffffffffffffff)
    0x55f: v55f(0xc54) = CONST 
    0x562: JUMP v55f(0xc54)

    Begin block 0xc54
    prev=[0x54f], succ=[0xc6b, 0xc6f]
    =================================
    0xc55: vc55(0x0) = CONST 
    0xc57: vc57 = SLOAD vc55(0x0)
    0xc58: vc58 = CALLER 
    0xc59: vc59(0x1) = CONST 
    0xc5b: vc5b(0xa0) = CONST 
    0xc5d: vc5d(0x2) = CONST 
    0xc5f: vc5f(0x10000000000000000000000000000000000000000) = EXP vc5d(0x2), vc5b(0xa0)
    0xc60: vc60(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5f(0x10000000000000000000000000000000000000000), vc59(0x1)
    0xc63: vc63 = AND vc60(0xffffffffffffffffffffffffffffffffffffffff), vc58
    0xc65: vc65 = AND vc57, vc60(0xffffffffffffffffffffffffffffffffffffffff)
    0xc66: vc66 = EQ vc65, vc63
    0xc67: vc67(0xc6f) = CONST 
    0xc6a: JUMPI vc67(0xc6f), vc66

    Begin block 0xc6b
    prev=[0xc54], succ=[]
    =================================
    0xc6b: vc6b(0x0) = CONST 
    0xc6e: REVERT vc6b(0x0), vc6b(0x0)

    Begin block 0xc6f
    prev=[0xc54], succ=[0x168d0]
    =================================
    0xc70: vc70(0x0) = CONST 
    0xc73: vc73 = SLOAD vc70(0x0)
    0xc74: vc74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc89: vc89(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc74(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8a: vc8a = AND vc89(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc73
    0xc8b: vc8b(0x1) = CONST 
    0xc8d: vc8d(0xa0) = CONST 
    0xc8f: vc8f(0x2) = CONST 
    0xc91: vc91(0x10000000000000000000000000000000000000000) = EXP vc8f(0x2), vc8d(0xa0)
    0xc92: vc92(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc91(0x10000000000000000000000000000000000000000), vc8b(0x1)
    0xc96: vc96 = AND vc92(0xffffffffffffffffffffffffffffffffffffffff), v55e
    0xc9a: vc9a = OR vc96, vc8a
    0xc9c: SSTORE vc70(0x0), vc9a
    0xc9d: JUMP v550(0x168d0)

    Begin block 0x168d0
    prev=[0xc6f], succ=[]
    =================================
    0x168d1: STOP 

}

function lock(address)() public {
    Begin block 0x563
    prev=[], succ=[0x56a, 0x56e]
    =================================
    0x564: v564 = CALLVALUE 
    0x565: v565 = ISZERO v564
    0x566: v566(0x56e) = CONST 
    0x569: JUMPI v566(0x56e), v565

    Begin block 0x56a
    prev=[0x563], succ=[]
    =================================
    0x56a: v56a(0x0) = CONST 
    0x56d: REVERT v56a(0x0), v56a(0x0)

    Begin block 0x56e
    prev=[0x563], succ=[0xc9e]
    =================================
    0x56f: v56f(0x168f1) = CONST 
    0x572: v572(0x1) = CONST 
    0x574: v574(0xa0) = CONST 
    0x576: v576(0x2) = CONST 
    0x578: v578(0x10000000000000000000000000000000000000000) = EXP v576(0x2), v574(0xa0)
    0x579: v579(0xffffffffffffffffffffffffffffffffffffffff) = SUB v578(0x10000000000000000000000000000000000000000), v572(0x1)
    0x57a: v57a(0x4) = CONST 
    0x57c: v57c = CALLDATALOAD v57a(0x4)
    0x57d: v57d = AND v57c, v579(0xffffffffffffffffffffffffffffffffffffffff)
    0x57e: v57e(0xc9e) = CONST 
    0x581: JUMP v57e(0xc9e)

    Begin block 0xc9e
    prev=[0x56e], succ=[0x168f1]
    =================================
    0xc9f: vc9f(0x7) = CONST 
    0xca1: vca1(0x20) = CONST 
    0xca3: MSTORE vca1(0x20), vc9f(0x7)
    0xca4: vca4(0x0) = CONST 
    0xca8: MSTORE vca4(0x0), v57d
    0xca9: vca9(0x40) = CONST 
    0xcac: vcac = SHA3 vca4(0x0), vca9(0x40)
    0xcad: vcad = SLOAD vcac
    0xcaf: JUMP v56f(0x168f1)

    Begin block 0x168f1
    prev=[0xc9e], succ=[]
    =================================
    0x168f2: v168f2(0x40) = CONST 
    0x168f4: v168f4 = MLOAD v168f2(0x40)
    0x168f7: MSTORE v168f4, vcad
    0x168f8: v168f8(0x20) = CONST 
    0x168fa: v168fa = ADD v168f8(0x20), v168f4
    0x168fb: v168fb(0x40) = CONST 
    0x168fd: v168fd = MLOAD v168fb(0x40)
    0x16900: v16900 = SUB v168fa, v168fd
    0x16902: RETURN v168fd, v16900

}

function 0x582(v582arg0) private {
    Begin block 0x582
    prev=[], succ=[0x5d2, 0x16922]
    =================================
    0x583: v583(0x1) = CONST 
    0x586: v586 = SLOAD v583(0x1)
    0x587: v587(0x1) = CONST 
    0x58a: v58a(0x1) = CONST 
    0x58c: v58c = AND v58a(0x1), v586
    0x58d: v58d = ISZERO v58c
    0x58e: v58e(0x100) = CONST 
    0x591: v591 = MUL v58e(0x100), v58d
    0x592: v592 = SUB v591, v587(0x1)
    0x593: v593 = AND v592, v586
    0x594: v594(0x2) = CONST 
    0x597: v597 = DIV v593, v594(0x2)
    0x599: v599(0x1f) = CONST 
    0x59b: v59b = ADD v599(0x1f), v597
    0x59c: v59c(0x20) = CONST 
    0x5a0: v5a0 = DIV v59b, v59c(0x20)
    0x5a1: v5a1 = MUL v5a0, v59c(0x20)
    0x5a2: v5a2(0x20) = CONST 
    0x5a4: v5a4 = ADD v5a2(0x20), v5a1
    0x5a5: v5a5(0x40) = CONST 
    0x5a7: v5a7 = MLOAD v5a5(0x40)
    0x5aa: v5aa = ADD v5a7, v5a4
    0x5ab: v5ab(0x40) = CONST 
    0x5ad: MSTORE v5ab(0x40), v5aa
    0x5b4: MSTORE v5a7, v597
    0x5b5: v5b5(0x20) = CONST 
    0x5b7: v5b7 = ADD v5b5(0x20), v5a7
    0x5ba: v5ba = SLOAD v583(0x1)
    0x5bb: v5bb(0x1) = CONST 
    0x5be: v5be(0x1) = CONST 
    0x5c0: v5c0 = AND v5be(0x1), v5ba
    0x5c1: v5c1 = ISZERO v5c0
    0x5c2: v5c2(0x100) = CONST 
    0x5c5: v5c5 = MUL v5c2(0x100), v5c1
    0x5c6: v5c6 = SUB v5c5, v5bb(0x1)
    0x5c7: v5c7 = AND v5c6, v5ba
    0x5c8: v5c8(0x2) = CONST 
    0x5cb: v5cb = DIV v5c7, v5c8(0x2)
    0x5cd: v5cd = ISZERO v5cb
    0x5ce: v5ce(0x16922) = CONST 
    0x5d1: JUMPI v5ce(0x16922), v5cd

    Begin block 0x5d2
    prev=[0x582], succ=[0x5da, 0x5ed0x582]
    =================================
    0x5d3: v5d3(0x1f) = CONST 
    0x5d5: v5d5 = LT v5d3(0x1f), v5cb
    0x5d6: v5d6(0x5ed) = CONST 
    0x5d9: JUMPI v5d6(0x5ed), v5d5

    Begin block 0x5da
    prev=[0x5d2], succ=[0x16949]
    =================================
    0x5da: v5da(0x100) = CONST 
    0x5df: v5df = SLOAD v583(0x1)
    0x5e0: v5e0 = DIV v5df, v5da(0x100)
    0x5e1: v5e1 = MUL v5e0, v5da(0x100)
    0x5e3: MSTORE v5b7, v5e1
    0x5e5: v5e5(0x20) = CONST 
    0x5e7: v5e7 = ADD v5e5(0x20), v5b7
    0x5e9: v5e9(0x16949) = CONST 
    0x5ec: JUMP v5e9(0x16949)

    Begin block 0x16949
    prev=[0x5da], succ=[]
    =================================
    0x16950: RETURNPRIVATE v582arg0, v5a7, v582arg0

    Begin block 0x5ed0x582
    prev=[0x5d2], succ=[0x5fb0x582]
    =================================
    0x5ef0x582: v5825ef = ADD v5b7, v5cb
    0x5f20x582: v5825f2(0x0) = CONST 
    0x5f40x582: MSTORE v5825f2(0x0), v583(0x1)
    0x5f50x582: v5825f5(0x20) = CONST 
    0x5f70x582: v5825f7(0x0) = CONST 
    0x5f90x582: v5825f9 = SHA3 v5825f7(0x0), v5825f5(0x20)
    0x31ee0x582: v58231ee(0x5fb) = CONST 
    0x320e0x582: JUMP v58231ee(0x5fb)

    Begin block 0x5fb0x582
    prev=[0x5fb0x582, 0x5ed0x582], succ=[0x60f0x582, 0x5fb0x582]
    =================================
    0x5fb0x582_0x0: v5fb582_0 = PHI v5b7, v582607
    0x5fb0x582_0x1: v5fb582_1 = PHI v582603, v5825f9
    0x5fd0x582: v5825fd = SLOAD v5fb582_1
    0x5ff0x582: MSTORE v5fb582_0, v5825fd
    0x6010x582: v582601(0x1) = CONST 
    0x6030x582: v582603 = ADD v582601(0x1), v5fb582_1
    0x6050x582: v582605(0x20) = CONST 
    0x6070x582: v582607 = ADD v582605(0x20), v5fb582_0
    0x60a0x582: v58260a = GT v5825ef, v582607
    0x60b0x582: v58260b(0x5fb) = CONST 
    0x60e0x582: JUMPI v58260b(0x5fb), v58260a

    Begin block 0x60f0x582
    prev=[0x5fb0x582], succ=[0x16a4c0x582]
    =================================
    0x6110x582: v582611 = SUB v582607, v5825ef
    0x6120x582: v582612(0x1f) = CONST 
    0x6140x582: v582614 = AND v582612(0x1f), v582611
    0x6160x582: v582616 = ADD v5825ef, v582614
    0x3bee0x582: v5823bee(0x16a4c) = CONST 
    0x3c0e0x582: JUMP v5823bee(0x16a4c)

    Begin block 0x16a4c0x582
    prev=[0x60f0x582], succ=[]
    =================================
    0x16a530x582: RETURNPRIVATE v582arg0, v5a7, v582arg0

    Begin block 0x16922
    prev=[0x582], succ=[]
    =================================
    0x16929: RETURNPRIVATE v582arg0, v5a7, v582arg0

}

function 0x778(v778arg0, v778arg1) private {
    Begin block 0x778
    prev=[], succ=[0x78f, 0x793]
    =================================
    0x779: v779(0x0) = CONST 
    0x77b: v77b = SLOAD v779(0x0)
    0x77c: v77c = CALLER 
    0x77d: v77d(0x1) = CONST 
    0x77f: v77f(0xa0) = CONST 
    0x781: v781(0x2) = CONST 
    0x783: v783(0x10000000000000000000000000000000000000000) = EXP v781(0x2), v77f(0xa0)
    0x784: v784(0xffffffffffffffffffffffffffffffffffffffff) = SUB v783(0x10000000000000000000000000000000000000000), v77d(0x1)
    0x787: v787 = AND v784(0xffffffffffffffffffffffffffffffffffffffff), v77c
    0x789: v789 = AND v77b, v784(0xffffffffffffffffffffffffffffffffffffffff)
    0x78a: v78a = EQ v789, v787
    0x78b: v78b(0x793) = CONST 
    0x78e: JUMPI v78b(0x793), v78a

    Begin block 0x78f
    prev=[0x778], succ=[]
    =================================
    0x78f: v78f(0x0) = CONST 
    0x792: REVERT v78f(0x0), v78f(0x0)

    Begin block 0x793
    prev=[0x778], succ=[0x7c2, 0x7c6]
    =================================
    0x794: v794(0x0) = CONST 
    0x796: v796 = SLOAD v794(0x0)
    0x797: v797(0x1) = CONST 
    0x799: v799(0xa0) = CONST 
    0x79b: v79b(0x2) = CONST 
    0x79d: v79d(0x10000000000000000000000000000000000000000) = EXP v79b(0x2), v799(0xa0)
    0x79e: v79e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v79d(0x10000000000000000000000000000000000000000), v797(0x1)
    0x79f: v79f = AND v79e(0xffffffffffffffffffffffffffffffffffffffff), v796
    0x7a1: v7a1 = ISZERO v778arg0
    0x7a2: v7a2(0x8fc) = CONST 
    0x7a5: v7a5 = MUL v7a2(0x8fc), v7a1
    0x7a7: v7a7(0x40) = CONST 
    0x7a9: v7a9 = MLOAD v7a7(0x40)
    0x7aa: v7aa(0x0) = CONST 
    0x7ac: v7ac(0x40) = CONST 
    0x7ae: v7ae = MLOAD v7ac(0x40)
    0x7b1: v7b1 = SUB v7a9, v7ae
    0x7b6: v7b6 = CALL v7a5, v79f, v778arg0, v7ae, v7b1, v7ae, v7aa(0x0)
    0x7bc: v7bc = ISZERO v7b6
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be(0x7c6) = CONST 
    0x7c1: JUMPI v7be(0x7c6), v7bd

    Begin block 0x7c2
    prev=[0x793], succ=[]
    =================================
    0x7c2: v7c2(0x0) = CONST 
    0x7c5: REVERT v7c2(0x0), v7c2(0x0)

    Begin block 0x7c6
    prev=[0x793], succ=[]
    =================================
    0x7c8: RETURNPRIVATE v778arg1

}

function 0x7c9(v7c9arg0, v7c9arg1, v7c9arg2) private {
    Begin block 0x7c9
    prev=[], succ=[0x7e1, 0x7e5]
    =================================
    0x7ca: v7ca(0x0) = CONST 
    0x7cd: v7cd = SLOAD v7ca(0x0)
    0x7ce: v7ce = CALLER 
    0x7cf: v7cf(0x1) = CONST 
    0x7d1: v7d1(0xa0) = CONST 
    0x7d3: v7d3(0x2) = CONST 
    0x7d5: v7d5(0x10000000000000000000000000000000000000000) = EXP v7d3(0x2), v7d1(0xa0)
    0x7d6: v7d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d5(0x10000000000000000000000000000000000000000), v7cf(0x1)
    0x7d9: v7d9 = AND v7d6(0xffffffffffffffffffffffffffffffffffffffff), v7ce
    0x7db: v7db = AND v7cd, v7d6(0xffffffffffffffffffffffffffffffffffffffff)
    0x7dc: v7dc = EQ v7db, v7d9
    0x7dd: v7dd(0x7e5) = CONST 
    0x7e0: JUMPI v7dd(0x7e5), v7dc

    Begin block 0x7e1
    prev=[0x7c9], succ=[]
    =================================
    0x7e1: v7e1(0x0) = CONST 
    0x7e4: REVERT v7e1(0x0), v7e1(0x0)

    Begin block 0x7e5
    prev=[0x7c9], succ=[0x7ef, 0x7f3]
    =================================
    0x7e7: v7e7 = MLOAD v7c9arg0
    0x7e9: v7e9 = MLOAD v7c9arg1
    0x7ea: v7ea = EQ v7e9, v7e7
    0x7eb: v7eb(0x7f3) = CONST 
    0x7ee: JUMPI v7eb(0x7f3), v7ea

    Begin block 0x7ef
    prev=[0x7e5], succ=[]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: REVERT v7ef(0x0), v7ef(0x0)

    Begin block 0x7f3
    prev=[0x7e5], succ=[0x7f7]
    =================================
    0x7f5: v7f5(0x0) = CONST 
    0x4fee: v4fee(0x7f7) = CONST 
    0x500e: JUMP v4fee(0x7f7)

    Begin block 0x7f7
    prev=[0x7f3, 0x826], succ=[0x801, 0x16970]
    =================================
    0x7f7_0x0: v7f7_0 = PHI v7f5(0x0), v84d
    0x7f9: v7f9 = MLOAD v7c9arg1
    0x7fb: v7fb = LT v7f7_0, v7f9
    0x7fc: v7fc = ISZERO v7fb
    0x7fd: v7fd(0x16970) = CONST 
    0x800: JUMPI v7fd(0x16970), v7fc

    Begin block 0x801
    prev=[0x7f7], succ=[0x80b, 0x80c]
    =================================
    0x801_0x0: v801_0 = PHI v7f5(0x0), v84d
    0x804: v804 = MLOAD v7c9arg0
    0x806: v806 = LT v801_0, v804
    0x807: v807(0x80c) = CONST 
    0x80a: JUMPI v807(0x80c), v806

    Begin block 0x80b
    prev=[0x801], succ=[]
    =================================
    0x80b: THROW 

    Begin block 0x80c
    prev=[0x801], succ=[0x825, 0x826]
    =================================
    0x80c_0x0: v80c_0 = PHI v7f5(0x0), v84d
    0x80c_0x2: v80c_2 = PHI v7f5(0x0), v84d
    0x80e: v80e(0x20) = CONST 
    0x810: v810 = ADD v80e(0x20), v7c9arg0
    0x812: v812(0x20) = CONST 
    0x814: v814 = MUL v812(0x20), v80c_0
    0x815: v815 = ADD v814, v810
    0x816: v816 = MLOAD v815
    0x817: v817(0x7) = CONST 
    0x819: v819(0x0) = CONST 
    0x81e: v81e = MLOAD v7c9arg1
    0x820: v820 = LT v80c_2, v81e
    0x821: v821(0x826) = CONST 
    0x824: JUMPI v821(0x826), v820

    Begin block 0x825
    prev=[0x80c], succ=[]
    =================================
    0x825: THROW 

    Begin block 0x826
    prev=[0x80c], succ=[0x7f7]
    =================================
    0x826_0x0: v826_0 = PHI v7f5(0x0), v84d
    0x826_0x5: v826_5 = PHI v7f5(0x0), v84d
    0x828: v828(0x20) = CONST 
    0x82a: v82a = ADD v828(0x20), v7c9arg1
    0x82c: v82c(0x20) = CONST 
    0x82e: v82e = MUL v82c(0x20), v826_0
    0x82f: v82f = ADD v82e, v82a
    0x830: v830 = MLOAD v82f
    0x831: v831(0x1) = CONST 
    0x833: v833(0xa0) = CONST 
    0x835: v835(0x2) = CONST 
    0x837: v837(0x10000000000000000000000000000000000000000) = EXP v835(0x2), v833(0xa0)
    0x838: v838(0xffffffffffffffffffffffffffffffffffffffff) = SUB v837(0x10000000000000000000000000000000000000000), v831(0x1)
    0x839: v839 = AND v838(0xffffffffffffffffffffffffffffffffffffffff), v830
    0x83b: MSTORE v819(0x0), v839
    0x83c: v83c(0x20) = CONST 
    0x83f: v83f = ADD v819(0x0), v83c(0x20)
    0x843: MSTORE v83f, v817(0x7)
    0x844: v844(0x40) = CONST 
    0x846: v846 = ADD v844(0x40), v819(0x0)
    0x847: v847(0x0) = CONST 
    0x849: v849 = SHA3 v847(0x0), v846
    0x84a: SSTORE v849, v816
    0x84b: v84b(0x1) = CONST 
    0x84d: v84d = ADD v84b(0x1), v826_5
    0x84e: v84e(0x7f7) = CONST 
    0x851: JUMP v84e(0x7f7)

    Begin block 0x16970
    prev=[0x7f7], succ=[]
    =================================
    0x16974: RETURNPRIVATE v7c9arg2

}

function 0x9d1(v9d1arg0, v9d1arg1, v9d1arg2) private {
    Begin block 0x9d1
    prev=[], succ=[0x9e8, 0x9ec]
    =================================
    0x9d2: v9d2(0x0) = CONST 
    0x9d4: v9d4 = SLOAD v9d2(0x0)
    0x9d5: v9d5 = CALLER 
    0x9d6: v9d6(0x1) = CONST 
    0x9d8: v9d8(0xa0) = CONST 
    0x9da: v9da(0x2) = CONST 
    0x9dc: v9dc(0x10000000000000000000000000000000000000000) = EXP v9da(0x2), v9d8(0xa0)
    0x9dd: v9dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9dc(0x10000000000000000000000000000000000000000), v9d6(0x1)
    0x9e0: v9e0 = AND v9dd(0xffffffffffffffffffffffffffffffffffffffff), v9d5
    0x9e2: v9e2 = AND v9d4, v9dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x9e3: v9e3 = EQ v9e2, v9e0
    0x9e4: v9e4(0x9ec) = CONST 
    0x9e7: JUMPI v9e4(0x9ec), v9e3

    Begin block 0x9e8
    prev=[0x9d1], succ=[]
    =================================
    0x9e8: v9e8(0x0) = CONST 
    0x9eb: REVERT v9e8(0x0), v9e8(0x0)

    Begin block 0x9ec
    prev=[0x9d1], succ=[0x9ff]
    =================================
    0x9ed: v9ed(0x1) = CONST 
    0x9f1: v9f1 = MLOAD v9d1arg1
    0x9f2: v9f2(0x9ff) = CONST 
    0x9f7: v9f7(0x20) = CONST 
    0x9f9: v9f9 = ADD v9f7(0x20), v9d1arg1
    0x9fb: v9fb(0xe40) = CONST 
    0x9fe: v9fe_0 = CALLPRIVATE v9fb(0xe40), v9f1, v9f9, v9ed(0x1), v9f2(0x9ff)

    Begin block 0x9ff
    prev=[0x9ec], succ=[0x16994]
    =================================
    0xa01: va01(0x2) = CONST 
    0xa05: va05 = MLOAD v9d1arg0
    0xa06: va06(0x16994) = CONST 
    0xa0b: va0b(0x20) = CONST 
    0xa0d: va0d = ADD va0b(0x20), v9d1arg0
    0xa0f: va0f(0xe40) = CONST 
    0xa12: va12_0 = CALLPRIVATE va0f(0xe40), va05, va0d, va01(0x2), va06(0x16994)

    Begin block 0x16994
    prev=[0x9ff], succ=[]
    =================================
    0x16998: RETURNPRIVATE v9d1arg2

}

function 0xa34(va34arg0) private {
    Begin block 0xa34
    prev=[], succ=[0xa84, 0x169b8]
    =================================
    0xa35: va35(0x2) = CONST 
    0xa38: va38 = SLOAD va35(0x2)
    0xa39: va39(0x1) = CONST 
    0xa3c: va3c(0x1) = CONST 
    0xa3e: va3e = AND va3c(0x1), va38
    0xa3f: va3f = ISZERO va3e
    0xa40: va40(0x100) = CONST 
    0xa43: va43 = MUL va40(0x100), va3f
    0xa44: va44 = SUB va43, va39(0x1)
    0xa45: va45 = AND va44, va38
    0xa46: va46(0x2) = CONST 
    0xa49: va49 = DIV va45, va46(0x2)
    0xa4b: va4b(0x1f) = CONST 
    0xa4d: va4d = ADD va4b(0x1f), va49
    0xa4e: va4e(0x20) = CONST 
    0xa52: va52 = DIV va4d, va4e(0x20)
    0xa53: va53 = MUL va52, va4e(0x20)
    0xa54: va54(0x20) = CONST 
    0xa56: va56 = ADD va54(0x20), va53
    0xa57: va57(0x40) = CONST 
    0xa59: va59 = MLOAD va57(0x40)
    0xa5c: va5c = ADD va59, va56
    0xa5d: va5d(0x40) = CONST 
    0xa5f: MSTORE va5d(0x40), va5c
    0xa66: MSTORE va59, va49
    0xa67: va67(0x20) = CONST 
    0xa69: va69 = ADD va67(0x20), va59
    0xa6c: va6c = SLOAD va35(0x2)
    0xa6d: va6d(0x1) = CONST 
    0xa70: va70(0x1) = CONST 
    0xa72: va72 = AND va70(0x1), va6c
    0xa73: va73 = ISZERO va72
    0xa74: va74(0x100) = CONST 
    0xa77: va77 = MUL va74(0x100), va73
    0xa78: va78 = SUB va77, va6d(0x1)
    0xa79: va79 = AND va78, va6c
    0xa7a: va7a(0x2) = CONST 
    0xa7d: va7d = DIV va79, va7a(0x2)
    0xa7f: va7f = ISZERO va7d
    0xa80: va80(0x169b8) = CONST 
    0xa83: JUMPI va80(0x169b8), va7f

    Begin block 0xa84
    prev=[0xa34], succ=[0xa8c, 0x5ed0xa34]
    =================================
    0xa85: va85(0x1f) = CONST 
    0xa87: va87 = LT va85(0x1f), va7d
    0xa88: va88(0x5ed) = CONST 
    0xa8b: JUMPI va88(0x5ed), va87

    Begin block 0xa8c
    prev=[0xa84], succ=[0x169df]
    =================================
    0xa8c: va8c(0x100) = CONST 
    0xa91: va91 = SLOAD va35(0x2)
    0xa92: va92 = DIV va91, va8c(0x100)
    0xa93: va93 = MUL va92, va8c(0x100)
    0xa95: MSTORE va69, va93
    0xa97: va97(0x20) = CONST 
    0xa99: va99 = ADD va97(0x20), va69
    0xa9b: va9b(0x169df) = CONST 
    0xa9e: JUMP va9b(0x169df)

    Begin block 0x169df
    prev=[0xa8c], succ=[]
    =================================
    0x169e6: RETURNPRIVATE va34arg0, va59, va34arg0

    Begin block 0x5ed0xa34
    prev=[0xa84], succ=[0x5fb0xa34]
    =================================
    0x5ef0xa34: va345ef = ADD va69, va7d
    0x5f20xa34: va345f2(0x0) = CONST 
    0x5f40xa34: MSTORE va345f2(0x0), va35(0x2)
    0x5f50xa34: va345f5(0x20) = CONST 
    0x5f70xa34: va345f7(0x0) = CONST 
    0x5f90xa34: va345f9 = SHA3 va345f7(0x0), va345f5(0x20)
    0x31ee0xa34: va3431ee(0x5fb) = CONST 
    0x320e0xa34: JUMP va3431ee(0x5fb)

    Begin block 0x5fb0xa34
    prev=[0x5ed0xa34, 0x5fb0xa34], succ=[0x5fb0xa34, 0x60f0xa34]
    =================================
    0x5fb0xa34_0x0: v5fba34_0 = PHI va69, va34607
    0x5fb0xa34_0x1: v5fba34_1 = PHI va34603, va345f9
    0x5fd0xa34: va345fd = SLOAD v5fba34_1
    0x5ff0xa34: MSTORE v5fba34_0, va345fd
    0x6010xa34: va34601(0x1) = CONST 
    0x6030xa34: va34603 = ADD va34601(0x1), v5fba34_1
    0x6050xa34: va34605(0x20) = CONST 
    0x6070xa34: va34607 = ADD va34605(0x20), v5fba34_0
    0x60a0xa34: va3460a = GT va345ef, va34607
    0x60b0xa34: va3460b(0x5fb) = CONST 
    0x60e0xa34: JUMPI va3460b(0x5fb), va3460a

    Begin block 0x60f0xa34
    prev=[0x5fb0xa34], succ=[0x16a4c0xa34]
    =================================
    0x6110xa34: va34611 = SUB va34607, va345ef
    0x6120xa34: va34612(0x1f) = CONST 
    0x6140xa34: va34614 = AND va34612(0x1f), va34611
    0x6160xa34: va34616 = ADD va345ef, va34614
    0x3bee0xa34: va343bee(0x16a4c) = CONST 
    0x3c0e0xa34: JUMP va343bee(0x16a4c)

    Begin block 0x16a4c0xa34
    prev=[0x60f0xa34], succ=[]
    =================================
    0x16a530xa34: RETURNPRIVATE va34arg0, va59, va34arg0

    Begin block 0x169b8
    prev=[0xa34], succ=[]
    =================================
    0x169bf: RETURNPRIVATE va34arg0, va59, va34arg0

}

function 0xcb0(vcb0arg0, vcb0arg1, vcb0arg2) private {
    Begin block 0xcb0
    prev=[], succ=[0xcbb, 0xcbc]
    =================================
    0xcb1: vcb1(0x0) = CONST 
    0xcb5: vcb5 = GT vcb0arg0, vcb0arg1
    0xcb6: vcb6 = ISZERO vcb5
    0xcb7: vcb7(0xcbc) = CONST 
    0xcba: JUMPI vcb7(0xcbc), vcb6

    Begin block 0xcbb
    prev=[0xcb0], succ=[]
    =================================
    0xcbb: THROW 

    Begin block 0xcbc
    prev=[0xcb0], succ=[]
    =================================
    0xcbf: vcbf = SUB vcb0arg1, vcb0arg0
    0xcc1: RETURNPRIVATE vcb0arg2, vcbf

}

function 0xcc2(vcc2arg0, vcc2arg1, vcc2arg2, vcc2arg3) private {
    Begin block 0xcc2
    prev=[], succ=[0xcd3, 0xcd7]
    =================================
    0xcc3: vcc3(0x1) = CONST 
    0xcc5: vcc5(0xa0) = CONST 
    0xcc7: vcc7(0x2) = CONST 
    0xcc9: vcc9(0x10000000000000000000000000000000000000000) = EXP vcc7(0x2), vcc5(0xa0)
    0xcca: vcca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc9(0x10000000000000000000000000000000000000000), vcc3(0x1)
    0xccc: vccc = AND vcc2arg1, vcca(0xffffffffffffffffffffffffffffffffffffffff)
    0xccd: vccd = ISZERO vccc
    0xcce: vcce = ISZERO vccd
    0xccf: vccf(0xcd7) = CONST 
    0xcd2: JUMPI vccf(0xcd7), vcce

    Begin block 0xcd3
    prev=[0xcc2], succ=[]
    =================================
    0xcd3: vcd3(0x0) = CONST 
    0xcd6: REVERT vcd3(0x0), vcd3(0x0)

    Begin block 0xcd7
    prev=[0xcc2], succ=[0xcf9, 0xcfd]
    =================================
    0xcd8: vcd8(0x1) = CONST 
    0xcda: vcda(0xa0) = CONST 
    0xcdc: vcdc(0x2) = CONST 
    0xcde: vcde(0x10000000000000000000000000000000000000000) = EXP vcdc(0x2), vcda(0xa0)
    0xcdf: vcdf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcde(0x10000000000000000000000000000000000000000), vcd8(0x1)
    0xce1: vce1 = AND vcc2arg2, vcdf(0xffffffffffffffffffffffffffffffffffffffff)
    0xce2: vce2(0x0) = CONST 
    0xce6: MSTORE vce2(0x0), vce1
    0xce7: vce7(0x5) = CONST 
    0xce9: vce9(0x20) = CONST 
    0xceb: MSTORE vce9(0x20), vce7(0x5)
    0xcec: vcec(0x40) = CONST 
    0xcef: vcef = SHA3 vce2(0x0), vcec(0x40)
    0xcf0: vcf0 = SLOAD vcef
    0xcf3: vcf3 = LT vcf0, vcc2arg0
    0xcf4: vcf4 = ISZERO vcf3
    0xcf5: vcf5(0xcfd) = CONST 
    0xcf8: JUMPI vcf5(0xcfd), vcf4

    Begin block 0xcf9
    prev=[0xcd7], succ=[]
    =================================
    0xcf9: vcf9(0x0) = CONST 
    0xcfc: REVERT vcf9(0x0), vcf9(0x0)

    Begin block 0xcfd
    prev=[0xcd7], succ=[0xd1e, 0xd22]
    =================================
    0xcfe: vcfe(0x1) = CONST 
    0xd00: vd00(0xa0) = CONST 
    0xd02: vd02(0x2) = CONST 
    0xd04: vd04(0x10000000000000000000000000000000000000000) = EXP vd02(0x2), vd00(0xa0)
    0xd05: vd05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd04(0x10000000000000000000000000000000000000000), vcfe(0x1)
    0xd07: vd07 = AND vcc2arg2, vd05(0xffffffffffffffffffffffffffffffffffffffff)
    0xd08: vd08(0x0) = CONST 
    0xd0c: MSTORE vd08(0x0), vd07
    0xd0d: vd0d(0x7) = CONST 
    0xd0f: vd0f(0x20) = CONST 
    0xd11: MSTORE vd0f(0x20), vd0d(0x7)
    0xd12: vd12(0x40) = CONST 
    0xd15: vd15 = SHA3 vd08(0x0), vd12(0x40)
    0xd16: vd16 = SLOAD vd15
    0xd17: vd17 = TIMESTAMP 
    0xd18: vd18 = LT vd17, vd16
    0xd19: vd19 = ISZERO vd18
    0xd1a: vd1a(0xd22) = CONST 
    0xd1d: JUMPI vd1a(0xd22), vd19

    Begin block 0xd1e
    prev=[0xcfd], succ=[]
    =================================
    0xd1e: vd1e(0x0) = CONST 
    0xd21: REVERT vd1e(0x0), vd1e(0x0)

    Begin block 0xd22
    prev=[0xcfd], succ=[0xd44, 0xd48]
    =================================
    0xd23: vd23(0x1) = CONST 
    0xd25: vd25(0xa0) = CONST 
    0xd27: vd27(0x2) = CONST 
    0xd29: vd29(0x10000000000000000000000000000000000000000) = EXP vd27(0x2), vd25(0xa0)
    0xd2a: vd2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd29(0x10000000000000000000000000000000000000000), vd23(0x1)
    0xd2c: vd2c = AND vcc2arg1, vd2a(0xffffffffffffffffffffffffffffffffffffffff)
    0xd2d: vd2d(0x0) = CONST 
    0xd31: MSTORE vd2d(0x0), vd2c
    0xd32: vd32(0x8) = CONST 
    0xd34: vd34(0x20) = CONST 
    0xd36: MSTORE vd34(0x20), vd32(0x8)
    0xd37: vd37(0x40) = CONST 
    0xd3a: vd3a = SHA3 vd2d(0x0), vd37(0x40)
    0xd3b: vd3b = SLOAD vd3a
    0xd3c: vd3c(0xff) = CONST 
    0xd3e: vd3e = AND vd3c(0xff), vd3b
    0xd3f: vd3f = ISZERO vd3e
    0xd40: vd40(0xd48) = CONST 
    0xd43: JUMPI vd40(0xd48), vd3f

    Begin block 0xd44
    prev=[0xd22], succ=[]
    =================================
    0xd44: vd44(0x0) = CONST 
    0xd47: REVERT vd44(0x0), vd44(0x0)

    Begin block 0xd48
    prev=[0xd22], succ=[0xd6a, 0xd6e]
    =================================
    0xd49: vd49(0x1) = CONST 
    0xd4b: vd4b(0xa0) = CONST 
    0xd4d: vd4d(0x2) = CONST 
    0xd4f: vd4f(0x10000000000000000000000000000000000000000) = EXP vd4d(0x2), vd4b(0xa0)
    0xd50: vd50(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd4f(0x10000000000000000000000000000000000000000), vd49(0x1)
    0xd52: vd52 = AND vcc2arg2, vd50(0xffffffffffffffffffffffffffffffffffffffff)
    0xd53: vd53(0x0) = CONST 
    0xd57: MSTORE vd53(0x0), vd52
    0xd58: vd58(0x9) = CONST 
    0xd5a: vd5a(0x20) = CONST 
    0xd5c: MSTORE vd5a(0x20), vd58(0x9)
    0xd5d: vd5d(0x40) = CONST 
    0xd60: vd60 = SHA3 vd53(0x0), vd5d(0x40)
    0xd61: vd61 = SLOAD vd60
    0xd62: vd62(0xff) = CONST 
    0xd64: vd64 = AND vd62(0xff), vd61
    0xd65: vd65 = ISZERO vd64
    0xd66: vd66(0xd6e) = CONST 
    0xd69: JUMPI vd66(0xd6e), vd65

    Begin block 0xd6a
    prev=[0xd48], succ=[]
    =================================
    0xd6a: vd6a(0x0) = CONST 
    0xd6d: REVERT vd6a(0x0), vd6a(0x0)

    Begin block 0xd6e
    prev=[0xd48], succ=[0xd91]
    =================================
    0xd6f: vd6f(0x1) = CONST 
    0xd71: vd71(0xa0) = CONST 
    0xd73: vd73(0x2) = CONST 
    0xd75: vd75(0x10000000000000000000000000000000000000000) = EXP vd73(0x2), vd71(0xa0)
    0xd76: vd76(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd75(0x10000000000000000000000000000000000000000), vd6f(0x1)
    0xd78: vd78 = AND vcc2arg2, vd76(0xffffffffffffffffffffffffffffffffffffffff)
    0xd79: vd79(0x0) = CONST 
    0xd7d: MSTORE vd79(0x0), vd78
    0xd7e: vd7e(0x5) = CONST 
    0xd80: vd80(0x20) = CONST 
    0xd82: MSTORE vd80(0x20), vd7e(0x5)
    0xd83: vd83(0x40) = CONST 
    0xd86: vd86 = SHA3 vd79(0x0), vd83(0x40)
    0xd87: vd87 = SLOAD vd86
    0xd88: vd88(0xd91) = CONST 
    0xd8d: vd8d(0xcb0) = CONST 
    0xd90: vd90_0 = CALLPRIVATE vd8d(0xcb0), vcc2arg0, vd87, vd88(0xd91)

    Begin block 0xd91
    prev=[0xd6e], succ=[0xdc0]
    =================================
    0xd92: vd92(0x1) = CONST 
    0xd94: vd94(0xa0) = CONST 
    0xd96: vd96(0x2) = CONST 
    0xd98: vd98(0x10000000000000000000000000000000000000000) = EXP vd96(0x2), vd94(0xa0)
    0xd99: vd99(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd98(0x10000000000000000000000000000000000000000), vd92(0x1)
    0xd9c: vd9c = AND vcc2arg2, vd99(0xffffffffffffffffffffffffffffffffffffffff)
    0xd9d: vd9d(0x0) = CONST 
    0xda1: MSTORE vd9d(0x0), vd9c
    0xda2: vda2(0x5) = CONST 
    0xda4: vda4(0x20) = CONST 
    0xda6: MSTORE vda4(0x20), vda2(0x5)
    0xda7: vda7(0x40) = CONST 
    0xdab: vdab = SHA3 vd9d(0x0), vda7(0x40)
    0xdaf: SSTORE vdab, vd90_0
    0xdb2: vdb2 = AND vcc2arg1, vd99(0xffffffffffffffffffffffffffffffffffffffff)
    0xdb4: MSTORE vd9d(0x0), vdb2
    0xdb5: vdb5 = SHA3 vd9d(0x0), vda7(0x40)
    0xdb6: vdb6 = SLOAD vdb5
    0xdb7: vdb7(0xdc0) = CONST 
    0xdbc: vdbc(0xe1c) = CONST 
    0xdbf: vdbf_0 = CALLPRIVATE vdbc(0xe1c), vcc2arg0, vdb6, vdb7(0xdc0)

    Begin block 0xdc0
    prev=[0xd91], succ=[]
    =================================
    0xdc1: vdc1(0x1) = CONST 
    0xdc3: vdc3(0xa0) = CONST 
    0xdc5: vdc5(0x2) = CONST 
    0xdc7: vdc7(0x10000000000000000000000000000000000000000) = EXP vdc5(0x2), vdc3(0xa0)
    0xdc8: vdc8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdc7(0x10000000000000000000000000000000000000000), vdc1(0x1)
    0xdcb: vdcb = AND vcc2arg1, vdc8(0xffffffffffffffffffffffffffffffffffffffff)
    0xdcc: vdcc(0x0) = CONST 
    0xdd0: MSTORE vdcc(0x0), vdcb
    0xdd1: vdd1(0x5) = CONST 
    0xdd3: vdd3(0x20) = CONST 
    0xdd5: MSTORE vdd3(0x20), vdd1(0x5)
    0xdd6: vdd6(0x40) = CONST 
    0xddb: vddb = SHA3 vdcc(0x0), vdd6(0x40)
    0xddf: SSTORE vddb, vdbf_0
    0xde3: vde3 = AND vcc2arg2, vdc8(0xffffffffffffffffffffffffffffffffffffffff)
    0xde5: vde5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xe09: ve09 = MLOAD vdd6(0x40)
    0xe0c: MSTORE ve09, vcc2arg0
    0xe0d: ve0d(0x20) = CONST 
    0xe0f: ve0f = ADD ve0d(0x20), ve09
    0xe10: ve10(0x40) = CONST 
    0xe12: ve12 = MLOAD ve10(0x40)
    0xe15: ve15 = SUB ve0f, ve12
    0xe17: LOG3 ve12, ve15, vde5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vde3, vdcb
    0xe1b: RETURNPRIVATE vcc2arg3

}

function 0xe1c(ve1carg0, ve1carg1, ve1carg2) private {
    Begin block 0xe1c
    prev=[], succ=[0xe2c, 0xe31]
    =================================
    0xe1d: ve1d(0x0) = CONST 
    0xe21: ve21 = ADD ve1carg0, ve1carg1
    0xe24: ve24 = LT ve21, ve1carg1
    0xe26: ve26 = ISZERO ve24
    0xe28: ve28(0xe31) = CONST 
    0xe2b: JUMPI ve28(0xe31), ve24

    Begin block 0xe2c
    prev=[0xe1c], succ=[0xe31]
    =================================
    0xe2f: ve2f = LT ve21, ve1carg0
    0xe30: ve30 = ISZERO ve2f
    0x81ee: v81ee(0xe31) = CONST 
    0x820e: JUMP v81ee(0xe31)

    Begin block 0xe31
    prev=[0xe1c, 0xe2c], succ=[0xe38, 0xe39]
    =================================
    0xe31_0x0: ve31_0 = PHI ve26, ve30
    0xe32: ve32 = ISZERO ve31_0
    0xe33: ve33 = ISZERO ve32
    0xe34: ve34(0xe39) = CONST 
    0xe37: JUMPI ve34(0xe39), ve33

    Begin block 0xe38
    prev=[0xe31], succ=[]
    =================================
    0xe38: THROW 

    Begin block 0xe39
    prev=[0xe31], succ=[]
    =================================
    0xe3f: RETURNPRIVATE ve1carg2, ve21

}

function 0xe40(ve40arg0, ve40arg1, ve40arg2, ve40arg3) private {
    Begin block 0xe40
    prev=[], succ=[0xe71, 0xe81]
    =================================
    0xe43: ve43 = SLOAD ve40arg2
    0xe44: ve44(0x1) = CONST 
    0xe47: ve47(0x1) = CONST 
    0xe49: ve49 = AND ve47(0x1), ve43
    0xe4a: ve4a = ISZERO ve49
    0xe4b: ve4b(0x100) = CONST 
    0xe4e: ve4e = MUL ve4b(0x100), ve4a
    0xe4f: ve4f = SUB ve4e, ve44(0x1)
    0xe50: ve50 = AND ve4f, ve43
    0xe51: ve51(0x2) = CONST 
    0xe54: ve54 = DIV ve50, ve51(0x2)
    0xe56: ve56(0x0) = CONST 
    0xe58: MSTORE ve56(0x0), ve40arg2
    0xe59: ve59(0x20) = CONST 
    0xe5b: ve5b(0x0) = CONST 
    0xe5d: ve5d = SHA3 ve5b(0x0), ve59(0x20)
    0xe5f: ve5f(0x1f) = CONST 
    0xe61: ve61 = ADD ve5f(0x1f), ve54
    0xe62: ve62(0x20) = CONST 
    0xe65: ve65 = DIV ve61, ve62(0x20)
    0xe67: ve67 = ADD ve5d, ve65
    0xe6a: ve6a(0x1f) = CONST 
    0xe6c: ve6c = LT ve6a(0x1f), ve40arg0
    0xe6d: ve6d(0xe81) = CONST 
    0xe70: JUMPI ve6d(0xe81), ve6c

    Begin block 0xe71
    prev=[0xe40], succ=[0xeae]
    =================================
    0xe72: ve72 = MLOAD ve40arg1
    0xe73: ve73(0xff) = CONST 
    0xe75: ve75(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT ve73(0xff)
    0xe76: ve76 = AND ve75(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), ve72
    0xe79: ve79 = ADD ve40arg0, ve40arg0
    0xe7a: ve7a = OR ve79, ve76
    0xe7c: SSTORE ve40arg2, ve7a
    0xe7d: ve7d(0xeae) = CONST 
    0xe80: JUMP ve7d(0xeae)

    Begin block 0xeae
    prev=[0xe81, 0xe93, 0xe71], succ=[0x16a06]
    =================================
    0xeae_0x1: veae_1 = PHI ve5d, vea8
    0xeb0: veb0(0x16a06) = CONST 
    0xeb6: veb6(0xebe) = CONST 
    0xeb9: veb9_0 = CALLPRIVATE veb6(0xebe), veae_1, ve67, veb0(0x16a06)

    Begin block 0x16a06
    prev=[0xeae], succ=[]
    =================================
    0x16a09: RETURNPRIVATE ve40arg3, ve40arg2

    Begin block 0xe81
    prev=[0xe40], succ=[0xe90, 0xeae]
    =================================
    0xe84: ve84 = ADD ve40arg0, ve40arg0
    0xe85: ve85(0x1) = CONST 
    0xe87: ve87 = ADD ve85(0x1), ve84
    0xe89: SSTORE ve40arg2, ve87
    0xe8b: ve8b = ISZERO ve40arg0
    0xe8c: ve8c(0xeae) = CONST 
    0xe8f: JUMPI ve8c(0xeae), ve8b

    Begin block 0xe90
    prev=[0xe81], succ=[0xe93]
    =================================
    0xe92: ve92 = ADD ve40arg1, ve40arg0
    0x8bee: v8bee(0xe93) = CONST 
    0x8c0e: JUMP v8bee(0xe93)

    Begin block 0xe93
    prev=[0xe90, 0xe9c], succ=[0xe9c, 0xeae]
    =================================
    0xe93_0x2: ve93_2 = PHI vea3, ve40arg1
    0xe96: ve96 = GT ve92, ve93_2
    0xe97: ve97 = ISZERO ve96
    0xe98: ve98(0xeae) = CONST 
    0xe9b: JUMPI ve98(0xeae), ve97

    Begin block 0xe9c
    prev=[0xe93], succ=[0xe93]
    =================================
    0xe9c_0x1: ve9c_1 = PHI ve5d, vea8
    0xe9c_0x2: ve9c_2 = PHI vea3, ve40arg1
    0xe9d: ve9d = MLOAD ve9c_2
    0xe9f: SSTORE ve9c_1, ve9d
    0xea1: vea1(0x20) = CONST 
    0xea3: vea3 = ADD vea1(0x20), ve9c_2
    0xea6: vea6(0x1) = CONST 
    0xea8: vea8 = ADD vea6(0x1), ve9c_1
    0xeaa: veaa(0xe93) = CONST 
    0xead: JUMP veaa(0xe93)

}

function 0xebe(vebearg0, vebearg1, vebearg2) private {
    Begin block 0xebe
    prev=[], succ=[0xed8]
    =================================
    0xebf: vebf(0xed8) = CONST 
    0x95ee: v95ee(0xec4) = CONST 
    0x960e: v960e_0 = CALLPRIVATE v95ee(0xec4), vebearg0, vebearg1, vebf(0xed8)

    Begin block 0xed8
    prev=[0xebe], succ=[]
    =================================
    0xeda: RETURNPRIVATE vebearg2, v960e_0

}

function 0xec4(vec4arg0, vec4arg1, vec4arg2) private {
    Begin block 0xec4
    prev=[0xecd], succ=[0xecd, 0x16a29]
    =================================
    0xec4_0x0: vec4_0 = PHI ved3, vec4arg0
    0xec7: vec7 = GT vec4arg1, vec4_0
    0xec8: vec8 = ISZERO vec7
    0xec9: vec9(0x16a29) = CONST 
    0xecc: JUMPI vec9(0x16a29), vec8

    Begin block 0xecd
    prev=[0xec4], succ=[0xec4]
    =================================
    0xecd: vecd(0x0) = CONST 
    0xecd_0x0: vecd_0 = PHI ved3, vec4arg0
    0xed0: SSTORE vecd_0, vecd(0x0)
    0xed1: ved1(0x1) = CONST 
    0xed3: ved3 = ADD ved1(0x1), vecd_0
    0xed4: ved4(0xec4) = CONST 
    0xed7: JUMP ved4(0xec4)

    Begin block 0xec4
    prev=[0xecd], succ=[0xecd, 0x16a29]
    =================================
    0xec4_0x0: vec4_0 = PHI ved3, vec4arg0
    0xec7: vec7 = GT vec4arg1, vec4_0
    0xec8: vec8 = ISZERO vec7
    0xec9: vec9(0x16a29) = CONST 
    0xecc: JUMPI vec9(0x16a29), vec8

    Begin block 0x16a29
    prev=[0xec4], succ=[]
    =================================
    0x16a2c: RETURNPRIVATE vec4arg2, vec4arg1

}

