// ---- Gigahorse recovered facts ----
// Contract: b04_contract_195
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
    prev=[], succ=[0xd, 0x2b658]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1c658: v1c658(0x2b658) = CONST 
    0x1c678: JUMPI v1c658(0x2b658), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2ca58]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x1d058: v1d058(0x2ca58) = CONST 
    0x1d078: JUMPI v1d058(0x2ca58), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2d458]
    =================================
    0x41: v41(0x7cc6051) = CONST 
    0x46: v46 = EQ v41(0x7cc6051), v34
    0x1da58: v1da58(0x2d458) = CONST 
    0x1da78: JUMPI v1da58(0x2d458), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2de58]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x1e458: v1e458(0x2de58) = CONST 
    0x1e478: JUMPI v1e458(0x2de58), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2e858]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x1ee58: v1ee58(0x2e858) = CONST 
    0x1ee78: JUMPI v1ee58(0x2e858), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2f258]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x1f858: v1f858(0x2f258) = CONST 
    0x1f878: JUMPI v1f858(0x2f258), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2fc58]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x20258: v20258(0x2fc58) = CONST 
    0x20278: JUMPI v20258(0x2fc58), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x30658]
    =================================
    0x78: v78(0x3884d635) = CONST 
    0x7d: v7d = EQ v78(0x3884d635), v34
    0x20c58: v20c58(0x30658) = CONST 
    0x20c78: JUMPI v20c58(0x30658), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x31058]
    =================================
    0x83: v83(0x3ccfd60b) = CONST 
    0x88: v88 = EQ v83(0x3ccfd60b), v34
    0x21658: v21658(0x31058) = CONST 
    0x21678: JUMPI v21658(0x31058), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2c058]
    =================================
    0x8e: v8e(0x5d452201) = CONST 
    0x93: v93 = EQ v8e(0x5d452201), v34
    0x22058: v22058(0x2c058) = CONST 
    0x22078: JUMPI v22058(0x2c058), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x31a58]
    =================================
    0x99: v99(0x70a08231) = CONST 
    0x9e: v9e = EQ v99(0x70a08231), v34
    0x22a58: v22a58(0x31a58) = CONST 
    0x22a78: JUMPI v22a58(0x31a58), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x32458]
    =================================
    0xa4: va4(0x7d720296) = CONST 
    0xa9: va9 = EQ va4(0x7d720296), v34
    0x23458: v23458(0x32458) = CONST 
    0x23478: JUMPI v23458(0x32458), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x32e58]
    =================================
    0xaf: vaf(0x95d89b41) = CONST 
    0xb4: vb4 = EQ vaf(0x95d89b41), v34
    0x23e58: v23e58(0x32e58) = CONST 
    0x23e78: JUMPI v23e58(0x32e58), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x33858]
    =================================
    0xba: vba(0xa2ebb20b) = CONST 
    0xbf: vbf = EQ vba(0xa2ebb20b), v34
    0x24858: v24858(0x33858) = CONST 
    0x24878: JUMPI v24858(0x33858), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x34258]
    =================================
    0xc5: vc5(0xa3fe1ade) = CONST 
    0xca: vca = EQ vc5(0xa3fe1ade), v34
    0x25258: v25258(0x34258) = CONST 
    0x25278: JUMPI v25258(0x34258), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x34c58]
    =================================
    0xd0: vd0(0xa9059cbb) = CONST 
    0xd5: vd5 = EQ vd0(0xa9059cbb), v34
    0x25c58: v25c58(0x34c58) = CONST 
    0x25c78: JUMPI v25c58(0x34c58), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x35658]
    =================================
    0xdb: vdb(0xb0f85a10) = CONST 
    0xe0: ve0 = EQ vdb(0xb0f85a10), v34
    0x26658: v26658(0x35658) = CONST 
    0x26678: JUMPI v26658(0x35658), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x36058]
    =================================
    0xe6: ve6(0xb3b8c620) = CONST 
    0xeb: veb = EQ ve6(0xb3b8c620), v34
    0x27058: v27058(0x36058) = CONST 
    0x27078: JUMPI v27058(0x36058), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x36a58]
    =================================
    0xf1: vf1(0xd211fe86) = CONST 
    0xf6: vf6 = EQ vf1(0xd211fe86), v34
    0x27a58: v27a58(0x36a58) = CONST 
    0x27a78: JUMPI v27a58(0x36a58), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x37458]
    =================================
    0xfc: vfc(0xdd62ed3e) = CONST 
    0x101: v101 = EQ vfc(0xdd62ed3e), v34
    0x28458: v28458(0x37458) = CONST 
    0x28478: JUMPI v28458(0x37458), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x37e58]
    =================================
    0x107: v107(0xde28fc1d) = CONST 
    0x10c: v10c = EQ v107(0xde28fc1d), v34
    0x28e58: v28e58(0x37e58) = CONST 
    0x28e78: JUMPI v28e58(0x37e58), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x38858]
    =================================
    0x112: v112(0xe6136d84) = CONST 
    0x117: v117 = EQ v112(0xe6136d84), v34
    0x29858: v29858(0x38858) = CONST 
    0x29878: JUMPI v29858(0x38858), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x39258]
    =================================
    0x11d: v11d(0xe67ad254) = CONST 
    0x122: v122 = EQ v11d(0xe67ad254), v34
    0x2a258: v2a258(0x39258) = CONST 
    0x2a278: JUMPI v2a258(0x39258), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x2b658, 0x39c58]
    =================================
    0x128: v128(0xe779a8cf) = CONST 
    0x12d: v12d = EQ v128(0xe779a8cf), v34
    0x2ac58: v2ac58(0x39c58) = CONST 
    0x2ac78: JUMPI v2ac58(0x39c58), v12d

    Begin block 0x2b658
    prev=[0x0, 0x127], succ=[]
    =================================
    0x2b678: v2b678(0x132) = CONST 
    0x2b698: CALLPRIVATE v2b678(0x132)

    Begin block 0x39c58
    prev=[0x127], succ=[]
    =================================
    0x39c78: v39c78(0x419) = CONST 
    0x39c98: CALLPRIVATE v39c78(0x419)

    Begin block 0x39258
    prev=[0x11c], succ=[]
    =================================
    0x39278: v39278(0x406) = CONST 
    0x39298: CALLPRIVATE v39278(0x406)

    Begin block 0x38858
    prev=[0x111], succ=[]
    =================================
    0x38878: v38878(0x3f3) = CONST 
    0x38898: CALLPRIVATE v38878(0x3f3)

    Begin block 0x37e58
    prev=[0x106], succ=[]
    =================================
    0x37e78: v37e78(0x3e0) = CONST 
    0x37e98: CALLPRIVATE v37e78(0x3e0)

    Begin block 0x37458
    prev=[0xfb], succ=[]
    =================================
    0x37478: v37478(0x3bb) = CONST 
    0x37498: CALLPRIVATE v37478(0x3bb)

    Begin block 0x36a58
    prev=[0xf0], succ=[]
    =================================
    0x36a78: v36a78(0x3a8) = CONST 
    0x36a98: CALLPRIVATE v36a78(0x3a8)

    Begin block 0x36058
    prev=[0xe5], succ=[]
    =================================
    0x36078: v36078(0x395) = CONST 
    0x36098: CALLPRIVATE v36078(0x395)

    Begin block 0x35658
    prev=[0xda], succ=[]
    =================================
    0x35678: v35678(0x382) = CONST 
    0x35698: CALLPRIVATE v35678(0x382)

    Begin block 0x34c58
    prev=[0xcf], succ=[]
    =================================
    0x34c78: v34c78(0x360) = CONST 
    0x34c98: CALLPRIVATE v34c78(0x360)

    Begin block 0x34258
    prev=[0xc4], succ=[]
    =================================
    0x34278: v34278(0x328) = CONST 
    0x34298: CALLPRIVATE v34278(0x328)

    Begin block 0x33858
    prev=[0xb9], succ=[]
    =================================
    0x33878: v33878(0x315) = CONST 
    0x33898: CALLPRIVATE v33878(0x315)

    Begin block 0x32e58
    prev=[0xae], succ=[]
    =================================
    0x32e78: v32e78(0x302) = CONST 
    0x32e98: CALLPRIVATE v32e78(0x302)

    Begin block 0x32458
    prev=[0xa3], succ=[]
    =================================
    0x32478: v32478(0x2d3) = CONST 
    0x32498: CALLPRIVATE v32478(0x2d3)

    Begin block 0x31a58
    prev=[0x98], succ=[]
    =================================
    0x31a78: v31a78(0x2b4) = CONST 
    0x31a98: CALLPRIVATE v31a78(0x2b4)

    Begin block 0x2c058
    prev=[0x8d], succ=[]
    =================================
    0x2c078: v2c078(0x146) = CONST 
    0x2c098: CALLPRIVATE v2c078(0x146)

    Begin block 0x31058
    prev=[0x82], succ=[]
    =================================
    0x31078: v31078(0x2a1) = CONST 
    0x31098: CALLPRIVATE v31078(0x2a1)

    Begin block 0x30658
    prev=[0x77], succ=[]
    =================================
    0x30678: v30678(0x299) = CONST 
    0x30698: CALLPRIVATE v30678(0x299)

    Begin block 0x2fc58
    prev=[0x6c], succ=[]
    =================================
    0x2fc78: v2fc78(0x270) = CONST 
    0x2fc98: CALLPRIVATE v2fc78(0x270)

    Begin block 0x2f258
    prev=[0x61], succ=[]
    =================================
    0x2f278: v2f278(0x248) = CONST 
    0x2f298: CALLPRIVATE v2f278(0x248)

    Begin block 0x2e858
    prev=[0x56], succ=[]
    =================================
    0x2e878: v2e878(0x235) = CONST 
    0x2e898: CALLPRIVATE v2e878(0x235)

    Begin block 0x2de58
    prev=[0x4b], succ=[]
    =================================
    0x2de78: v2de78(0x1ff) = CONST 
    0x2de98: CALLPRIVATE v2de78(0x1ff)

    Begin block 0x2d458
    prev=[0x40], succ=[]
    =================================
    0x2d478: v2d478(0x1da) = CONST 
    0x2d498: CALLPRIVATE v2d478(0x1da)

    Begin block 0x2ca58
    prev=[0xd], succ=[]
    =================================
    0x2ca78: v2ca78(0x150) = CONST 
    0x2ca98: CALLPRIVATE v2ca78(0x150)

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
    0x13d: v13d(0x42c) = CONST 
    0x140: CALLPRIVATE v13d(0x42c), v13a(0x141)

    Begin block 0x141
    prev=[0x13a], succ=[0xb694]
    =================================
    0x142: v142(0xb694) = CONST 
    0x145: JUMP v142(0xb694)

    Begin block 0xb694
    prev=[0x141], succ=[]
    =================================
    0xb695: STOP 

}

