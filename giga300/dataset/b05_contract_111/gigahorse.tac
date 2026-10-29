// ---- Gigahorse recovered facts ----
// Contract: b05_contract_111
// Public functions (23):
//   _totalSupply()  [0x3eaaf86b]
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   safeAdd(uint256,uint256)  [0xe6cb9013]
//   safeDiv(uint256,uint256)  [0xb5931f7c]
//   safeMul(uint256,uint256)  [0xd05c78da]
//   safeSub(uint256,uint256)  [0xa293d1e8]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawEther()  [0x7362377b]
//   withdrawTokens(address)  [0x49df728c]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (4):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   withdrawTokens(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3416c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x25b6c: v25b6c(0x3416c) = CONST 
    0x25b8c: JUMPI v25b6c(0x3416c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x34b6c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2656c: v2656c(0x34b6c) = CONST 
    0x2658c: JUMPI v2656c(0x34b6c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x3556c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x26f6c: v26f6c(0x3556c) = CONST 
    0x26f8c: JUMPI v26f6c(0x3556c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x35f6c]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x2796c: v2796c(0x35f6c) = CONST 
    0x2798c: JUMPI v2796c(0x35f6c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3696c]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x2836c: v2836c(0x3696c) = CONST 
    0x2838c: JUMPI v2836c(0x3696c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x3736c]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x28d6c: v28d6c(0x3736c) = CONST 
    0x28d8c: JUMPI v28d6c(0x3736c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x37d6c]
    =================================
    0x6e: v6e(0x3eaaf86b) = CONST 
    0x73: v73 = EQ v6e(0x3eaaf86b), v35
    0x2976c: v2976c(0x37d6c) = CONST 
    0x2978c: JUMPI v2976c(0x37d6c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3876c]
    =================================
    0x79: v79(0x49df728c) = CONST 
    0x7e: v7e = EQ v79(0x49df728c), v35
    0x2a16c: v2a16c(0x3876c) = CONST 
    0x2a18c: JUMPI v2a16c(0x3876c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3916c]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x2ab6c: v2ab6c(0x3916c) = CONST 
    0x2ab8c: JUMPI v2ab6c(0x3916c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x39b6c]
    =================================
    0x8f: v8f(0x7362377b) = CONST 
    0x94: v94 = EQ v8f(0x7362377b), v35
    0x2b56c: v2b56c(0x39b6c) = CONST 
    0x2b58c: JUMPI v2b56c(0x39b6c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3a56c]
    =================================
    0x9a: v9a(0x79ba5097) = CONST 
    0x9f: v9f = EQ v9a(0x79ba5097), v35
    0x2bf6c: v2bf6c(0x3a56c) = CONST 
    0x2bf8c: JUMPI v2bf6c(0x3a56c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3af6c]
    =================================
    0xa5: va5(0x8da5cb5b) = CONST 
    0xaa: vaa = EQ va5(0x8da5cb5b), v35
    0x2c96c: v2c96c(0x3af6c) = CONST 
    0x2c98c: JUMPI v2c96c(0x3af6c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3b96c]
    =================================
    0xb0: vb0(0x95d89b41) = CONST 
    0xb5: vb5 = EQ vb0(0x95d89b41), v35
    0x2d36c: v2d36c(0x3b96c) = CONST 
    0x2d38c: JUMPI v2d36c(0x3b96c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3c36c]
    =================================
    0xbb: vbb(0xa293d1e8) = CONST 
    0xc0: vc0 = EQ vbb(0xa293d1e8), v35
    0x2dd6c: v2dd6c(0x3c36c) = CONST 
    0x2dd8c: JUMPI v2dd6c(0x3c36c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3cd6c]
    =================================
    0xc6: vc6(0xa9059cbb) = CONST 
    0xcb: vcb = EQ vc6(0xa9059cbb), v35
    0x2e76c: v2e76c(0x3cd6c) = CONST 
    0x2e78c: JUMPI v2e76c(0x3cd6c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3d76c]
    =================================
    0xd1: vd1(0xb5931f7c) = CONST 
    0xd6: vd6 = EQ vd1(0xb5931f7c), v35
    0x2f16c: v2f16c(0x3d76c) = CONST 
    0x2f18c: JUMPI v2f16c(0x3d76c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3e16c]
    =================================
    0xdc: vdc(0xcae9ca51) = CONST 
    0xe1: ve1 = EQ vdc(0xcae9ca51), v35
    0x2fb6c: v2fb6c(0x3e16c) = CONST 
    0x2fb8c: JUMPI v2fb6c(0x3e16c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x3eb6c]
    =================================
    0xe7: ve7(0xd05c78da) = CONST 
    0xec: vec = EQ ve7(0xd05c78da), v35
    0x3056c: v3056c(0x3eb6c) = CONST 
    0x3058c: JUMPI v3056c(0x3eb6c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x3f56c]
    =================================
    0xf2: vf2(0xd4ee1d90) = CONST 
    0xf7: vf7 = EQ vf2(0xd4ee1d90), v35
    0x30f6c: v30f6c(0x3f56c) = CONST 
    0x30f8c: JUMPI v30f6c(0x3f56c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x3ff6c]
    =================================
    0xfd: vfd(0xdc39d06d) = CONST 
    0x102: v102 = EQ vfd(0xdc39d06d), v35
    0x3196c: v3196c(0x3ff6c) = CONST 
    0x3198c: JUMPI v3196c(0x3ff6c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x4096c]
    =================================
    0x108: v108(0xdd62ed3e) = CONST 
    0x10d: v10d = EQ v108(0xdd62ed3e), v35
    0x3236c: v3236c(0x4096c) = CONST 
    0x3238c: JUMPI v3236c(0x4096c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4136c]
    =================================
    0x113: v113(0xe6cb9013) = CONST 
    0x118: v118 = EQ v113(0xe6cb9013), v35
    0x32d6c: v32d6c(0x4136c) = CONST 
    0x32d8c: JUMPI v32d6c(0x4136c), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x3416c, 0x41d6c]
    =================================
    0x11e: v11e(0xf2fde38b) = CONST 
    0x123: v123 = EQ v11e(0xf2fde38b), v35
    0x3376c: v3376c(0x41d6c) = CONST 
    0x3378c: JUMPI v3376c(0x41d6c), v123

    Begin block 0x3416c
    prev=[0x0, 0x11d], succ=[]
    =================================
    0x3418c: v3418c(0x128) = CONST 
    0x341ac: CALLPRIVATE v3418c(0x128)

    Begin block 0x41d6c
    prev=[0x11d], succ=[]
    =================================
    0x41d8c: v41d8c(0x7b4) = CONST 
    0x41dac: CALLPRIVATE v41d8c(0x7b4)

    Begin block 0x4136c
    prev=[0x112], succ=[]
    =================================
    0x4138c: v4138c(0x774) = CONST 
    0x413ac: CALLPRIVATE v4138c(0x774)

    Begin block 0x4096c
    prev=[0x107], succ=[]
    =================================
    0x4098c: v4098c(0x708) = CONST 
    0x409ac: CALLPRIVATE v4098c(0x708)

    Begin block 0x3ff6c
    prev=[0xfc], succ=[]
    =================================
    0x3ff8c: v3ff8c(0x6ae) = CONST 
    0x3ffac: CALLPRIVATE v3ff8c(0x6ae)

    Begin block 0x3f56c
    prev=[0xf1], succ=[]
    =================================
    0x3f58c: v3f58c(0x659) = CONST 
    0x3f5ac: CALLPRIVATE v3f58c(0x659)

    Begin block 0x3eb6c
    prev=[0xe6], succ=[]
    =================================
    0x3eb8c: v3eb8c(0x619) = CONST 
    0x3ebac: CALLPRIVATE v3eb8c(0x619)

    Begin block 0x3e16c
    prev=[0xdb], succ=[]
    =================================
    0x3e18c: v3e18c(0x57c) = CONST 
    0x3e1ac: CALLPRIVATE v3e18c(0x57c)

    Begin block 0x3d76c
    prev=[0xd0], succ=[]
    =================================
    0x3d78c: v3d78c(0x53c) = CONST 
    0x3d7ac: CALLPRIVATE v3d78c(0x53c)

    Begin block 0x3cd6c
    prev=[0xc5], succ=[]
    =================================
    0x3cd8c: v3cd8c(0x4e2) = CONST 
    0x3cdac: CALLPRIVATE v3cd8c(0x4e2)

    Begin block 0x3c36c
    prev=[0xba], succ=[]
    =================================
    0x3c38c: v3c38c(0x4a2) = CONST 
    0x3c3ac: CALLPRIVATE v3c38c(0x4a2)

    Begin block 0x3b96c
    prev=[0xaf], succ=[]
    =================================
    0x3b98c: v3b98c(0x414) = CONST 
    0x3b9ac: CALLPRIVATE v3b98c(0x414)

    Begin block 0x3af6c
    prev=[0xa4], succ=[]
    =================================
    0x3af8c: v3af8c(0x3bf) = CONST 
    0x3afac: CALLPRIVATE v3af8c(0x3bf)

    Begin block 0x3a56c
    prev=[0x99], succ=[]
    =================================
    0x3a58c: v3a58c(0x3aa) = CONST 
    0x3a5ac: CALLPRIVATE v3a58c(0x3aa)

    Begin block 0x39b6c
    prev=[0x8e], succ=[]
    =================================
    0x39b8c: v39b8c(0x395) = CONST 
    0x39bac: CALLPRIVATE v39b8c(0x395)

    Begin block 0x3916c
    prev=[0x83], succ=[]
    =================================
    0x3918c: v3918c(0x348) = CONST 
    0x391ac: CALLPRIVATE v3918c(0x348)

    Begin block 0x3876c
    prev=[0x78], succ=[]
    =================================
    0x3878c: v3878c(0x30f) = CONST 
    0x387ac: CALLPRIVATE v3878c(0x30f)

    Begin block 0x37d6c
    prev=[0x6d], succ=[]
    =================================
    0x37d8c: v37d8c(0x2e6) = CONST 
    0x37dac: CALLPRIVATE v37d8c(0x2e6)

    Begin block 0x3736c
    prev=[0x62], succ=[]
    =================================
    0x3738c: v3738c(0x2b7) = CONST 
    0x373ac: CALLPRIVATE v3738c(0x2b7)

    Begin block 0x3696c
    prev=[0x57], succ=[]
    =================================
    0x3698c: v3698c(0x23e) = CONST 
    0x369ac: CALLPRIVATE v3698c(0x23e)

    Begin block 0x35f6c
    prev=[0x4c], succ=[]
    =================================
    0x35f8c: v35f8c(0x215) = CONST 
    0x35fac: CALLPRIVATE v35f8c(0x215)

    Begin block 0x3556c
    prev=[0x41], succ=[]
    =================================
    0x3558c: v3558c(0x1bb) = CONST 
    0x355ac: CALLPRIVATE v3558c(0x1bb)

    Begin block 0x34b6c
    prev=[0xd], succ=[]
    =================================
    0x34b8c: v34b8c(0x12d) = CONST 
    0x34bac: CALLPRIVATE v34b8c(0x12d)

}

function 0x115c(v115carg0) private {
    Begin block 0x115c
    prev=[], succ=[0x11ac, 0x12d2a]
    =================================
    0x115d: v115d(0x2) = CONST 
    0x1160: v1160 = SLOAD v115d(0x2)
    0x1161: v1161(0x1) = CONST 
    0x1164: v1164(0x1) = CONST 
    0x1166: v1166 = AND v1164(0x1), v1160
    0x1167: v1167 = ISZERO v1166
    0x1168: v1168(0x100) = CONST 
    0x116b: v116b = MUL v1168(0x100), v1167
    0x116c: v116c = SUB v116b, v1161(0x1)
    0x116d: v116d = AND v116c, v1160
    0x116e: v116e(0x2) = CONST 
    0x1171: v1171 = DIV v116d, v116e(0x2)
    0x1173: v1173(0x1f) = CONST 
    0x1175: v1175 = ADD v1173(0x1f), v1171
    0x1176: v1176(0x20) = CONST 
    0x117a: v117a = DIV v1175, v1176(0x20)
    0x117b: v117b = MUL v117a, v1176(0x20)
    0x117c: v117c(0x20) = CONST 
    0x117e: v117e = ADD v117c(0x20), v117b
    0x117f: v117f(0x40) = CONST 
    0x1181: v1181 = MLOAD v117f(0x40)
    0x1184: v1184 = ADD v1181, v117e
    0x1185: v1185(0x40) = CONST 
    0x1187: MSTORE v1185(0x40), v1184
    0x118e: MSTORE v1181, v1171
    0x118f: v118f(0x20) = CONST 
    0x1191: v1191 = ADD v118f(0x20), v1181
    0x1194: v1194 = SLOAD v115d(0x2)
    0x1195: v1195(0x1) = CONST 
    0x1198: v1198(0x1) = CONST 
    0x119a: v119a = AND v1198(0x1), v1194
    0x119b: v119b = ISZERO v119a
    0x119c: v119c(0x100) = CONST 
    0x119f: v119f = MUL v119c(0x100), v119b
    0x11a0: v11a0 = SUB v119f, v1195(0x1)
    0x11a1: v11a1 = AND v11a0, v1194
    0x11a2: v11a2(0x2) = CONST 
    0x11a5: v11a5 = DIV v11a1, v11a2(0x2)
    0x11a7: v11a7 = ISZERO v11a5
    0x11a8: v11a8(0x12d2a) = CONST 
    0x11ab: JUMPI v11a8(0x12d2a), v11a7

    Begin block 0x11ac
    prev=[0x115c], succ=[0x11b4, 0x11c7]
    =================================
    0x11ad: v11ad(0x1f) = CONST 
    0x11af: v11af = LT v11ad(0x1f), v11a5
    0x11b0: v11b0(0x11c7) = CONST 
    0x11b3: JUMPI v11b0(0x11c7), v11af

    Begin block 0x11b4
    prev=[0x11ac], succ=[0x12d51]
    =================================
    0x11b4: v11b4(0x100) = CONST 
    0x11b9: v11b9 = SLOAD v115d(0x2)
    0x11ba: v11ba = DIV v11b9, v11b4(0x100)
    0x11bb: v11bb = MUL v11ba, v11b4(0x100)
    0x11bd: MSTORE v1191, v11bb
    0x11bf: v11bf(0x20) = CONST 
    0x11c1: v11c1 = ADD v11bf(0x20), v1191
    0x11c3: v11c3(0x12d51) = CONST 
    0x11c6: JUMP v11c3(0x12d51)

    Begin block 0x12d51
    prev=[0x11b4], succ=[]
    =================================
    0x12d58: RETURNPRIVATE v115carg0, v1181, v115carg0

    Begin block 0x11c7
    prev=[0x11ac], succ=[0x11d5]
    =================================
    0x11c9: v11c9 = ADD v1191, v11a5
    0x11cc: v11cc(0x0) = CONST 
    0x11ce: MSTORE v11cc(0x0), v115d(0x2)
    0x11cf: v11cf(0x20) = CONST 
    0x11d1: v11d1(0x0) = CONST 
    0x11d3: v11d3 = SHA3 v11d1(0x0), v11cf(0x20)
    0x6e3e: v6e3e(0x11d5) = CONST 
    0x6e5e: JUMP v6e3e(0x11d5)

    Begin block 0x11d5
    prev=[0x11c7, 0x11d5], succ=[0x11d5, 0x11e9]
    =================================
    0x11d5_0x0: v11d5_0 = PHI v1191, v11e1
    0x11d5_0x1: v11d5_1 = PHI v11d3, v11dd
    0x11d7: v11d7 = SLOAD v11d5_1
    0x11d9: MSTORE v11d5_0, v11d7
    0x11db: v11db(0x1) = CONST 
    0x11dd: v11dd = ADD v11db(0x1), v11d5_1
    0x11df: v11df(0x20) = CONST 
    0x11e1: v11e1 = ADD v11df(0x20), v11d5_0
    0x11e4: v11e4 = GT v11c9, v11e1
    0x11e5: v11e5(0x11d5) = CONST 
    0x11e8: JUMPI v11e5(0x11d5), v11e4

    Begin block 0x11e9
    prev=[0x11d5], succ=[0x12d9f]
    =================================
    0x11eb: v11eb = SUB v11e1, v11c9
    0x11ec: v11ec(0x1f) = CONST 
    0x11ee: v11ee = AND v11ec(0x1f), v11eb
    0x11f0: v11f0 = ADD v11c9, v11ee
    0x783e: v783e(0x12d9f) = CONST 
    0x785e: JUMP v783e(0x12d9f)

    Begin block 0x12d9f
    prev=[0x11e9], succ=[]
    =================================
    0x12da6: RETURNPRIVATE v115carg0, v1181, v115carg0

    Begin block 0x12d2a
    prev=[0x115c], succ=[]
    =================================
    0x12d31: RETURNPRIVATE v115carg0, v1181, v115carg0

}

