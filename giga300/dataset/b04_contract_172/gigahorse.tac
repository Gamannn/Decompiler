// ---- Gigahorse recovered facts ----
// Contract: b04_contract_172
// Public functions (27):
//   CandyDropIsOpen()  [0x2c5e52d1]
//   CandyDropOpen(bool)  [0x2f377902]
//   CandyRate()  [0xf1c7689e]
//   ExchangeRate()  [0x4438c8ab]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   blacklist(address)  [0xf9f92be4]
//   burnTokens(uint256)  [0x6d1b229d]
//   changeOwner(address)  [0xa6f9dae1]
//   crowdsaleIsOpen()  [0x83349122]
//   crowdsaleOpen(bool)  [0xc1a12d66]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   mintTokens(address,uint256)  [0xf0dda65c]
//   multisigAddress()  [0x5462870d]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   setExchangeRate(uint256)  [0xdb068e0e]
//   symbol()  [0x95d89b41]
//   totalDistributed()  [0xefca2eed]
//   totalRemainSupply()  [0x32cd0b3d]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw(address)  [0x51cff8d9]
// Storage (11 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x6, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x6_1_1]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
// Access-guarded functions (8):
//   CandyDropOpen(bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   burnTokens(uint256) guarded by 0x7
//   burnTokens(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   changeOwner(address) guarded by stor0x1_0_19 [owner/access-guarded]
//   crowdsaleOpen(bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by 0x7
//   fallback() guarded by 0x9
//   setExchangeRate(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x7
//   transferFrom(address,address,uint256) guarded by 0x8
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x21528]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x10728: v10728(0x21528) = CONST 
    0x10748: JUMPI v10728(0x21528), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x21f28]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x11128: v11128(0x21f28) = CONST 
    0x11148: JUMPI v11128(0x21f28), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x22928]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x11b28: v11b28(0x22928) = CONST 
    0x11b48: JUMPI v11b28(0x22928), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x23328]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x12528: v12528(0x23328) = CONST 
    0x12548: JUMPI v12528(0x23328), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x23d28]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x12f28: v12f28(0x23d28) = CONST 
    0x12f48: JUMPI v12f28(0x23d28), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x24728]
    =================================
    0x63: v63(0x2c5e52d1) = CONST 
    0x68: v68 = EQ v63(0x2c5e52d1), v35
    0x13928: v13928(0x24728) = CONST 
    0x13948: JUMPI v13928(0x24728), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x25128]
    =================================
    0x6e: v6e(0x2f377902) = CONST 
    0x73: v73 = EQ v6e(0x2f377902), v35
    0x14328: v14328(0x25128) = CONST 
    0x14348: JUMPI v14328(0x25128), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x25b28]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x14d28: v14d28(0x25b28) = CONST 
    0x14d48: JUMPI v14d28(0x25b28), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x26528]
    =================================
    0x84: v84(0x32cd0b3d) = CONST 
    0x89: v89 = EQ v84(0x32cd0b3d), v35
    0x15728: v15728(0x26528) = CONST 
    0x15748: JUMPI v15728(0x26528), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x26f28]
    =================================
    0x8f: v8f(0x4438c8ab) = CONST 
    0x94: v94 = EQ v8f(0x4438c8ab), v35
    0x16128: v16128(0x26f28) = CONST 
    0x16148: JUMPI v16128(0x26f28), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x27928]
    =================================
    0x9a: v9a(0x51cff8d9) = CONST 
    0x9f: v9f = EQ v9a(0x51cff8d9), v35
    0x16b28: v16b28(0x27928) = CONST 
    0x16b48: JUMPI v16b28(0x27928), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x28328]
    =================================
    0xa5: va5(0x5462870d) = CONST 
    0xaa: vaa = EQ va5(0x5462870d), v35
    0x17528: v17528(0x28328) = CONST 
    0x17548: JUMPI v17528(0x28328), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x28d28]
    =================================
    0xb0: vb0(0x6d1b229d) = CONST 
    0xb5: vb5 = EQ vb0(0x6d1b229d), v35
    0x17f28: v17f28(0x28d28) = CONST 
    0x17f48: JUMPI v17f28(0x28d28), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x29728]
    =================================
    0xbb: vbb(0x70a08231) = CONST 
    0xc0: vc0 = EQ vbb(0x70a08231), v35
    0x18928: v18928(0x29728) = CONST 
    0x18948: JUMPI v18928(0x29728), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2a128]
    =================================
    0xc6: vc6(0x83349122) = CONST 
    0xcb: vcb = EQ vc6(0x83349122), v35
    0x19328: v19328(0x2a128) = CONST 
    0x19348: JUMPI v19328(0x2a128), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2ab28]
    =================================
    0xd1: vd1(0x8da5cb5b) = CONST 
    0xd6: vd6 = EQ vd1(0x8da5cb5b), v35
    0x19d28: v19d28(0x2ab28) = CONST 
    0x19d48: JUMPI v19d28(0x2ab28), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2b528]
    =================================
    0xdc: vdc(0x95d89b41) = CONST 
    0xe1: ve1 = EQ vdc(0x95d89b41), v35
    0x1a728: v1a728(0x2b528) = CONST 
    0x1a748: JUMPI v1a728(0x2b528), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2bf28]
    =================================
    0xe7: ve7(0xa6f9dae1) = CONST 
    0xec: vec = EQ ve7(0xa6f9dae1), v35
    0x1b128: v1b128(0x2bf28) = CONST 
    0x1b148: JUMPI v1b128(0x2bf28), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2c928]
    =================================
    0xf2: vf2(0xa9059cbb) = CONST 
    0xf7: vf7 = EQ vf2(0xa9059cbb), v35
    0x1bb28: v1bb28(0x2c928) = CONST 
    0x1bb48: JUMPI v1bb28(0x2c928), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2d328]
    =================================
    0xfd: vfd(0xc1a12d66) = CONST 
    0x102: v102 = EQ vfd(0xc1a12d66), v35
    0x1c528: v1c528(0x2d328) = CONST 
    0x1c548: JUMPI v1c528(0x2d328), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2dd28]
    =================================
    0x108: v108(0xcae9ca51) = CONST 
    0x10d: v10d = EQ v108(0xcae9ca51), v35
    0x1cf28: v1cf28(0x2dd28) = CONST 
    0x1cf48: JUMPI v1cf28(0x2dd28), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x2e728]
    =================================
    0x113: v113(0xdb068e0e) = CONST 
    0x118: v118 = EQ v113(0xdb068e0e), v35
    0x1d928: v1d928(0x2e728) = CONST 
    0x1d948: JUMPI v1d928(0x2e728), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x2f128]
    =================================
    0x11e: v11e(0xdd62ed3e) = CONST 
    0x123: v123 = EQ v11e(0xdd62ed3e), v35
    0x1e328: v1e328(0x2f128) = CONST 
    0x1e348: JUMPI v1e328(0x2f128), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x2fb28]
    =================================
    0x129: v129(0xefca2eed) = CONST 
    0x12e: v12e = EQ v129(0xefca2eed), v35
    0x1ed28: v1ed28(0x2fb28) = CONST 
    0x1ed48: JUMPI v1ed28(0x2fb28), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x30528]
    =================================
    0x134: v134(0xf0dda65c) = CONST 
    0x139: v139 = EQ v134(0xf0dda65c), v35
    0x1f728: v1f728(0x30528) = CONST 
    0x1f748: JUMPI v1f728(0x30528), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x30f28]
    =================================
    0x13f: v13f(0xf1c7689e) = CONST 
    0x144: v144 = EQ v13f(0xf1c7689e), v35
    0x20128: v20128(0x30f28) = CONST 
    0x20148: JUMPI v20128(0x30f28), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x21528, 0x31928]
    =================================
    0x14a: v14a(0xf9f92be4) = CONST 
    0x14f: v14f = EQ v14a(0xf9f92be4), v35
    0x20b28: v20b28(0x31928) = CONST 
    0x20b48: JUMPI v20b28(0x31928), v14f

    Begin block 0x21528
    prev=[0x0, 0x149], succ=[]
    =================================
    0x21548: v21548(0x154) = CONST 
    0x21568: CALLPRIVATE v21548(0x154)

    Begin block 0x31928
    prev=[0x149], succ=[]
    =================================
    0x31948: v31948(0x95a) = CONST 
    0x31968: CALLPRIVATE v31948(0x95a)

    Begin block 0x30f28
    prev=[0x13e], succ=[]
    =================================
    0x30f48: v30f48(0x931) = CONST 
    0x30f68: CALLPRIVATE v30f48(0x931)

    Begin block 0x30528
    prev=[0x133], succ=[]
    =================================
    0x30548: v30548(0x8ef) = CONST 
    0x30568: CALLPRIVATE v30548(0x8ef)

    Begin block 0x2fb28
    prev=[0x128], succ=[]
    =================================
    0x2fb48: v2fb48(0x8c6) = CONST 
    0x2fb68: CALLPRIVATE v2fb48(0x8c6)

    Begin block 0x2f128
    prev=[0x11d], succ=[]
    =================================
    0x2f148: v2f148(0x85a) = CONST 
    0x2f168: CALLPRIVATE v2f148(0x85a)

    Begin block 0x2e728
    prev=[0x112], succ=[]
    =================================
    0x2e748: v2e748(0x837) = CONST 
    0x2e768: CALLPRIVATE v2e748(0x837)

    Begin block 0x2dd28
    prev=[0x107], succ=[]
    =================================
    0x2dd48: v2dd48(0x79a) = CONST 
    0x2dd68: CALLPRIVATE v2dd48(0x79a)

    Begin block 0x2d328
    prev=[0xfc], succ=[]
    =================================
    0x2d348: v2d348(0x775) = CONST 
    0x2d368: CALLPRIVATE v2d348(0x775)

    Begin block 0x2c928
    prev=[0xf1], succ=[]
    =================================
    0x2c948: v2c948(0x71b) = CONST 
    0x2c968: CALLPRIVATE v2c948(0x71b)

    Begin block 0x2bf28
    prev=[0xe6], succ=[]
    =================================
    0x2bf48: v2bf48(0x6e2) = CONST 
    0x2bf68: CALLPRIVATE v2bf48(0x6e2)

    Begin block 0x2b528
    prev=[0xdb], succ=[]
    =================================
    0x2b548: v2b548(0x654) = CONST 
    0x2b568: CALLPRIVATE v2b548(0x654)

    Begin block 0x2ab28
    prev=[0xd0], succ=[]
    =================================
    0x2ab48: v2ab48(0x5ff) = CONST 
    0x2ab68: CALLPRIVATE v2ab48(0x5ff)

    Begin block 0x2a128
    prev=[0xc5], succ=[]
    =================================
    0x2a148: v2a148(0x5d2) = CONST 
    0x2a168: CALLPRIVATE v2a148(0x5d2)

    Begin block 0x29728
    prev=[0xba], succ=[]
    =================================
    0x29748: v29748(0x585) = CONST 
    0x29768: CALLPRIVATE v29748(0x585)

    Begin block 0x28d28
    prev=[0xaf], succ=[]
    =================================
    0x28d48: v28d48(0x562) = CONST 
    0x28d68: CALLPRIVATE v28d48(0x562)

    Begin block 0x28328
    prev=[0xa4], succ=[]
    =================================
    0x28348: v28348(0x50d) = CONST 
    0x28368: CALLPRIVATE v28348(0x50d)

    Begin block 0x27928
    prev=[0x99], succ=[]
    =================================
    0x27948: v27948(0x4d4) = CONST 
    0x27968: CALLPRIVATE v27948(0x4d4)

    Begin block 0x26f28
    prev=[0x8e], succ=[]
    =================================
    0x26f48: v26f48(0x4ab) = CONST 
    0x26f68: CALLPRIVATE v26f48(0x4ab)

    Begin block 0x26528
    prev=[0x83], succ=[]
    =================================
    0x26548: v26548(0x482) = CONST 
    0x26568: CALLPRIVATE v26548(0x482)

    Begin block 0x25b28
    prev=[0x78], succ=[]
    =================================
    0x25b48: v25b48(0x459) = CONST 
    0x25b68: CALLPRIVATE v25b48(0x459)

    Begin block 0x25128
    prev=[0x6d], succ=[]
    =================================
    0x25148: v25148(0x434) = CONST 
    0x25168: CALLPRIVATE v25148(0x434)

    Begin block 0x24728
    prev=[0x62], succ=[]
    =================================
    0x24748: v24748(0x407) = CONST 
    0x24768: CALLPRIVATE v24748(0x407)

    Begin block 0x23d28
    prev=[0x57], succ=[]
    =================================
    0x23d48: v23d48(0x38e) = CONST 
    0x23d68: CALLPRIVATE v23d48(0x38e)

    Begin block 0x23328
    prev=[0x4c], succ=[]
    =================================
    0x23348: v23348(0x365) = CONST 
    0x23368: CALLPRIVATE v23348(0x365)

    Begin block 0x22928
    prev=[0x41], succ=[]
    =================================
    0x22948: v22948(0x30b) = CONST 
    0x22968: CALLPRIVATE v22948(0x30b)

    Begin block 0x21f28
    prev=[0xd], succ=[]
    =================================
    0x21f48: v21f48(0x27d) = CONST 
    0x21f68: CALLPRIVATE v21f48(0x27d)

}

