// ---- Gigahorse recovered facts ----
// Contract: b05_contract_025
// Public functions (14):
//   Price()  [0x9dfde201]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeOwner(address)  [0xa6f9dae1]
//   confirmOwner()  [0xbd9b6d86]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// Access-guarded functions (4):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   confirmOwner() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x4
//   transferFrom(address,address,uint256) guarded by 0x3
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2a664]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x21a64: v21a64(0x2a664) = CONST 
    0x21a84: JUMPI v21a64(0x2a664), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2b064]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x22464: v22464(0x2b064) = CONST 
    0x22484: JUMPI v22464(0x2b064), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2ba64]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x22e64: v22e64(0x2ba64) = CONST 
    0x22e84: JUMPI v22e64(0x2ba64), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2c464]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x23864: v23864(0x2c464) = CONST 
    0x23884: JUMPI v23864(0x2c464), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2ce64]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x24264: v24264(0x2ce64) = CONST 
    0x24284: JUMPI v24264(0x2ce64), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2d864]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x24c64: v24c64(0x2d864) = CONST 
    0x24c84: JUMPI v24c64(0x2d864), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2e264]
    =================================
    0x6d: v6d(0x70a08231) = CONST 
    0x72: v72 = EQ v6d(0x70a08231), v34
    0x25664: v25664(0x2e264) = CONST 
    0x25684: JUMPI v25664(0x2e264), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2ec64]
    =================================
    0x78: v78(0x8da5cb5b) = CONST 
    0x7d: v7d = EQ v78(0x8da5cb5b), v34
    0x26064: v26064(0x2ec64) = CONST 
    0x26084: JUMPI v26064(0x2ec64), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2f664]
    =================================
    0x83: v83(0x95d89b41) = CONST 
    0x88: v88 = EQ v83(0x95d89b41), v34
    0x26a64: v26a64(0x2f664) = CONST 
    0x26a84: JUMPI v26a64(0x2f664), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x30064]
    =================================
    0x8e: v8e(0x9dfde201) = CONST 
    0x93: v93 = EQ v8e(0x9dfde201), v34
    0x27464: v27464(0x30064) = CONST 
    0x27484: JUMPI v27464(0x30064), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x30a64]
    =================================
    0x99: v99(0xa6f9dae1) = CONST 
    0x9e: v9e = EQ v99(0xa6f9dae1), v34
    0x27e64: v27e64(0x30a64) = CONST 
    0x27e84: JUMPI v27e64(0x30a64), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x31464]
    =================================
    0xa4: va4(0xa9059cbb) = CONST 
    0xa9: va9 = EQ va4(0xa9059cbb), v34
    0x28864: v28864(0x31464) = CONST 
    0x28884: JUMPI v28864(0x31464), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x31e64]
    =================================
    0xaf: vaf(0xbd9b6d86) = CONST 
    0xb4: vb4 = EQ vaf(0xbd9b6d86), v34
    0x29264: v29264(0x31e64) = CONST 
    0x29284: JUMPI v29264(0x31e64), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0x2a664, 0x32864]
    =================================
    0xba: vba(0xdd62ed3e) = CONST 
    0xbf: vbf = EQ vba(0xdd62ed3e), v34
    0x29c64: v29c64(0x32864) = CONST 
    0x29c84: JUMPI v29c64(0x32864), vbf

    Begin block 0x2a664
    prev=[0x0, 0xb9], succ=[]
    =================================
    0x2a684: v2a684(0xc4) = CONST 
    0x2a6a4: CALLPRIVATE v2a684(0xc4)

    Begin block 0x32864
    prev=[0xb9], succ=[]
    =================================
    0x32884: v32884(0x31a) = CONST 
    0x328a4: CALLPRIVATE v32884(0x31a)

    Begin block 0x31e64
    prev=[0xae], succ=[]
    =================================
    0x31e84: v31e84(0x305) = CONST 
    0x31ea4: CALLPRIVATE v31e84(0x305)

    Begin block 0x31464
    prev=[0xa3], succ=[]
    =================================
    0x31484: v31484(0x2e1) = CONST 
    0x314a4: CALLPRIVATE v31484(0x2e1)

    Begin block 0x30a64
    prev=[0x98], succ=[]
    =================================
    0x30a84: v30a84(0x2c0) = CONST 
    0x30aa4: CALLPRIVATE v30a84(0x2c0)

    Begin block 0x30064
    prev=[0x8d], succ=[]
    =================================
    0x30084: v30084(0x2ab) = CONST 
    0x300a4: CALLPRIVATE v30084(0x2ab)

    Begin block 0x2f664
    prev=[0x82], succ=[]
    =================================
    0x2f684: v2f684(0x296) = CONST 
    0x2f6a4: CALLPRIVATE v2f684(0x296)

    Begin block 0x2ec64
    prev=[0x77], succ=[]
    =================================
    0x2ec84: v2ec84(0x265) = CONST 
    0x2eca4: CALLPRIVATE v2ec84(0x265)

    Begin block 0x2e264
    prev=[0x6c], succ=[]
    =================================
    0x2e284: v2e284(0x244) = CONST 
    0x2e2a4: CALLPRIVATE v2e284(0x244)

    Begin block 0x2d864
    prev=[0x61], succ=[]
    =================================
    0x2d884: v2d884(0x219) = CONST 
    0x2d8a4: CALLPRIVATE v2d884(0x219)

    Begin block 0x2ce64
    prev=[0x56], succ=[]
    =================================
    0x2ce84: v2ce84(0x1db) = CONST 
    0x2cea4: CALLPRIVATE v2ce84(0x1db)

    Begin block 0x2c464
    prev=[0x4b], succ=[]
    =================================
    0x2c484: v2c484(0x1b4) = CONST 
    0x2c4a4: CALLPRIVATE v2c484(0x1b4)

    Begin block 0x2ba64
    prev=[0x40], succ=[]
    =================================
    0x2ba84: v2ba84(0x190) = CONST 
    0x2baa4: CALLPRIVATE v2ba84(0x190)

    Begin block 0x2b064
    prev=[0xd], succ=[]
    =================================
    0x2b084: v2b084(0x106) = CONST 
    0x2b0a4: CALLPRIVATE v2b084(0x106)

}

function name()() public {
    Begin block 0x106
    prev=[], succ=[0x10e, 0x112]
    =================================
    0x107: v107 = CALLVALUE 
    0x109: v109 = ISZERO v107
    0x10a: v10a(0x112) = CONST 
    0x10d: JUMPI v10a(0x112), v109

    Begin block 0x10e
    prev=[0x106], succ=[]
    =================================
    0x10e: v10e(0x0) = CONST 
    0x111: REVERT v10e(0x0), v10e(0x0)

    Begin block 0x112
    prev=[0x106], succ=[0x534]
    =================================
    0x114: v114(0xd6a5) = CONST 
    0x117: v117(0x534) = CONST 
    0x11a: JUMP v117(0x534)

    Begin block 0x534
    prev=[0x112], succ=[0xd6a5]
    =================================
    0x535: v535(0x40) = CONST 
    0x538: v538 = MLOAD v535(0x40)
    0x53b: v53b = ADD v535(0x40), v538
    0x53e: MSTORE v535(0x40), v53b
    0x53f: v53f(0xc) = CONST 
    0x542: MSTORE v538, v53f(0xc)
    0x543: v543(0x4649525354204452495645520000000000000000000000000000000000000000) = CONST 
    0x564: v564(0x20) = CONST 
    0x567: v567 = ADD v538, v564(0x20)
    0x568: MSTORE v567, v543(0x4649525354204452495645520000000000000000000000000000000000000000)
    0x56a: JUMP v114(0xd6a5)

    Begin block 0xd6a5
    prev=[0x534], succ=[0x13d0x106]
    =================================
    0xd6a6: vd6a6(0x40) = CONST 
    0xd6a9: vd6a9 = MLOAD vd6a6(0x40)
    0xd6aa: vd6aa(0x20) = CONST 
    0xd6ae: MSTORE vd6a9, vd6aa(0x20)
    0xd6b0: vd6b0 = MLOAD v538
    0xd6b3: vd6b3 = ADD vd6a9, vd6aa(0x20)
    0xd6b4: MSTORE vd6b3, vd6b0
    0xd6b6: vd6b6 = MLOAD v538
    0xd6bd: vd6bd = ADD vd6a9, vd6a6(0x40)
    0xd6c0: vd6c0 = ADD v538, vd6aa(0x20)
    0xd6c5: vd6c5(0x0) = CONST 
    0xf09c: vf09c(0x13d) = CONST 
    0xf0bc: JUMP vf09c(0x13d)

    Begin block 0x13d0x106
    prev=[0xd6a5, 0x1460x106], succ=[0x1550x106, 0x1460x106]
    =================================
    0x13d0x106_0x0: v13d106_0 = PHI vd6c5(0x0), v106150
    0x1400x106: v106140 = LT v13d106_0, vd6b6
    0x1410x106: v106141 = ISZERO v106140
    0x1420x106: v106142(0x155) = CONST 
    0x1450x106: JUMPI v106142(0x155), v106141

    Begin block 0x1550x106
    prev=[0x13d0x106], succ=[0x1820x106, 0x1690x106]
    =================================
    0x15e0x106: v10615e = ADD vd6b6, vd6bd
    0x1600x106: v106160(0x1f) = CONST 
    0x1620x106: v106162 = AND v106160(0x1f), vd6b6
    0x1640x106: v106164 = ISZERO v106162
    0x1650x106: v106165(0x182) = CONST 
    0x1680x106: JUMPI v106165(0x182), v106164

    Begin block 0x1820x106
    prev=[0x1690x106, 0x1550x106], succ=[]
    =================================
    0x1820x106_0x1: v182106_1 = PHI v10615e, v10617f
    0x1880x106: v106188(0x40) = CONST 
    0x18a0x106: v10618a = MLOAD v106188(0x40)
    0x18d0x106: v10618d = SUB v182106_1, v10618a
    0x18f0x106: RETURN v10618a, v10618d

    Begin block 0x1690x106
    prev=[0x1550x106], succ=[0x1820x106]
    =================================
    0x16b0x106: v10616b = SUB v10615e, v106162
    0x16d0x106: v10616d = MLOAD v10616b
    0x16e0x106: v10616e(0x1) = CONST 
    0x1710x106: v106171(0x20) = CONST 
    0x1730x106: v106173 = SUB v106171(0x20), v106162
    0x1740x106: v106174(0x100) = CONST 
    0x1770x106: v106177 = EXP v106174(0x100), v106173
    0x1780x106: v106178 = SUB v106177, v10616e(0x1)
    0x1790x106: v106179 = NOT v106178
    0x17a0x106: v10617a = AND v106179, v10616d
    0x17c0x106: MSTORE v10616b, v10617a
    0x17d0x106: v10617d(0x20) = CONST 
    0x17f0x106: v10617f = ADD v10617d(0x20), v10616b
    0x25120x106: v1062512(0x182) = CONST 
    0x25320x106: JUMP v1062512(0x182)

    Begin block 0x1460x106
    prev=[0x13d0x106], succ=[0x13d0x106]
    =================================
    0x1460x106_0x0: v146106_0 = PHI vd6c5(0x0), v106150
    0x1480x106: v106148 = ADD v146106_0, vd6c0
    0x1490x106: v106149 = MLOAD v106148
    0x14c0x106: v10614c = ADD v146106_0, vd6bd
    0x14d0x106: MSTORE v10614c, v106149
    0x14e0x106: v10614e(0x20) = CONST 
    0x1500x106: v106150 = ADD v10614e(0x20), v146106_0
    0x1510x106: v106151(0x13d) = CONST 
    0x1540x106: JUMP v106151(0x13d)

}

