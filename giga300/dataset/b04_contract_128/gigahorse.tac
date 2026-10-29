// ---- Gigahorse recovered facts ----
// Contract: b04_contract_128
// Public functions (19):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   failsOf(address)  [0x753ded15]
//   fallback()  [0x00000000]
//   fee()  [0xddca3f43]
//   minReward()  [0xba16d600]
//   minted()  [0x4f02c420]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   reducer()  [0x65fddc81]
//   successesOf(address)  [0xcd9354e4]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawEther()  [0x7362377b]
// Storage (15 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xc, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xd, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xe, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (4):
//   fallback() guarded by 0xb
//   transferFrom(address,address,uint256) guarded by 0xe
//   transferOwnership(address) guarded by stor0x9_0_19 [owner/access-guarded]
//   withdrawEther() guarded by stor0x9_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x308b6]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x24ab6: v24ab6(0x308b6) = CONST 
    0x24ad6: JUMPI v24ab6(0x308b6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x312b6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x254b6: v254b6(0x312b6) = CONST 
    0x254d6: JUMPI v254b6(0x312b6), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x31cb6]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x25eb6: v25eb6(0x31cb6) = CONST 
    0x25ed6: JUMPI v25eb6(0x31cb6), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x326b6]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x268b6: v268b6(0x326b6) = CONST 
    0x268d6: JUMPI v268b6(0x326b6), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x330b6]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x272b6: v272b6(0x330b6) = CONST 
    0x272d6: JUMPI v272b6(0x330b6), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x33ab6]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x27cb6: v27cb6(0x33ab6) = CONST 
    0x27cd6: JUMPI v27cb6(0x33ab6), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x344b6]
    =================================
    0x6d: v6d(0x4f02c420) = CONST 
    0x72: v72 = EQ v6d(0x4f02c420), v34
    0x286b6: v286b6(0x344b6) = CONST 
    0x286d6: JUMPI v286b6(0x344b6), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x34eb6]
    =================================
    0x78: v78(0x65fddc81) = CONST 
    0x7d: v7d = EQ v78(0x65fddc81), v34
    0x290b6: v290b6(0x34eb6) = CONST 
    0x290d6: JUMPI v290b6(0x34eb6), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x358b6]
    =================================
    0x83: v83(0x70a08231) = CONST 
    0x88: v88 = EQ v83(0x70a08231), v34
    0x29ab6: v29ab6(0x358b6) = CONST 
    0x29ad6: JUMPI v29ab6(0x358b6), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x362b6]
    =================================
    0x8e: v8e(0x7362377b) = CONST 
    0x93: v93 = EQ v8e(0x7362377b), v34
    0x2a4b6: v2a4b6(0x362b6) = CONST 
    0x2a4d6: JUMPI v2a4b6(0x362b6), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x36cb6]
    =================================
    0x99: v99(0x753ded15) = CONST 
    0x9e: v9e = EQ v99(0x753ded15), v34
    0x2aeb6: v2aeb6(0x36cb6) = CONST 
    0x2aed6: JUMPI v2aeb6(0x36cb6), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x376b6]
    =================================
    0xa4: va4(0x8da5cb5b) = CONST 
    0xa9: va9 = EQ va4(0x8da5cb5b), v34
    0x2b8b6: v2b8b6(0x376b6) = CONST 
    0x2b8d6: JUMPI v2b8b6(0x376b6), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x380b6]
    =================================
    0xaf: vaf(0x95d89b41) = CONST 
    0xb4: vb4 = EQ vaf(0x95d89b41), v34
    0x2c2b6: v2c2b6(0x380b6) = CONST 
    0x2c2d6: JUMPI v2c2b6(0x380b6), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x38ab6]
    =================================
    0xba: vba(0xa9059cbb) = CONST 
    0xbf: vbf = EQ vba(0xa9059cbb), v34
    0x2ccb6: v2ccb6(0x38ab6) = CONST 
    0x2ccd6: JUMPI v2ccb6(0x38ab6), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x394b6]
    =================================
    0xc5: vc5(0xba16d600) = CONST 
    0xca: vca = EQ vc5(0xba16d600), v34
    0x2d6b6: v2d6b6(0x394b6) = CONST 
    0x2d6d6: JUMPI v2d6b6(0x394b6), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x39eb6]
    =================================
    0xd0: vd0(0xcd9354e4) = CONST 
    0xd5: vd5 = EQ vd0(0xcd9354e4), v34
    0x2e0b6: v2e0b6(0x39eb6) = CONST 
    0x2e0d6: JUMPI v2e0b6(0x39eb6), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3a8b6]
    =================================
    0xdb: vdb(0xdd62ed3e) = CONST 
    0xe0: ve0 = EQ vdb(0xdd62ed3e), v34
    0x2eab6: v2eab6(0x3a8b6) = CONST 
    0x2ead6: JUMPI v2eab6(0x3a8b6), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x3b2b6]
    =================================
    0xe6: ve6(0xddca3f43) = CONST 
    0xeb: veb = EQ ve6(0xddca3f43), v34
    0x2f4b6: v2f4b6(0x3b2b6) = CONST 
    0x2f4d6: JUMPI v2f4b6(0x3b2b6), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0x308b6, 0x3bcb6]
    =================================
    0xf1: vf1(0xf2fde38b) = CONST 
    0xf6: vf6 = EQ vf1(0xf2fde38b), v34
    0x2feb6: v2feb6(0x3bcb6) = CONST 
    0x2fed6: JUMPI v2feb6(0x3bcb6), vf6

    Begin block 0x308b6
    prev=[0x0, 0xf0], succ=[]
    =================================
    0x308d6: v308d6(0xfb) = CONST 
    0x308f6: CALLPRIVATE v308d6(0xfb)

    Begin block 0x3bcb6
    prev=[0xf0], succ=[]
    =================================
    0x3bcd6: v3bcd6(0x547) = CONST 
    0x3bcf6: CALLPRIVATE v3bcd6(0x547)

    Begin block 0x3b2b6
    prev=[0xe5], succ=[]
    =================================
    0x3b2d6: v3b2d6(0x534) = CONST 
    0x3b2f6: CALLPRIVATE v3b2d6(0x534)

    Begin block 0x3a8b6
    prev=[0xda], succ=[]
    =================================
    0x3a8d6: v3a8d6(0x50f) = CONST 
    0x3a8f6: CALLPRIVATE v3a8d6(0x50f)

    Begin block 0x39eb6
    prev=[0xcf], succ=[]
    =================================
    0x39ed6: v39ed6(0x4f0) = CONST 
    0x39ef6: CALLPRIVATE v39ed6(0x4f0)

    Begin block 0x394b6
    prev=[0xc4], succ=[]
    =================================
    0x394d6: v394d6(0x4dd) = CONST 
    0x394f6: CALLPRIVATE v394d6(0x4dd)

    Begin block 0x38ab6
    prev=[0xb9], succ=[]
    =================================
    0x38ad6: v38ad6(0x4bb) = CONST 
    0x38af6: CALLPRIVATE v38ad6(0x4bb)

    Begin block 0x380b6
    prev=[0xae], succ=[]
    =================================
    0x380d6: v380d6(0x4a8) = CONST 
    0x380f6: CALLPRIVATE v380d6(0x4a8)

    Begin block 0x376b6
    prev=[0xa3], succ=[]
    =================================
    0x376d6: v376d6(0x479) = CONST 
    0x376f6: CALLPRIVATE v376d6(0x479)

    Begin block 0x36cb6
    prev=[0x98], succ=[]
    =================================
    0x36cd6: v36cd6(0x45a) = CONST 
    0x36cf6: CALLPRIVATE v36cd6(0x45a)

    Begin block 0x362b6
    prev=[0x8d], succ=[]
    =================================
    0x362d6: v362d6(0x445) = CONST 
    0x362f6: CALLPRIVATE v362d6(0x445)

    Begin block 0x358b6
    prev=[0x82], succ=[]
    =================================
    0x358d6: v358d6(0x426) = CONST 
    0x358f6: CALLPRIVATE v358d6(0x426)

    Begin block 0x34eb6
    prev=[0x77], succ=[]
    =================================
    0x34ed6: v34ed6(0x413) = CONST 
    0x34ef6: CALLPRIVATE v34ed6(0x413)

    Begin block 0x344b6
    prev=[0x6c], succ=[]
    =================================
    0x344d6: v344d6(0x400) = CONST 
    0x344f6: CALLPRIVATE v344d6(0x400)

    Begin block 0x33ab6
    prev=[0x61], succ=[]
    =================================
    0x33ad6: v33ad6(0x3d7) = CONST 
    0x33af6: CALLPRIVATE v33ad6(0x3d7)

    Begin block 0x330b6
    prev=[0x56], succ=[]
    =================================
    0x330d6: v330d6(0x3af) = CONST 
    0x330f6: CALLPRIVATE v330d6(0x3af)

    Begin block 0x326b6
    prev=[0x4b], succ=[]
    =================================
    0x326d6: v326d6(0x38a) = CONST 
    0x326f6: CALLPRIVATE v326d6(0x38a)

    Begin block 0x31cb6
    prev=[0x40], succ=[]
    =================================
    0x31cd6: v31cd6(0x354) = CONST 
    0x31cf6: CALLPRIVATE v31cd6(0x354)

    Begin block 0x312b6
    prev=[0xd], succ=[]
    =================================
    0x312d6: v312d6(0x2ca) = CONST 
    0x312f6: CALLPRIVATE v312d6(0x2ca)

}

function name()() public {
    Begin block 0x2ca
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2cb: v2cb = CALLVALUE 
    0x2cc: v2cc = ISZERO v2cb
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2ca], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2ca], succ=[0xb1e0]
    =================================
    0x2d6: v2d6(0xb1e0) = CONST 
    0x2d9: v2d9(0x66c) = CONST 
    0x2dc: v2dc_0, v2dc_1 = CALLPRIVATE v2d9(0x66c), v2d6(0xb1e0)

    Begin block 0xb1e0
    prev=[0x2d5], succ=[0x3010x2ca]
    =================================
    0xb1e1: vb1e1(0x40) = CONST 
    0xb1e3: vb1e3 = MLOAD vb1e1(0x40)
    0xb1e4: vb1e4(0x20) = CONST 
    0xb1e8: MSTORE vb1e3, vb1e4(0x20)
    0xb1ec: vb1ec = ADD vb1e3, vb1e4(0x20)
    0xb1f0: vb1f0 = MLOAD v2dc_0
    0xb1f2: MSTORE vb1ec, vb1f0
    0xb1f3: vb1f3(0x20) = CONST 
    0xb1f5: vb1f5 = ADD vb1f3(0x20), vb1ec
    0xb1f9: vb1f9 = MLOAD v2dc_0
    0xb1fb: vb1fb(0x20) = CONST 
    0xb1fd: vb1fd = ADD vb1fb(0x20), v2dc_0
    0xb202: vb202(0x0) = CONST 
    0xe9c3: ve9c3(0x301) = CONST 
    0xe9e3: JUMP ve9c3(0x301)

    Begin block 0x3010x2ca
    prev=[0xb1e0, 0x30a0x2ca], succ=[0x3190x2ca, 0x30a0x2ca]
    =================================
    0x3010x2ca_0x0: v3012ca_0 = PHI vb202(0x0), v2ca314
    0x3040x2ca: v2ca304 = LT v3012ca_0, vb1f9
    0x3050x2ca: v2ca305 = ISZERO v2ca304
    0x3060x2ca: v2ca306(0x319) = CONST 
    0x3090x2ca: JUMPI v2ca306(0x319), v2ca305

    Begin block 0x3190x2ca
    prev=[0x3010x2ca], succ=[0x32d0x2ca, 0x3460x2ca]
    =================================
    0x3220x2ca: v2ca322 = ADD vb1f9, vb1f5
    0x3240x2ca: v2ca324(0x1f) = CONST 
    0x3260x2ca: v2ca326 = AND v2ca324(0x1f), vb1f9
    0x3280x2ca: v2ca328 = ISZERO v2ca326
    0x3290x2ca: v2ca329(0x346) = CONST 
    0x32c0x2ca: JUMPI v2ca329(0x346), v2ca328

    Begin block 0x32d0x2ca
    prev=[0x3190x2ca], succ=[0x3460x2ca]
    =================================
    0x32f0x2ca: v2ca32f = SUB v2ca322, v2ca326
    0x3310x2ca: v2ca331 = MLOAD v2ca32f
    0x3320x2ca: v2ca332(0x1) = CONST 
    0x3350x2ca: v2ca335(0x20) = CONST 
    0x3370x2ca: v2ca337 = SUB v2ca335(0x20), v2ca326
    0x3380x2ca: v2ca338(0x100) = CONST 
    0x33b0x2ca: v2ca33b = EXP v2ca338(0x100), v2ca337
    0x33c0x2ca: v2ca33c = SUB v2ca33b, v2ca332(0x1)
    0x33d0x2ca: v2ca33d = NOT v2ca33c
    0x33e0x2ca: v2ca33e = AND v2ca33d, v2ca331
    0x3400x2ca: MSTORE v2ca32f, v2ca33e
    0x3410x2ca: v2ca341(0x20) = CONST 
    0x3430x2ca: v2ca343 = ADD v2ca341(0x20), v2ca32f
    0x44c00x2ca: v2ca44c0(0x346) = CONST 
    0x44e00x2ca: JUMP v2ca44c0(0x346)

    Begin block 0x3460x2ca
    prev=[0x3190x2ca, 0x32d0x2ca], succ=[]
    =================================
    0x3460x2ca_0x1: v3462ca_1 = PHI v2ca343, v2ca322
    0x34c0x2ca: v2ca34c(0x40) = CONST 
    0x34e0x2ca: v2ca34e = MLOAD v2ca34c(0x40)
    0x3510x2ca: v2ca351 = SUB v3462ca_1, v2ca34e
    0x3530x2ca: RETURN v2ca34e, v2ca351

    Begin block 0x30a0x2ca
    prev=[0x3010x2ca], succ=[0x3010x2ca]
    =================================
    0x30a0x2ca_0x0: v30a2ca_0 = PHI vb202(0x0), v2ca314
    0x30c0x2ca: v2ca30c = ADD vb1fd, v30a2ca_0
    0x30d0x2ca: v2ca30d = MLOAD v2ca30c
    0x3100x2ca: v2ca310 = ADD v30a2ca_0, vb1f5
    0x3110x2ca: MSTORE v2ca310, v2ca30d
    0x3120x2ca: v2ca312(0x20) = CONST 
    0x3140x2ca: v2ca314 = ADD v2ca312(0x20), v30a2ca_0
    0x3150x2ca: v2ca315(0x301) = CONST 
    0x3180x2ca: JUMP v2ca315(0x301)

}

