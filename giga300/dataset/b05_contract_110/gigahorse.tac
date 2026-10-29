// ---- Gigahorse recovered facts ----
// Contract: b05_contract_110
// Public functions (24):
//   airAmount()  [0x7cc6051]
//   airBegintime()  [0xe67ad254]
//   airCountOf(address)  [0xa3fe1ade]
//   airEndtime()  [0xb0f85a10]
//   airLimitCount()  [0xe779a8cf]
//   airSender()  [0x7d720296]
//   airdrop()  [0x3884d635]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   ico()  [0x5d452201]
//   icoBegintime()  [0xe6136d84]
//   icoEndtime()  [0xd211fe86]
//   icoHolder()  [0xa2ebb20b]
//   icoRatio()  [0xb3b8c620]
//   icoSender()  [0xde28fc1d]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw()  [0x3ccfd60b]
// Storage (17 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0x9, bytes 20-23, width 4 bytes   [stor0x9_20_23]
//   slot 0xa, type: mapping (uint256 => uint32)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-19, width 20 bytes (address-sized)   [stor0xe_0_19]
//   slot 0xf, bytes 0-19, width 20 bytes (address-sized)   [stor0xf_0_19]
// Access-guarded functions (1):
//   transferFrom(address,address,uint256) guarded by 0x5
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2b580]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1c580: v1c580(0x2b580) = CONST 
    0x1c5a0: JUMPI v1c580(0x2b580), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2c980]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x1cf80: v1cf80(0x2c980) = CONST 
    0x1cfa0: JUMPI v1cf80(0x2c980), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2d380]
    =================================
    0x41: v41(0x7cc6051) = CONST 
    0x46: v46 = EQ v41(0x7cc6051), v34
    0x1d980: v1d980(0x2d380) = CONST 
    0x1d9a0: JUMPI v1d980(0x2d380), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2dd80]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x1e380: v1e380(0x2dd80) = CONST 
    0x1e3a0: JUMPI v1e380(0x2dd80), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2e780]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x1ed80: v1ed80(0x2e780) = CONST 
    0x1eda0: JUMPI v1ed80(0x2e780), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2f180]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x1f780: v1f780(0x2f180) = CONST 
    0x1f7a0: JUMPI v1f780(0x2f180), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2fb80]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x20180: v20180(0x2fb80) = CONST 
    0x201a0: JUMPI v20180(0x2fb80), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x30580]
    =================================
    0x78: v78(0x3884d635) = CONST 
    0x7d: v7d = EQ v78(0x3884d635), v34
    0x20b80: v20b80(0x30580) = CONST 
    0x20ba0: JUMPI v20b80(0x30580), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x30f80]
    =================================
    0x83: v83(0x3ccfd60b) = CONST 
    0x88: v88 = EQ v83(0x3ccfd60b), v34
    0x21580: v21580(0x30f80) = CONST 
    0x215a0: JUMPI v21580(0x30f80), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2bf80]
    =================================
    0x8e: v8e(0x5d452201) = CONST 
    0x93: v93 = EQ v8e(0x5d452201), v34
    0x21f80: v21f80(0x2bf80) = CONST 
    0x21fa0: JUMPI v21f80(0x2bf80), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x31980]
    =================================
    0x99: v99(0x70a08231) = CONST 
    0x9e: v9e = EQ v99(0x70a08231), v34
    0x22980: v22980(0x31980) = CONST 
    0x229a0: JUMPI v22980(0x31980), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x32380]
    =================================
    0xa4: va4(0x7d720296) = CONST 
    0xa9: va9 = EQ va4(0x7d720296), v34
    0x23380: v23380(0x32380) = CONST 
    0x233a0: JUMPI v23380(0x32380), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x32d80]
    =================================
    0xaf: vaf(0x95d89b41) = CONST 
    0xb4: vb4 = EQ vaf(0x95d89b41), v34
    0x23d80: v23d80(0x32d80) = CONST 
    0x23da0: JUMPI v23d80(0x32d80), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x33780]
    =================================
    0xba: vba(0xa2ebb20b) = CONST 
    0xbf: vbf = EQ vba(0xa2ebb20b), v34
    0x24780: v24780(0x33780) = CONST 
    0x247a0: JUMPI v24780(0x33780), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x34180]
    =================================
    0xc5: vc5(0xa3fe1ade) = CONST 
    0xca: vca = EQ vc5(0xa3fe1ade), v34
    0x25180: v25180(0x34180) = CONST 
    0x251a0: JUMPI v25180(0x34180), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x34b80]
    =================================
    0xd0: vd0(0xa9059cbb) = CONST 
    0xd5: vd5 = EQ vd0(0xa9059cbb), v34
    0x25b80: v25b80(0x34b80) = CONST 
    0x25ba0: JUMPI v25b80(0x34b80), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x35580]
    =================================
    0xdb: vdb(0xb0f85a10) = CONST 
    0xe0: ve0 = EQ vdb(0xb0f85a10), v34
    0x26580: v26580(0x35580) = CONST 
    0x265a0: JUMPI v26580(0x35580), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x35f80]
    =================================
    0xe6: ve6(0xb3b8c620) = CONST 
    0xeb: veb = EQ ve6(0xb3b8c620), v34
    0x26f80: v26f80(0x35f80) = CONST 
    0x26fa0: JUMPI v26f80(0x35f80), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x36980]
    =================================
    0xf1: vf1(0xd211fe86) = CONST 
    0xf6: vf6 = EQ vf1(0xd211fe86), v34
    0x27980: v27980(0x36980) = CONST 
    0x279a0: JUMPI v27980(0x36980), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x37380]
    =================================
    0xfc: vfc(0xdd62ed3e) = CONST 
    0x101: v101 = EQ vfc(0xdd62ed3e), v34
    0x28380: v28380(0x37380) = CONST 
    0x283a0: JUMPI v28380(0x37380), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x37d80]
    =================================
    0x107: v107(0xde28fc1d) = CONST 
    0x10c: v10c = EQ v107(0xde28fc1d), v34
    0x28d80: v28d80(0x37d80) = CONST 
    0x28da0: JUMPI v28d80(0x37d80), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x38780]
    =================================
    0x112: v112(0xe6136d84) = CONST 
    0x117: v117 = EQ v112(0xe6136d84), v34
    0x29780: v29780(0x38780) = CONST 
    0x297a0: JUMPI v29780(0x38780), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x39180]
    =================================
    0x11d: v11d(0xe67ad254) = CONST 
    0x122: v122 = EQ v11d(0xe67ad254), v34
    0x2a180: v2a180(0x39180) = CONST 
    0x2a1a0: JUMPI v2a180(0x39180), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x2b580, 0x39b80]
    =================================
    0x128: v128(0xe779a8cf) = CONST 
    0x12d: v12d = EQ v128(0xe779a8cf), v34
    0x2ab80: v2ab80(0x39b80) = CONST 
    0x2aba0: JUMPI v2ab80(0x39b80), v12d

    Begin block 0x2b580
    prev=[0x0, 0x127], succ=[]
    =================================
    0x2b5a0: v2b5a0(0x132) = CONST 
    0x2b5c0: CALLPRIVATE v2b5a0(0x132)

    Begin block 0x39b80
    prev=[0x127], succ=[]
    =================================
    0x39ba0: v39ba0(0x43f) = CONST 
    0x39bc0: CALLPRIVATE v39ba0(0x43f)

    Begin block 0x39180
    prev=[0x11c], succ=[]
    =================================
    0x391a0: v391a0(0x42a) = CONST 
    0x391c0: CALLPRIVATE v391a0(0x42a)

    Begin block 0x38780
    prev=[0x111], succ=[]
    =================================
    0x387a0: v387a0(0x415) = CONST 
    0x387c0: CALLPRIVATE v387a0(0x415)

    Begin block 0x37d80
    prev=[0x106], succ=[]
    =================================
    0x37da0: v37da0(0x400) = CONST 
    0x37dc0: CALLPRIVATE v37da0(0x400)

    Begin block 0x37380
    prev=[0xfb], succ=[]
    =================================
    0x373a0: v373a0(0x3d9) = CONST 
    0x373c0: CALLPRIVATE v373a0(0x3d9)

    Begin block 0x36980
    prev=[0xf0], succ=[]
    =================================
    0x369a0: v369a0(0x3c4) = CONST 
    0x369c0: CALLPRIVATE v369a0(0x3c4)

    Begin block 0x35f80
    prev=[0xe5], succ=[]
    =================================
    0x35fa0: v35fa0(0x3af) = CONST 
    0x35fc0: CALLPRIVATE v35fa0(0x3af)

    Begin block 0x35580
    prev=[0xda], succ=[]
    =================================
    0x355a0: v355a0(0x39a) = CONST 
    0x355c0: CALLPRIVATE v355a0(0x39a)

    Begin block 0x34b80
    prev=[0xcf], succ=[]
    =================================
    0x34ba0: v34ba0(0x376) = CONST 
    0x34bc0: CALLPRIVATE v34ba0(0x376)

    Begin block 0x34180
    prev=[0xc4], succ=[]
    =================================
    0x341a0: v341a0(0x33c) = CONST 
    0x341c0: CALLPRIVATE v341a0(0x33c)

    Begin block 0x33780
    prev=[0xb9], succ=[]
    =================================
    0x337a0: v337a0(0x327) = CONST 
    0x337c0: CALLPRIVATE v337a0(0x327)

    Begin block 0x32d80
    prev=[0xae], succ=[]
    =================================
    0x32da0: v32da0(0x312) = CONST 
    0x32dc0: CALLPRIVATE v32da0(0x312)

    Begin block 0x32380
    prev=[0xa3], succ=[]
    =================================
    0x323a0: v323a0(0x2e1) = CONST 
    0x323c0: CALLPRIVATE v323a0(0x2e1)

    Begin block 0x31980
    prev=[0x98], succ=[]
    =================================
    0x319a0: v319a0(0x2c0) = CONST 
    0x319c0: CALLPRIVATE v319a0(0x2c0)

    Begin block 0x2bf80
    prev=[0x8d], succ=[]
    =================================
    0x2bfa0: v2bfa0(0x146) = CONST 
    0x2bfc0: CALLPRIVATE v2bfa0(0x146)

    Begin block 0x30f80
    prev=[0x82], succ=[]
    =================================
    0x30fa0: v30fa0(0x2ab) = CONST 
    0x30fc0: CALLPRIVATE v30fa0(0x2ab)

    Begin block 0x30580
    prev=[0x77], succ=[]
    =================================
    0x305a0: v305a0(0x2a3) = CONST 
    0x305c0: CALLPRIVATE v305a0(0x2a3)

    Begin block 0x2fb80
    prev=[0x6c], succ=[]
    =================================
    0x2fba0: v2fba0(0x278) = CONST 
    0x2fbc0: CALLPRIVATE v2fba0(0x278)

    Begin block 0x2f180
    prev=[0x61], succ=[]
    =================================
    0x2f1a0: v2f1a0(0x24e) = CONST 
    0x2f1c0: CALLPRIVATE v2f1a0(0x24e)

    Begin block 0x2e780
    prev=[0x56], succ=[]
    =================================
    0x2e7a0: v2e7a0(0x239) = CONST 
    0x2e7c0: CALLPRIVATE v2e7a0(0x239)

    Begin block 0x2dd80
    prev=[0x4b], succ=[]
    =================================
    0x2dda0: v2dda0(0x201) = CONST 
    0x2ddc0: CALLPRIVATE v2dda0(0x201)

    Begin block 0x2d380
    prev=[0x40], succ=[]
    =================================
    0x2d3a0: v2d3a0(0x1da) = CONST 
    0x2d3c0: CALLPRIVATE v2d3a0(0x1da)

    Begin block 0x2c980
    prev=[0xd], succ=[]
    =================================
    0x2c9a0: v2c9a0(0x150) = CONST 
    0x2c9c0: CALLPRIVATE v2c9a0(0x150)

}

function fallback()() public {
    Begin block 0x132
    prev=[], succ=[0x13a]
    =================================
    0x133: v133 = CALLVALUE 
    0x134: v134 = ISZERO v133
    0x135: v135 = ISZERO v134
    0x136: v136(0x146) = CONST 
    0x139: JUMPI v136(0x146), v135

    Begin block 0x13a
    prev=[0x132], succ=[0x141]
    =================================
    0x13a: v13a(0x141) = CONST 
    0x13d: v13d(0x454) = CONST 
    0x140: CALLPRIVATE v13d(0x454), v13a(0x141)

    Begin block 0x141
    prev=[0x13a], succ=[0xb660]
    =================================
    0x142: v142(0xb660) = CONST 
    0x145: JUMP v142(0xb660)

    Begin block 0xb660
    prev=[0x141], succ=[]
    =================================
    0xb661: STOP 

}

