// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1272
// Public functions (17):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   getOwner()  [0x893d20e8]
//   isLocked()  [0xa4e2d634]
//   isOwner(address)  [0x2f54bf6e]
//   issue(address,uint256)  [0x867904b4]
//   name()  [0x6fdde03]
//   retreiveTokens(address)  [0x96a04925]
//   standard()  [0x5a3b7e42]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   unlock()  [0xa69df4b5]
// Storage (9 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x7, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x7_20_20]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0xd5]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0xd5) = CONST 
    0xa: JUMPI v7(0xd5), v6

    Begin block 0xb
    prev=[0x0], succ=[0x25, 0xab314]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x6fdde03) = CONST 
    0x20: v20 = EQ v19, v1a(0x6fdde03)
    0xa0914: va0914(0xab314) = CONST 
    0xa0934: JUMPI va0914(0xab314), v20

    Begin block 0x25
    prev=[0xb], succ=[0x30, 0xabd14]
    =================================
    0x26: v26(0x95ea7b3) = CONST 
    0x2b: v2b = EQ v26(0x95ea7b3), v19
    0xa1314: va1314(0xabd14) = CONST 
    0xa1334: JUMPI va1314(0xabd14), v2b

    Begin block 0x30
    prev=[0x25], succ=[0x3b, 0xac714]
    =================================
    0x31: v31(0x18160ddd) = CONST 
    0x36: v36 = EQ v31(0x18160ddd), v19
    0xa1d14: va1d14(0xac714) = CONST 
    0xa1d34: JUMPI va1d14(0xac714), v36

    Begin block 0x3b
    prev=[0x30], succ=[0x46, 0xad114]
    =================================
    0x3c: v3c(0x23b872dd) = CONST 
    0x41: v41 = EQ v3c(0x23b872dd), v19
    0xa2714: va2714(0xad114) = CONST 
    0xa2734: JUMPI va2714(0xad114), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0xadb14]
    =================================
    0x47: v47(0x2f54bf6e) = CONST 
    0x4c: v4c = EQ v47(0x2f54bf6e), v19
    0xa3114: va3114(0xadb14) = CONST 
    0xa3134: JUMPI va3114(0xadb14), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0xae514]
    =================================
    0x52: v52(0x313ce567) = CONST 
    0x57: v57 = EQ v52(0x313ce567), v19
    0xa3b14: va3b14(0xae514) = CONST 
    0xa3b34: JUMPI va3b14(0xae514), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0xaef14]
    =================================
    0x5d: v5d(0x5a3b7e42) = CONST 
    0x62: v62 = EQ v5d(0x5a3b7e42), v19
    0xa4514: va4514(0xaef14) = CONST 
    0xa4534: JUMPI va4514(0xaef14), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0xaf914]
    =================================
    0x68: v68(0x70a08231) = CONST 
    0x6d: v6d = EQ v68(0x70a08231), v19
    0xa4f14: va4f14(0xaf914) = CONST 
    0xa4f34: JUMPI va4f14(0xaf914), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0xb0314]
    =================================
    0x73: v73(0x867904b4) = CONST 
    0x78: v78 = EQ v73(0x867904b4), v19
    0xa5914: va5914(0xb0314) = CONST 
    0xa5934: JUMPI va5914(0xb0314), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0xb0d14]
    =================================
    0x7e: v7e(0x893d20e8) = CONST 
    0x83: v83 = EQ v7e(0x893d20e8), v19
    0xa6314: va6314(0xb0d14) = CONST 
    0xa6334: JUMPI va6314(0xb0d14), v83

    Begin block 0x88
    prev=[0x7d], succ=[0x93, 0xb1714]
    =================================
    0x89: v89(0x95d89b41) = CONST 
    0x8e: v8e = EQ v89(0x95d89b41), v19
    0xa6d14: va6d14(0xb1714) = CONST 
    0xa6d34: JUMPI va6d14(0xb1714), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0xb2114]
    =================================
    0x94: v94(0x96a04925) = CONST 
    0x99: v99 = EQ v94(0x96a04925), v19
    0xa7714: va7714(0xb2114) = CONST 
    0xa7734: JUMPI va7714(0xb2114), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0xb2b14]
    =================================
    0x9f: v9f(0xa4e2d634) = CONST 
    0xa4: va4 = EQ v9f(0xa4e2d634), v19
    0xa8114: va8114(0xb2b14) = CONST 
    0xa8134: JUMPI va8114(0xb2b14), va4

    Begin block 0xa9
    prev=[0x9e], succ=[0xb4, 0xb3514]
    =================================
    0xaa: vaa(0xa69df4b5) = CONST 
    0xaf: vaf = EQ vaa(0xa69df4b5), v19
    0xa8b14: va8b14(0xb3514) = CONST 
    0xa8b34: JUMPI va8b14(0xb3514), vaf

    Begin block 0xb4
    prev=[0xa9], succ=[0xbf, 0xb3f14]
    =================================
    0xb5: vb5(0xa9059cbb) = CONST 
    0xba: vba = EQ vb5(0xa9059cbb), v19
    0xa9514: va9514(0xb3f14) = CONST 
    0xa9534: JUMPI va9514(0xb3f14), vba

    Begin block 0xbf
    prev=[0xb4], succ=[0xca, 0xb4914]
    =================================
    0xc0: vc0(0xdd62ed3e) = CONST 
    0xc5: vc5 = EQ vc0(0xdd62ed3e), v19
    0xa9f14: va9f14(0xb4914) = CONST 
    0xa9f34: JUMPI va9f14(0xb4914), vc5

    Begin block 0xca
    prev=[0xbf], succ=[0xd5, 0xb5314]
    =================================
    0xcb: vcb(0xf2fde38b) = CONST 
    0xd0: vd0 = EQ vcb(0xf2fde38b), v19
    0xaa914: vaa914(0xb5314) = CONST 
    0xaa934: JUMPI vaa914(0xb5314), vd0

    Begin block 0xd5
    prev=[0x0, 0xca], succ=[0xd6]
    =================================
    0x1a34: v1a34(0xd6) = CONST 
    0x1a54: JUMP v1a34(0xd6)

    Begin block 0xd6
    prev=[0xd5], succ=[]
    =================================
    0xd7: vd7(0x0) = CONST 
    0xda: REVERT vd7(0x0), vd7(0x0)

    Begin block 0xb5314
    prev=[0xca], succ=[]
    =================================
    0xb5334: vb5334(0x4e3) = CONST 
    0xb5354: CALLPRIVATE vb5334(0x4e3)

    Begin block 0xb4914
    prev=[0xbf], succ=[]
    =================================
    0xb4934: vb4934(0x4ac) = CONST 
    0xb4954: CALLPRIVATE vb4934(0x4ac)

    Begin block 0xb3f14
    prev=[0xb4], succ=[]
    =================================
    0xb3f34: vb3f34(0x476) = CONST 
    0xb3f54: CALLPRIVATE vb3f34(0x476)

    Begin block 0xb3514
    prev=[0xa9], succ=[]
    =================================
    0xb3534: vb3534(0x44f) = CONST 
    0xb3554: CALLPRIVATE vb3534(0x44f)

    Begin block 0xb2b14
    prev=[0x9e], succ=[]
    =================================
    0xb2b34: vb2b34(0x428) = CONST 
    0xb2b54: CALLPRIVATE vb2b34(0x428)

    Begin block 0xb2114
    prev=[0x93], succ=[]
    =================================
    0xb2134: vb2134(0x407) = CONST 
    0xb2154: CALLPRIVATE vb2134(0x407)

    Begin block 0xb1714
    prev=[0x88], succ=[]
    =================================
    0xb1734: vb1734(0x37c) = CONST 
    0xb1754: CALLPRIVATE vb1734(0x37c)

    Begin block 0xb0d14
    prev=[0x7d], succ=[]
    =================================
    0xb0d34: vb0d34(0x34d) = CONST 
    0xb0d54: CALLPRIVATE vb0d34(0x34d)

    Begin block 0xb0314
    prev=[0x72], succ=[]
    =================================
    0xb0334: vb0334(0x317) = CONST 
    0xb0354: CALLPRIVATE vb0334(0x317)

    Begin block 0xaf914
    prev=[0x67], succ=[]
    =================================
    0xaf934: vaf934(0x2e6) = CONST 
    0xaf954: CALLPRIVATE vaf934(0x2e6)

    Begin block 0xaef14
    prev=[0x5c], succ=[]
    =================================
    0xaef34: vaef34(0x25b) = CONST 
    0xaef54: CALLPRIVATE vaef34(0x25b)

    Begin block 0xae514
    prev=[0x51], succ=[]
    =================================
    0xae534: vae534(0x232) = CONST 
    0xae554: CALLPRIVATE vae534(0x232)

    Begin block 0xadb14
    prev=[0x46], succ=[]
    =================================
    0xadb34: vadb34(0x1ff) = CONST 
    0xadb54: CALLPRIVATE vadb34(0x1ff)

    Begin block 0xad114
    prev=[0x3b], succ=[]
    =================================
    0xad134: vad134(0x1c3) = CONST 
    0xad154: CALLPRIVATE vad134(0x1c3)

    Begin block 0xac714
    prev=[0x30], succ=[]
    =================================
    0xac734: vac734(0x19e) = CONST 
    0xac754: CALLPRIVATE vac734(0x19e)

    Begin block 0xabd14
    prev=[0x25], succ=[]
    =================================
    0xabd34: vabd34(0x168) = CONST 
    0xabd54: CALLPRIVATE vabd34(0x168)

    Begin block 0xab314
    prev=[0xb], succ=[]
    =================================
    0xab334: vab334(0xdd) = CONST 
    0xab354: CALLPRIVATE vab334(0xdd)

}

function approve(address,uint256)() public {
    Begin block 0x168
    prev=[], succ=[0x16f, 0x173]
    =================================
    0x169: v169 = CALLVALUE 
    0x16a: v16a = ISZERO v169
    0x16b: v16b(0x173) = CONST 
    0x16e: JUMPI v16b(0x173), v16a

    Begin block 0x16f
    prev=[0x168], succ=[]
    =================================
    0x16f: v16f(0x0) = CONST 
    0x172: REVERT v16f(0x0), v16f(0x0)

    Begin block 0x173
    prev=[0x168], succ=[0x3a04c]
    =================================
    0x174: v174(0x3a04c) = CONST 
    0x177: v177(0x1) = CONST 
    0x179: v179(0xa0) = CONST 
    0x17b: v17b(0x2) = CONST 
    0x17d: v17d(0x10000000000000000000000000000000000000000) = EXP v17b(0x2), v179(0xa0)
    0x17e: v17e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17d(0x10000000000000000000000000000000000000000), v177(0x1)
    0x17f: v17f(0x4) = CONST 
    0x181: v181 = CALLDATALOAD v17f(0x4)
    0x182: v182 = AND v181, v17e(0xffffffffffffffffffffffffffffffffffffffff)
    0x183: v183(0x24) = CONST 
    0x185: v185 = CALLDATALOAD v183(0x24)
    0x186: v186(0x5a2) = CONST 
    0x189: v189_0 = CALLPRIVATE v186(0x5a2), v185, v182, v174(0x3a04c)

    Begin block 0x3a04c
    prev=[0x173], succ=[]
    =================================
    0x3a04d: v3a04d(0x40) = CONST 
    0x3a04f: v3a04f = MLOAD v3a04d(0x40)
    0x3a051: v3a051 = ISZERO v189_0
    0x3a052: v3a052 = ISZERO v3a051
    0x3a054: MSTORE v3a04f, v3a052
    0x3a055: v3a055(0x20) = CONST 
    0x3a057: v3a057 = ADD v3a055(0x20), v3a04f
    0x3a058: v3a058(0x40) = CONST 
    0x3a05a: v3a05a = MLOAD v3a058(0x40)
    0x3a05d: v3a05d = SUB v3a057, v3a05a
    0x3a05f: RETURN v3a05a, v3a05d

}

function totalSupply()() public {
    Begin block 0x19e
    prev=[], succ=[0x1a5, 0x1a9]
    =================================
    0x19f: v19f = CALLVALUE 
    0x1a0: v1a0 = ISZERO v19f
    0x1a1: v1a1(0x1a9) = CONST 
    0x1a4: JUMPI v1a1(0x1a9), v1a0

    Begin block 0x1a5
    prev=[0x19e], succ=[]
    =================================
    0x1a5: v1a5(0x0) = CONST 
    0x1a8: REVERT v1a5(0x0), v1a5(0x0)

    Begin block 0x1a9
    prev=[0x19e], succ=[0x3a07f]
    =================================
    0x1aa: v1aa(0x3a07f) = CONST 
    0x1ad: v1ad(0x5b7) = CONST 
    0x1b0: v1b0_0 = CALLPRIVATE v1ad(0x5b7), v1aa(0x3a07f)

    Begin block 0x3a07f
    prev=[0x1a9], succ=[]
    =================================
    0x3a080: v3a080(0x40) = CONST 
    0x3a082: v3a082 = MLOAD v3a080(0x40)
    0x3a085: MSTORE v3a082, v1b0_0
    0x3a086: v3a086(0x20) = CONST 
    0x3a088: v3a088 = ADD v3a086(0x20), v3a082
    0x3a089: v3a089(0x40) = CONST 
    0x3a08b: v3a08b = MLOAD v3a089(0x40)
    0x3a08e: v3a08e = SUB v3a088, v3a08b
    0x3a090: RETURN v3a08b, v3a08e

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1c3
    prev=[], succ=[0x1ca, 0x1ce]
    =================================
    0x1c4: v1c4 = CALLVALUE 
    0x1c5: v1c5 = ISZERO v1c4
    0x1c6: v1c6(0x1ce) = CONST 
    0x1c9: JUMPI v1c6(0x1ce), v1c5

    Begin block 0x1ca
    prev=[0x1c3], succ=[]
    =================================
    0x1ca: v1ca(0x0) = CONST 
    0x1cd: REVERT v1ca(0x0), v1ca(0x0)

    Begin block 0x1ce
    prev=[0x1c3], succ=[0x3a0b0]
    =================================
    0x1cf: v1cf(0x3a0b0) = CONST 
    0x1d2: v1d2(0x1) = CONST 
    0x1d4: v1d4(0xa0) = CONST 
    0x1d6: v1d6(0x2) = CONST 
    0x1d8: v1d8(0x10000000000000000000000000000000000000000) = EXP v1d6(0x2), v1d4(0xa0)
    0x1d9: v1d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d8(0x10000000000000000000000000000000000000000), v1d2(0x1)
    0x1da: v1da(0x4) = CONST 
    0x1dc: v1dc = CALLDATALOAD v1da(0x4)
    0x1de: v1de = AND v1d9(0xffffffffffffffffffffffffffffffffffffffff), v1dc
    0x1e0: v1e0(0x24) = CONST 
    0x1e2: v1e2 = CALLDATALOAD v1e0(0x24)
    0x1e3: v1e3 = AND v1e2, v1d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e4: v1e4(0x44) = CONST 
    0x1e6: v1e6 = CALLDATALOAD v1e4(0x44)
    0x1e7: v1e7(0x5be) = CONST 
    0x1ea: v1ea_0 = CALLPRIVATE v1e7(0x5be), v1e6, v1e3, v1de, v1cf(0x3a0b0)

    Begin block 0x3a0b0
    prev=[0x1ce], succ=[]
    =================================
    0x3a0b1: v3a0b1(0x40) = CONST 
    0x3a0b3: v3a0b3 = MLOAD v3a0b1(0x40)
    0x3a0b5: v3a0b5 = ISZERO v1ea_0
    0x3a0b6: v3a0b6 = ISZERO v3a0b5
    0x3a0b8: MSTORE v3a0b3, v3a0b6
    0x3a0b9: v3a0b9(0x20) = CONST 
    0x3a0bb: v3a0bb = ADD v3a0b9(0x20), v3a0b3
    0x3a0bc: v3a0bc(0x40) = CONST 
    0x3a0be: v3a0be = MLOAD v3a0bc(0x40)
    0x3a0c1: v3a0c1 = SUB v3a0bb, v3a0be
    0x3a0c3: RETURN v3a0be, v3a0c1

}

