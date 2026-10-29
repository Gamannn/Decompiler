// ---- Gigahorse recovered facts ----
// Contract: b05_contract_003
// Public functions (8):
//   buyMessage(string)  [0x57c468e4]
//   fallback()  [0x00000000]
//   getMessages(uint256)  [0xae36853d]
//   messageCount()  [0x3dbcc8d1]
//   ownerAccount()  [0xea47cb24]
//   ownerWithdraw()  [0x4311de8f]
//   price()  [0xa035b1fe]
//   storage_()  [0xc57b13b2]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x4, type: mapping (uint256 => string)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, type: string   [from StorageOffset_Type]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
// Access-guarded functions (1):
//   ownerWithdraw() guarded by stor0x8_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x29d0c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x24d0c: v24d0c(0x29d0c) = CONST 
    0x24d2c: JUMPI v24d0c(0x29d0c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2a70c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3dbcc8d1) = CONST 
    0x3c: v3c = EQ v37(0x3dbcc8d1), v35
    0x2570c: v2570c(0x2a70c) = CONST 
    0x2572c: JUMPI v2570c(0x2a70c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2b10c]
    =================================
    0x42: v42(0x4311de8f) = CONST 
    0x47: v47 = EQ v42(0x4311de8f), v35
    0x2610c: v2610c(0x2b10c) = CONST 
    0x2612c: JUMPI v2610c(0x2b10c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2bb0c]
    =================================
    0x4d: v4d(0x57c468e4) = CONST 
    0x52: v52 = EQ v4d(0x57c468e4), v35
    0x26b0c: v26b0c(0x2bb0c) = CONST 
    0x26b2c: JUMPI v26b0c(0x2bb0c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2c50c]
    =================================
    0x58: v58(0xa035b1fe) = CONST 
    0x5d: v5d = EQ v58(0xa035b1fe), v35
    0x2750c: v2750c(0x2c50c) = CONST 
    0x2752c: JUMPI v2750c(0x2c50c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2cf0c]
    =================================
    0x63: v63(0xae36853d) = CONST 
    0x68: v68 = EQ v63(0xae36853d), v35
    0x27f0c: v27f0c(0x2cf0c) = CONST 
    0x27f2c: JUMPI v27f0c(0x2cf0c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2d90c]
    =================================
    0x6e: v6e(0xc57b13b2) = CONST 
    0x73: v73 = EQ v6e(0xc57b13b2), v35
    0x2890c: v2890c(0x2d90c) = CONST 
    0x2892c: JUMPI v2890c(0x2d90c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x29d0c, 0x2e30c]
    =================================
    0x79: v79(0xea47cb24) = CONST 
    0x7e: v7e = EQ v79(0xea47cb24), v35
    0x2930c: v2930c(0x2e30c) = CONST 
    0x2932c: JUMPI v2930c(0x2e30c), v7e

    Begin block 0x29d0c
    prev=[0x0, 0x78], succ=[]
    =================================
    0x29d2c: v29d2c(0x83) = CONST 
    0x29d4c: CALLPRIVATE v29d2c(0x83)

    Begin block 0x2e30c
    prev=[0x78], succ=[]
    =================================
    0x2e32c: v2e32c(0x287) = CONST 
    0x2e34c: CALLPRIVATE v2e32c(0x287)

    Begin block 0x2d90c
    prev=[0x6d], succ=[]
    =================================
    0x2d92c: v2d92c(0x1f7) = CONST 
    0x2d94c: CALLPRIVATE v2d92c(0x1f7)

    Begin block 0x2cf0c
    prev=[0x62], succ=[]
    =================================
    0x2cf2c: v2cf2c(0x151) = CONST 
    0x2cf4c: CALLPRIVATE v2cf2c(0x151)

    Begin block 0x2c50c
    prev=[0x57], succ=[]
    =================================
    0x2c52c: v2c52c(0x126) = CONST 
    0x2c54c: CALLPRIVATE v2c52c(0x126)

    Begin block 0x2bb0c
    prev=[0x4c], succ=[]
    =================================
    0x2bb2c: v2bb2c(0xca) = CONST 
    0x2bb4c: CALLPRIVATE v2bb2c(0xca)

    Begin block 0x2b10c
    prev=[0x41], succ=[]
    =================================
    0x2b12c: v2b12c(0xb3) = CONST 
    0x2b14c: CALLPRIVATE v2b12c(0xb3)

    Begin block 0x2a70c
    prev=[0xd], succ=[]
    =================================
    0x2a72c: v2a72c(0x88) = CONST 
    0x2a74c: CALLPRIVATE v2a72c(0x88)

}

function price()() public {
    Begin block 0x126
    prev=[], succ=[0x12e, 0x132]
    =================================
    0x127: v127 = CALLVALUE 
    0x129: v129 = ISZERO v127
    0x12a: v12a(0x132) = CONST 
    0x12d: JUMPI v12a(0x132), v129

    Begin block 0x12e
    prev=[0x126], succ=[]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: REVERT v12e(0x0), v12e(0x0)

    Begin block 0x132
    prev=[0x126], succ=[0x574]
    =================================
    0x134: v134(0x13b) = CONST 
    0x137: v137(0x574) = CONST 
    0x13a: JUMP v137(0x574)

    Begin block 0x574
    prev=[0x132], succ=[0x13b]
    =================================
    0x575: v575(0x1) = CONST 
    0x577: v577 = SLOAD v575(0x1)
    0x579: JUMP v134(0x13b)

    Begin block 0x13b
    prev=[0x574], succ=[]
    =================================
    0x13c: v13c(0x40) = CONST 
    0x13e: v13e = MLOAD v13c(0x40)
    0x142: MSTORE v13e, v577
    0x143: v143(0x20) = CONST 
    0x145: v145 = ADD v143(0x20), v13e
    0x149: v149(0x40) = CONST 
    0x14b: v14b = MLOAD v149(0x40)
    0x14e: v14e = SUB v145, v14b
    0x150: RETURN v14b, v14e

}

