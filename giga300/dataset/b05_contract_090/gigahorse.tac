// ---- Gigahorse recovered facts ----
// Contract: b05_contract_090
// Public functions (16):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changePhaseToICO()  [0xa0ad04c0]
//   changePhaseToPreICO2()  [0x6ba4fadb]
//   changeTokenPrice(uint256,uint256,uint256)  [0x47eb86f1]
//   currentPhase()  [0x55ad42e]
//   decimals()  [0x313ce567]
//   finalize()  [0x4bb278f3]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   tokenCreationCap()  [0x6f7920fd]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (7 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0xe4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0xe4) = CONST 
    0xa: JUMPI v7(0xe4), v6

    Begin block 0xb
    prev=[0x0], succ=[0x3f, 0x96ba4]
    =================================
    0xb: vb(0x0) = CONST 
    0xd: vd = CALLDATALOAD vb(0x0)
    0xe: ve(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d: v2d = DIV vd, ve(0x100000000000000000000000000000000000000000000000000000000)
    0x2e: v2e(0xffffffff) = CONST 
    0x33: v33 = AND v2e(0xffffffff), v2d
    0x35: v35(0x55ad42e) = CONST 
    0x3a: v3a = EQ v35(0x55ad42e), v33
    0x8d5a4: v8d5a4(0x96ba4) = CONST 
    0x8d5c4: JUMPI v8d5a4(0x96ba4), v3a

    Begin block 0x3f
    prev=[0xb], succ=[0x4a, 0x975a4]
    =================================
    0x40: v40(0x6fdde03) = CONST 
    0x45: v45 = EQ v40(0x6fdde03), v33
    0x8dfa4: v8dfa4(0x975a4) = CONST 
    0x8dfc4: JUMPI v8dfa4(0x975a4), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x97fa4]
    =================================
    0x4b: v4b(0x95ea7b3) = CONST 
    0x50: v50 = EQ v4b(0x95ea7b3), v33
    0x8e9a4: v8e9a4(0x97fa4) = CONST 
    0x8e9c4: JUMPI v8e9a4(0x97fa4), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x989a4]
    =================================
    0x56: v56(0x18160ddd) = CONST 
    0x5b: v5b = EQ v56(0x18160ddd), v33
    0x8f3a4: v8f3a4(0x989a4) = CONST 
    0x8f3c4: JUMPI v8f3a4(0x989a4), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x993a4]
    =================================
    0x61: v61(0x23b872dd) = CONST 
    0x66: v66 = EQ v61(0x23b872dd), v33
    0x8fda4: v8fda4(0x993a4) = CONST 
    0x8fdc4: JUMPI v8fda4(0x993a4), v66

    Begin block 0x6b
    prev=[0x60], succ=[0x76, 0x99da4]
    =================================
    0x6c: v6c(0x313ce567) = CONST 
    0x71: v71 = EQ v6c(0x313ce567), v33
    0x907a4: v907a4(0x99da4) = CONST 
    0x907c4: JUMPI v907a4(0x99da4), v71

    Begin block 0x76
    prev=[0x6b], succ=[0x81, 0x9a7a4]
    =================================
    0x77: v77(0x47eb86f1) = CONST 
    0x7c: v7c = EQ v77(0x47eb86f1), v33
    0x911a4: v911a4(0x9a7a4) = CONST 
    0x911c4: JUMPI v911a4(0x9a7a4), v7c

    Begin block 0x81
    prev=[0x76], succ=[0x8c, 0x9b1a4]
    =================================
    0x82: v82(0x4bb278f3) = CONST 
    0x87: v87 = EQ v82(0x4bb278f3), v33
    0x91ba4: v91ba4(0x9b1a4) = CONST 
    0x91bc4: JUMPI v91ba4(0x9b1a4), v87

    Begin block 0x8c
    prev=[0x81], succ=[0x97, 0x9bba4]
    =================================
    0x8d: v8d(0x6ba4fadb) = CONST 
    0x92: v92 = EQ v8d(0x6ba4fadb), v33
    0x925a4: v925a4(0x9bba4) = CONST 
    0x925c4: JUMPI v925a4(0x9bba4), v92

    Begin block 0x97
    prev=[0x8c], succ=[0xa2, 0x9c5a4]
    =================================
    0x98: v98(0x6f7920fd) = CONST 
    0x9d: v9d = EQ v98(0x6f7920fd), v33
    0x92fa4: v92fa4(0x9c5a4) = CONST 
    0x92fc4: JUMPI v92fa4(0x9c5a4), v9d

    Begin block 0xa2
    prev=[0x97], succ=[0xad, 0x9cfa4]
    =================================
    0xa3: va3(0x70a08231) = CONST 
    0xa8: va8 = EQ va3(0x70a08231), v33
    0x939a4: v939a4(0x9cfa4) = CONST 
    0x939c4: JUMPI v939a4(0x9cfa4), va8

    Begin block 0xad
    prev=[0xa2], succ=[0xb8, 0x9d9a4]
    =================================
    0xae: vae(0x8da5cb5b) = CONST 
    0xb3: vb3 = EQ vae(0x8da5cb5b), v33
    0x943a4: v943a4(0x9d9a4) = CONST 
    0x943c4: JUMPI v943a4(0x9d9a4), vb3

    Begin block 0xb8
    prev=[0xad], succ=[0xc3, 0x9e3a4]
    =================================
    0xb9: vb9(0x95d89b41) = CONST 
    0xbe: vbe = EQ vb9(0x95d89b41), v33
    0x94da4: v94da4(0x9e3a4) = CONST 
    0x94dc4: JUMPI v94da4(0x9e3a4), vbe

    Begin block 0xc3
    prev=[0xb8], succ=[0xce, 0x9eda4]
    =================================
    0xc4: vc4(0xa0ad04c0) = CONST 
    0xc9: vc9 = EQ vc4(0xa0ad04c0), v33
    0x957a4: v957a4(0x9eda4) = CONST 
    0x957c4: JUMPI v957a4(0x9eda4), vc9

    Begin block 0xce
    prev=[0xc3], succ=[0xd9, 0x9f7a4]
    =================================
    0xcf: vcf(0xa9059cbb) = CONST 
    0xd4: vd4 = EQ vcf(0xa9059cbb), v33
    0x961a4: v961a4(0x9f7a4) = CONST 
    0x961c4: JUMPI v961a4(0x9f7a4), vd4

    Begin block 0xd9
    prev=[0xce], succ=[0xe4, 0xa01a4]
    =================================
    0xda: vda(0xdd62ed3e) = CONST 
    0xdf: vdf = EQ vda(0xdd62ed3e), v33
    0x8cba4: v8cba4(0xa01a4) = CONST 
    0x8cbc4: JUMPI v8cba4(0xa01a4), vdf

    Begin block 0xe4
    prev=[0x0, 0xd9], succ=[0xe5]
    =================================
    0x2274: v2274(0xe5) = CONST 
    0x2294: JUMP v2274(0xe5)

    Begin block 0xe5
    prev=[0xe4], succ=[0xed]
    =================================
    0xe6: ve6(0xed) = CONST 
    0xe9: ve9(0x5cf) = CONST 
    0xec: CALLPRIVATE ve9(0x5cf), ve6(0xed)

    Begin block 0xed
    prev=[0xe5], succ=[0xee]
    =================================
    0x2c74: v2c74(0xee) = CONST 
    0x2c94: JUMP v2c74(0xee)

    Begin block 0xee
    prev=[0xed], succ=[]
    =================================
    0xef: STOP 

    Begin block 0xa01a4
    prev=[0xd9], succ=[]
    =================================
    0xa01c4: va01c4(0x563) = CONST 
    0xa01e4: CALLPRIVATE va01c4(0x563)

    Begin block 0x9f7a4
    prev=[0xce], succ=[]
    =================================
    0x9f7c4: v9f7c4(0x509) = CONST 
    0x9f7e4: CALLPRIVATE v9f7c4(0x509)

    Begin block 0x9eda4
    prev=[0xc3], succ=[]
    =================================
    0x9edc4: v9edc4(0x4dc) = CONST 
    0x9ede4: CALLPRIVATE v9edc4(0x4dc)

    Begin block 0x9e3a4
    prev=[0xb8], succ=[]
    =================================
    0x9e3c4: v9e3c4(0x44d) = CONST 
    0x9e3e4: CALLPRIVATE v9e3c4(0x44d)

    Begin block 0x9d9a4
    prev=[0xad], succ=[]
    =================================
    0x9d9c4: v9d9c4(0x3f8) = CONST 
    0x9d9e4: CALLPRIVATE v9d9c4(0x3f8)

    Begin block 0x9cfa4
    prev=[0xa2], succ=[]
    =================================
    0x9cfc4: v9cfc4(0x3ab) = CONST 
    0x9cfe4: CALLPRIVATE v9cfc4(0x3ab)

    Begin block 0x9c5a4
    prev=[0x97], succ=[]
    =================================
    0x9c5c4: v9c5c4(0x382) = CONST 
    0x9c5e4: CALLPRIVATE v9c5c4(0x382)

    Begin block 0x9bba4
    prev=[0x8c], succ=[]
    =================================
    0x9bbc4: v9bbc4(0x355) = CONST 
    0x9bbe4: CALLPRIVATE v9bbc4(0x355)

    Begin block 0x9b1a4
    prev=[0x81], succ=[]
    =================================
    0x9b1c4: v9b1c4(0x328) = CONST 
    0x9b1e4: CALLPRIVATE v9b1c4(0x328)

    Begin block 0x9a7a4
    prev=[0x76], succ=[]
    =================================
    0x9a7c4: v9a7c4(0x2db) = CONST 
    0x9a7e4: CALLPRIVATE v9a7c4(0x2db)

    Begin block 0x99da4
    prev=[0x6b], succ=[]
    =================================
    0x99dc4: v99dc4(0x2b2) = CONST 
    0x99de4: CALLPRIVATE v99dc4(0x2b2)

    Begin block 0x993a4
    prev=[0x60], succ=[]
    =================================
    0x993c4: v993c4(0x239) = CONST 
    0x993e4: CALLPRIVATE v993c4(0x239)

    Begin block 0x989a4
    prev=[0x55], succ=[]
    =================================
    0x989c4: v989c4(0x210) = CONST 
    0x989e4: CALLPRIVATE v989c4(0x210)

    Begin block 0x97fa4
    prev=[0x4a], succ=[]
    =================================
    0x97fc4: v97fc4(0x1b6) = CONST 
    0x97fe4: CALLPRIVATE v97fc4(0x1b6)

    Begin block 0x975a4
    prev=[0x3f], succ=[]
    =================================
    0x975c4: v975c4(0x127) = CONST 
    0x975e4: CALLPRIVATE v975c4(0x127)

    Begin block 0x96ba4
    prev=[0xb], succ=[]
    =================================
    0x96bc4: v96bc4(0xf0) = CONST 
    0x96be4: CALLPRIVATE v96bc4(0xf0)

}

function 0x1092(v1092arg0, v1092arg1, v1092arg2) private {
    Begin block 0x1092
    prev=[], succ=[0x10a0, 0x10a1]
    =================================
    0x1093: v1093(0x0) = CONST 
    0x1096: v1096(0x0) = CONST 
    0x1099: v1099 = GT v1092arg0, v1096(0x0)
    0x109a: v109a = ISZERO v1099
    0x109b: v109b = ISZERO v109a
    0x109c: v109c(0x10a1) = CONST 
    0x109f: JUMPI v109c(0x10a1), v109b

    Begin block 0x10a0
    prev=[0x1092], succ=[]
    =================================
    0x10a0: THROW 

    Begin block 0x10a1
    prev=[0x1092], succ=[0x10ab, 0x10ac]
    =================================
    0x10a5: v10a5 = ISZERO v1092arg0
    0x10a6: v10a6 = ISZERO v10a5
    0x10a7: v10a7(0x10ac) = CONST 
    0x10aa: JUMPI v10a7(0x10ac), v10a6

    Begin block 0x10ab
    prev=[0x10a1], succ=[]
    =================================
    0x10ab: THROW 

    Begin block 0x10ac
    prev=[0x10a1], succ=[0x10b9, 0x10ba]
    =================================
    0x10ad: v10ad = DIV v1092arg1, v1092arg0
    0x10b3: v10b3 = ISZERO v1092arg0
    0x10b4: v10b4 = ISZERO v10b3
    0x10b5: v10b5(0x10ba) = CONST 
    0x10b8: JUMPI v10b5(0x10ba), v10b4

    Begin block 0x10b9
    prev=[0x10ac], succ=[]
    =================================
    0x10b9: THROW 

    Begin block 0x10ba
    prev=[0x10ac], succ=[0x10c8, 0x10c9]
    =================================
    0x10bb: v10bb = MOD v1092arg1, v1092arg0
    0x10be: v10be = MUL v1092arg0, v10ad
    0x10bf: v10bf = ADD v10be, v10bb
    0x10c1: v10c1 = EQ v1092arg1, v10bf
    0x10c2: v10c2 = ISZERO v10c1
    0x10c3: v10c3 = ISZERO v10c2
    0x10c4: v10c4(0x10c9) = CONST 
    0x10c7: JUMPI v10c4(0x10c9), v10c3

    Begin block 0x10c8
    prev=[0x10ba], succ=[]
    =================================
    0x10c8: THROW 

    Begin block 0x10c9
    prev=[0x10ba], succ=[0x10cd]
    =================================
    0x16c74: v16c74(0x10cd) = CONST 
    0x16c94: JUMP v16c74(0x10cd)

    Begin block 0x10cd
    prev=[0x10c9], succ=[]
    =================================
    0x10d3: RETURNPRIVATE v1092arg2, v10ad

}