function ico()() public {
    Begin block 0x146
    prev=[], succ=[0x56f]
    =================================
    0x147: v147(0xb681) = CONST 
    0x14a: v14a(0x56f) = CONST 
    0x14d: JUMP v14a(0x56f)

    Begin block 0x56f
    prev=[0x146], succ=[0x57e, 0x585]
    =================================
    0x570: v570(0x0) = CONST 
    0x572: v572(0xc) = CONST 
    0x574: v574 = SLOAD v572(0xc)
    0x575: v575 = TIMESTAMP 
    0x576: v576 = LT v575, v574
    0x577: v577 = ISZERO v576
    0x579: v579 = ISZERO v577
    0x57a: v57a(0x585) = CONST 
    0x57d: JUMPI v57a(0x585), v579

    Begin block 0x57e
    prev=[0x56f], succ=[0x585]
    =================================
    0x57f: v57f(0xd) = CONST 
    0x581: v581 = SLOAD v57f(0xd)
    0x582: v582 = TIMESTAMP 
    0x583: v583 = GT v582, v581
    0x584: v584 = ISZERO v583
    0x3d00: v3d00(0x585) = CONST 
    0x3d20: JUMP v3d00(0x585)

    Begin block 0x585
    prev=[0x56f, 0x57e], succ=[0x58c, 0x590]
    =================================
    0x585_0x0: v585_0 = PHI v577, v584
    0x586: v586 = ISZERO v585_0
    0x587: v587 = ISZERO v586
    0x588: v588(0x590) = CONST 
    0x58b: JUMPI v588(0x590), v587

    Begin block 0x58c
    prev=[0x585], succ=[]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: REVERT v58c(0x0), v58c(0x0)

    Begin block 0x590
    prev=[0x585], succ=[0x5b6, 0x5d4]
    =================================
    0x591: v591(0x2) = CONST 
    0x593: v593 = SLOAD v591(0x2)
    0x594: v594(0xb) = CONST 
    0x596: v596 = SLOAD v594(0xb)
    0x597: v597(0xde0b6b3a7640000) = CONST 
    0x5a1: v5a1(0xff) = CONST 
    0x5a3: v5a3 = AND v5a1(0xff), v593
    0x5a4: v5a4(0xa) = CONST 
    0x5a6: v5a6 = EXP v5a4(0xa), v5a3
    0x5a7: v5a7 = CALLVALUE 
    0x5aa: v5aa = MUL v596, v5a7
    0x5ab: v5ab = MUL v5aa, v5a6
    0x5ac: v5ac = DIV v5ab, v597(0xde0b6b3a7640000)
    0x5b0: v5b0 = ISZERO v5ac
    0x5b2: v5b2(0x5d4) = CONST 
    0x5b5: JUMPI v5b2(0x5d4), v5b0

    Begin block 0x5b6
    prev=[0x590], succ=[0x5d4]
    =================================
    0x5b7: v5b7(0xe) = CONST 
    0x5b9: v5b9 = SLOAD v5b7(0xe)
    0x5ba: v5ba(0x1) = CONST 
    0x5bc: v5bc(0xa0) = CONST 
    0x5be: v5be(0x2) = CONST 
    0x5c0: v5c0(0x10000000000000000000000000000000000000000) = EXP v5be(0x2), v5bc(0xa0)
    0x5c1: v5c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c0(0x10000000000000000000000000000000000000000), v5ba(0x1)
    0x5c2: v5c2 = AND v5c1(0xffffffffffffffffffffffffffffffffffffffff), v5b9
    0x5c3: v5c3(0x0) = CONST 
    0x5c7: MSTORE v5c3(0x0), v5c2
    0x5c8: v5c8(0x4) = CONST 
    0x5ca: v5ca(0x20) = CONST 
    0x5cc: MSTORE v5ca(0x20), v5c8(0x4)
    0x5cd: v5cd(0x40) = CONST 
    0x5d0: v5d0 = SHA3 v5c3(0x0), v5cd(0x40)
    0x5d1: v5d1 = SLOAD v5d0
    0x5d3: v5d3 = GT v5ac, v5d1
    0x4700: v4700(0x5d4) = CONST 
    0x4720: JUMP v4700(0x5d4)

    Begin block 0x5d4
    prev=[0x590, 0x5b6], succ=[0x5da, 0x5de]
    =================================
    0x5d4_0x0: v5d4_0 = PHI v5b0, v5d3
    0x5d5: v5d5 = ISZERO v5d4_0
    0x5d6: v5d6(0x5de) = CONST 
    0x5d9: JUMPI v5d6(0x5de), v5d5

    Begin block 0x5da
    prev=[0x5d4], succ=[]
    =================================
    0x5da: v5da(0x0) = CONST 
    0x5dd: REVERT v5da(0x0), v5da(0x0)

    Begin block 0x5de
    prev=[0x5d4], succ=[0x5f5]
    =================================
    0x5df: v5df(0xe) = CONST 
    0x5e1: v5e1 = SLOAD v5df(0xe)
    0x5e2: v5e2(0x5f5) = CONST 
    0x5e6: v5e6(0x1) = CONST 
    0x5e8: v5e8(0xa0) = CONST 
    0x5ea: v5ea(0x2) = CONST 
    0x5ec: v5ec(0x10000000000000000000000000000000000000000) = EXP v5ea(0x2), v5e8(0xa0)
    0x5ed: v5ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ec(0x10000000000000000000000000000000000000000), v5e6(0x1)
    0x5ee: v5ee = AND v5ed(0xffffffffffffffffffffffffffffffffffffffff), v5e1
    0x5ef: v5ef = CALLER 
    0x5f1: v5f1(0x951) = CONST 
    0x5f4: CALLPRIVATE v5f1(0x951), v5ac, v5ef, v5ee, v5e2(0x5f5)

    Begin block 0x5f5
    prev=[0x5de], succ=[0xb681]
    =================================
    0x5f6: v5f6(0x40) = CONST 
    0x5f9: v5f9 = MLOAD v5f6(0x40)
    0x5fc: MSTORE v5f9, v5ac
    0x5fe: v5fe = MLOAD v5f6(0x40)
    0x5ff: v5ff = CALLVALUE 
    0x601: v601 = CALLER 
    0x603: v603(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0) = CONST 
    0x627: v627 = SUB v5f9, v5fe
    0x628: v628(0x20) = CONST 
    0x62a: v62a = ADD v628(0x20), v627
    0x62c: LOG3 v5fe, v62a, v603(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0), v601, v5ff
    0x62e: JUMP v147(0xb681)

    Begin block 0xb681
    prev=[0x5f5], succ=[]
    =================================
    0xb682: STOP 

}

function name()() public {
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
    prev=[0x150], succ=[0xb6a2]
    =================================
    0x15e: v15e(0xb6a2) = CONST 
    0x161: v161(0x62f) = CONST 
    0x164: v164_0, v164_1 = CALLPRIVATE v161(0x62f), v15e(0xb6a2)

    Begin block 0xb6a2
    prev=[0x15c], succ=[0x1870x150]
    =================================
    0xb6a3: vb6a3(0x40) = CONST 
    0xb6a6: vb6a6 = MLOAD vb6a3(0x40)
    0xb6a7: vb6a7(0x20) = CONST 
    0xb6ab: MSTORE vb6a6, vb6a7(0x20)
    0xb6ad: vb6ad = MLOAD v164_0
    0xb6b0: vb6b0 = ADD vb6a6, vb6a7(0x20)
    0xb6b1: MSTORE vb6b0, vb6ad
    0xb6b3: vb6b3 = MLOAD v164_0
    0xb6ba: vb6ba = ADD vb6a6, vb6a3(0x40)
    0xb6bd: vb6bd = ADD v164_0, vb6a7(0x20)
    0xb6c2: vb6c2(0x0) = CONST 
    0xca3d: vca3d(0x187) = CONST 
    0xca5d: JUMP vca3d(0x187)

    Begin block 0x1870x150
    prev=[0xb6a2, 0x1900x150], succ=[0x1900x150, 0x19f0x150]
    =================================
    0x1870x150_0x0: v187150_0 = PHI vb6c2(0x0), v15019a
    0x18a0x150: v15018a = LT v187150_0, vb6b3
    0x18b0x150: v15018b = ISZERO v15018a
    0x18c0x150: v15018c(0x19f) = CONST 
    0x18f0x150: JUMPI v15018c(0x19f), v15018b

    Begin block 0x1900x150
    prev=[0x1870x150], succ=[0x1870x150]
    =================================
    0x1900x150_0x0: v190150_0 = PHI vb6c2(0x0), v15019a
    0x1920x150: v150192 = ADD v190150_0, vb6bd
    0x1930x150: v150193 = MLOAD v150192
    0x1960x150: v150196 = ADD v190150_0, vb6ba
    0x1970x150: MSTORE v150196, v150193
    0x1980x150: v150198(0x20) = CONST 
    0x19a0x150: v15019a = ADD v150198(0x20), v190150_0
    0x19b0x150: v15019b(0x187) = CONST 
    0x19e0x150: JUMP v15019b(0x187)

    Begin block 0x19f0x150
    prev=[0x1870x150], succ=[0x1cc0x150, 0x1b30x150]
    =================================
    0x1a80x150: v1501a8 = ADD vb6b3, vb6ba
    0x1aa0x150: v1501aa(0x1f) = CONST 
    0x1ac0x150: v1501ac = AND v1501aa(0x1f), vb6b3
    0x1ae0x150: v1501ae = ISZERO v1501ac
    0x1af0x150: v1501af(0x1cc) = CONST 
    0x1b20x150: JUMPI v1501af(0x1cc), v1501ae

    Begin block 0x1cc0x150
    prev=[0x1b30x150, 0x19f0x150], succ=[]
    =================================
    0x1cc0x150_0x1: v1cc150_1 = PHI v1501c9, v1501a8
    0x1d20x150: v1501d2(0x40) = CONST 
    0x1d40x150: v1501d4 = MLOAD v1501d2(0x40)
    0x1d70x150: v1501d7 = SUB v1cc150_1, v1501d4
    0x1d90x150: RETURN v1501d4, v1501d7

    Begin block 0x1b30x150
    prev=[0x19f0x150], succ=[0x1cc0x150]
    =================================
    0x1b50x150: v1501b5 = SUB v1501a8, v1501ac
    0x1b70x150: v1501b7 = MLOAD v1501b5
    0x1b80x150: v1501b8(0x1) = CONST 
    0x1bb0x150: v1501bb(0x20) = CONST 
    0x1bd0x150: v1501bd = SUB v1501bb(0x20), v1501ac
    0x1be0x150: v1501be(0x100) = CONST 
    0x1c10x150: v1501c1 = EXP v1501be(0x100), v1501bd
    0x1c20x150: v1501c2 = SUB v1501c1, v1501b8(0x1)
    0x1c30x150: v1501c3 = NOT v1501c2
    0x1c40x150: v1501c4 = AND v1501c3, v1501b7
    0x1c60x150: MSTORE v1501b5, v1501c4
    0x1c70x150: v1501c7(0x20) = CONST 
    0x1c90x150: v1501c9 = ADD v1501c7(0x20), v1501b5
    0x1f000x150: v1501f00(0x1cc) = CONST 
    0x1f200x150: JUMP v1501f00(0x1cc)

}

function airAmount()() public {
    Begin block 0x1da
    prev=[], succ=[0x1e2, 0x1e6]
    =================================
    0x1db: v1db = CALLVALUE 
    0x1dd: v1dd = ISZERO v1db
    0x1de: v1de(0x1e6) = CONST 
    0x1e1: JUMPI v1de(0x1e6), v1dd

    Begin block 0x1e2
    prev=[0x1da], succ=[]
    =================================
    0x1e2: v1e2(0x0) = CONST 
    0x1e5: REVERT v1e2(0x0), v1e2(0x0)

    Begin block 0x1e6
    prev=[0x1da], succ=[0x6bd]
    =================================
    0x1e8: v1e8(0xca7d) = CONST 
    0x1eb: v1eb(0x6bd) = CONST 
    0x1ee: JUMP v1eb(0x6bd)

    Begin block 0x6bd
    prev=[0x1e6], succ=[0xca7d]
    =================================
    0x6be: v6be(0x6) = CONST 
    0x6c0: v6c0 = SLOAD v6be(0x6)
    0x6c2: JUMP v1e8(0xca7d)

    Begin block 0xca7d
    prev=[0x6bd], succ=[]
    =================================
    0xca7e: vca7e(0x40) = CONST 
    0xca81: vca81 = MLOAD vca7e(0x40)
    0xca84: MSTORE vca81, v6c0
    0xca85: vca85 = MLOAD vca7e(0x40)
    0xca89: vca89 = SUB vca81, vca85
    0xca8a: vca8a(0x20) = CONST 
    0xca8c: vca8c = ADD vca8a(0x20), vca89
    0xca8e: RETURN vca85, vca8c

}

