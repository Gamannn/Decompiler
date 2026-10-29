// ---- Gigahorse recovered facts ----
// Contract: b05_contract_004
// Public functions (22):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   blacklist(address)  [0xf9f92be4]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   distributionFinished()  [0xc108d542]
//   fallback()  [0x00000000]
//   finishDistribution()  [0x9b1cbccc]
//   getTokenBalance(address,address)  [0xc489744b]
//   getTokens()  [0xaa6ca808]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalDistributed()  [0xefca2eed]
//   totalRemaining()  [0xd8a54360]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   value()  [0x3fa4f245]
//   withdraw()  [0x3ccfd60b]
//   withdrawForeignTokens(address)  [0xe58fc54c]
// Storage (9 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x9_0_0]
// Access-guarded functions (5):
//   burn(uint256) guarded by 0x2
//   burn(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   finishDistribution() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x3
//   withdrawForeignTokens(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x34cac]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x270ac: v270ac(0x34cac) = CONST 
    0x270cc: JUMPI v270ac(0x34cac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x356ac]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x27aac: v27aac(0x356ac) = CONST 
    0x27acc: JUMPI v27aac(0x356ac), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x360ac]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x284ac: v284ac(0x360ac) = CONST 
    0x284cc: JUMPI v284ac(0x360ac), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x36aac]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x28eac: v28eac(0x36aac) = CONST 
    0x28ecc: JUMPI v28eac(0x36aac), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x374ac]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x298ac: v298ac(0x374ac) = CONST 
    0x298cc: JUMPI v298ac(0x374ac), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x37eac]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x2a2ac: v2a2ac(0x37eac) = CONST 
    0x2a2cc: JUMPI v2a2ac(0x37eac), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x388ac]
    =================================
    0x6e: v6e(0x3ccfd60b) = CONST 
    0x73: v73 = EQ v6e(0x3ccfd60b), v35
    0x2acac: v2acac(0x388ac) = CONST 
    0x2accc: JUMPI v2acac(0x388ac), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x392ac]
    =================================
    0x79: v79(0x3fa4f245) = CONST 
    0x7e: v7e = EQ v79(0x3fa4f245), v35
    0x2b6ac: v2b6ac(0x392ac) = CONST 
    0x2b6cc: JUMPI v2b6ac(0x392ac), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x39cac]
    =================================
    0x84: v84(0x42966c68) = CONST 
    0x89: v89 = EQ v84(0x42966c68), v35
    0x2c0ac: v2c0ac(0x39cac) = CONST 
    0x2c0cc: JUMPI v2c0ac(0x39cac), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3a6ac]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x2caac: v2caac(0x3a6ac) = CONST 
    0x2cacc: JUMPI v2caac(0x3a6ac), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3b0ac]
    =================================
    0x9a: v9a(0x95d89b41) = CONST 
    0x9f: v9f = EQ v9a(0x95d89b41), v35
    0x2d4ac: v2d4ac(0x3b0ac) = CONST 
    0x2d4cc: JUMPI v2d4ac(0x3b0ac), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3baac]
    =================================
    0xa5: va5(0x9b1cbccc) = CONST 
    0xaa: vaa = EQ va5(0x9b1cbccc), v35
    0x2deac: v2deac(0x3baac) = CONST 
    0x2decc: JUMPI v2deac(0x3baac), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3c4ac]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x2e8ac: v2e8ac(0x3c4ac) = CONST 
    0x2e8cc: JUMPI v2e8ac(0x3c4ac), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3ceac]
    =================================
    0xbb: vbb(0xaa6ca808) = CONST 
    0xc0: vc0 = EQ vbb(0xaa6ca808), v35
    0x2f2ac: v2f2ac(0x3ceac) = CONST 
    0x2f2cc: JUMPI v2f2ac(0x3ceac), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3d8ac]
    =================================
    0xc6: vc6(0xc108d542) = CONST 
    0xcb: vcb = EQ vc6(0xc108d542), v35
    0x2fcac: v2fcac(0x3d8ac) = CONST 
    0x2fccc: JUMPI v2fcac(0x3d8ac), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3e2ac]
    =================================
    0xd1: vd1(0xc489744b) = CONST 
    0xd6: vd6 = EQ vd1(0xc489744b), v35
    0x306ac: v306ac(0x3e2ac) = CONST 
    0x306cc: JUMPI v306ac(0x3e2ac), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3ecac]
    =================================
    0xdc: vdc(0xd8a54360) = CONST 
    0xe1: ve1 = EQ vdc(0xd8a54360), v35
    0x310ac: v310ac(0x3ecac) = CONST 
    0x310cc: JUMPI v310ac(0x3ecac), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x3f6ac]
    =================================
    0xe7: ve7(0xdd62ed3e) = CONST 
    0xec: vec = EQ ve7(0xdd62ed3e), v35
    0x31aac: v31aac(0x3f6ac) = CONST 
    0x31acc: JUMPI v31aac(0x3f6ac), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x400ac]
    =================================
    0xf2: vf2(0xe58fc54c) = CONST 
    0xf7: vf7 = EQ vf2(0xe58fc54c), v35
    0x324ac: v324ac(0x400ac) = CONST 
    0x324cc: JUMPI v324ac(0x400ac), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x40aac]
    =================================
    0xfd: vfd(0xefca2eed) = CONST 
    0x102: v102 = EQ vfd(0xefca2eed), v35
    0x32eac: v32eac(0x40aac) = CONST 
    0x32ecc: JUMPI v32eac(0x40aac), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x414ac]
    =================================
    0x108: v108(0xf2fde38b) = CONST 
    0x10d: v10d = EQ v108(0xf2fde38b), v35
    0x338ac: v338ac(0x414ac) = CONST 
    0x338cc: JUMPI v338ac(0x414ac), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x34cac, 0x41eac]
    =================================
    0x113: v113(0xf9f92be4) = CONST 
    0x118: v118 = EQ v113(0xf9f92be4), v35
    0x342ac: v342ac(0x41eac) = CONST 
    0x342cc: JUMPI v342ac(0x41eac), v118

    Begin block 0x34cac
    prev=[0x0, 0x112], succ=[]
    =================================
    0x34ccc: v34ccc(0x11d) = CONST 
    0x34cec: CALLPRIVATE v34ccc(0x11d)

    Begin block 0x41eac
    prev=[0x112], succ=[]
    =================================
    0x41ecc: v41ecc(0x6fc) = CONST 
    0x41eec: CALLPRIVATE v41ecc(0x6fc)

    Begin block 0x414ac
    prev=[0x107], succ=[]
    =================================
    0x414cc: v414cc(0x6b9) = CONST 
    0x414ec: CALLPRIVATE v414cc(0x6b9)

    Begin block 0x40aac
    prev=[0xfc], succ=[]
    =================================
    0x40acc: v40acc(0x68e) = CONST 
    0x40aec: CALLPRIVATE v40acc(0x68e)

    Begin block 0x400ac
    prev=[0xf1], succ=[]
    =================================
    0x400cc: v400cc(0x633) = CONST 
    0x400ec: CALLPRIVATE v400cc(0x633)

    Begin block 0x3f6ac
    prev=[0xe6], succ=[]
    =================================
    0x3f6cc: v3f6cc(0x5bc) = CONST 
    0x3f6ec: CALLPRIVATE v3f6cc(0x5bc)

    Begin block 0x3ecac
    prev=[0xdb], succ=[]
    =================================
    0x3eccc: v3eccc(0x591) = CONST 
    0x3ecec: CALLPRIVATE v3eccc(0x591)

    Begin block 0x3e2ac
    prev=[0xd0], succ=[]
    =================================
    0x3e2cc: v3e2cc(0x51a) = CONST 
    0x3e2ec: CALLPRIVATE v3e2cc(0x51a)

    Begin block 0x3d8ac
    prev=[0xc5], succ=[]
    =================================
    0x3d8cc: v3d8cc(0x4eb) = CONST 
    0x3d8ec: CALLPRIVATE v3d8cc(0x4eb)

    Begin block 0x3ceac
    prev=[0xba], succ=[]
    =================================
    0x3cecc: v3cecc(0x4e1) = CONST 
    0x3ceec: CALLPRIVATE v3cecc(0x4e1)

    Begin block 0x3c4ac
    prev=[0xaf], succ=[]
    =================================
    0x3c4cc: v3c4cc(0x47c) = CONST 
    0x3c4ec: CALLPRIVATE v3c4cc(0x47c)

    Begin block 0x3baac
    prev=[0xa4], succ=[]
    =================================
    0x3bacc: v3bacc(0x44d) = CONST 
    0x3baec: CALLPRIVATE v3bacc(0x44d)

    Begin block 0x3b0ac
    prev=[0x99], succ=[]
    =================================
    0x3b0cc: v3b0cc(0x3bd) = CONST 
    0x3b0ec: CALLPRIVATE v3b0cc(0x3bd)

    Begin block 0x3a6ac
    prev=[0x8e], succ=[]
    =================================
    0x3a6cc: v3a6cc(0x366) = CONST 
    0x3a6ec: CALLPRIVATE v3a6cc(0x366)

    Begin block 0x39cac
    prev=[0x83], succ=[]
    =================================
    0x39ccc: v39ccc(0x339) = CONST 
    0x39cec: CALLPRIVATE v39ccc(0x339)

    Begin block 0x392ac
    prev=[0x78], succ=[]
    =================================
    0x392cc: v392cc(0x30e) = CONST 
    0x392ec: CALLPRIVATE v392cc(0x30e)

    Begin block 0x388ac
    prev=[0x6d], succ=[]
    =================================
    0x388cc: v388cc(0x2f7) = CONST 
    0x388ec: CALLPRIVATE v388cc(0x2f7)

    Begin block 0x37eac
    prev=[0x62], succ=[]
    =================================
    0x37ecc: v37ecc(0x2cc) = CONST 
    0x37eec: CALLPRIVATE v37ecc(0x2cc)

    Begin block 0x374ac
    prev=[0x57], succ=[]
    =================================
    0x374cc: v374cc(0x247) = CONST 
    0x374ec: CALLPRIVATE v374cc(0x247)

    Begin block 0x36aac
    prev=[0x4c], succ=[]
    =================================
    0x36acc: v36acc(0x21c) = CONST 
    0x36aec: CALLPRIVATE v36acc(0x21c)

    Begin block 0x360ac
    prev=[0x41], succ=[]
    =================================
    0x360cc: v360cc(0x1b7) = CONST 
    0x360ec: CALLPRIVATE v360cc(0x1b7)

    Begin block 0x356ac
    prev=[0xd], succ=[]
    =================================
    0x356cc: v356cc(0x127) = CONST 
    0x356ec: CALLPRIVATE v356cc(0x127)

}

function fallback()() public {
    Begin block 0x11d
    prev=[], succ=[0x125]
    =================================
    0x11e: v11e(0x125) = CONST 
    0x121: v121(0x757) = CONST 
    0x124: CALLPRIVATE v121(0x757), v11e(0x125)

    Begin block 0x125
    prev=[0x11d], succ=[]
    =================================
    0x126: STOP 

}

function name()() public {
    Begin block 0x127
    prev=[], succ=[0x12f, 0x133]
    =================================
    0x128: v128 = CALLVALUE 
    0x12a: v12a = ISZERO v128
    0x12b: v12b(0x133) = CONST 
    0x12e: JUMPI v12b(0x133), v12a

    Begin block 0x12f
    prev=[0x127], succ=[]
    =================================
    0x12f: v12f(0x0) = CONST 
    0x132: REVERT v12f(0x0), v12f(0x0)

    Begin block 0x133
    prev=[0x127], succ=[0x8d3]
    =================================
    0x135: v135(0x13c) = CONST 
    0x138: v138(0x8d3) = CONST 
    0x13b: JUMP v138(0x8d3)

    Begin block 0x8d3
    prev=[0x133], succ=[0x13c]
    =================================
    0x8d4: v8d4(0x40) = CONST 
    0x8d7: v8d7 = MLOAD v8d4(0x40)
    0x8da: v8da = ADD v8d7, v8d4(0x40)
    0x8db: v8db(0x40) = CONST 
    0x8dd: MSTORE v8db(0x40), v8da
    0x8df: v8df(0x16) = CONST 
    0x8e2: MSTORE v8d7, v8df(0x16)
    0x8e3: v8e3(0x20) = CONST 
    0x8e5: v8e5 = ADD v8e3(0x20), v8d7
    0x8e6: v8e6(0x536368726f64696e6765724571756174696f6e4e657400000000000000000000) = CONST 
    0x908: MSTORE v8e5, v8e6(0x536368726f64696e6765724571756174696f6e4e657400000000000000000000)
    0x90b: JUMP v135(0x13c)

    Begin block 0x13c
    prev=[0x8d3], succ=[0x161]
    =================================
    0x13d: v13d(0x40) = CONST 
    0x13f: v13f = MLOAD v13d(0x40)
    0x142: v142(0x20) = CONST 
    0x144: v144 = ADD v142(0x20), v13f
    0x147: v147 = SUB v144, v13f
    0x149: MSTORE v13f, v147
    0x14d: v14d = MLOAD v8d7
    0x14f: MSTORE v144, v14d
    0x150: v150(0x20) = CONST 
    0x152: v152 = ADD v150(0x20), v144
    0x156: v156 = MLOAD v8d7
    0x158: v158(0x20) = CONST 
    0x15a: v15a = ADD v158(0x20), v8d7
    0x15f: v15f(0x0) = CONST 
    0x37bc: v37bc(0x161) = CONST 
    0x37dc: JUMP v37bc(0x161)

    Begin block 0x161
    prev=[0x13c, 0x16a], succ=[0x16a, 0x17c]
    =================================
    0x161_0x0: v161_0 = PHI v15f(0x0), v175
    0x164: v164 = LT v161_0, v156
    0x165: v165 = ISZERO v164
    0x166: v166(0x17c) = CONST 
    0x169: JUMPI v166(0x17c), v165

    Begin block 0x16a
    prev=[0x161], succ=[0x161]
    =================================
    0x16a_0x0: v16a_0 = PHI v15f(0x0), v175
    0x16c: v16c = ADD v15a, v16a_0
    0x16d: v16d = MLOAD v16c
    0x170: v170 = ADD v152, v16a_0
    0x171: MSTORE v170, v16d
    0x172: v172(0x20) = CONST 
    0x175: v175 = ADD v16a_0, v172(0x20)
    0x178: v178(0x161) = CONST 
    0x17b: JUMP v178(0x161)

    Begin block 0x17c
    prev=[0x161], succ=[0x190, 0x1a9]
    =================================
    0x185: v185 = ADD v156, v152
    0x187: v187(0x1f) = CONST 
    0x189: v189 = AND v187(0x1f), v156
    0x18b: v18b = ISZERO v189
    0x18c: v18c(0x1a9) = CONST 
    0x18f: JUMPI v18c(0x1a9), v18b

    Begin block 0x190
    prev=[0x17c], succ=[0x1a9]
    =================================
    0x192: v192 = SUB v185, v189
    0x194: v194 = MLOAD v192
    0x195: v195(0x1) = CONST 
    0x198: v198(0x20) = CONST 
    0x19a: v19a = SUB v198(0x20), v189
    0x19b: v19b(0x100) = CONST 
    0x19e: v19e = EXP v19b(0x100), v19a
    0x19f: v19f = SUB v19e, v195(0x1)
    0x1a0: v1a0 = NOT v19f
    0x1a1: v1a1 = AND v1a0, v194
    0x1a3: MSTORE v192, v1a1
    0x1a4: v1a4(0x20) = CONST 
    0x1a6: v1a6 = ADD v1a4(0x20), v192
    0x41bc: v41bc(0x1a9) = CONST 
    0x41dc: JUMP v41bc(0x1a9)

    Begin block 0x1a9
    prev=[0x17c, 0x190], succ=[]
    =================================
    0x1a9_0x1: v1a9_1 = PHI v185, v1a6
    0x1af: v1af(0x40) = CONST 
    0x1b1: v1b1 = MLOAD v1af(0x40)
    0x1b4: v1b4 = SUB v1a9_1, v1b1
    0x1b6: RETURN v1b1, v1b4

}

