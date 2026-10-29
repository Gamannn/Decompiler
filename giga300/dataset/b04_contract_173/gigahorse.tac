// ---- Gigahorse recovered facts ----
// Contract: b04_contract_173
// Public functions (9):
//   ClaimBlessings()  [0x6418f643]
//   ExtendLife()  [0xa00c3e72]
//   WithdrawTithes()  [0x3cf3a338]
//   blessings()  [0x9c0df4f2]
//   doomsday()  [0xacd105d1]
//   fallback()  [0x00000000]
//   lifePoints()  [0xd21d2cd1]
//   savior()  [0xdfa78bf5]
//   tithes()  [0xd8fe511f]
// Storage (6 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x682a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xe2a: ve2a(0x682a) = CONST 
    0xe4a: JUMPI ve2a(0x682a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x722a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x3cf3a338) = CONST 
    0x3b: v3b = EQ v34, v35(0x3cf3a338)
    0x182a: v182a(0x722a) = CONST 
    0x184a: JUMPI v182a(0x722a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x7c2a]
    =================================
    0x41: v41(0x6418f643) = CONST 
    0x46: v46 = EQ v41(0x6418f643), v34
    0x222a: v222a(0x7c2a) = CONST 
    0x224a: JUMPI v222a(0x7c2a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x862a]
    =================================
    0x4c: v4c(0x9c0df4f2) = CONST 
    0x51: v51 = EQ v4c(0x9c0df4f2), v34
    0x2c2a: v2c2a(0x862a) = CONST 
    0x2c4a: JUMPI v2c2a(0x862a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x902a]
    =================================
    0x57: v57(0xa00c3e72) = CONST 
    0x5c: v5c = EQ v57(0xa00c3e72), v34
    0x362a: v362a(0x902a) = CONST 
    0x364a: JUMPI v362a(0x902a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x9a2a]
    =================================
    0x62: v62(0xacd105d1) = CONST 
    0x67: v67 = EQ v62(0xacd105d1), v34
    0x402a: v402a(0x9a2a) = CONST 
    0x404a: JUMPI v402a(0x9a2a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0xa42a]
    =================================
    0x6d: v6d(0xd21d2cd1) = CONST 
    0x72: v72 = EQ v6d(0xd21d2cd1), v34
    0x4a2a: v4a2a(0xa42a) = CONST 
    0x4a4a: JUMPI v4a2a(0xa42a), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0xae2a]
    =================================
    0x78: v78(0xd8fe511f) = CONST 
    0x7d: v7d = EQ v78(0xd8fe511f), v34
    0x542a: v542a(0xae2a) = CONST 
    0x544a: JUMPI v542a(0xae2a), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x682a, 0xb82a]
    =================================
    0x83: v83(0xdfa78bf5) = CONST 
    0x88: v88 = EQ v83(0xdfa78bf5), v34
    0x5e2a: v5e2a(0xb82a) = CONST 
    0x5e4a: JUMPI v5e2a(0xb82a), v88

    Begin block 0x682a
    prev=[0x0, 0x82], succ=[]
    =================================
    0x684a: v684a(0x8d) = CONST 
    0x686a: CALLPRIVATE v684a(0x8d)

    Begin block 0xb82a
    prev=[0x82], succ=[]
    =================================
    0xb84a: vb84a(0x120) = CONST 
    0xb86a: CALLPRIVATE vb84a(0x120)

    Begin block 0xae2a
    prev=[0x77], succ=[]
    =================================
    0xae4a: vae4a(0x10d) = CONST 
    0xae6a: CALLPRIVATE vae4a(0x10d)

    Begin block 0xa42a
    prev=[0x6c], succ=[]
    =================================
    0xa44a: va44a(0xfa) = CONST 
    0xa46a: CALLPRIVATE va44a(0xfa)

    Begin block 0x9a2a
    prev=[0x61], succ=[]
    =================================
    0x9a4a: v9a4a(0xe7) = CONST 
    0x9a6a: CALLPRIVATE v9a4a(0xe7)

    Begin block 0x902a
    prev=[0x56], succ=[]
    =================================
    0x904a: v904a(0xdf) = CONST 
    0x906a: CALLPRIVATE v904a(0xdf)

    Begin block 0x862a
    prev=[0x4b], succ=[]
    =================================
    0x864a: v864a(0xba) = CONST 
    0x866a: CALLPRIVATE v864a(0xba)

    Begin block 0x7c2a
    prev=[0x40], succ=[]
    =================================
    0x7c4a: v7c4a(0xa7) = CONST 
    0x7c6a: CALLPRIVATE v7c4a(0xa7)

    Begin block 0x722a
    prev=[0xd], succ=[]
    =================================
    0x724a: v724a(0x92) = CONST 
    0x726a: CALLPRIVATE v724a(0x92)

}