function getMessages(uint256)() public {
    Begin block 0x151
    prev=[], succ=[0x159, 0x15d]
    =================================
    0x152: v152 = CALLVALUE 
    0x154: v154 = ISZERO v152
    0x155: v155(0x15d) = CONST 
    0x158: JUMPI v155(0x15d), v154

    Begin block 0x159
    prev=[0x151], succ=[]
    =================================
    0x159: v159(0x0) = CONST 
    0x15c: REVERT v159(0x0), v159(0x0)

    Begin block 0x15d
    prev=[0x151], succ=[0x17c]
    =================================
    0x15f: v15f(0x17c) = CONST 
    0x162: v162(0x4) = CONST 
    0x165: v165 = CALLDATASIZE 
    0x166: v166 = SUB v165, v162(0x4)
    0x168: v168 = ADD v162(0x4), v166
    0x16c: v16c = CALLDATALOAD v162(0x4)
    0x16e: v16e(0x20) = CONST 
    0x170: v170(0x24) = ADD v16e(0x20), v162(0x4)
    0x178: v178(0x57a) = CONST 
    0x17b: v17b_0 = CALLPRIVATE v178(0x57a), v16c, v15f(0x17c)

    Begin block 0x17c
    prev=[0x15d], succ=[0x1a1]
    =================================
    0x17d: v17d(0x40) = CONST 
    0x17f: v17f = MLOAD v17d(0x40)
    0x182: v182(0x20) = CONST 
    0x184: v184 = ADD v182(0x20), v17f
    0x187: v187 = SUB v184, v17f
    0x189: MSTORE v17f, v187
    0x18d: v18d = MLOAD v17b_0
    0x18f: MSTORE v184, v18d
    0x190: v190(0x20) = CONST 
    0x192: v192 = ADD v190(0x20), v184
    0x196: v196 = MLOAD v17b_0
    0x198: v198(0x20) = CONST 
    0x19a: v19a = ADD v198(0x20), v17b_0
    0x19f: v19f(0x0) = CONST 
    0x10a0: v10a0(0x1a1) = CONST 
    0x10c0: JUMP v10a0(0x1a1)

    Begin block 0x1a1
    prev=[0x17c, 0x1aa], succ=[0x1aa, 0x1bc]
    =================================
    0x1a1_0x0: v1a1_0 = PHI v19f(0x0), v1b5
    0x1a4: v1a4 = LT v1a1_0, v196
    0x1a5: v1a5 = ISZERO v1a4
    0x1a6: v1a6(0x1bc) = CONST 
    0x1a9: JUMPI v1a6(0x1bc), v1a5

    Begin block 0x1aa
    prev=[0x1a1], succ=[0x1a1]
    =================================
    0x1aa_0x0: v1aa_0 = PHI v19f(0x0), v1b5
    0x1ac: v1ac = ADD v19a, v1aa_0
    0x1ad: v1ad = MLOAD v1ac
    0x1b0: v1b0 = ADD v192, v1aa_0
    0x1b1: MSTORE v1b0, v1ad
    0x1b2: v1b2(0x20) = CONST 
    0x1b5: v1b5 = ADD v1aa_0, v1b2(0x20)
    0x1b8: v1b8(0x1a1) = CONST 
    0x1bb: JUMP v1b8(0x1a1)

    Begin block 0x1bc
    prev=[0x1a1], succ=[0x1d0, 0x1e9]
    =================================
    0x1c5: v1c5 = ADD v196, v192
    0x1c7: v1c7(0x1f) = CONST 
    0x1c9: v1c9 = AND v1c7(0x1f), v196
    0x1cb: v1cb = ISZERO v1c9
    0x1cc: v1cc(0x1e9) = CONST 
    0x1cf: JUMPI v1cc(0x1e9), v1cb

    Begin block 0x1d0
    prev=[0x1bc], succ=[0x1e9]
    =================================
    0x1d2: v1d2 = SUB v1c5, v1c9
    0x1d4: v1d4 = MLOAD v1d2
    0x1d5: v1d5(0x1) = CONST 
    0x1d8: v1d8(0x20) = CONST 
    0x1da: v1da = SUB v1d8(0x20), v1c9
    0x1db: v1db(0x100) = CONST 
    0x1de: v1de = EXP v1db(0x100), v1da
    0x1df: v1df = SUB v1de, v1d5(0x1)
    0x1e0: v1e0 = NOT v1df
    0x1e1: v1e1 = AND v1e0, v1d4
    0x1e3: MSTORE v1d2, v1e1
    0x1e4: v1e4(0x20) = CONST 
    0x1e6: v1e6 = ADD v1e4(0x20), v1d2
    0x1aa0: v1aa0(0x1e9) = CONST 
    0x1ac0: JUMP v1aa0(0x1e9)

    Begin block 0x1e9
    prev=[0x1bc, 0x1d0], succ=[]
    =================================
    0x1e9_0x1: v1e9_1 = PHI v1c5, v1e6
    0x1ef: v1ef(0x40) = CONST 
    0x1f1: v1f1 = MLOAD v1ef(0x40)
    0x1f4: v1f4 = SUB v1e9_1, v1f1
    0x1f6: RETURN v1f1, v1f4

}

function storage_()() public {
    Begin block 0x1f7
    prev=[], succ=[0x1ff, 0x203]
    =================================
    0x1f8: v1f8 = CALLVALUE 
    0x1fa: v1fa = ISZERO v1f8
    0x1fb: v1fb(0x203) = CONST 
    0x1fe: JUMPI v1fb(0x203), v1fa

    Begin block 0x1ff
    prev=[0x1f7], succ=[]
    =================================
    0x1ff: v1ff(0x0) = CONST 
    0x202: REVERT v1ff(0x0), v1ff(0x0)

    Begin block 0x203
    prev=[0x1f7], succ=[0x20c]
    =================================
    0x205: v205(0x20c) = CONST 
    0x208: v208(0x62f) = CONST 
    0x20b: v20b_0, v20b_1 = CALLPRIVATE v208(0x62f), v205(0x20c)

    Begin block 0x20c
    prev=[0x203], succ=[0x231]
    =================================
    0x20d: v20d(0x40) = CONST 
    0x20f: v20f = MLOAD v20d(0x40)
    0x212: v212(0x20) = CONST 
    0x214: v214 = ADD v212(0x20), v20f
    0x217: v217 = SUB v214, v20f
    0x219: MSTORE v20f, v217
    0x21d: v21d = MLOAD v20b_0
    0x21f: MSTORE v214, v21d
    0x220: v220(0x20) = CONST 
    0x222: v222 = ADD v220(0x20), v214
    0x226: v226 = MLOAD v20b_0
    0x228: v228(0x20) = CONST 
    0x22a: v22a = ADD v228(0x20), v20b_0
    0x22f: v22f(0x0) = CONST 
    0x24a0: v24a0(0x231) = CONST 
    0x24c0: JUMP v24a0(0x231)

    Begin block 0x231
    prev=[0x20c, 0x23a], succ=[0x23a, 0x24c]
    =================================
    0x231_0x0: v231_0 = PHI v22f(0x0), v245
    0x234: v234 = LT v231_0, v226
    0x235: v235 = ISZERO v234
    0x236: v236(0x24c) = CONST 
    0x239: JUMPI v236(0x24c), v235

    Begin block 0x23a
    prev=[0x231], succ=[0x231]
    =================================
    0x23a_0x0: v23a_0 = PHI v22f(0x0), v245
    0x23c: v23c = ADD v22a, v23a_0
    0x23d: v23d = MLOAD v23c
    0x240: v240 = ADD v222, v23a_0
    0x241: MSTORE v240, v23d
    0x242: v242(0x20) = CONST 
    0x245: v245 = ADD v23a_0, v242(0x20)
    0x248: v248(0x231) = CONST 
    0x24b: JUMP v248(0x231)

    Begin block 0x24c
    prev=[0x231], succ=[0x260, 0x279]
    =================================
    0x255: v255 = ADD v226, v222
    0x257: v257(0x1f) = CONST 
    0x259: v259 = AND v257(0x1f), v226
    0x25b: v25b = ISZERO v259
    0x25c: v25c(0x279) = CONST 
    0x25f: JUMPI v25c(0x279), v25b

    Begin block 0x260
    prev=[0x24c], succ=[0x279]
    =================================
    0x262: v262 = SUB v255, v259
    0x264: v264 = MLOAD v262
    0x265: v265(0x1) = CONST 
    0x268: v268(0x20) = CONST 
    0x26a: v26a = SUB v268(0x20), v259
    0x26b: v26b(0x100) = CONST 
    0x26e: v26e = EXP v26b(0x100), v26a
    0x26f: v26f = SUB v26e, v265(0x1)
    0x270: v270 = NOT v26f
    0x271: v271 = AND v270, v264
    0x273: MSTORE v262, v271
    0x274: v274(0x20) = CONST 
    0x276: v276 = ADD v274(0x20), v262
    0x2ea0: v2ea0(0x279) = CONST 
    0x2ec0: JUMP v2ea0(0x279)

    Begin block 0x279
    prev=[0x24c, 0x260], succ=[]
    =================================
    0x279_0x1: v279_1 = PHI v255, v276
    0x27f: v27f(0x40) = CONST 
    0x281: v281 = MLOAD v27f(0x40)
    0x284: v284 = SUB v279_1, v281
    0x286: RETURN v281, v284

}