function ico()() public {
    Begin block 0x146
    prev=[], succ=[0x559]
    =================================
    0x147: v147(0xb6b5) = CONST 
    0x14a: v14a(0x559) = CONST 
    0x14d: JUMP v14a(0x559)

    Begin block 0x559
    prev=[0x146], succ=[0x568, 0x56f]
    =================================
    0x55a: v55a(0x0) = CONST 
    0x55c: v55c(0xc) = CONST 
    0x55e: v55e = SLOAD v55c(0xc)
    0x55f: v55f = TIMESTAMP 
    0x560: v560 = LT v55f, v55e
    0x561: v561 = ISZERO v560
    0x563: v563 = ISZERO v561
    0x564: v564(0x56f) = CONST 
    0x567: JUMPI v564(0x56f), v563

    Begin block 0x568
    prev=[0x559], succ=[0x56f]
    =================================
    0x569: v569(0xd) = CONST 
    0x56b: v56b = SLOAD v569(0xd)
    0x56c: v56c = TIMESTAMP 
    0x56d: v56d = GT v56c, v56b
    0x56e: v56e = ISZERO v56d
    0x3d1a: v3d1a(0x56f) = CONST 
    0x3d3a: JUMP v3d1a(0x56f)

    Begin block 0x56f
    prev=[0x559, 0x568], succ=[0x576, 0x57a]
    =================================
    0x56f_0x0: v56f_0 = PHI v561, v56e
    0x570: v570 = ISZERO v56f_0
    0x571: v571 = ISZERO v570
    0x572: v572(0x57a) = CONST 
    0x575: JUMPI v572(0x57a), v571

    Begin block 0x576
    prev=[0x56f], succ=[]
    =================================
    0x576: v576(0x0) = CONST 
    0x579: REVERT v576(0x0), v576(0x0)

    Begin block 0x57a
    prev=[0x56f], succ=[0x5a0, 0x5bf]
    =================================
    0x57b: v57b(0x2) = CONST 
    0x57d: v57d = SLOAD v57b(0x2)
    0x57e: v57e(0xb) = CONST 
    0x580: v580 = SLOAD v57e(0xb)
    0x581: v581(0xde0b6b3a7640000) = CONST 
    0x58b: v58b(0xff) = CONST 
    0x58d: v58d = AND v58b(0xff), v57d
    0x58e: v58e(0xa) = CONST 
    0x590: v590 = EXP v58e(0xa), v58d
    0x591: v591 = CALLVALUE 
    0x594: v594 = MUL v580, v591
    0x595: v595 = MUL v594, v590
    0x596: v596 = DIV v595, v581(0xde0b6b3a7640000)
    0x59a: v59a = ISZERO v596
    0x59c: v59c(0x5bf) = CONST 
    0x59f: JUMPI v59c(0x5bf), v59a

    Begin block 0x5a0
    prev=[0x57a], succ=[0x5bf]
    =================================
    0x5a1: v5a1(0xe) = CONST 
    0x5a3: v5a3 = SLOAD v5a1(0xe)
    0x5a4: v5a4(0x1) = CONST 
    0x5a6: v5a6(0xa0) = CONST 
    0x5a8: v5a8(0x2) = CONST 
    0x5aa: v5aa(0x10000000000000000000000000000000000000000) = EXP v5a8(0x2), v5a6(0xa0)
    0x5ab: v5ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5aa(0x10000000000000000000000000000000000000000), v5a4(0x1)
    0x5ac: v5ac = AND v5ab(0xffffffffffffffffffffffffffffffffffffffff), v5a3
    0x5ad: v5ad(0x0) = CONST 
    0x5b1: MSTORE v5ad(0x0), v5ac
    0x5b2: v5b2(0x4) = CONST 
    0x5b4: v5b4(0x20) = CONST 
    0x5b6: MSTORE v5b4(0x20), v5b2(0x4)
    0x5b7: v5b7(0x40) = CONST 
    0x5ba: v5ba = SHA3 v5ad(0x0), v5b7(0x40)
    0x5bb: v5bb = SLOAD v5ba
    0x5be: v5be = LT v5bb, v596
    0x471a: v471a(0x5bf) = CONST 
    0x473a: JUMP v471a(0x5bf)

    Begin block 0x5bf
    prev=[0x57a, 0x5a0], succ=[0x5c5, 0x5c9]
    =================================
    0x5bf_0x0: v5bf_0 = PHI v59a, v5be
    0x5c0: v5c0 = ISZERO v5bf_0
    0x5c1: v5c1(0x5c9) = CONST 
    0x5c4: JUMPI v5c1(0x5c9), v5c0

    Begin block 0x5c5
    prev=[0x5bf], succ=[]
    =================================
    0x5c5: v5c5(0x0) = CONST 
    0x5c8: REVERT v5c5(0x0), v5c5(0x0)

    Begin block 0x5c9
    prev=[0x5bf], succ=[0x5e0]
    =================================
    0x5ca: v5ca(0xe) = CONST 
    0x5cc: v5cc = SLOAD v5ca(0xe)
    0x5cd: v5cd(0x5e0) = CONST 
    0x5d1: v5d1(0x1) = CONST 
    0x5d3: v5d3(0xa0) = CONST 
    0x5d5: v5d5(0x2) = CONST 
    0x5d7: v5d7(0x10000000000000000000000000000000000000000) = EXP v5d5(0x2), v5d3(0xa0)
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d7(0x10000000000000000000000000000000000000000), v5d1(0x1)
    0x5d9: v5d9 = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5cc
    0x5da: v5da = CALLER 
    0x5dc: v5dc(0x96d) = CONST 
    0x5df: CALLPRIVATE v5dc(0x96d), v596, v5da, v5d9, v5cd(0x5e0)

    Begin block 0x5e0
    prev=[0x5c9], succ=[0xb6b5]
    =================================
    0x5e1: v5e1 = CALLVALUE 
    0x5e2: v5e2 = CALLER 
    0x5e3: v5e3(0x1) = CONST 
    0x5e5: v5e5(0xa0) = CONST 
    0x5e7: v5e7(0x2) = CONST 
    0x5e9: v5e9(0x10000000000000000000000000000000000000000) = EXP v5e7(0x2), v5e5(0xa0)
    0x5ea: v5ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e9(0x10000000000000000000000000000000000000000), v5e3(0x1)
    0x5eb: v5eb = AND v5ea(0xffffffffffffffffffffffffffffffffffffffff), v5e2
    0x5ec: v5ec(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0) = CONST 
    0x60e: v60e(0x40) = CONST 
    0x610: v610 = MLOAD v60e(0x40)
    0x613: MSTORE v610, v596
    0x614: v614(0x20) = CONST 
    0x616: v616 = ADD v614(0x20), v610
    0x617: v617(0x40) = CONST 
    0x619: v619 = MLOAD v617(0x40)
    0x61c: v61c = SUB v616, v619
    0x61e: LOG3 v619, v61c, v5ec(0x4a987bc3d04b32db133ad9a3c7c0d8ecc441eb56f45a62b92c38384c095e7ac0), v5eb, v5e1
    0x620: JUMP v147(0xb6b5)

    Begin block 0xb6b5
    prev=[0x5e0], succ=[]
    =================================
    0xb6b6: STOP 

}

function name()() public {
    Begin block 0x150
    prev=[], succ=[0x157, 0x15b]
    =================================
    0x151: v151 = CALLVALUE 
    0x152: v152 = ISZERO v151
    0x153: v153(0x15b) = CONST 
    0x156: JUMPI v153(0x15b), v152

    Begin block 0x157
    prev=[0x150], succ=[]
    =================================
    0x157: v157(0x0) = CONST 
    0x15a: REVERT v157(0x0), v157(0x0)

    Begin block 0x15b
    prev=[0x150], succ=[0xb6d6]
    =================================
    0x15c: v15c(0xb6d6) = CONST 
    0x15f: v15f(0x621) = CONST 
    0x162: v162_0, v162_1 = CALLPRIVATE v15f(0x621), v15c(0xb6d6)

    Begin block 0xb6d6
    prev=[0x15b], succ=[0x1870x150]
    =================================
    0xb6d7: vb6d7(0x40) = CONST 
    0xb6d9: vb6d9 = MLOAD vb6d7(0x40)
    0xb6da: vb6da(0x20) = CONST 
    0xb6de: MSTORE vb6d9, vb6da(0x20)
    0xb6e2: vb6e2 = ADD vb6d9, vb6da(0x20)
    0xb6e6: vb6e6 = MLOAD v162_0
    0xb6e8: MSTORE vb6e2, vb6e6
    0xb6e9: vb6e9(0x20) = CONST 
    0xb6eb: vb6eb = ADD vb6e9(0x20), vb6e2
    0xb6ef: vb6ef = MLOAD v162_0
    0xb6f1: vb6f1(0x20) = CONST 
    0xb6f3: vb6f3 = ADD vb6f1(0x20), v162_0
    0xb6f8: vb6f8(0x0) = CONST 
    0xca8d: vca8d(0x187) = CONST 
    0xcaad: JUMP vca8d(0x187)

    Begin block 0x1870x150
    prev=[0xb6d6, 0x1900x150], succ=[0x1900x150, 0x19f0x150]
    =================================
    0x1870x150_0x0: v187150_0 = PHI vb6f8(0x0), v15019a
    0x18a0x150: v15018a = LT v187150_0, vb6ef
    0x18b0x150: v15018b = ISZERO v15018a
    0x18c0x150: v15018c(0x19f) = CONST 
    0x18f0x150: JUMPI v15018c(0x19f), v15018b

    Begin block 0x1900x150
    prev=[0x1870x150], succ=[0x1870x150]
    =================================
    0x1900x150_0x0: v190150_0 = PHI vb6f8(0x0), v15019a
    0x1920x150: v150192 = ADD vb6f3, v190150_0
    0x1930x150: v150193 = MLOAD v150192
    0x1960x150: v150196 = ADD v190150_0, vb6eb
    0x1970x150: MSTORE v150196, v150193
    0x1980x150: v150198(0x20) = CONST 
    0x19a0x150: v15019a = ADD v150198(0x20), v190150_0
    0x19b0x150: v15019b(0x187) = CONST 
    0x19e0x150: JUMP v15019b(0x187)

    Begin block 0x19f0x150
    prev=[0x1870x150], succ=[0x1cc0x150, 0x1b30x150]
    =================================
    0x1a80x150: v1501a8 = ADD vb6ef, vb6eb
    0x1aa0x150: v1501aa(0x1f) = CONST 
    0x1ac0x150: v1501ac = AND v1501aa(0x1f), vb6ef
    0x1ae0x150: v1501ae = ISZERO v1501ac
    0x1af0x150: v1501af(0x1cc) = CONST 
    0x1b20x150: JUMPI v1501af(0x1cc), v1501ae

    Begin block 0x1cc0x150
    prev=[0x19f0x150, 0x1b30x150], succ=[]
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
    0x1f1a0x150: v1501f1a(0x1cc) = CONST 
    0x1f3a0x150: JUMP v1501f1a(0x1cc)

}

function airAmount()() public {
    Begin block 0x1da
    prev=[], succ=[0x1e1, 0x1e5]
    =================================
    0x1db: v1db = CALLVALUE 
    0x1dc: v1dc = ISZERO v1db
    0x1dd: v1dd(0x1e5) = CONST 
    0x1e0: JUMPI v1dd(0x1e5), v1dc

    Begin block 0x1e1
    prev=[0x1da], succ=[]
    =================================
    0x1e1: v1e1(0x0) = CONST 
    0x1e4: REVERT v1e1(0x0), v1e1(0x0)

    Begin block 0x1e5
    prev=[0x1da], succ=[0x6bf]
    =================================
    0x1e6: v1e6(0xcacd) = CONST 
    0x1e9: v1e9(0x6bf) = CONST 
    0x1ec: JUMP v1e9(0x6bf)

    Begin block 0x6bf
    prev=[0x1e5], succ=[0xcacd]
    =================================
    0x6c0: v6c0(0x6) = CONST 
    0x6c2: v6c2 = SLOAD v6c0(0x6)
    0x6c4: JUMP v1e6(0xcacd)

    Begin block 0xcacd
    prev=[0x6bf], succ=[]
    =================================
    0xcace: vcace(0x40) = CONST 
    0xcad0: vcad0 = MLOAD vcace(0x40)
    0xcad3: MSTORE vcad0, v6c2
    0xcad4: vcad4(0x20) = CONST 
    0xcad6: vcad6 = ADD vcad4(0x20), vcad0
    0xcad7: vcad7(0x40) = CONST 
    0xcad9: vcad9 = MLOAD vcad7(0x40)
    0xcadc: vcadc = SUB vcad6, vcad9
    0xcade: RETURN vcad9, vcadc

}

function approve(address,uint256)() public {
    Begin block 0x1ff
    prev=[], succ=[0x206, 0x20a]
    =================================
    0x200: v200 = CALLVALUE 
    0x201: v201 = ISZERO v200
    0x202: v202(0x20a) = CONST 
    0x205: JUMPI v202(0x20a), v201

    Begin block 0x206
    prev=[0x1ff], succ=[]
    =================================
    0x206: v206(0x0) = CONST 
    0x209: REVERT v206(0x0), v206(0x0)

    Begin block 0x20a
    prev=[0x1ff], succ=[0x6c5]
    =================================
    0x20b: v20b(0xcafe) = CONST 
    0x20e: v20e(0x1) = CONST 
    0x210: v210(0xa0) = CONST 
    0x212: v212(0x2) = CONST 
    0x214: v214(0x10000000000000000000000000000000000000000) = EXP v212(0x2), v210(0xa0)
    0x215: v215(0xffffffffffffffffffffffffffffffffffffffff) = SUB v214(0x10000000000000000000000000000000000000000), v20e(0x1)
    0x216: v216(0x4) = CONST 
    0x218: v218 = CALLDATALOAD v216(0x4)
    0x219: v219 = AND v218, v215(0xffffffffffffffffffffffffffffffffffffffff)
    0x21a: v21a(0x24) = CONST 
    0x21c: v21c = CALLDATALOAD v21a(0x24)
    0x21d: v21d(0x6c5) = CONST 
    0x220: JUMP v21d(0x6c5)

    Begin block 0x6c5
    prev=[0x20a], succ=[0xcafe]
    =================================
    0x6c6: v6c6(0x1) = CONST 
    0x6c8: v6c8(0xa0) = CONST 
    0x6ca: v6ca(0x2) = CONST 
    0x6cc: v6cc(0x10000000000000000000000000000000000000000) = EXP v6ca(0x2), v6c8(0xa0)
    0x6cd: v6cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6cc(0x10000000000000000000000000000000000000000), v6c6(0x1)
    0x6ce: v6ce = CALLER 
    0x6d0: v6d0 = AND v6cd(0xffffffffffffffffffffffffffffffffffffffff), v6ce
    0x6d1: v6d1(0x0) = CONST 
    0x6d5: MSTORE v6d1(0x0), v6d0
    0x6d6: v6d6(0x5) = CONST 
    0x6d8: v6d8(0x20) = CONST 
    0x6dc: MSTORE v6d8(0x20), v6d6(0x5)
    0x6dd: v6dd(0x40) = CONST 
    0x6e1: v6e1 = SHA3 v6d1(0x0), v6dd(0x40)
    0x6e4: v6e4 = AND v219, v6cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x6e7: MSTORE v6d1(0x0), v6e4
    0x6eb: MSTORE v6d8(0x20), v6e1
    0x6ee: v6ee = SHA3 v6d1(0x0), v6dd(0x40)
    0x6f1: SSTORE v6ee, v21c
    0x6f6: v6f6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x71a: v71a = MLOAD v6dd(0x40)
    0x71d: MSTORE v71a, v21c
    0x71e: v71e(0x20) = CONST 
    0x720: v720 = ADD v71e(0x20), v71a
    0x721: v721(0x40) = CONST 
    0x723: v723 = MLOAD v721(0x40)
    0x726: v726 = SUB v720, v723
    0x728: LOG3 v723, v726, v6f6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v6d0, v6e4
    0x72a: v72a(0x1) = CONST 
    0x730: JUMP v20b(0xcafe)

    Begin block 0xcafe
    prev=[0x6c5], succ=[]
    =================================
    0xcaff: vcaff(0x40) = CONST 
    0xcb01: vcb01 = MLOAD vcaff(0x40)
    0xcb03: vcb03 = ISZERO v72a(0x1)
    0xcb04: vcb04 = ISZERO vcb03
    0xcb06: MSTORE vcb01, vcb04
    0xcb07: vcb07(0x20) = CONST 
    0xcb09: vcb09 = ADD vcb07(0x20), vcb01
    0xcb0a: vcb0a(0x40) = CONST 
    0xcb0c: vcb0c = MLOAD vcb0a(0x40)
    0xcb0f: vcb0f = SUB vcb09, vcb0c
    0xcb11: RETURN vcb0c, vcb0f

}

