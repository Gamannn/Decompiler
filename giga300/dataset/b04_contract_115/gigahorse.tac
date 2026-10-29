// ---- Gigahorse recovered facts ----
// Contract: b04_contract_115
// Public functions (24):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   buy()  [0xa6f2ae3a]
//   buyPrice()  [0x8620410b]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   mintToken(address,uint256)  [0x79c65068]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sell(uint256)  [0xe4849b32]
//   sellPrice()  [0x4b750334]
//   setPrices(uint256,uint256)  [0x5fefda7]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawEther(uint256)  [0x3bed33ce]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (7):
//   burn(uint256) guarded by 0x5
//   burnFrom(address,uint256) guarded by 0x6
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   mintToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPrices(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x34bf0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x25bf0: v25bf0(0x34bf0) = CONST 
    0x25c10: JUMPI v25bf0(0x34bf0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x355f0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x5fefda7) = CONST 
    0x3c: v3c = EQ v37(0x5fefda7), v35
    0x265f0: v265f0(0x355f0) = CONST 
    0x26610: JUMPI v265f0(0x355f0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x35ff0]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x26ff0: v26ff0(0x35ff0) = CONST 
    0x27010: JUMPI v26ff0(0x35ff0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x369f0]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x279f0: v279f0(0x369f0) = CONST 
    0x27a10: JUMPI v279f0(0x369f0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x373f0]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x283f0: v283f0(0x373f0) = CONST 
    0x28410: JUMPI v283f0(0x373f0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x37df0]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x28df0: v28df0(0x37df0) = CONST 
    0x28e10: JUMPI v28df0(0x37df0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x387f0]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x297f0: v297f0(0x387f0) = CONST 
    0x29810: JUMPI v297f0(0x387f0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x391f0]
    =================================
    0x79: v79(0x3bed33ce) = CONST 
    0x7e: v7e = EQ v79(0x3bed33ce), v35
    0x2a1f0: v2a1f0(0x391f0) = CONST 
    0x2a210: JUMPI v2a1f0(0x391f0), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x39bf0]
    =================================
    0x84: v84(0x42966c68) = CONST 
    0x89: v89 = EQ v84(0x42966c68), v35
    0x2abf0: v2abf0(0x39bf0) = CONST 
    0x2ac10: JUMPI v2abf0(0x39bf0), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3a5f0]
    =================================
    0x8f: v8f(0x4b750334) = CONST 
    0x94: v94 = EQ v8f(0x4b750334), v35
    0x2b5f0: v2b5f0(0x3a5f0) = CONST 
    0x2b610: JUMPI v2b5f0(0x3a5f0), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3aff0]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x2bff0: v2bff0(0x3aff0) = CONST 
    0x2c010: JUMPI v2bff0(0x3aff0), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3b9f0]
    =================================
    0xa5: va5(0x79c65068) = CONST 
    0xaa: vaa = EQ va5(0x79c65068), v35
    0x2c9f0: v2c9f0(0x3b9f0) = CONST 
    0x2ca10: JUMPI v2c9f0(0x3b9f0), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3c3f0]
    =================================
    0xb0: vb0(0x79cc6790) = CONST 
    0xb5: vb5 = EQ vb0(0x79cc6790), v35
    0x2d3f0: v2d3f0(0x3c3f0) = CONST 
    0x2d410: JUMPI v2d3f0(0x3c3f0), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3cdf0]
    =================================
    0xbb: vbb(0x8620410b) = CONST 
    0xc0: vc0 = EQ vbb(0x8620410b), v35
    0x2ddf0: v2ddf0(0x3cdf0) = CONST 
    0x2de10: JUMPI v2ddf0(0x3cdf0), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3d7f0]
    =================================
    0xc6: vc6(0x8da5cb5b) = CONST 
    0xcb: vcb = EQ vc6(0x8da5cb5b), v35
    0x2e7f0: v2e7f0(0x3d7f0) = CONST 
    0x2e810: JUMPI v2e7f0(0x3d7f0), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3e1f0]
    =================================
    0xd1: vd1(0x95d89b41) = CONST 
    0xd6: vd6 = EQ vd1(0x95d89b41), v35
    0x2f1f0: v2f1f0(0x3e1f0) = CONST 
    0x2f210: JUMPI v2f1f0(0x3e1f0), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3ebf0]
    =================================
    0xdc: vdc(0xa6f2ae3a) = CONST 
    0xe1: ve1 = EQ vdc(0xa6f2ae3a), v35
    0x2fbf0: v2fbf0(0x3ebf0) = CONST 
    0x2fc10: JUMPI v2fbf0(0x3ebf0), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x3f5f0]
    =================================
    0xe7: ve7(0xa9059cbb) = CONST 
    0xec: vec = EQ ve7(0xa9059cbb), v35
    0x305f0: v305f0(0x3f5f0) = CONST 
    0x30610: JUMPI v305f0(0x3f5f0), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x3fff0]
    =================================
    0xf2: vf2(0xb414d4b6) = CONST 
    0xf7: vf7 = EQ vf2(0xb414d4b6), v35
    0x30ff0: v30ff0(0x3fff0) = CONST 
    0x31010: JUMPI v30ff0(0x3fff0), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x409f0]
    =================================
    0xfd: vfd(0xcae9ca51) = CONST 
    0x102: v102 = EQ vfd(0xcae9ca51), v35
    0x319f0: v319f0(0x409f0) = CONST 
    0x31a10: JUMPI v319f0(0x409f0), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x413f0]
    =================================
    0x108: v108(0xdd62ed3e) = CONST 
    0x10d: v10d = EQ v108(0xdd62ed3e), v35
    0x323f0: v323f0(0x413f0) = CONST 
    0x32410: JUMPI v323f0(0x413f0), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x41df0]
    =================================
    0x113: v113(0xe4849b32) = CONST 
    0x118: v118 = EQ v113(0xe4849b32), v35
    0x32df0: v32df0(0x41df0) = CONST 
    0x32e10: JUMPI v32df0(0x41df0), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x427f0]
    =================================
    0x11e: v11e(0xe724529c) = CONST 
    0x123: v123 = EQ v11e(0xe724529c), v35
    0x337f0: v337f0(0x427f0) = CONST 
    0x33810: JUMPI v337f0(0x427f0), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x34bf0, 0x431f0]
    =================================
    0x129: v129(0xf2fde38b) = CONST 
    0x12e: v12e = EQ v129(0xf2fde38b), v35
    0x341f0: v341f0(0x431f0) = CONST 
    0x34210: JUMPI v341f0(0x431f0), v12e

    Begin block 0x34bf0
    prev=[0x0, 0x128], succ=[]
    =================================
    0x34c10: v34c10(0x133) = CONST 
    0x34c30: CALLPRIVATE v34c10(0x133)

    Begin block 0x431f0
    prev=[0x128], succ=[]
    =================================
    0x43210: v43210(0x880) = CONST 
    0x43230: CALLPRIVATE v43210(0x880)

    Begin block 0x427f0
    prev=[0x11d], succ=[]
    =================================
    0x42810: v42810(0x831) = CONST 
    0x42830: CALLPRIVATE v42810(0x831)

    Begin block 0x41df0
    prev=[0x112], succ=[]
    =================================
    0x41e10: v41e10(0x804) = CONST 
    0x41e30: CALLPRIVATE v41e10(0x804)

    Begin block 0x413f0
    prev=[0x107], succ=[]
    =================================
    0x41410: v41410(0x78d) = CONST 
    0x41430: CALLPRIVATE v41410(0x78d)

    Begin block 0x409f0
    prev=[0xfc], succ=[]
    =================================
    0x40a10: v40a10(0x6e2) = CONST 
    0x40a30: CALLPRIVATE v40a10(0x6e2)

    Begin block 0x3fff0
    prev=[0xf1], succ=[]
    =================================
    0x40010: v40010(0x687) = CONST 
    0x40030: CALLPRIVATE v40010(0x687)

    Begin block 0x3f5f0
    prev=[0xe6], succ=[]
    =================================
    0x3f610: v3f610(0x622) = CONST 
    0x3f630: CALLPRIVATE v3f610(0x622)

    Begin block 0x3ebf0
    prev=[0xdb], succ=[]
    =================================
    0x3ec10: v3ec10(0x618) = CONST 
    0x3ec30: CALLPRIVATE v3ec10(0x618)

    Begin block 0x3e1f0
    prev=[0xd0], succ=[]
    =================================
    0x3e210: v3e210(0x588) = CONST 
    0x3e230: CALLPRIVATE v3e210(0x588)

    Begin block 0x3d7f0
    prev=[0xc5], succ=[]
    =================================
    0x3d810: v3d810(0x531) = CONST 
    0x3d830: CALLPRIVATE v3d810(0x531)

    Begin block 0x3cdf0
    prev=[0xba], succ=[]
    =================================
    0x3ce10: v3ce10(0x506) = CONST 
    0x3ce30: CALLPRIVATE v3ce10(0x506)

    Begin block 0x3c3f0
    prev=[0xaf], succ=[]
    =================================
    0x3c410: v3c410(0x4a1) = CONST 
    0x3c430: CALLPRIVATE v3c410(0x4a1)

    Begin block 0x3b9f0
    prev=[0xa4], succ=[]
    =================================
    0x3ba10: v3ba10(0x454) = CONST 
    0x3ba30: CALLPRIVATE v3ba10(0x454)

    Begin block 0x3aff0
    prev=[0x99], succ=[]
    =================================
    0x3b010: v3b010(0x3fd) = CONST 
    0x3b030: CALLPRIVATE v3b010(0x3fd)

    Begin block 0x3a5f0
    prev=[0x8e], succ=[]
    =================================
    0x3a610: v3a610(0x3d2) = CONST 
    0x3a630: CALLPRIVATE v3a610(0x3d2)

    Begin block 0x39bf0
    prev=[0x83], succ=[]
    =================================
    0x39c10: v39c10(0x38d) = CONST 
    0x39c30: CALLPRIVATE v39c10(0x38d)

    Begin block 0x391f0
    prev=[0x78], succ=[]
    =================================
    0x39210: v39210(0x360) = CONST 
    0x39230: CALLPRIVATE v39210(0x360)

    Begin block 0x387f0
    prev=[0x6d], succ=[]
    =================================
    0x38810: v38810(0x32f) = CONST 
    0x38830: CALLPRIVATE v38810(0x32f)

    Begin block 0x37df0
    prev=[0x62], succ=[]
    =================================
    0x37e10: v37e10(0x2aa) = CONST 
    0x37e30: CALLPRIVATE v37e10(0x2aa)

    Begin block 0x373f0
    prev=[0x57], succ=[]
    =================================
    0x37410: v37410(0x27f) = CONST 
    0x37430: CALLPRIVATE v37410(0x27f)

    Begin block 0x369f0
    prev=[0x4c], succ=[]
    =================================
    0x36a10: v36a10(0x21a) = CONST 
    0x36a30: CALLPRIVATE v36a10(0x21a)

    Begin block 0x35ff0
    prev=[0x41], succ=[]
    =================================
    0x36010: v36010(0x18a) = CONST 
    0x36030: CALLPRIVATE v36010(0x18a)

    Begin block 0x355f0
    prev=[0xd], succ=[]
    =================================
    0x35610: v35610(0x153) = CONST 
    0x35630: CALLPRIVATE v35610(0x153)

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[0x141, 0x142]
    =================================
    0x134: v134(0x0) = CONST 
    0x136: v136(0x8) = CONST 
    0x138: v138 = SLOAD v136(0x8)
    0x139: v139 = CALLVALUE 
    0x13b: v13b = ISZERO v138
    0x13c: v13c = ISZERO v13b
    0x13d: v13d(0x142) = CONST 
    0x140: JUMPI v13d(0x142), v13c

    Begin block 0x141
    prev=[0x133], succ=[]
    =================================
    0x141: THROW 

    Begin block 0x142
    prev=[0x133], succ=[0x150]
    =================================
    0x143: v143 = DIV v139, v138
    0x146: v146(0x150) = CONST 
    0x149: v149 = ADDRESS 
    0x14a: v14a = CALLER 
    0x14c: v14c(0x8c3) = CONST 
    0x14f: CALLPRIVATE v14c(0x8c3), v143, v14a, v149, v146(0x150)

    Begin block 0x150
    prev=[0x142], succ=[]
    =================================
    0x152: STOP 

}

function 0x13f8(v13f8arg0) private {
    Begin block 0x13f8
    prev=[], succ=[0x1448, 0x12d1e]
    =================================
    0x13f9: v13f9(0x2) = CONST 
    0x13fc: v13fc = SLOAD v13f9(0x2)
    0x13fd: v13fd(0x1) = CONST 
    0x1400: v1400(0x1) = CONST 
    0x1402: v1402 = AND v1400(0x1), v13fc
    0x1403: v1403 = ISZERO v1402
    0x1404: v1404(0x100) = CONST 
    0x1407: v1407 = MUL v1404(0x100), v1403
    0x1408: v1408 = SUB v1407, v13fd(0x1)
    0x1409: v1409 = AND v1408, v13fc
    0x140a: v140a(0x2) = CONST 
    0x140d: v140d = DIV v1409, v140a(0x2)
    0x140f: v140f(0x1f) = CONST 
    0x1411: v1411 = ADD v140f(0x1f), v140d
    0x1412: v1412(0x20) = CONST 
    0x1416: v1416 = DIV v1411, v1412(0x20)
    0x1417: v1417 = MUL v1416, v1412(0x20)
    0x1418: v1418(0x20) = CONST 
    0x141a: v141a = ADD v1418(0x20), v1417
    0x141b: v141b(0x40) = CONST 
    0x141d: v141d = MLOAD v141b(0x40)
    0x1420: v1420 = ADD v141d, v141a
    0x1421: v1421(0x40) = CONST 
    0x1423: MSTORE v1421(0x40), v1420
    0x142a: MSTORE v141d, v140d
    0x142b: v142b(0x20) = CONST 
    0x142d: v142d = ADD v142b(0x20), v141d
    0x1430: v1430 = SLOAD v13f9(0x2)
    0x1431: v1431(0x1) = CONST 
    0x1434: v1434(0x1) = CONST 
    0x1436: v1436 = AND v1434(0x1), v1430
    0x1437: v1437 = ISZERO v1436
    0x1438: v1438(0x100) = CONST 
    0x143b: v143b = MUL v1438(0x100), v1437
    0x143c: v143c = SUB v143b, v1431(0x1)
    0x143d: v143d = AND v143c, v1430
    0x143e: v143e(0x2) = CONST 
    0x1441: v1441 = DIV v143d, v143e(0x2)
    0x1443: v1443 = ISZERO v1441
    0x1444: v1444(0x12d1e) = CONST 
    0x1447: JUMPI v1444(0x12d1e), v1443

    Begin block 0x1448
    prev=[0x13f8], succ=[0x1450, 0x1463]
    =================================
    0x1449: v1449(0x1f) = CONST 
    0x144b: v144b = LT v1449(0x1f), v1441
    0x144c: v144c(0x1463) = CONST 
    0x144f: JUMPI v144c(0x1463), v144b

    Begin block 0x1450
    prev=[0x1448], succ=[0x12d45]
    =================================
    0x1450: v1450(0x100) = CONST 
    0x1455: v1455 = SLOAD v13f9(0x2)
    0x1456: v1456 = DIV v1455, v1450(0x100)
    0x1457: v1457 = MUL v1456, v1450(0x100)
    0x1459: MSTORE v142d, v1457
    0x145b: v145b(0x20) = CONST 
    0x145d: v145d = ADD v145b(0x20), v142d
    0x145f: v145f(0x12d45) = CONST 
    0x1462: JUMP v145f(0x12d45)

    Begin block 0x12d45
    prev=[0x1450], succ=[]
    =================================
    0x12d4c: RETURNPRIVATE v13f8arg0, v141d, v13f8arg0

    Begin block 0x1463
    prev=[0x1448], succ=[0x1471]
    =================================
    0x1465: v1465 = ADD v142d, v1441
    0x1468: v1468(0x0) = CONST 
    0x146a: MSTORE v1468(0x0), v13f9(0x2)
    0x146b: v146b(0x20) = CONST 
    0x146d: v146d(0x0) = CONST 
    0x146f: v146f = SHA3 v146d(0x0), v146b(0x20)
    0x6e38: v6e38(0x1471) = CONST 
    0x6e58: JUMP v6e38(0x1471)

    Begin block 0x1471
    prev=[0x1463, 0x1471], succ=[0x1471, 0x1485]
    =================================
    0x1471_0x0: v1471_0 = PHI v142d, v147d
    0x1471_0x1: v1471_1 = PHI v146f, v1479
    0x1473: v1473 = SLOAD v1471_1
    0x1475: MSTORE v1471_0, v1473
    0x1477: v1477(0x1) = CONST 
    0x1479: v1479 = ADD v1477(0x1), v1471_1
    0x147b: v147b(0x20) = CONST 
    0x147d: v147d = ADD v147b(0x20), v1471_0
    0x1480: v1480 = GT v1465, v147d
    0x1481: v1481(0x1471) = CONST 
    0x1484: JUMPI v1481(0x1471), v1480

    Begin block 0x1485
    prev=[0x1471], succ=[0x12d93]
    =================================
    0x1487: v1487 = SUB v147d, v1465
    0x1488: v1488(0x1f) = CONST 
    0x148a: v148a = AND v1488(0x1f), v1487
    0x148c: v148c = ADD v1465, v148a
    0x7838: v7838(0x12d93) = CONST 
    0x7858: JUMP v7838(0x12d93)

    Begin block 0x12d93
    prev=[0x1485], succ=[]
    =================================
    0x12d9a: RETURNPRIVATE v13f8arg0, v141d, v13f8arg0

    Begin block 0x12d1e
    prev=[0x13f8], succ=[]
    =================================
    0x12d25: RETURNPRIVATE v13f8arg0, v141d, v13f8arg0

}

