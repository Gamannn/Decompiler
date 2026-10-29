// ---- Gigahorse recovered facts ----
// Contract: b04_contract_139
// Public functions (23):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   buy()  [0xa6f2ae3a]
//   buyPrice()  [0x8620410b]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   mintToken(address,uint256)  [0x79c65068]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sell(uint256)  [0xe4849b32]
//   sellPrice()  [0x4b750334]
//   setPrices(uint256,uint256)  [0x5fefda7]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (7):
//   burn(uint256) guarded by 0x5
//   burnFrom(address,uint256) guarded by 0x6
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   mintToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPrices(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x337d0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x251d0: v251d0(0x337d0) = CONST 
    0x251f0: JUMPI v251d0(0x337d0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x341d0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x5fefda7) = CONST 
    0x3c: v3c = EQ v37(0x5fefda7), v35
    0x25bd0: v25bd0(0x341d0) = CONST 
    0x25bf0: JUMPI v25bd0(0x341d0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x34bd0]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x265d0: v265d0(0x34bd0) = CONST 
    0x265f0: JUMPI v265d0(0x34bd0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x355d0]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x26fd0: v26fd0(0x355d0) = CONST 
    0x26ff0: JUMPI v26fd0(0x355d0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x35fd0]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x279d0: v279d0(0x35fd0) = CONST 
    0x279f0: JUMPI v279d0(0x35fd0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x369d0]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x283d0: v283d0(0x369d0) = CONST 
    0x283f0: JUMPI v283d0(0x369d0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x373d0]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x28dd0: v28dd0(0x373d0) = CONST 
    0x28df0: JUMPI v28dd0(0x373d0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x37dd0]
    =================================
    0x79: v79(0x42966c68) = CONST 
    0x7e: v7e = EQ v79(0x42966c68), v35
    0x297d0: v297d0(0x37dd0) = CONST 
    0x297f0: JUMPI v297d0(0x37dd0), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x387d0]
    =================================
    0x84: v84(0x4b750334) = CONST 
    0x89: v89 = EQ v84(0x4b750334), v35
    0x2a1d0: v2a1d0(0x387d0) = CONST 
    0x2a1f0: JUMPI v2a1d0(0x387d0), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x391d0]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x2abd0: v2abd0(0x391d0) = CONST 
    0x2abf0: JUMPI v2abd0(0x391d0), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x39bd0]
    =================================
    0x9a: v9a(0x79c65068) = CONST 
    0x9f: v9f = EQ v9a(0x79c65068), v35
    0x2b5d0: v2b5d0(0x39bd0) = CONST 
    0x2b5f0: JUMPI v2b5d0(0x39bd0), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3a5d0]
    =================================
    0xa5: va5(0x79cc6790) = CONST 
    0xaa: vaa = EQ va5(0x79cc6790), v35
    0x2bfd0: v2bfd0(0x3a5d0) = CONST 
    0x2bff0: JUMPI v2bfd0(0x3a5d0), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3afd0]
    =================================
    0xb0: vb0(0x8620410b) = CONST 
    0xb5: vb5 = EQ vb0(0x8620410b), v35
    0x2c9d0: v2c9d0(0x3afd0) = CONST 
    0x2c9f0: JUMPI v2c9d0(0x3afd0), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3b9d0]
    =================================
    0xbb: vbb(0x8da5cb5b) = CONST 
    0xc0: vc0 = EQ vbb(0x8da5cb5b), v35
    0x2d3d0: v2d3d0(0x3b9d0) = CONST 
    0x2d3f0: JUMPI v2d3d0(0x3b9d0), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3c3d0]
    =================================
    0xc6: vc6(0x95d89b41) = CONST 
    0xcb: vcb = EQ vc6(0x95d89b41), v35
    0x2ddd0: v2ddd0(0x3c3d0) = CONST 
    0x2ddf0: JUMPI v2ddd0(0x3c3d0), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3cdd0]
    =================================
    0xd1: vd1(0xa6f2ae3a) = CONST 
    0xd6: vd6 = EQ vd1(0xa6f2ae3a), v35
    0x2e7d0: v2e7d0(0x3cdd0) = CONST 
    0x2e7f0: JUMPI v2e7d0(0x3cdd0), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3d7d0]
    =================================
    0xdc: vdc(0xa9059cbb) = CONST 
    0xe1: ve1 = EQ vdc(0xa9059cbb), v35
    0x2f1d0: v2f1d0(0x3d7d0) = CONST 
    0x2f1f0: JUMPI v2f1d0(0x3d7d0), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x3e1d0]
    =================================
    0xe7: ve7(0xb414d4b6) = CONST 
    0xec: vec = EQ ve7(0xb414d4b6), v35
    0x2fbd0: v2fbd0(0x3e1d0) = CONST 
    0x2fbf0: JUMPI v2fbd0(0x3e1d0), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x3ebd0]
    =================================
    0xf2: vf2(0xcae9ca51) = CONST 
    0xf7: vf7 = EQ vf2(0xcae9ca51), v35
    0x305d0: v305d0(0x3ebd0) = CONST 
    0x305f0: JUMPI v305d0(0x3ebd0), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x3f5d0]
    =================================
    0xfd: vfd(0xdd62ed3e) = CONST 
    0x102: v102 = EQ vfd(0xdd62ed3e), v35
    0x30fd0: v30fd0(0x3f5d0) = CONST 
    0x30ff0: JUMPI v30fd0(0x3f5d0), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x3ffd0]
    =================================
    0x108: v108(0xe4849b32) = CONST 
    0x10d: v10d = EQ v108(0xe4849b32), v35
    0x319d0: v319d0(0x3ffd0) = CONST 
    0x319f0: JUMPI v319d0(0x3ffd0), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x409d0]
    =================================
    0x113: v113(0xe724529c) = CONST 
    0x118: v118 = EQ v113(0xe724529c), v35
    0x323d0: v323d0(0x409d0) = CONST 
    0x323f0: JUMPI v323d0(0x409d0), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x337d0, 0x413d0]
    =================================
    0x11e: v11e(0xf2fde38b) = CONST 
    0x123: v123 = EQ v11e(0xf2fde38b), v35
    0x32dd0: v32dd0(0x413d0) = CONST 
    0x32df0: JUMPI v32dd0(0x413d0), v123

    Begin block 0x337d0
    prev=[0x0, 0x11d], succ=[]
    =================================
    0x337f0: v337f0(0x128) = CONST 
    0x33810: CALLPRIVATE v337f0(0x128)

    Begin block 0x413d0
    prev=[0x11d], succ=[]
    =================================
    0x413f0: v413f0(0x81a) = CONST 
    0x41410: CALLPRIVATE v413f0(0x81a)

    Begin block 0x409d0
    prev=[0x112], succ=[]
    =================================
    0x409f0: v409f0(0x7cb) = CONST 
    0x40a10: CALLPRIVATE v409f0(0x7cb)

    Begin block 0x3ffd0
    prev=[0x107], succ=[]
    =================================
    0x3fff0: v3fff0(0x79e) = CONST 
    0x40010: CALLPRIVATE v3fff0(0x79e)

    Begin block 0x3f5d0
    prev=[0xfc], succ=[]
    =================================
    0x3f5f0: v3f5f0(0x727) = CONST 
    0x3f610: CALLPRIVATE v3f5f0(0x727)

    Begin block 0x3ebd0
    prev=[0xf1], succ=[]
    =================================
    0x3ebf0: v3ebf0(0x67c) = CONST 
    0x3ec10: CALLPRIVATE v3ebf0(0x67c)

    Begin block 0x3e1d0
    prev=[0xe6], succ=[]
    =================================
    0x3e1f0: v3e1f0(0x621) = CONST 
    0x3e210: CALLPRIVATE v3e1f0(0x621)

    Begin block 0x3d7d0
    prev=[0xdb], succ=[]
    =================================
    0x3d7f0: v3d7f0(0x5d4) = CONST 
    0x3d810: CALLPRIVATE v3d7f0(0x5d4)

    Begin block 0x3cdd0
    prev=[0xd0], succ=[]
    =================================
    0x3cdf0: v3cdf0(0x5ca) = CONST 
    0x3ce10: CALLPRIVATE v3cdf0(0x5ca)

    Begin block 0x3c3d0
    prev=[0xc5], succ=[]
    =================================
    0x3c3f0: v3c3f0(0x53a) = CONST 
    0x3c410: CALLPRIVATE v3c3f0(0x53a)

    Begin block 0x3b9d0
    prev=[0xba], succ=[]
    =================================
    0x3b9f0: v3b9f0(0x4e3) = CONST 
    0x3ba10: CALLPRIVATE v3b9f0(0x4e3)

    Begin block 0x3afd0
    prev=[0xaf], succ=[]
    =================================
    0x3aff0: v3aff0(0x4b8) = CONST 
    0x3b010: CALLPRIVATE v3aff0(0x4b8)

    Begin block 0x3a5d0
    prev=[0xa4], succ=[]
    =================================
    0x3a5f0: v3a5f0(0x453) = CONST 
    0x3a610: CALLPRIVATE v3a5f0(0x453)

    Begin block 0x39bd0
    prev=[0x99], succ=[]
    =================================
    0x39bf0: v39bf0(0x406) = CONST 
    0x39c10: CALLPRIVATE v39bf0(0x406)

    Begin block 0x391d0
    prev=[0x8e], succ=[]
    =================================
    0x391f0: v391f0(0x3af) = CONST 
    0x39210: CALLPRIVATE v391f0(0x3af)

    Begin block 0x387d0
    prev=[0x83], succ=[]
    =================================
    0x387f0: v387f0(0x384) = CONST 
    0x38810: CALLPRIVATE v387f0(0x384)

    Begin block 0x37dd0
    prev=[0x78], succ=[]
    =================================
    0x37df0: v37df0(0x33f) = CONST 
    0x37e10: CALLPRIVATE v37df0(0x33f)

    Begin block 0x373d0
    prev=[0x6d], succ=[]
    =================================
    0x373f0: v373f0(0x30e) = CONST 
    0x37410: CALLPRIVATE v373f0(0x30e)

    Begin block 0x369d0
    prev=[0x62], succ=[]
    =================================
    0x369f0: v369f0(0x289) = CONST 
    0x36a10: CALLPRIVATE v369f0(0x289)

    Begin block 0x35fd0
    prev=[0x57], succ=[]
    =================================
    0x35ff0: v35ff0(0x25e) = CONST 
    0x36010: CALLPRIVATE v35ff0(0x25e)

    Begin block 0x355d0
    prev=[0x4c], succ=[]
    =================================
    0x355f0: v355f0(0x1f9) = CONST 
    0x35610: CALLPRIVATE v355f0(0x1f9)

    Begin block 0x34bd0
    prev=[0x41], succ=[]
    =================================
    0x34bf0: v34bf0(0x169) = CONST 
    0x34c10: CALLPRIVATE v34bf0(0x169)

    Begin block 0x341d0
    prev=[0xd], succ=[]
    =================================
    0x341f0: v341f0(0x132) = CONST 
    0x34210: CALLPRIVATE v341f0(0x132)

}

function 0x1033(v1033arg0) private {
    Begin block 0x1033
    prev=[], succ=[0x1083, 0x1280e]
    =================================
    0x1034: v1034(0x2) = CONST 
    0x1037: v1037 = SLOAD v1034(0x2)
    0x1038: v1038(0x1) = CONST 
    0x103b: v103b(0x1) = CONST 
    0x103d: v103d = AND v103b(0x1), v1037
    0x103e: v103e = ISZERO v103d
    0x103f: v103f(0x100) = CONST 
    0x1042: v1042 = MUL v103f(0x100), v103e
    0x1043: v1043 = SUB v1042, v1038(0x1)
    0x1044: v1044 = AND v1043, v1037
    0x1045: v1045(0x2) = CONST 
    0x1048: v1048 = DIV v1044, v1045(0x2)
    0x104a: v104a(0x1f) = CONST 
    0x104c: v104c = ADD v104a(0x1f), v1048
    0x104d: v104d(0x20) = CONST 
    0x1051: v1051 = DIV v104c, v104d(0x20)
    0x1052: v1052 = MUL v1051, v104d(0x20)
    0x1053: v1053(0x20) = CONST 
    0x1055: v1055 = ADD v1053(0x20), v1052
    0x1056: v1056(0x40) = CONST 
    0x1058: v1058 = MLOAD v1056(0x40)
    0x105b: v105b = ADD v1058, v1055
    0x105c: v105c(0x40) = CONST 
    0x105e: MSTORE v105c(0x40), v105b
    0x1065: MSTORE v1058, v1048
    0x1066: v1066(0x20) = CONST 
    0x1068: v1068 = ADD v1066(0x20), v1058
    0x106b: v106b = SLOAD v1034(0x2)
    0x106c: v106c(0x1) = CONST 
    0x106f: v106f(0x1) = CONST 
    0x1071: v1071 = AND v106f(0x1), v106b
    0x1072: v1072 = ISZERO v1071
    0x1073: v1073(0x100) = CONST 
    0x1076: v1076 = MUL v1073(0x100), v1072
    0x1077: v1077 = SUB v1076, v106c(0x1)
    0x1078: v1078 = AND v1077, v106b
    0x1079: v1079(0x2) = CONST 
    0x107c: v107c = DIV v1078, v1079(0x2)
    0x107e: v107e = ISZERO v107c
    0x107f: v107f(0x1280e) = CONST 
    0x1082: JUMPI v107f(0x1280e), v107e

    Begin block 0x1083
    prev=[0x1033], succ=[0x108b, 0x109e]
    =================================
    0x1084: v1084(0x1f) = CONST 
    0x1086: v1086 = LT v1084(0x1f), v107c
    0x1087: v1087(0x109e) = CONST 
    0x108a: JUMPI v1087(0x109e), v1086

    Begin block 0x108b
    prev=[0x1083], succ=[0x12835]
    =================================
    0x108b: v108b(0x100) = CONST 
    0x1090: v1090 = SLOAD v1034(0x2)
    0x1091: v1091 = DIV v1090, v108b(0x100)
    0x1092: v1092 = MUL v1091, v108b(0x100)
    0x1094: MSTORE v1068, v1092
    0x1096: v1096(0x20) = CONST 
    0x1098: v1098 = ADD v1096(0x20), v1068
    0x109a: v109a(0x12835) = CONST 
    0x109d: JUMP v109a(0x12835)

    Begin block 0x12835
    prev=[0x108b], succ=[]
    =================================
    0x1283c: RETURNPRIVATE v1033arg0, v1058, v1033arg0

    Begin block 0x109e
    prev=[0x1083], succ=[0x10ac]
    =================================
    0x10a0: v10a0 = ADD v1068, v107c
    0x10a3: v10a3(0x0) = CONST 
    0x10a5: MSTORE v10a3(0x0), v1034(0x2)
    0x10a6: v10a6(0x20) = CONST 
    0x10a8: v10a8(0x0) = CONST 
    0x10aa: v10aa = SHA3 v10a8(0x0), v10a6(0x20)
    0x6bb0: v6bb0(0x10ac) = CONST 
    0x6bd0: JUMP v6bb0(0x10ac)

    Begin block 0x10ac
    prev=[0x109e, 0x10ac], succ=[0x10ac, 0x10c0]
    =================================
    0x10ac_0x0: v10ac_0 = PHI v1068, v10b8
    0x10ac_0x1: v10ac_1 = PHI v10aa, v10b4
    0x10ae: v10ae = SLOAD v10ac_1
    0x10b0: MSTORE v10ac_0, v10ae
    0x10b2: v10b2(0x1) = CONST 
    0x10b4: v10b4 = ADD v10b2(0x1), v10ac_1
    0x10b6: v10b6(0x20) = CONST 
    0x10b8: v10b8 = ADD v10b6(0x20), v10ac_0
    0x10bb: v10bb = GT v10a0, v10b8
    0x10bc: v10bc(0x10ac) = CONST 
    0x10bf: JUMPI v10bc(0x10ac), v10bb

    Begin block 0x10c0
    prev=[0x10ac], succ=[0x12883]
    =================================
    0x10c2: v10c2 = SUB v10b8, v10a0
    0x10c3: v10c3(0x1f) = CONST 
    0x10c5: v10c5 = AND v10c3(0x1f), v10c2
    0x10c7: v10c7 = ADD v10a0, v10c5
    0x75b0: v75b0(0x12883) = CONST 
    0x75d0: JUMP v75b0(0x12883)

    Begin block 0x12883
    prev=[0x10c0], succ=[]
    =================================
    0x1288a: RETURNPRIVATE v1033arg0, v1058, v1033arg0

    Begin block 0x1280e
    prev=[0x1033], succ=[]
    =================================
    0x12815: RETURNPRIVATE v1033arg0, v1058, v1033arg0

}

