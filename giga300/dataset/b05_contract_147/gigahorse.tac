// ---- Gigahorse recovered facts ----
// Contract: b05_contract_147
// Public functions (24):
//   allowance(address,address)  [0xdd62ed3e]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   buy()  [0xa6f2ae3a]
//   buyPrice()  [0x8620410b]
//   contractLaunched()  [0xaec205a5]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   launchContract()  [0x19d45a08]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sell(uint256)  [0xe4849b32]
//   sellPrice()  [0x4b750334]
//   setPrices(uint256,uint256)  [0x5fefda7]
//   stakingStatus()  [0x455ab53c]
//   symbol()  [0x95d89b41]
//   tokenBurner(uint256)  [0x8b1cc4f4]
//   tokenFactory(uint256)  [0x5f2ef12d]
//   tokenIsFrozen()  [0xb8b3b2f4]
//   tokenMintingEnabled()  [0xb966f350]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawAll()  [0x853828b6]
// Storage (13 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x5, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x5_1_1]
//   slot 0x5, bytes 2-2, width 1 byte (bool/uint8-sized)   [stor0x5_2_2]
//   slot 0x5, bytes 3-3, width 1 byte (bool/uint8-sized)   [stor0x5_3_3]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
// Access-guarded functions (7):
//   launchContract() guarded by stor0x0_0_19 [owner/access-guarded]
//   sell(uint256) guarded by 0x7
//   setPrices(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   tokenBurner(uint256) guarded by 0x7
//   tokenBurner(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   tokenFactory(uint256) guarded by 0x7
//   tokenFactory(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x7
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x306c4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x216c4: v216c4(0x306c4) = CONST 
    0x216e4: JUMPI v216c4(0x306c4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x310c4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x5fefda7) = CONST 
    0x3c: v3c = EQ v37(0x5fefda7), v35
    0x220c4: v220c4(0x310c4) = CONST 
    0x220e4: JUMPI v220c4(0x310c4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x31ac4]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x22ac4: v22ac4(0x31ac4) = CONST 
    0x22ae4: JUMPI v22ac4(0x31ac4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x324c4]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x234c4: v234c4(0x324c4) = CONST 
    0x234e4: JUMPI v234c4(0x324c4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x32ec4]
    =================================
    0x58: v58(0x19d45a08) = CONST 
    0x5d: v5d = EQ v58(0x19d45a08), v35
    0x23ec4: v23ec4(0x32ec4) = CONST 
    0x23ee4: JUMPI v23ec4(0x32ec4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x338c4]
    =================================
    0x63: v63(0x27e235e3) = CONST 
    0x68: v68 = EQ v63(0x27e235e3), v35
    0x248c4: v248c4(0x338c4) = CONST 
    0x248e4: JUMPI v248c4(0x338c4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x342c4]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x252c4: v252c4(0x342c4) = CONST 
    0x252e4: JUMPI v252c4(0x342c4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x34cc4]
    =================================
    0x79: v79(0x455ab53c) = CONST 
    0x7e: v7e = EQ v79(0x455ab53c), v35
    0x25cc4: v25cc4(0x34cc4) = CONST 
    0x25ce4: JUMPI v25cc4(0x34cc4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x356c4]
    =================================
    0x84: v84(0x4b750334) = CONST 
    0x89: v89 = EQ v84(0x4b750334), v35
    0x266c4: v266c4(0x356c4) = CONST 
    0x266e4: JUMPI v266c4(0x356c4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x360c4]
    =================================
    0x8f: v8f(0x5f2ef12d) = CONST 
    0x94: v94 = EQ v8f(0x5f2ef12d), v35
    0x270c4: v270c4(0x360c4) = CONST 
    0x270e4: JUMPI v270c4(0x360c4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x36ac4]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x27ac4: v27ac4(0x36ac4) = CONST 
    0x27ae4: JUMPI v27ac4(0x36ac4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x374c4]
    =================================
    0xa5: va5(0x853828b6) = CONST 
    0xaa: vaa = EQ va5(0x853828b6), v35
    0x284c4: v284c4(0x374c4) = CONST 
    0x284e4: JUMPI v284c4(0x374c4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x37ec4]
    =================================
    0xb0: vb0(0x8620410b) = CONST 
    0xb5: vb5 = EQ vb0(0x8620410b), v35
    0x28ec4: v28ec4(0x37ec4) = CONST 
    0x28ee4: JUMPI v28ec4(0x37ec4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x388c4]
    =================================
    0xbb: vbb(0x8b1cc4f4) = CONST 
    0xc0: vc0 = EQ vbb(0x8b1cc4f4), v35
    0x298c4: v298c4(0x388c4) = CONST 
    0x298e4: JUMPI v298c4(0x388c4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x392c4]
    =================================
    0xc6: vc6(0x8da5cb5b) = CONST 
    0xcb: vcb = EQ vc6(0x8da5cb5b), v35
    0x2a2c4: v2a2c4(0x392c4) = CONST 
    0x2a2e4: JUMPI v2a2c4(0x392c4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x39cc4]
    =================================
    0xd1: vd1(0x95d89b41) = CONST 
    0xd6: vd6 = EQ vd1(0x95d89b41), v35
    0x2acc4: v2acc4(0x39cc4) = CONST 
    0x2ace4: JUMPI v2acc4(0x39cc4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3a6c4]
    =================================
    0xdc: vdc(0xa6f2ae3a) = CONST 
    0xe1: ve1 = EQ vdc(0xa6f2ae3a), v35
    0x2b6c4: v2b6c4(0x3a6c4) = CONST 
    0x2b6e4: JUMPI v2b6c4(0x3a6c4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x3b0c4]
    =================================
    0xe7: ve7(0xa9059cbb) = CONST 
    0xec: vec = EQ ve7(0xa9059cbb), v35
    0x2c0c4: v2c0c4(0x3b0c4) = CONST 
    0x2c0e4: JUMPI v2c0c4(0x3b0c4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x3bac4]
    =================================
    0xf2: vf2(0xaec205a5) = CONST 
    0xf7: vf7 = EQ vf2(0xaec205a5), v35
    0x2cac4: v2cac4(0x3bac4) = CONST 
    0x2cae4: JUMPI v2cac4(0x3bac4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x3c4c4]
    =================================
    0xfd: vfd(0xb8b3b2f4) = CONST 
    0x102: v102 = EQ vfd(0xb8b3b2f4), v35
    0x2d4c4: v2d4c4(0x3c4c4) = CONST 
    0x2d4e4: JUMPI v2d4c4(0x3c4c4), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x3cec4]
    =================================
    0x108: v108(0xb966f350) = CONST 
    0x10d: v10d = EQ v108(0xb966f350), v35
    0x2dec4: v2dec4(0x3cec4) = CONST 
    0x2dee4: JUMPI v2dec4(0x3cec4), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x3d8c4]
    =================================
    0x113: v113(0xdd62ed3e) = CONST 
    0x118: v118 = EQ v113(0xdd62ed3e), v35
    0x2e8c4: v2e8c4(0x3d8c4) = CONST 
    0x2e8e4: JUMPI v2e8c4(0x3d8c4), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x3e2c4]
    =================================
    0x11e: v11e(0xe4849b32) = CONST 
    0x123: v123 = EQ v11e(0xe4849b32), v35
    0x2f2c4: v2f2c4(0x3e2c4) = CONST 
    0x2f2e4: JUMPI v2f2c4(0x3e2c4), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x306c4, 0x3ecc4]
    =================================
    0x129: v129(0xf2fde38b) = CONST 
    0x12e: v12e = EQ v129(0xf2fde38b), v35
    0x2fcc4: v2fcc4(0x3ecc4) = CONST 
    0x2fce4: JUMPI v2fcc4(0x3ecc4), v12e

    Begin block 0x306c4
    prev=[0x0, 0x128], succ=[]
    =================================
    0x306e4: v306e4(0x133) = CONST 
    0x30704: CALLPRIVATE v306e4(0x133)

    Begin block 0x3ecc4
    prev=[0x128], succ=[]
    =================================
    0x3ece4: v3ece4(0x6f5) = CONST 
    0x3ed04: CALLPRIVATE v3ece4(0x6f5)

    Begin block 0x3e2c4
    prev=[0x11d], succ=[]
    =================================
    0x3e2e4: v3e2e4(0x6b4) = CONST 
    0x3e304: CALLPRIVATE v3e2e4(0x6b4)

    Begin block 0x3d8c4
    prev=[0x112], succ=[]
    =================================
    0x3d8e4: v3d8e4(0x63d) = CONST 
    0x3d904: CALLPRIVATE v3d8e4(0x63d)

    Begin block 0x3cec4
    prev=[0x107], succ=[]
    =================================
    0x3cee4: v3cee4(0x60e) = CONST 
    0x3cf04: CALLPRIVATE v3cee4(0x60e)

    Begin block 0x3c4c4
    prev=[0xfc], succ=[]
    =================================
    0x3c4e4: v3c4e4(0x5df) = CONST 
    0x3c504: CALLPRIVATE v3c4e4(0x5df)

    Begin block 0x3bac4
    prev=[0xf1], succ=[]
    =================================
    0x3bae4: v3bae4(0x5b0) = CONST 
    0x3bb04: CALLPRIVATE v3bae4(0x5b0)

    Begin block 0x3b0c4
    prev=[0xe6], succ=[]
    =================================
    0x3b0e4: v3b0e4(0x54b) = CONST 
    0x3b104: CALLPRIVATE v3b0e4(0x54b)

    Begin block 0x3a6c4
    prev=[0xdb], succ=[]
    =================================
    0x3a6e4: v3a6e4(0x52d) = CONST 
    0x3a704: CALLPRIVATE v3a6e4(0x52d)

    Begin block 0x39cc4
    prev=[0xd0], succ=[]
    =================================
    0x39ce4: v39ce4(0x49d) = CONST 
    0x39d04: CALLPRIVATE v39ce4(0x49d)

    Begin block 0x392c4
    prev=[0xc5], succ=[]
    =================================
    0x392e4: v392e4(0x446) = CONST 
    0x39304: CALLPRIVATE v392e4(0x446)

    Begin block 0x388c4
    prev=[0xba], succ=[]
    =================================
    0x388e4: v388e4(0x401) = CONST 
    0x38904: CALLPRIVATE v388e4(0x401)

    Begin block 0x37ec4
    prev=[0xaf], succ=[]
    =================================
    0x37ee4: v37ee4(0x3d6) = CONST 
    0x37f04: CALLPRIVATE v37ee4(0x3d6)

    Begin block 0x374c4
    prev=[0xa4], succ=[]
    =================================
    0x374e4: v374e4(0x3bf) = CONST 
    0x37504: CALLPRIVATE v374e4(0x3bf)

    Begin block 0x36ac4
    prev=[0x99], succ=[]
    =================================
    0x36ae4: v36ae4(0x368) = CONST 
    0x36b04: CALLPRIVATE v36ae4(0x368)

    Begin block 0x360c4
    prev=[0x8e], succ=[]
    =================================
    0x360e4: v360e4(0x323) = CONST 
    0x36104: CALLPRIVATE v360e4(0x323)

    Begin block 0x356c4
    prev=[0x83], succ=[]
    =================================
    0x356e4: v356e4(0x2f8) = CONST 
    0x35704: CALLPRIVATE v356e4(0x2f8)

    Begin block 0x34cc4
    prev=[0x78], succ=[]
    =================================
    0x34ce4: v34ce4(0x2c9) = CONST 
    0x34d04: CALLPRIVATE v34ce4(0x2c9)

    Begin block 0x342c4
    prev=[0x6d], succ=[]
    =================================
    0x342e4: v342e4(0x298) = CONST 
    0x34304: CALLPRIVATE v342e4(0x298)

    Begin block 0x338c4
    prev=[0x62], succ=[]
    =================================
    0x338e4: v338e4(0x241) = CONST 
    0x33904: CALLPRIVATE v338e4(0x241)

    Begin block 0x32ec4
    prev=[0x57], succ=[]
    =================================
    0x32ee4: v32ee4(0x22a) = CONST 
    0x32f04: CALLPRIVATE v32ee4(0x22a)

    Begin block 0x324c4
    prev=[0x4c], succ=[]
    =================================
    0x324e4: v324e4(0x1ff) = CONST 
    0x32504: CALLPRIVATE v324e4(0x1ff)

    Begin block 0x31ac4
    prev=[0x41], succ=[]
    =================================
    0x31ae4: v31ae4(0x16f) = CONST 
    0x31b04: CALLPRIVATE v31ae4(0x16f)

    Begin block 0x310c4
    prev=[0xd], succ=[]
    =================================
    0x310e4: v310e4(0x138) = CONST 
    0x31104: CALLPRIVATE v310e4(0x138)

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

}

