// ---- Gigahorse recovered facts ----
// Contract: b05_contract_143
// Public functions (9):
//   burn(uint256,uint256,uint256)  [0x5a10028]
//   destErc20()  [0x7becd54a]
//   destroy()  [0x83197ef0]
//   destroyAndSend(address)  [0xf5074f41]
//   fallback()  [0x00000000]
//   kyberContract()  [0x2aed1390]
//   owner()  [0x8da5cb5b]
//   setKyberNetworkContract(address)  [0xabd188a8]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// Access-guarded functions (4):
//   destroy() guarded by stor0x0_0_19 [owner/access-guarded]
//   destroyAndSend(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setKyberNetworkContract(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x14b4c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xa14c: va14c(0x14b4c) = CONST 
    0xa16c: JUMPI va14c(0x14b4c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xfb4c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5a10028) = CONST 
    0x3b: v3b = EQ v34, v35(0x5a10028)
    0xab4c: vab4c(0xfb4c) = CONST 
    0xab6c: JUMPI vab4c(0xfb4c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x1054c]
    =================================
    0x41: v41(0x2aed1390) = CONST 
    0x46: v46 = EQ v41(0x2aed1390), v34
    0xb54c: vb54c(0x1054c) = CONST 
    0xb56c: JUMPI vb54c(0x1054c), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x10f4c]
    =================================
    0x4c: v4c(0x7becd54a) = CONST 
    0x51: v51 = EQ v4c(0x7becd54a), v34
    0xbf4c: vbf4c(0x10f4c) = CONST 
    0xbf6c: JUMPI vbf4c(0x10f4c), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x1194c]
    =================================
    0x57: v57(0x83197ef0) = CONST 
    0x5c: v5c = EQ v57(0x83197ef0), v34
    0xc94c: vc94c(0x1194c) = CONST 
    0xc96c: JUMPI vc94c(0x1194c), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x1234c]
    =================================
    0x62: v62(0x8da5cb5b) = CONST 
    0x67: v67 = EQ v62(0x8da5cb5b), v34
    0xd34c: vd34c(0x1234c) = CONST 
    0xd36c: JUMPI vd34c(0x1234c), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x12d4c]
    =================================
    0x6d: v6d(0xabd188a8) = CONST 
    0x72: v72 = EQ v6d(0xabd188a8), v34
    0xdd4c: vdd4c(0x12d4c) = CONST 
    0xdd6c: JUMPI vdd4c(0x12d4c), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1374c]
    =================================
    0x78: v78(0xf2fde38b) = CONST 
    0x7d: v7d = EQ v78(0xf2fde38b), v34
    0xe74c: ve74c(0x1374c) = CONST 
    0xe76c: JUMPI ve74c(0x1374c), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1414c]
    =================================
    0x83: v83(0xf5074f41) = CONST 
    0x88: v88 = EQ v83(0xf5074f41), v34
    0xf14c: vf14c(0x1414c) = CONST 
    0xf16c: JUMPI vf14c(0x1414c), v88

    Begin block 0x8d
    prev=[0x82], succ=[]
    =================================
    0x8e: STOP 

    Begin block 0x1414c
    prev=[0x82], succ=[]
    =================================
    0x1416c: v1416c(0x171) = CONST 
    0x1418c: CALLPRIVATE v1416c(0x171)

    Begin block 0x1374c
    prev=[0x77], succ=[]
    =================================
    0x1376c: v1376c(0x150) = CONST 
    0x1378c: CALLPRIVATE v1376c(0x150)

    Begin block 0x12d4c
    prev=[0x6c], succ=[]
    =================================
    0x12d6c: v12d6c(0x12f) = CONST 
    0x12d8c: CALLPRIVATE v12d6c(0x12f)

    Begin block 0x1234c
    prev=[0x61], succ=[]
    =================================
    0x1236c: v1236c(0x11a) = CONST 
    0x1238c: CALLPRIVATE v1236c(0x11a)

    Begin block 0x1194c
    prev=[0x56], succ=[]
    =================================
    0x1196c: v1196c(0x105) = CONST 
    0x1198c: CALLPRIVATE v1196c(0x105)

    Begin block 0x10f4c
    prev=[0x4b], succ=[]
    =================================
    0x10f6c: v10f6c(0xf0) = CONST 
    0x10f8c: CALLPRIVATE v10f6c(0xf0)

    Begin block 0x1054c
    prev=[0x40], succ=[]
    =================================
    0x1056c: v1056c(0xbf) = CONST 
    0x1058c: CALLPRIVATE v1056c(0xbf)

    Begin block 0xfb4c
    prev=[0xd], succ=[]
    =================================
    0xfb6c: vfb6c(0x8f) = CONST 
    0xfb8c: CALLPRIVATE vfb6c(0x8f)

    Begin block 0x14b4c
    prev=[0x0], succ=[]
    =================================
    0x14b6c: v14b6c(0x4f60) = CONST 
    0x14b8c: CALLPRIVATE v14b6c(0x4f60)

}