function approve(address,uint256)() public {
    Begin block 0x201
    prev=[], succ=[0x209, 0x20d]
    =================================
    0x202: v202 = CALLVALUE 
    0x204: v204 = ISZERO v202
    0x205: v205(0x20d) = CONST 
    0x208: JUMPI v205(0x20d), v204

    Begin block 0x209
    prev=[0x201], succ=[]
    =================================
    0x209: v209(0x0) = CONST 
    0x20c: REVERT v209(0x0), v209(0x0)

    Begin block 0x20d
    prev=[0x201], succ=[0x6c3]
    =================================
    0x20f: v20f(0xcaae) = CONST 
    0x212: v212(0x1) = CONST 
    0x214: v214(0xa0) = CONST 
    0x216: v216(0x2) = CONST 
    0x218: v218(0x10000000000000000000000000000000000000000) = EXP v216(0x2), v214(0xa0)
    0x219: v219(0xffffffffffffffffffffffffffffffffffffffff) = SUB v218(0x10000000000000000000000000000000000000000), v212(0x1)
    0x21a: v21a(0x4) = CONST 
    0x21c: v21c = CALLDATALOAD v21a(0x4)
    0x21d: v21d = AND v21c, v219(0xffffffffffffffffffffffffffffffffffffffff)
    0x21e: v21e(0x24) = CONST 
    0x220: v220 = CALLDATALOAD v21e(0x24)
    0x221: v221(0x6c3) = CONST 
    0x224: JUMP v221(0x6c3)

    Begin block 0x6c3
    prev=[0x20d], succ=[0xcaae]
    =================================
    0x6c4: v6c4 = CALLER 
    0x6c5: v6c5(0x0) = CONST 
    0x6c9: MSTORE v6c5(0x0), v6c4
    0x6ca: v6ca(0x5) = CONST 
    0x6cc: v6cc(0x20) = CONST 
    0x6d0: MSTORE v6cc(0x20), v6ca(0x5)
    0x6d1: v6d1(0x40) = CONST 
    0x6d5: v6d5 = SHA3 v6c5(0x0), v6d1(0x40)
    0x6d6: v6d6(0x1) = CONST 
    0x6d8: v6d8(0xa0) = CONST 
    0x6da: v6da(0x2) = CONST 
    0x6dc: v6dc(0x10000000000000000000000000000000000000000) = EXP v6da(0x2), v6d8(0xa0)
    0x6dd: v6dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6dc(0x10000000000000000000000000000000000000000), v6d6(0x1)
    0x6df: v6df = AND v21d, v6dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x6e2: MSTORE v6c5(0x0), v6df
    0x6e5: MSTORE v6cc(0x20), v6d5
    0x6e8: v6e8 = SHA3 v6c5(0x0), v6d1(0x40)
    0x6eb: SSTORE v6e8, v220
    0x6ed: v6ed = MLOAD v6d1(0x40)
    0x6f0: MSTORE v6ed, v220
    0x6f2: v6f2 = MLOAD v6d1(0x40)
    0x6f9: v6f9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x71d: v71d = SUB v6ed, v6f2
    0x71e: v71e = ADD v71d, v6cc(0x20)
    0x720: LOG3 v6f2, v71e, v6f9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v6c4, v6df
    0x722: v722(0x1) = CONST 
    0x728: JUMP v20f(0xcaae)

    Begin block 0xcaae
    prev=[0x6c3], succ=[]
    =================================
    0xcaaf: vcaaf(0x40) = CONST 
    0xcab2: vcab2 = MLOAD vcaaf(0x40)
    0xcab4: vcab4 = ISZERO v722(0x1)
    0xcab5: vcab5 = ISZERO vcab4
    0xcab7: MSTORE vcab2, vcab5
    0xcab8: vcab8 = MLOAD vcaaf(0x40)
    0xcabc: vcabc = SUB vcab2, vcab8
    0xcabd: vcabd(0x20) = CONST 
    0xcabf: vcabf = ADD vcabd(0x20), vcabc
    0xcac1: RETURN vcab8, vcabf

}

function totalSupply()() public {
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
    prev=[0x239], succ=[0x729]
    =================================
    0x247: v247(0xcae1) = CONST 
    0x24a: v24a(0x729) = CONST 
    0x24d: JUMP v24a(0x729)

    Begin block 0x729
    prev=[0x245], succ=[0xcae1]
    =================================
    0x72a: v72a(0x3) = CONST 
    0x72c: v72c = SLOAD v72a(0x3)
    0x72e: JUMP v247(0xcae1)

    Begin block 0xcae1
    prev=[0x729], succ=[]
    =================================
    0xcae2: vcae2(0x40) = CONST 
    0xcae5: vcae5 = MLOAD vcae2(0x40)
    0xcae8: MSTORE vcae5, v72c
    0xcae9: vcae9 = MLOAD vcae2(0x40)
    0xcaed: vcaed = SUB vcae5, vcae9
    0xcaee: vcaee(0x20) = CONST 
    0xcaf0: vcaf0 = ADD vcaee(0x20), vcaed
    0xcaf2: RETURN vcae9, vcaf0

}

function transferFrom(address,address,uint256)() public {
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
    prev=[0x24e], succ=[0x72f]
    =================================
    0x25c: v25c(0xcb12) = CONST 
    0x25f: v25f(0x1) = CONST 
    0x261: v261(0xa0) = CONST 
    0x263: v263(0x2) = CONST 
    0x265: v265(0x10000000000000000000000000000000000000000) = EXP v263(0x2), v261(0xa0)
    0x266: v266(0xffffffffffffffffffffffffffffffffffffffff) = SUB v265(0x10000000000000000000000000000000000000000), v25f(0x1)
    0x267: v267(0x4) = CONST 
    0x269: v269 = CALLDATALOAD v267(0x4)
    0x26b: v26b = AND v266(0xffffffffffffffffffffffffffffffffffffffff), v269
    0x26d: v26d(0x24) = CONST 
    0x26f: v26f = CALLDATALOAD v26d(0x24)
    0x270: v270 = AND v26f, v266(0xffffffffffffffffffffffffffffffffffffffff)
    0x271: v271(0x44) = CONST 
    0x273: v273 = CALLDATALOAD v271(0x44)
    0x274: v274(0x72f) = CONST 
    0x277: JUMP v274(0x72f)

    Begin block 0x72f
    prev=[0x25a], succ=[0x75b, 0x75f]
    =================================
    0x730: v730(0x1) = CONST 
    0x732: v732(0xa0) = CONST 
    0x734: v734(0x2) = CONST 
    0x736: v736(0x10000000000000000000000000000000000000000) = EXP v734(0x2), v732(0xa0)
    0x737: v737(0xffffffffffffffffffffffffffffffffffffffff) = SUB v736(0x10000000000000000000000000000000000000000), v730(0x1)
    0x739: v739 = AND v26b, v737(0xffffffffffffffffffffffffffffffffffffffff)
    0x73a: v73a(0x0) = CONST 
    0x73e: MSTORE v73a(0x0), v739
    0x73f: v73f(0x5) = CONST 
    0x741: v741(0x20) = CONST 
    0x745: MSTORE v741(0x20), v73f(0x5)
    0x746: v746(0x40) = CONST 
    0x74a: v74a = SHA3 v73a(0x0), v746(0x40)
    0x74b: v74b = CALLER 
    0x74d: MSTORE v73a(0x0), v74b
    0x750: MSTORE v741(0x20), v74a
    0x752: v752 = SHA3 v73a(0x0), v746(0x40)
    0x753: v753 = SLOAD v752
    0x755: v755 = GT v273, v753
    0x756: v756 = ISZERO v755
    0x757: v757(0x75f) = CONST 
    0x75a: JUMPI v757(0x75f), v756

    Begin block 0x75b
    prev=[0x72f], succ=[]
    =================================
    0x75b: v75b(0x0) = CONST 
    0x75e: REVERT v75b(0x0), v75b(0x0)

    Begin block 0x75f
    prev=[0x72f], succ=[0x794]
    =================================
    0x760: v760(0x1) = CONST 
    0x762: v762(0xa0) = CONST 
    0x764: v764(0x2) = CONST 
    0x766: v766(0x10000000000000000000000000000000000000000) = EXP v764(0x2), v762(0xa0)
    0x767: v767(0xffffffffffffffffffffffffffffffffffffffff) = SUB v766(0x10000000000000000000000000000000000000000), v760(0x1)
    0x769: v769 = AND v26b, v767(0xffffffffffffffffffffffffffffffffffffffff)
    0x76a: v76a(0x0) = CONST 
    0x76e: MSTORE v76a(0x0), v769
    0x76f: v76f(0x5) = CONST 
    0x771: v771(0x20) = CONST 
    0x775: MSTORE v771(0x20), v76f(0x5)
    0x776: v776(0x40) = CONST 
    0x77a: v77a = SHA3 v76a(0x0), v776(0x40)
    0x77b: v77b = CALLER 
    0x77d: MSTORE v76a(0x0), v77b
    0x780: MSTORE v771(0x20), v77a
    0x782: v782 = SHA3 v76a(0x0), v776(0x40)
    0x784: v784 = SLOAD v782
    0x787: v787 = SUB v784, v273
    0x789: SSTORE v782, v787
    0x78a: v78a(0x794) = CONST 
    0x790: v790(0x951) = CONST 
    0x793: CALLPRIVATE v790(0x951), v273, v270, v26b, v78a(0x794)

    Begin block 0x794
    prev=[0x75f], succ=[0xcb12]
    =================================
    0x796: v796(0x1) = CONST 
    0x79d: JUMP v25c(0xcb12)

    Begin block 0xcb12
    prev=[0x794], succ=[]
    =================================
    0xcb13: vcb13(0x40) = CONST 
    0xcb16: vcb16 = MLOAD vcb13(0x40)
    0xcb18: vcb18 = ISZERO v796(0x1)
    0xcb19: vcb19 = ISZERO vcb18
    0xcb1b: MSTORE vcb16, vcb19
    0xcb1c: vcb1c = MLOAD vcb13(0x40)
    0xcb20: vcb20 = SUB vcb16, vcb1c
    0xcb21: vcb21(0x20) = CONST 
    0xcb23: vcb23 = ADD vcb21(0x20), vcb20
    0xcb25: RETURN vcb1c, vcb23

}

function decimals()() public {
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
    0x286: v286(0x28d) = CONST 
    0x289: v289(0x79e) = CONST 
    0x28c: JUMP v289(0x79e)

    Begin block 0x79e
    prev=[0x284], succ=[0x28d]
    =================================
    0x79f: v79f(0x2) = CONST 
    0x7a1: v7a1 = SLOAD v79f(0x2)
    0x7a2: v7a2(0xff) = CONST 
    0x7a4: v7a4 = AND v7a2(0xff), v7a1
    0x7a6: JUMP v286(0x28d)

    Begin block 0x28d
    prev=[0x79e], succ=[]
    =================================
    0x28e: v28e(0x40) = CONST 
    0x291: v291 = MLOAD v28e(0x40)
    0x292: v292(0xff) = CONST 
    0x296: v296 = AND v7a4, v292(0xff)
    0x298: MSTORE v291, v296
    0x299: v299 = MLOAD v28e(0x40)
    0x29d: v29d = SUB v291, v299
    0x29e: v29e(0x20) = CONST 
    0x2a0: v2a0 = ADD v29e(0x20), v29d
    0x2a2: RETURN v299, v2a0

}

function airdrop()() public {
    Begin block 0x2a3
    prev=[], succ=[0xcb45]
    =================================
    0x2a4: v2a4(0xcb45) = CONST 
    0x2a7: v2a7(0x454) = CONST 
    0x2aa: CALLPRIVATE v2a7(0x454), v2a4(0xcb45)

    Begin block 0xcb45
    prev=[0x2a3], succ=[]
    =================================
    0xcb46: STOP 

}

