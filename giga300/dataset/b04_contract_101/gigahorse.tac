// ---- Gigahorse recovered facts ----
// Contract: b04_contract_101
// Public functions (7):
//   fallback()  [0x00000000]
//   getCount()  [0xa87d942c]
//   owner()  [0x8da5cb5b]
//   renounceOwnership()  [0x715018a6]
//   toggle()  [0x40a3d246]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// Access-guarded functions (1):
//   renounceOwnership() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x52d4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xcd4: vcd4(0x52d4) = CONST 
    0xcf4: JUMPI vcd4(0x52d4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x5cd4]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x3ccfd60b) = CONST 
    0x3b: v3b = EQ v34, v35(0x3ccfd60b)
    0x16d4: v16d4(0x5cd4) = CONST 
    0x16f4: JUMPI v16d4(0x5cd4), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x66d4]
    =================================
    0x41: v41(0x40a3d246) = CONST 
    0x46: v46 = EQ v41(0x40a3d246), v34
    0x20d4: v20d4(0x66d4) = CONST 
    0x20f4: JUMPI v20d4(0x66d4), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x70d4]
    =================================
    0x4c: v4c(0x715018a6) = CONST 
    0x51: v51 = EQ v4c(0x715018a6), v34
    0x2ad4: v2ad4(0x70d4) = CONST 
    0x2af4: JUMPI v2ad4(0x70d4), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x7ad4]
    =================================
    0x57: v57(0x8da5cb5b) = CONST 
    0x5c: v5c = EQ v57(0x8da5cb5b), v34
    0x34d4: v34d4(0x7ad4) = CONST 
    0x34f4: JUMPI v34d4(0x7ad4), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x84d4]
    =================================
    0x62: v62(0xa87d942c) = CONST 
    0x67: v67 = EQ v62(0xa87d942c), v34
    0x3ed4: v3ed4(0x84d4) = CONST 
    0x3ef4: JUMPI v3ed4(0x84d4), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x52d4, 0x8ed4]
    =================================
    0x6d: v6d(0xf2fde38b) = CONST 
    0x72: v72 = EQ v6d(0xf2fde38b), v34
    0x48d4: v48d4(0x8ed4) = CONST 
    0x48f4: JUMPI v48d4(0x8ed4), v72

    Begin block 0x52d4
    prev=[0x0, 0x6c], succ=[]
    =================================
    0x52f4: v52f4(0x77) = CONST 
    0x5314: CALLPRIVATE v52f4(0x77)

    Begin block 0x8ed4
    prev=[0x6c], succ=[]
    =================================
    0x8ef4: v8ef4(0x108) = CONST 
    0x8f14: CALLPRIVATE v8ef4(0x108)

    Begin block 0x84d4
    prev=[0x61], succ=[]
    =================================
    0x84f4: v84f4(0xe1) = CONST 
    0x8514: CALLPRIVATE v84f4(0xe1)

    Begin block 0x7ad4
    prev=[0x56], succ=[]
    =================================
    0x7af4: v7af4(0xb0) = CONST 
    0x7b14: CALLPRIVATE v7af4(0xb0)

    Begin block 0x70d4
    prev=[0x4b], succ=[]
    =================================
    0x70f4: v70f4(0x9b) = CONST 
    0x7114: CALLPRIVATE v70f4(0x9b)

    Begin block 0x66d4
    prev=[0x40], succ=[]
    =================================
    0x66f4: v66f4(0x93) = CONST 
    0x6714: CALLPRIVATE v66f4(0x93)

    Begin block 0x5cd4
    prev=[0xd], succ=[]
    =================================
    0x5cf4: v5cf4(0x7c) = CONST 
    0x5d14: CALLPRIVATE v5cf4(0x7c)

}