function approve(address,uint256)() public {
    Begin block 0x354
    prev=[], succ=[0x35b, 0x35f]
    =================================
    0x355: v355 = CALLVALUE 
    0x356: v356 = ISZERO v355
    0x357: v357(0x35f) = CONST 
    0x35a: JUMPI v357(0x35f), v356

    Begin block 0x35b
    prev=[0x354], succ=[]
    =================================
    0x35b: v35b(0x0) = CONST 
    0x35e: REVERT v35b(0x0), v35b(0x0)

    Begin block 0x35f
    prev=[0x354], succ=[0x70a]
    =================================
    0x360: v360(0xea03) = CONST 
    0x363: v363(0x1) = CONST 
    0x365: v365(0xa0) = CONST 
    0x367: v367(0x2) = CONST 
    0x369: v369(0x10000000000000000000000000000000000000000) = EXP v367(0x2), v365(0xa0)
    0x36a: v36a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v369(0x10000000000000000000000000000000000000000), v363(0x1)
    0x36b: v36b(0x4) = CONST 
    0x36d: v36d = CALLDATALOAD v36b(0x4)
    0x36e: v36e = AND v36d, v36a(0xffffffffffffffffffffffffffffffffffffffff)
    0x36f: v36f(0x24) = CONST 
    0x371: v371 = CALLDATALOAD v36f(0x24)
    0x372: v372(0x70a) = CONST 
    0x375: JUMP v372(0x70a)

    Begin block 0x70a
    prev=[0x35f], succ=[0xea03]
    =================================
    0x70b: v70b(0x1) = CONST 
    0x70d: v70d(0xa0) = CONST 
    0x70f: v70f(0x2) = CONST 
    0x711: v711(0x10000000000000000000000000000000000000000) = EXP v70f(0x2), v70d(0xa0)
    0x712: v712(0xffffffffffffffffffffffffffffffffffffffff) = SUB v711(0x10000000000000000000000000000000000000000), v70b(0x1)
    0x713: v713 = CALLER 
    0x715: v715 = AND v712(0xffffffffffffffffffffffffffffffffffffffff), v713
    0x716: v716(0x0) = CONST 
    0x71a: MSTORE v716(0x0), v715
    0x71b: v71b(0xe) = CONST 
    0x71d: v71d(0x20) = CONST 
    0x721: MSTORE v71d(0x20), v71b(0xe)
    0x722: v722(0x40) = CONST 
    0x726: v726 = SHA3 v716(0x0), v722(0x40)
    0x729: v729 = AND v36e, v712(0xffffffffffffffffffffffffffffffffffffffff)
    0x72b: MSTORE v716(0x0), v729
    0x72e: MSTORE v71d(0x20), v726
    0x72f: v72f = SHA3 v716(0x0), v722(0x40)
    0x732: SSTORE v72f, v371
    0x733: v733(0x1) = CONST 
    0x739: JUMP v360(0xea03)

    Begin block 0xea03
    prev=[0x70a], succ=[]
    =================================
    0xea04: vea04(0x40) = CONST 
    0xea06: vea06 = MLOAD vea04(0x40)
    0xea08: vea08 = ISZERO v733(0x1)
    0xea09: vea09 = ISZERO vea08
    0xea0b: MSTORE vea06, vea09
    0xea0c: vea0c(0x20) = CONST 
    0xea0e: vea0e = ADD vea0c(0x20), vea06
    0xea0f: vea0f(0x40) = CONST 
    0xea11: vea11 = MLOAD vea0f(0x40)
    0xea14: vea14 = SUB vea0e, vea11
    0xea16: RETURN vea11, vea14

}

function totalSupply()() public {
    Begin block 0x38a
    prev=[], succ=[0x391, 0x395]
    =================================
    0x38b: v38b = CALLVALUE 
    0x38c: v38c = ISZERO v38b
    0x38d: v38d(0x395) = CONST 
    0x390: JUMPI v38d(0x395), v38c

    Begin block 0x391
    prev=[0x38a], succ=[]
    =================================
    0x391: v391(0x0) = CONST 
    0x394: REVERT v391(0x0), v391(0x0)

    Begin block 0x395
    prev=[0x38a], succ=[0x73a]
    =================================
    0x396: v396(0xea36) = CONST 
    0x399: v399(0x73a) = CONST 
    0x39c: JUMP v399(0x73a)

    Begin block 0x73a
    prev=[0x395], succ=[0xea36]
    =================================
    0x73b: v73b(0x3) = CONST 
    0x73d: v73d = SLOAD v73b(0x3)
    0x73f: JUMP v396(0xea36)

    Begin block 0xea36
    prev=[0x73a], succ=[]
    =================================
    0xea37: vea37(0x40) = CONST 
    0xea39: vea39 = MLOAD vea37(0x40)
    0xea3c: MSTORE vea39, v73d
    0xea3d: vea3d(0x20) = CONST 
    0xea3f: vea3f = ADD vea3d(0x20), vea39
    0xea40: vea40(0x40) = CONST 
    0xea42: vea42 = MLOAD vea40(0x40)
    0xea45: vea45 = SUB vea3f, vea42
    0xea47: RETURN vea42, vea45

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x3af
    prev=[], succ=[0x3b6, 0x3ba]
    =================================
    0x3b0: v3b0 = CALLVALUE 
    0x3b1: v3b1 = ISZERO v3b0
    0x3b2: v3b2(0x3ba) = CONST 
    0x3b5: JUMPI v3b2(0x3ba), v3b1

    Begin block 0x3b6
    prev=[0x3af], succ=[]
    =================================
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: REVERT v3b6(0x0), v3b6(0x0)

    Begin block 0x3ba
    prev=[0x3af], succ=[0x740]
    =================================
    0x3bb: v3bb(0xea67) = CONST 
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6(0x4) = CONST 
    0x3c8: v3c8 = CALLDATALOAD v3c6(0x4)
    0x3ca: v3ca = AND v3c5(0xffffffffffffffffffffffffffffffffffffffff), v3c8
    0x3cc: v3cc(0x24) = CONST 
    0x3ce: v3ce = CALLDATALOAD v3cc(0x24)
    0x3cf: v3cf = AND v3ce, v3c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d0: v3d0(0x44) = CONST 
    0x3d2: v3d2 = CALLDATALOAD v3d0(0x44)
    0x3d3: v3d3(0x740) = CONST 
    0x3d6: JUMP v3d3(0x740)

    Begin block 0x740
    prev=[0x3ba], succ=[0x771, 0x775]
    =================================
    0x741: v741(0x1) = CONST 
    0x743: v743(0xa0) = CONST 
    0x745: v745(0x2) = CONST 
    0x747: v747(0x10000000000000000000000000000000000000000) = EXP v745(0x2), v743(0xa0)
    0x748: v748(0xffffffffffffffffffffffffffffffffffffffff) = SUB v747(0x10000000000000000000000000000000000000000), v741(0x1)
    0x74b: v74b = AND v3ca, v748(0xffffffffffffffffffffffffffffffffffffffff)
    0x74c: v74c(0x0) = CONST 
    0x750: MSTORE v74c(0x0), v74b
    0x751: v751(0xe) = CONST 
    0x753: v753(0x20) = CONST 
    0x757: MSTORE v753(0x20), v751(0xe)
    0x758: v758(0x40) = CONST 
    0x75c: v75c = SHA3 v74c(0x0), v758(0x40)
    0x75d: v75d = CALLER 
    0x760: v760 = AND v748(0xffffffffffffffffffffffffffffffffffffffff), v75d
    0x762: MSTORE v74c(0x0), v760
    0x765: MSTORE v753(0x20), v75c
    0x768: v768 = SHA3 v74c(0x0), v758(0x40)
    0x769: v769 = SLOAD v768
    0x76b: v76b = GT v3d2, v769
    0x76c: v76c = ISZERO v76b
    0x76d: v76d(0x775) = CONST 
    0x770: JUMPI v76d(0x775), v76c

    Begin block 0x771
    prev=[0x740], succ=[]
    =================================
    0x771: v771(0x0) = CONST 
    0x774: REVERT v771(0x0), v771(0x0)

    Begin block 0x775
    prev=[0x740], succ=[0x7ad]
    =================================
    0x776: v776(0x1) = CONST 
    0x778: v778(0xa0) = CONST 
    0x77a: v77a(0x2) = CONST 
    0x77c: v77c(0x10000000000000000000000000000000000000000) = EXP v77a(0x2), v778(0xa0)
    0x77d: v77d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77c(0x10000000000000000000000000000000000000000), v776(0x1)
    0x780: v780 = AND v3ca, v77d(0xffffffffffffffffffffffffffffffffffffffff)
    0x781: v781(0x0) = CONST 
    0x785: MSTORE v781(0x0), v780
    0x786: v786(0xe) = CONST 
    0x788: v788(0x20) = CONST 
    0x78c: MSTORE v788(0x20), v786(0xe)
    0x78d: v78d(0x40) = CONST 
    0x791: v791 = SHA3 v781(0x0), v78d(0x40)
    0x792: v792 = CALLER 
    0x795: v795 = AND v77d(0xffffffffffffffffffffffffffffffffffffffff), v792
    0x797: MSTORE v781(0x0), v795
    0x79a: MSTORE v788(0x20), v791
    0x79b: v79b = SHA3 v781(0x0), v78d(0x40)
    0x79d: v79d = SLOAD v79b
    0x7a0: v7a0 = SUB v79d, v3d2
    0x7a2: SSTORE v79b, v7a0
    0x7a3: v7a3(0x7ad) = CONST 
    0x7a9: v7a9(0x566) = CONST 
    0x7ac: CALLPRIVATE v7a9(0x566), v3d2, v3cf, v3ca, v7a3(0x7ad)

    Begin block 0x7ad
    prev=[0x775], succ=[0xea67]
    =================================
    0x7af: v7af(0x1) = CONST 
    0x7b6: JUMP v3bb(0xea67)

    Begin block 0xea67
    prev=[0x7ad], succ=[]
    =================================
    0xea68: vea68(0x40) = CONST 
    0xea6a: vea6a = MLOAD vea68(0x40)
    0xea6c: vea6c = ISZERO v7af(0x1)
    0xea6d: vea6d = ISZERO vea6c
    0xea6f: MSTORE vea6a, vea6d
    0xea70: vea70(0x20) = CONST 
    0xea72: vea72 = ADD vea70(0x20), vea6a
    0xea73: vea73(0x40) = CONST 
    0xea75: vea75 = MLOAD vea73(0x40)
    0xea78: vea78 = SUB vea72, vea75
    0xea7a: RETURN vea75, vea78

}