function 0x1496(v1496arg0) private {
    Begin block 0x1496
    prev=[], succ=[0x14a4, 0x14a5]
    =================================
    0x1497: v1497(0x0) = CONST 
    0x1499: v1499(0x8) = CONST 
    0x149b: v149b = SLOAD v1499(0x8)
    0x149c: v149c = CALLVALUE 
    0x149e: v149e = ISZERO v149b
    0x149f: v149f = ISZERO v149e
    0x14a0: v14a0(0x14a5) = CONST 
    0x14a3: JUMPI v14a0(0x14a5), v149f

    Begin block 0x14a4
    prev=[0x1496], succ=[]
    =================================
    0x14a4: THROW 

    Begin block 0x14a5
    prev=[0x1496], succ=[0x14b3]
    =================================
    0x14a6: v14a6 = DIV v149c, v149b
    0x14a9: v14a9(0x14b3) = CONST 
    0x14ac: v14ac = ADDRESS 
    0x14ad: v14ad = CALLER 
    0x14af: v14af(0x8c3) = CONST 
    0x14b2: CALLPRIVATE v14af(0x8c3), v14a6, v14ad, v14ac, v14a9(0x14b3)

    Begin block 0x14b3
    prev=[0x14a5], succ=[]
    =================================
    0x14b5: RETURNPRIVATE v1496arg0

}