function totalSupply()() public {
    Begin block 0x235
    prev=[], succ=[0x23c, 0x240]
    =================================
    0x236: v236 = CALLVALUE 
    0x237: v237 = ISZERO v236
    0x238: v238(0x240) = CONST 
    0x23b: JUMPI v238(0x240), v237

    Begin block 0x23c
    prev=[0x235], succ=[]
    =================================
    0x23c: v23c(0x0) = CONST 
    0x23f: REVERT v23c(0x0), v23c(0x0)

    Begin block 0x240
    prev=[0x235], succ=[0x731]
    =================================
    0x241: v241(0xcb31) = CONST 
    0x244: v244(0x731) = CONST 
    0x247: JUMP v244(0x731)

    Begin block 0x731
    prev=[0x240], succ=[0xcb31]
    =================================
    0x732: v732(0x3) = CONST 
    0x734: v734 = SLOAD v732(0x3)
    0x736: JUMP v241(0xcb31)

    Begin block 0xcb31
    prev=[0x731], succ=[]
    =================================
    0xcb32: vcb32(0x40) = CONST 
    0xcb34: vcb34 = MLOAD vcb32(0x40)
    0xcb37: MSTORE vcb34, v734
    0xcb38: vcb38(0x20) = CONST 
    0xcb3a: vcb3a = ADD vcb38(0x20), vcb34
    0xcb3b: vcb3b(0x40) = CONST 
    0xcb3d: vcb3d = MLOAD vcb3b(0x40)
    0xcb40: vcb40 = SUB vcb3a, vcb3d
    0xcb42: RETURN vcb3d, vcb40

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x248
    prev=[], succ=[0x24f, 0x253]
    =================================
    0x249: v249 = CALLVALUE 
    0x24a: v24a = ISZERO v249
    0x24b: v24b(0x253) = CONST 
    0x24e: JUMPI v24b(0x253), v24a

    Begin block 0x24f
    prev=[0x248], succ=[]
    =================================
    0x24f: v24f(0x0) = CONST 
    0x252: REVERT v24f(0x0), v24f(0x0)

    Begin block 0x253
    prev=[0x248], succ=[0x737]
    =================================
    0x254: v254(0xcb62) = CONST 
    0x257: v257(0x1) = CONST 
    0x259: v259(0xa0) = CONST 
    0x25b: v25b(0x2) = CONST 
    0x25d: v25d(0x10000000000000000000000000000000000000000) = EXP v25b(0x2), v259(0xa0)
    0x25e: v25e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25d(0x10000000000000000000000000000000000000000), v257(0x1)
    0x25f: v25f(0x4) = CONST 
    0x261: v261 = CALLDATALOAD v25f(0x4)
    0x263: v263 = AND v25e(0xffffffffffffffffffffffffffffffffffffffff), v261
    0x265: v265(0x24) = CONST 
    0x267: v267 = CALLDATALOAD v265(0x24)
    0x268: v268 = AND v267, v25e(0xffffffffffffffffffffffffffffffffffffffff)
    0x269: v269(0x44) = CONST 
    0x26b: v26b = CALLDATALOAD v269(0x44)
    0x26c: v26c(0x737) = CONST 
    0x26f: JUMP v26c(0x737)

    Begin block 0x737
    prev=[0x253], succ=[0x768, 0x76c]
    =================================
    0x738: v738(0x1) = CONST 
    0x73a: v73a(0xa0) = CONST 
    0x73c: v73c(0x2) = CONST 
    0x73e: v73e(0x10000000000000000000000000000000000000000) = EXP v73c(0x2), v73a(0xa0)
    0x73f: v73f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73e(0x10000000000000000000000000000000000000000), v738(0x1)
    0x742: v742 = AND v263, v73f(0xffffffffffffffffffffffffffffffffffffffff)
    0x743: v743(0x0) = CONST 
    0x747: MSTORE v743(0x0), v742
    0x748: v748(0x5) = CONST 
    0x74a: v74a(0x20) = CONST 
    0x74e: MSTORE v74a(0x20), v748(0x5)
    0x74f: v74f(0x40) = CONST 
    0x753: v753 = SHA3 v743(0x0), v74f(0x40)
    0x754: v754 = CALLER 
    0x757: v757 = AND v73f(0xffffffffffffffffffffffffffffffffffffffff), v754
    0x759: MSTORE v743(0x0), v757
    0x75c: MSTORE v74a(0x20), v753
    0x75f: v75f = SHA3 v743(0x0), v74f(0x40)
    0x760: v760 = SLOAD v75f
    0x762: v762 = GT v26b, v760
    0x763: v763 = ISZERO v762
    0x764: v764(0x76c) = CONST 
    0x767: JUMPI v764(0x76c), v763

    Begin block 0x768
    prev=[0x737], succ=[]
    =================================
    0x768: v768(0x0) = CONST 
    0x76b: REVERT v768(0x0), v768(0x0)

    Begin block 0x76c
    prev=[0x737], succ=[0x7a4]
    =================================
    0x76d: v76d(0x1) = CONST 
    0x76f: v76f(0xa0) = CONST 
    0x771: v771(0x2) = CONST 
    0x773: v773(0x10000000000000000000000000000000000000000) = EXP v771(0x2), v76f(0xa0)
    0x774: v774(0xffffffffffffffffffffffffffffffffffffffff) = SUB v773(0x10000000000000000000000000000000000000000), v76d(0x1)
    0x777: v777 = AND v263, v774(0xffffffffffffffffffffffffffffffffffffffff)
    0x778: v778(0x0) = CONST 
    0x77c: MSTORE v778(0x0), v777
    0x77d: v77d(0x5) = CONST 
    0x77f: v77f(0x20) = CONST 
    0x783: MSTORE v77f(0x20), v77d(0x5)
    0x784: v784(0x40) = CONST 
    0x788: v788 = SHA3 v778(0x0), v784(0x40)
    0x789: v789 = CALLER 
    0x78c: v78c = AND v774(0xffffffffffffffffffffffffffffffffffffffff), v789
    0x78e: MSTORE v778(0x0), v78c
    0x791: MSTORE v77f(0x20), v788
    0x792: v792 = SHA3 v778(0x0), v784(0x40)
    0x794: v794 = SLOAD v792
    0x797: v797 = SUB v794, v26b
    0x799: SSTORE v792, v797
    0x79a: v79a(0x7a4) = CONST 
    0x7a0: v7a0(0x96d) = CONST 
    0x7a3: CALLPRIVATE v7a0(0x96d), v26b, v268, v263, v79a(0x7a4)

    Begin block 0x7a4
    prev=[0x76c], succ=[0xcb62]
    =================================
    0x7a6: v7a6(0x1) = CONST 
    0x7ad: JUMP v254(0xcb62)

    Begin block 0xcb62
    prev=[0x7a4], succ=[]
    =================================
    0xcb63: vcb63(0x40) = CONST 
    0xcb65: vcb65 = MLOAD vcb63(0x40)
    0xcb67: vcb67 = ISZERO v7a6(0x1)
    0xcb68: vcb68 = ISZERO vcb67
    0xcb6a: MSTORE vcb65, vcb68
    0xcb6b: vcb6b(0x20) = CONST 
    0xcb6d: vcb6d = ADD vcb6b(0x20), vcb65
    0xcb6e: vcb6e(0x40) = CONST 
    0xcb70: vcb70 = MLOAD vcb6e(0x40)
    0xcb73: vcb73 = SUB vcb6d, vcb70
    0xcb75: RETURN vcb70, vcb73

}

function decimals()() public {
    Begin block 0x270
    prev=[], succ=[0x277, 0x27b]
    =================================
    0x271: v271 = CALLVALUE 
    0x272: v272 = ISZERO v271
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x270], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x270], succ=[0x7ae]
    =================================
    0x27c: v27c(0x283) = CONST 
    0x27f: v27f(0x7ae) = CONST 
    0x282: JUMP v27f(0x7ae)

    Begin block 0x7ae
    prev=[0x27b], succ=[0x283]
    =================================
    0x7af: v7af(0x2) = CONST 
    0x7b1: v7b1 = SLOAD v7af(0x2)
    0x7b2: v7b2(0xff) = CONST 
    0x7b4: v7b4 = AND v7b2(0xff), v7b1
    0x7b6: JUMP v27c(0x283)

    Begin block 0x283
    prev=[0x7ae], succ=[]
    =================================
    0x284: v284(0x40) = CONST 
    0x286: v286 = MLOAD v284(0x40)
    0x287: v287(0xff) = CONST 
    0x28b: v28b = AND v7b4, v287(0xff)
    0x28d: MSTORE v286, v28b
    0x28e: v28e(0x20) = CONST 
    0x290: v290 = ADD v28e(0x20), v286
    0x291: v291(0x40) = CONST 
    0x293: v293 = MLOAD v291(0x40)
    0x296: v296 = SUB v290, v293
    0x298: RETURN v293, v296

}

function airdrop()() public {
    Begin block 0x299
    prev=[], succ=[0xcb95]
    =================================
    0x29a: v29a(0xcb95) = CONST 
    0x29d: v29d(0x42c) = CONST 
    0x2a0: CALLPRIVATE v29d(0x42c), v29a(0xcb95)

    Begin block 0xcb95
    prev=[0x299], succ=[]
    =================================
    0xcb96: STOP 

}