function withdraw()() public {
    Begin block 0x2ab
    prev=[], succ=[0x2b3, 0x2b7]
    =================================
    0x2ac: v2ac = CALLVALUE 
    0x2ae: v2ae = ISZERO v2ac
    0x2af: v2af(0x2b7) = CONST 
    0x2b2: JUMPI v2af(0x2b7), v2ae

    Begin block 0x2b3
    prev=[0x2ab], succ=[]
    =================================
    0x2b3: v2b3(0x0) = CONST 
    0x2b6: REVERT v2b3(0x0), v2b3(0x0)

    Begin block 0x2b7
    prev=[0x2ab], succ=[0x7a7]
    =================================
    0x2b9: v2b9(0xcb66) = CONST 
    0x2bc: v2bc(0x7a7) = CONST 
    0x2bf: JUMP v2bc(0x7a7)

    Begin block 0x7a7
    prev=[0x2b7], succ=[0x7d9, 0x7e2]
    =================================
    0x7a8: v7a8(0xf) = CONST 
    0x7aa: v7aa = SLOAD v7a8(0xf)
    0x7ab: v7ab(0x40) = CONST 
    0x7ad: v7ad = MLOAD v7ab(0x40)
    0x7ae: v7ae = ADDRESS 
    0x7af: v7af = BALANCE v7ae
    0x7b1: v7b1(0x1) = CONST 
    0x7b3: v7b3(0xa0) = CONST 
    0x7b5: v7b5(0x2) = CONST 
    0x7b7: v7b7(0x10000000000000000000000000000000000000000) = EXP v7b5(0x2), v7b3(0xa0)
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b7(0x10000000000000000000000000000000000000000), v7b1(0x1)
    0x7b9: v7b9 = AND v7b8(0xffffffffffffffffffffffffffffffffffffffff), v7aa
    0x7bc: v7bc = ISZERO v7af
    0x7bd: v7bd(0x8fc) = CONST 
    0x7c0: v7c0 = MUL v7bd(0x8fc), v7bc
    0x7c4: v7c4(0x0) = CONST 
    0x7cc: v7cc = CALL v7c0, v7b9, v7af, v7ad, v7c4(0x0), v7ad, v7c4(0x0)
    0x7d2: v7d2 = ISZERO v7cc
    0x7d4: v7d4 = ISZERO v7d2
    0x7d5: v7d5(0x7e2) = CONST 
    0x7d8: JUMPI v7d5(0x7e2), v7d4

    Begin block 0x7d9
    prev=[0x7a7], succ=[]
    =================================
    0x7d9: v7d9 = RETURNDATASIZE 
    0x7da: v7da(0x0) = CONST 
    0x7dd: RETURNDATACOPY v7da(0x0), v7da(0x0), v7d9
    0x7de: v7de = RETURNDATASIZE 
    0x7df: v7df(0x0) = CONST 
    0x7e1: REVERT v7df(0x0), v7de

    Begin block 0x7e2
    prev=[0x7a7], succ=[0xcb66]
    =================================
    0x7e4: v7e4(0xf) = CONST 
    0x7e6: v7e6 = SLOAD v7e4(0xf)
    0x7e7: v7e7(0x40) = CONST 
    0x7ea: v7ea = MLOAD v7e7(0x40)
    0x7ed: MSTORE v7ea, v7af
    0x7ef: v7ef = MLOAD v7e7(0x40)
    0x7f0: v7f0(0x1) = CONST 
    0x7f2: v7f2(0xa0) = CONST 
    0x7f4: v7f4(0x2) = CONST 
    0x7f6: v7f6(0x10000000000000000000000000000000000000000) = EXP v7f4(0x2), v7f2(0xa0)
    0x7f7: v7f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f6(0x10000000000000000000000000000000000000000), v7f0(0x1)
    0x7fa: v7fa = AND v7e6, v7f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x7fc: v7fc = CALLER 
    0x7fe: v7fe(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb) = CONST 
    0x823: v823 = SUB v7ea, v7ef
    0x824: v824(0x20) = CONST 
    0x826: v826 = ADD v824(0x20), v823
    0x828: LOG3 v7ef, v826, v7fe(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb), v7fc, v7fa
    0x82a: JUMP v2b9(0xcb66)

    Begin block 0xcb66
    prev=[0x7e2], succ=[]
    =================================
    0xcb67: STOP 

}

function balanceOf(address)() public {
    Begin block 0x2c0
    prev=[], succ=[0x2c8, 0x2cc]
    =================================
    0x2c1: v2c1 = CALLVALUE 
    0x2c3: v2c3 = ISZERO v2c1
    0x2c4: v2c4(0x2cc) = CONST 
    0x2c7: JUMPI v2c4(0x2cc), v2c3

    Begin block 0x2c8
    prev=[0x2c0], succ=[]
    =================================
    0x2c8: v2c8(0x0) = CONST 
    0x2cb: REVERT v2c8(0x0), v2c8(0x0)

    Begin block 0x2cc
    prev=[0x2c0], succ=[0x82b]
    =================================
    0x2ce: v2ce(0xcb87) = CONST 
    0x2d1: v2d1(0x1) = CONST 
    0x2d3: v2d3(0xa0) = CONST 
    0x2d5: v2d5(0x2) = CONST 
    0x2d7: v2d7(0x10000000000000000000000000000000000000000) = EXP v2d5(0x2), v2d3(0xa0)
    0x2d8: v2d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d7(0x10000000000000000000000000000000000000000), v2d1(0x1)
    0x2d9: v2d9(0x4) = CONST 
    0x2db: v2db = CALLDATALOAD v2d9(0x4)
    0x2dc: v2dc = AND v2db, v2d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2dd: v2dd(0x82b) = CONST 
    0x2e0: JUMP v2dd(0x82b)

    Begin block 0x82b
    prev=[0x2cc], succ=[0xcb87]
    =================================
    0x82c: v82c(0x4) = CONST 
    0x82e: v82e(0x20) = CONST 
    0x830: MSTORE v82e(0x20), v82c(0x4)
    0x831: v831(0x0) = CONST 
    0x835: MSTORE v831(0x0), v2dc
    0x836: v836(0x40) = CONST 
    0x839: v839 = SHA3 v831(0x0), v836(0x40)
    0x83a: v83a = SLOAD v839
    0x83c: JUMP v2ce(0xcb87)

    Begin block 0xcb87
    prev=[0x82b], succ=[]
    =================================
    0xcb88: vcb88(0x40) = CONST 
    0xcb8b: vcb8b = MLOAD vcb88(0x40)
    0xcb8e: MSTORE vcb8b, v83a
    0xcb8f: vcb8f = MLOAD vcb88(0x40)
    0xcb93: vcb93 = SUB vcb8b, vcb8f
    0xcb94: vcb94(0x20) = CONST 
    0xcb96: vcb96 = ADD vcb94(0x20), vcb93
    0xcb98: RETURN vcb8f, vcb96

}

function airSender()() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e2
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e1], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e1], succ=[0x83d]
    =================================
    0x2ef: v2ef(0xcbb8) = CONST 
    0x2f2: v2f2(0x83d) = CONST 
    0x2f5: JUMP v2f2(0x83d)

    Begin block 0x83d
    prev=[0x2ed], succ=[0xcbb8]
    =================================
    0x83e: v83e(0x9) = CONST 
    0x840: v840 = SLOAD v83e(0x9)
    0x841: v841(0x1) = CONST 
    0x843: v843(0xa0) = CONST 
    0x845: v845(0x2) = CONST 
    0x847: v847(0x10000000000000000000000000000000000000000) = EXP v845(0x2), v843(0xa0)
    0x848: v848(0xffffffffffffffffffffffffffffffffffffffff) = SUB v847(0x10000000000000000000000000000000000000000), v841(0x1)
    0x849: v849 = AND v848(0xffffffffffffffffffffffffffffffffffffffff), v840
    0x84b: JUMP v2ef(0xcbb8)

    Begin block 0xcbb8
    prev=[0x83d], succ=[]
    =================================
    0xcbb9: vcbb9(0x40) = CONST 
    0xcbbc: vcbbc = MLOAD vcbb9(0x40)
    0xcbbd: vcbbd(0x1) = CONST 
    0xcbbf: vcbbf(0xa0) = CONST 
    0xcbc1: vcbc1(0x2) = CONST 
    0xcbc3: vcbc3(0x10000000000000000000000000000000000000000) = EXP vcbc1(0x2), vcbbf(0xa0)
    0xcbc4: vcbc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcbc3(0x10000000000000000000000000000000000000000), vcbbd(0x1)
    0xcbc7: vcbc7 = AND v849, vcbc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xcbc9: MSTORE vcbbc, vcbc7
    0xcbca: vcbca = MLOAD vcbb9(0x40)
    0xcbce: vcbce = SUB vcbbc, vcbca
    0xcbcf: vcbcf(0x20) = CONST 
    0xcbd1: vcbd1 = ADD vcbcf(0x20), vcbce
    0xcbd3: RETURN vcbca, vcbd1

}

function symbol()() public {
    Begin block 0x312
    prev=[], succ=[0x31a, 0x31e]
    =================================
    0x313: v313 = CALLVALUE 
    0x315: v315 = ISZERO v313
    0x316: v316(0x31e) = CONST 
    0x319: JUMPI v316(0x31e), v315

    Begin block 0x31a
    prev=[0x312], succ=[]
    =================================
    0x31a: v31a(0x0) = CONST 
    0x31d: REVERT v31a(0x0), v31a(0x0)

    Begin block 0x31e
    prev=[0x312], succ=[0xcbf3]
    =================================
    0x320: v320(0xcbf3) = CONST 
    0x323: v323(0x84c) = CONST 
    0x326: v326_0, v326_1 = CALLPRIVATE v323(0x84c), v320(0xcbf3)

    Begin block 0xcbf3
    prev=[0x31e], succ=[0x1870x312]
    =================================
    0xcbf4: vcbf4(0x40) = CONST 
    0xcbf7: vcbf7 = MLOAD vcbf4(0x40)
    0xcbf8: vcbf8(0x20) = CONST 
    0xcbfc: MSTORE vcbf7, vcbf8(0x20)
    0xcbfe: vcbfe = MLOAD v326_0
    0xcc01: vcc01 = ADD vcbf7, vcbf8(0x20)
    0xcc02: MSTORE vcc01, vcbfe
    0xcc04: vcc04 = MLOAD v326_0
    0xcc0b: vcc0b = ADD vcbf7, vcbf4(0x40)
    0xcc0e: vcc0e = ADD v326_0, vcbf8(0x20)
    0xcc13: vcc13(0x0) = CONST 
    0xdf8e: vdf8e(0x187) = CONST 
    0xdfae: JUMP vdf8e(0x187)

    Begin block 0x1870x312
    prev=[0xcbf3, 0x1900x312], succ=[0x1900x312, 0x19f0x312]
    =================================
    0x1870x312_0x0: v187312_0 = PHI vcc13(0x0), v31219a
    0x18a0x312: v31218a = LT v187312_0, vcc04
    0x18b0x312: v31218b = ISZERO v31218a
    0x18c0x312: v31218c(0x19f) = CONST 
    0x18f0x312: JUMPI v31218c(0x19f), v31218b

    Begin block 0x1900x312
    prev=[0x1870x312], succ=[0x1870x312]
    =================================
    0x1900x312_0x0: v190312_0 = PHI vcc13(0x0), v31219a
    0x1920x312: v312192 = ADD v190312_0, vcc0e
    0x1930x312: v312193 = MLOAD v312192
    0x1960x312: v312196 = ADD v190312_0, vcc0b
    0x1970x312: MSTORE v312196, v312193
    0x1980x312: v312198(0x20) = CONST 
    0x19a0x312: v31219a = ADD v312198(0x20), v190312_0
    0x19b0x312: v31219b(0x187) = CONST 
    0x19e0x312: JUMP v31219b(0x187)

    Begin block 0x19f0x312
    prev=[0x1870x312], succ=[0x1b30x312, 0x1cc0x312]
    =================================
    0x1a80x312: v3121a8 = ADD vcc04, vcc0b
    0x1aa0x312: v3121aa(0x1f) = CONST 
    0x1ac0x312: v3121ac = AND v3121aa(0x1f), vcc04
    0x1ae0x312: v3121ae = ISZERO v3121ac
    0x1af0x312: v3121af(0x1cc) = CONST 
    0x1b20x312: JUMPI v3121af(0x1cc), v3121ae

    Begin block 0x1b30x312
    prev=[0x19f0x312], succ=[0x1cc0x312]
    =================================
    0x1b50x312: v3121b5 = SUB v3121a8, v3121ac
    0x1b70x312: v3121b7 = MLOAD v3121b5
    0x1b80x312: v3121b8(0x1) = CONST 
    0x1bb0x312: v3121bb(0x20) = CONST 
    0x1bd0x312: v3121bd = SUB v3121bb(0x20), v3121ac
    0x1be0x312: v3121be(0x100) = CONST 
    0x1c10x312: v3121c1 = EXP v3121be(0x100), v3121bd
    0x1c20x312: v3121c2 = SUB v3121c1, v3121b8(0x1)
    0x1c30x312: v3121c3 = NOT v3121c2
    0x1c40x312: v3121c4 = AND v3121c3, v3121b7
    0x1c60x312: MSTORE v3121b5, v3121c4
    0x1c70x312: v3121c7(0x20) = CONST 
    0x1c90x312: v3121c9 = ADD v3121c7(0x20), v3121b5
    0x1f000x312: v3121f00(0x1cc) = CONST 
    0x1f200x312: JUMP v3121f00(0x1cc)

    Begin block 0x1cc0x312
    prev=[0x19f0x312, 0x1b30x312], succ=[]
    =================================
    0x1cc0x312_0x1: v1cc312_1 = PHI v3121c9, v3121a8
    0x1d20x312: v3121d2(0x40) = CONST 
    0x1d40x312: v3121d4 = MLOAD v3121d2(0x40)
    0x1d70x312: v3121d7 = SUB v1cc312_1, v3121d4
    0x1d90x312: RETURN v3121d4, v3121d7

}

