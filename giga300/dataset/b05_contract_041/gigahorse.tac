// ---- Gigahorse recovered facts ----
// Contract: b05_contract_041
// Public functions (23):
//   acceptOwnership()  [0x79ba5097]
//   bet()  [0x11610c25]
//   createTime()  [0x61dcd7ab]
//   cut()  [0xe6fd604c]
//   ethQuantity()  [0x74eb936b]
//   fallback()  [0x00000000]
//   gameCount()  [0x4d1975b4]
//   gameState()  [0xd1f9c24d]
//   maxEth()  [0x54fc85ac]
//   minEth()  [0xf1fb3ace]
//   opponent()  [0x93694f67]
//   opponentAmount()  [0xbeee5852]
//   owner()  [0x8da5cb5b]
//   random(uint64)  [0x1a1a7993]
//   setCut(uint256)  [0x727cdf87]
//   setFinished()  [0x64f65cc0]
//   setMaxEth(uint256)  [0x42226e02]
//   setMinEth(uint256)  [0x854d9ed9]
//   setRunning()  [0xb143d6fb]
//   setTokenAddress(address)  [0x26a4e8d2]
//   tokenContract()  [0x55a373d6]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(uint256)  [0x2e1a7d4d]
// Storage (13 entries):
//   slot 0x0, bytes 0-7, width 8 bytes   [stor0x0_0_7]
//   slot 0x0, bytes 8-27, width 20 bytes (address-sized)   [stor0x0_8_27]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
// Access-guarded functions (8):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   setCut(uint256) guarded by stor0x0_8_27
//   setFinished() guarded by stor0x0_8_27
//   setMaxEth(uint256) guarded by stor0x0_8_27
//   setMinEth(uint256) guarded by stor0x0_8_27
//   setRunning() guarded by stor0x0_8_27
//   setTokenAddress(address) guarded by stor0x0_8_27
//   transferOwnership(address) guarded by stor0x0_8_27
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x26694]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x18094: v18094(0x26694) = CONST 
    0x180b4: JUMPI v18094(0x26694), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x27094]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x11610c25) = CONST 
    0x3c: v3c = EQ v37(0x11610c25), v35
    0x18a94: v18a94(0x27094) = CONST 
    0x18ab4: JUMPI v18a94(0x27094), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x27a94]
    =================================
    0x42: v42(0x1a1a7993) = CONST 
    0x47: v47 = EQ v42(0x1a1a7993), v35
    0x19494: v19494(0x27a94) = CONST 
    0x194b4: JUMPI v19494(0x27a94), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x28494]
    =================================
    0x4d: v4d(0x26a4e8d2) = CONST 
    0x52: v52 = EQ v4d(0x26a4e8d2), v35
    0x19e94: v19e94(0x28494) = CONST 
    0x19eb4: JUMPI v19e94(0x28494), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x28e94]
    =================================
    0x58: v58(0x2e1a7d4d) = CONST 
    0x5d: v5d = EQ v58(0x2e1a7d4d), v35
    0x1a894: v1a894(0x28e94) = CONST 
    0x1a8b4: JUMPI v1a894(0x28e94), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x29894]
    =================================
    0x63: v63(0x42226e02) = CONST 
    0x68: v68 = EQ v63(0x42226e02), v35
    0x1b294: v1b294(0x29894) = CONST 
    0x1b2b4: JUMPI v1b294(0x29894), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2a294]
    =================================
    0x6e: v6e(0x4d1975b4) = CONST 
    0x73: v73 = EQ v6e(0x4d1975b4), v35
    0x1bc94: v1bc94(0x2a294) = CONST 
    0x1bcb4: JUMPI v1bc94(0x2a294), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2ac94]
    =================================
    0x79: v79(0x54fc85ac) = CONST 
    0x7e: v7e = EQ v79(0x54fc85ac), v35
    0x1c694: v1c694(0x2ac94) = CONST 
    0x1c6b4: JUMPI v1c694(0x2ac94), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2b694]
    =================================
    0x84: v84(0x55a373d6) = CONST 
    0x89: v89 = EQ v84(0x55a373d6), v35
    0x1d094: v1d094(0x2b694) = CONST 
    0x1d0b4: JUMPI v1d094(0x2b694), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2c094]
    =================================
    0x8f: v8f(0x61dcd7ab) = CONST 
    0x94: v94 = EQ v8f(0x61dcd7ab), v35
    0x1da94: v1da94(0x2c094) = CONST 
    0x1dab4: JUMPI v1da94(0x2c094), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2ca94]
    =================================
    0x9a: v9a(0x64f65cc0) = CONST 
    0x9f: v9f = EQ v9a(0x64f65cc0), v35
    0x1e494: v1e494(0x2ca94) = CONST 
    0x1e4b4: JUMPI v1e494(0x2ca94), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2d494]
    =================================
    0xa5: va5(0x727cdf87) = CONST 
    0xaa: vaa = EQ va5(0x727cdf87), v35
    0x1ee94: v1ee94(0x2d494) = CONST 
    0x1eeb4: JUMPI v1ee94(0x2d494), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2de94]
    =================================
    0xb0: vb0(0x74eb936b) = CONST 
    0xb5: vb5 = EQ vb0(0x74eb936b), v35
    0x1f894: v1f894(0x2de94) = CONST 
    0x1f8b4: JUMPI v1f894(0x2de94), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2e894]
    =================================
    0xbb: vbb(0x79ba5097) = CONST 
    0xc0: vc0 = EQ vbb(0x79ba5097), v35
    0x20294: v20294(0x2e894) = CONST 
    0x202b4: JUMPI v20294(0x2e894), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2f294]
    =================================
    0xc6: vc6(0x854d9ed9) = CONST 
    0xcb: vcb = EQ vc6(0x854d9ed9), v35
    0x20c94: v20c94(0x2f294) = CONST 
    0x20cb4: JUMPI v20c94(0x2f294), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2fc94]
    =================================
    0xd1: vd1(0x8da5cb5b) = CONST 
    0xd6: vd6 = EQ vd1(0x8da5cb5b), v35
    0x21694: v21694(0x2fc94) = CONST 
    0x216b4: JUMPI v21694(0x2fc94), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x30694]
    =================================
    0xdc: vdc(0x93694f67) = CONST 
    0xe1: ve1 = EQ vdc(0x93694f67), v35
    0x22094: v22094(0x30694) = CONST 
    0x220b4: JUMPI v22094(0x30694), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x31094]
    =================================
    0xe7: ve7(0xb143d6fb) = CONST 
    0xec: vec = EQ ve7(0xb143d6fb), v35
    0x22a94: v22a94(0x31094) = CONST 
    0x22ab4: JUMPI v22a94(0x31094), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x31a94]
    =================================
    0xf2: vf2(0xbeee5852) = CONST 
    0xf7: vf7 = EQ vf2(0xbeee5852), v35
    0x23494: v23494(0x31a94) = CONST 
    0x234b4: JUMPI v23494(0x31a94), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x32494]
    =================================
    0xfd: vfd(0xd1f9c24d) = CONST 
    0x102: v102 = EQ vfd(0xd1f9c24d), v35
    0x23e94: v23e94(0x32494) = CONST 
    0x23eb4: JUMPI v23e94(0x32494), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x32e94]
    =================================
    0x108: v108(0xe6fd604c) = CONST 
    0x10d: v10d = EQ v108(0xe6fd604c), v35
    0x24894: v24894(0x32e94) = CONST 
    0x248b4: JUMPI v24894(0x32e94), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x33894]
    =================================
    0x113: v113(0xf1fb3ace) = CONST 
    0x118: v118 = EQ v113(0xf1fb3ace), v35
    0x25294: v25294(0x33894) = CONST 
    0x252b4: JUMPI v25294(0x33894), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x26694, 0x34294]
    =================================
    0x11e: v11e(0xf2fde38b) = CONST 
    0x123: v123 = EQ v11e(0xf2fde38b), v35
    0x25c94: v25c94(0x34294) = CONST 
    0x25cb4: JUMPI v25c94(0x34294), v123

    Begin block 0x26694
    prev=[0x0, 0x11d], succ=[]
    =================================
    0x266b4: v266b4(0x128) = CONST 
    0x266d4: CALLPRIVATE v266b4(0x128)

    Begin block 0x34294
    prev=[0x11d], succ=[]
    =================================
    0x342b4: v342b4(0x4dc) = CONST 
    0x342d4: CALLPRIVATE v342b4(0x4dc)

    Begin block 0x33894
    prev=[0x112], succ=[]
    =================================
    0x338b4: v338b4(0x4b3) = CONST 
    0x338d4: CALLPRIVATE v338b4(0x4b3)

    Begin block 0x32e94
    prev=[0x107], succ=[]
    =================================
    0x32eb4: v32eb4(0x48a) = CONST 
    0x32ed4: CALLPRIVATE v32eb4(0x48a)

    Begin block 0x32494
    prev=[0xfc], succ=[]
    =================================
    0x324b4: v324b4(0x461) = CONST 
    0x324d4: CALLPRIVATE v324b4(0x461)

    Begin block 0x31a94
    prev=[0xf1], succ=[]
    =================================
    0x31ab4: v31ab4(0x438) = CONST 
    0x31ad4: CALLPRIVATE v31ab4(0x438)

    Begin block 0x31094
    prev=[0xe6], succ=[]
    =================================
    0x310b4: v310b4(0x423) = CONST 
    0x310d4: CALLPRIVATE v310b4(0x423)

    Begin block 0x30694
    prev=[0xdb], succ=[]
    =================================
    0x306b4: v306b4(0x3ce) = CONST 
    0x306d4: CALLPRIVATE v306b4(0x3ce)

    Begin block 0x2fc94
    prev=[0xd0], succ=[]
    =================================
    0x2fcb4: v2fcb4(0x379) = CONST 
    0x2fcd4: CALLPRIVATE v2fcb4(0x379)

    Begin block 0x2f294
    prev=[0xc5], succ=[]
    =================================
    0x2f2b4: v2f2b4(0x356) = CONST 
    0x2f2d4: CALLPRIVATE v2f2b4(0x356)

    Begin block 0x2e894
    prev=[0xba], succ=[]
    =================================
    0x2e8b4: v2e8b4(0x341) = CONST 
    0x2e8d4: CALLPRIVATE v2e8b4(0x341)

    Begin block 0x2de94
    prev=[0xaf], succ=[]
    =================================
    0x2deb4: v2deb4(0x318) = CONST 
    0x2ded4: CALLPRIVATE v2deb4(0x318)

    Begin block 0x2d494
    prev=[0xa4], succ=[]
    =================================
    0x2d4b4: v2d4b4(0x2f5) = CONST 
    0x2d4d4: CALLPRIVATE v2d4b4(0x2f5)

    Begin block 0x2ca94
    prev=[0x99], succ=[]
    =================================
    0x2cab4: v2cab4(0x2e0) = CONST 
    0x2cad4: CALLPRIVATE v2cab4(0x2e0)

    Begin block 0x2c094
    prev=[0x8e], succ=[]
    =================================
    0x2c0b4: v2c0b4(0x2b7) = CONST 
    0x2c0d4: CALLPRIVATE v2c0b4(0x2b7)

    Begin block 0x2b694
    prev=[0x83], succ=[]
    =================================
    0x2b6b4: v2b6b4(0x262) = CONST 
    0x2b6d4: CALLPRIVATE v2b6b4(0x262)

    Begin block 0x2ac94
    prev=[0x78], succ=[]
    =================================
    0x2acb4: v2acb4(0x239) = CONST 
    0x2acd4: CALLPRIVATE v2acb4(0x239)

    Begin block 0x2a294
    prev=[0x6d], succ=[]
    =================================
    0x2a2b4: v2a2b4(0x210) = CONST 
    0x2a2d4: CALLPRIVATE v2a2b4(0x210)

    Begin block 0x29894
    prev=[0x62], succ=[]
    =================================
    0x298b4: v298b4(0x1ed) = CONST 
    0x298d4: CALLPRIVATE v298b4(0x1ed)

    Begin block 0x28e94
    prev=[0x57], succ=[]
    =================================
    0x28eb4: v28eb4(0x1ca) = CONST 
    0x28ed4: CALLPRIVATE v28eb4(0x1ca)

    Begin block 0x28494
    prev=[0x4c], succ=[]
    =================================
    0x284b4: v284b4(0x191) = CONST 
    0x284d4: CALLPRIVATE v284b4(0x191)

    Begin block 0x27a94
    prev=[0x41], succ=[]
    =================================
    0x27ab4: v27ab4(0x13c) = CONST 
    0x27ad4: CALLPRIVATE v27ab4(0x13c)

    Begin block 0x27094
    prev=[0xd], succ=[]
    =================================
    0x270b4: v270b4(0x132) = CONST 
    0x270d4: CALLPRIVATE v270b4(0x132)

}

