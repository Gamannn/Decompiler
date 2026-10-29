// ---- Gigahorse recovered facts ----
// Contract: b05_contract_177
// Public functions (19):
//   balances(uint256)  [0x4903b0d1]
//   changeJackpot(address)  [0xd1d16834]
//   changeRoundTime(uint256)  [0x626a99a8]
//   changeStartTime(uint256)  [0x8aa5b2c3]
//   changeWallet(address)  [0x98b9a2dc]
//   claimOwnership()  [0x4e71e0c8]
//   fallback()  [0x00000000]
//   getCurrentRound()  [0xa32bf597]
//   getGain(uint256)  [0x2dcd4e41]
//   getRoundBalance(uint256)  [0x3ff7d365]
//   getRoundByTime(uint256)  [0x776e831b]
//   getWinner(uint256)  [0x4129b2c9]
//   jackpot()  [0x6b31ee01]
//   owner()  [0x8da5cb5b]
//   pendingOwner()  [0xe30c3978]
//   setBet(address)  [0xc07904ac]
//   transferOwnership(address)  [0xf2fde38b]
//   wallet()  [0x521eb273]
//   winners(uint256)  [0xa2fb1175]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
// Access-guarded functions (6):
//   changeJackpot(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeRoundTime(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeStartTime(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeWallet(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   claimOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1672e]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xa92e: va92e(0x1672e) = CONST 
    0xa94e: JUMPI va92e(0x1672e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3b, 0xb2]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x31: v31(0x8aa5b2c3) = CONST 
    0x36: v36 = GT v31(0x8aa5b2c3), v2f
    0x37: v37(0xb2) = CONST 
    0x3a: JUMPI v37(0xb2), v36

    Begin block 0x3b
    prev=[0xd], succ=[0x46, 0x81]
    =================================
    0x3c: v3c(0xa32bf597) = CONST 
    0x41: v41 = GT v3c(0xa32bf597), v2f
    0x42: v42(0x81) = CONST 
    0x45: JUMPI v42(0x81), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x1f32e]
    =================================
    0x47: v47(0xa32bf597) = CONST 
    0x4c: v4c = EQ v47(0xa32bf597), v2f
    0xb32e: vb32e(0x1f32e) = CONST 
    0xb34e: JUMPI vb32e(0x1f32e), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x1fd2e]
    =================================
    0x52: v52(0xc07904ac) = CONST 
    0x57: v57 = EQ v52(0xc07904ac), v2f
    0xbd2e: vbd2e(0x1fd2e) = CONST 
    0xbd4e: JUMPI vbd2e(0x1fd2e), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x2072e]
    =================================
    0x5d: v5d(0xd1d16834) = CONST 
    0x62: v62 = EQ v5d(0xd1d16834), v2f
    0xc72e: vc72e(0x2072e) = CONST 
    0xc74e: JUMPI vc72e(0x2072e), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x2112e]
    =================================
    0x68: v68(0xe30c3978) = CONST 
    0x6d: v6d = EQ v68(0xe30c3978), v2f
    0xd12e: vd12e(0x2112e) = CONST 
    0xd14e: JUMPI vd12e(0x2112e), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x21b2e]
    =================================
    0x73: v73(0xf2fde38b) = CONST 
    0x78: v78 = EQ v73(0xf2fde38b), v2f
    0xdb2e: vdb2e(0x21b2e) = CONST 
    0xdb4e: JUMPI vdb2e(0x21b2e), v78

    Begin block 0x7d
    prev=[0x72], succ=[]
    =================================
    0x7d: v7d(0x126) = CONST 
    0x80: JUMP v7d(0x126)

    Begin block 0x21b2e
    prev=[0x72], succ=[]
    =================================
    0x21b4e: v21b4e(0x3b9) = CONST 
    0x21b6e: CALLPRIVATE v21b4e(0x3b9)

    Begin block 0x2112e
    prev=[0x67], succ=[]
    =================================
    0x2114e: v2114e(0x3a4) = CONST 
    0x2116e: CALLPRIVATE v2114e(0x3a4)

    Begin block 0x2072e
    prev=[0x5c], succ=[]
    =================================
    0x2074e: v2074e(0x371) = CONST 
    0x2076e: CALLPRIVATE v2074e(0x371)

    Begin block 0x1fd2e
    prev=[0x51], succ=[]
    =================================
    0x1fd4e: v1fd4e(0x34b) = CONST 
    0x1fd6e: CALLPRIVATE v1fd4e(0x34b)

    Begin block 0x1f32e
    prev=[0x46], succ=[]
    =================================
    0x1f34e: v1f34e(0x336) = CONST 
    0x1f36e: CALLPRIVATE v1f34e(0x336)

    Begin block 0x81
    prev=[0x3b], succ=[0x8d, 0x1cb2e]
    =================================
    0x83: v83(0x8aa5b2c3) = CONST 
    0x88: v88 = EQ v83(0x8aa5b2c3), v2f
    0xe52e: ve52e(0x1cb2e) = CONST 
    0xe54e: JUMPI ve52e(0x1cb2e), v88

    Begin block 0x8d
    prev=[0x81], succ=[0x98, 0x1d52e]
    =================================
    0x8e: v8e(0x8da5cb5b) = CONST 
    0x93: v93 = EQ v8e(0x8da5cb5b), v2f
    0xef2e: vef2e(0x1d52e) = CONST 
    0xef4e: JUMPI vef2e(0x1d52e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x1df2e]
    =================================
    0x99: v99(0x98b9a2dc) = CONST 
    0x9e: v9e = EQ v99(0x98b9a2dc), v2f
    0xf92e: vf92e(0x1df2e) = CONST 
    0xf94e: JUMPI vf92e(0x1df2e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x1e92e]
    =================================
    0xa4: va4(0xa2fb1175) = CONST 
    0xa9: va9 = EQ va4(0xa2fb1175), v2f
    0x1032e: v1032e(0x1e92e) = CONST 
    0x1034e: JUMPI v1032e(0x1e92e), va9

    Begin block 0xae
    prev=[0xa3], succ=[]
    =================================
    0xae: vae(0x126) = CONST 
    0xb1: JUMP vae(0x126)

    Begin block 0x1e92e
    prev=[0xa3], succ=[]
    =================================
    0x1e94e: v1e94e(0x30c) = CONST 
    0x1e96e: CALLPRIVATE v1e94e(0x30c)

    Begin block 0x1df2e
    prev=[0x98], succ=[]
    =================================
    0x1df4e: v1df4e(0x2d9) = CONST 
    0x1df6e: CALLPRIVATE v1df4e(0x2d9)

    Begin block 0x1d52e
    prev=[0x8d], succ=[]
    =================================
    0x1d54e: v1d54e(0x2c4) = CONST 
    0x1d56e: CALLPRIVATE v1d54e(0x2c4)

    Begin block 0x1cb2e
    prev=[0x81], succ=[]
    =================================
    0x1cb4e: v1cb4e(0x29a) = CONST 
    0x1cb6e: CALLPRIVATE v1cb4e(0x29a)

    Begin block 0xb2
    prev=[0xd], succ=[0xbe, 0xf9]
    =================================
    0xb4: vb4(0x4e71e0c8) = CONST 
    0xb9: vb9 = GT vb4(0x4e71e0c8), v2f
    0xba: vba(0xf9) = CONST 
    0xbd: JUMPI vba(0xf9), vb9

    Begin block 0xbe
    prev=[0xb2], succ=[0xc9, 0x1992e]
    =================================
    0xbf: vbf(0x4e71e0c8) = CONST 
    0xc4: vc4 = EQ vbf(0x4e71e0c8), v2f
    0x10d2e: v10d2e(0x1992e) = CONST 
    0x10d4e: JUMPI v10d2e(0x1992e), vc4

    Begin block 0xc9
    prev=[0xbe], succ=[0xd4, 0x1a32e]
    =================================
    0xca: vca(0x521eb273) = CONST 
    0xcf: vcf = EQ vca(0x521eb273), v2f
    0x1172e: v1172e(0x1a32e) = CONST 
    0x1174e: JUMPI v1172e(0x1a32e), vcf

    Begin block 0xd4
    prev=[0xc9], succ=[0xdf, 0x1ad2e]
    =================================
    0xd5: vd5(0x626a99a8) = CONST 
    0xda: vda = EQ vd5(0x626a99a8), v2f
    0x1212e: v1212e(0x1ad2e) = CONST 
    0x1214e: JUMPI v1212e(0x1ad2e), vda

    Begin block 0xdf
    prev=[0xd4], succ=[0xea, 0x1b72e]
    =================================
    0xe0: ve0(0x6b31ee01) = CONST 
    0xe5: ve5 = EQ ve0(0x6b31ee01), v2f
    0x12b2e: v12b2e(0x1b72e) = CONST 
    0x12b4e: JUMPI v12b2e(0x1b72e), ve5

    Begin block 0xea
    prev=[0xdf], succ=[0xf5, 0x1c12e]
    =================================
    0xeb: veb(0x776e831b) = CONST 
    0xf0: vf0 = EQ veb(0x776e831b), v2f
    0x1352e: v1352e(0x1c12e) = CONST 
    0x1354e: JUMPI v1352e(0x1c12e), vf0

    Begin block 0xf5
    prev=[0xea], succ=[]
    =================================
    0xf5: vf5(0x126) = CONST 
    0xf8: JUMP vf5(0x126)

    Begin block 0x1c12e
    prev=[0xea], succ=[]
    =================================
    0x1c14e: v1c14e(0x270) = CONST 
    0x1c16e: CALLPRIVATE v1c14e(0x270)

    Begin block 0x1b72e
    prev=[0xdf], succ=[]
    =================================
    0x1b74e: v1b74e(0x25b) = CONST 
    0x1b76e: CALLPRIVATE v1b74e(0x25b)

    Begin block 0x1ad2e
    prev=[0xd4], succ=[]
    =================================
    0x1ad4e: v1ad4e(0x231) = CONST 
    0x1ad6e: CALLPRIVATE v1ad4e(0x231)

    Begin block 0x1a32e
    prev=[0xc9], succ=[]
    =================================
    0x1a34e: v1a34e(0x21c) = CONST 
    0x1a36e: CALLPRIVATE v1a34e(0x21c)

    Begin block 0x1992e
    prev=[0xbe], succ=[]
    =================================
    0x1994e: v1994e(0x207) = CONST 
    0x1996e: CALLPRIVATE v1994e(0x207)

    Begin block 0xf9
    prev=[0xb2], succ=[0x105, 0x1712e]
    =================================
    0xfb: vfb(0x2dcd4e41) = CONST 
    0x100: v100 = EQ vfb(0x2dcd4e41), v2f
    0x13f2e: v13f2e(0x1712e) = CONST 
    0x13f4e: JUMPI v13f2e(0x1712e), v100

    Begin block 0x105
    prev=[0xf9], succ=[0x110, 0x17b2e]
    =================================
    0x106: v106(0x3ff7d365) = CONST 
    0x10b: v10b = EQ v106(0x3ff7d365), v2f
    0x1492e: v1492e(0x17b2e) = CONST 
    0x1494e: JUMPI v1492e(0x17b2e), v10b

    Begin block 0x110
    prev=[0x105], succ=[0x11b, 0x1852e]
    =================================
    0x111: v111(0x4129b2c9) = CONST 
    0x116: v116 = EQ v111(0x4129b2c9), v2f
    0x1532e: v1532e(0x1852e) = CONST 
    0x1534e: JUMPI v1532e(0x1852e), v116

    Begin block 0x11b
    prev=[0x110], succ=[0x1672e, 0x18f2e]
    =================================
    0x11c: v11c(0x4903b0d1) = CONST 
    0x121: v121 = EQ v11c(0x4903b0d1), v2f
    0x15d2e: v15d2e(0x18f2e) = CONST 
    0x15d4e: JUMPI v15d2e(0x18f2e), v121

    Begin block 0x1672e
    prev=[0x0, 0x11b], succ=[]
    =================================
    0x1674e: v1674e(0x126) = CONST 
    0x1676e: CALLPRIVATE v1674e(0x126)

    Begin block 0x18f2e
    prev=[0x11b], succ=[]
    =================================
    0x18f4e: v18f4e(0x1dd) = CONST 
    0x18f6e: CALLPRIVATE v18f4e(0x1dd)

    Begin block 0x1852e
    prev=[0x110], succ=[]
    =================================
    0x1854e: v1854e(0x197) = CONST 
    0x1856e: CALLPRIVATE v1854e(0x197)

    Begin block 0x17b2e
    prev=[0x105], succ=[]
    =================================
    0x17b4e: v17b4e(0x15b) = CONST 
    0x17b6e: CALLPRIVATE v17b4e(0x15b)

    Begin block 0x1712e
    prev=[0xf9], succ=[]
    =================================
    0x1714e: v1714e(0x131) = CONST 
    0x1716e: CALLPRIVATE v1714e(0x131)

}