function 0x1012(v1012arg0, v1012arg1) private {
    Begin block 0x1012
    prev=[], succ=[0x106a, 0x106e]
    =================================
    0x1013: v1013(0x1) = CONST 
    0x1015: v1015(0x0) = CONST 
    0x1018: v1018 = SLOAD v1013(0x1)
    0x101a: v101a(0x100) = CONST 
    0x101d: v101d(0x1) = EXP v101a(0x100), v1015(0x0)
    0x101f: v101f = DIV v1018, v101d(0x1)
    0x1020: v1020(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1035: v1035 = AND v1020(0xffffffffffffffffffffffffffffffffffffffff), v101f
    0x1036: v1036(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104b: v104b = AND v1036(0xffffffffffffffffffffffffffffffffffffffff), v1035
    0x104c: v104c = CALLER 
    0x104d: v104d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1062: v1062 = AND v104d(0xffffffffffffffffffffffffffffffffffffffff), v104c
    0x1063: v1063 = EQ v1062, v104b
    0x1064: v1064 = ISZERO v1063
    0x1065: v1065 = ISZERO v1064
    0x1066: v1066(0x106e) = CONST 
    0x1069: JUMPI v1066(0x106e), v1065

    Begin block 0x106a
    prev=[0x1012], succ=[]
    =================================
    0x106a: v106a(0x0) = CONST 
    0x106d: REVERT v106a(0x0), v106a(0x0)

    Begin block 0x106e
    prev=[0x1012], succ=[0x1090, 0x1094]
    =================================
    0x106f: v106f(0x0) = CONST 
    0x1072: v1072(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1087: v1087 = AND v1072(0xffffffffffffffffffffffffffffffffffffffff), v1012arg0
    0x1088: v1088 = EQ v1087, v106f(0x0)
    0x1089: v1089 = ISZERO v1088
    0x108a: v108a = ISZERO v1089
    0x108b: v108b = ISZERO v108a
    0x108c: v108c(0x1094) = CONST 
    0x108f: JUMPI v108c(0x1094), v108b

    Begin block 0x1090
    prev=[0x106e], succ=[]
    =================================
    0x1090: v1090(0x0) = CONST 
    0x1093: REVERT v1090(0x0), v1090(0x0)

    Begin block 0x1094
    prev=[0x106e], succ=[0x114a, 0x114e]
    =================================
    0x1096: v1096(0xa) = CONST 
    0x1098: v1098(0x0) = CONST 
    0x109a: v109a(0x100) = CONST 
    0x109d: v109d(0x1) = EXP v109a(0x100), v1098(0x0)
    0x109f: v109f = SLOAD v1096(0xa)
    0x10a1: v10a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b6: v10b6(0xffffffffffffffffffffffffffffffffffffffff) = MUL v10a1(0xffffffffffffffffffffffffffffffffffffffff), v109d(0x1)
    0x10b7: v10b7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v10b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x10b8: v10b8 = AND v10b7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v109f
    0x10bb: v10bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d0: v10d0 = AND v10bb(0xffffffffffffffffffffffffffffffffffffffff), v1012arg0
    0x10d1: v10d1 = MUL v10d0, v109d(0x1)
    0x10d2: v10d2 = OR v10d1, v10b8
    0x10d4: SSTORE v1096(0xa), v10d2
    0x10d6: v10d6(0xa) = CONST 
    0x10d8: v10d8(0x0) = CONST 
    0x10db: v10db = SLOAD v10d6(0xa)
    0x10dd: v10dd(0x100) = CONST 
    0x10e0: v10e0(0x1) = EXP v10dd(0x100), v10d8(0x0)
    0x10e2: v10e2 = DIV v10db, v10e0(0x1)
    0x10e3: v10e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f8: v10f8 = AND v10e3(0xffffffffffffffffffffffffffffffffffffffff), v10e2
    0x10f9: v10f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110e: v110e = AND v10f9(0xffffffffffffffffffffffffffffffffffffffff), v10f8
    0x110f: v110f(0x8fc) = CONST 
    0x1112: v1112 = ADDRESS 
    0x1113: v1113(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1128: v1128 = AND v1113(0xffffffffffffffffffffffffffffffffffffffff), v1112
    0x1129: v1129 = BALANCE v1128
    0x112c: v112c = ISZERO v1129
    0x112d: v112d = MUL v112c, v110f(0x8fc)
    0x112f: v112f(0x40) = CONST 
    0x1131: v1131 = MLOAD v112f(0x40)
    0x1132: v1132(0x0) = CONST 
    0x1134: v1134(0x40) = CONST 
    0x1136: v1136 = MLOAD v1134(0x40)
    0x1139: v1139 = SUB v1131, v1136
    0x113e: v113e = CALL v112d, v110e, v1129, v1136, v1139, v1136, v1132(0x0)
    0x1144: v1144 = ISZERO v113e
    0x1145: v1145 = ISZERO v1144
    0x1146: v1146(0x114e) = CONST 
    0x1149: JUMPI v1146(0x114e), v1145

    Begin block 0x114a
    prev=[0x1094], succ=[]
    =================================
    0x114a: v114a(0x0) = CONST 
    0x114d: REVERT v114a(0x0), v114a(0x0)

    Begin block 0x114e
    prev=[0x1094], succ=[]
    =================================
    0x1150: RETURNPRIVATE v1012arg1

}

function fallback()() public {
    Begin block 0x154
    prev=[], succ=[0x172, 0x176]
    =================================
    0x155: v155(0x1) = CONST 
    0x157: v157(0x0) = ISZERO v155(0x1)
    0x158: v158(0x1) = ISZERO v157(0x0)
    0x159: v159(0x6) = CONST 
    0x15b: v15b(0x0) = CONST 
    0x15e: v15e = SLOAD v159(0x6)
    0x160: v160(0x100) = CONST 
    0x163: v163(0x1) = EXP v160(0x100), v15b(0x0)
    0x165: v165 = DIV v15e, v163(0x1)
    0x166: v166(0xff) = CONST 
    0x168: v168 = AND v166(0xff), v165
    0x169: v169 = ISZERO v168
    0x16a: v16a = ISZERO v169
    0x16b: v16b = EQ v16a, v158(0x1)
    0x16c: v16c = ISZERO v16b
    0x16d: v16d = ISZERO v16c
    0x16e: v16e(0x176) = CONST 
    0x171: JUMPI v16e(0x176), v16d

    Begin block 0x172
    prev=[0x154], succ=[]
    =================================
    0x172: v172(0x0) = CONST 
    0x175: REVERT v172(0x0), v172(0x0)

    Begin block 0x176
    prev=[0x154], succ=[0x180, 0x1a7]
    =================================
    0x177: v177(0x0) = CONST 
    0x179: v179 = CALLVALUE 
    0x17a: v17a = GT v179, v177(0x0)
    0x17b: v17b = ISZERO v17a
    0x17c: v17c(0x1a7) = CONST 
    0x17f: JUMPI v17c(0x1a7), v17b

    Begin block 0x180
    prev=[0x176], succ=[0x19f, 0x1a0]
    =================================
    0x180: v180(0x1a6) = CONST 
    0x183: v183 = CALLER 
    0x184: v184(0xde0b6b3a7640000) = CONST 
    0x18d: v18d(0x12) = CONST 
    0x18f: v18f(0xa) = CONST 
    0x191: v191(0xde0b6b3a7640000) = EXP v18f(0xa), v18d(0x12)
    0x192: v192(0x4) = CONST 
    0x194: v194 = SLOAD v192(0x4)
    0x195: v195 = CALLVALUE 
    0x196: v196 = MUL v195, v194
    0x197: v197 = MUL v196, v191(0xde0b6b3a7640000)
    0x199: v199(0x0) = ISZERO v184(0xde0b6b3a7640000)
    0x19a: v19a(0x1) = ISZERO v199(0x0)
    0x19b: v19b(0x1a0) = CONST 
    0x19e: JUMPI v19b(0x1a0), v19a(0x1)

    Begin block 0x19f
    prev=[0x180], succ=[]
    =================================
    0x19f: THROW 

    Begin block 0x1a0
    prev=[0x180], succ=[0x9ab0x154]
    =================================
    0x1a1: v1a1 = DIV v197, v184(0xde0b6b3a7640000)
    0x1a2: v1a2(0x9ab) = CONST 
    0x1a5: JUMP v1a2(0x9ab)

    Begin block 0x9ab0x154
    prev=[0x1a0], succ=[0xa350x154, 0xa390x154]
    =================================
    0x9ac0x154: v1549ac(0x7) = CONST 
    0x9ae0x154: v1549ae(0x0) = CONST 
    0x9b10x154: v1549b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c60x154: v1549c6 = AND v1549b1(0xffffffffffffffffffffffffffffffffffffffff), v183
    0x9c70x154: v1549c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9dc0x154: v1549dc = AND v1549c7(0xffffffffffffffffffffffffffffffffffffffff), v1549c6
    0x9de0x154: MSTORE v1549ae(0x0), v1549dc
    0x9df0x154: v1549df(0x20) = CONST 
    0x9e10x154: v1549e1(0x20) = ADD v1549df(0x20), v1549ae(0x0)
    0x9e40x154: MSTORE v1549e1(0x20), v1549ac(0x7)
    0x9e50x154: v1549e5(0x20) = CONST 
    0x9e70x154: v1549e7(0x40) = ADD v1549e5(0x20), v1549e1(0x20)
    0x9e80x154: v1549e8(0x0) = CONST 
    0x9ea0x154: v1549ea = SHA3 v1549e8(0x0), v1549e7(0x40)
    0x9eb0x154: v1549eb = SLOAD v1549ea
    0x9ed0x154: v1549ed(0x7) = CONST 
    0x9ef0x154: v1549ef(0x0) = CONST 
    0x9f20x154: v1549f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa070x154: v154a07 = AND v1549f2(0xffffffffffffffffffffffffffffffffffffffff), v183
    0xa080x154: v154a08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1d0x154: v154a1d = AND v154a08(0xffffffffffffffffffffffffffffffffffffffff), v154a07
    0xa1f0x154: MSTORE v1549ef(0x0), v154a1d
    0xa200x154: v154a20(0x20) = CONST 
    0xa220x154: v154a22(0x20) = ADD v154a20(0x20), v1549ef(0x0)
    0xa250x154: MSTORE v154a22(0x20), v1549ed(0x7)
    0xa260x154: v154a26(0x20) = CONST 
    0xa280x154: v154a28(0x40) = ADD v154a26(0x20), v154a22(0x20)
    0xa290x154: v154a29(0x0) = CONST 
    0xa2b0x154: v154a2b = SHA3 v154a29(0x0), v154a28(0x40)
    0xa2c0x154: v154a2c = SLOAD v154a2b
    0xa2d0x154: v154a2d = ADD v154a2c, v1a1
    0xa2e0x154: v154a2e = GT v154a2d, v1549eb
    0xa2f0x154: v154a2f = ISZERO v154a2e
    0xa300x154: v154a30 = ISZERO v154a2f
    0xa310x154: v154a31(0xa39) = CONST 
    0xa340x154: JUMPI v154a31(0xa39), v154a30

    Begin block 0xa350x154
    prev=[0x9ab0x154], succ=[]
    =================================
    0xa350x154: v154a35(0x0) = CONST 
    0xa380x154: REVERT v154a35(0x0), v154a35(0x0)

    Begin block 0xa390x154
    prev=[0x9ab0x154], succ=[0xa450x154, 0xa490x154]
    =================================
    0xa3b0x154: v154a3b(0x3) = CONST 
    0xa3d0x154: v154a3d = SLOAD v154a3b(0x3)
    0xa3e0x154: v154a3e = GT v154a3d, v1a1
    0xa3f0x154: v154a3f = ISZERO v154a3e
    0xa400x154: v154a40 = ISZERO v154a3f
    0xa410x154: v154a41(0xa49) = CONST 
    0xa440x154: JUMPI v154a41(0xa49), v154a40

    Begin block 0xa450x154
    prev=[0xa390x154], succ=[]
    =================================
    0xa450x154: v154a45(0x0) = CONST 
    0xa480x154: REVERT v154a45(0x0), v154a45(0x0)

    Begin block 0xa490x154
    prev=[0xa390x154], succ=[0x1a6]
    =================================
    0xa4b0x154: v154a4b(0x3) = CONST 
    0xa4d0x154: v154a4d(0x0) = CONST 
    0xa510x154: v154a51 = SLOAD v154a4b(0x3)
    0xa520x154: v154a52 = SUB v154a51, v1a1
    0xa580x154: SSTORE v154a4b(0x3), v154a52
    0xa5b0x154: v154a5b(0x7) = CONST 
    0xa5d0x154: v154a5d(0x0) = CONST 
    0xa600x154: v154a60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa750x154: v154a75 = AND v154a60(0xffffffffffffffffffffffffffffffffffffffff), v183
    0xa760x154: v154a76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8b0x154: v154a8b = AND v154a76(0xffffffffffffffffffffffffffffffffffffffff), v154a75
    0xa8d0x154: MSTORE v154a5d(0x0), v154a8b
    0xa8e0x154: v154a8e(0x20) = CONST 
    0xa900x154: v154a90(0x20) = ADD v154a8e(0x20), v154a5d(0x0)
    0xa930x154: MSTORE v154a90(0x20), v154a5b(0x7)
    0xa940x154: v154a94(0x20) = CONST 
    0xa960x154: v154a96(0x40) = ADD v154a94(0x20), v154a90(0x20)
    0xa970x154: v154a97(0x0) = CONST 
    0xa990x154: v154a99 = SHA3 v154a97(0x0), v154a96(0x40)
    0xa9a0x154: v154a9a(0x0) = CONST 
    0xa9e0x154: v154a9e = SLOAD v154a99
    0xa9f0x154: v154a9f = ADD v154a9e, v1a1
    0xaa50x154: SSTORE v154a99, v154a9f
    0xaa80x154: v154aa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabd0x154: v154abd = AND v154aa8(0xffffffffffffffffffffffffffffffffffffffff), v183
    0xabe0x154: v154abe(0x79c65068f81072733b15ab3cba61b23110793f90ab099d228a414b186333a81e) = CONST 
    0xae00x154: v154ae0(0x40) = CONST 
    0xae20x154: v154ae2 = MLOAD v154ae0(0x40)
    0xae60x154: MSTORE v154ae2, v1a1
    0xae70x154: v154ae7(0x20) = CONST 
    0xae90x154: v154ae9 = ADD v154ae7(0x20), v154ae2
    0xaed0x154: v154aed(0x40) = CONST 
    0xaef0x154: v154aef = MLOAD v154aed(0x40)
    0xaf20x154: v154af2 = SUB v154ae9, v154aef
    0xaf40x154: LOG2 v154aef, v154af2, v154abe(0x79c65068f81072733b15ab3cba61b23110793f90ab099d228a414b186333a81e), v154abd
    0xaf60x154: v154af6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0b0x154: v154b0b = AND v154af6(0xffffffffffffffffffffffffffffffffffffffff), v183
    0xb0c0x154: v154b0c(0x0) = CONST 
    0xb0e0x154: v154b0e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb300x154: v154b30(0x40) = CONST 
    0xb320x154: v154b32 = MLOAD v154b30(0x40)
    0xb360x154: MSTORE v154b32, v1a1
    0xb370x154: v154b37(0x20) = CONST 
    0xb390x154: v154b39 = ADD v154b37(0x20), v154b32
    0xb3d0x154: v154b3d(0x40) = CONST 
    0xb3f0x154: v154b3f = MLOAD v154b3d(0x40)
    0xb420x154: v154b42 = SUB v154b39, v154b3f
    0xb440x154: LOG3 v154b3f, v154b42, v154b0e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v154b0c(0x0), v154b0b
    0xb470x154: JUMP v180(0x1a6)

    Begin block 0x1a6
    prev=[0xa490x154], succ=[0x1a7]
    =================================
    0x3364: v3364(0x1a7) = CONST 
    0x3384: JUMP v3364(0x1a7)

    Begin block 0x1a7
    prev=[0x176, 0x1a6], succ=[0x1bd, 0x27b]
    =================================
    0x1a8: v1a8(0x6) = CONST 
    0x1aa: v1aa(0x1) = CONST 
    0x1ad: v1ad = SLOAD v1a8(0x6)
    0x1af: v1af(0x100) = CONST 
    0x1b2: v1b2(0x100) = EXP v1af(0x100), v1aa(0x1)
    0x1b4: v1b4 = DIV v1ad, v1b2(0x100)
    0x1b5: v1b5(0xff) = CONST 
    0x1b7: v1b7 = AND v1b5(0xff), v1b4
    0x1b8: v1b8 = ISZERO v1b7
    0x1b9: v1b9(0x27b) = CONST 
    0x1bc: JUMPI v1b9(0x27b), v1b8

    Begin block 0x1bd
    prev=[0x1a7], succ=[0x210, 0x27a]
    =================================
    0x1bd: v1bd(0x9) = CONST 
    0x1bf: v1bf(0x0) = CONST 
    0x1c1: v1c1 = CALLER 
    0x1c2: v1c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d7: v1d7 = AND v1c2(0xffffffffffffffffffffffffffffffffffffffff), v1c1
    0x1d8: v1d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ed: v1ed = AND v1d8(0xffffffffffffffffffffffffffffffffffffffff), v1d7
    0x1ef: MSTORE v1bf(0x0), v1ed
    0x1f0: v1f0(0x20) = CONST 
    0x1f2: v1f2(0x20) = ADD v1f0(0x20), v1bf(0x0)
    0x1f5: MSTORE v1f2(0x20), v1bd(0x9)
    0x1f6: v1f6(0x20) = CONST 
    0x1f8: v1f8(0x40) = ADD v1f6(0x20), v1f2(0x20)
    0x1f9: v1f9(0x0) = CONST 
    0x1fb: v1fb = SHA3 v1f9(0x0), v1f8(0x40)
    0x1fc: v1fc(0x0) = CONST 
    0x1ff: v1ff = SLOAD v1fb
    0x201: v201(0x100) = CONST 
    0x204: v204(0x1) = EXP v201(0x100), v1fc(0x0)
    0x206: v206 = DIV v1ff, v204(0x1)
    0x207: v207(0xff) = CONST 
    0x209: v209 = AND v207(0xff), v206
    0x20a: v20a = ISZERO v209
    0x20b: v20b = ISZERO v20a
    0x20c: v20c(0x27a) = CONST 
    0x20f: JUMPI v20c(0x27a), v20b

    Begin block 0x210
    prev=[0x1bd], succ=[0x221]
    =================================
    0x210: v210(0x221) = CONST 
    0x213: v213 = CALLER 
    0x214: v214(0x12) = CONST 
    0x216: v216(0xa) = CONST 
    0x218: v218(0xde0b6b3a7640000) = EXP v216(0xa), v214(0x12)
    0x219: v219(0x5) = CONST 
    0x21b: v21b = SLOAD v219(0x5)
    0x21c: v21c = MUL v21b, v218(0xde0b6b3a7640000)
    0x21d: v21d(0x9ab) = CONST 
    0x220: CALLPRIVATE v21d(0x9ab), v21c, v213, v210(0x221)

    Begin block 0x221
    prev=[0x210], succ=[0x27a]
    =================================
    0x222: v222(0x1) = CONST 
    0x224: v224(0x9) = CONST 
    0x226: v226(0x0) = CONST 
    0x228: v228 = CALLER 
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23e: v23e = AND v229(0xffffffffffffffffffffffffffffffffffffffff), v228
    0x23f: v23f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x254: v254 = AND v23f(0xffffffffffffffffffffffffffffffffffffffff), v23e
    0x256: MSTORE v226(0x0), v254
    0x257: v257(0x20) = CONST 
    0x259: v259(0x20) = ADD v257(0x20), v226(0x0)
    0x25c: MSTORE v259(0x20), v224(0x9)
    0x25d: v25d(0x20) = CONST 
    0x25f: v25f(0x40) = ADD v25d(0x20), v259(0x20)
    0x260: v260(0x0) = CONST 
    0x262: v262 = SHA3 v260(0x0), v25f(0x40)
    0x263: v263(0x0) = CONST 
    0x265: v265(0x100) = CONST 
    0x268: v268(0x1) = EXP v265(0x100), v263(0x0)
    0x26a: v26a = SLOAD v262
    0x26c: v26c(0xff) = CONST 
    0x26e: v26e(0xff) = MUL v26c(0xff), v268(0x1)
    0x26f: v26f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v26e(0xff)
    0x270: v270 = AND v26f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v26a
    0x273: v273(0x0) = ISZERO v222(0x1)
    0x274: v274(0x1) = ISZERO v273(0x0)
    0x275: v275(0x1) = MUL v274(0x1), v268(0x1)
    0x276: v276 = OR v275(0x1), v270
    0x278: SSTORE v262, v276
    0x3d64: v3d64(0x27a) = CONST 
    0x3d84: JUMP v3d64(0x27a)

    Begin block 0x27a
    prev=[0x1bd, 0x221], succ=[0x27b]
    =================================
    0x4764: v4764(0x27b) = CONST 
    0x4784: JUMP v4764(0x27b)

    Begin block 0x27b
    prev=[0x1a7, 0x27a], succ=[]
    =================================
    0x27c: STOP 

}

function 0x18f8(v18f8arg0, v18f8arg1, v18f8arg2) private {
    Begin block 0x18f8
    prev=[], succ=[0x1950, 0x1954]
    =================================
    0x18f9: v18f9(0x1) = CONST 
    0x18fb: v18fb(0x0) = CONST 
    0x18fe: v18fe = SLOAD v18f9(0x1)
    0x1900: v1900(0x100) = CONST 
    0x1903: v1903(0x1) = EXP v1900(0x100), v18fb(0x0)
    0x1905: v1905 = DIV v18fe, v1903(0x1)
    0x1906: v1906(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x191b: v191b = AND v1906(0xffffffffffffffffffffffffffffffffffffffff), v1905
    0x191c: v191c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1931: v1931 = AND v191c(0xffffffffffffffffffffffffffffffffffffffff), v191b
    0x1932: v1932 = CALLER 
    0x1933: v1933(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1948: v1948 = AND v1933(0xffffffffffffffffffffffffffffffffffffffff), v1932
    0x1949: v1949 = EQ v1948, v1931
    0x194a: v194a = ISZERO v1949
    0x194b: v194b = ISZERO v194a
    0x194c: v194c(0x1954) = CONST 
    0x194f: JUMPI v194c(0x1954), v194b

    Begin block 0x1950
    prev=[0x18f8], succ=[]
    =================================
    0x1950: v1950(0x0) = CONST 
    0x1953: REVERT v1950(0x0), v1950(0x0)

    Begin block 0x1954
    prev=[0x18f8], succ=[0x195e]
    =================================
    0x1955: v1955(0x195e) = CONST 
    0x195a: v195a(0x9ab) = CONST 
    0x195d: CALLPRIVATE v195a(0x9ab), v18f8arg0, v18f8arg1, v1955(0x195e)

    Begin block 0x195e
    prev=[0x1954], succ=[]
    =================================
    0x1961: RETURNPRIVATE v18f8arg2

}

function name()() public {
    Begin block 0x27d
    prev=[], succ=[0x284, 0x288]
    =================================
    0x27e: v27e = CALLVALUE 
    0x27f: v27f = ISZERO v27e
    0x280: v280(0x288) = CONST 
    0x283: JUMPI v280(0x288), v27f

    Begin block 0x284
    prev=[0x27d], succ=[]
    =================================
    0x284: v284(0x0) = CONST 
    0x287: REVERT v284(0x0), v284(0x0)

    Begin block 0x288
    prev=[0x27d], succ=[0xb48]
    =================================
    0x289: v289(0x290) = CONST 
    0x28c: v28c(0xb48) = CONST 
    0x28f: JUMP v28c(0xb48)

    Begin block 0xb48
    prev=[0x288], succ=[0x290]
    =================================
    0xb49: vb49(0x40) = CONST 
    0xb4c: vb4c = MLOAD vb49(0x40)
    0xb4f: vb4f = ADD vb4c, vb49(0x40)
    0xb50: vb50(0x40) = CONST 
    0xb52: MSTORE vb50(0x40), vb4f
    0xb54: vb54(0xe) = CONST 
    0xb57: MSTORE vb4c, vb54(0xe)
    0xb58: vb58(0x20) = CONST 
    0xb5a: vb5a = ADD vb58(0x20), vb4c
    0xb5b: vb5b(0x6461736162692e696f2044534243000000000000000000000000000000000000) = CONST 
    0xb7d: MSTORE vb5a, vb5b(0x6461736162692e696f2044534243000000000000000000000000000000000000)
    0xb80: JUMP v289(0x290)

    Begin block 0x290
    prev=[0xb48], succ=[0x2b5]
    =================================
    0x291: v291(0x40) = CONST 
    0x293: v293 = MLOAD v291(0x40)
    0x296: v296(0x20) = CONST 
    0x298: v298 = ADD v296(0x20), v293
    0x29b: v29b = SUB v298, v293
    0x29d: MSTORE v293, v29b
    0x2a1: v2a1 = MLOAD vb4c
    0x2a3: MSTORE v298, v2a1
    0x2a4: v2a4(0x20) = CONST 
    0x2a6: v2a6 = ADD v2a4(0x20), v298
    0x2aa: v2aa = MLOAD vb4c
    0x2ac: v2ac(0x20) = CONST 
    0x2ae: v2ae = ADD v2ac(0x20), vb4c
    0x2b3: v2b3(0x0) = CONST 
    0x5164: v5164(0x2b5) = CONST 
    0x5184: JUMP v5164(0x2b5)

    Begin block 0x2b5
    prev=[0x290, 0x2be], succ=[0x2be, 0x2d0]
    =================================
    0x2b5_0x0: v2b5_0 = PHI v2b3(0x0), v2c9
    0x2b8: v2b8 = LT v2b5_0, v2aa
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba(0x2d0) = CONST 
    0x2bd: JUMPI v2ba(0x2d0), v2b9

    Begin block 0x2be
    prev=[0x2b5], succ=[0x2b5]
    =================================
    0x2be_0x0: v2be_0 = PHI v2b3(0x0), v2c9
    0x2c0: v2c0 = ADD v2ae, v2be_0
    0x2c1: v2c1 = MLOAD v2c0
    0x2c4: v2c4 = ADD v2a6, v2be_0
    0x2c5: MSTORE v2c4, v2c1
    0x2c6: v2c6(0x20) = CONST 
    0x2c9: v2c9 = ADD v2be_0, v2c6(0x20)
    0x2cc: v2cc(0x2b5) = CONST 
    0x2cf: JUMP v2cc(0x2b5)

    Begin block 0x2d0
    prev=[0x2b5], succ=[0x2e4, 0x2fd]
    =================================
    0x2d9: v2d9 = ADD v2aa, v2a6
    0x2db: v2db(0x1f) = CONST 
    0x2dd: v2dd = AND v2db(0x1f), v2aa
    0x2df: v2df = ISZERO v2dd
    0x2e0: v2e0(0x2fd) = CONST 
    0x2e3: JUMPI v2e0(0x2fd), v2df

    Begin block 0x2e4
    prev=[0x2d0], succ=[0x2fd]
    =================================
    0x2e6: v2e6 = SUB v2d9, v2dd
    0x2e8: v2e8 = MLOAD v2e6
    0x2e9: v2e9(0x1) = CONST 
    0x2ec: v2ec(0x20) = CONST 
    0x2ee: v2ee = SUB v2ec(0x20), v2dd
    0x2ef: v2ef(0x100) = CONST 
    0x2f2: v2f2 = EXP v2ef(0x100), v2ee
    0x2f3: v2f3 = SUB v2f2, v2e9(0x1)
    0x2f4: v2f4 = NOT v2f3
    0x2f5: v2f5 = AND v2f4, v2e8
    0x2f7: MSTORE v2e6, v2f5
    0x2f8: v2f8(0x20) = CONST 
    0x2fa: v2fa = ADD v2f8(0x20), v2e6
    0x5b64: v5b64(0x2fd) = CONST 
    0x5b84: JUMP v5b64(0x2fd)

    Begin block 0x2fd
    prev=[0x2d0, 0x2e4], succ=[]
    =================================
    0x2fd_0x1: v2fd_1 = PHI v2d9, v2fa
    0x303: v303(0x40) = CONST 
    0x305: v305 = MLOAD v303(0x40)
    0x308: v308 = SUB v2fd_1, v305
    0x30a: RETURN v305, v308

}

function approve(address,uint256)() public {
    Begin block 0x30b
    prev=[], succ=[0x312, 0x316]
    =================================
    0x30c: v30c = CALLVALUE 
    0x30d: v30d = ISZERO v30c
    0x30e: v30e(0x316) = CONST 
    0x311: JUMPI v30e(0x316), v30d

    Begin block 0x312
    prev=[0x30b], succ=[]
    =================================
    0x312: v312(0x0) = CONST 
    0x315: REVERT v312(0x0), v312(0x0)

    Begin block 0x316
    prev=[0x30b], succ=[0x34b]
    =================================
    0x317: v317(0x34b) = CONST 
    0x31a: v31a(0x4) = CONST 
    0x31e: v31e = CALLDATALOAD v31a(0x4)
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x334: v334 = AND v31f(0xffffffffffffffffffffffffffffffffffffffff), v31e
    0x336: v336(0x20) = CONST 
    0x338: v338(0x24) = ADD v336(0x20), v31a(0x4)
    0x33d: v33d = CALLDATALOAD v338(0x24)
    0x33f: v33f(0x20) = CONST 
    0x341: v341(0x44) = ADD v33f(0x20), v338(0x24)
    0x347: v347(0xb81) = CONST 
    0x34a: v34a_0 = CALLPRIVATE v347(0xb81), v33d, v334, v317(0x34b)

    Begin block 0x34b
    prev=[0x316], succ=[]
    =================================
    0x34c: v34c(0x40) = CONST 
    0x34e: v34e = MLOAD v34c(0x40)
    0x351: v351 = ISZERO v34a_0
    0x352: v352 = ISZERO v351
    0x353: v353 = ISZERO v352
    0x354: v354 = ISZERO v353
    0x356: MSTORE v34e, v354
    0x357: v357(0x20) = CONST 
    0x359: v359 = ADD v357(0x20), v34e
    0x35d: v35d(0x40) = CONST 
    0x35f: v35f = MLOAD v35d(0x40)
    0x362: v362 = SUB v359, v35f
    0x364: RETURN v35f, v362

}

function totalSupply()() public {
    Begin block 0x365
    prev=[], succ=[0x36c, 0x370]
    =================================
    0x366: v366 = CALLVALUE 
    0x367: v367 = ISZERO v366
    0x368: v368(0x370) = CONST 
    0x36b: JUMPI v368(0x370), v367

    Begin block 0x36c
    prev=[0x365], succ=[]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36f: REVERT v36c(0x0), v36c(0x0)

    Begin block 0x370
    prev=[0x365], succ=[0xc73]
    =================================
    0x371: v371(0x378) = CONST 
    0x374: v374(0xc73) = CONST 
    0x377: JUMP v374(0xc73)

    Begin block 0xc73
    prev=[0x370], succ=[0x378]
    =================================
    0xc74: vc74(0x2) = CONST 
    0xc76: vc76 = SLOAD vc74(0x2)
    0xc78: JUMP v371(0x378)

    Begin block 0x378
    prev=[0xc73], succ=[]
    =================================
    0x379: v379(0x40) = CONST 
    0x37b: v37b = MLOAD v379(0x40)
    0x37f: MSTORE v37b, vc76
    0x380: v380(0x20) = CONST 
    0x382: v382 = ADD v380(0x20), v37b
    0x386: v386(0x40) = CONST 
    0x388: v388 = MLOAD v386(0x40)
    0x38b: v38b = SUB v382, v388
    0x38d: RETURN v388, v38b

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x38e
    prev=[], succ=[0x395, 0x399]
    =================================
    0x38f: v38f = CALLVALUE 
    0x390: v390 = ISZERO v38f
    0x391: v391(0x399) = CONST 
    0x394: JUMPI v391(0x399), v390

    Begin block 0x395
    prev=[0x38e], succ=[]
    =================================
    0x395: v395(0x0) = CONST 
    0x398: REVERT v395(0x0), v395(0x0)

    Begin block 0x399
    prev=[0x38e], succ=[0xc79]
    =================================
    0x39a: v39a(0x3ed) = CONST 
    0x39d: v39d(0x4) = CONST 
    0x3a1: v3a1 = CALLDATALOAD v39d(0x4)
    0x3a2: v3a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b7: v3b7 = AND v3a2(0xffffffffffffffffffffffffffffffffffffffff), v3a1
    0x3b9: v3b9(0x20) = CONST 
    0x3bb: v3bb(0x24) = ADD v3b9(0x20), v39d(0x4)
    0x3c0: v3c0 = CALLDATALOAD v3bb(0x24)
    0x3c1: v3c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d6: v3d6 = AND v3c1(0xffffffffffffffffffffffffffffffffffffffff), v3c0
    0x3d8: v3d8(0x20) = CONST 
    0x3da: v3da(0x44) = ADD v3d8(0x20), v3bb(0x24)
    0x3df: v3df = CALLDATALOAD v3da(0x44)
    0x3e1: v3e1(0x20) = CONST 
    0x3e3: v3e3(0x64) = ADD v3e1(0x20), v3da(0x44)
    0x3e9: v3e9(0xc79) = CONST 
    0x3ec: JUMP v3e9(0xc79)

    Begin block 0xc79
    prev=[0x399], succ=[0xcc4, 0xcc8]
    =================================
    0xc7a: vc7a(0x0) = CONST 
    0xc7d: vc7d(0x7) = CONST 
    0xc7f: vc7f(0x0) = CONST 
    0xc82: vc82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc97: vc97 = AND vc82(0xffffffffffffffffffffffffffffffffffffffff), v3b7
    0xc98: vc98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcad: vcad = AND vc98(0xffffffffffffffffffffffffffffffffffffffff), vc97
    0xcaf: MSTORE vc7f(0x0), vcad
    0xcb0: vcb0(0x20) = CONST 
    0xcb2: vcb2(0x20) = ADD vcb0(0x20), vc7f(0x0)
    0xcb5: MSTORE vcb2(0x20), vc7d(0x7)
    0xcb6: vcb6(0x20) = CONST 
    0xcb8: vcb8(0x40) = ADD vcb6(0x20), vcb2(0x20)
    0xcb9: vcb9(0x0) = CONST 
    0xcbb: vcbb = SHA3 vcb9(0x0), vcb8(0x40)
    0xcbc: vcbc = SLOAD vcbb
    0xcbd: vcbd = GT vcbc, v3df
    0xcbe: vcbe = ISZERO vcbd
    0xcbf: vcbf = ISZERO vcbe
    0xcc0: vcc0(0xcc8) = CONST 
    0xcc3: JUMPI vcc0(0xcc8), vcbf

    Begin block 0xcc4
    prev=[0xc79], succ=[]
    =================================
    0xcc4: vcc4(0x0) = CONST 
    0xcc7: REVERT vcc4(0x0), vcc4(0x0)

    Begin block 0xcc8
    prev=[0xc79], succ=[0xd52, 0xd56]
    =================================
    0xcc9: vcc9(0x7) = CONST 
    0xccb: vccb(0x0) = CONST 
    0xcce: vcce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce3: vce3 = AND vcce(0xffffffffffffffffffffffffffffffffffffffff), v3d6
    0xce4: vce4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf9: vcf9 = AND vce4(0xffffffffffffffffffffffffffffffffffffffff), vce3
    0xcfb: MSTORE vccb(0x0), vcf9
    0xcfc: vcfc(0x20) = CONST 
    0xcfe: vcfe(0x20) = ADD vcfc(0x20), vccb(0x0)
    0xd01: MSTORE vcfe(0x20), vcc9(0x7)
    0xd02: vd02(0x20) = CONST 
    0xd04: vd04(0x40) = ADD vd02(0x20), vcfe(0x20)
    0xd05: vd05(0x0) = CONST 
    0xd07: vd07 = SHA3 vd05(0x0), vd04(0x40)
    0xd08: vd08 = SLOAD vd07
    0xd0a: vd0a(0x7) = CONST 
    0xd0c: vd0c(0x0) = CONST 
    0xd0f: vd0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd24: vd24 = AND vd0f(0xffffffffffffffffffffffffffffffffffffffff), v3d6
    0xd25: vd25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3a: vd3a = AND vd25(0xffffffffffffffffffffffffffffffffffffffff), vd24
    0xd3c: MSTORE vd0c(0x0), vd3a
    0xd3d: vd3d(0x20) = CONST 
    0xd3f: vd3f(0x20) = ADD vd3d(0x20), vd0c(0x0)
    0xd42: MSTORE vd3f(0x20), vd0a(0x7)
    0xd43: vd43(0x20) = CONST 
    0xd45: vd45(0x40) = ADD vd43(0x20), vd3f(0x20)
    0xd46: vd46(0x0) = CONST 
    0xd48: vd48 = SHA3 vd46(0x0), vd45(0x40)
    0xd49: vd49 = SLOAD vd48
    0xd4a: vd4a = ADD vd49, v3df
    0xd4b: vd4b = GT vd4a, vd08
    0xd4c: vd4c = ISZERO vd4b
    0xd4d: vd4d = ISZERO vd4c
    0xd4e: vd4e(0xd56) = CONST 
    0xd51: JUMPI vd4e(0xd56), vd4d

    Begin block 0xd52
    prev=[0xcc8], succ=[]
    =================================
    0xd52: vd52(0x0) = CONST 
    0xd55: REVERT vd52(0x0), vd52(0x0)

    Begin block 0xd56
    prev=[0xcc8], succ=[0xddd, 0xde1]
    =================================
    0xd57: vd57(0x8) = CONST 
    0xd59: vd59(0x0) = CONST 
    0xd5c: vd5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd71: vd71 = AND vd5c(0xffffffffffffffffffffffffffffffffffffffff), v3b7
    0xd72: vd72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd87: vd87 = AND vd72(0xffffffffffffffffffffffffffffffffffffffff), vd71
    0xd89: MSTORE vd59(0x0), vd87
    0xd8a: vd8a(0x20) = CONST 
    0xd8c: vd8c(0x20) = ADD vd8a(0x20), vd59(0x0)
    0xd8f: MSTORE vd8c(0x20), vd57(0x8)
    0xd90: vd90(0x20) = CONST 
    0xd92: vd92(0x40) = ADD vd90(0x20), vd8c(0x20)
    0xd93: vd93(0x0) = CONST 
    0xd95: vd95 = SHA3 vd93(0x0), vd92(0x40)
    0xd96: vd96(0x0) = CONST 
    0xd98: vd98 = CALLER 
    0xd99: vd99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdae: vdae = AND vd99(0xffffffffffffffffffffffffffffffffffffffff), vd98
    0xdaf: vdaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc4: vdc4 = AND vdaf(0xffffffffffffffffffffffffffffffffffffffff), vdae
    0xdc6: MSTORE vd96(0x0), vdc4
    0xdc7: vdc7(0x20) = CONST 
    0xdc9: vdc9(0x20) = ADD vdc7(0x20), vd96(0x0)
    0xdcc: MSTORE vdc9(0x20), vd95
    0xdcd: vdcd(0x20) = CONST 
    0xdcf: vdcf(0x40) = ADD vdcd(0x20), vdc9(0x20)
    0xdd0: vdd0(0x0) = CONST 
    0xdd2: vdd2 = SHA3 vdd0(0x0), vdcf(0x40)
    0xdd3: vdd3 = SLOAD vdd2
    0xdd5: vdd5 = GT v3df, vdd3
    0xdd6: vdd6 = ISZERO vdd5
    0xdd7: vdd7 = ISZERO vdd6
    0xdd8: vdd8 = ISZERO vdd7
    0xdd9: vdd9(0xde1) = CONST 
    0xddc: JUMPI vdd9(0xde1), vdd8

    Begin block 0xddd
    prev=[0xd56], succ=[]
    =================================
    0xddd: vddd(0x0) = CONST 
    0xde0: REVERT vddd(0x0), vddd(0x0)

    Begin block 0xde1
    prev=[0xd56], succ=[0x3ed]
    =================================
    0xde3: vde3(0x7) = CONST 
    0xde5: vde5(0x0) = CONST 
    0xde8: vde8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfd: vdfd = AND vde8(0xffffffffffffffffffffffffffffffffffffffff), v3b7
    0xdfe: vdfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe13: ve13 = AND vdfe(0xffffffffffffffffffffffffffffffffffffffff), vdfd
    0xe15: MSTORE vde5(0x0), ve13
    0xe16: ve16(0x20) = CONST 
    0xe18: ve18(0x20) = ADD ve16(0x20), vde5(0x0)
    0xe1b: MSTORE ve18(0x20), vde3(0x7)
    0xe1c: ve1c(0x20) = CONST 
    0xe1e: ve1e(0x40) = ADD ve1c(0x20), ve18(0x20)
    0xe1f: ve1f(0x0) = CONST 
    0xe21: ve21 = SHA3 ve1f(0x0), ve1e(0x40)
    0xe22: ve22(0x0) = CONST 
    0xe26: ve26 = SLOAD ve21
    0xe27: ve27 = SUB ve26, v3df
    0xe2d: SSTORE ve21, ve27
    0xe30: ve30(0x7) = CONST 
    0xe32: ve32(0x0) = CONST 
    0xe35: ve35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4a: ve4a = AND ve35(0xffffffffffffffffffffffffffffffffffffffff), v3d6
    0xe4b: ve4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe60: ve60 = AND ve4b(0xffffffffffffffffffffffffffffffffffffffff), ve4a
    0xe62: MSTORE ve32(0x0), ve60
    0xe63: ve63(0x20) = CONST 
    0xe65: ve65(0x20) = ADD ve63(0x20), ve32(0x0)
    0xe68: MSTORE ve65(0x20), ve30(0x7)
    0xe69: ve69(0x20) = CONST 
    0xe6b: ve6b(0x40) = ADD ve69(0x20), ve65(0x20)
    0xe6c: ve6c(0x0) = CONST 
    0xe6e: ve6e = SHA3 ve6c(0x0), ve6b(0x40)
    0xe6f: ve6f(0x0) = CONST 
    0xe73: ve73 = SLOAD ve6e
    0xe74: ve74 = ADD ve73, v3df
    0xe7a: SSTORE ve6e, ve74
    0xe7d: ve7d(0x8) = CONST 
    0xe7f: ve7f(0x0) = CONST 
    0xe82: ve82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe97: ve97 = AND ve82(0xffffffffffffffffffffffffffffffffffffffff), v3b7
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xead: vead = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), ve97
    0xeaf: MSTORE ve7f(0x0), vead
    0xeb0: veb0(0x20) = CONST 
    0xeb2: veb2(0x20) = ADD veb0(0x20), ve7f(0x0)
    0xeb5: MSTORE veb2(0x20), ve7d(0x8)
    0xeb6: veb6(0x20) = CONST 
    0xeb8: veb8(0x40) = ADD veb6(0x20), veb2(0x20)
    0xeb9: veb9(0x0) = CONST 
    0xebb: vebb = SHA3 veb9(0x0), veb8(0x40)
    0xebc: vebc(0x0) = CONST 
    0xebe: vebe = CALLER 
    0xebf: vebf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed4: ved4 = AND vebf(0xffffffffffffffffffffffffffffffffffffffff), vebe
    0xed5: ved5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeea: veea = AND ved5(0xffffffffffffffffffffffffffffffffffffffff), ved4
    0xeec: MSTORE vebc(0x0), veea
    0xeed: veed(0x20) = CONST 
    0xeef: veef(0x20) = ADD veed(0x20), vebc(0x0)
    0xef2: MSTORE veef(0x20), vebb
    0xef3: vef3(0x20) = CONST 
    0xef5: vef5(0x40) = ADD vef3(0x20), veef(0x20)
    0xef6: vef6(0x0) = CONST 
    0xef8: vef8 = SHA3 vef6(0x0), vef5(0x40)
    0xef9: vef9(0x0) = CONST 
    0xefd: vefd = SLOAD vef8
    0xefe: vefe = SUB vefd, v3df
    0xf04: SSTORE vef8, vefe
    0xf07: vf07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1c: vf1c = AND vf07(0xffffffffffffffffffffffffffffffffffffffff), v3d6
    0xf1e: vf1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf33: vf33 = AND vf1e(0xffffffffffffffffffffffffffffffffffffffff), v3b7
    0xf34: vf34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xf56: vf56(0x40) = CONST 
    0xf58: vf58 = MLOAD vf56(0x40)
    0xf5c: MSTORE vf58, v3df
    0xf5d: vf5d(0x20) = CONST 
    0xf5f: vf5f = ADD vf5d(0x20), vf58
    0xf63: vf63(0x40) = CONST 
    0xf65: vf65 = MLOAD vf63(0x40)
    0xf68: vf68 = SUB vf5f, vf65
    0xf6a: LOG3 vf65, vf68, vf34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf33, vf1c
    0xf6b: vf6b(0x1) = CONST 
    0xf74: JUMP v39a(0x3ed)

    Begin block 0x3ed
    prev=[0xde1], succ=[]
    =================================
    0x3ee: v3ee(0x40) = CONST 
    0x3f0: v3f0 = MLOAD v3ee(0x40)
    0x3f3: v3f3 = ISZERO vf6b(0x1)
    0x3f4: v3f4 = ISZERO v3f3
    0x3f5: v3f5 = ISZERO v3f4
    0x3f6: v3f6 = ISZERO v3f5
    0x3f8: MSTORE v3f0, v3f6
    0x3f9: v3f9(0x20) = CONST 
    0x3fb: v3fb = ADD v3f9(0x20), v3f0
    0x3ff: v3ff(0x40) = CONST 
    0x401: v401 = MLOAD v3ff(0x40)
    0x404: v404 = SUB v3fb, v401
    0x406: RETURN v401, v404

}

function CandyDropIsOpen()() public {
    Begin block 0x407
    prev=[], succ=[0x40e, 0x412]
    =================================
    0x408: v408 = CALLVALUE 
    0x409: v409 = ISZERO v408
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x407], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x407], succ=[0xf75]
    =================================
    0x413: v413(0x41a) = CONST 
    0x416: v416(0xf75) = CONST 
    0x419: JUMP v416(0xf75)

    Begin block 0xf75
    prev=[0x412], succ=[0x41a]
    =================================
    0xf76: vf76(0x6) = CONST 
    0xf78: vf78(0x1) = CONST 
    0xf7b: vf7b = SLOAD vf76(0x6)
    0xf7d: vf7d(0x100) = CONST 
    0xf80: vf80(0x100) = EXP vf7d(0x100), vf78(0x1)
    0xf82: vf82 = DIV vf7b, vf80(0x100)
    0xf83: vf83(0xff) = CONST 
    0xf85: vf85 = AND vf83(0xff), vf82
    0xf87: JUMP v413(0x41a)

    Begin block 0x41a
    prev=[0xf75], succ=[]
    =================================
    0x41b: v41b(0x40) = CONST 
    0x41d: v41d = MLOAD v41b(0x40)
    0x420: v420 = ISZERO vf85
    0x421: v421 = ISZERO v420
    0x422: v422 = ISZERO v421
    0x423: v423 = ISZERO v422
    0x425: MSTORE v41d, v423
    0x426: v426(0x20) = CONST 
    0x428: v428 = ADD v426(0x20), v41d
    0x42c: v42c(0x40) = CONST 
    0x42e: v42e = MLOAD v42c(0x40)
    0x431: v431 = SUB v428, v42e
    0x433: RETURN v42e, v431

}

function CandyDropOpen(bool)() public {
    Begin block 0x434
    prev=[], succ=[0x43b, 0x43f]
    =================================
    0x435: v435 = CALLVALUE 
    0x436: v436 = ISZERO v435
    0x437: v437(0x43f) = CONST 
    0x43a: JUMPI v437(0x43f), v436

    Begin block 0x43b
    prev=[0x434], succ=[]
    =================================
    0x43b: v43b(0x0) = CONST 
    0x43e: REVERT v43b(0x0), v43b(0x0)

    Begin block 0x43f
    prev=[0x434], succ=[0xf88]
    =================================
    0x440: v440(0x457) = CONST 
    0x443: v443(0x4) = CONST 
    0x447: v447 = CALLDATALOAD v443(0x4)
    0x448: v448 = ISZERO v447
    0x449: v449 = ISZERO v448
    0x44b: v44b(0x20) = CONST 
    0x44d: v44d(0x24) = ADD v44b(0x20), v443(0x4)
    0x453: v453(0xf88) = CONST 
    0x456: JUMP v453(0xf88)

    Begin block 0xf88
    prev=[0x43f], succ=[0xfe0, 0xfe4]
    =================================
    0xf89: vf89(0x1) = CONST 
    0xf8b: vf8b(0x0) = CONST 
    0xf8e: vf8e = SLOAD vf89(0x1)
    0xf90: vf90(0x100) = CONST 
    0xf93: vf93(0x1) = EXP vf90(0x100), vf8b(0x0)
    0xf95: vf95 = DIV vf8e, vf93(0x1)
    0xf96: vf96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfab: vfab = AND vf96(0xffffffffffffffffffffffffffffffffffffffff), vf95
    0xfac: vfac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc1: vfc1 = AND vfac(0xffffffffffffffffffffffffffffffffffffffff), vfab
    0xfc2: vfc2 = CALLER 
    0xfc3: vfc3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd8: vfd8 = AND vfc3(0xffffffffffffffffffffffffffffffffffffffff), vfc2
    0xfd9: vfd9 = EQ vfd8, vfc1
    0xfda: vfda = ISZERO vfd9
    0xfdb: vfdb = ISZERO vfda
    0xfdc: vfdc(0xfe4) = CONST 
    0xfdf: JUMPI vfdc(0xfe4), vfdb

    Begin block 0xfe0
    prev=[0xf88], succ=[]
    =================================
    0xfe0: vfe0(0x0) = CONST 
    0xfe3: REVERT vfe0(0x0), vfe0(0x0)

    Begin block 0xfe4
    prev=[0xf88], succ=[0x457]
    =================================
    0xfe6: vfe6(0x6) = CONST 
    0xfe8: vfe8(0x1) = CONST 
    0xfea: vfea(0x100) = CONST 
    0xfed: vfed(0x100) = EXP vfea(0x100), vfe8(0x1)
    0xfef: vfef = SLOAD vfe6(0x6)
    0xff1: vff1(0xff) = CONST 
    0xff3: vff3(0xff00) = MUL vff1(0xff), vfed(0x100)
    0xff4: vff4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT vff3(0xff00)
    0xff5: vff5 = AND vff4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vfef
    0xff8: vff8 = ISZERO v449
    0xff9: vff9 = ISZERO vff8
    0xffa: vffa = MUL vff9, vfed(0x100)
    0xffb: vffb = OR vffa, vff5
    0xffd: SSTORE vfe6(0x6), vffb
    0x1000: JUMP v440(0x457)

    Begin block 0x457
    prev=[0xfe4], succ=[]
    =================================
    0x458: STOP 

}

function decimals()() public {
    Begin block 0x459
    prev=[], succ=[0x460, 0x464]
    =================================
    0x45a: v45a = CALLVALUE 
    0x45b: v45b = ISZERO v45a
    0x45c: v45c(0x464) = CONST 
    0x45f: JUMPI v45c(0x464), v45b

    Begin block 0x460
    prev=[0x459], succ=[]
    =================================
    0x460: v460(0x0) = CONST 
    0x463: REVERT v460(0x0), v460(0x0)

    Begin block 0x464
    prev=[0x459], succ=[0x1001]
    =================================
    0x465: v465(0x46c) = CONST 
    0x468: v468(0x1001) = CONST 
    0x46b: JUMP v468(0x1001)

    Begin block 0x1001
    prev=[0x464], succ=[0x46c]
    =================================
    0x1002: v1002(0x12) = CONST 
    0x1005: JUMP v465(0x46c)

    Begin block 0x46c
    prev=[0x1001], succ=[]
    =================================
    0x46d: v46d(0x40) = CONST 
    0x46f: v46f = MLOAD v46d(0x40)
    0x473: MSTORE v46f, v1002(0x12)
    0x474: v474(0x20) = CONST 
    0x476: v476 = ADD v474(0x20), v46f
    0x47a: v47a(0x40) = CONST 
    0x47c: v47c = MLOAD v47a(0x40)
    0x47f: v47f = SUB v476, v47c
    0x481: RETURN v47c, v47f

}

function totalRemainSupply()() public {
    Begin block 0x482
    prev=[], succ=[0x489, 0x48d]
    =================================
    0x483: v483 = CALLVALUE 
    0x484: v484 = ISZERO v483
    0x485: v485(0x48d) = CONST 
    0x488: JUMPI v485(0x48d), v484

    Begin block 0x489
    prev=[0x482], succ=[]
    =================================
    0x489: v489(0x0) = CONST 
    0x48c: REVERT v489(0x0), v489(0x0)

    Begin block 0x48d
    prev=[0x482], succ=[0x1006]
    =================================
    0x48e: v48e(0x495) = CONST 
    0x491: v491(0x1006) = CONST 
    0x494: JUMP v491(0x1006)

    Begin block 0x1006
    prev=[0x48d], succ=[0x495]
    =================================
    0x1007: v1007(0x3) = CONST 
    0x1009: v1009 = SLOAD v1007(0x3)
    0x100b: JUMP v48e(0x495)

    Begin block 0x495
    prev=[0x1006], succ=[]
    =================================
    0x496: v496(0x40) = CONST 
    0x498: v498 = MLOAD v496(0x40)
    0x49c: MSTORE v498, v1009
    0x49d: v49d(0x20) = CONST 
    0x49f: v49f = ADD v49d(0x20), v498
    0x4a3: v4a3(0x40) = CONST 
    0x4a5: v4a5 = MLOAD v4a3(0x40)
    0x4a8: v4a8 = SUB v49f, v4a5
    0x4aa: RETURN v4a5, v4a8

}

function ExchangeRate()() public {
    Begin block 0x4ab
    prev=[], succ=[0x4b2, 0x4b6]
    =================================
    0x4ac: v4ac = CALLVALUE 
    0x4ad: v4ad = ISZERO v4ac
    0x4ae: v4ae(0x4b6) = CONST 
    0x4b1: JUMPI v4ae(0x4b6), v4ad

    Begin block 0x4b2
    prev=[0x4ab], succ=[]
    =================================
    0x4b2: v4b2(0x0) = CONST 
    0x4b5: REVERT v4b2(0x0), v4b2(0x0)

    Begin block 0x4b6
    prev=[0x4ab], succ=[0x100c]
    =================================
    0x4b7: v4b7(0x4be) = CONST 
    0x4ba: v4ba(0x100c) = CONST 
    0x4bd: JUMP v4ba(0x100c)

    Begin block 0x100c
    prev=[0x4b6], succ=[0x4be]
    =================================
    0x100d: v100d(0x4) = CONST 
    0x100f: v100f = SLOAD v100d(0x4)
    0x1011: JUMP v4b7(0x4be)

    Begin block 0x4be
    prev=[0x100c], succ=[]
    =================================
    0x4bf: v4bf(0x40) = CONST 
    0x4c1: v4c1 = MLOAD v4bf(0x40)
    0x4c5: MSTORE v4c1, v100f
    0x4c6: v4c6(0x20) = CONST 
    0x4c8: v4c8 = ADD v4c6(0x20), v4c1
    0x4cc: v4cc(0x40) = CONST 
    0x4ce: v4ce = MLOAD v4cc(0x40)
    0x4d1: v4d1 = SUB v4c8, v4ce
    0x4d3: RETURN v4ce, v4d1

}

function withdraw(address)() public {
    Begin block 0x4d4
    prev=[], succ=[0x4db, 0x4df]
    =================================
    0x4d5: v4d5 = CALLVALUE 
    0x4d6: v4d6 = ISZERO v4d5
    0x4d7: v4d7(0x4df) = CONST 
    0x4da: JUMPI v4d7(0x4df), v4d6

    Begin block 0x4db
    prev=[0x4d4], succ=[]
    =================================
    0x4db: v4db(0x0) = CONST 
    0x4de: REVERT v4db(0x0), v4db(0x0)

    Begin block 0x4df
    prev=[0x4d4], succ=[0x50b]
    =================================
    0x4e0: v4e0(0x50b) = CONST 
    0x4e3: v4e3(0x4) = CONST 
    0x4e7: v4e7 = CALLDATALOAD v4e3(0x4)
    0x4e8: v4e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4fd: v4fd = AND v4e8(0xffffffffffffffffffffffffffffffffffffffff), v4e7
    0x4ff: v4ff(0x20) = CONST 
    0x501: v501(0x24) = ADD v4ff(0x20), v4e3(0x4)
    0x507: v507(0x1012) = CONST 
    0x50a: CALLPRIVATE v507(0x1012), v4fd, v4e0(0x50b)

    Begin block 0x50b
    prev=[0x4df], succ=[]
    =================================
    0x50c: STOP 

}

function multisigAddress()() public {
    Begin block 0x50d
    prev=[], succ=[0x514, 0x518]
    =================================
    0x50e: v50e = CALLVALUE 
    0x50f: v50f = ISZERO v50e
    0x510: v510(0x518) = CONST 
    0x513: JUMPI v510(0x518), v50f

    Begin block 0x514
    prev=[0x50d], succ=[]
    =================================
    0x514: v514(0x0) = CONST 
    0x517: REVERT v514(0x0), v514(0x0)

    Begin block 0x518
    prev=[0x50d], succ=[0x1151]
    =================================
    0x519: v519(0x520) = CONST 
    0x51c: v51c(0x1151) = CONST 
    0x51f: JUMP v51c(0x1151)

    Begin block 0x1151
    prev=[0x518], succ=[0x520]
    =================================
    0x1152: v1152(0xa) = CONST 
    0x1154: v1154(0x0) = CONST 
    0x1157: v1157 = SLOAD v1152(0xa)
    0x1159: v1159(0x100) = CONST 
    0x115c: v115c(0x1) = EXP v1159(0x100), v1154(0x0)
    0x115e: v115e = DIV v1157, v115c(0x1)
    0x115f: v115f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1174: v1174 = AND v115f(0xffffffffffffffffffffffffffffffffffffffff), v115e
    0x1176: JUMP v519(0x520)

    Begin block 0x520
    prev=[0x1151], succ=[]
    =================================
    0x521: v521(0x40) = CONST 
    0x523: v523 = MLOAD v521(0x40)
    0x526: v526(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x53b: v53b = AND v526(0xffffffffffffffffffffffffffffffffffffffff), v1174
    0x53c: v53c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x551: v551 = AND v53c(0xffffffffffffffffffffffffffffffffffffffff), v53b
    0x553: MSTORE v523, v551
    0x554: v554(0x20) = CONST 
    0x556: v556 = ADD v554(0x20), v523
    0x55a: v55a(0x40) = CONST 
    0x55c: v55c = MLOAD v55a(0x40)
    0x55f: v55f = SUB v556, v55c
    0x561: RETURN v55c, v55f

}

function burnTokens(uint256)() public {
    Begin block 0x562
    prev=[], succ=[0x569, 0x56d]
    =================================
    0x563: v563 = CALLVALUE 
    0x564: v564 = ISZERO v563
    0x565: v565(0x56d) = CONST 
    0x568: JUMPI v565(0x56d), v564

    Begin block 0x569
    prev=[0x562], succ=[]
    =================================
    0x569: v569(0x0) = CONST 
    0x56c: REVERT v569(0x0), v569(0x0)

    Begin block 0x56d
    prev=[0x562], succ=[0x1177]
    =================================
    0x56e: v56e(0x583) = CONST 
    0x571: v571(0x4) = CONST 
    0x575: v575 = CALLDATALOAD v571(0x4)
    0x577: v577(0x20) = CONST 
    0x579: v579(0x24) = ADD v577(0x20), v571(0x4)
    0x57f: v57f(0x1177) = CONST 
    0x582: JUMP v57f(0x1177)

    Begin block 0x1177
    prev=[0x56d], succ=[0x11cf, 0x11d3]
    =================================
    0x1178: v1178(0x1) = CONST 
    0x117a: v117a(0x0) = CONST 
    0x117d: v117d = SLOAD v1178(0x1)
    0x117f: v117f(0x100) = CONST 
    0x1182: v1182(0x1) = EXP v117f(0x100), v117a(0x0)
    0x1184: v1184 = DIV v117d, v1182(0x1)
    0x1185: v1185(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x119a: v119a = AND v1185(0xffffffffffffffffffffffffffffffffffffffff), v1184
    0x119b: v119b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b0: v11b0 = AND v119b(0xffffffffffffffffffffffffffffffffffffffff), v119a
    0x11b1: v11b1 = CALLER 
    0x11b2: v11b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c7: v11c7 = AND v11b2(0xffffffffffffffffffffffffffffffffffffffff), v11b1
    0x11c8: v11c8 = EQ v11c7, v11b0
    0x11c9: v11c9 = ISZERO v11c8
    0x11ca: v11ca = ISZERO v11c9
    0x11cb: v11cb(0x11d3) = CONST 
    0x11ce: JUMPI v11cb(0x11d3), v11ca

    Begin block 0x11cf
    prev=[0x1177], succ=[]
    =================================
    0x11cf: v11cf(0x0) = CONST 
    0x11d2: REVERT v11cf(0x0), v11cf(0x0)

    Begin block 0x11d3
    prev=[0x1177], succ=[0x121c, 0x1220]
    =================================
    0x11d5: v11d5(0x7) = CONST 
    0x11d7: v11d7(0x0) = CONST 
    0x11d9: v11d9 = CALLER 
    0x11da: v11da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ef: v11ef = AND v11da(0xffffffffffffffffffffffffffffffffffffffff), v11d9
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1205: v1205 = AND v11f0(0xffffffffffffffffffffffffffffffffffffffff), v11ef
    0x1207: MSTORE v11d7(0x0), v1205
    0x1208: v1208(0x20) = CONST 
    0x120a: v120a(0x20) = ADD v1208(0x20), v11d7(0x0)
    0x120d: MSTORE v120a(0x20), v11d5(0x7)
    0x120e: v120e(0x20) = CONST 
    0x1210: v1210(0x40) = ADD v120e(0x20), v120a(0x20)
    0x1211: v1211(0x0) = CONST 
    0x1213: v1213 = SHA3 v1211(0x0), v1210(0x40)
    0x1214: v1214 = SLOAD v1213
    0x1215: v1215 = GT v1214, v575
    0x1216: v1216 = ISZERO v1215
    0x1217: v1217 = ISZERO v1216
    0x1218: v1218(0x1220) = CONST 
    0x121b: JUMPI v1218(0x1220), v1217

    Begin block 0x121c
    prev=[0x11d3], succ=[]
    =================================
    0x121c: v121c(0x0) = CONST 
    0x121f: REVERT v121c(0x0), v121c(0x0)

    Begin block 0x1220
    prev=[0x11d3], succ=[0x583]
    =================================
    0x1222: v1222(0x3) = CONST 
    0x1224: v1224(0x0) = CONST 
    0x1228: v1228 = SLOAD v1222(0x3)
    0x1229: v1229 = ADD v1228, v575
    0x122f: SSTORE v1222(0x3), v1229
    0x1232: v1232(0x7) = CONST 
    0x1234: v1234(0x0) = CONST 
    0x1236: v1236 = CALLER 
    0x1237: v1237(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124c: v124c = AND v1237(0xffffffffffffffffffffffffffffffffffffffff), v1236
    0x124d: v124d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1262: v1262 = AND v124d(0xffffffffffffffffffffffffffffffffffffffff), v124c
    0x1264: MSTORE v1234(0x0), v1262
    0x1265: v1265(0x20) = CONST 
    0x1267: v1267(0x20) = ADD v1265(0x20), v1234(0x0)
    0x126a: MSTORE v1267(0x20), v1232(0x7)
    0x126b: v126b(0x20) = CONST 
    0x126d: v126d(0x40) = ADD v126b(0x20), v1267(0x20)
    0x126e: v126e(0x0) = CONST 
    0x1270: v1270 = SHA3 v126e(0x0), v126d(0x40)
    0x1271: v1271(0x0) = CONST 
    0x1275: v1275 = SLOAD v1270
    0x1276: v1276 = SUB v1275, v575
    0x127c: SSTORE v1270, v1276
    0x127e: v127e = CALLER 
    0x127f: v127f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1294: v1294 = AND v127f(0xffffffffffffffffffffffffffffffffffffffff), v127e
    0x1295: v1295(0xd1df306c742159c188c29d2c167874a39b84fd0f96f794ad7ea53295680ec1c5) = CONST 
    0x12b7: v12b7(0x40) = CONST 
    0x12b9: v12b9 = MLOAD v12b7(0x40)
    0x12bd: MSTORE v12b9, v575
    0x12be: v12be(0x20) = CONST 
    0x12c0: v12c0 = ADD v12be(0x20), v12b9
    0x12c4: v12c4(0x40) = CONST 
    0x12c6: v12c6 = MLOAD v12c4(0x40)
    0x12c9: v12c9 = SUB v12c0, v12c6
    0x12cb: LOG2 v12c6, v12c9, v1295(0xd1df306c742159c188c29d2c167874a39b84fd0f96f794ad7ea53295680ec1c5), v1294
    0x12cd: JUMP v56e(0x583)

    Begin block 0x583
    prev=[0x1220], succ=[]
    =================================
    0x584: STOP 

}

function balanceOf(address)() public {
    Begin block 0x585
    prev=[], succ=[0x58c, 0x590]
    =================================
    0x586: v586 = CALLVALUE 
    0x587: v587 = ISZERO v586
    0x588: v588(0x590) = CONST 
    0x58b: JUMPI v588(0x590), v587

    Begin block 0x58c
    prev=[0x585], succ=[]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: REVERT v58c(0x0), v58c(0x0)

    Begin block 0x590
    prev=[0x585], succ=[0x12ce]
    =================================
    0x591: v591(0x5bc) = CONST 
    0x594: v594(0x4) = CONST 
    0x598: v598 = CALLDATALOAD v594(0x4)
    0x599: v599(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ae: v5ae = AND v599(0xffffffffffffffffffffffffffffffffffffffff), v598
    0x5b0: v5b0(0x20) = CONST 
    0x5b2: v5b2(0x24) = ADD v5b0(0x20), v594(0x4)
    0x5b8: v5b8(0x12ce) = CONST 
    0x5bb: JUMP v5b8(0x12ce)

    Begin block 0x12ce
    prev=[0x590], succ=[0x5bc]
    =================================
    0x12cf: v12cf(0x0) = CONST 
    0x12d1: v12d1(0x7) = CONST 
    0x12d3: v12d3(0x0) = CONST 
    0x12d6: v12d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12eb: v12eb = AND v12d6(0xffffffffffffffffffffffffffffffffffffffff), v5ae
    0x12ec: v12ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1301: v1301 = AND v12ec(0xffffffffffffffffffffffffffffffffffffffff), v12eb
    0x1303: MSTORE v12d3(0x0), v1301
    0x1304: v1304(0x20) = CONST 
    0x1306: v1306(0x20) = ADD v1304(0x20), v12d3(0x0)
    0x1309: MSTORE v1306(0x20), v12d1(0x7)
    0x130a: v130a(0x20) = CONST 
    0x130c: v130c(0x40) = ADD v130a(0x20), v1306(0x20)
    0x130d: v130d(0x0) = CONST 
    0x130f: v130f = SHA3 v130d(0x0), v130c(0x40)
    0x1310: v1310 = SLOAD v130f
    0x1316: JUMP v591(0x5bc)

    Begin block 0x5bc
    prev=[0x12ce], succ=[]
    =================================
    0x5bd: v5bd(0x40) = CONST 
    0x5bf: v5bf = MLOAD v5bd(0x40)
    0x5c3: MSTORE v5bf, v1310
    0x5c4: v5c4(0x20) = CONST 
    0x5c6: v5c6 = ADD v5c4(0x20), v5bf
    0x5ca: v5ca(0x40) = CONST 
    0x5cc: v5cc = MLOAD v5ca(0x40)
    0x5cf: v5cf = SUB v5c6, v5cc
    0x5d1: RETURN v5cc, v5cf

}

function crowdsaleIsOpen()() public {
    Begin block 0x5d2
    prev=[], succ=[0x5d9, 0x5dd]
    =================================
    0x5d3: v5d3 = CALLVALUE 
    0x5d4: v5d4 = ISZERO v5d3
    0x5d5: v5d5(0x5dd) = CONST 
    0x5d8: JUMPI v5d5(0x5dd), v5d4

    Begin block 0x5d9
    prev=[0x5d2], succ=[]
    =================================
    0x5d9: v5d9(0x0) = CONST 
    0x5dc: REVERT v5d9(0x0), v5d9(0x0)

    Begin block 0x5dd
    prev=[0x5d2], succ=[0x1317]
    =================================
    0x5de: v5de(0x5e5) = CONST 
    0x5e1: v5e1(0x1317) = CONST 
    0x5e4: JUMP v5e1(0x1317)

    Begin block 0x1317
    prev=[0x5dd], succ=[0x5e5]
    =================================
    0x1318: v1318(0x6) = CONST 
    0x131a: v131a(0x0) = CONST 
    0x131d: v131d = SLOAD v1318(0x6)
    0x131f: v131f(0x100) = CONST 
    0x1322: v1322(0x1) = EXP v131f(0x100), v131a(0x0)
    0x1324: v1324 = DIV v131d, v1322(0x1)
    0x1325: v1325(0xff) = CONST 
    0x1327: v1327 = AND v1325(0xff), v1324
    0x1329: JUMP v5de(0x5e5)

    Begin block 0x5e5
    prev=[0x1317], succ=[]
    =================================
    0x5e6: v5e6(0x40) = CONST 
    0x5e8: v5e8 = MLOAD v5e6(0x40)
    0x5eb: v5eb = ISZERO v1327
    0x5ec: v5ec = ISZERO v5eb
    0x5ed: v5ed = ISZERO v5ec
    0x5ee: v5ee = ISZERO v5ed
    0x5f0: MSTORE v5e8, v5ee
    0x5f1: v5f1(0x20) = CONST 
    0x5f3: v5f3 = ADD v5f1(0x20), v5e8
    0x5f7: v5f7(0x40) = CONST 
    0x5f9: v5f9 = MLOAD v5f7(0x40)
    0x5fc: v5fc = SUB v5f3, v5f9
    0x5fe: RETURN v5f9, v5fc

}

function owner()() public {
    Begin block 0x5ff
    prev=[], succ=[0x606, 0x60a]
    =================================
    0x600: v600 = CALLVALUE 
    0x601: v601 = ISZERO v600
    0x602: v602(0x60a) = CONST 
    0x605: JUMPI v602(0x60a), v601

    Begin block 0x606
    prev=[0x5ff], succ=[]
    =================================
    0x606: v606(0x0) = CONST 
    0x609: REVERT v606(0x0), v606(0x0)

    Begin block 0x60a
    prev=[0x5ff], succ=[0x132a]
    =================================
    0x60b: v60b(0x612) = CONST 
    0x60e: v60e(0x132a) = CONST 
    0x611: JUMP v60e(0x132a)

    Begin block 0x132a
    prev=[0x60a], succ=[0x612]
    =================================
    0x132b: v132b(0x1) = CONST 
    0x132d: v132d(0x0) = CONST 
    0x1330: v1330 = SLOAD v132b(0x1)
    0x1332: v1332(0x100) = CONST 
    0x1335: v1335(0x1) = EXP v1332(0x100), v132d(0x0)
    0x1337: v1337 = DIV v1330, v1335(0x1)
    0x1338: v1338(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x134d: v134d = AND v1338(0xffffffffffffffffffffffffffffffffffffffff), v1337
    0x134f: JUMP v60b(0x612)

    Begin block 0x612
    prev=[0x132a], succ=[]
    =================================
    0x613: v613(0x40) = CONST 
    0x615: v615 = MLOAD v613(0x40)
    0x618: v618(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62d: v62d = AND v618(0xffffffffffffffffffffffffffffffffffffffff), v134d
    0x62e: v62e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x643: v643 = AND v62e(0xffffffffffffffffffffffffffffffffffffffff), v62d
    0x645: MSTORE v615, v643
    0x646: v646(0x20) = CONST 
    0x648: v648 = ADD v646(0x20), v615
    0x64c: v64c(0x40) = CONST 
    0x64e: v64e = MLOAD v64c(0x40)
    0x651: v651 = SUB v648, v64e
    0x653: RETURN v64e, v651

}

function symbol()() public {
    Begin block 0x654
    prev=[], succ=[0x65b, 0x65f]
    =================================
    0x655: v655 = CALLVALUE 
    0x656: v656 = ISZERO v655
    0x657: v657(0x65f) = CONST 
    0x65a: JUMPI v657(0x65f), v656

    Begin block 0x65b
    prev=[0x654], succ=[]
    =================================
    0x65b: v65b(0x0) = CONST 
    0x65e: REVERT v65b(0x0), v65b(0x0)

    Begin block 0x65f
    prev=[0x654], succ=[0x1350]
    =================================
    0x660: v660(0x667) = CONST 
    0x663: v663(0x1350) = CONST 
    0x666: JUMP v663(0x1350)

    Begin block 0x1350
    prev=[0x65f], succ=[0x667]
    =================================
    0x1351: v1351(0x40) = CONST 
    0x1354: v1354 = MLOAD v1351(0x40)
    0x1357: v1357 = ADD v1354, v1351(0x40)
    0x1358: v1358(0x40) = CONST 
    0x135a: MSTORE v1358(0x40), v1357
    0x135c: v135c(0x4) = CONST 
    0x135f: MSTORE v1354, v135c(0x4)
    0x1360: v1360(0x20) = CONST 
    0x1362: v1362 = ADD v1360(0x20), v1354
    0x1363: v1363(0x4453424300000000000000000000000000000000000000000000000000000000) = CONST 
    0x1385: MSTORE v1362, v1363(0x4453424300000000000000000000000000000000000000000000000000000000)
    0x1388: JUMP v660(0x667)

    Begin block 0x667
    prev=[0x1350], succ=[0x68c]
    =================================
    0x668: v668(0x40) = CONST 
    0x66a: v66a = MLOAD v668(0x40)
    0x66d: v66d(0x20) = CONST 
    0x66f: v66f = ADD v66d(0x20), v66a
    0x672: v672 = SUB v66f, v66a
    0x674: MSTORE v66a, v672
    0x678: v678 = MLOAD v1354
    0x67a: MSTORE v66f, v678
    0x67b: v67b(0x20) = CONST 
    0x67d: v67d = ADD v67b(0x20), v66f
    0x681: v681 = MLOAD v1354
    0x683: v683(0x20) = CONST 
    0x685: v685 = ADD v683(0x20), v1354
    0x68a: v68a(0x0) = CONST 
    0x6564: v6564(0x68c) = CONST 
    0x6584: JUMP v6564(0x68c)

    Begin block 0x68c
    prev=[0x667, 0x695], succ=[0x695, 0x6a7]
    =================================
    0x68c_0x0: v68c_0 = PHI v68a(0x0), v6a0
    0x68f: v68f = LT v68c_0, v681
    0x690: v690 = ISZERO v68f
    0x691: v691(0x6a7) = CONST 
    0x694: JUMPI v691(0x6a7), v690

    Begin block 0x695
    prev=[0x68c], succ=[0x68c]
    =================================
    0x695_0x0: v695_0 = PHI v68a(0x0), v6a0
    0x697: v697 = ADD v685, v695_0
    0x698: v698 = MLOAD v697
    0x69b: v69b = ADD v67d, v695_0
    0x69c: MSTORE v69b, v698
    0x69d: v69d(0x20) = CONST 
    0x6a0: v6a0 = ADD v695_0, v69d(0x20)
    0x6a3: v6a3(0x68c) = CONST 
    0x6a6: JUMP v6a3(0x68c)

    Begin block 0x6a7
    prev=[0x68c], succ=[0x6bb, 0x6d4]
    =================================
    0x6b0: v6b0 = ADD v681, v67d
    0x6b2: v6b2(0x1f) = CONST 
    0x6b4: v6b4 = AND v6b2(0x1f), v681
    0x6b6: v6b6 = ISZERO v6b4
    0x6b7: v6b7(0x6d4) = CONST 
    0x6ba: JUMPI v6b7(0x6d4), v6b6

    Begin block 0x6bb
    prev=[0x6a7], succ=[0x6d4]
    =================================
    0x6bd: v6bd = SUB v6b0, v6b4
    0x6bf: v6bf = MLOAD v6bd
    0x6c0: v6c0(0x1) = CONST 
    0x6c3: v6c3(0x20) = CONST 
    0x6c5: v6c5 = SUB v6c3(0x20), v6b4
    0x6c6: v6c6(0x100) = CONST 
    0x6c9: v6c9 = EXP v6c6(0x100), v6c5
    0x6ca: v6ca = SUB v6c9, v6c0(0x1)
    0x6cb: v6cb = NOT v6ca
    0x6cc: v6cc = AND v6cb, v6bf
    0x6ce: MSTORE v6bd, v6cc
    0x6cf: v6cf(0x20) = CONST 
    0x6d1: v6d1 = ADD v6cf(0x20), v6bd
    0x6f64: v6f64(0x6d4) = CONST 
    0x6f84: JUMP v6f64(0x6d4)

    Begin block 0x6d4
    prev=[0x6a7, 0x6bb], succ=[]
    =================================
    0x6d4_0x1: v6d4_1 = PHI v6b0, v6d1
    0x6da: v6da(0x40) = CONST 
    0x6dc: v6dc = MLOAD v6da(0x40)
    0x6df: v6df = SUB v6d4_1, v6dc
    0x6e1: RETURN v6dc, v6df

}

function changeOwner(address)() public {
    Begin block 0x6e2
    prev=[], succ=[0x6e9, 0x6ed]
    =================================
    0x6e3: v6e3 = CALLVALUE 
    0x6e4: v6e4 = ISZERO v6e3
    0x6e5: v6e5(0x6ed) = CONST 
    0x6e8: JUMPI v6e5(0x6ed), v6e4

    Begin block 0x6e9
    prev=[0x6e2], succ=[]
    =================================
    0x6e9: v6e9(0x0) = CONST 
    0x6ec: REVERT v6e9(0x0), v6e9(0x0)

    Begin block 0x6ed
    prev=[0x6e2], succ=[0x1389]
    =================================
    0x6ee: v6ee(0x719) = CONST 
    0x6f1: v6f1(0x4) = CONST 
    0x6f5: v6f5 = CALLDATALOAD v6f1(0x4)
    0x6f6: v6f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x70b: v70b = AND v6f6(0xffffffffffffffffffffffffffffffffffffffff), v6f5
    0x70d: v70d(0x20) = CONST 
    0x70f: v70f(0x24) = ADD v70d(0x20), v6f1(0x4)
    0x715: v715(0x1389) = CONST 
    0x718: JUMP v715(0x1389)

    Begin block 0x1389
    prev=[0x6ed], succ=[0x13e1, 0x13e5]
    =================================
    0x138a: v138a(0x1) = CONST 
    0x138c: v138c(0x0) = CONST 
    0x138f: v138f = SLOAD v138a(0x1)
    0x1391: v1391(0x100) = CONST 
    0x1394: v1394(0x1) = EXP v1391(0x100), v138c(0x0)
    0x1396: v1396 = DIV v138f, v1394(0x1)
    0x1397: v1397(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ac: v13ac = AND v1397(0xffffffffffffffffffffffffffffffffffffffff), v1396
    0x13ad: v13ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c2: v13c2 = AND v13ad(0xffffffffffffffffffffffffffffffffffffffff), v13ac
    0x13c3: v13c3 = CALLER 
    0x13c4: v13c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d9: v13d9 = AND v13c4(0xffffffffffffffffffffffffffffffffffffffff), v13c3
    0x13da: v13da = EQ v13d9, v13c2
    0x13db: v13db = ISZERO v13da
    0x13dc: v13dc = ISZERO v13db
    0x13dd: v13dd(0x13e5) = CONST 
    0x13e0: JUMPI v13dd(0x13e5), v13dc

    Begin block 0x13e1
    prev=[0x1389], succ=[]
    =================================
    0x13e1: v13e1(0x0) = CONST 
    0x13e4: REVERT v13e1(0x0), v13e1(0x0)

    Begin block 0x13e5
    prev=[0x1389], succ=[0x719]
    =================================
    0x13e7: v13e7(0x1) = CONST 
    0x13e9: v13e9(0x0) = CONST 
    0x13eb: v13eb(0x100) = CONST 
    0x13ee: v13ee(0x1) = EXP v13eb(0x100), v13e9(0x0)
    0x13f0: v13f0 = SLOAD v13e7(0x1)
    0x13f2: v13f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1407: v1407(0xffffffffffffffffffffffffffffffffffffffff) = MUL v13f2(0xffffffffffffffffffffffffffffffffffffffff), v13ee(0x1)
    0x1408: v1408(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1407(0xffffffffffffffffffffffffffffffffffffffff)
    0x1409: v1409 = AND v1408(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v13f0
    0x140c: v140c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1421: v1421 = AND v140c(0xffffffffffffffffffffffffffffffffffffffff), v70b
    0x1422: v1422 = MUL v1421, v13ee(0x1)
    0x1423: v1423 = OR v1422, v1409
    0x1425: SSTORE v13e7(0x1), v1423
    0x1428: JUMP v6ee(0x719)

    Begin block 0x719
    prev=[0x13e5], succ=[]
    =================================
    0x71a: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x71b
    prev=[], succ=[0x722, 0x726]
    =================================
    0x71c: v71c = CALLVALUE 
    0x71d: v71d = ISZERO v71c
    0x71e: v71e(0x726) = CONST 
    0x721: JUMPI v71e(0x726), v71d

    Begin block 0x722
    prev=[0x71b], succ=[]
    =================================
    0x722: v722(0x0) = CONST 
    0x725: REVERT v722(0x0), v722(0x0)

    Begin block 0x726
    prev=[0x71b], succ=[0x1429]
    =================================
    0x727: v727(0x75b) = CONST 
    0x72a: v72a(0x4) = CONST 
    0x72e: v72e = CALLDATALOAD v72a(0x4)
    0x72f: v72f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x744: v744 = AND v72f(0xffffffffffffffffffffffffffffffffffffffff), v72e
    0x746: v746(0x20) = CONST 
    0x748: v748(0x24) = ADD v746(0x20), v72a(0x4)
    0x74d: v74d = CALLDATALOAD v748(0x24)
    0x74f: v74f(0x20) = CONST 
    0x751: v751(0x44) = ADD v74f(0x20), v748(0x24)
    0x757: v757(0x1429) = CONST 
    0x75a: JUMP v757(0x1429)

    Begin block 0x1429
    prev=[0x726], succ=[0x1475, 0x1479]
    =================================
    0x142a: v142a(0x0) = CONST 
    0x142d: v142d(0x7) = CONST 
    0x142f: v142f(0x0) = CONST 
    0x1431: v1431 = CALLER 
    0x1432: v1432(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1447: v1447 = AND v1432(0xffffffffffffffffffffffffffffffffffffffff), v1431
    0x1448: v1448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145d: v145d = AND v1448(0xffffffffffffffffffffffffffffffffffffffff), v1447
    0x145f: MSTORE v142f(0x0), v145d
    0x1460: v1460(0x20) = CONST 
    0x1462: v1462(0x20) = ADD v1460(0x20), v142f(0x0)
    0x1465: MSTORE v1462(0x20), v142d(0x7)
    0x1466: v1466(0x20) = CONST 
    0x1468: v1468(0x40) = ADD v1466(0x20), v1462(0x20)
    0x1469: v1469(0x0) = CONST 
    0x146b: v146b = SHA3 v1469(0x0), v1468(0x40)
    0x146c: v146c = SLOAD v146b
    0x146d: v146d = LT v146c, v74d
    0x146e: v146e = ISZERO v146d
    0x146f: v146f = ISZERO v146e
    0x1470: v1470 = ISZERO v146f
    0x1471: v1471(0x1479) = CONST 
    0x1474: JUMPI v1471(0x1479), v1470

    Begin block 0x1475
    prev=[0x1429], succ=[]
    =================================
    0x1475: v1475(0x0) = CONST 
    0x1478: REVERT v1475(0x0), v1475(0x0)

    Begin block 0x1479
    prev=[0x1429], succ=[0x1503, 0x1507]
    =================================
    0x147a: v147a(0x7) = CONST 
    0x147c: v147c(0x0) = CONST 
    0x147f: v147f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1494: v1494 = AND v147f(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x1495: v1495(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14aa: v14aa = AND v1495(0xffffffffffffffffffffffffffffffffffffffff), v1494
    0x14ac: MSTORE v147c(0x0), v14aa
    0x14ad: v14ad(0x20) = CONST 
    0x14af: v14af(0x20) = ADD v14ad(0x20), v147c(0x0)
    0x14b2: MSTORE v14af(0x20), v147a(0x7)
    0x14b3: v14b3(0x20) = CONST 
    0x14b5: v14b5(0x40) = ADD v14b3(0x20), v14af(0x20)
    0x14b6: v14b6(0x0) = CONST 
    0x14b8: v14b8 = SHA3 v14b6(0x0), v14b5(0x40)
    0x14b9: v14b9 = SLOAD v14b8
    0x14bb: v14bb(0x7) = CONST 
    0x14bd: v14bd(0x0) = CONST 
    0x14c0: v14c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d5: v14d5 = AND v14c0(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x14d6: v14d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14eb: v14eb = AND v14d6(0xffffffffffffffffffffffffffffffffffffffff), v14d5
    0x14ed: MSTORE v14bd(0x0), v14eb
    0x14ee: v14ee(0x20) = CONST 
    0x14f0: v14f0(0x20) = ADD v14ee(0x20), v14bd(0x0)
    0x14f3: MSTORE v14f0(0x20), v14bb(0x7)
    0x14f4: v14f4(0x20) = CONST 
    0x14f6: v14f6(0x40) = ADD v14f4(0x20), v14f0(0x20)
    0x14f7: v14f7(0x0) = CONST 
    0x14f9: v14f9 = SHA3 v14f7(0x0), v14f6(0x40)
    0x14fa: v14fa = SLOAD v14f9
    0x14fb: v14fb = ADD v14fa, v74d
    0x14fc: v14fc = GT v14fb, v14b9
    0x14fd: v14fd = ISZERO v14fc
    0x14fe: v14fe = ISZERO v14fd
    0x14ff: v14ff(0x1507) = CONST 
    0x1502: JUMPI v14ff(0x1507), v14fe

    Begin block 0x1503
    prev=[0x1479], succ=[]
    =================================
    0x1503: v1503(0x0) = CONST 
    0x1506: REVERT v1503(0x0), v1503(0x0)

    Begin block 0x1507
    prev=[0x1479], succ=[0x75b]
    =================================
    0x1509: v1509(0x7) = CONST 
    0x150b: v150b(0x0) = CONST 
    0x150d: v150d = CALLER 
    0x150e: v150e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1523: v1523 = AND v150e(0xffffffffffffffffffffffffffffffffffffffff), v150d
    0x1524: v1524(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1539: v1539 = AND v1524(0xffffffffffffffffffffffffffffffffffffffff), v1523
    0x153b: MSTORE v150b(0x0), v1539
    0x153c: v153c(0x20) = CONST 
    0x153e: v153e(0x20) = ADD v153c(0x20), v150b(0x0)
    0x1541: MSTORE v153e(0x20), v1509(0x7)
    0x1542: v1542(0x20) = CONST 
    0x1544: v1544(0x40) = ADD v1542(0x20), v153e(0x20)
    0x1545: v1545(0x0) = CONST 
    0x1547: v1547 = SHA3 v1545(0x0), v1544(0x40)
    0x1548: v1548(0x0) = CONST 
    0x154c: v154c = SLOAD v1547
    0x154d: v154d = SUB v154c, v74d
    0x1553: SSTORE v1547, v154d
    0x1556: v1556(0x7) = CONST 
    0x1558: v1558(0x0) = CONST 
    0x155b: v155b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1570: v1570 = AND v155b(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x1571: v1571(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1586: v1586 = AND v1571(0xffffffffffffffffffffffffffffffffffffffff), v1570
    0x1588: MSTORE v1558(0x0), v1586
    0x1589: v1589(0x20) = CONST 
    0x158b: v158b(0x20) = ADD v1589(0x20), v1558(0x0)
    0x158e: MSTORE v158b(0x20), v1556(0x7)
    0x158f: v158f(0x20) = CONST 
    0x1591: v1591(0x40) = ADD v158f(0x20), v158b(0x20)
    0x1592: v1592(0x0) = CONST 
    0x1594: v1594 = SHA3 v1592(0x0), v1591(0x40)
    0x1595: v1595(0x0) = CONST 
    0x1599: v1599 = SLOAD v1594
    0x159a: v159a = ADD v1599, v74d
    0x15a0: SSTORE v1594, v159a
    0x15a3: v15a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b8: v15b8 = AND v15a3(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x15b9: v15b9 = CALLER 
    0x15ba: v15ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15cf: v15cf = AND v15ba(0xffffffffffffffffffffffffffffffffffffffff), v15b9
    0x15d0: v15d0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x15f2: v15f2(0x40) = CONST 
    0x15f4: v15f4 = MLOAD v15f2(0x40)
    0x15f8: MSTORE v15f4, v74d
    0x15f9: v15f9(0x20) = CONST 
    0x15fb: v15fb = ADD v15f9(0x20), v15f4
    0x15ff: v15ff(0x40) = CONST 
    0x1601: v1601 = MLOAD v15ff(0x40)
    0x1604: v1604 = SUB v15fb, v1601
    0x1606: LOG3 v1601, v1604, v15d0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v15cf, v15b8
    0x1607: v1607(0x1) = CONST 
    0x160f: JUMP v727(0x75b)

    Begin block 0x75b
    prev=[0x1507], succ=[]
    =================================
    0x75c: v75c(0x40) = CONST 
    0x75e: v75e = MLOAD v75c(0x40)
    0x761: v761 = ISZERO v1607(0x1)
    0x762: v762 = ISZERO v761
    0x763: v763 = ISZERO v762
    0x764: v764 = ISZERO v763
    0x766: MSTORE v75e, v764
    0x767: v767(0x20) = CONST 
    0x769: v769 = ADD v767(0x20), v75e
    0x76d: v76d(0x40) = CONST 
    0x76f: v76f = MLOAD v76d(0x40)
    0x772: v772 = SUB v769, v76f
    0x774: RETURN v76f, v772

}

function crowdsaleOpen(bool)() public {
    Begin block 0x775
    prev=[], succ=[0x77c, 0x780]
    =================================
    0x776: v776 = CALLVALUE 
    0x777: v777 = ISZERO v776
    0x778: v778(0x780) = CONST 
    0x77b: JUMPI v778(0x780), v777

    Begin block 0x77c
    prev=[0x775], succ=[]
    =================================
    0x77c: v77c(0x0) = CONST 
    0x77f: REVERT v77c(0x0), v77c(0x0)

    Begin block 0x780
    prev=[0x775], succ=[0x1610]
    =================================
    0x781: v781(0x798) = CONST 
    0x784: v784(0x4) = CONST 
    0x788: v788 = CALLDATALOAD v784(0x4)
    0x789: v789 = ISZERO v788
    0x78a: v78a = ISZERO v789
    0x78c: v78c(0x20) = CONST 
    0x78e: v78e(0x24) = ADD v78c(0x20), v784(0x4)
    0x794: v794(0x1610) = CONST 
    0x797: JUMP v794(0x1610)

    Begin block 0x1610
    prev=[0x780], succ=[0x1668, 0x166c]
    =================================
    0x1611: v1611(0x1) = CONST 
    0x1613: v1613(0x0) = CONST 
    0x1616: v1616 = SLOAD v1611(0x1)
    0x1618: v1618(0x100) = CONST 
    0x161b: v161b(0x1) = EXP v1618(0x100), v1613(0x0)
    0x161d: v161d = DIV v1616, v161b(0x1)
    0x161e: v161e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1633: v1633 = AND v161e(0xffffffffffffffffffffffffffffffffffffffff), v161d
    0x1634: v1634(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1649: v1649 = AND v1634(0xffffffffffffffffffffffffffffffffffffffff), v1633
    0x164a: v164a = CALLER 
    0x164b: v164b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1660: v1660 = AND v164b(0xffffffffffffffffffffffffffffffffffffffff), v164a
    0x1661: v1661 = EQ v1660, v1649
    0x1662: v1662 = ISZERO v1661
    0x1663: v1663 = ISZERO v1662
    0x1664: v1664(0x166c) = CONST 
    0x1667: JUMPI v1664(0x166c), v1663

    Begin block 0x1668
    prev=[0x1610], succ=[]
    =================================
    0x1668: v1668(0x0) = CONST 
    0x166b: REVERT v1668(0x0), v1668(0x0)

    Begin block 0x166c
    prev=[0x1610], succ=[0x798]
    =================================
    0x166e: v166e(0x6) = CONST 
    0x1670: v1670(0x0) = CONST 
    0x1672: v1672(0x100) = CONST 
    0x1675: v1675(0x1) = EXP v1672(0x100), v1670(0x0)
    0x1677: v1677 = SLOAD v166e(0x6)
    0x1679: v1679(0xff) = CONST 
    0x167b: v167b(0xff) = MUL v1679(0xff), v1675(0x1)
    0x167c: v167c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v167b(0xff)
    0x167d: v167d = AND v167c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1677
    0x1680: v1680 = ISZERO v78a
    0x1681: v1681 = ISZERO v1680
    0x1682: v1682 = MUL v1681, v1675(0x1)
    0x1683: v1683 = OR v1682, v167d
    0x1685: SSTORE v166e(0x6), v1683
    0x1688: JUMP v781(0x798)

    Begin block 0x798
    prev=[0x166c], succ=[]
    =================================
    0x799: STOP 

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x79a
    prev=[], succ=[0x7a1, 0x7a5]
    =================================
    0x79b: v79b = CALLVALUE 
    0x79c: v79c = ISZERO v79b
    0x79d: v79d(0x7a5) = CONST 
    0x7a0: JUMPI v79d(0x7a5), v79c

    Begin block 0x7a1
    prev=[0x79a], succ=[]
    =================================
    0x7a1: v7a1(0x0) = CONST 
    0x7a4: REVERT v7a1(0x0), v7a1(0x0)

    Begin block 0x7a5
    prev=[0x79a], succ=[0x1689]
    =================================
    0x7a6: v7a6(0x81d) = CONST 
    0x7a9: v7a9(0x4) = CONST 
    0x7ad: v7ad = CALLDATALOAD v7a9(0x4)
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c3: v7c3 = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7ad
    0x7c5: v7c5(0x20) = CONST 
    0x7c7: v7c7(0x24) = ADD v7c5(0x20), v7a9(0x4)
    0x7cc: v7cc = CALLDATALOAD v7c7(0x24)
    0x7ce: v7ce(0x20) = CONST 
    0x7d0: v7d0(0x44) = ADD v7ce(0x20), v7c7(0x24)
    0x7d5: v7d5 = CALLDATALOAD v7d0(0x44)
    0x7d7: v7d7(0x20) = CONST 
    0x7d9: v7d9(0x64) = ADD v7d7(0x20), v7d0(0x44)
    0x7dc: v7dc = ADD v7a9(0x4), v7d5
    0x7de: v7de = CALLDATALOAD v7dc
    0x7e0: v7e0(0x20) = CONST 
    0x7e2: v7e2 = ADD v7e0(0x20), v7dc
    0x7e6: v7e6(0x1f) = CONST 
    0x7e8: v7e8 = ADD v7e6(0x1f), v7de
    0x7e9: v7e9(0x20) = CONST 
    0x7ed: v7ed = DIV v7e8, v7e9(0x20)
    0x7ee: v7ee = MUL v7ed, v7e9(0x20)
    0x7ef: v7ef(0x20) = CONST 
    0x7f1: v7f1 = ADD v7ef(0x20), v7ee
    0x7f2: v7f2(0x40) = CONST 
    0x7f4: v7f4 = MLOAD v7f2(0x40)
    0x7f7: v7f7 = ADD v7f4, v7f1
    0x7f8: v7f8(0x40) = CONST 
    0x7fa: MSTORE v7f8(0x40), v7f7
    0x802: MSTORE v7f4, v7de
    0x803: v803(0x20) = CONST 
    0x805: v805 = ADD v803(0x20), v7f4
    0x80b: CALLDATACOPY v805, v7e2, v7de
    0x80d: v80d = ADD v805, v7de
    0x819: v819(0x1689) = CONST 
    0x81c: JUMP v819(0x1689)

    Begin block 0x1689
    prev=[0x7a5], succ=[0x1699]
    =================================
    0x168a: v168a(0x0) = CONST 
    0x1690: v1690(0x1699) = CONST 
    0x1695: v1695(0xb81) = CONST 
    0x1698: v1698_0 = CALLPRIVATE v1695(0xb81), v7cc, v7c3, v1690(0x1699)

    Begin block 0x1699
    prev=[0x1689], succ=[0x1774]
    =================================
    0x169c: v169c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b1: v16b1 = AND v169c(0xffffffffffffffffffffffffffffffffffffffff), v7c3
    0x16b2: v16b2(0x8f4ffcb1) = CONST 
    0x16b7: v16b7 = CALLER 
    0x16b9: v16b9 = ADDRESS 
    0x16bb: v16bb(0x40) = CONST 
    0x16bd: v16bd = MLOAD v16bb(0x40)
    0x16bf: v16bf(0xffffffff) = CONST 
    0x16c4: v16c4(0x8f4ffcb1) = AND v16bf(0xffffffff), v16b2(0x8f4ffcb1)
    0x16c5: v16c5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x16e3: v16e3(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v16c5(0x100000000000000000000000000000000000000000000000000000000), v16c4(0x8f4ffcb1)
    0x16e5: MSTORE v16bd, v16e3(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x16e6: v16e6(0x4) = CONST 
    0x16e8: v16e8 = ADD v16e6(0x4), v16bd
    0x16eb: v16eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1700: v1700 = AND v16eb(0xffffffffffffffffffffffffffffffffffffffff), v16b7
    0x1701: v1701(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1716: v1716 = AND v1701(0xffffffffffffffffffffffffffffffffffffffff), v1700
    0x1718: MSTORE v16e8, v1716
    0x1719: v1719(0x20) = CONST 
    0x171b: v171b = ADD v1719(0x20), v16e8
    0x171e: MSTORE v171b, v7cc
    0x171f: v171f(0x20) = CONST 
    0x1721: v1721 = ADD v171f(0x20), v171b
    0x1723: v1723(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1738: v1738 = AND v1723(0xffffffffffffffffffffffffffffffffffffffff), v16b9
    0x1739: v1739(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174e: v174e = AND v1739(0xffffffffffffffffffffffffffffffffffffffff), v1738
    0x1750: MSTORE v1721, v174e
    0x1751: v1751(0x20) = CONST 
    0x1753: v1753 = ADD v1751(0x20), v1721
    0x1755: v1755(0x20) = CONST 
    0x1757: v1757 = ADD v1755(0x20), v1753
    0x175a: v175a = SUB v1757, v16e8
    0x175c: MSTORE v1753, v175a
    0x1760: v1760 = MLOAD v7f4
    0x1762: MSTORE v1757, v1760
    0x1763: v1763(0x20) = CONST 
    0x1765: v1765 = ADD v1763(0x20), v1757
    0x1769: v1769 = MLOAD v7f4
    0x176b: v176b(0x20) = CONST 
    0x176d: v176d = ADD v176b(0x20), v7f4
    0x1772: v1772(0x0) = CONST 
    0x7964: v7964(0x1774) = CONST 
    0x7984: JUMP v7964(0x1774)

    Begin block 0x1774
    prev=[0x1699, 0x177d], succ=[0x177d, 0x178f]
    =================================
    0x1774_0x0: v1774_0 = PHI v1772(0x0), v1788
    0x1777: v1777 = LT v1774_0, v1769
    0x1778: v1778 = ISZERO v1777
    0x1779: v1779(0x178f) = CONST 
    0x177c: JUMPI v1779(0x178f), v1778

    Begin block 0x177d
    prev=[0x1774], succ=[0x1774]
    =================================
    0x177d_0x0: v177d_0 = PHI v1772(0x0), v1788
    0x177f: v177f = ADD v176d, v177d_0
    0x1780: v1780 = MLOAD v177f
    0x1783: v1783 = ADD v1765, v177d_0
    0x1784: MSTORE v1783, v1780
    0x1785: v1785(0x20) = CONST 
    0x1788: v1788 = ADD v177d_0, v1785(0x20)
    0x178b: v178b(0x1774) = CONST 
    0x178e: JUMP v178b(0x1774)

    Begin block 0x178f
    prev=[0x1774], succ=[0x17a3, 0x17bc]
    =================================
    0x1798: v1798 = ADD v1769, v1765
    0x179a: v179a(0x1f) = CONST 
    0x179c: v179c = AND v179a(0x1f), v1769
    0x179e: v179e = ISZERO v179c
    0x179f: v179f(0x17bc) = CONST 
    0x17a2: JUMPI v179f(0x17bc), v179e

    Begin block 0x17a3
    prev=[0x178f], succ=[0x17bc]
    =================================
    0x17a5: v17a5 = SUB v1798, v179c
    0x17a7: v17a7 = MLOAD v17a5
    0x17a8: v17a8(0x1) = CONST 
    0x17ab: v17ab(0x20) = CONST 
    0x17ad: v17ad = SUB v17ab(0x20), v179c
    0x17ae: v17ae(0x100) = CONST 
    0x17b1: v17b1 = EXP v17ae(0x100), v17ad
    0x17b2: v17b2 = SUB v17b1, v17a8(0x1)
    0x17b3: v17b3 = NOT v17b2
    0x17b4: v17b4 = AND v17b3, v17a7
    0x17b6: MSTORE v17a5, v17b4
    0x17b7: v17b7(0x20) = CONST 
    0x17b9: v17b9 = ADD v17b7(0x20), v17a5
    0x8364: v8364(0x17bc) = CONST 
    0x8384: JUMP v8364(0x17bc)

    Begin block 0x17bc
    prev=[0x178f, 0x17a3], succ=[0x17d9, 0x17dd]
    =================================
    0x17bc_0x1: v17bc_1 = PHI v1798, v17b9
    0x17c5: v17c5(0x0) = CONST 
    0x17c7: v17c7(0x40) = CONST 
    0x17c9: v17c9 = MLOAD v17c7(0x40)
    0x17cc: v17cc = SUB v17bc_1, v17c9
    0x17ce: v17ce(0x0) = CONST 
    0x17d2: v17d2 = EXTCODESIZE v16b1
    0x17d3: v17d3 = ISZERO v17d2
    0x17d4: v17d4 = ISZERO v17d3
    0x17d5: v17d5(0x17dd) = CONST 
    0x17d8: JUMPI v17d5(0x17dd), v17d4

    Begin block 0x17d9
    prev=[0x17bc], succ=[]
    =================================
    0x17d9: v17d9(0x0) = CONST 
    0x17dc: REVERT v17d9(0x0), v17d9(0x0)

    Begin block 0x17dd
    prev=[0x17bc], succ=[0x17ea, 0x17ee]
    =================================
    0x17de: v17de(0x2c6) = CONST 
    0x17e1: v17e1 = GAS 
    0x17e2: v17e2 = SUB v17e1, v17de(0x2c6)
    0x17e3: v17e3 = CALL v17e2, v16b1, v17ce(0x0), v17c9, v17cc, v17c9, v17c5(0x0)
    0x17e4: v17e4 = ISZERO v17e3
    0x17e5: v17e5 = ISZERO v17e4
    0x17e6: v17e6(0x17ee) = CONST 
    0x17e9: JUMPI v17e6(0x17ee), v17e5

    Begin block 0x17ea
    prev=[0x17dd], succ=[]
    =================================
    0x17ea: v17ea(0x0) = CONST 
    0x17ed: REVERT v17ea(0x0), v17ea(0x0)

    Begin block 0x17ee
    prev=[0x17dd], succ=[0x81d]
    =================================
    0x17f2: v17f2(0x1) = CONST 
    0x17fc: JUMP v7a6(0x81d)

    Begin block 0x81d
    prev=[0x17ee], succ=[]
    =================================
    0x81e: v81e(0x40) = CONST 
    0x820: v820 = MLOAD v81e(0x40)
    0x823: v823 = ISZERO v17f2(0x1)
    0x824: v824 = ISZERO v823
    0x825: v825 = ISZERO v824
    0x826: v826 = ISZERO v825
    0x828: MSTORE v820, v826
    0x829: v829(0x20) = CONST 
    0x82b: v82b = ADD v829(0x20), v820
    0x82f: v82f(0x40) = CONST 
    0x831: v831 = MLOAD v82f(0x40)
    0x834: v834 = SUB v82b, v831
    0x836: RETURN v831, v834

}

function setExchangeRate(uint256)() public {
    Begin block 0x837
    prev=[], succ=[0x83e, 0x842]
    =================================
    0x838: v838 = CALLVALUE 
    0x839: v839 = ISZERO v838
    0x83a: v83a(0x842) = CONST 
    0x83d: JUMPI v83a(0x842), v839

    Begin block 0x83e
    prev=[0x837], succ=[]
    =================================
    0x83e: v83e(0x0) = CONST 
    0x841: REVERT v83e(0x0), v83e(0x0)

    Begin block 0x842
    prev=[0x837], succ=[0x17fd]
    =================================
    0x843: v843(0x858) = CONST 
    0x846: v846(0x4) = CONST 
    0x84a: v84a = CALLDATALOAD v846(0x4)
    0x84c: v84c(0x20) = CONST 
    0x84e: v84e(0x24) = ADD v84c(0x20), v846(0x4)
    0x854: v854(0x17fd) = CONST 
    0x857: JUMP v854(0x17fd)

    Begin block 0x17fd
    prev=[0x842], succ=[0x1855, 0x1859]
    =================================
    0x17fe: v17fe(0x1) = CONST 
    0x1800: v1800(0x0) = CONST 
    0x1803: v1803 = SLOAD v17fe(0x1)
    0x1805: v1805(0x100) = CONST 
    0x1808: v1808(0x1) = EXP v1805(0x100), v1800(0x0)
    0x180a: v180a = DIV v1803, v1808(0x1)
    0x180b: v180b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1820: v1820 = AND v180b(0xffffffffffffffffffffffffffffffffffffffff), v180a
    0x1821: v1821(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1836: v1836 = AND v1821(0xffffffffffffffffffffffffffffffffffffffff), v1820
    0x1837: v1837 = CALLER 
    0x1838: v1838(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184d: v184d = AND v1838(0xffffffffffffffffffffffffffffffffffffffff), v1837
    0x184e: v184e = EQ v184d, v1836
    0x184f: v184f = ISZERO v184e
    0x1850: v1850 = ISZERO v184f
    0x1851: v1851(0x1859) = CONST 
    0x1854: JUMPI v1851(0x1859), v1850

    Begin block 0x1855
    prev=[0x17fd], succ=[]
    =================================
    0x1855: v1855(0x0) = CONST 
    0x1858: REVERT v1855(0x0), v1855(0x0)

    Begin block 0x1859
    prev=[0x17fd], succ=[0x858]
    =================================
    0x185b: v185b(0x4) = CONST 
    0x185f: SSTORE v185b(0x4), v84a
    0x1862: JUMP v843(0x858)

    Begin block 0x858
    prev=[0x1859], succ=[]
    =================================
    0x859: STOP 

}

function allowance(address,address)() public {
    Begin block 0x85a
    prev=[], succ=[0x861, 0x865]
    =================================
    0x85b: v85b = CALLVALUE 
    0x85c: v85c = ISZERO v85b
    0x85d: v85d(0x865) = CONST 
    0x860: JUMPI v85d(0x865), v85c

    Begin block 0x861
    prev=[0x85a], succ=[]
    =================================
    0x861: v861(0x0) = CONST 
    0x864: REVERT v861(0x0), v861(0x0)

    Begin block 0x865
    prev=[0x85a], succ=[0x1863]
    =================================
    0x866: v866(0x8b0) = CONST 
    0x869: v869(0x4) = CONST 
    0x86d: v86d = CALLDATALOAD v869(0x4)
    0x86e: v86e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x883: v883 = AND v86e(0xffffffffffffffffffffffffffffffffffffffff), v86d
    0x885: v885(0x20) = CONST 
    0x887: v887(0x24) = ADD v885(0x20), v869(0x4)
    0x88c: v88c = CALLDATALOAD v887(0x24)
    0x88d: v88d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a2: v8a2 = AND v88d(0xffffffffffffffffffffffffffffffffffffffff), v88c
    0x8a4: v8a4(0x20) = CONST 
    0x8a6: v8a6(0x44) = ADD v8a4(0x20), v887(0x24)
    0x8ac: v8ac(0x1863) = CONST 
    0x8af: JUMP v8ac(0x1863)

    Begin block 0x1863
    prev=[0x865], succ=[0x8b0]
    =================================
    0x1864: v1864(0x0) = CONST 
    0x1866: v1866(0x8) = CONST 
    0x1868: v1868(0x0) = CONST 
    0x186b: v186b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1880: v1880 = AND v186b(0xffffffffffffffffffffffffffffffffffffffff), v883
    0x1881: v1881(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1896: v1896 = AND v1881(0xffffffffffffffffffffffffffffffffffffffff), v1880
    0x1898: MSTORE v1868(0x0), v1896
    0x1899: v1899(0x20) = CONST 
    0x189b: v189b(0x20) = ADD v1899(0x20), v1868(0x0)
    0x189e: MSTORE v189b(0x20), v1866(0x8)
    0x189f: v189f(0x20) = CONST 
    0x18a1: v18a1(0x40) = ADD v189f(0x20), v189b(0x20)
    0x18a2: v18a2(0x0) = CONST 
    0x18a4: v18a4 = SHA3 v18a2(0x0), v18a1(0x40)
    0x18a5: v18a5(0x0) = CONST 
    0x18a8: v18a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18bd: v18bd = AND v18a8(0xffffffffffffffffffffffffffffffffffffffff), v8a2
    0x18be: v18be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d3: v18d3 = AND v18be(0xffffffffffffffffffffffffffffffffffffffff), v18bd
    0x18d5: MSTORE v18a5(0x0), v18d3
    0x18d6: v18d6(0x20) = CONST 
    0x18d8: v18d8(0x20) = ADD v18d6(0x20), v18a5(0x0)
    0x18db: MSTORE v18d8(0x20), v18a4
    0x18dc: v18dc(0x20) = CONST 
    0x18de: v18de(0x40) = ADD v18dc(0x20), v18d8(0x20)
    0x18df: v18df(0x0) = CONST 
    0x18e1: v18e1 = SHA3 v18df(0x0), v18de(0x40)
    0x18e2: v18e2 = SLOAD v18e1
    0x18e9: JUMP v866(0x8b0)

    Begin block 0x8b0
    prev=[0x1863], succ=[]
    =================================
    0x8b1: v8b1(0x40) = CONST 
    0x8b3: v8b3 = MLOAD v8b1(0x40)
    0x8b7: MSTORE v8b3, v18e2
    0x8b8: v8b8(0x20) = CONST 
    0x8ba: v8ba = ADD v8b8(0x20), v8b3
    0x8be: v8be(0x40) = CONST 
    0x8c0: v8c0 = MLOAD v8be(0x40)
    0x8c3: v8c3 = SUB v8ba, v8c0
    0x8c5: RETURN v8c0, v8c3

}

function totalDistributed()() public {
    Begin block 0x8c6
    prev=[], succ=[0x8cd, 0x8d1]
    =================================
    0x8c7: v8c7 = CALLVALUE 
    0x8c8: v8c8 = ISZERO v8c7
    0x8c9: v8c9(0x8d1) = CONST 
    0x8cc: JUMPI v8c9(0x8d1), v8c8

    Begin block 0x8cd
    prev=[0x8c6], succ=[]
    =================================
    0x8cd: v8cd(0x0) = CONST 
    0x8d0: REVERT v8cd(0x0), v8cd(0x0)

    Begin block 0x8d1
    prev=[0x8c6], succ=[0x18ea]
    =================================
    0x8d2: v8d2(0x8d9) = CONST 
    0x8d5: v8d5(0x18ea) = CONST 
    0x8d8: JUMP v8d5(0x18ea)

    Begin block 0x18ea
    prev=[0x8d1], succ=[0x8d9]
    =================================
    0x18eb: v18eb(0x0) = CONST 
    0x18ed: v18ed(0x3) = CONST 
    0x18ef: v18ef = SLOAD v18ed(0x3)
    0x18f0: v18f0(0x2) = CONST 
    0x18f2: v18f2 = SLOAD v18f0(0x2)
    0x18f3: v18f3 = SUB v18f2, v18ef
    0x18f7: JUMP v8d2(0x8d9)

    Begin block 0x8d9
    prev=[0x18ea], succ=[]
    =================================
    0x8da: v8da(0x40) = CONST 
    0x8dc: v8dc = MLOAD v8da(0x40)
    0x8e0: MSTORE v8dc, v18f3
    0x8e1: v8e1(0x20) = CONST 
    0x8e3: v8e3 = ADD v8e1(0x20), v8dc
    0x8e7: v8e7(0x40) = CONST 
    0x8e9: v8e9 = MLOAD v8e7(0x40)
    0x8ec: v8ec = SUB v8e3, v8e9
    0x8ee: RETURN v8e9, v8ec

}

function mintTokens(address,uint256)() public {
    Begin block 0x8ef
    prev=[], succ=[0x8f6, 0x8fa]
    =================================
    0x8f0: v8f0 = CALLVALUE 
    0x8f1: v8f1 = ISZERO v8f0
    0x8f2: v8f2(0x8fa) = CONST 
    0x8f5: JUMPI v8f2(0x8fa), v8f1

    Begin block 0x8f6
    prev=[0x8ef], succ=[]
    =================================
    0x8f6: v8f6(0x0) = CONST 
    0x8f9: REVERT v8f6(0x0), v8f6(0x0)

    Begin block 0x8fa
    prev=[0x8ef], succ=[0x92f]
    =================================
    0x8fb: v8fb(0x92f) = CONST 
    0x8fe: v8fe(0x4) = CONST 
    0x902: v902 = CALLDATALOAD v8fe(0x4)
    0x903: v903(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x918: v918 = AND v903(0xffffffffffffffffffffffffffffffffffffffff), v902
    0x91a: v91a(0x20) = CONST 
    0x91c: v91c(0x24) = ADD v91a(0x20), v8fe(0x4)
    0x921: v921 = CALLDATALOAD v91c(0x24)
    0x923: v923(0x20) = CONST 
    0x925: v925(0x44) = ADD v923(0x20), v91c(0x24)
    0x92b: v92b(0x18f8) = CONST 
    0x92e: CALLPRIVATE v92b(0x18f8), v921, v918, v8fb(0x92f)

    Begin block 0x92f
    prev=[0x8fa], succ=[]
    =================================
    0x930: STOP 

}

function CandyRate()() public {
    Begin block 0x931
    prev=[], succ=[0x938, 0x93c]
    =================================
    0x932: v932 = CALLVALUE 
    0x933: v933 = ISZERO v932
    0x934: v934(0x93c) = CONST 
    0x937: JUMPI v934(0x93c), v933

    Begin block 0x938
    prev=[0x931], succ=[]
    =================================
    0x938: v938(0x0) = CONST 
    0x93b: REVERT v938(0x0), v938(0x0)

    Begin block 0x93c
    prev=[0x931], succ=[0x1962]
    =================================
    0x93d: v93d(0x944) = CONST 
    0x940: v940(0x1962) = CONST 
    0x943: JUMP v940(0x1962)

    Begin block 0x1962
    prev=[0x93c], succ=[0x944]
    =================================
    0x1963: v1963(0x5) = CONST 
    0x1965: v1965 = SLOAD v1963(0x5)
    0x1967: JUMP v93d(0x944)

    Begin block 0x944
    prev=[0x1962], succ=[]
    =================================
    0x945: v945(0x40) = CONST 
    0x947: v947 = MLOAD v945(0x40)
    0x94b: MSTORE v947, v1965
    0x94c: v94c(0x20) = CONST 
    0x94e: v94e = ADD v94c(0x20), v947
    0x952: v952(0x40) = CONST 
    0x954: v954 = MLOAD v952(0x40)
    0x957: v957 = SUB v94e, v954
    0x959: RETURN v954, v957

}

function blacklist(address)() public {
    Begin block 0x95a
    prev=[], succ=[0x961, 0x965]
    =================================
    0x95b: v95b = CALLVALUE 
    0x95c: v95c = ISZERO v95b
    0x95d: v95d(0x965) = CONST 
    0x960: JUMPI v95d(0x965), v95c

    Begin block 0x961
    prev=[0x95a], succ=[]
    =================================
    0x961: v961(0x0) = CONST 
    0x964: REVERT v961(0x0), v961(0x0)

    Begin block 0x965
    prev=[0x95a], succ=[0x1968]
    =================================
    0x966: v966(0x991) = CONST 
    0x969: v969(0x4) = CONST 
    0x96d: v96d = CALLDATALOAD v969(0x4)
    0x96e: v96e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x983: v983 = AND v96e(0xffffffffffffffffffffffffffffffffffffffff), v96d
    0x985: v985(0x20) = CONST 
    0x987: v987(0x24) = ADD v985(0x20), v969(0x4)
    0x98d: v98d(0x1968) = CONST 
    0x990: JUMP v98d(0x1968)

    Begin block 0x1968
    prev=[0x965], succ=[0x991]
    =================================
    0x1969: v1969(0x9) = CONST 
    0x196b: v196b(0x20) = CONST 
    0x196d: MSTORE v196b(0x20), v1969(0x9)
    0x196f: v196f(0x0) = CONST 
    0x1971: MSTORE v196f(0x0), v983
    0x1972: v1972(0x40) = CONST 
    0x1974: v1974(0x0) = CONST 
    0x1976: v1976 = SHA3 v1974(0x0), v1972(0x40)
    0x1977: v1977(0x0) = CONST 
    0x197b: v197b = SLOAD v1976
    0x197d: v197d(0x100) = CONST 
    0x1980: v1980(0x1) = EXP v197d(0x100), v1977(0x0)
    0x1982: v1982 = DIV v197b, v1980(0x1)
    0x1983: v1983(0xff) = CONST 
    0x1985: v1985 = AND v1983(0xff), v1982
    0x1987: JUMP v966(0x991)

    Begin block 0x991
    prev=[0x1968], succ=[]
    =================================
    0x992: v992(0x40) = CONST 
    0x994: v994 = MLOAD v992(0x40)
    0x997: v997 = ISZERO v1985
    0x998: v998 = ISZERO v997
    0x999: v999 = ISZERO v998
    0x99a: v99a = ISZERO v999
    0x99c: MSTORE v994, v99a
    0x99d: v99d(0x20) = CONST 
    0x99f: v99f = ADD v99d(0x20), v994
    0x9a3: v9a3(0x40) = CONST 
    0x9a5: v9a5 = MLOAD v9a3(0x40)
    0x9a8: v9a8 = SUB v99f, v9a5
    0x9aa: RETURN v9a5, v9a8

}

function 0x9ab(v9abarg0, v9abarg1, v9abarg2) private {
    Begin block 0x9ab
    prev=[], succ=[0xa350x9ab, 0xa390x9ab]
    =================================
    0x9ac: v9ac(0x7) = CONST 
    0x9ae: v9ae(0x0) = CONST 
    0x9b1: v9b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c6: v9c6 = AND v9b1(0xffffffffffffffffffffffffffffffffffffffff), v9abarg1
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9dc: v9dc = AND v9c7(0xffffffffffffffffffffffffffffffffffffffff), v9c6
    0x9de: MSTORE v9ae(0x0), v9dc
    0x9df: v9df(0x20) = CONST 
    0x9e1: v9e1(0x20) = ADD v9df(0x20), v9ae(0x0)
    0x9e4: MSTORE v9e1(0x20), v9ac(0x7)
    0x9e5: v9e5(0x20) = CONST 
    0x9e7: v9e7(0x40) = ADD v9e5(0x20), v9e1(0x20)
    0x9e8: v9e8(0x0) = CONST 
    0x9ea: v9ea = SHA3 v9e8(0x0), v9e7(0x40)
    0x9eb: v9eb = SLOAD v9ea
    0x9ed: v9ed(0x7) = CONST 
    0x9ef: v9ef(0x0) = CONST 
    0x9f2: v9f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa07: va07 = AND v9f2(0xffffffffffffffffffffffffffffffffffffffff), v9abarg1
    0xa08: va08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1d: va1d = AND va08(0xffffffffffffffffffffffffffffffffffffffff), va07
    0xa1f: MSTORE v9ef(0x0), va1d
    0xa20: va20(0x20) = CONST 
    0xa22: va22(0x20) = ADD va20(0x20), v9ef(0x0)
    0xa25: MSTORE va22(0x20), v9ed(0x7)
    0xa26: va26(0x20) = CONST 
    0xa28: va28(0x40) = ADD va26(0x20), va22(0x20)
    0xa29: va29(0x0) = CONST 
    0xa2b: va2b = SHA3 va29(0x0), va28(0x40)
    0xa2c: va2c = SLOAD va2b
    0xa2d: va2d = ADD va2c, v9abarg0
    0xa2e: va2e = GT va2d, v9eb
    0xa2f: va2f = ISZERO va2e
    0xa30: va30 = ISZERO va2f
    0xa31: va31(0xa39) = CONST 
    0xa34: JUMPI va31(0xa39), va30

    Begin block 0xa350x9ab
    prev=[0x9ab], succ=[]
    =================================
    0xa350x9ab: v9aba35(0x0) = CONST 
    0xa380x9ab: REVERT v9aba35(0x0), v9aba35(0x0)

    Begin block 0xa390x9ab
    prev=[0x9ab], succ=[0xa450x9ab, 0xa490x9ab]
    =================================
    0xa3b0x9ab: v9aba3b(0x3) = CONST 
    0xa3d0x9ab: v9aba3d = SLOAD v9aba3b(0x3)
    0xa3e0x9ab: v9aba3e = GT v9aba3d, v9abarg0
    0xa3f0x9ab: v9aba3f = ISZERO v9aba3e
    0xa400x9ab: v9aba40 = ISZERO v9aba3f
    0xa410x9ab: v9aba41(0xa49) = CONST 
    0xa440x9ab: JUMPI v9aba41(0xa49), v9aba40

    Begin block 0xa450x9ab
    prev=[0xa390x9ab], succ=[]
    =================================
    0xa450x9ab: v9aba45(0x0) = CONST 
    0xa480x9ab: REVERT v9aba45(0x0), v9aba45(0x0)

    Begin block 0xa490x9ab
    prev=[0xa390x9ab], succ=[]
    =================================
    0xa4b0x9ab: v9aba4b(0x3) = CONST 
    0xa4d0x9ab: v9aba4d(0x0) = CONST 
    0xa510x9ab: v9aba51 = SLOAD v9aba4b(0x3)
    0xa520x9ab: v9aba52 = SUB v9aba51, v9abarg0
    0xa580x9ab: SSTORE v9aba4b(0x3), v9aba52
    0xa5b0x9ab: v9aba5b(0x7) = CONST 
    0xa5d0x9ab: v9aba5d(0x0) = CONST 
    0xa600x9ab: v9aba60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa750x9ab: v9aba75 = AND v9aba60(0xffffffffffffffffffffffffffffffffffffffff), v9abarg1
    0xa760x9ab: v9aba76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8b0x9ab: v9aba8b = AND v9aba76(0xffffffffffffffffffffffffffffffffffffffff), v9aba75
    0xa8d0x9ab: MSTORE v9aba5d(0x0), v9aba8b
    0xa8e0x9ab: v9aba8e(0x20) = CONST 
    0xa900x9ab: v9aba90(0x20) = ADD v9aba8e(0x20), v9aba5d(0x0)
    0xa930x9ab: MSTORE v9aba90(0x20), v9aba5b(0x7)
    0xa940x9ab: v9aba94(0x20) = CONST 
    0xa960x9ab: v9aba96(0x40) = ADD v9aba94(0x20), v9aba90(0x20)
    0xa970x9ab: v9aba97(0x0) = CONST 
    0xa990x9ab: v9aba99 = SHA3 v9aba97(0x0), v9aba96(0x40)
    0xa9a0x9ab: v9aba9a(0x0) = CONST 
    0xa9e0x9ab: v9aba9e = SLOAD v9aba99
    0xa9f0x9ab: v9aba9f = ADD v9aba9e, v9abarg0
    0xaa50x9ab: SSTORE v9aba99, v9aba9f
    0xaa80x9ab: v9abaa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabd0x9ab: v9ababd = AND v9abaa8(0xffffffffffffffffffffffffffffffffffffffff), v9abarg1
    0xabe0x9ab: v9ababe(0x79c65068f81072733b15ab3cba61b23110793f90ab099d228a414b186333a81e) = CONST 
    0xae00x9ab: v9abae0(0x40) = CONST 
    0xae20x9ab: v9abae2 = MLOAD v9abae0(0x40)
    0xae60x9ab: MSTORE v9abae2, v9abarg0
    0xae70x9ab: v9abae7(0x20) = CONST 
    0xae90x9ab: v9abae9 = ADD v9abae7(0x20), v9abae2
    0xaed0x9ab: v9abaed(0x40) = CONST 
    0xaef0x9ab: v9abaef = MLOAD v9abaed(0x40)
    0xaf20x9ab: v9abaf2 = SUB v9abae9, v9abaef
    0xaf40x9ab: LOG2 v9abaef, v9abaf2, v9ababe(0x79c65068f81072733b15ab3cba61b23110793f90ab099d228a414b186333a81e), v9ababd
    0xaf60x9ab: v9abaf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0b0x9ab: v9abb0b = AND v9abaf6(0xffffffffffffffffffffffffffffffffffffffff), v9abarg1
    0xb0c0x9ab: v9abb0c(0x0) = CONST 
    0xb0e0x9ab: v9abb0e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb300x9ab: v9abb30(0x40) = CONST 
    0xb320x9ab: v9abb32 = MLOAD v9abb30(0x40)
    0xb360x9ab: MSTORE v9abb32, v9abarg0
    0xb370x9ab: v9abb37(0x20) = CONST 
    0xb390x9ab: v9abb39 = ADD v9abb37(0x20), v9abb32
    0xb3d0x9ab: v9abb3d(0x40) = CONST 
    0xb3f0x9ab: v9abb3f = MLOAD v9abb3d(0x40)
    0xb420x9ab: v9abb42 = SUB v9abb39, v9abb3f
    0xb440x9ab: LOG3 v9abb3f, v9abb42, v9abb0e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v9abb0c(0x0), v9abb0b
    0xb470x9ab: RETURNPRIVATE v9abarg2

}

function 0xb81(vb81arg0, vb81arg1, vb81arg2) private {
    Begin block 0xb81
    prev=[], succ=[]
    =================================
    0xb82: vb82(0x0) = CONST 
    0xb85: vb85(0x8) = CONST 
    0xb87: vb87(0x0) = CONST 
    0xb89: vb89 = CALLER 
    0xb8a: vb8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9f: vb9f = AND vb8a(0xffffffffffffffffffffffffffffffffffffffff), vb89
    0xba0: vba0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb5: vbb5 = AND vba0(0xffffffffffffffffffffffffffffffffffffffff), vb9f
    0xbb7: MSTORE vb87(0x0), vbb5
    0xbb8: vbb8(0x20) = CONST 
    0xbba: vbba(0x20) = ADD vbb8(0x20), vb87(0x0)
    0xbbd: MSTORE vbba(0x20), vb85(0x8)
    0xbbe: vbbe(0x20) = CONST 
    0xbc0: vbc0(0x40) = ADD vbbe(0x20), vbba(0x20)
    0xbc1: vbc1(0x0) = CONST 
    0xbc3: vbc3 = SHA3 vbc1(0x0), vbc0(0x40)
    0xbc4: vbc4(0x0) = CONST 
    0xbc7: vbc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdc: vbdc = AND vbc7(0xffffffffffffffffffffffffffffffffffffffff), vb81arg1
    0xbdd: vbdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf2: vbf2 = AND vbdd(0xffffffffffffffffffffffffffffffffffffffff), vbdc
    0xbf4: MSTORE vbc4(0x0), vbf2
    0xbf5: vbf5(0x20) = CONST 
    0xbf7: vbf7(0x20) = ADD vbf5(0x20), vbc4(0x0)
    0xbfa: MSTORE vbf7(0x20), vbc3
    0xbfb: vbfb(0x20) = CONST 
    0xbfd: vbfd(0x40) = ADD vbfb(0x20), vbf7(0x20)
    0xbfe: vbfe(0x0) = CONST 
    0xc00: vc00 = SHA3 vbfe(0x0), vbfd(0x40)
    0xc03: SSTORE vc00, vb81arg0
    0xc06: vc06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1b: vc1b = AND vc06(0xffffffffffffffffffffffffffffffffffffffff), vb81arg1
    0xc1c: vc1c = CALLER 
    0xc1d: vc1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc32: vc32 = AND vc1d(0xffffffffffffffffffffffffffffffffffffffff), vc1c
    0xc33: vc33(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xc55: vc55(0x40) = CONST 
    0xc57: vc57 = MLOAD vc55(0x40)
    0xc5b: MSTORE vc57, vb81arg0
    0xc5c: vc5c(0x20) = CONST 
    0xc5e: vc5e = ADD vc5c(0x20), vc57
    0xc62: vc62(0x40) = CONST 
    0xc64: vc64 = MLOAD vc62(0x40)
    0xc67: vc67 = SUB vc5e, vc64
    0xc69: LOG3 vc64, vc67, vc33(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vc32, vc1b
    0xc6a: vc6a(0x1) = CONST 
    0xc72: RETURNPRIVATE vb81arg2, vc6a(0x1)

}