function isOwner(address)() public {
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
    prev=[0x1ff], succ=[0x3a0e3]
    =================================
    0x20b: v20b(0x3a0e3) = CONST 
    0x20e: v20e(0x1) = CONST 
    0x210: v210(0xa0) = CONST 
    0x212: v212(0x2) = CONST 
    0x214: v214(0x10000000000000000000000000000000000000000) = EXP v212(0x2), v210(0xa0)
    0x215: v215(0xffffffffffffffffffffffffffffffffffffffff) = SUB v214(0x10000000000000000000000000000000000000000), v20e(0x1)
    0x216: v216(0x4) = CONST 
    0x218: v218 = CALLDATALOAD v216(0x4)
    0x219: v219 = AND v218, v215(0xffffffffffffffffffffffffffffffffffffffff)
    0x21a: v21a(0x5ee) = CONST 
    0x21d: v21d_0 = CALLPRIVATE v21a(0x5ee), v219, v20b(0x3a0e3)

    Begin block 0x3a0e3
    prev=[0x20a], succ=[]
    =================================
    0x3a0e4: v3a0e4(0x40) = CONST 
    0x3a0e6: v3a0e6 = MLOAD v3a0e4(0x40)
    0x3a0e8: v3a0e8 = ISZERO v21d_0
    0x3a0e9: v3a0e9 = ISZERO v3a0e8
    0x3a0eb: MSTORE v3a0e6, v3a0e9
    0x3a0ec: v3a0ec(0x20) = CONST 
    0x3a0ee: v3a0ee = ADD v3a0ec(0x20), v3a0e6
    0x3a0ef: v3a0ef(0x40) = CONST 
    0x3a0f1: v3a0f1 = MLOAD v3a0ef(0x40)
    0x3a0f4: v3a0f4 = SUB v3a0ee, v3a0f1
    0x3a0f6: RETURN v3a0f1, v3a0f4

}

function decimals()() public {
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
    prev=[0x232], succ=[0x605]
    =================================
    0x23e: v23e(0x245) = CONST 
    0x241: v241(0x605) = CONST 
    0x244: JUMP v241(0x605)

    Begin block 0x605
    prev=[0x23d], succ=[0x245]
    =================================
    0x606: v606(0x3) = CONST 
    0x608: v608 = SLOAD v606(0x3)
    0x609: v609(0xff) = CONST 
    0x60b: v60b = AND v609(0xff), v608
    0x60d: JUMP v23e(0x245)

    Begin block 0x245
    prev=[0x605], succ=[]
    =================================
    0x246: v246(0x40) = CONST 
    0x248: v248 = MLOAD v246(0x40)
    0x249: v249(0xff) = CONST 
    0x24d: v24d = AND v60b, v249(0xff)
    0x24f: MSTORE v248, v24d
    0x250: v250(0x20) = CONST 
    0x252: v252 = ADD v250(0x20), v248
    0x253: v253(0x40) = CONST 
    0x255: v255 = MLOAD v253(0x40)
    0x258: v258 = SUB v252, v255
    0x25a: RETURN v255, v258

}

function standard()() public {
    Begin block 0x25b
    prev=[], succ=[0x262, 0x266]
    =================================
    0x25c: v25c = CALLVALUE 
    0x25d: v25d = ISZERO v25c
    0x25e: v25e(0x266) = CONST 
    0x261: JUMPI v25e(0x266), v25d

    Begin block 0x262
    prev=[0x25b], succ=[]
    =================================
    0x262: v262(0x0) = CONST 
    0x265: REVERT v262(0x0), v262(0x0)

    Begin block 0x266
    prev=[0x25b], succ=[0x3a116]
    =================================
    0x267: v267(0x3a116) = CONST 
    0x26a: v26a(0x60e) = CONST 
    0x26d: v26d_0, v26d_1 = CALLPRIVATE v26a(0x60e), v267(0x3a116)

    Begin block 0x3a116
    prev=[0x266], succ=[0x1140x25b]
    =================================
    0x3a117: v3a117(0x40) = CONST 
    0x3a119: v3a119 = MLOAD v3a117(0x40)
    0x3a11a: v3a11a(0x20) = CONST 
    0x3a11e: MSTORE v3a119, v3a11a(0x20)
    0x3a122: v3a122 = ADD v3a119, v3a11a(0x20)
    0x3a126: v3a126 = MLOAD v26d_0
    0x3a128: MSTORE v3a122, v3a126
    0x3a129: v3a129(0x20) = CONST 
    0x3a12b: v3a12b = ADD v3a129(0x20), v3a122
    0x3a12f: v3a12f = MLOAD v26d_0
    0x3a131: v3a131(0x20) = CONST 
    0x3a133: v3a133 = ADD v3a131(0x20), v26d_0
    0x3a138: v3a138(0x0) = CONST 
    0x3c45a: v3c45a(0x114) = CONST 
    0x3c47a: JUMP v3c45a(0x114)

    Begin block 0x1140x25b
    prev=[0x1250x25b, 0x3a116], succ=[0x11d0x25b, 0x12d0x25b]
    =================================
    0x1140x25b_0x0: v11425b_0 = PHI v3a138(0x0), v25b128
    0x1170x25b: v25b117 = LT v11425b_0, v3a12f
    0x1180x25b: v25b118 = ISZERO v25b117
    0x1190x25b: v25b119(0x12d) = CONST 
    0x11c0x25b: JUMPI v25b119(0x12d), v25b118

    Begin block 0x11d0x25b
    prev=[0x1140x25b], succ=[0x1250x25b]
    =================================
    0x11d0x25b_0x0: v11d25b_0 = PHI v3a138(0x0), v25b128
    0x11f0x25b: v25b11f = ADD v3a133, v11d25b_0
    0x1200x25b: v25b120 = MLOAD v25b11f
    0x1230x25b: v25b123 = ADD v3a12b, v11d25b_0
    0x1240x25b: MSTORE v25b123, v25b120
    0x2e340x25b: v25b2e34(0x125) = CONST 
    0x2e540x25b: JUMP v25b2e34(0x125)

    Begin block 0x1250x25b
    prev=[0x11d0x25b], succ=[0x1140x25b]
    =================================
    0x1250x25b_0x0: v12525b_0 = PHI v3a138(0x0), v25b128
    0x1260x25b: v25b126(0x20) = CONST 
    0x1280x25b: v25b128 = ADD v25b126(0x20), v12525b_0
    0x1290x25b: v25b129(0x114) = CONST 
    0x12c0x25b: JUMP v25b129(0x114)

    Begin block 0x12d0x25b
    prev=[0x1140x25b], succ=[0x1410x25b, 0x15a0x25b]
    =================================
    0x1360x25b: v25b136 = ADD v3a12f, v3a12b
    0x1380x25b: v25b138(0x1f) = CONST 
    0x13a0x25b: v25b13a = AND v25b138(0x1f), v3a12f
    0x13c0x25b: v25b13c = ISZERO v25b13a
    0x13d0x25b: v25b13d(0x15a) = CONST 
    0x1400x25b: JUMPI v25b13d(0x15a), v25b13c

    Begin block 0x1410x25b
    prev=[0x12d0x25b], succ=[0x15a0x25b]
    =================================
    0x1430x25b: v25b143 = SUB v25b136, v25b13a
    0x1450x25b: v25b145 = MLOAD v25b143
    0x1460x25b: v25b146(0x1) = CONST 
    0x1490x25b: v25b149(0x20) = CONST 
    0x14b0x25b: v25b14b = SUB v25b149(0x20), v25b13a
    0x14c0x25b: v25b14c(0x100) = CONST 
    0x14f0x25b: v25b14f = EXP v25b14c(0x100), v25b14b
    0x1500x25b: v25b150 = SUB v25b14f, v25b146(0x1)
    0x1510x25b: v25b151 = NOT v25b150
    0x1520x25b: v25b152 = AND v25b151, v25b145
    0x1540x25b: MSTORE v25b143, v25b152
    0x1550x25b: v25b155(0x20) = CONST 
    0x1570x25b: v25b157 = ADD v25b155(0x20), v25b143
    0x38340x25b: v25b3834(0x15a) = CONST 
    0x38540x25b: JUMP v25b3834(0x15a)

    Begin block 0x15a0x25b
    prev=[0x12d0x25b, 0x1410x25b], succ=[]
    =================================
    0x15a0x25b_0x1: v15a25b_1 = PHI v25b136, v25b157
    0x1600x25b: v25b160(0x40) = CONST 
    0x1620x25b: v25b162 = MLOAD v25b160(0x40)
    0x1650x25b: v25b165 = SUB v15a25b_1, v25b162
    0x1670x25b: RETURN v25b162, v25b165

}

function balanceOf(address)() public {
    Begin block 0x2e6
    prev=[], succ=[0x2ed, 0x2f1]
    =================================
    0x2e7: v2e7 = CALLVALUE 
    0x2e8: v2e8 = ISZERO v2e7
    0x2e9: v2e9(0x2f1) = CONST 
    0x2ec: JUMPI v2e9(0x2f1), v2e8

    Begin block 0x2ed
    prev=[0x2e6], succ=[]
    =================================
    0x2ed: v2ed(0x0) = CONST 
    0x2f0: REVERT v2ed(0x0), v2ed(0x0)

    Begin block 0x2f1
    prev=[0x2e6], succ=[0x3c49a]
    =================================
    0x2f2: v2f2(0x3c49a) = CONST 
    0x2f5: v2f5(0x1) = CONST 
    0x2f7: v2f7(0xa0) = CONST 
    0x2f9: v2f9(0x2) = CONST 
    0x2fb: v2fb(0x10000000000000000000000000000000000000000) = EXP v2f9(0x2), v2f7(0xa0)
    0x2fc: v2fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fb(0x10000000000000000000000000000000000000000), v2f5(0x1)
    0x2fd: v2fd(0x4) = CONST 
    0x2ff: v2ff = CALLDATALOAD v2fd(0x4)
    0x300: v300 = AND v2ff, v2fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x301: v301(0x6ac) = CONST 
    0x304: v304_0 = CALLPRIVATE v301(0x6ac), v300, v2f2(0x3c49a)

    Begin block 0x3c49a
    prev=[0x2f1], succ=[]
    =================================
    0x3c49b: v3c49b(0x40) = CONST 
    0x3c49d: v3c49d = MLOAD v3c49b(0x40)
    0x3c4a0: MSTORE v3c49d, v304_0
    0x3c4a1: v3c4a1(0x20) = CONST 
    0x3c4a3: v3c4a3 = ADD v3c4a1(0x20), v3c49d
    0x3c4a4: v3c4a4(0x40) = CONST 
    0x3c4a6: v3c4a6 = MLOAD v3c4a4(0x40)
    0x3c4a9: v3c4a9 = SUB v3c4a3, v3c4a6
    0x3c4ab: RETURN v3c4a6, v3c4a9

}

function issue(address,uint256)() public {
    Begin block 0x317
    prev=[], succ=[0x31e, 0x322]
    =================================
    0x318: v318 = CALLVALUE 
    0x319: v319 = ISZERO v318
    0x31a: v31a(0x322) = CONST 
    0x31d: JUMPI v31a(0x322), v319

    Begin block 0x31e
    prev=[0x317], succ=[]
    =================================
    0x31e: v31e(0x0) = CONST 
    0x321: REVERT v31e(0x0), v31e(0x0)

    Begin block 0x322
    prev=[0x317], succ=[0x3c4cb]
    =================================
    0x323: v323(0x3c4cb) = CONST 
    0x326: v326(0x1) = CONST 
    0x328: v328(0xa0) = CONST 
    0x32a: v32a(0x2) = CONST 
    0x32c: v32c(0x10000000000000000000000000000000000000000) = EXP v32a(0x2), v328(0xa0)
    0x32d: v32d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v32c(0x10000000000000000000000000000000000000000), v326(0x1)
    0x32e: v32e(0x4) = CONST 
    0x330: v330 = CALLDATALOAD v32e(0x4)
    0x331: v331 = AND v330, v32d(0xffffffffffffffffffffffffffffffffffffffff)
    0x332: v332(0x24) = CONST 
    0x334: v334 = CALLDATALOAD v332(0x24)
    0x335: v335(0x6cb) = CONST 
    0x338: v338_0 = CALLPRIVATE v335(0x6cb), v334, v331, v323(0x3c4cb)

    Begin block 0x3c4cb
    prev=[0x322], succ=[]
    =================================
    0x3c4cc: v3c4cc(0x40) = CONST 
    0x3c4ce: v3c4ce = MLOAD v3c4cc(0x40)
    0x3c4d0: v3c4d0 = ISZERO v338_0
    0x3c4d1: v3c4d1 = ISZERO v3c4d0
    0x3c4d3: MSTORE v3c4ce, v3c4d1
    0x3c4d4: v3c4d4(0x20) = CONST 
    0x3c4d6: v3c4d6 = ADD v3c4d4(0x20), v3c4ce
    0x3c4d7: v3c4d7(0x40) = CONST 
    0x3c4d9: v3c4d9 = MLOAD v3c4d7(0x40)
    0x3c4dc: v3c4dc = SUB v3c4d6, v3c4d9
    0x3c4de: RETURN v3c4d9, v3c4dc

}

function getOwner()() public {
    Begin block 0x34d
    prev=[], succ=[0x354, 0x358]
    =================================
    0x34e: v34e = CALLVALUE 
    0x34f: v34f = ISZERO v34e
    0x350: v350(0x358) = CONST 
    0x353: JUMPI v350(0x358), v34f

    Begin block 0x354
    prev=[0x34d], succ=[]
    =================================
    0x354: v354(0x0) = CONST 
    0x357: REVERT v354(0x0), v354(0x0)

    Begin block 0x358
    prev=[0x34d], succ=[0x360]
    =================================
    0x359: v359(0x360) = CONST 
    0x35c: v35c(0x7ad) = CONST 
    0x35f: v35f_0 = CALLPRIVATE v35c(0x7ad), v359(0x360)

    Begin block 0x360
    prev=[0x358], succ=[]
    =================================
    0x361: v361(0x40) = CONST 
    0x363: v363 = MLOAD v361(0x40)
    0x364: v364(0x1) = CONST 
    0x366: v366(0xa0) = CONST 
    0x368: v368(0x2) = CONST 
    0x36a: v36a(0x10000000000000000000000000000000000000000) = EXP v368(0x2), v366(0xa0)
    0x36b: v36b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36a(0x10000000000000000000000000000000000000000), v364(0x1)
    0x36e: v36e = AND v35f_0, v36b(0xffffffffffffffffffffffffffffffffffffffff)
    0x370: MSTORE v363, v36e
    0x371: v371(0x20) = CONST 
    0x373: v373 = ADD v371(0x20), v363
    0x374: v374(0x40) = CONST 
    0x376: v376 = MLOAD v374(0x40)
    0x379: v379 = SUB v373, v376
    0x37b: RETURN v376, v379

}

