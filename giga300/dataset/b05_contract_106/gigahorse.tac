// ---- Gigahorse recovered facts ----
// Contract: b05_contract_106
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
    prev=[], succ=[0xd, 0x308c4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x22cc4: v22cc4(0x308c4) = CONST 
    0x22ce4: JUMPI v22cc4(0x308c4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x312c4]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x236c4: v236c4(0x312c4) = CONST 
    0x236e4: JUMPI v236c4(0x312c4), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x31cc4]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x240c4: v240c4(0x31cc4) = CONST 
    0x240e4: JUMPI v240c4(0x31cc4), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x326c4]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x24ac4: v24ac4(0x326c4) = CONST 
    0x24ae4: JUMPI v24ac4(0x326c4), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x330c4]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x254c4: v254c4(0x330c4) = CONST 
    0x254e4: JUMPI v254c4(0x330c4), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x33ac4]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x25ec4: v25ec4(0x33ac4) = CONST 
    0x25ee4: JUMPI v25ec4(0x33ac4), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x344c4]
    =================================
    0x6d: v6d(0x3ccfd60b) = CONST 
    0x72: v72 = EQ v6d(0x3ccfd60b), v34
    0x268c4: v268c4(0x344c4) = CONST 
    0x268e4: JUMPI v268c4(0x344c4), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x34ec4]
    =================================
    0x78: v78(0x3fa4f245) = CONST 
    0x7d: v7d = EQ v78(0x3fa4f245), v34
    0x272c4: v272c4(0x34ec4) = CONST 
    0x272e4: JUMPI v272c4(0x34ec4), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x358c4]
    =================================
    0x83: v83(0x42966c68) = CONST 
    0x88: v88 = EQ v83(0x42966c68), v34
    0x27cc4: v27cc4(0x358c4) = CONST 
    0x27ce4: JUMPI v27cc4(0x358c4), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x362c4]
    =================================
    0x8e: v8e(0x70a08231) = CONST 
    0x93: v93 = EQ v8e(0x70a08231), v34
    0x286c4: v286c4(0x362c4) = CONST 
    0x286e4: JUMPI v286c4(0x362c4), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x36cc4]
    =================================
    0x99: v99(0x95d89b41) = CONST 
    0x9e: v9e = EQ v99(0x95d89b41), v34
    0x290c4: v290c4(0x36cc4) = CONST 
    0x290e4: JUMPI v290c4(0x36cc4), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x376c4]
    =================================
    0xa4: va4(0x9b1cbccc) = CONST 
    0xa9: va9 = EQ va4(0x9b1cbccc), v34
    0x29ac4: v29ac4(0x376c4) = CONST 
    0x29ae4: JUMPI v29ac4(0x376c4), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x380c4]
    =================================
    0xaf: vaf(0xa9059cbb) = CONST 
    0xb4: vb4 = EQ vaf(0xa9059cbb), v34
    0x2a4c4: v2a4c4(0x380c4) = CONST 
    0x2a4e4: JUMPI v2a4c4(0x380c4), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x308c4]
    =================================
    0xba: vba(0xaa6ca808) = CONST 
    0xbf: vbf = EQ vba(0xaa6ca808), v34
    0x2aec4: v2aec4(0x308c4) = CONST 
    0x2aee4: JUMPI v2aec4(0x308c4), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x38ac4]
    =================================
    0xc5: vc5(0xc108d542) = CONST 
    0xca: vca = EQ vc5(0xc108d542), v34
    0x2b8c4: v2b8c4(0x38ac4) = CONST 
    0x2b8e4: JUMPI v2b8c4(0x38ac4), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x394c4]
    =================================
    0xd0: vd0(0xc489744b) = CONST 
    0xd5: vd5 = EQ vd0(0xc489744b), v34
    0x2c2c4: v2c2c4(0x394c4) = CONST 
    0x2c2e4: JUMPI v2c2c4(0x394c4), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x39ec4]
    =================================
    0xdb: vdb(0xd8a54360) = CONST 
    0xe0: ve0 = EQ vdb(0xd8a54360), v34
    0x2ccc4: v2ccc4(0x39ec4) = CONST 
    0x2cce4: JUMPI v2ccc4(0x39ec4), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x3a8c4]
    =================================
    0xe6: ve6(0xdd62ed3e) = CONST 
    0xeb: veb = EQ ve6(0xdd62ed3e), v34
    0x2d6c4: v2d6c4(0x3a8c4) = CONST 
    0x2d6e4: JUMPI v2d6c4(0x3a8c4), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x3b2c4]
    =================================
    0xf1: vf1(0xe58fc54c) = CONST 
    0xf6: vf6 = EQ vf1(0xe58fc54c), v34
    0x2e0c4: v2e0c4(0x3b2c4) = CONST 
    0x2e0e4: JUMPI v2e0c4(0x3b2c4), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x3bcc4]
    =================================
    0xfc: vfc(0xefca2eed) = CONST 
    0x101: v101 = EQ vfc(0xefca2eed), v34
    0x2eac4: v2eac4(0x3bcc4) = CONST 
    0x2eae4: JUMPI v2eac4(0x3bcc4), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x3c6c4]
    =================================
    0x107: v107(0xf2fde38b) = CONST 
    0x10c: v10c = EQ v107(0xf2fde38b), v34
    0x2f4c4: v2f4c4(0x3c6c4) = CONST 
    0x2f4e4: JUMPI v2f4c4(0x3c6c4), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x308c4, 0x3d0c4]
    =================================
    0x112: v112(0xf9f92be4) = CONST 
    0x117: v117 = EQ v112(0xf9f92be4), v34
    0x2fec4: v2fec4(0x3d0c4) = CONST 
    0x2fee4: JUMPI v2fec4(0x3d0c4), v117

    Begin block 0x308c4
    prev=[0x0, 0xb9, 0x111], succ=[]
    =================================
    0x308e4: v308e4(0x11c) = CONST 
    0x30904: CALLPRIVATE v308e4(0x11c)

    Begin block 0x3d0c4
    prev=[0x111], succ=[]
    =================================
    0x3d0e4: v3d0e4(0x3ce) = CONST 
    0x3d104: CALLPRIVATE v3d0e4(0x3ce)

    Begin block 0x3c6c4
    prev=[0x106], succ=[]
    =================================
    0x3c6e4: v3c6e4(0x3ad) = CONST 
    0x3c704: CALLPRIVATE v3c6e4(0x3ad)

    Begin block 0x3bcc4
    prev=[0xfb], succ=[]
    =================================
    0x3bce4: v3bce4(0x398) = CONST 
    0x3bd04: CALLPRIVATE v3bce4(0x398)

    Begin block 0x3b2c4
    prev=[0xf0], succ=[]
    =================================
    0x3b2e4: v3b2e4(0x377) = CONST 
    0x3b304: CALLPRIVATE v3b2e4(0x377)

    Begin block 0x3a8c4
    prev=[0xe5], succ=[]
    =================================
    0x3a8e4: v3a8e4(0x350) = CONST 
    0x3a904: CALLPRIVATE v3a8e4(0x350)

    Begin block 0x39ec4
    prev=[0xda], succ=[]
    =================================
    0x39ee4: v39ee4(0x33b) = CONST 
    0x39f04: CALLPRIVATE v39ee4(0x33b)

    Begin block 0x394c4
    prev=[0xcf], succ=[]
    =================================
    0x394e4: v394e4(0x314) = CONST 
    0x39504: CALLPRIVATE v394e4(0x314)

    Begin block 0x38ac4
    prev=[0xc4], succ=[]
    =================================
    0x38ae4: v38ae4(0x2ff) = CONST 
    0x38b04: CALLPRIVATE v38ae4(0x2ff)

    Begin block 0x380c4
    prev=[0xae], succ=[]
    =================================
    0x380e4: v380e4(0x2db) = CONST 
    0x38104: CALLPRIVATE v380e4(0x2db)

    Begin block 0x376c4
    prev=[0xa3], succ=[]
    =================================
    0x376e4: v376e4(0x2c6) = CONST 
    0x37704: CALLPRIVATE v376e4(0x2c6)

    Begin block 0x36cc4
    prev=[0x98], succ=[]
    =================================
    0x36ce4: v36ce4(0x2b1) = CONST 
    0x36d04: CALLPRIVATE v36ce4(0x2b1)

    Begin block 0x362c4
    prev=[0x8d], succ=[]
    =================================
    0x362e4: v362e4(0x290) = CONST 
    0x36304: CALLPRIVATE v362e4(0x290)

    Begin block 0x358c4
    prev=[0x82], succ=[]
    =================================
    0x358e4: v358e4(0x278) = CONST 
    0x35904: CALLPRIVATE v358e4(0x278)

    Begin block 0x34ec4
    prev=[0x77], succ=[]
    =================================
    0x34ee4: v34ee4(0x263) = CONST 
    0x34f04: CALLPRIVATE v34ee4(0x263)

    Begin block 0x344c4
    prev=[0x6c], succ=[]
    =================================
    0x344e4: v344e4(0x24e) = CONST 
    0x34504: CALLPRIVATE v344e4(0x24e)

    Begin block 0x33ac4
    prev=[0x61], succ=[]
    =================================
    0x33ae4: v33ae4(0x239) = CONST 
    0x33b04: CALLPRIVATE v33ae4(0x239)

    Begin block 0x330c4
    prev=[0x56], succ=[]
    =================================
    0x330e4: v330e4(0x20f) = CONST 
    0x33104: CALLPRIVATE v330e4(0x20f)

    Begin block 0x326c4
    prev=[0x4b], succ=[]
    =================================
    0x326e4: v326e4(0x1e8) = CONST 
    0x32704: CALLPRIVATE v326e4(0x1e8)

    Begin block 0x31cc4
    prev=[0x40], succ=[]
    =================================
    0x31ce4: v31ce4(0x1b0) = CONST 
    0x31d04: CALLPRIVATE v31ce4(0x1b0)

    Begin block 0x312c4
    prev=[0xd], succ=[]
    =================================
    0x312e4: v312e4(0x126) = CONST 
    0x31304: CALLPRIVATE v312e4(0x126)

}