function fallback()() public {
    Begin block 0x126
    prev=[], succ=[0x4ea8]
    =================================
    0x127: v127(0x4ea8) = CONST 
    0x12a: v12a = CALLER 
    0x12b: v12b(0x3ec) = CONST 
    0x12e: CALLPRIVATE v12b(0x3ec), v12a, v127(0x4ea8)

    Begin block 0x4ea8
    prev=[0x126], succ=[]
    =================================
    0x4ea9: STOP 

}

function getGain(uint256)() public {
    Begin block 0x131
    prev=[], succ=[0x139, 0x13d]
    =================================
    0x132: v132 = CALLVALUE 
    0x134: v134 = ISZERO v132
    0x135: v135(0x13d) = CONST 
    0x138: JUMPI v135(0x13d), v134

    Begin block 0x139
    prev=[0x131], succ=[]
    =================================
    0x139: v139(0x0) = CONST 
    0x13c: REVERT v139(0x0), v139(0x0)

    Begin block 0x13d
    prev=[0x131], succ=[0x150, 0x154]
    =================================
    0x13f: v13f(0x4ec9) = CONST 
    0x142: v142(0x4) = CONST 
    0x145: v145 = CALLDATASIZE 
    0x146: v146 = SUB v145, v142(0x4)
    0x147: v147(0x20) = CONST 
    0x14a: v14a = LT v146, v147(0x20)
    0x14b: v14b = ISZERO v14a
    0x14c: v14c(0x154) = CONST 
    0x14f: JUMPI v14c(0x154), v14b

    Begin block 0x150
    prev=[0x13d], succ=[]
    =================================
    0x150: v150(0x0) = CONST 
    0x153: REVERT v150(0x0), v150(0x0)

    Begin block 0x154
    prev=[0x13d], succ=[0x4ec9]
    =================================
    0x156: v156 = CALLDATALOAD v142(0x4)
    0x157: v157(0x5c9) = CONST 
    0x15a: CALLPRIVATE v157(0x5c9), v156, v13f(0x4ec9)

    Begin block 0x4ec9
    prev=[0x154], succ=[]
    =================================
    0x4eca: STOP 

}

function getRoundBalance(uint256)() public {
    Begin block 0x15b
    prev=[], succ=[0x163, 0x167]
    =================================
    0x15c: v15c = CALLVALUE 
    0x15e: v15e = ISZERO v15c
    0x15f: v15f(0x167) = CONST 
    0x162: JUMPI v15f(0x167), v15e

    Begin block 0x163
    prev=[0x15b], succ=[]
    =================================
    0x163: v163(0x0) = CONST 
    0x166: REVERT v163(0x0), v163(0x0)

    Begin block 0x167
    prev=[0x15b], succ=[0x17a, 0x17e]
    =================================
    0x169: v169(0x4eea) = CONST 
    0x16c: v16c(0x4) = CONST 
    0x16f: v16f = CALLDATASIZE 
    0x170: v170 = SUB v16f, v16c(0x4)
    0x171: v171(0x20) = CONST 
    0x174: v174 = LT v170, v171(0x20)
    0x175: v175 = ISZERO v174
    0x176: v176(0x17e) = CONST 
    0x179: JUMPI v176(0x17e), v175

    Begin block 0x17a
    prev=[0x167], succ=[]
    =================================
    0x17a: v17a(0x0) = CONST 
    0x17d: REVERT v17a(0x0), v17a(0x0)

    Begin block 0x17e
    prev=[0x167], succ=[0x4eea]
    =================================
    0x180: v180 = CALLDATALOAD v16c(0x4)
    0x181: v181(0x653) = CONST 
    0x184: v184_0 = CALLPRIVATE v181(0x653), v180, v169(0x4eea)

    Begin block 0x4eea
    prev=[0x17e], succ=[]
    =================================
    0x4eeb: v4eeb(0x40) = CONST 
    0x4eee: v4eee = MLOAD v4eeb(0x40)
    0x4ef1: MSTORE v4eee, v184_0
    0x4ef2: v4ef2 = MLOAD v4eeb(0x40)
    0x4ef6: v4ef6 = SUB v4eee, v4ef2
    0x4ef7: v4ef7(0x20) = CONST 
    0x4ef9: v4ef9 = ADD v4ef7(0x20), v4ef6
    0x4efb: RETURN v4ef2, v4ef9

}

