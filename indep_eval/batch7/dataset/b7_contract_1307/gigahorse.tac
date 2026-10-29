// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1307
// Public functions (16):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   mint(address,uint128)  [0xbe29184f]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   setOwner(address)  [0x13af4035]
//   start()  [0xbe9a6555]
//   stop()  [0x7da68f5]
//   stopped()  [0x75f12b21]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (8 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x6, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x6_20_20]
// Access-guarded functions (6):
//   mint(address,uint128) guarded by stor0x6_0_19 [owner/access-guarded]
//   setOwner(address) guarded by stor0x6_0_19 [owner/access-guarded]
//   start() guarded by stor0x6_0_19 [owner/access-guarded]
//   stop() guarded by stor0x6_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x1
//   transferFrom(address,address,uint256) guarded by 0x2
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1db24]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x13b24: v13b24(0x1db24) = CONST 
    0x13b44: JUMPI v13b24(0x1db24), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1e524]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x14524: v14524(0x1e524) = CONST 
    0x14544: JUMPI v14524(0x1e524), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x1ef24]
    =================================
    0x41: v41(0x7da68f5) = CONST 
    0x46: v46 = EQ v41(0x7da68f5), v34
    0x14f24: v14f24(0x1ef24) = CONST 
    0x14f44: JUMPI v14f24(0x1ef24), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1f924]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x15924: v15924(0x1f924) = CONST 
    0x15944: JUMPI v15924(0x1f924), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x20324]
    =================================
    0x57: v57(0x13af4035) = CONST 
    0x5c: v5c = EQ v57(0x13af4035), v34
    0x16324: v16324(0x20324) = CONST 
    0x16344: JUMPI v16324(0x20324), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x20d24]
    =================================
    0x62: v62(0x18160ddd) = CONST 
    0x67: v67 = EQ v62(0x18160ddd), v34
    0x16d24: v16d24(0x20d24) = CONST 
    0x16d44: JUMPI v16d24(0x20d24), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x21724]
    =================================
    0x6d: v6d(0x23b872dd) = CONST 
    0x72: v72 = EQ v6d(0x23b872dd), v34
    0x17724: v17724(0x21724) = CONST 
    0x17744: JUMPI v17724(0x21724), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x22124]
    =================================
    0x78: v78(0x313ce567) = CONST 
    0x7d: v7d = EQ v78(0x313ce567), v34
    0x18124: v18124(0x22124) = CONST 
    0x18144: JUMPI v18124(0x22124), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x22b24]
    =================================
    0x83: v83(0x70a08231) = CONST 
    0x88: v88 = EQ v83(0x70a08231), v34
    0x18b24: v18b24(0x22b24) = CONST 
    0x18b44: JUMPI v18b24(0x22b24), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x23524]
    =================================
    0x8e: v8e(0x75f12b21) = CONST 
    0x93: v93 = EQ v8e(0x75f12b21), v34
    0x19524: v19524(0x23524) = CONST 
    0x19544: JUMPI v19524(0x23524), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x23f24]
    =================================
    0x99: v99(0x8da5cb5b) = CONST 
    0x9e: v9e = EQ v99(0x8da5cb5b), v34
    0x19f24: v19f24(0x23f24) = CONST 
    0x19f44: JUMPI v19f24(0x23f24), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x24924]
    =================================
    0xa4: va4(0x95d89b41) = CONST 
    0xa9: va9 = EQ va4(0x95d89b41), v34
    0x1a924: v1a924(0x24924) = CONST 
    0x1a944: JUMPI v1a924(0x24924), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x25324]
    =================================
    0xaf: vaf(0xa9059cbb) = CONST 
    0xb4: vb4 = EQ vaf(0xa9059cbb), v34
    0x1b324: v1b324(0x25324) = CONST 
    0x1b344: JUMPI v1b324(0x25324), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x25d24]
    =================================
    0xba: vba(0xbe29184f) = CONST 
    0xbf: vbf = EQ vba(0xbe29184f), v34
    0x1bd24: v1bd24(0x25d24) = CONST 
    0x1bd44: JUMPI v1bd24(0x25d24), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x26724]
    =================================
    0xc5: vc5(0xbe9a6555) = CONST 
    0xca: vca = EQ vc5(0xbe9a6555), v34
    0x1c724: v1c724(0x26724) = CONST 
    0x1c744: JUMPI v1c724(0x26724), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0x1db24, 0x27124]
    =================================
    0xd0: vd0(0xdd62ed3e) = CONST 
    0xd5: vd5 = EQ vd0(0xdd62ed3e), v34
    0x1d124: v1d124(0x27124) = CONST 
    0x1d144: JUMPI v1d124(0x27124), vd5

    Begin block 0x1db24
    prev=[0x0, 0xcf], succ=[]
    =================================
    0x1db44: v1db44(0xda) = CONST 
    0x1db64: CALLPRIVATE v1db44(0xda)

    Begin block 0x27124
    prev=[0xcf], succ=[]
    =================================
    0x27144: v27144(0x310) = CONST 
    0x27164: CALLPRIVATE v27144(0x310)

    Begin block 0x26724
    prev=[0xc4], succ=[]
    =================================
    0x26744: v26744(0x2fd) = CONST 
    0x26764: CALLPRIVATE v26744(0x2fd)

    Begin block 0x25d24
    prev=[0xb9], succ=[]
    =================================
    0x25d44: v25d44(0x2c9) = CONST 
    0x25d64: CALLPRIVATE v25d44(0x2c9)

    Begin block 0x25324
    prev=[0xae], succ=[]
    =================================
    0x25344: v25344(0x2a7) = CONST 
    0x25364: CALLPRIVATE v25344(0x2a7)

    Begin block 0x24924
    prev=[0xa3], succ=[]
    =================================
    0x24944: v24944(0x294) = CONST 
    0x24964: CALLPRIVATE v24944(0x294)

    Begin block 0x23f24
    prev=[0x98], succ=[]
    =================================
    0x23f44: v23f44(0x265) = CONST 
    0x23f64: CALLPRIVATE v23f44(0x265)

    Begin block 0x23524
    prev=[0x8d], succ=[]
    =================================
    0x23544: v23544(0x252) = CONST 
    0x23564: CALLPRIVATE v23544(0x252)

    Begin block 0x22b24
    prev=[0x82], succ=[]
    =================================
    0x22b44: v22b44(0x233) = CONST 
    0x22b64: CALLPRIVATE v22b44(0x233)

    Begin block 0x22124
    prev=[0x77], succ=[]
    =================================
    0x22144: v22144(0x220) = CONST 
    0x22164: CALLPRIVATE v22144(0x220)

    Begin block 0x21724
    prev=[0x6c], succ=[]
    =================================
    0x21744: v21744(0x1f8) = CONST 
    0x21764: CALLPRIVATE v21744(0x1f8)

    Begin block 0x20d24
    prev=[0x61], succ=[]
    =================================
    0x20d44: v20d44(0x1d3) = CONST 
    0x20d64: CALLPRIVATE v20d44(0x1d3)

    Begin block 0x20324
    prev=[0x56], succ=[]
    =================================
    0x20344: v20344(0x1b4) = CONST 
    0x20364: CALLPRIVATE v20344(0x1b4)

    Begin block 0x1f924
    prev=[0x4b], succ=[]
    =================================
    0x1f944: v1f944(0x17e) = CONST 
    0x1f964: CALLPRIVATE v1f944(0x17e)

    Begin block 0x1ef24
    prev=[0x40], succ=[]
    =================================
    0x1ef44: v1ef44(0x169) = CONST 
    0x1ef64: CALLPRIVATE v1ef44(0x169)

    Begin block 0x1e524
    prev=[0xd], succ=[]
    =================================
    0x1e544: v1e544(0xdf) = CONST 
    0x1e564: CALLPRIVATE v1e544(0xdf)

}

