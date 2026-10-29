// ---- Gigahorse recovered facts ----
// Contract: b04_contract_118
// Public functions (24):
//   PauseICO()  [0xcf5ae516]
//   ResumeICO()  [0xcd7a2c3b]
//   _price_tokn()  [0x61f127dd]
//   _totalsupply()  [0xa393dc44]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   bonus()  [0x75b4d78c]
//   decimals()  [0x313ce567]
//   drain()  [0x9890220b]
//   end_ICO()  [0x2c3d7f6]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   postico_startdate()  [0x9329f2fe]
//   priceFactor()  [0xdfb2866d]
//   setpricefactor(uint256)  [0xdf12532]
//   stage()  [0xc040e6b8]
//   start_POSTICO()  [0xd0169f4c]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (14 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x6, bytes 1-20, width 20 bytes (address-sized)   [stor0x6_1_20]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xc, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xf_0_0]
// Access-guarded functions (9):
//   PauseICO() guarded by stor0x1_0_19 [owner/access-guarded]
//   ResumeICO() guarded by stor0x1_0_19 [owner/access-guarded]
//   end_ICO() guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by CONSTANT_0x0
//   fallback() guarded by stor0x1_0_19 [owner/access-guarded]
//   setpricefactor(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   start_POSTICO() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0xb
//   transferFrom(address,address,uint256) guarded by 0xc
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x368f8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x278f8: v278f8(0x368f8) = CONST 
    0x27918: JUMPI v278f8(0x368f8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x372f8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2c3d7f6) = CONST 
    0x3c: v3c = EQ v37(0x2c3d7f6), v35
    0x282f8: v282f8(0x372f8) = CONST 
    0x28318: JUMPI v282f8(0x372f8), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x37cf8]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x28cf8: v28cf8(0x37cf8) = CONST 
    0x28d18: JUMPI v28cf8(0x37cf8), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x386f8]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x296f8: v296f8(0x386f8) = CONST 
    0x29718: JUMPI v296f8(0x386f8), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x390f8]
    =================================
    0x58: v58(0xdf12532) = CONST 
    0x5d: v5d = EQ v58(0xdf12532), v35
    0x2a0f8: v2a0f8(0x390f8) = CONST 
    0x2a118: JUMPI v2a0f8(0x390f8), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x39af8]
    =================================
    0x63: v63(0x18160ddd) = CONST 
    0x68: v68 = EQ v63(0x18160ddd), v35
    0x2aaf8: v2aaf8(0x39af8) = CONST 
    0x2ab18: JUMPI v2aaf8(0x39af8), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x3a4f8]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x2b4f8: v2b4f8(0x3a4f8) = CONST 
    0x2b518: JUMPI v2b4f8(0x3a4f8), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3aef8]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x2bef8: v2bef8(0x3aef8) = CONST 
    0x2bf18: JUMPI v2bef8(0x3aef8), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3b8f8]
    =================================
    0x84: v84(0x61f127dd) = CONST 
    0x89: v89 = EQ v84(0x61f127dd), v35
    0x2c8f8: v2c8f8(0x3b8f8) = CONST 
    0x2c918: JUMPI v2c8f8(0x3b8f8), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3c2f8]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x2d2f8: v2d2f8(0x3c2f8) = CONST 
    0x2d318: JUMPI v2d2f8(0x3c2f8), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3ccf8]
    =================================
    0x9a: v9a(0x75b4d78c) = CONST 
    0x9f: v9f = EQ v9a(0x75b4d78c), v35
    0x2dcf8: v2dcf8(0x3ccf8) = CONST 
    0x2dd18: JUMPI v2dcf8(0x3ccf8), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3d6f8]
    =================================
    0xa5: va5(0x8da5cb5b) = CONST 
    0xaa: vaa = EQ va5(0x8da5cb5b), v35
    0x2e6f8: v2e6f8(0x3d6f8) = CONST 
    0x2e718: JUMPI v2e6f8(0x3d6f8), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3e0f8]
    =================================
    0xb0: vb0(0x9329f2fe) = CONST 
    0xb5: vb5 = EQ vb0(0x9329f2fe), v35
    0x2f0f8: v2f0f8(0x3e0f8) = CONST 
    0x2f118: JUMPI v2f0f8(0x3e0f8), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3eaf8]
    =================================
    0xbb: vbb(0x95d89b41) = CONST 
    0xc0: vc0 = EQ vbb(0x95d89b41), v35
    0x2faf8: v2faf8(0x3eaf8) = CONST 
    0x2fb18: JUMPI v2faf8(0x3eaf8), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3f4f8]
    =================================
    0xc6: vc6(0x9890220b) = CONST 
    0xcb: vcb = EQ vc6(0x9890220b), v35
    0x304f8: v304f8(0x3f4f8) = CONST 
    0x30518: JUMPI v304f8(0x3f4f8), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3fef8]
    =================================
    0xd1: vd1(0xa393dc44) = CONST 
    0xd6: vd6 = EQ vd1(0xa393dc44), v35
    0x30ef8: v30ef8(0x3fef8) = CONST 
    0x30f18: JUMPI v30ef8(0x3fef8), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x408f8]
    =================================
    0xdc: vdc(0xa9059cbb) = CONST 
    0xe1: ve1 = EQ vdc(0xa9059cbb), v35
    0x318f8: v318f8(0x408f8) = CONST 
    0x31918: JUMPI v318f8(0x408f8), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x412f8]
    =================================
    0xe7: ve7(0xc040e6b8) = CONST 
    0xec: vec = EQ ve7(0xc040e6b8), v35
    0x322f8: v322f8(0x412f8) = CONST 
    0x32318: JUMPI v322f8(0x412f8), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x41cf8]
    =================================
    0xf2: vf2(0xcd7a2c3b) = CONST 
    0xf7: vf7 = EQ vf2(0xcd7a2c3b), v35
    0x32cf8: v32cf8(0x41cf8) = CONST 
    0x32d18: JUMPI v32cf8(0x41cf8), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x426f8]
    =================================
    0xfd: vfd(0xcf5ae516) = CONST 
    0x102: v102 = EQ vfd(0xcf5ae516), v35
    0x336f8: v336f8(0x426f8) = CONST 
    0x33718: JUMPI v336f8(0x426f8), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x430f8]
    =================================
    0x108: v108(0xd0169f4c) = CONST 
    0x10d: v10d = EQ v108(0xd0169f4c), v35
    0x340f8: v340f8(0x430f8) = CONST 
    0x34118: JUMPI v340f8(0x430f8), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x43af8]
    =================================
    0x113: v113(0xdd62ed3e) = CONST 
    0x118: v118 = EQ v113(0xdd62ed3e), v35
    0x34af8: v34af8(0x43af8) = CONST 
    0x34b18: JUMPI v34af8(0x43af8), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x444f8]
    =================================
    0x11e: v11e(0xdfb2866d) = CONST 
    0x123: v123 = EQ v11e(0xdfb2866d), v35
    0x354f8: v354f8(0x444f8) = CONST 
    0x35518: JUMPI v354f8(0x444f8), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x368f8, 0x44ef8]
    =================================
    0x129: v129(0xf2fde38b) = CONST 
    0x12e: v12e = EQ v129(0xf2fde38b), v35
    0x35ef8: v35ef8(0x44ef8) = CONST 
    0x35f18: JUMPI v35ef8(0x44ef8), v12e

    Begin block 0x368f8
    prev=[0x0, 0x128], succ=[]
    =================================
    0x36918: v36918(0x133) = CONST 
    0x36938: CALLPRIVATE v36918(0x133)

    Begin block 0x44ef8
    prev=[0x128], succ=[]
    =================================
    0x44f18: v44f18(0x7ce) = CONST 
    0x44f38: CALLPRIVATE v44f18(0x7ce)

    Begin block 0x444f8
    prev=[0x11d], succ=[]
    =================================
    0x44518: v44518(0x7a3) = CONST 
    0x44538: CALLPRIVATE v44518(0x7a3)

    Begin block 0x43af8
    prev=[0x112], succ=[]
    =================================
    0x43b18: v43b18(0x72c) = CONST 
    0x43b38: CALLPRIVATE v43b18(0x72c)

    Begin block 0x430f8
    prev=[0x107], succ=[]
    =================================
    0x43118: v43118(0x715) = CONST 
    0x43138: CALLPRIVATE v43118(0x715)

    Begin block 0x426f8
    prev=[0xfc], succ=[]
    =================================
    0x42718: v42718(0x6fe) = CONST 
    0x42738: CALLPRIVATE v42718(0x6fe)

    Begin block 0x41cf8
    prev=[0xf1], succ=[]
    =================================
    0x41d18: v41d18(0x6e7) = CONST 
    0x41d38: CALLPRIVATE v41d18(0x6e7)

    Begin block 0x412f8
    prev=[0xe6], succ=[]
    =================================
    0x41318: v41318(0x6ae) = CONST 
    0x41338: CALLPRIVATE v41318(0x6ae)

    Begin block 0x408f8
    prev=[0xdb], succ=[]
    =================================
    0x40918: v40918(0x649) = CONST 
    0x40938: CALLPRIVATE v40918(0x649)

    Begin block 0x3fef8
    prev=[0xd0], succ=[]
    =================================
    0x3ff18: v3ff18(0x61e) = CONST 
    0x3ff38: CALLPRIVATE v3ff18(0x61e)

    Begin block 0x3f4f8
    prev=[0xc5], succ=[]
    =================================
    0x3f518: v3f518(0x607) = CONST 
    0x3f538: CALLPRIVATE v3f518(0x607)

    Begin block 0x3eaf8
    prev=[0xba], succ=[]
    =================================
    0x3eb18: v3eb18(0x577) = CONST 
    0x3eb38: CALLPRIVATE v3eb18(0x577)

    Begin block 0x3e0f8
    prev=[0xaf], succ=[]
    =================================
    0x3e118: v3e118(0x54c) = CONST 
    0x3e138: CALLPRIVATE v3e118(0x54c)

    Begin block 0x3d6f8
    prev=[0xa4], succ=[]
    =================================
    0x3d718: v3d718(0x4f5) = CONST 
    0x3d738: CALLPRIVATE v3d718(0x4f5)

    Begin block 0x3ccf8
    prev=[0x99], succ=[]
    =================================
    0x3cd18: v3cd18(0x4ca) = CONST 
    0x3cd38: CALLPRIVATE v3cd18(0x4ca)

    Begin block 0x3c2f8
    prev=[0x8e], succ=[]
    =================================
    0x3c318: v3c318(0x473) = CONST 
    0x3c338: CALLPRIVATE v3c318(0x473)

    Begin block 0x3b8f8
    prev=[0x83], succ=[]
    =================================
    0x3b918: v3b918(0x448) = CONST 
    0x3b938: CALLPRIVATE v3b918(0x448)

    Begin block 0x3aef8
    prev=[0x78], succ=[]
    =================================
    0x3af18: v3af18(0x417) = CONST 
    0x3af38: CALLPRIVATE v3af18(0x417)

    Begin block 0x3a4f8
    prev=[0x6d], succ=[]
    =================================
    0x3a518: v3a518(0x392) = CONST 
    0x3a538: CALLPRIVATE v3a518(0x392)

    Begin block 0x39af8
    prev=[0x62], succ=[]
    =================================
    0x39b18: v39b18(0x367) = CONST 
    0x39b38: CALLPRIVATE v39b18(0x367)

    Begin block 0x390f8
    prev=[0x57], succ=[]
    =================================
    0x39118: v39118(0x33a) = CONST 
    0x39138: CALLPRIVATE v39118(0x33a)

    Begin block 0x386f8
    prev=[0x4c], succ=[]
    =================================
    0x38718: v38718(0x2d5) = CONST 
    0x38738: CALLPRIVATE v38718(0x2d5)

    Begin block 0x37cf8
    prev=[0x41], succ=[]
    =================================
    0x37d18: v37d18(0x245) = CONST 
    0x37d38: CALLPRIVATE v37d18(0x245)

    Begin block 0x372f8
    prev=[0xd], succ=[]
    =================================
    0x37318: v37318(0x22e) = CONST 
    0x37338: CALLPRIVATE v37318(0x22e)

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[0x13e, 0x13f]
    =================================
    0x134: v134(0x3) = CONST 
    0x138: v138(0x0) = GT v134(0x3), v134(0x3)
    0x139: v139(0x1) = ISZERO v138(0x0)
    0x13a: v13a(0x13f) = CONST 
    0x13d: JUMPI v13a(0x13f), v139(0x1)

    Begin block 0x13e
    prev=[0x133], succ=[]
    =================================
    0x13e: THROW 

    Begin block 0x13f
    prev=[0x133], succ=[0x159, 0x15a]
    =================================
    0x140: v140(0xf) = CONST 
    0x142: v142(0x0) = CONST 
    0x145: v145 = SLOAD v140(0xf)
    0x147: v147(0x100) = CONST 
    0x14a: v14a(0x1) = EXP v147(0x100), v142(0x0)
    0x14c: v14c = DIV v145, v14a(0x1)
    0x14d: v14d(0xff) = CONST 
    0x14f: v14f = AND v14d(0xff), v14c
    0x150: v150(0x3) = CONST 
    0x153: v153 = GT v14f, v150(0x3)
    0x154: v154 = ISZERO v153
    0x155: v155(0x15a) = CONST 
    0x158: JUMPI v155(0x15a), v154

    Begin block 0x159
    prev=[0x13f], succ=[]
    =================================
    0x159: THROW 

    Begin block 0x15a
    prev=[0x13f], succ=[0x163, 0x167]
    =================================
    0x15b: v15b = EQ v14f, v134(0x3)
    0x15c: v15c = ISZERO v15b
    0x15d: v15d = ISZERO v15c
    0x15e: v15e = ISZERO v15d
    0x15f: v15f(0x167) = CONST 
    0x162: JUMPI v15f(0x167), v15e

    Begin block 0x163
    prev=[0x15a], succ=[]
    =================================
    0x163: v163(0x0) = CONST 
    0x166: REVERT v163(0x0), v163(0x0)

    Begin block 0x167
    prev=[0x15a], succ=[0x17f, 0x1d2]
    =================================
    0x168: v168(0x6) = CONST 
    0x16a: v16a(0x0) = CONST 
    0x16d: v16d = SLOAD v168(0x6)
    0x16f: v16f(0x100) = CONST 
    0x172: v172(0x1) = EXP v16f(0x100), v16a(0x0)
    0x174: v174 = DIV v16d, v172(0x1)
    0x175: v175(0xff) = CONST 
    0x177: v177 = AND v175(0xff), v174
    0x178: v178 = ISZERO v177
    0x17a: v17a = ISZERO v178
    0x17b: v17b(0x1d2) = CONST 
    0x17e: JUMPI v17b(0x1d2), v17a

    Begin block 0x17f
    prev=[0x167], succ=[0x1d2]
    =================================
    0x180: v180(0x1) = CONST 
    0x182: v182(0x0) = CONST 
    0x185: v185 = SLOAD v180(0x1)
    0x187: v187(0x100) = CONST 
    0x18a: v18a(0x1) = EXP v187(0x100), v182(0x0)
    0x18c: v18c = DIV v185, v18a(0x1)
    0x18d: v18d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a2: v1a2 = AND v18d(0xffffffffffffffffffffffffffffffffffffffff), v18c
    0x1a3: v1a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b8: v1b8 = AND v1a3(0xffffffffffffffffffffffffffffffffffffffff), v1a2
    0x1b9: v1b9 = CALLER 
    0x1ba: v1ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cf: v1cf = AND v1ba(0xffffffffffffffffffffffffffffffffffffffff), v1b9
    0x1d0: v1d0 = EQ v1cf, v1b8
    0x1d1: v1d1 = ISZERO v1d0
    0x39f0: v39f0(0x1d2) = CONST 
    0x3a10: JUMP v39f0(0x1d2)

    Begin block 0x1d2
    prev=[0x167, 0x17f], succ=[0x1d9, 0x1dd]
    =================================
    0x1d2_0x0: v1d2_0 = PHI v178, v1d1
    0x1d3: v1d3 = ISZERO v1d2_0
    0x1d4: v1d4 = ISZERO v1d3
    0x1d5: v1d5(0x1dd) = CONST 
    0x1d8: JUMPI v1d5(0x1dd), v1d4

    Begin block 0x1d9
    prev=[0x1d2], succ=[]
    =================================
    0x1d9: v1d9(0x0) = CONST 
    0x1dc: REVERT v1d9(0x0), v1d9(0x0)

    Begin block 0x1dd
    prev=[0x1d2], succ=[0x1fc]
    =================================
    0x1de: v1de(0x219) = CONST 
    0x1e1: v1e1(0x2) = CONST 
    0x1e3: v1e3 = SLOAD v1e1(0x2)
    0x1e4: v1e4(0x20b) = CONST 
    0x1e7: v1e7(0x1fc) = CONST 
    0x1ea: v1ea(0x64) = CONST 
    0x1ec: v1ec(0xa) = CONST 
    0x1ee: v1ee = SLOAD v1ec(0xa)
    0x1ef: v1ef(0x811) = CONST 
    0x1f5: v1f5(0xffffffff) = CONST 
    0x1fa: v1fa(0x811) = AND v1f5(0xffffffff), v1ef(0x811)
    0x1fb: v1fb_0 = CALLPRIVATE v1fa(0x811), v1ea(0x64), v1ee, v1e7(0x1fc)

    Begin block 0x1fc
    prev=[0x1dd], succ=[0x20b]
    =================================
    0x1fd: v1fd = CALLVALUE 
    0x1fe: v1fe(0x811) = CONST 
    0x204: v204(0xffffffff) = CONST 
    0x209: v209(0x811) = AND v204(0xffffffff), v1fe(0x811)
    0x20a: v20a_0 = CALLPRIVATE v209(0x811), v1fb_0, v1fd, v1e4(0x20b)

    Begin block 0x20b
    prev=[0x1fc], succ=[0x84c]
    =================================
    0x20c: v20c(0x84c) = CONST 
    0x212: v212(0xffffffff) = CONST 
    0x217: v217(0x84c) = AND v212(0xffffffff), v20c(0x84c)
    0x218: JUMP v217(0x84c)

    Begin block 0x84c
    prev=[0x20b], succ=[0x859, 0x85a]
    =================================
    0x84d: v84d(0x0) = CONST 
    0x853: v853 = ISZERO v1e3
    0x854: v854 = ISZERO v853
    0x855: v855(0x85a) = CONST 
    0x858: JUMPI v855(0x85a), v854

    Begin block 0x859
    prev=[0x84c], succ=[]
    =================================
    0x859: THROW 

    Begin block 0x85a
    prev=[0x84c], succ=[0x219]
    =================================
    0x85b: v85b = DIV v20a_0, v1e3
    0x866: JUMP v1de(0x219)

    Begin block 0x219
    prev=[0x85a], succ=[0x867]
    =================================
    0x21a: v21a(0x3) = CONST 
    0x21e: SSTORE v21a(0x3), v85b
    0x220: v220(0x22b) = CONST 
    0x223: v223 = CALLER 
    0x224: v224(0x3) = CONST 
    0x226: v226 = SLOAD v224(0x3)
    0x227: v227(0x867) = CONST 
    0x22a: JUMP v227(0x867)

    Begin block 0x867
    prev=[0x219], succ=[0x88a, 0x88e]
    =================================
    0x868: v868(0x0) = CONST 
    0x86c: v86c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x881: v881 = AND v86c(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x882: v882 = EQ v881, v868(0x0)
    0x883: v883 = ISZERO v882
    0x884: v884 = ISZERO v883
    0x885: v885 = ISZERO v884
    0x886: v886(0x88e) = CONST 
    0x889: JUMPI v886(0x88e), v885

    Begin block 0x88a
    prev=[0x867], succ=[]
    =================================
    0x88a: v88a(0x0) = CONST 
    0x88d: REVERT v88a(0x0), v88a(0x0)

    Begin block 0x88e
    prev=[0x867], succ=[0x8d8, 0x8dd]
    =================================
    0x890: v890(0xb) = CONST 
    0x892: v892(0x0) = CONST 
    0x894: v894 = ADDRESS 
    0x895: v895(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8aa: v8aa = AND v895(0xffffffffffffffffffffffffffffffffffffffff), v894
    0x8ab: v8ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c0: v8c0 = AND v8ab(0xffffffffffffffffffffffffffffffffffffffff), v8aa
    0x8c2: MSTORE v892(0x0), v8c0
    0x8c3: v8c3(0x20) = CONST 
    0x8c5: v8c5(0x20) = ADD v8c3(0x20), v892(0x0)
    0x8c8: MSTORE v8c5(0x20), v890(0xb)
    0x8c9: v8c9(0x20) = CONST 
    0x8cb: v8cb(0x40) = ADD v8c9(0x20), v8c5(0x20)
    0x8cc: v8cc(0x0) = CONST 
    0x8ce: v8ce = SHA3 v8cc(0x0), v8cb(0x40)
    0x8cf: v8cf = SLOAD v8ce
    0x8d0: v8d0 = LT v8cf, v226
    0x8d1: v8d1 = ISZERO v8d0
    0x8d3: v8d3 = ISZERO v8d1
    0x8d4: v8d4(0x8dd) = CONST 
    0x8d7: JUMPI v8d4(0x8dd), v8d3

    Begin block 0x8d8
    prev=[0x88e], succ=[0x8dd]
    =================================
    0x8d9: v8d9(0x0) = CONST 
    0x8dc: v8dc = GT v226, v8d9(0x0)
    0x75f0: v75f0(0x8dd) = CONST 
    0x7610: JUMP v75f0(0x8dd)

    Begin block 0x8dd
    prev=[0x88e, 0x8d8], succ=[0x8e4, 0x8e8]
    =================================
    0x8dd_0x0: v8dd_0 = PHI v8d1, v8dc
    0x8de: v8de = ISZERO v8dd_0
    0x8df: v8df = ISZERO v8de
    0x8e0: v8e0(0x8e8) = CONST 
    0x8e3: JUMPI v8e0(0x8e8), v8df

    Begin block 0x8e4
    prev=[0x8dd], succ=[]
    =================================
    0x8e4: v8e4(0x0) = CONST 
    0x8e7: REVERT v8e4(0x0), v8e4(0x0)

    Begin block 0x8e8
    prev=[0x8dd], succ=[0x93a]
    =================================
    0x8e9: v8e9(0x93a) = CONST 
    0x8ed: v8ed(0xb) = CONST 
    0x8ef: v8ef(0x0) = CONST 
    0x8f1: v8f1 = ADDRESS 
    0x8f2: v8f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x907: v907 = AND v8f2(0xffffffffffffffffffffffffffffffffffffffff), v8f1
    0x908: v908(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91d: v91d = AND v908(0xffffffffffffffffffffffffffffffffffffffff), v907
    0x91f: MSTORE v8ef(0x0), v91d
    0x920: v920(0x20) = CONST 
    0x922: v922(0x20) = ADD v920(0x20), v8ef(0x0)
    0x925: MSTORE v922(0x20), v8ed(0xb)
    0x926: v926(0x20) = CONST 
    0x928: v928(0x40) = ADD v926(0x20), v922(0x20)
    0x929: v929(0x0) = CONST 
    0x92b: v92b = SHA3 v929(0x0), v928(0x40)
    0x92c: v92c = SLOAD v92b
    0x92d: v92d(0x1c9b) = CONST 
    0x933: v933(0xffffffff) = CONST 
    0x938: v938(0x1c9b) = AND v933(0xffffffff), v92d(0x1c9b)
    0x939: v939_0 = CALLPRIVATE v938(0x1c9b), v226, v92c, v8e9(0x93a)

    Begin block 0x93a
    prev=[0x8e8], succ=[0x9cf]
    =================================
    0x93b: v93b(0xb) = CONST 
    0x93d: v93d(0x0) = CONST 
    0x93f: v93f = ADDRESS 
    0x940: v940(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x955: v955 = AND v940(0xffffffffffffffffffffffffffffffffffffffff), v93f
    0x956: v956(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96b: v96b = AND v956(0xffffffffffffffffffffffffffffffffffffffff), v955
    0x96d: MSTORE v93d(0x0), v96b
    0x96e: v96e(0x20) = CONST 
    0x970: v970(0x20) = ADD v96e(0x20), v93d(0x0)
    0x973: MSTORE v970(0x20), v93b(0xb)
    0x974: v974(0x20) = CONST 
    0x976: v976(0x40) = ADD v974(0x20), v970(0x20)
    0x977: v977(0x0) = CONST 
    0x979: v979 = SHA3 v977(0x0), v976(0x40)
    0x97c: SSTORE v979, v939_0
    0x97e: v97e(0x9cf) = CONST 
    0x982: v982(0xb) = CONST 
    0x984: v984(0x0) = CONST 
    0x987: v987(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99c: v99c = AND v987(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x99d: v99d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b2: v9b2 = AND v99d(0xffffffffffffffffffffffffffffffffffffffff), v99c
    0x9b4: MSTORE v984(0x0), v9b2
    0x9b5: v9b5(0x20) = CONST 
    0x9b7: v9b7(0x20) = ADD v9b5(0x20), v984(0x0)
    0x9ba: MSTORE v9b7(0x20), v982(0xb)
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd(0x40) = ADD v9bb(0x20), v9b7(0x20)
    0x9be: v9be(0x0) = CONST 
    0x9c0: v9c0 = SHA3 v9be(0x0), v9bd(0x40)
    0x9c1: v9c1 = SLOAD v9c0
    0x9c2: v9c2(0x1cb4) = CONST 
    0x9c8: v9c8(0xffffffff) = CONST 
    0x9cd: v9cd(0x1cb4) = AND v9c8(0xffffffff), v9c2(0x1cb4)
    0x9ce: v9ce_0 = CALLPRIVATE v9cd(0x1cb4), v226, v9c1, v97e(0x9cf)

    Begin block 0x9cf
    prev=[0x93a], succ=[0x22b]
    =================================
    0x9d0: v9d0(0xb) = CONST 
    0x9d2: v9d2(0x0) = CONST 
    0x9d5: v9d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ea: v9ea = AND v9d5(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x9eb: v9eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa00: va00 = AND v9eb(0xffffffffffffffffffffffffffffffffffffffff), v9ea
    0xa02: MSTORE v9d2(0x0), va00
    0xa03: va03(0x20) = CONST 
    0xa05: va05(0x20) = ADD va03(0x20), v9d2(0x0)
    0xa08: MSTORE va05(0x20), v9d0(0xb)
    0xa09: va09(0x20) = CONST 
    0xa0b: va0b(0x40) = ADD va09(0x20), va05(0x20)
    0xa0c: va0c(0x0) = CONST 
    0xa0e: va0e = SHA3 va0c(0x0), va0b(0x40)
    0xa11: SSTORE va0e, v9ce_0
    0xa14: va14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa29: va29 = AND va14(0xffffffffffffffffffffffffffffffffffffffff), v223
    0xa2a: va2a = ADDRESS 
    0xa2b: va2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa40: va40 = AND va2b(0xffffffffffffffffffffffffffffffffffffffff), va2a
    0xa41: va41(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa63: va63(0x40) = CONST 
    0xa65: va65 = MLOAD va63(0x40)
    0xa69: MSTORE va65, v226
    0xa6a: va6a(0x20) = CONST 
    0xa6c: va6c = ADD va6a(0x20), va65
    0xa70: va70(0x40) = CONST 
    0xa72: va72 = MLOAD va70(0x40)
    0xa75: va75 = SUB va6c, va72
    0xa77: LOG3 va72, va75, va41(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va40, va29
    0xa78: va78(0x1) = CONST 
    0xa80: JUMP v220(0x22b)

    Begin block 0x22b
    prev=[0x9cf], succ=[]
    =================================
    0x22d: STOP 

}

function 0x135d(v135darg0) private {
    Begin block 0x135d
    prev=[], succ=[0x13b7, 0x13bb]
    =================================
    0x135e: v135e(0x0) = CONST 
    0x1360: v1360(0x1) = CONST 
    0x1362: v1362(0x0) = CONST 
    0x1365: v1365 = SLOAD v1360(0x1)
    0x1367: v1367(0x100) = CONST 
    0x136a: v136a(0x1) = EXP v1367(0x100), v1362(0x0)
    0x136c: v136c = DIV v1365, v136a(0x1)
    0x136d: v136d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1382: v1382 = AND v136d(0xffffffffffffffffffffffffffffffffffffffff), v136c
    0x1383: v1383(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1398: v1398 = AND v1383(0xffffffffffffffffffffffffffffffffffffffff), v1382
    0x1399: v1399 = CALLER 
    0x139a: v139a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13af: v13af = AND v139a(0xffffffffffffffffffffffffffffffffffffffff), v1399
    0x13b0: v13b0 = EQ v13af, v1398
    0x13b1: v13b1 = ISZERO v13b0
    0x13b2: v13b2 = ISZERO v13b1
    0x13b3: v13b3(0x13bb) = CONST 
    0x13b6: JUMPI v13b3(0x13bb), v13b2

    Begin block 0x13b7
    prev=[0x135d], succ=[]
    =================================
    0x13b7: v13b7(0x0) = CONST 
    0x13ba: REVERT v13b7(0x0), v13b7(0x0)

    Begin block 0x13bb
    prev=[0x135d], succ=[0x1434, 0x143d]
    =================================
    0x13bc: v13bc = ADDRESS 
    0x13bf: v13bf(0x6) = CONST 
    0x13c1: v13c1(0x1) = CONST 
    0x13c4: v13c4 = SLOAD v13bf(0x6)
    0x13c6: v13c6(0x100) = CONST 
    0x13c9: v13c9(0x100) = EXP v13c6(0x100), v13c1(0x1)
    0x13cb: v13cb = DIV v13c4, v13c9(0x100)
    0x13cc: v13cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e1: v13e1 = AND v13cc(0xffffffffffffffffffffffffffffffffffffffff), v13cb
    0x13e2: v13e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f7: v13f7 = AND v13e2(0xffffffffffffffffffffffffffffffffffffffff), v13e1
    0x13f8: v13f8(0x8fc) = CONST 
    0x13fc: v13fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1411: v1411 = AND v13fc(0xffffffffffffffffffffffffffffffffffffffff), v13bc
    0x1412: v1412 = BALANCE v1411
    0x1415: v1415 = ISZERO v1412
    0x1416: v1416 = MUL v1415, v13f8(0x8fc)
    0x1418: v1418(0x40) = CONST 
    0x141a: v141a = MLOAD v1418(0x40)
    0x141b: v141b(0x0) = CONST 
    0x141d: v141d(0x40) = CONST 
    0x141f: v141f = MLOAD v141d(0x40)
    0x1422: v1422 = SUB v141a, v141f
    0x1427: v1427 = CALL v1416, v13f7, v1412, v141f, v1422, v141f, v141b(0x0)
    0x142d: v142d = ISZERO v1427
    0x142f: v142f = ISZERO v142d
    0x1430: v1430(0x143d) = CONST 
    0x1433: JUMPI v1430(0x143d), v142f

    Begin block 0x1434
    prev=[0x13bb], succ=[]
    =================================
    0x1434: v1434 = RETURNDATASIZE 
    0x1435: v1435(0x0) = CONST 
    0x1438: RETURNDATACOPY v1435(0x0), v1435(0x0), v1434
    0x1439: v1439 = RETURNDATASIZE 
    0x143a: v143a(0x0) = CONST 
    0x143c: REVERT v143a(0x0), v1439

    Begin block 0x143d
    prev=[0x13bb], succ=[]
    =================================
    0x1440: RETURNPRIVATE v135darg0

}

function 0x1c9b(v1c9barg0, v1c9barg1, v1c9barg2) private {
    Begin block 0x1c9b
    prev=[], succ=[0x1ca8, 0x1ca9]
    =================================
    0x1c9c: v1c9c(0x0) = CONST 
    0x1ca0: v1ca0 = GT v1c9barg0, v1c9barg1
    0x1ca1: v1ca1 = ISZERO v1ca0
    0x1ca2: v1ca2 = ISZERO v1ca1
    0x1ca3: v1ca3 = ISZERO v1ca2
    0x1ca4: v1ca4(0x1ca9) = CONST 
    0x1ca7: JUMPI v1ca4(0x1ca9), v1ca3

    Begin block 0x1ca8
    prev=[0x1c9b], succ=[]
    =================================
    0x1ca8: THROW 

    Begin block 0x1ca9
    prev=[0x1c9b], succ=[]
    =================================
    0x1cac: v1cac = SUB v1c9barg1, v1c9barg0
    0x1cb3: RETURNPRIVATE v1c9barg2, v1cac

}

function 0x1cb4(v1cb4arg0, v1cb4arg1, v1cb4arg2) private {
    Begin block 0x1cb4
    prev=[], succ=[0x1cc7, 0x1cc8]
    =================================
    0x1cb5: v1cb5(0x0) = CONST 
    0x1cba: v1cba = ADD v1cb4arg1, v1cb4arg0
    0x1cbf: v1cbf = LT v1cba, v1cb4arg1
    0x1cc0: v1cc0 = ISZERO v1cbf
    0x1cc1: v1cc1 = ISZERO v1cc0
    0x1cc2: v1cc2 = ISZERO v1cc1
    0x1cc3: v1cc3(0x1cc8) = CONST 
    0x1cc6: JUMPI v1cc3(0x1cc8), v1cc2

    Begin block 0x1cc7
    prev=[0x1cb4], succ=[]
    =================================
    0x1cc7: THROW 

    Begin block 0x1cc8
    prev=[0x1cb4], succ=[]
    =================================
    0x1cd1: RETURNPRIVATE v1cb4arg2, v1cba

}

function end_ICO()() public {
    Begin block 0x22e
    prev=[], succ=[0x236, 0x23a]
    =================================
    0x22f: v22f = CALLVALUE 
    0x231: v231 = ISZERO v22f
    0x232: v232(0x23a) = CONST 
    0x235: JUMPI v232(0x23a), v231

    Begin block 0x236
    prev=[0x22e], succ=[]
    =================================
    0x236: v236(0x0) = CONST 
    0x239: REVERT v236(0x0), v236(0x0)

    Begin block 0x23a
    prev=[0x22e], succ=[0xa81]
    =================================
    0x23c: v23c(0x243) = CONST 
    0x23f: v23f(0xa81) = CONST 
    0x242: JUMP v23f(0xa81)

    Begin block 0xa81
    prev=[0x23a], succ=[0xadb, 0xadf]
    =================================
    0xa82: va82(0x0) = CONST 
    0xa84: va84(0x1) = CONST 
    0xa86: va86(0x0) = CONST 
    0xa89: va89 = SLOAD va84(0x1)
    0xa8b: va8b(0x100) = CONST 
    0xa8e: va8e(0x1) = EXP va8b(0x100), va86(0x0)
    0xa90: va90 = DIV va89, va8e(0x1)
    0xa91: va91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa6: vaa6 = AND va91(0xffffffffffffffffffffffffffffffffffffffff), va90
    0xaa7: vaa7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabc: vabc = AND vaa7(0xffffffffffffffffffffffffffffffffffffffff), vaa6
    0xabd: vabd = CALLER 
    0xabe: vabe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad3: vad3 = AND vabe(0xffffffffffffffffffffffffffffffffffffffff), vabd
    0xad4: vad4 = EQ vad3, vabc
    0xad5: vad5 = ISZERO vad4
    0xad6: vad6 = ISZERO vad5
    0xad7: vad7(0xadf) = CONST 
    0xada: JUMPI vad7(0xadf), vad6

    Begin block 0xadb
    prev=[0xa81], succ=[]
    =================================
    0xadb: vadb(0x0) = CONST 
    0xade: REVERT vadb(0x0), vadb(0x0)

    Begin block 0xadf
    prev=[0xa81], succ=[0xafd, 0xafe]
    =================================
    0xae0: vae0(0x3) = CONST 
    0xae2: vae2(0xf) = CONST 
    0xae4: vae4(0x0) = CONST 
    0xae6: vae6(0x100) = CONST 
    0xae9: vae9(0x1) = EXP vae6(0x100), vae4(0x0)
    0xaeb: vaeb = SLOAD vae2(0xf)
    0xaed: vaed(0xff) = CONST 
    0xaef: vaef(0xff) = MUL vaed(0xff), vae9(0x1)
    0xaf0: vaf0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaef(0xff)
    0xaf1: vaf1 = AND vaf0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaeb
    0xaf4: vaf4(0x3) = CONST 
    0xaf7: vaf7(0x0) = GT vae0(0x3), vaf4(0x3)
    0xaf8: vaf8(0x1) = ISZERO vaf7(0x0)
    0xaf9: vaf9(0xafe) = CONST 
    0xafc: JUMPI vaf9(0xafe), vaf8(0x1)

    Begin block 0xafd
    prev=[0xadf], succ=[]
    =================================
    0xafd: THROW 

    Begin block 0xafe
    prev=[0xadf], succ=[0xbf8]
    =================================
    0xaff: vaff = MUL vae0(0x3), vae9(0x1)
    0xb00: vb00 = OR vaff, vaf1
    0xb02: SSTORE vae2(0xf), vb00
    0xb04: vb04(0xb) = CONST 
    0xb06: vb06(0x0) = CONST 
    0xb08: vb08 = ADDRESS 
    0xb09: vb09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1e: vb1e = AND vb09(0xffffffffffffffffffffffffffffffffffffffff), vb08
    0xb1f: vb1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb34: vb34 = AND vb1f(0xffffffffffffffffffffffffffffffffffffffff), vb1e
    0xb36: MSTORE vb06(0x0), vb34
    0xb37: vb37(0x20) = CONST 
    0xb39: vb39(0x20) = ADD vb37(0x20), vb06(0x0)
    0xb3c: MSTORE vb39(0x20), vb04(0xb)
    0xb3d: vb3d(0x20) = CONST 
    0xb3f: vb3f(0x40) = ADD vb3d(0x20), vb39(0x20)
    0xb40: vb40(0x0) = CONST 
    0xb42: vb42 = SHA3 vb40(0x0), vb3f(0x40)
    0xb43: vb43 = SLOAD vb42
    0xb46: vb46(0xbf8) = CONST 
    0xb49: vb49(0xb) = CONST 
    0xb4b: vb4b(0x0) = CONST 
    0xb4d: vb4d = ADDRESS 
    0xb4e: vb4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb63: vb63 = AND vb4e(0xffffffffffffffffffffffffffffffffffffffff), vb4d
    0xb64: vb64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb79: vb79 = AND vb64(0xffffffffffffffffffffffffffffffffffffffff), vb63
    0xb7b: MSTORE vb4b(0x0), vb79
    0xb7c: vb7c(0x20) = CONST 
    0xb7e: vb7e(0x20) = ADD vb7c(0x20), vb4b(0x0)
    0xb81: MSTORE vb7e(0x20), vb49(0xb)
    0xb82: vb82(0x20) = CONST 
    0xb84: vb84(0x40) = ADD vb82(0x20), vb7e(0x20)
    0xb85: vb85(0x0) = CONST 
    0xb87: vb87 = SHA3 vb85(0x0), vb84(0x40)
    0xb88: vb88 = SLOAD vb87
    0xb89: vb89(0xb) = CONST 
    0xb8b: vb8b(0x0) = CONST 
    0xb8d: vb8d(0x1) = CONST 
    0xb8f: vb8f(0x0) = CONST 
    0xb92: vb92 = SLOAD vb8d(0x1)
    0xb94: vb94(0x100) = CONST 
    0xb97: vb97(0x1) = EXP vb94(0x100), vb8f(0x0)
    0xb99: vb99 = DIV vb92, vb97(0x1)
    0xb9a: vb9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbaf: vbaf = AND vb9a(0xffffffffffffffffffffffffffffffffffffffff), vb99
    0xbb0: vbb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc5: vbc5 = AND vbb0(0xffffffffffffffffffffffffffffffffffffffff), vbaf
    0xbc6: vbc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdb: vbdb = AND vbc6(0xffffffffffffffffffffffffffffffffffffffff), vbc5
    0xbdd: MSTORE vb8b(0x0), vbdb
    0xbde: vbde(0x20) = CONST 
    0xbe0: vbe0(0x20) = ADD vbde(0x20), vb8b(0x0)
    0xbe3: MSTORE vbe0(0x20), vb89(0xb)
    0xbe4: vbe4(0x20) = CONST 
    0xbe6: vbe6(0x40) = ADD vbe4(0x20), vbe0(0x20)
    0xbe7: vbe7(0x0) = CONST 
    0xbe9: vbe9 = SHA3 vbe7(0x0), vbe6(0x40)
    0xbea: vbea = SLOAD vbe9
    0xbeb: vbeb(0x1cb4) = CONST 
    0xbf1: vbf1(0xffffffff) = CONST 
    0xbf6: vbf6(0x1cb4) = AND vbf1(0xffffffff), vbeb(0x1cb4)
    0xbf7: vbf7_0 = CALLPRIVATE vbf6(0x1cb4), vb88, vbea, vb46(0xbf8)

    Begin block 0xbf8
    prev=[0xafe], succ=[0x243]
    =================================
    0xbf9: vbf9(0xb) = CONST 
    0xbfb: vbfb(0x0) = CONST 
    0xbfd: vbfd(0x1) = CONST 
    0xbff: vbff(0x0) = CONST 
    0xc02: vc02 = SLOAD vbfd(0x1)
    0xc04: vc04(0x100) = CONST 
    0xc07: vc07(0x1) = EXP vc04(0x100), vbff(0x0)
    0xc09: vc09 = DIV vc02, vc07(0x1)
    0xc0a: vc0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1f: vc1f = AND vc0a(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0xc20: vc20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc35: vc35 = AND vc20(0xffffffffffffffffffffffffffffffffffffffff), vc1f
    0xc36: vc36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4b: vc4b = AND vc36(0xffffffffffffffffffffffffffffffffffffffff), vc35
    0xc4d: MSTORE vbfb(0x0), vc4b
    0xc4e: vc4e(0x20) = CONST 
    0xc50: vc50(0x20) = ADD vc4e(0x20), vbfb(0x0)
    0xc53: MSTORE vc50(0x20), vbf9(0xb)
    0xc54: vc54(0x20) = CONST 
    0xc56: vc56(0x40) = ADD vc54(0x20), vc50(0x20)
    0xc57: vc57(0x0) = CONST 
    0xc59: vc59 = SHA3 vc57(0x0), vc56(0x40)
    0xc5c: SSTORE vc59, vbf7_0
    0xc5e: vc5e(0x0) = CONST 
    0xc60: vc60(0xb) = CONST 
    0xc62: vc62(0x0) = CONST 
    0xc64: vc64 = ADDRESS 
    0xc65: vc65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7a: vc7a = AND vc65(0xffffffffffffffffffffffffffffffffffffffff), vc64
    0xc7b: vc7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc90: vc90 = AND vc7b(0xffffffffffffffffffffffffffffffffffffffff), vc7a
    0xc92: MSTORE vc62(0x0), vc90
    0xc93: vc93(0x20) = CONST 
    0xc95: vc95(0x20) = ADD vc93(0x20), vc62(0x0)
    0xc98: MSTORE vc95(0x20), vc60(0xb)
    0xc99: vc99(0x20) = CONST 
    0xc9b: vc9b(0x40) = ADD vc99(0x20), vc95(0x20)
    0xc9c: vc9c(0x0) = CONST 
    0xc9e: vc9e = SHA3 vc9c(0x0), vc9b(0x40)
    0xca1: SSTORE vc9e, vc5e(0x0)
    0xca3: vca3(0x1) = CONST 
    0xca5: vca5(0x0) = CONST 
    0xca8: vca8 = SLOAD vca3(0x1)
    0xcaa: vcaa(0x100) = CONST 
    0xcad: vcad(0x1) = EXP vcaa(0x100), vca5(0x0)
    0xcaf: vcaf = DIV vca8, vcad(0x1)
    0xcb0: vcb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc5: vcc5 = AND vcb0(0xffffffffffffffffffffffffffffffffffffffff), vcaf
    0xcc6: vcc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcdb: vcdb = AND vcc6(0xffffffffffffffffffffffffffffffffffffffff), vcc5
    0xcdc: vcdc = ADDRESS 
    0xcdd: vcdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf2: vcf2 = AND vcdd(0xffffffffffffffffffffffffffffffffffffffff), vcdc
    0xcf3: vcf3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd15: vd15(0x40) = CONST 
    0xd17: vd17 = MLOAD vd15(0x40)
    0xd1b: MSTORE vd17, vb43
    0xd1c: vd1c(0x20) = CONST 
    0xd1e: vd1e = ADD vd1c(0x20), vd17
    0xd22: vd22(0x40) = CONST 
    0xd24: vd24 = MLOAD vd22(0x40)
    0xd27: vd27 = SUB vd1e, vd24
    0xd29: LOG3 vd24, vd27, vcf3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vcf2, vcdb
    0xd2b: JUMP v23c(0x243)

    Begin block 0x243
    prev=[0xbf8], succ=[]
    =================================
    0x244: STOP 

}

function name()() public {
    Begin block 0x245
    prev=[], succ=[0x24d, 0x251]
    =================================
    0x246: v246 = CALLVALUE 
    0x248: v248 = ISZERO v246
    0x249: v249(0x251) = CONST 
    0x24c: JUMPI v249(0x251), v248

    Begin block 0x24d
    prev=[0x245], succ=[]
    =================================
    0x24d: v24d(0x0) = CONST 
    0x250: REVERT v24d(0x0), v24d(0x0)

    Begin block 0x251
    prev=[0x245], succ=[0xd2c]
    =================================
    0x253: v253(0x25a) = CONST 
    0x256: v256(0xd2c) = CONST 
    0x259: JUMP v256(0xd2c)

    Begin block 0xd2c
    prev=[0x251], succ=[0x25a]
    =================================
    0xd2d: vd2d(0x40) = CONST 
    0xd30: vd30 = MLOAD vd2d(0x40)
    0xd33: vd33 = ADD vd30, vd2d(0x40)
    0xd34: vd34(0x40) = CONST 
    0xd36: MSTORE vd34(0x40), vd33
    0xd38: vd38(0xb) = CONST 
    0xd3b: MSTORE vd30, vd38(0xb)
    0xd3c: vd3c(0x20) = CONST 
    0xd3e: vd3e = ADD vd3c(0x20), vd30
    0xd3f: vd3f(0x426974726f6e20636f696e000000000000000000000000000000000000000000) = CONST 
    0xd61: MSTORE vd3e, vd3f(0x426974726f6e20636f696e000000000000000000000000000000000000000000)
    0xd64: JUMP v253(0x25a)

    Begin block 0x25a
    prev=[0xd2c], succ=[0x27f]
    =================================
    0x25b: v25b(0x40) = CONST 
    0x25d: v25d = MLOAD v25b(0x40)
    0x260: v260(0x20) = CONST 
    0x262: v262 = ADD v260(0x20), v25d
    0x265: v265 = SUB v262, v25d
    0x267: MSTORE v25d, v265
    0x26b: v26b = MLOAD vd30
    0x26d: MSTORE v262, v26b
    0x26e: v26e(0x20) = CONST 
    0x270: v270 = ADD v26e(0x20), v262
    0x274: v274 = MLOAD vd30
    0x276: v276(0x20) = CONST 
    0x278: v278 = ADD v276(0x20), vd30
    0x27d: v27d(0x0) = CONST 
    0x43f0: v43f0(0x27f) = CONST 
    0x4410: JUMP v43f0(0x27f)

    Begin block 0x27f
    prev=[0x25a, 0x288], succ=[0x288, 0x29a]
    =================================
    0x27f_0x0: v27f_0 = PHI v27d(0x0), v293
    0x282: v282 = LT v27f_0, v274
    0x283: v283 = ISZERO v282
    0x284: v284(0x29a) = CONST 
    0x287: JUMPI v284(0x29a), v283

    Begin block 0x288
    prev=[0x27f], succ=[0x27f]
    =================================
    0x288_0x0: v288_0 = PHI v27d(0x0), v293
    0x28a: v28a = ADD v278, v288_0
    0x28b: v28b = MLOAD v28a
    0x28e: v28e = ADD v270, v288_0
    0x28f: MSTORE v28e, v28b
    0x290: v290(0x20) = CONST 
    0x293: v293 = ADD v288_0, v290(0x20)
    0x296: v296(0x27f) = CONST 
    0x299: JUMP v296(0x27f)

    Begin block 0x29a
    prev=[0x27f], succ=[0x2ae, 0x2c7]
    =================================
    0x2a3: v2a3 = ADD v274, v270
    0x2a5: v2a5(0x1f) = CONST 
    0x2a7: v2a7 = AND v2a5(0x1f), v274
    0x2a9: v2a9 = ISZERO v2a7
    0x2aa: v2aa(0x2c7) = CONST 
    0x2ad: JUMPI v2aa(0x2c7), v2a9

    Begin block 0x2ae
    prev=[0x29a], succ=[0x2c7]
    =================================
    0x2b0: v2b0 = SUB v2a3, v2a7
    0x2b2: v2b2 = MLOAD v2b0
    0x2b3: v2b3(0x1) = CONST 
    0x2b6: v2b6(0x20) = CONST 
    0x2b8: v2b8 = SUB v2b6(0x20), v2a7
    0x2b9: v2b9(0x100) = CONST 
    0x2bc: v2bc = EXP v2b9(0x100), v2b8
    0x2bd: v2bd = SUB v2bc, v2b3(0x1)
    0x2be: v2be = NOT v2bd
    0x2bf: v2bf = AND v2be, v2b2
    0x2c1: MSTORE v2b0, v2bf
    0x2c2: v2c2(0x20) = CONST 
    0x2c4: v2c4 = ADD v2c2(0x20), v2b0
    0x4df0: v4df0(0x2c7) = CONST 
    0x4e10: JUMP v4df0(0x2c7)

    Begin block 0x2c7
    prev=[0x29a, 0x2ae], succ=[]
    =================================
    0x2c7_0x1: v2c7_1 = PHI v2a3, v2c4
    0x2cd: v2cd(0x40) = CONST 
    0x2cf: v2cf = MLOAD v2cd(0x40)
    0x2d2: v2d2 = SUB v2c7_1, v2cf
    0x2d4: RETURN v2cf, v2d2

}

function approve(address,uint256)() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dd, 0x2e1]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d8: v2d8 = ISZERO v2d6
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x2d5], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x2d5], succ=[0xd65]
    =================================
    0x2e3: v2e3(0x320) = CONST 
    0x2e6: v2e6(0x4) = CONST 
    0x2e9: v2e9 = CALLDATASIZE 
    0x2ea: v2ea = SUB v2e9, v2e6(0x4)
    0x2ec: v2ec = ADD v2e6(0x4), v2ea
    0x2f0: v2f0 = CALLDATALOAD v2e6(0x4)
    0x2f1: v2f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x306: v306 = AND v2f1(0xffffffffffffffffffffffffffffffffffffffff), v2f0
    0x308: v308(0x20) = CONST 
    0x30a: v30a(0x24) = ADD v308(0x20), v2e6(0x4)
    0x310: v310 = CALLDATALOAD v30a(0x24)
    0x312: v312(0x20) = CONST 
    0x314: v314(0x44) = ADD v312(0x20), v30a(0x24)
    0x31c: v31c(0xd65) = CONST 
    0x31f: JUMP v31c(0xd65)

    Begin block 0xd65
    prev=[0x2e1], succ=[0xd88, 0xd8c]
    =================================
    0xd66: vd66(0x0) = CONST 
    0xd6a: vd6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7f: vd7f = AND vd6a(0xffffffffffffffffffffffffffffffffffffffff), v306
    0xd80: vd80 = EQ vd7f, vd66(0x0)
    0xd81: vd81 = ISZERO vd80
    0xd82: vd82 = ISZERO vd81
    0xd83: vd83 = ISZERO vd82
    0xd84: vd84(0xd8c) = CONST 
    0xd87: JUMPI vd84(0xd8c), vd83

    Begin block 0xd88
    prev=[0xd65], succ=[]
    =================================
    0xd88: vd88(0x0) = CONST 
    0xd8b: REVERT vd88(0x0), vd88(0x0)

    Begin block 0xd8c
    prev=[0xd65], succ=[0x320]
    =================================
    0xd8e: vd8e(0xc) = CONST 
    0xd90: vd90(0x0) = CONST 
    0xd92: vd92 = CALLER 
    0xd93: vd93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda8: vda8 = AND vd93(0xffffffffffffffffffffffffffffffffffffffff), vd92
    0xda9: vda9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbe: vdbe = AND vda9(0xffffffffffffffffffffffffffffffffffffffff), vda8
    0xdc0: MSTORE vd90(0x0), vdbe
    0xdc1: vdc1(0x20) = CONST 
    0xdc3: vdc3(0x20) = ADD vdc1(0x20), vd90(0x0)
    0xdc6: MSTORE vdc3(0x20), vd8e(0xc)
    0xdc7: vdc7(0x20) = CONST 
    0xdc9: vdc9(0x40) = ADD vdc7(0x20), vdc3(0x20)
    0xdca: vdca(0x0) = CONST 
    0xdcc: vdcc = SHA3 vdca(0x0), vdc9(0x40)
    0xdcd: vdcd(0x0) = CONST 
    0xdd0: vdd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde5: vde5 = AND vdd0(0xffffffffffffffffffffffffffffffffffffffff), v306
    0xde6: vde6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfb: vdfb = AND vde6(0xffffffffffffffffffffffffffffffffffffffff), vde5
    0xdfd: MSTORE vdcd(0x0), vdfb
    0xdfe: vdfe(0x20) = CONST 
    0xe00: ve00(0x20) = ADD vdfe(0x20), vdcd(0x0)
    0xe03: MSTORE ve00(0x20), vdcc
    0xe04: ve04(0x20) = CONST 
    0xe06: ve06(0x40) = ADD ve04(0x20), ve00(0x20)
    0xe07: ve07(0x0) = CONST 
    0xe09: ve09 = SHA3 ve07(0x0), ve06(0x40)
    0xe0c: SSTORE ve09, v310
    0xe0f: ve0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe24: ve24 = AND ve0f(0xffffffffffffffffffffffffffffffffffffffff), v306
    0xe25: ve25 = CALLER 
    0xe26: ve26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3b: ve3b = AND ve26(0xffffffffffffffffffffffffffffffffffffffff), ve25
    0xe3c: ve3c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xe5e: ve5e(0x40) = CONST 
    0xe60: ve60 = MLOAD ve5e(0x40)
    0xe64: MSTORE ve60, v310
    0xe65: ve65(0x20) = CONST 
    0xe67: ve67 = ADD ve65(0x20), ve60
    0xe6b: ve6b(0x40) = CONST 
    0xe6d: ve6d = MLOAD ve6b(0x40)
    0xe70: ve70 = SUB ve67, ve6d
    0xe72: LOG3 ve6d, ve70, ve3c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), ve3b, ve24
    0xe73: ve73(0x1) = CONST 
    0xe7b: JUMP v2e3(0x320)

    Begin block 0x320
    prev=[0xd8c], succ=[]
    =================================
    0x321: v321(0x40) = CONST 
    0x323: v323 = MLOAD v321(0x40)
    0x326: v326 = ISZERO ve73(0x1)
    0x327: v327 = ISZERO v326
    0x328: v328 = ISZERO v327
    0x329: v329 = ISZERO v328
    0x32b: MSTORE v323, v329
    0x32c: v32c(0x20) = CONST 
    0x32e: v32e = ADD v32c(0x20), v323
    0x332: v332(0x40) = CONST 
    0x334: v334 = MLOAD v332(0x40)
    0x337: v337 = SUB v32e, v334
    0x339: RETURN v334, v337

}

function setpricefactor(uint256)() public {
    Begin block 0x33a
    prev=[], succ=[0x342, 0x346]
    =================================
    0x33b: v33b = CALLVALUE 
    0x33d: v33d = ISZERO v33b
    0x33e: v33e(0x346) = CONST 
    0x341: JUMPI v33e(0x346), v33d

    Begin block 0x342
    prev=[0x33a], succ=[]
    =================================
    0x342: v342(0x0) = CONST 
    0x345: REVERT v342(0x0), v342(0x0)

    Begin block 0x346
    prev=[0x33a], succ=[0xe7c]
    =================================
    0x348: v348(0x365) = CONST 
    0x34b: v34b(0x4) = CONST 
    0x34e: v34e = CALLDATASIZE 
    0x34f: v34f = SUB v34e, v34b(0x4)
    0x351: v351 = ADD v34b(0x4), v34f
    0x355: v355 = CALLDATALOAD v34b(0x4)
    0x357: v357(0x20) = CONST 
    0x359: v359(0x24) = ADD v357(0x20), v34b(0x4)
    0x361: v361(0xe7c) = CONST 
    0x364: JUMP v361(0xe7c)

    Begin block 0xe7c
    prev=[0x346], succ=[0xed4, 0xed8]
    =================================
    0xe7d: ve7d(0x1) = CONST 
    0xe7f: ve7f(0x0) = CONST 
    0xe82: ve82 = SLOAD ve7d(0x1)
    0xe84: ve84(0x100) = CONST 
    0xe87: ve87(0x1) = EXP ve84(0x100), ve7f(0x0)
    0xe89: ve89 = DIV ve82, ve87(0x1)
    0xe8a: ve8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9f: ve9f = AND ve8a(0xffffffffffffffffffffffffffffffffffffffff), ve89
    0xea0: vea0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb5: veb5 = AND vea0(0xffffffffffffffffffffffffffffffffffffffff), ve9f
    0xeb6: veb6 = CALLER 
    0xeb7: veb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecc: vecc = AND veb7(0xffffffffffffffffffffffffffffffffffffffff), veb6
    0xecd: vecd = EQ vecc, veb5
    0xece: vece = ISZERO vecd
    0xecf: vecf = ISZERO vece
    0xed0: ved0(0xed8) = CONST 
    0xed3: JUMPI ved0(0xed8), vecf

    Begin block 0xed4
    prev=[0xe7c], succ=[]
    =================================
    0xed4: ved4(0x0) = CONST 
    0xed7: REVERT ved4(0x0), ved4(0x0)

    Begin block 0xed8
    prev=[0xe7c], succ=[0x365]
    =================================
    0xeda: veda(0xa) = CONST 
    0xede: SSTORE veda(0xa), v355
    0xee1: JUMP v348(0x365)

    Begin block 0x365
    prev=[0xed8], succ=[]
    =================================
    0x366: STOP 

}

function totalSupply()() public {
    Begin block 0x367
    prev=[], succ=[0x36f, 0x373]
    =================================
    0x368: v368 = CALLVALUE 
    0x36a: v36a = ISZERO v368
    0x36b: v36b(0x373) = CONST 
    0x36e: JUMPI v36b(0x373), v36a

    Begin block 0x36f
    prev=[0x367], succ=[]
    =================================
    0x36f: v36f(0x0) = CONST 
    0x372: REVERT v36f(0x0), v36f(0x0)

    Begin block 0x373
    prev=[0x367], succ=[0xee2]
    =================================
    0x375: v375(0x37c) = CONST 
    0x378: v378(0xee2) = CONST 
    0x37b: JUMP v378(0xee2)

    Begin block 0xee2
    prev=[0x373], succ=[0x37c]
    =================================
    0xee3: vee3(0x0) = CONST 
    0xee6: vee6 = SLOAD vee3(0x0)
    0xeea: JUMP v375(0x37c)

    Begin block 0x37c
    prev=[0xee2], succ=[]
    =================================
    0x37d: v37d(0x40) = CONST 
    0x37f: v37f = MLOAD v37d(0x40)
    0x383: MSTORE v37f, vee6
    0x384: v384(0x20) = CONST 
    0x386: v386 = ADD v384(0x20), v37f
    0x38a: v38a(0x40) = CONST 
    0x38c: v38c = MLOAD v38a(0x40)
    0x38f: v38f = SUB v386, v38c
    0x391: RETURN v38c, v38f

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x392
    prev=[], succ=[0x39a, 0x39e]
    =================================
    0x393: v393 = CALLVALUE 
    0x395: v395 = ISZERO v393
    0x396: v396(0x39e) = CONST 
    0x399: JUMPI v396(0x39e), v395

    Begin block 0x39a
    prev=[0x392], succ=[]
    =================================
    0x39a: v39a(0x0) = CONST 
    0x39d: REVERT v39a(0x0), v39a(0x0)

    Begin block 0x39e
    prev=[0x392], succ=[0xeeb]
    =================================
    0x3a0: v3a0(0x3fd) = CONST 
    0x3a3: v3a3(0x4) = CONST 
    0x3a6: v3a6 = CALLDATASIZE 
    0x3a7: v3a7 = SUB v3a6, v3a3(0x4)
    0x3a9: v3a9 = ADD v3a3(0x4), v3a7
    0x3ad: v3ad = CALLDATALOAD v3a3(0x4)
    0x3ae: v3ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c3: v3c3 = AND v3ae(0xffffffffffffffffffffffffffffffffffffffff), v3ad
    0x3c5: v3c5(0x20) = CONST 
    0x3c7: v3c7(0x24) = ADD v3c5(0x20), v3a3(0x4)
    0x3cd: v3cd = CALLDATALOAD v3c7(0x24)
    0x3ce: v3ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e3: v3e3 = AND v3ce(0xffffffffffffffffffffffffffffffffffffffff), v3cd
    0x3e5: v3e5(0x20) = CONST 
    0x3e7: v3e7(0x44) = ADD v3e5(0x20), v3c7(0x24)
    0x3ed: v3ed = CALLDATALOAD v3e7(0x44)
    0x3ef: v3ef(0x20) = CONST 
    0x3f1: v3f1(0x64) = ADD v3ef(0x20), v3e7(0x44)
    0x3f9: v3f9(0xeeb) = CONST 
    0x3fc: JUMP v3f9(0xeeb)

    Begin block 0xeeb
    prev=[0x39e], succ=[0xf0e, 0xf12]
    =================================
    0xeec: veec(0x0) = CONST 
    0xef0: vef0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf05: vf05 = AND vef0(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0xf06: vf06 = EQ vf05, veec(0x0)
    0xf07: vf07 = ISZERO vf06
    0xf08: vf08 = ISZERO vf07
    0xf09: vf09 = ISZERO vf08
    0xf0a: vf0a(0xf12) = CONST 
    0xf0d: JUMPI vf0a(0xf12), vf09

    Begin block 0xf0e
    prev=[0xeeb], succ=[]
    =================================
    0xf0e: vf0e(0x0) = CONST 
    0xf11: REVERT vf0e(0x0), vf0e(0x0)

    Begin block 0xf12
    prev=[0xeeb], succ=[0xf5c, 0xfdd]
    =================================
    0xf14: vf14(0xb) = CONST 
    0xf16: vf16(0x0) = CONST 
    0xf19: vf19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2e: vf2e = AND vf19(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0xf2f: vf2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf44: vf44 = AND vf2f(0xffffffffffffffffffffffffffffffffffffffff), vf2e
    0xf46: MSTORE vf16(0x0), vf44
    0xf47: vf47(0x20) = CONST 
    0xf49: vf49(0x20) = ADD vf47(0x20), vf16(0x0)
    0xf4c: MSTORE vf49(0x20), vf14(0xb)
    0xf4d: vf4d(0x20) = CONST 
    0xf4f: vf4f(0x40) = ADD vf4d(0x20), vf49(0x20)
    0xf50: vf50(0x0) = CONST 
    0xf52: vf52 = SHA3 vf50(0x0), vf4f(0x40)
    0xf53: vf53 = SLOAD vf52
    0xf54: vf54 = LT vf53, v3ed
    0xf55: vf55 = ISZERO vf54
    0xf57: vf57 = ISZERO vf55
    0xf58: vf58(0xfdd) = CONST 
    0xf5b: JUMPI vf58(0xfdd), vf57

    Begin block 0xf5c
    prev=[0xf12], succ=[0xfdd]
    =================================
    0xf5e: vf5e(0xc) = CONST 
    0xf60: vf60(0x0) = CONST 
    0xf63: vf63(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf78: vf78 = AND vf63(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0xf79: vf79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8e: vf8e = AND vf79(0xffffffffffffffffffffffffffffffffffffffff), vf78
    0xf90: MSTORE vf60(0x0), vf8e
    0xf91: vf91(0x20) = CONST 
    0xf93: vf93(0x20) = ADD vf91(0x20), vf60(0x0)
    0xf96: MSTORE vf93(0x20), vf5e(0xc)
    0xf97: vf97(0x20) = CONST 
    0xf99: vf99(0x40) = ADD vf97(0x20), vf93(0x20)
    0xf9a: vf9a(0x0) = CONST 
    0xf9c: vf9c = SHA3 vf9a(0x0), vf99(0x40)
    0xf9d: vf9d(0x0) = CONST 
    0xf9f: vf9f = CALLER 
    0xfa0: vfa0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb5: vfb5 = AND vfa0(0xffffffffffffffffffffffffffffffffffffffff), vf9f
    0xfb6: vfb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfcb: vfcb = AND vfb6(0xffffffffffffffffffffffffffffffffffffffff), vfb5
    0xfcd: MSTORE vf9d(0x0), vfcb
    0xfce: vfce(0x20) = CONST 
    0xfd0: vfd0(0x20) = ADD vfce(0x20), vf9d(0x0)
    0xfd3: MSTORE vfd0(0x20), vf9c
    0xfd4: vfd4(0x20) = CONST 
    0xfd6: vfd6(0x40) = ADD vfd4(0x20), vfd0(0x20)
    0xfd7: vfd7(0x0) = CONST 
    0xfd9: vfd9 = SHA3 vfd7(0x0), vfd6(0x40)
    0xfda: vfda = SLOAD vfd9
    0xfdb: vfdb = LT vfda, v3ed
    0xfdc: vfdc = ISZERO vfdb
    0x7ff0: v7ff0(0xfdd) = CONST 
    0x8010: JUMP v7ff0(0xfdd)

    Begin block 0xfdd
    prev=[0xf12, 0xf5c], succ=[0xfe4, 0xfea]
    =================================
    0xfdd_0x0: vfdd_0 = PHI vf55, vfdc
    0xfdf: vfdf = ISZERO vfdd_0
    0xfe0: vfe0(0xfea) = CONST 
    0xfe3: JUMPI vfe0(0xfea), vfdf

    Begin block 0xfe4
    prev=[0xfdd], succ=[0xfea]
    =================================
    0xfe5: vfe5(0x0) = CONST 
    0xfe8: vfe8 = LT v3ed, vfe5(0x0)
    0xfe9: vfe9 = ISZERO vfe8
    0x89f0: v89f0(0xfea) = CONST 
    0x8a10: JUMP v89f0(0xfea)

    Begin block 0xfea
    prev=[0xfdd, 0xfe4], succ=[0xff1, 0xff5]
    =================================
    0xfea_0x0: vfea_0 = PHI vf55, vfdc, vfe9
    0xfeb: vfeb = ISZERO vfea_0
    0xfec: vfec = ISZERO vfeb
    0xfed: vfed(0xff5) = CONST 
    0xff0: JUMPI vfed(0xff5), vfec

    Begin block 0xff1
    prev=[0xfea], succ=[]
    =================================
    0xff1: vff1(0x0) = CONST 
    0xff4: REVERT vff1(0x0), vff1(0x0)

    Begin block 0xff5
    prev=[0xfea], succ=[0x1047]
    =================================
    0xff6: vff6(0x1047) = CONST 
    0xffa: vffa(0xb) = CONST 
    0xffc: vffc(0x0) = CONST 
    0xfff: vfff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1014: v1014 = AND vfff(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0x1015: v1015(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102a: v102a = AND v1015(0xffffffffffffffffffffffffffffffffffffffff), v1014
    0x102c: MSTORE vffc(0x0), v102a
    0x102d: v102d(0x20) = CONST 
    0x102f: v102f(0x20) = ADD v102d(0x20), vffc(0x0)
    0x1032: MSTORE v102f(0x20), vffa(0xb)
    0x1033: v1033(0x20) = CONST 
    0x1035: v1035(0x40) = ADD v1033(0x20), v102f(0x20)
    0x1036: v1036(0x0) = CONST 
    0x1038: v1038 = SHA3 v1036(0x0), v1035(0x40)
    0x1039: v1039 = SLOAD v1038
    0x103a: v103a(0x1c9b) = CONST 
    0x1040: v1040(0xffffffff) = CONST 
    0x1045: v1045(0x1c9b) = AND v1040(0xffffffff), v103a(0x1c9b)
    0x1046: v1046_0 = CALLPRIVATE v1045(0x1c9b), v3ed, v1039, vff6(0x1047)

    Begin block 0x1047
    prev=[0xff5], succ=[0x1119]
    =================================
    0x1048: v1048(0xb) = CONST 
    0x104a: v104a(0x0) = CONST 
    0x104d: v104d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1062: v1062 = AND v104d(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0x1063: v1063(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1078: v1078 = AND v1063(0xffffffffffffffffffffffffffffffffffffffff), v1062
    0x107a: MSTORE v104a(0x0), v1078
    0x107b: v107b(0x20) = CONST 
    0x107d: v107d(0x20) = ADD v107b(0x20), v104a(0x0)
    0x1080: MSTORE v107d(0x20), v1048(0xb)
    0x1081: v1081(0x20) = CONST 
    0x1083: v1083(0x40) = ADD v1081(0x20), v107d(0x20)
    0x1084: v1084(0x0) = CONST 
    0x1086: v1086 = SHA3 v1084(0x0), v1083(0x40)
    0x1089: SSTORE v1086, v1046_0
    0x108b: v108b(0x1119) = CONST 
    0x108f: v108f(0xc) = CONST 
    0x1091: v1091(0x0) = CONST 
    0x1094: v1094(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a9: v10a9 = AND v1094(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0x10aa: v10aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bf: v10bf = AND v10aa(0xffffffffffffffffffffffffffffffffffffffff), v10a9
    0x10c1: MSTORE v1091(0x0), v10bf
    0x10c2: v10c2(0x20) = CONST 
    0x10c4: v10c4(0x20) = ADD v10c2(0x20), v1091(0x0)
    0x10c7: MSTORE v10c4(0x20), v108f(0xc)
    0x10c8: v10c8(0x20) = CONST 
    0x10ca: v10ca(0x40) = ADD v10c8(0x20), v10c4(0x20)
    0x10cb: v10cb(0x0) = CONST 
    0x10cd: v10cd = SHA3 v10cb(0x0), v10ca(0x40)
    0x10ce: v10ce(0x0) = CONST 
    0x10d0: v10d0 = CALLER 
    0x10d1: v10d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e6: v10e6 = AND v10d1(0xffffffffffffffffffffffffffffffffffffffff), v10d0
    0x10e7: v10e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10fc: v10fc = AND v10e7(0xffffffffffffffffffffffffffffffffffffffff), v10e6
    0x10fe: MSTORE v10ce(0x0), v10fc
    0x10ff: v10ff(0x20) = CONST 
    0x1101: v1101(0x20) = ADD v10ff(0x20), v10ce(0x0)
    0x1104: MSTORE v1101(0x20), v10cd
    0x1105: v1105(0x20) = CONST 
    0x1107: v1107(0x40) = ADD v1105(0x20), v1101(0x20)
    0x1108: v1108(0x0) = CONST 
    0x110a: v110a = SHA3 v1108(0x0), v1107(0x40)
    0x110b: v110b = SLOAD v110a
    0x110c: v110c(0x1c9b) = CONST 
    0x1112: v1112(0xffffffff) = CONST 
    0x1117: v1117(0x1c9b) = AND v1112(0xffffffff), v110c(0x1c9b)
    0x1118: v1118_0 = CALLPRIVATE v1117(0x1c9b), v3ed, v110b, v108b(0x1119)

    Begin block 0x1119
    prev=[0x1047], succ=[0x11eb]
    =================================
    0x111a: v111a(0xc) = CONST 
    0x111c: v111c(0x0) = CONST 
    0x111f: v111f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1134: v1134 = AND v111f(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0x1135: v1135(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114a: v114a = AND v1135(0xffffffffffffffffffffffffffffffffffffffff), v1134
    0x114c: MSTORE v111c(0x0), v114a
    0x114d: v114d(0x20) = CONST 
    0x114f: v114f(0x20) = ADD v114d(0x20), v111c(0x0)
    0x1152: MSTORE v114f(0x20), v111a(0xc)
    0x1153: v1153(0x20) = CONST 
    0x1155: v1155(0x40) = ADD v1153(0x20), v114f(0x20)
    0x1156: v1156(0x0) = CONST 
    0x1158: v1158 = SHA3 v1156(0x0), v1155(0x40)
    0x1159: v1159(0x0) = CONST 
    0x115b: v115b = CALLER 
    0x115c: v115c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1171: v1171 = AND v115c(0xffffffffffffffffffffffffffffffffffffffff), v115b
    0x1172: v1172(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1187: v1187 = AND v1172(0xffffffffffffffffffffffffffffffffffffffff), v1171
    0x1189: MSTORE v1159(0x0), v1187
    0x118a: v118a(0x20) = CONST 
    0x118c: v118c(0x20) = ADD v118a(0x20), v1159(0x0)
    0x118f: MSTORE v118c(0x20), v1158
    0x1190: v1190(0x20) = CONST 
    0x1192: v1192(0x40) = ADD v1190(0x20), v118c(0x20)
    0x1193: v1193(0x0) = CONST 
    0x1195: v1195 = SHA3 v1193(0x0), v1192(0x40)
    0x1198: SSTORE v1195, v1118_0
    0x119a: v119a(0x11eb) = CONST 
    0x119e: v119e(0xb) = CONST 
    0x11a0: v11a0(0x0) = CONST 
    0x11a3: v11a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b8: v11b8 = AND v11a3(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0x11b9: v11b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ce: v11ce = AND v11b9(0xffffffffffffffffffffffffffffffffffffffff), v11b8
    0x11d0: MSTORE v11a0(0x0), v11ce
    0x11d1: v11d1(0x20) = CONST 
    0x11d3: v11d3(0x20) = ADD v11d1(0x20), v11a0(0x0)
    0x11d6: MSTORE v11d3(0x20), v119e(0xb)
    0x11d7: v11d7(0x20) = CONST 
    0x11d9: v11d9(0x40) = ADD v11d7(0x20), v11d3(0x20)
    0x11da: v11da(0x0) = CONST 
    0x11dc: v11dc = SHA3 v11da(0x0), v11d9(0x40)
    0x11dd: v11dd = SLOAD v11dc
    0x11de: v11de(0x1cb4) = CONST 
    0x11e4: v11e4(0xffffffff) = CONST 
    0x11e9: v11e9(0x1cb4) = AND v11e4(0xffffffff), v11de(0x1cb4)
    0x11ea: v11ea_0 = CALLPRIVATE v11e9(0x1cb4), v3ed, v11dd, v119a(0x11eb)

    Begin block 0x11eb
    prev=[0x1119], succ=[0x3fd]
    =================================
    0x11ec: v11ec(0xb) = CONST 
    0x11ee: v11ee(0x0) = CONST 
    0x11f1: v11f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1206: v1206 = AND v11f1(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0x1207: v1207(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121c: v121c = AND v1207(0xffffffffffffffffffffffffffffffffffffffff), v1206
    0x121e: MSTORE v11ee(0x0), v121c
    0x121f: v121f(0x20) = CONST 
    0x1221: v1221(0x20) = ADD v121f(0x20), v11ee(0x0)
    0x1224: MSTORE v1221(0x20), v11ec(0xb)
    0x1225: v1225(0x20) = CONST 
    0x1227: v1227(0x40) = ADD v1225(0x20), v1221(0x20)
    0x1228: v1228(0x0) = CONST 
    0x122a: v122a = SHA3 v1228(0x0), v1227(0x40)
    0x122d: SSTORE v122a, v11ea_0
    0x1230: v1230(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1245: v1245 = AND v1230(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0x1247: v1247(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125c: v125c = AND v1247(0xffffffffffffffffffffffffffffffffffffffff), v3c3
    0x125d: v125d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x127f: v127f(0x40) = CONST 
    0x1281: v1281 = MLOAD v127f(0x40)
    0x1285: MSTORE v1281, v3ed
    0x1286: v1286(0x20) = CONST 
    0x1288: v1288 = ADD v1286(0x20), v1281
    0x128c: v128c(0x40) = CONST 
    0x128e: v128e = MLOAD v128c(0x40)
    0x1291: v1291 = SUB v1288, v128e
    0x1293: LOG3 v128e, v1291, v125d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v125c, v1245
    0x1294: v1294(0x1) = CONST 
    0x129d: JUMP v3a0(0x3fd)

    Begin block 0x3fd
    prev=[0x11eb], succ=[]
    =================================
    0x3fe: v3fe(0x40) = CONST 
    0x400: v400 = MLOAD v3fe(0x40)
    0x403: v403 = ISZERO v1294(0x1)
    0x404: v404 = ISZERO v403
    0x405: v405 = ISZERO v404
    0x406: v406 = ISZERO v405
    0x408: MSTORE v400, v406
    0x409: v409(0x20) = CONST 
    0x40b: v40b = ADD v409(0x20), v400
    0x40f: v40f(0x40) = CONST 
    0x411: v411 = MLOAD v40f(0x40)
    0x414: v414 = SUB v40b, v411
    0x416: RETURN v411, v414

}

function decimals()() public {
    Begin block 0x417
    prev=[], succ=[0x41f, 0x423]
    =================================
    0x418: v418 = CALLVALUE 
    0x41a: v41a = ISZERO v418
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x417], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x417], succ=[0x129e]
    =================================
    0x425: v425(0x42c) = CONST 
    0x428: v428(0x129e) = CONST 
    0x42b: JUMP v428(0x129e)

    Begin block 0x129e
    prev=[0x423], succ=[0x42c]
    =================================
    0x129f: v129f(0x12) = CONST 
    0x12a2: JUMP v425(0x42c)

    Begin block 0x42c
    prev=[0x129e], succ=[]
    =================================
    0x42d: v42d(0x40) = CONST 
    0x42f: v42f = MLOAD v42d(0x40)
    0x432: v432(0xff) = CONST 
    0x434: v434 = AND v432(0xff), v129f(0x12)
    0x435: v435(0xff) = CONST 
    0x437: v437 = AND v435(0xff), v434
    0x439: MSTORE v42f, v437
    0x43a: v43a(0x20) = CONST 
    0x43c: v43c = ADD v43a(0x20), v42f
    0x440: v440(0x40) = CONST 
    0x442: v442 = MLOAD v440(0x40)
    0x445: v445 = SUB v43c, v442
    0x447: RETURN v442, v445

}

function _price_tokn()() public {
    Begin block 0x448
    prev=[], succ=[0x450, 0x454]
    =================================
    0x449: v449 = CALLVALUE 
    0x44b: v44b = ISZERO v449
    0x44c: v44c(0x454) = CONST 
    0x44f: JUMPI v44c(0x454), v44b

    Begin block 0x450
    prev=[0x448], succ=[]
    =================================
    0x450: v450(0x0) = CONST 
    0x453: REVERT v450(0x0), v450(0x0)

    Begin block 0x454
    prev=[0x448], succ=[0x12a3]
    =================================
    0x456: v456(0x45d) = CONST 
    0x459: v459(0x12a3) = CONST 
    0x45c: JUMP v459(0x12a3)

    Begin block 0x12a3
    prev=[0x454], succ=[0x45d]
    =================================
    0x12a4: v12a4(0x2) = CONST 
    0x12a6: v12a6 = SLOAD v12a4(0x2)
    0x12a8: JUMP v456(0x45d)

    Begin block 0x45d
    prev=[0x12a3], succ=[]
    =================================
    0x45e: v45e(0x40) = CONST 
    0x460: v460 = MLOAD v45e(0x40)
    0x464: MSTORE v460, v12a6
    0x465: v465(0x20) = CONST 
    0x467: v467 = ADD v465(0x20), v460
    0x46b: v46b(0x40) = CONST 
    0x46d: v46d = MLOAD v46b(0x40)
    0x470: v470 = SUB v467, v46d
    0x472: RETURN v46d, v470

}

function balanceOf(address)() public {
    Begin block 0x473
    prev=[], succ=[0x47b, 0x47f]
    =================================
    0x474: v474 = CALLVALUE 
    0x476: v476 = ISZERO v474
    0x477: v477(0x47f) = CONST 
    0x47a: JUMPI v477(0x47f), v476

    Begin block 0x47b
    prev=[0x473], succ=[]
    =================================
    0x47b: v47b(0x0) = CONST 
    0x47e: REVERT v47b(0x0), v47b(0x0)

    Begin block 0x47f
    prev=[0x473], succ=[0x12a9]
    =================================
    0x481: v481(0x4b4) = CONST 
    0x484: v484(0x4) = CONST 
    0x487: v487 = CALLDATASIZE 
    0x488: v488 = SUB v487, v484(0x4)
    0x48a: v48a = ADD v484(0x4), v488
    0x48e: v48e = CALLDATALOAD v484(0x4)
    0x48f: v48f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a4: v4a4 = AND v48f(0xffffffffffffffffffffffffffffffffffffffff), v48e
    0x4a6: v4a6(0x20) = CONST 
    0x4a8: v4a8(0x24) = ADD v4a6(0x20), v484(0x4)
    0x4b0: v4b0(0x12a9) = CONST 
    0x4b3: JUMP v4b0(0x12a9)

    Begin block 0x12a9
    prev=[0x47f], succ=[0x4b4]
    =================================
    0x12aa: v12aa(0x0) = CONST 
    0x12ac: v12ac(0xb) = CONST 
    0x12ae: v12ae(0x0) = CONST 
    0x12b1: v12b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c6: v12c6 = AND v12b1(0xffffffffffffffffffffffffffffffffffffffff), v4a4
    0x12c7: v12c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12dc: v12dc = AND v12c7(0xffffffffffffffffffffffffffffffffffffffff), v12c6
    0x12de: MSTORE v12ae(0x0), v12dc
    0x12df: v12df(0x20) = CONST 
    0x12e1: v12e1(0x20) = ADD v12df(0x20), v12ae(0x0)
    0x12e4: MSTORE v12e1(0x20), v12ac(0xb)
    0x12e5: v12e5(0x20) = CONST 
    0x12e7: v12e7(0x40) = ADD v12e5(0x20), v12e1(0x20)
    0x12e8: v12e8(0x0) = CONST 
    0x12ea: v12ea = SHA3 v12e8(0x0), v12e7(0x40)
    0x12eb: v12eb = SLOAD v12ea
    0x12f1: JUMP v481(0x4b4)

    Begin block 0x4b4
    prev=[0x12a9], succ=[]
    =================================
    0x4b5: v4b5(0x40) = CONST 
    0x4b7: v4b7 = MLOAD v4b5(0x40)
    0x4bb: MSTORE v4b7, v12eb
    0x4bc: v4bc(0x20) = CONST 
    0x4be: v4be = ADD v4bc(0x20), v4b7
    0x4c2: v4c2(0x40) = CONST 
    0x4c4: v4c4 = MLOAD v4c2(0x40)
    0x4c7: v4c7 = SUB v4be, v4c4
    0x4c9: RETURN v4c4, v4c7

}

function bonus()() public {
    Begin block 0x4ca
    prev=[], succ=[0x4d2, 0x4d6]
    =================================
    0x4cb: v4cb = CALLVALUE 
    0x4cd: v4cd = ISZERO v4cb
    0x4ce: v4ce(0x4d6) = CONST 
    0x4d1: JUMPI v4ce(0x4d6), v4cd

    Begin block 0x4d2
    prev=[0x4ca], succ=[]
    =================================
    0x4d2: v4d2(0x0) = CONST 
    0x4d5: REVERT v4d2(0x0), v4d2(0x0)

    Begin block 0x4d6
    prev=[0x4ca], succ=[0x12f2]
    =================================
    0x4d8: v4d8(0x4df) = CONST 
    0x4db: v4db(0x12f2) = CONST 
    0x4de: JUMP v4db(0x12f2)

    Begin block 0x12f2
    prev=[0x4d6], succ=[0x4df]
    =================================
    0x12f3: v12f3(0xe) = CONST 
    0x12f5: v12f5 = SLOAD v12f3(0xe)
    0x12f7: JUMP v4d8(0x4df)

    Begin block 0x4df
    prev=[0x12f2], succ=[]
    =================================
    0x4e0: v4e0(0x40) = CONST 
    0x4e2: v4e2 = MLOAD v4e0(0x40)
    0x4e6: MSTORE v4e2, v12f5
    0x4e7: v4e7(0x20) = CONST 
    0x4e9: v4e9 = ADD v4e7(0x20), v4e2
    0x4ed: v4ed(0x40) = CONST 
    0x4ef: v4ef = MLOAD v4ed(0x40)
    0x4f2: v4f2 = SUB v4e9, v4ef
    0x4f4: RETURN v4ef, v4f2

}

function owner()() public {
    Begin block 0x4f5
    prev=[], succ=[0x4fd, 0x501]
    =================================
    0x4f6: v4f6 = CALLVALUE 
    0x4f8: v4f8 = ISZERO v4f6
    0x4f9: v4f9(0x501) = CONST 
    0x4fc: JUMPI v4f9(0x501), v4f8

    Begin block 0x4fd
    prev=[0x4f5], succ=[]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x500: REVERT v4fd(0x0), v4fd(0x0)

    Begin block 0x501
    prev=[0x4f5], succ=[0x12f8]
    =================================
    0x503: v503(0x50a) = CONST 
    0x506: v506(0x12f8) = CONST 
    0x509: JUMP v506(0x12f8)

    Begin block 0x12f8
    prev=[0x501], succ=[0x50a]
    =================================
    0x12f9: v12f9(0x1) = CONST 
    0x12fb: v12fb(0x0) = CONST 
    0x12fe: v12fe = SLOAD v12f9(0x1)
    0x1300: v1300(0x100) = CONST 
    0x1303: v1303(0x1) = EXP v1300(0x100), v12fb(0x0)
    0x1305: v1305 = DIV v12fe, v1303(0x1)
    0x1306: v1306(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131b: v131b = AND v1306(0xffffffffffffffffffffffffffffffffffffffff), v1305
    0x131d: JUMP v503(0x50a)

    Begin block 0x50a
    prev=[0x12f8], succ=[]
    =================================
    0x50b: v50b(0x40) = CONST 
    0x50d: v50d = MLOAD v50b(0x40)
    0x510: v510(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x525: v525 = AND v510(0xffffffffffffffffffffffffffffffffffffffff), v131b
    0x526: v526(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x53b: v53b = AND v526(0xffffffffffffffffffffffffffffffffffffffff), v525
    0x53d: MSTORE v50d, v53b
    0x53e: v53e(0x20) = CONST 
    0x540: v540 = ADD v53e(0x20), v50d
    0x544: v544(0x40) = CONST 
    0x546: v546 = MLOAD v544(0x40)
    0x549: v549 = SUB v540, v546
    0x54b: RETURN v546, v549

}

function postico_startdate()() public {
    Begin block 0x54c
    prev=[], succ=[0x554, 0x558]
    =================================
    0x54d: v54d = CALLVALUE 
    0x54f: v54f = ISZERO v54d
    0x550: v550(0x558) = CONST 
    0x553: JUMPI v550(0x558), v54f

    Begin block 0x554
    prev=[0x54c], succ=[]
    =================================
    0x554: v554(0x0) = CONST 
    0x557: REVERT v554(0x0), v554(0x0)

    Begin block 0x558
    prev=[0x54c], succ=[0x131e]
    =================================
    0x55a: v55a(0x561) = CONST 
    0x55d: v55d(0x131e) = CONST 
    0x560: JUMP v55d(0x131e)

    Begin block 0x131e
    prev=[0x558], succ=[0x561]
    =================================
    0x131f: v131f(0x7) = CONST 
    0x1321: v1321 = SLOAD v131f(0x7)
    0x1323: JUMP v55a(0x561)

    Begin block 0x561
    prev=[0x131e], succ=[]
    =================================
    0x562: v562(0x40) = CONST 
    0x564: v564 = MLOAD v562(0x40)
    0x568: MSTORE v564, v1321
    0x569: v569(0x20) = CONST 
    0x56b: v56b = ADD v569(0x20), v564
    0x56f: v56f(0x40) = CONST 
    0x571: v571 = MLOAD v56f(0x40)
    0x574: v574 = SUB v56b, v571
    0x576: RETURN v571, v574

}

function symbol()() public {
    Begin block 0x577
    prev=[], succ=[0x57f, 0x583]
    =================================
    0x578: v578 = CALLVALUE 
    0x57a: v57a = ISZERO v578
    0x57b: v57b(0x583) = CONST 
    0x57e: JUMPI v57b(0x583), v57a

    Begin block 0x57f
    prev=[0x577], succ=[]
    =================================
    0x57f: v57f(0x0) = CONST 
    0x582: REVERT v57f(0x0), v57f(0x0)

    Begin block 0x583
    prev=[0x577], succ=[0x1324]
    =================================
    0x585: v585(0x58c) = CONST 
    0x588: v588(0x1324) = CONST 
    0x58b: JUMP v588(0x1324)

    Begin block 0x1324
    prev=[0x583], succ=[0x58c]
    =================================
    0x1325: v1325(0x40) = CONST 
    0x1328: v1328 = MLOAD v1325(0x40)
    0x132b: v132b = ADD v1328, v1325(0x40)
    0x132c: v132c(0x40) = CONST 
    0x132e: MSTORE v132c(0x40), v132b
    0x1330: v1330(0x3) = CONST 
    0x1333: MSTORE v1328, v1330(0x3)
    0x1334: v1334(0x20) = CONST 
    0x1336: v1336 = ADD v1334(0x20), v1328
    0x1337: v1337(0x42544f0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1359: MSTORE v1336, v1337(0x42544f0000000000000000000000000000000000000000000000000000000000)
    0x135c: JUMP v585(0x58c)

    Begin block 0x58c
    prev=[0x1324], succ=[0x5b1]
    =================================
    0x58d: v58d(0x40) = CONST 
    0x58f: v58f = MLOAD v58d(0x40)
    0x592: v592(0x20) = CONST 
    0x594: v594 = ADD v592(0x20), v58f
    0x597: v597 = SUB v594, v58f
    0x599: MSTORE v58f, v597
    0x59d: v59d = MLOAD v1328
    0x59f: MSTORE v594, v59d
    0x5a0: v5a0(0x20) = CONST 
    0x5a2: v5a2 = ADD v5a0(0x20), v594
    0x5a6: v5a6 = MLOAD v1328
    0x5a8: v5a8(0x20) = CONST 
    0x5aa: v5aa = ADD v5a8(0x20), v1328
    0x5af: v5af(0x0) = CONST 
    0x57f0: v57f0(0x5b1) = CONST 
    0x5810: JUMP v57f0(0x5b1)

    Begin block 0x5b1
    prev=[0x58c, 0x5ba], succ=[0x5ba, 0x5cc]
    =================================
    0x5b1_0x0: v5b1_0 = PHI v5af(0x0), v5c5
    0x5b4: v5b4 = LT v5b1_0, v5a6
    0x5b5: v5b5 = ISZERO v5b4
    0x5b6: v5b6(0x5cc) = CONST 
    0x5b9: JUMPI v5b6(0x5cc), v5b5

    Begin block 0x5ba
    prev=[0x5b1], succ=[0x5b1]
    =================================
    0x5ba_0x0: v5ba_0 = PHI v5af(0x0), v5c5
    0x5bc: v5bc = ADD v5aa, v5ba_0
    0x5bd: v5bd = MLOAD v5bc
    0x5c0: v5c0 = ADD v5a2, v5ba_0
    0x5c1: MSTORE v5c0, v5bd
    0x5c2: v5c2(0x20) = CONST 
    0x5c5: v5c5 = ADD v5ba_0, v5c2(0x20)
    0x5c8: v5c8(0x5b1) = CONST 
    0x5cb: JUMP v5c8(0x5b1)

    Begin block 0x5cc
    prev=[0x5b1], succ=[0x5e0, 0x5f9]
    =================================
    0x5d5: v5d5 = ADD v5a6, v5a2
    0x5d7: v5d7(0x1f) = CONST 
    0x5d9: v5d9 = AND v5d7(0x1f), v5a6
    0x5db: v5db = ISZERO v5d9
    0x5dc: v5dc(0x5f9) = CONST 
    0x5df: JUMPI v5dc(0x5f9), v5db

    Begin block 0x5e0
    prev=[0x5cc], succ=[0x5f9]
    =================================
    0x5e2: v5e2 = SUB v5d5, v5d9
    0x5e4: v5e4 = MLOAD v5e2
    0x5e5: v5e5(0x1) = CONST 
    0x5e8: v5e8(0x20) = CONST 
    0x5ea: v5ea = SUB v5e8(0x20), v5d9
    0x5eb: v5eb(0x100) = CONST 
    0x5ee: v5ee = EXP v5eb(0x100), v5ea
    0x5ef: v5ef = SUB v5ee, v5e5(0x1)
    0x5f0: v5f0 = NOT v5ef
    0x5f1: v5f1 = AND v5f0, v5e4
    0x5f3: MSTORE v5e2, v5f1
    0x5f4: v5f4(0x20) = CONST 
    0x5f6: v5f6 = ADD v5f4(0x20), v5e2
    0x61f0: v61f0(0x5f9) = CONST 
    0x6210: JUMP v61f0(0x5f9)

    Begin block 0x5f9
    prev=[0x5cc, 0x5e0], succ=[]
    =================================
    0x5f9_0x1: v5f9_1 = PHI v5d5, v5f6
    0x5ff: v5ff(0x40) = CONST 
    0x601: v601 = MLOAD v5ff(0x40)
    0x604: v604 = SUB v5f9_1, v601
    0x606: RETURN v601, v604

}

function drain()() public {
    Begin block 0x607
    prev=[], succ=[0x60f, 0x613]
    =================================
    0x608: v608 = CALLVALUE 
    0x60a: v60a = ISZERO v608
    0x60b: v60b(0x613) = CONST 
    0x60e: JUMPI v60b(0x613), v60a

    Begin block 0x60f
    prev=[0x607], succ=[]
    =================================
    0x60f: v60f(0x0) = CONST 
    0x612: REVERT v60f(0x0), v60f(0x0)

    Begin block 0x613
    prev=[0x607], succ=[0x61c]
    =================================
    0x615: v615(0x61c) = CONST 
    0x618: v618(0x135d) = CONST 
    0x61b: CALLPRIVATE v618(0x135d), v615(0x61c)

    Begin block 0x61c
    prev=[0x613], succ=[]
    =================================
    0x61d: STOP 

}

function _totalsupply()() public {
    Begin block 0x61e
    prev=[], succ=[0x626, 0x62a]
    =================================
    0x61f: v61f = CALLVALUE 
    0x621: v621 = ISZERO v61f
    0x622: v622(0x62a) = CONST 
    0x625: JUMPI v622(0x62a), v621

    Begin block 0x626
    prev=[0x61e], succ=[]
    =================================
    0x626: v626(0x0) = CONST 
    0x629: REVERT v626(0x0), v626(0x0)

    Begin block 0x62a
    prev=[0x61e], succ=[0x1441]
    =================================
    0x62c: v62c(0x633) = CONST 
    0x62f: v62f(0x1441) = CONST 
    0x632: JUMP v62f(0x1441)

    Begin block 0x1441
    prev=[0x62a], succ=[0x633]
    =================================
    0x1442: v1442(0x0) = CONST 
    0x1444: v1444 = SLOAD v1442(0x0)
    0x1446: JUMP v62c(0x633)

    Begin block 0x633
    prev=[0x1441], succ=[]
    =================================
    0x634: v634(0x40) = CONST 
    0x636: v636 = MLOAD v634(0x40)
    0x63a: MSTORE v636, v1444
    0x63b: v63b(0x20) = CONST 
    0x63d: v63d = ADD v63b(0x20), v636
    0x641: v641(0x40) = CONST 
    0x643: v643 = MLOAD v641(0x40)
    0x646: v646 = SUB v63d, v643
    0x648: RETURN v643, v646

}

function transfer(address,uint256)() public {
    Begin block 0x649
    prev=[], succ=[0x651, 0x655]
    =================================
    0x64a: v64a = CALLVALUE 
    0x64c: v64c = ISZERO v64a
    0x64d: v64d(0x655) = CONST 
    0x650: JUMPI v64d(0x655), v64c

    Begin block 0x651
    prev=[0x649], succ=[]
    =================================
    0x651: v651(0x0) = CONST 
    0x654: REVERT v651(0x0), v651(0x0)

    Begin block 0x655
    prev=[0x649], succ=[0x1447]
    =================================
    0x657: v657(0x694) = CONST 
    0x65a: v65a(0x4) = CONST 
    0x65d: v65d = CALLDATASIZE 
    0x65e: v65e = SUB v65d, v65a(0x4)
    0x660: v660 = ADD v65a(0x4), v65e
    0x664: v664 = CALLDATALOAD v65a(0x4)
    0x665: v665(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x67a: v67a = AND v665(0xffffffffffffffffffffffffffffffffffffffff), v664
    0x67c: v67c(0x20) = CONST 
    0x67e: v67e(0x24) = ADD v67c(0x20), v65a(0x4)
    0x684: v684 = CALLDATALOAD v67e(0x24)
    0x686: v686(0x20) = CONST 
    0x688: v688(0x44) = ADD v686(0x20), v67e(0x24)
    0x690: v690(0x1447) = CONST 
    0x693: JUMP v690(0x1447)

    Begin block 0x1447
    prev=[0x655], succ=[0x146a, 0x146e]
    =================================
    0x1448: v1448(0x0) = CONST 
    0x144c: v144c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1461: v1461 = AND v144c(0xffffffffffffffffffffffffffffffffffffffff), v67a
    0x1462: v1462 = EQ v1461, v1448(0x0)
    0x1463: v1463 = ISZERO v1462
    0x1464: v1464 = ISZERO v1463
    0x1465: v1465 = ISZERO v1464
    0x1466: v1466(0x146e) = CONST 
    0x1469: JUMPI v1466(0x146e), v1465

    Begin block 0x146a
    prev=[0x1447], succ=[]
    =================================
    0x146a: v146a(0x0) = CONST 
    0x146d: REVERT v146a(0x0), v146a(0x0)

    Begin block 0x146e
    prev=[0x1447], succ=[0x14b8, 0x14be]
    =================================
    0x1470: v1470(0xb) = CONST 
    0x1472: v1472(0x0) = CONST 
    0x1474: v1474 = CALLER 
    0x1475: v1475(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148a: v148a = AND v1475(0xffffffffffffffffffffffffffffffffffffffff), v1474
    0x148b: v148b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a0: v14a0 = AND v148b(0xffffffffffffffffffffffffffffffffffffffff), v148a
    0x14a2: MSTORE v1472(0x0), v14a0
    0x14a3: v14a3(0x20) = CONST 
    0x14a5: v14a5(0x20) = ADD v14a3(0x20), v1472(0x0)
    0x14a8: MSTORE v14a5(0x20), v1470(0xb)
    0x14a9: v14a9(0x20) = CONST 
    0x14ab: v14ab(0x40) = ADD v14a9(0x20), v14a5(0x20)
    0x14ac: v14ac(0x0) = CONST 
    0x14ae: v14ae = SHA3 v14ac(0x0), v14ab(0x40)
    0x14af: v14af = SLOAD v14ae
    0x14b0: v14b0 = LT v14af, v684
    0x14b1: v14b1 = ISZERO v14b0
    0x14b3: v14b3 = ISZERO v14b1
    0x14b4: v14b4(0x14be) = CONST 
    0x14b7: JUMPI v14b4(0x14be), v14b3

    Begin block 0x14b8
    prev=[0x146e], succ=[0x14be]
    =================================
    0x14b9: v14b9(0x0) = CONST 
    0x14bc: v14bc = LT v684, v14b9(0x0)
    0x14bd: v14bd = ISZERO v14bc
    0x93f0: v93f0(0x14be) = CONST 
    0x9410: JUMP v93f0(0x14be)

    Begin block 0x14be
    prev=[0x146e, 0x14b8], succ=[0x14c5, 0x14c9]
    =================================
    0x14be_0x0: v14be_0 = PHI v14b1, v14bd
    0x14bf: v14bf = ISZERO v14be_0
    0x14c0: v14c0 = ISZERO v14bf
    0x14c1: v14c1(0x14c9) = CONST 
    0x14c4: JUMPI v14c1(0x14c9), v14c0

    Begin block 0x14c5
    prev=[0x14be], succ=[]
    =================================
    0x14c5: v14c5(0x0) = CONST 
    0x14c8: REVERT v14c5(0x0), v14c5(0x0)

    Begin block 0x14c9
    prev=[0x14be], succ=[0x151b]
    =================================
    0x14ca: v14ca(0x151b) = CONST 
    0x14ce: v14ce(0xb) = CONST 
    0x14d0: v14d0(0x0) = CONST 
    0x14d2: v14d2 = CALLER 
    0x14d3: v14d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e8: v14e8 = AND v14d3(0xffffffffffffffffffffffffffffffffffffffff), v14d2
    0x14e9: v14e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14fe: v14fe = AND v14e9(0xffffffffffffffffffffffffffffffffffffffff), v14e8
    0x1500: MSTORE v14d0(0x0), v14fe
    0x1501: v1501(0x20) = CONST 
    0x1503: v1503(0x20) = ADD v1501(0x20), v14d0(0x0)
    0x1506: MSTORE v1503(0x20), v14ce(0xb)
    0x1507: v1507(0x20) = CONST 
    0x1509: v1509(0x40) = ADD v1507(0x20), v1503(0x20)
    0x150a: v150a(0x0) = CONST 
    0x150c: v150c = SHA3 v150a(0x0), v1509(0x40)
    0x150d: v150d = SLOAD v150c
    0x150e: v150e(0x1c9b) = CONST 
    0x1514: v1514(0xffffffff) = CONST 
    0x1519: v1519(0x1c9b) = AND v1514(0xffffffff), v150e(0x1c9b)
    0x151a: v151a_0 = CALLPRIVATE v1519(0x1c9b), v684, v150d, v14ca(0x151b)

    Begin block 0x151b
    prev=[0x14c9], succ=[0x15b0]
    =================================
    0x151c: v151c(0xb) = CONST 
    0x151e: v151e(0x0) = CONST 
    0x1520: v1520 = CALLER 
    0x1521: v1521(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1536: v1536 = AND v1521(0xffffffffffffffffffffffffffffffffffffffff), v1520
    0x1537: v1537(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154c: v154c = AND v1537(0xffffffffffffffffffffffffffffffffffffffff), v1536
    0x154e: MSTORE v151e(0x0), v154c
    0x154f: v154f(0x20) = CONST 
    0x1551: v1551(0x20) = ADD v154f(0x20), v151e(0x0)
    0x1554: MSTORE v1551(0x20), v151c(0xb)
    0x1555: v1555(0x20) = CONST 
    0x1557: v1557(0x40) = ADD v1555(0x20), v1551(0x20)
    0x1558: v1558(0x0) = CONST 
    0x155a: v155a = SHA3 v1558(0x0), v1557(0x40)
    0x155d: SSTORE v155a, v151a_0
    0x155f: v155f(0x15b0) = CONST 
    0x1563: v1563(0xb) = CONST 
    0x1565: v1565(0x0) = CONST 
    0x1568: v1568(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157d: v157d = AND v1568(0xffffffffffffffffffffffffffffffffffffffff), v67a
    0x157e: v157e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1593: v1593 = AND v157e(0xffffffffffffffffffffffffffffffffffffffff), v157d
    0x1595: MSTORE v1565(0x0), v1593
    0x1596: v1596(0x20) = CONST 
    0x1598: v1598(0x20) = ADD v1596(0x20), v1565(0x0)
    0x159b: MSTORE v1598(0x20), v1563(0xb)
    0x159c: v159c(0x20) = CONST 
    0x159e: v159e(0x40) = ADD v159c(0x20), v1598(0x20)
    0x159f: v159f(0x0) = CONST 
    0x15a1: v15a1 = SHA3 v159f(0x0), v159e(0x40)
    0x15a2: v15a2 = SLOAD v15a1
    0x15a3: v15a3(0x1cb4) = CONST 
    0x15a9: v15a9(0xffffffff) = CONST 
    0x15ae: v15ae(0x1cb4) = AND v15a9(0xffffffff), v15a3(0x1cb4)
    0x15af: v15af_0 = CALLPRIVATE v15ae(0x1cb4), v684, v15a2, v155f(0x15b0)

    Begin block 0x15b0
    prev=[0x151b], succ=[0x694]
    =================================
    0x15b1: v15b1(0xb) = CONST 
    0x15b3: v15b3(0x0) = CONST 
    0x15b6: v15b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15cb: v15cb = AND v15b6(0xffffffffffffffffffffffffffffffffffffffff), v67a
    0x15cc: v15cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e1: v15e1 = AND v15cc(0xffffffffffffffffffffffffffffffffffffffff), v15cb
    0x15e3: MSTORE v15b3(0x0), v15e1
    0x15e4: v15e4(0x20) = CONST 
    0x15e6: v15e6(0x20) = ADD v15e4(0x20), v15b3(0x0)
    0x15e9: MSTORE v15e6(0x20), v15b1(0xb)
    0x15ea: v15ea(0x20) = CONST 
    0x15ec: v15ec(0x40) = ADD v15ea(0x20), v15e6(0x20)
    0x15ed: v15ed(0x0) = CONST 
    0x15ef: v15ef = SHA3 v15ed(0x0), v15ec(0x40)
    0x15f2: SSTORE v15ef, v15af_0
    0x15f5: v15f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x160a: v160a = AND v15f5(0xffffffffffffffffffffffffffffffffffffffff), v67a
    0x160b: v160b = CALLER 
    0x160c: v160c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1621: v1621 = AND v160c(0xffffffffffffffffffffffffffffffffffffffff), v160b
    0x1622: v1622(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1644: v1644(0x40) = CONST 
    0x1646: v1646 = MLOAD v1644(0x40)
    0x164a: MSTORE v1646, v684
    0x164b: v164b(0x20) = CONST 
    0x164d: v164d = ADD v164b(0x20), v1646
    0x1651: v1651(0x40) = CONST 
    0x1653: v1653 = MLOAD v1651(0x40)
    0x1656: v1656 = SUB v164d, v1653
    0x1658: LOG3 v1653, v1656, v1622(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1621, v160a
    0x1659: v1659(0x1) = CONST 
    0x1661: JUMP v657(0x694)

    Begin block 0x694
    prev=[0x15b0], succ=[]
    =================================
    0x695: v695(0x40) = CONST 
    0x697: v697 = MLOAD v695(0x40)
    0x69a: v69a = ISZERO v1659(0x1)
    0x69b: v69b = ISZERO v69a
    0x69c: v69c = ISZERO v69b
    0x69d: v69d = ISZERO v69c
    0x69f: MSTORE v697, v69d
    0x6a0: v6a0(0x20) = CONST 
    0x6a2: v6a2 = ADD v6a0(0x20), v697
    0x6a6: v6a6(0x40) = CONST 
    0x6a8: v6a8 = MLOAD v6a6(0x40)
    0x6ab: v6ab = SUB v6a2, v6a8
    0x6ad: RETURN v6a8, v6ab

}

function stage()() public {
    Begin block 0x6ae
    prev=[], succ=[0x6b6, 0x6ba]
    =================================
    0x6af: v6af = CALLVALUE 
    0x6b1: v6b1 = ISZERO v6af
    0x6b2: v6b2(0x6ba) = CONST 
    0x6b5: JUMPI v6b2(0x6ba), v6b1

    Begin block 0x6b6
    prev=[0x6ae], succ=[]
    =================================
    0x6b6: v6b6(0x0) = CONST 
    0x6b9: REVERT v6b6(0x0), v6b6(0x0)

    Begin block 0x6ba
    prev=[0x6ae], succ=[0x1662]
    =================================
    0x6bc: v6bc(0x6c3) = CONST 
    0x6bf: v6bf(0x1662) = CONST 
    0x6c2: JUMP v6bf(0x1662)

    Begin block 0x1662
    prev=[0x6ba], succ=[0x6c3]
    =================================
    0x1663: v1663(0xf) = CONST 
    0x1665: v1665(0x0) = CONST 
    0x1668: v1668 = SLOAD v1663(0xf)
    0x166a: v166a(0x100) = CONST 
    0x166d: v166d(0x1) = EXP v166a(0x100), v1665(0x0)
    0x166f: v166f = DIV v1668, v166d(0x1)
    0x1670: v1670(0xff) = CONST 
    0x1672: v1672 = AND v1670(0xff), v166f
    0x1674: JUMP v6bc(0x6c3)

    Begin block 0x6c3
    prev=[0x1662], succ=[0x6d2, 0x6d3]
    =================================
    0x6c4: v6c4(0x40) = CONST 
    0x6c6: v6c6 = MLOAD v6c4(0x40)
    0x6c9: v6c9(0x3) = CONST 
    0x6cc: v6cc = GT v1672, v6c9(0x3)
    0x6cd: v6cd = ISZERO v6cc
    0x6ce: v6ce(0x6d3) = CONST 
    0x6d1: JUMPI v6ce(0x6d3), v6cd

    Begin block 0x6d2
    prev=[0x6c3], succ=[]
    =================================
    0x6d2: THROW 

    Begin block 0x6d3
    prev=[0x6c3], succ=[]
    =================================
    0x6d4: v6d4(0xff) = CONST 
    0x6d6: v6d6 = AND v6d4(0xff), v1672
    0x6d8: MSTORE v6c6, v6d6
    0x6d9: v6d9(0x20) = CONST 
    0x6db: v6db = ADD v6d9(0x20), v6c6
    0x6df: v6df(0x40) = CONST 
    0x6e1: v6e1 = MLOAD v6df(0x40)
    0x6e4: v6e4 = SUB v6db, v6e1
    0x6e6: RETURN v6e1, v6e4

}

function ResumeICO()() public {
    Begin block 0x6e7
    prev=[], succ=[0x6ef, 0x6f3]
    =================================
    0x6e8: v6e8 = CALLVALUE 
    0x6ea: v6ea = ISZERO v6e8
    0x6eb: v6eb(0x6f3) = CONST 
    0x6ee: JUMPI v6eb(0x6f3), v6ea

    Begin block 0x6ef
    prev=[0x6e7], succ=[]
    =================================
    0x6ef: v6ef(0x0) = CONST 
    0x6f2: REVERT v6ef(0x0), v6ef(0x0)

    Begin block 0x6f3
    prev=[0x6e7], succ=[0x1675]
    =================================
    0x6f5: v6f5(0x6fc) = CONST 
    0x6f8: v6f8(0x1675) = CONST 
    0x6fb: JUMP v6f8(0x1675)

    Begin block 0x1675
    prev=[0x6f3], succ=[0x16cd, 0x16d1]
    =================================
    0x1676: v1676(0x1) = CONST 
    0x1678: v1678(0x0) = CONST 
    0x167b: v167b = SLOAD v1676(0x1)
    0x167d: v167d(0x100) = CONST 
    0x1680: v1680(0x1) = EXP v167d(0x100), v1678(0x0)
    0x1682: v1682 = DIV v167b, v1680(0x1)
    0x1683: v1683(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1698: v1698 = AND v1683(0xffffffffffffffffffffffffffffffffffffffff), v1682
    0x1699: v1699(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ae: v16ae = AND v1699(0xffffffffffffffffffffffffffffffffffffffff), v1698
    0x16af: v16af = CALLER 
    0x16b0: v16b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16c5: v16c5 = AND v16b0(0xffffffffffffffffffffffffffffffffffffffff), v16af
    0x16c6: v16c6 = EQ v16c5, v16ae
    0x16c7: v16c7 = ISZERO v16c6
    0x16c8: v16c8 = ISZERO v16c7
    0x16c9: v16c9(0x16d1) = CONST 
    0x16cc: JUMPI v16c9(0x16d1), v16c8

    Begin block 0x16cd
    prev=[0x1675], succ=[]
    =================================
    0x16cd: v16cd(0x0) = CONST 
    0x16d0: REVERT v16cd(0x0), v16cd(0x0)

    Begin block 0x16d1
    prev=[0x1675], succ=[0x6fc]
    =================================
    0x16d2: v16d2(0x0) = CONST 
    0x16d4: v16d4(0x6) = CONST 
    0x16d6: v16d6(0x0) = CONST 
    0x16d8: v16d8(0x100) = CONST 
    0x16db: v16db(0x1) = EXP v16d8(0x100), v16d6(0x0)
    0x16dd: v16dd = SLOAD v16d4(0x6)
    0x16df: v16df(0xff) = CONST 
    0x16e1: v16e1(0xff) = MUL v16df(0xff), v16db(0x1)
    0x16e2: v16e2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v16e1(0xff)
    0x16e3: v16e3 = AND v16e2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v16dd
    0x16e6: v16e6(0x1) = ISZERO v16d2(0x0)
    0x16e7: v16e7(0x0) = ISZERO v16e6(0x1)
    0x16e8: v16e8(0x0) = MUL v16e7(0x0), v16db(0x1)
    0x16e9: v16e9 = OR v16e8(0x0), v16e3
    0x16eb: SSTORE v16d4(0x6), v16e9
    0x16ed: JUMP v6f5(0x6fc)

    Begin block 0x6fc
    prev=[0x16d1], succ=[]
    =================================
    0x6fd: STOP 

}

function PauseICO()() public {
    Begin block 0x6fe
    prev=[], succ=[0x706, 0x70a]
    =================================
    0x6ff: v6ff = CALLVALUE 
    0x701: v701 = ISZERO v6ff
    0x702: v702(0x70a) = CONST 
    0x705: JUMPI v702(0x70a), v701

    Begin block 0x706
    prev=[0x6fe], succ=[]
    =================================
    0x706: v706(0x0) = CONST 
    0x709: REVERT v706(0x0), v706(0x0)

    Begin block 0x70a
    prev=[0x6fe], succ=[0x16ee]
    =================================
    0x70c: v70c(0x713) = CONST 
    0x70f: v70f(0x16ee) = CONST 
    0x712: JUMP v70f(0x16ee)

    Begin block 0x16ee
    prev=[0x70a], succ=[0x1746, 0x174a]
    =================================
    0x16ef: v16ef(0x1) = CONST 
    0x16f1: v16f1(0x0) = CONST 
    0x16f4: v16f4 = SLOAD v16ef(0x1)
    0x16f6: v16f6(0x100) = CONST 
    0x16f9: v16f9(0x1) = EXP v16f6(0x100), v16f1(0x0)
    0x16fb: v16fb = DIV v16f4, v16f9(0x1)
    0x16fc: v16fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1711: v1711 = AND v16fc(0xffffffffffffffffffffffffffffffffffffffff), v16fb
    0x1712: v1712(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1727: v1727 = AND v1712(0xffffffffffffffffffffffffffffffffffffffff), v1711
    0x1728: v1728 = CALLER 
    0x1729: v1729(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173e: v173e = AND v1729(0xffffffffffffffffffffffffffffffffffffffff), v1728
    0x173f: v173f = EQ v173e, v1727
    0x1740: v1740 = ISZERO v173f
    0x1741: v1741 = ISZERO v1740
    0x1742: v1742(0x174a) = CONST 
    0x1745: JUMPI v1742(0x174a), v1741

    Begin block 0x1746
    prev=[0x16ee], succ=[]
    =================================
    0x1746: v1746(0x0) = CONST 
    0x1749: REVERT v1746(0x0), v1746(0x0)

    Begin block 0x174a
    prev=[0x16ee], succ=[0x713]
    =================================
    0x174b: v174b(0x1) = CONST 
    0x174d: v174d(0x6) = CONST 
    0x174f: v174f(0x0) = CONST 
    0x1751: v1751(0x100) = CONST 
    0x1754: v1754(0x1) = EXP v1751(0x100), v174f(0x0)
    0x1756: v1756 = SLOAD v174d(0x6)
    0x1758: v1758(0xff) = CONST 
    0x175a: v175a(0xff) = MUL v1758(0xff), v1754(0x1)
    0x175b: v175b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v175a(0xff)
    0x175c: v175c = AND v175b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1756
    0x175f: v175f(0x0) = ISZERO v174b(0x1)
    0x1760: v1760(0x1) = ISZERO v175f(0x0)
    0x1761: v1761(0x1) = MUL v1760(0x1), v1754(0x1)
    0x1762: v1762 = OR v1761(0x1), v175c
    0x1764: SSTORE v174d(0x6), v1762
    0x1766: JUMP v70c(0x713)

    Begin block 0x713
    prev=[0x174a], succ=[]
    =================================
    0x714: STOP 

}

function start_POSTICO()() public {
    Begin block 0x715
    prev=[], succ=[0x71d, 0x721]
    =================================
    0x716: v716 = CALLVALUE 
    0x718: v718 = ISZERO v716
    0x719: v719(0x721) = CONST 
    0x71c: JUMPI v719(0x721), v718

    Begin block 0x71d
    prev=[0x715], succ=[]
    =================================
    0x71d: v71d(0x0) = CONST 
    0x720: REVERT v71d(0x0), v71d(0x0)

    Begin block 0x721
    prev=[0x715], succ=[0x1767]
    =================================
    0x723: v723(0x72a) = CONST 
    0x726: v726(0x1767) = CONST 
    0x729: JUMP v726(0x1767)

    Begin block 0x1767
    prev=[0x721], succ=[0x17bf, 0x17c3]
    =================================
    0x1768: v1768(0x1) = CONST 
    0x176a: v176a(0x0) = CONST 
    0x176d: v176d = SLOAD v1768(0x1)
    0x176f: v176f(0x100) = CONST 
    0x1772: v1772(0x1) = EXP v176f(0x100), v176a(0x0)
    0x1774: v1774 = DIV v176d, v1772(0x1)
    0x1775: v1775(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x178a: v178a = AND v1775(0xffffffffffffffffffffffffffffffffffffffff), v1774
    0x178b: v178b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17a0: v17a0 = AND v178b(0xffffffffffffffffffffffffffffffffffffffff), v178a
    0x17a1: v17a1 = CALLER 
    0x17a2: v17a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b7: v17b7 = AND v17a2(0xffffffffffffffffffffffffffffffffffffffff), v17a1
    0x17b8: v17b8 = EQ v17b7, v17a0
    0x17b9: v17b9 = ISZERO v17b8
    0x17ba: v17ba = ISZERO v17b9
    0x17bb: v17bb(0x17c3) = CONST 
    0x17be: JUMPI v17bb(0x17c3), v17ba

    Begin block 0x17bf
    prev=[0x1767], succ=[]
    =================================
    0x17bf: v17bf(0x0) = CONST 
    0x17c2: REVERT v17bf(0x0), v17bf(0x0)

    Begin block 0x17c3
    prev=[0x1767], succ=[0x17d0, 0x17d1]
    =================================
    0x17c4: v17c4(0x0) = CONST 
    0x17c7: v17c7(0x3) = CONST 
    0x17ca: v17ca(0x0) = GT v17c4(0x0), v17c7(0x3)
    0x17cb: v17cb(0x1) = ISZERO v17ca(0x0)
    0x17cc: v17cc(0x17d1) = CONST 
    0x17cf: JUMPI v17cc(0x17d1), v17cb(0x1)

    Begin block 0x17d0
    prev=[0x17c3], succ=[]
    =================================
    0x17d0: THROW 

    Begin block 0x17d1
    prev=[0x17c3], succ=[0x17eb, 0x17ec]
    =================================
    0x17d2: v17d2(0xf) = CONST 
    0x17d4: v17d4(0x0) = CONST 
    0x17d7: v17d7 = SLOAD v17d2(0xf)
    0x17d9: v17d9(0x100) = CONST 
    0x17dc: v17dc(0x1) = EXP v17d9(0x100), v17d4(0x0)
    0x17de: v17de = DIV v17d7, v17dc(0x1)
    0x17df: v17df(0xff) = CONST 
    0x17e1: v17e1 = AND v17df(0xff), v17de
    0x17e2: v17e2(0x3) = CONST 
    0x17e5: v17e5 = GT v17e1, v17e2(0x3)
    0x17e6: v17e6 = ISZERO v17e5
    0x17e7: v17e7(0x17ec) = CONST 
    0x17ea: JUMPI v17e7(0x17ec), v17e6

    Begin block 0x17eb
    prev=[0x17d1], succ=[]
    =================================
    0x17eb: THROW 

    Begin block 0x17ec
    prev=[0x17d1], succ=[0x17f4, 0x17f8]
    =================================
    0x17ed: v17ed = EQ v17e1, v17c4(0x0)
    0x17ee: v17ee = ISZERO v17ed
    0x17ef: v17ef = ISZERO v17ee
    0x17f0: v17f0(0x17f8) = CONST 
    0x17f3: JUMPI v17f0(0x17f8), v17ef

    Begin block 0x17f4
    prev=[0x17ec], succ=[]
    =================================
    0x17f4: v17f4(0x0) = CONST 
    0x17f7: REVERT v17f4(0x0), v17f4(0x0)

    Begin block 0x17f8
    prev=[0x17ec], succ=[0x1816, 0x1817]
    =================================
    0x17f9: v17f9(0x1) = CONST 
    0x17fb: v17fb(0xf) = CONST 
    0x17fd: v17fd(0x0) = CONST 
    0x17ff: v17ff(0x100) = CONST 
    0x1802: v1802(0x1) = EXP v17ff(0x100), v17fd(0x0)
    0x1804: v1804 = SLOAD v17fb(0xf)
    0x1806: v1806(0xff) = CONST 
    0x1808: v1808(0xff) = MUL v1806(0xff), v1802(0x1)
    0x1809: v1809(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1808(0xff)
    0x180a: v180a = AND v1809(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1804
    0x180d: v180d(0x3) = CONST 
    0x1810: v1810(0x0) = GT v17f9(0x1), v180d(0x3)
    0x1811: v1811(0x1) = ISZERO v1810(0x0)
    0x1812: v1812(0x1817) = CONST 
    0x1815: JUMPI v1812(0x1817), v1811(0x1)

    Begin block 0x1816
    prev=[0x17f8], succ=[]
    =================================
    0x1816: THROW 

    Begin block 0x1817
    prev=[0x17f8], succ=[0x72a]
    =================================
    0x1818: v1818 = MUL v17f9(0x1), v1802(0x1)
    0x1819: v1819 = OR v1818, v180a
    0x181b: SSTORE v17fb(0xf), v1819
    0x181d: v181d(0x0) = CONST 
    0x181f: v181f(0x6) = CONST 
    0x1821: v1821(0x0) = CONST 
    0x1823: v1823(0x100) = CONST 
    0x1826: v1826(0x1) = EXP v1823(0x100), v1821(0x0)
    0x1828: v1828 = SLOAD v181f(0x6)
    0x182a: v182a(0xff) = CONST 
    0x182c: v182c(0xff) = MUL v182a(0xff), v1826(0x1)
    0x182d: v182d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v182c(0xff)
    0x182e: v182e = AND v182d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1828
    0x1831: v1831(0x1) = ISZERO v181d(0x0)
    0x1832: v1832(0x0) = ISZERO v1831(0x1)
    0x1833: v1833(0x0) = MUL v1832(0x0), v1826(0x1)
    0x1834: v1834 = OR v1833(0x0), v182e
    0x1836: SSTORE v181f(0x6), v1834
    0x1838: v1838(0x108b2a2c28029094000000) = CONST 
    0x1844: v1844(0x9) = CONST 
    0x1848: SSTORE v1844(0x9), v1838(0x108b2a2c28029094000000)
    0x184a: v184a(0x9) = CONST 
    0x184c: v184c = SLOAD v184a(0x9)
    0x184d: v184d(0xb) = CONST 
    0x184f: v184f(0x0) = CONST 
    0x1851: v1851 = ADDRESS 
    0x1852: v1852(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1867: v1867 = AND v1852(0xffffffffffffffffffffffffffffffffffffffff), v1851
    0x1868: v1868(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187d: v187d = AND v1868(0xffffffffffffffffffffffffffffffffffffffff), v1867
    0x187f: MSTORE v184f(0x0), v187d
    0x1880: v1880(0x20) = CONST 
    0x1882: v1882(0x20) = ADD v1880(0x20), v184f(0x0)
    0x1885: MSTORE v1882(0x20), v184d(0xb)
    0x1886: v1886(0x20) = CONST 
    0x1888: v1888(0x40) = ADD v1886(0x20), v1882(0x20)
    0x1889: v1889(0x0) = CONST 
    0x188b: v188b = SHA3 v1889(0x0), v1888(0x40)
    0x188e: SSTORE v188b, v184c
    0x1890: v1890 = TIMESTAMP 
    0x1891: v1891(0x7) = CONST 
    0x1895: SSTORE v1891(0x7), v1890
    0x1897: v1897(0x76a700) = CONST 
    0x189b: v189b = TIMESTAMP 
    0x189c: v189c = ADD v189b, v1897(0x76a700)
    0x189d: v189d(0x8) = CONST 
    0x18a1: SSTORE v189d(0x8), v189c
    0x18a3: v18a3(0x5) = CONST 
    0x18a5: v18a5(0x2) = CONST 
    0x18a9: SSTORE v18a5(0x2), v18a3(0x5)
    0x18ab: v18ab = ADDRESS 
    0x18ac: v18ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c1: v18c1 = AND v18ac(0xffffffffffffffffffffffffffffffffffffffff), v18ab
    0x18c2: v18c2(0x0) = CONST 
    0x18c4: v18c4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x18e5: v18e5(0x9) = CONST 
    0x18e7: v18e7 = SLOAD v18e5(0x9)
    0x18e8: v18e8(0x40) = CONST 
    0x18ea: v18ea = MLOAD v18e8(0x40)
    0x18ee: MSTORE v18ea, v18e7
    0x18ef: v18ef(0x20) = CONST 
    0x18f1: v18f1 = ADD v18ef(0x20), v18ea
    0x18f5: v18f5(0x40) = CONST 
    0x18f7: v18f7 = MLOAD v18f5(0x40)
    0x18fa: v18fa = SUB v18f1, v18f7
    0x18fc: LOG3 v18f7, v18fa, v18c4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v18c2(0x0), v18c1
    0x18fe: JUMP v723(0x72a)

    Begin block 0x72a
    prev=[0x1817], succ=[]
    =================================
    0x72b: STOP 

}

function allowance(address,address)() public {
    Begin block 0x72c
    prev=[], succ=[0x734, 0x738]
    =================================
    0x72d: v72d = CALLVALUE 
    0x72f: v72f = ISZERO v72d
    0x730: v730(0x738) = CONST 
    0x733: JUMPI v730(0x738), v72f

    Begin block 0x734
    prev=[0x72c], succ=[]
    =================================
    0x734: v734(0x0) = CONST 
    0x737: REVERT v734(0x0), v734(0x0)

    Begin block 0x738
    prev=[0x72c], succ=[0x18ff]
    =================================
    0x73a: v73a(0x78d) = CONST 
    0x73d: v73d(0x4) = CONST 
    0x740: v740 = CALLDATASIZE 
    0x741: v741 = SUB v740, v73d(0x4)
    0x743: v743 = ADD v73d(0x4), v741
    0x747: v747 = CALLDATALOAD v73d(0x4)
    0x748: v748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75d: v75d = AND v748(0xffffffffffffffffffffffffffffffffffffffff), v747
    0x75f: v75f(0x20) = CONST 
    0x761: v761(0x24) = ADD v75f(0x20), v73d(0x4)
    0x767: v767 = CALLDATALOAD v761(0x24)
    0x768: v768(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77d: v77d = AND v768(0xffffffffffffffffffffffffffffffffffffffff), v767
    0x77f: v77f(0x20) = CONST 
    0x781: v781(0x44) = ADD v77f(0x20), v761(0x24)
    0x789: v789(0x18ff) = CONST 
    0x78c: JUMP v789(0x18ff)

    Begin block 0x18ff
    prev=[0x738], succ=[0x1922, 0x193e]
    =================================
    0x1900: v1900(0x0) = CONST 
    0x1904: v1904(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1919: v1919 = AND v1904(0xffffffffffffffffffffffffffffffffffffffff), v75d
    0x191a: v191a = EQ v1919, v1900(0x0)
    0x191b: v191b = ISZERO v191a
    0x191d: v191d = ISZERO v191b
    0x191e: v191e(0x193e) = CONST 
    0x1921: JUMPI v191e(0x193e), v191d

    Begin block 0x1922
    prev=[0x18ff], succ=[0x193e]
    =================================
    0x1923: v1923(0x0) = CONST 
    0x1926: v1926(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x193b: v193b = AND v1926(0xffffffffffffffffffffffffffffffffffffffff), v77d
    0x193c: v193c = EQ v193b, v1923(0x0)
    0x193d: v193d = ISZERO v193c
    0x9df0: v9df0(0x193e) = CONST 
    0x9e10: JUMP v9df0(0x193e)

    Begin block 0x193e
    prev=[0x18ff, 0x1922], succ=[0x1945, 0x1949]
    =================================
    0x193e_0x0: v193e_0 = PHI v191b, v193d
    0x193f: v193f = ISZERO v193e_0
    0x1940: v1940 = ISZERO v193f
    0x1941: v1941(0x1949) = CONST 
    0x1944: JUMPI v1941(0x1949), v1940

    Begin block 0x1945
    prev=[0x193e], succ=[]
    =================================
    0x1945: v1945(0x0) = CONST 
    0x1948: REVERT v1945(0x0), v1945(0x0)

    Begin block 0x1949
    prev=[0x193e], succ=[0x78d]
    =================================
    0x194a: v194a(0xc) = CONST 
    0x194c: v194c(0x0) = CONST 
    0x194f: v194f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1964: v1964 = AND v194f(0xffffffffffffffffffffffffffffffffffffffff), v75d
    0x1965: v1965(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x197a: v197a = AND v1965(0xffffffffffffffffffffffffffffffffffffffff), v1964
    0x197c: MSTORE v194c(0x0), v197a
    0x197d: v197d(0x20) = CONST 
    0x197f: v197f(0x20) = ADD v197d(0x20), v194c(0x0)
    0x1982: MSTORE v197f(0x20), v194a(0xc)
    0x1983: v1983(0x20) = CONST 
    0x1985: v1985(0x40) = ADD v1983(0x20), v197f(0x20)
    0x1986: v1986(0x0) = CONST 
    0x1988: v1988 = SHA3 v1986(0x0), v1985(0x40)
    0x1989: v1989(0x0) = CONST 
    0x198c: v198c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a1: v19a1 = AND v198c(0xffffffffffffffffffffffffffffffffffffffff), v77d
    0x19a2: v19a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19b7: v19b7 = AND v19a2(0xffffffffffffffffffffffffffffffffffffffff), v19a1
    0x19b9: MSTORE v1989(0x0), v19b7
    0x19ba: v19ba(0x20) = CONST 
    0x19bc: v19bc(0x20) = ADD v19ba(0x20), v1989(0x0)
    0x19bf: MSTORE v19bc(0x20), v1988
    0x19c0: v19c0(0x20) = CONST 
    0x19c2: v19c2(0x40) = ADD v19c0(0x20), v19bc(0x20)
    0x19c3: v19c3(0x0) = CONST 
    0x19c5: v19c5 = SHA3 v19c3(0x0), v19c2(0x40)
    0x19c6: v19c6 = SLOAD v19c5
    0x19cd: JUMP v73a(0x78d)

    Begin block 0x78d
    prev=[0x1949], succ=[]
    =================================
    0x78e: v78e(0x40) = CONST 
    0x790: v790 = MLOAD v78e(0x40)
    0x794: MSTORE v790, v19c6
    0x795: v795(0x20) = CONST 
    0x797: v797 = ADD v795(0x20), v790
    0x79b: v79b(0x40) = CONST 
    0x79d: v79d = MLOAD v79b(0x40)
    0x7a0: v7a0 = SUB v797, v79d
    0x7a2: RETURN v79d, v7a0

}

function priceFactor()() public {
    Begin block 0x7a3
    prev=[], succ=[0x7ab, 0x7af]
    =================================
    0x7a4: v7a4 = CALLVALUE 
    0x7a6: v7a6 = ISZERO v7a4
    0x7a7: v7a7(0x7af) = CONST 
    0x7aa: JUMPI v7a7(0x7af), v7a6

    Begin block 0x7ab
    prev=[0x7a3], succ=[]
    =================================
    0x7ab: v7ab(0x0) = CONST 
    0x7ae: REVERT v7ab(0x0), v7ab(0x0)

    Begin block 0x7af
    prev=[0x7a3], succ=[0x19ce]
    =================================
    0x7b1: v7b1(0x7b8) = CONST 
    0x7b4: v7b4(0x19ce) = CONST 
    0x7b7: JUMP v7b4(0x19ce)

    Begin block 0x19ce
    prev=[0x7af], succ=[0x7b8]
    =================================
    0x19cf: v19cf(0xa) = CONST 
    0x19d1: v19d1 = SLOAD v19cf(0xa)
    0x19d3: JUMP v7b1(0x7b8)

    Begin block 0x7b8
    prev=[0x19ce], succ=[]
    =================================
    0x7b9: v7b9(0x40) = CONST 
    0x7bb: v7bb = MLOAD v7b9(0x40)
    0x7bf: MSTORE v7bb, v19d1
    0x7c0: v7c0(0x20) = CONST 
    0x7c2: v7c2 = ADD v7c0(0x20), v7bb
    0x7c6: v7c6(0x40) = CONST 
    0x7c8: v7c8 = MLOAD v7c6(0x40)
    0x7cb: v7cb = SUB v7c2, v7c8
    0x7cd: RETURN v7c8, v7cb

}

function transferOwnership(address)() public {
    Begin block 0x7ce
    prev=[], succ=[0x7d6, 0x7da]
    =================================
    0x7cf: v7cf = CALLVALUE 
    0x7d1: v7d1 = ISZERO v7cf
    0x7d2: v7d2(0x7da) = CONST 
    0x7d5: JUMPI v7d2(0x7da), v7d1

    Begin block 0x7d6
    prev=[0x7ce], succ=[]
    =================================
    0x7d6: v7d6(0x0) = CONST 
    0x7d9: REVERT v7d6(0x0), v7d6(0x0)

    Begin block 0x7da
    prev=[0x7ce], succ=[0x19d4]
    =================================
    0x7dc: v7dc(0x80f) = CONST 
    0x7df: v7df(0x4) = CONST 
    0x7e2: v7e2 = CALLDATASIZE 
    0x7e3: v7e3 = SUB v7e2, v7df(0x4)
    0x7e5: v7e5 = ADD v7df(0x4), v7e3
    0x7e9: v7e9 = CALLDATALOAD v7df(0x4)
    0x7ea: v7ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ff: v7ff = AND v7ea(0xffffffffffffffffffffffffffffffffffffffff), v7e9
    0x801: v801(0x20) = CONST 
    0x803: v803(0x24) = ADD v801(0x20), v7df(0x4)
    0x80b: v80b(0x19d4) = CONST 
    0x80e: JUMP v80b(0x19d4)

    Begin block 0x19d4
    prev=[0x7da], succ=[0x1a2c, 0x1a30]
    =================================
    0x19d5: v19d5(0x1) = CONST 
    0x19d7: v19d7(0x0) = CONST 
    0x19da: v19da = SLOAD v19d5(0x1)
    0x19dc: v19dc(0x100) = CONST 
    0x19df: v19df(0x1) = EXP v19dc(0x100), v19d7(0x0)
    0x19e1: v19e1 = DIV v19da, v19df(0x1)
    0x19e2: v19e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f7: v19f7 = AND v19e2(0xffffffffffffffffffffffffffffffffffffffff), v19e1
    0x19f8: v19f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a0d: v1a0d = AND v19f8(0xffffffffffffffffffffffffffffffffffffffff), v19f7
    0x1a0e: v1a0e = CALLER 
    0x1a0f: v1a0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a24: v1a24 = AND v1a0f(0xffffffffffffffffffffffffffffffffffffffff), v1a0e
    0x1a25: v1a25 = EQ v1a24, v1a0d
    0x1a26: v1a26 = ISZERO v1a25
    0x1a27: v1a27 = ISZERO v1a26
    0x1a28: v1a28(0x1a30) = CONST 
    0x1a2b: JUMPI v1a28(0x1a30), v1a27

    Begin block 0x1a2c
    prev=[0x19d4], succ=[]
    =================================
    0x1a2c: v1a2c(0x0) = CONST 
    0x1a2f: REVERT v1a2c(0x0), v1a2c(0x0)

    Begin block 0x1a30
    prev=[0x19d4], succ=[0x1a52, 0x1a56]
    =================================
    0x1a31: v1a31(0x0) = CONST 
    0x1a34: v1a34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a49: v1a49 = AND v1a34(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1a4a: v1a4a = EQ v1a49, v1a31(0x0)
    0x1a4b: v1a4b = ISZERO v1a4a
    0x1a4c: v1a4c = ISZERO v1a4b
    0x1a4d: v1a4d = ISZERO v1a4c
    0x1a4e: v1a4e(0x1a56) = CONST 
    0x1a51: JUMPI v1a4e(0x1a56), v1a4d

    Begin block 0x1a52
    prev=[0x1a30], succ=[]
    =================================
    0x1a52: v1a52(0x0) = CONST 
    0x1a55: REVERT v1a52(0x0), v1a52(0x0)

    Begin block 0x1a56
    prev=[0x1a30], succ=[0x1b09]
    =================================
    0x1a57: v1a57(0x1b09) = CONST 
    0x1a5a: v1a5a(0xb) = CONST 
    0x1a5c: v1a5c(0x0) = CONST 
    0x1a5e: v1a5e(0x1) = CONST 
    0x1a60: v1a60(0x0) = CONST 
    0x1a63: v1a63 = SLOAD v1a5e(0x1)
    0x1a65: v1a65(0x100) = CONST 
    0x1a68: v1a68(0x1) = EXP v1a65(0x100), v1a60(0x0)
    0x1a6a: v1a6a = DIV v1a63, v1a68(0x1)
    0x1a6b: v1a6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a80: v1a80 = AND v1a6b(0xffffffffffffffffffffffffffffffffffffffff), v1a6a
    0x1a81: v1a81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a96: v1a96 = AND v1a81(0xffffffffffffffffffffffffffffffffffffffff), v1a80
    0x1a97: v1a97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aac: v1aac = AND v1a97(0xffffffffffffffffffffffffffffffffffffffff), v1a96
    0x1aae: MSTORE v1a5c(0x0), v1aac
    0x1aaf: v1aaf(0x20) = CONST 
    0x1ab1: v1ab1(0x20) = ADD v1aaf(0x20), v1a5c(0x0)
    0x1ab4: MSTORE v1ab1(0x20), v1a5a(0xb)
    0x1ab5: v1ab5(0x20) = CONST 
    0x1ab7: v1ab7(0x40) = ADD v1ab5(0x20), v1ab1(0x20)
    0x1ab8: v1ab8(0x0) = CONST 
    0x1aba: v1aba = SHA3 v1ab8(0x0), v1ab7(0x40)
    0x1abb: v1abb = SLOAD v1aba
    0x1abc: v1abc(0xb) = CONST 
    0x1abe: v1abe(0x0) = CONST 
    0x1ac1: v1ac1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad6: v1ad6 = AND v1ac1(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1ad7: v1ad7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aec: v1aec = AND v1ad7(0xffffffffffffffffffffffffffffffffffffffff), v1ad6
    0x1aee: MSTORE v1abe(0x0), v1aec
    0x1aef: v1aef(0x20) = CONST 
    0x1af1: v1af1(0x20) = ADD v1aef(0x20), v1abe(0x0)
    0x1af4: MSTORE v1af1(0x20), v1abc(0xb)
    0x1af5: v1af5(0x20) = CONST 
    0x1af7: v1af7(0x40) = ADD v1af5(0x20), v1af1(0x20)
    0x1af8: v1af8(0x0) = CONST 
    0x1afa: v1afa = SHA3 v1af8(0x0), v1af7(0x40)
    0x1afb: v1afb = SLOAD v1afa
    0x1afc: v1afc(0x1cb4) = CONST 
    0x1b02: v1b02(0xffffffff) = CONST 
    0x1b07: v1b07(0x1cb4) = AND v1b02(0xffffffff), v1afc(0x1cb4)
    0x1b08: v1b08_0 = CALLPRIVATE v1b07(0x1cb4), v1abb, v1afb, v1a57(0x1b09)

    Begin block 0x1b09
    prev=[0x1a56], succ=[0x80f]
    =================================
    0x1b0a: v1b0a(0xb) = CONST 
    0x1b0c: v1b0c(0x0) = CONST 
    0x1b0f: v1b0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b24: v1b24 = AND v1b0f(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1b25: v1b25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b3a: v1b3a = AND v1b25(0xffffffffffffffffffffffffffffffffffffffff), v1b24
    0x1b3c: MSTORE v1b0c(0x0), v1b3a
    0x1b3d: v1b3d(0x20) = CONST 
    0x1b3f: v1b3f(0x20) = ADD v1b3d(0x20), v1b0c(0x0)
    0x1b42: MSTORE v1b3f(0x20), v1b0a(0xb)
    0x1b43: v1b43(0x20) = CONST 
    0x1b45: v1b45(0x40) = ADD v1b43(0x20), v1b3f(0x20)
    0x1b46: v1b46(0x0) = CONST 
    0x1b48: v1b48 = SHA3 v1b46(0x0), v1b45(0x40)
    0x1b4b: SSTORE v1b48, v1b08_0
    0x1b4d: v1b4d(0x0) = CONST 
    0x1b4f: v1b4f(0xb) = CONST 
    0x1b51: v1b51(0x0) = CONST 
    0x1b53: v1b53(0x1) = CONST 
    0x1b55: v1b55(0x0) = CONST 
    0x1b58: v1b58 = SLOAD v1b53(0x1)
    0x1b5a: v1b5a(0x100) = CONST 
    0x1b5d: v1b5d(0x1) = EXP v1b5a(0x100), v1b55(0x0)
    0x1b5f: v1b5f = DIV v1b58, v1b5d(0x1)
    0x1b60: v1b60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b75: v1b75 = AND v1b60(0xffffffffffffffffffffffffffffffffffffffff), v1b5f
    0x1b76: v1b76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b8b: v1b8b = AND v1b76(0xffffffffffffffffffffffffffffffffffffffff), v1b75
    0x1b8c: v1b8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ba1: v1ba1 = AND v1b8c(0xffffffffffffffffffffffffffffffffffffffff), v1b8b
    0x1ba3: MSTORE v1b51(0x0), v1ba1
    0x1ba4: v1ba4(0x20) = CONST 
    0x1ba6: v1ba6(0x20) = ADD v1ba4(0x20), v1b51(0x0)
    0x1ba9: MSTORE v1ba6(0x20), v1b4f(0xb)
    0x1baa: v1baa(0x20) = CONST 
    0x1bac: v1bac(0x40) = ADD v1baa(0x20), v1ba6(0x20)
    0x1bad: v1bad(0x0) = CONST 
    0x1baf: v1baf = SHA3 v1bad(0x0), v1bac(0x40)
    0x1bb2: SSTORE v1baf, v1b4d(0x0)
    0x1bb5: v1bb5(0x1) = CONST 
    0x1bb7: v1bb7(0x0) = CONST 
    0x1bb9: v1bb9(0x100) = CONST 
    0x1bbc: v1bbc(0x1) = EXP v1bb9(0x100), v1bb7(0x0)
    0x1bbe: v1bbe = SLOAD v1bb5(0x1)
    0x1bc0: v1bc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bd5: v1bd5(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1bc0(0xffffffffffffffffffffffffffffffffffffffff), v1bbc(0x1)
    0x1bd6: v1bd6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1bd5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bd7: v1bd7 = AND v1bd6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1bbe
    0x1bda: v1bda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bef: v1bef = AND v1bda(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1bf0: v1bf0 = MUL v1bef, v1bbc(0x1)
    0x1bf1: v1bf1 = OR v1bf0, v1bd7
    0x1bf3: SSTORE v1bb5(0x1), v1bf1
    0x1bf6: v1bf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c0b: v1c0b = AND v1bf6(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1c0c: v1c0c = CALLER 
    0x1c0d: v1c0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c22: v1c22 = AND v1c0d(0xffffffffffffffffffffffffffffffffffffffff), v1c0c
    0x1c23: v1c23(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1c44: v1c44(0xb) = CONST 
    0x1c46: v1c46(0x0) = CONST 
    0x1c49: v1c49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c5e: v1c5e = AND v1c49(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x1c5f: v1c5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c74: v1c74 = AND v1c5f(0xffffffffffffffffffffffffffffffffffffffff), v1c5e
    0x1c76: MSTORE v1c46(0x0), v1c74
    0x1c77: v1c77(0x20) = CONST 
    0x1c79: v1c79(0x20) = ADD v1c77(0x20), v1c46(0x0)
    0x1c7c: MSTORE v1c79(0x20), v1c44(0xb)
    0x1c7d: v1c7d(0x20) = CONST 
    0x1c7f: v1c7f(0x40) = ADD v1c7d(0x20), v1c79(0x20)
    0x1c80: v1c80(0x0) = CONST 
    0x1c82: v1c82 = SHA3 v1c80(0x0), v1c7f(0x40)
    0x1c83: v1c83 = SLOAD v1c82
    0x1c84: v1c84(0x40) = CONST 
    0x1c86: v1c86 = MLOAD v1c84(0x40)
    0x1c8a: MSTORE v1c86, v1c83
    0x1c8b: v1c8b(0x20) = CONST 
    0x1c8d: v1c8d = ADD v1c8b(0x20), v1c86
    0x1c91: v1c91(0x40) = CONST 
    0x1c93: v1c93 = MLOAD v1c91(0x40)
    0x1c96: v1c96 = SUB v1c8d, v1c93
    0x1c98: LOG3 v1c93, v1c96, v1c23(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1c22, v1c0b
    0x1c9a: JUMP v7dc(0x80f)

    Begin block 0x80f
    prev=[0x1b09], succ=[]
    =================================
    0x810: STOP 

}

function 0x811(v811arg0, v811arg1, v811arg2) private {
    Begin block 0x811
    prev=[], succ=[0x81e, 0x826]
    =================================
    0x812: v812(0x0) = CONST 
    0x815: v815(0x0) = CONST 
    0x818: v818 = EQ v811arg1, v815(0x0)
    0x819: v819 = ISZERO v818
    0x81a: v81a(0x826) = CONST 
    0x81d: JUMPI v81a(0x826), v819

    Begin block 0x81e
    prev=[0x811], succ=[0x13c40]
    =================================
    0x81e: v81e(0x0) = CONST 
    0x822: v822(0x13c40) = CONST 
    0x825: JUMP v822(0x13c40)

    Begin block 0x13c40
    prev=[0x81e], succ=[]
    =================================
    0x13c46: RETURNPRIVATE v811arg2, v81e(0x0)

    Begin block 0x826
    prev=[0x811], succ=[0x836, 0x837]
    =================================
    0x829: v829 = MUL v811arg1, v811arg0
    0x830: v830 = ISZERO v811arg1
    0x831: v831 = ISZERO v830
    0x832: v832(0x837) = CONST 
    0x835: JUMPI v832(0x837), v831

    Begin block 0x836
    prev=[0x826], succ=[]
    =================================
    0x836: THROW 

    Begin block 0x837
    prev=[0x826], succ=[0x840, 0x841]
    =================================
    0x838: v838 = DIV v829, v811arg1
    0x839: v839 = EQ v838, v811arg0
    0x83a: v83a = ISZERO v839
    0x83b: v83b = ISZERO v83a
    0x83c: v83c(0x841) = CONST 
    0x83f: JUMPI v83c(0x841), v83b

    Begin block 0x840
    prev=[0x837], succ=[]
    =================================
    0x840: THROW 

    Begin block 0x841
    prev=[0x837], succ=[0x13c66]
    =================================
    0x6bf0: v6bf0(0x13c66) = CONST 
    0x6c10: JUMP v6bf0(0x13c66)

    Begin block 0x13c66
    prev=[0x841], succ=[]
    =================================
    0x13c6c: RETURNPRIVATE v811arg2, v829

}

