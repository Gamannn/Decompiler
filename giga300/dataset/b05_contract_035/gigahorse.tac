// ---- Gigahorse recovered facts ----
// Contract: b05_contract_035
// Public functions (14):
//   additional(uint256)  [0xfea7bcfb]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   collectAirDropTokenBack(uint256)  [0xe2edfc20]
//   collectEtherBack()  [0x6e56dce5]
//   collectOtherTokens(address)  [0x64e2ec50]
//   collectorAddress()  [0xc973c2e3]
//   fallback()  [0x00000000]
//   getTokenBalance(address,address)  [0xc489744b]
//   modifyCollectorAddress(address)  [0x19583b05]
//   owner()  [0x8da5cb5b]
//   tokenRewardContract()  [0x33caaa43]
//   totalAirDropToken()  [0xdcaf391e]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (6):
//   additional(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   burn(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   collectAirDropTokenBack(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   fallback() guarded by 0x4
//   modifyCollectorAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x10a7a]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x7e7a: v7e7a(0x10a7a) = CONST 
    0x7e9a: JUMPI v7e7a(0x10a7a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1147a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x19583b05) = CONST 
    0x3b: v3b = EQ v34, v35(0x19583b05)
    0x887a: v887a(0x1147a) = CONST 
    0x889a: JUMPI v887a(0x1147a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x11e7a]
    =================================
    0x41: v41(0x33caaa43) = CONST 
    0x46: v46 = EQ v41(0x33caaa43), v34
    0x927a: v927a(0x11e7a) = CONST 
    0x929a: JUMPI v927a(0x11e7a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1287a]
    =================================
    0x4c: v4c(0x42966c68) = CONST 
    0x51: v51 = EQ v4c(0x42966c68), v34
    0x9c7a: v9c7a(0x1287a) = CONST 
    0x9c9a: JUMPI v9c7a(0x1287a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x1327a]
    =================================
    0x57: v57(0x64e2ec50) = CONST 
    0x5c: v5c = EQ v57(0x64e2ec50), v34
    0xa67a: va67a(0x1327a) = CONST 
    0xa69a: JUMPI va67a(0x1327a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x13c7a]
    =================================
    0x62: v62(0x6e56dce5) = CONST 
    0x67: v67 = EQ v62(0x6e56dce5), v34
    0xb07a: vb07a(0x13c7a) = CONST 
    0xb09a: JUMPI vb07a(0x13c7a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1467a]
    =================================
    0x6d: v6d(0x70a08231) = CONST 
    0x72: v72 = EQ v6d(0x70a08231), v34
    0xba7a: vba7a(0x1467a) = CONST 
    0xba9a: JUMPI vba7a(0x1467a), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1507a]
    =================================
    0x78: v78(0x8da5cb5b) = CONST 
    0x7d: v7d = EQ v78(0x8da5cb5b), v34
    0xc47a: vc47a(0x1507a) = CONST 
    0xc49a: JUMPI vc47a(0x1507a), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x15a7a]
    =================================
    0x83: v83(0xc489744b) = CONST 
    0x88: v88 = EQ v83(0xc489744b), v34
    0xce7a: vce7a(0x15a7a) = CONST 
    0xce9a: JUMPI vce7a(0x15a7a), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x1647a]
    =================================
    0x8e: v8e(0xc973c2e3) = CONST 
    0x93: v93 = EQ v8e(0xc973c2e3), v34
    0xd87a: vd87a(0x1647a) = CONST 
    0xd89a: JUMPI vd87a(0x1647a), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x16e7a]
    =================================
    0x99: v99(0xdcaf391e) = CONST 
    0x9e: v9e = EQ v99(0xdcaf391e), v34
    0xe27a: ve27a(0x16e7a) = CONST 
    0xe29a: JUMPI ve27a(0x16e7a), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x1787a]
    =================================
    0xa4: va4(0xe2edfc20) = CONST 
    0xa9: va9 = EQ va4(0xe2edfc20), v34
    0xec7a: vec7a(0x1787a) = CONST 
    0xec9a: JUMPI vec7a(0x1787a), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x1827a]
    =================================
    0xaf: vaf(0xf2fde38b) = CONST 
    0xb4: vb4 = EQ vaf(0xf2fde38b), v34
    0xf67a: vf67a(0x1827a) = CONST 
    0xf69a: JUMPI vf67a(0x1827a), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0x10a7a, 0x18c7a]
    =================================
    0xba: vba(0xfea7bcfb) = CONST 
    0xbf: vbf = EQ vba(0xfea7bcfb), v34
    0x1007a: v1007a(0x18c7a) = CONST 
    0x1009a: JUMPI v1007a(0x18c7a), vbf

    Begin block 0x10a7a
    prev=[0x0, 0xb9], succ=[]
    =================================
    0x10a9a: v10a9a(0xc4) = CONST 
    0x10aba: CALLPRIVATE v10a9a(0xc4)

    Begin block 0x18c7a
    prev=[0xb9], succ=[]
    =================================
    0x18c9a: v18c9a(0x381) = CONST 
    0x18cba: CALLPRIVATE v18c9a(0x381)

    Begin block 0x1827a
    prev=[0xae], succ=[]
    =================================
    0x1829a: v1829a(0x360) = CONST 
    0x182ba: CALLPRIVATE v1829a(0x360)

    Begin block 0x1787a
    prev=[0xa3], succ=[]
    =================================
    0x1789a: v1789a(0x348) = CONST 
    0x178ba: CALLPRIVATE v1789a(0x348)

    Begin block 0x16e7a
    prev=[0x98], succ=[]
    =================================
    0x16e9a: v16e9a(0x333) = CONST 
    0x16eba: CALLPRIVATE v16e9a(0x333)

    Begin block 0x1647a
    prev=[0x8d], succ=[]
    =================================
    0x1649a: v1649a(0x31e) = CONST 
    0x164ba: CALLPRIVATE v1649a(0x31e)

    Begin block 0x15a7a
    prev=[0x82], succ=[]
    =================================
    0x15a9a: v15a9a(0x2f7) = CONST 
    0x15aba: CALLPRIVATE v15a9a(0x2f7)

    Begin block 0x1507a
    prev=[0x77], succ=[]
    =================================
    0x1509a: v1509a(0x2e2) = CONST 
    0x150ba: CALLPRIVATE v1509a(0x2e2)

    Begin block 0x1467a
    prev=[0x6c], succ=[]
    =================================
    0x1469a: v1469a(0x2af) = CONST 
    0x146ba: CALLPRIVATE v1469a(0x2af)

    Begin block 0x13c7a
    prev=[0x61], succ=[]
    =================================
    0x13c9a: v13c9a(0x29a) = CONST 
    0x13cba: CALLPRIVATE v13c9a(0x29a)

    Begin block 0x1327a
    prev=[0x56], succ=[]
    =================================
    0x1329a: v1329a(0x279) = CONST 
    0x132ba: CALLPRIVATE v1329a(0x279)

    Begin block 0x1287a
    prev=[0x4b], succ=[]
    =================================
    0x1289a: v1289a(0x25f) = CONST 
    0x128ba: CALLPRIVATE v1289a(0x25f)

    Begin block 0x11e7a
    prev=[0x40], succ=[]
    =================================
    0x11e9a: v11e9a(0x22e) = CONST 
    0x11eba: CALLPRIVATE v11e9a(0x22e)

    Begin block 0x1147a
    prev=[0xd], succ=[]
    =================================
    0x1149a: v1149a(0x1f9) = CONST 
    0x114ba: CALLPRIVATE v1149a(0x1f9)

}

