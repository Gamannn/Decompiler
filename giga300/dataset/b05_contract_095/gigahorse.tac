// ---- Gigahorse recovered facts ----
// Contract: b05_contract_095
// Public functions (15):
//   allScamsForSale()  [0xea49ac03]
//   buy(uint256)  [0xd96a094a]
//   calculateNextPrice(uint256)  [0xe08503ec]
//   fallback()  [0x00000000]
//   getNumberOfScams()  [0x2efb3f04]
//   getOwner(uint256)  [0xc41a360a]
//   getScam(uint256)  [0xff6477be]
//   listScam(uint256,string,uint256)  [0x35f88860]
//   nextPriceOf(uint256)  [0x5ba9e48e]
//   owner()  [0x8da5cb5b]
//   priceOf(uint256)  [0xb9186d7d]
//   setCut(uint256)  [0x727cdf87]
//   setOwner(address)  [0x13af4035]
//   startingPriceOf(uint256)  [0xaf7520b9]
//   withdraw()  [0x3ccfd60b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: uint256[]   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => string)   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// Access-guarded functions (3):
//   listScam(uint256,string,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setCut(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x27fca]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1e9ca: v1e9ca(0x27fca) = CONST 
    0x1e9ea: JUMPI v1e9ca(0x27fca), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x289ca]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x13af4035) = CONST 
    0x3b: v3b = EQ v34, v35(0x13af4035)
    0x1f3ca: v1f3ca(0x289ca) = CONST 
    0x1f3ea: JUMPI v1f3ca(0x289ca), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x293ca]
    =================================
    0x41: v41(0x2efb3f04) = CONST 
    0x46: v46 = EQ v41(0x2efb3f04), v34
    0x1fdca: v1fdca(0x293ca) = CONST 
    0x1fdea: JUMPI v1fdca(0x293ca), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x29dca]
    =================================
    0x4c: v4c(0x35f88860) = CONST 
    0x51: v51 = EQ v4c(0x35f88860), v34
    0x207ca: v207ca(0x29dca) = CONST 
    0x207ea: JUMPI v207ca(0x29dca), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2a7ca]
    =================================
    0x57: v57(0x3ccfd60b) = CONST 
    0x5c: v5c = EQ v57(0x3ccfd60b), v34
    0x211ca: v211ca(0x2a7ca) = CONST 
    0x211ea: JUMPI v211ca(0x2a7ca), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2b1ca]
    =================================
    0x62: v62(0x5ba9e48e) = CONST 
    0x67: v67 = EQ v62(0x5ba9e48e), v34
    0x21bca: v21bca(0x2b1ca) = CONST 
    0x21bea: JUMPI v21bca(0x2b1ca), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2bbca]
    =================================
    0x6d: v6d(0x727cdf87) = CONST 
    0x72: v72 = EQ v6d(0x727cdf87), v34
    0x225ca: v225ca(0x2bbca) = CONST 
    0x225ea: JUMPI v225ca(0x2bbca), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2c5ca]
    =================================
    0x78: v78(0x8da5cb5b) = CONST 
    0x7d: v7d = EQ v78(0x8da5cb5b), v34
    0x22fca: v22fca(0x2c5ca) = CONST 
    0x22fea: JUMPI v22fca(0x2c5ca), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2cfca]
    =================================
    0x83: v83(0xaf7520b9) = CONST 
    0x88: v88 = EQ v83(0xaf7520b9), v34
    0x239ca: v239ca(0x2cfca) = CONST 
    0x239ea: JUMPI v239ca(0x2cfca), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2d9ca]
    =================================
    0x8e: v8e(0xb9186d7d) = CONST 
    0x93: v93 = EQ v8e(0xb9186d7d), v34
    0x243ca: v243ca(0x2d9ca) = CONST 
    0x243ea: JUMPI v243ca(0x2d9ca), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2e3ca]
    =================================
    0x99: v99(0xc41a360a) = CONST 
    0x9e: v9e = EQ v99(0xc41a360a), v34
    0x24dca: v24dca(0x2e3ca) = CONST 
    0x24dea: JUMPI v24dca(0x2e3ca), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2edca]
    =================================
    0xa4: va4(0xd96a094a) = CONST 
    0xa9: va9 = EQ va4(0xd96a094a), v34
    0x257ca: v257ca(0x2edca) = CONST 
    0x257ea: JUMPI v257ca(0x2edca), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2f7ca]
    =================================
    0xaf: vaf(0xe08503ec) = CONST 
    0xb4: vb4 = EQ vaf(0xe08503ec), v34
    0x261ca: v261ca(0x2f7ca) = CONST 
    0x261ea: JUMPI v261ca(0x2f7ca), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x301ca]
    =================================
    0xba: vba(0xea49ac03) = CONST 
    0xbf: vbf = EQ vba(0xea49ac03), v34
    0x26bca: v26bca(0x301ca) = CONST 
    0x26bea: JUMPI v26bca(0x301ca), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0x27fca, 0x30bca]
    =================================
    0xc5: vc5(0xff6477be) = CONST 
    0xca: vca = EQ vc5(0xff6477be), v34
    0x275ca: v275ca(0x30bca) = CONST 
    0x275ea: JUMPI v275ca(0x30bca), vca

    Begin block 0x27fca
    prev=[0x0, 0xc4], succ=[]
    =================================
    0x27fea: v27fea(0xcf) = CONST 
    0x2800a: CALLPRIVATE v27fea(0xcf)

    Begin block 0x30bca
    prev=[0xc4], succ=[]
    =================================
    0x30bea: v30bea(0x2a9) = CONST 
    0x30c0a: CALLPRIVATE v30bea(0x2a9)

    Begin block 0x301ca
    prev=[0xb9], succ=[]
    =================================
    0x301ea: v301ea(0x243) = CONST 
    0x3020a: CALLPRIVATE v301ea(0x243)

    Begin block 0x2f7ca
    prev=[0xae], succ=[]
    =================================
    0x2f7ea: v2f7ea(0x22d) = CONST 
    0x2f80a: CALLPRIVATE v2f7ea(0x22d)

    Begin block 0x2edca
    prev=[0xa3], succ=[]
    =================================
    0x2edea: v2edea(0x222) = CONST 
    0x2ee0a: CALLPRIVATE v2edea(0x222)

    Begin block 0x2e3ca
    prev=[0x98], succ=[]
    =================================
    0x2e3ea: v2e3ea(0x20c) = CONST 
    0x2e40a: CALLPRIVATE v2e3ea(0x20c)

    Begin block 0x2d9ca
    prev=[0x8d], succ=[]
    =================================
    0x2d9ea: v2d9ea(0x1f6) = CONST 
    0x2da0a: CALLPRIVATE v2d9ea(0x1f6)

    Begin block 0x2cfca
    prev=[0x82], succ=[]
    =================================
    0x2cfea: v2cfea(0x1e0) = CONST 
    0x2d00a: CALLPRIVATE v2cfea(0x1e0)

    Begin block 0x2c5ca
    prev=[0x77], succ=[]
    =================================
    0x2c5ea: v2c5ea(0x1b1) = CONST 
    0x2c60a: CALLPRIVATE v2c5ea(0x1b1)

    Begin block 0x2bbca
    prev=[0x6c], succ=[]
    =================================
    0x2bbea: v2bbea(0x19b) = CONST 
    0x2bc0a: CALLPRIVATE v2bbea(0x19b)

    Begin block 0x2b1ca
    prev=[0x61], succ=[]
    =================================
    0x2b1ea: v2b1ea(0x185) = CONST 
    0x2b20a: CALLPRIVATE v2b1ea(0x185)

    Begin block 0x2a7ca
    prev=[0x56], succ=[]
    =================================
    0x2a7ea: v2a7ea(0x172) = CONST 
    0x2a80a: CALLPRIVATE v2a7ea(0x172)

    Begin block 0x29dca
    prev=[0x4b], succ=[]
    =================================
    0x29dea: v29dea(0x11a) = CONST 
    0x29e0a: CALLPRIVATE v29dea(0x11a)

    Begin block 0x293ca
    prev=[0x40], succ=[]
    =================================
    0x293ea: v293ea(0xf5) = CONST 
    0x2940a: CALLPRIVATE v293ea(0xf5)

    Begin block 0x289ca
    prev=[0xd], succ=[]
    =================================
    0x289ea: v289ea(0xd4) = CONST 
    0x28a0a: CALLPRIVATE v289ea(0xd4)

}