function decimals()() public {
    Begin block 0x3d7
    prev=[], succ=[0x3de, 0x3e2]
    =================================
    0x3d8: v3d8 = CALLVALUE 
    0x3d9: v3d9 = ISZERO v3d8
    0x3da: v3da(0x3e2) = CONST 
    0x3dd: JUMPI v3da(0x3e2), v3d9

    Begin block 0x3de
    prev=[0x3d7], succ=[]
    =================================
    0x3de: v3de(0x0) = CONST 
    0x3e1: REVERT v3de(0x0), v3de(0x0)

    Begin block 0x3e2
    prev=[0x3d7], succ=[0x7b7]
    =================================
    0x3e3: v3e3(0x3ea) = CONST 
    0x3e6: v3e6(0x7b7) = CONST 
    0x3e9: JUMP v3e6(0x7b7)

    Begin block 0x7b7
    prev=[0x3e2], succ=[0x3ea]
    =================================
    0x7b8: v7b8(0x2) = CONST 
    0x7ba: v7ba = SLOAD v7b8(0x2)
    0x7bb: v7bb(0xff) = CONST 
    0x7bd: v7bd = AND v7bb(0xff), v7ba
    0x7bf: JUMP v3e3(0x3ea)

    Begin block 0x3ea
    prev=[0x7b7], succ=[]
    =================================
    0x3eb: v3eb(0x40) = CONST 
    0x3ed: v3ed = MLOAD v3eb(0x40)
    0x3ee: v3ee(0xff) = CONST 
    0x3f2: v3f2 = AND v7bd, v3ee(0xff)
    0x3f4: MSTORE v3ed, v3f2
    0x3f5: v3f5(0x20) = CONST 
    0x3f7: v3f7 = ADD v3f5(0x20), v3ed
    0x3f8: v3f8(0x40) = CONST 
    0x3fa: v3fa = MLOAD v3f8(0x40)
    0x3fd: v3fd = SUB v3f7, v3fa
    0x3ff: RETURN v3fa, v3fd

}

function minted()() public {
    Begin block 0x400
    prev=[], succ=[0x407, 0x40b]
    =================================
    0x401: v401 = CALLVALUE 
    0x402: v402 = ISZERO v401
    0x403: v403(0x40b) = CONST 
    0x406: JUMPI v403(0x40b), v402

    Begin block 0x407
    prev=[0x400], succ=[]
    =================================
    0x407: v407(0x0) = CONST 
    0x40a: REVERT v407(0x0), v407(0x0)

    Begin block 0x40b
    prev=[0x400], succ=[0x7c0]
    =================================
    0x40c: v40c(0xea9a) = CONST 
    0x40f: v40f(0x7c0) = CONST 
    0x412: JUMP v40f(0x7c0)

    Begin block 0x7c0
    prev=[0x40b], succ=[0xea9a]
    =================================
    0x7c1: v7c1(0x4) = CONST 
    0x7c3: v7c3 = SLOAD v7c1(0x4)
    0x7c5: JUMP v40c(0xea9a)

    Begin block 0xea9a
    prev=[0x7c0], succ=[]
    =================================
    0xea9b: vea9b(0x40) = CONST 
    0xea9d: vea9d = MLOAD vea9b(0x40)
    0xeaa0: MSTORE vea9d, v7c3
    0xeaa1: veaa1(0x20) = CONST 
    0xeaa3: veaa3 = ADD veaa1(0x20), vea9d
    0xeaa4: veaa4(0x40) = CONST 
    0xeaa6: veaa6 = MLOAD veaa4(0x40)
    0xeaa9: veaa9 = SUB veaa3, veaa6
    0xeaab: RETURN veaa6, veaa9

}

function reducer()() public {
    Begin block 0x413
    prev=[], succ=[0x41a, 0x41e]
    =================================
    0x414: v414 = CALLVALUE 
    0x415: v415 = ISZERO v414
    0x416: v416(0x41e) = CONST 
    0x419: JUMPI v416(0x41e), v415

    Begin block 0x41a
    prev=[0x413], succ=[]
    =================================
    0x41a: v41a(0x0) = CONST 
    0x41d: REVERT v41a(0x0), v41a(0x0)

    Begin block 0x41e
    prev=[0x413], succ=[0x7c6]
    =================================
    0x41f: v41f(0xeacb) = CONST 
    0x422: v422(0x7c6) = CONST 
    0x425: JUMP v422(0x7c6)

    Begin block 0x7c6
    prev=[0x41e], succ=[0xeacb]
    =================================
    0x7c7: v7c7(0x7) = CONST 
    0x7c9: v7c9 = SLOAD v7c7(0x7)
    0x7cb: JUMP v41f(0xeacb)

    Begin block 0xeacb
    prev=[0x7c6], succ=[]
    =================================
    0xeacc: veacc(0x40) = CONST 
    0xeace: veace = MLOAD veacc(0x40)
    0xead1: MSTORE veace, v7c9
    0xead2: vead2(0x20) = CONST 
    0xead4: vead4 = ADD vead2(0x20), veace
    0xead5: vead5(0x40) = CONST 
    0xead7: vead7 = MLOAD vead5(0x40)
    0xeada: veada = SUB vead4, vead7
    0xeadc: RETURN vead7, veada

}

function balanceOf(address)() public {
    Begin block 0x426
    prev=[], succ=[0x42d, 0x431]
    =================================
    0x427: v427 = CALLVALUE 
    0x428: v428 = ISZERO v427
    0x429: v429(0x431) = CONST 
    0x42c: JUMPI v429(0x431), v428

    Begin block 0x42d
    prev=[0x426], succ=[]
    =================================
    0x42d: v42d(0x0) = CONST 
    0x430: REVERT v42d(0x0), v42d(0x0)

    Begin block 0x431
    prev=[0x426], succ=[0x7cc]
    =================================
    0x432: v432(0xeafc) = CONST 
    0x435: v435(0x1) = CONST 
    0x437: v437(0xa0) = CONST 
    0x439: v439(0x2) = CONST 
    0x43b: v43b(0x10000000000000000000000000000000000000000) = EXP v439(0x2), v437(0xa0)
    0x43c: v43c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v43b(0x10000000000000000000000000000000000000000), v435(0x1)
    0x43d: v43d(0x4) = CONST 
    0x43f: v43f = CALLDATALOAD v43d(0x4)
    0x440: v440 = AND v43f, v43c(0xffffffffffffffffffffffffffffffffffffffff)
    0x441: v441(0x7cc) = CONST 
    0x444: JUMP v441(0x7cc)

    Begin block 0x7cc
    prev=[0x431], succ=[0xeafc]
    =================================
    0x7cd: v7cd(0xb) = CONST 
    0x7cf: v7cf(0x20) = CONST 
    0x7d1: MSTORE v7cf(0x20), v7cd(0xb)
    0x7d2: v7d2(0x0) = CONST 
    0x7d6: MSTORE v7d2(0x0), v440
    0x7d7: v7d7(0x40) = CONST 
    0x7da: v7da = SHA3 v7d2(0x0), v7d7(0x40)
    0x7db: v7db = SLOAD v7da
    0x7dd: JUMP v432(0xeafc)

    Begin block 0xeafc
    prev=[0x7cc], succ=[]
    =================================
    0xeafd: veafd(0x40) = CONST 
    0xeaff: veaff = MLOAD veafd(0x40)
    0xeb02: MSTORE veaff, v7db
    0xeb03: veb03(0x20) = CONST 
    0xeb05: veb05 = ADD veb03(0x20), veaff
    0xeb06: veb06(0x40) = CONST 
    0xeb08: veb08 = MLOAD veb06(0x40)
    0xeb0b: veb0b = SUB veb05, veb08
    0xeb0d: RETURN veb08, veb0b

}

function withdrawEther()() public {
    Begin block 0x445
    prev=[], succ=[0x44c, 0x450]
    =================================
    0x446: v446 = CALLVALUE 
    0x447: v447 = ISZERO v446
    0x448: v448(0x450) = CONST 
    0x44b: JUMPI v448(0x450), v447

    Begin block 0x44c
    prev=[0x445], succ=[]
    =================================
    0x44c: v44c(0x0) = CONST 
    0x44f: REVERT v44c(0x0), v44c(0x0)

    Begin block 0x450
    prev=[0x445], succ=[0x7de]
    =================================
    0x451: v451(0xeb2d) = CONST 
    0x454: v454(0x7de) = CONST 
    0x457: JUMP v454(0x7de)

    Begin block 0x7de
    prev=[0x450], succ=[0x7f5, 0x7f9]
    =================================
    0x7df: v7df(0x9) = CONST 
    0x7e1: v7e1 = SLOAD v7df(0x9)
    0x7e2: v7e2 = CALLER 
    0x7e3: v7e3(0x1) = CONST 
    0x7e5: v7e5(0xa0) = CONST 
    0x7e7: v7e7(0x2) = CONST 
    0x7e9: v7e9(0x10000000000000000000000000000000000000000) = EXP v7e7(0x2), v7e5(0xa0)
    0x7ea: v7ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e9(0x10000000000000000000000000000000000000000), v7e3(0x1)
    0x7ed: v7ed = AND v7ea(0xffffffffffffffffffffffffffffffffffffffff), v7e2
    0x7ef: v7ef = AND v7e1, v7ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f0: v7f0 = EQ v7ef, v7ed
    0x7f1: v7f1(0x7f9) = CONST 
    0x7f4: JUMPI v7f1(0x7f9), v7f0

    Begin block 0x7f5
    prev=[0x7de], succ=[]
    =================================
    0x7f5: v7f5(0x0) = CONST 
    0x7f8: REVERT v7f5(0x0), v7f5(0x0)

    Begin block 0x7f9
    prev=[0x7de], succ=[0x82e, 0x832]
    =================================
    0x7fa: v7fa(0x9) = CONST 
    0x7fc: v7fc = SLOAD v7fa(0x9)
    0x7fd: v7fd(0xa) = CONST 
    0x7ff: v7ff = SLOAD v7fd(0xa)
    0x800: v800(0x1) = CONST 
    0x802: v802(0xa0) = CONST 
    0x804: v804(0x2) = CONST 
    0x806: v806(0x10000000000000000000000000000000000000000) = EXP v804(0x2), v802(0xa0)
    0x807: v807(0xffffffffffffffffffffffffffffffffffffffff) = SUB v806(0x10000000000000000000000000000000000000000), v800(0x1)
    0x80a: v80a = AND v7fc, v807(0xffffffffffffffffffffffffffffffffffffffff)
    0x80d: v80d = ISZERO v7ff
    0x80e: v80e(0x8fc) = CONST 
    0x811: v811 = MUL v80e(0x8fc), v80d
    0x813: v813(0x40) = CONST 
    0x815: v815 = MLOAD v813(0x40)
    0x816: v816(0x0) = CONST 
    0x818: v818(0x40) = CONST 
    0x81a: v81a = MLOAD v818(0x40)
    0x81d: v81d = SUB v815, v81a
    0x822: v822 = CALL v811, v80a, v7ff, v81a, v81d, v81a, v816(0x0)
    0x828: v828 = ISZERO v822
    0x829: v829 = ISZERO v828
    0x82a: v82a(0x832) = CONST 
    0x82d: JUMPI v82a(0x832), v829

    Begin block 0x82e
    prev=[0x7f9], succ=[]
    =================================
    0x82e: v82e(0x0) = CONST 
    0x831: REVERT v82e(0x0), v82e(0x0)

    Begin block 0x832
    prev=[0x7f9], succ=[0xeb2d]
    =================================
    0x833: v833(0x0) = CONST 
    0x835: v835(0xa) = CONST 
    0x837: SSTORE v835(0xa), v833(0x0)
    0x838: JUMP v451(0xeb2d)

    Begin block 0xeb2d
    prev=[0x832], succ=[]
    =================================
    0xeb2e: STOP 

}

