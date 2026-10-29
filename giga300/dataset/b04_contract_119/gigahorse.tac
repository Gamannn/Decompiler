// ---- Gigahorse recovered facts ----
// Contract: b04_contract_119
// Public functions (12):
//   accountBuyLimit()  [0xdf9d3580]
//   accountToBoughtNum(address)  [0xbaf16d5a]
//   buyPresale()  [0x9fcdec61]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   remainPackage()  [0x12dcb676]
//   totalSupplyForPresale()  [0xbcbf5b90]
//   transferOwnership(address)  [0xf2fde38b]
//   unpause()  [0x3f4ba83a]
//   withdrawETH()  [0xe086e5ec]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
// Access-guarded functions (4):
//   buyPresale() guarded by 0x1
//   pause() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   unpause() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x888a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x108a: v108a(0x888a) = CONST 
    0x10aa: JUMPI v108a(0x888a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x928a]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x12dcb676) = CONST 
    0x3c: v3c = EQ v37(0x12dcb676), v35
    0x1a8a: v1a8a(0x928a) = CONST 
    0x1aaa: JUMPI v1a8a(0x928a), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x9c8a]
    =================================
    0x42: v42(0x3f4ba83a) = CONST 
    0x47: v47 = EQ v42(0x3f4ba83a), v35
    0x248a: v248a(0x9c8a) = CONST 
    0x24aa: JUMPI v248a(0x9c8a), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xa68a]
    =================================
    0x4d: v4d(0x5c975abb) = CONST 
    0x52: v52 = EQ v4d(0x5c975abb), v35
    0x2e8a: v2e8a(0xa68a) = CONST 
    0x2eaa: JUMPI v2e8a(0xa68a), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xb08a]
    =================================
    0x58: v58(0x8456cb59) = CONST 
    0x5d: v5d = EQ v58(0x8456cb59), v35
    0x388a: v388a(0xb08a) = CONST 
    0x38aa: JUMPI v388a(0xb08a), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xba8a]
    =================================
    0x63: v63(0x8da5cb5b) = CONST 
    0x68: v68 = EQ v63(0x8da5cb5b), v35
    0x428a: v428a(0xba8a) = CONST 
    0x42aa: JUMPI v428a(0xba8a), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xc48a]
    =================================
    0x6e: v6e(0x9fcdec61) = CONST 
    0x73: v73 = EQ v6e(0x9fcdec61), v35
    0x4c8a: v4c8a(0xc48a) = CONST 
    0x4caa: JUMPI v4c8a(0xc48a), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0xce8a]
    =================================
    0x79: v79(0xbaf16d5a) = CONST 
    0x7e: v7e = EQ v79(0xbaf16d5a), v35
    0x568a: v568a(0xce8a) = CONST 
    0x56aa: JUMPI v568a(0xce8a), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0xd88a]
    =================================
    0x84: v84(0xbcbf5b90) = CONST 
    0x89: v89 = EQ v84(0xbcbf5b90), v35
    0x608a: v608a(0xd88a) = CONST 
    0x60aa: JUMPI v608a(0xd88a), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0xe28a]
    =================================
    0x8f: v8f(0xdf9d3580) = CONST 
    0x94: v94 = EQ v8f(0xdf9d3580), v35
    0x6a8a: v6a8a(0xe28a) = CONST 
    0x6aaa: JUMPI v6a8a(0xe28a), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0xec8a]
    =================================
    0x9a: v9a(0xe086e5ec) = CONST 
    0x9f: v9f = EQ v9a(0xe086e5ec), v35
    0x748a: v748a(0xec8a) = CONST 
    0x74aa: JUMPI v748a(0xec8a), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xf68a, 0x888a]
    =================================
    0xa5: va5(0xf2fde38b) = CONST 
    0xaa: vaa = EQ va5(0xf2fde38b), v35
    0x7e8a: v7e8a(0xf68a) = CONST 
    0x7eaa: JUMPI v7e8a(0xf68a), vaa

    Begin block 0xf68a
    prev=[0xa4], succ=[]
    =================================
    0xf6aa: vf6aa(0x247) = CONST 
    0xf6ca: CALLPRIVATE vf6aa(0x247)

    Begin block 0x888a
    prev=[0x0, 0xa4], succ=[]
    =================================
    0x88aa: v88aa(0xaf) = CONST 
    0x88ca: CALLPRIVATE v88aa(0xaf)

    Begin block 0xec8a
    prev=[0x99], succ=[]
    =================================
    0xecaa: vecaa(0x232) = CONST 
    0xecca: CALLPRIVATE vecaa(0x232)

    Begin block 0xe28a
    prev=[0x8e], succ=[]
    =================================
    0xe2aa: ve2aa(0x209) = CONST 
    0xe2ca: CALLPRIVATE ve2aa(0x209)

    Begin block 0xd88a
    prev=[0x83], succ=[]
    =================================
    0xd8aa: vd8aa(0x1e0) = CONST 
    0xd8ca: CALLPRIVATE vd8aa(0x1e0)

    Begin block 0xce8a
    prev=[0x78], succ=[]
    =================================
    0xceaa: vceaa(0x193) = CONST 
    0xceca: CALLPRIVATE vceaa(0x193)

    Begin block 0xc48a
    prev=[0x6d], succ=[]
    =================================
    0xc4aa: vc4aa(0x189) = CONST 
    0xc4ca: CALLPRIVATE vc4aa(0x189)

    Begin block 0xba8a
    prev=[0x62], succ=[]
    =================================
    0xbaaa: vbaaa(0x134) = CONST 
    0xbaca: CALLPRIVATE vbaaa(0x134)

    Begin block 0xb08a
    prev=[0x57], succ=[]
    =================================
    0xb0aa: vb0aa(0x11f) = CONST 
    0xb0ca: CALLPRIVATE vb0aa(0x11f)

    Begin block 0xa68a
    prev=[0x4c], succ=[]
    =================================
    0xa6aa: va6aa(0xf2) = CONST 
    0xa6ca: CALLPRIVATE va6aa(0xf2)

    Begin block 0x9c8a
    prev=[0x41], succ=[]
    =================================
    0x9caa: v9caa(0xdd) = CONST 
    0x9cca: CALLPRIVATE v9caa(0xdd)

    Begin block 0x928a
    prev=[0xd], succ=[]
    =================================
    0x92aa: v92aa(0xb4) = CONST 
    0x92ca: CALLPRIVATE v92aa(0xb4)

}