function getWinner(uint256)() public {
    Begin block 0x197
    prev=[], succ=[0x19f, 0x1a3]
    =================================
    0x198: v198 = CALLVALUE 
    0x19a: v19a = ISZERO v198
    0x19b: v19b(0x1a3) = CONST 
    0x19e: JUMPI v19b(0x1a3), v19a

    Begin block 0x19f
    prev=[0x197], succ=[]
    =================================
    0x19f: v19f(0x0) = CONST 
    0x1a2: REVERT v19f(0x0), v19f(0x0)

    Begin block 0x1a3
    prev=[0x197], succ=[0x1b6, 0x1ba]
    =================================
    0x1a5: v1a5(0x4f1b) = CONST 
    0x1a8: v1a8(0x4) = CONST 
    0x1ab: v1ab = CALLDATASIZE 
    0x1ac: v1ac = SUB v1ab, v1a8(0x4)
    0x1ad: v1ad(0x20) = CONST 
    0x1b0: v1b0 = LT v1ac, v1ad(0x20)
    0x1b1: v1b1 = ISZERO v1b0
    0x1b2: v1b2(0x1ba) = CONST 
    0x1b5: JUMPI v1b2(0x1ba), v1b1

    Begin block 0x1b6
    prev=[0x1a3], succ=[]
    =================================
    0x1b6: v1b6(0x0) = CONST 
    0x1b9: REVERT v1b6(0x0), v1b6(0x0)

    Begin block 0x1ba
    prev=[0x1a3], succ=[0x4f1b]
    =================================
    0x1bc: v1bc = CALLDATALOAD v1a8(0x4)
    0x1bd: v1bd(0x668) = CONST 
    0x1c0: v1c0_0 = CALLPRIVATE v1bd(0x668), v1bc, v1a5(0x4f1b)

    Begin block 0x4f1b
    prev=[0x1ba], succ=[]
    =================================
    0x4f1c: v4f1c(0x40) = CONST 
    0x4f1f: v4f1f = MLOAD v4f1c(0x40)
    0x4f20: v4f20(0x1) = CONST 
    0x4f22: v4f22(0xa0) = CONST 
    0x4f24: v4f24(0x2) = CONST 
    0x4f26: v4f26(0x10000000000000000000000000000000000000000) = EXP v4f24(0x2), v4f22(0xa0)
    0x4f27: v4f27(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f26(0x10000000000000000000000000000000000000000), v4f20(0x1)
    0x4f2a: v4f2a = AND v1c0_0, v4f27(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f2c: MSTORE v4f1f, v4f2a
    0x4f2d: v4f2d = MLOAD v4f1c(0x40)
    0x4f31: v4f31 = SUB v4f1f, v4f2d
    0x4f32: v4f32(0x20) = CONST 
    0x4f34: v4f34 = ADD v4f32(0x20), v4f31
    0x4f36: RETURN v4f2d, v4f34

}

function balances(uint256)() public {
    Begin block 0x1dd
    prev=[], succ=[0x1e5, 0x1e9]
    =================================
    0x1de: v1de = CALLVALUE 
    0x1e0: v1e0 = ISZERO v1de
    0x1e1: v1e1(0x1e9) = CONST 
    0x1e4: JUMPI v1e1(0x1e9), v1e0

    Begin block 0x1e5
    prev=[0x1dd], succ=[]
    =================================
    0x1e5: v1e5(0x0) = CONST 
    0x1e8: REVERT v1e5(0x0), v1e5(0x0)

    Begin block 0x1e9
    prev=[0x1dd], succ=[0x1fc, 0x200]
    =================================
    0x1eb: v1eb(0x4f56) = CONST 
    0x1ee: v1ee(0x4) = CONST 
    0x1f1: v1f1 = CALLDATASIZE 
    0x1f2: v1f2 = SUB v1f1, v1ee(0x4)
    0x1f3: v1f3(0x20) = CONST 
    0x1f6: v1f6 = LT v1f2, v1f3(0x20)
    0x1f7: v1f7 = ISZERO v1f6
    0x1f8: v1f8(0x200) = CONST 
    0x1fb: JUMPI v1f8(0x200), v1f7

    Begin block 0x1fc
    prev=[0x1e9], succ=[]
    =================================
    0x1fc: v1fc(0x0) = CONST 
    0x1ff: REVERT v1fc(0x0), v1fc(0x0)

    Begin block 0x200
    prev=[0x1e9], succ=[0x6b5]
    =================================
    0x202: v202 = CALLDATALOAD v1ee(0x4)
    0x203: v203(0x6b5) = CONST 
    0x206: JUMP v203(0x6b5)

    Begin block 0x6b5
    prev=[0x200], succ=[0x4f56]
    =================================
    0x6b6: v6b6(0x3) = CONST 
    0x6b8: v6b8(0x20) = CONST 
    0x6ba: MSTORE v6b8(0x20), v6b6(0x3)
    0x6bb: v6bb(0x0) = CONST 
    0x6bf: MSTORE v6bb(0x0), v202
    0x6c0: v6c0(0x40) = CONST 
    0x6c3: v6c3 = SHA3 v6bb(0x0), v6c0(0x40)
    0x6c4: v6c4 = SLOAD v6c3
    0x6c6: JUMP v1eb(0x4f56)

    Begin block 0x4f56
    prev=[0x6b5], succ=[]
    =================================
    0x4f57: v4f57(0x40) = CONST 
    0x4f5a: v4f5a = MLOAD v4f57(0x40)
    0x4f5d: MSTORE v4f5a, v6c4
    0x4f5e: v4f5e = MLOAD v4f57(0x40)
    0x4f62: v4f62 = SUB v4f5a, v4f5e
    0x4f63: v4f63(0x20) = CONST 
    0x4f65: v4f65 = ADD v4f63(0x20), v4f62
    0x4f67: RETURN v4f5e, v4f65

}

function claimOwnership()() public {
    Begin block 0x207
    prev=[], succ=[0x20f, 0x213]
    =================================
    0x208: v208 = CALLVALUE 
    0x20a: v20a = ISZERO v208
    0x20b: v20b(0x213) = CONST 
    0x20e: JUMPI v20b(0x213), v20a

    Begin block 0x20f
    prev=[0x207], succ=[]
    =================================
    0x20f: v20f(0x0) = CONST 
    0x212: REVERT v20f(0x0), v20f(0x0)

    Begin block 0x213
    prev=[0x207], succ=[0x6c7]
    =================================
    0x215: v215(0x4f87) = CONST 
    0x218: v218(0x6c7) = CONST 
    0x21b: JUMP v218(0x6c7)

    Begin block 0x6c7
    prev=[0x213], succ=[0x6da, 0x6de]
    =================================
    0x6c8: v6c8(0x1) = CONST 
    0x6ca: v6ca = SLOAD v6c8(0x1)
    0x6cb: v6cb(0x1) = CONST 
    0x6cd: v6cd(0xa0) = CONST 
    0x6cf: v6cf(0x2) = CONST 
    0x6d1: v6d1(0x10000000000000000000000000000000000000000) = EXP v6cf(0x2), v6cd(0xa0)
    0x6d2: v6d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d1(0x10000000000000000000000000000000000000000), v6cb(0x1)
    0x6d3: v6d3 = AND v6d2(0xffffffffffffffffffffffffffffffffffffffff), v6ca
    0x6d4: v6d4 = CALLER 
    0x6d5: v6d5 = EQ v6d4, v6d3
    0x6d6: v6d6(0x6de) = CONST 
    0x6d9: JUMPI v6d6(0x6de), v6d5

    Begin block 0x6da
    prev=[0x6c7], succ=[]
    =================================
    0x6da: v6da(0x0) = CONST 
    0x6dd: REVERT v6da(0x0), v6da(0x0)

    Begin block 0x6de
    prev=[0x6c7], succ=[0x4f87]
    =================================
    0x6df: v6df(0x1) = CONST 
    0x6e1: v6e1 = SLOAD v6df(0x1)
    0x6e2: v6e2(0x0) = CONST 
    0x6e5: v6e5 = SLOAD v6e2(0x0)
    0x6e6: v6e6(0x40) = CONST 
    0x6e8: v6e8 = MLOAD v6e6(0x40)
    0x6e9: v6e9(0x1) = CONST 
    0x6eb: v6eb(0xa0) = CONST 
    0x6ed: v6ed(0x2) = CONST 
    0x6ef: v6ef(0x10000000000000000000000000000000000000000) = EXP v6ed(0x2), v6eb(0xa0)
    0x6f0: v6f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ef(0x10000000000000000000000000000000000000000), v6e9(0x1)
    0x6f3: v6f3 = AND v6f0(0xffffffffffffffffffffffffffffffffffffffff), v6e1
    0x6f7: v6f7 = AND v6e5, v6f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x6f9: v6f9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x71b: LOG3 v6e8, v6e2(0x0), v6f9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v6f7, v6f3
    0x71c: v71c(0x1) = CONST 
    0x71f: v71f = SLOAD v71c(0x1)
    0x720: v720(0x0) = CONST 
    0x723: v723 = SLOAD v720(0x0)
    0x724: v724(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x739: v739(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v724(0xffffffffffffffffffffffffffffffffffffffff)
    0x73c: v73c = AND v739(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v723
    0x73d: v73d(0x1) = CONST 
    0x73f: v73f(0xa0) = CONST 
    0x741: v741(0x2) = CONST 
    0x743: v743(0x10000000000000000000000000000000000000000) = EXP v741(0x2), v73f(0xa0)
    0x744: v744(0xffffffffffffffffffffffffffffffffffffffff) = SUB v743(0x10000000000000000000000000000000000000000), v73d(0x1)
    0x746: v746 = AND v71f, v744(0xffffffffffffffffffffffffffffffffffffffff)
    0x747: v747 = OR v746, v73c
    0x74a: SSTORE v720(0x0), v747
    0x74b: v74b = AND v739(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v71f
    0x74d: SSTORE v71c(0x1), v74b
    0x74e: JUMP v215(0x4f87)

    Begin block 0x4f87
    prev=[0x6de], succ=[]
    =================================
    0x4f88: STOP 

}

function wallet()() public {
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
    prev=[0x21c], succ=[0x74f]
    =================================
    0x22a: v22a(0x4fa8) = CONST 
    0x22d: v22d(0x74f) = CONST 
    0x230: JUMP v22d(0x74f)

    Begin block 0x74f
    prev=[0x228], succ=[0x4fa8]
    =================================
    0x750: v750(0x7) = CONST 
    0x752: v752 = SLOAD v750(0x7)
    0x753: v753(0x1) = CONST 
    0x755: v755(0xa0) = CONST 
    0x757: v757(0x2) = CONST 
    0x759: v759(0x10000000000000000000000000000000000000000) = EXP v757(0x2), v755(0xa0)
    0x75a: v75a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v759(0x10000000000000000000000000000000000000000), v753(0x1)
    0x75b: v75b = AND v75a(0xffffffffffffffffffffffffffffffffffffffff), v752
    0x75d: JUMP v22a(0x4fa8)

    Begin block 0x4fa8
    prev=[0x74f], succ=[]
    =================================
    0x4fa9: v4fa9(0x40) = CONST 
    0x4fac: v4fac = MLOAD v4fa9(0x40)
    0x4fad: v4fad(0x1) = CONST 
    0x4faf: v4faf(0xa0) = CONST 
    0x4fb1: v4fb1(0x2) = CONST 
    0x4fb3: v4fb3(0x10000000000000000000000000000000000000000) = EXP v4fb1(0x2), v4faf(0xa0)
    0x4fb4: v4fb4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4fb3(0x10000000000000000000000000000000000000000), v4fad(0x1)
    0x4fb7: v4fb7 = AND v75b, v4fb4(0xffffffffffffffffffffffffffffffffffffffff)
    0x4fb9: MSTORE v4fac, v4fb7
    0x4fba: v4fba = MLOAD v4fa9(0x40)
    0x4fbe: v4fbe = SUB v4fac, v4fba
    0x4fbf: v4fbf(0x20) = CONST 
    0x4fc1: v4fc1 = ADD v4fbf(0x20), v4fbe
    0x4fc3: RETURN v4fba, v4fc1

}

function changeRoundTime(uint256)() public {
    Begin block 0x231
    prev=[], succ=[0x239, 0x23d]
    =================================
    0x232: v232 = CALLVALUE 
    0x234: v234 = ISZERO v232
    0x235: v235(0x23d) = CONST 
    0x238: JUMPI v235(0x23d), v234

    Begin block 0x239
    prev=[0x231], succ=[]
    =================================
    0x239: v239(0x0) = CONST 
    0x23c: REVERT v239(0x0), v239(0x0)

    Begin block 0x23d
    prev=[0x231], succ=[0x250, 0x254]
    =================================
    0x23f: v23f(0x4fe3) = CONST 
    0x242: v242(0x4) = CONST 
    0x245: v245 = CALLDATASIZE 
    0x246: v246 = SUB v245, v242(0x4)
    0x247: v247(0x20) = CONST 
    0x24a: v24a = LT v246, v247(0x20)
    0x24b: v24b = ISZERO v24a
    0x24c: v24c(0x254) = CONST 
    0x24f: JUMPI v24c(0x254), v24b

    Begin block 0x250
    prev=[0x23d], succ=[]
    =================================
    0x250: v250(0x0) = CONST 
    0x253: REVERT v250(0x0), v250(0x0)

    Begin block 0x254
    prev=[0x23d], succ=[0x75e]
    =================================
    0x256: v256 = CALLDATALOAD v242(0x4)
    0x257: v257(0x75e) = CONST 
    0x25a: JUMP v257(0x75e)

    Begin block 0x75e
    prev=[0x254], succ=[0x771, 0x775]
    =================================
    0x75f: v75f(0x0) = CONST 
    0x761: v761 = SLOAD v75f(0x0)
    0x762: v762(0x1) = CONST 
    0x764: v764(0xa0) = CONST 
    0x766: v766(0x2) = CONST 
    0x768: v768(0x10000000000000000000000000000000000000000) = EXP v766(0x2), v764(0xa0)
    0x769: v769(0xffffffffffffffffffffffffffffffffffffffff) = SUB v768(0x10000000000000000000000000000000000000000), v762(0x1)
    0x76a: v76a = AND v769(0xffffffffffffffffffffffffffffffffffffffff), v761
    0x76b: v76b = CALLER 
    0x76c: v76c = EQ v76b, v76a
    0x76d: v76d(0x775) = CONST 
    0x770: JUMPI v76d(0x775), v76c

    Begin block 0x771
    prev=[0x75e], succ=[]
    =================================
    0x771: v771(0x0) = CONST 
    0x774: REVERT v771(0x0), v771(0x0)

    Begin block 0x775
    prev=[0x75e], succ=[0x4fe3]
    =================================
    0x776: v776(0x6) = CONST 
    0x778: SSTORE v776(0x6), v256
    0x779: JUMP v23f(0x4fe3)

    Begin block 0x4fe3
    prev=[0x775], succ=[]
    =================================
    0x4fe4: STOP 

}

function jackpot()() public {
    Begin block 0x25b
    prev=[], succ=[0x263, 0x267]
    =================================
    0x25c: v25c = CALLVALUE 
    0x25e: v25e = ISZERO v25c
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x25b], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x25b], succ=[0x77a]
    =================================
    0x269: v269(0x5004) = CONST 
    0x26c: v26c(0x77a) = CONST 
    0x26f: JUMP v26c(0x77a)

    Begin block 0x77a
    prev=[0x267], succ=[0x5004]
    =================================
    0x77b: v77b(0x8) = CONST 
    0x77d: v77d = SLOAD v77b(0x8)
    0x77e: v77e(0x1) = CONST 
    0x780: v780(0xa0) = CONST 
    0x782: v782(0x2) = CONST 
    0x784: v784(0x10000000000000000000000000000000000000000) = EXP v782(0x2), v780(0xa0)
    0x785: v785(0xffffffffffffffffffffffffffffffffffffffff) = SUB v784(0x10000000000000000000000000000000000000000), v77e(0x1)
    0x786: v786 = AND v785(0xffffffffffffffffffffffffffffffffffffffff), v77d
    0x788: JUMP v269(0x5004)

    Begin block 0x5004
    prev=[0x77a], succ=[]
    =================================
    0x5005: v5005(0x40) = CONST 
    0x5008: v5008 = MLOAD v5005(0x40)
    0x5009: v5009(0x1) = CONST 
    0x500b: v500b(0xa0) = CONST 
    0x500d: v500d(0x2) = CONST 
    0x500f: v500f(0x10000000000000000000000000000000000000000) = EXP v500d(0x2), v500b(0xa0)
    0x5010: v5010(0xffffffffffffffffffffffffffffffffffffffff) = SUB v500f(0x10000000000000000000000000000000000000000), v5009(0x1)
    0x5013: v5013 = AND v786, v5010(0xffffffffffffffffffffffffffffffffffffffff)
    0x5015: MSTORE v5008, v5013
    0x5016: v5016 = MLOAD v5005(0x40)
    0x501a: v501a = SUB v5008, v5016
    0x501b: v501b(0x20) = CONST 
    0x501d: v501d = ADD v501b(0x20), v501a
    0x501f: RETURN v5016, v501d

}

function getRoundByTime(uint256)() public {
    Begin block 0x270
    prev=[], succ=[0x278, 0x27c]
    =================================
    0x271: v271 = CALLVALUE 
    0x273: v273 = ISZERO v271
    0x274: v274(0x27c) = CONST 
    0x277: JUMPI v274(0x27c), v273

    Begin block 0x278
    prev=[0x270], succ=[]
    =================================
    0x278: v278(0x0) = CONST 
    0x27b: REVERT v278(0x0), v278(0x0)

    Begin block 0x27c
    prev=[0x270], succ=[0x28f, 0x293]
    =================================
    0x27e: v27e(0x503f) = CONST 
    0x281: v281(0x4) = CONST 
    0x284: v284 = CALLDATASIZE 
    0x285: v285 = SUB v284, v281(0x4)
    0x286: v286(0x20) = CONST 
    0x289: v289 = LT v285, v286(0x20)
    0x28a: v28a = ISZERO v289
    0x28b: v28b(0x293) = CONST 
    0x28e: JUMPI v28b(0x293), v28a

    Begin block 0x28f
    prev=[0x27c], succ=[]
    =================================
    0x28f: v28f(0x0) = CONST 
    0x292: REVERT v28f(0x0), v28f(0x0)

    Begin block 0x293
    prev=[0x27c], succ=[0x503f]
    =================================
    0x295: v295 = CALLDATALOAD v281(0x4)
    0x296: v296(0x789) = CONST 
    0x299: v299_0 = CALLPRIVATE v296(0x789), v295, v27e(0x503f)

    Begin block 0x503f
    prev=[0x293], succ=[]
    =================================
    0x5040: v5040(0x40) = CONST 
    0x5043: v5043 = MLOAD v5040(0x40)
    0x5046: MSTORE v5043, v299_0
    0x5047: v5047 = MLOAD v5040(0x40)
    0x504b: v504b = SUB v5043, v5047
    0x504c: v504c(0x20) = CONST 
    0x504e: v504e = ADD v504c(0x20), v504b
    0x5050: RETURN v5047, v504e

}

function changeStartTime(uint256)() public {
    Begin block 0x29a
    prev=[], succ=[0x2a2, 0x2a6]
    =================================
    0x29b: v29b = CALLVALUE 
    0x29d: v29d = ISZERO v29b
    0x29e: v29e(0x2a6) = CONST 
    0x2a1: JUMPI v29e(0x2a6), v29d

    Begin block 0x2a2
    prev=[0x29a], succ=[]
    =================================
    0x2a2: v2a2(0x0) = CONST 
    0x2a5: REVERT v2a2(0x0), v2a2(0x0)

    Begin block 0x2a6
    prev=[0x29a], succ=[0x2b9, 0x2bd]
    =================================
    0x2a8: v2a8(0x5070) = CONST 
    0x2ab: v2ab(0x4) = CONST 
    0x2ae: v2ae = CALLDATASIZE 
    0x2af: v2af = SUB v2ae, v2ab(0x4)
    0x2b0: v2b0(0x20) = CONST 
    0x2b3: v2b3 = LT v2af, v2b0(0x20)
    0x2b4: v2b4 = ISZERO v2b3
    0x2b5: v2b5(0x2bd) = CONST 
    0x2b8: JUMPI v2b5(0x2bd), v2b4

    Begin block 0x2b9
    prev=[0x2a6], succ=[]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: REVERT v2b9(0x0), v2b9(0x0)

    Begin block 0x2bd
    prev=[0x2a6], succ=[0x7ac]
    =================================
    0x2bf: v2bf = CALLDATALOAD v2ab(0x4)
    0x2c0: v2c0(0x7ac) = CONST 
    0x2c3: JUMP v2c0(0x7ac)

    Begin block 0x7ac
    prev=[0x2bd], succ=[0x7bf, 0x7c3]
    =================================
    0x7ad: v7ad(0x0) = CONST 
    0x7af: v7af = SLOAD v7ad(0x0)
    0x7b0: v7b0(0x1) = CONST 
    0x7b2: v7b2(0xa0) = CONST 
    0x7b4: v7b4(0x2) = CONST 
    0x7b6: v7b6(0x10000000000000000000000000000000000000000) = EXP v7b4(0x2), v7b2(0xa0)
    0x7b7: v7b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b6(0x10000000000000000000000000000000000000000), v7b0(0x1)
    0x7b8: v7b8 = AND v7b7(0xffffffffffffffffffffffffffffffffffffffff), v7af
    0x7b9: v7b9 = CALLER 
    0x7ba: v7ba = EQ v7b9, v7b8
    0x7bb: v7bb(0x7c3) = CONST 
    0x7be: JUMPI v7bb(0x7c3), v7ba

    Begin block 0x7bf
    prev=[0x7ac], succ=[]
    =================================
    0x7bf: v7bf(0x0) = CONST 
    0x7c2: REVERT v7bf(0x0), v7bf(0x0)

    Begin block 0x7c3
    prev=[0x7ac], succ=[0x5070]
    =================================
    0x7c4: v7c4(0x5) = CONST 
    0x7c6: SSTORE v7c4(0x5), v2bf
    0x7c7: JUMP v2a8(0x5070)

    Begin block 0x5070
    prev=[0x7c3], succ=[]
    =================================
    0x5071: STOP 

}

function owner()() public {
    Begin block 0x2c4
    prev=[], succ=[0x2cc, 0x2d0]
    =================================
    0x2c5: v2c5 = CALLVALUE 
    0x2c7: v2c7 = ISZERO v2c5
    0x2c8: v2c8(0x2d0) = CONST 
    0x2cb: JUMPI v2c8(0x2d0), v2c7

    Begin block 0x2cc
    prev=[0x2c4], succ=[]
    =================================
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: REVERT v2cc(0x0), v2cc(0x0)

    Begin block 0x2d0
    prev=[0x2c4], succ=[0x7c8]
    =================================
    0x2d2: v2d2(0x5091) = CONST 
    0x2d5: v2d5(0x7c8) = CONST 
    0x2d8: JUMP v2d5(0x7c8)

    Begin block 0x7c8
    prev=[0x2d0], succ=[0x5091]
    =================================
    0x7c9: v7c9(0x0) = CONST 
    0x7cb: v7cb = SLOAD v7c9(0x0)
    0x7cc: v7cc(0x1) = CONST 
    0x7ce: v7ce(0xa0) = CONST 
    0x7d0: v7d0(0x2) = CONST 
    0x7d2: v7d2(0x10000000000000000000000000000000000000000) = EXP v7d0(0x2), v7ce(0xa0)
    0x7d3: v7d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d2(0x10000000000000000000000000000000000000000), v7cc(0x1)
    0x7d4: v7d4 = AND v7d3(0xffffffffffffffffffffffffffffffffffffffff), v7cb
    0x7d6: JUMP v2d2(0x5091)

    Begin block 0x5091
    prev=[0x7c8], succ=[]
    =================================
    0x5092: v5092(0x40) = CONST 
    0x5095: v5095 = MLOAD v5092(0x40)
    0x5096: v5096(0x1) = CONST 
    0x5098: v5098(0xa0) = CONST 
    0x509a: v509a(0x2) = CONST 
    0x509c: v509c(0x10000000000000000000000000000000000000000) = EXP v509a(0x2), v5098(0xa0)
    0x509d: v509d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v509c(0x10000000000000000000000000000000000000000), v5096(0x1)
    0x50a0: v50a0 = AND v7d4, v509d(0xffffffffffffffffffffffffffffffffffffffff)
    0x50a2: MSTORE v5095, v50a0
    0x50a3: v50a3 = MLOAD v5092(0x40)
    0x50a7: v50a7 = SUB v5095, v50a3
    0x50a8: v50a8(0x20) = CONST 
    0x50aa: v50aa = ADD v50a8(0x20), v50a7
    0x50ac: RETURN v50a3, v50aa

}

function changeWallet(address)() public {
    Begin block 0x2d9
    prev=[], succ=[0x2e1, 0x2e5]
    =================================
    0x2da: v2da = CALLVALUE 
    0x2dc: v2dc = ISZERO v2da
    0x2dd: v2dd(0x2e5) = CONST 
    0x2e0: JUMPI v2dd(0x2e5), v2dc

    Begin block 0x2e1
    prev=[0x2d9], succ=[]
    =================================
    0x2e1: v2e1(0x0) = CONST 
    0x2e4: REVERT v2e1(0x0), v2e1(0x0)

    Begin block 0x2e5
    prev=[0x2d9], succ=[0x2f8, 0x2fc]
    =================================
    0x2e7: v2e7(0x50cc) = CONST 
    0x2ea: v2ea(0x4) = CONST 
    0x2ed: v2ed = CALLDATASIZE 
    0x2ee: v2ee = SUB v2ed, v2ea(0x4)
    0x2ef: v2ef(0x20) = CONST 
    0x2f2: v2f2 = LT v2ee, v2ef(0x20)
    0x2f3: v2f3 = ISZERO v2f2
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2e5], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2e5], succ=[0x7d7]
    =================================
    0x2fe: v2fe = CALLDATALOAD v2ea(0x4)
    0x2ff: v2ff(0x1) = CONST 
    0x301: v301(0xa0) = CONST 
    0x303: v303(0x2) = CONST 
    0x305: v305(0x10000000000000000000000000000000000000000) = EXP v303(0x2), v301(0xa0)
    0x306: v306(0xffffffffffffffffffffffffffffffffffffffff) = SUB v305(0x10000000000000000000000000000000000000000), v2ff(0x1)
    0x307: v307 = AND v306(0xffffffffffffffffffffffffffffffffffffffff), v2fe
    0x308: v308(0x7d7) = CONST 
    0x30b: JUMP v308(0x7d7)

    Begin block 0x7d7
    prev=[0x2fc], succ=[0x7ea, 0x7ee]
    =================================
    0x7d8: v7d8(0x0) = CONST 
    0x7da: v7da = SLOAD v7d8(0x0)
    0x7db: v7db(0x1) = CONST 
    0x7dd: v7dd(0xa0) = CONST 
    0x7df: v7df(0x2) = CONST 
    0x7e1: v7e1(0x10000000000000000000000000000000000000000) = EXP v7df(0x2), v7dd(0xa0)
    0x7e2: v7e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e1(0x10000000000000000000000000000000000000000), v7db(0x1)
    0x7e3: v7e3 = AND v7e2(0xffffffffffffffffffffffffffffffffffffffff), v7da
    0x7e4: v7e4 = CALLER 
    0x7e5: v7e5 = EQ v7e4, v7e3
    0x7e6: v7e6(0x7ee) = CONST 
    0x7e9: JUMPI v7e6(0x7ee), v7e5

    Begin block 0x7ea
    prev=[0x7d7], succ=[]
    =================================
    0x7ea: v7ea(0x0) = CONST 
    0x7ed: REVERT v7ea(0x0), v7ea(0x0)

    Begin block 0x7ee
    prev=[0x7d7], succ=[0x50cc]
    =================================
    0x7ef: v7ef(0x7) = CONST 
    0x7f2: v7f2 = SLOAD v7ef(0x7)
    0x7f3: v7f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x808: v808(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x809: v809 = AND v808(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7f2
    0x80a: v80a(0x1) = CONST 
    0x80c: v80c(0xa0) = CONST 
    0x80e: v80e(0x2) = CONST 
    0x810: v810(0x10000000000000000000000000000000000000000) = EXP v80e(0x2), v80c(0xa0)
    0x811: v811(0xffffffffffffffffffffffffffffffffffffffff) = SUB v810(0x10000000000000000000000000000000000000000), v80a(0x1)
    0x815: v815 = AND v811(0xffffffffffffffffffffffffffffffffffffffff), v307
    0x819: v819 = OR v815, v809
    0x81b: SSTORE v7ef(0x7), v819
    0x81c: JUMP v2e7(0x50cc)

    Begin block 0x50cc
    prev=[0x7ee], succ=[]
    =================================
    0x50cd: STOP 

}

function winners(uint256)() public {
    Begin block 0x30c
    prev=[], succ=[0x314, 0x318]
    =================================
    0x30d: v30d = CALLVALUE 
    0x30f: v30f = ISZERO v30d
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x30c], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x30c], succ=[0x32b, 0x32f]
    =================================
    0x31a: v31a(0x50ed) = CONST 
    0x31d: v31d(0x4) = CONST 
    0x320: v320 = CALLDATASIZE 
    0x321: v321 = SUB v320, v31d(0x4)
    0x322: v322(0x20) = CONST 
    0x325: v325 = LT v321, v322(0x20)
    0x326: v326 = ISZERO v325
    0x327: v327(0x32f) = CONST 
    0x32a: JUMPI v327(0x32f), v326

    Begin block 0x32b
    prev=[0x318], succ=[]
    =================================
    0x32b: v32b(0x0) = CONST 
    0x32e: REVERT v32b(0x0), v32b(0x0)

    Begin block 0x32f
    prev=[0x318], succ=[0x81d]
    =================================
    0x331: v331 = CALLDATALOAD v31d(0x4)
    0x332: v332(0x81d) = CONST 
    0x335: JUMP v332(0x81d)

    Begin block 0x81d
    prev=[0x32f], succ=[0x50ed]
    =================================
    0x81e: v81e(0x2) = CONST 
    0x820: v820(0x20) = CONST 
    0x822: MSTORE v820(0x20), v81e(0x2)
    0x823: v823(0x0) = CONST 
    0x827: MSTORE v823(0x0), v331
    0x828: v828(0x40) = CONST 
    0x82b: v82b = SHA3 v823(0x0), v828(0x40)
    0x82c: v82c = SLOAD v82b
    0x82d: v82d(0x1) = CONST 
    0x82f: v82f(0xa0) = CONST 
    0x831: v831(0x2) = CONST 
    0x833: v833(0x10000000000000000000000000000000000000000) = EXP v831(0x2), v82f(0xa0)
    0x834: v834(0xffffffffffffffffffffffffffffffffffffffff) = SUB v833(0x10000000000000000000000000000000000000000), v82d(0x1)
    0x835: v835 = AND v834(0xffffffffffffffffffffffffffffffffffffffff), v82c
    0x837: JUMP v31a(0x50ed)

    Begin block 0x50ed
    prev=[0x81d], succ=[]
    =================================
    0x50ee: v50ee(0x40) = CONST 
    0x50f1: v50f1 = MLOAD v50ee(0x40)
    0x50f2: v50f2(0x1) = CONST 
    0x50f4: v50f4(0xa0) = CONST 
    0x50f6: v50f6(0x2) = CONST 
    0x50f8: v50f8(0x10000000000000000000000000000000000000000) = EXP v50f6(0x2), v50f4(0xa0)
    0x50f9: v50f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50f8(0x10000000000000000000000000000000000000000), v50f2(0x1)
    0x50fc: v50fc = AND v835, v50f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x50fe: MSTORE v50f1, v50fc
    0x50ff: v50ff = MLOAD v50ee(0x40)
    0x5103: v5103 = SUB v50f1, v50ff
    0x5104: v5104(0x20) = CONST 
    0x5106: v5106 = ADD v5104(0x20), v5103
    0x5108: RETURN v50ff, v5106

}

function getCurrentRound()() public {
    Begin block 0x336
    prev=[], succ=[0x33e, 0x342]
    =================================
    0x337: v337 = CALLVALUE 
    0x339: v339 = ISZERO v337
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x336], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x336], succ=[0x5128]
    =================================
    0x344: v344(0x5128) = CONST 
    0x347: v347(0x838) = CONST 
    0x34a: v34a_0 = CALLPRIVATE v347(0x838), v344(0x5128)

    Begin block 0x5128
    prev=[0x342], succ=[]
    =================================
    0x5129: v5129(0x40) = CONST 
    0x512c: v512c = MLOAD v5129(0x40)
    0x512f: MSTORE v512c, v34a_0
    0x5130: v5130 = MLOAD v5129(0x40)
    0x5134: v5134 = SUB v512c, v5130
    0x5135: v5135(0x20) = CONST 
    0x5137: v5137 = ADD v5135(0x20), v5134
    0x5139: RETURN v5130, v5137

}

