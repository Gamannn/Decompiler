// ---- Gigahorse recovered facts ----
// Contract: b05_contract_162
// Public functions (24):
//   TokenERC20(uint256,string,string)  [0x9dbf0087]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   buy()  [0xa6f2ae3a]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeAccount(address,bool)  [0xe724529c]
//   frozenAccount(address)  [0xb414d4b6]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   set_Name(string)  [0x6690f30b]
//   set_prices(uint256)  [0x3d258c4]
//   set_sell(bool)  [0x7c524b2e]
//   set_symbol(string)  [0xf3ea4c68]
//   start()  [0xbe9a6555]
//   stop()  [0x7da68f5]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdrawal_Eth(uint256)  [0xd73b3a67]
//   withdrawal_Lem(uint256)  [0x7c6ac2af]
// Storage (11 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
//   slot 0xa, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0xa_1_1]
// Access-guarded functions (7):
//   freezeAccount(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   set_prices(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   set_sell(bool) guarded by stor0x0_0_19 [owner/access-guarded]
//   start() guarded by stor0x0_0_19 [owner/access-guarded]
//   stop() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x2
//   withdrawal_Lem(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3d210]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2e210: v2e210(0x3d210) = CONST 
    0x2e230: JUMPI v2e210(0x3d210), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3dc10]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3d258c4) = CONST 
    0x3c: v3c = EQ v37(0x3d258c4), v35
    0x2ec10: v2ec10(0x3dc10) = CONST 
    0x2ec30: JUMPI v2ec10(0x3dc10), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x3e610]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x2f610: v2f610(0x3e610) = CONST 
    0x2f630: JUMPI v2f610(0x3e610), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x3f010]
    =================================
    0x4d: v4d(0x7da68f5) = CONST 
    0x52: v52 = EQ v4d(0x7da68f5), v35
    0x30010: v30010(0x3f010) = CONST 
    0x30030: JUMPI v30010(0x3f010), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3fa10]
    =================================
    0x58: v58(0x95ea7b3) = CONST 
    0x5d: v5d = EQ v58(0x95ea7b3), v35
    0x30a10: v30a10(0x3fa10) = CONST 
    0x30a30: JUMPI v30a10(0x3fa10), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x40410]
    =================================
    0x63: v63(0x18160ddd) = CONST 
    0x68: v68 = EQ v63(0x18160ddd), v35
    0x31410: v31410(0x40410) = CONST 
    0x31430: JUMPI v31410(0x40410), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x40e10]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x31e10: v31e10(0x40e10) = CONST 
    0x31e30: JUMPI v31e10(0x40e10), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x41810]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x32810: v32810(0x41810) = CONST 
    0x32830: JUMPI v32810(0x41810), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x42210]
    =================================
    0x84: v84(0x6690f30b) = CONST 
    0x89: v89 = EQ v84(0x6690f30b), v35
    0x33210: v33210(0x42210) = CONST 
    0x33230: JUMPI v33210(0x42210), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x42c10]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x33c10: v33c10(0x42c10) = CONST 
    0x33c30: JUMPI v33c10(0x42c10), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x43610]
    =================================
    0x9a: v9a(0x7c524b2e) = CONST 
    0x9f: v9f = EQ v9a(0x7c524b2e), v35
    0x34610: v34610(0x43610) = CONST 
    0x34630: JUMPI v34610(0x43610), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x44010]
    =================================
    0xa5: va5(0x7c6ac2af) = CONST 
    0xaa: vaa = EQ va5(0x7c6ac2af), v35
    0x35010: v35010(0x44010) = CONST 
    0x35030: JUMPI v35010(0x44010), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x44a10]
    =================================
    0xb0: vb0(0x8da5cb5b) = CONST 
    0xb5: vb5 = EQ vb0(0x8da5cb5b), v35
    0x35a10: v35a10(0x44a10) = CONST 
    0x35a30: JUMPI v35a10(0x44a10), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x45410]
    =================================
    0xbb: vbb(0x95d89b41) = CONST 
    0xc0: vc0 = EQ vbb(0x95d89b41), v35
    0x36410: v36410(0x45410) = CONST 
    0x36430: JUMPI v36410(0x45410), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x45e10]
    =================================
    0xc6: vc6(0x9dbf0087) = CONST 
    0xcb: vcb = EQ vc6(0x9dbf0087), v35
    0x36e10: v36e10(0x45e10) = CONST 
    0x36e30: JUMPI v36e10(0x45e10), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x46810]
    =================================
    0xd1: vd1(0xa6f2ae3a) = CONST 
    0xd6: vd6 = EQ vd1(0xa6f2ae3a), v35
    0x37810: v37810(0x46810) = CONST 
    0x37830: JUMPI v37810(0x46810), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x47210]
    =================================
    0xdc: vdc(0xa9059cbb) = CONST 
    0xe1: ve1 = EQ vdc(0xa9059cbb), v35
    0x38210: v38210(0x47210) = CONST 
    0x38230: JUMPI v38210(0x47210), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x47c10]
    =================================
    0xe7: ve7(0xb414d4b6) = CONST 
    0xec: vec = EQ ve7(0xb414d4b6), v35
    0x38c10: v38c10(0x47c10) = CONST 
    0x38c30: JUMPI v38c10(0x47c10), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x48610]
    =================================
    0xf2: vf2(0xbe9a6555) = CONST 
    0xf7: vf7 = EQ vf2(0xbe9a6555), v35
    0x39610: v39610(0x48610) = CONST 
    0x39630: JUMPI v39610(0x48610), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x49010]
    =================================
    0xfd: vfd(0xcae9ca51) = CONST 
    0x102: v102 = EQ vfd(0xcae9ca51), v35
    0x3a010: v3a010(0x49010) = CONST 
    0x3a030: JUMPI v3a010(0x49010), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x49a10]
    =================================
    0x108: v108(0xd73b3a67) = CONST 
    0x10d: v10d = EQ v108(0xd73b3a67), v35
    0x3aa10: v3aa10(0x49a10) = CONST 
    0x3aa30: JUMPI v3aa10(0x49a10), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4a410]
    =================================
    0x113: v113(0xdd62ed3e) = CONST 
    0x118: v118 = EQ v113(0xdd62ed3e), v35
    0x3b410: v3b410(0x4a410) = CONST 
    0x3b430: JUMPI v3b410(0x4a410), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x4ae10]
    =================================
    0x11e: v11e(0xe724529c) = CONST 
    0x123: v123 = EQ v11e(0xe724529c), v35
    0x3be10: v3be10(0x4ae10) = CONST 
    0x3be30: JUMPI v3be10(0x4ae10), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x3d210, 0x4b810]
    =================================
    0x129: v129(0xf3ea4c68) = CONST 
    0x12e: v12e = EQ v129(0xf3ea4c68), v35
    0x3c810: v3c810(0x4b810) = CONST 
    0x3c830: JUMPI v3c810(0x4b810), v12e

    Begin block 0x3d210
    prev=[0x0, 0x128], succ=[]
    =================================
    0x3d230: v3d230(0x133) = CONST 
    0x3d250: CALLPRIVATE v3d230(0x133)

    Begin block 0x4b810
    prev=[0x128], succ=[]
    =================================
    0x4b830: v4b830(0x88f) = CONST 
    0x4b850: CALLPRIVATE v4b830(0x88f)

    Begin block 0x4ae10
    prev=[0x11d], succ=[]
    =================================
    0x4ae30: v4ae30(0x840) = CONST 
    0x4ae50: CALLPRIVATE v4ae30(0x840)

    Begin block 0x4a410
    prev=[0x112], succ=[]
    =================================
    0x4a430: v4a430(0x7c9) = CONST 
    0x4a450: CALLPRIVATE v4a430(0x7c9)

    Begin block 0x49a10
    prev=[0x107], succ=[]
    =================================
    0x49a30: v49a30(0x79c) = CONST 
    0x49a50: CALLPRIVATE v49a30(0x79c)

    Begin block 0x49010
    prev=[0xfc], succ=[]
    =================================
    0x49030: v49030(0x6f1) = CONST 
    0x49050: CALLPRIVATE v49030(0x6f1)

    Begin block 0x48610
    prev=[0xf1], succ=[]
    =================================
    0x48630: v48630(0x6da) = CONST 
    0x48650: CALLPRIVATE v48630(0x6da)

    Begin block 0x47c10
    prev=[0xe6], succ=[]
    =================================
    0x47c30: v47c30(0x67f) = CONST 
    0x47c50: CALLPRIVATE v47c30(0x67f)

    Begin block 0x47210
    prev=[0xdb], succ=[]
    =================================
    0x47230: v47230(0x632) = CONST 
    0x47250: CALLPRIVATE v47230(0x632)

    Begin block 0x46810
    prev=[0xd0], succ=[]
    =================================
    0x46830: v46830(0x614) = CONST 
    0x46850: CALLPRIVATE v46830(0x614)

    Begin block 0x45e10
    prev=[0xc5], succ=[]
    =================================
    0x45e30: v45e30(0x55b) = CONST 
    0x45e50: CALLPRIVATE v45e30(0x55b)

    Begin block 0x45410
    prev=[0xba], succ=[]
    =================================
    0x45430: v45430(0x4cb) = CONST 
    0x45450: CALLPRIVATE v45430(0x4cb)

    Begin block 0x44a10
    prev=[0xaf], succ=[]
    =================================
    0x44a30: v44a30(0x474) = CONST 
    0x44a50: CALLPRIVATE v44a30(0x474)

    Begin block 0x44010
    prev=[0xa4], succ=[]
    =================================
    0x44030: v44030(0x447) = CONST 
    0x44050: CALLPRIVATE v44030(0x447)

    Begin block 0x43610
    prev=[0x99], succ=[]
    =================================
    0x43630: v43630(0x418) = CONST 
    0x43650: CALLPRIVATE v43630(0x418)

    Begin block 0x42c10
    prev=[0x8e], succ=[]
    =================================
    0x42c30: v42c30(0x3c1) = CONST 
    0x42c50: CALLPRIVATE v42c30(0x3c1)

    Begin block 0x42210
    prev=[0x83], succ=[]
    =================================
    0x42230: v42230(0x358) = CONST 
    0x42250: CALLPRIVATE v42230(0x358)

    Begin block 0x41810
    prev=[0x78], succ=[]
    =================================
    0x41830: v41830(0x327) = CONST 
    0x41850: CALLPRIVATE v41830(0x327)

    Begin block 0x40e10
    prev=[0x6d], succ=[]
    =================================
    0x40e30: v40e30(0x2a2) = CONST 
    0x40e50: CALLPRIVATE v40e30(0x2a2)

    Begin block 0x40410
    prev=[0x62], succ=[]
    =================================
    0x40430: v40430(0x277) = CONST 
    0x40450: CALLPRIVATE v40430(0x277)

    Begin block 0x3fa10
    prev=[0x57], succ=[]
    =================================
    0x3fa30: v3fa30(0x212) = CONST 
    0x3fa50: CALLPRIVATE v3fa30(0x212)

    Begin block 0x3f010
    prev=[0x4c], succ=[]
    =================================
    0x3f030: v3f030(0x1fb) = CONST 
    0x3f050: CALLPRIVATE v3f030(0x1fb)

    Begin block 0x3e610
    prev=[0x41], succ=[]
    =================================
    0x3e630: v3e630(0x16b) = CONST 
    0x3e650: CALLPRIVATE v3e630(0x16b)

    Begin block 0x3dc10
    prev=[0xd], succ=[]
    =================================
    0x3dc30: v3dc30(0x13e) = CONST 
    0x3dc50: CALLPRIVATE v3dc30(0x13e)

}

function 0x1049(v1049arg0) private {
    Begin block 0x1049
    prev=[], succ=[0x1099, 0x1702e]
    =================================
    0x104a: v104a(0x5) = CONST 
    0x104d: v104d = SLOAD v104a(0x5)
    0x104e: v104e(0x1) = CONST 
    0x1051: v1051(0x1) = CONST 
    0x1053: v1053 = AND v1051(0x1), v104d
    0x1054: v1054 = ISZERO v1053
    0x1055: v1055(0x100) = CONST 
    0x1058: v1058 = MUL v1055(0x100), v1054
    0x1059: v1059 = SUB v1058, v104e(0x1)
    0x105a: v105a = AND v1059, v104d
    0x105b: v105b(0x2) = CONST 
    0x105e: v105e = DIV v105a, v105b(0x2)
    0x1060: v1060(0x1f) = CONST 
    0x1062: v1062 = ADD v1060(0x1f), v105e
    0x1063: v1063(0x20) = CONST 
    0x1067: v1067 = DIV v1062, v1063(0x20)
    0x1068: v1068 = MUL v1067, v1063(0x20)
    0x1069: v1069(0x20) = CONST 
    0x106b: v106b = ADD v1069(0x20), v1068
    0x106c: v106c(0x40) = CONST 
    0x106e: v106e = MLOAD v106c(0x40)
    0x1071: v1071 = ADD v106e, v106b
    0x1072: v1072(0x40) = CONST 
    0x1074: MSTORE v1072(0x40), v1071
    0x107b: MSTORE v106e, v105e
    0x107c: v107c(0x20) = CONST 
    0x107e: v107e = ADD v107c(0x20), v106e
    0x1081: v1081 = SLOAD v104a(0x5)
    0x1082: v1082(0x1) = CONST 
    0x1085: v1085(0x1) = CONST 
    0x1087: v1087 = AND v1085(0x1), v1081
    0x1088: v1088 = ISZERO v1087
    0x1089: v1089(0x100) = CONST 
    0x108c: v108c = MUL v1089(0x100), v1088
    0x108d: v108d = SUB v108c, v1082(0x1)
    0x108e: v108e = AND v108d, v1081
    0x108f: v108f(0x2) = CONST 
    0x1092: v1092 = DIV v108e, v108f(0x2)
    0x1094: v1094 = ISZERO v1092
    0x1095: v1095(0x1702e) = CONST 
    0x1098: JUMPI v1095(0x1702e), v1094

    Begin block 0x1099
    prev=[0x1049], succ=[0x10a1, 0x10b4]
    =================================
    0x109a: v109a(0x1f) = CONST 
    0x109c: v109c = LT v109a(0x1f), v1092
    0x109d: v109d(0x10b4) = CONST 
    0x10a0: JUMPI v109d(0x10b4), v109c

    Begin block 0x10a1
    prev=[0x1099], succ=[0x17055]
    =================================
    0x10a1: v10a1(0x100) = CONST 
    0x10a6: v10a6 = SLOAD v104a(0x5)
    0x10a7: v10a7 = DIV v10a6, v10a1(0x100)
    0x10a8: v10a8 = MUL v10a7, v10a1(0x100)
    0x10aa: MSTORE v107e, v10a8
    0x10ac: v10ac(0x20) = CONST 
    0x10ae: v10ae = ADD v10ac(0x20), v107e
    0x10b0: v10b0(0x17055) = CONST 
    0x10b3: JUMP v10b0(0x17055)

    Begin block 0x17055
    prev=[0x10a1], succ=[]
    =================================
    0x1705c: RETURNPRIVATE v1049arg0, v106e, v1049arg0

    Begin block 0x10b4
    prev=[0x1099], succ=[0x10c2]
    =================================
    0x10b6: v10b6 = ADD v107e, v1092
    0x10b9: v10b9(0x0) = CONST 
    0x10bb: MSTORE v10b9(0x0), v104a(0x5)
    0x10bc: v10bc(0x20) = CONST 
    0x10be: v10be(0x0) = CONST 
    0x10c0: v10c0 = SHA3 v10be(0x0), v10bc(0x20)
    0x71c0: v71c0(0x10c2) = CONST 
    0x71e0: JUMP v71c0(0x10c2)

    Begin block 0x10c2
    prev=[0x10b4, 0x10c2], succ=[0x10c2, 0x10d6]
    =================================
    0x10c2_0x0: v10c2_0 = PHI v107e, v10ce
    0x10c2_0x1: v10c2_1 = PHI v10c0, v10ca
    0x10c4: v10c4 = SLOAD v10c2_1
    0x10c6: MSTORE v10c2_0, v10c4
    0x10c8: v10c8(0x1) = CONST 
    0x10ca: v10ca = ADD v10c8(0x1), v10c2_1
    0x10cc: v10cc(0x20) = CONST 
    0x10ce: v10ce = ADD v10cc(0x20), v10c2_0
    0x10d1: v10d1 = GT v10b6, v10ce
    0x10d2: v10d2(0x10c2) = CONST 
    0x10d5: JUMPI v10d2(0x10c2), v10d1

    Begin block 0x10d6
    prev=[0x10c2], succ=[0x170a3]
    =================================
    0x10d8: v10d8 = SUB v10ce, v10b6
    0x10d9: v10d9(0x1f) = CONST 
    0x10db: v10db = AND v10d9(0x1f), v10d8
    0x10dd: v10dd = ADD v10b6, v10db
    0x7bc0: v7bc0(0x170a3) = CONST 
    0x7be0: JUMP v7bc0(0x170a3)

    Begin block 0x170a3
    prev=[0x10d6], succ=[]
    =================================
    0x170aa: RETURNPRIVATE v1049arg0, v106e, v1049arg0

    Begin block 0x1702e
    prev=[0x1049], succ=[]
    =================================
    0x17035: RETURNPRIVATE v1049arg0, v106e, v1049arg0

}