function transferOwnership(address)() public {
    Begin block 0x108
    prev=[], succ=[0x110, 0x114]
    =================================
    0x109: v109 = CALLVALUE 
    0x10b: v10b = ISZERO v109
    0x10c: v10c(0x114) = CONST 
    0x10f: JUMPI v10c(0x114), v10b

    Begin block 0x110
    prev=[0x108], succ=[]
    =================================
    0x110: v110(0x0) = CONST 
    0x113: REVERT v110(0x0), v110(0x0)

    Begin block 0x114
    prev=[0x108], succ=[0x615]
    =================================
    0x116: v116(0x615) = CONST 
    0x119: v119(0x1) = CONST 
    0x11b: v11b(0xa0) = CONST 
    0x11d: v11d(0x2) = CONST 
    0x11f: v11f(0x10000000000000000000000000000000000000000) = EXP v11d(0x2), v11b(0xa0)
    0x120: v120(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11f(0x10000000000000000000000000000000000000000), v119(0x1)
    0x121: v121(0x4) = CONST 
    0x123: v123 = CALLDATALOAD v121(0x4)
    0x124: v124 = AND v123, v120(0xffffffffffffffffffffffffffffffffffffffff)
    0x125: v125(0x219) = CONST 
    0x128: CALLPRIVATE v125(0x219), v124, v116(0x615)

    Begin block 0x615
    prev=[0x114], succ=[]
    =================================
    0x616: STOP 

}

function 0x129(v129arg0) private {
    Begin block 0x129
    prev=[], succ=[0x13c, 0x140]
    =================================
    0x12a: v12a(0x0) = CONST 
    0x12c: v12c = SLOAD v12a(0x0)
    0x12d: v12d(0x1) = CONST 
    0x12f: v12f(0xa0) = CONST 
    0x131: v131(0x2) = CONST 
    0x133: v133(0x10000000000000000000000000000000000000000) = EXP v131(0x2), v12f(0xa0)
    0x134: v134(0xffffffffffffffffffffffffffffffffffffffff) = SUB v133(0x10000000000000000000000000000000000000000), v12d(0x1)
    0x135: v135 = AND v134(0xffffffffffffffffffffffffffffffffffffffff), v12c
    0x136: v136 = CALLER 
    0x137: v137 = EQ v136, v135
    0x138: v138(0x140) = CONST 
    0x13b: JUMPI v138(0x140), v137

    Begin block 0x13c
    prev=[0x129], succ=[]
    =================================
    0x13c: v13c(0x0) = CONST 
    0x13f: REVERT v13c(0x0), v13c(0x0)

    Begin block 0x140
    prev=[0x129], succ=[0x172, 0x636]
    =================================
    0x141: v141(0x0) = CONST 
    0x144: v144 = SLOAD v141(0x0)
    0x145: v145(0x40) = CONST 
    0x147: v147 = MLOAD v145(0x40)
    0x148: v148(0x1) = CONST 
    0x14a: v14a(0xa0) = CONST 
    0x14c: v14c(0x2) = CONST 
    0x14e: v14e(0x10000000000000000000000000000000000000000) = EXP v14c(0x2), v14a(0xa0)
    0x14f: v14f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14e(0x10000000000000000000000000000000000000000), v148(0x1)
    0x152: v152 = AND v144, v14f(0xffffffffffffffffffffffffffffffffffffffff)
    0x154: v154 = ADDRESS 
    0x155: v155 = BALANCE v154
    0x157: v157 = ISZERO v155
    0x158: v158(0x8fc) = CONST 
    0x15b: v15b = MUL v158(0x8fc), v157
    0x165: v165 = CALL v15b, v152, v155, v147, v141(0x0), v147, v141(0x0)
    0x16b: v16b = ISZERO v165
    0x16d: v16d = ISZERO v16b
    0x16e: v16e(0x636) = CONST 
    0x171: JUMPI v16e(0x636), v16d

    Begin block 0x172
    prev=[0x140], succ=[]
    =================================
    0x172: v172 = RETURNDATASIZE 
    0x173: v173(0x0) = CONST 
    0x176: RETURNDATACOPY v173(0x0), v173(0x0), v172
    0x177: v177 = RETURNDATASIZE 
    0x178: v178(0x0) = CONST 
    0x17a: REVERT v178(0x0), v177

    Begin block 0x636
    prev=[0x140], succ=[]
    =================================
    0x638: RETURNPRIVATE v129arg0

}

function 0x219(v219arg0, v219arg1) private {
    Begin block 0x219
    prev=[], succ=[0x22c, 0x230]
    =================================
    0x21a: v21a(0x0) = CONST 
    0x21c: v21c = SLOAD v21a(0x0)
    0x21d: v21d(0x1) = CONST 
    0x21f: v21f(0xa0) = CONST 
    0x221: v221(0x2) = CONST 
    0x223: v223(0x10000000000000000000000000000000000000000) = EXP v221(0x2), v21f(0xa0)
    0x224: v224(0xffffffffffffffffffffffffffffffffffffffff) = SUB v223(0x10000000000000000000000000000000000000000), v21d(0x1)
    0x225: v225 = AND v224(0xffffffffffffffffffffffffffffffffffffffff), v21c
    0x226: v226 = CALLER 
    0x227: v227 = EQ v226, v225
    0x228: v228(0x230) = CONST 
    0x22b: JUMPI v228(0x230), v227

    Begin block 0x22c
    prev=[0x219], succ=[]
    =================================
    0x22c: v22c(0x0) = CONST 
    0x22f: REVERT v22c(0x0), v22c(0x0)

    Begin block 0x230
    prev=[0x219], succ=[0x245, 0x249]
    =================================
    0x231: v231(0x658) = CONST 
    0x235: v235(0x1) = CONST 
    0x237: v237(0xa0) = CONST 
    0x239: v239(0x2) = CONST 
    0x23b: v23b(0x10000000000000000000000000000000000000000) = EXP v239(0x2), v237(0xa0)
    0x23c: v23c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23b(0x10000000000000000000000000000000000000000), v235(0x1)
    0x23e: v23e = AND v219arg0, v23c(0xffffffffffffffffffffffffffffffffffffffff)
    0x23f: v23f = ISZERO v23e
    0x240: v240 = ISZERO v23f
    0x241: v241(0x249) = CONST 
    0x244: JUMPI v241(0x249), v240

    Begin block 0x245
    prev=[0x230], succ=[]
    =================================
    0x245: v245(0x0) = CONST 
    0x248: REVERT v245(0x0), v245(0x0)

    Begin block 0x249
    prev=[0x230], succ=[0x658]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: v24d = SLOAD v24a(0x0)
    0x24e: v24e(0x40) = CONST 
    0x250: v250 = MLOAD v24e(0x40)
    0x251: v251(0x1) = CONST 
    0x253: v253(0xa0) = CONST 
    0x255: v255(0x2) = CONST 
    0x257: v257(0x10000000000000000000000000000000000000000) = EXP v255(0x2), v253(0xa0)
    0x258: v258(0xffffffffffffffffffffffffffffffffffffffff) = SUB v257(0x10000000000000000000000000000000000000000), v251(0x1)
    0x25b: v25b = AND v219arg0, v258(0xffffffffffffffffffffffffffffffffffffffff)
    0x25e: v25e = AND v24d, v258(0xffffffffffffffffffffffffffffffffffffffff)
    0x260: v260(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x282: LOG3 v250, v24a(0x0), v260(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v25e, v25b
    0x283: v283(0x0) = CONST 
    0x286: v286 = SLOAD v283(0x0)
    0x287: v287(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29c: v29c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v287(0xffffffffffffffffffffffffffffffffffffffff)
    0x29d: v29d = AND v29c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v286
    0x29e: v29e(0x1) = CONST 
    0x2a0: v2a0(0xa0) = CONST 
    0x2a2: v2a2(0x2) = CONST 
    0x2a4: v2a4(0x10000000000000000000000000000000000000000) = EXP v2a2(0x2), v2a0(0xa0)
    0x2a5: v2a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a4(0x10000000000000000000000000000000000000000), v29e(0x1)
    0x2a9: v2a9 = AND v2a5(0xffffffffffffffffffffffffffffffffffffffff), v219arg0
    0x2ad: v2ad = OR v2a9, v29d
    0x2af: SSTORE v283(0x0), v2ad
    0x2b0: JUMP v231(0x658)

    Begin block 0x658
    prev=[0x249], succ=[]
    =================================
    0x65a: RETURNPRIVATE v219arg1

}

function fallback()() public {
    Begin block 0x77
    prev=[], succ=[]
    =================================
    0x78: v78(0x0) = CONST 
    0x7b: REVERT v78(0x0), v78(0x0)

}

function withdraw()() public {
    Begin block 0x7c
    prev=[], succ=[0x84, 0x88]
    =================================
    0x7d: v7d = CALLVALUE 
    0x7f: v7f = ISZERO v7d
    0x80: v80(0x88) = CONST 
    0x83: JUMPI v80(0x88), v7f

    Begin block 0x84
    prev=[0x7c], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

    Begin block 0x88
    prev=[0x7c], succ=[0x5b2]
    =================================
    0x8a: v8a(0x5b2) = CONST 
    0x8d: v8d(0x129) = CONST 
    0x90: CALLPRIVATE v8d(0x129), v8a(0x5b2)

    Begin block 0x5b2
    prev=[0x88], succ=[]
    =================================
    0x5b3: STOP 

}

function toggle()() public {
    Begin block 0x93
    prev=[], succ=[0x17e]
    =================================
    0x94: v94(0x5d3) = CONST 
    0x97: v97(0x17e) = CONST 
    0x9a: JUMP v97(0x17e)

    Begin block 0x17e
    prev=[0x93], succ=[0x189, 0x18d]
    =================================
    0x17f: v17f(0x1) = CONST 
    0x181: v181 = SLOAD v17f(0x1)
    0x182: v182 = CALLVALUE 
    0x183: v183 = LT v182, v181
    0x184: v184 = ISZERO v183
    0x185: v185(0x18d) = CONST 
    0x188: JUMPI v185(0x18d), v184

    Begin block 0x189
    prev=[0x17e], succ=[]
    =================================
    0x189: v189(0x0) = CONST 
    0x18c: REVERT v189(0x0), v189(0x0)

    Begin block 0x18d
    prev=[0x17e], succ=[0x5d3]
    =================================
    0x18e: v18e(0x2) = CONST 
    0x191: v191 = SLOAD v18e(0x2)
    0x192: v192(0x1) = CONST 
    0x194: v194 = ADD v192(0x1), v191
    0x196: SSTORE v18e(0x2), v194
    0x197: JUMP v94(0x5d3)

    Begin block 0x5d3
    prev=[0x18d], succ=[]
    =================================
    0x5d4: STOP 

}

function renounceOwnership()() public {
    Begin block 0x9b
    prev=[], succ=[0xa3, 0xa7]
    =================================
    0x9c: v9c = CALLVALUE 
    0x9e: v9e = ISZERO v9c
    0x9f: v9f(0xa7) = CONST 
    0xa2: JUMPI v9f(0xa7), v9e

    Begin block 0xa3
    prev=[0x9b], succ=[]
    =================================
    0xa3: va3(0x0) = CONST 
    0xa6: REVERT va3(0x0), va3(0x0)

    Begin block 0xa7
    prev=[0x9b], succ=[0x198]
    =================================
    0xa9: va9(0x5f4) = CONST 
    0xac: vac(0x198) = CONST 
    0xaf: JUMP vac(0x198)

    Begin block 0x198
    prev=[0xa7], succ=[0x1ab, 0x1af]
    =================================
    0x199: v199(0x0) = CONST 
    0x19b: v19b = SLOAD v199(0x0)
    0x19c: v19c(0x1) = CONST 
    0x19e: v19e(0xa0) = CONST 
    0x1a0: v1a0(0x2) = CONST 
    0x1a2: v1a2(0x10000000000000000000000000000000000000000) = EXP v1a0(0x2), v19e(0xa0)
    0x1a3: v1a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a2(0x10000000000000000000000000000000000000000), v19c(0x1)
    0x1a4: v1a4 = AND v1a3(0xffffffffffffffffffffffffffffffffffffffff), v19b
    0x1a5: v1a5 = CALLER 
    0x1a6: v1a6 = EQ v1a5, v1a4
    0x1a7: v1a7(0x1af) = CONST 
    0x1aa: JUMPI v1a7(0x1af), v1a6

    Begin block 0x1ab
    prev=[0x198], succ=[]
    =================================
    0x1ab: v1ab(0x0) = CONST 
    0x1ae: REVERT v1ab(0x0), v1ab(0x0)

    Begin block 0x1af
    prev=[0x198], succ=[0x5f4]
    =================================
    0x1b0: v1b0(0x0) = CONST 
    0x1b3: v1b3 = SLOAD v1b0(0x0)
    0x1b4: v1b4(0x40) = CONST 
    0x1b6: v1b6 = MLOAD v1b4(0x40)
    0x1b7: v1b7(0x1) = CONST 
    0x1b9: v1b9(0xa0) = CONST 
    0x1bb: v1bb(0x2) = CONST 
    0x1bd: v1bd(0x10000000000000000000000000000000000000000) = EXP v1bb(0x2), v1b9(0xa0)
    0x1be: v1be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bd(0x10000000000000000000000000000000000000000), v1b7(0x1)
    0x1c1: v1c1 = AND v1b3, v1be(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c3: v1c3(0xf8df31144d9c2f0f6b59d69b8b98abd5459d07f2742c4df920b25aae33c64820) = CONST 
    0x1e5: LOG2 v1b6, v1b0(0x0), v1c3(0xf8df31144d9c2f0f6b59d69b8b98abd5459d07f2742c4df920b25aae33c64820), v1c1
    0x1e6: v1e6(0x0) = CONST 
    0x1e9: v1e9 = SLOAD v1e6(0x0)
    0x1ea: v1ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ff: v1ff(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x200: v200 = AND v1ff(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1e9
    0x202: SSTORE v1e6(0x0), v200
    0x203: JUMP va9(0x5f4)

    Begin block 0x5f4
    prev=[0x1af], succ=[]
    =================================
    0x5f5: STOP 

}

function owner()() public {
    Begin block 0xb0
    prev=[], succ=[0xb8, 0xbc]
    =================================
    0xb1: vb1 = CALLVALUE 
    0xb3: vb3 = ISZERO vb1
    0xb4: vb4(0xbc) = CONST 
    0xb7: JUMPI vb4(0xbc), vb3

    Begin block 0xb8
    prev=[0xb0], succ=[]
    =================================
    0xb8: vb8(0x0) = CONST 
    0xbb: REVERT vb8(0x0), vb8(0x0)

    Begin block 0xbc
    prev=[0xb0], succ=[0x204]
    =================================
    0xbe: vbe(0xc5) = CONST 
    0xc1: vc1(0x204) = CONST 
    0xc4: JUMP vc1(0x204)

    Begin block 0x204
    prev=[0xbc], succ=[0xc5]
    =================================
    0x205: v205(0x0) = CONST 
    0x207: v207 = SLOAD v205(0x0)
    0x208: v208(0x1) = CONST 
    0x20a: v20a(0xa0) = CONST 
    0x20c: v20c(0x2) = CONST 
    0x20e: v20e(0x10000000000000000000000000000000000000000) = EXP v20c(0x2), v20a(0xa0)
    0x20f: v20f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20e(0x10000000000000000000000000000000000000000), v208(0x1)
    0x210: v210 = AND v20f(0xffffffffffffffffffffffffffffffffffffffff), v207
    0x212: JUMP vbe(0xc5)

    Begin block 0xc5
    prev=[0x204], succ=[]
    =================================
    0xc6: vc6(0x40) = CONST 
    0xc9: vc9 = MLOAD vc6(0x40)
    0xca: vca(0x1) = CONST 
    0xcc: vcc(0xa0) = CONST 
    0xce: vce(0x2) = CONST 
    0xd0: vd0(0x10000000000000000000000000000000000000000) = EXP vce(0x2), vcc(0xa0)
    0xd1: vd1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd0(0x10000000000000000000000000000000000000000), vca(0x1)
    0xd4: vd4 = AND v210, vd1(0xffffffffffffffffffffffffffffffffffffffff)
    0xd6: MSTORE vc9, vd4
    0xd7: vd7 = MLOAD vc6(0x40)
    0xdb: vdb = SUB vc9, vd7
    0xdc: vdc(0x20) = CONST 
    0xde: vde = ADD vdc(0x20), vdb
    0xe0: RETURN vd7, vde

}

function getCount()() public {
    Begin block 0xe1
    prev=[], succ=[0xe9, 0xed]
    =================================
    0xe2: ve2 = CALLVALUE 
    0xe4: ve4 = ISZERO ve2
    0xe5: ve5(0xed) = CONST 
    0xe8: JUMPI ve5(0xed), ve4

    Begin block 0xe9
    prev=[0xe1], succ=[]
    =================================
    0xe9: ve9(0x0) = CONST 
    0xec: REVERT ve9(0x0), ve9(0x0)

    Begin block 0xed
    prev=[0xe1], succ=[0x213]
    =================================
    0xef: vef(0xf6) = CONST 
    0xf2: vf2(0x213) = CONST 
    0xf5: JUMP vf2(0x213)

    Begin block 0x213
    prev=[0xed], succ=[0xf6]
    =================================
    0x214: v214(0x2) = CONST 
    0x216: v216 = SLOAD v214(0x2)
    0x218: JUMP vef(0xf6)

    Begin block 0xf6
    prev=[0x213], succ=[]
    =================================
    0xf7: vf7(0x40) = CONST 
    0xfa: vfa = MLOAD vf7(0x40)
    0xfd: MSTORE vfa, v216
    0xfe: vfe = MLOAD vf7(0x40)
    0x102: v102 = SUB vfa, vfe
    0x103: v103(0x20) = CONST 
    0x105: v105 = ADD v103(0x20), v102
    0x107: RETURN vfe, v105

}