function 0x188c(v188carg0, v188carg1) private {
    Begin block 0x188c
    prev=[], succ=[0x18e4, 0x18e8]
    =================================
    0x188d: v188d(0x1) = CONST 
    0x188f: v188f(0x0) = CONST 
    0x1892: v1892 = SLOAD v188d(0x1)
    0x1894: v1894(0x100) = CONST 
    0x1897: v1897(0x1) = EXP v1894(0x100), v188f(0x0)
    0x1899: v1899 = DIV v1892, v1897(0x1)
    0x189a: v189a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18af: v18af = AND v189a(0xffffffffffffffffffffffffffffffffffffffff), v1899
    0x18b0: v18b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c5: v18c5 = AND v18b0(0xffffffffffffffffffffffffffffffffffffffff), v18af
    0x18c6: v18c6 = CALLER 
    0x18c7: v18c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18dc: v18dc = AND v18c7(0xffffffffffffffffffffffffffffffffffffffff), v18c6
    0x18dd: v18dd = EQ v18dc, v18c5
    0x18de: v18de = ISZERO v18dd
    0x18df: v18df = ISZERO v18de
    0x18e0: v18e0(0x18e8) = CONST 
    0x18e3: JUMPI v18e0(0x18e8), v18df

    Begin block 0x18e4
    prev=[0x188c], succ=[]
    =================================
    0x18e4: v18e4(0x0) = CONST 
    0x18e7: REVERT v18e4(0x0), v18e4(0x0)

    Begin block 0x18e8
    prev=[0x188c], succ=[0x191f, 0x137fd]
    =================================
    0x18e9: v18e9(0x0) = CONST 
    0x18eb: v18eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1900: v1900(0x0) = AND v18eb(0xffffffffffffffffffffffffffffffffffffffff), v18e9(0x0)
    0x1902: v1902(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1917: v1917 = AND v1902(0xffffffffffffffffffffffffffffffffffffffff), v188carg0
    0x1918: v1918 = EQ v1917, v1900(0x0)
    0x1919: v1919 = ISZERO v1918
    0x191a: v191a = ISZERO v1919
    0x191b: v191b(0x137fd) = CONST 
    0x191e: JUMPI v191b(0x137fd), v191a

    Begin block 0x191f
    prev=[0x18e8], succ=[0x13844]
    =================================
    0x1920: v1920(0x1) = CONST 
    0x1922: v1922(0x0) = CONST 
    0x1924: v1924(0x100) = CONST 
    0x1927: v1927(0x1) = EXP v1924(0x100), v1922(0x0)
    0x1929: v1929 = SLOAD v1920(0x1)
    0x192b: v192b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1940: v1940(0xffffffffffffffffffffffffffffffffffffffff) = MUL v192b(0xffffffffffffffffffffffffffffffffffffffff), v1927(0x1)
    0x1941: v1941(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1940(0xffffffffffffffffffffffffffffffffffffffff)
    0x1942: v1942 = AND v1941(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1929
    0x1945: v1945(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195a: v195a = AND v1945(0xffffffffffffffffffffffffffffffffffffffff), v188carg0
    0x195b: v195b = MUL v195a, v1927(0x1)
    0x195c: v195c = OR v195b, v1942
    0x195e: SSTORE v1920(0x1), v195c
    0x91bc: v91bc(0x13844) = CONST 
    0x91dc: JUMP v91bc(0x13844)

    Begin block 0x13844
    prev=[0x191f], succ=[]
    =================================
    0x13846: RETURNPRIVATE v188carg1

    Begin block 0x137fd
    prev=[0x18e8], succ=[]
    =================================
    0x137ff: RETURNPRIVATE v188carg1

}

function 0x1b45(v1b45arg0, v1b45arg1, v1b45arg2) private {
    Begin block 0x1b45
    prev=[], succ=[0x1b57, 0x1b66]
    =================================
    0x1b46: v1b46(0x0) = CONST 
    0x1b4b: v1b4b = MUL v1b45arg1, v1b45arg0
    0x1b4e: v1b4e(0x0) = CONST 
    0x1b51: v1b51 = EQ v1b45arg1, v1b4e(0x0)
    0x1b53: v1b53(0x1b66) = CONST 
    0x1b56: JUMPI v1b53(0x1b66), v1b51

    Begin block 0x1b57
    prev=[0x1b45], succ=[0x1b62, 0x1b63]
    =================================
    0x1b5c: v1b5c = ISZERO v1b45arg1
    0x1b5d: v1b5d = ISZERO v1b5c
    0x1b5e: v1b5e(0x1b63) = CONST 
    0x1b61: JUMPI v1b5e(0x1b63), v1b5d

    Begin block 0x1b62
    prev=[0x1b57], succ=[]
    =================================
    0x1b62: THROW 

    Begin block 0x1b63
    prev=[0x1b57], succ=[0x1b66]
    =================================
    0x1b64: v1b64 = DIV v1b4b, v1b45arg1
    0x1b65: v1b65 = EQ v1b64, v1b45arg0
    0x9bbc: v9bbc(0x1b66) = CONST 
    0x9bdc: JUMP v9bbc(0x1b66)

    Begin block 0x1b66
    prev=[0x1b45, 0x1b63], succ=[0x1b6d, 0x1b6e]
    =================================
    0x1b66_0x0: v1b66_0 = PHI v1b51, v1b65
    0x1b67: v1b67 = ISZERO v1b66_0
    0x1b68: v1b68 = ISZERO v1b67
    0x1b69: v1b69(0x1b6e) = CONST 
    0x1b6c: JUMPI v1b69(0x1b6e), v1b68

    Begin block 0x1b6d
    prev=[0x1b66], succ=[]
    =================================
    0x1b6d: THROW 

    Begin block 0x1b6e
    prev=[0x1b66], succ=[]
    =================================
    0x1b77: RETURNPRIVATE v1b45arg2, v1b4b

}

function approve(address,uint256)() public {
    Begin block 0x1b7
    prev=[], succ=[0x1bf, 0x1c3]
    =================================
    0x1b8: v1b8 = CALLVALUE 
    0x1ba: v1ba = ISZERO v1b8
    0x1bb: v1bb(0x1c3) = CONST 
    0x1be: JUMPI v1bb(0x1c3), v1ba

    Begin block 0x1bf
    prev=[0x1b7], succ=[]
    =================================
    0x1bf: v1bf(0x0) = CONST 
    0x1c2: REVERT v1bf(0x0), v1bf(0x0)

    Begin block 0x1c3
    prev=[0x1b7], succ=[0x202]
    =================================
    0x1c5: v1c5(0x202) = CONST 
    0x1c8: v1c8(0x4) = CONST 
    0x1cb: v1cb = CALLDATASIZE 
    0x1cc: v1cc = SUB v1cb, v1c8(0x4)
    0x1ce: v1ce = ADD v1c8(0x4), v1cc
    0x1d2: v1d2 = CALLDATALOAD v1c8(0x4)
    0x1d3: v1d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e8: v1e8 = AND v1d3(0xffffffffffffffffffffffffffffffffffffffff), v1d2
    0x1ea: v1ea(0x20) = CONST 
    0x1ec: v1ec(0x24) = ADD v1ea(0x20), v1c8(0x4)
    0x1f2: v1f2 = CALLDATALOAD v1ec(0x24)
    0x1f4: v1f4(0x20) = CONST 
    0x1f6: v1f6(0x44) = ADD v1f4(0x20), v1ec(0x24)
    0x1fe: v1fe(0x90c) = CONST 
    0x201: v201_0 = CALLPRIVATE v1fe(0x90c), v1f2, v1e8, v1c5(0x202)

    Begin block 0x202
    prev=[0x1c3], succ=[]
    =================================
    0x203: v203(0x40) = CONST 
    0x205: v205 = MLOAD v203(0x40)
    0x208: v208 = ISZERO v201_0
    0x209: v209 = ISZERO v208
    0x20a: v20a = ISZERO v209
    0x20b: v20b = ISZERO v20a
    0x20d: MSTORE v205, v20b
    0x20e: v20e(0x20) = CONST 
    0x210: v210 = ADD v20e(0x20), v205
    0x214: v214(0x40) = CONST 
    0x216: v216 = MLOAD v214(0x40)
    0x219: v219 = SUB v210, v216
    0x21b: RETURN v216, v219

}

function 0x1b78(v1b78arg0, v1b78arg1, v1b78arg2) private {
    Begin block 0x1b78
    prev=[], succ=[0x1b85, 0x1b86]
    =================================
    0x1b79: v1b79(0x0) = CONST 
    0x1b7d: v1b7d = GT v1b78arg0, v1b78arg1
    0x1b7e: v1b7e = ISZERO v1b7d
    0x1b7f: v1b7f = ISZERO v1b7e
    0x1b80: v1b80 = ISZERO v1b7f
    0x1b81: v1b81(0x1b86) = CONST 
    0x1b84: JUMPI v1b81(0x1b86), v1b80

    Begin block 0x1b85
    prev=[0x1b78], succ=[]
    =================================
    0x1b85: THROW 

    Begin block 0x1b86
    prev=[0x1b78], succ=[]
    =================================
    0x1b89: v1b89 = SUB v1b78arg1, v1b78arg0
    0x1b90: RETURNPRIVATE v1b78arg2, v1b89

}

function 0x1b91(v1b91arg0, v1b91arg1, v1b91arg2) private {
    Begin block 0x1b91
    prev=[], succ=[0x1ba4, 0x1ba5]
    =================================
    0x1b92: v1b92(0x0) = CONST 
    0x1b97: v1b97 = ADD v1b91arg1, v1b91arg0
    0x1b9c: v1b9c = LT v1b97, v1b91arg1
    0x1b9d: v1b9d = ISZERO v1b9c
    0x1b9e: v1b9e = ISZERO v1b9d
    0x1b9f: v1b9f = ISZERO v1b9e
    0x1ba0: v1ba0(0x1ba5) = CONST 
    0x1ba3: JUMPI v1ba0(0x1ba5), v1b9f

    Begin block 0x1ba4
    prev=[0x1b91], succ=[]
    =================================
    0x1ba4: THROW 

    Begin block 0x1ba5
    prev=[0x1b91], succ=[]
    =================================
    0x1bae: RETURNPRIVATE v1b91arg2, v1b97

}

function totalSupply()() public {
    Begin block 0x21c
    prev=[], succ=[0x224, 0x228]
    =================================
    0x21d: v21d = CALLVALUE 
    0x21f: v21f = ISZERO v21d
    0x220: v220(0x228) = CONST 
    0x223: JUMPI v220(0x228), v21f

    Begin block 0x224
    prev=[0x21c], succ=[]
    =================================
    0x224: v224(0x0) = CONST 
    0x227: REVERT v224(0x0), v224(0x0)

    Begin block 0x228
    prev=[0x21c], succ=[0xa9a]
    =================================
    0x22a: v22a(0x231) = CONST 
    0x22d: v22d(0xa9a) = CONST 
    0x230: JUMP v22d(0xa9a)

    Begin block 0xa9a
    prev=[0x228], succ=[0x231]
    =================================
    0xa9b: va9b(0x5) = CONST 
    0xa9d: va9d = SLOAD va9b(0x5)
    0xa9f: JUMP v22a(0x231)

    Begin block 0x231
    prev=[0xa9a], succ=[]
    =================================
    0x232: v232(0x40) = CONST 
    0x234: v234 = MLOAD v232(0x40)
    0x238: MSTORE v234, va9d
    0x239: v239(0x20) = CONST 
    0x23b: v23b = ADD v239(0x20), v234
    0x23f: v23f(0x40) = CONST 
    0x241: v241 = MLOAD v23f(0x40)
    0x244: v244 = SUB v23b, v241
    0x246: RETURN v241, v244

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x247
    prev=[], succ=[0x24f, 0x253]
    =================================
    0x248: v248 = CALLVALUE 
    0x24a: v24a = ISZERO v248
    0x24b: v24b(0x253) = CONST 
    0x24e: JUMPI v24b(0x253), v24a

    Begin block 0x24f
    prev=[0x247], succ=[]
    =================================
    0x24f: v24f(0x0) = CONST 
    0x252: REVERT v24f(0x0), v24f(0x0)

    Begin block 0x253
    prev=[0x247], succ=[0xaa0]
    =================================
    0x255: v255(0x2b2) = CONST 
    0x258: v258(0x4) = CONST 
    0x25b: v25b = CALLDATASIZE 
    0x25c: v25c = SUB v25b, v258(0x4)
    0x25e: v25e = ADD v258(0x4), v25c
    0x262: v262 = CALLDATALOAD v258(0x4)
    0x263: v263(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x278: v278 = AND v263(0xffffffffffffffffffffffffffffffffffffffff), v262
    0x27a: v27a(0x20) = CONST 
    0x27c: v27c(0x24) = ADD v27a(0x20), v258(0x4)
    0x282: v282 = CALLDATALOAD v27c(0x24)
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298: v298 = AND v283(0xffffffffffffffffffffffffffffffffffffffff), v282
    0x29a: v29a(0x20) = CONST 
    0x29c: v29c(0x44) = ADD v29a(0x20), v27c(0x24)
    0x2a2: v2a2 = CALLDATALOAD v29c(0x44)
    0x2a4: v2a4(0x20) = CONST 
    0x2a6: v2a6(0x64) = ADD v2a4(0x20), v29c(0x44)
    0x2ae: v2ae(0xaa0) = CONST 
    0x2b1: JUMP v2ae(0xaa0)

    Begin block 0xaa0
    prev=[0x253], succ=[0xab6, 0xab7]
    =================================
    0xaa1: vaa1(0x0) = CONST 
    0xaa3: vaa3(0x60) = CONST 
    0xaa5: vaa5(0x4) = CONST 
    0xaa8: vaa8(0x64) = ADD vaa3(0x60), vaa5(0x4)
    0xaa9: vaa9(0x0) = CONST 
    0xaab: vaab = CALLDATASIZE 
    0xaae: vaae = LT vaab, vaa8(0x64)
    0xaaf: vaaf = ISZERO vaae
    0xab0: vab0 = ISZERO vaaf
    0xab1: vab1 = ISZERO vab0
    0xab2: vab2(0xab7) = CONST 
    0xab5: JUMPI vab2(0xab7), vab1

    Begin block 0xab6
    prev=[0xaa0], succ=[]
    =================================
    0xab6: THROW 

    Begin block 0xab7
    prev=[0xaa0], succ=[0xaef, 0xaf3]
    =================================
    0xab8: vab8(0x0) = CONST 
    0xaba: vaba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xacf: vacf(0x0) = AND vaba(0xffffffffffffffffffffffffffffffffffffffff), vab8(0x0)
    0xad1: vad1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae6: vae6 = AND vad1(0xffffffffffffffffffffffffffffffffffffffff), v298
    0xae7: vae7 = EQ vae6, vacf(0x0)
    0xae8: vae8 = ISZERO vae7
    0xae9: vae9 = ISZERO vae8
    0xaea: vaea = ISZERO vae9
    0xaeb: vaeb(0xaf3) = CONST 
    0xaee: JUMPI vaeb(0xaf3), vaea

    Begin block 0xaef
    prev=[0xab7], succ=[]
    =================================
    0xaef: vaef(0x0) = CONST 
    0xaf2: REVERT vaef(0x0), vaef(0x0)

    Begin block 0xaf3
    prev=[0xab7], succ=[0xb3d, 0xb41]
    =================================
    0xaf4: vaf4(0x2) = CONST 
    0xaf6: vaf6(0x0) = CONST 
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0e: vb0e = AND vaf9(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xb0f: vb0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb24: vb24 = AND vb0f(0xffffffffffffffffffffffffffffffffffffffff), vb0e
    0xb26: MSTORE vaf6(0x0), vb24
    0xb27: vb27(0x20) = CONST 
    0xb29: vb29(0x20) = ADD vb27(0x20), vaf6(0x0)
    0xb2c: MSTORE vb29(0x20), vaf4(0x2)
    0xb2d: vb2d(0x20) = CONST 
    0xb2f: vb2f(0x40) = ADD vb2d(0x20), vb29(0x20)
    0xb30: vb30(0x0) = CONST 
    0xb32: vb32 = SHA3 vb30(0x0), vb2f(0x40)
    0xb33: vb33 = SLOAD vb32
    0xb35: vb35 = GT v2a2, vb33
    0xb36: vb36 = ISZERO vb35
    0xb37: vb37 = ISZERO vb36
    0xb38: vb38 = ISZERO vb37
    0xb39: vb39(0xb41) = CONST 
    0xb3c: JUMPI vb39(0xb41), vb38

    Begin block 0xb3d
    prev=[0xaf3], succ=[]
    =================================
    0xb3d: vb3d(0x0) = CONST 
    0xb40: REVERT vb3d(0x0), vb3d(0x0)

    Begin block 0xb41
    prev=[0xaf3], succ=[0xbc8, 0xbcc]
    =================================
    0xb42: vb42(0x3) = CONST 
    0xb44: vb44(0x0) = CONST 
    0xb47: vb47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5c: vb5c = AND vb47(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72 = AND vb5d(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb74: MSTORE vb44(0x0), vb72
    0xb75: vb75(0x20) = CONST 
    0xb77: vb77(0x20) = ADD vb75(0x20), vb44(0x0)
    0xb7a: MSTORE vb77(0x20), vb42(0x3)
    0xb7b: vb7b(0x20) = CONST 
    0xb7d: vb7d(0x40) = ADD vb7b(0x20), vb77(0x20)
    0xb7e: vb7e(0x0) = CONST 
    0xb80: vb80 = SHA3 vb7e(0x0), vb7d(0x40)
    0xb81: vb81(0x0) = CONST 
    0xb83: vb83 = CALLER 
    0xb84: vb84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb99: vb99 = AND vb84(0xffffffffffffffffffffffffffffffffffffffff), vb83
    0xb9a: vb9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbaf: vbaf = AND vb9a(0xffffffffffffffffffffffffffffffffffffffff), vb99
    0xbb1: MSTORE vb81(0x0), vbaf
    0xbb2: vbb2(0x20) = CONST 
    0xbb4: vbb4(0x20) = ADD vbb2(0x20), vb81(0x0)
    0xbb7: MSTORE vbb4(0x20), vb80
    0xbb8: vbb8(0x20) = CONST 
    0xbba: vbba(0x40) = ADD vbb8(0x20), vbb4(0x20)
    0xbbb: vbbb(0x0) = CONST 
    0xbbd: vbbd = SHA3 vbbb(0x0), vbba(0x40)
    0xbbe: vbbe = SLOAD vbbd
    0xbc0: vbc0 = GT v2a2, vbbe
    0xbc1: vbc1 = ISZERO vbc0
    0xbc2: vbc2 = ISZERO vbc1
    0xbc3: vbc3 = ISZERO vbc2
    0xbc4: vbc4(0xbcc) = CONST 
    0xbc7: JUMPI vbc4(0xbcc), vbc3

    Begin block 0xbc8
    prev=[0xb41], succ=[]
    =================================
    0xbc8: vbc8(0x0) = CONST 
    0xbcb: REVERT vbc8(0x0), vbc8(0x0)

    Begin block 0xbcc
    prev=[0xb41], succ=[0xc1e]
    =================================
    0xbcd: vbcd(0xc1e) = CONST 
    0xbd1: vbd1(0x2) = CONST 
    0xbd3: vbd3(0x0) = CONST 
    0xbd6: vbd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbeb: vbeb = AND vbd6(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xbec: vbec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc01: vc01 = AND vbec(0xffffffffffffffffffffffffffffffffffffffff), vbeb
    0xc03: MSTORE vbd3(0x0), vc01
    0xc04: vc04(0x20) = CONST 
    0xc06: vc06(0x20) = ADD vc04(0x20), vbd3(0x0)
    0xc09: MSTORE vc06(0x20), vbd1(0x2)
    0xc0a: vc0a(0x20) = CONST 
    0xc0c: vc0c(0x40) = ADD vc0a(0x20), vc06(0x20)
    0xc0d: vc0d(0x0) = CONST 
    0xc0f: vc0f = SHA3 vc0d(0x0), vc0c(0x40)
    0xc10: vc10 = SLOAD vc0f
    0xc11: vc11(0x1b78) = CONST 
    0xc17: vc17(0xffffffff) = CONST 
    0xc1c: vc1c(0x1b78) = AND vc17(0xffffffff), vc11(0x1b78)
    0xc1d: vc1d_0 = CALLPRIVATE vc1c(0x1b78), v2a2, vc10, vbcd(0xc1e)

    Begin block 0xc1e
    prev=[0xbcc], succ=[0xcf0]
    =================================
    0xc1f: vc1f(0x2) = CONST 
    0xc21: vc21(0x0) = CONST 
    0xc24: vc24(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc39: vc39 = AND vc24(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xc3a: vc3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4f: vc4f = AND vc3a(0xffffffffffffffffffffffffffffffffffffffff), vc39
    0xc51: MSTORE vc21(0x0), vc4f
    0xc52: vc52(0x20) = CONST 
    0xc54: vc54(0x20) = ADD vc52(0x20), vc21(0x0)
    0xc57: MSTORE vc54(0x20), vc1f(0x2)
    0xc58: vc58(0x20) = CONST 
    0xc5a: vc5a(0x40) = ADD vc58(0x20), vc54(0x20)
    0xc5b: vc5b(0x0) = CONST 
    0xc5d: vc5d = SHA3 vc5b(0x0), vc5a(0x40)
    0xc60: SSTORE vc5d, vc1d_0
    0xc62: vc62(0xcf0) = CONST 
    0xc66: vc66(0x3) = CONST 
    0xc68: vc68(0x0) = CONST 
    0xc6b: vc6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc80: vc80 = AND vc6b(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xc81: vc81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc96: vc96 = AND vc81(0xffffffffffffffffffffffffffffffffffffffff), vc80
    0xc98: MSTORE vc68(0x0), vc96
    0xc99: vc99(0x20) = CONST 
    0xc9b: vc9b(0x20) = ADD vc99(0x20), vc68(0x0)
    0xc9e: MSTORE vc9b(0x20), vc66(0x3)
    0xc9f: vc9f(0x20) = CONST 
    0xca1: vca1(0x40) = ADD vc9f(0x20), vc9b(0x20)
    0xca2: vca2(0x0) = CONST 
    0xca4: vca4 = SHA3 vca2(0x0), vca1(0x40)
    0xca5: vca5(0x0) = CONST 
    0xca7: vca7 = CALLER 
    0xca8: vca8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbd: vcbd = AND vca8(0xffffffffffffffffffffffffffffffffffffffff), vca7
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd3: vcd3 = AND vcbe(0xffffffffffffffffffffffffffffffffffffffff), vcbd
    0xcd5: MSTORE vca5(0x0), vcd3
    0xcd6: vcd6(0x20) = CONST 
    0xcd8: vcd8(0x20) = ADD vcd6(0x20), vca5(0x0)
    0xcdb: MSTORE vcd8(0x20), vca4
    0xcdc: vcdc(0x20) = CONST 
    0xcde: vcde(0x40) = ADD vcdc(0x20), vcd8(0x20)
    0xcdf: vcdf(0x0) = CONST 
    0xce1: vce1 = SHA3 vcdf(0x0), vcde(0x40)
    0xce2: vce2 = SLOAD vce1
    0xce3: vce3(0x1b78) = CONST 
    0xce9: vce9(0xffffffff) = CONST 
    0xcee: vcee(0x1b78) = AND vce9(0xffffffff), vce3(0x1b78)
    0xcef: vcef_0 = CALLPRIVATE vcee(0x1b78), v2a2, vce2, vc62(0xcf0)

    Begin block 0xcf0
    prev=[0xc1e], succ=[0xdc2]
    =================================
    0xcf1: vcf1(0x3) = CONST 
    0xcf3: vcf3(0x0) = CONST 
    0xcf6: vcf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0b: vd0b = AND vcf6(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xd0c: vd0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd21: vd21 = AND vd0c(0xffffffffffffffffffffffffffffffffffffffff), vd0b
    0xd23: MSTORE vcf3(0x0), vd21
    0xd24: vd24(0x20) = CONST 
    0xd26: vd26(0x20) = ADD vd24(0x20), vcf3(0x0)
    0xd29: MSTORE vd26(0x20), vcf1(0x3)
    0xd2a: vd2a(0x20) = CONST 
    0xd2c: vd2c(0x40) = ADD vd2a(0x20), vd26(0x20)
    0xd2d: vd2d(0x0) = CONST 
    0xd2f: vd2f = SHA3 vd2d(0x0), vd2c(0x40)
    0xd30: vd30(0x0) = CONST 
    0xd32: vd32 = CALLER 
    0xd33: vd33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd48: vd48 = AND vd33(0xffffffffffffffffffffffffffffffffffffffff), vd32
    0xd49: vd49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5e: vd5e = AND vd49(0xffffffffffffffffffffffffffffffffffffffff), vd48
    0xd60: MSTORE vd30(0x0), vd5e
    0xd61: vd61(0x20) = CONST 
    0xd63: vd63(0x20) = ADD vd61(0x20), vd30(0x0)
    0xd66: MSTORE vd63(0x20), vd2f
    0xd67: vd67(0x20) = CONST 
    0xd69: vd69(0x40) = ADD vd67(0x20), vd63(0x20)
    0xd6a: vd6a(0x0) = CONST 
    0xd6c: vd6c = SHA3 vd6a(0x0), vd69(0x40)
    0xd6f: SSTORE vd6c, vcef_0
    0xd71: vd71(0xdc2) = CONST 
    0xd75: vd75(0x2) = CONST 
    0xd77: vd77(0x0) = CONST 
    0xd7a: vd7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8f: vd8f = AND vd7a(0xffffffffffffffffffffffffffffffffffffffff), v298
    0xd90: vd90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda5: vda5 = AND vd90(0xffffffffffffffffffffffffffffffffffffffff), vd8f
    0xda7: MSTORE vd77(0x0), vda5
    0xda8: vda8(0x20) = CONST 
    0xdaa: vdaa(0x20) = ADD vda8(0x20), vd77(0x0)
    0xdad: MSTORE vdaa(0x20), vd75(0x2)
    0xdae: vdae(0x20) = CONST 
    0xdb0: vdb0(0x40) = ADD vdae(0x20), vdaa(0x20)
    0xdb1: vdb1(0x0) = CONST 
    0xdb3: vdb3 = SHA3 vdb1(0x0), vdb0(0x40)
    0xdb4: vdb4 = SLOAD vdb3
    0xdb5: vdb5(0x1b91) = CONST 
    0xdbb: vdbb(0xffffffff) = CONST 
    0xdc0: vdc0(0x1b91) = AND vdbb(0xffffffff), vdb5(0x1b91)
    0xdc1: vdc1_0 = CALLPRIVATE vdc0(0x1b91), v2a2, vdb4, vd71(0xdc2)

    Begin block 0xdc2
    prev=[0xcf0], succ=[0x2b2]
    =================================
    0xdc3: vdc3(0x2) = CONST 
    0xdc5: vdc5(0x0) = CONST 
    0xdc8: vdc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddd: vddd = AND vdc8(0xffffffffffffffffffffffffffffffffffffffff), v298
    0xdde: vdde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf3: vdf3 = AND vdde(0xffffffffffffffffffffffffffffffffffffffff), vddd
    0xdf5: MSTORE vdc5(0x0), vdf3
    0xdf6: vdf6(0x20) = CONST 
    0xdf8: vdf8(0x20) = ADD vdf6(0x20), vdc5(0x0)
    0xdfb: MSTORE vdf8(0x20), vdc3(0x2)
    0xdfc: vdfc(0x20) = CONST 
    0xdfe: vdfe(0x40) = ADD vdfc(0x20), vdf8(0x20)
    0xdff: vdff(0x0) = CONST 
    0xe01: ve01 = SHA3 vdff(0x0), vdfe(0x40)
    0xe04: SSTORE ve01, vdc1_0
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1c: ve1c = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), v298
    0xe1e: ve1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe33: ve33 = AND ve1e(0xffffffffffffffffffffffffffffffffffffffff), v278
    0xe34: ve34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xe56: ve56(0x40) = CONST 
    0xe58: ve58 = MLOAD ve56(0x40)
    0xe5c: MSTORE ve58, v2a2
    0xe5d: ve5d(0x20) = CONST 
    0xe5f: ve5f = ADD ve5d(0x20), ve58
    0xe63: ve63(0x40) = CONST 
    0xe65: ve65 = MLOAD ve63(0x40)
    0xe68: ve68 = SUB ve5f, ve65
    0xe6a: LOG3 ve65, ve68, ve34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve33, ve1c
    0xe6b: ve6b(0x1) = CONST 
    0xe75: JUMP v255(0x2b2)

    Begin block 0x2b2
    prev=[0xdc2], succ=[]
    =================================
    0x2b3: v2b3(0x40) = CONST 
    0x2b5: v2b5 = MLOAD v2b3(0x40)
    0x2b8: v2b8 = ISZERO ve6b(0x1)
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba = ISZERO v2b9
    0x2bb: v2bb = ISZERO v2ba
    0x2bd: MSTORE v2b5, v2bb
    0x2be: v2be(0x20) = CONST 
    0x2c0: v2c0 = ADD v2be(0x20), v2b5
    0x2c4: v2c4(0x40) = CONST 
    0x2c6: v2c6 = MLOAD v2c4(0x40)
    0x2c9: v2c9 = SUB v2c0, v2c6
    0x2cb: RETURN v2c6, v2c9

}

function decimals()() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cc], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cc], succ=[0xe76]
    =================================
    0x2da: v2da(0x2e1) = CONST 
    0x2dd: v2dd(0xe76) = CONST 
    0x2e0: JUMP v2dd(0xe76)

    Begin block 0xe76
    prev=[0x2d8], succ=[0x2e1]
    =================================
    0xe77: ve77(0x12) = CONST 
    0xe7a: JUMP v2da(0x2e1)

    Begin block 0x2e1
    prev=[0xe76], succ=[]
    =================================
    0x2e2: v2e2(0x40) = CONST 
    0x2e4: v2e4 = MLOAD v2e2(0x40)
    0x2e8: MSTORE v2e4, ve77(0x12)
    0x2e9: v2e9(0x20) = CONST 
    0x2eb: v2eb = ADD v2e9(0x20), v2e4
    0x2ef: v2ef(0x40) = CONST 
    0x2f1: v2f1 = MLOAD v2ef(0x40)
    0x2f4: v2f4 = SUB v2eb, v2f1
    0x2f6: RETURN v2f1, v2f4

}

function withdraw()() public {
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
    prev=[0x2f7], succ=[0x30c]
    =================================
    0x305: v305(0x30c) = CONST 
    0x308: v308(0xe7b) = CONST 
    0x30b: CALLPRIVATE v308(0xe7b), v305(0x30c)

    Begin block 0x30c
    prev=[0x303], succ=[]
    =================================
    0x30d: STOP 

}

function value()() public {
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
    prev=[0x30e], succ=[0xf5f]
    =================================
    0x31c: v31c(0x323) = CONST 
    0x31f: v31f(0xf5f) = CONST 
    0x322: JUMP v31f(0xf5f)

    Begin block 0xf5f
    prev=[0x31a], succ=[0x323]
    =================================
    0xf60: vf60(0x8) = CONST 
    0xf62: vf62 = SLOAD vf60(0x8)
    0xf64: JUMP v31c(0x323)

    Begin block 0x323
    prev=[0xf5f], succ=[]
    =================================
    0x324: v324(0x40) = CONST 
    0x326: v326 = MLOAD v324(0x40)
    0x32a: MSTORE v326, vf62
    0x32b: v32b(0x20) = CONST 
    0x32d: v32d = ADD v32b(0x20), v326
    0x331: v331(0x40) = CONST 
    0x333: v333 = MLOAD v331(0x40)
    0x336: v336 = SUB v32d, v333
    0x338: RETURN v333, v336

}

function burn(uint256)() public {
    Begin block 0x339
    prev=[], succ=[0x341, 0x345]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33c: v33c = ISZERO v33a
    0x33d: v33d(0x345) = CONST 
    0x340: JUMPI v33d(0x345), v33c

    Begin block 0x341
    prev=[0x339], succ=[]
    =================================
    0x341: v341(0x0) = CONST 
    0x344: REVERT v341(0x0), v341(0x0)

    Begin block 0x345
    prev=[0x339], succ=[0xf65]
    =================================
    0x347: v347(0x364) = CONST 
    0x34a: v34a(0x4) = CONST 
    0x34d: v34d = CALLDATASIZE 
    0x34e: v34e = SUB v34d, v34a(0x4)
    0x350: v350 = ADD v34a(0x4), v34e
    0x354: v354 = CALLDATALOAD v34a(0x4)
    0x356: v356(0x20) = CONST 
    0x358: v358(0x24) = ADD v356(0x20), v34a(0x4)
    0x360: v360(0xf65) = CONST 
    0x363: JUMP v360(0xf65)

    Begin block 0xf65
    prev=[0x345], succ=[0xfbf, 0xfc3]
    =================================
    0xf66: vf66(0x0) = CONST 
    0xf68: vf68(0x1) = CONST 
    0xf6a: vf6a(0x0) = CONST 
    0xf6d: vf6d = SLOAD vf68(0x1)
    0xf6f: vf6f(0x100) = CONST 
    0xf72: vf72(0x1) = EXP vf6f(0x100), vf6a(0x0)
    0xf74: vf74 = DIV vf6d, vf72(0x1)
    0xf75: vf75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8a: vf8a = AND vf75(0xffffffffffffffffffffffffffffffffffffffff), vf74
    0xf8b: vf8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa0: vfa0 = AND vf8b(0xffffffffffffffffffffffffffffffffffffffff), vf8a
    0xfa1: vfa1 = CALLER 
    0xfa2: vfa2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb7: vfb7 = AND vfa2(0xffffffffffffffffffffffffffffffffffffffff), vfa1
    0xfb8: vfb8 = EQ vfb7, vfa0
    0xfb9: vfb9 = ISZERO vfb8
    0xfba: vfba = ISZERO vfb9
    0xfbb: vfbb(0xfc3) = CONST 
    0xfbe: JUMPI vfbb(0xfc3), vfba

    Begin block 0xfbf
    prev=[0xf65], succ=[]
    =================================
    0xfbf: vfbf(0x0) = CONST 
    0xfc2: REVERT vfbf(0x0), vfbf(0x0)

    Begin block 0xfc3
    prev=[0xf65], succ=[0x100d, 0x1011]
    =================================
    0xfc4: vfc4(0x2) = CONST 
    0xfc6: vfc6(0x0) = CONST 
    0xfc8: vfc8 = CALLER 
    0xfc9: vfc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfde: vfde = AND vfc9(0xffffffffffffffffffffffffffffffffffffffff), vfc8
    0xfdf: vfdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff4: vff4 = AND vfdf(0xffffffffffffffffffffffffffffffffffffffff), vfde
    0xff6: MSTORE vfc6(0x0), vff4
    0xff7: vff7(0x20) = CONST 
    0xff9: vff9(0x20) = ADD vff7(0x20), vfc6(0x0)
    0xffc: MSTORE vff9(0x20), vfc4(0x2)
    0xffd: vffd(0x20) = CONST 
    0xfff: vfff(0x40) = ADD vffd(0x20), vff9(0x20)
    0x1000: v1000(0x0) = CONST 
    0x1002: v1002 = SHA3 v1000(0x0), vfff(0x40)
    0x1003: v1003 = SLOAD v1002
    0x1005: v1005 = GT v354, v1003
    0x1006: v1006 = ISZERO v1005
    0x1007: v1007 = ISZERO v1006
    0x1008: v1008 = ISZERO v1007
    0x1009: v1009(0x1011) = CONST 
    0x100c: JUMPI v1009(0x1011), v1008

    Begin block 0x100d
    prev=[0xfc3], succ=[]
    =================================
    0x100d: v100d(0x0) = CONST 
    0x1010: REVERT v100d(0x0), v100d(0x0)

    Begin block 0x1011
    prev=[0xfc3], succ=[0x1066]
    =================================
    0x1012: v1012 = CALLER 
    0x1015: v1015(0x1066) = CONST 
    0x1019: v1019(0x2) = CONST 
    0x101b: v101b(0x0) = CONST 
    0x101e: v101e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1033: v1033 = AND v101e(0xffffffffffffffffffffffffffffffffffffffff), v1012
    0x1034: v1034(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1049: v1049 = AND v1034(0xffffffffffffffffffffffffffffffffffffffff), v1033
    0x104b: MSTORE v101b(0x0), v1049
    0x104c: v104c(0x20) = CONST 
    0x104e: v104e(0x20) = ADD v104c(0x20), v101b(0x0)
    0x1051: MSTORE v104e(0x20), v1019(0x2)
    0x1052: v1052(0x20) = CONST 
    0x1054: v1054(0x40) = ADD v1052(0x20), v104e(0x20)
    0x1055: v1055(0x0) = CONST 
    0x1057: v1057 = SHA3 v1055(0x0), v1054(0x40)
    0x1058: v1058 = SLOAD v1057
    0x1059: v1059(0x1b78) = CONST 
    0x105f: v105f(0xffffffff) = CONST 
    0x1064: v1064(0x1b78) = AND v105f(0xffffffff), v1059(0x1b78)
    0x1065: v1065_0 = CALLPRIVATE v1064(0x1b78), v354, v1058, v1015(0x1066)

    Begin block 0x1066
    prev=[0x1011], succ=[0x10be]
    =================================
    0x1067: v1067(0x2) = CONST 
    0x1069: v1069(0x0) = CONST 
    0x106c: v106c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1081: v1081 = AND v106c(0xffffffffffffffffffffffffffffffffffffffff), v1012
    0x1082: v1082(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1097: v1097 = AND v1082(0xffffffffffffffffffffffffffffffffffffffff), v1081
    0x1099: MSTORE v1069(0x0), v1097
    0x109a: v109a(0x20) = CONST 
    0x109c: v109c(0x20) = ADD v109a(0x20), v1069(0x0)
    0x109f: MSTORE v109c(0x20), v1067(0x2)
    0x10a0: v10a0(0x20) = CONST 
    0x10a2: v10a2(0x40) = ADD v10a0(0x20), v109c(0x20)
    0x10a3: v10a3(0x0) = CONST 
    0x10a5: v10a5 = SHA3 v10a3(0x0), v10a2(0x40)
    0x10a8: SSTORE v10a5, v1065_0
    0x10aa: v10aa(0x10be) = CONST 
    0x10ae: v10ae(0x5) = CONST 
    0x10b0: v10b0 = SLOAD v10ae(0x5)
    0x10b1: v10b1(0x1b78) = CONST 
    0x10b7: v10b7(0xffffffff) = CONST 
    0x10bc: v10bc(0x1b78) = AND v10b7(0xffffffff), v10b1(0x1b78)
    0x10bd: v10bd_0 = CALLPRIVATE v10bc(0x1b78), v354, v10b0, v10aa(0x10be)

    Begin block 0x10be
    prev=[0x1066], succ=[0x10d9]
    =================================
    0x10bf: v10bf(0x5) = CONST 
    0x10c3: SSTORE v10bf(0x5), v10bd_0
    0x10c5: v10c5(0x10d9) = CONST 
    0x10c9: v10c9(0x6) = CONST 
    0x10cb: v10cb = SLOAD v10c9(0x6)
    0x10cc: v10cc(0x1b78) = CONST 
    0x10d2: v10d2(0xffffffff) = CONST 
    0x10d7: v10d7(0x1b78) = AND v10d2(0xffffffff), v10cc(0x1b78)
    0x10d8: v10d8_0 = CALLPRIVATE v10d7(0x1b78), v354, v10cb, v10c5(0x10d9)

    Begin block 0x10d9
    prev=[0x10be], succ=[0x364]
    =================================
    0x10da: v10da(0x6) = CONST 
    0x10de: SSTORE v10da(0x6), v10d8_0
    0x10e1: v10e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f6: v10f6 = AND v10e1(0xffffffffffffffffffffffffffffffffffffffff), v1012
    0x10f7: v10f7(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1119: v1119(0x40) = CONST 
    0x111b: v111b = MLOAD v1119(0x40)
    0x111f: MSTORE v111b, v354
    0x1120: v1120(0x20) = CONST 
    0x1122: v1122 = ADD v1120(0x20), v111b
    0x1126: v1126(0x40) = CONST 
    0x1128: v1128 = MLOAD v1126(0x40)
    0x112b: v112b = SUB v1122, v1128
    0x112d: LOG2 v1128, v112b, v10f7(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v10f6
    0x1130: JUMP v347(0x364)

    Begin block 0x364
    prev=[0x10d9], succ=[]
    =================================
    0x365: STOP 

}

function balanceOf(address)() public {
    Begin block 0x366
    prev=[], succ=[0x36e, 0x372]
    =================================
    0x367: v367 = CALLVALUE 
    0x369: v369 = ISZERO v367
    0x36a: v36a(0x372) = CONST 
    0x36d: JUMPI v36a(0x372), v369

    Begin block 0x36e
    prev=[0x366], succ=[]
    =================================
    0x36e: v36e(0x0) = CONST 
    0x371: REVERT v36e(0x0), v36e(0x0)

    Begin block 0x372
    prev=[0x366], succ=[0x1131]
    =================================
    0x374: v374(0x3a7) = CONST 
    0x377: v377(0x4) = CONST 
    0x37a: v37a = CALLDATASIZE 
    0x37b: v37b = SUB v37a, v377(0x4)
    0x37d: v37d = ADD v377(0x4), v37b
    0x381: v381 = CALLDATALOAD v377(0x4)
    0x382: v382(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x397: v397 = AND v382(0xffffffffffffffffffffffffffffffffffffffff), v381
    0x399: v399(0x20) = CONST 
    0x39b: v39b(0x24) = ADD v399(0x20), v377(0x4)
    0x3a3: v3a3(0x1131) = CONST 
    0x3a6: JUMP v3a3(0x1131)

    Begin block 0x1131
    prev=[0x372], succ=[0x3a7]
    =================================
    0x1132: v1132(0x0) = CONST 
    0x1134: v1134(0x2) = CONST 
    0x1136: v1136(0x0) = CONST 
    0x1139: v1139(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114e: v114e = AND v1139(0xffffffffffffffffffffffffffffffffffffffff), v397
    0x114f: v114f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1164: v1164 = AND v114f(0xffffffffffffffffffffffffffffffffffffffff), v114e
    0x1166: MSTORE v1136(0x0), v1164
    0x1167: v1167(0x20) = CONST 
    0x1169: v1169(0x20) = ADD v1167(0x20), v1136(0x0)
    0x116c: MSTORE v1169(0x20), v1134(0x2)
    0x116d: v116d(0x20) = CONST 
    0x116f: v116f(0x40) = ADD v116d(0x20), v1169(0x20)
    0x1170: v1170(0x0) = CONST 
    0x1172: v1172 = SHA3 v1170(0x0), v116f(0x40)
    0x1173: v1173 = SLOAD v1172
    0x1179: JUMP v374(0x3a7)

    Begin block 0x3a7
    prev=[0x1131], succ=[]
    =================================
    0x3a8: v3a8(0x40) = CONST 
    0x3aa: v3aa = MLOAD v3a8(0x40)
    0x3ae: MSTORE v3aa, v1173
    0x3af: v3af(0x20) = CONST 
    0x3b1: v3b1 = ADD v3af(0x20), v3aa
    0x3b5: v3b5(0x40) = CONST 
    0x3b7: v3b7 = MLOAD v3b5(0x40)
    0x3ba: v3ba = SUB v3b1, v3b7
    0x3bc: RETURN v3b7, v3ba

}

function symbol()() public {
    Begin block 0x3bd
    prev=[], succ=[0x3c5, 0x3c9]
    =================================
    0x3be: v3be = CALLVALUE 
    0x3c0: v3c0 = ISZERO v3be
    0x3c1: v3c1(0x3c9) = CONST 
    0x3c4: JUMPI v3c1(0x3c9), v3c0

    Begin block 0x3c5
    prev=[0x3bd], succ=[]
    =================================
    0x3c5: v3c5(0x0) = CONST 
    0x3c8: REVERT v3c5(0x0), v3c5(0x0)

    Begin block 0x3c9
    prev=[0x3bd], succ=[0x117a]
    =================================
    0x3cb: v3cb(0x3d2) = CONST 
    0x3ce: v3ce(0x117a) = CONST 
    0x3d1: JUMP v3ce(0x117a)

    Begin block 0x117a
    prev=[0x3c9], succ=[0x3d2]
    =================================
    0x117b: v117b(0x40) = CONST 
    0x117e: v117e = MLOAD v117b(0x40)
    0x1181: v1181 = ADD v117e, v117b(0x40)
    0x1182: v1182(0x40) = CONST 
    0x1184: MSTORE v1182(0x40), v1181
    0x1186: v1186(0x3) = CONST 
    0x1189: MSTORE v117e, v1186(0x3)
    0x118a: v118a(0x20) = CONST 
    0x118c: v118c = ADD v118a(0x20), v117e
    0x118d: v118d(0x53454e0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x11af: MSTORE v118c, v118d(0x53454e0000000000000000000000000000000000000000000000000000000000)
    0x11b2: JUMP v3cb(0x3d2)

    Begin block 0x3d2
    prev=[0x117a], succ=[0x3f7]
    =================================
    0x3d3: v3d3(0x40) = CONST 
    0x3d5: v3d5 = MLOAD v3d3(0x40)
    0x3d8: v3d8(0x20) = CONST 
    0x3da: v3da = ADD v3d8(0x20), v3d5
    0x3dd: v3dd = SUB v3da, v3d5
    0x3df: MSTORE v3d5, v3dd
    0x3e3: v3e3 = MLOAD v117e
    0x3e5: MSTORE v3da, v3e3
    0x3e6: v3e6(0x20) = CONST 
    0x3e8: v3e8 = ADD v3e6(0x20), v3da
    0x3ec: v3ec = MLOAD v117e
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: v3f0 = ADD v3ee(0x20), v117e
    0x3f5: v3f5(0x0) = CONST 
    0x4bbc: v4bbc(0x3f7) = CONST 
    0x4bdc: JUMP v4bbc(0x3f7)

    Begin block 0x3f7
    prev=[0x3d2, 0x400], succ=[0x400, 0x412]
    =================================
    0x3f7_0x0: v3f7_0 = PHI v3f5(0x0), v40b
    0x3fa: v3fa = LT v3f7_0, v3ec
    0x3fb: v3fb = ISZERO v3fa
    0x3fc: v3fc(0x412) = CONST 
    0x3ff: JUMPI v3fc(0x412), v3fb

    Begin block 0x400
    prev=[0x3f7], succ=[0x3f7]
    =================================
    0x400_0x0: v400_0 = PHI v3f5(0x0), v40b
    0x402: v402 = ADD v3f0, v400_0
    0x403: v403 = MLOAD v402
    0x406: v406 = ADD v3e8, v400_0
    0x407: MSTORE v406, v403
    0x408: v408(0x20) = CONST 
    0x40b: v40b = ADD v400_0, v408(0x20)
    0x40e: v40e(0x3f7) = CONST 
    0x411: JUMP v40e(0x3f7)

    Begin block 0x412
    prev=[0x3f7], succ=[0x426, 0x43f]
    =================================
    0x41b: v41b = ADD v3ec, v3e8
    0x41d: v41d(0x1f) = CONST 
    0x41f: v41f = AND v41d(0x1f), v3ec
    0x421: v421 = ISZERO v41f
    0x422: v422(0x43f) = CONST 
    0x425: JUMPI v422(0x43f), v421

    Begin block 0x426
    prev=[0x412], succ=[0x43f]
    =================================
    0x428: v428 = SUB v41b, v41f
    0x42a: v42a = MLOAD v428
    0x42b: v42b(0x1) = CONST 
    0x42e: v42e(0x20) = CONST 
    0x430: v430 = SUB v42e(0x20), v41f
    0x431: v431(0x100) = CONST 
    0x434: v434 = EXP v431(0x100), v430
    0x435: v435 = SUB v434, v42b(0x1)
    0x436: v436 = NOT v435
    0x437: v437 = AND v436, v42a
    0x439: MSTORE v428, v437
    0x43a: v43a(0x20) = CONST 
    0x43c: v43c = ADD v43a(0x20), v428
    0x55bc: v55bc(0x43f) = CONST 
    0x55dc: JUMP v55bc(0x43f)

    Begin block 0x43f
    prev=[0x412, 0x426], succ=[]
    =================================
    0x43f_0x1: v43f_1 = PHI v41b, v43c
    0x445: v445(0x40) = CONST 
    0x447: v447 = MLOAD v445(0x40)
    0x44a: v44a = SUB v43f_1, v447
    0x44c: RETURN v447, v44a

}

function finishDistribution()() public {
    Begin block 0x44d
    prev=[], succ=[0x455, 0x459]
    =================================
    0x44e: v44e = CALLVALUE 
    0x450: v450 = ISZERO v44e
    0x451: v451(0x459) = CONST 
    0x454: JUMPI v451(0x459), v450

    Begin block 0x455
    prev=[0x44d], succ=[]
    =================================
    0x455: v455(0x0) = CONST 
    0x458: REVERT v455(0x0), v455(0x0)

    Begin block 0x459
    prev=[0x44d], succ=[0x11b3]
    =================================
    0x45b: v45b(0x462) = CONST 
    0x45e: v45e(0x11b3) = CONST 
    0x461: JUMP v45e(0x11b3)

    Begin block 0x11b3
    prev=[0x459], succ=[0x120d, 0x1211]
    =================================
    0x11b4: v11b4(0x0) = CONST 
    0x11b6: v11b6(0x1) = CONST 
    0x11b8: v11b8(0x0) = CONST 
    0x11bb: v11bb = SLOAD v11b6(0x1)
    0x11bd: v11bd(0x100) = CONST 
    0x11c0: v11c0(0x1) = EXP v11bd(0x100), v11b8(0x0)
    0x11c2: v11c2 = DIV v11bb, v11c0(0x1)
    0x11c3: v11c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d8: v11d8 = AND v11c3(0xffffffffffffffffffffffffffffffffffffffff), v11c2
    0x11d9: v11d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ee: v11ee = AND v11d9(0xffffffffffffffffffffffffffffffffffffffff), v11d8
    0x11ef: v11ef = CALLER 
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1205: v1205 = AND v11f0(0xffffffffffffffffffffffffffffffffffffffff), v11ef
    0x1206: v1206 = EQ v1205, v11ee
    0x1207: v1207 = ISZERO v1206
    0x1208: v1208 = ISZERO v1207
    0x1209: v1209(0x1211) = CONST 
    0x120c: JUMPI v1209(0x1211), v1208

    Begin block 0x120d
    prev=[0x11b3], succ=[]
    =================================
    0x120d: v120d(0x0) = CONST 
    0x1210: REVERT v120d(0x0), v120d(0x0)

    Begin block 0x1211
    prev=[0x11b3], succ=[0x1229, 0x122d]
    =================================
    0x1212: v1212(0x9) = CONST 
    0x1214: v1214(0x0) = CONST 
    0x1217: v1217 = SLOAD v1212(0x9)
    0x1219: v1219(0x100) = CONST 
    0x121c: v121c(0x1) = EXP v1219(0x100), v1214(0x0)
    0x121e: v121e = DIV v1217, v121c(0x1)
    0x121f: v121f(0xff) = CONST 
    0x1221: v1221 = AND v121f(0xff), v121e
    0x1222: v1222 = ISZERO v1221
    0x1223: v1223 = ISZERO v1222
    0x1224: v1224 = ISZERO v1223
    0x1225: v1225(0x122d) = CONST 
    0x1228: JUMPI v1225(0x122d), v1224

    Begin block 0x1229
    prev=[0x1211], succ=[]
    =================================
    0x1229: v1229(0x0) = CONST 
    0x122c: REVERT v1229(0x0), v1229(0x0)

    Begin block 0x122d
    prev=[0x1211], succ=[0x462]
    =================================
    0x122e: v122e(0x1) = CONST 
    0x1230: v1230(0x9) = CONST 
    0x1232: v1232(0x0) = CONST 
    0x1234: v1234(0x100) = CONST 
    0x1237: v1237(0x1) = EXP v1234(0x100), v1232(0x0)
    0x1239: v1239 = SLOAD v1230(0x9)
    0x123b: v123b(0xff) = CONST 
    0x123d: v123d(0xff) = MUL v123b(0xff), v1237(0x1)
    0x123e: v123e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v123d(0xff)
    0x123f: v123f = AND v123e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1239
    0x1242: v1242(0x0) = ISZERO v122e(0x1)
    0x1243: v1243(0x1) = ISZERO v1242(0x0)
    0x1244: v1244(0x1) = MUL v1243(0x1), v1237(0x1)
    0x1245: v1245 = OR v1244(0x1), v123f
    0x1247: SSTORE v1230(0x9), v1245
    0x1249: v1249(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0x126a: v126a(0x40) = CONST 
    0x126c: v126c = MLOAD v126a(0x40)
    0x126d: v126d(0x40) = CONST 
    0x126f: v126f = MLOAD v126d(0x40)
    0x1272: v1272 = SUB v126c, v126f
    0x1274: LOG1 v126f, v1272, v1249(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0x1275: v1275(0x1) = CONST 
    0x127a: JUMP v45b(0x462)

    Begin block 0x462
    prev=[0x122d], succ=[]
    =================================
    0x463: v463(0x40) = CONST 
    0x465: v465 = MLOAD v463(0x40)
    0x468: v468 = ISZERO v1275(0x1)
    0x469: v469 = ISZERO v468
    0x46a: v46a = ISZERO v469
    0x46b: v46b = ISZERO v46a
    0x46d: MSTORE v465, v46b
    0x46e: v46e(0x20) = CONST 
    0x470: v470 = ADD v46e(0x20), v465
    0x474: v474(0x40) = CONST 
    0x476: v476 = MLOAD v474(0x40)
    0x479: v479 = SUB v470, v476
    0x47b: RETURN v476, v479

}

function transfer(address,uint256)() public {
    Begin block 0x47c
    prev=[], succ=[0x484, 0x488]
    =================================
    0x47d: v47d = CALLVALUE 
    0x47f: v47f = ISZERO v47d
    0x480: v480(0x488) = CONST 
    0x483: JUMPI v480(0x488), v47f

    Begin block 0x484
    prev=[0x47c], succ=[]
    =================================
    0x484: v484(0x0) = CONST 
    0x487: REVERT v484(0x0), v484(0x0)

    Begin block 0x488
    prev=[0x47c], succ=[0x127b]
    =================================
    0x48a: v48a(0x4c7) = CONST 
    0x48d: v48d(0x4) = CONST 
    0x490: v490 = CALLDATASIZE 
    0x491: v491 = SUB v490, v48d(0x4)
    0x493: v493 = ADD v48d(0x4), v491
    0x497: v497 = CALLDATALOAD v48d(0x4)
    0x498: v498(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ad: v4ad = AND v498(0xffffffffffffffffffffffffffffffffffffffff), v497
    0x4af: v4af(0x20) = CONST 
    0x4b1: v4b1(0x24) = ADD v4af(0x20), v48d(0x4)
    0x4b7: v4b7 = CALLDATALOAD v4b1(0x24)
    0x4b9: v4b9(0x20) = CONST 
    0x4bb: v4bb(0x44) = ADD v4b9(0x20), v4b1(0x24)
    0x4c3: v4c3(0x127b) = CONST 
    0x4c6: JUMP v4c3(0x127b)

    Begin block 0x127b
    prev=[0x488], succ=[0x1291, 0x1292]
    =================================
    0x127c: v127c(0x0) = CONST 
    0x127e: v127e(0x40) = CONST 
    0x1280: v1280(0x4) = CONST 
    0x1283: v1283(0x44) = ADD v127e(0x40), v1280(0x4)
    0x1284: v1284(0x0) = CONST 
    0x1286: v1286 = CALLDATASIZE 
    0x1289: v1289 = LT v1286, v1283(0x44)
    0x128a: v128a = ISZERO v1289
    0x128b: v128b = ISZERO v128a
    0x128c: v128c = ISZERO v128b
    0x128d: v128d(0x1292) = CONST 
    0x1290: JUMPI v128d(0x1292), v128c

    Begin block 0x1291
    prev=[0x127b], succ=[]
    =================================
    0x1291: THROW 

    Begin block 0x1292
    prev=[0x127b], succ=[0x12ca, 0x12ce]
    =================================
    0x1293: v1293(0x0) = CONST 
    0x1295: v1295(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12aa: v12aa(0x0) = AND v1295(0xffffffffffffffffffffffffffffffffffffffff), v1293(0x0)
    0x12ac: v12ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c1: v12c1 = AND v12ac(0xffffffffffffffffffffffffffffffffffffffff), v4ad
    0x12c2: v12c2 = EQ v12c1, v12aa(0x0)
    0x12c3: v12c3 = ISZERO v12c2
    0x12c4: v12c4 = ISZERO v12c3
    0x12c5: v12c5 = ISZERO v12c4
    0x12c6: v12c6(0x12ce) = CONST 
    0x12c9: JUMPI v12c6(0x12ce), v12c5

    Begin block 0x12ca
    prev=[0x1292], succ=[]
    =================================
    0x12ca: v12ca(0x0) = CONST 
    0x12cd: REVERT v12ca(0x0), v12ca(0x0)

    Begin block 0x12ce
    prev=[0x1292], succ=[0x1318, 0x131c]
    =================================
    0x12cf: v12cf(0x2) = CONST 
    0x12d1: v12d1(0x0) = CONST 
    0x12d3: v12d3 = CALLER 
    0x12d4: v12d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e9: v12e9 = AND v12d4(0xffffffffffffffffffffffffffffffffffffffff), v12d3
    0x12ea: v12ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ff: v12ff = AND v12ea(0xffffffffffffffffffffffffffffffffffffffff), v12e9
    0x1301: MSTORE v12d1(0x0), v12ff
    0x1302: v1302(0x20) = CONST 
    0x1304: v1304(0x20) = ADD v1302(0x20), v12d1(0x0)
    0x1307: MSTORE v1304(0x20), v12cf(0x2)
    0x1308: v1308(0x20) = CONST 
    0x130a: v130a(0x40) = ADD v1308(0x20), v1304(0x20)
    0x130b: v130b(0x0) = CONST 
    0x130d: v130d = SHA3 v130b(0x0), v130a(0x40)
    0x130e: v130e = SLOAD v130d
    0x1310: v1310 = GT v4b7, v130e
    0x1311: v1311 = ISZERO v1310
    0x1312: v1312 = ISZERO v1311
    0x1313: v1313 = ISZERO v1312
    0x1314: v1314(0x131c) = CONST 
    0x1317: JUMPI v1314(0x131c), v1313

    Begin block 0x1318
    prev=[0x12ce], succ=[]
    =================================
    0x1318: v1318(0x0) = CONST 
    0x131b: REVERT v1318(0x0), v1318(0x0)

    Begin block 0x131c
    prev=[0x12ce], succ=[0x136e]
    =================================
    0x131d: v131d(0x136e) = CONST 
    0x1321: v1321(0x2) = CONST 
    0x1323: v1323(0x0) = CONST 
    0x1325: v1325 = CALLER 
    0x1326: v1326(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x133b: v133b = AND v1326(0xffffffffffffffffffffffffffffffffffffffff), v1325
    0x133c: v133c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1351: v1351 = AND v133c(0xffffffffffffffffffffffffffffffffffffffff), v133b
    0x1353: MSTORE v1323(0x0), v1351
    0x1354: v1354(0x20) = CONST 
    0x1356: v1356(0x20) = ADD v1354(0x20), v1323(0x0)
    0x1359: MSTORE v1356(0x20), v1321(0x2)
    0x135a: v135a(0x20) = CONST 
    0x135c: v135c(0x40) = ADD v135a(0x20), v1356(0x20)
    0x135d: v135d(0x0) = CONST 
    0x135f: v135f = SHA3 v135d(0x0), v135c(0x40)
    0x1360: v1360 = SLOAD v135f
    0x1361: v1361(0x1b78) = CONST 
    0x1367: v1367(0xffffffff) = CONST 
    0x136c: v136c(0x1b78) = AND v1367(0xffffffff), v1361(0x1b78)
    0x136d: v136d_0 = CALLPRIVATE v136c(0x1b78), v4b7, v1360, v131d(0x136e)

    Begin block 0x136e
    prev=[0x131c], succ=[0x1403]
    =================================
    0x136f: v136f(0x2) = CONST 
    0x1371: v1371(0x0) = CONST 
    0x1373: v1373 = CALLER 
    0x1374: v1374(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1389: v1389 = AND v1374(0xffffffffffffffffffffffffffffffffffffffff), v1373
    0x138a: v138a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139f: v139f = AND v138a(0xffffffffffffffffffffffffffffffffffffffff), v1389
    0x13a1: MSTORE v1371(0x0), v139f
    0x13a2: v13a2(0x20) = CONST 
    0x13a4: v13a4(0x20) = ADD v13a2(0x20), v1371(0x0)
    0x13a7: MSTORE v13a4(0x20), v136f(0x2)
    0x13a8: v13a8(0x20) = CONST 
    0x13aa: v13aa(0x40) = ADD v13a8(0x20), v13a4(0x20)
    0x13ab: v13ab(0x0) = CONST 
    0x13ad: v13ad = SHA3 v13ab(0x0), v13aa(0x40)
    0x13b0: SSTORE v13ad, v136d_0
    0x13b2: v13b2(0x1403) = CONST 
    0x13b6: v13b6(0x2) = CONST 
    0x13b8: v13b8(0x0) = CONST 
    0x13bb: v13bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d0: v13d0 = AND v13bb(0xffffffffffffffffffffffffffffffffffffffff), v4ad
    0x13d1: v13d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e6: v13e6 = AND v13d1(0xffffffffffffffffffffffffffffffffffffffff), v13d0
    0x13e8: MSTORE v13b8(0x0), v13e6
    0x13e9: v13e9(0x20) = CONST 
    0x13eb: v13eb(0x20) = ADD v13e9(0x20), v13b8(0x0)
    0x13ee: MSTORE v13eb(0x20), v13b6(0x2)
    0x13ef: v13ef(0x20) = CONST 
    0x13f1: v13f1(0x40) = ADD v13ef(0x20), v13eb(0x20)
    0x13f2: v13f2(0x0) = CONST 
    0x13f4: v13f4 = SHA3 v13f2(0x0), v13f1(0x40)
    0x13f5: v13f5 = SLOAD v13f4
    0x13f6: v13f6(0x1b91) = CONST 
    0x13fc: v13fc(0xffffffff) = CONST 
    0x1401: v1401(0x1b91) = AND v13fc(0xffffffff), v13f6(0x1b91)
    0x1402: v1402_0 = CALLPRIVATE v1401(0x1b91), v4b7, v13f5, v13b2(0x1403)

    Begin block 0x1403
    prev=[0x136e], succ=[0x4c7]
    =================================
    0x1404: v1404(0x2) = CONST 
    0x1406: v1406(0x0) = CONST 
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v4ad
    0x141f: v141f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1434: v1434 = AND v141f(0xffffffffffffffffffffffffffffffffffffffff), v141e
    0x1436: MSTORE v1406(0x0), v1434
    0x1437: v1437(0x20) = CONST 
    0x1439: v1439(0x20) = ADD v1437(0x20), v1406(0x0)
    0x143c: MSTORE v1439(0x20), v1404(0x2)
    0x143d: v143d(0x20) = CONST 
    0x143f: v143f(0x40) = ADD v143d(0x20), v1439(0x20)
    0x1440: v1440(0x0) = CONST 
    0x1442: v1442 = SHA3 v1440(0x0), v143f(0x40)
    0x1445: SSTORE v1442, v1402_0
    0x1448: v1448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145d: v145d = AND v1448(0xffffffffffffffffffffffffffffffffffffffff), v4ad
    0x145e: v145e = CALLER 
    0x145f: v145f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1474: v1474 = AND v145f(0xffffffffffffffffffffffffffffffffffffffff), v145e
    0x1475: v1475(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1497: v1497(0x40) = CONST 
    0x1499: v1499 = MLOAD v1497(0x40)
    0x149d: MSTORE v1499, v4b7
    0x149e: v149e(0x20) = CONST 
    0x14a0: v14a0 = ADD v149e(0x20), v1499
    0x14a4: v14a4(0x40) = CONST 
    0x14a6: v14a6 = MLOAD v14a4(0x40)
    0x14a9: v14a9 = SUB v14a0, v14a6
    0x14ab: LOG3 v14a6, v14a9, v1475(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1474, v145d
    0x14ac: v14ac(0x1) = CONST 
    0x14b5: JUMP v48a(0x4c7)

    Begin block 0x4c7
    prev=[0x1403], succ=[]
    =================================
    0x4c8: v4c8(0x40) = CONST 
    0x4ca: v4ca = MLOAD v4c8(0x40)
    0x4cd: v4cd = ISZERO v14ac(0x1)
    0x4ce: v4ce = ISZERO v4cd
    0x4cf: v4cf = ISZERO v4ce
    0x4d0: v4d0 = ISZERO v4cf
    0x4d2: MSTORE v4ca, v4d0
    0x4d3: v4d3(0x20) = CONST 
    0x4d5: v4d5 = ADD v4d3(0x20), v4ca
    0x4d9: v4d9(0x40) = CONST 
    0x4db: v4db = MLOAD v4d9(0x40)
    0x4de: v4de = SUB v4d5, v4db
    0x4e0: RETURN v4db, v4de

}

function getTokens()() public {
    Begin block 0x4e1
    prev=[], succ=[0x4e9]
    =================================
    0x4e2: v4e2(0x4e9) = CONST 
    0x4e5: v4e5(0x757) = CONST 
    0x4e8: CALLPRIVATE v4e5(0x757), v4e2(0x4e9)

    Begin block 0x4e9
    prev=[0x4e1], succ=[]
    =================================
    0x4ea: STOP 

}

function distributionFinished()() public {
    Begin block 0x4eb
    prev=[], succ=[0x4f3, 0x4f7]
    =================================
    0x4ec: v4ec = CALLVALUE 
    0x4ee: v4ee = ISZERO v4ec
    0x4ef: v4ef(0x4f7) = CONST 
    0x4f2: JUMPI v4ef(0x4f7), v4ee

    Begin block 0x4f3
    prev=[0x4eb], succ=[]
    =================================
    0x4f3: v4f3(0x0) = CONST 
    0x4f6: REVERT v4f3(0x0), v4f3(0x0)

    Begin block 0x4f7
    prev=[0x4eb], succ=[0x14b6]
    =================================
    0x4f9: v4f9(0x500) = CONST 
    0x4fc: v4fc(0x14b6) = CONST 
    0x4ff: JUMP v4fc(0x14b6)

    Begin block 0x14b6
    prev=[0x4f7], succ=[0x500]
    =================================
    0x14b7: v14b7(0x9) = CONST 
    0x14b9: v14b9(0x0) = CONST 
    0x14bc: v14bc = SLOAD v14b7(0x9)
    0x14be: v14be(0x100) = CONST 
    0x14c1: v14c1(0x1) = EXP v14be(0x100), v14b9(0x0)
    0x14c3: v14c3 = DIV v14bc, v14c1(0x1)
    0x14c4: v14c4(0xff) = CONST 
    0x14c6: v14c6 = AND v14c4(0xff), v14c3
    0x14c8: JUMP v4f9(0x500)

    Begin block 0x500
    prev=[0x14b6], succ=[]
    =================================
    0x501: v501(0x40) = CONST 
    0x503: v503 = MLOAD v501(0x40)
    0x506: v506 = ISZERO v14c6
    0x507: v507 = ISZERO v506
    0x508: v508 = ISZERO v507
    0x509: v509 = ISZERO v508
    0x50b: MSTORE v503, v509
    0x50c: v50c(0x20) = CONST 
    0x50e: v50e = ADD v50c(0x20), v503
    0x512: v512(0x40) = CONST 
    0x514: v514 = MLOAD v512(0x40)
    0x517: v517 = SUB v50e, v514
    0x519: RETURN v514, v517

}

function getTokenBalance(address,address)() public {
    Begin block 0x51a
    prev=[], succ=[0x522, 0x526]
    =================================
    0x51b: v51b = CALLVALUE 
    0x51d: v51d = ISZERO v51b
    0x51e: v51e(0x526) = CONST 
    0x521: JUMPI v51e(0x526), v51d

    Begin block 0x522
    prev=[0x51a], succ=[]
    =================================
    0x522: v522(0x0) = CONST 
    0x525: REVERT v522(0x0), v522(0x0)

    Begin block 0x526
    prev=[0x51a], succ=[0x14c9]
    =================================
    0x528: v528(0x57b) = CONST 
    0x52b: v52b(0x4) = CONST 
    0x52e: v52e = CALLDATASIZE 
    0x52f: v52f = SUB v52e, v52b(0x4)
    0x531: v531 = ADD v52b(0x4), v52f
    0x535: v535 = CALLDATALOAD v52b(0x4)
    0x536: v536(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54b: v54b = AND v536(0xffffffffffffffffffffffffffffffffffffffff), v535
    0x54d: v54d(0x20) = CONST 
    0x54f: v54f(0x24) = ADD v54d(0x20), v52b(0x4)
    0x555: v555 = CALLDATALOAD v54f(0x24)
    0x556: v556(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x56b: v56b = AND v556(0xffffffffffffffffffffffffffffffffffffffff), v555
    0x56d: v56d(0x20) = CONST 
    0x56f: v56f(0x44) = ADD v56d(0x20), v54f(0x24)
    0x577: v577(0x14c9) = CONST 
    0x57a: JUMP v577(0x14c9)

    Begin block 0x14c9
    prev=[0x526], succ=[0x1568, 0x156c]
    =================================
    0x14ca: v14ca(0x0) = CONST 
    0x14cd: v14cd(0x0) = CONST 
    0x14d3: v14d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e8: v14e8 = AND v14d3(0xffffffffffffffffffffffffffffffffffffffff), v54b
    0x14e9: v14e9(0x70a08231) = CONST 
    0x14ef: v14ef(0x40) = CONST 
    0x14f1: v14f1 = MLOAD v14ef(0x40)
    0x14f3: v14f3(0xffffffff) = CONST 
    0x14f8: v14f8(0x70a08231) = AND v14f3(0xffffffff), v14e9(0x70a08231)
    0x14f9: v14f9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1517: v1517(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v14f9(0x100000000000000000000000000000000000000000000000000000000), v14f8(0x70a08231)
    0x1519: MSTORE v14f1, v1517(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x151a: v151a(0x4) = CONST 
    0x151c: v151c = ADD v151a(0x4), v14f1
    0x151f: v151f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1534: v1534 = AND v151f(0xffffffffffffffffffffffffffffffffffffffff), v56b
    0x1535: v1535(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154a: v154a = AND v1535(0xffffffffffffffffffffffffffffffffffffffff), v1534
    0x154c: MSTORE v151c, v154a
    0x154d: v154d(0x20) = CONST 
    0x154f: v154f = ADD v154d(0x20), v151c
    0x1553: v1553(0x20) = CONST 
    0x1555: v1555(0x40) = CONST 
    0x1557: v1557 = MLOAD v1555(0x40)
    0x155a: v155a = SUB v154f, v1557
    0x155c: v155c(0x0) = CONST 
    0x1560: v1560 = EXTCODESIZE v14e8
    0x1561: v1561 = ISZERO v1560
    0x1563: v1563 = ISZERO v1561
    0x1564: v1564(0x156c) = CONST 
    0x1567: JUMPI v1564(0x156c), v1563

    Begin block 0x1568
    prev=[0x14c9], succ=[]
    =================================
    0x1568: v1568(0x0) = CONST 
    0x156b: REVERT v1568(0x0), v1568(0x0)

    Begin block 0x156c
    prev=[0x14c9], succ=[0x1577, 0x1580]
    =================================
    0x156e: v156e = GAS 
    0x156f: v156f = CALL v156e, v14e8, v155c(0x0), v1557, v155a, v1557, v1553(0x20)
    0x1570: v1570 = ISZERO v156f
    0x1572: v1572 = ISZERO v1570
    0x1573: v1573(0x1580) = CONST 
    0x1576: JUMPI v1573(0x1580), v1572

    Begin block 0x1577
    prev=[0x156c], succ=[]
    =================================
    0x1577: v1577 = RETURNDATASIZE 
    0x1578: v1578(0x0) = CONST 
    0x157b: RETURNDATACOPY v1578(0x0), v1578(0x0), v1577
    0x157c: v157c = RETURNDATASIZE 
    0x157d: v157d(0x0) = CONST 
    0x157f: REVERT v157d(0x0), v157c

    Begin block 0x1580
    prev=[0x156c], succ=[0x1592, 0x1596]
    =================================
    0x1585: v1585(0x40) = CONST 
    0x1587: v1587 = MLOAD v1585(0x40)
    0x1588: v1588 = RETURNDATASIZE 
    0x1589: v1589(0x20) = CONST 
    0x158c: v158c = LT v1588, v1589(0x20)
    0x158d: v158d = ISZERO v158c
    0x158e: v158e(0x1596) = CONST 
    0x1591: JUMPI v158e(0x1596), v158d

    Begin block 0x1592
    prev=[0x1580], succ=[]
    =================================
    0x1592: v1592(0x0) = CONST 
    0x1595: REVERT v1592(0x0), v1592(0x0)

    Begin block 0x1596
    prev=[0x1580], succ=[0x57b]
    =================================
    0x1598: v1598 = ADD v1587, v1588
    0x159c: v159c = MLOAD v1587
    0x159e: v159e(0x20) = CONST 
    0x15a0: v15a0 = ADD v159e(0x20), v1587
    0x15b3: JUMP v528(0x57b)

    Begin block 0x57b
    prev=[0x1596], succ=[]
    =================================
    0x57c: v57c(0x40) = CONST 
    0x57e: v57e = MLOAD v57c(0x40)
    0x582: MSTORE v57e, v159c
    0x583: v583(0x20) = CONST 
    0x585: v585 = ADD v583(0x20), v57e
    0x589: v589(0x40) = CONST 
    0x58b: v58b = MLOAD v589(0x40)
    0x58e: v58e = SUB v585, v58b
    0x590: RETURN v58b, v58e

}

function totalRemaining()() public {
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
    prev=[0x591], succ=[0x15b4]
    =================================
    0x59f: v59f(0x5a6) = CONST 
    0x5a2: v5a2(0x15b4) = CONST 
    0x5a5: JUMP v5a2(0x15b4)

    Begin block 0x15b4
    prev=[0x59d], succ=[0x5a6]
    =================================
    0x15b5: v15b5(0x7) = CONST 
    0x15b7: v15b7 = SLOAD v15b5(0x7)
    0x15b9: JUMP v59f(0x5a6)

    Begin block 0x5a6
    prev=[0x15b4], succ=[]
    =================================
    0x5a7: v5a7(0x40) = CONST 
    0x5a9: v5a9 = MLOAD v5a7(0x40)
    0x5ad: MSTORE v5a9, v15b7
    0x5ae: v5ae(0x20) = CONST 
    0x5b0: v5b0 = ADD v5ae(0x20), v5a9
    0x5b4: v5b4(0x40) = CONST 
    0x5b6: v5b6 = MLOAD v5b4(0x40)
    0x5b9: v5b9 = SUB v5b0, v5b6
    0x5bb: RETURN v5b6, v5b9

}

function allowance(address,address)() public {
    Begin block 0x5bc
    prev=[], succ=[0x5c4, 0x5c8]
    =================================
    0x5bd: v5bd = CALLVALUE 
    0x5bf: v5bf = ISZERO v5bd
    0x5c0: v5c0(0x5c8) = CONST 
    0x5c3: JUMPI v5c0(0x5c8), v5bf

    Begin block 0x5c4
    prev=[0x5bc], succ=[]
    =================================
    0x5c4: v5c4(0x0) = CONST 
    0x5c7: REVERT v5c4(0x0), v5c4(0x0)

    Begin block 0x5c8
    prev=[0x5bc], succ=[0x15ba]
    =================================
    0x5ca: v5ca(0x61d) = CONST 
    0x5cd: v5cd(0x4) = CONST 
    0x5d0: v5d0 = CALLDATASIZE 
    0x5d1: v5d1 = SUB v5d0, v5cd(0x4)
    0x5d3: v5d3 = ADD v5cd(0x4), v5d1
    0x5d7: v5d7 = CALLDATALOAD v5cd(0x4)
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5d7
    0x5ef: v5ef(0x20) = CONST 
    0x5f1: v5f1(0x24) = ADD v5ef(0x20), v5cd(0x4)
    0x5f7: v5f7 = CALLDATALOAD v5f1(0x24)
    0x5f8: v5f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x60d: v60d = AND v5f8(0xffffffffffffffffffffffffffffffffffffffff), v5f7
    0x60f: v60f(0x20) = CONST 
    0x611: v611(0x44) = ADD v60f(0x20), v5f1(0x24)
    0x619: v619(0x15ba) = CONST 
    0x61c: JUMP v619(0x15ba)

    Begin block 0x15ba
    prev=[0x5c8], succ=[0x61d]
    =================================
    0x15bb: v15bb(0x0) = CONST 
    0x15bd: v15bd(0x3) = CONST 
    0x15bf: v15bf(0x0) = CONST 
    0x15c2: v15c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d7: v15d7 = AND v15c2(0xffffffffffffffffffffffffffffffffffffffff), v5ed
    0x15d8: v15d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ed: v15ed = AND v15d8(0xffffffffffffffffffffffffffffffffffffffff), v15d7
    0x15ef: MSTORE v15bf(0x0), v15ed
    0x15f0: v15f0(0x20) = CONST 
    0x15f2: v15f2(0x20) = ADD v15f0(0x20), v15bf(0x0)
    0x15f5: MSTORE v15f2(0x20), v15bd(0x3)
    0x15f6: v15f6(0x20) = CONST 
    0x15f8: v15f8(0x40) = ADD v15f6(0x20), v15f2(0x20)
    0x15f9: v15f9(0x0) = CONST 
    0x15fb: v15fb = SHA3 v15f9(0x0), v15f8(0x40)
    0x15fc: v15fc(0x0) = CONST 
    0x15ff: v15ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1614: v1614 = AND v15ff(0xffffffffffffffffffffffffffffffffffffffff), v60d
    0x1615: v1615(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162a: v162a = AND v1615(0xffffffffffffffffffffffffffffffffffffffff), v1614
    0x162c: MSTORE v15fc(0x0), v162a
    0x162d: v162d(0x20) = CONST 
    0x162f: v162f(0x20) = ADD v162d(0x20), v15fc(0x0)
    0x1632: MSTORE v162f(0x20), v15fb
    0x1633: v1633(0x20) = CONST 
    0x1635: v1635(0x40) = ADD v1633(0x20), v162f(0x20)
    0x1636: v1636(0x0) = CONST 
    0x1638: v1638 = SHA3 v1636(0x0), v1635(0x40)
    0x1639: v1639 = SLOAD v1638
    0x1640: JUMP v5ca(0x61d)

    Begin block 0x61d
    prev=[0x15ba], succ=[]
    =================================
    0x61e: v61e(0x40) = CONST 
    0x620: v620 = MLOAD v61e(0x40)
    0x624: MSTORE v620, v1639
    0x625: v625(0x20) = CONST 
    0x627: v627 = ADD v625(0x20), v620
    0x62b: v62b(0x40) = CONST 
    0x62d: v62d = MLOAD v62b(0x40)
    0x630: v630 = SUB v627, v62d
    0x632: RETURN v62d, v630

}

function withdrawForeignTokens(address)() public {
    Begin block 0x633
    prev=[], succ=[0x63b, 0x63f]
    =================================
    0x634: v634 = CALLVALUE 
    0x636: v636 = ISZERO v634
    0x637: v637(0x63f) = CONST 
    0x63a: JUMPI v637(0x63f), v636

    Begin block 0x63b
    prev=[0x633], succ=[]
    =================================
    0x63b: v63b(0x0) = CONST 
    0x63e: REVERT v63b(0x0), v63b(0x0)

    Begin block 0x63f
    prev=[0x633], succ=[0x1641]
    =================================
    0x641: v641(0x674) = CONST 
    0x644: v644(0x4) = CONST 
    0x647: v647 = CALLDATASIZE 
    0x648: v648 = SUB v647, v644(0x4)
    0x64a: v64a = ADD v644(0x4), v648
    0x64e: v64e = CALLDATALOAD v644(0x4)
    0x64f: v64f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x664: v664 = AND v64f(0xffffffffffffffffffffffffffffffffffffffff), v64e
    0x666: v666(0x20) = CONST 
    0x668: v668(0x24) = ADD v666(0x20), v644(0x4)
    0x670: v670(0x1641) = CONST 
    0x673: JUMP v670(0x1641)

    Begin block 0x1641
    prev=[0x63f], succ=[0x169e, 0x16a2]
    =================================
    0x1642: v1642(0x0) = CONST 
    0x1645: v1645(0x0) = CONST 
    0x1647: v1647(0x1) = CONST 
    0x1649: v1649(0x0) = CONST 
    0x164c: v164c = SLOAD v1647(0x1)
    0x164e: v164e(0x100) = CONST 
    0x1651: v1651(0x1) = EXP v164e(0x100), v1649(0x0)
    0x1653: v1653 = DIV v164c, v1651(0x1)
    0x1654: v1654(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1669: v1669 = AND v1654(0xffffffffffffffffffffffffffffffffffffffff), v1653
    0x166a: v166a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x167f: v167f = AND v166a(0xffffffffffffffffffffffffffffffffffffffff), v1669
    0x1680: v1680 = CALLER 
    0x1681: v1681(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1696: v1696 = AND v1681(0xffffffffffffffffffffffffffffffffffffffff), v1680
    0x1697: v1697 = EQ v1696, v167f
    0x1698: v1698 = ISZERO v1697
    0x1699: v1699 = ISZERO v1698
    0x169a: v169a(0x16a2) = CONST 
    0x169d: JUMPI v169a(0x16a2), v1699

    Begin block 0x169e
    prev=[0x1641], succ=[]
    =================================
    0x169e: v169e(0x0) = CONST 
    0x16a1: REVERT v169e(0x0), v169e(0x0)

    Begin block 0x16a2
    prev=[0x1641], succ=[0x173c, 0x1740]
    =================================
    0x16a7: v16a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16bc: v16bc = AND v16a7(0xffffffffffffffffffffffffffffffffffffffff), v664
    0x16bd: v16bd(0x70a08231) = CONST 
    0x16c2: v16c2 = ADDRESS 
    0x16c3: v16c3(0x40) = CONST 
    0x16c5: v16c5 = MLOAD v16c3(0x40)
    0x16c7: v16c7(0xffffffff) = CONST 
    0x16cc: v16cc(0x70a08231) = AND v16c7(0xffffffff), v16bd(0x70a08231)
    0x16cd: v16cd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x16eb: v16eb(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v16cd(0x100000000000000000000000000000000000000000000000000000000), v16cc(0x70a08231)
    0x16ed: MSTORE v16c5, v16eb(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x16ee: v16ee(0x4) = CONST 
    0x16f0: v16f0 = ADD v16ee(0x4), v16c5
    0x16f3: v16f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1708: v1708 = AND v16f3(0xffffffffffffffffffffffffffffffffffffffff), v16c2
    0x1709: v1709(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171e: v171e = AND v1709(0xffffffffffffffffffffffffffffffffffffffff), v1708
    0x1720: MSTORE v16f0, v171e
    0x1721: v1721(0x20) = CONST 
    0x1723: v1723 = ADD v1721(0x20), v16f0
    0x1727: v1727(0x20) = CONST 
    0x1729: v1729(0x40) = CONST 
    0x172b: v172b = MLOAD v1729(0x40)
    0x172e: v172e = SUB v1723, v172b
    0x1730: v1730(0x0) = CONST 
    0x1734: v1734 = EXTCODESIZE v16bc
    0x1735: v1735 = ISZERO v1734
    0x1737: v1737 = ISZERO v1735
    0x1738: v1738(0x1740) = CONST 
    0x173b: JUMPI v1738(0x1740), v1737

    Begin block 0x173c
    prev=[0x16a2], succ=[]
    =================================
    0x173c: v173c(0x0) = CONST 
    0x173f: REVERT v173c(0x0), v173c(0x0)

    Begin block 0x1740
    prev=[0x16a2], succ=[0x174b, 0x1754]
    =================================
    0x1742: v1742 = GAS 
    0x1743: v1743 = CALL v1742, v16bc, v1730(0x0), v172b, v172e, v172b, v1727(0x20)
    0x1744: v1744 = ISZERO v1743
    0x1746: v1746 = ISZERO v1744
    0x1747: v1747(0x1754) = CONST 
    0x174a: JUMPI v1747(0x1754), v1746

    Begin block 0x174b
    prev=[0x1740], succ=[]
    =================================
    0x174b: v174b = RETURNDATASIZE 
    0x174c: v174c(0x0) = CONST 
    0x174f: RETURNDATACOPY v174c(0x0), v174c(0x0), v174b
    0x1750: v1750 = RETURNDATASIZE 
    0x1751: v1751(0x0) = CONST 
    0x1753: REVERT v1751(0x0), v1750

    Begin block 0x1754
    prev=[0x1740], succ=[0x1766, 0x176a]
    =================================
    0x1759: v1759(0x40) = CONST 
    0x175b: v175b = MLOAD v1759(0x40)
    0x175c: v175c = RETURNDATASIZE 
    0x175d: v175d(0x20) = CONST 
    0x1760: v1760 = LT v175c, v175d(0x20)
    0x1761: v1761 = ISZERO v1760
    0x1762: v1762(0x176a) = CONST 
    0x1765: JUMPI v1762(0x176a), v1761

    Begin block 0x1766
    prev=[0x1754], succ=[]
    =================================
    0x1766: v1766(0x0) = CONST 
    0x1769: REVERT v1766(0x0), v1766(0x0)

    Begin block 0x176a
    prev=[0x1754], succ=[0x183e, 0x1842]
    =================================
    0x176c: v176c = ADD v175b, v175c
    0x1770: v1770 = MLOAD v175b
    0x1772: v1772(0x20) = CONST 
    0x1774: v1774 = ADD v1772(0x20), v175b
    0x177f: v177f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1794: v1794 = AND v177f(0xffffffffffffffffffffffffffffffffffffffff), v664
    0x1795: v1795(0xa9059cbb) = CONST 
    0x179a: v179a(0x1) = CONST 
    0x179c: v179c(0x0) = CONST 
    0x179f: v179f = SLOAD v179a(0x1)
    0x17a1: v17a1(0x100) = CONST 
    0x17a4: v17a4(0x1) = EXP v17a1(0x100), v179c(0x0)
    0x17a6: v17a6 = DIV v179f, v17a4(0x1)
    0x17a7: v17a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17bc: v17bc = AND v17a7(0xffffffffffffffffffffffffffffffffffffffff), v17a6
    0x17be: v17be(0x40) = CONST 
    0x17c0: v17c0 = MLOAD v17be(0x40)
    0x17c2: v17c2(0xffffffff) = CONST 
    0x17c7: v17c7(0xa9059cbb) = AND v17c2(0xffffffff), v1795(0xa9059cbb)
    0x17c8: v17c8(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x17e6: v17e6(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v17c8(0x100000000000000000000000000000000000000000000000000000000), v17c7(0xa9059cbb)
    0x17e8: MSTORE v17c0, v17e6(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x17e9: v17e9(0x4) = CONST 
    0x17eb: v17eb = ADD v17e9(0x4), v17c0
    0x17ee: v17ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1803: v1803 = AND v17ee(0xffffffffffffffffffffffffffffffffffffffff), v17bc
    0x1804: v1804(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1819: v1819 = AND v1804(0xffffffffffffffffffffffffffffffffffffffff), v1803
    0x181b: MSTORE v17eb, v1819
    0x181c: v181c(0x20) = CONST 
    0x181e: v181e = ADD v181c(0x20), v17eb
    0x1821: MSTORE v181e, v1770
    0x1822: v1822(0x20) = CONST 
    0x1824: v1824 = ADD v1822(0x20), v181e
    0x1829: v1829(0x20) = CONST 
    0x182b: v182b(0x40) = CONST 
    0x182d: v182d = MLOAD v182b(0x40)
    0x1830: v1830 = SUB v1824, v182d
    0x1832: v1832(0x0) = CONST 
    0x1836: v1836 = EXTCODESIZE v1794
    0x1837: v1837 = ISZERO v1836
    0x1839: v1839 = ISZERO v1837
    0x183a: v183a(0x1842) = CONST 
    0x183d: JUMPI v183a(0x1842), v1839

    Begin block 0x183e
    prev=[0x176a], succ=[]
    =================================
    0x183e: v183e(0x0) = CONST 
    0x1841: REVERT v183e(0x0), v183e(0x0)

    Begin block 0x1842
    prev=[0x176a], succ=[0x184d, 0x1856]
    =================================
    0x1844: v1844 = GAS 
    0x1845: v1845 = CALL v1844, v1794, v1832(0x0), v182d, v1830, v182d, v1829(0x20)
    0x1846: v1846 = ISZERO v1845
    0x1848: v1848 = ISZERO v1846
    0x1849: v1849(0x1856) = CONST 
    0x184c: JUMPI v1849(0x1856), v1848

    Begin block 0x184d
    prev=[0x1842], succ=[]
    =================================
    0x184d: v184d = RETURNDATASIZE 
    0x184e: v184e(0x0) = CONST 
    0x1851: RETURNDATACOPY v184e(0x0), v184e(0x0), v184d
    0x1852: v1852 = RETURNDATASIZE 
    0x1853: v1853(0x0) = CONST 
    0x1855: REVERT v1853(0x0), v1852

    Begin block 0x1856
    prev=[0x1842], succ=[0x1868, 0x186c]
    =================================
    0x185b: v185b(0x40) = CONST 
    0x185d: v185d = MLOAD v185b(0x40)
    0x185e: v185e = RETURNDATASIZE 
    0x185f: v185f(0x20) = CONST 
    0x1862: v1862 = LT v185e, v185f(0x20)
    0x1863: v1863 = ISZERO v1862
    0x1864: v1864(0x186c) = CONST 
    0x1867: JUMPI v1864(0x186c), v1863

    Begin block 0x1868
    prev=[0x1856], succ=[]
    =================================
    0x1868: v1868(0x0) = CONST 
    0x186b: REVERT v1868(0x0), v1868(0x0)

    Begin block 0x186c
    prev=[0x1856], succ=[0x674]
    =================================
    0x186e: v186e = ADD v185d, v185e
    0x1872: v1872 = MLOAD v185d
    0x1874: v1874(0x20) = CONST 
    0x1876: v1876 = ADD v1874(0x20), v185d
    0x1885: JUMP v641(0x674)

    Begin block 0x674
    prev=[0x186c], succ=[]
    =================================
    0x675: v675(0x40) = CONST 
    0x677: v677 = MLOAD v675(0x40)
    0x67a: v67a = ISZERO v1872
    0x67b: v67b = ISZERO v67a
    0x67c: v67c = ISZERO v67b
    0x67d: v67d = ISZERO v67c
    0x67f: MSTORE v677, v67d
    0x680: v680(0x20) = CONST 
    0x682: v682 = ADD v680(0x20), v677
    0x686: v686(0x40) = CONST 
    0x688: v688 = MLOAD v686(0x40)
    0x68b: v68b = SUB v682, v688
    0x68d: RETURN v688, v68b

}

function totalDistributed()() public {
    Begin block 0x68e
    prev=[], succ=[0x696, 0x69a]
    =================================
    0x68f: v68f = CALLVALUE 
    0x691: v691 = ISZERO v68f
    0x692: v692(0x69a) = CONST 
    0x695: JUMPI v692(0x69a), v691

    Begin block 0x696
    prev=[0x68e], succ=[]
    =================================
    0x696: v696(0x0) = CONST 
    0x699: REVERT v696(0x0), v696(0x0)

    Begin block 0x69a
    prev=[0x68e], succ=[0x1886]
    =================================
    0x69c: v69c(0x6a3) = CONST 
    0x69f: v69f(0x1886) = CONST 
    0x6a2: JUMP v69f(0x1886)

    Begin block 0x1886
    prev=[0x69a], succ=[0x6a3]
    =================================
    0x1887: v1887(0x6) = CONST 
    0x1889: v1889 = SLOAD v1887(0x6)
    0x188b: JUMP v69c(0x6a3)

    Begin block 0x6a3
    prev=[0x1886], succ=[]
    =================================
    0x6a4: v6a4(0x40) = CONST 
    0x6a6: v6a6 = MLOAD v6a4(0x40)
    0x6aa: MSTORE v6a6, v1889
    0x6ab: v6ab(0x20) = CONST 
    0x6ad: v6ad = ADD v6ab(0x20), v6a6
    0x6b1: v6b1(0x40) = CONST 
    0x6b3: v6b3 = MLOAD v6b1(0x40)
    0x6b6: v6b6 = SUB v6ad, v6b3
    0x6b8: RETURN v6b3, v6b6

}

function transferOwnership(address)() public {
    Begin block 0x6b9
    prev=[], succ=[0x6c1, 0x6c5]
    =================================
    0x6ba: v6ba = CALLVALUE 
    0x6bc: v6bc = ISZERO v6ba
    0x6bd: v6bd(0x6c5) = CONST 
    0x6c0: JUMPI v6bd(0x6c5), v6bc

    Begin block 0x6c1
    prev=[0x6b9], succ=[]
    =================================
    0x6c1: v6c1(0x0) = CONST 
    0x6c4: REVERT v6c1(0x0), v6c1(0x0)

    Begin block 0x6c5
    prev=[0x6b9], succ=[0x6fa]
    =================================
    0x6c7: v6c7(0x6fa) = CONST 
    0x6ca: v6ca(0x4) = CONST 
    0x6cd: v6cd = CALLDATASIZE 
    0x6ce: v6ce = SUB v6cd, v6ca(0x4)
    0x6d0: v6d0 = ADD v6ca(0x4), v6ce
    0x6d4: v6d4 = CALLDATALOAD v6ca(0x4)
    0x6d5: v6d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ea: v6ea = AND v6d5(0xffffffffffffffffffffffffffffffffffffffff), v6d4
    0x6ec: v6ec(0x20) = CONST 
    0x6ee: v6ee(0x24) = ADD v6ec(0x20), v6ca(0x4)
    0x6f6: v6f6(0x188c) = CONST 
    0x6f9: CALLPRIVATE v6f6(0x188c), v6ea, v6c7(0x6fa)

    Begin block 0x6fa
    prev=[0x6c5], succ=[]
    =================================
    0x6fb: STOP 

}

function blacklist(address)() public {
    Begin block 0x6fc
    prev=[], succ=[0x704, 0x708]
    =================================
    0x6fd: v6fd = CALLVALUE 
    0x6ff: v6ff = ISZERO v6fd
    0x700: v700(0x708) = CONST 
    0x703: JUMPI v700(0x708), v6ff

    Begin block 0x704
    prev=[0x6fc], succ=[]
    =================================
    0x704: v704(0x0) = CONST 
    0x707: REVERT v704(0x0), v704(0x0)

    Begin block 0x708
    prev=[0x6fc], succ=[0x1963]
    =================================
    0x70a: v70a(0x73d) = CONST 
    0x70d: v70d(0x4) = CONST 
    0x710: v710 = CALLDATASIZE 
    0x711: v711 = SUB v710, v70d(0x4)
    0x713: v713 = ADD v70d(0x4), v711
    0x717: v717 = CALLDATALOAD v70d(0x4)
    0x718: v718(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72d: v72d = AND v718(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x72f: v72f(0x20) = CONST 
    0x731: v731(0x24) = ADD v72f(0x20), v70d(0x4)
    0x739: v739(0x1963) = CONST 
    0x73c: JUMP v739(0x1963)

    Begin block 0x1963
    prev=[0x708], succ=[0x73d]
    =================================
    0x1964: v1964(0x4) = CONST 
    0x1966: v1966(0x20) = CONST 
    0x1968: MSTORE v1966(0x20), v1964(0x4)
    0x196a: v196a(0x0) = CONST 
    0x196c: MSTORE v196a(0x0), v72d
    0x196d: v196d(0x40) = CONST 
    0x196f: v196f(0x0) = CONST 
    0x1971: v1971 = SHA3 v196f(0x0), v196d(0x40)
    0x1972: v1972(0x0) = CONST 
    0x1976: v1976 = SLOAD v1971
    0x1978: v1978(0x100) = CONST 
    0x197b: v197b(0x1) = EXP v1978(0x100), v1972(0x0)
    0x197d: v197d = DIV v1976, v197b(0x1)
    0x197e: v197e(0xff) = CONST 
    0x1980: v1980 = AND v197e(0xff), v197d
    0x1982: JUMP v70a(0x73d)

    Begin block 0x73d
    prev=[0x1963], succ=[]
    =================================
    0x73e: v73e(0x40) = CONST 
    0x740: v740 = MLOAD v73e(0x40)
    0x743: v743 = ISZERO v1980
    0x744: v744 = ISZERO v743
    0x745: v745 = ISZERO v744
    0x746: v746 = ISZERO v745
    0x748: MSTORE v740, v746
    0x749: v749(0x20) = CONST 
    0x74b: v74b = ADD v749(0x20), v740
    0x74f: v74f(0x40) = CONST 
    0x751: v751 = MLOAD v74f(0x40)
    0x754: v754 = SUB v74b, v751
    0x756: RETURN v751, v754

}

function 0x757(v757arg0) private {
    Begin block 0x757
    prev=[], succ=[0x772, 0x776]
    =================================
    0x758: v758(0x0) = CONST 
    0x75b: v75b(0x9) = CONST 
    0x75d: v75d(0x0) = CONST 
    0x760: v760 = SLOAD v75b(0x9)
    0x762: v762(0x100) = CONST 
    0x765: v765(0x1) = EXP v762(0x100), v75d(0x0)
    0x767: v767 = DIV v760, v765(0x1)
    0x768: v768(0xff) = CONST 
    0x76a: v76a = AND v768(0xff), v767
    0x76b: v76b = ISZERO v76a
    0x76c: v76c = ISZERO v76b
    0x76d: v76d = ISZERO v76c
    0x76e: v76e(0x776) = CONST 
    0x771: JUMPI v76e(0x776), v76d

    Begin block 0x772
    prev=[0x757], succ=[]
    =================================
    0x772: v772(0x0) = CONST 
    0x775: REVERT v772(0x0), v772(0x0)

    Begin block 0x776
    prev=[0x757], succ=[0x7d1, 0x7d5]
    =================================
    0x777: v777(0x0) = CONST 
    0x779: v779(0x1) = ISZERO v777(0x0)
    0x77a: v77a(0x0) = ISZERO v779(0x1)
    0x77b: v77b(0x4) = CONST 
    0x77d: v77d(0x0) = CONST 
    0x77f: v77f = CALLER 
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x795: v795 = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v77f
    0x796: v796(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ab: v7ab = AND v796(0xffffffffffffffffffffffffffffffffffffffff), v795
    0x7ad: MSTORE v77d(0x0), v7ab
    0x7ae: v7ae(0x20) = CONST 
    0x7b0: v7b0(0x20) = ADD v7ae(0x20), v77d(0x0)
    0x7b3: MSTORE v7b0(0x20), v77b(0x4)
    0x7b4: v7b4(0x20) = CONST 
    0x7b6: v7b6(0x40) = ADD v7b4(0x20), v7b0(0x20)
    0x7b7: v7b7(0x0) = CONST 
    0x7b9: v7b9 = SHA3 v7b7(0x0), v7b6(0x40)
    0x7ba: v7ba(0x0) = CONST 
    0x7bd: v7bd = SLOAD v7b9
    0x7bf: v7bf(0x100) = CONST 
    0x7c2: v7c2(0x1) = EXP v7bf(0x100), v7ba(0x0)
    0x7c4: v7c4 = DIV v7bd, v7c2(0x1)
    0x7c5: v7c5(0xff) = CONST 
    0x7c7: v7c7 = AND v7c5(0xff), v7c4
    0x7c8: v7c8 = ISZERO v7c7
    0x7c9: v7c9 = ISZERO v7c8
    0x7ca: v7ca = EQ v7c9, v77a(0x0)
    0x7cb: v7cb = ISZERO v7ca
    0x7cc: v7cc = ISZERO v7cb
    0x7cd: v7cd(0x7d5) = CONST 
    0x7d0: JUMPI v7cd(0x7d5), v7cc

    Begin block 0x7d1
    prev=[0x776], succ=[]
    =================================
    0x7d1: v7d1(0x0) = CONST 
    0x7d4: REVERT v7d1(0x0), v7d1(0x0)

    Begin block 0x7d5
    prev=[0x776], succ=[0x7e2, 0x7eb]
    =================================
    0x7d6: v7d6(0x7) = CONST 
    0x7d8: v7d8 = SLOAD v7d6(0x7)
    0x7d9: v7d9(0x8) = CONST 
    0x7db: v7db = SLOAD v7d9(0x8)
    0x7dc: v7dc = GT v7db, v7d8
    0x7dd: v7dd = ISZERO v7dc
    0x7de: v7de(0x7eb) = CONST 
    0x7e1: JUMPI v7de(0x7eb), v7dd

    Begin block 0x7e2
    prev=[0x7d5], succ=[0x7eb]
    =================================
    0x7e2: v7e2(0x7) = CONST 
    0x7e4: v7e4 = SLOAD v7e2(0x7)
    0x7e5: v7e5(0x8) = CONST 
    0x7e9: SSTORE v7e5(0x8), v7e4
    0x5fbc: v5fbc(0x7eb) = CONST 
    0x5fdc: JUMP v5fbc(0x7eb)

    Begin block 0x7eb
    prev=[0x7d5, 0x7e2], succ=[0x7fa, 0x7fe]
    =================================
    0x7ec: v7ec(0x7) = CONST 
    0x7ee: v7ee = SLOAD v7ec(0x7)
    0x7ef: v7ef(0x8) = CONST 
    0x7f1: v7f1 = SLOAD v7ef(0x8)
    0x7f2: v7f2 = GT v7f1, v7ee
    0x7f3: v7f3 = ISZERO v7f2
    0x7f4: v7f4 = ISZERO v7f3
    0x7f5: v7f5 = ISZERO v7f4
    0x7f6: v7f6(0x7fe) = CONST 
    0x7f9: JUMPI v7f6(0x7fe), v7f5

    Begin block 0x7fa
    prev=[0x7eb], succ=[]
    =================================
    0x7fa: v7fa(0x0) = CONST 
    0x7fd: REVERT v7fa(0x0), v7fa(0x0)

    Begin block 0x7fe
    prev=[0x7eb], succ=[0x1983]
    =================================
    0x7ff: v7ff = CALLER 
    0x802: v802(0x8) = CONST 
    0x804: v804 = SLOAD v802(0x8)
    0x807: v807(0x810) = CONST 
    0x80c: v80c(0x1983) = CONST 
    0x80f: JUMP v80c(0x1983)

    Begin block 0x1983
    prev=[0x7fe], succ=[0x199d, 0x19a1]
    =================================
    0x1984: v1984(0x0) = CONST 
    0x1986: v1986(0x9) = CONST 
    0x1988: v1988(0x0) = CONST 
    0x198b: v198b = SLOAD v1986(0x9)
    0x198d: v198d(0x100) = CONST 
    0x1990: v1990(0x1) = EXP v198d(0x100), v1988(0x0)
    0x1992: v1992 = DIV v198b, v1990(0x1)
    0x1993: v1993(0xff) = CONST 
    0x1995: v1995 = AND v1993(0xff), v1992
    0x1996: v1996 = ISZERO v1995
    0x1997: v1997 = ISZERO v1996
    0x1998: v1998 = ISZERO v1997
    0x1999: v1999(0x19a1) = CONST 
    0x199c: JUMPI v1999(0x19a1), v1998

    Begin block 0x199d
    prev=[0x1983], succ=[]
    =================================
    0x199d: v199d(0x0) = CONST 
    0x19a0: REVERT v199d(0x0), v199d(0x0)

    Begin block 0x19a1
    prev=[0x1983], succ=[0x19b6]
    =================================
    0x19a2: v19a2(0x19b6) = CONST 
    0x19a6: v19a6(0x6) = CONST 
    0x19a8: v19a8 = SLOAD v19a6(0x6)
    0x19a9: v19a9(0x1b91) = CONST 
    0x19af: v19af(0xffffffff) = CONST 
    0x19b4: v19b4(0x1b91) = AND v19af(0xffffffff), v19a9(0x1b91)
    0x19b5: v19b5_0 = CALLPRIVATE v19b4(0x1b91), v804, v19a8, v19a2(0x19b6)

    Begin block 0x19b6
    prev=[0x19a1], succ=[0x19d1]
    =================================
    0x19b7: v19b7(0x6) = CONST 
    0x19bb: SSTORE v19b7(0x6), v19b5_0
    0x19bd: v19bd(0x19d1) = CONST 
    0x19c1: v19c1(0x7) = CONST 
    0x19c3: v19c3 = SLOAD v19c1(0x7)
    0x19c4: v19c4(0x1b78) = CONST 
    0x19ca: v19ca(0xffffffff) = CONST 
    0x19cf: v19cf(0x1b78) = AND v19ca(0xffffffff), v19c4(0x1b78)
    0x19d0: v19d0_0 = CALLPRIVATE v19cf(0x1b78), v804, v19c3, v19bd(0x19d1)

    Begin block 0x19d1
    prev=[0x19b6], succ=[0x1a29]
    =================================
    0x19d2: v19d2(0x7) = CONST 
    0x19d6: SSTORE v19d2(0x7), v19d0_0
    0x19d8: v19d8(0x1a29) = CONST 
    0x19dc: v19dc(0x2) = CONST 
    0x19de: v19de(0x0) = CONST 
    0x19e1: v19e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f6: v19f6 = AND v19e1(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x19f7: v19f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a0c: v1a0c = AND v19f7(0xffffffffffffffffffffffffffffffffffffffff), v19f6
    0x1a0e: MSTORE v19de(0x0), v1a0c
    0x1a0f: v1a0f(0x20) = CONST 
    0x1a11: v1a11(0x20) = ADD v1a0f(0x20), v19de(0x0)
    0x1a14: MSTORE v1a11(0x20), v19dc(0x2)
    0x1a15: v1a15(0x20) = CONST 
    0x1a17: v1a17(0x40) = ADD v1a15(0x20), v1a11(0x20)
    0x1a18: v1a18(0x0) = CONST 
    0x1a1a: v1a1a = SHA3 v1a18(0x0), v1a17(0x40)
    0x1a1b: v1a1b = SLOAD v1a1a
    0x1a1c: v1a1c(0x1b91) = CONST 
    0x1a22: v1a22(0xffffffff) = CONST 
    0x1a27: v1a27(0x1b91) = AND v1a22(0xffffffff), v1a1c(0x1b91)
    0x1a28: v1a28_0 = CALLPRIVATE v1a27(0x1b91), v804, v1a1b, v19d8(0x1a29)

    Begin block 0x1a29
    prev=[0x19d1], succ=[0x810]
    =================================
    0x1a2a: v1a2a(0x2) = CONST 
    0x1a2c: v1a2c(0x0) = CONST 
    0x1a2f: v1a2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a44: v1a44 = AND v1a2f(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1a45: v1a45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a5a: v1a5a = AND v1a45(0xffffffffffffffffffffffffffffffffffffffff), v1a44
    0x1a5c: MSTORE v1a2c(0x0), v1a5a
    0x1a5d: v1a5d(0x20) = CONST 
    0x1a5f: v1a5f(0x20) = ADD v1a5d(0x20), v1a2c(0x0)
    0x1a62: MSTORE v1a5f(0x20), v1a2a(0x2)
    0x1a63: v1a63(0x20) = CONST 
    0x1a65: v1a65(0x40) = ADD v1a63(0x20), v1a5f(0x20)
    0x1a66: v1a66(0x0) = CONST 
    0x1a68: v1a68 = SHA3 v1a66(0x0), v1a65(0x40)
    0x1a6b: SSTORE v1a68, v1a28_0
    0x1a6e: v1a6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a83: v1a83 = AND v1a6e(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1a84: v1a84(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0x1aa6: v1aa6(0x40) = CONST 
    0x1aa8: v1aa8 = MLOAD v1aa6(0x40)
    0x1aac: MSTORE v1aa8, v804
    0x1aad: v1aad(0x20) = CONST 
    0x1aaf: v1aaf = ADD v1aad(0x20), v1aa8
    0x1ab3: v1ab3(0x40) = CONST 
    0x1ab5: v1ab5 = MLOAD v1ab3(0x40)
    0x1ab8: v1ab8 = SUB v1aaf, v1ab5
    0x1aba: LOG2 v1ab5, v1ab8, v1a84(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), v1a83
    0x1abc: v1abc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad1: v1ad1 = AND v1abc(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1ad2: v1ad2(0x0) = CONST 
    0x1ad4: v1ad4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae9: v1ae9(0x0) = AND v1ad4(0xffffffffffffffffffffffffffffffffffffffff), v1ad2(0x0)
    0x1aea: v1aea(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1b0c: v1b0c(0x40) = CONST 
    0x1b0e: v1b0e = MLOAD v1b0c(0x40)
    0x1b12: MSTORE v1b0e, v804
    0x1b13: v1b13(0x20) = CONST 
    0x1b15: v1b15 = ADD v1b13(0x20), v1b0e
    0x1b19: v1b19(0x40) = CONST 
    0x1b1b: v1b1b = MLOAD v1b19(0x40)
    0x1b1e: v1b1e = SUB v1b15, v1b1b
    0x1b20: LOG3 v1b1b, v1b1e, v1aea(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1ae9(0x0), v1ad1
    0x1b21: v1b21(0x1) = CONST 
    0x1b29: JUMP v807(0x810)

    Begin block 0x810
    prev=[0x1a29], succ=[0x81b, 0x873]
    =================================
    0x812: v812(0x0) = CONST 
    0x815: v815 = GT v804, v812(0x0)
    0x816: v816 = ISZERO v815
    0x817: v817(0x873) = CONST 
    0x81a: JUMPI v817(0x873), v816

    Begin block 0x81b
    prev=[0x810], succ=[0x873]
    =================================
    0x81b: v81b(0x1) = CONST 
    0x81d: v81d(0x4) = CONST 
    0x81f: v81f(0x0) = CONST 
    0x822: v822(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x837: v837 = AND v822(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x838: v838(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84d: v84d = AND v838(0xffffffffffffffffffffffffffffffffffffffff), v837
    0x84f: MSTORE v81f(0x0), v84d
    0x850: v850(0x20) = CONST 
    0x852: v852(0x20) = ADD v850(0x20), v81f(0x0)
    0x855: MSTORE v852(0x20), v81d(0x4)
    0x856: v856(0x20) = CONST 
    0x858: v858(0x40) = ADD v856(0x20), v852(0x20)
    0x859: v859(0x0) = CONST 
    0x85b: v85b = SHA3 v859(0x0), v858(0x40)
    0x85c: v85c(0x0) = CONST 
    0x85e: v85e(0x100) = CONST 
    0x861: v861(0x1) = EXP v85e(0x100), v85c(0x0)
    0x863: v863 = SLOAD v85b
    0x865: v865(0xff) = CONST 
    0x867: v867(0xff) = MUL v865(0xff), v861(0x1)
    0x868: v868(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v867(0xff)
    0x869: v869 = AND v868(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v863
    0x86c: v86c(0x0) = ISZERO v81b(0x1)
    0x86d: v86d(0x1) = ISZERO v86c(0x0)
    0x86e: v86e(0x1) = MUL v86d(0x1), v861(0x1)
    0x86f: v86f = OR v86e(0x1), v869
    0x871: SSTORE v85b, v86f
    0x69bc: v69bc(0x873) = CONST 
    0x69dc: JUMP v69bc(0x873)

    Begin block 0x873
    prev=[0x810, 0x81b], succ=[0x881, 0x89c]
    =================================
    0x874: v874(0x5) = CONST 
    0x876: v876 = SLOAD v874(0x5)
    0x877: v877(0x6) = CONST 
    0x879: v879 = SLOAD v877(0x6)
    0x87a: v87a = LT v879, v876
    0x87b: v87b = ISZERO v87a
    0x87c: v87c = ISZERO v87b
    0x87d: v87d(0x89c) = CONST 
    0x880: JUMPI v87d(0x89c), v87c

    Begin block 0x881
    prev=[0x873], succ=[0x89c]
    =================================
    0x881: v881(0x1) = CONST 
    0x883: v883(0x9) = CONST 
    0x885: v885(0x0) = CONST 
    0x887: v887(0x100) = CONST 
    0x88a: v88a(0x1) = EXP v887(0x100), v885(0x0)
    0x88c: v88c = SLOAD v883(0x9)
    0x88e: v88e(0xff) = CONST 
    0x890: v890(0xff) = MUL v88e(0xff), v88a(0x1)
    0x891: v891(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v890(0xff)
    0x892: v892 = AND v891(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v88c
    0x895: v895(0x0) = ISZERO v881(0x1)
    0x896: v896(0x1) = ISZERO v895(0x0)
    0x897: v897(0x1) = MUL v896(0x1), v88a(0x1)
    0x898: v898 = OR v897(0x1), v892
    0x89a: SSTORE v883(0x9), v898
    0x73bc: v73bc(0x89c) = CONST 
    0x73dc: JUMP v73bc(0x89c)

    Begin block 0x89c
    prev=[0x873, 0x881], succ=[0x1b2a]
    =================================
    0x89d: v89d(0x8c9) = CONST 
    0x8a0: v8a0(0x1869f) = CONST 
    0x8a4: v8a4(0x8bb) = CONST 
    0x8a7: v8a7(0x186a0) = CONST 
    0x8ab: v8ab(0x8) = CONST 
    0x8ad: v8ad = SLOAD v8ab(0x8)
    0x8ae: v8ae(0x1b2a) = CONST 
    0x8b4: v8b4(0xffffffff) = CONST 
    0x8b9: v8b9(0x1b2a) = AND v8b4(0xffffffff), v8ae(0x1b2a)
    0x8ba: JUMP v8b9(0x1b2a)

    Begin block 0x1b2a
    prev=[0x89c], succ=[0x1b37, 0x1b38]
    =================================
    0x1b2b: v1b2b(0x0) = CONST 
    0x1b31: v1b31 = ISZERO v8a7(0x186a0)
    0x1b32: v1b32 = ISZERO v1b31
    0x1b33: v1b33(0x1b38) = CONST 
    0x1b36: JUMPI v1b33(0x1b38), v1b32

    Begin block 0x1b37
    prev=[0x1b2a], succ=[]
    =================================
    0x1b37: THROW 

    Begin block 0x1b38
    prev=[0x1b2a], succ=[0x8bb]
    =================================
    0x1b39: v1b39 = DIV v8ad, v8a7(0x186a0)
    0x1b44: JUMP v8a4(0x8bb)

    Begin block 0x8bb
    prev=[0x1b38], succ=[0x8c9]
    =================================
    0x8bc: v8bc(0x1b45) = CONST 
    0x8c2: v8c2(0xffffffff) = CONST 
    0x8c7: v8c7(0x1b45) = AND v8c2(0xffffffff), v8bc(0x1b45)
    0x8c8: v8c8_0 = CALLPRIVATE v8c7(0x1b45), v8a0(0x1869f), v1b39, v89d(0x8c9)

    Begin block 0x8c9
    prev=[0x8bb], succ=[]
    =================================
    0x8ca: v8ca(0x8) = CONST 
    0x8ce: SSTORE v8ca(0x8), v8c8_0
    0x8d2: RETURNPRIVATE v757arg0

}

function 0x90c(v90carg0, v90carg1, v90carg2) private {
    Begin block 0x90c
    prev=[], succ=[0x919, 0x99b]
    =================================
    0x90d: v90d(0x0) = CONST 
    0x911: v911 = EQ v90carg0, v90d(0x0)
    0x912: v912 = ISZERO v911
    0x914: v914 = ISZERO v912
    0x915: v915(0x99b) = CONST 
    0x918: JUMPI v915(0x99b), v914

    Begin block 0x919
    prev=[0x90c], succ=[0x99b]
    =================================
    0x91a: v91a(0x0) = CONST 
    0x91c: v91c(0x3) = CONST 
    0x91e: v91e(0x0) = CONST 
    0x920: v920 = CALLER 
    0x921: v921(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x936: v936 = AND v921(0xffffffffffffffffffffffffffffffffffffffff), v920
    0x937: v937(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94c: v94c = AND v937(0xffffffffffffffffffffffffffffffffffffffff), v936
    0x94e: MSTORE v91e(0x0), v94c
    0x94f: v94f(0x20) = CONST 
    0x951: v951(0x20) = ADD v94f(0x20), v91e(0x0)
    0x954: MSTORE v951(0x20), v91c(0x3)
    0x955: v955(0x20) = CONST 
    0x957: v957(0x40) = ADD v955(0x20), v951(0x20)
    0x958: v958(0x0) = CONST 
    0x95a: v95a = SHA3 v958(0x0), v957(0x40)
    0x95b: v95b(0x0) = CONST 
    0x95e: v95e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x973: v973 = AND v95e(0xffffffffffffffffffffffffffffffffffffffff), v90carg1
    0x974: v974(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x989: v989 = AND v974(0xffffffffffffffffffffffffffffffffffffffff), v973
    0x98b: MSTORE v95b(0x0), v989
    0x98c: v98c(0x20) = CONST 
    0x98e: v98e(0x20) = ADD v98c(0x20), v95b(0x0)
    0x991: MSTORE v98e(0x20), v95a
    0x992: v992(0x20) = CONST 
    0x994: v994(0x40) = ADD v992(0x20), v98e(0x20)
    0x995: v995(0x0) = CONST 
    0x997: v997 = SHA3 v995(0x0), v994(0x40)
    0x998: v998 = SLOAD v997
    0x999: v999 = EQ v998, v91a(0x0)
    0x99a: v99a = ISZERO v999
    0x7dbc: v7dbc(0x99b) = CONST 
    0x7ddc: JUMP v7dbc(0x99b)

    Begin block 0x99b
    prev=[0x90c, 0x919], succ=[0x9a1, 0x9a9]
    =================================
    0x99b_0x0: v99b_0 = PHI v912, v99a
    0x99c: v99c = ISZERO v99b_0
    0x99d: v99d(0x9a9) = CONST 
    0x9a0: JUMPI v99d(0x9a9), v99c

    Begin block 0x9a1
    prev=[0x99b], succ=[0x137d8]
    =================================
    0x9a1: v9a1(0x0) = CONST 
    0x9a5: v9a5(0x137d8) = CONST 
    0x9a8: JUMP v9a5(0x137d8)

    Begin block 0x137d8
    prev=[0x9a1], succ=[]
    =================================
    0x137dd: RETURNPRIVATE v90carg2, v9a1(0x0)

    Begin block 0x9a9
    prev=[0x99b], succ=[0x1381f]
    =================================
    0x9ab: v9ab(0x3) = CONST 
    0x9ad: v9ad(0x0) = CONST 
    0x9af: v9af = CALLER 
    0x9b0: v9b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c5: v9c5 = AND v9b0(0xffffffffffffffffffffffffffffffffffffffff), v9af
    0x9c6: v9c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9db: v9db = AND v9c6(0xffffffffffffffffffffffffffffffffffffffff), v9c5
    0x9dd: MSTORE v9ad(0x0), v9db
    0x9de: v9de(0x20) = CONST 
    0x9e0: v9e0(0x20) = ADD v9de(0x20), v9ad(0x0)
    0x9e3: MSTORE v9e0(0x20), v9ab(0x3)
    0x9e4: v9e4(0x20) = CONST 
    0x9e6: v9e6(0x40) = ADD v9e4(0x20), v9e0(0x20)
    0x9e7: v9e7(0x0) = CONST 
    0x9e9: v9e9 = SHA3 v9e7(0x0), v9e6(0x40)
    0x9ea: v9ea(0x0) = CONST 
    0x9ed: v9ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa02: va02 = AND v9ed(0xffffffffffffffffffffffffffffffffffffffff), v90carg1
    0xa03: va03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa18: va18 = AND va03(0xffffffffffffffffffffffffffffffffffffffff), va02
    0xa1a: MSTORE v9ea(0x0), va18
    0xa1b: va1b(0x20) = CONST 
    0xa1d: va1d(0x20) = ADD va1b(0x20), v9ea(0x0)
    0xa20: MSTORE va1d(0x20), v9e9
    0xa21: va21(0x20) = CONST 
    0xa23: va23(0x40) = ADD va21(0x20), va1d(0x20)
    0xa24: va24(0x0) = CONST 
    0xa26: va26 = SHA3 va24(0x0), va23(0x40)
    0xa29: SSTORE va26, v90carg0
    0xa2c: va2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa41: va41 = AND va2c(0xffffffffffffffffffffffffffffffffffffffff), v90carg1
    0xa42: va42 = CALLER 
    0xa43: va43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa58: va58 = AND va43(0xffffffffffffffffffffffffffffffffffffffff), va42
    0xa59: va59(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa7b: va7b(0x40) = CONST 
    0xa7d: va7d = MLOAD va7b(0x40)
    0xa81: MSTORE va7d, v90carg0
    0xa82: va82(0x20) = CONST 
    0xa84: va84 = ADD va82(0x20), va7d
    0xa88: va88(0x40) = CONST 
    0xa8a: va8a = MLOAD va88(0x40)
    0xa8d: va8d = SUB va84, va8a
    0xa8f: LOG3 va8a, va8d, va59(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va58, va41
    0xa90: va90(0x1) = CONST 
    0x87bc: v87bc(0x1381f) = CONST 
    0x87dc: JUMP v87bc(0x1381f)

    Begin block 0x1381f
    prev=[0x9a9], succ=[]
    =================================
    0x13824: RETURNPRIVATE v90carg2, va90(0x1)

}

function 0xe7b(ve7barg0) private {
    Begin block 0xe7b
    prev=[], succ=[0xed5, 0xed9]
    =================================
    0xe7c: ve7c(0x0) = CONST 
    0xe7e: ve7e(0x1) = CONST 
    0xe80: ve80(0x0) = CONST 
    0xe83: ve83 = SLOAD ve7e(0x1)
    0xe85: ve85(0x100) = CONST 
    0xe88: ve88(0x1) = EXP ve85(0x100), ve80(0x0)
    0xe8a: ve8a = DIV ve83, ve88(0x1)
    0xe8b: ve8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea0: vea0 = AND ve8b(0xffffffffffffffffffffffffffffffffffffffff), ve8a
    0xea1: vea1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb6: veb6 = AND vea1(0xffffffffffffffffffffffffffffffffffffffff), vea0
    0xeb7: veb7 = CALLER 
    0xeb8: veb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecd: vecd = AND veb8(0xffffffffffffffffffffffffffffffffffffffff), veb7
    0xece: vece = EQ vecd, veb6
    0xecf: vecf = ISZERO vece
    0xed0: ved0 = ISZERO vecf
    0xed1: ved1(0xed9) = CONST 
    0xed4: JUMPI ved1(0xed9), ved0

    Begin block 0xed5
    prev=[0xe7b], succ=[]
    =================================
    0xed5: ved5(0x0) = CONST 
    0xed8: REVERT ved5(0x0), ved5(0x0)

    Begin block 0xed9
    prev=[0xe7b], succ=[0xf52, 0xf5b]
    =================================
    0xeda: veda = ADDRESS 
    0xedb: vedb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef0: vef0 = AND vedb(0xffffffffffffffffffffffffffffffffffffffff), veda
    0xef1: vef1 = BALANCE vef0
    0xef4: vef4(0x1) = CONST 
    0xef6: vef6(0x0) = CONST 
    0xef9: vef9 = SLOAD vef4(0x1)
    0xefb: vefb(0x100) = CONST 
    0xefe: vefe(0x1) = EXP vefb(0x100), vef6(0x0)
    0xf00: vf00 = DIV vef9, vefe(0x1)
    0xf01: vf01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf16: vf16 = AND vf01(0xffffffffffffffffffffffffffffffffffffffff), vf00
    0xf17: vf17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2c: vf2c = AND vf17(0xffffffffffffffffffffffffffffffffffffffff), vf16
    0xf2d: vf2d(0x8fc) = CONST 
    0xf33: vf33 = ISZERO vef1
    0xf34: vf34 = MUL vf33, vf2d(0x8fc)
    0xf36: vf36(0x40) = CONST 
    0xf38: vf38 = MLOAD vf36(0x40)
    0xf39: vf39(0x0) = CONST 
    0xf3b: vf3b(0x40) = CONST 
    0xf3d: vf3d = MLOAD vf3b(0x40)
    0xf40: vf40 = SUB vf38, vf3d
    0xf45: vf45 = CALL vf34, vf2c, vef1, vf3d, vf40, vf3d, vf39(0x0)
    0xf4b: vf4b = ISZERO vf45
    0xf4d: vf4d = ISZERO vf4b
    0xf4e: vf4e(0xf5b) = CONST 
    0xf51: JUMPI vf4e(0xf5b), vf4d

    Begin block 0xf52
    prev=[0xed9], succ=[]
    =================================
    0xf52: vf52 = RETURNDATASIZE 
    0xf53: vf53(0x0) = CONST 
    0xf56: RETURNDATACOPY vf53(0x0), vf53(0x0), vf52
    0xf57: vf57 = RETURNDATASIZE 
    0xf58: vf58(0x0) = CONST 
    0xf5a: REVERT vf58(0x0), vf57

    Begin block 0xf5b
    prev=[0xed9], succ=[]
    =================================
    0xf5e: RETURNPRIVATE ve7barg0

}