function fallback()() public {
    Begin block 0x128
    prev=[], succ=[0x130]
    =================================
    0x129: v129(0x130) = CONST 
    0x12c: v12c(0x515) = CONST 
    0x12f: CALLPRIVATE v12c(0x515), v129(0x130)

    Begin block 0x130
    prev=[0x128], succ=[]
    =================================
    0x131: STOP 

}

function bet()() public {
    Begin block 0x132
    prev=[], succ=[0x13a]
    =================================
    0x133: v133(0x13a) = CONST 
    0x136: v136(0x515) = CONST 
    0x139: CALLPRIVATE v136(0x515), v133(0x13a)

    Begin block 0x13a
    prev=[0x132], succ=[]
    =================================
    0x13b: STOP 

}

function random(uint64)() public {
    Begin block 0x13c
    prev=[], succ=[0x143, 0x147]
    =================================
    0x13d: v13d = CALLVALUE 
    0x13e: v13e = ISZERO v13d
    0x13f: v13f(0x147) = CONST 
    0x142: JUMPI v13f(0x147), v13e

    Begin block 0x143
    prev=[0x13c], succ=[]
    =================================
    0x143: v143(0x0) = CONST 
    0x146: REVERT v143(0x0), v143(0x0)

    Begin block 0x147
    prev=[0x13c], succ=[0x167]
    =================================
    0x148: v148(0x167) = CONST 
    0x14b: v14b(0x4) = CONST 
    0x14f: v14f = CALLDATALOAD v14b(0x4)
    0x150: v150(0xffffffffffffffff) = CONST 
    0x159: v159 = AND v150(0xffffffffffffffff), v14f
    0x15b: v15b(0x20) = CONST 
    0x15d: v15d(0x24) = ADD v15b(0x20), v14b(0x4)
    0x163: v163(0x806) = CONST 
    0x166: v166_0 = CALLPRIVATE v163(0x806), v159, v148(0x167)

    Begin block 0x167
    prev=[0x147], succ=[]
    =================================
    0x168: v168(0x40) = CONST 
    0x16a: v16a = MLOAD v168(0x40)
    0x16d: v16d(0xffffffffffffffff) = CONST 
    0x176: v176 = AND v16d(0xffffffffffffffff), v166_0
    0x177: v177(0xffffffffffffffff) = CONST 
    0x180: v180 = AND v177(0xffffffffffffffff), v176
    0x182: MSTORE v16a, v180
    0x183: v183(0x20) = CONST 
    0x185: v185 = ADD v183(0x20), v16a
    0x189: v189(0x40) = CONST 
    0x18b: v18b = MLOAD v189(0x40)
    0x18e: v18e = SUB v185, v18b
    0x190: RETURN v18b, v18e

}