function listScam(uint256,string,uint256)() public {
    Begin block 0x11a
    prev=[], succ=[0x121, 0x125]
    =================================
    0x11b: v11b = CALLVALUE 
    0x11c: v11c = ISZERO v11b
    0x11d: v11d(0x125) = CONST 
    0x120: JUMPI v11d(0x125), v11c

    Begin block 0x121
    prev=[0x11a], succ=[]
    =================================
    0x121: v121(0x0) = CONST 
    0x124: REVERT v121(0x0), v121(0x0)

    Begin block 0x125
    prev=[0x11a], succ=[0x39f]
    =================================
    0x126: v126(0xf0f2) = CONST 
    0x129: v129(0x4) = CONST 
    0x12c: v12c = CALLDATALOAD v129(0x4)
    0x12e: v12e(0x44) = CONST 
    0x130: v130(0x24) = CONST 
    0x133: v133 = CALLDATALOAD v130(0x24)
    0x136: v136 = ADD v133, v130(0x24)
    0x139: v139 = ADD v129(0x4), v133
    0x13a: v13a = CALLDATALOAD v139
    0x13c: v13c(0x20) = CONST 
    0x13e: v13e(0x1f) = CONST 
    0x141: v141 = ADD v13a, v13e(0x1f)
    0x144: v144 = DIV v141, v13c(0x20)
    0x146: v146 = MUL v13c(0x20), v144
    0x147: v147 = ADD v146, v13c(0x20)
    0x148: v148(0x40) = CONST 
    0x14a: v14a = MLOAD v148(0x40)
    0x14d: v14d = ADD v14a, v147
    0x14e: v14e(0x40) = CONST 
    0x150: MSTORE v14e(0x40), v14d
    0x153: MSTORE v14a, v13a
    0x157: v157(0x20) = CONST 
    0x15a: v15a = ADD v14a, v157(0x20)
    0x160: CALLDATACOPY v15a, v136, v13a
    0x167: v167 = CALLDATALOAD v12e(0x44)
    0x16a: v16a(0x39f) = CONST 
    0x171: JUMP v16a(0x39f)

    Begin block 0x39f
    prev=[0x125], succ=[0x3b6, 0x3ba]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a2: v3a2 = SLOAD v3a0(0x0)
    0x3a3: v3a3 = CALLER 
    0x3a4: v3a4(0x1) = CONST 
    0x3a6: v3a6(0xa0) = CONST 
    0x3a8: v3a8(0x2) = CONST 
    0x3aa: v3aa(0x10000000000000000000000000000000000000000) = EXP v3a8(0x2), v3a6(0xa0)
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3aa(0x10000000000000000000000000000000000000000), v3a4(0x1)
    0x3ae: v3ae = AND v3ab(0xffffffffffffffffffffffffffffffffffffffff), v3a3
    0x3b0: v3b0 = AND v3a2, v3ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b1: v3b1 = EQ v3b0, v3ae
    0x3b2: v3b2(0x3ba) = CONST 
    0x3b5: JUMPI v3b2(0x3ba), v3b1

    Begin block 0x3b6
    prev=[0x39f], succ=[]
    =================================
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: REVERT v3b6(0x0), v3b6(0x0)

    Begin block 0x3ba
    prev=[0x39f], succ=[0x3c3, 0x3c7]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3be: v3be = GT v167, v3bb(0x0)
    0x3bf: v3bf(0x3c7) = CONST 
    0x3c2: JUMPI v3bf(0x3c7), v3be

    Begin block 0x3c3
    prev=[0x3ba], succ=[]
    =================================
    0x3c3: v3c3(0x0) = CONST 
    0x3c6: REVERT v3c3(0x0), v3c3(0x0)

    Begin block 0x3c7
    prev=[0x3ba], succ=[0x3dc, 0x3e0]
    =================================
    0x3c8: v3c8(0x0) = CONST 
    0x3cc: MSTORE v3c8(0x0), v12c
    0x3cd: v3cd(0x3) = CONST 
    0x3cf: v3cf(0x20) = CONST 
    0x3d1: MSTORE v3cf(0x20), v3cd(0x3)
    0x3d2: v3d2(0x40) = CONST 
    0x3d5: v3d5 = SHA3 v3c8(0x0), v3d2(0x40)
    0x3d6: v3d6 = SLOAD v3d5
    0x3d7: v3d7 = ISZERO v3d6
    0x3d8: v3d8(0x3e0) = CONST 
    0x3db: JUMPI v3d8(0x3e0), v3d7

    Begin block 0x3dc
    prev=[0x3c7], succ=[]
    =================================
    0x3dc: v3dc(0x0) = CONST 
    0x3df: REVERT v3dc(0x0), v3dc(0x0)

    Begin block 0x3e0
    prev=[0x3c7], succ=[0x3fe, 0x402]
    =================================
    0x3e1: v3e1(0x0) = CONST 
    0x3e5: MSTORE v3e1(0x0), v12c
    0x3e6: v3e6(0x4) = CONST 
    0x3e8: v3e8(0x20) = CONST 
    0x3ea: MSTORE v3e8(0x20), v3e6(0x4)
    0x3eb: v3eb(0x40) = CONST 
    0x3ee: v3ee = SHA3 v3e1(0x0), v3eb(0x40)
    0x3ef: v3ef = SLOAD v3ee
    0x3f0: v3f0(0x1) = CONST 
    0x3f2: v3f2(0xa0) = CONST 
    0x3f4: v3f4(0x2) = CONST 
    0x3f6: v3f6(0x10000000000000000000000000000000000000000) = EXP v3f4(0x2), v3f2(0xa0)
    0x3f7: v3f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f6(0x10000000000000000000000000000000000000000), v3f0(0x1)
    0x3f8: v3f8 = AND v3f7(0xffffffffffffffffffffffffffffffffffffffff), v3ef
    0x3f9: v3f9 = ISZERO v3f8
    0x3fa: v3fa(0x402) = CONST 
    0x3fd: JUMPI v3fa(0x402), v3f9

    Begin block 0x3fe
    prev=[0x3e0], succ=[]
    =================================
    0x3fe: v3fe(0x0) = CONST 
    0x401: REVERT v3fe(0x0), v3fe(0x0)

    Begin block 0x402
    prev=[0x3e0], succ=[0x46b]
    =================================
    0x403: v403(0x0) = CONST 
    0x406: v406 = SLOAD v403(0x0)
    0x409: MSTORE v403(0x0), v12c
    0x40a: v40a(0x4) = CONST 
    0x40c: v40c(0x20) = CONST 
    0x410: MSTORE v40c(0x20), v40a(0x4)
    0x411: v411(0x40) = CONST 
    0x415: v415 = SHA3 v403(0x0), v411(0x40)
    0x417: v417 = SLOAD v415
    0x418: v418(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42d: v42d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v418(0xffffffffffffffffffffffffffffffffffffffff)
    0x42e: v42e = AND v42d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v417
    0x42f: v42f(0x1) = CONST 
    0x431: v431(0xa0) = CONST 
    0x433: v433(0x2) = CONST 
    0x435: v435(0x10000000000000000000000000000000000000000) = EXP v433(0x2), v431(0xa0)
    0x436: v436(0xffffffffffffffffffffffffffffffffffffffff) = SUB v435(0x10000000000000000000000000000000000000000), v42f(0x1)
    0x439: v439 = AND v406, v436(0xffffffffffffffffffffffffffffffffffffffff)
    0x43d: v43d = OR v439, v42e
    0x440: SSTORE v415, v43d
    0x441: v441(0x3) = CONST 
    0x444: MSTORE v40c(0x20), v441(0x3)
    0x447: v447 = SHA3 v403(0x0), v411(0x40)
    0x44a: SSTORE v447, v167
    0x44b: v44b(0x2) = CONST 
    0x44e: MSTORE v40c(0x20), v44b(0x2)
    0x451: v451 = SHA3 v403(0x0), v411(0x40)
    0x454: SSTORE v451, v167
    0x455: v455(0x5) = CONST 
    0x458: MSTORE v40c(0x20), v455(0x5)
    0x45a: v45a = SHA3 v403(0x0), v411(0x40)
    0x45d: v45d = MLOAD v14a
    0x45e: v45e(0x46b) = CONST 
    0x463: v463(0x20) = CONST 
    0x465: v465 = ADD v463(0x20), v14a
    0x467: v467(0x908) = CONST 
    0x46a: v46a_0 = CALLPRIVATE v467(0x908), v45d, v465, v45a, v45e(0x46b)

    Begin block 0x46b
    prev=[0x402], succ=[0x47d]
    =================================
    0x46d: v46d(0x1) = CONST 
    0x470: v470 = SLOAD v46d(0x1)
    0x473: v473 = ADD v46d(0x1), v470
    0x474: v474(0x47d) = CONST 
    0x479: v479(0x986) = CONST 
    0x47c: CALLPRIVATE v479(0x986), v473, v46d(0x1), v474(0x47d)

    Begin block 0x47d
    prev=[0x46b], succ=[0xf0f2]
    =================================
    0x47f: v47f(0x0) = CONST 
    0x483: MSTORE v47f(0x0), v46d(0x1)
    0x484: v484(0x20) = CONST 
    0x488: v488 = SHA3 v47f(0x0), v484(0x20)
    0x489: v489 = ADD v488, v470
    0x48d: SSTORE v489, v12c
    0x490: JUMP v126(0xf0f2)

    Begin block 0xf0f2
    prev=[0x47d], succ=[]
    =================================
    0xf0f3: STOP 

}

function withdraw()() public {
    Begin block 0x172
    prev=[], succ=[0x179, 0x17d]
    =================================
    0x173: v173 = CALLVALUE 
    0x174: v174 = ISZERO v173
    0x175: v175(0x17d) = CONST 
    0x178: JUMPI v175(0x17d), v174

    Begin block 0x179
    prev=[0x172], succ=[]
    =================================
    0x179: v179(0x0) = CONST 
    0x17c: REVERT v179(0x0), v179(0x0)

    Begin block 0x17d
    prev=[0x172], succ=[0xf113]
    =================================
    0x17e: v17e(0xf113) = CONST 
    0x181: v181(0x491) = CONST 
    0x184: CALLPRIVATE v181(0x491), v17e(0xf113)

    Begin block 0xf113
    prev=[0x17d], succ=[]
    =================================
    0xf114: STOP 

}

function nextPriceOf(uint256)() public {
    Begin block 0x185
    prev=[], succ=[0x18c, 0x190]
    =================================
    0x186: v186 = CALLVALUE 
    0x187: v187 = ISZERO v186
    0x188: v188(0x190) = CONST 
    0x18b: JUMPI v188(0x190), v187

    Begin block 0x18c
    prev=[0x185], succ=[]
    =================================
    0x18c: v18c(0x0) = CONST 
    0x18f: REVERT v18c(0x0), v18c(0x0)

    Begin block 0x190
    prev=[0x185], succ=[0xf134]
    =================================
    0x191: v191(0xf134) = CONST 
    0x194: v194(0x4) = CONST 
    0x196: v196 = CALLDATALOAD v194(0x4)
    0x197: v197(0x4e7) = CONST 
    0x19a: v19a_0 = CALLPRIVATE v197(0x4e7), v196, v191(0xf134)

    Begin block 0xf134
    prev=[0x190], succ=[]
    =================================
    0xf135: vf135(0x40) = CONST 
    0xf137: vf137 = MLOAD vf135(0x40)
    0xf13a: MSTORE vf137, v19a_0
    0xf13b: vf13b(0x20) = CONST 
    0xf13d: vf13d = ADD vf13b(0x20), vf137
    0xf13e: vf13e(0x40) = CONST 
    0xf140: vf140 = MLOAD vf13e(0x40)
    0xf143: vf143 = SUB vf13d, vf140
    0xf145: RETURN vf140, vf143

}

function setCut(uint256)() public {
    Begin block 0x19b
    prev=[], succ=[0x1a2, 0x1a6]
    =================================
    0x19c: v19c = CALLVALUE 
    0x19d: v19d = ISZERO v19c
    0x19e: v19e(0x1a6) = CONST 
    0x1a1: JUMPI v19e(0x1a6), v19d

    Begin block 0x1a2
    prev=[0x19b], succ=[]
    =================================
    0x1a2: v1a2(0x0) = CONST 
    0x1a5: REVERT v1a2(0x0), v1a2(0x0)

    Begin block 0x1a6
    prev=[0x19b], succ=[0x500]
    =================================
    0x1a7: v1a7(0xf165) = CONST 
    0x1aa: v1aa(0x4) = CONST 
    0x1ac: v1ac = CALLDATALOAD v1aa(0x4)
    0x1ad: v1ad(0x500) = CONST 
    0x1b0: JUMP v1ad(0x500)

    Begin block 0x500
    prev=[0x1a6], succ=[0x517, 0x51b]
    =================================
    0x501: v501(0x0) = CONST 
    0x503: v503 = SLOAD v501(0x0)
    0x504: v504 = CALLER 
    0x505: v505(0x1) = CONST 
    0x507: v507(0xa0) = CONST 
    0x509: v509(0x2) = CONST 
    0x50b: v50b(0x10000000000000000000000000000000000000000) = EXP v509(0x2), v507(0xa0)
    0x50c: v50c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50b(0x10000000000000000000000000000000000000000), v505(0x1)
    0x50f: v50f = AND v50c(0xffffffffffffffffffffffffffffffffffffffff), v504
    0x511: v511 = AND v503, v50c(0xffffffffffffffffffffffffffffffffffffffff)
    0x512: v512 = EQ v511, v50f
    0x513: v513(0x51b) = CONST 
    0x516: JUMPI v513(0x51b), v512

    Begin block 0x517
    prev=[0x500], succ=[]
    =================================
    0x517: v517(0x0) = CONST 
    0x51a: REVERT v517(0x0), v517(0x0)

    Begin block 0x51b
    prev=[0x500], succ=[0x527, 0x52d]
    =================================
    0x51c: v51c(0x0) = CONST 
    0x51f: v51f = LT v1ac, v51c(0x0)
    0x520: v520 = ISZERO v51f
    0x522: v522 = ISZERO v520
    0x523: v523(0x52d) = CONST 
    0x526: JUMPI v523(0x52d), v522

    Begin block 0x527
    prev=[0x51b], succ=[0x52d]
    =================================
    0x528: v528(0xa) = CONST 
    0x52b: v52b = GT v1ac, v528(0xa)
    0x52c: v52c = ISZERO v52b
    0x3c20: v3c20(0x52d) = CONST 
    0x3c40: JUMP v3c20(0x52d)

    Begin block 0x52d
    prev=[0x51b, 0x527], succ=[0x534, 0x538]
    =================================
    0x52d_0x0: v52d_0 = PHI v520, v52c
    0x52e: v52e = ISZERO v52d_0
    0x52f: v52f = ISZERO v52e
    0x530: v530(0x538) = CONST 
    0x533: JUMPI v530(0x538), v52f

    Begin block 0x534
    prev=[0x52d], succ=[]
    =================================
    0x534: v534(0x0) = CONST 
    0x537: REVERT v534(0x0), v534(0x0)

    Begin block 0x538
    prev=[0x52d], succ=[0xf165]
    =================================
    0x539: v539(0x6) = CONST 
    0x53b: SSTORE v539(0x6), v1ac
    0x53c: JUMP v1a7(0xf165)

    Begin block 0xf165
    prev=[0x538], succ=[]
    =================================
    0xf166: STOP 

}

function owner()() public {
    Begin block 0x1b1
    prev=[], succ=[0x1b8, 0x1bc]
    =================================
    0x1b2: v1b2 = CALLVALUE 
    0x1b3: v1b3 = ISZERO v1b2
    0x1b4: v1b4(0x1bc) = CONST 
    0x1b7: JUMPI v1b4(0x1bc), v1b3

    Begin block 0x1b8
    prev=[0x1b1], succ=[]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1bb: REVERT v1b8(0x0), v1b8(0x0)

    Begin block 0x1bc
    prev=[0x1b1], succ=[0x53d]
    =================================
    0x1bd: v1bd(0xf186) = CONST 
    0x1c0: v1c0(0x53d) = CONST 
    0x1c3: JUMP v1c0(0x53d)

    Begin block 0x53d
    prev=[0x1bc], succ=[0xf186]
    =================================
    0x53e: v53e(0x0) = CONST 
    0x540: v540 = SLOAD v53e(0x0)
    0x541: v541(0x1) = CONST 
    0x543: v543(0xa0) = CONST 
    0x545: v545(0x2) = CONST 
    0x547: v547(0x10000000000000000000000000000000000000000) = EXP v545(0x2), v543(0xa0)
    0x548: v548(0xffffffffffffffffffffffffffffffffffffffff) = SUB v547(0x10000000000000000000000000000000000000000), v541(0x1)
    0x549: v549 = AND v548(0xffffffffffffffffffffffffffffffffffffffff), v540
    0x54b: JUMP v1bd(0xf186)

    Begin block 0xf186
    prev=[0x53d], succ=[]
    =================================
    0xf187: vf187(0x40) = CONST 
    0xf189: vf189 = MLOAD vf187(0x40)
    0xf18a: vf18a(0x1) = CONST 
    0xf18c: vf18c(0xa0) = CONST 
    0xf18e: vf18e(0x2) = CONST 
    0xf190: vf190(0x10000000000000000000000000000000000000000) = EXP vf18e(0x2), vf18c(0xa0)
    0xf191: vf191(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf190(0x10000000000000000000000000000000000000000), vf18a(0x1)
    0xf194: vf194 = AND v549, vf191(0xffffffffffffffffffffffffffffffffffffffff)
    0xf196: MSTORE vf189, vf194
    0xf197: vf197(0x20) = CONST 
    0xf199: vf199 = ADD vf197(0x20), vf189
    0xf19a: vf19a(0x40) = CONST 
    0xf19c: vf19c = MLOAD vf19a(0x40)
    0xf19f: vf19f = SUB vf199, vf19c
    0xf1a1: RETURN vf19c, vf19f

}

function startingPriceOf(uint256)() public {
    Begin block 0x1e0
    prev=[], succ=[0x1e7, 0x1eb]
    =================================
    0x1e1: v1e1 = CALLVALUE 
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3(0x1eb) = CONST 
    0x1e6: JUMPI v1e3(0x1eb), v1e2

    Begin block 0x1e7
    prev=[0x1e0], succ=[]
    =================================
    0x1e7: v1e7(0x0) = CONST 
    0x1ea: REVERT v1e7(0x0), v1e7(0x0)

    Begin block 0x1eb
    prev=[0x1e0], succ=[0x54c]
    =================================
    0x1ec: v1ec(0xf1c1) = CONST 
    0x1ef: v1ef(0x4) = CONST 
    0x1f1: v1f1 = CALLDATALOAD v1ef(0x4)
    0x1f2: v1f2(0x54c) = CONST 
    0x1f5: JUMP v1f2(0x54c)

    Begin block 0x54c
    prev=[0x1eb], succ=[0xf1c1]
    =================================
    0x54d: v54d(0x0) = CONST 
    0x551: MSTORE v54d(0x0), v1f1
    0x552: v552(0x2) = CONST 
    0x554: v554(0x20) = CONST 
    0x556: MSTORE v554(0x20), v552(0x2)
    0x557: v557(0x40) = CONST 
    0x55a: v55a = SHA3 v54d(0x0), v557(0x40)
    0x55b: v55b = SLOAD v55a
    0x55d: JUMP v1ec(0xf1c1)

    Begin block 0xf1c1
    prev=[0x54c], succ=[]
    =================================
    0xf1c2: vf1c2(0x40) = CONST 
    0xf1c4: vf1c4 = MLOAD vf1c2(0x40)
    0xf1c7: MSTORE vf1c4, v55b
    0xf1c8: vf1c8(0x20) = CONST 
    0xf1ca: vf1ca = ADD vf1c8(0x20), vf1c4
    0xf1cb: vf1cb(0x40) = CONST 
    0xf1cd: vf1cd = MLOAD vf1cb(0x40)
    0xf1d0: vf1d0 = SUB vf1ca, vf1cd
    0xf1d2: RETURN vf1cd, vf1d0

}

function priceOf(uint256)() public {
    Begin block 0x1f6
    prev=[], succ=[0x1fd, 0x201]
    =================================
    0x1f7: v1f7 = CALLVALUE 
    0x1f8: v1f8 = ISZERO v1f7
    0x1f9: v1f9(0x201) = CONST 
    0x1fc: JUMPI v1f9(0x201), v1f8

    Begin block 0x1fd
    prev=[0x1f6], succ=[]
    =================================
    0x1fd: v1fd(0x0) = CONST 
    0x200: REVERT v1fd(0x0), v1fd(0x0)

    Begin block 0x201
    prev=[0x1f6], succ=[0xf1f2]
    =================================
    0x202: v202(0xf1f2) = CONST 
    0x205: v205(0x4) = CONST 
    0x207: v207 = CALLDATALOAD v205(0x4)
    0x208: v208(0x55e) = CONST 
    0x20b: v20b_0 = CALLPRIVATE v208(0x55e), v207, v202(0xf1f2)

    Begin block 0xf1f2
    prev=[0x201], succ=[]
    =================================
    0xf1f3: vf1f3(0x40) = CONST 
    0xf1f5: vf1f5 = MLOAD vf1f3(0x40)
    0xf1f8: MSTORE vf1f5, v20b_0
    0xf1f9: vf1f9(0x20) = CONST 
    0xf1fb: vf1fb = ADD vf1f9(0x20), vf1f5
    0xf1fc: vf1fc(0x40) = CONST 
    0xf1fe: vf1fe = MLOAD vf1fc(0x40)
    0xf201: vf201 = SUB vf1fb, vf1fe
    0xf203: RETURN vf1fe, vf201

}

function getOwner(uint256)() public {
    Begin block 0x20c
    prev=[], succ=[0x213, 0x217]
    =================================
    0x20d: v20d = CALLVALUE 
    0x20e: v20e = ISZERO v20d
    0x20f: v20f(0x217) = CONST 
    0x212: JUMPI v20f(0x217), v20e

    Begin block 0x213
    prev=[0x20c], succ=[]
    =================================
    0x213: v213(0x0) = CONST 
    0x216: REVERT v213(0x0), v213(0x0)

    Begin block 0x217
    prev=[0x20c], succ=[0xf223]
    =================================
    0x218: v218(0xf223) = CONST 
    0x21b: v21b(0x4) = CONST 
    0x21d: v21d = CALLDATALOAD v21b(0x4)
    0x21e: v21e(0x570) = CONST 
    0x221: v221_0 = CALLPRIVATE v21e(0x570), v21d, v218(0xf223)

    Begin block 0xf223
    prev=[0x217], succ=[]
    =================================
    0xf224: vf224(0x40) = CONST 
    0xf226: vf226 = MLOAD vf224(0x40)
    0xf227: vf227(0x1) = CONST 
    0xf229: vf229(0xa0) = CONST 
    0xf22b: vf22b(0x2) = CONST 
    0xf22d: vf22d(0x10000000000000000000000000000000000000000) = EXP vf22b(0x2), vf229(0xa0)
    0xf22e: vf22e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf22d(0x10000000000000000000000000000000000000000), vf227(0x1)
    0xf231: vf231 = AND v221_0, vf22e(0xffffffffffffffffffffffffffffffffffffffff)
    0xf233: MSTORE vf226, vf231
    0xf234: vf234(0x20) = CONST 
    0xf236: vf236 = ADD vf234(0x20), vf226
    0xf237: vf237(0x40) = CONST 
    0xf239: vf239 = MLOAD vf237(0x40)
    0xf23c: vf23c = SUB vf236, vf239
    0xf23e: RETURN vf239, vf23c

}

function buy(uint256)() public {
    Begin block 0x222
    prev=[], succ=[0xf25e]
    =================================
    0x223: v223(0xf25e) = CONST 
    0x226: v226(0x4) = CONST 
    0x228: v228 = CALLDATALOAD v226(0x4)
    0x229: v229(0x58b) = CONST 
    0x22c: CALLPRIVATE v229(0x58b), v228, v223(0xf25e)

    Begin block 0xf25e
    prev=[0x222], succ=[]
    =================================
    0xf25f: STOP 

}

function calculateNextPrice(uint256)() public {
    Begin block 0x22d
    prev=[], succ=[0x234, 0x238]
    =================================
    0x22e: v22e = CALLVALUE 
    0x22f: v22f = ISZERO v22e
    0x230: v230(0x238) = CONST 
    0x233: JUMPI v230(0x238), v22f

    Begin block 0x234
    prev=[0x22d], succ=[]
    =================================
    0x234: v234(0x0) = CONST 
    0x237: REVERT v234(0x0), v234(0x0)

    Begin block 0x238
    prev=[0x22d], succ=[0xf27f]
    =================================
    0x239: v239(0xf27f) = CONST 
    0x23c: v23c(0x4) = CONST 
    0x23e: v23e = CALLDATALOAD v23c(0x4)
    0x23f: v23f(0x75f) = CONST 
    0x242: v242_0 = CALLPRIVATE v23f(0x75f), v23e, v239(0xf27f)

    Begin block 0xf27f
    prev=[0x238], succ=[]
    =================================
    0xf280: vf280(0x40) = CONST 
    0xf282: vf282 = MLOAD vf280(0x40)
    0xf285: MSTORE vf282, v242_0
    0xf286: vf286(0x20) = CONST 
    0xf288: vf288 = ADD vf286(0x20), vf282
    0xf289: vf289(0x40) = CONST 
    0xf28b: vf28b = MLOAD vf289(0x40)
    0xf28e: vf28e = SUB vf288, vf28b
    0xf290: RETURN vf28b, vf28e

}

function allScamsForSale()() public {
    Begin block 0x243
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x244: v244 = CALLVALUE 
    0x245: v245 = ISZERO v244
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x243], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x243], succ=[0x256]
    =================================
    0x24f: v24f(0x256) = CONST 
    0x252: v252(0x777) = CONST 
    0x255: v255_0 = CALLPRIVATE v252(0x777), v24f(0x256)

    Begin block 0x256
    prev=[0x24e], succ=[0x27d]
    =================================
    0x257: v257(0x40) = CONST 
    0x259: v259 = MLOAD v257(0x40)
    0x25a: v25a(0x20) = CONST 
    0x25e: MSTORE v259, v25a(0x20)
    0x262: v262 = ADD v259, v25a(0x20)
    0x266: v266 = MLOAD v255_0
    0x268: MSTORE v262, v266
    0x269: v269(0x20) = CONST 
    0x26b: v26b = ADD v269(0x20), v262
    0x26f: v26f = MLOAD v255_0
    0x271: v271(0x20) = CONST 
    0x273: v273 = ADD v271(0x20), v255_0
    0x275: v275(0x20) = CONST 
    0x277: v277 = MUL v275(0x20), v26f
    0x27b: v27b(0x0) = CONST 
    0x1420: v1420(0x27d) = CONST 
    0x1440: JUMP v1420(0x27d)

    Begin block 0x27d
    prev=[0x256, 0x286], succ=[0x286, 0x295]
    =================================
    0x27d_0x0: v27d_0 = PHI v27b(0x0), v290
    0x280: v280 = LT v27d_0, v277
    0x281: v281 = ISZERO v280
    0x282: v282(0x295) = CONST 
    0x285: JUMPI v282(0x295), v281

    Begin block 0x286
    prev=[0x27d], succ=[0x27d]
    =================================
    0x286_0x0: v286_0 = PHI v27b(0x0), v290
    0x288: v288 = ADD v273, v286_0
    0x289: v289 = MLOAD v288
    0x28c: v28c = ADD v286_0, v26b
    0x28d: MSTORE v28c, v289
    0x28e: v28e(0x20) = CONST 
    0x290: v290 = ADD v28e(0x20), v286_0
    0x291: v291(0x27d) = CONST 
    0x294: JUMP v291(0x27d)

    Begin block 0x295
    prev=[0x27d], succ=[]
    =================================
    0x29c: v29c = ADD v277, v26b
    0x2a1: v2a1(0x40) = CONST 
    0x2a3: v2a3 = MLOAD v2a1(0x40)
    0x2a6: v2a6 = SUB v29c, v2a3
    0x2a8: RETURN v2a3, v2a6

}