function 0x11fa(v11faarg0, v11faarg1, v11faarg2) private {
    Begin block 0x11fa
    prev=[], succ=[0x1207, 0x120b]
    =================================
    0x11fb: v11fb(0x0) = CONST 
    0x11ff: v11ff = GT v11faarg0, v11faarg1
    0x1200: v1200 = ISZERO v11ff
    0x1201: v1201 = ISZERO v1200
    0x1202: v1202 = ISZERO v1201
    0x1203: v1203(0x120b) = CONST 
    0x1206: JUMPI v1203(0x120b), v1202

    Begin block 0x1207
    prev=[0x11fa], succ=[]
    =================================
    0x1207: v1207(0x0) = CONST 
    0x120a: REVERT v1207(0x0), v1207(0x0)

    Begin block 0x120b
    prev=[0x11fa], succ=[]
    =================================
    0x120e: v120e = SUB v11faarg1, v11faarg0
    0x1215: RETURNPRIVATE v11faarg2, v120e

}

function fallback()() public {
    Begin block 0x128
    prev=[], succ=[]
    =================================
    0x129: v129(0x0) = CONST 
    0x12c: REVERT v129(0x0), v129(0x0)

}

function name()() public {
    Begin block 0x12d
    prev=[], succ=[0x134, 0x138]
    =================================
    0x12e: v12e = CALLVALUE 
    0x12f: v12f = ISZERO v12e
    0x130: v130(0x138) = CONST 
    0x133: JUMPI v130(0x138), v12f

    Begin block 0x134
    prev=[0x12d], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

    Begin block 0x138
    prev=[0x12d], succ=[0x140]
    =================================
    0x139: v139(0x140) = CONST 
    0x13c: v13c(0x7ed) = CONST 
    0x13f: v13f_0, v13f_1 = CALLPRIVATE v13c(0x7ed), v139(0x140)

    Begin block 0x140
    prev=[0x138], succ=[0x165]
    =================================
    0x141: v141(0x40) = CONST 
    0x143: v143 = MLOAD v141(0x40)
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v143
    0x14b: v14b = SUB v148, v143
    0x14d: MSTORE v143, v14b
    0x151: v151 = MLOAD v13f_0
    0x153: MSTORE v148, v151
    0x154: v154(0x20) = CONST 
    0x156: v156 = ADD v154(0x20), v148
    0x15a: v15a = MLOAD v13f_0
    0x15c: v15c(0x20) = CONST 
    0x15e: v15e = ADD v15c(0x20), v13f_0
    0x163: v163(0x0) = CONST 
    0x323e: v323e(0x165) = CONST 
    0x325e: JUMP v323e(0x165)

    Begin block 0x165
    prev=[0x140, 0x16e], succ=[0x16e, 0x180]
    =================================
    0x165_0x0: v165_0 = PHI v163(0x0), v179
    0x168: v168 = LT v165_0, v15a
    0x169: v169 = ISZERO v168
    0x16a: v16a(0x180) = CONST 
    0x16d: JUMPI v16a(0x180), v169

    Begin block 0x16e
    prev=[0x165], succ=[0x165]
    =================================
    0x16e_0x0: v16e_0 = PHI v163(0x0), v179
    0x170: v170 = ADD v15e, v16e_0
    0x171: v171 = MLOAD v170
    0x174: v174 = ADD v156, v16e_0
    0x175: MSTORE v174, v171
    0x176: v176(0x20) = CONST 
    0x179: v179 = ADD v16e_0, v176(0x20)
    0x17c: v17c(0x165) = CONST 
    0x17f: JUMP v17c(0x165)

    Begin block 0x180
    prev=[0x165], succ=[0x194, 0x1ad]
    =================================
    0x189: v189 = ADD v15a, v156
    0x18b: v18b(0x1f) = CONST 
    0x18d: v18d = AND v18b(0x1f), v15a
    0x18f: v18f = ISZERO v18d
    0x190: v190(0x1ad) = CONST 
    0x193: JUMPI v190(0x1ad), v18f

    Begin block 0x194
    prev=[0x180], succ=[0x1ad]
    =================================
    0x196: v196 = SUB v189, v18d
    0x198: v198 = MLOAD v196
    0x199: v199(0x1) = CONST 
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e = SUB v19c(0x20), v18d
    0x19f: v19f(0x100) = CONST 
    0x1a2: v1a2 = EXP v19f(0x100), v19e
    0x1a3: v1a3 = SUB v1a2, v199(0x1)
    0x1a4: v1a4 = NOT v1a3
    0x1a5: v1a5 = AND v1a4, v198
    0x1a7: MSTORE v196, v1a5
    0x1a8: v1a8(0x20) = CONST 
    0x1aa: v1aa = ADD v1a8(0x20), v196
    0x3c3e: v3c3e(0x1ad) = CONST 
    0x3c5e: JUMP v3c3e(0x1ad)

    Begin block 0x1ad
    prev=[0x180, 0x194], succ=[]
    =================================
    0x1ad_0x1: v1ad_1 = PHI v189, v1aa
    0x1b3: v1b3(0x40) = CONST 
    0x1b5: v1b5 = MLOAD v1b3(0x40)
    0x1b8: v1b8 = SUB v1ad_1, v1b5
    0x1ba: RETURN v1b5, v1b8

}

function 0x160d(v160darg0, v160darg1, v160darg2) private {
    Begin block 0x160d
    prev=[], succ=[0x161e, 0x162d]
    =================================
    0x160e: v160e(0x0) = CONST 
    0x1612: v1612 = MUL v160darg1, v160darg0
    0x1615: v1615(0x0) = CONST 
    0x1618: v1618 = EQ v160darg1, v1615(0x0)
    0x161a: v161a(0x162d) = CONST 
    0x161d: JUMPI v161a(0x162d), v1618

    Begin block 0x161e
    prev=[0x160d], succ=[0x1629, 0x162a]
    =================================
    0x1623: v1623 = ISZERO v160darg1
    0x1624: v1624 = ISZERO v1623
    0x1625: v1625(0x162a) = CONST 
    0x1628: JUMPI v1625(0x162a), v1624

    Begin block 0x1629
    prev=[0x161e], succ=[]
    =================================
    0x1629: THROW 

    Begin block 0x162a
    prev=[0x161e], succ=[0x162d]
    =================================
    0x162b: v162b = DIV v1612, v160darg1
    0x162c: v162c = EQ v162b, v160darg0
    0x963e: v963e(0x162d) = CONST 
    0x965e: JUMP v963e(0x162d)

    Begin block 0x162d
    prev=[0x160d, 0x162a], succ=[0x1634, 0x1638]
    =================================
    0x162d_0x0: v162d_0 = PHI v1618, v162c
    0x162e: v162e = ISZERO v162d_0
    0x162f: v162f = ISZERO v162e
    0x1630: v1630(0x1638) = CONST 
    0x1633: JUMPI v1630(0x1638), v162f

    Begin block 0x1634
    prev=[0x162d], succ=[]
    =================================
    0x1634: v1634(0x0) = CONST 
    0x1637: REVERT v1634(0x0), v1634(0x0)

    Begin block 0x1638
    prev=[0x162d], succ=[]
    =================================
    0x163d: RETURNPRIVATE v160darg2, v1612

}

function 0x1837(v1837arg0, v1837arg1, v1837arg2) private {
    Begin block 0x1837
    prev=[], succ=[0x1849, 0x184d]
    =================================
    0x1838: v1838(0x0) = CONST 
    0x183c: v183c = ADD v1837arg1, v1837arg0
    0x1841: v1841 = LT v183c, v1837arg1
    0x1842: v1842 = ISZERO v1841
    0x1843: v1843 = ISZERO v1842
    0x1844: v1844 = ISZERO v1843
    0x1845: v1845(0x184d) = CONST 
    0x1848: JUMPI v1845(0x184d), v1844

    Begin block 0x1849
    prev=[0x1837], succ=[]
    =================================
    0x1849: v1849(0x0) = CONST 
    0x184c: REVERT v1849(0x0), v1849(0x0)

    Begin block 0x184d
    prev=[0x1837], succ=[]
    =================================
    0x1852: RETURNPRIVATE v1837arg2, v183c

}