function setTokenAddress(address)() public {
    Begin block 0x191
    prev=[], succ=[0x198, 0x19c]
    =================================
    0x192: v192 = CALLVALUE 
    0x193: v193 = ISZERO v192
    0x194: v194(0x19c) = CONST 
    0x197: JUMPI v194(0x19c), v193

    Begin block 0x198
    prev=[0x191], succ=[]
    =================================
    0x198: v198(0x0) = CONST 
    0x19b: REVERT v198(0x0), v198(0x0)

    Begin block 0x19c
    prev=[0x191], succ=[0x8ff]
    =================================
    0x19d: v19d(0x1c8) = CONST 
    0x1a0: v1a0(0x4) = CONST 
    0x1a4: v1a4 = CALLDATALOAD v1a0(0x4)
    0x1a5: v1a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ba: v1ba = AND v1a5(0xffffffffffffffffffffffffffffffffffffffff), v1a4
    0x1bc: v1bc(0x20) = CONST 
    0x1be: v1be(0x24) = ADD v1bc(0x20), v1a0(0x4)
    0x1c4: v1c4(0x8ff) = CONST 
    0x1c7: JUMP v1c4(0x8ff)

    Begin block 0x8ff
    prev=[0x19c], succ=[0x957, 0x958]
    =================================
    0x900: v900 = CALLER 
    0x901: v901(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x916: v916 = AND v901(0xffffffffffffffffffffffffffffffffffffffff), v900
    0x917: v917(0x0) = CONST 
    0x919: v919(0x8) = CONST 
    0x91c: v91c = SLOAD v917(0x0)
    0x91e: v91e(0x100) = CONST 
    0x921: v921(0x10000000000000000) = EXP v91e(0x100), v919(0x8)
    0x923: v923 = DIV v91c, v921(0x10000000000000000)
    0x924: v924(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x939: v939 = AND v924(0xffffffffffffffffffffffffffffffffffffffff), v923
    0x93a: v93a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94f: v94f = AND v93a(0xffffffffffffffffffffffffffffffffffffffff), v939
    0x950: v950 = EQ v94f, v916
    0x951: v951 = ISZERO v950
    0x952: v952 = ISZERO v951
    0x953: v953(0x958) = CONST 
    0x956: JUMPI v953(0x958), v952

    Begin block 0x957
    prev=[0x8ff], succ=[]
    =================================
    0x957: THROW 

    Begin block 0x958
    prev=[0x8ff], succ=[0x1c8]
    =================================
    0x95a: v95a(0xb) = CONST 
    0x95c: v95c(0x0) = CONST 
    0x95e: v95e(0x100) = CONST 
    0x961: v961(0x1) = EXP v95e(0x100), v95c(0x0)
    0x963: v963 = SLOAD v95a(0xb)
    0x965: v965(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x97a: v97a(0xffffffffffffffffffffffffffffffffffffffff) = MUL v965(0xffffffffffffffffffffffffffffffffffffffff), v961(0x1)
    0x97b: v97b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v97a(0xffffffffffffffffffffffffffffffffffffffff)
    0x97c: v97c = AND v97b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v963
    0x97f: v97f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x994: v994 = AND v97f(0xffffffffffffffffffffffffffffffffffffffff), v1ba
    0x995: v995 = MUL v994, v961(0x1)
    0x996: v996 = OR v995, v97c
    0x998: SSTORE v95a(0xb), v996
    0x99b: JUMP v19d(0x1c8)

    Begin block 0x1c8
    prev=[0x958], succ=[]
    =================================
    0x1c9: STOP 

}

function withdraw(uint256)() public {
    Begin block 0x1ca
    prev=[], succ=[0x1d1, 0x1d5]
    =================================
    0x1cb: v1cb = CALLVALUE 
    0x1cc: v1cc = ISZERO v1cb
    0x1cd: v1cd(0x1d5) = CONST 
    0x1d0: JUMPI v1cd(0x1d5), v1cc

    Begin block 0x1d1
    prev=[0x1ca], succ=[]
    =================================
    0x1d1: v1d1(0x0) = CONST 
    0x1d4: REVERT v1d1(0x0), v1d1(0x0)

    Begin block 0x1d5
    prev=[0x1ca], succ=[0x1eb]
    =================================
    0x1d6: v1d6(0x1eb) = CONST 
    0x1d9: v1d9(0x4) = CONST 
    0x1dd: v1dd = CALLDATALOAD v1d9(0x4)
    0x1df: v1df(0x20) = CONST 
    0x1e1: v1e1(0x24) = ADD v1df(0x20), v1d9(0x4)
    0x1e7: v1e7(0x99c) = CONST 
    0x1ea: CALLPRIVATE v1e7(0x99c), v1dd, v1d6(0x1eb)

    Begin block 0x1eb
    prev=[0x1d5], succ=[]
    =================================
    0x1ec: STOP 

}

function setMaxEth(uint256)() public {
    Begin block 0x1ed
    prev=[], succ=[0x1f4, 0x1f8]
    =================================
    0x1ee: v1ee = CALLVALUE 
    0x1ef: v1ef = ISZERO v1ee
    0x1f0: v1f0(0x1f8) = CONST 
    0x1f3: JUMPI v1f0(0x1f8), v1ef

    Begin block 0x1f4
    prev=[0x1ed], succ=[]
    =================================
    0x1f4: v1f4(0x0) = CONST 
    0x1f7: REVERT v1f4(0x0), v1f4(0x0)

    Begin block 0x1f8
    prev=[0x1ed], succ=[0xace]
    =================================
    0x1f9: v1f9(0x20e) = CONST 
    0x1fc: v1fc(0x4) = CONST 
    0x200: v200 = CALLDATALOAD v1fc(0x4)
    0x202: v202(0x20) = CONST 
    0x204: v204(0x24) = ADD v202(0x20), v1fc(0x4)
    0x20a: v20a(0xace) = CONST 
    0x20d: JUMP v20a(0xace)

    Begin block 0xace
    prev=[0x1f8], succ=[0xb26, 0xb27]
    =================================
    0xacf: vacf = CALLER 
    0xad0: vad0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae5: vae5 = AND vad0(0xffffffffffffffffffffffffffffffffffffffff), vacf
    0xae6: vae6(0x0) = CONST 
    0xae8: vae8(0x8) = CONST 
    0xaeb: vaeb = SLOAD vae6(0x0)
    0xaed: vaed(0x100) = CONST 
    0xaf0: vaf0(0x10000000000000000) = EXP vaed(0x100), vae8(0x8)
    0xaf2: vaf2 = DIV vaeb, vaf0(0x10000000000000000)
    0xaf3: vaf3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb08: vb08 = AND vaf3(0xffffffffffffffffffffffffffffffffffffffff), vaf2
    0xb09: vb09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1e: vb1e = AND vb09(0xffffffffffffffffffffffffffffffffffffffff), vb08
    0xb1f: vb1f = EQ vb1e, vae5
    0xb20: vb20 = ISZERO vb1f
    0xb21: vb21 = ISZERO vb20
    0xb22: vb22(0xb27) = CONST 
    0xb25: JUMPI vb22(0xb27), vb21

    Begin block 0xb26
    prev=[0xace], succ=[]
    =================================
    0xb26: THROW 

    Begin block 0xb27
    prev=[0xace], succ=[0xb3a, 0xb3b]
    =================================
    0xb28: vb28(0x16345785d8a0000) = CONST 
    0xb32: vb32 = LT v200, vb28(0x16345785d8a0000)
    0xb33: vb33 = ISZERO vb32
    0xb34: vb34 = ISZERO vb33
    0xb35: vb35 = ISZERO vb34
    0xb36: vb36(0xb3b) = CONST 
    0xb39: JUMPI vb36(0xb3b), vb35

    Begin block 0xb3a
    prev=[0xb27], succ=[]
    =================================
    0xb3a: THROW 

    Begin block 0xb3b
    prev=[0xb27], succ=[0x20e]
    =================================
    0xb3d: vb3d(0x6) = CONST 
    0xb41: SSTORE vb3d(0x6), v200
    0xb44: JUMP v1f9(0x20e)

    Begin block 0x20e
    prev=[0xb3b], succ=[]
    =================================
    0x20f: STOP 

}

function gameCount()() public {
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
    prev=[0x210], succ=[0xb45]
    =================================
    0x21c: v21c(0x223) = CONST 
    0x21f: v21f(0xb45) = CONST 
    0x222: JUMP v21f(0xb45)

    Begin block 0xb45
    prev=[0x21b], succ=[0x223]
    =================================
    0xb46: vb46(0x4) = CONST 
    0xb48: vb48 = SLOAD vb46(0x4)
    0xb4a: JUMP v21c(0x223)

    Begin block 0x223
    prev=[0xb45], succ=[]
    =================================
    0x224: v224(0x40) = CONST 
    0x226: v226 = MLOAD v224(0x40)
    0x22a: MSTORE v226, vb48
    0x22b: v22b(0x20) = CONST 
    0x22d: v22d = ADD v22b(0x20), v226
    0x231: v231(0x40) = CONST 
    0x233: v233 = MLOAD v231(0x40)
    0x236: v236 = SUB v22d, v233
    0x238: RETURN v233, v236

}

function maxEth()() public {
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
    prev=[0x239], succ=[0xb4b]
    =================================
    0x245: v245(0x24c) = CONST 
    0x248: v248(0xb4b) = CONST 
    0x24b: JUMP v248(0xb4b)

    Begin block 0xb4b
    prev=[0x244], succ=[0x24c]
    =================================
    0xb4c: vb4c(0x6) = CONST 
    0xb4e: vb4e = SLOAD vb4c(0x6)
    0xb50: JUMP v245(0x24c)

    Begin block 0x24c
    prev=[0xb4b], succ=[]
    =================================
    0x24d: v24d(0x40) = CONST 
    0x24f: v24f = MLOAD v24d(0x40)
    0x253: MSTORE v24f, vb4e
    0x254: v254(0x20) = CONST 
    0x256: v256 = ADD v254(0x20), v24f
    0x25a: v25a(0x40) = CONST 
    0x25c: v25c = MLOAD v25a(0x40)
    0x25f: v25f = SUB v256, v25c
    0x261: RETURN v25c, v25f

}

function tokenContract()() public {
    Begin block 0x262
    prev=[], succ=[0x269, 0x26d]
    =================================
    0x263: v263 = CALLVALUE 
    0x264: v264 = ISZERO v263
    0x265: v265(0x26d) = CONST 
    0x268: JUMPI v265(0x26d), v264

    Begin block 0x269
    prev=[0x262], succ=[]
    =================================
    0x269: v269(0x0) = CONST 
    0x26c: REVERT v269(0x0), v269(0x0)

    Begin block 0x26d
    prev=[0x262], succ=[0xb51]
    =================================
    0x26e: v26e(0x275) = CONST 
    0x271: v271(0xb51) = CONST 
    0x274: JUMP v271(0xb51)

    Begin block 0xb51
    prev=[0x26d], succ=[0x275]
    =================================
    0xb52: vb52(0xb) = CONST 
    0xb54: vb54(0x0) = CONST 
    0xb57: vb57 = SLOAD vb52(0xb)
    0xb59: vb59(0x100) = CONST 
    0xb5c: vb5c(0x1) = EXP vb59(0x100), vb54(0x0)
    0xb5e: vb5e = DIV vb57, vb5c(0x1)
    0xb5f: vb5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb74: vb74 = AND vb5f(0xffffffffffffffffffffffffffffffffffffffff), vb5e
    0xb76: JUMP v26e(0x275)

    Begin block 0x275
    prev=[0xb51], succ=[]
    =================================
    0x276: v276(0x40) = CONST 
    0x278: v278 = MLOAD v276(0x40)
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), vb74
    0x291: v291(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a6: v2a6 = AND v291(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x2a8: MSTORE v278, v2a6
    0x2a9: v2a9(0x20) = CONST 
    0x2ab: v2ab = ADD v2a9(0x20), v278
    0x2af: v2af(0x40) = CONST 
    0x2b1: v2b1 = MLOAD v2af(0x40)
    0x2b4: v2b4 = SUB v2ab, v2b1
    0x2b6: RETURN v2b1, v2b4

}

function createTime()() public {
    Begin block 0x2b7
    prev=[], succ=[0x2be, 0x2c2]
    =================================
    0x2b8: v2b8 = CALLVALUE 
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba(0x2c2) = CONST 
    0x2bd: JUMPI v2ba(0x2c2), v2b9

    Begin block 0x2be
    prev=[0x2b7], succ=[]
    =================================
    0x2be: v2be(0x0) = CONST 
    0x2c1: REVERT v2be(0x0), v2be(0x0)

    Begin block 0x2c2
    prev=[0x2b7], succ=[0xb77]
    =================================
    0x2c3: v2c3(0x2ca) = CONST 
    0x2c6: v2c6(0xb77) = CONST 
    0x2c9: JUMP v2c6(0xb77)

    Begin block 0xb77
    prev=[0x2c2], succ=[0x2ca]
    =================================
    0xb78: vb78(0x2) = CONST 
    0xb7a: vb7a = SLOAD vb78(0x2)
    0xb7c: JUMP v2c3(0x2ca)

    Begin block 0x2ca
    prev=[0xb77], succ=[]
    =================================
    0x2cb: v2cb(0x40) = CONST 
    0x2cd: v2cd = MLOAD v2cb(0x40)
    0x2d1: MSTORE v2cd, vb7a
    0x2d2: v2d2(0x20) = CONST 
    0x2d4: v2d4 = ADD v2d2(0x20), v2cd
    0x2d8: v2d8(0x40) = CONST 
    0x2da: v2da = MLOAD v2d8(0x40)
    0x2dd: v2dd = SUB v2d4, v2da
    0x2df: RETURN v2da, v2dd

}

function setFinished()() public {
    Begin block 0x2e0
    prev=[], succ=[0x2e7, 0x2eb]
    =================================
    0x2e1: v2e1 = CALLVALUE 
    0x2e2: v2e2 = ISZERO v2e1
    0x2e3: v2e3(0x2eb) = CONST 
    0x2e6: JUMPI v2e3(0x2eb), v2e2

    Begin block 0x2e7
    prev=[0x2e0], succ=[]
    =================================
    0x2e7: v2e7(0x0) = CONST 
    0x2ea: REVERT v2e7(0x0), v2e7(0x0)

    Begin block 0x2eb
    prev=[0x2e0], succ=[0xb7d]
    =================================
    0x2ec: v2ec(0x2f3) = CONST 
    0x2ef: v2ef(0xb7d) = CONST 
    0x2f2: JUMP v2ef(0xb7d)

    Begin block 0xb7d
    prev=[0x2eb], succ=[0xbd5, 0xbd6]
    =================================
    0xb7e: vb7e = CALLER 
    0xb7f: vb7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb94: vb94 = AND vb7f(0xffffffffffffffffffffffffffffffffffffffff), vb7e
    0xb95: vb95(0x0) = CONST 
    0xb97: vb97(0x8) = CONST 
    0xb9a: vb9a = SLOAD vb95(0x0)
    0xb9c: vb9c(0x100) = CONST 
    0xb9f: vb9f(0x10000000000000000) = EXP vb9c(0x100), vb97(0x8)
    0xba1: vba1 = DIV vb9a, vb9f(0x10000000000000000)
    0xba2: vba2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb7: vbb7 = AND vba2(0xffffffffffffffffffffffffffffffffffffffff), vba1
    0xbb8: vbb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcd: vbcd = AND vbb8(0xffffffffffffffffffffffffffffffffffffffff), vbb7
    0xbce: vbce = EQ vbcd, vb94
    0xbcf: vbcf = ISZERO vbce
    0xbd0: vbd0 = ISZERO vbcf
    0xbd1: vbd1(0xbd6) = CONST 
    0xbd4: JUMPI vbd1(0xbd6), vbd0

    Begin block 0xbd5
    prev=[0xb7d], succ=[]
    =================================
    0xbd5: THROW 

    Begin block 0xbd6
    prev=[0xb7d], succ=[0x2f3]
    =================================
    0xbd7: vbd7(0x2) = CONST 
    0xbd9: vbd9(0x3) = CONST 
    0xbdd: SSTORE vbd9(0x3), vbd7(0x2)
    0xbdf: JUMP v2ec(0x2f3)

    Begin block 0x2f3
    prev=[0xbd6], succ=[]
    =================================
    0x2f4: STOP 

}

function setCut(uint256)() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fc, 0x300]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f7: v2f7 = ISZERO v2f6
    0x2f8: v2f8(0x300) = CONST 
    0x2fb: JUMPI v2f8(0x300), v2f7

    Begin block 0x2fc
    prev=[0x2f5], succ=[]
    =================================
    0x2fc: v2fc(0x0) = CONST 
    0x2ff: REVERT v2fc(0x0), v2fc(0x0)

    Begin block 0x300
    prev=[0x2f5], succ=[0xbe0]
    =================================
    0x301: v301(0x316) = CONST 
    0x304: v304(0x4) = CONST 
    0x308: v308 = CALLDATALOAD v304(0x4)
    0x30a: v30a(0x20) = CONST 
    0x30c: v30c(0x24) = ADD v30a(0x20), v304(0x4)
    0x312: v312(0xbe0) = CONST 
    0x315: JUMP v312(0xbe0)

    Begin block 0xbe0
    prev=[0x300], succ=[0xc38, 0xc39]
    =================================
    0xbe1: vbe1 = CALLER 
    0xbe2: vbe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf7: vbf7 = AND vbe2(0xffffffffffffffffffffffffffffffffffffffff), vbe1
    0xbf8: vbf8(0x0) = CONST 
    0xbfa: vbfa(0x8) = CONST 
    0xbfd: vbfd = SLOAD vbf8(0x0)
    0xbff: vbff(0x100) = CONST 
    0xc02: vc02(0x10000000000000000) = EXP vbff(0x100), vbfa(0x8)
    0xc04: vc04 = DIV vbfd, vc02(0x10000000000000000)
    0xc05: vc05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1a: vc1a = AND vc05(0xffffffffffffffffffffffffffffffffffffffff), vc04
    0xc1b: vc1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc30: vc30 = AND vc1b(0xffffffffffffffffffffffffffffffffffffffff), vc1a
    0xc31: vc31 = EQ vc30, vbf7
    0xc32: vc32 = ISZERO vc31
    0xc33: vc33 = ISZERO vc32
    0xc34: vc34(0xc39) = CONST 
    0xc37: JUMPI vc34(0xc39), vc33

    Begin block 0xc38
    prev=[0xbe0], succ=[]
    =================================
    0xc38: THROW 

    Begin block 0xc39
    prev=[0xbe0], succ=[0xc44, 0xc4a]
    =================================
    0xc3a: vc3a(0x0) = CONST 
    0xc3d: vc3d = GT v308, vc3a(0x0)
    0xc3f: vc3f = ISZERO vc3d
    0xc40: vc40(0xc4a) = CONST 
    0xc43: JUMPI vc40(0xc4a), vc3f

    Begin block 0xc44
    prev=[0xc39], succ=[0xc4a]
    =================================
    0xc45: vc45(0x14) = CONST 
    0xc48: vc48 = GT v308, vc45(0x14)
    0xc49: vc49 = ISZERO vc48
    0x4bd4: v4bd4(0xc4a) = CONST 
    0x4bf4: JUMP v4bd4(0xc4a)

    Begin block 0xc4a
    prev=[0xc39, 0xc44], succ=[0xc51, 0xc52]
    =================================
    0xc4a_0x0: vc4a_0 = PHI vc3d, vc49
    0xc4b: vc4b = ISZERO vc4a_0
    0xc4c: vc4c = ISZERO vc4b
    0xc4d: vc4d(0xc52) = CONST 
    0xc50: JUMPI vc4d(0xc52), vc4c

    Begin block 0xc51
    prev=[0xc4a], succ=[]
    =================================
    0xc51: THROW 

    Begin block 0xc52
    prev=[0xc4a], succ=[0x316]
    =================================
    0xc54: vc54(0x7) = CONST 
    0xc58: SSTORE vc54(0x7), v308
    0xc5b: JUMP v301(0x316)

    Begin block 0x316
    prev=[0xc52], succ=[]
    =================================
    0x317: STOP 

}

function ethQuantity()() public {
    Begin block 0x318
    prev=[], succ=[0x31f, 0x323]
    =================================
    0x319: v319 = CALLVALUE 
    0x31a: v31a = ISZERO v319
    0x31b: v31b(0x323) = CONST 
    0x31e: JUMPI v31b(0x323), v31a

    Begin block 0x31f
    prev=[0x318], succ=[]
    =================================
    0x31f: v31f(0x0) = CONST 
    0x322: REVERT v31f(0x0), v31f(0x0)

    Begin block 0x323
    prev=[0x318], succ=[0xc5c]
    =================================
    0x324: v324(0x32b) = CONST 
    0x327: v327(0xc5c) = CONST 
    0x32a: JUMP v327(0xc5c)

    Begin block 0xc5c
    prev=[0x323], succ=[0x32b]
    =================================
    0xc5d: vc5d(0x8) = CONST 
    0xc5f: vc5f = SLOAD vc5d(0x8)
    0xc61: JUMP v324(0x32b)

    Begin block 0x32b
    prev=[0xc5c], succ=[]
    =================================
    0x32c: v32c(0x40) = CONST 
    0x32e: v32e = MLOAD v32c(0x40)
    0x332: MSTORE v32e, vc5f
    0x333: v333(0x20) = CONST 
    0x335: v335 = ADD v333(0x20), v32e
    0x339: v339(0x40) = CONST 
    0x33b: v33b = MLOAD v339(0x40)
    0x33e: v33e = SUB v335, v33b
    0x340: RETURN v33b, v33e

}

function acceptOwnership()() public {
    Begin block 0x341
    prev=[], succ=[0x348, 0x34c]
    =================================
    0x342: v342 = CALLVALUE 
    0x343: v343 = ISZERO v342
    0x344: v344(0x34c) = CONST 
    0x347: JUMPI v344(0x34c), v343

    Begin block 0x348
    prev=[0x341], succ=[]
    =================================
    0x348: v348(0x0) = CONST 
    0x34b: REVERT v348(0x0), v348(0x0)

    Begin block 0x34c
    prev=[0x341], succ=[0xc62]
    =================================
    0x34d: v34d(0x354) = CONST 
    0x350: v350(0xc62) = CONST 
    0x353: JUMP v350(0xc62)

    Begin block 0xc62
    prev=[0x34c], succ=[0xcba, 0xcbb]
    =================================
    0xc63: vc63(0x1) = CONST 
    0xc65: vc65(0x0) = CONST 
    0xc68: vc68 = SLOAD vc63(0x1)
    0xc6a: vc6a(0x100) = CONST 
    0xc6d: vc6d(0x1) = EXP vc6a(0x100), vc65(0x0)
    0xc6f: vc6f = DIV vc68, vc6d(0x1)
    0xc70: vc70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc85: vc85 = AND vc70(0xffffffffffffffffffffffffffffffffffffffff), vc6f
    0xc86: vc86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9b: vc9b = AND vc86(0xffffffffffffffffffffffffffffffffffffffff), vc85
    0xc9c: vc9c = CALLER 
    0xc9d: vc9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb2: vcb2 = AND vc9d(0xffffffffffffffffffffffffffffffffffffffff), vc9c
    0xcb3: vcb3 = EQ vcb2, vc9b
    0xcb4: vcb4 = ISZERO vcb3
    0xcb5: vcb5 = ISZERO vcb4
    0xcb6: vcb6(0xcbb) = CONST 
    0xcb9: JUMPI vcb6(0xcbb), vcb5

    Begin block 0xcba
    prev=[0xc62], succ=[]
    =================================
    0xcba: THROW 

    Begin block 0xcbb
    prev=[0xc62], succ=[0x354]
    =================================
    0xcbc: vcbc(0x1) = CONST 
    0xcbe: vcbe(0x0) = CONST 
    0xcc1: vcc1 = SLOAD vcbc(0x1)
    0xcc3: vcc3(0x100) = CONST 
    0xcc6: vcc6(0x1) = EXP vcc3(0x100), vcbe(0x0)
    0xcc8: vcc8 = DIV vcc1, vcc6(0x1)
    0xcc9: vcc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcde: vcde = AND vcc9(0xffffffffffffffffffffffffffffffffffffffff), vcc8
    0xcdf: vcdf(0x0) = CONST 
    0xce1: vce1(0x8) = CONST 
    0xce3: vce3(0x100) = CONST 
    0xce6: vce6(0x10000000000000000) = EXP vce3(0x100), vce1(0x8)
    0xce8: vce8 = SLOAD vcdf(0x0)
    0xcea: vcea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcff: vcff(0xffffffffffffffffffffffffffffffffffffffff0000000000000000) = MUL vcea(0xffffffffffffffffffffffffffffffffffffffff), vce6(0x10000000000000000)
    0xd00: vd00(0xffffffff0000000000000000000000000000000000000000ffffffffffffffff) = NOT vcff(0xffffffffffffffffffffffffffffffffffffffff0000000000000000)
    0xd01: vd01 = AND vd00(0xffffffff0000000000000000000000000000000000000000ffffffffffffffff), vce8
    0xd04: vd04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd19: vd19 = AND vd04(0xffffffffffffffffffffffffffffffffffffffff), vcde
    0xd1a: vd1a = MUL vd19, vce6(0x10000000000000000)
    0xd1b: vd1b = OR vd1a, vd01
    0xd1d: SSTORE vcdf(0x0), vd1b
    0xd1f: JUMP v34d(0x354)

    Begin block 0x354
    prev=[0xcbb], succ=[]
    =================================
    0x355: STOP 

}

function setMinEth(uint256)() public {
    Begin block 0x356
    prev=[], succ=[0x35d, 0x361]
    =================================
    0x357: v357 = CALLVALUE 
    0x358: v358 = ISZERO v357
    0x359: v359(0x361) = CONST 
    0x35c: JUMPI v359(0x361), v358

    Begin block 0x35d
    prev=[0x356], succ=[]
    =================================
    0x35d: v35d(0x0) = CONST 
    0x360: REVERT v35d(0x0), v35d(0x0)

    Begin block 0x361
    prev=[0x356], succ=[0xd20]
    =================================
    0x362: v362(0x377) = CONST 
    0x365: v365(0x4) = CONST 
    0x369: v369 = CALLDATALOAD v365(0x4)
    0x36b: v36b(0x20) = CONST 
    0x36d: v36d(0x24) = ADD v36b(0x20), v365(0x4)
    0x373: v373(0xd20) = CONST 
    0x376: JUMP v373(0xd20)

    Begin block 0xd20
    prev=[0x361], succ=[0xd78, 0xd79]
    =================================
    0xd21: vd21 = CALLER 
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), vd21
    0xd38: vd38(0x0) = CONST 
    0xd3a: vd3a(0x8) = CONST 
    0xd3d: vd3d = SLOAD vd38(0x0)
    0xd3f: vd3f(0x100) = CONST 
    0xd42: vd42(0x10000000000000000) = EXP vd3f(0x100), vd3a(0x8)
    0xd44: vd44 = DIV vd3d, vd42(0x10000000000000000)
    0xd45: vd45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5a: vd5a = AND vd45(0xffffffffffffffffffffffffffffffffffffffff), vd44
    0xd5b: vd5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd70: vd70 = AND vd5b(0xffffffffffffffffffffffffffffffffffffffff), vd5a
    0xd71: vd71 = EQ vd70, vd37
    0xd72: vd72 = ISZERO vd71
    0xd73: vd73 = ISZERO vd72
    0xd74: vd74(0xd79) = CONST 
    0xd77: JUMPI vd74(0xd79), vd73

    Begin block 0xd78
    prev=[0xd20], succ=[]
    =================================
    0xd78: THROW 

    Begin block 0xd79
    prev=[0xd20], succ=[0xd8b, 0xd8c]
    =================================
    0xd7a: vd7a(0x2386f26fc10000) = CONST 
    0xd83: vd83 = LT v369, vd7a(0x2386f26fc10000)
    0xd84: vd84 = ISZERO vd83
    0xd85: vd85 = ISZERO vd84
    0xd86: vd86 = ISZERO vd85
    0xd87: vd87(0xd8c) = CONST 
    0xd8a: JUMPI vd87(0xd8c), vd86

    Begin block 0xd8b
    prev=[0xd79], succ=[]
    =================================
    0xd8b: THROW 

    Begin block 0xd8c
    prev=[0xd79], succ=[0x377]
    =================================
    0xd8e: vd8e(0x5) = CONST 
    0xd92: SSTORE vd8e(0x5), v369
    0xd95: JUMP v362(0x377)

    Begin block 0x377
    prev=[0xd8c], succ=[]
    =================================
    0x378: STOP 

}

function owner()() public {
    Begin block 0x379
    prev=[], succ=[0x380, 0x384]
    =================================
    0x37a: v37a = CALLVALUE 
    0x37b: v37b = ISZERO v37a
    0x37c: v37c(0x384) = CONST 
    0x37f: JUMPI v37c(0x384), v37b

    Begin block 0x380
    prev=[0x379], succ=[]
    =================================
    0x380: v380(0x0) = CONST 
    0x383: REVERT v380(0x0), v380(0x0)

    Begin block 0x384
    prev=[0x379], succ=[0xd96]
    =================================
    0x385: v385(0x38c) = CONST 
    0x388: v388(0xd96) = CONST 
    0x38b: JUMP v388(0xd96)

    Begin block 0xd96
    prev=[0x384], succ=[0x38c]
    =================================
    0xd97: vd97(0x0) = CONST 
    0xd99: vd99(0x8) = CONST 
    0xd9c: vd9c = SLOAD vd97(0x0)
    0xd9e: vd9e(0x100) = CONST 
    0xda1: vda1(0x10000000000000000) = EXP vd9e(0x100), vd99(0x8)
    0xda3: vda3 = DIV vd9c, vda1(0x10000000000000000)
    0xda4: vda4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb9: vdb9 = AND vda4(0xffffffffffffffffffffffffffffffffffffffff), vda3
    0xdbb: JUMP v385(0x38c)

    Begin block 0x38c
    prev=[0xd96], succ=[]
    =================================
    0x38d: v38d(0x40) = CONST 
    0x38f: v38f = MLOAD v38d(0x40)
    0x392: v392(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a7: v3a7 = AND v392(0xffffffffffffffffffffffffffffffffffffffff), vdb9
    0x3a8: v3a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3bd: v3bd = AND v3a8(0xffffffffffffffffffffffffffffffffffffffff), v3a7
    0x3bf: MSTORE v38f, v3bd
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v38f
    0x3c6: v3c6(0x40) = CONST 
    0x3c8: v3c8 = MLOAD v3c6(0x40)
    0x3cb: v3cb = SUB v3c2, v3c8
    0x3cd: RETURN v3c8, v3cb

}

function opponent()() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d5, 0x3d9]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d0: v3d0 = ISZERO v3cf
    0x3d1: v3d1(0x3d9) = CONST 
    0x3d4: JUMPI v3d1(0x3d9), v3d0

    Begin block 0x3d5
    prev=[0x3ce], succ=[]
    =================================
    0x3d5: v3d5(0x0) = CONST 
    0x3d8: REVERT v3d5(0x0), v3d5(0x0)

    Begin block 0x3d9
    prev=[0x3ce], succ=[0xdbc]
    =================================
    0x3da: v3da(0x3e1) = CONST 
    0x3dd: v3dd(0xdbc) = CONST 
    0x3e0: JUMP v3dd(0xdbc)

    Begin block 0xdbc
    prev=[0x3d9], succ=[0x3e1]
    =================================
    0xdbd: vdbd(0x9) = CONST 
    0xdbf: vdbf(0x0) = CONST 
    0xdc2: vdc2 = SLOAD vdbd(0x9)
    0xdc4: vdc4(0x100) = CONST 
    0xdc7: vdc7(0x1) = EXP vdc4(0x100), vdbf(0x0)
    0xdc9: vdc9 = DIV vdc2, vdc7(0x1)
    0xdca: vdca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddf: vddf = AND vdca(0xffffffffffffffffffffffffffffffffffffffff), vdc9
    0xde1: JUMP v3da(0x3e1)

    Begin block 0x3e1
    prev=[0xdbc], succ=[]
    =================================
    0x3e2: v3e2(0x40) = CONST 
    0x3e4: v3e4 = MLOAD v3e2(0x40)
    0x3e7: v3e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fc: v3fc = AND v3e7(0xffffffffffffffffffffffffffffffffffffffff), vddf
    0x3fd: v3fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x412: v412 = AND v3fd(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x414: MSTORE v3e4, v412
    0x415: v415(0x20) = CONST 
    0x417: v417 = ADD v415(0x20), v3e4
    0x41b: v41b(0x40) = CONST 
    0x41d: v41d = MLOAD v41b(0x40)
    0x420: v420 = SUB v417, v41d
    0x422: RETURN v41d, v420

}

function setRunning()() public {
    Begin block 0x423
    prev=[], succ=[0x42a, 0x42e]
    =================================
    0x424: v424 = CALLVALUE 
    0x425: v425 = ISZERO v424
    0x426: v426(0x42e) = CONST 
    0x429: JUMPI v426(0x42e), v425

    Begin block 0x42a
    prev=[0x423], succ=[]
    =================================
    0x42a: v42a(0x0) = CONST 
    0x42d: REVERT v42a(0x0), v42a(0x0)

    Begin block 0x42e
    prev=[0x423], succ=[0xde2]
    =================================
    0x42f: v42f(0x436) = CONST 
    0x432: v432(0xde2) = CONST 
    0x435: JUMP v432(0xde2)

    Begin block 0xde2
    prev=[0x42e], succ=[0xe3a, 0xe3b]
    =================================
    0xde3: vde3 = CALLER 
    0xde4: vde4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf9: vdf9 = AND vde4(0xffffffffffffffffffffffffffffffffffffffff), vde3
    0xdfa: vdfa(0x0) = CONST 
    0xdfc: vdfc(0x8) = CONST 
    0xdff: vdff = SLOAD vdfa(0x0)
    0xe01: ve01(0x100) = CONST 
    0xe04: ve04(0x10000000000000000) = EXP ve01(0x100), vdfc(0x8)
    0xe06: ve06 = DIV vdff, ve04(0x10000000000000000)
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1c: ve1c = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), ve06
    0xe1d: ve1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe32: ve32 = AND ve1d(0xffffffffffffffffffffffffffffffffffffffff), ve1c
    0xe33: ve33 = EQ ve32, vdf9
    0xe34: ve34 = ISZERO ve33
    0xe35: ve35 = ISZERO ve34
    0xe36: ve36(0xe3b) = CONST 
    0xe39: JUMPI ve36(0xe3b), ve35

    Begin block 0xe3a
    prev=[0xde2], succ=[]
    =================================
    0xe3a: THROW 

    Begin block 0xe3b
    prev=[0xde2], succ=[0x436]
    =================================
    0xe3c: ve3c(0x0) = CONST 
    0xe3e: ve3e(0x3) = CONST 
    0xe42: SSTORE ve3e(0x3), ve3c(0x0)
    0xe44: JUMP v42f(0x436)

    Begin block 0x436
    prev=[0xe3b], succ=[]
    =================================
    0x437: STOP 

}