function getScam(uint256)() public {
    Begin block 0x2a9
    prev=[], succ=[0x2b0, 0x2b4]
    =================================
    0x2aa: v2aa = CALLVALUE 
    0x2ab: v2ab = ISZERO v2aa
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x2a9], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x2a9], succ=[0x2bf]
    =================================
    0x2b5: v2b5(0x2bf) = CONST 
    0x2b8: v2b8(0x4) = CONST 
    0x2ba: v2ba = CALLDATALOAD v2b8(0x4)
    0x2bb: v2bb(0x7d5) = CONST 
    0x2be: v2be_0, v2be_1, v2be_2 = CALLPRIVATE v2bb(0x7d5), v2ba, v2b5(0x2bf)

    Begin block 0x2bf
    prev=[0x2b4], succ=[0x2f9]
    =================================
    0x2c0: v2c0(0x40) = CONST 
    0x2c2: v2c2 = MLOAD v2c0(0x40)
    0x2c3: v2c3(0x1) = CONST 
    0x2c5: v2c5(0xa0) = CONST 
    0x2c7: v2c7(0x2) = CONST 
    0x2c9: v2c9(0x10000000000000000000000000000000000000000) = EXP v2c7(0x2), v2c5(0xa0)
    0x2ca: v2ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c9(0x10000000000000000000000000000000000000000), v2c3(0x1)
    0x2cc: v2cc = AND v2be_2, v2ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ce: MSTORE v2c2, v2cc
    0x2cf: v2cf(0x20) = CONST 
    0x2d2: v2d2 = ADD v2c2, v2cf(0x20)
    0x2d5: MSTORE v2d2, v2be_1
    0x2d6: v2d6(0x60) = CONST 
    0x2d8: v2d8(0x40) = CONST 
    0x2db: v2db = ADD v2c2, v2d8(0x40)
    0x2de: MSTORE v2db, v2d6(0x60)
    0x2e1: v2e1 = ADD v2c2, v2d6(0x60)
    0x2e5: v2e5 = MLOAD v2be_0
    0x2e7: MSTORE v2e1, v2e5
    0x2e8: v2e8(0x20) = CONST 
    0x2ea: v2ea = ADD v2e8(0x20), v2e1
    0x2ee: v2ee = MLOAD v2be_0
    0x2f0: v2f0(0x20) = CONST 
    0x2f2: v2f2 = ADD v2f0(0x20), v2be_0
    0x2f7: v2f7(0x0) = CONST 
    0x1e20: v1e20(0x2f9) = CONST 
    0x1e40: JUMP v1e20(0x2f9)

    Begin block 0x2f9
    prev=[0x2bf, 0x302], succ=[0x302, 0x311]
    =================================
    0x2f9_0x0: v2f9_0 = PHI v2f7(0x0), v30c
    0x2fc: v2fc = LT v2f9_0, v2ee
    0x2fd: v2fd = ISZERO v2fc
    0x2fe: v2fe(0x311) = CONST 
    0x301: JUMPI v2fe(0x311), v2fd

    Begin block 0x302
    prev=[0x2f9], succ=[0x2f9]
    =================================
    0x302_0x0: v302_0 = PHI v2f7(0x0), v30c
    0x304: v304 = ADD v2f2, v302_0
    0x305: v305 = MLOAD v304
    0x308: v308 = ADD v302_0, v2ea
    0x309: MSTORE v308, v305
    0x30a: v30a(0x20) = CONST 
    0x30c: v30c = ADD v30a(0x20), v302_0
    0x30d: v30d(0x2f9) = CONST 
    0x310: JUMP v30d(0x2f9)

    Begin block 0x311
    prev=[0x2f9], succ=[0x325, 0x33e]
    =================================
    0x31a: v31a = ADD v2ee, v2ea
    0x31c: v31c(0x1f) = CONST 
    0x31e: v31e = AND v31c(0x1f), v2ee
    0x320: v320 = ISZERO v31e
    0x321: v321(0x33e) = CONST 
    0x324: JUMPI v321(0x33e), v320

    Begin block 0x325
    prev=[0x311], succ=[0x33e]
    =================================
    0x327: v327 = SUB v31a, v31e
    0x329: v329 = MLOAD v327
    0x32a: v32a(0x1) = CONST 
    0x32d: v32d(0x20) = CONST 
    0x32f: v32f = SUB v32d(0x20), v31e
    0x330: v330(0x100) = CONST 
    0x333: v333 = EXP v330(0x100), v32f
    0x334: v334 = SUB v333, v32a(0x1)
    0x335: v335 = NOT v334
    0x336: v336 = AND v335, v329
    0x338: MSTORE v327, v336
    0x339: v339(0x20) = CONST 
    0x33b: v33b = ADD v339(0x20), v327
    0x2820: v2820(0x33e) = CONST 
    0x2840: JUMP v2820(0x33e)

    Begin block 0x33e
    prev=[0x311, 0x325], succ=[]
    =================================
    0x33e_0x1: v33e_1 = PHI v31a, v33b
    0x346: v346(0x40) = CONST 
    0x348: v348 = MLOAD v346(0x40)
    0x34b: v34b = SUB v33e_1, v348
    0x34d: RETURN v348, v34b

}