function icoHolder()() public {
    Begin block 0x327
    prev=[], succ=[0x32f, 0x333]
    =================================
    0x328: v328 = CALLVALUE 
    0x32a: v32a = ISZERO v328
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x327], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x327], succ=[0x8a6]
    =================================
    0x335: v335(0xdfce) = CONST 
    0x338: v338(0x8a6) = CONST 
    0x33b: JUMP v338(0x8a6)

    Begin block 0x8a6
    prev=[0x333], succ=[0xdfce]
    =================================
    0x8a7: v8a7(0xf) = CONST 
    0x8a9: v8a9 = SLOAD v8a7(0xf)
    0x8aa: v8aa(0x1) = CONST 
    0x8ac: v8ac(0xa0) = CONST 
    0x8ae: v8ae(0x2) = CONST 
    0x8b0: v8b0(0x10000000000000000000000000000000000000000) = EXP v8ae(0x2), v8ac(0xa0)
    0x8b1: v8b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b0(0x10000000000000000000000000000000000000000), v8aa(0x1)
    0x8b2: v8b2 = AND v8b1(0xffffffffffffffffffffffffffffffffffffffff), v8a9
    0x8b4: JUMP v335(0xdfce)

    Begin block 0xdfce
    prev=[0x8a6], succ=[]
    =================================
    0xdfcf: vdfcf(0x40) = CONST 
    0xdfd2: vdfd2 = MLOAD vdfcf(0x40)
    0xdfd3: vdfd3(0x1) = CONST 
    0xdfd5: vdfd5(0xa0) = CONST 
    0xdfd7: vdfd7(0x2) = CONST 
    0xdfd9: vdfd9(0x10000000000000000000000000000000000000000) = EXP vdfd7(0x2), vdfd5(0xa0)
    0xdfda: vdfda(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdfd9(0x10000000000000000000000000000000000000000), vdfd3(0x1)
    0xdfdd: vdfdd = AND v8b2, vdfda(0xffffffffffffffffffffffffffffffffffffffff)
    0xdfdf: MSTORE vdfd2, vdfdd
    0xdfe0: vdfe0 = MLOAD vdfcf(0x40)
    0xdfe4: vdfe4 = SUB vdfd2, vdfe0
    0xdfe5: vdfe5(0x20) = CONST 
    0xdfe7: vdfe7 = ADD vdfe5(0x20), vdfe4
    0xdfe9: RETURN vdfe0, vdfe7

}

function airCountOf(address)() public {
    Begin block 0x33c
    prev=[], succ=[0x344, 0x348]
    =================================
    0x33d: v33d = CALLVALUE 
    0x33f: v33f = ISZERO v33d
    0x340: v340(0x348) = CONST 
    0x343: JUMPI v340(0x348), v33f

    Begin block 0x344
    prev=[0x33c], succ=[]
    =================================
    0x344: v344(0x0) = CONST 
    0x347: REVERT v344(0x0), v344(0x0)

    Begin block 0x348
    prev=[0x33c], succ=[0x8b5]
    =================================
    0x34a: v34a(0xe009) = CONST 
    0x34d: v34d(0x1) = CONST 
    0x34f: v34f(0xa0) = CONST 
    0x351: v351(0x2) = CONST 
    0x353: v353(0x10000000000000000000000000000000000000000) = EXP v351(0x2), v34f(0xa0)
    0x354: v354(0xffffffffffffffffffffffffffffffffffffffff) = SUB v353(0x10000000000000000000000000000000000000000), v34d(0x1)
    0x355: v355(0x4) = CONST 
    0x357: v357 = CALLDATALOAD v355(0x4)
    0x358: v358 = AND v357, v354(0xffffffffffffffffffffffffffffffffffffffff)
    0x359: v359(0x8b5) = CONST 
    0x35c: JUMP v359(0x8b5)

    Begin block 0x8b5
    prev=[0x348], succ=[0xe009]
    =================================
    0x8b6: v8b6(0xa) = CONST 
    0x8b8: v8b8(0x20) = CONST 
    0x8ba: MSTORE v8b8(0x20), v8b6(0xa)
    0x8bb: v8bb(0x0) = CONST 
    0x8bf: MSTORE v8bb(0x0), v358
    0x8c0: v8c0(0x40) = CONST 
    0x8c3: v8c3 = SHA3 v8bb(0x0), v8c0(0x40)
    0x8c4: v8c4 = SLOAD v8c3
    0x8c5: v8c5(0xffffffff) = CONST 
    0x8ca: v8ca = AND v8c5(0xffffffff), v8c4
    0x8cc: JUMP v34a(0xe009)

    Begin block 0xe009
    prev=[0x8b5], succ=[]
    =================================
    0xe00a: ve00a(0x40) = CONST 
    0xe00d: ve00d = MLOAD ve00a(0x40)
    0xe00e: ve00e(0xffffffff) = CONST 
    0xe015: ve015 = AND v8ca, ve00e(0xffffffff)
    0xe017: MSTORE ve00d, ve015
    0xe018: ve018 = MLOAD ve00a(0x40)
    0xe01c: ve01c = SUB ve00d, ve018
    0xe01d: ve01d(0x20) = CONST 
    0xe01f: ve01f = ADD ve01d(0x20), ve01c
    0xe021: RETURN ve018, ve01f

}

function transfer(address,uint256)() public {
    Begin block 0x376
    prev=[], succ=[0x37e, 0x382]
    =================================
    0x377: v377 = CALLVALUE 
    0x379: v379 = ISZERO v377
    0x37a: v37a(0x382) = CONST 
    0x37d: JUMPI v37a(0x382), v379

    Begin block 0x37e
    prev=[0x376], succ=[]
    =================================
    0x37e: v37e(0x0) = CONST 
    0x381: REVERT v37e(0x0), v37e(0x0)

    Begin block 0x382
    prev=[0x376], succ=[0x8cd]
    =================================
    0x384: v384(0xe041) = CONST 
    0x387: v387(0x1) = CONST 
    0x389: v389(0xa0) = CONST 
    0x38b: v38b(0x2) = CONST 
    0x38d: v38d(0x10000000000000000000000000000000000000000) = EXP v38b(0x2), v389(0xa0)
    0x38e: v38e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38d(0x10000000000000000000000000000000000000000), v387(0x1)
    0x38f: v38f(0x4) = CONST 
    0x391: v391 = CALLDATALOAD v38f(0x4)
    0x392: v392 = AND v391, v38e(0xffffffffffffffffffffffffffffffffffffffff)
    0x393: v393(0x24) = CONST 
    0x395: v395 = CALLDATALOAD v393(0x24)
    0x396: v396(0x8cd) = CONST 
    0x399: JUMP v396(0x8cd)

    Begin block 0x8cd
    prev=[0x382], succ=[0x8da]
    =================================
    0x8ce: v8ce(0x0) = CONST 
    0x8d0: v8d0(0x8da) = CONST 
    0x8d3: v8d3 = CALLER 
    0x8d6: v8d6(0x951) = CONST 
    0x8d9: CALLPRIVATE v8d6(0x951), v395, v392, v8d3, v8d0(0x8da)

    Begin block 0x8da
    prev=[0x8cd], succ=[0xe041]
    =================================
    0x8dc: v8dc(0x1) = CONST 
    0x8e2: JUMP v384(0xe041)

    Begin block 0xe041
    prev=[0x8da], succ=[]
    =================================
    0xe042: ve042(0x40) = CONST 
    0xe045: ve045 = MLOAD ve042(0x40)
    0xe047: ve047 = ISZERO v8dc(0x1)
    0xe048: ve048 = ISZERO ve047
    0xe04a: MSTORE ve045, ve048
    0xe04b: ve04b = MLOAD ve042(0x40)
    0xe04f: ve04f = SUB ve045, ve04b
    0xe050: ve050(0x20) = CONST 
    0xe052: ve052 = ADD ve050(0x20), ve04f
    0xe054: RETURN ve04b, ve052

}

function airEndtime()() public {
    Begin block 0x39a
    prev=[], succ=[0x3a2, 0x3a6]
    =================================
    0x39b: v39b = CALLVALUE 
    0x39d: v39d = ISZERO v39b
    0x39e: v39e(0x3a6) = CONST 
    0x3a1: JUMPI v39e(0x3a6), v39d

    Begin block 0x3a2
    prev=[0x39a], succ=[]
    =================================
    0x3a2: v3a2(0x0) = CONST 
    0x3a5: REVERT v3a2(0x0), v3a2(0x0)

    Begin block 0x3a6
    prev=[0x39a], succ=[0x8e3]
    =================================
    0x3a8: v3a8(0xe074) = CONST 
    0x3ab: v3ab(0x8e3) = CONST 
    0x3ae: JUMP v3ab(0x8e3)

    Begin block 0x8e3
    prev=[0x3a6], succ=[0xe074]
    =================================
    0x8e4: v8e4(0x8) = CONST 
    0x8e6: v8e6 = SLOAD v8e4(0x8)
    0x8e8: JUMP v3a8(0xe074)

    Begin block 0xe074
    prev=[0x8e3], succ=[]
    =================================
    0xe075: ve075(0x40) = CONST 
    0xe078: ve078 = MLOAD ve075(0x40)
    0xe07b: MSTORE ve078, v8e6
    0xe07c: ve07c = MLOAD ve075(0x40)
    0xe080: ve080 = SUB ve078, ve07c
    0xe081: ve081(0x20) = CONST 
    0xe083: ve083 = ADD ve081(0x20), ve080
    0xe085: RETURN ve07c, ve083

}

function icoRatio()() public {
    Begin block 0x3af
    prev=[], succ=[0x3b7, 0x3bb]
    =================================
    0x3b0: v3b0 = CALLVALUE 
    0x3b2: v3b2 = ISZERO v3b0
    0x3b3: v3b3(0x3bb) = CONST 
    0x3b6: JUMPI v3b3(0x3bb), v3b2

    Begin block 0x3b7
    prev=[0x3af], succ=[]
    =================================
    0x3b7: v3b7(0x0) = CONST 
    0x3ba: REVERT v3b7(0x0), v3b7(0x0)

    Begin block 0x3bb
    prev=[0x3af], succ=[0x8e9]
    =================================
    0x3bd: v3bd(0xe0a5) = CONST 
    0x3c0: v3c0(0x8e9) = CONST 
    0x3c3: JUMP v3c0(0x8e9)

    Begin block 0x8e9
    prev=[0x3bb], succ=[0xe0a5]
    =================================
    0x8ea: v8ea(0xb) = CONST 
    0x8ec: v8ec = SLOAD v8ea(0xb)
    0x8ee: JUMP v3bd(0xe0a5)

    Begin block 0xe0a5
    prev=[0x8e9], succ=[]
    =================================
    0xe0a6: ve0a6(0x40) = CONST 
    0xe0a9: ve0a9 = MLOAD ve0a6(0x40)
    0xe0ac: MSTORE ve0a9, v8ec
    0xe0ad: ve0ad = MLOAD ve0a6(0x40)
    0xe0b1: ve0b1 = SUB ve0a9, ve0ad
    0xe0b2: ve0b2(0x20) = CONST 
    0xe0b4: ve0b4 = ADD ve0b2(0x20), ve0b1
    0xe0b6: RETURN ve0ad, ve0b4

}

