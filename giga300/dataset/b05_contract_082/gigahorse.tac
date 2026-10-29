// ---- Gigahorse recovered facts ----
// Contract: b05_contract_082
// Public functions (15):
//   allowance(address,address)  [0xdd62ed3e]
//   allowed(address,address)  [0x5c658165]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   tokenDecimal()  [0x5caed029]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (8 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (3):
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2282c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1922c: v1922c(0x2282c) = CONST 
    0x1924c: JUMPI v1922c(0x2282c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2322c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x19c2c: v19c2c(0x2322c) = CONST 
    0x19c4c: JUMPI v19c2c(0x2322c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x23c2c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1a62c: v1a62c(0x23c2c) = CONST 
    0x1a64c: JUMPI v1a62c(0x23c2c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2462c]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1b02c: v1b02c(0x2462c) = CONST 
    0x1b04c: JUMPI v1b02c(0x2462c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2502c]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1ba2c: v1ba2c(0x2502c) = CONST 
    0x1ba4c: JUMPI v1ba2c(0x2502c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x25a2c]
    =================================
    0x63: v63(0x27e235e3) = CONST 
    0x68: v68 = EQ v63(0x27e235e3), v35
    0x1c42c: v1c42c(0x25a2c) = CONST 
    0x1c44c: JUMPI v1c42c(0x25a2c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2642c]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x1ce2c: v1ce2c(0x2642c) = CONST 
    0x1ce4c: JUMPI v1ce2c(0x2642c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x26e2c]
    =================================
    0x79: v79(0x5c658165) = CONST 
    0x7e: v7e = EQ v79(0x5c658165), v35
    0x1d82c: v1d82c(0x26e2c) = CONST 
    0x1d84c: JUMPI v1d82c(0x26e2c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2782c]
    =================================
    0x84: v84(0x5caed029) = CONST 
    0x89: v89 = EQ v84(0x5caed029), v35
    0x1e22c: v1e22c(0x2782c) = CONST 
    0x1e24c: JUMPI v1e22c(0x2782c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2822c]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x1ec2c: v1ec2c(0x2822c) = CONST 
    0x1ec4c: JUMPI v1ec2c(0x2822c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x28c2c]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x1f62c: v1f62c(0x28c2c) = CONST 
    0x1f64c: JUMPI v1f62c(0x28c2c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2962c]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x2002c: v2002c(0x2962c) = CONST 
    0x2004c: JUMPI v2002c(0x2962c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2a02c]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x20a2c: v20a2c(0x2a02c) = CONST 
    0x20a4c: JUMPI v20a2c(0x2a02c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2aa2c]
    =================================
    0xbb: vbb(0xdd62ed3e) = CONST 
    0xc0: vc0 = EQ vbb(0xdd62ed3e), v35
    0x2142c: v2142c(0x2aa2c) = CONST 
    0x2144c: JUMPI v2142c(0x2aa2c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x2282c, 0x2b42c]
    =================================
    0xc6: vc6(0xf2fde38b) = CONST 
    0xcb: vcb = EQ vc6(0xf2fde38b), v35
    0x21e2c: v21e2c(0x2b42c) = CONST 
    0x21e4c: JUMPI v21e2c(0x2b42c), vcb

    Begin block 0x2282c
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x2284c: v2284c(0xd0) = CONST 
    0x2286c: CALLPRIVATE v2284c(0xd0)

    Begin block 0x2b42c
    prev=[0xc5], succ=[]
    =================================
    0x2b44c: v2b44c(0x608) = CONST 
    0x2b46c: CALLPRIVATE v2b44c(0x608)

    Begin block 0x2aa2c
    prev=[0xba], succ=[]
    =================================
    0x2aa4c: v2aa4c(0x591) = CONST 
    0x2aa6c: CALLPRIVATE v2aa4c(0x591)

    Begin block 0x2a02c
    prev=[0xaf], succ=[]
    =================================
    0x2a04c: v2a04c(0x52c) = CONST 
    0x2a06c: CALLPRIVATE v2a04c(0x52c)

    Begin block 0x2962c
    prev=[0xa4], succ=[]
    =================================
    0x2964c: v2964c(0x49c) = CONST 
    0x2966c: CALLPRIVATE v2964c(0x49c)

    Begin block 0x28c2c
    prev=[0x99], succ=[]
    =================================
    0x28c4c: v28c4c(0x445) = CONST 
    0x28c6c: CALLPRIVATE v28c4c(0x445)

    Begin block 0x2822c
    prev=[0x8e], succ=[]
    =================================
    0x2824c: v2824c(0x3ee) = CONST 
    0x2826c: CALLPRIVATE v2824c(0x3ee)

    Begin block 0x2782c
    prev=[0x83], succ=[]
    =================================
    0x2784c: v2784c(0x3c3) = CONST 
    0x2786c: CALLPRIVATE v2784c(0x3c3)

    Begin block 0x26e2c
    prev=[0x78], succ=[]
    =================================
    0x26e4c: v26e4c(0x34c) = CONST 
    0x26e6c: CALLPRIVATE v26e4c(0x34c)

    Begin block 0x2642c
    prev=[0x6d], succ=[]
    =================================
    0x2644c: v2644c(0x31b) = CONST 
    0x2646c: CALLPRIVATE v2644c(0x31b)

    Begin block 0x25a2c
    prev=[0x62], succ=[]
    =================================
    0x25a4c: v25a4c(0x2c4) = CONST 
    0x25a6c: CALLPRIVATE v25a4c(0x2c4)

    Begin block 0x2502c
    prev=[0x57], succ=[]
    =================================
    0x2504c: v2504c(0x23f) = CONST 
    0x2506c: CALLPRIVATE v2504c(0x23f)

    Begin block 0x2462c
    prev=[0x4c], succ=[]
    =================================
    0x2464c: v2464c(0x214) = CONST 
    0x2466c: CALLPRIVATE v2464c(0x214)

    Begin block 0x23c2c
    prev=[0x41], succ=[]
    =================================
    0x23c4c: v23c4c(0x1af) = CONST 
    0x23c6c: CALLPRIVATE v23c4c(0x1af)

    Begin block 0x2322c
    prev=[0xd], succ=[]
    =================================
    0x2324c: v2324c(0x11f) = CONST 
    0x2326c: CALLPRIVATE v2324c(0x11f)

}

function name()() public {
    Begin block 0x11f
    prev=[], succ=[0x127, 0x12b]
    =================================
    0x120: v120 = CALLVALUE 
    0x122: v122 = ISZERO v120
    0x123: v123(0x12b) = CONST 
    0x126: JUMPI v123(0x12b), v122

    Begin block 0x127
    prev=[0x11f], succ=[]
    =================================
    0x127: v127(0x0) = CONST 
    0x12a: REVERT v127(0x0), v127(0x0)

    Begin block 0x12b
    prev=[0x11f], succ=[0x134]
    =================================
    0x12d: v12d(0x134) = CONST 
    0x130: v130(0x64b) = CONST 
    0x133: v133_0, v133_1 = CALLPRIVATE v130(0x64b), v12d(0x134)

    Begin block 0x134
    prev=[0x12b], succ=[0x159]
    =================================
    0x135: v135(0x40) = CONST 
    0x137: v137 = MLOAD v135(0x40)
    0x13a: v13a(0x20) = CONST 
    0x13c: v13c = ADD v13a(0x20), v137
    0x13f: v13f = SUB v13c, v137
    0x141: MSTORE v137, v13f
    0x145: v145 = MLOAD v133_0
    0x147: MSTORE v13c, v145
    0x148: v148(0x20) = CONST 
    0x14a: v14a = ADD v148(0x20), v13c
    0x14e: v14e = MLOAD v133_0
    0x150: v150(0x20) = CONST 
    0x152: v152 = ADD v150(0x20), v133_0
    0x157: v157(0x0) = CONST 
    0x1dee: v1dee(0x159) = CONST 
    0x1e0e: JUMP v1dee(0x159)

    Begin block 0x159
    prev=[0x134, 0x162], succ=[0x162, 0x174]
    =================================
    0x159_0x0: v159_0 = PHI v157(0x0), v16d
    0x15c: v15c = LT v159_0, v14e
    0x15d: v15d = ISZERO v15c
    0x15e: v15e(0x174) = CONST 
    0x161: JUMPI v15e(0x174), v15d

    Begin block 0x162
    prev=[0x159], succ=[0x159]
    =================================
    0x162_0x0: v162_0 = PHI v157(0x0), v16d
    0x164: v164 = ADD v152, v162_0
    0x165: v165 = MLOAD v164
    0x168: v168 = ADD v14a, v162_0
    0x169: MSTORE v168, v165
    0x16a: v16a(0x20) = CONST 
    0x16d: v16d = ADD v162_0, v16a(0x20)
    0x170: v170(0x159) = CONST 
    0x173: JUMP v170(0x159)

    Begin block 0x174
    prev=[0x159], succ=[0x188, 0x1a1]
    =================================
    0x17d: v17d = ADD v14e, v14a
    0x17f: v17f(0x1f) = CONST 
    0x181: v181 = AND v17f(0x1f), v14e
    0x183: v183 = ISZERO v181
    0x184: v184(0x1a1) = CONST 
    0x187: JUMPI v184(0x1a1), v183

    Begin block 0x188
    prev=[0x174], succ=[0x1a1]
    =================================
    0x18a: v18a = SUB v17d, v181
    0x18c: v18c = MLOAD v18a
    0x18d: v18d(0x1) = CONST 
    0x190: v190(0x20) = CONST 
    0x192: v192 = SUB v190(0x20), v181
    0x193: v193(0x100) = CONST 
    0x196: v196 = EXP v193(0x100), v192
    0x197: v197 = SUB v196, v18d(0x1)
    0x198: v198 = NOT v197
    0x199: v199 = AND v198, v18c
    0x19b: MSTORE v18a, v199
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e = ADD v19c(0x20), v18a
    0x27ee: v27ee(0x1a1) = CONST 
    0x280e: JUMP v27ee(0x1a1)

    Begin block 0x1a1
    prev=[0x174, 0x188], succ=[]
    =================================
    0x1a1_0x1: v1a1_1 = PHI v17d, v19e
    0x1a7: v1a7(0x40) = CONST 
    0x1a9: v1a9 = MLOAD v1a7(0x40)
    0x1ac: v1ac = SUB v1a1_1, v1a9
    0x1ae: RETURN v1a9, v1ac

}

function approve(address,uint256)() public {
    Begin block 0x1af
    prev=[], succ=[0x1b7, 0x1bb]
    =================================
    0x1b0: v1b0 = CALLVALUE 
    0x1b2: v1b2 = ISZERO v1b0
    0x1b3: v1b3(0x1bb) = CONST 
    0x1b6: JUMPI v1b3(0x1bb), v1b2

    Begin block 0x1b7
    prev=[0x1af], succ=[]
    =================================
    0x1b7: v1b7(0x0) = CONST 
    0x1ba: REVERT v1b7(0x0), v1b7(0x0)

    Begin block 0x1bb
    prev=[0x1af], succ=[0x6e9]
    =================================
    0x1bd: v1bd(0x1fa) = CONST 
    0x1c0: v1c0(0x4) = CONST 
    0x1c3: v1c3 = CALLDATASIZE 
    0x1c4: v1c4 = SUB v1c3, v1c0(0x4)
    0x1c6: v1c6 = ADD v1c0(0x4), v1c4
    0x1ca: v1ca = CALLDATALOAD v1c0(0x4)
    0x1cb: v1cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e0: v1e0 = AND v1cb(0xffffffffffffffffffffffffffffffffffffffff), v1ca
    0x1e2: v1e2(0x20) = CONST 
    0x1e4: v1e4(0x24) = ADD v1e2(0x20), v1c0(0x4)
    0x1ea: v1ea = CALLDATALOAD v1e4(0x24)
    0x1ec: v1ec(0x20) = CONST 
    0x1ee: v1ee(0x44) = ADD v1ec(0x20), v1e4(0x24)
    0x1f6: v1f6(0x6e9) = CONST 
    0x1f9: JUMP v1f6(0x6e9)

    Begin block 0x6e9
    prev=[0x1bb], succ=[0x1fa]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ed: v6ed(0x3) = CONST 
    0x6ef: v6ef(0x0) = CONST 
    0x6f1: v6f1 = CALLER 
    0x6f2: v6f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x707: v707 = AND v6f2(0xffffffffffffffffffffffffffffffffffffffff), v6f1
    0x708: v708(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x71d: v71d = AND v708(0xffffffffffffffffffffffffffffffffffffffff), v707
    0x71f: MSTORE v6ef(0x0), v71d
    0x720: v720(0x20) = CONST 
    0x722: v722(0x20) = ADD v720(0x20), v6ef(0x0)
    0x725: MSTORE v722(0x20), v6ed(0x3)
    0x726: v726(0x20) = CONST 
    0x728: v728(0x40) = ADD v726(0x20), v722(0x20)
    0x729: v729(0x0) = CONST 
    0x72b: v72b = SHA3 v729(0x0), v728(0x40)
    0x72c: v72c(0x0) = CONST 
    0x72f: v72f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x744: v744 = AND v72f(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75a: v75a = AND v745(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x75c: MSTORE v72c(0x0), v75a
    0x75d: v75d(0x20) = CONST 
    0x75f: v75f(0x20) = ADD v75d(0x20), v72c(0x0)
    0x762: MSTORE v75f(0x20), v72b
    0x763: v763(0x20) = CONST 
    0x765: v765(0x40) = ADD v763(0x20), v75f(0x20)
    0x766: v766(0x0) = CONST 
    0x768: v768 = SHA3 v766(0x0), v765(0x40)
    0x76b: SSTORE v768, v1ea
    0x76e: v76e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x783: v783 = AND v76e(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x784: v784 = CALLER 
    0x785: v785(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79a: v79a = AND v785(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x79b: v79b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x7bd: v7bd(0x40) = CONST 
    0x7bf: v7bf = MLOAD v7bd(0x40)
    0x7c3: MSTORE v7bf, v1ea
    0x7c4: v7c4(0x20) = CONST 
    0x7c6: v7c6 = ADD v7c4(0x20), v7bf
    0x7ca: v7ca(0x40) = CONST 
    0x7cc: v7cc = MLOAD v7ca(0x40)
    0x7cf: v7cf = SUB v7c6, v7cc
    0x7d1: LOG3 v7cc, v7cf, v79b(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v79a, v783
    0x7d2: v7d2(0x1) = CONST 
    0x7da: JUMP v1bd(0x1fa)

    Begin block 0x1fa
    prev=[0x6e9], succ=[]
    =================================
    0x1fb: v1fb(0x40) = CONST 
    0x1fd: v1fd = MLOAD v1fb(0x40)
    0x200: v200 = ISZERO v7d2(0x1)
    0x201: v201 = ISZERO v200
    0x202: v202 = ISZERO v201
    0x203: v203 = ISZERO v202
    0x205: MSTORE v1fd, v203
    0x206: v206(0x20) = CONST 
    0x208: v208 = ADD v206(0x20), v1fd
    0x20c: v20c(0x40) = CONST 
    0x20e: v20e = MLOAD v20c(0x40)
    0x211: v211 = SUB v208, v20e
    0x213: RETURN v20e, v211

}

function totalSupply()() public {
    Begin block 0x214
    prev=[], succ=[0x21c, 0x220]
    =================================
    0x215: v215 = CALLVALUE 
    0x217: v217 = ISZERO v215
    0x218: v218(0x220) = CONST 
    0x21b: JUMPI v218(0x220), v217

    Begin block 0x21c
    prev=[0x214], succ=[]
    =================================
    0x21c: v21c(0x0) = CONST 
    0x21f: REVERT v21c(0x0), v21c(0x0)

    Begin block 0x220
    prev=[0x214], succ=[0x7db]
    =================================
    0x222: v222(0x229) = CONST 
    0x225: v225(0x7db) = CONST 
    0x228: JUMP v225(0x7db)

    Begin block 0x7db
    prev=[0x220], succ=[0x229]
    =================================
    0x7dc: v7dc(0x7) = CONST 
    0x7de: v7de = SLOAD v7dc(0x7)
    0x7e0: JUMP v222(0x229)

    Begin block 0x229
    prev=[0x7db], succ=[]
    =================================
    0x22a: v22a(0x40) = CONST 
    0x22c: v22c = MLOAD v22a(0x40)
    0x230: MSTORE v22c, v7de
    0x231: v231(0x20) = CONST 
    0x233: v233 = ADD v231(0x20), v22c
    0x237: v237(0x40) = CONST 
    0x239: v239 = MLOAD v237(0x40)
    0x23c: v23c = SUB v233, v239
    0x23e: RETURN v239, v23c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x23f
    prev=[], succ=[0x247, 0x24b]
    =================================
    0x240: v240 = CALLVALUE 
    0x242: v242 = ISZERO v240
    0x243: v243(0x24b) = CONST 
    0x246: JUMPI v243(0x24b), v242

    Begin block 0x247
    prev=[0x23f], succ=[]
    =================================
    0x247: v247(0x0) = CONST 
    0x24a: REVERT v247(0x0), v247(0x0)

    Begin block 0x24b
    prev=[0x23f], succ=[0x7e1]
    =================================
    0x24d: v24d(0x2aa) = CONST 
    0x250: v250(0x4) = CONST 
    0x253: v253 = CALLDATASIZE 
    0x254: v254 = SUB v253, v250(0x4)
    0x256: v256 = ADD v250(0x4), v254
    0x25a: v25a = CALLDATALOAD v250(0x4)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x270: v270 = AND v25b(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x272: v272(0x20) = CONST 
    0x274: v274(0x24) = ADD v272(0x20), v250(0x4)
    0x27a: v27a = CALLDATALOAD v274(0x24)
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x292: v292(0x20) = CONST 
    0x294: v294(0x44) = ADD v292(0x20), v274(0x24)
    0x29a: v29a = CALLDATALOAD v294(0x44)
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e(0x64) = ADD v29c(0x20), v294(0x44)
    0x2a6: v2a6(0x7e1) = CONST 
    0x2a9: JUMP v2a6(0x7e1)

    Begin block 0x7e1
    prev=[0x24b], succ=[0x83b, 0x83f]
    =================================
    0x7e2: v7e2(0x0) = CONST 
    0x7e4: v7e4(0x1) = CONST 
    0x7e6: v7e6(0x0) = CONST 
    0x7e9: v7e9 = SLOAD v7e4(0x1)
    0x7eb: v7eb(0x100) = CONST 
    0x7ee: v7ee(0x1) = EXP v7eb(0x100), v7e6(0x0)
    0x7f0: v7f0 = DIV v7e9, v7ee(0x1)
    0x7f1: v7f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x806: v806 = AND v7f1(0xffffffffffffffffffffffffffffffffffffffff), v7f0
    0x807: v807(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81c: v81c = AND v807(0xffffffffffffffffffffffffffffffffffffffff), v806
    0x81d: v81d = CALLER 
    0x81e: v81e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x833: v833 = AND v81e(0xffffffffffffffffffffffffffffffffffffffff), v81d
    0x834: v834 = EQ v833, v81c
    0x835: v835 = ISZERO v834
    0x836: v836 = ISZERO v835
    0x837: v837(0x83f) = CONST 
    0x83a: JUMPI v837(0x83f), v836

    Begin block 0x83b
    prev=[0x7e1], succ=[]
    =================================
    0x83b: v83b(0x0) = CONST 
    0x83e: REVERT v83b(0x0), v83b(0x0)

    Begin block 0x83f
    prev=[0x7e1], succ=[0x889, 0x88d]
    =================================
    0x841: v841(0x2) = CONST 
    0x843: v843(0x0) = CONST 
    0x846: v846(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x85b: v85b = AND v846(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v85b
    0x873: MSTORE v843(0x0), v871
    0x874: v874(0x20) = CONST 
    0x876: v876(0x20) = ADD v874(0x20), v843(0x0)
    0x879: MSTORE v876(0x20), v841(0x2)
    0x87a: v87a(0x20) = CONST 
    0x87c: v87c(0x40) = ADD v87a(0x20), v876(0x20)
    0x87d: v87d(0x0) = CONST 
    0x87f: v87f = SHA3 v87d(0x0), v87c(0x40)
    0x880: v880 = SLOAD v87f
    0x881: v881 = LT v880, v29a
    0x882: v882 = ISZERO v881
    0x883: v883 = ISZERO v882
    0x884: v884 = ISZERO v883
    0x885: v885(0x88d) = CONST 
    0x888: JUMPI v885(0x88d), v884

    Begin block 0x889
    prev=[0x83f], succ=[]
    =================================
    0x889: v889(0x0) = CONST 
    0x88c: REVERT v889(0x0), v889(0x0)

    Begin block 0x88d
    prev=[0x83f], succ=[0x2aa]
    =================================
    0x88f: v88f(0x2) = CONST 
    0x891: v891(0x0) = CONST 
    0x894: v894(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a9: v8a9 = AND v894(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x8aa: v8aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bf: v8bf = AND v8aa(0xffffffffffffffffffffffffffffffffffffffff), v8a9
    0x8c1: MSTORE v891(0x0), v8bf
    0x8c2: v8c2(0x20) = CONST 
    0x8c4: v8c4(0x20) = ADD v8c2(0x20), v891(0x0)
    0x8c7: MSTORE v8c4(0x20), v88f(0x2)
    0x8c8: v8c8(0x20) = CONST 
    0x8ca: v8ca(0x40) = ADD v8c8(0x20), v8c4(0x20)
    0x8cb: v8cb(0x0) = CONST 
    0x8cd: v8cd = SHA3 v8cb(0x0), v8ca(0x40)
    0x8ce: v8ce(0x0) = CONST 
    0x8d2: v8d2 = SLOAD v8cd
    0x8d3: v8d3 = ADD v8d2, v29a
    0x8d9: SSTORE v8cd, v8d3
    0x8dc: v8dc(0x2) = CONST 
    0x8de: v8de(0x0) = CONST 
    0x8e1: v8e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f6: v8f6 = AND v8e1(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x8f7: v8f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90c: v90c = AND v8f7(0xffffffffffffffffffffffffffffffffffffffff), v8f6
    0x90e: MSTORE v8de(0x0), v90c
    0x90f: v90f(0x20) = CONST 
    0x911: v911(0x20) = ADD v90f(0x20), v8de(0x0)
    0x914: MSTORE v911(0x20), v8dc(0x2)
    0x915: v915(0x20) = CONST 
    0x917: v917(0x40) = ADD v915(0x20), v911(0x20)
    0x918: v918(0x0) = CONST 
    0x91a: v91a = SHA3 v918(0x0), v917(0x40)
    0x91b: v91b(0x0) = CONST 
    0x91f: v91f = SLOAD v91a
    0x920: v920 = SUB v91f, v29a
    0x926: SSTORE v91a, v920
    0x929: v929(0x3) = CONST 
    0x92b: v92b(0x0) = CONST 
    0x92e: v92e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x943: v943 = AND v92e(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x944: v944(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x959: v959 = AND v944(0xffffffffffffffffffffffffffffffffffffffff), v943
    0x95b: MSTORE v92b(0x0), v959
    0x95c: v95c(0x20) = CONST 
    0x95e: v95e(0x20) = ADD v95c(0x20), v92b(0x0)
    0x961: MSTORE v95e(0x20), v929(0x3)
    0x962: v962(0x20) = CONST 
    0x964: v964(0x40) = ADD v962(0x20), v95e(0x20)
    0x965: v965(0x0) = CONST 
    0x967: v967 = SHA3 v965(0x0), v964(0x40)
    0x968: v968(0x0) = CONST 
    0x96a: v96a = CALLER 
    0x96b: v96b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x980: v980 = AND v96b(0xffffffffffffffffffffffffffffffffffffffff), v96a
    0x981: v981(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x996: v996 = AND v981(0xffffffffffffffffffffffffffffffffffffffff), v980
    0x998: MSTORE v968(0x0), v996
    0x999: v999(0x20) = CONST 
    0x99b: v99b(0x20) = ADD v999(0x20), v968(0x0)
    0x99e: MSTORE v99b(0x20), v967
    0x99f: v99f(0x20) = CONST 
    0x9a1: v9a1(0x40) = ADD v99f(0x20), v99b(0x20)
    0x9a2: v9a2(0x0) = CONST 
    0x9a4: v9a4 = SHA3 v9a2(0x0), v9a1(0x40)
    0x9a5: v9a5(0x0) = CONST 
    0x9a9: v9a9 = SLOAD v9a4
    0x9aa: v9aa = SUB v9a9, v29a
    0x9b0: SSTORE v9a4, v9aa
    0x9b3: v9b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c8: v9c8 = AND v9b3(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x9ca: v9ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9df: v9df = AND v9ca(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x9e0: v9e0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa02: va02(0x40) = CONST 
    0xa04: va04 = MLOAD va02(0x40)
    0xa08: MSTORE va04, v29a
    0xa09: va09(0x20) = CONST 
    0xa0b: va0b = ADD va09(0x20), va04
    0xa0f: va0f(0x40) = CONST 
    0xa11: va11 = MLOAD va0f(0x40)
    0xa14: va14 = SUB va0b, va11
    0xa16: LOG3 va11, va14, v9e0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v9df, v9c8
    0xa17: va17(0x1) = CONST 
    0xa20: JUMP v24d(0x2aa)

    Begin block 0x2aa
    prev=[0x88d], succ=[]
    =================================
    0x2ab: v2ab(0x40) = CONST 
    0x2ad: v2ad = MLOAD v2ab(0x40)
    0x2b0: v2b0 = ISZERO va17(0x1)
    0x2b1: v2b1 = ISZERO v2b0
    0x2b2: v2b2 = ISZERO v2b1
    0x2b3: v2b3 = ISZERO v2b2
    0x2b5: MSTORE v2ad, v2b3
    0x2b6: v2b6(0x20) = CONST 
    0x2b8: v2b8 = ADD v2b6(0x20), v2ad
    0x2bc: v2bc(0x40) = CONST 
    0x2be: v2be = MLOAD v2bc(0x40)
    0x2c1: v2c1 = SUB v2b8, v2be
    0x2c3: RETURN v2be, v2c1

}

function balances(address)() public {
    Begin block 0x2c4
    prev=[], succ=[0x2cc, 0x2d0]
    =================================
    0x2c5: v2c5 = CALLVALUE 
    0x2c7: v2c7 = ISZERO v2c5
    0x2c8: v2c8(0x2d0) = CONST 
    0x2cb: JUMPI v2c8(0x2d0), v2c7

    Begin block 0x2cc
    prev=[0x2c4], succ=[]
    =================================
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: REVERT v2cc(0x0), v2cc(0x0)

    Begin block 0x2d0
    prev=[0x2c4], succ=[0xa21]
    =================================
    0x2d2: v2d2(0x305) = CONST 
    0x2d5: v2d5(0x4) = CONST 
    0x2d8: v2d8 = CALLDATASIZE 
    0x2d9: v2d9 = SUB v2d8, v2d5(0x4)
    0x2db: v2db = ADD v2d5(0x4), v2d9
    0x2df: v2df = CALLDATALOAD v2d5(0x4)
    0x2e0: v2e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f5: v2f5 = AND v2e0(0xffffffffffffffffffffffffffffffffffffffff), v2df
    0x2f7: v2f7(0x20) = CONST 
    0x2f9: v2f9(0x24) = ADD v2f7(0x20), v2d5(0x4)
    0x301: v301(0xa21) = CONST 
    0x304: JUMP v301(0xa21)

    Begin block 0xa21
    prev=[0x2d0], succ=[0x305]
    =================================
    0xa22: va22(0x2) = CONST 
    0xa24: va24(0x20) = CONST 
    0xa26: MSTORE va24(0x20), va22(0x2)
    0xa28: va28(0x0) = CONST 
    0xa2a: MSTORE va28(0x0), v2f5
    0xa2b: va2b(0x40) = CONST 
    0xa2d: va2d(0x0) = CONST 
    0xa2f: va2f = SHA3 va2d(0x0), va2b(0x40)
    0xa30: va30(0x0) = CONST 
    0xa36: va36 = SLOAD va2f
    0xa38: JUMP v2d2(0x305)

    Begin block 0x305
    prev=[0xa21], succ=[]
    =================================
    0x306: v306(0x40) = CONST 
    0x308: v308 = MLOAD v306(0x40)
    0x30c: MSTORE v308, va36
    0x30d: v30d(0x20) = CONST 
    0x30f: v30f = ADD v30d(0x20), v308
    0x313: v313(0x40) = CONST 
    0x315: v315 = MLOAD v313(0x40)
    0x318: v318 = SUB v30f, v315
    0x31a: RETURN v315, v318

}

function decimals()() public {
    Begin block 0x31b
    prev=[], succ=[0x323, 0x327]
    =================================
    0x31c: v31c = CALLVALUE 
    0x31e: v31e = ISZERO v31c
    0x31f: v31f(0x327) = CONST 
    0x322: JUMPI v31f(0x327), v31e

    Begin block 0x323
    prev=[0x31b], succ=[]
    =================================
    0x323: v323(0x0) = CONST 
    0x326: REVERT v323(0x0), v323(0x0)

    Begin block 0x327
    prev=[0x31b], succ=[0xa39]
    =================================
    0x329: v329(0x330) = CONST 
    0x32c: v32c(0xa39) = CONST 
    0x32f: JUMP v32c(0xa39)

    Begin block 0xa39
    prev=[0x327], succ=[0x330]
    =================================
    0xa3a: va3a(0x5) = CONST 
    0xa3c: va3c(0x0) = CONST 
    0xa3f: va3f = SLOAD va3a(0x5)
    0xa41: va41(0x100) = CONST 
    0xa44: va44(0x1) = EXP va41(0x100), va3c(0x0)
    0xa46: va46 = DIV va3f, va44(0x1)
    0xa47: va47(0xff) = CONST 
    0xa49: va49 = AND va47(0xff), va46
    0xa4b: JUMP v329(0x330)

    Begin block 0x330
    prev=[0xa39], succ=[]
    =================================
    0x331: v331(0x40) = CONST 
    0x333: v333 = MLOAD v331(0x40)
    0x336: v336(0xff) = CONST 
    0x338: v338 = AND v336(0xff), va49
    0x339: v339(0xff) = CONST 
    0x33b: v33b = AND v339(0xff), v338
    0x33d: MSTORE v333, v33b
    0x33e: v33e(0x20) = CONST 
    0x340: v340 = ADD v33e(0x20), v333
    0x344: v344(0x40) = CONST 
    0x346: v346 = MLOAD v344(0x40)
    0x349: v349 = SUB v340, v346
    0x34b: RETURN v346, v349

}

function allowed(address,address)() public {
    Begin block 0x34c
    prev=[], succ=[0x354, 0x358]
    =================================
    0x34d: v34d = CALLVALUE 
    0x34f: v34f = ISZERO v34d
    0x350: v350(0x358) = CONST 
    0x353: JUMPI v350(0x358), v34f

    Begin block 0x354
    prev=[0x34c], succ=[]
    =================================
    0x354: v354(0x0) = CONST 
    0x357: REVERT v354(0x0), v354(0x0)

    Begin block 0x358
    prev=[0x34c], succ=[0xa4c]
    =================================
    0x35a: v35a(0x3ad) = CONST 
    0x35d: v35d(0x4) = CONST 
    0x360: v360 = CALLDATASIZE 
    0x361: v361 = SUB v360, v35d(0x4)
    0x363: v363 = ADD v35d(0x4), v361
    0x367: v367 = CALLDATALOAD v35d(0x4)
    0x368: v368(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37d: v37d = AND v368(0xffffffffffffffffffffffffffffffffffffffff), v367
    0x37f: v37f(0x20) = CONST 
    0x381: v381(0x24) = ADD v37f(0x20), v35d(0x4)
    0x387: v387 = CALLDATALOAD v381(0x24)
    0x388: v388(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39d: v39d = AND v388(0xffffffffffffffffffffffffffffffffffffffff), v387
    0x39f: v39f(0x20) = CONST 
    0x3a1: v3a1(0x44) = ADD v39f(0x20), v381(0x24)
    0x3a9: v3a9(0xa4c) = CONST 
    0x3ac: JUMP v3a9(0xa4c)

    Begin block 0xa4c
    prev=[0x358], succ=[0x3ad]
    =================================
    0xa4d: va4d(0x3) = CONST 
    0xa4f: va4f(0x20) = CONST 
    0xa51: MSTORE va4f(0x20), va4d(0x3)
    0xa53: va53(0x0) = CONST 
    0xa55: MSTORE va53(0x0), v37d
    0xa56: va56(0x40) = CONST 
    0xa58: va58(0x0) = CONST 
    0xa5a: va5a = SHA3 va58(0x0), va56(0x40)
    0xa5b: va5b(0x20) = CONST 
    0xa5d: MSTORE va5b(0x20), va5a
    0xa5f: va5f(0x0) = CONST 
    0xa61: MSTORE va5f(0x0), v39d
    0xa62: va62(0x40) = CONST 
    0xa64: va64(0x0) = CONST 
    0xa66: va66 = SHA3 va64(0x0), va62(0x40)
    0xa67: va67(0x0) = CONST 
    0xa6e: va6e = SLOAD va66
    0xa70: JUMP v35a(0x3ad)

    Begin block 0x3ad
    prev=[0xa4c], succ=[]
    =================================
    0x3ae: v3ae(0x40) = CONST 
    0x3b0: v3b0 = MLOAD v3ae(0x40)
    0x3b4: MSTORE v3b0, va6e
    0x3b5: v3b5(0x20) = CONST 
    0x3b7: v3b7 = ADD v3b5(0x20), v3b0
    0x3bb: v3bb(0x40) = CONST 
    0x3bd: v3bd = MLOAD v3bb(0x40)
    0x3c0: v3c0 = SUB v3b7, v3bd
    0x3c2: RETURN v3bd, v3c0

}

function tokenDecimal()() public {
    Begin block 0x3c3
    prev=[], succ=[0x3cb, 0x3cf]
    =================================
    0x3c4: v3c4 = CALLVALUE 
    0x3c6: v3c6 = ISZERO v3c4
    0x3c7: v3c7(0x3cf) = CONST 
    0x3ca: JUMPI v3c7(0x3cf), v3c6

    Begin block 0x3cb
    prev=[0x3c3], succ=[]
    =================================
    0x3cb: v3cb(0x0) = CONST 
    0x3ce: REVERT v3cb(0x0), v3cb(0x0)

    Begin block 0x3cf
    prev=[0x3c3], succ=[0xa71]
    =================================
    0x3d1: v3d1(0x3d8) = CONST 
    0x3d4: v3d4(0xa71) = CONST 
    0x3d7: JUMP v3d4(0xa71)

    Begin block 0xa71
    prev=[0x3cf], succ=[0x3d8]
    =================================
    0xa72: va72(0x8) = CONST 
    0xa74: va74 = SLOAD va72(0x8)
    0xa76: JUMP v3d1(0x3d8)

    Begin block 0x3d8
    prev=[0xa71], succ=[]
    =================================
    0x3d9: v3d9(0x40) = CONST 
    0x3db: v3db = MLOAD v3d9(0x40)
    0x3df: MSTORE v3db, va74
    0x3e0: v3e0(0x20) = CONST 
    0x3e2: v3e2 = ADD v3e0(0x20), v3db
    0x3e6: v3e6(0x40) = CONST 
    0x3e8: v3e8 = MLOAD v3e6(0x40)
    0x3eb: v3eb = SUB v3e2, v3e8
    0x3ed: RETURN v3e8, v3eb

}

function balanceOf(address)() public {
    Begin block 0x3ee
    prev=[], succ=[0x3f6, 0x3fa]
    =================================
    0x3ef: v3ef = CALLVALUE 
    0x3f1: v3f1 = ISZERO v3ef
    0x3f2: v3f2(0x3fa) = CONST 
    0x3f5: JUMPI v3f2(0x3fa), v3f1

    Begin block 0x3f6
    prev=[0x3ee], succ=[]
    =================================
    0x3f6: v3f6(0x0) = CONST 
    0x3f9: REVERT v3f6(0x0), v3f6(0x0)

    Begin block 0x3fa
    prev=[0x3ee], succ=[0xa77]
    =================================
    0x3fc: v3fc(0x42f) = CONST 
    0x3ff: v3ff(0x4) = CONST 
    0x402: v402 = CALLDATASIZE 
    0x403: v403 = SUB v402, v3ff(0x4)
    0x405: v405 = ADD v3ff(0x4), v403
    0x409: v409 = CALLDATALOAD v3ff(0x4)
    0x40a: v40a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41f: v41f = AND v40a(0xffffffffffffffffffffffffffffffffffffffff), v409
    0x421: v421(0x20) = CONST 
    0x423: v423(0x24) = ADD v421(0x20), v3ff(0x4)
    0x42b: v42b(0xa77) = CONST 
    0x42e: JUMP v42b(0xa77)

    Begin block 0xa77
    prev=[0x3fa], succ=[0x42f]
    =================================
    0xa78: va78(0x0) = CONST 
    0xa7a: va7a(0x2) = CONST 
    0xa7c: va7c(0x0) = CONST 
    0xa7f: va7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa94: va94 = AND va7f(0xffffffffffffffffffffffffffffffffffffffff), v41f
    0xa95: va95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaa: vaaa = AND va95(0xffffffffffffffffffffffffffffffffffffffff), va94
    0xaac: MSTORE va7c(0x0), vaaa
    0xaad: vaad(0x20) = CONST 
    0xaaf: vaaf(0x20) = ADD vaad(0x20), va7c(0x0)
    0xab2: MSTORE vaaf(0x20), va7a(0x2)
    0xab3: vab3(0x20) = CONST 
    0xab5: vab5(0x40) = ADD vab3(0x20), vaaf(0x20)
    0xab6: vab6(0x0) = CONST 
    0xab8: vab8 = SHA3 vab6(0x0), vab5(0x40)
    0xab9: vab9 = SLOAD vab8
    0xabf: JUMP v3fc(0x42f)

    Begin block 0x42f
    prev=[0xa77], succ=[]
    =================================
    0x430: v430(0x40) = CONST 
    0x432: v432 = MLOAD v430(0x40)
    0x436: MSTORE v432, vab9
    0x437: v437(0x20) = CONST 
    0x439: v439 = ADD v437(0x20), v432
    0x43d: v43d(0x40) = CONST 
    0x43f: v43f = MLOAD v43d(0x40)
    0x442: v442 = SUB v439, v43f
    0x444: RETURN v43f, v442

}

function owner()() public {
    Begin block 0x445
    prev=[], succ=[0x44d, 0x451]
    =================================
    0x446: v446 = CALLVALUE 
    0x448: v448 = ISZERO v446
    0x449: v449(0x451) = CONST 
    0x44c: JUMPI v449(0x451), v448

    Begin block 0x44d
    prev=[0x445], succ=[]
    =================================
    0x44d: v44d(0x0) = CONST 
    0x450: REVERT v44d(0x0), v44d(0x0)

    Begin block 0x451
    prev=[0x445], succ=[0xac0]
    =================================
    0x453: v453(0x45a) = CONST 
    0x456: v456(0xac0) = CONST 
    0x459: JUMP v456(0xac0)

    Begin block 0xac0
    prev=[0x451], succ=[0x45a]
    =================================
    0xac1: vac1(0x1) = CONST 
    0xac3: vac3(0x0) = CONST 
    0xac6: vac6 = SLOAD vac1(0x1)
    0xac8: vac8(0x100) = CONST 
    0xacb: vacb(0x1) = EXP vac8(0x100), vac3(0x0)
    0xacd: vacd = DIV vac6, vacb(0x1)
    0xace: vace(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae3: vae3 = AND vace(0xffffffffffffffffffffffffffffffffffffffff), vacd
    0xae5: JUMP v453(0x45a)

    Begin block 0x45a
    prev=[0xac0], succ=[]
    =================================
    0x45b: v45b(0x40) = CONST 
    0x45d: v45d = MLOAD v45b(0x40)
    0x460: v460(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x475: v475 = AND v460(0xffffffffffffffffffffffffffffffffffffffff), vae3
    0x476: v476(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48b: v48b = AND v476(0xffffffffffffffffffffffffffffffffffffffff), v475
    0x48d: MSTORE v45d, v48b
    0x48e: v48e(0x20) = CONST 
    0x490: v490 = ADD v48e(0x20), v45d
    0x494: v494(0x40) = CONST 
    0x496: v496 = MLOAD v494(0x40)
    0x499: v499 = SUB v490, v496
    0x49b: RETURN v496, v499

}

function symbol()() public {
    Begin block 0x49c
    prev=[], succ=[0x4a4, 0x4a8]
    =================================
    0x49d: v49d = CALLVALUE 
    0x49f: v49f = ISZERO v49d
    0x4a0: v4a0(0x4a8) = CONST 
    0x4a3: JUMPI v4a0(0x4a8), v49f

    Begin block 0x4a4
    prev=[0x49c], succ=[]
    =================================
    0x4a4: v4a4(0x0) = CONST 
    0x4a7: REVERT v4a4(0x0), v4a4(0x0)

    Begin block 0x4a8
    prev=[0x49c], succ=[0x4b1]
    =================================
    0x4aa: v4aa(0x4b1) = CONST 
    0x4ad: v4ad(0xae6) = CONST 
    0x4b0: v4b0_0, v4b0_1 = CALLPRIVATE v4ad(0xae6), v4aa(0x4b1)

    Begin block 0x4b1
    prev=[0x4a8], succ=[0x4d6]
    =================================
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b7: v4b7(0x20) = CONST 
    0x4b9: v4b9 = ADD v4b7(0x20), v4b4
    0x4bc: v4bc = SUB v4b9, v4b4
    0x4be: MSTORE v4b4, v4bc
    0x4c2: v4c2 = MLOAD v4b0_0
    0x4c4: MSTORE v4b9, v4c2
    0x4c5: v4c5(0x20) = CONST 
    0x4c7: v4c7 = ADD v4c5(0x20), v4b9
    0x4cb: v4cb = MLOAD v4b0_0
    0x4cd: v4cd(0x20) = CONST 
    0x4cf: v4cf = ADD v4cd(0x20), v4b0_0
    0x4d4: v4d4(0x0) = CONST 
    0x31ee: v31ee(0x4d6) = CONST 
    0x320e: JUMP v31ee(0x4d6)

    Begin block 0x4d6
    prev=[0x4b1, 0x4df], succ=[0x4df, 0x4f1]
    =================================
    0x4d6_0x0: v4d6_0 = PHI v4d4(0x0), v4ea
    0x4d9: v4d9 = LT v4d6_0, v4cb
    0x4da: v4da = ISZERO v4d9
    0x4db: v4db(0x4f1) = CONST 
    0x4de: JUMPI v4db(0x4f1), v4da

    Begin block 0x4df
    prev=[0x4d6], succ=[0x4d6]
    =================================
    0x4df_0x0: v4df_0 = PHI v4d4(0x0), v4ea
    0x4e1: v4e1 = ADD v4cf, v4df_0
    0x4e2: v4e2 = MLOAD v4e1
    0x4e5: v4e5 = ADD v4c7, v4df_0
    0x4e6: MSTORE v4e5, v4e2
    0x4e7: v4e7(0x20) = CONST 
    0x4ea: v4ea = ADD v4df_0, v4e7(0x20)
    0x4ed: v4ed(0x4d6) = CONST 
    0x4f0: JUMP v4ed(0x4d6)

    Begin block 0x4f1
    prev=[0x4d6], succ=[0x505, 0x51e]
    =================================
    0x4fa: v4fa = ADD v4cb, v4c7
    0x4fc: v4fc(0x1f) = CONST 
    0x4fe: v4fe = AND v4fc(0x1f), v4cb
    0x500: v500 = ISZERO v4fe
    0x501: v501(0x51e) = CONST 
    0x504: JUMPI v501(0x51e), v500

    Begin block 0x505
    prev=[0x4f1], succ=[0x51e]
    =================================
    0x507: v507 = SUB v4fa, v4fe
    0x509: v509 = MLOAD v507
    0x50a: v50a(0x1) = CONST 
    0x50d: v50d(0x20) = CONST 
    0x50f: v50f = SUB v50d(0x20), v4fe
    0x510: v510(0x100) = CONST 
    0x513: v513 = EXP v510(0x100), v50f
    0x514: v514 = SUB v513, v50a(0x1)
    0x515: v515 = NOT v514
    0x516: v516 = AND v515, v509
    0x518: MSTORE v507, v516
    0x519: v519(0x20) = CONST 
    0x51b: v51b = ADD v519(0x20), v507
    0x3bee: v3bee(0x51e) = CONST 
    0x3c0e: JUMP v3bee(0x51e)

    Begin block 0x51e
    prev=[0x4f1, 0x505], succ=[]
    =================================
    0x51e_0x1: v51e_1 = PHI v4fa, v51b
    0x524: v524(0x40) = CONST 
    0x526: v526 = MLOAD v524(0x40)
    0x529: v529 = SUB v51e_1, v526
    0x52b: RETURN v526, v529

}

function transfer(address,uint256)() public {
    Begin block 0x52c
    prev=[], succ=[0x534, 0x538]
    =================================
    0x52d: v52d = CALLVALUE 
    0x52f: v52f = ISZERO v52d
    0x530: v530(0x538) = CONST 
    0x533: JUMPI v530(0x538), v52f

    Begin block 0x534
    prev=[0x52c], succ=[]
    =================================
    0x534: v534(0x0) = CONST 
    0x537: REVERT v534(0x0), v534(0x0)

    Begin block 0x538
    prev=[0x52c], succ=[0xb84]
    =================================
    0x53a: v53a(0x577) = CONST 
    0x53d: v53d(0x4) = CONST 
    0x540: v540 = CALLDATASIZE 
    0x541: v541 = SUB v540, v53d(0x4)
    0x543: v543 = ADD v53d(0x4), v541
    0x547: v547 = CALLDATALOAD v53d(0x4)
    0x548: v548(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55d: v55d = AND v548(0xffffffffffffffffffffffffffffffffffffffff), v547
    0x55f: v55f(0x20) = CONST 
    0x561: v561(0x24) = ADD v55f(0x20), v53d(0x4)
    0x567: v567 = CALLDATALOAD v561(0x24)
    0x569: v569(0x20) = CONST 
    0x56b: v56b(0x44) = ADD v569(0x20), v561(0x24)
    0x573: v573(0xb84) = CONST 
    0x576: JUMP v573(0xb84)

    Begin block 0xb84
    prev=[0x538], succ=[0xbd0, 0xbd4]
    =================================
    0xb85: vb85(0x0) = CONST 
    0xb88: vb88(0x2) = CONST 
    0xb8a: vb8a(0x0) = CONST 
    0xb8c: vb8c = CALLER 
    0xb8d: vb8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba2: vba2 = AND vb8d(0xffffffffffffffffffffffffffffffffffffffff), vb8c
    0xba3: vba3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb8: vbb8 = AND vba3(0xffffffffffffffffffffffffffffffffffffffff), vba2
    0xbba: MSTORE vb8a(0x0), vbb8
    0xbbb: vbbb(0x20) = CONST 
    0xbbd: vbbd(0x20) = ADD vbbb(0x20), vb8a(0x0)
    0xbc0: MSTORE vbbd(0x20), vb88(0x2)
    0xbc1: vbc1(0x20) = CONST 
    0xbc3: vbc3(0x40) = ADD vbc1(0x20), vbbd(0x20)
    0xbc4: vbc4(0x0) = CONST 
    0xbc6: vbc6 = SHA3 vbc4(0x0), vbc3(0x40)
    0xbc7: vbc7 = SLOAD vbc6
    0xbc8: vbc8 = LT vbc7, v567
    0xbc9: vbc9 = ISZERO vbc8
    0xbca: vbca = ISZERO vbc9
    0xbcb: vbcb = ISZERO vbca
    0xbcc: vbcc(0xbd4) = CONST 
    0xbcf: JUMPI vbcc(0xbd4), vbcb

    Begin block 0xbd0
    prev=[0xb84], succ=[]
    =================================
    0xbd0: vbd0(0x0) = CONST 
    0xbd3: REVERT vbd0(0x0), vbd0(0x0)

    Begin block 0xbd4
    prev=[0xb84], succ=[0x577]
    =================================
    0xbd6: vbd6(0x2) = CONST 
    0xbd8: vbd8(0x0) = CONST 
    0xbda: vbda = CALLER 
    0xbdb: vbdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf0: vbf0 = AND vbdb(0xffffffffffffffffffffffffffffffffffffffff), vbda
    0xbf1: vbf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc06: vc06 = AND vbf1(0xffffffffffffffffffffffffffffffffffffffff), vbf0
    0xc08: MSTORE vbd8(0x0), vc06
    0xc09: vc09(0x20) = CONST 
    0xc0b: vc0b(0x20) = ADD vc09(0x20), vbd8(0x0)
    0xc0e: MSTORE vc0b(0x20), vbd6(0x2)
    0xc0f: vc0f(0x20) = CONST 
    0xc11: vc11(0x40) = ADD vc0f(0x20), vc0b(0x20)
    0xc12: vc12(0x0) = CONST 
    0xc14: vc14 = SHA3 vc12(0x0), vc11(0x40)
    0xc15: vc15(0x0) = CONST 
    0xc19: vc19 = SLOAD vc14
    0xc1a: vc1a = SUB vc19, v567
    0xc20: SSTORE vc14, vc1a
    0xc23: vc23(0x2) = CONST 
    0xc25: vc25(0x0) = CONST 
    0xc28: vc28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3d: vc3d = AND vc28(0xffffffffffffffffffffffffffffffffffffffff), v55d
    0xc3e: vc3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc53: vc53 = AND vc3e(0xffffffffffffffffffffffffffffffffffffffff), vc3d
    0xc55: MSTORE vc25(0x0), vc53
    0xc56: vc56(0x20) = CONST 
    0xc58: vc58(0x20) = ADD vc56(0x20), vc25(0x0)
    0xc5b: MSTORE vc58(0x20), vc23(0x2)
    0xc5c: vc5c(0x20) = CONST 
    0xc5e: vc5e(0x40) = ADD vc5c(0x20), vc58(0x20)
    0xc5f: vc5f(0x0) = CONST 
    0xc61: vc61 = SHA3 vc5f(0x0), vc5e(0x40)
    0xc62: vc62(0x0) = CONST 
    0xc66: vc66 = SLOAD vc61
    0xc67: vc67 = ADD vc66, v567
    0xc6d: SSTORE vc61, vc67
    0xc70: vc70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc85: vc85 = AND vc70(0xffffffffffffffffffffffffffffffffffffffff), v55d
    0xc86: vc86 = CALLER 
    0xc87: vc87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9c: vc9c = AND vc87(0xffffffffffffffffffffffffffffffffffffffff), vc86
    0xc9d: vc9d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xcbf: vcbf(0x40) = CONST 
    0xcc1: vcc1 = MLOAD vcbf(0x40)
    0xcc5: MSTORE vcc1, v567
    0xcc6: vcc6(0x20) = CONST 
    0xcc8: vcc8 = ADD vcc6(0x20), vcc1
    0xccc: vccc(0x40) = CONST 
    0xcce: vcce = MLOAD vccc(0x40)
    0xcd1: vcd1 = SUB vcc8, vcce
    0xcd3: LOG3 vcce, vcd1, vc9d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc9c, vc85
    0xcd4: vcd4(0x1) = CONST 
    0xcdc: JUMP v53a(0x577)

    Begin block 0x577
    prev=[0xbd4], succ=[]
    =================================
    0x578: v578(0x40) = CONST 
    0x57a: v57a = MLOAD v578(0x40)
    0x57d: v57d = ISZERO vcd4(0x1)
    0x57e: v57e = ISZERO v57d
    0x57f: v57f = ISZERO v57e
    0x580: v580 = ISZERO v57f
    0x582: MSTORE v57a, v580
    0x583: v583(0x20) = CONST 
    0x585: v585 = ADD v583(0x20), v57a
    0x589: v589(0x40) = CONST 
    0x58b: v58b = MLOAD v589(0x40)
    0x58e: v58e = SUB v585, v58b
    0x590: RETURN v58b, v58e

}

function allowance(address,address)() public {
    Begin block 0x591
    prev=[], succ=[0x599, 0x59d]
    =================================
    0x592: v592 = CALLVALUE 
    0x594: v594 = ISZERO v592
    0x595: v595(0x59d) = CONST 
    0x598: JUMPI v595(0x59d), v594

    Begin block 0x599
    prev=[0x591], succ=[]
    =================================
    0x599: v599(0x0) = CONST 
    0x59c: REVERT v599(0x0), v599(0x0)

    Begin block 0x59d
    prev=[0x591], succ=[0xcdd]
    =================================
    0x59f: v59f(0x5f2) = CONST 
    0x5a2: v5a2(0x4) = CONST 
    0x5a5: v5a5 = CALLDATASIZE 
    0x5a6: v5a6 = SUB v5a5, v5a2(0x4)
    0x5a8: v5a8 = ADD v5a2(0x4), v5a6
    0x5ac: v5ac = CALLDATALOAD v5a2(0x4)
    0x5ad: v5ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c2: v5c2 = AND v5ad(0xffffffffffffffffffffffffffffffffffffffff), v5ac
    0x5c4: v5c4(0x20) = CONST 
    0x5c6: v5c6(0x24) = ADD v5c4(0x20), v5a2(0x4)
    0x5cc: v5cc = CALLDATALOAD v5c6(0x24)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e2: v5e2 = AND v5cd(0xffffffffffffffffffffffffffffffffffffffff), v5cc
    0x5e4: v5e4(0x20) = CONST 
    0x5e6: v5e6(0x44) = ADD v5e4(0x20), v5c6(0x24)
    0x5ee: v5ee(0xcdd) = CONST 
    0x5f1: JUMP v5ee(0xcdd)

    Begin block 0xcdd
    prev=[0x59d], succ=[0x5f2]
    =================================
    0xcde: vcde(0x0) = CONST 
    0xce0: vce0(0x3) = CONST 
    0xce2: vce2(0x0) = CONST 
    0xce5: vce5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfa: vcfa = AND vce5(0xffffffffffffffffffffffffffffffffffffffff), v5c2
    0xcfb: vcfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd10: vd10 = AND vcfb(0xffffffffffffffffffffffffffffffffffffffff), vcfa
    0xd12: MSTORE vce2(0x0), vd10
    0xd13: vd13(0x20) = CONST 
    0xd15: vd15(0x20) = ADD vd13(0x20), vce2(0x0)
    0xd18: MSTORE vd15(0x20), vce0(0x3)
    0xd19: vd19(0x20) = CONST 
    0xd1b: vd1b(0x40) = ADD vd19(0x20), vd15(0x20)
    0xd1c: vd1c(0x0) = CONST 
    0xd1e: vd1e = SHA3 vd1c(0x0), vd1b(0x40)
    0xd1f: vd1f(0x0) = CONST 
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), v5e2
    0xd38: vd38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4d: vd4d = AND vd38(0xffffffffffffffffffffffffffffffffffffffff), vd37
    0xd4f: MSTORE vd1f(0x0), vd4d
    0xd50: vd50(0x20) = CONST 
    0xd52: vd52(0x20) = ADD vd50(0x20), vd1f(0x0)
    0xd55: MSTORE vd52(0x20), vd1e
    0xd56: vd56(0x20) = CONST 
    0xd58: vd58(0x40) = ADD vd56(0x20), vd52(0x20)
    0xd59: vd59(0x0) = CONST 
    0xd5b: vd5b = SHA3 vd59(0x0), vd58(0x40)
    0xd5c: vd5c = SLOAD vd5b
    0xd63: JUMP v59f(0x5f2)

    Begin block 0x5f2
    prev=[0xcdd], succ=[]
    =================================
    0x5f3: v5f3(0x40) = CONST 
    0x5f5: v5f5 = MLOAD v5f3(0x40)
    0x5f9: MSTORE v5f5, vd5c
    0x5fa: v5fa(0x20) = CONST 
    0x5fc: v5fc = ADD v5fa(0x20), v5f5
    0x600: v600(0x40) = CONST 
    0x602: v602 = MLOAD v600(0x40)
    0x605: v605 = SUB v5fc, v602
    0x607: RETURN v602, v605

}

function transferOwnership(address)() public {
    Begin block 0x608
    prev=[], succ=[0x610, 0x614]
    =================================
    0x609: v609 = CALLVALUE 
    0x60b: v60b = ISZERO v609
    0x60c: v60c(0x614) = CONST 
    0x60f: JUMPI v60c(0x614), v60b

    Begin block 0x610
    prev=[0x608], succ=[]
    =================================
    0x610: v610(0x0) = CONST 
    0x613: REVERT v610(0x0), v610(0x0)

    Begin block 0x614
    prev=[0x608], succ=[0xd64]
    =================================
    0x616: v616(0x649) = CONST 
    0x619: v619(0x4) = CONST 
    0x61c: v61c = CALLDATASIZE 
    0x61d: v61d = SUB v61c, v619(0x4)
    0x61f: v61f = ADD v619(0x4), v61d
    0x623: v623 = CALLDATALOAD v619(0x4)
    0x624: v624(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x639: v639 = AND v624(0xffffffffffffffffffffffffffffffffffffffff), v623
    0x63b: v63b(0x20) = CONST 
    0x63d: v63d(0x24) = ADD v63b(0x20), v619(0x4)
    0x645: v645(0xd64) = CONST 
    0x648: JUMP v645(0xd64)

    Begin block 0xd64
    prev=[0x614], succ=[0xdbc, 0xdc0]
    =================================
    0xd65: vd65(0x1) = CONST 
    0xd67: vd67(0x0) = CONST 
    0xd6a: vd6a = SLOAD vd65(0x1)
    0xd6c: vd6c(0x100) = CONST 
    0xd6f: vd6f(0x1) = EXP vd6c(0x100), vd67(0x0)
    0xd71: vd71 = DIV vd6a, vd6f(0x1)
    0xd72: vd72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd87: vd87 = AND vd72(0xffffffffffffffffffffffffffffffffffffffff), vd71
    0xd88: vd88(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9d: vd9d = AND vd88(0xffffffffffffffffffffffffffffffffffffffff), vd87
    0xd9e: vd9e = CALLER 
    0xd9f: vd9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb4: vdb4 = AND vd9f(0xffffffffffffffffffffffffffffffffffffffff), vd9e
    0xdb5: vdb5 = EQ vdb4, vd9d
    0xdb6: vdb6 = ISZERO vdb5
    0xdb7: vdb7 = ISZERO vdb6
    0xdb8: vdb8(0xdc0) = CONST 
    0xdbb: JUMPI vdb8(0xdc0), vdb7

    Begin block 0xdbc
    prev=[0xd64], succ=[]
    =================================
    0xdbc: vdbc(0x0) = CONST 
    0xdbf: REVERT vdbc(0x0), vdbc(0x0)

    Begin block 0xdc0
    prev=[0xd64], succ=[0xdf8, 0xdfc]
    =================================
    0xdc1: vdc1(0x0) = CONST 
    0xdc3: vdc3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd8: vdd8(0x0) = AND vdc3(0xffffffffffffffffffffffffffffffffffffffff), vdc1(0x0)
    0xdda: vdda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdef: vdef = AND vdda(0xffffffffffffffffffffffffffffffffffffffff), v639
    0xdf0: vdf0 = EQ vdef, vdd8(0x0)
    0xdf1: vdf1 = ISZERO vdf0
    0xdf2: vdf2 = ISZERO vdf1
    0xdf3: vdf3 = ISZERO vdf2
    0xdf4: vdf4(0xdfc) = CONST 
    0xdf7: JUMPI vdf4(0xdfc), vdf3

    Begin block 0xdf8
    prev=[0xdc0], succ=[]
    =================================
    0xdf8: vdf8(0x0) = CONST 
    0xdfb: REVERT vdf8(0x0), vdf8(0x0)

    Begin block 0xdfc
    prev=[0xdc0], succ=[0x649]
    =================================
    0xdfe: vdfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe13: ve13 = AND vdfe(0xffffffffffffffffffffffffffffffffffffffff), v639
    0xe14: ve14(0x1) = CONST 
    0xe16: ve16(0x0) = CONST 
    0xe19: ve19 = SLOAD ve14(0x1)
    0xe1b: ve1b(0x100) = CONST 
    0xe1e: ve1e(0x1) = EXP ve1b(0x100), ve16(0x0)
    0xe20: ve20 = DIV ve19, ve1e(0x1)
    0xe21: ve21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe36: ve36 = AND ve21(0xffffffffffffffffffffffffffffffffffffffff), ve20
    0xe37: ve37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4c: ve4c = AND ve37(0xffffffffffffffffffffffffffffffffffffffff), ve36
    0xe4d: ve4d(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xe6e: ve6e(0x40) = CONST 
    0xe70: ve70 = MLOAD ve6e(0x40)
    0xe71: ve71(0x40) = CONST 
    0xe73: ve73 = MLOAD ve71(0x40)
    0xe76: ve76 = SUB ve70, ve73
    0xe78: LOG3 ve73, ve76, ve4d(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), ve4c, ve13
    0xe7a: ve7a(0x1) = CONST 
    0xe7c: ve7c(0x0) = CONST 
    0xe7e: ve7e(0x100) = CONST 
    0xe81: ve81(0x1) = EXP ve7e(0x100), ve7c(0x0)
    0xe83: ve83 = SLOAD ve7a(0x1)
    0xe85: ve85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9a: ve9a(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve85(0xffffffffffffffffffffffffffffffffffffffff), ve81(0x1)
    0xe9b: ve9b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve9a(0xffffffffffffffffffffffffffffffffffffffff)
    0xe9c: ve9c = AND ve9b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve83
    0xe9f: ve9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb4: veb4 = AND ve9f(0xffffffffffffffffffffffffffffffffffffffff), v639
    0xeb5: veb5 = MUL veb4, ve81(0x1)
    0xeb6: veb6 = OR veb5, ve9c
    0xeb8: SSTORE ve7a(0x1), veb6
    0xebb: JUMP v616(0x649)

    Begin block 0x649
    prev=[0xdfc], succ=[]
    =================================
    0x64a: STOP 

}

function 0x64b(v64barg0) private {
    Begin block 0x64b
    prev=[], succ=[0x69b, 0xc83c]
    =================================
    0x64c: v64c(0x4) = CONST 
    0x64f: v64f = SLOAD v64c(0x4)
    0x650: v650(0x1) = CONST 
    0x653: v653(0x1) = CONST 
    0x655: v655 = AND v653(0x1), v64f
    0x656: v656 = ISZERO v655
    0x657: v657(0x100) = CONST 
    0x65a: v65a = MUL v657(0x100), v656
    0x65b: v65b = SUB v65a, v650(0x1)
    0x65c: v65c = AND v65b, v64f
    0x65d: v65d(0x2) = CONST 
    0x660: v660 = DIV v65c, v65d(0x2)
    0x662: v662(0x1f) = CONST 
    0x664: v664 = ADD v662(0x1f), v660
    0x665: v665(0x20) = CONST 
    0x669: v669 = DIV v664, v665(0x20)
    0x66a: v66a = MUL v669, v665(0x20)
    0x66b: v66b(0x20) = CONST 
    0x66d: v66d = ADD v66b(0x20), v66a
    0x66e: v66e(0x40) = CONST 
    0x670: v670 = MLOAD v66e(0x40)
    0x673: v673 = ADD v670, v66d
    0x674: v674(0x40) = CONST 
    0x676: MSTORE v674(0x40), v673
    0x67d: MSTORE v670, v660
    0x67e: v67e(0x20) = CONST 
    0x680: v680 = ADD v67e(0x20), v670
    0x683: v683 = SLOAD v64c(0x4)
    0x684: v684(0x1) = CONST 
    0x687: v687(0x1) = CONST 
    0x689: v689 = AND v687(0x1), v683
    0x68a: v68a = ISZERO v689
    0x68b: v68b(0x100) = CONST 
    0x68e: v68e = MUL v68b(0x100), v68a
    0x68f: v68f = SUB v68e, v684(0x1)
    0x690: v690 = AND v68f, v683
    0x691: v691(0x2) = CONST 
    0x694: v694 = DIV v690, v691(0x2)
    0x696: v696 = ISZERO v694
    0x697: v697(0xc83c) = CONST 
    0x69a: JUMPI v697(0xc83c), v696

    Begin block 0x69b
    prev=[0x64b], succ=[0x6a3, 0x6b6]
    =================================
    0x69c: v69c(0x1f) = CONST 
    0x69e: v69e = LT v69c(0x1f), v694
    0x69f: v69f(0x6b6) = CONST 
    0x6a2: JUMPI v69f(0x6b6), v69e

    Begin block 0x6a3
    prev=[0x69b], succ=[0xc863]
    =================================
    0x6a3: v6a3(0x100) = CONST 
    0x6a8: v6a8 = SLOAD v64c(0x4)
    0x6a9: v6a9 = DIV v6a8, v6a3(0x100)
    0x6aa: v6aa = MUL v6a9, v6a3(0x100)
    0x6ac: MSTORE v680, v6aa
    0x6ae: v6ae(0x20) = CONST 
    0x6b0: v6b0 = ADD v6ae(0x20), v680
    0x6b2: v6b2(0xc863) = CONST 
    0x6b5: JUMP v6b2(0xc863)

    Begin block 0xc863
    prev=[0x6a3], succ=[]
    =================================
    0xc86a: RETURNPRIVATE v64barg0, v670, v64barg0

    Begin block 0x6b6
    prev=[0x69b], succ=[0x6c4]
    =================================
    0x6b8: v6b8 = ADD v680, v694
    0x6bb: v6bb(0x0) = CONST 
    0x6bd: MSTORE v6bb(0x0), v64c(0x4)
    0x6be: v6be(0x20) = CONST 
    0x6c0: v6c0(0x0) = CONST 
    0x6c2: v6c2 = SHA3 v6c0(0x0), v6be(0x20)
    0x45ee: v45ee(0x6c4) = CONST 
    0x460e: JUMP v45ee(0x6c4)

    Begin block 0x6c4
    prev=[0x6b6, 0x6c4], succ=[0x6c4, 0x6d8]
    =================================
    0x6c4_0x0: v6c4_0 = PHI v680, v6d0
    0x6c4_0x1: v6c4_1 = PHI v6c2, v6cc
    0x6c6: v6c6 = SLOAD v6c4_1
    0x6c8: MSTORE v6c4_0, v6c6
    0x6ca: v6ca(0x1) = CONST 
    0x6cc: v6cc = ADD v6ca(0x1), v6c4_1
    0x6ce: v6ce(0x20) = CONST 
    0x6d0: v6d0 = ADD v6ce(0x20), v6c4_0
    0x6d3: v6d3 = GT v6b8, v6d0
    0x6d4: v6d4(0x6c4) = CONST 
    0x6d7: JUMPI v6d4(0x6c4), v6d3

    Begin block 0x6d8
    prev=[0x6c4], succ=[0xc8d8]
    =================================
    0x6da: v6da = SUB v6d0, v6b8
    0x6db: v6db(0x1f) = CONST 
    0x6dd: v6dd = AND v6db(0x1f), v6da
    0x6df: v6df = ADD v6b8, v6dd
    0x4fee: v4fee(0xc8d8) = CONST 
    0x500e: JUMP v4fee(0xc8d8)

    Begin block 0xc8d8
    prev=[0x6d8], succ=[]
    =================================
    0xc8df: RETURNPRIVATE v64barg0, v670, v64barg0

    Begin block 0xc83c
    prev=[0x64b], succ=[]
    =================================
    0xc843: RETURNPRIVATE v64barg0, v670, v64barg0

}

function 0xae6(vae6arg0) private {
    Begin block 0xae6
    prev=[], succ=[0xb36, 0xc88a]
    =================================
    0xae7: vae7(0x6) = CONST 
    0xaea: vaea = SLOAD vae7(0x6)
    0xaeb: vaeb(0x1) = CONST 
    0xaee: vaee(0x1) = CONST 
    0xaf0: vaf0 = AND vaee(0x1), vaea
    0xaf1: vaf1 = ISZERO vaf0
    0xaf2: vaf2(0x100) = CONST 
    0xaf5: vaf5 = MUL vaf2(0x100), vaf1
    0xaf6: vaf6 = SUB vaf5, vaeb(0x1)
    0xaf7: vaf7 = AND vaf6, vaea
    0xaf8: vaf8(0x2) = CONST 
    0xafb: vafb = DIV vaf7, vaf8(0x2)
    0xafd: vafd(0x1f) = CONST 
    0xaff: vaff = ADD vafd(0x1f), vafb
    0xb00: vb00(0x20) = CONST 
    0xb04: vb04 = DIV vaff, vb00(0x20)
    0xb05: vb05 = MUL vb04, vb00(0x20)
    0xb06: vb06(0x20) = CONST 
    0xb08: vb08 = ADD vb06(0x20), vb05
    0xb09: vb09(0x40) = CONST 
    0xb0b: vb0b = MLOAD vb09(0x40)
    0xb0e: vb0e = ADD vb0b, vb08
    0xb0f: vb0f(0x40) = CONST 
    0xb11: MSTORE vb0f(0x40), vb0e
    0xb18: MSTORE vb0b, vafb
    0xb19: vb19(0x20) = CONST 
    0xb1b: vb1b = ADD vb19(0x20), vb0b
    0xb1e: vb1e = SLOAD vae7(0x6)
    0xb1f: vb1f(0x1) = CONST 
    0xb22: vb22(0x1) = CONST 
    0xb24: vb24 = AND vb22(0x1), vb1e
    0xb25: vb25 = ISZERO vb24
    0xb26: vb26(0x100) = CONST 
    0xb29: vb29 = MUL vb26(0x100), vb25
    0xb2a: vb2a = SUB vb29, vb1f(0x1)
    0xb2b: vb2b = AND vb2a, vb1e
    0xb2c: vb2c(0x2) = CONST 
    0xb2f: vb2f = DIV vb2b, vb2c(0x2)
    0xb31: vb31 = ISZERO vb2f
    0xb32: vb32(0xc88a) = CONST 
    0xb35: JUMPI vb32(0xc88a), vb31

    Begin block 0xb36
    prev=[0xae6], succ=[0xb3e, 0xb51]
    =================================
    0xb37: vb37(0x1f) = CONST 
    0xb39: vb39 = LT vb37(0x1f), vb2f
    0xb3a: vb3a(0xb51) = CONST 
    0xb3d: JUMPI vb3a(0xb51), vb39

    Begin block 0xb3e
    prev=[0xb36], succ=[0xc8b1]
    =================================
    0xb3e: vb3e(0x100) = CONST 
    0xb43: vb43 = SLOAD vae7(0x6)
    0xb44: vb44 = DIV vb43, vb3e(0x100)
    0xb45: vb45 = MUL vb44, vb3e(0x100)
    0xb47: MSTORE vb1b, vb45
    0xb49: vb49(0x20) = CONST 
    0xb4b: vb4b = ADD vb49(0x20), vb1b
    0xb4d: vb4d(0xc8b1) = CONST 
    0xb50: JUMP vb4d(0xc8b1)

    Begin block 0xc8b1
    prev=[0xb3e], succ=[]
    =================================
    0xc8b8: RETURNPRIVATE vae6arg0, vb0b, vae6arg0

    Begin block 0xb51
    prev=[0xb36], succ=[0xb5f]
    =================================
    0xb53: vb53 = ADD vb1b, vb2f
    0xb56: vb56(0x0) = CONST 
    0xb58: MSTORE vb56(0x0), vae7(0x6)
    0xb59: vb59(0x20) = CONST 
    0xb5b: vb5b(0x0) = CONST 
    0xb5d: vb5d = SHA3 vb5b(0x0), vb59(0x20)
    0x59ee: v59ee(0xb5f) = CONST 
    0x5a0e: JUMP v59ee(0xb5f)

    Begin block 0xb5f
    prev=[0xb51, 0xb5f], succ=[0xb5f, 0xb73]
    =================================
    0xb5f_0x0: vb5f_0 = PHI vb1b, vb6b
    0xb5f_0x1: vb5f_1 = PHI vb5d, vb67
    0xb61: vb61 = SLOAD vb5f_1
    0xb63: MSTORE vb5f_0, vb61
    0xb65: vb65(0x1) = CONST 
    0xb67: vb67 = ADD vb65(0x1), vb5f_1
    0xb69: vb69(0x20) = CONST 
    0xb6b: vb6b = ADD vb69(0x20), vb5f_0
    0xb6e: vb6e = GT vb53, vb6b
    0xb6f: vb6f(0xb5f) = CONST 
    0xb72: JUMPI vb6f(0xb5f), vb6e

    Begin block 0xb73
    prev=[0xb5f], succ=[0xc8ff]
    =================================
    0xb75: vb75 = SUB vb6b, vb53
    0xb76: vb76(0x1f) = CONST 
    0xb78: vb78 = AND vb76(0x1f), vb75
    0xb7a: vb7a = ADD vb53, vb78
    0x63ee: v63ee(0xc8ff) = CONST 
    0x640e: JUMP v63ee(0xc8ff)

    Begin block 0xc8ff
    prev=[0xb73], succ=[]
    =================================
    0xc906: RETURNPRIVATE vae6arg0, vb0b, vae6arg0

    Begin block 0xc88a
    prev=[0xae6], succ=[]
    =================================
    0xc891: RETURNPRIVATE vae6arg0, vb0b, vae6arg0

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[]
    =================================
    0xd1: vd1 = CALLVALUE 
    0xd2: vd2(0x2) = CONST 
    0xd4: vd4(0x0) = CONST 
    0xd6: vd6 = CALLER 
    0xd7: vd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec: vec = AND vd7(0xffffffffffffffffffffffffffffffffffffffff), vd6
    0xed: ved(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102: v102 = AND ved(0xffffffffffffffffffffffffffffffffffffffff), vec
    0x104: MSTORE vd4(0x0), v102
    0x105: v105(0x20) = CONST 
    0x107: v107(0x20) = ADD v105(0x20), vd4(0x0)
    0x10a: MSTORE v107(0x20), vd2(0x2)
    0x10b: v10b(0x20) = CONST 
    0x10d: v10d(0x40) = ADD v10b(0x20), v107(0x20)
    0x10e: v10e(0x0) = CONST 
    0x110: v110 = SHA3 v10e(0x0), v10d(0x40)
    0x111: v111(0x0) = CONST 
    0x115: v115 = SLOAD v110
    0x116: v116 = ADD v115, vd1
    0x11c: SSTORE v110, v116
    0x11e: STOP 

}