function ownerAccount()() public {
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
    prev=[0x287], succ=[0x6cd]
    =================================
    0x295: v295(0x29c) = CONST 
    0x298: v298(0x6cd) = CONST 
    0x29b: JUMP v298(0x6cd)

    Begin block 0x6cd
    prev=[0x293], succ=[0x29c]
    =================================
    0x6ce: v6ce(0x6) = CONST 
    0x6d0: v6d0 = SLOAD v6ce(0x6)
    0x6d2: JUMP v295(0x29c)

    Begin block 0x29c
    prev=[0x6cd], succ=[]
    =================================
    0x29d: v29d(0x40) = CONST 
    0x29f: v29f = MLOAD v29d(0x40)
    0x2a3: MSTORE v29f, v6d0
    0x2a4: v2a4(0x20) = CONST 
    0x2a6: v2a6 = ADD v2a4(0x20), v29f
    0x2aa: v2aa(0x40) = CONST 
    0x2ac: v2ac = MLOAD v2aa(0x40)
    0x2af: v2af = SUB v2a6, v2ac
    0x2b1: RETURN v2ac, v2af

}

function 0x57a(v57aarg0, v57aarg1) private {
    Begin block 0x57a
    prev=[], succ=[0x5dd, 0x125a0]
    =================================
    0x57b: v57b(0x60) = CONST 
    0x57d: v57d(0x4) = CONST 
    0x57f: v57f(0x0) = CONST 
    0x583: MSTORE v57f(0x0), v57aarg0
    0x584: v584(0x20) = CONST 
    0x586: v586(0x20) = ADD v584(0x20), v57f(0x0)
    0x589: MSTORE v586(0x20), v57d(0x4)
    0x58a: v58a(0x20) = CONST 
    0x58c: v58c(0x40) = ADD v58a(0x20), v586(0x20)
    0x58d: v58d(0x0) = CONST 
    0x58f: v58f = SHA3 v58d(0x0), v58c(0x40)
    0x591: v591 = SLOAD v58f
    0x592: v592(0x1) = CONST 
    0x595: v595(0x1) = CONST 
    0x597: v597 = AND v595(0x1), v591
    0x598: v598 = ISZERO v597
    0x599: v599(0x100) = CONST 
    0x59c: v59c = MUL v599(0x100), v598
    0x59d: v59d = SUB v59c, v592(0x1)
    0x59e: v59e = AND v59d, v591
    0x59f: v59f(0x2) = CONST 
    0x5a2: v5a2 = DIV v59e, v59f(0x2)
    0x5a4: v5a4(0x1f) = CONST 
    0x5a6: v5a6 = ADD v5a4(0x1f), v5a2
    0x5a7: v5a7(0x20) = CONST 
    0x5ab: v5ab = DIV v5a6, v5a7(0x20)
    0x5ac: v5ac = MUL v5ab, v5a7(0x20)
    0x5ad: v5ad(0x20) = CONST 
    0x5af: v5af = ADD v5ad(0x20), v5ac
    0x5b0: v5b0(0x40) = CONST 
    0x5b2: v5b2 = MLOAD v5b0(0x40)
    0x5b5: v5b5 = ADD v5b2, v5af
    0x5b6: v5b6(0x40) = CONST 
    0x5b8: MSTORE v5b6(0x40), v5b5
    0x5bf: MSTORE v5b2, v5a2
    0x5c0: v5c0(0x20) = CONST 
    0x5c2: v5c2 = ADD v5c0(0x20), v5b2
    0x5c5: v5c5 = SLOAD v58f
    0x5c6: v5c6(0x1) = CONST 
    0x5c9: v5c9(0x1) = CONST 
    0x5cb: v5cb = AND v5c9(0x1), v5c5
    0x5cc: v5cc = ISZERO v5cb
    0x5cd: v5cd(0x100) = CONST 
    0x5d0: v5d0 = MUL v5cd(0x100), v5cc
    0x5d1: v5d1 = SUB v5d0, v5c6(0x1)
    0x5d2: v5d2 = AND v5d1, v5c5
    0x5d3: v5d3(0x2) = CONST 
    0x5d6: v5d6 = DIV v5d2, v5d3(0x2)
    0x5d8: v5d8 = ISZERO v5d6
    0x5d9: v5d9(0x125a0) = CONST 
    0x5dc: JUMPI v5d9(0x125a0), v5d8

    Begin block 0x5dd
    prev=[0x57a], succ=[0x5e5, 0x5f8]
    =================================
    0x5de: v5de(0x1f) = CONST 
    0x5e0: v5e0 = LT v5de(0x1f), v5d6
    0x5e1: v5e1(0x5f8) = CONST 
    0x5e4: JUMPI v5e1(0x5f8), v5e0

    Begin block 0x5e5
    prev=[0x5dd], succ=[0x125cb]
    =================================
    0x5e5: v5e5(0x100) = CONST 
    0x5ea: v5ea = SLOAD v58f
    0x5eb: v5eb = DIV v5ea, v5e5(0x100)
    0x5ec: v5ec = MUL v5eb, v5e5(0x100)
    0x5ee: MSTORE v5c2, v5ec
    0x5f0: v5f0(0x20) = CONST 
    0x5f2: v5f2 = ADD v5f0(0x20), v5c2
    0x5f4: v5f4(0x125cb) = CONST 
    0x5f7: JUMP v5f4(0x125cb)

    Begin block 0x125cb
    prev=[0x5e5], succ=[]
    =================================
    0x125d6: RETURNPRIVATE v57aarg1, v5b2

    Begin block 0x5f8
    prev=[0x5dd], succ=[0x606]
    =================================
    0x5fa: v5fa = ADD v5c2, v5d6
    0x5fd: v5fd(0x0) = CONST 
    0x5ff: MSTORE v5fd(0x0), v58f
    0x600: v600(0x20) = CONST 
    0x602: v602(0x0) = CONST 
    0x604: v604 = SHA3 v602(0x0), v600(0x20)
    0x4ca0: v4ca0(0x606) = CONST 
    0x4cc0: JUMP v4ca0(0x606)

    Begin block 0x606
    prev=[0x5f8, 0x606], succ=[0x606, 0x61a]
    =================================
    0x606_0x0: v606_0 = PHI v5c2, v612
    0x606_0x1: v606_1 = PHI v604, v60e
    0x608: v608 = SLOAD v606_1
    0x60a: MSTORE v606_0, v608
    0x60c: v60c(0x1) = CONST 
    0x60e: v60e = ADD v60c(0x1), v606_1
    0x610: v610(0x20) = CONST 
    0x612: v612 = ADD v610(0x20), v606_0
    0x615: v615 = GT v5fa, v612
    0x616: v616(0x606) = CONST 
    0x619: JUMPI v616(0x606), v615

    Begin block 0x61a
    prev=[0x606], succ=[0x1266b]
    =================================
    0x61c: v61c = SUB v612, v5fa
    0x61d: v61d(0x1f) = CONST 
    0x61f: v61f = AND v61d(0x1f), v61c
    0x621: v621 = ADD v5fa, v61f
    0x56a0: v56a0(0x1266b) = CONST 
    0x56c0: JUMP v56a0(0x1266b)

    Begin block 0x1266b
    prev=[0x61a], succ=[]
    =================================
    0x12676: RETURNPRIVATE v57aarg1, v5b2

    Begin block 0x125a0
    prev=[0x57a], succ=[]
    =================================
    0x125ab: RETURNPRIVATE v57aarg1, v5b2

}