function approve(address,uint256)() public {
    Begin block 0x190
    prev=[], succ=[0x198, 0x19c]
    =================================
    0x191: v191 = CALLVALUE 
    0x193: v193 = ISZERO v191
    0x194: v194(0x19c) = CONST 
    0x197: JUMPI v194(0x19c), v193

    Begin block 0x198
    prev=[0x190], succ=[]
    =================================
    0x198: v198(0x0) = CONST 
    0x19b: REVERT v198(0x0), v198(0x0)

    Begin block 0x19c
    prev=[0x190], succ=[0x56b]
    =================================
    0x19e: v19e(0xf0dc) = CONST 
    0x1a1: v1a1(0x1) = CONST 
    0x1a3: v1a3(0xa0) = CONST 
    0x1a5: v1a5(0x2) = CONST 
    0x1a7: v1a7(0x10000000000000000000000000000000000000000) = EXP v1a5(0x2), v1a3(0xa0)
    0x1a8: v1a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a7(0x10000000000000000000000000000000000000000), v1a1(0x1)
    0x1a9: v1a9(0x4) = CONST 
    0x1ab: v1ab = CALLDATALOAD v1a9(0x4)
    0x1ac: v1ac = AND v1ab, v1a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ad: v1ad(0x24) = CONST 
    0x1af: v1af = CALLDATALOAD v1ad(0x24)
    0x1b0: v1b0(0x56b) = CONST 
    0x1b3: JUMP v1b0(0x56b)

    Begin block 0x56b
    prev=[0x19c], succ=[0xf0dc]
    =================================
    0x56c: v56c = CALLER 
    0x56d: v56d(0x0) = CONST 
    0x571: MSTORE v56d(0x0), v56c
    0x572: v572(0x3) = CONST 
    0x574: v574(0x20) = CONST 
    0x578: MSTORE v574(0x20), v572(0x3)
    0x579: v579(0x40) = CONST 
    0x57d: v57d = SHA3 v56d(0x0), v579(0x40)
    0x57e: v57e(0x1) = CONST 
    0x580: v580(0xa0) = CONST 
    0x582: v582(0x2) = CONST 
    0x584: v584(0x10000000000000000000000000000000000000000) = EXP v582(0x2), v580(0xa0)
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = SUB v584(0x10000000000000000000000000000000000000000), v57e(0x1)
    0x587: v587 = AND v1ac, v585(0xffffffffffffffffffffffffffffffffffffffff)
    0x58a: MSTORE v56d(0x0), v587
    0x58d: MSTORE v574(0x20), v57d
    0x591: v591 = SHA3 v56d(0x0), v579(0x40)
    0x594: SSTORE v591, v1af
    0x596: v596 = MLOAD v579(0x40)
    0x599: MSTORE v596, v1af
    0x59b: v59b = MLOAD v579(0x40)
    0x59f: v59f(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x5c4: v5c4 = SUB v596, v59b
    0x5c7: v5c7 = ADD v574(0x20), v5c4
    0x5c9: LOG3 v59b, v5c7, v59f(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v56c, v587
    0x5cc: JUMP v19e(0xf0dc)

    Begin block 0xf0dc
    prev=[0x56b], succ=[]
    =================================
    0xf0dd: STOP 

}

function totalSupply()() public {
    Begin block 0x1b4
    prev=[], succ=[0x1bc, 0x1c0]
    =================================
    0x1b5: v1b5 = CALLVALUE 
    0x1b7: v1b7 = ISZERO v1b5
    0x1b8: v1b8(0x1c0) = CONST 
    0x1bb: JUMPI v1b8(0x1c0), v1b7

    Begin block 0x1bc
    prev=[0x1b4], succ=[]
    =================================
    0x1bc: v1bc(0x0) = CONST 
    0x1bf: REVERT v1bc(0x0), v1bc(0x0)

    Begin block 0x1c0
    prev=[0x1b4], succ=[0x5cd]
    =================================
    0x1c2: v1c2(0xf0fd) = CONST 
    0x1c5: v1c5(0x5cd) = CONST 
    0x1c8: JUMP v1c5(0x5cd)

    Begin block 0x5cd
    prev=[0x1c0], succ=[0xf0fd]
    =================================
    0x5ce: v5ce(0x2) = CONST 
    0x5d0: v5d0 = SLOAD v5ce(0x2)
    0x5d2: JUMP v1c2(0xf0fd)

    Begin block 0xf0fd
    prev=[0x5cd], succ=[]
    =================================
    0xf0fe: vf0fe(0x40) = CONST 
    0xf101: vf101 = MLOAD vf0fe(0x40)
    0xf104: MSTORE vf101, v5d0
    0xf105: vf105 = MLOAD vf0fe(0x40)
    0xf109: vf109 = SUB vf101, vf105
    0xf10a: vf10a(0x20) = CONST 
    0xf10c: vf10c = ADD vf10a(0x20), vf109
    0xf10e: RETURN vf105, vf10c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1db
    prev=[], succ=[0x1e3, 0x1e7]
    =================================
    0x1dc: v1dc = CALLVALUE 
    0x1de: v1de = ISZERO v1dc
    0x1df: v1df(0x1e7) = CONST 
    0x1e2: JUMPI v1df(0x1e7), v1de

    Begin block 0x1e3
    prev=[0x1db], succ=[]
    =================================
    0x1e3: v1e3(0x0) = CONST 
    0x1e6: REVERT v1e3(0x0), v1e3(0x0)

    Begin block 0x1e7
    prev=[0x1db], succ=[0x5d3]
    =================================
    0x1e9: v1e9(0xf12e) = CONST 
    0x1ec: v1ec(0x1) = CONST 
    0x1ee: v1ee(0xa0) = CONST 
    0x1f0: v1f0(0x2) = CONST 
    0x1f2: v1f2(0x10000000000000000000000000000000000000000) = EXP v1f0(0x2), v1ee(0xa0)
    0x1f3: v1f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f2(0x10000000000000000000000000000000000000000), v1ec(0x1)
    0x1f4: v1f4(0x4) = CONST 
    0x1f6: v1f6 = CALLDATALOAD v1f4(0x4)
    0x1f8: v1f8 = AND v1f3(0xffffffffffffffffffffffffffffffffffffffff), v1f6
    0x1fa: v1fa(0x24) = CONST 
    0x1fc: v1fc = CALLDATALOAD v1fa(0x24)
    0x1fd: v1fd = AND v1fc, v1f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1fe: v1fe(0x44) = CONST 
    0x200: v200 = CALLDATALOAD v1fe(0x44)
    0x201: v201(0x5d3) = CONST 
    0x204: JUMP v201(0x5d3)

    Begin block 0x5d3
    prev=[0x1e7], succ=[0x5e3, 0x5e7]
    =================================
    0x5d4: v5d4(0x0) = CONST 
    0x5d8: v5d8(0x60) = CONST 
    0x5da: v5da(0x64) = CONST 
    0x5dc: v5dc = CALLDATASIZE 
    0x5dd: v5dd = LT v5dc, v5da(0x64)
    0x5de: v5de = ISZERO v5dd
    0x5df: v5df(0x5e7) = CONST 
    0x5e2: JUMPI v5df(0x5e7), v5de

    Begin block 0x5e3
    prev=[0x5d3], succ=[]
    =================================
    0x5e3: v5e3(0x0) = CONST 
    0x5e6: REVERT v5e3(0x0), v5e3(0x0)

    Begin block 0x5e7
    prev=[0x5d3], succ=[0x608, 0x60c]
    =================================
    0x5e8: v5e8(0x1) = CONST 
    0x5ea: v5ea(0xa0) = CONST 
    0x5ec: v5ec(0x2) = CONST 
    0x5ee: v5ee(0x10000000000000000000000000000000000000000) = EXP v5ec(0x2), v5ea(0xa0)
    0x5ef: v5ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ee(0x10000000000000000000000000000000000000000), v5e8(0x1)
    0x5f1: v5f1 = AND v1f8, v5ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f2: v5f2(0x0) = CONST 
    0x5f6: MSTORE v5f2(0x0), v5f1
    0x5f7: v5f7(0x4) = CONST 
    0x5f9: v5f9(0x20) = CONST 
    0x5fb: MSTORE v5f9(0x20), v5f7(0x4)
    0x5fc: v5fc(0x40) = CONST 
    0x5ff: v5ff = SHA3 v5f2(0x0), v5fc(0x40)
    0x600: v600 = SLOAD v5ff
    0x602: v602 = GT v200, v600
    0x603: v603 = ISZERO v602
    0x604: v604(0x60c) = CONST 
    0x607: JUMPI v604(0x60c), v603

    Begin block 0x608
    prev=[0x5e7], succ=[]
    =================================
    0x608: v608(0x0) = CONST 
    0x60b: REVERT v608(0x0), v608(0x0)

    Begin block 0x60c
    prev=[0x5e7], succ=[0x638, 0x63c]
    =================================
    0x60d: v60d(0x1) = CONST 
    0x60f: v60f(0xa0) = CONST 
    0x611: v611(0x2) = CONST 
    0x613: v613(0x10000000000000000000000000000000000000000) = EXP v611(0x2), v60f(0xa0)
    0x614: v614(0xffffffffffffffffffffffffffffffffffffffff) = SUB v613(0x10000000000000000000000000000000000000000), v60d(0x1)
    0x616: v616 = AND v1f8, v614(0xffffffffffffffffffffffffffffffffffffffff)
    0x617: v617(0x0) = CONST 
    0x61b: MSTORE v617(0x0), v616
    0x61c: v61c(0x3) = CONST 
    0x61e: v61e(0x20) = CONST 
    0x622: MSTORE v61e(0x20), v61c(0x3)
    0x623: v623(0x40) = CONST 
    0x627: v627 = SHA3 v617(0x0), v623(0x40)
    0x628: v628 = CALLER 
    0x62a: MSTORE v617(0x0), v628
    0x62d: MSTORE v61e(0x20), v627
    0x62f: v62f = SHA3 v617(0x0), v623(0x40)
    0x630: v630 = SLOAD v62f
    0x632: v632 = GT v200, v630
    0x633: v633 = ISZERO v632
    0x634: v634(0x63c) = CONST 
    0x637: JUMPI v634(0x63c), v633

    Begin block 0x638
    prev=[0x60c], succ=[]
    =================================
    0x638: v638(0x0) = CONST 
    0x63b: REVERT v638(0x0), v638(0x0)

    Begin block 0x63c
    prev=[0x60c], succ=[0x64d, 0x6e6]
    =================================
    0x63d: v63d(0x1) = CONST 
    0x63f: v63f(0xa0) = CONST 
    0x641: v641(0x2) = CONST 
    0x643: v643(0x10000000000000000000000000000000000000000) = EXP v641(0x2), v63f(0xa0)
    0x644: v644(0xffffffffffffffffffffffffffffffffffffffff) = SUB v643(0x10000000000000000000000000000000000000000), v63d(0x1)
    0x646: v646 = AND v1fd, v644(0xffffffffffffffffffffffffffffffffffffffff)
    0x647: v647 = ADDRESS 
    0x648: v648 = EQ v647, v646
    0x649: v649(0x6e6) = CONST 
    0x64c: JUMPI v649(0x6e6), v648

    Begin block 0x64d
    prev=[0x63c], succ=[0x66f, 0x673]
    =================================
    0x64d: v64d(0x1) = CONST 
    0x64f: v64f(0xa0) = CONST 
    0x651: v651(0x2) = CONST 
    0x653: v653(0x10000000000000000000000000000000000000000) = EXP v651(0x2), v64f(0xa0)
    0x654: v654(0xffffffffffffffffffffffffffffffffffffffff) = SUB v653(0x10000000000000000000000000000000000000000), v64d(0x1)
    0x656: v656 = AND v1fd, v654(0xffffffffffffffffffffffffffffffffffffffff)
    0x657: v657(0x0) = CONST 
    0x65b: MSTORE v657(0x0), v656
    0x65c: v65c(0x4) = CONST 
    0x65e: v65e(0x20) = CONST 
    0x660: MSTORE v65e(0x20), v65c(0x4)
    0x661: v661(0x40) = CONST 
    0x664: v664 = SHA3 v657(0x0), v661(0x40)
    0x665: v665 = SLOAD v664
    0x668: v668 = ADD v665, v200
    0x669: v669 = LT v668, v665
    0x66a: v66a = ISZERO v669
    0x66b: v66b(0x673) = CONST 
    0x66e: JUMPI v66b(0x673), v66a

    Begin block 0x66f
    prev=[0x64d], succ=[]
    =================================
    0x66f: v66f(0x0) = CONST 
    0x672: REVERT v66f(0x0), v66f(0x0)

    Begin block 0x673
    prev=[0x64d], succ=[0x910]
    =================================
    0x674: v674(0x1) = CONST 
    0x676: v676(0xa0) = CONST 
    0x678: v678(0x2) = CONST 
    0x67a: v67a(0x10000000000000000000000000000000000000000) = EXP v678(0x2), v676(0xa0)
    0x67b: v67b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v67a(0x10000000000000000000000000000000000000000), v674(0x1)
    0x67e: v67e = AND v1f8, v67b(0xffffffffffffffffffffffffffffffffffffffff)
    0x67f: v67f(0x0) = CONST 
    0x683: MSTORE v67f(0x0), v67e
    0x684: v684(0x4) = CONST 
    0x686: v686(0x20) = CONST 
    0x68a: MSTORE v686(0x20), v684(0x4)
    0x68b: v68b(0x40) = CONST 
    0x68f: v68f = SHA3 v67f(0x0), v68b(0x40)
    0x691: v691 = SLOAD v68f
    0x694: v694 = SUB v691, v200
    0x696: SSTORE v68f, v694
    0x699: v699 = AND v1fd, v67b(0xffffffffffffffffffffffffffffffffffffffff)
    0x69c: MSTORE v67f(0x0), v699
    0x69f: v69f = SHA3 v67f(0x0), v68b(0x40)
    0x6a1: v6a1 = SLOAD v69f
    0x6a3: v6a3 = ADD v200, v6a1
    0x6a5: SSTORE v69f, v6a3
    0x6a8: MSTORE v67f(0x0), v67e
    0x6a9: v6a9(0x3) = CONST 
    0x6ac: MSTORE v686(0x20), v6a9(0x3)
    0x6af: v6af = SHA3 v67f(0x0), v68b(0x40)
    0x6b0: v6b0 = CALLER 
    0x6b2: MSTORE v67f(0x0), v6b0
    0x6b4: MSTORE v686(0x20), v6af
    0x6b8: v6b8 = SHA3 v67f(0x0), v68b(0x40)
    0x6ba: v6ba = SLOAD v6b8
    0x6bd: v6bd = SUB v6ba, v200
    0x6bf: SSTORE v6b8, v6bd
    0x6c1: v6c1 = MLOAD v68b(0x40)
    0x6c4: MSTORE v6c1, v200
    0x6c6: v6c6 = MLOAD v68b(0x40)
    0x6c9: v6c9(0x0) = CONST 
    0x6cc: v6cc = MLOAD v6c9(0x0)
    0x6cd: v6cd(0x20) = CONST 
    0x6cf: v6cf(0xd2f) = CONST 
    0x6d7: MSTORE v6c9(0x0), v6cc
    0x6dc: v6dc = SUB v6c1, v6c6
    0x6df: v6df = ADD v686(0x20), v6dc
    0x6e1: LOG3 v6c6, v6df, v35084(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v67e, v699
    0x6e2: v6e2(0x910) = CONST 
    0x6e5: JUMP v6e2(0x910)
    0x35084: v35084(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x910
    prev=[0x673, 0x90e], succ=[0xf12e]
    =================================
    0x912: v912(0x1) = CONST 
    0x91c: JUMP v1e9(0xf12e)

    Begin block 0xf12e
    prev=[0x910], succ=[]
    =================================
    0xf12f: vf12f(0x40) = CONST 
    0xf132: vf132 = MLOAD vf12f(0x40)
    0xf134: vf134 = ISZERO v912(0x1)
    0xf135: vf135 = ISZERO vf134
    0xf137: MSTORE vf132, vf135
    0xf138: vf138 = MLOAD vf12f(0x40)
    0xf13c: vf13c = SUB vf132, vf138
    0xf13d: vf13d(0x20) = CONST 
    0xf13f: vf13f = ADD vf13d(0x20), vf13c
    0xf141: RETURN vf138, vf13f

    Begin block 0x6e6
    prev=[0x63c], succ=[0x719]
    =================================
    0x6e7: v6e7(0x1) = CONST 
    0x6e9: v6e9(0xa0) = CONST 
    0x6eb: v6eb(0x2) = CONST 
    0x6ed: v6ed(0x10000000000000000000000000000000000000000) = EXP v6eb(0x2), v6e9(0xa0)
    0x6ee: v6ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ed(0x10000000000000000000000000000000000000000), v6e7(0x1)
    0x6f0: v6f0 = AND v1f8, v6ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x6f1: v6f1(0x0) = CONST 
    0x6f5: MSTORE v6f1(0x0), v6f0
    0x6f6: v6f6(0x4) = CONST 
    0x6f8: v6f8(0x20) = CONST 
    0x6fa: MSTORE v6f8(0x20), v6f6(0x4)
    0x6fb: v6fb(0x40) = CONST 
    0x6fe: v6fe = SHA3 v6f1(0x0), v6fb(0x40)
    0x700: v700 = SLOAD v6fe
    0x703: v703 = SUB v700, v200
    0x705: SSTORE v6fe, v703
    0x706: v706(0x6) = CONST 
    0x708: v708 = SLOAD v706(0x6)
    0x709: v709(0x719) = CONST 
    0x70f: v70f(0xffffffff) = CONST 
    0x714: v714(0xcfc) = CONST 
    0x717: v717(0xcfc) = AND v714(0xcfc), v70f(0xffffffff)
    0x718: v718_0 = CALLPRIVATE v717(0xcfc), v708, v200, v709(0x719)

    Begin block 0x719
    prev=[0x6e6], succ=[0x725, 0x729]
    =================================
    0x71c: v71c = ADDRESS 
    0x71d: v71d = BALANCE v71c
    0x71f: v71f = GT v718_0, v71d
    0x720: v720 = ISZERO v71f
    0x721: v721(0x729) = CONST 
    0x724: JUMPI v721(0x729), v720

    Begin block 0x725
    prev=[0x719], succ=[]
    =================================
    0x725: v725(0x0) = CONST 
    0x728: REVERT v725(0x0), v725(0x0)

    Begin block 0x729
    prev=[0x719], succ=[0x734, 0x7f7]
    =================================
    0x72b: v72b(0x2) = CONST 
    0x72d: v72d = SLOAD v72b(0x2)
    0x72e: v72e = GT v72d, v200
    0x72f: v72f = ISZERO v72e
    0x730: v730(0x7f7) = CONST 
    0x733: JUMPI v730(0x7f7), v72f

    Begin block 0x734
    prev=[0x729], succ=[0x756]
    =================================
    0x734: v734(0x756) = CONST 
    0x737: v737(0x2) = CONST 
    0x739: v739 = SLOAD v737(0x2)
    0x73a: v73a(0x5) = CONST 
    0x73c: v73c = SLOAD v73a(0x5)
    0x73d: v73d = ADDRESS 
    0x73e: v73e(0x1) = CONST 
    0x740: v740(0xa0) = CONST 
    0x742: v742(0x2) = CONST 
    0x744: v744(0x10000000000000000000000000000000000000000) = EXP v742(0x2), v740(0xa0)
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = SUB v744(0x10000000000000000000000000000000000000000), v73e(0x1)
    0x746: v746 = AND v745(0xffffffffffffffffffffffffffffffffffffffff), v73d
    0x747: v747 = BALANCE v746
    0x748: v748 = SUB v747, v73c
    0x749: v749(0xce0) = CONST 
    0x74f: v74f(0xffffffff) = CONST 
    0x754: v754(0xce0) = AND v74f(0xffffffff), v749(0xce0)
    0x755: v755_0 = CALLPRIVATE v754(0xce0), v739, v748, v734(0x756)

    Begin block 0x756
    prev=[0x734], succ=[0x77a]
    =================================
    0x757: v757(0x5) = CONST 
    0x75a: v75a = SLOAD v757(0x5)
    0x75d: v75d = SUB v75a, v718_0
    0x75f: SSTORE v757(0x5), v75d
    0x760: v760(0x2) = CONST 
    0x763: v763 = SLOAD v760(0x2)
    0x766: v766 = SUB v763, v200
    0x768: SSTORE v760(0x2), v766
    0x76b: v76b(0x77a) = CONST 
    0x770: v770(0xffffffff) = CONST 
    0x775: v775(0xcfc) = CONST 
    0x778: v778(0xcfc) = AND v775(0xcfc), v770(0xffffffff)
    0x779: v779_0 = CALLPRIVATE v778(0xcfc), v200, v755_0, v76b(0x77a)

    Begin block 0x77a
    prev=[0x756], succ=[0x798]
    =================================
    0x77b: v77b(0x5) = CONST 
    0x77e: v77e = SLOAD v77b(0x5)
    0x781: v781 = ADD v779_0, v77e
    0x785: SSTORE v77b(0x5), v781
    0x786: v786(0x2) = CONST 
    0x788: v788 = SLOAD v786(0x2)
    0x789: v789(0x798) = CONST 
    0x78e: v78e(0xffffffff) = CONST 
    0x793: v793(0xce0) = CONST 
    0x796: v796(0xce0) = AND v793(0xce0), v78e(0xffffffff)
    0x797: v797_0 = CALLPRIVATE v796(0xce0), v788, v781, v789(0x798)

    Begin block 0x798
    prev=[0x77a], succ=[0x7f7]
    =================================
    0x799: v799(0x6) = CONST 
    0x79b: SSTORE v799(0x6), v797_0
    0x79c: v79c(0x40) = CONST 
    0x79f: v79f = MLOAD v79c(0x40)
    0x7a2: MSTORE v79f, v200
    0x7a4: v7a4 = MLOAD v79c(0x40)
    0x7a5: v7a5(0x1) = CONST 
    0x7a7: v7a7(0xa0) = CONST 
    0x7a9: v7a9(0x2) = CONST 
    0x7ab: v7ab(0x10000000000000000000000000000000000000000) = EXP v7a9(0x2), v7a7(0xa0)
    0x7ac: v7ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ab(0x10000000000000000000000000000000000000000), v7a5(0x1)
    0x7af: v7af = AND v1fd, v7ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b3: v7b3 = AND v1f8, v7ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b5: v7b5(0x0) = CONST 
    0x7b8: v7b8 = MLOAD v7b5(0x0)
    0x7b9: v7b9(0x20) = CONST 
    0x7bb: v7bb(0xd2f) = CONST 
    0x7c3: MSTORE v7b5(0x0), v7b8
    0x7c7: v7c7 = SUB v79f, v7a4
    0x7c8: v7c8(0x20) = CONST 
    0x7ca: v7ca = ADD v7c8(0x20), v7c7
    0x7cc: LOG3 v7a4, v7ca, v36484(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7b3, v7af
    0x7cd: v7cd(0x1) = CONST 
    0x7cf: v7cf(0xa0) = CONST 
    0x7d1: v7d1(0x2) = CONST 
    0x7d3: v7d3(0x10000000000000000000000000000000000000000) = EXP v7d1(0x2), v7cf(0xa0)
    0x7d4: v7d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d3(0x10000000000000000000000000000000000000000), v7cd(0x1)
    0x7d6: v7d6 = AND v1f8, v7d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x7d7: v7d7(0x0) = CONST 
    0x7db: MSTORE v7d7(0x0), v7d6
    0x7dc: v7dc(0x3) = CONST 
    0x7de: v7de(0x20) = CONST 
    0x7e2: MSTORE v7de(0x20), v7dc(0x3)
    0x7e3: v7e3(0x40) = CONST 
    0x7e7: v7e7 = SHA3 v7d7(0x0), v7e3(0x40)
    0x7e8: v7e8 = CALLER 
    0x7ea: MSTORE v7d7(0x0), v7e8
    0x7ed: MSTORE v7de(0x20), v7e7
    0x7ef: v7ef = SHA3 v7d7(0x0), v7e3(0x40)
    0x7f1: v7f1 = SLOAD v7ef
    0x7f4: v7f4 = SUB v7f1, v200
    0x7f6: SSTORE v7ef, v7f4
    0x2f12: v2f12(0x7f7) = CONST 
    0x2f32: JUMP v2f12(0x7f7)
    0x36484: v36484(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x7f7
    prev=[0x729, 0x798], succ=[0x802, 0x8d8]
    =================================
    0x7f9: v7f9(0x2) = CONST 
    0x7fb: v7fb = SLOAD v7f9(0x2)
    0x7fc: v7fc = EQ v7fb, v200
    0x7fd: v7fd = ISZERO v7fc
    0x7fe: v7fe(0x8d8) = CONST 
    0x801: JUMPI v7fe(0x8d8), v7fd

    Begin block 0x802
    prev=[0x7f7], succ=[0x80e, 0x80f]
    =================================
    0x802: v802(0x2) = CONST 
    0x804: v804 = SLOAD v802(0x2)
    0x805: v805 = ADDRESS 
    0x806: v806 = BALANCE v805
    0x808: v808 = ISZERO v804
    0x809: v809 = ISZERO v808
    0x80a: v80a(0x80f) = CONST 
    0x80d: JUMPI v80a(0x80f), v809

    Begin block 0x80e
    prev=[0x802], succ=[]
    =================================
    0x80e: THROW 

    Begin block 0x80f
    prev=[0x802], succ=[0x10ca0]
    =================================
    0x810: v810 = DIV v806, v804
    0x811: v811(0x6) = CONST 
    0x815: SSTORE v811(0x6), v810
    0x816: v816(0x839) = CONST 
    0x81a: v81a(0x64) = CONST 
    0x81d: v81d(0x10ca0) = CONST 
    0x821: v821(0x65) = CONST 
    0x823: v823(0xffffffff) = CONST 
    0x828: v828(0xcfc) = CONST 
    0x82b: v82b(0xcfc) = AND v828(0xcfc), v823(0xffffffff)
    0x82c: v82c_0 = CALLPRIVATE v82b(0xcfc), v821(0x65), v810, v81d(0x10ca0)

    Begin block 0x10ca0
    prev=[0x80f], succ=[0x839]
    =================================
    0x10ca2: v10ca2(0xffffffff) = CONST 
    0x10ca7: v10ca7(0xce0) = CONST 
    0x10caa: v10caa(0xce0) = AND v10ca7(0xce0), v10ca2(0xffffffff)
    0x10cab: v10cab_0 = CALLPRIVATE v10caa(0xce0), v81a(0x64), v82c_0, v816(0x839)

    Begin block 0x839
    prev=[0x10ca0], succ=[0x8cd, 0x8d6]
    =================================
    0x83a: v83a(0x6) = CONST 
    0x83c: SSTORE v83a(0x6), v10cab_0
    0x83d: v83d(0x0) = CONST 
    0x83f: v83f(0x2) = CONST 
    0x843: SSTORE v83f(0x2), v83d(0x0)
    0x844: v844(0x5) = CONST 
    0x846: SSTORE v844(0x5), v83d(0x0)
    0x847: v847(0x40) = CONST 
    0x84a: v84a = MLOAD v847(0x40)
    0x84d: MSTORE v84a, v200
    0x84f: v84f = MLOAD v847(0x40)
    0x850: v850(0x1) = CONST 
    0x852: v852(0xa0) = CONST 
    0x854: v854(0x2) = CONST 
    0x856: v856(0x10000000000000000000000000000000000000000) = EXP v854(0x2), v852(0xa0)
    0x857: v857(0xffffffffffffffffffffffffffffffffffffffff) = SUB v856(0x10000000000000000000000000000000000000000), v850(0x1)
    0x85a: v85a = AND v1fd, v857(0xffffffffffffffffffffffffffffffffffffffff)
    0x85e: v85e = AND v1f8, v857(0xffffffffffffffffffffffffffffffffffffffff)
    0x860: v860(0x0) = CONST 
    0x863: v863 = MLOAD v860(0x0)
    0x864: v864(0x20) = CONST 
    0x866: v866(0xd2f) = CONST 
    0x86e: MSTORE v860(0x0), v863
    0x872: v872 = SUB v84a, v84f
    0x873: v873(0x20) = CONST 
    0x875: v875 = ADD v873(0x20), v872
    0x877: LOG3 v84f, v875, v37884(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v85e, v85a
    0x878: v878(0x1) = CONST 
    0x87a: v87a(0xa0) = CONST 
    0x87c: v87c(0x2) = CONST 
    0x87e: v87e(0x10000000000000000000000000000000000000000) = EXP v87c(0x2), v87a(0xa0)
    0x87f: v87f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v87e(0x10000000000000000000000000000000000000000), v878(0x1)
    0x882: v882 = AND v1f8, v87f(0xffffffffffffffffffffffffffffffffffffffff)
    0x883: v883(0x0) = CONST 
    0x887: MSTORE v883(0x0), v882
    0x888: v888(0x3) = CONST 
    0x88a: v88a(0x20) = CONST 
    0x88e: MSTORE v88a(0x20), v888(0x3)
    0x88f: v88f(0x40) = CONST 
    0x893: v893 = SHA3 v883(0x0), v88f(0x40)
    0x894: v894 = CALLER 
    0x896: MSTORE v883(0x0), v894
    0x899: MSTORE v88a(0x20), v893
    0x89c: v89c = SHA3 v883(0x0), v88f(0x40)
    0x89e: v89e = SLOAD v89c
    0x8a1: v8a1 = SUB v89e, v200
    0x8a3: SSTORE v89c, v8a1
    0x8a5: v8a5 = SLOAD v883(0x0)
    0x8a7: v8a7 = MLOAD v88f(0x40)
    0x8a9: v8a9 = AND v87f(0xffffffffffffffffffffffffffffffffffffffff), v8a5
    0x8ab: v8ab = ADDRESS 
    0x8ac: v8ac = BALANCE v8ab
    0x8af: v8af = SUB v8ac, v718_0
    0x8b1: v8b1 = ISZERO v8af
    0x8b2: v8b2(0x8fc) = CONST 
    0x8b5: v8b5 = MUL v8b2(0x8fc), v8b1
    0x8c0: v8c0 = CALL v8b5, v8a9, v8af, v8a7, v883(0x0), v8a7, v883(0x0)
    0x8c6: v8c6 = ISZERO v8c0
    0x8c8: v8c8 = ISZERO v8c6
    0x8c9: v8c9(0x8d6) = CONST 
    0x8cc: JUMPI v8c9(0x8d6), v8c8
    0x37884: v37884(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x8cd
    prev=[0x839], succ=[]
    =================================
    0x8cd: v8cd = RETURNDATASIZE 
    0x8ce: v8ce(0x0) = CONST 
    0x8d1: RETURNDATACOPY v8ce(0x0), v8ce(0x0), v8cd
    0x8d2: v8d2 = RETURNDATASIZE 
    0x8d3: v8d3(0x0) = CONST 
    0x8d5: REVERT v8d3(0x0), v8d2

    Begin block 0x8d6
    prev=[0x839], succ=[0x8d8]
    =================================
    0x3912: v3912(0x8d8) = CONST 
    0x3932: JUMP v3912(0x8d8)

    Begin block 0x8d8
    prev=[0x7f7, 0x8d6], succ=[0x905, 0x90e]
    =================================
    0x8d9: v8d9(0x40) = CONST 
    0x8db: v8db = MLOAD v8d9(0x40)
    0x8dc: v8dc(0x1) = CONST 
    0x8de: v8de(0xa0) = CONST 
    0x8e0: v8e0(0x2) = CONST 
    0x8e2: v8e2(0x10000000000000000000000000000000000000000) = EXP v8e0(0x2), v8de(0xa0)
    0x8e3: v8e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e2(0x10000000000000000000000000000000000000000), v8dc(0x1)
    0x8e5: v8e5 = AND v1f8, v8e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e8: v8e8 = ISZERO v718_0
    0x8e9: v8e9(0x8fc) = CONST 
    0x8ec: v8ec = MUL v8e9(0x8fc), v8e8
    0x8f0: v8f0(0x0) = CONST 
    0x8f8: v8f8 = CALL v8ec, v8e5, v718_0, v8db, v8f0(0x0), v8db, v8f0(0x0)
    0x8fe: v8fe = ISZERO v8f8
    0x900: v900 = ISZERO v8fe
    0x901: v901(0x90e) = CONST 
    0x904: JUMPI v901(0x90e), v900

    Begin block 0x905
    prev=[0x8d8], succ=[]
    =================================
    0x905: v905 = RETURNDATASIZE 
    0x906: v906(0x0) = CONST 
    0x909: RETURNDATACOPY v906(0x0), v906(0x0), v905
    0x90a: v90a = RETURNDATASIZE 
    0x90b: v90b(0x0) = CONST 
    0x90d: REVERT v90b(0x0), v90a

    Begin block 0x90e
    prev=[0x8d8], succ=[0x910]
    =================================
    0x4312: v4312(0x910) = CONST 
    0x4332: JUMP v4312(0x910)

}

function decimals()() public {
    Begin block 0x219
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21a: v21a = CALLVALUE 
    0x21c: v21c = ISZERO v21a
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x219], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x219], succ=[0x91d]
    =================================
    0x227: v227(0x22e) = CONST 
    0x22a: v22a(0x91d) = CONST 
    0x22d: JUMP v22a(0x91d)

    Begin block 0x91d
    prev=[0x225], succ=[0x22e]
    =================================
    0x91e: v91e(0x6) = CONST 
    0x921: JUMP v227(0x22e)

    Begin block 0x22e
    prev=[0x91d], succ=[]
    =================================
    0x22f: v22f(0x40) = CONST 
    0x232: v232 = MLOAD v22f(0x40)
    0x233: v233(0xff) = CONST 
    0x237: v237 = AND v91e(0x6), v233(0xff)
    0x239: MSTORE v232, v237
    0x23a: v23a = MLOAD v22f(0x40)
    0x23e: v23e = SUB v232, v23a
    0x23f: v23f(0x20) = CONST 
    0x241: v241 = ADD v23f(0x20), v23e
    0x243: RETURN v23a, v241

}

function balanceOf(address)() public {
    Begin block 0x244
    prev=[], succ=[0x24c, 0x250]
    =================================
    0x245: v245 = CALLVALUE 
    0x247: v247 = ISZERO v245
    0x248: v248(0x250) = CONST 
    0x24b: JUMPI v248(0x250), v247

    Begin block 0x24c
    prev=[0x244], succ=[]
    =================================
    0x24c: v24c(0x0) = CONST 
    0x24f: REVERT v24c(0x0), v24c(0x0)

    Begin block 0x250
    prev=[0x244], succ=[0x922]
    =================================
    0x252: v252(0xf161) = CONST 
    0x255: v255(0x1) = CONST 
    0x257: v257(0xa0) = CONST 
    0x259: v259(0x2) = CONST 
    0x25b: v25b(0x10000000000000000000000000000000000000000) = EXP v259(0x2), v257(0xa0)
    0x25c: v25c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25b(0x10000000000000000000000000000000000000000), v255(0x1)
    0x25d: v25d(0x4) = CONST 
    0x25f: v25f = CALLDATALOAD v25d(0x4)
    0x260: v260 = AND v25f, v25c(0xffffffffffffffffffffffffffffffffffffffff)
    0x261: v261(0x922) = CONST 
    0x264: JUMP v261(0x922)

    Begin block 0x922
    prev=[0x250], succ=[0xf161]
    =================================
    0x923: v923(0x1) = CONST 
    0x925: v925(0xa0) = CONST 
    0x927: v927(0x2) = CONST 
    0x929: v929(0x10000000000000000000000000000000000000000) = EXP v927(0x2), v925(0xa0)
    0x92a: v92a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v929(0x10000000000000000000000000000000000000000), v923(0x1)
    0x92b: v92b = AND v92a(0xffffffffffffffffffffffffffffffffffffffff), v260
    0x92c: v92c(0x0) = CONST 
    0x930: MSTORE v92c(0x0), v92b
    0x931: v931(0x4) = CONST 
    0x933: v933(0x20) = CONST 
    0x935: MSTORE v933(0x20), v931(0x4)
    0x936: v936(0x40) = CONST 
    0x939: v939 = SHA3 v92c(0x0), v936(0x40)
    0x93a: v93a = SLOAD v939
    0x93c: JUMP v252(0xf161)

    Begin block 0xf161
    prev=[0x922], succ=[]
    =================================
    0xf162: vf162(0x40) = CONST 
    0xf165: vf165 = MLOAD vf162(0x40)
    0xf168: MSTORE vf165, v93a
    0xf169: vf169 = MLOAD vf162(0x40)
    0xf16d: vf16d = SUB vf165, vf169
    0xf16e: vf16e(0x20) = CONST 
    0xf170: vf170 = ADD vf16e(0x20), vf16d
    0xf172: RETURN vf169, vf170

}

function owner()() public {
    Begin block 0x265
    prev=[], succ=[0x26d, 0x271]
    =================================
    0x266: v266 = CALLVALUE 
    0x268: v268 = ISZERO v266
    0x269: v269(0x271) = CONST 
    0x26c: JUMPI v269(0x271), v268

    Begin block 0x26d
    prev=[0x265], succ=[]
    =================================
    0x26d: v26d(0x0) = CONST 
    0x270: REVERT v26d(0x0), v26d(0x0)

    Begin block 0x271
    prev=[0x265], succ=[0x93d]
    =================================
    0x273: v273(0x27a) = CONST 
    0x276: v276(0x93d) = CONST 
    0x279: JUMP v276(0x93d)

    Begin block 0x93d
    prev=[0x271], succ=[0x27a]
    =================================
    0x93e: v93e(0x0) = CONST 
    0x940: v940 = SLOAD v93e(0x0)
    0x941: v941(0x1) = CONST 
    0x943: v943(0xa0) = CONST 
    0x945: v945(0x2) = CONST 
    0x947: v947(0x10000000000000000000000000000000000000000) = EXP v945(0x2), v943(0xa0)
    0x948: v948(0xffffffffffffffffffffffffffffffffffffffff) = SUB v947(0x10000000000000000000000000000000000000000), v941(0x1)
    0x949: v949 = AND v948(0xffffffffffffffffffffffffffffffffffffffff), v940
    0x94b: JUMP v273(0x27a)

    Begin block 0x27a
    prev=[0x93d], succ=[]
    =================================
    0x27b: v27b(0x40) = CONST 
    0x27e: v27e = MLOAD v27b(0x40)
    0x27f: v27f(0x1) = CONST 
    0x281: v281(0xa0) = CONST 
    0x283: v283(0x2) = CONST 
    0x285: v285(0x10000000000000000000000000000000000000000) = EXP v283(0x2), v281(0xa0)
    0x286: v286(0xffffffffffffffffffffffffffffffffffffffff) = SUB v285(0x10000000000000000000000000000000000000000), v27f(0x1)
    0x289: v289 = AND v949, v286(0xffffffffffffffffffffffffffffffffffffffff)
    0x28b: MSTORE v27e, v289
    0x28c: v28c = MLOAD v27b(0x40)
    0x290: v290 = SUB v27e, v28c
    0x291: v291(0x20) = CONST 
    0x293: v293 = ADD v291(0x20), v290
    0x295: RETURN v28c, v293

}

function symbol()() public {
    Begin block 0x296
    prev=[], succ=[0x29e, 0x2a2]
    =================================
    0x297: v297 = CALLVALUE 
    0x299: v299 = ISZERO v297
    0x29a: v29a(0x2a2) = CONST 
    0x29d: JUMPI v29a(0x2a2), v299

    Begin block 0x29e
    prev=[0x296], succ=[]
    =================================
    0x29e: v29e(0x0) = CONST 
    0x2a1: REVERT v29e(0x0), v29e(0x0)

    Begin block 0x2a2
    prev=[0x296], succ=[0x94c]
    =================================
    0x2a4: v2a4(0xf192) = CONST 
    0x2a7: v2a7(0x94c) = CONST 
    0x2aa: JUMP v2a7(0x94c)

    Begin block 0x94c
    prev=[0x2a2], succ=[0xf192]
    =================================
    0x94d: v94d(0x40) = CONST 
    0x950: v950 = MLOAD v94d(0x40)
    0x953: v953 = ADD v94d(0x40), v950
    0x956: MSTORE v94d(0x40), v953
    0x957: v957(0x6) = CONST 
    0x95a: MSTORE v950, v957(0x6)
    0x95b: v95b(0x4452495645520000000000000000000000000000000000000000000000000000) = CONST 
    0x97c: v97c(0x20) = CONST 
    0x97f: v97f = ADD v950, v97c(0x20)
    0x980: MSTORE v97f, v95b(0x4452495645520000000000000000000000000000000000000000000000000000)
    0x982: JUMP v2a4(0xf192)

    Begin block 0xf192
    prev=[0x94c], succ=[0x13d0x296]
    =================================
    0xf193: vf193(0x40) = CONST 
    0xf196: vf196 = MLOAD vf193(0x40)
    0xf197: vf197(0x20) = CONST 
    0xf19b: MSTORE vf196, vf197(0x20)
    0xf19d: vf19d = MLOAD v950
    0xf1a0: vf1a0 = ADD vf196, vf197(0x20)
    0xf1a1: MSTORE vf1a0, vf19d
    0xf1a3: vf1a3 = MLOAD v950
    0xf1aa: vf1aa = ADD vf196, vf193(0x40)
    0xf1ad: vf1ad = ADD v950, vf197(0x20)
    0xf1b2: vf1b2(0x0) = CONST 
    0x10b89: v10b89(0x13d) = CONST 
    0x10ba9: JUMP v10b89(0x13d)

    Begin block 0x13d0x296
    prev=[0xf192, 0x1460x296], succ=[0x1550x296, 0x1460x296]
    =================================
    0x13d0x296_0x0: v13d296_0 = PHI vf1b2(0x0), v296150
    0x1400x296: v296140 = LT v13d296_0, vf1a3
    0x1410x296: v296141 = ISZERO v296140
    0x1420x296: v296142(0x155) = CONST 
    0x1450x296: JUMPI v296142(0x155), v296141

    Begin block 0x1550x296
    prev=[0x13d0x296], succ=[0x1820x296, 0x1690x296]
    =================================
    0x15e0x296: v29615e = ADD vf1a3, vf1aa
    0x1600x296: v296160(0x1f) = CONST 
    0x1620x296: v296162 = AND v296160(0x1f), vf1a3
    0x1640x296: v296164 = ISZERO v296162
    0x1650x296: v296165(0x182) = CONST 
    0x1680x296: JUMPI v296165(0x182), v296164

    Begin block 0x1820x296
    prev=[0x1690x296, 0x1550x296], succ=[]
    =================================
    0x1820x296_0x1: v182296_1 = PHI v29615e, v29617f
    0x1880x296: v296188(0x40) = CONST 
    0x18a0x296: v29618a = MLOAD v296188(0x40)
    0x18d0x296: v29618d = SUB v182296_1, v29618a
    0x18f0x296: RETURN v29618a, v29618d

    Begin block 0x1690x296
    prev=[0x1550x296], succ=[0x1820x296]
    =================================
    0x16b0x296: v29616b = SUB v29615e, v296162
    0x16d0x296: v29616d = MLOAD v29616b
    0x16e0x296: v29616e(0x1) = CONST 
    0x1710x296: v296171(0x20) = CONST 
    0x1730x296: v296173 = SUB v296171(0x20), v296162
    0x1740x296: v296174(0x100) = CONST 
    0x1770x296: v296177 = EXP v296174(0x100), v296173
    0x1780x296: v296178 = SUB v296177, v29616e(0x1)
    0x1790x296: v296179 = NOT v296178
    0x17a0x296: v29617a = AND v296179, v29616d
    0x17c0x296: MSTORE v29616b, v29617a
    0x17d0x296: v29617d(0x20) = CONST 
    0x17f0x296: v29617f = ADD v29617d(0x20), v29616b
    0x25120x296: v2962512(0x182) = CONST 
    0x25320x296: JUMP v2962512(0x182)

    Begin block 0x1460x296
    prev=[0x13d0x296], succ=[0x13d0x296]
    =================================
    0x1460x296_0x0: v146296_0 = PHI vf1b2(0x0), v296150
    0x1480x296: v296148 = ADD v146296_0, vf1ad
    0x1490x296: v296149 = MLOAD v296148
    0x14c0x296: v29614c = ADD v146296_0, vf1aa
    0x14d0x296: MSTORE v29614c, v296149
    0x14e0x296: v29614e(0x20) = CONST 
    0x1500x296: v296150 = ADD v29614e(0x20), v146296_0
    0x1510x296: v296151(0x13d) = CONST 
    0x1540x296: JUMP v296151(0x13d)

}

function Price()() public {
    Begin block 0x2ab
    prev=[], succ=[0x2b3, 0x2b7]
    =================================
    0x2ac: v2ac = CALLVALUE 
    0x2ae: v2ae = ISZERO v2ac
    0x2af: v2af(0x2b7) = CONST 
    0x2b2: JUMPI v2af(0x2b7), v2ae

    Begin block 0x2b3
    prev=[0x2ab], succ=[]
    =================================
    0x2b3: v2b3(0x0) = CONST 
    0x2b6: REVERT v2b3(0x0), v2b3(0x0)

    Begin block 0x2b7
    prev=[0x2ab], succ=[0x983]
    =================================
    0x2b9: v2b9(0x10bc9) = CONST 
    0x2bc: v2bc(0x983) = CONST 
    0x2bf: JUMP v2bc(0x983)

    Begin block 0x983
    prev=[0x2b7], succ=[0x10bc9]
    =================================
    0x984: v984(0x6) = CONST 
    0x986: v986 = SLOAD v984(0x6)
    0x988: JUMP v2b9(0x10bc9)

    Begin block 0x10bc9
    prev=[0x983], succ=[]
    =================================
    0x10bca: v10bca(0x40) = CONST 
    0x10bcd: v10bcd = MLOAD v10bca(0x40)
    0x10bd0: MSTORE v10bcd, v986
    0x10bd1: v10bd1 = MLOAD v10bca(0x40)
    0x10bd5: v10bd5 = SUB v10bcd, v10bd1
    0x10bd6: v10bd6(0x20) = CONST 
    0x10bd8: v10bd8 = ADD v10bd6(0x20), v10bd5
    0x10bda: RETURN v10bd1, v10bd8

}

function changeOwner(address)() public {
    Begin block 0x2c0
    prev=[], succ=[0x2c8, 0x2cc]
    =================================
    0x2c1: v2c1 = CALLVALUE 
    0x2c3: v2c3 = ISZERO v2c1
    0x2c4: v2c4(0x2cc) = CONST 
    0x2c7: JUMPI v2c4(0x2cc), v2c3

    Begin block 0x2c8
    prev=[0x2c0], succ=[]
    =================================
    0x2c8: v2c8(0x0) = CONST 
    0x2cb: REVERT v2c8(0x0), v2c8(0x0)

    Begin block 0x2cc
    prev=[0x2c0], succ=[0x989]
    =================================
    0x2ce: v2ce(0x10bfa) = CONST 
    0x2d1: v2d1(0x1) = CONST 
    0x2d3: v2d3(0xa0) = CONST 
    0x2d5: v2d5(0x2) = CONST 
    0x2d7: v2d7(0x10000000000000000000000000000000000000000) = EXP v2d5(0x2), v2d3(0xa0)
    0x2d8: v2d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d7(0x10000000000000000000000000000000000000000), v2d1(0x1)
    0x2d9: v2d9(0x4) = CONST 
    0x2db: v2db = CALLDATALOAD v2d9(0x4)
    0x2dc: v2dc = AND v2db, v2d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2dd: v2dd(0x989) = CONST 
    0x2e0: JUMP v2dd(0x989)

    Begin block 0x989
    prev=[0x2cc], succ=[0x99c, 0x9a0]
    =================================
    0x98a: v98a(0x0) = CONST 
    0x98c: v98c = SLOAD v98a(0x0)
    0x98d: v98d(0x1) = CONST 
    0x98f: v98f(0xa0) = CONST 
    0x991: v991(0x2) = CONST 
    0x993: v993(0x10000000000000000000000000000000000000000) = EXP v991(0x2), v98f(0xa0)
    0x994: v994(0xffffffffffffffffffffffffffffffffffffffff) = SUB v993(0x10000000000000000000000000000000000000000), v98d(0x1)
    0x995: v995 = AND v994(0xffffffffffffffffffffffffffffffffffffffff), v98c
    0x996: v996 = CALLER 
    0x997: v997 = EQ v996, v995
    0x998: v998(0x9a0) = CONST 
    0x99b: JUMPI v998(0x9a0), v997

    Begin block 0x99c
    prev=[0x989], succ=[]
    =================================
    0x99c: v99c(0x0) = CONST 
    0x99f: REVERT v99c(0x0), v99c(0x0)

    Begin block 0x9a0
    prev=[0x989], succ=[0x9b1, 0x9b5]
    =================================
    0x9a1: v9a1(0x1) = CONST 
    0x9a3: v9a3(0xa0) = CONST 
    0x9a5: v9a5(0x2) = CONST 
    0x9a7: v9a7(0x10000000000000000000000000000000000000000) = EXP v9a5(0x2), v9a3(0xa0)
    0x9a8: v9a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a7(0x10000000000000000000000000000000000000000), v9a1(0x1)
    0x9aa: v9aa = AND v2dc, v9a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ab: v9ab = ISZERO v9aa
    0x9ac: v9ac = ISZERO v9ab
    0x9ad: v9ad(0x9b5) = CONST 
    0x9b0: JUMPI v9ad(0x9b5), v9ac

    Begin block 0x9b1
    prev=[0x9a0], succ=[]
    =================================
    0x9b1: v9b1(0x0) = CONST 
    0x9b4: REVERT v9b1(0x0), v9b1(0x0)

    Begin block 0x9b5
    prev=[0x9a0], succ=[0x10bfa]
    =================================
    0x9b6: v9b6(0x1) = CONST 
    0x9b9: v9b9 = SLOAD v9b6(0x1)
    0x9ba: v9ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cf: v9cf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v9ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d0: v9d0 = AND v9cf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v9b9
    0x9d1: v9d1(0x1) = CONST 
    0x9d3: v9d3(0xa0) = CONST 
    0x9d5: v9d5(0x2) = CONST 
    0x9d7: v9d7(0x10000000000000000000000000000000000000000) = EXP v9d5(0x2), v9d3(0xa0)
    0x9d8: v9d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d7(0x10000000000000000000000000000000000000000), v9d1(0x1)
    0x9dc: v9dc = AND v9d8(0xffffffffffffffffffffffffffffffffffffffff), v2dc
    0x9e0: v9e0 = OR v9dc, v9d0
    0x9e2: SSTORE v9b6(0x1), v9e0
    0x9e3: JUMP v2ce(0x10bfa)

    Begin block 0x10bfa
    prev=[0x9b5], succ=[]
    =================================
    0x10bfb: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e2
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e1], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e1], succ=[0x9e4]
    =================================
    0x2ef: v2ef(0x10c1b) = CONST 
    0x2f2: v2f2(0x1) = CONST 
    0x2f4: v2f4(0xa0) = CONST 
    0x2f6: v2f6(0x2) = CONST 
    0x2f8: v2f8(0x10000000000000000000000000000000000000000) = EXP v2f6(0x2), v2f4(0xa0)
    0x2f9: v2f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f8(0x10000000000000000000000000000000000000000), v2f2(0x1)
    0x2fa: v2fa(0x4) = CONST 
    0x2fc: v2fc = CALLDATALOAD v2fa(0x4)
    0x2fd: v2fd = AND v2fc, v2f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x2fe: v2fe(0x24) = CONST 
    0x300: v300 = CALLDATALOAD v2fe(0x24)
    0x301: v301(0x9e4) = CONST 
    0x304: JUMP v301(0x9e4)

    Begin block 0x9e4
    prev=[0x2ed], succ=[0x9f4, 0x9f8]
    =================================
    0x9e5: v9e5(0x0) = CONST 
    0x9e9: v9e9(0x40) = CONST 
    0x9eb: v9eb(0x44) = CONST 
    0x9ed: v9ed = CALLDATASIZE 
    0x9ee: v9ee = LT v9ed, v9eb(0x44)
    0x9ef: v9ef = ISZERO v9ee
    0x9f0: v9f0(0x9f8) = CONST 
    0x9f3: JUMPI v9f0(0x9f8), v9ef

    Begin block 0x9f4
    prev=[0x9e4], succ=[]
    =================================
    0x9f4: v9f4(0x0) = CONST 
    0x9f7: REVERT v9f4(0x0), v9f4(0x0)

    Begin block 0x9f8
    prev=[0x9e4], succ=[0xa10, 0xa14]
    =================================
    0x9f9: v9f9 = CALLER 
    0x9fa: v9fa(0x0) = CONST 
    0x9fe: MSTORE v9fa(0x0), v9f9
    0x9ff: v9ff(0x4) = CONST 
    0xa01: va01(0x20) = CONST 
    0xa03: MSTORE va01(0x20), v9ff(0x4)
    0xa04: va04(0x40) = CONST 
    0xa07: va07 = SHA3 v9fa(0x0), va04(0x40)
    0xa08: va08 = SLOAD va07
    0xa0a: va0a = GT v300, va08
    0xa0b: va0b = ISZERO va0a
    0xa0c: va0c(0xa14) = CONST 
    0xa0f: JUMPI va0c(0xa14), va0b

    Begin block 0xa10
    prev=[0x9f8], succ=[]
    =================================
    0xa10: va10(0x0) = CONST 
    0xa13: REVERT va10(0x0), va10(0x0)

    Begin block 0xa14
    prev=[0x9f8], succ=[0xa25, 0xaa3]
    =================================
    0xa15: va15(0x1) = CONST 
    0xa17: va17(0xa0) = CONST 
    0xa19: va19(0x2) = CONST 
    0xa1b: va1b(0x10000000000000000000000000000000000000000) = EXP va19(0x2), va17(0xa0)
    0xa1c: va1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1b(0x10000000000000000000000000000000000000000), va15(0x1)
    0xa1e: va1e = AND v2fd, va1c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1f: va1f = ADDRESS 
    0xa20: va20 = EQ va1f, va1e
    0xa21: va21(0xaa3) = CONST 
    0xa24: JUMPI va21(0xaa3), va20

    Begin block 0xa25
    prev=[0xa14], succ=[0xa47, 0xa4b]
    =================================
    0xa25: va25(0x1) = CONST 
    0xa27: va27(0xa0) = CONST 
    0xa29: va29(0x2) = CONST 
    0xa2b: va2b(0x10000000000000000000000000000000000000000) = EXP va29(0x2), va27(0xa0)
    0xa2c: va2c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2b(0x10000000000000000000000000000000000000000), va25(0x1)
    0xa2e: va2e = AND v2fd, va2c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa2f: va2f(0x0) = CONST 
    0xa33: MSTORE va2f(0x0), va2e
    0xa34: va34(0x4) = CONST 
    0xa36: va36(0x20) = CONST 
    0xa38: MSTORE va36(0x20), va34(0x4)
    0xa39: va39(0x40) = CONST 
    0xa3c: va3c = SHA3 va2f(0x0), va39(0x40)
    0xa3d: va3d = SLOAD va3c
    0xa40: va40 = ADD va3d, v300
    0xa41: va41 = LT va40, va3d
    0xa42: va42 = ISZERO va41
    0xa43: va43(0xa4b) = CONST 
    0xa46: JUMPI va43(0xa4b), va42

    Begin block 0xa47
    prev=[0xa25], succ=[]
    =================================
    0xa47: va47(0x0) = CONST 
    0xa4a: REVERT va47(0x0), va47(0x0)

    Begin block 0xa4b
    prev=[0xa25], succ=[0xc5e]
    =================================
    0xa4c: va4c = CALLER 
    0xa4d: va4d(0x0) = CONST 
    0xa51: MSTORE va4d(0x0), va4c
    0xa52: va52(0x4) = CONST 
    0xa54: va54(0x20) = CONST 
    0xa58: MSTORE va54(0x20), va52(0x4)
    0xa59: va59(0x40) = CONST 
    0xa5d: va5d = SHA3 va4d(0x0), va59(0x40)
    0xa5f: va5f = SLOAD va5d
    0xa62: va62 = SUB va5f, v300
    0xa64: SSTORE va5d, va62
    0xa65: va65(0x1) = CONST 
    0xa67: va67(0xa0) = CONST 
    0xa69: va69(0x2) = CONST 
    0xa6b: va6b(0x10000000000000000000000000000000000000000) = EXP va69(0x2), va67(0xa0)
    0xa6c: va6c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6b(0x10000000000000000000000000000000000000000), va65(0x1)
    0xa6e: va6e = AND v2fd, va6c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa71: MSTORE va4d(0x0), va6e
    0xa75: va75 = SHA3 va4d(0x0), va59(0x40)
    0xa77: va77 = SLOAD va75
    0xa79: va79 = ADD v300, va77
    0xa7b: SSTORE va75, va79
    0xa7d: va7d = MLOAD va59(0x40)
    0xa80: MSTORE va7d, v300
    0xa82: va82 = MLOAD va59(0x40)
    0xa86: va86(0x0) = CONST 
    0xa89: va89 = MLOAD va86(0x0)
    0xa8a: va8a(0x20) = CONST 
    0xa8c: va8c(0xd2f) = CONST 
    0xa94: MSTORE va86(0x0), va89
    0xa99: va99 = SUB va7d, va82
    0xa9c: va9c = ADD va54(0x20), va99
    0xa9e: LOG3 va82, va9c, v38c84(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va4c, va6e
    0xa9f: va9f(0xc5e) = CONST 
    0xaa2: JUMP va9f(0xc5e)
    0x38c84: v38c84(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xc5e
    prev=[0xa4b, 0xc5c], succ=[0x10c1b]
    =================================
    0xc60: vc60(0x1) = CONST 
    0xc69: JUMP v2ef(0x10c1b)

    Begin block 0x10c1b
    prev=[0xc5e], succ=[]
    =================================
    0x10c1c: v10c1c(0x40) = CONST 
    0x10c1f: v10c1f = MLOAD v10c1c(0x40)
    0x10c21: v10c21 = ISZERO vc60(0x1)
    0x10c22: v10c22 = ISZERO v10c21
    0x10c24: MSTORE v10c1f, v10c22
    0x10c25: v10c25 = MLOAD v10c1c(0x40)
    0x10c29: v10c29 = SUB v10c1f, v10c25
    0x10c2a: v10c2a(0x20) = CONST 
    0x10c2c: v10c2c = ADD v10c2a(0x20), v10c29
    0x10c2e: RETURN v10c25, v10c2c

    Begin block 0xaa3
    prev=[0xa14], succ=[0xacd]
    =================================
    0xaa4: vaa4 = CALLER 
    0xaa5: vaa5(0x0) = CONST 
    0xaa9: MSTORE vaa5(0x0), vaa4
    0xaaa: vaaa(0x4) = CONST 
    0xaac: vaac(0x20) = CONST 
    0xaae: MSTORE vaac(0x20), vaaa(0x4)
    0xaaf: vaaf(0x40) = CONST 
    0xab2: vab2 = SHA3 vaa5(0x0), vaaf(0x40)
    0xab4: vab4 = SLOAD vab2
    0xab7: vab7 = SUB vab4, v300
    0xab9: SSTORE vab2, vab7
    0xaba: vaba(0x6) = CONST 
    0xabc: vabc = SLOAD vaba(0x6)
    0xabd: vabd(0xacd) = CONST 
    0xac3: vac3(0xffffffff) = CONST 
    0xac8: vac8(0xcfc) = CONST 
    0xacb: vacb(0xcfc) = AND vac8(0xcfc), vac3(0xffffffff)
    0xacc: vacc_0 = CALLPRIVATE vacb(0xcfc), vabc, v300, vabd(0xacd)

    Begin block 0xacd
    prev=[0xaa3], succ=[0xad9, 0xadd]
    =================================
    0xad0: vad0 = ADDRESS 
    0xad1: vad1 = BALANCE vad0
    0xad3: vad3 = GT vacc_0, vad1
    0xad4: vad4 = ISZERO vad3
    0xad5: vad5(0xadd) = CONST 
    0xad8: JUMPI vad5(0xadd), vad4

    Begin block 0xad9
    prev=[0xacd], succ=[]
    =================================
    0xad9: vad9(0x0) = CONST 
    0xadc: REVERT vad9(0x0), vad9(0x0)

    Begin block 0xadd
    prev=[0xacd], succ=[0xae8, 0xb7e]
    =================================
    0xadf: vadf(0x2) = CONST 
    0xae1: vae1 = SLOAD vadf(0x2)
    0xae2: vae2 = GT vae1, v300
    0xae3: vae3 = ISZERO vae2
    0xae4: vae4(0xb7e) = CONST 
    0xae7: JUMPI vae4(0xb7e), vae3

    Begin block 0xae8
    prev=[0xadd], succ=[0xb0a]
    =================================
    0xae8: vae8(0xb0a) = CONST 
    0xaeb: vaeb(0x2) = CONST 
    0xaed: vaed = SLOAD vaeb(0x2)
    0xaee: vaee(0x5) = CONST 
    0xaf0: vaf0 = SLOAD vaee(0x5)
    0xaf1: vaf1 = ADDRESS 
    0xaf2: vaf2(0x1) = CONST 
    0xaf4: vaf4(0xa0) = CONST 
    0xaf6: vaf6(0x2) = CONST 
    0xaf8: vaf8(0x10000000000000000000000000000000000000000) = EXP vaf6(0x2), vaf4(0xa0)
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf8(0x10000000000000000000000000000000000000000), vaf2(0x1)
    0xafa: vafa = AND vaf9(0xffffffffffffffffffffffffffffffffffffffff), vaf1
    0xafb: vafb = BALANCE vafa
    0xafc: vafc = SUB vafb, vaf0
    0xafd: vafd(0xce0) = CONST 
    0xb03: vb03(0xffffffff) = CONST 
    0xb08: vb08(0xce0) = AND vb03(0xffffffff), vafd(0xce0)
    0xb09: vb09_0 = CALLPRIVATE vb08(0xce0), vaed, vafc, vae8(0xb0a)

    Begin block 0xb0a
    prev=[0xae8], succ=[0xb2e]
    =================================
    0xb0b: vb0b(0x5) = CONST 
    0xb0e: vb0e = SLOAD vb0b(0x5)
    0xb11: vb11 = SUB vb0e, vacc_0
    0xb13: SSTORE vb0b(0x5), vb11
    0xb14: vb14(0x2) = CONST 
    0xb17: vb17 = SLOAD vb14(0x2)
    0xb1a: vb1a = SUB vb17, v300
    0xb1c: SSTORE vb14(0x2), vb1a
    0xb1f: vb1f(0xb2e) = CONST 
    0xb24: vb24(0xffffffff) = CONST 
    0xb29: vb29(0xcfc) = CONST 
    0xb2c: vb2c(0xcfc) = AND vb29(0xcfc), vb24(0xffffffff)
    0xb2d: vb2d_0 = CALLPRIVATE vb2c(0xcfc), v300, vb09_0, vb1f(0xb2e)

    Begin block 0xb2e
    prev=[0xb0a], succ=[0xb4c]
    =================================
    0xb2f: vb2f(0x5) = CONST 
    0xb32: vb32 = SLOAD vb2f(0x5)
    0xb35: vb35 = ADD vb2d_0, vb32
    0xb39: SSTORE vb2f(0x5), vb35
    0xb3a: vb3a(0x2) = CONST 
    0xb3c: vb3c = SLOAD vb3a(0x2)
    0xb3d: vb3d(0xb4c) = CONST 
    0xb42: vb42(0xffffffff) = CONST 
    0xb47: vb47(0xce0) = CONST 
    0xb4a: vb4a(0xce0) = AND vb47(0xce0), vb42(0xffffffff)
    0xb4b: vb4b_0 = CALLPRIVATE vb4a(0xce0), vb3c, vb35, vb3d(0xb4c)

    Begin block 0xb4c
    prev=[0xb2e], succ=[0xb7e]
    =================================
    0xb4d: vb4d(0x6) = CONST 
    0xb4f: SSTORE vb4d(0x6), vb4b_0
    0xb50: vb50(0x40) = CONST 
    0xb53: vb53 = MLOAD vb50(0x40)
    0xb56: MSTORE vb53, v300
    0xb58: vb58 = MLOAD vb50(0x40)
    0xb59: vb59(0x1) = CONST 
    0xb5b: vb5b(0xa0) = CONST 
    0xb5d: vb5d(0x2) = CONST 
    0xb5f: vb5f(0x10000000000000000000000000000000000000000) = EXP vb5d(0x2), vb5b(0xa0)
    0xb60: vb60(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5f(0x10000000000000000000000000000000000000000), vb59(0x1)
    0xb62: vb62 = AND v2fd, vb60(0xffffffffffffffffffffffffffffffffffffffff)
    0xb64: vb64 = CALLER 
    0xb66: vb66(0x0) = CONST 
    0xb69: vb69 = MLOAD vb66(0x0)
    0xb6a: vb6a(0x20) = CONST 
    0xb6c: vb6c(0xd2f) = CONST 
    0xb74: MSTORE vb66(0x0), vb69
    0xb78: vb78 = SUB vb53, vb58
    0xb79: vb79(0x20) = CONST 
    0xb7b: vb7b = ADD vb79(0x20), vb78
    0xb7d: LOG3 vb58, vb7b, v3a084(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb64, vb62
    0x4d12: v4d12(0xb7e) = CONST 
    0x4d32: JUMP v4d12(0xb7e)
    0x3a084: v3a084(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xb7e
    prev=[0xadd, 0xb4c], succ=[0xb89, 0xc2f]
    =================================
    0xb80: vb80(0x2) = CONST 
    0xb82: vb82 = SLOAD vb80(0x2)
    0xb83: vb83 = EQ vb82, v300
    0xb84: vb84 = ISZERO vb83
    0xb85: vb85(0xc2f) = CONST 
    0xb88: JUMPI vb85(0xc2f), vb84

    Begin block 0xb89
    prev=[0xb7e], succ=[0xb95, 0xb96]
    =================================
    0xb89: vb89(0x2) = CONST 
    0xb8b: vb8b = SLOAD vb89(0x2)
    0xb8c: vb8c = ADDRESS 
    0xb8d: vb8d = BALANCE vb8c
    0xb8f: vb8f = ISZERO vb8b
    0xb90: vb90 = ISZERO vb8f
    0xb91: vb91(0xb96) = CONST 
    0xb94: JUMPI vb91(0xb96), vb90

    Begin block 0xb95
    prev=[0xb89], succ=[]
    =================================
    0xb95: THROW 

    Begin block 0xb96
    prev=[0xb89], succ=[0x10ccb]
    =================================
    0xb97: vb97 = DIV vb8d, vb8b
    0xb98: vb98(0x6) = CONST 
    0xb9c: SSTORE vb98(0x6), vb97
    0xb9d: vb9d(0xbb4) = CONST 
    0xba1: vba1(0x64) = CONST 
    0xba4: vba4(0x10ccb) = CONST 
    0xba8: vba8(0x65) = CONST 
    0xbaa: vbaa(0xffffffff) = CONST 
    0xbaf: vbaf(0xcfc) = CONST 
    0xbb2: vbb2(0xcfc) = AND vbaf(0xcfc), vbaa(0xffffffff)
    0xbb3: vbb3_0 = CALLPRIVATE vbb2(0xcfc), vba8(0x65), vb97, vba4(0x10ccb)

    Begin block 0x10ccb
    prev=[0xb96], succ=[0xbb4]
    =================================
    0x10ccd: v10ccd(0xffffffff) = CONST 
    0x10cd2: v10cd2(0xce0) = CONST 
    0x10cd5: v10cd5(0xce0) = AND v10cd2(0xce0), v10ccd(0xffffffff)
    0x10cd6: v10cd6_0 = CALLPRIVATE v10cd5(0xce0), vba1(0x64), vbb3_0, vb9d(0xbb4)

    Begin block 0xbb4
    prev=[0x10ccb], succ=[0xc24, 0xc2d]
    =================================
    0xbb5: vbb5(0x6) = CONST 
    0xbb7: SSTORE vbb5(0x6), v10cd6_0
    0xbb8: vbb8(0x0) = CONST 
    0xbba: vbba(0x2) = CONST 
    0xbbe: SSTORE vbba(0x2), vbb8(0x0)
    0xbbf: vbbf(0x5) = CONST 
    0xbc1: SSTORE vbbf(0x5), vbb8(0x0)
    0xbc2: vbc2(0x40) = CONST 
    0xbc5: vbc5 = MLOAD vbc2(0x40)
    0xbc8: MSTORE vbc5, v300
    0xbca: vbca = MLOAD vbc2(0x40)
    0xbcb: vbcb(0x1) = CONST 
    0xbcd: vbcd(0xa0) = CONST 
    0xbcf: vbcf(0x2) = CONST 
    0xbd1: vbd1(0x10000000000000000000000000000000000000000) = EXP vbcf(0x2), vbcd(0xa0)
    0xbd2: vbd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd1(0x10000000000000000000000000000000000000000), vbcb(0x1)
    0xbd4: vbd4 = AND v2fd, vbd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd6: vbd6 = CALLER 
    0xbd8: vbd8(0x0) = CONST 
    0xbdb: vbdb = MLOAD vbd8(0x0)
    0xbdc: vbdc(0x20) = CONST 
    0xbde: vbde(0xd2f) = CONST 
    0xbe6: MSTORE vbd8(0x0), vbdb
    0xbea: vbea = SUB vbc5, vbca
    0xbeb: vbeb(0x20) = CONST 
    0xbed: vbed = ADD vbeb(0x20), vbea
    0xbef: LOG3 vbca, vbed, v3b484(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbd6, vbd4
    0xbf0: vbf0(0x0) = CONST 
    0xbf3: vbf3 = SLOAD vbf0(0x0)
    0xbf4: vbf4(0x40) = CONST 
    0xbf6: vbf6 = MLOAD vbf4(0x40)
    0xbf7: vbf7(0x1) = CONST 
    0xbf9: vbf9(0xa0) = CONST 
    0xbfb: vbfb(0x2) = CONST 
    0xbfd: vbfd(0x10000000000000000000000000000000000000000) = EXP vbfb(0x2), vbf9(0xa0)
    0xbfe: vbfe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbfd(0x10000000000000000000000000000000000000000), vbf7(0x1)
    0xc01: vc01 = AND vbf3, vbfe(0xffffffffffffffffffffffffffffffffffffffff)
    0xc03: vc03 = ADDRESS 
    0xc04: vc04 = BALANCE vc03
    0xc07: vc07 = SUB vc04, vacc_0
    0xc09: vc09 = ISZERO vc07
    0xc0a: vc0a(0x8fc) = CONST 
    0xc0d: vc0d = MUL vc0a(0x8fc), vc09
    0xc17: vc17 = CALL vc0d, vc01, vc07, vbf6, vbf0(0x0), vbf6, vbf0(0x0)
    0xc1d: vc1d = ISZERO vc17
    0xc1f: vc1f = ISZERO vc1d
    0xc20: vc20(0xc2d) = CONST 
    0xc23: JUMPI vc20(0xc2d), vc1f
    0x3b484: v3b484(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xc24
    prev=[0xbb4], succ=[]
    =================================
    0xc24: vc24 = RETURNDATASIZE 
    0xc25: vc25(0x0) = CONST 
    0xc28: RETURNDATACOPY vc25(0x0), vc25(0x0), vc24
    0xc29: vc29 = RETURNDATASIZE 
    0xc2a: vc2a(0x0) = CONST 
    0xc2c: REVERT vc2a(0x0), vc29

    Begin block 0xc2d
    prev=[0xbb4], succ=[0xc2f]
    =================================
    0x5712: v5712(0xc2f) = CONST 
    0x5732: JUMP v5712(0xc2f)

    Begin block 0xc2f
    prev=[0xb7e, 0xc2d], succ=[0xc53, 0xc5c]
    =================================
    0xc30: vc30(0x40) = CONST 
    0xc32: vc32 = MLOAD vc30(0x40)
    0xc33: vc33 = CALLER 
    0xc36: vc36 = ISZERO vacc_0
    0xc37: vc37(0x8fc) = CONST 
    0xc3a: vc3a = MUL vc37(0x8fc), vc36
    0xc3e: vc3e(0x0) = CONST 
    0xc46: vc46 = CALL vc3a, vc33, vacc_0, vc32, vc3e(0x0), vc32, vc3e(0x0)
    0xc4c: vc4c = ISZERO vc46
    0xc4e: vc4e = ISZERO vc4c
    0xc4f: vc4f(0xc5c) = CONST 
    0xc52: JUMPI vc4f(0xc5c), vc4e

    Begin block 0xc53
    prev=[0xc2f], succ=[]
    =================================
    0xc53: vc53 = RETURNDATASIZE 
    0xc54: vc54(0x0) = CONST 
    0xc57: RETURNDATACOPY vc54(0x0), vc54(0x0), vc53
    0xc58: vc58 = RETURNDATASIZE 
    0xc59: vc59(0x0) = CONST 
    0xc5b: REVERT vc59(0x0), vc58

    Begin block 0xc5c
    prev=[0xc2f], succ=[0xc5e]
    =================================
    0x6112: v6112(0xc5e) = CONST 
    0x6132: JUMP v6112(0xc5e)

}

function confirmOwner()() public {
    Begin block 0x305
    prev=[], succ=[0x30d, 0x311]
    =================================
    0x306: v306 = CALLVALUE 
    0x308: v308 = ISZERO v306
    0x309: v309(0x311) = CONST 
    0x30c: JUMPI v309(0x311), v308

    Begin block 0x30d
    prev=[0x305], succ=[]
    =================================
    0x30d: v30d(0x0) = CONST 
    0x310: REVERT v30d(0x0), v30d(0x0)

    Begin block 0x311
    prev=[0x305], succ=[0xc6a]
    =================================
    0x313: v313(0x10c4e) = CONST 
    0x316: v316(0xc6a) = CONST 
    0x319: JUMP v316(0xc6a)

    Begin block 0xc6a
    prev=[0x311], succ=[0xc7d, 0xc81]
    =================================
    0xc6b: vc6b(0x1) = CONST 
    0xc6d: vc6d = SLOAD vc6b(0x1)
    0xc6e: vc6e(0x1) = CONST 
    0xc70: vc70(0xa0) = CONST 
    0xc72: vc72(0x2) = CONST 
    0xc74: vc74(0x10000000000000000000000000000000000000000) = EXP vc72(0x2), vc70(0xa0)
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc74(0x10000000000000000000000000000000000000000), vc6e(0x1)
    0xc76: vc76 = AND vc75(0xffffffffffffffffffffffffffffffffffffffff), vc6d
    0xc77: vc77 = CALLER 
    0xc78: vc78 = EQ vc77, vc76
    0xc79: vc79(0xc81) = CONST 
    0xc7c: JUMPI vc79(0xc81), vc78

    Begin block 0xc7d
    prev=[0xc6a], succ=[]
    =================================
    0xc7d: vc7d(0x0) = CONST 
    0xc80: REVERT vc7d(0x0), vc7d(0x0)

    Begin block 0xc81
    prev=[0xc6a], succ=[0x10c4e]
    =================================
    0xc82: vc82(0x1) = CONST 
    0xc85: vc85 = SLOAD vc82(0x1)
    0xc86: vc86(0x0) = CONST 
    0xc89: vc89 = SLOAD vc86(0x0)
    0xc8a: vc8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9f: vc9f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc8a(0xffffffffffffffffffffffffffffffffffffffff)
    0xca2: vca2 = AND vc9f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc89
    0xca3: vca3(0x1) = CONST 
    0xca5: vca5(0xa0) = CONST 
    0xca7: vca7(0x2) = CONST 
    0xca9: vca9(0x10000000000000000000000000000000000000000) = EXP vca7(0x2), vca5(0xa0)
    0xcaa: vcaa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca9(0x10000000000000000000000000000000000000000), vca3(0x1)
    0xcac: vcac = AND vc85, vcaa(0xffffffffffffffffffffffffffffffffffffffff)
    0xcad: vcad = OR vcac, vca2
    0xcb0: SSTORE vc86(0x0), vcad
    0xcb1: vcb1 = AND vc9f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc85
    0xcb3: SSTORE vc82(0x1), vcb1
    0xcb4: JUMP v313(0x10c4e)

    Begin block 0x10c4e
    prev=[0xc81], succ=[]
    =================================
    0x10c4f: STOP 

}

function allowance(address,address)() public {
    Begin block 0x31a
    prev=[], succ=[0x322, 0x326]
    =================================
    0x31b: v31b = CALLVALUE 
    0x31d: v31d = ISZERO v31b
    0x31e: v31e(0x326) = CONST 
    0x321: JUMPI v31e(0x326), v31d

    Begin block 0x322
    prev=[0x31a], succ=[]
    =================================
    0x322: v322(0x0) = CONST 
    0x325: REVERT v322(0x0), v322(0x0)

    Begin block 0x326
    prev=[0x31a], succ=[0xcb5]
    =================================
    0x328: v328(0x10c6f) = CONST 
    0x32b: v32b(0x1) = CONST 
    0x32d: v32d(0xa0) = CONST 
    0x32f: v32f(0x2) = CONST 
    0x331: v331(0x10000000000000000000000000000000000000000) = EXP v32f(0x2), v32d(0xa0)
    0x332: v332(0xffffffffffffffffffffffffffffffffffffffff) = SUB v331(0x10000000000000000000000000000000000000000), v32b(0x1)
    0x333: v333(0x4) = CONST 
    0x335: v335 = CALLDATALOAD v333(0x4)
    0x337: v337 = AND v332(0xffffffffffffffffffffffffffffffffffffffff), v335
    0x339: v339(0x24) = CONST 
    0x33b: v33b = CALLDATALOAD v339(0x24)
    0x33c: v33c = AND v33b, v332(0xffffffffffffffffffffffffffffffffffffffff)
    0x33d: v33d(0xcb5) = CONST 
    0x340: JUMP v33d(0xcb5)

    Begin block 0xcb5
    prev=[0x326], succ=[0x10c6f]
    =================================
    0xcb6: vcb6(0x1) = CONST 
    0xcb8: vcb8(0xa0) = CONST 
    0xcba: vcba(0x2) = CONST 
    0xcbc: vcbc(0x10000000000000000000000000000000000000000) = EXP vcba(0x2), vcb8(0xa0)
    0xcbd: vcbd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcbc(0x10000000000000000000000000000000000000000), vcb6(0x1)
    0xcc0: vcc0 = AND vcbd(0xffffffffffffffffffffffffffffffffffffffff), v337
    0xcc1: vcc1(0x0) = CONST 
    0xcc5: MSTORE vcc1(0x0), vcc0
    0xcc6: vcc6(0x3) = CONST 
    0xcc8: vcc8(0x20) = CONST 
    0xccc: MSTORE vcc8(0x20), vcc6(0x3)
    0xccd: vccd(0x40) = CONST 
    0xcd1: vcd1 = SHA3 vcc1(0x0), vccd(0x40)
    0xcd5: vcd5 = AND vcbd(0xffffffffffffffffffffffffffffffffffffffff), v33c
    0xcd7: MSTORE vcc1(0x0), vcd5
    0xcdb: MSTORE vcc8(0x20), vcd1
    0xcdc: vcdc = SHA3 vcc1(0x0), vccd(0x40)
    0xcdd: vcdd = SLOAD vcdc
    0xcdf: JUMP v328(0x10c6f)

    Begin block 0x10c6f
    prev=[0xcb5], succ=[]
    =================================
    0x10c70: v10c70(0x40) = CONST 
    0x10c73: v10c73 = MLOAD v10c70(0x40)
    0x10c76: MSTORE v10c73, vcdd
    0x10c77: v10c77 = MLOAD v10c70(0x40)
    0x10c7b: v10c7b = SUB v10c73, v10c77
    0x10c7c: v10c7c(0x20) = CONST 
    0x10c7e: v10c7e = ADD v10c7c(0x20), v10c7b
    0x10c80: RETURN v10c77, v10c7e

}

function 0x341(v341arg0, v341arg1, v341arg2) private {
    Begin block 0x341
    prev=[], succ=[0x356, 0x357]
    =================================
    0x342: v342(0x0) = CONST 
    0x345: v345(0x0) = CONST 
    0x347: v347(0x8) = CONST 
    0x349: v349(0x6) = CONST 
    0x34b: v34b = SLOAD v349(0x6)
    0x34c: v34c(0xa) = CONST 
    0x34e: v34e = MUL v34c(0xa), v34b
    0x350: v350(0x0) = ISZERO v347(0x8)
    0x351: v351(0x1) = ISZERO v350(0x0)
    0x352: v352(0x357) = CONST 
    0x355: JUMPI v352(0x357), v351(0x1)

    Begin block 0x356
    prev=[0x341], succ=[]
    =================================
    0x356: THROW 

    Begin block 0x357
    prev=[0x341], succ=[0x361, 0x362]
    =================================
    0x358: v358 = DIV v34e, v347(0x8)
    0x35b: v35b = ISZERO v358
    0x35c: v35c = ISZERO v35b
    0x35d: v35d(0x362) = CONST 
    0x360: JUMPI v35d(0x362), v35c

    Begin block 0x361
    prev=[0x357], succ=[]
    =================================
    0x361: THROW 

    Begin block 0x362
    prev=[0x357], succ=[0x36e, 0x372]
    =================================
    0x363: v363 = DIV v341arg0, v358
    0x366: v366(0x0) = CONST 
    0x369: v369 = GT v363, v366(0x0)
    0x36a: v36a(0x372) = CONST 
    0x36d: JUMPI v36a(0x372), v369

    Begin block 0x36e
    prev=[0x362], succ=[]
    =================================
    0x36e: v36e(0x0) = CONST 
    0x371: REVERT v36e(0x0), v36e(0x0)

    Begin block 0x372
    prev=[0x362], succ=[0x394, 0x398]
    =================================
    0x373: v373(0x1) = CONST 
    0x375: v375(0xa0) = CONST 
    0x377: v377(0x2) = CONST 
    0x379: v379(0x10000000000000000000000000000000000000000) = EXP v377(0x2), v375(0xa0)
    0x37a: v37a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v379(0x10000000000000000000000000000000000000000), v373(0x1)
    0x37c: v37c = AND v341arg1, v37a(0xffffffffffffffffffffffffffffffffffffffff)
    0x37d: v37d(0x0) = CONST 
    0x381: MSTORE v37d(0x0), v37c
    0x382: v382(0x4) = CONST 
    0x384: v384(0x20) = CONST 
    0x386: MSTORE v384(0x20), v382(0x4)
    0x387: v387(0x40) = CONST 
    0x38a: v38a = SHA3 v37d(0x0), v387(0x40)
    0x38b: v38b = SLOAD v38a
    0x38e: v38e = ADD v38b, v363
    0x38f: v38f = GT v38e, v38b
    0x390: v390(0x398) = CONST 
    0x393: JUMPI v390(0x398), v38f

    Begin block 0x394
    prev=[0x372], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x397: REVERT v394(0x0), v394(0x0)

    Begin block 0x398
    prev=[0x372], succ=[0x3cf]
    =================================
    0x399: v399(0x2) = CONST 
    0x39c: v39c = SLOAD v399(0x2)
    0x39e: v39e = ADD v363, v39c
    0x3a0: SSTORE v399(0x2), v39e
    0x3a1: v3a1(0x1) = CONST 
    0x3a3: v3a3(0xa0) = CONST 
    0x3a5: v3a5(0x2) = CONST 
    0x3a7: v3a7(0x10000000000000000000000000000000000000000) = EXP v3a5(0x2), v3a3(0xa0)
    0x3a8: v3a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a7(0x10000000000000000000000000000000000000000), v3a1(0x1)
    0x3aa: v3aa = AND v341arg1, v3a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ab: v3ab(0x0) = CONST 
    0x3af: MSTORE v3ab(0x0), v3aa
    0x3b0: v3b0(0x4) = CONST 
    0x3b2: v3b2(0x20) = CONST 
    0x3b4: MSTORE v3b2(0x20), v3b0(0x4)
    0x3b5: v3b5(0x40) = CONST 
    0x3b8: v3b8 = SHA3 v3ab(0x0), v3b5(0x40)
    0x3ba: v3ba = SLOAD v3b8
    0x3bc: v3bc = ADD v363, v3ba
    0x3be: SSTORE v3b8, v3bc
    0x3bf: v3bf(0x3cf) = CONST 
    0x3c3: v3c3(0x64) = CONST 
    0x3c5: v3c5(0xffffffff) = CONST 
    0x3ca: v3ca(0xce0) = CONST 
    0x3cd: v3cd(0xce0) = AND v3ca(0xce0), v3c5(0xffffffff)
    0x3ce: v3ce_0 = CALLPRIVATE v3cd(0xce0), v3c3(0x64), v341arg0, v3bf(0x3cf)

    Begin block 0x3cf
    prev=[0x398], succ=[0x3e2]
    =================================
    0x3d2: v3d2(0x3e2) = CONST 
    0x3d6: v3d6(0x55) = CONST 
    0x3d8: v3d8(0xffffffff) = CONST 
    0x3dd: v3dd(0xcfc) = CONST 
    0x3e0: v3e0(0xcfc) = AND v3dd(0xcfc), v3d8(0xffffffff)
    0x3e1: v3e1_0 = CALLPRIVATE v3e0(0xcfc), v3d6(0x55), v3ce_0, v3d2(0x3e2)

    Begin block 0x3e2
    prev=[0x3cf], succ=[0x400]
    =================================
    0x3e3: v3e3(0x5) = CONST 
    0x3e6: v3e6 = SLOAD v3e3(0x5)
    0x3e9: v3e9 = ADD v3e1_0, v3e6
    0x3ed: SSTORE v3e3(0x5), v3e9
    0x3ee: v3ee(0x2) = CONST 
    0x3f0: v3f0 = SLOAD v3ee(0x2)
    0x3f1: v3f1(0x400) = CONST 
    0x3f6: v3f6(0xffffffff) = CONST 
    0x3fb: v3fb(0xce0) = CONST 
    0x3fe: v3fe(0xce0) = AND v3fb(0xce0), v3f6(0xffffffff)
    0x3ff: v3ff_0 = CALLPRIVATE v3fe(0xce0), v3f0, v3e9, v3f1(0x400)

    Begin block 0x400
    prev=[0x3e2], succ=[0x415, 0x416]
    =================================
    0x401: v401(0x6) = CONST 
    0x405: SSTORE v401(0x6), v3ff_0
    0x406: v406(0x8) = CONST 
    0x409: v409(0xa) = CONST 
    0x40b: v40b = MUL v409(0xa), v3ff_0
    0x40c: v40c = DIV v40b, v406(0x8)
    0x40f: v40f = ISZERO v40c
    0x410: v410 = ISZERO v40f
    0x411: v411(0x416) = CONST 
    0x414: JUMPI v411(0x416), v410

    Begin block 0x415
    prev=[0x400], succ=[]
    =================================
    0x415: THROW 

    Begin block 0x416
    prev=[0x400], succ=[0x422, 0x426]
    =================================
    0x417: v417 = MOD v341arg0, v40c
    0x41a: v41a(0x0) = CONST 
    0x41d: v41d = GT v417, v41a(0x0)
    0x41e: v41e(0x426) = CONST 
    0x421: JUMPI v41e(0x426), v41d

    Begin block 0x422
    prev=[0x416], succ=[]
    =================================
    0x422: v422(0x0) = CONST 
    0x425: REVERT v422(0x0), v422(0x0)

    Begin block 0x426
    prev=[0x416], succ=[0x47b]
    =================================
    0x427: v427(0x40) = CONST 
    0x42a: v42a = MLOAD v427(0x40)
    0x42d: MSTORE v42a, v363
    0x42f: v42f = MLOAD v427(0x40)
    0x430: v430(0x1) = CONST 
    0x432: v432(0xa0) = CONST 
    0x434: v434(0x2) = CONST 
    0x436: v436(0x10000000000000000000000000000000000000000) = EXP v434(0x2), v432(0xa0)
    0x437: v437(0xffffffffffffffffffffffffffffffffffffffff) = SUB v436(0x10000000000000000000000000000000000000000), v430(0x1)
    0x439: v439 = AND v341arg1, v437(0xffffffffffffffffffffffffffffffffffffffff)
    0x43b: v43b = ADDRESS 
    0x43d: v43d(0x0) = CONST 
    0x440: v440 = MLOAD v43d(0x0)
    0x441: v441(0x20) = CONST 
    0x443: v443(0xd2f) = CONST 
    0x44b: MSTORE v43d(0x0), v440
    0x44f: v44f = SUB v42a, v42f
    0x450: v450(0x20) = CONST 
    0x452: v452 = ADD v450(0x20), v44f
    0x454: LOG3 v42f, v452, v33c84(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v43b, v439
    0x455: v455(0x0) = CONST 
    0x458: v458 = SLOAD v455(0x0)
    0x45f: v45f(0x1) = CONST 
    0x461: v461(0xa0) = CONST 
    0x463: v463(0x2) = CONST 
    0x465: v465(0x10000000000000000000000000000000000000000) = EXP v463(0x2), v461(0xa0)
    0x466: v466(0xffffffffffffffffffffffffffffffffffffffff) = SUB v465(0x10000000000000000000000000000000000000000), v45f(0x1)
    0x467: v467 = AND v466(0xffffffffffffffffffffffffffffffffffffffff), v458
    0x468: v468(0x8fc) = CONST 
    0x46b: v46b(0x47b) = CONST 
    0x46f: v46f(0x5) = CONST 
    0x471: v471(0xffffffff) = CONST 
    0x476: v476(0xcfc) = CONST 
    0x479: v479(0xcfc) = AND v476(0xcfc), v471(0xffffffff)
    0x47a: v47a_0 = CALLPRIVATE v479(0xcfc), v46f(0x5), v3ce_0, v46b(0x47b)
    0x33c84: v33c84(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x47b
    prev=[0x426], succ=[0x49a, 0x4a3]
    =================================
    0x47c: v47c(0x40) = CONST 
    0x47e: v47e = MLOAD v47c(0x40)
    0x480: v480 = ISZERO v47a_0
    0x483: v483 = MUL v468(0x8fc), v480
    0x485: v485(0x0) = CONST 
    0x48d: v48d = CALL v483, v467, v47a_0, v47e, v485(0x0), v47e, v485(0x0)
    0x493: v493 = ISZERO v48d
    0x495: v495 = ISZERO v493
    0x496: v496(0x4a3) = CONST 
    0x499: JUMPI v496(0x4a3), v495

    Begin block 0x49a
    prev=[0x47b], succ=[]
    =================================
    0x49a: v49a = RETURNDATASIZE 
    0x49b: v49b(0x0) = CONST 
    0x49e: RETURNDATACOPY v49b(0x0), v49b(0x0), v49a
    0x49f: v49f = RETURNDATASIZE 
    0x4a0: v4a0(0x0) = CONST 
    0x4a2: REVERT v4a0(0x0), v49f

    Begin block 0x4a3
    prev=[0x47b], succ=[0x4cd]
    =================================
    0x4a5: v4a5(0x476371dd2bb73e800631f5acfea5b5c0178aa605) = CONST 
    0x4ba: v4ba(0x8fc) = CONST 
    0x4bd: v4bd(0x4cd) = CONST 
    0x4c1: v4c1(0x5) = CONST 
    0x4c3: v4c3(0xffffffff) = CONST 
    0x4c8: v4c8(0xcfc) = CONST 
    0x4cb: v4cb(0xcfc) = AND v4c8(0xcfc), v4c3(0xffffffff)
    0x4cc: v4cc_0 = CALLPRIVATE v4cb(0xcfc), v4c1(0x5), v3ce_0, v4bd(0x4cd)

    Begin block 0x4cd
    prev=[0x4a3], succ=[0x4ec, 0x4f5]
    =================================
    0x4ce: v4ce(0x40) = CONST 
    0x4d0: v4d0 = MLOAD v4ce(0x40)
    0x4d2: v4d2 = ISZERO v4cc_0
    0x4d5: v4d5 = MUL v4ba(0x8fc), v4d2
    0x4d7: v4d7(0x0) = CONST 
    0x4df: v4df = CALL v4d5, v4a5(0x476371dd2bb73e800631f5acfea5b5c0178aa605), v4cc_0, v4d0, v4d7(0x0), v4d0, v4d7(0x0)
    0x4e5: v4e5 = ISZERO v4df
    0x4e7: v4e7 = ISZERO v4e5
    0x4e8: v4e8(0x4f5) = CONST 
    0x4eb: JUMPI v4e8(0x4f5), v4e7

    Begin block 0x4ec
    prev=[0x4cd], succ=[]
    =================================
    0x4ec: v4ec = RETURNDATASIZE 
    0x4ed: v4ed(0x0) = CONST 
    0x4f0: RETURNDATACOPY v4ed(0x0), v4ed(0x0), v4ec
    0x4f1: v4f1 = RETURNDATASIZE 
    0x4f2: v4f2(0x0) = CONST 
    0x4f4: REVERT v4f2(0x0), v4f1

    Begin block 0x4f5
    prev=[0x4cd], succ=[0x523, 0x52c]
    =================================
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fa: v4fa(0x1) = CONST 
    0x4fc: v4fc(0xa0) = CONST 
    0x4fe: v4fe(0x2) = CONST 
    0x500: v500(0x10000000000000000000000000000000000000000) = EXP v4fe(0x2), v4fc(0xa0)
    0x501: v501(0xffffffffffffffffffffffffffffffffffffffff) = SUB v500(0x10000000000000000000000000000000000000000), v4fa(0x1)
    0x503: v503 = AND v341arg1, v501(0xffffffffffffffffffffffffffffffffffffffff)
    0x506: v506 = ISZERO v417
    0x507: v507(0x8fc) = CONST 
    0x50a: v50a = MUL v507(0x8fc), v506
    0x50e: v50e(0x0) = CONST 
    0x516: v516 = CALL v50a, v503, v417, v4f9, v50e(0x0), v4f9, v50e(0x0)
    0x51c: v51c = ISZERO v516
    0x51e: v51e = ISZERO v51c
    0x51f: v51f(0x52c) = CONST 
    0x522: JUMPI v51f(0x52c), v51e

    Begin block 0x523
    prev=[0x4f5], succ=[]
    =================================
    0x523: v523 = RETURNDATASIZE 
    0x524: v524(0x0) = CONST 
    0x527: RETURNDATACOPY v524(0x0), v524(0x0), v523
    0x528: v528 = RETURNDATASIZE 
    0x529: v529(0x0) = CONST 
    0x52b: REVERT v529(0x0), v528

    Begin block 0x52c
    prev=[0x4f5], succ=[]
    =================================
    0x533: RETURNPRIVATE v341arg2

}

function fallback()() public {
    Begin block 0xc4
    prev=[], succ=[0xcd, 0xd1]
    =================================
    0xc5: vc5(0x0) = CONST 
    0xc7: vc7 = CALLVALUE 
    0xc8: vc8 = GT vc7, vc5(0x0)
    0xc9: vc9(0xd1) = CONST 
    0xcc: JUMPI vc9(0xd1), vc8

    Begin block 0xcd
    prev=[0xc4], succ=[]
    =================================
    0xcd: vcd(0x0) = CONST 
    0xd0: REVERT vcd(0x0), vcd(0x0)

    Begin block 0xd1
    prev=[0xc4], succ=[0xe1, 0xe5]
    =================================
    0xd2: vd2(0x2386f26fc10000) = CONST 
    0xda: vda = CALLVALUE 
    0xdb: vdb = LT vda, vd2(0x2386f26fc10000)
    0xdc: vdc = ISZERO vdb
    0xdd: vdd(0xe5) = CONST 
    0xe0: JUMPI vdd(0xe5), vdc

    Begin block 0xe1
    prev=[0xd1], succ=[]
    =================================
    0xe1: ve1(0x0) = CONST 
    0xe4: REVERT ve1(0x0), ve1(0x0)

    Begin block 0xe5
    prev=[0xd1], succ=[0xf6, 0xfa]
    =================================
    0xe6: ve6(0x8ac7230489e80000) = CONST 
    0xef: vef = CALLVALUE 
    0xf0: vf0 = GT vef, ve6(0x8ac7230489e80000)
    0xf1: vf1 = ISZERO vf0
    0xf2: vf2(0xfa) = CONST 
    0xf5: JUMPI vf2(0xfa), vf1

    Begin block 0xf6
    prev=[0xe5], succ=[]
    =================================
    0xf6: vf6(0x0) = CONST 
    0xf9: REVERT vf6(0x0), vf6(0x0)

    Begin block 0xfa
    prev=[0xe5], succ=[0xd684]
    =================================
    0xfb: vfb(0xd684) = CONST 
    0xfe: vfe = CALLER 
    0xff: vff = CALLVALUE 
    0x100: v100(0x341) = CONST 
    0x103: CALLPRIVATE v100(0x341), vff, vfe, vfb(0xd684)

    Begin block 0xd684
    prev=[0xfa], succ=[]
    =================================
    0xd685: STOP 

}

function 0xce0(vce0arg0, vce0arg1, vce0arg2) private {
    Begin block 0xce0
    prev=[], succ=[0xced, 0xcee]
    =================================
    0xce1: vce1(0x0) = CONST 
    0xce7: vce7 = ISZERO vce0arg0
    0xce8: vce8 = ISZERO vce7
    0xce9: vce9(0xcee) = CONST 
    0xcec: JUMPI vce9(0xcee), vce8

    Begin block 0xced
    prev=[0xce0], succ=[]
    =================================
    0xced: THROW 

    Begin block 0xcee
    prev=[0xce0], succ=[0x10d1c]
    =================================
    0xcef: vcef = DIV vce0arg1, vce0arg0
    0x6b12: v6b12(0x10d1c) = CONST 
    0x6b32: JUMP v6b12(0x10d1c)

    Begin block 0x10d1c
    prev=[0xcee], succ=[]
    =================================
    0x10d22: RETURNPRIVATE vce0arg2, vcef

}

function 0xcfc(vcfcarg0, vcfcarg1, vcfcarg2) private {
    Begin block 0xcfc
    prev=[], succ=[0xd07, 0xd0f]
    =================================
    0xcfd: vcfd(0x0) = CONST 
    0xd01: vd01 = ISZERO vcfcarg1
    0xd02: vd02 = ISZERO vd01
    0xd03: vd03(0xd0f) = CONST 
    0xd06: JUMPI vd03(0xd0f), vd02

    Begin block 0xd07
    prev=[0xcfc], succ=[0x10cf6]
    =================================
    0xd07: vd07(0x0) = CONST 
    0xd0b: vd0b(0x10cf6) = CONST 
    0xd0e: JUMP vd0b(0x10cf6)

    Begin block 0x10cf6
    prev=[0xd07], succ=[]
    =================================
    0x10cfc: RETURNPRIVATE vcfcarg2, vd07(0x0)

    Begin block 0xd0f
    prev=[0xcfc], succ=[0xd1e, 0xd1f]
    =================================
    0xd13: vd13 = MUL vcfcarg0, vcfcarg1
    0xd18: vd18 = ISZERO vcfcarg1
    0xd19: vd19 = ISZERO vd18
    0xd1a: vd1a(0xd1f) = CONST 
    0xd1d: JUMPI vd1a(0xd1f), vd19

    Begin block 0xd1e
    prev=[0xd0f], succ=[]
    =================================
    0xd1e: THROW 

    Begin block 0xd1f
    prev=[0xd0f], succ=[0xd26, 0xd27]
    =================================
    0xd20: vd20 = DIV vd13, vcfcarg1
    0xd21: vd21 = EQ vd20, vcfcarg0
    0xd22: vd22(0xd27) = CONST 
    0xd25: JUMPI vd22(0xd27), vd21

    Begin block 0xd26
    prev=[0xd1f], succ=[]
    =================================
    0xd26: THROW 

    Begin block 0xd27
    prev=[0xd1f], succ=[]
    =================================
    0xd2d: RETURNPRIVATE vcfcarg2, vd13

}