function 0x10e7(v10e7arg0, v10e7arg1, v10e7arg2, v10e7arg3) private {
    Begin block 0x10e7
    prev=[], succ=[0x1184]
    =================================
    0x10e8: v10e8(0x174876e800) = CONST 
    0x10ee: v10ee(0x7) = CONST 
    0x10f2: SSTORE v10ee(0x7), v10e8(0x174876e800)
    0x10f4: v10f4(0x7) = CONST 
    0x10f6: v10f6 = SLOAD v10f4(0x7)
    0x10f7: v10f7(0x1) = CONST 
    0x10f9: v10f9(0x0) = CONST 
    0x10fb: v10fb = CALLER 
    0x10fc: v10fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1111: v1111 = AND v10fc(0xffffffffffffffffffffffffffffffffffffffff), v10fb
    0x1112: v1112(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1127: v1127 = AND v1112(0xffffffffffffffffffffffffffffffffffffffff), v1111
    0x1129: MSTORE v10f9(0x0), v1127
    0x112a: v112a(0x20) = CONST 
    0x112c: v112c(0x20) = ADD v112a(0x20), v10f9(0x0)
    0x112f: MSTORE v112c(0x20), v10f7(0x1)
    0x1130: v1130(0x20) = CONST 
    0x1132: v1132(0x40) = ADD v1130(0x20), v112c(0x20)
    0x1133: v1133(0x0) = CONST 
    0x1135: v1135 = SHA3 v1133(0x0), v1132(0x40)
    0x1138: SSTORE v1135, v10f6
    0x113a: v113a(0x40) = CONST 
    0x113d: v113d = MLOAD v113a(0x40)
    0x1140: v1140 = ADD v113d, v113a(0x40)
    0x1141: v1141(0x40) = CONST 
    0x1143: MSTORE v1141(0x40), v1140
    0x1145: v1145(0xb) = CONST 
    0x1148: MSTORE v113d, v1145(0xb)
    0x1149: v1149(0x20) = CONST 
    0x114b: v114b = ADD v1149(0x20), v113d
    0x114c: v114c(0x4c65696d656e20636f696e000000000000000000000000000000000000000000) = CONST 
    0x116e: MSTORE v114b, v114c(0x4c65696d656e20636f696e000000000000000000000000000000000000000000)
    0x1170: v1170(0x4) = CONST 
    0x1174: v1174 = MLOAD v113d
    0x1176: v1176(0x20) = CONST 
    0x1178: v1178 = ADD v1176(0x20), v113d
    0x117a: v117a(0x1184) = CONST 
    0x1180: v1180(0x1a00) = CONST 
    0x1183: v1183_0 = CALLPRIVATE v1180(0x1a00), v1174, v1178, v1170(0x4), v117a(0x1184)

    Begin block 0x1184
    prev=[0x10e7], succ=[0x11d0]
    =================================
    0x1186: v1186(0x40) = CONST 
    0x1189: v1189 = MLOAD v1186(0x40)
    0x118c: v118c = ADD v1189, v1186(0x40)
    0x118d: v118d(0x40) = CONST 
    0x118f: MSTORE v118d(0x40), v118c
    0x1191: v1191(0x3) = CONST 
    0x1194: MSTORE v1189, v1191(0x3)
    0x1195: v1195(0x20) = CONST 
    0x1197: v1197 = ADD v1195(0x20), v1189
    0x1198: v1198(0x4c656d0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x11ba: MSTORE v1197, v1198(0x4c656d0000000000000000000000000000000000000000000000000000000000)
    0x11bc: v11bc(0x5) = CONST 
    0x11c0: v11c0 = MLOAD v1189
    0x11c2: v11c2(0x20) = CONST 
    0x11c4: v11c4 = ADD v11c2(0x20), v1189
    0x11c6: v11c6(0x11d0) = CONST 
    0x11cc: v11cc(0x1a00) = CONST 
    0x11cf: v11cf_0 = CALLPRIVATE v11cc(0x1a00), v11c0, v11c4, v11bc(0x5), v11c6(0x11d0)

    Begin block 0x11d0
    prev=[0x1184], succ=[]
    =================================
    0x11d5: RETURNPRIVATE v10e7arg3

}

function 0x11d6(v11d6arg0, v11d6arg1, v11d6arg2) private {
    Begin block 0x11d6
    prev=[], succ=[0x11e1]
    =================================
    0x11d7: v11d7(0x11e1) = CONST 
    0x11da: v11da = CALLER 
    0x11dd: v11dd(0x1664) = CONST 
    0x11e0: CALLPRIVATE v11dd(0x1664), v11d6arg0, v11d6arg1, v11da, v11d7(0x11e1)

    Begin block 0x11e1
    prev=[0x11d6], succ=[]
    =================================
    0x11e4: RETURNPRIVATE v11d6arg2

}

function 0x127d(v127darg0, v127darg1, v127darg2, v127darg3) private {
    Begin block 0x127d
    prev=[], succ=[0x128d]
    =================================
    0x127e: v127e(0x0) = CONST 
    0x1284: v1284(0x128d) = CONST 
    0x1289: v1289(0xc06) = CONST 
    0x128c: v128c_0 = CALLPRIVATE v1289(0xc06), v127darg1, v127darg2, v1284(0x128d)

    Begin block 0x128d
    prev=[0x127d], succ=[0x1293, 0x13f7]
    =================================
    0x128e: v128e = ISZERO v128c_0
    0x128f: v128f(0x13f7) = CONST 
    0x1292: JUMPI v128f(0x13f7), v128e

    Begin block 0x1293
    prev=[0x128d], succ=[0x136c]
    =================================
    0x1294: v1294(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a9: v12a9 = AND v1294(0xffffffffffffffffffffffffffffffffffffffff), v127darg2
    0x12aa: v12aa(0x8f4ffcb1) = CONST 
    0x12af: v12af = CALLER 
    0x12b1: v12b1 = ADDRESS 
    0x12b3: v12b3(0x40) = CONST 
    0x12b5: v12b5 = MLOAD v12b3(0x40)
    0x12b7: v12b7(0xffffffff) = CONST 
    0x12bc: v12bc(0x8f4ffcb1) = AND v12b7(0xffffffff), v12aa(0x8f4ffcb1)
    0x12bd: v12bd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x12db: v12db(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v12bd(0x100000000000000000000000000000000000000000000000000000000), v12bc(0x8f4ffcb1)
    0x12dd: MSTORE v12b5, v12db(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x12de: v12de(0x4) = CONST 
    0x12e0: v12e0 = ADD v12de(0x4), v12b5
    0x12e3: v12e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f8: v12f8 = AND v12e3(0xffffffffffffffffffffffffffffffffffffffff), v12af
    0x12f9: v12f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130e: v130e = AND v12f9(0xffffffffffffffffffffffffffffffffffffffff), v12f8
    0x1310: MSTORE v12e0, v130e
    0x1311: v1311(0x20) = CONST 
    0x1313: v1313 = ADD v1311(0x20), v12e0
    0x1316: MSTORE v1313, v127darg1
    0x1317: v1317(0x20) = CONST 
    0x1319: v1319 = ADD v1317(0x20), v1313
    0x131b: v131b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1330: v1330 = AND v131b(0xffffffffffffffffffffffffffffffffffffffff), v12b1
    0x1331: v1331(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1346: v1346 = AND v1331(0xffffffffffffffffffffffffffffffffffffffff), v1330
    0x1348: MSTORE v1319, v1346
    0x1349: v1349(0x20) = CONST 
    0x134b: v134b = ADD v1349(0x20), v1319
    0x134d: v134d(0x20) = CONST 
    0x134f: v134f = ADD v134d(0x20), v134b
    0x1352: v1352 = SUB v134f, v12e0
    0x1354: MSTORE v134b, v1352
    0x1358: v1358 = MLOAD v127darg0
    0x135a: MSTORE v134f, v1358
    0x135b: v135b(0x20) = CONST 
    0x135d: v135d = ADD v135b(0x20), v134f
    0x1361: v1361 = MLOAD v127darg0
    0x1363: v1363(0x20) = CONST 
    0x1365: v1365 = ADD v1363(0x20), v127darg0
    0x136a: v136a(0x0) = CONST 
    0x85c0: v85c0(0x136c) = CONST 
    0x85e0: JUMP v85c0(0x136c)

    Begin block 0x136c
    prev=[0x1293, 0x1375], succ=[0x1375, 0x1387]
    =================================
    0x136c_0x0: v136c_0 = PHI v136a(0x0), v1380
    0x136f: v136f = LT v136c_0, v1361
    0x1370: v1370 = ISZERO v136f
    0x1371: v1371(0x1387) = CONST 
    0x1374: JUMPI v1371(0x1387), v1370

    Begin block 0x1375
    prev=[0x136c], succ=[0x136c]
    =================================
    0x1375_0x0: v1375_0 = PHI v136a(0x0), v1380
    0x1377: v1377 = ADD v1365, v1375_0
    0x1378: v1378 = MLOAD v1377
    0x137b: v137b = ADD v135d, v1375_0
    0x137c: MSTORE v137b, v1378
    0x137d: v137d(0x20) = CONST 
    0x1380: v1380 = ADD v1375_0, v137d(0x20)
    0x1383: v1383(0x136c) = CONST 
    0x1386: JUMP v1383(0x136c)

    Begin block 0x1387
    prev=[0x136c], succ=[0x139b, 0x13b4]
    =================================
    0x1390: v1390 = ADD v1361, v135d
    0x1392: v1392(0x1f) = CONST 
    0x1394: v1394 = AND v1392(0x1f), v1361
    0x1396: v1396 = ISZERO v1394
    0x1397: v1397(0x13b4) = CONST 
    0x139a: JUMPI v1397(0x13b4), v1396

    Begin block 0x139b
    prev=[0x1387], succ=[0x13b4]
    =================================
    0x139d: v139d = SUB v1390, v1394
    0x139f: v139f = MLOAD v139d
    0x13a0: v13a0(0x1) = CONST 
    0x13a3: v13a3(0x20) = CONST 
    0x13a5: v13a5 = SUB v13a3(0x20), v1394
    0x13a6: v13a6(0x100) = CONST 
    0x13a9: v13a9 = EXP v13a6(0x100), v13a5
    0x13aa: v13aa = SUB v13a9, v13a0(0x1)
    0x13ab: v13ab = NOT v13aa
    0x13ac: v13ac = AND v13ab, v139f
    0x13ae: MSTORE v139d, v13ac
    0x13af: v13af(0x20) = CONST 
    0x13b1: v13b1 = ADD v13af(0x20), v139d
    0x8fc0: v8fc0(0x13b4) = CONST 
    0x8fe0: JUMP v8fc0(0x13b4)

    Begin block 0x13b4
    prev=[0x1387, 0x139b], succ=[0x13d2, 0x13d6]
    =================================
    0x13b4_0x1: v13b4_1 = PHI v1390, v13b1
    0x13bd: v13bd(0x0) = CONST 
    0x13bf: v13bf(0x40) = CONST 
    0x13c1: v13c1 = MLOAD v13bf(0x40)
    0x13c4: v13c4 = SUB v13b4_1, v13c1
    0x13c6: v13c6(0x0) = CONST 
    0x13ca: v13ca = EXTCODESIZE v12a9
    0x13cb: v13cb = ISZERO v13ca
    0x13cd: v13cd = ISZERO v13cb
    0x13ce: v13ce(0x13d6) = CONST 
    0x13d1: JUMPI v13ce(0x13d6), v13cd

    Begin block 0x13d2
    prev=[0x13b4], succ=[]
    =================================
    0x13d2: v13d2(0x0) = CONST 
    0x13d5: REVERT v13d2(0x0), v13d2(0x0)

    Begin block 0x13d6
    prev=[0x13b4], succ=[0x13e1, 0x13ea]
    =================================
    0x13d8: v13d8 = GAS 
    0x13d9: v13d9 = CALL v13d8, v12a9, v13c6(0x0), v13c1, v13c4, v13c1, v13bd(0x0)
    0x13da: v13da = ISZERO v13d9
    0x13dc: v13dc = ISZERO v13da
    0x13dd: v13dd(0x13ea) = CONST 
    0x13e0: JUMPI v13dd(0x13ea), v13dc

    Begin block 0x13e1
    prev=[0x13d6], succ=[]
    =================================
    0x13e1: v13e1 = RETURNDATASIZE 
    0x13e2: v13e2(0x0) = CONST 
    0x13e5: RETURNDATACOPY v13e2(0x0), v13e2(0x0), v13e1
    0x13e6: v13e6 = RETURNDATASIZE 
    0x13e7: v13e7(0x0) = CONST 
    0x13e9: REVERT v13e7(0x0), v13e6

    Begin block 0x13ea
    prev=[0x13d6], succ=[0x1707c]
    =================================
    0x13ef: v13ef(0x1) = CONST 
    0x13f3: v13f3(0x1707c) = CONST 
    0x13f6: JUMP v13f3(0x1707c)

    Begin block 0x1707c
    prev=[0x13ea], succ=[]
    =================================
    0x17083: RETURNPRIVATE v127darg3, v13ef(0x1)

    Begin block 0x13f7
    prev=[0x128d], succ=[0x170f1]
    =================================
    0x99c0: v99c0(0x170f1) = CONST 
    0x99e0: JUMP v99c0(0x170f1)

    Begin block 0x170f1
    prev=[0x13f7], succ=[]
    =================================
    0x170f8: RETURNPRIVATE v127darg3, v127e(0x0)

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[0x13b]
    =================================
    0x134: v134(0x13b) = CONST 
    0x137: v137(0x8f8) = CONST 
    0x13a: v13a_0 = CALLPRIVATE v137(0x8f8), v134(0x13b)

    Begin block 0x13b
    prev=[0x133], succ=[]
    =================================
    0x13d: STOP 

}

function set_prices(uint256)() public {
    Begin block 0x13e
    prev=[], succ=[0x146, 0x14a]
    =================================
    0x13f: v13f = CALLVALUE 
    0x141: v141 = ISZERO v13f
    0x142: v142(0x14a) = CONST 
    0x145: JUMPI v142(0x14a), v141

    Begin block 0x146
    prev=[0x13e], succ=[]
    =================================
    0x146: v146(0x0) = CONST 
    0x149: REVERT v146(0x0), v146(0x0)

    Begin block 0x14a
    prev=[0x13e], succ=[0xa8b]
    =================================
    0x14c: v14c(0x169) = CONST 
    0x14f: v14f(0x4) = CONST 
    0x152: v152 = CALLDATASIZE 
    0x153: v153 = SUB v152, v14f(0x4)
    0x155: v155 = ADD v14f(0x4), v153
    0x159: v159 = CALLDATALOAD v14f(0x4)
    0x15b: v15b(0x20) = CONST 
    0x15d: v15d(0x24) = ADD v15b(0x20), v14f(0x4)
    0x165: v165(0xa8b) = CONST 
    0x168: JUMP v165(0xa8b)

    Begin block 0xa8b
    prev=[0x14a], succ=[0xae2, 0xae6]
    =================================
    0xa8c: va8c(0x0) = CONST 
    0xa90: va90 = SLOAD va8c(0x0)
    0xa92: va92(0x100) = CONST 
    0xa95: va95(0x1) = EXP va92(0x100), va8c(0x0)
    0xa97: va97 = DIV va90, va95(0x1)
    0xa98: va98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaad: vaad = AND va98(0xffffffffffffffffffffffffffffffffffffffff), va97
    0xaae: vaae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac3: vac3 = AND vaae(0xffffffffffffffffffffffffffffffffffffffff), vaad
    0xac4: vac4 = CALLER 
    0xac5: vac5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xada: vada = AND vac5(0xffffffffffffffffffffffffffffffffffffffff), vac4
    0xadb: vadb = EQ vada, vac3
    0xadc: vadc = ISZERO vadb
    0xadd: vadd = ISZERO vadc
    0xade: vade(0xae6) = CONST 
    0xae1: JUMPI vade(0xae6), vadd

    Begin block 0xae2
    prev=[0xa8b], succ=[]
    =================================
    0xae2: vae2(0x0) = CONST 
    0xae5: REVERT vae2(0x0), vae2(0x0)

    Begin block 0xae6
    prev=[0xa8b], succ=[0x169]
    =================================
    0xae8: vae8(0x9) = CONST 
    0xaec: SSTORE vae8(0x9), v159
    0xaef: JUMP v14c(0x169)

    Begin block 0x169
    prev=[0xae6], succ=[]
    =================================
    0x16a: STOP 

}

function 0x1400(v1400arg0, v1400arg1) private {
    Begin block 0x1400
    prev=[], succ=[0x1457, 0x145b]
    =================================
    0x1401: v1401(0x0) = CONST 
    0x1405: v1405 = SLOAD v1401(0x0)
    0x1407: v1407(0x100) = CONST 
    0x140a: v140a(0x1) = EXP v1407(0x100), v1401(0x0)
    0x140c: v140c = DIV v1405, v140a(0x1)
    0x140d: v140d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1422: v1422 = AND v140d(0xffffffffffffffffffffffffffffffffffffffff), v140c
    0x1423: v1423(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1438: v1438 = AND v1423(0xffffffffffffffffffffffffffffffffffffffff), v1422
    0x1439: v1439 = CALLER 
    0x143a: v143a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144f: v144f = AND v143a(0xffffffffffffffffffffffffffffffffffffffff), v1439
    0x1450: v1450 = EQ v144f, v1438
    0x1451: v1451 = ISZERO v1450
    0x1452: v1452 = ISZERO v1451
    0x1453: v1453(0x145b) = CONST 
    0x1456: JUMPI v1453(0x145b), v1452

    Begin block 0x1457
    prev=[0x1400], succ=[]
    =================================
    0x1457: v1457(0x0) = CONST 
    0x145a: REVERT v1457(0x0), v1457(0x0)

    Begin block 0x145b
    prev=[0x1400], succ=[0x1498, 0x14a1]
    =================================
    0x145c: v145c = CALLER 
    0x145d: v145d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1472: v1472 = AND v145d(0xffffffffffffffffffffffffffffffffffffffff), v145c
    0x1473: v1473(0x8fc) = CONST 
    0x1479: v1479 = ISZERO v1400arg0
    0x147a: v147a = MUL v1479, v1473(0x8fc)
    0x147c: v147c(0x40) = CONST 
    0x147e: v147e = MLOAD v147c(0x40)
    0x147f: v147f(0x0) = CONST 
    0x1481: v1481(0x40) = CONST 
    0x1483: v1483 = MLOAD v1481(0x40)
    0x1486: v1486 = SUB v147e, v1483
    0x148b: v148b = CALL v147a, v1472, v1400arg0, v1483, v1486, v1483, v147f(0x0)
    0x1491: v1491 = ISZERO v148b
    0x1493: v1493 = ISZERO v1491
    0x1494: v1494(0x14a1) = CONST 
    0x1497: JUMPI v1494(0x14a1), v1493

    Begin block 0x1498
    prev=[0x145b], succ=[]
    =================================
    0x1498: v1498 = RETURNDATASIZE 
    0x1499: v1499(0x0) = CONST 
    0x149c: RETURNDATACOPY v1499(0x0), v1499(0x0), v1498
    0x149d: v149d = RETURNDATASIZE 
    0x149e: v149e(0x0) = CONST 
    0x14a0: REVERT v149e(0x0), v149d

    Begin block 0x14a1
    prev=[0x145b], succ=[]
    =================================
    0x14a4: RETURNPRIVATE v1400arg1

}

function 0x15ef(v15efarg0, v15efarg1) private {
    Begin block 0x15ef
    prev=[], succ=[0x1646, 0x164a]
    =================================
    0x15f0: v15f0(0x0) = CONST 
    0x15f4: v15f4 = SLOAD v15f0(0x0)
    0x15f6: v15f6(0x100) = CONST 
    0x15f9: v15f9(0x1) = EXP v15f6(0x100), v15f0(0x0)
    0x15fb: v15fb = DIV v15f4, v15f9(0x1)
    0x15fc: v15fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1611: v1611 = AND v15fc(0xffffffffffffffffffffffffffffffffffffffff), v15fb
    0x1612: v1612(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1627: v1627 = AND v1612(0xffffffffffffffffffffffffffffffffffffffff), v1611
    0x1628: v1628 = CALLER 
    0x1629: v1629(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x163e: v163e = AND v1629(0xffffffffffffffffffffffffffffffffffffffff), v1628
    0x163f: v163f = EQ v163e, v1627
    0x1640: v1640 = ISZERO v163f
    0x1641: v1641 = ISZERO v1640
    0x1642: v1642(0x164a) = CONST 
    0x1645: JUMPI v1642(0x164a), v1641

    Begin block 0x1646
    prev=[0x15ef], succ=[]
    =================================
    0x1646: v1646(0x0) = CONST 
    0x1649: REVERT v1646(0x0), v1646(0x0)

    Begin block 0x164a
    prev=[0x15ef], succ=[0x1660]
    =================================
    0x164c: v164c(0x5) = CONST 
    0x1650: v1650 = MLOAD v15efarg0
    0x1652: v1652(0x20) = CONST 
    0x1654: v1654 = ADD v1652(0x20), v15efarg0
    0x1656: v1656(0x1660) = CONST 
    0x165c: v165c(0x1a00) = CONST 
    0x165f: v165f_0 = CALLPRIVATE v165c(0x1a00), v1650, v1654, v164c(0x5), v1656(0x1660)

    Begin block 0x1660
    prev=[0x164a], succ=[]
    =================================
    0x1663: RETURNPRIVATE v15efarg1

}

function 0x1664(v1664arg0, v1664arg1, v1664arg2, v1664arg3) private {
    Begin block 0x1664
    prev=[], succ=[0x16bb, 0x16bf]
    =================================
    0x1665: v1665(0x0) = CONST 
    0x1667: v1667(0x3) = CONST 
    0x1669: v1669(0x0) = CONST 
    0x166c: v166c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1681: v1681 = AND v166c(0xffffffffffffffffffffffffffffffffffffffff), v1664arg2
    0x1682: v1682(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1697: v1697 = AND v1682(0xffffffffffffffffffffffffffffffffffffffff), v1681
    0x1699: MSTORE v1669(0x0), v1697
    0x169a: v169a(0x20) = CONST 
    0x169c: v169c(0x20) = ADD v169a(0x20), v1669(0x0)
    0x169f: MSTORE v169c(0x20), v1667(0x3)
    0x16a0: v16a0(0x20) = CONST 
    0x16a2: v16a2(0x40) = ADD v16a0(0x20), v169c(0x20)
    0x16a3: v16a3(0x0) = CONST 
    0x16a5: v16a5 = SHA3 v16a3(0x0), v16a2(0x40)
    0x16a6: v16a6(0x0) = CONST 
    0x16a9: v16a9 = SLOAD v16a5
    0x16ab: v16ab(0x100) = CONST 
    0x16ae: v16ae(0x1) = EXP v16ab(0x100), v16a6(0x0)
    0x16b0: v16b0 = DIV v16a9, v16ae(0x1)
    0x16b1: v16b1(0xff) = CONST 
    0x16b3: v16b3 = AND v16b1(0xff), v16b0
    0x16b4: v16b4 = ISZERO v16b3
    0x16b5: v16b5 = ISZERO v16b4
    0x16b6: v16b6 = ISZERO v16b5
    0x16b7: v16b7(0x16bf) = CONST 
    0x16ba: JUMPI v16b7(0x16bf), v16b6

    Begin block 0x16bb
    prev=[0x1664], succ=[]
    =================================
    0x16bb: v16bb(0x0) = CONST 
    0x16be: REVERT v16bb(0x0), v16bb(0x0)

    Begin block 0x16bf
    prev=[0x1664], succ=[0x16d7, 0x16db]
    =================================
    0x16c0: v16c0(0xa) = CONST 
    0x16c2: v16c2(0x0) = CONST 
    0x16c5: v16c5 = SLOAD v16c0(0xa)
    0x16c7: v16c7(0x100) = CONST 
    0x16ca: v16ca(0x1) = EXP v16c7(0x100), v16c2(0x0)
    0x16cc: v16cc = DIV v16c5, v16ca(0x1)
    0x16cd: v16cd(0xff) = CONST 
    0x16cf: v16cf = AND v16cd(0xff), v16cc
    0x16d0: v16d0 = ISZERO v16cf
    0x16d1: v16d1 = ISZERO v16d0
    0x16d2: v16d2 = ISZERO v16d1
    0x16d3: v16d3(0x16db) = CONST 
    0x16d6: JUMPI v16d3(0x16db), v16d2

    Begin block 0x16d7
    prev=[0x16bf], succ=[]
    =================================
    0x16d7: v16d7(0x0) = CONST 
    0x16da: REVERT v16d7(0x0), v16d7(0x0)

    Begin block 0x16db
    prev=[0x16bf], succ=[0x16fd, 0x1701]
    =================================
    0x16dc: v16dc(0x0) = CONST 
    0x16df: v16df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f4: v16f4 = AND v16df(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x16f5: v16f5 = EQ v16f4, v16dc(0x0)
    0x16f6: v16f6 = ISZERO v16f5
    0x16f7: v16f7 = ISZERO v16f6
    0x16f8: v16f8 = ISZERO v16f7
    0x16f9: v16f9(0x1701) = CONST 
    0x16fc: JUMPI v16f9(0x1701), v16f8

    Begin block 0x16fd
    prev=[0x16db], succ=[]
    =================================
    0x16fd: v16fd(0x0) = CONST 
    0x1700: REVERT v16fd(0x0), v16fd(0x0)

    Begin block 0x1701
    prev=[0x16db], succ=[0x170d, 0x1711]
    =================================
    0x1702: v1702(0x0) = CONST 
    0x1705: v1705 = LT v1664arg0, v1702(0x0)
    0x1706: v1706 = ISZERO v1705
    0x1707: v1707 = ISZERO v1706
    0x1708: v1708 = ISZERO v1707
    0x1709: v1709(0x1711) = CONST 
    0x170c: JUMPI v1709(0x1711), v1708

    Begin block 0x170d
    prev=[0x1701], succ=[]
    =================================
    0x170d: v170d(0x0) = CONST 
    0x1710: REVERT v170d(0x0), v170d(0x0)

    Begin block 0x1711
    prev=[0x1701], succ=[0x175b, 0x175f]
    =================================
    0x1713: v1713(0x1) = CONST 
    0x1715: v1715(0x0) = CONST 
    0x1718: v1718(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x172d: v172d = AND v1718(0xffffffffffffffffffffffffffffffffffffffff), v1664arg2
    0x172e: v172e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1743: v1743 = AND v172e(0xffffffffffffffffffffffffffffffffffffffff), v172d
    0x1745: MSTORE v1715(0x0), v1743
    0x1746: v1746(0x20) = CONST 
    0x1748: v1748(0x20) = ADD v1746(0x20), v1715(0x0)
    0x174b: MSTORE v1748(0x20), v1713(0x1)
    0x174c: v174c(0x20) = CONST 
    0x174e: v174e(0x40) = ADD v174c(0x20), v1748(0x20)
    0x174f: v174f(0x0) = CONST 
    0x1751: v1751 = SHA3 v174f(0x0), v174e(0x40)
    0x1752: v1752 = SLOAD v1751
    0x1753: v1753 = LT v1752, v1664arg0
    0x1754: v1754 = ISZERO v1753
    0x1755: v1755 = ISZERO v1754
    0x1756: v1756 = ISZERO v1755
    0x1757: v1757(0x175f) = CONST 
    0x175a: JUMPI v1757(0x175f), v1756

    Begin block 0x175b
    prev=[0x1711], succ=[]
    =================================
    0x175b: v175b(0x0) = CONST 
    0x175e: REVERT v175b(0x0), v175b(0x0)

    Begin block 0x175f
    prev=[0x1711], succ=[0x17e9, 0x17ed]
    =================================
    0x1760: v1760(0x1) = CONST 
    0x1762: v1762(0x0) = CONST 
    0x1765: v1765(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177a: v177a = AND v1765(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x177b: v177b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1790: v1790 = AND v177b(0xffffffffffffffffffffffffffffffffffffffff), v177a
    0x1792: MSTORE v1762(0x0), v1790
    0x1793: v1793(0x20) = CONST 
    0x1795: v1795(0x20) = ADD v1793(0x20), v1762(0x0)
    0x1798: MSTORE v1795(0x20), v1760(0x1)
    0x1799: v1799(0x20) = CONST 
    0x179b: v179b(0x40) = ADD v1799(0x20), v1795(0x20)
    0x179c: v179c(0x0) = CONST 
    0x179e: v179e = SHA3 v179c(0x0), v179b(0x40)
    0x179f: v179f = SLOAD v179e
    0x17a1: v17a1(0x1) = CONST 
    0x17a3: v17a3(0x0) = CONST 
    0x17a6: v17a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17bb: v17bb = AND v17a6(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x17bc: v17bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d1: v17d1 = AND v17bc(0xffffffffffffffffffffffffffffffffffffffff), v17bb
    0x17d3: MSTORE v17a3(0x0), v17d1
    0x17d4: v17d4(0x20) = CONST 
    0x17d6: v17d6(0x20) = ADD v17d4(0x20), v17a3(0x0)
    0x17d9: MSTORE v17d6(0x20), v17a1(0x1)
    0x17da: v17da(0x20) = CONST 
    0x17dc: v17dc(0x40) = ADD v17da(0x20), v17d6(0x20)
    0x17dd: v17dd(0x0) = CONST 
    0x17df: v17df = SHA3 v17dd(0x0), v17dc(0x40)
    0x17e0: v17e0 = SLOAD v17df
    0x17e1: v17e1 = ADD v17e0, v1664arg0
    0x17e2: v17e2 = GT v17e1, v179f
    0x17e3: v17e3 = ISZERO v17e2
    0x17e4: v17e4 = ISZERO v17e3
    0x17e5: v17e5(0x17ed) = CONST 
    0x17e8: JUMPI v17e5(0x17ed), v17e4

    Begin block 0x17e9
    prev=[0x175f], succ=[]
    =================================
    0x17e9: v17e9(0x0) = CONST 
    0x17ec: REVERT v17e9(0x0), v17e9(0x0)

    Begin block 0x17ed
    prev=[0x175f], succ=[0x19f9, 0x19fa]
    =================================
    0x17ee: v17ee(0x1) = CONST 
    0x17f0: v17f0(0x0) = CONST 
    0x17f3: v17f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1808: v1808 = AND v17f3(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x1809: v1809(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x181e: v181e = AND v1809(0xffffffffffffffffffffffffffffffffffffffff), v1808
    0x1820: MSTORE v17f0(0x0), v181e
    0x1821: v1821(0x20) = CONST 
    0x1823: v1823(0x20) = ADD v1821(0x20), v17f0(0x0)
    0x1826: MSTORE v1823(0x20), v17ee(0x1)
    0x1827: v1827(0x20) = CONST 
    0x1829: v1829(0x40) = ADD v1827(0x20), v1823(0x20)
    0x182a: v182a(0x0) = CONST 
    0x182c: v182c = SHA3 v182a(0x0), v1829(0x40)
    0x182d: v182d = SLOAD v182c
    0x182e: v182e(0x1) = CONST 
    0x1830: v1830(0x0) = CONST 
    0x1833: v1833(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1848: v1848 = AND v1833(0xffffffffffffffffffffffffffffffffffffffff), v1664arg2
    0x1849: v1849(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x185e: v185e = AND v1849(0xffffffffffffffffffffffffffffffffffffffff), v1848
    0x1860: MSTORE v1830(0x0), v185e
    0x1861: v1861(0x20) = CONST 
    0x1863: v1863(0x20) = ADD v1861(0x20), v1830(0x0)
    0x1866: MSTORE v1863(0x20), v182e(0x1)
    0x1867: v1867(0x20) = CONST 
    0x1869: v1869(0x40) = ADD v1867(0x20), v1863(0x20)
    0x186a: v186a(0x0) = CONST 
    0x186c: v186c = SHA3 v186a(0x0), v1869(0x40)
    0x186d: v186d = SLOAD v186c
    0x186e: v186e = ADD v186d, v182d
    0x1872: v1872(0x1) = CONST 
    0x1874: v1874(0x0) = CONST 
    0x1877: v1877(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188c: v188c = AND v1877(0xffffffffffffffffffffffffffffffffffffffff), v1664arg2
    0x188d: v188d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a2: v18a2 = AND v188d(0xffffffffffffffffffffffffffffffffffffffff), v188c
    0x18a4: MSTORE v1874(0x0), v18a2
    0x18a5: v18a5(0x20) = CONST 
    0x18a7: v18a7(0x20) = ADD v18a5(0x20), v1874(0x0)
    0x18aa: MSTORE v18a7(0x20), v1872(0x1)
    0x18ab: v18ab(0x20) = CONST 
    0x18ad: v18ad(0x40) = ADD v18ab(0x20), v18a7(0x20)
    0x18ae: v18ae(0x0) = CONST 
    0x18b0: v18b0 = SHA3 v18ae(0x0), v18ad(0x40)
    0x18b1: v18b1(0x0) = CONST 
    0x18b5: v18b5 = SLOAD v18b0
    0x18b6: v18b6 = SUB v18b5, v1664arg0
    0x18bc: SSTORE v18b0, v18b6
    0x18bf: v18bf(0x1) = CONST 
    0x18c1: v18c1(0x0) = CONST 
    0x18c4: v18c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d9: v18d9 = AND v18c4(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x18da: v18da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ef: v18ef = AND v18da(0xffffffffffffffffffffffffffffffffffffffff), v18d9
    0x18f1: MSTORE v18c1(0x0), v18ef
    0x18f2: v18f2(0x20) = CONST 
    0x18f4: v18f4(0x20) = ADD v18f2(0x20), v18c1(0x0)
    0x18f7: MSTORE v18f4(0x20), v18bf(0x1)
    0x18f8: v18f8(0x20) = CONST 
    0x18fa: v18fa(0x40) = ADD v18f8(0x20), v18f4(0x20)
    0x18fb: v18fb(0x0) = CONST 
    0x18fd: v18fd = SHA3 v18fb(0x0), v18fa(0x40)
    0x18fe: v18fe(0x0) = CONST 
    0x1902: v1902 = SLOAD v18fd
    0x1903: v1903 = ADD v1902, v1664arg0
    0x1909: SSTORE v18fd, v1903
    0x190c: v190c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1921: v1921 = AND v190c(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x1923: v1923(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1938: v1938 = AND v1923(0xffffffffffffffffffffffffffffffffffffffff), v1664arg2
    0x1939: v1939(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x195b: v195b(0x40) = CONST 
    0x195d: v195d = MLOAD v195b(0x40)
    0x1961: MSTORE v195d, v1664arg0
    0x1962: v1962(0x20) = CONST 
    0x1964: v1964 = ADD v1962(0x20), v195d
    0x1968: v1968(0x40) = CONST 
    0x196a: v196a = MLOAD v1968(0x40)
    0x196d: v196d = SUB v1964, v196a
    0x196f: LOG3 v196a, v196d, v1939(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1938, v1921
    0x1971: v1971(0x1) = CONST 
    0x1973: v1973(0x0) = CONST 
    0x1976: v1976(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x198b: v198b = AND v1976(0xffffffffffffffffffffffffffffffffffffffff), v1664arg1
    0x198c: v198c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a1: v19a1 = AND v198c(0xffffffffffffffffffffffffffffffffffffffff), v198b
    0x19a3: MSTORE v1973(0x0), v19a1
    0x19a4: v19a4(0x20) = CONST 
    0x19a6: v19a6(0x20) = ADD v19a4(0x20), v1973(0x0)
    0x19a9: MSTORE v19a6(0x20), v1971(0x1)
    0x19aa: v19aa(0x20) = CONST 
    0x19ac: v19ac(0x40) = ADD v19aa(0x20), v19a6(0x20)
    0x19ad: v19ad(0x0) = CONST 
    0x19af: v19af = SHA3 v19ad(0x0), v19ac(0x40)
    0x19b0: v19b0 = SLOAD v19af
    0x19b1: v19b1(0x1) = CONST 
    0x19b3: v19b3(0x0) = CONST 
    0x19b6: v19b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19cb: v19cb = AND v19b6(0xffffffffffffffffffffffffffffffffffffffff), v1664arg2
    0x19cc: v19cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19e1: v19e1 = AND v19cc(0xffffffffffffffffffffffffffffffffffffffff), v19cb
    0x19e3: MSTORE v19b3(0x0), v19e1
    0x19e4: v19e4(0x20) = CONST 
    0x19e6: v19e6(0x20) = ADD v19e4(0x20), v19b3(0x0)
    0x19e9: MSTORE v19e6(0x20), v19b1(0x1)
    0x19ea: v19ea(0x20) = CONST 
    0x19ec: v19ec(0x40) = ADD v19ea(0x20), v19e6(0x20)
    0x19ed: v19ed(0x0) = CONST 
    0x19ef: v19ef = SHA3 v19ed(0x0), v19ec(0x40)
    0x19f0: v19f0 = SLOAD v19ef
    0x19f1: v19f1 = ADD v19f0, v19b0
    0x19f2: v19f2 = EQ v19f1, v186e
    0x19f3: v19f3 = ISZERO v19f2
    0x19f4: v19f4 = ISZERO v19f3
    0x19f5: v19f5(0x19fa) = CONST 
    0x19f8: JUMPI v19f5(0x19fa), v19f4

    Begin block 0x19f9
    prev=[0x17ed], succ=[]
    =================================
    0x19f9: THROW 

    Begin block 0x19fa
    prev=[0x17ed], succ=[]
    =================================
    0x19ff: RETURNPRIVATE v1664arg3

}

function name()() public {
    Begin block 0x16b
    prev=[], succ=[0x173, 0x177]
    =================================
    0x16c: v16c = CALLVALUE 
    0x16e: v16e = ISZERO v16c
    0x16f: v16f(0x177) = CONST 
    0x172: JUMPI v16f(0x177), v16e

    Begin block 0x173
    prev=[0x16b], succ=[]
    =================================
    0x173: v173(0x0) = CONST 
    0x176: REVERT v173(0x0), v173(0x0)

    Begin block 0x177
    prev=[0x16b], succ=[0x180]
    =================================
    0x179: v179(0x180) = CONST 
    0x17c: v17c(0xaf0) = CONST 
    0x17f: v17f_0, v17f_1 = CALLPRIVATE v17c(0xaf0), v179(0x180)

    Begin block 0x180
    prev=[0x177], succ=[0x1a5]
    =================================
    0x181: v181(0x40) = CONST 
    0x183: v183 = MLOAD v181(0x40)
    0x186: v186(0x20) = CONST 
    0x188: v188 = ADD v186(0x20), v183
    0x18b: v18b = SUB v188, v183
    0x18d: MSTORE v183, v18b
    0x191: v191 = MLOAD v17f_0
    0x193: MSTORE v188, v191
    0x194: v194(0x20) = CONST 
    0x196: v196 = ADD v194(0x20), v188
    0x19a: v19a = MLOAD v17f_0
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e = ADD v19c(0x20), v17f_0
    0x1a3: v1a3(0x0) = CONST 
    0x35c0: v35c0(0x1a5) = CONST 
    0x35e0: JUMP v35c0(0x1a5)

    Begin block 0x1a5
    prev=[0x180, 0x1ae], succ=[0x1ae, 0x1c0]
    =================================
    0x1a5_0x0: v1a5_0 = PHI v1a3(0x0), v1b9
    0x1a8: v1a8 = LT v1a5_0, v19a
    0x1a9: v1a9 = ISZERO v1a8
    0x1aa: v1aa(0x1c0) = CONST 
    0x1ad: JUMPI v1aa(0x1c0), v1a9

    Begin block 0x1ae
    prev=[0x1a5], succ=[0x1a5]
    =================================
    0x1ae_0x0: v1ae_0 = PHI v1a3(0x0), v1b9
    0x1b0: v1b0 = ADD v19e, v1ae_0
    0x1b1: v1b1 = MLOAD v1b0
    0x1b4: v1b4 = ADD v196, v1ae_0
    0x1b5: MSTORE v1b4, v1b1
    0x1b6: v1b6(0x20) = CONST 
    0x1b9: v1b9 = ADD v1ae_0, v1b6(0x20)
    0x1bc: v1bc(0x1a5) = CONST 
    0x1bf: JUMP v1bc(0x1a5)

    Begin block 0x1c0
    prev=[0x1a5], succ=[0x1d4, 0x1ed]
    =================================
    0x1c9: v1c9 = ADD v19a, v196
    0x1cb: v1cb(0x1f) = CONST 
    0x1cd: v1cd = AND v1cb(0x1f), v19a
    0x1cf: v1cf = ISZERO v1cd
    0x1d0: v1d0(0x1ed) = CONST 
    0x1d3: JUMPI v1d0(0x1ed), v1cf

    Begin block 0x1d4
    prev=[0x1c0], succ=[0x1ed]
    =================================
    0x1d6: v1d6 = SUB v1c9, v1cd
    0x1d8: v1d8 = MLOAD v1d6
    0x1d9: v1d9(0x1) = CONST 
    0x1dc: v1dc(0x20) = CONST 
    0x1de: v1de = SUB v1dc(0x20), v1cd
    0x1df: v1df(0x100) = CONST 
    0x1e2: v1e2 = EXP v1df(0x100), v1de
    0x1e3: v1e3 = SUB v1e2, v1d9(0x1)
    0x1e4: v1e4 = NOT v1e3
    0x1e5: v1e5 = AND v1e4, v1d8
    0x1e7: MSTORE v1d6, v1e5
    0x1e8: v1e8(0x20) = CONST 
    0x1ea: v1ea = ADD v1e8(0x20), v1d6
    0x3fc0: v3fc0(0x1ed) = CONST 
    0x3fe0: JUMP v3fc0(0x1ed)

    Begin block 0x1ed
    prev=[0x1c0, 0x1d4], succ=[]
    =================================
    0x1ed_0x1: v1ed_1 = PHI v1c9, v1ea
    0x1f3: v1f3(0x40) = CONST 
    0x1f5: v1f5 = MLOAD v1f3(0x40)
    0x1f8: v1f8 = SUB v1ed_1, v1f5
    0x1fa: RETURN v1f5, v1f8

}

function 0x1a00(v1a00arg0, v1a00arg1, v1a00arg2, v1a00arg3) private {
    Begin block 0x1a00
    prev=[], succ=[0x1a31, 0x1a41]
    =================================
    0x1a03: v1a03 = SLOAD v1a00arg2
    0x1a04: v1a04(0x1) = CONST 
    0x1a07: v1a07(0x1) = CONST 
    0x1a09: v1a09 = AND v1a07(0x1), v1a03
    0x1a0a: v1a0a = ISZERO v1a09
    0x1a0b: v1a0b(0x100) = CONST 
    0x1a0e: v1a0e = MUL v1a0b(0x100), v1a0a
    0x1a0f: v1a0f = SUB v1a0e, v1a04(0x1)
    0x1a10: v1a10 = AND v1a0f, v1a03
    0x1a11: v1a11(0x2) = CONST 
    0x1a14: v1a14 = DIV v1a10, v1a11(0x2)
    0x1a16: v1a16(0x0) = CONST 
    0x1a18: MSTORE v1a16(0x0), v1a00arg2
    0x1a19: v1a19(0x20) = CONST 
    0x1a1b: v1a1b(0x0) = CONST 
    0x1a1d: v1a1d = SHA3 v1a1b(0x0), v1a19(0x20)
    0x1a1f: v1a1f(0x1f) = CONST 
    0x1a21: v1a21 = ADD v1a1f(0x1f), v1a14
    0x1a22: v1a22(0x20) = CONST 
    0x1a25: v1a25 = DIV v1a21, v1a22(0x20)
    0x1a27: v1a27 = ADD v1a1d, v1a25
    0x1a2a: v1a2a(0x1f) = CONST 
    0x1a2c: v1a2c = LT v1a2a(0x1f), v1a00arg0
    0x1a2d: v1a2d(0x1a41) = CONST 
    0x1a30: JUMPI v1a2d(0x1a41), v1a2c

    Begin block 0x1a31
    prev=[0x1a00], succ=[0x1a6f]
    =================================
    0x1a32: v1a32 = MLOAD v1a00arg1
    0x1a33: v1a33(0xff) = CONST 
    0x1a35: v1a35(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1a33(0xff)
    0x1a36: v1a36 = AND v1a35(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1a32
    0x1a39: v1a39 = ADD v1a00arg0, v1a00arg0
    0x1a3a: v1a3a = OR v1a39, v1a36
    0x1a3c: SSTORE v1a00arg2, v1a3a
    0x1a3d: v1a3d(0x1a6f) = CONST 
    0x1a40: JUMP v1a3d(0x1a6f)

    Begin block 0x1a6f
    prev=[0x1a41, 0x1a31, 0x1a6e], succ=[0x1a7c]
    =================================
    0x1a6f_0x1: v1a6f_1 = PHI v1a1d, v1a68
    0x1a73: v1a73(0x1a7c) = CONST 
    0x1a78: v1a78(0x1a80) = CONST 
    0x1a7b: v1a7b_0 = CALLPRIVATE v1a78(0x1a80), v1a6f_1, v1a27, v1a73(0x1a7c)

    Begin block 0x1a7c
    prev=[0x1a6f], succ=[]
    =================================
    0x1a7f: RETURNPRIVATE v1a00arg3, v1a00arg2

    Begin block 0x1a41
    prev=[0x1a00], succ=[0x1a50, 0x1a6f]
    =================================
    0x1a44: v1a44 = ADD v1a00arg0, v1a00arg0
    0x1a45: v1a45(0x1) = CONST 
    0x1a47: v1a47 = ADD v1a45(0x1), v1a44
    0x1a49: SSTORE v1a00arg2, v1a47
    0x1a4b: v1a4b = ISZERO v1a00arg0
    0x1a4c: v1a4c(0x1a6f) = CONST 
    0x1a4f: JUMPI v1a4c(0x1a6f), v1a4b

    Begin block 0x1a50
    prev=[0x1a41], succ=[0x1a53]
    =================================
    0x1a52: v1a52 = ADD v1a00arg1, v1a00arg0
    0xa3c0: va3c0(0x1a53) = CONST 
    0xa3e0: JUMP va3c0(0x1a53)

    Begin block 0x1a53
    prev=[0x1a50, 0x1a5c], succ=[0x1a5c, 0x1a6e]
    =================================
    0x1a53_0x2: v1a53_2 = PHI v1a63, v1a00arg1
    0x1a56: v1a56 = GT v1a52, v1a53_2
    0x1a57: v1a57 = ISZERO v1a56
    0x1a58: v1a58(0x1a6e) = CONST 
    0x1a5b: JUMPI v1a58(0x1a6e), v1a57

    Begin block 0x1a5c
    prev=[0x1a53], succ=[0x1a53]
    =================================
    0x1a5c_0x1: v1a5c_1 = PHI v1a1d, v1a68
    0x1a5c_0x2: v1a5c_2 = PHI v1a63, v1a00arg1
    0x1a5d: v1a5d = MLOAD v1a5c_2
    0x1a5f: SSTORE v1a5c_1, v1a5d
    0x1a61: v1a61(0x20) = CONST 
    0x1a63: v1a63 = ADD v1a61(0x20), v1a5c_2
    0x1a66: v1a66(0x1) = CONST 
    0x1a68: v1a68 = ADD v1a66(0x1), v1a5c_1
    0x1a6a: v1a6a(0x1a53) = CONST 
    0x1a6d: JUMP v1a6a(0x1a53)

    Begin block 0x1a6e
    prev=[0x1a53], succ=[0x1a6f]
    =================================
    0xadc0: vadc0(0x1a6f) = CONST 
    0xade0: JUMP vadc0(0x1a6f)

}

function 0x1a80(v1a80arg0, v1a80arg1, v1a80arg2) private {
    Begin block 0x1a80
    prev=[], succ=[0x1aa2]
    =================================
    0x1a81: v1a81(0x1aa2) = CONST 
    0xb7c0: vb7c0(0x1a86) = CONST 
    0xb7e0: vb7e0_0 = CALLPRIVATE vb7c0(0x1a86), v1a80arg0, v1a80arg1, v1a81(0x1aa2)

    Begin block 0x1aa2
    prev=[0x1a80], succ=[]
    =================================
    0x1aa4: RETURNPRIVATE v1a80arg2, vb7e0_0

}

function 0x1a86(v1a86arg0, v1a86arg1, v1a86arg2) private {
    Begin block 0x1a86
    prev=[0x1a8f], succ=[0x1a8f, 0x1a9e]
    =================================
    0x1a86_0x0: v1a86_0 = PHI v1a99, v1a86arg0
    0x1a89: v1a89 = GT v1a86arg1, v1a86_0
    0x1a8a: v1a8a = ISZERO v1a89
    0x1a8b: v1a8b(0x1a9e) = CONST 
    0x1a8e: JUMPI v1a8b(0x1a9e), v1a8a

    Begin block 0x1a8f
    prev=[0x1a86], succ=[0x1a86]
    =================================
    0x1a8f: v1a8f(0x0) = CONST 
    0x1a8f_0x0: v1a8f_0 = PHI v1a99, v1a86arg0
    0x1a92: v1a92(0x0) = CONST 
    0x1a95: SSTORE v1a8f_0, v1a92(0x0)
    0x1a97: v1a97(0x1) = CONST 
    0x1a99: v1a99 = ADD v1a97(0x1), v1a8f_0
    0x1a9a: v1a9a(0x1a86) = CONST 
    0x1a9d: JUMP v1a9a(0x1a86)

    Begin block 0x1a86
    prev=[0x1a8f], succ=[0x1a8f, 0x1a9e]
    =================================
    0x1a86_0x0: v1a86_0 = PHI v1a99, v1a86arg0
    0x1a89: v1a89 = GT v1a86arg1, v1a86_0
    0x1a8a: v1a8a = ISZERO v1a89
    0x1a8b: v1a8b(0x1a9e) = CONST 
    0x1a8e: JUMPI v1a8b(0x1a9e), v1a8a

    Begin block 0x1a9e
    prev=[0x1a86], succ=[]
    =================================
    0x1aa1: RETURNPRIVATE v1a86arg2, v1a86arg1

}

function stop()() public {
    Begin block 0x1fb
    prev=[], succ=[0x203, 0x207]
    =================================
    0x1fc: v1fc = CALLVALUE 
    0x1fe: v1fe = ISZERO v1fc
    0x1ff: v1ff(0x207) = CONST 
    0x202: JUMPI v1ff(0x207), v1fe

    Begin block 0x203
    prev=[0x1fb], succ=[]
    =================================
    0x203: v203(0x0) = CONST 
    0x206: REVERT v203(0x0), v203(0x0)

    Begin block 0x207
    prev=[0x1fb], succ=[0xb8e]
    =================================
    0x209: v209(0x210) = CONST 
    0x20c: v20c(0xb8e) = CONST 
    0x20f: JUMP v20c(0xb8e)

    Begin block 0xb8e
    prev=[0x207], succ=[0xbe5, 0xbe9]
    =================================
    0xb8f: vb8f(0x0) = CONST 
    0xb93: vb93 = SLOAD vb8f(0x0)
    0xb95: vb95(0x100) = CONST 
    0xb98: vb98(0x1) = EXP vb95(0x100), vb8f(0x0)
    0xb9a: vb9a = DIV vb93, vb98(0x1)
    0xb9b: vb9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb0: vbb0 = AND vb9b(0xffffffffffffffffffffffffffffffffffffffff), vb9a
    0xbb1: vbb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc6: vbc6 = AND vbb1(0xffffffffffffffffffffffffffffffffffffffff), vbb0
    0xbc7: vbc7 = CALLER 
    0xbc8: vbc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdd: vbdd = AND vbc8(0xffffffffffffffffffffffffffffffffffffffff), vbc7
    0xbde: vbde = EQ vbdd, vbc6
    0xbdf: vbdf = ISZERO vbde
    0xbe0: vbe0 = ISZERO vbdf
    0xbe1: vbe1(0xbe9) = CONST 
    0xbe4: JUMPI vbe1(0xbe9), vbe0

    Begin block 0xbe5
    prev=[0xb8e], succ=[]
    =================================
    0xbe5: vbe5(0x0) = CONST 
    0xbe8: REVERT vbe5(0x0), vbe5(0x0)

    Begin block 0xbe9
    prev=[0xb8e], succ=[0x210]
    =================================
    0xbea: vbea(0x1) = CONST 
    0xbec: vbec(0xa) = CONST 
    0xbee: vbee(0x0) = CONST 
    0xbf0: vbf0(0x100) = CONST 
    0xbf3: vbf3(0x1) = EXP vbf0(0x100), vbee(0x0)
    0xbf5: vbf5 = SLOAD vbec(0xa)
    0xbf7: vbf7(0xff) = CONST 
    0xbf9: vbf9(0xff) = MUL vbf7(0xff), vbf3(0x1)
    0xbfa: vbfa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vbf9(0xff)
    0xbfb: vbfb = AND vbfa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vbf5
    0xbfe: vbfe(0x0) = ISZERO vbea(0x1)
    0xbff: vbff(0x1) = ISZERO vbfe(0x0)
    0xc00: vc00(0x1) = MUL vbff(0x1), vbf3(0x1)
    0xc01: vc01 = OR vc00(0x1), vbfb
    0xc03: SSTORE vbec(0xa), vc01
    0xc05: JUMP v209(0x210)

    Begin block 0x210
    prev=[0xbe9], succ=[]
    =================================
    0x211: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x212
    prev=[], succ=[0x21a, 0x21e]
    =================================
    0x213: v213 = CALLVALUE 
    0x215: v215 = ISZERO v213
    0x216: v216(0x21e) = CONST 
    0x219: JUMPI v216(0x21e), v215

    Begin block 0x21a
    prev=[0x212], succ=[]
    =================================
    0x21a: v21a(0x0) = CONST 
    0x21d: REVERT v21a(0x0), v21a(0x0)

    Begin block 0x21e
    prev=[0x212], succ=[0x25d]
    =================================
    0x220: v220(0x25d) = CONST 
    0x223: v223(0x4) = CONST 
    0x226: v226 = CALLDATASIZE 
    0x227: v227 = SUB v226, v223(0x4)
    0x229: v229 = ADD v223(0x4), v227
    0x22d: v22d = CALLDATALOAD v223(0x4)
    0x22e: v22e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x243: v243 = AND v22e(0xffffffffffffffffffffffffffffffffffffffff), v22d
    0x245: v245(0x20) = CONST 
    0x247: v247(0x24) = ADD v245(0x20), v223(0x4)
    0x24d: v24d = CALLDATALOAD v247(0x24)
    0x24f: v24f(0x20) = CONST 
    0x251: v251(0x44) = ADD v24f(0x20), v247(0x24)
    0x259: v259(0xc06) = CONST 
    0x25c: v25c_0 = CALLPRIVATE v259(0xc06), v24d, v243, v220(0x25d)

    Begin block 0x25d
    prev=[0x21e], succ=[]
    =================================
    0x25e: v25e(0x40) = CONST 
    0x260: v260 = MLOAD v25e(0x40)
    0x263: v263 = ISZERO v25c_0
    0x264: v264 = ISZERO v263
    0x265: v265 = ISZERO v264
    0x266: v266 = ISZERO v265
    0x268: MSTORE v260, v266
    0x269: v269(0x20) = CONST 
    0x26b: v26b = ADD v269(0x20), v260
    0x26f: v26f(0x40) = CONST 
    0x271: v271 = MLOAD v26f(0x40)
    0x274: v274 = SUB v26b, v271
    0x276: RETURN v271, v274

}

function totalSupply()() public {
    Begin block 0x277
    prev=[], succ=[0x27f, 0x283]
    =================================
    0x278: v278 = CALLVALUE 
    0x27a: v27a = ISZERO v278
    0x27b: v27b(0x283) = CONST 
    0x27e: JUMPI v27b(0x283), v27a

    Begin block 0x27f
    prev=[0x277], succ=[]
    =================================
    0x27f: v27f(0x0) = CONST 
    0x282: REVERT v27f(0x0), v27f(0x0)

    Begin block 0x283
    prev=[0x277], succ=[0xc93]
    =================================
    0x285: v285(0x28c) = CONST 
    0x288: v288(0xc93) = CONST 
    0x28b: JUMP v288(0xc93)

    Begin block 0xc93
    prev=[0x283], succ=[0x28c]
    =================================
    0xc94: vc94(0x7) = CONST 
    0xc96: vc96 = SLOAD vc94(0x7)
    0xc98: JUMP v285(0x28c)

    Begin block 0x28c
    prev=[0xc93], succ=[]
    =================================
    0x28d: v28d(0x40) = CONST 
    0x28f: v28f = MLOAD v28d(0x40)
    0x293: MSTORE v28f, vc96
    0x294: v294(0x20) = CONST 
    0x296: v296 = ADD v294(0x20), v28f
    0x29a: v29a(0x40) = CONST 
    0x29c: v29c = MLOAD v29a(0x40)
    0x29f: v29f = SUB v296, v29c
    0x2a1: RETURN v29c, v29f

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2a2
    prev=[], succ=[0x2aa, 0x2ae]
    =================================
    0x2a3: v2a3 = CALLVALUE 
    0x2a5: v2a5 = ISZERO v2a3
    0x2a6: v2a6(0x2ae) = CONST 
    0x2a9: JUMPI v2a6(0x2ae), v2a5

    Begin block 0x2aa
    prev=[0x2a2], succ=[]
    =================================
    0x2aa: v2aa(0x0) = CONST 
    0x2ad: REVERT v2aa(0x0), v2aa(0x0)

    Begin block 0x2ae
    prev=[0x2a2], succ=[0xc99]
    =================================
    0x2b0: v2b0(0x30d) = CONST 
    0x2b3: v2b3(0x4) = CONST 
    0x2b6: v2b6 = CALLDATASIZE 
    0x2b7: v2b7 = SUB v2b6, v2b3(0x4)
    0x2b9: v2b9 = ADD v2b3(0x4), v2b7
    0x2bd: v2bd = CALLDATALOAD v2b3(0x4)
    0x2be: v2be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d3: v2d3 = AND v2be(0xffffffffffffffffffffffffffffffffffffffff), v2bd
    0x2d5: v2d5(0x20) = CONST 
    0x2d7: v2d7(0x24) = ADD v2d5(0x20), v2b3(0x4)
    0x2dd: v2dd = CALLDATALOAD v2d7(0x24)
    0x2de: v2de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f3: v2f3 = AND v2de(0xffffffffffffffffffffffffffffffffffffffff), v2dd
    0x2f5: v2f5(0x20) = CONST 
    0x2f7: v2f7(0x44) = ADD v2f5(0x20), v2d7(0x24)
    0x2fd: v2fd = CALLDATALOAD v2f7(0x44)
    0x2ff: v2ff(0x20) = CONST 
    0x301: v301(0x64) = ADD v2ff(0x20), v2f7(0x44)
    0x309: v309(0xc99) = CONST 
    0x30c: JUMP v309(0xc99)

    Begin block 0xc99
    prev=[0x2ae], succ=[0xd22, 0xd26]
    =================================
    0xc9a: vc9a(0x0) = CONST 
    0xc9c: vc9c(0x2) = CONST 
    0xc9e: vc9e(0x0) = CONST 
    0xca1: vca1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb6: vcb6 = AND vca1(0xffffffffffffffffffffffffffffffffffffffff), v2d3
    0xcb7: vcb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccc: vccc = AND vcb7(0xffffffffffffffffffffffffffffffffffffffff), vcb6
    0xcce: MSTORE vc9e(0x0), vccc
    0xccf: vccf(0x20) = CONST 
    0xcd1: vcd1(0x20) = ADD vccf(0x20), vc9e(0x0)
    0xcd4: MSTORE vcd1(0x20), vc9c(0x2)
    0xcd5: vcd5(0x20) = CONST 
    0xcd7: vcd7(0x40) = ADD vcd5(0x20), vcd1(0x20)
    0xcd8: vcd8(0x0) = CONST 
    0xcda: vcda = SHA3 vcd8(0x0), vcd7(0x40)
    0xcdb: vcdb(0x0) = CONST 
    0xcdd: vcdd = CALLER 
    0xcde: vcde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf3: vcf3 = AND vcde(0xffffffffffffffffffffffffffffffffffffffff), vcdd
    0xcf4: vcf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd09: vd09 = AND vcf4(0xffffffffffffffffffffffffffffffffffffffff), vcf3
    0xd0b: MSTORE vcdb(0x0), vd09
    0xd0c: vd0c(0x20) = CONST 
    0xd0e: vd0e(0x20) = ADD vd0c(0x20), vcdb(0x0)
    0xd11: MSTORE vd0e(0x20), vcda
    0xd12: vd12(0x20) = CONST 
    0xd14: vd14(0x40) = ADD vd12(0x20), vd0e(0x20)
    0xd15: vd15(0x0) = CONST 
    0xd17: vd17 = SHA3 vd15(0x0), vd14(0x40)
    0xd18: vd18 = SLOAD vd17
    0xd1a: vd1a = GT v2fd, vd18
    0xd1b: vd1b = ISZERO vd1a
    0xd1c: vd1c = ISZERO vd1b
    0xd1d: vd1d = ISZERO vd1c
    0xd1e: vd1e(0xd26) = CONST 
    0xd21: JUMPI vd1e(0xd26), vd1d

    Begin block 0xd22
    prev=[0xc99], succ=[]
    =================================
    0xd22: vd22(0x0) = CONST 
    0xd25: REVERT vd22(0x0), vd22(0x0)

    Begin block 0xd26
    prev=[0xc99], succ=[0xdbb]
    =================================
    0xd28: vd28(0x2) = CONST 
    0xd2a: vd2a(0x0) = CONST 
    0xd2d: vd2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd42: vd42 = AND vd2d(0xffffffffffffffffffffffffffffffffffffffff), v2d3
    0xd43: vd43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd58: vd58 = AND vd43(0xffffffffffffffffffffffffffffffffffffffff), vd42
    0xd5a: MSTORE vd2a(0x0), vd58
    0xd5b: vd5b(0x20) = CONST 
    0xd5d: vd5d(0x20) = ADD vd5b(0x20), vd2a(0x0)
    0xd60: MSTORE vd5d(0x20), vd28(0x2)
    0xd61: vd61(0x20) = CONST 
    0xd63: vd63(0x40) = ADD vd61(0x20), vd5d(0x20)
    0xd64: vd64(0x0) = CONST 
    0xd66: vd66 = SHA3 vd64(0x0), vd63(0x40)
    0xd67: vd67(0x0) = CONST 
    0xd69: vd69 = CALLER 
    0xd6a: vd6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7f: vd7f = AND vd6a(0xffffffffffffffffffffffffffffffffffffffff), vd69
    0xd80: vd80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd95: vd95 = AND vd80(0xffffffffffffffffffffffffffffffffffffffff), vd7f
    0xd97: MSTORE vd67(0x0), vd95
    0xd98: vd98(0x20) = CONST 
    0xd9a: vd9a(0x20) = ADD vd98(0x20), vd67(0x0)
    0xd9d: MSTORE vd9a(0x20), vd66
    0xd9e: vd9e(0x20) = CONST 
    0xda0: vda0(0x40) = ADD vd9e(0x20), vd9a(0x20)
    0xda1: vda1(0x0) = CONST 
    0xda3: vda3 = SHA3 vda1(0x0), vda0(0x40)
    0xda4: vda4(0x0) = CONST 
    0xda8: vda8 = SLOAD vda3
    0xda9: vda9 = SUB vda8, v2fd
    0xdaf: SSTORE vda3, vda9
    0xdb1: vdb1(0xdbb) = CONST 
    0xdb7: vdb7(0x1664) = CONST 
    0xdba: CALLPRIVATE vdb7(0x1664), v2fd, v2f3, v2d3, vdb1(0xdbb)

    Begin block 0xdbb
    prev=[0xd26], succ=[0x30d]
    =================================
    0xdbc: vdbc(0x1) = CONST 
    0xdc5: JUMP v2b0(0x30d)

    Begin block 0x30d
    prev=[0xdbb], succ=[]
    =================================
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x313: v313 = ISZERO vdbc(0x1)
    0x314: v314 = ISZERO v313
    0x315: v315 = ISZERO v314
    0x316: v316 = ISZERO v315
    0x318: MSTORE v310, v316
    0x319: v319(0x20) = CONST 
    0x31b: v31b = ADD v319(0x20), v310
    0x31f: v31f(0x40) = CONST 
    0x321: v321 = MLOAD v31f(0x40)
    0x324: v324 = SUB v31b, v321
    0x326: RETURN v321, v324

}

function decimals()() public {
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
    prev=[0x327], succ=[0xdc6]
    =================================
    0x335: v335(0x33c) = CONST 
    0x338: v338(0xdc6) = CONST 
    0x33b: JUMP v338(0xdc6)

    Begin block 0xdc6
    prev=[0x333], succ=[0x33c]
    =================================
    0xdc7: vdc7(0x6) = CONST 
    0xdc9: vdc9(0x0) = CONST 
    0xdcc: vdcc = SLOAD vdc7(0x6)
    0xdce: vdce(0x100) = CONST 
    0xdd1: vdd1(0x1) = EXP vdce(0x100), vdc9(0x0)
    0xdd3: vdd3 = DIV vdcc, vdd1(0x1)
    0xdd4: vdd4(0xff) = CONST 
    0xdd6: vdd6 = AND vdd4(0xff), vdd3
    0xdd8: JUMP v335(0x33c)

    Begin block 0x33c
    prev=[0xdc6], succ=[]
    =================================
    0x33d: v33d(0x40) = CONST 
    0x33f: v33f = MLOAD v33d(0x40)
    0x342: v342(0xff) = CONST 
    0x344: v344 = AND v342(0xff), vdd6
    0x345: v345(0xff) = CONST 
    0x347: v347 = AND v345(0xff), v344
    0x349: MSTORE v33f, v347
    0x34a: v34a(0x20) = CONST 
    0x34c: v34c = ADD v34a(0x20), v33f
    0x350: v350(0x40) = CONST 
    0x352: v352 = MLOAD v350(0x40)
    0x355: v355 = SUB v34c, v352
    0x357: RETURN v352, v355

}

function set_Name(string)() public {
    Begin block 0x358
    prev=[], succ=[0x360, 0x364]
    =================================
    0x359: v359 = CALLVALUE 
    0x35b: v35b = ISZERO v359
    0x35c: v35c(0x364) = CONST 
    0x35f: JUMPI v35c(0x364), v35b

    Begin block 0x360
    prev=[0x358], succ=[]
    =================================
    0x360: v360(0x0) = CONST 
    0x363: REVERT v360(0x0), v360(0x0)

    Begin block 0x364
    prev=[0x358], succ=[0x3bf]
    =================================
    0x366: v366(0x3bf) = CONST 
    0x369: v369(0x4) = CONST 
    0x36c: v36c = CALLDATASIZE 
    0x36d: v36d = SUB v36c, v369(0x4)
    0x36f: v36f = ADD v369(0x4), v36d
    0x373: v373 = CALLDATALOAD v369(0x4)
    0x375: v375(0x20) = CONST 
    0x377: v377(0x24) = ADD v375(0x20), v369(0x4)
    0x37a: v37a = ADD v369(0x4), v373
    0x37c: v37c = CALLDATALOAD v37a
    0x37e: v37e(0x20) = CONST 
    0x380: v380 = ADD v37e(0x20), v37a
    0x384: v384(0x1f) = CONST 
    0x386: v386 = ADD v384(0x1f), v37c
    0x387: v387(0x20) = CONST 
    0x38b: v38b = DIV v386, v387(0x20)
    0x38c: v38c = MUL v38b, v387(0x20)
    0x38d: v38d(0x20) = CONST 
    0x38f: v38f = ADD v38d(0x20), v38c
    0x390: v390(0x40) = CONST 
    0x392: v392 = MLOAD v390(0x40)
    0x395: v395 = ADD v392, v38f
    0x396: v396(0x40) = CONST 
    0x398: MSTORE v396(0x40), v395
    0x3a0: MSTORE v392, v37c
    0x3a1: v3a1(0x20) = CONST 
    0x3a3: v3a3 = ADD v3a1(0x20), v392
    0x3a9: CALLDATACOPY v3a3, v380, v37c
    0x3ab: v3ab = ADD v3a3, v37c
    0x3bb: v3bb(0xdd9) = CONST 
    0x3be: CALLPRIVATE v3bb(0xdd9), v392, v366(0x3bf)

    Begin block 0x3bf
    prev=[0x364], succ=[]
    =================================
    0x3c0: STOP 

}

function balanceOf(address)() public {
    Begin block 0x3c1
    prev=[], succ=[0x3c9, 0x3cd]
    =================================
    0x3c2: v3c2 = CALLVALUE 
    0x3c4: v3c4 = ISZERO v3c2
    0x3c5: v3c5(0x3cd) = CONST 
    0x3c8: JUMPI v3c5(0x3cd), v3c4

    Begin block 0x3c9
    prev=[0x3c1], succ=[]
    =================================
    0x3c9: v3c9(0x0) = CONST 
    0x3cc: REVERT v3c9(0x0), v3c9(0x0)

    Begin block 0x3cd
    prev=[0x3c1], succ=[0xe4e]
    =================================
    0x3cf: v3cf(0x402) = CONST 
    0x3d2: v3d2(0x4) = CONST 
    0x3d5: v3d5 = CALLDATASIZE 
    0x3d6: v3d6 = SUB v3d5, v3d2(0x4)
    0x3d8: v3d8 = ADD v3d2(0x4), v3d6
    0x3dc: v3dc = CALLDATALOAD v3d2(0x4)
    0x3dd: v3dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f2: v3f2 = AND v3dd(0xffffffffffffffffffffffffffffffffffffffff), v3dc
    0x3f4: v3f4(0x20) = CONST 
    0x3f6: v3f6(0x24) = ADD v3f4(0x20), v3d2(0x4)
    0x3fe: v3fe(0xe4e) = CONST 
    0x401: JUMP v3fe(0xe4e)

    Begin block 0xe4e
    prev=[0x3cd], succ=[0x402]
    =================================
    0xe4f: ve4f(0x1) = CONST 
    0xe51: ve51(0x20) = CONST 
    0xe53: MSTORE ve51(0x20), ve4f(0x1)
    0xe55: ve55(0x0) = CONST 
    0xe57: MSTORE ve55(0x0), v3f2
    0xe58: ve58(0x40) = CONST 
    0xe5a: ve5a(0x0) = CONST 
    0xe5c: ve5c = SHA3 ve5a(0x0), ve58(0x40)
    0xe5d: ve5d(0x0) = CONST 
    0xe63: ve63 = SLOAD ve5c
    0xe65: JUMP v3cf(0x402)

    Begin block 0x402
    prev=[0xe4e], succ=[]
    =================================
    0x403: v403(0x40) = CONST 
    0x405: v405 = MLOAD v403(0x40)
    0x409: MSTORE v405, ve63
    0x40a: v40a(0x20) = CONST 
    0x40c: v40c = ADD v40a(0x20), v405
    0x410: v410(0x40) = CONST 
    0x412: v412 = MLOAD v410(0x40)
    0x415: v415 = SUB v40c, v412
    0x417: RETURN v412, v415

}

function set_sell(bool)() public {
    Begin block 0x418
    prev=[], succ=[0x420, 0x424]
    =================================
    0x419: v419 = CALLVALUE 
    0x41b: v41b = ISZERO v419
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x418], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x418], succ=[0xe66]
    =================================
    0x426: v426(0x445) = CONST 
    0x429: v429(0x4) = CONST 
    0x42c: v42c = CALLDATASIZE 
    0x42d: v42d = SUB v42c, v429(0x4)
    0x42f: v42f = ADD v429(0x4), v42d
    0x433: v433 = CALLDATALOAD v429(0x4)
    0x434: v434 = ISZERO v433
    0x435: v435 = ISZERO v434
    0x437: v437(0x20) = CONST 
    0x439: v439(0x24) = ADD v437(0x20), v429(0x4)
    0x441: v441(0xe66) = CONST 
    0x444: JUMP v441(0xe66)

    Begin block 0xe66
    prev=[0x424], succ=[0xebd, 0xec1]
    =================================
    0xe67: ve67(0x0) = CONST 
    0xe6b: ve6b = SLOAD ve67(0x0)
    0xe6d: ve6d(0x100) = CONST 
    0xe70: ve70(0x1) = EXP ve6d(0x100), ve67(0x0)
    0xe72: ve72 = DIV ve6b, ve70(0x1)
    0xe73: ve73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe88: ve88 = AND ve73(0xffffffffffffffffffffffffffffffffffffffff), ve72
    0xe89: ve89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9e: ve9e = AND ve89(0xffffffffffffffffffffffffffffffffffffffff), ve88
    0xe9f: ve9f = CALLER 
    0xea0: vea0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb5: veb5 = AND vea0(0xffffffffffffffffffffffffffffffffffffffff), ve9f
    0xeb6: veb6 = EQ veb5, ve9e
    0xeb7: veb7 = ISZERO veb6
    0xeb8: veb8 = ISZERO veb7
    0xeb9: veb9(0xec1) = CONST 
    0xebc: JUMPI veb9(0xec1), veb8

    Begin block 0xebd
    prev=[0xe66], succ=[]
    =================================
    0xebd: vebd(0x0) = CONST 
    0xec0: REVERT vebd(0x0), vebd(0x0)

    Begin block 0xec1
    prev=[0xe66], succ=[0x445]
    =================================
    0xec3: vec3(0xa) = CONST 
    0xec5: vec5(0x1) = CONST 
    0xec7: vec7(0x100) = CONST 
    0xeca: veca(0x100) = EXP vec7(0x100), vec5(0x1)
    0xecc: vecc = SLOAD vec3(0xa)
    0xece: vece(0xff) = CONST 
    0xed0: ved0(0xff00) = MUL vece(0xff), veca(0x100)
    0xed1: ved1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT ved0(0xff00)
    0xed2: ved2 = AND ved1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vecc
    0xed5: ved5 = ISZERO v435
    0xed6: ved6 = ISZERO ved5
    0xed7: ved7 = MUL ved6, veca(0x100)
    0xed8: ved8 = OR ved7, ved2
    0xeda: SSTORE vec3(0xa), ved8
    0xedd: JUMP v426(0x445)

    Begin block 0x445
    prev=[0xec1], succ=[]
    =================================
    0x446: STOP 

}

function withdrawal_Lem(uint256)() public {
    Begin block 0x447
    prev=[], succ=[0x44f, 0x453]
    =================================
    0x448: v448 = CALLVALUE 
    0x44a: v44a = ISZERO v448
    0x44b: v44b(0x453) = CONST 
    0x44e: JUMPI v44b(0x453), v44a

    Begin block 0x44f
    prev=[0x447], succ=[]
    =================================
    0x44f: v44f(0x0) = CONST 
    0x452: REVERT v44f(0x0), v44f(0x0)

    Begin block 0x453
    prev=[0x447], succ=[0xede]
    =================================
    0x455: v455(0x472) = CONST 
    0x458: v458(0x4) = CONST 
    0x45b: v45b = CALLDATASIZE 
    0x45c: v45c = SUB v45b, v458(0x4)
    0x45e: v45e = ADD v458(0x4), v45c
    0x462: v462 = CALLDATALOAD v458(0x4)
    0x464: v464(0x20) = CONST 
    0x466: v466(0x24) = ADD v464(0x20), v458(0x4)
    0x46e: v46e(0xede) = CONST 
    0x471: JUMP v46e(0xede)

    Begin block 0xede
    prev=[0x453], succ=[0xf35, 0xf39]
    =================================
    0xedf: vedf(0x0) = CONST 
    0xee3: vee3 = SLOAD vedf(0x0)
    0xee5: vee5(0x100) = CONST 
    0xee8: vee8(0x1) = EXP vee5(0x100), vedf(0x0)
    0xeea: veea = DIV vee3, vee8(0x1)
    0xeeb: veeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf00: vf00 = AND veeb(0xffffffffffffffffffffffffffffffffffffffff), veea
    0xf01: vf01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf16: vf16 = AND vf01(0xffffffffffffffffffffffffffffffffffffffff), vf00
    0xf17: vf17 = CALLER 
    0xf18: vf18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2d: vf2d = AND vf18(0xffffffffffffffffffffffffffffffffffffffff), vf17
    0xf2e: vf2e = EQ vf2d, vf16
    0xf2f: vf2f = ISZERO vf2e
    0xf30: vf30 = ISZERO vf2f
    0xf31: vf31(0xf39) = CONST 
    0xf34: JUMPI vf31(0xf39), vf30

    Begin block 0xf35
    prev=[0xede], succ=[]
    =================================
    0xf35: vf35(0x0) = CONST 
    0xf38: REVERT vf35(0x0), vf35(0x0)

    Begin block 0xf39
    prev=[0xede], succ=[0xf83, 0xf87]
    =================================
    0xf3b: vf3b(0x1) = CONST 
    0xf3d: vf3d(0x0) = CONST 
    0xf3f: vf3f = ADDRESS 
    0xf40: vf40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf55: vf55 = AND vf40(0xffffffffffffffffffffffffffffffffffffffff), vf3f
    0xf56: vf56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6b: vf6b = AND vf56(0xffffffffffffffffffffffffffffffffffffffff), vf55
    0xf6d: MSTORE vf3d(0x0), vf6b
    0xf6e: vf6e(0x20) = CONST 
    0xf70: vf70(0x20) = ADD vf6e(0x20), vf3d(0x0)
    0xf73: MSTORE vf70(0x20), vf3b(0x1)
    0xf74: vf74(0x20) = CONST 
    0xf76: vf76(0x40) = ADD vf74(0x20), vf70(0x20)
    0xf77: vf77(0x0) = CONST 
    0xf79: vf79 = SHA3 vf77(0x0), vf76(0x40)
    0xf7a: vf7a = SLOAD vf79
    0xf7b: vf7b = LT vf7a, v462
    0xf7c: vf7c = ISZERO vf7b
    0xf7d: vf7d = ISZERO vf7c
    0xf7e: vf7e = ISZERO vf7d
    0xf7f: vf7f(0xf87) = CONST 
    0xf82: JUMPI vf7f(0xf87), vf7e

    Begin block 0xf83
    prev=[0xf39], succ=[]
    =================================
    0xf83: vf83(0x0) = CONST 
    0xf86: REVERT vf83(0x0), vf83(0x0)

    Begin block 0xf87
    prev=[0xf39], succ=[0x472]
    =================================
    0xf89: vf89(0x1) = CONST 
    0xf8b: vf8b(0x0) = CONST 
    0xf8d: vf8d = ADDRESS 
    0xf8e: vf8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa3: vfa3 = AND vf8e(0xffffffffffffffffffffffffffffffffffffffff), vf8d
    0xfa4: vfa4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb9: vfb9 = AND vfa4(0xffffffffffffffffffffffffffffffffffffffff), vfa3
    0xfbb: MSTORE vf8b(0x0), vfb9
    0xfbc: vfbc(0x20) = CONST 
    0xfbe: vfbe(0x20) = ADD vfbc(0x20), vf8b(0x0)
    0xfc1: MSTORE vfbe(0x20), vf89(0x1)
    0xfc2: vfc2(0x20) = CONST 
    0xfc4: vfc4(0x40) = ADD vfc2(0x20), vfbe(0x20)
    0xfc5: vfc5(0x0) = CONST 
    0xfc7: vfc7 = SHA3 vfc5(0x0), vfc4(0x40)
    0xfc8: vfc8(0x0) = CONST 
    0xfcc: vfcc = SLOAD vfc7
    0xfcd: vfcd = SUB vfcc, v462
    0xfd3: SSTORE vfc7, vfcd
    0xfd6: vfd6(0x1) = CONST 
    0xfd8: vfd8(0x0) = CONST 
    0xfda: vfda = CALLER 
    0xfdb: vfdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff0: vff0 = AND vfdb(0xffffffffffffffffffffffffffffffffffffffff), vfda
    0xff1: vff1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1006: v1006 = AND vff1(0xffffffffffffffffffffffffffffffffffffffff), vff0
    0x1008: MSTORE vfd8(0x0), v1006
    0x1009: v1009(0x20) = CONST 
    0x100b: v100b(0x20) = ADD v1009(0x20), vfd8(0x0)
    0x100e: MSTORE v100b(0x20), vfd6(0x1)
    0x100f: v100f(0x20) = CONST 
    0x1011: v1011(0x40) = ADD v100f(0x20), v100b(0x20)
    0x1012: v1012(0x0) = CONST 
    0x1014: v1014 = SHA3 v1012(0x0), v1011(0x40)
    0x1015: v1015(0x0) = CONST 
    0x1019: v1019 = SLOAD v1014
    0x101a: v101a = ADD v1019, v462
    0x1020: SSTORE v1014, v101a
    0x1023: JUMP v455(0x472)

    Begin block 0x472
    prev=[0xf87], succ=[]
    =================================
    0x473: STOP 

}

function owner()() public {
    Begin block 0x474
    prev=[], succ=[0x47c, 0x480]
    =================================
    0x475: v475 = CALLVALUE 
    0x477: v477 = ISZERO v475
    0x478: v478(0x480) = CONST 
    0x47b: JUMPI v478(0x480), v477

    Begin block 0x47c
    prev=[0x474], succ=[]
    =================================
    0x47c: v47c(0x0) = CONST 
    0x47f: REVERT v47c(0x0), v47c(0x0)

    Begin block 0x480
    prev=[0x474], succ=[0x1024]
    =================================
    0x482: v482(0x489) = CONST 
    0x485: v485(0x1024) = CONST 
    0x488: JUMP v485(0x1024)

    Begin block 0x1024
    prev=[0x480], succ=[0x489]
    =================================
    0x1025: v1025(0x0) = CONST 
    0x1029: v1029 = SLOAD v1025(0x0)
    0x102b: v102b(0x100) = CONST 
    0x102e: v102e(0x1) = EXP v102b(0x100), v1025(0x0)
    0x1030: v1030 = DIV v1029, v102e(0x1)
    0x1031: v1031(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1046: v1046 = AND v1031(0xffffffffffffffffffffffffffffffffffffffff), v1030
    0x1048: JUMP v482(0x489)

    Begin block 0x489
    prev=[0x1024], succ=[]
    =================================
    0x48a: v48a(0x40) = CONST 
    0x48c: v48c = MLOAD v48a(0x40)
    0x48f: v48f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a4: v4a4 = AND v48f(0xffffffffffffffffffffffffffffffffffffffff), v1046
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ba: v4ba = AND v4a5(0xffffffffffffffffffffffffffffffffffffffff), v4a4
    0x4bc: MSTORE v48c, v4ba
    0x4bd: v4bd(0x20) = CONST 
    0x4bf: v4bf = ADD v4bd(0x20), v48c
    0x4c3: v4c3(0x40) = CONST 
    0x4c5: v4c5 = MLOAD v4c3(0x40)
    0x4c8: v4c8 = SUB v4bf, v4c5
    0x4ca: RETURN v4c5, v4c8

}

function symbol()() public {
    Begin block 0x4cb
    prev=[], succ=[0x4d3, 0x4d7]
    =================================
    0x4cc: v4cc = CALLVALUE 
    0x4ce: v4ce = ISZERO v4cc
    0x4cf: v4cf(0x4d7) = CONST 
    0x4d2: JUMPI v4cf(0x4d7), v4ce

    Begin block 0x4d3
    prev=[0x4cb], succ=[]
    =================================
    0x4d3: v4d3(0x0) = CONST 
    0x4d6: REVERT v4d3(0x0), v4d3(0x0)

    Begin block 0x4d7
    prev=[0x4cb], succ=[0x4e0]
    =================================
    0x4d9: v4d9(0x4e0) = CONST 
    0x4dc: v4dc(0x1049) = CONST 
    0x4df: v4df_0, v4df_1 = CALLPRIVATE v4dc(0x1049), v4d9(0x4e0)

    Begin block 0x4e0
    prev=[0x4d7], succ=[0x505]
    =================================
    0x4e1: v4e1(0x40) = CONST 
    0x4e3: v4e3 = MLOAD v4e1(0x40)
    0x4e6: v4e6(0x20) = CONST 
    0x4e8: v4e8 = ADD v4e6(0x20), v4e3
    0x4eb: v4eb = SUB v4e8, v4e3
    0x4ed: MSTORE v4e3, v4eb
    0x4f1: v4f1 = MLOAD v4df_0
    0x4f3: MSTORE v4e8, v4f1
    0x4f4: v4f4(0x20) = CONST 
    0x4f6: v4f6 = ADD v4f4(0x20), v4e8
    0x4fa: v4fa = MLOAD v4df_0
    0x4fc: v4fc(0x20) = CONST 
    0x4fe: v4fe = ADD v4fc(0x20), v4df_0
    0x503: v503(0x0) = CONST 
    0x49c0: v49c0(0x505) = CONST 
    0x49e0: JUMP v49c0(0x505)

    Begin block 0x505
    prev=[0x4e0, 0x50e], succ=[0x50e, 0x520]
    =================================
    0x505_0x0: v505_0 = PHI v503(0x0), v519
    0x508: v508 = LT v505_0, v4fa
    0x509: v509 = ISZERO v508
    0x50a: v50a(0x520) = CONST 
    0x50d: JUMPI v50a(0x520), v509

    Begin block 0x50e
    prev=[0x505], succ=[0x505]
    =================================
    0x50e_0x0: v50e_0 = PHI v503(0x0), v519
    0x510: v510 = ADD v4fe, v50e_0
    0x511: v511 = MLOAD v510
    0x514: v514 = ADD v4f6, v50e_0
    0x515: MSTORE v514, v511
    0x516: v516(0x20) = CONST 
    0x519: v519 = ADD v50e_0, v516(0x20)
    0x51c: v51c(0x505) = CONST 
    0x51f: JUMP v51c(0x505)

    Begin block 0x520
    prev=[0x505], succ=[0x534, 0x54d]
    =================================
    0x529: v529 = ADD v4fa, v4f6
    0x52b: v52b(0x1f) = CONST 
    0x52d: v52d = AND v52b(0x1f), v4fa
    0x52f: v52f = ISZERO v52d
    0x530: v530(0x54d) = CONST 
    0x533: JUMPI v530(0x54d), v52f

    Begin block 0x534
    prev=[0x520], succ=[0x54d]
    =================================
    0x536: v536 = SUB v529, v52d
    0x538: v538 = MLOAD v536
    0x539: v539(0x1) = CONST 
    0x53c: v53c(0x20) = CONST 
    0x53e: v53e = SUB v53c(0x20), v52d
    0x53f: v53f(0x100) = CONST 
    0x542: v542 = EXP v53f(0x100), v53e
    0x543: v543 = SUB v542, v539(0x1)
    0x544: v544 = NOT v543
    0x545: v545 = AND v544, v538
    0x547: MSTORE v536, v545
    0x548: v548(0x20) = CONST 
    0x54a: v54a = ADD v548(0x20), v536
    0x53c0: v53c0(0x54d) = CONST 
    0x53e0: JUMP v53c0(0x54d)

    Begin block 0x54d
    prev=[0x520, 0x534], succ=[]
    =================================
    0x54d_0x1: v54d_1 = PHI v529, v54a
    0x553: v553(0x40) = CONST 
    0x555: v555 = MLOAD v553(0x40)
    0x558: v558 = SUB v54d_1, v555
    0x55a: RETURN v555, v558

}

function TokenERC20(uint256,string,string)() public {
    Begin block 0x55b
    prev=[], succ=[0x563, 0x567]
    =================================
    0x55c: v55c = CALLVALUE 
    0x55e: v55e = ISZERO v55c
    0x55f: v55f(0x567) = CONST 
    0x562: JUMPI v55f(0x567), v55e

    Begin block 0x563
    prev=[0x55b], succ=[]
    =================================
    0x563: v563(0x0) = CONST 
    0x566: REVERT v563(0x0), v563(0x0)

    Begin block 0x567
    prev=[0x55b], succ=[0x612]
    =================================
    0x569: v569(0x612) = CONST 
    0x56c: v56c(0x4) = CONST 
    0x56f: v56f = CALLDATASIZE 
    0x570: v570 = SUB v56f, v56c(0x4)
    0x572: v572 = ADD v56c(0x4), v570
    0x576: v576 = CALLDATALOAD v56c(0x4)
    0x578: v578(0x20) = CONST 
    0x57a: v57a(0x24) = ADD v578(0x20), v56c(0x4)
    0x580: v580 = CALLDATALOAD v57a(0x24)
    0x582: v582(0x20) = CONST 
    0x584: v584(0x44) = ADD v582(0x20), v57a(0x24)
    0x587: v587 = ADD v56c(0x4), v580
    0x589: v589 = CALLDATALOAD v587
    0x58b: v58b(0x20) = CONST 
    0x58d: v58d = ADD v58b(0x20), v587
    0x591: v591(0x1f) = CONST 
    0x593: v593 = ADD v591(0x1f), v589
    0x594: v594(0x20) = CONST 
    0x598: v598 = DIV v593, v594(0x20)
    0x599: v599 = MUL v598, v594(0x20)
    0x59a: v59a(0x20) = CONST 
    0x59c: v59c = ADD v59a(0x20), v599
    0x59d: v59d(0x40) = CONST 
    0x59f: v59f = MLOAD v59d(0x40)
    0x5a2: v5a2 = ADD v59f, v59c
    0x5a3: v5a3(0x40) = CONST 
    0x5a5: MSTORE v5a3(0x40), v5a2
    0x5ad: MSTORE v59f, v589
    0x5ae: v5ae(0x20) = CONST 
    0x5b0: v5b0 = ADD v5ae(0x20), v59f
    0x5b6: CALLDATACOPY v5b0, v58d, v589
    0x5b8: v5b8 = ADD v5b0, v589
    0x5c6: v5c6 = CALLDATALOAD v584(0x44)
    0x5c8: v5c8(0x20) = CONST 
    0x5ca: v5ca(0x64) = ADD v5c8(0x20), v584(0x44)
    0x5cd: v5cd = ADD v56c(0x4), v5c6
    0x5cf: v5cf = CALLDATALOAD v5cd
    0x5d1: v5d1(0x20) = CONST 
    0x5d3: v5d3 = ADD v5d1(0x20), v5cd
    0x5d7: v5d7(0x1f) = CONST 
    0x5d9: v5d9 = ADD v5d7(0x1f), v5cf
    0x5da: v5da(0x20) = CONST 
    0x5de: v5de = DIV v5d9, v5da(0x20)
    0x5df: v5df = MUL v5de, v5da(0x20)
    0x5e0: v5e0(0x20) = CONST 
    0x5e2: v5e2 = ADD v5e0(0x20), v5df
    0x5e3: v5e3(0x40) = CONST 
    0x5e5: v5e5 = MLOAD v5e3(0x40)
    0x5e8: v5e8 = ADD v5e5, v5e2
    0x5e9: v5e9(0x40) = CONST 
    0x5eb: MSTORE v5e9(0x40), v5e8
    0x5f3: MSTORE v5e5, v5cf
    0x5f4: v5f4(0x20) = CONST 
    0x5f6: v5f6 = ADD v5f4(0x20), v5e5
    0x5fc: CALLDATACOPY v5f6, v5d3, v5cf
    0x5fe: v5fe = ADD v5f6, v5cf
    0x60e: v60e(0x10e7) = CONST 
    0x611: CALLPRIVATE v60e(0x10e7), v5e5, v59f, v576, v569(0x612)

    Begin block 0x612
    prev=[0x567], succ=[]
    =================================
    0x613: STOP 

}

function buy()() public {
    Begin block 0x614
    prev=[], succ=[0x61c]
    =================================
    0x615: v615(0x61c) = CONST 
    0x618: v618(0x8f8) = CONST 
    0x61b: v61b_0 = CALLPRIVATE v618(0x8f8), v615(0x61c)

    Begin block 0x61c
    prev=[0x614], succ=[]
    =================================
    0x61d: v61d(0x40) = CONST 
    0x61f: v61f = MLOAD v61d(0x40)
    0x623: MSTORE v61f, v61b_0
    0x624: v624(0x20) = CONST 
    0x626: v626 = ADD v624(0x20), v61f
    0x62a: v62a(0x40) = CONST 
    0x62c: v62c = MLOAD v62a(0x40)
    0x62f: v62f = SUB v626, v62c
    0x631: RETURN v62c, v62f

}

function transfer(address,uint256)() public {
    Begin block 0x632
    prev=[], succ=[0x63a, 0x63e]
    =================================
    0x633: v633 = CALLVALUE 
    0x635: v635 = ISZERO v633
    0x636: v636(0x63e) = CONST 
    0x639: JUMPI v636(0x63e), v635

    Begin block 0x63a
    prev=[0x632], succ=[]
    =================================
    0x63a: v63a(0x0) = CONST 
    0x63d: REVERT v63a(0x0), v63a(0x0)

    Begin block 0x63e
    prev=[0x632], succ=[0x67d]
    =================================
    0x640: v640(0x67d) = CONST 
    0x643: v643(0x4) = CONST 
    0x646: v646 = CALLDATASIZE 
    0x647: v647 = SUB v646, v643(0x4)
    0x649: v649 = ADD v643(0x4), v647
    0x64d: v64d = CALLDATALOAD v643(0x4)
    0x64e: v64e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x663: v663 = AND v64e(0xffffffffffffffffffffffffffffffffffffffff), v64d
    0x665: v665(0x20) = CONST 
    0x667: v667(0x24) = ADD v665(0x20), v643(0x4)
    0x66d: v66d = CALLDATALOAD v667(0x24)
    0x66f: v66f(0x20) = CONST 
    0x671: v671(0x44) = ADD v66f(0x20), v667(0x24)
    0x679: v679(0x11d6) = CONST 
    0x67c: CALLPRIVATE v679(0x11d6), v66d, v663, v640(0x67d)

    Begin block 0x67d
    prev=[0x63e], succ=[]
    =================================
    0x67e: STOP 

}

function frozenAccount(address)() public {
    Begin block 0x67f
    prev=[], succ=[0x687, 0x68b]
    =================================
    0x680: v680 = CALLVALUE 
    0x682: v682 = ISZERO v680
    0x683: v683(0x68b) = CONST 
    0x686: JUMPI v683(0x68b), v682

    Begin block 0x687
    prev=[0x67f], succ=[]
    =================================
    0x687: v687(0x0) = CONST 
    0x68a: REVERT v687(0x0), v687(0x0)

    Begin block 0x68b
    prev=[0x67f], succ=[0x11e5]
    =================================
    0x68d: v68d(0x6c0) = CONST 
    0x690: v690(0x4) = CONST 
    0x693: v693 = CALLDATASIZE 
    0x694: v694 = SUB v693, v690(0x4)
    0x696: v696 = ADD v690(0x4), v694
    0x69a: v69a = CALLDATALOAD v690(0x4)
    0x69b: v69b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b0: v6b0 = AND v69b(0xffffffffffffffffffffffffffffffffffffffff), v69a
    0x6b2: v6b2(0x20) = CONST 
    0x6b4: v6b4(0x24) = ADD v6b2(0x20), v690(0x4)
    0x6bc: v6bc(0x11e5) = CONST 
    0x6bf: JUMP v6bc(0x11e5)

    Begin block 0x11e5
    prev=[0x68b], succ=[0x6c0]
    =================================
    0x11e6: v11e6(0x3) = CONST 
    0x11e8: v11e8(0x20) = CONST 
    0x11ea: MSTORE v11e8(0x20), v11e6(0x3)
    0x11ec: v11ec(0x0) = CONST 
    0x11ee: MSTORE v11ec(0x0), v6b0
    0x11ef: v11ef(0x40) = CONST 
    0x11f1: v11f1(0x0) = CONST 
    0x11f3: v11f3 = SHA3 v11f1(0x0), v11ef(0x40)
    0x11f4: v11f4(0x0) = CONST 
    0x11f8: v11f8 = SLOAD v11f3
    0x11fa: v11fa(0x100) = CONST 
    0x11fd: v11fd(0x1) = EXP v11fa(0x100), v11f4(0x0)
    0x11ff: v11ff = DIV v11f8, v11fd(0x1)
    0x1200: v1200(0xff) = CONST 
    0x1202: v1202 = AND v1200(0xff), v11ff
    0x1204: JUMP v68d(0x6c0)

    Begin block 0x6c0
    prev=[0x11e5], succ=[]
    =================================
    0x6c1: v6c1(0x40) = CONST 
    0x6c3: v6c3 = MLOAD v6c1(0x40)
    0x6c6: v6c6 = ISZERO v1202
    0x6c7: v6c7 = ISZERO v6c6
    0x6c8: v6c8 = ISZERO v6c7
    0x6c9: v6c9 = ISZERO v6c8
    0x6cb: MSTORE v6c3, v6c9
    0x6cc: v6cc(0x20) = CONST 
    0x6ce: v6ce = ADD v6cc(0x20), v6c3
    0x6d2: v6d2(0x40) = CONST 
    0x6d4: v6d4 = MLOAD v6d2(0x40)
    0x6d7: v6d7 = SUB v6ce, v6d4
    0x6d9: RETURN v6d4, v6d7

}

function start()() public {
    Begin block 0x6da
    prev=[], succ=[0x6e2, 0x6e6]
    =================================
    0x6db: v6db = CALLVALUE 
    0x6dd: v6dd = ISZERO v6db
    0x6de: v6de(0x6e6) = CONST 
    0x6e1: JUMPI v6de(0x6e6), v6dd

    Begin block 0x6e2
    prev=[0x6da], succ=[]
    =================================
    0x6e2: v6e2(0x0) = CONST 
    0x6e5: REVERT v6e2(0x0), v6e2(0x0)

    Begin block 0x6e6
    prev=[0x6da], succ=[0x1205]
    =================================
    0x6e8: v6e8(0x6ef) = CONST 
    0x6eb: v6eb(0x1205) = CONST 
    0x6ee: JUMP v6eb(0x1205)

    Begin block 0x1205
    prev=[0x6e6], succ=[0x125c, 0x1260]
    =================================
    0x1206: v1206(0x0) = CONST 
    0x120a: v120a = SLOAD v1206(0x0)
    0x120c: v120c(0x100) = CONST 
    0x120f: v120f(0x1) = EXP v120c(0x100), v1206(0x0)
    0x1211: v1211 = DIV v120a, v120f(0x1)
    0x1212: v1212(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1227: v1227 = AND v1212(0xffffffffffffffffffffffffffffffffffffffff), v1211
    0x1228: v1228(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123d: v123d = AND v1228(0xffffffffffffffffffffffffffffffffffffffff), v1227
    0x123e: v123e = CALLER 
    0x123f: v123f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1254: v1254 = AND v123f(0xffffffffffffffffffffffffffffffffffffffff), v123e
    0x1255: v1255 = EQ v1254, v123d
    0x1256: v1256 = ISZERO v1255
    0x1257: v1257 = ISZERO v1256
    0x1258: v1258(0x1260) = CONST 
    0x125b: JUMPI v1258(0x1260), v1257

    Begin block 0x125c
    prev=[0x1205], succ=[]
    =================================
    0x125c: v125c(0x0) = CONST 
    0x125f: REVERT v125c(0x0), v125c(0x0)

    Begin block 0x1260
    prev=[0x1205], succ=[0x6ef]
    =================================
    0x1261: v1261(0x0) = CONST 
    0x1263: v1263(0xa) = CONST 
    0x1265: v1265(0x0) = CONST 
    0x1267: v1267(0x100) = CONST 
    0x126a: v126a(0x1) = EXP v1267(0x100), v1265(0x0)
    0x126c: v126c = SLOAD v1263(0xa)
    0x126e: v126e(0xff) = CONST 
    0x1270: v1270(0xff) = MUL v126e(0xff), v126a(0x1)
    0x1271: v1271(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1270(0xff)
    0x1272: v1272 = AND v1271(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v126c
    0x1275: v1275(0x1) = ISZERO v1261(0x0)
    0x1276: v1276(0x0) = ISZERO v1275(0x1)
    0x1277: v1277(0x0) = MUL v1276(0x0), v126a(0x1)
    0x1278: v1278 = OR v1277(0x0), v1272
    0x127a: SSTORE v1263(0xa), v1278
    0x127c: JUMP v6e8(0x6ef)

    Begin block 0x6ef
    prev=[0x1260], succ=[]
    =================================
    0x6f0: STOP 

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x6f1
    prev=[], succ=[0x6f9, 0x6fd]
    =================================
    0x6f2: v6f2 = CALLVALUE 
    0x6f4: v6f4 = ISZERO v6f2
    0x6f5: v6f5(0x6fd) = CONST 
    0x6f8: JUMPI v6f5(0x6fd), v6f4

    Begin block 0x6f9
    prev=[0x6f1], succ=[]
    =================================
    0x6f9: v6f9(0x0) = CONST 
    0x6fc: REVERT v6f9(0x0), v6f9(0x0)

    Begin block 0x6fd
    prev=[0x6f1], succ=[0x782]
    =================================
    0x6ff: v6ff(0x782) = CONST 
    0x702: v702(0x4) = CONST 
    0x705: v705 = CALLDATASIZE 
    0x706: v706 = SUB v705, v702(0x4)
    0x708: v708 = ADD v702(0x4), v706
    0x70c: v70c = CALLDATALOAD v702(0x4)
    0x70d: v70d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x722: v722 = AND v70d(0xffffffffffffffffffffffffffffffffffffffff), v70c
    0x724: v724(0x20) = CONST 
    0x726: v726(0x24) = ADD v724(0x20), v702(0x4)
    0x72c: v72c = CALLDATALOAD v726(0x24)
    0x72e: v72e(0x20) = CONST 
    0x730: v730(0x44) = ADD v72e(0x20), v726(0x24)
    0x736: v736 = CALLDATALOAD v730(0x44)
    0x738: v738(0x20) = CONST 
    0x73a: v73a(0x64) = ADD v738(0x20), v730(0x44)
    0x73d: v73d = ADD v702(0x4), v736
    0x73f: v73f = CALLDATALOAD v73d
    0x741: v741(0x20) = CONST 
    0x743: v743 = ADD v741(0x20), v73d
    0x747: v747(0x1f) = CONST 
    0x749: v749 = ADD v747(0x1f), v73f
    0x74a: v74a(0x20) = CONST 
    0x74e: v74e = DIV v749, v74a(0x20)
    0x74f: v74f = MUL v74e, v74a(0x20)
    0x750: v750(0x20) = CONST 
    0x752: v752 = ADD v750(0x20), v74f
    0x753: v753(0x40) = CONST 
    0x755: v755 = MLOAD v753(0x40)
    0x758: v758 = ADD v755, v752
    0x759: v759(0x40) = CONST 
    0x75b: MSTORE v759(0x40), v758
    0x763: MSTORE v755, v73f
    0x764: v764(0x20) = CONST 
    0x766: v766 = ADD v764(0x20), v755
    0x76c: CALLDATACOPY v766, v743, v73f
    0x76e: v76e = ADD v766, v73f
    0x77e: v77e(0x127d) = CONST 
    0x781: v781_0 = CALLPRIVATE v77e(0x127d), v755, v72c, v722, v6ff(0x782)

    Begin block 0x782
    prev=[0x6fd], succ=[]
    =================================
    0x783: v783(0x40) = CONST 
    0x785: v785 = MLOAD v783(0x40)
    0x788: v788 = ISZERO v781_0
    0x789: v789 = ISZERO v788
    0x78a: v78a = ISZERO v789
    0x78b: v78b = ISZERO v78a
    0x78d: MSTORE v785, v78b
    0x78e: v78e(0x20) = CONST 
    0x790: v790 = ADD v78e(0x20), v785
    0x794: v794(0x40) = CONST 
    0x796: v796 = MLOAD v794(0x40)
    0x799: v799 = SUB v790, v796
    0x79b: RETURN v796, v799

}

function withdrawal_Eth(uint256)() public {
    Begin block 0x79c
    prev=[], succ=[0x7a4, 0x7a8]
    =================================
    0x79d: v79d = CALLVALUE 
    0x79f: v79f = ISZERO v79d
    0x7a0: v7a0(0x7a8) = CONST 
    0x7a3: JUMPI v7a0(0x7a8), v79f

    Begin block 0x7a4
    prev=[0x79c], succ=[]
    =================================
    0x7a4: v7a4(0x0) = CONST 
    0x7a7: REVERT v7a4(0x0), v7a4(0x0)

    Begin block 0x7a8
    prev=[0x79c], succ=[0x7c7]
    =================================
    0x7aa: v7aa(0x7c7) = CONST 
    0x7ad: v7ad(0x4) = CONST 
    0x7b0: v7b0 = CALLDATASIZE 
    0x7b1: v7b1 = SUB v7b0, v7ad(0x4)
    0x7b3: v7b3 = ADD v7ad(0x4), v7b1
    0x7b7: v7b7 = CALLDATALOAD v7ad(0x4)
    0x7b9: v7b9(0x20) = CONST 
    0x7bb: v7bb(0x24) = ADD v7b9(0x20), v7ad(0x4)
    0x7c3: v7c3(0x1400) = CONST 
    0x7c6: CALLPRIVATE v7c3(0x1400), v7b7, v7aa(0x7c7)

    Begin block 0x7c7
    prev=[0x7a8], succ=[]
    =================================
    0x7c8: STOP 

}

function allowance(address,address)() public {
    Begin block 0x7c9
    prev=[], succ=[0x7d1, 0x7d5]
    =================================
    0x7ca: v7ca = CALLVALUE 
    0x7cc: v7cc = ISZERO v7ca
    0x7cd: v7cd(0x7d5) = CONST 
    0x7d0: JUMPI v7cd(0x7d5), v7cc

    Begin block 0x7d1
    prev=[0x7c9], succ=[]
    =================================
    0x7d1: v7d1(0x0) = CONST 
    0x7d4: REVERT v7d1(0x0), v7d1(0x0)

    Begin block 0x7d5
    prev=[0x7c9], succ=[0x14a5]
    =================================
    0x7d7: v7d7(0x82a) = CONST 
    0x7da: v7da(0x4) = CONST 
    0x7dd: v7dd = CALLDATASIZE 
    0x7de: v7de = SUB v7dd, v7da(0x4)
    0x7e0: v7e0 = ADD v7da(0x4), v7de
    0x7e4: v7e4 = CALLDATALOAD v7da(0x4)
    0x7e5: v7e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fa: v7fa = AND v7e5(0xffffffffffffffffffffffffffffffffffffffff), v7e4
    0x7fc: v7fc(0x20) = CONST 
    0x7fe: v7fe(0x24) = ADD v7fc(0x20), v7da(0x4)
    0x804: v804 = CALLDATALOAD v7fe(0x24)
    0x805: v805(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81a: v81a = AND v805(0xffffffffffffffffffffffffffffffffffffffff), v804
    0x81c: v81c(0x20) = CONST 
    0x81e: v81e(0x44) = ADD v81c(0x20), v7fe(0x24)
    0x826: v826(0x14a5) = CONST 
    0x829: JUMP v826(0x14a5)

    Begin block 0x14a5
    prev=[0x7d5], succ=[0x82a]
    =================================
    0x14a6: v14a6(0x2) = CONST 
    0x14a8: v14a8(0x20) = CONST 
    0x14aa: MSTORE v14a8(0x20), v14a6(0x2)
    0x14ac: v14ac(0x0) = CONST 
    0x14ae: MSTORE v14ac(0x0), v7fa
    0x14af: v14af(0x40) = CONST 
    0x14b1: v14b1(0x0) = CONST 
    0x14b3: v14b3 = SHA3 v14b1(0x0), v14af(0x40)
    0x14b4: v14b4(0x20) = CONST 
    0x14b6: MSTORE v14b4(0x20), v14b3
    0x14b8: v14b8(0x0) = CONST 
    0x14ba: MSTORE v14b8(0x0), v81a
    0x14bb: v14bb(0x40) = CONST 
    0x14bd: v14bd(0x0) = CONST 
    0x14bf: v14bf = SHA3 v14bd(0x0), v14bb(0x40)
    0x14c0: v14c0(0x0) = CONST 
    0x14c7: v14c7 = SLOAD v14bf
    0x14c9: JUMP v7d7(0x82a)

    Begin block 0x82a
    prev=[0x14a5], succ=[]
    =================================
    0x82b: v82b(0x40) = CONST 
    0x82d: v82d = MLOAD v82b(0x40)
    0x831: MSTORE v82d, v14c7
    0x832: v832(0x20) = CONST 
    0x834: v834 = ADD v832(0x20), v82d
    0x838: v838(0x40) = CONST 
    0x83a: v83a = MLOAD v838(0x40)
    0x83d: v83d = SUB v834, v83a
    0x83f: RETURN v83a, v83d

}

function freezeAccount(address,bool)() public {
    Begin block 0x840
    prev=[], succ=[0x848, 0x84c]
    =================================
    0x841: v841 = CALLVALUE 
    0x843: v843 = ISZERO v841
    0x844: v844(0x84c) = CONST 
    0x847: JUMPI v844(0x84c), v843

    Begin block 0x848
    prev=[0x840], succ=[]
    =================================
    0x848: v848(0x0) = CONST 
    0x84b: REVERT v848(0x0), v848(0x0)

    Begin block 0x84c
    prev=[0x840], succ=[0x14ca]
    =================================
    0x84e: v84e(0x88d) = CONST 
    0x851: v851(0x4) = CONST 
    0x854: v854 = CALLDATASIZE 
    0x855: v855 = SUB v854, v851(0x4)
    0x857: v857 = ADD v851(0x4), v855
    0x85b: v85b = CALLDATALOAD v851(0x4)
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v85b
    0x873: v873(0x20) = CONST 
    0x875: v875(0x24) = ADD v873(0x20), v851(0x4)
    0x87b: v87b = CALLDATALOAD v875(0x24)
    0x87c: v87c = ISZERO v87b
    0x87d: v87d = ISZERO v87c
    0x87f: v87f(0x20) = CONST 
    0x881: v881(0x44) = ADD v87f(0x20), v875(0x24)
    0x889: v889(0x14ca) = CONST 
    0x88c: JUMP v889(0x14ca)

    Begin block 0x14ca
    prev=[0x84c], succ=[0x1521, 0x1525]
    =================================
    0x14cb: v14cb(0x0) = CONST 
    0x14cf: v14cf = SLOAD v14cb(0x0)
    0x14d1: v14d1(0x100) = CONST 
    0x14d4: v14d4(0x1) = EXP v14d1(0x100), v14cb(0x0)
    0x14d6: v14d6 = DIV v14cf, v14d4(0x1)
    0x14d7: v14d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ec: v14ec = AND v14d7(0xffffffffffffffffffffffffffffffffffffffff), v14d6
    0x14ed: v14ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1502: v1502 = AND v14ed(0xffffffffffffffffffffffffffffffffffffffff), v14ec
    0x1503: v1503 = CALLER 
    0x1504: v1504(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1519: v1519 = AND v1504(0xffffffffffffffffffffffffffffffffffffffff), v1503
    0x151a: v151a = EQ v1519, v1502
    0x151b: v151b = ISZERO v151a
    0x151c: v151c = ISZERO v151b
    0x151d: v151d(0x1525) = CONST 
    0x1520: JUMPI v151d(0x1525), v151c

    Begin block 0x1521
    prev=[0x14ca], succ=[]
    =================================
    0x1521: v1521(0x0) = CONST 
    0x1524: REVERT v1521(0x0), v1521(0x0)

    Begin block 0x1525
    prev=[0x14ca], succ=[0x88d]
    =================================
    0x1527: v1527(0x3) = CONST 
    0x1529: v1529(0x0) = CONST 
    0x152c: v152c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1541: v1541 = AND v152c(0xffffffffffffffffffffffffffffffffffffffff), v871
    0x1542: v1542(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1557: v1557 = AND v1542(0xffffffffffffffffffffffffffffffffffffffff), v1541
    0x1559: MSTORE v1529(0x0), v1557
    0x155a: v155a(0x20) = CONST 
    0x155c: v155c(0x20) = ADD v155a(0x20), v1529(0x0)
    0x155f: MSTORE v155c(0x20), v1527(0x3)
    0x1560: v1560(0x20) = CONST 
    0x1562: v1562(0x40) = ADD v1560(0x20), v155c(0x20)
    0x1563: v1563(0x0) = CONST 
    0x1565: v1565 = SHA3 v1563(0x0), v1562(0x40)
    0x1566: v1566(0x0) = CONST 
    0x1568: v1568(0x100) = CONST 
    0x156b: v156b(0x1) = EXP v1568(0x100), v1566(0x0)
    0x156d: v156d = SLOAD v1565
    0x156f: v156f(0xff) = CONST 
    0x1571: v1571(0xff) = MUL v156f(0xff), v156b(0x1)
    0x1572: v1572(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1571(0xff)
    0x1573: v1573 = AND v1572(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v156d
    0x1576: v1576 = ISZERO v87d
    0x1577: v1577 = ISZERO v1576
    0x1578: v1578 = MUL v1577, v156b(0x1)
    0x1579: v1579 = OR v1578, v1573
    0x157b: SSTORE v1565, v1579
    0x157d: v157d(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0x15a0: v15a0(0x40) = CONST 
    0x15a2: v15a2 = MLOAD v15a0(0x40)
    0x15a5: v15a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ba: v15ba = AND v15a5(0xffffffffffffffffffffffffffffffffffffffff), v871
    0x15bb: v15bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d0: v15d0 = AND v15bb(0xffffffffffffffffffffffffffffffffffffffff), v15ba
    0x15d2: MSTORE v15a2, v15d0
    0x15d3: v15d3(0x20) = CONST 
    0x15d5: v15d5 = ADD v15d3(0x20), v15a2
    0x15d7: v15d7 = ISZERO v87d
    0x15d8: v15d8 = ISZERO v15d7
    0x15d9: v15d9 = ISZERO v15d8
    0x15da: v15da = ISZERO v15d9
    0x15dc: MSTORE v15d5, v15da
    0x15dd: v15dd(0x20) = CONST 
    0x15df: v15df = ADD v15dd(0x20), v15d5
    0x15e4: v15e4(0x40) = CONST 
    0x15e6: v15e6 = MLOAD v15e4(0x40)
    0x15e9: v15e9 = SUB v15df, v15e6
    0x15eb: LOG1 v15e6, v15e9, v157d(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0x15ee: JUMP v84e(0x88d)

    Begin block 0x88d
    prev=[0x1525], succ=[]
    =================================
    0x88e: STOP 

}

function set_symbol(string)() public {
    Begin block 0x88f
    prev=[], succ=[0x897, 0x89b]
    =================================
    0x890: v890 = CALLVALUE 
    0x892: v892 = ISZERO v890
    0x893: v893(0x89b) = CONST 
    0x896: JUMPI v893(0x89b), v892

    Begin block 0x897
    prev=[0x88f], succ=[]
    =================================
    0x897: v897(0x0) = CONST 
    0x89a: REVERT v897(0x0), v897(0x0)

    Begin block 0x89b
    prev=[0x88f], succ=[0x8f6]
    =================================
    0x89d: v89d(0x8f6) = CONST 
    0x8a0: v8a0(0x4) = CONST 
    0x8a3: v8a3 = CALLDATASIZE 
    0x8a4: v8a4 = SUB v8a3, v8a0(0x4)
    0x8a6: v8a6 = ADD v8a0(0x4), v8a4
    0x8aa: v8aa = CALLDATALOAD v8a0(0x4)
    0x8ac: v8ac(0x20) = CONST 
    0x8ae: v8ae(0x24) = ADD v8ac(0x20), v8a0(0x4)
    0x8b1: v8b1 = ADD v8a0(0x4), v8aa
    0x8b3: v8b3 = CALLDATALOAD v8b1
    0x8b5: v8b5(0x20) = CONST 
    0x8b7: v8b7 = ADD v8b5(0x20), v8b1
    0x8bb: v8bb(0x1f) = CONST 
    0x8bd: v8bd = ADD v8bb(0x1f), v8b3
    0x8be: v8be(0x20) = CONST 
    0x8c2: v8c2 = DIV v8bd, v8be(0x20)
    0x8c3: v8c3 = MUL v8c2, v8be(0x20)
    0x8c4: v8c4(0x20) = CONST 
    0x8c6: v8c6 = ADD v8c4(0x20), v8c3
    0x8c7: v8c7(0x40) = CONST 
    0x8c9: v8c9 = MLOAD v8c7(0x40)
    0x8cc: v8cc = ADD v8c9, v8c6
    0x8cd: v8cd(0x40) = CONST 
    0x8cf: MSTORE v8cd(0x40), v8cc
    0x8d7: MSTORE v8c9, v8b3
    0x8d8: v8d8(0x20) = CONST 
    0x8da: v8da = ADD v8d8(0x20), v8c9
    0x8e0: CALLDATACOPY v8da, v8b7, v8b3
    0x8e2: v8e2 = ADD v8da, v8b3
    0x8f2: v8f2(0x15ef) = CONST 
    0x8f5: CALLPRIVATE v8f2(0x15ef), v8c9, v89d(0x8f6)

    Begin block 0x8f6
    prev=[0x89b], succ=[]
    =================================
    0x8f7: STOP 

}

function 0x8f8(v8f8arg0) private {
    Begin block 0x8f8
    prev=[], succ=[0x907, 0x90b]
    =================================
    0x8f9: v8f9(0x0) = CONST 
    0x8fc: v8fc(0x9) = CONST 
    0x8fe: v8fe = SLOAD v8fc(0x9)
    0x8ff: v8ff = EQ v8fe, v8f9(0x0)
    0x900: v900 = ISZERO v8ff
    0x901: v901 = ISZERO v900
    0x902: v902 = ISZERO v901
    0x903: v903(0x90b) = CONST 
    0x906: JUMPI v903(0x90b), v902

    Begin block 0x907
    prev=[0x8f8], succ=[]
    =================================
    0x907: v907(0x0) = CONST 
    0x90a: REVERT v907(0x0), v907(0x0)

    Begin block 0x90b
    prev=[0x8f8], succ=[0x922, 0x926]
    =================================
    0x90c: v90c(0xa) = CONST 
    0x90e: v90e(0x1) = CONST 
    0x911: v911 = SLOAD v90c(0xa)
    0x913: v913(0x100) = CONST 
    0x916: v916(0x100) = EXP v913(0x100), v90e(0x1)
    0x918: v918 = DIV v911, v916(0x100)
    0x919: v919(0xff) = CONST 
    0x91b: v91b = AND v919(0xff), v918
    0x91c: v91c = ISZERO v91b
    0x91d: v91d = ISZERO v91c
    0x91e: v91e(0x926) = CONST 
    0x921: JUMPI v91e(0x926), v91d

    Begin block 0x922
    prev=[0x90b], succ=[]
    =================================
    0x922: v922(0x0) = CONST 
    0x925: REVERT v922(0x0), v922(0x0)

    Begin block 0x926
    prev=[0x90b], succ=[0x934, 0x935]
    =================================
    0x927: v927(0x64) = CONST 
    0x929: v929(0x9) = CONST 
    0x92b: v92b = SLOAD v929(0x9)
    0x92c: v92c = CALLVALUE 
    0x92e: v92e = ISZERO v92b
    0x92f: v92f = ISZERO v92e
    0x930: v930(0x935) = CONST 
    0x933: JUMPI v930(0x935), v92f

    Begin block 0x934
    prev=[0x926], succ=[]
    =================================
    0x934: THROW 

    Begin block 0x935
    prev=[0x926], succ=[0x982, 0x986]
    =================================
    0x936: v936 = DIV v92c, v92b
    0x937: v937 = MUL v936, v927(0x64)
    0x93b: v93b(0x1) = CONST 
    0x93d: v93d(0x0) = CONST 
    0x93f: v93f = ADDRESS 
    0x940: v940(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x955: v955 = AND v940(0xffffffffffffffffffffffffffffffffffffffff), v93f
    0x956: v956(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96b: v96b = AND v956(0xffffffffffffffffffffffffffffffffffffffff), v955
    0x96d: MSTORE v93d(0x0), v96b
    0x96e: v96e(0x20) = CONST 
    0x970: v970(0x20) = ADD v96e(0x20), v93d(0x0)
    0x973: MSTORE v970(0x20), v93b(0x1)
    0x974: v974(0x20) = CONST 
    0x976: v976(0x40) = ADD v974(0x20), v970(0x20)
    0x977: v977(0x0) = CONST 
    0x979: v979 = SHA3 v977(0x0), v976(0x40)
    0x97a: v97a = SLOAD v979
    0x97b: v97b = GT v97a, v937
    0x97c: v97c = ISZERO v97b
    0x97d: v97d = ISZERO v97c
    0x97e: v97e(0x986) = CONST 
    0x981: JUMPI v97e(0x986), v97d

    Begin block 0x982
    prev=[0x935], succ=[]
    =================================
    0x982: v982(0x0) = CONST 
    0x985: REVERT v982(0x0), v982(0x0)

    Begin block 0x986
    prev=[0x935], succ=[]
    =================================
    0x988: v988(0x1) = CONST 
    0x98a: v98a(0x0) = CONST 
    0x98c: v98c = CALLER 
    0x98d: v98d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a2: v9a2 = AND v98d(0xffffffffffffffffffffffffffffffffffffffff), v98c
    0x9a3: v9a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b8: v9b8 = AND v9a3(0xffffffffffffffffffffffffffffffffffffffff), v9a2
    0x9ba: MSTORE v98a(0x0), v9b8
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd(0x20) = ADD v9bb(0x20), v98a(0x0)
    0x9c0: MSTORE v9bd(0x20), v988(0x1)
    0x9c1: v9c1(0x20) = CONST 
    0x9c3: v9c3(0x40) = ADD v9c1(0x20), v9bd(0x20)
    0x9c4: v9c4(0x0) = CONST 
    0x9c6: v9c6 = SHA3 v9c4(0x0), v9c3(0x40)
    0x9c7: v9c7(0x0) = CONST 
    0x9cb: v9cb = SLOAD v9c6
    0x9cc: v9cc = ADD v9cb, v937
    0x9d2: SSTORE v9c6, v9cc
    0x9d5: v9d5(0x1) = CONST 
    0x9d7: v9d7(0x0) = CONST 
    0x9d9: v9d9 = ADDRESS 
    0x9da: v9da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ef: v9ef = AND v9da(0xffffffffffffffffffffffffffffffffffffffff), v9d9
    0x9f0: v9f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa05: va05 = AND v9f0(0xffffffffffffffffffffffffffffffffffffffff), v9ef
    0xa07: MSTORE v9d7(0x0), va05
    0xa08: va08(0x20) = CONST 
    0xa0a: va0a(0x20) = ADD va08(0x20), v9d7(0x0)
    0xa0d: MSTORE va0a(0x20), v9d5(0x1)
    0xa0e: va0e(0x20) = CONST 
    0xa10: va10(0x40) = ADD va0e(0x20), va0a(0x20)
    0xa11: va11(0x0) = CONST 
    0xa13: va13 = SHA3 va11(0x0), va10(0x40)
    0xa14: va14(0x0) = CONST 
    0xa18: va18 = SLOAD va13
    0xa19: va19 = SUB va18, v937
    0xa1f: SSTORE va13, va19
    0xa21: va21 = CALLER 
    0xa22: va22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa37: va37 = AND va22(0xffffffffffffffffffffffffffffffffffffffff), va21
    0xa38: va38 = ADDRESS 
    0xa39: va39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4e: va4e = AND va39(0xffffffffffffffffffffffffffffffffffffffff), va38
    0xa4f: va4f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xa71: va71(0x40) = CONST 
    0xa73: va73 = MLOAD va71(0x40)
    0xa77: MSTORE va73, v937
    0xa78: va78(0x20) = CONST 
    0xa7a: va7a = ADD va78(0x20), va73
    0xa7e: va7e(0x40) = CONST 
    0xa80: va80 = MLOAD va7e(0x40)
    0xa83: va83 = SUB va7a, va80
    0xa85: LOG3 va80, va83, va4f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), va4e, va37
    0xa8a: RETURNPRIVATE v8f8arg0, v937

}

function 0xaf0(vaf0arg0) private {
    Begin block 0xaf0
    prev=[], succ=[0xb40, 0x16fe0]
    =================================
    0xaf1: vaf1(0x4) = CONST 
    0xaf4: vaf4 = SLOAD vaf1(0x4)
    0xaf5: vaf5(0x1) = CONST 
    0xaf8: vaf8(0x1) = CONST 
    0xafa: vafa = AND vaf8(0x1), vaf4
    0xafb: vafb = ISZERO vafa
    0xafc: vafc(0x100) = CONST 
    0xaff: vaff = MUL vafc(0x100), vafb
    0xb00: vb00 = SUB vaff, vaf5(0x1)
    0xb01: vb01 = AND vb00, vaf4
    0xb02: vb02(0x2) = CONST 
    0xb05: vb05 = DIV vb01, vb02(0x2)
    0xb07: vb07(0x1f) = CONST 
    0xb09: vb09 = ADD vb07(0x1f), vb05
    0xb0a: vb0a(0x20) = CONST 
    0xb0e: vb0e = DIV vb09, vb0a(0x20)
    0xb0f: vb0f = MUL vb0e, vb0a(0x20)
    0xb10: vb10(0x20) = CONST 
    0xb12: vb12 = ADD vb10(0x20), vb0f
    0xb13: vb13(0x40) = CONST 
    0xb15: vb15 = MLOAD vb13(0x40)
    0xb18: vb18 = ADD vb15, vb12
    0xb19: vb19(0x40) = CONST 
    0xb1b: MSTORE vb19(0x40), vb18
    0xb22: MSTORE vb15, vb05
    0xb23: vb23(0x20) = CONST 
    0xb25: vb25 = ADD vb23(0x20), vb15
    0xb28: vb28 = SLOAD vaf1(0x4)
    0xb29: vb29(0x1) = CONST 
    0xb2c: vb2c(0x1) = CONST 
    0xb2e: vb2e = AND vb2c(0x1), vb28
    0xb2f: vb2f = ISZERO vb2e
    0xb30: vb30(0x100) = CONST 
    0xb33: vb33 = MUL vb30(0x100), vb2f
    0xb34: vb34 = SUB vb33, vb29(0x1)
    0xb35: vb35 = AND vb34, vb28
    0xb36: vb36(0x2) = CONST 
    0xb39: vb39 = DIV vb35, vb36(0x2)
    0xb3b: vb3b = ISZERO vb39
    0xb3c: vb3c(0x16fe0) = CONST 
    0xb3f: JUMPI vb3c(0x16fe0), vb3b

    Begin block 0xb40
    prev=[0xaf0], succ=[0xb48, 0xb5b]
    =================================
    0xb41: vb41(0x1f) = CONST 
    0xb43: vb43 = LT vb41(0x1f), vb39
    0xb44: vb44(0xb5b) = CONST 
    0xb47: JUMPI vb44(0xb5b), vb43

    Begin block 0xb48
    prev=[0xb40], succ=[0x17007]
    =================================
    0xb48: vb48(0x100) = CONST 
    0xb4d: vb4d = SLOAD vaf1(0x4)
    0xb4e: vb4e = DIV vb4d, vb48(0x100)
    0xb4f: vb4f = MUL vb4e, vb48(0x100)
    0xb51: MSTORE vb25, vb4f
    0xb53: vb53(0x20) = CONST 
    0xb55: vb55 = ADD vb53(0x20), vb25
    0xb57: vb57(0x17007) = CONST 
    0xb5a: JUMP vb57(0x17007)

    Begin block 0x17007
    prev=[0xb48], succ=[]
    =================================
    0x1700e: RETURNPRIVATE vaf0arg0, vb15, vaf0arg0

    Begin block 0xb5b
    prev=[0xb40], succ=[0xb69]
    =================================
    0xb5d: vb5d = ADD vb25, vb39
    0xb60: vb60(0x0) = CONST 
    0xb62: MSTORE vb60(0x0), vaf1(0x4)
    0xb63: vb63(0x20) = CONST 
    0xb65: vb65(0x0) = CONST 
    0xb67: vb67 = SHA3 vb65(0x0), vb63(0x20)
    0x5dc0: v5dc0(0xb69) = CONST 
    0x5de0: JUMP v5dc0(0xb69)

    Begin block 0xb69
    prev=[0xb5b, 0xb69], succ=[0xb69, 0xb7d]
    =================================
    0xb69_0x0: vb69_0 = PHI vb25, vb75
    0xb69_0x1: vb69_1 = PHI vb67, vb71
    0xb6b: vb6b = SLOAD vb69_1
    0xb6d: MSTORE vb69_0, vb6b
    0xb6f: vb6f(0x1) = CONST 
    0xb71: vb71 = ADD vb6f(0x1), vb69_1
    0xb73: vb73(0x20) = CONST 
    0xb75: vb75 = ADD vb73(0x20), vb69_0
    0xb78: vb78 = GT vb5d, vb75
    0xb79: vb79(0xb69) = CONST 
    0xb7c: JUMPI vb79(0xb69), vb78

    Begin block 0xb7d
    prev=[0xb69], succ=[0x170ca]
    =================================
    0xb7f: vb7f = SUB vb75, vb5d
    0xb80: vb80(0x1f) = CONST 
    0xb82: vb82 = AND vb80(0x1f), vb7f
    0xb84: vb84 = ADD vb5d, vb82
    0x67c0: v67c0(0x170ca) = CONST 
    0x67e0: JUMP v67c0(0x170ca)

    Begin block 0x170ca
    prev=[0xb7d], succ=[]
    =================================
    0x170d1: RETURNPRIVATE vaf0arg0, vb15, vaf0arg0

    Begin block 0x16fe0
    prev=[0xaf0], succ=[]
    =================================
    0x16fe7: RETURNPRIVATE vaf0arg0, vb15, vaf0arg0

}

function 0xc06(vc06arg0, vc06arg1, vc06arg2) private {
    Begin block 0xc06
    prev=[], succ=[]
    =================================
    0xc07: vc07(0x0) = CONST 
    0xc0a: vc0a(0x2) = CONST 
    0xc0c: vc0c(0x0) = CONST 
    0xc0e: vc0e = CALLER 
    0xc0f: vc0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc24: vc24 = AND vc0f(0xffffffffffffffffffffffffffffffffffffffff), vc0e
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3a: vc3a = AND vc25(0xffffffffffffffffffffffffffffffffffffffff), vc24
    0xc3c: MSTORE vc0c(0x0), vc3a
    0xc3d: vc3d(0x20) = CONST 
    0xc3f: vc3f(0x20) = ADD vc3d(0x20), vc0c(0x0)
    0xc42: MSTORE vc3f(0x20), vc0a(0x2)
    0xc43: vc43(0x20) = CONST 
    0xc45: vc45(0x40) = ADD vc43(0x20), vc3f(0x20)
    0xc46: vc46(0x0) = CONST 
    0xc48: vc48 = SHA3 vc46(0x0), vc45(0x40)
    0xc49: vc49(0x0) = CONST 
    0xc4c: vc4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc61: vc61 = AND vc4c(0xffffffffffffffffffffffffffffffffffffffff), vc06arg1
    0xc62: vc62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc77: vc77 = AND vc62(0xffffffffffffffffffffffffffffffffffffffff), vc61
    0xc79: MSTORE vc49(0x0), vc77
    0xc7a: vc7a(0x20) = CONST 
    0xc7c: vc7c(0x20) = ADD vc7a(0x20), vc49(0x0)
    0xc7f: MSTORE vc7c(0x20), vc48
    0xc80: vc80(0x20) = CONST 
    0xc82: vc82(0x40) = ADD vc80(0x20), vc7c(0x20)
    0xc83: vc83(0x0) = CONST 
    0xc85: vc85 = SHA3 vc83(0x0), vc82(0x40)
    0xc88: SSTORE vc85, vc06arg0
    0xc8a: vc8a(0x1) = CONST 
    0xc92: RETURNPRIVATE vc06arg2, vc8a(0x1)

}

function 0xdd9(vdd9arg0, vdd9arg1) private {
    Begin block 0xdd9
    prev=[], succ=[0xe30, 0xe34]
    =================================
    0xdda: vdda(0x0) = CONST 
    0xdde: vdde = SLOAD vdda(0x0)
    0xde0: vde0(0x100) = CONST 
    0xde3: vde3(0x1) = EXP vde0(0x100), vdda(0x0)
    0xde5: vde5 = DIV vdde, vde3(0x1)
    0xde6: vde6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfb: vdfb = AND vde6(0xffffffffffffffffffffffffffffffffffffffff), vde5
    0xdfc: vdfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe11: ve11 = AND vdfc(0xffffffffffffffffffffffffffffffffffffffff), vdfb
    0xe12: ve12 = CALLER 
    0xe13: ve13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe28: ve28 = AND ve13(0xffffffffffffffffffffffffffffffffffffffff), ve12
    0xe29: ve29 = EQ ve28, ve11
    0xe2a: ve2a = ISZERO ve29
    0xe2b: ve2b = ISZERO ve2a
    0xe2c: ve2c(0xe34) = CONST 
    0xe2f: JUMPI ve2c(0xe34), ve2b

    Begin block 0xe30
    prev=[0xdd9], succ=[]
    =================================
    0xe30: ve30(0x0) = CONST 
    0xe33: REVERT ve30(0x0), ve30(0x0)

    Begin block 0xe34
    prev=[0xdd9], succ=[0xe4a]
    =================================
    0xe36: ve36(0x4) = CONST 
    0xe3a: ve3a = MLOAD vdd9arg0
    0xe3c: ve3c(0x20) = CONST 
    0xe3e: ve3e = ADD ve3c(0x20), vdd9arg0
    0xe40: ve40(0xe4a) = CONST 
    0xe46: ve46(0x1a00) = CONST 
    0xe49: ve49_0 = CALLPRIVATE ve46(0x1a00), ve3a, ve3e, ve36(0x4), ve40(0xe4a)

    Begin block 0xe4a
    prev=[0xe34], succ=[]
    =================================
    0xe4d: RETURNPRIVATE vdd9arg1

}