function destroy()() public {
    Begin block 0x105
    prev=[], succ=[0x10d, 0x111]
    =================================
    0x106: v106 = CALLVALUE 
    0x108: v108 = ISZERO v106
    0x109: v109(0x111) = CONST 
    0x10c: JUMPI v109(0x111), v108

    Begin block 0x10d
    prev=[0x105], succ=[]
    =================================
    0x10d: v10d(0x0) = CONST 
    0x110: REVERT v10d(0x0), v10d(0x0)

    Begin block 0x111
    prev=[0x105], succ=[0x354]
    =================================
    0x113: v113(0x4ff7) = CONST 
    0x116: v116(0x354) = CONST 
    0x119: JUMP v116(0x354)

    Begin block 0x354
    prev=[0x111], succ=[0x367, 0x36b]
    =================================
    0x355: v355(0x0) = CONST 
    0x357: v357 = SLOAD v355(0x0)
    0x358: v358(0x1) = CONST 
    0x35a: v35a(0xa0) = CONST 
    0x35c: v35c(0x2) = CONST 
    0x35e: v35e(0x10000000000000000000000000000000000000000) = EXP v35c(0x2), v35a(0xa0)
    0x35f: v35f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35e(0x10000000000000000000000000000000000000000), v358(0x1)
    0x360: v360 = AND v35f(0xffffffffffffffffffffffffffffffffffffffff), v357
    0x361: v361 = CALLER 
    0x362: v362 = EQ v361, v360
    0x363: v363(0x36b) = CONST 
    0x366: JUMPI v363(0x36b), v362

    Begin block 0x367
    prev=[0x354], succ=[]
    =================================
    0x367: v367(0x0) = CONST 
    0x36a: REVERT v367(0x0), v367(0x0)

    Begin block 0x36b
    prev=[0x354], succ=[]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36e: v36e = SLOAD v36c(0x0)
    0x36f: v36f(0x1) = CONST 
    0x371: v371(0xa0) = CONST 
    0x373: v373(0x2) = CONST 
    0x375: v375(0x10000000000000000000000000000000000000000) = EXP v373(0x2), v371(0xa0)
    0x376: v376(0xffffffffffffffffffffffffffffffffffffffff) = SUB v375(0x10000000000000000000000000000000000000000), v36f(0x1)
    0x377: v377 = AND v376(0xffffffffffffffffffffffffffffffffffffffff), v36e
    0x378: SELFDESTRUCT v377

}