function 0x10d4(v10d4arg0, v10d4arg1, v10d4arg2) private {
    Begin block 0x10d4
    prev=[], succ=[0x10e7, 0x10ec]
    =================================
    0x10d5: v10d5(0x0) = CONST 
    0x10da: v10da = ADD v10d4arg1, v10d4arg0
    0x10df: v10df = LT v10da, v10d4arg1
    0x10e0: v10e0 = ISZERO v10df
    0x10e2: v10e2 = ISZERO v10e0
    0x10e3: v10e3(0x10ec) = CONST 
    0x10e6: JUMPI v10e3(0x10ec), v10e2

    Begin block 0x10e7
    prev=[0x10d4], succ=[0x10ec]
    =================================
    0x10ea: v10ea = LT v10da, v10d4arg0
    0x10eb: v10eb = ISZERO v10ea
    0x17674: v17674(0x10ec) = CONST 
    0x17694: JUMP v17674(0x10ec)

    Begin block 0x10ec
    prev=[0x10d4, 0x10e7], succ=[0x10f3, 0x10f4]
    =================================
    0x10ec_0x0: v10ec_0 = PHI v10e0, v10eb
    0x10ed: v10ed = ISZERO v10ec_0
    0x10ee: v10ee = ISZERO v10ed
    0x10ef: v10ef(0x10f4) = CONST 
    0x10f2: JUMPI v10ef(0x10f4), v10ee

    Begin block 0x10f3
    prev=[0x10ec], succ=[]
    =================================
    0x10f3: THROW 

    Begin block 0x10f4
    prev=[0x10ec], succ=[0x10f8]
    =================================
    0x18074: v18074(0x10f8) = CONST 
    0x18094: JUMP v18074(0x10f8)

    Begin block 0x10f8
    prev=[0x10f4], succ=[]
    =================================
    0x10fe: RETURNPRIVATE v10d4arg2, v10da

}

function name()() public {
    Begin block 0x127
    prev=[], succ=[0x12e, 0x132]
    =================================
    0x128: v128 = CALLVALUE 
    0x129: v129 = ISZERO v128
    0x12a: v12a(0x132) = CONST 
    0x12d: JUMPI v12a(0x132), v129

    Begin block 0x12e
    prev=[0x127], succ=[]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: REVERT v12e(0x0), v12e(0x0)

    Begin block 0x132
    prev=[0x127], succ=[0x71f]
    =================================
    0x133: v133(0x13a) = CONST 
    0x136: v136(0x71f) = CONST 
    0x139: JUMP v136(0x71f)

    Begin block 0x71f
    prev=[0x132], succ=[0x13a]
    =================================
    0x720: v720(0x40) = CONST 
    0x723: v723 = MLOAD v720(0x40)
    0x726: v726 = ADD v723, v720(0x40)
    0x727: v727(0x40) = CONST 
    0x729: MSTORE v727(0x40), v726
    0x72b: v72b(0xb) = CONST 
    0x72e: MSTORE v723, v72b(0xb)
    0x72f: v72f(0x20) = CONST 
    0x731: v731 = ADD v72f(0x20), v723
    0x732: v732(0x4d6f6e646f20546f6b656e000000000000000000000000000000000000000000) = CONST 
    0x754: MSTORE v731, v732(0x4d6f6e646f20546f6b656e000000000000000000000000000000000000000000)
    0x757: JUMP v133(0x13a)

    Begin block 0x13a
    prev=[0x71f], succ=[0x15f]
    =================================
    0x13b: v13b(0x40) = CONST 
    0x13d: v13d = MLOAD v13b(0x40)
    0x140: v140(0x20) = CONST 
    0x142: v142 = ADD v140(0x20), v13d
    0x145: v145 = SUB v142, v13d
    0x147: MSTORE v13d, v145
    0x14b: v14b = MLOAD v723
    0x14d: MSTORE v142, v14b
    0x14e: v14e(0x20) = CONST 
    0x150: v150 = ADD v14e(0x20), v142
    0x154: v154 = MLOAD v723
    0x156: v156(0x20) = CONST 
    0x158: v158 = ADD v156(0x20), v723
    0x15d: v15d(0x0) = CONST 
    0x3674: v3674(0x15f) = CONST 
    0x3694: JUMP v3674(0x15f)

    Begin block 0x15f
    prev=[0x13a, 0x170], succ=[0x168, 0x17b]
    =================================
    0x15f_0x0: v15f_0 = PHI v15d(0x0), v174
    0x162: v162 = LT v15f_0, v154
    0x163: v163 = ISZERO v162
    0x164: v164(0x17b) = CONST 
    0x167: JUMPI v164(0x17b), v163

    Begin block 0x168
    prev=[0x15f], succ=[0x170]
    =================================
    0x168_0x0: v168_0 = PHI v15d(0x0), v174
    0x16a: v16a = ADD v158, v168_0
    0x16b: v16b = MLOAD v16a
    0x16e: v16e = ADD v150, v168_0
    0x16f: MSTORE v16e, v16b
    0x4074: v4074(0x170) = CONST 
    0x4094: JUMP v4074(0x170)

    Begin block 0x170
    prev=[0x168], succ=[0x15f]
    =================================
    0x170_0x0: v170_0 = PHI v15d(0x0), v174
    0x171: v171(0x20) = CONST 
    0x174: v174 = ADD v170_0, v171(0x20)
    0x177: v177(0x15f) = CONST 
    0x17a: JUMP v177(0x15f)

    Begin block 0x17b
    prev=[0x15f], succ=[0x18f, 0x1a8]
    =================================
    0x184: v184 = ADD v154, v150
    0x186: v186(0x1f) = CONST 
    0x188: v188 = AND v186(0x1f), v154
    0x18a: v18a = ISZERO v188
    0x18b: v18b(0x1a8) = CONST 
    0x18e: JUMPI v18b(0x1a8), v18a

    Begin block 0x18f
    prev=[0x17b], succ=[0x1a8]
    =================================
    0x191: v191 = SUB v184, v188
    0x193: v193 = MLOAD v191
    0x194: v194(0x1) = CONST 
    0x197: v197(0x20) = CONST 
    0x199: v199 = SUB v197(0x20), v188
    0x19a: v19a(0x100) = CONST 
    0x19d: v19d = EXP v19a(0x100), v199
    0x19e: v19e = SUB v19d, v194(0x1)
    0x19f: v19f = NOT v19e
    0x1a0: v1a0 = AND v19f, v193
    0x1a2: MSTORE v191, v1a0
    0x1a3: v1a3(0x20) = CONST 
    0x1a5: v1a5 = ADD v1a3(0x20), v191
    0x4a74: v4a74(0x1a8) = CONST 
    0x4a94: JUMP v4a74(0x1a8)

    Begin block 0x1a8
    prev=[0x17b, 0x18f], succ=[]
    =================================
    0x1a8_0x1: v1a8_1 = PHI v184, v1a5
    0x1ae: v1ae(0x40) = CONST 
    0x1b0: v1b0 = MLOAD v1ae(0x40)
    0x1b3: v1b3 = SUB v1a8_1, v1b0
    0x1b5: RETURN v1b0, v1b3

}

function approve(address,uint256)() public {
    Begin block 0x1b6
    prev=[], succ=[0x1bd, 0x1c1]
    =================================
    0x1b7: v1b7 = CALLVALUE 
    0x1b8: v1b8 = ISZERO v1b7
    0x1b9: v1b9(0x1c1) = CONST 
    0x1bc: JUMPI v1b9(0x1c1), v1b8

    Begin block 0x1bd
    prev=[0x1b6], succ=[]
    =================================
    0x1bd: v1bd(0x0) = CONST 
    0x1c0: REVERT v1bd(0x0), v1bd(0x0)

    Begin block 0x1c1
    prev=[0x1b6], succ=[0x1f6]
    =================================
    0x1c2: v1c2(0x1f6) = CONST 
    0x1c5: v1c5(0x4) = CONST 
    0x1c9: v1c9 = CALLDATALOAD v1c5(0x4)
    0x1ca: v1ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1df: v1df = AND v1ca(0xffffffffffffffffffffffffffffffffffffffff), v1c9
    0x1e1: v1e1(0x20) = CONST 
    0x1e3: v1e3(0x24) = ADD v1e1(0x20), v1c5(0x4)
    0x1e8: v1e8 = CALLDATALOAD v1e3(0x24)
    0x1ea: v1ea(0x20) = CONST 
    0x1ec: v1ec(0x44) = ADD v1ea(0x20), v1e3(0x24)
    0x1f2: v1f2(0x758) = CONST 
    0x1f5: v1f5_0 = CALLPRIVATE v1f2(0x758), v1e8, v1df, v1c2(0x1f6)

    Begin block 0x1f6
    prev=[0x1c1], succ=[]
    =================================
    0x1f7: v1f7(0x40) = CONST 
    0x1f9: v1f9 = MLOAD v1f7(0x40)
    0x1fc: v1fc = ISZERO v1f5_0
    0x1fd: v1fd = ISZERO v1fc
    0x1fe: v1fe = ISZERO v1fd
    0x1ff: v1ff = ISZERO v1fe
    0x201: MSTORE v1f9, v1ff
    0x202: v202(0x20) = CONST 
    0x204: v204 = ADD v202(0x20), v1f9
    0x208: v208(0x40) = CONST 
    0x20a: v20a = MLOAD v208(0x40)
    0x20d: v20d = SUB v204, v20a
    0x20f: RETURN v20a, v20d

}

function totalSupply()() public {
    Begin block 0x210
    prev=[], succ=[0x217, 0x21b]
    =================================
    0x211: v211 = CALLVALUE 
    0x212: v212 = ISZERO v211
    0x213: v213(0x21b) = CONST 
    0x216: JUMPI v213(0x21b), v212

    Begin block 0x217
    prev=[0x210], succ=[]
    =================================
    0x217: v217(0x0) = CONST 
    0x21a: REVERT v217(0x0), v217(0x0)

    Begin block 0x21b
    prev=[0x210], succ=[0x84b]
    =================================
    0x21c: v21c(0x223) = CONST 
    0x21f: v21f(0x84b) = CONST 
    0x222: JUMP v21f(0x84b)

    Begin block 0x84b
    prev=[0x21b], succ=[0x223]
    =================================
    0x84c: v84c(0x0) = CONST 
    0x84e: v84e = SLOAD v84c(0x0)
    0x850: JUMP v21c(0x223)

    Begin block 0x223
    prev=[0x84b], succ=[]
    =================================
    0x224: v224(0x40) = CONST 
    0x226: v226 = MLOAD v224(0x40)
    0x22a: MSTORE v226, v84e
    0x22b: v22b(0x20) = CONST 
    0x22d: v22d = ADD v22b(0x20), v226
    0x231: v231(0x40) = CONST 
    0x233: v233 = MLOAD v231(0x40)
    0x236: v236 = SUB v22d, v233
    0x238: RETURN v233, v236

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x239
    prev=[], succ=[0x240, 0x244]
    =================================
    0x23a: v23a = CALLVALUE 
    0x23b: v23b = ISZERO v23a
    0x23c: v23c(0x244) = CONST 
    0x23f: JUMPI v23c(0x244), v23b

    Begin block 0x240
    prev=[0x239], succ=[]
    =================================
    0x240: v240(0x0) = CONST 
    0x243: REVERT v240(0x0), v240(0x0)

    Begin block 0x244
    prev=[0x239], succ=[0x298]
    =================================
    0x245: v245(0x298) = CONST 
    0x248: v248(0x4) = CONST 
    0x24c: v24c = CALLDATALOAD v248(0x4)
    0x24d: v24d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x262: v262 = AND v24d(0xffffffffffffffffffffffffffffffffffffffff), v24c
    0x264: v264(0x20) = CONST 
    0x266: v266(0x24) = ADD v264(0x20), v248(0x4)
    0x26b: v26b = CALLDATALOAD v266(0x24)
    0x26c: v26c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x281: v281 = AND v26c(0xffffffffffffffffffffffffffffffffffffffff), v26b
    0x283: v283(0x20) = CONST 
    0x285: v285(0x44) = ADD v283(0x20), v266(0x24)
    0x28a: v28a = CALLDATALOAD v285(0x44)
    0x28c: v28c(0x20) = CONST 
    0x28e: v28e(0x64) = ADD v28c(0x20), v285(0x44)
    0x294: v294(0x851) = CONST 
    0x297: v297_0 = CALLPRIVATE v294(0x851), v28a, v281, v262, v245(0x298)

    Begin block 0x298
    prev=[0x244], succ=[]
    =================================
    0x299: v299(0x40) = CONST 
    0x29b: v29b = MLOAD v299(0x40)
    0x29e: v29e = ISZERO v297_0
    0x29f: v29f = ISZERO v29e
    0x2a0: v2a0 = ISZERO v29f
    0x2a1: v2a1 = ISZERO v2a0
    0x2a3: MSTORE v29b, v2a1
    0x2a4: v2a4(0x20) = CONST 
    0x2a6: v2a6 = ADD v2a4(0x20), v29b
    0x2aa: v2aa(0x40) = CONST 
    0x2ac: v2ac = MLOAD v2aa(0x40)
    0x2af: v2af = SUB v2a6, v2ac
    0x2b1: RETURN v2ac, v2af

}