function symbol()() public {
    Begin block 0x37c
    prev=[], succ=[0x383, 0x387]
    =================================
    0x37d: v37d = CALLVALUE 
    0x37e: v37e = ISZERO v37d
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x37c], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x37c], succ=[0x3c4fe]
    =================================
    0x388: v388(0x3c4fe) = CONST 
    0x38b: v38b(0x7bd) = CONST 
    0x38e: v38e_0, v38e_1 = CALLPRIVATE v38b(0x7bd), v388(0x3c4fe)

    Begin block 0x3c4fe
    prev=[0x387], succ=[0x1140x37c]
    =================================
    0x3c4ff: v3c4ff(0x40) = CONST 
    0x3c501: v3c501 = MLOAD v3c4ff(0x40)
    0x3c502: v3c502(0x20) = CONST 
    0x3c506: MSTORE v3c501, v3c502(0x20)
    0x3c50a: v3c50a = ADD v3c501, v3c502(0x20)
    0x3c50e: v3c50e = MLOAD v38e_0
    0x3c510: MSTORE v3c50a, v3c50e
    0x3c511: v3c511(0x20) = CONST 
    0x3c513: v3c513 = ADD v3c511(0x20), v3c50a
    0x3c517: v3c517 = MLOAD v38e_0
    0x3c519: v3c519(0x20) = CONST 
    0x3c51b: v3c51b = ADD v3c519(0x20), v38e_0
    0x3c520: v3c520(0x0) = CONST 
    0x3e842: v3e842(0x114) = CONST 
    0x3e862: JUMP v3e842(0x114)

    Begin block 0x1140x37c
    prev=[0x1250x37c, 0x3c4fe], succ=[0x12d0x37c, 0x11d0x37c]
    =================================
    0x1140x37c_0x0: v11437c_0 = PHI v3c520(0x0), v37c128
    0x1170x37c: v37c117 = LT v11437c_0, v3c517
    0x1180x37c: v37c118 = ISZERO v37c117
    0x1190x37c: v37c119(0x12d) = CONST 
    0x11c0x37c: JUMPI v37c119(0x12d), v37c118

    Begin block 0x12d0x37c
    prev=[0x1140x37c], succ=[0x1410x37c, 0x15a0x37c]
    =================================
    0x1360x37c: v37c136 = ADD v3c517, v3c513
    0x1380x37c: v37c138(0x1f) = CONST 
    0x13a0x37c: v37c13a = AND v37c138(0x1f), v3c517
    0x13c0x37c: v37c13c = ISZERO v37c13a
    0x13d0x37c: v37c13d(0x15a) = CONST 
    0x1400x37c: JUMPI v37c13d(0x15a), v37c13c

    Begin block 0x1410x37c
    prev=[0x12d0x37c], succ=[0x15a0x37c]
    =================================
    0x1430x37c: v37c143 = SUB v37c136, v37c13a
    0x1450x37c: v37c145 = MLOAD v37c143
    0x1460x37c: v37c146(0x1) = CONST 
    0x1490x37c: v37c149(0x20) = CONST 
    0x14b0x37c: v37c14b = SUB v37c149(0x20), v37c13a
    0x14c0x37c: v37c14c(0x100) = CONST 
    0x14f0x37c: v37c14f = EXP v37c14c(0x100), v37c14b
    0x1500x37c: v37c150 = SUB v37c14f, v37c146(0x1)
    0x1510x37c: v37c151 = NOT v37c150
    0x1520x37c: v37c152 = AND v37c151, v37c145
    0x1540x37c: MSTORE v37c143, v37c152
    0x1550x37c: v37c155(0x20) = CONST 
    0x1570x37c: v37c157 = ADD v37c155(0x20), v37c143
    0x38340x37c: v37c3834(0x15a) = CONST 
    0x38540x37c: JUMP v37c3834(0x15a)

    Begin block 0x15a0x37c
    prev=[0x12d0x37c, 0x1410x37c], succ=[]
    =================================
    0x15a0x37c_0x1: v15a37c_1 = PHI v37c157, v37c136
    0x1600x37c: v37c160(0x40) = CONST 
    0x1620x37c: v37c162 = MLOAD v37c160(0x40)
    0x1650x37c: v37c165 = SUB v15a37c_1, v37c162
    0x1670x37c: RETURN v37c162, v37c165

    Begin block 0x11d0x37c
    prev=[0x1140x37c], succ=[0x1250x37c]
    =================================
    0x11d0x37c_0x0: v11d37c_0 = PHI v3c520(0x0), v37c128
    0x11f0x37c: v37c11f = ADD v3c51b, v11d37c_0
    0x1200x37c: v37c120 = MLOAD v37c11f
    0x1230x37c: v37c123 = ADD v3c513, v11d37c_0
    0x1240x37c: MSTORE v37c123, v37c120
    0x2e340x37c: v37c2e34(0x125) = CONST 
    0x2e540x37c: JUMP v37c2e34(0x125)

    Begin block 0x1250x37c
    prev=[0x11d0x37c], succ=[0x1140x37c]
    =================================
    0x1250x37c_0x0: v12537c_0 = PHI v3c520(0x0), v37c128
    0x1260x37c: v37c126(0x20) = CONST 
    0x1280x37c: v37c128 = ADD v37c126(0x20), v12537c_0
    0x1290x37c: v37c129(0x114) = CONST 
    0x12c0x37c: JUMP v37c129(0x114)

}

function retreiveTokens(address)() public {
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
    prev=[0x407], succ=[0x3e882]
    =================================
    0x413: v413(0x3e882) = CONST 
    0x416: v416(0x1) = CONST 
    0x418: v418(0xa0) = CONST 
    0x41a: v41a(0x2) = CONST 
    0x41c: v41c(0x10000000000000000000000000000000000000000) = EXP v41a(0x2), v418(0xa0)
    0x41d: v41d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v41c(0x10000000000000000000000000000000000000000), v416(0x1)
    0x41e: v41e(0x4) = CONST 
    0x420: v420 = CALLDATALOAD v41e(0x4)
    0x421: v421 = AND v420, v41d(0xffffffffffffffffffffffffffffffffffffffff)
    0x422: v422(0x85b) = CONST 
    0x425: CALLPRIVATE v422(0x85b), v421, v413(0x3e882)

    Begin block 0x3e882
    prev=[0x412], succ=[]
    =================================
    0x3e883: STOP 

}

function isLocked()() public {
    Begin block 0x428
    prev=[], succ=[0x42f, 0x433]
    =================================
    0x429: v429 = CALLVALUE 
    0x42a: v42a = ISZERO v429
    0x42b: v42b(0x433) = CONST 
    0x42e: JUMPI v42b(0x433), v42a

    Begin block 0x42f
    prev=[0x428], succ=[]
    =================================
    0x42f: v42f(0x0) = CONST 
    0x432: REVERT v42f(0x0), v42f(0x0)

    Begin block 0x433
    prev=[0x428], succ=[0x3e8a3]
    =================================
    0x434: v434(0x3e8a3) = CONST 
    0x437: v437(0x980) = CONST 
    0x43a: v43a_0 = CALLPRIVATE v437(0x980), v434(0x3e8a3)

    Begin block 0x3e8a3
    prev=[0x433], succ=[]
    =================================
    0x3e8a4: v3e8a4(0x40) = CONST 
    0x3e8a6: v3e8a6 = MLOAD v3e8a4(0x40)
    0x3e8a8: v3e8a8 = ISZERO v43a_0
    0x3e8a9: v3e8a9 = ISZERO v3e8a8
    0x3e8ab: MSTORE v3e8a6, v3e8a9
    0x3e8ac: v3e8ac(0x20) = CONST 
    0x3e8ae: v3e8ae = ADD v3e8ac(0x20), v3e8a6
    0x3e8af: v3e8af(0x40) = CONST 
    0x3e8b1: v3e8b1 = MLOAD v3e8af(0x40)
    0x3e8b4: v3e8b4 = SUB v3e8ae, v3e8b1
    0x3e8b6: RETURN v3e8b1, v3e8b4

}

function unlock()() public {
    Begin block 0x44f
    prev=[], succ=[0x456, 0x45a]
    =================================
    0x450: v450 = CALLVALUE 
    0x451: v451 = ISZERO v450
    0x452: v452(0x45a) = CONST 
    0x455: JUMPI v452(0x45a), v451

    Begin block 0x456
    prev=[0x44f], succ=[]
    =================================
    0x456: v456(0x0) = CONST 
    0x459: REVERT v456(0x0), v456(0x0)

    Begin block 0x45a
    prev=[0x44f], succ=[0x3e8d6]
    =================================
    0x45b: v45b(0x3e8d6) = CONST 
    0x45e: v45e(0x991) = CONST 
    0x461: v461_0 = CALLPRIVATE v45e(0x991), v45b(0x3e8d6)

    Begin block 0x3e8d6
    prev=[0x45a], succ=[]
    =================================
    0x3e8d7: v3e8d7(0x40) = CONST 
    0x3e8d9: v3e8d9 = MLOAD v3e8d7(0x40)
    0x3e8db: v3e8db = ISZERO v461_0
    0x3e8dc: v3e8dc = ISZERO v3e8db
    0x3e8de: MSTORE v3e8d9, v3e8dc
    0x3e8df: v3e8df(0x20) = CONST 
    0x3e8e1: v3e8e1 = ADD v3e8df(0x20), v3e8d9
    0x3e8e2: v3e8e2(0x40) = CONST 
    0x3e8e4: v3e8e4 = MLOAD v3e8e2(0x40)
    0x3e8e7: v3e8e7 = SUB v3e8e1, v3e8e4
    0x3e8e9: RETURN v3e8e4, v3e8e7

}

function transfer(address,uint256)() public {
    Begin block 0x476
    prev=[], succ=[0x47d, 0x481]
    =================================
    0x477: v477 = CALLVALUE 
    0x478: v478 = ISZERO v477
    0x479: v479(0x481) = CONST 
    0x47c: JUMPI v479(0x481), v478

    Begin block 0x47d
    prev=[0x476], succ=[]
    =================================
    0x47d: v47d(0x0) = CONST 
    0x480: REVERT v47d(0x0), v47d(0x0)

    Begin block 0x481
    prev=[0x476], succ=[0x3e909]
    =================================
    0x482: v482(0x3e909) = CONST 
    0x485: v485(0x1) = CONST 
    0x487: v487(0xa0) = CONST 
    0x489: v489(0x2) = CONST 
    0x48b: v48b(0x10000000000000000000000000000000000000000) = EXP v489(0x2), v487(0xa0)
    0x48c: v48c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48b(0x10000000000000000000000000000000000000000), v485(0x1)
    0x48d: v48d(0x4) = CONST 
    0x48f: v48f = CALLDATALOAD v48d(0x4)
    0x490: v490 = AND v48f, v48c(0xffffffffffffffffffffffffffffffffffffffff)
    0x491: v491(0x24) = CONST 
    0x493: v493 = CALLDATALOAD v491(0x24)
    0x494: v494(0x9e0) = CONST 
    0x497: v497_0 = CALLPRIVATE v494(0x9e0), v493, v490, v482(0x3e909)

    Begin block 0x3e909
    prev=[0x481], succ=[]
    =================================
    0x3e90a: v3e90a(0x40) = CONST 
    0x3e90c: v3e90c = MLOAD v3e90a(0x40)
    0x3e90e: v3e90e = ISZERO v497_0
    0x3e90f: v3e90f = ISZERO v3e90e
    0x3e911: MSTORE v3e90c, v3e90f
    0x3e912: v3e912(0x20) = CONST 
    0x3e914: v3e914 = ADD v3e912(0x20), v3e90c
    0x3e915: v3e915(0x40) = CONST 
    0x3e917: v3e917 = MLOAD v3e915(0x40)
    0x3e91a: v3e91a = SUB v3e914, v3e917
    0x3e91c: RETURN v3e917, v3e91a

}

function allowance(address,address)() public {
    Begin block 0x4ac
    prev=[], succ=[0x4b3, 0x4b7]
    =================================
    0x4ad: v4ad = CALLVALUE 
    0x4ae: v4ae = ISZERO v4ad
    0x4af: v4af(0x4b7) = CONST 
    0x4b2: JUMPI v4af(0x4b7), v4ae

    Begin block 0x4b3
    prev=[0x4ac], succ=[]
    =================================
    0x4b3: v4b3(0x0) = CONST 
    0x4b6: REVERT v4b3(0x0), v4b3(0x0)

    Begin block 0x4b7
    prev=[0x4ac], succ=[0x3e93c]
    =================================
    0x4b8: v4b8(0x3e93c) = CONST 
    0x4bb: v4bb(0x1) = CONST 
    0x4bd: v4bd(0xa0) = CONST 
    0x4bf: v4bf(0x2) = CONST 
    0x4c1: v4c1(0x10000000000000000000000000000000000000000) = EXP v4bf(0x2), v4bd(0xa0)
    0x4c2: v4c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c1(0x10000000000000000000000000000000000000000), v4bb(0x1)
    0x4c3: v4c3(0x4) = CONST 
    0x4c5: v4c5 = CALLDATALOAD v4c3(0x4)
    0x4c7: v4c7 = AND v4c2(0xffffffffffffffffffffffffffffffffffffffff), v4c5
    0x4c9: v4c9(0x24) = CONST 
    0x4cb: v4cb = CALLDATALOAD v4c9(0x24)
    0x4cc: v4cc = AND v4cb, v4c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4cd: v4cd(0xa0e) = CONST 
    0x4d0: v4d0_0 = CALLPRIVATE v4cd(0xa0e), v4cc, v4c7, v4b8(0x3e93c)

    Begin block 0x3e93c
    prev=[0x4b7], succ=[]
    =================================
    0x3e93d: v3e93d(0x40) = CONST 
    0x3e93f: v3e93f = MLOAD v3e93d(0x40)
    0x3e942: MSTORE v3e93f, v4d0_0
    0x3e943: v3e943(0x20) = CONST 
    0x3e945: v3e945 = ADD v3e943(0x20), v3e93f
    0x3e946: v3e946(0x40) = CONST 
    0x3e948: v3e948 = MLOAD v3e946(0x40)
    0x3e94b: v3e94b = SUB v3e945, v3e948
    0x3e94d: RETURN v3e948, v3e94b

}

function transferOwnership(address)() public {
    Begin block 0x4e3
    prev=[], succ=[0x4ea, 0x4ee]
    =================================
    0x4e4: v4e4 = CALLVALUE 
    0x4e5: v4e5 = ISZERO v4e4
    0x4e6: v4e6(0x4ee) = CONST 
    0x4e9: JUMPI v4e6(0x4ee), v4e5

    Begin block 0x4ea
    prev=[0x4e3], succ=[]
    =================================
    0x4ea: v4ea(0x0) = CONST 
    0x4ed: REVERT v4ea(0x0), v4ea(0x0)

    Begin block 0x4ee
    prev=[0x4e3], succ=[0x3e96d]
    =================================
    0x4ef: v4ef(0x3e96d) = CONST 
    0x4f2: v4f2(0x1) = CONST 
    0x4f4: v4f4(0xa0) = CONST 
    0x4f6: v4f6(0x2) = CONST 
    0x4f8: v4f8(0x10000000000000000000000000000000000000000) = EXP v4f6(0x2), v4f4(0xa0)
    0x4f9: v4f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f8(0x10000000000000000000000000000000000000000), v4f2(0x1)
    0x4fa: v4fa(0x4) = CONST 
    0x4fc: v4fc = CALLDATALOAD v4fa(0x4)
    0x4fd: v4fd = AND v4fc, v4f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4fe: v4fe(0xa3b) = CONST 
    0x501: CALLPRIVATE v4fe(0xa3b), v4fd, v4ef(0x3e96d)

    Begin block 0x3e96d
    prev=[0x4ee], succ=[]
    =================================
    0x3e96e: STOP 

}