function withdraw()() public {
    Begin block 0x2a1
    prev=[], succ=[0x2a8, 0x2ac]
    =================================
    0x2a2: v2a2 = CALLVALUE 
    0x2a3: v2a3 = ISZERO v2a2
    0x2a4: v2a4(0x2ac) = CONST 
    0x2a7: JUMPI v2a4(0x2ac), v2a3

    Begin block 0x2a8
    prev=[0x2a1], succ=[]
    =================================
    0x2a8: v2a8(0x0) = CONST 
    0x2ab: REVERT v2a8(0x0), v2a8(0x0)

    Begin block 0x2ac
    prev=[0x2a1], succ=[0x7b7]
    =================================
    0x2ad: v2ad(0xcbb6) = CONST 
    0x2b0: v2b0(0x7b7) = CONST 
    0x2b3: JUMP v2b0(0x7b7)

    Begin block 0x7b7
    prev=[0x2ac], succ=[0x7eb, 0x7ef]
    =================================
    0x7b8: v7b8(0xf) = CONST 
    0x7ba: v7ba = SLOAD v7b8(0xf)
    0x7bb: v7bb(0x1) = CONST 
    0x7bd: v7bd(0xa0) = CONST 
    0x7bf: v7bf(0x2) = CONST 
    0x7c1: v7c1(0x10000000000000000000000000000000000000000) = EXP v7bf(0x2), v7bd(0xa0)
    0x7c2: v7c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c1(0x10000000000000000000000000000000000000000), v7bb(0x1)
    0x7c3: v7c3 = ADDRESS 
    0x7c5: v7c5 = AND v7c2(0xffffffffffffffffffffffffffffffffffffffff), v7c3
    0x7c6: v7c6 = BALANCE v7c5
    0x7c8: v7c8 = AND v7ba, v7c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ca: v7ca = ISZERO v7c6
    0x7cb: v7cb(0x8fc) = CONST 
    0x7ce: v7ce = MUL v7cb(0x8fc), v7ca
    0x7d0: v7d0(0x40) = CONST 
    0x7d2: v7d2 = MLOAD v7d0(0x40)
    0x7d3: v7d3(0x0) = CONST 
    0x7d5: v7d5(0x40) = CONST 
    0x7d7: v7d7 = MLOAD v7d5(0x40)
    0x7da: v7da = SUB v7d2, v7d7
    0x7df: v7df = CALL v7ce, v7c8, v7c6, v7d7, v7da, v7d7, v7d3(0x0)
    0x7e5: v7e5 = ISZERO v7df
    0x7e6: v7e6 = ISZERO v7e5
    0x7e7: v7e7(0x7ef) = CONST 
    0x7ea: JUMPI v7e7(0x7ef), v7e6

    Begin block 0x7eb
    prev=[0x7b7], succ=[]
    =================================
    0x7eb: v7eb(0x0) = CONST 
    0x7ee: REVERT v7eb(0x0), v7eb(0x0)

    Begin block 0x7ef
    prev=[0x7b7], succ=[0xcbb6]
    =================================
    0x7f0: v7f0(0xf) = CONST 
    0x7f2: v7f2 = SLOAD v7f0(0xf)
    0x7f3: v7f3(0x1) = CONST 
    0x7f5: v7f5(0xa0) = CONST 
    0x7f7: v7f7(0x2) = CONST 
    0x7f9: v7f9(0x10000000000000000000000000000000000000000) = EXP v7f7(0x2), v7f5(0xa0)
    0x7fa: v7fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f9(0x10000000000000000000000000000000000000000), v7f3(0x1)
    0x7fd: v7fd = AND v7fa(0xffffffffffffffffffffffffffffffffffffffff), v7f2
    0x7ff: v7ff = CALLER 
    0x800: v800 = AND v7ff, v7fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x801: v801(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb) = CONST 
    0x823: v823(0x40) = CONST 
    0x825: v825 = MLOAD v823(0x40)
    0x828: MSTORE v825, v7c6
    0x829: v829(0x20) = CONST 
    0x82b: v82b = ADD v829(0x20), v825
    0x82c: v82c(0x40) = CONST 
    0x82e: v82e = MLOAD v82c(0x40)
    0x831: v831 = SUB v82b, v82e
    0x833: LOG3 v82e, v831, v801(0x9b1bfa7fa9ee420a16e124f794c35ac9f90472acc99140eb2f6447c714cad8eb), v800, v7fd
    0x835: JUMP v2ad(0xcbb6)

    Begin block 0xcbb6
    prev=[0x7ef], succ=[]
    =================================
    0xcbb7: STOP 

}

function balanceOf(address)() public {
    Begin block 0x2b4
    prev=[], succ=[0x2bb, 0x2bf]
    =================================
    0x2b5: v2b5 = CALLVALUE 
    0x2b6: v2b6 = ISZERO v2b5
    0x2b7: v2b7(0x2bf) = CONST 
    0x2ba: JUMPI v2b7(0x2bf), v2b6

    Begin block 0x2bb
    prev=[0x2b4], succ=[]
    =================================
    0x2bb: v2bb(0x0) = CONST 
    0x2be: REVERT v2bb(0x0), v2bb(0x0)

    Begin block 0x2bf
    prev=[0x2b4], succ=[0x836]
    =================================
    0x2c0: v2c0(0xcbd7) = CONST 
    0x2c3: v2c3(0x1) = CONST 
    0x2c5: v2c5(0xa0) = CONST 
    0x2c7: v2c7(0x2) = CONST 
    0x2c9: v2c9(0x10000000000000000000000000000000000000000) = EXP v2c7(0x2), v2c5(0xa0)
    0x2ca: v2ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c9(0x10000000000000000000000000000000000000000), v2c3(0x1)
    0x2cb: v2cb(0x4) = CONST 
    0x2cd: v2cd = CALLDATALOAD v2cb(0x4)
    0x2ce: v2ce = AND v2cd, v2ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cf: v2cf(0x836) = CONST 
    0x2d2: JUMP v2cf(0x836)

    Begin block 0x836
    prev=[0x2bf], succ=[0xcbd7]
    =================================
    0x837: v837(0x4) = CONST 
    0x839: v839(0x20) = CONST 
    0x83b: MSTORE v839(0x20), v837(0x4)
    0x83c: v83c(0x0) = CONST 
    0x840: MSTORE v83c(0x0), v2ce
    0x841: v841(0x40) = CONST 
    0x844: v844 = SHA3 v83c(0x0), v841(0x40)
    0x845: v845 = SLOAD v844
    0x847: JUMP v2c0(0xcbd7)

    Begin block 0xcbd7
    prev=[0x836], succ=[]
    =================================
    0xcbd8: vcbd8(0x40) = CONST 
    0xcbda: vcbda = MLOAD vcbd8(0x40)
    0xcbdd: MSTORE vcbda, v845
    0xcbde: vcbde(0x20) = CONST 
    0xcbe0: vcbe0 = ADD vcbde(0x20), vcbda
    0xcbe1: vcbe1(0x40) = CONST 
    0xcbe3: vcbe3 = MLOAD vcbe1(0x40)
    0xcbe6: vcbe6 = SUB vcbe0, vcbe3
    0xcbe8: RETURN vcbe3, vcbe6

}

