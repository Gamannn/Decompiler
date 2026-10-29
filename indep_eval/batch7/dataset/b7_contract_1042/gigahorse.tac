// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1042
// Public functions (16):
//   balanceOf(address)  [0x70a08231]
//   balanceOfEther(address)  [0x21114904]
//   creator()  [0x2d05d3f]
//   endDate()  [0xc24a0f8b]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   price()  [0xa035b1fe]
//   sendToken(address,uint256)  [0x412664ae]
//   setEndtDate(uint256)  [0x739cb57d]
//   setOwner(address)  [0x13af4035]
//   setPrice(uint256)  [0x91b7f5ed]
//   setStartDate(uint256)  [0x82d95df5]
//   setToken(address)  [0x144fa6d7]
//   startDate()  [0xb97bc86]
//   tokenAddress(address)  [0x9884e801]
//   tokenReward()  [0x6e66f6e9]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (5):
//   setEndtDate(uint256) guarded by stor0x2_0_19 [owner/access-guarded]
//   setOwner(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   setPrice(uint256) guarded by stor0x2_0_19 [owner/access-guarded]
//   setStartDate(uint256) guarded by stor0x2_0_19 [owner/access-guarded]
//   setToken(address) guarded by stor0x2_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xb78c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x178c: v178c(0xb78c) = CONST 
    0x17ac: JUMPI v178c(0xb78c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xc18c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0x218c: v218c(0xc18c) = CONST 
    0x21ac: JUMPI v218c(0xc18c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xcb8c]
    =================================
    0x42: v42(0xb97bc86) = CONST 
    0x47: v47 = EQ v42(0xb97bc86), v35
    0x2b8c: v2b8c(0xcb8c) = CONST 
    0x2bac: JUMPI v2b8c(0xcb8c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xd58c]
    =================================
    0x4d: v4d(0x13af4035) = CONST 
    0x52: v52 = EQ v4d(0x13af4035), v35
    0x358c: v358c(0xd58c) = CONST 
    0x35ac: JUMPI v358c(0xd58c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xdf8c]
    =================================
    0x58: v58(0x144fa6d7) = CONST 
    0x5d: v5d = EQ v58(0x144fa6d7), v35
    0x3f8c: v3f8c(0xdf8c) = CONST 
    0x3fac: JUMPI v3f8c(0xdf8c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xe98c]
    =================================
    0x63: v63(0x21114904) = CONST 
    0x68: v68 = EQ v63(0x21114904), v35
    0x498c: v498c(0xe98c) = CONST 
    0x49ac: JUMPI v498c(0xe98c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xf38c]
    =================================
    0x6e: v6e(0x412664ae) = CONST 
    0x73: v73 = EQ v6e(0x412664ae), v35
    0x538c: v538c(0xf38c) = CONST 
    0x53ac: JUMPI v538c(0xf38c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0xfd8c]
    =================================
    0x79: v79(0x6e66f6e9) = CONST 
    0x7e: v7e = EQ v79(0x6e66f6e9), v35
    0x5d8c: v5d8c(0xfd8c) = CONST 
    0x5dac: JUMPI v5d8c(0xfd8c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1078c]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x678c: v678c(0x1078c) = CONST 
    0x67ac: JUMPI v678c(0x1078c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1118c]
    =================================
    0x8f: v8f(0x739cb57d) = CONST 
    0x94: v94 = EQ v8f(0x739cb57d), v35
    0x718c: v718c(0x1118c) = CONST 
    0x71ac: JUMPI v718c(0x1118c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x11b8c]
    =================================
    0x9a: v9a(0x82d95df5) = CONST 
    0x9f: v9f = EQ v9a(0x82d95df5), v35
    0x7b8c: v7b8c(0x11b8c) = CONST 
    0x7bac: JUMPI v7b8c(0x11b8c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1258c]
    =================================
    0xa5: va5(0x8da5cb5b) = CONST 
    0xaa: vaa = EQ va5(0x8da5cb5b), v35
    0x858c: v858c(0x1258c) = CONST 
    0x85ac: JUMPI v858c(0x1258c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x12f8c]
    =================================
    0xb0: vb0(0x91b7f5ed) = CONST 
    0xb5: vb5 = EQ vb0(0x91b7f5ed), v35
    0x8f8c: v8f8c(0x12f8c) = CONST 
    0x8fac: JUMPI v8f8c(0x12f8c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x1398c]
    =================================
    0xbb: vbb(0x9884e801) = CONST 
    0xc0: vc0 = EQ vbb(0x9884e801), v35
    0x998c: v998c(0x1398c) = CONST 
    0x99ac: JUMPI v998c(0x1398c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x1438c]
    =================================
    0xc6: vc6(0xa035b1fe) = CONST 
    0xcb: vcb = EQ vc6(0xa035b1fe), v35
    0xa38c: va38c(0x1438c) = CONST 
    0xa3ac: JUMPI va38c(0x1438c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xb78c, 0x14d8c]
    =================================
    0xd1: vd1(0xc24a0f8b) = CONST 
    0xd6: vd6 = EQ vd1(0xc24a0f8b), v35
    0xad8c: vad8c(0x14d8c) = CONST 
    0xadac: JUMPI vad8c(0x14d8c), vd6

    Begin block 0xb78c
    prev=[0x0, 0xd0], succ=[]
    =================================
    0xb7ac: vb7ac(0xdb) = CONST 
    0xb7cc: CALLPRIVATE vb7ac(0xdb)

    Begin block 0x14d8c
    prev=[0xd0], succ=[]
    =================================
    0x14dac: v14dac(0x6e0) = CONST 
    0x14dcc: CALLPRIVATE v14dac(0x6e0)

    Begin block 0x1438c
    prev=[0xc5], succ=[]
    =================================
    0x143ac: v143ac(0x6b5) = CONST 
    0x143cc: CALLPRIVATE v143ac(0x6b5)

    Begin block 0x1398c
    prev=[0xba], succ=[]
    =================================
    0x139ac: v139ac(0x65a) = CONST 
    0x139cc: CALLPRIVATE v139ac(0x65a)

    Begin block 0x12f8c
    prev=[0xaf], succ=[]
    =================================
    0x12fac: v12fac(0x62d) = CONST 
    0x12fcc: CALLPRIVATE v12fac(0x62d)

    Begin block 0x1258c
    prev=[0xa4], succ=[]
    =================================
    0x125ac: v125ac(0x5d6) = CONST 
    0x125cc: CALLPRIVATE v125ac(0x5d6)

    Begin block 0x11b8c
    prev=[0x99], succ=[]
    =================================
    0x11bac: v11bac(0x5a9) = CONST 
    0x11bcc: CALLPRIVATE v11bac(0x5a9)

    Begin block 0x1118c
    prev=[0x8e], succ=[]
    =================================
    0x111ac: v111ac(0x57c) = CONST 
    0x111cc: CALLPRIVATE v111ac(0x57c)

    Begin block 0x1078c
    prev=[0x83], succ=[]
    =================================
    0x107ac: v107ac(0x525) = CONST 
    0x107cc: CALLPRIVATE v107ac(0x525)

    Begin block 0xfd8c
    prev=[0x78], succ=[]
    =================================
    0xfdac: vfdac(0x4ce) = CONST 
    0xfdcc: CALLPRIVATE vfdac(0x4ce)

    Begin block 0xf38c
    prev=[0x6d], succ=[]
    =================================
    0xf3ac: vf3ac(0x481) = CONST 
    0xf3cc: CALLPRIVATE vf3ac(0x481)

    Begin block 0xe98c
    prev=[0x62], succ=[]
    =================================
    0xe9ac: ve9ac(0x42a) = CONST 
    0xe9cc: CALLPRIVATE ve9ac(0x42a)

    Begin block 0xdf8c
    prev=[0x57], succ=[]
    =================================
    0xdfac: vdfac(0x3e7) = CONST 
    0xdfcc: CALLPRIVATE vdfac(0x3e7)

    Begin block 0xd58c
    prev=[0x4c], succ=[]
    =================================
    0xd5ac: vd5ac(0x3a4) = CONST 
    0xd5cc: CALLPRIVATE vd5ac(0x3a4)

    Begin block 0xcb8c
    prev=[0x41], succ=[]
    =================================
    0xcbac: vcbac(0x379) = CONST 
    0xcbcc: CALLPRIVATE vcbac(0x379)

    Begin block 0xc18c
    prev=[0xd], succ=[]
    =================================
    0xc1ac: vc1ac(0x322) = CONST 
    0xc1cc: CALLPRIVATE vc1ac(0x322)

}