function modifyCollectorAddress(address)() public {
    Begin block 0x1f9
    prev=[], succ=[0x201, 0x205]
    =================================
    0x1fa: v1fa = CALLVALUE 
    0x1fc: v1fc = ISZERO v1fa
    0x1fd: v1fd(0x205) = CONST 
    0x200: JUMPI v1fd(0x205), v1fc

    Begin block 0x201
    prev=[0x1f9], succ=[]
    =================================
    0x201: v201(0x0) = CONST 
    0x204: REVERT v201(0x0), v201(0x0)

    Begin block 0x205
    prev=[0x1f9], succ=[0x404]
    =================================
    0x207: v207(0x3c54) = CONST 
    0x20a: v20a(0x1) = CONST 
    0x20c: v20c(0xa0) = CONST 
    0x20e: v20e(0x2) = CONST 
    0x210: v210(0x10000000000000000000000000000000000000000) = EXP v20e(0x2), v20c(0xa0)
    0x211: v211(0xffffffffffffffffffffffffffffffffffffffff) = SUB v210(0x10000000000000000000000000000000000000000), v20a(0x1)
    0x212: v212(0x4) = CONST 
    0x214: v214 = CALLDATALOAD v212(0x4)
    0x215: v215 = AND v214, v211(0xffffffffffffffffffffffffffffffffffffffff)
    0x216: v216(0x404) = CONST 
    0x219: JUMP v216(0x404)

    Begin block 0x404
    prev=[0x205], succ=[0x418, 0x41c]
    =================================
    0x405: v405(0x0) = CONST 
    0x408: v408 = SLOAD v405(0x0)
    0x409: v409(0x1) = CONST 
    0x40b: v40b(0xa0) = CONST 
    0x40d: v40d(0x2) = CONST 
    0x40f: v40f(0x10000000000000000000000000000000000000000) = EXP v40d(0x2), v40b(0xa0)
    0x410: v410(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40f(0x10000000000000000000000000000000000000000), v409(0x1)
    0x411: v411 = AND v410(0xffffffffffffffffffffffffffffffffffffffff), v408
    0x412: v412 = CALLER 
    0x413: v413 = EQ v412, v411
    0x414: v414(0x41c) = CONST 
    0x417: JUMPI v414(0x41c), v413

    Begin block 0x418
    prev=[0x404], succ=[]
    =================================
    0x418: v418(0x0) = CONST 
    0x41b: REVERT v418(0x0), v418(0x0)

    Begin block 0x41c
    prev=[0x404], succ=[0x3c54]
    =================================
    0x41d: v41d(0x3) = CONST 
    0x420: v420 = SLOAD v41d(0x3)
    0x421: v421(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x436: v436(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v421(0xffffffffffffffffffffffffffffffffffffffff)
    0x437: v437 = AND v436(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v420
    0x438: v438(0x1) = CONST 
    0x43a: v43a(0xa0) = CONST 
    0x43c: v43c(0x2) = CONST 
    0x43e: v43e(0x10000000000000000000000000000000000000000) = EXP v43c(0x2), v43a(0xa0)
    0x43f: v43f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v43e(0x10000000000000000000000000000000000000000), v438(0x1)
    0x443: v443 = AND v43f(0xffffffffffffffffffffffffffffffffffffffff), v215
    0x447: v447 = OR v443, v437
    0x44a: SSTORE v41d(0x3), v447
    0x44c: JUMP v207(0x3c54)

    Begin block 0x3c54
    prev=[0x41c], succ=[]
    =================================
    0x3c55: v3c55(0x40) = CONST 
    0x3c58: v3c58 = MLOAD v3c55(0x40)
    0x3c5a: v3c5a = ISZERO v405(0x0)
    0x3c5b: v3c5b = ISZERO v3c5a
    0x3c5d: MSTORE v3c58, v3c5b
    0x3c5e: v3c5e = MLOAD v3c55(0x40)
    0x3c62: v3c62 = SUB v3c58, v3c5e
    0x3c63: v3c63(0x20) = CONST 
    0x3c65: v3c65 = ADD v3c63(0x20), v3c62
    0x3c67: RETURN v3c5e, v3c65

}

function tokenRewardContract()() public {
    Begin block 0x22e
    prev=[], succ=[0x236, 0x23a]
    =================================
    0x22f: v22f = CALLVALUE 
    0x231: v231 = ISZERO v22f
    0x232: v232(0x23a) = CONST 
    0x235: JUMPI v232(0x23a), v231

    Begin block 0x236
    prev=[0x22e], succ=[]
    =================================
    0x236: v236(0x0) = CONST 
    0x239: REVERT v236(0x0), v236(0x0)

    Begin block 0x23a
    prev=[0x22e], succ=[0x44d]
    =================================
    0x23c: v23c(0x3c87) = CONST 
    0x23f: v23f(0x44d) = CONST 
    0x242: JUMP v23f(0x44d)

    Begin block 0x44d
    prev=[0x23a], succ=[0x3c87]
    =================================
    0x44e: v44e(0x1) = CONST 
    0x450: v450 = SLOAD v44e(0x1)
    0x451: v451(0x1) = CONST 
    0x453: v453(0xa0) = CONST 
    0x455: v455(0x2) = CONST 
    0x457: v457(0x10000000000000000000000000000000000000000) = EXP v455(0x2), v453(0xa0)
    0x458: v458(0xffffffffffffffffffffffffffffffffffffffff) = SUB v457(0x10000000000000000000000000000000000000000), v451(0x1)
    0x459: v459 = AND v458(0xffffffffffffffffffffffffffffffffffffffff), v450
    0x45b: JUMP v23c(0x3c87)

    Begin block 0x3c87
    prev=[0x44d], succ=[]
    =================================
    0x3c88: v3c88(0x40) = CONST 
    0x3c8b: v3c8b = MLOAD v3c88(0x40)
    0x3c8c: v3c8c(0x1) = CONST 
    0x3c8e: v3c8e(0xa0) = CONST 
    0x3c90: v3c90(0x2) = CONST 
    0x3c92: v3c92(0x10000000000000000000000000000000000000000) = EXP v3c90(0x2), v3c8e(0xa0)
    0x3c93: v3c93(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c92(0x10000000000000000000000000000000000000000), v3c8c(0x1)
    0x3c96: v3c96 = AND v459, v3c93(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c98: MSTORE v3c8b, v3c96
    0x3c99: v3c99 = MLOAD v3c88(0x40)
    0x3c9d: v3c9d = SUB v3c8b, v3c99
    0x3c9e: v3c9e(0x20) = CONST 
    0x3ca0: v3ca0 = ADD v3c9e(0x20), v3c9d
    0x3ca2: RETURN v3c99, v3ca0

}

function burn(uint256)() public {
    Begin block 0x25f
    prev=[], succ=[0x267, 0x26b]
    =================================
    0x260: v260 = CALLVALUE 
    0x262: v262 = ISZERO v260
    0x263: v263(0x26b) = CONST 
    0x266: JUMPI v263(0x26b), v262

    Begin block 0x267
    prev=[0x25f], succ=[]
    =================================
    0x267: v267(0x0) = CONST 
    0x26a: REVERT v267(0x0), v267(0x0)

    Begin block 0x26b
    prev=[0x25f], succ=[0x45c]
    =================================
    0x26d: v26d(0x3cc2) = CONST 
    0x270: v270(0x4) = CONST 
    0x272: v272 = CALLDATALOAD v270(0x4)
    0x273: v273(0x45c) = CONST 
    0x276: JUMP v273(0x45c)

    Begin block 0x45c
    prev=[0x26b], succ=[0x46f, 0x473]
    =================================
    0x45d: v45d(0x0) = CONST 
    0x45f: v45f = SLOAD v45d(0x0)
    0x460: v460(0x1) = CONST 
    0x462: v462(0xa0) = CONST 
    0x464: v464(0x2) = CONST 
    0x466: v466(0x10000000000000000000000000000000000000000) = EXP v464(0x2), v462(0xa0)
    0x467: v467(0xffffffffffffffffffffffffffffffffffffffff) = SUB v466(0x10000000000000000000000000000000000000000), v460(0x1)
    0x468: v468 = AND v467(0xffffffffffffffffffffffffffffffffffffffff), v45f
    0x469: v469 = CALLER 
    0x46a: v46a = EQ v469, v468
    0x46b: v46b(0x473) = CONST 
    0x46e: JUMPI v46b(0x473), v46a

    Begin block 0x46f
    prev=[0x45c], succ=[]
    =================================
    0x46f: v46f(0x0) = CONST 
    0x472: REVERT v46f(0x0), v46f(0x0)

    Begin block 0x473
    prev=[0x45c], succ=[0x47c, 0x480]
    =================================
    0x474: v474(0x0) = CONST 
    0x477: v477 = GT v272, v474(0x0)
    0x478: v478(0x480) = CONST 
    0x47b: JUMPI v478(0x480), v477

    Begin block 0x47c
    prev=[0x473], succ=[]
    =================================
    0x47c: v47c(0x0) = CONST 
    0x47f: REVERT v47c(0x0), v47c(0x0)

    Begin block 0x480
    prev=[0x473], succ=[0x493]
    =================================
    0x481: v481(0x2) = CONST 
    0x483: v483 = SLOAD v481(0x2)
    0x484: v484(0x493) = CONST 
    0x489: v489(0xffffffff) = CONST 
    0x48e: v48e(0x3f2) = CONST 
    0x491: v491(0x3f2) = AND v48e(0x3f2), v489(0xffffffff)
    0x492: v492_0 = CALLPRIVATE v491(0x3f2), v272, v483, v484(0x493)

    Begin block 0x493
    prev=[0x480], succ=[0x3cc2]
    =================================
    0x494: v494(0x2) = CONST 
    0x496: SSTORE v494(0x2), v492_0
    0x497: v497(0x40) = CONST 
    0x49a: v49a = MLOAD v497(0x40)
    0x49d: MSTORE v49a, v272
    0x49f: v49f = MLOAD v497(0x40)
    0x4a0: v4a0(0xb90306ad06b2a6ff86ddc9327db583062895ef6540e62dc50add009db5b356eb) = CONST 
    0x4c4: v4c4 = SUB v49a, v49f
    0x4c5: v4c5(0x20) = CONST 
    0x4c7: v4c7 = ADD v4c5(0x20), v4c4
    0x4c9: LOG1 v49f, v4c7, v4a0(0xb90306ad06b2a6ff86ddc9327db583062895ef6540e62dc50add009db5b356eb)
    0x4cb: JUMP v26d(0x3cc2)

    Begin block 0x3cc2
    prev=[0x493], succ=[]
    =================================
    0x3cc3: STOP 

}

function collectOtherTokens(address)() public {
    Begin block 0x279
    prev=[], succ=[0x281, 0x285]
    =================================
    0x27a: v27a = CALLVALUE 
    0x27c: v27c = ISZERO v27a
    0x27d: v27d(0x285) = CONST 
    0x280: JUMPI v27d(0x285), v27c

    Begin block 0x281
    prev=[0x279], succ=[]
    =================================
    0x281: v281(0x0) = CONST 
    0x284: REVERT v281(0x0), v281(0x0)

    Begin block 0x285
    prev=[0x279], succ=[0x3ce3]
    =================================
    0x287: v287(0x3ce3) = CONST 
    0x28a: v28a(0x1) = CONST 
    0x28c: v28c(0xa0) = CONST 
    0x28e: v28e(0x2) = CONST 
    0x290: v290(0x10000000000000000000000000000000000000000) = EXP v28e(0x2), v28c(0xa0)
    0x291: v291(0xffffffffffffffffffffffffffffffffffffffff) = SUB v290(0x10000000000000000000000000000000000000000), v28a(0x1)
    0x292: v292(0x4) = CONST 
    0x294: v294 = CALLDATALOAD v292(0x4)
    0x295: v295 = AND v294, v291(0xffffffffffffffffffffffffffffffffffffffff)
    0x296: v296(0x4cc) = CONST 
    0x299: v299_0 = CALLPRIVATE v296(0x4cc), v295, v287(0x3ce3)

    Begin block 0x3ce3
    prev=[0x285], succ=[]
    =================================
    0x3ce4: v3ce4(0x40) = CONST 
    0x3ce7: v3ce7 = MLOAD v3ce4(0x40)
    0x3ce9: v3ce9 = ISZERO v299_0
    0x3cea: v3cea = ISZERO v3ce9
    0x3cec: MSTORE v3ce7, v3cea
    0x3ced: v3ced = MLOAD v3ce4(0x40)
    0x3cf1: v3cf1 = SUB v3ce7, v3ced
    0x3cf2: v3cf2(0x20) = CONST 
    0x3cf4: v3cf4 = ADD v3cf2(0x20), v3cf1
    0x3cf6: RETURN v3ced, v3cf4

}

function collectEtherBack()() public {
    Begin block 0x29a
    prev=[], succ=[0x2a2, 0x2a6]
    =================================
    0x29b: v29b = CALLVALUE 
    0x29d: v29d = ISZERO v29b
    0x29e: v29e(0x2a6) = CONST 
    0x2a1: JUMPI v29e(0x2a6), v29d

    Begin block 0x2a2
    prev=[0x29a], succ=[]
    =================================
    0x2a2: v2a2(0x0) = CONST 
    0x2a5: REVERT v2a2(0x0), v2a2(0x0)

    Begin block 0x2a6
    prev=[0x29a], succ=[0x3d16]
    =================================
    0x2a8: v2a8(0x3d16) = CONST 
    0x2ab: v2ab(0x608) = CONST 
    0x2ae: CALLPRIVATE v2ab(0x608), v2a8(0x3d16)

    Begin block 0x3d16
    prev=[0x2a6], succ=[]
    =================================
    0x3d17: STOP 

}

function balanceOf(address)() public {
    Begin block 0x2af
    prev=[], succ=[0x2b7, 0x2bb]
    =================================
    0x2b0: v2b0 = CALLVALUE 
    0x2b2: v2b2 = ISZERO v2b0
    0x2b3: v2b3(0x2bb) = CONST 
    0x2b6: JUMPI v2b3(0x2bb), v2b2

    Begin block 0x2b7
    prev=[0x2af], succ=[]
    =================================
    0x2b7: v2b7(0x0) = CONST 
    0x2ba: REVERT v2b7(0x0), v2b7(0x0)

    Begin block 0x2bb
    prev=[0x2af], succ=[0x685]
    =================================
    0x2bd: v2bd(0x3d37) = CONST 
    0x2c0: v2c0(0x1) = CONST 
    0x2c2: v2c2(0xa0) = CONST 
    0x2c4: v2c4(0x2) = CONST 
    0x2c6: v2c6(0x10000000000000000000000000000000000000000) = EXP v2c4(0x2), v2c2(0xa0)
    0x2c7: v2c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c6(0x10000000000000000000000000000000000000000), v2c0(0x1)
    0x2c8: v2c8(0x4) = CONST 
    0x2ca: v2ca = CALLDATALOAD v2c8(0x4)
    0x2cb: v2cb = AND v2ca, v2c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cc: v2cc(0x685) = CONST 
    0x2cf: JUMP v2cc(0x685)

    Begin block 0x685
    prev=[0x2bb], succ=[0x3d37]
    =================================
    0x686: v686(0x4) = CONST 
    0x688: v688(0x20) = CONST 
    0x68a: MSTORE v688(0x20), v686(0x4)
    0x68b: v68b(0x0) = CONST 
    0x68f: MSTORE v68b(0x0), v2cb
    0x690: v690(0x40) = CONST 
    0x693: v693 = SHA3 v68b(0x0), v690(0x40)
    0x694: v694 = SLOAD v693
    0x696: JUMP v2bd(0x3d37)

    Begin block 0x3d37
    prev=[0x685], succ=[]
    =================================
    0x3d38: v3d38(0x40) = CONST 
    0x3d3b: v3d3b = MLOAD v3d38(0x40)
    0x3d3e: MSTORE v3d3b, v694
    0x3d3f: v3d3f = MLOAD v3d38(0x40)
    0x3d43: v3d43 = SUB v3d3b, v3d3f
    0x3d44: v3d44(0x20) = CONST 
    0x3d46: v3d46 = ADD v3d44(0x20), v3d43
    0x3d48: RETURN v3d3f, v3d46

}

function owner()() public {
    Begin block 0x2e2
    prev=[], succ=[0x2ea, 0x2ee]
    =================================
    0x2e3: v2e3 = CALLVALUE 
    0x2e5: v2e5 = ISZERO v2e3
    0x2e6: v2e6(0x2ee) = CONST 
    0x2e9: JUMPI v2e6(0x2ee), v2e5

    Begin block 0x2ea
    prev=[0x2e2], succ=[]
    =================================
    0x2ea: v2ea(0x0) = CONST 
    0x2ed: REVERT v2ea(0x0), v2ea(0x0)

    Begin block 0x2ee
    prev=[0x2e2], succ=[0x697]
    =================================
    0x2f0: v2f0(0x3d68) = CONST 
    0x2f3: v2f3(0x697) = CONST 
    0x2f6: JUMP v2f3(0x697)

    Begin block 0x697
    prev=[0x2ee], succ=[0x3d68]
    =================================
    0x698: v698(0x0) = CONST 
    0x69a: v69a = SLOAD v698(0x0)
    0x69b: v69b(0x1) = CONST 
    0x69d: v69d(0xa0) = CONST 
    0x69f: v69f(0x2) = CONST 
    0x6a1: v6a1(0x10000000000000000000000000000000000000000) = EXP v69f(0x2), v69d(0xa0)
    0x6a2: v6a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a1(0x10000000000000000000000000000000000000000), v69b(0x1)
    0x6a3: v6a3 = AND v6a2(0xffffffffffffffffffffffffffffffffffffffff), v69a
    0x6a5: JUMP v2f0(0x3d68)

    Begin block 0x3d68
    prev=[0x697], succ=[]
    =================================
    0x3d69: v3d69(0x40) = CONST 
    0x3d6c: v3d6c = MLOAD v3d69(0x40)
    0x3d6d: v3d6d(0x1) = CONST 
    0x3d6f: v3d6f(0xa0) = CONST 
    0x3d71: v3d71(0x2) = CONST 
    0x3d73: v3d73(0x10000000000000000000000000000000000000000) = EXP v3d71(0x2), v3d6f(0xa0)
    0x3d74: v3d74(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d73(0x10000000000000000000000000000000000000000), v3d6d(0x1)
    0x3d77: v3d77 = AND v6a3, v3d74(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d79: MSTORE v3d6c, v3d77
    0x3d7a: v3d7a = MLOAD v3d69(0x40)
    0x3d7e: v3d7e = SUB v3d6c, v3d7a
    0x3d7f: v3d7f(0x20) = CONST 
    0x3d81: v3d81 = ADD v3d7f(0x20), v3d7e
    0x3d83: RETURN v3d7a, v3d81

}

function getTokenBalance(address,address)() public {
    Begin block 0x2f7
    prev=[], succ=[0x2ff, 0x303]
    =================================
    0x2f8: v2f8 = CALLVALUE 
    0x2fa: v2fa = ISZERO v2f8
    0x2fb: v2fb(0x303) = CONST 
    0x2fe: JUMPI v2fb(0x303), v2fa

    Begin block 0x2ff
    prev=[0x2f7], succ=[]
    =================================
    0x2ff: v2ff(0x0) = CONST 
    0x302: REVERT v2ff(0x0), v2ff(0x0)

    Begin block 0x303
    prev=[0x2f7], succ=[0x3da3]
    =================================
    0x305: v305(0x3da3) = CONST 
    0x308: v308(0x1) = CONST 
    0x30a: v30a(0xa0) = CONST 
    0x30c: v30c(0x2) = CONST 
    0x30e: v30e(0x10000000000000000000000000000000000000000) = EXP v30c(0x2), v30a(0xa0)
    0x30f: v30f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30e(0x10000000000000000000000000000000000000000), v308(0x1)
    0x310: v310(0x4) = CONST 
    0x312: v312 = CALLDATALOAD v310(0x4)
    0x314: v314 = AND v30f(0xffffffffffffffffffffffffffffffffffffffff), v312
    0x316: v316(0x24) = CONST 
    0x318: v318 = CALLDATALOAD v316(0x24)
    0x319: v319 = AND v318, v30f(0xffffffffffffffffffffffffffffffffffffffff)
    0x31a: v31a(0x6a6) = CONST 
    0x31d: v31d_0 = CALLPRIVATE v31a(0x6a6), v319, v314, v305(0x3da3)

    Begin block 0x3da3
    prev=[0x303], succ=[]
    =================================
    0x3da4: v3da4(0x40) = CONST 
    0x3da7: v3da7 = MLOAD v3da4(0x40)
    0x3daa: MSTORE v3da7, v31d_0
    0x3dab: v3dab = MLOAD v3da4(0x40)
    0x3daf: v3daf = SUB v3da7, v3dab
    0x3db0: v3db0(0x20) = CONST 
    0x3db2: v3db2 = ADD v3db0(0x20), v3daf
    0x3db4: RETURN v3dab, v3db2

}

function collectorAddress()() public {
    Begin block 0x31e
    prev=[], succ=[0x326, 0x32a]
    =================================
    0x31f: v31f = CALLVALUE 
    0x321: v321 = ISZERO v31f
    0x322: v322(0x32a) = CONST 
    0x325: JUMPI v322(0x32a), v321

    Begin block 0x326
    prev=[0x31e], succ=[]
    =================================
    0x326: v326(0x0) = CONST 
    0x329: REVERT v326(0x0), v326(0x0)

    Begin block 0x32a
    prev=[0x31e], succ=[0x720]
    =================================
    0x32c: v32c(0x3dd4) = CONST 
    0x32f: v32f(0x720) = CONST 
    0x332: JUMP v32f(0x720)

    Begin block 0x720
    prev=[0x32a], succ=[0x3dd4]
    =================================
    0x721: v721(0x3) = CONST 
    0x723: v723 = SLOAD v721(0x3)
    0x724: v724(0x1) = CONST 
    0x726: v726(0xa0) = CONST 
    0x728: v728(0x2) = CONST 
    0x72a: v72a(0x10000000000000000000000000000000000000000) = EXP v728(0x2), v726(0xa0)
    0x72b: v72b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72a(0x10000000000000000000000000000000000000000), v724(0x1)
    0x72c: v72c = AND v72b(0xffffffffffffffffffffffffffffffffffffffff), v723
    0x72e: JUMP v32c(0x3dd4)

    Begin block 0x3dd4
    prev=[0x720], succ=[]
    =================================
    0x3dd5: v3dd5(0x40) = CONST 
    0x3dd8: v3dd8 = MLOAD v3dd5(0x40)
    0x3dd9: v3dd9(0x1) = CONST 
    0x3ddb: v3ddb(0xa0) = CONST 
    0x3ddd: v3ddd(0x2) = CONST 
    0x3ddf: v3ddf(0x10000000000000000000000000000000000000000) = EXP v3ddd(0x2), v3ddb(0xa0)
    0x3de0: v3de0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ddf(0x10000000000000000000000000000000000000000), v3dd9(0x1)
    0x3de3: v3de3 = AND v72c, v3de0(0xffffffffffffffffffffffffffffffffffffffff)
    0x3de5: MSTORE v3dd8, v3de3
    0x3de6: v3de6 = MLOAD v3dd5(0x40)
    0x3dea: v3dea = SUB v3dd8, v3de6
    0x3deb: v3deb(0x20) = CONST 
    0x3ded: v3ded = ADD v3deb(0x20), v3dea
    0x3def: RETURN v3de6, v3ded

}

function totalAirDropToken()() public {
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
    prev=[0x333], succ=[0x72f]
    =================================
    0x341: v341(0x3e0f) = CONST 
    0x344: v344(0x72f) = CONST 
    0x347: JUMP v344(0x72f)

    Begin block 0x72f
    prev=[0x33f], succ=[0x3e0f]
    =================================
    0x730: v730(0x2) = CONST 
    0x732: v732 = SLOAD v730(0x2)
    0x734: JUMP v341(0x3e0f)

    Begin block 0x3e0f
    prev=[0x72f], succ=[]
    =================================
    0x3e10: v3e10(0x40) = CONST 
    0x3e13: v3e13 = MLOAD v3e10(0x40)
    0x3e16: MSTORE v3e13, v732
    0x3e17: v3e17 = MLOAD v3e10(0x40)
    0x3e1b: v3e1b = SUB v3e13, v3e17
    0x3e1c: v3e1c(0x20) = CONST 
    0x3e1e: v3e1e = ADD v3e1c(0x20), v3e1b
    0x3e20: RETURN v3e17, v3e1e

}

function collectAirDropTokenBack(uint256)() public {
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
    prev=[0x348], succ=[0x735]
    =================================
    0x356: v356(0x3e40) = CONST 
    0x359: v359(0x4) = CONST 
    0x35b: v35b = CALLDATALOAD v359(0x4)
    0x35c: v35c(0x735) = CONST 
    0x35f: JUMP v35c(0x735)

    Begin block 0x735
    prev=[0x354], succ=[0x748, 0x74c]
    =================================
    0x736: v736(0x0) = CONST 
    0x738: v738 = SLOAD v736(0x0)
    0x739: v739(0x1) = CONST 
    0x73b: v73b(0xa0) = CONST 
    0x73d: v73d(0x2) = CONST 
    0x73f: v73f(0x10000000000000000000000000000000000000000) = EXP v73d(0x2), v73b(0xa0)
    0x740: v740(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73f(0x10000000000000000000000000000000000000000), v739(0x1)
    0x741: v741 = AND v740(0xffffffffffffffffffffffffffffffffffffffff), v738
    0x742: v742 = CALLER 
    0x743: v743 = EQ v742, v741
    0x744: v744(0x74c) = CONST 
    0x747: JUMPI v744(0x74c), v743

    Begin block 0x748
    prev=[0x735], succ=[]
    =================================
    0x748: v748(0x0) = CONST 
    0x74b: REVERT v748(0x0), v748(0x0)

    Begin block 0x74c
    prev=[0x735], succ=[0x757, 0x75b]
    =================================
    0x74d: v74d(0x2) = CONST 
    0x74f: v74f = SLOAD v74d(0x2)
    0x750: v750(0x0) = CONST 
    0x752: v752 = LT v750(0x0), v74f
    0x753: v753(0x75b) = CONST 
    0x756: JUMPI v753(0x75b), v752

    Begin block 0x757
    prev=[0x74c], succ=[]
    =================================
    0x757: v757(0x0) = CONST 
    0x75a: REVERT v757(0x0), v757(0x0)

    Begin block 0x75b
    prev=[0x74c], succ=[0x76e, 0x772]
    =================================
    0x75c: v75c(0x3) = CONST 
    0x75e: v75e = SLOAD v75c(0x3)
    0x75f: v75f(0x1) = CONST 
    0x761: v761(0xa0) = CONST 
    0x763: v763(0x2) = CONST 
    0x765: v765(0x10000000000000000000000000000000000000000) = EXP v763(0x2), v761(0xa0)
    0x766: v766(0xffffffffffffffffffffffffffffffffffffffff) = SUB v765(0x10000000000000000000000000000000000000000), v75f(0x1)
    0x767: v767 = AND v766(0xffffffffffffffffffffffffffffffffffffffff), v75e
    0x768: v768 = ISZERO v767
    0x769: v769 = ISZERO v768
    0x76a: v76a(0x772) = CONST 
    0x76d: JUMPI v76a(0x772), v769

    Begin block 0x76e
    prev=[0x75b], succ=[]
    =================================
    0x76e: v76e(0x0) = CONST 
    0x771: REVERT v76e(0x0), v76e(0x0)

    Begin block 0x772
    prev=[0x75b], succ=[0x77c, 0x812]
    =================================
    0x773: v773(0x0) = CONST 
    0x776: v776 = GT v35b, v773(0x0)
    0x777: v777 = ISZERO v776
    0x778: v778(0x812) = CONST 
    0x77b: JUMPI v778(0x812), v777

    Begin block 0x77c
    prev=[0x772], succ=[0x7dc, 0x7e0]
    =================================
    0x77c: v77c(0x1) = CONST 
    0x77e: v77e = SLOAD v77c(0x1)
    0x77f: v77f(0x3) = CONST 
    0x781: v781 = SLOAD v77f(0x3)
    0x782: v782(0x40) = CONST 
    0x785: v785 = MLOAD v782(0x40)
    0x786: v786(0xe0) = CONST 
    0x788: v788(0x2) = CONST 
    0x78a: v78a(0x100000000000000000000000000000000000000000000000000000000) = EXP v788(0x2), v786(0xe0)
    0x78b: v78b(0xa9059cbb) = CONST 
    0x790: v790(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v78b(0xa9059cbb), v78a(0x100000000000000000000000000000000000000000000000000000000)
    0x792: MSTORE v785, v790(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x793: v793(0x1) = CONST 
    0x795: v795(0xa0) = CONST 
    0x797: v797(0x2) = CONST 
    0x799: v799(0x10000000000000000000000000000000000000000) = EXP v797(0x2), v795(0xa0)
    0x79a: v79a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v799(0x10000000000000000000000000000000000000000), v793(0x1)
    0x79d: v79d = AND v79a(0xffffffffffffffffffffffffffffffffffffffff), v781
    0x79e: v79e(0x4) = CONST 
    0x7a1: v7a1 = ADD v785, v79e(0x4)
    0x7a2: MSTORE v7a1, v79d
    0x7a3: v7a3(0xde0b6b3a7640000) = CONST 
    0x7ad: v7ad = MUL v35b, v7a3(0xde0b6b3a7640000)
    0x7ae: v7ae(0x24) = CONST 
    0x7b1: v7b1 = ADD v785, v7ae(0x24)
    0x7b2: MSTORE v7b1, v7ad
    0x7b4: v7b4 = MLOAD v782(0x40)
    0x7b8: v7b8 = AND v77e, v79a(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ba: v7ba(0xa9059cbb) = CONST 
    0x7c0: v7c0(0x44) = CONST 
    0x7c4: v7c4 = ADD v785, v7c0(0x44)
    0x7c6: v7c6(0x20) = CONST 
    0x7cd: v7cd = SUB v785, v7b4
    0x7ce: v7ce = ADD v7cd, v7c0(0x44)
    0x7d0: v7d0(0x0) = CONST 
    0x7d4: v7d4 = EXTCODESIZE v7b8
    0x7d5: v7d5 = ISZERO v7d4
    0x7d7: v7d7 = ISZERO v7d5
    0x7d8: v7d8(0x7e0) = CONST 
    0x7db: JUMPI v7d8(0x7e0), v7d7

    Begin block 0x7dc
    prev=[0x77c], succ=[]
    =================================
    0x7dc: v7dc(0x0) = CONST 
    0x7df: REVERT v7dc(0x0), v7dc(0x0)

    Begin block 0x7e0
    prev=[0x77c], succ=[0x7eb, 0x7f4]
    =================================
    0x7e2: v7e2 = GAS 
    0x7e3: v7e3 = CALL v7e2, v7b8, v7d0(0x0), v7b4, v7ce, v7b4, v7c6(0x20)
    0x7e4: v7e4 = ISZERO v7e3
    0x7e6: v7e6 = ISZERO v7e4
    0x7e7: v7e7(0x7f4) = CONST 
    0x7ea: JUMPI v7e7(0x7f4), v7e6

    Begin block 0x7eb
    prev=[0x7e0], succ=[]
    =================================
    0x7eb: v7eb = RETURNDATASIZE 
    0x7ec: v7ec(0x0) = CONST 
    0x7ef: RETURNDATACOPY v7ec(0x0), v7ec(0x0), v7eb
    0x7f0: v7f0 = RETURNDATASIZE 
    0x7f1: v7f1(0x0) = CONST 
    0x7f3: REVERT v7f1(0x0), v7f0

    Begin block 0x7f4
    prev=[0x7e0], succ=[0x806, 0x80a]
    =================================
    0x7f9: v7f9(0x40) = CONST 
    0x7fb: v7fb = MLOAD v7f9(0x40)
    0x7fc: v7fc = RETURNDATASIZE 
    0x7fd: v7fd(0x20) = CONST 
    0x800: v800 = LT v7fc, v7fd(0x20)
    0x801: v801 = ISZERO v800
    0x802: v802(0x80a) = CONST 
    0x805: JUMPI v802(0x80a), v801

    Begin block 0x806
    prev=[0x7f4], succ=[]
    =================================
    0x806: v806(0x0) = CONST 
    0x809: REVERT v806(0x0), v806(0x0)

    Begin block 0x80a
    prev=[0x7f4], succ=[0x8ac]
    =================================
    0x80c: v80c(0x8ac) = CONST 
    0x811: JUMP v80c(0x8ac)

    Begin block 0x8ac
    prev=[0x80a, 0x8a4], succ=[0x3e40]
    =================================
    0x8ad: v8ad(0x3) = CONST 
    0x8af: v8af = SLOAD v8ad(0x3)
    0x8b0: v8b0(0x40) = CONST 
    0x8b3: v8b3 = MLOAD v8b0(0x40)
    0x8b4: v8b4(0x1) = CONST 
    0x8b6: v8b6(0xa0) = CONST 
    0x8b8: v8b8(0x2) = CONST 
    0x8ba: v8ba(0x10000000000000000000000000000000000000000) = EXP v8b8(0x2), v8b6(0xa0)
    0x8bb: v8bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ba(0x10000000000000000000000000000000000000000), v8b4(0x1)
    0x8be: v8be = AND v8af, v8bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c0: MSTORE v8b3, v8be
    0x8c1: v8c1(0x20) = CONST 
    0x8c4: v8c4 = ADD v8b3, v8c1(0x20)
    0x8c7: MSTORE v8c4, v35b
    0x8c9: v8c9 = MLOAD v8b0(0x40)
    0x8ca: v8ca(0x5bb2088db384b9cb55b46f8d45bfc9bd6e9ea7c868e8ec19e1228866b9b44dc4) = CONST 
    0x8ee: v8ee = SUB v8b3, v8c9
    0x8f1: v8f1 = ADD v8b0(0x40), v8ee
    0x8f3: LOG1 v8c9, v8f1, v8ca(0x5bb2088db384b9cb55b46f8d45bfc9bd6e9ea7c868e8ec19e1228866b9b44dc4)
    0x8f5: JUMP v356(0x3e40)

    Begin block 0x3e40
    prev=[0x8ac], succ=[]
    =================================
    0x3e41: STOP 

    Begin block 0x812
    prev=[0x772], succ=[0x876, 0x87a]
    =================================
    0x813: v813(0x1) = CONST 
    0x815: v815 = SLOAD v813(0x1)
    0x816: v816(0x3) = CONST 
    0x818: v818 = SLOAD v816(0x3)
    0x819: v819(0x2) = CONST 
    0x81b: v81b = SLOAD v819(0x2)
    0x81c: v81c(0x40) = CONST 
    0x81f: v81f = MLOAD v81c(0x40)
    0x820: v820(0xe0) = CONST 
    0x822: v822(0x2) = CONST 
    0x824: v824(0x100000000000000000000000000000000000000000000000000000000) = EXP v822(0x2), v820(0xe0)
    0x825: v825(0xa9059cbb) = CONST 
    0x82a: v82a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v825(0xa9059cbb), v824(0x100000000000000000000000000000000000000000000000000000000)
    0x82c: MSTORE v81f, v82a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x82d: v82d(0x1) = CONST 
    0x82f: v82f(0xa0) = CONST 
    0x831: v831(0x2) = CONST 
    0x833: v833(0x10000000000000000000000000000000000000000) = EXP v831(0x2), v82f(0xa0)
    0x834: v834(0xffffffffffffffffffffffffffffffffffffffff) = SUB v833(0x10000000000000000000000000000000000000000), v82d(0x1)
    0x837: v837 = AND v834(0xffffffffffffffffffffffffffffffffffffffff), v818
    0x838: v838(0x4) = CONST 
    0x83b: v83b = ADD v81f, v838(0x4)
    0x83c: MSTORE v83b, v837
    0x83d: v83d(0xde0b6b3a7640000) = CONST 
    0x848: v848 = MUL v81b, v83d(0xde0b6b3a7640000)
    0x849: v849(0x24) = CONST 
    0x84c: v84c = ADD v81f, v849(0x24)
    0x84d: MSTORE v84c, v848
    0x84e: v84e = MLOAD v81c(0x40)
    0x852: v852 = AND v815, v834(0xffffffffffffffffffffffffffffffffffffffff)
    0x854: v854(0xa9059cbb) = CONST 
    0x85a: v85a(0x44) = CONST 
    0x85e: v85e = ADD v81f, v85a(0x44)
    0x860: v860(0x20) = CONST 
    0x867: v867 = SUB v81f, v84e
    0x868: v868 = ADD v867, v85a(0x44)
    0x86a: v86a(0x0) = CONST 
    0x86e: v86e = EXTCODESIZE v852
    0x86f: v86f = ISZERO v86e
    0x871: v871 = ISZERO v86f
    0x872: v872(0x87a) = CONST 
    0x875: JUMPI v872(0x87a), v871

    Begin block 0x876
    prev=[0x812], succ=[]
    =================================
    0x876: v876(0x0) = CONST 
    0x879: REVERT v876(0x0), v876(0x0)

    Begin block 0x87a
    prev=[0x812], succ=[0x885, 0x88e]
    =================================
    0x87c: v87c = GAS 
    0x87d: v87d = CALL v87c, v852, v86a(0x0), v84e, v868, v84e, v860(0x20)
    0x87e: v87e = ISZERO v87d
    0x880: v880 = ISZERO v87e
    0x881: v881(0x88e) = CONST 
    0x884: JUMPI v881(0x88e), v880

    Begin block 0x885
    prev=[0x87a], succ=[]
    =================================
    0x885: v885 = RETURNDATASIZE 
    0x886: v886(0x0) = CONST 
    0x889: RETURNDATACOPY v886(0x0), v886(0x0), v885
    0x88a: v88a = RETURNDATASIZE 
    0x88b: v88b(0x0) = CONST 
    0x88d: REVERT v88b(0x0), v88a

    Begin block 0x88e
    prev=[0x87a], succ=[0x8a0, 0x8a4]
    =================================
    0x893: v893(0x40) = CONST 
    0x895: v895 = MLOAD v893(0x40)
    0x896: v896 = RETURNDATASIZE 
    0x897: v897(0x20) = CONST 
    0x89a: v89a = LT v896, v897(0x20)
    0x89b: v89b = ISZERO v89a
    0x89c: v89c(0x8a4) = CONST 
    0x89f: JUMPI v89c(0x8a4), v89b

    Begin block 0x8a0
    prev=[0x88e], succ=[]
    =================================
    0x8a0: v8a0(0x0) = CONST 
    0x8a3: REVERT v8a0(0x0), v8a0(0x0)

    Begin block 0x8a4
    prev=[0x88e], succ=[0x8ac]
    =================================
    0x8a7: v8a7(0x0) = CONST 
    0x8a9: v8a9(0x2) = CONST 
    0x8ab: SSTORE v8a9(0x2), v8a7(0x0)
    0x1dfa: v1dfa(0x8ac) = CONST 
    0x1e1a: JUMP v1dfa(0x8ac)

}

function transferOwnership(address)() public {
    Begin block 0x360
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x361: v361 = CALLVALUE 
    0x363: v363 = ISZERO v361
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x360], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x360], succ=[0x8f6]
    =================================
    0x36e: v36e(0x3e61) = CONST 
    0x371: v371(0x1) = CONST 
    0x373: v373(0xa0) = CONST 
    0x375: v375(0x2) = CONST 
    0x377: v377(0x10000000000000000000000000000000000000000) = EXP v375(0x2), v373(0xa0)
    0x378: v378(0xffffffffffffffffffffffffffffffffffffffff) = SUB v377(0x10000000000000000000000000000000000000000), v371(0x1)
    0x379: v379(0x4) = CONST 
    0x37b: v37b = CALLDATALOAD v379(0x4)
    0x37c: v37c = AND v37b, v378(0xffffffffffffffffffffffffffffffffffffffff)
    0x37d: v37d(0x8f6) = CONST 
    0x380: JUMP v37d(0x8f6)

    Begin block 0x8f6
    prev=[0x36c], succ=[0x909, 0x90d]
    =================================
    0x8f7: v8f7(0x0) = CONST 
    0x8f9: v8f9 = SLOAD v8f7(0x0)
    0x8fa: v8fa(0x1) = CONST 
    0x8fc: v8fc(0xa0) = CONST 
    0x8fe: v8fe(0x2) = CONST 
    0x900: v900(0x10000000000000000000000000000000000000000) = EXP v8fe(0x2), v8fc(0xa0)
    0x901: v901(0xffffffffffffffffffffffffffffffffffffffff) = SUB v900(0x10000000000000000000000000000000000000000), v8fa(0x1)
    0x902: v902 = AND v901(0xffffffffffffffffffffffffffffffffffffffff), v8f9
    0x903: v903 = CALLER 
    0x904: v904 = EQ v903, v902
    0x905: v905(0x90d) = CONST 
    0x908: JUMPI v905(0x90d), v904

    Begin block 0x909
    prev=[0x8f6], succ=[]
    =================================
    0x909: v909(0x0) = CONST 
    0x90c: REVERT v909(0x0), v909(0x0)

    Begin block 0x90d
    prev=[0x8f6], succ=[0x3e61]
    =================================
    0x90e: v90e(0x0) = CONST 
    0x911: v911 = SLOAD v90e(0x0)
    0x912: v912(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x927: v927(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v912(0xffffffffffffffffffffffffffffffffffffffff)
    0x928: v928 = AND v927(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v911
    0x929: v929(0x1) = CONST 
    0x92b: v92b(0xa0) = CONST 
    0x92d: v92d(0x2) = CONST 
    0x92f: v92f(0x10000000000000000000000000000000000000000) = EXP v92d(0x2), v92b(0xa0)
    0x930: v930(0xffffffffffffffffffffffffffffffffffffffff) = SUB v92f(0x10000000000000000000000000000000000000000), v929(0x1)
    0x934: v934 = AND v930(0xffffffffffffffffffffffffffffffffffffffff), v37c
    0x938: v938 = OR v934, v928
    0x93a: SSTORE v90e(0x0), v938
    0x93b: JUMP v36e(0x3e61)

    Begin block 0x3e61
    prev=[0x90d], succ=[]
    =================================
    0x3e62: STOP 

}

function additional(uint256)() public {
    Begin block 0x381
    prev=[], succ=[0x389, 0x38d]
    =================================
    0x382: v382 = CALLVALUE 
    0x384: v384 = ISZERO v382
    0x385: v385(0x38d) = CONST 
    0x388: JUMPI v385(0x38d), v384

    Begin block 0x389
    prev=[0x381], succ=[]
    =================================
    0x389: v389(0x0) = CONST 
    0x38c: REVERT v389(0x0), v389(0x0)

    Begin block 0x38d
    prev=[0x381], succ=[0x93c]
    =================================
    0x38f: v38f(0x3e82) = CONST 
    0x392: v392(0x4) = CONST 
    0x394: v394 = CALLDATALOAD v392(0x4)
    0x395: v395(0x93c) = CONST 
    0x398: JUMP v395(0x93c)

    Begin block 0x93c
    prev=[0x38d], succ=[0x94f, 0x953]
    =================================
    0x93d: v93d(0x0) = CONST 
    0x93f: v93f = SLOAD v93d(0x0)
    0x940: v940(0x1) = CONST 
    0x942: v942(0xa0) = CONST 
    0x944: v944(0x2) = CONST 
    0x946: v946(0x10000000000000000000000000000000000000000) = EXP v944(0x2), v942(0xa0)
    0x947: v947(0xffffffffffffffffffffffffffffffffffffffff) = SUB v946(0x10000000000000000000000000000000000000000), v940(0x1)
    0x948: v948 = AND v947(0xffffffffffffffffffffffffffffffffffffffff), v93f
    0x949: v949 = CALLER 
    0x94a: v94a = EQ v949, v948
    0x94b: v94b(0x953) = CONST 
    0x94e: JUMPI v94b(0x953), v94a

    Begin block 0x94f
    prev=[0x93c], succ=[]
    =================================
    0x94f: v94f(0x0) = CONST 
    0x952: REVERT v94f(0x0), v94f(0x0)

    Begin block 0x953
    prev=[0x93c], succ=[0x95c, 0x960]
    =================================
    0x954: v954(0x0) = CONST 
    0x957: v957 = GT v394, v954(0x0)
    0x958: v958(0x960) = CONST 
    0x95b: JUMPI v958(0x960), v957

    Begin block 0x95c
    prev=[0x953], succ=[]
    =================================
    0x95c: v95c(0x0) = CONST 
    0x95f: REVERT v95c(0x0), v95c(0x0)

    Begin block 0x960
    prev=[0x953], succ=[0x973]
    =================================
    0x961: v961(0x2) = CONST 
    0x963: v963 = SLOAD v961(0x2)
    0x964: v964(0x973) = CONST 
    0x969: v969(0xffffffff) = CONST 
    0x96e: v96e(0x9ac) = CONST 
    0x971: v971(0x9ac) = AND v96e(0x9ac), v969(0xffffffff)
    0x972: v972_0 = CALLPRIVATE v971(0x9ac), v394, v963, v964(0x973)

    Begin block 0x973
    prev=[0x960], succ=[0x3e82]
    =================================
    0x974: v974(0x2) = CONST 
    0x976: SSTORE v974(0x2), v972_0
    0x977: v977(0x40) = CONST 
    0x97a: v97a = MLOAD v977(0x40)
    0x97d: MSTORE v97a, v394
    0x97f: v97f = MLOAD v977(0x40)
    0x980: v980(0x964b22b433d65756b36336984502590cccf56c5721696fa141842ea2058d0f0e) = CONST 
    0x9a4: v9a4 = SUB v97a, v97f
    0x9a5: v9a5(0x20) = CONST 
    0x9a7: v9a7 = ADD v9a5(0x20), v9a4
    0x9a9: LOG1 v97f, v9a7, v980(0x964b22b433d65756b36336984502590cccf56c5721696fa141842ea2058d0f0e)
    0x9ab: JUMP v38f(0x3e82)

    Begin block 0x3e82
    prev=[0x973], succ=[]
    =================================
    0x3e83: STOP 

}

function 0x399(v399arg0) private {
    Begin block 0x399
    prev=[], succ=[0x3aa, 0x3b1]
    =================================
    0x39a: v39a(0x0) = CONST 
    0x39c: v39c(0x989680) = CONST 
    0x3a0: v3a0(0x2) = CONST 
    0x3a2: v3a2 = SLOAD v3a0(0x2)
    0x3a3: v3a3 = LT v3a2, v39c(0x989680)
    0x3a4: v3a4 = ISZERO v3a3
    0x3a5: v3a5 = ISZERO v3a4
    0x3a6: v3a6(0x3b1) = CONST 
    0x3a9: JUMPI v3a6(0x3b1), v3a5

    Begin block 0x3aa
    prev=[0x399], succ=[0x3ea3]
    =================================
    0x3ab: v3ab(0xc8) = CONST 
    0x3ad: v3ad(0x3ea3) = CONST 
    0x3b0: JUMP v3ad(0x3ea3)

    Begin block 0x3ea3
    prev=[0x3aa], succ=[]
    =================================
    0x3ea5: RETURNPRIVATE v399arg0, v3ab(0xc8)

    Begin block 0x3b1
    prev=[0x399], succ=[0x3be, 0x3c5]
    =================================
    0x3b2: v3b2(0x2) = CONST 
    0x3b4: v3b4 = SLOAD v3b2(0x2)
    0x3b5: v3b5(0x2625a0) = CONST 
    0x3b9: v3b9 = GT v3b5(0x2625a0), v3b4
    0x3ba: v3ba(0x3c5) = CONST 
    0x3bd: JUMPI v3ba(0x3c5), v3b9

    Begin block 0x3be
    prev=[0x3b1], succ=[0x3ec5]
    =================================
    0x3bf: v3bf(0x96) = CONST 
    0x3c1: v3c1(0x3ec5) = CONST 
    0x3c4: JUMP v3c1(0x3ec5)

    Begin block 0x3ec5
    prev=[0x3be], succ=[]
    =================================
    0x3ec7: RETURNPRIVATE v399arg0, v3bf(0x96)

    Begin block 0x3c5
    prev=[0x3b1], succ=[0x3d2, 0x3d9]
    =================================
    0x3c6: v3c6(0x2) = CONST 
    0x3c8: v3c8 = SLOAD v3c6(0x2)
    0x3c9: v3c9(0x7a120) = CONST 
    0x3cd: v3cd = GT v3c9(0x7a120), v3c8
    0x3ce: v3ce(0x3d9) = CONST 
    0x3d1: JUMPI v3ce(0x3d9), v3cd

    Begin block 0x3d2
    prev=[0x3c5], succ=[0x3ee7]
    =================================
    0x3d3: v3d3(0x64) = CONST 
    0x3d5: v3d5(0x3ee7) = CONST 
    0x3d8: JUMP v3d5(0x3ee7)

    Begin block 0x3ee7
    prev=[0x3d2], succ=[]
    =================================
    0x3ee9: RETURNPRIVATE v399arg0, v3d3(0x64)

    Begin block 0x3d9
    prev=[0x3c5], succ=[0x3e4, 0x3eb]
    =================================
    0x3da: v3da(0x2) = CONST 
    0x3dc: v3dc = SLOAD v3da(0x2)
    0x3dd: v3dd(0x32) = CONST 
    0x3df: v3df = GT v3dd(0x32), v3dc
    0x3e0: v3e0(0x3eb) = CONST 
    0x3e3: JUMPI v3e0(0x3eb), v3df

    Begin block 0x3e4
    prev=[0x3d9], succ=[0x3f09]
    =================================
    0x3e5: v3e5(0x32) = CONST 
    0x3e7: v3e7(0x3f09) = CONST 
    0x3ea: JUMP v3e7(0x3f09)

    Begin block 0x3f09
    prev=[0x3e4], succ=[]
    =================================
    0x3f0b: RETURNPRIVATE v399arg0, v3e5(0x32)

    Begin block 0x3eb
    prev=[0x3d9], succ=[0x3f2b]
    =================================
    0x3ed: v3ed(0x0) = CONST 
    0x13fa: v13fa(0x3f2b) = CONST 
    0x141a: JUMP v13fa(0x3f2b)

    Begin block 0x3f2b
    prev=[0x3eb], succ=[]
    =================================
    0x3f2d: RETURNPRIVATE v399arg0, v3ed(0x0)

}

function 0x3f2(v3f2arg0, v3f2arg1, v3f2arg2) private {
    Begin block 0x3f2
    prev=[], succ=[0x3fd, 0x3fe]
    =================================
    0x3f3: v3f3(0x0) = CONST 
    0x3f7: v3f7 = GT v3f2arg0, v3f2arg1
    0x3f8: v3f8 = ISZERO v3f7
    0x3f9: v3f9(0x3fe) = CONST 
    0x3fc: JUMPI v3f9(0x3fe), v3f8

    Begin block 0x3fd
    prev=[0x3f2], succ=[]
    =================================
    0x3fd: THROW 

    Begin block 0x3fe
    prev=[0x3f2], succ=[]
    =================================
    0x401: v401 = SUB v3f2arg1, v3f2arg0
    0x403: RETURNPRIVATE v3f2arg2, v401

}

function 0x4cc(v4ccarg0, v4ccarg1) private {
    Begin block 0x4cc
    prev=[], succ=[0x4e4, 0x4e8]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: v4d0 = SLOAD v4cd(0x0)
    0x4d5: v4d5(0x1) = CONST 
    0x4d7: v4d7(0xa0) = CONST 
    0x4d9: v4d9(0x2) = CONST 
    0x4db: v4db(0x10000000000000000000000000000000000000000) = EXP v4d9(0x2), v4d7(0xa0)
    0x4dc: v4dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4db(0x10000000000000000000000000000000000000000), v4d5(0x1)
    0x4dd: v4dd = AND v4dc(0xffffffffffffffffffffffffffffffffffffffff), v4d0
    0x4de: v4de = CALLER 
    0x4df: v4df = EQ v4de, v4dd
    0x4e0: v4e0(0x4e8) = CONST 
    0x4e3: JUMPI v4e0(0x4e8), v4df

    Begin block 0x4e4
    prev=[0x4cc], succ=[]
    =================================
    0x4e4: v4e4(0x0) = CONST 
    0x4e7: REVERT v4e4(0x0), v4e4(0x0)

    Begin block 0x4e8
    prev=[0x4cc], succ=[0x548, 0x54c]
    =================================
    0x4e9: v4e9(0x40) = CONST 
    0x4ec: v4ec = MLOAD v4e9(0x40)
    0x4ed: v4ed(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x50f: MSTORE v4ec, v4ed(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x510: v510 = ADDRESS 
    0x511: v511(0x4) = CONST 
    0x514: v514 = ADD v4ec, v511(0x4)
    0x515: MSTORE v514, v510
    0x517: v517 = MLOAD v4e9(0x40)
    0x51b: v51b(0x1) = CONST 
    0x51d: v51d(0xa0) = CONST 
    0x51f: v51f(0x2) = CONST 
    0x521: v521(0x10000000000000000000000000000000000000000) = EXP v51f(0x2), v51d(0xa0)
    0x522: v522(0xffffffffffffffffffffffffffffffffffffffff) = SUB v521(0x10000000000000000000000000000000000000000), v51b(0x1)
    0x524: v524 = AND v4ccarg0, v522(0xffffffffffffffffffffffffffffffffffffffff)
    0x526: v526(0x70a08231) = CONST 
    0x52c: v52c(0x24) = CONST 
    0x530: v530 = ADD v4ec, v52c(0x24)
    0x532: v532(0x20) = CONST 
    0x539: v539 = SUB v4ec, v517
    0x53a: v53a = ADD v539, v52c(0x24)
    0x53c: v53c(0x0) = CONST 
    0x540: v540 = EXTCODESIZE v524
    0x541: v541 = ISZERO v540
    0x543: v543 = ISZERO v541
    0x544: v544(0x54c) = CONST 
    0x547: JUMPI v544(0x54c), v543

    Begin block 0x548
    prev=[0x4e8], succ=[]
    =================================
    0x548: v548(0x0) = CONST 
    0x54b: REVERT v548(0x0), v548(0x0)

    Begin block 0x54c
    prev=[0x4e8], succ=[0x557, 0x560]
    =================================
    0x54e: v54e = GAS 
    0x54f: v54f = CALL v54e, v524, v53c(0x0), v517, v53a, v517, v532(0x20)
    0x550: v550 = ISZERO v54f
    0x552: v552 = ISZERO v550
    0x553: v553(0x560) = CONST 
    0x556: JUMPI v553(0x560), v552

    Begin block 0x557
    prev=[0x54c], succ=[]
    =================================
    0x557: v557 = RETURNDATASIZE 
    0x558: v558(0x0) = CONST 
    0x55b: RETURNDATACOPY v558(0x0), v558(0x0), v557
    0x55c: v55c = RETURNDATASIZE 
    0x55d: v55d(0x0) = CONST 
    0x55f: REVERT v55d(0x0), v55c

    Begin block 0x560
    prev=[0x54c], succ=[0x572, 0x576]
    =================================
    0x565: v565(0x40) = CONST 
    0x567: v567 = MLOAD v565(0x40)
    0x568: v568 = RETURNDATASIZE 
    0x569: v569(0x20) = CONST 
    0x56c: v56c = LT v568, v569(0x20)
    0x56d: v56d = ISZERO v56c
    0x56e: v56e(0x576) = CONST 
    0x571: JUMPI v56e(0x576), v56d

    Begin block 0x572
    prev=[0x560], succ=[]
    =================================
    0x572: v572(0x0) = CONST 
    0x575: REVERT v572(0x0), v572(0x0)

    Begin block 0x576
    prev=[0x560], succ=[0x5d0, 0x5d40x4cc]
    =================================
    0x578: v578 = MLOAD v567
    0x579: v579(0x3) = CONST 
    0x57b: v57b = SLOAD v579(0x3)
    0x57c: v57c(0x40) = CONST 
    0x57f: v57f = MLOAD v57c(0x40)
    0x580: v580(0xe0) = CONST 
    0x582: v582(0x2) = CONST 
    0x584: v584(0x100000000000000000000000000000000000000000000000000000000) = EXP v582(0x2), v580(0xe0)
    0x585: v585(0xa9059cbb) = CONST 
    0x58a: v58a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v585(0xa9059cbb), v584(0x100000000000000000000000000000000000000000000000000000000)
    0x58c: MSTORE v57f, v58a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x58d: v58d(0x1) = CONST 
    0x58f: v58f(0xa0) = CONST 
    0x591: v591(0x2) = CONST 
    0x593: v593(0x10000000000000000000000000000000000000000) = EXP v591(0x2), v58f(0xa0)
    0x594: v594(0xffffffffffffffffffffffffffffffffffffffff) = SUB v593(0x10000000000000000000000000000000000000000), v58d(0x1)
    0x597: v597 = AND v594(0xffffffffffffffffffffffffffffffffffffffff), v57b
    0x598: v598(0x4) = CONST 
    0x59b: v59b = ADD v57f, v598(0x4)
    0x59c: MSTORE v59b, v597
    0x59d: v59d(0x24) = CONST 
    0x5a0: v5a0 = ADD v57f, v59d(0x24)
    0x5a3: MSTORE v5a0, v578
    0x5a5: v5a5 = MLOAD v57c(0x40)
    0x5ab: v5ab = AND v4ccarg0, v594(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ad: v5ad(0xa9059cbb) = CONST 
    0x5b3: v5b3(0x44) = CONST 
    0x5b7: v5b7 = ADD v57f, v5b3(0x44)
    0x5b9: v5b9(0x20) = CONST 
    0x5c1: v5c1 = SUB v57f, v5a5
    0x5c2: v5c2 = ADD v5c1, v5b3(0x44)
    0x5c4: v5c4(0x0) = CONST 
    0x5c8: v5c8 = EXTCODESIZE v5ab
    0x5c9: v5c9 = ISZERO v5c8
    0x5cb: v5cb = ISZERO v5c9
    0x5cc: v5cc(0x5d4) = CONST 
    0x5cf: JUMPI v5cc(0x5d4), v5cb

    Begin block 0x5d0
    prev=[0x576], succ=[]
    =================================
    0x5d0: v5d0(0x0) = CONST 
    0x5d3: REVERT v5d0(0x0), v5d0(0x0)

    Begin block 0x5d40x4cc
    prev=[0x576], succ=[0x5e80x4cc, 0x5df0x4cc]
    =================================
    0x5d60x4cc: v4cc5d6 = GAS 
    0x5d70x4cc: v4cc5d7 = CALL v4cc5d6, v5ab, v5c4(0x0), v5a5, v5c2, v5a5, v5b9(0x20)
    0x5d80x4cc: v4cc5d8 = ISZERO v4cc5d7
    0x5da0x4cc: v4cc5da = ISZERO v4cc5d8
    0x5db0x4cc: v4cc5db(0x5e8) = CONST 
    0x5de0x4cc: JUMPI v4cc5db(0x5e8), v4cc5da

    Begin block 0x5e80x4cc
    prev=[0x5d40x4cc], succ=[0x5fe0x4cc, 0x5fa0x4cc]
    =================================
    0x5ed0x4cc: v4cc5ed(0x40) = CONST 
    0x5ef0x4cc: v4cc5ef = MLOAD v4cc5ed(0x40)
    0x5f00x4cc: v4cc5f0 = RETURNDATASIZE 
    0x5f10x4cc: v4cc5f1(0x20) = CONST 
    0x5f40x4cc: v4cc5f4 = LT v4cc5f0, v4cc5f1(0x20)
    0x5f50x4cc: v4cc5f5 = ISZERO v4cc5f4
    0x5f60x4cc: v4cc5f6(0x5fe) = CONST 
    0x5f90x4cc: JUMPI v4cc5f6(0x5fe), v4cc5f5

    Begin block 0x5fe0x4cc
    prev=[0x5e80x4cc], succ=[]
    =================================
    0x6000x4cc: v4cc600 = MLOAD v4cc5ef
    0x6070x4cc: RETURNPRIVATE v4ccarg1, v4cc600

    Begin block 0x5fa0x4cc
    prev=[0x5e80x4cc], succ=[]
    =================================
    0x5fa0x4cc: v4cc5fa(0x0) = CONST 
    0x5fd0x4cc: REVERT v4cc5fa(0x0), v4cc5fa(0x0)

    Begin block 0x5df0x4cc
    prev=[0x5d40x4cc], succ=[]
    =================================
    0x5df0x4cc: v4cc5df = RETURNDATASIZE 
    0x5e00x4cc: v4cc5e0(0x0) = CONST 
    0x5e30x4cc: RETURNDATACOPY v4cc5e0(0x0), v4cc5e0(0x0), v4cc5df
    0x5e40x4cc: v4cc5e4 = RETURNDATASIZE 
    0x5e50x4cc: v4cc5e5(0x0) = CONST 
    0x5e70x4cc: REVERT v4cc5e5(0x0), v4cc5e4

}

function 0x608(v608arg0) private {
    Begin block 0x608
    prev=[], succ=[0x61c, 0x620]
    =================================
    0x609: v609(0x0) = CONST 
    0x60c: v60c = SLOAD v609(0x0)
    0x60d: v60d(0x1) = CONST 
    0x60f: v60f(0xa0) = CONST 
    0x611: v611(0x2) = CONST 
    0x613: v613(0x10000000000000000000000000000000000000000) = EXP v611(0x2), v60f(0xa0)
    0x614: v614(0xffffffffffffffffffffffffffffffffffffffff) = SUB v613(0x10000000000000000000000000000000000000000), v60d(0x1)
    0x615: v615 = AND v614(0xffffffffffffffffffffffffffffffffffffffff), v60c
    0x616: v616 = CALLER 
    0x617: v617 = EQ v616, v615
    0x618: v618(0x620) = CONST 
    0x61b: JUMPI v618(0x620), v617

    Begin block 0x61c
    prev=[0x608], succ=[]
    =================================
    0x61c: v61c(0x0) = CONST 
    0x61f: REVERT v61c(0x0), v61c(0x0)

    Begin block 0x620
    prev=[0x608], succ=[0x62c, 0x630]
    =================================
    0x622: v622 = ADDRESS 
    0x623: v623 = BALANCE v622
    0x624: v624(0x0) = CONST 
    0x627: v627 = GT v623, v624(0x0)
    0x628: v628(0x630) = CONST 
    0x62b: JUMPI v628(0x630), v627

    Begin block 0x62c
    prev=[0x620], succ=[]
    =================================
    0x62c: v62c(0x0) = CONST 
    0x62f: REVERT v62c(0x0), v62c(0x0)

    Begin block 0x630
    prev=[0x620], succ=[0x643, 0x647]
    =================================
    0x631: v631(0x3) = CONST 
    0x633: v633 = SLOAD v631(0x3)
    0x634: v634(0x1) = CONST 
    0x636: v636(0xa0) = CONST 
    0x638: v638(0x2) = CONST 
    0x63a: v63a(0x10000000000000000000000000000000000000000) = EXP v638(0x2), v636(0xa0)
    0x63b: v63b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63a(0x10000000000000000000000000000000000000000), v634(0x1)
    0x63c: v63c = AND v63b(0xffffffffffffffffffffffffffffffffffffffff), v633
    0x63d: v63d = ISZERO v63c
    0x63e: v63e = ISZERO v63d
    0x63f: v63f(0x647) = CONST 
    0x642: JUMPI v63f(0x647), v63e

    Begin block 0x643
    prev=[0x630], succ=[]
    =================================
    0x643: v643(0x0) = CONST 
    0x646: REVERT v643(0x0), v643(0x0)

    Begin block 0x647
    prev=[0x630], succ=[0x678, 0x681]
    =================================
    0x648: v648(0x3) = CONST 
    0x64a: v64a = SLOAD v648(0x3)
    0x64b: v64b(0x40) = CONST 
    0x64d: v64d = MLOAD v64b(0x40)
    0x64e: v64e(0x1) = CONST 
    0x650: v650(0xa0) = CONST 
    0x652: v652(0x2) = CONST 
    0x654: v654(0x10000000000000000000000000000000000000000) = EXP v652(0x2), v650(0xa0)
    0x655: v655(0xffffffffffffffffffffffffffffffffffffffff) = SUB v654(0x10000000000000000000000000000000000000000), v64e(0x1)
    0x658: v658 = AND v64a, v655(0xffffffffffffffffffffffffffffffffffffffff)
    0x65b: v65b = ISZERO v623
    0x65c: v65c(0x8fc) = CONST 
    0x65f: v65f = MUL v65c(0x8fc), v65b
    0x663: v663(0x0) = CONST 
    0x66b: v66b = CALL v65f, v658, v623, v64d, v663(0x0), v64d, v663(0x0)
    0x671: v671 = ISZERO v66b
    0x673: v673 = ISZERO v671
    0x674: v674(0x681) = CONST 
    0x677: JUMPI v674(0x681), v673

    Begin block 0x678
    prev=[0x647], succ=[]
    =================================
    0x678: v678 = RETURNDATASIZE 
    0x679: v679(0x0) = CONST 
    0x67c: RETURNDATACOPY v679(0x0), v679(0x0), v678
    0x67d: v67d = RETURNDATASIZE 
    0x67e: v67e(0x0) = CONST 
    0x680: REVERT v67e(0x0), v67d

    Begin block 0x681
    prev=[0x647], succ=[]
    =================================
    0x684: RETURNPRIVATE v608arg0

}

function 0x6a6(v6a6arg0, v6a6arg1, v6a6arg2) private {
    Begin block 0x6a6
    prev=[], succ=[0x71c, 0x5d40x6a6]
    =================================
    0x6a7: v6a7(0x0) = CONST 
    0x6ae: v6ae(0x1) = CONST 
    0x6b0: v6b0(0xa0) = CONST 
    0x6b2: v6b2(0x2) = CONST 
    0x6b4: v6b4(0x10000000000000000000000000000000000000000) = EXP v6b2(0x2), v6b0(0xa0)
    0x6b5: v6b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b4(0x10000000000000000000000000000000000000000), v6ae(0x1)
    0x6b6: v6b6 = AND v6b5(0xffffffffffffffffffffffffffffffffffffffff), v6a6arg1
    0x6b7: v6b7(0x70a08231) = CONST 
    0x6bd: v6bd(0x40) = CONST 
    0x6bf: v6bf = MLOAD v6bd(0x40)
    0x6c1: v6c1(0xffffffff) = CONST 
    0x6c6: v6c6(0x70a08231) = AND v6c1(0xffffffff), v6b7(0x70a08231)
    0x6c7: v6c7(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x6e5: v6e5(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v6c7(0x100000000000000000000000000000000000000000000000000000000), v6c6(0x70a08231)
    0x6e7: MSTORE v6bf, v6e5(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x6e8: v6e8(0x4) = CONST 
    0x6ea: v6ea = ADD v6e8(0x4), v6bf
    0x6ed: v6ed(0x1) = CONST 
    0x6ef: v6ef(0xa0) = CONST 
    0x6f1: v6f1(0x2) = CONST 
    0x6f3: v6f3(0x10000000000000000000000000000000000000000) = EXP v6f1(0x2), v6ef(0xa0)
    0x6f4: v6f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f3(0x10000000000000000000000000000000000000000), v6ed(0x1)
    0x6f5: v6f5 = AND v6f4(0xffffffffffffffffffffffffffffffffffffffff), v6a6arg0
    0x6f6: v6f6(0x1) = CONST 
    0x6f8: v6f8(0xa0) = CONST 
    0x6fa: v6fa(0x2) = CONST 
    0x6fc: v6fc(0x10000000000000000000000000000000000000000) = EXP v6fa(0x2), v6f8(0xa0)
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fc(0x10000000000000000000000000000000000000000), v6f6(0x1)
    0x6fe: v6fe = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6f5
    0x700: MSTORE v6ea, v6fe
    0x701: v701(0x20) = CONST 
    0x703: v703 = ADD v701(0x20), v6ea
    0x707: v707(0x20) = CONST 
    0x709: v709(0x40) = CONST 
    0x70b: v70b = MLOAD v709(0x40)
    0x70e: v70e = SUB v703, v70b
    0x710: v710(0x0) = CONST 
    0x714: v714 = EXTCODESIZE v6b6
    0x715: v715 = ISZERO v714
    0x717: v717 = ISZERO v715
    0x718: v718(0x5d4) = CONST 
    0x71b: JUMPI v718(0x5d4), v717

    Begin block 0x71c
    prev=[0x6a6], succ=[]
    =================================
    0x71c: v71c(0x0) = CONST 
    0x71f: REVERT v71c(0x0), v71c(0x0)

    Begin block 0x5d40x6a6
    prev=[0x6a6], succ=[0x5df0x6a6, 0x5e80x6a6]
    =================================
    0x5d60x6a6: v6a65d6 = GAS 
    0x5d70x6a6: v6a65d7 = CALL v6a65d6, v6b6, v710(0x0), v70b, v70e, v70b, v707(0x20)
    0x5d80x6a6: v6a65d8 = ISZERO v6a65d7
    0x5da0x6a6: v6a65da = ISZERO v6a65d8
    0x5db0x6a6: v6a65db(0x5e8) = CONST 
    0x5de0x6a6: JUMPI v6a65db(0x5e8), v6a65da

    Begin block 0x5df0x6a6
    prev=[0x5d40x6a6], succ=[]
    =================================
    0x5df0x6a6: v6a65df = RETURNDATASIZE 
    0x5e00x6a6: v6a65e0(0x0) = CONST 
    0x5e30x6a6: RETURNDATACOPY v6a65e0(0x0), v6a65e0(0x0), v6a65df
    0x5e40x6a6: v6a65e4 = RETURNDATASIZE 
    0x5e50x6a6: v6a65e5(0x0) = CONST 
    0x5e70x6a6: REVERT v6a65e5(0x0), v6a65e4

    Begin block 0x5e80x6a6
    prev=[0x5d40x6a6], succ=[0x5fa0x6a6, 0x5fe0x6a6]
    =================================
    0x5ed0x6a6: v6a65ed(0x40) = CONST 
    0x5ef0x6a6: v6a65ef = MLOAD v6a65ed(0x40)
    0x5f00x6a6: v6a65f0 = RETURNDATASIZE 
    0x5f10x6a6: v6a65f1(0x20) = CONST 
    0x5f40x6a6: v6a65f4 = LT v6a65f0, v6a65f1(0x20)
    0x5f50x6a6: v6a65f5 = ISZERO v6a65f4
    0x5f60x6a6: v6a65f6(0x5fe) = CONST 
    0x5f90x6a6: JUMPI v6a65f6(0x5fe), v6a65f5

    Begin block 0x5fa0x6a6
    prev=[0x5e80x6a6], succ=[]
    =================================
    0x5fa0x6a6: v6a65fa(0x0) = CONST 
    0x5fd0x6a6: REVERT v6a65fa(0x0), v6a65fa(0x0)

    Begin block 0x5fe0x6a6
    prev=[0x5e80x6a6], succ=[]
    =================================
    0x6000x6a6: v6a6600 = MLOAD v6a65ef
    0x6070x6a6: RETURNPRIVATE v6a6arg2, v6a6600

}

function 0x9ac(v9acarg0, v9acarg1, v9acarg2) private {
    Begin block 0x9ac
    prev=[], succ=[0x9ba, 0x9bb]
    =================================
    0x9ad: v9ad(0x0) = CONST 
    0x9b1: v9b1 = ADD v9acarg0, v9acarg1
    0x9b4: v9b4 = LT v9b1, v9acarg1
    0x9b5: v9b5 = ISZERO v9b4
    0x9b6: v9b6(0x9bb) = CONST 
    0x9b9: JUMPI v9b6(0x9bb), v9b5

    Begin block 0x9ba
    prev=[0x9ac], succ=[]
    =================================
    0x9ba: THROW 

    Begin block 0x9bb
    prev=[0x9ac], succ=[]
    =================================
    0x9c1: RETURNPRIVATE v9acarg2, v9b1

}

function fallback()() public {
    Begin block 0xc4
    prev=[], succ=[0xd2, 0xd6]
    =================================
    0xc5: vc5(0x0) = CONST 
    0xc8: vc8(0x2) = CONST 
    0xca: vca = SLOAD vc8(0x2)
    0xcb: vcb = GT vca, vc5(0x0)
    0xcc: vcc = ISZERO vcb
    0xcd: vcd = ISZERO vcc
    0xce: vce(0xd6) = CONST 
    0xd1: JUMPI vce(0xd6), vcd

    Begin block 0xd2
    prev=[0xc4], succ=[]
    =================================
    0xd2: vd2(0x0) = CONST 
    0xd5: REVERT vd2(0x0), vd2(0x0)

    Begin block 0xd6
    prev=[0xc4], succ=[0xec, 0xf0]
    =================================
    0xd7: vd7 = CALLER 
    0xd8: vd8(0x0) = CONST 
    0xdc: MSTORE vd8(0x0), vd7
    0xdd: vdd(0x4) = CONST 
    0xdf: vdf(0x20) = CONST 
    0xe1: MSTORE vdf(0x20), vdd(0x4)
    0xe2: ve2(0x40) = CONST 
    0xe5: ve5 = SHA3 vd8(0x0), ve2(0x40)
    0xe6: ve6 = SLOAD ve5
    0xe7: ve7 = ISZERO ve6
    0xe8: ve8(0xf0) = CONST 
    0xeb: JUMPI ve8(0xf0), ve7

    Begin block 0xec
    prev=[0xd6], succ=[]
    =================================
    0xec: vec(0x0) = CONST 
    0xef: REVERT vec(0x0), vec(0x0)

    Begin block 0xf0
    prev=[0xd6], succ=[0xf8]
    =================================
    0xf1: vf1(0xf8) = CONST 
    0xf4: vf4(0x399) = CONST 
    0xf7: vf7_0 = CALLPRIVATE vf4(0x399), vf1(0xf8)

    Begin block 0xf8
    prev=[0xf0], succ=[0x103, 0x107]
    =================================
    0xfb: vfb(0x0) = CONST 
    0xfe: vfe = GT vf7_0, vfb(0x0)
    0xff: vff(0x107) = CONST 
    0x102: JUMPI vff(0x107), vfe

    Begin block 0x103
    prev=[0xf8], succ=[]
    =================================
    0x103: v103(0x0) = CONST 
    0x106: REVERT v103(0x0), v103(0x0)

    Begin block 0x107
    prev=[0xf8], succ=[0x11a]
    =================================
    0x108: v108(0x2) = CONST 
    0x10a: v10a = SLOAD v108(0x2)
    0x10b: v10b(0x11a) = CONST 
    0x110: v110(0xffffffff) = CONST 
    0x115: v115(0x3f2) = CONST 
    0x118: v118(0x3f2) = AND v115(0x3f2), v110(0xffffffff)
    0x119: v119_0 = CALLPRIVATE v118(0x3f2), vf7_0, v10a, v10b(0x11a)

    Begin block 0x11a
    prev=[0x107], succ=[0x186, 0x18a]
    =================================
    0x11b: v11b(0x2) = CONST 
    0x11d: SSTORE v11b(0x2), v119_0
    0x11e: v11e = CALLER 
    0x11f: v11f(0x0) = CONST 
    0x123: MSTORE v11f(0x0), v11e
    0x124: v124(0x4) = CONST 
    0x126: v126(0x20) = CONST 
    0x12a: MSTORE v126(0x20), v124(0x4)
    0x12b: v12b(0x40) = CONST 
    0x12f: v12f = SHA3 v11f(0x0), v12b(0x40)
    0x132: SSTORE v12f, vf7_0
    0x133: v133(0x1) = CONST 
    0x135: v135 = SLOAD v133(0x1)
    0x137: v137 = MLOAD v12b(0x40)
    0x138: v138(0xe0) = CONST 
    0x13a: v13a(0x2) = CONST 
    0x13c: v13c(0x100000000000000000000000000000000000000000000000000000000) = EXP v13a(0x2), v138(0xe0)
    0x13d: v13d(0xa9059cbb) = CONST 
    0x142: v142(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v13d(0xa9059cbb), v13c(0x100000000000000000000000000000000000000000000000000000000)
    0x144: MSTORE v137, v142(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x147: v147 = ADD v137, v124(0x4)
    0x14b: MSTORE v147, v11e
    0x14c: v14c(0xde0b6b3a7640000) = CONST 
    0x156: v156 = MUL vf7_0, v14c(0xde0b6b3a7640000)
    0x157: v157(0x24) = CONST 
    0x15a: v15a = ADD v137, v157(0x24)
    0x15b: MSTORE v15a, v156
    0x15c: v15c = MLOAD v12b(0x40)
    0x15d: v15d(0x1) = CONST 
    0x15f: v15f(0xa0) = CONST 
    0x161: v161(0x2) = CONST 
    0x163: v163(0x10000000000000000000000000000000000000000) = EXP v161(0x2), v15f(0xa0)
    0x164: v164(0xffffffffffffffffffffffffffffffffffffffff) = SUB v163(0x10000000000000000000000000000000000000000), v15d(0x1)
    0x167: v167 = AND v135, v164(0xffffffffffffffffffffffffffffffffffffffff)
    0x169: v169(0xa9059cbb) = CONST 
    0x16f: v16f(0x44) = CONST 
    0x173: v173 = ADD v137, v16f(0x44)
    0x177: v177 = SUB v137, v15c
    0x178: v178 = ADD v177, v16f(0x44)
    0x17e: v17e = EXTCODESIZE v167
    0x17f: v17f = ISZERO v17e
    0x181: v181 = ISZERO v17f
    0x182: v182(0x18a) = CONST 
    0x185: JUMPI v182(0x18a), v181

    Begin block 0x186
    prev=[0x11a], succ=[]
    =================================
    0x186: v186(0x0) = CONST 
    0x189: REVERT v186(0x0), v186(0x0)

    Begin block 0x18a
    prev=[0x11a], succ=[0x195, 0x19e]
    =================================
    0x18c: v18c = GAS 
    0x18d: v18d = CALL v18c, v167, v11f(0x0), v15c, v178, v15c, v126(0x20)
    0x18e: v18e = ISZERO v18d
    0x190: v190 = ISZERO v18e
    0x191: v191(0x19e) = CONST 
    0x194: JUMPI v191(0x19e), v190

    Begin block 0x195
    prev=[0x18a], succ=[]
    =================================
    0x195: v195 = RETURNDATASIZE 
    0x196: v196(0x0) = CONST 
    0x199: RETURNDATACOPY v196(0x0), v196(0x0), v195
    0x19a: v19a = RETURNDATASIZE 
    0x19b: v19b(0x0) = CONST 
    0x19d: REVERT v19b(0x0), v19a

    Begin block 0x19e
    prev=[0x18a], succ=[0x1b0, 0x1b4]
    =================================
    0x1a3: v1a3(0x40) = CONST 
    0x1a5: v1a5 = MLOAD v1a3(0x40)
    0x1a6: v1a6 = RETURNDATASIZE 
    0x1a7: v1a7(0x20) = CONST 
    0x1aa: v1aa = LT v1a6, v1a7(0x20)
    0x1ab: v1ab = ISZERO v1aa
    0x1ac: v1ac(0x1b4) = CONST 
    0x1af: JUMPI v1ac(0x1b4), v1ab

    Begin block 0x1b0
    prev=[0x19e], succ=[]
    =================================
    0x1b0: v1b0(0x0) = CONST 
    0x1b3: REVERT v1b0(0x0), v1b0(0x0)

    Begin block 0x1b4
    prev=[0x19e], succ=[]
    =================================
    0x1b7: v1b7(0x40) = CONST 
    0x1ba: v1ba = MLOAD v1b7(0x40)
    0x1bb: v1bb = CALLER 
    0x1bd: MSTORE v1ba, v1bb
    0x1be: v1be(0x20) = CONST 
    0x1c1: v1c1 = ADD v1ba, v1be(0x20)
    0x1c4: MSTORE v1c1, vf7_0
    0x1c5: v1c5(0x1) = CONST 
    0x1c9: v1c9 = ADD v1b7(0x40), v1ba
    0x1ca: MSTORE v1c9, v1c5(0x1)
    0x1cc: v1cc = MLOAD v1b7(0x40)
    0x1cd: v1cd(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x1f1: v1f1 = SUB v1ba, v1cc
    0x1f2: v1f2(0x60) = CONST 
    0x1f4: v1f4 = ADD v1f2(0x60), v1f1
    0x1f6: LOG1 v1cc, v1f4, v1cd(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x1f8: STOP 

}