function 0x504(v504arg0) private {
    Begin block 0x504
    prev=[], succ=[0x554, 0x3e98e]
    =================================
    0x505: v505(0x1) = CONST 
    0x508: v508 = SLOAD v505(0x1)
    0x509: v509(0x1) = CONST 
    0x50c: v50c(0x1) = CONST 
    0x50e: v50e = AND v50c(0x1), v508
    0x50f: v50f = ISZERO v50e
    0x510: v510(0x100) = CONST 
    0x513: v513 = MUL v510(0x100), v50f
    0x514: v514 = SUB v513, v509(0x1)
    0x515: v515 = AND v514, v508
    0x516: v516(0x2) = CONST 
    0x519: v519 = DIV v515, v516(0x2)
    0x51b: v51b(0x1f) = CONST 
    0x51d: v51d = ADD v51b(0x1f), v519
    0x51e: v51e(0x20) = CONST 
    0x522: v522 = DIV v51d, v51e(0x20)
    0x523: v523 = MUL v522, v51e(0x20)
    0x524: v524(0x20) = CONST 
    0x526: v526 = ADD v524(0x20), v523
    0x527: v527(0x40) = CONST 
    0x529: v529 = MLOAD v527(0x40)
    0x52c: v52c = ADD v529, v526
    0x52d: v52d(0x40) = CONST 
    0x52f: MSTORE v52d(0x40), v52c
    0x536: MSTORE v529, v519
    0x537: v537(0x20) = CONST 
    0x539: v539 = ADD v537(0x20), v529
    0x53c: v53c = SLOAD v505(0x1)
    0x53d: v53d(0x1) = CONST 
    0x540: v540(0x1) = CONST 
    0x542: v542 = AND v540(0x1), v53c
    0x543: v543 = ISZERO v542
    0x544: v544(0x100) = CONST 
    0x547: v547 = MUL v544(0x100), v543
    0x548: v548 = SUB v547, v53d(0x1)
    0x549: v549 = AND v548, v53c
    0x54a: v54a(0x2) = CONST 
    0x54d: v54d = DIV v549, v54a(0x2)
    0x54f: v54f = ISZERO v54d
    0x550: v550(0x3e98e) = CONST 
    0x553: JUMPI v550(0x3e98e), v54f

    Begin block 0x554
    prev=[0x504], succ=[0x55c, 0x56f0x504]
    =================================
    0x555: v555(0x1f) = CONST 
    0x557: v557 = LT v555(0x1f), v54d
    0x558: v558(0x56f) = CONST 
    0x55b: JUMPI v558(0x56f), v557

    Begin block 0x55c
    prev=[0x554], succ=[0x3e9b5]
    =================================
    0x55c: v55c(0x100) = CONST 
    0x561: v561 = SLOAD v505(0x1)
    0x562: v562 = DIV v561, v55c(0x100)
    0x563: v563 = MUL v562, v55c(0x100)
    0x565: MSTORE v539, v563
    0x567: v567(0x20) = CONST 
    0x569: v569 = ADD v567(0x20), v539
    0x56b: v56b(0x3e9b5) = CONST 
    0x56e: JUMP v56b(0x3e9b5)

    Begin block 0x3e9b5
    prev=[0x55c], succ=[]
    =================================
    0x3e9bc: RETURNPRIVATE v504arg0, v529, v504arg0

    Begin block 0x56f0x504
    prev=[0x554], succ=[0x57d0x504]
    =================================
    0x5710x504: v504571 = ADD v539, v54d
    0x5740x504: v504574(0x0) = CONST 
    0x5760x504: MSTORE v504574(0x0), v505(0x1)
    0x5770x504: v504577(0x20) = CONST 
    0x5790x504: v504579(0x0) = CONST 
    0x57b0x504: v50457b = SHA3 v504579(0x0), v504577(0x20)
    0x7e340x504: v5047e34(0x57d) = CONST 
    0x7e540x504: JUMP v5047e34(0x57d)

    Begin block 0x57d0x504
    prev=[0x57d0x504, 0x56f0x504], succ=[0x5910x504, 0x57d0x504]
    =================================
    0x57d0x504_0x0: v57d504_0 = PHI v539, v504589
    0x57d0x504_0x1: v57d504_1 = PHI v50457b, v504585
    0x57f0x504: v50457f = SLOAD v57d504_1
    0x5810x504: MSTORE v57d504_0, v50457f
    0x5830x504: v504583(0x1) = CONST 
    0x5850x504: v504585 = ADD v504583(0x1), v57d504_1
    0x5870x504: v504587(0x20) = CONST 
    0x5890x504: v504589 = ADD v504587(0x20), v57d504_0
    0x58c0x504: v50458c = GT v504571, v504589
    0x58d0x504: v50458d(0x57d) = CONST 
    0x5900x504: JUMPI v50458d(0x57d), v50458c

    Begin block 0x5910x504
    prev=[0x57d0x504], succ=[0x504040x504]
    =================================
    0x5930x504: v504593 = SUB v504589, v504571
    0x5940x504: v504594(0x1f) = CONST 
    0x5960x504: v504596 = AND v504594(0x1f), v504593
    0x5980x504: v504598 = ADD v504571, v504596
    0x88340x504: v5048834(0x50404) = CONST 
    0x88540x504: JUMP v5048834(0x50404)

    Begin block 0x504040x504
    prev=[0x5910x504], succ=[]
    =================================
    0x5040b0x504: RETURNPRIVATE v504arg0, v529, v504arg0

    Begin block 0x3e98e
    prev=[0x504], succ=[]
    =================================
    0x3e995: RETURNPRIVATE v504arg0, v529, v504arg0

}

function 0x5a2(v5a2arg0, v5a2arg1, v5a2arg2) private {
    Begin block 0x5a2
    prev=[], succ=[0x3e9dc]
    =================================
    0x5a3: v5a3(0x0) = CONST 
    0x5a5: v5a5(0x3e9dc) = CONST 
    0x5aa: v5aa(0xa83) = CONST 
    0x5ad: v5ad_0 = CALLPRIVATE v5aa(0xa83), v5a2arg0, v5a2arg1, v5a5(0x3e9dc)

    Begin block 0x3e9dc
    prev=[0x5a2], succ=[0x50475]
    =================================
    0x47662: v47662(0x50475) = CONST 
    0x47682: JUMP v47662(0x50475)

    Begin block 0x50475
    prev=[0x3e9dc], succ=[]
    =================================
    0x5047a: RETURNPRIVATE v5a2arg2, v5ad_0

}

function 0x5b7(v5b7arg0) private {
    Begin block 0x5b7
    prev=[], succ=[0x5bb]
    =================================
    0x5b8: v5b8(0x4) = CONST 
    0x5ba: v5ba = SLOAD v5b8(0x4)
    0x9c34: v9c34(0x5bb) = CONST 
    0x9c54: JUMP v9c34(0x5bb)

    Begin block 0x5bb
    prev=[0x5b7], succ=[]
    =================================
    0x5bd: RETURNPRIVATE v5b7arg0, v5ba

}

function 0x5be(v5bearg0, v5bearg1, v5bearg2, v5bearg3) private {
    Begin block 0x5be
    prev=[], succ=[0x5d4, 0x5d8]
    =================================
    0x5bf: v5bf(0x7) = CONST 
    0x5c1: v5c1 = SLOAD v5bf(0x7)
    0x5c2: v5c2(0x0) = CONST 
    0x5c5: v5c5(0xa0) = CONST 
    0x5c7: v5c7(0x2) = CONST 
    0x5c9: v5c9(0x10000000000000000000000000000000000000000) = EXP v5c7(0x2), v5c5(0xa0)
    0x5cb: v5cb = DIV v5c1, v5c9(0x10000000000000000000000000000000000000000)
    0x5cc: v5cc(0xff) = CONST 
    0x5ce: v5ce = AND v5cc(0xff), v5cb
    0x5cf: v5cf = ISZERO v5ce
    0x5d0: v5d0(0x5d8) = CONST 
    0x5d3: JUMPI v5d0(0x5d8), v5cf

    Begin block 0x5d4
    prev=[0x5be], succ=[]
    =================================
    0x5d4: v5d4(0x0) = CONST 
    0x5d7: REVERT v5d4(0x0), v5d4(0x0)

    Begin block 0x5d8
    prev=[0x5be], succ=[0x5e3]
    =================================
    0x5d9: v5d9(0x5e3) = CONST 
    0x5df: v5df(0xafe) = CONST 
    0x5e2: v5e2_0 = CALLPRIVATE v5df(0xafe), v5bearg0, v5bearg1, v5bearg2, v5d9(0x5e3)

    Begin block 0x5e3
    prev=[0x5d8], succ=[0x5e6]
    =================================
    0xa634: va634(0x5e6) = CONST 
    0xa654: JUMP va634(0x5e6)

    Begin block 0x5e6
    prev=[0x5e3], succ=[0x5e7]
    =================================
    0xb034: vb034(0x5e7) = CONST 
    0xb054: JUMP vb034(0x5e7)

    Begin block 0x5e7
    prev=[0x5e6], succ=[]
    =================================
    0x5ed: RETURNPRIVATE v5bearg3, v5e2_0

}

function 0x5ee(v5eearg0, v5eearg1) private {
    Begin block 0x5ee
    prev=[], succ=[0x600]
    =================================
    0x5ef: v5ef(0x7) = CONST 
    0x5f1: v5f1 = SLOAD v5ef(0x7)
    0x5f2: v5f2(0x1) = CONST 
    0x5f4: v5f4(0xa0) = CONST 
    0x5f6: v5f6(0x2) = CONST 
    0x5f8: v5f8(0x10000000000000000000000000000000000000000) = EXP v5f6(0x2), v5f4(0xa0)
    0x5f9: v5f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f8(0x10000000000000000000000000000000000000000), v5f2(0x1)
    0x5fc: v5fc = AND v5f9(0xffffffffffffffffffffffffffffffffffffffff), v5eearg0
    0x5fe: v5fe = AND v5f1, v5f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ff: v5ff = EQ v5fe, v5fc
    0xba34: vba34(0x600) = CONST 
    0xba54: JUMP vba34(0x600)

    Begin block 0x600
    prev=[0x5ee], succ=[]
    =================================
    0x604: RETURNPRIVATE v5eearg1, v5ff

}

function 0x60e(v60earg0) private {
    Begin block 0x60e
    prev=[], succ=[0x65e, 0x476a2]
    =================================
    0x60f: v60f(0x0) = CONST 
    0x612: v612 = SLOAD v60f(0x0)
    0x613: v613(0x1) = CONST 
    0x616: v616(0x1) = CONST 
    0x618: v618 = AND v616(0x1), v612
    0x619: v619 = ISZERO v618
    0x61a: v61a(0x100) = CONST 
    0x61d: v61d = MUL v61a(0x100), v619
    0x61e: v61e = SUB v61d, v613(0x1)
    0x61f: v61f = AND v61e, v612
    0x620: v620(0x2) = CONST 
    0x623: v623 = DIV v61f, v620(0x2)
    0x625: v625(0x1f) = CONST 
    0x627: v627 = ADD v625(0x1f), v623
    0x628: v628(0x20) = CONST 
    0x62c: v62c = DIV v627, v628(0x20)
    0x62d: v62d = MUL v62c, v628(0x20)
    0x62e: v62e(0x20) = CONST 
    0x630: v630 = ADD v62e(0x20), v62d
    0x631: v631(0x40) = CONST 
    0x633: v633 = MLOAD v631(0x40)
    0x636: v636 = ADD v633, v630
    0x637: v637(0x40) = CONST 
    0x639: MSTORE v637(0x40), v636
    0x640: MSTORE v633, v623
    0x641: v641(0x20) = CONST 
    0x643: v643 = ADD v641(0x20), v633
    0x646: v646 = SLOAD v60f(0x0)
    0x647: v647(0x1) = CONST 
    0x64a: v64a(0x1) = CONST 
    0x64c: v64c = AND v64a(0x1), v646
    0x64d: v64d = ISZERO v64c
    0x64e: v64e(0x100) = CONST 
    0x651: v651 = MUL v64e(0x100), v64d
    0x652: v652 = SUB v651, v647(0x1)
    0x653: v653 = AND v652, v646
    0x654: v654(0x2) = CONST 
    0x657: v657 = DIV v653, v654(0x2)
    0x659: v659 = ISZERO v657
    0x65a: v65a(0x476a2) = CONST 
    0x65d: JUMPI v65a(0x476a2), v659

    Begin block 0x65e
    prev=[0x60e], succ=[0x666, 0x56f0x60e]
    =================================
    0x65f: v65f(0x1f) = CONST 
    0x661: v661 = LT v65f(0x1f), v657
    0x662: v662(0x56f) = CONST 
    0x665: JUMPI v662(0x56f), v661

    Begin block 0x666
    prev=[0x65e], succ=[0x476c9]
    =================================
    0x666: v666(0x100) = CONST 
    0x66b: v66b = SLOAD v60f(0x0)
    0x66c: v66c = DIV v66b, v666(0x100)
    0x66d: v66d = MUL v66c, v666(0x100)
    0x66f: MSTORE v643, v66d
    0x671: v671(0x20) = CONST 
    0x673: v673 = ADD v671(0x20), v643
    0x675: v675(0x476c9) = CONST 
    0x678: JUMP v675(0x476c9)

    Begin block 0x476c9
    prev=[0x666], succ=[]
    =================================
    0x476d0: RETURNPRIVATE v60earg0, v633, v60earg0

    Begin block 0x56f0x60e
    prev=[0x65e], succ=[0x57d0x60e]
    =================================
    0x5710x60e: v60e571 = ADD v643, v657
    0x5740x60e: v60e574(0x0) = CONST 
    0x5760x60e: MSTORE v60e574(0x0), v60f(0x0)
    0x5770x60e: v60e577(0x20) = CONST 
    0x5790x60e: v60e579(0x0) = CONST 
    0x57b0x60e: v60e57b = SHA3 v60e579(0x0), v60e577(0x20)
    0x7e340x60e: v60e7e34(0x57d) = CONST 
    0x7e540x60e: JUMP v60e7e34(0x57d)

    Begin block 0x57d0x60e
    prev=[0x57d0x60e, 0x56f0x60e], succ=[0x57d0x60e, 0x5910x60e]
    =================================
    0x57d0x60e_0x0: v57d60e_0 = PHI v643, v60e589
    0x57d0x60e_0x1: v57d60e_1 = PHI v60e57b, v60e585
    0x57f0x60e: v60e57f = SLOAD v57d60e_1
    0x5810x60e: MSTORE v57d60e_0, v60e57f
    0x5830x60e: v60e583(0x1) = CONST 
    0x5850x60e: v60e585 = ADD v60e583(0x1), v57d60e_1
    0x5870x60e: v60e587(0x20) = CONST 
    0x5890x60e: v60e589 = ADD v60e587(0x20), v57d60e_0
    0x58c0x60e: v60e58c = GT v60e571, v60e589
    0x58d0x60e: v60e58d(0x57d) = CONST 
    0x5900x60e: JUMPI v60e58d(0x57d), v60e58c

    Begin block 0x5910x60e
    prev=[0x57d0x60e], succ=[0x504040x60e]
    =================================
    0x5930x60e: v60e593 = SUB v60e589, v60e571
    0x5940x60e: v60e594(0x1f) = CONST 
    0x5960x60e: v60e596 = AND v60e594(0x1f), v60e593
    0x5980x60e: v60e598 = ADD v60e571, v60e596
    0x88340x60e: v60e8834(0x50404) = CONST 
    0x88540x60e: JUMP v60e8834(0x50404)

    Begin block 0x504040x60e
    prev=[0x5910x60e], succ=[]
    =================================
    0x5040b0x60e: RETURNPRIVATE v60earg0, v633, v60earg0

    Begin block 0x476a2
    prev=[0x60e], succ=[]
    =================================
    0x476a9: RETURNPRIVATE v60earg0, v633, v60earg0

}