function creator()() public {
    Begin block 0x322
    prev=[], succ=[0x32a, 0x32e]
    =================================
    0x323: v323 = CALLVALUE 
    0x325: v325 = ISZERO v323
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x322], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x322], succ=[0x70b]
    =================================
    0x330: v330(0x337) = CONST 
    0x333: v333(0x70b) = CONST 
    0x336: JUMP v333(0x70b)

    Begin block 0x70b
    prev=[0x32e], succ=[0x337]
    =================================
    0x70c: v70c(0x2) = CONST 
    0x70e: v70e(0x0) = CONST 
    0x711: v711 = SLOAD v70c(0x2)
    0x713: v713(0x100) = CONST 
    0x716: v716(0x1) = EXP v713(0x100), v70e(0x0)
    0x718: v718 = DIV v711, v716(0x1)
    0x719: v719(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72e: v72e = AND v719(0xffffffffffffffffffffffffffffffffffffffff), v718
    0x730: JUMP v330(0x337)

    Begin block 0x337
    prev=[0x70b], succ=[]
    =================================
    0x338: v338(0x40) = CONST 
    0x33a: v33a = MLOAD v338(0x40)
    0x33d: v33d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x352: v352 = AND v33d(0xffffffffffffffffffffffffffffffffffffffff), v72e
    0x353: v353(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x368: v368 = AND v353(0xffffffffffffffffffffffffffffffffffffffff), v352
    0x36a: MSTORE v33a, v368
    0x36b: v36b(0x20) = CONST 
    0x36d: v36d = ADD v36b(0x20), v33a
    0x371: v371(0x40) = CONST 
    0x373: v373 = MLOAD v371(0x40)
    0x376: v376 = SUB v36d, v373
    0x378: RETURN v373, v376

}

function startDate()() public {
    Begin block 0x379
    prev=[], succ=[0x381, 0x385]
    =================================
    0x37a: v37a = CALLVALUE 
    0x37c: v37c = ISZERO v37a
    0x37d: v37d(0x385) = CONST 
    0x380: JUMPI v37d(0x385), v37c

    Begin block 0x381
    prev=[0x379], succ=[]
    =================================
    0x381: v381(0x0) = CONST 
    0x384: REVERT v381(0x0), v381(0x0)

    Begin block 0x385
    prev=[0x379], succ=[0x731]
    =================================
    0x387: v387(0x38e) = CONST 
    0x38a: v38a(0x731) = CONST 
    0x38d: JUMP v38a(0x731)

    Begin block 0x731
    prev=[0x385], succ=[0x38e]
    =================================
    0x732: v732(0x4) = CONST 
    0x734: v734 = SLOAD v732(0x4)
    0x736: JUMP v387(0x38e)

    Begin block 0x38e
    prev=[0x731], succ=[]
    =================================
    0x38f: v38f(0x40) = CONST 
    0x391: v391 = MLOAD v38f(0x40)
    0x395: MSTORE v391, v734
    0x396: v396(0x20) = CONST 
    0x398: v398 = ADD v396(0x20), v391
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a1: v3a1 = SUB v398, v39e
    0x3a3: RETURN v39e, v3a1

}

function setOwner(address)() public {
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
    prev=[0x3a4], succ=[0x737]
    =================================
    0x3b2: v3b2(0x3e5) = CONST 
    0x3b5: v3b5(0x4) = CONST 
    0x3b8: v3b8 = CALLDATASIZE 
    0x3b9: v3b9 = SUB v3b8, v3b5(0x4)
    0x3bb: v3bb = ADD v3b5(0x4), v3b9
    0x3bf: v3bf = CALLDATALOAD v3b5(0x4)
    0x3c0: v3c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d5: v3d5 = AND v3c0(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9(0x24) = ADD v3d7(0x20), v3b5(0x4)
    0x3e1: v3e1(0x737) = CONST 
    0x3e4: JUMP v3e1(0x737)

    Begin block 0x737
    prev=[0x3b0], succ=[0x78f, 0x793]
    =================================
    0x738: v738(0x2) = CONST 
    0x73a: v73a(0x0) = CONST 
    0x73d: v73d = SLOAD v738(0x2)
    0x73f: v73f(0x100) = CONST 
    0x742: v742(0x1) = EXP v73f(0x100), v73a(0x0)
    0x744: v744 = DIV v73d, v742(0x1)
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75a: v75a = AND v745(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x75b: v75b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x770: v770 = AND v75b(0xffffffffffffffffffffffffffffffffffffffff), v75a
    0x771: v771 = CALLER 
    0x772: v772(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x787: v787 = AND v772(0xffffffffffffffffffffffffffffffffffffffff), v771
    0x788: v788 = EQ v787, v770
    0x789: v789 = ISZERO v788
    0x78a: v78a = ISZERO v789
    0x78b: v78b(0x793) = CONST 
    0x78e: JUMPI v78b(0x793), v78a

    Begin block 0x78f
    prev=[0x737], succ=[]
    =================================
    0x78f: v78f(0x0) = CONST 
    0x792: REVERT v78f(0x0), v78f(0x0)

    Begin block 0x793
    prev=[0x737], succ=[0x3e5]
    =================================
    0x795: v795(0x3) = CONST 
    0x797: v797(0x0) = CONST 
    0x799: v799(0x100) = CONST 
    0x79c: v79c(0x1) = EXP v799(0x100), v797(0x0)
    0x79e: v79e = SLOAD v795(0x3)
    0x7a0: v7a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b5: v7b5(0xffffffffffffffffffffffffffffffffffffffff) = MUL v7a0(0xffffffffffffffffffffffffffffffffffffffff), v79c(0x1)
    0x7b6: v7b6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b7: v7b7 = AND v7b6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v79e
    0x7ba: v7ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cf: v7cf = AND v7ba(0xffffffffffffffffffffffffffffffffffffffff), v3d5
    0x7d0: v7d0 = MUL v7cf, v79c(0x1)
    0x7d1: v7d1 = OR v7d0, v7b7
    0x7d3: SSTORE v795(0x3), v7d1
    0x7d6: JUMP v3b2(0x3e5)

    Begin block 0x3e5
    prev=[0x793], succ=[]
    =================================
    0x3e6: STOP 

}

function setToken(address)() public {
    Begin block 0x3e7
    prev=[], succ=[0x3ef, 0x3f3]
    =================================
    0x3e8: v3e8 = CALLVALUE 
    0x3ea: v3ea = ISZERO v3e8
    0x3eb: v3eb(0x3f3) = CONST 
    0x3ee: JUMPI v3eb(0x3f3), v3ea

    Begin block 0x3ef
    prev=[0x3e7], succ=[]
    =================================
    0x3ef: v3ef(0x0) = CONST 
    0x3f2: REVERT v3ef(0x0), v3ef(0x0)

    Begin block 0x3f3
    prev=[0x3e7], succ=[0x7d7]
    =================================
    0x3f5: v3f5(0x428) = CONST 
    0x3f8: v3f8(0x4) = CONST 
    0x3fb: v3fb = CALLDATASIZE 
    0x3fc: v3fc = SUB v3fb, v3f8(0x4)
    0x3fe: v3fe = ADD v3f8(0x4), v3fc
    0x402: v402 = CALLDATALOAD v3f8(0x4)
    0x403: v403(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x418: v418 = AND v403(0xffffffffffffffffffffffffffffffffffffffff), v402
    0x41a: v41a(0x20) = CONST 
    0x41c: v41c(0x24) = ADD v41a(0x20), v3f8(0x4)
    0x424: v424(0x7d7) = CONST 
    0x427: JUMP v424(0x7d7)

    Begin block 0x7d7
    prev=[0x3f3], succ=[0x82f, 0x833]
    =================================
    0x7d8: v7d8(0x2) = CONST 
    0x7da: v7da(0x0) = CONST 
    0x7dd: v7dd = SLOAD v7d8(0x2)
    0x7df: v7df(0x100) = CONST 
    0x7e2: v7e2(0x1) = EXP v7df(0x100), v7da(0x0)
    0x7e4: v7e4 = DIV v7dd, v7e2(0x1)
    0x7e5: v7e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fa: v7fa = AND v7e5(0xffffffffffffffffffffffffffffffffffffffff), v7e4
    0x7fb: v7fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x810: v810 = AND v7fb(0xffffffffffffffffffffffffffffffffffffffff), v7fa
    0x811: v811 = CALLER 
    0x812: v812(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x827: v827 = AND v812(0xffffffffffffffffffffffffffffffffffffffff), v811
    0x828: v828 = EQ v827, v810
    0x829: v829 = ISZERO v828
    0x82a: v82a = ISZERO v829
    0x82b: v82b(0x833) = CONST 
    0x82e: JUMPI v82b(0x833), v82a

    Begin block 0x82f
    prev=[0x7d7], succ=[]
    =================================
    0x82f: v82f(0x0) = CONST 
    0x832: REVERT v82f(0x0), v82f(0x0)

    Begin block 0x833
    prev=[0x7d7], succ=[0x428]
    =================================
    0x835: v835(0x0) = CONST 
    0x838: v838(0x100) = CONST 
    0x83b: v83b(0x1) = EXP v838(0x100), v835(0x0)
    0x83d: v83d = SLOAD v835(0x0)
    0x83f: v83f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x854: v854(0xffffffffffffffffffffffffffffffffffffffff) = MUL v83f(0xffffffffffffffffffffffffffffffffffffffff), v83b(0x1)
    0x855: v855(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v854(0xffffffffffffffffffffffffffffffffffffffff)
    0x856: v856 = AND v855(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v83d
    0x859: v859(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86e: v86e = AND v859(0xffffffffffffffffffffffffffffffffffffffff), v418
    0x86f: v86f = MUL v86e, v83b(0x1)
    0x870: v870 = OR v86f, v856
    0x872: SSTORE v835(0x0), v870
    0x875: JUMP v3f5(0x428)

    Begin block 0x428
    prev=[0x833], succ=[]
    =================================
    0x429: STOP 

}

function balanceOfEther(address)() public {
    Begin block 0x42a
    prev=[], succ=[0x432, 0x436]
    =================================
    0x42b: v42b = CALLVALUE 
    0x42d: v42d = ISZERO v42b
    0x42e: v42e(0x436) = CONST 
    0x431: JUMPI v42e(0x436), v42d

    Begin block 0x432
    prev=[0x42a], succ=[]
    =================================
    0x432: v432(0x0) = CONST 
    0x435: REVERT v432(0x0), v432(0x0)

    Begin block 0x436
    prev=[0x42a], succ=[0x876]
    =================================
    0x438: v438(0x46b) = CONST 
    0x43b: v43b(0x4) = CONST 
    0x43e: v43e = CALLDATASIZE 
    0x43f: v43f = SUB v43e, v43b(0x4)
    0x441: v441 = ADD v43b(0x4), v43f
    0x445: v445 = CALLDATALOAD v43b(0x4)
    0x446: v446(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x45b: v45b = AND v446(0xffffffffffffffffffffffffffffffffffffffff), v445
    0x45d: v45d(0x20) = CONST 
    0x45f: v45f(0x24) = ADD v45d(0x20), v43b(0x4)
    0x467: v467(0x876) = CONST 
    0x46a: JUMP v467(0x876)

    Begin block 0x876
    prev=[0x436], succ=[0x46b]
    =================================
    0x877: v877(0x7) = CONST 
    0x879: v879(0x20) = CONST 
    0x87b: MSTORE v879(0x20), v877(0x7)
    0x87d: v87d(0x0) = CONST 
    0x87f: MSTORE v87d(0x0), v45b
    0x880: v880(0x40) = CONST 
    0x882: v882(0x0) = CONST 
    0x884: v884 = SHA3 v882(0x0), v880(0x40)
    0x885: v885(0x0) = CONST 
    0x88b: v88b = SLOAD v884
    0x88d: JUMP v438(0x46b)

    Begin block 0x46b
    prev=[0x876], succ=[]
    =================================
    0x46c: v46c(0x40) = CONST 
    0x46e: v46e = MLOAD v46c(0x40)
    0x472: MSTORE v46e, v88b
    0x473: v473(0x20) = CONST 
    0x475: v475 = ADD v473(0x20), v46e
    0x479: v479(0x40) = CONST 
    0x47b: v47b = MLOAD v479(0x40)
    0x47e: v47e = SUB v475, v47b
    0x480: RETURN v47b, v47e

}

function sendToken(address,uint256)() public {
    Begin block 0x481
    prev=[], succ=[0x489, 0x48d]
    =================================
    0x482: v482 = CALLVALUE 
    0x484: v484 = ISZERO v482
    0x485: v485(0x48d) = CONST 
    0x488: JUMPI v485(0x48d), v484

    Begin block 0x489
    prev=[0x481], succ=[]
    =================================
    0x489: v489(0x0) = CONST 
    0x48c: REVERT v489(0x0), v489(0x0)

    Begin block 0x48d
    prev=[0x481], succ=[0x4cc]
    =================================
    0x48f: v48f(0x4cc) = CONST 
    0x492: v492(0x4) = CONST 
    0x495: v495 = CALLDATASIZE 
    0x496: v496 = SUB v495, v492(0x4)
    0x498: v498 = ADD v492(0x4), v496
    0x49c: v49c = CALLDATALOAD v492(0x4)
    0x49d: v49d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b2: v4b2 = AND v49d(0xffffffffffffffffffffffffffffffffffffffff), v49c
    0x4b4: v4b4(0x20) = CONST 
    0x4b6: v4b6(0x24) = ADD v4b4(0x20), v492(0x4)
    0x4bc: v4bc = CALLDATALOAD v4b6(0x24)
    0x4be: v4be(0x20) = CONST 
    0x4c0: v4c0(0x44) = ADD v4be(0x20), v4b6(0x24)
    0x4c8: v4c8(0x88e) = CONST 
    0x4cb: CALLPRIVATE v4c8(0x88e), v4bc, v4b2, v48f(0x4cc)

    Begin block 0x4cc
    prev=[0x48d], succ=[]
    =================================
    0x4cd: STOP 

}

function tokenReward()() public {
    Begin block 0x4ce
    prev=[], succ=[0x4d6, 0x4da]
    =================================
    0x4cf: v4cf = CALLVALUE 
    0x4d1: v4d1 = ISZERO v4cf
    0x4d2: v4d2(0x4da) = CONST 
    0x4d5: JUMPI v4d2(0x4da), v4d1

    Begin block 0x4d6
    prev=[0x4ce], succ=[]
    =================================
    0x4d6: v4d6(0x0) = CONST 
    0x4d9: REVERT v4d6(0x0), v4d6(0x0)

    Begin block 0x4da
    prev=[0x4ce], succ=[0x9ca]
    =================================
    0x4dc: v4dc(0x4e3) = CONST 
    0x4df: v4df(0x9ca) = CONST 
    0x4e2: JUMP v4df(0x9ca)

    Begin block 0x9ca
    prev=[0x4da], succ=[0x4e3]
    =================================
    0x9cb: v9cb(0x0) = CONST 
    0x9cf: v9cf = SLOAD v9cb(0x0)
    0x9d1: v9d1(0x100) = CONST 
    0x9d4: v9d4(0x1) = EXP v9d1(0x100), v9cb(0x0)
    0x9d6: v9d6 = DIV v9cf, v9d4(0x1)
    0x9d7: v9d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ec: v9ec = AND v9d7(0xffffffffffffffffffffffffffffffffffffffff), v9d6
    0x9ee: JUMP v4dc(0x4e3)

    Begin block 0x4e3
    prev=[0x9ca], succ=[]
    =================================
    0x4e4: v4e4(0x40) = CONST 
    0x4e6: v4e6 = MLOAD v4e4(0x40)
    0x4e9: v4e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4fe: v4fe = AND v4e9(0xffffffffffffffffffffffffffffffffffffffff), v9ec
    0x4ff: v4ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x514: v514 = AND v4ff(0xffffffffffffffffffffffffffffffffffffffff), v4fe
    0x516: MSTORE v4e6, v514
    0x517: v517(0x20) = CONST 
    0x519: v519 = ADD v517(0x20), v4e6
    0x51d: v51d(0x40) = CONST 
    0x51f: v51f = MLOAD v51d(0x40)
    0x522: v522 = SUB v519, v51f
    0x524: RETURN v51f, v522

}

function balanceOf(address)() public {
    Begin block 0x525
    prev=[], succ=[0x52d, 0x531]
    =================================
    0x526: v526 = CALLVALUE 
    0x528: v528 = ISZERO v526
    0x529: v529(0x531) = CONST 
    0x52c: JUMPI v529(0x531), v528

    Begin block 0x52d
    prev=[0x525], succ=[]
    =================================
    0x52d: v52d(0x0) = CONST 
    0x530: REVERT v52d(0x0), v52d(0x0)

    Begin block 0x531
    prev=[0x525], succ=[0x9ef]
    =================================
    0x533: v533(0x566) = CONST 
    0x536: v536(0x4) = CONST 
    0x539: v539 = CALLDATASIZE 
    0x53a: v53a = SUB v539, v536(0x4)
    0x53c: v53c = ADD v536(0x4), v53a
    0x540: v540 = CALLDATALOAD v536(0x4)
    0x541: v541(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x556: v556 = AND v541(0xffffffffffffffffffffffffffffffffffffffff), v540
    0x558: v558(0x20) = CONST 
    0x55a: v55a(0x24) = ADD v558(0x20), v536(0x4)
    0x562: v562(0x9ef) = CONST 
    0x565: JUMP v562(0x9ef)

    Begin block 0x9ef
    prev=[0x531], succ=[0x566]
    =================================
    0x9f0: v9f0(0x8) = CONST 
    0x9f2: v9f2(0x20) = CONST 
    0x9f4: MSTORE v9f2(0x20), v9f0(0x8)
    0x9f6: v9f6(0x0) = CONST 
    0x9f8: MSTORE v9f6(0x0), v556
    0x9f9: v9f9(0x40) = CONST 
    0x9fb: v9fb(0x0) = CONST 
    0x9fd: v9fd = SHA3 v9fb(0x0), v9f9(0x40)
    0x9fe: v9fe(0x0) = CONST 
    0xa04: va04 = SLOAD v9fd
    0xa06: JUMP v533(0x566)

    Begin block 0x566
    prev=[0x9ef], succ=[]
    =================================
    0x567: v567(0x40) = CONST 
    0x569: v569 = MLOAD v567(0x40)
    0x56d: MSTORE v569, va04
    0x56e: v56e(0x20) = CONST 
    0x570: v570 = ADD v56e(0x20), v569
    0x574: v574(0x40) = CONST 
    0x576: v576 = MLOAD v574(0x40)
    0x579: v579 = SUB v570, v576
    0x57b: RETURN v576, v579

}

function setEndtDate(uint256)() public {
    Begin block 0x57c
    prev=[], succ=[0x584, 0x588]
    =================================
    0x57d: v57d = CALLVALUE 
    0x57f: v57f = ISZERO v57d
    0x580: v580(0x588) = CONST 
    0x583: JUMPI v580(0x588), v57f

    Begin block 0x584
    prev=[0x57c], succ=[]
    =================================
    0x584: v584(0x0) = CONST 
    0x587: REVERT v584(0x0), v584(0x0)

    Begin block 0x588
    prev=[0x57c], succ=[0xa07]
    =================================
    0x58a: v58a(0x5a7) = CONST 
    0x58d: v58d(0x4) = CONST 
    0x590: v590 = CALLDATASIZE 
    0x591: v591 = SUB v590, v58d(0x4)
    0x593: v593 = ADD v58d(0x4), v591
    0x597: v597 = CALLDATALOAD v58d(0x4)
    0x599: v599(0x20) = CONST 
    0x59b: v59b(0x24) = ADD v599(0x20), v58d(0x4)
    0x5a3: v5a3(0xa07) = CONST 
    0x5a6: JUMP v5a3(0xa07)

    Begin block 0xa07
    prev=[0x588], succ=[0xa5f, 0xa63]
    =================================
    0xa08: va08(0x2) = CONST 
    0xa0a: va0a(0x0) = CONST 
    0xa0d: va0d = SLOAD va08(0x2)
    0xa0f: va0f(0x100) = CONST 
    0xa12: va12(0x1) = EXP va0f(0x100), va0a(0x0)
    0xa14: va14 = DIV va0d, va12(0x1)
    0xa15: va15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2a: va2a = AND va15(0xffffffffffffffffffffffffffffffffffffffff), va14
    0xa2b: va2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa40: va40 = AND va2b(0xffffffffffffffffffffffffffffffffffffffff), va2a
    0xa41: va41 = CALLER 
    0xa42: va42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa57: va57 = AND va42(0xffffffffffffffffffffffffffffffffffffffff), va41
    0xa58: va58 = EQ va57, va40
    0xa59: va59 = ISZERO va58
    0xa5a: va5a = ISZERO va59
    0xa5b: va5b(0xa63) = CONST 
    0xa5e: JUMPI va5b(0xa63), va5a

    Begin block 0xa5f
    prev=[0xa07], succ=[]
    =================================
    0xa5f: va5f(0x0) = CONST 
    0xa62: REVERT va5f(0x0), va5f(0x0)

    Begin block 0xa63
    prev=[0xa07], succ=[0x5a7]
    =================================
    0xa65: va65(0x5) = CONST 
    0xa69: SSTORE va65(0x5), v597
    0xa6c: JUMP v58a(0x5a7)

    Begin block 0x5a7
    prev=[0xa63], succ=[]
    =================================
    0x5a8: STOP 

}

function setStartDate(uint256)() public {
    Begin block 0x5a9
    prev=[], succ=[0x5b1, 0x5b5]
    =================================
    0x5aa: v5aa = CALLVALUE 
    0x5ac: v5ac = ISZERO v5aa
    0x5ad: v5ad(0x5b5) = CONST 
    0x5b0: JUMPI v5ad(0x5b5), v5ac

    Begin block 0x5b1
    prev=[0x5a9], succ=[]
    =================================
    0x5b1: v5b1(0x0) = CONST 
    0x5b4: REVERT v5b1(0x0), v5b1(0x0)

    Begin block 0x5b5
    prev=[0x5a9], succ=[0xa6d]
    =================================
    0x5b7: v5b7(0x5d4) = CONST 
    0x5ba: v5ba(0x4) = CONST 
    0x5bd: v5bd = CALLDATASIZE 
    0x5be: v5be = SUB v5bd, v5ba(0x4)
    0x5c0: v5c0 = ADD v5ba(0x4), v5be
    0x5c4: v5c4 = CALLDATALOAD v5ba(0x4)
    0x5c6: v5c6(0x20) = CONST 
    0x5c8: v5c8(0x24) = ADD v5c6(0x20), v5ba(0x4)
    0x5d0: v5d0(0xa6d) = CONST 
    0x5d3: JUMP v5d0(0xa6d)

    Begin block 0xa6d
    prev=[0x5b5], succ=[0xac5, 0xac9]
    =================================
    0xa6e: va6e(0x2) = CONST 
    0xa70: va70(0x0) = CONST 
    0xa73: va73 = SLOAD va6e(0x2)
    0xa75: va75(0x100) = CONST 
    0xa78: va78(0x1) = EXP va75(0x100), va70(0x0)
    0xa7a: va7a = DIV va73, va78(0x1)
    0xa7b: va7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa90: va90 = AND va7b(0xffffffffffffffffffffffffffffffffffffffff), va7a
    0xa91: va91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa6: vaa6 = AND va91(0xffffffffffffffffffffffffffffffffffffffff), va90
    0xaa7: vaa7 = CALLER 
    0xaa8: vaa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabd: vabd = AND vaa8(0xffffffffffffffffffffffffffffffffffffffff), vaa7
    0xabe: vabe = EQ vabd, vaa6
    0xabf: vabf = ISZERO vabe
    0xac0: vac0 = ISZERO vabf
    0xac1: vac1(0xac9) = CONST 
    0xac4: JUMPI vac1(0xac9), vac0

    Begin block 0xac5
    prev=[0xa6d], succ=[]
    =================================
    0xac5: vac5(0x0) = CONST 
    0xac8: REVERT vac5(0x0), vac5(0x0)

    Begin block 0xac9
    prev=[0xa6d], succ=[0x5d4]
    =================================
    0xacb: vacb(0x4) = CONST 
    0xacf: SSTORE vacb(0x4), v5c4
    0xad2: JUMP v5b7(0x5d4)

    Begin block 0x5d4
    prev=[0xac9], succ=[]
    =================================
    0x5d5: STOP 

}

function owner()() public {
    Begin block 0x5d6
    prev=[], succ=[0x5de, 0x5e2]
    =================================
    0x5d7: v5d7 = CALLVALUE 
    0x5d9: v5d9 = ISZERO v5d7
    0x5da: v5da(0x5e2) = CONST 
    0x5dd: JUMPI v5da(0x5e2), v5d9

    Begin block 0x5de
    prev=[0x5d6], succ=[]
    =================================
    0x5de: v5de(0x0) = CONST 
    0x5e1: REVERT v5de(0x0), v5de(0x0)

    Begin block 0x5e2
    prev=[0x5d6], succ=[0xad3]
    =================================
    0x5e4: v5e4(0x5eb) = CONST 
    0x5e7: v5e7(0xad3) = CONST 
    0x5ea: JUMP v5e7(0xad3)

    Begin block 0xad3
    prev=[0x5e2], succ=[0x5eb]
    =================================
    0xad4: vad4(0x3) = CONST 
    0xad6: vad6(0x0) = CONST 
    0xad9: vad9 = SLOAD vad4(0x3)
    0xadb: vadb(0x100) = CONST 
    0xade: vade(0x1) = EXP vadb(0x100), vad6(0x0)
    0xae0: vae0 = DIV vad9, vade(0x1)
    0xae1: vae1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf6: vaf6 = AND vae1(0xffffffffffffffffffffffffffffffffffffffff), vae0
    0xaf8: JUMP v5e4(0x5eb)

    Begin block 0x5eb
    prev=[0xad3], succ=[]
    =================================
    0x5ec: v5ec(0x40) = CONST 
    0x5ee: v5ee = MLOAD v5ec(0x40)
    0x5f1: v5f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x606: v606 = AND v5f1(0xffffffffffffffffffffffffffffffffffffffff), vaf6
    0x607: v607(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61c: v61c = AND v607(0xffffffffffffffffffffffffffffffffffffffff), v606
    0x61e: MSTORE v5ee, v61c
    0x61f: v61f(0x20) = CONST 
    0x621: v621 = ADD v61f(0x20), v5ee
    0x625: v625(0x40) = CONST 
    0x627: v627 = MLOAD v625(0x40)
    0x62a: v62a = SUB v621, v627
    0x62c: RETURN v627, v62a

}

function setPrice(uint256)() public {
    Begin block 0x62d
    prev=[], succ=[0x635, 0x639]
    =================================
    0x62e: v62e = CALLVALUE 
    0x630: v630 = ISZERO v62e
    0x631: v631(0x639) = CONST 
    0x634: JUMPI v631(0x639), v630

    Begin block 0x635
    prev=[0x62d], succ=[]
    =================================
    0x635: v635(0x0) = CONST 
    0x638: REVERT v635(0x0), v635(0x0)

    Begin block 0x639
    prev=[0x62d], succ=[0xaf9]
    =================================
    0x63b: v63b(0x658) = CONST 
    0x63e: v63e(0x4) = CONST 
    0x641: v641 = CALLDATASIZE 
    0x642: v642 = SUB v641, v63e(0x4)
    0x644: v644 = ADD v63e(0x4), v642
    0x648: v648 = CALLDATALOAD v63e(0x4)
    0x64a: v64a(0x20) = CONST 
    0x64c: v64c(0x24) = ADD v64a(0x20), v63e(0x4)
    0x654: v654(0xaf9) = CONST 
    0x657: JUMP v654(0xaf9)

    Begin block 0xaf9
    prev=[0x639], succ=[0xb51, 0xb55]
    =================================
    0xafa: vafa(0x2) = CONST 
    0xafc: vafc(0x0) = CONST 
    0xaff: vaff = SLOAD vafa(0x2)
    0xb01: vb01(0x100) = CONST 
    0xb04: vb04(0x1) = EXP vb01(0x100), vafc(0x0)
    0xb06: vb06 = DIV vaff, vb04(0x1)
    0xb07: vb07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1c: vb1c = AND vb07(0xffffffffffffffffffffffffffffffffffffffff), vb06
    0xb1d: vb1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb32: vb32 = AND vb1d(0xffffffffffffffffffffffffffffffffffffffff), vb1c
    0xb33: vb33 = CALLER 
    0xb34: vb34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb49: vb49 = AND vb34(0xffffffffffffffffffffffffffffffffffffffff), vb33
    0xb4a: vb4a = EQ vb49, vb32
    0xb4b: vb4b = ISZERO vb4a
    0xb4c: vb4c = ISZERO vb4b
    0xb4d: vb4d(0xb55) = CONST 
    0xb50: JUMPI vb4d(0xb55), vb4c

    Begin block 0xb51
    prev=[0xaf9], succ=[]
    =================================
    0xb51: vb51(0x0) = CONST 
    0xb54: REVERT vb51(0x0), vb51(0x0)

    Begin block 0xb55
    prev=[0xaf9], succ=[0x658]
    =================================
    0xb57: vb57(0x1) = CONST 
    0xb5b: SSTORE vb57(0x1), v648
    0xb5e: JUMP v63b(0x658)

    Begin block 0x658
    prev=[0xb55], succ=[]
    =================================
    0x659: STOP 

}

function tokenAddress(address)() public {
    Begin block 0x65a
    prev=[], succ=[0x662, 0x666]
    =================================
    0x65b: v65b = CALLVALUE 
    0x65d: v65d = ISZERO v65b
    0x65e: v65e(0x666) = CONST 
    0x661: JUMPI v65e(0x666), v65d

    Begin block 0x662
    prev=[0x65a], succ=[]
    =================================
    0x662: v662(0x0) = CONST 
    0x665: REVERT v662(0x0), v662(0x0)

    Begin block 0x666
    prev=[0x65a], succ=[0xb5f]
    =================================
    0x668: v668(0x69b) = CONST 
    0x66b: v66b(0x4) = CONST 
    0x66e: v66e = CALLDATASIZE 
    0x66f: v66f = SUB v66e, v66b(0x4)
    0x671: v671 = ADD v66b(0x4), v66f
    0x675: v675 = CALLDATALOAD v66b(0x4)
    0x676: v676(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68b: v68b = AND v676(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x68d: v68d(0x20) = CONST 
    0x68f: v68f(0x24) = ADD v68d(0x20), v66b(0x4)
    0x697: v697(0xb5f) = CONST 
    0x69a: JUMP v697(0xb5f)

    Begin block 0xb5f
    prev=[0x666], succ=[0x69b]
    =================================
    0xb60: vb60(0x6) = CONST 
    0xb62: vb62(0x20) = CONST 
    0xb64: MSTORE vb62(0x20), vb60(0x6)
    0xb66: vb66(0x0) = CONST 
    0xb68: MSTORE vb66(0x0), v68b
    0xb69: vb69(0x40) = CONST 
    0xb6b: vb6b(0x0) = CONST 
    0xb6d: vb6d = SHA3 vb6b(0x0), vb69(0x40)
    0xb6e: vb6e(0x0) = CONST 
    0xb72: vb72 = SLOAD vb6d
    0xb74: vb74(0x100) = CONST 
    0xb77: vb77(0x1) = EXP vb74(0x100), vb6e(0x0)
    0xb79: vb79 = DIV vb72, vb77(0x1)
    0xb7a: vb7a(0xff) = CONST 
    0xb7c: vb7c = AND vb7a(0xff), vb79
    0xb7e: JUMP v668(0x69b)

    Begin block 0x69b
    prev=[0xb5f], succ=[]
    =================================
    0x69c: v69c(0x40) = CONST 
    0x69e: v69e = MLOAD v69c(0x40)
    0x6a1: v6a1 = ISZERO vb7c
    0x6a2: v6a2 = ISZERO v6a1
    0x6a3: v6a3 = ISZERO v6a2
    0x6a4: v6a4 = ISZERO v6a3
    0x6a6: MSTORE v69e, v6a4
    0x6a7: v6a7(0x20) = CONST 
    0x6a9: v6a9 = ADD v6a7(0x20), v69e
    0x6ad: v6ad(0x40) = CONST 
    0x6af: v6af = MLOAD v6ad(0x40)
    0x6b2: v6b2 = SUB v6a9, v6af
    0x6b4: RETURN v6af, v6b2

}

function price()() public {
    Begin block 0x6b5
    prev=[], succ=[0x6bd, 0x6c1]
    =================================
    0x6b6: v6b6 = CALLVALUE 
    0x6b8: v6b8 = ISZERO v6b6
    0x6b9: v6b9(0x6c1) = CONST 
    0x6bc: JUMPI v6b9(0x6c1), v6b8

    Begin block 0x6bd
    prev=[0x6b5], succ=[]
    =================================
    0x6bd: v6bd(0x0) = CONST 
    0x6c0: REVERT v6bd(0x0), v6bd(0x0)

    Begin block 0x6c1
    prev=[0x6b5], succ=[0xb7f]
    =================================
    0x6c3: v6c3(0x6ca) = CONST 
    0x6c6: v6c6(0xb7f) = CONST 
    0x6c9: JUMP v6c6(0xb7f)

    Begin block 0xb7f
    prev=[0x6c1], succ=[0x6ca]
    =================================
    0xb80: vb80(0x1) = CONST 
    0xb82: vb82 = SLOAD vb80(0x1)
    0xb84: JUMP v6c3(0x6ca)

    Begin block 0x6ca
    prev=[0xb7f], succ=[]
    =================================
    0x6cb: v6cb(0x40) = CONST 
    0x6cd: v6cd = MLOAD v6cb(0x40)
    0x6d1: MSTORE v6cd, vb82
    0x6d2: v6d2(0x20) = CONST 
    0x6d4: v6d4 = ADD v6d2(0x20), v6cd
    0x6d8: v6d8(0x40) = CONST 
    0x6da: v6da = MLOAD v6d8(0x40)
    0x6dd: v6dd = SUB v6d4, v6da
    0x6df: RETURN v6da, v6dd

}

function endDate()() public {
    Begin block 0x6e0
    prev=[], succ=[0x6e8, 0x6ec]
    =================================
    0x6e1: v6e1 = CALLVALUE 
    0x6e3: v6e3 = ISZERO v6e1
    0x6e4: v6e4(0x6ec) = CONST 
    0x6e7: JUMPI v6e4(0x6ec), v6e3

    Begin block 0x6e8
    prev=[0x6e0], succ=[]
    =================================
    0x6e8: v6e8(0x0) = CONST 
    0x6eb: REVERT v6e8(0x0), v6e8(0x0)

    Begin block 0x6ec
    prev=[0x6e0], succ=[0xb85]
    =================================
    0x6ee: v6ee(0x6f5) = CONST 
    0x6f1: v6f1(0xb85) = CONST 
    0x6f4: JUMP v6f1(0xb85)

    Begin block 0xb85
    prev=[0x6ec], succ=[0x6f5]
    =================================
    0xb86: vb86(0x5) = CONST 
    0xb88: vb88 = SLOAD vb86(0x5)
    0xb8a: JUMP v6ee(0x6f5)

    Begin block 0x6f5
    prev=[0xb85], succ=[]
    =================================
    0x6f6: v6f6(0x40) = CONST 
    0x6f8: v6f8 = MLOAD v6f6(0x40)
    0x6fc: MSTORE v6f8, vb88
    0x6fd: v6fd(0x20) = CONST 
    0x6ff: v6ff = ADD v6fd(0x20), v6f8
    0x703: v703(0x40) = CONST 
    0x705: v705 = MLOAD v703(0x40)
    0x708: v708 = SUB v6ff, v705
    0x70a: RETURN v705, v708

}

function 0x88e(v88earg0, v88earg1, v88earg2) private {
    Begin block 0x88e
    prev=[], succ=[0x8e6, 0x8ea]
    =================================
    0x88f: v88f(0x2) = CONST 
    0x891: v891(0x0) = CONST 
    0x894: v894 = SLOAD v88f(0x2)
    0x896: v896(0x100) = CONST 
    0x899: v899(0x1) = EXP v896(0x100), v891(0x0)
    0x89b: v89b = DIV v894, v899(0x1)
    0x89c: v89c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b1: v8b1 = AND v89c(0xffffffffffffffffffffffffffffffffffffffff), v89b
    0x8b2: v8b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c7: v8c7 = AND v8b2(0xffffffffffffffffffffffffffffffffffffffff), v8b1
    0x8c8: v8c8 = CALLER 
    0x8c9: v8c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8de: v8de = AND v8c9(0xffffffffffffffffffffffffffffffffffffffff), v8c8
    0x8df: v8df = EQ v8de, v8c7
    0x8e0: v8e0 = ISZERO v8df
    0x8e1: v8e1 = ISZERO v8e0
    0x8e2: v8e2(0x8ea) = CONST 
    0x8e5: JUMPI v8e2(0x8ea), v8e1

    Begin block 0x8e6
    prev=[0x88e], succ=[]
    =================================
    0x8e6: v8e6(0x0) = CONST 
    0x8e9: REVERT v8e6(0x0), v8e6(0x0)

    Begin block 0x8ea
    prev=[0x88e], succ=[0x9aa, 0x9ae]
    =================================
    0x8eb: v8eb(0x0) = CONST 
    0x8ef: v8ef = SLOAD v8eb(0x0)
    0x8f1: v8f1(0x100) = CONST 
    0x8f4: v8f4(0x1) = EXP v8f1(0x100), v8eb(0x0)
    0x8f6: v8f6 = DIV v8ef, v8f4(0x1)
    0x8f7: v8f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90c: v90c = AND v8f7(0xffffffffffffffffffffffffffffffffffffffff), v8f6
    0x90d: v90d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x922: v922 = AND v90d(0xffffffffffffffffffffffffffffffffffffffff), v90c
    0x923: v923(0xa9059cbb) = CONST 
    0x92a: v92a(0x40) = CONST 
    0x92c: v92c = MLOAD v92a(0x40)
    0x92e: v92e(0xffffffff) = CONST 
    0x933: v933(0xa9059cbb) = AND v92e(0xffffffff), v923(0xa9059cbb)
    0x934: v934(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x952: v952(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v934(0x100000000000000000000000000000000000000000000000000000000), v933(0xa9059cbb)
    0x954: MSTORE v92c, v952(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x955: v955(0x4) = CONST 
    0x957: v957 = ADD v955(0x4), v92c
    0x95a: v95a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96f: v96f = AND v95a(0xffffffffffffffffffffffffffffffffffffffff), v88earg1
    0x970: v970(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x985: v985 = AND v970(0xffffffffffffffffffffffffffffffffffffffff), v96f
    0x987: MSTORE v957, v985
    0x988: v988(0x20) = CONST 
    0x98a: v98a = ADD v988(0x20), v957
    0x98d: MSTORE v98a, v88earg0
    0x98e: v98e(0x20) = CONST 
    0x990: v990 = ADD v98e(0x20), v98a
    0x995: v995(0x0) = CONST 
    0x997: v997(0x40) = CONST 
    0x999: v999 = MLOAD v997(0x40)
    0x99c: v99c = SUB v990, v999
    0x99e: v99e(0x0) = CONST 
    0x9a2: v9a2 = EXTCODESIZE v922
    0x9a3: v9a3 = ISZERO v9a2
    0x9a5: v9a5 = ISZERO v9a3
    0x9a6: v9a6(0x9ae) = CONST 
    0x9a9: JUMPI v9a6(0x9ae), v9a5

    Begin block 0x9aa
    prev=[0x8ea], succ=[]
    =================================
    0x9aa: v9aa(0x0) = CONST 
    0x9ad: REVERT v9aa(0x0), v9aa(0x0)

    Begin block 0x9ae
    prev=[0x8ea], succ=[0x9b9, 0x9c2]
    =================================
    0x9b0: v9b0 = GAS 
    0x9b1: v9b1 = CALL v9b0, v922, v99e(0x0), v999, v99c, v999, v995(0x0)
    0x9b2: v9b2 = ISZERO v9b1
    0x9b4: v9b4 = ISZERO v9b2
    0x9b5: v9b5(0x9c2) = CONST 
    0x9b8: JUMPI v9b5(0x9c2), v9b4

    Begin block 0x9b9
    prev=[0x9ae], succ=[]
    =================================
    0x9b9: v9b9 = RETURNDATASIZE 
    0x9ba: v9ba(0x0) = CONST 
    0x9bd: RETURNDATACOPY v9ba(0x0), v9ba(0x0), v9b9
    0x9be: v9be = RETURNDATASIZE 
    0x9bf: v9bf(0x0) = CONST 
    0x9c1: REVERT v9bf(0x0), v9be

    Begin block 0x9c2
    prev=[0x9ae], succ=[]
    =================================
    0x9c9: RETURNPRIVATE v88earg2

}

function fallback()() public {
    Begin block 0xdb
    prev=[], succ=[0xe9, 0xed]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xde: vde(0x4) = CONST 
    0xe0: ve0 = SLOAD vde(0x4)
    0xe1: ve1 = TIMESTAMP 
    0xe2: ve2 = GT ve1, ve0
    0xe3: ve3 = ISZERO ve2
    0xe4: ve4 = ISZERO ve3
    0xe5: ve5(0xed) = CONST 
    0xe8: JUMPI ve5(0xed), ve4

    Begin block 0xe9
    prev=[0xdb], succ=[]
    =================================
    0xe9: ve9(0x0) = CONST 
    0xec: REVERT ve9(0x0), ve9(0x0)

    Begin block 0xed
    prev=[0xdb], succ=[0xf9, 0xfd]
    =================================
    0xee: vee(0x5) = CONST 
    0xf0: vf0 = SLOAD vee(0x5)
    0xf1: vf1 = TIMESTAMP 
    0xf2: vf2 = LT vf1, vf0
    0xf3: vf3 = ISZERO vf2
    0xf4: vf4 = ISZERO vf3
    0xf5: vf5(0xfd) = CONST 
    0xf8: JUMPI vf5(0xfd), vf4

    Begin block 0xf9
    prev=[0xed], succ=[]
    =================================
    0xf9: vf9(0x0) = CONST 
    0xfc: REVERT vf9(0x0), vf9(0x0)

    Begin block 0xfd
    prev=[0xed], succ=[0x114, 0x115]
    =================================
    0xfe: vfe(0x1) = CONST 
    0x100: v100 = SLOAD vfe(0x1)
    0x103: v103(0xde0b6b3a7640000) = CONST 
    0x10c: v10c = CALLVALUE 
    0x10e: v10e(0x0) = ISZERO v103(0xde0b6b3a7640000)
    0x10f: v10f(0x1) = ISZERO v10e(0x0)
    0x110: v110(0x115) = CONST 
    0x113: JUMPI v110(0x115), v10f(0x1)

    Begin block 0x114
    prev=[0xfd], succ=[]
    =================================
    0x114: THROW 

    Begin block 0x115
    prev=[0xfd], succ=[0x222, 0x226]
    =================================
    0x116: v116 = DIV v10c, v103(0xde0b6b3a7640000)
    0x117: v117(0x7) = CONST 
    0x119: v119(0x0) = CONST 
    0x11b: v11b = CALLER 
    0x11c: v11c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131: v131 = AND v11c(0xffffffffffffffffffffffffffffffffffffffff), v11b
    0x132: v132(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x147: v147 = AND v132(0xffffffffffffffffffffffffffffffffffffffff), v131
    0x149: MSTORE v119(0x0), v147
    0x14a: v14a(0x20) = CONST 
    0x14c: v14c(0x20) = ADD v14a(0x20), v119(0x0)
    0x14f: MSTORE v14c(0x20), v117(0x7)
    0x150: v150(0x20) = CONST 
    0x152: v152(0x40) = ADD v150(0x20), v14c(0x20)
    0x153: v153(0x0) = CONST 
    0x155: v155 = SHA3 v153(0x0), v152(0x40)
    0x156: v156(0x0) = CONST 
    0x15a: v15a = SLOAD v155
    0x15b: v15b = ADD v15a, v116
    0x161: SSTORE v155, v15b
    0x163: v163(0x0) = CONST 
    0x167: v167 = SLOAD v163(0x0)
    0x169: v169(0x100) = CONST 
    0x16c: v16c(0x1) = EXP v169(0x100), v163(0x0)
    0x16e: v16e = DIV v167, v16c(0x1)
    0x16f: v16f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184: v184 = AND v16f(0xffffffffffffffffffffffffffffffffffffffff), v16e
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a: v19a = AND v185(0xffffffffffffffffffffffffffffffffffffffff), v184
    0x19b: v19b(0xa9059cbb) = CONST 
    0x1a0: v1a0 = CALLER 
    0x1a2: v1a2(0x40) = CONST 
    0x1a4: v1a4 = MLOAD v1a2(0x40)
    0x1a6: v1a6(0xffffffff) = CONST 
    0x1ab: v1ab(0xa9059cbb) = AND v1a6(0xffffffff), v19b(0xa9059cbb)
    0x1ac: v1ac(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1ca: v1ca(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1ac(0x100000000000000000000000000000000000000000000000000000000), v1ab(0xa9059cbb)
    0x1cc: MSTORE v1a4, v1ca(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1cd: v1cd(0x4) = CONST 
    0x1cf: v1cf = ADD v1cd(0x4), v1a4
    0x1d2: v1d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e7: v1e7 = AND v1d2(0xffffffffffffffffffffffffffffffffffffffff), v1a0
    0x1e8: v1e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fd: v1fd = AND v1e8(0xffffffffffffffffffffffffffffffffffffffff), v1e7
    0x1ff: MSTORE v1cf, v1fd
    0x200: v200(0x20) = CONST 
    0x202: v202 = ADD v200(0x20), v1cf
    0x205: MSTORE v202, v100
    0x206: v206(0x20) = CONST 
    0x208: v208 = ADD v206(0x20), v202
    0x20d: v20d(0x0) = CONST 
    0x20f: v20f(0x40) = CONST 
    0x211: v211 = MLOAD v20f(0x40)
    0x214: v214 = SUB v208, v211
    0x216: v216(0x0) = CONST 
    0x21a: v21a = EXTCODESIZE v19a
    0x21b: v21b = ISZERO v21a
    0x21d: v21d = ISZERO v21b
    0x21e: v21e(0x226) = CONST 
    0x221: JUMPI v21e(0x226), v21d

    Begin block 0x222
    prev=[0x115], succ=[]
    =================================
    0x222: v222(0x0) = CONST 
    0x225: REVERT v222(0x0), v222(0x0)

    Begin block 0x226
    prev=[0x115], succ=[0x231, 0x23a]
    =================================
    0x228: v228 = GAS 
    0x229: v229 = CALL v228, v19a, v216(0x0), v211, v214, v211, v20d(0x0)
    0x22a: v22a = ISZERO v229
    0x22c: v22c = ISZERO v22a
    0x22d: v22d(0x23a) = CONST 
    0x230: JUMPI v22d(0x23a), v22c

    Begin block 0x231
    prev=[0x226], succ=[]
    =================================
    0x231: v231 = RETURNDATASIZE 
    0x232: v232(0x0) = CONST 
    0x235: RETURNDATACOPY v232(0x0), v232(0x0), v231
    0x236: v236 = RETURNDATASIZE 
    0x237: v237(0x0) = CONST 
    0x239: REVERT v237(0x0), v236

    Begin block 0x23a
    prev=[0x226], succ=[0x315, 0x31e]
    =================================
    0x23f: v23f(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x260: v260 = CALLER 
    0x262: v262(0x1) = CONST 
    0x264: v264(0x40) = CONST 
    0x266: v266 = MLOAD v264(0x40)
    0x269: v269(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27e: v27e = AND v269(0xffffffffffffffffffffffffffffffffffffffff), v260
    0x27f: v27f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x294: v294 = AND v27f(0xffffffffffffffffffffffffffffffffffffffff), v27e
    0x296: MSTORE v266, v294
    0x297: v297(0x20) = CONST 
    0x299: v299 = ADD v297(0x20), v266
    0x29c: MSTORE v299, v100
    0x29d: v29d(0x20) = CONST 
    0x29f: v29f = ADD v29d(0x20), v299
    0x2a1: v2a1(0x0) = ISZERO v262(0x1)
    0x2a2: v2a2(0x1) = ISZERO v2a1(0x0)
    0x2a3: v2a3(0x0) = ISZERO v2a2(0x1)
    0x2a4: v2a4(0x1) = ISZERO v2a3(0x0)
    0x2a6: MSTORE v29f, v2a4(0x1)
    0x2a7: v2a7(0x20) = CONST 
    0x2a9: v2a9 = ADD v2a7(0x20), v29f
    0x2af: v2af(0x40) = CONST 
    0x2b1: v2b1 = MLOAD v2af(0x40)
    0x2b4: v2b4 = SUB v2a9, v2b1
    0x2b6: LOG1 v2b1, v2b4, v23f(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x2b7: v2b7(0x3) = CONST 
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: v2bc = SLOAD v2b7(0x3)
    0x2be: v2be(0x100) = CONST 
    0x2c1: v2c1(0x1) = EXP v2be(0x100), v2b9(0x0)
    0x2c3: v2c3 = DIV v2bc, v2c1(0x1)
    0x2c4: v2c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d9: v2d9 = AND v2c4(0xffffffffffffffffffffffffffffffffffffffff), v2c3
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ef: v2ef = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2d9
    0x2f0: v2f0(0x8fc) = CONST 
    0x2f3: v2f3 = CALLVALUE 
    0x2f6: v2f6 = ISZERO v2f3
    0x2f7: v2f7 = MUL v2f6, v2f0(0x8fc)
    0x2f9: v2f9(0x40) = CONST 
    0x2fb: v2fb = MLOAD v2f9(0x40)
    0x2fc: v2fc(0x0) = CONST 
    0x2fe: v2fe(0x40) = CONST 
    0x300: v300 = MLOAD v2fe(0x40)
    0x303: v303 = SUB v2fb, v300
    0x308: v308 = CALL v2f7, v2ef, v2f3, v300, v303, v300, v2fc(0x0)
    0x30e: v30e = ISZERO v308
    0x310: v310 = ISZERO v30e
    0x311: v311(0x31e) = CONST 
    0x314: JUMPI v311(0x31e), v310

    Begin block 0x315
    prev=[0x23a], succ=[]
    =================================
    0x315: v315 = RETURNDATASIZE 
    0x316: v316(0x0) = CONST 
    0x319: RETURNDATACOPY v316(0x0), v316(0x0), v315
    0x31a: v31a = RETURNDATASIZE 
    0x31b: v31b(0x0) = CONST 
    0x31d: REVERT v31b(0x0), v31a

    Begin block 0x31e
    prev=[0x23a], succ=[]
    =================================
    0x321: STOP 

}