function 0x10d1(v10d1arg0, v10d1arg1, v10d1arg2) private {
    Begin block 0x10d1
    prev=[], succ=[0x10dc]
    =================================
    0x10d2: v10d2(0x10dc) = CONST 
    0x10d5: v10d5 = CALLER 
    0x10d8: v10d8(0x14ee) = CONST 
    0x10db: CALLPRIVATE v10d8(0x14ee), v10d1arg0, v10d1arg1, v10d5, v10d2(0x10dc)

    Begin block 0x10dc
    prev=[0x10d1], succ=[]
    =================================
    0x10df: RETURNPRIVATE v10d1arg2

}

function 0x1100(v1100arg0, v1100arg1, v1100arg2, v1100arg3) private {
    Begin block 0x1100
    prev=[], succ=[0x1110]
    =================================
    0x1101: v1101(0x0) = CONST 
    0x1107: v1107(0x1110) = CONST 
    0x110c: v110c(0x988) = CONST 
    0x110f: v110f_0 = CALLPRIVATE v110c(0x988), v1100arg1, v1100arg2, v1107(0x1110)

    Begin block 0x1110
    prev=[0x1100], succ=[0x1116, 0x127a]
    =================================
    0x1111: v1111 = ISZERO v110f_0
    0x1112: v1112(0x127a) = CONST 
    0x1115: JUMPI v1112(0x127a), v1111

    Begin block 0x1116
    prev=[0x1110], succ=[0x11ef]
    =================================
    0x1117: v1117(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112c: v112c = AND v1117(0xffffffffffffffffffffffffffffffffffffffff), v1100arg2
    0x112d: v112d(0x8f4ffcb1) = CONST 
    0x1132: v1132 = CALLER 
    0x1134: v1134 = ADDRESS 
    0x1136: v1136(0x40) = CONST 
    0x1138: v1138 = MLOAD v1136(0x40)
    0x113a: v113a(0xffffffff) = CONST 
    0x113f: v113f(0x8f4ffcb1) = AND v113a(0xffffffff), v112d(0x8f4ffcb1)
    0x1140: v1140(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x115e: v115e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v1140(0x100000000000000000000000000000000000000000000000000000000), v113f(0x8f4ffcb1)
    0x1160: MSTORE v1138, v115e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x1161: v1161(0x4) = CONST 
    0x1163: v1163 = ADD v1161(0x4), v1138
    0x1166: v1166(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117b: v117b = AND v1166(0xffffffffffffffffffffffffffffffffffffffff), v1132
    0x117c: v117c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1191: v1191 = AND v117c(0xffffffffffffffffffffffffffffffffffffffff), v117b
    0x1193: MSTORE v1163, v1191
    0x1194: v1194(0x20) = CONST 
    0x1196: v1196 = ADD v1194(0x20), v1163
    0x1199: MSTORE v1196, v1100arg1
    0x119a: v119a(0x20) = CONST 
    0x119c: v119c = ADD v119a(0x20), v1196
    0x119e: v119e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b3: v11b3 = AND v119e(0xffffffffffffffffffffffffffffffffffffffff), v1134
    0x11b4: v11b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c9: v11c9 = AND v11b4(0xffffffffffffffffffffffffffffffffffffffff), v11b3
    0x11cb: MSTORE v119c, v11c9
    0x11cc: v11cc(0x20) = CONST 
    0x11ce: v11ce = ADD v11cc(0x20), v119c
    0x11d0: v11d0(0x20) = CONST 
    0x11d2: v11d2 = ADD v11d0(0x20), v11ce
    0x11d5: v11d5 = SUB v11d2, v1163
    0x11d7: MSTORE v11ce, v11d5
    0x11db: v11db = MLOAD v1100arg0
    0x11dd: MSTORE v11d2, v11db
    0x11de: v11de(0x20) = CONST 
    0x11e0: v11e0 = ADD v11de(0x20), v11d2
    0x11e4: v11e4 = MLOAD v1100arg0
    0x11e6: v11e6(0x20) = CONST 
    0x11e8: v11e8 = ADD v11e6(0x20), v1100arg0
    0x11ed: v11ed(0x0) = CONST 
    0x7fb0: v7fb0(0x11ef) = CONST 
    0x7fd0: JUMP v7fb0(0x11ef)

    Begin block 0x11ef
    prev=[0x1116, 0x11f8], succ=[0x11f8, 0x120a]
    =================================
    0x11ef_0x0: v11ef_0 = PHI v11ed(0x0), v1203
    0x11f2: v11f2 = LT v11ef_0, v11e4
    0x11f3: v11f3 = ISZERO v11f2
    0x11f4: v11f4(0x120a) = CONST 
    0x11f7: JUMPI v11f4(0x120a), v11f3

    Begin block 0x11f8
    prev=[0x11ef], succ=[0x11ef]
    =================================
    0x11f8_0x0: v11f8_0 = PHI v11ed(0x0), v1203
    0x11fa: v11fa = ADD v11e8, v11f8_0
    0x11fb: v11fb = MLOAD v11fa
    0x11fe: v11fe = ADD v11e0, v11f8_0
    0x11ff: MSTORE v11fe, v11fb
    0x1200: v1200(0x20) = CONST 
    0x1203: v1203 = ADD v11f8_0, v1200(0x20)
    0x1206: v1206(0x11ef) = CONST 
    0x1209: JUMP v1206(0x11ef)

    Begin block 0x120a
    prev=[0x11ef], succ=[0x121e, 0x1237]
    =================================
    0x1213: v1213 = ADD v11e4, v11e0
    0x1215: v1215(0x1f) = CONST 
    0x1217: v1217 = AND v1215(0x1f), v11e4
    0x1219: v1219 = ISZERO v1217
    0x121a: v121a(0x1237) = CONST 
    0x121d: JUMPI v121a(0x1237), v1219

    Begin block 0x121e
    prev=[0x120a], succ=[0x1237]
    =================================
    0x1220: v1220 = SUB v1213, v1217
    0x1222: v1222 = MLOAD v1220
    0x1223: v1223(0x1) = CONST 
    0x1226: v1226(0x20) = CONST 
    0x1228: v1228 = SUB v1226(0x20), v1217
    0x1229: v1229(0x100) = CONST 
    0x122c: v122c = EXP v1229(0x100), v1228
    0x122d: v122d = SUB v122c, v1223(0x1)
    0x122e: v122e = NOT v122d
    0x122f: v122f = AND v122e, v1222
    0x1231: MSTORE v1220, v122f
    0x1232: v1232(0x20) = CONST 
    0x1234: v1234 = ADD v1232(0x20), v1220
    0x89b0: v89b0(0x1237) = CONST 
    0x89d0: JUMP v89b0(0x1237)

    Begin block 0x1237
    prev=[0x120a, 0x121e], succ=[0x1255, 0x1259]
    =================================
    0x1237_0x1: v1237_1 = PHI v1213, v1234
    0x1240: v1240(0x0) = CONST 
    0x1242: v1242(0x40) = CONST 
    0x1244: v1244 = MLOAD v1242(0x40)
    0x1247: v1247 = SUB v1237_1, v1244
    0x1249: v1249(0x0) = CONST 
    0x124d: v124d = EXTCODESIZE v112c
    0x124e: v124e = ISZERO v124d
    0x1250: v1250 = ISZERO v124e
    0x1251: v1251(0x1259) = CONST 
    0x1254: JUMPI v1251(0x1259), v1250

    Begin block 0x1255
    prev=[0x1237], succ=[]
    =================================
    0x1255: v1255(0x0) = CONST 
    0x1258: REVERT v1255(0x0), v1255(0x0)

    Begin block 0x1259
    prev=[0x1237], succ=[0x1264, 0x126d]
    =================================
    0x125b: v125b = GAS 
    0x125c: v125c = CALL v125b, v112c, v1249(0x0), v1244, v1247, v1244, v1240(0x0)
    0x125d: v125d = ISZERO v125c
    0x125f: v125f = ISZERO v125d
    0x1260: v1260(0x126d) = CONST 
    0x1263: JUMPI v1260(0x126d), v125f

    Begin block 0x1264
    prev=[0x1259], succ=[]
    =================================
    0x1264: v1264 = RETURNDATASIZE 
    0x1265: v1265(0x0) = CONST 
    0x1268: RETURNDATACOPY v1265(0x0), v1265(0x0), v1264
    0x1269: v1269 = RETURNDATASIZE 
    0x126a: v126a(0x0) = CONST 
    0x126c: REVERT v126a(0x0), v1269

    Begin block 0x126d
    prev=[0x1259], succ=[0x1285c]
    =================================
    0x1272: v1272(0x1) = CONST 
    0x1276: v1276(0x1285c) = CONST 
    0x1279: JUMP v1276(0x1285c)

    Begin block 0x1285c
    prev=[0x126d], succ=[]
    =================================
    0x12863: RETURNPRIVATE v1100arg3, v1272(0x1)

    Begin block 0x127a
    prev=[0x1110], succ=[0x128d1]
    =================================
    0x93b0: v93b0(0x128d1) = CONST 
    0x93d0: JUMP v93b0(0x128d1)

    Begin block 0x128d1
    prev=[0x127a], succ=[]
    =================================
    0x128d8: RETURNPRIVATE v1100arg3, v1101(0x0)

}

function fallback()() public {
    Begin block 0x128
    prev=[], succ=[0x130]
    =================================
    0x129: v129(0x130) = CONST 
    0x12c: v12c(0x85d) = CONST 
    0x12f: CALLPRIVATE v12c(0x85d), v129(0x130)

    Begin block 0x130
    prev=[0x128], succ=[]
    =================================
    0x131: STOP 

}

function 0x12a8(v12a8arg0, v12a8arg1) private {
    Begin block 0x12a8
    prev=[], succ=[0x12ce, 0x12d2]
    =================================
    0x12a9: v12a9(0x7) = CONST 
    0x12ab: v12ab = SLOAD v12a9(0x7)
    0x12ad: v12ad = MUL v12a8arg0, v12ab
    0x12ae: v12ae = ADDRESS 
    0x12af: v12af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c4: v12c4 = AND v12af(0xffffffffffffffffffffffffffffffffffffffff), v12ae
    0x12c5: v12c5 = BALANCE v12c4
    0x12c6: v12c6 = LT v12c5, v12ad
    0x12c7: v12c7 = ISZERO v12c6
    0x12c8: v12c8 = ISZERO v12c7
    0x12c9: v12c9 = ISZERO v12c8
    0x12ca: v12ca(0x12d2) = CONST 
    0x12cd: JUMPI v12ca(0x12d2), v12c9

    Begin block 0x12ce
    prev=[0x12a8], succ=[]
    =================================
    0x12ce: v12ce(0x0) = CONST 
    0x12d1: REVERT v12ce(0x0), v12ce(0x0)

    Begin block 0x12d2
    prev=[0x12a8], succ=[0x12dd]
    =================================
    0x12d3: v12d3(0x12dd) = CONST 
    0x12d6: v12d6 = CALLER 
    0x12d7: v12d7 = ADDRESS 
    0x12d9: v12d9(0x14ee) = CONST 
    0x12dc: CALLPRIVATE v12d9(0x14ee), v12a8arg0, v12d7, v12d6, v12d3(0x12dd)

    Begin block 0x12dd
    prev=[0x12d2], succ=[0x131e, 0x1327]
    =================================
    0x12de: v12de = CALLER 
    0x12df: v12df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f4: v12f4 = AND v12df(0xffffffffffffffffffffffffffffffffffffffff), v12de
    0x12f5: v12f5(0x8fc) = CONST 
    0x12f8: v12f8(0x7) = CONST 
    0x12fa: v12fa = SLOAD v12f8(0x7)
    0x12fc: v12fc = MUL v12a8arg0, v12fa
    0x12ff: v12ff = ISZERO v12fc
    0x1300: v1300 = MUL v12ff, v12f5(0x8fc)
    0x1302: v1302(0x40) = CONST 
    0x1304: v1304 = MLOAD v1302(0x40)
    0x1305: v1305(0x0) = CONST 
    0x1307: v1307(0x40) = CONST 
    0x1309: v1309 = MLOAD v1307(0x40)
    0x130c: v130c = SUB v1304, v1309
    0x1311: v1311 = CALL v1300, v12f4, v12fc, v1309, v130c, v1309, v1305(0x0)
    0x1317: v1317 = ISZERO v1311
    0x1319: v1319 = ISZERO v1317
    0x131a: v131a(0x1327) = CONST 
    0x131d: JUMPI v131a(0x1327), v1319

    Begin block 0x131e
    prev=[0x12dd], succ=[]
    =================================
    0x131e: v131e = RETURNDATASIZE 
    0x131f: v131f(0x0) = CONST 
    0x1322: RETURNDATACOPY v131f(0x0), v131f(0x0), v131e
    0x1323: v1323 = RETURNDATASIZE 
    0x1324: v1324(0x0) = CONST 
    0x1326: REVERT v1324(0x0), v1323

    Begin block 0x1327
    prev=[0x12dd], succ=[]
    =================================
    0x132a: RETURNPRIVATE v12a8arg1

}

function setPrices(uint256,uint256)() public {
    Begin block 0x132
    prev=[], succ=[0x13a, 0x13e]
    =================================
    0x133: v133 = CALLVALUE 
    0x135: v135 = ISZERO v133
    0x136: v136(0x13e) = CONST 
    0x139: JUMPI v136(0x13e), v135

    Begin block 0x13a
    prev=[0x132], succ=[]
    =================================
    0x13a: v13a(0x0) = CONST 
    0x13d: REVERT v13a(0x0), v13a(0x0)

    Begin block 0x13e
    prev=[0x132], succ=[0x87d]
    =================================
    0x140: v140(0x167) = CONST 
    0x143: v143(0x4) = CONST 
    0x146: v146 = CALLDATASIZE 
    0x147: v147 = SUB v146, v143(0x4)
    0x149: v149 = ADD v143(0x4), v147
    0x14d: v14d = CALLDATALOAD v143(0x4)
    0x14f: v14f(0x20) = CONST 
    0x151: v151(0x24) = ADD v14f(0x20), v143(0x4)
    0x157: v157 = CALLDATALOAD v151(0x24)
    0x159: v159(0x20) = CONST 
    0x15b: v15b(0x44) = ADD v159(0x20), v151(0x24)
    0x163: v163(0x87d) = CONST 
    0x166: JUMP v163(0x87d)

    Begin block 0x87d
    prev=[0x13e], succ=[0x8d4, 0x8d8]
    =================================
    0x87e: v87e(0x0) = CONST 
    0x882: v882 = SLOAD v87e(0x0)
    0x884: v884(0x100) = CONST 
    0x887: v887(0x1) = EXP v884(0x100), v87e(0x0)
    0x889: v889 = DIV v882, v887(0x1)
    0x88a: v88a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89f: v89f = AND v88a(0xffffffffffffffffffffffffffffffffffffffff), v889
    0x8a0: v8a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b5: v8b5 = AND v8a0(0xffffffffffffffffffffffffffffffffffffffff), v89f
    0x8b6: v8b6 = CALLER 
    0x8b7: v8b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cc: v8cc = AND v8b7(0xffffffffffffffffffffffffffffffffffffffff), v8b6
    0x8cd: v8cd = EQ v8cc, v8b5
    0x8ce: v8ce = ISZERO v8cd
    0x8cf: v8cf = ISZERO v8ce
    0x8d0: v8d0(0x8d8) = CONST 
    0x8d3: JUMPI v8d0(0x8d8), v8cf

    Begin block 0x8d4
    prev=[0x87d], succ=[]
    =================================
    0x8d4: v8d4(0x0) = CONST 
    0x8d7: REVERT v8d4(0x0), v8d4(0x0)

    Begin block 0x8d8
    prev=[0x87d], succ=[0x167]
    =================================
    0x8da: v8da(0x7) = CONST 
    0x8de: SSTORE v8da(0x7), v14d
    0x8e1: v8e1(0x8) = CONST 
    0x8e5: SSTORE v8e1(0x8), v157
    0x8e9: JUMP v140(0x167)

    Begin block 0x167
    prev=[0x8d8], succ=[]
    =================================
    0x168: STOP 

}

function 0x14ee(v14eearg0, v14eearg1, v14eearg2, v14eearg3) private {
    Begin block 0x14ee
    prev=[], succ=[0x1510, 0x1514]
    =================================
    0x14ef: v14ef(0x0) = CONST 
    0x14f2: v14f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1507: v1507 = AND v14f2(0xffffffffffffffffffffffffffffffffffffffff), v14eearg1
    0x1508: v1508 = EQ v1507, v14ef(0x0)
    0x1509: v1509 = ISZERO v1508
    0x150a: v150a = ISZERO v1509
    0x150b: v150b = ISZERO v150a
    0x150c: v150c(0x1514) = CONST 
    0x150f: JUMPI v150c(0x1514), v150b

    Begin block 0x1510
    prev=[0x14ee], succ=[]
    =================================
    0x1510: v1510(0x0) = CONST 
    0x1513: REVERT v1510(0x0), v1510(0x0)

    Begin block 0x1514
    prev=[0x14ee], succ=[0x155e, 0x1562]
    =================================
    0x1516: v1516(0x5) = CONST 
    0x1518: v1518(0x0) = CONST 
    0x151b: v151b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1530: v1530 = AND v151b(0xffffffffffffffffffffffffffffffffffffffff), v14eearg2
    0x1531: v1531(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1546: v1546 = AND v1531(0xffffffffffffffffffffffffffffffffffffffff), v1530
    0x1548: MSTORE v1518(0x0), v1546
    0x1549: v1549(0x20) = CONST 
    0x154b: v154b(0x20) = ADD v1549(0x20), v1518(0x0)
    0x154e: MSTORE v154b(0x20), v1516(0x5)
    0x154f: v154f(0x20) = CONST 
    0x1551: v1551(0x40) = ADD v154f(0x20), v154b(0x20)
    0x1552: v1552(0x0) = CONST 
    0x1554: v1554 = SHA3 v1552(0x0), v1551(0x40)
    0x1555: v1555 = SLOAD v1554
    0x1556: v1556 = LT v1555, v14eearg0
    0x1557: v1557 = ISZERO v1556
    0x1558: v1558 = ISZERO v1557
    0x1559: v1559 = ISZERO v1558
    0x155a: v155a(0x1562) = CONST 
    0x155d: JUMPI v155a(0x1562), v1559

    Begin block 0x155e
    prev=[0x1514], succ=[]
    =================================
    0x155e: v155e(0x0) = CONST 
    0x1561: REVERT v155e(0x0), v155e(0x0)

    Begin block 0x1562
    prev=[0x1514], succ=[0x15ec, 0x15f0]
    =================================
    0x1563: v1563(0x5) = CONST 
    0x1565: v1565(0x0) = CONST 
    0x1568: v1568(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157d: v157d = AND v1568(0xffffffffffffffffffffffffffffffffffffffff), v14eearg1
    0x157e: v157e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1593: v1593 = AND v157e(0xffffffffffffffffffffffffffffffffffffffff), v157d
    0x1595: MSTORE v1565(0x0), v1593
    0x1596: v1596(0x20) = CONST 
    0x1598: v1598(0x20) = ADD v1596(0x20), v1565(0x0)
    0x159b: MSTORE v1598(0x20), v1563(0x5)
    0x159c: v159c(0x20) = CONST 
    0x159e: v159e(0x40) = ADD v159c(0x20), v1598(0x20)
    0x159f: v159f(0x0) = CONST 
    0x15a1: v15a1 = SHA3 v159f(0x0), v159e(0x40)
    0x15a2: v15a2 = SLOAD v15a1
    0x15a4: v15a4(0x5) = CONST 
    0x15a6: v15a6(0x0) = CONST 
    0x15a9: v15a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15be: v15be = AND v15a9(0xffffffffffffffffffffffffffffffffffffffff), v14eearg1
    0x15bf: v15bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d4: v15d4 = AND v15bf(0xffffffffffffffffffffffffffffffffffffffff), v15be
    0x15d6: MSTORE v15a6(0x0), v15d4
    0x15d7: v15d7(0x20) = CONST 
    0x15d9: v15d9(0x20) = ADD v15d7(0x20), v15a6(0x0)
    0x15dc: MSTORE v15d9(0x20), v15a4(0x5)
    0x15dd: v15dd(0x20) = CONST 
    0x15df: v15df(0x40) = ADD v15dd(0x20), v15d9(0x20)
    0x15e0: v15e0(0x0) = CONST 
    0x15e2: v15e2 = SHA3 v15e0(0x0), v15df(0x40)
    0x15e3: v15e3 = SLOAD v15e2
    0x15e4: v15e4 = ADD v15e3, v14eearg0
    0x15e5: v15e5 = GT v15e4, v15a2
    0x15e6: v15e6 = ISZERO v15e5
    0x15e7: v15e7 = ISZERO v15e6
    0x15e8: v15e8(0x15f0) = CONST 
    0x15eb: JUMPI v15e8(0x15f0), v15e7

    Begin block 0x15ec
    prev=[0x1562], succ=[]
    =================================
    0x15ec: v15ec(0x0) = CONST 
    0x15ef: REVERT v15ec(0x0), v15ec(0x0)

    Begin block 0x15f0
    prev=[0x1562], succ=[0x1645, 0x1649]
    =================================
    0x15f1: v15f1(0x9) = CONST 
    0x15f3: v15f3(0x0) = CONST 
    0x15f6: v15f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x160b: v160b = AND v15f6(0xffffffffffffffffffffffffffffffffffffffff), v14eearg2
    0x160c: v160c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1621: v1621 = AND v160c(0xffffffffffffffffffffffffffffffffffffffff), v160b
    0x1623: MSTORE v15f3(0x0), v1621
    0x1624: v1624(0x20) = CONST 
    0x1626: v1626(0x20) = ADD v1624(0x20), v15f3(0x0)
    0x1629: MSTORE v1626(0x20), v15f1(0x9)
    0x162a: v162a(0x20) = CONST 
    0x162c: v162c(0x40) = ADD v162a(0x20), v1626(0x20)
    0x162d: v162d(0x0) = CONST 
    0x162f: v162f = SHA3 v162d(0x0), v162c(0x40)
    0x1630: v1630(0x0) = CONST 
    0x1633: v1633 = SLOAD v162f
    0x1635: v1635(0x100) = CONST 
    0x1638: v1638(0x1) = EXP v1635(0x100), v1630(0x0)
    0x163a: v163a = DIV v1633, v1638(0x1)
    0x163b: v163b(0xff) = CONST 
    0x163d: v163d = AND v163b(0xff), v163a
    0x163e: v163e = ISZERO v163d
    0x163f: v163f = ISZERO v163e
    0x1640: v1640 = ISZERO v163f
    0x1641: v1641(0x1649) = CONST 
    0x1644: JUMPI v1641(0x1649), v1640

    Begin block 0x1645
    prev=[0x15f0], succ=[]
    =================================
    0x1645: v1645(0x0) = CONST 
    0x1648: REVERT v1645(0x0), v1645(0x0)

    Begin block 0x1649
    prev=[0x15f0], succ=[0x169e, 0x16a2]
    =================================
    0x164a: v164a(0x9) = CONST 
    0x164c: v164c(0x0) = CONST 
    0x164f: v164f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1664: v1664 = AND v164f(0xffffffffffffffffffffffffffffffffffffffff), v14eearg1
    0x1665: v1665(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x167a: v167a = AND v1665(0xffffffffffffffffffffffffffffffffffffffff), v1664
    0x167c: MSTORE v164c(0x0), v167a
    0x167d: v167d(0x20) = CONST 
    0x167f: v167f(0x20) = ADD v167d(0x20), v164c(0x0)
    0x1682: MSTORE v167f(0x20), v164a(0x9)
    0x1683: v1683(0x20) = CONST 
    0x1685: v1685(0x40) = ADD v1683(0x20), v167f(0x20)
    0x1686: v1686(0x0) = CONST 
    0x1688: v1688 = SHA3 v1686(0x0), v1685(0x40)
    0x1689: v1689(0x0) = CONST 
    0x168c: v168c = SLOAD v1688
    0x168e: v168e(0x100) = CONST 
    0x1691: v1691(0x1) = EXP v168e(0x100), v1689(0x0)
    0x1693: v1693 = DIV v168c, v1691(0x1)
    0x1694: v1694(0xff) = CONST 
    0x1696: v1696 = AND v1694(0xff), v1693
    0x1697: v1697 = ISZERO v1696
    0x1698: v1698 = ISZERO v1697
    0x1699: v1699 = ISZERO v1698
    0x169a: v169a(0x16a2) = CONST 
    0x169d: JUMPI v169a(0x16a2), v1699

    Begin block 0x169e
    prev=[0x1649], succ=[]
    =================================
    0x169e: v169e(0x0) = CONST 
    0x16a1: REVERT v169e(0x0), v169e(0x0)

    Begin block 0x16a2
    prev=[0x1649], succ=[]
    =================================
    0x16a4: v16a4(0x5) = CONST 
    0x16a6: v16a6(0x0) = CONST 
    0x16a9: v16a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16be: v16be = AND v16a9(0xffffffffffffffffffffffffffffffffffffffff), v14eearg2
    0x16bf: v16bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d4: v16d4 = AND v16bf(0xffffffffffffffffffffffffffffffffffffffff), v16be
    0x16d6: MSTORE v16a6(0x0), v16d4
    0x16d7: v16d7(0x20) = CONST 
    0x16d9: v16d9(0x20) = ADD v16d7(0x20), v16a6(0x0)
    0x16dc: MSTORE v16d9(0x20), v16a4(0x5)
    0x16dd: v16dd(0x20) = CONST 
    0x16df: v16df(0x40) = ADD v16dd(0x20), v16d9(0x20)
    0x16e0: v16e0(0x0) = CONST 
    0x16e2: v16e2 = SHA3 v16e0(0x0), v16df(0x40)
    0x16e3: v16e3(0x0) = CONST 
    0x16e7: v16e7 = SLOAD v16e2
    0x16e8: v16e8 = SUB v16e7, v14eearg0
    0x16ee: SSTORE v16e2, v16e8
    0x16f1: v16f1(0x5) = CONST 
    0x16f3: v16f3(0x0) = CONST 
    0x16f6: v16f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170b: v170b = AND v16f6(0xffffffffffffffffffffffffffffffffffffffff), v14eearg1
    0x170c: v170c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1721: v1721 = AND v170c(0xffffffffffffffffffffffffffffffffffffffff), v170b
    0x1723: MSTORE v16f3(0x0), v1721
    0x1724: v1724(0x20) = CONST 
    0x1726: v1726(0x20) = ADD v1724(0x20), v16f3(0x0)
    0x1729: MSTORE v1726(0x20), v16f1(0x5)
    0x172a: v172a(0x20) = CONST 
    0x172c: v172c(0x40) = ADD v172a(0x20), v1726(0x20)
    0x172d: v172d(0x0) = CONST 
    0x172f: v172f = SHA3 v172d(0x0), v172c(0x40)
    0x1730: v1730(0x0) = CONST 
    0x1734: v1734 = SLOAD v172f
    0x1735: v1735 = ADD v1734, v14eearg0
    0x173b: SSTORE v172f, v1735
    0x173e: v173e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1753: v1753 = AND v173e(0xffffffffffffffffffffffffffffffffffffffff), v14eearg1
    0x1755: v1755(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176a: v176a = AND v1755(0xffffffffffffffffffffffffffffffffffffffff), v14eearg2
    0x176b: v176b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x178d: v178d(0x40) = CONST 
    0x178f: v178f = MLOAD v178d(0x40)
    0x1793: MSTORE v178f, v14eearg0
    0x1794: v1794(0x20) = CONST 
    0x1796: v1796 = ADD v1794(0x20), v178f
    0x179a: v179a(0x40) = CONST 
    0x179c: v179c = MLOAD v179a(0x40)
    0x179f: v179f = SUB v1796, v179c
    0x17a1: LOG3 v179c, v179f, v176b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v176a, v1753
    0x17a5: RETURNPRIVATE v14eearg3

}

function name()() public {
    Begin block 0x169
    prev=[], succ=[0x171, 0x175]
    =================================
    0x16a: v16a = CALLVALUE 
    0x16c: v16c = ISZERO v16a
    0x16d: v16d(0x175) = CONST 
    0x170: JUMPI v16d(0x175), v16c

    Begin block 0x171
    prev=[0x169], succ=[]
    =================================
    0x171: v171(0x0) = CONST 
    0x174: REVERT v171(0x0), v171(0x0)

    Begin block 0x175
    prev=[0x169], succ=[0x17e]
    =================================
    0x177: v177(0x17e) = CONST 
    0x17a: v17a(0x8ea) = CONST 
    0x17d: v17d_0, v17d_1 = CALLPRIVATE v17a(0x8ea), v177(0x17e)

    Begin block 0x17e
    prev=[0x175], succ=[0x1a3]
    =================================
    0x17f: v17f(0x40) = CONST 
    0x181: v181 = MLOAD v17f(0x40)
    0x184: v184(0x20) = CONST 
    0x186: v186 = ADD v184(0x20), v181
    0x189: v189 = SUB v186, v181
    0x18b: MSTORE v181, v189
    0x18f: v18f = MLOAD v17d_0
    0x191: MSTORE v186, v18f
    0x192: v192(0x20) = CONST 
    0x194: v194 = ADD v192(0x20), v186
    0x198: v198 = MLOAD v17d_0
    0x19a: v19a(0x20) = CONST 
    0x19c: v19c = ADD v19a(0x20), v17d_0
    0x1a1: v1a1(0x0) = CONST 
    0x2fb0: v2fb0(0x1a3) = CONST 
    0x2fd0: JUMP v2fb0(0x1a3)

    Begin block 0x1a3
    prev=[0x17e, 0x1ac], succ=[0x1ac, 0x1be]
    =================================
    0x1a3_0x0: v1a3_0 = PHI v1a1(0x0), v1b7
    0x1a6: v1a6 = LT v1a3_0, v198
    0x1a7: v1a7 = ISZERO v1a6
    0x1a8: v1a8(0x1be) = CONST 
    0x1ab: JUMPI v1a8(0x1be), v1a7

    Begin block 0x1ac
    prev=[0x1a3], succ=[0x1a3]
    =================================
    0x1ac_0x0: v1ac_0 = PHI v1a1(0x0), v1b7
    0x1ae: v1ae = ADD v19c, v1ac_0
    0x1af: v1af = MLOAD v1ae
    0x1b2: v1b2 = ADD v194, v1ac_0
    0x1b3: MSTORE v1b2, v1af
    0x1b4: v1b4(0x20) = CONST 
    0x1b7: v1b7 = ADD v1ac_0, v1b4(0x20)
    0x1ba: v1ba(0x1a3) = CONST 
    0x1bd: JUMP v1ba(0x1a3)

    Begin block 0x1be
    prev=[0x1a3], succ=[0x1d2, 0x1eb]
    =================================
    0x1c7: v1c7 = ADD v198, v194
    0x1c9: v1c9(0x1f) = CONST 
    0x1cb: v1cb = AND v1c9(0x1f), v198
    0x1cd: v1cd = ISZERO v1cb
    0x1ce: v1ce(0x1eb) = CONST 
    0x1d1: JUMPI v1ce(0x1eb), v1cd

    Begin block 0x1d2
    prev=[0x1be], succ=[0x1eb]
    =================================
    0x1d4: v1d4 = SUB v1c7, v1cb
    0x1d6: v1d6 = MLOAD v1d4
    0x1d7: v1d7(0x1) = CONST 
    0x1da: v1da(0x20) = CONST 
    0x1dc: v1dc = SUB v1da(0x20), v1cb
    0x1dd: v1dd(0x100) = CONST 
    0x1e0: v1e0 = EXP v1dd(0x100), v1dc
    0x1e1: v1e1 = SUB v1e0, v1d7(0x1)
    0x1e2: v1e2 = NOT v1e1
    0x1e3: v1e3 = AND v1e2, v1d6
    0x1e5: MSTORE v1d4, v1e3
    0x1e6: v1e6(0x20) = CONST 
    0x1e8: v1e8 = ADD v1e6(0x20), v1d4
    0x39b0: v39b0(0x1eb) = CONST 
    0x39d0: JUMP v39b0(0x1eb)

    Begin block 0x1eb
    prev=[0x1be, 0x1d2], succ=[]
    =================================
    0x1eb_0x1: v1eb_1 = PHI v1c7, v1e8
    0x1f1: v1f1(0x40) = CONST 
    0x1f3: v1f3 = MLOAD v1f1(0x40)
    0x1f6: v1f6 = SUB v1eb_1, v1f3
    0x1f8: RETURN v1f3, v1f6

}

function approve(address,uint256)() public {
    Begin block 0x1f9
    prev=[], succ=[0x201, 0x205]
    =================================
    0x1fa: v1fa = CALLVALUE 
    0x1fc: v1fc = ISZERO v1fa
    0x1fd: v1fd(0x205) = CONST 
    0x200: JUMPI v1fd(0x205), v1fc

    Begin block 0x201
    prev=[0x1f9], succ=[]
    =================================
    0x201: v201(0x0) = CONST 
    0x204: REVERT v201(0x0), v201(0x0)

    Begin block 0x205
    prev=[0x1f9], succ=[0x244]
    =================================
    0x207: v207(0x244) = CONST 
    0x20a: v20a(0x4) = CONST 
    0x20d: v20d = CALLDATASIZE 
    0x20e: v20e = SUB v20d, v20a(0x4)
    0x210: v210 = ADD v20a(0x4), v20e
    0x214: v214 = CALLDATALOAD v20a(0x4)
    0x215: v215(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22a: v22a = AND v215(0xffffffffffffffffffffffffffffffffffffffff), v214
    0x22c: v22c(0x20) = CONST 
    0x22e: v22e(0x24) = ADD v22c(0x20), v20a(0x4)
    0x234: v234 = CALLDATALOAD v22e(0x24)
    0x236: v236(0x20) = CONST 
    0x238: v238(0x44) = ADD v236(0x20), v22e(0x24)
    0x240: v240(0x988) = CONST 
    0x243: v243_0 = CALLPRIVATE v240(0x988), v234, v22a, v207(0x244)

    Begin block 0x244
    prev=[0x205], succ=[]
    =================================
    0x245: v245(0x40) = CONST 
    0x247: v247 = MLOAD v245(0x40)
    0x24a: v24a = ISZERO v243_0
    0x24b: v24b = ISZERO v24a
    0x24c: v24c = ISZERO v24b
    0x24d: v24d = ISZERO v24c
    0x24f: MSTORE v247, v24d
    0x250: v250(0x20) = CONST 
    0x252: v252 = ADD v250(0x20), v247
    0x256: v256(0x40) = CONST 
    0x258: v258 = MLOAD v256(0x40)
    0x25b: v25b = SUB v252, v258
    0x25d: RETURN v258, v25b

}

function totalSupply()() public {
    Begin block 0x25e
    prev=[], succ=[0x266, 0x26a]
    =================================
    0x25f: v25f = CALLVALUE 
    0x261: v261 = ISZERO v25f
    0x262: v262(0x26a) = CONST 
    0x265: JUMPI v262(0x26a), v261

    Begin block 0x266
    prev=[0x25e], succ=[]
    =================================
    0x266: v266(0x0) = CONST 
    0x269: REVERT v266(0x0), v266(0x0)

    Begin block 0x26a
    prev=[0x25e], succ=[0xa15]
    =================================
    0x26c: v26c(0x273) = CONST 
    0x26f: v26f(0xa15) = CONST 
    0x272: JUMP v26f(0xa15)

    Begin block 0xa15
    prev=[0x26a], succ=[0x273]
    =================================
    0xa16: va16(0x4) = CONST 
    0xa18: va18 = SLOAD va16(0x4)
    0xa1a: JUMP v26c(0x273)

    Begin block 0x273
    prev=[0xa15], succ=[]
    =================================
    0x274: v274(0x40) = CONST 
    0x276: v276 = MLOAD v274(0x40)
    0x27a: MSTORE v276, va18
    0x27b: v27b(0x20) = CONST 
    0x27d: v27d = ADD v27b(0x20), v276
    0x281: v281(0x40) = CONST 
    0x283: v283 = MLOAD v281(0x40)
    0x286: v286 = SUB v27d, v283
    0x288: RETURN v283, v286

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x289
    prev=[], succ=[0x291, 0x295]
    =================================
    0x28a: v28a = CALLVALUE 
    0x28c: v28c = ISZERO v28a
    0x28d: v28d(0x295) = CONST 
    0x290: JUMPI v28d(0x295), v28c

    Begin block 0x291
    prev=[0x289], succ=[]
    =================================
    0x291: v291(0x0) = CONST 
    0x294: REVERT v291(0x0), v291(0x0)

    Begin block 0x295
    prev=[0x289], succ=[0xa1b]
    =================================
    0x297: v297(0x2f4) = CONST 
    0x29a: v29a(0x4) = CONST 
    0x29d: v29d = CALLDATASIZE 
    0x29e: v29e = SUB v29d, v29a(0x4)
    0x2a0: v2a0 = ADD v29a(0x4), v29e
    0x2a4: v2a4 = CALLDATALOAD v29a(0x4)
    0x2a5: v2a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ba: v2ba = AND v2a5(0xffffffffffffffffffffffffffffffffffffffff), v2a4
    0x2bc: v2bc(0x20) = CONST 
    0x2be: v2be(0x24) = ADD v2bc(0x20), v29a(0x4)
    0x2c4: v2c4 = CALLDATALOAD v2be(0x24)
    0x2c5: v2c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2da: v2da = AND v2c5(0xffffffffffffffffffffffffffffffffffffffff), v2c4
    0x2dc: v2dc(0x20) = CONST 
    0x2de: v2de(0x44) = ADD v2dc(0x20), v2be(0x24)
    0x2e4: v2e4 = CALLDATALOAD v2de(0x44)
    0x2e6: v2e6(0x20) = CONST 
    0x2e8: v2e8(0x64) = ADD v2e6(0x20), v2de(0x44)
    0x2f0: v2f0(0xa1b) = CONST 
    0x2f3: JUMP v2f0(0xa1b)

    Begin block 0xa1b
    prev=[0x295], succ=[0xaa4, 0xaa8]
    =================================
    0xa1c: va1c(0x0) = CONST 
    0xa1e: va1e(0x6) = CONST 
    0xa20: va20(0x0) = CONST 
    0xa23: va23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa38: va38 = AND va23(0xffffffffffffffffffffffffffffffffffffffff), v2ba
    0xa39: va39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4e: va4e = AND va39(0xffffffffffffffffffffffffffffffffffffffff), va38
    0xa50: MSTORE va20(0x0), va4e
    0xa51: va51(0x20) = CONST 
    0xa53: va53(0x20) = ADD va51(0x20), va20(0x0)
    0xa56: MSTORE va53(0x20), va1e(0x6)
    0xa57: va57(0x20) = CONST 
    0xa59: va59(0x40) = ADD va57(0x20), va53(0x20)
    0xa5a: va5a(0x0) = CONST 
    0xa5c: va5c = SHA3 va5a(0x0), va59(0x40)
    0xa5d: va5d(0x0) = CONST 
    0xa5f: va5f = CALLER 
    0xa60: va60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa75: va75 = AND va60(0xffffffffffffffffffffffffffffffffffffffff), va5f
    0xa76: va76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8b: va8b = AND va76(0xffffffffffffffffffffffffffffffffffffffff), va75
    0xa8d: MSTORE va5d(0x0), va8b
    0xa8e: va8e(0x20) = CONST 
    0xa90: va90(0x20) = ADD va8e(0x20), va5d(0x0)
    0xa93: MSTORE va90(0x20), va5c
    0xa94: va94(0x20) = CONST 
    0xa96: va96(0x40) = ADD va94(0x20), va90(0x20)
    0xa97: va97(0x0) = CONST 
    0xa99: va99 = SHA3 va97(0x0), va96(0x40)
    0xa9a: va9a = SLOAD va99
    0xa9c: va9c = GT v2e4, va9a
    0xa9d: va9d = ISZERO va9c
    0xa9e: va9e = ISZERO va9d
    0xa9f: va9f = ISZERO va9e
    0xaa0: vaa0(0xaa8) = CONST 
    0xaa3: JUMPI vaa0(0xaa8), va9f

    Begin block 0xaa4
    prev=[0xa1b], succ=[]
    =================================
    0xaa4: vaa4(0x0) = CONST 
    0xaa7: REVERT vaa4(0x0), vaa4(0x0)

    Begin block 0xaa8
    prev=[0xa1b], succ=[0xb3d]
    =================================
    0xaaa: vaaa(0x6) = CONST 
    0xaac: vaac(0x0) = CONST 
    0xaaf: vaaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac4: vac4 = AND vaaf(0xffffffffffffffffffffffffffffffffffffffff), v2ba
    0xac5: vac5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xada: vada = AND vac5(0xffffffffffffffffffffffffffffffffffffffff), vac4
    0xadc: MSTORE vaac(0x0), vada
    0xadd: vadd(0x20) = CONST 
    0xadf: vadf(0x20) = ADD vadd(0x20), vaac(0x0)
    0xae2: MSTORE vadf(0x20), vaaa(0x6)
    0xae3: vae3(0x20) = CONST 
    0xae5: vae5(0x40) = ADD vae3(0x20), vadf(0x20)
    0xae6: vae6(0x0) = CONST 
    0xae8: vae8 = SHA3 vae6(0x0), vae5(0x40)
    0xae9: vae9(0x0) = CONST 
    0xaeb: vaeb = CALLER 
    0xaec: vaec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb01: vb01 = AND vaec(0xffffffffffffffffffffffffffffffffffffffff), vaeb
    0xb02: vb02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb17: vb17 = AND vb02(0xffffffffffffffffffffffffffffffffffffffff), vb01
    0xb19: MSTORE vae9(0x0), vb17
    0xb1a: vb1a(0x20) = CONST 
    0xb1c: vb1c(0x20) = ADD vb1a(0x20), vae9(0x0)
    0xb1f: MSTORE vb1c(0x20), vae8
    0xb20: vb20(0x20) = CONST 
    0xb22: vb22(0x40) = ADD vb20(0x20), vb1c(0x20)
    0xb23: vb23(0x0) = CONST 
    0xb25: vb25 = SHA3 vb23(0x0), vb22(0x40)
    0xb26: vb26(0x0) = CONST 
    0xb2a: vb2a = SLOAD vb25
    0xb2b: vb2b = SUB vb2a, v2e4
    0xb31: SSTORE vb25, vb2b
    0xb33: vb33(0xb3d) = CONST 
    0xb39: vb39(0x14ee) = CONST 
    0xb3c: CALLPRIVATE vb39(0x14ee), v2e4, v2da, v2ba, vb33(0xb3d)

    Begin block 0xb3d
    prev=[0xaa8], succ=[0x2f4]
    =================================
    0xb3e: vb3e(0x1) = CONST 
    0xb47: JUMP v297(0x2f4)

    Begin block 0x2f4
    prev=[0xb3d], succ=[]
    =================================
    0x2f5: v2f5(0x40) = CONST 
    0x2f7: v2f7 = MLOAD v2f5(0x40)
    0x2fa: v2fa = ISZERO vb3e(0x1)
    0x2fb: v2fb = ISZERO v2fa
    0x2fc: v2fc = ISZERO v2fb
    0x2fd: v2fd = ISZERO v2fc
    0x2ff: MSTORE v2f7, v2fd
    0x300: v300(0x20) = CONST 
    0x302: v302 = ADD v300(0x20), v2f7
    0x306: v306(0x40) = CONST 
    0x308: v308 = MLOAD v306(0x40)
    0x30b: v30b = SUB v302, v308
    0x30d: RETURN v308, v30b

}

function decimals()() public {
    Begin block 0x30e
    prev=[], succ=[0x316, 0x31a]
    =================================
    0x30f: v30f = CALLVALUE 
    0x311: v311 = ISZERO v30f
    0x312: v312(0x31a) = CONST 
    0x315: JUMPI v312(0x31a), v311

    Begin block 0x316
    prev=[0x30e], succ=[]
    =================================
    0x316: v316(0x0) = CONST 
    0x319: REVERT v316(0x0), v316(0x0)

    Begin block 0x31a
    prev=[0x30e], succ=[0xb48]
    =================================
    0x31c: v31c(0x323) = CONST 
    0x31f: v31f(0xb48) = CONST 
    0x322: JUMP v31f(0xb48)

    Begin block 0xb48
    prev=[0x31a], succ=[0x323]
    =================================
    0xb49: vb49(0x3) = CONST 
    0xb4b: vb4b(0x0) = CONST 
    0xb4e: vb4e = SLOAD vb49(0x3)
    0xb50: vb50(0x100) = CONST 
    0xb53: vb53(0x1) = EXP vb50(0x100), vb4b(0x0)
    0xb55: vb55 = DIV vb4e, vb53(0x1)
    0xb56: vb56(0xff) = CONST 
    0xb58: vb58 = AND vb56(0xff), vb55
    0xb5a: JUMP v31c(0x323)

    Begin block 0x323
    prev=[0xb48], succ=[]
    =================================
    0x324: v324(0x40) = CONST 
    0x326: v326 = MLOAD v324(0x40)
    0x329: v329(0xff) = CONST 
    0x32b: v32b = AND v329(0xff), vb58
    0x32c: v32c(0xff) = CONST 
    0x32e: v32e = AND v32c(0xff), v32b
    0x330: MSTORE v326, v32e
    0x331: v331(0x20) = CONST 
    0x333: v333 = ADD v331(0x20), v326
    0x337: v337(0x40) = CONST 
    0x339: v339 = MLOAD v337(0x40)
    0x33c: v33c = SUB v333, v339
    0x33e: RETURN v339, v33c

}

function burn(uint256)() public {
    Begin block 0x33f
    prev=[], succ=[0x347, 0x34b]
    =================================
    0x340: v340 = CALLVALUE 
    0x342: v342 = ISZERO v340
    0x343: v343(0x34b) = CONST 
    0x346: JUMPI v343(0x34b), v342

    Begin block 0x347
    prev=[0x33f], succ=[]
    =================================
    0x347: v347(0x0) = CONST 
    0x34a: REVERT v347(0x0), v347(0x0)

    Begin block 0x34b
    prev=[0x33f], succ=[0xb5b]
    =================================
    0x34d: v34d(0x36a) = CONST 
    0x350: v350(0x4) = CONST 
    0x353: v353 = CALLDATASIZE 
    0x354: v354 = SUB v353, v350(0x4)
    0x356: v356 = ADD v350(0x4), v354
    0x35a: v35a = CALLDATALOAD v350(0x4)
    0x35c: v35c(0x20) = CONST 
    0x35e: v35e(0x24) = ADD v35c(0x20), v350(0x4)
    0x366: v366(0xb5b) = CONST 
    0x369: JUMP v366(0xb5b)

    Begin block 0xb5b
    prev=[0x34b], succ=[0xba7, 0xbab]
    =================================
    0xb5c: vb5c(0x0) = CONST 
    0xb5f: vb5f(0x5) = CONST 
    0xb61: vb61(0x0) = CONST 
    0xb63: vb63 = CALLER 
    0xb64: vb64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb79: vb79 = AND vb64(0xffffffffffffffffffffffffffffffffffffffff), vb63
    0xb7a: vb7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8f: vb8f = AND vb7a(0xffffffffffffffffffffffffffffffffffffffff), vb79
    0xb91: MSTORE vb61(0x0), vb8f
    0xb92: vb92(0x20) = CONST 
    0xb94: vb94(0x20) = ADD vb92(0x20), vb61(0x0)
    0xb97: MSTORE vb94(0x20), vb5f(0x5)
    0xb98: vb98(0x20) = CONST 
    0xb9a: vb9a(0x40) = ADD vb98(0x20), vb94(0x20)
    0xb9b: vb9b(0x0) = CONST 
    0xb9d: vb9d = SHA3 vb9b(0x0), vb9a(0x40)
    0xb9e: vb9e = SLOAD vb9d
    0xb9f: vb9f = LT vb9e, v35a
    0xba0: vba0 = ISZERO vb9f
    0xba1: vba1 = ISZERO vba0
    0xba2: vba2 = ISZERO vba1
    0xba3: vba3(0xbab) = CONST 
    0xba6: JUMPI vba3(0xbab), vba2

    Begin block 0xba7
    prev=[0xb5b], succ=[]
    =================================
    0xba7: vba7(0x0) = CONST 
    0xbaa: REVERT vba7(0x0), vba7(0x0)

    Begin block 0xbab
    prev=[0xb5b], succ=[0x36a]
    =================================
    0xbad: vbad(0x5) = CONST 
    0xbaf: vbaf(0x0) = CONST 
    0xbb1: vbb1 = CALLER 
    0xbb2: vbb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc7: vbc7 = AND vbb2(0xffffffffffffffffffffffffffffffffffffffff), vbb1
    0xbc8: vbc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdd: vbdd = AND vbc8(0xffffffffffffffffffffffffffffffffffffffff), vbc7
    0xbdf: MSTORE vbaf(0x0), vbdd
    0xbe0: vbe0(0x20) = CONST 
    0xbe2: vbe2(0x20) = ADD vbe0(0x20), vbaf(0x0)
    0xbe5: MSTORE vbe2(0x20), vbad(0x5)
    0xbe6: vbe6(0x20) = CONST 
    0xbe8: vbe8(0x40) = ADD vbe6(0x20), vbe2(0x20)
    0xbe9: vbe9(0x0) = CONST 
    0xbeb: vbeb = SHA3 vbe9(0x0), vbe8(0x40)
    0xbec: vbec(0x0) = CONST 
    0xbf0: vbf0 = SLOAD vbeb
    0xbf1: vbf1 = SUB vbf0, v35a
    0xbf7: SSTORE vbeb, vbf1
    0xbfa: vbfa(0x4) = CONST 
    0xbfc: vbfc(0x0) = CONST 
    0xc00: vc00 = SLOAD vbfa(0x4)
    0xc01: vc01 = SUB vc00, v35a
    0xc07: SSTORE vbfa(0x4), vc01
    0xc09: vc09 = CALLER 
    0xc0a: vc0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1f: vc1f = AND vc0a(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0xc20: vc20(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xc42: vc42(0x40) = CONST 
    0xc44: vc44 = MLOAD vc42(0x40)
    0xc48: MSTORE vc44, v35a
    0xc49: vc49(0x20) = CONST 
    0xc4b: vc4b = ADD vc49(0x20), vc44
    0xc4f: vc4f(0x40) = CONST 
    0xc51: vc51 = MLOAD vc4f(0x40)
    0xc54: vc54 = SUB vc4b, vc51
    0xc56: LOG2 vc51, vc54, vc20(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vc1f
    0xc57: vc57(0x1) = CONST 
    0xc5e: JUMP v34d(0x36a)

    Begin block 0x36a
    prev=[0xbab], succ=[]
    =================================
    0x36b: v36b(0x40) = CONST 
    0x36d: v36d = MLOAD v36b(0x40)
    0x370: v370 = ISZERO vc57(0x1)
    0x371: v371 = ISZERO v370
    0x372: v372 = ISZERO v371
    0x373: v373 = ISZERO v372
    0x375: MSTORE v36d, v373
    0x376: v376(0x20) = CONST 
    0x378: v378 = ADD v376(0x20), v36d
    0x37c: v37c(0x40) = CONST 
    0x37e: v37e = MLOAD v37c(0x40)
    0x381: v381 = SUB v378, v37e
    0x383: RETURN v37e, v381

}

function sellPrice()() public {
    Begin block 0x384
    prev=[], succ=[0x38c, 0x390]
    =================================
    0x385: v385 = CALLVALUE 
    0x387: v387 = ISZERO v385
    0x388: v388(0x390) = CONST 
    0x38b: JUMPI v388(0x390), v387

    Begin block 0x38c
    prev=[0x384], succ=[]
    =================================
    0x38c: v38c(0x0) = CONST 
    0x38f: REVERT v38c(0x0), v38c(0x0)

    Begin block 0x390
    prev=[0x384], succ=[0xc5f]
    =================================
    0x392: v392(0x399) = CONST 
    0x395: v395(0xc5f) = CONST 
    0x398: JUMP v395(0xc5f)

    Begin block 0xc5f
    prev=[0x390], succ=[0x399]
    =================================
    0xc60: vc60(0x7) = CONST 
    0xc62: vc62 = SLOAD vc60(0x7)
    0xc64: JUMP v392(0x399)

    Begin block 0x399
    prev=[0xc5f], succ=[]
    =================================
    0x39a: v39a(0x40) = CONST 
    0x39c: v39c = MLOAD v39a(0x40)
    0x3a0: MSTORE v39c, vc62
    0x3a1: v3a1(0x20) = CONST 
    0x3a3: v3a3 = ADD v3a1(0x20), v39c
    0x3a7: v3a7(0x40) = CONST 
    0x3a9: v3a9 = MLOAD v3a7(0x40)
    0x3ac: v3ac = SUB v3a3, v3a9
    0x3ae: RETURN v3a9, v3ac

}

function balanceOf(address)() public {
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
    prev=[0x3af], succ=[0xc65]
    =================================
    0x3bd: v3bd(0x3f0) = CONST 
    0x3c0: v3c0(0x4) = CONST 
    0x3c3: v3c3 = CALLDATASIZE 
    0x3c4: v3c4 = SUB v3c3, v3c0(0x4)
    0x3c6: v3c6 = ADD v3c0(0x4), v3c4
    0x3ca: v3ca = CALLDATALOAD v3c0(0x4)
    0x3cb: v3cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e0: v3e0 = AND v3cb(0xffffffffffffffffffffffffffffffffffffffff), v3ca
    0x3e2: v3e2(0x20) = CONST 
    0x3e4: v3e4(0x24) = ADD v3e2(0x20), v3c0(0x4)
    0x3ec: v3ec(0xc65) = CONST 
    0x3ef: JUMP v3ec(0xc65)

    Begin block 0xc65
    prev=[0x3bb], succ=[0x3f0]
    =================================
    0xc66: vc66(0x5) = CONST 
    0xc68: vc68(0x20) = CONST 
    0xc6a: MSTORE vc68(0x20), vc66(0x5)
    0xc6c: vc6c(0x0) = CONST 
    0xc6e: MSTORE vc6c(0x0), v3e0
    0xc6f: vc6f(0x40) = CONST 
    0xc71: vc71(0x0) = CONST 
    0xc73: vc73 = SHA3 vc71(0x0), vc6f(0x40)
    0xc74: vc74(0x0) = CONST 
    0xc7a: vc7a = SLOAD vc73
    0xc7c: JUMP v3bd(0x3f0)

    Begin block 0x3f0
    prev=[0xc65], succ=[]
    =================================
    0x3f1: v3f1(0x40) = CONST 
    0x3f3: v3f3 = MLOAD v3f1(0x40)
    0x3f7: MSTORE v3f3, vc7a
    0x3f8: v3f8(0x20) = CONST 
    0x3fa: v3fa = ADD v3f8(0x20), v3f3
    0x3fe: v3fe(0x40) = CONST 
    0x400: v400 = MLOAD v3fe(0x40)
    0x403: v403 = SUB v3fa, v400
    0x405: RETURN v400, v403

}

function mintToken(address,uint256)() public {
    Begin block 0x406
    prev=[], succ=[0x40e, 0x412]
    =================================
    0x407: v407 = CALLVALUE 
    0x409: v409 = ISZERO v407
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x406], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x406], succ=[0xc7d]
    =================================
    0x414: v414(0x451) = CONST 
    0x417: v417(0x4) = CONST 
    0x41a: v41a = CALLDATASIZE 
    0x41b: v41b = SUB v41a, v417(0x4)
    0x41d: v41d = ADD v417(0x4), v41b
    0x421: v421 = CALLDATALOAD v417(0x4)
    0x422: v422(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x437: v437 = AND v422(0xffffffffffffffffffffffffffffffffffffffff), v421
    0x439: v439(0x20) = CONST 
    0x43b: v43b(0x24) = ADD v439(0x20), v417(0x4)
    0x441: v441 = CALLDATALOAD v43b(0x24)
    0x443: v443(0x20) = CONST 
    0x445: v445(0x44) = ADD v443(0x20), v43b(0x24)
    0x44d: v44d(0xc7d) = CONST 
    0x450: JUMP v44d(0xc7d)

    Begin block 0xc7d
    prev=[0x412], succ=[0xcd4, 0xcd8]
    =================================
    0xc7e: vc7e(0x0) = CONST 
    0xc82: vc82 = SLOAD vc7e(0x0)
    0xc84: vc84(0x100) = CONST 
    0xc87: vc87(0x1) = EXP vc84(0x100), vc7e(0x0)
    0xc89: vc89 = DIV vc82, vc87(0x1)
    0xc8a: vc8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9f: vc9f = AND vc8a(0xffffffffffffffffffffffffffffffffffffffff), vc89
    0xca0: vca0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb5: vcb5 = AND vca0(0xffffffffffffffffffffffffffffffffffffffff), vc9f
    0xcb6: vcb6 = CALLER 
    0xcb7: vcb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccc: vccc = AND vcb7(0xffffffffffffffffffffffffffffffffffffffff), vcb6
    0xccd: vccd = EQ vccc, vcb5
    0xcce: vcce = ISZERO vccd
    0xccf: vccf = ISZERO vcce
    0xcd0: vcd0(0xcd8) = CONST 
    0xcd3: JUMPI vcd0(0xcd8), vccf

    Begin block 0xcd4
    prev=[0xc7d], succ=[]
    =================================
    0xcd4: vcd4(0x0) = CONST 
    0xcd7: REVERT vcd4(0x0), vcd4(0x0)

    Begin block 0xcd8
    prev=[0xc7d], succ=[0x451]
    =================================
    0xcda: vcda(0x5) = CONST 
    0xcdc: vcdc(0x0) = CONST 
    0xcdf: vcdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf4: vcf4 = AND vcdf(0xffffffffffffffffffffffffffffffffffffffff), v437
    0xcf5: vcf5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0a: vd0a = AND vcf5(0xffffffffffffffffffffffffffffffffffffffff), vcf4
    0xd0c: MSTORE vcdc(0x0), vd0a
    0xd0d: vd0d(0x20) = CONST 
    0xd0f: vd0f(0x20) = ADD vd0d(0x20), vcdc(0x0)
    0xd12: MSTORE vd0f(0x20), vcda(0x5)
    0xd13: vd13(0x20) = CONST 
    0xd15: vd15(0x40) = ADD vd13(0x20), vd0f(0x20)
    0xd16: vd16(0x0) = CONST 
    0xd18: vd18 = SHA3 vd16(0x0), vd15(0x40)
    0xd19: vd19(0x0) = CONST 
    0xd1d: vd1d = SLOAD vd18
    0xd1e: vd1e = ADD vd1d, v441
    0xd24: SSTORE vd18, vd1e
    0xd27: vd27(0x4) = CONST 
    0xd29: vd29(0x0) = CONST 
    0xd2d: vd2d = SLOAD vd27(0x4)
    0xd2e: vd2e = ADD vd2d, v441
    0xd34: SSTORE vd27(0x4), vd2e
    0xd36: vd36 = ADDRESS 
    0xd37: vd37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4c: vd4c = AND vd37(0xffffffffffffffffffffffffffffffffffffffff), vd36
    0xd4d: vd4d(0x0) = CONST 
    0xd4f: vd4f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd71: vd71(0x40) = CONST 
    0xd73: vd73 = MLOAD vd71(0x40)
    0xd77: MSTORE vd73, v441
    0xd78: vd78(0x20) = CONST 
    0xd7a: vd7a = ADD vd78(0x20), vd73
    0xd7e: vd7e(0x40) = CONST 
    0xd80: vd80 = MLOAD vd7e(0x40)
    0xd83: vd83 = SUB vd7a, vd80
    0xd85: LOG3 vd80, vd83, vd4f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd4d(0x0), vd4c
    0xd87: vd87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9c: vd9c = AND vd87(0xffffffffffffffffffffffffffffffffffffffff), v437
    0xd9d: vd9d = ADDRESS 
    0xd9e: vd9e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb3: vdb3 = AND vd9e(0xffffffffffffffffffffffffffffffffffffffff), vd9d
    0xdb4: vdb4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xdd6: vdd6(0x40) = CONST 
    0xdd8: vdd8 = MLOAD vdd6(0x40)
    0xddc: MSTORE vdd8, v441
    0xddd: vddd(0x20) = CONST 
    0xddf: vddf = ADD vddd(0x20), vdd8
    0xde3: vde3(0x40) = CONST 
    0xde5: vde5 = MLOAD vde3(0x40)
    0xde8: vde8 = SUB vddf, vde5
    0xdea: LOG3 vde5, vde8, vdb4(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vdb3, vd9c
    0xded: JUMP v414(0x451)

    Begin block 0x451
    prev=[0xcd8], succ=[]
    =================================
    0x452: STOP 

}

function burnFrom(address,uint256)() public {
    Begin block 0x453
    prev=[], succ=[0x45b, 0x45f]
    =================================
    0x454: v454 = CALLVALUE 
    0x456: v456 = ISZERO v454
    0x457: v457(0x45f) = CONST 
    0x45a: JUMPI v457(0x45f), v456

    Begin block 0x45b
    prev=[0x453], succ=[]
    =================================
    0x45b: v45b(0x0) = CONST 
    0x45e: REVERT v45b(0x0), v45b(0x0)

    Begin block 0x45f
    prev=[0x453], succ=[0xdee]
    =================================
    0x461: v461(0x49e) = CONST 
    0x464: v464(0x4) = CONST 
    0x467: v467 = CALLDATASIZE 
    0x468: v468 = SUB v467, v464(0x4)
    0x46a: v46a = ADD v464(0x4), v468
    0x46e: v46e = CALLDATALOAD v464(0x4)
    0x46f: v46f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x484: v484 = AND v46f(0xffffffffffffffffffffffffffffffffffffffff), v46e
    0x486: v486(0x20) = CONST 
    0x488: v488(0x24) = ADD v486(0x20), v464(0x4)
    0x48e: v48e = CALLDATALOAD v488(0x24)
    0x490: v490(0x20) = CONST 
    0x492: v492(0x44) = ADD v490(0x20), v488(0x24)
    0x49a: v49a(0xdee) = CONST 
    0x49d: JUMP v49a(0xdee)

    Begin block 0xdee
    prev=[0x45f], succ=[0xe3a, 0xe3e]
    =================================
    0xdef: vdef(0x0) = CONST 
    0xdf2: vdf2(0x5) = CONST 
    0xdf4: vdf4(0x0) = CONST 
    0xdf7: vdf7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0c: ve0c = AND vdf7(0xffffffffffffffffffffffffffffffffffffffff), v484
    0xe0d: ve0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe22: ve22 = AND ve0d(0xffffffffffffffffffffffffffffffffffffffff), ve0c
    0xe24: MSTORE vdf4(0x0), ve22
    0xe25: ve25(0x20) = CONST 
    0xe27: ve27(0x20) = ADD ve25(0x20), vdf4(0x0)
    0xe2a: MSTORE ve27(0x20), vdf2(0x5)
    0xe2b: ve2b(0x20) = CONST 
    0xe2d: ve2d(0x40) = ADD ve2b(0x20), ve27(0x20)
    0xe2e: ve2e(0x0) = CONST 
    0xe30: ve30 = SHA3 ve2e(0x0), ve2d(0x40)
    0xe31: ve31 = SLOAD ve30
    0xe32: ve32 = LT ve31, v48e
    0xe33: ve33 = ISZERO ve32
    0xe34: ve34 = ISZERO ve33
    0xe35: ve35 = ISZERO ve34
    0xe36: ve36(0xe3e) = CONST 
    0xe39: JUMPI ve36(0xe3e), ve35

    Begin block 0xe3a
    prev=[0xdee], succ=[]
    =================================
    0xe3a: ve3a(0x0) = CONST 
    0xe3d: REVERT ve3a(0x0), ve3a(0x0)

    Begin block 0xe3e
    prev=[0xdee], succ=[0xec5, 0xec9]
    =================================
    0xe3f: ve3f(0x6) = CONST 
    0xe41: ve41(0x0) = CONST 
    0xe44: ve44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe59: ve59 = AND ve44(0xffffffffffffffffffffffffffffffffffffffff), v484
    0xe5a: ve5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6f: ve6f = AND ve5a(0xffffffffffffffffffffffffffffffffffffffff), ve59
    0xe71: MSTORE ve41(0x0), ve6f
    0xe72: ve72(0x20) = CONST 
    0xe74: ve74(0x20) = ADD ve72(0x20), ve41(0x0)
    0xe77: MSTORE ve74(0x20), ve3f(0x6)
    0xe78: ve78(0x20) = CONST 
    0xe7a: ve7a(0x40) = ADD ve78(0x20), ve74(0x20)
    0xe7b: ve7b(0x0) = CONST 
    0xe7d: ve7d = SHA3 ve7b(0x0), ve7a(0x40)
    0xe7e: ve7e(0x0) = CONST 
    0xe80: ve80 = CALLER 
    0xe81: ve81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe96: ve96 = AND ve81(0xffffffffffffffffffffffffffffffffffffffff), ve80
    0xe97: ve97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeac: veac = AND ve97(0xffffffffffffffffffffffffffffffffffffffff), ve96
    0xeae: MSTORE ve7e(0x0), veac
    0xeaf: veaf(0x20) = CONST 
    0xeb1: veb1(0x20) = ADD veaf(0x20), ve7e(0x0)
    0xeb4: MSTORE veb1(0x20), ve7d
    0xeb5: veb5(0x20) = CONST 
    0xeb7: veb7(0x40) = ADD veb5(0x20), veb1(0x20)
    0xeb8: veb8(0x0) = CONST 
    0xeba: veba = SHA3 veb8(0x0), veb7(0x40)
    0xebb: vebb = SLOAD veba
    0xebd: vebd = GT v48e, vebb
    0xebe: vebe = ISZERO vebd
    0xebf: vebf = ISZERO vebe
    0xec0: vec0 = ISZERO vebf
    0xec1: vec1(0xec9) = CONST 
    0xec4: JUMPI vec1(0xec9), vec0

    Begin block 0xec5
    prev=[0xe3e], succ=[]
    =================================
    0xec5: vec5(0x0) = CONST 
    0xec8: REVERT vec5(0x0), vec5(0x0)

    Begin block 0xec9
    prev=[0xe3e], succ=[0x49e]
    =================================
    0xecb: vecb(0x5) = CONST 
    0xecd: vecd(0x0) = CONST 
    0xed0: ved0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee5: vee5 = AND ved0(0xffffffffffffffffffffffffffffffffffffffff), v484
    0xee6: vee6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefb: vefb = AND vee6(0xffffffffffffffffffffffffffffffffffffffff), vee5
    0xefd: MSTORE vecd(0x0), vefb
    0xefe: vefe(0x20) = CONST 
    0xf00: vf00(0x20) = ADD vefe(0x20), vecd(0x0)
    0xf03: MSTORE vf00(0x20), vecb(0x5)
    0xf04: vf04(0x20) = CONST 
    0xf06: vf06(0x40) = ADD vf04(0x20), vf00(0x20)
    0xf07: vf07(0x0) = CONST 
    0xf09: vf09 = SHA3 vf07(0x0), vf06(0x40)
    0xf0a: vf0a(0x0) = CONST 
    0xf0e: vf0e = SLOAD vf09
    0xf0f: vf0f = SUB vf0e, v48e
    0xf15: SSTORE vf09, vf0f
    0xf18: vf18(0x6) = CONST 
    0xf1a: vf1a(0x0) = CONST 
    0xf1d: vf1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf32: vf32 = AND vf1d(0xffffffffffffffffffffffffffffffffffffffff), v484
    0xf33: vf33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf48: vf48 = AND vf33(0xffffffffffffffffffffffffffffffffffffffff), vf32
    0xf4a: MSTORE vf1a(0x0), vf48
    0xf4b: vf4b(0x20) = CONST 
    0xf4d: vf4d(0x20) = ADD vf4b(0x20), vf1a(0x0)
    0xf50: MSTORE vf4d(0x20), vf18(0x6)
    0xf51: vf51(0x20) = CONST 
    0xf53: vf53(0x40) = ADD vf51(0x20), vf4d(0x20)
    0xf54: vf54(0x0) = CONST 
    0xf56: vf56 = SHA3 vf54(0x0), vf53(0x40)
    0xf57: vf57(0x0) = CONST 
    0xf59: vf59 = CALLER 
    0xf5a: vf5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6f: vf6f = AND vf5a(0xffffffffffffffffffffffffffffffffffffffff), vf59
    0xf70: vf70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf85: vf85 = AND vf70(0xffffffffffffffffffffffffffffffffffffffff), vf6f
    0xf87: MSTORE vf57(0x0), vf85
    0xf88: vf88(0x20) = CONST 
    0xf8a: vf8a(0x20) = ADD vf88(0x20), vf57(0x0)
    0xf8d: MSTORE vf8a(0x20), vf56
    0xf8e: vf8e(0x20) = CONST 
    0xf90: vf90(0x40) = ADD vf8e(0x20), vf8a(0x20)
    0xf91: vf91(0x0) = CONST 
    0xf93: vf93 = SHA3 vf91(0x0), vf90(0x40)
    0xf94: vf94(0x0) = CONST 
    0xf98: vf98 = SLOAD vf93
    0xf99: vf99 = SUB vf98, v48e
    0xf9f: SSTORE vf93, vf99
    0xfa2: vfa2(0x4) = CONST 
    0xfa4: vfa4(0x0) = CONST 
    0xfa8: vfa8 = SLOAD vfa2(0x4)
    0xfa9: vfa9 = SUB vfa8, v48e
    0xfaf: SSTORE vfa2(0x4), vfa9
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc7: vfc7 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), v484
    0xfc8: vfc8(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xfea: vfea(0x40) = CONST 
    0xfec: vfec = MLOAD vfea(0x40)
    0xff0: MSTORE vfec, v48e
    0xff1: vff1(0x20) = CONST 
    0xff3: vff3 = ADD vff1(0x20), vfec
    0xff7: vff7(0x40) = CONST 
    0xff9: vff9 = MLOAD vff7(0x40)
    0xffc: vffc = SUB vff3, vff9
    0xffe: LOG2 vff9, vffc, vfc8(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vfc7
    0xfff: vfff(0x1) = CONST 
    0x1007: JUMP v461(0x49e)

    Begin block 0x49e
    prev=[0xec9], succ=[]
    =================================
    0x49f: v49f(0x40) = CONST 
    0x4a1: v4a1 = MLOAD v49f(0x40)
    0x4a4: v4a4 = ISZERO vfff(0x1)
    0x4a5: v4a5 = ISZERO v4a4
    0x4a6: v4a6 = ISZERO v4a5
    0x4a7: v4a7 = ISZERO v4a6
    0x4a9: MSTORE v4a1, v4a7
    0x4aa: v4aa(0x20) = CONST 
    0x4ac: v4ac = ADD v4aa(0x20), v4a1
    0x4b0: v4b0(0x40) = CONST 
    0x4b2: v4b2 = MLOAD v4b0(0x40)
    0x4b5: v4b5 = SUB v4ac, v4b2
    0x4b7: RETURN v4b2, v4b5

}

function buyPrice()() public {
    Begin block 0x4b8
    prev=[], succ=[0x4c0, 0x4c4]
    =================================
    0x4b9: v4b9 = CALLVALUE 
    0x4bb: v4bb = ISZERO v4b9
    0x4bc: v4bc(0x4c4) = CONST 
    0x4bf: JUMPI v4bc(0x4c4), v4bb

    Begin block 0x4c0
    prev=[0x4b8], succ=[]
    =================================
    0x4c0: v4c0(0x0) = CONST 
    0x4c3: REVERT v4c0(0x0), v4c0(0x0)

    Begin block 0x4c4
    prev=[0x4b8], succ=[0x1008]
    =================================
    0x4c6: v4c6(0x4cd) = CONST 
    0x4c9: v4c9(0x1008) = CONST 
    0x4cc: JUMP v4c9(0x1008)

    Begin block 0x1008
    prev=[0x4c4], succ=[0x4cd]
    =================================
    0x1009: v1009(0x8) = CONST 
    0x100b: v100b = SLOAD v1009(0x8)
    0x100d: JUMP v4c6(0x4cd)

    Begin block 0x4cd
    prev=[0x1008], succ=[]
    =================================
    0x4ce: v4ce(0x40) = CONST 
    0x4d0: v4d0 = MLOAD v4ce(0x40)
    0x4d4: MSTORE v4d0, v100b
    0x4d5: v4d5(0x20) = CONST 
    0x4d7: v4d7 = ADD v4d5(0x20), v4d0
    0x4db: v4db(0x40) = CONST 
    0x4dd: v4dd = MLOAD v4db(0x40)
    0x4e0: v4e0 = SUB v4d7, v4dd
    0x4e2: RETURN v4dd, v4e0

}

function owner()() public {
    Begin block 0x4e3
    prev=[], succ=[0x4eb, 0x4ef]
    =================================
    0x4e4: v4e4 = CALLVALUE 
    0x4e6: v4e6 = ISZERO v4e4
    0x4e7: v4e7(0x4ef) = CONST 
    0x4ea: JUMPI v4e7(0x4ef), v4e6

    Begin block 0x4eb
    prev=[0x4e3], succ=[]
    =================================
    0x4eb: v4eb(0x0) = CONST 
    0x4ee: REVERT v4eb(0x0), v4eb(0x0)

    Begin block 0x4ef
    prev=[0x4e3], succ=[0x100e]
    =================================
    0x4f1: v4f1(0x4f8) = CONST 
    0x4f4: v4f4(0x100e) = CONST 
    0x4f7: JUMP v4f4(0x100e)

    Begin block 0x100e
    prev=[0x4ef], succ=[0x4f8]
    =================================
    0x100f: v100f(0x0) = CONST 
    0x1013: v1013 = SLOAD v100f(0x0)
    0x1015: v1015(0x100) = CONST 
    0x1018: v1018(0x1) = EXP v1015(0x100), v100f(0x0)
    0x101a: v101a = DIV v1013, v1018(0x1)
    0x101b: v101b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1030: v1030 = AND v101b(0xffffffffffffffffffffffffffffffffffffffff), v101a
    0x1032: JUMP v4f1(0x4f8)

    Begin block 0x4f8
    prev=[0x100e], succ=[]
    =================================
    0x4f9: v4f9(0x40) = CONST 
    0x4fb: v4fb = MLOAD v4f9(0x40)
    0x4fe: v4fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x513: v513 = AND v4fe(0xffffffffffffffffffffffffffffffffffffffff), v1030
    0x514: v514(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x529: v529 = AND v514(0xffffffffffffffffffffffffffffffffffffffff), v513
    0x52b: MSTORE v4fb, v529
    0x52c: v52c(0x20) = CONST 
    0x52e: v52e = ADD v52c(0x20), v4fb
    0x532: v532(0x40) = CONST 
    0x534: v534 = MLOAD v532(0x40)
    0x537: v537 = SUB v52e, v534
    0x539: RETURN v534, v537

}

function symbol()() public {
    Begin block 0x53a
    prev=[], succ=[0x542, 0x546]
    =================================
    0x53b: v53b = CALLVALUE 
    0x53d: v53d = ISZERO v53b
    0x53e: v53e(0x546) = CONST 
    0x541: JUMPI v53e(0x546), v53d

    Begin block 0x542
    prev=[0x53a], succ=[]
    =================================
    0x542: v542(0x0) = CONST 
    0x545: REVERT v542(0x0), v542(0x0)

    Begin block 0x546
    prev=[0x53a], succ=[0x54f]
    =================================
    0x548: v548(0x54f) = CONST 
    0x54b: v54b(0x1033) = CONST 
    0x54e: v54e_0, v54e_1 = CALLPRIVATE v54b(0x1033), v548(0x54f)

    Begin block 0x54f
    prev=[0x546], succ=[0x574]
    =================================
    0x550: v550(0x40) = CONST 
    0x552: v552 = MLOAD v550(0x40)
    0x555: v555(0x20) = CONST 
    0x557: v557 = ADD v555(0x20), v552
    0x55a: v55a = SUB v557, v552
    0x55c: MSTORE v552, v55a
    0x560: v560 = MLOAD v54e_0
    0x562: MSTORE v557, v560
    0x563: v563(0x20) = CONST 
    0x565: v565 = ADD v563(0x20), v557
    0x569: v569 = MLOAD v54e_0
    0x56b: v56b(0x20) = CONST 
    0x56d: v56d = ADD v56b(0x20), v54e_0
    0x572: v572(0x0) = CONST 
    0x43b0: v43b0(0x574) = CONST 
    0x43d0: JUMP v43b0(0x574)

    Begin block 0x574
    prev=[0x54f, 0x57d], succ=[0x57d, 0x58f]
    =================================
    0x574_0x0: v574_0 = PHI v572(0x0), v588
    0x577: v577 = LT v574_0, v569
    0x578: v578 = ISZERO v577
    0x579: v579(0x58f) = CONST 
    0x57c: JUMPI v579(0x58f), v578

    Begin block 0x57d
    prev=[0x574], succ=[0x574]
    =================================
    0x57d_0x0: v57d_0 = PHI v572(0x0), v588
    0x57f: v57f = ADD v56d, v57d_0
    0x580: v580 = MLOAD v57f
    0x583: v583 = ADD v565, v57d_0
    0x584: MSTORE v583, v580
    0x585: v585(0x20) = CONST 
    0x588: v588 = ADD v57d_0, v585(0x20)
    0x58b: v58b(0x574) = CONST 
    0x58e: JUMP v58b(0x574)

    Begin block 0x58f
    prev=[0x574], succ=[0x5a3, 0x5bc]
    =================================
    0x598: v598 = ADD v569, v565
    0x59a: v59a(0x1f) = CONST 
    0x59c: v59c = AND v59a(0x1f), v569
    0x59e: v59e = ISZERO v59c
    0x59f: v59f(0x5bc) = CONST 
    0x5a2: JUMPI v59f(0x5bc), v59e

    Begin block 0x5a3
    prev=[0x58f], succ=[0x5bc]
    =================================
    0x5a5: v5a5 = SUB v598, v59c
    0x5a7: v5a7 = MLOAD v5a5
    0x5a8: v5a8(0x1) = CONST 
    0x5ab: v5ab(0x20) = CONST 
    0x5ad: v5ad = SUB v5ab(0x20), v59c
    0x5ae: v5ae(0x100) = CONST 
    0x5b1: v5b1 = EXP v5ae(0x100), v5ad
    0x5b2: v5b2 = SUB v5b1, v5a8(0x1)
    0x5b3: v5b3 = NOT v5b2
    0x5b4: v5b4 = AND v5b3, v5a7
    0x5b6: MSTORE v5a5, v5b4
    0x5b7: v5b7(0x20) = CONST 
    0x5b9: v5b9 = ADD v5b7(0x20), v5a5
    0x4db0: v4db0(0x5bc) = CONST 
    0x4dd0: JUMP v4db0(0x5bc)

    Begin block 0x5bc
    prev=[0x58f, 0x5a3], succ=[]
    =================================
    0x5bc_0x1: v5bc_1 = PHI v598, v5b9
    0x5c2: v5c2(0x40) = CONST 
    0x5c4: v5c4 = MLOAD v5c2(0x40)
    0x5c7: v5c7 = SUB v5bc_1, v5c4
    0x5c9: RETURN v5c4, v5c7

}

function buy()() public {
    Begin block 0x5ca
    prev=[], succ=[0x5d2]
    =================================
    0x5cb: v5cb(0x5d2) = CONST 
    0x5ce: v5ce(0x85d) = CONST 
    0x5d1: CALLPRIVATE v5ce(0x85d), v5cb(0x5d2)

    Begin block 0x5d2
    prev=[0x5ca], succ=[]
    =================================
    0x5d3: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x5d4
    prev=[], succ=[0x5dc, 0x5e0]
    =================================
    0x5d5: v5d5 = CALLVALUE 
    0x5d7: v5d7 = ISZERO v5d5
    0x5d8: v5d8(0x5e0) = CONST 
    0x5db: JUMPI v5d8(0x5e0), v5d7

    Begin block 0x5dc
    prev=[0x5d4], succ=[]
    =================================
    0x5dc: v5dc(0x0) = CONST 
    0x5df: REVERT v5dc(0x0), v5dc(0x0)

    Begin block 0x5e0
    prev=[0x5d4], succ=[0x61f]
    =================================
    0x5e2: v5e2(0x61f) = CONST 
    0x5e5: v5e5(0x4) = CONST 
    0x5e8: v5e8 = CALLDATASIZE 
    0x5e9: v5e9 = SUB v5e8, v5e5(0x4)
    0x5eb: v5eb = ADD v5e5(0x4), v5e9
    0x5ef: v5ef = CALLDATALOAD v5e5(0x4)
    0x5f0: v5f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x605: v605 = AND v5f0(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0x607: v607(0x20) = CONST 
    0x609: v609(0x24) = ADD v607(0x20), v5e5(0x4)
    0x60f: v60f = CALLDATALOAD v609(0x24)
    0x611: v611(0x20) = CONST 
    0x613: v613(0x44) = ADD v611(0x20), v609(0x24)
    0x61b: v61b(0x10d1) = CONST 
    0x61e: CALLPRIVATE v61b(0x10d1), v60f, v605, v5e2(0x61f)

    Begin block 0x61f
    prev=[0x5e0], succ=[]
    =================================
    0x620: STOP 

}

function frozenAccount(address)() public {
    Begin block 0x621
    prev=[], succ=[0x629, 0x62d]
    =================================
    0x622: v622 = CALLVALUE 
    0x624: v624 = ISZERO v622
    0x625: v625(0x62d) = CONST 
    0x628: JUMPI v625(0x62d), v624

    Begin block 0x629
    prev=[0x621], succ=[]
    =================================
    0x629: v629(0x0) = CONST 
    0x62c: REVERT v629(0x0), v629(0x0)

    Begin block 0x62d
    prev=[0x621], succ=[0x10e0]
    =================================
    0x62f: v62f(0x662) = CONST 
    0x632: v632(0x4) = CONST 
    0x635: v635 = CALLDATASIZE 
    0x636: v636 = SUB v635, v632(0x4)
    0x638: v638 = ADD v632(0x4), v636
    0x63c: v63c = CALLDATALOAD v632(0x4)
    0x63d: v63d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x652: v652 = AND v63d(0xffffffffffffffffffffffffffffffffffffffff), v63c
    0x654: v654(0x20) = CONST 
    0x656: v656(0x24) = ADD v654(0x20), v632(0x4)
    0x65e: v65e(0x10e0) = CONST 
    0x661: JUMP v65e(0x10e0)

    Begin block 0x10e0
    prev=[0x62d], succ=[0x662]
    =================================
    0x10e1: v10e1(0x9) = CONST 
    0x10e3: v10e3(0x20) = CONST 
    0x10e5: MSTORE v10e3(0x20), v10e1(0x9)
    0x10e7: v10e7(0x0) = CONST 
    0x10e9: MSTORE v10e7(0x0), v652
    0x10ea: v10ea(0x40) = CONST 
    0x10ec: v10ec(0x0) = CONST 
    0x10ee: v10ee = SHA3 v10ec(0x0), v10ea(0x40)
    0x10ef: v10ef(0x0) = CONST 
    0x10f3: v10f3 = SLOAD v10ee
    0x10f5: v10f5(0x100) = CONST 
    0x10f8: v10f8(0x1) = EXP v10f5(0x100), v10ef(0x0)
    0x10fa: v10fa = DIV v10f3, v10f8(0x1)
    0x10fb: v10fb(0xff) = CONST 
    0x10fd: v10fd = AND v10fb(0xff), v10fa
    0x10ff: JUMP v62f(0x662)

    Begin block 0x662
    prev=[0x10e0], succ=[]
    =================================
    0x663: v663(0x40) = CONST 
    0x665: v665 = MLOAD v663(0x40)
    0x668: v668 = ISZERO v10fd
    0x669: v669 = ISZERO v668
    0x66a: v66a = ISZERO v669
    0x66b: v66b = ISZERO v66a
    0x66d: MSTORE v665, v66b
    0x66e: v66e(0x20) = CONST 
    0x670: v670 = ADD v66e(0x20), v665
    0x674: v674(0x40) = CONST 
    0x676: v676 = MLOAD v674(0x40)
    0x679: v679 = SUB v670, v676
    0x67b: RETURN v676, v679

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x67c
    prev=[], succ=[0x684, 0x688]
    =================================
    0x67d: v67d = CALLVALUE 
    0x67f: v67f = ISZERO v67d
    0x680: v680(0x688) = CONST 
    0x683: JUMPI v680(0x688), v67f

    Begin block 0x684
    prev=[0x67c], succ=[]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: REVERT v684(0x0), v684(0x0)

    Begin block 0x688
    prev=[0x67c], succ=[0x70d]
    =================================
    0x68a: v68a(0x70d) = CONST 
    0x68d: v68d(0x4) = CONST 
    0x690: v690 = CALLDATASIZE 
    0x691: v691 = SUB v690, v68d(0x4)
    0x693: v693 = ADD v68d(0x4), v691
    0x697: v697 = CALLDATALOAD v68d(0x4)
    0x698: v698(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ad: v6ad = AND v698(0xffffffffffffffffffffffffffffffffffffffff), v697
    0x6af: v6af(0x20) = CONST 
    0x6b1: v6b1(0x24) = ADD v6af(0x20), v68d(0x4)
    0x6b7: v6b7 = CALLDATALOAD v6b1(0x24)
    0x6b9: v6b9(0x20) = CONST 
    0x6bb: v6bb(0x44) = ADD v6b9(0x20), v6b1(0x24)
    0x6c1: v6c1 = CALLDATALOAD v6bb(0x44)
    0x6c3: v6c3(0x20) = CONST 
    0x6c5: v6c5(0x64) = ADD v6c3(0x20), v6bb(0x44)
    0x6c8: v6c8 = ADD v68d(0x4), v6c1
    0x6ca: v6ca = CALLDATALOAD v6c8
    0x6cc: v6cc(0x20) = CONST 
    0x6ce: v6ce = ADD v6cc(0x20), v6c8
    0x6d2: v6d2(0x1f) = CONST 
    0x6d4: v6d4 = ADD v6d2(0x1f), v6ca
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
    0x6ee: MSTORE v6e0, v6ca
    0x6ef: v6ef(0x20) = CONST 
    0x6f1: v6f1 = ADD v6ef(0x20), v6e0
    0x6f7: CALLDATACOPY v6f1, v6ce, v6ca
    0x6f9: v6f9 = ADD v6f1, v6ca
    0x709: v709(0x1100) = CONST 
    0x70c: v70c_0 = CALLPRIVATE v709(0x1100), v6e0, v6b7, v6ad, v68a(0x70d)

    Begin block 0x70d
    prev=[0x688], succ=[]
    =================================
    0x70e: v70e(0x40) = CONST 
    0x710: v710 = MLOAD v70e(0x40)
    0x713: v713 = ISZERO v70c_0
    0x714: v714 = ISZERO v713
    0x715: v715 = ISZERO v714
    0x716: v716 = ISZERO v715
    0x718: MSTORE v710, v716
    0x719: v719(0x20) = CONST 
    0x71b: v71b = ADD v719(0x20), v710
    0x71f: v71f(0x40) = CONST 
    0x721: v721 = MLOAD v71f(0x40)
    0x724: v724 = SUB v71b, v721
    0x726: RETURN v721, v724

}

function allowance(address,address)() public {
    Begin block 0x727
    prev=[], succ=[0x72f, 0x733]
    =================================
    0x728: v728 = CALLVALUE 
    0x72a: v72a = ISZERO v728
    0x72b: v72b(0x733) = CONST 
    0x72e: JUMPI v72b(0x733), v72a

    Begin block 0x72f
    prev=[0x727], succ=[]
    =================================
    0x72f: v72f(0x0) = CONST 
    0x732: REVERT v72f(0x0), v72f(0x0)

    Begin block 0x733
    prev=[0x727], succ=[0x1283]
    =================================
    0x735: v735(0x788) = CONST 
    0x738: v738(0x4) = CONST 
    0x73b: v73b = CALLDATASIZE 
    0x73c: v73c = SUB v73b, v738(0x4)
    0x73e: v73e = ADD v738(0x4), v73c
    0x742: v742 = CALLDATALOAD v738(0x4)
    0x743: v743(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x758: v758 = AND v743(0xffffffffffffffffffffffffffffffffffffffff), v742
    0x75a: v75a(0x20) = CONST 
    0x75c: v75c(0x24) = ADD v75a(0x20), v738(0x4)
    0x762: v762 = CALLDATALOAD v75c(0x24)
    0x763: v763(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x778: v778 = AND v763(0xffffffffffffffffffffffffffffffffffffffff), v762
    0x77a: v77a(0x20) = CONST 
    0x77c: v77c(0x44) = ADD v77a(0x20), v75c(0x24)
    0x784: v784(0x1283) = CONST 
    0x787: JUMP v784(0x1283)

    Begin block 0x1283
    prev=[0x733], succ=[0x788]
    =================================
    0x1284: v1284(0x6) = CONST 
    0x1286: v1286(0x20) = CONST 
    0x1288: MSTORE v1286(0x20), v1284(0x6)
    0x128a: v128a(0x0) = CONST 
    0x128c: MSTORE v128a(0x0), v758
    0x128d: v128d(0x40) = CONST 
    0x128f: v128f(0x0) = CONST 
    0x1291: v1291 = SHA3 v128f(0x0), v128d(0x40)
    0x1292: v1292(0x20) = CONST 
    0x1294: MSTORE v1292(0x20), v1291
    0x1296: v1296(0x0) = CONST 
    0x1298: MSTORE v1296(0x0), v778
    0x1299: v1299(0x40) = CONST 
    0x129b: v129b(0x0) = CONST 
    0x129d: v129d = SHA3 v129b(0x0), v1299(0x40)
    0x129e: v129e(0x0) = CONST 
    0x12a5: v12a5 = SLOAD v129d
    0x12a7: JUMP v735(0x788)

    Begin block 0x788
    prev=[0x1283], succ=[]
    =================================
    0x789: v789(0x40) = CONST 
    0x78b: v78b = MLOAD v789(0x40)
    0x78f: MSTORE v78b, v12a5
    0x790: v790(0x20) = CONST 
    0x792: v792 = ADD v790(0x20), v78b
    0x796: v796(0x40) = CONST 
    0x798: v798 = MLOAD v796(0x40)
    0x79b: v79b = SUB v792, v798
    0x79d: RETURN v798, v79b

}

function sell(uint256)() public {
    Begin block 0x79e
    prev=[], succ=[0x7a6, 0x7aa]
    =================================
    0x79f: v79f = CALLVALUE 
    0x7a1: v7a1 = ISZERO v79f
    0x7a2: v7a2(0x7aa) = CONST 
    0x7a5: JUMPI v7a2(0x7aa), v7a1

    Begin block 0x7a6
    prev=[0x79e], succ=[]
    =================================
    0x7a6: v7a6(0x0) = CONST 
    0x7a9: REVERT v7a6(0x0), v7a6(0x0)

    Begin block 0x7aa
    prev=[0x79e], succ=[0x7c9]
    =================================
    0x7ac: v7ac(0x7c9) = CONST 
    0x7af: v7af(0x4) = CONST 
    0x7b2: v7b2 = CALLDATASIZE 
    0x7b3: v7b3 = SUB v7b2, v7af(0x4)
    0x7b5: v7b5 = ADD v7af(0x4), v7b3
    0x7b9: v7b9 = CALLDATALOAD v7af(0x4)
    0x7bb: v7bb(0x20) = CONST 
    0x7bd: v7bd(0x24) = ADD v7bb(0x20), v7af(0x4)
    0x7c5: v7c5(0x12a8) = CONST 
    0x7c8: CALLPRIVATE v7c5(0x12a8), v7b9, v7ac(0x7c9)

    Begin block 0x7c9
    prev=[0x7aa], succ=[]
    =================================
    0x7ca: STOP 

}

function freezeAccount(address,bool)() public {
    Begin block 0x7cb
    prev=[], succ=[0x7d3, 0x7d7]
    =================================
    0x7cc: v7cc = CALLVALUE 
    0x7ce: v7ce = ISZERO v7cc
    0x7cf: v7cf(0x7d7) = CONST 
    0x7d2: JUMPI v7cf(0x7d7), v7ce

    Begin block 0x7d3
    prev=[0x7cb], succ=[]
    =================================
    0x7d3: v7d3(0x0) = CONST 
    0x7d6: REVERT v7d3(0x0), v7d3(0x0)

    Begin block 0x7d7
    prev=[0x7cb], succ=[0x132b]
    =================================
    0x7d9: v7d9(0x818) = CONST 
    0x7dc: v7dc(0x4) = CONST 
    0x7df: v7df = CALLDATASIZE 
    0x7e0: v7e0 = SUB v7df, v7dc(0x4)
    0x7e2: v7e2 = ADD v7dc(0x4), v7e0
    0x7e6: v7e6 = CALLDATALOAD v7dc(0x4)
    0x7e7: v7e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fc: v7fc = AND v7e7(0xffffffffffffffffffffffffffffffffffffffff), v7e6
    0x7fe: v7fe(0x20) = CONST 
    0x800: v800(0x24) = ADD v7fe(0x20), v7dc(0x4)
    0x806: v806 = CALLDATALOAD v800(0x24)
    0x807: v807 = ISZERO v806
    0x808: v808 = ISZERO v807
    0x80a: v80a(0x20) = CONST 
    0x80c: v80c(0x44) = ADD v80a(0x20), v800(0x24)
    0x814: v814(0x132b) = CONST 
    0x817: JUMP v814(0x132b)

    Begin block 0x132b
    prev=[0x7d7], succ=[0x1382, 0x1386]
    =================================
    0x132c: v132c(0x0) = CONST 
    0x1330: v1330 = SLOAD v132c(0x0)
    0x1332: v1332(0x100) = CONST 
    0x1335: v1335(0x1) = EXP v1332(0x100), v132c(0x0)
    0x1337: v1337 = DIV v1330, v1335(0x1)
    0x1338: v1338(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x134d: v134d = AND v1338(0xffffffffffffffffffffffffffffffffffffffff), v1337
    0x134e: v134e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1363: v1363 = AND v134e(0xffffffffffffffffffffffffffffffffffffffff), v134d
    0x1364: v1364 = CALLER 
    0x1365: v1365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137a: v137a = AND v1365(0xffffffffffffffffffffffffffffffffffffffff), v1364
    0x137b: v137b = EQ v137a, v1363
    0x137c: v137c = ISZERO v137b
    0x137d: v137d = ISZERO v137c
    0x137e: v137e(0x1386) = CONST 
    0x1381: JUMPI v137e(0x1386), v137d

    Begin block 0x1382
    prev=[0x132b], succ=[]
    =================================
    0x1382: v1382(0x0) = CONST 
    0x1385: REVERT v1382(0x0), v1382(0x0)

    Begin block 0x1386
    prev=[0x132b], succ=[0x818]
    =================================
    0x1388: v1388(0x9) = CONST 
    0x138a: v138a(0x0) = CONST 
    0x138d: v138d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a2: v13a2 = AND v138d(0xffffffffffffffffffffffffffffffffffffffff), v7fc
    0x13a3: v13a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b8: v13b8 = AND v13a3(0xffffffffffffffffffffffffffffffffffffffff), v13a2
    0x13ba: MSTORE v138a(0x0), v13b8
    0x13bb: v13bb(0x20) = CONST 
    0x13bd: v13bd(0x20) = ADD v13bb(0x20), v138a(0x0)
    0x13c0: MSTORE v13bd(0x20), v1388(0x9)
    0x13c1: v13c1(0x20) = CONST 
    0x13c3: v13c3(0x40) = ADD v13c1(0x20), v13bd(0x20)
    0x13c4: v13c4(0x0) = CONST 
    0x13c6: v13c6 = SHA3 v13c4(0x0), v13c3(0x40)
    0x13c7: v13c7(0x0) = CONST 
    0x13c9: v13c9(0x100) = CONST 
    0x13cc: v13cc(0x1) = EXP v13c9(0x100), v13c7(0x0)
    0x13ce: v13ce = SLOAD v13c6
    0x13d0: v13d0(0xff) = CONST 
    0x13d2: v13d2(0xff) = MUL v13d0(0xff), v13cc(0x1)
    0x13d3: v13d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v13d2(0xff)
    0x13d4: v13d4 = AND v13d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v13ce
    0x13d7: v13d7 = ISZERO v808
    0x13d8: v13d8 = ISZERO v13d7
    0x13d9: v13d9 = MUL v13d8, v13cc(0x1)
    0x13da: v13da = OR v13d9, v13d4
    0x13dc: SSTORE v13c6, v13da
    0x13de: v13de(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0x1401: v1401(0x40) = CONST 
    0x1403: v1403 = MLOAD v1401(0x40)
    0x1406: v1406(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141b: v141b = AND v1406(0xffffffffffffffffffffffffffffffffffffffff), v7fc
    0x141c: v141c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1431: v1431 = AND v141c(0xffffffffffffffffffffffffffffffffffffffff), v141b
    0x1433: MSTORE v1403, v1431
    0x1434: v1434(0x20) = CONST 
    0x1436: v1436 = ADD v1434(0x20), v1403
    0x1438: v1438 = ISZERO v808
    0x1439: v1439 = ISZERO v1438
    0x143a: v143a = ISZERO v1439
    0x143b: v143b = ISZERO v143a
    0x143d: MSTORE v1436, v143b
    0x143e: v143e(0x20) = CONST 
    0x1440: v1440 = ADD v143e(0x20), v1436
    0x1445: v1445(0x40) = CONST 
    0x1447: v1447 = MLOAD v1445(0x40)
    0x144a: v144a = SUB v1440, v1447
    0x144c: LOG1 v1447, v144a, v13de(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0x144f: JUMP v7d9(0x818)

    Begin block 0x818
    prev=[0x1386], succ=[]
    =================================
    0x819: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x81a
    prev=[], succ=[0x822, 0x826]
    =================================
    0x81b: v81b = CALLVALUE 
    0x81d: v81d = ISZERO v81b
    0x81e: v81e(0x826) = CONST 
    0x821: JUMPI v81e(0x826), v81d

    Begin block 0x822
    prev=[0x81a], succ=[]
    =================================
    0x822: v822(0x0) = CONST 
    0x825: REVERT v822(0x0), v822(0x0)

    Begin block 0x826
    prev=[0x81a], succ=[0x1450]
    =================================
    0x828: v828(0x85b) = CONST 
    0x82b: v82b(0x4) = CONST 
    0x82e: v82e = CALLDATASIZE 
    0x82f: v82f = SUB v82e, v82b(0x4)
    0x831: v831 = ADD v82b(0x4), v82f
    0x835: v835 = CALLDATALOAD v82b(0x4)
    0x836: v836(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84b: v84b = AND v836(0xffffffffffffffffffffffffffffffffffffffff), v835
    0x84d: v84d(0x20) = CONST 
    0x84f: v84f(0x24) = ADD v84d(0x20), v82b(0x4)
    0x857: v857(0x1450) = CONST 
    0x85a: JUMP v857(0x1450)

    Begin block 0x1450
    prev=[0x826], succ=[0x14a7, 0x14ab]
    =================================
    0x1451: v1451(0x0) = CONST 
    0x1455: v1455 = SLOAD v1451(0x0)
    0x1457: v1457(0x100) = CONST 
    0x145a: v145a(0x1) = EXP v1457(0x100), v1451(0x0)
    0x145c: v145c = DIV v1455, v145a(0x1)
    0x145d: v145d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1472: v1472 = AND v145d(0xffffffffffffffffffffffffffffffffffffffff), v145c
    0x1473: v1473(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1488: v1488 = AND v1473(0xffffffffffffffffffffffffffffffffffffffff), v1472
    0x1489: v1489 = CALLER 
    0x148a: v148a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x149f: v149f = AND v148a(0xffffffffffffffffffffffffffffffffffffffff), v1489
    0x14a0: v14a0 = EQ v149f, v1488
    0x14a1: v14a1 = ISZERO v14a0
    0x14a2: v14a2 = ISZERO v14a1
    0x14a3: v14a3(0x14ab) = CONST 
    0x14a6: JUMPI v14a3(0x14ab), v14a2

    Begin block 0x14a7
    prev=[0x1450], succ=[]
    =================================
    0x14a7: v14a7(0x0) = CONST 
    0x14aa: REVERT v14a7(0x0), v14a7(0x0)

    Begin block 0x14ab
    prev=[0x1450], succ=[0x85b]
    =================================
    0x14ad: v14ad(0x0) = CONST 
    0x14b0: v14b0(0x100) = CONST 
    0x14b3: v14b3(0x1) = EXP v14b0(0x100), v14ad(0x0)
    0x14b5: v14b5 = SLOAD v14ad(0x0)
    0x14b7: v14b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14cc: v14cc(0xffffffffffffffffffffffffffffffffffffffff) = MUL v14b7(0xffffffffffffffffffffffffffffffffffffffff), v14b3(0x1)
    0x14cd: v14cd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v14cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x14ce: v14ce = AND v14cd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v14b5
    0x14d1: v14d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e6: v14e6 = AND v14d1(0xffffffffffffffffffffffffffffffffffffffff), v84b
    0x14e7: v14e7 = MUL v14e6, v14b3(0x1)
    0x14e8: v14e8 = OR v14e7, v14ce
    0x14ea: SSTORE v14ad(0x0), v14e8
    0x14ed: JUMP v828(0x85b)

    Begin block 0x85b
    prev=[0x14ab], succ=[]
    =================================
    0x85c: STOP 

}

function 0x85d(v85darg0) private {
    Begin block 0x85d
    prev=[], succ=[0x86b, 0x86c]
    =================================
    0x85e: v85e(0x0) = CONST 
    0x860: v860(0x8) = CONST 
    0x862: v862 = SLOAD v860(0x8)
    0x863: v863 = CALLVALUE 
    0x865: v865 = ISZERO v862
    0x866: v866 = ISZERO v865
    0x867: v867(0x86c) = CONST 
    0x86a: JUMPI v867(0x86c), v866

    Begin block 0x86b
    prev=[0x85d], succ=[]
    =================================
    0x86b: THROW 

    Begin block 0x86c
    prev=[0x85d], succ=[0x87a]
    =================================
    0x86d: v86d = DIV v863, v862
    0x870: v870(0x87a) = CONST 
    0x873: v873 = ADDRESS 
    0x874: v874 = CALLER 
    0x876: v876(0x14ee) = CONST 
    0x879: CALLPRIVATE v876(0x14ee), v86d, v874, v873, v870(0x87a)

    Begin block 0x87a
    prev=[0x86c], succ=[]
    =================================
    0x87c: RETURNPRIVATE v85darg0

}

function 0x8ea(v8eaarg0) private {
    Begin block 0x8ea
    prev=[], succ=[0x93a, 0x127c0]
    =================================
    0x8eb: v8eb(0x1) = CONST 
    0x8ee: v8ee = SLOAD v8eb(0x1)
    0x8ef: v8ef(0x1) = CONST 
    0x8f2: v8f2(0x1) = CONST 
    0x8f4: v8f4 = AND v8f2(0x1), v8ee
    0x8f5: v8f5 = ISZERO v8f4
    0x8f6: v8f6(0x100) = CONST 
    0x8f9: v8f9 = MUL v8f6(0x100), v8f5
    0x8fa: v8fa = SUB v8f9, v8ef(0x1)
    0x8fb: v8fb = AND v8fa, v8ee
    0x8fc: v8fc(0x2) = CONST 
    0x8ff: v8ff = DIV v8fb, v8fc(0x2)
    0x901: v901(0x1f) = CONST 
    0x903: v903 = ADD v901(0x1f), v8ff
    0x904: v904(0x20) = CONST 
    0x908: v908 = DIV v903, v904(0x20)
    0x909: v909 = MUL v908, v904(0x20)
    0x90a: v90a(0x20) = CONST 
    0x90c: v90c = ADD v90a(0x20), v909
    0x90d: v90d(0x40) = CONST 
    0x90f: v90f = MLOAD v90d(0x40)
    0x912: v912 = ADD v90f, v90c
    0x913: v913(0x40) = CONST 
    0x915: MSTORE v913(0x40), v912
    0x91c: MSTORE v90f, v8ff
    0x91d: v91d(0x20) = CONST 
    0x91f: v91f = ADD v91d(0x20), v90f
    0x922: v922 = SLOAD v8eb(0x1)
    0x923: v923(0x1) = CONST 
    0x926: v926(0x1) = CONST 
    0x928: v928 = AND v926(0x1), v922
    0x929: v929 = ISZERO v928
    0x92a: v92a(0x100) = CONST 
    0x92d: v92d = MUL v92a(0x100), v929
    0x92e: v92e = SUB v92d, v923(0x1)
    0x92f: v92f = AND v92e, v922
    0x930: v930(0x2) = CONST 
    0x933: v933 = DIV v92f, v930(0x2)
    0x935: v935 = ISZERO v933
    0x936: v936(0x127c0) = CONST 
    0x939: JUMPI v936(0x127c0), v935

    Begin block 0x93a
    prev=[0x8ea], succ=[0x942, 0x955]
    =================================
    0x93b: v93b(0x1f) = CONST 
    0x93d: v93d = LT v93b(0x1f), v933
    0x93e: v93e(0x955) = CONST 
    0x941: JUMPI v93e(0x955), v93d

    Begin block 0x942
    prev=[0x93a], succ=[0x127e7]
    =================================
    0x942: v942(0x100) = CONST 
    0x947: v947 = SLOAD v8eb(0x1)
    0x948: v948 = DIV v947, v942(0x100)
    0x949: v949 = MUL v948, v942(0x100)
    0x94b: MSTORE v91f, v949
    0x94d: v94d(0x20) = CONST 
    0x94f: v94f = ADD v94d(0x20), v91f
    0x951: v951(0x127e7) = CONST 
    0x954: JUMP v951(0x127e7)

    Begin block 0x127e7
    prev=[0x942], succ=[]
    =================================
    0x127ee: RETURNPRIVATE v8eaarg0, v90f, v8eaarg0

    Begin block 0x955
    prev=[0x93a], succ=[0x963]
    =================================
    0x957: v957 = ADD v91f, v933
    0x95a: v95a(0x0) = CONST 
    0x95c: MSTORE v95a(0x0), v8eb(0x1)
    0x95d: v95d(0x20) = CONST 
    0x95f: v95f(0x0) = CONST 
    0x961: v961 = SHA3 v95f(0x0), v95d(0x20)
    0x57b0: v57b0(0x963) = CONST 
    0x57d0: JUMP v57b0(0x963)

    Begin block 0x963
    prev=[0x955, 0x963], succ=[0x963, 0x977]
    =================================
    0x963_0x0: v963_0 = PHI v91f, v96f
    0x963_0x1: v963_1 = PHI v961, v96b
    0x965: v965 = SLOAD v963_1
    0x967: MSTORE v963_0, v965
    0x969: v969(0x1) = CONST 
    0x96b: v96b = ADD v969(0x1), v963_1
    0x96d: v96d(0x20) = CONST 
    0x96f: v96f = ADD v96d(0x20), v963_0
    0x972: v972 = GT v957, v96f
    0x973: v973(0x963) = CONST 
    0x976: JUMPI v973(0x963), v972

    Begin block 0x977
    prev=[0x963], succ=[0x128aa]
    =================================
    0x979: v979 = SUB v96f, v957
    0x97a: v97a(0x1f) = CONST 
    0x97c: v97c = AND v97a(0x1f), v979
    0x97e: v97e = ADD v957, v97c
    0x61b0: v61b0(0x128aa) = CONST 
    0x61d0: JUMP v61b0(0x128aa)

    Begin block 0x128aa
    prev=[0x977], succ=[]
    =================================
    0x128b1: RETURNPRIVATE v8eaarg0, v90f, v8eaarg0

    Begin block 0x127c0
    prev=[0x8ea], succ=[]
    =================================
    0x127c7: RETURNPRIVATE v8eaarg0, v90f, v8eaarg0

}

function 0x988(v988arg0, v988arg1, v988arg2) private {
    Begin block 0x988
    prev=[], succ=[]
    =================================
    0x989: v989(0x0) = CONST 
    0x98c: v98c(0x6) = CONST 
    0x98e: v98e(0x0) = CONST 
    0x990: v990 = CALLER 
    0x991: v991(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a6: v9a6 = AND v991(0xffffffffffffffffffffffffffffffffffffffff), v990
    0x9a7: v9a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bc: v9bc = AND v9a7(0xffffffffffffffffffffffffffffffffffffffff), v9a6
    0x9be: MSTORE v98e(0x0), v9bc
    0x9bf: v9bf(0x20) = CONST 
    0x9c1: v9c1(0x20) = ADD v9bf(0x20), v98e(0x0)
    0x9c4: MSTORE v9c1(0x20), v98c(0x6)
    0x9c5: v9c5(0x20) = CONST 
    0x9c7: v9c7(0x40) = ADD v9c5(0x20), v9c1(0x20)
    0x9c8: v9c8(0x0) = CONST 
    0x9ca: v9ca = SHA3 v9c8(0x0), v9c7(0x40)
    0x9cb: v9cb(0x0) = CONST 
    0x9ce: v9ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e3: v9e3 = AND v9ce(0xffffffffffffffffffffffffffffffffffffffff), v988arg1
    0x9e4: v9e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f9: v9f9 = AND v9e4(0xffffffffffffffffffffffffffffffffffffffff), v9e3
    0x9fb: MSTORE v9cb(0x0), v9f9
    0x9fc: v9fc(0x20) = CONST 
    0x9fe: v9fe(0x20) = ADD v9fc(0x20), v9cb(0x0)
    0xa01: MSTORE v9fe(0x20), v9ca
    0xa02: va02(0x20) = CONST 
    0xa04: va04(0x40) = ADD va02(0x20), v9fe(0x20)
    0xa05: va05(0x0) = CONST 
    0xa07: va07 = SHA3 va05(0x0), va04(0x40)
    0xa0a: SSTORE va07, v988arg0
    0xa0c: va0c(0x1) = CONST 
    0xa14: RETURNPRIVATE v988arg2, va0c(0x1)

}