function 0x62f(v62farg0) private {
    Begin block 0x62f
    prev=[], succ=[0x67f, 0x125f6]
    =================================
    0x630: v630(0x7) = CONST 
    0x633: v633 = SLOAD v630(0x7)
    0x634: v634(0x1) = CONST 
    0x637: v637(0x1) = CONST 
    0x639: v639 = AND v637(0x1), v633
    0x63a: v63a = ISZERO v639
    0x63b: v63b(0x100) = CONST 
    0x63e: v63e = MUL v63b(0x100), v63a
    0x63f: v63f = SUB v63e, v634(0x1)
    0x640: v640 = AND v63f, v633
    0x641: v641(0x2) = CONST 
    0x644: v644 = DIV v640, v641(0x2)
    0x646: v646(0x1f) = CONST 
    0x648: v648 = ADD v646(0x1f), v644
    0x649: v649(0x20) = CONST 
    0x64d: v64d = DIV v648, v649(0x20)
    0x64e: v64e = MUL v64d, v649(0x20)
    0x64f: v64f(0x20) = CONST 
    0x651: v651 = ADD v64f(0x20), v64e
    0x652: v652(0x40) = CONST 
    0x654: v654 = MLOAD v652(0x40)
    0x657: v657 = ADD v654, v651
    0x658: v658(0x40) = CONST 
    0x65a: MSTORE v658(0x40), v657
    0x661: MSTORE v654, v644
    0x662: v662(0x20) = CONST 
    0x664: v664 = ADD v662(0x20), v654
    0x667: v667 = SLOAD v630(0x7)
    0x668: v668(0x1) = CONST 
    0x66b: v66b(0x1) = CONST 
    0x66d: v66d = AND v66b(0x1), v667
    0x66e: v66e = ISZERO v66d
    0x66f: v66f(0x100) = CONST 
    0x672: v672 = MUL v66f(0x100), v66e
    0x673: v673 = SUB v672, v668(0x1)
    0x674: v674 = AND v673, v667
    0x675: v675(0x2) = CONST 
    0x678: v678 = DIV v674, v675(0x2)
    0x67a: v67a = ISZERO v678
    0x67b: v67b(0x125f6) = CONST 
    0x67e: JUMPI v67b(0x125f6), v67a

    Begin block 0x67f
    prev=[0x62f], succ=[0x687, 0x69a]
    =================================
    0x680: v680(0x1f) = CONST 
    0x682: v682 = LT v680(0x1f), v678
    0x683: v683(0x69a) = CONST 
    0x686: JUMPI v683(0x69a), v682

    Begin block 0x687
    prev=[0x67f], succ=[0x1261d]
    =================================
    0x687: v687(0x100) = CONST 
    0x68c: v68c = SLOAD v630(0x7)
    0x68d: v68d = DIV v68c, v687(0x100)
    0x68e: v68e = MUL v68d, v687(0x100)
    0x690: MSTORE v664, v68e
    0x692: v692(0x20) = CONST 
    0x694: v694 = ADD v692(0x20), v664
    0x696: v696(0x1261d) = CONST 
    0x699: JUMP v696(0x1261d)

    Begin block 0x1261d
    prev=[0x687], succ=[]
    =================================
    0x12624: RETURNPRIVATE v62farg0, v654, v62farg0

    Begin block 0x69a
    prev=[0x67f], succ=[0x6a8]
    =================================
    0x69c: v69c = ADD v664, v678
    0x69f: v69f(0x0) = CONST 
    0x6a1: MSTORE v69f(0x0), v630(0x7)
    0x6a2: v6a2(0x20) = CONST 
    0x6a4: v6a4(0x0) = CONST 
    0x6a6: v6a6 = SHA3 v6a4(0x0), v6a2(0x20)
    0x60a0: v60a0(0x6a8) = CONST 
    0x60c0: JUMP v60a0(0x6a8)

    Begin block 0x6a8
    prev=[0x69a, 0x6a8], succ=[0x6a8, 0x6bc]
    =================================
    0x6a8_0x0: v6a8_0 = PHI v664, v6b4
    0x6a8_0x1: v6a8_1 = PHI v6a6, v6b0
    0x6aa: v6aa = SLOAD v6a8_1
    0x6ac: MSTORE v6a8_0, v6aa
    0x6ae: v6ae(0x1) = CONST 
    0x6b0: v6b0 = ADD v6ae(0x1), v6a8_1
    0x6b2: v6b2(0x20) = CONST 
    0x6b4: v6b4 = ADD v6b2(0x20), v6a8_0
    0x6b7: v6b7 = GT v69c, v6b4
    0x6b8: v6b8(0x6a8) = CONST 
    0x6bb: JUMPI v6b8(0x6a8), v6b7

    Begin block 0x6bc
    prev=[0x6a8], succ=[0x12644]
    =================================
    0x6be: v6be = SUB v6b4, v69c
    0x6bf: v6bf(0x1f) = CONST 
    0x6c1: v6c1 = AND v6bf(0x1f), v6be
    0x6c3: v6c3 = ADD v69c, v6c1
    0x6aa0: v6aa0(0x12644) = CONST 
    0x6ac0: JUMP v6aa0(0x12644)

    Begin block 0x12644
    prev=[0x6bc], succ=[]
    =================================
    0x1264b: RETURNPRIVATE v62farg0, v654, v62farg0

    Begin block 0x125f6
    prev=[0x62f], succ=[]
    =================================
    0x125fd: RETURNPRIVATE v62farg0, v654, v62farg0

}

function 0x6d3(v6d3arg0, v6d3arg1, v6d3arg2) private {
    Begin block 0x6d3
    prev=[], succ=[0x6e0, 0x6e1]
    =================================
    0x6d4: v6d4(0x0) = CONST 
    0x6d8: v6d8 = GT v6d3arg0, v6d3arg1
    0x6d9: v6d9 = ISZERO v6d8
    0x6da: v6da = ISZERO v6d9
    0x6db: v6db = ISZERO v6da
    0x6dc: v6dc(0x6e1) = CONST 
    0x6df: JUMPI v6dc(0x6e1), v6db

    Begin block 0x6e0
    prev=[0x6d3], succ=[]
    =================================
    0x6e0: THROW 

    Begin block 0x6e1
    prev=[0x6d3], succ=[]
    =================================
    0x6e4: v6e4 = SUB v6d3arg1, v6d3arg0
    0x6eb: RETURNPRIVATE v6d3arg2, v6e4

}

function 0x6ec(v6ecarg0, v6ecarg1, v6ecarg2) private {
    Begin block 0x6ec
    prev=[], succ=[0x6fe, 0x70d]
    =================================
    0x6ed: v6ed(0x0) = CONST 
    0x6f2: v6f2 = MUL v6ecarg1, v6ecarg0
    0x6f5: v6f5(0x0) = CONST 
    0x6f8: v6f8 = EQ v6ecarg1, v6f5(0x0)
    0x6fa: v6fa(0x70d) = CONST 
    0x6fd: JUMPI v6fa(0x70d), v6f8

    Begin block 0x6fe
    prev=[0x6ec], succ=[0x709, 0x70a]
    =================================
    0x703: v703 = ISZERO v6ecarg1
    0x704: v704 = ISZERO v703
    0x705: v705(0x70a) = CONST 
    0x708: JUMPI v705(0x70a), v704

    Begin block 0x709
    prev=[0x6fe], succ=[]
    =================================
    0x709: THROW 

    Begin block 0x70a
    prev=[0x6fe], succ=[0x70d]
    =================================
    0x70b: v70b = DIV v6f2, v6ecarg1
    0x70c: v70c = EQ v70b, v6ecarg0
    0x74a0: v74a0(0x70d) = CONST 
    0x74c0: JUMP v74a0(0x70d)

    Begin block 0x70d
    prev=[0x6ec, 0x70a], succ=[0x714, 0x715]
    =================================
    0x70d_0x0: v70d_0 = PHI v6f8, v70c
    0x70e: v70e = ISZERO v70d_0
    0x70f: v70f = ISZERO v70e
    0x710: v710(0x715) = CONST 
    0x713: JUMPI v710(0x715), v70f

    Begin block 0x714
    prev=[0x70d], succ=[]
    =================================
    0x714: THROW 

    Begin block 0x715
    prev=[0x70d], succ=[]
    =================================
    0x71e: RETURNPRIVATE v6ecarg2, v6f2

}