function airSender()() public {
    Begin block 0x2d3
    prev=[], succ=[0x2da, 0x2de]
    =================================
    0x2d4: v2d4 = CALLVALUE 
    0x2d5: v2d5 = ISZERO v2d4
    0x2d6: v2d6(0x2de) = CONST 
    0x2d9: JUMPI v2d6(0x2de), v2d5

    Begin block 0x2da
    prev=[0x2d3], succ=[]
    =================================
    0x2da: v2da(0x0) = CONST 
    0x2dd: REVERT v2da(0x0), v2da(0x0)

    Begin block 0x2de
    prev=[0x2d3], succ=[0x848]
    =================================
    0x2df: v2df(0xcc08) = CONST 
    0x2e2: v2e2(0x848) = CONST 
    0x2e5: JUMP v2e2(0x848)

    Begin block 0x848
    prev=[0x2de], succ=[0xcc08]
    =================================
    0x849: v849(0x9) = CONST 
    0x84b: v84b = SLOAD v849(0x9)
    0x84c: v84c(0x1) = CONST 
    0x84e: v84e(0xa0) = CONST 
    0x850: v850(0x2) = CONST 
    0x852: v852(0x10000000000000000000000000000000000000000) = EXP v850(0x2), v84e(0xa0)
    0x853: v853(0xffffffffffffffffffffffffffffffffffffffff) = SUB v852(0x10000000000000000000000000000000000000000), v84c(0x1)
    0x854: v854 = AND v853(0xffffffffffffffffffffffffffffffffffffffff), v84b
    0x856: JUMP v2df(0xcc08)

    Begin block 0xcc08
    prev=[0x848], succ=[]
    =================================
    0xcc09: vcc09(0x40) = CONST 
    0xcc0b: vcc0b = MLOAD vcc09(0x40)
    0xcc0c: vcc0c(0x1) = CONST 
    0xcc0e: vcc0e(0xa0) = CONST 
    0xcc10: vcc10(0x2) = CONST 
    0xcc12: vcc12(0x10000000000000000000000000000000000000000) = EXP vcc10(0x2), vcc0e(0xa0)
    0xcc13: vcc13(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc12(0x10000000000000000000000000000000000000000), vcc0c(0x1)
    0xcc16: vcc16 = AND v854, vcc13(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc18: MSTORE vcc0b, vcc16
    0xcc19: vcc19(0x20) = CONST 
    0xcc1b: vcc1b = ADD vcc19(0x20), vcc0b
    0xcc1c: vcc1c(0x40) = CONST 
    0xcc1e: vcc1e = MLOAD vcc1c(0x40)
    0xcc21: vcc21 = SUB vcc1b, vcc1e
    0xcc23: RETURN vcc1e, vcc21

}

function symbol()() public {
    Begin block 0x302
    prev=[], succ=[0x309, 0x30d]
    =================================
    0x303: v303 = CALLVALUE 
    0x304: v304 = ISZERO v303
    0x305: v305(0x30d) = CONST 
    0x308: JUMPI v305(0x30d), v304

    Begin block 0x309
    prev=[0x302], succ=[]
    =================================
    0x309: v309(0x0) = CONST 
    0x30c: REVERT v309(0x0), v309(0x0)

    Begin block 0x30d
    prev=[0x302], succ=[0xcc43]
    =================================
    0x30e: v30e(0xcc43) = CONST 
    0x311: v311(0x857) = CONST 
    0x314: v314_0, v314_1 = CALLPRIVATE v311(0x857), v30e(0xcc43)

    Begin block 0xcc43
    prev=[0x30d], succ=[0x1870x302]
    =================================
    0xcc44: vcc44(0x40) = CONST 
    0xcc46: vcc46 = MLOAD vcc44(0x40)
    0xcc47: vcc47(0x20) = CONST 
    0xcc4b: MSTORE vcc46, vcc47(0x20)
    0xcc4f: vcc4f = ADD vcc46, vcc47(0x20)
    0xcc53: vcc53 = MLOAD v314_0
    0xcc55: MSTORE vcc4f, vcc53
    0xcc56: vcc56(0x20) = CONST 
    0xcc58: vcc58 = ADD vcc56(0x20), vcc4f
    0xcc5c: vcc5c = MLOAD v314_0
    0xcc5e: vcc5e(0x20) = CONST 
    0xcc60: vcc60 = ADD vcc5e(0x20), v314_0
    0xcc65: vcc65(0x0) = CONST 
    0xdffa: vdffa(0x187) = CONST 
    0xe01a: JUMP vdffa(0x187)

    Begin block 0x1870x302
    prev=[0xcc43, 0x1900x302], succ=[0x19f0x302, 0x1900x302]
    =================================
    0x1870x302_0x0: v187302_0 = PHI vcc65(0x0), v30219a
    0x18a0x302: v30218a = LT v187302_0, vcc5c
    0x18b0x302: v30218b = ISZERO v30218a
    0x18c0x302: v30218c(0x19f) = CONST 
    0x18f0x302: JUMPI v30218c(0x19f), v30218b

    Begin block 0x19f0x302
    prev=[0x1870x302], succ=[0x1b30x302, 0x1cc0x302]
    =================================
    0x1a80x302: v3021a8 = ADD vcc5c, vcc58
    0x1aa0x302: v3021aa(0x1f) = CONST 
    0x1ac0x302: v3021ac = AND v3021aa(0x1f), vcc5c
    0x1ae0x302: v3021ae = ISZERO v3021ac
    0x1af0x302: v3021af(0x1cc) = CONST 
    0x1b20x302: JUMPI v3021af(0x1cc), v3021ae

    Begin block 0x1b30x302
    prev=[0x19f0x302], succ=[0x1cc0x302]
    =================================
    0x1b50x302: v3021b5 = SUB v3021a8, v3021ac
    0x1b70x302: v3021b7 = MLOAD v3021b5
    0x1b80x302: v3021b8(0x1) = CONST 
    0x1bb0x302: v3021bb(0x20) = CONST 
    0x1bd0x302: v3021bd = SUB v3021bb(0x20), v3021ac
    0x1be0x302: v3021be(0x100) = CONST 
    0x1c10x302: v3021c1 = EXP v3021be(0x100), v3021bd
    0x1c20x302: v3021c2 = SUB v3021c1, v3021b8(0x1)
    0x1c30x302: v3021c3 = NOT v3021c2
    0x1c40x302: v3021c4 = AND v3021c3, v3021b7
    0x1c60x302: MSTORE v3021b5, v3021c4
    0x1c70x302: v3021c7(0x20) = CONST 
    0x1c90x302: v3021c9 = ADD v3021c7(0x20), v3021b5
    0x1f1a0x302: v3021f1a(0x1cc) = CONST 
    0x1f3a0x302: JUMP v3021f1a(0x1cc)

    Begin block 0x1cc0x302
    prev=[0x19f0x302, 0x1b30x302], succ=[]
    =================================
    0x1cc0x302_0x1: v1cc302_1 = PHI v3021c9, v3021a8
    0x1d20x302: v3021d2(0x40) = CONST 
    0x1d40x302: v3021d4 = MLOAD v3021d2(0x40)
    0x1d70x302: v3021d7 = SUB v1cc302_1, v3021d4
    0x1d90x302: RETURN v3021d4, v3021d7

    Begin block 0x1900x302
    prev=[0x1870x302], succ=[0x1870x302]
    =================================
    0x1900x302_0x0: v190302_0 = PHI vcc65(0x0), v30219a
    0x1920x302: v302192 = ADD vcc60, v190302_0
    0x1930x302: v302193 = MLOAD v302192
    0x1960x302: v302196 = ADD v190302_0, vcc58
    0x1970x302: MSTORE v302196, v302193
    0x1980x302: v302198(0x20) = CONST 
    0x19a0x302: v30219a = ADD v302198(0x20), v190302_0
    0x19b0x302: v30219b(0x187) = CONST 
    0x19e0x302: JUMP v30219b(0x187)

}

function icoHolder()() public {
    Begin block 0x315
    prev=[], succ=[0x31c, 0x320]
    =================================
    0x316: v316 = CALLVALUE 
    0x317: v317 = ISZERO v316
    0x318: v318(0x320) = CONST 
    0x31b: JUMPI v318(0x320), v317

    Begin block 0x31c
    prev=[0x315], succ=[]
    =================================
    0x31c: v31c(0x0) = CONST 
    0x31f: REVERT v31c(0x0), v31c(0x0)

    Begin block 0x320
    prev=[0x315], succ=[0x8c2]
    =================================
    0x321: v321(0xe03a) = CONST 
    0x324: v324(0x8c2) = CONST 
    0x327: JUMP v324(0x8c2)

    Begin block 0x8c2
    prev=[0x320], succ=[0xe03a]
    =================================
    0x8c3: v8c3(0xf) = CONST 
    0x8c5: v8c5 = SLOAD v8c3(0xf)
    0x8c6: v8c6(0x1) = CONST 
    0x8c8: v8c8(0xa0) = CONST 
    0x8ca: v8ca(0x2) = CONST 
    0x8cc: v8cc(0x10000000000000000000000000000000000000000) = EXP v8ca(0x2), v8c8(0xa0)
    0x8cd: v8cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8cc(0x10000000000000000000000000000000000000000), v8c6(0x1)
    0x8ce: v8ce = AND v8cd(0xffffffffffffffffffffffffffffffffffffffff), v8c5
    0x8d0: JUMP v321(0xe03a)

    Begin block 0xe03a
    prev=[0x8c2], succ=[]
    =================================
    0xe03b: ve03b(0x40) = CONST 
    0xe03d: ve03d = MLOAD ve03b(0x40)
    0xe03e: ve03e(0x1) = CONST 
    0xe040: ve040(0xa0) = CONST 
    0xe042: ve042(0x2) = CONST 
    0xe044: ve044(0x10000000000000000000000000000000000000000) = EXP ve042(0x2), ve040(0xa0)
    0xe045: ve045(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve044(0x10000000000000000000000000000000000000000), ve03e(0x1)
    0xe048: ve048 = AND v8ce, ve045(0xffffffffffffffffffffffffffffffffffffffff)
    0xe04a: MSTORE ve03d, ve048
    0xe04b: ve04b(0x20) = CONST 
    0xe04d: ve04d = ADD ve04b(0x20), ve03d
    0xe04e: ve04e(0x40) = CONST 
    0xe050: ve050 = MLOAD ve04e(0x40)
    0xe053: ve053 = SUB ve04d, ve050
    0xe055: RETURN ve050, ve053

}

function airCountOf(address)() public {
    Begin block 0x328
    prev=[], succ=[0x32f, 0x333]
    =================================
    0x329: v329 = CALLVALUE 
    0x32a: v32a = ISZERO v329
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x328], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x328], succ=[0x8d1]
    =================================
    0x334: v334(0xe075) = CONST 
    0x337: v337(0x1) = CONST 
    0x339: v339(0xa0) = CONST 
    0x33b: v33b(0x2) = CONST 
    0x33d: v33d(0x10000000000000000000000000000000000000000) = EXP v33b(0x2), v339(0xa0)
    0x33e: v33e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33d(0x10000000000000000000000000000000000000000), v337(0x1)
    0x33f: v33f(0x4) = CONST 
    0x341: v341 = CALLDATALOAD v33f(0x4)
    0x342: v342 = AND v341, v33e(0xffffffffffffffffffffffffffffffffffffffff)
    0x343: v343(0x8d1) = CONST 
    0x346: JUMP v343(0x8d1)

    Begin block 0x8d1
    prev=[0x333], succ=[0xe075]
    =================================
    0x8d2: v8d2(0xa) = CONST 
    0x8d4: v8d4(0x20) = CONST 
    0x8d6: MSTORE v8d4(0x20), v8d2(0xa)
    0x8d7: v8d7(0x0) = CONST 
    0x8db: MSTORE v8d7(0x0), v342
    0x8dc: v8dc(0x40) = CONST 
    0x8df: v8df = SHA3 v8d7(0x0), v8dc(0x40)
    0x8e0: v8e0 = SLOAD v8df
    0x8e1: v8e1(0xffffffff) = CONST 
    0x8e6: v8e6 = AND v8e1(0xffffffff), v8e0
    0x8e8: JUMP v334(0xe075)

    Begin block 0xe075
    prev=[0x8d1], succ=[]
    =================================
    0xe076: ve076(0x40) = CONST 
    0xe078: ve078 = MLOAD ve076(0x40)
    0xe079: ve079(0xffffffff) = CONST 
    0xe080: ve080 = AND v8e6, ve079(0xffffffff)
    0xe082: MSTORE ve078, ve080
    0xe083: ve083(0x20) = CONST 
    0xe085: ve085 = ADD ve083(0x20), ve078
    0xe086: ve086(0x40) = CONST 
    0xe088: ve088 = MLOAD ve086(0x40)
    0xe08b: ve08b = SUB ve085, ve088
    0xe08d: RETURN ve088, ve08b

}

function transfer(address,uint256)() public {
    Begin block 0x360
    prev=[], succ=[0x367, 0x36b]
    =================================
    0x361: v361 = CALLVALUE 
    0x362: v362 = ISZERO v361
    0x363: v363(0x36b) = CONST 
    0x366: JUMPI v363(0x36b), v362

    Begin block 0x367
    prev=[0x360], succ=[]
    =================================
    0x367: v367(0x0) = CONST 
    0x36a: REVERT v367(0x0), v367(0x0)

    Begin block 0x36b
    prev=[0x360], succ=[0x8e9]
    =================================
    0x36c: v36c(0xe0ad) = CONST 
    0x36f: v36f(0x1) = CONST 
    0x371: v371(0xa0) = CONST 
    0x373: v373(0x2) = CONST 
    0x375: v375(0x10000000000000000000000000000000000000000) = EXP v373(0x2), v371(0xa0)
    0x376: v376(0xffffffffffffffffffffffffffffffffffffffff) = SUB v375(0x10000000000000000000000000000000000000000), v36f(0x1)
    0x377: v377(0x4) = CONST 
    0x379: v379 = CALLDATALOAD v377(0x4)
    0x37a: v37a = AND v379, v376(0xffffffffffffffffffffffffffffffffffffffff)
    0x37b: v37b(0x24) = CONST 
    0x37d: v37d = CALLDATALOAD v37b(0x24)
    0x37e: v37e(0x8e9) = CONST 
    0x381: JUMP v37e(0x8e9)

    Begin block 0x8e9
    prev=[0x36b], succ=[0x8f6]
    =================================
    0x8ea: v8ea(0x0) = CONST 
    0x8ec: v8ec(0x8f6) = CONST 
    0x8ef: v8ef = CALLER 
    0x8f2: v8f2(0x96d) = CONST 
    0x8f5: CALLPRIVATE v8f2(0x96d), v37d, v37a, v8ef, v8ec(0x8f6)

    Begin block 0x8f6
    prev=[0x8e9], succ=[0xe0ad]
    =================================
    0x8f8: v8f8(0x1) = CONST 
    0x8fe: JUMP v36c(0xe0ad)

    Begin block 0xe0ad
    prev=[0x8f6], succ=[]
    =================================
    0xe0ae: ve0ae(0x40) = CONST 
    0xe0b0: ve0b0 = MLOAD ve0ae(0x40)
    0xe0b2: ve0b2 = ISZERO v8f8(0x1)
    0xe0b3: ve0b3 = ISZERO ve0b2
    0xe0b5: MSTORE ve0b0, ve0b3
    0xe0b6: ve0b6(0x20) = CONST 
    0xe0b8: ve0b8 = ADD ve0b6(0x20), ve0b0
    0xe0b9: ve0b9(0x40) = CONST 
    0xe0bb: ve0bb = MLOAD ve0b9(0x40)
    0xe0be: ve0be = SUB ve0b8, ve0bb
    0xe0c0: RETURN ve0bb, ve0be

}

function airEndtime()() public {
    Begin block 0x382
    prev=[], succ=[0x389, 0x38d]
    =================================
    0x383: v383 = CALLVALUE 
    0x384: v384 = ISZERO v383
    0x385: v385(0x38d) = CONST 
    0x388: JUMPI v385(0x38d), v384

    Begin block 0x389
    prev=[0x382], succ=[]
    =================================
    0x389: v389(0x0) = CONST 
    0x38c: REVERT v389(0x0), v389(0x0)

    Begin block 0x38d
    prev=[0x382], succ=[0x8ff]
    =================================
    0x38e: v38e(0xe0e0) = CONST 
    0x391: v391(0x8ff) = CONST 
    0x394: JUMP v391(0x8ff)

    Begin block 0x8ff
    prev=[0x38d], succ=[0xe0e0]
    =================================
    0x900: v900(0x8) = CONST 
    0x902: v902 = SLOAD v900(0x8)
    0x904: JUMP v38e(0xe0e0)

    Begin block 0xe0e0
    prev=[0x8ff], succ=[]
    =================================
    0xe0e1: ve0e1(0x40) = CONST 
    0xe0e3: ve0e3 = MLOAD ve0e1(0x40)
    0xe0e6: MSTORE ve0e3, v902
    0xe0e7: ve0e7(0x20) = CONST 
    0xe0e9: ve0e9 = ADD ve0e7(0x20), ve0e3
    0xe0ea: ve0ea(0x40) = CONST 
    0xe0ec: ve0ec = MLOAD ve0ea(0x40)
    0xe0ef: ve0ef = SUB ve0e9, ve0ec
    0xe0f1: RETURN ve0ec, ve0ef

}

function icoRatio()() public {
    Begin block 0x395
    prev=[], succ=[0x39c, 0x3a0]
    =================================
    0x396: v396 = CALLVALUE 
    0x397: v397 = ISZERO v396
    0x398: v398(0x3a0) = CONST 
    0x39b: JUMPI v398(0x3a0), v397

    Begin block 0x39c
    prev=[0x395], succ=[]
    =================================
    0x39c: v39c(0x0) = CONST 
    0x39f: REVERT v39c(0x0), v39c(0x0)

    Begin block 0x3a0
    prev=[0x395], succ=[0x905]
    =================================
    0x3a1: v3a1(0xe111) = CONST 
    0x3a4: v3a4(0x905) = CONST 
    0x3a7: JUMP v3a4(0x905)

    Begin block 0x905
    prev=[0x3a0], succ=[0xe111]
    =================================
    0x906: v906(0xb) = CONST 
    0x908: v908 = SLOAD v906(0xb)
    0x90a: JUMP v3a1(0xe111)

    Begin block 0xe111
    prev=[0x905], succ=[]
    =================================
    0xe112: ve112(0x40) = CONST 
    0xe114: ve114 = MLOAD ve112(0x40)
    0xe117: MSTORE ve114, v908
    0xe118: ve118(0x20) = CONST 
    0xe11a: ve11a = ADD ve118(0x20), ve114
    0xe11b: ve11b(0x40) = CONST 
    0xe11d: ve11d = MLOAD ve11b(0x40)
    0xe120: ve120 = SUB ve11a, ve11d
    0xe122: RETURN ve11d, ve120

}

function icoEndtime()() public {
    Begin block 0x3a8
    prev=[], succ=[0x3af, 0x3b3]
    =================================
    0x3a9: v3a9 = CALLVALUE 
    0x3aa: v3aa = ISZERO v3a9
    0x3ab: v3ab(0x3b3) = CONST 
    0x3ae: JUMPI v3ab(0x3b3), v3aa

    Begin block 0x3af
    prev=[0x3a8], succ=[]
    =================================
    0x3af: v3af(0x0) = CONST 
    0x3b2: REVERT v3af(0x0), v3af(0x0)

    Begin block 0x3b3
    prev=[0x3a8], succ=[0x90b]
    =================================
    0x3b4: v3b4(0xe142) = CONST 
    0x3b7: v3b7(0x90b) = CONST 
    0x3ba: JUMP v3b7(0x90b)

    Begin block 0x90b
    prev=[0x3b3], succ=[0xe142]
    =================================
    0x90c: v90c(0xd) = CONST 
    0x90e: v90e = SLOAD v90c(0xd)
    0x910: JUMP v3b4(0xe142)

    Begin block 0xe142
    prev=[0x90b], succ=[]
    =================================
    0xe143: ve143(0x40) = CONST 
    0xe145: ve145 = MLOAD ve143(0x40)
    0xe148: MSTORE ve145, v90e
    0xe149: ve149(0x20) = CONST 
    0xe14b: ve14b = ADD ve149(0x20), ve145
    0xe14c: ve14c(0x40) = CONST 
    0xe14e: ve14e = MLOAD ve14c(0x40)
    0xe151: ve151 = SUB ve14b, ve14e
    0xe153: RETURN ve14e, ve151

}

function allowance(address,address)() public {
    Begin block 0x3bb
    prev=[], succ=[0x3c2, 0x3c6]
    =================================
    0x3bc: v3bc = CALLVALUE 
    0x3bd: v3bd = ISZERO v3bc
    0x3be: v3be(0x3c6) = CONST 
    0x3c1: JUMPI v3be(0x3c6), v3bd

    Begin block 0x3c2
    prev=[0x3bb], succ=[]
    =================================
    0x3c2: v3c2(0x0) = CONST 
    0x3c5: REVERT v3c2(0x0), v3c2(0x0)

    Begin block 0x3c6
    prev=[0x3bb], succ=[0x911]
    =================================
    0x3c7: v3c7(0xe173) = CONST 
    0x3ca: v3ca(0x1) = CONST 
    0x3cc: v3cc(0xa0) = CONST 
    0x3ce: v3ce(0x2) = CONST 
    0x3d0: v3d0(0x10000000000000000000000000000000000000000) = EXP v3ce(0x2), v3cc(0xa0)
    0x3d1: v3d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d0(0x10000000000000000000000000000000000000000), v3ca(0x1)
    0x3d2: v3d2(0x4) = CONST 
    0x3d4: v3d4 = CALLDATALOAD v3d2(0x4)
    0x3d6: v3d6 = AND v3d1(0xffffffffffffffffffffffffffffffffffffffff), v3d4
    0x3d8: v3d8(0x24) = CONST 
    0x3da: v3da = CALLDATALOAD v3d8(0x24)
    0x3db: v3db = AND v3da, v3d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x3dc: v3dc(0x911) = CONST 
    0x3df: JUMP v3dc(0x911)

    Begin block 0x911
    prev=[0x3c6], succ=[0xe173]
    =================================
    0x912: v912(0x5) = CONST 
    0x914: v914(0x20) = CONST 
    0x918: MSTORE v914(0x20), v912(0x5)
    0x919: v919(0x0) = CONST 
    0x91d: MSTORE v919(0x0), v3d6
    0x91e: v91e(0x40) = CONST 
    0x922: v922 = SHA3 v919(0x0), v91e(0x40)
    0x925: MSTORE v914(0x20), v922
    0x928: MSTORE v919(0x0), v3db
    0x92a: v92a = SHA3 v919(0x0), v91e(0x40)
    0x92b: v92b = SLOAD v92a
    0x92d: JUMP v3c7(0xe173)

    Begin block 0xe173
    prev=[0x911], succ=[]
    =================================
    0xe174: ve174(0x40) = CONST 
    0xe176: ve176 = MLOAD ve174(0x40)
    0xe179: MSTORE ve176, v92b
    0xe17a: ve17a(0x20) = CONST 
    0xe17c: ve17c = ADD ve17a(0x20), ve176
    0xe17d: ve17d(0x40) = CONST 
    0xe17f: ve17f = MLOAD ve17d(0x40)
    0xe182: ve182 = SUB ve17c, ve17f
    0xe184: RETURN ve17f, ve182

}

function icoSender()() public {
    Begin block 0x3e0
    prev=[], succ=[0x3e7, 0x3eb]
    =================================
    0x3e1: v3e1 = CALLVALUE 
    0x3e2: v3e2 = ISZERO v3e1
    0x3e3: v3e3(0x3eb) = CONST 
    0x3e6: JUMPI v3e3(0x3eb), v3e2

    Begin block 0x3e7
    prev=[0x3e0], succ=[]
    =================================
    0x3e7: v3e7(0x0) = CONST 
    0x3ea: REVERT v3e7(0x0), v3e7(0x0)

    Begin block 0x3eb
    prev=[0x3e0], succ=[0x92e]
    =================================
    0x3ec: v3ec(0xe1a4) = CONST 
    0x3ef: v3ef(0x92e) = CONST 
    0x3f2: JUMP v3ef(0x92e)

    Begin block 0x92e
    prev=[0x3eb], succ=[0xe1a4]
    =================================
    0x92f: v92f(0xe) = CONST 
    0x931: v931 = SLOAD v92f(0xe)
    0x932: v932(0x1) = CONST 
    0x934: v934(0xa0) = CONST 
    0x936: v936(0x2) = CONST 
    0x938: v938(0x10000000000000000000000000000000000000000) = EXP v936(0x2), v934(0xa0)
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = SUB v938(0x10000000000000000000000000000000000000000), v932(0x1)
    0x93a: v93a = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v931
    0x93c: JUMP v3ec(0xe1a4)

    Begin block 0xe1a4
    prev=[0x92e], succ=[]
    =================================
    0xe1a5: ve1a5(0x40) = CONST 
    0xe1a7: ve1a7 = MLOAD ve1a5(0x40)
    0xe1a8: ve1a8(0x1) = CONST 
    0xe1aa: ve1aa(0xa0) = CONST 
    0xe1ac: ve1ac(0x2) = CONST 
    0xe1ae: ve1ae(0x10000000000000000000000000000000000000000) = EXP ve1ac(0x2), ve1aa(0xa0)
    0xe1af: ve1af(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve1ae(0x10000000000000000000000000000000000000000), ve1a8(0x1)
    0xe1b2: ve1b2 = AND v93a, ve1af(0xffffffffffffffffffffffffffffffffffffffff)
    0xe1b4: MSTORE ve1a7, ve1b2
    0xe1b5: ve1b5(0x20) = CONST 
    0xe1b7: ve1b7 = ADD ve1b5(0x20), ve1a7
    0xe1b8: ve1b8(0x40) = CONST 
    0xe1ba: ve1ba = MLOAD ve1b8(0x40)
    0xe1bd: ve1bd = SUB ve1b7, ve1ba
    0xe1bf: RETURN ve1ba, ve1bd

}

function icoBegintime()() public {
    Begin block 0x3f3
    prev=[], succ=[0x3fa, 0x3fe]
    =================================
    0x3f4: v3f4 = CALLVALUE 
    0x3f5: v3f5 = ISZERO v3f4
    0x3f6: v3f6(0x3fe) = CONST 
    0x3f9: JUMPI v3f6(0x3fe), v3f5

    Begin block 0x3fa
    prev=[0x3f3], succ=[]
    =================================
    0x3fa: v3fa(0x0) = CONST 
    0x3fd: REVERT v3fa(0x0), v3fa(0x0)

    Begin block 0x3fe
    prev=[0x3f3], succ=[0x93d]
    =================================
    0x3ff: v3ff(0xe1df) = CONST 
    0x402: v402(0x93d) = CONST 
    0x405: JUMP v402(0x93d)

    Begin block 0x93d
    prev=[0x3fe], succ=[0xe1df]
    =================================
    0x93e: v93e(0xc) = CONST 
    0x940: v940 = SLOAD v93e(0xc)
    0x942: JUMP v3ff(0xe1df)

    Begin block 0xe1df
    prev=[0x93d], succ=[]
    =================================
    0xe1e0: ve1e0(0x40) = CONST 
    0xe1e2: ve1e2 = MLOAD ve1e0(0x40)
    0xe1e5: MSTORE ve1e2, v940
    0xe1e6: ve1e6(0x20) = CONST 
    0xe1e8: ve1e8 = ADD ve1e6(0x20), ve1e2
    0xe1e9: ve1e9(0x40) = CONST 
    0xe1eb: ve1eb = MLOAD ve1e9(0x40)
    0xe1ee: ve1ee = SUB ve1e8, ve1eb
    0xe1f0: RETURN ve1eb, ve1ee

}

function airBegintime()() public {
    Begin block 0x406
    prev=[], succ=[0x40d, 0x411]
    =================================
    0x407: v407 = CALLVALUE 
    0x408: v408 = ISZERO v407
    0x409: v409(0x411) = CONST 
    0x40c: JUMPI v409(0x411), v408

    Begin block 0x40d
    prev=[0x406], succ=[]
    =================================
    0x40d: v40d(0x0) = CONST 
    0x410: REVERT v40d(0x0), v40d(0x0)

    Begin block 0x411
    prev=[0x406], succ=[0x943]
    =================================
    0x412: v412(0xe210) = CONST 
    0x415: v415(0x943) = CONST 
    0x418: JUMP v415(0x943)

    Begin block 0x943
    prev=[0x411], succ=[0xe210]
    =================================
    0x944: v944(0x7) = CONST 
    0x946: v946 = SLOAD v944(0x7)
    0x948: JUMP v412(0xe210)

    Begin block 0xe210
    prev=[0x943], succ=[]
    =================================
    0xe211: ve211(0x40) = CONST 
    0xe213: ve213 = MLOAD ve211(0x40)
    0xe216: MSTORE ve213, v946
    0xe217: ve217(0x20) = CONST 
    0xe219: ve219 = ADD ve217(0x20), ve213
    0xe21a: ve21a(0x40) = CONST 
    0xe21c: ve21c = MLOAD ve21a(0x40)
    0xe21f: ve21f = SUB ve219, ve21c
    0xe221: RETURN ve21c, ve21f

}

function airLimitCount()() public {
    Begin block 0x419
    prev=[], succ=[0x420, 0x424]
    =================================
    0x41a: v41a = CALLVALUE 
    0x41b: v41b = ISZERO v41a
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x419], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x419], succ=[0x949]
    =================================
    0x425: v425(0xe241) = CONST 
    0x428: v428(0x949) = CONST 
    0x42b: JUMP v428(0x949)

    Begin block 0x949
    prev=[0x424], succ=[0xe241]
    =================================
    0x94a: v94a(0x9) = CONST 
    0x94c: v94c = SLOAD v94a(0x9)
    0x94d: v94d(0x10000000000000000000000000000000000000000) = CONST 
    0x964: v964 = DIV v94c, v94d(0x10000000000000000000000000000000000000000)
    0x965: v965(0xffffffff) = CONST 
    0x96a: v96a = AND v965(0xffffffff), v964
    0x96c: JUMP v425(0xe241)

    Begin block 0xe241
    prev=[0x949], succ=[]
    =================================
    0xe242: ve242(0x40) = CONST 
    0xe244: ve244 = MLOAD ve242(0x40)
    0xe245: ve245(0xffffffff) = CONST 
    0xe24c: ve24c = AND v96a, ve245(0xffffffff)
    0xe24e: MSTORE ve244, ve24c
    0xe24f: ve24f(0x20) = CONST 
    0xe251: ve251 = ADD ve24f(0x20), ve244
    0xe252: ve252(0x40) = CONST 
    0xe254: ve254 = MLOAD ve252(0x40)
    0xe257: ve257 = SUB ve251, ve254
    0xe259: RETURN ve254, ve257

}