function decimals()() public {
    Begin block 0x2b2
    prev=[], succ=[0x2b9, 0x2bd]
    =================================
    0x2b3: v2b3 = CALLVALUE 
    0x2b4: v2b4 = ISZERO v2b3
    0x2b5: v2b5(0x2bd) = CONST 
    0x2b8: JUMPI v2b5(0x2bd), v2b4

    Begin block 0x2b9
    prev=[0x2b2], succ=[]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: REVERT v2b9(0x0), v2b9(0x0)

    Begin block 0x2bd
    prev=[0x2b2], succ=[0xad2]
    =================================
    0x2be: v2be(0x2c5) = CONST 
    0x2c1: v2c1(0xad2) = CONST 
    0x2c4: JUMP v2c1(0xad2)

    Begin block 0xad2
    prev=[0x2bd], succ=[0x2c5]
    =================================
    0xad3: vad3(0x12) = CONST 
    0xad6: JUMP v2be(0x2c5)

    Begin block 0x2c5
    prev=[0xad2], succ=[]
    =================================
    0x2c6: v2c6(0x40) = CONST 
    0x2c8: v2c8 = MLOAD v2c6(0x40)
    0x2cc: MSTORE v2c8, vad3(0x12)
    0x2cd: v2cd(0x20) = CONST 
    0x2cf: v2cf = ADD v2cd(0x20), v2c8
    0x2d3: v2d3(0x40) = CONST 
    0x2d5: v2d5 = MLOAD v2d3(0x40)
    0x2d8: v2d8 = SUB v2cf, v2d5
    0x2da: RETURN v2d5, v2d8

}

function changeTokenPrice(uint256,uint256,uint256)() public {
    Begin block 0x2db
    prev=[], succ=[0x2e2, 0x2e6]
    =================================
    0x2dc: v2dc = CALLVALUE 
    0x2dd: v2dd = ISZERO v2dc
    0x2de: v2de(0x2e6) = CONST 
    0x2e1: JUMPI v2de(0x2e6), v2dd

    Begin block 0x2e2
    prev=[0x2db], succ=[]
    =================================
    0x2e2: v2e2(0x0) = CONST 
    0x2e5: REVERT v2e2(0x0), v2e2(0x0)

    Begin block 0x2e6
    prev=[0x2db], succ=[0x30e]
    =================================
    0x2e7: v2e7(0x30e) = CONST 
    0x2ea: v2ea(0x4) = CONST 
    0x2ee: v2ee = CALLDATALOAD v2ea(0x4)
    0x2f0: v2f0(0x20) = CONST 
    0x2f2: v2f2(0x24) = ADD v2f0(0x20), v2ea(0x4)
    0x2f7: v2f7 = CALLDATALOAD v2f2(0x24)
    0x2f9: v2f9(0x20) = CONST 
    0x2fb: v2fb(0x44) = ADD v2f9(0x20), v2f2(0x24)
    0x300: v300 = CALLDATALOAD v2fb(0x44)
    0x302: v302(0x20) = CONST 
    0x304: v304(0x64) = ADD v302(0x20), v2fb(0x44)
    0x30a: v30a(0xad7) = CONST 
    0x30d: v30d_0 = CALLPRIVATE v30a(0xad7), v300, v2f7, v2ee, v2e7(0x30e)

    Begin block 0x30e
    prev=[0x2e6], succ=[]
    =================================
    0x30f: v30f(0x40) = CONST 
    0x311: v311 = MLOAD v30f(0x40)
    0x314: v314 = ISZERO v30d_0
    0x315: v315 = ISZERO v314
    0x316: v316 = ISZERO v315
    0x317: v317 = ISZERO v316
    0x319: MSTORE v311, v317
    0x31a: v31a(0x20) = CONST 
    0x31c: v31c = ADD v31a(0x20), v311
    0x320: v320(0x40) = CONST 
    0x322: v322 = MLOAD v320(0x40)
    0x325: v325 = SUB v31c, v322
    0x327: RETURN v322, v325

}

function finalize()() public {
    Begin block 0x328
    prev=[], succ=[0x32f, 0x333]
    =================================
    0x329: v329 = CALLVALUE 
    0x32a: v32a = ISZERO v329
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x328], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x328], succ=[0x33b]
    =================================
    0x334: v334(0x33b) = CONST 
    0x337: v337(0xb48) = CONST 
    0x33a: v33a_0 = CALLPRIVATE v337(0xb48), v334(0x33b)

    Begin block 0x33b
    prev=[0x333], succ=[]
    =================================
    0x33c: v33c(0x40) = CONST 
    0x33e: v33e = MLOAD v33c(0x40)
    0x341: v341 = ISZERO v33a_0
    0x342: v342 = ISZERO v341
    0x343: v343 = ISZERO v342
    0x344: v344 = ISZERO v343
    0x346: MSTORE v33e, v344
    0x347: v347(0x20) = CONST 
    0x349: v349 = ADD v347(0x20), v33e
    0x34d: v34d(0x40) = CONST 
    0x34f: v34f = MLOAD v34d(0x40)
    0x352: v352 = SUB v349, v34f
    0x354: RETURN v34f, v352

}

function changePhaseToPreICO2()() public {
    Begin block 0x355
    prev=[], succ=[0x35c, 0x360]
    =================================
    0x356: v356 = CALLVALUE 
    0x357: v357 = ISZERO v356
    0x358: v358(0x360) = CONST 
    0x35b: JUMPI v358(0x360), v357

    Begin block 0x35c
    prev=[0x355], succ=[]
    =================================
    0x35c: v35c(0x0) = CONST 
    0x35f: REVERT v35c(0x0), v35c(0x0)

    Begin block 0x360
    prev=[0x355], succ=[0x368]
    =================================
    0x361: v361(0x368) = CONST 
    0x364: v364(0xc0a) = CONST 
    0x367: v367_0 = CALLPRIVATE v364(0xc0a), v361(0x368)

    Begin block 0x368
    prev=[0x360], succ=[]
    =================================
    0x369: v369(0x40) = CONST 
    0x36b: v36b = MLOAD v369(0x40)
    0x36e: v36e = ISZERO v367_0
    0x36f: v36f = ISZERO v36e
    0x370: v370 = ISZERO v36f
    0x371: v371 = ISZERO v370
    0x373: MSTORE v36b, v371
    0x374: v374(0x20) = CONST 
    0x376: v376 = ADD v374(0x20), v36b
    0x37a: v37a(0x40) = CONST 
    0x37c: v37c = MLOAD v37a(0x40)
    0x37f: v37f = SUB v376, v37c
    0x381: RETURN v37c, v37f

}

function tokenCreationCap()() public {
    Begin block 0x382
    prev=[], succ=[0x389, 0x38d]
    =================================
    0x383: v383 = CALLVALUE 
    0x384: v384 = ISZERO v383
    0x385: v385(0x38d) = CONST 
    0x388: JUMPI v385(0x38d), v384

    Begin block 0x389
    prev=[0x382], succ=[]
    =================================
    0x389: v389(0x0) = CONST 
    0x38c: REVERT v389(0x0), v389(0x0)

    Begin block 0x38d
    prev=[0x382], succ=[0xc86]
    =================================
    0x38e: v38e(0x395) = CONST 
    0x391: v391(0xc86) = CONST 
    0x394: JUMP v391(0xc86)

    Begin block 0xc86
    prev=[0x38d], succ=[0x395]
    =================================
    0xc87: vc87(0x12) = CONST 
    0xc89: vc89(0xa) = CONST 
    0xc8b: vc8b(0xde0b6b3a7640000) = EXP vc89(0xa), vc87(0x12)
    0xc8c: vc8c(0xbebc20) = CONST 
    0xc90: vc90(0xa56fa5b99019a5c800000) = MUL vc8c(0xbebc20), vc8b(0xde0b6b3a7640000)
    0xc92: JUMP v38e(0x395)

    Begin block 0x395
    prev=[0xc86], succ=[]
    =================================
    0x396: v396(0x40) = CONST 
    0x398: v398 = MLOAD v396(0x40)
    0x39c: MSTORE v398, vc90(0xa56fa5b99019a5c800000)
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f = ADD v39d(0x20), v398
    0x3a3: v3a3(0x40) = CONST 
    0x3a5: v3a5 = MLOAD v3a3(0x40)
    0x3a8: v3a8 = SUB v39f, v3a5
    0x3aa: RETURN v3a5, v3a8

}

function balanceOf(address)() public {
    Begin block 0x3ab
    prev=[], succ=[0x3b2, 0x3b6]
    =================================
    0x3ac: v3ac = CALLVALUE 
    0x3ad: v3ad = ISZERO v3ac
    0x3ae: v3ae(0x3b6) = CONST 
    0x3b1: JUMPI v3ae(0x3b6), v3ad

    Begin block 0x3b2
    prev=[0x3ab], succ=[]
    =================================
    0x3b2: v3b2(0x0) = CONST 
    0x3b5: REVERT v3b2(0x0), v3b2(0x0)

    Begin block 0x3b6
    prev=[0x3ab], succ=[0x3e2]
    =================================
    0x3b7: v3b7(0x3e2) = CONST 
    0x3ba: v3ba(0x4) = CONST 
    0x3be: v3be = CALLDATALOAD v3ba(0x4)
    0x3bf: v3bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d4: v3d4 = AND v3bf(0xffffffffffffffffffffffffffffffffffffffff), v3be
    0x3d6: v3d6(0x20) = CONST 
    0x3d8: v3d8(0x24) = ADD v3d6(0x20), v3ba(0x4)
    0x3de: v3de(0xc93) = CONST 
    0x3e1: v3e1_0 = CALLPRIVATE v3de(0xc93), v3d4, v3b7(0x3e2)

    Begin block 0x3e2
    prev=[0x3b6], succ=[]
    =================================
    0x3e3: v3e3(0x40) = CONST 
    0x3e5: v3e5 = MLOAD v3e3(0x40)
    0x3e9: MSTORE v3e5, v3e1_0
    0x3ea: v3ea(0x20) = CONST 
    0x3ec: v3ec = ADD v3ea(0x20), v3e5
    0x3f0: v3f0(0x40) = CONST 
    0x3f2: v3f2 = MLOAD v3f0(0x40)
    0x3f5: v3f5 = SUB v3ec, v3f2
    0x3f7: RETURN v3f2, v3f5

}

