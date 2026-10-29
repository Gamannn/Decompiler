// ---- Gigahorse recovered facts ----
// Contract: b04_contract_122
// Public functions (20):
//   PauseICO()  [0xcf5ae516]
//   ResumeICO()  [0xcd7a2c3b]
//   _totalSupply()  [0x3eaaf86b]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   drain()  [0x9890220b]
//   ethFundMain()  [0x6bf82d74]
//   fallback()  [0x00000000]
//   icoEndDate()  [0x2a62738b]
//   name()  [0x6fdde03]
//   oneEth()  [0x9a8d3f5]
//   owner()  [0x8da5cb5b]
//   stopped()  [0x75f12b21]
//   symbol()  [0x95d89b41]
//   tokens()  [0x9d63848a]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (12 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x7, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x7_20_20]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (4):
//   PauseICO() guarded by stor0x7_0_19 [owner/access-guarded]
//   ResumeICO() guarded by stor0x7_0_19 [owner/access-guarded]
//   fallback() guarded by stor0x7_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0xa
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x36e7c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2a67c: v2a67c(0x36e7c) = CONST 
    0x2a69c: JUMPI v2a67c(0x36e7c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3787c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2b07c: v2b07c(0x3787c) = CONST 
    0x2b09c: JUMPI v2b07c(0x3787c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x3827c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x2ba7c: v2ba7c(0x3827c) = CONST 
    0x2ba9c: JUMPI v2ba7c(0x3827c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x38c7c]
    =================================
    0x4d: v4d(0x9a8d3f5) = CONST 
    0x52: v52 = EQ v4d(0x9a8d3f5), v35
    0x2c47c: v2c47c(0x38c7c) = CONST 
    0x2c49c: JUMPI v2c47c(0x38c7c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3967c]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x2ce7c: v2ce7c(0x3967c) = CONST 
    0x2ce9c: JUMPI v2ce7c(0x3967c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x3a07c]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x2d87c: v2d87c(0x3a07c) = CONST 
    0x2d89c: JUMPI v2d87c(0x3a07c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x3aa7c]
    =================================
    0x6e: v6e(0x2a62738b) = CONST 
    0x73: v73 = EQ v6e(0x2a62738b), v35
    0x2e27c: v2e27c(0x3aa7c) = CONST 
    0x2e29c: JUMPI v2e27c(0x3aa7c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3b47c]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x2ec7c: v2ec7c(0x3b47c) = CONST 
    0x2ec9c: JUMPI v2ec7c(0x3b47c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3be7c]
    =================================
    0x84: v84(0x3eaaf86b) = CONST 
    0x89: v89 = EQ v84(0x3eaaf86b), v35
    0x2f67c: v2f67c(0x3be7c) = CONST 
    0x2f69c: JUMPI v2f67c(0x3be7c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3c87c]
    =================================
    0x8f: v8f(0x6bf82d74) = CONST 
    0x94: v94 = EQ v8f(0x6bf82d74), v35
    0x3007c: v3007c(0x3c87c) = CONST 
    0x3009c: JUMPI v3007c(0x3c87c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3d27c]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x30a7c: v30a7c(0x3d27c) = CONST 
    0x30a9c: JUMPI v30a7c(0x3d27c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3dc7c]
    =================================
    0xa5: va5(0x75f12b21) = CONST 
    0xaa: vaa = EQ va5(0x75f12b21), v35
    0x3147c: v3147c(0x3dc7c) = CONST 
    0x3149c: JUMPI v3147c(0x3dc7c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3e67c]
    =================================
    0xb0: vb0(0x8da5cb5b) = CONST 
    0xb5: vb5 = EQ vb0(0x8da5cb5b), v35
    0x31e7c: v31e7c(0x3e67c) = CONST 
    0x31e9c: JUMPI v31e7c(0x3e67c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3f07c]
    =================================
    0xbb: vbb(0x95d89b41) = CONST 
    0xc0: vc0 = EQ vbb(0x95d89b41), v35
    0x3287c: v3287c(0x3f07c) = CONST 
    0x3289c: JUMPI v3287c(0x3f07c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3fa7c]
    =================================
    0xc6: vc6(0x9890220b) = CONST 
    0xcb: vcb = EQ vc6(0x9890220b), v35
    0x3327c: v3327c(0x3fa7c) = CONST 
    0x3329c: JUMPI v3327c(0x3fa7c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4047c]
    =================================
    0xd1: vd1(0x9d63848a) = CONST 
    0xd6: vd6 = EQ vd1(0x9d63848a), v35
    0x33c7c: v33c7c(0x4047c) = CONST 
    0x33c9c: JUMPI v33c7c(0x4047c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x40e7c]
    =================================
    0xdc: vdc(0xa9059cbb) = CONST 
    0xe1: ve1 = EQ vdc(0xa9059cbb), v35
    0x3467c: v3467c(0x40e7c) = CONST 
    0x3469c: JUMPI v3467c(0x40e7c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x4187c]
    =================================
    0xe7: ve7(0xcd7a2c3b) = CONST 
    0xec: vec = EQ ve7(0xcd7a2c3b), v35
    0x3507c: v3507c(0x4187c) = CONST 
    0x3509c: JUMPI v3507c(0x4187c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x4227c]
    =================================
    0xf2: vf2(0xcf5ae516) = CONST 
    0xf7: vf7 = EQ vf2(0xcf5ae516), v35
    0x35a7c: v35a7c(0x4227c) = CONST 
    0x35a9c: JUMPI v35a7c(0x4227c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x36e7c, 0x42c7c]
    =================================
    0xfd: vfd(0xdd62ed3e) = CONST 
    0x102: v102 = EQ vfd(0xdd62ed3e), v35
    0x3647c: v3647c(0x42c7c) = CONST 
    0x3649c: JUMPI v3647c(0x42c7c), v102

    Begin block 0x36e7c
    prev=[0x0, 0xfc], succ=[]
    =================================
    0x36e9c: v36e9c(0x107) = CONST 
    0x36ebc: CALLPRIVATE v36e9c(0x107)

    Begin block 0x42c7c
    prev=[0xfc], succ=[]
    =================================
    0x42c9c: v42c9c(0x7f8) = CONST 
    0x42cbc: CALLPRIVATE v42c9c(0x7f8)

    Begin block 0x4227c
    prev=[0xf1], succ=[]
    =================================
    0x4229c: v4229c(0x7e1) = CONST 
    0x422bc: CALLPRIVATE v4229c(0x7e1)

    Begin block 0x4187c
    prev=[0xe6], succ=[]
    =================================
    0x4189c: v4189c(0x7ca) = CONST 
    0x418bc: CALLPRIVATE v4189c(0x7ca)

    Begin block 0x40e7c
    prev=[0xdb], succ=[]
    =================================
    0x40e9c: v40e9c(0x765) = CONST 
    0x40ebc: CALLPRIVATE v40e9c(0x765)

    Begin block 0x4047c
    prev=[0xd0], succ=[]
    =================================
    0x4049c: v4049c(0x73a) = CONST 
    0x404bc: CALLPRIVATE v4049c(0x73a)

    Begin block 0x3fa7c
    prev=[0xc5], succ=[]
    =================================
    0x3fa9c: v3fa9c(0x723) = CONST 
    0x3fabc: CALLPRIVATE v3fa9c(0x723)

    Begin block 0x3f07c
    prev=[0xba], succ=[]
    =================================
    0x3f09c: v3f09c(0x693) = CONST 
    0x3f0bc: CALLPRIVATE v3f09c(0x693)

    Begin block 0x3e67c
    prev=[0xaf], succ=[]
    =================================
    0x3e69c: v3e69c(0x63c) = CONST 
    0x3e6bc: CALLPRIVATE v3e69c(0x63c)

    Begin block 0x3dc7c
    prev=[0xa4], succ=[]
    =================================
    0x3dc9c: v3dc9c(0x60d) = CONST 
    0x3dcbc: CALLPRIVATE v3dc9c(0x60d)

    Begin block 0x3d27c
    prev=[0x99], succ=[]
    =================================
    0x3d29c: v3d29c(0x5b6) = CONST 
    0x3d2bc: CALLPRIVATE v3d29c(0x5b6)

    Begin block 0x3c87c
    prev=[0x8e], succ=[]
    =================================
    0x3c89c: v3c89c(0x55f) = CONST 
    0x3c8bc: CALLPRIVATE v3c89c(0x55f)

    Begin block 0x3be7c
    prev=[0x83], succ=[]
    =================================
    0x3be9c: v3be9c(0x534) = CONST 
    0x3bebc: CALLPRIVATE v3be9c(0x534)

    Begin block 0x3b47c
    prev=[0x78], succ=[]
    =================================
    0x3b49c: v3b49c(0x509) = CONST 
    0x3b4bc: CALLPRIVATE v3b49c(0x509)

    Begin block 0x3aa7c
    prev=[0x6d], succ=[]
    =================================
    0x3aa9c: v3aa9c(0x4de) = CONST 
    0x3aabc: CALLPRIVATE v3aa9c(0x4de)

    Begin block 0x3a07c
    prev=[0x62], succ=[]
    =================================
    0x3a09c: v3a09c(0x459) = CONST 
    0x3a0bc: CALLPRIVATE v3a09c(0x459)

    Begin block 0x3967c
    prev=[0x57], succ=[]
    =================================
    0x3969c: v3969c(0x42e) = CONST 
    0x396bc: CALLPRIVATE v3969c(0x42e)

    Begin block 0x38c7c
    prev=[0x4c], succ=[]
    =================================
    0x38c9c: v38c9c(0x403) = CONST 
    0x38cbc: CALLPRIVATE v38c9c(0x403)

    Begin block 0x3827c
    prev=[0x41], succ=[]
    =================================
    0x3829c: v3829c(0x39e) = CONST 
    0x382bc: CALLPRIVATE v3829c(0x39e)

    Begin block 0x3787c
    prev=[0xd], succ=[]
    =================================
    0x3789c: v3789c(0x30e) = CONST 
    0x378bc: CALLPRIVATE v3789c(0x30e)

}

function fallback()() public {
    Begin block 0x107
    prev=[], succ=[0x160, 0x16c]
    =================================
    0x108: v108(0x7) = CONST 
    0x10a: v10a(0x0) = CONST 
    0x10d: v10d = SLOAD v108(0x7)
    0x10f: v10f(0x100) = CONST 
    0x112: v112(0x1) = EXP v10f(0x100), v10a(0x0)
    0x114: v114 = DIV v10d, v112(0x1)
    0x115: v115(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a: v12a = AND v115(0xffffffffffffffffffffffffffffffffffffffff), v114
    0x12b: v12b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140: v140 = AND v12b(0xffffffffffffffffffffffffffffffffffffffff), v12a
    0x141: v141 = CALLER 
    0x142: v142(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157: v157 = AND v142(0xffffffffffffffffffffffffffffffffffffffff), v141
    0x158: v158 = EQ v157, v140
    0x159: v159 = ISZERO v158
    0x15b: v15b = ISZERO v159
    0x15c: v15c(0x16c) = CONST 
    0x15f: JUMPI v15c(0x16c), v15b

    Begin block 0x160
    prev=[0x107], succ=[0x16c]
    =================================
    0x161: v161(0x470de4df820000) = CONST 
    0x169: v169 = CALLVALUE 
    0x16a: v16a = LT v169, v161(0x470de4df820000)
    0x16b: v16b = ISZERO v16a
    0x2702: v2702(0x16c) = CONST 
    0x2722: JUMP v2702(0x16c)

    Begin block 0x16c
    prev=[0x107, 0x160], succ=[0x173, 0x17a]
    =================================
    0x16c_0x0: v16c_0 = PHI v159, v16b
    0x16e: v16e = ISZERO v16c_0
    0x16f: v16f(0x17a) = CONST 
    0x172: JUMPI v16f(0x17a), v16e

    Begin block 0x173
    prev=[0x16c], succ=[0x17a]
    =================================
    0x174: v174(0x6) = CONST 
    0x176: v176 = SLOAD v174(0x6)
    0x177: v177 = TIMESTAMP 
    0x178: v178 = GT v177, v176
    0x179: v179 = ISZERO v178
    0x3102: v3102(0x17a) = CONST 
    0x3122: JUMP v3102(0x17a)

    Begin block 0x17a
    prev=[0x16c, 0x173], succ=[0x181, 0x199]
    =================================
    0x17a_0x0: v17a_0 = PHI v159, v16b, v179
    0x17c: v17c = ISZERO v17a_0
    0x17d: v17d(0x199) = CONST 
    0x180: JUMPI v17d(0x199), v17c

    Begin block 0x181
    prev=[0x17a], succ=[0x199]
    =================================
    0x182: v182(0x0) = CONST 
    0x184: v184(0x1) = ISZERO v182(0x0)
    0x185: v185(0x0) = ISZERO v184(0x1)
    0x186: v186(0x7) = CONST 
    0x188: v188(0x14) = CONST 
    0x18b: v18b = SLOAD v186(0x7)
    0x18d: v18d(0x100) = CONST 
    0x190: v190(0x10000000000000000000000000000000000000000) = EXP v18d(0x100), v188(0x14)
    0x192: v192 = DIV v18b, v190(0x10000000000000000000000000000000000000000)
    0x193: v193(0xff) = CONST 
    0x195: v195 = AND v193(0xff), v192
    0x196: v196 = ISZERO v195
    0x197: v197 = ISZERO v196
    0x198: v198 = EQ v197, v185(0x0)
    0x3b02: v3b02(0x199) = CONST 
    0x3b22: JUMP v3b02(0x199)

    Begin block 0x199
    prev=[0x17a, 0x181], succ=[0x19f, 0x307]
    =================================
    0x199_0x0: v199_0 = PHI v159, v16b, v179, v198
    0x19a: v19a = ISZERO v199_0
    0x19b: v19b(0x307) = CONST 
    0x19e: JUMPI v19b(0x307), v19a

    Begin block 0x19f
    prev=[0x199], succ=[0x1b0, 0x1b1]
    =================================
    0x19f: v19f(0x5) = CONST 
    0x1a1: v1a1 = SLOAD v19f(0x5)
    0x1a2: v1a2(0x2) = CONST 
    0x1a4: v1a4 = SLOAD v1a2(0x2)
    0x1a5: v1a5(0xa) = CONST 
    0x1a7: v1a7 = EXP v1a5(0xa), v1a4
    0x1a8: v1a8 = CALLVALUE 
    0x1aa: v1aa = ISZERO v1a7
    0x1ab: v1ab = ISZERO v1aa
    0x1ac: v1ac(0x1b1) = CONST 
    0x1af: JUMPI v1ac(0x1b1), v1ab

    Begin block 0x1b0
    prev=[0x19f], succ=[]
    =================================
    0x1b0: THROW 

    Begin block 0x1b1
    prev=[0x19f], succ=[0x30c]
    =================================
    0x1b2: v1b2 = DIV v1a8, v1a7
    0x1b3: v1b3 = MUL v1b2, v1a1
    0x1b4: v1b4(0x4) = CONST 
    0x1b8: SSTORE v1b4(0x4), v1b3
    0x1ba: v1ba(0x4) = CONST 
    0x1bc: v1bc = SLOAD v1ba(0x4)
    0x1bd: v1bd(0x9) = CONST 
    0x1bf: v1bf(0x0) = CONST 
    0x1c1: v1c1 = CALLER 
    0x1c2: v1c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d7: v1d7 = AND v1c2(0xffffffffffffffffffffffffffffffffffffffff), v1c1
    0x1d8: v1d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ed: v1ed = AND v1d8(0xffffffffffffffffffffffffffffffffffffffff), v1d7
    0x1ef: MSTORE v1bf(0x0), v1ed
    0x1f0: v1f0(0x20) = CONST 
    0x1f2: v1f2(0x20) = ADD v1f0(0x20), v1bf(0x0)
    0x1f5: MSTORE v1f2(0x20), v1bd(0x9)
    0x1f6: v1f6(0x20) = CONST 
    0x1f8: v1f8(0x40) = ADD v1f6(0x20), v1f2(0x20)
    0x1f9: v1f9(0x0) = CONST 
    0x1fb: v1fb = SHA3 v1f9(0x0), v1f8(0x40)
    0x1fc: v1fc(0x0) = CONST 
    0x200: v200 = SLOAD v1fb
    0x201: v201 = ADD v200, v1bc
    0x207: SSTORE v1fb, v201
    0x209: v209(0x4) = CONST 
    0x20b: v20b = SLOAD v209(0x4)
    0x20c: v20c(0x9) = CONST 
    0x20e: v20e(0x0) = CONST 
    0x210: v210(0x7) = CONST 
    0x212: v212(0x0) = CONST 
    0x215: v215 = SLOAD v210(0x7)
    0x217: v217(0x100) = CONST 
    0x21a: v21a(0x1) = EXP v217(0x100), v212(0x0)
    0x21c: v21c = DIV v215, v21a(0x1)
    0x21d: v21d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x232: v232 = AND v21d(0xffffffffffffffffffffffffffffffffffffffff), v21c
    0x233: v233(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x248: v248 = AND v233(0xffffffffffffffffffffffffffffffffffffffff), v232
    0x249: v249(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25e: v25e = AND v249(0xffffffffffffffffffffffffffffffffffffffff), v248
    0x260: MSTORE v20e(0x0), v25e
    0x261: v261(0x20) = CONST 
    0x263: v263(0x20) = ADD v261(0x20), v20e(0x0)
    0x266: MSTORE v263(0x20), v20c(0x9)
    0x267: v267(0x20) = CONST 
    0x269: v269(0x40) = ADD v267(0x20), v263(0x20)
    0x26a: v26a(0x0) = CONST 
    0x26c: v26c = SHA3 v26a(0x0), v269(0x40)
    0x26d: v26d(0x0) = CONST 
    0x271: v271 = SLOAD v26c
    0x272: v272 = SUB v271, v20b
    0x278: SSTORE v26c, v272
    0x27a: v27a = CALLER 
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x291: v291(0x7) = CONST 
    0x293: v293(0x0) = CONST 
    0x296: v296 = SLOAD v291(0x7)
    0x298: v298(0x100) = CONST 
    0x29b: v29b(0x1) = EXP v298(0x100), v293(0x0)
    0x29d: v29d = DIV v296, v29b(0x1)
    0x29e: v29e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b3: v2b3 = AND v29e(0xffffffffffffffffffffffffffffffffffffffff), v29d
    0x2b4: v2b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c9: v2c9 = AND v2b4(0xffffffffffffffffffffffffffffffffffffffff), v2b3
    0x2ca: v2ca(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2eb: v2eb(0x4) = CONST 
    0x2ed: v2ed = SLOAD v2eb(0x4)
    0x2ee: v2ee(0x40) = CONST 
    0x2f0: v2f0 = MLOAD v2ee(0x40)
    0x2f4: MSTORE v2f0, v2ed
    0x2f5: v2f5(0x20) = CONST 
    0x2f7: v2f7 = ADD v2f5(0x20), v2f0
    0x2fb: v2fb(0x40) = CONST 
    0x2fd: v2fd = MLOAD v2fb(0x40)
    0x300: v300 = SUB v2f7, v2fd
    0x302: LOG3 v2fd, v300, v2ca(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2c9, v290
    0x303: v303(0x30c) = CONST 
    0x306: JUMP v303(0x30c)

    Begin block 0x30c
    prev=[0x1b1], succ=[]
    =================================
    0x30d: STOP 

    Begin block 0x307
    prev=[0x199], succ=[]
    =================================
    0x308: v308(0x0) = CONST 
    0x30b: REVERT v308(0x0), v308(0x0)

}

function name()() public {
    Begin block 0x30e
    prev=[], succ=[0x316, 0x31a]
    =================================
    0x30f: v30f = CALLVALUE 
    0x311: v311 = ISZERO v30f
    0x312: v312(0x31a) = CONST 
    0x315: JUMPI v312(0x31a), v311

    Begin block 0x316
    prev=[0x30e], succ=[]
    =================================
    0x316: v316(0x0) = CONST 
    0x319: REVERT v316(0x0), v316(0x0)

    Begin block 0x31a
    prev=[0x30e], succ=[0x323]
    =================================
    0x31c: v31c(0x323) = CONST 
    0x31f: v31f(0x86f) = CONST 
    0x322: v322_0, v322_1 = CALLPRIVATE v31f(0x86f), v31c(0x323)

    Begin block 0x323
    prev=[0x31a], succ=[0x348]
    =================================
    0x324: v324(0x40) = CONST 
    0x326: v326 = MLOAD v324(0x40)
    0x329: v329(0x20) = CONST 
    0x32b: v32b = ADD v329(0x20), v326
    0x32e: v32e = SUB v32b, v326
    0x330: MSTORE v326, v32e
    0x334: v334 = MLOAD v322_0
    0x336: MSTORE v32b, v334
    0x337: v337(0x20) = CONST 
    0x339: v339 = ADD v337(0x20), v32b
    0x33d: v33d = MLOAD v322_0
    0x33f: v33f(0x20) = CONST 
    0x341: v341 = ADD v33f(0x20), v322_0
    0x346: v346(0x0) = CONST 
    0x4502: v4502(0x348) = CONST 
    0x4522: JUMP v4502(0x348)

    Begin block 0x348
    prev=[0x323, 0x351], succ=[0x351, 0x363]
    =================================
    0x348_0x0: v348_0 = PHI v346(0x0), v35c
    0x34b: v34b = LT v348_0, v33d
    0x34c: v34c = ISZERO v34b
    0x34d: v34d(0x363) = CONST 
    0x350: JUMPI v34d(0x363), v34c

    Begin block 0x351
    prev=[0x348], succ=[0x348]
    =================================
    0x351_0x0: v351_0 = PHI v346(0x0), v35c
    0x353: v353 = ADD v341, v351_0
    0x354: v354 = MLOAD v353
    0x357: v357 = ADD v339, v351_0
    0x358: MSTORE v357, v354
    0x359: v359(0x20) = CONST 
    0x35c: v35c = ADD v351_0, v359(0x20)
    0x35f: v35f(0x348) = CONST 
    0x362: JUMP v35f(0x348)

    Begin block 0x363
    prev=[0x348], succ=[0x377, 0x390]
    =================================
    0x36c: v36c = ADD v33d, v339
    0x36e: v36e(0x1f) = CONST 
    0x370: v370 = AND v36e(0x1f), v33d
    0x372: v372 = ISZERO v370
    0x373: v373(0x390) = CONST 
    0x376: JUMPI v373(0x390), v372

    Begin block 0x377
    prev=[0x363], succ=[0x390]
    =================================
    0x379: v379 = SUB v36c, v370
    0x37b: v37b = MLOAD v379
    0x37c: v37c(0x1) = CONST 
    0x37f: v37f(0x20) = CONST 
    0x381: v381 = SUB v37f(0x20), v370
    0x382: v382(0x100) = CONST 
    0x385: v385 = EXP v382(0x100), v381
    0x386: v386 = SUB v385, v37c(0x1)
    0x387: v387 = NOT v386
    0x388: v388 = AND v387, v37b
    0x38a: MSTORE v379, v388
    0x38b: v38b(0x20) = CONST 
    0x38d: v38d = ADD v38b(0x20), v379
    0x4f02: v4f02(0x390) = CONST 
    0x4f22: JUMP v4f02(0x390)

    Begin block 0x390
    prev=[0x363, 0x377], succ=[]
    =================================
    0x390_0x1: v390_1 = PHI v36c, v38d
    0x396: v396(0x40) = CONST 
    0x398: v398 = MLOAD v396(0x40)
    0x39b: v39b = SUB v390_1, v398
    0x39d: RETURN v398, v39b

}

function approve(address,uint256)() public {
    Begin block 0x39e
    prev=[], succ=[0x3a6, 0x3aa]
    =================================
    0x39f: v39f = CALLVALUE 
    0x3a1: v3a1 = ISZERO v39f
    0x3a2: v3a2(0x3aa) = CONST 
    0x3a5: JUMPI v3a2(0x3aa), v3a1

    Begin block 0x3a6
    prev=[0x39e], succ=[]
    =================================
    0x3a6: v3a6(0x0) = CONST 
    0x3a9: REVERT v3a6(0x0), v3a6(0x0)

    Begin block 0x3aa
    prev=[0x39e], succ=[0x90d]
    =================================
    0x3ac: v3ac(0x3e9) = CONST 
    0x3af: v3af(0x4) = CONST 
    0x3b2: v3b2 = CALLDATASIZE 
    0x3b3: v3b3 = SUB v3b2, v3af(0x4)
    0x3b5: v3b5 = ADD v3af(0x4), v3b3
    0x3b9: v3b9 = CALLDATALOAD v3af(0x4)
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3cf: v3cf = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3b9
    0x3d1: v3d1(0x20) = CONST 
    0x3d3: v3d3(0x24) = ADD v3d1(0x20), v3af(0x4)
    0x3d9: v3d9 = CALLDATALOAD v3d3(0x24)
    0x3db: v3db(0x20) = CONST 
    0x3dd: v3dd(0x44) = ADD v3db(0x20), v3d3(0x24)
    0x3e5: v3e5(0x90d) = CONST 
    0x3e8: JUMP v3e5(0x90d)

    Begin block 0x90d
    prev=[0x3aa], succ=[0x930, 0x934]
    =================================
    0x90e: v90e(0x0) = CONST 
    0x912: v912(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x927: v927 = AND v912(0xffffffffffffffffffffffffffffffffffffffff), v3cf
    0x928: v928 = EQ v927, v90e(0x0)
    0x929: v929 = ISZERO v928
    0x92a: v92a = ISZERO v929
    0x92b: v92b = ISZERO v92a
    0x92c: v92c(0x934) = CONST 
    0x92f: JUMPI v92c(0x934), v92b

    Begin block 0x930
    prev=[0x90d], succ=[]
    =================================
    0x930: v930(0x0) = CONST 
    0x933: REVERT v930(0x0), v930(0x0)

    Begin block 0x934
    prev=[0x90d], succ=[0x3e9]
    =================================
    0x935: v935(0x2) = CONST 
    0x937: v937 = SLOAD v935(0x2)
    0x938: v938(0xa) = CONST 
    0x93a: v93a = EXP v938(0xa), v937
    0x93c: v93c = MUL v3d9, v93a
    0x93d: v93d(0x4) = CONST 
    0x941: SSTORE v93d(0x4), v93c
    0x943: v943(0x4) = CONST 
    0x945: v945 = SLOAD v943(0x4)
    0x946: v946(0xa) = CONST 
    0x948: v948(0x0) = CONST 
    0x94a: v94a = CALLER 
    0x94b: v94b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x960: v960 = AND v94b(0xffffffffffffffffffffffffffffffffffffffff), v94a
    0x961: v961(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x976: v976 = AND v961(0xffffffffffffffffffffffffffffffffffffffff), v960
    0x978: MSTORE v948(0x0), v976
    0x979: v979(0x20) = CONST 
    0x97b: v97b(0x20) = ADD v979(0x20), v948(0x0)
    0x97e: MSTORE v97b(0x20), v946(0xa)
    0x97f: v97f(0x20) = CONST 
    0x981: v981(0x40) = ADD v97f(0x20), v97b(0x20)
    0x982: v982(0x0) = CONST 
    0x984: v984 = SHA3 v982(0x0), v981(0x40)
    0x985: v985(0x0) = CONST 
    0x988: v988(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99d: v99d = AND v988(0xffffffffffffffffffffffffffffffffffffffff), v3cf
    0x99e: v99e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b3: v9b3 = AND v99e(0xffffffffffffffffffffffffffffffffffffffff), v99d
    0x9b5: MSTORE v985(0x0), v9b3
    0x9b6: v9b6(0x20) = CONST 
    0x9b8: v9b8(0x20) = ADD v9b6(0x20), v985(0x0)
    0x9bb: MSTORE v9b8(0x20), v984
    0x9bc: v9bc(0x20) = CONST 
    0x9be: v9be(0x40) = ADD v9bc(0x20), v9b8(0x20)
    0x9bf: v9bf(0x0) = CONST 
    0x9c1: v9c1 = SHA3 v9bf(0x0), v9be(0x40)
    0x9c4: SSTORE v9c1, v945
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9dc: v9dc = AND v9c7(0xffffffffffffffffffffffffffffffffffffffff), v3cf
    0x9dd: v9dd = CALLER 
    0x9de: v9de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f3: v9f3 = AND v9de(0xffffffffffffffffffffffffffffffffffffffff), v9dd
    0x9f4: v9f4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa15: va15(0x4) = CONST 
    0xa17: va17 = SLOAD va15(0x4)
    0xa18: va18(0x40) = CONST 
    0xa1a: va1a = MLOAD va18(0x40)
    0xa1e: MSTORE va1a, va17
    0xa1f: va1f(0x20) = CONST 
    0xa21: va21 = ADD va1f(0x20), va1a
    0xa25: va25(0x40) = CONST 
    0xa27: va27 = MLOAD va25(0x40)
    0xa2a: va2a = SUB va21, va27
    0xa2c: LOG3 va27, va2a, v9f4(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v9f3, v9dc
    0xa2d: va2d(0x1) = CONST 
    0xa35: JUMP v3ac(0x3e9)

    Begin block 0x3e9
    prev=[0x934], succ=[]
    =================================
    0x3ea: v3ea(0x40) = CONST 
    0x3ec: v3ec = MLOAD v3ea(0x40)
    0x3ef: v3ef = ISZERO va2d(0x1)
    0x3f0: v3f0 = ISZERO v3ef
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2 = ISZERO v3f1
    0x3f4: MSTORE v3ec, v3f2
    0x3f5: v3f5(0x20) = CONST 
    0x3f7: v3f7 = ADD v3f5(0x20), v3ec
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x400: v400 = SUB v3f7, v3fd
    0x402: RETURN v3fd, v400

}

function oneEth()() public {
    Begin block 0x403
    prev=[], succ=[0x40b, 0x40f]
    =================================
    0x404: v404 = CALLVALUE 
    0x406: v406 = ISZERO v404
    0x407: v407(0x40f) = CONST 
    0x40a: JUMPI v407(0x40f), v406

    Begin block 0x40b
    prev=[0x403], succ=[]
    =================================
    0x40b: v40b(0x0) = CONST 
    0x40e: REVERT v40b(0x0), v40b(0x0)

    Begin block 0x40f
    prev=[0x403], succ=[0xa36]
    =================================
    0x411: v411(0x418) = CONST 
    0x414: v414(0xa36) = CONST 
    0x417: JUMP v414(0xa36)

    Begin block 0xa36
    prev=[0x40f], succ=[0x418]
    =================================
    0xa37: va37(0x5) = CONST 
    0xa39: va39 = SLOAD va37(0x5)
    0xa3b: JUMP v411(0x418)

    Begin block 0x418
    prev=[0xa36], succ=[]
    =================================
    0x419: v419(0x40) = CONST 
    0x41b: v41b = MLOAD v419(0x40)
    0x41f: MSTORE v41b, va39
    0x420: v420(0x20) = CONST 
    0x422: v422 = ADD v420(0x20), v41b
    0x426: v426(0x40) = CONST 
    0x428: v428 = MLOAD v426(0x40)
    0x42b: v42b = SUB v422, v428
    0x42d: RETURN v428, v42b

}

function totalSupply()() public {
    Begin block 0x42e
    prev=[], succ=[0x436, 0x43a]
    =================================
    0x42f: v42f = CALLVALUE 
    0x431: v431 = ISZERO v42f
    0x432: v432(0x43a) = CONST 
    0x435: JUMPI v432(0x43a), v431

    Begin block 0x436
    prev=[0x42e], succ=[]
    =================================
    0x436: v436(0x0) = CONST 
    0x439: REVERT v436(0x0), v436(0x0)

    Begin block 0x43a
    prev=[0x42e], succ=[0xa3c]
    =================================
    0x43c: v43c(0x443) = CONST 
    0x43f: v43f(0xa3c) = CONST 
    0x442: JUMP v43f(0xa3c)

    Begin block 0xa3c
    prev=[0x43a], succ=[0x443]
    =================================
    0xa3d: va3d(0x0) = CONST 
    0xa3f: va3f(0x3) = CONST 
    0xa41: va41 = SLOAD va3f(0x3)
    0xa45: JUMP v43c(0x443)

    Begin block 0x443
    prev=[0xa3c], succ=[]
    =================================
    0x444: v444(0x40) = CONST 
    0x446: v446 = MLOAD v444(0x40)
    0x44a: MSTORE v446, va41
    0x44b: v44b(0x20) = CONST 
    0x44d: v44d = ADD v44b(0x20), v446
    0x451: v451(0x40) = CONST 
    0x453: v453 = MLOAD v451(0x40)
    0x456: v456 = SUB v44d, v453
    0x458: RETURN v453, v456

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x459
    prev=[], succ=[0x461, 0x465]
    =================================
    0x45a: v45a = CALLVALUE 
    0x45c: v45c = ISZERO v45a
    0x45d: v45d(0x465) = CONST 
    0x460: JUMPI v45d(0x465), v45c

    Begin block 0x461
    prev=[0x459], succ=[]
    =================================
    0x461: v461(0x0) = CONST 
    0x464: REVERT v461(0x0), v461(0x0)

    Begin block 0x465
    prev=[0x459], succ=[0xa46]
    =================================
    0x467: v467(0x4c4) = CONST 
    0x46a: v46a(0x4) = CONST 
    0x46d: v46d = CALLDATASIZE 
    0x46e: v46e = SUB v46d, v46a(0x4)
    0x470: v470 = ADD v46a(0x4), v46e
    0x474: v474 = CALLDATALOAD v46a(0x4)
    0x475: v475(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48a: v48a = AND v475(0xffffffffffffffffffffffffffffffffffffffff), v474
    0x48c: v48c(0x20) = CONST 
    0x48e: v48e(0x24) = ADD v48c(0x20), v46a(0x4)
    0x494: v494 = CALLDATALOAD v48e(0x24)
    0x495: v495(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4aa: v4aa = AND v495(0xffffffffffffffffffffffffffffffffffffffff), v494
    0x4ac: v4ac(0x20) = CONST 
    0x4ae: v4ae(0x44) = ADD v4ac(0x20), v48e(0x24)
    0x4b4: v4b4 = CALLDATALOAD v4ae(0x44)
    0x4b6: v4b6(0x20) = CONST 
    0x4b8: v4b8(0x64) = ADD v4b6(0x20), v4ae(0x44)
    0x4c0: v4c0(0xa46) = CONST 
    0x4c3: JUMP v4c0(0xa46)

    Begin block 0xa46
    prev=[0x465], succ=[0xa69, 0xa6d]
    =================================
    0xa47: va47(0x0) = CONST 
    0xa4b: va4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa60: va60 = AND va4b(0xffffffffffffffffffffffffffffffffffffffff), v4aa
    0xa61: va61 = EQ va60, va47(0x0)
    0xa62: va62 = ISZERO va61
    0xa63: va63 = ISZERO va62
    0xa64: va64 = ISZERO va63
    0xa65: va65(0xa6d) = CONST 
    0xa68: JUMPI va65(0xa6d), va64

    Begin block 0xa69
    prev=[0xa46], succ=[]
    =================================
    0xa69: va69(0x0) = CONST 
    0xa6c: REVERT va69(0x0), va69(0x0)

    Begin block 0xa6d
    prev=[0xa46], succ=[0xac7, 0xb4a]
    =================================
    0xa6e: va6e(0x2) = CONST 
    0xa70: va70 = SLOAD va6e(0x2)
    0xa71: va71(0xa) = CONST 
    0xa73: va73 = EXP va71(0xa), va70
    0xa75: va75 = MUL v4b4, va73
    0xa76: va76(0x4) = CONST 
    0xa7a: SSTORE va76(0x4), va75
    0xa7c: va7c(0x4) = CONST 
    0xa7e: va7e = SLOAD va7c(0x4)
    0xa7f: va7f(0x9) = CONST 
    0xa81: va81(0x0) = CONST 
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa99: va99 = AND va84(0xffffffffffffffffffffffffffffffffffffffff), v48a
    0xa9a: va9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaf: vaaf = AND va9a(0xffffffffffffffffffffffffffffffffffffffff), va99
    0xab1: MSTORE va81(0x0), vaaf
    0xab2: vab2(0x20) = CONST 
    0xab4: vab4(0x20) = ADD vab2(0x20), va81(0x0)
    0xab7: MSTORE vab4(0x20), va7f(0x9)
    0xab8: vab8(0x20) = CONST 
    0xaba: vaba(0x40) = ADD vab8(0x20), vab4(0x20)
    0xabb: vabb(0x0) = CONST 
    0xabd: vabd = SHA3 vabb(0x0), vaba(0x40)
    0xabe: vabe = SLOAD vabd
    0xabf: vabf = LT vabe, va7e
    0xac0: vac0 = ISZERO vabf
    0xac2: vac2 = ISZERO vac0
    0xac3: vac3(0xb4a) = CONST 
    0xac6: JUMPI vac3(0xb4a), vac2

    Begin block 0xac7
    prev=[0xa6d], succ=[0xb4a]
    =================================
    0xac8: vac8(0x4) = CONST 
    0xaca: vaca = SLOAD vac8(0x4)
    0xacb: vacb(0xa) = CONST 
    0xacd: vacd(0x0) = CONST 
    0xad0: vad0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae5: vae5 = AND vad0(0xffffffffffffffffffffffffffffffffffffffff), v48a
    0xae6: vae6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafb: vafb = AND vae6(0xffffffffffffffffffffffffffffffffffffffff), vae5
    0xafd: MSTORE vacd(0x0), vafb
    0xafe: vafe(0x20) = CONST 
    0xb00: vb00(0x20) = ADD vafe(0x20), vacd(0x0)
    0xb03: MSTORE vb00(0x20), vacb(0xa)
    0xb04: vb04(0x20) = CONST 
    0xb06: vb06(0x40) = ADD vb04(0x20), vb00(0x20)
    0xb07: vb07(0x0) = CONST 
    0xb09: vb09 = SHA3 vb07(0x0), vb06(0x40)
    0xb0a: vb0a(0x0) = CONST 
    0xb0c: vb0c = CALLER 
    0xb0d: vb0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb22: vb22 = AND vb0d(0xffffffffffffffffffffffffffffffffffffffff), vb0c
    0xb23: vb23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb38: vb38 = AND vb23(0xffffffffffffffffffffffffffffffffffffffff), vb22
    0xb3a: MSTORE vb0a(0x0), vb38
    0xb3b: vb3b(0x20) = CONST 
    0xb3d: vb3d(0x20) = ADD vb3b(0x20), vb0a(0x0)
    0xb40: MSTORE vb3d(0x20), vb09
    0xb41: vb41(0x20) = CONST 
    0xb43: vb43(0x40) = ADD vb41(0x20), vb3d(0x20)
    0xb44: vb44(0x0) = CONST 
    0xb46: vb46 = SHA3 vb44(0x0), vb43(0x40)
    0xb47: vb47 = SLOAD vb46
    0xb48: vb48 = LT vb47, vaca
    0xb49: vb49 = ISZERO vb48
    0x8102: v8102(0xb4a) = CONST 
    0x8122: JUMP v8102(0xb4a)

    Begin block 0xb4a
    prev=[0xa6d, 0xac7], succ=[0xb51, 0xb59]
    =================================
    0xb4a_0x0: vb4a_0 = PHI vac0, vb49
    0xb4c: vb4c = ISZERO vb4a_0
    0xb4d: vb4d(0xb59) = CONST 
    0xb50: JUMPI vb4d(0xb59), vb4c

    Begin block 0xb51
    prev=[0xb4a], succ=[0xb59]
    =================================
    0xb52: vb52(0x0) = CONST 
    0xb54: vb54(0x4) = CONST 
    0xb56: vb56 = SLOAD vb54(0x4)
    0xb57: vb57 = LT vb56, vb52(0x0)
    0xb58: vb58 = ISZERO vb57
    0x8b02: v8b02(0xb59) = CONST 
    0x8b22: JUMP v8b02(0xb59)

    Begin block 0xb59
    prev=[0xb4a, 0xb51], succ=[0xb60, 0xb64]
    =================================
    0xb59_0x0: vb59_0 = PHI vac0, vb49, vb58
    0xb5a: vb5a = ISZERO vb59_0
    0xb5b: vb5b = ISZERO vb5a
    0xb5c: vb5c(0xb64) = CONST 
    0xb5f: JUMPI vb5c(0xb64), vb5b

    Begin block 0xb60
    prev=[0xb59], succ=[]
    =================================
    0xb60: vb60(0x0) = CONST 
    0xb63: REVERT vb60(0x0), vb60(0x0)

    Begin block 0xb64
    prev=[0xb59], succ=[0x4c4]
    =================================
    0xb65: vb65(0x4) = CONST 
    0xb67: vb67 = SLOAD vb65(0x4)
    0xb68: vb68(0x9) = CONST 
    0xb6a: vb6a(0x0) = CONST 
    0xb6d: vb6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb82: vb82 = AND vb6d(0xffffffffffffffffffffffffffffffffffffffff), v48a
    0xb83: vb83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb98: vb98 = AND vb83(0xffffffffffffffffffffffffffffffffffffffff), vb82
    0xb9a: MSTORE vb6a(0x0), vb98
    0xb9b: vb9b(0x20) = CONST 
    0xb9d: vb9d(0x20) = ADD vb9b(0x20), vb6a(0x0)
    0xba0: MSTORE vb9d(0x20), vb68(0x9)
    0xba1: vba1(0x20) = CONST 
    0xba3: vba3(0x40) = ADD vba1(0x20), vb9d(0x20)
    0xba4: vba4(0x0) = CONST 
    0xba6: vba6 = SHA3 vba4(0x0), vba3(0x40)
    0xba7: vba7(0x0) = CONST 
    0xbab: vbab = SLOAD vba6
    0xbac: vbac = SUB vbab, vb67
    0xbb2: SSTORE vba6, vbac
    0xbb4: vbb4(0x4) = CONST 
    0xbb6: vbb6 = SLOAD vbb4(0x4)
    0xbb7: vbb7(0xa) = CONST 
    0xbb9: vbb9(0x0) = CONST 
    0xbbc: vbbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd1: vbd1 = AND vbbc(0xffffffffffffffffffffffffffffffffffffffff), v48a
    0xbd2: vbd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe7: vbe7 = AND vbd2(0xffffffffffffffffffffffffffffffffffffffff), vbd1
    0xbe9: MSTORE vbb9(0x0), vbe7
    0xbea: vbea(0x20) = CONST 
    0xbec: vbec(0x20) = ADD vbea(0x20), vbb9(0x0)
    0xbef: MSTORE vbec(0x20), vbb7(0xa)
    0xbf0: vbf0(0x20) = CONST 
    0xbf2: vbf2(0x40) = ADD vbf0(0x20), vbec(0x20)
    0xbf3: vbf3(0x0) = CONST 
    0xbf5: vbf5 = SHA3 vbf3(0x0), vbf2(0x40)
    0xbf6: vbf6(0x0) = CONST 
    0xbf8: vbf8 = CALLER 
    0xbf9: vbf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0e: vc0e = AND vbf9(0xffffffffffffffffffffffffffffffffffffffff), vbf8
    0xc0f: vc0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc24: vc24 = AND vc0f(0xffffffffffffffffffffffffffffffffffffffff), vc0e
    0xc26: MSTORE vbf6(0x0), vc24
    0xc27: vc27(0x20) = CONST 
    0xc29: vc29(0x20) = ADD vc27(0x20), vbf6(0x0)
    0xc2c: MSTORE vc29(0x20), vbf5
    0xc2d: vc2d(0x20) = CONST 
    0xc2f: vc2f(0x40) = ADD vc2d(0x20), vc29(0x20)
    0xc30: vc30(0x0) = CONST 
    0xc32: vc32 = SHA3 vc30(0x0), vc2f(0x40)
    0xc33: vc33(0x0) = CONST 
    0xc37: vc37 = SLOAD vc32
    0xc38: vc38 = SUB vc37, vbb6
    0xc3e: SSTORE vc32, vc38
    0xc40: vc40(0x4) = CONST 
    0xc42: vc42 = SLOAD vc40(0x4)
    0xc43: vc43(0x9) = CONST 
    0xc45: vc45(0x0) = CONST 
    0xc48: vc48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5d: vc5d = AND vc48(0xffffffffffffffffffffffffffffffffffffffff), v4aa
    0xc5e: vc5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc73: vc73 = AND vc5e(0xffffffffffffffffffffffffffffffffffffffff), vc5d
    0xc75: MSTORE vc45(0x0), vc73
    0xc76: vc76(0x20) = CONST 
    0xc78: vc78(0x20) = ADD vc76(0x20), vc45(0x0)
    0xc7b: MSTORE vc78(0x20), vc43(0x9)
    0xc7c: vc7c(0x20) = CONST 
    0xc7e: vc7e(0x40) = ADD vc7c(0x20), vc78(0x20)
    0xc7f: vc7f(0x0) = CONST 
    0xc81: vc81 = SHA3 vc7f(0x0), vc7e(0x40)
    0xc82: vc82(0x0) = CONST 
    0xc86: vc86 = SLOAD vc81
    0xc87: vc87 = ADD vc86, vc42
    0xc8d: SSTORE vc81, vc87
    0xc90: vc90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca5: vca5 = AND vc90(0xffffffffffffffffffffffffffffffffffffffff), v4aa
    0xca7: vca7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbc: vcbc = AND vca7(0xffffffffffffffffffffffffffffffffffffffff), v48a
    0xcbd: vcbd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xcde: vcde(0x4) = CONST 
    0xce0: vce0 = SLOAD vcde(0x4)
    0xce1: vce1(0x40) = CONST 
    0xce3: vce3 = MLOAD vce1(0x40)
    0xce7: MSTORE vce3, vce0
    0xce8: vce8(0x20) = CONST 
    0xcea: vcea = ADD vce8(0x20), vce3
    0xcee: vcee(0x40) = CONST 
    0xcf0: vcf0 = MLOAD vcee(0x40)
    0xcf3: vcf3 = SUB vcea, vcf0
    0xcf5: LOG3 vcf0, vcf3, vcbd(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vcbc, vca5
    0xcf6: vcf6(0x1) = CONST 
    0xcff: JUMP v467(0x4c4)

    Begin block 0x4c4
    prev=[0xb64], succ=[]
    =================================
    0x4c5: v4c5(0x40) = CONST 
    0x4c7: v4c7 = MLOAD v4c5(0x40)
    0x4ca: v4ca = ISZERO vcf6(0x1)
    0x4cb: v4cb = ISZERO v4ca
    0x4cc: v4cc = ISZERO v4cb
    0x4cd: v4cd = ISZERO v4cc
    0x4cf: MSTORE v4c7, v4cd
    0x4d0: v4d0(0x20) = CONST 
    0x4d2: v4d2 = ADD v4d0(0x20), v4c7
    0x4d6: v4d6(0x40) = CONST 
    0x4d8: v4d8 = MLOAD v4d6(0x40)
    0x4db: v4db = SUB v4d2, v4d8
    0x4dd: RETURN v4d8, v4db

}

function icoEndDate()() public {
    Begin block 0x4de
    prev=[], succ=[0x4e6, 0x4ea]
    =================================
    0x4df: v4df = CALLVALUE 
    0x4e1: v4e1 = ISZERO v4df
    0x4e2: v4e2(0x4ea) = CONST 
    0x4e5: JUMPI v4e2(0x4ea), v4e1

    Begin block 0x4e6
    prev=[0x4de], succ=[]
    =================================
    0x4e6: v4e6(0x0) = CONST 
    0x4e9: REVERT v4e6(0x0), v4e6(0x0)

    Begin block 0x4ea
    prev=[0x4de], succ=[0xd00]
    =================================
    0x4ec: v4ec(0x4f3) = CONST 
    0x4ef: v4ef(0xd00) = CONST 
    0x4f2: JUMP v4ef(0xd00)

    Begin block 0xd00
    prev=[0x4ea], succ=[0x4f3]
    =================================
    0xd01: vd01(0x6) = CONST 
    0xd03: vd03 = SLOAD vd01(0x6)
    0xd05: JUMP v4ec(0x4f3)

    Begin block 0x4f3
    prev=[0xd00], succ=[]
    =================================
    0x4f4: v4f4(0x40) = CONST 
    0x4f6: v4f6 = MLOAD v4f4(0x40)
    0x4fa: MSTORE v4f6, vd03
    0x4fb: v4fb(0x20) = CONST 
    0x4fd: v4fd = ADD v4fb(0x20), v4f6
    0x501: v501(0x40) = CONST 
    0x503: v503 = MLOAD v501(0x40)
    0x506: v506 = SUB v4fd, v503
    0x508: RETURN v503, v506

}

function decimals()() public {
    Begin block 0x509
    prev=[], succ=[0x511, 0x515]
    =================================
    0x50a: v50a = CALLVALUE 
    0x50c: v50c = ISZERO v50a
    0x50d: v50d(0x515) = CONST 
    0x510: JUMPI v50d(0x515), v50c

    Begin block 0x511
    prev=[0x509], succ=[]
    =================================
    0x511: v511(0x0) = CONST 
    0x514: REVERT v511(0x0), v511(0x0)

    Begin block 0x515
    prev=[0x509], succ=[0xd06]
    =================================
    0x517: v517(0x51e) = CONST 
    0x51a: v51a(0xd06) = CONST 
    0x51d: JUMP v51a(0xd06)

    Begin block 0xd06
    prev=[0x515], succ=[0x51e]
    =================================
    0xd07: vd07(0x2) = CONST 
    0xd09: vd09 = SLOAD vd07(0x2)
    0xd0b: JUMP v517(0x51e)

    Begin block 0x51e
    prev=[0xd06], succ=[]
    =================================
    0x51f: v51f(0x40) = CONST 
    0x521: v521 = MLOAD v51f(0x40)
    0x525: MSTORE v521, vd09
    0x526: v526(0x20) = CONST 
    0x528: v528 = ADD v526(0x20), v521
    0x52c: v52c(0x40) = CONST 
    0x52e: v52e = MLOAD v52c(0x40)
    0x531: v531 = SUB v528, v52e
    0x533: RETURN v52e, v531

}

function _totalSupply()() public {
    Begin block 0x534
    prev=[], succ=[0x53c, 0x540]
    =================================
    0x535: v535 = CALLVALUE 
    0x537: v537 = ISZERO v535
    0x538: v538(0x540) = CONST 
    0x53b: JUMPI v538(0x540), v537

    Begin block 0x53c
    prev=[0x534], succ=[]
    =================================
    0x53c: v53c(0x0) = CONST 
    0x53f: REVERT v53c(0x0), v53c(0x0)

    Begin block 0x540
    prev=[0x534], succ=[0xd0c]
    =================================
    0x542: v542(0x549) = CONST 
    0x545: v545(0xd0c) = CONST 
    0x548: JUMP v545(0xd0c)

    Begin block 0xd0c
    prev=[0x540], succ=[0x549]
    =================================
    0xd0d: vd0d(0x3) = CONST 
    0xd0f: vd0f = SLOAD vd0d(0x3)
    0xd11: JUMP v542(0x549)

    Begin block 0x549
    prev=[0xd0c], succ=[]
    =================================
    0x54a: v54a(0x40) = CONST 
    0x54c: v54c = MLOAD v54a(0x40)
    0x550: MSTORE v54c, vd0f
    0x551: v551(0x20) = CONST 
    0x553: v553 = ADD v551(0x20), v54c
    0x557: v557(0x40) = CONST 
    0x559: v559 = MLOAD v557(0x40)
    0x55c: v55c = SUB v553, v559
    0x55e: RETURN v559, v55c

}

function ethFundMain()() public {
    Begin block 0x55f
    prev=[], succ=[0x567, 0x56b]
    =================================
    0x560: v560 = CALLVALUE 
    0x562: v562 = ISZERO v560
    0x563: v563(0x56b) = CONST 
    0x566: JUMPI v563(0x56b), v562

    Begin block 0x567
    prev=[0x55f], succ=[]
    =================================
    0x567: v567(0x0) = CONST 
    0x56a: REVERT v567(0x0), v567(0x0)

    Begin block 0x56b
    prev=[0x55f], succ=[0xd12]
    =================================
    0x56d: v56d(0x574) = CONST 
    0x570: v570(0xd12) = CONST 
    0x573: JUMP v570(0xd12)

    Begin block 0xd12
    prev=[0x56b], succ=[0x574]
    =================================
    0xd13: vd13(0x8) = CONST 
    0xd15: vd15(0x0) = CONST 
    0xd18: vd18 = SLOAD vd13(0x8)
    0xd1a: vd1a(0x100) = CONST 
    0xd1d: vd1d(0x1) = EXP vd1a(0x100), vd15(0x0)
    0xd1f: vd1f = DIV vd18, vd1d(0x1)
    0xd20: vd20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd35: vd35 = AND vd20(0xffffffffffffffffffffffffffffffffffffffff), vd1f
    0xd37: JUMP v56d(0x574)

    Begin block 0x574
    prev=[0xd12], succ=[]
    =================================
    0x575: v575(0x40) = CONST 
    0x577: v577 = MLOAD v575(0x40)
    0x57a: v57a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58f: v58f = AND v57a(0xffffffffffffffffffffffffffffffffffffffff), vd35
    0x590: v590(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a5: v5a5 = AND v590(0xffffffffffffffffffffffffffffffffffffffff), v58f
    0x5a7: MSTORE v577, v5a5
    0x5a8: v5a8(0x20) = CONST 
    0x5aa: v5aa = ADD v5a8(0x20), v577
    0x5ae: v5ae(0x40) = CONST 
    0x5b0: v5b0 = MLOAD v5ae(0x40)
    0x5b3: v5b3 = SUB v5aa, v5b0
    0x5b5: RETURN v5b0, v5b3

}

function balanceOf(address)() public {
    Begin block 0x5b6
    prev=[], succ=[0x5be, 0x5c2]
    =================================
    0x5b7: v5b7 = CALLVALUE 
    0x5b9: v5b9 = ISZERO v5b7
    0x5ba: v5ba(0x5c2) = CONST 
    0x5bd: JUMPI v5ba(0x5c2), v5b9

    Begin block 0x5be
    prev=[0x5b6], succ=[]
    =================================
    0x5be: v5be(0x0) = CONST 
    0x5c1: REVERT v5be(0x0), v5be(0x0)

    Begin block 0x5c2
    prev=[0x5b6], succ=[0xd38]
    =================================
    0x5c4: v5c4(0x5f7) = CONST 
    0x5c7: v5c7(0x4) = CONST 
    0x5ca: v5ca = CALLDATASIZE 
    0x5cb: v5cb = SUB v5ca, v5c7(0x4)
    0x5cd: v5cd = ADD v5c7(0x4), v5cb
    0x5d1: v5d1 = CALLDATALOAD v5c7(0x4)
    0x5d2: v5d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e7: v5e7 = AND v5d2(0xffffffffffffffffffffffffffffffffffffffff), v5d1
    0x5e9: v5e9(0x20) = CONST 
    0x5eb: v5eb(0x24) = ADD v5e9(0x20), v5c7(0x4)
    0x5f3: v5f3(0xd38) = CONST 
    0x5f6: JUMP v5f3(0xd38)

    Begin block 0xd38
    prev=[0x5c2], succ=[0x5f7]
    =================================
    0xd39: vd39(0x0) = CONST 
    0xd3b: vd3b(0x9) = CONST 
    0xd3d: vd3d(0x0) = CONST 
    0xd40: vd40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd55: vd55 = AND vd40(0xffffffffffffffffffffffffffffffffffffffff), v5e7
    0xd56: vd56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6b: vd6b = AND vd56(0xffffffffffffffffffffffffffffffffffffffff), vd55
    0xd6d: MSTORE vd3d(0x0), vd6b
    0xd6e: vd6e(0x20) = CONST 
    0xd70: vd70(0x20) = ADD vd6e(0x20), vd3d(0x0)
    0xd73: MSTORE vd70(0x20), vd3b(0x9)
    0xd74: vd74(0x20) = CONST 
    0xd76: vd76(0x40) = ADD vd74(0x20), vd70(0x20)
    0xd77: vd77(0x0) = CONST 
    0xd79: vd79 = SHA3 vd77(0x0), vd76(0x40)
    0xd7a: vd7a = SLOAD vd79
    0xd80: JUMP v5c4(0x5f7)

    Begin block 0x5f7
    prev=[0xd38], succ=[]
    =================================
    0x5f8: v5f8(0x40) = CONST 
    0x5fa: v5fa = MLOAD v5f8(0x40)
    0x5fe: MSTORE v5fa, vd7a
    0x5ff: v5ff(0x20) = CONST 
    0x601: v601 = ADD v5ff(0x20), v5fa
    0x605: v605(0x40) = CONST 
    0x607: v607 = MLOAD v605(0x40)
    0x60a: v60a = SUB v601, v607
    0x60c: RETURN v607, v60a

}

function stopped()() public {
    Begin block 0x60d
    prev=[], succ=[0x615, 0x619]
    =================================
    0x60e: v60e = CALLVALUE 
    0x610: v610 = ISZERO v60e
    0x611: v611(0x619) = CONST 
    0x614: JUMPI v611(0x619), v610

    Begin block 0x615
    prev=[0x60d], succ=[]
    =================================
    0x615: v615(0x0) = CONST 
    0x618: REVERT v615(0x0), v615(0x0)

    Begin block 0x619
    prev=[0x60d], succ=[0xd81]
    =================================
    0x61b: v61b(0x622) = CONST 
    0x61e: v61e(0xd81) = CONST 
    0x621: JUMP v61e(0xd81)

    Begin block 0xd81
    prev=[0x619], succ=[0x622]
    =================================
    0xd82: vd82(0x7) = CONST 
    0xd84: vd84(0x14) = CONST 
    0xd87: vd87 = SLOAD vd82(0x7)
    0xd89: vd89(0x100) = CONST 
    0xd8c: vd8c(0x10000000000000000000000000000000000000000) = EXP vd89(0x100), vd84(0x14)
    0xd8e: vd8e = DIV vd87, vd8c(0x10000000000000000000000000000000000000000)
    0xd8f: vd8f(0xff) = CONST 
    0xd91: vd91 = AND vd8f(0xff), vd8e
    0xd93: JUMP v61b(0x622)

    Begin block 0x622
    prev=[0xd81], succ=[]
    =================================
    0x623: v623(0x40) = CONST 
    0x625: v625 = MLOAD v623(0x40)
    0x628: v628 = ISZERO vd91
    0x629: v629 = ISZERO v628
    0x62a: v62a = ISZERO v629
    0x62b: v62b = ISZERO v62a
    0x62d: MSTORE v625, v62b
    0x62e: v62e(0x20) = CONST 
    0x630: v630 = ADD v62e(0x20), v625
    0x634: v634(0x40) = CONST 
    0x636: v636 = MLOAD v634(0x40)
    0x639: v639 = SUB v630, v636
    0x63b: RETURN v636, v639

}

function owner()() public {
    Begin block 0x63c
    prev=[], succ=[0x644, 0x648]
    =================================
    0x63d: v63d = CALLVALUE 
    0x63f: v63f = ISZERO v63d
    0x640: v640(0x648) = CONST 
    0x643: JUMPI v640(0x648), v63f

    Begin block 0x644
    prev=[0x63c], succ=[]
    =================================
    0x644: v644(0x0) = CONST 
    0x647: REVERT v644(0x0), v644(0x0)

    Begin block 0x648
    prev=[0x63c], succ=[0xd94]
    =================================
    0x64a: v64a(0x651) = CONST 
    0x64d: v64d(0xd94) = CONST 
    0x650: JUMP v64d(0xd94)

    Begin block 0xd94
    prev=[0x648], succ=[0x651]
    =================================
    0xd95: vd95(0x7) = CONST 
    0xd97: vd97(0x0) = CONST 
    0xd9a: vd9a = SLOAD vd95(0x7)
    0xd9c: vd9c(0x100) = CONST 
    0xd9f: vd9f(0x1) = EXP vd9c(0x100), vd97(0x0)
    0xda1: vda1 = DIV vd9a, vd9f(0x1)
    0xda2: vda2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb7: vdb7 = AND vda2(0xffffffffffffffffffffffffffffffffffffffff), vda1
    0xdb9: JUMP v64a(0x651)

    Begin block 0x651
    prev=[0xd94], succ=[]
    =================================
    0x652: v652(0x40) = CONST 
    0x654: v654 = MLOAD v652(0x40)
    0x657: v657(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x66c: v66c = AND v657(0xffffffffffffffffffffffffffffffffffffffff), vdb7
    0x66d: v66d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x682: v682 = AND v66d(0xffffffffffffffffffffffffffffffffffffffff), v66c
    0x684: MSTORE v654, v682
    0x685: v685(0x20) = CONST 
    0x687: v687 = ADD v685(0x20), v654
    0x68b: v68b(0x40) = CONST 
    0x68d: v68d = MLOAD v68b(0x40)
    0x690: v690 = SUB v687, v68d
    0x692: RETURN v68d, v690

}

function symbol()() public {
    Begin block 0x693
    prev=[], succ=[0x69b, 0x69f]
    =================================
    0x694: v694 = CALLVALUE 
    0x696: v696 = ISZERO v694
    0x697: v697(0x69f) = CONST 
    0x69a: JUMPI v697(0x69f), v696

    Begin block 0x69b
    prev=[0x693], succ=[]
    =================================
    0x69b: v69b(0x0) = CONST 
    0x69e: REVERT v69b(0x0), v69b(0x0)

    Begin block 0x69f
    prev=[0x693], succ=[0x6a8]
    =================================
    0x6a1: v6a1(0x6a8) = CONST 
    0x6a4: v6a4(0xdba) = CONST 
    0x6a7: v6a7_0, v6a7_1 = CALLPRIVATE v6a4(0xdba), v6a1(0x6a8)

    Begin block 0x6a8
    prev=[0x69f], succ=[0x6cd]
    =================================
    0x6a9: v6a9(0x40) = CONST 
    0x6ab: v6ab = MLOAD v6a9(0x40)
    0x6ae: v6ae(0x20) = CONST 
    0x6b0: v6b0 = ADD v6ae(0x20), v6ab
    0x6b3: v6b3 = SUB v6b0, v6ab
    0x6b5: MSTORE v6ab, v6b3
    0x6b9: v6b9 = MLOAD v6a7_0
    0x6bb: MSTORE v6b0, v6b9
    0x6bc: v6bc(0x20) = CONST 
    0x6be: v6be = ADD v6bc(0x20), v6b0
    0x6c2: v6c2 = MLOAD v6a7_0
    0x6c4: v6c4(0x20) = CONST 
    0x6c6: v6c6 = ADD v6c4(0x20), v6a7_0
    0x6cb: v6cb(0x0) = CONST 
    0x5902: v5902(0x6cd) = CONST 
    0x5922: JUMP v5902(0x6cd)

    Begin block 0x6cd
    prev=[0x6a8, 0x6d6], succ=[0x6d6, 0x6e8]
    =================================
    0x6cd_0x0: v6cd_0 = PHI v6cb(0x0), v6e1
    0x6d0: v6d0 = LT v6cd_0, v6c2
    0x6d1: v6d1 = ISZERO v6d0
    0x6d2: v6d2(0x6e8) = CONST 
    0x6d5: JUMPI v6d2(0x6e8), v6d1

    Begin block 0x6d6
    prev=[0x6cd], succ=[0x6cd]
    =================================
    0x6d6_0x0: v6d6_0 = PHI v6cb(0x0), v6e1
    0x6d8: v6d8 = ADD v6c6, v6d6_0
    0x6d9: v6d9 = MLOAD v6d8
    0x6dc: v6dc = ADD v6be, v6d6_0
    0x6dd: MSTORE v6dc, v6d9
    0x6de: v6de(0x20) = CONST 
    0x6e1: v6e1 = ADD v6d6_0, v6de(0x20)
    0x6e4: v6e4(0x6cd) = CONST 
    0x6e7: JUMP v6e4(0x6cd)

    Begin block 0x6e8
    prev=[0x6cd], succ=[0x6fc, 0x715]
    =================================
    0x6f1: v6f1 = ADD v6c2, v6be
    0x6f3: v6f3(0x1f) = CONST 
    0x6f5: v6f5 = AND v6f3(0x1f), v6c2
    0x6f7: v6f7 = ISZERO v6f5
    0x6f8: v6f8(0x715) = CONST 
    0x6fb: JUMPI v6f8(0x715), v6f7

    Begin block 0x6fc
    prev=[0x6e8], succ=[0x715]
    =================================
    0x6fe: v6fe = SUB v6f1, v6f5
    0x700: v700 = MLOAD v6fe
    0x701: v701(0x1) = CONST 
    0x704: v704(0x20) = CONST 
    0x706: v706 = SUB v704(0x20), v6f5
    0x707: v707(0x100) = CONST 
    0x70a: v70a = EXP v707(0x100), v706
    0x70b: v70b = SUB v70a, v701(0x1)
    0x70c: v70c = NOT v70b
    0x70d: v70d = AND v70c, v700
    0x70f: MSTORE v6fe, v70d
    0x710: v710(0x20) = CONST 
    0x712: v712 = ADD v710(0x20), v6fe
    0x6302: v6302(0x715) = CONST 
    0x6322: JUMP v6302(0x715)

    Begin block 0x715
    prev=[0x6e8, 0x6fc], succ=[]
    =================================
    0x715_0x1: v715_1 = PHI v6f1, v712
    0x71b: v71b(0x40) = CONST 
    0x71d: v71d = MLOAD v71b(0x40)
    0x720: v720 = SUB v715_1, v71d
    0x722: RETURN v71d, v720

}

function drain()() public {
    Begin block 0x723
    prev=[], succ=[0x72b, 0x72f]
    =================================
    0x724: v724 = CALLVALUE 
    0x726: v726 = ISZERO v724
    0x727: v727(0x72f) = CONST 
    0x72a: JUMPI v727(0x72f), v726

    Begin block 0x72b
    prev=[0x723], succ=[]
    =================================
    0x72b: v72b(0x0) = CONST 
    0x72e: REVERT v72b(0x0), v72b(0x0)

    Begin block 0x72f
    prev=[0x723], succ=[0x738]
    =================================
    0x731: v731(0x738) = CONST 
    0x734: v734(0xe58) = CONST 
    0x737: CALLPRIVATE v734(0xe58), v731(0x738)

    Begin block 0x738
    prev=[0x72f], succ=[]
    =================================
    0x739: STOP 

}

function tokens()() public {
    Begin block 0x73a
    prev=[], succ=[0x742, 0x746]
    =================================
    0x73b: v73b = CALLVALUE 
    0x73d: v73d = ISZERO v73b
    0x73e: v73e(0x746) = CONST 
    0x741: JUMPI v73e(0x746), v73d

    Begin block 0x742
    prev=[0x73a], succ=[]
    =================================
    0x742: v742(0x0) = CONST 
    0x745: REVERT v742(0x0), v742(0x0)

    Begin block 0x746
    prev=[0x73a], succ=[0xf36]
    =================================
    0x748: v748(0x74f) = CONST 
    0x74b: v74b(0xf36) = CONST 
    0x74e: JUMP v74b(0xf36)

    Begin block 0xf36
    prev=[0x746], succ=[0x74f]
    =================================
    0xf37: vf37(0x4) = CONST 
    0xf39: vf39 = SLOAD vf37(0x4)
    0xf3b: JUMP v748(0x74f)

    Begin block 0x74f
    prev=[0xf36], succ=[]
    =================================
    0x750: v750(0x40) = CONST 
    0x752: v752 = MLOAD v750(0x40)
    0x756: MSTORE v752, vf39
    0x757: v757(0x20) = CONST 
    0x759: v759 = ADD v757(0x20), v752
    0x75d: v75d(0x40) = CONST 
    0x75f: v75f = MLOAD v75d(0x40)
    0x762: v762 = SUB v759, v75f
    0x764: RETURN v75f, v762

}

function transfer(address,uint256)() public {
    Begin block 0x765
    prev=[], succ=[0x76d, 0x771]
    =================================
    0x766: v766 = CALLVALUE 
    0x768: v768 = ISZERO v766
    0x769: v769(0x771) = CONST 
    0x76c: JUMPI v769(0x771), v768

    Begin block 0x76d
    prev=[0x765], succ=[]
    =================================
    0x76d: v76d(0x0) = CONST 
    0x770: REVERT v76d(0x0), v76d(0x0)

    Begin block 0x771
    prev=[0x765], succ=[0xf3c]
    =================================
    0x773: v773(0x7b0) = CONST 
    0x776: v776(0x4) = CONST 
    0x779: v779 = CALLDATASIZE 
    0x77a: v77a = SUB v779, v776(0x4)
    0x77c: v77c = ADD v776(0x4), v77a
    0x780: v780 = CALLDATALOAD v776(0x4)
    0x781: v781(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x796: v796 = AND v781(0xffffffffffffffffffffffffffffffffffffffff), v780
    0x798: v798(0x20) = CONST 
    0x79a: v79a(0x24) = ADD v798(0x20), v776(0x4)
    0x7a0: v7a0 = CALLDATALOAD v79a(0x24)
    0x7a2: v7a2(0x20) = CONST 
    0x7a4: v7a4(0x44) = ADD v7a2(0x20), v79a(0x24)
    0x7ac: v7ac(0xf3c) = CONST 
    0x7af: JUMP v7ac(0xf3c)

    Begin block 0xf3c
    prev=[0x771], succ=[0xf97, 0xf9b]
    =================================
    0xf3d: vf3d(0x0) = CONST 
    0xf3f: vf3f(0x7) = CONST 
    0xf41: vf41(0x0) = CONST 
    0xf44: vf44 = SLOAD vf3f(0x7)
    0xf46: vf46(0x100) = CONST 
    0xf49: vf49(0x1) = EXP vf46(0x100), vf41(0x0)
    0xf4b: vf4b = DIV vf44, vf49(0x1)
    0xf4c: vf4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf61: vf61 = AND vf4c(0xffffffffffffffffffffffffffffffffffffffff), vf4b
    0xf62: vf62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf77: vf77 = AND vf62(0xffffffffffffffffffffffffffffffffffffffff), vf61
    0xf79: vf79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8e: vf8e = AND vf79(0xffffffffffffffffffffffffffffffffffffffff), v796
    0xf8f: vf8f = EQ vf8e, vf77
    0xf90: vf90 = ISZERO vf8f
    0xf91: vf91 = ISZERO vf90
    0xf92: vf92 = ISZERO vf91
    0xf93: vf93(0xf9b) = CONST 
    0xf96: JUMPI vf93(0xf9b), vf92

    Begin block 0xf97
    prev=[0xf3c], succ=[]
    =================================
    0xf97: vf97(0x0) = CONST 
    0xf9a: REVERT vf97(0x0), vf97(0x0)

    Begin block 0xf9b
    prev=[0xf3c], succ=[0x7b0]
    =================================
    0xf9c: vf9c(0x2) = CONST 
    0xf9e: vf9e = SLOAD vf9c(0x2)
    0xf9f: vf9f(0xa) = CONST 
    0xfa1: vfa1 = EXP vf9f(0xa), vf9e
    0xfa3: vfa3 = MUL v7a0, vfa1
    0xfa4: vfa4(0x4) = CONST 
    0xfa8: SSTORE vfa4(0x4), vfa3
    0xfaa: vfaa(0x4) = CONST 
    0xfac: vfac = SLOAD vfaa(0x4)
    0xfad: vfad(0x9) = CONST 
    0xfaf: vfaf(0x0) = CONST 
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc7: vfc7 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), v796
    0xfc8: vfc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfdd: vfdd = AND vfc8(0xffffffffffffffffffffffffffffffffffffffff), vfc7
    0xfdf: MSTORE vfaf(0x0), vfdd
    0xfe0: vfe0(0x20) = CONST 
    0xfe2: vfe2(0x20) = ADD vfe0(0x20), vfaf(0x0)
    0xfe5: MSTORE vfe2(0x20), vfad(0x9)
    0xfe6: vfe6(0x20) = CONST 
    0xfe8: vfe8(0x40) = ADD vfe6(0x20), vfe2(0x20)
    0xfe9: vfe9(0x0) = CONST 
    0xfeb: vfeb = SHA3 vfe9(0x0), vfe8(0x40)
    0xfec: vfec = SLOAD vfeb
    0xfed: vfed = ADD vfec, vfac
    0xfee: vfee(0x9) = CONST 
    0xff0: vff0(0x0) = CONST 
    0xff3: vff3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1008: v1008 = AND vff3(0xffffffffffffffffffffffffffffffffffffffff), v796
    0x1009: v1009(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101e: v101e = AND v1009(0xffffffffffffffffffffffffffffffffffffffff), v1008
    0x1020: MSTORE vff0(0x0), v101e
    0x1021: v1021(0x20) = CONST 
    0x1023: v1023(0x20) = ADD v1021(0x20), vff0(0x0)
    0x1026: MSTORE v1023(0x20), vfee(0x9)
    0x1027: v1027(0x20) = CONST 
    0x1029: v1029(0x40) = ADD v1027(0x20), v1023(0x20)
    0x102a: v102a(0x0) = CONST 
    0x102c: v102c = SHA3 v102a(0x0), v1029(0x40)
    0x102f: SSTORE v102c, vfed
    0x1031: v1031(0x4) = CONST 
    0x1033: v1033 = SLOAD v1031(0x4)
    0x1034: v1034(0x9) = CONST 
    0x1036: v1036(0x0) = CONST 
    0x1038: v1038(0x7) = CONST 
    0x103a: v103a(0x0) = CONST 
    0x103d: v103d = SLOAD v1038(0x7)
    0x103f: v103f(0x100) = CONST 
    0x1042: v1042(0x1) = EXP v103f(0x100), v103a(0x0)
    0x1044: v1044 = DIV v103d, v1042(0x1)
    0x1045: v1045(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105a: v105a = AND v1045(0xffffffffffffffffffffffffffffffffffffffff), v1044
    0x105b: v105b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1070: v1070 = AND v105b(0xffffffffffffffffffffffffffffffffffffffff), v105a
    0x1071: v1071(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1086: v1086 = AND v1071(0xffffffffffffffffffffffffffffffffffffffff), v1070
    0x1088: MSTORE v1036(0x0), v1086
    0x1089: v1089(0x20) = CONST 
    0x108b: v108b(0x20) = ADD v1089(0x20), v1036(0x0)
    0x108e: MSTORE v108b(0x20), v1034(0x9)
    0x108f: v108f(0x20) = CONST 
    0x1091: v1091(0x40) = ADD v108f(0x20), v108b(0x20)
    0x1092: v1092(0x0) = CONST 
    0x1094: v1094 = SHA3 v1092(0x0), v1091(0x40)
    0x1095: v1095 = SLOAD v1094
    0x1096: v1096 = SUB v1095, v1033
    0x1097: v1097(0x9) = CONST 
    0x1099: v1099(0x0) = CONST 
    0x109b: v109b(0x7) = CONST 
    0x109d: v109d(0x0) = CONST 
    0x10a0: v10a0 = SLOAD v109b(0x7)
    0x10a2: v10a2(0x100) = CONST 
    0x10a5: v10a5(0x1) = EXP v10a2(0x100), v109d(0x0)
    0x10a7: v10a7 = DIV v10a0, v10a5(0x1)
    0x10a8: v10a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bd: v10bd = AND v10a8(0xffffffffffffffffffffffffffffffffffffffff), v10a7
    0x10be: v10be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d3: v10d3 = AND v10be(0xffffffffffffffffffffffffffffffffffffffff), v10bd
    0x10d4: v10d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e9: v10e9 = AND v10d4(0xffffffffffffffffffffffffffffffffffffffff), v10d3
    0x10eb: MSTORE v1099(0x0), v10e9
    0x10ec: v10ec(0x20) = CONST 
    0x10ee: v10ee(0x20) = ADD v10ec(0x20), v1099(0x0)
    0x10f1: MSTORE v10ee(0x20), v1097(0x9)
    0x10f2: v10f2(0x20) = CONST 
    0x10f4: v10f4(0x40) = ADD v10f2(0x20), v10ee(0x20)
    0x10f5: v10f5(0x0) = CONST 
    0x10f7: v10f7 = SHA3 v10f5(0x0), v10f4(0x40)
    0x10fa: SSTORE v10f7, v1096
    0x10fd: v10fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1112: v1112 = AND v10fd(0xffffffffffffffffffffffffffffffffffffffff), v796
    0x1113: v1113(0x7) = CONST 
    0x1115: v1115(0x0) = CONST 
    0x1118: v1118 = SLOAD v1113(0x7)
    0x111a: v111a(0x100) = CONST 
    0x111d: v111d(0x1) = EXP v111a(0x100), v1115(0x0)
    0x111f: v111f = DIV v1118, v111d(0x1)
    0x1120: v1120(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1135: v1135 = AND v1120(0xffffffffffffffffffffffffffffffffffffffff), v111f
    0x1136: v1136(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114b: v114b = AND v1136(0xffffffffffffffffffffffffffffffffffffffff), v1135
    0x114c: v114c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x116d: v116d(0x4) = CONST 
    0x116f: v116f = SLOAD v116d(0x4)
    0x1170: v1170(0x40) = CONST 
    0x1172: v1172 = MLOAD v1170(0x40)
    0x1176: MSTORE v1172, v116f
    0x1177: v1177(0x20) = CONST 
    0x1179: v1179 = ADD v1177(0x20), v1172
    0x117d: v117d(0x40) = CONST 
    0x117f: v117f = MLOAD v117d(0x40)
    0x1182: v1182 = SUB v1179, v117f
    0x1184: LOG3 v117f, v1182, v114c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v114b, v1112
    0x1189: JUMP v773(0x7b0)

    Begin block 0x7b0
    prev=[0xf9b], succ=[]
    =================================
    0x7b1: v7b1(0x40) = CONST 
    0x7b3: v7b3 = MLOAD v7b1(0x40)
    0x7b6: v7b6 = ISZERO vf3d(0x0)
    0x7b7: v7b7 = ISZERO v7b6
    0x7b8: v7b8 = ISZERO v7b7
    0x7b9: v7b9 = ISZERO v7b8
    0x7bb: MSTORE v7b3, v7b9
    0x7bc: v7bc(0x20) = CONST 
    0x7be: v7be = ADD v7bc(0x20), v7b3
    0x7c2: v7c2(0x40) = CONST 
    0x7c4: v7c4 = MLOAD v7c2(0x40)
    0x7c7: v7c7 = SUB v7be, v7c4
    0x7c9: RETURN v7c4, v7c7

}

function ResumeICO()() public {
    Begin block 0x7ca
    prev=[], succ=[0x7d2, 0x7d6]
    =================================
    0x7cb: v7cb = CALLVALUE 
    0x7cd: v7cd = ISZERO v7cb
    0x7ce: v7ce(0x7d6) = CONST 
    0x7d1: JUMPI v7ce(0x7d6), v7cd

    Begin block 0x7d2
    prev=[0x7ca], succ=[]
    =================================
    0x7d2: v7d2(0x0) = CONST 
    0x7d5: REVERT v7d2(0x0), v7d2(0x0)

    Begin block 0x7d6
    prev=[0x7ca], succ=[0x118a]
    =================================
    0x7d8: v7d8(0x7df) = CONST 
    0x7db: v7db(0x118a) = CONST 
    0x7de: JUMP v7db(0x118a)

    Begin block 0x118a
    prev=[0x7d6], succ=[0x11e2, 0x11e6]
    =================================
    0x118b: v118b(0x7) = CONST 
    0x118d: v118d(0x0) = CONST 
    0x1190: v1190 = SLOAD v118b(0x7)
    0x1192: v1192(0x100) = CONST 
    0x1195: v1195(0x1) = EXP v1192(0x100), v118d(0x0)
    0x1197: v1197 = DIV v1190, v1195(0x1)
    0x1198: v1198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ad: v11ad = AND v1198(0xffffffffffffffffffffffffffffffffffffffff), v1197
    0x11ae: v11ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c3: v11c3 = AND v11ae(0xffffffffffffffffffffffffffffffffffffffff), v11ad
    0x11c4: v11c4 = CALLER 
    0x11c5: v11c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11da: v11da = AND v11c5(0xffffffffffffffffffffffffffffffffffffffff), v11c4
    0x11db: v11db = EQ v11da, v11c3
    0x11dc: v11dc = ISZERO v11db
    0x11dd: v11dd = ISZERO v11dc
    0x11de: v11de(0x11e6) = CONST 
    0x11e1: JUMPI v11de(0x11e6), v11dd

    Begin block 0x11e2
    prev=[0x118a], succ=[]
    =================================
    0x11e2: v11e2(0x0) = CONST 
    0x11e5: REVERT v11e2(0x0), v11e2(0x0)

    Begin block 0x11e6
    prev=[0x118a], succ=[0x7df]
    =================================
    0x11e7: v11e7(0x0) = CONST 
    0x11e9: v11e9(0x7) = CONST 
    0x11eb: v11eb(0x14) = CONST 
    0x11ed: v11ed(0x100) = CONST 
    0x11f0: v11f0(0x10000000000000000000000000000000000000000) = EXP v11ed(0x100), v11eb(0x14)
    0x11f2: v11f2 = SLOAD v11e9(0x7)
    0x11f4: v11f4(0xff) = CONST 
    0x11f6: v11f6(0xff0000000000000000000000000000000000000000) = MUL v11f4(0xff), v11f0(0x10000000000000000000000000000000000000000)
    0x11f7: v11f7(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v11f6(0xff0000000000000000000000000000000000000000)
    0x11f8: v11f8 = AND v11f7(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v11f2
    0x11fb: v11fb(0x1) = ISZERO v11e7(0x0)
    0x11fc: v11fc(0x0) = ISZERO v11fb(0x1)
    0x11fd: v11fd(0x0) = MUL v11fc(0x0), v11f0(0x10000000000000000000000000000000000000000)
    0x11fe: v11fe = OR v11fd(0x0), v11f8
    0x1200: SSTORE v11e9(0x7), v11fe
    0x1202: JUMP v7d8(0x7df)

    Begin block 0x7df
    prev=[0x11e6], succ=[]
    =================================
    0x7e0: STOP 

}

function PauseICO()() public {
    Begin block 0x7e1
    prev=[], succ=[0x7e9, 0x7ed]
    =================================
    0x7e2: v7e2 = CALLVALUE 
    0x7e4: v7e4 = ISZERO v7e2
    0x7e5: v7e5(0x7ed) = CONST 
    0x7e8: JUMPI v7e5(0x7ed), v7e4

    Begin block 0x7e9
    prev=[0x7e1], succ=[]
    =================================
    0x7e9: v7e9(0x0) = CONST 
    0x7ec: REVERT v7e9(0x0), v7e9(0x0)

    Begin block 0x7ed
    prev=[0x7e1], succ=[0x1203]
    =================================
    0x7ef: v7ef(0x7f6) = CONST 
    0x7f2: v7f2(0x1203) = CONST 
    0x7f5: JUMP v7f2(0x1203)

    Begin block 0x1203
    prev=[0x7ed], succ=[0x125b, 0x125f]
    =================================
    0x1204: v1204(0x7) = CONST 
    0x1206: v1206(0x0) = CONST 
    0x1209: v1209 = SLOAD v1204(0x7)
    0x120b: v120b(0x100) = CONST 
    0x120e: v120e(0x1) = EXP v120b(0x100), v1206(0x0)
    0x1210: v1210 = DIV v1209, v120e(0x1)
    0x1211: v1211(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1226: v1226 = AND v1211(0xffffffffffffffffffffffffffffffffffffffff), v1210
    0x1227: v1227(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123c: v123c = AND v1227(0xffffffffffffffffffffffffffffffffffffffff), v1226
    0x123d: v123d = CALLER 
    0x123e: v123e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1253: v1253 = AND v123e(0xffffffffffffffffffffffffffffffffffffffff), v123d
    0x1254: v1254 = EQ v1253, v123c
    0x1255: v1255 = ISZERO v1254
    0x1256: v1256 = ISZERO v1255
    0x1257: v1257(0x125f) = CONST 
    0x125a: JUMPI v1257(0x125f), v1256

    Begin block 0x125b
    prev=[0x1203], succ=[]
    =================================
    0x125b: v125b(0x0) = CONST 
    0x125e: REVERT v125b(0x0), v125b(0x0)

    Begin block 0x125f
    prev=[0x1203], succ=[0x7f6]
    =================================
    0x1260: v1260(0x1) = CONST 
    0x1262: v1262(0x7) = CONST 
    0x1264: v1264(0x14) = CONST 
    0x1266: v1266(0x100) = CONST 
    0x1269: v1269(0x10000000000000000000000000000000000000000) = EXP v1266(0x100), v1264(0x14)
    0x126b: v126b = SLOAD v1262(0x7)
    0x126d: v126d(0xff) = CONST 
    0x126f: v126f(0xff0000000000000000000000000000000000000000) = MUL v126d(0xff), v1269(0x10000000000000000000000000000000000000000)
    0x1270: v1270(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v126f(0xff0000000000000000000000000000000000000000)
    0x1271: v1271 = AND v1270(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v126b
    0x1274: v1274(0x0) = ISZERO v1260(0x1)
    0x1275: v1275(0x1) = ISZERO v1274(0x0)
    0x1276: v1276(0x10000000000000000000000000000000000000000) = MUL v1275(0x1), v1269(0x10000000000000000000000000000000000000000)
    0x1277: v1277 = OR v1276(0x10000000000000000000000000000000000000000), v1271
    0x1279: SSTORE v1262(0x7), v1277
    0x127b: JUMP v7ef(0x7f6)

    Begin block 0x7f6
    prev=[0x125f], succ=[]
    =================================
    0x7f7: STOP 

}

function allowance(address,address)() public {
    Begin block 0x7f8
    prev=[], succ=[0x800, 0x804]
    =================================
    0x7f9: v7f9 = CALLVALUE 
    0x7fb: v7fb = ISZERO v7f9
    0x7fc: v7fc(0x804) = CONST 
    0x7ff: JUMPI v7fc(0x804), v7fb

    Begin block 0x800
    prev=[0x7f8], succ=[]
    =================================
    0x800: v800(0x0) = CONST 
    0x803: REVERT v800(0x0), v800(0x0)

    Begin block 0x804
    prev=[0x7f8], succ=[0x127c]
    =================================
    0x806: v806(0x859) = CONST 
    0x809: v809(0x4) = CONST 
    0x80c: v80c = CALLDATASIZE 
    0x80d: v80d = SUB v80c, v809(0x4)
    0x80f: v80f = ADD v809(0x4), v80d
    0x813: v813 = CALLDATALOAD v809(0x4)
    0x814: v814(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x829: v829 = AND v814(0xffffffffffffffffffffffffffffffffffffffff), v813
    0x82b: v82b(0x20) = CONST 
    0x82d: v82d(0x24) = ADD v82b(0x20), v809(0x4)
    0x833: v833 = CALLDATALOAD v82d(0x24)
    0x834: v834(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x849: v849 = AND v834(0xffffffffffffffffffffffffffffffffffffffff), v833
    0x84b: v84b(0x20) = CONST 
    0x84d: v84d(0x44) = ADD v84b(0x20), v82d(0x24)
    0x855: v855(0x127c) = CONST 
    0x858: JUMP v855(0x127c)

    Begin block 0x127c
    prev=[0x804], succ=[0x129f, 0x12bb]
    =================================
    0x127d: v127d(0x0) = CONST 
    0x1281: v1281(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1296: v1296 = AND v1281(0xffffffffffffffffffffffffffffffffffffffff), v829
    0x1297: v1297 = EQ v1296, v127d(0x0)
    0x1298: v1298 = ISZERO v1297
    0x129a: v129a = ISZERO v1298
    0x129b: v129b(0x12bb) = CONST 
    0x129e: JUMPI v129b(0x12bb), v129a

    Begin block 0x129f
    prev=[0x127c], succ=[0x12bb]
    =================================
    0x12a0: v12a0(0x0) = CONST 
    0x12a3: v12a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b8: v12b8 = AND v12a3(0xffffffffffffffffffffffffffffffffffffffff), v849
    0x12b9: v12b9 = EQ v12b8, v12a0(0x0)
    0x12ba: v12ba = ISZERO v12b9
    0xa902: va902(0x12bb) = CONST 
    0xa922: JUMP va902(0x12bb)

    Begin block 0x12bb
    prev=[0x127c, 0x129f], succ=[0x12c2, 0x12c6]
    =================================
    0x12bb_0x0: v12bb_0 = PHI v1298, v12ba
    0x12bc: v12bc = ISZERO v12bb_0
    0x12bd: v12bd = ISZERO v12bc
    0x12be: v12be(0x12c6) = CONST 
    0x12c1: JUMPI v12be(0x12c6), v12bd

    Begin block 0x12c2
    prev=[0x12bb], succ=[]
    =================================
    0x12c2: v12c2(0x0) = CONST 
    0x12c5: REVERT v12c2(0x0), v12c2(0x0)

    Begin block 0x12c6
    prev=[0x12bb], succ=[0x859]
    =================================
    0x12c7: v12c7(0xa) = CONST 
    0x12c9: v12c9(0x0) = CONST 
    0x12cc: v12cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e1: v12e1 = AND v12cc(0xffffffffffffffffffffffffffffffffffffffff), v829
    0x12e2: v12e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f7: v12f7 = AND v12e2(0xffffffffffffffffffffffffffffffffffffffff), v12e1
    0x12f9: MSTORE v12c9(0x0), v12f7
    0x12fa: v12fa(0x20) = CONST 
    0x12fc: v12fc(0x20) = ADD v12fa(0x20), v12c9(0x0)
    0x12ff: MSTORE v12fc(0x20), v12c7(0xa)
    0x1300: v1300(0x20) = CONST 
    0x1302: v1302(0x40) = ADD v1300(0x20), v12fc(0x20)
    0x1303: v1303(0x0) = CONST 
    0x1305: v1305 = SHA3 v1303(0x0), v1302(0x40)
    0x1306: v1306(0x0) = CONST 
    0x1309: v1309(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131e: v131e = AND v1309(0xffffffffffffffffffffffffffffffffffffffff), v849
    0x131f: v131f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1334: v1334 = AND v131f(0xffffffffffffffffffffffffffffffffffffffff), v131e
    0x1336: MSTORE v1306(0x0), v1334
    0x1337: v1337(0x20) = CONST 
    0x1339: v1339(0x20) = ADD v1337(0x20), v1306(0x0)
    0x133c: MSTORE v1339(0x20), v1305
    0x133d: v133d(0x20) = CONST 
    0x133f: v133f(0x40) = ADD v133d(0x20), v1339(0x20)
    0x1340: v1340(0x0) = CONST 
    0x1342: v1342 = SHA3 v1340(0x0), v133f(0x40)
    0x1343: v1343 = SLOAD v1342
    0x134a: JUMP v806(0x859)

    Begin block 0x859
    prev=[0x12c6], succ=[]
    =================================
    0x85a: v85a(0x40) = CONST 
    0x85c: v85c = MLOAD v85a(0x40)
    0x860: MSTORE v85c, v1343
    0x861: v861(0x20) = CONST 
    0x863: v863 = ADD v861(0x20), v85c
    0x867: v867(0x40) = CONST 
    0x869: v869 = MLOAD v867(0x40)
    0x86c: v86c = SUB v863, v869
    0x86e: RETURN v869, v86c

}

function 0x86f(v86farg0) private {
    Begin block 0x86f
    prev=[], succ=[0x8bf, 0x15264]
    =================================
    0x870: v870(0x0) = CONST 
    0x873: v873 = SLOAD v870(0x0)
    0x874: v874(0x1) = CONST 
    0x877: v877(0x1) = CONST 
    0x879: v879 = AND v877(0x1), v873
    0x87a: v87a = ISZERO v879
    0x87b: v87b(0x100) = CONST 
    0x87e: v87e = MUL v87b(0x100), v87a
    0x87f: v87f = SUB v87e, v874(0x1)
    0x880: v880 = AND v87f, v873
    0x881: v881(0x2) = CONST 
    0x884: v884 = DIV v880, v881(0x2)
    0x886: v886(0x1f) = CONST 
    0x888: v888 = ADD v886(0x1f), v884
    0x889: v889(0x20) = CONST 
    0x88d: v88d = DIV v888, v889(0x20)
    0x88e: v88e = MUL v88d, v889(0x20)
    0x88f: v88f(0x20) = CONST 
    0x891: v891 = ADD v88f(0x20), v88e
    0x892: v892(0x40) = CONST 
    0x894: v894 = MLOAD v892(0x40)
    0x897: v897 = ADD v894, v891
    0x898: v898(0x40) = CONST 
    0x89a: MSTORE v898(0x40), v897
    0x8a1: MSTORE v894, v884
    0x8a2: v8a2(0x20) = CONST 
    0x8a4: v8a4 = ADD v8a2(0x20), v894
    0x8a7: v8a7 = SLOAD v870(0x0)
    0x8a8: v8a8(0x1) = CONST 
    0x8ab: v8ab(0x1) = CONST 
    0x8ad: v8ad = AND v8ab(0x1), v8a7
    0x8ae: v8ae = ISZERO v8ad
    0x8af: v8af(0x100) = CONST 
    0x8b2: v8b2 = MUL v8af(0x100), v8ae
    0x8b3: v8b3 = SUB v8b2, v8a8(0x1)
    0x8b4: v8b4 = AND v8b3, v8a7
    0x8b5: v8b5(0x2) = CONST 
    0x8b8: v8b8 = DIV v8b4, v8b5(0x2)
    0x8ba: v8ba = ISZERO v8b8
    0x8bb: v8bb(0x15264) = CONST 
    0x8be: JUMPI v8bb(0x15264), v8ba

    Begin block 0x8bf
    prev=[0x86f], succ=[0x8c7, 0x8da]
    =================================
    0x8c0: v8c0(0x1f) = CONST 
    0x8c2: v8c2 = LT v8c0(0x1f), v8b8
    0x8c3: v8c3(0x8da) = CONST 
    0x8c6: JUMPI v8c3(0x8da), v8c2

    Begin block 0x8c7
    prev=[0x8bf], succ=[0x1528b]
    =================================
    0x8c7: v8c7(0x100) = CONST 
    0x8cc: v8cc = SLOAD v870(0x0)
    0x8cd: v8cd = DIV v8cc, v8c7(0x100)
    0x8ce: v8ce = MUL v8cd, v8c7(0x100)
    0x8d0: MSTORE v8a4, v8ce
    0x8d2: v8d2(0x20) = CONST 
    0x8d4: v8d4 = ADD v8d2(0x20), v8a4
    0x8d6: v8d6(0x1528b) = CONST 
    0x8d9: JUMP v8d6(0x1528b)

    Begin block 0x1528b
    prev=[0x8c7], succ=[]
    =================================
    0x15292: RETURNPRIVATE v86farg0, v894, v86farg0

    Begin block 0x8da
    prev=[0x8bf], succ=[0x8e8]
    =================================
    0x8dc: v8dc = ADD v8a4, v8b8
    0x8df: v8df(0x0) = CONST 
    0x8e1: MSTORE v8df(0x0), v870(0x0)
    0x8e2: v8e2(0x20) = CONST 
    0x8e4: v8e4(0x0) = CONST 
    0x8e6: v8e6 = SHA3 v8e4(0x0), v8e2(0x20)
    0x6d02: v6d02(0x8e8) = CONST 
    0x6d22: JUMP v6d02(0x8e8)

    Begin block 0x8e8
    prev=[0x8da, 0x8e8], succ=[0x8e8, 0x8fc]
    =================================
    0x8e8_0x0: v8e8_0 = PHI v8a4, v8f4
    0x8e8_0x1: v8e8_1 = PHI v8e6, v8f0
    0x8ea: v8ea = SLOAD v8e8_1
    0x8ec: MSTORE v8e8_0, v8ea
    0x8ee: v8ee(0x1) = CONST 
    0x8f0: v8f0 = ADD v8ee(0x1), v8e8_1
    0x8f2: v8f2(0x20) = CONST 
    0x8f4: v8f4 = ADD v8f2(0x20), v8e8_0
    0x8f7: v8f7 = GT v8dc, v8f4
    0x8f8: v8f8(0x8e8) = CONST 
    0x8fb: JUMPI v8f8(0x8e8), v8f7

    Begin block 0x8fc
    prev=[0x8e8], succ=[0x15300]
    =================================
    0x8fe: v8fe = SUB v8f4, v8dc
    0x8ff: v8ff(0x1f) = CONST 
    0x901: v901 = AND v8ff(0x1f), v8fe
    0x903: v903 = ADD v8dc, v901
    0x7702: v7702(0x15300) = CONST 
    0x7722: JUMP v7702(0x15300)

    Begin block 0x15300
    prev=[0x8fc], succ=[]
    =================================
    0x15307: RETURNPRIVATE v86farg0, v894, v86farg0

    Begin block 0x15264
    prev=[0x86f], succ=[]
    =================================
    0x1526b: RETURNPRIVATE v86farg0, v894, v86farg0

}

function 0xdba(vdbaarg0) private {
    Begin block 0xdba
    prev=[], succ=[0xe0a, 0x152b2]
    =================================
    0xdbb: vdbb(0x1) = CONST 
    0xdbe: vdbe = SLOAD vdbb(0x1)
    0xdbf: vdbf(0x1) = CONST 
    0xdc2: vdc2(0x1) = CONST 
    0xdc4: vdc4 = AND vdc2(0x1), vdbe
    0xdc5: vdc5 = ISZERO vdc4
    0xdc6: vdc6(0x100) = CONST 
    0xdc9: vdc9 = MUL vdc6(0x100), vdc5
    0xdca: vdca = SUB vdc9, vdbf(0x1)
    0xdcb: vdcb = AND vdca, vdbe
    0xdcc: vdcc(0x2) = CONST 
    0xdcf: vdcf = DIV vdcb, vdcc(0x2)
    0xdd1: vdd1(0x1f) = CONST 
    0xdd3: vdd3 = ADD vdd1(0x1f), vdcf
    0xdd4: vdd4(0x20) = CONST 
    0xdd8: vdd8 = DIV vdd3, vdd4(0x20)
    0xdd9: vdd9 = MUL vdd8, vdd4(0x20)
    0xdda: vdda(0x20) = CONST 
    0xddc: vddc = ADD vdda(0x20), vdd9
    0xddd: vddd(0x40) = CONST 
    0xddf: vddf = MLOAD vddd(0x40)
    0xde2: vde2 = ADD vddf, vddc
    0xde3: vde3(0x40) = CONST 
    0xde5: MSTORE vde3(0x40), vde2
    0xdec: MSTORE vddf, vdcf
    0xded: vded(0x20) = CONST 
    0xdef: vdef = ADD vded(0x20), vddf
    0xdf2: vdf2 = SLOAD vdbb(0x1)
    0xdf3: vdf3(0x1) = CONST 
    0xdf6: vdf6(0x1) = CONST 
    0xdf8: vdf8 = AND vdf6(0x1), vdf2
    0xdf9: vdf9 = ISZERO vdf8
    0xdfa: vdfa(0x100) = CONST 
    0xdfd: vdfd = MUL vdfa(0x100), vdf9
    0xdfe: vdfe = SUB vdfd, vdf3(0x1)
    0xdff: vdff = AND vdfe, vdf2
    0xe00: ve00(0x2) = CONST 
    0xe03: ve03 = DIV vdff, ve00(0x2)
    0xe05: ve05 = ISZERO ve03
    0xe06: ve06(0x152b2) = CONST 
    0xe09: JUMPI ve06(0x152b2), ve05

    Begin block 0xe0a
    prev=[0xdba], succ=[0xe12, 0xe25]
    =================================
    0xe0b: ve0b(0x1f) = CONST 
    0xe0d: ve0d = LT ve0b(0x1f), ve03
    0xe0e: ve0e(0xe25) = CONST 
    0xe11: JUMPI ve0e(0xe25), ve0d

    Begin block 0xe12
    prev=[0xe0a], succ=[0x152d9]
    =================================
    0xe12: ve12(0x100) = CONST 
    0xe17: ve17 = SLOAD vdbb(0x1)
    0xe18: ve18 = DIV ve17, ve12(0x100)
    0xe19: ve19 = MUL ve18, ve12(0x100)
    0xe1b: MSTORE vdef, ve19
    0xe1d: ve1d(0x20) = CONST 
    0xe1f: ve1f = ADD ve1d(0x20), vdef
    0xe21: ve21(0x152d9) = CONST 
    0xe24: JUMP ve21(0x152d9)

    Begin block 0x152d9
    prev=[0xe12], succ=[]
    =================================
    0x152e0: RETURNPRIVATE vdbaarg0, vddf, vdbaarg0

    Begin block 0xe25
    prev=[0xe0a], succ=[0xe33]
    =================================
    0xe27: ve27 = ADD vdef, ve03
    0xe2a: ve2a(0x0) = CONST 
    0xe2c: MSTORE ve2a(0x0), vdbb(0x1)
    0xe2d: ve2d(0x20) = CONST 
    0xe2f: ve2f(0x0) = CONST 
    0xe31: ve31 = SHA3 ve2f(0x0), ve2d(0x20)
    0x9502: v9502(0xe33) = CONST 
    0x9522: JUMP v9502(0xe33)

    Begin block 0xe33
    prev=[0xe25, 0xe33], succ=[0xe33, 0xe47]
    =================================
    0xe33_0x0: ve33_0 = PHI vdef, ve3f
    0xe33_0x1: ve33_1 = PHI ve31, ve3b
    0xe35: ve35 = SLOAD ve33_1
    0xe37: MSTORE ve33_0, ve35
    0xe39: ve39(0x1) = CONST 
    0xe3b: ve3b = ADD ve39(0x1), ve33_1
    0xe3d: ve3d(0x20) = CONST 
    0xe3f: ve3f = ADD ve3d(0x20), ve33_0
    0xe42: ve42 = GT ve27, ve3f
    0xe43: ve43(0xe33) = CONST 
    0xe46: JUMPI ve43(0xe33), ve42

    Begin block 0xe47
    prev=[0xe33], succ=[0x15327]
    =================================
    0xe49: ve49 = SUB ve3f, ve27
    0xe4a: ve4a(0x1f) = CONST 
    0xe4c: ve4c = AND ve4a(0x1f), ve49
    0xe4e: ve4e = ADD ve27, ve4c
    0x9f02: v9f02(0x15327) = CONST 
    0x9f22: JUMP v9f02(0x15327)

    Begin block 0x15327
    prev=[0xe47], succ=[]
    =================================
    0x1532e: RETURNPRIVATE vdbaarg0, vddf, vdbaarg0

    Begin block 0x152b2
    prev=[0xdba], succ=[]
    =================================
    0x152b9: RETURNPRIVATE vdbaarg0, vddf, vdbaarg0

}

function 0xe58(ve58arg0) private {
    Begin block 0xe58
    prev=[], succ=[0xeb0, 0xeb4]
    =================================
    0xe59: ve59(0x7) = CONST 
    0xe5b: ve5b(0x0) = CONST 
    0xe5e: ve5e = SLOAD ve59(0x7)
    0xe60: ve60(0x100) = CONST 
    0xe63: ve63(0x1) = EXP ve60(0x100), ve5b(0x0)
    0xe65: ve65 = DIV ve5e, ve63(0x1)
    0xe66: ve66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7b: ve7b = AND ve66(0xffffffffffffffffffffffffffffffffffffffff), ve65
    0xe7c: ve7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe91: ve91 = AND ve7c(0xffffffffffffffffffffffffffffffffffffffff), ve7b
    0xe92: ve92 = CALLER 
    0xe93: ve93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea8: vea8 = AND ve93(0xffffffffffffffffffffffffffffffffffffffff), ve92
    0xea9: vea9 = EQ vea8, ve91
    0xeaa: veaa = ISZERO vea9
    0xeab: veab = ISZERO veaa
    0xeac: veac(0xeb4) = CONST 
    0xeaf: JUMPI veac(0xeb4), veab

    Begin block 0xeb0
    prev=[0xe58], succ=[]
    =================================
    0xeb0: veb0(0x0) = CONST 
    0xeb3: REVERT veb0(0x0), veb0(0x0)

    Begin block 0xeb4
    prev=[0xe58], succ=[0xf2a, 0xf33]
    =================================
    0xeb5: veb5(0x8) = CONST 
    0xeb7: veb7(0x0) = CONST 
    0xeba: veba = SLOAD veb5(0x8)
    0xebc: vebc(0x100) = CONST 
    0xebf: vebf(0x1) = EXP vebc(0x100), veb7(0x0)
    0xec1: vec1 = DIV veba, vebf(0x1)
    0xec2: vec2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed7: ved7 = AND vec2(0xffffffffffffffffffffffffffffffffffffffff), vec1
    0xed8: ved8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeed: veed = AND ved8(0xffffffffffffffffffffffffffffffffffffffff), ved7
    0xeee: veee(0x8fc) = CONST 
    0xef1: vef1 = ADDRESS 
    0xef2: vef2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf07: vf07 = AND vef2(0xffffffffffffffffffffffffffffffffffffffff), vef1
    0xf08: vf08 = BALANCE vf07
    0xf0b: vf0b = ISZERO vf08
    0xf0c: vf0c = MUL vf0b, veee(0x8fc)
    0xf0e: vf0e(0x40) = CONST 
    0xf10: vf10 = MLOAD vf0e(0x40)
    0xf11: vf11(0x0) = CONST 
    0xf13: vf13(0x40) = CONST 
    0xf15: vf15 = MLOAD vf13(0x40)
    0xf18: vf18 = SUB vf10, vf15
    0xf1d: vf1d = CALL vf0c, veed, vf08, vf15, vf18, vf15, vf11(0x0)
    0xf23: vf23 = ISZERO vf1d
    0xf25: vf25 = ISZERO vf23
    0xf26: vf26(0xf33) = CONST 
    0xf29: JUMPI vf26(0xf33), vf25

    Begin block 0xf2a
    prev=[0xeb4], succ=[]
    =================================
    0xf2a: vf2a = RETURNDATASIZE 
    0xf2b: vf2b(0x0) = CONST 
    0xf2e: RETURNDATACOPY vf2b(0x0), vf2b(0x0), vf2a
    0xf2f: vf2f = RETURNDATASIZE 
    0xf30: vf30(0x0) = CONST 
    0xf32: REVERT vf30(0x0), vf2f

    Begin block 0xf33
    prev=[0xeb4], succ=[]
    =================================
    0xf35: RETURNPRIVATE ve58arg0

}