function icoEndtime()() public {
    Begin block 0x3c4
    prev=[], succ=[0x3cc, 0x3d0]
    =================================
    0x3c5: v3c5 = CALLVALUE 
    0x3c7: v3c7 = ISZERO v3c5
    0x3c8: v3c8(0x3d0) = CONST 
    0x3cb: JUMPI v3c8(0x3d0), v3c7

    Begin block 0x3cc
    prev=[0x3c4], succ=[]
    =================================
    0x3cc: v3cc(0x0) = CONST 
    0x3cf: REVERT v3cc(0x0), v3cc(0x0)

    Begin block 0x3d0
    prev=[0x3c4], succ=[0x8ef]
    =================================
    0x3d2: v3d2(0xe0d6) = CONST 
    0x3d5: v3d5(0x8ef) = CONST 
    0x3d8: JUMP v3d5(0x8ef)

    Begin block 0x8ef
    prev=[0x3d0], succ=[0xe0d6]
    =================================
    0x8f0: v8f0(0xd) = CONST 
    0x8f2: v8f2 = SLOAD v8f0(0xd)
    0x8f4: JUMP v3d2(0xe0d6)

    Begin block 0xe0d6
    prev=[0x8ef], succ=[]
    =================================
    0xe0d7: ve0d7(0x40) = CONST 
    0xe0da: ve0da = MLOAD ve0d7(0x40)
    0xe0dd: MSTORE ve0da, v8f2
    0xe0de: ve0de = MLOAD ve0d7(0x40)
    0xe0e2: ve0e2 = SUB ve0da, ve0de
    0xe0e3: ve0e3(0x20) = CONST 
    0xe0e5: ve0e5 = ADD ve0e3(0x20), ve0e2
    0xe0e7: RETURN ve0de, ve0e5

}

function allowance(address,address)() public {
    Begin block 0x3d9
    prev=[], succ=[0x3e1, 0x3e5]
    =================================
    0x3da: v3da = CALLVALUE 
    0x3dc: v3dc = ISZERO v3da
    0x3dd: v3dd(0x3e5) = CONST 
    0x3e0: JUMPI v3dd(0x3e5), v3dc

    Begin block 0x3e1
    prev=[0x3d9], succ=[]
    =================================
    0x3e1: v3e1(0x0) = CONST 
    0x3e4: REVERT v3e1(0x0), v3e1(0x0)

    Begin block 0x3e5
    prev=[0x3d9], succ=[0x8f5]
    =================================
    0x3e7: v3e7(0xe107) = CONST 
    0x3ea: v3ea(0x1) = CONST 
    0x3ec: v3ec(0xa0) = CONST 
    0x3ee: v3ee(0x2) = CONST 
    0x3f0: v3f0(0x10000000000000000000000000000000000000000) = EXP v3ee(0x2), v3ec(0xa0)
    0x3f1: v3f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f0(0x10000000000000000000000000000000000000000), v3ea(0x1)
    0x3f2: v3f2(0x4) = CONST 
    0x3f4: v3f4 = CALLDATALOAD v3f2(0x4)
    0x3f6: v3f6 = AND v3f1(0xffffffffffffffffffffffffffffffffffffffff), v3f4
    0x3f8: v3f8(0x24) = CONST 
    0x3fa: v3fa = CALLDATALOAD v3f8(0x24)
    0x3fb: v3fb = AND v3fa, v3f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x3fc: v3fc(0x8f5) = CONST 
    0x3ff: JUMP v3fc(0x8f5)

    Begin block 0x8f5
    prev=[0x3e5], succ=[0xe107]
    =================================
    0x8f6: v8f6(0x5) = CONST 
    0x8f8: v8f8(0x20) = CONST 
    0x8fc: MSTORE v8f8(0x20), v8f6(0x5)
    0x8fd: v8fd(0x0) = CONST 
    0x901: MSTORE v8fd(0x0), v3f6
    0x902: v902(0x40) = CONST 
    0x906: v906 = SHA3 v8fd(0x0), v902(0x40)
    0x909: MSTORE v8f8(0x20), v906
    0x90c: MSTORE v8fd(0x0), v3fb
    0x90e: v90e = SHA3 v8fd(0x0), v902(0x40)
    0x90f: v90f = SLOAD v90e
    0x911: JUMP v3e7(0xe107)

    Begin block 0xe107
    prev=[0x8f5], succ=[]
    =================================
    0xe108: ve108(0x40) = CONST 
    0xe10b: ve10b = MLOAD ve108(0x40)
    0xe10e: MSTORE ve10b, v90f
    0xe10f: ve10f = MLOAD ve108(0x40)
    0xe113: ve113 = SUB ve10b, ve10f
    0xe114: ve114(0x20) = CONST 
    0xe116: ve116 = ADD ve114(0x20), ve113
    0xe118: RETURN ve10f, ve116

}