function 0x42c(v42carg0) private {
    Begin block 0x42c
    prev=[], succ=[0x439, 0x440]
    =================================
    0x42d: v42d(0x7) = CONST 
    0x42f: v42f = SLOAD v42d(0x7)
    0x430: v430 = TIMESTAMP 
    0x431: v431 = LT v430, v42f
    0x432: v432 = ISZERO v431
    0x434: v434 = ISZERO v432
    0x435: v435(0x440) = CONST 
    0x438: JUMPI v435(0x440), v434

    Begin block 0x439
    prev=[0x42c], succ=[0x440]
    =================================
    0x43a: v43a(0x8) = CONST 
    0x43c: v43c = SLOAD v43a(0x8)
    0x43d: v43d = TIMESTAMP 
    0x43e: v43e = GT v43d, v43c
    0x43f: v43f = ISZERO v43e
    0x291a: v291a(0x440) = CONST 
    0x293a: JUMP v291a(0x440)

    Begin block 0x440
    prev=[0x42c, 0x439], succ=[0x447, 0x44b]
    =================================
    0x440_0x0: v440_0 = PHI v432, v43f
    0x441: v441 = ISZERO v440_0
    0x442: v442 = ISZERO v441
    0x443: v443(0x44b) = CONST 
    0x446: JUMPI v443(0x44b), v442

    Begin block 0x447
    prev=[0x440], succ=[]
    =================================
    0x447: v447(0x0) = CONST 
    0x44a: REVERT v447(0x0), v447(0x0)

    Begin block 0x44b
    prev=[0x440], succ=[0x452, 0x456]
    =================================
    0x44c: v44c = CALLVALUE 
    0x44d: v44d = ISZERO v44c
    0x44e: v44e(0x456) = CONST 
    0x451: JUMPI v44e(0x456), v44d

    Begin block 0x452
    prev=[0x44b], succ=[]
    =================================
    0x452: v452(0x0) = CONST 
    0x455: REVERT v452(0x0), v452(0x0)

    Begin block 0x456
    prev=[0x44b], succ=[0x482, 0x4c3]
    =================================
    0x457: v457(0x9) = CONST 
    0x459: v459 = SLOAD v457(0x9)
    0x45a: v45a(0x0) = CONST 
    0x45c: v45c(0x10000000000000000000000000000000000000000) = CONST 
    0x474: v474 = DIV v459, v45c(0x10000000000000000000000000000000000000000)
    0x475: v475(0xffffffff) = CONST 
    0x47a: v47a = AND v475(0xffffffff), v474
    0x47b: v47b = GT v47a, v45a(0x0)
    0x47d: v47d = ISZERO v47b
    0x47e: v47e(0x4c3) = CONST 
    0x481: JUMPI v47e(0x4c3), v47d

    Begin block 0x482
    prev=[0x456], succ=[0x4c3]
    =================================
    0x483: v483(0x9) = CONST 
    0x485: v485 = SLOAD v483(0x9)
    0x486: v486(0x1) = CONST 
    0x488: v488(0xa0) = CONST 
    0x48a: v48a(0x2) = CONST 
    0x48c: v48c(0x10000000000000000000000000000000000000000) = EXP v48a(0x2), v488(0xa0)
    0x48d: v48d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48c(0x10000000000000000000000000000000000000000), v486(0x1)
    0x48e: v48e = CALLER 
    0x48f: v48f = AND v48e, v48d(0xffffffffffffffffffffffffffffffffffffffff)
    0x490: v490(0x0) = CONST 
    0x494: MSTORE v490(0x0), v48f
    0x495: v495(0xa) = CONST 
    0x497: v497(0x20) = CONST 
    0x499: MSTORE v497(0x20), v495(0xa)
    0x49a: v49a(0x40) = CONST 
    0x49d: v49d = SHA3 v490(0x0), v49a(0x40)
    0x49e: v49e = SLOAD v49d
    0x49f: v49f(0xffffffff) = CONST 
    0x4a4: v4a4(0x10000000000000000000000000000000000000000) = CONST 
    0x4bc: v4bc = DIV v485, v4a4(0x10000000000000000000000000000000000000000)
    0x4be: v4be = AND v49f(0xffffffff), v4bc
    0x4c0: v4c0 = AND v49f(0xffffffff), v49e
    0x4c1: v4c1 = LT v4c0, v4be
    0x4c2: v4c2 = ISZERO v4c1
    0x331a: v331a(0x4c3) = CONST 
    0x333a: JUMP v331a(0x4c3)

    Begin block 0x4c3
    prev=[0x456, 0x482], succ=[0x4c9, 0x4cd]
    =================================
    0x4c3_0x0: v4c3_0 = PHI v47b, v4c2
    0x4c4: v4c4 = ISZERO v4c3_0
    0x4c5: v4c5(0x4cd) = CONST 
    0x4c8: JUMPI v4c5(0x4cd), v4c4

    Begin block 0x4c9
    prev=[0x4c3], succ=[]
    =================================
    0x4c9: v4c9(0x0) = CONST 
    0x4cc: REVERT v4c9(0x0), v4c9(0x0)

    Begin block 0x4cd
    prev=[0x4c3], succ=[0x4e8]
    =================================
    0x4ce: v4ce(0x9) = CONST 
    0x4d0: v4d0 = SLOAD v4ce(0x9)
    0x4d1: v4d1(0x6) = CONST 
    0x4d3: v4d3 = SLOAD v4d1(0x6)
    0x4d4: v4d4(0x4e8) = CONST 
    0x4d8: v4d8(0x1) = CONST 
    0x4da: v4da(0xa0) = CONST 
    0x4dc: v4dc(0x2) = CONST 
    0x4de: v4de(0x10000000000000000000000000000000000000000) = EXP v4dc(0x2), v4da(0xa0)
    0x4df: v4df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4de(0x10000000000000000000000000000000000000000), v4d8(0x1)
    0x4e0: v4e0 = AND v4df(0xffffffffffffffffffffffffffffffffffffffff), v4d0
    0x4e2: v4e2 = CALLER 
    0x4e4: v4e4(0x96d) = CONST 
    0x4e7: CALLPRIVATE v4e4(0x96d), v4d3, v4e2, v4e0, v4d4(0x4e8)

    Begin block 0x4e8
    prev=[0x4cd], succ=[]
    =================================
    0x4e9: v4e9 = CALLER 
    0x4ea: v4ea(0x1) = CONST 
    0x4ec: v4ec(0xa0) = CONST 
    0x4ee: v4ee(0x2) = CONST 
    0x4f0: v4f0(0x10000000000000000000000000000000000000000) = EXP v4ee(0x2), v4ec(0xa0)
    0x4f1: v4f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f0(0x10000000000000000000000000000000000000000), v4ea(0x1)
    0x4f2: v4f2 = AND v4f1(0xffffffffffffffffffffffffffffffffffffffff), v4e9
    0x4f3: v4f3(0x0) = CONST 
    0x4f7: MSTORE v4f3(0x0), v4f2
    0x4f8: v4f8(0xa) = CONST 
    0x4fa: v4fa(0x20) = CONST 
    0x4fc: MSTORE v4fa(0x20), v4f8(0xa)
    0x4fd: v4fd(0x40) = CONST 
    0x502: v502 = SHA3 v4f3(0x0), v4fd(0x40)
    0x504: v504 = SLOAD v502
    0x505: v505(0xffffffff) = CONST 
    0x50a: v50a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000) = NOT v505(0xffffffff)
    0x50c: v50c = AND v504, v50a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000)
    0x50d: v50d(0x1) = CONST 
    0x50f: v50f(0xffffffff) = CONST 
    0x516: v516 = AND v50f(0xffffffff), v504
    0x517: v517 = ADD v516, v50d(0x1)
    0x519: v519 = AND v50f(0xffffffff), v517
    0x51a: v51a = OR v519, v50c
    0x51e: SSTORE v502, v51a
    0x51f: v51f(0x6) = CONST 
    0x521: v521 = SLOAD v51f(0x6)
    0x523: v523 = AND v51a, v50f(0xffffffff)
    0x526: v526(0xcce6ff7d594e7067a58df51c8588740b7c8b42537da7262add9823085de82e48) = CONST 
    0x549: v549 = MLOAD v4fd(0x40)
    0x54c: MSTORE v549, v521
    0x54d: v54d(0x20) = CONST 
    0x54f: v54f = ADD v54d(0x20), v549
    0x550: v550(0x40) = CONST 
    0x552: v552 = MLOAD v550(0x40)
    0x555: v555 = SUB v54f, v552
    0x557: LOG3 v552, v555, v526(0xcce6ff7d594e7067a58df51c8588740b7c8b42537da7262add9823085de82e48), v4f2, v523
    0x558: RETURNPRIVATE v42carg0

}