function 0x71f(v71farg0, v71farg1, v71farg2) private {
    Begin block 0x71f
    prev=[], succ=[0x72c, 0x72d]
    =================================
    0x720: v720(0x0) = CONST 
    0x726: v726 = ISZERO v71farg0
    0x727: v727 = ISZERO v726
    0x728: v728(0x72d) = CONST 
    0x72b: JUMPI v728(0x72d), v727

    Begin block 0x72c
    prev=[0x71f], succ=[]
    =================================
    0x72c: THROW 

    Begin block 0x72d
    prev=[0x71f], succ=[]
    =================================
    0x72e: v72e = DIV v71farg1, v71farg0
    0x739: RETURNPRIVATE v71farg2, v72e

}

function 0x73a(v73aarg0, v73aarg1, v73aarg2) private {
    Begin block 0x73a
    prev=[], succ=[0x74d, 0x74e]
    =================================
    0x73b: v73b(0x0) = CONST 
    0x740: v740 = ADD v73aarg1, v73aarg0
    0x745: v745 = LT v740, v73aarg1
    0x746: v746 = ISZERO v745
    0x747: v747 = ISZERO v746
    0x748: v748 = ISZERO v747
    0x749: v749(0x74e) = CONST 
    0x74c: JUMPI v749(0x74e), v748

    Begin block 0x74d
    prev=[0x73a], succ=[]
    =================================
    0x74d: THROW 

    Begin block 0x74e
    prev=[0x73a], succ=[]
    =================================
    0x757: RETURNPRIVATE v73aarg2, v740

}

function 0x758(v758arg0, v758arg1) private {
    Begin block 0x758
    prev=[], succ=[0x76e]
    =================================
    0x75a: v75a(0x7) = CONST 
    0x75e: v75e = MLOAD v758arg0
    0x760: v760(0x20) = CONST 
    0x762: v762 = ADD v760(0x20), v758arg0
    0x764: v764(0x76e) = CONST 
    0x76a: v76a(0x772) = CONST 
    0x76d: v76d_0 = CALLPRIVATE v76a(0x772), v75e, v762, v75a(0x7), v764(0x76e)

    Begin block 0x76e
    prev=[0x758], succ=[]
    =================================
    0x771: RETURNPRIVATE v758arg1

}

function 0x772(v772arg0, v772arg1, v772arg2, v772arg3) private {
    Begin block 0x772
    prev=[], succ=[0x7a3, 0x7b3]
    =================================
    0x775: v775 = SLOAD v772arg2
    0x776: v776(0x1) = CONST 
    0x779: v779(0x1) = CONST 
    0x77b: v77b = AND v779(0x1), v775
    0x77c: v77c = ISZERO v77b
    0x77d: v77d(0x100) = CONST 
    0x780: v780 = MUL v77d(0x100), v77c
    0x781: v781 = SUB v780, v776(0x1)
    0x782: v782 = AND v781, v775
    0x783: v783(0x2) = CONST 
    0x786: v786 = DIV v782, v783(0x2)
    0x788: v788(0x0) = CONST 
    0x78a: MSTORE v788(0x0), v772arg2
    0x78b: v78b(0x20) = CONST 
    0x78d: v78d(0x0) = CONST 
    0x78f: v78f = SHA3 v78d(0x0), v78b(0x20)
    0x791: v791(0x1f) = CONST 
    0x793: v793 = ADD v791(0x1f), v786
    0x794: v794(0x20) = CONST 
    0x797: v797 = DIV v793, v794(0x20)
    0x799: v799 = ADD v78f, v797
    0x79c: v79c(0x1f) = CONST 
    0x79e: v79e = LT v79c(0x1f), v772arg0
    0x79f: v79f(0x7b3) = CONST 
    0x7a2: JUMPI v79f(0x7b3), v79e

    Begin block 0x7a3
    prev=[0x772], succ=[0x7e1]
    =================================
    0x7a4: v7a4 = MLOAD v772arg1
    0x7a5: v7a5(0xff) = CONST 
    0x7a7: v7a7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v7a5(0xff)
    0x7a8: v7a8 = AND v7a7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v7a4
    0x7ab: v7ab = ADD v772arg0, v772arg0
    0x7ac: v7ac = OR v7ab, v7a8
    0x7ae: SSTORE v772arg2, v7ac
    0x7af: v7af(0x7e1) = CONST 
    0x7b2: JUMP v7af(0x7e1)

    Begin block 0x7e1
    prev=[0x7b3, 0x7a3, 0x7e0], succ=[0x7ee]
    =================================
    0x7e1_0x1: v7e1_1 = PHI v78f, v7da
    0x7e5: v7e5(0x7ee) = CONST 
    0x7ea: v7ea(0x7f2) = CONST 
    0x7ed: v7ed_0 = CALLPRIVATE v7ea(0x7f2), v7e1_1, v799, v7e5(0x7ee)

    Begin block 0x7ee
    prev=[0x7e1], succ=[]
    =================================
    0x7f1: RETURNPRIVATE v772arg3, v772arg2

    Begin block 0x7b3
    prev=[0x772], succ=[0x7c2, 0x7e1]
    =================================
    0x7b6: v7b6 = ADD v772arg0, v772arg0
    0x7b7: v7b7(0x1) = CONST 
    0x7b9: v7b9 = ADD v7b7(0x1), v7b6
    0x7bb: SSTORE v772arg2, v7b9
    0x7bd: v7bd = ISZERO v772arg0
    0x7be: v7be(0x7e1) = CONST 
    0x7c1: JUMPI v7be(0x7e1), v7bd

    Begin block 0x7c2
    prev=[0x7b3], succ=[0x7c5]
    =================================
    0x7c4: v7c4 = ADD v772arg1, v772arg0
    0x7ea0: v7ea0(0x7c5) = CONST 
    0x7ec0: JUMP v7ea0(0x7c5)

    Begin block 0x7c5
    prev=[0x7c2, 0x7ce], succ=[0x7ce, 0x7e0]
    =================================
    0x7c5_0x2: v7c5_2 = PHI v7d5, v772arg1
    0x7c8: v7c8 = GT v7c4, v7c5_2
    0x7c9: v7c9 = ISZERO v7c8
    0x7ca: v7ca(0x7e0) = CONST 
    0x7cd: JUMPI v7ca(0x7e0), v7c9

    Begin block 0x7ce
    prev=[0x7c5], succ=[0x7c5]
    =================================
    0x7ce_0x1: v7ce_1 = PHI v78f, v7da
    0x7ce_0x2: v7ce_2 = PHI v7d5, v772arg1
    0x7cf: v7cf = MLOAD v7ce_2
    0x7d1: SSTORE v7ce_1, v7cf
    0x7d3: v7d3(0x20) = CONST 
    0x7d5: v7d5 = ADD v7d3(0x20), v7ce_2
    0x7d8: v7d8(0x1) = CONST 
    0x7da: v7da = ADD v7d8(0x1), v7ce_1
    0x7dc: v7dc(0x7c5) = CONST 
    0x7df: JUMP v7dc(0x7c5)

    Begin block 0x7e0
    prev=[0x7c5], succ=[0x7e1]
    =================================
    0x88a0: v88a0(0x7e1) = CONST 
    0x88c0: JUMP v88a0(0x7e1)

}