function 0x6ac(v6acarg0, v6acarg1) private {
    Begin block 0x6ac
    prev=[], succ=[0x6c6]
    =================================
    0x6ad: v6ad(0x1) = CONST 
    0x6af: v6af(0xa0) = CONST 
    0x6b1: v6b1(0x2) = CONST 
    0x6b3: v6b3(0x10000000000000000000000000000000000000000) = EXP v6b1(0x2), v6af(0xa0)
    0x6b4: v6b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b3(0x10000000000000000000000000000000000000000), v6ad(0x1)
    0x6b6: v6b6 = AND v6acarg0, v6b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b7: v6b7(0x0) = CONST 
    0x6bb: MSTORE v6b7(0x0), v6b6
    0x6bc: v6bc(0x5) = CONST 
    0x6be: v6be(0x20) = CONST 
    0x6c0: MSTORE v6be(0x20), v6bc(0x5)
    0x6c1: v6c1(0x40) = CONST 
    0x6c4: v6c4 = SHA3 v6b7(0x0), v6c1(0x40)
    0x6c5: v6c5 = SLOAD v6c4
    0xd834: vd834(0x6c6) = CONST 
    0xd854: JUMP vd834(0x6c6)

    Begin block 0x6c6
    prev=[0x6ac], succ=[]
    =================================
    0x6ca: RETURNPRIVATE v6acarg1, v6c5

}