function pause()() public {
    Begin block 0x11f
    prev=[], succ=[0x126, 0x12a]
    =================================
    0x120: v120 = CALLVALUE 
    0x121: v121 = ISZERO v120
    0x122: v122(0x12a) = CONST 
    0x125: JUMPI v122(0x12a), v121

    Begin block 0x126
    prev=[0x11f], succ=[]
    =================================
    0x126: v126(0x0) = CONST 
    0x129: REVERT v126(0x0), v126(0x0)

    Begin block 0x12a
    prev=[0x11f], succ=[0x357]
    =================================
    0x12b: v12b(0x132) = CONST 
    0x12e: v12e(0x357) = CONST 
    0x131: JUMP v12e(0x357)

    Begin block 0x357
    prev=[0x12a], succ=[0x3ae, 0x3b2]
    =================================
    0x358: v358(0x0) = CONST 
    0x35c: v35c = SLOAD v358(0x0)
    0x35e: v35e(0x100) = CONST 
    0x361: v361(0x1) = EXP v35e(0x100), v358(0x0)
    0x363: v363 = DIV v35c, v361(0x1)
    0x364: v364(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x379: v379 = AND v364(0xffffffffffffffffffffffffffffffffffffffff), v363
    0x37a: v37a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38f: v38f = AND v37a(0xffffffffffffffffffffffffffffffffffffffff), v379
    0x390: v390 = CALLER 
    0x391: v391(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a6: v3a6 = AND v391(0xffffffffffffffffffffffffffffffffffffffff), v390
    0x3a7: v3a7 = EQ v3a6, v38f
    0x3a8: v3a8 = ISZERO v3a7
    0x3a9: v3a9 = ISZERO v3a8
    0x3aa: v3aa(0x3b2) = CONST 
    0x3ad: JUMPI v3aa(0x3b2), v3a9

    Begin block 0x3ae
    prev=[0x357], succ=[]
    =================================
    0x3ae: v3ae(0x0) = CONST 
    0x3b1: REVERT v3ae(0x0), v3ae(0x0)

    Begin block 0x3b2
    prev=[0x357], succ=[0x3ca, 0x3ce]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b5: v3b5(0x14) = CONST 
    0x3b8: v3b8 = SLOAD v3b3(0x0)
    0x3ba: v3ba(0x100) = CONST 
    0x3bd: v3bd(0x10000000000000000000000000000000000000000) = EXP v3ba(0x100), v3b5(0x14)
    0x3bf: v3bf = DIV v3b8, v3bd(0x10000000000000000000000000000000000000000)
    0x3c0: v3c0(0xff) = CONST 
    0x3c2: v3c2 = AND v3c0(0xff), v3bf
    0x3c3: v3c3 = ISZERO v3c2
    0x3c4: v3c4 = ISZERO v3c3
    0x3c5: v3c5 = ISZERO v3c4
    0x3c6: v3c6(0x3ce) = CONST 
    0x3c9: JUMPI v3c6(0x3ce), v3c5

    Begin block 0x3ca
    prev=[0x3b2], succ=[]
    =================================
    0x3ca: v3ca(0x0) = CONST 
    0x3cd: REVERT v3ca(0x0), v3ca(0x0)

    Begin block 0x3ce
    prev=[0x3b2], succ=[0x132]
    =================================
    0x3cf: v3cf(0x1) = CONST 
    0x3d1: v3d1(0x0) = CONST 
    0x3d3: v3d3(0x14) = CONST 
    0x3d5: v3d5(0x100) = CONST 
    0x3d8: v3d8(0x10000000000000000000000000000000000000000) = EXP v3d5(0x100), v3d3(0x14)
    0x3da: v3da = SLOAD v3d1(0x0)
    0x3dc: v3dc(0xff) = CONST 
    0x3de: v3de(0xff0000000000000000000000000000000000000000) = MUL v3dc(0xff), v3d8(0x10000000000000000000000000000000000000000)
    0x3df: v3df(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v3de(0xff0000000000000000000000000000000000000000)
    0x3e0: v3e0 = AND v3df(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v3da
    0x3e3: v3e3(0x0) = ISZERO v3cf(0x1)
    0x3e4: v3e4(0x1) = ISZERO v3e3(0x0)
    0x3e5: v3e5(0x10000000000000000000000000000000000000000) = MUL v3e4(0x1), v3d8(0x10000000000000000000000000000000000000000)
    0x3e6: v3e6 = OR v3e5(0x10000000000000000000000000000000000000000), v3e0
    0x3e8: SSTORE v3d1(0x0), v3e6
    0x3ea: v3ea(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625) = CONST 
    0x40b: v40b(0x40) = CONST 
    0x40d: v40d = MLOAD v40b(0x40)
    0x40e: v40e(0x40) = CONST 
    0x410: v410 = MLOAD v40e(0x40)
    0x413: v413 = SUB v40d, v410
    0x415: LOG1 v410, v413, v3ea(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625)
    0x416: JUMP v12b(0x132)

    Begin block 0x132
    prev=[0x3ce], succ=[]
    =================================
    0x133: STOP 

}

function owner()() public {
    Begin block 0x134
    prev=[], succ=[0x13b, 0x13f]
    =================================
    0x135: v135 = CALLVALUE 
    0x136: v136 = ISZERO v135
    0x137: v137(0x13f) = CONST 
    0x13a: JUMPI v137(0x13f), v136

    Begin block 0x13b
    prev=[0x134], succ=[]
    =================================
    0x13b: v13b(0x0) = CONST 
    0x13e: REVERT v13b(0x0), v13b(0x0)

    Begin block 0x13f
    prev=[0x134], succ=[0x417]
    =================================
    0x140: v140(0x147) = CONST 
    0x143: v143(0x417) = CONST 
    0x146: JUMP v143(0x417)

    Begin block 0x417
    prev=[0x13f], succ=[0x147]
    =================================
    0x418: v418(0x0) = CONST 
    0x41c: v41c = SLOAD v418(0x0)
    0x41e: v41e(0x100) = CONST 
    0x421: v421(0x1) = EXP v41e(0x100), v418(0x0)
    0x423: v423 = DIV v41c, v421(0x1)
    0x424: v424(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x439: v439 = AND v424(0xffffffffffffffffffffffffffffffffffffffff), v423
    0x43b: JUMP v140(0x147)

    Begin block 0x147
    prev=[0x417], succ=[]
    =================================
    0x148: v148(0x40) = CONST 
    0x14a: v14a = MLOAD v148(0x40)
    0x14d: v14d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162: v162 = AND v14d(0xffffffffffffffffffffffffffffffffffffffff), v439
    0x163: v163(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x178: v178 = AND v163(0xffffffffffffffffffffffffffffffffffffffff), v162
    0x17a: MSTORE v14a, v178
    0x17b: v17b(0x20) = CONST 
    0x17d: v17d = ADD v17b(0x20), v14a
    0x181: v181(0x40) = CONST 
    0x183: v183 = MLOAD v181(0x40)
    0x186: v186 = SUB v17d, v183
    0x188: RETURN v183, v186

}

function buyPresale()() public {
    Begin block 0x189
    prev=[], succ=[0x43c]
    =================================
    0x18a: v18a(0x191) = CONST 
    0x18d: v18d(0x43c) = CONST 
    0x190: JUMP v18d(0x43c)

    Begin block 0x43c
    prev=[0x189], succ=[0x457, 0x45b]
    =================================
    0x43d: v43d(0x0) = CONST 
    0x440: v440(0x0) = CONST 
    0x442: v442(0x14) = CONST 
    0x445: v445 = SLOAD v440(0x0)
    0x447: v447(0x100) = CONST 
    0x44a: v44a(0x10000000000000000000000000000000000000000) = EXP v447(0x100), v442(0x14)
    0x44c: v44c = DIV v445, v44a(0x10000000000000000000000000000000000000000)
    0x44d: v44d(0xff) = CONST 
    0x44f: v44f = AND v44d(0xff), v44c
    0x450: v450 = ISZERO v44f
    0x451: v451 = ISZERO v450
    0x452: v452 = ISZERO v451
    0x453: v453(0x45b) = CONST 
    0x456: JUMPI v453(0x45b), v452

    Begin block 0x457
    prev=[0x43c], succ=[]
    =================================
    0x457: v457(0x0) = CONST 
    0x45a: REVERT v457(0x0), v457(0x0)

    Begin block 0x45b
    prev=[0x43c], succ=[0x4ab, 0x4af]
    =================================
    0x45c: v45c = CALLER 
    0x45f: v45f(0x3) = CONST 
    0x461: v461 = SLOAD v45f(0x3)
    0x462: v462(0x1) = CONST 
    0x465: v465(0x0) = CONST 
    0x468: v468(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x47d: v47d = AND v468(0xffffffffffffffffffffffffffffffffffffffff), v45c
    0x47e: v47e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x493: v493 = AND v47e(0xffffffffffffffffffffffffffffffffffffffff), v47d
    0x495: MSTORE v465(0x0), v493
    0x496: v496(0x20) = CONST 
    0x498: v498(0x20) = ADD v496(0x20), v465(0x0)
    0x49b: MSTORE v498(0x20), v462(0x1)
    0x49c: v49c(0x20) = CONST 
    0x49e: v49e(0x40) = ADD v49c(0x20), v498(0x20)
    0x49f: v49f(0x0) = CONST 
    0x4a1: v4a1 = SHA3 v49f(0x0), v49e(0x40)
    0x4a2: v4a2 = SLOAD v4a1
    0x4a3: v4a3 = ADD v4a2, v462(0x1)
    0x4a4: v4a4 = LT v4a3, v461
    0x4a5: v4a5 = ISZERO v4a4
    0x4a6: v4a6 = ISZERO v4a5
    0x4a7: v4a7(0x4af) = CONST 
    0x4aa: JUMPI v4a7(0x4af), v4a6

    Begin block 0x4ab
    prev=[0x45b], succ=[]
    =================================
    0x4ab: v4ab(0x0) = CONST 
    0x4ae: REVERT v4ab(0x0), v4ab(0x0)

    Begin block 0x4af
    prev=[0x45b], succ=[0x4bc, 0x4c0]
    =================================
    0x4b0: v4b0(0x0) = CONST 
    0x4b2: v4b2(0x4) = CONST 
    0x4b4: v4b4 = SLOAD v4b2(0x4)
    0x4b5: v4b5 = GT v4b4, v4b0(0x0)
    0x4b6: v4b6 = ISZERO v4b5
    0x4b7: v4b7 = ISZERO v4b6
    0x4b8: v4b8(0x4c0) = CONST 
    0x4bb: JUMPI v4b8(0x4c0), v4b7

    Begin block 0x4bc
    prev=[0x4af], succ=[]
    =================================
    0x4bc: v4bc(0x0) = CONST 
    0x4bf: REVERT v4bc(0x0), v4bc(0x0)

    Begin block 0x4c0
    prev=[0x4af], succ=[0x4da, 0x4db]
    =================================
    0x4c1: v4c1(0x2386f26fc10000) = CONST 
    0x4c9: v4c9(0x1f4) = CONST 
    0x4cc: v4cc(0x4) = CONST 
    0x4ce: v4ce = SLOAD v4cc(0x4)
    0x4cf: v4cf(0x2710) = CONST 
    0x4d2: v4d2 = SUB v4cf(0x2710), v4ce
    0x4d4: v4d4(0x0) = ISZERO v4c9(0x1f4)
    0x4d5: v4d5(0x1) = ISZERO v4d4(0x0)
    0x4d6: v4d6(0x4db) = CONST 
    0x4d9: JUMPI v4d6(0x4db), v4d5(0x1)

    Begin block 0x4da
    prev=[0x4c0], succ=[]
    =================================
    0x4da: THROW 

    Begin block 0x4db
    prev=[0x4c0], succ=[0x4f3, 0x4f7]
    =================================
    0x4dc: v4dc = DIV v4d2, v4c9(0x1f4)
    0x4dd: v4dd = MUL v4dc, v4c1(0x2386f26fc10000)
    0x4de: v4de(0x470de4df820000) = CONST 
    0x4e6: v4e6 = ADD v4de(0x470de4df820000), v4dd
    0x4ea: v4ea = CALLVALUE 
    0x4eb: v4eb = LT v4ea, v4e6
    0x4ec: v4ec = ISZERO v4eb
    0x4ed: v4ed = ISZERO v4ec
    0x4ee: v4ee = ISZERO v4ed
    0x4ef: v4ef(0x4f7) = CONST 
    0x4f2: JUMPI v4ef(0x4f7), v4ee

    Begin block 0x4f3
    prev=[0x4db], succ=[]
    =================================
    0x4f3: v4f3(0x0) = CONST 
    0x4f6: REVERT v4f3(0x0), v4f3(0x0)

    Begin block 0x4f7
    prev=[0x4db], succ=[0x191]
    =================================
    0x4f8: v4f8(0x1) = CONST 
    0x4fb: v4fb(0x0) = CONST 
    0x4fe: v4fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x513: v513 = AND v4fe(0xffffffffffffffffffffffffffffffffffffffff), v45c
    0x514: v514(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x529: v529 = AND v514(0xffffffffffffffffffffffffffffffffffffffff), v513
    0x52b: MSTORE v4fb(0x0), v529
    0x52c: v52c(0x20) = CONST 
    0x52e: v52e(0x20) = ADD v52c(0x20), v4fb(0x0)
    0x531: MSTORE v52e(0x20), v4f8(0x1)
    0x532: v532(0x20) = CONST 
    0x534: v534(0x40) = ADD v532(0x20), v52e(0x20)
    0x535: v535(0x0) = CONST 
    0x537: v537 = SHA3 v535(0x0), v534(0x40)
    0x538: v538(0x0) = CONST 
    0x53c: v53c = SLOAD v537
    0x53d: v53d = ADD v53c, v4f8(0x1)
    0x543: SSTORE v537, v53d
    0x545: v545(0x1) = CONST 
    0x547: v547(0x4) = CONST 
    0x549: v549(0x0) = CONST 
    0x54d: v54d = SLOAD v547(0x4)
    0x54e: v54e = SUB v54d, v545(0x1)
    0x554: SSTORE v547(0x4), v54e
    0x556: v556(0xe38411cdb6017f0351a453cd292519eef37a87ca1e533405c484d840964a8989) = CONST 
    0x578: v578(0x40) = CONST 
    0x57a: v57a = MLOAD v578(0x40)
    0x57d: v57d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x592: v592 = AND v57d(0xffffffffffffffffffffffffffffffffffffffff), v45c
    0x593: v593(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a8: v5a8 = AND v593(0xffffffffffffffffffffffffffffffffffffffff), v592
    0x5aa: MSTORE v57a, v5a8
    0x5ab: v5ab(0x20) = CONST 
    0x5ad: v5ad = ADD v5ab(0x20), v57a
    0x5b1: v5b1(0x40) = CONST 
    0x5b3: v5b3 = MLOAD v5b1(0x40)
    0x5b6: v5b6 = SUB v5ad, v5b3
    0x5b8: LOG1 v5b3, v5b6, v556(0xe38411cdb6017f0351a453cd292519eef37a87ca1e533405c484d840964a8989)
    0x5bb: JUMP v18a(0x191)

    Begin block 0x191
    prev=[0x4f7], succ=[]
    =================================
    0x192: STOP 

}

function accountToBoughtNum(address)() public {
    Begin block 0x193
    prev=[], succ=[0x19a, 0x19e]
    =================================
    0x194: v194 = CALLVALUE 
    0x195: v195 = ISZERO v194
    0x196: v196(0x19e) = CONST 
    0x199: JUMPI v196(0x19e), v195

    Begin block 0x19a
    prev=[0x193], succ=[]
    =================================
    0x19a: v19a(0x0) = CONST 
    0x19d: REVERT v19a(0x0), v19a(0x0)

    Begin block 0x19e
    prev=[0x193], succ=[0x5bc]
    =================================
    0x19f: v19f(0x1ca) = CONST 
    0x1a2: v1a2(0x4) = CONST 
    0x1a6: v1a6 = CALLDATALOAD v1a2(0x4)
    0x1a7: v1a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bc: v1bc = AND v1a7(0xffffffffffffffffffffffffffffffffffffffff), v1a6
    0x1be: v1be(0x20) = CONST 
    0x1c0: v1c0(0x24) = ADD v1be(0x20), v1a2(0x4)
    0x1c6: v1c6(0x5bc) = CONST 
    0x1c9: JUMP v1c6(0x5bc)

    Begin block 0x5bc
    prev=[0x19e], succ=[0x1ca]
    =================================
    0x5bd: v5bd(0x1) = CONST 
    0x5bf: v5bf(0x20) = CONST 
    0x5c1: MSTORE v5bf(0x20), v5bd(0x1)
    0x5c3: v5c3(0x0) = CONST 
    0x5c5: MSTORE v5c3(0x0), v1bc
    0x5c6: v5c6(0x40) = CONST 
    0x5c8: v5c8(0x0) = CONST 
    0x5ca: v5ca = SHA3 v5c8(0x0), v5c6(0x40)
    0x5cb: v5cb(0x0) = CONST 
    0x5d1: v5d1 = SLOAD v5ca
    0x5d3: JUMP v19f(0x1ca)

    Begin block 0x1ca
    prev=[0x5bc], succ=[]
    =================================
    0x1cb: v1cb(0x40) = CONST 
    0x1cd: v1cd = MLOAD v1cb(0x40)
    0x1d1: MSTORE v1cd, v5d1
    0x1d2: v1d2(0x20) = CONST 
    0x1d4: v1d4 = ADD v1d2(0x20), v1cd
    0x1d8: v1d8(0x40) = CONST 
    0x1da: v1da = MLOAD v1d8(0x40)
    0x1dd: v1dd = SUB v1d4, v1da
    0x1df: RETURN v1da, v1dd

}

function totalSupplyForPresale()() public {
    Begin block 0x1e0
    prev=[], succ=[0x1e7, 0x1eb]
    =================================
    0x1e1: v1e1 = CALLVALUE 
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3(0x1eb) = CONST 
    0x1e6: JUMPI v1e3(0x1eb), v1e2

    Begin block 0x1e7
    prev=[0x1e0], succ=[]
    =================================
    0x1e7: v1e7(0x0) = CONST 
    0x1ea: REVERT v1e7(0x0), v1e7(0x0)

    Begin block 0x1eb
    prev=[0x1e0], succ=[0x5d4]
    =================================
    0x1ec: v1ec(0x1f3) = CONST 
    0x1ef: v1ef(0x5d4) = CONST 
    0x1f2: JUMP v1ef(0x5d4)

    Begin block 0x5d4
    prev=[0x1eb], succ=[0x1f3]
    =================================
    0x5d5: v5d5(0x2) = CONST 
    0x5d7: v5d7 = SLOAD v5d5(0x2)
    0x5d9: JUMP v1ec(0x1f3)

    Begin block 0x1f3
    prev=[0x5d4], succ=[]
    =================================
    0x1f4: v1f4(0x40) = CONST 
    0x1f6: v1f6 = MLOAD v1f4(0x40)
    0x1fa: MSTORE v1f6, v5d7
    0x1fb: v1fb(0x20) = CONST 
    0x1fd: v1fd = ADD v1fb(0x20), v1f6
    0x201: v201(0x40) = CONST 
    0x203: v203 = MLOAD v201(0x40)
    0x206: v206 = SUB v1fd, v203
    0x208: RETURN v203, v206

}

function accountBuyLimit()() public {
    Begin block 0x209
    prev=[], succ=[0x210, 0x214]
    =================================
    0x20a: v20a = CALLVALUE 
    0x20b: v20b = ISZERO v20a
    0x20c: v20c(0x214) = CONST 
    0x20f: JUMPI v20c(0x214), v20b

    Begin block 0x210
    prev=[0x209], succ=[]
    =================================
    0x210: v210(0x0) = CONST 
    0x213: REVERT v210(0x0), v210(0x0)

    Begin block 0x214
    prev=[0x209], succ=[0x5da]
    =================================
    0x215: v215(0x21c) = CONST 
    0x218: v218(0x5da) = CONST 
    0x21b: JUMP v218(0x5da)

    Begin block 0x5da
    prev=[0x214], succ=[0x21c]
    =================================
    0x5db: v5db(0x3) = CONST 
    0x5dd: v5dd = SLOAD v5db(0x3)
    0x5df: JUMP v215(0x21c)

    Begin block 0x21c
    prev=[0x5da], succ=[]
    =================================
    0x21d: v21d(0x40) = CONST 
    0x21f: v21f = MLOAD v21d(0x40)
    0x223: MSTORE v21f, v5dd
    0x224: v224(0x20) = CONST 
    0x226: v226 = ADD v224(0x20), v21f
    0x22a: v22a(0x40) = CONST 
    0x22c: v22c = MLOAD v22a(0x40)
    0x22f: v22f = SUB v226, v22c
    0x231: RETURN v22c, v22f

}

function withdrawETH()() public {
    Begin block 0x232
    prev=[], succ=[0x239, 0x23d]
    =================================
    0x233: v233 = CALLVALUE 
    0x234: v234 = ISZERO v233
    0x235: v235(0x23d) = CONST 
    0x238: JUMPI v235(0x23d), v234

    Begin block 0x239
    prev=[0x232], succ=[]
    =================================
    0x239: v239(0x0) = CONST 
    0x23c: REVERT v239(0x0), v239(0x0)

    Begin block 0x23d
    prev=[0x232], succ=[0x245]
    =================================
    0x23e: v23e(0x245) = CONST 
    0x241: v241(0x5e0) = CONST 
    0x244: CALLPRIVATE v241(0x5e0), v23e(0x245)

    Begin block 0x245
    prev=[0x23d], succ=[]
    =================================
    0x246: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x247
    prev=[], succ=[0x24e, 0x252]
    =================================
    0x248: v248 = CALLVALUE 
    0x249: v249 = ISZERO v248
    0x24a: v24a(0x252) = CONST 
    0x24d: JUMPI v24a(0x252), v249

    Begin block 0x24e
    prev=[0x247], succ=[]
    =================================
    0x24e: v24e(0x0) = CONST 
    0x251: REVERT v24e(0x0), v24e(0x0)

    Begin block 0x252
    prev=[0x247], succ=[0x6b5]
    =================================
    0x253: v253(0x27e) = CONST 
    0x256: v256(0x4) = CONST 
    0x25a: v25a = CALLDATALOAD v256(0x4)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x270: v270 = AND v25b(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x272: v272(0x20) = CONST 
    0x274: v274(0x24) = ADD v272(0x20), v256(0x4)
    0x27a: v27a(0x6b5) = CONST 
    0x27d: JUMP v27a(0x6b5)

    Begin block 0x6b5
    prev=[0x252], succ=[0x70c, 0x710]
    =================================
    0x6b6: v6b6(0x0) = CONST 
    0x6ba: v6ba = SLOAD v6b6(0x0)
    0x6bc: v6bc(0x100) = CONST 
    0x6bf: v6bf(0x1) = EXP v6bc(0x100), v6b6(0x0)
    0x6c1: v6c1 = DIV v6ba, v6bf(0x1)
    0x6c2: v6c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d7: v6d7 = AND v6c2(0xffffffffffffffffffffffffffffffffffffffff), v6c1
    0x6d8: v6d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ed: v6ed = AND v6d8(0xffffffffffffffffffffffffffffffffffffffff), v6d7
    0x6ee: v6ee = CALLER 
    0x6ef: v6ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x704: v704 = AND v6ef(0xffffffffffffffffffffffffffffffffffffffff), v6ee
    0x705: v705 = EQ v704, v6ed
    0x706: v706 = ISZERO v705
    0x707: v707 = ISZERO v706
    0x708: v708(0x710) = CONST 
    0x70b: JUMPI v708(0x710), v707

    Begin block 0x70c
    prev=[0x6b5], succ=[]
    =================================
    0x70c: v70c(0x0) = CONST 
    0x70f: REVERT v70c(0x0), v70c(0x0)

    Begin block 0x710
    prev=[0x6b5], succ=[0x748, 0x74c]
    =================================
    0x711: v711(0x0) = CONST 
    0x713: v713(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x728: v728(0x0) = AND v713(0xffffffffffffffffffffffffffffffffffffffff), v711(0x0)
    0x72a: v72a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x73f: v73f = AND v72a(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x740: v740 = EQ v73f, v728(0x0)
    0x741: v741 = ISZERO v740
    0x742: v742 = ISZERO v741
    0x743: v743 = ISZERO v742
    0x744: v744(0x74c) = CONST 
    0x747: JUMPI v744(0x74c), v743

    Begin block 0x748
    prev=[0x710], succ=[]
    =================================
    0x748: v748(0x0) = CONST 
    0x74b: REVERT v748(0x0), v748(0x0)

    Begin block 0x74c
    prev=[0x710], succ=[0x27e]
    =================================
    0x74e: v74e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x763: v763 = AND v74e(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x764: v764(0x0) = CONST 
    0x768: v768 = SLOAD v764(0x0)
    0x76a: v76a(0x100) = CONST 
    0x76d: v76d(0x1) = EXP v76a(0x100), v764(0x0)
    0x76f: v76f = DIV v768, v76d(0x1)
    0x770: v770(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x785: v785 = AND v770(0xffffffffffffffffffffffffffffffffffffffff), v76f
    0x786: v786(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79b: v79b = AND v786(0xffffffffffffffffffffffffffffffffffffffff), v785
    0x79c: v79c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x7bd: v7bd(0x40) = CONST 
    0x7bf: v7bf = MLOAD v7bd(0x40)
    0x7c0: v7c0(0x40) = CONST 
    0x7c2: v7c2 = MLOAD v7c0(0x40)
    0x7c5: v7c5 = SUB v7bf, v7c2
    0x7c7: LOG3 v7c2, v7c5, v79c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v79b, v763
    0x7c9: v7c9(0x0) = CONST 
    0x7cc: v7cc(0x100) = CONST 
    0x7cf: v7cf(0x1) = EXP v7cc(0x100), v7c9(0x0)
    0x7d1: v7d1 = SLOAD v7c9(0x0)
    0x7d3: v7d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e8: v7e8(0xffffffffffffffffffffffffffffffffffffffff) = MUL v7d3(0xffffffffffffffffffffffffffffffffffffffff), v7cf(0x1)
    0x7e9: v7e9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ea: v7ea = AND v7e9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7d1
    0x7ed: v7ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x802: v802 = AND v7ed(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x803: v803 = MUL v802, v7cf(0x1)
    0x804: v804 = OR v803, v7ea
    0x806: SSTORE v7c9(0x0), v804
    0x809: JUMP v253(0x27e)

    Begin block 0x27e
    prev=[0x74c], succ=[]
    =================================
    0x27f: STOP 

}

function 0x5e0(v5e0arg0) private {
    Begin block 0x5e0
    prev=[], succ=[0x637, 0x63b]
    =================================
    0x5e1: v5e1(0x0) = CONST 
    0x5e5: v5e5 = SLOAD v5e1(0x0)
    0x5e7: v5e7(0x100) = CONST 
    0x5ea: v5ea(0x1) = EXP v5e7(0x100), v5e1(0x0)
    0x5ec: v5ec = DIV v5e5, v5ea(0x1)
    0x5ed: v5ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x602: v602 = AND v5ed(0xffffffffffffffffffffffffffffffffffffffff), v5ec
    0x603: v603(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x618: v618 = AND v603(0xffffffffffffffffffffffffffffffffffffffff), v602
    0x619: v619 = CALLER 
    0x61a: v61a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62f: v62f = AND v61a(0xffffffffffffffffffffffffffffffffffffffff), v619
    0x630: v630 = EQ v62f, v618
    0x631: v631 = ISZERO v630
    0x632: v632 = ISZERO v631
    0x633: v633(0x63b) = CONST 
    0x636: JUMPI v633(0x63b), v632

    Begin block 0x637
    prev=[0x5e0], succ=[]
    =================================
    0x637: v637(0x0) = CONST 
    0x63a: REVERT v637(0x0), v637(0x0)

    Begin block 0x63b
    prev=[0x5e0], succ=[0x6af, 0x6b3]
    =================================
    0x63c: v63c(0x0) = CONST 
    0x640: v640 = SLOAD v63c(0x0)
    0x642: v642(0x100) = CONST 
    0x645: v645(0x1) = EXP v642(0x100), v63c(0x0)
    0x647: v647 = DIV v640, v645(0x1)
    0x648: v648(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x65d: v65d = AND v648(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x65e: v65e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x673: v673 = AND v65e(0xffffffffffffffffffffffffffffffffffffffff), v65d
    0x674: v674(0x8fc) = CONST 
    0x677: v677 = ADDRESS 
    0x678: v678(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68d: v68d = AND v678(0xffffffffffffffffffffffffffffffffffffffff), v677
    0x68e: v68e = BALANCE v68d
    0x691: v691 = ISZERO v68e
    0x692: v692 = MUL v691, v674(0x8fc)
    0x694: v694(0x40) = CONST 
    0x696: v696 = MLOAD v694(0x40)
    0x697: v697(0x0) = CONST 
    0x699: v699(0x40) = CONST 
    0x69b: v69b = MLOAD v699(0x40)
    0x69e: v69e = SUB v696, v69b
    0x6a3: v6a3 = CALL v692, v673, v68e, v69b, v69e, v69b, v697(0x0)
    0x6a9: v6a9 = ISZERO v6a3
    0x6aa: v6aa = ISZERO v6a9
    0x6ab: v6ab(0x6b3) = CONST 
    0x6ae: JUMPI v6ab(0x6b3), v6aa

    Begin block 0x6af
    prev=[0x63b], succ=[]
    =================================
    0x6af: v6af(0x0) = CONST 
    0x6b2: REVERT v6af(0x0), v6af(0x0)

    Begin block 0x6b3
    prev=[0x63b], succ=[]
    =================================
    0x6b4: RETURNPRIVATE v5e0arg0

}

function fallback()() public {
    Begin block 0xaf
    prev=[], succ=[]
    =================================
    0xb0: vb0(0x0) = CONST 
    0xb3: REVERT vb0(0x0), vb0(0x0)

}

function remainPackage()() public {
    Begin block 0xb4
    prev=[], succ=[0xbb, 0xbf]
    =================================
    0xb5: vb5 = CALLVALUE 
    0xb6: vb6 = ISZERO vb5
    0xb7: vb7(0xbf) = CONST 
    0xba: JUMPI vb7(0xbf), vb6

    Begin block 0xbb
    prev=[0xb4], succ=[]
    =================================
    0xbb: vbb(0x0) = CONST 
    0xbe: REVERT vbb(0x0), vbb(0x0)

    Begin block 0xbf
    prev=[0xb4], succ=[0x280]
    =================================
    0xc0: vc0(0xc7) = CONST 
    0xc3: vc3(0x280) = CONST 
    0xc6: JUMP vc3(0x280)

    Begin block 0x280
    prev=[0xbf], succ=[0xc7]
    =================================
    0x281: v281(0x4) = CONST 
    0x283: v283 = SLOAD v281(0x4)
    0x285: JUMP vc0(0xc7)

    Begin block 0xc7
    prev=[0x280], succ=[]
    =================================
    0xc8: vc8(0x40) = CONST 
    0xca: vca = MLOAD vc8(0x40)
    0xce: MSTORE vca, v283
    0xcf: vcf(0x20) = CONST 
    0xd1: vd1 = ADD vcf(0x20), vca
    0xd5: vd5(0x40) = CONST 
    0xd7: vd7 = MLOAD vd5(0x40)
    0xda: vda = SUB vd1, vd7
    0xdc: RETURN vd7, vda

}

function unpause()() public {
    Begin block 0xdd
    prev=[], succ=[0xe4, 0xe8]
    =================================
    0xde: vde = CALLVALUE 
    0xdf: vdf = ISZERO vde
    0xe0: ve0(0xe8) = CONST 
    0xe3: JUMPI ve0(0xe8), vdf

    Begin block 0xe4
    prev=[0xdd], succ=[]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe7: REVERT ve4(0x0), ve4(0x0)

    Begin block 0xe8
    prev=[0xdd], succ=[0x286]
    =================================
    0xe9: ve9(0xf0) = CONST 
    0xec: vec(0x286) = CONST 
    0xef: JUMP vec(0x286)

    Begin block 0x286
    prev=[0xe8], succ=[0x2dd, 0x2e1]
    =================================
    0x287: v287(0x0) = CONST 
    0x28b: v28b = SLOAD v287(0x0)
    0x28d: v28d(0x100) = CONST 
    0x290: v290(0x1) = EXP v28d(0x100), v287(0x0)
    0x292: v292 = DIV v28b, v290(0x1)
    0x293: v293(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a8: v2a8 = AND v293(0xffffffffffffffffffffffffffffffffffffffff), v292
    0x2a9: v2a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2be: v2be = AND v2a9(0xffffffffffffffffffffffffffffffffffffffff), v2a8
    0x2bf: v2bf = CALLER 
    0x2c0: v2c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d5: v2d5 = AND v2c0(0xffffffffffffffffffffffffffffffffffffffff), v2bf
    0x2d6: v2d6 = EQ v2d5, v2be
    0x2d7: v2d7 = ISZERO v2d6
    0x2d8: v2d8 = ISZERO v2d7
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x286], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x286], succ=[0x2f8, 0x2fc]
    =================================
    0x2e2: v2e2(0x0) = CONST 
    0x2e4: v2e4(0x14) = CONST 
    0x2e7: v2e7 = SLOAD v2e2(0x0)
    0x2e9: v2e9(0x100) = CONST 
    0x2ec: v2ec(0x10000000000000000000000000000000000000000) = EXP v2e9(0x100), v2e4(0x14)
    0x2ee: v2ee = DIV v2e7, v2ec(0x10000000000000000000000000000000000000000)
    0x2ef: v2ef(0xff) = CONST 
    0x2f1: v2f1 = AND v2ef(0xff), v2ee
    0x2f2: v2f2 = ISZERO v2f1
    0x2f3: v2f3 = ISZERO v2f2
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2e1], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2e1], succ=[0xf0]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: v300(0x14) = CONST 
    0x302: v302(0x100) = CONST 
    0x305: v305(0x10000000000000000000000000000000000000000) = EXP v302(0x100), v300(0x14)
    0x307: v307 = SLOAD v2fd(0x0)
    0x309: v309(0xff) = CONST 
    0x30b: v30b(0xff0000000000000000000000000000000000000000) = MUL v309(0xff), v305(0x10000000000000000000000000000000000000000)
    0x30c: v30c(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v30b(0xff0000000000000000000000000000000000000000)
    0x30d: v30d = AND v30c(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v307
    0x310: v310(0x1) = ISZERO v2fd(0x0)
    0x311: v311(0x0) = ISZERO v310(0x1)
    0x312: v312(0x0) = MUL v311(0x0), v305(0x10000000000000000000000000000000000000000)
    0x313: v313 = OR v312(0x0), v30d
    0x315: SSTORE v2fd(0x0), v313
    0x317: v317(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33) = CONST 
    0x338: v338(0x40) = CONST 
    0x33a: v33a = MLOAD v338(0x40)
    0x33b: v33b(0x40) = CONST 
    0x33d: v33d = MLOAD v33b(0x40)
    0x340: v340 = SUB v33a, v33d
    0x342: LOG1 v33d, v340, v317(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33)
    0x343: JUMP ve9(0xf0)

    Begin block 0xf0
    prev=[0x2fc], succ=[]
    =================================
    0xf1: STOP 

}

function paused()() public {
    Begin block 0xf2
    prev=[], succ=[0xf9, 0xfd]
    =================================
    0xf3: vf3 = CALLVALUE 
    0xf4: vf4 = ISZERO vf3
    0xf5: vf5(0xfd) = CONST 
    0xf8: JUMPI vf5(0xfd), vf4

    Begin block 0xf9
    prev=[0xf2], succ=[]
    =================================
    0xf9: vf9(0x0) = CONST 
    0xfc: REVERT vf9(0x0), vf9(0x0)

    Begin block 0xfd
    prev=[0xf2], succ=[0x344]
    =================================
    0xfe: vfe(0x105) = CONST 
    0x101: v101(0x344) = CONST 
    0x104: JUMP v101(0x344)

    Begin block 0x344
    prev=[0xfd], succ=[0x105]
    =================================
    0x345: v345(0x0) = CONST 
    0x347: v347(0x14) = CONST 
    0x34a: v34a = SLOAD v345(0x0)
    0x34c: v34c(0x100) = CONST 
    0x34f: v34f(0x10000000000000000000000000000000000000000) = EXP v34c(0x100), v347(0x14)
    0x351: v351 = DIV v34a, v34f(0x10000000000000000000000000000000000000000)
    0x352: v352(0xff) = CONST 
    0x354: v354 = AND v352(0xff), v351
    0x356: JUMP vfe(0x105)

    Begin block 0x105
    prev=[0x344], succ=[]
    =================================
    0x106: v106(0x40) = CONST 
    0x108: v108 = MLOAD v106(0x40)
    0x10b: v10b = ISZERO v354
    0x10c: v10c = ISZERO v10b
    0x10d: v10d = ISZERO v10c
    0x10e: v10e = ISZERO v10d
    0x110: MSTORE v108, v10e
    0x111: v111(0x20) = CONST 
    0x113: v113 = ADD v111(0x20), v108
    0x117: v117(0x40) = CONST 
    0x119: v119 = MLOAD v117(0x40)
    0x11c: v11c = SUB v113, v119
    0x11e: RETURN v119, v11c

}