function 0x7f2(v7f2arg0, v7f2arg1, v7f2arg2) private {
    Begin block 0x7f2
    prev=[], succ=[0x814]
    =================================
    0x7f3: v7f3(0x814) = CONST 
    0x92a0: v92a0(0x7f8) = CONST 
    0x92c0: v92c0_0 = CALLPRIVATE v92a0(0x7f8), v7f2arg0, v7f2arg1, v7f3(0x814)

    Begin block 0x814
    prev=[0x7f2], succ=[]
    =================================
    0x816: RETURNPRIVATE v7f2arg2, v92c0_0

}

function 0x7f8(v7f8arg0, v7f8arg1, v7f8arg2) private {
    Begin block 0x7f8
    prev=[0x801], succ=[0x801, 0x810]
    =================================
    0x7f8_0x0: v7f8_0 = PHI v80b, v7f8arg0
    0x7fb: v7fb = GT v7f8arg1, v7f8_0
    0x7fc: v7fc = ISZERO v7fb
    0x7fd: v7fd(0x810) = CONST 
    0x800: JUMPI v7fd(0x810), v7fc

    Begin block 0x801
    prev=[0x7f8], succ=[0x7f8]
    =================================
    0x801: v801(0x0) = CONST 
    0x801_0x0: v801_0 = PHI v80b, v7f8arg0
    0x804: v804(0x0) = CONST 
    0x807: SSTORE v801_0, v804(0x0)
    0x809: v809(0x1) = CONST 
    0x80b: v80b = ADD v809(0x1), v801_0
    0x80c: v80c(0x7f8) = CONST 
    0x80f: JUMP v80c(0x7f8)

    Begin block 0x7f8
    prev=[0x801], succ=[0x801, 0x810]
    =================================
    0x7f8_0x0: v7f8_0 = PHI v80b, v7f8arg0
    0x7fb: v7fb = GT v7f8arg1, v7f8_0
    0x7fc: v7fc = ISZERO v7fb
    0x7fd: v7fd(0x810) = CONST 
    0x800: JUMPI v7fd(0x810), v7fc

    Begin block 0x810
    prev=[0x7f8], succ=[]
    =================================
    0x813: RETURNPRIVATE v7f8arg2, v7f8arg1

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

}

function messageCount()() public {
    Begin block 0x88
    prev=[], succ=[0x90, 0x94]
    =================================
    0x89: v89 = CALLVALUE 
    0x8b: v8b = ISZERO v89
    0x8c: v8c(0x94) = CONST 
    0x8f: JUMPI v8c(0x94), v8b

    Begin block 0x90
    prev=[0x88], succ=[]
    =================================
    0x90: v90(0x0) = CONST 
    0x93: REVERT v90(0x0), v90(0x0)

    Begin block 0x94
    prev=[0x88], succ=[0x2b2]
    =================================
    0x96: v96(0x9d) = CONST 
    0x99: v99(0x2b2) = CONST 
    0x9c: JUMP v99(0x2b2)

    Begin block 0x2b2
    prev=[0x94], succ=[0x9d]
    =================================
    0x2b3: v2b3(0x5) = CONST 
    0x2b5: v2b5 = SLOAD v2b3(0x5)
    0x2b7: JUMP v96(0x9d)

    Begin block 0x9d
    prev=[0x2b2], succ=[]
    =================================
    0x9e: v9e(0x40) = CONST 
    0xa0: va0 = MLOAD v9e(0x40)
    0xa4: MSTORE va0, v2b5
    0xa5: va5(0x20) = CONST 
    0xa7: va7 = ADD va5(0x20), va0
    0xab: vab(0x40) = CONST 
    0xad: vad = MLOAD vab(0x40)
    0xb0: vb0 = SUB va7, vad
    0xb2: RETURN vad, vb0

}