function tithes()() public {
    Begin block 0x10d
    prev=[], succ=[0x114, 0x118]
    =================================
    0x10e: v10e = CALLVALUE 
    0x10f: v10f = ISZERO v10e
    0x110: v110(0x118) = CONST 
    0x113: JUMPI v110(0x118), v10f

    Begin block 0x114
    prev=[0x10d], succ=[]
    =================================
    0x114: v114(0x0) = CONST 
    0x117: REVERT v114(0x0), v114(0x0)

    Begin block 0x118
    prev=[0x10d], succ=[0x28d]
    =================================
    0x119: v119(0x6b0) = CONST 
    0x11c: v11c(0x28d) = CONST 
    0x11f: JUMP v11c(0x28d)

    Begin block 0x28d
    prev=[0x118], succ=[0x6b0]
    =================================
    0x28e: v28e(0x4) = CONST 
    0x290: v290 = SLOAD v28e(0x4)
    0x292: JUMP v119(0x6b0)

    Begin block 0x6b0
    prev=[0x28d], succ=[]
    =================================
    0x6b1: v6b1(0x40) = CONST 
    0x6b3: v6b3 = MLOAD v6b1(0x40)
    0x6b6: MSTORE v6b3, v290
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9 = ADD v6b7(0x20), v6b3
    0x6ba: v6ba(0x40) = CONST 
    0x6bc: v6bc = MLOAD v6ba(0x40)
    0x6bf: v6bf = SUB v6b9, v6bc
    0x6c1: RETURN v6bc, v6bf

}

function savior()() public {
    Begin block 0x120
    prev=[], succ=[0x127, 0x12b]
    =================================
    0x121: v121 = CALLVALUE 
    0x122: v122 = ISZERO v121
    0x123: v123(0x12b) = CONST 
    0x126: JUMPI v123(0x12b), v122

    Begin block 0x127
    prev=[0x120], succ=[]
    =================================
    0x127: v127(0x0) = CONST 
    0x12a: REVERT v127(0x0), v127(0x0)

    Begin block 0x12b
    prev=[0x120], succ=[0x293]
    =================================
    0x12c: v12c(0x133) = CONST 
    0x12f: v12f(0x293) = CONST 
    0x132: JUMP v12f(0x293)

    Begin block 0x293
    prev=[0x12b], succ=[0x133]
    =================================
    0x294: v294(0x2) = CONST 
    0x296: v296 = SLOAD v294(0x2)
    0x297: v297(0x1) = CONST 
    0x299: v299(0xa0) = CONST 
    0x29b: v29b(0x2) = CONST 
    0x29d: v29d(0x10000000000000000000000000000000000000000) = EXP v29b(0x2), v299(0xa0)
    0x29e: v29e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29d(0x10000000000000000000000000000000000000000), v297(0x1)
    0x29f: v29f = AND v29e(0xffffffffffffffffffffffffffffffffffffffff), v296
    0x2a1: JUMP v12c(0x133)

    Begin block 0x133
    prev=[0x293], succ=[]
    =================================
    0x134: v134(0x40) = CONST 
    0x136: v136 = MLOAD v134(0x40)
    0x137: v137(0x1) = CONST 
    0x139: v139(0xa0) = CONST 
    0x13b: v13b(0x2) = CONST 
    0x13d: v13d(0x10000000000000000000000000000000000000000) = EXP v13b(0x2), v139(0xa0)
    0x13e: v13e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d(0x10000000000000000000000000000000000000000), v137(0x1)
    0x141: v141 = AND v29f, v13e(0xffffffffffffffffffffffffffffffffffffffff)
    0x143: MSTORE v136, v141
    0x144: v144(0x20) = CONST 
    0x146: v146 = ADD v144(0x20), v136
    0x147: v147(0x40) = CONST 
    0x149: v149 = MLOAD v147(0x40)
    0x14c: v14c = SUB v146, v149
    0x14e: RETURN v149, v14c

}