function 0x6cb(v6cbarg0, v6cbarg1, v6cbarg2) private {
    Begin block 0x6cb
    prev=[], succ=[0x6e5, 0x6e9]
    =================================
    0x6cc: v6cc(0x7) = CONST 
    0x6ce: v6ce = SLOAD v6cc(0x7)
    0x6cf: v6cf(0x0) = CONST 
    0x6d2: v6d2 = CALLER 
    0x6d3: v6d3(0x1) = CONST 
    0x6d5: v6d5(0xa0) = CONST 
    0x6d7: v6d7(0x2) = CONST 
    0x6d9: v6d9(0x10000000000000000000000000000000000000000) = EXP v6d7(0x2), v6d5(0xa0)
    0x6da: v6da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d9(0x10000000000000000000000000000000000000000), v6d3(0x1)
    0x6dd: v6dd = AND v6da(0xffffffffffffffffffffffffffffffffffffffff), v6d2
    0x6df: v6df = AND v6ce, v6da(0xffffffffffffffffffffffffffffffffffffffff)
    0x6e0: v6e0 = EQ v6df, v6dd
    0x6e1: v6e1(0x6e9) = CONST 
    0x6e4: JUMPI v6e1(0x6e9), v6e0

    Begin block 0x6e5
    prev=[0x6cb], succ=[]
    =================================
    0x6e5: v6e5(0x0) = CONST 
    0x6e8: REVERT v6e5(0x0), v6e5(0x0)

    Begin block 0x6e9
    prev=[0x6cb], succ=[0x6f4, 0x6f5]
    =================================
    0x6ea: v6ea(0x2) = CONST 
    0x6ec: v6ec = CALLDATASIZE 
    0x6ed: v6ed(0x44) = CONST 
    0x6ef: v6ef = EQ v6ed(0x44), v6ec
    0x6f0: v6f0(0x6f5) = CONST 
    0x6f3: JUMPI v6f0(0x6f5), v6ef

    Begin block 0x6f4
    prev=[0x6e9], succ=[]
    =================================
    0x6f4: THROW 

    Begin block 0x6f5
    prev=[0x6e9], succ=[0x718, 0x71c]
    =================================
    0x6f6: v6f6(0x1) = CONST 
    0x6f8: v6f8(0xa0) = CONST 
    0x6fa: v6fa(0x2) = CONST 
    0x6fc: v6fc(0x10000000000000000000000000000000000000000) = EXP v6fa(0x2), v6f8(0xa0)
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fc(0x10000000000000000000000000000000000000000), v6f6(0x1)
    0x6ff: v6ff = AND v6cbarg1, v6fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x700: v700(0x0) = CONST 
    0x704: MSTORE v700(0x0), v6ff
    0x705: v705(0x5) = CONST 
    0x707: v707(0x20) = CONST 
    0x709: MSTORE v707(0x20), v705(0x5)
    0x70a: v70a(0x40) = CONST 
    0x70d: v70d = SHA3 v700(0x0), v70a(0x40)
    0x70e: v70e = SLOAD v70d
    0x711: v711 = ADD v70e, v6cbarg0
    0x712: v712 = LT v711, v70e
    0x713: v713 = ISZERO v712
    0x714: v714(0x71c) = CONST 
    0x717: JUMPI v714(0x71c), v713

    Begin block 0x718
    prev=[0x6f5], succ=[]
    =================================
    0x718: v718(0x0) = CONST 
    0x71b: REVERT v718(0x0), v718(0x0)

    Begin block 0x71c
    prev=[0x6f5], succ=[0x7a4]
    =================================
    0x71d: v71d(0x1) = CONST 
    0x71f: v71f(0xa0) = CONST 
    0x721: v721(0x2) = CONST 
    0x723: v723(0x10000000000000000000000000000000000000000) = EXP v721(0x2), v71f(0xa0)
    0x724: v724(0xffffffffffffffffffffffffffffffffffffffff) = SUB v723(0x10000000000000000000000000000000000000000), v71d(0x1)
    0x727: v727 = AND v6cbarg1, v724(0xffffffffffffffffffffffffffffffffffffffff)
    0x728: v728(0x0) = CONST 
    0x72c: MSTORE v728(0x0), v727
    0x72d: v72d(0x5) = CONST 
    0x72f: v72f(0x20) = CONST 
    0x731: MSTORE v72f(0x20), v72d(0x5)
    0x732: v732(0x40) = CONST 
    0x736: v736 = SHA3 v728(0x0), v732(0x40)
    0x738: v738 = SLOAD v736
    0x73a: v73a = ADD v6cbarg0, v738
    0x73c: SSTORE v736, v73a
    0x73d: v73d(0x4) = CONST 
    0x740: v740 = SLOAD v73d(0x4)
    0x742: v742 = ADD v6cbarg0, v740
    0x744: SSTORE v73d(0x4), v742
    0x745: v745 = ADDRESS 
    0x748: v748 = AND v724(0xffffffffffffffffffffffffffffffffffffffff), v745
    0x74a: v74a(0x0) = CONST 
    0x74d: v74d = MLOAD v74a(0x0)
    0x74e: v74e(0x20) = CONST 
    0x750: v750(0xcc8) = CONST 
    0x758: MSTORE v74a(0x0), v74d
    0x75c: v75c = MLOAD v732(0x40)
    0x75f: MSTORE v75c, v6cbarg0
    0x760: v760(0x20) = CONST 
    0x762: v762 = ADD v760(0x20), v75c
    0x763: v763(0x40) = CONST 
    0x765: v765 = MLOAD v763(0x40)
    0x768: v768 = SUB v762, v765
    0x76a: LOG3 v765, v768, vb6734(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v728(0x0), v748
    0x76c: v76c(0x1) = CONST 
    0x76e: v76e(0xa0) = CONST 
    0x770: v770(0x2) = CONST 
    0x772: v772(0x10000000000000000000000000000000000000000) = EXP v770(0x2), v76e(0xa0)
    0x773: v773(0xffffffffffffffffffffffffffffffffffffffff) = SUB v772(0x10000000000000000000000000000000000000000), v76c(0x1)
    0x774: v774 = AND v773(0xffffffffffffffffffffffffffffffffffffffff), v6cbarg1
    0x775: v775 = ADDRESS 
    0x776: v776(0x1) = CONST 
    0x778: v778(0xa0) = CONST 
    0x77a: v77a(0x2) = CONST 
    0x77c: v77c(0x10000000000000000000000000000000000000000) = EXP v77a(0x2), v778(0xa0)
    0x77d: v77d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77c(0x10000000000000000000000000000000000000000), v776(0x1)
    0x77e: v77e = AND v77d(0xffffffffffffffffffffffffffffffffffffffff), v775
    0x77f: v77f(0x0) = CONST 
    0x782: v782 = MLOAD v77f(0x0)
    0x783: v783(0x20) = CONST 
    0x785: v785(0xcc8) = CONST 
    0x78d: MSTORE v77f(0x0), v782
    0x78f: v78f(0x40) = CONST 
    0x791: v791 = MLOAD v78f(0x40)
    0x794: MSTORE v791, v6cbarg0
    0x795: v795(0x20) = CONST 
    0x797: v797 = ADD v795(0x20), v791
    0x798: v798(0x40) = CONST 
    0x79a: v79a = MLOAD v798(0x40)
    0x79d: v79d = SUB v797, v79a
    0x79f: LOG3 v79a, v79d, vb7b34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v77e, v774
    0x7a0: v7a0(0x1) = CONST 
    0xe234: ve234(0x7a4) = CONST 
    0xe254: JUMP ve234(0x7a4)
    0xb6734: vb6734(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb7b34: vb7b34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x7a4
    prev=[0x71c], succ=[0x7a5]
    =================================
    0xec34: vec34(0x7a5) = CONST 
    0xec54: JUMP vec34(0x7a5)

    Begin block 0x7a5
    prev=[0x7a4], succ=[0x7a7]
    =================================
    0xf634: vf634(0x7a7) = CONST 
    0xf654: JUMP vf634(0x7a7)

    Begin block 0x7a7
    prev=[0x7a5], succ=[]
    =================================
    0x7ac: RETURNPRIVATE v6cbarg2, v7a0(0x1)

}

function 0x7ad(v7adarg0) private {
    Begin block 0x7ad
    prev=[], succ=[0x7ba]
    =================================
    0x7ae: v7ae(0x7) = CONST 
    0x7b0: v7b0 = SLOAD v7ae(0x7)
    0x7b1: v7b1(0x1) = CONST 
    0x7b3: v7b3(0xa0) = CONST 
    0x7b5: v7b5(0x2) = CONST 
    0x7b7: v7b7(0x10000000000000000000000000000000000000000) = EXP v7b5(0x2), v7b3(0xa0)
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b7(0x10000000000000000000000000000000000000000), v7b1(0x1)
    0x7b9: v7b9 = AND v7b8(0xffffffffffffffffffffffffffffffffffffffff), v7b0
    0x10034: v10034(0x7ba) = CONST 
    0x10054: JUMP v10034(0x7ba)

    Begin block 0x7ba
    prev=[0x7ad], succ=[]
    =================================
    0x7bc: RETURNPRIVATE v7adarg0, v7b9

}

function 0x7bd(v7bdarg0) private {
    Begin block 0x7bd
    prev=[], succ=[0x80d, 0x476f0]
    =================================
    0x7be: v7be(0x2) = CONST 
    0x7c1: v7c1 = SLOAD v7be(0x2)
    0x7c2: v7c2(0x1) = CONST 
    0x7c5: v7c5(0x1) = CONST 
    0x7c7: v7c7 = AND v7c5(0x1), v7c1
    0x7c8: v7c8 = ISZERO v7c7
    0x7c9: v7c9(0x100) = CONST 
    0x7cc: v7cc = MUL v7c9(0x100), v7c8
    0x7cd: v7cd = SUB v7cc, v7c2(0x1)
    0x7ce: v7ce = AND v7cd, v7c1
    0x7cf: v7cf(0x2) = CONST 
    0x7d2: v7d2 = DIV v7ce, v7cf(0x2)
    0x7d4: v7d4(0x1f) = CONST 
    0x7d6: v7d6 = ADD v7d4(0x1f), v7d2
    0x7d7: v7d7(0x20) = CONST 
    0x7db: v7db = DIV v7d6, v7d7(0x20)
    0x7dc: v7dc = MUL v7db, v7d7(0x20)
    0x7dd: v7dd(0x20) = CONST 
    0x7df: v7df = ADD v7dd(0x20), v7dc
    0x7e0: v7e0(0x40) = CONST 
    0x7e2: v7e2 = MLOAD v7e0(0x40)
    0x7e5: v7e5 = ADD v7e2, v7df
    0x7e6: v7e6(0x40) = CONST 
    0x7e8: MSTORE v7e6(0x40), v7e5
    0x7ef: MSTORE v7e2, v7d2
    0x7f0: v7f0(0x20) = CONST 
    0x7f2: v7f2 = ADD v7f0(0x20), v7e2
    0x7f5: v7f5 = SLOAD v7be(0x2)
    0x7f6: v7f6(0x1) = CONST 
    0x7f9: v7f9(0x1) = CONST 
    0x7fb: v7fb = AND v7f9(0x1), v7f5
    0x7fc: v7fc = ISZERO v7fb
    0x7fd: v7fd(0x100) = CONST 
    0x800: v800 = MUL v7fd(0x100), v7fc
    0x801: v801 = SUB v800, v7f6(0x1)
    0x802: v802 = AND v801, v7f5
    0x803: v803(0x2) = CONST 
    0x806: v806 = DIV v802, v803(0x2)
    0x808: v808 = ISZERO v806
    0x809: v809(0x476f0) = CONST 
    0x80c: JUMPI v809(0x476f0), v808

    Begin block 0x80d
    prev=[0x7bd], succ=[0x815, 0x56f0x7bd]
    =================================
    0x80e: v80e(0x1f) = CONST 
    0x810: v810 = LT v80e(0x1f), v806
    0x811: v811(0x56f) = CONST 
    0x814: JUMPI v811(0x56f), v810

    Begin block 0x815
    prev=[0x80d], succ=[0x47717]
    =================================
    0x815: v815(0x100) = CONST 
    0x81a: v81a = SLOAD v7be(0x2)
    0x81b: v81b = DIV v81a, v815(0x100)
    0x81c: v81c = MUL v81b, v815(0x100)
    0x81e: MSTORE v7f2, v81c
    0x820: v820(0x20) = CONST 
    0x822: v822 = ADD v820(0x20), v7f2
    0x824: v824(0x47717) = CONST 
    0x827: JUMP v824(0x47717)

    Begin block 0x47717
    prev=[0x815], succ=[]
    =================================
    0x4771e: RETURNPRIVATE v7bdarg0, v7e2, v7bdarg0

    Begin block 0x56f0x7bd
    prev=[0x80d], succ=[0x57d0x7bd]
    =================================
    0x5710x7bd: v7bd571 = ADD v7f2, v806
    0x5740x7bd: v7bd574(0x0) = CONST 
    0x5760x7bd: MSTORE v7bd574(0x0), v7be(0x2)
    0x5770x7bd: v7bd577(0x20) = CONST 
    0x5790x7bd: v7bd579(0x0) = CONST 
    0x57b0x7bd: v7bd57b = SHA3 v7bd579(0x0), v7bd577(0x20)
    0x7e340x7bd: v7bd7e34(0x57d) = CONST 
    0x7e540x7bd: JUMP v7bd7e34(0x57d)

    Begin block 0x57d0x7bd
    prev=[0x57d0x7bd, 0x56f0x7bd], succ=[0x5910x7bd, 0x57d0x7bd]
    =================================
    0x57d0x7bd_0x0: v57d7bd_0 = PHI v7f2, v7bd589
    0x57d0x7bd_0x1: v57d7bd_1 = PHI v7bd57b, v7bd585
    0x57f0x7bd: v7bd57f = SLOAD v57d7bd_1
    0x5810x7bd: MSTORE v57d7bd_0, v7bd57f
    0x5830x7bd: v7bd583(0x1) = CONST 
    0x5850x7bd: v7bd585 = ADD v7bd583(0x1), v57d7bd_1
    0x5870x7bd: v7bd587(0x20) = CONST 
    0x5890x7bd: v7bd589 = ADD v7bd587(0x20), v57d7bd_0
    0x58c0x7bd: v7bd58c = GT v7bd571, v7bd589
    0x58d0x7bd: v7bd58d(0x57d) = CONST 
    0x5900x7bd: JUMPI v7bd58d(0x57d), v7bd58c

    Begin block 0x5910x7bd
    prev=[0x57d0x7bd], succ=[0x504040x7bd]
    =================================
    0x5930x7bd: v7bd593 = SUB v7bd589, v7bd571
    0x5940x7bd: v7bd594(0x1f) = CONST 
    0x5960x7bd: v7bd596 = AND v7bd594(0x1f), v7bd593
    0x5980x7bd: v7bd598 = ADD v7bd571, v7bd596
    0x88340x7bd: v7bd8834(0x50404) = CONST 
    0x88540x7bd: JUMP v7bd8834(0x50404)

    Begin block 0x504040x7bd
    prev=[0x5910x7bd], succ=[]
    =================================
    0x5040b0x7bd: RETURNPRIVATE v7bdarg0, v7e2, v7bdarg0

    Begin block 0x476f0
    prev=[0x7bd], succ=[]
    =================================
    0x476f7: RETURNPRIVATE v7bdarg0, v7e2, v7bdarg0

}

function 0x85b(v85barg0, v85barg1) private {
    Begin block 0x85b
    prev=[], succ=[0x877, 0x87b]
    =================================
    0x85c: v85c(0x7) = CONST 
    0x85e: v85e = SLOAD v85c(0x7)
    0x85f: v85f(0x0) = CONST 
    0x864: v864 = CALLER 
    0x865: v865(0x1) = CONST 
    0x867: v867(0xa0) = CONST 
    0x869: v869(0x2) = CONST 
    0x86b: v86b(0x10000000000000000000000000000000000000000) = EXP v869(0x2), v867(0xa0)
    0x86c: v86c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v86b(0x10000000000000000000000000000000000000000), v865(0x1)
    0x86f: v86f = AND v86c(0xffffffffffffffffffffffffffffffffffffffff), v864
    0x871: v871 = AND v85e, v86c(0xffffffffffffffffffffffffffffffffffffffff)
    0x872: v872 = EQ v871, v86f
    0x873: v873(0x87b) = CONST 
    0x876: JUMPI v873(0x87b), v872

    Begin block 0x877
    prev=[0x85b], succ=[]
    =================================
    0x877: v877(0x0) = CONST 
    0x87a: REVERT v877(0x0), v877(0x0)

    Begin block 0x87b
    prev=[0x85b], succ=[0x8d1, 0x8d5]
    =================================
    0x880: v880(0x1) = CONST 
    0x882: v882(0xa0) = CONST 
    0x884: v884(0x2) = CONST 
    0x886: v886(0x10000000000000000000000000000000000000000) = EXP v884(0x2), v882(0xa0)
    0x887: v887(0xffffffffffffffffffffffffffffffffffffffff) = SUB v886(0x10000000000000000000000000000000000000000), v880(0x1)
    0x888: v888 = AND v887(0xffffffffffffffffffffffffffffffffffffffff), v85barg0
    0x889: v889(0x70a08231) = CONST 
    0x88e: v88e = ADDRESS 
    0x88f: v88f(0x0) = CONST 
    0x891: v891(0x40) = CONST 
    0x893: v893 = MLOAD v891(0x40)
    0x894: v894(0x20) = CONST 
    0x896: v896 = ADD v894(0x20), v893
    0x897: MSTORE v896, v88f(0x0)
    0x898: v898(0x40) = CONST 
    0x89a: v89a = MLOAD v898(0x40)
    0x89b: v89b(0xe0) = CONST 
    0x89d: v89d(0x2) = CONST 
    0x89f: v89f(0x100000000000000000000000000000000000000000000000000000000) = EXP v89d(0x2), v89b(0xe0)
    0x8a0: v8a0(0xffffffff) = CONST 
    0x8a6: v8a6(0x70a08231) = AND v889(0x70a08231), v8a0(0xffffffff)
    0x8a7: v8a7(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v8a6(0x70a08231), v89f(0x100000000000000000000000000000000000000000000000000000000)
    0x8a9: MSTORE v89a, v8a7(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x8aa: v8aa(0x1) = CONST 
    0x8ac: v8ac(0xa0) = CONST 
    0x8ae: v8ae(0x2) = CONST 
    0x8b0: v8b0(0x10000000000000000000000000000000000000000) = EXP v8ae(0x2), v8ac(0xa0)
    0x8b1: v8b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b0(0x10000000000000000000000000000000000000000), v8aa(0x1)
    0x8b4: v8b4 = AND v88e, v8b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x8b5: v8b5(0x4) = CONST 
    0x8b8: v8b8 = ADD v89a, v8b5(0x4)
    0x8b9: MSTORE v8b8, v8b4
    0x8ba: v8ba(0x24) = CONST 
    0x8bc: v8bc = ADD v8ba(0x24), v89a
    0x8bd: v8bd(0x20) = CONST 
    0x8bf: v8bf(0x40) = CONST 
    0x8c1: v8c1 = MLOAD v8bf(0x40)
    0x8c4: v8c4 = SUB v8bc, v8c1
    0x8c6: v8c6(0x0) = CONST 
    0x8ca: v8ca = EXTCODESIZE v888
    0x8cb: v8cb = ISZERO v8ca
    0x8cc: v8cc = ISZERO v8cb
    0x8cd: v8cd(0x8d5) = CONST 
    0x8d0: JUMPI v8cd(0x8d5), v8cc

    Begin block 0x8d1
    prev=[0x87b], succ=[]
    =================================
    0x8d1: v8d1(0x0) = CONST 
    0x8d4: REVERT v8d1(0x0), v8d1(0x0)

    Begin block 0x8d5
    prev=[0x87b], succ=[0x8e2, 0x8e6]
    =================================
    0x8d6: v8d6(0x2c6) = CONST 
    0x8d9: v8d9 = GAS 
    0x8da: v8da = SUB v8d9, v8d6(0x2c6)
    0x8db: v8db = CALL v8da, v888, v8c6(0x0), v8c1, v8c4, v8c1, v8bd(0x20)
    0x8dc: v8dc = ISZERO v8db
    0x8dd: v8dd = ISZERO v8dc
    0x8de: v8de(0x8e6) = CONST 
    0x8e1: JUMPI v8de(0x8e6), v8dd

    Begin block 0x8e2
    prev=[0x8d5], succ=[]
    =================================
    0x8e2: v8e2(0x0) = CONST 
    0x8e5: REVERT v8e2(0x0), v8e2(0x0)

    Begin block 0x8e6
    prev=[0x8d5], succ=[0x8fb, 0x979]
    =================================
    0x8ea: v8ea(0x40) = CONST 
    0x8ec: v8ec = MLOAD v8ea(0x40)
    0x8ee: v8ee = MLOAD v8ec
    0x8f2: v8f2(0x0) = CONST 
    0x8f5: v8f5 = GT v8ee, v8f2(0x0)
    0x8f6: v8f6 = ISZERO v8f5
    0x8f7: v8f7(0x979) = CONST 
    0x8fa: JUMPI v8f7(0x979), v8f6

    Begin block 0x8fb
    prev=[0x8e6], succ=[0x959, 0x95d]
    =================================
    0x8fb: v8fb(0x7) = CONST 
    0x8fd: v8fd = SLOAD v8fb(0x7)
    0x8fe: v8fe(0x1) = CONST 
    0x900: v900(0xa0) = CONST 
    0x902: v902(0x2) = CONST 
    0x904: v904(0x10000000000000000000000000000000000000000) = EXP v902(0x2), v900(0xa0)
    0x905: v905(0xffffffffffffffffffffffffffffffffffffffff) = SUB v904(0x10000000000000000000000000000000000000000), v8fe(0x1)
    0x908: v908 = AND v85barg0, v905(0xffffffffffffffffffffffffffffffffffffffff)
    0x90a: v90a(0xa9059cbb) = CONST 
    0x910: v910 = AND v905(0xffffffffffffffffffffffffffffffffffffffff), v8fd
    0x912: v912(0x0) = CONST 
    0x914: v914(0x40) = CONST 
    0x916: v916 = MLOAD v914(0x40)
    0x917: v917(0x20) = CONST 
    0x919: v919 = ADD v917(0x20), v916
    0x91a: MSTORE v919, v912(0x0)
    0x91b: v91b(0x40) = CONST 
    0x91d: v91d = MLOAD v91b(0x40)
    0x91e: v91e(0xe0) = CONST 
    0x920: v920(0x2) = CONST 
    0x922: v922(0x100000000000000000000000000000000000000000000000000000000) = EXP v920(0x2), v91e(0xe0)
    0x923: v923(0xffffffff) = CONST 
    0x929: v929(0xa9059cbb) = AND v90a(0xa9059cbb), v923(0xffffffff)
    0x92a: v92a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v929(0xa9059cbb), v922(0x100000000000000000000000000000000000000000000000000000000)
    0x92c: MSTORE v91d, v92a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x92d: v92d(0x1) = CONST 
    0x92f: v92f(0xa0) = CONST 
    0x931: v931(0x2) = CONST 
    0x933: v933(0x10000000000000000000000000000000000000000) = EXP v931(0x2), v92f(0xa0)
    0x934: v934(0xffffffffffffffffffffffffffffffffffffffff) = SUB v933(0x10000000000000000000000000000000000000000), v92d(0x1)
    0x937: v937 = AND v910, v934(0xffffffffffffffffffffffffffffffffffffffff)
    0x938: v938(0x4) = CONST 
    0x93b: v93b = ADD v91d, v938(0x4)
    0x93c: MSTORE v93b, v937
    0x93d: v93d(0x24) = CONST 
    0x940: v940 = ADD v91d, v93d(0x24)
    0x941: MSTORE v940, v8ee
    0x942: v942(0x44) = CONST 
    0x944: v944 = ADD v942(0x44), v91d
    0x945: v945(0x20) = CONST 
    0x947: v947(0x40) = CONST 
    0x949: v949 = MLOAD v947(0x40)
    0x94c: v94c = SUB v944, v949
    0x94e: v94e(0x0) = CONST 
    0x952: v952 = EXTCODESIZE v908
    0x953: v953 = ISZERO v952
    0x954: v954 = ISZERO v953
    0x955: v955(0x95d) = CONST 
    0x958: JUMPI v955(0x95d), v954

    Begin block 0x959
    prev=[0x8fb], succ=[]
    =================================
    0x959: v959(0x0) = CONST 
    0x95c: REVERT v959(0x0), v959(0x0)

    Begin block 0x95d
    prev=[0x8fb], succ=[0x96a, 0x96e]
    =================================
    0x95e: v95e(0x2c6) = CONST 
    0x961: v961 = GAS 
    0x962: v962 = SUB v961, v95e(0x2c6)
    0x963: v963 = CALL v962, v908, v94e(0x0), v949, v94c, v949, v945(0x20)
    0x964: v964 = ISZERO v963
    0x965: v965 = ISZERO v964
    0x966: v966(0x96e) = CONST 
    0x969: JUMPI v966(0x96e), v965

    Begin block 0x96a
    prev=[0x95d], succ=[]
    =================================
    0x96a: v96a(0x0) = CONST 
    0x96d: REVERT v96a(0x0), v96a(0x0)

    Begin block 0x96e
    prev=[0x95d], succ=[0x979]
    =================================
    0x972: v972(0x40) = CONST 
    0x974: v974 = MLOAD v972(0x40)
    0x976: v976 = MLOAD v974
    0x11e34: v11e34(0x979) = CONST 
    0x11e54: JUMP v11e34(0x979)

    Begin block 0x979
    prev=[0x8e6, 0x96e], succ=[0x97a]
    =================================
    0x12834: v12834(0x97a) = CONST 
    0x12854: JUMP v12834(0x97a)

    Begin block 0x97a
    prev=[0x979], succ=[0x97b]
    =================================
    0x13234: v13234(0x97b) = CONST 
    0x13254: JUMP v13234(0x97b)

    Begin block 0x97b
    prev=[0x97a], succ=[]
    =================================
    0x97f: RETURNPRIVATE v85barg1

}

function 0x980(v980arg0) private {
    Begin block 0x980
    prev=[], succ=[0x98e]
    =================================
    0x981: v981(0x7) = CONST 
    0x983: v983 = SLOAD v981(0x7)
    0x984: v984(0xa0) = CONST 
    0x986: v986(0x2) = CONST 
    0x988: v988(0x10000000000000000000000000000000000000000) = EXP v986(0x2), v984(0xa0)
    0x98a: v98a = DIV v983, v988(0x10000000000000000000000000000000000000000)
    0x98b: v98b(0xff) = CONST 
    0x98d: v98d = AND v98b(0xff), v98a
    0x13c34: v13c34(0x98e) = CONST 
    0x13c54: JUMP v13c34(0x98e)

    Begin block 0x98e
    prev=[0x980], succ=[]
    =================================
    0x990: RETURNPRIVATE v980arg0, v98d

}

function 0x991(v991arg0) private {
    Begin block 0x991
    prev=[], succ=[0x9ab, 0x9af]
    =================================
    0x992: v992(0x7) = CONST 
    0x994: v994 = SLOAD v992(0x7)
    0x995: v995(0x0) = CONST 
    0x998: v998 = CALLER 
    0x999: v999(0x1) = CONST 
    0x99b: v99b(0xa0) = CONST 
    0x99d: v99d(0x2) = CONST 
    0x99f: v99f(0x10000000000000000000000000000000000000000) = EXP v99d(0x2), v99b(0xa0)
    0x9a0: v9a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v99f(0x10000000000000000000000000000000000000000), v999(0x1)
    0x9a3: v9a3 = AND v9a0(0xffffffffffffffffffffffffffffffffffffffff), v998
    0x9a5: v9a5 = AND v994, v9a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a6: v9a6 = EQ v9a5, v9a3
    0x9a7: v9a7(0x9af) = CONST 
    0x9aa: JUMPI v9a7(0x9af), v9a6

    Begin block 0x9ab
    prev=[0x991], succ=[]
    =================================
    0x9ab: v9ab(0x0) = CONST 
    0x9ae: REVERT v9ab(0x0), v9ab(0x0)

    Begin block 0x9af
    prev=[0x991], succ=[0x9dc]
    =================================
    0x9b1: v9b1(0x7) = CONST 
    0x9b4: v9b4 = SLOAD v9b1(0x7)
    0x9b5: v9b5(0xff0000000000000000000000000000000000000000) = CONST 
    0x9cb: v9cb(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v9b5(0xff0000000000000000000000000000000000000000)
    0x9cc: v9cc = AND v9cb(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v9b4
    0x9d0: SSTORE v9b1(0x7), v9cc
    0x9d1: v9d1(0xa0) = CONST 
    0x9d3: v9d3(0x2) = CONST 
    0x9d5: v9d5(0x10000000000000000000000000000000000000000) = EXP v9d3(0x2), v9d1(0xa0)
    0x9d7: v9d7 = DIV v9cc, v9d5(0x10000000000000000000000000000000000000000)
    0x9d8: v9d8(0xff) = CONST 
    0x9da: v9da = AND v9d8(0xff), v9d7
    0x9db: v9db = ISZERO v9da
    0x14634: v14634(0x9dc) = CONST 
    0x14654: JUMP v14634(0x9dc)

    Begin block 0x9dc
    prev=[0x9af], succ=[0x9dd]
    =================================
    0x15034: v15034(0x9dd) = CONST 
    0x15054: JUMP v15034(0x9dd)

    Begin block 0x9dd
    prev=[0x9dc], succ=[]
    =================================
    0x9df: RETURNPRIVATE v991arg0, v9db

}

function 0x9e0(v9e0arg0, v9e0arg1, v9e0arg2) private {
    Begin block 0x9e0
    prev=[], succ=[0x9f6, 0x9fa]
    =================================
    0x9e1: v9e1(0x7) = CONST 
    0x9e3: v9e3 = SLOAD v9e1(0x7)
    0x9e4: v9e4(0x0) = CONST 
    0x9e7: v9e7(0xa0) = CONST 
    0x9e9: v9e9(0x2) = CONST 
    0x9eb: v9eb(0x10000000000000000000000000000000000000000) = EXP v9e9(0x2), v9e7(0xa0)
    0x9ed: v9ed = DIV v9e3, v9eb(0x10000000000000000000000000000000000000000)
    0x9ee: v9ee(0xff) = CONST 
    0x9f0: v9f0 = AND v9ee(0xff), v9ed
    0x9f1: v9f1 = ISZERO v9f0
    0x9f2: v9f2(0x9fa) = CONST 
    0x9f5: JUMPI v9f2(0x9fa), v9f1

    Begin block 0x9f6
    prev=[0x9e0], succ=[]
    =================================
    0x9f6: v9f6(0x0) = CONST 
    0x9f9: REVERT v9f6(0x0), v9f6(0x0)

    Begin block 0x9fa
    prev=[0x9e0], succ=[0x4773e]
    =================================
    0x9fb: v9fb(0x4773e) = CONST 
    0xa00: va00(0xc0c) = CONST 
    0xa03: va03_0 = CALLPRIVATE va00(0xc0c), v9e0arg0, v9e0arg1, v9fb(0x4773e)

    Begin block 0x4773e
    prev=[0x9fa], succ=[0x50450]
    =================================
    0x503c4: v503c4(0x50450) = CONST 
    0x503e4: JUMP v503c4(0x50450)

    Begin block 0x50450
    prev=[0x4773e], succ=[]
    =================================
    0x50455: RETURNPRIVATE v9e0arg2, va03_0

}

function 0xa0e(va0earg0, va0earg1, va0earg2) private {
    Begin block 0xa0e
    prev=[], succ=[0xa35]
    =================================
    0xa0f: va0f(0x1) = CONST 
    0xa11: va11(0xa0) = CONST 
    0xa13: va13(0x2) = CONST 
    0xa15: va15(0x10000000000000000000000000000000000000000) = EXP va13(0x2), va11(0xa0)
    0xa16: va16(0xffffffffffffffffffffffffffffffffffffffff) = SUB va15(0x10000000000000000000000000000000000000000), va0f(0x1)
    0xa19: va19 = AND va0earg1, va16(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1a: va1a(0x0) = CONST 
    0xa1e: MSTORE va1a(0x0), va19
    0xa1f: va1f(0x6) = CONST 
    0xa21: va21(0x20) = CONST 
    0xa25: MSTORE va21(0x20), va1f(0x6)
    0xa26: va26(0x40) = CONST 
    0xa2a: va2a = SHA3 va1a(0x0), va26(0x40)
    0xa2d: va2d = AND va0earg0, va16(0xffffffffffffffffffffffffffffffffffffffff)
    0xa2f: MSTORE va1a(0x0), va2d
    0xa32: MSTORE va21(0x20), va2a
    0xa33: va33 = SHA3 va1a(0x0), va26(0x40)
    0xa34: va34 = SLOAD va33
    0x16e34: v16e34(0xa35) = CONST 
    0x16e54: JUMP v16e34(0xa35)

    Begin block 0xa35
    prev=[0xa0e], succ=[]
    =================================
    0xa3a: RETURNPRIVATE va0earg2, va34

}

function 0xa3b(va3barg0, va3barg1) private {
    Begin block 0xa3b
    prev=[], succ=[0xa52, 0xa56]
    =================================
    0xa3c: va3c(0x7) = CONST 
    0xa3e: va3e = SLOAD va3c(0x7)
    0xa3f: va3f = CALLER 
    0xa40: va40(0x1) = CONST 
    0xa42: va42(0xa0) = CONST 
    0xa44: va44(0x2) = CONST 
    0xa46: va46(0x10000000000000000000000000000000000000000) = EXP va44(0x2), va42(0xa0)
    0xa47: va47(0xffffffffffffffffffffffffffffffffffffffff) = SUB va46(0x10000000000000000000000000000000000000000), va40(0x1)
    0xa4a: va4a = AND va47(0xffffffffffffffffffffffffffffffffffffffff), va3f
    0xa4c: va4c = AND va3e, va47(0xffffffffffffffffffffffffffffffffffffffff)
    0xa4d: va4d = EQ va4c, va4a
    0xa4e: va4e(0xa56) = CONST 
    0xa51: JUMPI va4e(0xa56), va4d

    Begin block 0xa52
    prev=[0xa3b], succ=[]
    =================================
    0xa52: va52(0x0) = CONST 
    0xa55: REVERT va52(0x0), va52(0x0)

    Begin block 0xa56
    prev=[0xa3b], succ=[0xa7f]
    =================================
    0xa57: va57(0x7) = CONST 
    0xa5a: va5a = SLOAD va57(0x7)
    0xa5b: va5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa70: va70(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va5b(0xffffffffffffffffffffffffffffffffffffffff)
    0xa71: va71 = AND va70(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va5a
    0xa72: va72(0x1) = CONST 
    0xa74: va74(0xa0) = CONST 
    0xa76: va76(0x2) = CONST 
    0xa78: va78(0x10000000000000000000000000000000000000000) = EXP va76(0x2), va74(0xa0)
    0xa79: va79(0xffffffffffffffffffffffffffffffffffffffff) = SUB va78(0x10000000000000000000000000000000000000000), va72(0x1)
    0xa7b: va7b = AND va3barg0, va79(0xffffffffffffffffffffffffffffffffffffffff)
    0xa7c: va7c = OR va7b, va71
    0xa7e: SSTORE va57(0x7), va7c
    0x17834: v17834(0xa7f) = CONST 
    0x17854: JUMP v17834(0xa7f)

    Begin block 0xa7f
    prev=[0xa56], succ=[0xa80]
    =================================
    0x18234: v18234(0xa80) = CONST 
    0x18254: JUMP v18234(0xa80)

    Begin block 0xa80
    prev=[0xa7f], succ=[]
    =================================
    0xa82: RETURNPRIVATE va3barg1

}

function 0xa83(va83arg0, va83arg1, va83arg2) private {
    Begin block 0xa83
    prev=[], succ=[0xa90, 0xa91]
    =================================
    0xa84: va84(0x0) = CONST 
    0xa86: va86(0x2) = CONST 
    0xa88: va88 = CALLDATASIZE 
    0xa89: va89(0x44) = CONST 
    0xa8b: va8b = EQ va89(0x44), va88
    0xa8c: va8c(0xa91) = CONST 
    0xa8f: JUMPI va8c(0xa91), va8b

    Begin block 0xa90
    prev=[0xa83], succ=[]
    =================================
    0xa90: THROW 

    Begin block 0xa91
    prev=[0xa83], succ=[0xaf6]
    =================================
    0xa92: va92(0x1) = CONST 
    0xa94: va94(0xa0) = CONST 
    0xa96: va96(0x2) = CONST 
    0xa98: va98(0x10000000000000000000000000000000000000000) = EXP va96(0x2), va94(0xa0)
    0xa99: va99(0xffffffffffffffffffffffffffffffffffffffff) = SUB va98(0x10000000000000000000000000000000000000000), va92(0x1)
    0xa9a: va9a = CALLER 
    0xa9c: va9c = AND va99(0xffffffffffffffffffffffffffffffffffffffff), va9a
    0xa9d: va9d(0x0) = CONST 
    0xaa1: MSTORE va9d(0x0), va9c
    0xaa2: vaa2(0x6) = CONST 
    0xaa4: vaa4(0x20) = CONST 
    0xaa8: MSTORE vaa4(0x20), vaa2(0x6)
    0xaa9: vaa9(0x40) = CONST 
    0xaad: vaad = SHA3 va9d(0x0), vaa9(0x40)
    0xab0: vab0 = AND va83arg1, va99(0xffffffffffffffffffffffffffffffffffffffff)
    0xab3: MSTORE va9d(0x0), vab0
    0xab7: MSTORE vaa4(0x20), vaad
    0xabb: vabb = SHA3 va9d(0x0), vaa9(0x40)
    0xabe: SSTORE vabb, va83arg0
    0xabf: vabf(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xae3: vae3 = MLOAD vaa9(0x40)
    0xae6: MSTORE vae3, va83arg0
    0xae7: vae7(0x20) = CONST 
    0xae9: vae9 = ADD vae7(0x20), vae3
    0xaea: vaea(0x40) = CONST 
    0xaec: vaec = MLOAD vaea(0x40)
    0xaef: vaef = SUB vae9, vaec
    0xaf1: LOG3 vaec, vaef, vabf(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va9c, vab0
    0xaf2: vaf2(0x1) = CONST 
    0x18c34: v18c34(0xaf6) = CONST 
    0x18c54: JUMP v18c34(0xaf6)

    Begin block 0xaf6
    prev=[0xa91], succ=[0xaf7]
    =================================
    0x19634: v19634(0xaf7) = CONST 
    0x19654: JUMP v19634(0xaf7)

    Begin block 0xaf7
    prev=[0xaf6], succ=[]
    =================================
    0xafd: RETURNPRIVATE va83arg2, vaf2(0x1)

}

function 0xafe(vafearg0, vafearg1, vafearg2, vafearg3) private {
    Begin block 0xafe
    prev=[], succ=[0xb0b, 0xb0c]
    =================================
    0xaff: vaff(0x0) = CONST 
    0xb01: vb01(0x3) = CONST 
    0xb03: vb03 = CALLDATASIZE 
    0xb04: vb04(0x64) = CONST 
    0xb06: vb06 = EQ vb04(0x64), vb03
    0xb07: vb07(0xb0c) = CONST 
    0xb0a: JUMPI vb07(0xb0c), vb06

    Begin block 0xb0b
    prev=[0xafe], succ=[]
    =================================
    0xb0b: THROW 

    Begin block 0xb0c
    prev=[0xafe], succ=[0xb2e, 0xb32]
    =================================
    0xb0d: vb0d(0x1) = CONST 
    0xb0f: vb0f(0xa0) = CONST 
    0xb11: vb11(0x2) = CONST 
    0xb13: vb13(0x10000000000000000000000000000000000000000) = EXP vb11(0x2), vb0f(0xa0)
    0xb14: vb14(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb13(0x10000000000000000000000000000000000000000), vb0d(0x1)
    0xb16: vb16 = AND vafearg2, vb14(0xffffffffffffffffffffffffffffffffffffffff)
    0xb17: vb17(0x0) = CONST 
    0xb1b: MSTORE vb17(0x0), vb16
    0xb1c: vb1c(0x5) = CONST 
    0xb1e: vb1e(0x20) = CONST 
    0xb20: MSTORE vb1e(0x20), vb1c(0x5)
    0xb21: vb21(0x40) = CONST 
    0xb24: vb24 = SHA3 vb17(0x0), vb21(0x40)
    0xb25: vb25 = SLOAD vb24
    0xb28: vb28 = LT vb25, vafearg0
    0xb29: vb29 = ISZERO vb28
    0xb2a: vb2a(0xb32) = CONST 
    0xb2d: JUMPI vb2a(0xb32), vb29

    Begin block 0xb2e
    prev=[0xb0c], succ=[]
    =================================
    0xb2e: vb2e(0x0) = CONST 
    0xb31: REVERT vb2e(0x0), vb2e(0x0)

    Begin block 0xb32
    prev=[0xb0c], succ=[0xb55, 0xb59]
    =================================
    0xb33: vb33(0x1) = CONST 
    0xb35: vb35(0xa0) = CONST 
    0xb37: vb37(0x2) = CONST 
    0xb39: vb39(0x10000000000000000000000000000000000000000) = EXP vb37(0x2), vb35(0xa0)
    0xb3a: vb3a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb39(0x10000000000000000000000000000000000000000), vb33(0x1)
    0xb3c: vb3c = AND vafearg1, vb3a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb3d: vb3d(0x0) = CONST 
    0xb41: MSTORE vb3d(0x0), vb3c
    0xb42: vb42(0x5) = CONST 
    0xb44: vb44(0x20) = CONST 
    0xb46: MSTORE vb44(0x20), vb42(0x5)
    0xb47: vb47(0x40) = CONST 
    0xb4a: vb4a = SHA3 vb3d(0x0), vb47(0x40)
    0xb4b: vb4b = SLOAD vb4a
    0xb4e: vb4e = ADD vb4b, vafearg0
    0xb4f: vb4f = LT vb4e, vb4b
    0xb50: vb50 = ISZERO vb4f
    0xb51: vb51(0xb59) = CONST 
    0xb54: JUMPI vb51(0xb59), vb50

    Begin block 0xb55
    prev=[0xb32], succ=[]
    =================================
    0xb55: vb55(0x0) = CONST 
    0xb58: REVERT vb55(0x0), vb55(0x0)

    Begin block 0xb59
    prev=[0xb32], succ=[0xb88, 0xb8c]
    =================================
    0xb5a: vb5a(0x1) = CONST 
    0xb5c: vb5c(0xa0) = CONST 
    0xb5e: vb5e(0x2) = CONST 
    0xb60: vb60(0x10000000000000000000000000000000000000000) = EXP vb5e(0x2), vb5c(0xa0)
    0xb61: vb61(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb60(0x10000000000000000000000000000000000000000), vb5a(0x1)
    0xb64: vb64 = AND vafearg2, vb61(0xffffffffffffffffffffffffffffffffffffffff)
    0xb65: vb65(0x0) = CONST 
    0xb69: MSTORE vb65(0x0), vb64
    0xb6a: vb6a(0x6) = CONST 
    0xb6c: vb6c(0x20) = CONST 
    0xb70: MSTORE vb6c(0x20), vb6a(0x6)
    0xb71: vb71(0x40) = CONST 
    0xb75: vb75 = SHA3 vb65(0x0), vb71(0x40)
    0xb76: vb76 = CALLER 
    0xb79: vb79 = AND vb61(0xffffffffffffffffffffffffffffffffffffffff), vb76
    0xb7b: MSTORE vb65(0x0), vb79
    0xb7e: MSTORE vb6c(0x20), vb75
    0xb7f: vb7f = SHA3 vb65(0x0), vb71(0x40)
    0xb80: vb80 = SLOAD vb7f
    0xb82: vb82 = GT vafearg0, vb80
    0xb83: vb83 = ISZERO vb82
    0xb84: vb84(0xb8c) = CONST 
    0xb87: JUMPI vb84(0xb8c), vb83

    Begin block 0xb88
    prev=[0xb59], succ=[]
    =================================
    0xb88: vb88(0x0) = CONST 
    0xb8b: REVERT vb88(0x0), vb88(0x0)

    Begin block 0xb8c
    prev=[0xb59], succ=[0xc03]
    =================================
    0xb8d: vb8d(0x1) = CONST 
    0xb8f: vb8f(0xa0) = CONST 
    0xb91: vb91(0x2) = CONST 
    0xb93: vb93(0x10000000000000000000000000000000000000000) = EXP vb91(0x2), vb8f(0xa0)
    0xb94: vb94(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb93(0x10000000000000000000000000000000000000000), vb8d(0x1)
    0xb97: vb97 = AND vafearg1, vb94(0xffffffffffffffffffffffffffffffffffffffff)
    0xb98: vb98(0x0) = CONST 
    0xb9c: MSTORE vb98(0x0), vb97
    0xb9d: vb9d(0x5) = CONST 
    0xb9f: vb9f(0x20) = CONST 
    0xba3: MSTORE vb9f(0x20), vb9d(0x5)
    0xba4: vba4(0x40) = CONST 
    0xba8: vba8 = SHA3 vb98(0x0), vba4(0x40)
    0xbaa: vbaa = SLOAD vba8
    0xbac: vbac = ADD vafearg0, vbaa
    0xbae: SSTORE vba8, vbac
    0xbb1: vbb1 = AND vb94(0xffffffffffffffffffffffffffffffffffffffff), vafearg2
    0xbb4: MSTORE vb98(0x0), vbb1
    0xbb7: vbb7 = SHA3 vb98(0x0), vba4(0x40)
    0xbb9: vbb9 = SLOAD vbb7
    0xbbc: vbbc = SUB vbb9, vafearg0
    0xbbe: SSTORE vbb7, vbbc
    0xbbf: vbbf(0x6) = CONST 
    0xbc2: MSTORE vb9f(0x20), vbbf(0x6)
    0xbc5: vbc5 = SHA3 vb98(0x0), vba4(0x40)
    0xbc6: vbc6 = CALLER 
    0xbc9: vbc9 = AND vb94(0xffffffffffffffffffffffffffffffffffffffff), vbc6
    0xbcb: MSTORE vb98(0x0), vbc9
    0xbcf: MSTORE vb9f(0x20), vbc5
    0xbd3: vbd3 = SHA3 vb98(0x0), vba4(0x40)
    0xbd5: vbd5 = SLOAD vbd3
    0xbd8: vbd8 = SUB vbd5, vafearg0
    0xbda: SSTORE vbd3, vbd8
    0xbde: vbde(0x0) = CONST 
    0xbe1: vbe1 = MLOAD vbde(0x0)
    0xbe2: vbe2(0x20) = CONST 
    0xbe4: vbe4(0xcc8) = CONST 
    0xbec: MSTORE vbde(0x0), vbe1
    0xbf0: vbf0 = MLOAD vba4(0x40)
    0xbf3: MSTORE vbf0, vafearg0
    0xbf4: vbf4(0x20) = CONST 
    0xbf6: vbf6 = ADD vbf4(0x20), vbf0
    0xbf7: vbf7(0x40) = CONST 
    0xbf9: vbf9 = MLOAD vbf7(0x40)
    0xbfc: vbfc = SUB vbf6, vbf9
    0xbfe: LOG3 vbf9, vbfc, vb8f34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbb1, vb97
    0xbff: vbff(0x1) = CONST 
    0x1a034: v1a034(0xc03) = CONST 
    0x1a054: JUMP v1a034(0xc03)
    0xb8f34: vb8f34(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xc03
    prev=[0xb8c], succ=[0xc04]
    =================================
    0x1aa34: v1aa34(0xc04) = CONST 
    0x1aa54: JUMP v1aa34(0xc04)

    Begin block 0xc04
    prev=[0xc03], succ=[]
    =================================
    0xc0b: RETURNPRIVATE vafearg3, vbff(0x1)

}

function 0xc0c(vc0carg0, vc0carg1, vc0carg2) private {
    Begin block 0xc0c
    prev=[], succ=[0xc19, 0xc1a]
    =================================
    0xc0d: vc0d(0x0) = CONST 
    0xc0f: vc0f(0x2) = CONST 
    0xc11: vc11 = CALLDATASIZE 
    0xc12: vc12(0x44) = CONST 
    0xc14: vc14 = EQ vc12(0x44), vc11
    0xc15: vc15(0xc1a) = CONST 
    0xc18: JUMPI vc15(0xc1a), vc14

    Begin block 0xc19
    prev=[0xc0c], succ=[]
    =================================
    0xc19: THROW 

    Begin block 0xc1a
    prev=[0xc0c], succ=[0xc3c, 0xc40]
    =================================
    0xc1b: vc1b(0x1) = CONST 
    0xc1d: vc1d(0xa0) = CONST 
    0xc1f: vc1f(0x2) = CONST 
    0xc21: vc21(0x10000000000000000000000000000000000000000) = EXP vc1f(0x2), vc1d(0xa0)
    0xc22: vc22(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc21(0x10000000000000000000000000000000000000000), vc1b(0x1)
    0xc23: vc23 = CALLER 
    0xc24: vc24 = AND vc23, vc22(0xffffffffffffffffffffffffffffffffffffffff)
    0xc25: vc25(0x0) = CONST 
    0xc29: MSTORE vc25(0x0), vc24
    0xc2a: vc2a(0x5) = CONST 
    0xc2c: vc2c(0x20) = CONST 
    0xc2e: MSTORE vc2c(0x20), vc2a(0x5)
    0xc2f: vc2f(0x40) = CONST 
    0xc32: vc32 = SHA3 vc25(0x0), vc2f(0x40)
    0xc33: vc33 = SLOAD vc32
    0xc36: vc36 = LT vc33, vc0carg0
    0xc37: vc37 = ISZERO vc36
    0xc38: vc38(0xc40) = CONST 
    0xc3b: JUMPI vc38(0xc40), vc37

    Begin block 0xc3c
    prev=[0xc1a], succ=[]
    =================================
    0xc3c: vc3c(0x0) = CONST 
    0xc3f: REVERT vc3c(0x0), vc3c(0x0)

    Begin block 0xc40
    prev=[0xc1a], succ=[0xc63, 0xc67]
    =================================
    0xc41: vc41(0x1) = CONST 
    0xc43: vc43(0xa0) = CONST 
    0xc45: vc45(0x2) = CONST 
    0xc47: vc47(0x10000000000000000000000000000000000000000) = EXP vc45(0x2), vc43(0xa0)
    0xc48: vc48(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc47(0x10000000000000000000000000000000000000000), vc41(0x1)
    0xc4a: vc4a = AND vc0carg1, vc48(0xffffffffffffffffffffffffffffffffffffffff)
    0xc4b: vc4b(0x0) = CONST 
    0xc4f: MSTORE vc4b(0x0), vc4a
    0xc50: vc50(0x5) = CONST 
    0xc52: vc52(0x20) = CONST 
    0xc54: MSTORE vc52(0x20), vc50(0x5)
    0xc55: vc55(0x40) = CONST 
    0xc58: vc58 = SHA3 vc4b(0x0), vc55(0x40)
    0xc59: vc59 = SLOAD vc58
    0xc5c: vc5c = ADD vc59, vc0carg0
    0xc5d: vc5d = LT vc5c, vc59
    0xc5e: vc5e = ISZERO vc5d
    0xc5f: vc5f(0xc67) = CONST 
    0xc62: JUMPI vc5f(0xc67), vc5e

    Begin block 0xc63
    prev=[0xc40], succ=[]
    =================================
    0xc63: vc63(0x0) = CONST 
    0xc66: REVERT vc63(0x0), vc63(0x0)

    Begin block 0xc67
    prev=[0xc40], succ=[0xcbf]
    =================================
    0xc68: vc68(0x1) = CONST 
    0xc6a: vc6a(0xa0) = CONST 
    0xc6c: vc6c(0x2) = CONST 
    0xc6e: vc6e(0x10000000000000000000000000000000000000000) = EXP vc6c(0x2), vc6a(0xa0)
    0xc6f: vc6f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc6e(0x10000000000000000000000000000000000000000), vc68(0x1)
    0xc70: vc70 = CALLER 
    0xc72: vc72 = AND vc6f(0xffffffffffffffffffffffffffffffffffffffff), vc70
    0xc73: vc73(0x0) = CONST 
    0xc77: MSTORE vc73(0x0), vc72
    0xc78: vc78(0x5) = CONST 
    0xc7a: vc7a(0x20) = CONST 
    0xc7c: MSTORE vc7a(0x20), vc78(0x5)
    0xc7d: vc7d(0x40) = CONST 
    0xc81: vc81 = SHA3 vc73(0x0), vc7d(0x40)
    0xc83: vc83 = SLOAD vc81
    0xc86: vc86 = SUB vc83, vc0carg0
    0xc88: SSTORE vc81, vc86
    0xc8b: vc8b = AND vc0carg1, vc6f(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8e: MSTORE vc73(0x0), vc8b
    0xc92: vc92 = SHA3 vc73(0x0), vc7d(0x40)
    0xc94: vc94 = SLOAD vc92
    0xc96: vc96 = ADD vc0carg0, vc94
    0xc98: SSTORE vc92, vc96
    0xc9a: vc9a(0x0) = CONST 
    0xc9d: vc9d = MLOAD vc9a(0x0)
    0xc9e: vc9e(0x20) = CONST 
    0xca0: vca0(0xcc8) = CONST 
    0xca8: MSTORE vc9a(0x0), vc9d
    0xcac: vcac = MLOAD vc7d(0x40)
    0xcaf: MSTORE vcac, vc0carg0
    0xcb0: vcb0(0x20) = CONST 
    0xcb2: vcb2 = ADD vcb0(0x20), vcac
    0xcb3: vcb3(0x40) = CONST 
    0xcb5: vcb5 = MLOAD vcb3(0x40)
    0xcb8: vcb8 = SUB vcb2, vcb5
    0xcba: LOG3 vcb5, vcb8, vba334(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc72, vc8b
    0xcbb: vcbb(0x1) = CONST 
    0x1b434: v1b434(0xcbf) = CONST 
    0x1b454: JUMP v1b434(0xcbf)
    0xba334: vba334(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xcbf
    prev=[0xc67], succ=[0xcc0]
    =================================
    0x1be34: v1be34(0xcc0) = CONST 
    0x1be54: JUMP v1be34(0xcc0)

    Begin block 0xcc0
    prev=[0xcbf], succ=[]
    =================================
    0xcc6: RETURNPRIVATE vc0carg2, vcbb(0x1)

}

function name()() public {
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
    prev=[0xdd], succ=[0x37cc8]
    =================================
    0xe9: ve9(0x37cc8) = CONST 
    0xec: vec(0x504) = CONST 
    0xef: vef_0, vef_1 = CALLPRIVATE vec(0x504), ve9(0x37cc8)

    Begin block 0x37cc8
    prev=[0xe8], succ=[0x1140xdd]
    =================================
    0x37cc9: v37cc9(0x40) = CONST 
    0x37ccb: v37ccb = MLOAD v37cc9(0x40)
    0x37ccc: v37ccc(0x20) = CONST 
    0x37cd0: MSTORE v37ccb, v37ccc(0x20)
    0x37cd4: v37cd4 = ADD v37ccb, v37ccc(0x20)
    0x37cd8: v37cd8 = MLOAD vef_0
    0x37cda: MSTORE v37cd4, v37cd8
    0x37cdb: v37cdb(0x20) = CONST 
    0x37cdd: v37cdd = ADD v37cdb(0x20), v37cd4
    0x37ce1: v37ce1 = MLOAD vef_0
    0x37ce3: v37ce3(0x20) = CONST 
    0x37ce5: v37ce5 = ADD v37ce3(0x20), vef_0
    0x37cea: v37cea(0x0) = CONST 
    0x3a00c: v3a00c(0x114) = CONST 
    0x3a02c: JUMP v3a00c(0x114)

    Begin block 0x1140xdd
    prev=[0x37cc8, 0x1250xdd], succ=[0x12d0xdd, 0x11d0xdd]
    =================================
    0x1140xdd_0x0: v114dd_0 = PHI v37cea(0x0), vdd128
    0x1170xdd: vdd117 = LT v114dd_0, v37ce1
    0x1180xdd: vdd118 = ISZERO vdd117
    0x1190xdd: vdd119(0x12d) = CONST 
    0x11c0xdd: JUMPI vdd119(0x12d), vdd118

    Begin block 0x12d0xdd
    prev=[0x1140xdd], succ=[0x1410xdd, 0x15a0xdd]
    =================================
    0x1360xdd: vdd136 = ADD v37ce1, v37cdd
    0x1380xdd: vdd138(0x1f) = CONST 
    0x13a0xdd: vdd13a = AND vdd138(0x1f), v37ce1
    0x13c0xdd: vdd13c = ISZERO vdd13a
    0x13d0xdd: vdd13d(0x15a) = CONST 
    0x1400xdd: JUMPI vdd13d(0x15a), vdd13c

    Begin block 0x1410xdd
    prev=[0x12d0xdd], succ=[0x15a0xdd]
    =================================
    0x1430xdd: vdd143 = SUB vdd136, vdd13a
    0x1450xdd: vdd145 = MLOAD vdd143
    0x1460xdd: vdd146(0x1) = CONST 
    0x1490xdd: vdd149(0x20) = CONST 
    0x14b0xdd: vdd14b = SUB vdd149(0x20), vdd13a
    0x14c0xdd: vdd14c(0x100) = CONST 
    0x14f0xdd: vdd14f = EXP vdd14c(0x100), vdd14b
    0x1500xdd: vdd150 = SUB vdd14f, vdd146(0x1)
    0x1510xdd: vdd151 = NOT vdd150
    0x1520xdd: vdd152 = AND vdd151, vdd145
    0x1540xdd: MSTORE vdd143, vdd152
    0x1550xdd: vdd155(0x20) = CONST 
    0x1570xdd: vdd157 = ADD vdd155(0x20), vdd143
    0x38340xdd: vdd3834(0x15a) = CONST 
    0x38540xdd: JUMP vdd3834(0x15a)

    Begin block 0x15a0xdd
    prev=[0x12d0xdd, 0x1410xdd], succ=[]
    =================================
    0x15a0xdd_0x1: v15add_1 = PHI vdd157, vdd136
    0x1600xdd: vdd160(0x40) = CONST 
    0x1620xdd: vdd162 = MLOAD vdd160(0x40)
    0x1650xdd: vdd165 = SUB v15add_1, vdd162
    0x1670xdd: RETURN vdd162, vdd165

    Begin block 0x11d0xdd
    prev=[0x1140xdd], succ=[0x1250xdd]
    =================================
    0x11d0xdd_0x0: v11ddd_0 = PHI v37cea(0x0), vdd128
    0x11f0xdd: vdd11f = ADD v37ce5, v11ddd_0
    0x1200xdd: vdd120 = MLOAD vdd11f
    0x1230xdd: vdd123 = ADD v37cdd, v11ddd_0
    0x1240xdd: MSTORE vdd123, vdd120
    0x2e340xdd: vdd2e34(0x125) = CONST 
    0x2e540xdd: JUMP vdd2e34(0x125)

    Begin block 0x1250xdd
    prev=[0x11d0xdd], succ=[0x1140xdd]
    =================================
    0x1250xdd_0x0: v125dd_0 = PHI v37cea(0x0), vdd128
    0x1260xdd: vdd126(0x20) = CONST 
    0x1280xdd: vdd128 = ADD vdd126(0x20), v125dd_0
    0x1290xdd: vdd129(0x114) = CONST 
    0x12c0xdd: JUMP vdd129(0x114)

}