function ownerWithdraw()() public {
    Begin block 0xb3
    prev=[], succ=[0xbb, 0xbf]
    =================================
    0xb4: vb4 = CALLVALUE 
    0xb6: vb6 = ISZERO vb4
    0xb7: vb7(0xbf) = CONST 
    0xba: JUMPI vb7(0xbf), vb6

    Begin block 0xbb
    prev=[0xb3], succ=[]
    =================================
    0xbb: vbb(0x0) = CONST 
    0xbe: REVERT vbb(0x0), vbb(0x0)

    Begin block 0xbf
    prev=[0xb3], succ=[0x2b8]
    =================================
    0xc1: vc1(0xc8) = CONST 
    0xc4: vc4(0x2b8) = CONST 
    0xc7: JUMP vc4(0x2b8)

    Begin block 0x2b8
    prev=[0xbf], succ=[0x312, 0x316]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bb: v2bb(0x8) = CONST 
    0x2bd: v2bd(0x0) = CONST 
    0x2c0: v2c0 = SLOAD v2bb(0x8)
    0x2c2: v2c2(0x100) = CONST 
    0x2c5: v2c5(0x1) = EXP v2c2(0x100), v2bd(0x0)
    0x2c7: v2c7 = DIV v2c0, v2c5(0x1)
    0x2c8: v2c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dd: v2dd = AND v2c8(0xffffffffffffffffffffffffffffffffffffffff), v2c7
    0x2de: v2de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f3: v2f3 = AND v2de(0xffffffffffffffffffffffffffffffffffffffff), v2dd
    0x2f4: v2f4 = CALLER 
    0x2f5: v2f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30a: v30a = AND v2f5(0xffffffffffffffffffffffffffffffffffffffff), v2f4
    0x30b: v30b = EQ v30a, v2f3
    0x30c: v30c = ISZERO v30b
    0x30d: v30d = ISZERO v30c
    0x30e: v30e(0x316) = CONST 
    0x311: JUMPI v30e(0x316), v30d

    Begin block 0x312
    prev=[0x2b8], succ=[]
    =================================
    0x312: v312(0x0) = CONST 
    0x315: REVERT v312(0x0), v312(0x0)

    Begin block 0x316
    prev=[0x2b8], succ=[0x382, 0x38b]
    =================================
    0x317: v317(0x6) = CONST 
    0x319: v319 = SLOAD v317(0x6)
    0x31c: v31c(0x0) = CONST 
    0x31e: v31e(0x6) = CONST 
    0x322: SSTORE v31e(0x6), v31c(0x0)
    0x324: v324(0x8) = CONST 
    0x326: v326(0x0) = CONST 
    0x329: v329 = SLOAD v324(0x8)
    0x32b: v32b(0x100) = CONST 
    0x32e: v32e(0x1) = EXP v32b(0x100), v326(0x0)
    0x330: v330 = DIV v329, v32e(0x1)
    0x331: v331(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x346: v346 = AND v331(0xffffffffffffffffffffffffffffffffffffffff), v330
    0x347: v347(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35c: v35c = AND v347(0xffffffffffffffffffffffffffffffffffffffff), v346
    0x35d: v35d(0x8fc) = CONST 
    0x363: v363 = ISZERO v319
    0x364: v364 = MUL v363, v35d(0x8fc)
    0x366: v366(0x40) = CONST 
    0x368: v368 = MLOAD v366(0x40)
    0x369: v369(0x0) = CONST 
    0x36b: v36b(0x40) = CONST 
    0x36d: v36d = MLOAD v36b(0x40)
    0x370: v370 = SUB v368, v36d
    0x375: v375 = CALL v364, v35c, v319, v36d, v370, v36d, v369(0x0)
    0x37b: v37b = ISZERO v375
    0x37d: v37d = ISZERO v37b
    0x37e: v37e(0x38b) = CONST 
    0x381: JUMPI v37e(0x38b), v37d

    Begin block 0x382
    prev=[0x316], succ=[]
    =================================
    0x382: v382 = RETURNDATASIZE 
    0x383: v383(0x0) = CONST 
    0x386: RETURNDATACOPY v383(0x0), v383(0x0), v382
    0x387: v387 = RETURNDATASIZE 
    0x388: v388(0x0) = CONST 
    0x38a: REVERT v388(0x0), v387

    Begin block 0x38b
    prev=[0x316], succ=[0xc8]
    =================================
    0x38d: v38d(0x62c4d87fd9bf9ee16a3ae58a937764a513b3c04e3622c1d13cc2e70dc19f423e) = CONST 
    0x3af: v3af(0x40) = CONST 
    0x3b1: v3b1 = MLOAD v3af(0x40)
    0x3b5: MSTORE v3b1, v319
    0x3b6: v3b6(0x20) = CONST 
    0x3b8: v3b8 = ADD v3b6(0x20), v3b1
    0x3bc: v3bc(0x40) = CONST 
    0x3be: v3be = MLOAD v3bc(0x40)
    0x3c1: v3c1 = SUB v3b8, v3be
    0x3c3: LOG1 v3be, v3c1, v38d(0x62c4d87fd9bf9ee16a3ae58a937764a513b3c04e3622c1d13cc2e70dc19f423e)
    0x3c5: JUMP vc1(0xc8)

    Begin block 0xc8
    prev=[0x38b], succ=[]
    =================================
    0xc9: STOP 

}

function buyMessage(string)() public {
    Begin block 0xca
    prev=[], succ=[0x3c6]
    =================================
    0xcb: vcb(0x124) = CONST 
    0xce: vce(0x4) = CONST 
    0xd1: vd1 = CALLDATASIZE 
    0xd2: vd2 = SUB vd1, vce(0x4)
    0xd4: vd4 = ADD vce(0x4), vd2
    0xd8: vd8 = CALLDATALOAD vce(0x4)
    0xda: vda(0x20) = CONST 
    0xdc: vdc(0x24) = ADD vda(0x20), vce(0x4)
    0xdf: vdf = ADD vce(0x4), vd8
    0xe1: ve1 = CALLDATALOAD vdf
    0xe3: ve3(0x20) = CONST 
    0xe5: ve5 = ADD ve3(0x20), vdf
    0xe9: ve9(0x1f) = CONST 
    0xeb: veb = ADD ve9(0x1f), ve1
    0xec: vec(0x20) = CONST 
    0xf0: vf0 = DIV veb, vec(0x20)
    0xf1: vf1 = MUL vf0, vec(0x20)
    0xf2: vf2(0x20) = CONST 
    0xf4: vf4 = ADD vf2(0x20), vf1
    0xf5: vf5(0x40) = CONST 
    0xf7: vf7 = MLOAD vf5(0x40)
    0xfa: vfa = ADD vf7, vf4
    0xfb: vfb(0x40) = CONST 
    0xfd: MSTORE vfb(0x40), vfa
    0x105: MSTORE vf7, ve1
    0x106: v106(0x20) = CONST 
    0x108: v108 = ADD v106(0x20), vf7
    0x10e: CALLDATACOPY v108, ve5, ve1
    0x110: v110 = ADD v108, ve1
    0x120: v120(0x3c6) = CONST 
    0x123: JUMP v120(0x3c6)

    Begin block 0x3c6
    prev=[0xca], succ=[0x3d8, 0x3dc]
    =================================
    0x3c7: v3c7(0x0) = CONST 
    0x3ca: v3ca(0x0) = CONST 
    0x3cc: v3cc(0x1) = CONST 
    0x3ce: v3ce = SLOAD v3cc(0x1)
    0x3cf: v3cf = CALLVALUE 
    0x3d0: v3d0 = LT v3cf, v3ce
    0x3d1: v3d1 = ISZERO v3d0
    0x3d2: v3d2 = ISZERO v3d1
    0x3d3: v3d3 = ISZERO v3d2
    0x3d4: v3d4(0x3dc) = CONST 
    0x3d7: JUMPI v3d4(0x3dc), v3d3

    Begin block 0x3d8
    prev=[0x3c6], succ=[]
    =================================
    0x3d8: v3d8(0x0) = CONST 
    0x3db: REVERT v3d8(0x0), v3d8(0x0)

    Begin block 0x3dc
    prev=[0x3c6], succ=[0x3ee, 0x41c]
    =================================
    0x3dd: v3dd(0x2386f26fc10000) = CONST 
    0x3e5: v3e5(0x1) = CONST 
    0x3e7: v3e7 = SLOAD v3e5(0x1)
    0x3e8: v3e8 = GT v3e7, v3dd(0x2386f26fc10000)
    0x3e9: v3e9 = ISZERO v3e8
    0x3ea: v3ea(0x41c) = CONST 
    0x3ed: JUMPI v3ea(0x41c), v3e9

    Begin block 0x3ee
    prev=[0x3dc], succ=[0x3fb]
    =================================
    0x3ee: v3ee(0x3fb) = CONST 
    0x3f1: v3f1(0x1) = CONST 
    0x3f3: v3f3 = SLOAD v3f1(0x1)
    0x3f4: v3f4(0x2) = CONST 
    0x3f6: v3f6 = SLOAD v3f4(0x2)
    0x3f7: v3f7(0x6d3) = CONST 
    0x3fa: v3fa_0 = CALLPRIVATE v3f7(0x6d3), v3f6, v3f3, v3ee(0x3fb)

    Begin block 0x3fb
    prev=[0x3ee], succ=[0x40b]
    =================================
    0x3fe: v3fe(0x412) = CONST 
    0x401: v401(0x40b) = CONST 
    0x405: v405(0x32) = CONST 
    0x407: v407(0x6ec) = CONST 
    0x40a: v40a_0 = CALLPRIVATE v407(0x6ec), v405(0x32), v3fa_0, v401(0x40b)

    Begin block 0x40b
    prev=[0x3fb], succ=[0x412]
    =================================
    0x40c: v40c(0x64) = CONST 
    0x40e: v40e(0x71f) = CONST 
    0x411: v411_0 = CALLPRIVATE v40e(0x71f), v40c(0x64), v40a_0, v3fe(0x412)

    Begin block 0x412
    prev=[0x40b], succ=[0x434]
    =================================
    0x418: v418(0x434) = CONST 
    0x41b: JUMP v418(0x434)

    Begin block 0x434
    prev=[0x412, 0x42a], succ=[0x440]
    =================================
    0x434_0x2: v434_2 = PHI v429_0, v411_0
    0x435: v435(0x440) = CONST 
    0x438: v438(0x6) = CONST 
    0x43a: v43a = SLOAD v438(0x6)
    0x43c: v43c(0x73a) = CONST 
    0x43f: v43f_0 = CALLPRIVATE v43c(0x73a), v434_2, v43a, v435(0x440)

    Begin block 0x440
    prev=[0x434], succ=[0x458, 0x4c4]
    =================================
    0x441: v441(0x6) = CONST 
    0x445: SSTORE v441(0x6), v43f_0
    0x447: v447(0x2386f26fc10000) = CONST 
    0x44f: v44f(0x1) = CONST 
    0x451: v451 = SLOAD v44f(0x1)
    0x452: v452 = GT v451, v447(0x2386f26fc10000)
    0x453: v453 = ISZERO v452
    0x454: v454(0x4c4) = CONST 
    0x457: JUMPI v454(0x4c4), v453

    Begin block 0x458
    prev=[0x440], succ=[0x4b9, 0x4c2]
    =================================
    0x458: v458(0x0) = CONST 
    0x458_0x1: v458_1 = PHI v430(0x0), v411_0
    0x45c: v45c = SLOAD v458(0x0)
    0x45e: v45e(0x100) = CONST 
    0x461: v461(0x1) = EXP v45e(0x100), v458(0x0)
    0x463: v463 = DIV v45c, v461(0x1)
    0x464: v464(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x479: v479 = AND v464(0xffffffffffffffffffffffffffffffffffffffff), v463
    0x47a: v47a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48f: v48f = AND v47a(0xffffffffffffffffffffffffffffffffffffffff), v479
    0x490: v490(0x8fc) = CONST 
    0x493: v493(0x2) = CONST 
    0x495: v495 = SLOAD v493(0x2)
    0x497: v497 = ADD v458_1, v495
    0x49a: v49a = ISZERO v497
    0x49b: v49b = MUL v49a, v490(0x8fc)
    0x49d: v49d(0x40) = CONST 
    0x49f: v49f = MLOAD v49d(0x40)
    0x4a0: v4a0(0x0) = CONST 
    0x4a2: v4a2(0x40) = CONST 
    0x4a4: v4a4 = MLOAD v4a2(0x40)
    0x4a7: v4a7 = SUB v49f, v4a4
    0x4ac: v4ac = CALL v49b, v48f, v497, v4a4, v4a7, v4a4, v4a0(0x0)
    0x4b2: v4b2 = ISZERO v4ac
    0x4b4: v4b4 = ISZERO v4b2
    0x4b5: v4b5(0x4c2) = CONST 
    0x4b8: JUMPI v4b5(0x4c2), v4b4

    Begin block 0x4b9
    prev=[0x458], succ=[]
    =================================
    0x4b9: v4b9 = RETURNDATASIZE 
    0x4ba: v4ba(0x0) = CONST 
    0x4bd: RETURNDATACOPY v4ba(0x0), v4ba(0x0), v4b9
    0x4be: v4be = RETURNDATASIZE 
    0x4bf: v4bf(0x0) = CONST 
    0x4c1: REVERT v4bf(0x0), v4be

    Begin block 0x4c2
    prev=[0x458], succ=[0x4c4]
    =================================
    0x42a0: v42a0(0x4c4) = CONST 
    0x42c0: JUMP v42a0(0x4c4)

    Begin block 0x4c4
    prev=[0x440, 0x4c2], succ=[0x4dd]
    =================================
    0x4c5: v4c5(0x1) = CONST 
    0x4c7: v4c7 = SLOAD v4c5(0x1)
    0x4c8: v4c8(0x2) = CONST 
    0x4cc: SSTORE v4c8(0x2), v4c7
    0x4ce: v4ce(0x4e4) = CONST 
    0x4d1: v4d1(0x4dd) = CONST 
    0x4d4: v4d4(0x7d) = CONST 
    0x4d6: v4d6(0x1) = CONST 
    0x4d8: v4d8 = SLOAD v4d6(0x1)
    0x4d9: v4d9(0x6ec) = CONST 
    0x4dc: v4dc_0 = CALLPRIVATE v4d9(0x6ec), v4d8, v4d4(0x7d), v4d1(0x4dd)

    Begin block 0x4dd
    prev=[0x4c4], succ=[0x4e4]
    =================================
    0x4de: v4de(0x64) = CONST 
    0x4e0: v4e0(0x71f) = CONST 
    0x4e3: v4e3_0 = CALLPRIVATE v4e0(0x71f), v4de(0x64), v4dc_0, v4ce(0x4e4)

    Begin block 0x4e4
    prev=[0x4dd], succ=[0x533]
    =================================
    0x4e5: v4e5(0x1) = CONST 
    0x4e9: SSTORE v4e5(0x1), v4e3_0
    0x4eb: v4eb = CALLER 
    0x4ec: v4ec(0x0) = CONST 
    0x4ef: v4ef(0x100) = CONST 
    0x4f2: v4f2(0x1) = EXP v4ef(0x100), v4ec(0x0)
    0x4f4: v4f4 = SLOAD v4ec(0x0)
    0x4f6: v4f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50b: v50b(0xffffffffffffffffffffffffffffffffffffffff) = MUL v4f6(0xffffffffffffffffffffffffffffffffffffffff), v4f2(0x1)
    0x50c: v50c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v50b(0xffffffffffffffffffffffffffffffffffffffff)
    0x50d: v50d = AND v50c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v4f4
    0x510: v510(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x525: v525 = AND v510(0xffffffffffffffffffffffffffffffffffffffff), v4eb
    0x526: v526 = MUL v525, v4f2(0x1)
    0x527: v527 = OR v526, v50d
    0x529: SSTORE v4ec(0x0), v527
    0x52b: v52b(0x533) = CONST 
    0x52f: v52f(0x758) = CONST 
    0x532: CALLPRIVATE v52f(0x758), vf7, v52b(0x533)

    Begin block 0x533
    prev=[0x4e4], succ=[0x55c]
    =================================
    0x535: v535(0x4) = CONST 
    0x537: v537(0x0) = CONST 
    0x539: v539(0x5) = CONST 
    0x53b: v53b = SLOAD v539(0x5)
    0x53d: MSTORE v537(0x0), v53b
    0x53e: v53e(0x20) = CONST 
    0x540: v540(0x20) = ADD v53e(0x20), v537(0x0)
    0x543: MSTORE v540(0x20), v535(0x4)
    0x544: v544(0x20) = CONST 
    0x546: v546(0x40) = ADD v544(0x20), v540(0x20)
    0x547: v547(0x0) = CONST 
    0x549: v549 = SHA3 v547(0x0), v546(0x40)
    0x54c: v54c = MLOAD vf7
    0x54e: v54e(0x20) = CONST 
    0x550: v550 = ADD v54e(0x20), vf7
    0x552: v552(0x55c) = CONST 
    0x558: v558(0x772) = CONST 
    0x55b: v55b_0 = CALLPRIVATE v558(0x772), v54c, v550, v549, v552(0x55c)

    Begin block 0x55c
    prev=[0x533], succ=[0x124]
    =================================
    0x55e: v55e(0x1) = CONST 
    0x560: v560(0x5) = CONST 
    0x562: v562(0x0) = CONST 
    0x566: v566 = SLOAD v560(0x5)
    0x567: v567 = ADD v566, v55e(0x1)
    0x56d: SSTORE v560(0x5), v567
    0x573: JUMP vcb(0x124)

    Begin block 0x124
    prev=[0x55c], succ=[]
    =================================
    0x125: STOP 

    Begin block 0x41c
    prev=[0x3dc], succ=[0x42a]
    =================================
    0x41d: v41d(0x42a) = CONST 
    0x420: v420(0x1) = CONST 
    0x422: v422 = SLOAD v420(0x1)
    0x423: v423(0x2) = CONST 
    0x425: v425 = SLOAD v423(0x2)
    0x426: v426(0x6d3) = CONST 
    0x429: v429_0 = CALLPRIVATE v426(0x6d3), v425, v422, v41d(0x42a)

    Begin block 0x42a
    prev=[0x41c], succ=[0x434]
    =================================
    0x430: v430(0x0) = CONST 
    0x38a0: v38a0(0x434) = CONST 
    0x38c0: JUMP v38a0(0x434)

}