function 0x14f(v14farg0) private {
    Begin block 0x14f
    prev=[], succ=[0x187, 0x6e1]
    =================================
    0x150: v150(0x4) = CONST 
    0x153: v153 = SLOAD v150(0x4)
    0x154: v154(0x0) = CONST 
    0x158: SSTORE v150(0x4), v154(0x0)
    0x159: v159(0x1) = CONST 
    0x15b: v15b = SLOAD v159(0x1)
    0x15c: v15c(0x1) = CONST 
    0x15e: v15e(0xa0) = CONST 
    0x160: v160(0x2) = CONST 
    0x162: v162(0x10000000000000000000000000000000000000000) = EXP v160(0x2), v15e(0xa0)
    0x163: v163(0xffffffffffffffffffffffffffffffffffffffff) = SUB v162(0x10000000000000000000000000000000000000000), v15c(0x1)
    0x164: v164 = AND v163(0xffffffffffffffffffffffffffffffffffffffff), v15b
    0x166: v166 = ISZERO v153
    0x167: v167(0x8fc) = CONST 
    0x16a: v16a = MUL v167(0x8fc), v166
    0x16c: v16c(0x40) = CONST 
    0x16e: v16e = MLOAD v16c(0x40)
    0x16f: v16f(0x0) = CONST 
    0x171: v171(0x40) = CONST 
    0x173: v173 = MLOAD v171(0x40)
    0x176: v176 = SUB v16e, v173
    0x17b: v17b = CALL v16a, v164, v153, v173, v176, v173, v16f(0x0)
    0x181: v181 = ISZERO v17b
    0x182: v182 = ISZERO v181
    0x183: v183(0x6e1) = CONST 
    0x186: JUMPI v183(0x6e1), v182

    Begin block 0x187
    prev=[0x14f], succ=[]
    =================================
    0x187: v187(0x0) = CONST 
    0x18a: REVERT v187(0x0), v187(0x0)

    Begin block 0x6e1
    prev=[0x14f], succ=[]
    =================================
    0x6e3: RETURNPRIVATE v14farg0

}