function 0x14ed(v14edarg0, v14edarg1, v14edarg2, v14edarg3) private {
    Begin block 0x14ed
    prev=[], succ=[0x14fd]
    =================================
    0x14ee: v14ee(0x0) = CONST 
    0x14f4: v14f4(0x14fd) = CONST 
    0x14f9: v14f9(0xc87) = CONST 
    0x14fc: v14fc_0 = CALLPRIVATE v14f9(0xc87), v14edarg1, v14edarg2, v14f4(0x14fd)

    Begin block 0x14fd
    prev=[0x14ed], succ=[0x1503, 0x1667]
    =================================
    0x14fe: v14fe = ISZERO v14fc_0
    0x14ff: v14ff(0x1667) = CONST 
    0x1502: JUMPI v14ff(0x1667), v14fe

    Begin block 0x1503
    prev=[0x14fd], succ=[0x15dc]
    =================================
    0x1504: v1504(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1519: v1519 = AND v1504(0xffffffffffffffffffffffffffffffffffffffff), v14edarg2
    0x151a: v151a(0x8f4ffcb1) = CONST 
    0x151f: v151f = CALLER 
    0x1521: v1521 = ADDRESS 
    0x1523: v1523(0x40) = CONST 
    0x1525: v1525 = MLOAD v1523(0x40)
    0x1527: v1527(0xffffffff) = CONST 
    0x152c: v152c(0x8f4ffcb1) = AND v1527(0xffffffff), v151a(0x8f4ffcb1)
    0x152d: v152d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x154b: v154b(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v152d(0x100000000000000000000000000000000000000000000000000000000), v152c(0x8f4ffcb1)
    0x154d: MSTORE v1525, v154b(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x154e: v154e(0x4) = CONST 
    0x1550: v1550 = ADD v154e(0x4), v1525
    0x1553: v1553(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1568: v1568 = AND v1553(0xffffffffffffffffffffffffffffffffffffffff), v151f
    0x1569: v1569(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157e: v157e = AND v1569(0xffffffffffffffffffffffffffffffffffffffff), v1568
    0x1580: MSTORE v1550, v157e
    0x1581: v1581(0x20) = CONST 
    0x1583: v1583 = ADD v1581(0x20), v1550
    0x1586: MSTORE v1583, v14edarg1
    0x1587: v1587(0x20) = CONST 
    0x1589: v1589 = ADD v1587(0x20), v1583
    0x158b: v158b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a0: v15a0 = AND v158b(0xffffffffffffffffffffffffffffffffffffffff), v1521
    0x15a1: v15a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b6: v15b6 = AND v15a1(0xffffffffffffffffffffffffffffffffffffffff), v15a0
    0x15b8: MSTORE v1589, v15b6
    0x15b9: v15b9(0x20) = CONST 
    0x15bb: v15bb = ADD v15b9(0x20), v1589
    0x15bd: v15bd(0x20) = CONST 
    0x15bf: v15bf = ADD v15bd(0x20), v15bb
    0x15c2: v15c2 = SUB v15bf, v1550
    0x15c4: MSTORE v15bb, v15c2
    0x15c8: v15c8 = MLOAD v14edarg0
    0x15ca: MSTORE v15bf, v15c8
    0x15cb: v15cb(0x20) = CONST 
    0x15cd: v15cd = ADD v15cb(0x20), v15bf
    0x15d1: v15d1 = MLOAD v14edarg0
    0x15d3: v15d3(0x20) = CONST 
    0x15d5: v15d5 = ADD v15d3(0x20), v14edarg0
    0x15da: v15da(0x0) = CONST 
    0x8238: v8238(0x15dc) = CONST 
    0x8258: JUMP v8238(0x15dc)

    Begin block 0x15dc
    prev=[0x1503, 0x15e5], succ=[0x15e5, 0x15f7]
    =================================
    0x15dc_0x0: v15dc_0 = PHI v15da(0x0), v15f0
    0x15df: v15df = LT v15dc_0, v15d1
    0x15e0: v15e0 = ISZERO v15df
    0x15e1: v15e1(0x15f7) = CONST 
    0x15e4: JUMPI v15e1(0x15f7), v15e0

    Begin block 0x15e5
    prev=[0x15dc], succ=[0x15dc]
    =================================
    0x15e5_0x0: v15e5_0 = PHI v15da(0x0), v15f0
    0x15e7: v15e7 = ADD v15d5, v15e5_0
    0x15e8: v15e8 = MLOAD v15e7
    0x15eb: v15eb = ADD v15cd, v15e5_0
    0x15ec: MSTORE v15eb, v15e8
    0x15ed: v15ed(0x20) = CONST 
    0x15f0: v15f0 = ADD v15e5_0, v15ed(0x20)
    0x15f3: v15f3(0x15dc) = CONST 
    0x15f6: JUMP v15f3(0x15dc)

    Begin block 0x15f7
    prev=[0x15dc], succ=[0x160b, 0x1624]
    =================================
    0x1600: v1600 = ADD v15d1, v15cd
    0x1602: v1602(0x1f) = CONST 
    0x1604: v1604 = AND v1602(0x1f), v15d1
    0x1606: v1606 = ISZERO v1604
    0x1607: v1607(0x1624) = CONST 
    0x160a: JUMPI v1607(0x1624), v1606

    Begin block 0x160b
    prev=[0x15f7], succ=[0x1624]
    =================================
    0x160d: v160d = SUB v1600, v1604
    0x160f: v160f = MLOAD v160d
    0x1610: v1610(0x1) = CONST 
    0x1613: v1613(0x20) = CONST 
    0x1615: v1615 = SUB v1613(0x20), v1604
    0x1616: v1616(0x100) = CONST 
    0x1619: v1619 = EXP v1616(0x100), v1615
    0x161a: v161a = SUB v1619, v1610(0x1)
    0x161b: v161b = NOT v161a
    0x161c: v161c = AND v161b, v160f
    0x161e: MSTORE v160d, v161c
    0x161f: v161f(0x20) = CONST 
    0x1621: v1621 = ADD v161f(0x20), v160d
    0x8c38: v8c38(0x1624) = CONST 
    0x8c58: JUMP v8c38(0x1624)

    Begin block 0x1624
    prev=[0x15f7, 0x160b], succ=[0x1642, 0x1646]
    =================================
    0x1624_0x1: v1624_1 = PHI v1600, v1621
    0x162d: v162d(0x0) = CONST 
    0x162f: v162f(0x40) = CONST 
    0x1631: v1631 = MLOAD v162f(0x40)
    0x1634: v1634 = SUB v1624_1, v1631
    0x1636: v1636(0x0) = CONST 
    0x163a: v163a = EXTCODESIZE v1519
    0x163b: v163b = ISZERO v163a
    0x163d: v163d = ISZERO v163b
    0x163e: v163e(0x1646) = CONST 
    0x1641: JUMPI v163e(0x1646), v163d

    Begin block 0x1642
    prev=[0x1624], succ=[]
    =================================
    0x1642: v1642(0x0) = CONST 
    0x1645: REVERT v1642(0x0), v1642(0x0)

    Begin block 0x1646
    prev=[0x1624], succ=[0x1651, 0x165a]
    =================================
    0x1648: v1648 = GAS 
    0x1649: v1649 = CALL v1648, v1519, v1636(0x0), v1631, v1634, v1631, v162d(0x0)
    0x164a: v164a = ISZERO v1649
    0x164c: v164c = ISZERO v164a
    0x164d: v164d(0x165a) = CONST 
    0x1650: JUMPI v164d(0x165a), v164c

    Begin block 0x1651
    prev=[0x1646], succ=[]
    =================================
    0x1651: v1651 = RETURNDATASIZE 
    0x1652: v1652(0x0) = CONST 
    0x1655: RETURNDATACOPY v1652(0x0), v1652(0x0), v1651
    0x1656: v1656 = RETURNDATASIZE 
    0x1657: v1657(0x0) = CONST 
    0x1659: REVERT v1657(0x0), v1656

    Begin block 0x165a
    prev=[0x1646], succ=[0x12d6c]
    =================================
    0x165f: v165f(0x1) = CONST 
    0x1663: v1663(0x12d6c) = CONST 
    0x1666: JUMP v1663(0x12d6c)

    Begin block 0x12d6c
    prev=[0x165a], succ=[]
    =================================
    0x12d73: RETURNPRIVATE v14edarg3, v165f(0x1)

    Begin block 0x1667
    prev=[0x14fd], succ=[0x12de1]
    =================================
    0x9638: v9638(0x12de1) = CONST 
    0x9658: JUMP v9638(0x12de1)

    Begin block 0x12de1
    prev=[0x1667], succ=[]
    =================================
    0x12de8: RETURNPRIVATE v14edarg3, v14ee(0x0)

}

function setPrices(uint256,uint256)() public {
    Begin block 0x153
    prev=[], succ=[0x15b, 0x15f]
    =================================
    0x154: v154 = CALLVALUE 
    0x156: v156 = ISZERO v154
    0x157: v157(0x15f) = CONST 
    0x15a: JUMPI v157(0x15f), v156

    Begin block 0x15b
    prev=[0x153], succ=[]
    =================================
    0x15b: v15b(0x0) = CONST 
    0x15e: REVERT v15b(0x0), v15b(0x0)

    Begin block 0x15f
    prev=[0x153], succ=[0xb7c]
    =================================
    0x161: v161(0x188) = CONST 
    0x164: v164(0x4) = CONST 
    0x167: v167 = CALLDATASIZE 
    0x168: v168 = SUB v167, v164(0x4)
    0x16a: v16a = ADD v164(0x4), v168
    0x16e: v16e = CALLDATALOAD v164(0x4)
    0x170: v170(0x20) = CONST 
    0x172: v172(0x24) = ADD v170(0x20), v164(0x4)
    0x178: v178 = CALLDATALOAD v172(0x24)
    0x17a: v17a(0x20) = CONST 
    0x17c: v17c(0x44) = ADD v17a(0x20), v172(0x24)
    0x184: v184(0xb7c) = CONST 
    0x187: JUMP v184(0xb7c)

    Begin block 0xb7c
    prev=[0x15f], succ=[0xbd3, 0xbd7]
    =================================
    0xb7d: vb7d(0x0) = CONST 
    0xb81: vb81 = SLOAD vb7d(0x0)
    0xb83: vb83(0x100) = CONST 
    0xb86: vb86(0x1) = EXP vb83(0x100), vb7d(0x0)
    0xb88: vb88 = DIV vb81, vb86(0x1)
    0xb89: vb89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9e: vb9e = AND vb89(0xffffffffffffffffffffffffffffffffffffffff), vb88
    0xb9f: vb9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb4: vbb4 = AND vb9f(0xffffffffffffffffffffffffffffffffffffffff), vb9e
    0xbb5: vbb5 = CALLER 
    0xbb6: vbb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcb: vbcb = AND vbb6(0xffffffffffffffffffffffffffffffffffffffff), vbb5
    0xbcc: vbcc = EQ vbcb, vbb4
    0xbcd: vbcd = ISZERO vbcc
    0xbce: vbce = ISZERO vbcd
    0xbcf: vbcf(0xbd7) = CONST 
    0xbd2: JUMPI vbcf(0xbd7), vbce

    Begin block 0xbd3
    prev=[0xb7c], succ=[]
    =================================
    0xbd3: vbd3(0x0) = CONST 
    0xbd6: REVERT vbd3(0x0), vbd3(0x0)

    Begin block 0xbd7
    prev=[0xb7c], succ=[0x188]
    =================================
    0xbd9: vbd9(0x7) = CONST 
    0xbdd: SSTORE vbd9(0x7), v16e
    0xbe0: vbe0(0x8) = CONST 
    0xbe4: SSTORE vbe0(0x8), v178
    0xbe8: JUMP v161(0x188)

    Begin block 0x188
    prev=[0xbd7], succ=[]
    =================================
    0x189: STOP 

}

function 0x1695(v1695arg0, v1695arg1) private {
    Begin block 0x1695
    prev=[], succ=[0x16c0, 0x16c4]
    =================================
    0x1696: v1696(0x0) = CONST 
    0x1698: v1698 = ADDRESS 
    0x169b: v169b(0x7) = CONST 
    0x169d: v169d = SLOAD v169b(0x7)
    0x169f: v169f = MUL v1695arg0, v169d
    0x16a1: v16a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b6: v16b6 = AND v16a1(0xffffffffffffffffffffffffffffffffffffffff), v1698
    0x16b7: v16b7 = BALANCE v16b6
    0x16b8: v16b8 = LT v16b7, v169f
    0x16b9: v16b9 = ISZERO v16b8
    0x16ba: v16ba = ISZERO v16b9
    0x16bb: v16bb = ISZERO v16ba
    0x16bc: v16bc(0x16c4) = CONST 
    0x16bf: JUMPI v16bc(0x16c4), v16bb

    Begin block 0x16c0
    prev=[0x1695], succ=[]
    =================================
    0x16c0: v16c0(0x0) = CONST 
    0x16c3: REVERT v16c0(0x0), v16c0(0x0)

    Begin block 0x16c4
    prev=[0x1695], succ=[0x16cf]
    =================================
    0x16c5: v16c5(0x16cf) = CONST 
    0x16c8: v16c8 = CALLER 
    0x16c9: v16c9 = ADDRESS 
    0x16cb: v16cb(0x8c3) = CONST 
    0x16ce: CALLPRIVATE v16cb(0x8c3), v1695arg0, v16c9, v16c8, v16c5(0x16cf)

    Begin block 0x16cf
    prev=[0x16c4], succ=[0x1710, 0x1719]
    =================================
    0x16d0: v16d0 = CALLER 
    0x16d1: v16d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e6: v16e6 = AND v16d1(0xffffffffffffffffffffffffffffffffffffffff), v16d0
    0x16e7: v16e7(0x8fc) = CONST 
    0x16ea: v16ea(0x7) = CONST 
    0x16ec: v16ec = SLOAD v16ea(0x7)
    0x16ee: v16ee = MUL v1695arg0, v16ec
    0x16f1: v16f1 = ISZERO v16ee
    0x16f2: v16f2 = MUL v16f1, v16e7(0x8fc)
    0x16f4: v16f4(0x40) = CONST 
    0x16f6: v16f6 = MLOAD v16f4(0x40)
    0x16f7: v16f7(0x0) = CONST 
    0x16f9: v16f9(0x40) = CONST 
    0x16fb: v16fb = MLOAD v16f9(0x40)
    0x16fe: v16fe = SUB v16f6, v16fb
    0x1703: v1703 = CALL v16f2, v16e6, v16ee, v16fb, v16fe, v16fb, v16f7(0x0)
    0x1709: v1709 = ISZERO v1703
    0x170b: v170b = ISZERO v1709
    0x170c: v170c(0x1719) = CONST 
    0x170f: JUMPI v170c(0x1719), v170b

    Begin block 0x1710
    prev=[0x16cf], succ=[]
    =================================
    0x1710: v1710 = RETURNDATASIZE 
    0x1711: v1711(0x0) = CONST 
    0x1714: RETURNDATACOPY v1711(0x0), v1711(0x0), v1710
    0x1715: v1715 = RETURNDATASIZE 
    0x1716: v1716(0x0) = CONST 
    0x1718: REVERT v1716(0x0), v1715

    Begin block 0x1719
    prev=[0x16cf], succ=[]
    =================================
    0x171d: RETURNPRIVATE v1695arg1

}

function name()() public {
    Begin block 0x18a
    prev=[], succ=[0x192, 0x196]
    =================================
    0x18b: v18b = CALLVALUE 
    0x18d: v18d = ISZERO v18b
    0x18e: v18e(0x196) = CONST 
    0x191: JUMPI v18e(0x196), v18d

    Begin block 0x192
    prev=[0x18a], succ=[]
    =================================
    0x192: v192(0x0) = CONST 
    0x195: REVERT v192(0x0), v192(0x0)

    Begin block 0x196
    prev=[0x18a], succ=[0x19f]
    =================================
    0x198: v198(0x19f) = CONST 
    0x19b: v19b(0xbe9) = CONST 
    0x19e: v19e_0, v19e_1 = CALLPRIVATE v19b(0xbe9), v198(0x19f)

    Begin block 0x19f
    prev=[0x196], succ=[0x1c4]
    =================================
    0x1a0: v1a0(0x40) = CONST 
    0x1a2: v1a2 = MLOAD v1a0(0x40)
    0x1a5: v1a5(0x20) = CONST 
    0x1a7: v1a7 = ADD v1a5(0x20), v1a2
    0x1aa: v1aa = SUB v1a7, v1a2
    0x1ac: MSTORE v1a2, v1aa
    0x1b0: v1b0 = MLOAD v19e_0
    0x1b2: MSTORE v1a7, v1b0
    0x1b3: v1b3(0x20) = CONST 
    0x1b5: v1b5 = ADD v1b3(0x20), v1a7
    0x1b9: v1b9 = MLOAD v19e_0
    0x1bb: v1bb(0x20) = CONST 
    0x1bd: v1bd = ADD v1bb(0x20), v19e_0
    0x1c2: v1c2(0x0) = CONST 
    0x3238: v3238(0x1c4) = CONST 
    0x3258: JUMP v3238(0x1c4)

    Begin block 0x1c4
    prev=[0x19f, 0x1cd], succ=[0x1cd, 0x1df]
    =================================
    0x1c4_0x0: v1c4_0 = PHI v1c2(0x0), v1d8
    0x1c7: v1c7 = LT v1c4_0, v1b9
    0x1c8: v1c8 = ISZERO v1c7
    0x1c9: v1c9(0x1df) = CONST 
    0x1cc: JUMPI v1c9(0x1df), v1c8

    Begin block 0x1cd
    prev=[0x1c4], succ=[0x1c4]
    =================================
    0x1cd_0x0: v1cd_0 = PHI v1c2(0x0), v1d8
    0x1cf: v1cf = ADD v1bd, v1cd_0
    0x1d0: v1d0 = MLOAD v1cf
    0x1d3: v1d3 = ADD v1b5, v1cd_0
    0x1d4: MSTORE v1d3, v1d0
    0x1d5: v1d5(0x20) = CONST 
    0x1d8: v1d8 = ADD v1cd_0, v1d5(0x20)
    0x1db: v1db(0x1c4) = CONST 
    0x1de: JUMP v1db(0x1c4)

    Begin block 0x1df
    prev=[0x1c4], succ=[0x1f3, 0x20c]
    =================================
    0x1e8: v1e8 = ADD v1b9, v1b5
    0x1ea: v1ea(0x1f) = CONST 
    0x1ec: v1ec = AND v1ea(0x1f), v1b9
    0x1ee: v1ee = ISZERO v1ec
    0x1ef: v1ef(0x20c) = CONST 
    0x1f2: JUMPI v1ef(0x20c), v1ee

    Begin block 0x1f3
    prev=[0x1df], succ=[0x20c]
    =================================
    0x1f5: v1f5 = SUB v1e8, v1ec
    0x1f7: v1f7 = MLOAD v1f5
    0x1f8: v1f8(0x1) = CONST 
    0x1fb: v1fb(0x20) = CONST 
    0x1fd: v1fd = SUB v1fb(0x20), v1ec
    0x1fe: v1fe(0x100) = CONST 
    0x201: v201 = EXP v1fe(0x100), v1fd
    0x202: v202 = SUB v201, v1f8(0x1)
    0x203: v203 = NOT v202
    0x204: v204 = AND v203, v1f7
    0x206: MSTORE v1f5, v204
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), v1f5
    0x3c38: v3c38(0x20c) = CONST 
    0x3c58: JUMP v3c38(0x20c)

    Begin block 0x20c
    prev=[0x1df, 0x1f3], succ=[]
    =================================
    0x20c_0x1: v20c_1 = PHI v1e8, v209
    0x212: v212(0x40) = CONST 
    0x214: v214 = MLOAD v212(0x40)
    0x217: v217 = SUB v20c_1, v214
    0x219: RETURN v214, v217

}

function approve(address,uint256)() public {
    Begin block 0x21a
    prev=[], succ=[0x222, 0x226]
    =================================
    0x21b: v21b = CALLVALUE 
    0x21d: v21d = ISZERO v21b
    0x21e: v21e(0x226) = CONST 
    0x221: JUMPI v21e(0x226), v21d

    Begin block 0x222
    prev=[0x21a], succ=[]
    =================================
    0x222: v222(0x0) = CONST 
    0x225: REVERT v222(0x0), v222(0x0)

    Begin block 0x226
    prev=[0x21a], succ=[0x265]
    =================================
    0x228: v228(0x265) = CONST 
    0x22b: v22b(0x4) = CONST 
    0x22e: v22e = CALLDATASIZE 
    0x22f: v22f = SUB v22e, v22b(0x4)
    0x231: v231 = ADD v22b(0x4), v22f
    0x235: v235 = CALLDATALOAD v22b(0x4)
    0x236: v236(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24b: v24b = AND v236(0xffffffffffffffffffffffffffffffffffffffff), v235
    0x24d: v24d(0x20) = CONST 
    0x24f: v24f(0x24) = ADD v24d(0x20), v22b(0x4)
    0x255: v255 = CALLDATALOAD v24f(0x24)
    0x257: v257(0x20) = CONST 
    0x259: v259(0x44) = ADD v257(0x20), v24f(0x24)
    0x261: v261(0xc87) = CONST 
    0x264: v264_0 = CALLPRIVATE v261(0xc87), v255, v24b, v228(0x265)

    Begin block 0x265
    prev=[0x226], succ=[]
    =================================
    0x266: v266(0x40) = CONST 
    0x268: v268 = MLOAD v266(0x40)
    0x26b: v26b = ISZERO v264_0
    0x26c: v26c = ISZERO v26b
    0x26d: v26d = ISZERO v26c
    0x26e: v26e = ISZERO v26d
    0x270: MSTORE v268, v26e
    0x271: v271(0x20) = CONST 
    0x273: v273 = ADD v271(0x20), v268
    0x277: v277(0x40) = CONST 
    0x279: v279 = MLOAD v277(0x40)
    0x27c: v27c = SUB v273, v279
    0x27e: RETURN v279, v27c

}

function totalSupply()() public {
    Begin block 0x27f
    prev=[], succ=[0x287, 0x28b]
    =================================
    0x280: v280 = CALLVALUE 
    0x282: v282 = ISZERO v280
    0x283: v283(0x28b) = CONST 
    0x286: JUMPI v283(0x28b), v282

    Begin block 0x287
    prev=[0x27f], succ=[]
    =================================
    0x287: v287(0x0) = CONST 
    0x28a: REVERT v287(0x0), v287(0x0)

    Begin block 0x28b
    prev=[0x27f], succ=[0xd14]
    =================================
    0x28d: v28d(0x294) = CONST 
    0x290: v290(0xd14) = CONST 
    0x293: JUMP v290(0xd14)

    Begin block 0xd14
    prev=[0x28b], succ=[0x294]
    =================================
    0xd15: vd15(0x4) = CONST 
    0xd17: vd17 = SLOAD vd15(0x4)
    0xd19: JUMP v28d(0x294)

    Begin block 0x294
    prev=[0xd14], succ=[]
    =================================
    0x295: v295(0x40) = CONST 
    0x297: v297 = MLOAD v295(0x40)
    0x29b: MSTORE v297, vd17
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e = ADD v29c(0x20), v297
    0x2a2: v2a2(0x40) = CONST 
    0x2a4: v2a4 = MLOAD v2a2(0x40)
    0x2a7: v2a7 = SUB v29e, v2a4
    0x2a9: RETURN v2a4, v2a7

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2aa
    prev=[], succ=[0x2b2, 0x2b6]
    =================================
    0x2ab: v2ab = CALLVALUE 
    0x2ad: v2ad = ISZERO v2ab
    0x2ae: v2ae(0x2b6) = CONST 
    0x2b1: JUMPI v2ae(0x2b6), v2ad

    Begin block 0x2b2
    prev=[0x2aa], succ=[]
    =================================
    0x2b2: v2b2(0x0) = CONST 
    0x2b5: REVERT v2b2(0x0), v2b2(0x0)

    Begin block 0x2b6
    prev=[0x2aa], succ=[0xd1a]
    =================================
    0x2b8: v2b8(0x315) = CONST 
    0x2bb: v2bb(0x4) = CONST 
    0x2be: v2be = CALLDATASIZE 
    0x2bf: v2bf = SUB v2be, v2bb(0x4)
    0x2c1: v2c1 = ADD v2bb(0x4), v2bf
    0x2c5: v2c5 = CALLDATALOAD v2bb(0x4)
    0x2c6: v2c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2db: v2db = AND v2c6(0xffffffffffffffffffffffffffffffffffffffff), v2c5
    0x2dd: v2dd(0x20) = CONST 
    0x2df: v2df(0x24) = ADD v2dd(0x20), v2bb(0x4)
    0x2e5: v2e5 = CALLDATALOAD v2df(0x24)
    0x2e6: v2e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fb: v2fb = AND v2e6(0xffffffffffffffffffffffffffffffffffffffff), v2e5
    0x2fd: v2fd(0x20) = CONST 
    0x2ff: v2ff(0x44) = ADD v2fd(0x20), v2df(0x24)
    0x305: v305 = CALLDATALOAD v2ff(0x44)
    0x307: v307(0x20) = CONST 
    0x309: v309(0x64) = ADD v307(0x20), v2ff(0x44)
    0x311: v311(0xd1a) = CONST 
    0x314: JUMP v311(0xd1a)

    Begin block 0xd1a
    prev=[0x2b6], succ=[0xda3, 0xda7]
    =================================
    0xd1b: vd1b(0x0) = CONST 
    0xd1d: vd1d(0x6) = CONST 
    0xd1f: vd1f(0x0) = CONST 
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), v2db
    0xd38: vd38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4d: vd4d = AND vd38(0xffffffffffffffffffffffffffffffffffffffff), vd37
    0xd4f: MSTORE vd1f(0x0), vd4d
    0xd50: vd50(0x20) = CONST 
    0xd52: vd52(0x20) = ADD vd50(0x20), vd1f(0x0)
    0xd55: MSTORE vd52(0x20), vd1d(0x6)
    0xd56: vd56(0x20) = CONST 
    0xd58: vd58(0x40) = ADD vd56(0x20), vd52(0x20)
    0xd59: vd59(0x0) = CONST 
    0xd5b: vd5b = SHA3 vd59(0x0), vd58(0x40)
    0xd5c: vd5c(0x0) = CONST 
    0xd5e: vd5e = CALLER 
    0xd5f: vd5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd74: vd74 = AND vd5f(0xffffffffffffffffffffffffffffffffffffffff), vd5e
    0xd75: vd75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8a: vd8a = AND vd75(0xffffffffffffffffffffffffffffffffffffffff), vd74
    0xd8c: MSTORE vd5c(0x0), vd8a
    0xd8d: vd8d(0x20) = CONST 
    0xd8f: vd8f(0x20) = ADD vd8d(0x20), vd5c(0x0)
    0xd92: MSTORE vd8f(0x20), vd5b
    0xd93: vd93(0x20) = CONST 
    0xd95: vd95(0x40) = ADD vd93(0x20), vd8f(0x20)
    0xd96: vd96(0x0) = CONST 
    0xd98: vd98 = SHA3 vd96(0x0), vd95(0x40)
    0xd99: vd99 = SLOAD vd98
    0xd9b: vd9b = GT v305, vd99
    0xd9c: vd9c = ISZERO vd9b
    0xd9d: vd9d = ISZERO vd9c
    0xd9e: vd9e = ISZERO vd9d
    0xd9f: vd9f(0xda7) = CONST 
    0xda2: JUMPI vd9f(0xda7), vd9e

    Begin block 0xda3
    prev=[0xd1a], succ=[]
    =================================
    0xda3: vda3(0x0) = CONST 
    0xda6: REVERT vda3(0x0), vda3(0x0)

    Begin block 0xda7
    prev=[0xd1a], succ=[0xe3c]
    =================================
    0xda9: vda9(0x6) = CONST 
    0xdab: vdab(0x0) = CONST 
    0xdae: vdae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc3: vdc3 = AND vdae(0xffffffffffffffffffffffffffffffffffffffff), v2db
    0xdc4: vdc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd9: vdd9 = AND vdc4(0xffffffffffffffffffffffffffffffffffffffff), vdc3
    0xddb: MSTORE vdab(0x0), vdd9
    0xddc: vddc(0x20) = CONST 
    0xdde: vdde(0x20) = ADD vddc(0x20), vdab(0x0)
    0xde1: MSTORE vdde(0x20), vda9(0x6)
    0xde2: vde2(0x20) = CONST 
    0xde4: vde4(0x40) = ADD vde2(0x20), vdde(0x20)
    0xde5: vde5(0x0) = CONST 
    0xde7: vde7 = SHA3 vde5(0x0), vde4(0x40)
    0xde8: vde8(0x0) = CONST 
    0xdea: vdea = CALLER 
    0xdeb: vdeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe00: ve00 = AND vdeb(0xffffffffffffffffffffffffffffffffffffffff), vdea
    0xe01: ve01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe16: ve16 = AND ve01(0xffffffffffffffffffffffffffffffffffffffff), ve00
    0xe18: MSTORE vde8(0x0), ve16
    0xe19: ve19(0x20) = CONST 
    0xe1b: ve1b(0x20) = ADD ve19(0x20), vde8(0x0)
    0xe1e: MSTORE ve1b(0x20), vde7
    0xe1f: ve1f(0x20) = CONST 
    0xe21: ve21(0x40) = ADD ve1f(0x20), ve1b(0x20)
    0xe22: ve22(0x0) = CONST 
    0xe24: ve24 = SHA3 ve22(0x0), ve21(0x40)
    0xe25: ve25(0x0) = CONST 
    0xe29: ve29 = SLOAD ve24
    0xe2a: ve2a = SUB ve29, v305
    0xe30: SSTORE ve24, ve2a
    0xe32: ve32(0xe3c) = CONST 
    0xe38: ve38(0x8c3) = CONST 
    0xe3b: CALLPRIVATE ve38(0x8c3), v305, v2fb, v2db, ve32(0xe3c)

    Begin block 0xe3c
    prev=[0xda7], succ=[0x315]
    =================================
    0xe3d: ve3d(0x1) = CONST 
    0xe46: JUMP v2b8(0x315)

    Begin block 0x315
    prev=[0xe3c], succ=[]
    =================================
    0x316: v316(0x40) = CONST 
    0x318: v318 = MLOAD v316(0x40)
    0x31b: v31b = ISZERO ve3d(0x1)
    0x31c: v31c = ISZERO v31b
    0x31d: v31d = ISZERO v31c
    0x31e: v31e = ISZERO v31d
    0x320: MSTORE v318, v31e
    0x321: v321(0x20) = CONST 
    0x323: v323 = ADD v321(0x20), v318
    0x327: v327(0x40) = CONST 
    0x329: v329 = MLOAD v327(0x40)
    0x32c: v32c = SUB v323, v329
    0x32e: RETURN v329, v32c

}

function decimals()() public {
    Begin block 0x32f
    prev=[], succ=[0x337, 0x33b]
    =================================
    0x330: v330 = CALLVALUE 
    0x332: v332 = ISZERO v330
    0x333: v333(0x33b) = CONST 
    0x336: JUMPI v333(0x33b), v332

    Begin block 0x337
    prev=[0x32f], succ=[]
    =================================
    0x337: v337(0x0) = CONST 
    0x33a: REVERT v337(0x0), v337(0x0)

    Begin block 0x33b
    prev=[0x32f], succ=[0xe47]
    =================================
    0x33d: v33d(0x344) = CONST 
    0x340: v340(0xe47) = CONST 
    0x343: JUMP v340(0xe47)

    Begin block 0xe47
    prev=[0x33b], succ=[0x344]
    =================================
    0xe48: ve48(0x3) = CONST 
    0xe4a: ve4a(0x0) = CONST 
    0xe4d: ve4d = SLOAD ve48(0x3)
    0xe4f: ve4f(0x100) = CONST 
    0xe52: ve52(0x1) = EXP ve4f(0x100), ve4a(0x0)
    0xe54: ve54 = DIV ve4d, ve52(0x1)
    0xe55: ve55(0xff) = CONST 
    0xe57: ve57 = AND ve55(0xff), ve54
    0xe59: JUMP v33d(0x344)

    Begin block 0x344
    prev=[0xe47], succ=[]
    =================================
    0x345: v345(0x40) = CONST 
    0x347: v347 = MLOAD v345(0x40)
    0x34a: v34a(0xff) = CONST 
    0x34c: v34c = AND v34a(0xff), ve57
    0x34d: v34d(0xff) = CONST 
    0x34f: v34f = AND v34d(0xff), v34c
    0x351: MSTORE v347, v34f
    0x352: v352(0x20) = CONST 
    0x354: v354 = ADD v352(0x20), v347
    0x358: v358(0x40) = CONST 
    0x35a: v35a = MLOAD v358(0x40)
    0x35d: v35d = SUB v354, v35a
    0x35f: RETURN v35a, v35d

}

function withdrawEther(uint256)() public {
    Begin block 0x360
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x361: v361 = CALLVALUE 
    0x363: v363 = ISZERO v361
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x360], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x360], succ=[0x38b]
    =================================
    0x36e: v36e(0x38b) = CONST 
    0x371: v371(0x4) = CONST 
    0x374: v374 = CALLDATASIZE 
    0x375: v375 = SUB v374, v371(0x4)
    0x377: v377 = ADD v371(0x4), v375
    0x37b: v37b = CALLDATALOAD v371(0x4)
    0x37d: v37d(0x20) = CONST 
    0x37f: v37f(0x24) = ADD v37d(0x20), v371(0x4)
    0x387: v387(0xe5a) = CONST 
    0x38a: CALLPRIVATE v387(0xe5a), v37b, v36e(0x38b)

    Begin block 0x38b
    prev=[0x36c], succ=[]
    =================================
    0x38c: STOP 

}

function burn(uint256)() public {
    Begin block 0x38d
    prev=[], succ=[0x395, 0x399]
    =================================
    0x38e: v38e = CALLVALUE 
    0x390: v390 = ISZERO v38e
    0x391: v391(0x399) = CONST 
    0x394: JUMPI v391(0x399), v390

    Begin block 0x395
    prev=[0x38d], succ=[]
    =================================
    0x395: v395(0x0) = CONST 
    0x398: REVERT v395(0x0), v395(0x0)

    Begin block 0x399
    prev=[0x38d], succ=[0xf20]
    =================================
    0x39b: v39b(0x3b8) = CONST 
    0x39e: v39e(0x4) = CONST 
    0x3a1: v3a1 = CALLDATASIZE 
    0x3a2: v3a2 = SUB v3a1, v39e(0x4)
    0x3a4: v3a4 = ADD v39e(0x4), v3a2
    0x3a8: v3a8 = CALLDATALOAD v39e(0x4)
    0x3aa: v3aa(0x20) = CONST 
    0x3ac: v3ac(0x24) = ADD v3aa(0x20), v39e(0x4)
    0x3b4: v3b4(0xf20) = CONST 
    0x3b7: JUMP v3b4(0xf20)

    Begin block 0xf20
    prev=[0x399], succ=[0xf6c, 0xf70]
    =================================
    0xf21: vf21(0x0) = CONST 
    0xf24: vf24(0x5) = CONST 
    0xf26: vf26(0x0) = CONST 
    0xf28: vf28 = CALLER 
    0xf29: vf29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3e: vf3e = AND vf29(0xffffffffffffffffffffffffffffffffffffffff), vf28
    0xf3f: vf3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf54: vf54 = AND vf3f(0xffffffffffffffffffffffffffffffffffffffff), vf3e
    0xf56: MSTORE vf26(0x0), vf54
    0xf57: vf57(0x20) = CONST 
    0xf59: vf59(0x20) = ADD vf57(0x20), vf26(0x0)
    0xf5c: MSTORE vf59(0x20), vf24(0x5)
    0xf5d: vf5d(0x20) = CONST 
    0xf5f: vf5f(0x40) = ADD vf5d(0x20), vf59(0x20)
    0xf60: vf60(0x0) = CONST 
    0xf62: vf62 = SHA3 vf60(0x0), vf5f(0x40)
    0xf63: vf63 = SLOAD vf62
    0xf64: vf64 = LT vf63, v3a8
    0xf65: vf65 = ISZERO vf64
    0xf66: vf66 = ISZERO vf65
    0xf67: vf67 = ISZERO vf66
    0xf68: vf68(0xf70) = CONST 
    0xf6b: JUMPI vf68(0xf70), vf67

    Begin block 0xf6c
    prev=[0xf20], succ=[]
    =================================
    0xf6c: vf6c(0x0) = CONST 
    0xf6f: REVERT vf6c(0x0), vf6c(0x0)

    Begin block 0xf70
    prev=[0xf20], succ=[0x3b8]
    =================================
    0xf72: vf72(0x5) = CONST 
    0xf74: vf74(0x0) = CONST 
    0xf76: vf76 = CALLER 
    0xf77: vf77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8c: vf8c = AND vf77(0xffffffffffffffffffffffffffffffffffffffff), vf76
    0xf8d: vf8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa2: vfa2 = AND vf8d(0xffffffffffffffffffffffffffffffffffffffff), vf8c
    0xfa4: MSTORE vf74(0x0), vfa2
    0xfa5: vfa5(0x20) = CONST 
    0xfa7: vfa7(0x20) = ADD vfa5(0x20), vf74(0x0)
    0xfaa: MSTORE vfa7(0x20), vf72(0x5)
    0xfab: vfab(0x20) = CONST 
    0xfad: vfad(0x40) = ADD vfab(0x20), vfa7(0x20)
    0xfae: vfae(0x0) = CONST 
    0xfb0: vfb0 = SHA3 vfae(0x0), vfad(0x40)
    0xfb1: vfb1(0x0) = CONST 
    0xfb5: vfb5 = SLOAD vfb0
    0xfb6: vfb6 = SUB vfb5, v3a8
    0xfbc: SSTORE vfb0, vfb6
    0xfbf: vfbf(0x4) = CONST 
    0xfc1: vfc1(0x0) = CONST 
    0xfc5: vfc5 = SLOAD vfbf(0x4)
    0xfc6: vfc6 = SUB vfc5, v3a8
    0xfcc: SSTORE vfbf(0x4), vfc6
    0xfce: vfce = CALLER 
    0xfcf: vfcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe4: vfe4 = AND vfcf(0xffffffffffffffffffffffffffffffffffffffff), vfce
    0xfe5: vfe5(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1007: v1007(0x40) = CONST 
    0x1009: v1009 = MLOAD v1007(0x40)
    0x100d: MSTORE v1009, v3a8
    0x100e: v100e(0x20) = CONST 
    0x1010: v1010 = ADD v100e(0x20), v1009
    0x1014: v1014(0x40) = CONST 
    0x1016: v1016 = MLOAD v1014(0x40)
    0x1019: v1019 = SUB v1010, v1016
    0x101b: LOG2 v1016, v1019, vfe5(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vfe4
    0x101c: v101c(0x1) = CONST 
    0x1023: JUMP v39b(0x3b8)

    Begin block 0x3b8
    prev=[0xf70], succ=[]
    =================================
    0x3b9: v3b9(0x40) = CONST 
    0x3bb: v3bb = MLOAD v3b9(0x40)
    0x3be: v3be = ISZERO v101c(0x1)
    0x3bf: v3bf = ISZERO v3be
    0x3c0: v3c0 = ISZERO v3bf
    0x3c1: v3c1 = ISZERO v3c0
    0x3c3: MSTORE v3bb, v3c1
    0x3c4: v3c4(0x20) = CONST 
    0x3c6: v3c6 = ADD v3c4(0x20), v3bb
    0x3ca: v3ca(0x40) = CONST 
    0x3cc: v3cc = MLOAD v3ca(0x40)
    0x3cf: v3cf = SUB v3c6, v3cc
    0x3d1: RETURN v3cc, v3cf

}

function sellPrice()() public {
    Begin block 0x3d2
    prev=[], succ=[0x3da, 0x3de]
    =================================
    0x3d3: v3d3 = CALLVALUE 
    0x3d5: v3d5 = ISZERO v3d3
    0x3d6: v3d6(0x3de) = CONST 
    0x3d9: JUMPI v3d6(0x3de), v3d5

    Begin block 0x3da
    prev=[0x3d2], succ=[]
    =================================
    0x3da: v3da(0x0) = CONST 
    0x3dd: REVERT v3da(0x0), v3da(0x0)

    Begin block 0x3de
    prev=[0x3d2], succ=[0x1024]
    =================================
    0x3e0: v3e0(0x3e7) = CONST 
    0x3e3: v3e3(0x1024) = CONST 
    0x3e6: JUMP v3e3(0x1024)

    Begin block 0x1024
    prev=[0x3de], succ=[0x3e7]
    =================================
    0x1025: v1025(0x7) = CONST 
    0x1027: v1027 = SLOAD v1025(0x7)
    0x1029: JUMP v3e0(0x3e7)

    Begin block 0x3e7
    prev=[0x1024], succ=[]
    =================================
    0x3e8: v3e8(0x40) = CONST 
    0x3ea: v3ea = MLOAD v3e8(0x40)
    0x3ee: MSTORE v3ea, v1027
    0x3ef: v3ef(0x20) = CONST 
    0x3f1: v3f1 = ADD v3ef(0x20), v3ea
    0x3f5: v3f5(0x40) = CONST 
    0x3f7: v3f7 = MLOAD v3f5(0x40)
    0x3fa: v3fa = SUB v3f1, v3f7
    0x3fc: RETURN v3f7, v3fa

}

function balanceOf(address)() public {
    Begin block 0x3fd
    prev=[], succ=[0x405, 0x409]
    =================================
    0x3fe: v3fe = CALLVALUE 
    0x400: v400 = ISZERO v3fe
    0x401: v401(0x409) = CONST 
    0x404: JUMPI v401(0x409), v400

    Begin block 0x405
    prev=[0x3fd], succ=[]
    =================================
    0x405: v405(0x0) = CONST 
    0x408: REVERT v405(0x0), v405(0x0)

    Begin block 0x409
    prev=[0x3fd], succ=[0x102a]
    =================================
    0x40b: v40b(0x43e) = CONST 
    0x40e: v40e(0x4) = CONST 
    0x411: v411 = CALLDATASIZE 
    0x412: v412 = SUB v411, v40e(0x4)
    0x414: v414 = ADD v40e(0x4), v412
    0x418: v418 = CALLDATALOAD v40e(0x4)
    0x419: v419(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42e: v42e = AND v419(0xffffffffffffffffffffffffffffffffffffffff), v418
    0x430: v430(0x20) = CONST 
    0x432: v432(0x24) = ADD v430(0x20), v40e(0x4)
    0x43a: v43a(0x102a) = CONST 
    0x43d: JUMP v43a(0x102a)

    Begin block 0x102a
    prev=[0x409], succ=[0x43e]
    =================================
    0x102b: v102b(0x5) = CONST 
    0x102d: v102d(0x20) = CONST 
    0x102f: MSTORE v102d(0x20), v102b(0x5)
    0x1031: v1031(0x0) = CONST 
    0x1033: MSTORE v1031(0x0), v42e
    0x1034: v1034(0x40) = CONST 
    0x1036: v1036(0x0) = CONST 
    0x1038: v1038 = SHA3 v1036(0x0), v1034(0x40)
    0x1039: v1039(0x0) = CONST 
    0x103f: v103f = SLOAD v1038
    0x1041: JUMP v40b(0x43e)

    Begin block 0x43e
    prev=[0x102a], succ=[]
    =================================
    0x43f: v43f(0x40) = CONST 
    0x441: v441 = MLOAD v43f(0x40)
    0x445: MSTORE v441, v103f
    0x446: v446(0x20) = CONST 
    0x448: v448 = ADD v446(0x20), v441
    0x44c: v44c(0x40) = CONST 
    0x44e: v44e = MLOAD v44c(0x40)
    0x451: v451 = SUB v448, v44e
    0x453: RETURN v44e, v451

}

function mintToken(address,uint256)() public {
    Begin block 0x454
    prev=[], succ=[0x45c, 0x460]
    =================================
    0x455: v455 = CALLVALUE 
    0x457: v457 = ISZERO v455
    0x458: v458(0x460) = CONST 
    0x45b: JUMPI v458(0x460), v457

    Begin block 0x45c
    prev=[0x454], succ=[]
    =================================
    0x45c: v45c(0x0) = CONST 
    0x45f: REVERT v45c(0x0), v45c(0x0)

    Begin block 0x460
    prev=[0x454], succ=[0x1042]
    =================================
    0x462: v462(0x49f) = CONST 
    0x465: v465(0x4) = CONST 
    0x468: v468 = CALLDATASIZE 
    0x469: v469 = SUB v468, v465(0x4)
    0x46b: v46b = ADD v465(0x4), v469
    0x46f: v46f = CALLDATALOAD v465(0x4)
    0x470: v470(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x485: v485 = AND v470(0xffffffffffffffffffffffffffffffffffffffff), v46f
    0x487: v487(0x20) = CONST 
    0x489: v489(0x24) = ADD v487(0x20), v465(0x4)
    0x48f: v48f = CALLDATALOAD v489(0x24)
    0x491: v491(0x20) = CONST 
    0x493: v493(0x44) = ADD v491(0x20), v489(0x24)
    0x49b: v49b(0x1042) = CONST 
    0x49e: JUMP v49b(0x1042)

    Begin block 0x1042
    prev=[0x460], succ=[0x1099, 0x109d]
    =================================
    0x1043: v1043(0x0) = CONST 
    0x1047: v1047 = SLOAD v1043(0x0)
    0x1049: v1049(0x100) = CONST 
    0x104c: v104c(0x1) = EXP v1049(0x100), v1043(0x0)
    0x104e: v104e = DIV v1047, v104c(0x1)
    0x104f: v104f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1064: v1064 = AND v104f(0xffffffffffffffffffffffffffffffffffffffff), v104e
    0x1065: v1065(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107a: v107a = AND v1065(0xffffffffffffffffffffffffffffffffffffffff), v1064
    0x107b: v107b = CALLER 
    0x107c: v107c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1091: v1091 = AND v107c(0xffffffffffffffffffffffffffffffffffffffff), v107b
    0x1092: v1092 = EQ v1091, v107a
    0x1093: v1093 = ISZERO v1092
    0x1094: v1094 = ISZERO v1093
    0x1095: v1095(0x109d) = CONST 
    0x1098: JUMPI v1095(0x109d), v1094

    Begin block 0x1099
    prev=[0x1042], succ=[]
    =================================
    0x1099: v1099(0x0) = CONST 
    0x109c: REVERT v1099(0x0), v1099(0x0)

    Begin block 0x109d
    prev=[0x1042], succ=[0x49f]
    =================================
    0x109f: v109f(0x5) = CONST 
    0x10a1: v10a1(0x0) = CONST 
    0x10a4: v10a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b9: v10b9 = AND v10a4(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x10ba: v10ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cf: v10cf = AND v10ba(0xffffffffffffffffffffffffffffffffffffffff), v10b9
    0x10d1: MSTORE v10a1(0x0), v10cf
    0x10d2: v10d2(0x20) = CONST 
    0x10d4: v10d4(0x20) = ADD v10d2(0x20), v10a1(0x0)
    0x10d7: MSTORE v10d4(0x20), v109f(0x5)
    0x10d8: v10d8(0x20) = CONST 
    0x10da: v10da(0x40) = ADD v10d8(0x20), v10d4(0x20)
    0x10db: v10db(0x0) = CONST 
    0x10dd: v10dd = SHA3 v10db(0x0), v10da(0x40)
    0x10de: v10de(0x0) = CONST 
    0x10e2: v10e2 = SLOAD v10dd
    0x10e3: v10e3 = ADD v10e2, v48f
    0x10e9: SSTORE v10dd, v10e3
    0x10ec: v10ec(0x4) = CONST 
    0x10ee: v10ee(0x0) = CONST 
    0x10f2: v10f2 = SLOAD v10ec(0x4)
    0x10f3: v10f3 = ADD v10f2, v48f
    0x10f9: SSTORE v10ec(0x4), v10f3
    0x10fb: v10fb = ADDRESS 
    0x10fc: v10fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1111: v1111 = AND v10fc(0xffffffffffffffffffffffffffffffffffffffff), v10fb
    0x1112: v1112(0x0) = CONST 
    0x1114: v1114(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1136: v1136(0x40) = CONST 
    0x1138: v1138 = MLOAD v1136(0x40)
    0x113c: MSTORE v1138, v48f
    0x113d: v113d(0x20) = CONST 
    0x113f: v113f = ADD v113d(0x20), v1138
    0x1143: v1143(0x40) = CONST 
    0x1145: v1145 = MLOAD v1143(0x40)
    0x1148: v1148 = SUB v113f, v1145
    0x114a: LOG3 v1145, v1148, v1114(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1112(0x0), v1111
    0x114c: v114c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1161: v1161 = AND v114c(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x1162: v1162 = ADDRESS 
    0x1163: v1163(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1178: v1178 = AND v1163(0xffffffffffffffffffffffffffffffffffffffff), v1162
    0x1179: v1179(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x119b: v119b(0x40) = CONST 
    0x119d: v119d = MLOAD v119b(0x40)
    0x11a1: MSTORE v119d, v48f
    0x11a2: v11a2(0x20) = CONST 
    0x11a4: v11a4 = ADD v11a2(0x20), v119d
    0x11a8: v11a8(0x40) = CONST 
    0x11aa: v11aa = MLOAD v11a8(0x40)
    0x11ad: v11ad = SUB v11a4, v11aa
    0x11af: LOG3 v11aa, v11ad, v1179(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1178, v1161
    0x11b2: JUMP v462(0x49f)

    Begin block 0x49f
    prev=[0x109d], succ=[]
    =================================
    0x4a0: STOP 

}

function burnFrom(address,uint256)() public {
    Begin block 0x4a1
    prev=[], succ=[0x4a9, 0x4ad]
    =================================
    0x4a2: v4a2 = CALLVALUE 
    0x4a4: v4a4 = ISZERO v4a2
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a8: JUMPI v4a5(0x4ad), v4a4

    Begin block 0x4a9
    prev=[0x4a1], succ=[]
    =================================
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: REVERT v4a9(0x0), v4a9(0x0)

    Begin block 0x4ad
    prev=[0x4a1], succ=[0x11b3]
    =================================
    0x4af: v4af(0x4ec) = CONST 
    0x4b2: v4b2(0x4) = CONST 
    0x4b5: v4b5 = CALLDATASIZE 
    0x4b6: v4b6 = SUB v4b5, v4b2(0x4)
    0x4b8: v4b8 = ADD v4b2(0x4), v4b6
    0x4bc: v4bc = CALLDATALOAD v4b2(0x4)
    0x4bd: v4bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d2: v4d2 = AND v4bd(0xffffffffffffffffffffffffffffffffffffffff), v4bc
    0x4d4: v4d4(0x20) = CONST 
    0x4d6: v4d6(0x24) = ADD v4d4(0x20), v4b2(0x4)
    0x4dc: v4dc = CALLDATALOAD v4d6(0x24)
    0x4de: v4de(0x20) = CONST 
    0x4e0: v4e0(0x44) = ADD v4de(0x20), v4d6(0x24)
    0x4e8: v4e8(0x11b3) = CONST 
    0x4eb: JUMP v4e8(0x11b3)

    Begin block 0x11b3
    prev=[0x4ad], succ=[0x11ff, 0x1203]
    =================================
    0x11b4: v11b4(0x0) = CONST 
    0x11b7: v11b7(0x5) = CONST 
    0x11b9: v11b9(0x0) = CONST 
    0x11bc: v11bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d1: v11d1 = AND v11bc(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x11d2: v11d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e7: v11e7 = AND v11d2(0xffffffffffffffffffffffffffffffffffffffff), v11d1
    0x11e9: MSTORE v11b9(0x0), v11e7
    0x11ea: v11ea(0x20) = CONST 
    0x11ec: v11ec(0x20) = ADD v11ea(0x20), v11b9(0x0)
    0x11ef: MSTORE v11ec(0x20), v11b7(0x5)
    0x11f0: v11f0(0x20) = CONST 
    0x11f2: v11f2(0x40) = ADD v11f0(0x20), v11ec(0x20)
    0x11f3: v11f3(0x0) = CONST 
    0x11f5: v11f5 = SHA3 v11f3(0x0), v11f2(0x40)
    0x11f6: v11f6 = SLOAD v11f5
    0x11f7: v11f7 = LT v11f6, v4dc
    0x11f8: v11f8 = ISZERO v11f7
    0x11f9: v11f9 = ISZERO v11f8
    0x11fa: v11fa = ISZERO v11f9
    0x11fb: v11fb(0x1203) = CONST 
    0x11fe: JUMPI v11fb(0x1203), v11fa

    Begin block 0x11ff
    prev=[0x11b3], succ=[]
    =================================
    0x11ff: v11ff(0x0) = CONST 
    0x1202: REVERT v11ff(0x0), v11ff(0x0)

    Begin block 0x1203
    prev=[0x11b3], succ=[0x128a, 0x128e]
    =================================
    0x1204: v1204(0x6) = CONST 
    0x1206: v1206(0x0) = CONST 
    0x1209: v1209(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121e: v121e = AND v1209(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x121f: v121f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1234: v1234 = AND v121f(0xffffffffffffffffffffffffffffffffffffffff), v121e
    0x1236: MSTORE v1206(0x0), v1234
    0x1237: v1237(0x20) = CONST 
    0x1239: v1239(0x20) = ADD v1237(0x20), v1206(0x0)
    0x123c: MSTORE v1239(0x20), v1204(0x6)
    0x123d: v123d(0x20) = CONST 
    0x123f: v123f(0x40) = ADD v123d(0x20), v1239(0x20)
    0x1240: v1240(0x0) = CONST 
    0x1242: v1242 = SHA3 v1240(0x0), v123f(0x40)
    0x1243: v1243(0x0) = CONST 
    0x1245: v1245 = CALLER 
    0x1246: v1246(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125b: v125b = AND v1246(0xffffffffffffffffffffffffffffffffffffffff), v1245
    0x125c: v125c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1271: v1271 = AND v125c(0xffffffffffffffffffffffffffffffffffffffff), v125b
    0x1273: MSTORE v1243(0x0), v1271
    0x1274: v1274(0x20) = CONST 
    0x1276: v1276(0x20) = ADD v1274(0x20), v1243(0x0)
    0x1279: MSTORE v1276(0x20), v1242
    0x127a: v127a(0x20) = CONST 
    0x127c: v127c(0x40) = ADD v127a(0x20), v1276(0x20)
    0x127d: v127d(0x0) = CONST 
    0x127f: v127f = SHA3 v127d(0x0), v127c(0x40)
    0x1280: v1280 = SLOAD v127f
    0x1282: v1282 = GT v4dc, v1280
    0x1283: v1283 = ISZERO v1282
    0x1284: v1284 = ISZERO v1283
    0x1285: v1285 = ISZERO v1284
    0x1286: v1286(0x128e) = CONST 
    0x1289: JUMPI v1286(0x128e), v1285

    Begin block 0x128a
    prev=[0x1203], succ=[]
    =================================
    0x128a: v128a(0x0) = CONST 
    0x128d: REVERT v128a(0x0), v128a(0x0)

    Begin block 0x128e
    prev=[0x1203], succ=[0x4ec]
    =================================
    0x1290: v1290(0x5) = CONST 
    0x1292: v1292(0x0) = CONST 
    0x1295: v1295(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12aa: v12aa = AND v1295(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x12ab: v12ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c0: v12c0 = AND v12ab(0xffffffffffffffffffffffffffffffffffffffff), v12aa
    0x12c2: MSTORE v1292(0x0), v12c0
    0x12c3: v12c3(0x20) = CONST 
    0x12c5: v12c5(0x20) = ADD v12c3(0x20), v1292(0x0)
    0x12c8: MSTORE v12c5(0x20), v1290(0x5)
    0x12c9: v12c9(0x20) = CONST 
    0x12cb: v12cb(0x40) = ADD v12c9(0x20), v12c5(0x20)
    0x12cc: v12cc(0x0) = CONST 
    0x12ce: v12ce = SHA3 v12cc(0x0), v12cb(0x40)
    0x12cf: v12cf(0x0) = CONST 
    0x12d3: v12d3 = SLOAD v12ce
    0x12d4: v12d4 = SUB v12d3, v4dc
    0x12da: SSTORE v12ce, v12d4
    0x12dd: v12dd(0x6) = CONST 
    0x12df: v12df(0x0) = CONST 
    0x12e2: v12e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f7: v12f7 = AND v12e2(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x12f8: v12f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130d: v130d = AND v12f8(0xffffffffffffffffffffffffffffffffffffffff), v12f7
    0x130f: MSTORE v12df(0x0), v130d
    0x1310: v1310(0x20) = CONST 
    0x1312: v1312(0x20) = ADD v1310(0x20), v12df(0x0)
    0x1315: MSTORE v1312(0x20), v12dd(0x6)
    0x1316: v1316(0x20) = CONST 
    0x1318: v1318(0x40) = ADD v1316(0x20), v1312(0x20)
    0x1319: v1319(0x0) = CONST 
    0x131b: v131b = SHA3 v1319(0x0), v1318(0x40)
    0x131c: v131c(0x0) = CONST 
    0x131e: v131e = CALLER 
    0x131f: v131f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1334: v1334 = AND v131f(0xffffffffffffffffffffffffffffffffffffffff), v131e
    0x1335: v1335(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x134a: v134a = AND v1335(0xffffffffffffffffffffffffffffffffffffffff), v1334
    0x134c: MSTORE v131c(0x0), v134a
    0x134d: v134d(0x20) = CONST 
    0x134f: v134f(0x20) = ADD v134d(0x20), v131c(0x0)
    0x1352: MSTORE v134f(0x20), v131b
    0x1353: v1353(0x20) = CONST 
    0x1355: v1355(0x40) = ADD v1353(0x20), v134f(0x20)
    0x1356: v1356(0x0) = CONST 
    0x1358: v1358 = SHA3 v1356(0x0), v1355(0x40)
    0x1359: v1359(0x0) = CONST 
    0x135d: v135d = SLOAD v1358
    0x135e: v135e = SUB v135d, v4dc
    0x1364: SSTORE v1358, v135e
    0x1367: v1367(0x4) = CONST 
    0x1369: v1369(0x0) = CONST 
    0x136d: v136d = SLOAD v1367(0x4)
    0x136e: v136e = SUB v136d, v4dc
    0x1374: SSTORE v1367(0x4), v136e
    0x1377: v1377(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138c: v138c = AND v1377(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x138d: v138d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x13af: v13af(0x40) = CONST 
    0x13b1: v13b1 = MLOAD v13af(0x40)
    0x13b5: MSTORE v13b1, v4dc
    0x13b6: v13b6(0x20) = CONST 
    0x13b8: v13b8 = ADD v13b6(0x20), v13b1
    0x13bc: v13bc(0x40) = CONST 
    0x13be: v13be = MLOAD v13bc(0x40)
    0x13c1: v13c1 = SUB v13b8, v13be
    0x13c3: LOG2 v13be, v13c1, v138d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v138c
    0x13c4: v13c4(0x1) = CONST 
    0x13cc: JUMP v4af(0x4ec)

    Begin block 0x4ec
    prev=[0x128e], succ=[]
    =================================
    0x4ed: v4ed(0x40) = CONST 
    0x4ef: v4ef = MLOAD v4ed(0x40)
    0x4f2: v4f2 = ISZERO v13c4(0x1)
    0x4f3: v4f3 = ISZERO v4f2
    0x4f4: v4f4 = ISZERO v4f3
    0x4f5: v4f5 = ISZERO v4f4
    0x4f7: MSTORE v4ef, v4f5
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4ef
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4fa, v500
    0x505: RETURN v500, v503

}

function buyPrice()() public {
    Begin block 0x506
    prev=[], succ=[0x50e, 0x512]
    =================================
    0x507: v507 = CALLVALUE 
    0x509: v509 = ISZERO v507
    0x50a: v50a(0x512) = CONST 
    0x50d: JUMPI v50a(0x512), v509

    Begin block 0x50e
    prev=[0x506], succ=[]
    =================================
    0x50e: v50e(0x0) = CONST 
    0x511: REVERT v50e(0x0), v50e(0x0)

    Begin block 0x512
    prev=[0x506], succ=[0x13cd]
    =================================
    0x514: v514(0x51b) = CONST 
    0x517: v517(0x13cd) = CONST 
    0x51a: JUMP v517(0x13cd)

    Begin block 0x13cd
    prev=[0x512], succ=[0x51b]
    =================================
    0x13ce: v13ce(0x8) = CONST 
    0x13d0: v13d0 = SLOAD v13ce(0x8)
    0x13d2: JUMP v514(0x51b)

    Begin block 0x51b
    prev=[0x13cd], succ=[]
    =================================
    0x51c: v51c(0x40) = CONST 
    0x51e: v51e = MLOAD v51c(0x40)
    0x522: MSTORE v51e, v13d0
    0x523: v523(0x20) = CONST 
    0x525: v525 = ADD v523(0x20), v51e
    0x529: v529(0x40) = CONST 
    0x52b: v52b = MLOAD v529(0x40)
    0x52e: v52e = SUB v525, v52b
    0x530: RETURN v52b, v52e

}

function owner()() public {
    Begin block 0x531
    prev=[], succ=[0x539, 0x53d]
    =================================
    0x532: v532 = CALLVALUE 
    0x534: v534 = ISZERO v532
    0x535: v535(0x53d) = CONST 
    0x538: JUMPI v535(0x53d), v534

    Begin block 0x539
    prev=[0x531], succ=[]
    =================================
    0x539: v539(0x0) = CONST 
    0x53c: REVERT v539(0x0), v539(0x0)

    Begin block 0x53d
    prev=[0x531], succ=[0x13d3]
    =================================
    0x53f: v53f(0x546) = CONST 
    0x542: v542(0x13d3) = CONST 
    0x545: JUMP v542(0x13d3)

    Begin block 0x13d3
    prev=[0x53d], succ=[0x546]
    =================================
    0x13d4: v13d4(0x0) = CONST 
    0x13d8: v13d8 = SLOAD v13d4(0x0)
    0x13da: v13da(0x100) = CONST 
    0x13dd: v13dd(0x1) = EXP v13da(0x100), v13d4(0x0)
    0x13df: v13df = DIV v13d8, v13dd(0x1)
    0x13e0: v13e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f5: v13f5 = AND v13e0(0xffffffffffffffffffffffffffffffffffffffff), v13df
    0x13f7: JUMP v53f(0x546)

    Begin block 0x546
    prev=[0x13d3], succ=[]
    =================================
    0x547: v547(0x40) = CONST 
    0x549: v549 = MLOAD v547(0x40)
    0x54c: v54c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x561: v561 = AND v54c(0xffffffffffffffffffffffffffffffffffffffff), v13f5
    0x562: v562(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x577: v577 = AND v562(0xffffffffffffffffffffffffffffffffffffffff), v561
    0x579: MSTORE v549, v577
    0x57a: v57a(0x20) = CONST 
    0x57c: v57c = ADD v57a(0x20), v549
    0x580: v580(0x40) = CONST 
    0x582: v582 = MLOAD v580(0x40)
    0x585: v585 = SUB v57c, v582
    0x587: RETURN v582, v585

}

function symbol()() public {
    Begin block 0x588
    prev=[], succ=[0x590, 0x594]
    =================================
    0x589: v589 = CALLVALUE 
    0x58b: v58b = ISZERO v589
    0x58c: v58c(0x594) = CONST 
    0x58f: JUMPI v58c(0x594), v58b

    Begin block 0x590
    prev=[0x588], succ=[]
    =================================
    0x590: v590(0x0) = CONST 
    0x593: REVERT v590(0x0), v590(0x0)

    Begin block 0x594
    prev=[0x588], succ=[0x59d]
    =================================
    0x596: v596(0x59d) = CONST 
    0x599: v599(0x13f8) = CONST 
    0x59c: v59c_0, v59c_1 = CALLPRIVATE v599(0x13f8), v596(0x59d)

    Begin block 0x59d
    prev=[0x594], succ=[0x5c2]
    =================================
    0x59e: v59e(0x40) = CONST 
    0x5a0: v5a0 = MLOAD v59e(0x40)
    0x5a3: v5a3(0x20) = CONST 
    0x5a5: v5a5 = ADD v5a3(0x20), v5a0
    0x5a8: v5a8 = SUB v5a5, v5a0
    0x5aa: MSTORE v5a0, v5a8
    0x5ae: v5ae = MLOAD v59c_0
    0x5b0: MSTORE v5a5, v5ae
    0x5b1: v5b1(0x20) = CONST 
    0x5b3: v5b3 = ADD v5b1(0x20), v5a5
    0x5b7: v5b7 = MLOAD v59c_0
    0x5b9: v5b9(0x20) = CONST 
    0x5bb: v5bb = ADD v5b9(0x20), v59c_0
    0x5c0: v5c0(0x0) = CONST 
    0x4638: v4638(0x5c2) = CONST 
    0x4658: JUMP v4638(0x5c2)

    Begin block 0x5c2
    prev=[0x59d, 0x5cb], succ=[0x5cb, 0x5dd]
    =================================
    0x5c2_0x0: v5c2_0 = PHI v5c0(0x0), v5d6
    0x5c5: v5c5 = LT v5c2_0, v5b7
    0x5c6: v5c6 = ISZERO v5c5
    0x5c7: v5c7(0x5dd) = CONST 
    0x5ca: JUMPI v5c7(0x5dd), v5c6

    Begin block 0x5cb
    prev=[0x5c2], succ=[0x5c2]
    =================================
    0x5cb_0x0: v5cb_0 = PHI v5c0(0x0), v5d6
    0x5cd: v5cd = ADD v5bb, v5cb_0
    0x5ce: v5ce = MLOAD v5cd
    0x5d1: v5d1 = ADD v5b3, v5cb_0
    0x5d2: MSTORE v5d1, v5ce
    0x5d3: v5d3(0x20) = CONST 
    0x5d6: v5d6 = ADD v5cb_0, v5d3(0x20)
    0x5d9: v5d9(0x5c2) = CONST 
    0x5dc: JUMP v5d9(0x5c2)

    Begin block 0x5dd
    prev=[0x5c2], succ=[0x5f1, 0x60a]
    =================================
    0x5e6: v5e6 = ADD v5b7, v5b3
    0x5e8: v5e8(0x1f) = CONST 
    0x5ea: v5ea = AND v5e8(0x1f), v5b7
    0x5ec: v5ec = ISZERO v5ea
    0x5ed: v5ed(0x60a) = CONST 
    0x5f0: JUMPI v5ed(0x60a), v5ec

    Begin block 0x5f1
    prev=[0x5dd], succ=[0x60a]
    =================================
    0x5f3: v5f3 = SUB v5e6, v5ea
    0x5f5: v5f5 = MLOAD v5f3
    0x5f6: v5f6(0x1) = CONST 
    0x5f9: v5f9(0x20) = CONST 
    0x5fb: v5fb = SUB v5f9(0x20), v5ea
    0x5fc: v5fc(0x100) = CONST 
    0x5ff: v5ff = EXP v5fc(0x100), v5fb
    0x600: v600 = SUB v5ff, v5f6(0x1)
    0x601: v601 = NOT v600
    0x602: v602 = AND v601, v5f5
    0x604: MSTORE v5f3, v602
    0x605: v605(0x20) = CONST 
    0x607: v607 = ADD v605(0x20), v5f3
    0x5038: v5038(0x60a) = CONST 
    0x5058: JUMP v5038(0x60a)

    Begin block 0x60a
    prev=[0x5dd, 0x5f1], succ=[]
    =================================
    0x60a_0x1: v60a_1 = PHI v5e6, v607
    0x610: v610(0x40) = CONST 
    0x612: v612 = MLOAD v610(0x40)
    0x615: v615 = SUB v60a_1, v612
    0x617: RETURN v612, v615

}

function buy()() public {
    Begin block 0x618
    prev=[], succ=[0x620]
    =================================
    0x619: v619(0x620) = CONST 
    0x61c: v61c(0x1496) = CONST 
    0x61f: CALLPRIVATE v61c(0x1496), v619(0x620)

    Begin block 0x620
    prev=[0x618], succ=[]
    =================================
    0x621: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x622
    prev=[], succ=[0x62a, 0x62e]
    =================================
    0x623: v623 = CALLVALUE 
    0x625: v625 = ISZERO v623
    0x626: v626(0x62e) = CONST 
    0x629: JUMPI v626(0x62e), v625

    Begin block 0x62a
    prev=[0x622], succ=[]
    =================================
    0x62a: v62a(0x0) = CONST 
    0x62d: REVERT v62a(0x0), v62a(0x0)

    Begin block 0x62e
    prev=[0x622], succ=[0x14b6]
    =================================
    0x630: v630(0x66d) = CONST 
    0x633: v633(0x4) = CONST 
    0x636: v636 = CALLDATASIZE 
    0x637: v637 = SUB v636, v633(0x4)
    0x639: v639 = ADD v633(0x4), v637
    0x63d: v63d = CALLDATALOAD v633(0x4)
    0x63e: v63e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x653: v653 = AND v63e(0xffffffffffffffffffffffffffffffffffffffff), v63d
    0x655: v655(0x20) = CONST 
    0x657: v657(0x24) = ADD v655(0x20), v633(0x4)
    0x65d: v65d = CALLDATALOAD v657(0x24)
    0x65f: v65f(0x20) = CONST 
    0x661: v661(0x44) = ADD v65f(0x20), v657(0x24)
    0x669: v669(0x14b6) = CONST 
    0x66c: JUMP v669(0x14b6)

    Begin block 0x14b6
    prev=[0x62e], succ=[0x14c3]
    =================================
    0x14b7: v14b7(0x0) = CONST 
    0x14b9: v14b9(0x14c3) = CONST 
    0x14bc: v14bc = CALLER 
    0x14bf: v14bf(0x8c3) = CONST 
    0x14c2: CALLPRIVATE v14bf(0x8c3), v65d, v653, v14bc, v14b9(0x14c3)

    Begin block 0x14c3
    prev=[0x14b6], succ=[0x66d]
    =================================
    0x14c4: v14c4(0x1) = CONST 
    0x14cc: JUMP v630(0x66d)

    Begin block 0x66d
    prev=[0x14c3], succ=[]
    =================================
    0x66e: v66e(0x40) = CONST 
    0x670: v670 = MLOAD v66e(0x40)
    0x673: v673 = ISZERO v14c4(0x1)
    0x674: v674 = ISZERO v673
    0x675: v675 = ISZERO v674
    0x676: v676 = ISZERO v675
    0x678: MSTORE v670, v676
    0x679: v679(0x20) = CONST 
    0x67b: v67b = ADD v679(0x20), v670
    0x67f: v67f(0x40) = CONST 
    0x681: v681 = MLOAD v67f(0x40)
    0x684: v684 = SUB v67b, v681
    0x686: RETURN v681, v684

}

function frozenAccount(address)() public {
    Begin block 0x687
    prev=[], succ=[0x68f, 0x693]
    =================================
    0x688: v688 = CALLVALUE 
    0x68a: v68a = ISZERO v688
    0x68b: v68b(0x693) = CONST 
    0x68e: JUMPI v68b(0x693), v68a

    Begin block 0x68f
    prev=[0x687], succ=[]
    =================================
    0x68f: v68f(0x0) = CONST 
    0x692: REVERT v68f(0x0), v68f(0x0)

    Begin block 0x693
    prev=[0x687], succ=[0x14cd]
    =================================
    0x695: v695(0x6c8) = CONST 
    0x698: v698(0x4) = CONST 
    0x69b: v69b = CALLDATASIZE 
    0x69c: v69c = SUB v69b, v698(0x4)
    0x69e: v69e = ADD v698(0x4), v69c
    0x6a2: v6a2 = CALLDATALOAD v698(0x4)
    0x6a3: v6a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b8: v6b8 = AND v6a3(0xffffffffffffffffffffffffffffffffffffffff), v6a2
    0x6ba: v6ba(0x20) = CONST 
    0x6bc: v6bc(0x24) = ADD v6ba(0x20), v698(0x4)
    0x6c4: v6c4(0x14cd) = CONST 
    0x6c7: JUMP v6c4(0x14cd)

    Begin block 0x14cd
    prev=[0x693], succ=[0x6c8]
    =================================
    0x14ce: v14ce(0x9) = CONST 
    0x14d0: v14d0(0x20) = CONST 
    0x14d2: MSTORE v14d0(0x20), v14ce(0x9)
    0x14d4: v14d4(0x0) = CONST 
    0x14d6: MSTORE v14d4(0x0), v6b8
    0x14d7: v14d7(0x40) = CONST 
    0x14d9: v14d9(0x0) = CONST 
    0x14db: v14db = SHA3 v14d9(0x0), v14d7(0x40)
    0x14dc: v14dc(0x0) = CONST 
    0x14e0: v14e0 = SLOAD v14db
    0x14e2: v14e2(0x100) = CONST 
    0x14e5: v14e5(0x1) = EXP v14e2(0x100), v14dc(0x0)
    0x14e7: v14e7 = DIV v14e0, v14e5(0x1)
    0x14e8: v14e8(0xff) = CONST 
    0x14ea: v14ea = AND v14e8(0xff), v14e7
    0x14ec: JUMP v695(0x6c8)

    Begin block 0x6c8
    prev=[0x14cd], succ=[]
    =================================
    0x6c9: v6c9(0x40) = CONST 
    0x6cb: v6cb = MLOAD v6c9(0x40)
    0x6ce: v6ce = ISZERO v14ea
    0x6cf: v6cf = ISZERO v6ce
    0x6d0: v6d0 = ISZERO v6cf
    0x6d1: v6d1 = ISZERO v6d0
    0x6d3: MSTORE v6cb, v6d1
    0x6d4: v6d4(0x20) = CONST 
    0x6d6: v6d6 = ADD v6d4(0x20), v6cb
    0x6da: v6da(0x40) = CONST 
    0x6dc: v6dc = MLOAD v6da(0x40)
    0x6df: v6df = SUB v6d6, v6dc
    0x6e1: RETURN v6dc, v6df

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x6e2
    prev=[], succ=[0x6ea, 0x6ee]
    =================================
    0x6e3: v6e3 = CALLVALUE 
    0x6e5: v6e5 = ISZERO v6e3
    0x6e6: v6e6(0x6ee) = CONST 
    0x6e9: JUMPI v6e6(0x6ee), v6e5

    Begin block 0x6ea
    prev=[0x6e2], succ=[]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ed: REVERT v6ea(0x0), v6ea(0x0)

    Begin block 0x6ee
    prev=[0x6e2], succ=[0x773]
    =================================
    0x6f0: v6f0(0x773) = CONST 
    0x6f3: v6f3(0x4) = CONST 
    0x6f6: v6f6 = CALLDATASIZE 
    0x6f7: v6f7 = SUB v6f6, v6f3(0x4)
    0x6f9: v6f9 = ADD v6f3(0x4), v6f7
    0x6fd: v6fd = CALLDATALOAD v6f3(0x4)
    0x6fe: v6fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x713: v713 = AND v6fe(0xffffffffffffffffffffffffffffffffffffffff), v6fd
    0x715: v715(0x20) = CONST 
    0x717: v717(0x24) = ADD v715(0x20), v6f3(0x4)
    0x71d: v71d = CALLDATALOAD v717(0x24)
    0x71f: v71f(0x20) = CONST 
    0x721: v721(0x44) = ADD v71f(0x20), v717(0x24)
    0x727: v727 = CALLDATALOAD v721(0x44)
    0x729: v729(0x20) = CONST 
    0x72b: v72b(0x64) = ADD v729(0x20), v721(0x44)
    0x72e: v72e = ADD v6f3(0x4), v727
    0x730: v730 = CALLDATALOAD v72e
    0x732: v732(0x20) = CONST 
    0x734: v734 = ADD v732(0x20), v72e
    0x738: v738(0x1f) = CONST 
    0x73a: v73a = ADD v738(0x1f), v730
    0x73b: v73b(0x20) = CONST 
    0x73f: v73f = DIV v73a, v73b(0x20)
    0x740: v740 = MUL v73f, v73b(0x20)
    0x741: v741(0x20) = CONST 
    0x743: v743 = ADD v741(0x20), v740
    0x744: v744(0x40) = CONST 
    0x746: v746 = MLOAD v744(0x40)
    0x749: v749 = ADD v746, v743
    0x74a: v74a(0x40) = CONST 
    0x74c: MSTORE v74a(0x40), v749
    0x754: MSTORE v746, v730
    0x755: v755(0x20) = CONST 
    0x757: v757 = ADD v755(0x20), v746
    0x75d: CALLDATACOPY v757, v734, v730
    0x75f: v75f = ADD v757, v730
    0x76f: v76f(0x14ed) = CONST 
    0x772: v772_0 = CALLPRIVATE v76f(0x14ed), v746, v71d, v713, v6f0(0x773)

    Begin block 0x773
    prev=[0x6ee], succ=[]
    =================================
    0x774: v774(0x40) = CONST 
    0x776: v776 = MLOAD v774(0x40)
    0x779: v779 = ISZERO v772_0
    0x77a: v77a = ISZERO v779
    0x77b: v77b = ISZERO v77a
    0x77c: v77c = ISZERO v77b
    0x77e: MSTORE v776, v77c
    0x77f: v77f(0x20) = CONST 
    0x781: v781 = ADD v77f(0x20), v776
    0x785: v785(0x40) = CONST 
    0x787: v787 = MLOAD v785(0x40)
    0x78a: v78a = SUB v781, v787
    0x78c: RETURN v787, v78a

}

function allowance(address,address)() public {
    Begin block 0x78d
    prev=[], succ=[0x795, 0x799]
    =================================
    0x78e: v78e = CALLVALUE 
    0x790: v790 = ISZERO v78e
    0x791: v791(0x799) = CONST 
    0x794: JUMPI v791(0x799), v790

    Begin block 0x795
    prev=[0x78d], succ=[]
    =================================
    0x795: v795(0x0) = CONST 
    0x798: REVERT v795(0x0), v795(0x0)

    Begin block 0x799
    prev=[0x78d], succ=[0x1670]
    =================================
    0x79b: v79b(0x7ee) = CONST 
    0x79e: v79e(0x4) = CONST 
    0x7a1: v7a1 = CALLDATASIZE 
    0x7a2: v7a2 = SUB v7a1, v79e(0x4)
    0x7a4: v7a4 = ADD v79e(0x4), v7a2
    0x7a8: v7a8 = CALLDATALOAD v79e(0x4)
    0x7a9: v7a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7be: v7be = AND v7a9(0xffffffffffffffffffffffffffffffffffffffff), v7a8
    0x7c0: v7c0(0x20) = CONST 
    0x7c2: v7c2(0x24) = ADD v7c0(0x20), v79e(0x4)
    0x7c8: v7c8 = CALLDATALOAD v7c2(0x24)
    0x7c9: v7c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7de: v7de = AND v7c9(0xffffffffffffffffffffffffffffffffffffffff), v7c8
    0x7e0: v7e0(0x20) = CONST 
    0x7e2: v7e2(0x44) = ADD v7e0(0x20), v7c2(0x24)
    0x7ea: v7ea(0x1670) = CONST 
    0x7ed: JUMP v7ea(0x1670)

    Begin block 0x1670
    prev=[0x799], succ=[0x7ee]
    =================================
    0x1671: v1671(0x6) = CONST 
    0x1673: v1673(0x20) = CONST 
    0x1675: MSTORE v1673(0x20), v1671(0x6)
    0x1677: v1677(0x0) = CONST 
    0x1679: MSTORE v1677(0x0), v7be
    0x167a: v167a(0x40) = CONST 
    0x167c: v167c(0x0) = CONST 
    0x167e: v167e = SHA3 v167c(0x0), v167a(0x40)
    0x167f: v167f(0x20) = CONST 
    0x1681: MSTORE v167f(0x20), v167e
    0x1683: v1683(0x0) = CONST 
    0x1685: MSTORE v1683(0x0), v7de
    0x1686: v1686(0x40) = CONST 
    0x1688: v1688(0x0) = CONST 
    0x168a: v168a = SHA3 v1688(0x0), v1686(0x40)
    0x168b: v168b(0x0) = CONST 
    0x1692: v1692 = SLOAD v168a
    0x1694: JUMP v79b(0x7ee)

    Begin block 0x7ee
    prev=[0x1670], succ=[]
    =================================
    0x7ef: v7ef(0x40) = CONST 
    0x7f1: v7f1 = MLOAD v7ef(0x40)
    0x7f5: MSTORE v7f1, v1692
    0x7f6: v7f6(0x20) = CONST 
    0x7f8: v7f8 = ADD v7f6(0x20), v7f1
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x801: v801 = SUB v7f8, v7fe
    0x803: RETURN v7fe, v801

}

function sell(uint256)() public {
    Begin block 0x804
    prev=[], succ=[0x80c, 0x810]
    =================================
    0x805: v805 = CALLVALUE 
    0x807: v807 = ISZERO v805
    0x808: v808(0x810) = CONST 
    0x80b: JUMPI v808(0x810), v807

    Begin block 0x80c
    prev=[0x804], succ=[]
    =================================
    0x80c: v80c(0x0) = CONST 
    0x80f: REVERT v80c(0x0), v80c(0x0)

    Begin block 0x810
    prev=[0x804], succ=[0x82f]
    =================================
    0x812: v812(0x82f) = CONST 
    0x815: v815(0x4) = CONST 
    0x818: v818 = CALLDATASIZE 
    0x819: v819 = SUB v818, v815(0x4)
    0x81b: v81b = ADD v815(0x4), v819
    0x81f: v81f = CALLDATALOAD v815(0x4)
    0x821: v821(0x20) = CONST 
    0x823: v823(0x24) = ADD v821(0x20), v815(0x4)
    0x82b: v82b(0x1695) = CONST 
    0x82e: CALLPRIVATE v82b(0x1695), v81f, v812(0x82f)

    Begin block 0x82f
    prev=[0x810], succ=[]
    =================================
    0x830: STOP 

}

function freezeAccount(address,bool)() public {
    Begin block 0x831
    prev=[], succ=[0x839, 0x83d]
    =================================
    0x832: v832 = CALLVALUE 
    0x834: v834 = ISZERO v832
    0x835: v835(0x83d) = CONST 
    0x838: JUMPI v835(0x83d), v834

    Begin block 0x839
    prev=[0x831], succ=[]
    =================================
    0x839: v839(0x0) = CONST 
    0x83c: REVERT v839(0x0), v839(0x0)

    Begin block 0x83d
    prev=[0x831], succ=[0x171e]
    =================================
    0x83f: v83f(0x87e) = CONST 
    0x842: v842(0x4) = CONST 
    0x845: v845 = CALLDATASIZE 
    0x846: v846 = SUB v845, v842(0x4)
    0x848: v848 = ADD v842(0x4), v846
    0x84c: v84c = CALLDATALOAD v842(0x4)
    0x84d: v84d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x862: v862 = AND v84d(0xffffffffffffffffffffffffffffffffffffffff), v84c
    0x864: v864(0x20) = CONST 
    0x866: v866(0x24) = ADD v864(0x20), v842(0x4)
    0x86c: v86c = CALLDATALOAD v866(0x24)
    0x86d: v86d = ISZERO v86c
    0x86e: v86e = ISZERO v86d
    0x870: v870(0x20) = CONST 
    0x872: v872(0x44) = ADD v870(0x20), v866(0x24)
    0x87a: v87a(0x171e) = CONST 
    0x87d: JUMP v87a(0x171e)

    Begin block 0x171e
    prev=[0x83d], succ=[0x1775, 0x1779]
    =================================
    0x171f: v171f(0x0) = CONST 
    0x1723: v1723 = SLOAD v171f(0x0)
    0x1725: v1725(0x100) = CONST 
    0x1728: v1728(0x1) = EXP v1725(0x100), v171f(0x0)
    0x172a: v172a = DIV v1723, v1728(0x1)
    0x172b: v172b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1740: v1740 = AND v172b(0xffffffffffffffffffffffffffffffffffffffff), v172a
    0x1741: v1741(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1756: v1756 = AND v1741(0xffffffffffffffffffffffffffffffffffffffff), v1740
    0x1757: v1757 = CALLER 
    0x1758: v1758(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176d: v176d = AND v1758(0xffffffffffffffffffffffffffffffffffffffff), v1757
    0x176e: v176e = EQ v176d, v1756
    0x176f: v176f = ISZERO v176e
    0x1770: v1770 = ISZERO v176f
    0x1771: v1771(0x1779) = CONST 
    0x1774: JUMPI v1771(0x1779), v1770

    Begin block 0x1775
    prev=[0x171e], succ=[]
    =================================
    0x1775: v1775(0x0) = CONST 
    0x1778: REVERT v1775(0x0), v1775(0x0)

    Begin block 0x1779
    prev=[0x171e], succ=[0x87e]
    =================================
    0x177b: v177b(0x9) = CONST 
    0x177d: v177d(0x0) = CONST 
    0x1780: v1780(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1795: v1795 = AND v1780(0xffffffffffffffffffffffffffffffffffffffff), v862
    0x1796: v1796(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ab: v17ab = AND v1796(0xffffffffffffffffffffffffffffffffffffffff), v1795
    0x17ad: MSTORE v177d(0x0), v17ab
    0x17ae: v17ae(0x20) = CONST 
    0x17b0: v17b0(0x20) = ADD v17ae(0x20), v177d(0x0)
    0x17b3: MSTORE v17b0(0x20), v177b(0x9)
    0x17b4: v17b4(0x20) = CONST 
    0x17b6: v17b6(0x40) = ADD v17b4(0x20), v17b0(0x20)
    0x17b7: v17b7(0x0) = CONST 
    0x17b9: v17b9 = SHA3 v17b7(0x0), v17b6(0x40)
    0x17ba: v17ba(0x0) = CONST 
    0x17bc: v17bc(0x100) = CONST 
    0x17bf: v17bf(0x1) = EXP v17bc(0x100), v17ba(0x0)
    0x17c1: v17c1 = SLOAD v17b9
    0x17c3: v17c3(0xff) = CONST 
    0x17c5: v17c5(0xff) = MUL v17c3(0xff), v17bf(0x1)
    0x17c6: v17c6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v17c5(0xff)
    0x17c7: v17c7 = AND v17c6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v17c1
    0x17ca: v17ca = ISZERO v86e
    0x17cb: v17cb = ISZERO v17ca
    0x17cc: v17cc = MUL v17cb, v17bf(0x1)
    0x17cd: v17cd = OR v17cc, v17c7
    0x17cf: SSTORE v17b9, v17cd
    0x17d1: v17d1(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0x17f4: v17f4(0x40) = CONST 
    0x17f6: v17f6 = MLOAD v17f4(0x40)
    0x17f9: v17f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180e: v180e = AND v17f9(0xffffffffffffffffffffffffffffffffffffffff), v862
    0x180f: v180f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1824: v1824 = AND v180f(0xffffffffffffffffffffffffffffffffffffffff), v180e
    0x1826: MSTORE v17f6, v1824
    0x1827: v1827(0x20) = CONST 
    0x1829: v1829 = ADD v1827(0x20), v17f6
    0x182b: v182b = ISZERO v86e
    0x182c: v182c = ISZERO v182b
    0x182d: v182d = ISZERO v182c
    0x182e: v182e = ISZERO v182d
    0x1830: MSTORE v1829, v182e
    0x1831: v1831(0x20) = CONST 
    0x1833: v1833 = ADD v1831(0x20), v1829
    0x1838: v1838(0x40) = CONST 
    0x183a: v183a = MLOAD v1838(0x40)
    0x183d: v183d = SUB v1833, v183a
    0x183f: LOG1 v183a, v183d, v17d1(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0x1842: JUMP v83f(0x87e)

    Begin block 0x87e
    prev=[0x1779], succ=[]
    =================================
    0x87f: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x880
    prev=[], succ=[0x888, 0x88c]
    =================================
    0x881: v881 = CALLVALUE 
    0x883: v883 = ISZERO v881
    0x884: v884(0x88c) = CONST 
    0x887: JUMPI v884(0x88c), v883

    Begin block 0x888
    prev=[0x880], succ=[]
    =================================
    0x888: v888(0x0) = CONST 
    0x88b: REVERT v888(0x0), v888(0x0)

    Begin block 0x88c
    prev=[0x880], succ=[0x1843]
    =================================
    0x88e: v88e(0x8c1) = CONST 
    0x891: v891(0x4) = CONST 
    0x894: v894 = CALLDATASIZE 
    0x895: v895 = SUB v894, v891(0x4)
    0x897: v897 = ADD v891(0x4), v895
    0x89b: v89b = CALLDATALOAD v891(0x4)
    0x89c: v89c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b1: v8b1 = AND v89c(0xffffffffffffffffffffffffffffffffffffffff), v89b
    0x8b3: v8b3(0x20) = CONST 
    0x8b5: v8b5(0x24) = ADD v8b3(0x20), v891(0x4)
    0x8bd: v8bd(0x1843) = CONST 
    0x8c0: JUMP v8bd(0x1843)

    Begin block 0x1843
    prev=[0x88c], succ=[0x189a, 0x189e]
    =================================
    0x1844: v1844(0x0) = CONST 
    0x1848: v1848 = SLOAD v1844(0x0)
    0x184a: v184a(0x100) = CONST 
    0x184d: v184d(0x1) = EXP v184a(0x100), v1844(0x0)
    0x184f: v184f = DIV v1848, v184d(0x1)
    0x1850: v1850(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1865: v1865 = AND v1850(0xffffffffffffffffffffffffffffffffffffffff), v184f
    0x1866: v1866(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187b: v187b = AND v1866(0xffffffffffffffffffffffffffffffffffffffff), v1865
    0x187c: v187c = CALLER 
    0x187d: v187d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1892: v1892 = AND v187d(0xffffffffffffffffffffffffffffffffffffffff), v187c
    0x1893: v1893 = EQ v1892, v187b
    0x1894: v1894 = ISZERO v1893
    0x1895: v1895 = ISZERO v1894
    0x1896: v1896(0x189e) = CONST 
    0x1899: JUMPI v1896(0x189e), v1895

    Begin block 0x189a
    prev=[0x1843], succ=[]
    =================================
    0x189a: v189a(0x0) = CONST 
    0x189d: REVERT v189a(0x0), v189a(0x0)

    Begin block 0x189e
    prev=[0x1843], succ=[0x8c1]
    =================================
    0x18a0: v18a0(0x0) = CONST 
    0x18a3: v18a3(0x100) = CONST 
    0x18a6: v18a6(0x1) = EXP v18a3(0x100), v18a0(0x0)
    0x18a8: v18a8 = SLOAD v18a0(0x0)
    0x18aa: v18aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18bf: v18bf(0xffffffffffffffffffffffffffffffffffffffff) = MUL v18aa(0xffffffffffffffffffffffffffffffffffffffff), v18a6(0x1)
    0x18c0: v18c0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v18bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x18c1: v18c1 = AND v18c0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v18a8
    0x18c4: v18c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d9: v18d9 = AND v18c4(0xffffffffffffffffffffffffffffffffffffffff), v8b1
    0x18da: v18da = MUL v18d9, v18a6(0x1)
    0x18db: v18db = OR v18da, v18c1
    0x18dd: SSTORE v18a0(0x0), v18db
    0x18e0: JUMP v88e(0x8c1)

    Begin block 0x8c1
    prev=[0x189e], succ=[]
    =================================
    0x8c2: STOP 

}

function 0x8c3(v8c3arg0, v8c3arg1, v8c3arg2, v8c3arg3) private {
    Begin block 0x8c3
    prev=[], succ=[0x8e5, 0x8e9]
    =================================
    0x8c4: v8c4(0x0) = CONST 
    0x8c7: v8c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8dc: v8dc = AND v8c7(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg1
    0x8dd: v8dd = EQ v8dc, v8c4(0x0)
    0x8de: v8de = ISZERO v8dd
    0x8df: v8df = ISZERO v8de
    0x8e0: v8e0 = ISZERO v8df
    0x8e1: v8e1(0x8e9) = CONST 
    0x8e4: JUMPI v8e1(0x8e9), v8e0

    Begin block 0x8e5
    prev=[0x8c3], succ=[]
    =================================
    0x8e5: v8e5(0x0) = CONST 
    0x8e8: REVERT v8e5(0x0), v8e5(0x0)

    Begin block 0x8e9
    prev=[0x8c3], succ=[0x933, 0x937]
    =================================
    0x8eb: v8eb(0x5) = CONST 
    0x8ed: v8ed(0x0) = CONST 
    0x8f0: v8f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x905: v905 = AND v8f0(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg2
    0x906: v906(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91b: v91b = AND v906(0xffffffffffffffffffffffffffffffffffffffff), v905
    0x91d: MSTORE v8ed(0x0), v91b
    0x91e: v91e(0x20) = CONST 
    0x920: v920(0x20) = ADD v91e(0x20), v8ed(0x0)
    0x923: MSTORE v920(0x20), v8eb(0x5)
    0x924: v924(0x20) = CONST 
    0x926: v926(0x40) = ADD v924(0x20), v920(0x20)
    0x927: v927(0x0) = CONST 
    0x929: v929 = SHA3 v927(0x0), v926(0x40)
    0x92a: v92a = SLOAD v929
    0x92b: v92b = LT v92a, v8c3arg0
    0x92c: v92c = ISZERO v92b
    0x92d: v92d = ISZERO v92c
    0x92e: v92e = ISZERO v92d
    0x92f: v92f(0x937) = CONST 
    0x932: JUMPI v92f(0x937), v92e

    Begin block 0x933
    prev=[0x8e9], succ=[]
    =================================
    0x933: v933(0x0) = CONST 
    0x936: REVERT v933(0x0), v933(0x0)

    Begin block 0x937
    prev=[0x8e9], succ=[0x9c2, 0x9c6]
    =================================
    0x938: v938(0x5) = CONST 
    0x93a: v93a(0x0) = CONST 
    0x93d: v93d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x952: v952 = AND v93d(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg1
    0x953: v953(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x968: v968 = AND v953(0xffffffffffffffffffffffffffffffffffffffff), v952
    0x96a: MSTORE v93a(0x0), v968
    0x96b: v96b(0x20) = CONST 
    0x96d: v96d(0x20) = ADD v96b(0x20), v93a(0x0)
    0x970: MSTORE v96d(0x20), v938(0x5)
    0x971: v971(0x20) = CONST 
    0x973: v973(0x40) = ADD v971(0x20), v96d(0x20)
    0x974: v974(0x0) = CONST 
    0x976: v976 = SHA3 v974(0x0), v973(0x40)
    0x977: v977 = SLOAD v976
    0x979: v979(0x5) = CONST 
    0x97b: v97b(0x0) = CONST 
    0x97e: v97e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x993: v993 = AND v97e(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg1
    0x994: v994(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a9: v9a9 = AND v994(0xffffffffffffffffffffffffffffffffffffffff), v993
    0x9ab: MSTORE v97b(0x0), v9a9
    0x9ac: v9ac(0x20) = CONST 
    0x9ae: v9ae(0x20) = ADD v9ac(0x20), v97b(0x0)
    0x9b1: MSTORE v9ae(0x20), v979(0x5)
    0x9b2: v9b2(0x20) = CONST 
    0x9b4: v9b4(0x40) = ADD v9b2(0x20), v9ae(0x20)
    0x9b5: v9b5(0x0) = CONST 
    0x9b7: v9b7 = SHA3 v9b5(0x0), v9b4(0x40)
    0x9b8: v9b8 = SLOAD v9b7
    0x9b9: v9b9 = ADD v9b8, v8c3arg0
    0x9ba: v9ba = LT v9b9, v977
    0x9bb: v9bb = ISZERO v9ba
    0x9bc: v9bc = ISZERO v9bb
    0x9bd: v9bd = ISZERO v9bc
    0x9be: v9be(0x9c6) = CONST 
    0x9c1: JUMPI v9be(0x9c6), v9bd

    Begin block 0x9c2
    prev=[0x937], succ=[]
    =================================
    0x9c2: v9c2(0x0) = CONST 
    0x9c5: REVERT v9c2(0x0), v9c2(0x0)

    Begin block 0x9c6
    prev=[0x937], succ=[0xa1b, 0xa1f]
    =================================
    0x9c7: v9c7(0x9) = CONST 
    0x9c9: v9c9(0x0) = CONST 
    0x9cc: v9cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e1: v9e1 = AND v9cc(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg2
    0x9e2: v9e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f7: v9f7 = AND v9e2(0xffffffffffffffffffffffffffffffffffffffff), v9e1
    0x9f9: MSTORE v9c9(0x0), v9f7
    0x9fa: v9fa(0x20) = CONST 
    0x9fc: v9fc(0x20) = ADD v9fa(0x20), v9c9(0x0)
    0x9ff: MSTORE v9fc(0x20), v9c7(0x9)
    0xa00: va00(0x20) = CONST 
    0xa02: va02(0x40) = ADD va00(0x20), v9fc(0x20)
    0xa03: va03(0x0) = CONST 
    0xa05: va05 = SHA3 va03(0x0), va02(0x40)
    0xa06: va06(0x0) = CONST 
    0xa09: va09 = SLOAD va05
    0xa0b: va0b(0x100) = CONST 
    0xa0e: va0e(0x1) = EXP va0b(0x100), va06(0x0)
    0xa10: va10 = DIV va09, va0e(0x1)
    0xa11: va11(0xff) = CONST 
    0xa13: va13 = AND va11(0xff), va10
    0xa14: va14 = ISZERO va13
    0xa15: va15 = ISZERO va14
    0xa16: va16 = ISZERO va15
    0xa17: va17(0xa1f) = CONST 
    0xa1a: JUMPI va17(0xa1f), va16

    Begin block 0xa1b
    prev=[0x9c6], succ=[]
    =================================
    0xa1b: va1b(0x0) = CONST 
    0xa1e: REVERT va1b(0x0), va1b(0x0)

    Begin block 0xa1f
    prev=[0x9c6], succ=[0xa74, 0xa78]
    =================================
    0xa20: va20(0x9) = CONST 
    0xa22: va22(0x0) = CONST 
    0xa25: va25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3a: va3a = AND va25(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg1
    0xa3b: va3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa50: va50 = AND va3b(0xffffffffffffffffffffffffffffffffffffffff), va3a
    0xa52: MSTORE va22(0x0), va50
    0xa53: va53(0x20) = CONST 
    0xa55: va55(0x20) = ADD va53(0x20), va22(0x0)
    0xa58: MSTORE va55(0x20), va20(0x9)
    0xa59: va59(0x20) = CONST 
    0xa5b: va5b(0x40) = ADD va59(0x20), va55(0x20)
    0xa5c: va5c(0x0) = CONST 
    0xa5e: va5e = SHA3 va5c(0x0), va5b(0x40)
    0xa5f: va5f(0x0) = CONST 
    0xa62: va62 = SLOAD va5e
    0xa64: va64(0x100) = CONST 
    0xa67: va67(0x1) = EXP va64(0x100), va5f(0x0)
    0xa69: va69 = DIV va62, va67(0x1)
    0xa6a: va6a(0xff) = CONST 
    0xa6c: va6c = AND va6a(0xff), va69
    0xa6d: va6d = ISZERO va6c
    0xa6e: va6e = ISZERO va6d
    0xa6f: va6f = ISZERO va6e
    0xa70: va70(0xa78) = CONST 
    0xa73: JUMPI va70(0xa78), va6f

    Begin block 0xa74
    prev=[0xa1f], succ=[]
    =================================
    0xa74: va74(0x0) = CONST 
    0xa77: REVERT va74(0x0), va74(0x0)

    Begin block 0xa78
    prev=[0xa1f], succ=[]
    =================================
    0xa7a: va7a(0x5) = CONST 
    0xa7c: va7c(0x0) = CONST 
    0xa7f: va7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa94: va94 = AND va7f(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg2
    0xa95: va95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaa: vaaa = AND va95(0xffffffffffffffffffffffffffffffffffffffff), va94
    0xaac: MSTORE va7c(0x0), vaaa
    0xaad: vaad(0x20) = CONST 
    0xaaf: vaaf(0x20) = ADD vaad(0x20), va7c(0x0)
    0xab2: MSTORE vaaf(0x20), va7a(0x5)
    0xab3: vab3(0x20) = CONST 
    0xab5: vab5(0x40) = ADD vab3(0x20), vaaf(0x20)
    0xab6: vab6(0x0) = CONST 
    0xab8: vab8 = SHA3 vab6(0x0), vab5(0x40)
    0xab9: vab9(0x0) = CONST 
    0xabd: vabd = SLOAD vab8
    0xabe: vabe = SUB vabd, v8c3arg0
    0xac4: SSTORE vab8, vabe
    0xac7: vac7(0x5) = CONST 
    0xac9: vac9(0x0) = CONST 
    0xacc: vacc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae1: vae1 = AND vacc(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg1
    0xae2: vae2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf7: vaf7 = AND vae2(0xffffffffffffffffffffffffffffffffffffffff), vae1
    0xaf9: MSTORE vac9(0x0), vaf7
    0xafa: vafa(0x20) = CONST 
    0xafc: vafc(0x20) = ADD vafa(0x20), vac9(0x0)
    0xaff: MSTORE vafc(0x20), vac7(0x5)
    0xb00: vb00(0x20) = CONST 
    0xb02: vb02(0x40) = ADD vb00(0x20), vafc(0x20)
    0xb03: vb03(0x0) = CONST 
    0xb05: vb05 = SHA3 vb03(0x0), vb02(0x40)
    0xb06: vb06(0x0) = CONST 
    0xb0a: vb0a = SLOAD vb05
    0xb0b: vb0b = ADD vb0a, v8c3arg0
    0xb11: SSTORE vb05, vb0b
    0xb14: vb14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb29: vb29 = AND vb14(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg1
    0xb2b: vb2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb40: vb40 = AND vb2b(0xffffffffffffffffffffffffffffffffffffffff), v8c3arg2
    0xb41: vb41(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb63: vb63(0x40) = CONST 
    0xb65: vb65 = MLOAD vb63(0x40)
    0xb69: MSTORE vb65, v8c3arg0
    0xb6a: vb6a(0x20) = CONST 
    0xb6c: vb6c = ADD vb6a(0x20), vb65
    0xb70: vb70(0x40) = CONST 
    0xb72: vb72 = MLOAD vb70(0x40)
    0xb75: vb75 = SUB vb6c, vb72
    0xb77: LOG3 vb72, vb75, vb41(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb40, vb29
    0xb7b: RETURNPRIVATE v8c3arg3

}

function 0xbe9(vbe9arg0) private {
    Begin block 0xbe9
    prev=[], succ=[0xc39, 0x12cd0]
    =================================
    0xbea: vbea(0x1) = CONST 
    0xbed: vbed = SLOAD vbea(0x1)
    0xbee: vbee(0x1) = CONST 
    0xbf1: vbf1(0x1) = CONST 
    0xbf3: vbf3 = AND vbf1(0x1), vbed
    0xbf4: vbf4 = ISZERO vbf3
    0xbf5: vbf5(0x100) = CONST 
    0xbf8: vbf8 = MUL vbf5(0x100), vbf4
    0xbf9: vbf9 = SUB vbf8, vbee(0x1)
    0xbfa: vbfa = AND vbf9, vbed
    0xbfb: vbfb(0x2) = CONST 
    0xbfe: vbfe = DIV vbfa, vbfb(0x2)
    0xc00: vc00(0x1f) = CONST 
    0xc02: vc02 = ADD vc00(0x1f), vbfe
    0xc03: vc03(0x20) = CONST 
    0xc07: vc07 = DIV vc02, vc03(0x20)
    0xc08: vc08 = MUL vc07, vc03(0x20)
    0xc09: vc09(0x20) = CONST 
    0xc0b: vc0b = ADD vc09(0x20), vc08
    0xc0c: vc0c(0x40) = CONST 
    0xc0e: vc0e = MLOAD vc0c(0x40)
    0xc11: vc11 = ADD vc0e, vc0b
    0xc12: vc12(0x40) = CONST 
    0xc14: MSTORE vc12(0x40), vc11
    0xc1b: MSTORE vc0e, vbfe
    0xc1c: vc1c(0x20) = CONST 
    0xc1e: vc1e = ADD vc1c(0x20), vc0e
    0xc21: vc21 = SLOAD vbea(0x1)
    0xc22: vc22(0x1) = CONST 
    0xc25: vc25(0x1) = CONST 
    0xc27: vc27 = AND vc25(0x1), vc21
    0xc28: vc28 = ISZERO vc27
    0xc29: vc29(0x100) = CONST 
    0xc2c: vc2c = MUL vc29(0x100), vc28
    0xc2d: vc2d = SUB vc2c, vc22(0x1)
    0xc2e: vc2e = AND vc2d, vc21
    0xc2f: vc2f(0x2) = CONST 
    0xc32: vc32 = DIV vc2e, vc2f(0x2)
    0xc34: vc34 = ISZERO vc32
    0xc35: vc35(0x12cd0) = CONST 
    0xc38: JUMPI vc35(0x12cd0), vc34

    Begin block 0xc39
    prev=[0xbe9], succ=[0xc41, 0xc54]
    =================================
    0xc3a: vc3a(0x1f) = CONST 
    0xc3c: vc3c = LT vc3a(0x1f), vc32
    0xc3d: vc3d(0xc54) = CONST 
    0xc40: JUMPI vc3d(0xc54), vc3c

    Begin block 0xc41
    prev=[0xc39], succ=[0x12cf7]
    =================================
    0xc41: vc41(0x100) = CONST 
    0xc46: vc46 = SLOAD vbea(0x1)
    0xc47: vc47 = DIV vc46, vc41(0x100)
    0xc48: vc48 = MUL vc47, vc41(0x100)
    0xc4a: MSTORE vc1e, vc48
    0xc4c: vc4c(0x20) = CONST 
    0xc4e: vc4e = ADD vc4c(0x20), vc1e
    0xc50: vc50(0x12cf7) = CONST 
    0xc53: JUMP vc50(0x12cf7)

    Begin block 0x12cf7
    prev=[0xc41], succ=[]
    =================================
    0x12cfe: RETURNPRIVATE vbe9arg0, vc0e, vbe9arg0

    Begin block 0xc54
    prev=[0xc39], succ=[0xc62]
    =================================
    0xc56: vc56 = ADD vc1e, vc32
    0xc59: vc59(0x0) = CONST 
    0xc5b: MSTORE vc59(0x0), vbea(0x1)
    0xc5c: vc5c(0x20) = CONST 
    0xc5e: vc5e(0x0) = CONST 
    0xc60: vc60 = SHA3 vc5e(0x0), vc5c(0x20)
    0x5a38: v5a38(0xc62) = CONST 
    0x5a58: JUMP v5a38(0xc62)

    Begin block 0xc62
    prev=[0xc54, 0xc62], succ=[0xc62, 0xc76]
    =================================
    0xc62_0x0: vc62_0 = PHI vc1e, vc6e
    0xc62_0x1: vc62_1 = PHI vc60, vc6a
    0xc64: vc64 = SLOAD vc62_1
    0xc66: MSTORE vc62_0, vc64
    0xc68: vc68(0x1) = CONST 
    0xc6a: vc6a = ADD vc68(0x1), vc62_1
    0xc6c: vc6c(0x20) = CONST 
    0xc6e: vc6e = ADD vc6c(0x20), vc62_0
    0xc71: vc71 = GT vc56, vc6e
    0xc72: vc72(0xc62) = CONST 
    0xc75: JUMPI vc72(0xc62), vc71

    Begin block 0xc76
    prev=[0xc62], succ=[0x12dba]
    =================================
    0xc78: vc78 = SUB vc6e, vc56
    0xc79: vc79(0x1f) = CONST 
    0xc7b: vc7b = AND vc79(0x1f), vc78
    0xc7d: vc7d = ADD vc56, vc7b
    0x6438: v6438(0x12dba) = CONST 
    0x6458: JUMP v6438(0x12dba)

    Begin block 0x12dba
    prev=[0xc76], succ=[]
    =================================
    0x12dc1: RETURNPRIVATE vbe9arg0, vc0e, vbe9arg0

    Begin block 0x12cd0
    prev=[0xbe9], succ=[]
    =================================
    0x12cd7: RETURNPRIVATE vbe9arg0, vc0e, vbe9arg0

}

function 0xc87(vc87arg0, vc87arg1, vc87arg2) private {
    Begin block 0xc87
    prev=[], succ=[]
    =================================
    0xc88: vc88(0x0) = CONST 
    0xc8b: vc8b(0x6) = CONST 
    0xc8d: vc8d(0x0) = CONST 
    0xc8f: vc8f = CALLER 
    0xc90: vc90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca5: vca5 = AND vc90(0xffffffffffffffffffffffffffffffffffffffff), vc8f
    0xca6: vca6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbb: vcbb = AND vca6(0xffffffffffffffffffffffffffffffffffffffff), vca5
    0xcbd: MSTORE vc8d(0x0), vcbb
    0xcbe: vcbe(0x20) = CONST 
    0xcc0: vcc0(0x20) = ADD vcbe(0x20), vc8d(0x0)
    0xcc3: MSTORE vcc0(0x20), vc8b(0x6)
    0xcc4: vcc4(0x20) = CONST 
    0xcc6: vcc6(0x40) = ADD vcc4(0x20), vcc0(0x20)
    0xcc7: vcc7(0x0) = CONST 
    0xcc9: vcc9 = SHA3 vcc7(0x0), vcc6(0x40)
    0xcca: vcca(0x0) = CONST 
    0xccd: vccd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce2: vce2 = AND vccd(0xffffffffffffffffffffffffffffffffffffffff), vc87arg1
    0xce3: vce3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf8: vcf8 = AND vce3(0xffffffffffffffffffffffffffffffffffffffff), vce2
    0xcfa: MSTORE vcca(0x0), vcf8
    0xcfb: vcfb(0x20) = CONST 
    0xcfd: vcfd(0x20) = ADD vcfb(0x20), vcca(0x0)
    0xd00: MSTORE vcfd(0x20), vcc9
    0xd01: vd01(0x20) = CONST 
    0xd03: vd03(0x40) = ADD vd01(0x20), vcfd(0x20)
    0xd04: vd04(0x0) = CONST 
    0xd06: vd06 = SHA3 vd04(0x0), vd03(0x40)
    0xd09: SSTORE vd06, vc87arg0
    0xd0b: vd0b(0x1) = CONST 
    0xd13: RETURNPRIVATE vc87arg2, vd0b(0x1)

}

function 0xe5a(ve5aarg0, ve5aarg1) private {
    Begin block 0xe5a
    prev=[], succ=[0xeb1, 0xeb5]
    =================================
    0xe5b: ve5b(0x0) = CONST 
    0xe5f: ve5f = SLOAD ve5b(0x0)
    0xe61: ve61(0x100) = CONST 
    0xe64: ve64(0x1) = EXP ve61(0x100), ve5b(0x0)
    0xe66: ve66 = DIV ve5f, ve64(0x1)
    0xe67: ve67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7c: ve7c = AND ve67(0xffffffffffffffffffffffffffffffffffffffff), ve66
    0xe7d: ve7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe92: ve92 = AND ve7d(0xffffffffffffffffffffffffffffffffffffffff), ve7c
    0xe93: ve93 = CALLER 
    0xe94: ve94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea9: vea9 = AND ve94(0xffffffffffffffffffffffffffffffffffffffff), ve93
    0xeaa: veaa = EQ vea9, ve92
    0xeab: veab = ISZERO veaa
    0xeac: veac = ISZERO veab
    0xead: vead(0xeb5) = CONST 
    0xeb0: JUMPI vead(0xeb5), veac

    Begin block 0xeb1
    prev=[0xe5a], succ=[]
    =================================
    0xeb1: veb1(0x0) = CONST 
    0xeb4: REVERT veb1(0x0), veb1(0x0)

    Begin block 0xeb5
    prev=[0xe5a], succ=[0xf13, 0xf1c]
    =================================
    0xeb6: veb6(0x0) = CONST 
    0xeba: veba = SLOAD veb6(0x0)
    0xebc: vebc(0x100) = CONST 
    0xebf: vebf(0x1) = EXP vebc(0x100), veb6(0x0)
    0xec1: vec1 = DIV veba, vebf(0x1)
    0xec2: vec2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed7: ved7 = AND vec2(0xffffffffffffffffffffffffffffffffffffffff), vec1
    0xed8: ved8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeed: veed = AND ved8(0xffffffffffffffffffffffffffffffffffffffff), ved7
    0xeee: veee(0x8fc) = CONST 
    0xef4: vef4 = ISZERO ve5aarg0
    0xef5: vef5 = MUL vef4, veee(0x8fc)
    0xef7: vef7(0x40) = CONST 
    0xef9: vef9 = MLOAD vef7(0x40)
    0xefa: vefa(0x0) = CONST 
    0xefc: vefc(0x40) = CONST 
    0xefe: vefe = MLOAD vefc(0x40)
    0xf01: vf01 = SUB vef9, vefe
    0xf06: vf06 = CALL vef5, veed, ve5aarg0, vefe, vf01, vefe, vefa(0x0)
    0xf0c: vf0c = ISZERO vf06
    0xf0e: vf0e = ISZERO vf0c
    0xf0f: vf0f(0xf1c) = CONST 
    0xf12: JUMPI vf0f(0xf1c), vf0e

    Begin block 0xf13
    prev=[0xeb5], succ=[]
    =================================
    0xf13: vf13 = RETURNDATASIZE 
    0xf14: vf14(0x0) = CONST 
    0xf17: RETURNDATACOPY vf14(0x0), vf14(0x0), vf13
    0xf18: vf18 = RETURNDATASIZE 
    0xf19: vf19(0x0) = CONST 
    0xf1b: REVERT vf19(0x0), vf18

    Begin block 0xf1c
    prev=[0xeb5], succ=[]
    =================================
    0xf1f: RETURNPRIVATE ve5aarg1

}