function approve(address,uint256)() public {
    Begin block 0x1bb
    prev=[], succ=[0x1c2, 0x1c6]
    =================================
    0x1bc: v1bc = CALLVALUE 
    0x1bd: v1bd = ISZERO v1bc
    0x1be: v1be(0x1c6) = CONST 
    0x1c1: JUMPI v1be(0x1c6), v1bd

    Begin block 0x1c2
    prev=[0x1bb], succ=[]
    =================================
    0x1c2: v1c2(0x0) = CONST 
    0x1c5: REVERT v1c2(0x0), v1c2(0x0)

    Begin block 0x1c6
    prev=[0x1bb], succ=[0x88b]
    =================================
    0x1c7: v1c7(0x1fb) = CONST 
    0x1ca: v1ca(0x4) = CONST 
    0x1ce: v1ce = CALLDATALOAD v1ca(0x4)
    0x1cf: v1cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e4: v1e4 = AND v1cf(0xffffffffffffffffffffffffffffffffffffffff), v1ce
    0x1e6: v1e6(0x20) = CONST 
    0x1e8: v1e8(0x24) = ADD v1e6(0x20), v1ca(0x4)
    0x1ed: v1ed = CALLDATALOAD v1e8(0x24)
    0x1ef: v1ef(0x20) = CONST 
    0x1f1: v1f1(0x44) = ADD v1ef(0x20), v1e8(0x24)
    0x1f7: v1f7(0x88b) = CONST 
    0x1fa: JUMP v1f7(0x88b)

    Begin block 0x88b
    prev=[0x1c6], succ=[0x1fb]
    =================================
    0x88c: v88c(0x0) = CONST 
    0x88f: v88f(0x7) = CONST 
    0x891: v891(0x0) = CONST 
    0x893: v893 = CALLER 
    0x894: v894(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a9: v8a9 = AND v894(0xffffffffffffffffffffffffffffffffffffffff), v893
    0x8aa: v8aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bf: v8bf = AND v8aa(0xffffffffffffffffffffffffffffffffffffffff), v8a9
    0x8c1: MSTORE v891(0x0), v8bf
    0x8c2: v8c2(0x20) = CONST 
    0x8c4: v8c4(0x20) = ADD v8c2(0x20), v891(0x0)
    0x8c7: MSTORE v8c4(0x20), v88f(0x7)
    0x8c8: v8c8(0x20) = CONST 
    0x8ca: v8ca(0x40) = ADD v8c8(0x20), v8c4(0x20)
    0x8cb: v8cb(0x0) = CONST 
    0x8cd: v8cd = SHA3 v8cb(0x0), v8ca(0x40)
    0x8ce: v8ce(0x0) = CONST 
    0x8d1: v8d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e6: v8e6 = AND v8d1(0xffffffffffffffffffffffffffffffffffffffff), v1e4
    0x8e7: v8e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8fc: v8fc = AND v8e7(0xffffffffffffffffffffffffffffffffffffffff), v8e6
    0x8fe: MSTORE v8ce(0x0), v8fc
    0x8ff: v8ff(0x20) = CONST 
    0x901: v901(0x20) = ADD v8ff(0x20), v8ce(0x0)
    0x904: MSTORE v901(0x20), v8cd
    0x905: v905(0x20) = CONST 
    0x907: v907(0x40) = ADD v905(0x20), v901(0x20)
    0x908: v908(0x0) = CONST 
    0x90a: v90a = SHA3 v908(0x0), v907(0x40)
    0x90d: SSTORE v90a, v1ed
    0x910: v910(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x925: v925 = AND v910(0xffffffffffffffffffffffffffffffffffffffff), v1e4
    0x926: v926 = CALLER 
    0x927: v927(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93c: v93c = AND v927(0xffffffffffffffffffffffffffffffffffffffff), v926
    0x93d: v93d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x95f: v95f(0x40) = CONST 
    0x961: v961 = MLOAD v95f(0x40)
    0x965: MSTORE v961, v1ed
    0x966: v966(0x20) = CONST 
    0x968: v968 = ADD v966(0x20), v961
    0x96c: v96c(0x40) = CONST 
    0x96e: v96e = MLOAD v96c(0x40)
    0x971: v971 = SUB v968, v96e
    0x973: LOG3 v96e, v971, v93d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v93c, v925
    0x974: v974(0x1) = CONST 
    0x97c: JUMP v1c7(0x1fb)

    Begin block 0x1fb
    prev=[0x88b], succ=[]
    =================================
    0x1fc: v1fc(0x40) = CONST 
    0x1fe: v1fe = MLOAD v1fc(0x40)
    0x201: v201 = ISZERO v974(0x1)
    0x202: v202 = ISZERO v201
    0x203: v203 = ISZERO v202
    0x204: v204 = ISZERO v203
    0x206: MSTORE v1fe, v204
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), v1fe
    0x20d: v20d(0x40) = CONST 
    0x20f: v20f = MLOAD v20d(0x40)
    0x212: v212 = SUB v209, v20f
    0x214: RETURN v20f, v212

}

function totalSupply()() public {
    Begin block 0x215
    prev=[], succ=[0x21c, 0x220]
    =================================
    0x216: v216 = CALLVALUE 
    0x217: v217 = ISZERO v216
    0x218: v218(0x220) = CONST 
    0x21b: JUMPI v218(0x220), v217

    Begin block 0x21c
    prev=[0x215], succ=[]
    =================================
    0x21c: v21c(0x0) = CONST 
    0x21f: REVERT v21c(0x0), v21c(0x0)

    Begin block 0x220
    prev=[0x215], succ=[0x97d]
    =================================
    0x221: v221(0x228) = CONST 
    0x224: v224(0x97d) = CONST 
    0x227: JUMP v224(0x97d)

    Begin block 0x97d
    prev=[0x220], succ=[0x228]
    =================================
    0x97e: v97e(0x0) = CONST 
    0x980: v980(0x6) = CONST 
    0x982: v982(0x0) = CONST 
    0x985: v985(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99a: v99a(0x0) = AND v985(0xffffffffffffffffffffffffffffffffffffffff), v982(0x0)
    0x99b: v99b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b0: v9b0(0x0) = AND v99b(0xffffffffffffffffffffffffffffffffffffffff), v99a(0x0)
    0x9b2: MSTORE v982(0x0), v9b0(0x0)
    0x9b3: v9b3(0x20) = CONST 
    0x9b5: v9b5(0x20) = ADD v9b3(0x20), v982(0x0)
    0x9b8: MSTORE v9b5(0x20), v980(0x6)
    0x9b9: v9b9(0x20) = CONST 
    0x9bb: v9bb(0x40) = ADD v9b9(0x20), v9b5(0x20)
    0x9bc: v9bc(0x0) = CONST 
    0x9be: v9be = SHA3 v9bc(0x0), v9bb(0x40)
    0x9bf: v9bf = SLOAD v9be
    0x9c0: v9c0(0x5) = CONST 
    0x9c2: v9c2 = SLOAD v9c0(0x5)
    0x9c3: v9c3 = SUB v9c2, v9bf
    0x9c7: JUMP v221(0x228)

    Begin block 0x228
    prev=[0x97d], succ=[]
    =================================
    0x229: v229(0x40) = CONST 
    0x22b: v22b = MLOAD v229(0x40)
    0x22f: MSTORE v22b, v9c3
    0x230: v230(0x20) = CONST 
    0x232: v232 = ADD v230(0x20), v22b
    0x236: v236(0x40) = CONST 
    0x238: v238 = MLOAD v236(0x40)
    0x23b: v23b = SUB v232, v238
    0x23d: RETURN v238, v23b

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x23e
    prev=[], succ=[0x245, 0x249]
    =================================
    0x23f: v23f = CALLVALUE 
    0x240: v240 = ISZERO v23f
    0x241: v241(0x249) = CONST 
    0x244: JUMPI v241(0x249), v240

    Begin block 0x245
    prev=[0x23e], succ=[]
    =================================
    0x245: v245(0x0) = CONST 
    0x248: REVERT v245(0x0), v245(0x0)

    Begin block 0x249
    prev=[0x23e], succ=[0x9c8]
    =================================
    0x24a: v24a(0x29d) = CONST 
    0x24d: v24d(0x4) = CONST 
    0x251: v251 = CALLDATALOAD v24d(0x4)
    0x252: v252(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x267: v267 = AND v252(0xffffffffffffffffffffffffffffffffffffffff), v251
    0x269: v269(0x20) = CONST 
    0x26b: v26b(0x24) = ADD v269(0x20), v24d(0x4)
    0x270: v270 = CALLDATALOAD v26b(0x24)
    0x271: v271(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x286: v286 = AND v271(0xffffffffffffffffffffffffffffffffffffffff), v270
    0x288: v288(0x20) = CONST 
    0x28a: v28a(0x44) = ADD v288(0x20), v26b(0x24)
    0x28f: v28f = CALLDATALOAD v28a(0x44)
    0x291: v291(0x20) = CONST 
    0x293: v293(0x64) = ADD v291(0x20), v28a(0x44)
    0x299: v299(0x9c8) = CONST 
    0x29c: JUMP v299(0x9c8)

    Begin block 0x9c8
    prev=[0x249], succ=[0xa13]
    =================================
    0x9c9: v9c9(0x0) = CONST 
    0x9cb: v9cb(0xa13) = CONST 
    0x9ce: v9ce(0x6) = CONST 
    0x9d0: v9d0(0x0) = CONST 
    0x9d3: v9d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e8: v9e8 = AND v9d3(0xffffffffffffffffffffffffffffffffffffffff), v267
    0x9e9: v9e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fe: v9fe = AND v9e9(0xffffffffffffffffffffffffffffffffffffffff), v9e8
    0xa00: MSTORE v9d0(0x0), v9fe
    0xa01: va01(0x20) = CONST 
    0xa03: va03(0x20) = ADD va01(0x20), v9d0(0x0)
    0xa06: MSTORE va03(0x20), v9ce(0x6)
    0xa07: va07(0x20) = CONST 
    0xa09: va09(0x40) = ADD va07(0x20), va03(0x20)
    0xa0a: va0a(0x0) = CONST 
    0xa0c: va0c = SHA3 va0a(0x0), va09(0x40)
    0xa0d: va0d = SLOAD va0c
    0xa0f: va0f(0x11fa) = CONST 
    0xa12: va12_0 = CALLPRIVATE va0f(0x11fa), v28f, va0d, v9cb(0xa13)

    Begin block 0xa13
    prev=[0x9c8], succ=[0xadc]
    =================================
    0xa14: va14(0x6) = CONST 
    0xa16: va16(0x0) = CONST 
    0xa19: va19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2e: va2e = AND va19(0xffffffffffffffffffffffffffffffffffffffff), v267
    0xa2f: va2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa44: va44 = AND va2f(0xffffffffffffffffffffffffffffffffffffffff), va2e
    0xa46: MSTORE va16(0x0), va44
    0xa47: va47(0x20) = CONST 
    0xa49: va49(0x20) = ADD va47(0x20), va16(0x0)
    0xa4c: MSTORE va49(0x20), va14(0x6)
    0xa4d: va4d(0x20) = CONST 
    0xa4f: va4f(0x40) = ADD va4d(0x20), va49(0x20)
    0xa50: va50(0x0) = CONST 
    0xa52: va52 = SHA3 va50(0x0), va4f(0x40)
    0xa55: SSTORE va52, va12_0
    0xa57: va57(0xadc) = CONST 
    0xa5a: va5a(0x7) = CONST 
    0xa5c: va5c(0x0) = CONST 
    0xa5f: va5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa74: va74 = AND va5f(0xffffffffffffffffffffffffffffffffffffffff), v267
    0xa75: va75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8a: va8a = AND va75(0xffffffffffffffffffffffffffffffffffffffff), va74
    0xa8c: MSTORE va5c(0x0), va8a
    0xa8d: va8d(0x20) = CONST 
    0xa8f: va8f(0x20) = ADD va8d(0x20), va5c(0x0)
    0xa92: MSTORE va8f(0x20), va5a(0x7)
    0xa93: va93(0x20) = CONST 
    0xa95: va95(0x40) = ADD va93(0x20), va8f(0x20)
    0xa96: va96(0x0) = CONST 
    0xa98: va98 = SHA3 va96(0x0), va95(0x40)
    0xa99: va99(0x0) = CONST 
    0xa9b: va9b = CALLER 
    0xa9c: va9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab1: vab1 = AND va9c(0xffffffffffffffffffffffffffffffffffffffff), va9b
    0xab2: vab2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac7: vac7 = AND vab2(0xffffffffffffffffffffffffffffffffffffffff), vab1
    0xac9: MSTORE va99(0x0), vac7
    0xaca: vaca(0x20) = CONST 
    0xacc: vacc(0x20) = ADD vaca(0x20), va99(0x0)
    0xacf: MSTORE vacc(0x20), va98
    0xad0: vad0(0x20) = CONST 
    0xad2: vad2(0x40) = ADD vad0(0x20), vacc(0x20)
    0xad3: vad3(0x0) = CONST 
    0xad5: vad5 = SHA3 vad3(0x0), vad2(0x40)
    0xad6: vad6 = SLOAD vad5
    0xad8: vad8(0x11fa) = CONST 
    0xadb: vadb_0 = CALLPRIVATE vad8(0x11fa), v28f, vad6, va57(0xadc)

    Begin block 0xadc
    prev=[0xa13], succ=[0xba5]
    =================================
    0xadd: vadd(0x7) = CONST 
    0xadf: vadf(0x0) = CONST 
    0xae2: vae2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf7: vaf7 = AND vae2(0xffffffffffffffffffffffffffffffffffffffff), v267
    0xaf8: vaf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0d: vb0d = AND vaf8(0xffffffffffffffffffffffffffffffffffffffff), vaf7
    0xb0f: MSTORE vadf(0x0), vb0d
    0xb10: vb10(0x20) = CONST 
    0xb12: vb12(0x20) = ADD vb10(0x20), vadf(0x0)
    0xb15: MSTORE vb12(0x20), vadd(0x7)
    0xb16: vb16(0x20) = CONST 
    0xb18: vb18(0x40) = ADD vb16(0x20), vb12(0x20)
    0xb19: vb19(0x0) = CONST 
    0xb1b: vb1b = SHA3 vb19(0x0), vb18(0x40)
    0xb1c: vb1c(0x0) = CONST 
    0xb1e: vb1e = CALLER 
    0xb1f: vb1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb34: vb34 = AND vb1f(0xffffffffffffffffffffffffffffffffffffffff), vb1e
    0xb35: vb35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4a: vb4a = AND vb35(0xffffffffffffffffffffffffffffffffffffffff), vb34
    0xb4c: MSTORE vb1c(0x0), vb4a
    0xb4d: vb4d(0x20) = CONST 
    0xb4f: vb4f(0x20) = ADD vb4d(0x20), vb1c(0x0)
    0xb52: MSTORE vb4f(0x20), vb1b
    0xb53: vb53(0x20) = CONST 
    0xb55: vb55(0x40) = ADD vb53(0x20), vb4f(0x20)
    0xb56: vb56(0x0) = CONST 
    0xb58: vb58 = SHA3 vb56(0x0), vb55(0x40)
    0xb5b: SSTORE vb58, vadb_0
    0xb5d: vb5d(0xba5) = CONST 
    0xb60: vb60(0x6) = CONST 
    0xb62: vb62(0x0) = CONST 
    0xb65: vb65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7a: vb7a = AND vb65(0xffffffffffffffffffffffffffffffffffffffff), v286
    0xb7b: vb7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb90: vb90 = AND vb7b(0xffffffffffffffffffffffffffffffffffffffff), vb7a
    0xb92: MSTORE vb62(0x0), vb90
    0xb93: vb93(0x20) = CONST 
    0xb95: vb95(0x20) = ADD vb93(0x20), vb62(0x0)
    0xb98: MSTORE vb95(0x20), vb60(0x6)
    0xb99: vb99(0x20) = CONST 
    0xb9b: vb9b(0x40) = ADD vb99(0x20), vb95(0x20)
    0xb9c: vb9c(0x0) = CONST 
    0xb9e: vb9e = SHA3 vb9c(0x0), vb9b(0x40)
    0xb9f: vb9f = SLOAD vb9e
    0xba1: vba1(0x1837) = CONST 
    0xba4: vba4_0 = CALLPRIVATE vba1(0x1837), v28f, vb9f, vb5d(0xba5)

    Begin block 0xba5
    prev=[0xadc], succ=[0x29d]
    =================================
    0xba6: vba6(0x6) = CONST 
    0xba8: vba8(0x0) = CONST 
    0xbab: vbab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc0: vbc0 = AND vbab(0xffffffffffffffffffffffffffffffffffffffff), v286
    0xbc1: vbc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd6: vbd6 = AND vbc1(0xffffffffffffffffffffffffffffffffffffffff), vbc0
    0xbd8: MSTORE vba8(0x0), vbd6
    0xbd9: vbd9(0x20) = CONST 
    0xbdb: vbdb(0x20) = ADD vbd9(0x20), vba8(0x0)
    0xbde: MSTORE vbdb(0x20), vba6(0x6)
    0xbdf: vbdf(0x20) = CONST 
    0xbe1: vbe1(0x40) = ADD vbdf(0x20), vbdb(0x20)
    0xbe2: vbe2(0x0) = CONST 
    0xbe4: vbe4 = SHA3 vbe2(0x0), vbe1(0x40)
    0xbe7: SSTORE vbe4, vba4_0
    0xbea: vbea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbff: vbff = AND vbea(0xffffffffffffffffffffffffffffffffffffffff), v286
    0xc01: vc01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc16: vc16 = AND vc01(0xffffffffffffffffffffffffffffffffffffffff), v267
    0xc17: vc17(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xc39: vc39(0x40) = CONST 
    0xc3b: vc3b = MLOAD vc39(0x40)
    0xc3f: MSTORE vc3b, v28f
    0xc40: vc40(0x20) = CONST 
    0xc42: vc42 = ADD vc40(0x20), vc3b
    0xc46: vc46(0x40) = CONST 
    0xc48: vc48 = MLOAD vc46(0x40)
    0xc4b: vc4b = SUB vc42, vc48
    0xc4d: LOG3 vc48, vc4b, vc17(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc16, vbff
    0xc4e: vc4e(0x1) = CONST 
    0xc57: JUMP v24a(0x29d)

    Begin block 0x29d
    prev=[0xba5], succ=[]
    =================================
    0x29e: v29e(0x40) = CONST 
    0x2a0: v2a0 = MLOAD v29e(0x40)
    0x2a3: v2a3 = ISZERO vc4e(0x1)
    0x2a4: v2a4 = ISZERO v2a3
    0x2a5: v2a5 = ISZERO v2a4
    0x2a6: v2a6 = ISZERO v2a5
    0x2a8: MSTORE v2a0, v2a6
    0x2a9: v2a9(0x20) = CONST 
    0x2ab: v2ab = ADD v2a9(0x20), v2a0
    0x2af: v2af(0x40) = CONST 
    0x2b1: v2b1 = MLOAD v2af(0x40)
    0x2b4: v2b4 = SUB v2ab, v2b1
    0x2b6: RETURN v2b1, v2b4

}

function decimals()() public {
    Begin block 0x2b7
    prev=[], succ=[0x2be, 0x2c2]
    =================================
    0x2b8: v2b8 = CALLVALUE 
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba(0x2c2) = CONST 
    0x2bd: JUMPI v2ba(0x2c2), v2b9

    Begin block 0x2be
    prev=[0x2b7], succ=[]
    =================================
    0x2be: v2be(0x0) = CONST 
    0x2c1: REVERT v2be(0x0), v2be(0x0)

    Begin block 0x2c2
    prev=[0x2b7], succ=[0xc58]
    =================================
    0x2c3: v2c3(0x2ca) = CONST 
    0x2c6: v2c6(0xc58) = CONST 
    0x2c9: JUMP v2c6(0xc58)

    Begin block 0xc58
    prev=[0x2c2], succ=[0x2ca]
    =================================
    0xc59: vc59(0x4) = CONST 
    0xc5b: vc5b(0x0) = CONST 
    0xc5e: vc5e = SLOAD vc59(0x4)
    0xc60: vc60(0x100) = CONST 
    0xc63: vc63(0x1) = EXP vc60(0x100), vc5b(0x0)
    0xc65: vc65 = DIV vc5e, vc63(0x1)
    0xc66: vc66(0xff) = CONST 
    0xc68: vc68 = AND vc66(0xff), vc65
    0xc6a: JUMP v2c3(0x2ca)

    Begin block 0x2ca
    prev=[0xc58], succ=[]
    =================================
    0x2cb: v2cb(0x40) = CONST 
    0x2cd: v2cd = MLOAD v2cb(0x40)
    0x2d0: v2d0(0xff) = CONST 
    0x2d2: v2d2 = AND v2d0(0xff), vc68
    0x2d3: v2d3(0xff) = CONST 
    0x2d5: v2d5 = AND v2d3(0xff), v2d2
    0x2d7: MSTORE v2cd, v2d5
    0x2d8: v2d8(0x20) = CONST 
    0x2da: v2da = ADD v2d8(0x20), v2cd
    0x2de: v2de(0x40) = CONST 
    0x2e0: v2e0 = MLOAD v2de(0x40)
    0x2e3: v2e3 = SUB v2da, v2e0
    0x2e5: RETURN v2e0, v2e3

}

function _totalSupply()() public {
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
    prev=[0x2e6], succ=[0xc6b]
    =================================
    0x2f2: v2f2(0x2f9) = CONST 
    0x2f5: v2f5(0xc6b) = CONST 
    0x2f8: JUMP v2f5(0xc6b)

    Begin block 0xc6b
    prev=[0x2f1], succ=[0x2f9]
    =================================
    0xc6c: vc6c(0x5) = CONST 
    0xc6e: vc6e = SLOAD vc6c(0x5)
    0xc70: JUMP v2f2(0x2f9)

    Begin block 0x2f9
    prev=[0xc6b], succ=[]
    =================================
    0x2fa: v2fa(0x40) = CONST 
    0x2fc: v2fc = MLOAD v2fa(0x40)
    0x300: MSTORE v2fc, vc6e
    0x301: v301(0x20) = CONST 
    0x303: v303 = ADD v301(0x20), v2fc
    0x307: v307(0x40) = CONST 
    0x309: v309 = MLOAD v307(0x40)
    0x30c: v30c = SUB v303, v309
    0x30e: RETURN v309, v30c

}

function withdrawTokens(address)() public {
    Begin block 0x30f
    prev=[], succ=[0x316, 0x31a]
    =================================
    0x310: v310 = CALLVALUE 
    0x311: v311 = ISZERO v310
    0x312: v312(0x31a) = CONST 
    0x315: JUMPI v312(0x31a), v311

    Begin block 0x316
    prev=[0x30f], succ=[]
    =================================
    0x316: v316(0x0) = CONST 
    0x319: REVERT v316(0x0), v316(0x0)

    Begin block 0x31a
    prev=[0x30f], succ=[0xc71]
    =================================
    0x31b: v31b(0x346) = CONST 
    0x31e: v31e(0x4) = CONST 
    0x322: v322 = CALLDATALOAD v31e(0x4)
    0x323: v323(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x338: v338 = AND v323(0xffffffffffffffffffffffffffffffffffffffff), v322
    0x33a: v33a(0x20) = CONST 
    0x33c: v33c(0x24) = ADD v33a(0x20), v31e(0x4)
    0x342: v342(0xc71) = CONST 
    0x345: JUMP v342(0xc71)

    Begin block 0xc71
    prev=[0x31a], succ=[0xcca, 0xcce]
    =================================
    0xc72: vc72(0x0) = CONST 
    0xc75: vc75(0x0) = CONST 
    0xc78: vc78 = SLOAD vc72(0x0)
    0xc7a: vc7a(0x100) = CONST 
    0xc7d: vc7d(0x1) = EXP vc7a(0x100), vc75(0x0)
    0xc7f: vc7f = DIV vc78, vc7d(0x1)
    0xc80: vc80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc95: vc95 = AND vc80(0xffffffffffffffffffffffffffffffffffffffff), vc7f
    0xc96: vc96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcab: vcab = AND vc96(0xffffffffffffffffffffffffffffffffffffffff), vc95
    0xcac: vcac = CALLER 
    0xcad: vcad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc2: vcc2 = AND vcad(0xffffffffffffffffffffffffffffffffffffffff), vcac
    0xcc3: vcc3 = EQ vcc2, vcab
    0xcc4: vcc4 = ISZERO vcc3
    0xcc5: vcc5 = ISZERO vcc4
    0xcc6: vcc6(0xcce) = CONST 
    0xcc9: JUMPI vcc6(0xcce), vcc5

    Begin block 0xcca
    prev=[0xc71], succ=[]
    =================================
    0xcca: vcca(0x0) = CONST 
    0xccd: REVERT vcca(0x0), vcca(0x0)

    Begin block 0xcce
    prev=[0xc71], succ=[0xdae, 0xdb2]
    =================================
    0xcd3: vcd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce8: vce8 = AND vcd3(0xffffffffffffffffffffffffffffffffffffffff), v338
    0xce9: vce9(0xa9059cbb) = CONST 
    0xcee: vcee(0x0) = CONST 
    0xcf2: vcf2 = SLOAD vcee(0x0)
    0xcf4: vcf4(0x100) = CONST 
    0xcf7: vcf7(0x1) = EXP vcf4(0x100), vcee(0x0)
    0xcf9: vcf9 = DIV vcf2, vcf7(0x1)
    0xcfa: vcfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0f: vd0f = AND vcfa(0xffffffffffffffffffffffffffffffffffffffff), vcf9
    0xd11: vd11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd26: vd26 = AND vd11(0xffffffffffffffffffffffffffffffffffffffff), v338
    0xd27: vd27(0x70a08231) = CONST 
    0xd2c: vd2c = ADDRESS 
    0xd2d: vd2d(0x0) = CONST 
    0xd2f: vd2f(0x40) = CONST 
    0xd31: vd31 = MLOAD vd2f(0x40)
    0xd32: vd32(0x20) = CONST 
    0xd34: vd34 = ADD vd32(0x20), vd31
    0xd35: MSTORE vd34, vd2d(0x0)
    0xd36: vd36(0x40) = CONST 
    0xd38: vd38 = MLOAD vd36(0x40)
    0xd3a: vd3a(0xffffffff) = CONST 
    0xd3f: vd3f(0x70a08231) = AND vd3a(0xffffffff), vd27(0x70a08231)
    0xd40: vd40(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xd5e: vd5e(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vd40(0x100000000000000000000000000000000000000000000000000000000), vd3f(0x70a08231)
    0xd60: MSTORE vd38, vd5e(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xd61: vd61(0x4) = CONST 
    0xd63: vd63 = ADD vd61(0x4), vd38
    0xd66: vd66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7b: vd7b = AND vd66(0xffffffffffffffffffffffffffffffffffffffff), vd2c
    0xd7c: vd7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd91: vd91 = AND vd7c(0xffffffffffffffffffffffffffffffffffffffff), vd7b
    0xd93: MSTORE vd63, vd91
    0xd94: vd94(0x20) = CONST 
    0xd96: vd96 = ADD vd94(0x20), vd63
    0xd9a: vd9a(0x20) = CONST 
    0xd9c: vd9c(0x40) = CONST 
    0xd9e: vd9e = MLOAD vd9c(0x40)
    0xda1: vda1 = SUB vd96, vd9e
    0xda3: vda3(0x0) = CONST 
    0xda7: vda7 = EXTCODESIZE vd26
    0xda8: vda8 = ISZERO vda7
    0xda9: vda9 = ISZERO vda8
    0xdaa: vdaa(0xdb2) = CONST 
    0xdad: JUMPI vdaa(0xdb2), vda9

    Begin block 0xdae
    prev=[0xcce], succ=[]
    =================================
    0xdae: vdae(0x0) = CONST 
    0xdb1: REVERT vdae(0x0), vdae(0x0)

    Begin block 0xdb2
    prev=[0xcce], succ=[0xdbf, 0xdc3]
    =================================
    0xdb3: vdb3(0x2c6) = CONST 
    0xdb6: vdb6 = GAS 
    0xdb7: vdb7 = SUB vdb6, vdb3(0x2c6)
    0xdb8: vdb8 = CALL vdb7, vd26, vda3(0x0), vd9e, vda1, vd9e, vd9a(0x20)
    0xdb9: vdb9 = ISZERO vdb8
    0xdba: vdba = ISZERO vdb9
    0xdbb: vdbb(0xdc3) = CONST 
    0xdbe: JUMPI vdbb(0xdc3), vdba

    Begin block 0xdbf
    prev=[0xdb2], succ=[]
    =================================
    0xdbf: vdbf(0x0) = CONST 
    0xdc2: REVERT vdbf(0x0), vdbf(0x0)

    Begin block 0xdc3
    prev=[0xdb2], succ=[0xe56, 0xe5a]
    =================================
    0xdc7: vdc7(0x40) = CONST 
    0xdc9: vdc9 = MLOAD vdc7(0x40)
    0xdcb: vdcb = MLOAD vdc9
    0xdce: vdce(0x0) = CONST 
    0xdd0: vdd0(0x40) = CONST 
    0xdd2: vdd2 = MLOAD vdd0(0x40)
    0xdd3: vdd3(0x20) = CONST 
    0xdd5: vdd5 = ADD vdd3(0x20), vdd2
    0xdd6: MSTORE vdd5, vdce(0x0)
    0xdd7: vdd7(0x40) = CONST 
    0xdd9: vdd9 = MLOAD vdd7(0x40)
    0xddb: vddb(0xffffffff) = CONST 
    0xde0: vde0 = AND vddb(0xffffffff), vce9(0xa9059cbb)
    0xde1: vde1(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xdff: vdff = MUL vde1(0x100000000000000000000000000000000000000000000000000000000), vde0
    0xe01: MSTORE vdd9, vdff
    0xe02: ve02(0x4) = CONST 
    0xe04: ve04 = ADD ve02(0x4), vdd9
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1c: ve1c = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), vd0f
    0xe1d: ve1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe32: ve32 = AND ve1d(0xffffffffffffffffffffffffffffffffffffffff), ve1c
    0xe34: MSTORE ve04, ve32
    0xe35: ve35(0x20) = CONST 
    0xe37: ve37 = ADD ve35(0x20), ve04
    0xe3a: MSTORE ve37, vdcb
    0xe3b: ve3b(0x20) = CONST 
    0xe3d: ve3d = ADD ve3b(0x20), ve37
    0xe42: ve42(0x20) = CONST 
    0xe44: ve44(0x40) = CONST 
    0xe46: ve46 = MLOAD ve44(0x40)
    0xe49: ve49 = SUB ve3d, ve46
    0xe4b: ve4b(0x0) = CONST 
    0xe4f: ve4f = EXTCODESIZE vce8
    0xe50: ve50 = ISZERO ve4f
    0xe51: ve51 = ISZERO ve50
    0xe52: ve52(0xe5a) = CONST 
    0xe55: JUMPI ve52(0xe5a), ve51

    Begin block 0xe56
    prev=[0xdc3], succ=[]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe59: REVERT ve56(0x0), ve56(0x0)

    Begin block 0xe5a
    prev=[0xdc3], succ=[0xe67, 0xe6b]
    =================================
    0xe5b: ve5b(0x2c6) = CONST 
    0xe5e: ve5e = GAS 
    0xe5f: ve5f = SUB ve5e, ve5b(0x2c6)
    0xe60: ve60 = CALL ve5f, vce8, ve4b(0x0), ve46, ve49, ve46, ve42(0x20)
    0xe61: ve61 = ISZERO ve60
    0xe62: ve62 = ISZERO ve61
    0xe63: ve63(0xe6b) = CONST 
    0xe66: JUMPI ve63(0xe6b), ve62

    Begin block 0xe67
    prev=[0xe5a], succ=[]
    =================================
    0xe67: ve67(0x0) = CONST 
    0xe6a: REVERT ve67(0x0), ve67(0x0)

    Begin block 0xe6b
    prev=[0xe5a], succ=[0x346]
    =================================
    0xe6f: ve6f(0x40) = CONST 
    0xe71: ve71 = MLOAD ve6f(0x40)
    0xe73: ve73 = MLOAD ve71
    0xe79: JUMP v31b(0x346)

    Begin block 0x346
    prev=[0xe6b], succ=[]
    =================================
    0x347: STOP 

}

function balanceOf(address)() public {
    Begin block 0x348
    prev=[], succ=[0x34f, 0x353]
    =================================
    0x349: v349 = CALLVALUE 
    0x34a: v34a = ISZERO v349
    0x34b: v34b(0x353) = CONST 
    0x34e: JUMPI v34b(0x353), v34a

    Begin block 0x34f
    prev=[0x348], succ=[]
    =================================
    0x34f: v34f(0x0) = CONST 
    0x352: REVERT v34f(0x0), v34f(0x0)

    Begin block 0x353
    prev=[0x348], succ=[0xe7a]
    =================================
    0x354: v354(0x37f) = CONST 
    0x357: v357(0x4) = CONST 
    0x35b: v35b = CALLDATALOAD v357(0x4)
    0x35c: v35c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x371: v371 = AND v35c(0xffffffffffffffffffffffffffffffffffffffff), v35b
    0x373: v373(0x20) = CONST 
    0x375: v375(0x24) = ADD v373(0x20), v357(0x4)
    0x37b: v37b(0xe7a) = CONST 
    0x37e: JUMP v37b(0xe7a)

    Begin block 0xe7a
    prev=[0x353], succ=[0x37f]
    =================================
    0xe7b: ve7b(0x0) = CONST 
    0xe7d: ve7d(0x6) = CONST 
    0xe7f: ve7f(0x0) = CONST 
    0xe82: ve82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe97: ve97 = AND ve82(0xffffffffffffffffffffffffffffffffffffffff), v371
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xead: vead = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), ve97
    0xeaf: MSTORE ve7f(0x0), vead
    0xeb0: veb0(0x20) = CONST 
    0xeb2: veb2(0x20) = ADD veb0(0x20), ve7f(0x0)
    0xeb5: MSTORE veb2(0x20), ve7d(0x6)
    0xeb6: veb6(0x20) = CONST 
    0xeb8: veb8(0x40) = ADD veb6(0x20), veb2(0x20)
    0xeb9: veb9(0x0) = CONST 
    0xebb: vebb = SHA3 veb9(0x0), veb8(0x40)
    0xebc: vebc = SLOAD vebb
    0xec2: JUMP v354(0x37f)

    Begin block 0x37f
    prev=[0xe7a], succ=[]
    =================================
    0x380: v380(0x40) = CONST 
    0x382: v382 = MLOAD v380(0x40)
    0x386: MSTORE v382, vebc
    0x387: v387(0x20) = CONST 
    0x389: v389 = ADD v387(0x20), v382
    0x38d: v38d(0x40) = CONST 
    0x38f: v38f = MLOAD v38d(0x40)
    0x392: v392 = SUB v389, v38f
    0x394: RETURN v38f, v392

}

function withdrawEther()() public {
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
    prev=[0x395], succ=[0x3a8]
    =================================
    0x3a1: v3a1(0x3a8) = CONST 
    0x3a4: v3a4(0xec3) = CONST 
    0x3a7: CALLPRIVATE v3a4(0xec3), v3a1(0x3a8)

    Begin block 0x3a8
    prev=[0x3a0], succ=[]
    =================================
    0x3a9: STOP 

}

function acceptOwnership()() public {
    Begin block 0x3aa
    prev=[], succ=[0x3b1, 0x3b5]
    =================================
    0x3ab: v3ab = CALLVALUE 
    0x3ac: v3ac = ISZERO v3ab
    0x3ad: v3ad(0x3b5) = CONST 
    0x3b0: JUMPI v3ad(0x3b5), v3ac

    Begin block 0x3b1
    prev=[0x3aa], succ=[]
    =================================
    0x3b1: v3b1(0x0) = CONST 
    0x3b4: REVERT v3b1(0x0), v3b1(0x0)

    Begin block 0x3b5
    prev=[0x3aa], succ=[0xf98]
    =================================
    0x3b6: v3b6(0x3bd) = CONST 
    0x3b9: v3b9(0xf98) = CONST 
    0x3bc: JUMP v3b9(0xf98)

    Begin block 0xf98
    prev=[0x3b5], succ=[0xff0, 0xff4]
    =================================
    0xf99: vf99(0x1) = CONST 
    0xf9b: vf9b(0x0) = CONST 
    0xf9e: vf9e = SLOAD vf99(0x1)
    0xfa0: vfa0(0x100) = CONST 
    0xfa3: vfa3(0x1) = EXP vfa0(0x100), vf9b(0x0)
    0xfa5: vfa5 = DIV vf9e, vfa3(0x1)
    0xfa6: vfa6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbb: vfbb = AND vfa6(0xffffffffffffffffffffffffffffffffffffffff), vfa5
    0xfbc: vfbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd1: vfd1 = AND vfbc(0xffffffffffffffffffffffffffffffffffffffff), vfbb
    0xfd2: vfd2 = CALLER 
    0xfd3: vfd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe8: vfe8 = AND vfd3(0xffffffffffffffffffffffffffffffffffffffff), vfd2
    0xfe9: vfe9 = EQ vfe8, vfd1
    0xfea: vfea = ISZERO vfe9
    0xfeb: vfeb = ISZERO vfea
    0xfec: vfec(0xff4) = CONST 
    0xfef: JUMPI vfec(0xff4), vfeb

    Begin block 0xff0
    prev=[0xf98], succ=[]
    =================================
    0xff0: vff0(0x0) = CONST 
    0xff3: REVERT vff0(0x0), vff0(0x0)

    Begin block 0xff4
    prev=[0xf98], succ=[0x3bd]
    =================================
    0xff5: vff5(0x1) = CONST 
    0xff7: vff7(0x0) = CONST 
    0xffa: vffa = SLOAD vff5(0x1)
    0xffc: vffc(0x100) = CONST 
    0xfff: vfff(0x1) = EXP vffc(0x100), vff7(0x0)
    0x1001: v1001 = DIV vffa, vfff(0x1)
    0x1002: v1002(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1017: v1017 = AND v1002(0xffffffffffffffffffffffffffffffffffffffff), v1001
    0x1018: v1018(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102d: v102d = AND v1018(0xffffffffffffffffffffffffffffffffffffffff), v1017
    0x102e: v102e(0x0) = CONST 
    0x1032: v1032 = SLOAD v102e(0x0)
    0x1034: v1034(0x100) = CONST 
    0x1037: v1037(0x1) = EXP v1034(0x100), v102e(0x0)
    0x1039: v1039 = DIV v1032, v1037(0x1)
    0x103a: v103a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104f: v104f = AND v103a(0xffffffffffffffffffffffffffffffffffffffff), v1039
    0x1050: v1050(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1065: v1065 = AND v1050(0xffffffffffffffffffffffffffffffffffffffff), v104f
    0x1066: v1066(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x1087: v1087(0x40) = CONST 
    0x1089: v1089 = MLOAD v1087(0x40)
    0x108a: v108a(0x40) = CONST 
    0x108c: v108c = MLOAD v108a(0x40)
    0x108f: v108f = SUB v1089, v108c
    0x1091: LOG3 v108c, v108f, v1066(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v1065, v102d
    0x1092: v1092(0x1) = CONST 
    0x1094: v1094(0x0) = CONST 
    0x1097: v1097 = SLOAD v1092(0x1)
    0x1099: v1099(0x100) = CONST 
    0x109c: v109c(0x1) = EXP v1099(0x100), v1094(0x0)
    0x109e: v109e = DIV v1097, v109c(0x1)
    0x109f: v109f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b4: v10b4 = AND v109f(0xffffffffffffffffffffffffffffffffffffffff), v109e
    0x10b5: v10b5(0x0) = CONST 
    0x10b8: v10b8(0x100) = CONST 
    0x10bb: v10bb(0x1) = EXP v10b8(0x100), v10b5(0x0)
    0x10bd: v10bd = SLOAD v10b5(0x0)
    0x10bf: v10bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d4: v10d4(0xffffffffffffffffffffffffffffffffffffffff) = MUL v10bf(0xffffffffffffffffffffffffffffffffffffffff), v10bb(0x1)
    0x10d5: v10d5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v10d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x10d6: v10d6 = AND v10d5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v10bd
    0x10d9: v10d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ee: v10ee = AND v10d9(0xffffffffffffffffffffffffffffffffffffffff), v10b4
    0x10ef: v10ef = MUL v10ee, v10bb(0x1)
    0x10f0: v10f0 = OR v10ef, v10d6
    0x10f2: SSTORE v10b5(0x0), v10f0
    0x10f4: v10f4(0x0) = CONST 
    0x10f6: v10f6(0x1) = CONST 
    0x10f8: v10f8(0x0) = CONST 
    0x10fa: v10fa(0x100) = CONST 
    0x10fd: v10fd(0x1) = EXP v10fa(0x100), v10f8(0x0)
    0x10ff: v10ff = SLOAD v10f6(0x1)
    0x1101: v1101(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1116: v1116(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1101(0xffffffffffffffffffffffffffffffffffffffff), v10fd(0x1)
    0x1117: v1117(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1116(0xffffffffffffffffffffffffffffffffffffffff)
    0x1118: v1118 = AND v1117(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v10ff
    0x111b: v111b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1130: v1130(0x0) = AND v111b(0xffffffffffffffffffffffffffffffffffffffff), v10f4(0x0)
    0x1131: v1131(0x0) = MUL v1130(0x0), v10fd(0x1)
    0x1132: v1132 = OR v1131(0x0), v1118
    0x1134: SSTORE v10f6(0x1), v1132
    0x1136: JUMP v3b6(0x3bd)

    Begin block 0x3bd
    prev=[0xff4], succ=[]
    =================================
    0x3be: STOP 

}

function owner()() public {
    Begin block 0x3bf
    prev=[], succ=[0x3c6, 0x3ca]
    =================================
    0x3c0: v3c0 = CALLVALUE 
    0x3c1: v3c1 = ISZERO v3c0
    0x3c2: v3c2(0x3ca) = CONST 
    0x3c5: JUMPI v3c2(0x3ca), v3c1

    Begin block 0x3c6
    prev=[0x3bf], succ=[]
    =================================
    0x3c6: v3c6(0x0) = CONST 
    0x3c9: REVERT v3c6(0x0), v3c6(0x0)

    Begin block 0x3ca
    prev=[0x3bf], succ=[0x1137]
    =================================
    0x3cb: v3cb(0x3d2) = CONST 
    0x3ce: v3ce(0x1137) = CONST 
    0x3d1: JUMP v3ce(0x1137)

    Begin block 0x1137
    prev=[0x3ca], succ=[0x3d2]
    =================================
    0x1138: v1138(0x0) = CONST 
    0x113c: v113c = SLOAD v1138(0x0)
    0x113e: v113e(0x100) = CONST 
    0x1141: v1141(0x1) = EXP v113e(0x100), v1138(0x0)
    0x1143: v1143 = DIV v113c, v1141(0x1)
    0x1144: v1144(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1159: v1159 = AND v1144(0xffffffffffffffffffffffffffffffffffffffff), v1143
    0x115b: JUMP v3cb(0x3d2)

    Begin block 0x3d2
    prev=[0x1137], succ=[]
    =================================
    0x3d3: v3d3(0x40) = CONST 
    0x3d5: v3d5 = MLOAD v3d3(0x40)
    0x3d8: v3d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ed: v3ed = AND v3d8(0xffffffffffffffffffffffffffffffffffffffff), v1159
    0x3ee: v3ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x403: v403 = AND v3ee(0xffffffffffffffffffffffffffffffffffffffff), v3ed
    0x405: MSTORE v3d5, v403
    0x406: v406(0x20) = CONST 
    0x408: v408 = ADD v406(0x20), v3d5
    0x40c: v40c(0x40) = CONST 
    0x40e: v40e = MLOAD v40c(0x40)
    0x411: v411 = SUB v408, v40e
    0x413: RETURN v40e, v411

}

function symbol()() public {
    Begin block 0x414
    prev=[], succ=[0x41b, 0x41f]
    =================================
    0x415: v415 = CALLVALUE 
    0x416: v416 = ISZERO v415
    0x417: v417(0x41f) = CONST 
    0x41a: JUMPI v417(0x41f), v416

    Begin block 0x41b
    prev=[0x414], succ=[]
    =================================
    0x41b: v41b(0x0) = CONST 
    0x41e: REVERT v41b(0x0), v41b(0x0)

    Begin block 0x41f
    prev=[0x414], succ=[0x427]
    =================================
    0x420: v420(0x427) = CONST 
    0x423: v423(0x115c) = CONST 
    0x426: v426_0, v426_1 = CALLPRIVATE v423(0x115c), v420(0x427)

    Begin block 0x427
    prev=[0x41f], succ=[0x44c]
    =================================
    0x428: v428(0x40) = CONST 
    0x42a: v42a = MLOAD v428(0x40)
    0x42d: v42d(0x20) = CONST 
    0x42f: v42f = ADD v42d(0x20), v42a
    0x432: v432 = SUB v42f, v42a
    0x434: MSTORE v42a, v432
    0x438: v438 = MLOAD v426_0
    0x43a: MSTORE v42f, v438
    0x43b: v43b(0x20) = CONST 
    0x43d: v43d = ADD v43b(0x20), v42f
    0x441: v441 = MLOAD v426_0
    0x443: v443(0x20) = CONST 
    0x445: v445 = ADD v443(0x20), v426_0
    0x44a: v44a(0x0) = CONST 
    0x463e: v463e(0x44c) = CONST 
    0x465e: JUMP v463e(0x44c)

    Begin block 0x44c
    prev=[0x427, 0x455], succ=[0x455, 0x467]
    =================================
    0x44c_0x0: v44c_0 = PHI v44a(0x0), v460
    0x44f: v44f = LT v44c_0, v441
    0x450: v450 = ISZERO v44f
    0x451: v451(0x467) = CONST 
    0x454: JUMPI v451(0x467), v450

    Begin block 0x455
    prev=[0x44c], succ=[0x44c]
    =================================
    0x455_0x0: v455_0 = PHI v44a(0x0), v460
    0x457: v457 = ADD v445, v455_0
    0x458: v458 = MLOAD v457
    0x45b: v45b = ADD v43d, v455_0
    0x45c: MSTORE v45b, v458
    0x45d: v45d(0x20) = CONST 
    0x460: v460 = ADD v455_0, v45d(0x20)
    0x463: v463(0x44c) = CONST 
    0x466: JUMP v463(0x44c)

    Begin block 0x467
    prev=[0x44c], succ=[0x47b, 0x494]
    =================================
    0x470: v470 = ADD v441, v43d
    0x472: v472(0x1f) = CONST 
    0x474: v474 = AND v472(0x1f), v441
    0x476: v476 = ISZERO v474
    0x477: v477(0x494) = CONST 
    0x47a: JUMPI v477(0x494), v476

    Begin block 0x47b
    prev=[0x467], succ=[0x494]
    =================================
    0x47d: v47d = SUB v470, v474
    0x47f: v47f = MLOAD v47d
    0x480: v480(0x1) = CONST 
    0x483: v483(0x20) = CONST 
    0x485: v485 = SUB v483(0x20), v474
    0x486: v486(0x100) = CONST 
    0x489: v489 = EXP v486(0x100), v485
    0x48a: v48a = SUB v489, v480(0x1)
    0x48b: v48b = NOT v48a
    0x48c: v48c = AND v48b, v47f
    0x48e: MSTORE v47d, v48c
    0x48f: v48f(0x20) = CONST 
    0x491: v491 = ADD v48f(0x20), v47d
    0x503e: v503e(0x494) = CONST 
    0x505e: JUMP v503e(0x494)

    Begin block 0x494
    prev=[0x467, 0x47b], succ=[]
    =================================
    0x494_0x1: v494_1 = PHI v470, v491
    0x49a: v49a(0x40) = CONST 
    0x49c: v49c = MLOAD v49a(0x40)
    0x49f: v49f = SUB v494_1, v49c
    0x4a1: RETURN v49c, v49f

}

function safeSub(uint256,uint256)() public {
    Begin block 0x4a2
    prev=[], succ=[0x4a9, 0x4ad]
    =================================
    0x4a3: v4a3 = CALLVALUE 
    0x4a4: v4a4 = ISZERO v4a3
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a8: JUMPI v4a5(0x4ad), v4a4

    Begin block 0x4a9
    prev=[0x4a2], succ=[]
    =================================
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: REVERT v4a9(0x0), v4a9(0x0)

    Begin block 0x4ad
    prev=[0x4a2], succ=[0x4cc]
    =================================
    0x4ae: v4ae(0x4cc) = CONST 
    0x4b1: v4b1(0x4) = CONST 
    0x4b5: v4b5 = CALLDATALOAD v4b1(0x4)
    0x4b7: v4b7(0x20) = CONST 
    0x4b9: v4b9(0x24) = ADD v4b7(0x20), v4b1(0x4)
    0x4be: v4be = CALLDATALOAD v4b9(0x24)
    0x4c0: v4c0(0x20) = CONST 
    0x4c2: v4c2(0x44) = ADD v4c0(0x20), v4b9(0x24)
    0x4c8: v4c8(0x11fa) = CONST 
    0x4cb: v4cb_0 = CALLPRIVATE v4c8(0x11fa), v4be, v4b5, v4ae(0x4cc)

    Begin block 0x4cc
    prev=[0x4ad], succ=[]
    =================================
    0x4cd: v4cd(0x40) = CONST 
    0x4cf: v4cf = MLOAD v4cd(0x40)
    0x4d3: MSTORE v4cf, v4cb_0
    0x4d4: v4d4(0x20) = CONST 
    0x4d6: v4d6 = ADD v4d4(0x20), v4cf
    0x4da: v4da(0x40) = CONST 
    0x4dc: v4dc = MLOAD v4da(0x40)
    0x4df: v4df = SUB v4d6, v4dc
    0x4e1: RETURN v4dc, v4df

}

function transfer(address,uint256)() public {
    Begin block 0x4e2
    prev=[], succ=[0x4e9, 0x4ed]
    =================================
    0x4e3: v4e3 = CALLVALUE 
    0x4e4: v4e4 = ISZERO v4e3
    0x4e5: v4e5(0x4ed) = CONST 
    0x4e8: JUMPI v4e5(0x4ed), v4e4

    Begin block 0x4e9
    prev=[0x4e2], succ=[]
    =================================
    0x4e9: v4e9(0x0) = CONST 
    0x4ec: REVERT v4e9(0x0), v4e9(0x0)

    Begin block 0x4ed
    prev=[0x4e2], succ=[0x1216]
    =================================
    0x4ee: v4ee(0x522) = CONST 
    0x4f1: v4f1(0x4) = CONST 
    0x4f5: v4f5 = CALLDATALOAD v4f1(0x4)
    0x4f6: v4f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50b: v50b = AND v4f6(0xffffffffffffffffffffffffffffffffffffffff), v4f5
    0x50d: v50d(0x20) = CONST 
    0x50f: v50f(0x24) = ADD v50d(0x20), v4f1(0x4)
    0x514: v514 = CALLDATALOAD v50f(0x24)
    0x516: v516(0x20) = CONST 
    0x518: v518(0x44) = ADD v516(0x20), v50f(0x24)
    0x51e: v51e(0x1216) = CONST 
    0x521: JUMP v51e(0x1216)

    Begin block 0x1216
    prev=[0x4ed], succ=[0x1261]
    =================================
    0x1217: v1217(0x0) = CONST 
    0x1219: v1219(0x1261) = CONST 
    0x121c: v121c(0x6) = CONST 
    0x121e: v121e(0x0) = CONST 
    0x1220: v1220 = CALLER 
    0x1221: v1221(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1236: v1236 = AND v1221(0xffffffffffffffffffffffffffffffffffffffff), v1220
    0x1237: v1237(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124c: v124c = AND v1237(0xffffffffffffffffffffffffffffffffffffffff), v1236
    0x124e: MSTORE v121e(0x0), v124c
    0x124f: v124f(0x20) = CONST 
    0x1251: v1251(0x20) = ADD v124f(0x20), v121e(0x0)
    0x1254: MSTORE v1251(0x20), v121c(0x6)
    0x1255: v1255(0x20) = CONST 
    0x1257: v1257(0x40) = ADD v1255(0x20), v1251(0x20)
    0x1258: v1258(0x0) = CONST 
    0x125a: v125a = SHA3 v1258(0x0), v1257(0x40)
    0x125b: v125b = SLOAD v125a
    0x125d: v125d(0x11fa) = CONST 
    0x1260: v1260_0 = CALLPRIVATE v125d(0x11fa), v514, v125b, v1219(0x1261)

    Begin block 0x1261
    prev=[0x1216], succ=[0x12ed]
    =================================
    0x1262: v1262(0x6) = CONST 
    0x1264: v1264(0x0) = CONST 
    0x1266: v1266 = CALLER 
    0x1267: v1267(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127c: v127c = AND v1267(0xffffffffffffffffffffffffffffffffffffffff), v1266
    0x127d: v127d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1292: v1292 = AND v127d(0xffffffffffffffffffffffffffffffffffffffff), v127c
    0x1294: MSTORE v1264(0x0), v1292
    0x1295: v1295(0x20) = CONST 
    0x1297: v1297(0x20) = ADD v1295(0x20), v1264(0x0)
    0x129a: MSTORE v1297(0x20), v1262(0x6)
    0x129b: v129b(0x20) = CONST 
    0x129d: v129d(0x40) = ADD v129b(0x20), v1297(0x20)
    0x129e: v129e(0x0) = CONST 
    0x12a0: v12a0 = SHA3 v129e(0x0), v129d(0x40)
    0x12a3: SSTORE v12a0, v1260_0
    0x12a5: v12a5(0x12ed) = CONST 
    0x12a8: v12a8(0x6) = CONST 
    0x12aa: v12aa(0x0) = CONST 
    0x12ad: v12ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c2: v12c2 = AND v12ad(0xffffffffffffffffffffffffffffffffffffffff), v50b
    0x12c3: v12c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d8: v12d8 = AND v12c3(0xffffffffffffffffffffffffffffffffffffffff), v12c2
    0x12da: MSTORE v12aa(0x0), v12d8
    0x12db: v12db(0x20) = CONST 
    0x12dd: v12dd(0x20) = ADD v12db(0x20), v12aa(0x0)
    0x12e0: MSTORE v12dd(0x20), v12a8(0x6)
    0x12e1: v12e1(0x20) = CONST 
    0x12e3: v12e3(0x40) = ADD v12e1(0x20), v12dd(0x20)
    0x12e4: v12e4(0x0) = CONST 
    0x12e6: v12e6 = SHA3 v12e4(0x0), v12e3(0x40)
    0x12e7: v12e7 = SLOAD v12e6
    0x12e9: v12e9(0x1837) = CONST 
    0x12ec: v12ec_0 = CALLPRIVATE v12e9(0x1837), v514, v12e7, v12a5(0x12ed)

    Begin block 0x12ed
    prev=[0x1261], succ=[0x522]
    =================================
    0x12ee: v12ee(0x6) = CONST 
    0x12f0: v12f0(0x0) = CONST 
    0x12f3: v12f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1308: v1308 = AND v12f3(0xffffffffffffffffffffffffffffffffffffffff), v50b
    0x1309: v1309(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131e: v131e = AND v1309(0xffffffffffffffffffffffffffffffffffffffff), v1308
    0x1320: MSTORE v12f0(0x0), v131e
    0x1321: v1321(0x20) = CONST 
    0x1323: v1323(0x20) = ADD v1321(0x20), v12f0(0x0)
    0x1326: MSTORE v1323(0x20), v12ee(0x6)
    0x1327: v1327(0x20) = CONST 
    0x1329: v1329(0x40) = ADD v1327(0x20), v1323(0x20)
    0x132a: v132a(0x0) = CONST 
    0x132c: v132c = SHA3 v132a(0x0), v1329(0x40)
    0x132f: SSTORE v132c, v12ec_0
    0x1332: v1332(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1347: v1347 = AND v1332(0xffffffffffffffffffffffffffffffffffffffff), v50b
    0x1348: v1348 = CALLER 
    0x1349: v1349(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135e: v135e = AND v1349(0xffffffffffffffffffffffffffffffffffffffff), v1348
    0x135f: v135f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1381: v1381(0x40) = CONST 
    0x1383: v1383 = MLOAD v1381(0x40)
    0x1387: MSTORE v1383, v514
    0x1388: v1388(0x20) = CONST 
    0x138a: v138a = ADD v1388(0x20), v1383
    0x138e: v138e(0x40) = CONST 
    0x1390: v1390 = MLOAD v138e(0x40)
    0x1393: v1393 = SUB v138a, v1390
    0x1395: LOG3 v1390, v1393, v135f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v135e, v1347
    0x1396: v1396(0x1) = CONST 
    0x139e: JUMP v4ee(0x522)

    Begin block 0x522
    prev=[0x12ed], succ=[]
    =================================
    0x523: v523(0x40) = CONST 
    0x525: v525 = MLOAD v523(0x40)
    0x528: v528 = ISZERO v1396(0x1)
    0x529: v529 = ISZERO v528
    0x52a: v52a = ISZERO v529
    0x52b: v52b = ISZERO v52a
    0x52d: MSTORE v525, v52b
    0x52e: v52e(0x20) = CONST 
    0x530: v530 = ADD v52e(0x20), v525
    0x534: v534(0x40) = CONST 
    0x536: v536 = MLOAD v534(0x40)
    0x539: v539 = SUB v530, v536
    0x53b: RETURN v536, v539

}

function safeDiv(uint256,uint256)() public {
    Begin block 0x53c
    prev=[], succ=[0x543, 0x547]
    =================================
    0x53d: v53d = CALLVALUE 
    0x53e: v53e = ISZERO v53d
    0x53f: v53f(0x547) = CONST 
    0x542: JUMPI v53f(0x547), v53e

    Begin block 0x543
    prev=[0x53c], succ=[]
    =================================
    0x543: v543(0x0) = CONST 
    0x546: REVERT v543(0x0), v543(0x0)

    Begin block 0x547
    prev=[0x53c], succ=[0x139f]
    =================================
    0x548: v548(0x566) = CONST 
    0x54b: v54b(0x4) = CONST 
    0x54f: v54f = CALLDATALOAD v54b(0x4)
    0x551: v551(0x20) = CONST 
    0x553: v553(0x24) = ADD v551(0x20), v54b(0x4)
    0x558: v558 = CALLDATALOAD v553(0x24)
    0x55a: v55a(0x20) = CONST 
    0x55c: v55c(0x44) = ADD v55a(0x20), v553(0x24)
    0x562: v562(0x139f) = CONST 
    0x565: JUMP v562(0x139f)

    Begin block 0x139f
    prev=[0x547], succ=[0x13ab, 0x13af]
    =================================
    0x13a0: v13a0(0x0) = CONST 
    0x13a4: v13a4 = GT v558, v13a0(0x0)
    0x13a5: v13a5 = ISZERO v13a4
    0x13a6: v13a6 = ISZERO v13a5
    0x13a7: v13a7(0x13af) = CONST 
    0x13aa: JUMPI v13a7(0x13af), v13a6

    Begin block 0x13ab
    prev=[0x139f], succ=[]
    =================================
    0x13ab: v13ab(0x0) = CONST 
    0x13ae: REVERT v13ab(0x0), v13ab(0x0)

    Begin block 0x13af
    prev=[0x139f], succ=[0x13b9, 0x13ba]
    =================================
    0x13b3: v13b3 = ISZERO v558
    0x13b4: v13b4 = ISZERO v13b3
    0x13b5: v13b5(0x13ba) = CONST 
    0x13b8: JUMPI v13b5(0x13ba), v13b4

    Begin block 0x13b9
    prev=[0x13af], succ=[]
    =================================
    0x13b9: THROW 

    Begin block 0x13ba
    prev=[0x13af], succ=[0x566]
    =================================
    0x13bb: v13bb = DIV v54f, v558
    0x13c2: JUMP v548(0x566)

    Begin block 0x566
    prev=[0x13ba], succ=[]
    =================================
    0x567: v567(0x40) = CONST 
    0x569: v569 = MLOAD v567(0x40)
    0x56d: MSTORE v569, v13bb
    0x56e: v56e(0x20) = CONST 
    0x570: v570 = ADD v56e(0x20), v569
    0x574: v574(0x40) = CONST 
    0x576: v576 = MLOAD v574(0x40)
    0x579: v579 = SUB v570, v576
    0x57b: RETURN v576, v579

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x57c
    prev=[], succ=[0x583, 0x587]
    =================================
    0x57d: v57d = CALLVALUE 
    0x57e: v57e = ISZERO v57d
    0x57f: v57f(0x587) = CONST 
    0x582: JUMPI v57f(0x587), v57e

    Begin block 0x583
    prev=[0x57c], succ=[]
    =================================
    0x583: v583(0x0) = CONST 
    0x586: REVERT v583(0x0), v583(0x0)

    Begin block 0x587
    prev=[0x57c], succ=[0x13c3]
    =================================
    0x588: v588(0x5ff) = CONST 
    0x58b: v58b(0x4) = CONST 
    0x58f: v58f = CALLDATALOAD v58b(0x4)
    0x590: v590(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a5: v5a5 = AND v590(0xffffffffffffffffffffffffffffffffffffffff), v58f
    0x5a7: v5a7(0x20) = CONST 
    0x5a9: v5a9(0x24) = ADD v5a7(0x20), v58b(0x4)
    0x5ae: v5ae = CALLDATALOAD v5a9(0x24)
    0x5b0: v5b0(0x20) = CONST 
    0x5b2: v5b2(0x44) = ADD v5b0(0x20), v5a9(0x24)
    0x5b7: v5b7 = CALLDATALOAD v5b2(0x44)
    0x5b9: v5b9(0x20) = CONST 
    0x5bb: v5bb(0x64) = ADD v5b9(0x20), v5b2(0x44)
    0x5be: v5be = ADD v58b(0x4), v5b7
    0x5c0: v5c0 = CALLDATALOAD v5be
    0x5c2: v5c2(0x20) = CONST 
    0x5c4: v5c4 = ADD v5c2(0x20), v5be
    0x5c8: v5c8(0x1f) = CONST 
    0x5ca: v5ca = ADD v5c8(0x1f), v5c0
    0x5cb: v5cb(0x20) = CONST 
    0x5cf: v5cf = DIV v5ca, v5cb(0x20)
    0x5d0: v5d0 = MUL v5cf, v5cb(0x20)
    0x5d1: v5d1(0x20) = CONST 
    0x5d3: v5d3 = ADD v5d1(0x20), v5d0
    0x5d4: v5d4(0x40) = CONST 
    0x5d6: v5d6 = MLOAD v5d4(0x40)
    0x5d9: v5d9 = ADD v5d6, v5d3
    0x5da: v5da(0x40) = CONST 
    0x5dc: MSTORE v5da(0x40), v5d9
    0x5e4: MSTORE v5d6, v5c0
    0x5e5: v5e5(0x20) = CONST 
    0x5e7: v5e7 = ADD v5e5(0x20), v5d6
    0x5ed: CALLDATACOPY v5e7, v5c4, v5c0
    0x5ef: v5ef = ADD v5e7, v5c0
    0x5fb: v5fb(0x13c3) = CONST 
    0x5fe: JUMP v5fb(0x13c3)

    Begin block 0x13c3
    prev=[0x587], succ=[0x1585]
    =================================
    0x13c4: v13c4(0x0) = CONST 
    0x13c7: v13c7(0x7) = CONST 
    0x13c9: v13c9(0x0) = CONST 
    0x13cb: v13cb = CALLER 
    0x13cc: v13cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e1: v13e1 = AND v13cc(0xffffffffffffffffffffffffffffffffffffffff), v13cb
    0x13e2: v13e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f7: v13f7 = AND v13e2(0xffffffffffffffffffffffffffffffffffffffff), v13e1
    0x13f9: MSTORE v13c9(0x0), v13f7
    0x13fa: v13fa(0x20) = CONST 
    0x13fc: v13fc(0x20) = ADD v13fa(0x20), v13c9(0x0)
    0x13ff: MSTORE v13fc(0x20), v13c7(0x7)
    0x1400: v1400(0x20) = CONST 
    0x1402: v1402(0x40) = ADD v1400(0x20), v13fc(0x20)
    0x1403: v1403(0x0) = CONST 
    0x1405: v1405 = SHA3 v1403(0x0), v1402(0x40)
    0x1406: v1406(0x0) = CONST 
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v5a5
    0x141f: v141f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1434: v1434 = AND v141f(0xffffffffffffffffffffffffffffffffffffffff), v141e
    0x1436: MSTORE v1406(0x0), v1434
    0x1437: v1437(0x20) = CONST 
    0x1439: v1439(0x20) = ADD v1437(0x20), v1406(0x0)
    0x143c: MSTORE v1439(0x20), v1405
    0x143d: v143d(0x20) = CONST 
    0x143f: v143f(0x40) = ADD v143d(0x20), v1439(0x20)
    0x1440: v1440(0x0) = CONST 
    0x1442: v1442 = SHA3 v1440(0x0), v143f(0x40)
    0x1445: SSTORE v1442, v5ae
    0x1448: v1448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145d: v145d = AND v1448(0xffffffffffffffffffffffffffffffffffffffff), v5a5
    0x145e: v145e = CALLER 
    0x145f: v145f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1474: v1474 = AND v145f(0xffffffffffffffffffffffffffffffffffffffff), v145e
    0x1475: v1475(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1497: v1497(0x40) = CONST 
    0x1499: v1499 = MLOAD v1497(0x40)
    0x149d: MSTORE v1499, v5ae
    0x149e: v149e(0x20) = CONST 
    0x14a0: v14a0 = ADD v149e(0x20), v1499
    0x14a4: v14a4(0x40) = CONST 
    0x14a6: v14a6 = MLOAD v14a4(0x40)
    0x14a9: v14a9 = SUB v14a0, v14a6
    0x14ab: LOG3 v14a6, v14a9, v1475(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1474, v145d
    0x14ad: v14ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c2: v14c2 = AND v14ad(0xffffffffffffffffffffffffffffffffffffffff), v5a5
    0x14c3: v14c3(0x8f4ffcb1) = CONST 
    0x14c8: v14c8 = CALLER 
    0x14ca: v14ca = ADDRESS 
    0x14cc: v14cc(0x40) = CONST 
    0x14ce: v14ce = MLOAD v14cc(0x40)
    0x14d0: v14d0(0xffffffff) = CONST 
    0x14d5: v14d5(0x8f4ffcb1) = AND v14d0(0xffffffff), v14c3(0x8f4ffcb1)
    0x14d6: v14d6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x14f4: v14f4(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v14d6(0x100000000000000000000000000000000000000000000000000000000), v14d5(0x8f4ffcb1)
    0x14f6: MSTORE v14ce, v14f4(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x14f7: v14f7(0x4) = CONST 
    0x14f9: v14f9 = ADD v14f7(0x4), v14ce
    0x14fc: v14fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1511: v1511 = AND v14fc(0xffffffffffffffffffffffffffffffffffffffff), v14c8
    0x1512: v1512(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1527: v1527 = AND v1512(0xffffffffffffffffffffffffffffffffffffffff), v1511
    0x1529: MSTORE v14f9, v1527
    0x152a: v152a(0x20) = CONST 
    0x152c: v152c = ADD v152a(0x20), v14f9
    0x152f: MSTORE v152c, v5ae
    0x1530: v1530(0x20) = CONST 
    0x1532: v1532 = ADD v1530(0x20), v152c
    0x1534: v1534(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1549: v1549 = AND v1534(0xffffffffffffffffffffffffffffffffffffffff), v14ca
    0x154a: v154a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x155f: v155f = AND v154a(0xffffffffffffffffffffffffffffffffffffffff), v1549
    0x1561: MSTORE v1532, v155f
    0x1562: v1562(0x20) = CONST 
    0x1564: v1564 = ADD v1562(0x20), v1532
    0x1566: v1566(0x20) = CONST 
    0x1568: v1568 = ADD v1566(0x20), v1564
    0x156b: v156b = SUB v1568, v14f9
    0x156d: MSTORE v1564, v156b
    0x1571: v1571 = MLOAD v5d6
    0x1573: MSTORE v1568, v1571
    0x1574: v1574(0x20) = CONST 
    0x1576: v1576 = ADD v1574(0x20), v1568
    0x157a: v157a = MLOAD v5d6
    0x157c: v157c(0x20) = CONST 
    0x157e: v157e = ADD v157c(0x20), v5d6
    0x1583: v1583(0x0) = CONST 
    0x823e: v823e(0x1585) = CONST 
    0x825e: JUMP v823e(0x1585)

    Begin block 0x1585
    prev=[0x13c3, 0x158e], succ=[0x158e, 0x15a0]
    =================================
    0x1585_0x0: v1585_0 = PHI v1583(0x0), v1599
    0x1588: v1588 = LT v1585_0, v157a
    0x1589: v1589 = ISZERO v1588
    0x158a: v158a(0x15a0) = CONST 
    0x158d: JUMPI v158a(0x15a0), v1589

    Begin block 0x158e
    prev=[0x1585], succ=[0x1585]
    =================================
    0x158e_0x0: v158e_0 = PHI v1583(0x0), v1599
    0x1590: v1590 = ADD v157e, v158e_0
    0x1591: v1591 = MLOAD v1590
    0x1594: v1594 = ADD v1576, v158e_0
    0x1595: MSTORE v1594, v1591
    0x1596: v1596(0x20) = CONST 
    0x1599: v1599 = ADD v158e_0, v1596(0x20)
    0x159c: v159c(0x1585) = CONST 
    0x159f: JUMP v159c(0x1585)

    Begin block 0x15a0
    prev=[0x1585], succ=[0x15b4, 0x15cd]
    =================================
    0x15a9: v15a9 = ADD v157a, v1576
    0x15ab: v15ab(0x1f) = CONST 
    0x15ad: v15ad = AND v15ab(0x1f), v157a
    0x15af: v15af = ISZERO v15ad
    0x15b0: v15b0(0x15cd) = CONST 
    0x15b3: JUMPI v15b0(0x15cd), v15af

    Begin block 0x15b4
    prev=[0x15a0], succ=[0x15cd]
    =================================
    0x15b6: v15b6 = SUB v15a9, v15ad
    0x15b8: v15b8 = MLOAD v15b6
    0x15b9: v15b9(0x1) = CONST 
    0x15bc: v15bc(0x20) = CONST 
    0x15be: v15be = SUB v15bc(0x20), v15ad
    0x15bf: v15bf(0x100) = CONST 
    0x15c2: v15c2 = EXP v15bf(0x100), v15be
    0x15c3: v15c3 = SUB v15c2, v15b9(0x1)
    0x15c4: v15c4 = NOT v15c3
    0x15c5: v15c5 = AND v15c4, v15b8
    0x15c7: MSTORE v15b6, v15c5
    0x15c8: v15c8(0x20) = CONST 
    0x15ca: v15ca = ADD v15c8(0x20), v15b6
    0x8c3e: v8c3e(0x15cd) = CONST 
    0x8c5e: JUMP v8c3e(0x15cd)

    Begin block 0x15cd
    prev=[0x15a0, 0x15b4], succ=[0x15ea, 0x15ee]
    =================================
    0x15cd_0x1: v15cd_1 = PHI v15a9, v15ca
    0x15d6: v15d6(0x0) = CONST 
    0x15d8: v15d8(0x40) = CONST 
    0x15da: v15da = MLOAD v15d8(0x40)
    0x15dd: v15dd = SUB v15cd_1, v15da
    0x15df: v15df(0x0) = CONST 
    0x15e3: v15e3 = EXTCODESIZE v14c2
    0x15e4: v15e4 = ISZERO v15e3
    0x15e5: v15e5 = ISZERO v15e4
    0x15e6: v15e6(0x15ee) = CONST 
    0x15e9: JUMPI v15e6(0x15ee), v15e5

    Begin block 0x15ea
    prev=[0x15cd], succ=[]
    =================================
    0x15ea: v15ea(0x0) = CONST 
    0x15ed: REVERT v15ea(0x0), v15ea(0x0)

    Begin block 0x15ee
    prev=[0x15cd], succ=[0x15fb, 0x15ff]
    =================================
    0x15ef: v15ef(0x2c6) = CONST 
    0x15f2: v15f2 = GAS 
    0x15f3: v15f3 = SUB v15f2, v15ef(0x2c6)
    0x15f4: v15f4 = CALL v15f3, v14c2, v15df(0x0), v15da, v15dd, v15da, v15d6(0x0)
    0x15f5: v15f5 = ISZERO v15f4
    0x15f6: v15f6 = ISZERO v15f5
    0x15f7: v15f7(0x15ff) = CONST 
    0x15fa: JUMPI v15f7(0x15ff), v15f6

    Begin block 0x15fb
    prev=[0x15ee], succ=[]
    =================================
    0x15fb: v15fb(0x0) = CONST 
    0x15fe: REVERT v15fb(0x0), v15fb(0x0)

    Begin block 0x15ff
    prev=[0x15ee], succ=[0x5ff]
    =================================
    0x1603: v1603(0x1) = CONST 
    0x160c: JUMP v588(0x5ff)

    Begin block 0x5ff
    prev=[0x15ff], succ=[]
    =================================
    0x600: v600(0x40) = CONST 
    0x602: v602 = MLOAD v600(0x40)
    0x605: v605 = ISZERO v1603(0x1)
    0x606: v606 = ISZERO v605
    0x607: v607 = ISZERO v606
    0x608: v608 = ISZERO v607
    0x60a: MSTORE v602, v608
    0x60b: v60b(0x20) = CONST 
    0x60d: v60d = ADD v60b(0x20), v602
    0x611: v611(0x40) = CONST 
    0x613: v613 = MLOAD v611(0x40)
    0x616: v616 = SUB v60d, v613
    0x618: RETURN v613, v616

}

function safeMul(uint256,uint256)() public {
    Begin block 0x619
    prev=[], succ=[0x620, 0x624]
    =================================
    0x61a: v61a = CALLVALUE 
    0x61b: v61b = ISZERO v61a
    0x61c: v61c(0x624) = CONST 
    0x61f: JUMPI v61c(0x624), v61b

    Begin block 0x620
    prev=[0x619], succ=[]
    =================================
    0x620: v620(0x0) = CONST 
    0x623: REVERT v620(0x0), v620(0x0)

    Begin block 0x624
    prev=[0x619], succ=[0x643]
    =================================
    0x625: v625(0x643) = CONST 
    0x628: v628(0x4) = CONST 
    0x62c: v62c = CALLDATALOAD v628(0x4)
    0x62e: v62e(0x20) = CONST 
    0x630: v630(0x24) = ADD v62e(0x20), v628(0x4)
    0x635: v635 = CALLDATALOAD v630(0x24)
    0x637: v637(0x20) = CONST 
    0x639: v639(0x44) = ADD v637(0x20), v630(0x24)
    0x63f: v63f(0x160d) = CONST 
    0x642: v642_0 = CALLPRIVATE v63f(0x160d), v635, v62c, v625(0x643)

    Begin block 0x643
    prev=[0x624], succ=[]
    =================================
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x64a: MSTORE v646, v642_0
    0x64b: v64b(0x20) = CONST 
    0x64d: v64d = ADD v64b(0x20), v646
    0x651: v651(0x40) = CONST 
    0x653: v653 = MLOAD v651(0x40)
    0x656: v656 = SUB v64d, v653
    0x658: RETURN v653, v656

}

function newOwner()() public {
    Begin block 0x659
    prev=[], succ=[0x660, 0x664]
    =================================
    0x65a: v65a = CALLVALUE 
    0x65b: v65b = ISZERO v65a
    0x65c: v65c(0x664) = CONST 
    0x65f: JUMPI v65c(0x664), v65b

    Begin block 0x660
    prev=[0x659], succ=[]
    =================================
    0x660: v660(0x0) = CONST 
    0x663: REVERT v660(0x0), v660(0x0)

    Begin block 0x664
    prev=[0x659], succ=[0x163e]
    =================================
    0x665: v665(0x66c) = CONST 
    0x668: v668(0x163e) = CONST 
    0x66b: JUMP v668(0x163e)

    Begin block 0x163e
    prev=[0x664], succ=[0x66c]
    =================================
    0x163f: v163f(0x1) = CONST 
    0x1641: v1641(0x0) = CONST 
    0x1644: v1644 = SLOAD v163f(0x1)
    0x1646: v1646(0x100) = CONST 
    0x1649: v1649(0x1) = EXP v1646(0x100), v1641(0x0)
    0x164b: v164b = DIV v1644, v1649(0x1)
    0x164c: v164c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1661: v1661 = AND v164c(0xffffffffffffffffffffffffffffffffffffffff), v164b
    0x1663: JUMP v665(0x66c)

    Begin block 0x66c
    prev=[0x163e], succ=[]
    =================================
    0x66d: v66d(0x40) = CONST 
    0x66f: v66f = MLOAD v66d(0x40)
    0x672: v672(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x687: v687 = AND v672(0xffffffffffffffffffffffffffffffffffffffff), v1661
    0x688: v688(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69d: v69d = AND v688(0xffffffffffffffffffffffffffffffffffffffff), v687
    0x69f: MSTORE v66f, v69d
    0x6a0: v6a0(0x20) = CONST 
    0x6a2: v6a2 = ADD v6a0(0x20), v66f
    0x6a6: v6a6(0x40) = CONST 
    0x6a8: v6a8 = MLOAD v6a6(0x40)
    0x6ab: v6ab = SUB v6a2, v6a8
    0x6ad: RETURN v6a8, v6ab

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x6ae
    prev=[], succ=[0x6b5, 0x6b9]
    =================================
    0x6af: v6af = CALLVALUE 
    0x6b0: v6b0 = ISZERO v6af
    0x6b1: v6b1(0x6b9) = CONST 
    0x6b4: JUMPI v6b1(0x6b9), v6b0

    Begin block 0x6b5
    prev=[0x6ae], succ=[]
    =================================
    0x6b5: v6b5(0x0) = CONST 
    0x6b8: REVERT v6b5(0x0), v6b5(0x0)

    Begin block 0x6b9
    prev=[0x6ae], succ=[0x1664]
    =================================
    0x6ba: v6ba(0x6ee) = CONST 
    0x6bd: v6bd(0x4) = CONST 
    0x6c1: v6c1 = CALLDATALOAD v6bd(0x4)
    0x6c2: v6c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d7: v6d7 = AND v6c2(0xffffffffffffffffffffffffffffffffffffffff), v6c1
    0x6d9: v6d9(0x20) = CONST 
    0x6db: v6db(0x24) = ADD v6d9(0x20), v6bd(0x4)
    0x6e0: v6e0 = CALLDATALOAD v6db(0x24)
    0x6e2: v6e2(0x20) = CONST 
    0x6e4: v6e4(0x44) = ADD v6e2(0x20), v6db(0x24)
    0x6ea: v6ea(0x1664) = CONST 
    0x6ed: JUMP v6ea(0x1664)

    Begin block 0x1664
    prev=[0x6b9], succ=[0x16bd, 0x16c1]
    =================================
    0x1665: v1665(0x0) = CONST 
    0x1668: v1668(0x0) = CONST 
    0x166b: v166b = SLOAD v1665(0x0)
    0x166d: v166d(0x100) = CONST 
    0x1670: v1670(0x1) = EXP v166d(0x100), v1668(0x0)
    0x1672: v1672 = DIV v166b, v1670(0x1)
    0x1673: v1673(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1688: v1688 = AND v1673(0xffffffffffffffffffffffffffffffffffffffff), v1672
    0x1689: v1689(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x169e: v169e = AND v1689(0xffffffffffffffffffffffffffffffffffffffff), v1688
    0x169f: v169f = CALLER 
    0x16a0: v16a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b5: v16b5 = AND v16a0(0xffffffffffffffffffffffffffffffffffffffff), v169f
    0x16b6: v16b6 = EQ v16b5, v169e
    0x16b7: v16b7 = ISZERO v16b6
    0x16b8: v16b8 = ISZERO v16b7
    0x16b9: v16b9(0x16c1) = CONST 
    0x16bc: JUMPI v16b9(0x16c1), v16b8

    Begin block 0x16bd
    prev=[0x1664], succ=[]
    =================================
    0x16bd: v16bd(0x0) = CONST 
    0x16c0: REVERT v16bd(0x0), v16bd(0x0)

    Begin block 0x16c1
    prev=[0x1664], succ=[0x1789, 0x178d]
    =================================
    0x16c3: v16c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d8: v16d8 = AND v16c3(0xffffffffffffffffffffffffffffffffffffffff), v6d7
    0x16d9: v16d9(0xa9059cbb) = CONST 
    0x16de: v16de(0x0) = CONST 
    0x16e2: v16e2 = SLOAD v16de(0x0)
    0x16e4: v16e4(0x100) = CONST 
    0x16e7: v16e7(0x1) = EXP v16e4(0x100), v16de(0x0)
    0x16e9: v16e9 = DIV v16e2, v16e7(0x1)
    0x16ea: v16ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ff: v16ff = AND v16ea(0xffffffffffffffffffffffffffffffffffffffff), v16e9
    0x1701: v1701(0x0) = CONST 
    0x1703: v1703(0x40) = CONST 
    0x1705: v1705 = MLOAD v1703(0x40)
    0x1706: v1706(0x20) = CONST 
    0x1708: v1708 = ADD v1706(0x20), v1705
    0x1709: MSTORE v1708, v1701(0x0)
    0x170a: v170a(0x40) = CONST 
    0x170c: v170c = MLOAD v170a(0x40)
    0x170e: v170e(0xffffffff) = CONST 
    0x1713: v1713(0xa9059cbb) = AND v170e(0xffffffff), v16d9(0xa9059cbb)
    0x1714: v1714(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1732: v1732(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1714(0x100000000000000000000000000000000000000000000000000000000), v1713(0xa9059cbb)
    0x1734: MSTORE v170c, v1732(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1735: v1735(0x4) = CONST 
    0x1737: v1737 = ADD v1735(0x4), v170c
    0x173a: v173a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174f: v174f = AND v173a(0xffffffffffffffffffffffffffffffffffffffff), v16ff
    0x1750: v1750(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1765: v1765 = AND v1750(0xffffffffffffffffffffffffffffffffffffffff), v174f
    0x1767: MSTORE v1737, v1765
    0x1768: v1768(0x20) = CONST 
    0x176a: v176a = ADD v1768(0x20), v1737
    0x176d: MSTORE v176a, v6e0
    0x176e: v176e(0x20) = CONST 
    0x1770: v1770 = ADD v176e(0x20), v176a
    0x1775: v1775(0x20) = CONST 
    0x1777: v1777(0x40) = CONST 
    0x1779: v1779 = MLOAD v1777(0x40)
    0x177c: v177c = SUB v1770, v1779
    0x177e: v177e(0x0) = CONST 
    0x1782: v1782 = EXTCODESIZE v16d8
    0x1783: v1783 = ISZERO v1782
    0x1784: v1784 = ISZERO v1783
    0x1785: v1785(0x178d) = CONST 
    0x1788: JUMPI v1785(0x178d), v1784

    Begin block 0x1789
    prev=[0x16c1], succ=[]
    =================================
    0x1789: v1789(0x0) = CONST 
    0x178c: REVERT v1789(0x0), v1789(0x0)

    Begin block 0x178d
    prev=[0x16c1], succ=[0x179a, 0x179e]
    =================================
    0x178e: v178e(0x2c6) = CONST 
    0x1791: v1791 = GAS 
    0x1792: v1792 = SUB v1791, v178e(0x2c6)
    0x1793: v1793 = CALL v1792, v16d8, v177e(0x0), v1779, v177c, v1779, v1775(0x20)
    0x1794: v1794 = ISZERO v1793
    0x1795: v1795 = ISZERO v1794
    0x1796: v1796(0x179e) = CONST 
    0x1799: JUMPI v1796(0x179e), v1795

    Begin block 0x179a
    prev=[0x178d], succ=[]
    =================================
    0x179a: v179a(0x0) = CONST 
    0x179d: REVERT v179a(0x0), v179a(0x0)

    Begin block 0x179e
    prev=[0x178d], succ=[0x6ee]
    =================================
    0x17a2: v17a2(0x40) = CONST 
    0x17a4: v17a4 = MLOAD v17a2(0x40)
    0x17a6: v17a6 = MLOAD v17a4
    0x17af: JUMP v6ba(0x6ee)

    Begin block 0x6ee
    prev=[0x179e], succ=[]
    =================================
    0x6ef: v6ef(0x40) = CONST 
    0x6f1: v6f1 = MLOAD v6ef(0x40)
    0x6f4: v6f4 = ISZERO v17a6
    0x6f5: v6f5 = ISZERO v6f4
    0x6f6: v6f6 = ISZERO v6f5
    0x6f7: v6f7 = ISZERO v6f6
    0x6f9: MSTORE v6f1, v6f7
    0x6fa: v6fa(0x20) = CONST 
    0x6fc: v6fc = ADD v6fa(0x20), v6f1
    0x700: v700(0x40) = CONST 
    0x702: v702 = MLOAD v700(0x40)
    0x705: v705 = SUB v6fc, v702
    0x707: RETURN v702, v705

}

function allowance(address,address)() public {
    Begin block 0x708
    prev=[], succ=[0x70f, 0x713]
    =================================
    0x709: v709 = CALLVALUE 
    0x70a: v70a = ISZERO v709
    0x70b: v70b(0x713) = CONST 
    0x70e: JUMPI v70b(0x713), v70a

    Begin block 0x70f
    prev=[0x708], succ=[]
    =================================
    0x70f: v70f(0x0) = CONST 
    0x712: REVERT v70f(0x0), v70f(0x0)

    Begin block 0x713
    prev=[0x708], succ=[0x17b0]
    =================================
    0x714: v714(0x75e) = CONST 
    0x717: v717(0x4) = CONST 
    0x71b: v71b = CALLDATALOAD v717(0x4)
    0x71c: v71c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x731: v731 = AND v71c(0xffffffffffffffffffffffffffffffffffffffff), v71b
    0x733: v733(0x20) = CONST 
    0x735: v735(0x24) = ADD v733(0x20), v717(0x4)
    0x73a: v73a = CALLDATALOAD v735(0x24)
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x750: v750 = AND v73b(0xffffffffffffffffffffffffffffffffffffffff), v73a
    0x752: v752(0x20) = CONST 
    0x754: v754(0x44) = ADD v752(0x20), v735(0x24)
    0x75a: v75a(0x17b0) = CONST 
    0x75d: JUMP v75a(0x17b0)

    Begin block 0x17b0
    prev=[0x713], succ=[0x75e]
    =================================
    0x17b1: v17b1(0x0) = CONST 
    0x17b3: v17b3(0x7) = CONST 
    0x17b5: v17b5(0x0) = CONST 
    0x17b8: v17b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17cd: v17cd = AND v17b8(0xffffffffffffffffffffffffffffffffffffffff), v731
    0x17ce: v17ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17e3: v17e3 = AND v17ce(0xffffffffffffffffffffffffffffffffffffffff), v17cd
    0x17e5: MSTORE v17b5(0x0), v17e3
    0x17e6: v17e6(0x20) = CONST 
    0x17e8: v17e8(0x20) = ADD v17e6(0x20), v17b5(0x0)
    0x17eb: MSTORE v17e8(0x20), v17b3(0x7)
    0x17ec: v17ec(0x20) = CONST 
    0x17ee: v17ee(0x40) = ADD v17ec(0x20), v17e8(0x20)
    0x17ef: v17ef(0x0) = CONST 
    0x17f1: v17f1 = SHA3 v17ef(0x0), v17ee(0x40)
    0x17f2: v17f2(0x0) = CONST 
    0x17f5: v17f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180a: v180a = AND v17f5(0xffffffffffffffffffffffffffffffffffffffff), v750
    0x180b: v180b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1820: v1820 = AND v180b(0xffffffffffffffffffffffffffffffffffffffff), v180a
    0x1822: MSTORE v17f2(0x0), v1820
    0x1823: v1823(0x20) = CONST 
    0x1825: v1825(0x20) = ADD v1823(0x20), v17f2(0x0)
    0x1828: MSTORE v1825(0x20), v17f1
    0x1829: v1829(0x20) = CONST 
    0x182b: v182b(0x40) = ADD v1829(0x20), v1825(0x20)
    0x182c: v182c(0x0) = CONST 
    0x182e: v182e = SHA3 v182c(0x0), v182b(0x40)
    0x182f: v182f = SLOAD v182e
    0x1836: JUMP v714(0x75e)

    Begin block 0x75e
    prev=[0x17b0], succ=[]
    =================================
    0x75f: v75f(0x40) = CONST 
    0x761: v761 = MLOAD v75f(0x40)
    0x765: MSTORE v761, v182f
    0x766: v766(0x20) = CONST 
    0x768: v768 = ADD v766(0x20), v761
    0x76c: v76c(0x40) = CONST 
    0x76e: v76e = MLOAD v76c(0x40)
    0x771: v771 = SUB v768, v76e
    0x773: RETURN v76e, v771

}

function safeAdd(uint256,uint256)() public {
    Begin block 0x774
    prev=[], succ=[0x77b, 0x77f]
    =================================
    0x775: v775 = CALLVALUE 
    0x776: v776 = ISZERO v775
    0x777: v777(0x77f) = CONST 
    0x77a: JUMPI v777(0x77f), v776

    Begin block 0x77b
    prev=[0x774], succ=[]
    =================================
    0x77b: v77b(0x0) = CONST 
    0x77e: REVERT v77b(0x0), v77b(0x0)

    Begin block 0x77f
    prev=[0x774], succ=[0x79e]
    =================================
    0x780: v780(0x79e) = CONST 
    0x783: v783(0x4) = CONST 
    0x787: v787 = CALLDATALOAD v783(0x4)
    0x789: v789(0x20) = CONST 
    0x78b: v78b(0x24) = ADD v789(0x20), v783(0x4)
    0x790: v790 = CALLDATALOAD v78b(0x24)
    0x792: v792(0x20) = CONST 
    0x794: v794(0x44) = ADD v792(0x20), v78b(0x24)
    0x79a: v79a(0x1837) = CONST 
    0x79d: v79d_0 = CALLPRIVATE v79a(0x1837), v790, v787, v780(0x79e)

    Begin block 0x79e
    prev=[0x77f], succ=[]
    =================================
    0x79f: v79f(0x40) = CONST 
    0x7a1: v7a1 = MLOAD v79f(0x40)
    0x7a5: MSTORE v7a1, v79d_0
    0x7a6: v7a6(0x20) = CONST 
    0x7a8: v7a8 = ADD v7a6(0x20), v7a1
    0x7ac: v7ac(0x40) = CONST 
    0x7ae: v7ae = MLOAD v7ac(0x40)
    0x7b1: v7b1 = SUB v7a8, v7ae
    0x7b3: RETURN v7ae, v7b1

}

function transferOwnership(address)() public {
    Begin block 0x7b4
    prev=[], succ=[0x7bb, 0x7bf]
    =================================
    0x7b5: v7b5 = CALLVALUE 
    0x7b6: v7b6 = ISZERO v7b5
    0x7b7: v7b7(0x7bf) = CONST 
    0x7ba: JUMPI v7b7(0x7bf), v7b6

    Begin block 0x7bb
    prev=[0x7b4], succ=[]
    =================================
    0x7bb: v7bb(0x0) = CONST 
    0x7be: REVERT v7bb(0x0), v7bb(0x0)

    Begin block 0x7bf
    prev=[0x7b4], succ=[0x1853]
    =================================
    0x7c0: v7c0(0x7eb) = CONST 
    0x7c3: v7c3(0x4) = CONST 
    0x7c7: v7c7 = CALLDATALOAD v7c3(0x4)
    0x7c8: v7c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7dd: v7dd = AND v7c8(0xffffffffffffffffffffffffffffffffffffffff), v7c7
    0x7df: v7df(0x20) = CONST 
    0x7e1: v7e1(0x24) = ADD v7df(0x20), v7c3(0x4)
    0x7e7: v7e7(0x1853) = CONST 
    0x7ea: JUMP v7e7(0x1853)

    Begin block 0x1853
    prev=[0x7bf], succ=[0x18aa, 0x18ae]
    =================================
    0x1854: v1854(0x0) = CONST 
    0x1858: v1858 = SLOAD v1854(0x0)
    0x185a: v185a(0x100) = CONST 
    0x185d: v185d(0x1) = EXP v185a(0x100), v1854(0x0)
    0x185f: v185f = DIV v1858, v185d(0x1)
    0x1860: v1860(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1875: v1875 = AND v1860(0xffffffffffffffffffffffffffffffffffffffff), v185f
    0x1876: v1876(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188b: v188b = AND v1876(0xffffffffffffffffffffffffffffffffffffffff), v1875
    0x188c: v188c = CALLER 
    0x188d: v188d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a2: v18a2 = AND v188d(0xffffffffffffffffffffffffffffffffffffffff), v188c
    0x18a3: v18a3 = EQ v18a2, v188b
    0x18a4: v18a4 = ISZERO v18a3
    0x18a5: v18a5 = ISZERO v18a4
    0x18a6: v18a6(0x18ae) = CONST 
    0x18a9: JUMPI v18a6(0x18ae), v18a5

    Begin block 0x18aa
    prev=[0x1853], succ=[]
    =================================
    0x18aa: v18aa(0x0) = CONST 
    0x18ad: REVERT v18aa(0x0), v18aa(0x0)

    Begin block 0x18ae
    prev=[0x1853], succ=[0x7eb]
    =================================
    0x18b0: v18b0(0x1) = CONST 
    0x18b2: v18b2(0x0) = CONST 
    0x18b4: v18b4(0x100) = CONST 
    0x18b7: v18b7(0x1) = EXP v18b4(0x100), v18b2(0x0)
    0x18b9: v18b9 = SLOAD v18b0(0x1)
    0x18bb: v18bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d0: v18d0(0xffffffffffffffffffffffffffffffffffffffff) = MUL v18bb(0xffffffffffffffffffffffffffffffffffffffff), v18b7(0x1)
    0x18d1: v18d1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v18d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x18d2: v18d2 = AND v18d1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v18b9
    0x18d5: v18d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ea: v18ea = AND v18d5(0xffffffffffffffffffffffffffffffffffffffff), v7dd
    0x18eb: v18eb = MUL v18ea, v18b7(0x1)
    0x18ec: v18ec = OR v18eb, v18d2
    0x18ee: SSTORE v18b0(0x1), v18ec
    0x18f1: JUMP v7c0(0x7eb)

    Begin block 0x7eb
    prev=[0x18ae], succ=[]
    =================================
    0x7ec: STOP 

}

function 0x7ed(v7edarg0) private {
    Begin block 0x7ed
    prev=[], succ=[0x83d, 0x12cdc]
    =================================
    0x7ee: v7ee(0x3) = CONST 
    0x7f1: v7f1 = SLOAD v7ee(0x3)
    0x7f2: v7f2(0x1) = CONST 
    0x7f5: v7f5(0x1) = CONST 
    0x7f7: v7f7 = AND v7f5(0x1), v7f1
    0x7f8: v7f8 = ISZERO v7f7
    0x7f9: v7f9(0x100) = CONST 
    0x7fc: v7fc = MUL v7f9(0x100), v7f8
    0x7fd: v7fd = SUB v7fc, v7f2(0x1)
    0x7fe: v7fe = AND v7fd, v7f1
    0x7ff: v7ff(0x2) = CONST 
    0x802: v802 = DIV v7fe, v7ff(0x2)
    0x804: v804(0x1f) = CONST 
    0x806: v806 = ADD v804(0x1f), v802
    0x807: v807(0x20) = CONST 
    0x80b: v80b = DIV v806, v807(0x20)
    0x80c: v80c = MUL v80b, v807(0x20)
    0x80d: v80d(0x20) = CONST 
    0x80f: v80f = ADD v80d(0x20), v80c
    0x810: v810(0x40) = CONST 
    0x812: v812 = MLOAD v810(0x40)
    0x815: v815 = ADD v812, v80f
    0x816: v816(0x40) = CONST 
    0x818: MSTORE v816(0x40), v815
    0x81f: MSTORE v812, v802
    0x820: v820(0x20) = CONST 
    0x822: v822 = ADD v820(0x20), v812
    0x825: v825 = SLOAD v7ee(0x3)
    0x826: v826(0x1) = CONST 
    0x829: v829(0x1) = CONST 
    0x82b: v82b = AND v829(0x1), v825
    0x82c: v82c = ISZERO v82b
    0x82d: v82d(0x100) = CONST 
    0x830: v830 = MUL v82d(0x100), v82c
    0x831: v831 = SUB v830, v826(0x1)
    0x832: v832 = AND v831, v825
    0x833: v833(0x2) = CONST 
    0x836: v836 = DIV v832, v833(0x2)
    0x838: v838 = ISZERO v836
    0x839: v839(0x12cdc) = CONST 
    0x83c: JUMPI v839(0x12cdc), v838

    Begin block 0x83d
    prev=[0x7ed], succ=[0x845, 0x858]
    =================================
    0x83e: v83e(0x1f) = CONST 
    0x840: v840 = LT v83e(0x1f), v836
    0x841: v841(0x858) = CONST 
    0x844: JUMPI v841(0x858), v840

    Begin block 0x845
    prev=[0x83d], succ=[0x12d03]
    =================================
    0x845: v845(0x100) = CONST 
    0x84a: v84a = SLOAD v7ee(0x3)
    0x84b: v84b = DIV v84a, v845(0x100)
    0x84c: v84c = MUL v84b, v845(0x100)
    0x84e: MSTORE v822, v84c
    0x850: v850(0x20) = CONST 
    0x852: v852 = ADD v850(0x20), v822
    0x854: v854(0x12d03) = CONST 
    0x857: JUMP v854(0x12d03)

    Begin block 0x12d03
    prev=[0x845], succ=[]
    =================================
    0x12d0a: RETURNPRIVATE v7edarg0, v812, v7edarg0

    Begin block 0x858
    prev=[0x83d], succ=[0x866]
    =================================
    0x85a: v85a = ADD v822, v836
    0x85d: v85d(0x0) = CONST 
    0x85f: MSTORE v85d(0x0), v7ee(0x3)
    0x860: v860(0x20) = CONST 
    0x862: v862(0x0) = CONST 
    0x864: v864 = SHA3 v862(0x0), v860(0x20)
    0x5a3e: v5a3e(0x866) = CONST 
    0x5a5e: JUMP v5a3e(0x866)

    Begin block 0x866
    prev=[0x858, 0x866], succ=[0x866, 0x87a]
    =================================
    0x866_0x0: v866_0 = PHI v822, v872
    0x866_0x1: v866_1 = PHI v864, v86e
    0x868: v868 = SLOAD v866_1
    0x86a: MSTORE v866_0, v868
    0x86c: v86c(0x1) = CONST 
    0x86e: v86e = ADD v86c(0x1), v866_1
    0x870: v870(0x20) = CONST 
    0x872: v872 = ADD v870(0x20), v866_0
    0x875: v875 = GT v85a, v872
    0x876: v876(0x866) = CONST 
    0x879: JUMPI v876(0x866), v875

    Begin block 0x87a
    prev=[0x866], succ=[0x12d78]
    =================================
    0x87c: v87c = SUB v872, v85a
    0x87d: v87d(0x1f) = CONST 
    0x87f: v87f = AND v87d(0x1f), v87c
    0x881: v881 = ADD v85a, v87f
    0x643e: v643e(0x12d78) = CONST 
    0x645e: JUMP v643e(0x12d78)

    Begin block 0x12d78
    prev=[0x87a], succ=[]
    =================================
    0x12d7f: RETURNPRIVATE v7edarg0, v812, v7edarg0

    Begin block 0x12cdc
    prev=[0x7ed], succ=[]
    =================================
    0x12ce3: RETURNPRIVATE v7edarg0, v812, v7edarg0

}

function 0xec3(vec3arg0) private {
    Begin block 0xec3
    prev=[], succ=[0xf1a, 0xf1e]
    =================================
    0xec4: vec4(0x0) = CONST 
    0xec8: vec8 = SLOAD vec4(0x0)
    0xeca: veca(0x100) = CONST 
    0xecd: vecd(0x1) = EXP veca(0x100), vec4(0x0)
    0xecf: vecf = DIV vec8, vecd(0x1)
    0xed0: ved0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee5: vee5 = AND ved0(0xffffffffffffffffffffffffffffffffffffffff), vecf
    0xee6: vee6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefb: vefb = AND vee6(0xffffffffffffffffffffffffffffffffffffffff), vee5
    0xefc: vefc = CALLER 
    0xefd: vefd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf12: vf12 = AND vefd(0xffffffffffffffffffffffffffffffffffffffff), vefc
    0xf13: vf13 = EQ vf12, vefb
    0xf14: vf14 = ISZERO vf13
    0xf15: vf15 = ISZERO vf14
    0xf16: vf16(0xf1e) = CONST 
    0xf19: JUMPI vf16(0xf1e), vf15

    Begin block 0xf1a
    prev=[0xec3], succ=[]
    =================================
    0xf1a: vf1a(0x0) = CONST 
    0xf1d: REVERT vf1a(0x0), vf1a(0x0)

    Begin block 0xf1e
    prev=[0xec3], succ=[0xf92, 0xf96]
    =================================
    0xf1f: vf1f(0x0) = CONST 
    0xf23: vf23 = SLOAD vf1f(0x0)
    0xf25: vf25(0x100) = CONST 
    0xf28: vf28(0x1) = EXP vf25(0x100), vf1f(0x0)
    0xf2a: vf2a = DIV vf23, vf28(0x1)
    0xf2b: vf2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf40: vf40 = AND vf2b(0xffffffffffffffffffffffffffffffffffffffff), vf2a
    0xf41: vf41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf56: vf56 = AND vf41(0xffffffffffffffffffffffffffffffffffffffff), vf40
    0xf57: vf57(0x8fc) = CONST 
    0xf5a: vf5a = ADDRESS 
    0xf5b: vf5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf70: vf70 = AND vf5b(0xffffffffffffffffffffffffffffffffffffffff), vf5a
    0xf71: vf71 = BALANCE vf70
    0xf74: vf74 = ISZERO vf71
    0xf75: vf75 = MUL vf74, vf57(0x8fc)
    0xf77: vf77(0x40) = CONST 
    0xf79: vf79 = MLOAD vf77(0x40)
    0xf7a: vf7a(0x0) = CONST 
    0xf7c: vf7c(0x40) = CONST 
    0xf7e: vf7e = MLOAD vf7c(0x40)
    0xf81: vf81 = SUB vf79, vf7e
    0xf86: vf86 = CALL vf75, vf56, vf71, vf7e, vf81, vf7e, vf7a(0x0)
    0xf8c: vf8c = ISZERO vf86
    0xf8d: vf8d = ISZERO vf8c
    0xf8e: vf8e(0xf96) = CONST 
    0xf91: JUMPI vf8e(0xf96), vf8d

    Begin block 0xf92
    prev=[0xf1e], succ=[]
    =================================
    0xf92: vf92(0x0) = CONST 
    0xf95: REVERT vf92(0x0), vf92(0x0)

    Begin block 0xf96
    prev=[0xf1e], succ=[]
    =================================
    0xf97: RETURNPRIVATE vec3arg0

}