function 0x18e(v18earg0) private {
    Begin block 0x18e
    prev=[], succ=[0x1a8, 0x1ac]
    =================================
    0x18f: v18f(0x2) = CONST 
    0x191: v191 = SLOAD v18f(0x2)
    0x192: v192(0x0) = CONST 
    0x195: v195 = CALLER 
    0x196: v196(0x1) = CONST 
    0x198: v198(0xa0) = CONST 
    0x19a: v19a(0x2) = CONST 
    0x19c: v19c(0x10000000000000000000000000000000000000000) = EXP v19a(0x2), v198(0xa0)
    0x19d: v19d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19c(0x10000000000000000000000000000000000000000), v196(0x1)
    0x1a0: v1a0 = AND v19d(0xffffffffffffffffffffffffffffffffffffffff), v195
    0x1a2: v1a2 = AND v191, v19d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a3: v1a3 = EQ v1a2, v1a0
    0x1a4: v1a4(0x1ac) = CONST 
    0x1a7: JUMPI v1a4(0x1ac), v1a3

    Begin block 0x1a8
    prev=[0x18e], succ=[]
    =================================
    0x1a8: v1a8(0x0) = CONST 
    0x1ab: REVERT v1a8(0x0), v1a8(0x0)

    Begin block 0x1ac
    prev=[0x18e], succ=[0x1b6, 0x1ba]
    =================================
    0x1ad: v1ad(0x0) = CONST 
    0x1af: v1af = SLOAD v1ad(0x0)
    0x1b0: v1b0 = TIMESTAMP 
    0x1b1: v1b1 = GT v1b0, v1af
    0x1b2: v1b2(0x1ba) = CONST 
    0x1b5: JUMPI v1b2(0x1ba), v1b1

    Begin block 0x1b6
    prev=[0x1ac], succ=[]
    =================================
    0x1b6: v1b6(0x0) = CONST 
    0x1b9: REVERT v1b6(0x0), v1b6(0x0)

    Begin block 0x1ba
    prev=[0x1ac], succ=[0x1f3, 0x703]
    =================================
    0x1bc: v1bc(0x3) = CONST 
    0x1bf: v1bf = SLOAD v1bc(0x3)
    0x1c0: v1c0(0x0) = CONST 
    0x1c4: SSTORE v1bc(0x3), v1c0(0x0)
    0x1c5: v1c5(0x2) = CONST 
    0x1c7: v1c7 = SLOAD v1c5(0x2)
    0x1c8: v1c8(0x1) = CONST 
    0x1ca: v1ca(0xa0) = CONST 
    0x1cc: v1cc(0x2) = CONST 
    0x1ce: v1ce(0x10000000000000000000000000000000000000000) = EXP v1cc(0x2), v1ca(0xa0)
    0x1cf: v1cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ce(0x10000000000000000000000000000000000000000), v1c8(0x1)
    0x1d0: v1d0 = AND v1cf(0xffffffffffffffffffffffffffffffffffffffff), v1c7
    0x1d2: v1d2 = ISZERO v1bf
    0x1d3: v1d3(0x8fc) = CONST 
    0x1d6: v1d6 = MUL v1d3(0x8fc), v1d2
    0x1d8: v1d8(0x40) = CONST 
    0x1da: v1da = MLOAD v1d8(0x40)
    0x1db: v1db(0x0) = CONST 
    0x1dd: v1dd(0x40) = CONST 
    0x1df: v1df = MLOAD v1dd(0x40)
    0x1e2: v1e2 = SUB v1da, v1df
    0x1e7: v1e7 = CALL v1d6, v1d0, v1bf, v1df, v1e2, v1df, v1db(0x0)
    0x1ed: v1ed = ISZERO v1e7
    0x1ee: v1ee = ISZERO v1ed
    0x1ef: v1ef(0x703) = CONST 
    0x1f2: JUMPI v1ef(0x703), v1ee

    Begin block 0x1f3
    prev=[0x1ba], succ=[]
    =================================
    0x1f3: v1f3(0x0) = CONST 
    0x1f6: REVERT v1f3(0x0), v1f3(0x0)

    Begin block 0x703
    prev=[0x1ba], succ=[]
    =================================
    0x705: RETURNPRIVATE v18earg0

}

function fallback()() public {
    Begin block 0x8d
    prev=[], succ=[]
    =================================
    0x8e: v8e(0x0) = CONST 
    0x91: REVERT v8e(0x0), v8e(0x0)

}

function WithdrawTithes()() public {
    Begin block 0x92
    prev=[], succ=[0x99, 0x9d]
    =================================
    0x93: v93 = CALLVALUE 
    0x94: v94 = ISZERO v93
    0x95: v95(0x9d) = CONST 
    0x98: JUMPI v95(0x9d), v94

    Begin block 0x99
    prev=[0x92], succ=[]
    =================================
    0x99: v99(0x0) = CONST 
    0x9c: REVERT v99(0x0), v99(0x0)

    Begin block 0x9d
    prev=[0x92], succ=[0x5db]
    =================================
    0x9e: v9e(0x5db) = CONST 
    0xa1: va1(0x14f) = CONST 
    0xa4: CALLPRIVATE va1(0x14f), v9e(0x5db)

    Begin block 0x5db
    prev=[0x9d], succ=[]
    =================================
    0x5dc: STOP 

}

function ClaimBlessings()() public {
    Begin block 0xa7
    prev=[], succ=[0xae, 0xb2]
    =================================
    0xa8: va8 = CALLVALUE 
    0xa9: va9 = ISZERO va8
    0xaa: vaa(0xb2) = CONST 
    0xad: JUMPI vaa(0xb2), va9

    Begin block 0xae
    prev=[0xa7], succ=[]
    =================================
    0xae: vae(0x0) = CONST 
    0xb1: REVERT vae(0x0), vae(0x0)

    Begin block 0xb2
    prev=[0xa7], succ=[0x5fc]
    =================================
    0xb3: vb3(0x5fc) = CONST 
    0xb6: vb6(0x18e) = CONST 
    0xb9: CALLPRIVATE vb6(0x18e), vb3(0x5fc)

    Begin block 0x5fc
    prev=[0xb2], succ=[]
    =================================
    0x5fd: STOP 

}

