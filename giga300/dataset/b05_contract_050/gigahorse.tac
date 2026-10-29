// ---- Gigahorse recovered facts ----
// Contract: b05_contract_050
// Public functions (29):
//   balances(address)  [0x27e235e3]
//   bought_tokens()  [0x6360fc3f]
//   buy_the_tokens(bytes32)  [0x732717d]
//   change_block()  [0xbca58da8]
//   claim_block()  [0x8e29d149]
//   contract_enabled()  [0xea083b86]
//   contract_eth_value()  [0xc42bb1e4]
//   creator()  [0x2d05d3f]
//   creator_fee()  [0xfe2644c6]
//   delay_pool_change_block(uint256)  [0x9eddfb1b]
//   delay_pool_drain_block(uint256)  [0x59e05c5f]
//   enable_deposits(bool)  [0x263c493a]
//   fallback()  [0x00000000]
//   h_pwd()  [0x2ad9527e]
//   is_verified()  [0xc659dceb]
//   min_required_amount()  [0x2a2fbd4b]
//   perform_withdraw(address)  [0xfcfdbc23]
//   picops_balances(address)  [0x1f960571]
//   picops_is_verified(bool)  [0xebdfe5ad]
//   picops_user()  [0x9250b080]
//   pool_drain(address)  [0x2d48bcec]
//   refund_me()  [0x81702c34]
//   s_pwd()  [0xb4eecb54]
//   sale()  [0x6ad1fe02]
//   set_sale_address(address,bytes32)  [0x2dbd606e]
//   set_successful_verifier(address)  [0xf3c7e538]
//   verify_fund()  [0xcb7c05e7]
//   verify_send(address,uint256)  [0x9583102a]
//   verify_withdraw()  [0x6127cfd9]
// Storage (13 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x2, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x2_1_1]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x5, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x5_20_20]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// Access-guarded functions (4):
//   enable_deposits(bool) guarded by CONSTANT_0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
//   picops_is_verified(bool) guarded by CONSTANT_0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
//   set_sale_address(address,bytes32) guarded by CONSTANT_0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
//   set_successful_verifier(address) guarded by CONSTANT_0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x225fc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x103fc: v103fc(0x225fc) = CONST 
    0x1041c: JUMPI v103fc(0x225fc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x22ffc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0x10dfc: v10dfc(0x22ffc) = CONST 
    0x10e1c: JUMPI v10dfc(0x22ffc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x239fc]
    =================================
    0x42: v42(0x732717d) = CONST 
    0x47: v47 = EQ v42(0x732717d), v35
    0x117fc: v117fc(0x239fc) = CONST 
    0x1181c: JUMPI v117fc(0x239fc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x243fc]
    =================================
    0x4d: v4d(0x1f960571) = CONST 
    0x52: v52 = EQ v4d(0x1f960571), v35
    0x121fc: v121fc(0x243fc) = CONST 
    0x1221c: JUMPI v121fc(0x243fc), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x24dfc]
    =================================
    0x58: v58(0x263c493a) = CONST 
    0x5d: v5d = EQ v58(0x263c493a), v35
    0x12bfc: v12bfc(0x24dfc) = CONST 
    0x12c1c: JUMPI v12bfc(0x24dfc), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x257fc]
    =================================
    0x63: v63(0x27e235e3) = CONST 
    0x68: v68 = EQ v63(0x27e235e3), v35
    0x135fc: v135fc(0x257fc) = CONST 
    0x1361c: JUMPI v135fc(0x257fc), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x261fc]
    =================================
    0x6e: v6e(0x2a2fbd4b) = CONST 
    0x73: v73 = EQ v6e(0x2a2fbd4b), v35
    0x13ffc: v13ffc(0x261fc) = CONST 
    0x1401c: JUMPI v13ffc(0x261fc), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x26bfc]
    =================================
    0x79: v79(0x2ad9527e) = CONST 
    0x7e: v7e = EQ v79(0x2ad9527e), v35
    0x149fc: v149fc(0x26bfc) = CONST 
    0x14a1c: JUMPI v149fc(0x26bfc), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x275fc]
    =================================
    0x84: v84(0x2d48bcec) = CONST 
    0x89: v89 = EQ v84(0x2d48bcec), v35
    0x153fc: v153fc(0x275fc) = CONST 
    0x1541c: JUMPI v153fc(0x275fc), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x27ffc]
    =================================
    0x8f: v8f(0x2dbd606e) = CONST 
    0x94: v94 = EQ v8f(0x2dbd606e), v35
    0x15dfc: v15dfc(0x27ffc) = CONST 
    0x15e1c: JUMPI v15dfc(0x27ffc), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x289fc]
    =================================
    0x9a: v9a(0x59e05c5f) = CONST 
    0x9f: v9f = EQ v9a(0x59e05c5f), v35
    0x167fc: v167fc(0x289fc) = CONST 
    0x1681c: JUMPI v167fc(0x289fc), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x293fc]
    =================================
    0xa5: va5(0x6127cfd9) = CONST 
    0xaa: vaa = EQ va5(0x6127cfd9), v35
    0x171fc: v171fc(0x293fc) = CONST 
    0x1721c: JUMPI v171fc(0x293fc), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x29dfc]
    =================================
    0xb0: vb0(0x6360fc3f) = CONST 
    0xb5: vb5 = EQ vb0(0x6360fc3f), v35
    0x17bfc: v17bfc(0x29dfc) = CONST 
    0x17c1c: JUMPI v17bfc(0x29dfc), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2a7fc]
    =================================
    0xbb: vbb(0x6ad1fe02) = CONST 
    0xc0: vc0 = EQ vbb(0x6ad1fe02), v35
    0x185fc: v185fc(0x2a7fc) = CONST 
    0x1861c: JUMPI v185fc(0x2a7fc), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2b1fc]
    =================================
    0xc6: vc6(0x81702c34) = CONST 
    0xcb: vcb = EQ vc6(0x81702c34), v35
    0x18ffc: v18ffc(0x2b1fc) = CONST 
    0x1901c: JUMPI v18ffc(0x2b1fc), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2bbfc]
    =================================
    0xd1: vd1(0x8e29d149) = CONST 
    0xd6: vd6 = EQ vd1(0x8e29d149), v35
    0x199fc: v199fc(0x2bbfc) = CONST 
    0x19a1c: JUMPI v199fc(0x2bbfc), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2c5fc]
    =================================
    0xdc: vdc(0x9250b080) = CONST 
    0xe1: ve1 = EQ vdc(0x9250b080), v35
    0x1a3fc: v1a3fc(0x2c5fc) = CONST 
    0x1a41c: JUMPI v1a3fc(0x2c5fc), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2cffc]
    =================================
    0xe7: ve7(0x9583102a) = CONST 
    0xec: vec = EQ ve7(0x9583102a), v35
    0x1adfc: v1adfc(0x2cffc) = CONST 
    0x1ae1c: JUMPI v1adfc(0x2cffc), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2d9fc]
    =================================
    0xf2: vf2(0x9eddfb1b) = CONST 
    0xf7: vf7 = EQ vf2(0x9eddfb1b), v35
    0x1b7fc: v1b7fc(0x2d9fc) = CONST 
    0x1b81c: JUMPI v1b7fc(0x2d9fc), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2e3fc]
    =================================
    0xfd: vfd(0xb4eecb54) = CONST 
    0x102: v102 = EQ vfd(0xb4eecb54), v35
    0x1c1fc: v1c1fc(0x2e3fc) = CONST 
    0x1c21c: JUMPI v1c1fc(0x2e3fc), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x2edfc]
    =================================
    0x108: v108(0xbca58da8) = CONST 
    0x10d: v10d = EQ v108(0xbca58da8), v35
    0x1cbfc: v1cbfc(0x2edfc) = CONST 
    0x1cc1c: JUMPI v1cbfc(0x2edfc), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x2f7fc]
    =================================
    0x113: v113(0xc42bb1e4) = CONST 
    0x118: v118 = EQ v113(0xc42bb1e4), v35
    0x1d5fc: v1d5fc(0x2f7fc) = CONST 
    0x1d61c: JUMPI v1d5fc(0x2f7fc), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x301fc]
    =================================
    0x11e: v11e(0xc659dceb) = CONST 
    0x123: v123 = EQ v11e(0xc659dceb), v35
    0x1dffc: v1dffc(0x301fc) = CONST 
    0x1e01c: JUMPI v1dffc(0x301fc), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x30bfc]
    =================================
    0x129: v129(0xcb7c05e7) = CONST 
    0x12e: v12e = EQ v129(0xcb7c05e7), v35
    0x1e9fc: v1e9fc(0x30bfc) = CONST 
    0x1ea1c: JUMPI v1e9fc(0x30bfc), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x315fc]
    =================================
    0x134: v134(0xea083b86) = CONST 
    0x139: v139 = EQ v134(0xea083b86), v35
    0x1f3fc: v1f3fc(0x315fc) = CONST 
    0x1f41c: JUMPI v1f3fc(0x315fc), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x31ffc]
    =================================
    0x13f: v13f(0xebdfe5ad) = CONST 
    0x144: v144 = EQ v13f(0xebdfe5ad), v35
    0x1fdfc: v1fdfc(0x31ffc) = CONST 
    0x1fe1c: JUMPI v1fdfc(0x31ffc), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x329fc]
    =================================
    0x14a: v14a(0xf3c7e538) = CONST 
    0x14f: v14f = EQ v14a(0xf3c7e538), v35
    0x207fc: v207fc(0x329fc) = CONST 
    0x2081c: JUMPI v207fc(0x329fc), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x333fc]
    =================================
    0x155: v155(0xfcfdbc23) = CONST 
    0x15a: v15a = EQ v155(0xfcfdbc23), v35
    0x211fc: v211fc(0x333fc) = CONST 
    0x2121c: JUMPI v211fc(0x333fc), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x225fc, 0x33dfc]
    =================================
    0x160: v160(0xfe2644c6) = CONST 
    0x165: v165 = EQ v160(0xfe2644c6), v35
    0x21bfc: v21bfc(0x33dfc) = CONST 
    0x21c1c: JUMPI v21bfc(0x33dfc), v165

    Begin block 0x225fc
    prev=[0x0, 0x15f], succ=[]
    =================================
    0x2261c: v2261c(0x16a) = CONST 
    0x2263c: CALLPRIVATE v2261c(0x16a)

    Begin block 0x33dfc
    prev=[0x15f], succ=[]
    =================================
    0x33e1c: v33e1c(0x733) = CONST 
    0x33e3c: CALLPRIVATE v33e1c(0x733)

    Begin block 0x333fc
    prev=[0x154], succ=[]
    =================================
    0x3341c: v3341c(0x6fa) = CONST 
    0x3343c: CALLPRIVATE v3341c(0x6fa)

    Begin block 0x329fc
    prev=[0x149], succ=[]
    =================================
    0x32a1c: v32a1c(0x6c1) = CONST 
    0x32a3c: CALLPRIVATE v32a1c(0x6c1)

    Begin block 0x31ffc
    prev=[0x13e], succ=[]
    =================================
    0x3201c: v3201c(0x69c) = CONST 
    0x3203c: CALLPRIVATE v3201c(0x69c)

    Begin block 0x315fc
    prev=[0x133], succ=[]
    =================================
    0x3161c: v3161c(0x66f) = CONST 
    0x3163c: CALLPRIVATE v3161c(0x66f)

    Begin block 0x30bfc
    prev=[0x128], succ=[]
    =================================
    0x30c1c: v30c1c(0x665) = CONST 
    0x30c3c: CALLPRIVATE v30c1c(0x665)

    Begin block 0x301fc
    prev=[0x11d], succ=[]
    =================================
    0x3021c: v3021c(0x638) = CONST 
    0x3023c: CALLPRIVATE v3021c(0x638)

    Begin block 0x2f7fc
    prev=[0x112], succ=[]
    =================================
    0x2f81c: v2f81c(0x60f) = CONST 
    0x2f83c: CALLPRIVATE v2f81c(0x60f)

    Begin block 0x2edfc
    prev=[0x107], succ=[]
    =================================
    0x2ee1c: v2ee1c(0x5e6) = CONST 
    0x2ee3c: CALLPRIVATE v2ee1c(0x5e6)

    Begin block 0x2e3fc
    prev=[0xfc], succ=[]
    =================================
    0x2e41c: v2e41c(0x5b5) = CONST 
    0x2e43c: CALLPRIVATE v2e41c(0x5b5)

    Begin block 0x2d9fc
    prev=[0xf1], succ=[]
    =================================
    0x2da1c: v2da1c(0x592) = CONST 
    0x2da3c: CALLPRIVATE v2da1c(0x592)

    Begin block 0x2cffc
    prev=[0xe6], succ=[]
    =================================
    0x2d01c: v2d01c(0x550) = CONST 
    0x2d03c: CALLPRIVATE v2d01c(0x550)

    Begin block 0x2c5fc
    prev=[0xdb], succ=[]
    =================================
    0x2c61c: v2c61c(0x4fb) = CONST 
    0x2c63c: CALLPRIVATE v2c61c(0x4fb)

    Begin block 0x2bbfc
    prev=[0xd0], succ=[]
    =================================
    0x2bc1c: v2bc1c(0x4d2) = CONST 
    0x2bc3c: CALLPRIVATE v2bc1c(0x4d2)

    Begin block 0x2b1fc
    prev=[0xc5], succ=[]
    =================================
    0x2b21c: v2b21c(0x4bd) = CONST 
    0x2b23c: CALLPRIVATE v2b21c(0x4bd)

    Begin block 0x2a7fc
    prev=[0xba], succ=[]
    =================================
    0x2a81c: v2a81c(0x468) = CONST 
    0x2a83c: CALLPRIVATE v2a81c(0x468)

    Begin block 0x29dfc
    prev=[0xaf], succ=[]
    =================================
    0x29e1c: v29e1c(0x43b) = CONST 
    0x29e3c: CALLPRIVATE v29e1c(0x43b)

    Begin block 0x293fc
    prev=[0xa4], succ=[]
    =================================
    0x2941c: v2941c(0x426) = CONST 
    0x2943c: CALLPRIVATE v2941c(0x426)

    Begin block 0x289fc
    prev=[0x99], succ=[]
    =================================
    0x28a1c: v28a1c(0x403) = CONST 
    0x28a3c: CALLPRIVATE v28a1c(0x403)

    Begin block 0x27ffc
    prev=[0x8e], succ=[]
    =================================
    0x2801c: v2801c(0x3bd) = CONST 
    0x2803c: CALLPRIVATE v2801c(0x3bd)

    Begin block 0x275fc
    prev=[0x83], succ=[]
    =================================
    0x2761c: v2761c(0x384) = CONST 
    0x2763c: CALLPRIVATE v2761c(0x384)

    Begin block 0x26bfc
    prev=[0x78], succ=[]
    =================================
    0x26c1c: v26c1c(0x353) = CONST 
    0x26c3c: CALLPRIVATE v26c1c(0x353)

    Begin block 0x261fc
    prev=[0x6d], succ=[]
    =================================
    0x2621c: v2621c(0x32a) = CONST 
    0x2623c: CALLPRIVATE v2621c(0x32a)

    Begin block 0x257fc
    prev=[0x62], succ=[]
    =================================
    0x2581c: v2581c(0x2dd) = CONST 
    0x2583c: CALLPRIVATE v2581c(0x2dd)

    Begin block 0x24dfc
    prev=[0x57], succ=[]
    =================================
    0x24e1c: v24e1c(0x2b8) = CONST 
    0x24e3c: CALLPRIVATE v24e1c(0x2b8)

    Begin block 0x243fc
    prev=[0x4c], succ=[]
    =================================
    0x2441c: v2441c(0x26b) = CONST 
    0x2443c: CALLPRIVATE v2441c(0x26b)

    Begin block 0x239fc
    prev=[0x41], succ=[]
    =================================
    0x23a1c: v23a1c(0x244) = CONST 
    0x23a3c: CALLPRIVATE v23a1c(0x244)

    Begin block 0x22ffc
    prev=[0xd], succ=[]
    =================================
    0x2301c: v2301c(0x1ef) = CONST 
    0x2303c: CALLPRIVATE v2301c(0x1ef)

}