function icoSender()() public {
    Begin block 0x400
    prev=[], succ=[0x408, 0x40c]
    =================================
    0x401: v401 = CALLVALUE 
    0x403: v403 = ISZERO v401
    0x404: v404(0x40c) = CONST 
    0x407: JUMPI v404(0x40c), v403

    Begin block 0x408
    prev=[0x400], succ=[]
    =================================
    0x408: v408(0x0) = CONST 
    0x40b: REVERT v408(0x0), v408(0x0)

    Begin block 0x40c
    prev=[0x400], succ=[0x912]
    =================================
    0x40e: v40e(0xe138) = CONST 
    0x411: v411(0x912) = CONST 
    0x414: JUMP v411(0x912)

    Begin block 0x912
    prev=[0x40c], succ=[0xe138]
    =================================
    0x913: v913(0xe) = CONST 
    0x915: v915 = SLOAD v913(0xe)
    0x916: v916(0x1) = CONST 
    0x918: v918(0xa0) = CONST 
    0x91a: v91a(0x2) = CONST 
    0x91c: v91c(0x10000000000000000000000000000000000000000) = EXP v91a(0x2), v918(0xa0)
    0x91d: v91d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91c(0x10000000000000000000000000000000000000000), v916(0x1)
    0x91e: v91e = AND v91d(0xffffffffffffffffffffffffffffffffffffffff), v915
    0x920: JUMP v40e(0xe138)

    Begin block 0xe138
    prev=[0x912], succ=[]
    =================================
    0xe139: ve139(0x40) = CONST 
    0xe13c: ve13c = MLOAD ve139(0x40)
    0xe13d: ve13d(0x1) = CONST 
    0xe13f: ve13f(0xa0) = CONST 
    0xe141: ve141(0x2) = CONST 
    0xe143: ve143(0x10000000000000000000000000000000000000000) = EXP ve141(0x2), ve13f(0xa0)
    0xe144: ve144(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve143(0x10000000000000000000000000000000000000000), ve13d(0x1)
    0xe147: ve147 = AND v91e, ve144(0xffffffffffffffffffffffffffffffffffffffff)
    0xe149: MSTORE ve13c, ve147
    0xe14a: ve14a = MLOAD ve139(0x40)
    0xe14e: ve14e = SUB ve13c, ve14a
    0xe14f: ve14f(0x20) = CONST 
    0xe151: ve151 = ADD ve14f(0x20), ve14e
    0xe153: RETURN ve14a, ve151

}

function icoBegintime()() public {
    Begin block 0x415
    prev=[], succ=[0x41d, 0x421]
    =================================
    0x416: v416 = CALLVALUE 
    0x418: v418 = ISZERO v416
    0x419: v419(0x421) = CONST 
    0x41c: JUMPI v419(0x421), v418

    Begin block 0x41d
    prev=[0x415], succ=[]
    =================================
    0x41d: v41d(0x0) = CONST 
    0x420: REVERT v41d(0x0), v41d(0x0)

    Begin block 0x421
    prev=[0x415], succ=[0x921]
    =================================
    0x423: v423(0xe173) = CONST 
    0x426: v426(0x921) = CONST 
    0x429: JUMP v426(0x921)

    Begin block 0x921
    prev=[0x421], succ=[0xe173]
    =================================
    0x922: v922(0xc) = CONST 
    0x924: v924 = SLOAD v922(0xc)
    0x926: JUMP v423(0xe173)

    Begin block 0xe173
    prev=[0x921], succ=[]
    =================================
    0xe174: ve174(0x40) = CONST 
    0xe177: ve177 = MLOAD ve174(0x40)
    0xe17a: MSTORE ve177, v924
    0xe17b: ve17b = MLOAD ve174(0x40)
    0xe17f: ve17f = SUB ve177, ve17b
    0xe180: ve180(0x20) = CONST 
    0xe182: ve182 = ADD ve180(0x20), ve17f
    0xe184: RETURN ve17b, ve182

}

function airBegintime()() public {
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
    prev=[0x42a], succ=[0x927]
    =================================
    0x438: v438(0xe1a4) = CONST 
    0x43b: v43b(0x927) = CONST 
    0x43e: JUMP v43b(0x927)

    Begin block 0x927
    prev=[0x436], succ=[0xe1a4]
    =================================
    0x928: v928(0x7) = CONST 
    0x92a: v92a = SLOAD v928(0x7)
    0x92c: JUMP v438(0xe1a4)

    Begin block 0xe1a4
    prev=[0x927], succ=[]
    =================================
    0xe1a5: ve1a5(0x40) = CONST 
    0xe1a8: ve1a8 = MLOAD ve1a5(0x40)
    0xe1ab: MSTORE ve1a8, v92a
    0xe1ac: ve1ac = MLOAD ve1a5(0x40)
    0xe1b0: ve1b0 = SUB ve1a8, ve1ac
    0xe1b1: ve1b1(0x20) = CONST 
    0xe1b3: ve1b3 = ADD ve1b1(0x20), ve1b0
    0xe1b5: RETURN ve1ac, ve1b3

}

function airLimitCount()() public {
    Begin block 0x43f
    prev=[], succ=[0x447, 0x44b]
    =================================
    0x440: v440 = CALLVALUE 
    0x442: v442 = ISZERO v440
    0x443: v443(0x44b) = CONST 
    0x446: JUMPI v443(0x44b), v442

    Begin block 0x447
    prev=[0x43f], succ=[]
    =================================
    0x447: v447(0x0) = CONST 
    0x44a: REVERT v447(0x0), v447(0x0)

    Begin block 0x44b
    prev=[0x43f], succ=[0x92d]
    =================================
    0x44d: v44d(0xe1d5) = CONST 
    0x450: v450(0x92d) = CONST 
    0x453: JUMP v450(0x92d)

    Begin block 0x92d
    prev=[0x44b], succ=[0xe1d5]
    =================================
    0x92e: v92e(0x9) = CONST 
    0x930: v930 = SLOAD v92e(0x9)
    0x931: v931(0x10000000000000000000000000000000000000000) = CONST 
    0x948: v948 = DIV v930, v931(0x10000000000000000000000000000000000000000)
    0x949: v949(0xffffffff) = CONST 
    0x94e: v94e = AND v949(0xffffffff), v948
    0x950: JUMP v44d(0xe1d5)

    Begin block 0xe1d5
    prev=[0x92d], succ=[]
    =================================
    0xe1d6: ve1d6(0x40) = CONST 
    0xe1d9: ve1d9 = MLOAD ve1d6(0x40)
    0xe1da: ve1da(0xffffffff) = CONST 
    0xe1e1: ve1e1 = AND v94e, ve1da(0xffffffff)
    0xe1e3: MSTORE ve1d9, ve1e1
    0xe1e4: ve1e4 = MLOAD ve1d6(0x40)
    0xe1e8: ve1e8 = SUB ve1d9, ve1e4
    0xe1e9: ve1e9(0x20) = CONST 
    0xe1eb: ve1eb = ADD ve1e9(0x20), ve1e8
    0xe1ed: RETURN ve1e4, ve1eb

}

function 0x454(v454arg0) private {
    Begin block 0x454
    prev=[], succ=[0x461, 0x468]
    =================================
    0x455: v455(0x7) = CONST 
    0x457: v457 = SLOAD v455(0x7)
    0x458: v458 = TIMESTAMP 
    0x459: v459 = LT v458, v457
    0x45a: v45a = ISZERO v459
    0x45c: v45c = ISZERO v45a
    0x45d: v45d(0x468) = CONST 
    0x460: JUMPI v45d(0x468), v45c

    Begin block 0x461
    prev=[0x454], succ=[0x468]
    =================================
    0x462: v462(0x8) = CONST 
    0x464: v464 = SLOAD v462(0x8)
    0x465: v465 = TIMESTAMP 
    0x466: v466 = GT v465, v464
    0x467: v467 = ISZERO v466
    0x2900: v2900(0x468) = CONST 
    0x2920: JUMP v2900(0x468)

    Begin block 0x468
    prev=[0x454, 0x461], succ=[0x46f, 0x473]
    =================================
    0x468_0x0: v468_0 = PHI v45a, v467
    0x469: v469 = ISZERO v468_0
    0x46a: v46a = ISZERO v469
    0x46b: v46b(0x473) = CONST 
    0x46e: JUMPI v46b(0x473), v46a

    Begin block 0x46f
    prev=[0x468], succ=[]
    =================================
    0x46f: v46f(0x0) = CONST 
    0x472: REVERT v46f(0x0), v46f(0x0)

    Begin block 0x473
    prev=[0x468], succ=[0x47a, 0x47e]
    =================================
    0x474: v474 = CALLVALUE 
    0x475: v475 = ISZERO v474
    0x476: v476(0x47e) = CONST 
    0x479: JUMPI v476(0x47e), v475

    Begin block 0x47a
    prev=[0x473], succ=[]
    =================================
    0x47a: v47a(0x0) = CONST 
    0x47d: REVERT v47a(0x0), v47a(0x0)

    Begin block 0x47e
    prev=[0x473], succ=[0x4aa, 0x4e2]
    =================================
    0x47f: v47f(0x9) = CONST 
    0x481: v481 = SLOAD v47f(0x9)
    0x482: v482(0x0) = CONST 
    0x484: v484(0x10000000000000000000000000000000000000000) = CONST 
    0x49c: v49c = DIV v481, v484(0x10000000000000000000000000000000000000000)
    0x49d: v49d(0xffffffff) = CONST 
    0x4a2: v4a2 = AND v49d(0xffffffff), v49c
    0x4a3: v4a3 = GT v4a2, v482(0x0)
    0x4a5: v4a5 = ISZERO v4a3
    0x4a6: v4a6(0x4e2) = CONST 
    0x4a9: JUMPI v4a6(0x4e2), v4a5

    Begin block 0x4aa
    prev=[0x47e], succ=[0x4e2]
    =================================
    0x4ab: v4ab(0x9) = CONST 
    0x4ad: v4ad = SLOAD v4ab(0x9)
    0x4ae: v4ae = CALLER 
    0x4af: v4af(0x0) = CONST 
    0x4b3: MSTORE v4af(0x0), v4ae
    0x4b4: v4b4(0xa) = CONST 
    0x4b6: v4b6(0x20) = CONST 
    0x4b8: MSTORE v4b6(0x20), v4b4(0xa)
    0x4b9: v4b9(0x40) = CONST 
    0x4bc: v4bc = SHA3 v4af(0x0), v4b9(0x40)
    0x4bd: v4bd = SLOAD v4bc
    0x4be: v4be(0xffffffff) = CONST 
    0x4c3: v4c3(0x10000000000000000000000000000000000000000) = CONST 
    0x4db: v4db = DIV v4ad, v4c3(0x10000000000000000000000000000000000000000)
    0x4dd: v4dd = AND v4be(0xffffffff), v4db
    0x4df: v4df = AND v4be(0xffffffff), v4bd
    0x4e0: v4e0 = LT v4df, v4dd
    0x4e1: v4e1 = ISZERO v4e0
    0x3300: v3300(0x4e2) = CONST 
    0x3320: JUMP v3300(0x4e2)

    Begin block 0x4e2
    prev=[0x47e, 0x4aa], succ=[0x4e8, 0x4ec]
    =================================
    0x4e2_0x0: v4e2_0 = PHI v4a3, v4e1
    0x4e3: v4e3 = ISZERO v4e2_0
    0x4e4: v4e4(0x4ec) = CONST 
    0x4e7: JUMPI v4e4(0x4ec), v4e3

    Begin block 0x4e8
    prev=[0x4e2], succ=[]
    =================================
    0x4e8: v4e8(0x0) = CONST 
    0x4eb: REVERT v4e8(0x0), v4e8(0x0)

    Begin block 0x4ec
    prev=[0x4e2], succ=[0x507]
    =================================
    0x4ed: v4ed(0x9) = CONST 
    0x4ef: v4ef = SLOAD v4ed(0x9)
    0x4f0: v4f0(0x6) = CONST 
    0x4f2: v4f2 = SLOAD v4f0(0x6)
    0x4f3: v4f3(0x507) = CONST 
    0x4f7: v4f7(0x1) = CONST 
    0x4f9: v4f9(0xa0) = CONST 
    0x4fb: v4fb(0x2) = CONST 
    0x4fd: v4fd(0x10000000000000000000000000000000000000000) = EXP v4fb(0x2), v4f9(0xa0)
    0x4fe: v4fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4fd(0x10000000000000000000000000000000000000000), v4f7(0x1)
    0x4ff: v4ff = AND v4fe(0xffffffffffffffffffffffffffffffffffffffff), v4ef
    0x501: v501 = CALLER 
    0x503: v503(0x951) = CONST 
    0x506: CALLPRIVATE v503(0x951), v4f2, v501, v4ff, v4f3(0x507)

    Begin block 0x507
    prev=[0x4ec], succ=[]
    =================================
    0x508: v508 = CALLER 
    0x509: v509(0x0) = CONST 
    0x50d: MSTORE v509(0x0), v508
    0x50e: v50e(0xa) = CONST 
    0x510: v510(0x20) = CONST 
    0x514: MSTORE v510(0x20), v50e(0xa)
    0x515: v515(0x40) = CONST 
    0x51a: v51a = SHA3 v509(0x0), v515(0x40)
    0x51c: v51c = SLOAD v51a
    0x51d: v51d(0xffffffff) = CONST 
    0x522: v522(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000) = NOT v51d(0xffffffff)
    0x524: v524 = AND v51c, v522(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000)
    0x525: v525(0x1) = CONST 
    0x527: v527(0xffffffff) = CONST 
    0x52e: v52e = AND v527(0xffffffff), v51c
    0x52f: v52f = ADD v52e, v525(0x1)
    0x531: v531 = AND v527(0xffffffff), v52f
    0x532: v532 = OR v531, v524
    0x536: SSTORE v51a, v532
    0x537: v537(0x6) = CONST 
    0x539: v539 = SLOAD v537(0x6)
    0x53b: v53b = MLOAD v515(0x40)
    0x53e: MSTORE v53b, v539
    0x540: v540 = MLOAD v515(0x40)
    0x542: v542 = AND v532, v527(0xffffffff)
    0x545: v545(0xcce6ff7d594e7067a58df51c8588740b7c8b42537da7262add9823085de82e48) = CONST 
    0x56a: v56a = SUB v53b, v540
    0x56b: v56b = ADD v56a, v510(0x20)
    0x56d: LOG3 v540, v56b, v545(0xcce6ff7d594e7067a58df51c8588740b7c8b42537da7262add9823085de82e48), v508, v542
    0x56e: RETURNPRIVATE v454arg0

}

function 0x62f(v62farg0) private {
    Begin block 0x62f
    prev=[], succ=[0x66f, 0xe20d]
    =================================
    0x630: v630(0x0) = CONST 
    0x633: v633 = SLOAD v630(0x0)
    0x634: v634(0x40) = CONST 
    0x637: v637 = MLOAD v634(0x40)
    0x638: v638(0x20) = CONST 
    0x63a: v63a(0x2) = CONST 
    0x63c: v63c(0x1) = CONST 
    0x63f: v63f = AND v633, v63c(0x1)
    0x640: v640 = ISZERO v63f
    0x641: v641(0x100) = CONST 
    0x644: v644 = MUL v641(0x100), v640
    0x645: v645(0x0) = CONST 
    0x647: v647(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v645(0x0)
    0x648: v648 = ADD v647(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v644
    0x64b: v64b = AND v633, v648
    0x64f: v64f = DIV v64b, v63a(0x2)
    0x650: v650(0x1f) = CONST 
    0x653: v653 = ADD v64f, v650(0x1f)
    0x656: v656 = DIV v653, v638(0x20)
    0x658: v658 = MUL v638(0x20), v656
    0x65a: v65a = ADD v637, v658
    0x65c: v65c = ADD v638(0x20), v65a
    0x65f: MSTORE v634(0x40), v65c
    0x662: MSTORE v637, v64f
    0x666: v666 = ADD v637, v638(0x20)
    0x66a: v66a = ISZERO v64f
    0x66b: v66b(0xe20d) = CONST 
    0x66e: JUMPI v66b(0xe20d), v66a

    Begin block 0x66f
    prev=[0x62f], succ=[0x677, 0x68a0x62f]
    =================================
    0x670: v670(0x1f) = CONST 
    0x672: v672 = LT v670(0x1f), v64f
    0x673: v673(0x68a) = CONST 
    0x676: JUMPI v673(0x68a), v672

    Begin block 0x677
    prev=[0x66f], succ=[0xe234]
    =================================
    0x677: v677(0x100) = CONST 
    0x67c: v67c = SLOAD v630(0x0)
    0x67d: v67d = DIV v67c, v677(0x100)
    0x67e: v67e = MUL v67d, v677(0x100)
    0x680: MSTORE v666, v67e
    0x682: v682(0x20) = CONST 
    0x684: v684 = ADD v682(0x20), v666
    0x686: v686(0xe234) = CONST 
    0x689: JUMP v686(0xe234)

    Begin block 0xe234
    prev=[0x677], succ=[]
    =================================
    0xe23b: RETURNPRIVATE v62farg0, v637, v62farg0

    Begin block 0x68a0x62f
    prev=[0x66f], succ=[0x6980x62f]
    =================================
    0x68c0x62f: v62f68c = ADD v666, v64f
    0x68f0x62f: v62f68f(0x0) = CONST 
    0x6910x62f: MSTORE v62f68f(0x0), v630(0x0)
    0x6920x62f: v62f692(0x20) = CONST 
    0x6940x62f: v62f694(0x0) = CONST 
    0x6960x62f: v62f696 = SHA3 v62f694(0x0), v62f692(0x20)
    0x51000x62f: v62f5100(0x698) = CONST 
    0x51200x62f: JUMP v62f5100(0x698)

    Begin block 0x6980x62f
    prev=[0x6980x62f, 0x68a0x62f], succ=[0x6980x62f, 0x6ac0x62f]
    =================================
    0x6980x62f_0x0: v69862f_0 = PHI v666, v62f6a4
    0x6980x62f_0x1: v69862f_1 = PHI v62f696, v62f6a0
    0x69a0x62f: v62f69a = SLOAD v69862f_1
    0x69c0x62f: MSTORE v69862f_0, v62f69a
    0x69e0x62f: v62f69e(0x1) = CONST 
    0x6a00x62f: v62f6a0 = ADD v62f69e(0x1), v69862f_1
    0x6a20x62f: v62f6a2(0x20) = CONST 
    0x6a40x62f: v62f6a4 = ADD v62f6a2(0x20), v69862f_0
    0x6a70x62f: v62f6a7 = GT v62f68c, v62f6a4
    0x6a80x62f: v62f6a8(0x698) = CONST 
    0x6ab0x62f: JUMPI v62f6a8(0x698), v62f6a7

    Begin block 0x6ac0x62f
    prev=[0x6980x62f], succ=[0xe2a90x62f]
    =================================
    0x6ae0x62f: v62f6ae = SUB v62f6a4, v62f68c
    0x6af0x62f: v62f6af(0x1f) = CONST 
    0x6b10x62f: v62f6b1 = AND v62f6af(0x1f), v62f6ae
    0x6b30x62f: v62f6b3 = ADD v62f68c, v62f6b1
    0x5b000x62f: v62f5b00(0xe2a9) = CONST 
    0x5b200x62f: JUMP v62f5b00(0xe2a9)

    Begin block 0xe2a90x62f
    prev=[0x6ac0x62f], succ=[]
    =================================
    0xe2b00x62f: RETURNPRIVATE v62farg0, v637, v62farg0

    Begin block 0xe20d
    prev=[0x62f], succ=[]
    =================================
    0xe214: RETURNPRIVATE v62farg0, v637, v62farg0

}

function 0x84c(v84carg0) private {
    Begin block 0x84c
    prev=[], succ=[0x88b, 0xe25b]
    =================================
    0x84d: v84d(0x1) = CONST 
    0x850: v850 = SLOAD v84d(0x1)
    0x851: v851(0x40) = CONST 
    0x854: v854 = MLOAD v851(0x40)
    0x855: v855(0x20) = CONST 
    0x857: v857(0x2) = CONST 
    0x85b: v85b = AND v84d(0x1), v850
    0x85c: v85c = ISZERO v85b
    0x85d: v85d(0x100) = CONST 
    0x860: v860 = MUL v85d(0x100), v85c
    0x861: v861(0x0) = CONST 
    0x863: v863(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v861(0x0)
    0x864: v864 = ADD v863(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v860
    0x867: v867 = AND v850, v864
    0x86b: v86b = DIV v867, v857(0x2)
    0x86c: v86c(0x1f) = CONST 
    0x86f: v86f = ADD v86b, v86c(0x1f)
    0x872: v872 = DIV v86f, v855(0x20)
    0x874: v874 = MUL v855(0x20), v872
    0x876: v876 = ADD v854, v874
    0x878: v878 = ADD v855(0x20), v876
    0x87b: MSTORE v851(0x40), v878
    0x87e: MSTORE v854, v86b
    0x882: v882 = ADD v854, v855(0x20)
    0x886: v886 = ISZERO v86b
    0x887: v887(0xe25b) = CONST 
    0x88a: JUMPI v887(0xe25b), v886

    Begin block 0x88b
    prev=[0x84c], succ=[0x893, 0x68a0x84c]
    =================================
    0x88c: v88c(0x1f) = CONST 
    0x88e: v88e = LT v88c(0x1f), v86b
    0x88f: v88f(0x68a) = CONST 
    0x892: JUMPI v88f(0x68a), v88e

    Begin block 0x893
    prev=[0x88b], succ=[0xe282]
    =================================
    0x893: v893(0x100) = CONST 
    0x898: v898 = SLOAD v84d(0x1)
    0x899: v899 = DIV v898, v893(0x100)
    0x89a: v89a = MUL v899, v893(0x100)
    0x89c: MSTORE v882, v89a
    0x89e: v89e(0x20) = CONST 
    0x8a0: v8a0 = ADD v89e(0x20), v882
    0x8a2: v8a2(0xe282) = CONST 
    0x8a5: JUMP v8a2(0xe282)

    Begin block 0xe282
    prev=[0x893], succ=[]
    =================================
    0xe289: RETURNPRIVATE v84carg0, v854, v84carg0

    Begin block 0x68a0x84c
    prev=[0x88b], succ=[0x6980x84c]
    =================================
    0x68c0x84c: v84c68c = ADD v882, v86b
    0x68f0x84c: v84c68f(0x0) = CONST 
    0x6910x84c: MSTORE v84c68f(0x0), v84d(0x1)
    0x6920x84c: v84c692(0x20) = CONST 
    0x6940x84c: v84c694(0x0) = CONST 
    0x6960x84c: v84c696 = SHA3 v84c694(0x0), v84c692(0x20)
    0x51000x84c: v84c5100(0x698) = CONST 
    0x51200x84c: JUMP v84c5100(0x698)

    Begin block 0x6980x84c
    prev=[0x6980x84c, 0x68a0x84c], succ=[0x6980x84c, 0x6ac0x84c]
    =================================
    0x6980x84c_0x0: v69884c_0 = PHI v882, v84c6a4
    0x6980x84c_0x1: v69884c_1 = PHI v84c6a0, v84c696
    0x69a0x84c: v84c69a = SLOAD v69884c_1
    0x69c0x84c: MSTORE v69884c_0, v84c69a
    0x69e0x84c: v84c69e(0x1) = CONST 
    0x6a00x84c: v84c6a0 = ADD v84c69e(0x1), v69884c_1
    0x6a20x84c: v84c6a2(0x20) = CONST 
    0x6a40x84c: v84c6a4 = ADD v84c6a2(0x20), v69884c_0
    0x6a70x84c: v84c6a7 = GT v84c68c, v84c6a4
    0x6a80x84c: v84c6a8(0x698) = CONST 
    0x6ab0x84c: JUMPI v84c6a8(0x698), v84c6a7

    Begin block 0x6ac0x84c
    prev=[0x6980x84c], succ=[0xe2a90x84c]
    =================================
    0x6ae0x84c: v84c6ae = SUB v84c6a4, v84c68c
    0x6af0x84c: v84c6af(0x1f) = CONST 
    0x6b10x84c: v84c6b1 = AND v84c6af(0x1f), v84c6ae
    0x6b30x84c: v84c6b3 = ADD v84c68c, v84c6b1
    0x5b000x84c: v84c5b00(0xe2a9) = CONST 
    0x5b200x84c: JUMP v84c5b00(0xe2a9)

    Begin block 0xe2a90x84c
    prev=[0x6ac0x84c], succ=[]
    =================================
    0xe2b00x84c: RETURNPRIVATE v84carg0, v854, v84carg0

    Begin block 0xe25b
    prev=[0x84c], succ=[]
    =================================
    0xe262: RETURNPRIVATE v84carg0, v854, v84carg0

}

function 0x951(v951arg0, v951arg1, v951arg2, v951arg3) private {
    Begin block 0x951
    prev=[], succ=[0x964, 0x968]
    =================================
    0x952: v952(0x0) = CONST 
    0x954: v954(0x1) = CONST 
    0x956: v956(0xa0) = CONST 
    0x958: v958(0x2) = CONST 
    0x95a: v95a(0x10000000000000000000000000000000000000000) = EXP v958(0x2), v956(0xa0)
    0x95b: v95b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95a(0x10000000000000000000000000000000000000000), v954(0x1)
    0x95d: v95d = AND v951arg1, v95b(0xffffffffffffffffffffffffffffffffffffffff)
    0x95e: v95e = ISZERO v95d
    0x95f: v95f = ISZERO v95e
    0x960: v960(0x968) = CONST 
    0x963: JUMPI v960(0x968), v95f

    Begin block 0x964
    prev=[0x951], succ=[]
    =================================
    0x964: v964(0x0) = CONST 
    0x967: REVERT v964(0x0), v964(0x0)

    Begin block 0x968
    prev=[0x951], succ=[0x989, 0x98d]
    =================================
    0x969: v969(0x1) = CONST 
    0x96b: v96b(0xa0) = CONST 
    0x96d: v96d(0x2) = CONST 
    0x96f: v96f(0x10000000000000000000000000000000000000000) = EXP v96d(0x2), v96b(0xa0)
    0x970: v970(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96f(0x10000000000000000000000000000000000000000), v969(0x1)
    0x972: v972 = AND v951arg2, v970(0xffffffffffffffffffffffffffffffffffffffff)
    0x973: v973(0x0) = CONST 
    0x977: MSTORE v973(0x0), v972
    0x978: v978(0x4) = CONST 
    0x97a: v97a(0x20) = CONST 
    0x97c: MSTORE v97a(0x20), v978(0x4)
    0x97d: v97d(0x40) = CONST 
    0x980: v980 = SHA3 v973(0x0), v97d(0x40)
    0x981: v981 = SLOAD v980
    0x983: v983 = GT v951arg0, v981
    0x984: v984 = ISZERO v983
    0x985: v985(0x98d) = CONST 
    0x988: JUMPI v985(0x98d), v984

    Begin block 0x989
    prev=[0x968], succ=[]
    =================================
    0x989: v989(0x0) = CONST 
    0x98c: REVERT v989(0x0), v989(0x0)

    Begin block 0x98d
    prev=[0x968], succ=[0x9af, 0x9b3]
    =================================
    0x98e: v98e(0x1) = CONST 
    0x990: v990(0xa0) = CONST 
    0x992: v992(0x2) = CONST 
    0x994: v994(0x10000000000000000000000000000000000000000) = EXP v992(0x2), v990(0xa0)
    0x995: v995(0xffffffffffffffffffffffffffffffffffffffff) = SUB v994(0x10000000000000000000000000000000000000000), v98e(0x1)
    0x997: v997 = AND v951arg1, v995(0xffffffffffffffffffffffffffffffffffffffff)
    0x998: v998(0x0) = CONST 
    0x99c: MSTORE v998(0x0), v997
    0x99d: v99d(0x4) = CONST 
    0x99f: v99f(0x20) = CONST 
    0x9a1: MSTORE v99f(0x20), v99d(0x4)
    0x9a2: v9a2(0x40) = CONST 
    0x9a5: v9a5 = SHA3 v998(0x0), v9a2(0x40)
    0x9a6: v9a6 = SLOAD v9a5
    0x9a9: v9a9 = ADD v9a6, v951arg0
    0x9aa: v9aa = GT v9a9, v9a6
    0x9ab: v9ab(0x9b3) = CONST 
    0x9ae: JUMPI v9ab(0x9b3), v9aa

    Begin block 0x9af
    prev=[0x98d], succ=[]
    =================================
    0x9af: v9af(0x0) = CONST 
    0x9b2: REVERT v9af(0x0), v9af(0x0)

    Begin block 0x9b3
    prev=[0x98d], succ=[0x9f3, 0x9f4]
    =================================
    0x9b5: v9b5(0x1) = CONST 
    0x9b7: v9b7(0xa0) = CONST 
    0x9b9: v9b9(0x2) = CONST 
    0x9bb: v9bb(0x10000000000000000000000000000000000000000) = EXP v9b9(0x2), v9b7(0xa0)
    0x9bc: v9bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9bb(0x10000000000000000000000000000000000000000), v9b5(0x1)
    0x9bf: v9bf = AND v9bc(0xffffffffffffffffffffffffffffffffffffffff), v951arg1
    0x9c0: v9c0(0x0) = CONST 
    0x9c4: MSTORE v9c0(0x0), v9bf
    0x9c5: v9c5(0x4) = CONST 
    0x9c7: v9c7(0x20) = CONST 
    0x9c9: MSTORE v9c7(0x20), v9c5(0x4)
    0x9ca: v9ca(0x40) = CONST 
    0x9ce: v9ce = SHA3 v9c0(0x0), v9ca(0x40)
    0x9d0: v9d0 = SLOAD v9ce
    0x9d3: v9d3 = AND v951arg2, v9bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d5: MSTORE v9c0(0x0), v9d3
    0x9d7: v9d7 = SHA3 v9c0(0x0), v9ca(0x40)
    0x9d9: v9d9 = SLOAD v9d7
    0x9dc: v9dc = SUB v9d9, v951arg0
    0x9de: SSTORE v9d7, v9dc
    0x9e0: v9e0 = SLOAD v9ce
    0x9e2: v9e2 = ADD v951arg0, v9e0
    0x9e6: SSTORE v9ce, v9e2
    0x9e8: v9e8 = SLOAD v9d7
    0x9ea: v9ea = ADD v9d0, v9d9
    0x9ec: v9ec = ADD v9e8, v9e2
    0x9ee: v9ee = EQ v9ea, v9ec
    0x9ef: v9ef(0x9f4) = CONST 
    0x9f2: JUMPI v9ef(0x9f4), v9ee

    Begin block 0x9f3
    prev=[0x9b3], succ=[]
    =================================
    0x9f3: THROW 

    Begin block 0x9f4
    prev=[0x9b3], succ=[]
    =================================
    0x9f6: v9f6(0x1) = CONST 
    0x9f8: v9f8(0xa0) = CONST 
    0x9fa: v9fa(0x2) = CONST 
    0x9fc: v9fc(0x10000000000000000000000000000000000000000) = EXP v9fa(0x2), v9f8(0xa0)
    0x9fd: v9fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9fc(0x10000000000000000000000000000000000000000), v9f6(0x1)
    0x9fe: v9fe = AND v9fd(0xffffffffffffffffffffffffffffffffffffffff), v951arg1
    0xa00: va00(0x1) = CONST 
    0xa02: va02(0xa0) = CONST 
    0xa04: va04(0x2) = CONST 
    0xa06: va06(0x10000000000000000000000000000000000000000) = EXP va04(0x2), va02(0xa0)
    0xa07: va07(0xffffffffffffffffffffffffffffffffffffffff) = SUB va06(0x10000000000000000000000000000000000000000), va00(0x1)
    0xa08: va08 = AND va07(0xffffffffffffffffffffffffffffffffffffffff), v951arg2
    0xa09: va09(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa2b: va2b(0x40) = CONST 
    0xa2d: va2d = MLOAD va2b(0x40)
    0xa31: MSTORE va2d, v951arg0
    0xa32: va32(0x20) = CONST 
    0xa34: va34 = ADD va32(0x20), va2d
    0xa38: va38(0x40) = CONST 
    0xa3a: va3a = MLOAD va38(0x40)
    0xa3d: va3d = SUB va34, va3a
    0xa3f: LOG3 va3a, va3d, va09(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va08, v9fe
    0xa44: RETURNPRIVATE v951arg3

}