function opponentAmount()() public {
    Begin block 0x438
    prev=[], succ=[0x43f, 0x443]
    =================================
    0x439: v439 = CALLVALUE 
    0x43a: v43a = ISZERO v439
    0x43b: v43b(0x443) = CONST 
    0x43e: JUMPI v43b(0x443), v43a

    Begin block 0x43f
    prev=[0x438], succ=[]
    =================================
    0x43f: v43f(0x0) = CONST 
    0x442: REVERT v43f(0x0), v43f(0x0)

    Begin block 0x443
    prev=[0x438], succ=[0xe45]
    =================================
    0x444: v444(0x44b) = CONST 
    0x447: v447(0xe45) = CONST 
    0x44a: JUMP v447(0xe45)

    Begin block 0xe45
    prev=[0x443], succ=[0x44b]
    =================================
    0xe46: ve46(0xa) = CONST 
    0xe48: ve48 = SLOAD ve46(0xa)
    0xe4a: JUMP v444(0x44b)

    Begin block 0x44b
    prev=[0xe45], succ=[]
    =================================
    0x44c: v44c(0x40) = CONST 
    0x44e: v44e = MLOAD v44c(0x40)
    0x452: MSTORE v44e, ve48
    0x453: v453(0x20) = CONST 
    0x455: v455 = ADD v453(0x20), v44e
    0x459: v459(0x40) = CONST 
    0x45b: v45b = MLOAD v459(0x40)
    0x45e: v45e = SUB v455, v45b
    0x460: RETURN v45b, v45e

}