function setBet(address)() public {
    Begin block 0x34b
    prev=[], succ=[0x35d, 0x361]
    =================================
    0x34c: v34c(0x5159) = CONST 
    0x34f: v34f(0x4) = CONST 
    0x352: v352 = CALLDATASIZE 
    0x353: v353 = SUB v352, v34f(0x4)
    0x354: v354(0x20) = CONST 
    0x357: v357 = LT v353, v354(0x20)
    0x358: v358 = ISZERO v357
    0x359: v359(0x361) = CONST 
    0x35c: JUMPI v359(0x361), v358

    Begin block 0x35d
    prev=[0x34b], succ=[]
    =================================
    0x35d: v35d(0x0) = CONST 
    0x360: REVERT v35d(0x0), v35d(0x0)

    Begin block 0x361
    prev=[0x34b], succ=[0x5159]
    =================================
    0x363: v363 = CALLDATALOAD v34f(0x4)
    0x364: v364(0x1) = CONST 
    0x366: v366(0xa0) = CONST 
    0x368: v368(0x2) = CONST 
    0x36a: v36a(0x10000000000000000000000000000000000000000) = EXP v368(0x2), v366(0xa0)
    0x36b: v36b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36a(0x10000000000000000000000000000000000000000), v364(0x1)
    0x36c: v36c = AND v36b(0xffffffffffffffffffffffffffffffffffffffff), v363
    0x36d: v36d(0x3ec) = CONST 
    0x370: CALLPRIVATE v36d(0x3ec), v36c, v34c(0x5159)

    Begin block 0x5159
    prev=[0x361], succ=[]
    =================================
    0x515a: STOP 

}