function 0x398(v398arg0) private {
    Begin block 0x398
    prev=[], succ=[0xf480]
    =================================
    0x399: v399(0x1) = CONST 
    0x39b: v39b = SLOAD v399(0x1)
    0x3220: v3220(0xf480) = CONST 
    0x3240: JUMP v3220(0xf480)

    Begin block 0xf480
    prev=[0x398], succ=[]
    =================================
    0xf482: RETURNPRIVATE v398arg0, v39b

}

function 0x491(v491arg0) private {
    Begin block 0x491
    prev=[], succ=[0x4a8, 0x4ac]
    =================================
    0x492: v492(0x0) = CONST 
    0x494: v494 = SLOAD v492(0x0)
    0x495: v495 = CALLER 
    0x496: v496(0x1) = CONST 
    0x498: v498(0xa0) = CONST 
    0x49a: v49a(0x2) = CONST 
    0x49c: v49c(0x10000000000000000000000000000000000000000) = EXP v49a(0x2), v498(0xa0)
    0x49d: v49d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49c(0x10000000000000000000000000000000000000000), v496(0x1)
    0x4a0: v4a0 = AND v49d(0xffffffffffffffffffffffffffffffffffffffff), v495
    0x4a2: v4a2 = AND v494, v49d(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a3: v4a3 = EQ v4a2, v4a0
    0x4a4: v4a4(0x4ac) = CONST 
    0x4a7: JUMPI v4a4(0x4ac), v4a3

    Begin block 0x4a8
    prev=[0x491], succ=[]
    =================================
    0x4a8: v4a8(0x0) = CONST 
    0x4ab: REVERT v4a8(0x0), v4a8(0x0)

    Begin block 0x4ac
    prev=[0x491], succ=[0x4e1, 0x4e5]
    =================================
    0x4ad: v4ad(0x0) = CONST 
    0x4af: v4af = SLOAD v4ad(0x0)
    0x4b0: v4b0(0x1) = CONST 
    0x4b2: v4b2(0xa0) = CONST 
    0x4b4: v4b4(0x2) = CONST 
    0x4b6: v4b6(0x10000000000000000000000000000000000000000) = EXP v4b4(0x2), v4b2(0xa0)
    0x4b7: v4b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b6(0x10000000000000000000000000000000000000000), v4b0(0x1)
    0x4ba: v4ba = AND v4b7(0xffffffffffffffffffffffffffffffffffffffff), v4af
    0x4bc: v4bc = ADDRESS 
    0x4bd: v4bd = AND v4bc, v4b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4be: v4be = BALANCE v4bd
    0x4c0: v4c0 = ISZERO v4be
    0x4c1: v4c1(0x8fc) = CONST 
    0x4c4: v4c4 = MUL v4c1(0x8fc), v4c0
    0x4c6: v4c6(0x40) = CONST 
    0x4c8: v4c8 = MLOAD v4c6(0x40)
    0x4c9: v4c9(0x0) = CONST 
    0x4cb: v4cb(0x40) = CONST 
    0x4cd: v4cd = MLOAD v4cb(0x40)
    0x4d0: v4d0 = SUB v4c8, v4cd
    0x4d5: v4d5 = CALL v4c4, v4ba, v4be, v4cd, v4d0, v4cd, v4c9(0x0)
    0x4db: v4db = ISZERO v4d5
    0x4dc: v4dc = ISZERO v4db
    0x4dd: v4dd(0x4e5) = CONST 
    0x4e0: JUMPI v4dd(0x4e5), v4dc

    Begin block 0x4e1
    prev=[0x4ac], succ=[]
    =================================
    0x4e1: v4e1(0x0) = CONST 
    0x4e4: REVERT v4e1(0x0), v4e1(0x0)

    Begin block 0x4e5
    prev=[0x4ac], succ=[]
    =================================
    0x4e6: RETURNPRIVATE v491arg0

}

function 0x4e7(v4e7arg0, v4e7arg1) private {
    Begin block 0x4e7
    prev=[], succ=[0x4f5]
    =================================
    0x4e8: v4e8(0x0) = CONST 
    0x4ea: v4ea(0xf2b0) = CONST 
    0x4ed: v4ed(0x4f5) = CONST 
    0x4f1: v4f1(0x55e) = CONST 
    0x4f4: v4f4_0 = CALLPRIVATE v4f1(0x55e), v4e7arg0, v4ed(0x4f5)

    Begin block 0x4f5
    prev=[0x4e7], succ=[0xf2b0]
    =================================
    0x4f6: v4f6(0x75f) = CONST 
    0x4f9: v4f9_0 = CALLPRIVATE v4f6(0x75f), v4f4_0, v4ea(0xf2b0)

    Begin block 0xf2b0
    prev=[0x4f5], succ=[]
    =================================
    0xf2b5: RETURNPRIVATE v4e7arg1, v4f9_0

}

function 0x55e(v55earg0, v55earg1) private {
    Begin block 0x55e
    prev=[], succ=[]
    =================================
    0x55f: v55f(0x0) = CONST 
    0x563: MSTORE v55f(0x0), v55earg0
    0x564: v564(0x3) = CONST 
    0x566: v566(0x20) = CONST 
    0x568: MSTORE v566(0x20), v564(0x3)
    0x569: v569(0x40) = CONST 
    0x56c: v56c = SHA3 v55f(0x0), v569(0x40)
    0x56d: v56d = SLOAD v56c
    0x56f: RETURNPRIVATE v55earg1, v56d

}

function 0x570(v570arg0, v570arg1) private {
    Begin block 0x570
    prev=[], succ=[]
    =================================
    0x571: v571(0x0) = CONST 
    0x575: MSTORE v571(0x0), v570arg0
    0x576: v576(0x4) = CONST 
    0x578: v578(0x20) = CONST 
    0x57a: MSTORE v578(0x20), v576(0x4)
    0x57b: v57b(0x40) = CONST 
    0x57e: v57e = SHA3 v571(0x0), v57b(0x40)
    0x57f: v57f = SLOAD v57e
    0x580: v580(0x1) = CONST 
    0x582: v582(0xa0) = CONST 
    0x584: v584(0x2) = CONST 
    0x586: v586(0x10000000000000000000000000000000000000000) = EXP v584(0x2), v582(0xa0)
    0x587: v587(0xffffffffffffffffffffffffffffffffffffffff) = SUB v586(0x10000000000000000000000000000000000000000), v580(0x1)
    0x588: v588 = AND v587(0xffffffffffffffffffffffffffffffffffffffff), v57f
    0x58a: RETURNPRIVATE v570arg1, v588

}

function 0x58b(v58barg0, v58barg1) private {
    Begin block 0x58b
    prev=[], succ=[0x8b3]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: v58f(0x0) = CONST 
    0x592: v592(0x59a) = CONST 
    0x595: v595 = CALLER 
    0x596: v596(0x8b3) = CONST 
    0x599: JUMP v596(0x8b3)

    Begin block 0x8b3
    prev=[0x58b], succ=[0x59a]
    =================================
    0x8b4: v8b4(0x0) = CONST 
    0x8b7: v8b7 = EXTCODESIZE v595
    0x8b8: v8b8 = GT v8b7, v8b4(0x0)
    0x8ba: JUMP v592(0x59a)

    Begin block 0x59a
    prev=[0x8b3], succ=[0x5a0, 0x5a4]
    =================================
    0x59b: v59b = ISZERO v8b8
    0x59c: v59c(0x5a4) = CONST 
    0x59f: JUMPI v59c(0x5a4), v59b

    Begin block 0x5a0
    prev=[0x59a], succ=[]
    =================================
    0x5a0: v5a0(0x0) = CONST 
    0x5a3: REVERT v5a0(0x0), v5a0(0x0)

    Begin block 0x5a4
    prev=[0x59a], succ=[0x5af]
    =================================
    0x5a5: v5a5(0x0) = CONST 
    0x5a7: v5a7(0x5af) = CONST 
    0x5ab: v5ab(0x55e) = CONST 
    0x5ae: v5ae_0 = CALLPRIVATE v5ab(0x55e), v58barg0, v5a7(0x5af)

    Begin block 0x5af
    prev=[0x5a4], succ=[0x5b5, 0x5b9]
    =================================
    0x5b0: v5b0 = GT v5ae_0, v5a5(0x0)
    0x5b1: v5b1(0x5b9) = CONST 
    0x5b4: JUMPI v5b1(0x5b9), v5b0

    Begin block 0x5b5
    prev=[0x5af], succ=[]
    =================================
    0x5b5: v5b5(0x0) = CONST 
    0x5b8: REVERT v5b5(0x0), v5b5(0x0)

    Begin block 0x5b9
    prev=[0x5af], succ=[0x5c4]
    =================================
    0x5ba: v5ba(0x0) = CONST 
    0x5bc: v5bc(0x5c4) = CONST 
    0x5c0: v5c0(0x570) = CONST 
    0x5c3: v5c3_0 = CALLPRIVATE v5c0(0x570), v58barg0, v5bc(0x5c4)

    Begin block 0x5c4
    prev=[0x5b9], succ=[0x5d4, 0x5d8]
    =================================
    0x5c5: v5c5(0x1) = CONST 
    0x5c7: v5c7(0xa0) = CONST 
    0x5c9: v5c9(0x2) = CONST 
    0x5cb: v5cb(0x10000000000000000000000000000000000000000) = EXP v5c9(0x2), v5c7(0xa0)
    0x5cc: v5cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cb(0x10000000000000000000000000000000000000000), v5c5(0x1)
    0x5cd: v5cd = AND v5cc(0xffffffffffffffffffffffffffffffffffffffff), v5c3_0
    0x5ce: v5ce = EQ v5cd, v5ba(0x0)
    0x5cf: v5cf = ISZERO v5ce
    0x5d0: v5d0(0x5d8) = CONST 
    0x5d3: JUMPI v5d0(0x5d8), v5cf

    Begin block 0x5d4
    prev=[0x5c4], succ=[]
    =================================
    0x5d4: v5d4(0x0) = CONST 
    0x5d7: REVERT v5d4(0x0), v5d4(0x0)

    Begin block 0x5d8
    prev=[0x5c4], succ=[0x5e1]
    =================================
    0x5d9: v5d9(0x5e1) = CONST 
    0x5dd: v5dd(0x55e) = CONST 
    0x5e0: v5e0_0 = CALLPRIVATE v5dd(0x55e), v58barg0, v5d9(0x5e1)

    Begin block 0x5e1
    prev=[0x5d8], succ=[0x5e8, 0x5ec]
    =================================
    0x5e2: v5e2 = CALLVALUE 
    0x5e3: v5e3 = EQ v5e2, v5e0_0
    0x5e4: v5e4(0x5ec) = CONST 
    0x5e7: JUMPI v5e4(0x5ec), v5e3

    Begin block 0x5e8
    prev=[0x5e1], succ=[]
    =================================
    0x5e8: v5e8(0x0) = CONST 
    0x5eb: REVERT v5e8(0x0), v5e8(0x0)

    Begin block 0x5ec
    prev=[0x5e1], succ=[0x5ff]
    =================================
    0x5ed: v5ed = CALLER 
    0x5ee: v5ee(0x1) = CONST 
    0x5f0: v5f0(0xa0) = CONST 
    0x5f2: v5f2(0x2) = CONST 
    0x5f4: v5f4(0x10000000000000000000000000000000000000000) = EXP v5f2(0x2), v5f0(0xa0)
    0x5f5: v5f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f4(0x10000000000000000000000000000000000000000), v5ee(0x1)
    0x5f6: v5f6 = AND v5f5(0xffffffffffffffffffffffffffffffffffffffff), v5ed
    0x5f7: v5f7(0x5ff) = CONST 
    0x5fb: v5fb(0x570) = CONST 
    0x5fe: v5fe_0 = CALLPRIVATE v5fb(0x570), v58barg0, v5f7(0x5ff)

    Begin block 0x5ff
    prev=[0x5ec], succ=[0x60f, 0x613]
    =================================
    0x600: v600(0x1) = CONST 
    0x602: v602(0xa0) = CONST 
    0x604: v604(0x2) = CONST 
    0x606: v606(0x10000000000000000000000000000000000000000) = EXP v604(0x2), v602(0xa0)
    0x607: v607(0xffffffffffffffffffffffffffffffffffffffff) = SUB v606(0x10000000000000000000000000000000000000000), v600(0x1)
    0x608: v608 = AND v607(0xffffffffffffffffffffffffffffffffffffffff), v5fe_0
    0x609: v609 = EQ v608, v5f6
    0x60a: v60a = ISZERO v609
    0x60b: v60b(0x613) = CONST 
    0x60e: JUMPI v60b(0x613), v60a

    Begin block 0x60f
    prev=[0x5ff], succ=[]
    =================================
    0x60f: v60f(0x0) = CONST 
    0x612: REVERT v60f(0x0), v60f(0x0)

    Begin block 0x613
    prev=[0x5ff], succ=[0x61c]
    =================================
    0x614: v614(0x61c) = CONST 
    0x618: v618(0x570) = CONST 
    0x61b: v61b_0 = CALLPRIVATE v618(0x570), v58barg0, v614(0x61c)

    Begin block 0x61c
    prev=[0x613], succ=[0x62a]
    =================================
    0x61f: v61f = CALLER 
    0x622: v622(0x62a) = CONST 
    0x626: v626(0x55e) = CONST 
    0x629: v629_0 = CALLPRIVATE v626(0x55e), v58barg0, v622(0x62a)

    Begin block 0x62a
    prev=[0x61c], succ=[0x669]
    =================================
    0x62b: v62b(0x0) = CONST 
    0x62f: MSTORE v62b(0x0), v58barg0
    0x630: v630(0x4) = CONST 
    0x632: v632(0x20) = CONST 
    0x634: MSTORE v632(0x20), v630(0x4)
    0x635: v635(0x40) = CONST 
    0x638: v638 = SHA3 v62b(0x0), v635(0x40)
    0x63a: v63a = SLOAD v638
    0x63b: v63b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x650: v650(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v63b(0xffffffffffffffffffffffffffffffffffffffff)
    0x651: v651 = AND v650(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v63a
    0x652: v652(0x1) = CONST 
    0x654: v654(0xa0) = CONST 
    0x656: v656(0x2) = CONST 
    0x658: v658(0x10000000000000000000000000000000000000000) = EXP v656(0x2), v654(0xa0)
    0x659: v659(0xffffffffffffffffffffffffffffffffffffffff) = SUB v658(0x10000000000000000000000000000000000000000), v652(0x1)
    0x65b: v65b = AND v61f, v659(0xffffffffffffffffffffffffffffffffffffffff)
    0x65c: v65c = OR v65b, v651
    0x65e: SSTORE v638, v65c
    0x661: v661(0x669) = CONST 
    0x665: v665(0x4e7) = CONST 
    0x668: v668_0 = CALLPRIVATE v665(0x4e7), v58barg0, v661(0x669)

    Begin block 0x669
    prev=[0x62a], succ=[0xf2d5]
    =================================
    0x66a: v66a(0x3) = CONST 
    0x66c: v66c(0x0) = CONST 
    0x670: MSTORE v66c(0x0), v58barg0
    0x671: v671(0x20) = CONST 
    0x673: v673(0x20) = ADD v671(0x20), v66c(0x0)
    0x676: MSTORE v673(0x20), v66a(0x3)
    0x677: v677(0x20) = CONST 
    0x679: v679(0x40) = ADD v677(0x20), v673(0x20)
    0x67a: v67a(0x0) = CONST 
    0x67c: v67c = SHA3 v67a(0x0), v679(0x40)
    0x67f: SSTORE v67c, v668_0
    0x682: v682(0x1) = CONST 
    0x684: v684(0xa0) = CONST 
    0x686: v686(0x2) = CONST 
    0x688: v688(0x10000000000000000000000000000000000000000) = EXP v686(0x2), v684(0xa0)
    0x689: v689(0xffffffffffffffffffffffffffffffffffffffff) = SUB v688(0x10000000000000000000000000000000000000000), v682(0x1)
    0x68a: v68a = AND v689(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x68c: v68c(0xd2728f908c7e0feb83c6278798370fcb86b62f236c9dbf1a3f541096c2159040) = CONST 
    0x6ae: v6ae(0x40) = CONST 
    0x6b0: v6b0 = MLOAD v6ae(0x40)
    0x6b3: MSTORE v6b0, v629_0
    0x6b4: v6b4(0x20) = CONST 
    0x6b6: v6b6 = ADD v6b4(0x20), v6b0
    0x6b7: v6b7(0x40) = CONST 
    0x6b9: v6b9 = MLOAD v6b7(0x40)
    0x6bc: v6bc = SUB v6b6, v6b9
    0x6be: LOG3 v6b9, v6bc, v68c(0xd2728f908c7e0feb83c6278798370fcb86b62f236c9dbf1a3f541096c2159040), v58barg0, v68a
    0x6c0: v6c0(0x1) = CONST 
    0x6c2: v6c2(0xa0) = CONST 
    0x6c4: v6c4(0x2) = CONST 
    0x6c6: v6c6(0x10000000000000000000000000000000000000000) = EXP v6c4(0x2), v6c2(0xa0)
    0x6c7: v6c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c6(0x10000000000000000000000000000000000000000), v6c0(0x1)
    0x6c8: v6c8 = AND v6c7(0xffffffffffffffffffffffffffffffffffffffff), v61b_0
    0x6ca: v6ca(0x66f5cd880edf48cdde6c966e5da0784fcc4c5e85572b8b3b62c4357798d447d7) = CONST 
    0x6ec: v6ec(0x40) = CONST 
    0x6ee: v6ee = MLOAD v6ec(0x40)
    0x6f1: MSTORE v6ee, v629_0
    0x6f2: v6f2(0x20) = CONST 
    0x6f4: v6f4 = ADD v6f2(0x20), v6ee
    0x6f5: v6f5(0x40) = CONST 
    0x6f7: v6f7 = MLOAD v6f5(0x40)
    0x6fa: v6fa = SUB v6f4, v6f7
    0x6fc: LOG3 v6f7, v6fa, v6ca(0x66f5cd880edf48cdde6c966e5da0784fcc4c5e85572b8b3b62c4357798d447d7), v58barg0, v6c8
    0x6fd: v6fd(0x722) = CONST 
    0x700: v700(0x64) = CONST 
    0x702: v702(0xf2d5) = CONST 
    0x705: v705(0x6) = CONST 
    0x707: v707 = SLOAD v705(0x6)
    0x709: v709(0x8bb) = CONST 
    0x70f: v70f(0xffffffff) = CONST 
    0x714: v714(0x8bb) = AND v70f(0xffffffff), v709(0x8bb)
    0x715: v715_0 = CALLPRIVATE v714(0x8bb), v707, v629_0, v702(0xf2d5)

    Begin block 0xf2d5
    prev=[0x669], succ=[0x722]
    =================================
    0xf2d7: vf2d7(0xffffffff) = CONST 
    0xf2dc: vf2dc(0x8f1) = CONST 
    0xf2df: vf2df(0x8f1) = AND vf2dc(0x8f1), vf2d7(0xffffffff)
    0xf2e0: vf2e0_0 = CALLPRIVATE vf2df(0x8f1), v700(0x64), v715_0, v6fd(0x722)

    Begin block 0x722
    prev=[0xf2d5], succ=[0x754, 0x758]
    =================================
    0x725: v725(0x1) = CONST 
    0x727: v727(0xa0) = CONST 
    0x729: v729(0x2) = CONST 
    0x72b: v72b(0x10000000000000000000000000000000000000000) = EXP v729(0x2), v727(0xa0)
    0x72c: v72c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72b(0x10000000000000000000000000000000000000000), v725(0x1)
    0x72e: v72e = AND v61b_0, v72c(0xffffffffffffffffffffffffffffffffffffffff)
    0x731: v731 = SUB v629_0, vf2e0_0
    0x733: v733 = ISZERO v731
    0x734: v734(0x8fc) = CONST 
    0x737: v737 = MUL v734(0x8fc), v733
    0x739: v739(0x40) = CONST 
    0x73b: v73b = MLOAD v739(0x40)
    0x73c: v73c(0x0) = CONST 
    0x73e: v73e(0x40) = CONST 
    0x740: v740 = MLOAD v73e(0x40)
    0x743: v743 = SUB v73b, v740
    0x748: v748 = CALL v737, v72e, v731, v740, v743, v740, v73c(0x0)
    0x74e: v74e = ISZERO v748
    0x74f: v74f = ISZERO v74e
    0x750: v750(0x758) = CONST 
    0x753: JUMPI v750(0x758), v74f

    Begin block 0x754
    prev=[0x722], succ=[]
    =================================
    0x754: v754(0x0) = CONST 
    0x757: REVERT v754(0x0), v754(0x0)

    Begin block 0x758
    prev=[0x722], succ=[]
    =================================
    0x75e: RETURNPRIVATE v58barg1

}

function 0x75f(v75farg0, v75farg1) private {
    Begin block 0x75f
    prev=[], succ=[0xf325]
    =================================
    0x760: v760(0x0) = CONST 
    0x762: v762(0xf300) = CONST 
    0x765: v765(0x64) = CONST 
    0x767: v767(0xf325) = CONST 
    0x76b: v76b(0x7d) = CONST 
    0x76d: v76d(0xffffffff) = CONST 
    0x772: v772(0x8bb) = CONST 
    0x775: v775(0x8bb) = AND v772(0x8bb), v76d(0xffffffff)
    0x776: v776_0 = CALLPRIVATE v775(0x8bb), v76b(0x7d), v75farg0, v767(0xf325)

    Begin block 0xf325
    prev=[0x75f], succ=[0xf300]
    =================================
    0xf327: vf327(0xffffffff) = CONST 
    0xf32c: vf32c(0x8f1) = CONST 
    0xf32f: vf32f(0x8f1) = AND vf32c(0x8f1), vf327(0xffffffff)
    0xf330: vf330_0 = CALLPRIVATE vf32f(0x8f1), v765(0x64), v776_0, v762(0xf300)

    Begin block 0xf300
    prev=[0xf325], succ=[]
    =================================
    0xf305: RETURNPRIVATE v75farg1, vf330_0

}

function 0x777(v777arg0) private {
    Begin block 0x777
    prev=[], succ=[0x77f]
    =================================
    0x778: v778(0x77f) = CONST 
    0x77b: v77b(0x9af) = CONST 
    0x77e: v77e_0 = CALLPRIVATE v77b(0x9af), v778(0x77f)

    Begin block 0x77f
    prev=[0x777], succ=[0x7a7, 0x7cb]
    =================================
    0x780: v780(0x1) = CONST 
    0x783: v783 = SLOAD v780(0x1)
    0x785: v785(0x20) = CONST 
    0x787: v787 = MUL v785(0x20), v783
    0x788: v788(0x20) = CONST 
    0x78a: v78a = ADD v788(0x20), v787
    0x78b: v78b(0x40) = CONST 
    0x78d: v78d = MLOAD v78b(0x40)
    0x790: v790 = ADD v78d, v78a
    0x791: v791(0x40) = CONST 
    0x793: MSTORE v791(0x40), v790
    0x79a: MSTORE v78d, v783
    0x79b: v79b(0x20) = CONST 
    0x79d: v79d = ADD v79b(0x20), v78d
    0x7a0: v7a0 = SLOAD v780(0x1)
    0x7a2: v7a2 = ISZERO v7a0
    0x7a3: v7a3(0x7cb) = CONST 
    0x7a6: JUMPI v7a3(0x7cb), v7a2

    Begin block 0x7a7
    prev=[0x77f], succ=[0x7b7]
    =================================
    0x7a7: v7a7(0x20) = CONST 
    0x7a9: v7a9 = MUL v7a7(0x20), v7a0
    0x7ab: v7ab = ADD v79d, v7a9
    0x7ae: v7ae(0x0) = CONST 
    0x7b0: MSTORE v7ae(0x0), v780(0x1)
    0x7b1: v7b1(0x20) = CONST 
    0x7b3: v7b3(0x0) = CONST 
    0x7b5: v7b5 = SHA3 v7b3(0x0), v7b1(0x20)
    0x4620: v4620(0x7b7) = CONST 
    0x4640: JUMP v4620(0x7b7)

    Begin block 0x7b7
    prev=[0x7a7, 0x7b7], succ=[0x7b7, 0x7cb]
    =================================
    0x7b7_0x0: v7b7_0 = PHI v79d, v7be
    0x7b7_0x1: v7b7_1 = PHI v7b5, v7c2
    0x7b9: v7b9 = SLOAD v7b7_1
    0x7bb: MSTORE v7b7_0, v7b9
    0x7bc: v7bc(0x20) = CONST 
    0x7be: v7be = ADD v7bc(0x20), v7b7_0
    0x7c0: v7c0(0x1) = CONST 
    0x7c2: v7c2 = ADD v7c0(0x1), v7b7_1
    0x7c6: v7c6 = GT v7ab, v7be
    0x7c7: v7c7(0x7b7) = CONST 
    0x7ca: JUMPI v7c7(0x7b7), v7c6

    Begin block 0x7cb
    prev=[0x77f, 0x7b7], succ=[]
    =================================
    0x7d4: RETURNPRIVATE v777arg0, v78d

}

function 0x7d5(v7d5arg0, v7d5arg1) private {
    Begin block 0x7d5
    prev=[], succ=[0x7e0]
    =================================
    0x7d6: v7d6(0x0) = CONST 
    0x7d9: v7d9(0x7e0) = CONST 
    0x7dc: v7dc(0x9af) = CONST 
    0x7df: v7df_0 = CALLPRIVATE v7dc(0x9af), v7d9(0x7e0)

    Begin block 0x7e0
    prev=[0x7d5], succ=[0x85f, 0xf350]
    =================================
    0x7e1: v7e1(0x0) = CONST 
    0x7e5: MSTORE v7e1(0x0), v7d5arg0
    0x7e6: v7e6(0x4) = CONST 
    0x7e8: v7e8(0x20) = CONST 
    0x7ec: MSTORE v7e8(0x20), v7e6(0x4)
    0x7ed: v7ed(0x40) = CONST 
    0x7f1: v7f1 = SHA3 v7e1(0x0), v7ed(0x40)
    0x7f2: v7f2 = SLOAD v7f1
    0x7f3: v7f3(0x3) = CONST 
    0x7f6: MSTORE v7e8(0x20), v7f3(0x3)
    0x7f9: v7f9 = SHA3 v7e1(0x0), v7ed(0x40)
    0x7fa: v7fa = SLOAD v7f9
    0x7fb: v7fb(0x5) = CONST 
    0x7fe: MSTORE v7e8(0x20), v7fb(0x5)
    0x802: v802 = SHA3 v7e1(0x0), v7ed(0x40)
    0x804: v804 = SLOAD v802
    0x805: v805(0x1) = CONST 
    0x807: v807(0xa0) = CONST 
    0x809: v809(0x2) = CONST 
    0x80b: v80b(0x10000000000000000000000000000000000000000) = EXP v809(0x2), v807(0xa0)
    0x80c: v80c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v80b(0x10000000000000000000000000000000000000000), v805(0x1)
    0x80f: v80f = AND v7f2, v80c(0xffffffffffffffffffffffffffffffffffffffff)
    0x815: v815(0x2) = CONST 
    0x817: v817(0x0) = CONST 
    0x819: v819(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v817(0x0)
    0x81a: v81a(0x1) = CONST 
    0x81d: v81d = AND v804, v81a(0x1)
    0x81e: v81e = ISZERO v81d
    0x81f: v81f(0x100) = CONST 
    0x822: v822 = MUL v81f(0x100), v81e
    0x823: v823 = ADD v822, v819(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x826: v826 = AND v804, v823
    0x827: v827 = DIV v826, v815(0x2)
    0x829: v829(0x1f) = CONST 
    0x82c: v82c = ADD v827, v829(0x1f)
    0x82f: v82f = DIV v82c, v7e8(0x20)
    0x831: v831 = MUL v7e8(0x20), v82f
    0x832: v832 = ADD v831, v7e8(0x20)
    0x834: v834 = MLOAD v7ed(0x40)
    0x837: v837 = ADD v834, v832
    0x838: v838(0x40) = CONST 
    0x83a: MSTORE v838(0x40), v837
    0x841: MSTORE v834, v827
    0x842: v842(0x20) = CONST 
    0x844: v844 = ADD v842(0x20), v834
    0x847: v847 = SLOAD v802
    0x848: v848(0x1) = CONST 
    0x84b: v84b(0x1) = CONST 
    0x84d: v84d = AND v84b(0x1), v847
    0x84e: v84e = ISZERO v84d
    0x84f: v84f(0x100) = CONST 
    0x852: v852 = MUL v84f(0x100), v84e
    0x853: v853 = SUB v852, v848(0x1)
    0x854: v854 = AND v853, v847
    0x855: v855(0x2) = CONST 
    0x858: v858 = DIV v854, v855(0x2)
    0x85a: v85a = ISZERO v858
    0x85b: v85b(0xf350) = CONST 
    0x85e: JUMPI v85b(0xf350), v85a

    Begin block 0x85f
    prev=[0x7e0], succ=[0x867, 0x87a]
    =================================
    0x860: v860(0x1f) = CONST 
    0x862: v862 = LT v860(0x1f), v858
    0x863: v863(0x87a) = CONST 
    0x866: JUMPI v863(0x87a), v862

    Begin block 0x867
    prev=[0x85f], succ=[0xf37d]
    =================================
    0x867: v867(0x100) = CONST 
    0x86c: v86c = SLOAD v802
    0x86d: v86d = DIV v86c, v867(0x100)
    0x86e: v86e = MUL v86d, v867(0x100)
    0x870: MSTORE v844, v86e
    0x872: v872(0x20) = CONST 
    0x874: v874 = ADD v872(0x20), v844
    0x876: v876(0xf37d) = CONST 
    0x879: JUMP v876(0xf37d)

    Begin block 0xf37d
    prev=[0x867], succ=[]
    =================================
    0xf38a: RETURNPRIVATE v7d5arg1, v834, v7fa, v80f

    Begin block 0x87a
    prev=[0x85f], succ=[0x888]
    =================================
    0x87c: v87c = ADD v844, v858
    0x87f: v87f(0x0) = CONST 
    0x881: MSTORE v87f(0x0), v802
    0x882: v882(0x20) = CONST 
    0x884: v884(0x0) = CONST 
    0x886: v886 = SHA3 v884(0x0), v882(0x20)
    0x5020: v5020(0x888) = CONST 
    0x5040: JUMP v5020(0x888)

    Begin block 0x888
    prev=[0x87a, 0x888], succ=[0x888, 0x89c]
    =================================
    0x888_0x0: v888_0 = PHI v844, v894
    0x888_0x1: v888_1 = PHI v886, v890
    0x88a: v88a = SLOAD v888_1
    0x88c: MSTORE v888_0, v88a
    0x88e: v88e(0x1) = CONST 
    0x890: v890 = ADD v88e(0x1), v888_1
    0x892: v892(0x20) = CONST 
    0x894: v894 = ADD v892(0x20), v888_0
    0x897: v897 = GT v87c, v894
    0x898: v898(0x888) = CONST 
    0x89b: JUMPI v898(0x888), v897

    Begin block 0x89c
    prev=[0x888], succ=[0xf4a2]
    =================================
    0x89e: v89e = SUB v894, v87c
    0x89f: v89f(0x1f) = CONST 
    0x8a1: v8a1 = AND v89f(0x1f), v89e
    0x8a3: v8a3 = ADD v87c, v8a1
    0x5a20: v5a20(0xf4a2) = CONST 
    0x5a40: JUMP v5a20(0xf4a2)

    Begin block 0xf4a2
    prev=[0x89c], succ=[]
    =================================
    0xf4af: RETURNPRIVATE v7d5arg1, v834, v7fa, v80f

    Begin block 0xf350
    prev=[0x7e0], succ=[]
    =================================
    0xf35d: RETURNPRIVATE v7d5arg1, v834, v7fa, v80f

}

function 0x8bb(v8bbarg0, v8bbarg1, v8bbarg2) private {
    Begin block 0x8bb
    prev=[], succ=[0x8c6, 0x8ce]
    =================================
    0x8bc: v8bc(0x0) = CONST 
    0x8c0: v8c0 = ISZERO v8bbarg1
    0x8c1: v8c1 = ISZERO v8c0
    0x8c2: v8c2(0x8ce) = CONST 
    0x8c5: JUMPI v8c2(0x8ce), v8c1

    Begin block 0x8c6
    prev=[0x8bb], succ=[0xf3aa]
    =================================
    0x8c6: v8c6(0x0) = CONST 
    0x8ca: v8ca(0xf3aa) = CONST 
    0x8cd: JUMP v8ca(0xf3aa)

    Begin block 0xf3aa
    prev=[0x8c6], succ=[]
    =================================
    0xf3b0: RETURNPRIVATE v8bbarg2, v8c6(0x0)

    Begin block 0x8ce
    prev=[0x8bb], succ=[0x8dd, 0x8de]
    =================================
    0x8d2: v8d2 = MUL v8bbarg0, v8bbarg1
    0x8d7: v8d7 = ISZERO v8bbarg1
    0x8d8: v8d8 = ISZERO v8d7
    0x8d9: v8d9(0x8de) = CONST 
    0x8dc: JUMPI v8d9(0x8de), v8d8

    Begin block 0x8dd
    prev=[0x8ce], succ=[]
    =================================
    0x8dd: THROW 

    Begin block 0x8de
    prev=[0x8ce], succ=[0x8e5, 0x8e6]
    =================================
    0x8df: v8df = DIV v8d2, v8bbarg1
    0x8e0: v8e0 = EQ v8df, v8bbarg0
    0x8e1: v8e1(0x8e6) = CONST 
    0x8e4: JUMPI v8e1(0x8e6), v8e0

    Begin block 0x8e5
    prev=[0x8de], succ=[]
    =================================
    0x8e5: THROW 

    Begin block 0x8e6
    prev=[0x8de], succ=[0xf4cf]
    =================================
    0x6420: v6420(0xf4cf) = CONST 
    0x6440: JUMP v6420(0xf4cf)

    Begin block 0xf4cf
    prev=[0x8e6], succ=[]
    =================================
    0xf4d5: RETURNPRIVATE v8bbarg2, v8d2

}

function 0x8f1(v8f1arg0, v8f1arg1, v8f1arg2) private {
    Begin block 0x8f1
    prev=[], succ=[0x8fe, 0x8ff]
    =================================
    0x8f2: v8f2(0x0) = CONST 
    0x8f8: v8f8 = ISZERO v8f1arg0
    0x8f9: v8f9 = ISZERO v8f8
    0x8fa: v8fa(0x8ff) = CONST 
    0x8fd: JUMPI v8fa(0x8ff), v8f9

    Begin block 0x8fe
    prev=[0x8f1], succ=[]
    =================================
    0x8fe: THROW 

    Begin block 0x8ff
    prev=[0x8f1], succ=[]
    =================================
    0x900: v900 = DIV v8f1arg1, v8f1arg0
    0x907: RETURNPRIVATE v8f1arg2, v900

}

function 0x908(v908arg0, v908arg1, v908arg2, v908arg3) private {
    Begin block 0x908
    prev=[], succ=[0x939, 0x949]
    =================================
    0x90b: v90b = SLOAD v908arg2
    0x90c: v90c(0x1) = CONST 
    0x90f: v90f(0x1) = CONST 
    0x911: v911 = AND v90f(0x1), v90b
    0x912: v912 = ISZERO v911
    0x913: v913(0x100) = CONST 
    0x916: v916 = MUL v913(0x100), v912
    0x917: v917 = SUB v916, v90c(0x1)
    0x918: v918 = AND v917, v90b
    0x919: v919(0x2) = CONST 
    0x91c: v91c = DIV v918, v919(0x2)
    0x91e: v91e(0x0) = CONST 
    0x920: MSTORE v91e(0x0), v908arg2
    0x921: v921(0x20) = CONST 
    0x923: v923(0x0) = CONST 
    0x925: v925 = SHA3 v923(0x0), v921(0x20)
    0x927: v927(0x1f) = CONST 
    0x929: v929 = ADD v927(0x1f), v91c
    0x92a: v92a(0x20) = CONST 
    0x92d: v92d = DIV v929, v92a(0x20)
    0x92f: v92f = ADD v925, v92d
    0x932: v932(0x1f) = CONST 
    0x934: v934 = LT v932(0x1f), v908arg0
    0x935: v935(0x949) = CONST 
    0x938: JUMPI v935(0x949), v934

    Begin block 0x939
    prev=[0x908], succ=[0x976]
    =================================
    0x93a: v93a = MLOAD v908arg1
    0x93b: v93b(0xff) = CONST 
    0x93d: v93d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v93b(0xff)
    0x93e: v93e = AND v93d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v93a
    0x941: v941 = ADD v908arg0, v908arg0
    0x942: v942 = OR v941, v93e
    0x944: SSTORE v908arg2, v942
    0x945: v945(0x976) = CONST 
    0x948: JUMP v945(0x976)

    Begin block 0x976
    prev=[0x949, 0x95b, 0x939], succ=[0xf3d0]
    =================================
    0x976_0x1: v976_1 = PHI v925, v970
    0x978: v978(0xf3d0) = CONST 
    0x97e: v97e(0x9c1) = CONST 
    0x981: v981_0 = CALLPRIVATE v97e(0x9c1), v976_1, v92f, v978(0xf3d0)

    Begin block 0xf3d0
    prev=[0x976], succ=[]
    =================================
    0xf3d3: RETURNPRIVATE v908arg3, v908arg2

    Begin block 0x949
    prev=[0x908], succ=[0x958, 0x976]
    =================================
    0x94c: v94c = ADD v908arg0, v908arg0
    0x94d: v94d(0x1) = CONST 
    0x94f: v94f = ADD v94d(0x1), v94c
    0x951: SSTORE v908arg2, v94f
    0x953: v953 = ISZERO v908arg0
    0x954: v954(0x976) = CONST 
    0x957: JUMPI v954(0x976), v953

    Begin block 0x958
    prev=[0x949], succ=[0x95b]
    =================================
    0x95a: v95a = ADD v908arg1, v908arg0
    0x6e20: v6e20(0x95b) = CONST 
    0x6e40: JUMP v6e20(0x95b)

    Begin block 0x95b
    prev=[0x958, 0x964], succ=[0x964, 0x976]
    =================================
    0x95b_0x2: v95b_2 = PHI v96b, v908arg1
    0x95e: v95e = GT v95a, v95b_2
    0x95f: v95f = ISZERO v95e
    0x960: v960(0x976) = CONST 
    0x963: JUMPI v960(0x976), v95f

    Begin block 0x964
    prev=[0x95b], succ=[0x95b]
    =================================
    0x964_0x1: v964_1 = PHI v925, v970
    0x964_0x2: v964_2 = PHI v96b, v908arg1
    0x965: v965 = MLOAD v964_2
    0x967: SSTORE v964_1, v965
    0x969: v969(0x20) = CONST 
    0x96b: v96b = ADD v969(0x20), v964_2
    0x96e: v96e(0x1) = CONST 
    0x970: v970 = ADD v96e(0x1), v964_1
    0x972: v972(0x95b) = CONST 
    0x975: JUMP v972(0x95b)

}

function 0x986(v986arg0, v986arg1, v986arg2) private {
    Begin block 0x986
    prev=[], succ=[0x994, 0xf3f3]
    =================================
    0x988: v988 = SLOAD v986arg1
    0x98b: SSTORE v986arg1, v986arg0
    0x98e: v98e = ISZERO v988
    0x98f: v98f = GT v98e, v986arg0
    0x990: v990(0xf3f3) = CONST 
    0x993: JUMPI v990(0xf3f3), v98f

    Begin block 0x994
    prev=[0x986], succ=[0xf417]
    =================================
    0x994: v994(0x0) = CONST 
    0x998: MSTORE v994(0x0), v986arg1
    0x999: v999(0x20) = CONST 
    0x99c: v99c = SHA3 v994(0x0), v999(0x20)
    0x99d: v99d(0xf417) = CONST 
    0x9a2: v9a2 = ADD v99c, v988
    0x9a5: v9a5 = ADD v986arg0, v99c
    0x9a6: v9a6(0x9c1) = CONST 
    0x9a9: v9a9_0 = CALLPRIVATE v9a6(0x9c1), v9a5, v9a2, v99d(0xf417)

    Begin block 0xf417
    prev=[0x994], succ=[]
    =================================
    0xf41b: RETURNPRIVATE v986arg2

    Begin block 0xf3f3
    prev=[0x986], succ=[]
    =================================
    0xf3f7: RETURNPRIVATE v986arg2

}

function 0x9af(v9afarg0) private {
    Begin block 0x9af
    prev=[], succ=[]
    =================================
    0x9b0: v9b0(0x20) = CONST 
    0x9b2: v9b2(0x40) = CONST 
    0x9b4: v9b4 = MLOAD v9b2(0x40)
    0x9b7: v9b7 = ADD v9b4, v9b0(0x20)
    0x9b8: v9b8(0x40) = CONST 
    0x9ba: MSTORE v9b8(0x40), v9b7
    0x9bb: v9bb(0x0) = CONST 
    0x9be: MSTORE v9b4, v9bb(0x0)
    0x9c0: RETURNPRIVATE v9afarg0, v9b4

}

function 0x9c1(v9c1arg0, v9c1arg1, v9c1arg2) private {
    Begin block 0x9c1
    prev=[], succ=[0xf43b]
    =================================
    0x9c2: v9c2(0xf43b) = CONST 
    0x7820: v7820(0x9c7) = CONST 
    0x7840: v7840_0 = CALLPRIVATE v7820(0x9c7), v9c1arg0, v9c1arg1, v9c2(0xf43b)

    Begin block 0xf43b
    prev=[0x9c1], succ=[]
    =================================
    0xf43d: RETURNPRIVATE v9c1arg2, v7840_0

}

function 0x9c7(v9c7arg0, v9c7arg1, v9c7arg2) private {
    Begin block 0x9c7
    prev=[0x9d0], succ=[0x9d0, 0xf45d]
    =================================
    0x9c7_0x0: v9c7_0 = PHI v9d6, v9c7arg0
    0x9ca: v9ca = GT v9c7arg1, v9c7_0
    0x9cb: v9cb = ISZERO v9ca
    0x9cc: v9cc(0xf45d) = CONST 
    0x9cf: JUMPI v9cc(0xf45d), v9cb

    Begin block 0x9d0
    prev=[0x9c7], succ=[0x9c7]
    =================================
    0x9d0: v9d0(0x0) = CONST 
    0x9d0_0x0: v9d0_0 = PHI v9d6, v9c7arg0
    0x9d3: SSTORE v9d0_0, v9d0(0x0)
    0x9d4: v9d4(0x1) = CONST 
    0x9d6: v9d6 = ADD v9d4(0x1), v9d0_0
    0x9d7: v9d7(0x9c7) = CONST 
    0x9da: JUMP v9d7(0x9c7)

    Begin block 0x9c7
    prev=[0x9d0], succ=[0x9d0, 0xf45d]
    =================================
    0x9c7_0x0: v9c7_0 = PHI v9d6, v9c7arg0
    0x9ca: v9ca = GT v9c7arg1, v9c7_0
    0x9cb: v9cb = ISZERO v9ca
    0x9cc: v9cc(0xf45d) = CONST 
    0x9cf: JUMPI v9cc(0xf45d), v9cb

    Begin block 0xf45d
    prev=[0x9c7], succ=[]
    =================================
    0xf460: RETURNPRIVATE v9c7arg2, v9c7arg1

}

function fallback()() public {
    Begin block 0xcf
    prev=[], succ=[]
    =================================
    0xd0: vd0(0x0) = CONST 
    0xd3: REVERT vd0(0x0), vd0(0x0)

}

function setOwner(address)() public {
    Begin block 0xd4
    prev=[], succ=[0xdb, 0xdf]
    =================================
    0xd5: vd5 = CALLVALUE 
    0xd6: vd6 = ISZERO vd5
    0xd7: vd7(0xdf) = CONST 
    0xda: JUMPI vd7(0xdf), vd6

    Begin block 0xdb
    prev=[0xd4], succ=[]
    =================================
    0xdb: vdb(0x0) = CONST 
    0xde: REVERT vdb(0x0), vdb(0x0)

    Begin block 0xdf
    prev=[0xd4], succ=[0x34e]
    =================================
    0xe0: ve0(0xf0a0) = CONST 
    0xe3: ve3(0x1) = CONST 
    0xe5: ve5(0xa0) = CONST 
    0xe7: ve7(0x2) = CONST 
    0xe9: ve9(0x10000000000000000000000000000000000000000) = EXP ve7(0x2), ve5(0xa0)
    0xea: vea(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve9(0x10000000000000000000000000000000000000000), ve3(0x1)
    0xeb: veb(0x4) = CONST 
    0xed: ved = CALLDATALOAD veb(0x4)
    0xee: vee = AND ved, vea(0xffffffffffffffffffffffffffffffffffffffff)
    0xef: vef(0x34e) = CONST 
    0xf2: JUMP vef(0x34e)

    Begin block 0x34e
    prev=[0xdf], succ=[0x365, 0x369]
    =================================
    0x34f: v34f(0x0) = CONST 
    0x351: v351 = SLOAD v34f(0x0)
    0x352: v352 = CALLER 
    0x353: v353(0x1) = CONST 
    0x355: v355(0xa0) = CONST 
    0x357: v357(0x2) = CONST 
    0x359: v359(0x10000000000000000000000000000000000000000) = EXP v357(0x2), v355(0xa0)
    0x35a: v35a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v359(0x10000000000000000000000000000000000000000), v353(0x1)
    0x35d: v35d = AND v35a(0xffffffffffffffffffffffffffffffffffffffff), v352
    0x35f: v35f = AND v351, v35a(0xffffffffffffffffffffffffffffffffffffffff)
    0x360: v360 = EQ v35f, v35d
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x34e], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

    Begin block 0x369
    prev=[0x34e], succ=[0xf0a0]
    =================================
    0x36a: v36a(0x0) = CONST 
    0x36d: v36d = SLOAD v36a(0x0)
    0x36e: v36e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x383: v383(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v36e(0xffffffffffffffffffffffffffffffffffffffff)
    0x384: v384 = AND v383(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v36d
    0x385: v385(0x1) = CONST 
    0x387: v387(0xa0) = CONST 
    0x389: v389(0x2) = CONST 
    0x38b: v38b(0x10000000000000000000000000000000000000000) = EXP v389(0x2), v387(0xa0)
    0x38c: v38c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38b(0x10000000000000000000000000000000000000000), v385(0x1)
    0x390: v390 = AND v38c(0xffffffffffffffffffffffffffffffffffffffff), vee
    0x394: v394 = OR v390, v384
    0x396: SSTORE v36a(0x0), v394
    0x397: JUMP ve0(0xf0a0)

    Begin block 0xf0a0
    prev=[0x369], succ=[]
    =================================
    0xf0a1: STOP 

}

function getNumberOfScams()() public {
    Begin block 0xf5
    prev=[], succ=[0xfc, 0x100]
    =================================
    0xf6: vf6 = CALLVALUE 
    0xf7: vf7 = ISZERO vf6
    0xf8: vf8(0x100) = CONST 
    0xfb: JUMPI vf8(0x100), vf7

    Begin block 0xfc
    prev=[0xf5], succ=[]
    =================================
    0xfc: vfc(0x0) = CONST 
    0xff: REVERT vfc(0x0), vfc(0x0)

    Begin block 0x100
    prev=[0xf5], succ=[0xf0c1]
    =================================
    0x101: v101(0xf0c1) = CONST 
    0x104: v104(0x398) = CONST 
    0x107: v107_0 = CALLPRIVATE v104(0x398), v101(0xf0c1)

    Begin block 0xf0c1
    prev=[0x100], succ=[]
    =================================
    0xf0c2: vf0c2(0x40) = CONST 
    0xf0c4: vf0c4 = MLOAD vf0c2(0x40)
    0xf0c7: MSTORE vf0c4, v107_0
    0xf0c8: vf0c8(0x20) = CONST 
    0xf0ca: vf0ca = ADD vf0c8(0x20), vf0c4
    0xf0cb: vf0cb(0x40) = CONST 
    0xf0cd: vf0cd = MLOAD vf0cb(0x40)
    0xf0d0: vf0d0 = SUB vf0ca, vf0cd
    0xf0d2: RETURN vf0cd, vf0d0

}