function gameState()() public {
    Begin block 0x461
    prev=[], succ=[0x468, 0x46c]
    =================================
    0x462: v462 = CALLVALUE 
    0x463: v463 = ISZERO v462
    0x464: v464(0x46c) = CONST 
    0x467: JUMPI v464(0x46c), v463

    Begin block 0x468
    prev=[0x461], succ=[]
    =================================
    0x468: v468(0x0) = CONST 
    0x46b: REVERT v468(0x0), v468(0x0)

    Begin block 0x46c
    prev=[0x461], succ=[0xe4b]
    =================================
    0x46d: v46d(0x474) = CONST 
    0x470: v470(0xe4b) = CONST 
    0x473: JUMP v470(0xe4b)

    Begin block 0xe4b
    prev=[0x46c], succ=[0x474]
    =================================
    0xe4c: ve4c(0x3) = CONST 
    0xe4e: ve4e = SLOAD ve4c(0x3)
    0xe50: JUMP v46d(0x474)

    Begin block 0x474
    prev=[0xe4b], succ=[]
    =================================
    0x475: v475(0x40) = CONST 
    0x477: v477 = MLOAD v475(0x40)
    0x47b: MSTORE v477, ve4e
    0x47c: v47c(0x20) = CONST 
    0x47e: v47e = ADD v47c(0x20), v477
    0x482: v482(0x40) = CONST 
    0x484: v484 = MLOAD v482(0x40)
    0x487: v487 = SUB v47e, v484
    0x489: RETURN v484, v487

}

function cut()() public {
    Begin block 0x48a
    prev=[], succ=[0x491, 0x495]
    =================================
    0x48b: v48b = CALLVALUE 
    0x48c: v48c = ISZERO v48b
    0x48d: v48d(0x495) = CONST 
    0x490: JUMPI v48d(0x495), v48c

    Begin block 0x491
    prev=[0x48a], succ=[]
    =================================
    0x491: v491(0x0) = CONST 
    0x494: REVERT v491(0x0), v491(0x0)

    Begin block 0x495
    prev=[0x48a], succ=[0xe51]
    =================================
    0x496: v496(0x49d) = CONST 
    0x499: v499(0xe51) = CONST 
    0x49c: JUMP v499(0xe51)

    Begin block 0xe51
    prev=[0x495], succ=[0x49d]
    =================================
    0xe52: ve52(0x7) = CONST 
    0xe54: ve54 = SLOAD ve52(0x7)
    0xe56: JUMP v496(0x49d)

    Begin block 0x49d
    prev=[0xe51], succ=[]
    =================================
    0x49e: v49e(0x40) = CONST 
    0x4a0: v4a0 = MLOAD v49e(0x40)
    0x4a4: MSTORE v4a0, ve54
    0x4a5: v4a5(0x20) = CONST 
    0x4a7: v4a7 = ADD v4a5(0x20), v4a0
    0x4ab: v4ab(0x40) = CONST 
    0x4ad: v4ad = MLOAD v4ab(0x40)
    0x4b0: v4b0 = SUB v4a7, v4ad
    0x4b2: RETURN v4ad, v4b0

}

function minEth()() public {
    Begin block 0x4b3
    prev=[], succ=[0x4ba, 0x4be]
    =================================
    0x4b4: v4b4 = CALLVALUE 
    0x4b5: v4b5 = ISZERO v4b4
    0x4b6: v4b6(0x4be) = CONST 
    0x4b9: JUMPI v4b6(0x4be), v4b5

    Begin block 0x4ba
    prev=[0x4b3], succ=[]
    =================================
    0x4ba: v4ba(0x0) = CONST 
    0x4bd: REVERT v4ba(0x0), v4ba(0x0)

    Begin block 0x4be
    prev=[0x4b3], succ=[0xe57]
    =================================
    0x4bf: v4bf(0x4c6) = CONST 
    0x4c2: v4c2(0xe57) = CONST 
    0x4c5: JUMP v4c2(0xe57)

    Begin block 0xe57
    prev=[0x4be], succ=[0x4c6]
    =================================
    0xe58: ve58(0x5) = CONST 
    0xe5a: ve5a = SLOAD ve58(0x5)
    0xe5c: JUMP v4bf(0x4c6)

    Begin block 0x4c6
    prev=[0xe57], succ=[]
    =================================
    0x4c7: v4c7(0x40) = CONST 
    0x4c9: v4c9 = MLOAD v4c7(0x40)
    0x4cd: MSTORE v4c9, ve5a
    0x4ce: v4ce(0x20) = CONST 
    0x4d0: v4d0 = ADD v4ce(0x20), v4c9
    0x4d4: v4d4(0x40) = CONST 
    0x4d6: v4d6 = MLOAD v4d4(0x40)
    0x4d9: v4d9 = SUB v4d0, v4d6
    0x4db: RETURN v4d6, v4d9

}

function transferOwnership(address)() public {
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
    prev=[0x4dc], succ=[0xe5d]
    =================================
    0x4e8: v4e8(0x513) = CONST 
    0x4eb: v4eb(0x4) = CONST 
    0x4ef: v4ef = CALLDATALOAD v4eb(0x4)
    0x4f0: v4f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x505: v505 = AND v4f0(0xffffffffffffffffffffffffffffffffffffffff), v4ef
    0x507: v507(0x20) = CONST 
    0x509: v509(0x24) = ADD v507(0x20), v4eb(0x4)
    0x50f: v50f(0xe5d) = CONST 
    0x512: JUMP v50f(0xe5d)

    Begin block 0xe5d
    prev=[0x4e7], succ=[0xeb5, 0xeb6]
    =================================
    0xe5e: ve5e = CALLER 
    0xe5f: ve5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe74: ve74 = AND ve5f(0xffffffffffffffffffffffffffffffffffffffff), ve5e
    0xe75: ve75(0x0) = CONST 
    0xe77: ve77(0x8) = CONST 
    0xe7a: ve7a = SLOAD ve75(0x0)
    0xe7c: ve7c(0x100) = CONST 
    0xe7f: ve7f(0x10000000000000000) = EXP ve7c(0x100), ve77(0x8)
    0xe81: ve81 = DIV ve7a, ve7f(0x10000000000000000)
    0xe82: ve82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe97: ve97 = AND ve82(0xffffffffffffffffffffffffffffffffffffffff), ve81
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xead: vead = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), ve97
    0xeae: veae = EQ vead, ve74
    0xeaf: veaf = ISZERO veae
    0xeb0: veb0 = ISZERO veaf
    0xeb1: veb1(0xeb6) = CONST 
    0xeb4: JUMPI veb1(0xeb6), veb0

    Begin block 0xeb5
    prev=[0xe5d], succ=[]
    =================================
    0xeb5: THROW 

    Begin block 0xeb6
    prev=[0xe5d], succ=[0x513]
    =================================
    0xeb8: veb8(0x1) = CONST 
    0xeba: veba(0x0) = CONST 
    0xebc: vebc(0x100) = CONST 
    0xebf: vebf(0x1) = EXP vebc(0x100), veba(0x0)
    0xec1: vec1 = SLOAD veb8(0x1)
    0xec3: vec3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed8: ved8(0xffffffffffffffffffffffffffffffffffffffff) = MUL vec3(0xffffffffffffffffffffffffffffffffffffffff), vebf(0x1)
    0xed9: ved9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ved8(0xffffffffffffffffffffffffffffffffffffffff)
    0xeda: veda = AND ved9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vec1
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef2: vef2 = AND vedd(0xffffffffffffffffffffffffffffffffffffffff), v505
    0xef3: vef3 = MUL vef2, vebf(0x1)
    0xef4: vef4 = OR vef3, veda
    0xef6: SSTORE veb8(0x1), vef4
    0xef9: JUMP v4e8(0x513)

    Begin block 0x513
    prev=[0xeb6], succ=[]
    =================================
    0x514: STOP 

}