function blessings()() public {
    Begin block 0xba
    prev=[], succ=[0xc1, 0xc5]
    =================================
    0xbb: vbb = CALLVALUE 
    0xbc: vbc = ISZERO vbb
    0xbd: vbd(0xc5) = CONST 
    0xc0: JUMPI vbd(0xc5), vbc

    Begin block 0xc1
    prev=[0xba], succ=[]
    =================================
    0xc1: vc1(0x0) = CONST 
    0xc4: REVERT vc1(0x0), vc1(0x0)

    Begin block 0xc5
    prev=[0xba], succ=[0x1f7]
    =================================
    0xc6: vc6(0x61d) = CONST 
    0xc9: vc9(0x1f7) = CONST 
    0xcc: JUMP vc9(0x1f7)

    Begin block 0x1f7
    prev=[0xc5], succ=[0x61d]
    =================================
    0x1f8: v1f8(0x3) = CONST 
    0x1fa: v1fa = SLOAD v1f8(0x3)
    0x1fc: JUMP vc6(0x61d)

    Begin block 0x61d
    prev=[0x1f7], succ=[]
    =================================
    0x61e: v61e(0x40) = CONST 
    0x620: v620 = MLOAD v61e(0x40)
    0x623: MSTORE v620, v1fa
    0x624: v624(0x20) = CONST 
    0x626: v626 = ADD v624(0x20), v620
    0x627: v627(0x40) = CONST 
    0x629: v629 = MLOAD v627(0x40)
    0x62c: v62c = SUB v626, v629
    0x62e: RETURN v629, v62c

}

