// ---- Gigahorse recovered facts ----
// Contract: b05_contract_022
// Public functions (22):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   blacklist(address)  [0xf9f92be4]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   distributionFinished()  [0xc108d542]
//   fallback()  [0x00000000]
//   fallback()  [0xaa6ca808]
//   finishDistribution()  [0x9b1cbccc]
//   getTokenBalance(address,address)  [0xc489744b]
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
// Storage (11 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xb_0_0]
// Access-guarded functions (6):
//   burn(uint256) guarded by 0x2
//   burn(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by 0x4
//   finishDistribution() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x3
//   withdrawForeignTokens(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3606a]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2846a: v2846a(0x3606a) = CONST 
    0x2848a: JUMPI v2846a(0x3606a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x36a6a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x28e6a: v28e6a(0x36a6a) = CONST 
    0x28e8a: JUMPI v28e6a(0x36a6a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x3746a]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x2986a: v2986a(0x3746a) = CONST 
    0x2988a: JUMPI v2986a(0x3746a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x37e6a]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x2a26a: v2a26a(0x37e6a) = CONST 
    0x2a28a: JUMPI v2a26a(0x37e6a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x3886a]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x2ac6a: v2ac6a(0x3886a) = CONST 
    0x2ac8a: JUMPI v2ac6a(0x3886a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x3926a]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x2b66a: v2b66a(0x3926a) = CONST 
    0x2b68a: JUMPI v2b66a(0x3926a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x39c6a]
    =================================
    0x6d: v6d(0x3ccfd60b) = CONST 
    0x72: v72 = EQ v6d(0x3ccfd60b), v34
    0x2c06a: v2c06a(0x39c6a) = CONST 
    0x2c08a: JUMPI v2c06a(0x39c6a), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x3a66a]
    =================================
    0x78: v78(0x3fa4f245) = CONST 
    0x7d: v7d = EQ v78(0x3fa4f245), v34
    0x2ca6a: v2ca6a(0x3a66a) = CONST 
    0x2ca8a: JUMPI v2ca6a(0x3a66a), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x3b06a]
    =================================
    0x83: v83(0x42966c68) = CONST 
    0x88: v88 = EQ v83(0x42966c68), v34
    0x2d46a: v2d46a(0x3b06a) = CONST 
    0x2d48a: JUMPI v2d46a(0x3b06a), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x3ba6a]
    =================================
    0x8e: v8e(0x70a08231) = CONST 
    0x93: v93 = EQ v8e(0x70a08231), v34
    0x2de6a: v2de6a(0x3ba6a) = CONST 
    0x2de8a: JUMPI v2de6a(0x3ba6a), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x3c46a]
    =================================
    0x99: v99(0x95d89b41) = CONST 
    0x9e: v9e = EQ v99(0x95d89b41), v34
    0x2e86a: v2e86a(0x3c46a) = CONST 
    0x2e88a: JUMPI v2e86a(0x3c46a), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x3ce6a]
    =================================
    0xa4: va4(0x9b1cbccc) = CONST 
    0xa9: va9 = EQ va4(0x9b1cbccc), v34
    0x2f26a: v2f26a(0x3ce6a) = CONST 
    0x2f28a: JUMPI v2f26a(0x3ce6a), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x3d86a]
    =================================
    0xaf: vaf(0xa9059cbb) = CONST 
    0xb4: vb4 = EQ vaf(0xa9059cbb), v34
    0x2fc6a: v2fc6a(0x3d86a) = CONST 
    0x2fc8a: JUMPI v2fc6a(0x3d86a), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x3606a]
    =================================
    0xba: vba(0xaa6ca808) = CONST 
    0xbf: vbf = EQ vba(0xaa6ca808), v34
    0x3066a: v3066a(0x3606a) = CONST 
    0x3068a: JUMPI v3066a(0x3606a), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x3e26a]
    =================================
    0xc5: vc5(0xc108d542) = CONST 
    0xca: vca = EQ vc5(0xc108d542), v34
    0x3106a: v3106a(0x3e26a) = CONST 
    0x3108a: JUMPI v3106a(0x3e26a), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x3ec6a]
    =================================
    0xd0: vd0(0xc489744b) = CONST 
    0xd5: vd5 = EQ vd0(0xc489744b), v34
    0x31a6a: v31a6a(0x3ec6a) = CONST 
    0x31a8a: JUMPI v31a6a(0x3ec6a), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3f66a]
    =================================
    0xdb: vdb(0xd8a54360) = CONST 
    0xe0: ve0 = EQ vdb(0xd8a54360), v34
    0x3246a: v3246a(0x3f66a) = CONST 
    0x3248a: JUMPI v3246a(0x3f66a), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x4006a]
    =================================
    0xe6: ve6(0xdd62ed3e) = CONST 
    0xeb: veb = EQ ve6(0xdd62ed3e), v34
    0x32e6a: v32e6a(0x4006a) = CONST 
    0x32e8a: JUMPI v32e6a(0x4006a), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x40a6a]
    =================================
    0xf1: vf1(0xe58fc54c) = CONST 
    0xf6: vf6 = EQ vf1(0xe58fc54c), v34
    0x3386a: v3386a(0x40a6a) = CONST 
    0x3388a: JUMPI v3386a(0x40a6a), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x4146a]
    =================================
    0xfc: vfc(0xefca2eed) = CONST 
    0x101: v101 = EQ vfc(0xefca2eed), v34
    0x3426a: v3426a(0x4146a) = CONST 
    0x3428a: JUMPI v3426a(0x4146a), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x41e6a]
    =================================
    0x107: v107(0xf2fde38b) = CONST 
    0x10c: v10c = EQ v107(0xf2fde38b), v34
    0x34c6a: v34c6a(0x41e6a) = CONST 
    0x34c8a: JUMPI v34c6a(0x41e6a), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x3606a, 0x4286a]
    =================================
    0x112: v112(0xf9f92be4) = CONST 
    0x117: v117 = EQ v112(0xf9f92be4), v34
    0x3566a: v3566a(0x4286a) = CONST 
    0x3568a: JUMPI v3566a(0x4286a), v117

    Begin block 0x3606a
    prev=[0x0, 0xb9, 0x111], succ=[]
    =================================
    0x3608a: v3608a(0x11c) = CONST 
    0x360aa: CALLPRIVATE v3608a(0x11c)

    Begin block 0x4286a
    prev=[0x111], succ=[]
    =================================
    0x4288a: v4288a(0x3ce) = CONST 
    0x428aa: CALLPRIVATE v4288a(0x3ce)

    Begin block 0x41e6a
    prev=[0x106], succ=[]
    =================================
    0x41e8a: v41e8a(0x3ad) = CONST 
    0x41eaa: CALLPRIVATE v41e8a(0x3ad)

    Begin block 0x4146a
    prev=[0xfb], succ=[]
    =================================
    0x4148a: v4148a(0x398) = CONST 
    0x414aa: CALLPRIVATE v4148a(0x398)

    Begin block 0x40a6a
    prev=[0xf0], succ=[]
    =================================
    0x40a8a: v40a8a(0x377) = CONST 
    0x40aaa: CALLPRIVATE v40a8a(0x377)

    Begin block 0x4006a
    prev=[0xe5], succ=[]
    =================================
    0x4008a: v4008a(0x350) = CONST 
    0x400aa: CALLPRIVATE v4008a(0x350)

    Begin block 0x3f66a
    prev=[0xda], succ=[]
    =================================
    0x3f68a: v3f68a(0x33b) = CONST 
    0x3f6aa: CALLPRIVATE v3f68a(0x33b)

    Begin block 0x3ec6a
    prev=[0xcf], succ=[]
    =================================
    0x3ec8a: v3ec8a(0x314) = CONST 
    0x3ecaa: CALLPRIVATE v3ec8a(0x314)

    Begin block 0x3e26a
    prev=[0xc4], succ=[]
    =================================
    0x3e28a: v3e28a(0x2ff) = CONST 
    0x3e2aa: CALLPRIVATE v3e28a(0x2ff)

    Begin block 0x3d86a
    prev=[0xae], succ=[]
    =================================
    0x3d88a: v3d88a(0x2db) = CONST 
    0x3d8aa: CALLPRIVATE v3d88a(0x2db)

    Begin block 0x3ce6a
    prev=[0xa3], succ=[]
    =================================
    0x3ce8a: v3ce8a(0x2c6) = CONST 
    0x3ceaa: CALLPRIVATE v3ce8a(0x2c6)

    Begin block 0x3c46a
    prev=[0x98], succ=[]
    =================================
    0x3c48a: v3c48a(0x2b1) = CONST 
    0x3c4aa: CALLPRIVATE v3c48a(0x2b1)

    Begin block 0x3ba6a
    prev=[0x8d], succ=[]
    =================================
    0x3ba8a: v3ba8a(0x290) = CONST 
    0x3baaa: CALLPRIVATE v3ba8a(0x290)

    Begin block 0x3b06a
    prev=[0x82], succ=[]
    =================================
    0x3b08a: v3b08a(0x278) = CONST 
    0x3b0aa: CALLPRIVATE v3b08a(0x278)

    Begin block 0x3a66a
    prev=[0x77], succ=[]
    =================================
    0x3a68a: v3a68a(0x263) = CONST 
    0x3a6aa: CALLPRIVATE v3a68a(0x263)

    Begin block 0x39c6a
    prev=[0x6c], succ=[]
    =================================
    0x39c8a: v39c8a(0x24e) = CONST 
    0x39caa: CALLPRIVATE v39c8a(0x24e)

    Begin block 0x3926a
    prev=[0x61], succ=[]
    =================================
    0x3928a: v3928a(0x239) = CONST 
    0x392aa: CALLPRIVATE v3928a(0x239)

    Begin block 0x3886a
    prev=[0x56], succ=[]
    =================================
    0x3888a: v3888a(0x20f) = CONST 
    0x388aa: CALLPRIVATE v3888a(0x20f)

    Begin block 0x37e6a
    prev=[0x4b], succ=[]
    =================================
    0x37e8a: v37e8a(0x1e8) = CONST 
    0x37eaa: CALLPRIVATE v37e8a(0x1e8)

    Begin block 0x3746a
    prev=[0x40], succ=[]
    =================================
    0x3748a: v3748a(0x1b0) = CONST 
    0x374aa: CALLPRIVATE v3748a(0x1b0)

    Begin block 0x36a6a
    prev=[0xd], succ=[]
    =================================
    0x36a8a: v36a8a(0x126) = CONST 
    0x36aaa: CALLPRIVATE v36a8a(0x126)

}