function owner()() public {
    Begin block 0x11a
    prev=[], succ=[0x122, 0x126]
    =================================
    0x11b: v11b = CALLVALUE 
    0x11d: v11d = ISZERO v11b
    0x11e: v11e(0x126) = CONST 
    0x121: JUMPI v11e(0x126), v11d

    Begin block 0x122
    prev=[0x11a], succ=[]
    =================================
    0x122: v122(0x0) = CONST 
    0x125: REVERT v122(0x0), v122(0x0)

    Begin block 0x126
    prev=[0x11a], succ=[0x379]
    =================================
    0x128: v128(0x5018) = CONST 
    0x12b: v12b(0x379) = CONST 
    0x12e: JUMP v12b(0x379)

    Begin block 0x379
    prev=[0x126], succ=[0x5018]
    =================================
    0x37a: v37a(0x0) = CONST 
    0x37c: v37c = SLOAD v37a(0x0)
    0x37d: v37d(0x1) = CONST 
    0x37f: v37f(0xa0) = CONST 
    0x381: v381(0x2) = CONST 
    0x383: v383(0x10000000000000000000000000000000000000000) = EXP v381(0x2), v37f(0xa0)
    0x384: v384(0xffffffffffffffffffffffffffffffffffffffff) = SUB v383(0x10000000000000000000000000000000000000000), v37d(0x1)
    0x385: v385 = AND v384(0xffffffffffffffffffffffffffffffffffffffff), v37c
    0x387: JUMP v128(0x5018)

    Begin block 0x5018
    prev=[0x379], succ=[]
    =================================
    0x5019: v5019(0x40) = CONST 
    0x501c: v501c = MLOAD v5019(0x40)
    0x501d: v501d(0x1) = CONST 
    0x501f: v501f(0xa0) = CONST 
    0x5021: v5021(0x2) = CONST 
    0x5023: v5023(0x10000000000000000000000000000000000000000) = EXP v5021(0x2), v501f(0xa0)
    0x5024: v5024(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5023(0x10000000000000000000000000000000000000000), v501d(0x1)
    0x5027: v5027 = AND v385, v5024(0xffffffffffffffffffffffffffffffffffffffff)
    0x5029: MSTORE v501c, v5027
    0x502a: v502a = MLOAD v5019(0x40)
    0x502e: v502e = SUB v501c, v502a
    0x502f: v502f(0x20) = CONST 
    0x5031: v5031 = ADD v502f(0x20), v502e
    0x5033: RETURN v502a, v5031

}

function setKyberNetworkContract(address)() public {
    Begin block 0x12f
    prev=[], succ=[0x137, 0x13b]
    =================================
    0x130: v130 = CALLVALUE 
    0x132: v132 = ISZERO v130
    0x133: v133(0x13b) = CONST 
    0x136: JUMPI v133(0x13b), v132

    Begin block 0x137
    prev=[0x12f], succ=[]
    =================================
    0x137: v137(0x0) = CONST 
    0x13a: REVERT v137(0x0), v137(0x0)

    Begin block 0x13b
    prev=[0x12f], succ=[0x388]
    =================================
    0x13d: v13d(0x5053) = CONST 
    0x140: v140(0x1) = CONST 
    0x142: v142(0xa0) = CONST 
    0x144: v144(0x2) = CONST 
    0x146: v146(0x10000000000000000000000000000000000000000) = EXP v144(0x2), v142(0xa0)
    0x147: v147(0xffffffffffffffffffffffffffffffffffffffff) = SUB v146(0x10000000000000000000000000000000000000000), v140(0x1)
    0x148: v148(0x4) = CONST 
    0x14a: v14a = CALLDATALOAD v148(0x4)
    0x14b: v14b = AND v14a, v147(0xffffffffffffffffffffffffffffffffffffffff)
    0x14c: v14c(0x388) = CONST 
    0x14f: JUMP v14c(0x388)

    Begin block 0x388
    prev=[0x13b], succ=[0x39b, 0x39f]
    =================================
    0x389: v389(0x0) = CONST 
    0x38b: v38b = SLOAD v389(0x0)
    0x38c: v38c(0x1) = CONST 
    0x38e: v38e(0xa0) = CONST 
    0x390: v390(0x2) = CONST 
    0x392: v392(0x10000000000000000000000000000000000000000) = EXP v390(0x2), v38e(0xa0)
    0x393: v393(0xffffffffffffffffffffffffffffffffffffffff) = SUB v392(0x10000000000000000000000000000000000000000), v38c(0x1)
    0x394: v394 = AND v393(0xffffffffffffffffffffffffffffffffffffffff), v38b
    0x395: v395 = CALLER 
    0x396: v396 = EQ v395, v394
    0x397: v397(0x39f) = CONST 
    0x39a: JUMPI v397(0x39f), v396

    Begin block 0x39b
    prev=[0x388], succ=[]
    =================================
    0x39b: v39b(0x0) = CONST 
    0x39e: REVERT v39b(0x0), v39b(0x0)

    Begin block 0x39f
    prev=[0x388], succ=[0x5053]
    =================================
    0x3a0: v3a0(0x1) = CONST 
    0x3a3: v3a3 = SLOAD v3a0(0x1)
    0x3a4: v3a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b9: v3b9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3a4(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ba: v3ba = AND v3b9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3a3
    0x3bb: v3bb(0x1) = CONST 
    0x3bd: v3bd(0xa0) = CONST 
    0x3bf: v3bf(0x2) = CONST 
    0x3c1: v3c1(0x10000000000000000000000000000000000000000) = EXP v3bf(0x2), v3bd(0xa0)
    0x3c2: v3c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c1(0x10000000000000000000000000000000000000000), v3bb(0x1)
    0x3c6: v3c6 = AND v3c2(0xffffffffffffffffffffffffffffffffffffffff), v14b
    0x3ca: v3ca = OR v3c6, v3ba
    0x3cc: SSTORE v3a0(0x1), v3ca
    0x3cd: JUMP v13d(0x5053)

    Begin block 0x5053
    prev=[0x39f], succ=[]
    =================================
    0x5054: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x150
    prev=[], succ=[0x158, 0x15c]
    =================================
    0x151: v151 = CALLVALUE 
    0x153: v153 = ISZERO v151
    0x154: v154(0x15c) = CONST 
    0x157: JUMPI v154(0x15c), v153

    Begin block 0x158
    prev=[0x150], succ=[]
    =================================
    0x158: v158(0x0) = CONST 
    0x15b: REVERT v158(0x0), v158(0x0)

    Begin block 0x15c
    prev=[0x150], succ=[0x3ce]
    =================================
    0x15e: v15e(0x5074) = CONST 
    0x161: v161(0x1) = CONST 
    0x163: v163(0xa0) = CONST 
    0x165: v165(0x2) = CONST 
    0x167: v167(0x10000000000000000000000000000000000000000) = EXP v165(0x2), v163(0xa0)
    0x168: v168(0xffffffffffffffffffffffffffffffffffffffff) = SUB v167(0x10000000000000000000000000000000000000000), v161(0x1)
    0x169: v169(0x4) = CONST 
    0x16b: v16b = CALLDATALOAD v169(0x4)
    0x16c: v16c = AND v16b, v168(0xffffffffffffffffffffffffffffffffffffffff)
    0x16d: v16d(0x3ce) = CONST 
    0x170: JUMP v16d(0x3ce)

    Begin block 0x3ce
    prev=[0x15c], succ=[0x3e1, 0x3e5]
    =================================
    0x3cf: v3cf(0x0) = CONST 
    0x3d1: v3d1 = SLOAD v3cf(0x0)
    0x3d2: v3d2(0x1) = CONST 
    0x3d4: v3d4(0xa0) = CONST 
    0x3d6: v3d6(0x2) = CONST 
    0x3d8: v3d8(0x10000000000000000000000000000000000000000) = EXP v3d6(0x2), v3d4(0xa0)
    0x3d9: v3d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d8(0x10000000000000000000000000000000000000000), v3d2(0x1)
    0x3da: v3da = AND v3d9(0xffffffffffffffffffffffffffffffffffffffff), v3d1
    0x3db: v3db = CALLER 
    0x3dc: v3dc = EQ v3db, v3da
    0x3dd: v3dd(0x3e5) = CONST 
    0x3e0: JUMPI v3dd(0x3e5), v3dc

    Begin block 0x3e1
    prev=[0x3ce], succ=[]
    =================================
    0x3e1: v3e1(0x0) = CONST 
    0x3e4: REVERT v3e1(0x0), v3e1(0x0)

    Begin block 0x3e5
    prev=[0x3ce], succ=[0x3f6, 0x3fa]
    =================================
    0x3e6: v3e6(0x1) = CONST 
    0x3e8: v3e8(0xa0) = CONST 
    0x3ea: v3ea(0x2) = CONST 
    0x3ec: v3ec(0x10000000000000000000000000000000000000000) = EXP v3ea(0x2), v3e8(0xa0)
    0x3ed: v3ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ec(0x10000000000000000000000000000000000000000), v3e6(0x1)
    0x3ef: v3ef = AND v16c, v3ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f0: v3f0 = ISZERO v3ef
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2(0x3fa) = CONST 
    0x3f5: JUMPI v3f2(0x3fa), v3f1

    Begin block 0x3f6
    prev=[0x3e5], succ=[]
    =================================
    0x3f6: v3f6(0x0) = CONST 
    0x3f9: REVERT v3f6(0x0), v3f6(0x0)

    Begin block 0x3fa
    prev=[0x3e5], succ=[0x5074]
    =================================
    0x3fb: v3fb(0x0) = CONST 
    0x3fe: v3fe = SLOAD v3fb(0x0)
    0x3ff: v3ff(0x40) = CONST 
    0x401: v401 = MLOAD v3ff(0x40)
    0x402: v402(0x1) = CONST 
    0x404: v404(0xa0) = CONST 
    0x406: v406(0x2) = CONST 
    0x408: v408(0x10000000000000000000000000000000000000000) = EXP v406(0x2), v404(0xa0)
    0x409: v409(0xffffffffffffffffffffffffffffffffffffffff) = SUB v408(0x10000000000000000000000000000000000000000), v402(0x1)
    0x40c: v40c = AND v16c, v409(0xffffffffffffffffffffffffffffffffffffffff)
    0x40f: v40f = AND v3fe, v409(0xffffffffffffffffffffffffffffffffffffffff)
    0x411: v411(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x433: LOG3 v401, v3fb(0x0), v411(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v40f, v40c
    0x434: v434(0x0) = CONST 
    0x437: v437 = SLOAD v434(0x0)
    0x438: v438(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x44d: v44d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v438(0xffffffffffffffffffffffffffffffffffffffff)
    0x44e: v44e = AND v44d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v437
    0x44f: v44f(0x1) = CONST 
    0x451: v451(0xa0) = CONST 
    0x453: v453(0x2) = CONST 
    0x455: v455(0x10000000000000000000000000000000000000000) = EXP v453(0x2), v451(0xa0)
    0x456: v456(0xffffffffffffffffffffffffffffffffffffffff) = SUB v455(0x10000000000000000000000000000000000000000), v44f(0x1)
    0x45a: v45a = AND v456(0xffffffffffffffffffffffffffffffffffffffff), v16c
    0x45e: v45e = OR v45a, v44e
    0x460: SSTORE v434(0x0), v45e
    0x461: JUMP v15e(0x5074)

    Begin block 0x5074
    prev=[0x3fa], succ=[]
    =================================
    0x5075: STOP 

}

function destroyAndSend(address)() public {
    Begin block 0x171
    prev=[], succ=[0x179, 0x17d]
    =================================
    0x172: v172 = CALLVALUE 
    0x174: v174 = ISZERO v172
    0x175: v175(0x17d) = CONST 
    0x178: JUMPI v175(0x17d), v174

    Begin block 0x179
    prev=[0x171], succ=[]
    =================================
    0x179: v179(0x0) = CONST 
    0x17c: REVERT v179(0x0), v179(0x0)

    Begin block 0x17d
    prev=[0x171], succ=[0x462]
    =================================
    0x17f: v17f(0x5095) = CONST 
    0x182: v182(0x1) = CONST 
    0x184: v184(0xa0) = CONST 
    0x186: v186(0x2) = CONST 
    0x188: v188(0x10000000000000000000000000000000000000000) = EXP v186(0x2), v184(0xa0)
    0x189: v189(0xffffffffffffffffffffffffffffffffffffffff) = SUB v188(0x10000000000000000000000000000000000000000), v182(0x1)
    0x18a: v18a(0x4) = CONST 
    0x18c: v18c = CALLDATALOAD v18a(0x4)
    0x18d: v18d = AND v18c, v189(0xffffffffffffffffffffffffffffffffffffffff)
    0x18e: v18e(0x462) = CONST 
    0x191: JUMP v18e(0x462)

    Begin block 0x462
    prev=[0x17d], succ=[0x475, 0x479]
    =================================
    0x463: v463(0x0) = CONST 
    0x465: v465 = SLOAD v463(0x0)
    0x466: v466(0x1) = CONST 
    0x468: v468(0xa0) = CONST 
    0x46a: v46a(0x2) = CONST 
    0x46c: v46c(0x10000000000000000000000000000000000000000) = EXP v46a(0x2), v468(0xa0)
    0x46d: v46d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46c(0x10000000000000000000000000000000000000000), v466(0x1)
    0x46e: v46e = AND v46d(0xffffffffffffffffffffffffffffffffffffffff), v465
    0x46f: v46f = CALLER 
    0x470: v470 = EQ v46f, v46e
    0x471: v471(0x479) = CONST 
    0x474: JUMPI v471(0x479), v470

    Begin block 0x475
    prev=[0x462], succ=[]
    =================================
    0x475: v475(0x0) = CONST 
    0x478: REVERT v475(0x0), v475(0x0)

    Begin block 0x479
    prev=[0x462], succ=[]
    =================================
    0x47b: v47b(0x1) = CONST 
    0x47d: v47d(0xa0) = CONST 
    0x47f: v47f(0x2) = CONST 
    0x481: v481(0x10000000000000000000000000000000000000000) = EXP v47f(0x2), v47d(0xa0)
    0x482: v482(0xffffffffffffffffffffffffffffffffffffffff) = SUB v481(0x10000000000000000000000000000000000000000), v47b(0x1)
    0x483: v483 = AND v482(0xffffffffffffffffffffffffffffffffffffffff), v18d
    0x484: SELFDESTRUCT v483

}

function 0x192(v192arg0, v192arg1, v192arg2, v192arg3) private {
    Begin block 0x192
    prev=[], succ=[0x1a3, 0x1a7]
    =================================
    0x193: v193(0x0) = CONST 
    0x195: v195 = ADDRESS 
    0x196: v196 = BALANCE v195
    0x19b: v19b = ISZERO v192arg2
    0x19d: v19d = ISZERO v19b
    0x19f: v19f(0x1a7) = CONST 
    0x1a2: JUMPI v19f(0x1a7), v19b

    Begin block 0x1a3
    prev=[0x192], succ=[0x1a7]
    =================================
    0x1a6: v1a6 = LT v192arg2, v196
    0x980: v980(0x1a7) = CONST 
    0x9a0: JUMP v980(0x1a7)

    Begin block 0x1a7
    prev=[0x192, 0x1a3], succ=[0x1ad, 0x1b0]
    =================================
    0x1a7_0x0: v1a7_0 = PHI v19d, v1a6
    0x1a8: v1a8 = ISZERO v1a7_0
    0x1a9: v1a9(0x1b0) = CONST 
    0x1ac: JUMPI v1a9(0x1b0), v1a8

    Begin block 0x1ad
    prev=[0x1a7], succ=[0x1b0]
    =================================
    0x1380: v1380(0x1b0) = CONST 
    0x13a0: JUMP v1380(0x1b0)

    Begin block 0x1b0
    prev=[0x1a7, 0x1ad], succ=[0x1b8, 0x1bf]
    =================================
    0x1b2: v1b2 = ISZERO v192arg1
    0x1b3: v1b3 = ISZERO v1b2
    0x1b4: v1b4(0x1bf) = CONST 
    0x1b7: JUMPI v1b4(0x1bf), v1b3

    Begin block 0x1b8
    prev=[0x1b0], succ=[0x1c1]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1ba: v1ba(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1b8(0x0)
    0x1bb: v1bb(0x1c1) = CONST 
    0x1be: JUMP v1bb(0x1c1)

    Begin block 0x1c1
    prev=[0x1b8, 0x1bf], succ=[0x1cb, 0x1d1]
    =================================
    0x1c5: v1c5 = ISZERO v192arg0
    0x1c6: v1c6 = ISZERO v1c5
    0x1c7: v1c7(0x1d1) = CONST 
    0x1ca: JUMPI v1c7(0x1d1), v1c6

    Begin block 0x1cb
    prev=[0x1c1], succ=[0x1d3]
    =================================
    0x1cb: v1cb(0x1) = CONST 
    0x1cd: v1cd(0x1d3) = CONST 
    0x1d0: JUMP v1cd(0x1d3)

    Begin block 0x1d3
    prev=[0x1cb, 0x1d1], succ=[0x278, 0x27c]
    =================================
    0x1d3_0x0: v1d3_0 = PHI v1cb(0x1), v192arg0
    0x1d3_0x3: v1d3_3 = PHI v1ba(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v192arg1
    0x1d3_0x4: v1d3_4 = PHI v196, v192arg2
    0x1d4: v1d4(0x1) = CONST 
    0x1d6: v1d6 = SLOAD v1d4(0x1)
    0x1d7: v1d7(0x2) = CONST 
    0x1d9: v1d9 = SLOAD v1d7(0x2)
    0x1da: v1da(0x40) = CONST 
    0x1dd: v1dd = MLOAD v1da(0x40)
    0x1de: v1de(0xcb3c28c700000000000000000000000000000000000000000000000000000000) = CONST 
    0x200: MSTORE v1dd, v1de(0xcb3c28c700000000000000000000000000000000000000000000000000000000)
    0x201: v201(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee) = CONST 
    0x216: v216(0x4) = CONST 
    0x219: v219 = ADD v1dd, v216(0x4)
    0x21a: MSTORE v219, v201(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee)
    0x21b: v21b(0x24) = CONST 
    0x21e: v21e = ADD v1dd, v21b(0x24)
    0x221: MSTORE v21e, v1d3_4
    0x222: v222(0x1) = CONST 
    0x224: v224(0xa0) = CONST 
    0x226: v226(0x2) = CONST 
    0x228: v228(0x10000000000000000000000000000000000000000) = EXP v226(0x2), v224(0xa0)
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = SUB v228(0x10000000000000000000000000000000000000000), v222(0x1)
    0x22c: v22c = AND v229(0xffffffffffffffffffffffffffffffffffffffff), v1d9
    0x22d: v22d(0x44) = CONST 
    0x230: v230 = ADD v1dd, v22d(0x44)
    0x231: MSTORE v230, v22c
    0x232: v232 = ADDRESS 
    0x233: v233(0x64) = CONST 
    0x236: v236 = ADD v1dd, v233(0x64)
    0x237: MSTORE v236, v232
    0x238: v238(0x84) = CONST 
    0x23b: v23b = ADD v1dd, v238(0x84)
    0x23e: MSTORE v23b, v1d3_3
    0x23f: v23f(0xa4) = CONST 
    0x242: v242 = ADD v1dd, v23f(0xa4)
    0x245: MSTORE v242, v1d3_0
    0x246: v246(0x0) = CONST 
    0x248: v248(0xc4) = CONST 
    0x24b: v24b = ADD v1dd, v248(0xc4)
    0x24c: MSTORE v24b, v246(0x0)
    0x24e: v24e = MLOAD v1da(0x40)
    0x253: v253 = AND v1d6, v229(0xffffffffffffffffffffffffffffffffffffffff)
    0x255: v255(0xcb3c28c7) = CONST 
    0x25d: v25d(0xe4) = CONST 
    0x261: v261 = ADD v1dd, v25d(0xe4)
    0x263: v263(0x20) = CONST 
    0x26a: v26a = SUB v1dd, v24e
    0x26b: v26b = ADD v26a, v25d(0xe4)
    0x270: v270 = EXTCODESIZE v253
    0x271: v271 = ISZERO v270
    0x273: v273 = ISZERO v271
    0x274: v274(0x27c) = CONST 
    0x277: JUMPI v274(0x27c), v273

    Begin block 0x278
    prev=[0x1d3], succ=[]
    =================================
    0x278: v278(0x0) = CONST 
    0x27b: REVERT v278(0x0), v278(0x0)

    Begin block 0x27c
    prev=[0x1d3], succ=[0x287, 0x290]
    =================================
    0x27c_0x2: v27c_2 = PHI v196, v192arg2
    0x27e: v27e = GAS 
    0x27f: v27f = CALL v27e, v253, v27c_2, v24e, v26b, v24e, v263(0x20)
    0x280: v280 = ISZERO v27f
    0x282: v282 = ISZERO v280
    0x283: v283(0x290) = CONST 
    0x286: JUMPI v283(0x290), v282

    Begin block 0x287
    prev=[0x27c], succ=[]
    =================================
    0x287: v287 = RETURNDATASIZE 
    0x288: v288(0x0) = CONST 
    0x28b: RETURNDATACOPY v288(0x0), v288(0x0), v287
    0x28c: v28c = RETURNDATASIZE 
    0x28d: v28d(0x0) = CONST 
    0x28f: REVERT v28d(0x0), v28c

    Begin block 0x290
    prev=[0x27c], succ=[0x2a3, 0x2a7]
    =================================
    0x296: v296(0x40) = CONST 
    0x298: v298 = MLOAD v296(0x40)
    0x299: v299 = RETURNDATASIZE 
    0x29a: v29a(0x20) = CONST 
    0x29d: v29d = LT v299, v29a(0x20)
    0x29e: v29e = ISZERO v29d
    0x29f: v29f(0x2a7) = CONST 
    0x2a2: JUMPI v29f(0x2a7), v29e

    Begin block 0x2a3
    prev=[0x290], succ=[]
    =================================
    0x2a3: v2a3(0x0) = CONST 
    0x2a6: REVERT v2a3(0x0), v2a3(0x0)

    Begin block 0x2a7
    prev=[0x290], succ=[0x30e, 0x312]
    =================================
    0x2a9: v2a9 = MLOAD v298
    0x2aa: v2aa(0x2) = CONST 
    0x2ac: v2ac = SLOAD v2aa(0x2)
    0x2ad: v2ad(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ad(0x40)
    0x2b1: v2b1(0x42966c6800000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d3: MSTORE v2b0, v2b1(0x42966c6800000000000000000000000000000000000000000000000000000000)
    0x2d4: v2d4(0x4) = CONST 
    0x2d7: v2d7 = ADD v2b0, v2d4(0x4)
    0x2da: MSTORE v2d7, v2a9
    0x2dc: v2dc = MLOAD v2ad(0x40)
    0x2e0: v2e0(0x1) = CONST 
    0x2e2: v2e2(0xa0) = CONST 
    0x2e4: v2e4(0x2) = CONST 
    0x2e6: v2e6(0x10000000000000000000000000000000000000000) = EXP v2e4(0x2), v2e2(0xa0)
    0x2e7: v2e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e6(0x10000000000000000000000000000000000000000), v2e0(0x1)
    0x2ea: v2ea = AND v2ac, v2e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ec: v2ec(0x42966c68) = CONST 
    0x2f2: v2f2(0x24) = CONST 
    0x2f6: v2f6 = ADD v2b0, v2f2(0x24)
    0x2f8: v2f8(0x0) = CONST 
    0x300: v300 = SUB v2b0, v2dc
    0x301: v301 = ADD v300, v2f2(0x24)
    0x306: v306 = EXTCODESIZE v2ea
    0x307: v307 = ISZERO v306
    0x309: v309 = ISZERO v307
    0x30a: v30a(0x312) = CONST 
    0x30d: JUMPI v30a(0x312), v309

    Begin block 0x30e
    prev=[0x2a7], succ=[]
    =================================
    0x30e: v30e(0x0) = CONST 
    0x311: REVERT v30e(0x0), v30e(0x0)

    Begin block 0x312
    prev=[0x2a7], succ=[0x31d, 0x326]
    =================================
    0x314: v314 = GAS 
    0x315: v315 = CALL v314, v2ea, v2f8(0x0), v2dc, v301, v2dc, v2f8(0x0)
    0x316: v316 = ISZERO v315
    0x318: v318 = ISZERO v316
    0x319: v319(0x326) = CONST 
    0x31c: JUMPI v319(0x326), v318

    Begin block 0x31d
    prev=[0x312], succ=[]
    =================================
    0x31d: v31d = RETURNDATASIZE 
    0x31e: v31e(0x0) = CONST 
    0x321: RETURNDATACOPY v31e(0x0), v31e(0x0), v31d
    0x322: v322 = RETURNDATASIZE 
    0x323: v323(0x0) = CONST 
    0x325: REVERT v323(0x0), v322

    Begin block 0x326
    prev=[0x312], succ=[]
    =================================
    0x335: RETURNPRIVATE v192arg3, v2a9

    Begin block 0x1d1
    prev=[0x1c1], succ=[0x1d3]
    =================================
    0x2780: v2780(0x1d3) = CONST 
    0x27a0: JUMP v2780(0x1d3)

    Begin block 0x1bf
    prev=[0x1b0], succ=[0x1c1]
    =================================
    0x1d80: v1d80(0x1c1) = CONST 
    0x1da0: JUMP v1d80(0x1c1)

}

function fallback()() public {
    Begin block 0x4f60
    prev=[], succ=[]
    =================================
    0x4f61: STOP 

}

function burn(uint256,uint256,uint256)() public {
    Begin block 0x8f
    prev=[], succ=[0x97, 0x9b]
    =================================
    0x90: v90 = CALLVALUE 
    0x92: v92 = ISZERO v90
    0x93: v93(0x9b) = CONST 
    0x96: JUMPI v93(0x9b), v92

    Begin block 0x97
    prev=[0x8f], succ=[]
    =================================
    0x97: v97(0x0) = CONST 
    0x9a: REVERT v97(0x0), v97(0x0)

    Begin block 0x9b
    prev=[0x8f], succ=[0xad]
    =================================
    0x9d: v9d(0xad) = CONST 
    0xa0: va0(0x4) = CONST 
    0xa2: va2 = CALLDATALOAD va0(0x4)
    0xa3: va3(0x24) = CONST 
    0xa5: va5 = CALLDATALOAD va3(0x24)
    0xa6: va6(0x44) = CONST 
    0xa8: va8 = CALLDATALOAD va6(0x44)
    0xa9: va9(0x192) = CONST 
    0xac: vac_0 = CALLPRIVATE va9(0x192), va8, va5, va2, v9d(0xad)

    Begin block 0xad
    prev=[0x9b], succ=[]
    =================================
    0xae: vae(0x40) = CONST 
    0xb1: vb1 = MLOAD vae(0x40)
    0xb4: MSTORE vb1, vac_0
    0xb5: vb5 = MLOAD vae(0x40)
    0xb9: vb9 = SUB vb1, vb5
    0xba: vba(0x20) = CONST 
    0xbc: vbc = ADD vba(0x20), vb9
    0xbe: RETURN vb5, vbc

}

function kyberContract()() public {
    Begin block 0xbf
    prev=[], succ=[0xc7, 0xcb]
    =================================
    0xc0: vc0 = CALLVALUE 
    0xc2: vc2 = ISZERO vc0
    0xc3: vc3(0xcb) = CONST 
    0xc6: JUMPI vc3(0xcb), vc2

    Begin block 0xc7
    prev=[0xbf], succ=[]
    =================================
    0xc7: vc7(0x0) = CONST 
    0xca: REVERT vc7(0x0), vc7(0x0)

    Begin block 0xcb
    prev=[0xbf], succ=[0x336]
    =================================
    0xcd: vcd(0x4f81) = CONST 
    0xd0: vd0(0x336) = CONST 
    0xd3: JUMP vd0(0x336)

    Begin block 0x336
    prev=[0xcb], succ=[0x4f81]
    =================================
    0x337: v337(0x1) = CONST 
    0x339: v339 = SLOAD v337(0x1)
    0x33a: v33a(0x1) = CONST 
    0x33c: v33c(0xa0) = CONST 
    0x33e: v33e(0x2) = CONST 
    0x340: v340(0x10000000000000000000000000000000000000000) = EXP v33e(0x2), v33c(0xa0)
    0x341: v341(0xffffffffffffffffffffffffffffffffffffffff) = SUB v340(0x10000000000000000000000000000000000000000), v33a(0x1)
    0x342: v342 = AND v341(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x344: JUMP vcd(0x4f81)

    Begin block 0x4f81
    prev=[0x336], succ=[]
    =================================
    0x4f82: v4f82(0x40) = CONST 
    0x4f85: v4f85 = MLOAD v4f82(0x40)
    0x4f86: v4f86(0x1) = CONST 
    0x4f88: v4f88(0xa0) = CONST 
    0x4f8a: v4f8a(0x2) = CONST 
    0x4f8c: v4f8c(0x10000000000000000000000000000000000000000) = EXP v4f8a(0x2), v4f88(0xa0)
    0x4f8d: v4f8d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f8c(0x10000000000000000000000000000000000000000), v4f86(0x1)
    0x4f90: v4f90 = AND v342, v4f8d(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f92: MSTORE v4f85, v4f90
    0x4f93: v4f93 = MLOAD v4f82(0x40)
    0x4f97: v4f97 = SUB v4f85, v4f93
    0x4f98: v4f98(0x20) = CONST 
    0x4f9a: v4f9a = ADD v4f98(0x20), v4f97
    0x4f9c: RETURN v4f93, v4f9a

}

function destErc20()() public {
    Begin block 0xf0
    prev=[], succ=[0xf8, 0xfc]
    =================================
    0xf1: vf1 = CALLVALUE 
    0xf3: vf3 = ISZERO vf1
    0xf4: vf4(0xfc) = CONST 
    0xf7: JUMPI vf4(0xfc), vf3

    Begin block 0xf8
    prev=[0xf0], succ=[]
    =================================
    0xf8: vf8(0x0) = CONST 
    0xfb: REVERT vf8(0x0), vf8(0x0)

    Begin block 0xfc
    prev=[0xf0], succ=[0x345]
    =================================
    0xfe: vfe(0x4fbc) = CONST 
    0x101: v101(0x345) = CONST 
    0x104: JUMP v101(0x345)

    Begin block 0x345
    prev=[0xfc], succ=[0x4fbc]
    =================================
    0x346: v346(0x2) = CONST 
    0x348: v348 = SLOAD v346(0x2)
    0x349: v349(0x1) = CONST 
    0x34b: v34b(0xa0) = CONST 
    0x34d: v34d(0x2) = CONST 
    0x34f: v34f(0x10000000000000000000000000000000000000000) = EXP v34d(0x2), v34b(0xa0)
    0x350: v350(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34f(0x10000000000000000000000000000000000000000), v349(0x1)
    0x351: v351 = AND v350(0xffffffffffffffffffffffffffffffffffffffff), v348
    0x353: JUMP vfe(0x4fbc)

    Begin block 0x4fbc
    prev=[0x345], succ=[]
    =================================
    0x4fbd: v4fbd(0x40) = CONST 
    0x4fc0: v4fc0 = MLOAD v4fbd(0x40)
    0x4fc1: v4fc1(0x1) = CONST 
    0x4fc3: v4fc3(0xa0) = CONST 
    0x4fc5: v4fc5(0x2) = CONST 
    0x4fc7: v4fc7(0x10000000000000000000000000000000000000000) = EXP v4fc5(0x2), v4fc3(0xa0)
    0x4fc8: v4fc8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4fc7(0x10000000000000000000000000000000000000000), v4fc1(0x1)
    0x4fcb: v4fcb = AND v351, v4fc8(0xffffffffffffffffffffffffffffffffffffffff)
    0x4fcd: MSTORE v4fc0, v4fcb
    0x4fce: v4fce = MLOAD v4fbd(0x40)
    0x4fd2: v4fd2 = SUB v4fc0, v4fce
    0x4fd3: v4fd3(0x20) = CONST 
    0x4fd5: v4fd5 = ADD v4fd3(0x20), v4fd2
    0x4fd7: RETURN v4fce, v4fd5

}

