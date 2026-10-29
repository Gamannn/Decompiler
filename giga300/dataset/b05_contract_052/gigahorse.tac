// ---- Gigahorse recovered facts ----
// Contract: b05_contract_052
// Public functions (4):
//   deposit(uint256)  [0xb6b55f25]
//   factor(uint256,uint256)  [0xd5a24249]
//   fallback()  [0x00000000]
//   isStillPrime(uint256)  [0x2526dd15]
// Storage (1 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3e00]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1600: v1600(0x3e00) = CONST 
    0x1620: JUMPI v1600(0x3e00), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3a, 0x4800]
    =================================
    0xd: vd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2b: v2b(0x0) = CONST 
    0x2d: v2d = CALLDATALOAD v2b(0x0)
    0x2e: v2e = DIV v2d, vd(0x100000000000000000000000000000000000000000000000000000000)
    0x2f: v2f(0x2526dd15) = CONST 
    0x35: v35 = EQ v2e, v2f(0x2526dd15)
    0x2000: v2000(0x4800) = CONST 
    0x2020: JUMPI v2000(0x4800), v35

    Begin block 0x3a
    prev=[0xd], succ=[0x45, 0x5200]
    =================================
    0x3b: v3b(0xb6b55f25) = CONST 
    0x40: v40 = EQ v3b(0xb6b55f25), v2e
    0x2a00: v2a00(0x5200) = CONST 
    0x2a20: JUMPI v2a00(0x5200), v40

    Begin block 0x45
    prev=[0x3a], succ=[0x5c00, 0x3e00]
    =================================
    0x46: v46(0xd5a24249) = CONST 
    0x4b: v4b = EQ v46(0xd5a24249), v2e
    0x3400: v3400(0x5c00) = CONST 
    0x3420: JUMPI v3400(0x5c00), v4b

    Begin block 0x5c00
    prev=[0x45], succ=[]
    =================================
    0x5c20: v5c20(0xb0) = CONST 
    0x5c40: CALLPRIVATE v5c20(0xb0)

    Begin block 0x3e00
    prev=[0x0, 0x45], succ=[]
    =================================
    0x3e20: v3e20(0x50) = CONST 
    0x3e40: CALLPRIVATE v3e20(0x50)

    Begin block 0x5200
    prev=[0x3a], succ=[]
    =================================
    0x5220: v5220(0x91) = CONST 
    0x5240: CALLPRIVATE v5220(0x91)

    Begin block 0x4800
    prev=[0xd], succ=[]
    =================================
    0x4820: v4820(0x55) = CONST 
    0x4840: CALLPRIVATE v4820(0x55)

}