function failsOf(address)() public {
    Begin block 0x45a
    prev=[], succ=[0x461, 0x465]
    =================================
    0x45b: v45b = CALLVALUE 
    0x45c: v45c = ISZERO v45b
    0x45d: v45d(0x465) = CONST 
    0x460: JUMPI v45d(0x465), v45c

    Begin block 0x461
    prev=[0x45a], succ=[]
    =================================
    0x461: v461(0x0) = CONST 
    0x464: REVERT v461(0x0), v461(0x0)

    Begin block 0x465
    prev=[0x45a], succ=[0x839]
    =================================
    0x466: v466(0xeb4e) = CONST 
    0x469: v469(0x1) = CONST 
    0x46b: v46b(0xa0) = CONST 
    0x46d: v46d(0x2) = CONST 
    0x46f: v46f(0x10000000000000000000000000000000000000000) = EXP v46d(0x2), v46b(0xa0)
    0x470: v470(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46f(0x10000000000000000000000000000000000000000), v469(0x1)
    0x471: v471(0x4) = CONST 
    0x473: v473 = CALLDATALOAD v471(0x4)
    0x474: v474 = AND v473, v470(0xffffffffffffffffffffffffffffffffffffffff)
    0x475: v475(0x839) = CONST 
    0x478: JUMP v475(0x839)

    Begin block 0x839
    prev=[0x465], succ=[0xeb4e]
    =================================
    0x83a: v83a(0xd) = CONST 
    0x83c: v83c(0x20) = CONST 
    0x83e: MSTORE v83c(0x20), v83a(0xd)
    0x83f: v83f(0x0) = CONST 
    0x843: MSTORE v83f(0x0), v474
    0x844: v844(0x40) = CONST 
    0x847: v847 = SHA3 v83f(0x0), v844(0x40)
    0x848: v848 = SLOAD v847
    0x84a: JUMP v466(0xeb4e)

    Begin block 0xeb4e
    prev=[0x839], succ=[]
    =================================
    0xeb4f: veb4f(0x40) = CONST 
    0xeb51: veb51 = MLOAD veb4f(0x40)
    0xeb54: MSTORE veb51, v848
    0xeb55: veb55(0x20) = CONST 
    0xeb57: veb57 = ADD veb55(0x20), veb51
    0xeb58: veb58(0x40) = CONST 
    0xeb5a: veb5a = MLOAD veb58(0x40)
    0xeb5d: veb5d = SUB veb57, veb5a
    0xeb5f: RETURN veb5a, veb5d

}

function owner()() public {
    Begin block 0x479
    prev=[], succ=[0x480, 0x484]
    =================================
    0x47a: v47a = CALLVALUE 
    0x47b: v47b = ISZERO v47a
    0x47c: v47c(0x484) = CONST 
    0x47f: JUMPI v47c(0x484), v47b

    Begin block 0x480
    prev=[0x479], succ=[]
    =================================
    0x480: v480(0x0) = CONST 
    0x483: REVERT v480(0x0), v480(0x0)

    Begin block 0x484
    prev=[0x479], succ=[0x84b]
    =================================
    0x485: v485(0x48c) = CONST 
    0x488: v488(0x84b) = CONST 
    0x48b: JUMP v488(0x84b)

    Begin block 0x84b
    prev=[0x484], succ=[0x48c]
    =================================
    0x84c: v84c(0x9) = CONST 
    0x84e: v84e = SLOAD v84c(0x9)
    0x84f: v84f(0x1) = CONST 
    0x851: v851(0xa0) = CONST 
    0x853: v853(0x2) = CONST 
    0x855: v855(0x10000000000000000000000000000000000000000) = EXP v853(0x2), v851(0xa0)
    0x856: v856(0xffffffffffffffffffffffffffffffffffffffff) = SUB v855(0x10000000000000000000000000000000000000000), v84f(0x1)
    0x857: v857 = AND v856(0xffffffffffffffffffffffffffffffffffffffff), v84e
    0x859: JUMP v485(0x48c)

    Begin block 0x48c
    prev=[0x84b], succ=[]
    =================================
    0x48d: v48d(0x40) = CONST 
    0x48f: v48f = MLOAD v48d(0x40)
    0x490: v490(0x1) = CONST 
    0x492: v492(0xa0) = CONST 
    0x494: v494(0x2) = CONST 
    0x496: v496(0x10000000000000000000000000000000000000000) = EXP v494(0x2), v492(0xa0)
    0x497: v497(0xffffffffffffffffffffffffffffffffffffffff) = SUB v496(0x10000000000000000000000000000000000000000), v490(0x1)
    0x49a: v49a = AND v857, v497(0xffffffffffffffffffffffffffffffffffffffff)
    0x49c: MSTORE v48f, v49a
    0x49d: v49d(0x20) = CONST 
    0x49f: v49f = ADD v49d(0x20), v48f
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5 = SUB v49f, v4a2
    0x4a7: RETURN v4a2, v4a5

}

function symbol()() public {
    Begin block 0x4a8
    prev=[], succ=[0x4af, 0x4b3]
    =================================
    0x4a9: v4a9 = CALLVALUE 
    0x4aa: v4aa = ISZERO v4a9
    0x4ab: v4ab(0x4b3) = CONST 
    0x4ae: JUMPI v4ab(0x4b3), v4aa

    Begin block 0x4af
    prev=[0x4a8], succ=[]
    =================================
    0x4af: v4af(0x0) = CONST 
    0x4b2: REVERT v4af(0x0), v4af(0x0)

    Begin block 0x4b3
    prev=[0x4a8], succ=[0xeb7f]
    =================================
    0x4b4: v4b4(0xeb7f) = CONST 
    0x4b7: v4b7(0x85a) = CONST 
    0x4ba: v4ba_0, v4ba_1 = CALLPRIVATE v4b7(0x85a), v4b4(0xeb7f)

    Begin block 0xeb7f
    prev=[0x4b3], succ=[0x3010x4a8]
    =================================
    0xeb80: veb80(0x40) = CONST 
    0xeb82: veb82 = MLOAD veb80(0x40)
    0xeb83: veb83(0x20) = CONST 
    0xeb87: MSTORE veb82, veb83(0x20)
    0xeb8b: veb8b = ADD veb82, veb83(0x20)
    0xeb8f: veb8f = MLOAD v4ba_0
    0xeb91: MSTORE veb8b, veb8f
    0xeb92: veb92(0x20) = CONST 
    0xeb94: veb94 = ADD veb92(0x20), veb8b
    0xeb98: veb98 = MLOAD v4ba_0
    0xeb9a: veb9a(0x20) = CONST 
    0xeb9c: veb9c = ADD veb9a(0x20), v4ba_0
    0xeba1: veba1(0x0) = CONST 
    0x12362: v12362(0x301) = CONST 
    0x12382: JUMP v12362(0x301)

    Begin block 0x3010x4a8
    prev=[0xeb7f, 0x30a0x4a8], succ=[0x3190x4a8, 0x30a0x4a8]
    =================================
    0x3010x4a8_0x0: v3014a8_0 = PHI veba1(0x0), v4a8314
    0x3040x4a8: v4a8304 = LT v3014a8_0, veb98
    0x3050x4a8: v4a8305 = ISZERO v4a8304
    0x3060x4a8: v4a8306(0x319) = CONST 
    0x3090x4a8: JUMPI v4a8306(0x319), v4a8305

    Begin block 0x3190x4a8
    prev=[0x3010x4a8], succ=[0x3460x4a8, 0x32d0x4a8]
    =================================
    0x3220x4a8: v4a8322 = ADD veb98, veb94
    0x3240x4a8: v4a8324(0x1f) = CONST 
    0x3260x4a8: v4a8326 = AND v4a8324(0x1f), veb98
    0x3280x4a8: v4a8328 = ISZERO v4a8326
    0x3290x4a8: v4a8329(0x346) = CONST 
    0x32c0x4a8: JUMPI v4a8329(0x346), v4a8328

    Begin block 0x3460x4a8
    prev=[0x3190x4a8, 0x32d0x4a8], succ=[]
    =================================
    0x3460x4a8_0x1: v3464a8_1 = PHI v4a8343, v4a8322
    0x34c0x4a8: v4a834c(0x40) = CONST 
    0x34e0x4a8: v4a834e = MLOAD v4a834c(0x40)
    0x3510x4a8: v4a8351 = SUB v3464a8_1, v4a834e
    0x3530x4a8: RETURN v4a834e, v4a8351

    Begin block 0x32d0x4a8
    prev=[0x3190x4a8], succ=[0x3460x4a8]
    =================================
    0x32f0x4a8: v4a832f = SUB v4a8322, v4a8326
    0x3310x4a8: v4a8331 = MLOAD v4a832f
    0x3320x4a8: v4a8332(0x1) = CONST 
    0x3350x4a8: v4a8335(0x20) = CONST 
    0x3370x4a8: v4a8337 = SUB v4a8335(0x20), v4a8326
    0x3380x4a8: v4a8338(0x100) = CONST 
    0x33b0x4a8: v4a833b = EXP v4a8338(0x100), v4a8337
    0x33c0x4a8: v4a833c = SUB v4a833b, v4a8332(0x1)
    0x33d0x4a8: v4a833d = NOT v4a833c
    0x33e0x4a8: v4a833e = AND v4a833d, v4a8331
    0x3400x4a8: MSTORE v4a832f, v4a833e
    0x3410x4a8: v4a8341(0x20) = CONST 
    0x3430x4a8: v4a8343 = ADD v4a8341(0x20), v4a832f
    0x44c00x4a8: v4a844c0(0x346) = CONST 
    0x44e00x4a8: JUMP v4a844c0(0x346)

    Begin block 0x30a0x4a8
    prev=[0x3010x4a8], succ=[0x3010x4a8]
    =================================
    0x30a0x4a8_0x0: v30a4a8_0 = PHI veba1(0x0), v4a8314
    0x30c0x4a8: v4a830c = ADD veb9c, v30a4a8_0
    0x30d0x4a8: v4a830d = MLOAD v4a830c
    0x3100x4a8: v4a8310 = ADD v30a4a8_0, veb94
    0x3110x4a8: MSTORE v4a8310, v4a830d
    0x3120x4a8: v4a8312(0x20) = CONST 
    0x3140x4a8: v4a8314 = ADD v4a8312(0x20), v30a4a8_0
    0x3150x4a8: v4a8315(0x301) = CONST 
    0x3180x4a8: JUMP v4a8315(0x301)

}

function transfer(address,uint256)() public {
    Begin block 0x4bb
    prev=[], succ=[0x4c2, 0x4c6]
    =================================
    0x4bc: v4bc = CALLVALUE 
    0x4bd: v4bd = ISZERO v4bc
    0x4be: v4be(0x4c6) = CONST 
    0x4c1: JUMPI v4be(0x4c6), v4bd

    Begin block 0x4c2
    prev=[0x4bb], succ=[]
    =================================
    0x4c2: v4c2(0x0) = CONST 
    0x4c5: REVERT v4c2(0x0), v4c2(0x0)

    Begin block 0x4c6
    prev=[0x4bb], succ=[0x123a2]
    =================================
    0x4c7: v4c7(0x123a2) = CONST 
    0x4ca: v4ca(0x1) = CONST 
    0x4cc: v4cc(0xa0) = CONST 
    0x4ce: v4ce(0x2) = CONST 
    0x4d0: v4d0(0x10000000000000000000000000000000000000000) = EXP v4ce(0x2), v4cc(0xa0)
    0x4d1: v4d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d0(0x10000000000000000000000000000000000000000), v4ca(0x1)
    0x4d2: v4d2(0x4) = CONST 
    0x4d4: v4d4 = CALLDATALOAD v4d2(0x4)
    0x4d5: v4d5 = AND v4d4, v4d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d6: v4d6(0x24) = CONST 
    0x4d8: v4d8 = CALLDATALOAD v4d6(0x24)
    0x4d9: v4d9(0x8c5) = CONST 
    0x4dc: CALLPRIVATE v4d9(0x8c5), v4d8, v4d5, v4c7(0x123a2)

    Begin block 0x123a2
    prev=[0x4c6], succ=[]
    =================================
    0x123a3: STOP 

}

function minReward()() public {
    Begin block 0x4dd
    prev=[], succ=[0x4e4, 0x4e8]
    =================================
    0x4de: v4de = CALLVALUE 
    0x4df: v4df = ISZERO v4de
    0x4e0: v4e0(0x4e8) = CONST 
    0x4e3: JUMPI v4e0(0x4e8), v4df

    Begin block 0x4e4
    prev=[0x4dd], succ=[]
    =================================
    0x4e4: v4e4(0x0) = CONST 
    0x4e7: REVERT v4e4(0x0), v4e4(0x0)

    Begin block 0x4e8
    prev=[0x4dd], succ=[0x8d4]
    =================================
    0x4e9: v4e9(0x123c3) = CONST 
    0x4ec: v4ec(0x8d4) = CONST 
    0x4ef: JUMP v4ec(0x8d4)

    Begin block 0x8d4
    prev=[0x4e8], succ=[0x123c3]
    =================================
    0x8d5: v8d5(0x5) = CONST 
    0x8d7: v8d7 = SLOAD v8d5(0x5)
    0x8d9: JUMP v4e9(0x123c3)

    Begin block 0x123c3
    prev=[0x8d4], succ=[]
    =================================
    0x123c4: v123c4(0x40) = CONST 
    0x123c6: v123c6 = MLOAD v123c4(0x40)
    0x123c9: MSTORE v123c6, v8d7
    0x123ca: v123ca(0x20) = CONST 
    0x123cc: v123cc = ADD v123ca(0x20), v123c6
    0x123cd: v123cd(0x40) = CONST 
    0x123cf: v123cf = MLOAD v123cd(0x40)
    0x123d2: v123d2 = SUB v123cc, v123cf
    0x123d4: RETURN v123cf, v123d2

}

function successesOf(address)() public {
    Begin block 0x4f0
    prev=[], succ=[0x4f7, 0x4fb]
    =================================
    0x4f1: v4f1 = CALLVALUE 
    0x4f2: v4f2 = ISZERO v4f1
    0x4f3: v4f3(0x4fb) = CONST 
    0x4f6: JUMPI v4f3(0x4fb), v4f2

    Begin block 0x4f7
    prev=[0x4f0], succ=[]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: REVERT v4f7(0x0), v4f7(0x0)

    Begin block 0x4fb
    prev=[0x4f0], succ=[0x8da]
    =================================
    0x4fc: v4fc(0x123f4) = CONST 
    0x4ff: v4ff(0x1) = CONST 
    0x501: v501(0xa0) = CONST 
    0x503: v503(0x2) = CONST 
    0x505: v505(0x10000000000000000000000000000000000000000) = EXP v503(0x2), v501(0xa0)
    0x506: v506(0xffffffffffffffffffffffffffffffffffffffff) = SUB v505(0x10000000000000000000000000000000000000000), v4ff(0x1)
    0x507: v507(0x4) = CONST 
    0x509: v509 = CALLDATALOAD v507(0x4)
    0x50a: v50a = AND v509, v506(0xffffffffffffffffffffffffffffffffffffffff)
    0x50b: v50b(0x8da) = CONST 
    0x50e: JUMP v50b(0x8da)

    Begin block 0x8da
    prev=[0x4fb], succ=[0x123f4]
    =================================
    0x8db: v8db(0xc) = CONST 
    0x8dd: v8dd(0x20) = CONST 
    0x8df: MSTORE v8dd(0x20), v8db(0xc)
    0x8e0: v8e0(0x0) = CONST 
    0x8e4: MSTORE v8e0(0x0), v50a
    0x8e5: v8e5(0x40) = CONST 
    0x8e8: v8e8 = SHA3 v8e0(0x0), v8e5(0x40)
    0x8e9: v8e9 = SLOAD v8e8
    0x8eb: JUMP v4fc(0x123f4)

    Begin block 0x123f4
    prev=[0x8da], succ=[]
    =================================
    0x123f5: v123f5(0x40) = CONST 
    0x123f7: v123f7 = MLOAD v123f5(0x40)
    0x123fa: MSTORE v123f7, v8e9
    0x123fb: v123fb(0x20) = CONST 
    0x123fd: v123fd = ADD v123fb(0x20), v123f7
    0x123fe: v123fe(0x40) = CONST 
    0x12400: v12400 = MLOAD v123fe(0x40)
    0x12403: v12403 = SUB v123fd, v12400
    0x12405: RETURN v12400, v12403

}

function allowance(address,address)() public {
    Begin block 0x50f
    prev=[], succ=[0x516, 0x51a]
    =================================
    0x510: v510 = CALLVALUE 
    0x511: v511 = ISZERO v510
    0x512: v512(0x51a) = CONST 
    0x515: JUMPI v512(0x51a), v511

    Begin block 0x516
    prev=[0x50f], succ=[]
    =================================
    0x516: v516(0x0) = CONST 
    0x519: REVERT v516(0x0), v516(0x0)

    Begin block 0x51a
    prev=[0x50f], succ=[0x8ec]
    =================================
    0x51b: v51b(0x12425) = CONST 
    0x51e: v51e(0x1) = CONST 
    0x520: v520(0xa0) = CONST 
    0x522: v522(0x2) = CONST 
    0x524: v524(0x10000000000000000000000000000000000000000) = EXP v522(0x2), v520(0xa0)
    0x525: v525(0xffffffffffffffffffffffffffffffffffffffff) = SUB v524(0x10000000000000000000000000000000000000000), v51e(0x1)
    0x526: v526(0x4) = CONST 
    0x528: v528 = CALLDATALOAD v526(0x4)
    0x52a: v52a = AND v525(0xffffffffffffffffffffffffffffffffffffffff), v528
    0x52c: v52c(0x24) = CONST 
    0x52e: v52e = CALLDATALOAD v52c(0x24)
    0x52f: v52f = AND v52e, v525(0xffffffffffffffffffffffffffffffffffffffff)
    0x530: v530(0x8ec) = CONST 
    0x533: JUMP v530(0x8ec)

    Begin block 0x8ec
    prev=[0x51a], succ=[0x12425]
    =================================
    0x8ed: v8ed(0xe) = CONST 
    0x8ef: v8ef(0x20) = CONST 
    0x8f3: MSTORE v8ef(0x20), v8ed(0xe)
    0x8f4: v8f4(0x0) = CONST 
    0x8f8: MSTORE v8f4(0x0), v52a
    0x8f9: v8f9(0x40) = CONST 
    0x8fd: v8fd = SHA3 v8f4(0x0), v8f9(0x40)
    0x900: MSTORE v8ef(0x20), v8fd
    0x903: MSTORE v8f4(0x0), v52f
    0x905: v905 = SHA3 v8f4(0x0), v8f9(0x40)
    0x906: v906 = SLOAD v905
    0x908: JUMP v51b(0x12425)

    Begin block 0x12425
    prev=[0x8ec], succ=[]
    =================================
    0x12426: v12426(0x40) = CONST 
    0x12428: v12428 = MLOAD v12426(0x40)
    0x1242b: MSTORE v12428, v906
    0x1242c: v1242c(0x20) = CONST 
    0x1242e: v1242e = ADD v1242c(0x20), v12428
    0x1242f: v1242f(0x40) = CONST 
    0x12431: v12431 = MLOAD v1242f(0x40)
    0x12434: v12434 = SUB v1242e, v12431
    0x12436: RETURN v12431, v12434

}

function fee()() public {
    Begin block 0x534
    prev=[], succ=[0x53b, 0x53f]
    =================================
    0x535: v535 = CALLVALUE 
    0x536: v536 = ISZERO v535
    0x537: v537(0x53f) = CONST 
    0x53a: JUMPI v537(0x53f), v536

    Begin block 0x53b
    prev=[0x534], succ=[]
    =================================
    0x53b: v53b(0x0) = CONST 
    0x53e: REVERT v53b(0x0), v53b(0x0)

    Begin block 0x53f
    prev=[0x534], succ=[0x909]
    =================================
    0x540: v540(0x12456) = CONST 
    0x543: v543(0x909) = CONST 
    0x546: JUMP v543(0x909)

    Begin block 0x909
    prev=[0x53f], succ=[0x12456]
    =================================
    0x90a: v90a(0x6) = CONST 
    0x90c: v90c = SLOAD v90a(0x6)
    0x90e: JUMP v540(0x12456)

    Begin block 0x12456
    prev=[0x909], succ=[]
    =================================
    0x12457: v12457(0x40) = CONST 
    0x12459: v12459 = MLOAD v12457(0x40)
    0x1245c: MSTORE v12459, v90c
    0x1245d: v1245d(0x20) = CONST 
    0x1245f: v1245f = ADD v1245d(0x20), v12459
    0x12460: v12460(0x40) = CONST 
    0x12462: v12462 = MLOAD v12460(0x40)
    0x12465: v12465 = SUB v1245f, v12462
    0x12467: RETURN v12462, v12465

}

function transferOwnership(address)() public {
    Begin block 0x547
    prev=[], succ=[0x54e, 0x552]
    =================================
    0x548: v548 = CALLVALUE 
    0x549: v549 = ISZERO v548
    0x54a: v54a(0x552) = CONST 
    0x54d: JUMPI v54a(0x552), v549

    Begin block 0x54e
    prev=[0x547], succ=[]
    =================================
    0x54e: v54e(0x0) = CONST 
    0x551: REVERT v54e(0x0), v54e(0x0)

    Begin block 0x552
    prev=[0x547], succ=[0x90f]
    =================================
    0x553: v553(0x12487) = CONST 
    0x556: v556(0x1) = CONST 
    0x558: v558(0xa0) = CONST 
    0x55a: v55a(0x2) = CONST 
    0x55c: v55c(0x10000000000000000000000000000000000000000) = EXP v55a(0x2), v558(0xa0)
    0x55d: v55d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55c(0x10000000000000000000000000000000000000000), v556(0x1)
    0x55e: v55e(0x4) = CONST 
    0x560: v560 = CALLDATALOAD v55e(0x4)
    0x561: v561 = AND v560, v55d(0xffffffffffffffffffffffffffffffffffffffff)
    0x562: v562(0x90f) = CONST 
    0x565: JUMP v562(0x90f)

    Begin block 0x90f
    prev=[0x552], succ=[0x926, 0x92a]
    =================================
    0x910: v910(0x9) = CONST 
    0x912: v912 = SLOAD v910(0x9)
    0x913: v913 = CALLER 
    0x914: v914(0x1) = CONST 
    0x916: v916(0xa0) = CONST 
    0x918: v918(0x2) = CONST 
    0x91a: v91a(0x10000000000000000000000000000000000000000) = EXP v918(0x2), v916(0xa0)
    0x91b: v91b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91a(0x10000000000000000000000000000000000000000), v914(0x1)
    0x91e: v91e = AND v91b(0xffffffffffffffffffffffffffffffffffffffff), v913
    0x920: v920 = AND v912, v91b(0xffffffffffffffffffffffffffffffffffffffff)
    0x921: v921 = EQ v920, v91e
    0x922: v922(0x92a) = CONST 
    0x925: JUMPI v922(0x92a), v921

    Begin block 0x926
    prev=[0x90f], succ=[]
    =================================
    0x926: v926(0x0) = CONST 
    0x929: REVERT v926(0x0), v926(0x0)

    Begin block 0x92a
    prev=[0x90f], succ=[0x12487]
    =================================
    0x92b: v92b(0x9) = CONST 
    0x92e: v92e = SLOAD v92b(0x9)
    0x92f: v92f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x944: v944(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v92f(0xffffffffffffffffffffffffffffffffffffffff)
    0x945: v945 = AND v944(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v92e
    0x946: v946(0x1) = CONST 
    0x948: v948(0xa0) = CONST 
    0x94a: v94a(0x2) = CONST 
    0x94c: v94c(0x10000000000000000000000000000000000000000) = EXP v94a(0x2), v948(0xa0)
    0x94d: v94d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94c(0x10000000000000000000000000000000000000000), v946(0x1)
    0x951: v951 = AND v94d(0xffffffffffffffffffffffffffffffffffffffff), v561
    0x955: v955 = OR v951, v945
    0x957: SSTORE v92b(0x9), v955
    0x958: JUMP v553(0x12487)

    Begin block 0x12487
    prev=[0x92a], succ=[]
    =================================
    0x12488: STOP 

}

function 0x566(v566arg0, v566arg1, v566arg2, v566arg3) private {
    Begin block 0x566
    prev=[], succ=[0x579, 0x57d]
    =================================
    0x567: v567(0x0) = CONST 
    0x569: v569(0x1) = CONST 
    0x56b: v56b(0xa0) = CONST 
    0x56d: v56d(0x2) = CONST 
    0x56f: v56f(0x10000000000000000000000000000000000000000) = EXP v56d(0x2), v56b(0xa0)
    0x570: v570(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56f(0x10000000000000000000000000000000000000000), v569(0x1)
    0x572: v572 = AND v566arg1, v570(0xffffffffffffffffffffffffffffffffffffffff)
    0x573: v573 = ISZERO v572
    0x574: v574 = ISZERO v573
    0x575: v575(0x57d) = CONST 
    0x578: JUMPI v575(0x57d), v574

    Begin block 0x579
    prev=[0x566], succ=[]
    =================================
    0x579: v579(0x0) = CONST 
    0x57c: REVERT v579(0x0), v579(0x0)

    Begin block 0x57d
    prev=[0x566], succ=[0x59f, 0x5a3]
    =================================
    0x57e: v57e(0x1) = CONST 
    0x580: v580(0xa0) = CONST 
    0x582: v582(0x2) = CONST 
    0x584: v584(0x10000000000000000000000000000000000000000) = EXP v582(0x2), v580(0xa0)
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = SUB v584(0x10000000000000000000000000000000000000000), v57e(0x1)
    0x587: v587 = AND v566arg2, v585(0xffffffffffffffffffffffffffffffffffffffff)
    0x588: v588(0x0) = CONST 
    0x58c: MSTORE v588(0x0), v587
    0x58d: v58d(0xb) = CONST 
    0x58f: v58f(0x20) = CONST 
    0x591: MSTORE v58f(0x20), v58d(0xb)
    0x592: v592(0x40) = CONST 
    0x595: v595 = SHA3 v588(0x0), v592(0x40)
    0x596: v596 = SLOAD v595
    0x599: v599 = LT v596, v566arg0
    0x59a: v59a = ISZERO v599
    0x59b: v59b(0x5a3) = CONST 
    0x59e: JUMPI v59b(0x5a3), v59a

    Begin block 0x59f
    prev=[0x57d], succ=[]
    =================================
    0x59f: v59f(0x0) = CONST 
    0x5a2: REVERT v59f(0x0), v59f(0x0)

    Begin block 0x5a3
    prev=[0x57d], succ=[0x5c5, 0x5c9]
    =================================
    0x5a4: v5a4(0x1) = CONST 
    0x5a6: v5a6(0xa0) = CONST 
    0x5a8: v5a8(0x2) = CONST 
    0x5aa: v5aa(0x10000000000000000000000000000000000000000) = EXP v5a8(0x2), v5a6(0xa0)
    0x5ab: v5ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5aa(0x10000000000000000000000000000000000000000), v5a4(0x1)
    0x5ad: v5ad = AND v566arg1, v5ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ae: v5ae(0x0) = CONST 
    0x5b2: MSTORE v5ae(0x0), v5ad
    0x5b3: v5b3(0xb) = CONST 
    0x5b5: v5b5(0x20) = CONST 
    0x5b7: MSTORE v5b5(0x20), v5b3(0xb)
    0x5b8: v5b8(0x40) = CONST 
    0x5bb: v5bb = SHA3 v5ae(0x0), v5b8(0x40)
    0x5bc: v5bc = SLOAD v5bb
    0x5bf: v5bf = ADD v5bc, v566arg0
    0x5c0: v5c0 = GT v5bf, v5bc
    0x5c1: v5c1(0x5c9) = CONST 
    0x5c4: JUMPI v5c1(0x5c9), v5c0

    Begin block 0x5c5
    prev=[0x5a3], succ=[]
    =================================
    0x5c5: v5c5(0x0) = CONST 
    0x5c8: REVERT v5c5(0x0), v5c5(0x0)

    Begin block 0x5c9
    prev=[0x5a3], succ=[0x665, 0x666]
    =================================
    0x5cb: v5cb(0x1) = CONST 
    0x5cd: v5cd(0xa0) = CONST 
    0x5cf: v5cf(0x2) = CONST 
    0x5d1: v5d1(0x10000000000000000000000000000000000000000) = EXP v5cf(0x2), v5cd(0xa0)
    0x5d2: v5d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d1(0x10000000000000000000000000000000000000000), v5cb(0x1)
    0x5d5: v5d5 = AND v566arg1, v5d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d6: v5d6(0x0) = CONST 
    0x5da: MSTORE v5d6(0x0), v5d5
    0x5db: v5db(0xb) = CONST 
    0x5dd: v5dd(0x20) = CONST 
    0x5df: MSTORE v5dd(0x20), v5db(0xb)
    0x5e0: v5e0(0x40) = CONST 
    0x5e4: v5e4 = SHA3 v5d6(0x0), v5e0(0x40)
    0x5e6: v5e6 = SLOAD v5e4
    0x5e9: v5e9 = AND v566arg2, v5d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ec: MSTORE v5d6(0x0), v5e9
    0x5ef: v5ef = SHA3 v5d6(0x0), v5e0(0x40)
    0x5f1: v5f1 = SLOAD v5ef
    0x5f4: v5f4 = SUB v5f1, v566arg0
    0x5f7: SSTORE v5ef, v5f4
    0x5fb: MSTORE v5d6(0x0), v5d5
    0x5fd: v5fd = SLOAD v5e4
    0x5ff: v5ff = ADD v566arg0, v5fd
    0x602: SSTORE v5e4, v5ff
    0x606: v606 = ADD v5e6, v5f1
    0x608: v608(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x62c: v62c = MLOAD v5e0(0x40)
    0x62f: MSTORE v62c, v566arg0
    0x630: v630(0x20) = CONST 
    0x632: v632 = ADD v630(0x20), v62c
    0x633: v633(0x40) = CONST 
    0x635: v635 = MLOAD v633(0x40)
    0x638: v638 = SUB v632, v635
    0x63a: LOG3 v635, v638, v608(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v5e9, v5d5
    0x63b: v63b(0x1) = CONST 
    0x63d: v63d(0xa0) = CONST 
    0x63f: v63f(0x2) = CONST 
    0x641: v641(0x10000000000000000000000000000000000000000) = EXP v63f(0x2), v63d(0xa0)
    0x642: v642(0xffffffffffffffffffffffffffffffffffffffff) = SUB v641(0x10000000000000000000000000000000000000000), v63b(0x1)
    0x645: v645 = AND v566arg1, v642(0xffffffffffffffffffffffffffffffffffffffff)
    0x646: v646(0x0) = CONST 
    0x64a: MSTORE v646(0x0), v645
    0x64b: v64b(0xb) = CONST 
    0x64d: v64d(0x20) = CONST 
    0x64f: MSTORE v64d(0x20), v64b(0xb)
    0x650: v650(0x40) = CONST 
    0x654: v654 = SHA3 v646(0x0), v650(0x40)
    0x655: v655 = SLOAD v654
    0x658: v658 = AND v566arg2, v642(0xffffffffffffffffffffffffffffffffffffffff)
    0x65a: MSTORE v646(0x0), v658
    0x65c: v65c = SHA3 v646(0x0), v650(0x40)
    0x65d: v65d = SLOAD v65c
    0x65e: v65e = ADD v65d, v655
    0x660: v660 = EQ v606, v65e
    0x661: v661(0x666) = CONST 
    0x664: JUMPI v661(0x666), v660

    Begin block 0x665
    prev=[0x5c9], succ=[]
    =================================
    0x665: THROW 

    Begin block 0x666
    prev=[0x5c9], succ=[]
    =================================
    0x66b: RETURNPRIVATE v566arg3

}

function 0x66c(v66carg0) private {
    Begin block 0x66c
    prev=[], succ=[0x6bc, 0x124a8]
    =================================
    0x66d: v66d(0x0) = CONST 
    0x670: v670 = SLOAD v66d(0x0)
    0x671: v671(0x1) = CONST 
    0x674: v674(0x1) = CONST 
    0x676: v676 = AND v674(0x1), v670
    0x677: v677 = ISZERO v676
    0x678: v678(0x100) = CONST 
    0x67b: v67b = MUL v678(0x100), v677
    0x67c: v67c = SUB v67b, v671(0x1)
    0x67d: v67d = AND v67c, v670
    0x67e: v67e(0x2) = CONST 
    0x681: v681 = DIV v67d, v67e(0x2)
    0x683: v683(0x1f) = CONST 
    0x685: v685 = ADD v683(0x1f), v681
    0x686: v686(0x20) = CONST 
    0x68a: v68a = DIV v685, v686(0x20)
    0x68b: v68b = MUL v68a, v686(0x20)
    0x68c: v68c(0x20) = CONST 
    0x68e: v68e = ADD v68c(0x20), v68b
    0x68f: v68f(0x40) = CONST 
    0x691: v691 = MLOAD v68f(0x40)
    0x694: v694 = ADD v691, v68e
    0x695: v695(0x40) = CONST 
    0x697: MSTORE v695(0x40), v694
    0x69e: MSTORE v691, v681
    0x69f: v69f(0x20) = CONST 
    0x6a1: v6a1 = ADD v69f(0x20), v691
    0x6a4: v6a4 = SLOAD v66d(0x0)
    0x6a5: v6a5(0x1) = CONST 
    0x6a8: v6a8(0x1) = CONST 
    0x6aa: v6aa = AND v6a8(0x1), v6a4
    0x6ab: v6ab = ISZERO v6aa
    0x6ac: v6ac(0x100) = CONST 
    0x6af: v6af = MUL v6ac(0x100), v6ab
    0x6b0: v6b0 = SUB v6af, v6a5(0x1)
    0x6b1: v6b1 = AND v6b0, v6a4
    0x6b2: v6b2(0x2) = CONST 
    0x6b5: v6b5 = DIV v6b1, v6b2(0x2)
    0x6b7: v6b7 = ISZERO v6b5
    0x6b8: v6b8(0x124a8) = CONST 
    0x6bb: JUMPI v6b8(0x124a8), v6b7

    Begin block 0x6bc
    prev=[0x66c], succ=[0x6c4, 0x6d70x66c]
    =================================
    0x6bd: v6bd(0x1f) = CONST 
    0x6bf: v6bf = LT v6bd(0x1f), v6b5
    0x6c0: v6c0(0x6d7) = CONST 
    0x6c3: JUMPI v6c0(0x6d7), v6bf

    Begin block 0x6c4
    prev=[0x6bc], succ=[0x124cf]
    =================================
    0x6c4: v6c4(0x100) = CONST 
    0x6c9: v6c9 = SLOAD v66d(0x0)
    0x6ca: v6ca = DIV v6c9, v6c4(0x100)
    0x6cb: v6cb = MUL v6ca, v6c4(0x100)
    0x6cd: MSTORE v6a1, v6cb
    0x6cf: v6cf(0x20) = CONST 
    0x6d1: v6d1 = ADD v6cf(0x20), v6a1
    0x6d3: v6d3(0x124cf) = CONST 
    0x6d6: JUMP v6d3(0x124cf)

    Begin block 0x124cf
    prev=[0x6c4], succ=[]
    =================================
    0x124d6: RETURNPRIVATE v66carg0, v691, v66carg0

    Begin block 0x6d70x66c
    prev=[0x6bc], succ=[0x6e50x66c]
    =================================
    0x6d90x66c: v66c6d9 = ADD v6a1, v6b5
    0x6dc0x66c: v66c6dc(0x0) = CONST 
    0x6de0x66c: MSTORE v66c6dc(0x0), v66d(0x0)
    0x6df0x66c: v66c6df(0x20) = CONST 
    0x6e10x66c: v66c6e1(0x0) = CONST 
    0x6e30x66c: v66c6e3 = SHA3 v66c6e1(0x0), v66c6df(0x20)
    0x4ec00x66c: v66c4ec0(0x6e5) = CONST 
    0x4ee00x66c: JUMP v66c4ec0(0x6e5)

    Begin block 0x6e50x66c
    prev=[0x6e50x66c, 0x6d70x66c], succ=[0x6e50x66c, 0x6f90x66c]
    =================================
    0x6e50x66c_0x0: v6e566c_0 = PHI v6a1, v66c6f1
    0x6e50x66c_0x1: v6e566c_1 = PHI v66c6ed, v66c6e3
    0x6e70x66c: v66c6e7 = SLOAD v6e566c_1
    0x6e90x66c: MSTORE v6e566c_0, v66c6e7
    0x6eb0x66c: v66c6eb(0x1) = CONST 
    0x6ed0x66c: v66c6ed = ADD v66c6eb(0x1), v6e566c_1
    0x6ef0x66c: v66c6ef(0x20) = CONST 
    0x6f10x66c: v66c6f1 = ADD v66c6ef(0x20), v6e566c_0
    0x6f40x66c: v66c6f4 = GT v66c6d9, v66c6f1
    0x6f50x66c: v66c6f5(0x6e5) = CONST 
    0x6f80x66c: JUMPI v66c6f5(0x6e5), v66c6f4

    Begin block 0x6f90x66c
    prev=[0x6e50x66c], succ=[0x125440x66c]
    =================================
    0x6fb0x66c: v66c6fb = SUB v66c6f1, v66c6d9
    0x6fc0x66c: v66c6fc(0x1f) = CONST 
    0x6fe0x66c: v66c6fe = AND v66c6fc(0x1f), v66c6fb
    0x7000x66c: v66c700 = ADD v66c6d9, v66c6fe
    0x58c00x66c: v66c58c0(0x12544) = CONST 
    0x58e00x66c: JUMP v66c58c0(0x12544)

    Begin block 0x125440x66c
    prev=[0x6f90x66c], succ=[]
    =================================
    0x1254b0x66c: RETURNPRIVATE v66carg0, v691, v66carg0

    Begin block 0x124a8
    prev=[0x66c], succ=[]
    =================================
    0x124af: RETURNPRIVATE v66carg0, v691, v66carg0

}

function 0x85a(v85aarg0) private {
    Begin block 0x85a
    prev=[], succ=[0x8aa, 0x124f6]
    =================================
    0x85b: v85b(0x1) = CONST 
    0x85e: v85e = SLOAD v85b(0x1)
    0x85f: v85f(0x1) = CONST 
    0x862: v862(0x1) = CONST 
    0x864: v864 = AND v862(0x1), v85e
    0x865: v865 = ISZERO v864
    0x866: v866(0x100) = CONST 
    0x869: v869 = MUL v866(0x100), v865
    0x86a: v86a = SUB v869, v85f(0x1)
    0x86b: v86b = AND v86a, v85e
    0x86c: v86c(0x2) = CONST 
    0x86f: v86f = DIV v86b, v86c(0x2)
    0x871: v871(0x1f) = CONST 
    0x873: v873 = ADD v871(0x1f), v86f
    0x874: v874(0x20) = CONST 
    0x878: v878 = DIV v873, v874(0x20)
    0x879: v879 = MUL v878, v874(0x20)
    0x87a: v87a(0x20) = CONST 
    0x87c: v87c = ADD v87a(0x20), v879
    0x87d: v87d(0x40) = CONST 
    0x87f: v87f = MLOAD v87d(0x40)
    0x882: v882 = ADD v87f, v87c
    0x883: v883(0x40) = CONST 
    0x885: MSTORE v883(0x40), v882
    0x88c: MSTORE v87f, v86f
    0x88d: v88d(0x20) = CONST 
    0x88f: v88f = ADD v88d(0x20), v87f
    0x892: v892 = SLOAD v85b(0x1)
    0x893: v893(0x1) = CONST 
    0x896: v896(0x1) = CONST 
    0x898: v898 = AND v896(0x1), v892
    0x899: v899 = ISZERO v898
    0x89a: v89a(0x100) = CONST 
    0x89d: v89d = MUL v89a(0x100), v899
    0x89e: v89e = SUB v89d, v893(0x1)
    0x89f: v89f = AND v89e, v892
    0x8a0: v8a0(0x2) = CONST 
    0x8a3: v8a3 = DIV v89f, v8a0(0x2)
    0x8a5: v8a5 = ISZERO v8a3
    0x8a6: v8a6(0x124f6) = CONST 
    0x8a9: JUMPI v8a6(0x124f6), v8a5

    Begin block 0x8aa
    prev=[0x85a], succ=[0x8b2, 0x6d70x85a]
    =================================
    0x8ab: v8ab(0x1f) = CONST 
    0x8ad: v8ad = LT v8ab(0x1f), v8a3
    0x8ae: v8ae(0x6d7) = CONST 
    0x8b1: JUMPI v8ae(0x6d7), v8ad

    Begin block 0x8b2
    prev=[0x8aa], succ=[0x1251d]
    =================================
    0x8b2: v8b2(0x100) = CONST 
    0x8b7: v8b7 = SLOAD v85b(0x1)
    0x8b8: v8b8 = DIV v8b7, v8b2(0x100)
    0x8b9: v8b9 = MUL v8b8, v8b2(0x100)
    0x8bb: MSTORE v88f, v8b9
    0x8bd: v8bd(0x20) = CONST 
    0x8bf: v8bf = ADD v8bd(0x20), v88f
    0x8c1: v8c1(0x1251d) = CONST 
    0x8c4: JUMP v8c1(0x1251d)

    Begin block 0x1251d
    prev=[0x8b2], succ=[]
    =================================
    0x12524: RETURNPRIVATE v85aarg0, v87f, v85aarg0

    Begin block 0x6d70x85a
    prev=[0x8aa], succ=[0x6e50x85a]
    =================================
    0x6d90x85a: v85a6d9 = ADD v88f, v8a3
    0x6dc0x85a: v85a6dc(0x0) = CONST 
    0x6de0x85a: MSTORE v85a6dc(0x0), v85b(0x1)
    0x6df0x85a: v85a6df(0x20) = CONST 
    0x6e10x85a: v85a6e1(0x0) = CONST 
    0x6e30x85a: v85a6e3 = SHA3 v85a6e1(0x0), v85a6df(0x20)
    0x4ec00x85a: v85a4ec0(0x6e5) = CONST 
    0x4ee00x85a: JUMP v85a4ec0(0x6e5)

    Begin block 0x6e50x85a
    prev=[0x6e50x85a, 0x6d70x85a], succ=[0x6f90x85a, 0x6e50x85a]
    =================================
    0x6e50x85a_0x0: v6e585a_0 = PHI v88f, v85a6f1
    0x6e50x85a_0x1: v6e585a_1 = PHI v85a6ed, v85a6e3
    0x6e70x85a: v85a6e7 = SLOAD v6e585a_1
    0x6e90x85a: MSTORE v6e585a_0, v85a6e7
    0x6eb0x85a: v85a6eb(0x1) = CONST 
    0x6ed0x85a: v85a6ed = ADD v85a6eb(0x1), v6e585a_1
    0x6ef0x85a: v85a6ef(0x20) = CONST 
    0x6f10x85a: v85a6f1 = ADD v85a6ef(0x20), v6e585a_0
    0x6f40x85a: v85a6f4 = GT v85a6d9, v85a6f1
    0x6f50x85a: v85a6f5(0x6e5) = CONST 
    0x6f80x85a: JUMPI v85a6f5(0x6e5), v85a6f4

    Begin block 0x6f90x85a
    prev=[0x6e50x85a], succ=[0x125440x85a]
    =================================
    0x6fb0x85a: v85a6fb = SUB v85a6f1, v85a6d9
    0x6fc0x85a: v85a6fc(0x1f) = CONST 
    0x6fe0x85a: v85a6fe = AND v85a6fc(0x1f), v85a6fb
    0x7000x85a: v85a700 = ADD v85a6d9, v85a6fe
    0x58c00x85a: v85a58c0(0x12544) = CONST 
    0x58e00x85a: JUMP v85a58c0(0x12544)

    Begin block 0x125440x85a
    prev=[0x6f90x85a], succ=[]
    =================================
    0x1254b0x85a: RETURNPRIVATE v85aarg0, v87f, v85aarg0

    Begin block 0x124f6
    prev=[0x85a], succ=[]
    =================================
    0x124fd: RETURNPRIVATE v85aarg0, v87f, v85aarg0

}

function 0x8c5(v8c5arg0, v8c5arg1, v8c5arg2) private {
    Begin block 0x8c5
    prev=[], succ=[0x8d0]
    =================================
    0x8c6: v8c6(0x8d0) = CONST 
    0x8c9: v8c9 = CALLER 
    0x8cc: v8cc(0x566) = CONST 
    0x8cf: CALLPRIVATE v8cc(0x566), v8c5arg0, v8c5arg1, v8c9, v8c6(0x8d0)

    Begin block 0x8d0
    prev=[0x8c5], succ=[]
    =================================
    0x8d3: RETURNPRIVATE v8c5arg2

}

function fallback()() public {
    Begin block 0xfb
    prev=[], succ=[0x10c, 0x1328]
    =================================
    0xfc: vfc(0x0) = CONST 
    0xff: vff(0x0) = CONST 
    0x102: v102(0x6) = CONST 
    0x104: v104 = SLOAD v102(0x6)
    0x105: v105 = CALLVALUE 
    0x106: v106 = EQ v105, v104
    0x107: v107 = ISZERO v106
    0x108: v108(0x1328) = CONST 
    0x10b: JUMPI v108(0x1328), v107

    Begin block 0x10c
    prev=[0xfb], succ=[0x163, 0x167]
    =================================
    0x10c: v10c(0x8) = CONST 
    0x10f: v10f = SLOAD v10c(0x8)
    0x110: v110 = CALLER 
    0x111: v111(0x1) = CONST 
    0x113: v113(0xa0) = CONST 
    0x115: v115(0x2) = CONST 
    0x117: v117(0x10000000000000000000000000000000000000000) = EXP v115(0x2), v113(0xa0)
    0x118: v118(0xffffffffffffffffffffffffffffffffffffffff) = SUB v117(0x10000000000000000000000000000000000000000), v111(0x1)
    0x119: v119 = AND v118(0xffffffffffffffffffffffffffffffffffffffff), v110
    0x11a: v11a = TIMESTAMP 
    0x11c: v11c = ADD v119, v11a
    0x11f: v11f = ADD v10f, v11c
    0x123: SSTORE v10c(0x8), v11f
    0x124: v124 = NUMBER 
    0x125: v125(0x0) = CONST 
    0x127: v127(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v125(0x0)
    0x128: v128 = ADD v127(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v124
    0x129: v129 = BLOCKHASH v128
    0x12c: v12c(0x989680) = CONST 
    0x131: v131(0x2) = CONST 
    0x136: v136 = ADD v129, v11f
    0x137: v137 = ADD v136, v119
    0x138: v138(0x0) = CONST 
    0x13a: v13a(0x40) = CONST 
    0x13c: v13c = MLOAD v13a(0x40)
    0x13d: v13d(0x20) = CONST 
    0x13f: v13f = ADD v13d(0x20), v13c
    0x140: MSTORE v13f, v138(0x0)
    0x141: v141(0x40) = CONST 
    0x143: v143 = MLOAD v141(0x40)
    0x146: MSTORE v143, v137
    0x147: v147(0x20) = CONST 
    0x14b: v14b = ADD v147(0x20), v143
    0x14d: v14d(0x40) = CONST 
    0x14f: v14f = MLOAD v14d(0x40)
    0x152: v152 = SUB v14b, v14f
    0x154: v154(0x0) = CONST 
    0x157: v157(0x646e) = CONST 
    0x15a: v15a = GAS 
    0x15b: v15b = SUB v15a, v157(0x646e)
    0x15c: v15c = CALL v15b, v131(0x2), v154(0x0), v14f, v152, v14f, v147(0x20)
    0x15d: v15d = ISZERO v15c
    0x15e: v15e = ISZERO v15d
    0x15f: v15f(0x167) = CONST 
    0x162: JUMPI v15f(0x167), v15e

    Begin block 0x163
    prev=[0x10c], succ=[]
    =================================
    0x163: v163(0x0) = CONST 
    0x166: REVERT v163(0x0), v163(0x0)

    Begin block 0x167
    prev=[0x10c], succ=[0x178, 0x179]
    =================================
    0x16a: v16a(0x40) = CONST 
    0x16c: v16c = MLOAD v16a(0x40)
    0x16e: v16e = MLOAD v16c
    0x172: v172 = ISZERO v12c(0x989680)
    0x173: v173 = ISZERO v172
    0x174: v174(0x179) = CONST 
    0x177: JUMPI v174(0x179), v173

    Begin block 0x178
    prev=[0x167], succ=[]
    =================================
    0x178: THROW 

    Begin block 0x179
    prev=[0x167], succ=[0x1a8, 0x1a9]
    =================================
    0x17a: v17a(0x4) = CONST 
    0x17c: v17c = SLOAD v17a(0x4)
    0x17d: v17d(0x1) = CONST 
    0x17f: v17f(0xa0) = CONST 
    0x181: v181(0x2) = CONST 
    0x183: v183(0x10000000000000000000000000000000000000000) = EXP v181(0x2), v17f(0xa0)
    0x184: v184(0xffffffffffffffffffffffffffffffffffffffff) = SUB v183(0x10000000000000000000000000000000000000000), v17d(0x1)
    0x185: v185 = CALLER 
    0x186: v186 = AND v185, v184(0xffffffffffffffffffffffffffffffffffffffff)
    0x187: v187(0x0) = CONST 
    0x18b: MSTORE v187(0x0), v186
    0x18c: v18c(0xb) = CONST 
    0x18e: v18e(0x20) = CONST 
    0x190: MSTORE v18e(0x20), v18c(0xb)
    0x191: v191(0x40) = CONST 
    0x194: v194 = SHA3 v187(0x0), v191(0x40)
    0x195: v195 = SLOAD v194
    0x199: v199 = MOD v16e, v12c(0x989680)
    0x19d: v19d(0x3e8) = CONST 
    0x1a0: v1a0 = MUL v19d(0x3e8), v195
    0x1a2: v1a2 = ISZERO v17c
    0x1a3: v1a3 = ISZERO v1a2
    0x1a4: v1a4(0x1a9) = CONST 
    0x1a7: JUMPI v1a4(0x1a9), v1a3

    Begin block 0x1a8
    prev=[0x179], succ=[]
    =================================
    0x1a8: THROW 

    Begin block 0x1a9
    prev=[0x179], succ=[0x1b5, 0x134c]
    =================================
    0x1aa: v1aa = DIV v1a0, v17c
    0x1ad: v1ad(0x1) = CONST 
    0x1b0: v1b0 = LT v1aa, v1ad(0x1)
    0x1b1: v1b1(0x134c) = CONST 
    0x1b4: JUMPI v1b1(0x134c), v1b0

    Begin block 0x1b5
    prev=[0x1a9], succ=[0x1be, 0x1c2]
    =================================
    0x1b5: v1b5(0xff) = CONST 
    0x1b8: v1b8 = GT v1aa, v1b5(0xff)
    0x1b9: v1b9 = ISZERO v1b8
    0x1ba: v1ba(0x1c2) = CONST 
    0x1bd: JUMPI v1ba(0x1c2), v1b9

    Begin block 0x1be
    prev=[0x1b5], succ=[0x1c2]
    =================================
    0x1be: v1be(0xff) = CONST 
    0x26c0: v26c0(0x1c2) = CONST 
    0x26e0: JUMP v26c0(0x1c2)

    Begin block 0x1c2
    prev=[0x1b5, 0x1be], succ=[0x1d5, 0x1d6]
    =================================
    0x1c2_0x1: v1c2_1 = PHI v1aa, v1be(0xff)
    0x1c4: v1c4(0x2) = CONST 
    0x1c6: v1c6 = EXP v1c4(0x2), v1c2_1
    0x1ca: v1ca(0x4c4b40) = CONST 
    0x1cf: v1cf = ISZERO v1c6
    0x1d0: v1d0 = ISZERO v1cf
    0x1d1: v1d1(0x1d6) = CONST 
    0x1d4: JUMPI v1d1(0x1d6), v1d0

    Begin block 0x1d5
    prev=[0x1c2], succ=[]
    =================================
    0x1d5: THROW 

    Begin block 0x1d6
    prev=[0x1c2], succ=[0x1e7, 0x23d]
    =================================
    0x1d7: v1d7 = DIV v1ca(0x4c4b40), v1c6
    0x1d8: v1d8(0x4c4b40) = CONST 
    0x1dc: v1dc = SUB v1d8(0x4c4b40), v1d7
    0x1e1: v1e1 = LT v199, v1dc
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3(0x23d) = CONST 
    0x1e6: JUMPI v1e3(0x23d), v1e2

    Begin block 0x1e7
    prev=[0x1d6], succ=[0x1f6, 0x1f7]
    =================================
    0x1e7: v1e7(0x7) = CONST 
    0x1e9: v1e9 = SLOAD v1e7(0x7)
    0x1eb: v1eb(0x3e8) = CONST 
    0x1ee: v1ee = MUL v1eb(0x3e8), v199
    0x1f0: v1f0 = ISZERO v1e9
    0x1f1: v1f1 = ISZERO v1f0
    0x1f2: v1f2(0x1f7) = CONST 
    0x1f5: JUMPI v1f2(0x1f7), v1f1

    Begin block 0x1f6
    prev=[0x1e7], succ=[]
    =================================
    0x1f6: THROW 

    Begin block 0x1f7
    prev=[0x1e7], succ=[0x211]
    =================================
    0x1f8: v1f8 = DIV v1ee, v1e9
    0x1f9: v1f9(0x5af3107a4000) = CONST 
    0x200: v200 = MUL v1f9(0x5af3107a4000), v1f8
    0x201: v201(0x5) = CONST 
    0x203: v203 = SLOAD v201(0x5)
    0x204: v204 = ADD v203, v200
    0x207: v207(0x211) = CONST 
    0x20a: v20a = ADDRESS 
    0x20b: v20b = CALLER 
    0x20d: v20d(0x566) = CONST 
    0x210: CALLPRIVATE v20d(0x566), v204, v20b, v20a, v207(0x211)

    Begin block 0x211
    prev=[0x1f7], succ=[0x2a5]
    =================================
    0x212: v212(0x4) = CONST 
    0x215: v215 = SLOAD v212(0x4)
    0x217: v217 = ADD v204, v215
    0x219: SSTORE v212(0x4), v217
    0x21a: v21a(0x1) = CONST 
    0x21c: v21c(0xa0) = CONST 
    0x21e: v21e(0x2) = CONST 
    0x220: v220(0x10000000000000000000000000000000000000000) = EXP v21e(0x2), v21c(0xa0)
    0x221: v221(0xffffffffffffffffffffffffffffffffffffffff) = SUB v220(0x10000000000000000000000000000000000000000), v21a(0x1)
    0x222: v222 = CALLER 
    0x223: v223 = AND v222, v221(0xffffffffffffffffffffffffffffffffffffffff)
    0x224: v224(0x0) = CONST 
    0x228: MSTORE v224(0x0), v223
    0x229: v229(0xc) = CONST 
    0x22b: v22b(0x20) = CONST 
    0x22d: MSTORE v22b(0x20), v229(0xc)
    0x22e: v22e(0x40) = CONST 
    0x231: v231 = SHA3 v224(0x0), v22e(0x40)
    0x233: v233 = SLOAD v231
    0x234: v234(0x1) = CONST 
    0x236: v236 = ADD v234(0x1), v233
    0x238: SSTORE v231, v236
    0x239: v239(0x2a5) = CONST 
    0x23c: JUMP v239(0x2a5)

    Begin block 0x2a5
    prev=[0x211, 0x23d], succ=[0x2c4]
    =================================
    0x2a6: v2a6(0x6) = CONST 
    0x2a8: v2a8 = SLOAD v2a6(0x6)
    0x2a9: v2a9(0xa) = CONST 
    0x2ac: v2ac = SLOAD v2a9(0xa)
    0x2af: v2af = ADD v2a8, v2ac
    0x2b1: SSTORE v2a9(0xa), v2af
    0x2b2: v2b2(0x7) = CONST 
    0x2b5: v2b5 = SLOAD v2b2(0x7)
    0x2b6: v2b6(0x1) = CONST 
    0x2b8: v2b8 = ADD v2b6(0x1), v2b5
    0x2ba: SSTORE v2b2(0x7), v2b8
    0x2bb: v2bb(0x2c4) = CONST 
    0x2be: JUMP v2bb(0x2c4)

    Begin block 0x2c4
    prev=[0x2a5], succ=[]
    =================================
    0x2c9: STOP 

    Begin block 0x23d
    prev=[0x1d6], succ=[0x2a5]
    =================================
    0x23e: v23e = CALLER 
    0x23f: v23f(0x1) = CONST 
    0x241: v241(0xa0) = CONST 
    0x243: v243(0x2) = CONST 
    0x245: v245(0x10000000000000000000000000000000000000000) = EXP v243(0x2), v241(0xa0)
    0x246: v246(0xffffffffffffffffffffffffffffffffffffffff) = SUB v245(0x10000000000000000000000000000000000000000), v23f(0x1)
    0x247: v247 = AND v246(0xffffffffffffffffffffffffffffffffffffffff), v23e
    0x248: v248 = ADDRESS 
    0x249: v249(0x1) = CONST 
    0x24b: v24b(0xa0) = CONST 
    0x24d: v24d(0x2) = CONST 
    0x24f: v24f(0x10000000000000000000000000000000000000000) = EXP v24d(0x2), v24b(0xa0)
    0x250: v250(0xffffffffffffffffffffffffffffffffffffffff) = SUB v24f(0x10000000000000000000000000000000000000000), v249(0x1)
    0x251: v251 = AND v250(0xffffffffffffffffffffffffffffffffffffffff), v248
    0x252: v252(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x273: v273(0x0) = CONST 
    0x275: v275(0x40) = CONST 
    0x277: v277 = MLOAD v275(0x40)
    0x27a: MSTORE v277, v273(0x0)
    0x27b: v27b(0x20) = CONST 
    0x27d: v27d = ADD v27b(0x20), v277
    0x27e: v27e(0x40) = CONST 
    0x280: v280 = MLOAD v27e(0x40)
    0x283: v283 = SUB v27d, v280
    0x285: LOG3 v280, v283, v252(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v251, v247
    0x286: v286(0x1) = CONST 
    0x288: v288(0xa0) = CONST 
    0x28a: v28a(0x2) = CONST 
    0x28c: v28c(0x10000000000000000000000000000000000000000) = EXP v28a(0x2), v288(0xa0)
    0x28d: v28d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28c(0x10000000000000000000000000000000000000000), v286(0x1)
    0x28e: v28e = CALLER 
    0x28f: v28f = AND v28e, v28d(0xffffffffffffffffffffffffffffffffffffffff)
    0x290: v290(0x0) = CONST 
    0x294: MSTORE v290(0x0), v28f
    0x295: v295(0xd) = CONST 
    0x297: v297(0x20) = CONST 
    0x299: MSTORE v297(0x20), v295(0xd)
    0x29a: v29a(0x40) = CONST 
    0x29d: v29d = SHA3 v290(0x0), v29a(0x40)
    0x29f: v29f = SLOAD v29d
    0x2a0: v2a0(0x1) = CONST 
    0x2a2: v2a2 = ADD v2a0(0x1), v29f
    0x2a4: SSTORE v29d, v2a2
    0x30c0: v30c0(0x2a5) = CONST 
    0x30e0: JUMP v30c0(0x2a5)

    Begin block 0x134c
    prev=[0x1a9], succ=[]
    =================================
    0x134d: v134d(0x0) = CONST 
    0x1350: REVERT v134d(0x0), v134d(0x0)

    Begin block 0x1328
    prev=[0xfb], succ=[]
    =================================
    0x1329: v1329(0x0) = CONST 
    0x132c: REVERT v1329(0x0), v1329(0x0)

}