function ExtendLife()() public {
    Begin block 0xdf
    prev=[], succ=[0x1fd]
    =================================
    0xe0: ve0(0x5ba) = CONST 
    0xe3: ve3(0x1fd) = CONST 
    0xe6: JUMP ve3(0x1fd)

    Begin block 0x1fd
    prev=[0xdf], succ=[0x20d, 0x211]
    =================================
    0x1fe: v1fe(0x38d7ea4c68000) = CONST 
    0x206: v206 = CALLVALUE 
    0x207: v207 = LT v206, v1fe(0x38d7ea4c68000)
    0x208: v208 = ISZERO v207
    0x209: v209(0x211) = CONST 
    0x20c: JUMPI v209(0x211), v208

    Begin block 0x20d
    prev=[0x1fd], succ=[]
    =================================
    0x20d: v20d(0x0) = CONST 
    0x210: REVERT v20d(0x0), v20d(0x0)

    Begin block 0x211
    prev=[0x1fd], succ=[0x21c, 0x220]
    =================================
    0x212: v212(0x0) = CONST 
    0x214: v214 = SLOAD v212(0x0)
    0x215: v215 = TIMESTAMP 
    0x216: v216 = GT v215, v214
    0x217: v217 = ISZERO v216
    0x218: v218(0x220) = CONST 
    0x21b: JUMPI v218(0x220), v217

    Begin block 0x21c
    prev=[0x211], succ=[]
    =================================
    0x21c: v21c(0x0) = CONST 
    0x21f: REVERT v21c(0x0), v21c(0x0)

    Begin block 0x220
    prev=[0x211], succ=[0x5ba]
    =================================
    0x221: v221(0xa) = CONST 
    0x223: v223(0x8) = CONST 
    0x225: v225 = CALLVALUE 
    0x226: v226 = MUL v225, v223(0x8)
    0x227: v227(0x3) = CONST 
    0x22a: v22a = SLOAD v227(0x3)
    0x22e: v22e = DIV v226, v221(0xa)
    0x231: v231 = ADD v22a, v22e
    0x233: SSTORE v227(0x3), v231
    0x234: v234(0xa) = CONST 
    0x236: v236 = CALLVALUE 
    0x237: v237(0x2) = CONST 
    0x239: v239 = MUL v237(0x2), v236
    0x23a: v23a(0x4) = CONST 
    0x23d: v23d = SLOAD v23a(0x4)
    0x241: v241 = DIV v239, v234(0xa)
    0x244: v244 = ADD v23d, v241
    0x246: SSTORE v23a(0x4), v244
    0x247: v247(0x2) = CONST 
    0x24a: v24a = SLOAD v247(0x2)
    0x24b: v24b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x260: v260(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v24b(0xffffffffffffffffffffffffffffffffffffffff)
    0x261: v261 = AND v260(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v24a
    0x262: v262 = CALLER 
    0x263: v263(0x1) = CONST 
    0x265: v265(0xa0) = CONST 
    0x267: v267(0x2) = CONST 
    0x269: v269(0x10000000000000000000000000000000000000000) = EXP v267(0x2), v265(0xa0)
    0x26a: v26a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v269(0x10000000000000000000000000000000000000000), v263(0x1)
    0x26b: v26b = AND v26a(0xffffffffffffffffffffffffffffffffffffffff), v262
    0x26c: v26c = OR v26b, v261
    0x26e: SSTORE v247(0x2), v26c
    0x26f: v26f = TIMESTAMP 
    0x270: v270(0x708) = CONST 
    0x273: v273 = ADD v270(0x708), v26f
    0x274: v274(0x0) = CONST 
    0x276: SSTORE v274(0x0), v273
    0x277: v277(0x5) = CONST 
    0x27a: v27a = SLOAD v277(0x5)
    0x27b: v27b(0x1) = CONST 
    0x27d: v27d = ADD v27b(0x1), v27a
    0x27f: SSTORE v277(0x5), v27d
    0x280: JUMP ve0(0x5ba)

    Begin block 0x5ba
    prev=[0x220], succ=[]
    =================================
    0x5bb: STOP 

}

function doomsday()() public {
    Begin block 0xe7
    prev=[], succ=[0xee, 0xf2]
    =================================
    0xe8: ve8 = CALLVALUE 
    0xe9: ve9 = ISZERO ve8
    0xea: vea(0xf2) = CONST 
    0xed: JUMPI vea(0xf2), ve9

    Begin block 0xee
    prev=[0xe7], succ=[]
    =================================
    0xee: vee(0x0) = CONST 
    0xf1: REVERT vee(0x0), vee(0x0)

    Begin block 0xf2
    prev=[0xe7], succ=[0x281]
    =================================
    0xf3: vf3(0x64e) = CONST 
    0xf6: vf6(0x281) = CONST 
    0xf9: JUMP vf6(0x281)

    Begin block 0x281
    prev=[0xf2], succ=[0x64e]
    =================================
    0x282: v282(0x0) = CONST 
    0x284: v284 = SLOAD v282(0x0)
    0x286: JUMP vf3(0x64e)

    Begin block 0x64e
    prev=[0x281], succ=[]
    =================================
    0x64f: v64f(0x40) = CONST 
    0x651: v651 = MLOAD v64f(0x40)
    0x654: MSTORE v651, v284
    0x655: v655(0x20) = CONST 
    0x657: v657 = ADD v655(0x20), v651
    0x658: v658(0x40) = CONST 
    0x65a: v65a = MLOAD v658(0x40)
    0x65d: v65d = SUB v657, v65a
    0x65f: RETURN v65a, v65d

}

function lifePoints()() public {
    Begin block 0xfa
    prev=[], succ=[0x101, 0x105]
    =================================
    0xfb: vfb = CALLVALUE 
    0xfc: vfc = ISZERO vfb
    0xfd: vfd(0x105) = CONST 
    0x100: JUMPI vfd(0x105), vfc

    Begin block 0x101
    prev=[0xfa], succ=[]
    =================================
    0x101: v101(0x0) = CONST 
    0x104: REVERT v101(0x0), v101(0x0)

    Begin block 0x105
    prev=[0xfa], succ=[0x287]
    =================================
    0x106: v106(0x67f) = CONST 
    0x109: v109(0x287) = CONST 
    0x10c: JUMP v109(0x287)

    Begin block 0x287
    prev=[0x105], succ=[0x67f]
    =================================
    0x288: v288(0x5) = CONST 
    0x28a: v28a = SLOAD v288(0x5)
    0x28c: JUMP v106(0x67f)

    Begin block 0x67f
    prev=[0x287], succ=[]
    =================================
    0x680: v680(0x40) = CONST 
    0x682: v682 = MLOAD v680(0x40)
    0x685: MSTORE v682, v28a
    0x686: v686(0x20) = CONST 
    0x688: v688 = ADD v686(0x20), v682
    0x689: v689(0x40) = CONST 
    0x68b: v68b = MLOAD v689(0x40)
    0x68e: v68e = SUB v688, v68b
    0x690: RETURN v68b, v68e

}