function 0x1ab(v1abarg0, v1abarg1, v1abarg2) private {
    Begin block 0x1ab
    prev=[], succ=[0x1b5, 0x1bc]
    =================================
    0x1ac: v1ac(0x0) = CONST 
    0x1af: v1af = ISZERO v1abarg1
    0x1b0: v1b0 = ISZERO v1af
    0x1b1: v1b1(0x1bc) = CONST 
    0x1b4: JUMPI v1b1(0x1bc), v1b0

    Begin block 0x1b5
    prev=[0x1ab], succ=[0xac6]
    =================================
    0x1b6: v1b6(0x0) = CONST 
    0x1b8: v1b8(0xac6) = CONST 
    0x1bb: JUMP v1b8(0xac6)

    Begin block 0xac6
    prev=[0x1b5], succ=[]
    =================================
    0xacb: RETURNPRIVATE v1abarg2, v1b6(0x0)

    Begin block 0x1bc
    prev=[0x1ab], succ=[0x1ca, 0x1cb]
    =================================
    0x1bf: v1bf = MUL v1abarg0, v1abarg1
    0x1c4: v1c4 = ISZERO v1abarg1
    0x1c5: v1c5 = ISZERO v1c4
    0x1c6: v1c6(0x1cb) = CONST 
    0x1c9: JUMPI v1c6(0x1cb), v1c5

    Begin block 0x1ca
    prev=[0x1bc], succ=[]
    =================================
    0x1ca: THROW 

    Begin block 0x1cb
    prev=[0x1bc], succ=[0x1d2, 0x25e]
    =================================
    0x1cc: v1cc = DIV v1bf, v1abarg1
    0x1cd: v1cd = EQ v1cc, v1abarg0
    0x1ce: v1ce(0x25e) = CONST 
    0x1d1: JUMPI v1ce(0x25e), v1cd

    Begin block 0x1d2
    prev=[0x1cb], succ=[]
    =================================
    0x1d2: v1d2(0x40) = CONST 
    0x1d5: v1d5 = MLOAD v1d2(0x40)
    0x1d6: v1d6(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1f8: MSTORE v1d5, v1d6(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1f9: v1f9(0x20) = CONST 
    0x1fb: v1fb(0x4) = CONST 
    0x1fe: v1fe = ADD v1d5, v1fb(0x4)
    0x1ff: MSTORE v1fe, v1f9(0x20)
    0x200: v200(0x21) = CONST 
    0x202: v202(0x24) = CONST 
    0x205: v205 = ADD v1d5, v202(0x24)
    0x206: MSTORE v205, v200(0x21)
    0x207: v207(0x536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f) = CONST 
    0x228: v228(0x44) = CONST 
    0x22b: v22b = ADD v1d5, v228(0x44)
    0x22c: MSTORE v22b, v207(0x536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f)
    0x22d: v22d(0x7700000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x24e: v24e(0x64) = CONST 
    0x251: v251 = ADD v1d5, v24e(0x64)
    0x252: MSTORE v251, v22d(0x7700000000000000000000000000000000000000000000000000000000000000)
    0x254: v254 = MLOAD v1d2(0x40)
    0x258: v258 = SUB v1d5, v254
    0x259: v259(0x84) = CONST 
    0x25b: v25b = ADD v259(0x84), v258
    0x25d: REVERT v254, v25b

    Begin block 0x25e
    prev=[0x1cb], succ=[0xaeb]
    =================================
    0x512: v512(0xaeb) = CONST 
    0x532: JUMP v512(0xaeb)

    Begin block 0xaeb
    prev=[0x25e], succ=[]
    =================================
    0xaf0: RETURNPRIVATE v1abarg2, v1bf

}

function fallback()() public {
    Begin block 0x50
    prev=[], succ=[]
    =================================
    0x51: v51(0x0) = CONST 
    0x54: REVERT v51(0x0), v51(0x0)

}

function isStillPrime(uint256)() public {
    Begin block 0x55
    prev=[], succ=[0x5d, 0x61]
    =================================
    0x56: v56 = CALLVALUE 
    0x58: v58 = ISZERO v56
    0x59: v59(0x61) = CONST 
    0x5c: JUMPI v59(0x61), v58

    Begin block 0x5d
    prev=[0x55], succ=[]
    =================================
    0x5d: v5d(0x0) = CONST 
    0x60: REVERT v5d(0x0), v5d(0x0)

    Begin block 0x61
    prev=[0x55], succ=[0x74, 0x78]
    =================================
    0x63: v63(0x7f) = CONST 
    0x66: v66(0x4) = CONST 
    0x69: v69 = CALLDATASIZE 
    0x6a: v6a = SUB v69, v66(0x4)
    0x6b: v6b(0x20) = CONST 
    0x6e: v6e = LT v6a, v6b(0x20)
    0x6f: v6f = ISZERO v6e
    0x70: v70(0x78) = CONST 
    0x73: JUMPI v70(0x78), v6f

    Begin block 0x74
    prev=[0x61], succ=[]
    =================================
    0x74: v74(0x0) = CONST 
    0x77: REVERT v74(0x0), v74(0x0)

    Begin block 0x78
    prev=[0x61], succ=[0xe0]
    =================================
    0x7a: v7a = CALLDATALOAD v66(0x4)
    0x7b: v7b(0xe0) = CONST 
    0x7e: JUMP v7b(0xe0)

    Begin block 0xe0
    prev=[0x78], succ=[0x7f]
    =================================
    0xe1: ve1(0x0) = CONST 
    0xe5: MSTORE ve1(0x0), v7a
    0xe6: ve6(0x20) = CONST 
    0xea: MSTORE ve6(0x20), ve1(0x0)
    0xeb: veb(0x40) = CONST 
    0xee: vee = SHA3 ve1(0x0), veb(0x40)
    0xef: vef = SLOAD vee
    0xf1: JUMP v63(0x7f)

    Begin block 0x7f
    prev=[0xe0], succ=[]
    =================================
    0x80: v80(0x40) = CONST 
    0x83: v83 = MLOAD v80(0x40)
    0x86: MSTORE v83, vef
    0x87: v87 = MLOAD v80(0x40)
    0x8b: v8b = SUB v83, v87
    0x8c: v8c(0x20) = CONST 
    0x8e: v8e = ADD v8c(0x20), v8b
    0x90: RETURN v87, v8e

}

function deposit(uint256)() public {
    Begin block 0x91
    prev=[], succ=[0xa3, 0xa7]
    =================================
    0x92: v92(0xa84) = CONST 
    0x95: v95(0x4) = CONST 
    0x98: v98 = CALLDATASIZE 
    0x99: v99 = SUB v98, v95(0x4)
    0x9a: v9a(0x20) = CONST 
    0x9d: v9d = LT v99, v9a(0x20)
    0x9e: v9e = ISZERO v9d
    0x9f: v9f(0xa7) = CONST 
    0xa2: JUMPI v9f(0xa7), v9e

    Begin block 0xa3
    prev=[0x91], succ=[]
    =================================
    0xa3: va3(0x0) = CONST 
    0xa6: REVERT va3(0x0), va3(0x0)

    Begin block 0xa7
    prev=[0x91], succ=[0xf2]
    =================================
    0xa9: va9 = CALLDATALOAD v95(0x4)
    0xaa: vaa(0xf2) = CONST 
    0xad: JUMP vaa(0xf2)

    Begin block 0xf2
    prev=[0xa7], succ=[0xa84]
    =================================
    0xf3: vf3(0x0) = CONST 
    0xf7: MSTORE vf3(0x0), va9
    0xf8: vf8(0x20) = CONST 
    0xfc: MSTORE vf8(0x20), vf3(0x0)
    0xfd: vfd(0x40) = CONST 
    0x100: v100 = SHA3 vf3(0x0), vfd(0x40)
    0x102: v102 = SLOAD v100
    0x103: v103 = CALLVALUE 
    0x104: v104 = ADD v103, v102
    0x106: SSTORE v100, v104
    0x107: JUMP v92(0xa84)

    Begin block 0xa84
    prev=[0xf2], succ=[]
    =================================
    0xa85: STOP 

}

function factor(uint256,uint256)() public {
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
    prev=[0xb0], succ=[0xcf, 0xd3]
    =================================
    0xbe: vbe(0xaa5) = CONST 
    0xc1: vc1(0x4) = CONST 
    0xc4: vc4 = CALLDATASIZE 
    0xc5: vc5 = SUB vc4, vc1(0x4)
    0xc6: vc6(0x40) = CONST 
    0xc9: vc9 = LT vc5, vc6(0x40)
    0xca: vca = ISZERO vc9
    0xcb: vcb(0xd3) = CONST 
    0xce: JUMPI vcb(0xd3), vca

    Begin block 0xcf
    prev=[0xbc], succ=[]
    =================================
    0xcf: vcf(0x0) = CONST 
    0xd2: REVERT vcf(0x0), vcf(0x0)

    Begin block 0xd3
    prev=[0xbc], succ=[0x108]
    =================================
    0xd6: vd6 = CALLDATALOAD vc1(0x4)
    0xd8: vd8(0x20) = CONST 
    0xda: vda = ADD vd8(0x20), vc1(0x4)
    0xdb: vdb = CALLDATALOAD vda
    0xdc: vdc(0x108) = CONST 
    0xdf: JUMP vdc(0x108)

    Begin block 0x108
    prev=[0xd3], succ=[0x111, 0x115]
    =================================
    0x109: v109(0x1) = CONST 
    0x10c: v10c = GT vd6, v109(0x1)
    0x10d: v10d(0x115) = CONST 
    0x110: JUMPI v10d(0x115), v10c

    Begin block 0x111
    prev=[0x108], succ=[]
    =================================
    0x111: v111(0x0) = CONST 
    0x114: REVERT v111(0x0), v111(0x0)

    Begin block 0x115
    prev=[0x108], succ=[0x11e, 0x122]
    =================================
    0x116: v116(0x1) = CONST 
    0x119: v119 = GT vdb, v116(0x1)
    0x11a: v11a(0x122) = CONST 
    0x11d: JUMPI v11a(0x122), v119

    Begin block 0x11e
    prev=[0x115], succ=[]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x121: REVERT v11e(0x0), v11e(0x0)

    Begin block 0x122
    prev=[0x115], succ=[0x12e]
    =================================
    0x123: v123(0x0) = CONST 
    0x125: v125(0x12e) = CONST 
    0x12a: v12a(0x1ab) = CONST 
    0x12d: v12d_0 = CALLPRIVATE v12a(0x1ab), vdb, vd6, v125(0x12e)

    Begin block 0x12e
    prev=[0x122], succ=[0x168, 0x171]
    =================================
    0x12f: v12f(0x0) = CONST 
    0x133: MSTORE v12f(0x0), v12d_0
    0x134: v134(0x20) = CONST 
    0x138: MSTORE v134(0x20), v12f(0x0)
    0x139: v139(0x40) = CONST 
    0x13d: v13d = SHA3 v12f(0x0), v139(0x40)
    0x13f: v13f = SLOAD v13d
    0x143: SSTORE v13d, v12f(0x0)
    0x145: v145 = MLOAD v139(0x40)
    0x14a: v14a = CALLER 
    0x14d: v14d = ISZERO v13f
    0x14e: v14e(0x8fc) = CONST 
    0x151: v151 = MUL v14e(0x8fc), v14d
    0x15b: v15b = CALL v151, v14a, v13f, v145, v12f(0x0), v145, v12f(0x0)
    0x161: v161 = ISZERO v15b
    0x163: v163 = ISZERO v161
    0x164: v164(0x171) = CONST 
    0x167: JUMPI v164(0x171), v163

    Begin block 0x168
    prev=[0x12e], succ=[]
    =================================
    0x168: v168 = RETURNDATASIZE 
    0x169: v169(0x0) = CONST 
    0x16c: RETURNDATACOPY v169(0x0), v169(0x0), v168
    0x16d: v16d = RETURNDATASIZE 
    0x16e: v16e(0x0) = CONST 
    0x170: REVERT v16e(0x0), v16d

    Begin block 0x171
    prev=[0x12e], succ=[0xaa5]
    =================================
    0x173: v173(0x40) = CONST 
    0x176: v176 = MLOAD v173(0x40)
    0x179: MSTORE v176, v12d_0
    0x17b: v17b = MLOAD v173(0x40)
    0x17c: v17c(0x2ddf2598e5655a1450990440664da06558f4d5abc4367c9bbeacf10cd2c11d84) = CONST 
    0x1a0: v1a0 = SUB v176, v17b
    0x1a1: v1a1(0x20) = CONST 
    0x1a3: v1a3 = ADD v1a1(0x20), v1a0
    0x1a5: LOG1 v17b, v1a3, v17c(0x2ddf2598e5655a1450990440664da06558f4d5abc4367c9bbeacf10cd2c11d84)
    0x1aa: JUMP vbe(0xaa5)

    Begin block 0xaa5
    prev=[0x171], succ=[]
    =================================
    0xaa6: STOP 

}