function changeJackpot(address)() public {
    Begin block 0x371
    prev=[], succ=[0x379, 0x37d]
    =================================
    0x372: v372 = CALLVALUE 
    0x374: v374 = ISZERO v372
    0x375: v375(0x37d) = CONST 
    0x378: JUMPI v375(0x37d), v374

    Begin block 0x379
    prev=[0x371], succ=[]
    =================================
    0x379: v379(0x0) = CONST 
    0x37c: REVERT v379(0x0), v379(0x0)

    Begin block 0x37d
    prev=[0x371], succ=[0x390, 0x394]
    =================================
    0x37f: v37f(0x517a) = CONST 
    0x382: v382(0x4) = CONST 
    0x385: v385 = CALLDATASIZE 
    0x386: v386 = SUB v385, v382(0x4)
    0x387: v387(0x20) = CONST 
    0x38a: v38a = LT v386, v387(0x20)
    0x38b: v38b = ISZERO v38a
    0x38c: v38c(0x394) = CONST 
    0x38f: JUMPI v38c(0x394), v38b

    Begin block 0x390
    prev=[0x37d], succ=[]
    =================================
    0x390: v390(0x0) = CONST 
    0x393: REVERT v390(0x0), v390(0x0)

    Begin block 0x394
    prev=[0x37d], succ=[0x85a]
    =================================
    0x396: v396 = CALLDATALOAD v382(0x4)
    0x397: v397(0x1) = CONST 
    0x399: v399(0xa0) = CONST 
    0x39b: v39b(0x2) = CONST 
    0x39d: v39d(0x10000000000000000000000000000000000000000) = EXP v39b(0x2), v399(0xa0)
    0x39e: v39e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39d(0x10000000000000000000000000000000000000000), v397(0x1)
    0x39f: v39f = AND v39e(0xffffffffffffffffffffffffffffffffffffffff), v396
    0x3a0: v3a0(0x85a) = CONST 
    0x3a3: JUMP v3a0(0x85a)

    Begin block 0x85a
    prev=[0x394], succ=[0x86d, 0x871]
    =================================
    0x85b: v85b(0x0) = CONST 
    0x85d: v85d = SLOAD v85b(0x0)
    0x85e: v85e(0x1) = CONST 
    0x860: v860(0xa0) = CONST 
    0x862: v862(0x2) = CONST 
    0x864: v864(0x10000000000000000000000000000000000000000) = EXP v862(0x2), v860(0xa0)
    0x865: v865(0xffffffffffffffffffffffffffffffffffffffff) = SUB v864(0x10000000000000000000000000000000000000000), v85e(0x1)
    0x866: v866 = AND v865(0xffffffffffffffffffffffffffffffffffffffff), v85d
    0x867: v867 = CALLER 
    0x868: v868 = EQ v867, v866
    0x869: v869(0x871) = CONST 
    0x86c: JUMPI v869(0x871), v868

    Begin block 0x86d
    prev=[0x85a], succ=[]
    =================================
    0x86d: v86d(0x0) = CONST 
    0x870: REVERT v86d(0x0), v86d(0x0)

    Begin block 0x871
    prev=[0x85a], succ=[0x517a]
    =================================
    0x872: v872(0x8) = CONST 
    0x875: v875 = SLOAD v872(0x8)
    0x876: v876(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88b: v88b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v876(0xffffffffffffffffffffffffffffffffffffffff)
    0x88c: v88c = AND v88b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v875
    0x88d: v88d(0x1) = CONST 
    0x88f: v88f(0xa0) = CONST 
    0x891: v891(0x2) = CONST 
    0x893: v893(0x10000000000000000000000000000000000000000) = EXP v891(0x2), v88f(0xa0)
    0x894: v894(0xffffffffffffffffffffffffffffffffffffffff) = SUB v893(0x10000000000000000000000000000000000000000), v88d(0x1)
    0x898: v898 = AND v894(0xffffffffffffffffffffffffffffffffffffffff), v39f
    0x89c: v89c = OR v898, v88c
    0x89e: SSTORE v872(0x8), v89c
    0x89f: JUMP v37f(0x517a)

    Begin block 0x517a
    prev=[0x871], succ=[]
    =================================
    0x517b: STOP 

}

function pendingOwner()() public {
    Begin block 0x3a4
    prev=[], succ=[0x3ac, 0x3b0]
    =================================
    0x3a5: v3a5 = CALLVALUE 
    0x3a7: v3a7 = ISZERO v3a5
    0x3a8: v3a8(0x3b0) = CONST 
    0x3ab: JUMPI v3a8(0x3b0), v3a7

    Begin block 0x3ac
    prev=[0x3a4], succ=[]
    =================================
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

    Begin block 0x3b0
    prev=[0x3a4], succ=[0x8a0]
    =================================
    0x3b2: v3b2(0x519b) = CONST 
    0x3b5: v3b5(0x8a0) = CONST 
    0x3b8: JUMP v3b5(0x8a0)

    Begin block 0x8a0
    prev=[0x3b0], succ=[0x519b]
    =================================
    0x8a1: v8a1(0x1) = CONST 
    0x8a3: v8a3 = SLOAD v8a1(0x1)
    0x8a4: v8a4(0x1) = CONST 
    0x8a6: v8a6(0xa0) = CONST 
    0x8a8: v8a8(0x2) = CONST 
    0x8aa: v8aa(0x10000000000000000000000000000000000000000) = EXP v8a8(0x2), v8a6(0xa0)
    0x8ab: v8ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8aa(0x10000000000000000000000000000000000000000), v8a4(0x1)
    0x8ac: v8ac = AND v8ab(0xffffffffffffffffffffffffffffffffffffffff), v8a3
    0x8ae: JUMP v3b2(0x519b)

    Begin block 0x519b
    prev=[0x8a0], succ=[]
    =================================
    0x519c: v519c(0x40) = CONST 
    0x519f: v519f = MLOAD v519c(0x40)
    0x51a0: v51a0(0x1) = CONST 
    0x51a2: v51a2(0xa0) = CONST 
    0x51a4: v51a4(0x2) = CONST 
    0x51a6: v51a6(0x10000000000000000000000000000000000000000) = EXP v51a4(0x2), v51a2(0xa0)
    0x51a7: v51a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51a6(0x10000000000000000000000000000000000000000), v51a0(0x1)
    0x51aa: v51aa = AND v8ac, v51a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x51ac: MSTORE v519f, v51aa
    0x51ad: v51ad = MLOAD v519c(0x40)
    0x51b1: v51b1 = SUB v519f, v51ad
    0x51b2: v51b2(0x20) = CONST 
    0x51b4: v51b4 = ADD v51b2(0x20), v51b1
    0x51b6: RETURN v51ad, v51b4

}

function transferOwnership(address)() public {
    Begin block 0x3b9
    prev=[], succ=[0x3c1, 0x3c5]
    =================================
    0x3ba: v3ba = CALLVALUE 
    0x3bc: v3bc = ISZERO v3ba
    0x3bd: v3bd(0x3c5) = CONST 
    0x3c0: JUMPI v3bd(0x3c5), v3bc

    Begin block 0x3c1
    prev=[0x3b9], succ=[]
    =================================
    0x3c1: v3c1(0x0) = CONST 
    0x3c4: REVERT v3c1(0x0), v3c1(0x0)

    Begin block 0x3c5
    prev=[0x3b9], succ=[0x3d8, 0x3dc]
    =================================
    0x3c7: v3c7(0x51d6) = CONST 
    0x3ca: v3ca(0x4) = CONST 
    0x3cd: v3cd = CALLDATASIZE 
    0x3ce: v3ce = SUB v3cd, v3ca(0x4)
    0x3cf: v3cf(0x20) = CONST 
    0x3d2: v3d2 = LT v3ce, v3cf(0x20)
    0x3d3: v3d3 = ISZERO v3d2
    0x3d4: v3d4(0x3dc) = CONST 
    0x3d7: JUMPI v3d4(0x3dc), v3d3

    Begin block 0x3d8
    prev=[0x3c5], succ=[]
    =================================
    0x3d8: v3d8(0x0) = CONST 
    0x3db: REVERT v3d8(0x0), v3d8(0x0)

    Begin block 0x3dc
    prev=[0x3c5], succ=[0x8af]
    =================================
    0x3de: v3de = CALLDATALOAD v3ca(0x4)
    0x3df: v3df(0x1) = CONST 
    0x3e1: v3e1(0xa0) = CONST 
    0x3e3: v3e3(0x2) = CONST 
    0x3e5: v3e5(0x10000000000000000000000000000000000000000) = EXP v3e3(0x2), v3e1(0xa0)
    0x3e6: v3e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e5(0x10000000000000000000000000000000000000000), v3df(0x1)
    0x3e7: v3e7 = AND v3e6(0xffffffffffffffffffffffffffffffffffffffff), v3de
    0x3e8: v3e8(0x8af) = CONST 
    0x3eb: JUMP v3e8(0x8af)

    Begin block 0x8af
    prev=[0x3dc], succ=[0x8c2, 0x8c6]
    =================================
    0x8b0: v8b0(0x0) = CONST 
    0x8b2: v8b2 = SLOAD v8b0(0x0)
    0x8b3: v8b3(0x1) = CONST 
    0x8b5: v8b5(0xa0) = CONST 
    0x8b7: v8b7(0x2) = CONST 
    0x8b9: v8b9(0x10000000000000000000000000000000000000000) = EXP v8b7(0x2), v8b5(0xa0)
    0x8ba: v8ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b9(0x10000000000000000000000000000000000000000), v8b3(0x1)
    0x8bb: v8bb = AND v8ba(0xffffffffffffffffffffffffffffffffffffffff), v8b2
    0x8bc: v8bc = CALLER 
    0x8bd: v8bd = EQ v8bc, v8bb
    0x8be: v8be(0x8c6) = CONST 
    0x8c1: JUMPI v8be(0x8c6), v8bd

    Begin block 0x8c2
    prev=[0x8af], succ=[]
    =================================
    0x8c2: v8c2(0x0) = CONST 
    0x8c5: REVERT v8c2(0x0), v8c2(0x0)

    Begin block 0x8c6
    prev=[0x8af], succ=[0x51d6]
    =================================
    0x8c7: v8c7(0x1) = CONST 
    0x8ca: v8ca = SLOAD v8c7(0x1)
    0x8cb: v8cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e0: v8e0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e1: v8e1 = AND v8e0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v8ca
    0x8e2: v8e2(0x1) = CONST 
    0x8e4: v8e4(0xa0) = CONST 
    0x8e6: v8e6(0x2) = CONST 
    0x8e8: v8e8(0x10000000000000000000000000000000000000000) = EXP v8e6(0x2), v8e4(0xa0)
    0x8e9: v8e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e8(0x10000000000000000000000000000000000000000), v8e2(0x1)
    0x8ed: v8ed = AND v8e9(0xffffffffffffffffffffffffffffffffffffffff), v3e7
    0x8f1: v8f1 = OR v8ed, v8e1
    0x8f3: SSTORE v8c7(0x1), v8f1
    0x8f4: JUMP v3c7(0x51d6)

    Begin block 0x51d6
    prev=[0x8c6], succ=[]
    =================================
    0x51d7: STOP 

}

function 0x3ec(v3ecarg0, v3ecarg1) private {
    Begin block 0x3ec
    prev=[], succ=[0x3f7, 0x3fb]
    =================================
    0x3ed: v3ed(0x4) = CONST 
    0x3ef: v3ef = SLOAD v3ed(0x4)
    0x3f0: v3f0 = CALLVALUE 
    0x3f1: v3f1 = LT v3f0, v3ef
    0x3f2: v3f2 = ISZERO v3f1
    0x3f3: v3f3(0x3fb) = CONST 
    0x3f6: JUMPI v3f3(0x3fb), v3f2

    Begin block 0x3f7
    prev=[0x3ec], succ=[]
    =================================
    0x3f7: v3f7(0x0) = CONST 
    0x3fa: REVERT v3f7(0x0), v3f7(0x0)

    Begin block 0x3fb
    prev=[0x3ec], succ=[0x51f7]
    =================================
    0x3fc: v3fc(0x0) = CONST 
    0x3fe: v3fe(0x424) = CONST 
    0x401: v401(0x6) = CONST 
    0x403: v403 = SLOAD v401(0x6)
    0x404: v404(0x51f7) = CONST 
    0x407: v407(0x5) = CONST 
    0x409: v409 = SLOAD v407(0x5)
    0x40a: v40a = TIMESTAMP 
    0x40b: v40b(0x8f5) = CONST 
    0x411: v411(0xffffffff) = CONST 
    0x416: v416(0x8f5) = AND v411(0xffffffff), v40b(0x8f5)
    0x417: v417_0 = CALLPRIVATE v416(0x8f5), v409, v40a, v404(0x51f7)

    Begin block 0x51f7
    prev=[0x3fb], succ=[0x424]
    =================================
    0x51f9: v51f9(0xffffffff) = CONST 
    0x51fe: v51fe(0x907) = CONST 
    0x5201: v5201(0x907) = AND v51fe(0x907), v51f9(0xffffffff)
    0x5202: v5202_0 = CALLPRIVATE v5201(0x907), v403, v417_0, v3fe(0x424)

    Begin block 0x424
    prev=[0x51f7], succ=[0x5222]
    =================================
    0x427: v427 = CALLVALUE 
    0x428: v428(0x0) = CONST 
    0x42a: v42a(0x43f) = CONST 
    0x42d: v42d(0x64) = CONST 
    0x42f: v42f(0x5222) = CONST 
    0x433: v433(0x14) = CONST 
    0x435: v435(0xffffffff) = CONST 
    0x43a: v43a(0x91e) = CONST 
    0x43d: v43d(0x91e) = AND v43a(0x91e), v435(0xffffffff)
    0x43e: v43e_0 = CALLPRIVATE v43d(0x91e), v433(0x14), v427, v42f(0x5222)

    Begin block 0x5222
    prev=[0x424], succ=[0x43f]
    =================================
    0x5224: v5224(0xffffffff) = CONST 
    0x5229: v5229(0x907) = CONST 
    0x522c: v522c(0x907) = AND v5229(0x907), v5224(0xffffffff)
    0x522d: v522d_0 = CALLPRIVATE v522c(0x907), v42d(0x64), v43e_0, v42a(0x43f)

    Begin block 0x43f
    prev=[0x5222], succ=[0x524d]
    =================================
    0x442: v442(0x0) = CONST 
    0x444: v444(0x459) = CONST 
    0x447: v447(0x64) = CONST 
    0x449: v449(0x524d) = CONST 
    0x44d: v44d(0xf) = CONST 
    0x44f: v44f(0xffffffff) = CONST 
    0x454: v454(0x91e) = CONST 
    0x457: v457(0x91e) = AND v454(0x91e), v44f(0xffffffff)
    0x458: v458_0 = CALLPRIVATE v457(0x91e), v44d(0xf), v427, v449(0x524d)

    Begin block 0x524d
    prev=[0x43f], succ=[0x459]
    =================================
    0x524f: v524f(0xffffffff) = CONST 
    0x5254: v5254(0x907) = CONST 
    0x5257: v5257(0x907) = AND v5254(0x907), v524f(0xffffffff)
    0x5258: v5258_0 = CALLPRIVATE v5257(0x907), v447(0x64), v458_0, v444(0x459)

    Begin block 0x459
    prev=[0x524d], succ=[0x5278]
    =================================
    0x45c: v45c(0x0) = CONST 
    0x45e: v45e(0x473) = CONST 
    0x461: v461(0x64) = CONST 
    0x463: v463(0x5278) = CONST 
    0x467: v467(0xf) = CONST 
    0x469: v469(0xffffffff) = CONST 
    0x46e: v46e(0x91e) = CONST 
    0x471: v471(0x91e) = AND v46e(0x91e), v469(0xffffffff)
    0x472: v472_0 = CALLPRIVATE v471(0x91e), v467(0xf), v427, v463(0x5278)

    Begin block 0x5278
    prev=[0x459], succ=[0x473]
    =================================
    0x527a: v527a(0xffffffff) = CONST 
    0x527f: v527f(0x907) = CONST 
    0x5282: v5282(0x907) = AND v527f(0x907), v527a(0xffffffff)
    0x5283: v5283_0 = CALLPRIVATE v5282(0x907), v461(0x64), v472_0, v45e(0x473)

    Begin block 0x473
    prev=[0x5278], succ=[0x542d]
    =================================
    0x474: v474(0x0) = CONST 
    0x478: MSTORE v474(0x0), v5202_0
    0x479: v479(0x2) = CONST 
    0x47b: v47b(0x20) = CONST 
    0x47f: MSTORE v47b(0x20), v479(0x2)
    0x480: v480(0x40) = CONST 
    0x484: v484 = SHA3 v474(0x0), v480(0x40)
    0x486: v486 = SLOAD v484
    0x487: v487(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49c: v49c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v487(0xffffffffffffffffffffffffffffffffffffffff)
    0x49d: v49d = AND v49c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v486
    0x49e: v49e(0x1) = CONST 
    0x4a0: v4a0(0xa0) = CONST 
    0x4a2: v4a2(0x2) = CONST 
    0x4a4: v4a4(0x10000000000000000000000000000000000000000) = EXP v4a2(0x2), v4a0(0xa0)
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a4(0x10000000000000000000000000000000000000000), v49e(0x1)
    0x4a7: v4a7 = AND v3ecarg0, v4a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a8: v4a8 = OR v4a7, v49d
    0x4aa: SSTORE v484, v4a8
    0x4ab: v4ab(0x3) = CONST 
    0x4af: MSTORE v47b(0x20), v4ab(0x3)
    0x4b1: v4b1 = SHA3 v474(0x0), v480(0x40)
    0x4b2: v4b2 = SLOAD v4b1
    0x4b6: v4b6(0x4d9) = CONST 
    0x4bc: v4bc(0x52a3) = CONST 
    0x4c9: v4c9(0x94d) = CONST 
    0x4cc: v4cc_0 = CALLPRIVATE v4c9(0x94d), v427, v4b2, v1d24(0x542d)
    0x1324: v1324(0x5458) = CONST 
    0x1d24: v1d24(0x542d) = CONST 

    Begin block 0x542d
    prev=[0x473], succ=[0x5458]
    =================================
    0x542f: v542f(0xffffffff) = CONST 
    0x5434: v5434(0x8f5) = CONST 
    0x5437: v5437(0x8f5) = AND v5434(0x8f5), v542f(0xffffffff)
    0x5438: v5438_0 = CALLPRIVATE v5437(0x8f5), v522d_0, v4cc_0, v1324(0x5458)

    Begin block 0x5458
    prev=[0x542d], succ=[0x52a3]
    =================================
    0x545a: v545a(0xffffffff) = CONST 
    0x545f: v545f(0x8f5) = CONST 
    0x5462: v5462(0x8f5) = AND v545f(0x8f5), v545a(0xffffffff)
    0x5463: v5463_0 = CALLPRIVATE v5462(0x8f5), v5258_0, v5438_0, v4bc(0x52a3)

    Begin block 0x52a3
    prev=[0x5458], succ=[0x4d9]
    =================================
    0x52a5: v52a5(0xffffffff) = CONST 
    0x52aa: v52aa(0x8f5) = CONST 
    0x52ad: v52ad(0x8f5) = AND v52aa(0x8f5), v52a5(0xffffffff)
    0x52ae: v52ae_0 = CALLPRIVATE v52ad(0x8f5), v5283_0, v5463_0, v4b6(0x4d9)

    Begin block 0x4d9
    prev=[0x52a3], succ=[0x504]
    =================================
    0x4da: v4da(0x0) = CONST 
    0x4de: MSTORE v4da(0x0), v5202_0
    0x4df: v4df(0x3) = CONST 
    0x4e1: v4e1(0x20) = CONST 
    0x4e5: MSTORE v4e1(0x20), v4df(0x3)
    0x4e6: v4e6(0x40) = CONST 
    0x4e9: v4e9 = SHA3 v4da(0x0), v4e6(0x40)
    0x4ed: SSTORE v4e9, v52ae_0
    0x4ee: v4ee(0x521) = CONST 
    0x4f4: v4f4(0x504) = CONST 
    0x4f8: v4f8(0x1) = CONST 
    0x4fa: v4fa(0xffffffff) = CONST 
    0x4ff: v4ff(0x94d) = CONST 
    0x502: v502(0x94d) = AND v4ff(0x94d), v4fa(0xffffffff)
    0x503: v503_0 = CALLPRIVATE v502(0x94d), v4f8(0x1), v5202_0, v4f4(0x504)

    Begin block 0x504
    prev=[0x4d9], succ=[0x521]
    =================================
    0x506: MSTORE v4da(0x0), v503_0
    0x507: v507(0x20) = CONST 
    0x509: v509 = ADD v507(0x20), v4da(0x0)
    0x50c: MSTORE v509, v4df(0x3)
    0x50d: v50d(0x20) = CONST 
    0x50f: v50f = ADD v50d(0x20), v509
    0x510: v510(0x0) = CONST 
    0x512: v512 = SHA3 v510(0x0), v50f
    0x513: v513 = SLOAD v512
    0x514: v514(0x94d) = CONST 
    0x51a: v51a(0xffffffff) = CONST 
    0x51f: v51f(0x94d) = AND v51a(0xffffffff), v514(0x94d)
    0x520: v520_0 = CALLPRIVATE v51f(0x94d), v5258_0, v513, v4ee(0x521)

    Begin block 0x521
    prev=[0x504], succ=[0x536]
    =================================
    0x522: v522(0x3) = CONST 
    0x524: v524(0x0) = CONST 
    0x526: v526(0x536) = CONST 
    0x52a: v52a(0x1) = CONST 
    0x52c: v52c(0xffffffff) = CONST 
    0x531: v531(0x94d) = CONST 
    0x534: v534(0x94d) = AND v531(0x94d), v52c(0xffffffff)
    0x535: v535_0 = CALLPRIVATE v534(0x94d), v52a(0x1), v5202_0, v526(0x536)

    Begin block 0x536
    prev=[0x521], succ=[0x57c, 0x585]
    =================================
    0x538: MSTORE v524(0x0), v535_0
    0x539: v539(0x20) = CONST 
    0x53c: v53c = ADD v524(0x0), v539(0x20)
    0x540: MSTORE v53c, v522(0x3)
    0x541: v541(0x40) = CONST 
    0x545: v545 = ADD v541(0x40), v524(0x0)
    0x546: v546(0x0) = CONST 
    0x54a: v54a = SHA3 v546(0x0), v545
    0x54e: SSTORE v54a, v520_0
    0x54f: v54f(0x8) = CONST 
    0x551: v551 = SLOAD v54f(0x8)
    0x553: v553 = MLOAD v541(0x40)
    0x554: v554(0x1) = CONST 
    0x556: v556(0xa0) = CONST 
    0x558: v558(0x2) = CONST 
    0x55a: v55a(0x10000000000000000000000000000000000000000) = EXP v558(0x2), v556(0xa0)
    0x55b: v55b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55a(0x10000000000000000000000000000000000000000), v554(0x1)
    0x55e: v55e = AND v551, v55b(0xffffffffffffffffffffffffffffffffffffffff)
    0x561: v561 = ISZERO v5283_0
    0x562: v562(0x8fc) = CONST 
    0x565: v565 = MUL v562(0x8fc), v561
    0x56f: v56f = CALL v565, v55e, v5283_0, v553, v546(0x0), v553, v546(0x0)
    0x575: v575 = ISZERO v56f
    0x577: v577 = ISZERO v575
    0x578: v578(0x585) = CONST 
    0x57b: JUMPI v578(0x585), v577

    Begin block 0x57c
    prev=[0x536], succ=[]
    =================================
    0x57c: v57c = RETURNDATASIZE 
    0x57d: v57d(0x0) = CONST 
    0x580: RETURNDATACOPY v57d(0x0), v57d(0x0), v57c
    0x581: v581 = RETURNDATASIZE 
    0x582: v582(0x0) = CONST 
    0x584: REVERT v582(0x0), v581

    Begin block 0x585
    prev=[0x536], succ=[0x5b7, 0x5c0]
    =================================
    0x587: v587(0x7) = CONST 
    0x589: v589 = SLOAD v587(0x7)
    0x58a: v58a(0x40) = CONST 
    0x58c: v58c = MLOAD v58a(0x40)
    0x58d: v58d(0x1) = CONST 
    0x58f: v58f(0xa0) = CONST 
    0x591: v591(0x2) = CONST 
    0x593: v593(0x10000000000000000000000000000000000000000) = EXP v591(0x2), v58f(0xa0)
    0x594: v594(0xffffffffffffffffffffffffffffffffffffffff) = SUB v593(0x10000000000000000000000000000000000000000), v58d(0x1)
    0x597: v597 = AND v589, v594(0xffffffffffffffffffffffffffffffffffffffff)
    0x59a: v59a = ISZERO v522d_0
    0x59b: v59b(0x8fc) = CONST 
    0x59e: v59e = MUL v59b(0x8fc), v59a
    0x5a2: v5a2(0x0) = CONST 
    0x5aa: v5aa = CALL v59e, v597, v522d_0, v58c, v5a2(0x0), v58c, v5a2(0x0)
    0x5b0: v5b0 = ISZERO v5aa
    0x5b2: v5b2 = ISZERO v5b0
    0x5b3: v5b3(0x5c0) = CONST 
    0x5b6: JUMPI v5b3(0x5c0), v5b2

    Begin block 0x5b7
    prev=[0x585], succ=[]
    =================================
    0x5b7: v5b7 = RETURNDATASIZE 
    0x5b8: v5b8(0x0) = CONST 
    0x5bb: RETURNDATACOPY v5b8(0x0), v5b8(0x0), v5b7
    0x5bc: v5bc = RETURNDATASIZE 
    0x5bd: v5bd(0x0) = CONST 
    0x5bf: REVERT v5bd(0x0), v5bc

    Begin block 0x5c0
    prev=[0x585], succ=[]
    =================================
    0x5c8: RETURNPRIVATE v3ecarg1

}

function 0x5c9(v5c9arg0, v5c9arg1) private {
    Begin block 0x5c9
    prev=[], succ=[0x52ce]
    =================================
    0x5ca: v5ca(0x5e4) = CONST 
    0x5cd: v5cd(0x6) = CONST 
    0x5cf: v5cf = SLOAD v5cd(0x6)
    0x5d0: v5d0(0x52ce) = CONST 
    0x5d3: v5d3(0x5) = CONST 
    0x5d5: v5d5 = SLOAD v5d3(0x5)
    0x5d6: v5d6 = TIMESTAMP 
    0x5d7: v5d7(0x8f5) = CONST 
    0x5dd: v5dd(0xffffffff) = CONST 
    0x5e2: v5e2(0x8f5) = AND v5dd(0xffffffff), v5d7(0x8f5)
    0x5e3: v5e3_0 = CALLPRIVATE v5e2(0x8f5), v5d5, v5d6, v5d0(0x52ce)

    Begin block 0x52ce
    prev=[0x5c9], succ=[0x5e4]
    =================================
    0x52d0: v52d0(0xffffffff) = CONST 
    0x52d5: v52d5(0x907) = CONST 
    0x52d8: v52d8(0x907) = AND v52d5(0x907), v52d0(0xffffffff)
    0x52d9: v52d9_0 = CALLPRIVATE v52d8(0x907), v5cf, v5e3_0, v5ca(0x5e4)

    Begin block 0x5e4
    prev=[0x52ce], succ=[0x5eb, 0x5ef]
    =================================
    0x5e6: v5e6 = LT v5c9arg0, v52d9_0
    0x5e7: v5e7(0x5ef) = CONST 
    0x5ea: JUMPI v5e7(0x5ef), v5e6

    Begin block 0x5eb
    prev=[0x5e4], succ=[]
    =================================
    0x5eb: v5eb(0x0) = CONST 
    0x5ee: REVERT v5eb(0x0), v5eb(0x0)

    Begin block 0x5ef
    prev=[0x5e4], succ=[0x5f8]
    =================================
    0x5f0: v5f0(0x5f8) = CONST 
    0x5f4: v5f4(0x668) = CONST 
    0x5f7: v5f7_0 = CALLPRIVATE v5f4(0x668), v5c9arg0, v5f0(0x5f8)

    Begin block 0x5f8
    prev=[0x5ef], succ=[0x608, 0x60c]
    =================================
    0x5f9: v5f9(0x1) = CONST 
    0x5fb: v5fb(0xa0) = CONST 
    0x5fd: v5fd(0x2) = CONST 
    0x5ff: v5ff(0x10000000000000000000000000000000000000000) = EXP v5fd(0x2), v5fb(0xa0)
    0x600: v600(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ff(0x10000000000000000000000000000000000000000), v5f9(0x1)
    0x601: v601 = AND v600(0xffffffffffffffffffffffffffffffffffffffff), v5f7_0
    0x602: v602 = CALLER 
    0x603: v603 = EQ v602, v601
    0x604: v604(0x60c) = CONST 
    0x607: JUMPI v604(0x60c), v603

    Begin block 0x608
    prev=[0x5f8], succ=[]
    =================================
    0x608: v608(0x0) = CONST 
    0x60b: REVERT v608(0x0), v608(0x0)

    Begin block 0x60c
    prev=[0x5f8], succ=[0x645, 0x64e]
    =================================
    0x60d: v60d(0x0) = CONST 
    0x611: MSTORE v60d(0x0), v5c9arg0
    0x612: v612(0x3) = CONST 
    0x614: v614(0x20) = CONST 
    0x616: MSTORE v614(0x20), v612(0x3)
    0x617: v617(0x40) = CONST 
    0x61b: v61b = SHA3 v60d(0x0), v617(0x40)
    0x61d: v61d = SLOAD v61b
    0x621: SSTORE v61b, v60d(0x0)
    0x623: v623 = MLOAD v617(0x40)
    0x626: v626 = CALLER 
    0x629: v629 = ISZERO v61d
    0x62a: v62a(0x8fc) = CONST 
    0x62d: v62d = MUL v62a(0x8fc), v629
    0x638: v638 = CALL v62d, v626, v61d, v623, v60d(0x0), v623, v60d(0x0)
    0x63e: v63e = ISZERO v638
    0x640: v640 = ISZERO v63e
    0x641: v641(0x64e) = CONST 
    0x644: JUMPI v641(0x64e), v640

    Begin block 0x645
    prev=[0x60c], succ=[]
    =================================
    0x645: v645 = RETURNDATASIZE 
    0x646: v646(0x0) = CONST 
    0x649: RETURNDATACOPY v646(0x0), v646(0x0), v645
    0x64a: v64a = RETURNDATASIZE 
    0x64b: v64b(0x0) = CONST 
    0x64d: REVERT v64b(0x0), v64a

    Begin block 0x64e
    prev=[0x60c], succ=[]
    =================================
    0x652: RETURNPRIVATE v5c9arg1

}

function 0x653(v653arg0, v653arg1) private {
    Begin block 0x653
    prev=[], succ=[0x5483]
    =================================
    0x654: v654(0x0) = CONST 
    0x658: MSTORE v654(0x0), v653arg0
    0x659: v659(0x3) = CONST 
    0x65b: v65b(0x20) = CONST 
    0x65d: MSTORE v65b(0x20), v659(0x3)
    0x65e: v65e(0x40) = CONST 
    0x661: v661 = SHA3 v654(0x0), v65e(0x40)
    0x662: v662 = SLOAD v661
    0x2724: v2724(0x5483) = CONST 
    0x2744: JUMP v2724(0x5483)

    Begin block 0x5483
    prev=[0x653], succ=[]
    =================================
    0x5487: RETURNPRIVATE v653arg1, v662

}

function 0x668(v668arg0, v668arg1) private {
    Begin block 0x668
    prev=[], succ=[0x686, 0x6a3]
    =================================
    0x669: v669(0x0) = CONST 
    0x66d: MSTORE v669(0x0), v668arg0
    0x66e: v66e(0x2) = CONST 
    0x670: v670(0x20) = CONST 
    0x672: MSTORE v670(0x20), v66e(0x2)
    0x673: v673(0x40) = CONST 
    0x676: v676 = SHA3 v669(0x0), v673(0x40)
    0x677: v677 = SLOAD v676
    0x678: v678(0x1) = CONST 
    0x67a: v67a(0xa0) = CONST 
    0x67c: v67c(0x2) = CONST 
    0x67e: v67e(0x10000000000000000000000000000000000000000) = EXP v67c(0x2), v67a(0xa0)
    0x67f: v67f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v67e(0x10000000000000000000000000000000000000000), v678(0x1)
    0x680: v680 = AND v67f(0xffffffffffffffffffffffffffffffffffffffff), v677
    0x681: v681 = ISZERO v680
    0x682: v682(0x6a3) = CONST 
    0x685: JUMPI v682(0x6a3), v681

    Begin block 0x686
    prev=[0x668], succ=[0x52f9]
    =================================
    0x687: v687(0x0) = CONST 
    0x68b: MSTORE v687(0x0), v668arg0
    0x68c: v68c(0x2) = CONST 
    0x68e: v68e(0x20) = CONST 
    0x690: MSTORE v68e(0x20), v68c(0x2)
    0x691: v691(0x40) = CONST 
    0x694: v694 = SHA3 v687(0x0), v691(0x40)
    0x695: v695 = SLOAD v694
    0x696: v696(0x1) = CONST 
    0x698: v698(0xa0) = CONST 
    0x69a: v69a(0x2) = CONST 
    0x69c: v69c(0x10000000000000000000000000000000000000000) = EXP v69a(0x2), v698(0xa0)
    0x69d: v69d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69c(0x10000000000000000000000000000000000000000), v696(0x1)
    0x69e: v69e = AND v69d(0xffffffffffffffffffffffffffffffffffffffff), v695
    0x69f: v69f(0x52f9) = CONST 
    0x6a2: JUMP v69f(0x52f9)

    Begin block 0x52f9
    prev=[0x686], succ=[]
    =================================
    0x52fd: RETURNPRIVATE v668arg1, v69e

    Begin block 0x6a3
    prev=[0x668], succ=[0x531d]
    =================================
    0x6a5: v6a5(0x0) = CONST 
    0x6a7: v6a7 = SLOAD v6a5(0x0)
    0x6a8: v6a8(0x1) = CONST 
    0x6aa: v6aa(0xa0) = CONST 
    0x6ac: v6ac(0x2) = CONST 
    0x6ae: v6ae(0x10000000000000000000000000000000000000000) = EXP v6ac(0x2), v6aa(0xa0)
    0x6af: v6af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ae(0x10000000000000000000000000000000000000000), v6a8(0x1)
    0x6b0: v6b0 = AND v6af(0xffffffffffffffffffffffffffffffffffffffff), v6a7
    0x6b1: v6b1(0x531d) = CONST 
    0x6b4: JUMP v6b1(0x531d)

    Begin block 0x531d
    prev=[0x6a3], succ=[]
    =================================
    0x5321: RETURNPRIVATE v668arg1, v6b0

}

function 0x789(v789arg0, v789arg1) private {
    Begin block 0x789
    prev=[], succ=[0x5366]
    =================================
    0x78a: v78a(0x0) = CONST 
    0x78c: v78c(0x5341) = CONST 
    0x78f: v78f(0x6) = CONST 
    0x791: v791 = SLOAD v78f(0x6)
    0x792: v792(0x5366) = CONST 
    0x795: v795(0x5) = CONST 
    0x797: v797 = SLOAD v795(0x5)
    0x799: v799(0x8f5) = CONST 
    0x79f: v79f(0xffffffff) = CONST 
    0x7a4: v7a4(0x8f5) = AND v79f(0xffffffff), v799(0x8f5)
    0x7a5: v7a5_0 = CALLPRIVATE v7a4(0x8f5), v797, v789arg0, v792(0x5366)

    Begin block 0x5366
    prev=[0x789], succ=[0x5341]
    =================================
    0x5368: v5368(0xffffffff) = CONST 
    0x536d: v536d(0x907) = CONST 
    0x5370: v5370(0x907) = AND v536d(0x907), v5368(0xffffffff)
    0x5371: v5371_0 = CALLPRIVATE v5370(0x907), v791, v7a5_0, v78c(0x5341)

    Begin block 0x5341
    prev=[0x5366], succ=[]
    =================================
    0x5346: RETURNPRIVATE v789arg1, v5371_0

}

function 0x838(v838arg0) private {
    Begin block 0x838
    prev=[], succ=[0x5391]
    =================================
    0x839: v839(0x0) = CONST 
    0x83b: v83b(0x855) = CONST 
    0x83e: v83e(0x6) = CONST 
    0x840: v840 = SLOAD v83e(0x6)
    0x841: v841(0x5391) = CONST 
    0x844: v844(0x5) = CONST 
    0x846: v846 = SLOAD v844(0x5)
    0x847: v847 = TIMESTAMP 
    0x848: v848(0x8f5) = CONST 
    0x84e: v84e(0xffffffff) = CONST 
    0x853: v853(0x8f5) = AND v84e(0xffffffff), v848(0x8f5)
    0x854: v854_0 = CALLPRIVATE v853(0x8f5), v846, v847, v841(0x5391)

    Begin block 0x5391
    prev=[0x838], succ=[0x855]
    =================================
    0x5393: v5393(0xffffffff) = CONST 
    0x5398: v5398(0x907) = CONST 
    0x539b: v539b(0x907) = AND v5398(0x907), v5393(0xffffffff)
    0x539c: v539c_0 = CALLPRIVATE v539b(0x907), v840, v854_0, v83b(0x855)

    Begin block 0x855
    prev=[0x5391], succ=[]
    =================================
    0x859: RETURNPRIVATE v838arg0, v539c_0

}

function 0x8f5(v8f5arg0, v8f5arg1, v8f5arg2) private {
    Begin block 0x8f5
    prev=[], succ=[0x900, 0x901]
    =================================
    0x8f6: v8f6(0x0) = CONST 
    0x8fa: v8fa = GT v8f5arg0, v8f5arg1
    0x8fb: v8fb = ISZERO v8fa
    0x8fc: v8fc(0x901) = CONST 
    0x8ff: JUMPI v8fc(0x901), v8fb

    Begin block 0x900
    prev=[0x8f5], succ=[]
    =================================
    0x900: THROW 

    Begin block 0x901
    prev=[0x8f5], succ=[]
    =================================
    0x904: v904 = SUB v8f5arg1, v8f5arg0
    0x906: RETURNPRIVATE v8f5arg2, v904

}

function 0x907(v907arg0, v907arg1, v907arg2) private {
    Begin block 0x907
    prev=[], succ=[0x914, 0x915]
    =================================
    0x908: v908(0x0) = CONST 
    0x90e: v90e = ISZERO v907arg0
    0x90f: v90f = ISZERO v90e
    0x910: v910(0x915) = CONST 
    0x913: JUMPI v910(0x915), v90f

    Begin block 0x914
    prev=[0x907], succ=[]
    =================================
    0x914: THROW 

    Begin block 0x915
    prev=[0x907], succ=[]
    =================================
    0x916: v916 = DIV v907arg1, v907arg0
    0x91d: RETURNPRIVATE v907arg2, v916

}

function 0x91e(v91earg0, v91earg1, v91earg2) private {
    Begin block 0x91e
    prev=[], succ=[0x928, 0x92f]
    =================================
    0x91f: v91f(0x0) = CONST 
    0x922: v922 = ISZERO v91earg1
    0x923: v923 = ISZERO v922
    0x924: v924(0x92f) = CONST 
    0x927: JUMPI v924(0x92f), v923

    Begin block 0x928
    prev=[0x91e], succ=[0x53bc]
    =================================
    0x929: v929(0x0) = CONST 
    0x92b: v92b(0x53bc) = CONST 
    0x92e: JUMP v92b(0x53bc)

    Begin block 0x53bc
    prev=[0x928], succ=[]
    =================================
    0x53c1: RETURNPRIVATE v91earg2, v929(0x0)

    Begin block 0x92f
    prev=[0x91e], succ=[0x93d, 0x93e]
    =================================
    0x932: v932 = MUL v91earg0, v91earg1
    0x937: v937 = ISZERO v91earg1
    0x938: v938 = ISZERO v937
    0x939: v939(0x93e) = CONST 
    0x93c: JUMPI v939(0x93e), v938

    Begin block 0x93d
    prev=[0x92f], succ=[]
    =================================
    0x93d: THROW 

    Begin block 0x93e
    prev=[0x92f], succ=[0x945, 0x53e1]
    =================================
    0x93f: v93f = DIV v932, v91earg1
    0x940: v940 = EQ v93f, v91earg0
    0x941: v941(0x53e1) = CONST 
    0x944: JUMPI v941(0x53e1), v940

    Begin block 0x945
    prev=[0x93e], succ=[]
    =================================
    0x945: THROW 

    Begin block 0x53e1
    prev=[0x93e], succ=[]
    =================================
    0x53e7: RETURNPRIVATE v91earg2, v932

}

function 0x94d(v94darg0, v94darg1, v94darg2) private {
    Begin block 0x94d
    prev=[], succ=[0x95b, 0x5407]
    =================================
    0x94e: v94e(0x0) = CONST 
    0x952: v952 = ADD v94darg0, v94darg1
    0x955: v955 = LT v952, v94darg1
    0x956: v956 = ISZERO v955
    0x957: v957(0x5407) = CONST 
    0x95a: JUMPI v957(0x5407), v956

    Begin block 0x95b
    prev=[0x94d], succ=[]
    =================================
    0x95b: THROW 

    Begin block 0x5407
    prev=[0x94d], succ=[]
    =================================
    0x540d: RETURNPRIVATE v94darg2, v952

}