function 0x621(v621arg0) private {
    Begin block 0x621
    prev=[], succ=[0x671, 0xe279]
    =================================
    0x622: v622(0x0) = CONST 
    0x625: v625 = SLOAD v622(0x0)
    0x626: v626(0x1) = CONST 
    0x629: v629(0x1) = CONST 
    0x62b: v62b = AND v629(0x1), v625
    0x62c: v62c = ISZERO v62b
    0x62d: v62d(0x100) = CONST 
    0x630: v630 = MUL v62d(0x100), v62c
    0x631: v631 = SUB v630, v626(0x1)
    0x632: v632 = AND v631, v625
    0x633: v633(0x2) = CONST 
    0x636: v636 = DIV v632, v633(0x2)
    0x638: v638(0x1f) = CONST 
    0x63a: v63a = ADD v638(0x1f), v636
    0x63b: v63b(0x20) = CONST 
    0x63f: v63f = DIV v63a, v63b(0x20)
    0x640: v640 = MUL v63f, v63b(0x20)
    0x641: v641(0x20) = CONST 
    0x643: v643 = ADD v641(0x20), v640
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x649: v649 = ADD v646, v643
    0x64a: v64a(0x40) = CONST 
    0x64c: MSTORE v64a(0x40), v649
    0x653: MSTORE v646, v636
    0x654: v654(0x20) = CONST 
    0x656: v656 = ADD v654(0x20), v646
    0x659: v659 = SLOAD v622(0x0)
    0x65a: v65a(0x1) = CONST 
    0x65d: v65d(0x1) = CONST 
    0x65f: v65f = AND v65d(0x1), v659
    0x660: v660 = ISZERO v65f
    0x661: v661(0x100) = CONST 
    0x664: v664 = MUL v661(0x100), v660
    0x665: v665 = SUB v664, v65a(0x1)
    0x666: v666 = AND v665, v659
    0x667: v667(0x2) = CONST 
    0x66a: v66a = DIV v666, v667(0x2)
    0x66c: v66c = ISZERO v66a
    0x66d: v66d(0xe279) = CONST 
    0x670: JUMPI v66d(0xe279), v66c

    Begin block 0x671
    prev=[0x621], succ=[0x679, 0x68c0x621]
    =================================
    0x672: v672(0x1f) = CONST 
    0x674: v674 = LT v672(0x1f), v66a
    0x675: v675(0x68c) = CONST 
    0x678: JUMPI v675(0x68c), v674

    Begin block 0x679
    prev=[0x671], succ=[0xe2a0]
    =================================
    0x679: v679(0x100) = CONST 
    0x67e: v67e = SLOAD v622(0x0)
    0x67f: v67f = DIV v67e, v679(0x100)
    0x680: v680 = MUL v67f, v679(0x100)
    0x682: MSTORE v656, v680
    0x684: v684(0x20) = CONST 
    0x686: v686 = ADD v684(0x20), v656
    0x688: v688(0xe2a0) = CONST 
    0x68b: JUMP v688(0xe2a0)

    Begin block 0xe2a0
    prev=[0x679], succ=[]
    =================================
    0xe2a7: RETURNPRIVATE v621arg0, v646, v621arg0

    Begin block 0x68c0x621
    prev=[0x671], succ=[0x69a0x621]
    =================================
    0x68e0x621: v62168e = ADD v656, v66a
    0x6910x621: v621691(0x0) = CONST 
    0x6930x621: MSTORE v621691(0x0), v622(0x0)
    0x6940x621: v621694(0x20) = CONST 
    0x6960x621: v621696(0x0) = CONST 
    0x6980x621: v621698 = SHA3 v621696(0x0), v621694(0x20)
    0x511a0x621: v621511a(0x69a) = CONST 
    0x513a0x621: JUMP v621511a(0x69a)

    Begin block 0x69a0x621
    prev=[0x69a0x621, 0x68c0x621], succ=[0x69a0x621, 0x6ae0x621]
    =================================
    0x69a0x621_0x0: v69a621_0 = PHI v656, v6216a6
    0x69a0x621_0x1: v69a621_1 = PHI v621698, v6216a2
    0x69c0x621: v62169c = SLOAD v69a621_1
    0x69e0x621: MSTORE v69a621_0, v62169c
    0x6a00x621: v6216a0(0x1) = CONST 
    0x6a20x621: v6216a2 = ADD v6216a0(0x1), v69a621_1
    0x6a40x621: v6216a4(0x20) = CONST 
    0x6a60x621: v6216a6 = ADD v6216a4(0x20), v69a621_0
    0x6a90x621: v6216a9 = GT v62168e, v6216a6
    0x6aa0x621: v6216aa(0x69a) = CONST 
    0x6ad0x621: JUMPI v6216aa(0x69a), v6216a9

    Begin block 0x6ae0x621
    prev=[0x69a0x621], succ=[0xe3150x621]
    =================================
    0x6b00x621: v6216b0 = SUB v6216a6, v62168e
    0x6b10x621: v6216b1(0x1f) = CONST 
    0x6b30x621: v6216b3 = AND v6216b1(0x1f), v6216b0
    0x6b50x621: v6216b5 = ADD v62168e, v6216b3
    0x5b1a0x621: v6215b1a(0xe315) = CONST 
    0x5b3a0x621: JUMP v6215b1a(0xe315)

    Begin block 0xe3150x621
    prev=[0x6ae0x621], succ=[]
    =================================
    0xe31c0x621: RETURNPRIVATE v621arg0, v646, v621arg0

    Begin block 0xe279
    prev=[0x621], succ=[]
    =================================
    0xe280: RETURNPRIVATE v621arg0, v646, v621arg0

}