function getTokens()() public {
    Begin block 0x11c
    prev=[], succ=[0x3ef]
    =================================
    0x11d: v11d(0xda2c) = CONST 
    0x120: v120(0x3ef) = CONST 
    0x123: JUMP v120(0x3ef)

    Begin block 0x3ef
    prev=[0x11c], succ=[0x400, 0x404]
    =================================
    0x3f0: v3f0(0x9) = CONST 
    0x3f2: v3f2 = SLOAD v3f0(0x9)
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
    0x422: v422(0x7) = CONST 
    0x424: v424 = SLOAD v422(0x7)
    0x425: v425(0x8) = CONST 
    0x427: v427 = SLOAD v425(0x8)
    0x428: v428 = GT v427, v424
    0x429: v429 = ISZERO v428
    0x42a: v42a(0x434) = CONST 
    0x42d: JUMPI v42a(0x434), v429

    Begin block 0x42e
    prev=[0x421], succ=[0x434]
    =================================
    0x42e: v42e(0x7) = CONST 
    0x430: v430 = SLOAD v42e(0x7)
    0x431: v431(0x8) = CONST 
    0x433: SSTORE v431(0x8), v430
    0x30e6: v30e6(0x434) = CONST 
    0x3106: JUMP v30e6(0x434)

    Begin block 0x434
    prev=[0x421, 0x42e], succ=[0x441, 0x445]
    =================================
    0x435: v435(0x7) = CONST 
    0x437: v437 = SLOAD v435(0x7)
    0x438: v438(0x8) = CONST 
    0x43a: v43a = SLOAD v438(0x8)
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
    0x448: v448(0x8) = CONST 
    0x44a: v44a = SLOAD v448(0x8)
    0x44b: v44b = CALLER 
    0x44d: v44d(0x456) = CONST 
    0x452: v452(0xcd2) = CONST 
    0x455: v455_0 = CALLPRIVATE v452(0xcd2), v44a, v44b, v44d(0x456)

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
    0x3ae6: v3ae6(0x484) = CONST 
    0x3b06: JUMP v3ae6(0x484)

    Begin block 0x484
    prev=[0x456, 0x461], succ=[0x490, 0x49d]
    =================================
    0x485: v485(0x5) = CONST 
    0x487: v487 = SLOAD v485(0x5)
    0x488: v488(0x6) = CONST 
    0x48a: v48a = SLOAD v488(0x6)
    0x48b: v48b = LT v48a, v487
    0x48c: v48c(0x49d) = CONST 
    0x48f: JUMPI v48c(0x49d), v48b

    Begin block 0x490
    prev=[0x484], succ=[0x49d]
    =================================
    0x490: v490(0x9) = CONST 
    0x493: v493 = SLOAD v490(0x9)
    0x494: v494(0xff) = CONST 
    0x496: v496(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v494(0xff)
    0x497: v497 = AND v496(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v493
    0x498: v498(0x1) = CONST 
    0x49a: v49a = OR v498(0x1), v497
    0x49c: SSTORE v490(0x9), v49a
    0x44e6: v44e6(0x49d) = CONST 
    0x4506: JUMP v44e6(0x49d)

    Begin block 0x49d
    prev=[0x484, 0x490], succ=[0xdd5]
    =================================
    0x49e: v49e(0x4c8) = CONST 
    0x4a1: v4a1(0x1869f) = CONST 
    0x4a5: v4a5(0x4bc) = CONST 
    0x4a8: v4a8(0x186a0) = CONST 
    0x4ac: v4ac(0x8) = CONST 
    0x4ae: v4ae = SLOAD v4ac(0x8)
    0x4af: v4af(0xdd5) = CONST 
    0x4b5: v4b5(0xffffffff) = CONST 
    0x4ba: v4ba(0xdd5) = AND v4b5(0xffffffff), v4af(0xdd5)
    0x4bb: JUMP v4ba(0xdd5)

    Begin block 0xdd5
    prev=[0x49d], succ=[0xde2, 0xde3]
    =================================
    0xdd6: vdd6(0x0) = CONST 
    0xddc: vddc = ISZERO v4a8(0x186a0)
    0xddd: vddd = ISZERO vddc
    0xdde: vdde(0xde3) = CONST 
    0xde1: JUMPI vdde(0xde3), vddd

    Begin block 0xde2
    prev=[0xdd5], succ=[]
    =================================
    0xde2: THROW 

    Begin block 0xde3
    prev=[0xdd5], succ=[0x4bc]
    =================================
    0xde4: vde4 = DIV v4ae, v4a8(0x186a0)
    0xdeb: JUMP v4a5(0x4bc)

    Begin block 0x4bc
    prev=[0xde3], succ=[0x4c8]
    =================================
    0x4be: v4be(0xffffffff) = CONST 
    0x4c3: v4c3(0xdec) = CONST 
    0x4c6: v4c6(0xdec) = AND v4c3(0xdec), v4be(0xffffffff)
    0x4c7: v4c7_0 = CALLPRIVATE v4c6(0xdec), v4a1(0x1869f), vde4, v49e(0x4c8)

    Begin block 0x4c8
    prev=[0x4bc], succ=[0xda2c]
    =================================
    0x4c9: v4c9(0x8) = CONST 
    0x4cb: SSTORE v4c9(0x8), v4c7_0
    0x4ce: JUMP v11d(0xda2c)

    Begin block 0xda2c
    prev=[0x4c8], succ=[]
    =================================
    0xda2d: STOP 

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
    prev=[0x126], succ=[0x4cf]
    =================================
    0x134: v134(0xda4d) = CONST 
    0x137: v137(0x4cf) = CONST 
    0x13a: JUMP v137(0x4cf)

    Begin block 0x4cf
    prev=[0x132], succ=[0xda4d]
    =================================
    0x4d0: v4d0(0x40) = CONST 
    0x4d3: v4d3 = MLOAD v4d0(0x40)
    0x4d6: v4d6 = ADD v4d0(0x40), v4d3
    0x4d9: MSTORE v4d0(0x40), v4d6
    0x4da: v4da(0xa) = CONST 
    0x4dd: MSTORE v4d3, v4da(0xa)
    0x4de: v4de(0x45746865722d4361736800000000000000000000000000000000000000000000) = CONST 
    0x4ff: v4ff(0x20) = CONST 
    0x502: v502 = ADD v4d3, v4ff(0x20)
    0x503: MSTORE v502, v4de(0x45746865722d4361736800000000000000000000000000000000000000000000)
    0x505: JUMP v134(0xda4d)

    Begin block 0xda4d
    prev=[0x4cf], succ=[0x15d0x126]
    =================================
    0xda4e: vda4e(0x40) = CONST 
    0xda51: vda51 = MLOAD vda4e(0x40)
    0xda52: vda52(0x20) = CONST 
    0xda56: MSTORE vda51, vda52(0x20)
    0xda58: vda58 = MLOAD v4d3
    0xda5b: vda5b = ADD vda51, vda52(0x20)
    0xda5c: MSTORE vda5b, vda58
    0xda5e: vda5e = MLOAD v4d3
    0xda65: vda65 = ADD vda51, vda4e(0x40)
    0xda68: vda68 = ADD v4d3, vda52(0x20)
    0xda6d: vda6d(0x0) = CONST 
    0xf5f8: vf5f8(0x15d) = CONST 
    0xf618: JUMP vf5f8(0x15d)

    Begin block 0x15d0x126
    prev=[0xda4d, 0x1660x126], succ=[0x1750x126, 0x1660x126]
    =================================
    0x15d0x126_0x0: v15d126_0 = PHI vda6d(0x0), v126170
    0x1600x126: v126160 = LT v15d126_0, vda5e
    0x1610x126: v126161 = ISZERO v126160
    0x1620x126: v126162(0x175) = CONST 
    0x1650x126: JUMPI v126162(0x175), v126161

    Begin block 0x1750x126
    prev=[0x15d0x126], succ=[0x1890x126, 0x1a20x126]
    =================================
    0x17e0x126: v12617e = ADD vda5e, vda65
    0x1800x126: v126180(0x1f) = CONST 
    0x1820x126: v126182 = AND v126180(0x1f), vda5e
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
    0x26e60x126: v12626e6(0x1a2) = CONST 
    0x27060x126: JUMP v12626e6(0x1a2)

    Begin block 0x1a20x126
    prev=[0x1750x126, 0x1890x126], succ=[]
    =================================
    0x1a20x126_0x1: v1a2126_1 = PHI v12619f, v12617e
    0x1a80x126: v1261a8(0x40) = CONST 
    0x1aa0x126: v1261aa = MLOAD v1261a8(0x40)
    0x1ad0x126: v1261ad = SUB v1a2126_1, v1261aa
    0x1af0x126: RETURN v1261aa, v1261ad

    Begin block 0x1660x126
    prev=[0x15d0x126], succ=[0x15d0x126]
    =================================
    0x1660x126_0x0: v166126_0 = PHI vda6d(0x0), v126170
    0x1680x126: v126168 = ADD v166126_0, vda68
    0x1690x126: v126169 = MLOAD v126168
    0x16c0x126: v12616c = ADD v166126_0, vda65
    0x16d0x126: MSTORE v12616c, v126169
    0x16e0x126: v12616e(0x20) = CONST 
    0x1700x126: v126170 = ADD v12616e(0x20), v166126_0
    0x1710x126: v126171(0x15d) = CONST 
    0x1740x126: JUMP v126171(0x15d)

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
    prev=[0x1b0], succ=[0xf638]
    =================================
    0x1be: v1be(0xf638) = CONST 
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
    0x1d0: v1d0(0x506) = CONST 
    0x1d3: v1d3_0 = CALLPRIVATE v1d0(0x506), v1cf, v1cc, v1be(0xf638)

    Begin block 0xf638
    prev=[0x1bc], succ=[]
    =================================
    0xf639: vf639(0x40) = CONST 
    0xf63c: vf63c = MLOAD vf639(0x40)
    0xf63e: vf63e = ISZERO v1d3_0
    0xf63f: vf63f = ISZERO vf63e
    0xf641: MSTORE vf63c, vf63f
    0xf642: vf642 = MLOAD vf639(0x40)
    0xf646: vf646 = SUB vf63c, vf642
    0xf647: vf647(0x20) = CONST 
    0xf649: vf649 = ADD vf647(0x20), vf646
    0xf64b: RETURN vf642, vf649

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
    prev=[0x1e8], succ=[0x5ae]
    =================================
    0x1f6: v1f6(0xf66b) = CONST 
    0x1f9: v1f9(0x5ae) = CONST 
    0x1fc: JUMP v1f9(0x5ae)

    Begin block 0x5ae
    prev=[0x1f4], succ=[0xf66b]
    =================================
    0x5af: v5af(0x5) = CONST 
    0x5b1: v5b1 = SLOAD v5af(0x5)
    0x5b3: JUMP v1f6(0xf66b)

    Begin block 0xf66b
    prev=[0x5ae], succ=[]
    =================================
    0xf66c: vf66c(0x40) = CONST 
    0xf66f: vf66f = MLOAD vf66c(0x40)
    0xf672: MSTORE vf66f, v5b1
    0xf673: vf673 = MLOAD vf66c(0x40)
    0xf677: vf677 = SUB vf66f, vf673
    0xf678: vf678(0x20) = CONST 
    0xf67a: vf67a = ADD vf678(0x20), vf677
    0xf67c: RETURN vf673, vf67a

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
    prev=[0x20f], succ=[0x5b4]
    =================================
    0x21d: v21d(0xf69c) = CONST 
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
    0x235: v235(0x5b4) = CONST 
    0x238: JUMP v235(0x5b4)

    Begin block 0x5b4
    prev=[0x21b], succ=[0x5c2, 0x5c3]
    =================================
    0x5b5: v5b5(0x0) = CONST 
    0x5b7: v5b7(0x60) = CONST 
    0x5b9: v5b9(0x64) = CONST 
    0x5bb: v5bb = CALLDATASIZE 
    0x5bc: v5bc = LT v5bb, v5b9(0x64)
    0x5bd: v5bd = ISZERO v5bc
    0x5be: v5be(0x5c3) = CONST 
    0x5c1: JUMPI v5be(0x5c3), v5bd

    Begin block 0x5c2
    prev=[0x5b4], succ=[]
    =================================
    0x5c2: THROW 

    Begin block 0x5c3
    prev=[0x5b4], succ=[0x5d4, 0x5d8]
    =================================
    0x5c4: v5c4(0x1) = CONST 
    0x5c6: v5c6(0xa0) = CONST 
    0x5c8: v5c8(0x2) = CONST 
    0x5ca: v5ca(0x10000000000000000000000000000000000000000) = EXP v5c8(0x2), v5c6(0xa0)
    0x5cb: v5cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ca(0x10000000000000000000000000000000000000000), v5c4(0x1)
    0x5cd: v5cd = AND v231, v5cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ce: v5ce = ISZERO v5cd
    0x5cf: v5cf = ISZERO v5ce
    0x5d0: v5d0(0x5d8) = CONST 
    0x5d3: JUMPI v5d0(0x5d8), v5cf

    Begin block 0x5d4
    prev=[0x5c3], succ=[]
    =================================
    0x5d4: v5d4(0x0) = CONST 
    0x5d7: REVERT v5d4(0x0), v5d4(0x0)

    Begin block 0x5d8
    prev=[0x5c3], succ=[0x5f9, 0x5fd]
    =================================
    0x5d9: v5d9(0x1) = CONST 
    0x5db: v5db(0xa0) = CONST 
    0x5dd: v5dd(0x2) = CONST 
    0x5df: v5df(0x10000000000000000000000000000000000000000) = EXP v5dd(0x2), v5db(0xa0)
    0x5e0: v5e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5df(0x10000000000000000000000000000000000000000), v5d9(0x1)
    0x5e2: v5e2 = AND v22c, v5e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e3: v5e3(0x0) = CONST 
    0x5e7: MSTORE v5e3(0x0), v5e2
    0x5e8: v5e8(0x2) = CONST 
    0x5ea: v5ea(0x20) = CONST 
    0x5ec: MSTORE v5ea(0x20), v5e8(0x2)
    0x5ed: v5ed(0x40) = CONST 
    0x5f0: v5f0 = SHA3 v5e3(0x0), v5ed(0x40)
    0x5f1: v5f1 = SLOAD v5f0
    0x5f3: v5f3 = GT v234, v5f1
    0x5f4: v5f4 = ISZERO v5f3
    0x5f5: v5f5(0x5fd) = CONST 
    0x5f8: JUMPI v5f5(0x5fd), v5f4

    Begin block 0x5f9
    prev=[0x5d8], succ=[]
    =================================
    0x5f9: v5f9(0x0) = CONST 
    0x5fc: REVERT v5f9(0x0), v5f9(0x0)

    Begin block 0x5fd
    prev=[0x5d8], succ=[0x629, 0x62d]
    =================================
    0x5fe: v5fe(0x1) = CONST 
    0x600: v600(0xa0) = CONST 
    0x602: v602(0x2) = CONST 
    0x604: v604(0x10000000000000000000000000000000000000000) = EXP v602(0x2), v600(0xa0)
    0x605: v605(0xffffffffffffffffffffffffffffffffffffffff) = SUB v604(0x10000000000000000000000000000000000000000), v5fe(0x1)
    0x607: v607 = AND v22c, v605(0xffffffffffffffffffffffffffffffffffffffff)
    0x608: v608(0x0) = CONST 
    0x60c: MSTORE v608(0x0), v607
    0x60d: v60d(0x3) = CONST 
    0x60f: v60f(0x20) = CONST 
    0x613: MSTORE v60f(0x20), v60d(0x3)
    0x614: v614(0x40) = CONST 
    0x618: v618 = SHA3 v608(0x0), v614(0x40)
    0x619: v619 = CALLER 
    0x61b: MSTORE v608(0x0), v619
    0x61e: MSTORE v60f(0x20), v618
    0x620: v620 = SHA3 v608(0x0), v614(0x40)
    0x621: v621 = SLOAD v620
    0x623: v623 = GT v234, v621
    0x624: v624 = ISZERO v623
    0x625: v625(0x62d) = CONST 
    0x628: JUMPI v625(0x62d), v624

    Begin block 0x629
    prev=[0x5fd], succ=[]
    =================================
    0x629: v629(0x0) = CONST 
    0x62c: REVERT v629(0x0), v629(0x0)

    Begin block 0x62d
    prev=[0x5fd], succ=[0x656]
    =================================
    0x62e: v62e(0x1) = CONST 
    0x630: v630(0xa0) = CONST 
    0x632: v632(0x2) = CONST 
    0x634: v634(0x10000000000000000000000000000000000000000) = EXP v632(0x2), v630(0xa0)
    0x635: v635(0xffffffffffffffffffffffffffffffffffffffff) = SUB v634(0x10000000000000000000000000000000000000000), v62e(0x1)
    0x637: v637 = AND v22c, v635(0xffffffffffffffffffffffffffffffffffffffff)
    0x638: v638(0x0) = CONST 
    0x63c: MSTORE v638(0x0), v637
    0x63d: v63d(0x2) = CONST 
    0x63f: v63f(0x20) = CONST 
    0x641: MSTORE v63f(0x20), v63d(0x2)
    0x642: v642(0x40) = CONST 
    0x645: v645 = SHA3 v638(0x0), v642(0x40)
    0x646: v646 = SLOAD v645
    0x647: v647(0x656) = CONST 
    0x64c: v64c(0xffffffff) = CONST 
    0x651: v651(0xe17) = CONST 
    0x654: v654(0xe17) = AND v651(0xe17), v64c(0xffffffff)
    0x655: v655_0 = CALLPRIVATE v654(0xe17), v234, v646, v647(0x656)

    Begin block 0x656
    prev=[0x62d], succ=[0x693]
    =================================
    0x657: v657(0x1) = CONST 
    0x659: v659(0xa0) = CONST 
    0x65b: v65b(0x2) = CONST 
    0x65d: v65d(0x10000000000000000000000000000000000000000) = EXP v65b(0x2), v659(0xa0)
    0x65e: v65e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65d(0x10000000000000000000000000000000000000000), v657(0x1)
    0x660: v660 = AND v22c, v65e(0xffffffffffffffffffffffffffffffffffffffff)
    0x661: v661(0x0) = CONST 
    0x665: MSTORE v661(0x0), v660
    0x666: v666(0x2) = CONST 
    0x668: v668(0x20) = CONST 
    0x66c: MSTORE v668(0x20), v666(0x2)
    0x66d: v66d(0x40) = CONST 
    0x671: v671 = SHA3 v661(0x0), v66d(0x40)
    0x675: SSTORE v671, v655_0
    0x676: v676(0x3) = CONST 
    0x679: MSTORE v668(0x20), v676(0x3)
    0x67c: v67c = SHA3 v661(0x0), v66d(0x40)
    0x67d: v67d = CALLER 
    0x67f: MSTORE v661(0x0), v67d
    0x681: MSTORE v668(0x20), v67c
    0x682: v682 = SHA3 v661(0x0), v66d(0x40)
    0x683: v683 = SLOAD v682
    0x684: v684(0x693) = CONST 
    0x689: v689(0xffffffff) = CONST 
    0x68e: v68e(0xe17) = CONST 
    0x691: v691(0xe17) = AND v68e(0xe17), v689(0xffffffff)
    0x692: v692_0 = CALLPRIVATE v691(0xe17), v234, v683, v684(0x693)

    Begin block 0x693
    prev=[0x656], succ=[0x6d7]
    =================================
    0x694: v694(0x1) = CONST 
    0x696: v696(0xa0) = CONST 
    0x698: v698(0x2) = CONST 
    0x69a: v69a(0x10000000000000000000000000000000000000000) = EXP v698(0x2), v696(0xa0)
    0x69b: v69b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69a(0x10000000000000000000000000000000000000000), v694(0x1)
    0x69e: v69e = AND v22c, v69b(0xffffffffffffffffffffffffffffffffffffffff)
    0x69f: v69f(0x0) = CONST 
    0x6a3: MSTORE v69f(0x0), v69e
    0x6a4: v6a4(0x3) = CONST 
    0x6a6: v6a6(0x20) = CONST 
    0x6aa: MSTORE v6a6(0x20), v6a4(0x3)
    0x6ab: v6ab(0x40) = CONST 
    0x6af: v6af = SHA3 v69f(0x0), v6ab(0x40)
    0x6b0: v6b0 = CALLER 
    0x6b2: MSTORE v69f(0x0), v6b0
    0x6b4: MSTORE v6a6(0x20), v6af
    0x6b7: v6b7 = SHA3 v69f(0x0), v6ab(0x40)
    0x6bb: SSTORE v6b7, v692_0
    0x6be: v6be = AND v231, v69b(0xffffffffffffffffffffffffffffffffffffffff)
    0x6c0: MSTORE v69f(0x0), v6be
    0x6c1: v6c1(0x2) = CONST 
    0x6c5: MSTORE v6a6(0x20), v6c1(0x2)
    0x6c6: v6c6 = SHA3 v69f(0x0), v6ab(0x40)
    0x6c7: v6c7 = SLOAD v6c6
    0x6c8: v6c8(0x6d7) = CONST 
    0x6cd: v6cd(0xffffffff) = CONST 
    0x6d2: v6d2(0xe29) = CONST 
    0x6d5: v6d5(0xe29) = AND v6d2(0xe29), v6cd(0xffffffff)
    0x6d6: v6d6_0 = CALLPRIVATE v6d5(0xe29), v234, v6c7, v6c8(0x6d7)

    Begin block 0x6d7
    prev=[0x693], succ=[0xf69c]
    =================================
    0x6d8: v6d8(0x1) = CONST 
    0x6da: v6da(0xa0) = CONST 
    0x6dc: v6dc(0x2) = CONST 
    0x6de: v6de(0x10000000000000000000000000000000000000000) = EXP v6dc(0x2), v6da(0xa0)
    0x6df: v6df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6de(0x10000000000000000000000000000000000000000), v6d8(0x1)
    0x6e2: v6e2 = AND v231, v6df(0xffffffffffffffffffffffffffffffffffffffff)
    0x6e3: v6e3(0x0) = CONST 
    0x6e7: MSTORE v6e3(0x0), v6e2
    0x6e8: v6e8(0x2) = CONST 
    0x6ea: v6ea(0x20) = CONST 
    0x6ee: MSTORE v6ea(0x20), v6e8(0x2)
    0x6ef: v6ef(0x40) = CONST 
    0x6f4: v6f4 = SHA3 v6e3(0x0), v6ef(0x40)
    0x6f8: SSTORE v6f4, v6d6_0
    0x6fa: v6fa = MLOAD v6ef(0x40)
    0x6fd: MSTORE v6fa, v234
    0x6ff: v6ff = MLOAD v6ef(0x40)
    0x704: v704 = AND v22c, v6df(0xffffffffffffffffffffffffffffffffffffffff)
    0x706: v706(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x72b: v72b = SUB v6fa, v6ff
    0x72c: v72c = ADD v72b, v6ea(0x20)
    0x72e: LOG3 v6ff, v72c, v706(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v704, v6e2
    0x730: v730(0x1) = CONST 
    0x738: JUMP v21d(0xf69c)

    Begin block 0xf69c
    prev=[0x6d7], succ=[]
    =================================
    0xf69d: vf69d(0x40) = CONST 
    0xf6a0: vf6a0 = MLOAD vf69d(0x40)
    0xf6a2: vf6a2 = ISZERO v730(0x1)
    0xf6a3: vf6a3 = ISZERO vf6a2
    0xf6a5: MSTORE vf6a0, vf6a3
    0xf6a6: vf6a6 = MLOAD vf69d(0x40)
    0xf6aa: vf6aa = SUB vf6a0, vf6a6
    0xf6ab: vf6ab(0x20) = CONST 
    0xf6ad: vf6ad = ADD vf6ab(0x20), vf6aa
    0xf6af: RETURN vf6a6, vf6ad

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
    prev=[0x239], succ=[0x739]
    =================================
    0x247: v247(0xf6cf) = CONST 
    0x24a: v24a(0x739) = CONST 
    0x24d: JUMP v24a(0x739)

    Begin block 0x739
    prev=[0x245], succ=[0xf6cf]
    =================================
    0x73a: v73a(0x12) = CONST 
    0x73d: JUMP v247(0xf6cf)

    Begin block 0xf6cf
    prev=[0x739], succ=[]
    =================================
    0xf6d0: vf6d0(0x40) = CONST 
    0xf6d3: vf6d3 = MLOAD vf6d0(0x40)
    0xf6d6: MSTORE vf6d3, v73a(0x12)
    0xf6d7: vf6d7 = MLOAD vf6d0(0x40)
    0xf6db: vf6db = SUB vf6d3, vf6d7
    0xf6dc: vf6dc(0x20) = CONST 
    0xf6de: vf6de = ADD vf6dc(0x20), vf6db
    0xf6e0: RETURN vf6d7, vf6de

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
    prev=[0x24e], succ=[0xf700]
    =================================
    0x25c: v25c(0xf700) = CONST 
    0x25f: v25f(0x73e) = CONST 
    0x262: CALLPRIVATE v25f(0x73e), v25c(0xf700)

    Begin block 0xf700
    prev=[0x25a], succ=[]
    =================================
    0xf701: STOP 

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
    prev=[0x263], succ=[0x798]
    =================================
    0x271: v271(0xf721) = CONST 
    0x274: v274(0x798) = CONST 
    0x277: JUMP v274(0x798)

    Begin block 0x798
    prev=[0x26f], succ=[0xf721]
    =================================
    0x799: v799(0x8) = CONST 
    0x79b: v79b = SLOAD v799(0x8)
    0x79d: JUMP v271(0xf721)

    Begin block 0xf721
    prev=[0x798], succ=[]
    =================================
    0xf722: vf722(0x40) = CONST 
    0xf725: vf725 = MLOAD vf722(0x40)
    0xf728: MSTORE vf725, v79b
    0xf729: vf729 = MLOAD vf722(0x40)
    0xf72d: vf72d = SUB vf725, vf729
    0xf72e: vf72e(0x20) = CONST 
    0xf730: vf730 = ADD vf72e(0x20), vf72d
    0xf732: RETURN vf729, vf730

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
    prev=[0x278], succ=[0x79e]
    =================================
    0x286: v286(0xf752) = CONST 
    0x289: v289(0x4) = CONST 
    0x28b: v28b = CALLDATALOAD v289(0x4)
    0x28c: v28c(0x79e) = CONST 
    0x28f: JUMP v28c(0x79e)

    Begin block 0x79e
    prev=[0x284], succ=[0x7b4, 0x7b8]
    =================================
    0x79f: v79f(0x1) = CONST 
    0x7a1: v7a1 = SLOAD v79f(0x1)
    0x7a2: v7a2(0x0) = CONST 
    0x7a5: v7a5(0x1) = CONST 
    0x7a7: v7a7(0xa0) = CONST 
    0x7a9: v7a9(0x2) = CONST 
    0x7ab: v7ab(0x10000000000000000000000000000000000000000) = EXP v7a9(0x2), v7a7(0xa0)
    0x7ac: v7ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ab(0x10000000000000000000000000000000000000000), v7a5(0x1)
    0x7ad: v7ad = AND v7ac(0xffffffffffffffffffffffffffffffffffffffff), v7a1
    0x7ae: v7ae = CALLER 
    0x7af: v7af = EQ v7ae, v7ad
    0x7b0: v7b0(0x7b8) = CONST 
    0x7b3: JUMPI v7b0(0x7b8), v7af

    Begin block 0x7b4
    prev=[0x79e], succ=[]
    =================================
    0x7b4: v7b4(0x0) = CONST 
    0x7b7: REVERT v7b4(0x0), v7b4(0x0)

    Begin block 0x7b8
    prev=[0x79e], succ=[0x7d0, 0x7d4]
    =================================
    0x7b9: v7b9 = CALLER 
    0x7ba: v7ba(0x0) = CONST 
    0x7be: MSTORE v7ba(0x0), v7b9
    0x7bf: v7bf(0x2) = CONST 
    0x7c1: v7c1(0x20) = CONST 
    0x7c3: MSTORE v7c1(0x20), v7bf(0x2)
    0x7c4: v7c4(0x40) = CONST 
    0x7c7: v7c7 = SHA3 v7ba(0x0), v7c4(0x40)
    0x7c8: v7c8 = SLOAD v7c7
    0x7ca: v7ca = GT v28b, v7c8
    0x7cb: v7cb = ISZERO v7ca
    0x7cc: v7cc(0x7d4) = CONST 
    0x7cf: JUMPI v7cc(0x7d4), v7cb

    Begin block 0x7d0
    prev=[0x7b8], succ=[]
    =================================
    0x7d0: v7d0(0x0) = CONST 
    0x7d3: REVERT v7d0(0x0), v7d0(0x0)

    Begin block 0x7d4
    prev=[0x7b8], succ=[0x7f5]
    =================================
    0x7d6: v7d6 = CALLER 
    0x7d7: v7d7(0x0) = CONST 
    0x7db: MSTORE v7d7(0x0), v7d6
    0x7dc: v7dc(0x2) = CONST 
    0x7de: v7de(0x20) = CONST 
    0x7e0: MSTORE v7de(0x20), v7dc(0x2)
    0x7e1: v7e1(0x40) = CONST 
    0x7e4: v7e4 = SHA3 v7d7(0x0), v7e1(0x40)
    0x7e5: v7e5 = SLOAD v7e4
    0x7e6: v7e6(0x7f5) = CONST 
    0x7eb: v7eb(0xffffffff) = CONST 
    0x7f0: v7f0(0xe17) = CONST 
    0x7f3: v7f3(0xe17) = AND v7f0(0xe17), v7eb(0xffffffff)
    0x7f4: v7f4_0 = CALLPRIVATE v7f3(0xe17), v28b, v7e5, v7e6(0x7f5)

    Begin block 0x7f5
    prev=[0x7d4], succ=[0x821]
    =================================
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8(0xa0) = CONST 
    0x7fa: v7fa(0x2) = CONST 
    0x7fc: v7fc(0x10000000000000000000000000000000000000000) = EXP v7fa(0x2), v7f8(0xa0)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fc(0x10000000000000000000000000000000000000000), v7f6(0x1)
    0x7ff: v7ff = AND v7d6, v7fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x800: v800(0x0) = CONST 
    0x804: MSTORE v800(0x0), v7ff
    0x805: v805(0x2) = CONST 
    0x807: v807(0x20) = CONST 
    0x809: MSTORE v807(0x20), v805(0x2)
    0x80a: v80a(0x40) = CONST 
    0x80d: v80d = SHA3 v800(0x0), v80a(0x40)
    0x80e: SSTORE v80d, v7f4_0
    0x80f: v80f(0x5) = CONST 
    0x811: v811 = SLOAD v80f(0x5)
    0x812: v812(0x821) = CONST 
    0x817: v817(0xffffffff) = CONST 
    0x81c: v81c(0xe17) = CONST 
    0x81f: v81f(0xe17) = AND v81c(0xe17), v817(0xffffffff)
    0x820: v820_0 = CALLPRIVATE v81f(0xe17), v28b, v811, v812(0x821)

    Begin block 0x821
    prev=[0x7f5], succ=[0x837]
    =================================
    0x822: v822(0x5) = CONST 
    0x824: SSTORE v822(0x5), v820_0
    0x825: v825(0x6) = CONST 
    0x827: v827 = SLOAD v825(0x6)
    0x828: v828(0x837) = CONST 
    0x82d: v82d(0xffffffff) = CONST 
    0x832: v832(0xe17) = CONST 
    0x835: v835(0xe17) = AND v832(0xe17), v82d(0xffffffff)
    0x836: v836_0 = CALLPRIVATE v835(0xe17), v28b, v827, v828(0x837)

    Begin block 0x837
    prev=[0x821], succ=[0xf752]
    =================================
    0x838: v838(0x6) = CONST 
    0x83a: SSTORE v838(0x6), v836_0
    0x83b: v83b(0x40) = CONST 
    0x83e: v83e = MLOAD v83b(0x40)
    0x841: MSTORE v83e, v28b
    0x843: v843 = MLOAD v83b(0x40)
    0x844: v844(0x1) = CONST 
    0x846: v846(0xa0) = CONST 
    0x848: v848(0x2) = CONST 
    0x84a: v84a(0x10000000000000000000000000000000000000000) = EXP v848(0x2), v846(0xa0)
    0x84b: v84b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84a(0x10000000000000000000000000000000000000000), v844(0x1)
    0x84d: v84d = AND v7d6, v84b(0xffffffffffffffffffffffffffffffffffffffff)
    0x84f: v84f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x874: v874 = SUB v83e, v843
    0x875: v875(0x20) = CONST 
    0x877: v877 = ADD v875(0x20), v874
    0x879: LOG2 v843, v877, v84f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v84d
    0x87c: JUMP v286(0xf752)

    Begin block 0xf752
    prev=[0x837], succ=[]
    =================================
    0xf753: STOP 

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
    prev=[0x290], succ=[0x87d]
    =================================
    0x29e: v29e(0xf773) = CONST 
    0x2a1: v2a1(0x1) = CONST 
    0x2a3: v2a3(0xa0) = CONST 
    0x2a5: v2a5(0x2) = CONST 
    0x2a7: v2a7(0x10000000000000000000000000000000000000000) = EXP v2a5(0x2), v2a3(0xa0)
    0x2a8: v2a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a7(0x10000000000000000000000000000000000000000), v2a1(0x1)
    0x2a9: v2a9(0x4) = CONST 
    0x2ab: v2ab = CALLDATALOAD v2a9(0x4)
    0x2ac: v2ac = AND v2ab, v2a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ad: v2ad(0x87d) = CONST 
    0x2b0: JUMP v2ad(0x87d)

    Begin block 0x87d
    prev=[0x29c], succ=[0xf773]
    =================================
    0x87e: v87e(0x1) = CONST 
    0x880: v880(0xa0) = CONST 
    0x882: v882(0x2) = CONST 
    0x884: v884(0x10000000000000000000000000000000000000000) = EXP v882(0x2), v880(0xa0)
    0x885: v885(0xffffffffffffffffffffffffffffffffffffffff) = SUB v884(0x10000000000000000000000000000000000000000), v87e(0x1)
    0x886: v886 = AND v885(0xffffffffffffffffffffffffffffffffffffffff), v2ac
    0x887: v887(0x0) = CONST 
    0x88b: MSTORE v887(0x0), v886
    0x88c: v88c(0x2) = CONST 
    0x88e: v88e(0x20) = CONST 
    0x890: MSTORE v88e(0x20), v88c(0x2)
    0x891: v891(0x40) = CONST 
    0x894: v894 = SHA3 v887(0x0), v891(0x40)
    0x895: v895 = SLOAD v894
    0x897: JUMP v29e(0xf773)

    Begin block 0xf773
    prev=[0x87d], succ=[]
    =================================
    0xf774: vf774(0x40) = CONST 
    0xf777: vf777 = MLOAD vf774(0x40)
    0xf77a: MSTORE vf777, v895
    0xf77b: vf77b = MLOAD vf774(0x40)
    0xf77f: vf77f = SUB vf777, vf77b
    0xf780: vf780(0x20) = CONST 
    0xf782: vf782 = ADD vf780(0x20), vf77f
    0xf784: RETURN vf77b, vf782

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
    prev=[0x2b1], succ=[0x898]
    =================================
    0x2bf: v2bf(0xf7a4) = CONST 
    0x2c2: v2c2(0x898) = CONST 
    0x2c5: JUMP v2c2(0x898)

    Begin block 0x898
    prev=[0x2bd], succ=[0xf7a4]
    =================================
    0x899: v899(0x40) = CONST 
    0x89c: v89c = MLOAD v899(0x40)
    0x89f: v89f = ADD v899(0x40), v89c
    0x8a2: MSTORE v899(0x40), v89f
    0x8a3: v8a3(0x6) = CONST 
    0x8a6: MSTORE v89c, v8a3(0x6)
    0x8a7: v8a7(0x452d436173680000000000000000000000000000000000000000000000000000) = CONST 
    0x8c8: v8c8(0x20) = CONST 
    0x8cb: v8cb = ADD v89c, v8c8(0x20)
    0x8cc: MSTORE v8cb, v8a7(0x452d436173680000000000000000000000000000000000000000000000000000)
    0x8ce: JUMP v2bf(0xf7a4)

    Begin block 0xf7a4
    prev=[0x898], succ=[0x15d0x2b1]
    =================================
    0xf7a5: vf7a5(0x40) = CONST 
    0xf7a8: vf7a8 = MLOAD vf7a5(0x40)
    0xf7a9: vf7a9(0x20) = CONST 
    0xf7ad: MSTORE vf7a8, vf7a9(0x20)
    0xf7af: vf7af = MLOAD v89c
    0xf7b2: vf7b2 = ADD vf7a8, vf7a9(0x20)
    0xf7b3: MSTORE vf7b2, vf7af
    0xf7b5: vf7b5 = MLOAD v89c
    0xf7bc: vf7bc = ADD vf7a8, vf7a5(0x40)
    0xf7bf: vf7bf = ADD v89c, vf7a9(0x20)
    0xf7c4: vf7c4(0x0) = CONST 
    0x1134f: v1134f(0x15d) = CONST 
    0x1136f: JUMP v1134f(0x15d)

    Begin block 0x15d0x2b1
    prev=[0xf7a4, 0x1660x2b1], succ=[0x1750x2b1, 0x1660x2b1]
    =================================
    0x15d0x2b1_0x0: v15d2b1_0 = PHI vf7c4(0x0), v2b1170
    0x1600x2b1: v2b1160 = LT v15d2b1_0, vf7b5
    0x1610x2b1: v2b1161 = ISZERO v2b1160
    0x1620x2b1: v2b1162(0x175) = CONST 
    0x1650x2b1: JUMPI v2b1162(0x175), v2b1161

    Begin block 0x1750x2b1
    prev=[0x15d0x2b1], succ=[0x1a20x2b1, 0x1890x2b1]
    =================================
    0x17e0x2b1: v2b117e = ADD vf7b5, vf7bc
    0x1800x2b1: v2b1180(0x1f) = CONST 
    0x1820x2b1: v2b1182 = AND v2b1180(0x1f), vf7b5
    0x1840x2b1: v2b1184 = ISZERO v2b1182
    0x1850x2b1: v2b1185(0x1a2) = CONST 
    0x1880x2b1: JUMPI v2b1185(0x1a2), v2b1184

    Begin block 0x1a20x2b1
    prev=[0x1750x2b1, 0x1890x2b1], succ=[]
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
    0x26e60x2b1: v2b126e6(0x1a2) = CONST 
    0x27060x2b1: JUMP v2b126e6(0x1a2)

    Begin block 0x1660x2b1
    prev=[0x15d0x2b1], succ=[0x15d0x2b1]
    =================================
    0x1660x2b1_0x0: v1662b1_0 = PHI vf7c4(0x0), v2b1170
    0x1680x2b1: v2b1168 = ADD v1662b1_0, vf7bf
    0x1690x2b1: v2b1169 = MLOAD v2b1168
    0x16c0x2b1: v2b116c = ADD v1662b1_0, vf7bc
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
    prev=[0x2c6], succ=[0x8cf]
    =================================
    0x2d4: v2d4(0x1138f) = CONST 
    0x2d7: v2d7(0x8cf) = CONST 
    0x2da: JUMP v2d7(0x8cf)

    Begin block 0x8cf
    prev=[0x2d2], succ=[0x8e5, 0x8e9]
    =================================
    0x8d0: v8d0(0x1) = CONST 
    0x8d2: v8d2 = SLOAD v8d0(0x1)
    0x8d3: v8d3(0x0) = CONST 
    0x8d6: v8d6(0x1) = CONST 
    0x8d8: v8d8(0xa0) = CONST 
    0x8da: v8da(0x2) = CONST 
    0x8dc: v8dc(0x10000000000000000000000000000000000000000) = EXP v8da(0x2), v8d8(0xa0)
    0x8dd: v8dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8dc(0x10000000000000000000000000000000000000000), v8d6(0x1)
    0x8de: v8de = AND v8dd(0xffffffffffffffffffffffffffffffffffffffff), v8d2
    0x8df: v8df = CALLER 
    0x8e0: v8e0 = EQ v8df, v8de
    0x8e1: v8e1(0x8e9) = CONST 
    0x8e4: JUMPI v8e1(0x8e9), v8e0

    Begin block 0x8e5
    prev=[0x8cf], succ=[]
    =================================
    0x8e5: v8e5(0x0) = CONST 
    0x8e8: REVERT v8e5(0x0), v8e5(0x0)

    Begin block 0x8e9
    prev=[0x8cf], succ=[0x8f5, 0x8f9]
    =================================
    0x8ea: v8ea(0x9) = CONST 
    0x8ec: v8ec = SLOAD v8ea(0x9)
    0x8ed: v8ed(0xff) = CONST 
    0x8ef: v8ef = AND v8ed(0xff), v8ec
    0x8f0: v8f0 = ISZERO v8ef
    0x8f1: v8f1(0x8f9) = CONST 
    0x8f4: JUMPI v8f1(0x8f9), v8f0

    Begin block 0x8f5
    prev=[0x8e9], succ=[]
    =================================
    0x8f5: v8f5(0x0) = CONST 
    0x8f8: REVERT v8f5(0x0), v8f5(0x0)

    Begin block 0x8f9
    prev=[0x8e9], succ=[0x1138f]
    =================================
    0x8fa: v8fa(0x9) = CONST 
    0x8fd: v8fd = SLOAD v8fa(0x9)
    0x8fe: v8fe(0xff) = CONST 
    0x900: v900(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8fe(0xff)
    0x901: v901 = AND v900(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8fd
    0x902: v902(0x1) = CONST 
    0x904: v904 = OR v902(0x1), v901
    0x906: SSTORE v8fa(0x9), v904
    0x907: v907(0x40) = CONST 
    0x909: v909 = MLOAD v907(0x40)
    0x90a: v90a(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0x92c: v92c(0x0) = CONST 
    0x92f: LOG1 v909, v92c(0x0), v90a(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0x931: v931(0x1) = CONST 
    0x934: JUMP v2d4(0x1138f)

    Begin block 0x1138f
    prev=[0x8f9], succ=[]
    =================================
    0x11390: v11390(0x40) = CONST 
    0x11393: v11393 = MLOAD v11390(0x40)
    0x11395: v11395 = ISZERO v931(0x1)
    0x11396: v11396 = ISZERO v11395
    0x11398: MSTORE v11393, v11396
    0x11399: v11399 = MLOAD v11390(0x40)
    0x1139d: v1139d = SUB v11393, v11399
    0x1139e: v1139e(0x20) = CONST 
    0x113a0: v113a0 = ADD v1139e(0x20), v1139d
    0x113a2: RETURN v11399, v113a0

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
    prev=[0x2db], succ=[0x935]
    =================================
    0x2e9: v2e9(0x113c2) = CONST 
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
    0x2fb: v2fb(0x935) = CONST 
    0x2fe: JUMP v2fb(0x935)

    Begin block 0x935
    prev=[0x2e7], succ=[0x943, 0x944]
    =================================
    0x936: v936(0x0) = CONST 
    0x938: v938(0x40) = CONST 
    0x93a: v93a(0x44) = CONST 
    0x93c: v93c = CALLDATASIZE 
    0x93d: v93d = LT v93c, v93a(0x44)
    0x93e: v93e = ISZERO v93d
    0x93f: v93f(0x944) = CONST 
    0x942: JUMPI v93f(0x944), v93e

    Begin block 0x943
    prev=[0x935], succ=[]
    =================================
    0x943: THROW 

    Begin block 0x944
    prev=[0x935], succ=[0x955, 0x959]
    =================================
    0x945: v945(0x1) = CONST 
    0x947: v947(0xa0) = CONST 
    0x949: v949(0x2) = CONST 
    0x94b: v94b(0x10000000000000000000000000000000000000000) = EXP v949(0x2), v947(0xa0)
    0x94c: v94c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94b(0x10000000000000000000000000000000000000000), v945(0x1)
    0x94e: v94e = AND v2f7, v94c(0xffffffffffffffffffffffffffffffffffffffff)
    0x94f: v94f = ISZERO v94e
    0x950: v950 = ISZERO v94f
    0x951: v951(0x959) = CONST 
    0x954: JUMPI v951(0x959), v950

    Begin block 0x955
    prev=[0x944], succ=[]
    =================================
    0x955: v955(0x0) = CONST 
    0x958: REVERT v955(0x0), v955(0x0)

    Begin block 0x959
    prev=[0x944], succ=[0x971, 0x975]
    =================================
    0x95a: v95a = CALLER 
    0x95b: v95b(0x0) = CONST 
    0x95f: MSTORE v95b(0x0), v95a
    0x960: v960(0x2) = CONST 
    0x962: v962(0x20) = CONST 
    0x964: MSTORE v962(0x20), v960(0x2)
    0x965: v965(0x40) = CONST 
    0x968: v968 = SHA3 v95b(0x0), v965(0x40)
    0x969: v969 = SLOAD v968
    0x96b: v96b = GT v2fa, v969
    0x96c: v96c = ISZERO v96b
    0x96d: v96d(0x975) = CONST 
    0x970: JUMPI v96d(0x975), v96c

    Begin block 0x971
    prev=[0x959], succ=[]
    =================================
    0x971: v971(0x0) = CONST 
    0x974: REVERT v971(0x0), v971(0x0)

    Begin block 0x975
    prev=[0x959], succ=[0x995]
    =================================
    0x976: v976 = CALLER 
    0x977: v977(0x0) = CONST 
    0x97b: MSTORE v977(0x0), v976
    0x97c: v97c(0x2) = CONST 
    0x97e: v97e(0x20) = CONST 
    0x980: MSTORE v97e(0x20), v97c(0x2)
    0x981: v981(0x40) = CONST 
    0x984: v984 = SHA3 v977(0x0), v981(0x40)
    0x985: v985 = SLOAD v984
    0x986: v986(0x995) = CONST 
    0x98b: v98b(0xffffffff) = CONST 
    0x990: v990(0xe17) = CONST 
    0x993: v993(0xe17) = AND v990(0xe17), v98b(0xffffffff)
    0x994: v994_0 = CALLPRIVATE v993(0xe17), v2fa, v985, v986(0x995)

    Begin block 0x995
    prev=[0x975], succ=[0x9c7]
    =================================
    0x996: v996 = CALLER 
    0x997: v997(0x0) = CONST 
    0x99b: MSTORE v997(0x0), v996
    0x99c: v99c(0x2) = CONST 
    0x99e: v99e(0x20) = CONST 
    0x9a0: MSTORE v99e(0x20), v99c(0x2)
    0x9a1: v9a1(0x40) = CONST 
    0x9a5: v9a5 = SHA3 v997(0x0), v9a1(0x40)
    0x9a9: SSTORE v9a5, v994_0
    0x9aa: v9aa(0x1) = CONST 
    0x9ac: v9ac(0xa0) = CONST 
    0x9ae: v9ae(0x2) = CONST 
    0x9b0: v9b0(0x10000000000000000000000000000000000000000) = EXP v9ae(0x2), v9ac(0xa0)
    0x9b1: v9b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b0(0x10000000000000000000000000000000000000000), v9aa(0x1)
    0x9b3: v9b3 = AND v2f7, v9b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x9b5: MSTORE v997(0x0), v9b3
    0x9b6: v9b6 = SHA3 v997(0x0), v9a1(0x40)
    0x9b7: v9b7 = SLOAD v9b6
    0x9b8: v9b8(0x9c7) = CONST 
    0x9bd: v9bd(0xffffffff) = CONST 
    0x9c2: v9c2(0xe29) = CONST 
    0x9c5: v9c5(0xe29) = AND v9c2(0xe29), v9bd(0xffffffff)
    0x9c6: v9c6_0 = CALLPRIVATE v9c5(0xe29), v2fa, v9b7, v9b8(0x9c7)

    Begin block 0x9c7
    prev=[0x995], succ=[0x113c2]
    =================================
    0x9c8: v9c8(0x1) = CONST 
    0x9ca: v9ca(0xa0) = CONST 
    0x9cc: v9cc(0x2) = CONST 
    0x9ce: v9ce(0x10000000000000000000000000000000000000000) = EXP v9cc(0x2), v9ca(0xa0)
    0x9cf: v9cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ce(0x10000000000000000000000000000000000000000), v9c8(0x1)
    0x9d1: v9d1 = AND v2f7, v9cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d2: v9d2(0x0) = CONST 
    0x9d6: MSTORE v9d2(0x0), v9d1
    0x9d7: v9d7(0x2) = CONST 
    0x9d9: v9d9(0x20) = CONST 
    0x9dd: MSTORE v9d9(0x20), v9d7(0x2)
    0x9de: v9de(0x40) = CONST 
    0x9e3: v9e3 = SHA3 v9d2(0x0), v9de(0x40)
    0x9e7: SSTORE v9e3, v9c6_0
    0x9e9: v9e9 = MLOAD v9de(0x40)
    0x9ec: MSTORE v9e9, v2fa
    0x9ee: v9ee = MLOAD v9de(0x40)
    0x9f1: v9f1 = CALLER 
    0x9f3: v9f3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa17: va17 = SUB v9e9, v9ee
    0xa1a: va1a = ADD v9d9(0x20), va17
    0xa1c: LOG3 v9ee, va1a, v9f3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v9f1, v9d1
    0xa1e: va1e(0x1) = CONST 
    0xa25: JUMP v2e9(0x113c2)

    Begin block 0x113c2
    prev=[0x9c7], succ=[]
    =================================
    0x113c3: v113c3(0x40) = CONST 
    0x113c6: v113c6 = MLOAD v113c3(0x40)
    0x113c8: v113c8 = ISZERO va1e(0x1)
    0x113c9: v113c9 = ISZERO v113c8
    0x113cb: MSTORE v113c6, v113c9
    0x113cc: v113cc = MLOAD v113c3(0x40)
    0x113d0: v113d0 = SUB v113c6, v113cc
    0x113d1: v113d1(0x20) = CONST 
    0x113d3: v113d3 = ADD v113d1(0x20), v113d0
    0x113d5: RETURN v113cc, v113d3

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
    prev=[0x2ff], succ=[0xa26]
    =================================
    0x30d: v30d(0x113f5) = CONST 
    0x310: v310(0xa26) = CONST 
    0x313: JUMP v310(0xa26)

    Begin block 0xa26
    prev=[0x30b], succ=[0x113f5]
    =================================
    0xa27: va27(0x9) = CONST 
    0xa29: va29 = SLOAD va27(0x9)
    0xa2a: va2a(0xff) = CONST 
    0xa2c: va2c = AND va2a(0xff), va29
    0xa2e: JUMP v30d(0x113f5)

    Begin block 0x113f5
    prev=[0xa26], succ=[]
    =================================
    0x113f6: v113f6(0x40) = CONST 
    0x113f9: v113f9 = MLOAD v113f6(0x40)
    0x113fb: v113fb = ISZERO va2c
    0x113fc: v113fc = ISZERO v113fb
    0x113fe: MSTORE v113f9, v113fc
    0x113ff: v113ff = MLOAD v113f6(0x40)
    0x11403: v11403 = SUB v113f9, v113ff
    0x11404: v11404(0x20) = CONST 
    0x11406: v11406 = ADD v11404(0x20), v11403
    0x11408: RETURN v113ff, v11406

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
    prev=[0x314], succ=[0xa2f]
    =================================
    0x322: v322(0x11428) = CONST 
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
    0x337: v337(0xa2f) = CONST 
    0x33a: JUMP v337(0xa2f)

    Begin block 0xa2f
    prev=[0x320], succ=[0xaa7, 0xaab]
    =================================
    0xa30: va30(0x0) = CONST 
    0xa33: va33(0x0) = CONST 
    0xa39: va39(0x1) = CONST 
    0xa3b: va3b(0xa0) = CONST 
    0xa3d: va3d(0x2) = CONST 
    0xa3f: va3f(0x10000000000000000000000000000000000000000) = EXP va3d(0x2), va3b(0xa0)
    0xa40: va40(0xffffffffffffffffffffffffffffffffffffffff) = SUB va3f(0x10000000000000000000000000000000000000000), va39(0x1)
    0xa41: va41 = AND va40(0xffffffffffffffffffffffffffffffffffffffff), v331
    0xa42: va42(0x70a08231) = CONST 
    0xa48: va48(0x40) = CONST 
    0xa4a: va4a = MLOAD va48(0x40)
    0xa4c: va4c(0xffffffff) = CONST 
    0xa51: va51(0x70a08231) = AND va4c(0xffffffff), va42(0x70a08231)
    0xa52: va52(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xa70: va70(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL va52(0x100000000000000000000000000000000000000000000000000000000), va51(0x70a08231)
    0xa72: MSTORE va4a, va70(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xa73: va73(0x4) = CONST 
    0xa75: va75 = ADD va73(0x4), va4a
    0xa78: va78(0x1) = CONST 
    0xa7a: va7a(0xa0) = CONST 
    0xa7c: va7c(0x2) = CONST 
    0xa7e: va7e(0x10000000000000000000000000000000000000000) = EXP va7c(0x2), va7a(0xa0)
    0xa7f: va7f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va7e(0x10000000000000000000000000000000000000000), va78(0x1)
    0xa80: va80 = AND va7f(0xffffffffffffffffffffffffffffffffffffffff), v336
    0xa81: va81(0x1) = CONST 
    0xa83: va83(0xa0) = CONST 
    0xa85: va85(0x2) = CONST 
    0xa87: va87(0x10000000000000000000000000000000000000000) = EXP va85(0x2), va83(0xa0)
    0xa88: va88(0xffffffffffffffffffffffffffffffffffffffff) = SUB va87(0x10000000000000000000000000000000000000000), va81(0x1)
    0xa89: va89 = AND va88(0xffffffffffffffffffffffffffffffffffffffff), va80
    0xa8b: MSTORE va75, va89
    0xa8c: va8c(0x20) = CONST 
    0xa8e: va8e = ADD va8c(0x20), va75
    0xa92: va92(0x20) = CONST 
    0xa94: va94(0x40) = CONST 
    0xa96: va96 = MLOAD va94(0x40)
    0xa99: va99 = SUB va8e, va96
    0xa9b: va9b(0x0) = CONST 
    0xa9f: va9f = EXTCODESIZE va41
    0xaa0: vaa0 = ISZERO va9f
    0xaa2: vaa2 = ISZERO vaa0
    0xaa3: vaa3(0xaab) = CONST 
    0xaa6: JUMPI vaa3(0xaab), vaa2

    Begin block 0xaa7
    prev=[0xa2f], succ=[]
    =================================
    0xaa7: vaa7(0x0) = CONST 
    0xaaa: REVERT vaa7(0x0), vaa7(0x0)

    Begin block 0xaab
    prev=[0xa2f], succ=[0xab6, 0xabf]
    =================================
    0xaad: vaad = GAS 
    0xaae: vaae = CALL vaad, va41, va9b(0x0), va96, va99, va96, va92(0x20)
    0xaaf: vaaf = ISZERO vaae
    0xab1: vab1 = ISZERO vaaf
    0xab2: vab2(0xabf) = CONST 
    0xab5: JUMPI vab2(0xabf), vab1

    Begin block 0xab6
    prev=[0xaab], succ=[]
    =================================
    0xab6: vab6 = RETURNDATASIZE 
    0xab7: vab7(0x0) = CONST 
    0xaba: RETURNDATACOPY vab7(0x0), vab7(0x0), vab6
    0xabb: vabb = RETURNDATASIZE 
    0xabc: vabc(0x0) = CONST 
    0xabe: REVERT vabc(0x0), vabb

    Begin block 0xabf
    prev=[0xaab], succ=[0xad1, 0xad5]
    =================================
    0xac4: vac4(0x40) = CONST 
    0xac6: vac6 = MLOAD vac4(0x40)
    0xac7: vac7 = RETURNDATASIZE 
    0xac8: vac8(0x20) = CONST 
    0xacb: vacb = LT vac7, vac8(0x20)
    0xacc: vacc = ISZERO vacb
    0xacd: vacd(0xad5) = CONST 
    0xad0: JUMPI vacd(0xad5), vacc

    Begin block 0xad1
    prev=[0xabf], succ=[]
    =================================
    0xad1: vad1(0x0) = CONST 
    0xad4: REVERT vad1(0x0), vad1(0x0)

    Begin block 0xad5
    prev=[0xabf], succ=[0x11428]
    =================================
    0xad7: vad7 = MLOAD vac6
    0xadf: JUMP v322(0x11428)

    Begin block 0x11428
    prev=[0xad5], succ=[]
    =================================
    0x11429: v11429(0x40) = CONST 
    0x1142c: v1142c = MLOAD v11429(0x40)
    0x1142f: MSTORE v1142c, vad7
    0x11430: v11430 = MLOAD v11429(0x40)
    0x11434: v11434 = SUB v1142c, v11430
    0x11435: v11435(0x20) = CONST 
    0x11437: v11437 = ADD v11435(0x20), v11434
    0x11439: RETURN v11430, v11437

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
    prev=[0x33b], succ=[0xae0]
    =================================
    0x349: v349(0x11459) = CONST 
    0x34c: v34c(0xae0) = CONST 
    0x34f: JUMP v34c(0xae0)

    Begin block 0xae0
    prev=[0x347], succ=[0x11459]
    =================================
    0xae1: vae1(0x7) = CONST 
    0xae3: vae3 = SLOAD vae1(0x7)
    0xae5: JUMP v349(0x11459)

    Begin block 0x11459
    prev=[0xae0], succ=[]
    =================================
    0x1145a: v1145a(0x40) = CONST 
    0x1145d: v1145d = MLOAD v1145a(0x40)
    0x11460: MSTORE v1145d, vae3
    0x11461: v11461 = MLOAD v1145a(0x40)
    0x11465: v11465 = SUB v1145d, v11461
    0x11466: v11466(0x20) = CONST 
    0x11468: v11468 = ADD v11466(0x20), v11465
    0x1146a: RETURN v11461, v11468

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
    prev=[0x350], succ=[0xae6]
    =================================
    0x35e: v35e(0x1148a) = CONST 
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
    0x373: v373(0xae6) = CONST 
    0x376: JUMP v373(0xae6)

    Begin block 0xae6
    prev=[0x35c], succ=[0x1148a]
    =================================
    0xae7: vae7(0x1) = CONST 
    0xae9: vae9(0xa0) = CONST 
    0xaeb: vaeb(0x2) = CONST 
    0xaed: vaed(0x10000000000000000000000000000000000000000) = EXP vaeb(0x2), vae9(0xa0)
    0xaee: vaee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaed(0x10000000000000000000000000000000000000000), vae7(0x1)
    0xaf1: vaf1 = AND vaee(0xffffffffffffffffffffffffffffffffffffffff), v36d
    0xaf2: vaf2(0x0) = CONST 
    0xaf6: MSTORE vaf2(0x0), vaf1
    0xaf7: vaf7(0x3) = CONST 
    0xaf9: vaf9(0x20) = CONST 
    0xafd: MSTORE vaf9(0x20), vaf7(0x3)
    0xafe: vafe(0x40) = CONST 
    0xb02: vb02 = SHA3 vaf2(0x0), vafe(0x40)
    0xb06: vb06 = AND vaee(0xffffffffffffffffffffffffffffffffffffffff), v372
    0xb08: MSTORE vaf2(0x0), vb06
    0xb0c: MSTORE vaf9(0x20), vb02
    0xb0d: vb0d = SHA3 vaf2(0x0), vafe(0x40)
    0xb0e: vb0e = SLOAD vb0d
    0xb10: JUMP v35e(0x1148a)

    Begin block 0x1148a
    prev=[0xae6], succ=[]
    =================================
    0x1148b: v1148b(0x40) = CONST 
    0x1148e: v1148e = MLOAD v1148b(0x40)
    0x11491: MSTORE v1148e, vb0e
    0x11492: v11492 = MLOAD v1148b(0x40)
    0x11496: v11496 = SUB v1148e, v11492
    0x11497: v11497(0x20) = CONST 
    0x11499: v11499 = ADD v11497(0x20), v11496
    0x1149b: RETURN v11492, v11499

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
    prev=[0x377], succ=[0xb11]
    =================================
    0x385: v385(0x114bb) = CONST 
    0x388: v388(0x1) = CONST 
    0x38a: v38a(0xa0) = CONST 
    0x38c: v38c(0x2) = CONST 
    0x38e: v38e(0x10000000000000000000000000000000000000000) = EXP v38c(0x2), v38a(0xa0)
    0x38f: v38f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38e(0x10000000000000000000000000000000000000000), v388(0x1)
    0x390: v390(0x4) = CONST 
    0x392: v392 = CALLDATALOAD v390(0x4)
    0x393: v393 = AND v392, v38f(0xffffffffffffffffffffffffffffffffffffffff)
    0x394: v394(0xb11) = CONST 
    0x397: JUMP v394(0xb11)

    Begin block 0xb11
    prev=[0x383], succ=[0xb2b, 0xb2f]
    =================================
    0xb12: vb12(0x1) = CONST 
    0xb14: vb14 = SLOAD vb12(0x1)
    0xb15: vb15(0x0) = CONST 
    0xb1c: vb1c(0x1) = CONST 
    0xb1e: vb1e(0xa0) = CONST 
    0xb20: vb20(0x2) = CONST 
    0xb22: vb22(0x10000000000000000000000000000000000000000) = EXP vb20(0x2), vb1e(0xa0)
    0xb23: vb23(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb22(0x10000000000000000000000000000000000000000), vb1c(0x1)
    0xb24: vb24 = AND vb23(0xffffffffffffffffffffffffffffffffffffffff), vb14
    0xb25: vb25 = CALLER 
    0xb26: vb26 = EQ vb25, vb24
    0xb27: vb27(0xb2f) = CONST 
    0xb2a: JUMPI vb27(0xb2f), vb26

    Begin block 0xb2b
    prev=[0xb11], succ=[]
    =================================
    0xb2b: vb2b(0x0) = CONST 
    0xb2e: REVERT vb2b(0x0), vb2b(0x0)

    Begin block 0xb2f
    prev=[0xb11], succ=[0xb8f, 0xb93]
    =================================
    0xb30: vb30(0x40) = CONST 
    0xb33: vb33 = MLOAD vb30(0x40)
    0xb34: vb34(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0xb56: MSTORE vb33, vb34(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xb57: vb57 = ADDRESS 
    0xb58: vb58(0x4) = CONST 
    0xb5b: vb5b = ADD vb33, vb58(0x4)
    0xb5c: MSTORE vb5b, vb57
    0xb5e: vb5e = MLOAD vb30(0x40)
    0xb62: vb62(0x1) = CONST 
    0xb64: vb64(0xa0) = CONST 
    0xb66: vb66(0x2) = CONST 
    0xb68: vb68(0x10000000000000000000000000000000000000000) = EXP vb66(0x2), vb64(0xa0)
    0xb69: vb69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb68(0x10000000000000000000000000000000000000000), vb62(0x1)
    0xb6b: vb6b = AND v393, vb69(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6d: vb6d(0x70a08231) = CONST 
    0xb73: vb73(0x24) = CONST 
    0xb77: vb77 = ADD vb33, vb73(0x24)
    0xb79: vb79(0x20) = CONST 
    0xb80: vb80 = SUB vb33, vb5e
    0xb81: vb81 = ADD vb80, vb73(0x24)
    0xb83: vb83(0x0) = CONST 
    0xb87: vb87 = EXTCODESIZE vb6b
    0xb88: vb88 = ISZERO vb87
    0xb8a: vb8a = ISZERO vb88
    0xb8b: vb8b(0xb93) = CONST 
    0xb8e: JUMPI vb8b(0xb93), vb8a

    Begin block 0xb8f
    prev=[0xb2f], succ=[]
    =================================
    0xb8f: vb8f(0x0) = CONST 
    0xb92: REVERT vb8f(0x0), vb8f(0x0)

    Begin block 0xb93
    prev=[0xb2f], succ=[0xb9e, 0xba7]
    =================================
    0xb95: vb95 = GAS 
    0xb96: vb96 = CALL vb95, vb6b, vb83(0x0), vb5e, vb81, vb5e, vb79(0x20)
    0xb97: vb97 = ISZERO vb96
    0xb99: vb99 = ISZERO vb97
    0xb9a: vb9a(0xba7) = CONST 
    0xb9d: JUMPI vb9a(0xba7), vb99

    Begin block 0xb9e
    prev=[0xb93], succ=[]
    =================================
    0xb9e: vb9e = RETURNDATASIZE 
    0xb9f: vb9f(0x0) = CONST 
    0xba2: RETURNDATACOPY vb9f(0x0), vb9f(0x0), vb9e
    0xba3: vba3 = RETURNDATASIZE 
    0xba4: vba4(0x0) = CONST 
    0xba6: REVERT vba4(0x0), vba3

    Begin block 0xba7
    prev=[0xb93], succ=[0xbb9, 0xbbd]
    =================================
    0xbac: vbac(0x40) = CONST 
    0xbae: vbae = MLOAD vbac(0x40)
    0xbaf: vbaf = RETURNDATASIZE 
    0xbb0: vbb0(0x20) = CONST 
    0xbb3: vbb3 = LT vbaf, vbb0(0x20)
    0xbb4: vbb4 = ISZERO vbb3
    0xbb5: vbb5(0xbbd) = CONST 
    0xbb8: JUMPI vbb5(0xbbd), vbb4

    Begin block 0xbb9
    prev=[0xba7], succ=[]
    =================================
    0xbb9: vbb9(0x0) = CONST 
    0xbbc: REVERT vbb9(0x0), vbb9(0x0)

    Begin block 0xbbd
    prev=[0xba7], succ=[0xc2d, 0xc31]
    =================================
    0xbbf: vbbf = MLOAD vbae
    0xbc0: vbc0(0x1) = CONST 
    0xbc2: vbc2 = SLOAD vbc0(0x1)
    0xbc3: vbc3(0x40) = CONST 
    0xbc6: vbc6 = MLOAD vbc3(0x40)
    0xbc7: vbc7(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0xbe9: MSTORE vbc6, vbc7(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xbea: vbea(0x1) = CONST 
    0xbec: vbec(0xa0) = CONST 
    0xbee: vbee(0x2) = CONST 
    0xbf0: vbf0(0x10000000000000000000000000000000000000000) = EXP vbee(0x2), vbec(0xa0)
    0xbf1: vbf1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbf0(0x10000000000000000000000000000000000000000), vbea(0x1)
    0xbf4: vbf4 = AND vbf1(0xffffffffffffffffffffffffffffffffffffffff), vbc2
    0xbf5: vbf5(0x4) = CONST 
    0xbf8: vbf8 = ADD vbc6, vbf5(0x4)
    0xbf9: MSTORE vbf8, vbf4
    0xbfa: vbfa(0x24) = CONST 
    0xbfd: vbfd = ADD vbc6, vbfa(0x24)
    0xc00: MSTORE vbfd, vbbf
    0xc02: vc02 = MLOAD vbc3(0x40)
    0xc08: vc08 = AND v393, vbf1(0xffffffffffffffffffffffffffffffffffffffff)
    0xc0a: vc0a(0xa9059cbb) = CONST 
    0xc10: vc10(0x44) = CONST 
    0xc14: vc14 = ADD vbc6, vc10(0x44)
    0xc16: vc16(0x20) = CONST 
    0xc1e: vc1e = SUB vbc6, vc02
    0xc1f: vc1f = ADD vc1e, vc10(0x44)
    0xc21: vc21(0x0) = CONST 
    0xc25: vc25 = EXTCODESIZE vc08
    0xc26: vc26 = ISZERO vc25
    0xc28: vc28 = ISZERO vc26
    0xc29: vc29(0xc31) = CONST 
    0xc2c: JUMPI vc29(0xc31), vc28

    Begin block 0xc2d
    prev=[0xbbd], succ=[]
    =================================
    0xc2d: vc2d(0x0) = CONST 
    0xc30: REVERT vc2d(0x0), vc2d(0x0)

    Begin block 0xc31
    prev=[0xbbd], succ=[0xc3c, 0xc45]
    =================================
    0xc33: vc33 = GAS 
    0xc34: vc34 = CALL vc33, vc08, vc21(0x0), vc02, vc1f, vc02, vc16(0x20)
    0xc35: vc35 = ISZERO vc34
    0xc37: vc37 = ISZERO vc35
    0xc38: vc38(0xc45) = CONST 
    0xc3b: JUMPI vc38(0xc45), vc37

    Begin block 0xc3c
    prev=[0xc31], succ=[]
    =================================
    0xc3c: vc3c = RETURNDATASIZE 
    0xc3d: vc3d(0x0) = CONST 
    0xc40: RETURNDATACOPY vc3d(0x0), vc3d(0x0), vc3c
    0xc41: vc41 = RETURNDATASIZE 
    0xc42: vc42(0x0) = CONST 
    0xc44: REVERT vc42(0x0), vc41

    Begin block 0xc45
    prev=[0xc31], succ=[0xc57, 0xc5b]
    =================================
    0xc4a: vc4a(0x40) = CONST 
    0xc4c: vc4c = MLOAD vc4a(0x40)
    0xc4d: vc4d = RETURNDATASIZE 
    0xc4e: vc4e(0x20) = CONST 
    0xc51: vc51 = LT vc4d, vc4e(0x20)
    0xc52: vc52 = ISZERO vc51
    0xc53: vc53(0xc5b) = CONST 
    0xc56: JUMPI vc53(0xc5b), vc52

    Begin block 0xc57
    prev=[0xc45], succ=[]
    =================================
    0xc57: vc57(0x0) = CONST 
    0xc5a: REVERT vc57(0x0), vc57(0x0)

    Begin block 0xc5b
    prev=[0xc45], succ=[0x114bb]
    =================================
    0xc5d: vc5d = MLOAD vc4c
    0xc64: JUMP v385(0x114bb)

    Begin block 0x114bb
    prev=[0xc5b], succ=[]
    =================================
    0x114bc: v114bc(0x40) = CONST 
    0x114bf: v114bf = MLOAD v114bc(0x40)
    0x114c1: v114c1 = ISZERO vc5d
    0x114c2: v114c2 = ISZERO v114c1
    0x114c4: MSTORE v114bf, v114c2
    0x114c5: v114c5 = MLOAD v114bc(0x40)
    0x114c9: v114c9 = SUB v114bf, v114c5
    0x114ca: v114ca(0x20) = CONST 
    0x114cc: v114cc = ADD v114ca(0x20), v114c9
    0x114ce: RETURN v114c5, v114cc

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
    prev=[0x398], succ=[0xc65]
    =================================
    0x3a6: v3a6(0x114ee) = CONST 
    0x3a9: v3a9(0xc65) = CONST 
    0x3ac: JUMP v3a9(0xc65)

    Begin block 0xc65
    prev=[0x3a4], succ=[0x114ee]
    =================================
    0xc66: vc66(0x6) = CONST 
    0xc68: vc68 = SLOAD vc66(0x6)
    0xc6a: JUMP v3a6(0x114ee)

    Begin block 0x114ee
    prev=[0xc65], succ=[]
    =================================
    0x114ef: v114ef(0x40) = CONST 
    0x114f2: v114f2 = MLOAD v114ef(0x40)
    0x114f5: MSTORE v114f2, vc68
    0x114f6: v114f6 = MLOAD v114ef(0x40)
    0x114fa: v114fa = SUB v114f2, v114f6
    0x114fb: v114fb(0x20) = CONST 
    0x114fd: v114fd = ADD v114fb(0x20), v114fa
    0x114ff: RETURN v114f6, v114fd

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
    prev=[0x3ad], succ=[0x1151f]
    =================================
    0x3bb: v3bb(0x1151f) = CONST 
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6(0x4) = CONST 
    0x3c8: v3c8 = CALLDATALOAD v3c6(0x4)
    0x3c9: v3c9 = AND v3c8, v3c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ca: v3ca(0xc6b) = CONST 
    0x3cd: CALLPRIVATE v3ca(0xc6b), v3c9, v3bb(0x1151f)

    Begin block 0x1151f
    prev=[0x3b9], succ=[]
    =================================
    0x11520: STOP 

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
    prev=[0x3ce], succ=[0xcbd]
    =================================
    0x3dc: v3dc(0x11540) = CONST 
    0x3df: v3df(0x1) = CONST 
    0x3e1: v3e1(0xa0) = CONST 
    0x3e3: v3e3(0x2) = CONST 
    0x3e5: v3e5(0x10000000000000000000000000000000000000000) = EXP v3e3(0x2), v3e1(0xa0)
    0x3e6: v3e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e5(0x10000000000000000000000000000000000000000), v3df(0x1)
    0x3e7: v3e7(0x4) = CONST 
    0x3e9: v3e9 = CALLDATALOAD v3e7(0x4)
    0x3ea: v3ea = AND v3e9, v3e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x3eb: v3eb(0xcbd) = CONST 
    0x3ee: JUMP v3eb(0xcbd)

    Begin block 0xcbd
    prev=[0x3da], succ=[0x11540]
    =================================
    0xcbe: vcbe(0x4) = CONST 
    0xcc0: vcc0(0x20) = CONST 
    0xcc2: MSTORE vcc0(0x20), vcbe(0x4)
    0xcc3: vcc3(0x0) = CONST 
    0xcc7: MSTORE vcc3(0x0), v3ea
    0xcc8: vcc8(0x40) = CONST 
    0xccb: vccb = SHA3 vcc3(0x0), vcc8(0x40)
    0xccc: vccc = SLOAD vccb
    0xccd: vccd(0xff) = CONST 
    0xccf: vccf = AND vccd(0xff), vccc
    0xcd1: JUMP v3dc(0x11540)

    Begin block 0x11540
    prev=[0xcbd], succ=[]
    =================================
    0x11541: v11541(0x40) = CONST 
    0x11544: v11544 = MLOAD v11541(0x40)
    0x11546: v11546 = ISZERO vccf
    0x11547: v11547 = ISZERO v11546
    0x11549: MSTORE v11544, v11547
    0x1154a: v1154a = MLOAD v11541(0x40)
    0x1154e: v1154e = SUB v11544, v1154a
    0x1154f: v1154f(0x20) = CONST 
    0x11551: v11551 = ADD v1154f(0x20), v1154e
    0x11553: RETURN v1154a, v11551

}

function 0x506(v506arg0, v506arg1, v506arg2) private {
    Begin block 0x506
    prev=[], succ=[0x512, 0x539]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: v50a = ISZERO v506arg0
    0x50c: v50c = ISZERO v50a
    0x50e: v50e(0x539) = CONST 
    0x511: JUMPI v50e(0x539), v50a

    Begin block 0x512
    prev=[0x506], succ=[0x539]
    =================================
    0x513: v513 = CALLER 
    0x514: v514(0x0) = CONST 
    0x518: MSTORE v514(0x0), v513
    0x519: v519(0x3) = CONST 
    0x51b: v51b(0x20) = CONST 
    0x51f: MSTORE v51b(0x20), v519(0x3)
    0x520: v520(0x40) = CONST 
    0x524: v524 = SHA3 v514(0x0), v520(0x40)
    0x525: v525(0x1) = CONST 
    0x527: v527(0xa0) = CONST 
    0x529: v529(0x2) = CONST 
    0x52b: v52b(0x10000000000000000000000000000000000000000) = EXP v529(0x2), v527(0xa0)
    0x52c: v52c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52b(0x10000000000000000000000000000000000000000), v525(0x1)
    0x52e: v52e = AND v506arg1, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x530: MSTORE v514(0x0), v52e
    0x533: MSTORE v51b(0x20), v524
    0x535: v535 = SHA3 v514(0x0), v520(0x40)
    0x536: v536 = SLOAD v535
    0x537: v537 = ISZERO v536
    0x538: v538 = ISZERO v537
    0x4ee6: v4ee6(0x539) = CONST 
    0x4f06: JUMP v4ee6(0x539)

    Begin block 0x539
    prev=[0x506, 0x512], succ=[0x53f, 0x546]
    =================================
    0x539_0x0: v539_0 = PHI v50c, v538
    0x53a: v53a = ISZERO v539_0
    0x53b: v53b(0x546) = CONST 
    0x53e: JUMPI v53b(0x546), v53a

    Begin block 0x53f
    prev=[0x539], succ=[0x11573]
    =================================
    0x540: v540(0x0) = CONST 
    0x542: v542(0x11573) = CONST 
    0x545: JUMP v542(0x11573)

    Begin block 0x11573
    prev=[0x53f], succ=[]
    =================================
    0x11578: RETURNPRIVATE v506arg2, v540(0x0)

    Begin block 0x546
    prev=[0x539], succ=[0x1162b]
    =================================
    0x547: v547 = CALLER 
    0x548: v548(0x0) = CONST 
    0x54c: MSTORE v548(0x0), v547
    0x54d: v54d(0x3) = CONST 
    0x54f: v54f(0x20) = CONST 
    0x553: MSTORE v54f(0x20), v54d(0x3)
    0x554: v554(0x40) = CONST 
    0x558: v558 = SHA3 v548(0x0), v554(0x40)
    0x559: v559(0x1) = CONST 
    0x55b: v55b(0xa0) = CONST 
    0x55d: v55d(0x2) = CONST 
    0x55f: v55f(0x10000000000000000000000000000000000000000) = EXP v55d(0x2), v55b(0xa0)
    0x560: v560(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55f(0x10000000000000000000000000000000000000000), v559(0x1)
    0x562: v562 = AND v506arg1, v560(0xffffffffffffffffffffffffffffffffffffffff)
    0x565: MSTORE v548(0x0), v562
    0x568: MSTORE v54f(0x20), v558
    0x56c: v56c = SHA3 v548(0x0), v554(0x40)
    0x56f: SSTORE v56c, v506arg0
    0x571: v571 = MLOAD v554(0x40)
    0x574: MSTORE v571, v506arg0
    0x576: v576 = MLOAD v554(0x40)
    0x57a: v57a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x59f: v59f = SUB v571, v576
    0x5a2: v5a2 = ADD v54f(0x20), v59f
    0x5a4: LOG3 v576, v5a2, v57a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v547, v562
    0x5a6: v5a6(0x1) = CONST 
    0x58e6: v58e6(0x1162b) = CONST 
    0x5906: JUMP v58e6(0x1162b)

    Begin block 0x1162b
    prev=[0x546], succ=[]
    =================================
    0x11630: RETURNPRIVATE v506arg2, v5a6(0x1)

}

function 0x73e(v73earg0) private {
    Begin block 0x73e
    prev=[], succ=[0x754, 0x758]
    =================================
    0x73f: v73f(0x1) = CONST 
    0x741: v741 = SLOAD v73f(0x1)
    0x742: v742(0x0) = CONST 
    0x745: v745(0x1) = CONST 
    0x747: v747(0xa0) = CONST 
    0x749: v749(0x2) = CONST 
    0x74b: v74b(0x10000000000000000000000000000000000000000) = EXP v749(0x2), v747(0xa0)
    0x74c: v74c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74b(0x10000000000000000000000000000000000000000), v745(0x1)
    0x74d: v74d = AND v74c(0xffffffffffffffffffffffffffffffffffffffff), v741
    0x74e: v74e = CALLER 
    0x74f: v74f = EQ v74e, v74d
    0x750: v750(0x758) = CONST 
    0x753: JUMPI v750(0x758), v74f

    Begin block 0x754
    prev=[0x73e], succ=[]
    =================================
    0x754: v754(0x0) = CONST 
    0x757: REVERT v754(0x0), v754(0x0)

    Begin block 0x758
    prev=[0x73e], succ=[0x78b, 0x794]
    =================================
    0x75a: v75a(0x1) = CONST 
    0x75c: v75c = SLOAD v75a(0x1)
    0x75d: v75d(0x40) = CONST 
    0x75f: v75f = MLOAD v75d(0x40)
    0x760: v760 = ADDRESS 
    0x761: v761 = BALANCE v760
    0x763: v763(0x1) = CONST 
    0x765: v765(0xa0) = CONST 
    0x767: v767(0x2) = CONST 
    0x769: v769(0x10000000000000000000000000000000000000000) = EXP v767(0x2), v765(0xa0)
    0x76a: v76a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v769(0x10000000000000000000000000000000000000000), v763(0x1)
    0x76b: v76b = AND v76a(0xffffffffffffffffffffffffffffffffffffffff), v75c
    0x76e: v76e = ISZERO v761
    0x76f: v76f(0x8fc) = CONST 
    0x772: v772 = MUL v76f(0x8fc), v76e
    0x776: v776(0x0) = CONST 
    0x77e: v77e = CALL v772, v76b, v761, v75f, v776(0x0), v75f, v776(0x0)
    0x784: v784 = ISZERO v77e
    0x786: v786 = ISZERO v784
    0x787: v787(0x794) = CONST 
    0x78a: JUMPI v787(0x794), v786

    Begin block 0x78b
    prev=[0x758], succ=[]
    =================================
    0x78b: v78b = RETURNDATASIZE 
    0x78c: v78c(0x0) = CONST 
    0x78f: RETURNDATACOPY v78c(0x0), v78c(0x0), v78b
    0x790: v790 = RETURNDATASIZE 
    0x791: v791(0x0) = CONST 
    0x793: REVERT v791(0x0), v790

    Begin block 0x794
    prev=[0x758], succ=[]
    =================================
    0x797: RETURNPRIVATE v73earg0

}

function 0xc6b(vc6barg0, vc6barg1) private {
    Begin block 0xc6b
    prev=[], succ=[0xc7e, 0xc82]
    =================================
    0xc6c: vc6c(0x1) = CONST 
    0xc6e: vc6e = SLOAD vc6c(0x1)
    0xc6f: vc6f(0x1) = CONST 
    0xc71: vc71(0xa0) = CONST 
    0xc73: vc73(0x2) = CONST 
    0xc75: vc75(0x10000000000000000000000000000000000000000) = EXP vc73(0x2), vc71(0xa0)
    0xc76: vc76(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc75(0x10000000000000000000000000000000000000000), vc6f(0x1)
    0xc77: vc77 = AND vc76(0xffffffffffffffffffffffffffffffffffffffff), vc6e
    0xc78: vc78 = CALLER 
    0xc79: vc79 = EQ vc78, vc77
    0xc7a: vc7a(0xc82) = CONST 
    0xc7d: JUMPI vc7a(0xc82), vc79

    Begin block 0xc7e
    prev=[0xc6b], succ=[]
    =================================
    0xc7e: vc7e(0x0) = CONST 
    0xc81: REVERT vc7e(0x0), vc7e(0x0)

    Begin block 0xc82
    prev=[0xc6b], succ=[0xc92, 0x11598]
    =================================
    0xc83: vc83(0x1) = CONST 
    0xc85: vc85(0xa0) = CONST 
    0xc87: vc87(0x2) = CONST 
    0xc89: vc89(0x10000000000000000000000000000000000000000) = EXP vc87(0x2), vc85(0xa0)
    0xc8a: vc8a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc89(0x10000000000000000000000000000000000000000), vc83(0x1)
    0xc8c: vc8c = AND vc6barg0, vc8a(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8d: vc8d = ISZERO vc8c
    0xc8e: vc8e(0x11598) = CONST 
    0xc91: JUMPI vc8e(0x11598), vc8d

    Begin block 0xc92
    prev=[0xc82], succ=[0x11650]
    =================================
    0xc92: vc92(0x1) = CONST 
    0xc95: vc95 = SLOAD vc92(0x1)
    0xc96: vc96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcab: vcab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc96(0xffffffffffffffffffffffffffffffffffffffff)
    0xcac: vcac = AND vcab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc95
    0xcad: vcad(0x1) = CONST 
    0xcaf: vcaf(0xa0) = CONST 
    0xcb1: vcb1(0x2) = CONST 
    0xcb3: vcb3(0x10000000000000000000000000000000000000000) = EXP vcb1(0x2), vcaf(0xa0)
    0xcb4: vcb4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb3(0x10000000000000000000000000000000000000000), vcad(0x1)
    0xcb6: vcb6 = AND vc6barg0, vcb4(0xffffffffffffffffffffffffffffffffffffffff)
    0xcb7: vcb7 = OR vcb6, vcac
    0xcb9: SSTORE vc92(0x1), vcb7
    0x62e6: v62e6(0x11650) = CONST 
    0x6306: JUMP v62e6(0x11650)

    Begin block 0x11650
    prev=[0xc92], succ=[]
    =================================
    0x11652: RETURNPRIVATE vc6barg1

    Begin block 0x11598
    prev=[0xc82], succ=[]
    =================================
    0x1159a: RETURNPRIVATE vc6barg1

}

function 0xcd2(vcd2arg0, vcd2arg1, vcd2arg2) private {
    Begin block 0xcd2
    prev=[], succ=[0xce1, 0xce5]
    =================================
    0xcd3: vcd3(0x9) = CONST 
    0xcd5: vcd5 = SLOAD vcd3(0x9)
    0xcd6: vcd6(0x0) = CONST 
    0xcd9: vcd9(0xff) = CONST 
    0xcdb: vcdb = AND vcd9(0xff), vcd5
    0xcdc: vcdc = ISZERO vcdb
    0xcdd: vcdd(0xce5) = CONST 
    0xce0: JUMPI vcdd(0xce5), vcdc

    Begin block 0xce1
    prev=[0xcd2], succ=[]
    =================================
    0xce1: vce1(0x0) = CONST 
    0xce4: REVERT vce1(0x0), vce1(0x0)

    Begin block 0xce5
    prev=[0xcd2], succ=[0xcf8]
    =================================
    0xce6: vce6(0x6) = CONST 
    0xce8: vce8 = SLOAD vce6(0x6)
    0xce9: vce9(0xcf8) = CONST 
    0xcee: vcee(0xffffffff) = CONST 
    0xcf3: vcf3(0xe29) = CONST 
    0xcf6: vcf6(0xe29) = AND vcf3(0xe29), vcee(0xffffffff)
    0xcf7: vcf7_0 = CALLPRIVATE vcf6(0xe29), vcd2arg0, vce8, vce9(0xcf8)

    Begin block 0xcf8
    prev=[0xce5], succ=[0xd0e]
    =================================
    0xcf9: vcf9(0x6) = CONST 
    0xcfb: SSTORE vcf9(0x6), vcf7_0
    0xcfc: vcfc(0x7) = CONST 
    0xcfe: vcfe = SLOAD vcfc(0x7)
    0xcff: vcff(0xd0e) = CONST 
    0xd04: vd04(0xffffffff) = CONST 
    0xd09: vd09(0xe17) = CONST 
    0xd0c: vd0c(0xe17) = AND vd09(0xe17), vd04(0xffffffff)
    0xd0d: vd0d_0 = CALLPRIVATE vd0c(0xe17), vcd2arg0, vcfe, vcff(0xd0e)

    Begin block 0xd0e
    prev=[0xcf8], succ=[0xd3a]
    =================================
    0xd0f: vd0f(0x7) = CONST 
    0xd11: SSTORE vd0f(0x7), vd0d_0
    0xd12: vd12(0x1) = CONST 
    0xd14: vd14(0xa0) = CONST 
    0xd16: vd16(0x2) = CONST 
    0xd18: vd18(0x10000000000000000000000000000000000000000) = EXP vd16(0x2), vd14(0xa0)
    0xd19: vd19(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd18(0x10000000000000000000000000000000000000000), vd12(0x1)
    0xd1b: vd1b = AND vcd2arg1, vd19(0xffffffffffffffffffffffffffffffffffffffff)
    0xd1c: vd1c(0x0) = CONST 
    0xd20: MSTORE vd1c(0x0), vd1b
    0xd21: vd21(0x2) = CONST 
    0xd23: vd23(0x20) = CONST 
    0xd25: MSTORE vd23(0x20), vd21(0x2)
    0xd26: vd26(0x40) = CONST 
    0xd29: vd29 = SHA3 vd1c(0x0), vd26(0x40)
    0xd2a: vd2a = SLOAD vd29
    0xd2b: vd2b(0xd3a) = CONST 
    0xd30: vd30(0xffffffff) = CONST 
    0xd35: vd35(0xe29) = CONST 
    0xd38: vd38(0xe29) = AND vd35(0xe29), vd30(0xffffffff)
    0xd39: vd39_0 = CALLPRIVATE vd38(0xe29), vcd2arg0, vd2a, vd2b(0xd3a)

    Begin block 0xd3a
    prev=[0xd0e], succ=[0x115ba]
    =================================
    0xd3b: vd3b(0x1) = CONST 
    0xd3d: vd3d(0xa0) = CONST 
    0xd3f: vd3f(0x2) = CONST 
    0xd41: vd41(0x10000000000000000000000000000000000000000) = EXP vd3f(0x2), vd3d(0xa0)
    0xd42: vd42(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd41(0x10000000000000000000000000000000000000000), vd3b(0x1)
    0xd44: vd44 = AND vcd2arg1, vd42(0xffffffffffffffffffffffffffffffffffffffff)
    0xd45: vd45(0x0) = CONST 
    0xd49: MSTORE vd45(0x0), vd44
    0xd4a: vd4a(0x2) = CONST 
    0xd4c: vd4c(0x20) = CONST 
    0xd50: MSTORE vd4c(0x20), vd4a(0x2)
    0xd51: vd51(0x40) = CONST 
    0xd56: vd56 = SHA3 vd45(0x0), vd51(0x40)
    0xd5a: SSTORE vd56, vd39_0
    0xd5c: vd5c = MLOAD vd51(0x40)
    0xd5f: MSTORE vd5c, vcd2arg0
    0xd61: vd61 = MLOAD vd51(0x40)
    0xd64: vd64(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0xd89: vd89 = SUB vd5c, vd61
    0xd8a: vd8a = ADD vd89, vd4c(0x20)
    0xd8c: LOG2 vd61, vd8a, vd64(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), vd44
    0xd8d: vd8d(0x40) = CONST 
    0xd90: vd90 = MLOAD vd8d(0x40)
    0xd93: MSTORE vd90, vcd2arg0
    0xd95: vd95 = MLOAD vd8d(0x40)
    0xd96: vd96(0x1) = CONST 
    0xd98: vd98(0xa0) = CONST 
    0xd9a: vd9a(0x2) = CONST 
    0xd9c: vd9c(0x10000000000000000000000000000000000000000) = EXP vd9a(0x2), vd98(0xa0)
    0xd9d: vd9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd9c(0x10000000000000000000000000000000000000000), vd96(0x1)
    0xd9f: vd9f = AND vcd2arg1, vd9d(0xffffffffffffffffffffffffffffffffffffffff)
    0xda1: vda1(0x0) = CONST 
    0xda4: vda4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xdc8: vdc8 = SUB vd90, vd95
    0xdc9: vdc9(0x20) = CONST 
    0xdcb: vdcb = ADD vdc9(0x20), vdc8
    0xdcd: LOG3 vd95, vdcb, vda4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vda1(0x0), vd9f
    0xdcf: vdcf(0x1) = CONST 
    0xdd1: vdd1(0x115ba) = CONST 
    0xdd4: JUMP vdd1(0x115ba)

    Begin block 0x115ba
    prev=[0xd3a], succ=[]
    =================================
    0x115bf: RETURNPRIVATE vcd2arg2, vdcf(0x1)

}

function 0xdec(vdecarg0, vdecarg1, vdecarg2) private {
    Begin block 0xdec
    prev=[], succ=[0xdf9, 0xe08]
    =================================
    0xded: vded(0x0) = CONST 
    0xdf1: vdf1 = MUL vdecarg0, vdecarg1
    0xdf3: vdf3 = ISZERO vdecarg1
    0xdf5: vdf5(0xe08) = CONST 
    0xdf8: JUMPI vdf5(0xe08), vdf3

    Begin block 0xdf9
    prev=[0xdec], succ=[0xe04, 0xe05]
    =================================
    0xdfe: vdfe = ISZERO vdecarg1
    0xdff: vdff = ISZERO vdfe
    0xe00: ve00(0xe05) = CONST 
    0xe03: JUMPI ve00(0xe05), vdff

    Begin block 0xe04
    prev=[0xdf9], succ=[]
    =================================
    0xe04: THROW 

    Begin block 0xe05
    prev=[0xdf9], succ=[0xe08]
    =================================
    0xe06: ve06 = DIV vdf1, vdecarg1
    0xe07: ve07 = EQ ve06, vdecarg0
    0x6ce6: v6ce6(0xe08) = CONST 
    0x6d06: JUMP v6ce6(0xe08)

    Begin block 0xe08
    prev=[0xdec, 0xe05], succ=[0xe0f, 0x115df]
    =================================
    0xe08_0x0: ve08_0 = PHI vdf3, ve07
    0xe09: ve09 = ISZERO ve08_0
    0xe0a: ve0a = ISZERO ve09
    0xe0b: ve0b(0x115df) = CONST 
    0xe0e: JUMPI ve0b(0x115df), ve0a

    Begin block 0xe0f
    prev=[0xe08], succ=[]
    =================================
    0xe0f: THROW 

    Begin block 0x115df
    prev=[0xe08], succ=[]
    =================================
    0x115e5: RETURNPRIVATE vdecarg2, vdf1

}

function 0xe17(ve17arg0, ve17arg1, ve17arg2) private {
    Begin block 0xe17
    prev=[], succ=[0xe22, 0xe23]
    =================================
    0xe18: ve18(0x0) = CONST 
    0xe1c: ve1c = GT ve17arg0, ve17arg1
    0xe1d: ve1d = ISZERO ve1c
    0xe1e: ve1e(0xe23) = CONST 
    0xe21: JUMPI ve1e(0xe23), ve1d

    Begin block 0xe22
    prev=[0xe17], succ=[]
    =================================
    0xe22: THROW 

    Begin block 0xe23
    prev=[0xe17], succ=[]
    =================================
    0xe26: ve26 = SUB ve17arg1, ve17arg0
    0xe28: RETURNPRIVATE ve17arg2, ve26

}

function 0xe29(ve29arg0, ve29arg1, ve29arg2) private {
    Begin block 0xe29
    prev=[], succ=[0xe37, 0x11605]
    =================================
    0xe2a: ve2a(0x0) = CONST 
    0xe2e: ve2e = ADD ve29arg0, ve29arg1
    0xe31: ve31 = LT ve2e, ve29arg1
    0xe32: ve32 = ISZERO ve31
    0xe33: ve33(0x11605) = CONST 
    0xe36: JUMPI ve33(0x11605), ve32

    Begin block 0xe37
    prev=[0xe29], succ=[]
    =================================
    0xe37: THROW 

    Begin block 0x11605
    prev=[0xe29], succ=[]
    =================================
    0x1160b: RETURNPRIVATE ve29arg2, ve2e

}