function 0x515(v515arg0) private {
    Begin block 0x515
    prev=[], succ=[0x52e, 0x52f]
    =================================
    0x516: v516(0x0) = CONST 
    0x519: v519(0x0) = CONST 
    0x51c: v51c(0x0) = CONST 
    0x51f: v51f(0x0) = CONST 
    0x522: v522(0x0) = CONST 
    0x524: v524(0x3) = CONST 
    0x526: v526 = SLOAD v524(0x3)
    0x527: v527 = EQ v526, v522(0x0)
    0x528: v528 = ISZERO v527
    0x529: v529 = ISZERO v528
    0x52a: v52a(0x52f) = CONST 
    0x52d: JUMPI v52a(0x52f), v529

    Begin block 0x52e
    prev=[0x515], succ=[]
    =================================
    0x52e: THROW 

    Begin block 0x52f
    prev=[0x515], succ=[0x53c, 0x543]
    =================================
    0x530: v530(0x5) = CONST 
    0x532: v532 = SLOAD v530(0x5)
    0x533: v533 = CALLVALUE 
    0x534: v534 = LT v533, v532
    0x535: v535 = ISZERO v534
    0x537: v537 = ISZERO v535
    0x538: v538(0x543) = CONST 
    0x53b: JUMPI v538(0x543), v537

    Begin block 0x53c
    prev=[0x52f], succ=[0x543]
    =================================
    0x53d: v53d(0x6) = CONST 
    0x53f: v53f = SLOAD v53d(0x6)
    0x540: v540 = CALLVALUE 
    0x541: v541 = GT v540, v53f
    0x542: v542 = ISZERO v541
    0x23d4: v23d4(0x543) = CONST 
    0x23f4: JUMP v23d4(0x543)

    Begin block 0x543
    prev=[0x52f, 0x53c], succ=[0x54a, 0x54b]
    =================================
    0x543_0x0: v543_0 = PHI v535, v542
    0x544: v544 = ISZERO v543_0
    0x545: v545 = ISZERO v544
    0x546: v546(0x54b) = CONST 
    0x549: JUMPI v546(0x54b), v545

    Begin block 0x54a
    prev=[0x543], succ=[]
    =================================
    0x54a: THROW 

    Begin block 0x54b
    prev=[0x543], succ=[0x56a]
    =================================
    0x54c: v54c = CALLVALUE 
    0x54f: v54f(0x0) = CONST 
    0x553: v553(0x0) = CONST 
    0x557: v557(0x0) = CONST 
    0x55b: v55b(0x0) = CONST 
    0x55f: v55f(0x56a) = CONST 
    0x562: v562(0x8) = CONST 
    0x564: v564 = SLOAD v562(0x8)
    0x566: v566(0xefa) = CONST 
    0x569: v569_0 = CALLPRIVATE v566(0xefa), v54c, v564, v55f(0x56a)

    Begin block 0x56a
    prev=[0x54b], succ=[0x5b2, 0x5fe]
    =================================
    0x56b: v56b(0x8) = CONST 
    0x56f: SSTORE v56b(0x8), v569_0
    0x571: v571(0x0) = CONST 
    0x573: v573(0x9) = CONST 
    0x575: v575(0x0) = CONST 
    0x578: v578 = SLOAD v573(0x9)
    0x57a: v57a(0x100) = CONST 
    0x57d: v57d(0x1) = EXP v57a(0x100), v575(0x0)
    0x57f: v57f = DIV v578, v57d(0x1)
    0x580: v580(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x595: v595 = AND v580(0xffffffffffffffffffffffffffffffffffffffff), v57f
    0x596: v596(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ab: v5ab = AND v596(0xffffffffffffffffffffffffffffffffffffffff), v595
    0x5ac: v5ac = EQ v5ab, v571(0x0)
    0x5ad: v5ad = ISZERO v5ac
    0x5ae: v5ae(0x5fe) = CONST 
    0x5b1: JUMPI v5ae(0x5fe), v5ad

    Begin block 0x5b2
    prev=[0x56a], succ=[0xc008]
    =================================
    0x5b2: v5b2 = CALLER 
    0x5b3: v5b3(0x9) = CONST 
    0x5b5: v5b5(0x0) = CONST 
    0x5b7: v5b7(0x100) = CONST 
    0x5ba: v5ba(0x1) = EXP v5b7(0x100), v5b5(0x0)
    0x5bc: v5bc = SLOAD v5b3(0x9)
    0x5be: v5be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d3: v5d3(0xffffffffffffffffffffffffffffffffffffffff) = MUL v5be(0xffffffffffffffffffffffffffffffffffffffff), v5ba(0x1)
    0x5d4: v5d4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v5d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d5: v5d5 = AND v5d4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v5bc
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5b2
    0x5ee: v5ee = MUL v5ed, v5ba(0x1)
    0x5ef: v5ef = OR v5ee, v5d5
    0x5f1: SSTORE v5b3(0x9), v5ef
    0x5f4: v5f4(0xa) = CONST 
    0x5f8: SSTORE v5f4(0xa), v54c
    0x5fa: v5fa(0xc008) = CONST 
    0x5fd: JUMP v5fa(0xc008)

    Begin block 0xc008
    prev=[0x5b2], succ=[]
    =================================
    0xc011: RETURNPRIVATE v515arg0

    Begin block 0x5fe
    prev=[0x56a], succ=[0xf24]
    =================================
    0x5ff: v5ff(0x62e) = CONST 
    0x602: v602(0x9) = CONST 
    0x604: v604(0x0) = CONST 
    0x607: v607 = SLOAD v602(0x9)
    0x609: v609(0x100) = CONST 
    0x60c: v60c(0x1) = EXP v609(0x100), v604(0x0)
    0x60e: v60e = DIV v607, v60c(0x1)
    0x60f: v60f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x624: v624 = AND v60f(0xffffffffffffffffffffffffffffffffffffffff), v60e
    0x625: v625 = CALLER 
    0x626: v626(0xa) = CONST 
    0x628: v628 = SLOAD v626(0xa)
    0x62a: v62a(0xf24) = CONST 
    0x62d: JUMP v62a(0xf24)

    Begin block 0xf24
    prev=[0x5fe], succ=[0xf34]
    =================================
    0xf25: vf25(0x0) = CONST 
    0xf28: vf28(0x0) = CONST 
    0xf2b: vf2b(0xf34) = CONST 
    0xf30: vf30(0xefa) = CONST 
    0xf33: vf33_0 = CALLPRIVATE vf30(0xefa), v54c, v628, vf2b(0xf34)

    Begin block 0xf34
    prev=[0xf24], succ=[0xf43, 0xf44]
    =================================
    0xf38: vf38(0x64) = CONST 
    0xf3b: vf3b = MUL v628, vf38(0x64)
    0xf3d: vf3d = ISZERO vf33_0
    0xf3e: vf3e = ISZERO vf3d
    0xf3f: vf3f(0xf44) = CONST 
    0xf42: JUMPI vf3f(0xf44), vf3e

    Begin block 0xf43
    prev=[0xf34], succ=[]
    =================================
    0xf43: THROW 

    Begin block 0xf44
    prev=[0xf34], succ=[0xf51]
    =================================
    0xf45: vf45 = DIV vf3b, vf33_0
    0xf48: vf48(0xf51) = CONST 
    0xf4b: vf4b(0x64) = CONST 
    0xf4d: vf4d(0x806) = CONST 
    0xf50: vf50_0 = CALLPRIVATE vf4d(0x806), vf4b(0x64), vf48(0xf51)

    Begin block 0xf51
    prev=[0xf44], succ=[0xf67, 0xf6e]
    =================================
    0xf52: vf52(0xffffffffffffffff) = CONST 
    0xf5b: vf5b = AND vf52(0xffffffffffffffff), vf50_0
    0xf60: vf60 = GT vf5b, vf45
    0xf61: vf61 = ISZERO vf60
    0xf62: vf62 = ISZERO vf61
    0xf63: vf63(0xf6e) = CONST 
    0xf66: JUMPI vf63(0xf6e), vf62

    Begin block 0xf67
    prev=[0xf51], succ=[0xf72]
    =================================
    0xf6a: vf6a(0xf72) = CONST 
    0xf6d: JUMP vf6a(0xf72)

    Begin block 0xf72
    prev=[0xf67, 0xf6e], succ=[0x62e]
    =================================
    0xf72_0x3: vf72_3 = PHI v624, v625
    0xf73: vf73(0x397ab6496bc25b0b58e8b3284547e31e0286230556b582032d57514006627e7c) = CONST 
    0xf9b: vf9b = TIMESTAMP 
    0xf9c: vf9c(0x40) = CONST 
    0xf9e: vf9e = MLOAD vf9c(0x40)
    0xfa1: vfa1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb6: vfb6 = AND vfa1(0xffffffffffffffffffffffffffffffffffffffff), v624
    0xfb7: vfb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfcc: vfcc = AND vfb7(0xffffffffffffffffffffffffffffffffffffffff), vfb6
    0xfce: MSTORE vf9e, vfcc
    0xfcf: vfcf(0x20) = CONST 
    0xfd1: vfd1 = ADD vfcf(0x20), vf9e
    0xfd4: MSTORE vfd1, v628
    0xfd5: vfd5(0x20) = CONST 
    0xfd7: vfd7 = ADD vfd5(0x20), vfd1
    0xfd9: vfd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfee: vfee = AND vfd9(0xffffffffffffffffffffffffffffffffffffffff), v625
    0xfef: vfef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1004: v1004 = AND vfef(0xffffffffffffffffffffffffffffffffffffffff), vfee
    0x1006: MSTORE vfd7, v1004
    0x1007: v1007(0x20) = CONST 
    0x1009: v1009 = ADD v1007(0x20), vfd7
    0x100c: MSTORE v1009, v54c
    0x100d: v100d(0x20) = CONST 
    0x100f: v100f = ADD v100d(0x20), v1009
    0x1012: MSTORE v100f, vf45
    0x1013: v1013(0x20) = CONST 
    0x1015: v1015 = ADD v1013(0x20), v100f
    0x1018: MSTORE v1015, vf5b
    0x1019: v1019(0x20) = CONST 
    0x101b: v101b = ADD v1019(0x20), v1015
    0x101d: v101d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1032: v1032 = AND v101d(0xffffffffffffffffffffffffffffffffffffffff), vf72_3
    0x1033: v1033(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1048: v1048 = AND v1033(0xffffffffffffffffffffffffffffffffffffffff), v1032
    0x104a: MSTORE v101b, v1048
    0x104b: v104b(0x20) = CONST 
    0x104d: v104d = ADD v104b(0x20), v101b
    0x1050: MSTORE v104d, vf9b
    0x1051: v1051(0x20) = CONST 
    0x1053: v1053 = ADD v1051(0x20), v104d
    0x105e: v105e(0x40) = CONST 
    0x1060: v1060 = MLOAD v105e(0x40)
    0x1063: v1063 = SUB v1053, v1060
    0x1065: LOG1 v1060, v1063, vf73(0x397ab6496bc25b0b58e8b3284547e31e0286230556b582032d57514006627e7c)
    0x1072: JUMP v5ff(0x62e)

    Begin block 0x62e
    prev=[0xf72], succ=[0x665, 0x6a8]
    =================================
    0x62e_0x0: v62e_0 = PHI v624, v625
    0x631: v631 = CALLER 
    0x632: v632(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x647: v647 = AND v632(0xffffffffffffffffffffffffffffffffffffffff), v631
    0x649: v649(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x65e: v65e = AND v649(0xffffffffffffffffffffffffffffffffffffffff), v62e_0
    0x65f: v65f = EQ v65e, v647
    0x660: v660 = ISZERO v65f
    0x661: v661(0x6a8) = CONST 
    0x664: JUMPI v661(0x6a8), v660

    Begin block 0x665
    prev=[0x62e], succ=[0x69f, 0x6a0]
    =================================
    0x665: v665(0x9) = CONST 
    0x667: v667(0x0) = CONST 
    0x66a: v66a = SLOAD v665(0x9)
    0x66c: v66c(0x100) = CONST 
    0x66f: v66f(0x1) = EXP v66c(0x100), v667(0x0)
    0x671: v671 = DIV v66a, v66f(0x1)
    0x672: v672(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x687: v687 = AND v672(0xffffffffffffffffffffffffffffffffffffffff), v671
    0x68a: v68a(0xa) = CONST 
    0x68c: v68c = SLOAD v68a(0xa)
    0x68f: v68f(0x64) = CONST 
    0x691: v691(0x7) = CONST 
    0x693: v693 = SLOAD v691(0x7)
    0x694: v694(0xa) = CONST 
    0x696: v696 = SLOAD v694(0xa)
    0x697: v697 = MUL v696, v693
    0x699: v699(0x0) = ISZERO v68f(0x64)
    0x69a: v69a(0x1) = ISZERO v699(0x0)
    0x69b: v69b(0x6a0) = CONST 
    0x69e: JUMPI v69b(0x6a0), v69a(0x1)

    Begin block 0x69f
    prev=[0x665], succ=[]
    =================================
    0x69f: THROW 

    Begin block 0x6a0
    prev=[0x665], succ=[0x6c2]
    =================================
    0x6a1: v6a1 = DIV v697, v68f(0x64)
    0x6a4: v6a4(0x6c2) = CONST 
    0x6a7: JUMP v6a4(0x6c2)

    Begin block 0x6c2
    prev=[0x6a0, 0x6be], succ=[0x6d5, 0x6d6]
    =================================
    0x6c2_0x2: v6c2_2 = PHI v54c, v68c
    0x6c3: v6c3(0x2540be400) = CONST 
    0x6c9: v6c9(0x2710) = CONST 
    0x6cd: v6cd = MUL v6c2_2, v6c9(0x2710)
    0x6cf: v6cf(0x0) = ISZERO v6c3(0x2540be400)
    0x6d0: v6d0(0x1) = ISZERO v6cf(0x0)
    0x6d1: v6d1(0x6d6) = CONST 
    0x6d4: JUMPI v6d1(0x6d6), v6d0(0x1)

    Begin block 0x6d5
    prev=[0x6c2], succ=[]
    =================================
    0x6d5: THROW 

    Begin block 0x6d6
    prev=[0x6c2], succ=[0x799, 0x79d]
    =================================
    0x6d6_0x5: v6d6_5 = PHI v687, v6a9
    0x6d7: v6d7 = DIV v6cd, v6c3(0x2540be400)
    0x6da: v6da(0xb) = CONST 
    0x6dc: v6dc(0x0) = CONST 
    0x6df: v6df = SLOAD v6da(0xb)
    0x6e1: v6e1(0x100) = CONST 
    0x6e4: v6e4(0x1) = EXP v6e1(0x100), v6dc(0x0)
    0x6e6: v6e6 = DIV v6df, v6e4(0x1)
    0x6e7: v6e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fc: v6fc = AND v6e7(0xffffffffffffffffffffffffffffffffffffffff), v6e6
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x712: v712 = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6fc
    0x713: v713(0x40c10f19) = CONST 
    0x71a: v71a(0x40) = CONST 
    0x71c: v71c = MLOAD v71a(0x40)
    0x71e: v71e(0xffffffff) = CONST 
    0x723: v723(0x40c10f19) = AND v71e(0xffffffff), v713(0x40c10f19)
    0x724: v724(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x742: v742(0x40c10f1900000000000000000000000000000000000000000000000000000000) = MUL v724(0x100000000000000000000000000000000000000000000000000000000), v723(0x40c10f19)
    0x744: MSTORE v71c, v742(0x40c10f1900000000000000000000000000000000000000000000000000000000)
    0x745: v745(0x4) = CONST 
    0x747: v747 = ADD v745(0x4), v71c
    0x74a: v74a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75f: v75f = AND v74a(0xffffffffffffffffffffffffffffffffffffffff), v6d6_5
    0x760: v760(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x775: v775 = AND v760(0xffffffffffffffffffffffffffffffffffffffff), v75f
    0x777: MSTORE v747, v775
    0x778: v778(0x20) = CONST 
    0x77a: v77a = ADD v778(0x20), v747
    0x77d: MSTORE v77a, v6d7
    0x77e: v77e(0x20) = CONST 
    0x780: v780 = ADD v77e(0x20), v77a
    0x785: v785(0x0) = CONST 
    0x787: v787(0x40) = CONST 
    0x789: v789 = MLOAD v787(0x40)
    0x78c: v78c = SUB v780, v789
    0x78e: v78e(0x0) = CONST 
    0x792: v792 = EXTCODESIZE v712
    0x793: v793 = ISZERO v792
    0x794: v794 = ISZERO v793
    0x795: v795(0x79d) = CONST 
    0x798: JUMPI v795(0x79d), v794

    Begin block 0x799
    prev=[0x6d6], succ=[]
    =================================
    0x799: v799(0x0) = CONST 
    0x79c: REVERT v799(0x0), v799(0x0)

    Begin block 0x79d
    prev=[0x6d6], succ=[0x7aa, 0x7ae]
    =================================
    0x79e: v79e(0x2c6) = CONST 
    0x7a1: v7a1 = GAS 
    0x7a2: v7a2 = SUB v7a1, v79e(0x2c6)
    0x7a3: v7a3 = CALL v7a2, v712, v78e(0x0), v789, v78c, v789, v785(0x0)
    0x7a4: v7a4 = ISZERO v7a3
    0x7a5: v7a5 = ISZERO v7a4
    0x7a6: v7a6(0x7ae) = CONST 
    0x7a9: JUMPI v7a6(0x7ae), v7a5

    Begin block 0x7aa
    prev=[0x79d], succ=[]
    =================================
    0x7aa: v7aa(0x0) = CONST 
    0x7ad: REVERT v7aa(0x0), v7aa(0x0)

    Begin block 0x7ae
    prev=[0x79d], succ=[0x7be]
    =================================
    0x7b2: v7b2(0x7be) = CONST 
    0x7b5: v7b5(0x4) = CONST 
    0x7b7: v7b7 = SLOAD v7b5(0x4)
    0x7b8: v7b8(0x1) = CONST 
    0x7ba: v7ba(0xefa) = CONST 
    0x7bd: v7bd_0 = CALLPRIVATE v7ba(0xefa), v7b8(0x1), v7b7, v7b2(0x7be)

    Begin block 0x7be
    prev=[0x7ae], succ=[0x7d0]
    =================================
    0x7bf: v7bf(0x4) = CONST 
    0x7c3: SSTORE v7bf(0x4), v7bd_0
    0x7c5: v7c5(0x7d0) = CONST 
    0x7c8: v7c8(0xa) = CONST 
    0x7ca: v7ca = SLOAD v7c8(0xa)
    0x7cc: v7cc(0xefa) = CONST 
    0x7cf: v7cf_0 = CALLPRIVATE v7cc(0xefa), v54c, v7ca, v7c5(0x7d0)

    Begin block 0x7d0
    prev=[0x7be], succ=[0x1073]
    =================================
    0x7d3: v7d3(0x7dc) = CONST 
    0x7d8: v7d8(0x1073) = CONST 
    0x7db: JUMP v7d8(0x1073)

    Begin block 0x1073
    prev=[0x7d0], succ=[0x1080, 0x1081]
    =================================
    0x1073_0x0: v1073_0 = PHI v6a1, v6bf
    0x1074: v1074(0x0) = CONST 
    0x1078: v1078 = GT v1073_0, v7cf_0
    0x1079: v1079 = ISZERO v1078
    0x107a: v107a = ISZERO v1079
    0x107b: v107b = ISZERO v107a
    0x107c: v107c(0x1081) = CONST 
    0x107f: JUMPI v107c(0x1081), v107b

    Begin block 0x1080
    prev=[0x1073], succ=[]
    =================================
    0x1080: THROW 

    Begin block 0x1081
    prev=[0x1073], succ=[0x7dc]
    =================================
    0x1081_0x1: v1081_1 = PHI v6a1, v6bf
    0x1084: v1084 = SUB v7cf_0, v1081_1
    0x108b: JUMP v7d3(0x7dc)

    Begin block 0x7dc
    prev=[0x1081], succ=[0x108c]
    =================================
    0x7df: v7df(0x7e8) = CONST 
    0x7e4: v7e4(0x108c) = CONST 
    0x7e7: JUMP v7e4(0x108c)

    Begin block 0x108c
    prev=[0x7dc], succ=[0x10b0, 0x10b4]
    =================================
    0x108d: v108d(0x0) = CONST 
    0x1090: v1090 = ADDRESS 
    0x1091: v1091(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a6: v10a6 = AND v1091(0xffffffffffffffffffffffffffffffffffffffff), v1090
    0x10a7: v10a7 = BALANCE v10a6
    0x10a8: v10a8 = LT v10a7, v1084
    0x10a9: v10a9 = ISZERO v10a8
    0x10aa: v10aa = ISZERO v10a9
    0x10ab: v10ab = ISZERO v10aa
    0x10ac: v10ac(0x10b4) = CONST 
    0x10af: JUMPI v10ac(0x10b4), v10ab

    Begin block 0x10b0
    prev=[0x108c], succ=[]
    =================================
    0x10b0: v10b0(0x0) = CONST 
    0x10b3: REVERT v10b0(0x0), v10b0(0x0)

    Begin block 0x10b4
    prev=[0x108c], succ=[0x10f0, 0x10f4]
    =================================
    0x10b4_0x2: v10b4_2 = PHI v624, v625
    0x10b6: v10b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cb: v10cb = AND v10b6(0xffffffffffffffffffffffffffffffffffffffff), v10b4_2
    0x10cc: v10cc(0x8fc) = CONST 
    0x10d2: v10d2 = ISZERO v1084
    0x10d3: v10d3 = MUL v10d2, v10cc(0x8fc)
    0x10d5: v10d5(0x40) = CONST 
    0x10d7: v10d7 = MLOAD v10d5(0x40)
    0x10d8: v10d8(0x0) = CONST 
    0x10da: v10da(0x40) = CONST 
    0x10dc: v10dc = MLOAD v10da(0x40)
    0x10df: v10df = SUB v10d7, v10dc
    0x10e4: v10e4 = CALL v10d3, v10cb, v1084, v10dc, v10df, v10dc, v10d8(0x0)
    0x10ea: v10ea = ISZERO v10e4
    0x10eb: v10eb = ISZERO v10ea
    0x10ec: v10ec(0x10f4) = CONST 
    0x10ef: JUMPI v10ec(0x10f4), v10eb

    Begin block 0x10f0
    prev=[0x10b4], succ=[]
    =================================
    0x10f0: v10f0(0x0) = CONST 
    0x10f3: REVERT v10f0(0x0), v10f0(0x0)

    Begin block 0x10f4
    prev=[0x10b4], succ=[0x7e8]
    =================================
    0x10f4_0x2: v10f4_2 = PHI v624, v625
    0x10f6: v10f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110b: v110b = AND v10f6(0xffffffffffffffffffffffffffffffffffffffff), v10f4_2
    0x110c: v110c = ADDRESS 
    0x110d: v110d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1122: v1122 = AND v110d(0xffffffffffffffffffffffffffffffffffffffff), v110c
    0x1123: v1123(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1145: v1145(0x40) = CONST 
    0x1147: v1147 = MLOAD v1145(0x40)
    0x114b: MSTORE v1147, v1084
    0x114c: v114c(0x20) = CONST 
    0x114e: v114e = ADD v114c(0x20), v1147
    0x1152: v1152(0x40) = CONST 
    0x1154: v1154 = MLOAD v1152(0x40)
    0x1157: v1157 = SUB v114e, v1154
    0x1159: LOG3 v1154, v1157, v1123(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1122, v110b
    0x115a: v115a(0x1) = CONST 
    0x1162: JUMP v7df(0x7e8)

    Begin block 0x7e8
    prev=[0x10f4], succ=[0x7ef, 0x7f3]
    =================================
    0x7e9: v7e9 = ISZERO v115a(0x1)
    0x7ea: v7ea = ISZERO v7e9
    0x7eb: v7eb(0x7f3) = CONST 
    0x7ee: JUMPI v7eb(0x7f3), v7ea

    Begin block 0x7ef
    prev=[0x7e8], succ=[]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: REVERT v7ef(0x0), v7ef(0x0)

    Begin block 0x7f3
    prev=[0x7e8], succ=[0x1163]
    =================================
    0x7f4: v7f4(0x7fb) = CONST 
    0x7f7: v7f7(0x1163) = CONST 
    0x7fa: JUMP v7f7(0x1163)

    Begin block 0x1163
    prev=[0x7f3], succ=[0x7fb]
    =================================
    0x1164: v1164(0x0) = CONST 
    0x1166: v1166(0x9) = CONST 
    0x1168: v1168(0x0) = CONST 
    0x116a: v116a(0x100) = CONST 
    0x116d: v116d(0x1) = EXP v116a(0x100), v1168(0x0)
    0x116f: v116f = SLOAD v1166(0x9)
    0x1171: v1171(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1186: v1186(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1171(0xffffffffffffffffffffffffffffffffffffffff), v116d(0x1)
    0x1187: v1187(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1186(0xffffffffffffffffffffffffffffffffffffffff)
    0x1188: v1188 = AND v1187(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v116f
    0x118b: v118b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a0: v11a0(0x0) = AND v118b(0xffffffffffffffffffffffffffffffffffffffff), v1164(0x0)
    0x11a1: v11a1(0x0) = MUL v11a0(0x0), v116d(0x1)
    0x11a2: v11a2 = OR v11a1(0x0), v1188
    0x11a4: SSTORE v1166(0x9), v11a2
    0x11a6: v11a6(0x0) = CONST 
    0x11a8: v11a8(0xa) = CONST 
    0x11ac: SSTORE v11a8(0xa), v11a6(0x0)
    0x11ae: JUMP v7f4(0x7fb)

    Begin block 0x7fb
    prev=[0x1163], succ=[0xc031]
    =================================
    0x37d4: v37d4(0xc031) = CONST 
    0x37f4: JUMP v37d4(0xc031)

    Begin block 0xc031
    prev=[0x7fb], succ=[]
    =================================
    0xc03a: RETURNPRIVATE v515arg0

    Begin block 0x6a8
    prev=[0x62e], succ=[0x6bd, 0x6be]
    =================================
    0x6a9: v6a9 = CALLER 
    0x6af: v6af(0x64) = CONST 
    0x6b1: v6b1(0x7) = CONST 
    0x6b3: v6b3 = SLOAD v6b1(0x7)
    0x6b5: v6b5 = MUL v54c, v6b3
    0x6b7: v6b7(0x0) = ISZERO v6af(0x64)
    0x6b8: v6b8(0x1) = ISZERO v6b7(0x0)
    0x6b9: v6b9(0x6be) = CONST 
    0x6bc: JUMPI v6b9(0x6be), v6b8(0x1)

    Begin block 0x6bd
    prev=[0x6a8], succ=[]
    =================================
    0x6bd: THROW 

    Begin block 0x6be
    prev=[0x6a8], succ=[0x6c2]
    =================================
    0x6bf: v6bf = DIV v6b5, v6af(0x64)
    0x2dd4: v2dd4(0x6c2) = CONST 
    0x2df4: JUMP v2dd4(0x6c2)

    Begin block 0xf6e
    prev=[0xf51], succ=[0xf72]
    =================================
    0x5fd4: v5fd4(0xf72) = CONST 
    0x5ff4: JUMP v5fd4(0xf72)

}

function 0x806(v806arg0, v806arg1) private {
    Begin block 0x806
    prev=[], succ=[0x8f6, 0x8f7]
    =================================
    0x807: v807(0x0) = CONST 
    0x809: v809 = NUMBER 
    0x80a: v80a = BLOCKHASH v809
    0x80b: v80b(0x0) = CONST 
    0x80f: v80f = SLOAD v80b(0x0)
    0x811: v811(0x100) = CONST 
    0x814: v814(0x1) = EXP v811(0x100), v80b(0x0)
    0x816: v816 = DIV v80f, v814(0x1)
    0x817: v817(0xffffffffffffffff) = CONST 
    0x820: v820 = AND v817(0xffffffffffffffff), v816
    0x821: v821(0x40) = CONST 
    0x823: v823 = MLOAD v821(0x40)
    0x826: v826(0x0) = CONST 
    0x828: v828(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v826(0x0)
    0x829: v829 = AND v828(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v80a
    0x82a: v82a(0x0) = CONST 
    0x82c: v82c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v82a(0x0)
    0x82d: v82d = AND v82c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v829
    0x82f: MSTORE v823, v82d
    0x830: v830(0x20) = CONST 
    0x832: v832 = ADD v830(0x20), v823
    0x834: v834(0xffffffffffffffff) = CONST 
    0x83d: v83d = AND v834(0xffffffffffffffff), v820
    0x83e: v83e(0xffffffffffffffff) = CONST 
    0x847: v847 = AND v83e(0xffffffffffffffff), v83d
    0x848: v848(0x1000000000000000000000000000000000000000000000000) = CONST 
    0x862: v862 = MUL v848(0x1000000000000000000000000000000000000000000000000), v847
    0x864: MSTORE v832, v862
    0x865: v865(0x8) = CONST 
    0x867: v867 = ADD v865(0x8), v832
    0x86c: v86c(0x40) = CONST 
    0x86e: v86e = MLOAD v86c(0x40)
    0x871: v871 = SUB v867, v86e
    0x873: v873 = SHA3 v86e, v871
    0x874: v874 = TIMESTAMP 
    0x875: v875(0x40) = CONST 
    0x877: v877 = MLOAD v875(0x40)
    0x87a: v87a(0x0) = CONST 
    0x87c: v87c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v87a(0x0)
    0x87d: v87d = AND v87c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v873
    0x87e: v87e(0x0) = CONST 
    0x880: v880(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v87e(0x0)
    0x881: v881 = AND v880(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v87d
    0x883: MSTORE v877, v881
    0x884: v884(0x20) = CONST 
    0x886: v886 = ADD v884(0x20), v877
    0x889: MSTORE v886, v874
    0x88a: v88a(0x20) = CONST 
    0x88c: v88c = ADD v88a(0x20), v886
    0x891: v891(0x40) = CONST 
    0x893: v893 = MLOAD v891(0x40)
    0x896: v896 = SUB v88c, v893
    0x898: v898 = SHA3 v893, v896
    0x899: v899(0x1) = CONST 
    0x89c: v89c = DIV v898, v899(0x1)
    0x89d: v89d(0x0) = CONST 
    0x8a0: v8a0(0x100) = CONST 
    0x8a3: v8a3(0x1) = EXP v8a0(0x100), v89d(0x0)
    0x8a5: v8a5 = SLOAD v89d(0x0)
    0x8a7: v8a7(0xffffffffffffffff) = CONST 
    0x8b0: v8b0(0xffffffffffffffff) = MUL v8a7(0xffffffffffffffff), v8a3(0x1)
    0x8b1: v8b1(0xffffffffffffffffffffffffffffffffffffffffffffffff0000000000000000) = NOT v8b0(0xffffffffffffffff)
    0x8b2: v8b2 = AND v8b1(0xffffffffffffffffffffffffffffffffffffffffffffffff0000000000000000), v8a5
    0x8b5: v8b5(0xffffffffffffffff) = CONST 
    0x8be: v8be = AND v8b5(0xffffffffffffffff), v89c
    0x8bf: v8bf = MUL v8be, v8a3(0x1)
    0x8c0: v8c0 = OR v8bf, v8b2
    0x8c2: SSTORE v89d(0x0), v8c0
    0x8c5: v8c5(0xffffffffffffffff) = CONST 
    0x8ce: v8ce = AND v8c5(0xffffffffffffffff), v806arg0
    0x8cf: v8cf(0x0) = CONST 
    0x8d3: v8d3 = SLOAD v8cf(0x0)
    0x8d5: v8d5(0x100) = CONST 
    0x8d8: v8d8(0x1) = EXP v8d5(0x100), v8cf(0x0)
    0x8da: v8da = DIV v8d3, v8d8(0x1)
    0x8db: v8db(0xffffffffffffffff) = CONST 
    0x8e4: v8e4 = AND v8db(0xffffffffffffffff), v8da
    0x8e5: v8e5(0xffffffffffffffff) = CONST 
    0x8ee: v8ee = AND v8e5(0xffffffffffffffff), v8e4
    0x8f0: v8f0 = ISZERO v8ce
    0x8f1: v8f1 = ISZERO v8f0
    0x8f2: v8f2(0x8f7) = CONST 
    0x8f5: JUMPI v8f2(0x8f7), v8f1

    Begin block 0x8f6
    prev=[0x806], succ=[]
    =================================
    0x8f6: THROW 

    Begin block 0x8f7
    prev=[0x806], succ=[]
    =================================
    0x8f8: v8f8 = MOD v8ee, v8ce
    0x8fe: RETURNPRIVATE v806arg1, v8f8

}

function 0x99c(v99carg0, v99carg1) private {
    Begin block 0x99c
    prev=[], succ=[0x9f6, 0x9f7]
    =================================
    0x99d: v99d(0x0) = CONST 
    0x99f: v99f = CALLER 
    0x9a0: v9a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b5: v9b5 = AND v9a0(0xffffffffffffffffffffffffffffffffffffffff), v99f
    0x9b6: v9b6(0x0) = CONST 
    0x9b8: v9b8(0x8) = CONST 
    0x9bb: v9bb = SLOAD v9b6(0x0)
    0x9bd: v9bd(0x100) = CONST 
    0x9c0: v9c0(0x10000000000000000) = EXP v9bd(0x100), v9b8(0x8)
    0x9c2: v9c2 = DIV v9bb, v9c0(0x10000000000000000)
    0x9c3: v9c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d8: v9d8 = AND v9c3(0xffffffffffffffffffffffffffffffffffffffff), v9c2
    0x9d9: v9d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ee: v9ee = AND v9d9(0xffffffffffffffffffffffffffffffffffffffff), v9d8
    0x9ef: v9ef = EQ v9ee, v9b5
    0x9f0: v9f0 = ISZERO v9ef
    0x9f1: v9f1 = ISZERO v9f0
    0x9f2: v9f2(0x9f7) = CONST 
    0x9f5: JUMPI v9f2(0x9f7), v9f1

    Begin block 0x9f6
    prev=[0x99c], succ=[]
    =================================
    0x9f6: THROW 

    Begin block 0x9f7
    prev=[0x99c], succ=[0xa3e, 0xa60]
    =================================
    0x9f8: v9f8(0x0) = CONST 
    0x9fc: v9fc(0x0) = CONST 
    0x9fe: v9fe(0x9) = CONST 
    0xa00: va00(0x0) = CONST 
    0xa03: va03 = SLOAD v9fe(0x9)
    0xa05: va05(0x100) = CONST 
    0xa08: va08(0x1) = EXP va05(0x100), va00(0x0)
    0xa0a: va0a = DIV va03, va08(0x1)
    0xa0b: va0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa20: va20 = AND va0b(0xffffffffffffffffffffffffffffffffffffffff), va0a
    0xa21: va21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa36: va36 = AND va21(0xffffffffffffffffffffffffffffffffffffffff), va20
    0xa37: va37 = EQ va36, v9fc(0x0)
    0xa38: va38 = ISZERO va37
    0xa39: va39 = ISZERO va38
    0xa3a: va3a(0xa60) = CONST 
    0xa3d: JUMPI va3a(0xa60), va39

    Begin block 0xa3e
    prev=[0x9f7], succ=[0xa7b]
    =================================
    0xa3e: va3e(0xa) = CONST 
    0xa40: va40 = SLOAD va3e(0xa)
    0xa41: va41 = ADDRESS 
    0xa42: va42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa57: va57 = AND va42(0xffffffffffffffffffffffffffffffffffffffff), va41
    0xa58: va58 = BALANCE va57
    0xa59: va59 = SUB va58, va40
    0xa5c: va5c(0xa7b) = CONST 
    0xa5f: JUMP va5c(0xa7b)

    Begin block 0xa7b
    prev=[0xa3e, 0xa60], succ=[0xa86, 0xa8a]
    =================================
    0xa7b_0x0: va7b_0 = PHI va59, va78
    0xa7e: va7e = LT va7b_0, v99carg0
    0xa7f: va7f = ISZERO va7e
    0xa80: va80 = ISZERO va7f
    0xa81: va81 = ISZERO va80
    0xa82: va82(0xa8a) = CONST 
    0xa85: JUMPI va82(0xa8a), va81

    Begin block 0xa86
    prev=[0xa7b], succ=[]
    =================================
    0xa86: va86(0x0) = CONST 
    0xa89: REVERT va86(0x0), va86(0x0)

    Begin block 0xa8a
    prev=[0xa7b], succ=[0xac6, 0xaca]
    =================================
    0xa8b: va8b = CALLER 
    0xa8c: va8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa1: vaa1 = AND va8c(0xffffffffffffffffffffffffffffffffffffffff), va8b
    0xaa2: vaa2(0x8fc) = CONST 
    0xaa8: vaa8 = ISZERO v99carg0
    0xaa9: vaa9 = MUL vaa8, vaa2(0x8fc)
    0xaab: vaab(0x40) = CONST 
    0xaad: vaad = MLOAD vaab(0x40)
    0xaae: vaae(0x0) = CONST 
    0xab0: vab0(0x40) = CONST 
    0xab2: vab2 = MLOAD vab0(0x40)
    0xab5: vab5 = SUB vaad, vab2
    0xaba: vaba = CALL vaa9, vaa1, v99carg0, vab2, vab5, vab2, vaae(0x0)
    0xac0: vac0 = ISZERO vaba
    0xac1: vac1 = ISZERO vac0
    0xac2: vac2(0xaca) = CONST 
    0xac5: JUMPI vac2(0xaca), vac1

    Begin block 0xac6
    prev=[0xa8a], succ=[]
    =================================
    0xac6: vac6(0x0) = CONST 
    0xac9: REVERT vac6(0x0), vac6(0x0)

    Begin block 0xaca
    prev=[0xa8a], succ=[]
    =================================
    0xacd: RETURNPRIVATE v99carg1

    Begin block 0xa60
    prev=[0x9f7], succ=[0xa7b]
    =================================
    0xa61: va61 = ADDRESS 
    0xa62: va62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa77: va77 = AND va62(0xffffffffffffffffffffffffffffffffffffffff), va61
    0xa78: va78 = BALANCE va77
    0x41d4: v41d4(0xa7b) = CONST 
    0x41f4: JUMP v41d4(0xa7b)

}

function 0xefa(vefaarg0, vefaarg1, vefaarg2) private {
    Begin block 0xefa
    prev=[], succ=[0xf0d, 0xf12]
    =================================
    0xefb: vefb(0x0) = CONST 
    0xf00: vf00 = ADD vefaarg1, vefaarg0
    0xf05: vf05 = LT vf00, vefaarg1
    0xf06: vf06 = ISZERO vf05
    0xf08: vf08 = ISZERO vf06
    0xf09: vf09(0xf12) = CONST 
    0xf0c: JUMPI vf09(0xf12), vf08

    Begin block 0xf0d
    prev=[0xefa], succ=[0xf12]
    =================================
    0xf10: vf10 = LT vf00, vefaarg0
    0xf11: vf11 = ISZERO vf10
    0x55d4: v55d4(0xf12) = CONST 
    0x55f4: JUMP v55d4(0xf12)

    Begin block 0xf12
    prev=[0xefa, 0xf0d], succ=[0xf19, 0xf1a]
    =================================
    0xf12_0x0: vf12_0 = PHI vf06, vf11
    0xf13: vf13 = ISZERO vf12_0
    0xf14: vf14 = ISZERO vf13
    0xf15: vf15(0xf1a) = CONST 
    0xf18: JUMPI vf15(0xf1a), vf14

    Begin block 0xf19
    prev=[0xf12], succ=[]
    =================================
    0xf19: THROW 

    Begin block 0xf1a
    prev=[0xf12], succ=[]
    =================================
    0xf23: RETURNPRIVATE vefaarg2, vf00

}