function stop()() public {
    Begin block 0x169
    prev=[], succ=[0x170, 0x174]
    =================================
    0x16a: v16a = CALLVALUE 
    0x16b: v16b = ISZERO v16a
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x169], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x169], succ=[0x3d3]
    =================================
    0x175: v175(0x8836) = CONST 
    0x178: v178(0x3d3) = CONST 
    0x17b: JUMP v178(0x3d3)

    Begin block 0x3d3
    prev=[0x174], succ=[0x3ea, 0x3eb]
    =================================
    0x3d4: v3d4(0x6) = CONST 
    0x3d6: v3d6 = SLOAD v3d4(0x6)
    0x3d7: v3d7 = CALLER 
    0x3d8: v3d8(0x1) = CONST 
    0x3da: v3da(0xa0) = CONST 
    0x3dc: v3dc(0x2) = CONST 
    0x3de: v3de(0x10000000000000000000000000000000000000000) = EXP v3dc(0x2), v3da(0xa0)
    0x3df: v3df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3de(0x10000000000000000000000000000000000000000), v3d8(0x1)
    0x3e2: v3e2 = AND v3df(0xffffffffffffffffffffffffffffffffffffffff), v3d7
    0x3e4: v3e4 = AND v3d6, v3df(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e5: v3e5 = EQ v3e4, v3e2
    0x3e6: v3e6(0x3eb) = CONST 
    0x3e9: JUMPI v3e6(0x3eb), v3e5

    Begin block 0x3ea
    prev=[0x3d3], succ=[]
    =================================
    0x3ea: THROW 

    Begin block 0x3eb
    prev=[0x3d3], succ=[0x8836]
    =================================
    0x3ec: v3ec(0x6) = CONST 
    0x3ef: v3ef = SLOAD v3ec(0x6)
    0x3f0: v3f0(0xff0000000000000000000000000000000000000000) = CONST 
    0x406: v406(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v3f0(0xff0000000000000000000000000000000000000000)
    0x407: v407 = AND v406(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v3ef
    0x408: v408(0xa0) = CONST 
    0x40a: v40a(0x2) = CONST 
    0x40c: v40c(0x10000000000000000000000000000000000000000) = EXP v40a(0x2), v408(0xa0)
    0x40d: v40d = OR v40c(0x10000000000000000000000000000000000000000), v407
    0x40f: SSTORE v3ec(0x6), v40d
    0x410: JUMP v175(0x8836)

    Begin block 0x8836
    prev=[0x3eb], succ=[]
    =================================
    0x8837: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x17e
    prev=[], succ=[0x185, 0x189]
    =================================
    0x17f: v17f = CALLVALUE 
    0x180: v180 = ISZERO v17f
    0x181: v181(0x189) = CONST 
    0x184: JUMPI v181(0x189), v180

    Begin block 0x185
    prev=[0x17e], succ=[]
    =================================
    0x185: v185(0x0) = CONST 
    0x188: REVERT v185(0x0), v185(0x0)

    Begin block 0x189
    prev=[0x17e], succ=[0x8857]
    =================================
    0x18a: v18a(0x8857) = CONST 
    0x18d: v18d(0x1) = CONST 
    0x18f: v18f(0xa0) = CONST 
    0x191: v191(0x2) = CONST 
    0x193: v193(0x10000000000000000000000000000000000000000) = EXP v191(0x2), v18f(0xa0)
    0x194: v194(0xffffffffffffffffffffffffffffffffffffffff) = SUB v193(0x10000000000000000000000000000000000000000), v18d(0x1)
    0x195: v195(0x4) = CONST 
    0x197: v197 = CALLDATALOAD v195(0x4)
    0x198: v198 = AND v197, v194(0xffffffffffffffffffffffffffffffffffffffff)
    0x199: v199(0x24) = CONST 
    0x19b: v19b = CALLDATALOAD v199(0x24)
    0x19c: v19c(0x411) = CONST 
    0x19f: v19f_0 = CALLPRIVATE v19c(0x411), v19b, v198, v18a(0x8857)

    Begin block 0x8857
    prev=[0x189], succ=[]
    =================================
    0x8858: v8858(0x40) = CONST 
    0x885a: v885a = MLOAD v8858(0x40)
    0x885c: v885c = ISZERO v19f_0
    0x885d: v885d = ISZERO v885c
    0x885f: MSTORE v885a, v885d
    0x8860: v8860(0x20) = CONST 
    0x8862: v8862 = ADD v8860(0x20), v885a
    0x8863: v8863(0x40) = CONST 
    0x8865: v8865 = MLOAD v8863(0x40)
    0x8868: v8868 = SUB v8862, v8865
    0x886a: RETURN v8865, v8868

}

function setOwner(address)() public {
    Begin block 0x1b4
    prev=[], succ=[0x1bb, 0x1bf]
    =================================
    0x1b5: v1b5 = CALLVALUE 
    0x1b6: v1b6 = ISZERO v1b5
    0x1b7: v1b7(0x1bf) = CONST 
    0x1ba: JUMPI v1b7(0x1bf), v1b6

    Begin block 0x1bb
    prev=[0x1b4], succ=[]
    =================================
    0x1bb: v1bb(0x0) = CONST 
    0x1be: REVERT v1bb(0x0), v1bb(0x0)

    Begin block 0x1bf
    prev=[0x1b4], succ=[0x492]
    =================================
    0x1c0: v1c0(0x888a) = CONST 
    0x1c3: v1c3(0x1) = CONST 
    0x1c5: v1c5(0xa0) = CONST 
    0x1c7: v1c7(0x2) = CONST 
    0x1c9: v1c9(0x10000000000000000000000000000000000000000) = EXP v1c7(0x2), v1c5(0xa0)
    0x1ca: v1ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c9(0x10000000000000000000000000000000000000000), v1c3(0x1)
    0x1cb: v1cb(0x4) = CONST 
    0x1cd: v1cd = CALLDATALOAD v1cb(0x4)
    0x1ce: v1ce = AND v1cd, v1ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cf: v1cf(0x492) = CONST 
    0x1d2: JUMP v1cf(0x492)

    Begin block 0x492
    prev=[0x1bf], succ=[0x4a9, 0x4aa]
    =================================
    0x493: v493(0x6) = CONST 
    0x495: v495 = SLOAD v493(0x6)
    0x496: v496 = CALLER 
    0x497: v497(0x1) = CONST 
    0x499: v499(0xa0) = CONST 
    0x49b: v49b(0x2) = CONST 
    0x49d: v49d(0x10000000000000000000000000000000000000000) = EXP v49b(0x2), v499(0xa0)
    0x49e: v49e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49d(0x10000000000000000000000000000000000000000), v497(0x1)
    0x4a1: v4a1 = AND v49e(0xffffffffffffffffffffffffffffffffffffffff), v496
    0x4a3: v4a3 = AND v495, v49e(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a4: v4a4 = EQ v4a3, v4a1
    0x4a5: v4a5(0x4aa) = CONST 
    0x4a8: JUMPI v4a5(0x4aa), v4a4

    Begin block 0x4a9
    prev=[0x492], succ=[]
    =================================
    0x4a9: THROW 

    Begin block 0x4aa
    prev=[0x492], succ=[0x888a]
    =================================
    0x4ab: v4ab(0x6) = CONST 
    0x4ae: v4ae = SLOAD v4ab(0x6)
    0x4af: v4af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c4: v4c4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v4af(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c5: v4c5 = AND v4c4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v4ae
    0x4c6: v4c6(0x1) = CONST 
    0x4c8: v4c8(0xa0) = CONST 
    0x4ca: v4ca(0x2) = CONST 
    0x4cc: v4cc(0x10000000000000000000000000000000000000000) = EXP v4ca(0x2), v4c8(0xa0)
    0x4cd: v4cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4cc(0x10000000000000000000000000000000000000000), v4c6(0x1)
    0x4d0: v4d0 = AND v4cd(0xffffffffffffffffffffffffffffffffffffffff), v1ce
    0x4d4: v4d4 = OR v4d0, v4c5
    0x4d8: SSTORE v4ab(0x6), v4d4
    0x4d9: v4d9 = AND v4cd(0xffffffffffffffffffffffffffffffffffffffff), v4d4
    0x4da: v4da(0xce241d7ca1f669fee44b6fc00b8eba2df3bb514eed0f6f668f8f89096e81ed94) = CONST 
    0x4fb: v4fb(0x40) = CONST 
    0x4fd: v4fd = MLOAD v4fb(0x40)
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4fd, v500
    0x505: LOG2 v500, v503, v4da(0xce241d7ca1f669fee44b6fc00b8eba2df3bb514eed0f6f668f8f89096e81ed94), v4d9
    0x507: JUMP v1c0(0x888a)

    Begin block 0x888a
    prev=[0x4aa], succ=[]
    =================================
    0x888b: STOP 

}

function totalSupply()() public {
    Begin block 0x1d3
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1d4: v1d4 = CALLVALUE 
    0x1d5: v1d5 = ISZERO v1d4
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d3], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d3], succ=[0x508]
    =================================
    0x1df: v1df(0x88ab) = CONST 
    0x1e2: v1e2(0x508) = CONST 
    0x1e5: JUMP v1e2(0x508)

    Begin block 0x508
    prev=[0x1de], succ=[0x88ab]
    =================================
    0x509: v509(0x0) = CONST 
    0x50b: v50b = SLOAD v509(0x0)
    0x50d: JUMP v1df(0x88ab)

    Begin block 0x88ab
    prev=[0x508], succ=[]
    =================================
    0x88ac: v88ac(0x40) = CONST 
    0x88ae: v88ae = MLOAD v88ac(0x40)
    0x88b1: MSTORE v88ae, v50b
    0x88b2: v88b2(0x20) = CONST 
    0x88b4: v88b4 = ADD v88b2(0x20), v88ae
    0x88b5: v88b5(0x40) = CONST 
    0x88b7: v88b7 = MLOAD v88b5(0x40)
    0x88ba: v88ba = SUB v88b4, v88b7
    0x88bc: RETURN v88b7, v88ba

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1f8
    prev=[], succ=[0x1ff, 0x203]
    =================================
    0x1f9: v1f9 = CALLVALUE 
    0x1fa: v1fa = ISZERO v1f9
    0x1fb: v1fb(0x203) = CONST 
    0x1fe: JUMPI v1fb(0x203), v1fa

    Begin block 0x1ff
    prev=[0x1f8], succ=[]
    =================================
    0x1ff: v1ff(0x0) = CONST 
    0x202: REVERT v1ff(0x0), v1ff(0x0)

    Begin block 0x203
    prev=[0x1f8], succ=[0x50e]
    =================================
    0x204: v204(0x88dc) = CONST 
    0x207: v207(0x1) = CONST 
    0x209: v209(0xa0) = CONST 
    0x20b: v20b(0x2) = CONST 
    0x20d: v20d(0x10000000000000000000000000000000000000000) = EXP v20b(0x2), v209(0xa0)
    0x20e: v20e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20d(0x10000000000000000000000000000000000000000), v207(0x1)
    0x20f: v20f(0x4) = CONST 
    0x211: v211 = CALLDATALOAD v20f(0x4)
    0x213: v213 = AND v20e(0xffffffffffffffffffffffffffffffffffffffff), v211
    0x215: v215(0x24) = CONST 
    0x217: v217 = CALLDATALOAD v215(0x24)
    0x218: v218 = AND v217, v20e(0xffffffffffffffffffffffffffffffffffffffff)
    0x219: v219(0x44) = CONST 
    0x21b: v21b = CALLDATALOAD v219(0x44)
    0x21c: v21c(0x50e) = CONST 
    0x21f: JUMP v21c(0x50e)

    Begin block 0x50e
    prev=[0x203], succ=[0x524, 0x525]
    =================================
    0x50f: v50f(0x6) = CONST 
    0x511: v511 = SLOAD v50f(0x6)
    0x512: v512(0x0) = CONST 
    0x515: v515(0xa0) = CONST 
    0x517: v517(0x2) = CONST 
    0x519: v519(0x10000000000000000000000000000000000000000) = EXP v517(0x2), v515(0xa0)
    0x51b: v51b = DIV v511, v519(0x10000000000000000000000000000000000000000)
    0x51c: v51c(0xff) = CONST 
    0x51e: v51e = AND v51c(0xff), v51b
    0x51f: v51f = ISZERO v51e
    0x520: v520(0x525) = CONST 
    0x523: JUMPI v520(0x525), v51f

    Begin block 0x524
    prev=[0x50e], succ=[]
    =================================
    0x524: THROW 

    Begin block 0x525
    prev=[0x50e], succ=[0x547, 0x548]
    =================================
    0x526: v526(0x1) = CONST 
    0x528: v528(0xa0) = CONST 
    0x52a: v52a(0x2) = CONST 
    0x52c: v52c(0x10000000000000000000000000000000000000000) = EXP v52a(0x2), v528(0xa0)
    0x52d: v52d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52c(0x10000000000000000000000000000000000000000), v526(0x1)
    0x52f: v52f = AND v213, v52d(0xffffffffffffffffffffffffffffffffffffffff)
    0x530: v530(0x0) = CONST 
    0x534: MSTORE v530(0x0), v52f
    0x535: v535(0x1) = CONST 
    0x537: v537(0x20) = CONST 
    0x539: MSTORE v537(0x20), v535(0x1)
    0x53a: v53a(0x40) = CONST 
    0x53d: v53d = SHA3 v530(0x0), v53a(0x40)
    0x53e: v53e = SLOAD v53d
    0x541: v541 = LT v53e, v21b
    0x542: v542 = ISZERO v541
    0x543: v543(0x548) = CONST 
    0x546: JUMPI v543(0x548), v542

    Begin block 0x547
    prev=[0x525], succ=[]
    =================================
    0x547: THROW 

    Begin block 0x548
    prev=[0x525], succ=[0x578, 0x579]
    =================================
    0x549: v549(0x1) = CONST 
    0x54b: v54b(0xa0) = CONST 
    0x54d: v54d(0x2) = CONST 
    0x54f: v54f(0x10000000000000000000000000000000000000000) = EXP v54d(0x2), v54b(0xa0)
    0x550: v550(0xffffffffffffffffffffffffffffffffffffffff) = SUB v54f(0x10000000000000000000000000000000000000000), v549(0x1)
    0x553: v553 = AND v213, v550(0xffffffffffffffffffffffffffffffffffffffff)
    0x554: v554(0x0) = CONST 
    0x558: MSTORE v554(0x0), v553
    0x559: v559(0x2) = CONST 
    0x55b: v55b(0x20) = CONST 
    0x55f: MSTORE v55b(0x20), v559(0x2)
    0x560: v560(0x40) = CONST 
    0x564: v564 = SHA3 v554(0x0), v560(0x40)
    0x565: v565 = CALLER 
    0x568: v568 = AND v550(0xffffffffffffffffffffffffffffffffffffffff), v565
    0x56a: MSTORE v554(0x0), v568
    0x56d: MSTORE v55b(0x20), v564
    0x56e: v56e = SHA3 v554(0x0), v560(0x40)
    0x56f: v56f = SLOAD v56e
    0x572: v572 = LT v56f, v21b
    0x573: v573 = ISZERO v572
    0x574: v574(0x579) = CONST 
    0x577: JUMPI v574(0x579), v573

    Begin block 0x578
    prev=[0x548], succ=[]
    =================================
    0x578: THROW 

    Begin block 0x579
    prev=[0x548], succ=[0x5aa]
    =================================
    0x57a: v57a(0x1) = CONST 
    0x57c: v57c(0xa0) = CONST 
    0x57e: v57e(0x2) = CONST 
    0x580: v580(0x10000000000000000000000000000000000000000) = EXP v57e(0x2), v57c(0xa0)
    0x581: v581(0xffffffffffffffffffffffffffffffffffffffff) = SUB v580(0x10000000000000000000000000000000000000000), v57a(0x1)
    0x584: v584 = AND v213, v581(0xffffffffffffffffffffffffffffffffffffffff)
    0x585: v585(0x0) = CONST 
    0x589: MSTORE v585(0x0), v584
    0x58a: v58a(0x2) = CONST 
    0x58c: v58c(0x20) = CONST 
    0x590: MSTORE v58c(0x20), v58a(0x2)
    0x591: v591(0x40) = CONST 
    0x595: v595 = SHA3 v585(0x0), v591(0x40)
    0x596: v596 = CALLER 
    0x599: v599 = AND v581(0xffffffffffffffffffffffffffffffffffffffff), v596
    0x59b: MSTORE v585(0x0), v599
    0x59e: MSTORE v58c(0x20), v595
    0x59f: v59f = SHA3 v585(0x0), v591(0x40)
    0x5a0: v5a0 = SLOAD v59f
    0x5a1: v5a1(0x5aa) = CONST 
    0x5a6: v5a6(0x917) = CONST 
    0x5a9: v5a9_0 = CALLPRIVATE v5a6(0x917), v21b, v5a0, v5a1(0x5aa)

    Begin block 0x5aa
    prev=[0x579], succ=[0x5eb]
    =================================
    0x5ab: v5ab(0x1) = CONST 
    0x5ad: v5ad(0xa0) = CONST 
    0x5af: v5af(0x2) = CONST 
    0x5b1: v5b1(0x10000000000000000000000000000000000000000) = EXP v5af(0x2), v5ad(0xa0)
    0x5b2: v5b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b1(0x10000000000000000000000000000000000000000), v5ab(0x1)
    0x5b5: v5b5 = AND v213, v5b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b6: v5b6(0x0) = CONST 
    0x5ba: MSTORE v5b6(0x0), v5b5
    0x5bb: v5bb(0x2) = CONST 
    0x5bd: v5bd(0x20) = CONST 
    0x5c1: MSTORE v5bd(0x20), v5bb(0x2)
    0x5c2: v5c2(0x40) = CONST 
    0x5c6: v5c6 = SHA3 v5b6(0x0), v5c2(0x40)
    0x5c7: v5c7 = CALLER 
    0x5ca: v5ca = AND v5b2(0xffffffffffffffffffffffffffffffffffffffff), v5c7
    0x5cc: MSTORE v5b6(0x0), v5ca
    0x5cf: MSTORE v5bd(0x20), v5c6
    0x5d2: v5d2 = SHA3 v5b6(0x0), v5c2(0x40)
    0x5d6: SSTORE v5d2, v5a9_0
    0x5d9: MSTORE v5b6(0x0), v5b5
    0x5da: v5da(0x1) = CONST 
    0x5de: MSTORE v5bd(0x20), v5da(0x1)
    0x5e0: v5e0 = SHA3 v5b6(0x0), v5c2(0x40)
    0x5e1: v5e1 = SLOAD v5e0
    0x5e2: v5e2(0x5eb) = CONST 
    0x5e7: v5e7(0x917) = CONST 
    0x5ea: v5ea_0 = CALLPRIVATE v5e7(0x917), v21b, v5e1, v5e2(0x5eb)

    Begin block 0x5eb
    prev=[0x5aa], succ=[0x61a]
    =================================
    0x5ec: v5ec(0x1) = CONST 
    0x5ee: v5ee(0xa0) = CONST 
    0x5f0: v5f0(0x2) = CONST 
    0x5f2: v5f2(0x10000000000000000000000000000000000000000) = EXP v5f0(0x2), v5ee(0xa0)
    0x5f3: v5f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f2(0x10000000000000000000000000000000000000000), v5ec(0x1)
    0x5f6: v5f6 = AND v213, v5f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f7: v5f7(0x0) = CONST 
    0x5fb: MSTORE v5f7(0x0), v5f6
    0x5fc: v5fc(0x1) = CONST 
    0x5fe: v5fe(0x20) = CONST 
    0x600: MSTORE v5fe(0x20), v5fc(0x1)
    0x601: v601(0x40) = CONST 
    0x605: v605 = SHA3 v5f7(0x0), v601(0x40)
    0x609: SSTORE v605, v5ea_0
    0x60c: v60c = AND v218, v5f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x60e: MSTORE v5f7(0x0), v60c
    0x60f: v60f = SHA3 v5f7(0x0), v601(0x40)
    0x610: v610 = SLOAD v60f
    0x611: v611(0x61a) = CONST 
    0x616: v616(0x924) = CONST 
    0x619: v619_0 = CALLPRIVATE v616(0x924), v21b, v610, v611(0x61a)

    Begin block 0x61a
    prev=[0x5eb], succ=[0x88dc]
    =================================
    0x61b: v61b(0x1) = CONST 
    0x61d: v61d(0xa0) = CONST 
    0x61f: v61f(0x2) = CONST 
    0x621: v621(0x10000000000000000000000000000000000000000) = EXP v61f(0x2), v61d(0xa0)
    0x622: v622(0xffffffffffffffffffffffffffffffffffffffff) = SUB v621(0x10000000000000000000000000000000000000000), v61b(0x1)
    0x625: v625 = AND v218, v622(0xffffffffffffffffffffffffffffffffffffffff)
    0x626: v626(0x0) = CONST 
    0x62a: MSTORE v626(0x0), v625
    0x62b: v62b(0x1) = CONST 
    0x62d: v62d(0x20) = CONST 
    0x62f: MSTORE v62d(0x20), v62b(0x1)
    0x630: v630(0x40) = CONST 
    0x635: v635 = SHA3 v626(0x0), v630(0x40)
    0x639: SSTORE v635, v619_0
    0x63d: v63d = AND v213, v622(0xffffffffffffffffffffffffffffffffffffffff)
    0x63f: v63f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x663: v663 = MLOAD v630(0x40)
    0x666: MSTORE v663, v21b
    0x667: v667(0x20) = CONST 
    0x669: v669 = ADD v667(0x20), v663
    0x66a: v66a(0x40) = CONST 
    0x66c: v66c = MLOAD v66a(0x40)
    0x66f: v66f = SUB v669, v66c
    0x671: LOG3 v66c, v66f, v63f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v63d, v625
    0x673: v673(0x1) = CONST 
    0x67a: JUMP v204(0x88dc)

    Begin block 0x88dc
    prev=[0x61a], succ=[]
    =================================
    0x88dd: v88dd(0x40) = CONST 
    0x88df: v88df = MLOAD v88dd(0x40)
    0x88e1: v88e1 = ISZERO v673(0x1)
    0x88e2: v88e2 = ISZERO v88e1
    0x88e4: MSTORE v88df, v88e2
    0x88e5: v88e5(0x20) = CONST 
    0x88e7: v88e7 = ADD v88e5(0x20), v88df
    0x88e8: v88e8(0x40) = CONST 
    0x88ea: v88ea = MLOAD v88e8(0x40)
    0x88ed: v88ed = SUB v88e7, v88ea
    0x88ef: RETURN v88ea, v88ed

}

function decimals()() public {
    Begin block 0x220
    prev=[], succ=[0x227, 0x22b]
    =================================
    0x221: v221 = CALLVALUE 
    0x222: v222 = ISZERO v221
    0x223: v223(0x22b) = CONST 
    0x226: JUMPI v223(0x22b), v222

    Begin block 0x227
    prev=[0x220], succ=[]
    =================================
    0x227: v227(0x0) = CONST 
    0x22a: REVERT v227(0x0), v227(0x0)

    Begin block 0x22b
    prev=[0x220], succ=[0x67b]
    =================================
    0x22c: v22c(0x890f) = CONST 
    0x22f: v22f(0x67b) = CONST 
    0x232: JUMP v22f(0x67b)

    Begin block 0x67b
    prev=[0x22b], succ=[0x890f]
    =================================
    0x67c: v67c(0x5) = CONST 
    0x67e: v67e = SLOAD v67c(0x5)
    0x680: JUMP v22c(0x890f)

    Begin block 0x890f
    prev=[0x67b], succ=[]
    =================================
    0x8910: v8910(0x40) = CONST 
    0x8912: v8912 = MLOAD v8910(0x40)
    0x8915: MSTORE v8912, v67e
    0x8916: v8916(0x20) = CONST 
    0x8918: v8918 = ADD v8916(0x20), v8912
    0x8919: v8919(0x40) = CONST 
    0x891b: v891b = MLOAD v8919(0x40)
    0x891e: v891e = SUB v8918, v891b
    0x8920: RETURN v891b, v891e

}

function balanceOf(address)() public {
    Begin block 0x233
    prev=[], succ=[0x23a, 0x23e]
    =================================
    0x234: v234 = CALLVALUE 
    0x235: v235 = ISZERO v234
    0x236: v236(0x23e) = CONST 
    0x239: JUMPI v236(0x23e), v235

    Begin block 0x23a
    prev=[0x233], succ=[]
    =================================
    0x23a: v23a(0x0) = CONST 
    0x23d: REVERT v23a(0x0), v23a(0x0)

    Begin block 0x23e
    prev=[0x233], succ=[0x681]
    =================================
    0x23f: v23f(0x8940) = CONST 
    0x242: v242(0x1) = CONST 
    0x244: v244(0xa0) = CONST 
    0x246: v246(0x2) = CONST 
    0x248: v248(0x10000000000000000000000000000000000000000) = EXP v246(0x2), v244(0xa0)
    0x249: v249(0xffffffffffffffffffffffffffffffffffffffff) = SUB v248(0x10000000000000000000000000000000000000000), v242(0x1)
    0x24a: v24a(0x4) = CONST 
    0x24c: v24c = CALLDATALOAD v24a(0x4)
    0x24d: v24d = AND v24c, v249(0xffffffffffffffffffffffffffffffffffffffff)
    0x24e: v24e(0x681) = CONST 
    0x251: JUMP v24e(0x681)

    Begin block 0x681
    prev=[0x23e], succ=[0x8940]
    =================================
    0x682: v682(0x1) = CONST 
    0x684: v684(0xa0) = CONST 
    0x686: v686(0x2) = CONST 
    0x688: v688(0x10000000000000000000000000000000000000000) = EXP v686(0x2), v684(0xa0)
    0x689: v689(0xffffffffffffffffffffffffffffffffffffffff) = SUB v688(0x10000000000000000000000000000000000000000), v682(0x1)
    0x68a: v68a = AND v689(0xffffffffffffffffffffffffffffffffffffffff), v24d
    0x68b: v68b(0x0) = CONST 
    0x68f: MSTORE v68b(0x0), v68a
    0x690: v690(0x1) = CONST 
    0x692: v692(0x20) = CONST 
    0x694: MSTORE v692(0x20), v690(0x1)
    0x695: v695(0x40) = CONST 
    0x698: v698 = SHA3 v68b(0x0), v695(0x40)
    0x699: v699 = SLOAD v698
    0x69b: JUMP v23f(0x8940)

    Begin block 0x8940
    prev=[0x681], succ=[]
    =================================
    0x8941: v8941(0x40) = CONST 
    0x8943: v8943 = MLOAD v8941(0x40)
    0x8946: MSTORE v8943, v699
    0x8947: v8947(0x20) = CONST 
    0x8949: v8949 = ADD v8947(0x20), v8943
    0x894a: v894a(0x40) = CONST 
    0x894c: v894c = MLOAD v894a(0x40)
    0x894f: v894f = SUB v8949, v894c
    0x8951: RETURN v894c, v894f

}

function stopped()() public {
    Begin block 0x252
    prev=[], succ=[0x259, 0x25d]
    =================================
    0x253: v253 = CALLVALUE 
    0x254: v254 = ISZERO v253
    0x255: v255(0x25d) = CONST 
    0x258: JUMPI v255(0x25d), v254

    Begin block 0x259
    prev=[0x252], succ=[]
    =================================
    0x259: v259(0x0) = CONST 
    0x25c: REVERT v259(0x0), v259(0x0)

    Begin block 0x25d
    prev=[0x252], succ=[0x69c]
    =================================
    0x25e: v25e(0x8971) = CONST 
    0x261: v261(0x69c) = CONST 
    0x264: JUMP v261(0x69c)

    Begin block 0x69c
    prev=[0x25d], succ=[0x8971]
    =================================
    0x69d: v69d(0x6) = CONST 
    0x69f: v69f = SLOAD v69d(0x6)
    0x6a0: v6a0(0xa0) = CONST 
    0x6a2: v6a2(0x2) = CONST 
    0x6a4: v6a4(0x10000000000000000000000000000000000000000) = EXP v6a2(0x2), v6a0(0xa0)
    0x6a6: v6a6 = DIV v69f, v6a4(0x10000000000000000000000000000000000000000)
    0x6a7: v6a7(0xff) = CONST 
    0x6a9: v6a9 = AND v6a7(0xff), v6a6
    0x6ab: JUMP v25e(0x8971)

    Begin block 0x8971
    prev=[0x69c], succ=[]
    =================================
    0x8972: v8972(0x40) = CONST 
    0x8974: v8974 = MLOAD v8972(0x40)
    0x8976: v8976 = ISZERO v6a9
    0x8977: v8977 = ISZERO v8976
    0x8979: MSTORE v8974, v8977
    0x897a: v897a(0x20) = CONST 
    0x897c: v897c = ADD v897a(0x20), v8974
    0x897d: v897d(0x40) = CONST 
    0x897f: v897f = MLOAD v897d(0x40)
    0x8982: v8982 = SUB v897c, v897f
    0x8984: RETURN v897f, v8982

}

function owner()() public {
    Begin block 0x265
    prev=[], succ=[0x26c, 0x270]
    =================================
    0x266: v266 = CALLVALUE 
    0x267: v267 = ISZERO v266
    0x268: v268(0x270) = CONST 
    0x26b: JUMPI v268(0x270), v267

    Begin block 0x26c
    prev=[0x265], succ=[]
    =================================
    0x26c: v26c(0x0) = CONST 
    0x26f: REVERT v26c(0x0), v26c(0x0)

    Begin block 0x270
    prev=[0x265], succ=[0x6ac]
    =================================
    0x271: v271(0x278) = CONST 
    0x274: v274(0x6ac) = CONST 
    0x277: JUMP v274(0x6ac)

    Begin block 0x6ac
    prev=[0x270], succ=[0x278]
    =================================
    0x6ad: v6ad(0x6) = CONST 
    0x6af: v6af = SLOAD v6ad(0x6)
    0x6b0: v6b0(0x1) = CONST 
    0x6b2: v6b2(0xa0) = CONST 
    0x6b4: v6b4(0x2) = CONST 
    0x6b6: v6b6(0x10000000000000000000000000000000000000000) = EXP v6b4(0x2), v6b2(0xa0)
    0x6b7: v6b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b6(0x10000000000000000000000000000000000000000), v6b0(0x1)
    0x6b8: v6b8 = AND v6b7(0xffffffffffffffffffffffffffffffffffffffff), v6af
    0x6ba: JUMP v271(0x278)

    Begin block 0x278
    prev=[0x6ac], succ=[]
    =================================
    0x279: v279(0x40) = CONST 
    0x27b: v27b = MLOAD v279(0x40)
    0x27c: v27c(0x1) = CONST 
    0x27e: v27e(0xa0) = CONST 
    0x280: v280(0x2) = CONST 
    0x282: v282(0x10000000000000000000000000000000000000000) = EXP v280(0x2), v27e(0xa0)
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffff) = SUB v282(0x10000000000000000000000000000000000000000), v27c(0x1)
    0x286: v286 = AND v6b8, v283(0xffffffffffffffffffffffffffffffffffffffff)
    0x288: MSTORE v27b, v286
    0x289: v289(0x20) = CONST 
    0x28b: v28b = ADD v289(0x20), v27b
    0x28c: v28c(0x40) = CONST 
    0x28e: v28e = MLOAD v28c(0x40)
    0x291: v291 = SUB v28b, v28e
    0x293: RETURN v28e, v291

}

function symbol()() public {
    Begin block 0x294
    prev=[], succ=[0x29b, 0x29f]
    =================================
    0x295: v295 = CALLVALUE 
    0x296: v296 = ISZERO v295
    0x297: v297(0x29f) = CONST 
    0x29a: JUMPI v297(0x29f), v296

    Begin block 0x29b
    prev=[0x294], succ=[]
    =================================
    0x29b: v29b(0x0) = CONST 
    0x29e: REVERT v29b(0x0), v29b(0x0)

    Begin block 0x29f
    prev=[0x294], succ=[0x89a4]
    =================================
    0x2a0: v2a0(0x89a4) = CONST 
    0x2a3: v2a3(0x6bb) = CONST 
    0x2a6: v2a6_0, v2a6_1 = CALLPRIVATE v2a3(0x6bb), v2a0(0x89a4)

    Begin block 0x89a4
    prev=[0x29f], succ=[0x1160x294]
    =================================
    0x89a5: v89a5(0x40) = CONST 
    0x89a7: v89a7 = MLOAD v89a5(0x40)
    0x89a8: v89a8(0x20) = CONST 
    0x89ac: MSTORE v89a7, v89a8(0x20)
    0x89b0: v89b0 = ADD v89a7, v89a8(0x20)
    0x89b4: v89b4 = MLOAD v2a6_0
    0x89b6: MSTORE v89b0, v89b4
    0x89b7: v89b7(0x20) = CONST 
    0x89b9: v89b9 = ADD v89b7(0x20), v89b0
    0x89bd: v89bd = MLOAD v2a6_0
    0x89bf: v89bf(0x20) = CONST 
    0x89c1: v89c1 = ADD v89bf(0x20), v2a6_0
    0x89c6: v89c6(0x0) = CONST 
    0x9b8a: v9b8a(0x116) = CONST 
    0x9baa: JUMP v9b8a(0x116)

    Begin block 0x1160x294
    prev=[0x89a4, 0x11f0x294], succ=[0x11f0x294, 0x12e0x294]
    =================================
    0x1160x294_0x0: v116294_0 = PHI v89c6(0x0), v294129
    0x1190x294: v294119 = LT v116294_0, v89bd
    0x11a0x294: v29411a = ISZERO v294119
    0x11b0x294: v29411b(0x12e) = CONST 
    0x11e0x294: JUMPI v29411b(0x12e), v29411a

    Begin block 0x11f0x294
    prev=[0x1160x294], succ=[0x1160x294]
    =================================
    0x11f0x294_0x0: v11f294_0 = PHI v89c6(0x0), v294129
    0x1210x294: v294121 = ADD v89c1, v11f294_0
    0x1220x294: v294122 = MLOAD v294121
    0x1250x294: v294125 = ADD v11f294_0, v89b9
    0x1260x294: MSTORE v294125, v294122
    0x1270x294: v294127(0x20) = CONST 
    0x1290x294: v294129 = ADD v294127(0x20), v11f294_0
    0x12a0x294: v29412a(0x116) = CONST 
    0x12d0x294: JUMP v29412a(0x116)

    Begin block 0x12e0x294
    prev=[0x1160x294], succ=[0x1420x294, 0x15b0x294]
    =================================
    0x1370x294: v294137 = ADD v89bd, v89b9
    0x1390x294: v294139(0x1f) = CONST 
    0x13b0x294: v29413b = AND v294139(0x1f), v89bd
    0x13d0x294: v29413d = ISZERO v29413b
    0x13e0x294: v29413e(0x15b) = CONST 
    0x1410x294: JUMPI v29413e(0x15b), v29413d

    Begin block 0x1420x294
    prev=[0x12e0x294], succ=[0x15b0x294]
    =================================
    0x1440x294: v294144 = SUB v294137, v29413b
    0x1460x294: v294146 = MLOAD v294144
    0x1470x294: v294147(0x1) = CONST 
    0x14a0x294: v29414a(0x20) = CONST 
    0x14c0x294: v29414c = SUB v29414a(0x20), v29413b
    0x14d0x294: v29414d(0x100) = CONST 
    0x1500x294: v294150 = EXP v29414d(0x100), v29414c
    0x1510x294: v294151 = SUB v294150, v294147(0x1)
    0x1520x294: v294152 = NOT v294151
    0x1530x294: v294153 = AND v294152, v294146
    0x1550x294: MSTORE v294144, v294153
    0x1560x294: v294156(0x20) = CONST 
    0x1580x294: v294158 = ADD v294156(0x20), v294144
    0x1cd80x294: v2941cd8(0x15b) = CONST 
    0x1cf80x294: JUMP v2941cd8(0x15b)

    Begin block 0x15b0x294
    prev=[0x12e0x294, 0x1420x294], succ=[]
    =================================
    0x15b0x294_0x1: v15b294_1 = PHI v294158, v294137
    0x1610x294: v294161(0x40) = CONST 
    0x1630x294: v294163 = MLOAD v294161(0x40)
    0x1660x294: v294166 = SUB v15b294_1, v294163
    0x1680x294: RETURN v294163, v294166

}

function transfer(address,uint256)() public {
    Begin block 0x2a7
    prev=[], succ=[0x2ae, 0x2b2]
    =================================
    0x2a8: v2a8 = CALLVALUE 
    0x2a9: v2a9 = ISZERO v2a8
    0x2aa: v2aa(0x2b2) = CONST 
    0x2ad: JUMPI v2aa(0x2b2), v2a9

    Begin block 0x2ae
    prev=[0x2a7], succ=[]
    =================================
    0x2ae: v2ae(0x0) = CONST 
    0x2b1: REVERT v2ae(0x0), v2ae(0x0)

    Begin block 0x2b2
    prev=[0x2a7], succ=[0x726]
    =================================
    0x2b3: v2b3(0x9bca) = CONST 
    0x2b6: v2b6(0x1) = CONST 
    0x2b8: v2b8(0xa0) = CONST 
    0x2ba: v2ba(0x2) = CONST 
    0x2bc: v2bc(0x10000000000000000000000000000000000000000) = EXP v2ba(0x2), v2b8(0xa0)
    0x2bd: v2bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bc(0x10000000000000000000000000000000000000000), v2b6(0x1)
    0x2be: v2be(0x4) = CONST 
    0x2c0: v2c0 = CALLDATALOAD v2be(0x4)
    0x2c1: v2c1 = AND v2c0, v2bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c2: v2c2(0x24) = CONST 
    0x2c4: v2c4 = CALLDATALOAD v2c2(0x24)
    0x2c5: v2c5(0x726) = CONST 
    0x2c8: JUMP v2c5(0x726)

    Begin block 0x726
    prev=[0x2b2], succ=[0x73c, 0x73d]
    =================================
    0x727: v727(0x6) = CONST 
    0x729: v729 = SLOAD v727(0x6)
    0x72a: v72a(0x0) = CONST 
    0x72d: v72d(0xa0) = CONST 
    0x72f: v72f(0x2) = CONST 
    0x731: v731(0x10000000000000000000000000000000000000000) = EXP v72f(0x2), v72d(0xa0)
    0x733: v733 = DIV v729, v731(0x10000000000000000000000000000000000000000)
    0x734: v734(0xff) = CONST 
    0x736: v736 = AND v734(0xff), v733
    0x737: v737 = ISZERO v736
    0x738: v738(0x73d) = CONST 
    0x73b: JUMPI v738(0x73d), v737

    Begin block 0x73c
    prev=[0x726], succ=[]
    =================================
    0x73c: THROW 

    Begin block 0x73d
    prev=[0x726], succ=[0x75f, 0x760]
    =================================
    0x73e: v73e(0x1) = CONST 
    0x740: v740(0xa0) = CONST 
    0x742: v742(0x2) = CONST 
    0x744: v744(0x10000000000000000000000000000000000000000) = EXP v742(0x2), v740(0xa0)
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = SUB v744(0x10000000000000000000000000000000000000000), v73e(0x1)
    0x746: v746 = CALLER 
    0x747: v747 = AND v746, v745(0xffffffffffffffffffffffffffffffffffffffff)
    0x748: v748(0x0) = CONST 
    0x74c: MSTORE v748(0x0), v747
    0x74d: v74d(0x1) = CONST 
    0x74f: v74f(0x20) = CONST 
    0x751: MSTORE v74f(0x20), v74d(0x1)
    0x752: v752(0x40) = CONST 
    0x755: v755 = SHA3 v748(0x0), v752(0x40)
    0x756: v756 = SLOAD v755
    0x759: v759 = LT v756, v2c4
    0x75a: v75a = ISZERO v759
    0x75b: v75b(0x760) = CONST 
    0x75e: JUMPI v75b(0x760), v75a

    Begin block 0x75f
    prev=[0x73d], succ=[]
    =================================
    0x75f: THROW 

    Begin block 0x760
    prev=[0x73d], succ=[0x783]
    =================================
    0x761: v761(0x1) = CONST 
    0x763: v763(0xa0) = CONST 
    0x765: v765(0x2) = CONST 
    0x767: v767(0x10000000000000000000000000000000000000000) = EXP v765(0x2), v763(0xa0)
    0x768: v768(0xffffffffffffffffffffffffffffffffffffffff) = SUB v767(0x10000000000000000000000000000000000000000), v761(0x1)
    0x769: v769 = CALLER 
    0x76a: v76a = AND v769, v768(0xffffffffffffffffffffffffffffffffffffffff)
    0x76b: v76b(0x0) = CONST 
    0x76f: MSTORE v76b(0x0), v76a
    0x770: v770(0x1) = CONST 
    0x772: v772(0x20) = CONST 
    0x774: MSTORE v772(0x20), v770(0x1)
    0x775: v775(0x40) = CONST 
    0x778: v778 = SHA3 v76b(0x0), v775(0x40)
    0x779: v779 = SLOAD v778
    0x77a: v77a(0x783) = CONST 
    0x77f: v77f(0x917) = CONST 
    0x782: v782_0 = CALLPRIVATE v77f(0x917), v2c4, v779, v77a(0x783)

    Begin block 0x783
    prev=[0x760], succ=[0x7b2]
    =================================
    0x784: v784(0x1) = CONST 
    0x786: v786(0xa0) = CONST 
    0x788: v788(0x2) = CONST 
    0x78a: v78a(0x10000000000000000000000000000000000000000) = EXP v788(0x2), v786(0xa0)
    0x78b: v78b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78a(0x10000000000000000000000000000000000000000), v784(0x1)
    0x78c: v78c = CALLER 
    0x78e: v78e = AND v78b(0xffffffffffffffffffffffffffffffffffffffff), v78c
    0x78f: v78f(0x0) = CONST 
    0x793: MSTORE v78f(0x0), v78e
    0x794: v794(0x1) = CONST 
    0x796: v796(0x20) = CONST 
    0x798: MSTORE v796(0x20), v794(0x1)
    0x799: v799(0x40) = CONST 
    0x79d: v79d = SHA3 v78f(0x0), v799(0x40)
    0x7a1: SSTORE v79d, v782_0
    0x7a4: v7a4 = AND v2c1, v78b(0xffffffffffffffffffffffffffffffffffffffff)
    0x7a6: MSTORE v78f(0x0), v7a4
    0x7a7: v7a7 = SHA3 v78f(0x0), v799(0x40)
    0x7a8: v7a8 = SLOAD v7a7
    0x7a9: v7a9(0x7b2) = CONST 
    0x7ae: v7ae(0x924) = CONST 
    0x7b1: v7b1_0 = CALLPRIVATE v7ae(0x924), v2c4, v7a8, v7a9(0x7b2)

    Begin block 0x7b2
    prev=[0x783], succ=[0x9bca]
    =================================
    0x7b3: v7b3(0x1) = CONST 
    0x7b5: v7b5(0xa0) = CONST 
    0x7b7: v7b7(0x2) = CONST 
    0x7b9: v7b9(0x10000000000000000000000000000000000000000) = EXP v7b7(0x2), v7b5(0xa0)
    0x7ba: v7ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b9(0x10000000000000000000000000000000000000000), v7b3(0x1)
    0x7bd: v7bd = AND v2c1, v7ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x7be: v7be(0x0) = CONST 
    0x7c2: MSTORE v7be(0x0), v7bd
    0x7c3: v7c3(0x1) = CONST 
    0x7c5: v7c5(0x20) = CONST 
    0x7c7: MSTORE v7c5(0x20), v7c3(0x1)
    0x7c8: v7c8(0x40) = CONST 
    0x7cd: v7cd = SHA3 v7be(0x0), v7c8(0x40)
    0x7d1: SSTORE v7cd, v7b1_0
    0x7d3: v7d3 = CALLER 
    0x7d6: v7d6 = AND v7ba(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x7d8: v7d8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x7fc: v7fc = MLOAD v7c8(0x40)
    0x7ff: MSTORE v7fc, v2c4
    0x800: v800(0x20) = CONST 
    0x802: v802 = ADD v800(0x20), v7fc
    0x803: v803(0x40) = CONST 
    0x805: v805 = MLOAD v803(0x40)
    0x808: v808 = SUB v802, v805
    0x80a: LOG3 v805, v808, v7d8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7d6, v7bd
    0x80c: v80c(0x1) = CONST 
    0x812: JUMP v2b3(0x9bca)

    Begin block 0x9bca
    prev=[0x7b2], succ=[]
    =================================
    0x9bcb: v9bcb(0x40) = CONST 
    0x9bcd: v9bcd = MLOAD v9bcb(0x40)
    0x9bcf: v9bcf = ISZERO v80c(0x1)
    0x9bd0: v9bd0 = ISZERO v9bcf
    0x9bd2: MSTORE v9bcd, v9bd0
    0x9bd3: v9bd3(0x20) = CONST 
    0x9bd5: v9bd5 = ADD v9bd3(0x20), v9bcd
    0x9bd6: v9bd6(0x40) = CONST 
    0x9bd8: v9bd8 = MLOAD v9bd6(0x40)
    0x9bdb: v9bdb = SUB v9bd5, v9bd8
    0x9bdd: RETURN v9bd8, v9bdb

}

function mint(address,uint128)() public {
    Begin block 0x2c9
    prev=[], succ=[0x2d0, 0x2d4]
    =================================
    0x2ca: v2ca = CALLVALUE 
    0x2cb: v2cb = ISZERO v2ca
    0x2cc: v2cc(0x2d4) = CONST 
    0x2cf: JUMPI v2cc(0x2d4), v2cb

    Begin block 0x2d0
    prev=[0x2c9], succ=[]
    =================================
    0x2d0: v2d0(0x0) = CONST 
    0x2d3: REVERT v2d0(0x0), v2d0(0x0)

    Begin block 0x2d4
    prev=[0x2c9], succ=[0x813]
    =================================
    0x2d5: v2d5(0x9bfd) = CONST 
    0x2d8: v2d8(0x1) = CONST 
    0x2da: v2da(0xa0) = CONST 
    0x2dc: v2dc(0x2) = CONST 
    0x2de: v2de(0x10000000000000000000000000000000000000000) = EXP v2dc(0x2), v2da(0xa0)
    0x2df: v2df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2de(0x10000000000000000000000000000000000000000), v2d8(0x1)
    0x2e0: v2e0(0x4) = CONST 
    0x2e2: v2e2 = CALLDATALOAD v2e0(0x4)
    0x2e3: v2e3 = AND v2e2, v2df(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e4: v2e4(0xffffffffffffffffffffffffffffffff) = CONST 
    0x2f5: v2f5(0x24) = CONST 
    0x2f7: v2f7 = CALLDATALOAD v2f5(0x24)
    0x2f8: v2f8 = AND v2f7, v2e4(0xffffffffffffffffffffffffffffffff)
    0x2f9: v2f9(0x813) = CONST 
    0x2fc: JUMP v2f9(0x813)

    Begin block 0x813
    prev=[0x2d4], succ=[0x82a, 0x82b]
    =================================
    0x814: v814(0x6) = CONST 
    0x816: v816 = SLOAD v814(0x6)
    0x817: v817 = CALLER 
    0x818: v818(0x1) = CONST 
    0x81a: v81a(0xa0) = CONST 
    0x81c: v81c(0x2) = CONST 
    0x81e: v81e(0x10000000000000000000000000000000000000000) = EXP v81c(0x2), v81a(0xa0)
    0x81f: v81f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v81e(0x10000000000000000000000000000000000000000), v818(0x1)
    0x822: v822 = AND v81f(0xffffffffffffffffffffffffffffffffffffffff), v817
    0x824: v824 = AND v816, v81f(0xffffffffffffffffffffffffffffffffffffffff)
    0x825: v825 = EQ v824, v822
    0x826: v826(0x82b) = CONST 
    0x829: JUMPI v826(0x82b), v825

    Begin block 0x82a
    prev=[0x813], succ=[]
    =================================
    0x82a: THROW 

    Begin block 0x82b
    prev=[0x813], succ=[0x83e, 0x83f]
    =================================
    0x82c: v82c(0x6) = CONST 
    0x82e: v82e = SLOAD v82c(0x6)
    0x82f: v82f(0xa0) = CONST 
    0x831: v831(0x2) = CONST 
    0x833: v833(0x10000000000000000000000000000000000000000) = EXP v831(0x2), v82f(0xa0)
    0x835: v835 = DIV v82e, v833(0x10000000000000000000000000000000000000000)
    0x836: v836(0xff) = CONST 
    0x838: v838 = AND v836(0xff), v835
    0x839: v839 = ISZERO v838
    0x83a: v83a(0x83f) = CONST 
    0x83d: JUMPI v83a(0x83f), v839

    Begin block 0x83e
    prev=[0x82b], succ=[]
    =================================
    0x83e: THROW 

    Begin block 0x83f
    prev=[0x82b], succ=[0x874]
    =================================
    0x840: v840(0x1) = CONST 
    0x842: v842(0xa0) = CONST 
    0x844: v844(0x2) = CONST 
    0x846: v846(0x10000000000000000000000000000000000000000) = EXP v844(0x2), v842(0xa0)
    0x847: v847(0xffffffffffffffffffffffffffffffffffffffff) = SUB v846(0x10000000000000000000000000000000000000000), v840(0x1)
    0x849: v849 = AND v2e3, v847(0xffffffffffffffffffffffffffffffffffffffff)
    0x84a: v84a(0x0) = CONST 
    0x84e: MSTORE v84a(0x0), v849
    0x84f: v84f(0x1) = CONST 
    0x851: v851(0x20) = CONST 
    0x853: MSTORE v851(0x20), v84f(0x1)
    0x854: v854(0x40) = CONST 
    0x857: v857 = SHA3 v84a(0x0), v854(0x40)
    0x858: v858 = SLOAD v857
    0x859: v859(0x874) = CONST 
    0x85d: v85d(0xffffffffffffffffffffffffffffffff) = CONST 
    0x86f: v86f = AND v2f8, v85d(0xffffffffffffffffffffffffffffffff)
    0x870: v870(0x924) = CONST 
    0x873: v873_0 = CALLPRIVATE v870(0x924), v86f, v858, v859(0x874)

    Begin block 0x874
    prev=[0x83f], succ=[0x8ad]
    =================================
    0x875: v875(0x1) = CONST 
    0x877: v877(0xa0) = CONST 
    0x879: v879(0x2) = CONST 
    0x87b: v87b(0x10000000000000000000000000000000000000000) = EXP v879(0x2), v877(0xa0)
    0x87c: v87c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v87b(0x10000000000000000000000000000000000000000), v875(0x1)
    0x87e: v87e = AND v2e3, v87c(0xffffffffffffffffffffffffffffffffffffffff)
    0x87f: v87f(0x0) = CONST 
    0x883: MSTORE v87f(0x0), v87e
    0x884: v884(0x1) = CONST 
    0x886: v886(0x20) = CONST 
    0x888: MSTORE v886(0x20), v884(0x1)
    0x889: v889(0x40) = CONST 
    0x88c: v88c = SHA3 v87f(0x0), v889(0x40)
    0x890: SSTORE v88c, v873_0
    0x891: v891 = SLOAD v87f(0x0)
    0x892: v892(0x8ad) = CONST 
    0x896: v896(0xffffffffffffffffffffffffffffffff) = CONST 
    0x8a8: v8a8 = AND v2f8, v896(0xffffffffffffffffffffffffffffffff)
    0x8a9: v8a9(0x924) = CONST 
    0x8ac: v8ac_0 = CALLPRIVATE v8a9(0x924), v8a8, v891, v892(0x8ad)

    Begin block 0x8ad
    prev=[0x874], succ=[0x9bfd]
    =================================
    0x8ae: v8ae(0x0) = CONST 
    0x8b0: SSTORE v8ae(0x0), v8ac_0
    0x8b3: JUMP v2d5(0x9bfd)

    Begin block 0x9bfd
    prev=[0x8ad], succ=[]
    =================================
    0x9bfe: STOP 

}

function start()() public {
    Begin block 0x2fd
    prev=[], succ=[0x304, 0x308]
    =================================
    0x2fe: v2fe = CALLVALUE 
    0x2ff: v2ff = ISZERO v2fe
    0x300: v300(0x308) = CONST 
    0x303: JUMPI v300(0x308), v2ff

    Begin block 0x304
    prev=[0x2fd], succ=[]
    =================================
    0x304: v304(0x0) = CONST 
    0x307: REVERT v304(0x0), v304(0x0)

    Begin block 0x308
    prev=[0x2fd], succ=[0x8b4]
    =================================
    0x309: v309(0x9c1e) = CONST 
    0x30c: v30c(0x8b4) = CONST 
    0x30f: JUMP v30c(0x8b4)

    Begin block 0x8b4
    prev=[0x308], succ=[0x8cb, 0x8cc]
    =================================
    0x8b5: v8b5(0x6) = CONST 
    0x8b7: v8b7 = SLOAD v8b5(0x6)
    0x8b8: v8b8 = CALLER 
    0x8b9: v8b9(0x1) = CONST 
    0x8bb: v8bb(0xa0) = CONST 
    0x8bd: v8bd(0x2) = CONST 
    0x8bf: v8bf(0x10000000000000000000000000000000000000000) = EXP v8bd(0x2), v8bb(0xa0)
    0x8c0: v8c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bf(0x10000000000000000000000000000000000000000), v8b9(0x1)
    0x8c3: v8c3 = AND v8c0(0xffffffffffffffffffffffffffffffffffffffff), v8b8
    0x8c5: v8c5 = AND v8b7, v8c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c6: v8c6 = EQ v8c5, v8c3
    0x8c7: v8c7(0x8cc) = CONST 
    0x8ca: JUMPI v8c7(0x8cc), v8c6

    Begin block 0x8cb
    prev=[0x8b4], succ=[]
    =================================
    0x8cb: THROW 

    Begin block 0x8cc
    prev=[0x8b4], succ=[0x9c1e]
    =================================
    0x8cd: v8cd(0x6) = CONST 
    0x8d0: v8d0 = SLOAD v8cd(0x6)
    0x8d1: v8d1(0xff0000000000000000000000000000000000000000) = CONST 
    0x8e7: v8e7(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v8d1(0xff0000000000000000000000000000000000000000)
    0x8e8: v8e8 = AND v8e7(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v8d0
    0x8ea: SSTORE v8cd(0x6), v8e8
    0x8eb: JUMP v309(0x9c1e)

    Begin block 0x9c1e
    prev=[0x8cc], succ=[]
    =================================
    0x9c1f: STOP 

}

function allowance(address,address)() public {
    Begin block 0x310
    prev=[], succ=[0x317, 0x31b]
    =================================
    0x311: v311 = CALLVALUE 
    0x312: v312 = ISZERO v311
    0x313: v313(0x31b) = CONST 
    0x316: JUMPI v313(0x31b), v312

    Begin block 0x317
    prev=[0x310], succ=[]
    =================================
    0x317: v317(0x0) = CONST 
    0x31a: REVERT v317(0x0), v317(0x0)

    Begin block 0x31b
    prev=[0x310], succ=[0x8ec]
    =================================
    0x31c: v31c(0x9c3f) = CONST 
    0x31f: v31f(0x1) = CONST 
    0x321: v321(0xa0) = CONST 
    0x323: v323(0x2) = CONST 
    0x325: v325(0x10000000000000000000000000000000000000000) = EXP v323(0x2), v321(0xa0)
    0x326: v326(0xffffffffffffffffffffffffffffffffffffffff) = SUB v325(0x10000000000000000000000000000000000000000), v31f(0x1)
    0x327: v327(0x4) = CONST 
    0x329: v329 = CALLDATALOAD v327(0x4)
    0x32b: v32b = AND v326(0xffffffffffffffffffffffffffffffffffffffff), v329
    0x32d: v32d(0x24) = CONST 
    0x32f: v32f = CALLDATALOAD v32d(0x24)
    0x330: v330 = AND v32f, v326(0xffffffffffffffffffffffffffffffffffffffff)
    0x331: v331(0x8ec) = CONST 
    0x334: JUMP v331(0x8ec)

    Begin block 0x8ec
    prev=[0x31b], succ=[0x9c3f]
    =================================
    0x8ed: v8ed(0x1) = CONST 
    0x8ef: v8ef(0xa0) = CONST 
    0x8f1: v8f1(0x2) = CONST 
    0x8f3: v8f3(0x10000000000000000000000000000000000000000) = EXP v8f1(0x2), v8ef(0xa0)
    0x8f4: v8f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f3(0x10000000000000000000000000000000000000000), v8ed(0x1)
    0x8f7: v8f7 = AND v8f4(0xffffffffffffffffffffffffffffffffffffffff), v32b
    0x8f8: v8f8(0x0) = CONST 
    0x8fc: MSTORE v8f8(0x0), v8f7
    0x8fd: v8fd(0x2) = CONST 
    0x8ff: v8ff(0x20) = CONST 
    0x903: MSTORE v8ff(0x20), v8fd(0x2)
    0x904: v904(0x40) = CONST 
    0x908: v908 = SHA3 v8f8(0x0), v904(0x40)
    0x90c: v90c = AND v8f4(0xffffffffffffffffffffffffffffffffffffffff), v330
    0x90e: MSTORE v8f8(0x0), v90c
    0x912: MSTORE v8ff(0x20), v908
    0x913: v913 = SHA3 v8f8(0x0), v904(0x40)
    0x914: v914 = SLOAD v913
    0x916: JUMP v31c(0x9c3f)

    Begin block 0x9c3f
    prev=[0x8ec], succ=[]
    =================================
    0x9c40: v9c40(0x40) = CONST 
    0x9c42: v9c42 = MLOAD v9c40(0x40)
    0x9c45: MSTORE v9c42, v914
    0x9c46: v9c46(0x20) = CONST 
    0x9c48: v9c48 = ADD v9c46(0x20), v9c42
    0x9c49: v9c49(0x40) = CONST 
    0x9c4b: v9c4b = MLOAD v9c49(0x40)
    0x9c4e: v9c4e = SUB v9c48, v9c4b
    0x9c50: RETURN v9c4b, v9c4e

}

function 0x335(v335arg0) private {
    Begin block 0x335
    prev=[], succ=[0x385, 0x9c70]
    =================================
    0x336: v336(0x4) = CONST 
    0x339: v339 = SLOAD v336(0x4)
    0x33a: v33a(0x1) = CONST 
    0x33d: v33d(0x1) = CONST 
    0x33f: v33f = AND v33d(0x1), v339
    0x340: v340 = ISZERO v33f
    0x341: v341(0x100) = CONST 
    0x344: v344 = MUL v341(0x100), v340
    0x345: v345 = SUB v344, v33a(0x1)
    0x346: v346 = AND v345, v339
    0x347: v347(0x2) = CONST 
    0x34a: v34a = DIV v346, v347(0x2)
    0x34c: v34c(0x1f) = CONST 
    0x34e: v34e = ADD v34c(0x1f), v34a
    0x34f: v34f(0x20) = CONST 
    0x353: v353 = DIV v34e, v34f(0x20)
    0x354: v354 = MUL v353, v34f(0x20)
    0x355: v355(0x20) = CONST 
    0x357: v357 = ADD v355(0x20), v354
    0x358: v358(0x40) = CONST 
    0x35a: v35a = MLOAD v358(0x40)
    0x35d: v35d = ADD v35a, v357
    0x35e: v35e(0x40) = CONST 
    0x360: MSTORE v35e(0x40), v35d
    0x367: MSTORE v35a, v34a
    0x368: v368(0x20) = CONST 
    0x36a: v36a = ADD v368(0x20), v35a
    0x36d: v36d = SLOAD v336(0x4)
    0x36e: v36e(0x1) = CONST 
    0x371: v371(0x1) = CONST 
    0x373: v373 = AND v371(0x1), v36d
    0x374: v374 = ISZERO v373
    0x375: v375(0x100) = CONST 
    0x378: v378 = MUL v375(0x100), v374
    0x379: v379 = SUB v378, v36e(0x1)
    0x37a: v37a = AND v379, v36d
    0x37b: v37b(0x2) = CONST 
    0x37e: v37e = DIV v37a, v37b(0x2)
    0x380: v380 = ISZERO v37e
    0x381: v381(0x9c70) = CONST 
    0x384: JUMPI v381(0x9c70), v380

    Begin block 0x385
    prev=[0x335], succ=[0x38d, 0x3a00x335]
    =================================
    0x386: v386(0x1f) = CONST 
    0x388: v388 = LT v386(0x1f), v37e
    0x389: v389(0x3a0) = CONST 
    0x38c: JUMPI v389(0x3a0), v388

    Begin block 0x38d
    prev=[0x385], succ=[0x9c97]
    =================================
    0x38d: v38d(0x100) = CONST 
    0x392: v392 = SLOAD v336(0x4)
    0x393: v393 = DIV v392, v38d(0x100)
    0x394: v394 = MUL v393, v38d(0x100)
    0x396: MSTORE v36a, v394
    0x398: v398(0x20) = CONST 
    0x39a: v39a = ADD v398(0x20), v36a
    0x39c: v39c(0x9c97) = CONST 
    0x39f: JUMP v39c(0x9c97)

    Begin block 0x9c97
    prev=[0x38d], succ=[]
    =================================
    0x9c9e: RETURNPRIVATE v335arg0, v35a, v335arg0

    Begin block 0x3a00x335
    prev=[0x385], succ=[0x3ae0x335]
    =================================
    0x3a20x335: v3353a2 = ADD v36a, v37e
    0x3a50x335: v3353a5(0x0) = CONST 
    0x3a70x335: MSTORE v3353a5(0x0), v336(0x4)
    0x3a80x335: v3353a8(0x20) = CONST 
    0x3aa0x335: v3353aa(0x0) = CONST 
    0x3ac0x335: v3353ac = SHA3 v3353aa(0x0), v3353a8(0x20)
    0x26d80x335: v33526d8(0x3ae) = CONST 
    0x26f80x335: JUMP v33526d8(0x3ae)

    Begin block 0x3ae0x335
    prev=[0x3ae0x335, 0x3a00x335], succ=[0x3c20x335, 0x3ae0x335]
    =================================
    0x3ae0x335_0x0: v3ae335_0 = PHI v36a, v3353ba
    0x3ae0x335_0x1: v3ae335_1 = PHI v3353b6, v3353ac
    0x3b00x335: v3353b0 = SLOAD v3ae335_1
    0x3b20x335: MSTORE v3ae335_0, v3353b0
    0x3b40x335: v3353b4(0x1) = CONST 
    0x3b60x335: v3353b6 = ADD v3353b4(0x1), v3ae335_1
    0x3b80x335: v3353b8(0x20) = CONST 
    0x3ba0x335: v3353ba = ADD v3353b8(0x20), v3ae335_0
    0x3bd0x335: v3353bd = GT v3353a2, v3353ba
    0x3be0x335: v3353be(0x3ae) = CONST 
    0x3c10x335: JUMPI v3353be(0x3ae), v3353bd

    Begin block 0x3c20x335
    prev=[0x3ae0x335], succ=[0x9d7b0x335]
    =================================
    0x3c40x335: v3353c4 = SUB v3353ba, v3353a2
    0x3c50x335: v3353c5(0x1f) = CONST 
    0x3c70x335: v3353c7 = AND v3353c5(0x1f), v3353c4
    0x3c90x335: v3353c9 = ADD v3353a2, v3353c7
    0x30d80x335: v33530d8(0x9d7b) = CONST 
    0x30f80x335: JUMP v33530d8(0x9d7b)

    Begin block 0x9d7b0x335
    prev=[0x3c20x335], succ=[]
    =================================
    0x9d820x335: RETURNPRIVATE v335arg0, v35a, v335arg0

    Begin block 0x9c70
    prev=[0x335], succ=[]
    =================================
    0x9c77: RETURNPRIVATE v335arg0, v35a, v335arg0

}

function 0x411(v411arg0, v411arg1, v411arg2) private {
    Begin block 0x411
    prev=[], succ=[0x427, 0x428]
    =================================
    0x412: v412(0x6) = CONST 
    0x414: v414 = SLOAD v412(0x6)
    0x415: v415(0x0) = CONST 
    0x418: v418(0xa0) = CONST 
    0x41a: v41a(0x2) = CONST 
    0x41c: v41c(0x10000000000000000000000000000000000000000) = EXP v41a(0x2), v418(0xa0)
    0x41e: v41e = DIV v414, v41c(0x10000000000000000000000000000000000000000)
    0x41f: v41f(0xff) = CONST 
    0x421: v421 = AND v41f(0xff), v41e
    0x422: v422 = ISZERO v421
    0x423: v423(0x428) = CONST 
    0x426: JUMPI v423(0x428), v422

    Begin block 0x427
    prev=[0x411], succ=[]
    =================================
    0x427: THROW 

    Begin block 0x428
    prev=[0x411], succ=[0x9d56]
    =================================
    0x429: v429(0x1) = CONST 
    0x42b: v42b(0xa0) = CONST 
    0x42d: v42d(0x2) = CONST 
    0x42f: v42f(0x10000000000000000000000000000000000000000) = EXP v42d(0x2), v42b(0xa0)
    0x430: v430(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42f(0x10000000000000000000000000000000000000000), v429(0x1)
    0x431: v431 = CALLER 
    0x433: v433 = AND v430(0xffffffffffffffffffffffffffffffffffffffff), v431
    0x434: v434(0x0) = CONST 
    0x438: MSTORE v434(0x0), v433
    0x439: v439(0x2) = CONST 
    0x43b: v43b(0x20) = CONST 
    0x43f: MSTORE v43b(0x20), v439(0x2)
    0x440: v440(0x40) = CONST 
    0x444: v444 = SHA3 v434(0x0), v440(0x40)
    0x447: v447 = AND v411arg1, v430(0xffffffffffffffffffffffffffffffffffffffff)
    0x44a: MSTORE v434(0x0), v447
    0x44e: MSTORE v43b(0x20), v444
    0x452: v452 = SHA3 v434(0x0), v440(0x40)
    0x455: SSTORE v452, v411arg0
    0x456: v456(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x47a: v47a = MLOAD v440(0x40)
    0x47d: MSTORE v47a, v411arg0
    0x47e: v47e(0x20) = CONST 
    0x480: v480 = ADD v47e(0x20), v47a
    0x481: v481(0x40) = CONST 
    0x483: v483 = MLOAD v481(0x40)
    0x486: v486 = SUB v480, v483
    0x488: LOG3 v483, v486, v456(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v433, v447
    0x48a: v48a(0x1) = CONST 
    0x3ad8: v3ad8(0x9d56) = CONST 
    0x3af8: JUMP v3ad8(0x9d56)

    Begin block 0x9d56
    prev=[0x428], succ=[]
    =================================
    0x9d5b: RETURNPRIVATE v411arg2, v48a(0x1)

}

function 0x6bb(v6bbarg0) private {
    Begin block 0x6bb
    prev=[], succ=[0x70b, 0x9cbe]
    =================================
    0x6bc: v6bc(0x3) = CONST 
    0x6bf: v6bf = SLOAD v6bc(0x3)
    0x6c0: v6c0(0x1) = CONST 
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5 = AND v6c3(0x1), v6bf
    0x6c6: v6c6 = ISZERO v6c5
    0x6c7: v6c7(0x100) = CONST 
    0x6ca: v6ca = MUL v6c7(0x100), v6c6
    0x6cb: v6cb = SUB v6ca, v6c0(0x1)
    0x6cc: v6cc = AND v6cb, v6bf
    0x6cd: v6cd(0x2) = CONST 
    0x6d0: v6d0 = DIV v6cc, v6cd(0x2)
    0x6d2: v6d2(0x1f) = CONST 
    0x6d4: v6d4 = ADD v6d2(0x1f), v6d0
    0x6d5: v6d5(0x20) = CONST 
    0x6d9: v6d9 = DIV v6d4, v6d5(0x20)
    0x6da: v6da = MUL v6d9, v6d5(0x20)
    0x6db: v6db(0x20) = CONST 
    0x6dd: v6dd = ADD v6db(0x20), v6da
    0x6de: v6de(0x40) = CONST 
    0x6e0: v6e0 = MLOAD v6de(0x40)
    0x6e3: v6e3 = ADD v6e0, v6dd
    0x6e4: v6e4(0x40) = CONST 
    0x6e6: MSTORE v6e4(0x40), v6e3
    0x6ed: MSTORE v6e0, v6d0
    0x6ee: v6ee(0x20) = CONST 
    0x6f0: v6f0 = ADD v6ee(0x20), v6e0
    0x6f3: v6f3 = SLOAD v6bc(0x3)
    0x6f4: v6f4(0x1) = CONST 
    0x6f7: v6f7(0x1) = CONST 
    0x6f9: v6f9 = AND v6f7(0x1), v6f3
    0x6fa: v6fa = ISZERO v6f9
    0x6fb: v6fb(0x100) = CONST 
    0x6fe: v6fe = MUL v6fb(0x100), v6fa
    0x6ff: v6ff = SUB v6fe, v6f4(0x1)
    0x700: v700 = AND v6ff, v6f3
    0x701: v701(0x2) = CONST 
    0x704: v704 = DIV v700, v701(0x2)
    0x706: v706 = ISZERO v704
    0x707: v707(0x9cbe) = CONST 
    0x70a: JUMPI v707(0x9cbe), v706

    Begin block 0x70b
    prev=[0x6bb], succ=[0x713, 0x3a00x6bb]
    =================================
    0x70c: v70c(0x1f) = CONST 
    0x70e: v70e = LT v70c(0x1f), v704
    0x70f: v70f(0x3a0) = CONST 
    0x712: JUMPI v70f(0x3a0), v70e

    Begin block 0x713
    prev=[0x70b], succ=[0x9ce5]
    =================================
    0x713: v713(0x100) = CONST 
    0x718: v718 = SLOAD v6bc(0x3)
    0x719: v719 = DIV v718, v713(0x100)
    0x71a: v71a = MUL v719, v713(0x100)
    0x71c: MSTORE v6f0, v71a
    0x71e: v71e(0x20) = CONST 
    0x720: v720 = ADD v71e(0x20), v6f0
    0x722: v722(0x9ce5) = CONST 
    0x725: JUMP v722(0x9ce5)

    Begin block 0x9ce5
    prev=[0x713], succ=[]
    =================================
    0x9cec: RETURNPRIVATE v6bbarg0, v6e0, v6bbarg0

    Begin block 0x3a00x6bb
    prev=[0x70b], succ=[0x3ae0x6bb]
    =================================
    0x3a20x6bb: v6bb3a2 = ADD v6f0, v704
    0x3a50x6bb: v6bb3a5(0x0) = CONST 
    0x3a70x6bb: MSTORE v6bb3a5(0x0), v6bc(0x3)
    0x3a80x6bb: v6bb3a8(0x20) = CONST 
    0x3aa0x6bb: v6bb3aa(0x0) = CONST 
    0x3ac0x6bb: v6bb3ac = SHA3 v6bb3aa(0x0), v6bb3a8(0x20)
    0x26d80x6bb: v6bb26d8(0x3ae) = CONST 
    0x26f80x6bb: JUMP v6bb26d8(0x3ae)

    Begin block 0x3ae0x6bb
    prev=[0x3a00x6bb, 0x3ae0x6bb], succ=[0x3ae0x6bb, 0x3c20x6bb]
    =================================
    0x3ae0x6bb_0x0: v3ae6bb_0 = PHI v6f0, v6bb3ba
    0x3ae0x6bb_0x1: v3ae6bb_1 = PHI v6bb3b6, v6bb3ac
    0x3b00x6bb: v6bb3b0 = SLOAD v3ae6bb_1
    0x3b20x6bb: MSTORE v3ae6bb_0, v6bb3b0
    0x3b40x6bb: v6bb3b4(0x1) = CONST 
    0x3b60x6bb: v6bb3b6 = ADD v6bb3b4(0x1), v3ae6bb_1
    0x3b80x6bb: v6bb3b8(0x20) = CONST 
    0x3ba0x6bb: v6bb3ba = ADD v6bb3b8(0x20), v3ae6bb_0
    0x3bd0x6bb: v6bb3bd = GT v6bb3a2, v6bb3ba
    0x3be0x6bb: v6bb3be(0x3ae) = CONST 
    0x3c10x6bb: JUMPI v6bb3be(0x3ae), v6bb3bd

    Begin block 0x3c20x6bb
    prev=[0x3ae0x6bb], succ=[0x9d7b0x6bb]
    =================================
    0x3c40x6bb: v6bb3c4 = SUB v6bb3ba, v6bb3a2
    0x3c50x6bb: v6bb3c5(0x1f) = CONST 
    0x3c70x6bb: v6bb3c7 = AND v6bb3c5(0x1f), v6bb3c4
    0x3c90x6bb: v6bb3c9 = ADD v6bb3a2, v6bb3c7
    0x30d80x6bb: v6bb30d8(0x9d7b) = CONST 
    0x30f80x6bb: JUMP v6bb30d8(0x9d7b)

    Begin block 0x9d7b0x6bb
    prev=[0x3c20x6bb], succ=[]
    =================================
    0x9d820x6bb: RETURNPRIVATE v6bbarg0, v6e0, v6bbarg0

    Begin block 0x9cbe
    prev=[0x6bb], succ=[]
    =================================
    0x9cc5: RETURNPRIVATE v6bbarg0, v6e0, v6bbarg0

}

function 0x917(v917arg0, v917arg1, v917arg2) private {
    Begin block 0x917
    prev=[], succ=[0x923, 0x9d0c]
    =================================
    0x91a: v91a = SUB v917arg1, v917arg0
    0x91d: v91d = GT v91a, v917arg1
    0x91e: v91e = ISZERO v91d
    0x91f: v91f(0x9d0c) = CONST 
    0x922: JUMPI v91f(0x9d0c), v91e

    Begin block 0x923
    prev=[0x917], succ=[]
    =================================
    0x923: THROW 

    Begin block 0x9d0c
    prev=[0x917], succ=[]
    =================================
    0x9d11: RETURNPRIVATE v917arg2, v91a

}

function 0x924(v924arg0, v924arg1, v924arg2) private {
    Begin block 0x924
    prev=[], succ=[0x930, 0x9d31]
    =================================
    0x927: v927 = ADD v924arg1, v924arg0
    0x92a: v92a = LT v927, v924arg1
    0x92b: v92b = ISZERO v92a
    0x92c: v92c(0x9d31) = CONST 
    0x92f: JUMPI v92c(0x9d31), v92b

    Begin block 0x930
    prev=[0x924], succ=[]
    =================================
    0x930: THROW 

    Begin block 0x9d31
    prev=[0x924], succ=[]
    =================================
    0x9d36: RETURNPRIVATE v924arg2, v927

}

function fallback()() public {
    Begin block 0xda
    prev=[], succ=[]
    =================================
    0xdb: vdb(0x0) = CONST 
    0xde: REVERT vdb(0x0), vdb(0x0)

}

function name()() public {
    Begin block 0xdf
    prev=[], succ=[0xe6, 0xea]
    =================================
    0xe0: ve0 = CALLVALUE 
    0xe1: ve1 = ISZERO ve0
    0xe2: ve2(0xea) = CONST 
    0xe5: JUMPI ve2(0xea), ve1

    Begin block 0xe6
    prev=[0xdf], succ=[]
    =================================
    0xe6: ve6(0x0) = CONST 
    0xe9: REVERT ve6(0x0), ve6(0x0)

    Begin block 0xea
    prev=[0xdf], succ=[0x7610]
    =================================
    0xeb: veb(0x7610) = CONST 
    0xee: vee(0x335) = CONST 
    0xf1: vf1_0, vf1_1 = CALLPRIVATE vee(0x335), veb(0x7610)

    Begin block 0x7610
    prev=[0xea], succ=[0x1160xdf]
    =================================
    0x7611: v7611(0x40) = CONST 
    0x7613: v7613 = MLOAD v7611(0x40)
    0x7614: v7614(0x20) = CONST 
    0x7618: MSTORE v7613, v7614(0x20)
    0x761c: v761c = ADD v7613, v7614(0x20)
    0x7620: v7620 = MLOAD vf1_0
    0x7622: MSTORE v761c, v7620
    0x7623: v7623(0x20) = CONST 
    0x7625: v7625 = ADD v7623(0x20), v761c
    0x7629: v7629 = MLOAD vf1_0
    0x762b: v762b(0x20) = CONST 
    0x762d: v762d = ADD v762b(0x20), vf1_0
    0x7632: v7632(0x0) = CONST 
    0x87f6: v87f6(0x116) = CONST 
    0x8816: JUMP v87f6(0x116)

    Begin block 0x1160xdf
    prev=[0x7610, 0x11f0xdf], succ=[0x11f0xdf, 0x12e0xdf]
    =================================
    0x1160xdf_0x0: v116df_0 = PHI v7632(0x0), vdf129
    0x1190xdf: vdf119 = LT v116df_0, v7629
    0x11a0xdf: vdf11a = ISZERO vdf119
    0x11b0xdf: vdf11b(0x12e) = CONST 
    0x11e0xdf: JUMPI vdf11b(0x12e), vdf11a

    Begin block 0x11f0xdf
    prev=[0x1160xdf], succ=[0x1160xdf]
    =================================
    0x11f0xdf_0x0: v11fdf_0 = PHI v7632(0x0), vdf129
    0x1210xdf: vdf121 = ADD v762d, v11fdf_0
    0x1220xdf: vdf122 = MLOAD vdf121
    0x1250xdf: vdf125 = ADD v11fdf_0, v7625
    0x1260xdf: MSTORE vdf125, vdf122
    0x1270xdf: vdf127(0x20) = CONST 
    0x1290xdf: vdf129 = ADD vdf127(0x20), v11fdf_0
    0x12a0xdf: vdf12a(0x116) = CONST 
    0x12d0xdf: JUMP vdf12a(0x116)

    Begin block 0x12e0xdf
    prev=[0x1160xdf], succ=[0x1420xdf, 0x15b0xdf]
    =================================
    0x1370xdf: vdf137 = ADD v7629, v7625
    0x1390xdf: vdf139(0x1f) = CONST 
    0x13b0xdf: vdf13b = AND vdf139(0x1f), v7629
    0x13d0xdf: vdf13d = ISZERO vdf13b
    0x13e0xdf: vdf13e(0x15b) = CONST 
    0x1410xdf: JUMPI vdf13e(0x15b), vdf13d

    Begin block 0x1420xdf
    prev=[0x12e0xdf], succ=[0x15b0xdf]
    =================================
    0x1440xdf: vdf144 = SUB vdf137, vdf13b
    0x1460xdf: vdf146 = MLOAD vdf144
    0x1470xdf: vdf147(0x1) = CONST 
    0x14a0xdf: vdf14a(0x20) = CONST 
    0x14c0xdf: vdf14c = SUB vdf14a(0x20), vdf13b
    0x14d0xdf: vdf14d(0x100) = CONST 
    0x1500xdf: vdf150 = EXP vdf14d(0x100), vdf14c
    0x1510xdf: vdf151 = SUB vdf150, vdf147(0x1)
    0x1520xdf: vdf152 = NOT vdf151
    0x1530xdf: vdf153 = AND vdf152, vdf146
    0x1550xdf: MSTORE vdf144, vdf153
    0x1560xdf: vdf156(0x20) = CONST 
    0x1580xdf: vdf158 = ADD vdf156(0x20), vdf144
    0x1cd80xdf: vdf1cd8(0x15b) = CONST 
    0x1cf80xdf: JUMP vdf1cd8(0x15b)

    Begin block 0x15b0xdf
    prev=[0x12e0xdf, 0x1420xdf], succ=[]
    =================================
    0x15b0xdf_0x1: v15bdf_1 = PHI vdf137, vdf158
    0x1610xdf: vdf161(0x40) = CONST 
    0x1630xdf: vdf163 = MLOAD vdf161(0x40)
    0x1660xdf: vdf166 = SUB v15bdf_1, vdf163
    0x1680xdf: RETURN vdf163, vdf166

}