function setPrices(uint256,uint256)() public {
    Begin block 0x138
    prev=[], succ=[0x140, 0x144]
    =================================
    0x139: v139 = CALLVALUE 
    0x13b: v13b = ISZERO v139
    0x13c: v13c(0x144) = CONST 
    0x13f: JUMPI v13c(0x144), v13b

    Begin block 0x140
    prev=[0x138], succ=[]
    =================================
    0x140: v140(0x0) = CONST 
    0x143: REVERT v140(0x0), v140(0x0)

    Begin block 0x144
    prev=[0x138], succ=[0x750]
    =================================
    0x146: v146(0x16d) = CONST 
    0x149: v149(0x4) = CONST 
    0x14c: v14c = CALLDATASIZE 
    0x14d: v14d = SUB v14c, v149(0x4)
    0x14f: v14f = ADD v149(0x4), v14d
    0x153: v153 = CALLDATALOAD v149(0x4)
    0x155: v155(0x20) = CONST 
    0x157: v157(0x24) = ADD v155(0x20), v149(0x4)
    0x15d: v15d = CALLDATALOAD v157(0x24)
    0x15f: v15f(0x20) = CONST 
    0x161: v161(0x44) = ADD v15f(0x20), v157(0x24)
    0x169: v169(0x750) = CONST 
    0x16c: JUMP v169(0x750)

    Begin block 0x750
    prev=[0x144], succ=[0x7a7, 0x7ab]
    =================================
    0x751: v751(0x0) = CONST 
    0x755: v755 = SLOAD v751(0x0)
    0x757: v757(0x100) = CONST 
    0x75a: v75a(0x1) = EXP v757(0x100), v751(0x0)
    0x75c: v75c = DIV v755, v75a(0x1)
    0x75d: v75d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x772: v772 = AND v75d(0xffffffffffffffffffffffffffffffffffffffff), v75c
    0x773: v773(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x788: v788 = AND v773(0xffffffffffffffffffffffffffffffffffffffff), v772
    0x789: v789 = CALLER 
    0x78a: v78a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79f: v79f = AND v78a(0xffffffffffffffffffffffffffffffffffffffff), v789
    0x7a0: v7a0 = EQ v79f, v788
    0x7a1: v7a1 = ISZERO v7a0
    0x7a2: v7a2 = ISZERO v7a1
    0x7a3: v7a3(0x7ab) = CONST 
    0x7a6: JUMPI v7a3(0x7ab), v7a2

    Begin block 0x7a7
    prev=[0x750], succ=[]
    =================================
    0x7a7: v7a7(0x0) = CONST 
    0x7aa: REVERT v7a7(0x0), v7a7(0x0)

    Begin block 0x7ab
    prev=[0x750], succ=[0x16d]
    =================================
    0x7ad: v7ad(0x8) = CONST 
    0x7b1: SSTORE v7ad(0x8), v153
    0x7b4: v7b4(0x9) = CONST 
    0x7b8: SSTORE v7b4(0x9), v15d
    0x7bc: JUMP v146(0x16d)

    Begin block 0x16d
    prev=[0x7ab], succ=[]
    =================================
    0x16e: STOP 

}

function name()() public {
    Begin block 0x16f
    prev=[], succ=[0x177, 0x17b]
    =================================
    0x170: v170 = CALLVALUE 
    0x172: v172 = ISZERO v170
    0x173: v173(0x17b) = CONST 
    0x176: JUMPI v173(0x17b), v172

    Begin block 0x177
    prev=[0x16f], succ=[]
    =================================
    0x177: v177(0x0) = CONST 
    0x17a: REVERT v177(0x0), v177(0x0)

    Begin block 0x17b
    prev=[0x16f], succ=[0x184]
    =================================
    0x17d: v17d(0x184) = CONST 
    0x180: v180(0x7bd) = CONST 
    0x183: v183_0, v183_1 = CALLPRIVATE v180(0x7bd), v17d(0x184)

    Begin block 0x184
    prev=[0x17b], succ=[0x1a9]
    =================================
    0x185: v185(0x40) = CONST 
    0x187: v187 = MLOAD v185(0x40)
    0x18a: v18a(0x20) = CONST 
    0x18c: v18c = ADD v18a(0x20), v187
    0x18f: v18f = SUB v18c, v187
    0x191: MSTORE v187, v18f
    0x195: v195 = MLOAD v183_0
    0x197: MSTORE v18c, v195
    0x198: v198(0x20) = CONST 
    0x19a: v19a = ADD v198(0x20), v18c
    0x19e: v19e = MLOAD v183_0
    0x1a0: v1a0(0x20) = CONST 
    0x1a2: v1a2 = ADD v1a0(0x20), v183_0
    0x1a7: v1a7(0x0) = CONST 
    0x34ee: v34ee(0x1a9) = CONST 
    0x350e: JUMP v34ee(0x1a9)

    Begin block 0x1a9
    prev=[0x184, 0x1b2], succ=[0x1b2, 0x1c4]
    =================================
    0x1a9_0x0: v1a9_0 = PHI v1a7(0x0), v1bd
    0x1ac: v1ac = LT v1a9_0, v19e
    0x1ad: v1ad = ISZERO v1ac
    0x1ae: v1ae(0x1c4) = CONST 
    0x1b1: JUMPI v1ae(0x1c4), v1ad

    Begin block 0x1b2
    prev=[0x1a9], succ=[0x1a9]
    =================================
    0x1b2_0x0: v1b2_0 = PHI v1a7(0x0), v1bd
    0x1b4: v1b4 = ADD v1a2, v1b2_0
    0x1b5: v1b5 = MLOAD v1b4
    0x1b8: v1b8 = ADD v19a, v1b2_0
    0x1b9: MSTORE v1b8, v1b5
    0x1ba: v1ba(0x20) = CONST 
    0x1bd: v1bd = ADD v1b2_0, v1ba(0x20)
    0x1c0: v1c0(0x1a9) = CONST 
    0x1c3: JUMP v1c0(0x1a9)

    Begin block 0x1c4
    prev=[0x1a9], succ=[0x1d8, 0x1f1]
    =================================
    0x1cd: v1cd = ADD v19e, v19a
    0x1cf: v1cf(0x1f) = CONST 
    0x1d1: v1d1 = AND v1cf(0x1f), v19e
    0x1d3: v1d3 = ISZERO v1d1
    0x1d4: v1d4(0x1f1) = CONST 
    0x1d7: JUMPI v1d4(0x1f1), v1d3

    Begin block 0x1d8
    prev=[0x1c4], succ=[0x1f1]
    =================================
    0x1da: v1da = SUB v1cd, v1d1
    0x1dc: v1dc = MLOAD v1da
    0x1dd: v1dd(0x1) = CONST 
    0x1e0: v1e0(0x20) = CONST 
    0x1e2: v1e2 = SUB v1e0(0x20), v1d1
    0x1e3: v1e3(0x100) = CONST 
    0x1e6: v1e6 = EXP v1e3(0x100), v1e2
    0x1e7: v1e7 = SUB v1e6, v1dd(0x1)
    0x1e8: v1e8 = NOT v1e7
    0x1e9: v1e9 = AND v1e8, v1dc
    0x1eb: MSTORE v1da, v1e9
    0x1ec: v1ec(0x20) = CONST 
    0x1ee: v1ee = ADD v1ec(0x20), v1da
    0x3eee: v3eee(0x1f1) = CONST 
    0x3f0e: JUMP v3eee(0x1f1)

    Begin block 0x1f1
    prev=[0x1c4, 0x1d8], succ=[]
    =================================
    0x1f1_0x1: v1f1_1 = PHI v1cd, v1ee
    0x1f7: v1f7(0x40) = CONST 
    0x1f9: v1f9 = MLOAD v1f7(0x40)
    0x1fc: v1fc = SUB v1f1_1, v1f9
    0x1fe: RETURN v1f9, v1fc

}

function 0x17ea(v17eaarg0, v17eaarg1, v17eaarg2) private {
    Begin block 0x17ea
    prev=[], succ=[0x17fd, 0x17fe]
    =================================
    0x17eb: v17eb(0x0) = CONST 
    0x17f0: v17f0 = ADD v17eaarg1, v17eaarg0
    0x17f5: v17f5 = LT v17f0, v17eaarg1
    0x17f6: v17f6 = ISZERO v17f5
    0x17f7: v17f7 = ISZERO v17f6
    0x17f8: v17f8 = ISZERO v17f7
    0x17f9: v17f9(0x17fe) = CONST 
    0x17fc: JUMPI v17f9(0x17fe), v17f8

    Begin block 0x17fd
    prev=[0x17ea], succ=[]
    =================================
    0x17fd: THROW 

    Begin block 0x17fe
    prev=[0x17ea], succ=[]
    =================================
    0x1807: RETURNPRIVATE v17eaarg2, v17f0

}

function 0x1808(v1808arg0, v1808arg1, v1808arg2) private {
    Begin block 0x1808
    prev=[], succ=[0x1815, 0x1816]
    =================================
    0x1809: v1809(0x0) = CONST 
    0x180d: v180d = GT v1808arg0, v1808arg1
    0x180e: v180e = ISZERO v180d
    0x180f: v180f = ISZERO v180e
    0x1810: v1810 = ISZERO v180f
    0x1811: v1811(0x1816) = CONST 
    0x1814: JUMPI v1811(0x1816), v1810

    Begin block 0x1815
    prev=[0x1808], succ=[]
    =================================
    0x1815: THROW 

    Begin block 0x1816
    prev=[0x1808], succ=[]
    =================================
    0x1819: v1819 = SUB v1808arg1, v1808arg0
    0x1820: RETURNPRIVATE v1808arg2, v1819

}

function 0x1a0a(v1a0aarg0, v1a0aarg1, v1a0aarg2) private {
    Begin block 0x1a0a
    prev=[], succ=[0x1a17, 0x1a1f]
    =================================
    0x1a0b: v1a0b(0x0) = CONST 
    0x1a0e: v1a0e(0x0) = CONST 
    0x1a11: v1a11 = EQ v1a0aarg1, v1a0e(0x0)
    0x1a12: v1a12 = ISZERO v1a11
    0x1a13: v1a13(0x1a1f) = CONST 
    0x1a16: JUMPI v1a13(0x1a1f), v1a12

    Begin block 0x1a17
    prev=[0x1a0a], succ=[0x10ad8]
    =================================
    0x1a17: v1a17(0x0) = CONST 
    0x1a1b: v1a1b(0x10ad8) = CONST 
    0x1a1e: JUMP v1a1b(0x10ad8)

    Begin block 0x10ad8
    prev=[0x1a17], succ=[]
    =================================
    0x10ade: RETURNPRIVATE v1a0aarg2, v1a17(0x0)

    Begin block 0x1a1f
    prev=[0x1a0a], succ=[0x1a2f, 0x1a30]
    =================================
    0x1a22: v1a22 = MUL v1a0aarg1, v1a0aarg0
    0x1a29: v1a29 = ISZERO v1a0aarg1
    0x1a2a: v1a2a = ISZERO v1a29
    0x1a2b: v1a2b(0x1a30) = CONST 
    0x1a2e: JUMPI v1a2b(0x1a30), v1a2a

    Begin block 0x1a2f
    prev=[0x1a1f], succ=[]
    =================================
    0x1a2f: THROW 

    Begin block 0x1a30
    prev=[0x1a1f], succ=[0x1a39, 0x1a3a]
    =================================
    0x1a31: v1a31 = DIV v1a22, v1a0aarg1
    0x1a32: v1a32 = EQ v1a31, v1a0aarg0
    0x1a33: v1a33 = ISZERO v1a32
    0x1a34: v1a34 = ISZERO v1a33
    0x1a35: v1a35(0x1a3a) = CONST 
    0x1a38: JUMPI v1a35(0x1a3a), v1a34

    Begin block 0x1a39
    prev=[0x1a30], succ=[]
    =================================
    0x1a39: THROW 

    Begin block 0x1a3a
    prev=[0x1a30], succ=[0x10afe]
    =================================
    0x84ee: v84ee(0x10afe) = CONST 
    0x850e: JUMP v84ee(0x10afe)

    Begin block 0x10afe
    prev=[0x1a3a], succ=[]
    =================================
    0x10b04: RETURNPRIVATE v1a0aarg2, v1a22

}

function totalSupply()() public {
    Begin block 0x1ff
    prev=[], succ=[0x207, 0x20b]
    =================================
    0x200: v200 = CALLVALUE 
    0x202: v202 = ISZERO v200
    0x203: v203(0x20b) = CONST 
    0x206: JUMPI v203(0x20b), v202

    Begin block 0x207
    prev=[0x1ff], succ=[]
    =================================
    0x207: v207(0x0) = CONST 
    0x20a: REVERT v207(0x0), v207(0x0)

    Begin block 0x20b
    prev=[0x1ff], succ=[0x85b]
    =================================
    0x20d: v20d(0x214) = CONST 
    0x210: v210(0x85b) = CONST 
    0x213: JUMP v210(0x85b)

    Begin block 0x85b
    prev=[0x20b], succ=[0x214]
    =================================
    0x85c: v85c(0x0) = CONST 
    0x85e: v85e(0x1) = CONST 
    0x860: v860 = SLOAD v85e(0x1)
    0x864: JUMP v20d(0x214)

    Begin block 0x214
    prev=[0x85b], succ=[]
    =================================
    0x215: v215(0x40) = CONST 
    0x217: v217 = MLOAD v215(0x40)
    0x21b: MSTORE v217, v860
    0x21c: v21c(0x20) = CONST 
    0x21e: v21e = ADD v21c(0x20), v217
    0x222: v222(0x40) = CONST 
    0x224: v224 = MLOAD v222(0x40)
    0x227: v227 = SUB v21e, v224
    0x229: RETURN v224, v227

}

function launchContract()() public {
    Begin block 0x22a
    prev=[], succ=[0x232, 0x236]
    =================================
    0x22b: v22b = CALLVALUE 
    0x22d: v22d = ISZERO v22b
    0x22e: v22e(0x236) = CONST 
    0x231: JUMPI v22e(0x236), v22d

    Begin block 0x232
    prev=[0x22a], succ=[]
    =================================
    0x232: v232(0x0) = CONST 
    0x235: REVERT v232(0x0), v232(0x0)

    Begin block 0x236
    prev=[0x22a], succ=[0x865]
    =================================
    0x238: v238(0x23f) = CONST 
    0x23b: v23b(0x865) = CONST 
    0x23e: JUMP v23b(0x865)

    Begin block 0x865
    prev=[0x236], succ=[0x8bc, 0x8c0]
    =================================
    0x866: v866(0x0) = CONST 
    0x86a: v86a = SLOAD v866(0x0)
    0x86c: v86c(0x100) = CONST 
    0x86f: v86f(0x1) = EXP v86c(0x100), v866(0x0)
    0x871: v871 = DIV v86a, v86f(0x1)
    0x872: v872(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x887: v887 = AND v872(0xffffffffffffffffffffffffffffffffffffffff), v871
    0x888: v888(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89d: v89d = AND v888(0xffffffffffffffffffffffffffffffffffffffff), v887
    0x89e: v89e = CALLER 
    0x89f: v89f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b4: v8b4 = AND v89f(0xffffffffffffffffffffffffffffffffffffffff), v89e
    0x8b5: v8b5 = EQ v8b4, v89d
    0x8b6: v8b6 = ISZERO v8b5
    0x8b7: v8b7 = ISZERO v8b6
    0x8b8: v8b8(0x8c0) = CONST 
    0x8bb: JUMPI v8b8(0x8c0), v8b7

    Begin block 0x8bc
    prev=[0x865], succ=[]
    =================================
    0x8bc: v8bc(0x0) = CONST 
    0x8bf: REVERT v8bc(0x0), v8bc(0x0)

    Begin block 0x8c0
    prev=[0x865], succ=[0x8d8, 0x8dc]
    =================================
    0x8c1: v8c1(0x5) = CONST 
    0x8c3: v8c3(0x2) = CONST 
    0x8c6: v8c6 = SLOAD v8c1(0x5)
    0x8c8: v8c8(0x100) = CONST 
    0x8cb: v8cb(0x10000) = EXP v8c8(0x100), v8c3(0x2)
    0x8cd: v8cd = DIV v8c6, v8cb(0x10000)
    0x8ce: v8ce(0xff) = CONST 
    0x8d0: v8d0 = AND v8ce(0xff), v8cd
    0x8d1: v8d1 = ISZERO v8d0
    0x8d2: v8d2 = ISZERO v8d1
    0x8d3: v8d3 = ISZERO v8d2
    0x8d4: v8d4(0x8dc) = CONST 
    0x8d7: JUMPI v8d4(0x8dc), v8d3

    Begin block 0x8d8
    prev=[0x8c0], succ=[]
    =================================
    0x8d8: v8d8(0x0) = CONST 
    0x8db: REVERT v8d8(0x0), v8d8(0x0)

    Begin block 0x8dc
    prev=[0x8c0], succ=[0x23f]
    =================================
    0x8dd: v8dd(0x0) = CONST 
    0x8df: v8df(0x5) = CONST 
    0x8e1: v8e1(0x0) = CONST 
    0x8e3: v8e3(0x100) = CONST 
    0x8e6: v8e6(0x1) = EXP v8e3(0x100), v8e1(0x0)
    0x8e8: v8e8 = SLOAD v8df(0x5)
    0x8ea: v8ea(0xff) = CONST 
    0x8ec: v8ec(0xff) = MUL v8ea(0xff), v8e6(0x1)
    0x8ed: v8ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8ec(0xff)
    0x8ee: v8ee = AND v8ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8e8
    0x8f1: v8f1(0x1) = ISZERO v8dd(0x0)
    0x8f2: v8f2(0x0) = ISZERO v8f1(0x1)
    0x8f3: v8f3(0x0) = MUL v8f2(0x0), v8e6(0x1)
    0x8f4: v8f4 = OR v8f3(0x0), v8ee
    0x8f6: SSTORE v8df(0x5), v8f4
    0x8f8: v8f8(0x1) = CONST 
    0x8fa: v8fa(0x5) = CONST 
    0x8fc: v8fc(0x1) = CONST 
    0x8fe: v8fe(0x100) = CONST 
    0x901: v901(0x100) = EXP v8fe(0x100), v8fc(0x1)
    0x903: v903 = SLOAD v8fa(0x5)
    0x905: v905(0xff) = CONST 
    0x907: v907(0xff00) = MUL v905(0xff), v901(0x100)
    0x908: v908(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v907(0xff00)
    0x909: v909 = AND v908(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v903
    0x90c: v90c(0x0) = ISZERO v8f8(0x1)
    0x90d: v90d(0x1) = ISZERO v90c(0x0)
    0x90e: v90e(0x100) = MUL v90d(0x1), v901(0x100)
    0x90f: v90f = OR v90e(0x100), v909
    0x911: SSTORE v8fa(0x5), v90f
    0x913: v913(0x1) = CONST 
    0x915: v915(0x5) = CONST 
    0x917: v917(0x2) = CONST 
    0x919: v919(0x100) = CONST 
    0x91c: v91c(0x10000) = EXP v919(0x100), v917(0x2)
    0x91e: v91e = SLOAD v915(0x5)
    0x920: v920(0xff) = CONST 
    0x922: v922(0xff0000) = MUL v920(0xff), v91c(0x10000)
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff) = NOT v922(0xff0000)
    0x924: v924 = AND v923(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff), v91e
    0x927: v927(0x0) = ISZERO v913(0x1)
    0x928: v928(0x1) = ISZERO v927(0x0)
    0x929: v929(0x10000) = MUL v928(0x1), v91c(0x10000)
    0x92a: v92a = OR v929(0x10000), v924
    0x92c: SSTORE v915(0x5), v92a
    0x92e: v92e = CALLER 
    0x92f: v92f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x944: v944 = AND v92f(0xffffffffffffffffffffffffffffffffffffffff), v92e
    0x945: v945(0xb733e6a60f8bbfac7c0e4ef184f7abd0dca1f382614bc01852c369aab3801252) = CONST 
    0x966: v966(0x1) = CONST 
    0x968: v968(0x40) = CONST 
    0x96a: v96a = MLOAD v968(0x40)
    0x96d: v96d(0x0) = ISZERO v966(0x1)
    0x96e: v96e(0x1) = ISZERO v96d(0x0)
    0x96f: v96f(0x0) = ISZERO v96e(0x1)
    0x970: v970(0x1) = ISZERO v96f(0x0)
    0x972: MSTORE v96a, v970(0x1)
    0x973: v973(0x20) = CONST 
    0x975: v975 = ADD v973(0x20), v96a
    0x979: v979(0x40) = CONST 
    0x97b: v97b = MLOAD v979(0x40)
    0x97e: v97e = SUB v975, v97b
    0x980: LOG2 v97b, v97e, v945(0xb733e6a60f8bbfac7c0e4ef184f7abd0dca1f382614bc01852c369aab3801252), v944
    0x981: JUMP v238(0x23f)

    Begin block 0x23f
    prev=[0x8dc], succ=[]
    =================================
    0x240: STOP 

}

function balances(address)() public {
    Begin block 0x241
    prev=[], succ=[0x249, 0x24d]
    =================================
    0x242: v242 = CALLVALUE 
    0x244: v244 = ISZERO v242
    0x245: v245(0x24d) = CONST 
    0x248: JUMPI v245(0x24d), v244

    Begin block 0x249
    prev=[0x241], succ=[]
    =================================
    0x249: v249(0x0) = CONST 
    0x24c: REVERT v249(0x0), v249(0x0)

    Begin block 0x24d
    prev=[0x241], succ=[0x982]
    =================================
    0x24f: v24f(0x282) = CONST 
    0x252: v252(0x4) = CONST 
    0x255: v255 = CALLDATASIZE 
    0x256: v256 = SUB v255, v252(0x4)
    0x258: v258 = ADD v252(0x4), v256
    0x25c: v25c = CALLDATALOAD v252(0x4)
    0x25d: v25d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x272: v272 = AND v25d(0xffffffffffffffffffffffffffffffffffffffff), v25c
    0x274: v274(0x20) = CONST 
    0x276: v276(0x24) = ADD v274(0x20), v252(0x4)
    0x27e: v27e(0x982) = CONST 
    0x281: JUMP v27e(0x982)

    Begin block 0x982
    prev=[0x24d], succ=[0x282]
    =================================
    0x983: v983(0x7) = CONST 
    0x985: v985(0x20) = CONST 
    0x987: MSTORE v985(0x20), v983(0x7)
    0x989: v989(0x0) = CONST 
    0x98b: MSTORE v989(0x0), v272
    0x98c: v98c(0x40) = CONST 
    0x98e: v98e(0x0) = CONST 
    0x990: v990 = SHA3 v98e(0x0), v98c(0x40)
    0x991: v991(0x0) = CONST 
    0x997: v997 = SLOAD v990
    0x999: JUMP v24f(0x282)

    Begin block 0x282
    prev=[0x982], succ=[]
    =================================
    0x283: v283(0x40) = CONST 
    0x285: v285 = MLOAD v283(0x40)
    0x289: MSTORE v285, v997
    0x28a: v28a(0x20) = CONST 
    0x28c: v28c = ADD v28a(0x20), v285
    0x290: v290(0x40) = CONST 
    0x292: v292 = MLOAD v290(0x40)
    0x295: v295 = SUB v28c, v292
    0x297: RETURN v292, v295

}

function decimals()() public {
    Begin block 0x298
    prev=[], succ=[0x2a0, 0x2a4]
    =================================
    0x299: v299 = CALLVALUE 
    0x29b: v29b = ISZERO v299
    0x29c: v29c(0x2a4) = CONST 
    0x29f: JUMPI v29c(0x2a4), v29b

    Begin block 0x2a0
    prev=[0x298], succ=[]
    =================================
    0x2a0: v2a0(0x0) = CONST 
    0x2a3: REVERT v2a0(0x0), v2a0(0x0)

    Begin block 0x2a4
    prev=[0x298], succ=[0x99a]
    =================================
    0x2a6: v2a6(0x2ad) = CONST 
    0x2a9: v2a9(0x99a) = CONST 
    0x2ac: JUMP v2a9(0x99a)

    Begin block 0x99a
    prev=[0x2a4], succ=[0x2ad]
    =================================
    0x99b: v99b(0x2) = CONST 
    0x99d: v99d(0x0) = CONST 
    0x9a0: v9a0 = SLOAD v99b(0x2)
    0x9a2: v9a2(0x100) = CONST 
    0x9a5: v9a5(0x1) = EXP v9a2(0x100), v99d(0x0)
    0x9a7: v9a7 = DIV v9a0, v9a5(0x1)
    0x9a8: v9a8(0xff) = CONST 
    0x9aa: v9aa = AND v9a8(0xff), v9a7
    0x9ac: JUMP v2a6(0x2ad)

    Begin block 0x2ad
    prev=[0x99a], succ=[]
    =================================
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b3: v2b3(0xff) = CONST 
    0x2b5: v2b5 = AND v2b3(0xff), v9aa
    0x2b6: v2b6(0xff) = CONST 
    0x2b8: v2b8 = AND v2b6(0xff), v2b5
    0x2ba: MSTORE v2b0, v2b8
    0x2bb: v2bb(0x20) = CONST 
    0x2bd: v2bd = ADD v2bb(0x20), v2b0
    0x2c1: v2c1(0x40) = CONST 
    0x2c3: v2c3 = MLOAD v2c1(0x40)
    0x2c6: v2c6 = SUB v2bd, v2c3
    0x2c8: RETURN v2c3, v2c6

}

function stakingStatus()() public {
    Begin block 0x2c9
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2ca: v2ca = CALLVALUE 
    0x2cc: v2cc = ISZERO v2ca
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2c9], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2c9], succ=[0x9ad]
    =================================
    0x2d7: v2d7(0x2de) = CONST 
    0x2da: v2da(0x9ad) = CONST 
    0x2dd: JUMP v2da(0x9ad)

    Begin block 0x9ad
    prev=[0x2d5], succ=[0x2de]
    =================================
    0x9ae: v9ae(0x5) = CONST 
    0x9b0: v9b0(0x3) = CONST 
    0x9b3: v9b3 = SLOAD v9ae(0x5)
    0x9b5: v9b5(0x100) = CONST 
    0x9b8: v9b8(0x1000000) = EXP v9b5(0x100), v9b0(0x3)
    0x9ba: v9ba = DIV v9b3, v9b8(0x1000000)
    0x9bb: v9bb(0xff) = CONST 
    0x9bd: v9bd = AND v9bb(0xff), v9ba
    0x9bf: JUMP v2d7(0x2de)

    Begin block 0x2de
    prev=[0x9ad], succ=[]
    =================================
    0x2df: v2df(0x40) = CONST 
    0x2e1: v2e1 = MLOAD v2df(0x40)
    0x2e4: v2e4 = ISZERO v9bd
    0x2e5: v2e5 = ISZERO v2e4
    0x2e6: v2e6 = ISZERO v2e5
    0x2e7: v2e7 = ISZERO v2e6
    0x2e9: MSTORE v2e1, v2e7
    0x2ea: v2ea(0x20) = CONST 
    0x2ec: v2ec = ADD v2ea(0x20), v2e1
    0x2f0: v2f0(0x40) = CONST 
    0x2f2: v2f2 = MLOAD v2f0(0x40)
    0x2f5: v2f5 = SUB v2ec, v2f2
    0x2f7: RETURN v2f2, v2f5

}

function sellPrice()() public {
    Begin block 0x2f8
    prev=[], succ=[0x300, 0x304]
    =================================
    0x2f9: v2f9 = CALLVALUE 
    0x2fb: v2fb = ISZERO v2f9
    0x2fc: v2fc(0x304) = CONST 
    0x2ff: JUMPI v2fc(0x304), v2fb

    Begin block 0x300
    prev=[0x2f8], succ=[]
    =================================
    0x300: v300(0x0) = CONST 
    0x303: REVERT v300(0x0), v300(0x0)

    Begin block 0x304
    prev=[0x2f8], succ=[0x9c0]
    =================================
    0x306: v306(0x30d) = CONST 
    0x309: v309(0x9c0) = CONST 
    0x30c: JUMP v309(0x9c0)

    Begin block 0x9c0
    prev=[0x304], succ=[0x30d]
    =================================
    0x9c1: v9c1(0x8) = CONST 
    0x9c3: v9c3 = SLOAD v9c1(0x8)
    0x9c5: JUMP v306(0x30d)

    Begin block 0x30d
    prev=[0x9c0], succ=[]
    =================================
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x314: MSTORE v310, v9c3
    0x315: v315(0x20) = CONST 
    0x317: v317 = ADD v315(0x20), v310
    0x31b: v31b(0x40) = CONST 
    0x31d: v31d = MLOAD v31b(0x40)
    0x320: v320 = SUB v317, v31d
    0x322: RETURN v31d, v320

}

function tokenFactory(uint256)() public {
    Begin block 0x323
    prev=[], succ=[0x32b, 0x32f]
    =================================
    0x324: v324 = CALLVALUE 
    0x326: v326 = ISZERO v324
    0x327: v327(0x32f) = CONST 
    0x32a: JUMPI v327(0x32f), v326

    Begin block 0x32b
    prev=[0x323], succ=[]
    =================================
    0x32b: v32b(0x0) = CONST 
    0x32e: REVERT v32b(0x0), v32b(0x0)

    Begin block 0x32f
    prev=[0x323], succ=[0x9c6]
    =================================
    0x331: v331(0x34e) = CONST 
    0x334: v334(0x4) = CONST 
    0x337: v337 = CALLDATASIZE 
    0x338: v338 = SUB v337, v334(0x4)
    0x33a: v33a = ADD v334(0x4), v338
    0x33e: v33e = CALLDATALOAD v334(0x4)
    0x340: v340(0x20) = CONST 
    0x342: v342(0x24) = ADD v340(0x20), v334(0x4)
    0x34a: v34a(0x9c6) = CONST 
    0x34d: JUMP v34a(0x9c6)

    Begin block 0x9c6
    prev=[0x32f], succ=[0xa1f, 0xa23]
    =================================
    0x9c7: v9c7(0x0) = CONST 
    0x9ca: v9ca(0x0) = CONST 
    0x9cd: v9cd = SLOAD v9c7(0x0)
    0x9cf: v9cf(0x100) = CONST 
    0x9d2: v9d2(0x1) = EXP v9cf(0x100), v9ca(0x0)
    0x9d4: v9d4 = DIV v9cd, v9d2(0x1)
    0x9d5: v9d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ea: v9ea = AND v9d5(0xffffffffffffffffffffffffffffffffffffffff), v9d4
    0x9eb: v9eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa00: va00 = AND v9eb(0xffffffffffffffffffffffffffffffffffffffff), v9ea
    0xa01: va01 = CALLER 
    0xa02: va02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa17: va17 = AND va02(0xffffffffffffffffffffffffffffffffffffffff), va01
    0xa18: va18 = EQ va17, va00
    0xa19: va19 = ISZERO va18
    0xa1a: va1a = ISZERO va19
    0xa1b: va1b(0xa23) = CONST 
    0xa1e: JUMPI va1b(0xa23), va1a

    Begin block 0xa1f
    prev=[0x9c6], succ=[]
    =================================
    0xa1f: va1f(0x0) = CONST 
    0xa22: REVERT va1f(0x0), va1f(0x0)

    Begin block 0xa23
    prev=[0x9c6], succ=[0x176e]
    =================================
    0xa24: va24(0xa2c) = CONST 
    0xa28: va28(0x176e) = CONST 
    0xa2b: JUMP va28(0x176e)

    Begin block 0x176e
    prev=[0xa23], succ=[0x1787, 0x178b]
    =================================
    0x176f: v176f(0x0) = CONST 
    0x1771: v1771(0x5) = CONST 
    0x1773: v1773(0x1) = CONST 
    0x1776: v1776 = SLOAD v1771(0x5)
    0x1778: v1778(0x100) = CONST 
    0x177b: v177b(0x100) = EXP v1778(0x100), v1773(0x1)
    0x177d: v177d = DIV v1776, v177b(0x100)
    0x177e: v177e(0xff) = CONST 
    0x1780: v1780 = AND v177e(0xff), v177d
    0x1781: v1781 = ISZERO v1780
    0x1782: v1782 = ISZERO v1781
    0x1783: v1783(0x178b) = CONST 
    0x1786: JUMPI v1783(0x178b), v1782

    Begin block 0x1787
    prev=[0x176e], succ=[]
    =================================
    0x1787: v1787(0x0) = CONST 
    0x178a: REVERT v1787(0x0), v1787(0x0)

    Begin block 0x178b
    prev=[0x176e], succ=[0x1796, 0x179a]
    =================================
    0x178c: v178c(0x0) = CONST 
    0x178f: v178f = GT v33e, v178c(0x0)
    0x1790: v1790 = ISZERO v178f
    0x1791: v1791 = ISZERO v1790
    0x1792: v1792(0x179a) = CONST 
    0x1795: JUMPI v1792(0x179a), v1791

    Begin block 0x1796
    prev=[0x178b], succ=[]
    =================================
    0x1796: v1796(0x0) = CONST 
    0x1799: REVERT v1796(0x0), v1796(0x0)

    Begin block 0x179a
    prev=[0x178b], succ=[0x17b1]
    =================================
    0x179b: v179b(0x0) = CONST 
    0x179d: v179d(0x17b1) = CONST 
    0x17a1: v17a1(0x1) = CONST 
    0x17a3: v17a3 = SLOAD v17a1(0x1)
    0x17a4: v17a4(0x17ea) = CONST 
    0x17aa: v17aa(0xffffffff) = CONST 
    0x17af: v17af(0x17ea) = AND v17aa(0xffffffff), v17a4(0x17ea)
    0x17b0: v17b0_0 = CALLPRIVATE v17af(0x17ea), v33e, v17a3, v179d(0x17b1)

    Begin block 0x17b1
    prev=[0x179a], succ=[0x17b9, 0x17bd]
    =================================
    0x17b2: v17b2 = GT v17b0_0, v179b(0x0)
    0x17b3: v17b3 = ISZERO v17b2
    0x17b4: v17b4 = ISZERO v17b3
    0x17b5: v17b5(0x17bd) = CONST 
    0x17b8: JUMPI v17b5(0x17bd), v17b4

    Begin block 0x17b9
    prev=[0x17b1], succ=[]
    =================================
    0x17b9: v17b9(0x0) = CONST 
    0x17bc: REVERT v17b9(0x0), v17b9(0x0)

    Begin block 0x17bd
    prev=[0x17b1], succ=[0x17d5]
    =================================
    0x17be: v17be(0x1) = CONST 
    0x17c0: v17c0 = SLOAD v17be(0x1)
    0x17c1: v17c1(0x17d5) = CONST 
    0x17c5: v17c5(0x1) = CONST 
    0x17c7: v17c7 = SLOAD v17c5(0x1)
    0x17c8: v17c8(0x17ea) = CONST 
    0x17ce: v17ce(0xffffffff) = CONST 
    0x17d3: v17d3(0x17ea) = AND v17ce(0xffffffff), v17c8(0x17ea)
    0x17d4: v17d4_0 = CALLPRIVATE v17d3(0x17ea), v33e, v17c7, v17c1(0x17d5)

    Begin block 0x17d5
    prev=[0x17bd], succ=[0x17dd, 0x17e1]
    =================================
    0x17d6: v17d6 = GT v17d4_0, v17c0
    0x17d7: v17d7 = ISZERO v17d6
    0x17d8: v17d8 = ISZERO v17d7
    0x17d9: v17d9(0x17e1) = CONST 
    0x17dc: JUMPI v17d9(0x17e1), v17d8

    Begin block 0x17dd
    prev=[0x17d5], succ=[]
    =================================
    0x17dd: v17dd(0x0) = CONST 
    0x17e0: REVERT v17dd(0x0), v17dd(0x0)

    Begin block 0x17e1
    prev=[0x17d5], succ=[0xa2c]
    =================================
    0x17e2: v17e2(0x1) = CONST 
    0x17e9: JUMP va24(0xa2c)

    Begin block 0xa2c
    prev=[0x17e1], succ=[0xa33, 0xa37]
    =================================
    0xa2d: va2d = ISZERO v17e2(0x1)
    0xa2e: va2e = ISZERO va2d
    0xa2f: va2f(0xa37) = CONST 
    0xa32: JUMPI va2f(0xa37), va2e

    Begin block 0xa33
    prev=[0xa2c], succ=[]
    =================================
    0xa33: va33(0x0) = CONST 
    0xa36: REVERT va33(0x0), va33(0x0)

    Begin block 0xa37
    prev=[0xa2c], succ=[0xa4c]
    =================================
    0xa38: va38(0xa4c) = CONST 
    0xa3c: va3c(0x1) = CONST 
    0xa3e: va3e = SLOAD va3c(0x1)
    0xa3f: va3f(0x17ea) = CONST 
    0xa45: va45(0xffffffff) = CONST 
    0xa4a: va4a(0x17ea) = AND va45(0xffffffff), va3f(0x17ea)
    0xa4b: va4b_0 = CALLPRIVATE va4a(0x17ea), v33e, va3e, va38(0xa4c)

    Begin block 0xa4c
    prev=[0xa37], succ=[0xaa4]
    =================================
    0xa4d: va4d(0x1) = CONST 
    0xa51: SSTORE va4d(0x1), va4b_0
    0xa53: va53(0xaa4) = CONST 
    0xa57: va57(0x7) = CONST 
    0xa59: va59(0x0) = CONST 
    0xa5b: va5b = CALLER 
    0xa5c: va5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa71: va71 = AND va5c(0xffffffffffffffffffffffffffffffffffffffff), va5b
    0xa72: va72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa87: va87 = AND va72(0xffffffffffffffffffffffffffffffffffffffff), va71
    0xa89: MSTORE va59(0x0), va87
    0xa8a: va8a(0x20) = CONST 
    0xa8c: va8c(0x20) = ADD va8a(0x20), va59(0x0)
    0xa8f: MSTORE va8c(0x20), va57(0x7)
    0xa90: va90(0x20) = CONST 
    0xa92: va92(0x40) = ADD va90(0x20), va8c(0x20)
    0xa93: va93(0x0) = CONST 
    0xa95: va95 = SHA3 va93(0x0), va92(0x40)
    0xa96: va96 = SLOAD va95
    0xa97: va97(0x17ea) = CONST 
    0xa9d: va9d(0xffffffff) = CONST 
    0xaa2: vaa2(0x17ea) = AND va9d(0xffffffff), va97(0x17ea)
    0xaa3: vaa3_0 = CALLPRIVATE vaa2(0x17ea), v33e, va96, va53(0xaa4)

    Begin block 0xaa4
    prev=[0xa4c], succ=[0x34e]
    =================================
    0xaa5: vaa5(0x7) = CONST 
    0xaa7: vaa7(0x0) = CONST 
    0xaa9: vaa9 = CALLER 
    0xaaa: vaaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabf: vabf = AND vaaa(0xffffffffffffffffffffffffffffffffffffffff), vaa9
    0xac0: vac0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad5: vad5 = AND vac0(0xffffffffffffffffffffffffffffffffffffffff), vabf
    0xad7: MSTORE vaa7(0x0), vad5
    0xad8: vad8(0x20) = CONST 
    0xada: vada(0x20) = ADD vad8(0x20), vaa7(0x0)
    0xadd: MSTORE vada(0x20), vaa5(0x7)
    0xade: vade(0x20) = CONST 
    0xae0: vae0(0x40) = ADD vade(0x20), vada(0x20)
    0xae1: vae1(0x0) = CONST 
    0xae3: vae3 = SHA3 vae1(0x0), vae0(0x40)
    0xae6: SSTORE vae3, vaa3_0
    0xae8: vae8 = CALLER 
    0xae9: vae9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafe: vafe = AND vae9(0xffffffffffffffffffffffffffffffffffffffff), vae8
    0xaff: vaff(0x0) = CONST 
    0xb01: vb01(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb23: vb23(0x40) = CONST 
    0xb25: vb25 = MLOAD vb23(0x40)
    0xb29: MSTORE vb25, v33e
    0xb2a: vb2a(0x20) = CONST 
    0xb2c: vb2c = ADD vb2a(0x20), vb25
    0xb30: vb30(0x40) = CONST 
    0xb32: vb32 = MLOAD vb30(0x40)
    0xb35: vb35 = SUB vb2c, vb32
    0xb37: LOG3 vb32, vb35, vb01(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vaff(0x0), vafe
    0xb38: vb38(0x1) = CONST 
    0xb3f: JUMP v331(0x34e)

    Begin block 0x34e
    prev=[0xaa4], succ=[]
    =================================
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = ISZERO vb38(0x1)
    0x355: v355 = ISZERO v354
    0x356: v356 = ISZERO v355
    0x357: v357 = ISZERO v356
    0x359: MSTORE v351, v357
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c = ADD v35a(0x20), v351
    0x360: v360(0x40) = CONST 
    0x362: v362 = MLOAD v360(0x40)
    0x365: v365 = SUB v35c, v362
    0x367: RETURN v362, v365

}

function balanceOf(address)() public {
    Begin block 0x368
    prev=[], succ=[0x370, 0x374]
    =================================
    0x369: v369 = CALLVALUE 
    0x36b: v36b = ISZERO v369
    0x36c: v36c(0x374) = CONST 
    0x36f: JUMPI v36c(0x374), v36b

    Begin block 0x370
    prev=[0x368], succ=[]
    =================================
    0x370: v370(0x0) = CONST 
    0x373: REVERT v370(0x0), v370(0x0)

    Begin block 0x374
    prev=[0x368], succ=[0xb40]
    =================================
    0x376: v376(0x3a9) = CONST 
    0x379: v379(0x4) = CONST 
    0x37c: v37c = CALLDATASIZE 
    0x37d: v37d = SUB v37c, v379(0x4)
    0x37f: v37f = ADD v379(0x4), v37d
    0x383: v383 = CALLDATALOAD v379(0x4)
    0x384: v384(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x399: v399 = AND v384(0xffffffffffffffffffffffffffffffffffffffff), v383
    0x39b: v39b(0x20) = CONST 
    0x39d: v39d(0x24) = ADD v39b(0x20), v379(0x4)
    0x3a5: v3a5(0xb40) = CONST 
    0x3a8: JUMP v3a5(0xb40)

    Begin block 0xb40
    prev=[0x374], succ=[0x3a9]
    =================================
    0xb41: vb41(0x0) = CONST 
    0xb43: vb43(0x7) = CONST 
    0xb45: vb45(0x0) = CONST 
    0xb48: vb48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5d: vb5d = AND vb48(0xffffffffffffffffffffffffffffffffffffffff), v399
    0xb5e: vb5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb73: vb73 = AND vb5e(0xffffffffffffffffffffffffffffffffffffffff), vb5d
    0xb75: MSTORE vb45(0x0), vb73
    0xb76: vb76(0x20) = CONST 
    0xb78: vb78(0x20) = ADD vb76(0x20), vb45(0x0)
    0xb7b: MSTORE vb78(0x20), vb43(0x7)
    0xb7c: vb7c(0x20) = CONST 
    0xb7e: vb7e(0x40) = ADD vb7c(0x20), vb78(0x20)
    0xb7f: vb7f(0x0) = CONST 
    0xb81: vb81 = SHA3 vb7f(0x0), vb7e(0x40)
    0xb82: vb82 = SLOAD vb81
    0xb88: JUMP v376(0x3a9)

    Begin block 0x3a9
    prev=[0xb40], succ=[]
    =================================
    0x3aa: v3aa(0x40) = CONST 
    0x3ac: v3ac = MLOAD v3aa(0x40)
    0x3b0: MSTORE v3ac, vb82
    0x3b1: v3b1(0x20) = CONST 
    0x3b3: v3b3 = ADD v3b1(0x20), v3ac
    0x3b7: v3b7(0x40) = CONST 
    0x3b9: v3b9 = MLOAD v3b7(0x40)
    0x3bc: v3bc = SUB v3b3, v3b9
    0x3be: RETURN v3b9, v3bc

}

function withdrawAll()() public {
    Begin block 0x3bf
    prev=[], succ=[0x3c7, 0x3cb]
    =================================
    0x3c0: v3c0 = CALLVALUE 
    0x3c2: v3c2 = ISZERO v3c0
    0x3c3: v3c3(0x3cb) = CONST 
    0x3c6: JUMPI v3c3(0x3cb), v3c2

    Begin block 0x3c7
    prev=[0x3bf], succ=[]
    =================================
    0x3c7: v3c7(0x0) = CONST 
    0x3ca: REVERT v3c7(0x0), v3c7(0x0)

    Begin block 0x3cb
    prev=[0x3bf], succ=[0x3d4]
    =================================
    0x3cd: v3cd(0x3d4) = CONST 
    0x3d0: v3d0(0xb89) = CONST 
    0x3d3: CALLPRIVATE v3d0(0xb89), v3cd(0x3d4)

    Begin block 0x3d4
    prev=[0x3cb], succ=[]
    =================================
    0x3d5: STOP 

}

function buyPrice()() public {
    Begin block 0x3d6
    prev=[], succ=[0x3de, 0x3e2]
    =================================
    0x3d7: v3d7 = CALLVALUE 
    0x3d9: v3d9 = ISZERO v3d7
    0x3da: v3da(0x3e2) = CONST 
    0x3dd: JUMPI v3da(0x3e2), v3d9

    Begin block 0x3de
    prev=[0x3d6], succ=[]
    =================================
    0x3de: v3de(0x0) = CONST 
    0x3e1: REVERT v3de(0x0), v3de(0x0)

    Begin block 0x3e2
    prev=[0x3d6], succ=[0xc6b]
    =================================
    0x3e4: v3e4(0x3eb) = CONST 
    0x3e7: v3e7(0xc6b) = CONST 
    0x3ea: JUMP v3e7(0xc6b)

    Begin block 0xc6b
    prev=[0x3e2], succ=[0x3eb]
    =================================
    0xc6c: vc6c(0x9) = CONST 
    0xc6e: vc6e = SLOAD vc6c(0x9)
    0xc70: JUMP v3e4(0x3eb)

    Begin block 0x3eb
    prev=[0xc6b], succ=[]
    =================================
    0x3ec: v3ec(0x40) = CONST 
    0x3ee: v3ee = MLOAD v3ec(0x40)
    0x3f2: MSTORE v3ee, vc6e
    0x3f3: v3f3(0x20) = CONST 
    0x3f5: v3f5 = ADD v3f3(0x20), v3ee
    0x3f9: v3f9(0x40) = CONST 
    0x3fb: v3fb = MLOAD v3f9(0x40)
    0x3fe: v3fe = SUB v3f5, v3fb
    0x400: RETURN v3fb, v3fe

}

function tokenBurner(uint256)() public {
    Begin block 0x401
    prev=[], succ=[0x409, 0x40d]
    =================================
    0x402: v402 = CALLVALUE 
    0x404: v404 = ISZERO v402
    0x405: v405(0x40d) = CONST 
    0x408: JUMPI v405(0x40d), v404

    Begin block 0x409
    prev=[0x401], succ=[]
    =================================
    0x409: v409(0x0) = CONST 
    0x40c: REVERT v409(0x0), v409(0x0)

    Begin block 0x40d
    prev=[0x401], succ=[0xc71]
    =================================
    0x40f: v40f(0x42c) = CONST 
    0x412: v412(0x4) = CONST 
    0x415: v415 = CALLDATASIZE 
    0x416: v416 = SUB v415, v412(0x4)
    0x418: v418 = ADD v412(0x4), v416
    0x41c: v41c = CALLDATALOAD v412(0x4)
    0x41e: v41e(0x20) = CONST 
    0x420: v420(0x24) = ADD v41e(0x20), v412(0x4)
    0x428: v428(0xc71) = CONST 
    0x42b: JUMP v428(0xc71)

    Begin block 0xc71
    prev=[0x40d], succ=[0xcca, 0xcce]
    =================================
    0xc72: vc72(0x0) = CONST 
    0xc75: vc75(0x0) = CONST 
    0xc78: vc78 = SLOAD vc72(0x0)
    0xc7a: vc7a(0x100) = CONST 
    0xc7d: vc7d(0x1) = EXP vc7a(0x100), vc75(0x0)
    0xc7f: vc7f = DIV vc78, vc7d(0x1)
    0xc80: vc80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc95: vc95 = AND vc80(0xffffffffffffffffffffffffffffffffffffffff), vc7f
    0xc96: vc96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcab: vcab = AND vc96(0xffffffffffffffffffffffffffffffffffffffff), vc95
    0xcac: vcac = CALLER 
    0xcad: vcad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc2: vcc2 = AND vcad(0xffffffffffffffffffffffffffffffffffffffff), vcac
    0xcc3: vcc3 = EQ vcc2, vcab
    0xcc4: vcc4 = ISZERO vcc3
    0xcc5: vcc5 = ISZERO vcc4
    0xcc6: vcc6(0xcce) = CONST 
    0xcc9: JUMPI vcc6(0xcce), vcc5

    Begin block 0xcca
    prev=[0xc71], succ=[]
    =================================
    0xcca: vcca(0x0) = CONST 
    0xccd: REVERT vcca(0x0), vcca(0x0)

    Begin block 0xcce
    prev=[0xc71], succ=[0xcd9, 0xcdd]
    =================================
    0xccf: vccf(0x0) = CONST 
    0xcd2: vcd2 = GT v41c, vccf(0x0)
    0xcd3: vcd3 = ISZERO vcd2
    0xcd4: vcd4 = ISZERO vcd3
    0xcd5: vcd5(0xcdd) = CONST 
    0xcd8: JUMPI vcd5(0xcdd), vcd4

    Begin block 0xcd9
    prev=[0xcce], succ=[]
    =================================
    0xcd9: vcd9(0x0) = CONST 
    0xcdc: REVERT vcd9(0x0), vcd9(0x0)

    Begin block 0xcdd
    prev=[0xcce], succ=[0xcf4]
    =================================
    0xcde: vcde(0x0) = CONST 
    0xce0: vce0(0xcf4) = CONST 
    0xce4: vce4(0x1) = CONST 
    0xce6: vce6 = SLOAD vce4(0x1)
    0xce7: vce7(0x1808) = CONST 
    0xced: vced(0xffffffff) = CONST 
    0xcf2: vcf2(0x1808) = AND vced(0xffffffff), vce7(0x1808)
    0xcf3: vcf3_0 = CALLPRIVATE vcf2(0x1808), v41c, vce6, vce0(0xcf4)

    Begin block 0xcf4
    prev=[0xcdd], succ=[0xcfc, 0xd00]
    =================================
    0xcf5: vcf5 = GT vcf3_0, vcde(0x0)
    0xcf6: vcf6 = ISZERO vcf5
    0xcf7: vcf7 = ISZERO vcf6
    0xcf8: vcf8(0xd00) = CONST 
    0xcfb: JUMPI vcf8(0xd00), vcf7

    Begin block 0xcfc
    prev=[0xcf4], succ=[]
    =================================
    0xcfc: vcfc(0x0) = CONST 
    0xcff: REVERT vcfc(0x0), vcfc(0x0)

    Begin block 0xd00
    prev=[0xcf4], succ=[0xd49, 0xd4d]
    =================================
    0xd02: vd02(0x7) = CONST 
    0xd04: vd04(0x0) = CONST 
    0xd06: vd06 = CALLER 
    0xd07: vd07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1c: vd1c = AND vd07(0xffffffffffffffffffffffffffffffffffffffff), vd06
    0xd1d: vd1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd32: vd32 = AND vd1d(0xffffffffffffffffffffffffffffffffffffffff), vd1c
    0xd34: MSTORE vd04(0x0), vd32
    0xd35: vd35(0x20) = CONST 
    0xd37: vd37(0x20) = ADD vd35(0x20), vd04(0x0)
    0xd3a: MSTORE vd37(0x20), vd02(0x7)
    0xd3b: vd3b(0x20) = CONST 
    0xd3d: vd3d(0x40) = ADD vd3b(0x20), vd37(0x20)
    0xd3e: vd3e(0x0) = CONST 
    0xd40: vd40 = SHA3 vd3e(0x0), vd3d(0x40)
    0xd41: vd41 = SLOAD vd40
    0xd42: vd42 = GT vd41, v41c
    0xd43: vd43 = ISZERO vd42
    0xd44: vd44 = ISZERO vd43
    0xd45: vd45(0xd4d) = CONST 
    0xd48: JUMPI vd45(0xd4d), vd44

    Begin block 0xd49
    prev=[0xd00], succ=[]
    =================================
    0xd49: vd49(0x0) = CONST 
    0xd4c: REVERT vd49(0x0), vd49(0x0)

    Begin block 0xd4d
    prev=[0xd00], succ=[0xda1]
    =================================
    0xd4e: vd4e(0x0) = CONST 
    0xd50: vd50(0xda1) = CONST 
    0xd54: vd54(0x7) = CONST 
    0xd56: vd56(0x0) = CONST 
    0xd58: vd58 = CALLER 
    0xd59: vd59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6e: vd6e = AND vd59(0xffffffffffffffffffffffffffffffffffffffff), vd58
    0xd6f: vd6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd84: vd84 = AND vd6f(0xffffffffffffffffffffffffffffffffffffffff), vd6e
    0xd86: MSTORE vd56(0x0), vd84
    0xd87: vd87(0x20) = CONST 
    0xd89: vd89(0x20) = ADD vd87(0x20), vd56(0x0)
    0xd8c: MSTORE vd89(0x20), vd54(0x7)
    0xd8d: vd8d(0x20) = CONST 
    0xd8f: vd8f(0x40) = ADD vd8d(0x20), vd89(0x20)
    0xd90: vd90(0x0) = CONST 
    0xd92: vd92 = SHA3 vd90(0x0), vd8f(0x40)
    0xd93: vd93 = SLOAD vd92
    0xd94: vd94(0x1808) = CONST 
    0xd9a: vd9a(0xffffffff) = CONST 
    0xd9f: vd9f(0x1808) = AND vd9a(0xffffffff), vd94(0x1808)
    0xda0: vda0_0 = CALLPRIVATE vd9f(0x1808), v41c, vd93, vd50(0xda1)

    Begin block 0xda1
    prev=[0xd4d], succ=[0xda9, 0xdad]
    =================================
    0xda2: vda2 = GT vda0_0, vd4e(0x0)
    0xda3: vda3 = ISZERO vda2
    0xda4: vda4 = ISZERO vda3
    0xda5: vda5(0xdad) = CONST 
    0xda8: JUMPI vda5(0xdad), vda4

    Begin block 0xda9
    prev=[0xda1], succ=[]
    =================================
    0xda9: vda9(0x0) = CONST 
    0xdac: REVERT vda9(0x0), vda9(0x0)

    Begin block 0xdad
    prev=[0xda1], succ=[0xdc2]
    =================================
    0xdae: vdae(0xdc2) = CONST 
    0xdb2: vdb2(0x1) = CONST 
    0xdb4: vdb4 = SLOAD vdb2(0x1)
    0xdb5: vdb5(0x1808) = CONST 
    0xdbb: vdbb(0xffffffff) = CONST 
    0xdc0: vdc0(0x1808) = AND vdbb(0xffffffff), vdb5(0x1808)
    0xdc1: vdc1_0 = CALLPRIVATE vdc0(0x1808), v41c, vdb4, vdae(0xdc2)

    Begin block 0xdc2
    prev=[0xdad], succ=[0xe1a]
    =================================
    0xdc3: vdc3(0x1) = CONST 
    0xdc7: SSTORE vdc3(0x1), vdc1_0
    0xdc9: vdc9(0xe1a) = CONST 
    0xdcd: vdcd(0x7) = CONST 
    0xdcf: vdcf(0x0) = CONST 
    0xdd1: vdd1 = CALLER 
    0xdd2: vdd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde7: vde7 = AND vdd2(0xffffffffffffffffffffffffffffffffffffffff), vdd1
    0xde8: vde8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfd: vdfd = AND vde8(0xffffffffffffffffffffffffffffffffffffffff), vde7
    0xdff: MSTORE vdcf(0x0), vdfd
    0xe00: ve00(0x20) = CONST 
    0xe02: ve02(0x20) = ADD ve00(0x20), vdcf(0x0)
    0xe05: MSTORE ve02(0x20), vdcd(0x7)
    0xe06: ve06(0x20) = CONST 
    0xe08: ve08(0x40) = ADD ve06(0x20), ve02(0x20)
    0xe09: ve09(0x0) = CONST 
    0xe0b: ve0b = SHA3 ve09(0x0), ve08(0x40)
    0xe0c: ve0c = SLOAD ve0b
    0xe0d: ve0d(0x1808) = CONST 
    0xe13: ve13(0xffffffff) = CONST 
    0xe18: ve18(0x1808) = AND ve13(0xffffffff), ve0d(0x1808)
    0xe19: ve19_0 = CALLPRIVATE ve18(0x1808), v41c, ve0c, vdc9(0xe1a)

    Begin block 0xe1a
    prev=[0xdc2], succ=[0x42c]
    =================================
    0xe1b: ve1b(0x7) = CONST 
    0xe1d: ve1d(0x0) = CONST 
    0xe1f: ve1f = CALLER 
    0xe20: ve20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe35: ve35 = AND ve20(0xffffffffffffffffffffffffffffffffffffffff), ve1f
    0xe36: ve36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4b: ve4b = AND ve36(0xffffffffffffffffffffffffffffffffffffffff), ve35
    0xe4d: MSTORE ve1d(0x0), ve4b
    0xe4e: ve4e(0x20) = CONST 
    0xe50: ve50(0x20) = ADD ve4e(0x20), ve1d(0x0)
    0xe53: MSTORE ve50(0x20), ve1b(0x7)
    0xe54: ve54(0x20) = CONST 
    0xe56: ve56(0x40) = ADD ve54(0x20), ve50(0x20)
    0xe57: ve57(0x0) = CONST 
    0xe59: ve59 = SHA3 ve57(0x0), ve56(0x40)
    0xe5c: SSTORE ve59, ve19_0
    0xe5e: ve5e(0x0) = CONST 
    0xe60: ve60 = CALLER 
    0xe61: ve61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe76: ve76 = AND ve61(0xffffffffffffffffffffffffffffffffffffffff), ve60
    0xe77: ve77(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xe99: ve99(0x40) = CONST 
    0xe9b: ve9b = MLOAD ve99(0x40)
    0xe9f: MSTORE ve9b, v41c
    0xea0: vea0(0x20) = CONST 
    0xea2: vea2 = ADD vea0(0x20), ve9b
    0xea6: vea6(0x40) = CONST 
    0xea8: vea8 = MLOAD vea6(0x40)
    0xeab: veab = SUB vea2, vea8
    0xead: LOG3 vea8, veab, ve77(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve76, ve5e(0x0)
    0xeae: veae(0x1) = CONST 
    0xeb5: JUMP v40f(0x42c)

    Begin block 0x42c
    prev=[0xe1a], succ=[]
    =================================
    0x42d: v42d(0x40) = CONST 
    0x42f: v42f = MLOAD v42d(0x40)
    0x432: v432 = ISZERO veae(0x1)
    0x433: v433 = ISZERO v432
    0x434: v434 = ISZERO v433
    0x435: v435 = ISZERO v434
    0x437: MSTORE v42f, v435
    0x438: v438(0x20) = CONST 
    0x43a: v43a = ADD v438(0x20), v42f
    0x43e: v43e(0x40) = CONST 
    0x440: v440 = MLOAD v43e(0x40)
    0x443: v443 = SUB v43a, v440
    0x445: RETURN v440, v443

}

function owner()() public {
    Begin block 0x446
    prev=[], succ=[0x44e, 0x452]
    =================================
    0x447: v447 = CALLVALUE 
    0x449: v449 = ISZERO v447
    0x44a: v44a(0x452) = CONST 
    0x44d: JUMPI v44a(0x452), v449

    Begin block 0x44e
    prev=[0x446], succ=[]
    =================================
    0x44e: v44e(0x0) = CONST 
    0x451: REVERT v44e(0x0), v44e(0x0)

    Begin block 0x452
    prev=[0x446], succ=[0xeb6]
    =================================
    0x454: v454(0x45b) = CONST 
    0x457: v457(0xeb6) = CONST 
    0x45a: JUMP v457(0xeb6)

    Begin block 0xeb6
    prev=[0x452], succ=[0x45b]
    =================================
    0xeb7: veb7(0x0) = CONST 
    0xebb: vebb = SLOAD veb7(0x0)
    0xebd: vebd(0x100) = CONST 
    0xec0: vec0(0x1) = EXP vebd(0x100), veb7(0x0)
    0xec2: vec2 = DIV vebb, vec0(0x1)
    0xec3: vec3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed8: ved8 = AND vec3(0xffffffffffffffffffffffffffffffffffffffff), vec2
    0xeda: JUMP v454(0x45b)

    Begin block 0x45b
    prev=[0xeb6], succ=[]
    =================================
    0x45c: v45c(0x40) = CONST 
    0x45e: v45e = MLOAD v45c(0x40)
    0x461: v461(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x476: v476 = AND v461(0xffffffffffffffffffffffffffffffffffffffff), ved8
    0x477: v477(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48c: v48c = AND v477(0xffffffffffffffffffffffffffffffffffffffff), v476
    0x48e: MSTORE v45e, v48c
    0x48f: v48f(0x20) = CONST 
    0x491: v491 = ADD v48f(0x20), v45e
    0x495: v495(0x40) = CONST 
    0x497: v497 = MLOAD v495(0x40)
    0x49a: v49a = SUB v491, v497
    0x49c: RETURN v497, v49a

}

function symbol()() public {
    Begin block 0x49d
    prev=[], succ=[0x4a5, 0x4a9]
    =================================
    0x49e: v49e = CALLVALUE 
    0x4a0: v4a0 = ISZERO v49e
    0x4a1: v4a1(0x4a9) = CONST 
    0x4a4: JUMPI v4a1(0x4a9), v4a0

    Begin block 0x4a5
    prev=[0x49d], succ=[]
    =================================
    0x4a5: v4a5(0x0) = CONST 
    0x4a8: REVERT v4a5(0x0), v4a5(0x0)

    Begin block 0x4a9
    prev=[0x49d], succ=[0x4b2]
    =================================
    0x4ab: v4ab(0x4b2) = CONST 
    0x4ae: v4ae(0xedb) = CONST 
    0x4b1: v4b1_0, v4b1_1 = CALLPRIVATE v4ae(0xedb), v4ab(0x4b2)

    Begin block 0x4b2
    prev=[0x4a9], succ=[0x4d7]
    =================================
    0x4b3: v4b3(0x40) = CONST 
    0x4b5: v4b5 = MLOAD v4b3(0x40)
    0x4b8: v4b8(0x20) = CONST 
    0x4ba: v4ba = ADD v4b8(0x20), v4b5
    0x4bd: v4bd = SUB v4ba, v4b5
    0x4bf: MSTORE v4b5, v4bd
    0x4c3: v4c3 = MLOAD v4b1_0
    0x4c5: MSTORE v4ba, v4c3
    0x4c6: v4c6(0x20) = CONST 
    0x4c8: v4c8 = ADD v4c6(0x20), v4ba
    0x4cc: v4cc = MLOAD v4b1_0
    0x4ce: v4ce(0x20) = CONST 
    0x4d0: v4d0 = ADD v4ce(0x20), v4b1_0
    0x4d5: v4d5(0x0) = CONST 
    0x48ee: v48ee(0x4d7) = CONST 
    0x490e: JUMP v48ee(0x4d7)

    Begin block 0x4d7
    prev=[0x4b2, 0x4e0], succ=[0x4e0, 0x4f2]
    =================================
    0x4d7_0x0: v4d7_0 = PHI v4d5(0x0), v4eb
    0x4da: v4da = LT v4d7_0, v4cc
    0x4db: v4db = ISZERO v4da
    0x4dc: v4dc(0x4f2) = CONST 
    0x4df: JUMPI v4dc(0x4f2), v4db

    Begin block 0x4e0
    prev=[0x4d7], succ=[0x4d7]
    =================================
    0x4e0_0x0: v4e0_0 = PHI v4d5(0x0), v4eb
    0x4e2: v4e2 = ADD v4d0, v4e0_0
    0x4e3: v4e3 = MLOAD v4e2
    0x4e6: v4e6 = ADD v4c8, v4e0_0
    0x4e7: MSTORE v4e6, v4e3
    0x4e8: v4e8(0x20) = CONST 
    0x4eb: v4eb = ADD v4e0_0, v4e8(0x20)
    0x4ee: v4ee(0x4d7) = CONST 
    0x4f1: JUMP v4ee(0x4d7)

    Begin block 0x4f2
    prev=[0x4d7], succ=[0x506, 0x51f]
    =================================
    0x4fb: v4fb = ADD v4cc, v4c8
    0x4fd: v4fd(0x1f) = CONST 
    0x4ff: v4ff = AND v4fd(0x1f), v4cc
    0x501: v501 = ISZERO v4ff
    0x502: v502(0x51f) = CONST 
    0x505: JUMPI v502(0x51f), v501

    Begin block 0x506
    prev=[0x4f2], succ=[0x51f]
    =================================
    0x508: v508 = SUB v4fb, v4ff
    0x50a: v50a = MLOAD v508
    0x50b: v50b(0x1) = CONST 
    0x50e: v50e(0x20) = CONST 
    0x510: v510 = SUB v50e(0x20), v4ff
    0x511: v511(0x100) = CONST 
    0x514: v514 = EXP v511(0x100), v510
    0x515: v515 = SUB v514, v50b(0x1)
    0x516: v516 = NOT v515
    0x517: v517 = AND v516, v50a
    0x519: MSTORE v508, v517
    0x51a: v51a(0x20) = CONST 
    0x51c: v51c = ADD v51a(0x20), v508
    0x52ee: v52ee(0x51f) = CONST 
    0x530e: JUMP v52ee(0x51f)

    Begin block 0x51f
    prev=[0x4f2, 0x506], succ=[]
    =================================
    0x51f_0x1: v51f_1 = PHI v4fb, v51c
    0x525: v525(0x40) = CONST 
    0x527: v527 = MLOAD v525(0x40)
    0x52a: v52a = SUB v51f_1, v527
    0x52c: RETURN v527, v52a

}

function buy()() public {
    Begin block 0x52d
    prev=[], succ=[0xf79]
    =================================
    0x52e: v52e(0x535) = CONST 
    0x531: v531(0xf79) = CONST 
    0x534: JUMP v531(0xf79)

    Begin block 0xf79
    prev=[0x52d], succ=[0x1821]
    =================================
    0xf7a: vf7a(0x0) = CONST 
    0xf7c: vf7c(0xf87) = CONST 
    0xf7f: vf7f = CALLVALUE 
    0xf80: vf80(0x9) = CONST 
    0xf82: vf82 = SLOAD vf80(0x9)
    0xf83: vf83(0x1821) = CONST 
    0xf86: JUMP vf83(0x1821)

    Begin block 0x1821
    prev=[0xf79], succ=[0x182d, 0x182e]
    =================================
    0x1822: v1822(0x0) = CONST 
    0x1827: v1827 = ISZERO vf82
    0x1828: v1828 = ISZERO v1827
    0x1829: v1829(0x182e) = CONST 
    0x182c: JUMPI v1829(0x182e), v1828

    Begin block 0x182d
    prev=[0x1821], succ=[]
    =================================
    0x182d: THROW 

    Begin block 0x182e
    prev=[0x1821], succ=[0xf87]
    =================================
    0x182f: v182f = DIV vf7f, vf82
    0x1836: JUMP vf7c(0xf87)

    Begin block 0xf87
    prev=[0x182e], succ=[0xfd2]
    =================================
    0xf8a: vf8a(0xfd2) = CONST 
    0xf8d: vf8d(0x7) = CONST 
    0xf8f: vf8f(0x0) = CONST 
    0xf91: vf91 = CALLER 
    0xf92: vf92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa7: vfa7 = AND vf92(0xffffffffffffffffffffffffffffffffffffffff), vf91
    0xfa8: vfa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbd: vfbd = AND vfa8(0xffffffffffffffffffffffffffffffffffffffff), vfa7
    0xfbf: MSTORE vf8f(0x0), vfbd
    0xfc0: vfc0(0x20) = CONST 
    0xfc2: vfc2(0x20) = ADD vfc0(0x20), vf8f(0x0)
    0xfc5: MSTORE vfc2(0x20), vf8d(0x7)
    0xfc6: vfc6(0x20) = CONST 
    0xfc8: vfc8(0x40) = ADD vfc6(0x20), vfc2(0x20)
    0xfc9: vfc9(0x0) = CONST 
    0xfcb: vfcb = SHA3 vfc9(0x0), vfc8(0x40)
    0xfcc: vfcc = SLOAD vfcb
    0xfce: vfce(0x17ea) = CONST 
    0xfd1: vfd1_0 = CALLPRIVATE vfce(0x17ea), v182f, vfcc, vf8a(0xfd2)

    Begin block 0xfd2
    prev=[0xf87], succ=[0x107f]
    =================================
    0xfd3: vfd3(0x7) = CONST 
    0xfd5: vfd5(0x0) = CONST 
    0xfd7: vfd7 = CALLER 
    0xfd8: vfd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfed: vfed = AND vfd8(0xffffffffffffffffffffffffffffffffffffffff), vfd7
    0xfee: vfee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1003: v1003 = AND vfee(0xffffffffffffffffffffffffffffffffffffffff), vfed
    0x1005: MSTORE vfd5(0x0), v1003
    0x1006: v1006(0x20) = CONST 
    0x1008: v1008(0x20) = ADD v1006(0x20), vfd5(0x0)
    0x100b: MSTORE v1008(0x20), vfd3(0x7)
    0x100c: v100c(0x20) = CONST 
    0x100e: v100e(0x40) = ADD v100c(0x20), v1008(0x20)
    0x100f: v100f(0x0) = CONST 
    0x1011: v1011 = SHA3 v100f(0x0), v100e(0x40)
    0x1014: SSTORE v1011, vfd1_0
    0x1016: v1016(0x107f) = CONST 
    0x1019: v1019(0x7) = CONST 
    0x101b: v101b(0x0) = CONST 
    0x101e: v101e(0x0) = CONST 
    0x1021: v1021 = SLOAD v101b(0x0)
    0x1023: v1023(0x100) = CONST 
    0x1026: v1026(0x1) = EXP v1023(0x100), v101e(0x0)
    0x1028: v1028 = DIV v1021, v1026(0x1)
    0x1029: v1029(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103e: v103e = AND v1029(0xffffffffffffffffffffffffffffffffffffffff), v1028
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1054: v1054 = AND v103f(0xffffffffffffffffffffffffffffffffffffffff), v103e
    0x1055: v1055(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x106a: v106a = AND v1055(0xffffffffffffffffffffffffffffffffffffffff), v1054
    0x106c: MSTORE v101b(0x0), v106a
    0x106d: v106d(0x20) = CONST 
    0x106f: v106f(0x20) = ADD v106d(0x20), v101b(0x0)
    0x1072: MSTORE v106f(0x20), v1019(0x7)
    0x1073: v1073(0x20) = CONST 
    0x1075: v1075(0x40) = ADD v1073(0x20), v106f(0x20)
    0x1076: v1076(0x0) = CONST 
    0x1078: v1078 = SHA3 v1076(0x0), v1075(0x40)
    0x1079: v1079 = SLOAD v1078
    0x107b: v107b(0x1808) = CONST 
    0x107e: v107e_0 = CALLPRIVATE v107b(0x1808), v182f, v1079, v1016(0x107f)

    Begin block 0x107f
    prev=[0xfd2], succ=[0x535]
    =================================
    0x1080: v1080(0x7) = CONST 
    0x1082: v1082(0x0) = CONST 
    0x1085: v1085(0x0) = CONST 
    0x1088: v1088 = SLOAD v1082(0x0)
    0x108a: v108a(0x100) = CONST 
    0x108d: v108d(0x1) = EXP v108a(0x100), v1085(0x0)
    0x108f: v108f = DIV v1088, v108d(0x1)
    0x1090: v1090(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a5: v10a5 = AND v1090(0xffffffffffffffffffffffffffffffffffffffff), v108f
    0x10a6: v10a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bb: v10bb = AND v10a6(0xffffffffffffffffffffffffffffffffffffffff), v10a5
    0x10bc: v10bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d1: v10d1 = AND v10bc(0xffffffffffffffffffffffffffffffffffffffff), v10bb
    0x10d3: MSTORE v1082(0x0), v10d1
    0x10d4: v10d4(0x20) = CONST 
    0x10d6: v10d6(0x20) = ADD v10d4(0x20), v1082(0x0)
    0x10d9: MSTORE v10d6(0x20), v1080(0x7)
    0x10da: v10da(0x20) = CONST 
    0x10dc: v10dc(0x40) = ADD v10da(0x20), v10d6(0x20)
    0x10dd: v10dd(0x0) = CONST 
    0x10df: v10df = SHA3 v10dd(0x0), v10dc(0x40)
    0x10e2: SSTORE v10df, v107e_0
    0x10e4: v10e4 = CALLER 
    0x10e5: v10e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10fa: v10fa = AND v10e5(0xffffffffffffffffffffffffffffffffffffffff), v10e4
    0x10fb: v10fb(0x0) = CONST 
    0x10ff: v10ff = SLOAD v10fb(0x0)
    0x1101: v1101(0x100) = CONST 
    0x1104: v1104(0x1) = EXP v1101(0x100), v10fb(0x0)
    0x1106: v1106 = DIV v10ff, v1104(0x1)
    0x1107: v1107(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111c: v111c = AND v1107(0xffffffffffffffffffffffffffffffffffffffff), v1106
    0x111d: v111d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1132: v1132 = AND v111d(0xffffffffffffffffffffffffffffffffffffffff), v111c
    0x1133: v1133(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1155: v1155(0x40) = CONST 
    0x1157: v1157 = MLOAD v1155(0x40)
    0x115b: MSTORE v1157, v182f
    0x115c: v115c(0x20) = CONST 
    0x115e: v115e = ADD v115c(0x20), v1157
    0x1162: v1162(0x40) = CONST 
    0x1164: v1164 = MLOAD v1162(0x40)
    0x1167: v1167 = SUB v115e, v1164
    0x1169: LOG3 v1164, v1167, v1133(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1132, v10fa
    0x116e: JUMP v52e(0x535)

    Begin block 0x535
    prev=[0x107f], succ=[]
    =================================
    0x536: v536(0x40) = CONST 
    0x538: v538 = MLOAD v536(0x40)
    0x53c: MSTORE v538, v182f
    0x53d: v53d(0x20) = CONST 
    0x53f: v53f = ADD v53d(0x20), v538
    0x543: v543(0x40) = CONST 
    0x545: v545 = MLOAD v543(0x40)
    0x548: v548 = SUB v53f, v545
    0x54a: RETURN v545, v548

}

function transfer(address,uint256)() public {
    Begin block 0x54b
    prev=[], succ=[0x553, 0x557]
    =================================
    0x54c: v54c = CALLVALUE 
    0x54e: v54e = ISZERO v54c
    0x54f: v54f(0x557) = CONST 
    0x552: JUMPI v54f(0x557), v54e

    Begin block 0x553
    prev=[0x54b], succ=[]
    =================================
    0x553: v553(0x0) = CONST 
    0x556: REVERT v553(0x0), v553(0x0)

    Begin block 0x557
    prev=[0x54b], succ=[0x116f]
    =================================
    0x559: v559(0x596) = CONST 
    0x55c: v55c(0x4) = CONST 
    0x55f: v55f = CALLDATASIZE 
    0x560: v560 = SUB v55f, v55c(0x4)
    0x562: v562 = ADD v55c(0x4), v560
    0x566: v566 = CALLDATALOAD v55c(0x4)
    0x567: v567(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x57c: v57c = AND v567(0xffffffffffffffffffffffffffffffffffffffff), v566
    0x57e: v57e(0x20) = CONST 
    0x580: v580(0x24) = ADD v57e(0x20), v55c(0x4)
    0x586: v586 = CALLDATALOAD v580(0x24)
    0x588: v588(0x20) = CONST 
    0x58a: v58a(0x44) = ADD v588(0x20), v580(0x24)
    0x592: v592(0x116f) = CONST 
    0x595: JUMP v592(0x116f)

    Begin block 0x116f
    prev=[0x557], succ=[0x1837]
    =================================
    0x1170: v1170(0x0) = CONST 
    0x1172: v1172(0x117c) = CONST 
    0x1175: v1175 = CALLER 
    0x1178: v1178(0x1837) = CONST 
    0x117b: JUMP v1178(0x1837)

    Begin block 0x1837
    prev=[0x116f], succ=[0x1851, 0x1855]
    =================================
    0x1838: v1838(0x0) = CONST 
    0x183a: v183a(0x5) = CONST 
    0x183c: v183c(0x0) = CONST 
    0x183f: v183f = SLOAD v183a(0x5)
    0x1841: v1841(0x100) = CONST 
    0x1844: v1844(0x1) = EXP v1841(0x100), v183c(0x0)
    0x1846: v1846 = DIV v183f, v1844(0x1)
    0x1847: v1847(0xff) = CONST 
    0x1849: v1849 = AND v1847(0xff), v1846
    0x184a: v184a = ISZERO v1849
    0x184b: v184b = ISZERO v184a
    0x184c: v184c = ISZERO v184b
    0x184d: v184d(0x1855) = CONST 
    0x1850: JUMPI v184d(0x1855), v184c

    Begin block 0x1851
    prev=[0x1837], succ=[]
    =================================
    0x1851: v1851(0x0) = CONST 
    0x1854: REVERT v1851(0x0), v1851(0x0)

    Begin block 0x1855
    prev=[0x1837], succ=[0x1860, 0x1864]
    =================================
    0x1856: v1856(0x0) = CONST 
    0x1859: v1859 = GT v586, v1856(0x0)
    0x185a: v185a = ISZERO v1859
    0x185b: v185b = ISZERO v185a
    0x185c: v185c(0x1864) = CONST 
    0x185f: JUMPI v185c(0x1864), v185b

    Begin block 0x1860
    prev=[0x1855], succ=[]
    =================================
    0x1860: v1860(0x0) = CONST 
    0x1863: REVERT v1860(0x0), v1860(0x0)

    Begin block 0x1864
    prev=[0x1855], succ=[0x189c, 0x18a0]
    =================================
    0x1865: v1865(0x0) = CONST 
    0x1867: v1867(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187c: v187c(0x0) = AND v1867(0xffffffffffffffffffffffffffffffffffffffff), v1865(0x0)
    0x187e: v187e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1893: v1893 = AND v187e(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x1894: v1894 = EQ v1893, v187c(0x0)
    0x1895: v1895 = ISZERO v1894
    0x1896: v1896 = ISZERO v1895
    0x1897: v1897 = ISZERO v1896
    0x1898: v1898(0x18a0) = CONST 
    0x189b: JUMPI v1898(0x18a0), v1897

    Begin block 0x189c
    prev=[0x1864], succ=[]
    =================================
    0x189c: v189c(0x0) = CONST 
    0x189f: REVERT v189c(0x0), v189c(0x0)

    Begin block 0x18a0
    prev=[0x1864], succ=[0x18f4]
    =================================
    0x18a1: v18a1(0x0) = CONST 
    0x18a3: v18a3(0x18f4) = CONST 
    0x18a7: v18a7(0x7) = CONST 
    0x18a9: v18a9(0x0) = CONST 
    0x18ac: v18ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c1: v18c1 = AND v18ac(0xffffffffffffffffffffffffffffffffffffffff), v1175
    0x18c2: v18c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d7: v18d7 = AND v18c2(0xffffffffffffffffffffffffffffffffffffffff), v18c1
    0x18d9: MSTORE v18a9(0x0), v18d7
    0x18da: v18da(0x20) = CONST 
    0x18dc: v18dc(0x20) = ADD v18da(0x20), v18a9(0x0)
    0x18df: MSTORE v18dc(0x20), v18a7(0x7)
    0x18e0: v18e0(0x20) = CONST 
    0x18e2: v18e2(0x40) = ADD v18e0(0x20), v18dc(0x20)
    0x18e3: v18e3(0x0) = CONST 
    0x18e5: v18e5 = SHA3 v18e3(0x0), v18e2(0x40)
    0x18e6: v18e6 = SLOAD v18e5
    0x18e7: v18e7(0x1808) = CONST 
    0x18ed: v18ed(0xffffffff) = CONST 
    0x18f2: v18f2(0x1808) = AND v18ed(0xffffffff), v18e7(0x1808)
    0x18f3: v18f3_0 = CALLPRIVATE v18f2(0x1808), v586, v18e6, v18a3(0x18f4)

    Begin block 0x18f4
    prev=[0x18a0], succ=[0x18fd, 0x1901]
    =================================
    0x18f5: v18f5 = LT v18f3_0, v18a1(0x0)
    0x18f6: v18f6 = ISZERO v18f5
    0x18f7: v18f7 = ISZERO v18f6
    0x18f8: v18f8 = ISZERO v18f7
    0x18f9: v18f9(0x1901) = CONST 
    0x18fc: JUMPI v18f9(0x1901), v18f8

    Begin block 0x18fd
    prev=[0x18f4], succ=[]
    =================================
    0x18fd: v18fd(0x0) = CONST 
    0x1900: REVERT v18fd(0x0), v18fd(0x0)

    Begin block 0x1901
    prev=[0x18f4], succ=[0x1955]
    =================================
    0x1902: v1902(0x0) = CONST 
    0x1904: v1904(0x1955) = CONST 
    0x1908: v1908(0x7) = CONST 
    0x190a: v190a(0x0) = CONST 
    0x190d: v190d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1922: v1922 = AND v190d(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x1923: v1923(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1938: v1938 = AND v1923(0xffffffffffffffffffffffffffffffffffffffff), v1922
    0x193a: MSTORE v190a(0x0), v1938
    0x193b: v193b(0x20) = CONST 
    0x193d: v193d(0x20) = ADD v193b(0x20), v190a(0x0)
    0x1940: MSTORE v193d(0x20), v1908(0x7)
    0x1941: v1941(0x20) = CONST 
    0x1943: v1943(0x40) = ADD v1941(0x20), v193d(0x20)
    0x1944: v1944(0x0) = CONST 
    0x1946: v1946 = SHA3 v1944(0x0), v1943(0x40)
    0x1947: v1947 = SLOAD v1946
    0x1948: v1948(0x17ea) = CONST 
    0x194e: v194e(0xffffffff) = CONST 
    0x1953: v1953(0x17ea) = AND v194e(0xffffffff), v1948(0x17ea)
    0x1954: v1954_0 = CALLPRIVATE v1953(0x17ea), v586, v1947, v1904(0x1955)

    Begin block 0x1955
    prev=[0x1901], succ=[0x195d, 0x1961]
    =================================
    0x1956: v1956 = GT v1954_0, v1902(0x0)
    0x1957: v1957 = ISZERO v1956
    0x1958: v1958 = ISZERO v1957
    0x1959: v1959(0x1961) = CONST 
    0x195c: JUMPI v1959(0x1961), v1958

    Begin block 0x195d
    prev=[0x1955], succ=[]
    =================================
    0x195d: v195d(0x0) = CONST 
    0x1960: REVERT v195d(0x0), v195d(0x0)

    Begin block 0x1961
    prev=[0x1955], succ=[0x19f3]
    =================================
    0x1962: v1962(0x7) = CONST 
    0x1964: v1964(0x0) = CONST 
    0x1967: v1967(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x197c: v197c = AND v1967(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x197d: v197d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1992: v1992 = AND v197d(0xffffffffffffffffffffffffffffffffffffffff), v197c
    0x1994: MSTORE v1964(0x0), v1992
    0x1995: v1995(0x20) = CONST 
    0x1997: v1997(0x20) = ADD v1995(0x20), v1964(0x0)
    0x199a: MSTORE v1997(0x20), v1962(0x7)
    0x199b: v199b(0x20) = CONST 
    0x199d: v199d(0x40) = ADD v199b(0x20), v1997(0x20)
    0x199e: v199e(0x0) = CONST 
    0x19a0: v19a0 = SHA3 v199e(0x0), v199d(0x40)
    0x19a1: v19a1 = SLOAD v19a0
    0x19a2: v19a2(0x19f3) = CONST 
    0x19a6: v19a6(0x7) = CONST 
    0x19a8: v19a8(0x0) = CONST 
    0x19ab: v19ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19c0: v19c0 = AND v19ab(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x19c1: v19c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d6: v19d6 = AND v19c1(0xffffffffffffffffffffffffffffffffffffffff), v19c0
    0x19d8: MSTORE v19a8(0x0), v19d6
    0x19d9: v19d9(0x20) = CONST 
    0x19db: v19db(0x20) = ADD v19d9(0x20), v19a8(0x0)
    0x19de: MSTORE v19db(0x20), v19a6(0x7)
    0x19df: v19df(0x20) = CONST 
    0x19e1: v19e1(0x40) = ADD v19df(0x20), v19db(0x20)
    0x19e2: v19e2(0x0) = CONST 
    0x19e4: v19e4 = SHA3 v19e2(0x0), v19e1(0x40)
    0x19e5: v19e5 = SLOAD v19e4
    0x19e6: v19e6(0x17ea) = CONST 
    0x19ec: v19ec(0xffffffff) = CONST 
    0x19f1: v19f1(0x17ea) = AND v19ec(0xffffffff), v19e6(0x17ea)
    0x19f2: v19f2_0 = CALLPRIVATE v19f1(0x17ea), v586, v19e5, v19a2(0x19f3)

    Begin block 0x19f3
    prev=[0x1961], succ=[0x19fb, 0x19ff]
    =================================
    0x19f4: v19f4 = GT v19f2_0, v19a1
    0x19f5: v19f5 = ISZERO v19f4
    0x19f6: v19f6 = ISZERO v19f5
    0x19f7: v19f7(0x19ff) = CONST 
    0x19fa: JUMPI v19f7(0x19ff), v19f6

    Begin block 0x19fb
    prev=[0x19f3], succ=[]
    =================================
    0x19fb: v19fb(0x0) = CONST 
    0x19fe: REVERT v19fb(0x0), v19fb(0x0)

    Begin block 0x19ff
    prev=[0x19f3], succ=[0x117c]
    =================================
    0x1a00: v1a00(0x1) = CONST 
    0x1a09: JUMP v1172(0x117c)

    Begin block 0x117c
    prev=[0x19ff], succ=[0x1183, 0x1187]
    =================================
    0x117d: v117d = ISZERO v1a00(0x1)
    0x117e: v117e = ISZERO v117d
    0x117f: v117f(0x1187) = CONST 
    0x1182: JUMPI v117f(0x1187), v117e

    Begin block 0x1183
    prev=[0x117c], succ=[]
    =================================
    0x1183: v1183(0x0) = CONST 
    0x1186: REVERT v1183(0x0), v1183(0x0)

    Begin block 0x1187
    prev=[0x117c], succ=[0x11d9]
    =================================
    0x1188: v1188(0x11d9) = CONST 
    0x118c: v118c(0x7) = CONST 
    0x118e: v118e(0x0) = CONST 
    0x1190: v1190 = CALLER 
    0x1191: v1191(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a6: v11a6 = AND v1191(0xffffffffffffffffffffffffffffffffffffffff), v1190
    0x11a7: v11a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11bc: v11bc = AND v11a7(0xffffffffffffffffffffffffffffffffffffffff), v11a6
    0x11be: MSTORE v118e(0x0), v11bc
    0x11bf: v11bf(0x20) = CONST 
    0x11c1: v11c1(0x20) = ADD v11bf(0x20), v118e(0x0)
    0x11c4: MSTORE v11c1(0x20), v118c(0x7)
    0x11c5: v11c5(0x20) = CONST 
    0x11c7: v11c7(0x40) = ADD v11c5(0x20), v11c1(0x20)
    0x11c8: v11c8(0x0) = CONST 
    0x11ca: v11ca = SHA3 v11c8(0x0), v11c7(0x40)
    0x11cb: v11cb = SLOAD v11ca
    0x11cc: v11cc(0x1808) = CONST 
    0x11d2: v11d2(0xffffffff) = CONST 
    0x11d7: v11d7(0x1808) = AND v11d2(0xffffffff), v11cc(0x1808)
    0x11d8: v11d8_0 = CALLPRIVATE v11d7(0x1808), v586, v11cb, v1188(0x11d9)

    Begin block 0x11d9
    prev=[0x1187], succ=[0x126e]
    =================================
    0x11da: v11da(0x7) = CONST 
    0x11dc: v11dc(0x0) = CONST 
    0x11de: v11de = CALLER 
    0x11df: v11df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f4: v11f4 = AND v11df(0xffffffffffffffffffffffffffffffffffffffff), v11de
    0x11f5: v11f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120a: v120a = AND v11f5(0xffffffffffffffffffffffffffffffffffffffff), v11f4
    0x120c: MSTORE v11dc(0x0), v120a
    0x120d: v120d(0x20) = CONST 
    0x120f: v120f(0x20) = ADD v120d(0x20), v11dc(0x0)
    0x1212: MSTORE v120f(0x20), v11da(0x7)
    0x1213: v1213(0x20) = CONST 
    0x1215: v1215(0x40) = ADD v1213(0x20), v120f(0x20)
    0x1216: v1216(0x0) = CONST 
    0x1218: v1218 = SHA3 v1216(0x0), v1215(0x40)
    0x121b: SSTORE v1218, v11d8_0
    0x121d: v121d(0x126e) = CONST 
    0x1221: v1221(0x7) = CONST 
    0x1223: v1223(0x0) = CONST 
    0x1226: v1226(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123b: v123b = AND v1226(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x123c: v123c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1251: v1251 = AND v123c(0xffffffffffffffffffffffffffffffffffffffff), v123b
    0x1253: MSTORE v1223(0x0), v1251
    0x1254: v1254(0x20) = CONST 
    0x1256: v1256(0x20) = ADD v1254(0x20), v1223(0x0)
    0x1259: MSTORE v1256(0x20), v1221(0x7)
    0x125a: v125a(0x20) = CONST 
    0x125c: v125c(0x40) = ADD v125a(0x20), v1256(0x20)
    0x125d: v125d(0x0) = CONST 
    0x125f: v125f = SHA3 v125d(0x0), v125c(0x40)
    0x1260: v1260 = SLOAD v125f
    0x1261: v1261(0x17ea) = CONST 
    0x1267: v1267(0xffffffff) = CONST 
    0x126c: v126c(0x17ea) = AND v1267(0xffffffff), v1261(0x17ea)
    0x126d: v126d_0 = CALLPRIVATE v126c(0x17ea), v586, v1260, v121d(0x126e)

    Begin block 0x126e
    prev=[0x11d9], succ=[0x596]
    =================================
    0x126f: v126f(0x7) = CONST 
    0x1271: v1271(0x0) = CONST 
    0x1274: v1274(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1289: v1289 = AND v1274(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x128a: v128a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129f: v129f = AND v128a(0xffffffffffffffffffffffffffffffffffffffff), v1289
    0x12a1: MSTORE v1271(0x0), v129f
    0x12a2: v12a2(0x20) = CONST 
    0x12a4: v12a4(0x20) = ADD v12a2(0x20), v1271(0x0)
    0x12a7: MSTORE v12a4(0x20), v126f(0x7)
    0x12a8: v12a8(0x20) = CONST 
    0x12aa: v12aa(0x40) = ADD v12a8(0x20), v12a4(0x20)
    0x12ab: v12ab(0x0) = CONST 
    0x12ad: v12ad = SHA3 v12ab(0x0), v12aa(0x40)
    0x12b0: SSTORE v12ad, v126d_0
    0x12b3: v12b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c8: v12c8 = AND v12b3(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x12c9: v12c9 = CALLER 
    0x12ca: v12ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12df: v12df = AND v12ca(0xffffffffffffffffffffffffffffffffffffffff), v12c9
    0x12e0: v12e0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1302: v1302(0x40) = CONST 
    0x1304: v1304 = MLOAD v1302(0x40)
    0x1308: MSTORE v1304, v586
    0x1309: v1309(0x20) = CONST 
    0x130b: v130b = ADD v1309(0x20), v1304
    0x130f: v130f(0x40) = CONST 
    0x1311: v1311 = MLOAD v130f(0x40)
    0x1314: v1314 = SUB v130b, v1311
    0x1316: LOG3 v1311, v1314, v12e0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v12df, v12c8
    0x1317: v1317(0x1) = CONST 
    0x131f: JUMP v559(0x596)

    Begin block 0x596
    prev=[0x126e], succ=[]
    =================================
    0x597: v597(0x40) = CONST 
    0x599: v599 = MLOAD v597(0x40)
    0x59c: v59c = ISZERO v1317(0x1)
    0x59d: v59d = ISZERO v59c
    0x59e: v59e = ISZERO v59d
    0x59f: v59f = ISZERO v59e
    0x5a1: MSTORE v599, v59f
    0x5a2: v5a2(0x20) = CONST 
    0x5a4: v5a4 = ADD v5a2(0x20), v599
    0x5a8: v5a8(0x40) = CONST 
    0x5aa: v5aa = MLOAD v5a8(0x40)
    0x5ad: v5ad = SUB v5a4, v5aa
    0x5af: RETURN v5aa, v5ad

}

function contractLaunched()() public {
    Begin block 0x5b0
    prev=[], succ=[0x5b8, 0x5bc]
    =================================
    0x5b1: v5b1 = CALLVALUE 
    0x5b3: v5b3 = ISZERO v5b1
    0x5b4: v5b4(0x5bc) = CONST 
    0x5b7: JUMPI v5b4(0x5bc), v5b3

    Begin block 0x5b8
    prev=[0x5b0], succ=[]
    =================================
    0x5b8: v5b8(0x0) = CONST 
    0x5bb: REVERT v5b8(0x0), v5b8(0x0)

    Begin block 0x5bc
    prev=[0x5b0], succ=[0x1320]
    =================================
    0x5be: v5be(0x5c5) = CONST 
    0x5c1: v5c1(0x1320) = CONST 
    0x5c4: JUMP v5c1(0x1320)

    Begin block 0x1320
    prev=[0x5bc], succ=[0x5c5]
    =================================
    0x1321: v1321(0x5) = CONST 
    0x1323: v1323(0x2) = CONST 
    0x1326: v1326 = SLOAD v1321(0x5)
    0x1328: v1328(0x100) = CONST 
    0x132b: v132b(0x10000) = EXP v1328(0x100), v1323(0x2)
    0x132d: v132d = DIV v1326, v132b(0x10000)
    0x132e: v132e(0xff) = CONST 
    0x1330: v1330 = AND v132e(0xff), v132d
    0x1332: JUMP v5be(0x5c5)

    Begin block 0x5c5
    prev=[0x1320], succ=[]
    =================================
    0x5c6: v5c6(0x40) = CONST 
    0x5c8: v5c8 = MLOAD v5c6(0x40)
    0x5cb: v5cb = ISZERO v1330
    0x5cc: v5cc = ISZERO v5cb
    0x5cd: v5cd = ISZERO v5cc
    0x5ce: v5ce = ISZERO v5cd
    0x5d0: MSTORE v5c8, v5ce
    0x5d1: v5d1(0x20) = CONST 
    0x5d3: v5d3 = ADD v5d1(0x20), v5c8
    0x5d7: v5d7(0x40) = CONST 
    0x5d9: v5d9 = MLOAD v5d7(0x40)
    0x5dc: v5dc = SUB v5d3, v5d9
    0x5de: RETURN v5d9, v5dc

}

function tokenIsFrozen()() public {
    Begin block 0x5df
    prev=[], succ=[0x5e7, 0x5eb]
    =================================
    0x5e0: v5e0 = CALLVALUE 
    0x5e2: v5e2 = ISZERO v5e0
    0x5e3: v5e3(0x5eb) = CONST 
    0x5e6: JUMPI v5e3(0x5eb), v5e2

    Begin block 0x5e7
    prev=[0x5df], succ=[]
    =================================
    0x5e7: v5e7(0x0) = CONST 
    0x5ea: REVERT v5e7(0x0), v5e7(0x0)

    Begin block 0x5eb
    prev=[0x5df], succ=[0x1333]
    =================================
    0x5ed: v5ed(0x5f4) = CONST 
    0x5f0: v5f0(0x1333) = CONST 
    0x5f3: JUMP v5f0(0x1333)

    Begin block 0x1333
    prev=[0x5eb], succ=[0x5f4]
    =================================
    0x1334: v1334(0x5) = CONST 
    0x1336: v1336(0x0) = CONST 
    0x1339: v1339 = SLOAD v1334(0x5)
    0x133b: v133b(0x100) = CONST 
    0x133e: v133e(0x1) = EXP v133b(0x100), v1336(0x0)
    0x1340: v1340 = DIV v1339, v133e(0x1)
    0x1341: v1341(0xff) = CONST 
    0x1343: v1343 = AND v1341(0xff), v1340
    0x1345: JUMP v5ed(0x5f4)

    Begin block 0x5f4
    prev=[0x1333], succ=[]
    =================================
    0x5f5: v5f5(0x40) = CONST 
    0x5f7: v5f7 = MLOAD v5f5(0x40)
    0x5fa: v5fa = ISZERO v1343
    0x5fb: v5fb = ISZERO v5fa
    0x5fc: v5fc = ISZERO v5fb
    0x5fd: v5fd = ISZERO v5fc
    0x5ff: MSTORE v5f7, v5fd
    0x600: v600(0x20) = CONST 
    0x602: v602 = ADD v600(0x20), v5f7
    0x606: v606(0x40) = CONST 
    0x608: v608 = MLOAD v606(0x40)
    0x60b: v60b = SUB v602, v608
    0x60d: RETURN v608, v60b

}

function tokenMintingEnabled()() public {
    Begin block 0x60e
    prev=[], succ=[0x616, 0x61a]
    =================================
    0x60f: v60f = CALLVALUE 
    0x611: v611 = ISZERO v60f
    0x612: v612(0x61a) = CONST 
    0x615: JUMPI v612(0x61a), v611

    Begin block 0x616
    prev=[0x60e], succ=[]
    =================================
    0x616: v616(0x0) = CONST 
    0x619: REVERT v616(0x0), v616(0x0)

    Begin block 0x61a
    prev=[0x60e], succ=[0x1346]
    =================================
    0x61c: v61c(0x623) = CONST 
    0x61f: v61f(0x1346) = CONST 
    0x622: JUMP v61f(0x1346)

    Begin block 0x1346
    prev=[0x61a], succ=[0x623]
    =================================
    0x1347: v1347(0x5) = CONST 
    0x1349: v1349(0x1) = CONST 
    0x134c: v134c = SLOAD v1347(0x5)
    0x134e: v134e(0x100) = CONST 
    0x1351: v1351(0x100) = EXP v134e(0x100), v1349(0x1)
    0x1353: v1353 = DIV v134c, v1351(0x100)
    0x1354: v1354(0xff) = CONST 
    0x1356: v1356 = AND v1354(0xff), v1353
    0x1358: JUMP v61c(0x623)

    Begin block 0x623
    prev=[0x1346], succ=[]
    =================================
    0x624: v624(0x40) = CONST 
    0x626: v626 = MLOAD v624(0x40)
    0x629: v629 = ISZERO v1356
    0x62a: v62a = ISZERO v629
    0x62b: v62b = ISZERO v62a
    0x62c: v62c = ISZERO v62b
    0x62e: MSTORE v626, v62c
    0x62f: v62f(0x20) = CONST 
    0x631: v631 = ADD v62f(0x20), v626
    0x635: v635(0x40) = CONST 
    0x637: v637 = MLOAD v635(0x40)
    0x63a: v63a = SUB v631, v637
    0x63c: RETURN v637, v63a

}

function allowance(address,address)() public {
    Begin block 0x63d
    prev=[], succ=[0x645, 0x649]
    =================================
    0x63e: v63e = CALLVALUE 
    0x640: v640 = ISZERO v63e
    0x641: v641(0x649) = CONST 
    0x644: JUMPI v641(0x649), v640

    Begin block 0x645
    prev=[0x63d], succ=[]
    =================================
    0x645: v645(0x0) = CONST 
    0x648: REVERT v645(0x0), v645(0x0)

    Begin block 0x649
    prev=[0x63d], succ=[0x1359]
    =================================
    0x64b: v64b(0x69e) = CONST 
    0x64e: v64e(0x4) = CONST 
    0x651: v651 = CALLDATASIZE 
    0x652: v652 = SUB v651, v64e(0x4)
    0x654: v654 = ADD v64e(0x4), v652
    0x658: v658 = CALLDATALOAD v64e(0x4)
    0x659: v659(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x66e: v66e = AND v659(0xffffffffffffffffffffffffffffffffffffffff), v658
    0x670: v670(0x20) = CONST 
    0x672: v672(0x24) = ADD v670(0x20), v64e(0x4)
    0x678: v678 = CALLDATALOAD v672(0x24)
    0x679: v679(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68e: v68e = AND v679(0xffffffffffffffffffffffffffffffffffffffff), v678
    0x690: v690(0x20) = CONST 
    0x692: v692(0x44) = ADD v690(0x20), v672(0x24)
    0x69a: v69a(0x1359) = CONST 
    0x69d: JUMP v69a(0x1359)

    Begin block 0x1359
    prev=[0x649], succ=[0x69e]
    =================================
    0x135a: v135a(0x0) = CONST 
    0x135c: v135c(0x6) = CONST 
    0x135e: v135e(0x0) = CONST 
    0x1361: v1361(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1376: v1376 = AND v1361(0xffffffffffffffffffffffffffffffffffffffff), v66e
    0x1377: v1377(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138c: v138c = AND v1377(0xffffffffffffffffffffffffffffffffffffffff), v1376
    0x138e: MSTORE v135e(0x0), v138c
    0x138f: v138f(0x20) = CONST 
    0x1391: v1391(0x20) = ADD v138f(0x20), v135e(0x0)
    0x1394: MSTORE v1391(0x20), v135c(0x6)
    0x1395: v1395(0x20) = CONST 
    0x1397: v1397(0x40) = ADD v1395(0x20), v1391(0x20)
    0x1398: v1398(0x0) = CONST 
    0x139a: v139a = SHA3 v1398(0x0), v1397(0x40)
    0x139b: v139b(0x0) = CONST 
    0x139e: v139e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b3: v13b3 = AND v139e(0xffffffffffffffffffffffffffffffffffffffff), v68e
    0x13b4: v13b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c9: v13c9 = AND v13b4(0xffffffffffffffffffffffffffffffffffffffff), v13b3
    0x13cb: MSTORE v139b(0x0), v13c9
    0x13cc: v13cc(0x20) = CONST 
    0x13ce: v13ce(0x20) = ADD v13cc(0x20), v139b(0x0)
    0x13d1: MSTORE v13ce(0x20), v139a
    0x13d2: v13d2(0x20) = CONST 
    0x13d4: v13d4(0x40) = ADD v13d2(0x20), v13ce(0x20)
    0x13d5: v13d5(0x0) = CONST 
    0x13d7: v13d7 = SHA3 v13d5(0x0), v13d4(0x40)
    0x13d8: v13d8 = SLOAD v13d7
    0x13df: JUMP v64b(0x69e)

    Begin block 0x69e
    prev=[0x1359], succ=[]
    =================================
    0x69f: v69f(0x40) = CONST 
    0x6a1: v6a1 = MLOAD v69f(0x40)
    0x6a5: MSTORE v6a1, v13d8
    0x6a6: v6a6(0x20) = CONST 
    0x6a8: v6a8 = ADD v6a6(0x20), v6a1
    0x6ac: v6ac(0x40) = CONST 
    0x6ae: v6ae = MLOAD v6ac(0x40)
    0x6b1: v6b1 = SUB v6a8, v6ae
    0x6b3: RETURN v6ae, v6b1

}

function sell(uint256)() public {
    Begin block 0x6b4
    prev=[], succ=[0x6bc, 0x6c0]
    =================================
    0x6b5: v6b5 = CALLVALUE 
    0x6b7: v6b7 = ISZERO v6b5
    0x6b8: v6b8(0x6c0) = CONST 
    0x6bb: JUMPI v6b8(0x6c0), v6b7

    Begin block 0x6bc
    prev=[0x6b4], succ=[]
    =================================
    0x6bc: v6bc(0x0) = CONST 
    0x6bf: REVERT v6bc(0x0), v6bc(0x0)

    Begin block 0x6c0
    prev=[0x6b4], succ=[0x13e0]
    =================================
    0x6c2: v6c2(0x6df) = CONST 
    0x6c5: v6c5(0x4) = CONST 
    0x6c8: v6c8 = CALLDATASIZE 
    0x6c9: v6c9 = SUB v6c8, v6c5(0x4)
    0x6cb: v6cb = ADD v6c5(0x4), v6c9
    0x6cf: v6cf = CALLDATALOAD v6c5(0x4)
    0x6d1: v6d1(0x20) = CONST 
    0x6d3: v6d3(0x24) = ADD v6d1(0x20), v6c5(0x4)
    0x6db: v6db(0x13e0) = CONST 
    0x6de: JUMP v6db(0x13e0)

    Begin block 0x13e0
    prev=[0x6c0], succ=[0x142c, 0x1430]
    =================================
    0x13e1: v13e1(0x0) = CONST 
    0x13e4: v13e4(0x7) = CONST 
    0x13e6: v13e6(0x0) = CONST 
    0x13e8: v13e8 = CALLER 
    0x13e9: v13e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fe: v13fe = AND v13e9(0xffffffffffffffffffffffffffffffffffffffff), v13e8
    0x13ff: v13ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1414: v1414 = AND v13ff(0xffffffffffffffffffffffffffffffffffffffff), v13fe
    0x1416: MSTORE v13e6(0x0), v1414
    0x1417: v1417(0x20) = CONST 
    0x1419: v1419(0x20) = ADD v1417(0x20), v13e6(0x0)
    0x141c: MSTORE v1419(0x20), v13e4(0x7)
    0x141d: v141d(0x20) = CONST 
    0x141f: v141f(0x40) = ADD v141d(0x20), v1419(0x20)
    0x1420: v1420(0x0) = CONST 
    0x1422: v1422 = SHA3 v1420(0x0), v141f(0x40)
    0x1423: v1423 = SLOAD v1422
    0x1424: v1424 = LT v1423, v6cf
    0x1425: v1425 = ISZERO v1424
    0x1426: v1426 = ISZERO v1425
    0x1427: v1427 = ISZERO v1426
    0x1428: v1428(0x1430) = CONST 
    0x142b: JUMPI v1428(0x1430), v1427

    Begin block 0x142c
    prev=[0x13e0], succ=[]
    =================================
    0x142c: v142c(0x0) = CONST 
    0x142f: REVERT v142c(0x0), v142c(0x0)

    Begin block 0x1430
    prev=[0x13e0], succ=[0x149a]
    =================================
    0x1431: v1431(0x149a) = CONST 
    0x1434: v1434(0x7) = CONST 
    0x1436: v1436(0x0) = CONST 
    0x1439: v1439(0x0) = CONST 
    0x143c: v143c = SLOAD v1436(0x0)
    0x143e: v143e(0x100) = CONST 
    0x1441: v1441(0x1) = EXP v143e(0x100), v1439(0x0)
    0x1443: v1443 = DIV v143c, v1441(0x1)
    0x1444: v1444(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1459: v1459 = AND v1444(0xffffffffffffffffffffffffffffffffffffffff), v1443
    0x145a: v145a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146f: v146f = AND v145a(0xffffffffffffffffffffffffffffffffffffffff), v1459
    0x1470: v1470(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1485: v1485 = AND v1470(0xffffffffffffffffffffffffffffffffffffffff), v146f
    0x1487: MSTORE v1436(0x0), v1485
    0x1488: v1488(0x20) = CONST 
    0x148a: v148a(0x20) = ADD v1488(0x20), v1436(0x0)
    0x148d: MSTORE v148a(0x20), v1434(0x7)
    0x148e: v148e(0x20) = CONST 
    0x1490: v1490(0x40) = ADD v148e(0x20), v148a(0x20)
    0x1491: v1491(0x0) = CONST 
    0x1493: v1493 = SHA3 v1491(0x0), v1490(0x40)
    0x1494: v1494 = SLOAD v1493
    0x1496: v1496(0x17ea) = CONST 
    0x1499: v1499_0 = CALLPRIVATE v1496(0x17ea), v6cf, v1494, v1431(0x149a)

    Begin block 0x149a
    prev=[0x1430], succ=[0x1547]
    =================================
    0x149b: v149b(0x7) = CONST 
    0x149d: v149d(0x0) = CONST 
    0x14a0: v14a0(0x0) = CONST 
    0x14a3: v14a3 = SLOAD v149d(0x0)
    0x14a5: v14a5(0x100) = CONST 
    0x14a8: v14a8(0x1) = EXP v14a5(0x100), v14a0(0x0)
    0x14aa: v14aa = DIV v14a3, v14a8(0x1)
    0x14ab: v14ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c0: v14c0 = AND v14ab(0xffffffffffffffffffffffffffffffffffffffff), v14aa
    0x14c1: v14c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d6: v14d6 = AND v14c1(0xffffffffffffffffffffffffffffffffffffffff), v14c0
    0x14d7: v14d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ec: v14ec = AND v14d7(0xffffffffffffffffffffffffffffffffffffffff), v14d6
    0x14ee: MSTORE v149d(0x0), v14ec
    0x14ef: v14ef(0x20) = CONST 
    0x14f1: v14f1(0x20) = ADD v14ef(0x20), v149d(0x0)
    0x14f4: MSTORE v14f1(0x20), v149b(0x7)
    0x14f5: v14f5(0x20) = CONST 
    0x14f7: v14f7(0x40) = ADD v14f5(0x20), v14f1(0x20)
    0x14f8: v14f8(0x0) = CONST 
    0x14fa: v14fa = SHA3 v14f8(0x0), v14f7(0x40)
    0x14fd: SSTORE v14fa, v1499_0
    0x14ff: v14ff(0x1547) = CONST 
    0x1502: v1502(0x7) = CONST 
    0x1504: v1504(0x0) = CONST 
    0x1506: v1506 = CALLER 
    0x1507: v1507(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x151c: v151c = AND v1507(0xffffffffffffffffffffffffffffffffffffffff), v1506
    0x151d: v151d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1532: v1532 = AND v151d(0xffffffffffffffffffffffffffffffffffffffff), v151c
    0x1534: MSTORE v1504(0x0), v1532
    0x1535: v1535(0x20) = CONST 
    0x1537: v1537(0x20) = ADD v1535(0x20), v1504(0x0)
    0x153a: MSTORE v1537(0x20), v1502(0x7)
    0x153b: v153b(0x20) = CONST 
    0x153d: v153d(0x40) = ADD v153b(0x20), v1537(0x20)
    0x153e: v153e(0x0) = CONST 
    0x1540: v1540 = SHA3 v153e(0x0), v153d(0x40)
    0x1541: v1541 = SLOAD v1540
    0x1543: v1543(0x1808) = CONST 
    0x1546: v1546_0 = CALLPRIVATE v1543(0x1808), v6cf, v1541, v14ff(0x1547)

    Begin block 0x1547
    prev=[0x149a], succ=[0x1596]
    =================================
    0x1548: v1548(0x7) = CONST 
    0x154a: v154a(0x0) = CONST 
    0x154c: v154c = CALLER 
    0x154d: v154d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1562: v1562 = AND v154d(0xffffffffffffffffffffffffffffffffffffffff), v154c
    0x1563: v1563(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1578: v1578 = AND v1563(0xffffffffffffffffffffffffffffffffffffffff), v1562
    0x157a: MSTORE v154a(0x0), v1578
    0x157b: v157b(0x20) = CONST 
    0x157d: v157d(0x20) = ADD v157b(0x20), v154a(0x0)
    0x1580: MSTORE v157d(0x20), v1548(0x7)
    0x1581: v1581(0x20) = CONST 
    0x1583: v1583(0x40) = ADD v1581(0x20), v157d(0x20)
    0x1584: v1584(0x0) = CONST 
    0x1586: v1586 = SHA3 v1584(0x0), v1583(0x40)
    0x1589: SSTORE v1586, v1546_0
    0x158b: v158b(0x1596) = CONST 
    0x158f: v158f(0x8) = CONST 
    0x1591: v1591 = SLOAD v158f(0x8)
    0x1592: v1592(0x1a0a) = CONST 
    0x1595: v1595_0 = CALLPRIVATE v1592(0x1a0a), v1591, v6cf, v158b(0x1596)

    Begin block 0x1596
    prev=[0x1547], succ=[0x15d5, 0x15de]
    =================================
    0x1599: v1599 = CALLER 
    0x159a: v159a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15af: v15af = AND v159a(0xffffffffffffffffffffffffffffffffffffffff), v1599
    0x15b0: v15b0(0x8fc) = CONST 
    0x15b6: v15b6 = ISZERO v1595_0
    0x15b7: v15b7 = MUL v15b6, v15b0(0x8fc)
    0x15b9: v15b9(0x40) = CONST 
    0x15bb: v15bb = MLOAD v15b9(0x40)
    0x15bc: v15bc(0x0) = CONST 
    0x15be: v15be(0x40) = CONST 
    0x15c0: v15c0 = MLOAD v15be(0x40)
    0x15c3: v15c3 = SUB v15bb, v15c0
    0x15c8: v15c8 = CALL v15b7, v15af, v1595_0, v15c0, v15c3, v15c0, v15bc(0x0)
    0x15ce: v15ce = ISZERO v15c8
    0x15d0: v15d0 = ISZERO v15ce
    0x15d1: v15d1(0x15de) = CONST 
    0x15d4: JUMPI v15d1(0x15de), v15d0

    Begin block 0x15d5
    prev=[0x1596], succ=[]
    =================================
    0x15d5: v15d5 = RETURNDATASIZE 
    0x15d6: v15d6(0x0) = CONST 
    0x15d9: RETURNDATACOPY v15d6(0x0), v15d6(0x0), v15d5
    0x15da: v15da = RETURNDATASIZE 
    0x15db: v15db(0x0) = CONST 
    0x15dd: REVERT v15db(0x0), v15da

    Begin block 0x15de
    prev=[0x1596], succ=[0x6df]
    =================================
    0x15e0: v15e0(0x0) = CONST 
    0x15e4: v15e4 = SLOAD v15e0(0x0)
    0x15e6: v15e6(0x100) = CONST 
    0x15e9: v15e9(0x1) = EXP v15e6(0x100), v15e0(0x0)
    0x15eb: v15eb = DIV v15e4, v15e9(0x1)
    0x15ec: v15ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1601: v1601 = AND v15ec(0xffffffffffffffffffffffffffffffffffffffff), v15eb
    0x1602: v1602(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1617: v1617 = AND v1602(0xffffffffffffffffffffffffffffffffffffffff), v1601
    0x1618: v1618 = CALLER 
    0x1619: v1619(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162e: v162e = AND v1619(0xffffffffffffffffffffffffffffffffffffffff), v1618
    0x162f: v162f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1651: v1651(0x40) = CONST 
    0x1653: v1653 = MLOAD v1651(0x40)
    0x1657: MSTORE v1653, v6cf
    0x1658: v1658(0x20) = CONST 
    0x165a: v165a = ADD v1658(0x20), v1653
    0x165e: v165e(0x40) = CONST 
    0x1660: v1660 = MLOAD v165e(0x40)
    0x1663: v1663 = SUB v165a, v1660
    0x1665: LOG3 v1660, v1663, v162f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v162e, v1617
    0x166c: JUMP v6c2(0x6df)

    Begin block 0x6df
    prev=[0x15de], succ=[]
    =================================
    0x6e0: v6e0(0x40) = CONST 
    0x6e2: v6e2 = MLOAD v6e0(0x40)
    0x6e6: MSTORE v6e2, v1595_0
    0x6e7: v6e7(0x20) = CONST 
    0x6e9: v6e9 = ADD v6e7(0x20), v6e2
    0x6ed: v6ed(0x40) = CONST 
    0x6ef: v6ef = MLOAD v6ed(0x40)
    0x6f2: v6f2 = SUB v6e9, v6ef
    0x6f4: RETURN v6ef, v6f2

}

function transferOwnership(address)() public {
    Begin block 0x6f5
    prev=[], succ=[0x6fd, 0x701]
    =================================
    0x6f6: v6f6 = CALLVALUE 
    0x6f8: v6f8 = ISZERO v6f6
    0x6f9: v6f9(0x701) = CONST 
    0x6fc: JUMPI v6f9(0x701), v6f8

    Begin block 0x6fd
    prev=[0x6f5], succ=[]
    =================================
    0x6fd: v6fd(0x0) = CONST 
    0x700: REVERT v6fd(0x0), v6fd(0x0)

    Begin block 0x701
    prev=[0x6f5], succ=[0x166d]
    =================================
    0x703: v703(0x736) = CONST 
    0x706: v706(0x4) = CONST 
    0x709: v709 = CALLDATASIZE 
    0x70a: v70a = SUB v709, v706(0x4)
    0x70c: v70c = ADD v706(0x4), v70a
    0x710: v710 = CALLDATALOAD v706(0x4)
    0x711: v711(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x726: v726 = AND v711(0xffffffffffffffffffffffffffffffffffffffff), v710
    0x728: v728(0x20) = CONST 
    0x72a: v72a(0x24) = ADD v728(0x20), v706(0x4)
    0x732: v732(0x166d) = CONST 
    0x735: JUMP v732(0x166d)

    Begin block 0x166d
    prev=[0x701], succ=[0x16c6, 0x16ca]
    =================================
    0x166e: v166e(0x0) = CONST 
    0x1671: v1671(0x0) = CONST 
    0x1674: v1674 = SLOAD v166e(0x0)
    0x1676: v1676(0x100) = CONST 
    0x1679: v1679(0x1) = EXP v1676(0x100), v1671(0x0)
    0x167b: v167b = DIV v1674, v1679(0x1)
    0x167c: v167c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1691: v1691 = AND v167c(0xffffffffffffffffffffffffffffffffffffffff), v167b
    0x1692: v1692(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a7: v16a7 = AND v1692(0xffffffffffffffffffffffffffffffffffffffff), v1691
    0x16a8: v16a8 = CALLER 
    0x16a9: v16a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16be: v16be = AND v16a9(0xffffffffffffffffffffffffffffffffffffffff), v16a8
    0x16bf: v16bf = EQ v16be, v16a7
    0x16c0: v16c0 = ISZERO v16bf
    0x16c1: v16c1 = ISZERO v16c0
    0x16c2: v16c2(0x16ca) = CONST 
    0x16c5: JUMPI v16c2(0x16ca), v16c1

    Begin block 0x16c6
    prev=[0x166d], succ=[]
    =================================
    0x16c6: v16c6(0x0) = CONST 
    0x16c9: REVERT v16c6(0x0), v16c6(0x0)

    Begin block 0x16ca
    prev=[0x166d], succ=[0x1721, 0x1725]
    =================================
    0x16cb: v16cb(0x0) = CONST 
    0x16cf: v16cf = SLOAD v16cb(0x0)
    0x16d1: v16d1(0x100) = CONST 
    0x16d4: v16d4(0x1) = EXP v16d1(0x100), v16cb(0x0)
    0x16d6: v16d6 = DIV v16cf, v16d4(0x1)
    0x16d7: v16d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ec: v16ec = AND v16d7(0xffffffffffffffffffffffffffffffffffffffff), v16d6
    0x16ed: v16ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1702: v1702 = AND v16ed(0xffffffffffffffffffffffffffffffffffffffff), v16ec
    0x1703: v1703 = CALLER 
    0x1704: v1704(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1719: v1719 = AND v1704(0xffffffffffffffffffffffffffffffffffffffff), v1703
    0x171a: v171a = EQ v1719, v1702
    0x171b: v171b = ISZERO v171a
    0x171c: v171c = ISZERO v171b
    0x171d: v171d(0x1725) = CONST 
    0x1720: JUMPI v171d(0x1725), v171c

    Begin block 0x1721
    prev=[0x16ca], succ=[]
    =================================
    0x1721: v1721(0x0) = CONST 
    0x1724: REVERT v1721(0x0), v1721(0x0)

    Begin block 0x1725
    prev=[0x16ca], succ=[0x736]
    =================================
    0x1727: v1727(0x0) = CONST 
    0x172a: v172a(0x100) = CONST 
    0x172d: v172d(0x1) = EXP v172a(0x100), v1727(0x0)
    0x172f: v172f = SLOAD v1727(0x0)
    0x1731: v1731(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1746: v1746(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1731(0xffffffffffffffffffffffffffffffffffffffff), v172d(0x1)
    0x1747: v1747(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1746(0xffffffffffffffffffffffffffffffffffffffff)
    0x1748: v1748 = AND v1747(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v172f
    0x174b: v174b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1760: v1760 = AND v174b(0xffffffffffffffffffffffffffffffffffffffff), v726
    0x1761: v1761 = MUL v1760, v172d(0x1)
    0x1762: v1762 = OR v1761, v1748
    0x1764: SSTORE v1727(0x0), v1762
    0x1766: v1766(0x1) = CONST 
    0x176d: JUMP v703(0x736)

    Begin block 0x736
    prev=[0x1725], succ=[]
    =================================
    0x737: v737(0x40) = CONST 
    0x739: v739 = MLOAD v737(0x40)
    0x73c: v73c = ISZERO v1766(0x1)
    0x73d: v73d = ISZERO v73c
    0x73e: v73e = ISZERO v73d
    0x73f: v73f = ISZERO v73e
    0x741: MSTORE v739, v73f
    0x742: v742(0x20) = CONST 
    0x744: v744 = ADD v742(0x20), v739
    0x748: v748(0x40) = CONST 
    0x74a: v74a = MLOAD v748(0x40)
    0x74d: v74d = SUB v744, v74a
    0x74f: RETURN v74a, v74d

}

function 0x7bd(v7bdarg0) private {
    Begin block 0x7bd
    prev=[], succ=[0x80d, 0x10a3c]
    =================================
    0x7be: v7be(0x3) = CONST 
    0x7c1: v7c1 = SLOAD v7be(0x3)
    0x7c2: v7c2(0x1) = CONST 
    0x7c5: v7c5(0x1) = CONST 
    0x7c7: v7c7 = AND v7c5(0x1), v7c1
    0x7c8: v7c8 = ISZERO v7c7
    0x7c9: v7c9(0x100) = CONST 
    0x7cc: v7cc = MUL v7c9(0x100), v7c8
    0x7cd: v7cd = SUB v7cc, v7c2(0x1)
    0x7ce: v7ce = AND v7cd, v7c1
    0x7cf: v7cf(0x2) = CONST 
    0x7d2: v7d2 = DIV v7ce, v7cf(0x2)
    0x7d4: v7d4(0x1f) = CONST 
    0x7d6: v7d6 = ADD v7d4(0x1f), v7d2
    0x7d7: v7d7(0x20) = CONST 
    0x7db: v7db = DIV v7d6, v7d7(0x20)
    0x7dc: v7dc = MUL v7db, v7d7(0x20)
    0x7dd: v7dd(0x20) = CONST 
    0x7df: v7df = ADD v7dd(0x20), v7dc
    0x7e0: v7e0(0x40) = CONST 
    0x7e2: v7e2 = MLOAD v7e0(0x40)
    0x7e5: v7e5 = ADD v7e2, v7df
    0x7e6: v7e6(0x40) = CONST 
    0x7e8: MSTORE v7e6(0x40), v7e5
    0x7ef: MSTORE v7e2, v7d2
    0x7f0: v7f0(0x20) = CONST 
    0x7f2: v7f2 = ADD v7f0(0x20), v7e2
    0x7f5: v7f5 = SLOAD v7be(0x3)
    0x7f6: v7f6(0x1) = CONST 
    0x7f9: v7f9(0x1) = CONST 
    0x7fb: v7fb = AND v7f9(0x1), v7f5
    0x7fc: v7fc = ISZERO v7fb
    0x7fd: v7fd(0x100) = CONST 
    0x800: v800 = MUL v7fd(0x100), v7fc
    0x801: v801 = SUB v800, v7f6(0x1)
    0x802: v802 = AND v801, v7f5
    0x803: v803(0x2) = CONST 
    0x806: v806 = DIV v802, v803(0x2)
    0x808: v808 = ISZERO v806
    0x809: v809(0x10a3c) = CONST 
    0x80c: JUMPI v809(0x10a3c), v808

    Begin block 0x80d
    prev=[0x7bd], succ=[0x815, 0x828]
    =================================
    0x80e: v80e(0x1f) = CONST 
    0x810: v810 = LT v80e(0x1f), v806
    0x811: v811(0x828) = CONST 
    0x814: JUMPI v811(0x828), v810

    Begin block 0x815
    prev=[0x80d], succ=[0x10a63]
    =================================
    0x815: v815(0x100) = CONST 
    0x81a: v81a = SLOAD v7be(0x3)
    0x81b: v81b = DIV v81a, v815(0x100)
    0x81c: v81c = MUL v81b, v815(0x100)
    0x81e: MSTORE v7f2, v81c
    0x820: v820(0x20) = CONST 
    0x822: v822 = ADD v820(0x20), v7f2
    0x824: v824(0x10a63) = CONST 
    0x827: JUMP v824(0x10a63)

    Begin block 0x10a63
    prev=[0x815], succ=[]
    =================================
    0x10a6a: RETURNPRIVATE v7bdarg0, v7e2, v7bdarg0

    Begin block 0x828
    prev=[0x80d], succ=[0x836]
    =================================
    0x82a: v82a = ADD v7f2, v806
    0x82d: v82d(0x0) = CONST 
    0x82f: MSTORE v82d(0x0), v7be(0x3)
    0x830: v830(0x20) = CONST 
    0x832: v832(0x0) = CONST 
    0x834: v834 = SHA3 v832(0x0), v830(0x20)
    0x5cee: v5cee(0x836) = CONST 
    0x5d0e: JUMP v5cee(0x836)

    Begin block 0x836
    prev=[0x828, 0x836], succ=[0x836, 0x84a]
    =================================
    0x836_0x0: v836_0 = PHI v7f2, v842
    0x836_0x1: v836_1 = PHI v834, v83e
    0x838: v838 = SLOAD v836_1
    0x83a: MSTORE v836_0, v838
    0x83c: v83c(0x1) = CONST 
    0x83e: v83e = ADD v83c(0x1), v836_1
    0x840: v840(0x20) = CONST 
    0x842: v842 = ADD v840(0x20), v836_0
    0x845: v845 = GT v82a, v842
    0x846: v846(0x836) = CONST 
    0x849: JUMPI v846(0x836), v845

    Begin block 0x84a
    prev=[0x836], succ=[0x10b24]
    =================================
    0x84c: v84c = SUB v842, v82a
    0x84d: v84d(0x1f) = CONST 
    0x84f: v84f = AND v84d(0x1f), v84c
    0x851: v851 = ADD v82a, v84f
    0x66ee: v66ee(0x10b24) = CONST 
    0x670e: JUMP v66ee(0x10b24)

    Begin block 0x10b24
    prev=[0x84a], succ=[]
    =================================
    0x10b2b: RETURNPRIVATE v7bdarg0, v7e2, v7bdarg0

    Begin block 0x10a3c
    prev=[0x7bd], succ=[]
    =================================
    0x10a43: RETURNPRIVATE v7bdarg0, v7e2, v7bdarg0

}

function 0xb89(vb89arg0) private {
    Begin block 0xb89
    prev=[], succ=[0xbe2, 0xbe6]
    =================================
    0xb8a: vb8a(0x0) = CONST 
    0xb8d: vb8d(0x0) = CONST 
    0xb90: vb90 = SLOAD vb8a(0x0)
    0xb92: vb92(0x100) = CONST 
    0xb95: vb95(0x1) = EXP vb92(0x100), vb8d(0x0)
    0xb97: vb97 = DIV vb90, vb95(0x1)
    0xb98: vb98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbad: vbad = AND vb98(0xffffffffffffffffffffffffffffffffffffffff), vb97
    0xbae: vbae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc3: vbc3 = AND vbae(0xffffffffffffffffffffffffffffffffffffffff), vbad
    0xbc4: vbc4 = CALLER 
    0xbc5: vbc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbda: vbda = AND vbc5(0xffffffffffffffffffffffffffffffffffffffff), vbc4
    0xbdb: vbdb = EQ vbda, vbc3
    0xbdc: vbdc = ISZERO vbdb
    0xbdd: vbdd = ISZERO vbdc
    0xbde: vbde(0xbe6) = CONST 
    0xbe1: JUMPI vbde(0xbe6), vbdd

    Begin block 0xbe2
    prev=[0xb89], succ=[]
    =================================
    0xbe2: vbe2(0x0) = CONST 
    0xbe5: REVERT vbe2(0x0), vbe2(0x0)

    Begin block 0xbe6
    prev=[0xb89], succ=[0xc5e, 0xc67]
    =================================
    0xbe7: vbe7 = ADDRESS 
    0xbe8: vbe8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbfd: vbfd = AND vbe8(0xffffffffffffffffffffffffffffffffffffffff), vbe7
    0xbfe: vbfe = BALANCE vbfd
    0xc01: vc01(0x0) = CONST 
    0xc05: vc05 = SLOAD vc01(0x0)
    0xc07: vc07(0x100) = CONST 
    0xc0a: vc0a(0x1) = EXP vc07(0x100), vc01(0x0)
    0xc0c: vc0c = DIV vc05, vc0a(0x1)
    0xc0d: vc0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc22: vc22 = AND vc0d(0xffffffffffffffffffffffffffffffffffffffff), vc0c
    0xc23: vc23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc38: vc38 = AND vc23(0xffffffffffffffffffffffffffffffffffffffff), vc22
    0xc39: vc39(0x8fc) = CONST 
    0xc3f: vc3f = ISZERO vbfe
    0xc40: vc40 = MUL vc3f, vc39(0x8fc)
    0xc42: vc42(0x40) = CONST 
    0xc44: vc44 = MLOAD vc42(0x40)
    0xc45: vc45(0x0) = CONST 
    0xc47: vc47(0x40) = CONST 
    0xc49: vc49 = MLOAD vc47(0x40)
    0xc4c: vc4c = SUB vc44, vc49
    0xc51: vc51 = CALL vc40, vc38, vbfe, vc49, vc4c, vc49, vc45(0x0)
    0xc57: vc57 = ISZERO vc51
    0xc59: vc59 = ISZERO vc57
    0xc5a: vc5a(0xc67) = CONST 
    0xc5d: JUMPI vc5a(0xc67), vc59

    Begin block 0xc5e
    prev=[0xbe6], succ=[]
    =================================
    0xc5e: vc5e = RETURNDATASIZE 
    0xc5f: vc5f(0x0) = CONST 
    0xc62: RETURNDATACOPY vc5f(0x0), vc5f(0x0), vc5e
    0xc63: vc63 = RETURNDATASIZE 
    0xc64: vc64(0x0) = CONST 
    0xc66: REVERT vc64(0x0), vc63

    Begin block 0xc67
    prev=[0xbe6], succ=[]
    =================================
    0xc6a: RETURNPRIVATE vb89arg0

}

function 0xedb(vedbarg0) private {
    Begin block 0xedb
    prev=[], succ=[0xf2b, 0x10a8a]
    =================================
    0xedc: vedc(0x4) = CONST 
    0xedf: vedf = SLOAD vedc(0x4)
    0xee0: vee0(0x1) = CONST 
    0xee3: vee3(0x1) = CONST 
    0xee5: vee5 = AND vee3(0x1), vedf
    0xee6: vee6 = ISZERO vee5
    0xee7: vee7(0x100) = CONST 
    0xeea: veea = MUL vee7(0x100), vee6
    0xeeb: veeb = SUB veea, vee0(0x1)
    0xeec: veec = AND veeb, vedf
    0xeed: veed(0x2) = CONST 
    0xef0: vef0 = DIV veec, veed(0x2)
    0xef2: vef2(0x1f) = CONST 
    0xef4: vef4 = ADD vef2(0x1f), vef0
    0xef5: vef5(0x20) = CONST 
    0xef9: vef9 = DIV vef4, vef5(0x20)
    0xefa: vefa = MUL vef9, vef5(0x20)
    0xefb: vefb(0x20) = CONST 
    0xefd: vefd = ADD vefb(0x20), vefa
    0xefe: vefe(0x40) = CONST 
    0xf00: vf00 = MLOAD vefe(0x40)
    0xf03: vf03 = ADD vf00, vefd
    0xf04: vf04(0x40) = CONST 
    0xf06: MSTORE vf04(0x40), vf03
    0xf0d: MSTORE vf00, vef0
    0xf0e: vf0e(0x20) = CONST 
    0xf10: vf10 = ADD vf0e(0x20), vf00
    0xf13: vf13 = SLOAD vedc(0x4)
    0xf14: vf14(0x1) = CONST 
    0xf17: vf17(0x1) = CONST 
    0xf19: vf19 = AND vf17(0x1), vf13
    0xf1a: vf1a = ISZERO vf19
    0xf1b: vf1b(0x100) = CONST 
    0xf1e: vf1e = MUL vf1b(0x100), vf1a
    0xf1f: vf1f = SUB vf1e, vf14(0x1)
    0xf20: vf20 = AND vf1f, vf13
    0xf21: vf21(0x2) = CONST 
    0xf24: vf24 = DIV vf20, vf21(0x2)
    0xf26: vf26 = ISZERO vf24
    0xf27: vf27(0x10a8a) = CONST 
    0xf2a: JUMPI vf27(0x10a8a), vf26

    Begin block 0xf2b
    prev=[0xedb], succ=[0xf33, 0xf46]
    =================================
    0xf2c: vf2c(0x1f) = CONST 
    0xf2e: vf2e = LT vf2c(0x1f), vf24
    0xf2f: vf2f(0xf46) = CONST 
    0xf32: JUMPI vf2f(0xf46), vf2e

    Begin block 0xf33
    prev=[0xf2b], succ=[0x10ab1]
    =================================
    0xf33: vf33(0x100) = CONST 
    0xf38: vf38 = SLOAD vedc(0x4)
    0xf39: vf39 = DIV vf38, vf33(0x100)
    0xf3a: vf3a = MUL vf39, vf33(0x100)
    0xf3c: MSTORE vf10, vf3a
    0xf3e: vf3e(0x20) = CONST 
    0xf40: vf40 = ADD vf3e(0x20), vf10
    0xf42: vf42(0x10ab1) = CONST 
    0xf45: JUMP vf42(0x10ab1)

    Begin block 0x10ab1
    prev=[0xf33], succ=[]
    =================================
    0x10ab8: RETURNPRIVATE vedbarg0, vf00, vedbarg0

    Begin block 0xf46
    prev=[0xf2b], succ=[0xf54]
    =================================
    0xf48: vf48 = ADD vf10, vf24
    0xf4b: vf4b(0x0) = CONST 
    0xf4d: MSTORE vf4b(0x0), vedc(0x4)
    0xf4e: vf4e(0x20) = CONST 
    0xf50: vf50(0x0) = CONST 
    0xf52: vf52 = SHA3 vf50(0x0), vf4e(0x20)
    0x70ee: v70ee(0xf54) = CONST 
    0x710e: JUMP v70ee(0xf54)

    Begin block 0xf54
    prev=[0xf46, 0xf54], succ=[0xf54, 0xf68]
    =================================
    0xf54_0x0: vf54_0 = PHI vf10, vf60
    0xf54_0x1: vf54_1 = PHI vf52, vf5c
    0xf56: vf56 = SLOAD vf54_1
    0xf58: MSTORE vf54_0, vf56
    0xf5a: vf5a(0x1) = CONST 
    0xf5c: vf5c = ADD vf5a(0x1), vf54_1
    0xf5e: vf5e(0x20) = CONST 
    0xf60: vf60 = ADD vf5e(0x20), vf54_0
    0xf63: vf63 = GT vf48, vf60
    0xf64: vf64(0xf54) = CONST 
    0xf67: JUMPI vf64(0xf54), vf63

    Begin block 0xf68
    prev=[0xf54], succ=[0x10b4b]
    =================================
    0xf6a: vf6a = SUB vf60, vf48
    0xf6b: vf6b(0x1f) = CONST 
    0xf6d: vf6d = AND vf6b(0x1f), vf6a
    0xf6f: vf6f = ADD vf48, vf6d
    0x7aee: v7aee(0x10b4b) = CONST 
    0x7b0e: JUMP v7aee(0x10b4b)

    Begin block 0x10b4b
    prev=[0xf68], succ=[]
    =================================
    0x10b52: RETURNPRIVATE vedbarg0, vf00, vedbarg0

    Begin block 0x10a8a
    prev=[0xedb], succ=[]
    =================================
    0x10a91: RETURNPRIVATE vedbarg0, vf00, vedbarg0

}