function owner()() public {
    Begin block 0x3f8
    prev=[], succ=[0x3ff, 0x403]
    =================================
    0x3f9: v3f9 = CALLVALUE 
    0x3fa: v3fa = ISZERO v3f9
    0x3fb: v3fb(0x403) = CONST 
    0x3fe: JUMPI v3fb(0x403), v3fa

    Begin block 0x3ff
    prev=[0x3f8], succ=[]
    =================================
    0x3ff: v3ff(0x0) = CONST 
    0x402: REVERT v3ff(0x0), v3ff(0x0)

    Begin block 0x403
    prev=[0x3f8], succ=[0xcdd]
    =================================
    0x404: v404(0x40b) = CONST 
    0x407: v407(0xcdd) = CONST 
    0x40a: JUMP v407(0xcdd)

    Begin block 0xcdd
    prev=[0x403], succ=[0x40b]
    =================================
    0xcde: vcde(0x77da9df6507655cdb3ab9277a347ede759f93f) = CONST 
    0xcf3: JUMP v404(0x40b)

    Begin block 0x40b
    prev=[0xcdd], succ=[]
    =================================
    0x40c: v40c(0x40) = CONST 
    0x40e: v40e = MLOAD v40c(0x40)
    0x411: v411(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x426: v426 = AND v411(0xffffffffffffffffffffffffffffffffffffffff), vcde(0x77da9df6507655cdb3ab9277a347ede759f93f)
    0x427: v427(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43c: v43c = AND v427(0xffffffffffffffffffffffffffffffffffffffff), v426
    0x43e: MSTORE v40e, v43c
    0x43f: v43f(0x20) = CONST 
    0x441: v441 = ADD v43f(0x20), v40e
    0x445: v445(0x40) = CONST 
    0x447: v447 = MLOAD v445(0x40)
    0x44a: v44a = SUB v441, v447
    0x44c: RETURN v447, v44a

}

function symbol()() public {
    Begin block 0x44d
    prev=[], succ=[0x454, 0x458]
    =================================
    0x44e: v44e = CALLVALUE 
    0x44f: v44f = ISZERO v44e
    0x450: v450(0x458) = CONST 
    0x453: JUMPI v450(0x458), v44f

    Begin block 0x454
    prev=[0x44d], succ=[]
    =================================
    0x454: v454(0x0) = CONST 
    0x457: REVERT v454(0x0), v454(0x0)

    Begin block 0x458
    prev=[0x44d], succ=[0xcf4]
    =================================
    0x459: v459(0x460) = CONST 
    0x45c: v45c(0xcf4) = CONST 
    0x45f: JUMP v45c(0xcf4)

    Begin block 0xcf4
    prev=[0x458], succ=[0x460]
    =================================
    0xcf5: vcf5(0x40) = CONST 
    0xcf8: vcf8 = MLOAD vcf5(0x40)
    0xcfb: vcfb = ADD vcf8, vcf5(0x40)
    0xcfc: vcfc(0x40) = CONST 
    0xcfe: MSTORE vcfc(0x40), vcfb
    0xd00: vd00(0x3) = CONST 
    0xd03: MSTORE vcf8, vd00(0x3)
    0xd04: vd04(0x20) = CONST 
    0xd06: vd06 = ADD vd04(0x20), vcf8
    0xd07: vd07(0x4d4e440000000000000000000000000000000000000000000000000000000000) = CONST 
    0xd29: MSTORE vd06, vd07(0x4d4e440000000000000000000000000000000000000000000000000000000000)
    0xd2c: JUMP v459(0x460)

    Begin block 0x460
    prev=[0xcf4], succ=[0x485]
    =================================
    0x461: v461(0x40) = CONST 
    0x463: v463 = MLOAD v461(0x40)
    0x466: v466(0x20) = CONST 
    0x468: v468 = ADD v466(0x20), v463
    0x46b: v46b = SUB v468, v463
    0x46d: MSTORE v463, v46b
    0x471: v471 = MLOAD vcf8
    0x473: MSTORE v468, v471
    0x474: v474(0x20) = CONST 
    0x476: v476 = ADD v474(0x20), v468
    0x47a: v47a = MLOAD vcf8
    0x47c: v47c(0x20) = CONST 
    0x47e: v47e = ADD v47c(0x20), vcf8
    0x483: v483(0x0) = CONST 
    0x5474: v5474(0x485) = CONST 
    0x5494: JUMP v5474(0x485)

    Begin block 0x485
    prev=[0x460, 0x496], succ=[0x48e, 0x4a1]
    =================================
    0x485_0x0: v485_0 = PHI v483(0x0), v49a
    0x488: v488 = LT v485_0, v47a
    0x489: v489 = ISZERO v488
    0x48a: v48a(0x4a1) = CONST 
    0x48d: JUMPI v48a(0x4a1), v489

    Begin block 0x48e
    prev=[0x485], succ=[0x496]
    =================================
    0x48e_0x0: v48e_0 = PHI v483(0x0), v49a
    0x490: v490 = ADD v47e, v48e_0
    0x491: v491 = MLOAD v490
    0x494: v494 = ADD v476, v48e_0
    0x495: MSTORE v494, v491
    0x5e74: v5e74(0x496) = CONST 
    0x5e94: JUMP v5e74(0x496)

    Begin block 0x496
    prev=[0x48e], succ=[0x485]
    =================================
    0x496_0x0: v496_0 = PHI v483(0x0), v49a
    0x497: v497(0x20) = CONST 
    0x49a: v49a = ADD v496_0, v497(0x20)
    0x49d: v49d(0x485) = CONST 
    0x4a0: JUMP v49d(0x485)

    Begin block 0x4a1
    prev=[0x485], succ=[0x4b5, 0x4ce]
    =================================
    0x4aa: v4aa = ADD v47a, v476
    0x4ac: v4ac(0x1f) = CONST 
    0x4ae: v4ae = AND v4ac(0x1f), v47a
    0x4b0: v4b0 = ISZERO v4ae
    0x4b1: v4b1(0x4ce) = CONST 
    0x4b4: JUMPI v4b1(0x4ce), v4b0

    Begin block 0x4b5
    prev=[0x4a1], succ=[0x4ce]
    =================================
    0x4b7: v4b7 = SUB v4aa, v4ae
    0x4b9: v4b9 = MLOAD v4b7
    0x4ba: v4ba(0x1) = CONST 
    0x4bd: v4bd(0x20) = CONST 
    0x4bf: v4bf = SUB v4bd(0x20), v4ae
    0x4c0: v4c0(0x100) = CONST 
    0x4c3: v4c3 = EXP v4c0(0x100), v4bf
    0x4c4: v4c4 = SUB v4c3, v4ba(0x1)
    0x4c5: v4c5 = NOT v4c4
    0x4c6: v4c6 = AND v4c5, v4b9
    0x4c8: MSTORE v4b7, v4c6
    0x4c9: v4c9(0x20) = CONST 
    0x4cb: v4cb = ADD v4c9(0x20), v4b7
    0x6874: v6874(0x4ce) = CONST 
    0x6894: JUMP v6874(0x4ce)

    Begin block 0x4ce
    prev=[0x4a1, 0x4b5], succ=[]
    =================================
    0x4ce_0x1: v4ce_1 = PHI v4aa, v4cb
    0x4d4: v4d4(0x40) = CONST 
    0x4d6: v4d6 = MLOAD v4d4(0x40)
    0x4d9: v4d9 = SUB v4ce_1, v4d6
    0x4db: RETURN v4d6, v4d9

}

function changePhaseToICO()() public {
    Begin block 0x4dc
    prev=[], succ=[0x4e3, 0x4e7]
    =================================
    0x4dd: v4dd = CALLVALUE 
    0x4de: v4de = ISZERO v4dd
    0x4df: v4df(0x4e7) = CONST 
    0x4e2: JUMPI v4df(0x4e7), v4de

    Begin block 0x4e3
    prev=[0x4dc], succ=[]
    =================================
    0x4e3: v4e3(0x0) = CONST 
    0x4e6: REVERT v4e3(0x0), v4e3(0x0)

    Begin block 0x4e7
    prev=[0x4dc], succ=[0x4ef]
    =================================
    0x4e8: v4e8(0x4ef) = CONST 
    0x4eb: v4eb(0xd2d) = CONST 
    0x4ee: v4ee_0 = CALLPRIVATE v4eb(0xd2d), v4e8(0x4ef)

    Begin block 0x4ef
    prev=[0x4e7], succ=[]
    =================================
    0x4f0: v4f0(0x40) = CONST 
    0x4f2: v4f2 = MLOAD v4f0(0x40)
    0x4f5: v4f5 = ISZERO v4ee_0
    0x4f6: v4f6 = ISZERO v4f5
    0x4f7: v4f7 = ISZERO v4f6
    0x4f8: v4f8 = ISZERO v4f7
    0x4fa: MSTORE v4f2, v4f8
    0x4fb: v4fb(0x20) = CONST 
    0x4fd: v4fd = ADD v4fb(0x20), v4f2
    0x501: v501(0x40) = CONST 
    0x503: v503 = MLOAD v501(0x40)
    0x506: v506 = SUB v4fd, v503
    0x508: RETURN v503, v506

}

function transfer(address,uint256)() public {
    Begin block 0x509
    prev=[], succ=[0x510, 0x514]
    =================================
    0x50a: v50a = CALLVALUE 
    0x50b: v50b = ISZERO v50a
    0x50c: v50c(0x514) = CONST 
    0x50f: JUMPI v50c(0x514), v50b

    Begin block 0x510
    prev=[0x509], succ=[]
    =================================
    0x510: v510(0x0) = CONST 
    0x513: REVERT v510(0x0), v510(0x0)

    Begin block 0x514
    prev=[0x509], succ=[0x549]
    =================================
    0x515: v515(0x549) = CONST 
    0x518: v518(0x4) = CONST 
    0x51c: v51c = CALLDATALOAD v518(0x4)
    0x51d: v51d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x532: v532 = AND v51d(0xffffffffffffffffffffffffffffffffffffffff), v51c
    0x534: v534(0x20) = CONST 
    0x536: v536(0x24) = ADD v534(0x20), v518(0x4)
    0x53b: v53b = CALLDATALOAD v536(0x24)
    0x53d: v53d(0x20) = CONST 
    0x53f: v53f(0x44) = ADD v53d(0x20), v536(0x24)
    0x545: v545(0xda9) = CONST 
    0x548: v548_0 = CALLPRIVATE v545(0xda9), v53b, v532, v515(0x549)

    Begin block 0x549
    prev=[0x514], succ=[]
    =================================
    0x54a: v54a(0x40) = CONST 
    0x54c: v54c = MLOAD v54a(0x40)
    0x54f: v54f = ISZERO v548_0
    0x550: v550 = ISZERO v54f
    0x551: v551 = ISZERO v550
    0x552: v552 = ISZERO v551
    0x554: MSTORE v54c, v552
    0x555: v555(0x20) = CONST 
    0x557: v557 = ADD v555(0x20), v54c
    0x55b: v55b(0x40) = CONST 
    0x55d: v55d = MLOAD v55b(0x40)
    0x560: v560 = SUB v557, v55d
    0x562: RETURN v55d, v560

}

function allowance(address,address)() public {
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
    prev=[0x563], succ=[0x5b9]
    =================================
    0x56f: v56f(0x5b9) = CONST 
    0x572: v572(0x4) = CONST 
    0x576: v576 = CALLDATALOAD v572(0x4)
    0x577: v577(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58c: v58c = AND v577(0xffffffffffffffffffffffffffffffffffffffff), v576
    0x58e: v58e(0x20) = CONST 
    0x590: v590(0x24) = ADD v58e(0x20), v572(0x4)
    0x595: v595 = CALLDATALOAD v590(0x24)
    0x596: v596(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ab: v5ab = AND v596(0xffffffffffffffffffffffffffffffffffffffff), v595
    0x5ad: v5ad(0x20) = CONST 
    0x5af: v5af(0x44) = ADD v5ad(0x20), v590(0x24)
    0x5b5: v5b5(0xf17) = CONST 
    0x5b8: v5b8_0 = CALLPRIVATE v5b5(0xf17), v5ab, v58c, v56f(0x5b9)

    Begin block 0x5b9
    prev=[0x56e], succ=[]
    =================================
    0x5ba: v5ba(0x40) = CONST 
    0x5bc: v5bc = MLOAD v5ba(0x40)
    0x5c0: MSTORE v5bc, v5b8_0
    0x5c1: v5c1(0x20) = CONST 
    0x5c3: v5c3 = ADD v5c1(0x20), v5bc
    0x5c7: v5c7(0x40) = CONST 
    0x5c9: v5c9 = MLOAD v5c7(0x40)
    0x5cc: v5cc = SUB v5c3, v5c9
    0x5ce: RETURN v5c9, v5cc

}

function 0x5cf(v5cfarg0) private {
    Begin block 0x5cf
    prev=[], succ=[0x5da, 0x5de]
    =================================
    0x5d0: v5d0(0x0) = CONST 
    0x5d2: v5d2 = CALLVALUE 
    0x5d3: v5d3 = GT v5d2, v5d0(0x0)
    0x5d4: v5d4 = ISZERO v5d3
    0x5d5: v5d5 = ISZERO v5d4
    0x5d6: v5d6(0x5de) = CONST 
    0x5d9: JUMPI v5d6(0x5de), v5d5

    Begin block 0x5da
    prev=[0x5cf], succ=[]
    =================================
    0x5da: v5da(0x0) = CONST 
    0x5dd: REVERT v5da(0x0), v5da(0x0)

    Begin block 0x5de
    prev=[0x5cf], succ=[0x5ea, 0x5eb]
    =================================
    0x5df: v5df(0x0) = CONST 
    0x5e1: v5e1(0x2) = CONST 
    0x5e4: v5e4(0x0) = GT v5df(0x0), v5e1(0x2)
    0x5e5: v5e5(0x1) = ISZERO v5e4(0x0)
    0x5e6: v5e6(0x5eb) = CONST 
    0x5e9: JUMPI v5e6(0x5eb), v5e5(0x1)

    Begin block 0x5ea
    prev=[0x5de], succ=[]
    =================================
    0x5ea: THROW 

    Begin block 0x5eb
    prev=[0x5de], succ=[0x605, 0x606]
    =================================
    0x5ec: v5ec(0x6) = CONST 
    0x5ee: v5ee(0x0) = CONST 
    0x5f1: v5f1 = SLOAD v5ec(0x6)
    0x5f3: v5f3(0x100) = CONST 
    0x5f6: v5f6(0x1) = EXP v5f3(0x100), v5ee(0x0)
    0x5f8: v5f8 = DIV v5f1, v5f6(0x1)
    0x5f9: v5f9(0xff) = CONST 
    0x5fb: v5fb = AND v5f9(0xff), v5f8
    0x5fc: v5fc(0x2) = CONST 
    0x5ff: v5ff = GT v5fb, v5fc(0x2)
    0x600: v600 = ISZERO v5ff
    0x601: v601(0x606) = CONST 
    0x604: JUMPI v601(0x606), v600

    Begin block 0x605
    prev=[0x5eb], succ=[]
    =================================
    0x605: THROW 

    Begin block 0x606
    prev=[0x5eb], succ=[0x60d, 0x631]
    =================================
    0x607: v607 = EQ v5fb, v5df(0x0)
    0x608: v608 = ISZERO v607
    0x609: v609(0x631) = CONST 
    0x60c: JUMPI v609(0x631), v608

    Begin block 0x60d
    prev=[0x606], succ=[0x621, 0x62c]
    =================================
    0x60d: v60d(0x12) = CONST 
    0x60f: v60f(0xa) = CONST 
    0x611: v611(0xde0b6b3a7640000) = EXP v60f(0xa), v60d(0x12)
    0x612: v612(0x4c4b40) = CONST 
    0x616: v616(0x422ca8b0a00a425000000) = MUL v612(0x4c4b40), v611(0xde0b6b3a7640000)
    0x617: v617(0x0) = CONST 
    0x619: v619 = SLOAD v617(0x0)
    0x61a: v61a = GT v619, v616(0x422ca8b0a00a425000000)
    0x61b: v61b = ISZERO v61a
    0x61c: v61c = ISZERO v61b
    0x61d: v61d(0x62c) = CONST 
    0x620: JUMPI v61d(0x62c), v61c

    Begin block 0x621
    prev=[0x60d], succ=[0x62b]
    =================================
    0x621: v621(0x62b) = CONST 
    0x624: v624(0x3) = CONST 
    0x626: v626 = SLOAD v624(0x3)
    0x627: v627(0xf9f) = CONST 
    0x62a: CALLPRIVATE v627(0xf9f), v626, v621(0x62b)

    Begin block 0x62b
    prev=[0x621], succ=[0x62c]
    =================================
    0x7274: v7274(0x62c) = CONST 
    0x7294: JUMP v7274(0x62c)

    Begin block 0x62c
    prev=[0x60d, 0x62b], succ=[0x30148]
    =================================
    0x62d: v62d(0x30148) = CONST 
    0x630: JUMP v62d(0x30148)

    Begin block 0x30148
    prev=[0x62c], succ=[0x465c1]
    =================================
    0x3b2b3: v3b2b3(0x465c1) = CONST 
    0x3b2d3: JUMP v3b2b3(0x465c1)

    Begin block 0x465c1
    prev=[0x30148], succ=[]
    =================================
    0x465c2: RETURNPRIVATE v5cfarg0

    Begin block 0x631
    prev=[0x606], succ=[0x63d, 0x63e]
    =================================
    0x632: v632(0x1) = CONST 
    0x634: v634(0x2) = CONST 
    0x637: v637(0x0) = GT v632(0x1), v634(0x2)
    0x638: v638(0x1) = ISZERO v637(0x0)
    0x639: v639(0x63e) = CONST 
    0x63c: JUMPI v639(0x63e), v638(0x1)

    Begin block 0x63d
    prev=[0x631], succ=[]
    =================================
    0x63d: THROW 

    Begin block 0x63e
    prev=[0x631], succ=[0x658, 0x659]
    =================================
    0x63f: v63f(0x6) = CONST 
    0x641: v641(0x0) = CONST 
    0x644: v644 = SLOAD v63f(0x6)
    0x646: v646(0x100) = CONST 
    0x649: v649(0x1) = EXP v646(0x100), v641(0x0)
    0x64b: v64b = DIV v644, v649(0x1)
    0x64c: v64c(0xff) = CONST 
    0x64e: v64e = AND v64c(0xff), v64b
    0x64f: v64f(0x2) = CONST 
    0x652: v652 = GT v64e, v64f(0x2)
    0x653: v653 = ISZERO v652
    0x654: v654(0x659) = CONST 
    0x657: JUMPI v654(0x659), v653

    Begin block 0x658
    prev=[0x63e], succ=[]
    =================================
    0x658: THROW 

    Begin block 0x659
    prev=[0x63e], succ=[0x660, 0x69a]
    =================================
    0x65a: v65a = EQ v64e, v632(0x1)
    0x65b: v65b = ISZERO v65a
    0x65c: v65c(0x69a) = CONST 
    0x65f: JUMPI v65c(0x69a), v65b

    Begin block 0x660
    prev=[0x659], succ=[0x674, 0x684]
    =================================
    0x660: v660(0x12) = CONST 
    0x662: v662(0xa) = CONST 
    0x664: v664(0xde0b6b3a7640000) = EXP v662(0xa), v660(0x12)
    0x665: v665(0x4c4b40) = CONST 
    0x669: v669(0x422ca8b0a00a425000000) = MUL v665(0x4c4b40), v664(0xde0b6b3a7640000)
    0x66a: v66a(0x0) = CONST 
    0x66c: v66c = SLOAD v66a(0x0)
    0x66d: v66d = GT v66c, v669(0x422ca8b0a00a425000000)
    0x66f: v66f = ISZERO v66d
    0x670: v670(0x684) = CONST 
    0x673: JUMPI v670(0x684), v66f

    Begin block 0x674
    prev=[0x660], succ=[0x684]
    =================================
    0x675: v675(0x12) = CONST 
    0x677: v677(0xa) = CONST 
    0x679: v679(0xde0b6b3a7640000) = EXP v677(0xa), v675(0x12)
    0x67a: v67a(0x5b8d80) = CONST 
    0x67e: v67e(0x4f68ca6d8cd91c6000000) = MUL v67a(0x5b8d80), v679(0xde0b6b3a7640000)
    0x67f: v67f(0x0) = CONST 
    0x681: v681 = SLOAD v67f(0x0)
    0x682: v682 = GT v681, v67e(0x4f68ca6d8cd91c6000000)
    0x683: v683 = ISZERO v682
    0x7c74: v7c74(0x684) = CONST 
    0x7c94: JUMP v7c74(0x684)

    Begin block 0x684
    prev=[0x660, 0x674], succ=[0x68a, 0x695]
    =================================
    0x684_0x0: v684_0 = PHI v66d, v683
    0x685: v685 = ISZERO v684_0
    0x686: v686(0x695) = CONST 
    0x689: JUMPI v686(0x695), v685

    Begin block 0x68a
    prev=[0x684], succ=[0x694]
    =================================
    0x68a: v68a(0x694) = CONST 
    0x68d: v68d(0x4) = CONST 
    0x68f: v68f = SLOAD v68d(0x4)
    0x690: v690(0xf9f) = CONST 
    0x693: CALLPRIVATE v690(0xf9f), v68f, v68a(0x694)

    Begin block 0x694
    prev=[0x68a], succ=[0x695]
    =================================
    0x8674: v8674(0x695) = CONST 
    0x8694: JUMP v8674(0x695)

    Begin block 0x695
    prev=[0x684, 0x694], succ=[0x708]
    =================================
    0x696: v696(0x708) = CONST 
    0x699: JUMP v696(0x708)

    Begin block 0x708
    prev=[0x695, 0x707], succ=[0x3b389]
    =================================
    0xae74: vae74(0x3b389) = CONST 
    0xae94: JUMP vae74(0x3b389)

    Begin block 0x3b389
    prev=[0x708], succ=[0x465a0]
    =================================
    0x464f4: v464f4(0x465a0) = CONST 
    0x46514: JUMP v464f4(0x465a0)

    Begin block 0x465a0
    prev=[0x3b389], succ=[]
    =================================
    0x465a1: RETURNPRIVATE v5cfarg0

    Begin block 0x69a
    prev=[0x659], succ=[0x6a5, 0x6a6]
    =================================
    0x69b: v69b(0x2) = CONST 
    0x69f: v69f(0x0) = GT v69b(0x2), v69b(0x2)
    0x6a0: v6a0(0x1) = ISZERO v69f(0x0)
    0x6a1: v6a1(0x6a6) = CONST 
    0x6a4: JUMPI v6a1(0x6a6), v6a0(0x1)

    Begin block 0x6a5
    prev=[0x69a], succ=[]
    =================================
    0x6a5: THROW 

    Begin block 0x6a6
    prev=[0x69a], succ=[0x6c0, 0x6c1]
    =================================
    0x6a7: v6a7(0x6) = CONST 
    0x6a9: v6a9(0x0) = CONST 
    0x6ac: v6ac = SLOAD v6a7(0x6)
    0x6ae: v6ae(0x100) = CONST 
    0x6b1: v6b1(0x1) = EXP v6ae(0x100), v6a9(0x0)
    0x6b3: v6b3 = DIV v6ac, v6b1(0x1)
    0x6b4: v6b4(0xff) = CONST 
    0x6b6: v6b6 = AND v6b4(0xff), v6b3
    0x6b7: v6b7(0x2) = CONST 
    0x6ba: v6ba = GT v6b6, v6b7(0x2)
    0x6bb: v6bb = ISZERO v6ba
    0x6bc: v6bc(0x6c1) = CONST 
    0x6bf: JUMPI v6bc(0x6c1), v6bb

    Begin block 0x6c0
    prev=[0x6a6], succ=[]
    =================================
    0x6c0: THROW 

    Begin block 0x6c1
    prev=[0x6a6], succ=[0x6c8, 0x702]
    =================================
    0x6c2: v6c2 = EQ v6b6, v69b(0x2)
    0x6c3: v6c3 = ISZERO v6c2
    0x6c4: v6c4(0x702) = CONST 
    0x6c7: JUMPI v6c4(0x702), v6c3

    Begin block 0x6c8
    prev=[0x6c1], succ=[0x6dc, 0x6ec]
    =================================
    0x6c8: v6c8(0x12) = CONST 
    0x6ca: v6ca(0xa) = CONST 
    0x6cc: v6cc(0xde0b6b3a7640000) = EXP v6ca(0xa), v6c8(0x12)
    0x6cd: v6cd(0x5b8d80) = CONST 
    0x6d1: v6d1(0x4f68ca6d8cd91c6000000) = MUL v6cd(0x5b8d80), v6cc(0xde0b6b3a7640000)
    0x6d2: v6d2(0x0) = CONST 
    0x6d4: v6d4 = SLOAD v6d2(0x0)
    0x6d5: v6d5 = GT v6d4, v6d1(0x4f68ca6d8cd91c6000000)
    0x6d7: v6d7 = ISZERO v6d5
    0x6d8: v6d8(0x6ec) = CONST 
    0x6db: JUMPI v6d8(0x6ec), v6d7

    Begin block 0x6dc
    prev=[0x6c8], succ=[0x6ec]
    =================================
    0x6dd: v6dd(0x12) = CONST 
    0x6df: v6df(0xa) = CONST 
    0x6e1: v6e1(0xde0b6b3a7640000) = EXP v6df(0xa), v6dd(0x12)
    0x6e2: v6e2(0xbebc20) = CONST 
    0x6e6: v6e6(0xa56fa5b99019a5c800000) = MUL v6e2(0xbebc20), v6e1(0xde0b6b3a7640000)
    0x6e7: v6e7(0x0) = CONST 
    0x6e9: v6e9 = SLOAD v6e7(0x0)
    0x6ea: v6ea = GT v6e9, v6e6(0xa56fa5b99019a5c800000)
    0x6eb: v6eb = ISZERO v6ea
    0x9074: v9074(0x6ec) = CONST 
    0x9094: JUMP v9074(0x6ec)

    Begin block 0x6ec
    prev=[0x6c8, 0x6dc], succ=[0x6f2, 0x6fd]
    =================================
    0x6ec_0x0: v6ec_0 = PHI v6d5, v6eb
    0x6ed: v6ed = ISZERO v6ec_0
    0x6ee: v6ee(0x6fd) = CONST 
    0x6f1: JUMPI v6ee(0x6fd), v6ed

    Begin block 0x6f2
    prev=[0x6ec], succ=[0x6fc]
    =================================
    0x6f2: v6f2(0x6fc) = CONST 
    0x6f5: v6f5(0x5) = CONST 
    0x6f7: v6f7 = SLOAD v6f5(0x5)
    0x6f8: v6f8(0xf9f) = CONST 
    0x6fb: CALLPRIVATE v6f8(0xf9f), v6f7, v6f2(0x6fc)

    Begin block 0x6fc
    prev=[0x6f2], succ=[0x6fd]
    =================================
    0x9a74: v9a74(0x6fd) = CONST 
    0x9a94: JUMP v9a74(0x6fd)

    Begin block 0x6fd
    prev=[0x6ec, 0x6fc], succ=[0x707]
    =================================
    0x6fe: v6fe(0x707) = CONST 
    0x701: JUMP v6fe(0x707)

    Begin block 0x707
    prev=[0x6fd], succ=[0x708]
    =================================
    0xa474: va474(0x708) = CONST 
    0xa494: JUMP va474(0x708)

    Begin block 0x702
    prev=[0x6c1], succ=[]
    =================================
    0x703: v703(0x0) = CONST 
    0x706: REVERT v703(0x0), v703(0x0)

}

function 0x758(v758arg0, v758arg1, v758arg2) private {
    Begin block 0x758
    prev=[], succ=[0x845]
    =================================
    0x759: v759(0x0) = CONST 
    0x75c: v75c(0x2) = CONST 
    0x75e: v75e(0x0) = CONST 
    0x760: v760 = CALLER 
    0x761: v761(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x776: v776 = AND v761(0xffffffffffffffffffffffffffffffffffffffff), v760
    0x777: v777(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x78c: v78c = AND v777(0xffffffffffffffffffffffffffffffffffffffff), v776
    0x78e: MSTORE v75e(0x0), v78c
    0x78f: v78f(0x20) = CONST 
    0x791: v791(0x20) = ADD v78f(0x20), v75e(0x0)
    0x794: MSTORE v791(0x20), v75c(0x2)
    0x795: v795(0x20) = CONST 
    0x797: v797(0x40) = ADD v795(0x20), v791(0x20)
    0x798: v798(0x0) = CONST 
    0x79a: v79a = SHA3 v798(0x0), v797(0x40)
    0x79b: v79b(0x0) = CONST 
    0x79e: v79e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b3: v7b3 = AND v79e(0xffffffffffffffffffffffffffffffffffffffff), v758arg1
    0x7b4: v7b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c9: v7c9 = AND v7b4(0xffffffffffffffffffffffffffffffffffffffff), v7b3
    0x7cb: MSTORE v79b(0x0), v7c9
    0x7cc: v7cc(0x20) = CONST 
    0x7ce: v7ce(0x20) = ADD v7cc(0x20), v79b(0x0)
    0x7d1: MSTORE v7ce(0x20), v79a
    0x7d2: v7d2(0x20) = CONST 
    0x7d4: v7d4(0x40) = ADD v7d2(0x20), v7ce(0x20)
    0x7d5: v7d5(0x0) = CONST 
    0x7d7: v7d7 = SHA3 v7d5(0x0), v7d4(0x40)
    0x7da: SSTORE v7d7, v758arg0
    0x7dd: v7dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f2: v7f2 = AND v7dd(0xffffffffffffffffffffffffffffffffffffffff), v758arg1
    0x7f3: v7f3 = CALLER 
    0x7f4: v7f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x809: v809 = AND v7f4(0xffffffffffffffffffffffffffffffffffffffff), v7f3
    0x80a: v80a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x82c: v82c(0x40) = CONST 
    0x82e: v82e = MLOAD v82c(0x40)
    0x832: MSTORE v82e, v758arg0
    0x833: v833(0x20) = CONST 
    0x835: v835 = ADD v833(0x20), v82e
    0x839: v839(0x40) = CONST 
    0x83b: v83b = MLOAD v839(0x40)
    0x83e: v83e = SUB v835, v83b
    0x840: LOG3 v83b, v83e, v80a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v809, v7f2
    0x841: v841(0x1) = CONST 
    0xc274: vc274(0x845) = CONST 
    0xc294: JUMP vc274(0x845)

    Begin block 0x845
    prev=[0x758], succ=[]
    =================================
    0x84a: RETURNPRIVATE v758arg2, v841(0x1)

}

function 0x851(v851arg0, v851arg1, v851arg2, v851arg3) private {
    Begin block 0x851
    prev=[], succ=[0x89d, 0x91e]
    =================================
    0x852: v852(0x0) = CONST 
    0x855: v855(0x1) = CONST 
    0x857: v857(0x0) = CONST 
    0x85a: v85a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86f: v86f = AND v85a(0xffffffffffffffffffffffffffffffffffffffff), v851arg2
    0x870: v870(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x885: v885 = AND v870(0xffffffffffffffffffffffffffffffffffffffff), v86f
    0x887: MSTORE v857(0x0), v885
    0x888: v888(0x20) = CONST 
    0x88a: v88a(0x20) = ADD v888(0x20), v857(0x0)
    0x88d: MSTORE v88a(0x20), v855(0x1)
    0x88e: v88e(0x20) = CONST 
    0x890: v890(0x40) = ADD v88e(0x20), v88a(0x20)
    0x891: v891(0x0) = CONST 
    0x893: v893 = SHA3 v891(0x0), v890(0x40)
    0x894: v894 = SLOAD v893
    0x895: v895 = LT v894, v851arg0
    0x896: v896 = ISZERO v895
    0x898: v898 = ISZERO v896
    0x899: v899(0x91e) = CONST 
    0x89c: JUMPI v899(0x91e), v898

    Begin block 0x89d
    prev=[0x851], succ=[0x91e]
    =================================
    0x89f: v89f(0x2) = CONST 
    0x8a1: v8a1(0x0) = CONST 
    0x8a4: v8a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b9: v8b9 = AND v8a4(0xffffffffffffffffffffffffffffffffffffffff), v851arg2
    0x8ba: v8ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cf: v8cf = AND v8ba(0xffffffffffffffffffffffffffffffffffffffff), v8b9
    0x8d1: MSTORE v8a1(0x0), v8cf
    0x8d2: v8d2(0x20) = CONST 
    0x8d4: v8d4(0x20) = ADD v8d2(0x20), v8a1(0x0)
    0x8d7: MSTORE v8d4(0x20), v89f(0x2)
    0x8d8: v8d8(0x20) = CONST 
    0x8da: v8da(0x40) = ADD v8d8(0x20), v8d4(0x20)
    0x8db: v8db(0x0) = CONST 
    0x8dd: v8dd = SHA3 v8db(0x0), v8da(0x40)
    0x8de: v8de(0x0) = CONST 
    0x8e0: v8e0 = CALLER 
    0x8e1: v8e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f6: v8f6 = AND v8e1(0xffffffffffffffffffffffffffffffffffffffff), v8e0
    0x8f7: v8f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90c: v90c = AND v8f7(0xffffffffffffffffffffffffffffffffffffffff), v8f6
    0x90e: MSTORE v8de(0x0), v90c
    0x90f: v90f(0x20) = CONST 
    0x911: v911(0x20) = ADD v90f(0x20), v8de(0x0)
    0x914: MSTORE v911(0x20), v8dd
    0x915: v915(0x20) = CONST 
    0x917: v917(0x40) = ADD v915(0x20), v911(0x20)
    0x918: v918(0x0) = CONST 
    0x91a: v91a = SHA3 v918(0x0), v917(0x40)
    0x91b: v91b = SLOAD v91a
    0x91c: v91c = LT v91b, v851arg0
    0x91d: v91d = ISZERO v91c
    0xcc74: vcc74(0x91e) = CONST 
    0xcc94: JUMP vcc74(0x91e)

    Begin block 0x91e
    prev=[0x851, 0x89d], succ=[0x925, 0x92a]
    =================================
    0x91e_0x0: v91e_0 = PHI v896, v91d
    0x920: v920 = ISZERO v91e_0
    0x921: v921(0x92a) = CONST 
    0x924: JUMPI v921(0x92a), v920

    Begin block 0x925
    prev=[0x91e], succ=[0x92a]
    =================================
    0x926: v926(0x0) = CONST 
    0x929: v929 = GT v851arg0, v926(0x0)
    0xd674: vd674(0x92a) = CONST 
    0xd694: JUMP vd674(0x92a)

    Begin block 0x92a
    prev=[0x91e, 0x925], succ=[0x930, 0xac1]
    =================================
    0x92a_0x0: v92a_0 = PHI v896, v91d, v929
    0x92b: v92b = ISZERO v92a_0
    0x92c: v92c(0xac1) = CONST 
    0x92f: JUMPI v92c(0xac1), v92b

    Begin block 0x930
    prev=[0x92a], succ=[0x3b2f3]
    =================================
    0x931: v931(0x1) = CONST 
    0x933: v933(0x0) = CONST 
    0x936: v936(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94b: v94b = AND v936(0xffffffffffffffffffffffffffffffffffffffff), v851arg1
    0x94c: v94c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x961: v961 = AND v94c(0xffffffffffffffffffffffffffffffffffffffff), v94b
    0x963: MSTORE v933(0x0), v961
    0x964: v964(0x20) = CONST 
    0x966: v966(0x20) = ADD v964(0x20), v933(0x0)
    0x969: MSTORE v966(0x20), v931(0x1)
    0x96a: v96a(0x20) = CONST 
    0x96c: v96c(0x40) = ADD v96a(0x20), v966(0x20)
    0x96d: v96d(0x0) = CONST 
    0x96f: v96f = SHA3 v96d(0x0), v96c(0x40)
    0x970: v970(0x0) = CONST 
    0x974: v974 = SLOAD v96f
    0x975: v975 = ADD v974, v851arg0
    0x97b: SSTORE v96f, v975
    0x97e: v97e(0x1) = CONST 
    0x980: v980(0x0) = CONST 
    0x983: v983(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x998: v998 = AND v983(0xffffffffffffffffffffffffffffffffffffffff), v851arg2
    0x999: v999(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ae: v9ae = AND v999(0xffffffffffffffffffffffffffffffffffffffff), v998
    0x9b0: MSTORE v980(0x0), v9ae
    0x9b1: v9b1(0x20) = CONST 
    0x9b3: v9b3(0x20) = ADD v9b1(0x20), v980(0x0)
    0x9b6: MSTORE v9b3(0x20), v97e(0x1)
    0x9b7: v9b7(0x20) = CONST 
    0x9b9: v9b9(0x40) = ADD v9b7(0x20), v9b3(0x20)
    0x9ba: v9ba(0x0) = CONST 
    0x9bc: v9bc = SHA3 v9ba(0x0), v9b9(0x40)
    0x9bd: v9bd(0x0) = CONST 
    0x9c1: v9c1 = SLOAD v9bc
    0x9c2: v9c2 = SUB v9c1, v851arg0
    0x9c8: SSTORE v9bc, v9c2
    0x9cb: v9cb(0x2) = CONST 
    0x9cd: v9cd(0x0) = CONST 
    0x9d0: v9d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e5: v9e5 = AND v9d0(0xffffffffffffffffffffffffffffffffffffffff), v851arg2
    0x9e6: v9e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fb: v9fb = AND v9e6(0xffffffffffffffffffffffffffffffffffffffff), v9e5
    0x9fd: MSTORE v9cd(0x0), v9fb
    0x9fe: v9fe(0x20) = CONST 
    0xa00: va00(0x20) = ADD v9fe(0x20), v9cd(0x0)
    0xa03: MSTORE va00(0x20), v9cb(0x2)
    0xa04: va04(0x20) = CONST 
    0xa06: va06(0x40) = ADD va04(0x20), va00(0x20)
    0xa07: va07(0x0) = CONST 
    0xa09: va09 = SHA3 va07(0x0), va06(0x40)
    0xa0a: va0a(0x0) = CONST 
    0xa0c: va0c = CALLER 
    0xa0d: va0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa22: va22 = AND va0d(0xffffffffffffffffffffffffffffffffffffffff), va0c
    0xa23: va23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa38: va38 = AND va23(0xffffffffffffffffffffffffffffffffffffffff), va22
    0xa3a: MSTORE va0a(0x0), va38
    0xa3b: va3b(0x20) = CONST 
    0xa3d: va3d(0x20) = ADD va3b(0x20), va0a(0x0)
    0xa40: MSTORE va3d(0x20), va09
    0xa41: va41(0x20) = CONST 
    0xa43: va43(0x40) = ADD va41(0x20), va3d(0x20)
    0xa44: va44(0x0) = CONST 
    0xa46: va46 = SHA3 va44(0x0), va43(0x40)
    0xa47: va47(0x0) = CONST 
    0xa4b: va4b = SLOAD va46
    0xa4c: va4c = SUB va4b, v851arg0
    0xa52: SSTORE va46, va4c
    0xa55: va55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6a: va6a = AND va55(0xffffffffffffffffffffffffffffffffffffffff), v851arg1
    0xa6c: va6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa81: va81 = AND va6c(0xffffffffffffffffffffffffffffffffffffffff), v851arg2
    0xa82: va82(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xaa4: vaa4(0x40) = CONST 
    0xaa6: vaa6 = MLOAD vaa4(0x40)
    0xaaa: MSTORE vaa6, v851arg0
    0xaab: vaab(0x20) = CONST 
    0xaad: vaad = ADD vaab(0x20), vaa6
    0xab1: vab1(0x40) = CONST 
    0xab3: vab3 = MLOAD vab1(0x40)
    0xab6: vab6 = SUB vaad, vab3
    0xab8: LOG3 vab3, vab6, va82(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va81, va6a
    0xab9: vab9(0x1) = CONST 
    0xabd: vabd(0x3b2f3) = CONST 
    0xac0: JUMP vabd(0x3b2f3)

    Begin block 0x3b2f3
    prev=[0x930], succ=[]
    =================================
    0x3b2f9: RETURNPRIVATE v851arg3, vab9(0x1)

    Begin block 0xac1
    prev=[0x92a], succ=[0x3b319]
    =================================
    0xac2: vac2(0x0) = CONST 
    0xac6: vac6(0x3b319) = CONST 
    0xac9: JUMP vac6(0x3b319)

    Begin block 0x3b319
    prev=[0xac1], succ=[]
    =================================
    0x3b31f: RETURNPRIVATE v851arg3, vac2(0x0)

}

function 0xad7(vad7arg0, vad7arg1, vad7arg2, vad7arg3) private {
    Begin block 0xad7
    prev=[], succ=[0xb22, 0xb26]
    =================================
    0xad8: vad8(0x0) = CONST 
    0xada: vada = CALLER 
    0xadb: vadb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf0: vaf0 = AND vadb(0xffffffffffffffffffffffffffffffffffffffff), vada
    0xaf1: vaf1(0x77da9df6507655cdb3ab9277a347ede759f93f) = CONST 
    0xb05: vb05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1a: vb1a(0x77da9df6507655cdb3ab9277a347ede759f93f) = AND vb05(0xffffffffffffffffffffffffffffffffffffffff), vaf1(0x77da9df6507655cdb3ab9277a347ede759f93f)
    0xb1b: vb1b = EQ vb1a(0x77da9df6507655cdb3ab9277a347ede759f93f), vaf0
    0xb1c: vb1c = ISZERO vb1b
    0xb1d: vb1d = ISZERO vb1c
    0xb1e: vb1e(0xb26) = CONST 
    0xb21: JUMPI vb1e(0xb26), vb1d

    Begin block 0xb22
    prev=[0xad7], succ=[]
    =================================
    0xb22: vb22(0x0) = CONST 
    0xb25: REVERT vb22(0x0), vb22(0x0)

    Begin block 0xb26
    prev=[0xad7], succ=[0xb40]
    =================================
    0xb28: vb28(0x3) = CONST 
    0xb2c: SSTORE vb28(0x3), vad7arg2
    0xb2f: vb2f(0x4) = CONST 
    0xb33: SSTORE vb2f(0x4), vad7arg1
    0xb36: vb36(0x5) = CONST 
    0xb3a: SSTORE vb36(0x5), vad7arg0
    0xb3c: vb3c(0x1) = CONST 
    0xea74: vea74(0xb40) = CONST 
    0xea94: JUMP vea74(0xb40)

    Begin block 0xb40
    prev=[0xb26], succ=[0xb41]
    =================================
    0xf474: vf474(0xb41) = CONST 
    0xf494: JUMP vf474(0xb41)

    Begin block 0xb41
    prev=[0xb40], succ=[]
    =================================
    0xb47: RETURNPRIVATE vad7arg3, vb3c(0x1)

}

function 0xb48(vb48arg0) private {
    Begin block 0xb48
    prev=[], succ=[0xb93, 0xb97]
    =================================
    0xb49: vb49(0x0) = CONST 
    0xb4b: vb4b = CALLER 
    0xb4c: vb4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb61: vb61 = AND vb4c(0xffffffffffffffffffffffffffffffffffffffff), vb4b
    0xb62: vb62(0x77da9df6507655cdb3ab9277a347ede759f93f) = CONST 
    0xb76: vb76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8b: vb8b(0x77da9df6507655cdb3ab9277a347ede759f93f) = AND vb76(0xffffffffffffffffffffffffffffffffffffffff), vb62(0x77da9df6507655cdb3ab9277a347ede759f93f)
    0xb8c: vb8c = EQ vb8b(0x77da9df6507655cdb3ab9277a347ede759f93f), vb61
    0xb8d: vb8d = ISZERO vb8c
    0xb8e: vb8e = ISZERO vb8d
    0xb8f: vb8f(0xb97) = CONST 
    0xb92: JUMPI vb8f(0xb97), vb8e

    Begin block 0xb93
    prev=[0xb48], succ=[]
    =================================
    0xb93: vb93(0x0) = CONST 
    0xb96: REVERT vb93(0x0), vb93(0x0)

    Begin block 0xb97
    prev=[0xb48], succ=[0xbfd, 0xc01]
    =================================
    0xb98: vb98(0x77da9df6507655cdb3ab9277a347ede759f93f) = CONST 
    0xbac: vbac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc1: vbc1(0x77da9df6507655cdb3ab9277a347ede759f93f) = AND vbac(0xffffffffffffffffffffffffffffffffffffffff), vb98(0x77da9df6507655cdb3ab9277a347ede759f93f)
    0xbc2: vbc2(0x8fc) = CONST 
    0xbc5: vbc5 = ADDRESS 
    0xbc6: vbc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdb: vbdb = AND vbc6(0xffffffffffffffffffffffffffffffffffffffff), vbc5
    0xbdc: vbdc = BALANCE vbdb
    0xbdf: vbdf = ISZERO vbdc
    0xbe0: vbe0 = MUL vbdf, vbc2(0x8fc)
    0xbe2: vbe2(0x40) = CONST 
    0xbe4: vbe4 = MLOAD vbe2(0x40)
    0xbe5: vbe5(0x0) = CONST 
    0xbe7: vbe7(0x40) = CONST 
    0xbe9: vbe9 = MLOAD vbe7(0x40)
    0xbec: vbec = SUB vbe4, vbe9
    0xbf1: vbf1 = CALL vbe0, vbc1(0x77da9df6507655cdb3ab9277a347ede759f93f), vbdc, vbe9, vbec, vbe9, vbe5(0x0)
    0xbf7: vbf7 = ISZERO vbf1
    0xbf8: vbf8 = ISZERO vbf7
    0xbf9: vbf9(0xc01) = CONST 
    0xbfc: JUMPI vbf9(0xc01), vbf8

    Begin block 0xbfd
    prev=[0xb97], succ=[]
    =================================
    0xbfd: vbfd(0x0) = CONST 
    0xc00: REVERT vbfd(0x0), vbfd(0x0)

    Begin block 0xc01
    prev=[0xb97], succ=[0xc06]
    =================================
    0xc02: vc02(0x1) = CONST 
    0xfe74: vfe74(0xc06) = CONST 
    0xfe94: JUMP vfe74(0xc06)

    Begin block 0xc06
    prev=[0xc01], succ=[0xc07]
    =================================
    0x10874: v10874(0xc07) = CONST 
    0x10894: JUMP v10874(0xc07)

    Begin block 0xc07
    prev=[0xc06], succ=[]
    =================================
    0xc09: RETURNPRIVATE vb48arg0, vc02(0x1)

}

function 0xc0a(vc0aarg0) private {
    Begin block 0xc0a
    prev=[], succ=[0xc55, 0xc59]
    =================================
    0xc0b: vc0b(0x0) = CONST 
    0xc0d: vc0d = CALLER 
    0xc0e: vc0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc23: vc23 = AND vc0e(0xffffffffffffffffffffffffffffffffffffffff), vc0d
    0xc24: vc24(0x77da9df6507655cdb3ab9277a347ede759f93f) = CONST 
    0xc38: vc38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4d: vc4d(0x77da9df6507655cdb3ab9277a347ede759f93f) = AND vc38(0xffffffffffffffffffffffffffffffffffffffff), vc24(0x77da9df6507655cdb3ab9277a347ede759f93f)
    0xc4e: vc4e = EQ vc4d(0x77da9df6507655cdb3ab9277a347ede759f93f), vc23
    0xc4f: vc4f = ISZERO vc4e
    0xc50: vc50 = ISZERO vc4f
    0xc51: vc51(0xc59) = CONST 
    0xc54: JUMPI vc51(0xc59), vc50

    Begin block 0xc55
    prev=[0xc0a], succ=[]
    =================================
    0xc55: vc55(0x0) = CONST 
    0xc58: REVERT vc55(0x0), vc55(0x0)

    Begin block 0xc59
    prev=[0xc0a], succ=[0xc77, 0xc78]
    =================================
    0xc5a: vc5a(0x1) = CONST 
    0xc5c: vc5c(0x6) = CONST 
    0xc5e: vc5e(0x0) = CONST 
    0xc60: vc60(0x100) = CONST 
    0xc63: vc63(0x1) = EXP vc60(0x100), vc5e(0x0)
    0xc65: vc65 = SLOAD vc5c(0x6)
    0xc67: vc67(0xff) = CONST 
    0xc69: vc69(0xff) = MUL vc67(0xff), vc63(0x1)
    0xc6a: vc6a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc69(0xff)
    0xc6b: vc6b = AND vc6a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc65
    0xc6e: vc6e(0x2) = CONST 
    0xc71: vc71(0x0) = GT vc5a(0x1), vc6e(0x2)
    0xc72: vc72(0x1) = ISZERO vc71(0x0)
    0xc73: vc73(0xc78) = CONST 
    0xc76: JUMPI vc73(0xc78), vc72(0x1)

    Begin block 0xc77
    prev=[0xc59], succ=[]
    =================================
    0xc77: THROW 

    Begin block 0xc78
    prev=[0xc59], succ=[0xc82]
    =================================
    0xc79: vc79 = MUL vc5a(0x1), vc63(0x1)
    0xc7a: vc7a = OR vc79, vc6b
    0xc7c: SSTORE vc5c(0x6), vc7a
    0xc7e: vc7e(0x1) = CONST 
    0x11274: v11274(0xc82) = CONST 
    0x11294: JUMP v11274(0xc82)

    Begin block 0xc82
    prev=[0xc78], succ=[0xc83]
    =================================
    0x11c74: v11c74(0xc83) = CONST 
    0x11c94: JUMP v11c74(0xc83)

    Begin block 0xc83
    prev=[0xc82], succ=[]
    =================================
    0xc85: RETURNPRIVATE vc0aarg0, vc7e(0x1)

}

function 0xc93(vc93arg0, vc93arg1) private {
    Begin block 0xc93
    prev=[], succ=[0xcd8]
    =================================
    0xc94: vc94(0x0) = CONST 
    0xc96: vc96(0x1) = CONST 
    0xc98: vc98(0x0) = CONST 
    0xc9b: vc9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb0: vcb0 = AND vc9b(0xffffffffffffffffffffffffffffffffffffffff), vc93arg0
    0xcb1: vcb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc6: vcc6 = AND vcb1(0xffffffffffffffffffffffffffffffffffffffff), vcb0
    0xcc8: MSTORE vc98(0x0), vcc6
    0xcc9: vcc9(0x20) = CONST 
    0xccb: vccb(0x20) = ADD vcc9(0x20), vc98(0x0)
    0xcce: MSTORE vccb(0x20), vc96(0x1)
    0xccf: vccf(0x20) = CONST 
    0xcd1: vcd1(0x40) = ADD vccf(0x20), vccb(0x20)
    0xcd2: vcd2(0x0) = CONST 
    0xcd4: vcd4 = SHA3 vcd2(0x0), vcd1(0x40)
    0xcd5: vcd5 = SLOAD vcd4
    0x12674: v12674(0xcd8) = CONST 
    0x12694: JUMP v12674(0xcd8)

    Begin block 0xcd8
    prev=[0xc93], succ=[]
    =================================
    0xcdc: RETURNPRIVATE vc93arg1, vcd5

}

function 0xd2d(vd2darg0) private {
    Begin block 0xd2d
    prev=[], succ=[0xd78, 0xd7c]
    =================================
    0xd2e: vd2e(0x0) = CONST 
    0xd30: vd30 = CALLER 
    0xd31: vd31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd46: vd46 = AND vd31(0xffffffffffffffffffffffffffffffffffffffff), vd30
    0xd47: vd47(0x77da9df6507655cdb3ab9277a347ede759f93f) = CONST 
    0xd5b: vd5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd70: vd70(0x77da9df6507655cdb3ab9277a347ede759f93f) = AND vd5b(0xffffffffffffffffffffffffffffffffffffffff), vd47(0x77da9df6507655cdb3ab9277a347ede759f93f)
    0xd71: vd71 = EQ vd70(0x77da9df6507655cdb3ab9277a347ede759f93f), vd46
    0xd72: vd72 = ISZERO vd71
    0xd73: vd73 = ISZERO vd72
    0xd74: vd74(0xd7c) = CONST 
    0xd77: JUMPI vd74(0xd7c), vd73

    Begin block 0xd78
    prev=[0xd2d], succ=[]
    =================================
    0xd78: vd78(0x0) = CONST 
    0xd7b: REVERT vd78(0x0), vd78(0x0)

    Begin block 0xd7c
    prev=[0xd2d], succ=[0xd9a, 0xd9b]
    =================================
    0xd7d: vd7d(0x2) = CONST 
    0xd7f: vd7f(0x6) = CONST 
    0xd81: vd81(0x0) = CONST 
    0xd83: vd83(0x100) = CONST 
    0xd86: vd86(0x1) = EXP vd83(0x100), vd81(0x0)
    0xd88: vd88 = SLOAD vd7f(0x6)
    0xd8a: vd8a(0xff) = CONST 
    0xd8c: vd8c(0xff) = MUL vd8a(0xff), vd86(0x1)
    0xd8d: vd8d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vd8c(0xff)
    0xd8e: vd8e = AND vd8d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vd88
    0xd91: vd91(0x2) = CONST 
    0xd94: vd94(0x0) = GT vd7d(0x2), vd91(0x2)
    0xd95: vd95(0x1) = ISZERO vd94(0x0)
    0xd96: vd96(0xd9b) = CONST 
    0xd99: JUMPI vd96(0xd9b), vd95(0x1)

    Begin block 0xd9a
    prev=[0xd7c], succ=[]
    =================================
    0xd9a: THROW 

    Begin block 0xd9b
    prev=[0xd7c], succ=[0xda5]
    =================================
    0xd9c: vd9c = MUL vd7d(0x2), vd86(0x1)
    0xd9d: vd9d = OR vd9c, vd8e
    0xd9f: SSTORE vd7f(0x6), vd9d
    0xda1: vda1(0x1) = CONST 
    0x13074: v13074(0xda5) = CONST 
    0x13094: JUMP v13074(0xda5)

    Begin block 0xda5
    prev=[0xd9b], succ=[0xda6]
    =================================
    0x13a74: v13a74(0xda6) = CONST 
    0x13a94: JUMP v13a74(0xda6)

    Begin block 0xda6
    prev=[0xda5], succ=[]
    =================================
    0xda8: RETURNPRIVATE vd2darg0, vda1(0x1)

}

function 0xda9(vda9arg0, vda9arg1, vda9arg2) private {
    Begin block 0xda9
    prev=[], succ=[0xdf5, 0xdfa]
    =================================
    0xdaa: vdaa(0x0) = CONST 
    0xdad: vdad(0x1) = CONST 
    0xdaf: vdaf(0x0) = CONST 
    0xdb1: vdb1 = CALLER 
    0xdb2: vdb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc7: vdc7 = AND vdb2(0xffffffffffffffffffffffffffffffffffffffff), vdb1
    0xdc8: vdc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddd: vddd = AND vdc8(0xffffffffffffffffffffffffffffffffffffffff), vdc7
    0xddf: MSTORE vdaf(0x0), vddd
    0xde0: vde0(0x20) = CONST 
    0xde2: vde2(0x20) = ADD vde0(0x20), vdaf(0x0)
    0xde5: MSTORE vde2(0x20), vdad(0x1)
    0xde6: vde6(0x20) = CONST 
    0xde8: vde8(0x40) = ADD vde6(0x20), vde2(0x20)
    0xde9: vde9(0x0) = CONST 
    0xdeb: vdeb = SHA3 vde9(0x0), vde8(0x40)
    0xdec: vdec = SLOAD vdeb
    0xded: vded = LT vdec, vda9arg0
    0xdee: vdee = ISZERO vded
    0xdf0: vdf0 = ISZERO vdee
    0xdf1: vdf1(0xdfa) = CONST 
    0xdf4: JUMPI vdf1(0xdfa), vdf0

    Begin block 0xdf5
    prev=[0xda9], succ=[0xdfa]
    =================================
    0xdf6: vdf6(0x0) = CONST 
    0xdf9: vdf9 = GT vda9arg0, vdf6(0x0)
    0x14474: v14474(0xdfa) = CONST 
    0x14494: JUMP v14474(0xdfa)

    Begin block 0xdfa
    prev=[0xda9, 0xdf5], succ=[0xe00, 0xf07]
    =================================
    0xdfa_0x0: vdfa_0 = PHI vdee, vdf9
    0xdfb: vdfb = ISZERO vdfa_0
    0xdfc: vdfc(0xf07) = CONST 
    0xdff: JUMPI vdfc(0xf07), vdfb

    Begin block 0xe00
    prev=[0xdfa], succ=[0x3b33f]
    =================================
    0xe01: ve01(0x1) = CONST 
    0xe03: ve03(0x0) = CONST 
    0xe05: ve05 = CALLER 
    0xe06: ve06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1b: ve1b = AND ve06(0xffffffffffffffffffffffffffffffffffffffff), ve05
    0xe1c: ve1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe31: ve31 = AND ve1c(0xffffffffffffffffffffffffffffffffffffffff), ve1b
    0xe33: MSTORE ve03(0x0), ve31
    0xe34: ve34(0x20) = CONST 
    0xe36: ve36(0x20) = ADD ve34(0x20), ve03(0x0)
    0xe39: MSTORE ve36(0x20), ve01(0x1)
    0xe3a: ve3a(0x20) = CONST 
    0xe3c: ve3c(0x40) = ADD ve3a(0x20), ve36(0x20)
    0xe3d: ve3d(0x0) = CONST 
    0xe3f: ve3f = SHA3 ve3d(0x0), ve3c(0x40)
    0xe40: ve40(0x0) = CONST 
    0xe44: ve44 = SLOAD ve3f
    0xe45: ve45 = SUB ve44, vda9arg0
    0xe4b: SSTORE ve3f, ve45
    0xe4e: ve4e(0x1) = CONST 
    0xe50: ve50(0x0) = CONST 
    0xe53: ve53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe68: ve68 = AND ve53(0xffffffffffffffffffffffffffffffffffffffff), vda9arg1
    0xe69: ve69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7e: ve7e = AND ve69(0xffffffffffffffffffffffffffffffffffffffff), ve68
    0xe80: MSTORE ve50(0x0), ve7e
    0xe81: ve81(0x20) = CONST 
    0xe83: ve83(0x20) = ADD ve81(0x20), ve50(0x0)
    0xe86: MSTORE ve83(0x20), ve4e(0x1)
    0xe87: ve87(0x20) = CONST 
    0xe89: ve89(0x40) = ADD ve87(0x20), ve83(0x20)
    0xe8a: ve8a(0x0) = CONST 
    0xe8c: ve8c = SHA3 ve8a(0x0), ve89(0x40)
    0xe8d: ve8d(0x0) = CONST 
    0xe91: ve91 = SLOAD ve8c
    0xe92: ve92 = ADD ve91, vda9arg0
    0xe98: SSTORE ve8c, ve92
    0xe9b: ve9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb0: veb0 = AND ve9b(0xffffffffffffffffffffffffffffffffffffffff), vda9arg1
    0xeb1: veb1 = CALLER 
    0xeb2: veb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec7: vec7 = AND veb2(0xffffffffffffffffffffffffffffffffffffffff), veb1
    0xec8: vec8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xeea: veea(0x40) = CONST 
    0xeec: veec = MLOAD veea(0x40)
    0xef0: MSTORE veec, vda9arg0
    0xef1: vef1(0x20) = CONST 
    0xef3: vef3 = ADD vef1(0x20), veec
    0xef7: vef7(0x40) = CONST 
    0xef9: vef9 = MLOAD vef7(0x40)
    0xefc: vefc = SUB vef3, vef9
    0xefe: LOG3 vef9, vefc, vec8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vec7, veb0
    0xeff: veff(0x1) = CONST 
    0xf03: vf03(0x3b33f) = CONST 
    0xf06: JUMP vf03(0x3b33f)

    Begin block 0x3b33f
    prev=[0xe00], succ=[]
    =================================
    0x3b344: RETURNPRIVATE vda9arg2, veff(0x1)

    Begin block 0xf07
    prev=[0xdfa], succ=[0x3b364]
    =================================
    0xf08: vf08(0x0) = CONST 
    0xf0c: vf0c(0x3b364) = CONST 
    0xf0f: JUMP vf0c(0x3b364)

    Begin block 0x3b364
    prev=[0xf07], succ=[]
    =================================
    0x3b369: RETURNPRIVATE vda9arg2, vf08(0x0)

}

function currentPhase()() public {
    Begin block 0xf0
    prev=[], succ=[0xf7, 0xfb]
    =================================
    0xf1: vf1 = CALLVALUE 
    0xf2: vf2 = ISZERO vf1
    0xf3: vf3(0xfb) = CONST 
    0xf6: JUMPI vf3(0xfb), vf2

    Begin block 0xf7
    prev=[0xf0], succ=[]
    =================================
    0xf7: vf7(0x0) = CONST 
    0xfa: REVERT vf7(0x0), vf7(0x0)

    Begin block 0xfb
    prev=[0xf0], succ=[0x70c]
    =================================
    0xfc: vfc(0x103) = CONST 
    0xff: vff(0x70c) = CONST 
    0x102: JUMP vff(0x70c)

    Begin block 0x70c
    prev=[0xfb], succ=[0x103]
    =================================
    0x70d: v70d(0x6) = CONST 
    0x70f: v70f(0x0) = CONST 
    0x712: v712 = SLOAD v70d(0x6)
    0x714: v714(0x100) = CONST 
    0x717: v717(0x1) = EXP v714(0x100), v70f(0x0)
    0x719: v719 = DIV v712, v717(0x1)
    0x71a: v71a(0xff) = CONST 
    0x71c: v71c = AND v71a(0xff), v719
    0x71e: JUMP vfc(0x103)

    Begin block 0x103
    prev=[0x70c], succ=[0x112, 0x113]
    =================================
    0x104: v104(0x40) = CONST 
    0x106: v106 = MLOAD v104(0x40)
    0x109: v109(0x2) = CONST 
    0x10c: v10c = GT v71c, v109(0x2)
    0x10d: v10d = ISZERO v10c
    0x10e: v10e(0x113) = CONST 
    0x111: JUMPI v10e(0x113), v10d

    Begin block 0x112
    prev=[0x103], succ=[]
    =================================
    0x112: THROW 

    Begin block 0x113
    prev=[0x103], succ=[]
    =================================
    0x114: v114(0xff) = CONST 
    0x116: v116 = AND v114(0xff), v71c
    0x118: MSTORE v106, v116
    0x119: v119(0x20) = CONST 
    0x11b: v11b = ADD v119(0x20), v106
    0x11f: v11f(0x40) = CONST 
    0x121: v121 = MLOAD v11f(0x40)
    0x124: v124 = SUB v11b, v121
    0x126: RETURN v121, v124

}

function 0xf17(vf17arg0, vf17arg1, vf17arg2) private {
    Begin block 0xf17
    prev=[], succ=[0xf99]
    =================================
    0xf18: vf18(0x0) = CONST 
    0xf1a: vf1a(0x2) = CONST 
    0xf1c: vf1c(0x0) = CONST 
    0xf1f: vf1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf34: vf34 = AND vf1f(0xffffffffffffffffffffffffffffffffffffffff), vf17arg1
    0xf35: vf35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4a: vf4a = AND vf35(0xffffffffffffffffffffffffffffffffffffffff), vf34
    0xf4c: MSTORE vf1c(0x0), vf4a
    0xf4d: vf4d(0x20) = CONST 
    0xf4f: vf4f(0x20) = ADD vf4d(0x20), vf1c(0x0)
    0xf52: MSTORE vf4f(0x20), vf1a(0x2)
    0xf53: vf53(0x20) = CONST 
    0xf55: vf55(0x40) = ADD vf53(0x20), vf4f(0x20)
    0xf56: vf56(0x0) = CONST 
    0xf58: vf58 = SHA3 vf56(0x0), vf55(0x40)
    0xf59: vf59(0x0) = CONST 
    0xf5c: vf5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf71: vf71 = AND vf5c(0xffffffffffffffffffffffffffffffffffffffff), vf17arg0
    0xf72: vf72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf87: vf87 = AND vf72(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0xf89: MSTORE vf59(0x0), vf87
    0xf8a: vf8a(0x20) = CONST 
    0xf8c: vf8c(0x20) = ADD vf8a(0x20), vf59(0x0)
    0xf8f: MSTORE vf8c(0x20), vf58
    0xf90: vf90(0x20) = CONST 
    0xf92: vf92(0x40) = ADD vf90(0x20), vf8c(0x20)
    0xf93: vf93(0x0) = CONST 
    0xf95: vf95 = SHA3 vf93(0x0), vf92(0x40)
    0xf96: vf96 = SLOAD vf95
    0x15874: v15874(0xf99) = CONST 
    0x15894: JUMP v15874(0xf99)

    Begin block 0xf99
    prev=[0xf17], succ=[]
    =================================
    0xf9e: RETURNPRIVATE vf17arg2, vf96

}

function 0xf9f(vf9farg0, vf9farg1) private {
    Begin block 0xf9f
    prev=[], succ=[0xfb6]
    =================================
    0xfa0: vfa0(0x0) = CONST 
    0xfa3: vfa3(0x0) = CONST 
    0xfa5: vfa5(0x12) = CONST 
    0xfa7: vfa7(0xa) = CONST 
    0xfa9: vfa9(0xde0b6b3a7640000) = EXP vfa7(0xa), vfa5(0x12)
    0xfad: vfad(0xfb6) = CONST 
    0xfb0: vfb0 = CALLVALUE 
    0xfb2: vfb2(0x1092) = CONST 
    0xfb5: vfb5_0 = CALLPRIVATE vfb2(0x1092), vf9farg0, vfb0, vfad(0xfb6)

    Begin block 0xfb6
    prev=[0xf9f], succ=[0xfc5]
    =================================
    0xfb7: vfb7 = MUL vfb5_0, vfa9(0xde0b6b3a7640000)
    0xfba: vfba(0xfc5) = CONST 
    0xfbd: vfbd(0x0) = CONST 
    0xfbf: vfbf = SLOAD vfbd(0x0)
    0xfc1: vfc1(0x10d4) = CONST 
    0xfc4: vfc4_0 = CALLPRIVATE vfc1(0x10d4), vfb7, vfbf, vfba(0xfc5)

    Begin block 0xfc5
    prev=[0xfb6], succ=[0xfda, 0xfde]
    =================================
    0xfc9: vfc9(0x12) = CONST 
    0xfcb: vfcb(0xa) = CONST 
    0xfcd: vfcd(0xde0b6b3a7640000) = EXP vfcb(0xa), vfc9(0x12)
    0xfce: vfce(0xbebc20) = CONST 
    0xfd2: vfd2(0xa56fa5b99019a5c800000) = MUL vfce(0xbebc20), vfcd(0xde0b6b3a7640000)
    0xfd3: vfd3 = GT vfd2(0xa56fa5b99019a5c800000), vfc4_0
    0xfd4: vfd4 = ISZERO vfd3
    0xfd5: vfd5 = ISZERO vfd4
    0xfd6: vfd6(0xfde) = CONST 
    0xfd9: JUMPI vfd6(0xfde), vfd5

    Begin block 0xfda
    prev=[0xfc5], succ=[]
    =================================
    0xfda: vfda(0x0) = CONST 
    0xfdd: REVERT vfda(0x0), vfda(0x0)

    Begin block 0xfde
    prev=[0xfc5], succ=[0x1037]
    =================================
    0xfe0: vfe0(0x1) = CONST 
    0xfe2: vfe2(0x0) = CONST 
    0xfe4: vfe4 = CALLER 
    0xfe5: vfe5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xffa: vffa = AND vfe5(0xffffffffffffffffffffffffffffffffffffffff), vfe4
    0xffb: vffb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1010: v1010 = AND vffb(0xffffffffffffffffffffffffffffffffffffffff), vffa
    0x1012: MSTORE vfe2(0x0), v1010
    0x1013: v1013(0x20) = CONST 
    0x1015: v1015(0x20) = ADD v1013(0x20), vfe2(0x0)
    0x1018: MSTORE v1015(0x20), vfe0(0x1)
    0x1019: v1019(0x20) = CONST 
    0x101b: v101b(0x40) = ADD v1019(0x20), v1015(0x20)
    0x101c: v101c(0x0) = CONST 
    0x101e: v101e = SHA3 v101c(0x0), v101b(0x40)
    0x101f: v101f(0x0) = CONST 
    0x1023: v1023 = SLOAD v101e
    0x1024: v1024 = ADD v1023, vfb7
    0x102a: SSTORE v101e, v1024
    0x102c: v102c(0x1037) = CONST 
    0x102f: v102f(0x0) = CONST 
    0x1031: v1031 = SLOAD v102f(0x0)
    0x1033: v1033(0x10d4) = CONST 
    0x1036: v1036_0 = CALLPRIVATE v1033(0x10d4), vfb7, v1031, v102c(0x1037)

    Begin block 0x1037
    prev=[0xfde], succ=[0x108c]
    =================================
    0x1038: v1038(0x0) = CONST 
    0x103c: SSTORE v1038(0x0), v1036_0
    0x103e: v103e = CALLER 
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1054: v1054 = AND v103f(0xffffffffffffffffffffffffffffffffffffffff), v103e
    0x1055: v1055(0x3573df50559e5db324eda7d7876730ce0f23d9e5ac3790c20a3d0c2f540ce662) = CONST 
    0x1077: v1077(0x40) = CONST 
    0x1079: v1079 = MLOAD v1077(0x40)
    0x107d: MSTORE v1079, vfb7
    0x107e: v107e(0x20) = CONST 
    0x1080: v1080 = ADD v107e(0x20), v1079
    0x1084: v1084(0x40) = CONST 
    0x1086: v1086 = MLOAD v1084(0x40)
    0x1089: v1089 = SUB v1080, v1086
    0x108b: LOG2 v1086, v1089, v1055(0x3573df50559e5db324eda7d7876730ce0f23d9e5ac3790c20a3d0c2f540ce662), v1054
    0x16274: v16274(0x108c) = CONST 
    0x16294: JUMP v16274(0x108c)

    Begin block 0x108c
    prev=[0x1037], succ=[]
    =================================
    0x1091: RETURNPRIVATE vf9farg1

}