function getTokens()() public {
    Begin block 0x11c
    prev=[], succ=[0x3ef]
    =================================
    0x11d: v11d(0x103b4) = CONST 
    0x120: v120(0x3ef) = CONST 
    0x123: JUMP v120(0x3ef)

    Begin block 0x3ef
    prev=[0x11c], succ=[0x400, 0x404]
    =================================
    0x3f0: v3f0(0xb) = CONST 
    0x3f2: v3f2 = SLOAD v3f0(0xb)
    0x3f3: v3f3(0x0) = CONST 
    0x3f8: v3f8(0xff) = CONST 
    0x3fa: v3fa = AND v3f8(0xff), v3f2
    0x3fb: v3fb = ISZERO v3fa
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3ef], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3ef], succ=[0x41d, 0x421]
    =================================
    0x405: v405 = CALLER 
    0x406: v406(0x0) = CONST 
    0x40a: MSTORE v406(0x0), v405
    0x40b: v40b(0x4) = CONST 
    0x40d: v40d(0x20) = CONST 
    0x40f: MSTORE v40d(0x20), v40b(0x4)
    0x410: v410(0x40) = CONST 
    0x413: v413 = SHA3 v406(0x0), v410(0x40)
    0x414: v414 = SLOAD v413
    0x415: v415(0xff) = CONST 
    0x417: v417 = AND v415(0xff), v414
    0x418: v418 = ISZERO v417
    0x419: v419(0x421) = CONST 
    0x41c: JUMPI v419(0x421), v418

    Begin block 0x41d
    prev=[0x404], succ=[]
    =================================
    0x41d: v41d(0x0) = CONST 
    0x420: REVERT v41d(0x0), v41d(0x0)

    Begin block 0x421
    prev=[0x404], succ=[0x42e, 0x434]
    =================================
    0x422: v422(0x9) = CONST 
    0x424: v424 = SLOAD v422(0x9)
    0x425: v425(0xa) = CONST 
    0x427: v427 = SLOAD v425(0xa)
    0x428: v428 = GT v427, v424
    0x429: v429 = ISZERO v428
    0x42a: v42a(0x434) = CONST 
    0x42d: JUMPI v42a(0x434), v429

    Begin block 0x42e
    prev=[0x421], succ=[0x434]
    =================================
    0x42e: v42e(0x9) = CONST 
    0x430: v430 = SLOAD v42e(0x9)
    0x431: v431(0xa) = CONST 
    0x433: SSTORE v431(0xa), v430
    0x31aa: v31aa(0x434) = CONST 
    0x31ca: JUMP v31aa(0x434)

    Begin block 0x434
    prev=[0x421, 0x42e], succ=[0x441, 0x445]
    =================================
    0x435: v435(0x9) = CONST 
    0x437: v437 = SLOAD v435(0x9)
    0x438: v438(0xa) = CONST 
    0x43a: v43a = SLOAD v438(0xa)
    0x43b: v43b = GT v43a, v437
    0x43c: v43c = ISZERO v43b
    0x43d: v43d(0x445) = CONST 
    0x440: JUMPI v43d(0x445), v43c

    Begin block 0x441
    prev=[0x434], succ=[]
    =================================
    0x441: v441(0x0) = CONST 
    0x444: REVERT v441(0x0), v441(0x0)

    Begin block 0x445
    prev=[0x434], succ=[0x456]
    =================================
    0x448: v448(0xa) = CONST 
    0x44a: v44a = SLOAD v448(0xa)
    0x44b: v44b = CALLER 
    0x44d: v44d(0x456) = CONST 
    0x452: v452(0xd4d) = CONST 
    0x455: v455_0 = CALLPRIVATE v452(0xd4d), v44a, v44b, v44d(0x456)

    Begin block 0x456
    prev=[0x445], succ=[0x461, 0x484]
    =================================
    0x458: v458(0x0) = CONST 
    0x45b: v45b = GT v44a, v458(0x0)
    0x45c: v45c = ISZERO v45b
    0x45d: v45d(0x484) = CONST 
    0x460: JUMPI v45d(0x484), v45c

    Begin block 0x461
    prev=[0x456], succ=[0x484]
    =================================
    0x461: v461(0x1) = CONST 
    0x463: v463(0xa0) = CONST 
    0x465: v465(0x2) = CONST 
    0x467: v467(0x10000000000000000000000000000000000000000) = EXP v465(0x2), v463(0xa0)
    0x468: v468(0xffffffffffffffffffffffffffffffffffffffff) = SUB v467(0x10000000000000000000000000000000000000000), v461(0x1)
    0x46a: v46a = AND v44b, v468(0xffffffffffffffffffffffffffffffffffffffff)
    0x46b: v46b(0x0) = CONST 
    0x46f: MSTORE v46b(0x0), v46a
    0x470: v470(0x4) = CONST 
    0x472: v472(0x20) = CONST 
    0x474: MSTORE v472(0x20), v470(0x4)
    0x475: v475(0x40) = CONST 
    0x478: v478 = SHA3 v46b(0x0), v475(0x40)
    0x47a: v47a = SLOAD v478
    0x47b: v47b(0xff) = CONST 
    0x47d: v47d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v47b(0xff)
    0x47e: v47e = AND v47d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v47a
    0x47f: v47f(0x1) = CONST 
    0x481: v481 = OR v47f(0x1), v47e
    0x483: SSTORE v478, v481
    0x3baa: v3baa(0x484) = CONST 
    0x3bca: JUMP v3baa(0x484)

    Begin block 0x484
    prev=[0x456, 0x461], succ=[0x490, 0x49d]
    =================================
    0x485: v485(0x7) = CONST 
    0x487: v487 = SLOAD v485(0x7)
    0x488: v488(0x8) = CONST 
    0x48a: v48a = SLOAD v488(0x8)
    0x48b: v48b = LT v48a, v487
    0x48c: v48c(0x49d) = CONST 
    0x48f: JUMPI v48c(0x49d), v48b

    Begin block 0x490
    prev=[0x484], succ=[0x49d]
    =================================
    0x490: v490(0xb) = CONST 
    0x493: v493 = SLOAD v490(0xb)
    0x494: v494(0xff) = CONST 
    0x496: v496(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v494(0xff)
    0x497: v497 = AND v496(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v493
    0x498: v498(0x1) = CONST 
    0x49a: v49a = OR v498(0x1), v497
    0x49c: SSTORE v490(0xb), v49a
    0x45aa: v45aa(0x49d) = CONST 
    0x45ca: JUMP v45aa(0x49d)

    Begin block 0x49d
    prev=[0x484, 0x490], succ=[0xe50]
    =================================
    0x49e: v49e(0x4c8) = CONST 
    0x4a1: v4a1(0x1869f) = CONST 
    0x4a5: v4a5(0x4bc) = CONST 
    0x4a8: v4a8(0x186a0) = CONST 
    0x4ac: v4ac(0xa) = CONST 
    0x4ae: v4ae = SLOAD v4ac(0xa)
    0x4af: v4af(0xe50) = CONST 
    0x4b5: v4b5(0xffffffff) = CONST 
    0x4ba: v4ba(0xe50) = AND v4b5(0xffffffff), v4af(0xe50)
    0x4bb: JUMP v4ba(0xe50)

    Begin block 0xe50
    prev=[0x49d], succ=[0xe5d, 0xe5e]
    =================================
    0xe51: ve51(0x0) = CONST 
    0xe57: ve57 = ISZERO v4a8(0x186a0)
    0xe58: ve58 = ISZERO ve57
    0xe59: ve59(0xe5e) = CONST 
    0xe5c: JUMPI ve59(0xe5e), ve58

    Begin block 0xe5d
    prev=[0xe50], succ=[]
    =================================
    0xe5d: THROW 

    Begin block 0xe5e
    prev=[0xe50], succ=[0x4bc]
    =================================
    0xe5f: ve5f = DIV v4ae, v4a8(0x186a0)
    0xe66: JUMP v4a5(0x4bc)

    Begin block 0x4bc
    prev=[0xe5e], succ=[0x4c8]
    =================================
    0x4be: v4be(0xffffffff) = CONST 
    0x4c3: v4c3(0xe67) = CONST 
    0x4c6: v4c6(0xe67) = AND v4c3(0xe67), v4be(0xffffffff)
    0x4c7: v4c7_0 = CALLPRIVATE v4c6(0xe67), v4a1(0x1869f), ve5f, v49e(0x4c8)

    Begin block 0x4c8
    prev=[0x4bc], succ=[0x103b4]
    =================================
    0x4c9: v4c9(0xa) = CONST 
    0x4cb: SSTORE v4c9(0xa), v4c7_0
    0x4ce: JUMP v11d(0x103b4)

    Begin block 0x103b4
    prev=[0x4c8], succ=[]
    =================================
    0x103b5: STOP 

}

function name()() public {
    Begin block 0x126
    prev=[], succ=[0x12e, 0x132]
    =================================
    0x127: v127 = CALLVALUE 
    0x129: v129 = ISZERO v127
    0x12a: v12a(0x132) = CONST 
    0x12d: JUMPI v12a(0x132), v129

    Begin block 0x12e
    prev=[0x126], succ=[]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: REVERT v12e(0x0), v12e(0x0)

    Begin block 0x132
    prev=[0x126], succ=[0x103d5]
    =================================
    0x134: v134(0x103d5) = CONST 
    0x137: v137(0x4cf) = CONST 
    0x13a: v13a_0, v13a_1 = CALLPRIVATE v137(0x4cf), v134(0x103d5)

    Begin block 0x103d5
    prev=[0x132], succ=[0x15d0x126]
    =================================
    0x103d6: v103d6(0x40) = CONST 
    0x103d9: v103d9 = MLOAD v103d6(0x40)
    0x103da: v103da(0x20) = CONST 
    0x103de: MSTORE v103d9, v103da(0x20)
    0x103e0: v103e0 = MLOAD v13a_0
    0x103e3: v103e3 = ADD v103d9, v103da(0x20)
    0x103e4: MSTORE v103e3, v103e0
    0x103e6: v103e6 = MLOAD v13a_0
    0x103ed: v103ed = ADD v103d9, v103d6(0x40)
    0x103f0: v103f0 = ADD v13a_0, v103da(0x20)
    0x103f5: v103f5(0x0) = CONST 
    0x12044: v12044(0x15d) = CONST 
    0x12064: JUMP v12044(0x15d)

    Begin block 0x15d0x126
    prev=[0x103d5, 0x1660x126], succ=[0x1660x126, 0x1750x126]
    =================================
    0x15d0x126_0x0: v15d126_0 = PHI v103f5(0x0), v126170
    0x1600x126: v126160 = LT v15d126_0, v103e6
    0x1610x126: v126161 = ISZERO v126160
    0x1620x126: v126162(0x175) = CONST 
    0x1650x126: JUMPI v126162(0x175), v126161

    Begin block 0x1660x126
    prev=[0x15d0x126], succ=[0x15d0x126]
    =================================
    0x1660x126_0x0: v166126_0 = PHI v103f5(0x0), v126170
    0x1680x126: v126168 = ADD v166126_0, v103f0
    0x1690x126: v126169 = MLOAD v126168
    0x16c0x126: v12616c = ADD v166126_0, v103ed
    0x16d0x126: MSTORE v12616c, v126169
    0x16e0x126: v12616e(0x20) = CONST 
    0x1700x126: v126170 = ADD v12616e(0x20), v166126_0
    0x1710x126: v126171(0x15d) = CONST 
    0x1740x126: JUMP v126171(0x15d)

    Begin block 0x1750x126
    prev=[0x15d0x126], succ=[0x1890x126, 0x1a20x126]
    =================================
    0x17e0x126: v12617e = ADD v103e6, v103ed
    0x1800x126: v126180(0x1f) = CONST 
    0x1820x126: v126182 = AND v126180(0x1f), v103e6
    0x1840x126: v126184 = ISZERO v126182
    0x1850x126: v126185(0x1a2) = CONST 
    0x1880x126: JUMPI v126185(0x1a2), v126184

    Begin block 0x1890x126
    prev=[0x1750x126], succ=[0x1a20x126]
    =================================
    0x18b0x126: v12618b = SUB v12617e, v126182
    0x18d0x126: v12618d = MLOAD v12618b
    0x18e0x126: v12618e(0x1) = CONST 
    0x1910x126: v126191(0x20) = CONST 
    0x1930x126: v126193 = SUB v126191(0x20), v126182
    0x1940x126: v126194(0x100) = CONST 
    0x1970x126: v126197 = EXP v126194(0x100), v126193
    0x1980x126: v126198 = SUB v126197, v12618e(0x1)
    0x1990x126: v126199 = NOT v126198
    0x19a0x126: v12619a = AND v126199, v12618d
    0x19c0x126: MSTORE v12618b, v12619a
    0x19d0x126: v12619d(0x20) = CONST 
    0x19f0x126: v12619f = ADD v12619d(0x20), v12618b
    0x27aa0x126: v12627aa(0x1a2) = CONST 
    0x27ca0x126: JUMP v12627aa(0x1a2)

    Begin block 0x1a20x126
    prev=[0x1750x126, 0x1890x126], succ=[]
    =================================
    0x1a20x126_0x1: v1a2126_1 = PHI v12617e, v12619f
    0x1a80x126: v1261a8(0x40) = CONST 
    0x1aa0x126: v1261aa = MLOAD v1261a8(0x40)
    0x1ad0x126: v1261ad = SUB v1a2126_1, v1261aa
    0x1af0x126: RETURN v1261aa, v1261ad

}

function approve(address,uint256)() public {
    Begin block 0x1b0
    prev=[], succ=[0x1b8, 0x1bc]
    =================================
    0x1b1: v1b1 = CALLVALUE 
    0x1b3: v1b3 = ISZERO v1b1
    0x1b4: v1b4(0x1bc) = CONST 
    0x1b7: JUMPI v1b4(0x1bc), v1b3

    Begin block 0x1b8
    prev=[0x1b0], succ=[]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1bb: REVERT v1b8(0x0), v1b8(0x0)

    Begin block 0x1bc
    prev=[0x1b0], succ=[0x12084]
    =================================
    0x1be: v1be(0x12084) = CONST 
    0x1c1: v1c1(0x1) = CONST 
    0x1c3: v1c3(0xa0) = CONST 
    0x1c5: v1c5(0x2) = CONST 
    0x1c7: v1c7(0x10000000000000000000000000000000000000000) = EXP v1c5(0x2), v1c3(0xa0)
    0x1c8: v1c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c7(0x10000000000000000000000000000000000000000), v1c1(0x1)
    0x1c9: v1c9(0x4) = CONST 
    0x1cb: v1cb = CALLDATALOAD v1c9(0x4)
    0x1cc: v1cc = AND v1cb, v1c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cd: v1cd(0x24) = CONST 
    0x1cf: v1cf = CALLDATALOAD v1cd(0x24)
    0x1d0: v1d0(0x55d) = CONST 
    0x1d3: v1d3_0 = CALLPRIVATE v1d0(0x55d), v1cf, v1cc, v1be(0x12084)

    Begin block 0x12084
    prev=[0x1bc], succ=[]
    =================================
    0x12085: v12085(0x40) = CONST 
    0x12088: v12088 = MLOAD v12085(0x40)
    0x1208a: v1208a = ISZERO v1d3_0
    0x1208b: v1208b = ISZERO v1208a
    0x1208d: MSTORE v12088, v1208b
    0x1208e: v1208e = MLOAD v12085(0x40)
    0x12092: v12092 = SUB v12088, v1208e
    0x12093: v12093(0x20) = CONST 
    0x12095: v12095 = ADD v12093(0x20), v12092
    0x12097: RETURN v1208e, v12095

}

function totalSupply()() public {
    Begin block 0x1e8
    prev=[], succ=[0x1f0, 0x1f4]
    =================================
    0x1e9: v1e9 = CALLVALUE 
    0x1eb: v1eb = ISZERO v1e9
    0x1ec: v1ec(0x1f4) = CONST 
    0x1ef: JUMPI v1ec(0x1f4), v1eb

    Begin block 0x1f0
    prev=[0x1e8], succ=[]
    =================================
    0x1f0: v1f0(0x0) = CONST 
    0x1f3: REVERT v1f0(0x0), v1f0(0x0)

    Begin block 0x1f4
    prev=[0x1e8], succ=[0x605]
    =================================
    0x1f6: v1f6(0x120b7) = CONST 
    0x1f9: v1f9(0x605) = CONST 
    0x1fc: JUMP v1f9(0x605)

    Begin block 0x605
    prev=[0x1f4], succ=[0x120b7]
    =================================
    0x606: v606(0x7) = CONST 
    0x608: v608 = SLOAD v606(0x7)
    0x60a: JUMP v1f6(0x120b7)

    Begin block 0x120b7
    prev=[0x605], succ=[]
    =================================
    0x120b8: v120b8(0x40) = CONST 
    0x120bb: v120bb = MLOAD v120b8(0x40)
    0x120be: MSTORE v120bb, v608
    0x120bf: v120bf = MLOAD v120b8(0x40)
    0x120c3: v120c3 = SUB v120bb, v120bf
    0x120c4: v120c4(0x20) = CONST 
    0x120c6: v120c6 = ADD v120c4(0x20), v120c3
    0x120c8: RETURN v120bf, v120c6

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x20f
    prev=[], succ=[0x217, 0x21b]
    =================================
    0x210: v210 = CALLVALUE 
    0x212: v212 = ISZERO v210
    0x213: v213(0x21b) = CONST 
    0x216: JUMPI v213(0x21b), v212

    Begin block 0x217
    prev=[0x20f], succ=[]
    =================================
    0x217: v217(0x0) = CONST 
    0x21a: REVERT v217(0x0), v217(0x0)

    Begin block 0x21b
    prev=[0x20f], succ=[0x60b]
    =================================
    0x21d: v21d(0x120e8) = CONST 
    0x220: v220(0x1) = CONST 
    0x222: v222(0xa0) = CONST 
    0x224: v224(0x2) = CONST 
    0x226: v226(0x10000000000000000000000000000000000000000) = EXP v224(0x2), v222(0xa0)
    0x227: v227(0xffffffffffffffffffffffffffffffffffffffff) = SUB v226(0x10000000000000000000000000000000000000000), v220(0x1)
    0x228: v228(0x4) = CONST 
    0x22a: v22a = CALLDATALOAD v228(0x4)
    0x22c: v22c = AND v227(0xffffffffffffffffffffffffffffffffffffffff), v22a
    0x22e: v22e(0x24) = CONST 
    0x230: v230 = CALLDATALOAD v22e(0x24)
    0x231: v231 = AND v230, v227(0xffffffffffffffffffffffffffffffffffffffff)
    0x232: v232(0x44) = CONST 
    0x234: v234 = CALLDATALOAD v232(0x44)
    0x235: v235(0x60b) = CONST 
    0x238: JUMP v235(0x60b)

    Begin block 0x60b
    prev=[0x21b], succ=[0x619, 0x61a]
    =================================
    0x60c: v60c(0x0) = CONST 
    0x60e: v60e(0x60) = CONST 
    0x610: v610(0x64) = CONST 
    0x612: v612 = CALLDATASIZE 
    0x613: v613 = LT v612, v610(0x64)
    0x614: v614 = ISZERO v613
    0x615: v615(0x61a) = CONST 
    0x618: JUMPI v615(0x61a), v614

    Begin block 0x619
    prev=[0x60b], succ=[]
    =================================
    0x619: THROW 

    Begin block 0x61a
    prev=[0x60b], succ=[0x62b, 0x62f]
    =================================
    0x61b: v61b(0x1) = CONST 
    0x61d: v61d(0xa0) = CONST 
    0x61f: v61f(0x2) = CONST 
    0x621: v621(0x10000000000000000000000000000000000000000) = EXP v61f(0x2), v61d(0xa0)
    0x622: v622(0xffffffffffffffffffffffffffffffffffffffff) = SUB v621(0x10000000000000000000000000000000000000000), v61b(0x1)
    0x624: v624 = AND v231, v622(0xffffffffffffffffffffffffffffffffffffffff)
    0x625: v625 = ISZERO v624
    0x626: v626 = ISZERO v625
    0x627: v627(0x62f) = CONST 
    0x62a: JUMPI v627(0x62f), v626

    Begin block 0x62b
    prev=[0x61a], succ=[]
    =================================
    0x62b: v62b(0x0) = CONST 
    0x62e: REVERT v62b(0x0), v62b(0x0)

    Begin block 0x62f
    prev=[0x61a], succ=[0x650, 0x654]
    =================================
    0x630: v630(0x1) = CONST 
    0x632: v632(0xa0) = CONST 
    0x634: v634(0x2) = CONST 
    0x636: v636(0x10000000000000000000000000000000000000000) = EXP v634(0x2), v632(0xa0)
    0x637: v637(0xffffffffffffffffffffffffffffffffffffffff) = SUB v636(0x10000000000000000000000000000000000000000), v630(0x1)
    0x639: v639 = AND v22c, v637(0xffffffffffffffffffffffffffffffffffffffff)
    0x63a: v63a(0x0) = CONST 
    0x63e: MSTORE v63a(0x0), v639
    0x63f: v63f(0x2) = CONST 
    0x641: v641(0x20) = CONST 
    0x643: MSTORE v641(0x20), v63f(0x2)
    0x644: v644(0x40) = CONST 
    0x647: v647 = SHA3 v63a(0x0), v644(0x40)
    0x648: v648 = SLOAD v647
    0x64a: v64a = GT v234, v648
    0x64b: v64b = ISZERO v64a
    0x64c: v64c(0x654) = CONST 
    0x64f: JUMPI v64c(0x654), v64b

    Begin block 0x650
    prev=[0x62f], succ=[]
    =================================
    0x650: v650(0x0) = CONST 
    0x653: REVERT v650(0x0), v650(0x0)

    Begin block 0x654
    prev=[0x62f], succ=[0x680, 0x684]
    =================================
    0x655: v655(0x1) = CONST 
    0x657: v657(0xa0) = CONST 
    0x659: v659(0x2) = CONST 
    0x65b: v65b(0x10000000000000000000000000000000000000000) = EXP v659(0x2), v657(0xa0)
    0x65c: v65c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65b(0x10000000000000000000000000000000000000000), v655(0x1)
    0x65e: v65e = AND v22c, v65c(0xffffffffffffffffffffffffffffffffffffffff)
    0x65f: v65f(0x0) = CONST 
    0x663: MSTORE v65f(0x0), v65e
    0x664: v664(0x3) = CONST 
    0x666: v666(0x20) = CONST 
    0x66a: MSTORE v666(0x20), v664(0x3)
    0x66b: v66b(0x40) = CONST 
    0x66f: v66f = SHA3 v65f(0x0), v66b(0x40)
    0x670: v670 = CALLER 
    0x672: MSTORE v65f(0x0), v670
    0x675: MSTORE v666(0x20), v66f
    0x677: v677 = SHA3 v65f(0x0), v66b(0x40)
    0x678: v678 = SLOAD v677
    0x67a: v67a = GT v234, v678
    0x67b: v67b = ISZERO v67a
    0x67c: v67c(0x684) = CONST 
    0x67f: JUMPI v67c(0x684), v67b

    Begin block 0x680
    prev=[0x654], succ=[]
    =================================
    0x680: v680(0x0) = CONST 
    0x683: REVERT v680(0x0), v680(0x0)

    Begin block 0x684
    prev=[0x654], succ=[0x6ad]
    =================================
    0x685: v685(0x1) = CONST 
    0x687: v687(0xa0) = CONST 
    0x689: v689(0x2) = CONST 
    0x68b: v68b(0x10000000000000000000000000000000000000000) = EXP v689(0x2), v687(0xa0)
    0x68c: v68c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68b(0x10000000000000000000000000000000000000000), v685(0x1)
    0x68e: v68e = AND v22c, v68c(0xffffffffffffffffffffffffffffffffffffffff)
    0x68f: v68f(0x0) = CONST 
    0x693: MSTORE v68f(0x0), v68e
    0x694: v694(0x2) = CONST 
    0x696: v696(0x20) = CONST 
    0x698: MSTORE v696(0x20), v694(0x2)
    0x699: v699(0x40) = CONST 
    0x69c: v69c = SHA3 v68f(0x0), v699(0x40)
    0x69d: v69d = SLOAD v69c
    0x69e: v69e(0x6ad) = CONST 
    0x6a3: v6a3(0xffffffff) = CONST 
    0x6a8: v6a8(0xe92) = CONST 
    0x6ab: v6ab(0xe92) = AND v6a8(0xe92), v6a3(0xffffffff)
    0x6ac: v6ac_0 = CALLPRIVATE v6ab(0xe92), v234, v69d, v69e(0x6ad)

    Begin block 0x6ad
    prev=[0x684], succ=[0x6ea]
    =================================
    0x6ae: v6ae(0x1) = CONST 
    0x6b0: v6b0(0xa0) = CONST 
    0x6b2: v6b2(0x2) = CONST 
    0x6b4: v6b4(0x10000000000000000000000000000000000000000) = EXP v6b2(0x2), v6b0(0xa0)
    0x6b5: v6b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b4(0x10000000000000000000000000000000000000000), v6ae(0x1)
    0x6b7: v6b7 = AND v22c, v6b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b8: v6b8(0x0) = CONST 
    0x6bc: MSTORE v6b8(0x0), v6b7
    0x6bd: v6bd(0x2) = CONST 
    0x6bf: v6bf(0x20) = CONST 
    0x6c3: MSTORE v6bf(0x20), v6bd(0x2)
    0x6c4: v6c4(0x40) = CONST 
    0x6c8: v6c8 = SHA3 v6b8(0x0), v6c4(0x40)
    0x6cc: SSTORE v6c8, v6ac_0
    0x6cd: v6cd(0x3) = CONST 
    0x6d0: MSTORE v6bf(0x20), v6cd(0x3)
    0x6d3: v6d3 = SHA3 v6b8(0x0), v6c4(0x40)
    0x6d4: v6d4 = CALLER 
    0x6d6: MSTORE v6b8(0x0), v6d4
    0x6d8: MSTORE v6bf(0x20), v6d3
    0x6d9: v6d9 = SHA3 v6b8(0x0), v6c4(0x40)
    0x6da: v6da = SLOAD v6d9
    0x6db: v6db(0x6ea) = CONST 
    0x6e0: v6e0(0xffffffff) = CONST 
    0x6e5: v6e5(0xe92) = CONST 
    0x6e8: v6e8(0xe92) = AND v6e5(0xe92), v6e0(0xffffffff)
    0x6e9: v6e9_0 = CALLPRIVATE v6e8(0xe92), v234, v6da, v6db(0x6ea)

    Begin block 0x6ea
    prev=[0x6ad], succ=[0x72e]
    =================================
    0x6eb: v6eb(0x1) = CONST 
    0x6ed: v6ed(0xa0) = CONST 
    0x6ef: v6ef(0x2) = CONST 
    0x6f1: v6f1(0x10000000000000000000000000000000000000000) = EXP v6ef(0x2), v6ed(0xa0)
    0x6f2: v6f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f1(0x10000000000000000000000000000000000000000), v6eb(0x1)
    0x6f5: v6f5 = AND v22c, v6f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x6f6: v6f6(0x0) = CONST 
    0x6fa: MSTORE v6f6(0x0), v6f5
    0x6fb: v6fb(0x3) = CONST 
    0x6fd: v6fd(0x20) = CONST 
    0x701: MSTORE v6fd(0x20), v6fb(0x3)
    0x702: v702(0x40) = CONST 
    0x706: v706 = SHA3 v6f6(0x0), v702(0x40)
    0x707: v707 = CALLER 
    0x709: MSTORE v6f6(0x0), v707
    0x70b: MSTORE v6fd(0x20), v706
    0x70e: v70e = SHA3 v6f6(0x0), v702(0x40)
    0x712: SSTORE v70e, v6e9_0
    0x715: v715 = AND v231, v6f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x717: MSTORE v6f6(0x0), v715
    0x718: v718(0x2) = CONST 
    0x71c: MSTORE v6fd(0x20), v718(0x2)
    0x71d: v71d = SHA3 v6f6(0x0), v702(0x40)
    0x71e: v71e = SLOAD v71d
    0x71f: v71f(0x72e) = CONST 
    0x724: v724(0xffffffff) = CONST 
    0x729: v729(0xea4) = CONST 
    0x72c: v72c(0xea4) = AND v729(0xea4), v724(0xffffffff)
    0x72d: v72d_0 = CALLPRIVATE v72c(0xea4), v234, v71e, v71f(0x72e)

    Begin block 0x72e
    prev=[0x6ea], succ=[0x120e8]
    =================================
    0x72f: v72f(0x1) = CONST 
    0x731: v731(0xa0) = CONST 
    0x733: v733(0x2) = CONST 
    0x735: v735(0x10000000000000000000000000000000000000000) = EXP v733(0x2), v731(0xa0)
    0x736: v736(0xffffffffffffffffffffffffffffffffffffffff) = SUB v735(0x10000000000000000000000000000000000000000), v72f(0x1)
    0x739: v739 = AND v231, v736(0xffffffffffffffffffffffffffffffffffffffff)
    0x73a: v73a(0x0) = CONST 
    0x73e: MSTORE v73a(0x0), v739
    0x73f: v73f(0x2) = CONST 
    0x741: v741(0x20) = CONST 
    0x745: MSTORE v741(0x20), v73f(0x2)
    0x746: v746(0x40) = CONST 
    0x74b: v74b = SHA3 v73a(0x0), v746(0x40)
    0x74f: SSTORE v74b, v72d_0
    0x751: v751 = MLOAD v746(0x40)
    0x754: MSTORE v751, v234
    0x756: v756 = MLOAD v746(0x40)
    0x75b: v75b = AND v22c, v736(0xffffffffffffffffffffffffffffffffffffffff)
    0x75d: v75d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x782: v782 = SUB v751, v756
    0x783: v783 = ADD v782, v741(0x20)
    0x785: LOG3 v756, v783, v75d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v75b, v739
    0x787: v787(0x1) = CONST 
    0x78f: JUMP v21d(0x120e8)

    Begin block 0x120e8
    prev=[0x72e], succ=[]
    =================================
    0x120e9: v120e9(0x40) = CONST 
    0x120ec: v120ec = MLOAD v120e9(0x40)
    0x120ee: v120ee = ISZERO v787(0x1)
    0x120ef: v120ef = ISZERO v120ee
    0x120f1: MSTORE v120ec, v120ef
    0x120f2: v120f2 = MLOAD v120e9(0x40)
    0x120f6: v120f6 = SUB v120ec, v120f2
    0x120f7: v120f7(0x20) = CONST 
    0x120f9: v120f9 = ADD v120f7(0x20), v120f6
    0x120fb: RETURN v120f2, v120f9

}

function decimals()() public {
    Begin block 0x239
    prev=[], succ=[0x241, 0x245]
    =================================
    0x23a: v23a = CALLVALUE 
    0x23c: v23c = ISZERO v23a
    0x23d: v23d(0x245) = CONST 
    0x240: JUMPI v23d(0x245), v23c

    Begin block 0x241
    prev=[0x239], succ=[]
    =================================
    0x241: v241(0x0) = CONST 
    0x244: REVERT v241(0x0), v241(0x0)

    Begin block 0x245
    prev=[0x239], succ=[0x790]
    =================================
    0x247: v247(0x1211b) = CONST 
    0x24a: v24a(0x790) = CONST 
    0x24d: JUMP v24a(0x790)

    Begin block 0x790
    prev=[0x245], succ=[0x1211b]
    =================================
    0x791: v791(0x12) = CONST 
    0x794: JUMP v247(0x1211b)

    Begin block 0x1211b
    prev=[0x790], succ=[]
    =================================
    0x1211c: v1211c(0x40) = CONST 
    0x1211f: v1211f = MLOAD v1211c(0x40)
    0x12122: MSTORE v1211f, v791(0x12)
    0x12123: v12123 = MLOAD v1211c(0x40)
    0x12127: v12127 = SUB v1211f, v12123
    0x12128: v12128(0x20) = CONST 
    0x1212a: v1212a = ADD v12128(0x20), v12127
    0x1212c: RETURN v12123, v1212a

}

function withdraw()() public {
    Begin block 0x24e
    prev=[], succ=[0x256, 0x25a]
    =================================
    0x24f: v24f = CALLVALUE 
    0x251: v251 = ISZERO v24f
    0x252: v252(0x25a) = CONST 
    0x255: JUMPI v252(0x25a), v251

    Begin block 0x256
    prev=[0x24e], succ=[]
    =================================
    0x256: v256(0x0) = CONST 
    0x259: REVERT v256(0x0), v256(0x0)

    Begin block 0x25a
    prev=[0x24e], succ=[0x1214c]
    =================================
    0x25c: v25c(0x1214c) = CONST 
    0x25f: v25f(0x795) = CONST 
    0x262: CALLPRIVATE v25f(0x795), v25c(0x1214c)

    Begin block 0x1214c
    prev=[0x25a], succ=[]
    =================================
    0x1214d: STOP 

}

function value()() public {
    Begin block 0x263
    prev=[], succ=[0x26b, 0x26f]
    =================================
    0x264: v264 = CALLVALUE 
    0x266: v266 = ISZERO v264
    0x267: v267(0x26f) = CONST 
    0x26a: JUMPI v267(0x26f), v266

    Begin block 0x26b
    prev=[0x263], succ=[]
    =================================
    0x26b: v26b(0x0) = CONST 
    0x26e: REVERT v26b(0x0), v26b(0x0)

    Begin block 0x26f
    prev=[0x263], succ=[0x7ef]
    =================================
    0x271: v271(0x1216d) = CONST 
    0x274: v274(0x7ef) = CONST 
    0x277: JUMP v274(0x7ef)

    Begin block 0x7ef
    prev=[0x26f], succ=[0x1216d]
    =================================
    0x7f0: v7f0(0xa) = CONST 
    0x7f2: v7f2 = SLOAD v7f0(0xa)
    0x7f4: JUMP v271(0x1216d)

    Begin block 0x1216d
    prev=[0x7ef], succ=[]
    =================================
    0x1216e: v1216e(0x40) = CONST 
    0x12171: v12171 = MLOAD v1216e(0x40)
    0x12174: MSTORE v12171, v7f2
    0x12175: v12175 = MLOAD v1216e(0x40)
    0x12179: v12179 = SUB v12171, v12175
    0x1217a: v1217a(0x20) = CONST 
    0x1217c: v1217c = ADD v1217a(0x20), v12179
    0x1217e: RETURN v12175, v1217c

}

function burn(uint256)() public {
    Begin block 0x278
    prev=[], succ=[0x280, 0x284]
    =================================
    0x279: v279 = CALLVALUE 
    0x27b: v27b = ISZERO v279
    0x27c: v27c(0x284) = CONST 
    0x27f: JUMPI v27c(0x284), v27b

    Begin block 0x280
    prev=[0x278], succ=[]
    =================================
    0x280: v280(0x0) = CONST 
    0x283: REVERT v280(0x0), v280(0x0)

    Begin block 0x284
    prev=[0x278], succ=[0x7f5]
    =================================
    0x286: v286(0x1219e) = CONST 
    0x289: v289(0x4) = CONST 
    0x28b: v28b = CALLDATALOAD v289(0x4)
    0x28c: v28c(0x7f5) = CONST 
    0x28f: JUMP v28c(0x7f5)

    Begin block 0x7f5
    prev=[0x284], succ=[0x80b, 0x80f]
    =================================
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8 = SLOAD v7f6(0x1)
    0x7f9: v7f9(0x0) = CONST 
    0x7fc: v7fc(0x1) = CONST 
    0x7fe: v7fe(0xa0) = CONST 
    0x800: v800(0x2) = CONST 
    0x802: v802(0x10000000000000000000000000000000000000000) = EXP v800(0x2), v7fe(0xa0)
    0x803: v803(0xffffffffffffffffffffffffffffffffffffffff) = SUB v802(0x10000000000000000000000000000000000000000), v7fc(0x1)
    0x804: v804 = AND v803(0xffffffffffffffffffffffffffffffffffffffff), v7f8
    0x805: v805 = CALLER 
    0x806: v806 = EQ v805, v804
    0x807: v807(0x80f) = CONST 
    0x80a: JUMPI v807(0x80f), v806

    Begin block 0x80b
    prev=[0x7f5], succ=[]
    =================================
    0x80b: v80b(0x0) = CONST 
    0x80e: REVERT v80b(0x0), v80b(0x0)

    Begin block 0x80f
    prev=[0x7f5], succ=[0x827, 0x82b]
    =================================
    0x810: v810 = CALLER 
    0x811: v811(0x0) = CONST 
    0x815: MSTORE v811(0x0), v810
    0x816: v816(0x2) = CONST 
    0x818: v818(0x20) = CONST 
    0x81a: MSTORE v818(0x20), v816(0x2)
    0x81b: v81b(0x40) = CONST 
    0x81e: v81e = SHA3 v811(0x0), v81b(0x40)
    0x81f: v81f = SLOAD v81e
    0x821: v821 = GT v28b, v81f
    0x822: v822 = ISZERO v821
    0x823: v823(0x82b) = CONST 
    0x826: JUMPI v823(0x82b), v822

    Begin block 0x827
    prev=[0x80f], succ=[]
    =================================
    0x827: v827(0x0) = CONST 
    0x82a: REVERT v827(0x0), v827(0x0)

    Begin block 0x82b
    prev=[0x80f], succ=[0x84c]
    =================================
    0x82d: v82d = CALLER 
    0x82e: v82e(0x0) = CONST 
    0x832: MSTORE v82e(0x0), v82d
    0x833: v833(0x2) = CONST 
    0x835: v835(0x20) = CONST 
    0x837: MSTORE v835(0x20), v833(0x2)
    0x838: v838(0x40) = CONST 
    0x83b: v83b = SHA3 v82e(0x0), v838(0x40)
    0x83c: v83c = SLOAD v83b
    0x83d: v83d(0x84c) = CONST 
    0x842: v842(0xffffffff) = CONST 
    0x847: v847(0xe92) = CONST 
    0x84a: v84a(0xe92) = AND v847(0xe92), v842(0xffffffff)
    0x84b: v84b_0 = CALLPRIVATE v84a(0xe92), v28b, v83c, v83d(0x84c)

    Begin block 0x84c
    prev=[0x82b], succ=[0x878]
    =================================
    0x84d: v84d(0x1) = CONST 
    0x84f: v84f(0xa0) = CONST 
    0x851: v851(0x2) = CONST 
    0x853: v853(0x10000000000000000000000000000000000000000) = EXP v851(0x2), v84f(0xa0)
    0x854: v854(0xffffffffffffffffffffffffffffffffffffffff) = SUB v853(0x10000000000000000000000000000000000000000), v84d(0x1)
    0x856: v856 = AND v82d, v854(0xffffffffffffffffffffffffffffffffffffffff)
    0x857: v857(0x0) = CONST 
    0x85b: MSTORE v857(0x0), v856
    0x85c: v85c(0x2) = CONST 
    0x85e: v85e(0x20) = CONST 
    0x860: MSTORE v85e(0x20), v85c(0x2)
    0x861: v861(0x40) = CONST 
    0x864: v864 = SHA3 v857(0x0), v861(0x40)
    0x865: SSTORE v864, v84b_0
    0x866: v866(0x7) = CONST 
    0x868: v868 = SLOAD v866(0x7)
    0x869: v869(0x878) = CONST 
    0x86e: v86e(0xffffffff) = CONST 
    0x873: v873(0xe92) = CONST 
    0x876: v876(0xe92) = AND v873(0xe92), v86e(0xffffffff)
    0x877: v877_0 = CALLPRIVATE v876(0xe92), v28b, v868, v869(0x878)

    Begin block 0x878
    prev=[0x84c], succ=[0x88e]
    =================================
    0x879: v879(0x7) = CONST 
    0x87b: SSTORE v879(0x7), v877_0
    0x87c: v87c(0x8) = CONST 
    0x87e: v87e = SLOAD v87c(0x8)
    0x87f: v87f(0x88e) = CONST 
    0x884: v884(0xffffffff) = CONST 
    0x889: v889(0xe92) = CONST 
    0x88c: v88c(0xe92) = AND v889(0xe92), v884(0xffffffff)
    0x88d: v88d_0 = CALLPRIVATE v88c(0xe92), v28b, v87e, v87f(0x88e)

    Begin block 0x88e
    prev=[0x878], succ=[0x1219e]
    =================================
    0x88f: v88f(0x8) = CONST 
    0x891: SSTORE v88f(0x8), v88d_0
    0x892: v892(0x40) = CONST 
    0x895: v895 = MLOAD v892(0x40)
    0x898: MSTORE v895, v28b
    0x89a: v89a = MLOAD v892(0x40)
    0x89b: v89b(0x1) = CONST 
    0x89d: v89d(0xa0) = CONST 
    0x89f: v89f(0x2) = CONST 
    0x8a1: v8a1(0x10000000000000000000000000000000000000000) = EXP v89f(0x2), v89d(0xa0)
    0x8a2: v8a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a1(0x10000000000000000000000000000000000000000), v89b(0x1)
    0x8a4: v8a4 = AND v82d, v8a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a6: v8a6(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x8cb: v8cb = SUB v895, v89a
    0x8cc: v8cc(0x20) = CONST 
    0x8ce: v8ce = ADD v8cc(0x20), v8cb
    0x8d0: LOG2 v89a, v8ce, v8a6(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v8a4
    0x8d3: JUMP v286(0x1219e)

    Begin block 0x1219e
    prev=[0x88e], succ=[]
    =================================
    0x1219f: STOP 

}

function balanceOf(address)() public {
    Begin block 0x290
    prev=[], succ=[0x298, 0x29c]
    =================================
    0x291: v291 = CALLVALUE 
    0x293: v293 = ISZERO v291
    0x294: v294(0x29c) = CONST 
    0x297: JUMPI v294(0x29c), v293

    Begin block 0x298
    prev=[0x290], succ=[]
    =================================
    0x298: v298(0x0) = CONST 
    0x29b: REVERT v298(0x0), v298(0x0)

    Begin block 0x29c
    prev=[0x290], succ=[0x8d4]
    =================================
    0x29e: v29e(0x121bf) = CONST 
    0x2a1: v2a1(0x1) = CONST 
    0x2a3: v2a3(0xa0) = CONST 
    0x2a5: v2a5(0x2) = CONST 
    0x2a7: v2a7(0x10000000000000000000000000000000000000000) = EXP v2a5(0x2), v2a3(0xa0)
    0x2a8: v2a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a7(0x10000000000000000000000000000000000000000), v2a1(0x1)
    0x2a9: v2a9(0x4) = CONST 
    0x2ab: v2ab = CALLDATALOAD v2a9(0x4)
    0x2ac: v2ac = AND v2ab, v2a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ad: v2ad(0x8d4) = CONST 
    0x2b0: JUMP v2ad(0x8d4)

    Begin block 0x8d4
    prev=[0x29c], succ=[0x121bf]
    =================================
    0x8d5: v8d5(0x1) = CONST 
    0x8d7: v8d7(0xa0) = CONST 
    0x8d9: v8d9(0x2) = CONST 
    0x8db: v8db(0x10000000000000000000000000000000000000000) = EXP v8d9(0x2), v8d7(0xa0)
    0x8dc: v8dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8db(0x10000000000000000000000000000000000000000), v8d5(0x1)
    0x8dd: v8dd = AND v8dc(0xffffffffffffffffffffffffffffffffffffffff), v2ac
    0x8de: v8de(0x0) = CONST 
    0x8e2: MSTORE v8de(0x0), v8dd
    0x8e3: v8e3(0x2) = CONST 
    0x8e5: v8e5(0x20) = CONST 
    0x8e7: MSTORE v8e5(0x20), v8e3(0x2)
    0x8e8: v8e8(0x40) = CONST 
    0x8eb: v8eb = SHA3 v8de(0x0), v8e8(0x40)
    0x8ec: v8ec = SLOAD v8eb
    0x8ee: JUMP v29e(0x121bf)

    Begin block 0x121bf
    prev=[0x8d4], succ=[]
    =================================
    0x121c0: v121c0(0x40) = CONST 
    0x121c3: v121c3 = MLOAD v121c0(0x40)
    0x121c6: MSTORE v121c3, v8ec
    0x121c7: v121c7 = MLOAD v121c0(0x40)
    0x121cb: v121cb = SUB v121c3, v121c7
    0x121cc: v121cc(0x20) = CONST 
    0x121ce: v121ce = ADD v121cc(0x20), v121cb
    0x121d0: RETURN v121c7, v121ce

}

function symbol()() public {
    Begin block 0x2b1
    prev=[], succ=[0x2b9, 0x2bd]
    =================================
    0x2b2: v2b2 = CALLVALUE 
    0x2b4: v2b4 = ISZERO v2b2
    0x2b5: v2b5(0x2bd) = CONST 
    0x2b8: JUMPI v2b5(0x2bd), v2b4

    Begin block 0x2b9
    prev=[0x2b1], succ=[]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: REVERT v2b9(0x0), v2b9(0x0)

    Begin block 0x2bd
    prev=[0x2b1], succ=[0x121f0]
    =================================
    0x2bf: v2bf(0x121f0) = CONST 
    0x2c2: v2c2(0x8ef) = CONST 
    0x2c5: v2c5_0, v2c5_1 = CALLPRIVATE v2c2(0x8ef), v2bf(0x121f0)

    Begin block 0x121f0
    prev=[0x2bd], succ=[0x15d0x2b1]
    =================================
    0x121f1: v121f1(0x40) = CONST 
    0x121f4: v121f4 = MLOAD v121f1(0x40)
    0x121f5: v121f5(0x20) = CONST 
    0x121f9: MSTORE v121f4, v121f5(0x20)
    0x121fb: v121fb = MLOAD v2c5_0
    0x121fe: v121fe = ADD v121f4, v121f5(0x20)
    0x121ff: MSTORE v121fe, v121fb
    0x12201: v12201 = MLOAD v2c5_0
    0x12208: v12208 = ADD v121f4, v121f1(0x40)
    0x1220b: v1220b = ADD v2c5_0, v121f5(0x20)
    0x12210: v12210(0x0) = CONST 
    0x13e5f: v13e5f(0x15d) = CONST 
    0x13e7f: JUMP v13e5f(0x15d)

    Begin block 0x15d0x2b1
    prev=[0x121f0, 0x1660x2b1], succ=[0x1750x2b1, 0x1660x2b1]
    =================================
    0x15d0x2b1_0x0: v15d2b1_0 = PHI v12210(0x0), v2b1170
    0x1600x2b1: v2b1160 = LT v15d2b1_0, v12201
    0x1610x2b1: v2b1161 = ISZERO v2b1160
    0x1620x2b1: v2b1162(0x175) = CONST 
    0x1650x2b1: JUMPI v2b1162(0x175), v2b1161

    Begin block 0x1750x2b1
    prev=[0x15d0x2b1], succ=[0x1a20x2b1, 0x1890x2b1]
    =================================
    0x17e0x2b1: v2b117e = ADD v12201, v12208
    0x1800x2b1: v2b1180(0x1f) = CONST 
    0x1820x2b1: v2b1182 = AND v2b1180(0x1f), v12201
    0x1840x2b1: v2b1184 = ISZERO v2b1182
    0x1850x2b1: v2b1185(0x1a2) = CONST 
    0x1880x2b1: JUMPI v2b1185(0x1a2), v2b1184

    Begin block 0x1a20x2b1
    prev=[0x1890x2b1, 0x1750x2b1], succ=[]
    =================================
    0x1a20x2b1_0x1: v1a22b1_1 = PHI v2b119f, v2b117e
    0x1a80x2b1: v2b11a8(0x40) = CONST 
    0x1aa0x2b1: v2b11aa = MLOAD v2b11a8(0x40)
    0x1ad0x2b1: v2b11ad = SUB v1a22b1_1, v2b11aa
    0x1af0x2b1: RETURN v2b11aa, v2b11ad

    Begin block 0x1890x2b1
    prev=[0x1750x2b1], succ=[0x1a20x2b1]
    =================================
    0x18b0x2b1: v2b118b = SUB v2b117e, v2b1182
    0x18d0x2b1: v2b118d = MLOAD v2b118b
    0x18e0x2b1: v2b118e(0x1) = CONST 
    0x1910x2b1: v2b1191(0x20) = CONST 
    0x1930x2b1: v2b1193 = SUB v2b1191(0x20), v2b1182
    0x1940x2b1: v2b1194(0x100) = CONST 
    0x1970x2b1: v2b1197 = EXP v2b1194(0x100), v2b1193
    0x1980x2b1: v2b1198 = SUB v2b1197, v2b118e(0x1)
    0x1990x2b1: v2b1199 = NOT v2b1198
    0x19a0x2b1: v2b119a = AND v2b1199, v2b118d
    0x19c0x2b1: MSTORE v2b118b, v2b119a
    0x19d0x2b1: v2b119d(0x20) = CONST 
    0x19f0x2b1: v2b119f = ADD v2b119d(0x20), v2b118b
    0x27aa0x2b1: v2b127aa(0x1a2) = CONST 
    0x27ca0x2b1: JUMP v2b127aa(0x1a2)

    Begin block 0x1660x2b1
    prev=[0x15d0x2b1], succ=[0x15d0x2b1]
    =================================
    0x1660x2b1_0x0: v1662b1_0 = PHI v12210(0x0), v2b1170
    0x1680x2b1: v2b1168 = ADD v1662b1_0, v1220b
    0x1690x2b1: v2b1169 = MLOAD v2b1168
    0x16c0x2b1: v2b116c = ADD v1662b1_0, v12208
    0x16d0x2b1: MSTORE v2b116c, v2b1169
    0x16e0x2b1: v2b116e(0x20) = CONST 
    0x1700x2b1: v2b1170 = ADD v2b116e(0x20), v1662b1_0
    0x1710x2b1: v2b1171(0x15d) = CONST 
    0x1740x2b1: JUMP v2b1171(0x15d)

}

function finishDistribution()() public {
    Begin block 0x2c6
    prev=[], succ=[0x2ce, 0x2d2]
    =================================
    0x2c7: v2c7 = CALLVALUE 
    0x2c9: v2c9 = ISZERO v2c7
    0x2ca: v2ca(0x2d2) = CONST 
    0x2cd: JUMPI v2ca(0x2d2), v2c9

    Begin block 0x2ce
    prev=[0x2c6], succ=[]
    =================================
    0x2ce: v2ce(0x0) = CONST 
    0x2d1: REVERT v2ce(0x0), v2ce(0x0)

    Begin block 0x2d2
    prev=[0x2c6], succ=[0x94a]
    =================================
    0x2d4: v2d4(0x13e9f) = CONST 
    0x2d7: v2d7(0x94a) = CONST 
    0x2da: JUMP v2d7(0x94a)

    Begin block 0x94a
    prev=[0x2d2], succ=[0x960, 0x964]
    =================================
    0x94b: v94b(0x1) = CONST 
    0x94d: v94d = SLOAD v94b(0x1)
    0x94e: v94e(0x0) = CONST 
    0x951: v951(0x1) = CONST 
    0x953: v953(0xa0) = CONST 
    0x955: v955(0x2) = CONST 
    0x957: v957(0x10000000000000000000000000000000000000000) = EXP v955(0x2), v953(0xa0)
    0x958: v958(0xffffffffffffffffffffffffffffffffffffffff) = SUB v957(0x10000000000000000000000000000000000000000), v951(0x1)
    0x959: v959 = AND v958(0xffffffffffffffffffffffffffffffffffffffff), v94d
    0x95a: v95a = CALLER 
    0x95b: v95b = EQ v95a, v959
    0x95c: v95c(0x964) = CONST 
    0x95f: JUMPI v95c(0x964), v95b

    Begin block 0x960
    prev=[0x94a], succ=[]
    =================================
    0x960: v960(0x0) = CONST 
    0x963: REVERT v960(0x0), v960(0x0)

    Begin block 0x964
    prev=[0x94a], succ=[0x970, 0x974]
    =================================
    0x965: v965(0xb) = CONST 
    0x967: v967 = SLOAD v965(0xb)
    0x968: v968(0xff) = CONST 
    0x96a: v96a = AND v968(0xff), v967
    0x96b: v96b = ISZERO v96a
    0x96c: v96c(0x974) = CONST 
    0x96f: JUMPI v96c(0x974), v96b

    Begin block 0x970
    prev=[0x964], succ=[]
    =================================
    0x970: v970(0x0) = CONST 
    0x973: REVERT v970(0x0), v970(0x0)

    Begin block 0x974
    prev=[0x964], succ=[0x13e9f]
    =================================
    0x975: v975(0xb) = CONST 
    0x978: v978 = SLOAD v975(0xb)
    0x979: v979(0xff) = CONST 
    0x97b: v97b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v979(0xff)
    0x97c: v97c = AND v97b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v978
    0x97d: v97d(0x1) = CONST 
    0x97f: v97f = OR v97d(0x1), v97c
    0x981: SSTORE v975(0xb), v97f
    0x982: v982(0x40) = CONST 
    0x984: v984 = MLOAD v982(0x40)
    0x985: v985(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0x9a7: v9a7(0x0) = CONST 
    0x9aa: LOG1 v984, v9a7(0x0), v985(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0x9ac: v9ac(0x1) = CONST 
    0x9af: JUMP v2d4(0x13e9f)

    Begin block 0x13e9f
    prev=[0x974], succ=[]
    =================================
    0x13ea0: v13ea0(0x40) = CONST 
    0x13ea3: v13ea3 = MLOAD v13ea0(0x40)
    0x13ea5: v13ea5 = ISZERO v9ac(0x1)
    0x13ea6: v13ea6 = ISZERO v13ea5
    0x13ea8: MSTORE v13ea3, v13ea6
    0x13ea9: v13ea9 = MLOAD v13ea0(0x40)
    0x13ead: v13ead = SUB v13ea3, v13ea9
    0x13eae: v13eae(0x20) = CONST 
    0x13eb0: v13eb0 = ADD v13eae(0x20), v13ead
    0x13eb2: RETURN v13ea9, v13eb0

}

function transfer(address,uint256)() public {
    Begin block 0x2db
    prev=[], succ=[0x2e3, 0x2e7]
    =================================
    0x2dc: v2dc = CALLVALUE 
    0x2de: v2de = ISZERO v2dc
    0x2df: v2df(0x2e7) = CONST 
    0x2e2: JUMPI v2df(0x2e7), v2de

    Begin block 0x2e3
    prev=[0x2db], succ=[]
    =================================
    0x2e3: v2e3(0x0) = CONST 
    0x2e6: REVERT v2e3(0x0), v2e3(0x0)

    Begin block 0x2e7
    prev=[0x2db], succ=[0x9b0]
    =================================
    0x2e9: v2e9(0x13ed2) = CONST 
    0x2ec: v2ec(0x1) = CONST 
    0x2ee: v2ee(0xa0) = CONST 
    0x2f0: v2f0(0x2) = CONST 
    0x2f2: v2f2(0x10000000000000000000000000000000000000000) = EXP v2f0(0x2), v2ee(0xa0)
    0x2f3: v2f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f2(0x10000000000000000000000000000000000000000), v2ec(0x1)
    0x2f4: v2f4(0x4) = CONST 
    0x2f6: v2f6 = CALLDATALOAD v2f4(0x4)
    0x2f7: v2f7 = AND v2f6, v2f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f8: v2f8(0x24) = CONST 
    0x2fa: v2fa = CALLDATALOAD v2f8(0x24)
    0x2fb: v2fb(0x9b0) = CONST 
    0x2fe: JUMP v2fb(0x9b0)

    Begin block 0x9b0
    prev=[0x2e7], succ=[0x9be, 0x9bf]
    =================================
    0x9b1: v9b1(0x0) = CONST 
    0x9b3: v9b3(0x40) = CONST 
    0x9b5: v9b5(0x44) = CONST 
    0x9b7: v9b7 = CALLDATASIZE 
    0x9b8: v9b8 = LT v9b7, v9b5(0x44)
    0x9b9: v9b9 = ISZERO v9b8
    0x9ba: v9ba(0x9bf) = CONST 
    0x9bd: JUMPI v9ba(0x9bf), v9b9

    Begin block 0x9be
    prev=[0x9b0], succ=[]
    =================================
    0x9be: THROW 

    Begin block 0x9bf
    prev=[0x9b0], succ=[0x9d0, 0x9d4]
    =================================
    0x9c0: v9c0(0x1) = CONST 
    0x9c2: v9c2(0xa0) = CONST 
    0x9c4: v9c4(0x2) = CONST 
    0x9c6: v9c6(0x10000000000000000000000000000000000000000) = EXP v9c4(0x2), v9c2(0xa0)
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c6(0x10000000000000000000000000000000000000000), v9c0(0x1)
    0x9c9: v9c9 = AND v2f7, v9c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ca: v9ca = ISZERO v9c9
    0x9cb: v9cb = ISZERO v9ca
    0x9cc: v9cc(0x9d4) = CONST 
    0x9cf: JUMPI v9cc(0x9d4), v9cb

    Begin block 0x9d0
    prev=[0x9bf], succ=[]
    =================================
    0x9d0: v9d0(0x0) = CONST 
    0x9d3: REVERT v9d0(0x0), v9d0(0x0)

    Begin block 0x9d4
    prev=[0x9bf], succ=[0x9ec, 0x9f0]
    =================================
    0x9d5: v9d5 = CALLER 
    0x9d6: v9d6(0x0) = CONST 
    0x9da: MSTORE v9d6(0x0), v9d5
    0x9db: v9db(0x2) = CONST 
    0x9dd: v9dd(0x20) = CONST 
    0x9df: MSTORE v9dd(0x20), v9db(0x2)
    0x9e0: v9e0(0x40) = CONST 
    0x9e3: v9e3 = SHA3 v9d6(0x0), v9e0(0x40)
    0x9e4: v9e4 = SLOAD v9e3
    0x9e6: v9e6 = GT v2fa, v9e4
    0x9e7: v9e7 = ISZERO v9e6
    0x9e8: v9e8(0x9f0) = CONST 
    0x9eb: JUMPI v9e8(0x9f0), v9e7

    Begin block 0x9ec
    prev=[0x9d4], succ=[]
    =================================
    0x9ec: v9ec(0x0) = CONST 
    0x9ef: REVERT v9ec(0x0), v9ec(0x0)

    Begin block 0x9f0
    prev=[0x9d4], succ=[0xa10]
    =================================
    0x9f1: v9f1 = CALLER 
    0x9f2: v9f2(0x0) = CONST 
    0x9f6: MSTORE v9f2(0x0), v9f1
    0x9f7: v9f7(0x2) = CONST 
    0x9f9: v9f9(0x20) = CONST 
    0x9fb: MSTORE v9f9(0x20), v9f7(0x2)
    0x9fc: v9fc(0x40) = CONST 
    0x9ff: v9ff = SHA3 v9f2(0x0), v9fc(0x40)
    0xa00: va00 = SLOAD v9ff
    0xa01: va01(0xa10) = CONST 
    0xa06: va06(0xffffffff) = CONST 
    0xa0b: va0b(0xe92) = CONST 
    0xa0e: va0e(0xe92) = AND va0b(0xe92), va06(0xffffffff)
    0xa0f: va0f_0 = CALLPRIVATE va0e(0xe92), v2fa, va00, va01(0xa10)

    Begin block 0xa10
    prev=[0x9f0], succ=[0xa42]
    =================================
    0xa11: va11 = CALLER 
    0xa12: va12(0x0) = CONST 
    0xa16: MSTORE va12(0x0), va11
    0xa17: va17(0x2) = CONST 
    0xa19: va19(0x20) = CONST 
    0xa1b: MSTORE va19(0x20), va17(0x2)
    0xa1c: va1c(0x40) = CONST 
    0xa20: va20 = SHA3 va12(0x0), va1c(0x40)
    0xa24: SSTORE va20, va0f_0
    0xa25: va25(0x1) = CONST 
    0xa27: va27(0xa0) = CONST 
    0xa29: va29(0x2) = CONST 
    0xa2b: va2b(0x10000000000000000000000000000000000000000) = EXP va29(0x2), va27(0xa0)
    0xa2c: va2c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2b(0x10000000000000000000000000000000000000000), va25(0x1)
    0xa2e: va2e = AND v2f7, va2c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa30: MSTORE va12(0x0), va2e
    0xa31: va31 = SHA3 va12(0x0), va1c(0x40)
    0xa32: va32 = SLOAD va31
    0xa33: va33(0xa42) = CONST 
    0xa38: va38(0xffffffff) = CONST 
    0xa3d: va3d(0xea4) = CONST 
    0xa40: va40(0xea4) = AND va3d(0xea4), va38(0xffffffff)
    0xa41: va41_0 = CALLPRIVATE va40(0xea4), v2fa, va32, va33(0xa42)

    Begin block 0xa42
    prev=[0xa10], succ=[0x13ed2]
    =================================
    0xa43: va43(0x1) = CONST 
    0xa45: va45(0xa0) = CONST 
    0xa47: va47(0x2) = CONST 
    0xa49: va49(0x10000000000000000000000000000000000000000) = EXP va47(0x2), va45(0xa0)
    0xa4a: va4a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va49(0x10000000000000000000000000000000000000000), va43(0x1)
    0xa4c: va4c = AND v2f7, va4a(0xffffffffffffffffffffffffffffffffffffffff)
    0xa4d: va4d(0x0) = CONST 
    0xa51: MSTORE va4d(0x0), va4c
    0xa52: va52(0x2) = CONST 
    0xa54: va54(0x20) = CONST 
    0xa58: MSTORE va54(0x20), va52(0x2)
    0xa59: va59(0x40) = CONST 
    0xa5e: va5e = SHA3 va4d(0x0), va59(0x40)
    0xa62: SSTORE va5e, va41_0
    0xa64: va64 = MLOAD va59(0x40)
    0xa67: MSTORE va64, v2fa
    0xa69: va69 = MLOAD va59(0x40)
    0xa6c: va6c = CALLER 
    0xa6e: va6e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa92: va92 = SUB va64, va69
    0xa95: va95 = ADD va54(0x20), va92
    0xa97: LOG3 va69, va95, va6e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va6c, va4c
    0xa99: va99(0x1) = CONST 
    0xaa0: JUMP v2e9(0x13ed2)

    Begin block 0x13ed2
    prev=[0xa42], succ=[]
    =================================
    0x13ed3: v13ed3(0x40) = CONST 
    0x13ed6: v13ed6 = MLOAD v13ed3(0x40)
    0x13ed8: v13ed8 = ISZERO va99(0x1)
    0x13ed9: v13ed9 = ISZERO v13ed8
    0x13edb: MSTORE v13ed6, v13ed9
    0x13edc: v13edc = MLOAD v13ed3(0x40)
    0x13ee0: v13ee0 = SUB v13ed6, v13edc
    0x13ee1: v13ee1(0x20) = CONST 
    0x13ee3: v13ee3 = ADD v13ee1(0x20), v13ee0
    0x13ee5: RETURN v13edc, v13ee3

}

function distributionFinished()() public {
    Begin block 0x2ff
    prev=[], succ=[0x307, 0x30b]
    =================================
    0x300: v300 = CALLVALUE 
    0x302: v302 = ISZERO v300
    0x303: v303(0x30b) = CONST 
    0x306: JUMPI v303(0x30b), v302

    Begin block 0x307
    prev=[0x2ff], succ=[]
    =================================
    0x307: v307(0x0) = CONST 
    0x30a: REVERT v307(0x0), v307(0x0)

    Begin block 0x30b
    prev=[0x2ff], succ=[0xaa1]
    =================================
    0x30d: v30d(0x13f05) = CONST 
    0x310: v310(0xaa1) = CONST 
    0x313: JUMP v310(0xaa1)

    Begin block 0xaa1
    prev=[0x30b], succ=[0x13f05]
    =================================
    0xaa2: vaa2(0xb) = CONST 
    0xaa4: vaa4 = SLOAD vaa2(0xb)
    0xaa5: vaa5(0xff) = CONST 
    0xaa7: vaa7 = AND vaa5(0xff), vaa4
    0xaa9: JUMP v30d(0x13f05)

    Begin block 0x13f05
    prev=[0xaa1], succ=[]
    =================================
    0x13f06: v13f06(0x40) = CONST 
    0x13f09: v13f09 = MLOAD v13f06(0x40)
    0x13f0b: v13f0b = ISZERO vaa7
    0x13f0c: v13f0c = ISZERO v13f0b
    0x13f0e: MSTORE v13f09, v13f0c
    0x13f0f: v13f0f = MLOAD v13f06(0x40)
    0x13f13: v13f13 = SUB v13f09, v13f0f
    0x13f14: v13f14(0x20) = CONST 
    0x13f16: v13f16 = ADD v13f14(0x20), v13f13
    0x13f18: RETURN v13f0f, v13f16

}

function getTokenBalance(address,address)() public {
    Begin block 0x314
    prev=[], succ=[0x31c, 0x320]
    =================================
    0x315: v315 = CALLVALUE 
    0x317: v317 = ISZERO v315
    0x318: v318(0x320) = CONST 
    0x31b: JUMPI v318(0x320), v317

    Begin block 0x31c
    prev=[0x314], succ=[]
    =================================
    0x31c: v31c(0x0) = CONST 
    0x31f: REVERT v31c(0x0), v31c(0x0)

    Begin block 0x320
    prev=[0x314], succ=[0xaaa]
    =================================
    0x322: v322(0x13f38) = CONST 
    0x325: v325(0x1) = CONST 
    0x327: v327(0xa0) = CONST 
    0x329: v329(0x2) = CONST 
    0x32b: v32b(0x10000000000000000000000000000000000000000) = EXP v329(0x2), v327(0xa0)
    0x32c: v32c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v32b(0x10000000000000000000000000000000000000000), v325(0x1)
    0x32d: v32d(0x4) = CONST 
    0x32f: v32f = CALLDATALOAD v32d(0x4)
    0x331: v331 = AND v32c(0xffffffffffffffffffffffffffffffffffffffff), v32f
    0x333: v333(0x24) = CONST 
    0x335: v335 = CALLDATALOAD v333(0x24)
    0x336: v336 = AND v335, v32c(0xffffffffffffffffffffffffffffffffffffffff)
    0x337: v337(0xaaa) = CONST 
    0x33a: JUMP v337(0xaaa)

    Begin block 0xaaa
    prev=[0x320], succ=[0xb22, 0xb26]
    =================================
    0xaab: vaab(0x0) = CONST 
    0xaae: vaae(0x0) = CONST 
    0xab4: vab4(0x1) = CONST 
    0xab6: vab6(0xa0) = CONST 
    0xab8: vab8(0x2) = CONST 
    0xaba: vaba(0x10000000000000000000000000000000000000000) = EXP vab8(0x2), vab6(0xa0)
    0xabb: vabb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaba(0x10000000000000000000000000000000000000000), vab4(0x1)
    0xabc: vabc = AND vabb(0xffffffffffffffffffffffffffffffffffffffff), v331
    0xabd: vabd(0x70a08231) = CONST 
    0xac3: vac3(0x40) = CONST 
    0xac5: vac5 = MLOAD vac3(0x40)
    0xac7: vac7(0xffffffff) = CONST 
    0xacc: vacc(0x70a08231) = AND vac7(0xffffffff), vabd(0x70a08231)
    0xacd: vacd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xaeb: vaeb(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vacd(0x100000000000000000000000000000000000000000000000000000000), vacc(0x70a08231)
    0xaed: MSTORE vac5, vaeb(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xaee: vaee(0x4) = CONST 
    0xaf0: vaf0 = ADD vaee(0x4), vac5
    0xaf3: vaf3(0x1) = CONST 
    0xaf5: vaf5(0xa0) = CONST 
    0xaf7: vaf7(0x2) = CONST 
    0xaf9: vaf9(0x10000000000000000000000000000000000000000) = EXP vaf7(0x2), vaf5(0xa0)
    0xafa: vafa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf9(0x10000000000000000000000000000000000000000), vaf3(0x1)
    0xafb: vafb = AND vafa(0xffffffffffffffffffffffffffffffffffffffff), v336
    0xafc: vafc(0x1) = CONST 
    0xafe: vafe(0xa0) = CONST 
    0xb00: vb00(0x2) = CONST 
    0xb02: vb02(0x10000000000000000000000000000000000000000) = EXP vb00(0x2), vafe(0xa0)
    0xb03: vb03(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb02(0x10000000000000000000000000000000000000000), vafc(0x1)
    0xb04: vb04 = AND vb03(0xffffffffffffffffffffffffffffffffffffffff), vafb
    0xb06: MSTORE vaf0, vb04
    0xb07: vb07(0x20) = CONST 
    0xb09: vb09 = ADD vb07(0x20), vaf0
    0xb0d: vb0d(0x20) = CONST 
    0xb0f: vb0f(0x40) = CONST 
    0xb11: vb11 = MLOAD vb0f(0x40)
    0xb14: vb14 = SUB vb09, vb11
    0xb16: vb16(0x0) = CONST 
    0xb1a: vb1a = EXTCODESIZE vabc
    0xb1b: vb1b = ISZERO vb1a
    0xb1d: vb1d = ISZERO vb1b
    0xb1e: vb1e(0xb26) = CONST 
    0xb21: JUMPI vb1e(0xb26), vb1d

    Begin block 0xb22
    prev=[0xaaa], succ=[]
    =================================
    0xb22: vb22(0x0) = CONST 
    0xb25: REVERT vb22(0x0), vb22(0x0)

    Begin block 0xb26
    prev=[0xaaa], succ=[0xb31, 0xb3a]
    =================================
    0xb28: vb28 = GAS 
    0xb29: vb29 = CALL vb28, vabc, vb16(0x0), vb11, vb14, vb11, vb0d(0x20)
    0xb2a: vb2a = ISZERO vb29
    0xb2c: vb2c = ISZERO vb2a
    0xb2d: vb2d(0xb3a) = CONST 
    0xb30: JUMPI vb2d(0xb3a), vb2c

    Begin block 0xb31
    prev=[0xb26], succ=[]
    =================================
    0xb31: vb31 = RETURNDATASIZE 
    0xb32: vb32(0x0) = CONST 
    0xb35: RETURNDATACOPY vb32(0x0), vb32(0x0), vb31
    0xb36: vb36 = RETURNDATASIZE 
    0xb37: vb37(0x0) = CONST 
    0xb39: REVERT vb37(0x0), vb36

    Begin block 0xb3a
    prev=[0xb26], succ=[0xb4c, 0xb50]
    =================================
    0xb3f: vb3f(0x40) = CONST 
    0xb41: vb41 = MLOAD vb3f(0x40)
    0xb42: vb42 = RETURNDATASIZE 
    0xb43: vb43(0x20) = CONST 
    0xb46: vb46 = LT vb42, vb43(0x20)
    0xb47: vb47 = ISZERO vb46
    0xb48: vb48(0xb50) = CONST 
    0xb4b: JUMPI vb48(0xb50), vb47

    Begin block 0xb4c
    prev=[0xb3a], succ=[]
    =================================
    0xb4c: vb4c(0x0) = CONST 
    0xb4f: REVERT vb4c(0x0), vb4c(0x0)

    Begin block 0xb50
    prev=[0xb3a], succ=[0x13f38]
    =================================
    0xb52: vb52 = MLOAD vb41
    0xb5a: JUMP v322(0x13f38)

    Begin block 0x13f38
    prev=[0xb50], succ=[]
    =================================
    0x13f39: v13f39(0x40) = CONST 
    0x13f3c: v13f3c = MLOAD v13f39(0x40)
    0x13f3f: MSTORE v13f3c, vb52
    0x13f40: v13f40 = MLOAD v13f39(0x40)
    0x13f44: v13f44 = SUB v13f3c, v13f40
    0x13f45: v13f45(0x20) = CONST 
    0x13f47: v13f47 = ADD v13f45(0x20), v13f44
    0x13f49: RETURN v13f40, v13f47

}

function totalRemaining()() public {
    Begin block 0x33b
    prev=[], succ=[0x343, 0x347]
    =================================
    0x33c: v33c = CALLVALUE 
    0x33e: v33e = ISZERO v33c
    0x33f: v33f(0x347) = CONST 
    0x342: JUMPI v33f(0x347), v33e

    Begin block 0x343
    prev=[0x33b], succ=[]
    =================================
    0x343: v343(0x0) = CONST 
    0x346: REVERT v343(0x0), v343(0x0)

    Begin block 0x347
    prev=[0x33b], succ=[0xb5b]
    =================================
    0x349: v349(0x13f69) = CONST 
    0x34c: v34c(0xb5b) = CONST 
    0x34f: JUMP v34c(0xb5b)

    Begin block 0xb5b
    prev=[0x347], succ=[0x13f69]
    =================================
    0xb5c: vb5c(0x9) = CONST 
    0xb5e: vb5e = SLOAD vb5c(0x9)
    0xb60: JUMP v349(0x13f69)

    Begin block 0x13f69
    prev=[0xb5b], succ=[]
    =================================
    0x13f6a: v13f6a(0x40) = CONST 
    0x13f6d: v13f6d = MLOAD v13f6a(0x40)
    0x13f70: MSTORE v13f6d, vb5e
    0x13f71: v13f71 = MLOAD v13f6a(0x40)
    0x13f75: v13f75 = SUB v13f6d, v13f71
    0x13f76: v13f76(0x20) = CONST 
    0x13f78: v13f78 = ADD v13f76(0x20), v13f75
    0x13f7a: RETURN v13f71, v13f78

}

function allowance(address,address)() public {
    Begin block 0x350
    prev=[], succ=[0x358, 0x35c]
    =================================
    0x351: v351 = CALLVALUE 
    0x353: v353 = ISZERO v351
    0x354: v354(0x35c) = CONST 
    0x357: JUMPI v354(0x35c), v353

    Begin block 0x358
    prev=[0x350], succ=[]
    =================================
    0x358: v358(0x0) = CONST 
    0x35b: REVERT v358(0x0), v358(0x0)

    Begin block 0x35c
    prev=[0x350], succ=[0xb61]
    =================================
    0x35e: v35e(0x13f9a) = CONST 
    0x361: v361(0x1) = CONST 
    0x363: v363(0xa0) = CONST 
    0x365: v365(0x2) = CONST 
    0x367: v367(0x10000000000000000000000000000000000000000) = EXP v365(0x2), v363(0xa0)
    0x368: v368(0xffffffffffffffffffffffffffffffffffffffff) = SUB v367(0x10000000000000000000000000000000000000000), v361(0x1)
    0x369: v369(0x4) = CONST 
    0x36b: v36b = CALLDATALOAD v369(0x4)
    0x36d: v36d = AND v368(0xffffffffffffffffffffffffffffffffffffffff), v36b
    0x36f: v36f(0x24) = CONST 
    0x371: v371 = CALLDATALOAD v36f(0x24)
    0x372: v372 = AND v371, v368(0xffffffffffffffffffffffffffffffffffffffff)
    0x373: v373(0xb61) = CONST 
    0x376: JUMP v373(0xb61)

    Begin block 0xb61
    prev=[0x35c], succ=[0x13f9a]
    =================================
    0xb62: vb62(0x1) = CONST 
    0xb64: vb64(0xa0) = CONST 
    0xb66: vb66(0x2) = CONST 
    0xb68: vb68(0x10000000000000000000000000000000000000000) = EXP vb66(0x2), vb64(0xa0)
    0xb69: vb69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb68(0x10000000000000000000000000000000000000000), vb62(0x1)
    0xb6c: vb6c = AND vb69(0xffffffffffffffffffffffffffffffffffffffff), v36d
    0xb6d: vb6d(0x0) = CONST 
    0xb71: MSTORE vb6d(0x0), vb6c
    0xb72: vb72(0x3) = CONST 
    0xb74: vb74(0x20) = CONST 
    0xb78: MSTORE vb74(0x20), vb72(0x3)
    0xb79: vb79(0x40) = CONST 
    0xb7d: vb7d = SHA3 vb6d(0x0), vb79(0x40)
    0xb81: vb81 = AND vb69(0xffffffffffffffffffffffffffffffffffffffff), v372
    0xb83: MSTORE vb6d(0x0), vb81
    0xb87: MSTORE vb74(0x20), vb7d
    0xb88: vb88 = SHA3 vb6d(0x0), vb79(0x40)
    0xb89: vb89 = SLOAD vb88
    0xb8b: JUMP v35e(0x13f9a)

    Begin block 0x13f9a
    prev=[0xb61], succ=[]
    =================================
    0x13f9b: v13f9b(0x40) = CONST 
    0x13f9e: v13f9e = MLOAD v13f9b(0x40)
    0x13fa1: MSTORE v13f9e, vb89
    0x13fa2: v13fa2 = MLOAD v13f9b(0x40)
    0x13fa6: v13fa6 = SUB v13f9e, v13fa2
    0x13fa7: v13fa7(0x20) = CONST 
    0x13fa9: v13fa9 = ADD v13fa7(0x20), v13fa6
    0x13fab: RETURN v13fa2, v13fa9

}

function withdrawForeignTokens(address)() public {
    Begin block 0x377
    prev=[], succ=[0x37f, 0x383]
    =================================
    0x378: v378 = CALLVALUE 
    0x37a: v37a = ISZERO v378
    0x37b: v37b(0x383) = CONST 
    0x37e: JUMPI v37b(0x383), v37a

    Begin block 0x37f
    prev=[0x377], succ=[]
    =================================
    0x37f: v37f(0x0) = CONST 
    0x382: REVERT v37f(0x0), v37f(0x0)

    Begin block 0x383
    prev=[0x377], succ=[0xb8c]
    =================================
    0x385: v385(0x13fcb) = CONST 
    0x388: v388(0x1) = CONST 
    0x38a: v38a(0xa0) = CONST 
    0x38c: v38c(0x2) = CONST 
    0x38e: v38e(0x10000000000000000000000000000000000000000) = EXP v38c(0x2), v38a(0xa0)
    0x38f: v38f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38e(0x10000000000000000000000000000000000000000), v388(0x1)
    0x390: v390(0x4) = CONST 
    0x392: v392 = CALLDATALOAD v390(0x4)
    0x393: v393 = AND v392, v38f(0xffffffffffffffffffffffffffffffffffffffff)
    0x394: v394(0xb8c) = CONST 
    0x397: JUMP v394(0xb8c)

    Begin block 0xb8c
    prev=[0x383], succ=[0xba6, 0xbaa]
    =================================
    0xb8d: vb8d(0x1) = CONST 
    0xb8f: vb8f = SLOAD vb8d(0x1)
    0xb90: vb90(0x0) = CONST 
    0xb97: vb97(0x1) = CONST 
    0xb99: vb99(0xa0) = CONST 
    0xb9b: vb9b(0x2) = CONST 
    0xb9d: vb9d(0x10000000000000000000000000000000000000000) = EXP vb9b(0x2), vb99(0xa0)
    0xb9e: vb9e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9d(0x10000000000000000000000000000000000000000), vb97(0x1)
    0xb9f: vb9f = AND vb9e(0xffffffffffffffffffffffffffffffffffffffff), vb8f
    0xba0: vba0 = CALLER 
    0xba1: vba1 = EQ vba0, vb9f
    0xba2: vba2(0xbaa) = CONST 
    0xba5: JUMPI vba2(0xbaa), vba1

    Begin block 0xba6
    prev=[0xb8c], succ=[]
    =================================
    0xba6: vba6(0x0) = CONST 
    0xba9: REVERT vba6(0x0), vba6(0x0)

    Begin block 0xbaa
    prev=[0xb8c], succ=[0xc0a, 0xc0e]
    =================================
    0xbab: vbab(0x40) = CONST 
    0xbae: vbae = MLOAD vbab(0x40)
    0xbaf: vbaf(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0xbd1: MSTORE vbae, vbaf(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xbd2: vbd2 = ADDRESS 
    0xbd3: vbd3(0x4) = CONST 
    0xbd6: vbd6 = ADD vbae, vbd3(0x4)
    0xbd7: MSTORE vbd6, vbd2
    0xbd9: vbd9 = MLOAD vbab(0x40)
    0xbdd: vbdd(0x1) = CONST 
    0xbdf: vbdf(0xa0) = CONST 
    0xbe1: vbe1(0x2) = CONST 
    0xbe3: vbe3(0x10000000000000000000000000000000000000000) = EXP vbe1(0x2), vbdf(0xa0)
    0xbe4: vbe4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe3(0x10000000000000000000000000000000000000000), vbdd(0x1)
    0xbe6: vbe6 = AND v393, vbe4(0xffffffffffffffffffffffffffffffffffffffff)
    0xbe8: vbe8(0x70a08231) = CONST 
    0xbee: vbee(0x24) = CONST 
    0xbf2: vbf2 = ADD vbae, vbee(0x24)
    0xbf4: vbf4(0x20) = CONST 
    0xbfb: vbfb = SUB vbae, vbd9
    0xbfc: vbfc = ADD vbfb, vbee(0x24)
    0xbfe: vbfe(0x0) = CONST 
    0xc02: vc02 = EXTCODESIZE vbe6
    0xc03: vc03 = ISZERO vc02
    0xc05: vc05 = ISZERO vc03
    0xc06: vc06(0xc0e) = CONST 
    0xc09: JUMPI vc06(0xc0e), vc05

    Begin block 0xc0a
    prev=[0xbaa], succ=[]
    =================================
    0xc0a: vc0a(0x0) = CONST 
    0xc0d: REVERT vc0a(0x0), vc0a(0x0)

    Begin block 0xc0e
    prev=[0xbaa], succ=[0xc19, 0xc22]
    =================================
    0xc10: vc10 = GAS 
    0xc11: vc11 = CALL vc10, vbe6, vbfe(0x0), vbd9, vbfc, vbd9, vbf4(0x20)
    0xc12: vc12 = ISZERO vc11
    0xc14: vc14 = ISZERO vc12
    0xc15: vc15(0xc22) = CONST 
    0xc18: JUMPI vc15(0xc22), vc14

    Begin block 0xc19
    prev=[0xc0e], succ=[]
    =================================
    0xc19: vc19 = RETURNDATASIZE 
    0xc1a: vc1a(0x0) = CONST 
    0xc1d: RETURNDATACOPY vc1a(0x0), vc1a(0x0), vc19
    0xc1e: vc1e = RETURNDATASIZE 
    0xc1f: vc1f(0x0) = CONST 
    0xc21: REVERT vc1f(0x0), vc1e

    Begin block 0xc22
    prev=[0xc0e], succ=[0xc34, 0xc38]
    =================================
    0xc27: vc27(0x40) = CONST 
    0xc29: vc29 = MLOAD vc27(0x40)
    0xc2a: vc2a = RETURNDATASIZE 
    0xc2b: vc2b(0x20) = CONST 
    0xc2e: vc2e = LT vc2a, vc2b(0x20)
    0xc2f: vc2f = ISZERO vc2e
    0xc30: vc30(0xc38) = CONST 
    0xc33: JUMPI vc30(0xc38), vc2f

    Begin block 0xc34
    prev=[0xc22], succ=[]
    =================================
    0xc34: vc34(0x0) = CONST 
    0xc37: REVERT vc34(0x0), vc34(0x0)

    Begin block 0xc38
    prev=[0xc22], succ=[0xca8, 0xcac]
    =================================
    0xc3a: vc3a = MLOAD vc29
    0xc3b: vc3b(0x1) = CONST 
    0xc3d: vc3d = SLOAD vc3b(0x1)
    0xc3e: vc3e(0x40) = CONST 
    0xc41: vc41 = MLOAD vc3e(0x40)
    0xc42: vc42(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0xc64: MSTORE vc41, vc42(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xc65: vc65(0x1) = CONST 
    0xc67: vc67(0xa0) = CONST 
    0xc69: vc69(0x2) = CONST 
    0xc6b: vc6b(0x10000000000000000000000000000000000000000) = EXP vc69(0x2), vc67(0xa0)
    0xc6c: vc6c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc6b(0x10000000000000000000000000000000000000000), vc65(0x1)
    0xc6f: vc6f = AND vc6c(0xffffffffffffffffffffffffffffffffffffffff), vc3d
    0xc70: vc70(0x4) = CONST 
    0xc73: vc73 = ADD vc41, vc70(0x4)
    0xc74: MSTORE vc73, vc6f
    0xc75: vc75(0x24) = CONST 
    0xc78: vc78 = ADD vc41, vc75(0x24)
    0xc7b: MSTORE vc78, vc3a
    0xc7d: vc7d = MLOAD vc3e(0x40)
    0xc83: vc83 = AND v393, vc6c(0xffffffffffffffffffffffffffffffffffffffff)
    0xc85: vc85(0xa9059cbb) = CONST 
    0xc8b: vc8b(0x44) = CONST 
    0xc8f: vc8f = ADD vc41, vc8b(0x44)
    0xc91: vc91(0x20) = CONST 
    0xc99: vc99 = SUB vc41, vc7d
    0xc9a: vc9a = ADD vc99, vc8b(0x44)
    0xc9c: vc9c(0x0) = CONST 
    0xca0: vca0 = EXTCODESIZE vc83
    0xca1: vca1 = ISZERO vca0
    0xca3: vca3 = ISZERO vca1
    0xca4: vca4(0xcac) = CONST 
    0xca7: JUMPI vca4(0xcac), vca3

    Begin block 0xca8
    prev=[0xc38], succ=[]
    =================================
    0xca8: vca8(0x0) = CONST 
    0xcab: REVERT vca8(0x0), vca8(0x0)

    Begin block 0xcac
    prev=[0xc38], succ=[0xcb7, 0xcc0]
    =================================
    0xcae: vcae = GAS 
    0xcaf: vcaf = CALL vcae, vc83, vc9c(0x0), vc7d, vc9a, vc7d, vc91(0x20)
    0xcb0: vcb0 = ISZERO vcaf
    0xcb2: vcb2 = ISZERO vcb0
    0xcb3: vcb3(0xcc0) = CONST 
    0xcb6: JUMPI vcb3(0xcc0), vcb2

    Begin block 0xcb7
    prev=[0xcac], succ=[]
    =================================
    0xcb7: vcb7 = RETURNDATASIZE 
    0xcb8: vcb8(0x0) = CONST 
    0xcbb: RETURNDATACOPY vcb8(0x0), vcb8(0x0), vcb7
    0xcbc: vcbc = RETURNDATASIZE 
    0xcbd: vcbd(0x0) = CONST 
    0xcbf: REVERT vcbd(0x0), vcbc

    Begin block 0xcc0
    prev=[0xcac], succ=[0xcd2, 0xcd6]
    =================================
    0xcc5: vcc5(0x40) = CONST 
    0xcc7: vcc7 = MLOAD vcc5(0x40)
    0xcc8: vcc8 = RETURNDATASIZE 
    0xcc9: vcc9(0x20) = CONST 
    0xccc: vccc = LT vcc8, vcc9(0x20)
    0xccd: vccd = ISZERO vccc
    0xcce: vcce(0xcd6) = CONST 
    0xcd1: JUMPI vcce(0xcd6), vccd

    Begin block 0xcd2
    prev=[0xcc0], succ=[]
    =================================
    0xcd2: vcd2(0x0) = CONST 
    0xcd5: REVERT vcd2(0x0), vcd2(0x0)

    Begin block 0xcd6
    prev=[0xcc0], succ=[0x13fcb]
    =================================
    0xcd8: vcd8 = MLOAD vcc7
    0xcdf: JUMP v385(0x13fcb)

    Begin block 0x13fcb
    prev=[0xcd6], succ=[]
    =================================
    0x13fcc: v13fcc(0x40) = CONST 
    0x13fcf: v13fcf = MLOAD v13fcc(0x40)
    0x13fd1: v13fd1 = ISZERO vcd8
    0x13fd2: v13fd2 = ISZERO v13fd1
    0x13fd4: MSTORE v13fcf, v13fd2
    0x13fd5: v13fd5 = MLOAD v13fcc(0x40)
    0x13fd9: v13fd9 = SUB v13fcf, v13fd5
    0x13fda: v13fda(0x20) = CONST 
    0x13fdc: v13fdc = ADD v13fda(0x20), v13fd9
    0x13fde: RETURN v13fd5, v13fdc

}

function totalDistributed()() public {
    Begin block 0x398
    prev=[], succ=[0x3a0, 0x3a4]
    =================================
    0x399: v399 = CALLVALUE 
    0x39b: v39b = ISZERO v399
    0x39c: v39c(0x3a4) = CONST 
    0x39f: JUMPI v39c(0x3a4), v39b

    Begin block 0x3a0
    prev=[0x398], succ=[]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a3: REVERT v3a0(0x0), v3a0(0x0)

    Begin block 0x3a4
    prev=[0x398], succ=[0xce0]
    =================================
    0x3a6: v3a6(0x13ffe) = CONST 
    0x3a9: v3a9(0xce0) = CONST 
    0x3ac: JUMP v3a9(0xce0)

    Begin block 0xce0
    prev=[0x3a4], succ=[0x13ffe]
    =================================
    0xce1: vce1(0x8) = CONST 
    0xce3: vce3 = SLOAD vce1(0x8)
    0xce5: JUMP v3a6(0x13ffe)

    Begin block 0x13ffe
    prev=[0xce0], succ=[]
    =================================
    0x13fff: v13fff(0x40) = CONST 
    0x14002: v14002 = MLOAD v13fff(0x40)
    0x14005: MSTORE v14002, vce3
    0x14006: v14006 = MLOAD v13fff(0x40)
    0x1400a: v1400a = SUB v14002, v14006
    0x1400b: v1400b(0x20) = CONST 
    0x1400d: v1400d = ADD v1400b(0x20), v1400a
    0x1400f: RETURN v14006, v1400d

}

function transferOwnership(address)() public {
    Begin block 0x3ad
    prev=[], succ=[0x3b5, 0x3b9]
    =================================
    0x3ae: v3ae = CALLVALUE 
    0x3b0: v3b0 = ISZERO v3ae
    0x3b1: v3b1(0x3b9) = CONST 
    0x3b4: JUMPI v3b1(0x3b9), v3b0

    Begin block 0x3b5
    prev=[0x3ad], succ=[]
    =================================
    0x3b5: v3b5(0x0) = CONST 
    0x3b8: REVERT v3b5(0x0), v3b5(0x0)

    Begin block 0x3b9
    prev=[0x3ad], succ=[0x1402f]
    =================================
    0x3bb: v3bb(0x1402f) = CONST 
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6(0x4) = CONST 
    0x3c8: v3c8 = CALLDATALOAD v3c6(0x4)
    0x3c9: v3c9 = AND v3c8, v3c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ca: v3ca(0xce6) = CONST 
    0x3cd: CALLPRIVATE v3ca(0xce6), v3c9, v3bb(0x1402f)

    Begin block 0x1402f
    prev=[0x3b9], succ=[]
    =================================
    0x14030: STOP 

}

function blacklist(address)() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d1: v3d1 = ISZERO v3cf
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3ce], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3ce], succ=[0xd38]
    =================================
    0x3dc: v3dc(0x14050) = CONST 
    0x3df: v3df(0x1) = CONST 
    0x3e1: v3e1(0xa0) = CONST 
    0x3e3: v3e3(0x2) = CONST 
    0x3e5: v3e5(0x10000000000000000000000000000000000000000) = EXP v3e3(0x2), v3e1(0xa0)
    0x3e6: v3e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e5(0x10000000000000000000000000000000000000000), v3df(0x1)
    0x3e7: v3e7(0x4) = CONST 
    0x3e9: v3e9 = CALLDATALOAD v3e7(0x4)
    0x3ea: v3ea = AND v3e9, v3e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x3eb: v3eb(0xd38) = CONST 
    0x3ee: JUMP v3eb(0xd38)

    Begin block 0xd38
    prev=[0x3da], succ=[0x14050]
    =================================
    0xd39: vd39(0x4) = CONST 
    0xd3b: vd3b(0x20) = CONST 
    0xd3d: MSTORE vd3b(0x20), vd39(0x4)
    0xd3e: vd3e(0x0) = CONST 
    0xd42: MSTORE vd3e(0x0), v3ea
    0xd43: vd43(0x40) = CONST 
    0xd46: vd46 = SHA3 vd3e(0x0), vd43(0x40)
    0xd47: vd47 = SLOAD vd46
    0xd48: vd48(0xff) = CONST 
    0xd4a: vd4a = AND vd48(0xff), vd47
    0xd4c: JUMP v3dc(0x14050)

    Begin block 0x14050
    prev=[0xd38], succ=[]
    =================================
    0x14051: v14051(0x40) = CONST 
    0x14054: v14054 = MLOAD v14051(0x40)
    0x14056: v14056 = ISZERO vd4a
    0x14057: v14057 = ISZERO v14056
    0x14059: MSTORE v14054, v14057
    0x1405a: v1405a = MLOAD v14051(0x40)
    0x1405e: v1405e = SUB v14054, v1405a
    0x1405f: v1405f(0x20) = CONST 
    0x14061: v14061 = ADD v1405f(0x20), v1405e
    0x14063: RETURN v1405a, v14061

}

function 0x4cf(v4cfarg0) private {
    Begin block 0x4cf
    prev=[], succ=[0x50f, 0x14083]
    =================================
    0x4d0: v4d0(0x5) = CONST 
    0x4d3: v4d3 = SLOAD v4d0(0x5)
    0x4d4: v4d4(0x40) = CONST 
    0x4d7: v4d7 = MLOAD v4d4(0x40)
    0x4d8: v4d8(0x20) = CONST 
    0x4da: v4da(0x2) = CONST 
    0x4dc: v4dc(0x1) = CONST 
    0x4df: v4df = AND v4d3, v4dc(0x1)
    0x4e0: v4e0 = ISZERO v4df
    0x4e1: v4e1(0x100) = CONST 
    0x4e4: v4e4 = MUL v4e1(0x100), v4e0
    0x4e5: v4e5(0x0) = CONST 
    0x4e7: v4e7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4e5(0x0)
    0x4e8: v4e8 = ADD v4e7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v4e4
    0x4eb: v4eb = AND v4d3, v4e8
    0x4ef: v4ef = DIV v4eb, v4da(0x2)
    0x4f0: v4f0(0x1f) = CONST 
    0x4f3: v4f3 = ADD v4ef, v4f0(0x1f)
    0x4f6: v4f6 = DIV v4f3, v4d8(0x20)
    0x4f8: v4f8 = MUL v4d8(0x20), v4f6
    0x4fa: v4fa = ADD v4d7, v4f8
    0x4fc: v4fc = ADD v4d8(0x20), v4fa
    0x4ff: MSTORE v4d4(0x40), v4fc
    0x502: MSTORE v4d7, v4ef
    0x506: v506 = ADD v4d7, v4d8(0x20)
    0x50a: v50a = ISZERO v4ef
    0x50b: v50b(0x14083) = CONST 
    0x50e: JUMPI v50b(0x14083), v50a

    Begin block 0x50f
    prev=[0x4cf], succ=[0x517, 0x52a0x4cf]
    =================================
    0x510: v510(0x1f) = CONST 
    0x512: v512 = LT v510(0x1f), v4ef
    0x513: v513(0x52a) = CONST 
    0x516: JUMPI v513(0x52a), v512

    Begin block 0x517
    prev=[0x50f], succ=[0x140aa]
    =================================
    0x517: v517(0x100) = CONST 
    0x51c: v51c = SLOAD v4d0(0x5)
    0x51d: v51d = DIV v51c, v517(0x100)
    0x51e: v51e = MUL v51d, v517(0x100)
    0x520: MSTORE v506, v51e
    0x522: v522(0x20) = CONST 
    0x524: v524 = ADD v522(0x20), v506
    0x526: v526(0x140aa) = CONST 
    0x529: JUMP v526(0x140aa)

    Begin block 0x140aa
    prev=[0x517], succ=[]
    =================================
    0x140b1: RETURNPRIVATE v4cfarg0, v4d7, v4cfarg0

    Begin block 0x52a0x4cf
    prev=[0x50f], succ=[0x5380x4cf]
    =================================
    0x52c0x4cf: v4cf52c = ADD v506, v4ef
    0x52f0x4cf: v4cf52f(0x0) = CONST 
    0x5310x4cf: MSTORE v4cf52f(0x0), v4d0(0x5)
    0x5320x4cf: v4cf532(0x20) = CONST 
    0x5340x4cf: v4cf534(0x0) = CONST 
    0x5360x4cf: v4cf536 = SHA3 v4cf534(0x0), v4cf532(0x20)
    0x4faa0x4cf: v4cf4faa(0x538) = CONST 
    0x4fca0x4cf: JUMP v4cf4faa(0x538)

    Begin block 0x5380x4cf
    prev=[0x5380x4cf, 0x52a0x4cf], succ=[0x54c0x4cf, 0x5380x4cf]
    =================================
    0x5380x4cf_0x0: v5384cf_0 = PHI v506, v4cf544
    0x5380x4cf_0x1: v5384cf_1 = PHI v4cf540, v4cf536
    0x53a0x4cf: v4cf53a = SLOAD v5384cf_1
    0x53c0x4cf: MSTORE v5384cf_0, v4cf53a
    0x53e0x4cf: v4cf53e(0x1) = CONST 
    0x5400x4cf: v4cf540 = ADD v4cf53e(0x1), v5384cf_1
    0x5420x4cf: v4cf542(0x20) = CONST 
    0x5440x4cf: v4cf544 = ADD v4cf542(0x20), v5384cf_0
    0x5470x4cf: v4cf547 = GT v4cf52c, v4cf544
    0x5480x4cf: v4cf548(0x538) = CONST 
    0x54b0x4cf: JUMPI v4cf548(0x538), v4cf547

    Begin block 0x54c0x4cf
    prev=[0x5380x4cf], succ=[0x1421e0x4cf]
    =================================
    0x54e0x4cf: v4cf54e = SUB v4cf544, v4cf52c
    0x54f0x4cf: v4cf54f(0x1f) = CONST 
    0x5510x4cf: v4cf551 = AND v4cf54f(0x1f), v4cf54e
    0x5530x4cf: v4cf553 = ADD v4cf52c, v4cf551
    0x59aa0x4cf: v4cf59aa(0x1421e) = CONST 
    0x59ca0x4cf: JUMP v4cf59aa(0x1421e)

    Begin block 0x1421e0x4cf
    prev=[0x54c0x4cf], succ=[]
    =================================
    0x142250x4cf: RETURNPRIVATE v4cfarg0, v4d7, v4cfarg0

    Begin block 0x14083
    prev=[0x4cf], succ=[]
    =================================
    0x1408a: RETURNPRIVATE v4cfarg0, v4d7, v4cfarg0

}

function 0x55d(v55darg0, v55darg1, v55darg2) private {
    Begin block 0x55d
    prev=[], succ=[0x569, 0x590]
    =================================
    0x55e: v55e(0x0) = CONST 
    0x561: v561 = ISZERO v55darg0
    0x563: v563 = ISZERO v561
    0x565: v565(0x590) = CONST 
    0x568: JUMPI v565(0x590), v561

    Begin block 0x569
    prev=[0x55d], succ=[0x590]
    =================================
    0x56a: v56a = CALLER 
    0x56b: v56b(0x0) = CONST 
    0x56f: MSTORE v56b(0x0), v56a
    0x570: v570(0x3) = CONST 
    0x572: v572(0x20) = CONST 
    0x576: MSTORE v572(0x20), v570(0x3)
    0x577: v577(0x40) = CONST 
    0x57b: v57b = SHA3 v56b(0x0), v577(0x40)
    0x57c: v57c(0x1) = CONST 
    0x57e: v57e(0xa0) = CONST 
    0x580: v580(0x2) = CONST 
    0x582: v582(0x10000000000000000000000000000000000000000) = EXP v580(0x2), v57e(0xa0)
    0x583: v583(0xffffffffffffffffffffffffffffffffffffffff) = SUB v582(0x10000000000000000000000000000000000000000), v57c(0x1)
    0x585: v585 = AND v55darg1, v583(0xffffffffffffffffffffffffffffffffffffffff)
    0x587: MSTORE v56b(0x0), v585
    0x58a: MSTORE v572(0x20), v57b
    0x58c: v58c = SHA3 v56b(0x0), v577(0x40)
    0x58d: v58d = SLOAD v58c
    0x58e: v58e = ISZERO v58d
    0x58f: v58f = ISZERO v58e
    0x63aa: v63aa(0x590) = CONST 
    0x63ca: JUMP v63aa(0x590)

    Begin block 0x590
    prev=[0x55d, 0x569], succ=[0x596, 0x59d]
    =================================
    0x590_0x0: v590_0 = PHI v563, v58f
    0x591: v591 = ISZERO v590_0
    0x592: v592(0x59d) = CONST 
    0x595: JUMPI v592(0x59d), v591

    Begin block 0x596
    prev=[0x590], succ=[0x140d1]
    =================================
    0x597: v597(0x0) = CONST 
    0x599: v599(0x140d1) = CONST 
    0x59c: JUMP v599(0x140d1)

    Begin block 0x140d1
    prev=[0x596], succ=[]
    =================================
    0x140d6: RETURNPRIVATE v55darg2, v597(0x0)

    Begin block 0x59d
    prev=[0x590], succ=[0x141d7]
    =================================
    0x59e: v59e = CALLER 
    0x59f: v59f(0x0) = CONST 
    0x5a3: MSTORE v59f(0x0), v59e
    0x5a4: v5a4(0x3) = CONST 
    0x5a6: v5a6(0x20) = CONST 
    0x5aa: MSTORE v5a6(0x20), v5a4(0x3)
    0x5ab: v5ab(0x40) = CONST 
    0x5af: v5af = SHA3 v59f(0x0), v5ab(0x40)
    0x5b0: v5b0(0x1) = CONST 
    0x5b2: v5b2(0xa0) = CONST 
    0x5b4: v5b4(0x2) = CONST 
    0x5b6: v5b6(0x10000000000000000000000000000000000000000) = EXP v5b4(0x2), v5b2(0xa0)
    0x5b7: v5b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b6(0x10000000000000000000000000000000000000000), v5b0(0x1)
    0x5b9: v5b9 = AND v55darg1, v5b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x5bc: MSTORE v59f(0x0), v5b9
    0x5bf: MSTORE v5a6(0x20), v5af
    0x5c3: v5c3 = SHA3 v59f(0x0), v5ab(0x40)
    0x5c6: SSTORE v5c3, v55darg0
    0x5c8: v5c8 = MLOAD v5ab(0x40)
    0x5cb: MSTORE v5c8, v55darg0
    0x5cd: v5cd = MLOAD v5ab(0x40)
    0x5d1: v5d1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x5f6: v5f6 = SUB v5c8, v5cd
    0x5f9: v5f9 = ADD v5a6(0x20), v5f6
    0x5fb: LOG3 v5cd, v5f9, v5d1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v59e, v5b9
    0x5fd: v5fd(0x1) = CONST 
    0x6daa: v6daa(0x141d7) = CONST 
    0x6dca: JUMP v6daa(0x141d7)

    Begin block 0x141d7
    prev=[0x59d], succ=[]
    =================================
    0x141dc: RETURNPRIVATE v55darg2, v5fd(0x1)

}

function 0x795(v795arg0) private {
    Begin block 0x795
    prev=[], succ=[0x7ab, 0x7af]
    =================================
    0x796: v796(0x1) = CONST 
    0x798: v798 = SLOAD v796(0x1)
    0x799: v799(0x0) = CONST 
    0x79c: v79c(0x1) = CONST 
    0x79e: v79e(0xa0) = CONST 
    0x7a0: v7a0(0x2) = CONST 
    0x7a2: v7a2(0x10000000000000000000000000000000000000000) = EXP v7a0(0x2), v79e(0xa0)
    0x7a3: v7a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a2(0x10000000000000000000000000000000000000000), v79c(0x1)
    0x7a4: v7a4 = AND v7a3(0xffffffffffffffffffffffffffffffffffffffff), v798
    0x7a5: v7a5 = CALLER 
    0x7a6: v7a6 = EQ v7a5, v7a4
    0x7a7: v7a7(0x7af) = CONST 
    0x7aa: JUMPI v7a7(0x7af), v7a6

    Begin block 0x7ab
    prev=[0x795], succ=[]
    =================================
    0x7ab: v7ab(0x0) = CONST 
    0x7ae: REVERT v7ab(0x0), v7ab(0x0)

    Begin block 0x7af
    prev=[0x795], succ=[0x7e2, 0x7eb]
    =================================
    0x7b1: v7b1(0x1) = CONST 
    0x7b3: v7b3 = SLOAD v7b1(0x1)
    0x7b4: v7b4(0x40) = CONST 
    0x7b6: v7b6 = MLOAD v7b4(0x40)
    0x7b7: v7b7 = ADDRESS 
    0x7b8: v7b8 = BALANCE v7b7
    0x7ba: v7ba(0x1) = CONST 
    0x7bc: v7bc(0xa0) = CONST 
    0x7be: v7be(0x2) = CONST 
    0x7c0: v7c0(0x10000000000000000000000000000000000000000) = EXP v7be(0x2), v7bc(0xa0)
    0x7c1: v7c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c0(0x10000000000000000000000000000000000000000), v7ba(0x1)
    0x7c2: v7c2 = AND v7c1(0xffffffffffffffffffffffffffffffffffffffff), v7b3
    0x7c5: v7c5 = ISZERO v7b8
    0x7c6: v7c6(0x8fc) = CONST 
    0x7c9: v7c9 = MUL v7c6(0x8fc), v7c5
    0x7cd: v7cd(0x0) = CONST 
    0x7d5: v7d5 = CALL v7c9, v7c2, v7b8, v7b6, v7cd(0x0), v7b6, v7cd(0x0)
    0x7db: v7db = ISZERO v7d5
    0x7dd: v7dd = ISZERO v7db
    0x7de: v7de(0x7eb) = CONST 
    0x7e1: JUMPI v7de(0x7eb), v7dd

    Begin block 0x7e2
    prev=[0x7af], succ=[]
    =================================
    0x7e2: v7e2 = RETURNDATASIZE 
    0x7e3: v7e3(0x0) = CONST 
    0x7e6: RETURNDATACOPY v7e3(0x0), v7e3(0x0), v7e2
    0x7e7: v7e7 = RETURNDATASIZE 
    0x7e8: v7e8(0x0) = CONST 
    0x7ea: REVERT v7e8(0x0), v7e7

    Begin block 0x7eb
    prev=[0x7af], succ=[]
    =================================
    0x7ee: RETURNPRIVATE v795arg0

}

function 0x8ef(v8efarg0) private {
    Begin block 0x8ef
    prev=[], succ=[0x92f, 0x140f6]
    =================================
    0x8f0: v8f0(0x6) = CONST 
    0x8f3: v8f3 = SLOAD v8f0(0x6)
    0x8f4: v8f4(0x40) = CONST 
    0x8f7: v8f7 = MLOAD v8f4(0x40)
    0x8f8: v8f8(0x20) = CONST 
    0x8fa: v8fa(0x2) = CONST 
    0x8fc: v8fc(0x1) = CONST 
    0x8ff: v8ff = AND v8f3, v8fc(0x1)
    0x900: v900 = ISZERO v8ff
    0x901: v901(0x100) = CONST 
    0x904: v904 = MUL v901(0x100), v900
    0x905: v905(0x0) = CONST 
    0x907: v907(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v905(0x0)
    0x908: v908 = ADD v907(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v904
    0x90b: v90b = AND v8f3, v908
    0x90f: v90f = DIV v90b, v8fa(0x2)
    0x910: v910(0x1f) = CONST 
    0x913: v913 = ADD v90f, v910(0x1f)
    0x916: v916 = DIV v913, v8f8(0x20)
    0x918: v918 = MUL v8f8(0x20), v916
    0x91a: v91a = ADD v8f7, v918
    0x91c: v91c = ADD v8f8(0x20), v91a
    0x91f: MSTORE v8f4(0x40), v91c
    0x922: MSTORE v8f7, v90f
    0x926: v926 = ADD v8f7, v8f8(0x20)
    0x92a: v92a = ISZERO v90f
    0x92b: v92b(0x140f6) = CONST 
    0x92e: JUMPI v92b(0x140f6), v92a

    Begin block 0x92f
    prev=[0x8ef], succ=[0x937, 0x52a0x8ef]
    =================================
    0x930: v930(0x1f) = CONST 
    0x932: v932 = LT v930(0x1f), v90f
    0x933: v933(0x52a) = CONST 
    0x936: JUMPI v933(0x52a), v932

    Begin block 0x937
    prev=[0x92f], succ=[0x1411d]
    =================================
    0x937: v937(0x100) = CONST 
    0x93c: v93c = SLOAD v8f0(0x6)
    0x93d: v93d = DIV v93c, v937(0x100)
    0x93e: v93e = MUL v93d, v937(0x100)
    0x940: MSTORE v926, v93e
    0x942: v942(0x20) = CONST 
    0x944: v944 = ADD v942(0x20), v926
    0x946: v946(0x1411d) = CONST 
    0x949: JUMP v946(0x1411d)

    Begin block 0x1411d
    prev=[0x937], succ=[]
    =================================
    0x14124: RETURNPRIVATE v8efarg0, v8f7, v8efarg0

    Begin block 0x52a0x8ef
    prev=[0x92f], succ=[0x5380x8ef]
    =================================
    0x52c0x8ef: v8ef52c = ADD v926, v90f
    0x52f0x8ef: v8ef52f(0x0) = CONST 
    0x5310x8ef: MSTORE v8ef52f(0x0), v8f0(0x6)
    0x5320x8ef: v8ef532(0x20) = CONST 
    0x5340x8ef: v8ef534(0x0) = CONST 
    0x5360x8ef: v8ef536 = SHA3 v8ef534(0x0), v8ef532(0x20)
    0x4faa0x8ef: v8ef4faa(0x538) = CONST 
    0x4fca0x8ef: JUMP v8ef4faa(0x538)

    Begin block 0x5380x8ef
    prev=[0x52a0x8ef, 0x5380x8ef], succ=[0x5380x8ef, 0x54c0x8ef]
    =================================
    0x5380x8ef_0x0: v5388ef_0 = PHI v926, v8ef544
    0x5380x8ef_0x1: v5388ef_1 = PHI v8ef540, v8ef536
    0x53a0x8ef: v8ef53a = SLOAD v5388ef_1
    0x53c0x8ef: MSTORE v5388ef_0, v8ef53a
    0x53e0x8ef: v8ef53e(0x1) = CONST 
    0x5400x8ef: v8ef540 = ADD v8ef53e(0x1), v5388ef_1
    0x5420x8ef: v8ef542(0x20) = CONST 
    0x5440x8ef: v8ef544 = ADD v8ef542(0x20), v5388ef_0
    0x5470x8ef: v8ef547 = GT v8ef52c, v8ef544
    0x5480x8ef: v8ef548(0x538) = CONST 
    0x54b0x8ef: JUMPI v8ef548(0x538), v8ef547

    Begin block 0x54c0x8ef
    prev=[0x5380x8ef], succ=[0x1421e0x8ef]
    =================================
    0x54e0x8ef: v8ef54e = SUB v8ef544, v8ef52c
    0x54f0x8ef: v8ef54f(0x1f) = CONST 
    0x5510x8ef: v8ef551 = AND v8ef54f(0x1f), v8ef54e
    0x5530x8ef: v8ef553 = ADD v8ef52c, v8ef551
    0x59aa0x8ef: v8ef59aa(0x1421e) = CONST 
    0x59ca0x8ef: JUMP v8ef59aa(0x1421e)

    Begin block 0x1421e0x8ef
    prev=[0x54c0x8ef], succ=[]
    =================================
    0x142250x8ef: RETURNPRIVATE v8efarg0, v8f7, v8efarg0

    Begin block 0x140f6
    prev=[0x8ef], succ=[]
    =================================
    0x140fd: RETURNPRIVATE v8efarg0, v8f7, v8efarg0

}

function 0xce6(vce6arg0, vce6arg1) private {
    Begin block 0xce6
    prev=[], succ=[0xcf9, 0xcfd]
    =================================
    0xce7: vce7(0x1) = CONST 
    0xce9: vce9 = SLOAD vce7(0x1)
    0xcea: vcea(0x1) = CONST 
    0xcec: vcec(0xa0) = CONST 
    0xcee: vcee(0x2) = CONST 
    0xcf0: vcf0(0x10000000000000000000000000000000000000000) = EXP vcee(0x2), vcec(0xa0)
    0xcf1: vcf1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcf0(0x10000000000000000000000000000000000000000), vcea(0x1)
    0xcf2: vcf2 = AND vcf1(0xffffffffffffffffffffffffffffffffffffffff), vce9
    0xcf3: vcf3 = CALLER 
    0xcf4: vcf4 = EQ vcf3, vcf2
    0xcf5: vcf5(0xcfd) = CONST 
    0xcf8: JUMPI vcf5(0xcfd), vcf4

    Begin block 0xcf9
    prev=[0xce6], succ=[]
    =================================
    0xcf9: vcf9(0x0) = CONST 
    0xcfc: REVERT vcf9(0x0), vcf9(0x0)

    Begin block 0xcfd
    prev=[0xce6], succ=[0xd0d, 0x14144]
    =================================
    0xcfe: vcfe(0x1) = CONST 
    0xd00: vd00(0xa0) = CONST 
    0xd02: vd02(0x2) = CONST 
    0xd04: vd04(0x10000000000000000000000000000000000000000) = EXP vd02(0x2), vd00(0xa0)
    0xd05: vd05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd04(0x10000000000000000000000000000000000000000), vcfe(0x1)
    0xd07: vd07 = AND vce6arg0, vd05(0xffffffffffffffffffffffffffffffffffffffff)
    0xd08: vd08 = ISZERO vd07
    0xd09: vd09(0x14144) = CONST 
    0xd0c: JUMPI vd09(0x14144), vd08

    Begin block 0xd0d
    prev=[0xcfd], succ=[0x141fc]
    =================================
    0xd0d: vd0d(0x1) = CONST 
    0xd10: vd10 = SLOAD vd0d(0x1)
    0xd11: vd11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd26: vd26(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd11(0xffffffffffffffffffffffffffffffffffffffff)
    0xd27: vd27 = AND vd26(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd10
    0xd28: vd28(0x1) = CONST 
    0xd2a: vd2a(0xa0) = CONST 
    0xd2c: vd2c(0x2) = CONST 
    0xd2e: vd2e(0x10000000000000000000000000000000000000000) = EXP vd2c(0x2), vd2a(0xa0)
    0xd2f: vd2f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd2e(0x10000000000000000000000000000000000000000), vd28(0x1)
    0xd31: vd31 = AND vce6arg0, vd2f(0xffffffffffffffffffffffffffffffffffffffff)
    0xd32: vd32 = OR vd31, vd27
    0xd34: SSTORE vd0d(0x1), vd32
    0x77aa: v77aa(0x141fc) = CONST 
    0x77ca: JUMP v77aa(0x141fc)

    Begin block 0x141fc
    prev=[0xd0d], succ=[]
    =================================
    0x141fe: RETURNPRIVATE vce6arg1

    Begin block 0x14144
    prev=[0xcfd], succ=[]
    =================================
    0x14146: RETURNPRIVATE vce6arg1

}

function 0xd4d(vd4darg0, vd4darg1, vd4darg2) private {
    Begin block 0xd4d
    prev=[], succ=[0xd5c, 0xd60]
    =================================
    0xd4e: vd4e(0xb) = CONST 
    0xd50: vd50 = SLOAD vd4e(0xb)
    0xd51: vd51(0x0) = CONST 
    0xd54: vd54(0xff) = CONST 
    0xd56: vd56 = AND vd54(0xff), vd50
    0xd57: vd57 = ISZERO vd56
    0xd58: vd58(0xd60) = CONST 
    0xd5b: JUMPI vd58(0xd60), vd57

    Begin block 0xd5c
    prev=[0xd4d], succ=[]
    =================================
    0xd5c: vd5c(0x0) = CONST 
    0xd5f: REVERT vd5c(0x0), vd5c(0x0)

    Begin block 0xd60
    prev=[0xd4d], succ=[0xd73]
    =================================
    0xd61: vd61(0x8) = CONST 
    0xd63: vd63 = SLOAD vd61(0x8)
    0xd64: vd64(0xd73) = CONST 
    0xd69: vd69(0xffffffff) = CONST 
    0xd6e: vd6e(0xea4) = CONST 
    0xd71: vd71(0xea4) = AND vd6e(0xea4), vd69(0xffffffff)
    0xd72: vd72_0 = CALLPRIVATE vd71(0xea4), vd4darg0, vd63, vd64(0xd73)

    Begin block 0xd73
    prev=[0xd60], succ=[0xd89]
    =================================
    0xd74: vd74(0x8) = CONST 
    0xd76: SSTORE vd74(0x8), vd72_0
    0xd77: vd77(0x9) = CONST 
    0xd79: vd79 = SLOAD vd77(0x9)
    0xd7a: vd7a(0xd89) = CONST 
    0xd7f: vd7f(0xffffffff) = CONST 
    0xd84: vd84(0xe92) = CONST 
    0xd87: vd87(0xe92) = AND vd84(0xe92), vd7f(0xffffffff)
    0xd88: vd88_0 = CALLPRIVATE vd87(0xe92), vd4darg0, vd79, vd7a(0xd89)

    Begin block 0xd89
    prev=[0xd73], succ=[0xdb5]
    =================================
    0xd8a: vd8a(0x9) = CONST 
    0xd8c: SSTORE vd8a(0x9), vd88_0
    0xd8d: vd8d(0x1) = CONST 
    0xd8f: vd8f(0xa0) = CONST 
    0xd91: vd91(0x2) = CONST 
    0xd93: vd93(0x10000000000000000000000000000000000000000) = EXP vd91(0x2), vd8f(0xa0)
    0xd94: vd94(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd93(0x10000000000000000000000000000000000000000), vd8d(0x1)
    0xd96: vd96 = AND vd4darg1, vd94(0xffffffffffffffffffffffffffffffffffffffff)
    0xd97: vd97(0x0) = CONST 
    0xd9b: MSTORE vd97(0x0), vd96
    0xd9c: vd9c(0x2) = CONST 
    0xd9e: vd9e(0x20) = CONST 
    0xda0: MSTORE vd9e(0x20), vd9c(0x2)
    0xda1: vda1(0x40) = CONST 
    0xda4: vda4 = SHA3 vd97(0x0), vda1(0x40)
    0xda5: vda5 = SLOAD vda4
    0xda6: vda6(0xdb5) = CONST 
    0xdab: vdab(0xffffffff) = CONST 
    0xdb0: vdb0(0xea4) = CONST 
    0xdb3: vdb3(0xea4) = AND vdb0(0xea4), vdab(0xffffffff)
    0xdb4: vdb4_0 = CALLPRIVATE vdb3(0xea4), vd4darg0, vda5, vda6(0xdb5)

    Begin block 0xdb5
    prev=[0xd89], succ=[0x14166]
    =================================
    0xdb6: vdb6(0x1) = CONST 
    0xdb8: vdb8(0xa0) = CONST 
    0xdba: vdba(0x2) = CONST 
    0xdbc: vdbc(0x10000000000000000000000000000000000000000) = EXP vdba(0x2), vdb8(0xa0)
    0xdbd: vdbd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdbc(0x10000000000000000000000000000000000000000), vdb6(0x1)
    0xdbf: vdbf = AND vd4darg1, vdbd(0xffffffffffffffffffffffffffffffffffffffff)
    0xdc0: vdc0(0x0) = CONST 
    0xdc4: MSTORE vdc0(0x0), vdbf
    0xdc5: vdc5(0x2) = CONST 
    0xdc7: vdc7(0x20) = CONST 
    0xdcb: MSTORE vdc7(0x20), vdc5(0x2)
    0xdcc: vdcc(0x40) = CONST 
    0xdd1: vdd1 = SHA3 vdc0(0x0), vdcc(0x40)
    0xdd5: SSTORE vdd1, vdb4_0
    0xdd7: vdd7 = MLOAD vdcc(0x40)
    0xdda: MSTORE vdd7, vd4darg0
    0xddc: vddc = MLOAD vdcc(0x40)
    0xddf: vddf(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0xe04: ve04 = SUB vdd7, vddc
    0xe05: ve05 = ADD ve04, vdc7(0x20)
    0xe07: LOG2 vddc, ve05, vddf(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), vdbf
    0xe08: ve08(0x40) = CONST 
    0xe0b: ve0b = MLOAD ve08(0x40)
    0xe0e: MSTORE ve0b, vd4darg0
    0xe10: ve10 = MLOAD ve08(0x40)
    0xe11: ve11(0x1) = CONST 
    0xe13: ve13(0xa0) = CONST 
    0xe15: ve15(0x2) = CONST 
    0xe17: ve17(0x10000000000000000000000000000000000000000) = EXP ve15(0x2), ve13(0xa0)
    0xe18: ve18(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve17(0x10000000000000000000000000000000000000000), ve11(0x1)
    0xe1a: ve1a = AND vd4darg1, ve18(0xffffffffffffffffffffffffffffffffffffffff)
    0xe1c: ve1c(0x0) = CONST 
    0xe1f: ve1f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xe43: ve43 = SUB ve0b, ve10
    0xe44: ve44(0x20) = CONST 
    0xe46: ve46 = ADD ve44(0x20), ve43
    0xe48: LOG3 ve10, ve46, ve1f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve1c(0x0), ve1a
    0xe4a: ve4a(0x1) = CONST 
    0xe4c: ve4c(0x14166) = CONST 
    0xe4f: JUMP ve4c(0x14166)

    Begin block 0x14166
    prev=[0xdb5], succ=[]
    =================================
    0x1416b: RETURNPRIVATE vd4darg2, ve4a(0x1)

}

function 0xe67(ve67arg0, ve67arg1, ve67arg2) private {
    Begin block 0xe67
    prev=[], succ=[0xe74, 0xe83]
    =================================
    0xe68: ve68(0x0) = CONST 
    0xe6c: ve6c = MUL ve67arg0, ve67arg1
    0xe6e: ve6e = ISZERO ve67arg1
    0xe70: ve70(0xe83) = CONST 
    0xe73: JUMPI ve70(0xe83), ve6e

    Begin block 0xe74
    prev=[0xe67], succ=[0xe7f, 0xe80]
    =================================
    0xe79: ve79 = ISZERO ve67arg1
    0xe7a: ve7a = ISZERO ve79
    0xe7b: ve7b(0xe80) = CONST 
    0xe7e: JUMPI ve7b(0xe80), ve7a

    Begin block 0xe7f
    prev=[0xe74], succ=[]
    =================================
    0xe7f: THROW 

    Begin block 0xe80
    prev=[0xe74], succ=[0xe83]
    =================================
    0xe81: ve81 = DIV ve6c, ve67arg1
    0xe82: ve82 = EQ ve81, ve67arg0
    0x81aa: v81aa(0xe83) = CONST 
    0x81ca: JUMP v81aa(0xe83)

    Begin block 0xe83
    prev=[0xe67, 0xe80], succ=[0xe8a, 0x1418b]
    =================================
    0xe83_0x0: ve83_0 = PHI ve6e, ve82
    0xe84: ve84 = ISZERO ve83_0
    0xe85: ve85 = ISZERO ve84
    0xe86: ve86(0x1418b) = CONST 
    0xe89: JUMPI ve86(0x1418b), ve85

    Begin block 0xe8a
    prev=[0xe83], succ=[]
    =================================
    0xe8a: THROW 

    Begin block 0x1418b
    prev=[0xe83], succ=[]
    =================================
    0x14191: RETURNPRIVATE ve67arg2, ve6c

}

function 0xe92(ve92arg0, ve92arg1, ve92arg2) private {
    Begin block 0xe92
    prev=[], succ=[0xe9d, 0xe9e]
    =================================
    0xe93: ve93(0x0) = CONST 
    0xe97: ve97 = GT ve92arg0, ve92arg1
    0xe98: ve98 = ISZERO ve97
    0xe99: ve99(0xe9e) = CONST 
    0xe9c: JUMPI ve99(0xe9e), ve98

    Begin block 0xe9d
    prev=[0xe92], succ=[]
    =================================
    0xe9d: THROW 

    Begin block 0xe9e
    prev=[0xe92], succ=[]
    =================================
    0xea1: vea1 = SUB ve92arg1, ve92arg0
    0xea3: RETURNPRIVATE ve92arg2, vea1

}

function 0xea4(vea4arg0, vea4arg1, vea4arg2) private {
    Begin block 0xea4
    prev=[], succ=[0xeb2, 0x141b1]
    =================================
    0xea5: vea5(0x0) = CONST 
    0xea9: vea9 = ADD vea4arg0, vea4arg1
    0xeac: veac = LT vea9, vea4arg1
    0xead: vead = ISZERO veac
    0xeae: veae(0x141b1) = CONST 
    0xeb1: JUMPI veae(0x141b1), vead

    Begin block 0xeb2
    prev=[0xea4], succ=[]
    =================================
    0xeb2: THROW 

    Begin block 0x141b1
    prev=[0xea4], succ=[]
    =================================
    0x141b7: RETURNPRIVATE vea4arg2, vea9

}