function 0x857(v857arg0) private {
    Begin block 0x857
    prev=[], succ=[0x8a7, 0xe2c7]
    =================================
    0x858: v858(0x1) = CONST 
    0x85b: v85b = SLOAD v858(0x1)
    0x85c: v85c(0x1) = CONST 
    0x85f: v85f(0x1) = CONST 
    0x861: v861 = AND v85f(0x1), v85b
    0x862: v862 = ISZERO v861
    0x863: v863(0x100) = CONST 
    0x866: v866 = MUL v863(0x100), v862
    0x867: v867 = SUB v866, v85c(0x1)
    0x868: v868 = AND v867, v85b
    0x869: v869(0x2) = CONST 
    0x86c: v86c = DIV v868, v869(0x2)
    0x86e: v86e(0x1f) = CONST 
    0x870: v870 = ADD v86e(0x1f), v86c
    0x871: v871(0x20) = CONST 
    0x875: v875 = DIV v870, v871(0x20)
    0x876: v876 = MUL v875, v871(0x20)
    0x877: v877(0x20) = CONST 
    0x879: v879 = ADD v877(0x20), v876
    0x87a: v87a(0x40) = CONST 
    0x87c: v87c = MLOAD v87a(0x40)
    0x87f: v87f = ADD v87c, v879
    0x880: v880(0x40) = CONST 
    0x882: MSTORE v880(0x40), v87f
    0x889: MSTORE v87c, v86c
    0x88a: v88a(0x20) = CONST 
    0x88c: v88c = ADD v88a(0x20), v87c
    0x88f: v88f = SLOAD v858(0x1)
    0x890: v890(0x1) = CONST 
    0x893: v893(0x1) = CONST 
    0x895: v895 = AND v893(0x1), v88f
    0x896: v896 = ISZERO v895
    0x897: v897(0x100) = CONST 
    0x89a: v89a = MUL v897(0x100), v896
    0x89b: v89b = SUB v89a, v890(0x1)
    0x89c: v89c = AND v89b, v88f
    0x89d: v89d(0x2) = CONST 
    0x8a0: v8a0 = DIV v89c, v89d(0x2)
    0x8a2: v8a2 = ISZERO v8a0
    0x8a3: v8a3(0xe2c7) = CONST 
    0x8a6: JUMPI v8a3(0xe2c7), v8a2

    Begin block 0x8a7
    prev=[0x857], succ=[0x8af, 0x68c0x857]
    =================================
    0x8a8: v8a8(0x1f) = CONST 
    0x8aa: v8aa = LT v8a8(0x1f), v8a0
    0x8ab: v8ab(0x68c) = CONST 
    0x8ae: JUMPI v8ab(0x68c), v8aa

    Begin block 0x8af
    prev=[0x8a7], succ=[0xe2ee]
    =================================
    0x8af: v8af(0x100) = CONST 
    0x8b4: v8b4 = SLOAD v858(0x1)
    0x8b5: v8b5 = DIV v8b4, v8af(0x100)
    0x8b6: v8b6 = MUL v8b5, v8af(0x100)
    0x8b8: MSTORE v88c, v8b6
    0x8ba: v8ba(0x20) = CONST 
    0x8bc: v8bc = ADD v8ba(0x20), v88c
    0x8be: v8be(0xe2ee) = CONST 
    0x8c1: JUMP v8be(0xe2ee)

    Begin block 0xe2ee
    prev=[0x8af], succ=[]
    =================================
    0xe2f5: RETURNPRIVATE v857arg0, v87c, v857arg0

    Begin block 0x68c0x857
    prev=[0x8a7], succ=[0x69a0x857]
    =================================
    0x68e0x857: v85768e = ADD v88c, v8a0
    0x6910x857: v857691(0x0) = CONST 
    0x6930x857: MSTORE v857691(0x0), v858(0x1)
    0x6940x857: v857694(0x20) = CONST 
    0x6960x857: v857696(0x0) = CONST 
    0x6980x857: v857698 = SHA3 v857696(0x0), v857694(0x20)
    0x511a0x857: v857511a(0x69a) = CONST 
    0x513a0x857: JUMP v857511a(0x69a)

    Begin block 0x69a0x857
    prev=[0x69a0x857, 0x68c0x857], succ=[0x6ae0x857, 0x69a0x857]
    =================================
    0x69a0x857_0x0: v69a857_0 = PHI v88c, v8576a6
    0x69a0x857_0x1: v69a857_1 = PHI v857698, v8576a2
    0x69c0x857: v85769c = SLOAD v69a857_1
    0x69e0x857: MSTORE v69a857_0, v85769c
    0x6a00x857: v8576a0(0x1) = CONST 
    0x6a20x857: v8576a2 = ADD v8576a0(0x1), v69a857_1
    0x6a40x857: v8576a4(0x20) = CONST 
    0x6a60x857: v8576a6 = ADD v8576a4(0x20), v69a857_0
    0x6a90x857: v8576a9 = GT v85768e, v8576a6
    0x6aa0x857: v8576aa(0x69a) = CONST 
    0x6ad0x857: JUMPI v8576aa(0x69a), v8576a9

    Begin block 0x6ae0x857
    prev=[0x69a0x857], succ=[0xe3150x857]
    =================================
    0x6b00x857: v8576b0 = SUB v8576a6, v85768e
    0x6b10x857: v8576b1(0x1f) = CONST 
    0x6b30x857: v8576b3 = AND v8576b1(0x1f), v8576b0
    0x6b50x857: v8576b5 = ADD v85768e, v8576b3
    0x5b1a0x857: v8575b1a(0xe315) = CONST 
    0x5b3a0x857: JUMP v8575b1a(0xe315)

    Begin block 0xe3150x857
    prev=[0x6ae0x857], succ=[]
    =================================
    0xe31c0x857: RETURNPRIVATE v857arg0, v87c, v857arg0

    Begin block 0xe2c7
    prev=[0x857], succ=[]
    =================================
    0xe2ce: RETURNPRIVATE v857arg0, v87c, v857arg0

}

function 0x96d(v96darg0, v96darg1, v96darg2, v96darg3) private {
    Begin block 0x96d
    prev=[], succ=[0x980, 0x984]
    =================================
    0x96e: v96e(0x0) = CONST 
    0x970: v970(0x1) = CONST 
    0x972: v972(0xa0) = CONST 
    0x974: v974(0x2) = CONST 
    0x976: v976(0x10000000000000000000000000000000000000000) = EXP v974(0x2), v972(0xa0)
    0x977: v977(0xffffffffffffffffffffffffffffffffffffffff) = SUB v976(0x10000000000000000000000000000000000000000), v970(0x1)
    0x979: v979 = AND v96darg1, v977(0xffffffffffffffffffffffffffffffffffffffff)
    0x97a: v97a = ISZERO v979
    0x97b: v97b = ISZERO v97a
    0x97c: v97c(0x984) = CONST 
    0x97f: JUMPI v97c(0x984), v97b

    Begin block 0x980
    prev=[0x96d], succ=[]
    =================================
    0x980: v980(0x0) = CONST 
    0x983: REVERT v980(0x0), v980(0x0)

    Begin block 0x984
    prev=[0x96d], succ=[0x9a6, 0x9aa]
    =================================
    0x985: v985(0x1) = CONST 
    0x987: v987(0xa0) = CONST 
    0x989: v989(0x2) = CONST 
    0x98b: v98b(0x10000000000000000000000000000000000000000) = EXP v989(0x2), v987(0xa0)
    0x98c: v98c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v98b(0x10000000000000000000000000000000000000000), v985(0x1)
    0x98e: v98e = AND v96darg2, v98c(0xffffffffffffffffffffffffffffffffffffffff)
    0x98f: v98f(0x0) = CONST 
    0x993: MSTORE v98f(0x0), v98e
    0x994: v994(0x4) = CONST 
    0x996: v996(0x20) = CONST 
    0x998: MSTORE v996(0x20), v994(0x4)
    0x999: v999(0x40) = CONST 
    0x99c: v99c = SHA3 v98f(0x0), v999(0x40)
    0x99d: v99d = SLOAD v99c
    0x9a0: v9a0 = LT v99d, v96darg0
    0x9a1: v9a1 = ISZERO v9a0
    0x9a2: v9a2(0x9aa) = CONST 
    0x9a5: JUMPI v9a2(0x9aa), v9a1

    Begin block 0x9a6
    prev=[0x984], succ=[]
    =================================
    0x9a6: v9a6(0x0) = CONST 
    0x9a9: REVERT v9a6(0x0), v9a6(0x0)

    Begin block 0x9aa
    prev=[0x984], succ=[0x9cc, 0x9d0]
    =================================
    0x9ab: v9ab(0x1) = CONST 
    0x9ad: v9ad(0xa0) = CONST 
    0x9af: v9af(0x2) = CONST 
    0x9b1: v9b1(0x10000000000000000000000000000000000000000) = EXP v9af(0x2), v9ad(0xa0)
    0x9b2: v9b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b1(0x10000000000000000000000000000000000000000), v9ab(0x1)
    0x9b4: v9b4 = AND v96darg1, v9b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x9b5: v9b5(0x0) = CONST 
    0x9b9: MSTORE v9b5(0x0), v9b4
    0x9ba: v9ba(0x4) = CONST 
    0x9bc: v9bc(0x20) = CONST 
    0x9be: MSTORE v9bc(0x20), v9ba(0x4)
    0x9bf: v9bf(0x40) = CONST 
    0x9c2: v9c2 = SHA3 v9b5(0x0), v9bf(0x40)
    0x9c3: v9c3 = SLOAD v9c2
    0x9c6: v9c6 = ADD v9c3, v96darg0
    0x9c7: v9c7 = GT v9c6, v9c3
    0x9c8: v9c8(0x9d0) = CONST 
    0x9cb: JUMPI v9c8(0x9d0), v9c7

    Begin block 0x9cc
    prev=[0x9aa], succ=[]
    =================================
    0x9cc: v9cc(0x0) = CONST 
    0x9cf: REVERT v9cc(0x0), v9cc(0x0)

    Begin block 0x9d0
    prev=[0x9aa], succ=[0xa10, 0xa11]
    =================================
    0x9d2: v9d2(0x1) = CONST 
    0x9d4: v9d4(0xa0) = CONST 
    0x9d6: v9d6(0x2) = CONST 
    0x9d8: v9d8(0x10000000000000000000000000000000000000000) = EXP v9d6(0x2), v9d4(0xa0)
    0x9d9: v9d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d8(0x10000000000000000000000000000000000000000), v9d2(0x1)
    0x9dc: v9dc = AND v9d9(0xffffffffffffffffffffffffffffffffffffffff), v96darg1
    0x9dd: v9dd(0x0) = CONST 
    0x9e1: MSTORE v9dd(0x0), v9dc
    0x9e2: v9e2(0x4) = CONST 
    0x9e4: v9e4(0x20) = CONST 
    0x9e6: MSTORE v9e4(0x20), v9e2(0x4)
    0x9e7: v9e7(0x40) = CONST 
    0x9eb: v9eb = SHA3 v9dd(0x0), v9e7(0x40)
    0x9ed: v9ed = SLOAD v9eb
    0x9f0: v9f0 = AND v96darg2, v9d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f2: MSTORE v9dd(0x0), v9f0
    0x9f4: v9f4 = SHA3 v9dd(0x0), v9e7(0x40)
    0x9f6: v9f6 = SLOAD v9f4
    0x9f9: v9f9 = SUB v9f6, v96darg0
    0x9fb: SSTORE v9f4, v9f9
    0x9fd: v9fd = SLOAD v9eb
    0x9ff: v9ff = ADD v96darg0, v9fd
    0xa03: SSTORE v9eb, v9ff
    0xa05: va05 = SLOAD v9f4
    0xa07: va07 = ADD v9ed, v9f6
    0xa09: va09 = ADD va05, v9ff
    0xa0b: va0b = EQ va07, va09
    0xa0c: va0c(0xa11) = CONST 
    0xa0f: JUMPI va0c(0xa11), va0b

    Begin block 0xa10
    prev=[0x9d0], succ=[]
    =================================
    0xa10: THROW 

    Begin block 0xa11
    prev=[0x9d0], succ=[]
    =================================
    0xa13: va13(0x1) = CONST 
    0xa15: va15(0xa0) = CONST 
    0xa17: va17(0x2) = CONST 
    0xa19: va19(0x10000000000000000000000000000000000000000) = EXP va17(0x2), va15(0xa0)
    0xa1a: va1a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va19(0x10000000000000000000000000000000000000000), va13(0x1)
    0xa1b: va1b = AND va1a(0xffffffffffffffffffffffffffffffffffffffff), v96darg1
    0xa1d: va1d(0x1) = CONST 
    0xa1f: va1f(0xa0) = CONST 
    0xa21: va21(0x2) = CONST 
    0xa23: va23(0x10000000000000000000000000000000000000000) = EXP va21(0x2), va1f(0xa0)
    0xa24: va24(0xffffffffffffffffffffffffffffffffffffffff) = SUB va23(0x10000000000000000000000000000000000000000), va1d(0x1)
    0xa25: va25 = AND va24(0xffffffffffffffffffffffffffffffffffffffff), v96darg2
    0xa26: va26(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa48: va48(0x40) = CONST 
    0xa4a: va4a = MLOAD va48(0x40)
    0xa4d: MSTORE va4a, v96darg0
    0xa4e: va4e(0x20) = CONST 
    0xa50: va50 = ADD va4e(0x20), va4a
    0xa51: va51(0x40) = CONST 
    0xa53: va53 = MLOAD va51(0x40)
    0xa56: va56 = SUB va50, va53
    0xa58: LOG3 va53, va56, va26(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va25, va1b
    0xa5d: RETURNPRIVATE v96darg3

}