function 0x1100(v1100arg0) private {
    Begin block 0x1100
    prev=[], succ=[0x1117, 0x81cc]
    =================================
    0x1101: v1101(0x5) = CONST 
    0x1103: v1103(0x14) = CONST 
    0x1106: v1106 = SLOAD v1101(0x5)
    0x1108: v1108(0x100) = CONST 
    0x110b: v110b(0x10000000000000000000000000000000000000000) = EXP v1108(0x100), v1103(0x14)
    0x110d: v110d = DIV v1106, v110b(0x10000000000000000000000000000000000000000)
    0x110e: v110e(0xff) = CONST 
    0x1110: v1110 = AND v110e(0xff), v110d
    0x1111: v1111 = ISZERO v1110
    0x1112: v1112 = ISZERO v1111
    0x1113: v1113(0x81cc) = CONST 
    0x1116: JUMPI v1113(0x81cc), v1112

    Begin block 0x1117
    prev=[0x1100], succ=[0x81ed]
    =================================
    0x1117: v1117 = CALLVALUE 
    0x1118: v1118(0x1) = CONST 
    0x111a: v111a(0x0) = CONST 
    0x111c: v111c = CALLER 
    0x111d: v111d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1132: v1132 = AND v111d(0xffffffffffffffffffffffffffffffffffffffff), v111c
    0x1133: v1133(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1148: v1148 = AND v1133(0xffffffffffffffffffffffffffffffffffffffff), v1132
    0x114a: MSTORE v111a(0x0), v1148
    0x114b: v114b(0x20) = CONST 
    0x114d: v114d(0x20) = ADD v114b(0x20), v111a(0x0)
    0x1150: MSTORE v114d(0x20), v1118(0x1)
    0x1151: v1151(0x20) = CONST 
    0x1153: v1153(0x40) = ADD v1151(0x20), v114d(0x20)
    0x1154: v1154(0x0) = CONST 
    0x1156: v1156 = SHA3 v1154(0x0), v1153(0x40)
    0x1157: v1157(0x0) = CONST 
    0x115b: v115b = SLOAD v1156
    0x115c: v115c = ADD v115b, v1117
    0x1162: SSTORE v1156, v115c
    0x40b6: v40b6(0x81ed) = CONST 
    0x40d6: JUMP v40b6(0x81ed)

    Begin block 0x81ed
    prev=[0x1117], succ=[]
    =================================
    0x81ee: RETURNPRIVATE v1100arg0

    Begin block 0x81cc
    prev=[0x1100], succ=[]
    =================================
    0x81cd: RETURNPRIVATE v1100arg0

}

function 0x1276(v1276arg0, v1276arg1) private {
    Begin block 0x1276
    prev=[], succ=[0x1293, 0x1297]
    =================================
    0x1277: v1277(0x0) = CONST 
    0x127a: v127a(0x0) = CONST 
    0x127d: v127d(0x2) = CONST 
    0x127f: v127f(0x0) = CONST 
    0x1282: v1282 = SLOAD v127d(0x2)
    0x1284: v1284(0x100) = CONST 
    0x1287: v1287(0x1) = EXP v1284(0x100), v127f(0x0)
    0x1289: v1289 = DIV v1282, v1287(0x1)
    0x128a: v128a(0xff) = CONST 
    0x128c: v128c = AND v128a(0xff), v1289
    0x128d: v128d = ISZERO v128c
    0x128e: v128e = ISZERO v128d
    0x128f: v128f(0x1297) = CONST 
    0x1292: JUMPI v128f(0x1297), v128e

    Begin block 0x1293
    prev=[0x1276], succ=[]
    =================================
    0x1293: v1293(0x0) = CONST 
    0x1296: REVERT v1293(0x0), v1293(0x0)

    Begin block 0x1297
    prev=[0x1276], succ=[0x1339, 0x133d]
    =================================
    0x129c: v129c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b1: v12b1 = AND v129c(0xffffffffffffffffffffffffffffffffffffffff), v1276arg0
    0x12b2: v12b2(0x70a08231) = CONST 
    0x12b7: v12b7 = ADDRESS 
    0x12b8: v12b8(0x0) = CONST 
    0x12ba: v12ba(0x40) = CONST 
    0x12bc: v12bc = MLOAD v12ba(0x40)
    0x12bd: v12bd(0x20) = CONST 
    0x12bf: v12bf = ADD v12bd(0x20), v12bc
    0x12c0: MSTORE v12bf, v12b8(0x0)
    0x12c1: v12c1(0x40) = CONST 
    0x12c3: v12c3 = MLOAD v12c1(0x40)
    0x12c5: v12c5(0xffffffff) = CONST 
    0x12ca: v12ca(0x70a08231) = AND v12c5(0xffffffff), v12b2(0x70a08231)
    0x12cb: v12cb(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x12e9: v12e9(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v12cb(0x100000000000000000000000000000000000000000000000000000000), v12ca(0x70a08231)
    0x12eb: MSTORE v12c3, v12e9(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x12ec: v12ec(0x4) = CONST 
    0x12ee: v12ee = ADD v12ec(0x4), v12c3
    0x12f1: v12f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1306: v1306 = AND v12f1(0xffffffffffffffffffffffffffffffffffffffff), v12b7
    0x1307: v1307(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131c: v131c = AND v1307(0xffffffffffffffffffffffffffffffffffffffff), v1306
    0x131e: MSTORE v12ee, v131c
    0x131f: v131f(0x20) = CONST 
    0x1321: v1321 = ADD v131f(0x20), v12ee
    0x1325: v1325(0x20) = CONST 
    0x1327: v1327(0x40) = CONST 
    0x1329: v1329 = MLOAD v1327(0x40)
    0x132c: v132c = SUB v1321, v1329
    0x132e: v132e(0x0) = CONST 
    0x1332: v1332 = EXTCODESIZE v12b1
    0x1333: v1333 = ISZERO v1332
    0x1334: v1334 = ISZERO v1333
    0x1335: v1335(0x133d) = CONST 
    0x1338: JUMPI v1335(0x133d), v1334

    Begin block 0x1339
    prev=[0x1297], succ=[]
    =================================
    0x1339: v1339(0x0) = CONST 
    0x133c: REVERT v1339(0x0), v1339(0x0)

    Begin block 0x133d
    prev=[0x1297], succ=[0x134a, 0x134e]
    =================================
    0x133e: v133e(0x2c6) = CONST 
    0x1341: v1341 = GAS 
    0x1342: v1342 = SUB v1341, v133e(0x2c6)
    0x1343: v1343 = CALL v1342, v12b1, v132e(0x0), v1329, v132c, v1329, v1325(0x20)
    0x1344: v1344 = ISZERO v1343
    0x1345: v1345 = ISZERO v1344
    0x1346: v1346(0x134e) = CONST 
    0x1349: JUMPI v1346(0x134e), v1345

    Begin block 0x134a
    prev=[0x133d], succ=[]
    =================================
    0x134a: v134a(0x0) = CONST 
    0x134d: REVERT v134a(0x0), v134a(0x0)

    Begin block 0x134e
    prev=[0x133d], succ=[0x1366, 0x136a]
    =================================
    0x1352: v1352(0x40) = CONST 
    0x1354: v1354 = MLOAD v1352(0x40)
    0x1356: v1356 = MLOAD v1354
    0x135b: v135b(0x0) = CONST 
    0x135e: v135e = EQ v1356, v135b(0x0)
    0x135f: v135f = ISZERO v135e
    0x1360: v1360 = ISZERO v135f
    0x1361: v1361 = ISZERO v1360
    0x1362: v1362(0x136a) = CONST 
    0x1365: JUMPI v1362(0x136a), v1361

    Begin block 0x1366
    prev=[0x134e], succ=[]
    =================================
    0x1366: v1366(0x0) = CONST 
    0x1369: REVERT v1366(0x0), v1366(0x0)

    Begin block 0x136a
    prev=[0x134e], succ=[0x13b6, 0x13b7]
    =================================
    0x136b: v136b(0x3) = CONST 
    0x136d: v136d = SLOAD v136b(0x3)
    0x136f: v136f(0x0) = CONST 
    0x1372: v1372 = CALLER 
    0x1373: v1373(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1388: v1388 = AND v1373(0xffffffffffffffffffffffffffffffffffffffff), v1372
    0x1389: v1389(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139e: v139e = AND v1389(0xffffffffffffffffffffffffffffffffffffffff), v1388
    0x13a0: MSTORE v136f(0x0), v139e
    0x13a1: v13a1(0x20) = CONST 
    0x13a3: v13a3(0x20) = ADD v13a1(0x20), v136f(0x0)
    0x13a6: MSTORE v13a3(0x20), v136f(0x0)
    0x13a7: v13a7(0x20) = CONST 
    0x13a9: v13a9(0x40) = ADD v13a7(0x20), v13a3(0x20)
    0x13aa: v13aa(0x0) = CONST 
    0x13ac: v13ac = SHA3 v13aa(0x0), v13a9(0x40)
    0x13ad: v13ad = SLOAD v13ac
    0x13ae: v13ae = MUL v13ad, v1356
    0x13b0: v13b0 = ISZERO v136d
    0x13b1: v13b1 = ISZERO v13b0
    0x13b2: v13b2(0x13b7) = CONST 
    0x13b5: JUMPI v13b2(0x13b7), v13b1

    Begin block 0x13b6
    prev=[0x136a], succ=[]
    =================================
    0x13b6: THROW 

    Begin block 0x13b7
    prev=[0x136a], succ=[0x1457, 0x1458]
    =================================
    0x13b8: v13b8 = DIV v13ae, v136d
    0x13bb: v13bb(0x0) = CONST 
    0x13be: v13be = CALLER 
    0x13bf: v13bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d4: v13d4 = AND v13bf(0xffffffffffffffffffffffffffffffffffffffff), v13be
    0x13d5: v13d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ea: v13ea = AND v13d5(0xffffffffffffffffffffffffffffffffffffffff), v13d4
    0x13ec: MSTORE v13bb(0x0), v13ea
    0x13ed: v13ed(0x20) = CONST 
    0x13ef: v13ef(0x20) = ADD v13ed(0x20), v13bb(0x0)
    0x13f2: MSTORE v13ef(0x20), v13bb(0x0)
    0x13f3: v13f3(0x20) = CONST 
    0x13f5: v13f5(0x40) = ADD v13f3(0x20), v13ef(0x20)
    0x13f6: v13f6(0x0) = CONST 
    0x13f8: v13f8 = SHA3 v13f6(0x0), v13f5(0x40)
    0x13f9: v13f9 = SLOAD v13f8
    0x13fa: v13fa(0x3) = CONST 
    0x13fc: v13fc(0x0) = CONST 
    0x1400: v1400 = SLOAD v13fa(0x3)
    0x1401: v1401 = SUB v1400, v13f9
    0x1407: SSTORE v13fa(0x3), v1401
    0x1409: v1409(0x0) = CONST 
    0x140c: v140c(0x0) = CONST 
    0x140e: v140e = CALLER 
    0x140f: v140f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1424: v1424 = AND v140f(0xffffffffffffffffffffffffffffffffffffffff), v140e
    0x1425: v1425(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x143a: v143a = AND v1425(0xffffffffffffffffffffffffffffffffffffffff), v1424
    0x143c: MSTORE v140c(0x0), v143a
    0x143d: v143d(0x20) = CONST 
    0x143f: v143f(0x20) = ADD v143d(0x20), v140c(0x0)
    0x1442: MSTORE v143f(0x20), v1409(0x0)
    0x1443: v1443(0x20) = CONST 
    0x1445: v1445(0x40) = ADD v1443(0x20), v143f(0x20)
    0x1446: v1446(0x0) = CONST 
    0x1448: v1448 = SHA3 v1446(0x0), v1445(0x40)
    0x144b: SSTORE v1448, v1409(0x0)
    0x144d: v144d(0x64) = CONST 
    0x1451: v1451(0x0) = ISZERO v144d(0x64)
    0x1452: v1452(0x1) = ISZERO v1451(0x0)
    0x1453: v1453(0x1458) = CONST 
    0x1456: JUMPI v1453(0x1458), v1452(0x1)

    Begin block 0x1457
    prev=[0x13b7], succ=[]
    =================================
    0x1457: THROW 

    Begin block 0x1458
    prev=[0x13b7], succ=[0x1504, 0x1508]
    =================================
    0x1459: v1459 = DIV v13b8, v144d(0x64)
    0x145d: v145d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1472: v1472 = AND v145d(0xffffffffffffffffffffffffffffffffffffffff), v1276arg0
    0x1473: v1473(0xa9059cbb) = CONST 
    0x1478: v1478 = CALLER 
    0x147b: v147b = SUB v13b8, v1459
    0x147c: v147c(0x0) = CONST 
    0x147e: v147e(0x40) = CONST 
    0x1480: v1480 = MLOAD v147e(0x40)
    0x1481: v1481(0x20) = CONST 
    0x1483: v1483 = ADD v1481(0x20), v1480
    0x1484: MSTORE v1483, v147c(0x0)
    0x1485: v1485(0x40) = CONST 
    0x1487: v1487 = MLOAD v1485(0x40)
    0x1489: v1489(0xffffffff) = CONST 
    0x148e: v148e(0xa9059cbb) = AND v1489(0xffffffff), v1473(0xa9059cbb)
    0x148f: v148f(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x14ad: v14ad(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v148f(0x100000000000000000000000000000000000000000000000000000000), v148e(0xa9059cbb)
    0x14af: MSTORE v1487, v14ad(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x14b0: v14b0(0x4) = CONST 
    0x14b2: v14b2 = ADD v14b0(0x4), v1487
    0x14b5: v14b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ca: v14ca = AND v14b5(0xffffffffffffffffffffffffffffffffffffffff), v1478
    0x14cb: v14cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e0: v14e0 = AND v14cb(0xffffffffffffffffffffffffffffffffffffffff), v14ca
    0x14e2: MSTORE v14b2, v14e0
    0x14e3: v14e3(0x20) = CONST 
    0x14e5: v14e5 = ADD v14e3(0x20), v14b2
    0x14e8: MSTORE v14e5, v147b
    0x14e9: v14e9(0x20) = CONST 
    0x14eb: v14eb = ADD v14e9(0x20), v14e5
    0x14f0: v14f0(0x20) = CONST 
    0x14f2: v14f2(0x40) = CONST 
    0x14f4: v14f4 = MLOAD v14f2(0x40)
    0x14f7: v14f7 = SUB v14eb, v14f4
    0x14f9: v14f9(0x0) = CONST 
    0x14fd: v14fd = EXTCODESIZE v1472
    0x14fe: v14fe = ISZERO v14fd
    0x14ff: v14ff = ISZERO v14fe
    0x1500: v1500(0x1508) = CONST 
    0x1503: JUMPI v1500(0x1508), v14ff

    Begin block 0x1504
    prev=[0x1458], succ=[]
    =================================
    0x1504: v1504(0x0) = CONST 
    0x1507: REVERT v1504(0x0), v1504(0x0)

    Begin block 0x1508
    prev=[0x1458], succ=[0x1515, 0x1519]
    =================================
    0x1509: v1509(0x2c6) = CONST 
    0x150c: v150c = GAS 
    0x150d: v150d = SUB v150c, v1509(0x2c6)
    0x150e: v150e = CALL v150d, v1472, v14f9(0x0), v14f4, v14f7, v14f4, v14f0(0x20)
    0x150f: v150f = ISZERO v150e
    0x1510: v1510 = ISZERO v150f
    0x1511: v1511(0x1519) = CONST 
    0x1514: JUMPI v1511(0x1519), v1510

    Begin block 0x1515
    prev=[0x1508], succ=[]
    =================================
    0x1515: v1515(0x0) = CONST 
    0x1518: REVERT v1515(0x0), v1515(0x0)

    Begin block 0x1519
    prev=[0x1508], succ=[0x152a, 0x152e]
    =================================
    0x151d: v151d(0x40) = CONST 
    0x151f: v151f = MLOAD v151d(0x40)
    0x1521: v1521 = MLOAD v151f
    0x1524: v1524 = ISZERO v1521
    0x1525: v1525 = ISZERO v1524
    0x1526: v1526(0x152e) = CONST 
    0x1529: JUMPI v1526(0x152e), v1525

    Begin block 0x152a
    prev=[0x1519], succ=[]
    =================================
    0x152a: v152a(0x0) = CONST 
    0x152d: REVERT v152a(0x0), v152a(0x0)

    Begin block 0x152e
    prev=[0x1519], succ=[0x15f7, 0x15fb]
    =================================
    0x1530: v1530(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1545: v1545 = AND v1530(0xffffffffffffffffffffffffffffffffffffffff), v1276arg0
    0x1546: v1546(0xa9059cbb) = CONST 
    0x154b: v154b(0x5) = CONST 
    0x154d: v154d(0x0) = CONST 
    0x1550: v1550 = SLOAD v154b(0x5)
    0x1552: v1552(0x100) = CONST 
    0x1555: v1555(0x1) = EXP v1552(0x100), v154d(0x0)
    0x1557: v1557 = DIV v1550, v1555(0x1)
    0x1558: v1558(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x156d: v156d = AND v1558(0xffffffffffffffffffffffffffffffffffffffff), v1557
    0x156f: v156f(0x0) = CONST 
    0x1571: v1571(0x40) = CONST 
    0x1573: v1573 = MLOAD v1571(0x40)
    0x1574: v1574(0x20) = CONST 
    0x1576: v1576 = ADD v1574(0x20), v1573
    0x1577: MSTORE v1576, v156f(0x0)
    0x1578: v1578(0x40) = CONST 
    0x157a: v157a = MLOAD v1578(0x40)
    0x157c: v157c(0xffffffff) = CONST 
    0x1581: v1581(0xa9059cbb) = AND v157c(0xffffffff), v1546(0xa9059cbb)
    0x1582: v1582(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x15a0: v15a0(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1582(0x100000000000000000000000000000000000000000000000000000000), v1581(0xa9059cbb)
    0x15a2: MSTORE v157a, v15a0(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x15a3: v15a3(0x4) = CONST 
    0x15a5: v15a5 = ADD v15a3(0x4), v157a
    0x15a8: v15a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15bd: v15bd = AND v15a8(0xffffffffffffffffffffffffffffffffffffffff), v156d
    0x15be: v15be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d3: v15d3 = AND v15be(0xffffffffffffffffffffffffffffffffffffffff), v15bd
    0x15d5: MSTORE v15a5, v15d3
    0x15d6: v15d6(0x20) = CONST 
    0x15d8: v15d8 = ADD v15d6(0x20), v15a5
    0x15db: MSTORE v15d8, v1459
    0x15dc: v15dc(0x20) = CONST 
    0x15de: v15de = ADD v15dc(0x20), v15d8
    0x15e3: v15e3(0x20) = CONST 
    0x15e5: v15e5(0x40) = CONST 
    0x15e7: v15e7 = MLOAD v15e5(0x40)
    0x15ea: v15ea = SUB v15de, v15e7
    0x15ec: v15ec(0x0) = CONST 
    0x15f0: v15f0 = EXTCODESIZE v1545
    0x15f1: v15f1 = ISZERO v15f0
    0x15f2: v15f2 = ISZERO v15f1
    0x15f3: v15f3(0x15fb) = CONST 
    0x15f6: JUMPI v15f3(0x15fb), v15f2

    Begin block 0x15f7
    prev=[0x152e], succ=[]
    =================================
    0x15f7: v15f7(0x0) = CONST 
    0x15fa: REVERT v15f7(0x0), v15f7(0x0)

    Begin block 0x15fb
    prev=[0x152e], succ=[0x1608, 0x160c]
    =================================
    0x15fc: v15fc(0x2c6) = CONST 
    0x15ff: v15ff = GAS 
    0x1600: v1600 = SUB v15ff, v15fc(0x2c6)
    0x1601: v1601 = CALL v1600, v1545, v15ec(0x0), v15e7, v15ea, v15e7, v15e3(0x20)
    0x1602: v1602 = ISZERO v1601
    0x1603: v1603 = ISZERO v1602
    0x1604: v1604(0x160c) = CONST 
    0x1607: JUMPI v1604(0x160c), v1603

    Begin block 0x1608
    prev=[0x15fb], succ=[]
    =================================
    0x1608: v1608(0x0) = CONST 
    0x160b: REVERT v1608(0x0), v1608(0x0)

    Begin block 0x160c
    prev=[0x15fb], succ=[0x161d, 0x1621]
    =================================
    0x1610: v1610(0x40) = CONST 
    0x1612: v1612 = MLOAD v1610(0x40)
    0x1614: v1614 = MLOAD v1612
    0x1617: v1617 = ISZERO v1614
    0x1618: v1618 = ISZERO v1617
    0x1619: v1619(0x1621) = CONST 
    0x161c: JUMPI v1619(0x1621), v1618

    Begin block 0x161d
    prev=[0x160c], succ=[]
    =================================
    0x161d: v161d(0x0) = CONST 
    0x1620: REVERT v161d(0x0), v161d(0x0)

    Begin block 0x1621
    prev=[0x160c], succ=[]
    =================================
    0x1627: RETURNPRIVATE v1276arg1

}

function fallback()() public {
    Begin block 0x16a
    prev=[], succ=[0x182, 0x186]
    =================================
    0x16b: v16b(0x2) = CONST 
    0x16d: v16d(0x0) = CONST 
    0x170: v170 = SLOAD v16b(0x2)
    0x172: v172(0x100) = CONST 
    0x175: v175(0x1) = EXP v172(0x100), v16d(0x0)
    0x177: v177 = DIV v170, v175(0x1)
    0x178: v178(0xff) = CONST 
    0x17a: v17a = AND v178(0xff), v177
    0x17b: v17b = ISZERO v17a
    0x17c: v17c = ISZERO v17b
    0x17d: v17d = ISZERO v17c
    0x17e: v17e(0x186) = CONST 
    0x181: JUMPI v17e(0x186), v17d

    Begin block 0x182
    prev=[0x16a], succ=[]
    =================================
    0x182: v182(0x0) = CONST 
    0x185: REVERT v182(0x0), v182(0x0)

    Begin block 0x186
    prev=[0x16a], succ=[0x19d, 0x1a1]
    =================================
    0x187: v187(0x2) = CONST 
    0x189: v189(0x1) = CONST 
    0x18c: v18c = SLOAD v187(0x2)
    0x18e: v18e(0x100) = CONST 
    0x191: v191(0x100) = EXP v18e(0x100), v189(0x1)
    0x193: v193 = DIV v18c, v191(0x100)
    0x194: v194(0xff) = CONST 
    0x196: v196 = AND v194(0xff), v193
    0x197: v197 = ISZERO v196
    0x198: v198 = ISZERO v197
    0x199: v199(0x1a1) = CONST 
    0x19c: JUMPI v199(0x1a1), v198

    Begin block 0x19d
    prev=[0x186], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

    Begin block 0x1a1
    prev=[0x186], succ=[]
    =================================
    0x1a2: v1a2 = CALLVALUE 
    0x1a3: v1a3(0x0) = CONST 
    0x1a6: v1a6 = CALLER 
    0x1a7: v1a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bc: v1bc = AND v1a7(0xffffffffffffffffffffffffffffffffffffffff), v1a6
    0x1bd: v1bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d2: v1d2 = AND v1bd(0xffffffffffffffffffffffffffffffffffffffff), v1bc
    0x1d4: MSTORE v1a3(0x0), v1d2
    0x1d5: v1d5(0x20) = CONST 
    0x1d7: v1d7(0x20) = ADD v1d5(0x20), v1a3(0x0)
    0x1da: MSTORE v1d7(0x20), v1a3(0x0)
    0x1db: v1db(0x20) = CONST 
    0x1dd: v1dd(0x40) = ADD v1db(0x20), v1d7(0x20)
    0x1de: v1de(0x0) = CONST 
    0x1e0: v1e0 = SHA3 v1de(0x0), v1dd(0x40)
    0x1e1: v1e1(0x0) = CONST 
    0x1e5: v1e5 = SLOAD v1e0
    0x1e6: v1e6 = ADD v1e5, v1a2
    0x1ec: SSTORE v1e0, v1e6
    0x1ee: STOP 

}

function creator()() public {
    Begin block 0x1ef
    prev=[], succ=[0x1f6, 0x1fa]
    =================================
    0x1f0: v1f0 = CALLVALUE 
    0x1f1: v1f1 = ISZERO v1f0
    0x1f2: v1f2(0x1fa) = CONST 
    0x1f5: JUMPI v1f2(0x1fa), v1f1

    Begin block 0x1f6
    prev=[0x1ef], succ=[]
    =================================
    0x1f6: v1f6(0x0) = CONST 
    0x1f9: REVERT v1f6(0x0), v1f6(0x0)

    Begin block 0x1fa
    prev=[0x1ef], succ=[0x75c]
    =================================
    0x1fb: v1fb(0x202) = CONST 
    0x1fe: v1fe(0x75c) = CONST 
    0x201: JUMP v1fe(0x75c)

    Begin block 0x75c
    prev=[0x1fa], succ=[0x202]
    =================================
    0x75d: v75d(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0x773: JUMP v1fb(0x202)

    Begin block 0x202
    prev=[0x75c], succ=[]
    =================================
    0x203: v203(0x40) = CONST 
    0x205: v205 = MLOAD v203(0x40)
    0x208: v208(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21d: v21d = AND v208(0xffffffffffffffffffffffffffffffffffffffff), v75d(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x21e: v21e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x233: v233 = AND v21e(0xffffffffffffffffffffffffffffffffffffffff), v21d
    0x235: MSTORE v205, v233
    0x236: v236(0x20) = CONST 
    0x238: v238 = ADD v236(0x20), v205
    0x23c: v23c(0x40) = CONST 
    0x23e: v23e = MLOAD v23c(0x40)
    0x241: v241 = SUB v238, v23e
    0x243: RETURN v23e, v241

}

function buy_the_tokens(bytes32)() public {
    Begin block 0x244
    prev=[], succ=[0x24b, 0x24f]
    =================================
    0x245: v245 = CALLVALUE 
    0x246: v246 = ISZERO v245
    0x247: v247(0x24f) = CONST 
    0x24a: JUMPI v247(0x24f), v246

    Begin block 0x24b
    prev=[0x244], succ=[]
    =================================
    0x24b: v24b(0x0) = CONST 
    0x24e: REVERT v24b(0x0), v24b(0x0)

    Begin block 0x24f
    prev=[0x244], succ=[0x269]
    =================================
    0x250: v250(0x269) = CONST 
    0x253: v253(0x4) = CONST 
    0x257: v257 = CALLDATALOAD v253(0x4)
    0x258: v258(0x0) = CONST 
    0x25a: v25a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v258(0x0)
    0x25b: v25b = AND v25a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v257
    0x25d: v25d(0x20) = CONST 
    0x25f: v25f(0x24) = ADD v25d(0x20), v253(0x4)
    0x265: v265(0x774) = CONST 
    0x268: CALLPRIVATE v265(0x774), v25b, v250(0x269)

    Begin block 0x269
    prev=[0x24f], succ=[]
    =================================
    0x26a: STOP 

}

function picops_balances(address)() public {
    Begin block 0x26b
    prev=[], succ=[0x272, 0x276]
    =================================
    0x26c: v26c = CALLVALUE 
    0x26d: v26d = ISZERO v26c
    0x26e: v26e(0x276) = CONST 
    0x271: JUMPI v26e(0x276), v26d

    Begin block 0x272
    prev=[0x26b], succ=[]
    =================================
    0x272: v272(0x0) = CONST 
    0x275: REVERT v272(0x0), v272(0x0)

    Begin block 0x276
    prev=[0x26b], succ=[0x961]
    =================================
    0x277: v277(0x2a2) = CONST 
    0x27a: v27a(0x4) = CONST 
    0x27e: v27e = CALLDATALOAD v27a(0x4)
    0x27f: v27f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x294: v294 = AND v27f(0xffffffffffffffffffffffffffffffffffffffff), v27e
    0x296: v296(0x20) = CONST 
    0x298: v298(0x24) = ADD v296(0x20), v27a(0x4)
    0x29e: v29e(0x961) = CONST 
    0x2a1: JUMP v29e(0x961)

    Begin block 0x961
    prev=[0x276], succ=[0x2a2]
    =================================
    0x962: v962(0x1) = CONST 
    0x964: v964(0x20) = CONST 
    0x966: MSTORE v964(0x20), v962(0x1)
    0x968: v968(0x0) = CONST 
    0x96a: MSTORE v968(0x0), v294
    0x96b: v96b(0x40) = CONST 
    0x96d: v96d(0x0) = CONST 
    0x96f: v96f = SHA3 v96d(0x0), v96b(0x40)
    0x970: v970(0x0) = CONST 
    0x976: v976 = SLOAD v96f
    0x978: JUMP v277(0x2a2)

    Begin block 0x2a2
    prev=[0x961], succ=[]
    =================================
    0x2a3: v2a3(0x40) = CONST 
    0x2a5: v2a5 = MLOAD v2a3(0x40)
    0x2a9: MSTORE v2a5, v976
    0x2aa: v2aa(0x20) = CONST 
    0x2ac: v2ac = ADD v2aa(0x20), v2a5
    0x2b0: v2b0(0x40) = CONST 
    0x2b2: v2b2 = MLOAD v2b0(0x40)
    0x2b5: v2b5 = SUB v2ac, v2b2
    0x2b7: RETURN v2b2, v2b5

}

function enable_deposits(bool)() public {
    Begin block 0x2b8
    prev=[], succ=[0x2bf, 0x2c3]
    =================================
    0x2b9: v2b9 = CALLVALUE 
    0x2ba: v2ba = ISZERO v2b9
    0x2bb: v2bb(0x2c3) = CONST 
    0x2be: JUMPI v2bb(0x2c3), v2ba

    Begin block 0x2bf
    prev=[0x2b8], succ=[]
    =================================
    0x2bf: v2bf(0x0) = CONST 
    0x2c2: REVERT v2bf(0x0), v2bf(0x0)

    Begin block 0x2c3
    prev=[0x2b8], succ=[0x979]
    =================================
    0x2c4: v2c4(0x2db) = CONST 
    0x2c7: v2c7(0x4) = CONST 
    0x2cb: v2cb = CALLDATALOAD v2c7(0x4)
    0x2cc: v2cc = ISZERO v2cb
    0x2cd: v2cd = ISZERO v2cc
    0x2cf: v2cf(0x20) = CONST 
    0x2d1: v2d1(0x24) = ADD v2cf(0x20), v2c7(0x4)
    0x2d7: v2d7(0x979) = CONST 
    0x2da: JUMP v2d7(0x979)

    Begin block 0x979
    prev=[0x2c3], succ=[0x9c3, 0x9c7]
    =================================
    0x97a: v97a(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0x98f: v98f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a4: v9a4(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND v98f(0xffffffffffffffffffffffffffffffffffffffff), v97a(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x9a5: v9a5 = CALLER 
    0x9a6: v9a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bb: v9bb = AND v9a6(0xffffffffffffffffffffffffffffffffffffffff), v9a5
    0x9bc: v9bc = EQ v9bb, v9a4(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x9bd: v9bd = ISZERO v9bc
    0x9be: v9be = ISZERO v9bd
    0x9bf: v9bf(0x9c7) = CONST 
    0x9c2: JUMPI v9bf(0x9c7), v9be

    Begin block 0x9c3
    prev=[0x979], succ=[]
    =================================
    0x9c3: v9c3(0x0) = CONST 
    0x9c6: REVERT v9c3(0x0), v9c3(0x0)

    Begin block 0x9c7
    prev=[0x979], succ=[0x2db]
    =================================
    0x9c9: v9c9(0x2) = CONST 
    0x9cb: v9cb(0x1) = CONST 
    0x9cd: v9cd(0x100) = CONST 
    0x9d0: v9d0(0x100) = EXP v9cd(0x100), v9cb(0x1)
    0x9d2: v9d2 = SLOAD v9c9(0x2)
    0x9d4: v9d4(0xff) = CONST 
    0x9d6: v9d6(0xff00) = MUL v9d4(0xff), v9d0(0x100)
    0x9d7: v9d7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v9d6(0xff00)
    0x9d8: v9d8 = AND v9d7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v9d2
    0x9db: v9db = ISZERO v2cd
    0x9dc: v9dc = ISZERO v9db
    0x9dd: v9dd = MUL v9dc, v9d0(0x100)
    0x9de: v9de = OR v9dd, v9d8
    0x9e0: SSTORE v9c9(0x2), v9de
    0x9e3: JUMP v2c4(0x2db)

    Begin block 0x2db
    prev=[0x9c7], succ=[]
    =================================
    0x2dc: STOP 

}

function balances(address)() public {
    Begin block 0x2dd
    prev=[], succ=[0x2e4, 0x2e8]
    =================================
    0x2de: v2de = CALLVALUE 
    0x2df: v2df = ISZERO v2de
    0x2e0: v2e0(0x2e8) = CONST 
    0x2e3: JUMPI v2e0(0x2e8), v2df

    Begin block 0x2e4
    prev=[0x2dd], succ=[]
    =================================
    0x2e4: v2e4(0x0) = CONST 
    0x2e7: REVERT v2e4(0x0), v2e4(0x0)

    Begin block 0x2e8
    prev=[0x2dd], succ=[0x9e4]
    =================================
    0x2e9: v2e9(0x314) = CONST 
    0x2ec: v2ec(0x4) = CONST 
    0x2f0: v2f0 = CALLDATALOAD v2ec(0x4)
    0x2f1: v2f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x306: v306 = AND v2f1(0xffffffffffffffffffffffffffffffffffffffff), v2f0
    0x308: v308(0x20) = CONST 
    0x30a: v30a(0x24) = ADD v308(0x20), v2ec(0x4)
    0x310: v310(0x9e4) = CONST 
    0x313: JUMP v310(0x9e4)

    Begin block 0x9e4
    prev=[0x2e8], succ=[0x314]
    =================================
    0x9e5: v9e5(0x0) = CONST 
    0x9e7: v9e7(0x20) = CONST 
    0x9e9: MSTORE v9e7(0x20), v9e5(0x0)
    0x9eb: v9eb(0x0) = CONST 
    0x9ed: MSTORE v9eb(0x0), v306
    0x9ee: v9ee(0x40) = CONST 
    0x9f0: v9f0(0x0) = CONST 
    0x9f2: v9f2 = SHA3 v9f0(0x0), v9ee(0x40)
    0x9f3: v9f3(0x0) = CONST 
    0x9f9: v9f9 = SLOAD v9f2
    0x9fb: JUMP v2e9(0x314)

    Begin block 0x314
    prev=[0x9e4], succ=[]
    =================================
    0x315: v315(0x40) = CONST 
    0x317: v317 = MLOAD v315(0x40)
    0x31b: MSTORE v317, v9f9
    0x31c: v31c(0x20) = CONST 
    0x31e: v31e = ADD v31c(0x20), v317
    0x322: v322(0x40) = CONST 
    0x324: v324 = MLOAD v322(0x40)
    0x327: v327 = SUB v31e, v324
    0x329: RETURN v324, v327

}

function min_required_amount()() public {
    Begin block 0x32a
    prev=[], succ=[0x331, 0x335]
    =================================
    0x32b: v32b = CALLVALUE 
    0x32c: v32c = ISZERO v32b
    0x32d: v32d(0x335) = CONST 
    0x330: JUMPI v32d(0x335), v32c

    Begin block 0x331
    prev=[0x32a], succ=[]
    =================================
    0x331: v331(0x0) = CONST 
    0x334: REVERT v331(0x0), v331(0x0)

    Begin block 0x335
    prev=[0x32a], succ=[0x9fc]
    =================================
    0x336: v336(0x33d) = CONST 
    0x339: v339(0x9fc) = CONST 
    0x33c: JUMP v339(0x9fc)

    Begin block 0x9fc
    prev=[0x335], succ=[0x33d]
    =================================
    0x9fd: v9fd(0x1158e460913d00000) = CONST 
    0xa08: JUMP v336(0x33d)

    Begin block 0x33d
    prev=[0x9fc], succ=[]
    =================================
    0x33e: v33e(0x40) = CONST 
    0x340: v340 = MLOAD v33e(0x40)
    0x344: MSTORE v340, v9fd(0x1158e460913d00000)
    0x345: v345(0x20) = CONST 
    0x347: v347 = ADD v345(0x20), v340
    0x34b: v34b(0x40) = CONST 
    0x34d: v34d = MLOAD v34b(0x40)
    0x350: v350 = SUB v347, v34d
    0x352: RETURN v34d, v350

}

function h_pwd()() public {
    Begin block 0x353
    prev=[], succ=[0x35a, 0x35e]
    =================================
    0x354: v354 = CALLVALUE 
    0x355: v355 = ISZERO v354
    0x356: v356(0x35e) = CONST 
    0x359: JUMPI v356(0x35e), v355

    Begin block 0x35a
    prev=[0x353], succ=[]
    =================================
    0x35a: v35a(0x0) = CONST 
    0x35d: REVERT v35a(0x0), v35a(0x0)

    Begin block 0x35e
    prev=[0x353], succ=[0xa09]
    =================================
    0x35f: v35f(0x366) = CONST 
    0x362: v362(0xa09) = CONST 
    0x365: JUMP v362(0xa09)

    Begin block 0xa09
    prev=[0x35e], succ=[0x366]
    =================================
    0xa0a: va0a(0x6) = CONST 
    0xa0c: va0c = SLOAD va0a(0x6)
    0xa0e: JUMP v35f(0x366)

    Begin block 0x366
    prev=[0xa09], succ=[]
    =================================
    0x367: v367(0x40) = CONST 
    0x369: v369 = MLOAD v367(0x40)
    0x36c: v36c(0x0) = CONST 
    0x36e: v36e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v36c(0x0)
    0x36f: v36f = AND v36e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), va0c
    0x370: v370(0x0) = CONST 
    0x372: v372(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v370(0x0)
    0x373: v373 = AND v372(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v36f
    0x375: MSTORE v369, v373
    0x376: v376(0x20) = CONST 
    0x378: v378 = ADD v376(0x20), v369
    0x37c: v37c(0x40) = CONST 
    0x37e: v37e = MLOAD v37c(0x40)
    0x381: v381 = SUB v378, v37e
    0x383: RETURN v37e, v381

}

function pool_drain(address)() public {
    Begin block 0x384
    prev=[], succ=[0x38b, 0x38f]
    =================================
    0x385: v385 = CALLVALUE 
    0x386: v386 = ISZERO v385
    0x387: v387(0x38f) = CONST 
    0x38a: JUMPI v387(0x38f), v386

    Begin block 0x38b
    prev=[0x384], succ=[]
    =================================
    0x38b: v38b(0x0) = CONST 
    0x38e: REVERT v38b(0x0), v38b(0x0)

    Begin block 0x38f
    prev=[0x384], succ=[0x3bb]
    =================================
    0x390: v390(0x3bb) = CONST 
    0x393: v393(0x4) = CONST 
    0x397: v397 = CALLDATALOAD v393(0x4)
    0x398: v398(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ad: v3ad = AND v398(0xffffffffffffffffffffffffffffffffffffffff), v397
    0x3af: v3af(0x20) = CONST 
    0x3b1: v3b1(0x24) = ADD v3af(0x20), v393(0x4)
    0x3b7: v3b7(0xa0f) = CONST 
    0x3ba: CALLPRIVATE v3b7(0xa0f), v3ad, v390(0x3bb)

    Begin block 0x3bb
    prev=[0x38f], succ=[]
    =================================
    0x3bc: STOP 

}

function set_sale_address(address,bytes32)() public {
    Begin block 0x3bd
    prev=[], succ=[0x3c4, 0x3c8]
    =================================
    0x3be: v3be = CALLVALUE 
    0x3bf: v3bf = ISZERO v3be
    0x3c0: v3c0(0x3c8) = CONST 
    0x3c3: JUMPI v3c0(0x3c8), v3bf

    Begin block 0x3c4
    prev=[0x3bd], succ=[]
    =================================
    0x3c4: v3c4(0x0) = CONST 
    0x3c7: REVERT v3c4(0x0), v3c4(0x0)

    Begin block 0x3c8
    prev=[0x3bd], succ=[0xc0a]
    =================================
    0x3c9: v3c9(0x401) = CONST 
    0x3cc: v3cc(0x4) = CONST 
    0x3d0: v3d0 = CALLDATALOAD v3cc(0x4)
    0x3d1: v3d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e6: v3e6 = AND v3d1(0xffffffffffffffffffffffffffffffffffffffff), v3d0
    0x3e8: v3e8(0x20) = CONST 
    0x3ea: v3ea(0x24) = ADD v3e8(0x20), v3cc(0x4)
    0x3ef: v3ef = CALLDATALOAD v3ea(0x24)
    0x3f0: v3f0(0x0) = CONST 
    0x3f2: v3f2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3f0(0x0)
    0x3f3: v3f3 = AND v3f2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3ef
    0x3f5: v3f5(0x20) = CONST 
    0x3f7: v3f7(0x44) = ADD v3f5(0x20), v3ea(0x24)
    0x3fd: v3fd(0xc0a) = CONST 
    0x400: JUMP v3fd(0xc0a)

    Begin block 0xc0a
    prev=[0x3c8], succ=[0xc3a, 0xc7e]
    =================================
    0xc0b: vc0b(0x7) = CONST 
    0xc0d: vc0d = SLOAD vc0b(0x7)
    0xc0e: vc0e(0x0) = CONST 
    0xc10: vc10(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc0e(0x0)
    0xc11: vc11 = AND vc10(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vc0d
    0xc13: vc13(0x40) = CONST 
    0xc15: vc15 = MLOAD vc13(0x40)
    0xc18: vc18(0x0) = CONST 
    0xc1a: vc1a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc18(0x0)
    0xc1b: vc1b = AND vc1a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3f3
    0xc1c: vc1c(0x0) = CONST 
    0xc1e: vc1e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc1c(0x0)
    0xc1f: vc1f = AND vc1e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vc1b
    0xc21: MSTORE vc15, vc1f
    0xc22: vc22(0x20) = CONST 
    0xc24: vc24 = ADD vc22(0x20), vc15
    0xc28: vc28(0x40) = CONST 
    0xc2a: vc2a = MLOAD vc28(0x40)
    0xc2d: vc2d = SUB vc24, vc2a
    0xc2f: vc2f = SHA3 vc2a, vc2d
    0xc30: vc30(0x0) = CONST 
    0xc32: vc32(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc30(0x0)
    0xc33: vc33 = AND vc32(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vc2f
    0xc34: vc34 = EQ vc33, vc11
    0xc36: vc36(0xc7e) = CONST 
    0xc39: JUMPI vc36(0xc7e), vc34

    Begin block 0xc3a
    prev=[0xc0a], succ=[0xc7e]
    =================================
    0xc3b: vc3b(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0xc50: vc50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc65: vc65(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND vc50(0xffffffffffffffffffffffffffffffffffffffff), vc3b(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0xc66: vc66 = CALLER 
    0xc67: vc67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7c: vc7c = AND vc67(0xffffffffffffffffffffffffffffffffffffffff), vc66
    0xc7d: vc7d = EQ vc7c, vc65(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x36b6: v36b6(0xc7e) = CONST 
    0x36d6: JUMP v36b6(0xc7e)

    Begin block 0xc7e
    prev=[0xc0a, 0xc3a], succ=[0xc85, 0xc89]
    =================================
    0xc7e_0x0: vc7e_0 = PHI vc34, vc7d
    0xc7f: vc7f = ISZERO vc7e_0
    0xc80: vc80 = ISZERO vc7f
    0xc81: vc81(0xc89) = CONST 
    0xc84: JUMPI vc81(0xc89), vc80

    Begin block 0xc85
    prev=[0xc7e], succ=[]
    =================================
    0xc85: vc85(0x0) = CONST 
    0xc88: REVERT vc85(0x0), vc85(0x0)

    Begin block 0xc89
    prev=[0xc7e], succ=[0xc95, 0xc99]
    =================================
    0xc8a: vc8a(0xa) = CONST 
    0xc8c: vc8c = SLOAD vc8a(0xa)
    0xc8d: vc8d = NUMBER 
    0xc8e: vc8e = GT vc8d, vc8c
    0xc8f: vc8f = ISZERO vc8e
    0xc90: vc90 = ISZERO vc8f
    0xc91: vc91(0xc99) = CONST 
    0xc94: JUMPI vc91(0xc99), vc90

    Begin block 0xc95
    prev=[0xc89], succ=[]
    =================================
    0xc95: vc95(0x0) = CONST 
    0xc98: REVERT vc95(0x0), vc95(0x0)

    Begin block 0xc99
    prev=[0xc89], succ=[0x401]
    =================================
    0xc9b: vc9b(0x4) = CONST 
    0xc9d: vc9d(0x0) = CONST 
    0xc9f: vc9f(0x100) = CONST 
    0xca2: vca2(0x1) = EXP vc9f(0x100), vc9d(0x0)
    0xca4: vca4 = SLOAD vc9b(0x4)
    0xca6: vca6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffff) = MUL vca6(0xffffffffffffffffffffffffffffffffffffffff), vca2(0x1)
    0xcbc: vcbc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcbb(0xffffffffffffffffffffffffffffffffffffffff)
    0xcbd: vcbd = AND vcbc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vca4
    0xcc0: vcc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd5: vcd5 = AND vcc0(0xffffffffffffffffffffffffffffffffffffffff), v3e6
    0xcd6: vcd6 = MUL vcd5, vca2(0x1)
    0xcd7: vcd7 = OR vcd6, vcbd
    0xcd9: SSTORE vc9b(0x4), vcd7
    0xcdd: JUMP v3c9(0x401)

    Begin block 0x401
    prev=[0xc99], succ=[]
    =================================
    0x402: STOP 

}

function delay_pool_drain_block(uint256)() public {
    Begin block 0x403
    prev=[], succ=[0x40a, 0x40e]
    =================================
    0x404: v404 = CALLVALUE 
    0x405: v405 = ISZERO v404
    0x406: v406(0x40e) = CONST 
    0x409: JUMPI v406(0x40e), v405

    Begin block 0x40a
    prev=[0x403], succ=[]
    =================================
    0x40a: v40a(0x0) = CONST 
    0x40d: REVERT v40a(0x0), v40a(0x0)

    Begin block 0x40e
    prev=[0x403], succ=[0xcde]
    =================================
    0x40f: v40f(0x424) = CONST 
    0x412: v412(0x4) = CONST 
    0x416: v416 = CALLDATALOAD v412(0x4)
    0x418: v418(0x20) = CONST 
    0x41a: v41a(0x24) = ADD v418(0x20), v412(0x4)
    0x420: v420(0xcde) = CONST 
    0x423: JUMP v420(0xcde)

    Begin block 0xcde
    prev=[0x40e], succ=[0xcea, 0xcee]
    =================================
    0xcdf: vcdf(0x9) = CONST 
    0xce1: vce1 = SLOAD vcdf(0x9)
    0xce3: vce3 = GT v416, vce1
    0xce4: vce4 = ISZERO vce3
    0xce5: vce5 = ISZERO vce4
    0xce6: vce6(0xcee) = CONST 
    0xce9: JUMPI vce6(0xcee), vce5

    Begin block 0xcea
    prev=[0xcde], succ=[]
    =================================
    0xcea: vcea(0x0) = CONST 
    0xced: REVERT vcea(0x0), vcea(0x0)

    Begin block 0xcee
    prev=[0xcde], succ=[0x424]
    =================================
    0xcf0: vcf0(0x9) = CONST 
    0xcf4: SSTORE vcf0(0x9), v416
    0xcf7: JUMP v40f(0x424)

    Begin block 0x424
    prev=[0xcee], succ=[]
    =================================
    0x425: STOP 

}

function verify_withdraw()() public {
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
    prev=[0x426], succ=[0x439]
    =================================
    0x432: v432(0x439) = CONST 
    0x435: v435(0xcf8) = CONST 
    0x438: CALLPRIVATE v435(0xcf8), v432(0x439)

    Begin block 0x439
    prev=[0x431], succ=[]
    =================================
    0x43a: STOP 

}

function bought_tokens()() public {
    Begin block 0x43b
    prev=[], succ=[0x442, 0x446]
    =================================
    0x43c: v43c = CALLVALUE 
    0x43d: v43d = ISZERO v43c
    0x43e: v43e(0x446) = CONST 
    0x441: JUMPI v43e(0x446), v43d

    Begin block 0x442
    prev=[0x43b], succ=[]
    =================================
    0x442: v442(0x0) = CONST 
    0x445: REVERT v442(0x0), v442(0x0)

    Begin block 0x446
    prev=[0x43b], succ=[0xdc4]
    =================================
    0x447: v447(0x44e) = CONST 
    0x44a: v44a(0xdc4) = CONST 
    0x44d: JUMP v44a(0xdc4)

    Begin block 0xdc4
    prev=[0x446], succ=[0x44e]
    =================================
    0xdc5: vdc5(0x2) = CONST 
    0xdc7: vdc7(0x0) = CONST 
    0xdca: vdca = SLOAD vdc5(0x2)
    0xdcc: vdcc(0x100) = CONST 
    0xdcf: vdcf(0x1) = EXP vdcc(0x100), vdc7(0x0)
    0xdd1: vdd1 = DIV vdca, vdcf(0x1)
    0xdd2: vdd2(0xff) = CONST 
    0xdd4: vdd4 = AND vdd2(0xff), vdd1
    0xdd6: JUMP v447(0x44e)

    Begin block 0x44e
    prev=[0xdc4], succ=[]
    =================================
    0x44f: v44f(0x40) = CONST 
    0x451: v451 = MLOAD v44f(0x40)
    0x454: v454 = ISZERO vdd4
    0x455: v455 = ISZERO v454
    0x456: v456 = ISZERO v455
    0x457: v457 = ISZERO v456
    0x459: MSTORE v451, v457
    0x45a: v45a(0x20) = CONST 
    0x45c: v45c = ADD v45a(0x20), v451
    0x460: v460(0x40) = CONST 
    0x462: v462 = MLOAD v460(0x40)
    0x465: v465 = SUB v45c, v462
    0x467: RETURN v462, v465

}

function sale()() public {
    Begin block 0x468
    prev=[], succ=[0x46f, 0x473]
    =================================
    0x469: v469 = CALLVALUE 
    0x46a: v46a = ISZERO v469
    0x46b: v46b(0x473) = CONST 
    0x46e: JUMPI v46b(0x473), v46a

    Begin block 0x46f
    prev=[0x468], succ=[]
    =================================
    0x46f: v46f(0x0) = CONST 
    0x472: REVERT v46f(0x0), v46f(0x0)

    Begin block 0x473
    prev=[0x468], succ=[0xdd7]
    =================================
    0x474: v474(0x47b) = CONST 
    0x477: v477(0xdd7) = CONST 
    0x47a: JUMP v477(0xdd7)

    Begin block 0xdd7
    prev=[0x473], succ=[0x47b]
    =================================
    0xdd8: vdd8(0x4) = CONST 
    0xdda: vdda(0x0) = CONST 
    0xddd: vddd = SLOAD vdd8(0x4)
    0xddf: vddf(0x100) = CONST 
    0xde2: vde2(0x1) = EXP vddf(0x100), vdda(0x0)
    0xde4: vde4 = DIV vddd, vde2(0x1)
    0xde5: vde5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfa: vdfa = AND vde5(0xffffffffffffffffffffffffffffffffffffffff), vde4
    0xdfc: JUMP v474(0x47b)

    Begin block 0x47b
    prev=[0xdd7], succ=[]
    =================================
    0x47c: v47c(0x40) = CONST 
    0x47e: v47e = MLOAD v47c(0x40)
    0x481: v481(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x496: v496 = AND v481(0xffffffffffffffffffffffffffffffffffffffff), vdfa
    0x497: v497(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ac: v4ac = AND v497(0xffffffffffffffffffffffffffffffffffffffff), v496
    0x4ae: MSTORE v47e, v4ac
    0x4af: v4af(0x20) = CONST 
    0x4b1: v4b1 = ADD v4af(0x20), v47e
    0x4b5: v4b5(0x40) = CONST 
    0x4b7: v4b7 = MLOAD v4b5(0x40)
    0x4ba: v4ba = SUB v4b1, v4b7
    0x4bc: RETURN v4b7, v4ba

}

function refund_me()() public {
    Begin block 0x4bd
    prev=[], succ=[0x4c4, 0x4c8]
    =================================
    0x4be: v4be = CALLVALUE 
    0x4bf: v4bf = ISZERO v4be
    0x4c0: v4c0(0x4c8) = CONST 
    0x4c3: JUMPI v4c0(0x4c8), v4bf

    Begin block 0x4c4
    prev=[0x4bd], succ=[]
    =================================
    0x4c4: v4c4(0x0) = CONST 
    0x4c7: REVERT v4c4(0x0), v4c4(0x0)

    Begin block 0x4c8
    prev=[0x4bd], succ=[0x4d0]
    =================================
    0x4c9: v4c9(0x4d0) = CONST 
    0x4cc: v4cc(0xdfd) = CONST 
    0x4cf: CALLPRIVATE v4cc(0xdfd), v4c9(0x4d0)

    Begin block 0x4d0
    prev=[0x4c8], succ=[]
    =================================
    0x4d1: STOP 

}

function claim_block()() public {
    Begin block 0x4d2
    prev=[], succ=[0x4d9, 0x4dd]
    =================================
    0x4d3: v4d3 = CALLVALUE 
    0x4d4: v4d4 = ISZERO v4d3
    0x4d5: v4d5(0x4dd) = CONST 
    0x4d8: JUMPI v4d5(0x4dd), v4d4

    Begin block 0x4d9
    prev=[0x4d2], succ=[]
    =================================
    0x4d9: v4d9(0x0) = CONST 
    0x4dc: REVERT v4d9(0x0), v4d9(0x0)

    Begin block 0x4dd
    prev=[0x4d2], succ=[0xeec]
    =================================
    0x4de: v4de(0x4e5) = CONST 
    0x4e1: v4e1(0xeec) = CONST 
    0x4e4: JUMP v4e1(0xeec)

    Begin block 0xeec
    prev=[0x4dd], succ=[0x4e5]
    =================================
    0xeed: veed(0x9) = CONST 
    0xeef: veef = SLOAD veed(0x9)
    0xef1: JUMP v4de(0x4e5)

    Begin block 0x4e5
    prev=[0xeec], succ=[]
    =================================
    0x4e6: v4e6(0x40) = CONST 
    0x4e8: v4e8 = MLOAD v4e6(0x40)
    0x4ec: MSTORE v4e8, veef
    0x4ed: v4ed(0x20) = CONST 
    0x4ef: v4ef = ADD v4ed(0x20), v4e8
    0x4f3: v4f3(0x40) = CONST 
    0x4f5: v4f5 = MLOAD v4f3(0x40)
    0x4f8: v4f8 = SUB v4ef, v4f5
    0x4fa: RETURN v4f5, v4f8

}

function picops_user()() public {
    Begin block 0x4fb
    prev=[], succ=[0x502, 0x506]
    =================================
    0x4fc: v4fc = CALLVALUE 
    0x4fd: v4fd = ISZERO v4fc
    0x4fe: v4fe(0x506) = CONST 
    0x501: JUMPI v4fe(0x506), v4fd

    Begin block 0x502
    prev=[0x4fb], succ=[]
    =================================
    0x502: v502(0x0) = CONST 
    0x505: REVERT v502(0x0), v502(0x0)

    Begin block 0x506
    prev=[0x4fb], succ=[0xef2]
    =================================
    0x507: v507(0x50e) = CONST 
    0x50a: v50a(0xef2) = CONST 
    0x50d: JUMP v50a(0xef2)

    Begin block 0xef2
    prev=[0x506], succ=[0x50e]
    =================================
    0xef3: vef3(0x5) = CONST 
    0xef5: vef5(0x0) = CONST 
    0xef8: vef8 = SLOAD vef3(0x5)
    0xefa: vefa(0x100) = CONST 
    0xefd: vefd(0x1) = EXP vefa(0x100), vef5(0x0)
    0xeff: veff = DIV vef8, vefd(0x1)
    0xf00: vf00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf15: vf15 = AND vf00(0xffffffffffffffffffffffffffffffffffffffff), veff
    0xf17: JUMP v507(0x50e)

    Begin block 0x50e
    prev=[0xef2], succ=[]
    =================================
    0x50f: v50f(0x40) = CONST 
    0x511: v511 = MLOAD v50f(0x40)
    0x514: v514(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x529: v529 = AND v514(0xffffffffffffffffffffffffffffffffffffffff), vf15
    0x52a: v52a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x53f: v53f = AND v52a(0xffffffffffffffffffffffffffffffffffffffff), v529
    0x541: MSTORE v511, v53f
    0x542: v542(0x20) = CONST 
    0x544: v544 = ADD v542(0x20), v511
    0x548: v548(0x40) = CONST 
    0x54a: v54a = MLOAD v548(0x40)
    0x54d: v54d = SUB v544, v54a
    0x54f: RETURN v54a, v54d

}

function verify_send(address,uint256)() public {
    Begin block 0x550
    prev=[], succ=[0x557, 0x55b]
    =================================
    0x551: v551 = CALLVALUE 
    0x552: v552 = ISZERO v551
    0x553: v553(0x55b) = CONST 
    0x556: JUMPI v553(0x55b), v552

    Begin block 0x557
    prev=[0x550], succ=[]
    =================================
    0x557: v557(0x0) = CONST 
    0x55a: REVERT v557(0x0), v557(0x0)

    Begin block 0x55b
    prev=[0x550], succ=[0x590]
    =================================
    0x55c: v55c(0x590) = CONST 
    0x55f: v55f(0x4) = CONST 
    0x563: v563 = CALLDATALOAD v55f(0x4)
    0x564: v564(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x579: v579 = AND v564(0xffffffffffffffffffffffffffffffffffffffff), v563
    0x57b: v57b(0x20) = CONST 
    0x57d: v57d(0x24) = ADD v57b(0x20), v55f(0x4)
    0x582: v582 = CALLDATALOAD v57d(0x24)
    0x584: v584(0x20) = CONST 
    0x586: v586(0x44) = ADD v584(0x20), v57d(0x24)
    0x58c: v58c(0xf18) = CONST 
    0x58f: CALLPRIVATE v58c(0xf18), v582, v579, v55c(0x590)

    Begin block 0x590
    prev=[0x55b], succ=[]
    =================================
    0x591: STOP 

}

function delay_pool_change_block(uint256)() public {
    Begin block 0x592
    prev=[], succ=[0x599, 0x59d]
    =================================
    0x593: v593 = CALLVALUE 
    0x594: v594 = ISZERO v593
    0x595: v595(0x59d) = CONST 
    0x598: JUMPI v595(0x59d), v594

    Begin block 0x599
    prev=[0x592], succ=[]
    =================================
    0x599: v599(0x0) = CONST 
    0x59c: REVERT v599(0x0), v599(0x0)

    Begin block 0x59d
    prev=[0x592], succ=[0x10c1]
    =================================
    0x59e: v59e(0x5b3) = CONST 
    0x5a1: v5a1(0x4) = CONST 
    0x5a5: v5a5 = CALLDATALOAD v5a1(0x4)
    0x5a7: v5a7(0x20) = CONST 
    0x5a9: v5a9(0x24) = ADD v5a7(0x20), v5a1(0x4)
    0x5af: v5af(0x10c1) = CONST 
    0x5b2: JUMP v5af(0x10c1)

    Begin block 0x10c1
    prev=[0x59d], succ=[0x10cd, 0x10d1]
    =================================
    0x10c2: v10c2(0xa) = CONST 
    0x10c4: v10c4 = SLOAD v10c2(0xa)
    0x10c6: v10c6 = GT v5a5, v10c4
    0x10c7: v10c7 = ISZERO v10c6
    0x10c8: v10c8 = ISZERO v10c7
    0x10c9: v10c9(0x10d1) = CONST 
    0x10cc: JUMPI v10c9(0x10d1), v10c8

    Begin block 0x10cd
    prev=[0x10c1], succ=[]
    =================================
    0x10cd: v10cd(0x0) = CONST 
    0x10d0: REVERT v10cd(0x0), v10cd(0x0)

    Begin block 0x10d1
    prev=[0x10c1], succ=[0x5b3]
    =================================
    0x10d3: v10d3(0xa) = CONST 
    0x10d7: SSTORE v10d3(0xa), v5a5
    0x10da: JUMP v59e(0x5b3)

    Begin block 0x5b3
    prev=[0x10d1], succ=[]
    =================================
    0x5b4: STOP 

}

function s_pwd()() public {
    Begin block 0x5b5
    prev=[], succ=[0x5bc, 0x5c0]
    =================================
    0x5b6: v5b6 = CALLVALUE 
    0x5b7: v5b7 = ISZERO v5b6
    0x5b8: v5b8(0x5c0) = CONST 
    0x5bb: JUMPI v5b8(0x5c0), v5b7

    Begin block 0x5bc
    prev=[0x5b5], succ=[]
    =================================
    0x5bc: v5bc(0x0) = CONST 
    0x5bf: REVERT v5bc(0x0), v5bc(0x0)

    Begin block 0x5c0
    prev=[0x5b5], succ=[0x10db]
    =================================
    0x5c1: v5c1(0x5c8) = CONST 
    0x5c4: v5c4(0x10db) = CONST 
    0x5c7: JUMP v5c4(0x10db)

    Begin block 0x10db
    prev=[0x5c0], succ=[0x5c8]
    =================================
    0x10dc: v10dc(0x7) = CONST 
    0x10de: v10de = SLOAD v10dc(0x7)
    0x10e0: JUMP v5c1(0x5c8)

    Begin block 0x5c8
    prev=[0x10db], succ=[]
    =================================
    0x5c9: v5c9(0x40) = CONST 
    0x5cb: v5cb = MLOAD v5c9(0x40)
    0x5ce: v5ce(0x0) = CONST 
    0x5d0: v5d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5ce(0x0)
    0x5d1: v5d1 = AND v5d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v10de
    0x5d2: v5d2(0x0) = CONST 
    0x5d4: v5d4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5d2(0x0)
    0x5d5: v5d5 = AND v5d4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v5d1
    0x5d7: MSTORE v5cb, v5d5
    0x5d8: v5d8(0x20) = CONST 
    0x5da: v5da = ADD v5d8(0x20), v5cb
    0x5de: v5de(0x40) = CONST 
    0x5e0: v5e0 = MLOAD v5de(0x40)
    0x5e3: v5e3 = SUB v5da, v5e0
    0x5e5: RETURN v5e0, v5e3

}

function change_block()() public {
    Begin block 0x5e6
    prev=[], succ=[0x5ed, 0x5f1]
    =================================
    0x5e7: v5e7 = CALLVALUE 
    0x5e8: v5e8 = ISZERO v5e7
    0x5e9: v5e9(0x5f1) = CONST 
    0x5ec: JUMPI v5e9(0x5f1), v5e8

    Begin block 0x5ed
    prev=[0x5e6], succ=[]
    =================================
    0x5ed: v5ed(0x0) = CONST 
    0x5f0: REVERT v5ed(0x0), v5ed(0x0)

    Begin block 0x5f1
    prev=[0x5e6], succ=[0x10e1]
    =================================
    0x5f2: v5f2(0x5f9) = CONST 
    0x5f5: v5f5(0x10e1) = CONST 
    0x5f8: JUMP v5f5(0x10e1)

    Begin block 0x10e1
    prev=[0x5f1], succ=[0x5f9]
    =================================
    0x10e2: v10e2(0xa) = CONST 
    0x10e4: v10e4 = SLOAD v10e2(0xa)
    0x10e6: JUMP v5f2(0x5f9)

    Begin block 0x5f9
    prev=[0x10e1], succ=[]
    =================================
    0x5fa: v5fa(0x40) = CONST 
    0x5fc: v5fc = MLOAD v5fa(0x40)
    0x600: MSTORE v5fc, v10e4
    0x601: v601(0x20) = CONST 
    0x603: v603 = ADD v601(0x20), v5fc
    0x607: v607(0x40) = CONST 
    0x609: v609 = MLOAD v607(0x40)
    0x60c: v60c = SUB v603, v609
    0x60e: RETURN v609, v60c

}

function contract_eth_value()() public {
    Begin block 0x60f
    prev=[], succ=[0x616, 0x61a]
    =================================
    0x610: v610 = CALLVALUE 
    0x611: v611 = ISZERO v610
    0x612: v612(0x61a) = CONST 
    0x615: JUMPI v612(0x61a), v611

    Begin block 0x616
    prev=[0x60f], succ=[]
    =================================
    0x616: v616(0x0) = CONST 
    0x619: REVERT v616(0x0), v616(0x0)

    Begin block 0x61a
    prev=[0x60f], succ=[0x10e7]
    =================================
    0x61b: v61b(0x622) = CONST 
    0x61e: v61e(0x10e7) = CONST 
    0x621: JUMP v61e(0x10e7)

    Begin block 0x10e7
    prev=[0x61a], succ=[0x622]
    =================================
    0x10e8: v10e8(0x3) = CONST 
    0x10ea: v10ea = SLOAD v10e8(0x3)
    0x10ec: JUMP v61b(0x622)

    Begin block 0x622
    prev=[0x10e7], succ=[]
    =================================
    0x623: v623(0x40) = CONST 
    0x625: v625 = MLOAD v623(0x40)
    0x629: MSTORE v625, v10ea
    0x62a: v62a(0x20) = CONST 
    0x62c: v62c = ADD v62a(0x20), v625
    0x630: v630(0x40) = CONST 
    0x632: v632 = MLOAD v630(0x40)
    0x635: v635 = SUB v62c, v632
    0x637: RETURN v632, v635

}

function is_verified()() public {
    Begin block 0x638
    prev=[], succ=[0x63f, 0x643]
    =================================
    0x639: v639 = CALLVALUE 
    0x63a: v63a = ISZERO v639
    0x63b: v63b(0x643) = CONST 
    0x63e: JUMPI v63b(0x643), v63a

    Begin block 0x63f
    prev=[0x638], succ=[]
    =================================
    0x63f: v63f(0x0) = CONST 
    0x642: REVERT v63f(0x0), v63f(0x0)

    Begin block 0x643
    prev=[0x638], succ=[0x10ed]
    =================================
    0x644: v644(0x64b) = CONST 
    0x647: v647(0x10ed) = CONST 
    0x64a: JUMP v647(0x10ed)

    Begin block 0x10ed
    prev=[0x643], succ=[0x64b]
    =================================
    0x10ee: v10ee(0x5) = CONST 
    0x10f0: v10f0(0x14) = CONST 
    0x10f3: v10f3 = SLOAD v10ee(0x5)
    0x10f5: v10f5(0x100) = CONST 
    0x10f8: v10f8(0x10000000000000000000000000000000000000000) = EXP v10f5(0x100), v10f0(0x14)
    0x10fa: v10fa = DIV v10f3, v10f8(0x10000000000000000000000000000000000000000)
    0x10fb: v10fb(0xff) = CONST 
    0x10fd: v10fd = AND v10fb(0xff), v10fa
    0x10ff: JUMP v644(0x64b)

    Begin block 0x64b
    prev=[0x10ed], succ=[]
    =================================
    0x64c: v64c(0x40) = CONST 
    0x64e: v64e = MLOAD v64c(0x40)
    0x651: v651 = ISZERO v10fd
    0x652: v652 = ISZERO v651
    0x653: v653 = ISZERO v652
    0x654: v654 = ISZERO v653
    0x656: MSTORE v64e, v654
    0x657: v657(0x20) = CONST 
    0x659: v659 = ADD v657(0x20), v64e
    0x65d: v65d(0x40) = CONST 
    0x65f: v65f = MLOAD v65d(0x40)
    0x662: v662 = SUB v659, v65f
    0x664: RETURN v65f, v662

}

function verify_fund()() public {
    Begin block 0x665
    prev=[], succ=[0x66d]
    =================================
    0x666: v666(0x66d) = CONST 
    0x669: v669(0x1100) = CONST 
    0x66c: CALLPRIVATE v669(0x1100), v666(0x66d)

    Begin block 0x66d
    prev=[0x665], succ=[]
    =================================
    0x66e: STOP 

}

function contract_enabled()() public {
    Begin block 0x66f
    prev=[], succ=[0x676, 0x67a]
    =================================
    0x670: v670 = CALLVALUE 
    0x671: v671 = ISZERO v670
    0x672: v672(0x67a) = CONST 
    0x675: JUMPI v672(0x67a), v671

    Begin block 0x676
    prev=[0x66f], succ=[]
    =================================
    0x676: v676(0x0) = CONST 
    0x679: REVERT v676(0x0), v676(0x0)

    Begin block 0x67a
    prev=[0x66f], succ=[0x1166]
    =================================
    0x67b: v67b(0x682) = CONST 
    0x67e: v67e(0x1166) = CONST 
    0x681: JUMP v67e(0x1166)

    Begin block 0x1166
    prev=[0x67a], succ=[0x682]
    =================================
    0x1167: v1167(0x2) = CONST 
    0x1169: v1169(0x1) = CONST 
    0x116c: v116c = SLOAD v1167(0x2)
    0x116e: v116e(0x100) = CONST 
    0x1171: v1171(0x100) = EXP v116e(0x100), v1169(0x1)
    0x1173: v1173 = DIV v116c, v1171(0x100)
    0x1174: v1174(0xff) = CONST 
    0x1176: v1176 = AND v1174(0xff), v1173
    0x1178: JUMP v67b(0x682)

    Begin block 0x682
    prev=[0x1166], succ=[]
    =================================
    0x683: v683(0x40) = CONST 
    0x685: v685 = MLOAD v683(0x40)
    0x688: v688 = ISZERO v1176
    0x689: v689 = ISZERO v688
    0x68a: v68a = ISZERO v689
    0x68b: v68b = ISZERO v68a
    0x68d: MSTORE v685, v68b
    0x68e: v68e(0x20) = CONST 
    0x690: v690 = ADD v68e(0x20), v685
    0x694: v694(0x40) = CONST 
    0x696: v696 = MLOAD v694(0x40)
    0x699: v699 = SUB v690, v696
    0x69b: RETURN v696, v699

}

function picops_is_verified(bool)() public {
    Begin block 0x69c
    prev=[], succ=[0x6a3, 0x6a7]
    =================================
    0x69d: v69d = CALLVALUE 
    0x69e: v69e = ISZERO v69d
    0x69f: v69f(0x6a7) = CONST 
    0x6a2: JUMPI v69f(0x6a7), v69e

    Begin block 0x6a3
    prev=[0x69c], succ=[]
    =================================
    0x6a3: v6a3(0x0) = CONST 
    0x6a6: REVERT v6a3(0x0), v6a3(0x0)

    Begin block 0x6a7
    prev=[0x69c], succ=[0x1179]
    =================================
    0x6a8: v6a8(0x6bf) = CONST 
    0x6ab: v6ab(0x4) = CONST 
    0x6af: v6af = CALLDATALOAD v6ab(0x4)
    0x6b0: v6b0 = ISZERO v6af
    0x6b1: v6b1 = ISZERO v6b0
    0x6b3: v6b3(0x20) = CONST 
    0x6b5: v6b5(0x24) = ADD v6b3(0x20), v6ab(0x4)
    0x6bb: v6bb(0x1179) = CONST 
    0x6be: JUMP v6bb(0x1179)

    Begin block 0x1179
    prev=[0x6a7], succ=[0x11c3, 0x11c7]
    =================================
    0x117a: v117a(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0x118f: v118f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a4: v11a4(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND v118f(0xffffffffffffffffffffffffffffffffffffffff), v117a(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x11a5: v11a5 = CALLER 
    0x11a6: v11a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11bb: v11bb = AND v11a6(0xffffffffffffffffffffffffffffffffffffffff), v11a5
    0x11bc: v11bc = EQ v11bb, v11a4(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x11bd: v11bd = ISZERO v11bc
    0x11be: v11be = ISZERO v11bd
    0x11bf: v11bf(0x11c7) = CONST 
    0x11c2: JUMPI v11bf(0x11c7), v11be

    Begin block 0x11c3
    prev=[0x1179], succ=[]
    =================================
    0x11c3: v11c3(0x0) = CONST 
    0x11c6: REVERT v11c3(0x0), v11c3(0x0)

    Begin block 0x11c7
    prev=[0x1179], succ=[0x6bf]
    =================================
    0x11c9: v11c9(0x5) = CONST 
    0x11cb: v11cb(0x14) = CONST 
    0x11cd: v11cd(0x100) = CONST 
    0x11d0: v11d0(0x10000000000000000000000000000000000000000) = EXP v11cd(0x100), v11cb(0x14)
    0x11d2: v11d2 = SLOAD v11c9(0x5)
    0x11d4: v11d4(0xff) = CONST 
    0x11d6: v11d6(0xff0000000000000000000000000000000000000000) = MUL v11d4(0xff), v11d0(0x10000000000000000000000000000000000000000)
    0x11d7: v11d7(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v11d6(0xff0000000000000000000000000000000000000000)
    0x11d8: v11d8 = AND v11d7(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v11d2
    0x11db: v11db = ISZERO v6b1
    0x11dc: v11dc = ISZERO v11db
    0x11dd: v11dd = MUL v11dc, v11d0(0x10000000000000000000000000000000000000000)
    0x11de: v11de = OR v11dd, v11d8
    0x11e0: SSTORE v11c9(0x5), v11de
    0x11e3: JUMP v6a8(0x6bf)

    Begin block 0x6bf
    prev=[0x11c7], succ=[]
    =================================
    0x6c0: STOP 

}

function set_successful_verifier(address)() public {
    Begin block 0x6c1
    prev=[], succ=[0x6c8, 0x6cc]
    =================================
    0x6c2: v6c2 = CALLVALUE 
    0x6c3: v6c3 = ISZERO v6c2
    0x6c4: v6c4(0x6cc) = CONST 
    0x6c7: JUMPI v6c4(0x6cc), v6c3

    Begin block 0x6c8
    prev=[0x6c1], succ=[]
    =================================
    0x6c8: v6c8(0x0) = CONST 
    0x6cb: REVERT v6c8(0x0), v6c8(0x0)

    Begin block 0x6cc
    prev=[0x6c1], succ=[0x11e4]
    =================================
    0x6cd: v6cd(0x6f8) = CONST 
    0x6d0: v6d0(0x4) = CONST 
    0x6d4: v6d4 = CALLDATALOAD v6d0(0x4)
    0x6d5: v6d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ea: v6ea = AND v6d5(0xffffffffffffffffffffffffffffffffffffffff), v6d4
    0x6ec: v6ec(0x20) = CONST 
    0x6ee: v6ee(0x24) = ADD v6ec(0x20), v6d0(0x4)
    0x6f4: v6f4(0x11e4) = CONST 
    0x6f7: JUMP v6f4(0x11e4)

    Begin block 0x11e4
    prev=[0x6cc], succ=[0x122e, 0x1232]
    =================================
    0x11e5: v11e5(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0x11fa: v11fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120f: v120f(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND v11fa(0xffffffffffffffffffffffffffffffffffffffff), v11e5(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x1210: v1210 = CALLER 
    0x1211: v1211(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1226: v1226 = AND v1211(0xffffffffffffffffffffffffffffffffffffffff), v1210
    0x1227: v1227 = EQ v1226, v120f(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x1228: v1228 = ISZERO v1227
    0x1229: v1229 = ISZERO v1228
    0x122a: v122a(0x1232) = CONST 
    0x122d: JUMPI v122a(0x1232), v1229

    Begin block 0x122e
    prev=[0x11e4], succ=[]
    =================================
    0x122e: v122e(0x0) = CONST 
    0x1231: REVERT v122e(0x0), v122e(0x0)

    Begin block 0x1232
    prev=[0x11e4], succ=[0x6f8]
    =================================
    0x1234: v1234(0x5) = CONST 
    0x1236: v1236(0x0) = CONST 
    0x1238: v1238(0x100) = CONST 
    0x123b: v123b(0x1) = EXP v1238(0x100), v1236(0x0)
    0x123d: v123d = SLOAD v1234(0x5)
    0x123f: v123f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1254: v1254(0xffffffffffffffffffffffffffffffffffffffff) = MUL v123f(0xffffffffffffffffffffffffffffffffffffffff), v123b(0x1)
    0x1255: v1255(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1254(0xffffffffffffffffffffffffffffffffffffffff)
    0x1256: v1256 = AND v1255(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v123d
    0x1259: v1259(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126e: v126e = AND v1259(0xffffffffffffffffffffffffffffffffffffffff), v6ea
    0x126f: v126f = MUL v126e, v123b(0x1)
    0x1270: v1270 = OR v126f, v1256
    0x1272: SSTORE v1234(0x5), v1270
    0x1275: JUMP v6cd(0x6f8)

    Begin block 0x6f8
    prev=[0x1232], succ=[]
    =================================
    0x6f9: STOP 

}

function perform_withdraw(address)() public {
    Begin block 0x6fa
    prev=[], succ=[0x701, 0x705]
    =================================
    0x6fb: v6fb = CALLVALUE 
    0x6fc: v6fc = ISZERO v6fb
    0x6fd: v6fd(0x705) = CONST 
    0x700: JUMPI v6fd(0x705), v6fc

    Begin block 0x701
    prev=[0x6fa], succ=[]
    =================================
    0x701: v701(0x0) = CONST 
    0x704: REVERT v701(0x0), v701(0x0)

    Begin block 0x705
    prev=[0x6fa], succ=[0x731]
    =================================
    0x706: v706(0x731) = CONST 
    0x709: v709(0x4) = CONST 
    0x70d: v70d = CALLDATALOAD v709(0x4)
    0x70e: v70e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x723: v723 = AND v70e(0xffffffffffffffffffffffffffffffffffffffff), v70d
    0x725: v725(0x20) = CONST 
    0x727: v727(0x24) = ADD v725(0x20), v709(0x4)
    0x72d: v72d(0x1276) = CONST 
    0x730: CALLPRIVATE v72d(0x1276), v723, v706(0x731)

    Begin block 0x731
    prev=[0x705], succ=[]
    =================================
    0x732: STOP 

}

function creator_fee()() public {
    Begin block 0x733
    prev=[], succ=[0x73a, 0x73e]
    =================================
    0x734: v734 = CALLVALUE 
    0x735: v735 = ISZERO v734
    0x736: v736(0x73e) = CONST 
    0x739: JUMPI v736(0x73e), v735

    Begin block 0x73a
    prev=[0x733], succ=[]
    =================================
    0x73a: v73a(0x0) = CONST 
    0x73d: REVERT v73a(0x0), v73a(0x0)

    Begin block 0x73e
    prev=[0x733], succ=[0x1628]
    =================================
    0x73f: v73f(0x746) = CONST 
    0x742: v742(0x1628) = CONST 
    0x745: JUMP v742(0x1628)

    Begin block 0x1628
    prev=[0x73e], succ=[0x746]
    =================================
    0x1629: v1629(0x8) = CONST 
    0x162b: v162b = SLOAD v1629(0x8)
    0x162d: JUMP v73f(0x746)

    Begin block 0x746
    prev=[0x1628], succ=[]
    =================================
    0x747: v747(0x40) = CONST 
    0x749: v749 = MLOAD v747(0x40)
    0x74d: MSTORE v749, v162b
    0x74e: v74e(0x20) = CONST 
    0x750: v750 = ADD v74e(0x20), v749
    0x754: v754(0x40) = CONST 
    0x756: v756 = MLOAD v754(0x40)
    0x759: v759 = SUB v750, v756
    0x75b: RETURN v756, v759

}

function 0x774(v774arg0, v774arg1) private {
    Begin block 0x774
    prev=[], succ=[0x79e, 0x7a2]
    =================================
    0x775: v775(0x1158e460913d00000) = CONST 
    0x77f: v77f = ADDRESS 
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x795: v795 = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v77f
    0x796: v796 = BALANCE v795
    0x797: v797 = GT v796, v775(0x1158e460913d00000)
    0x798: v798 = ISZERO v797
    0x799: v799 = ISZERO v798
    0x79a: v79a(0x7a2) = CONST 
    0x79d: JUMPI v79a(0x7a2), v799

    Begin block 0x79e
    prev=[0x774], succ=[]
    =================================
    0x79e: v79e(0x0) = CONST 
    0x7a1: REVERT v79e(0x0), v79e(0x0)

    Begin block 0x7a2
    prev=[0x774], succ=[0x7ba, 0x7be]
    =================================
    0x7a3: v7a3(0x2) = CONST 
    0x7a5: v7a5(0x0) = CONST 
    0x7a8: v7a8 = SLOAD v7a3(0x2)
    0x7aa: v7aa(0x100) = CONST 
    0x7ad: v7ad(0x1) = EXP v7aa(0x100), v7a5(0x0)
    0x7af: v7af = DIV v7a8, v7ad(0x1)
    0x7b0: v7b0(0xff) = CONST 
    0x7b2: v7b2 = AND v7b0(0xff), v7af
    0x7b3: v7b3 = ISZERO v7b2
    0x7b4: v7b4 = ISZERO v7b3
    0x7b5: v7b5 = ISZERO v7b4
    0x7b6: v7b6(0x7be) = CONST 
    0x7b9: JUMPI v7b6(0x7be), v7b5

    Begin block 0x7ba
    prev=[0x7a2], succ=[]
    =================================
    0x7ba: v7ba(0x0) = CONST 
    0x7bd: REVERT v7ba(0x0), v7ba(0x0)

    Begin block 0x7be
    prev=[0x7a2], succ=[0x807, 0x832]
    =================================
    0x7bf: v7bf(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0x7d4: v7d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e9: v7e9(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND v7d4(0xffffffffffffffffffffffffffffffffffffffff), v7bf(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x7ea: v7ea = CALLER 
    0x7eb: v7eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x800: v800 = AND v7eb(0xffffffffffffffffffffffffffffffffffffffff), v7ea
    0x801: v801 = EQ v800, v7e9(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x803: v803(0x832) = CONST 
    0x806: JUMPI v803(0x832), v801

    Begin block 0x807
    prev=[0x7be], succ=[0x832]
    =================================
    0x809: v809(0x40) = CONST 
    0x80b: v80b = MLOAD v809(0x40)
    0x80e: v80e(0x0) = CONST 
    0x810: v810(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v80e(0x0)
    0x811: v811 = AND v810(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v774arg0
    0x812: v812(0x0) = CONST 
    0x814: v814(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v812(0x0)
    0x815: v815 = AND v814(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v811
    0x817: MSTORE v80b, v815
    0x818: v818(0x20) = CONST 
    0x81a: v81a = ADD v818(0x20), v80b
    0x81e: v81e(0x40) = CONST 
    0x820: v820 = MLOAD v81e(0x40)
    0x823: v823 = SUB v81a, v820
    0x825: v825 = SHA3 v820, v823
    0x826: v826(0x0) = CONST 
    0x828: v828(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v826(0x0)
    0x829: v829 = AND v828(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v825
    0x82a: v82a(0x6) = CONST 
    0x82c: v82c = SLOAD v82a(0x6)
    0x82d: v82d(0x0) = CONST 
    0x82f: v82f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v82d(0x0)
    0x830: v830 = AND v82f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v82c
    0x831: v831 = EQ v830, v829
    0x2cb6: v2cb6(0x832) = CONST 
    0x2cd6: JUMP v2cb6(0x832)

    Begin block 0x832
    prev=[0x7be, 0x807], succ=[0x839, 0x83d]
    =================================
    0x832_0x0: v832_0 = PHI v801, v831
    0x833: v833 = ISZERO v832_0
    0x834: v834 = ISZERO v833
    0x835: v835(0x83d) = CONST 
    0x838: JUMPI v835(0x83d), v834

    Begin block 0x839
    prev=[0x832], succ=[]
    =================================
    0x839: v839(0x0) = CONST 
    0x83c: REVERT v839(0x0), v839(0x0)

    Begin block 0x83d
    prev=[0x832], succ=[0x87a, 0x87b]
    =================================
    0x83e: v83e(0x1) = CONST 
    0x840: v840(0x2) = CONST 
    0x842: v842(0x0) = CONST 
    0x844: v844(0x100) = CONST 
    0x847: v847(0x1) = EXP v844(0x100), v842(0x0)
    0x849: v849 = SLOAD v840(0x2)
    0x84b: v84b(0xff) = CONST 
    0x84d: v84d(0xff) = MUL v84b(0xff), v847(0x1)
    0x84e: v84e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v84d(0xff)
    0x84f: v84f = AND v84e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v849
    0x852: v852(0x0) = ISZERO v83e(0x1)
    0x853: v853(0x1) = ISZERO v852(0x0)
    0x854: v854(0x1) = MUL v853(0x1), v847(0x1)
    0x855: v855 = OR v854(0x1), v84f
    0x857: SSTORE v840(0x2), v855
    0x859: v859(0x64) = CONST 
    0x85b: v85b = ADDRESS 
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v85b
    0x872: v872 = BALANCE v871
    0x874: v874(0x0) = ISZERO v859(0x64)
    0x875: v875(0x1) = ISZERO v874(0x0)
    0x876: v876(0x87b) = CONST 
    0x879: JUMPI v876(0x87b), v875(0x1)

    Begin block 0x87a
    prev=[0x83d], succ=[]
    =================================
    0x87a: THROW 

    Begin block 0x87b
    prev=[0x83d], succ=[0x8f6, 0x8fa]
    =================================
    0x87c: v87c = DIV v872, v859(0x64)
    0x87d: v87d(0x8) = CONST 
    0x881: SSTORE v87d(0x8), v87c
    0x883: v883(0x8) = CONST 
    0x885: v885 = SLOAD v883(0x8)
    0x886: v886 = ADDRESS 
    0x887: v887(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89c: v89c = AND v887(0xffffffffffffffffffffffffffffffffffffffff), v886
    0x89d: v89d = BALANCE v89c
    0x89e: v89e = SUB v89d, v885
    0x89f: v89f(0x3) = CONST 
    0x8a3: SSTORE v89f(0x3), v89e
    0x8a5: v8a5(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0x8ba: v8ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cf: v8cf(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND v8ba(0xffffffffffffffffffffffffffffffffffffffff), v8a5(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0x8d0: v8d0(0x8fc) = CONST 
    0x8d3: v8d3(0x8) = CONST 
    0x8d5: v8d5 = SLOAD v8d3(0x8)
    0x8d8: v8d8 = ISZERO v8d5
    0x8d9: v8d9 = MUL v8d8, v8d0(0x8fc)
    0x8db: v8db(0x40) = CONST 
    0x8dd: v8dd = MLOAD v8db(0x40)
    0x8de: v8de(0x0) = CONST 
    0x8e0: v8e0(0x40) = CONST 
    0x8e2: v8e2 = MLOAD v8e0(0x40)
    0x8e5: v8e5 = SUB v8dd, v8e2
    0x8ea: v8ea = CALL v8d9, v8cf(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c), v8d5, v8e2, v8e5, v8e2, v8de(0x0)
    0x8f0: v8f0 = ISZERO v8ea
    0x8f1: v8f1 = ISZERO v8f0
    0x8f2: v8f2(0x8fa) = CONST 
    0x8f5: JUMPI v8f2(0x8fa), v8f1

    Begin block 0x8f6
    prev=[0x87b], succ=[]
    =================================
    0x8f6: v8f6(0x0) = CONST 
    0x8f9: REVERT v8f6(0x0), v8f6(0x0)

    Begin block 0x8fa
    prev=[0x87b], succ=[0x95a, 0x95e]
    =================================
    0x8fb: v8fb(0x4) = CONST 
    0x8fd: v8fd(0x0) = CONST 
    0x900: v900 = SLOAD v8fb(0x4)
    0x902: v902(0x100) = CONST 
    0x905: v905(0x1) = EXP v902(0x100), v8fd(0x0)
    0x907: v907 = DIV v900, v905(0x1)
    0x908: v908(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91d: v91d = AND v908(0xffffffffffffffffffffffffffffffffffffffff), v907
    0x91e: v91e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x933: v933 = AND v91e(0xffffffffffffffffffffffffffffffffffffffff), v91d
    0x934: v934(0x8fc) = CONST 
    0x937: v937(0x3) = CONST 
    0x939: v939 = SLOAD v937(0x3)
    0x93c: v93c = ISZERO v939
    0x93d: v93d = MUL v93c, v934(0x8fc)
    0x93f: v93f(0x40) = CONST 
    0x941: v941 = MLOAD v93f(0x40)
    0x942: v942(0x0) = CONST 
    0x944: v944(0x40) = CONST 
    0x946: v946 = MLOAD v944(0x40)
    0x949: v949 = SUB v941, v946
    0x94e: v94e = CALL v93d, v933, v939, v946, v949, v946, v942(0x0)
    0x954: v954 = ISZERO v94e
    0x955: v955 = ISZERO v954
    0x956: v956(0x95e) = CONST 
    0x959: JUMPI v956(0x95e), v955

    Begin block 0x95a
    prev=[0x8fa], succ=[]
    =================================
    0x95a: v95a(0x0) = CONST 
    0x95d: REVERT v95a(0x0), v95a(0x0)

    Begin block 0x95e
    prev=[0x8fa], succ=[]
    =================================
    0x960: RETURNPRIVATE v774arg1

}

function 0xa0f(va0farg0, va0farg1) private {
    Begin block 0xa0f
    prev=[], succ=[0xa5c, 0xa60]
    =================================
    0xa10: va10(0x0) = CONST 
    0xa13: va13(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = CONST 
    0xa28: va28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3d: va3d(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c) = AND va28(0xffffffffffffffffffffffffffffffffffffffff), va13(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0xa3e: va3e = CALLER 
    0xa3f: va3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa54: va54 = AND va3f(0xffffffffffffffffffffffffffffffffffffffff), va3e
    0xa55: va55 = EQ va54, va3d(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c)
    0xa56: va56 = ISZERO va55
    0xa57: va57 = ISZERO va56
    0xa58: va58(0xa60) = CONST 
    0xa5b: JUMPI va58(0xa60), va57

    Begin block 0xa5c
    prev=[0xa0f], succ=[]
    =================================
    0xa5c: va5c(0x0) = CONST 
    0xa5f: REVERT va5c(0x0), va5c(0x0)

    Begin block 0xa60
    prev=[0xa0f], succ=[0xa6d, 0xa71]
    =================================
    0xa61: va61(0x9) = CONST 
    0xa63: va63 = SLOAD va61(0x9)
    0xa64: va64 = NUMBER 
    0xa65: va65 = LT va64, va63
    0xa66: va66 = ISZERO va65
    0xa67: va67 = ISZERO va66
    0xa68: va68 = ISZERO va67
    0xa69: va69(0xa71) = CONST 
    0xa6c: JUMPI va69(0xa71), va68

    Begin block 0xa6d
    prev=[0xa60], succ=[]
    =================================
    0xa6d: va6d(0x0) = CONST 
    0xa70: REVERT va6d(0x0), va6d(0x0)

    Begin block 0xa71
    prev=[0xa60], succ=[0xb13, 0xb17]
    =================================
    0xa76: va76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8b: va8b = AND va76(0xffffffffffffffffffffffffffffffffffffffff), va0farg0
    0xa8c: va8c(0x70a08231) = CONST 
    0xa91: va91 = ADDRESS 
    0xa92: va92(0x0) = CONST 
    0xa94: va94(0x40) = CONST 
    0xa96: va96 = MLOAD va94(0x40)
    0xa97: va97(0x20) = CONST 
    0xa99: va99 = ADD va97(0x20), va96
    0xa9a: MSTORE va99, va92(0x0)
    0xa9b: va9b(0x40) = CONST 
    0xa9d: va9d = MLOAD va9b(0x40)
    0xa9f: va9f(0xffffffff) = CONST 
    0xaa4: vaa4(0x70a08231) = AND va9f(0xffffffff), va8c(0x70a08231)
    0xaa5: vaa5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xac3: vac3(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vaa5(0x100000000000000000000000000000000000000000000000000000000), vaa4(0x70a08231)
    0xac5: MSTORE va9d, vac3(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xac6: vac6(0x4) = CONST 
    0xac8: vac8 = ADD vac6(0x4), va9d
    0xacb: vacb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae0: vae0 = AND vacb(0xffffffffffffffffffffffffffffffffffffffff), va91
    0xae1: vae1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf6: vaf6 = AND vae1(0xffffffffffffffffffffffffffffffffffffffff), vae0
    0xaf8: MSTORE vac8, vaf6
    0xaf9: vaf9(0x20) = CONST 
    0xafb: vafb = ADD vaf9(0x20), vac8
    0xaff: vaff(0x20) = CONST 
    0xb01: vb01(0x40) = CONST 
    0xb03: vb03 = MLOAD vb01(0x40)
    0xb06: vb06 = SUB vafb, vb03
    0xb08: vb08(0x0) = CONST 
    0xb0c: vb0c = EXTCODESIZE va8b
    0xb0d: vb0d = ISZERO vb0c
    0xb0e: vb0e = ISZERO vb0d
    0xb0f: vb0f(0xb17) = CONST 
    0xb12: JUMPI vb0f(0xb17), vb0e

    Begin block 0xb13
    prev=[0xa71], succ=[]
    =================================
    0xb13: vb13(0x0) = CONST 
    0xb16: REVERT vb13(0x0), vb13(0x0)

    Begin block 0xb17
    prev=[0xa71], succ=[0xb24, 0xb28]
    =================================
    0xb18: vb18(0x2c6) = CONST 
    0xb1b: vb1b = GAS 
    0xb1c: vb1c = SUB vb1b, vb18(0x2c6)
    0xb1d: vb1d = CALL vb1c, va8b, vb08(0x0), vb03, vb06, vb03, vaff(0x20)
    0xb1e: vb1e = ISZERO vb1d
    0xb1f: vb1f = ISZERO vb1e
    0xb20: vb20(0xb28) = CONST 
    0xb23: JUMPI vb20(0xb28), vb1f

    Begin block 0xb24
    prev=[0xb17], succ=[]
    =================================
    0xb24: vb24(0x0) = CONST 
    0xb27: REVERT vb24(0x0), vb24(0x0)

    Begin block 0xb28
    prev=[0xb17], succ=[0xbdb, 0xbdf]
    =================================
    0xb2c: vb2c(0x40) = CONST 
    0xb2e: vb2e = MLOAD vb2c(0x40)
    0xb30: vb30 = MLOAD vb2e
    0xb36: vb36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4b: vb4b = AND vb36(0xffffffffffffffffffffffffffffffffffffffff), va0farg0
    0xb4c: vb4c(0xa9059cbb) = CONST 
    0xb51: vb51 = CALLER 
    0xb53: vb53(0x0) = CONST 
    0xb55: vb55(0x40) = CONST 
    0xb57: vb57 = MLOAD vb55(0x40)
    0xb58: vb58(0x20) = CONST 
    0xb5a: vb5a = ADD vb58(0x20), vb57
    0xb5b: MSTORE vb5a, vb53(0x0)
    0xb5c: vb5c(0x40) = CONST 
    0xb5e: vb5e = MLOAD vb5c(0x40)
    0xb60: vb60(0xffffffff) = CONST 
    0xb65: vb65(0xa9059cbb) = AND vb60(0xffffffff), vb4c(0xa9059cbb)
    0xb66: vb66(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xb84: vb84(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vb66(0x100000000000000000000000000000000000000000000000000000000), vb65(0xa9059cbb)
    0xb86: MSTORE vb5e, vb84(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xb87: vb87(0x4) = CONST 
    0xb89: vb89 = ADD vb87(0x4), vb5e
    0xb8c: vb8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba1: vba1 = AND vb8c(0xffffffffffffffffffffffffffffffffffffffff), vb51
    0xba2: vba2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb7: vbb7 = AND vba2(0xffffffffffffffffffffffffffffffffffffffff), vba1
    0xbb9: MSTORE vb89, vbb7
    0xbba: vbba(0x20) = CONST 
    0xbbc: vbbc = ADD vbba(0x20), vb89
    0xbbf: MSTORE vbbc, vb30
    0xbc0: vbc0(0x20) = CONST 
    0xbc2: vbc2 = ADD vbc0(0x20), vbbc
    0xbc7: vbc7(0x20) = CONST 
    0xbc9: vbc9(0x40) = CONST 
    0xbcb: vbcb = MLOAD vbc9(0x40)
    0xbce: vbce = SUB vbc2, vbcb
    0xbd0: vbd0(0x0) = CONST 
    0xbd4: vbd4 = EXTCODESIZE vb4b
    0xbd5: vbd5 = ISZERO vbd4
    0xbd6: vbd6 = ISZERO vbd5
    0xbd7: vbd7(0xbdf) = CONST 
    0xbda: JUMPI vbd7(0xbdf), vbd6

    Begin block 0xbdb
    prev=[0xb28], succ=[]
    =================================
    0xbdb: vbdb(0x0) = CONST 
    0xbde: REVERT vbdb(0x0), vbdb(0x0)

    Begin block 0xbdf
    prev=[0xb28], succ=[0xbec, 0xbf0]
    =================================
    0xbe0: vbe0(0x2c6) = CONST 
    0xbe3: vbe3 = GAS 
    0xbe4: vbe4 = SUB vbe3, vbe0(0x2c6)
    0xbe5: vbe5 = CALL vbe4, vb4b, vbd0(0x0), vbcb, vbce, vbcb, vbc7(0x20)
    0xbe6: vbe6 = ISZERO vbe5
    0xbe7: vbe7 = ISZERO vbe6
    0xbe8: vbe8(0xbf0) = CONST 
    0xbeb: JUMPI vbe8(0xbf0), vbe7

    Begin block 0xbec
    prev=[0xbdf], succ=[]
    =================================
    0xbec: vbec(0x0) = CONST 
    0xbef: REVERT vbec(0x0), vbec(0x0)

    Begin block 0xbf0
    prev=[0xbdf], succ=[0xc01, 0xc05]
    =================================
    0xbf4: vbf4(0x40) = CONST 
    0xbf6: vbf6 = MLOAD vbf4(0x40)
    0xbf8: vbf8 = MLOAD vbf6
    0xbfb: vbfb = ISZERO vbf8
    0xbfc: vbfc = ISZERO vbfb
    0xbfd: vbfd(0xc05) = CONST 
    0xc00: JUMPI vbfd(0xc05), vbfc

    Begin block 0xc01
    prev=[0xbf0], succ=[]
    =================================
    0xc01: vc01(0x0) = CONST 
    0xc04: REVERT vc01(0x0), vc01(0x0)

    Begin block 0xc05
    prev=[0xbf0], succ=[]
    =================================
    0xc09: RETURNPRIVATE va0farg1

}

function 0xcf8(vcf8arg0) private {
    Begin block 0xcf8
    prev=[], succ=[0xdbd, 0xdc1]
    =================================
    0xcf9: vcf9(0x0) = CONST 
    0xcfb: vcfb(0x1) = CONST 
    0xcfd: vcfd(0x0) = CONST 
    0xcff: vcff = CALLER 
    0xd00: vd00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd15: vd15 = AND vd00(0xffffffffffffffffffffffffffffffffffffffff), vcff
    0xd16: vd16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2b: vd2b = AND vd16(0xffffffffffffffffffffffffffffffffffffffff), vd15
    0xd2d: MSTORE vcfd(0x0), vd2b
    0xd2e: vd2e(0x20) = CONST 
    0xd30: vd30(0x20) = ADD vd2e(0x20), vcfd(0x0)
    0xd33: MSTORE vd30(0x20), vcfb(0x1)
    0xd34: vd34(0x20) = CONST 
    0xd36: vd36(0x40) = ADD vd34(0x20), vd30(0x20)
    0xd37: vd37(0x0) = CONST 
    0xd39: vd39 = SHA3 vd37(0x0), vd36(0x40)
    0xd3a: vd3a = SLOAD vd39
    0xd3d: vd3d(0x0) = CONST 
    0xd3f: vd3f(0x1) = CONST 
    0xd41: vd41(0x0) = CONST 
    0xd43: vd43 = CALLER 
    0xd44: vd44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd59: vd59 = AND vd44(0xffffffffffffffffffffffffffffffffffffffff), vd43
    0xd5a: vd5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6f: vd6f = AND vd5a(0xffffffffffffffffffffffffffffffffffffffff), vd59
    0xd71: MSTORE vd41(0x0), vd6f
    0xd72: vd72(0x20) = CONST 
    0xd74: vd74(0x20) = ADD vd72(0x20), vd41(0x0)
    0xd77: MSTORE vd74(0x20), vd3f(0x1)
    0xd78: vd78(0x20) = CONST 
    0xd7a: vd7a(0x40) = ADD vd78(0x20), vd74(0x20)
    0xd7b: vd7b(0x0) = CONST 
    0xd7d: vd7d = SHA3 vd7b(0x0), vd7a(0x40)
    0xd80: SSTORE vd7d, vd3d(0x0)
    0xd82: vd82 = CALLER 
    0xd83: vd83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd98: vd98 = AND vd83(0xffffffffffffffffffffffffffffffffffffffff), vd82
    0xd99: vd99(0x8fc) = CONST 
    0xd9f: vd9f = ISZERO vd3a
    0xda0: vda0 = MUL vd9f, vd99(0x8fc)
    0xda2: vda2(0x40) = CONST 
    0xda4: vda4 = MLOAD vda2(0x40)
    0xda5: vda5(0x0) = CONST 
    0xda7: vda7(0x40) = CONST 
    0xda9: vda9 = MLOAD vda7(0x40)
    0xdac: vdac = SUB vda4, vda9
    0xdb1: vdb1 = CALL vda0, vd98, vd3a, vda9, vdac, vda9, vda5(0x0)
    0xdb7: vdb7 = ISZERO vdb1
    0xdb8: vdb8 = ISZERO vdb7
    0xdb9: vdb9(0xdc1) = CONST 
    0xdbc: JUMPI vdb9(0xdc1), vdb8

    Begin block 0xdbd
    prev=[0xcf8], succ=[]
    =================================
    0xdbd: vdbd(0x0) = CONST 
    0xdc0: REVERT vdbd(0x0), vdbd(0x0)

    Begin block 0xdc1
    prev=[0xcf8], succ=[]
    =================================
    0xdc3: RETURNPRIVATE vcf8arg0

}

function 0xdfd(vdfdarg0) private {
    Begin block 0xdfd
    prev=[], succ=[0xe20, 0xe24]
    =================================
    0xdfe: vdfe(0x0) = CONST 
    0xe01: ve01 = ADDRESS 
    0xe02: ve02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe17: ve17 = AND ve02(0xffffffffffffffffffffffffffffffffffffffff), ve01
    0xe18: ve18 = BALANCE ve17
    0xe19: ve19 = GT ve18, vdfe(0x0)
    0xe1a: ve1a = ISZERO ve19
    0xe1b: ve1b = ISZERO ve1a
    0xe1c: ve1c(0xe24) = CONST 
    0xe1f: JUMPI ve1c(0xe24), ve1b

    Begin block 0xe20
    prev=[0xdfd], succ=[]
    =================================
    0xe20: ve20(0x0) = CONST 
    0xe23: REVERT ve20(0x0), ve20(0x0)

    Begin block 0xe24
    prev=[0xdfd], succ=[0xee5, 0xee9]
    =================================
    0xe25: ve25(0x0) = CONST 
    0xe28: ve28 = CALLER 
    0xe29: ve29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3e: ve3e = AND ve29(0xffffffffffffffffffffffffffffffffffffffff), ve28
    0xe3f: ve3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe54: ve54 = AND ve3f(0xffffffffffffffffffffffffffffffffffffffff), ve3e
    0xe56: MSTORE ve25(0x0), ve54
    0xe57: ve57(0x20) = CONST 
    0xe59: ve59(0x20) = ADD ve57(0x20), ve25(0x0)
    0xe5c: MSTORE ve59(0x20), ve25(0x0)
    0xe5d: ve5d(0x20) = CONST 
    0xe5f: ve5f(0x40) = ADD ve5d(0x20), ve59(0x20)
    0xe60: ve60(0x0) = CONST 
    0xe62: ve62 = SHA3 ve60(0x0), ve5f(0x40)
    0xe63: ve63 = SLOAD ve62
    0xe66: ve66(0x0) = CONST 
    0xe69: ve69(0x0) = CONST 
    0xe6b: ve6b = CALLER 
    0xe6c: ve6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe81: ve81 = AND ve6c(0xffffffffffffffffffffffffffffffffffffffff), ve6b
    0xe82: ve82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe97: ve97 = AND ve82(0xffffffffffffffffffffffffffffffffffffffff), ve81
    0xe99: MSTORE ve69(0x0), ve97
    0xe9a: ve9a(0x20) = CONST 
    0xe9c: ve9c(0x20) = ADD ve9a(0x20), ve69(0x0)
    0xe9f: MSTORE ve9c(0x20), ve66(0x0)
    0xea0: vea0(0x20) = CONST 
    0xea2: vea2(0x40) = ADD vea0(0x20), ve9c(0x20)
    0xea3: vea3(0x0) = CONST 
    0xea5: vea5 = SHA3 vea3(0x0), vea2(0x40)
    0xea8: SSTORE vea5, ve66(0x0)
    0xeaa: veaa = CALLER 
    0xeab: veab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec0: vec0 = AND veab(0xffffffffffffffffffffffffffffffffffffffff), veaa
    0xec1: vec1(0x8fc) = CONST 
    0xec7: vec7 = ISZERO ve63
    0xec8: vec8 = MUL vec7, vec1(0x8fc)
    0xeca: veca(0x40) = CONST 
    0xecc: vecc = MLOAD veca(0x40)
    0xecd: vecd(0x0) = CONST 
    0xecf: vecf(0x40) = CONST 
    0xed1: ved1 = MLOAD vecf(0x40)
    0xed4: ved4 = SUB vecc, ved1
    0xed9: ved9 = CALL vec8, vec0, ve63, ved1, ved4, ved1, vecd(0x0)
    0xedf: vedf = ISZERO ved9
    0xee0: vee0 = ISZERO vedf
    0xee1: vee1(0xee9) = CONST 
    0xee4: JUMPI vee1(0xee9), vee0

    Begin block 0xee5
    prev=[0xe24], succ=[]
    =================================
    0xee5: vee5(0x0) = CONST 
    0xee8: REVERT vee5(0x0), vee5(0x0)

    Begin block 0xee9
    prev=[0xe24], succ=[]
    =================================
    0xeeb: RETURNPRIVATE vdfdarg0

}

function 0xf18(vf18arg0, vf18arg1, vf18arg2) private {
    Begin block 0xf18
    prev=[], succ=[0xf63, 0xf67]
    =================================
    0xf19: vf19(0x0) = CONST 
    0xf1c: vf1c(0x1) = CONST 
    0xf1e: vf1e(0x0) = CONST 
    0xf20: vf20 = CALLER 
    0xf21: vf21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf36: vf36 = AND vf21(0xffffffffffffffffffffffffffffffffffffffff), vf20
    0xf37: vf37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4c: vf4c = AND vf37(0xffffffffffffffffffffffffffffffffffffffff), vf36
    0xf4e: MSTORE vf1e(0x0), vf4c
    0xf4f: vf4f(0x20) = CONST 
    0xf51: vf51(0x20) = ADD vf4f(0x20), vf1e(0x0)
    0xf54: MSTORE vf51(0x20), vf1c(0x1)
    0xf55: vf55(0x20) = CONST 
    0xf57: vf57(0x40) = ADD vf55(0x20), vf51(0x20)
    0xf58: vf58(0x0) = CONST 
    0xf5a: vf5a = SHA3 vf58(0x0), vf57(0x40)
    0xf5b: vf5b = SLOAD vf5a
    0xf5c: vf5c = GT vf5b, vf19(0x0)
    0xf5d: vf5d = ISZERO vf5c
    0xf5e: vf5e = ISZERO vf5d
    0xf5f: vf5f(0xf67) = CONST 
    0xf62: JUMPI vf5f(0xf67), vf5e

    Begin block 0xf63
    prev=[0xf18], succ=[]
    =================================
    0xf63: vf63(0x0) = CONST 
    0xf66: REVERT vf63(0x0), vf63(0x0)

    Begin block 0xf67
    prev=[0xf18], succ=[0xfb1, 0xfb5]
    =================================
    0xf69: vf69(0x1) = CONST 
    0xf6b: vf6b(0x0) = CONST 
    0xf6d: vf6d = CALLER 
    0xf6e: vf6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf83: vf83 = AND vf6e(0xffffffffffffffffffffffffffffffffffffffff), vf6d
    0xf84: vf84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf99: vf99 = AND vf84(0xffffffffffffffffffffffffffffffffffffffff), vf83
    0xf9b: MSTORE vf6b(0x0), vf99
    0xf9c: vf9c(0x20) = CONST 
    0xf9e: vf9e(0x20) = ADD vf9c(0x20), vf6b(0x0)
    0xfa1: MSTORE vf9e(0x20), vf69(0x1)
    0xfa2: vfa2(0x20) = CONST 
    0xfa4: vfa4(0x40) = ADD vfa2(0x20), vf9e(0x20)
    0xfa5: vfa5(0x0) = CONST 
    0xfa7: vfa7 = SHA3 vfa5(0x0), vfa4(0x40)
    0xfa8: vfa8 = SLOAD vfa7
    0xfa9: vfa9 = LT vfa8, vf18arg0
    0xfaa: vfaa = ISZERO vfa9
    0xfab: vfab = ISZERO vfaa
    0xfac: vfac = ISZERO vfab
    0xfad: vfad(0xfb5) = CONST 
    0xfb0: JUMPI vfad(0xfb5), vfac

    Begin block 0xfb1
    prev=[0xf67], succ=[]
    =================================
    0xfb1: vfb1(0x0) = CONST 
    0xfb4: REVERT vfb1(0x0), vfb1(0x0)

    Begin block 0xfb5
    prev=[0xf67], succ=[0x10b8, 0x10bc]
    =================================
    0xfb6: vfb6(0x1) = CONST 
    0xfb8: vfb8(0x0) = CONST 
    0xfba: vfba = CALLER 
    0xfbb: vfbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd0: vfd0 = AND vfbb(0xffffffffffffffffffffffffffffffffffffffff), vfba
    0xfd1: vfd1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe6: vfe6 = AND vfd1(0xffffffffffffffffffffffffffffffffffffffff), vfd0
    0xfe8: MSTORE vfb8(0x0), vfe6
    0xfe9: vfe9(0x20) = CONST 
    0xfeb: vfeb(0x20) = ADD vfe9(0x20), vfb8(0x0)
    0xfee: MSTORE vfeb(0x20), vfb6(0x1)
    0xfef: vfef(0x20) = CONST 
    0xff1: vff1(0x40) = ADD vfef(0x20), vfeb(0x20)
    0xff2: vff2(0x0) = CONST 
    0xff4: vff4 = SHA3 vff2(0x0), vff1(0x40)
    0xff5: vff5 = SLOAD vff4
    0xff9: vff9(0x1) = CONST 
    0xffb: vffb(0x0) = CONST 
    0xffd: vffd = CALLER 
    0xffe: vffe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1013: v1013 = AND vffe(0xffffffffffffffffffffffffffffffffffffffff), vffd
    0x1014: v1014(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1029: v1029 = AND v1014(0xffffffffffffffffffffffffffffffffffffffff), v1013
    0x102b: MSTORE vffb(0x0), v1029
    0x102c: v102c(0x20) = CONST 
    0x102e: v102e(0x20) = ADD v102c(0x20), vffb(0x0)
    0x1031: MSTORE v102e(0x20), vff9(0x1)
    0x1032: v1032(0x20) = CONST 
    0x1034: v1034(0x40) = ADD v1032(0x20), v102e(0x20)
    0x1035: v1035(0x0) = CONST 
    0x1037: v1037 = SHA3 v1035(0x0), v1034(0x40)
    0x1038: v1038 = SLOAD v1037
    0x1039: v1039 = SUB v1038, vf18arg0
    0x103a: v103a(0x1) = CONST 
    0x103c: v103c(0x0) = CONST 
    0x103e: v103e = CALLER 
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1054: v1054 = AND v103f(0xffffffffffffffffffffffffffffffffffffffff), v103e
    0x1055: v1055(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x106a: v106a = AND v1055(0xffffffffffffffffffffffffffffffffffffffff), v1054
    0x106c: MSTORE v103c(0x0), v106a
    0x106d: v106d(0x20) = CONST 
    0x106f: v106f(0x20) = ADD v106d(0x20), v103c(0x0)
    0x1072: MSTORE v106f(0x20), v103a(0x1)
    0x1073: v1073(0x20) = CONST 
    0x1075: v1075(0x40) = ADD v1073(0x20), v106f(0x20)
    0x1076: v1076(0x0) = CONST 
    0x1078: v1078 = SHA3 v1076(0x0), v1075(0x40)
    0x107b: SSTORE v1078, v1039
    0x107e: v107e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1093: v1093 = AND v107e(0xffffffffffffffffffffffffffffffffffffffff), vf18arg1
    0x1094: v1094(0x8fc) = CONST 
    0x109a: v109a = ISZERO vf18arg0
    0x109b: v109b = MUL v109a, v1094(0x8fc)
    0x109d: v109d(0x40) = CONST 
    0x109f: v109f = MLOAD v109d(0x40)
    0x10a0: v10a0(0x0) = CONST 
    0x10a2: v10a2(0x40) = CONST 
    0x10a4: v10a4 = MLOAD v10a2(0x40)
    0x10a7: v10a7 = SUB v109f, v10a4
    0x10ac: v10ac = CALL v109b, v1093, vf18arg0, v10a4, v10a7, v10a4, v10a0(0x0)
    0x10b2: v10b2 = ISZERO v10ac
    0x10b3: v10b3 = ISZERO v10b2
    0x10b4: v10b4(0x10bc) = CONST 
    0x10b7: JUMPI v10b4(0x10bc), v10b3

    Begin block 0x10b8
    prev=[0xfb5], succ=[]
    =================================
    0x10b8: v10b8(0x0) = CONST 
    0x10bb: REVERT v10b8(0x0), v10b8(0x0)

    Begin block 0x10bc
    prev=[0xfb5], succ=[]
    =================================
    0x10c0: RETURNPRIVATE vf18arg2

}

