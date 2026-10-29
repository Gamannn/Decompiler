// ---- Gigahorse recovered facts ----
// Contract: b04_contract_196
// Public functions (24):
//   balances(address)  [0x27e235e3]
//   bought_tokens()  [0x6360fc3f]
//   buy_the_tokens()  [0x28b8e9cf]
//   contract_enabled()  [0xea083b86]
//   contract_eth_value()  [0xc42bb1e4]
//   creator()  [0x2d05d3f]
//   drain_block()  [0xcb43e079]
//   enable_deposits(bool)  [0x263c493a]
//   fallback()  [0x00000000]
//   max_raised_amount()  [0xdd9e7b1b]
//   min_required_amount()  [0x2a2fbd4b]
//   perform_withdraw(address)  [0xfcfdbc23]
//   picops_block()  [0x24361cec]
//   picops_enabled()  [0x52f62195]
//   picops_identity(address,uint256)  [0xc5787fa3]
//   picops_is_enabled()  [0x8dc07e46]
//   picops_user()  [0x9250b080]
//   picops_withdraw_excess()  [0xf739ba2f]
//   pool_drain(address)  [0x2d48bcec]
//   refund_me()  [0x81702c34]
//   sale()  [0x6ad1fe02]
//   set_block(uint256)  [0x8a9f8a43]
//   set_sale_address(address)  [0xf2bee03d]
//   set_successful_verifier(address)  [0xf3c7e538]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x1_0_0]
//   slot 0x1, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x1_1_1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x7, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x7_20_20]
// Access-guarded functions (5):
//   enable_deposits(bool) guarded by CONSTANT_0x5777c72fb022ddf1185d3e2c7bb858862c134080
//   picops_is_enabled() guarded by CONSTANT_0x5777c72fb022ddf1185d3e2c7bb858862c134080
//   set_block(uint256) guarded by CONSTANT_0x5777c72fb022ddf1185d3e2c7bb858862c134080
//   set_sale_address(address) guarded by CONSTANT_0x5777c72fb022ddf1185d3e2c7bb858862c134080
//   set_successful_verifier(address) guarded by CONSTANT_0x5777c72fb022ddf1185d3e2c7bb858862c134080
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x145b0]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x55b0: v55b0(0x145b0) = CONST 
    0x55d0: JUMPI v55b0(0x145b0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x14fb0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0x5fb0: v5fb0(0x14fb0) = CONST 
    0x5fd0: JUMPI v5fb0(0x14fb0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x159b0]
    =================================
    0x42: v42(0x24361cec) = CONST 
    0x47: v47 = EQ v42(0x24361cec), v35
    0x69b0: v69b0(0x159b0) = CONST 
    0x69d0: JUMPI v69b0(0x159b0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x163b0]
    =================================
    0x4d: v4d(0x263c493a) = CONST 
    0x52: v52 = EQ v4d(0x263c493a), v35
    0x73b0: v73b0(0x163b0) = CONST 
    0x73d0: JUMPI v73b0(0x163b0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x16db0]
    =================================
    0x58: v58(0x27e235e3) = CONST 
    0x5d: v5d = EQ v58(0x27e235e3), v35
    0x7db0: v7db0(0x16db0) = CONST 
    0x7dd0: JUMPI v7db0(0x16db0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x177b0]
    =================================
    0x63: v63(0x28b8e9cf) = CONST 
    0x68: v68 = EQ v63(0x28b8e9cf), v35
    0x87b0: v87b0(0x177b0) = CONST 
    0x87d0: JUMPI v87b0(0x177b0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x181b0]
    =================================
    0x6e: v6e(0x2a2fbd4b) = CONST 
    0x73: v73 = EQ v6e(0x2a2fbd4b), v35
    0x91b0: v91b0(0x181b0) = CONST 
    0x91d0: JUMPI v91b0(0x181b0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x18bb0]
    =================================
    0x79: v79(0x2d48bcec) = CONST 
    0x7e: v7e = EQ v79(0x2d48bcec), v35
    0x9bb0: v9bb0(0x18bb0) = CONST 
    0x9bd0: JUMPI v9bb0(0x18bb0), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x195b0]
    =================================
    0x84: v84(0x52f62195) = CONST 
    0x89: v89 = EQ v84(0x52f62195), v35
    0xa5b0: va5b0(0x195b0) = CONST 
    0xa5d0: JUMPI va5b0(0x195b0), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x19fb0]
    =================================
    0x8f: v8f(0x6360fc3f) = CONST 
    0x94: v94 = EQ v8f(0x6360fc3f), v35
    0xafb0: vafb0(0x19fb0) = CONST 
    0xafd0: JUMPI vafb0(0x19fb0), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1a9b0]
    =================================
    0x9a: v9a(0x6ad1fe02) = CONST 
    0x9f: v9f = EQ v9a(0x6ad1fe02), v35
    0xb9b0: vb9b0(0x1a9b0) = CONST 
    0xb9d0: JUMPI vb9b0(0x1a9b0), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1b3b0]
    =================================
    0xa5: va5(0x81702c34) = CONST 
    0xaa: vaa = EQ va5(0x81702c34), v35
    0xc3b0: vc3b0(0x1b3b0) = CONST 
    0xc3d0: JUMPI vc3b0(0x1b3b0), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x1bdb0]
    =================================
    0xb0: vb0(0x8a9f8a43) = CONST 
    0xb5: vb5 = EQ vb0(0x8a9f8a43), v35
    0xcdb0: vcdb0(0x1bdb0) = CONST 
    0xcdd0: JUMPI vcdb0(0x1bdb0), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x1c7b0]
    =================================
    0xbb: vbb(0x8dc07e46) = CONST 
    0xc0: vc0 = EQ vbb(0x8dc07e46), v35
    0xd7b0: vd7b0(0x1c7b0) = CONST 
    0xd7d0: JUMPI vd7b0(0x1c7b0), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x1d1b0]
    =================================
    0xc6: vc6(0x9250b080) = CONST 
    0xcb: vcb = EQ vc6(0x9250b080), v35
    0xe1b0: ve1b0(0x1d1b0) = CONST 
    0xe1d0: JUMPI ve1b0(0x1d1b0), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x1dbb0]
    =================================
    0xd1: vd1(0xc42bb1e4) = CONST 
    0xd6: vd6 = EQ vd1(0xc42bb1e4), v35
    0xebb0: vebb0(0x1dbb0) = CONST 
    0xebd0: JUMPI vebb0(0x1dbb0), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x1e5b0]
    =================================
    0xdc: vdc(0xc5787fa3) = CONST 
    0xe1: ve1 = EQ vdc(0xc5787fa3), v35
    0xf5b0: vf5b0(0x1e5b0) = CONST 
    0xf5d0: JUMPI vf5b0(0x1e5b0), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x1efb0]
    =================================
    0xe7: ve7(0xcb43e079) = CONST 
    0xec: vec = EQ ve7(0xcb43e079), v35
    0xffb0: vffb0(0x1efb0) = CONST 
    0xffd0: JUMPI vffb0(0x1efb0), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x1f9b0]
    =================================
    0xf2: vf2(0xdd9e7b1b) = CONST 
    0xf7: vf7 = EQ vf2(0xdd9e7b1b), v35
    0x109b0: v109b0(0x1f9b0) = CONST 
    0x109d0: JUMPI v109b0(0x1f9b0), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x203b0]
    =================================
    0xfd: vfd(0xea083b86) = CONST 
    0x102: v102 = EQ vfd(0xea083b86), v35
    0x113b0: v113b0(0x203b0) = CONST 
    0x113d0: JUMPI v113b0(0x203b0), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x20db0]
    =================================
    0x108: v108(0xf2bee03d) = CONST 
    0x10d: v10d = EQ v108(0xf2bee03d), v35
    0x11db0: v11db0(0x20db0) = CONST 
    0x11dd0: JUMPI v11db0(0x20db0), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x217b0]
    =================================
    0x113: v113(0xf3c7e538) = CONST 
    0x118: v118 = EQ v113(0xf3c7e538), v35
    0x127b0: v127b0(0x217b0) = CONST 
    0x127d0: JUMPI v127b0(0x217b0), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x221b0]
    =================================
    0x11e: v11e(0xf739ba2f) = CONST 
    0x123: v123 = EQ v11e(0xf739ba2f), v35
    0x131b0: v131b0(0x221b0) = CONST 
    0x131d0: JUMPI v131b0(0x221b0), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x145b0, 0x22bb0]
    =================================
    0x129: v129(0xfcfdbc23) = CONST 
    0x12e: v12e = EQ v129(0xfcfdbc23), v35
    0x13bb0: v13bb0(0x22bb0) = CONST 
    0x13bd0: JUMPI v13bb0(0x22bb0), v12e

    Begin block 0x145b0
    prev=[0x0, 0x128], succ=[]
    =================================
    0x145d0: v145d0(0x133) = CONST 
    0x145f0: CALLPRIVATE v145d0(0x133)

    Begin block 0x22bb0
    prev=[0x128], succ=[]
    =================================
    0x22bd0: v22bd0(0x664) = CONST 
    0x22bf0: CALLPRIVATE v22bd0(0x664)

    Begin block 0x221b0
    prev=[0x11d], succ=[]
    =================================
    0x221d0: v221d0(0x64f) = CONST 
    0x221f0: CALLPRIVATE v221d0(0x64f)

    Begin block 0x217b0
    prev=[0x112], succ=[]
    =================================
    0x217d0: v217d0(0x616) = CONST 
    0x217f0: CALLPRIVATE v217d0(0x616)

    Begin block 0x20db0
    prev=[0x107], succ=[]
    =================================
    0x20dd0: v20dd0(0x5dd) = CONST 
    0x20df0: CALLPRIVATE v20dd0(0x5dd)

    Begin block 0x203b0
    prev=[0xfc], succ=[]
    =================================
    0x203d0: v203d0(0x5b0) = CONST 
    0x203f0: CALLPRIVATE v203d0(0x5b0)

    Begin block 0x1f9b0
    prev=[0xf1], succ=[]
    =================================
    0x1f9d0: v1f9d0(0x587) = CONST 
    0x1f9f0: CALLPRIVATE v1f9d0(0x587)

    Begin block 0x1efb0
    prev=[0xe6], succ=[]
    =================================
    0x1efd0: v1efd0(0x55e) = CONST 
    0x1eff0: CALLPRIVATE v1efd0(0x55e)

    Begin block 0x1e5b0
    prev=[0xdb], succ=[]
    =================================
    0x1e5d0: v1e5d0(0x51c) = CONST 
    0x1e5f0: CALLPRIVATE v1e5d0(0x51c)

    Begin block 0x1dbb0
    prev=[0xd0], succ=[]
    =================================
    0x1dbd0: v1dbd0(0x4f3) = CONST 
    0x1dbf0: CALLPRIVATE v1dbd0(0x4f3)

    Begin block 0x1d1b0
    prev=[0xc5], succ=[]
    =================================
    0x1d1d0: v1d1d0(0x49e) = CONST 
    0x1d1f0: CALLPRIVATE v1d1d0(0x49e)

    Begin block 0x1c7b0
    prev=[0xba], succ=[]
    =================================
    0x1c7d0: v1c7d0(0x489) = CONST 
    0x1c7f0: CALLPRIVATE v1c7d0(0x489)

    Begin block 0x1bdb0
    prev=[0xaf], succ=[]
    =================================
    0x1bdd0: v1bdd0(0x466) = CONST 
    0x1bdf0: CALLPRIVATE v1bdd0(0x466)

    Begin block 0x1b3b0
    prev=[0xa4], succ=[]
    =================================
    0x1b3d0: v1b3d0(0x451) = CONST 
    0x1b3f0: CALLPRIVATE v1b3d0(0x451)

    Begin block 0x1a9b0
    prev=[0x99], succ=[]
    =================================
    0x1a9d0: v1a9d0(0x3fc) = CONST 
    0x1a9f0: CALLPRIVATE v1a9d0(0x3fc)

    Begin block 0x19fb0
    prev=[0x8e], succ=[]
    =================================
    0x19fd0: v19fd0(0x3cf) = CONST 
    0x19ff0: CALLPRIVATE v19fd0(0x3cf)

    Begin block 0x195b0
    prev=[0x83], succ=[]
    =================================
    0x195d0: v195d0(0x3a2) = CONST 
    0x195f0: CALLPRIVATE v195d0(0x3a2)

    Begin block 0x18bb0
    prev=[0x78], succ=[]
    =================================
    0x18bd0: v18bd0(0x369) = CONST 
    0x18bf0: CALLPRIVATE v18bd0(0x369)

    Begin block 0x181b0
    prev=[0x6d], succ=[]
    =================================
    0x181d0: v181d0(0x340) = CONST 
    0x181f0: CALLPRIVATE v181d0(0x340)

    Begin block 0x177b0
    prev=[0x62], succ=[]
    =================================
    0x177d0: v177d0(0x32b) = CONST 
    0x177f0: CALLPRIVATE v177d0(0x32b)

    Begin block 0x16db0
    prev=[0x57], succ=[]
    =================================
    0x16dd0: v16dd0(0x2de) = CONST 
    0x16df0: CALLPRIVATE v16dd0(0x2de)

    Begin block 0x163b0
    prev=[0x4c], succ=[]
    =================================
    0x163d0: v163d0(0x2b9) = CONST 
    0x163f0: CALLPRIVATE v163d0(0x2b9)

    Begin block 0x159b0
    prev=[0x41], succ=[]
    =================================
    0x159d0: v159d0(0x290) = CONST 
    0x159f0: CALLPRIVATE v159d0(0x290)

    Begin block 0x14fb0
    prev=[0xd], succ=[]
    =================================
    0x14fd0: v14fd0(0x23b) = CONST 
    0x14ff0: CALLPRIVATE v14fd0(0x23b)

}

function 0x107f(v107farg0, v107farg1) private {
    Begin block 0x107f
    prev=[], succ=[0x109c, 0x10a0]
    =================================
    0x1080: v1080(0x0) = CONST 
    0x1083: v1083(0x0) = CONST 
    0x1086: v1086(0x1) = CONST 
    0x1088: v1088(0x0) = CONST 
    0x108b: v108b = SLOAD v1086(0x1)
    0x108d: v108d(0x100) = CONST 
    0x1090: v1090(0x1) = EXP v108d(0x100), v1088(0x0)
    0x1092: v1092 = DIV v108b, v1090(0x1)
    0x1093: v1093(0xff) = CONST 
    0x1095: v1095 = AND v1093(0xff), v1092
    0x1096: v1096 = ISZERO v1095
    0x1097: v1097 = ISZERO v1096
    0x1098: v1098(0x10a0) = CONST 
    0x109b: JUMPI v1098(0x10a0), v1097

    Begin block 0x109c
    prev=[0x107f], succ=[]
    =================================
    0x109c: v109c(0x0) = CONST 
    0x109f: REVERT v109c(0x0), v109c(0x0)

    Begin block 0x10a0
    prev=[0x107f], succ=[0x1142, 0x1146]
    =================================
    0x10a5: v10a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ba: v10ba = AND v10a5(0xffffffffffffffffffffffffffffffffffffffff), v107farg0
    0x10bb: v10bb(0x70a08231) = CONST 
    0x10c0: v10c0 = ADDRESS 
    0x10c1: v10c1(0x0) = CONST 
    0x10c3: v10c3(0x40) = CONST 
    0x10c5: v10c5 = MLOAD v10c3(0x40)
    0x10c6: v10c6(0x20) = CONST 
    0x10c8: v10c8 = ADD v10c6(0x20), v10c5
    0x10c9: MSTORE v10c8, v10c1(0x0)
    0x10ca: v10ca(0x40) = CONST 
    0x10cc: v10cc = MLOAD v10ca(0x40)
    0x10ce: v10ce(0xffffffff) = CONST 
    0x10d3: v10d3(0x70a08231) = AND v10ce(0xffffffff), v10bb(0x70a08231)
    0x10d4: v10d4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x10f2: v10f2(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v10d4(0x100000000000000000000000000000000000000000000000000000000), v10d3(0x70a08231)
    0x10f4: MSTORE v10cc, v10f2(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x10f5: v10f5(0x4) = CONST 
    0x10f7: v10f7 = ADD v10f5(0x4), v10cc
    0x10fa: v10fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110f: v110f = AND v10fa(0xffffffffffffffffffffffffffffffffffffffff), v10c0
    0x1110: v1110(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1125: v1125 = AND v1110(0xffffffffffffffffffffffffffffffffffffffff), v110f
    0x1127: MSTORE v10f7, v1125
    0x1128: v1128(0x20) = CONST 
    0x112a: v112a = ADD v1128(0x20), v10f7
    0x112e: v112e(0x20) = CONST 
    0x1130: v1130(0x40) = CONST 
    0x1132: v1132 = MLOAD v1130(0x40)
    0x1135: v1135 = SUB v112a, v1132
    0x1137: v1137(0x0) = CONST 
    0x113b: v113b = EXTCODESIZE v10ba
    0x113c: v113c = ISZERO v113b
    0x113d: v113d = ISZERO v113c
    0x113e: v113e(0x1146) = CONST 
    0x1141: JUMPI v113e(0x1146), v113d

    Begin block 0x1142
    prev=[0x10a0], succ=[]
    =================================
    0x1142: v1142(0x0) = CONST 
    0x1145: REVERT v1142(0x0), v1142(0x0)

    Begin block 0x1146
    prev=[0x10a0], succ=[0x1153, 0x1157]
    =================================
    0x1147: v1147(0x2c6) = CONST 
    0x114a: v114a = GAS 
    0x114b: v114b = SUB v114a, v1147(0x2c6)
    0x114c: v114c = CALL v114b, v10ba, v1137(0x0), v1132, v1135, v1132, v112e(0x20)
    0x114d: v114d = ISZERO v114c
    0x114e: v114e = ISZERO v114d
    0x114f: v114f(0x1157) = CONST 
    0x1152: JUMPI v114f(0x1157), v114e

    Begin block 0x1153
    prev=[0x1146], succ=[]
    =================================
    0x1153: v1153(0x0) = CONST 
    0x1156: REVERT v1153(0x0), v1153(0x0)

    Begin block 0x1157
    prev=[0x1146], succ=[0x116f, 0x1173]
    =================================
    0x115b: v115b(0x40) = CONST 
    0x115d: v115d = MLOAD v115b(0x40)
    0x115f: v115f = MLOAD v115d
    0x1164: v1164(0x0) = CONST 
    0x1167: v1167 = EQ v115f, v1164(0x0)
    0x1168: v1168 = ISZERO v1167
    0x1169: v1169 = ISZERO v1168
    0x116a: v116a = ISZERO v1169
    0x116b: v116b(0x1173) = CONST 
    0x116e: JUMPI v116b(0x1173), v116a

    Begin block 0x116f
    prev=[0x1157], succ=[]
    =================================
    0x116f: v116f(0x0) = CONST 
    0x1172: REVERT v116f(0x0), v116f(0x0)

    Begin block 0x1173
    prev=[0x1157], succ=[0x11bf, 0x11c0]
    =================================
    0x1174: v1174(0x2) = CONST 
    0x1176: v1176 = SLOAD v1174(0x2)
    0x1178: v1178(0x0) = CONST 
    0x117b: v117b = CALLER 
    0x117c: v117c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1191: v1191 = AND v117c(0xffffffffffffffffffffffffffffffffffffffff), v117b
    0x1192: v1192(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a7: v11a7 = AND v1192(0xffffffffffffffffffffffffffffffffffffffff), v1191
    0x11a9: MSTORE v1178(0x0), v11a7
    0x11aa: v11aa(0x20) = CONST 
    0x11ac: v11ac(0x20) = ADD v11aa(0x20), v1178(0x0)
    0x11af: MSTORE v11ac(0x20), v1178(0x0)
    0x11b0: v11b0(0x20) = CONST 
    0x11b2: v11b2(0x40) = ADD v11b0(0x20), v11ac(0x20)
    0x11b3: v11b3(0x0) = CONST 
    0x11b5: v11b5 = SHA3 v11b3(0x0), v11b2(0x40)
    0x11b6: v11b6 = SLOAD v11b5
    0x11b7: v11b7 = MUL v11b6, v115f
    0x11b9: v11b9 = ISZERO v1176
    0x11ba: v11ba = ISZERO v11b9
    0x11bb: v11bb(0x11c0) = CONST 
    0x11be: JUMPI v11bb(0x11c0), v11ba

    Begin block 0x11bf
    prev=[0x1173], succ=[]
    =================================
    0x11bf: THROW 

    Begin block 0x11c0
    prev=[0x1173], succ=[0x1260, 0x1261]
    =================================
    0x11c1: v11c1 = DIV v11b7, v1176
    0x11c4: v11c4(0x0) = CONST 
    0x11c7: v11c7 = CALLER 
    0x11c8: v11c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11dd: v11dd = AND v11c8(0xffffffffffffffffffffffffffffffffffffffff), v11c7
    0x11de: v11de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f3: v11f3 = AND v11de(0xffffffffffffffffffffffffffffffffffffffff), v11dd
    0x11f5: MSTORE v11c4(0x0), v11f3
    0x11f6: v11f6(0x20) = CONST 
    0x11f8: v11f8(0x20) = ADD v11f6(0x20), v11c4(0x0)
    0x11fb: MSTORE v11f8(0x20), v11c4(0x0)
    0x11fc: v11fc(0x20) = CONST 
    0x11fe: v11fe(0x40) = ADD v11fc(0x20), v11f8(0x20)
    0x11ff: v11ff(0x0) = CONST 
    0x1201: v1201 = SHA3 v11ff(0x0), v11fe(0x40)
    0x1202: v1202 = SLOAD v1201
    0x1203: v1203(0x2) = CONST 
    0x1205: v1205(0x0) = CONST 
    0x1209: v1209 = SLOAD v1203(0x2)
    0x120a: v120a = SUB v1209, v1202
    0x1210: SSTORE v1203(0x2), v120a
    0x1212: v1212(0x0) = CONST 
    0x1215: v1215(0x0) = CONST 
    0x1217: v1217 = CALLER 
    0x1218: v1218(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122d: v122d = AND v1218(0xffffffffffffffffffffffffffffffffffffffff), v1217
    0x122e: v122e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1243: v1243 = AND v122e(0xffffffffffffffffffffffffffffffffffffffff), v122d
    0x1245: MSTORE v1215(0x0), v1243
    0x1246: v1246(0x20) = CONST 
    0x1248: v1248(0x20) = ADD v1246(0x20), v1215(0x0)
    0x124b: MSTORE v1248(0x20), v1212(0x0)
    0x124c: v124c(0x20) = CONST 
    0x124e: v124e(0x40) = ADD v124c(0x20), v1248(0x20)
    0x124f: v124f(0x0) = CONST 
    0x1251: v1251 = SHA3 v124f(0x0), v124e(0x40)
    0x1254: SSTORE v1251, v1212(0x0)
    0x1256: v1256(0x64) = CONST 
    0x125a: v125a(0x0) = ISZERO v1256(0x64)
    0x125b: v125b(0x1) = ISZERO v125a(0x0)
    0x125c: v125c(0x1261) = CONST 
    0x125f: JUMPI v125c(0x1261), v125b(0x1)

    Begin block 0x1260
    prev=[0x11c0], succ=[]
    =================================
    0x1260: THROW 

    Begin block 0x1261
    prev=[0x11c0], succ=[0x1310, 0x1314]
    =================================
    0x1262: v1262 = DIV v11c1, v1256(0x64)
    0x1266: v1266(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127b: v127b = AND v1266(0xffffffffffffffffffffffffffffffffffffffff), v107farg0
    0x127c: v127c(0xa9059cbb) = CONST 
    0x1281: v1281 = CALLER 
    0x1282: v1282(0x2) = CONST 
    0x1285: v1285 = MUL v1262, v1282(0x2)
    0x1287: v1287 = SUB v11c1, v1285
    0x1288: v1288(0x0) = CONST 
    0x128a: v128a(0x40) = CONST 
    0x128c: v128c = MLOAD v128a(0x40)
    0x128d: v128d(0x20) = CONST 
    0x128f: v128f = ADD v128d(0x20), v128c
    0x1290: MSTORE v128f, v1288(0x0)
    0x1291: v1291(0x40) = CONST 
    0x1293: v1293 = MLOAD v1291(0x40)
    0x1295: v1295(0xffffffff) = CONST 
    0x129a: v129a(0xa9059cbb) = AND v1295(0xffffffff), v127c(0xa9059cbb)
    0x129b: v129b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x12b9: v12b9(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v129b(0x100000000000000000000000000000000000000000000000000000000), v129a(0xa9059cbb)
    0x12bb: MSTORE v1293, v12b9(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x12bc: v12bc(0x4) = CONST 
    0x12be: v12be = ADD v12bc(0x4), v1293
    0x12c1: v12c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d6: v12d6 = AND v12c1(0xffffffffffffffffffffffffffffffffffffffff), v1281
    0x12d7: v12d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ec: v12ec = AND v12d7(0xffffffffffffffffffffffffffffffffffffffff), v12d6
    0x12ee: MSTORE v12be, v12ec
    0x12ef: v12ef(0x20) = CONST 
    0x12f1: v12f1 = ADD v12ef(0x20), v12be
    0x12f4: MSTORE v12f1, v1287
    0x12f5: v12f5(0x20) = CONST 
    0x12f7: v12f7 = ADD v12f5(0x20), v12f1
    0x12fc: v12fc(0x20) = CONST 
    0x12fe: v12fe(0x40) = CONST 
    0x1300: v1300 = MLOAD v12fe(0x40)
    0x1303: v1303 = SUB v12f7, v1300
    0x1305: v1305(0x0) = CONST 
    0x1309: v1309 = EXTCODESIZE v127b
    0x130a: v130a = ISZERO v1309
    0x130b: v130b = ISZERO v130a
    0x130c: v130c(0x1314) = CONST 
    0x130f: JUMPI v130c(0x1314), v130b

    Begin block 0x1310
    prev=[0x1261], succ=[]
    =================================
    0x1310: v1310(0x0) = CONST 
    0x1313: REVERT v1310(0x0), v1310(0x0)

    Begin block 0x1314
    prev=[0x1261], succ=[0x1321, 0x1325]
    =================================
    0x1315: v1315(0x2c6) = CONST 
    0x1318: v1318 = GAS 
    0x1319: v1319 = SUB v1318, v1315(0x2c6)
    0x131a: v131a = CALL v1319, v127b, v1305(0x0), v1300, v1303, v1300, v12fc(0x20)
    0x131b: v131b = ISZERO v131a
    0x131c: v131c = ISZERO v131b
    0x131d: v131d(0x1325) = CONST 
    0x1320: JUMPI v131d(0x1325), v131c

    Begin block 0x1321
    prev=[0x1314], succ=[]
    =================================
    0x1321: v1321(0x0) = CONST 
    0x1324: REVERT v1321(0x0), v1321(0x0)

    Begin block 0x1325
    prev=[0x1314], succ=[0x1336, 0x133a]
    =================================
    0x1329: v1329(0x40) = CONST 
    0x132b: v132b = MLOAD v1329(0x40)
    0x132d: v132d = MLOAD v132b
    0x1330: v1330 = ISZERO v132d
    0x1331: v1331 = ISZERO v1330
    0x1332: v1332(0x133a) = CONST 
    0x1335: JUMPI v1332(0x133a), v1331

    Begin block 0x1336
    prev=[0x1325], succ=[]
    =================================
    0x1336: v1336(0x0) = CONST 
    0x1339: REVERT v1336(0x0), v1336(0x0)

    Begin block 0x133a
    prev=[0x1325], succ=[0x13f5, 0x13f9]
    =================================
    0x133c: v133c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1351: v1351 = AND v133c(0xffffffffffffffffffffffffffffffffffffffff), v107farg0
    0x1352: v1352(0xa9059cbb) = CONST 
    0x1357: v1357(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0x136d: v136d(0x0) = CONST 
    0x136f: v136f(0x40) = CONST 
    0x1371: v1371 = MLOAD v136f(0x40)
    0x1372: v1372(0x20) = CONST 
    0x1374: v1374 = ADD v1372(0x20), v1371
    0x1375: MSTORE v1374, v136d(0x0)
    0x1376: v1376(0x40) = CONST 
    0x1378: v1378 = MLOAD v1376(0x40)
    0x137a: v137a(0xffffffff) = CONST 
    0x137f: v137f(0xa9059cbb) = AND v137a(0xffffffff), v1352(0xa9059cbb)
    0x1380: v1380(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x139e: v139e(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1380(0x100000000000000000000000000000000000000000000000000000000), v137f(0xa9059cbb)
    0x13a0: MSTORE v1378, v139e(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x13a1: v13a1(0x4) = CONST 
    0x13a3: v13a3 = ADD v13a1(0x4), v1378
    0x13a6: v13a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13bb: v13bb(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND v13a6(0xffffffffffffffffffffffffffffffffffffffff), v1357(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x13bc: v13bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d1: v13d1(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND v13bc(0xffffffffffffffffffffffffffffffffffffffff), v13bb(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x13d3: MSTORE v13a3, v13d1(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x13d4: v13d4(0x20) = CONST 
    0x13d6: v13d6 = ADD v13d4(0x20), v13a3
    0x13d9: MSTORE v13d6, v1262
    0x13da: v13da(0x20) = CONST 
    0x13dc: v13dc = ADD v13da(0x20), v13d6
    0x13e1: v13e1(0x20) = CONST 
    0x13e3: v13e3(0x40) = CONST 
    0x13e5: v13e5 = MLOAD v13e3(0x40)
    0x13e8: v13e8 = SUB v13dc, v13e5
    0x13ea: v13ea(0x0) = CONST 
    0x13ee: v13ee = EXTCODESIZE v1351
    0x13ef: v13ef = ISZERO v13ee
    0x13f0: v13f0 = ISZERO v13ef
    0x13f1: v13f1(0x13f9) = CONST 
    0x13f4: JUMPI v13f1(0x13f9), v13f0

    Begin block 0x13f5
    prev=[0x133a], succ=[]
    =================================
    0x13f5: v13f5(0x0) = CONST 
    0x13f8: REVERT v13f5(0x0), v13f5(0x0)

    Begin block 0x13f9
    prev=[0x133a], succ=[0x1406, 0x140a]
    =================================
    0x13fa: v13fa(0x2c6) = CONST 
    0x13fd: v13fd = GAS 
    0x13fe: v13fe = SUB v13fd, v13fa(0x2c6)
    0x13ff: v13ff = CALL v13fe, v1351, v13ea(0x0), v13e5, v13e8, v13e5, v13e1(0x20)
    0x1400: v1400 = ISZERO v13ff
    0x1401: v1401 = ISZERO v1400
    0x1402: v1402(0x140a) = CONST 
    0x1405: JUMPI v1402(0x140a), v1401

    Begin block 0x1406
    prev=[0x13f9], succ=[]
    =================================
    0x1406: v1406(0x0) = CONST 
    0x1409: REVERT v1406(0x0), v1406(0x0)

    Begin block 0x140a
    prev=[0x13f9], succ=[0x141b, 0x141f]
    =================================
    0x140e: v140e(0x40) = CONST 
    0x1410: v1410 = MLOAD v140e(0x40)
    0x1412: v1412 = MLOAD v1410
    0x1415: v1415 = ISZERO v1412
    0x1416: v1416 = ISZERO v1415
    0x1417: v1417(0x141f) = CONST 
    0x141a: JUMPI v1417(0x141f), v1416

    Begin block 0x141b
    prev=[0x140a], succ=[]
    =================================
    0x141b: v141b(0x0) = CONST 
    0x141e: REVERT v141b(0x0), v141b(0x0)

    Begin block 0x141f
    prev=[0x140a], succ=[0x14e8, 0x14ec]
    =================================
    0x1421: v1421(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1436: v1436 = AND v1421(0xffffffffffffffffffffffffffffffffffffffff), v107farg0
    0x1437: v1437(0xa9059cbb) = CONST 
    0x143c: v143c(0x7) = CONST 
    0x143e: v143e(0x0) = CONST 
    0x1441: v1441 = SLOAD v143c(0x7)
    0x1443: v1443(0x100) = CONST 
    0x1446: v1446(0x1) = EXP v1443(0x100), v143e(0x0)
    0x1448: v1448 = DIV v1441, v1446(0x1)
    0x1449: v1449(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145e: v145e = AND v1449(0xffffffffffffffffffffffffffffffffffffffff), v1448
    0x1460: v1460(0x0) = CONST 
    0x1462: v1462(0x40) = CONST 
    0x1464: v1464 = MLOAD v1462(0x40)
    0x1465: v1465(0x20) = CONST 
    0x1467: v1467 = ADD v1465(0x20), v1464
    0x1468: MSTORE v1467, v1460(0x0)
    0x1469: v1469(0x40) = CONST 
    0x146b: v146b = MLOAD v1469(0x40)
    0x146d: v146d(0xffffffff) = CONST 
    0x1472: v1472(0xa9059cbb) = AND v146d(0xffffffff), v1437(0xa9059cbb)
    0x1473: v1473(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1491: v1491(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1473(0x100000000000000000000000000000000000000000000000000000000), v1472(0xa9059cbb)
    0x1493: MSTORE v146b, v1491(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1494: v1494(0x4) = CONST 
    0x1496: v1496 = ADD v1494(0x4), v146b
    0x1499: v1499(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ae: v14ae = AND v1499(0xffffffffffffffffffffffffffffffffffffffff), v145e
    0x14af: v14af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c4: v14c4 = AND v14af(0xffffffffffffffffffffffffffffffffffffffff), v14ae
    0x14c6: MSTORE v1496, v14c4
    0x14c7: v14c7(0x20) = CONST 
    0x14c9: v14c9 = ADD v14c7(0x20), v1496
    0x14cc: MSTORE v14c9, v1262
    0x14cd: v14cd(0x20) = CONST 
    0x14cf: v14cf = ADD v14cd(0x20), v14c9
    0x14d4: v14d4(0x20) = CONST 
    0x14d6: v14d6(0x40) = CONST 
    0x14d8: v14d8 = MLOAD v14d6(0x40)
    0x14db: v14db = SUB v14cf, v14d8
    0x14dd: v14dd(0x0) = CONST 
    0x14e1: v14e1 = EXTCODESIZE v1436
    0x14e2: v14e2 = ISZERO v14e1
    0x14e3: v14e3 = ISZERO v14e2
    0x14e4: v14e4(0x14ec) = CONST 
    0x14e7: JUMPI v14e4(0x14ec), v14e3

    Begin block 0x14e8
    prev=[0x141f], succ=[]
    =================================
    0x14e8: v14e8(0x0) = CONST 
    0x14eb: REVERT v14e8(0x0), v14e8(0x0)

    Begin block 0x14ec
    prev=[0x141f], succ=[0x14f9, 0x14fd]
    =================================
    0x14ed: v14ed(0x2c6) = CONST 
    0x14f0: v14f0 = GAS 
    0x14f1: v14f1 = SUB v14f0, v14ed(0x2c6)
    0x14f2: v14f2 = CALL v14f1, v1436, v14dd(0x0), v14d8, v14db, v14d8, v14d4(0x20)
    0x14f3: v14f3 = ISZERO v14f2
    0x14f4: v14f4 = ISZERO v14f3
    0x14f5: v14f5(0x14fd) = CONST 
    0x14f8: JUMPI v14f5(0x14fd), v14f4

    Begin block 0x14f9
    prev=[0x14ec], succ=[]
    =================================
    0x14f9: v14f9(0x0) = CONST 
    0x14fc: REVERT v14f9(0x0), v14f9(0x0)

    Begin block 0x14fd
    prev=[0x14ec], succ=[0x150e, 0x1512]
    =================================
    0x1501: v1501(0x40) = CONST 
    0x1503: v1503 = MLOAD v1501(0x40)
    0x1505: v1505 = MLOAD v1503
    0x1508: v1508 = ISZERO v1505
    0x1509: v1509 = ISZERO v1508
    0x150a: v150a(0x1512) = CONST 
    0x150d: JUMPI v150a(0x1512), v1509

    Begin block 0x150e
    prev=[0x14fd], succ=[]
    =================================
    0x150e: v150e(0x0) = CONST 
    0x1511: REVERT v150e(0x0), v150e(0x0)

    Begin block 0x1512
    prev=[0x14fd], succ=[]
    =================================
    0x1518: RETURNPRIVATE v107farg1

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[0x14b, 0x14f]
    =================================
    0x134: v134(0x1) = CONST 
    0x136: v136(0x0) = CONST 
    0x139: v139 = SLOAD v134(0x1)
    0x13b: v13b(0x100) = CONST 
    0x13e: v13e(0x1) = EXP v13b(0x100), v136(0x0)
    0x140: v140 = DIV v139, v13e(0x1)
    0x141: v141(0xff) = CONST 
    0x143: v143 = AND v141(0xff), v140
    0x144: v144 = ISZERO v143
    0x145: v145 = ISZERO v144
    0x146: v146 = ISZERO v145
    0x147: v147(0x14f) = CONST 
    0x14a: JUMPI v147(0x14f), v146

    Begin block 0x14b
    prev=[0x133], succ=[]
    =================================
    0x14b: v14b(0x0) = CONST 
    0x14e: REVERT v14b(0x0), v14b(0x0)

    Begin block 0x14f
    prev=[0x133], succ=[0x165, 0x1c5]
    =================================
    0x150: v150(0x1) = CONST 
    0x154: v154 = SLOAD v150(0x1)
    0x156: v156(0x100) = CONST 
    0x159: v159(0x100) = EXP v156(0x100), v150(0x1)
    0x15b: v15b = DIV v154, v159(0x100)
    0x15c: v15c(0xff) = CONST 
    0x15e: v15e = AND v15c(0xff), v15b
    0x15f: v15f = ISZERO v15e
    0x160: v160 = ISZERO v15f
    0x161: v161(0x1c5) = CONST 
    0x164: JUMPI v161(0x1c5), v160

    Begin block 0x165
    prev=[0x14f], succ=[0x174, 0x178]
    =================================
    0x165: v165(0x78) = CONST 
    0x167: v167(0x6) = CONST 
    0x169: v169 = SLOAD v167(0x6)
    0x16a: v16a = ADD v169, v165(0x78)
    0x16b: v16b = NUMBER 
    0x16c: v16c = LT v16b, v16a
    0x16d: v16d = ISZERO v16c
    0x16e: v16e = ISZERO v16d
    0x16f: v16f = ISZERO v16e
    0x170: v170(0x178) = CONST 
    0x173: JUMPI v170(0x178), v16f

    Begin block 0x174
    prev=[0x165], succ=[]
    =================================
    0x174: v174(0x0) = CONST 
    0x177: REVERT v174(0x0), v174(0x0)

    Begin block 0x178
    prev=[0x165], succ=[0x239]
    =================================
    0x179: v179 = CALLER 
    0x17a: v17a(0x7) = CONST 
    0x17c: v17c(0x0) = CONST 
    0x17e: v17e(0x100) = CONST 
    0x181: v181(0x1) = EXP v17e(0x100), v17c(0x0)
    0x183: v183 = SLOAD v17a(0x7)
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a: v19a(0xffffffffffffffffffffffffffffffffffffffff) = MUL v185(0xffffffffffffffffffffffffffffffffffffffff), v181(0x1)
    0x19b: v19b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v19a(0xffffffffffffffffffffffffffffffffffffffff)
    0x19c: v19c = AND v19b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v183
    0x19f: v19f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b4: v1b4 = AND v19f(0xffffffffffffffffffffffffffffffffffffffff), v179
    0x1b5: v1b5 = MUL v1b4, v181(0x1)
    0x1b6: v1b6 = OR v1b5, v19c
    0x1b8: SSTORE v17a(0x7), v1b6
    0x1ba: v1ba = NUMBER 
    0x1bb: v1bb(0x6) = CONST 
    0x1bf: SSTORE v1bb(0x6), v1ba
    0x1c1: v1c1(0x239) = CONST 
    0x1c4: JUMP v1c1(0x239)

    Begin block 0x239
    prev=[0x178, 0x1ec], succ=[]
    =================================
    0x23a: STOP 

    Begin block 0x1c5
    prev=[0x14f], succ=[0x1e8, 0x1ec]
    =================================
    0x1c6: v1c6(0x3) = CONST 
    0x1c8: v1c8 = SLOAD v1c6(0x3)
    0x1c9: v1c9 = ADDRESS 
    0x1ca: v1ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1df: v1df = AND v1ca(0xffffffffffffffffffffffffffffffffffffffff), v1c9
    0x1e0: v1e0 = BALANCE v1df
    0x1e1: v1e1 = LT v1e0, v1c8
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3 = ISZERO v1e2
    0x1e4: v1e4(0x1ec) = CONST 
    0x1e7: JUMPI v1e4(0x1ec), v1e3

    Begin block 0x1e8
    prev=[0x1c5], succ=[]
    =================================
    0x1e8: v1e8(0x0) = CONST 
    0x1eb: REVERT v1e8(0x0), v1e8(0x0)

    Begin block 0x1ec
    prev=[0x1c5], succ=[0x239]
    =================================
    0x1ed: v1ed = CALLVALUE 
    0x1ee: v1ee(0x0) = CONST 
    0x1f1: v1f1 = CALLER 
    0x1f2: v1f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x207: v207 = AND v1f2(0xffffffffffffffffffffffffffffffffffffffff), v1f1
    0x208: v208(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21d: v21d = AND v208(0xffffffffffffffffffffffffffffffffffffffff), v207
    0x21f: MSTORE v1ee(0x0), v21d
    0x220: v220(0x20) = CONST 
    0x222: v222(0x20) = ADD v220(0x20), v1ee(0x0)
    0x225: MSTORE v222(0x20), v1ee(0x0)
    0x226: v226(0x20) = CONST 
    0x228: v228(0x40) = ADD v226(0x20), v222(0x20)
    0x229: v229(0x0) = CONST 
    0x22b: v22b = SHA3 v229(0x0), v228(0x40)
    0x22c: v22c(0x0) = CONST 
    0x230: v230 = SLOAD v22b
    0x231: v231 = ADD v230, v1ed
    0x237: SSTORE v22b, v231
    0x2aa8: v2aa8(0x239) = CONST 
    0x2ac8: JUMP v2aa8(0x239)

}

function creator()() public {
    Begin block 0x23b
    prev=[], succ=[0x242, 0x246]
    =================================
    0x23c: v23c = CALLVALUE 
    0x23d: v23d = ISZERO v23c
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x23b], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x23b], succ=[0x69d]
    =================================
    0x247: v247(0x24e) = CONST 
    0x24a: v24a(0x69d) = CONST 
    0x24d: JUMP v24a(0x69d)

    Begin block 0x69d
    prev=[0x246], succ=[0x24e]
    =================================
    0x69e: v69e(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0x6b4: JUMP v247(0x24e)

    Begin block 0x24e
    prev=[0x69d], succ=[]
    =================================
    0x24f: v24f(0x40) = CONST 
    0x251: v251 = MLOAD v24f(0x40)
    0x254: v254(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x269: v269 = AND v254(0xffffffffffffffffffffffffffffffffffffffff), v69e(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x26a: v26a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27f: v27f = AND v26a(0xffffffffffffffffffffffffffffffffffffffff), v269
    0x281: MSTORE v251, v27f
    0x282: v282(0x20) = CONST 
    0x284: v284 = ADD v282(0x20), v251
    0x288: v288(0x40) = CONST 
    0x28a: v28a = MLOAD v288(0x40)
    0x28d: v28d = SUB v284, v28a
    0x28f: RETURN v28a, v28d

}

function picops_block()() public {
    Begin block 0x290
    prev=[], succ=[0x297, 0x29b]
    =================================
    0x291: v291 = CALLVALUE 
    0x292: v292 = ISZERO v291
    0x293: v293(0x29b) = CONST 
    0x296: JUMPI v293(0x29b), v292

    Begin block 0x297
    prev=[0x290], succ=[]
    =================================
    0x297: v297(0x0) = CONST 
    0x29a: REVERT v297(0x0), v297(0x0)

    Begin block 0x29b
    prev=[0x290], succ=[0x6b5]
    =================================
    0x29c: v29c(0x2a3) = CONST 
    0x29f: v29f(0x6b5) = CONST 
    0x2a2: JUMP v29f(0x6b5)

    Begin block 0x6b5
    prev=[0x29b], succ=[0x2a3]
    =================================
    0x6b6: v6b6(0x6) = CONST 
    0x6b8: v6b8 = SLOAD v6b6(0x6)
    0x6ba: JUMP v29c(0x2a3)

    Begin block 0x2a3
    prev=[0x6b5], succ=[]
    =================================
    0x2a4: v2a4(0x40) = CONST 
    0x2a6: v2a6 = MLOAD v2a4(0x40)
    0x2aa: MSTORE v2a6, v6b8
    0x2ab: v2ab(0x20) = CONST 
    0x2ad: v2ad = ADD v2ab(0x20), v2a6
    0x2b1: v2b1(0x40) = CONST 
    0x2b3: v2b3 = MLOAD v2b1(0x40)
    0x2b6: v2b6 = SUB v2ad, v2b3
    0x2b8: RETURN v2b3, v2b6

}

function enable_deposits(bool)() public {
    Begin block 0x2b9
    prev=[], succ=[0x2c0, 0x2c4]
    =================================
    0x2ba: v2ba = CALLVALUE 
    0x2bb: v2bb = ISZERO v2ba
    0x2bc: v2bc(0x2c4) = CONST 
    0x2bf: JUMPI v2bc(0x2c4), v2bb

    Begin block 0x2c0
    prev=[0x2b9], succ=[]
    =================================
    0x2c0: v2c0(0x0) = CONST 
    0x2c3: REVERT v2c0(0x0), v2c0(0x0)

    Begin block 0x2c4
    prev=[0x2b9], succ=[0x6bb]
    =================================
    0x2c5: v2c5(0x2dc) = CONST 
    0x2c8: v2c8(0x4) = CONST 
    0x2cc: v2cc = CALLDATALOAD v2c8(0x4)
    0x2cd: v2cd = ISZERO v2cc
    0x2ce: v2ce = ISZERO v2cd
    0x2d0: v2d0(0x20) = CONST 
    0x2d2: v2d2(0x24) = ADD v2d0(0x20), v2c8(0x4)
    0x2d8: v2d8(0x6bb) = CONST 
    0x2db: JUMP v2d8(0x6bb)

    Begin block 0x6bb
    prev=[0x2c4], succ=[0x705, 0x709]
    =================================
    0x6bc: v6bc(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0x6d1: v6d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e6: v6e6(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND v6d1(0xffffffffffffffffffffffffffffffffffffffff), v6bc(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x6e7: v6e7 = CALLER 
    0x6e8: v6e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fd: v6fd = AND v6e8(0xffffffffffffffffffffffffffffffffffffffff), v6e7
    0x6fe: v6fe = EQ v6fd, v6e6(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x6ff: v6ff = ISZERO v6fe
    0x700: v700 = ISZERO v6ff
    0x701: v701(0x709) = CONST 
    0x704: JUMPI v701(0x709), v700

    Begin block 0x705
    prev=[0x6bb], succ=[]
    =================================
    0x705: v705(0x0) = CONST 
    0x708: REVERT v705(0x0), v705(0x0)

    Begin block 0x709
    prev=[0x6bb], succ=[0x74d, 0x751]
    =================================
    0x70a: v70a(0x0) = CONST 
    0x70c: v70c(0x4) = CONST 
    0x70e: v70e(0x0) = CONST 
    0x711: v711 = SLOAD v70c(0x4)
    0x713: v713(0x100) = CONST 
    0x716: v716(0x1) = EXP v713(0x100), v70e(0x0)
    0x718: v718 = DIV v711, v716(0x1)
    0x719: v719(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72e: v72e = AND v719(0xffffffffffffffffffffffffffffffffffffffff), v718
    0x72f: v72f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x744: v744 = AND v72f(0xffffffffffffffffffffffffffffffffffffffff), v72e
    0x745: v745 = EQ v744, v70a(0x0)
    0x746: v746 = ISZERO v745
    0x747: v747 = ISZERO v746
    0x748: v748 = ISZERO v747
    0x749: v749(0x751) = CONST 
    0x74c: JUMPI v749(0x751), v748

    Begin block 0x74d
    prev=[0x709], succ=[]
    =================================
    0x74d: v74d(0x0) = CONST 
    0x750: REVERT v74d(0x0), v74d(0x0)

    Begin block 0x751
    prev=[0x709], succ=[0x75f, 0x763]
    =================================
    0x752: v752(0x0) = CONST 
    0x754: v754(0x5) = CONST 
    0x756: v756 = SLOAD v754(0x5)
    0x757: v757 = EQ v756, v752(0x0)
    0x758: v758 = ISZERO v757
    0x759: v759 = ISZERO v758
    0x75a: v75a = ISZERO v759
    0x75b: v75b(0x763) = CONST 
    0x75e: JUMPI v75b(0x763), v75a

    Begin block 0x75f
    prev=[0x751], succ=[]
    =================================
    0x75f: v75f(0x0) = CONST 
    0x762: REVERT v75f(0x0), v75f(0x0)

    Begin block 0x763
    prev=[0x751], succ=[0x77a, 0x77e]
    =================================
    0x764: v764(0x7) = CONST 
    0x766: v766(0x14) = CONST 
    0x769: v769 = SLOAD v764(0x7)
    0x76b: v76b(0x100) = CONST 
    0x76e: v76e(0x10000000000000000000000000000000000000000) = EXP v76b(0x100), v766(0x14)
    0x770: v770 = DIV v769, v76e(0x10000000000000000000000000000000000000000)
    0x771: v771(0xff) = CONST 
    0x773: v773 = AND v771(0xff), v770
    0x774: v774 = ISZERO v773
    0x775: v775 = ISZERO v774
    0x776: v776(0x77e) = CONST 
    0x779: JUMPI v776(0x77e), v775

    Begin block 0x77a
    prev=[0x763], succ=[]
    =================================
    0x77a: v77a(0x0) = CONST 
    0x77d: REVERT v77a(0x0), v77a(0x0)

    Begin block 0x77e
    prev=[0x763], succ=[0x2dc]
    =================================
    0x780: v780(0x1) = CONST 
    0x783: v783(0x100) = CONST 
    0x786: v786(0x100) = EXP v783(0x100), v780(0x1)
    0x788: v788 = SLOAD v780(0x1)
    0x78a: v78a(0xff) = CONST 
    0x78c: v78c(0xff00) = MUL v78a(0xff), v786(0x100)
    0x78d: v78d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v78c(0xff00)
    0x78e: v78e = AND v78d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v788
    0x791: v791 = ISZERO v2ce
    0x792: v792 = ISZERO v791
    0x793: v793 = MUL v792, v786(0x100)
    0x794: v794 = OR v793, v78e
    0x796: SSTORE v780(0x1), v794
    0x799: JUMP v2c5(0x2dc)

    Begin block 0x2dc
    prev=[0x77e], succ=[]
    =================================
    0x2dd: STOP 

}

function balances(address)() public {
    Begin block 0x2de
    prev=[], succ=[0x2e5, 0x2e9]
    =================================
    0x2df: v2df = CALLVALUE 
    0x2e0: v2e0 = ISZERO v2df
    0x2e1: v2e1(0x2e9) = CONST 
    0x2e4: JUMPI v2e1(0x2e9), v2e0

    Begin block 0x2e5
    prev=[0x2de], succ=[]
    =================================
    0x2e5: v2e5(0x0) = CONST 
    0x2e8: REVERT v2e5(0x0), v2e5(0x0)

    Begin block 0x2e9
    prev=[0x2de], succ=[0x79a]
    =================================
    0x2ea: v2ea(0x315) = CONST 
    0x2ed: v2ed(0x4) = CONST 
    0x2f1: v2f1 = CALLDATALOAD v2ed(0x4)
    0x2f2: v2f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x307: v307 = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v2f1
    0x309: v309(0x20) = CONST 
    0x30b: v30b(0x24) = ADD v309(0x20), v2ed(0x4)
    0x311: v311(0x79a) = CONST 
    0x314: JUMP v311(0x79a)

    Begin block 0x79a
    prev=[0x2e9], succ=[0x315]
    =================================
    0x79b: v79b(0x0) = CONST 
    0x79d: v79d(0x20) = CONST 
    0x79f: MSTORE v79d(0x20), v79b(0x0)
    0x7a1: v7a1(0x0) = CONST 
    0x7a3: MSTORE v7a1(0x0), v307
    0x7a4: v7a4(0x40) = CONST 
    0x7a6: v7a6(0x0) = CONST 
    0x7a8: v7a8 = SHA3 v7a6(0x0), v7a4(0x40)
    0x7a9: v7a9(0x0) = CONST 
    0x7af: v7af = SLOAD v7a8
    0x7b1: JUMP v2ea(0x315)

    Begin block 0x315
    prev=[0x79a], succ=[]
    =================================
    0x316: v316(0x40) = CONST 
    0x318: v318 = MLOAD v316(0x40)
    0x31c: MSTORE v318, v7af
    0x31d: v31d(0x20) = CONST 
    0x31f: v31f = ADD v31d(0x20), v318
    0x323: v323(0x40) = CONST 
    0x325: v325 = MLOAD v323(0x40)
    0x328: v328 = SUB v31f, v325
    0x32a: RETURN v325, v328

}

function buy_the_tokens()() public {
    Begin block 0x32b
    prev=[], succ=[0x332, 0x336]
    =================================
    0x32c: v32c = CALLVALUE 
    0x32d: v32d = ISZERO v32c
    0x32e: v32e(0x336) = CONST 
    0x331: JUMPI v32e(0x336), v32d

    Begin block 0x332
    prev=[0x32b], succ=[]
    =================================
    0x332: v332(0x0) = CONST 
    0x335: REVERT v332(0x0), v332(0x0)

    Begin block 0x336
    prev=[0x32b], succ=[0x33e]
    =================================
    0x337: v337(0x33e) = CONST 
    0x33a: v33a(0x7b2) = CONST 
    0x33d: CALLPRIVATE v33a(0x7b2), v337(0x33e)

    Begin block 0x33e
    prev=[0x336], succ=[]
    =================================
    0x33f: STOP 

}

function min_required_amount()() public {
    Begin block 0x340
    prev=[], succ=[0x347, 0x34b]
    =================================
    0x341: v341 = CALLVALUE 
    0x342: v342 = ISZERO v341
    0x343: v343(0x34b) = CONST 
    0x346: JUMPI v343(0x34b), v342

    Begin block 0x347
    prev=[0x340], succ=[]
    =================================
    0x347: v347(0x0) = CONST 
    0x34a: REVERT v347(0x0), v347(0x0)

    Begin block 0x34b
    prev=[0x340], succ=[0x89a]
    =================================
    0x34c: v34c(0x353) = CONST 
    0x34f: v34f(0x89a) = CONST 
    0x352: JUMP v34f(0x89a)

    Begin block 0x89a
    prev=[0x34b], succ=[0x353]
    =================================
    0x89b: v89b(0x1158e460913d00000) = CONST 
    0x8a6: JUMP v34c(0x353)

    Begin block 0x353
    prev=[0x89a], succ=[]
    =================================
    0x354: v354(0x40) = CONST 
    0x356: v356 = MLOAD v354(0x40)
    0x35a: MSTORE v356, v89b(0x1158e460913d00000)
    0x35b: v35b(0x20) = CONST 
    0x35d: v35d = ADD v35b(0x20), v356
    0x361: v361(0x40) = CONST 
    0x363: v363 = MLOAD v361(0x40)
    0x366: v366 = SUB v35d, v363
    0x368: RETURN v363, v366

}

function pool_drain(address)() public {
    Begin block 0x369
    prev=[], succ=[0x370, 0x374]
    =================================
    0x36a: v36a = CALLVALUE 
    0x36b: v36b = ISZERO v36a
    0x36c: v36c(0x374) = CONST 
    0x36f: JUMPI v36c(0x374), v36b

    Begin block 0x370
    prev=[0x369], succ=[]
    =================================
    0x370: v370(0x0) = CONST 
    0x373: REVERT v370(0x0), v370(0x0)

    Begin block 0x374
    prev=[0x369], succ=[0x3a0]
    =================================
    0x375: v375(0x3a0) = CONST 
    0x378: v378(0x4) = CONST 
    0x37c: v37c = CALLDATALOAD v378(0x4)
    0x37d: v37d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x392: v392 = AND v37d(0xffffffffffffffffffffffffffffffffffffffff), v37c
    0x394: v394(0x20) = CONST 
    0x396: v396(0x24) = ADD v394(0x20), v378(0x4)
    0x39c: v39c(0x8a7) = CONST 
    0x39f: CALLPRIVATE v39c(0x8a7), v392, v375(0x3a0)

    Begin block 0x3a0
    prev=[0x374], succ=[]
    =================================
    0x3a1: STOP 

}

function picops_enabled()() public {
    Begin block 0x3a2
    prev=[], succ=[0x3a9, 0x3ad]
    =================================
    0x3a3: v3a3 = CALLVALUE 
    0x3a4: v3a4 = ISZERO v3a3
    0x3a5: v3a5(0x3ad) = CONST 
    0x3a8: JUMPI v3a5(0x3ad), v3a4

    Begin block 0x3a9
    prev=[0x3a2], succ=[]
    =================================
    0x3a9: v3a9(0x0) = CONST 
    0x3ac: REVERT v3a9(0x0), v3a9(0x0)

    Begin block 0x3ad
    prev=[0x3a2], succ=[0xabd]
    =================================
    0x3ae: v3ae(0x3b5) = CONST 
    0x3b1: v3b1(0xabd) = CONST 
    0x3b4: JUMP v3b1(0xabd)

    Begin block 0xabd
    prev=[0x3ad], succ=[0x3b5]
    =================================
    0xabe: vabe(0x7) = CONST 
    0xac0: vac0(0x14) = CONST 
    0xac3: vac3 = SLOAD vabe(0x7)
    0xac5: vac5(0x100) = CONST 
    0xac8: vac8(0x10000000000000000000000000000000000000000) = EXP vac5(0x100), vac0(0x14)
    0xaca: vaca = DIV vac3, vac8(0x10000000000000000000000000000000000000000)
    0xacb: vacb(0xff) = CONST 
    0xacd: vacd = AND vacb(0xff), vaca
    0xacf: JUMP v3ae(0x3b5)

    Begin block 0x3b5
    prev=[0xabd], succ=[]
    =================================
    0x3b6: v3b6(0x40) = CONST 
    0x3b8: v3b8 = MLOAD v3b6(0x40)
    0x3bb: v3bb = ISZERO vacd
    0x3bc: v3bc = ISZERO v3bb
    0x3bd: v3bd = ISZERO v3bc
    0x3be: v3be = ISZERO v3bd
    0x3c0: MSTORE v3b8, v3be
    0x3c1: v3c1(0x20) = CONST 
    0x3c3: v3c3 = ADD v3c1(0x20), v3b8
    0x3c7: v3c7(0x40) = CONST 
    0x3c9: v3c9 = MLOAD v3c7(0x40)
    0x3cc: v3cc = SUB v3c3, v3c9
    0x3ce: RETURN v3c9, v3cc

}

function bought_tokens()() public {
    Begin block 0x3cf
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3d0: v3d0 = CALLVALUE 
    0x3d1: v3d1 = ISZERO v3d0
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3cf], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3cf], succ=[0xad0]
    =================================
    0x3db: v3db(0x3e2) = CONST 
    0x3de: v3de(0xad0) = CONST 
    0x3e1: JUMP v3de(0xad0)

    Begin block 0xad0
    prev=[0x3da], succ=[0x3e2]
    =================================
    0xad1: vad1(0x1) = CONST 
    0xad3: vad3(0x0) = CONST 
    0xad6: vad6 = SLOAD vad1(0x1)
    0xad8: vad8(0x100) = CONST 
    0xadb: vadb(0x1) = EXP vad8(0x100), vad3(0x0)
    0xadd: vadd = DIV vad6, vadb(0x1)
    0xade: vade(0xff) = CONST 
    0xae0: vae0 = AND vade(0xff), vadd
    0xae2: JUMP v3db(0x3e2)

    Begin block 0x3e2
    prev=[0xad0], succ=[]
    =================================
    0x3e3: v3e3(0x40) = CONST 
    0x3e5: v3e5 = MLOAD v3e3(0x40)
    0x3e8: v3e8 = ISZERO vae0
    0x3e9: v3e9 = ISZERO v3e8
    0x3ea: v3ea = ISZERO v3e9
    0x3eb: v3eb = ISZERO v3ea
    0x3ed: MSTORE v3e5, v3eb
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: v3f0 = ADD v3ee(0x20), v3e5
    0x3f4: v3f4(0x40) = CONST 
    0x3f6: v3f6 = MLOAD v3f4(0x40)
    0x3f9: v3f9 = SUB v3f0, v3f6
    0x3fb: RETURN v3f6, v3f9

}

function sale()() public {
    Begin block 0x3fc
    prev=[], succ=[0x403, 0x407]
    =================================
    0x3fd: v3fd = CALLVALUE 
    0x3fe: v3fe = ISZERO v3fd
    0x3ff: v3ff(0x407) = CONST 
    0x402: JUMPI v3ff(0x407), v3fe

    Begin block 0x403
    prev=[0x3fc], succ=[]
    =================================
    0x403: v403(0x0) = CONST 
    0x406: REVERT v403(0x0), v403(0x0)

    Begin block 0x407
    prev=[0x3fc], succ=[0xae3]
    =================================
    0x408: v408(0x40f) = CONST 
    0x40b: v40b(0xae3) = CONST 
    0x40e: JUMP v40b(0xae3)

    Begin block 0xae3
    prev=[0x407], succ=[0x40f]
    =================================
    0xae4: vae4(0x4) = CONST 
    0xae6: vae6(0x0) = CONST 
    0xae9: vae9 = SLOAD vae4(0x4)
    0xaeb: vaeb(0x100) = CONST 
    0xaee: vaee(0x1) = EXP vaeb(0x100), vae6(0x0)
    0xaf0: vaf0 = DIV vae9, vaee(0x1)
    0xaf1: vaf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb06: vb06 = AND vaf1(0xffffffffffffffffffffffffffffffffffffffff), vaf0
    0xb08: JUMP v408(0x40f)

    Begin block 0x40f
    prev=[0xae3], succ=[]
    =================================
    0x410: v410(0x40) = CONST 
    0x412: v412 = MLOAD v410(0x40)
    0x415: v415(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42a: v42a = AND v415(0xffffffffffffffffffffffffffffffffffffffff), vb06
    0x42b: v42b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x440: v440 = AND v42b(0xffffffffffffffffffffffffffffffffffffffff), v42a
    0x442: MSTORE v412, v440
    0x443: v443(0x20) = CONST 
    0x445: v445 = ADD v443(0x20), v412
    0x449: v449(0x40) = CONST 
    0x44b: v44b = MLOAD v449(0x40)
    0x44e: v44e = SUB v445, v44b
    0x450: RETURN v44b, v44e

}

function refund_me()() public {
    Begin block 0x451
    prev=[], succ=[0x458, 0x45c]
    =================================
    0x452: v452 = CALLVALUE 
    0x453: v453 = ISZERO v452
    0x454: v454(0x45c) = CONST 
    0x457: JUMPI v454(0x45c), v453

    Begin block 0x458
    prev=[0x451], succ=[]
    =================================
    0x458: v458(0x0) = CONST 
    0x45b: REVERT v458(0x0), v458(0x0)

    Begin block 0x45c
    prev=[0x451], succ=[0x464]
    =================================
    0x45d: v45d(0x464) = CONST 
    0x460: v460(0xb09) = CONST 
    0x463: CALLPRIVATE v460(0xb09), v45d(0x464)

    Begin block 0x464
    prev=[0x45c], succ=[]
    =================================
    0x465: STOP 

}

function set_block(uint256)() public {
    Begin block 0x466
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x467: v467 = CALLVALUE 
    0x468: v468 = ISZERO v467
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x466], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x466], succ=[0xbef]
    =================================
    0x472: v472(0x487) = CONST 
    0x475: v475(0x4) = CONST 
    0x479: v479 = CALLDATALOAD v475(0x4)
    0x47b: v47b(0x20) = CONST 
    0x47d: v47d(0x24) = ADD v47b(0x20), v475(0x4)
    0x483: v483(0xbef) = CONST 
    0x486: JUMP v483(0xbef)

    Begin block 0xbef
    prev=[0x471], succ=[0xc39, 0xc3d]
    =================================
    0xbf0: vbf0(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0xc05: vc05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1a: vc1a(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND vc05(0xffffffffffffffffffffffffffffffffffffffff), vbf0(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xc1b: vc1b = CALLER 
    0xc1c: vc1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc31: vc31 = AND vc1c(0xffffffffffffffffffffffffffffffffffffffff), vc1b
    0xc32: vc32 = EQ vc31, vc1a(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xc33: vc33 = ISZERO vc32
    0xc34: vc34 = ISZERO vc33
    0xc35: vc35(0xc3d) = CONST 
    0xc38: JUMPI vc35(0xc3d), vc34

    Begin block 0xc39
    prev=[0xbef], succ=[]
    =================================
    0xc39: vc39(0x0) = CONST 
    0xc3c: REVERT vc39(0x0), vc39(0x0)

    Begin block 0xc3d
    prev=[0xbef], succ=[0xc4a, 0xc4e]
    =================================
    0xc3e: vc3e(0x0) = CONST 
    0xc40: vc40(0x5) = CONST 
    0xc42: vc42 = SLOAD vc40(0x5)
    0xc43: vc43 = EQ vc42, vc3e(0x0)
    0xc44: vc44 = ISZERO vc43
    0xc45: vc45 = ISZERO vc44
    0xc46: vc46(0xc4e) = CONST 
    0xc49: JUMPI vc46(0xc4e), vc45

    Begin block 0xc4a
    prev=[0xc3d], succ=[]
    =================================
    0xc4a: vc4a(0x0) = CONST 
    0xc4d: REVERT vc4a(0x0), vc4a(0x0)

    Begin block 0xc4e
    prev=[0xc3d], succ=[0x487]
    =================================
    0xc50: vc50(0x5) = CONST 
    0xc54: SSTORE vc50(0x5), v479
    0xc57: JUMP v472(0x487)

    Begin block 0x487
    prev=[0xc4e], succ=[]
    =================================
    0x488: STOP 

}

function picops_is_enabled()() public {
    Begin block 0x489
    prev=[], succ=[0x490, 0x494]
    =================================
    0x48a: v48a = CALLVALUE 
    0x48b: v48b = ISZERO v48a
    0x48c: v48c(0x494) = CONST 
    0x48f: JUMPI v48c(0x494), v48b

    Begin block 0x490
    prev=[0x489], succ=[]
    =================================
    0x490: v490(0x0) = CONST 
    0x493: REVERT v490(0x0), v490(0x0)

    Begin block 0x494
    prev=[0x489], succ=[0xc58]
    =================================
    0x495: v495(0x49c) = CONST 
    0x498: v498(0xc58) = CONST 
    0x49b: JUMP v498(0xc58)

    Begin block 0xc58
    prev=[0x494], succ=[0xca2, 0xca6]
    =================================
    0xc59: vc59(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0xc6e: vc6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc83: vc83(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND vc6e(0xffffffffffffffffffffffffffffffffffffffff), vc59(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xc84: vc84 = CALLER 
    0xc85: vc85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9a: vc9a = AND vc85(0xffffffffffffffffffffffffffffffffffffffff), vc84
    0xc9b: vc9b = EQ vc9a, vc83(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xc9c: vc9c = ISZERO vc9b
    0xc9d: vc9d = ISZERO vc9c
    0xc9e: vc9e(0xca6) = CONST 
    0xca1: JUMPI vc9e(0xca6), vc9d

    Begin block 0xca2
    prev=[0xc58], succ=[]
    =================================
    0xca2: vca2(0x0) = CONST 
    0xca5: REVERT vca2(0x0), vca2(0x0)

    Begin block 0xca6
    prev=[0xc58], succ=[0x49c]
    =================================
    0xca7: vca7(0x7) = CONST 
    0xca9: vca9(0x14) = CONST 
    0xcac: vcac = SLOAD vca7(0x7)
    0xcae: vcae(0x100) = CONST 
    0xcb1: vcb1(0x10000000000000000000000000000000000000000) = EXP vcae(0x100), vca9(0x14)
    0xcb3: vcb3 = DIV vcac, vcb1(0x10000000000000000000000000000000000000000)
    0xcb4: vcb4(0xff) = CONST 
    0xcb6: vcb6 = AND vcb4(0xff), vcb3
    0xcb7: vcb7 = ISZERO vcb6
    0xcb8: vcb8(0x7) = CONST 
    0xcba: vcba(0x14) = CONST 
    0xcbc: vcbc(0x100) = CONST 
    0xcbf: vcbf(0x10000000000000000000000000000000000000000) = EXP vcbc(0x100), vcba(0x14)
    0xcc1: vcc1 = SLOAD vcb8(0x7)
    0xcc3: vcc3(0xff) = CONST 
    0xcc5: vcc5(0xff0000000000000000000000000000000000000000) = MUL vcc3(0xff), vcbf(0x10000000000000000000000000000000000000000)
    0xcc6: vcc6(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vcc5(0xff0000000000000000000000000000000000000000)
    0xcc7: vcc7 = AND vcc6(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vcc1
    0xcca: vcca = ISZERO vcb7
    0xccb: vccb = ISZERO vcca
    0xccc: vccc = MUL vccb, vcbf(0x10000000000000000000000000000000000000000)
    0xccd: vccd = OR vccc, vcc7
    0xccf: SSTORE vcb8(0x7), vccd
    0xcd1: JUMP v495(0x49c)

    Begin block 0x49c
    prev=[0xca6], succ=[]
    =================================
    0x49d: STOP 

}

function picops_user()() public {
    Begin block 0x49e
    prev=[], succ=[0x4a5, 0x4a9]
    =================================
    0x49f: v49f = CALLVALUE 
    0x4a0: v4a0 = ISZERO v49f
    0x4a1: v4a1(0x4a9) = CONST 
    0x4a4: JUMPI v4a1(0x4a9), v4a0

    Begin block 0x4a5
    prev=[0x49e], succ=[]
    =================================
    0x4a5: v4a5(0x0) = CONST 
    0x4a8: REVERT v4a5(0x0), v4a5(0x0)

    Begin block 0x4a9
    prev=[0x49e], succ=[0xcd2]
    =================================
    0x4aa: v4aa(0x4b1) = CONST 
    0x4ad: v4ad(0xcd2) = CONST 
    0x4b0: JUMP v4ad(0xcd2)

    Begin block 0xcd2
    prev=[0x4a9], succ=[0x4b1]
    =================================
    0xcd3: vcd3(0x7) = CONST 
    0xcd5: vcd5(0x0) = CONST 
    0xcd8: vcd8 = SLOAD vcd3(0x7)
    0xcda: vcda(0x100) = CONST 
    0xcdd: vcdd(0x1) = EXP vcda(0x100), vcd5(0x0)
    0xcdf: vcdf = DIV vcd8, vcdd(0x1)
    0xce0: vce0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf5: vcf5 = AND vce0(0xffffffffffffffffffffffffffffffffffffffff), vcdf
    0xcf7: JUMP v4aa(0x4b1)

    Begin block 0x4b1
    prev=[0xcd2], succ=[]
    =================================
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b7: v4b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4cc: v4cc = AND v4b7(0xffffffffffffffffffffffffffffffffffffffff), vcf5
    0x4cd: v4cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e2: v4e2 = AND v4cd(0xffffffffffffffffffffffffffffffffffffffff), v4cc
    0x4e4: MSTORE v4b4, v4e2
    0x4e5: v4e5(0x20) = CONST 
    0x4e7: v4e7 = ADD v4e5(0x20), v4b4
    0x4eb: v4eb(0x40) = CONST 
    0x4ed: v4ed = MLOAD v4eb(0x40)
    0x4f0: v4f0 = SUB v4e7, v4ed
    0x4f2: RETURN v4ed, v4f0

}

function contract_eth_value()() public {
    Begin block 0x4f3
    prev=[], succ=[0x4fa, 0x4fe]
    =================================
    0x4f4: v4f4 = CALLVALUE 
    0x4f5: v4f5 = ISZERO v4f4
    0x4f6: v4f6(0x4fe) = CONST 
    0x4f9: JUMPI v4f6(0x4fe), v4f5

    Begin block 0x4fa
    prev=[0x4f3], succ=[]
    =================================
    0x4fa: v4fa(0x0) = CONST 
    0x4fd: REVERT v4fa(0x0), v4fa(0x0)

    Begin block 0x4fe
    prev=[0x4f3], succ=[0xcf8]
    =================================
    0x4ff: v4ff(0x506) = CONST 
    0x502: v502(0xcf8) = CONST 
    0x505: JUMP v502(0xcf8)

    Begin block 0xcf8
    prev=[0x4fe], succ=[0x506]
    =================================
    0xcf9: vcf9(0x2) = CONST 
    0xcfb: vcfb = SLOAD vcf9(0x2)
    0xcfd: JUMP v4ff(0x506)

    Begin block 0x506
    prev=[0xcf8], succ=[]
    =================================
    0x507: v507(0x40) = CONST 
    0x509: v509 = MLOAD v507(0x40)
    0x50d: MSTORE v509, vcfb
    0x50e: v50e(0x20) = CONST 
    0x510: v510 = ADD v50e(0x20), v509
    0x514: v514(0x40) = CONST 
    0x516: v516 = MLOAD v514(0x40)
    0x519: v519 = SUB v510, v516
    0x51b: RETURN v516, v519

}

function picops_identity(address,uint256)() public {
    Begin block 0x51c
    prev=[], succ=[0x523, 0x527]
    =================================
    0x51d: v51d = CALLVALUE 
    0x51e: v51e = ISZERO v51d
    0x51f: v51f(0x527) = CONST 
    0x522: JUMPI v51f(0x527), v51e

    Begin block 0x523
    prev=[0x51c], succ=[]
    =================================
    0x523: v523(0x0) = CONST 
    0x526: REVERT v523(0x0), v523(0x0)

    Begin block 0x527
    prev=[0x51c], succ=[0x55c]
    =================================
    0x528: v528(0x55c) = CONST 
    0x52b: v52b(0x4) = CONST 
    0x52f: v52f = CALLDATALOAD v52b(0x4)
    0x530: v530(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x545: v545 = AND v530(0xffffffffffffffffffffffffffffffffffffffff), v52f
    0x547: v547(0x20) = CONST 
    0x549: v549(0x24) = ADD v547(0x20), v52b(0x4)
    0x54e: v54e = CALLDATALOAD v549(0x24)
    0x550: v550(0x20) = CONST 
    0x552: v552(0x44) = ADD v550(0x20), v549(0x24)
    0x558: v558(0xcfe) = CONST 
    0x55b: CALLPRIVATE v558(0xcfe), v54e, v545, v528(0x55c)

    Begin block 0x55c
    prev=[0x527], succ=[]
    =================================
    0x55d: STOP 

}

function drain_block()() public {
    Begin block 0x55e
    prev=[], succ=[0x565, 0x569]
    =================================
    0x55f: v55f = CALLVALUE 
    0x560: v560 = ISZERO v55f
    0x561: v561(0x569) = CONST 
    0x564: JUMPI v561(0x569), v560

    Begin block 0x565
    prev=[0x55e], succ=[]
    =================================
    0x565: v565(0x0) = CONST 
    0x568: REVERT v565(0x0), v565(0x0)

    Begin block 0x569
    prev=[0x55e], succ=[0xdba]
    =================================
    0x56a: v56a(0x571) = CONST 
    0x56d: v56d(0xdba) = CONST 
    0x570: JUMP v56d(0xdba)

    Begin block 0xdba
    prev=[0x569], succ=[0x571]
    =================================
    0xdbb: vdbb(0x5) = CONST 
    0xdbd: vdbd = SLOAD vdbb(0x5)
    0xdbf: JUMP v56a(0x571)

    Begin block 0x571
    prev=[0xdba], succ=[]
    =================================
    0x572: v572(0x40) = CONST 
    0x574: v574 = MLOAD v572(0x40)
    0x578: MSTORE v574, vdbd
    0x579: v579(0x20) = CONST 
    0x57b: v57b = ADD v579(0x20), v574
    0x57f: v57f(0x40) = CONST 
    0x581: v581 = MLOAD v57f(0x40)
    0x584: v584 = SUB v57b, v581
    0x586: RETURN v581, v584

}

function max_raised_amount()() public {
    Begin block 0x587
    prev=[], succ=[0x58e, 0x592]
    =================================
    0x588: v588 = CALLVALUE 
    0x589: v589 = ISZERO v588
    0x58a: v58a(0x592) = CONST 
    0x58d: JUMPI v58a(0x592), v589

    Begin block 0x58e
    prev=[0x587], succ=[]
    =================================
    0x58e: v58e(0x0) = CONST 
    0x591: REVERT v58e(0x0), v58e(0x0)

    Begin block 0x592
    prev=[0x587], succ=[0xdc0]
    =================================
    0x593: v593(0x59a) = CONST 
    0x596: v596(0xdc0) = CONST 
    0x599: JUMP v596(0xdc0)

    Begin block 0xdc0
    prev=[0x592], succ=[0x59a]
    =================================
    0xdc1: vdc1(0x3) = CONST 
    0xdc3: vdc3 = SLOAD vdc1(0x3)
    0xdc5: JUMP v593(0x59a)

    Begin block 0x59a
    prev=[0xdc0], succ=[]
    =================================
    0x59b: v59b(0x40) = CONST 
    0x59d: v59d = MLOAD v59b(0x40)
    0x5a1: MSTORE v59d, vdc3
    0x5a2: v5a2(0x20) = CONST 
    0x5a4: v5a4 = ADD v5a2(0x20), v59d
    0x5a8: v5a8(0x40) = CONST 
    0x5aa: v5aa = MLOAD v5a8(0x40)
    0x5ad: v5ad = SUB v5a4, v5aa
    0x5af: RETURN v5aa, v5ad

}

function contract_enabled()() public {
    Begin block 0x5b0
    prev=[], succ=[0x5b7, 0x5bb]
    =================================
    0x5b1: v5b1 = CALLVALUE 
    0x5b2: v5b2 = ISZERO v5b1
    0x5b3: v5b3(0x5bb) = CONST 
    0x5b6: JUMPI v5b3(0x5bb), v5b2

    Begin block 0x5b7
    prev=[0x5b0], succ=[]
    =================================
    0x5b7: v5b7(0x0) = CONST 
    0x5ba: REVERT v5b7(0x0), v5b7(0x0)

    Begin block 0x5bb
    prev=[0x5b0], succ=[0xdc6]
    =================================
    0x5bc: v5bc(0x5c3) = CONST 
    0x5bf: v5bf(0xdc6) = CONST 
    0x5c2: JUMP v5bf(0xdc6)

    Begin block 0xdc6
    prev=[0x5bb], succ=[0x5c3]
    =================================
    0xdc7: vdc7(0x1) = CONST 
    0xdcb: vdcb = SLOAD vdc7(0x1)
    0xdcd: vdcd(0x100) = CONST 
    0xdd0: vdd0(0x100) = EXP vdcd(0x100), vdc7(0x1)
    0xdd2: vdd2 = DIV vdcb, vdd0(0x100)
    0xdd3: vdd3(0xff) = CONST 
    0xdd5: vdd5 = AND vdd3(0xff), vdd2
    0xdd7: JUMP v5bc(0x5c3)

    Begin block 0x5c3
    prev=[0xdc6], succ=[]
    =================================
    0x5c4: v5c4(0x40) = CONST 
    0x5c6: v5c6 = MLOAD v5c4(0x40)
    0x5c9: v5c9 = ISZERO vdd5
    0x5ca: v5ca = ISZERO v5c9
    0x5cb: v5cb = ISZERO v5ca
    0x5cc: v5cc = ISZERO v5cb
    0x5ce: MSTORE v5c6, v5cc
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1 = ADD v5cf(0x20), v5c6
    0x5d5: v5d5(0x40) = CONST 
    0x5d7: v5d7 = MLOAD v5d5(0x40)
    0x5da: v5da = SUB v5d1, v5d7
    0x5dc: RETURN v5d7, v5da

}

function set_sale_address(address)() public {
    Begin block 0x5dd
    prev=[], succ=[0x5e4, 0x5e8]
    =================================
    0x5de: v5de = CALLVALUE 
    0x5df: v5df = ISZERO v5de
    0x5e0: v5e0(0x5e8) = CONST 
    0x5e3: JUMPI v5e0(0x5e8), v5df

    Begin block 0x5e4
    prev=[0x5dd], succ=[]
    =================================
    0x5e4: v5e4(0x0) = CONST 
    0x5e7: REVERT v5e4(0x0), v5e4(0x0)

    Begin block 0x5e8
    prev=[0x5dd], succ=[0xdd8]
    =================================
    0x5e9: v5e9(0x614) = CONST 
    0x5ec: v5ec(0x4) = CONST 
    0x5f0: v5f0 = CALLDATALOAD v5ec(0x4)
    0x5f1: v5f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x606: v606 = AND v5f1(0xffffffffffffffffffffffffffffffffffffffff), v5f0
    0x608: v608(0x20) = CONST 
    0x60a: v60a(0x24) = ADD v608(0x20), v5ec(0x4)
    0x610: v610(0xdd8) = CONST 
    0x613: JUMP v610(0xdd8)

    Begin block 0xdd8
    prev=[0x5e8], succ=[0xe22, 0xe26]
    =================================
    0xdd9: vdd9(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0xdee: vdee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe03: ve03(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND vdee(0xffffffffffffffffffffffffffffffffffffffff), vdd9(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xe04: ve04 = CALLER 
    0xe05: ve05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1a: ve1a = AND ve05(0xffffffffffffffffffffffffffffffffffffffff), ve04
    0xe1b: ve1b = EQ ve1a, ve03(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xe1c: ve1c = ISZERO ve1b
    0xe1d: ve1d = ISZERO ve1c
    0xe1e: ve1e(0xe26) = CONST 
    0xe21: JUMPI ve1e(0xe26), ve1d

    Begin block 0xe22
    prev=[0xdd8], succ=[]
    =================================
    0xe22: ve22(0x0) = CONST 
    0xe25: REVERT ve22(0x0), ve22(0x0)

    Begin block 0xe26
    prev=[0xdd8], succ=[0xe69, 0xe6d]
    =================================
    0xe27: ve27(0x0) = CONST 
    0xe29: ve29(0x4) = CONST 
    0xe2b: ve2b(0x0) = CONST 
    0xe2e: ve2e = SLOAD ve29(0x4)
    0xe30: ve30(0x100) = CONST 
    0xe33: ve33(0x1) = EXP ve30(0x100), ve2b(0x0)
    0xe35: ve35 = DIV ve2e, ve33(0x1)
    0xe36: ve36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4b: ve4b = AND ve36(0xffffffffffffffffffffffffffffffffffffffff), ve35
    0xe4c: ve4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe61: ve61 = AND ve4c(0xffffffffffffffffffffffffffffffffffffffff), ve4b
    0xe62: ve62 = EQ ve61, ve27(0x0)
    0xe63: ve63 = ISZERO ve62
    0xe64: ve64 = ISZERO ve63
    0xe65: ve65(0xe6d) = CONST 
    0xe68: JUMPI ve65(0xe6d), ve64

    Begin block 0xe69
    prev=[0xe26], succ=[]
    =================================
    0xe69: ve69(0x0) = CONST 
    0xe6c: REVERT ve69(0x0), ve69(0x0)

    Begin block 0xe6d
    prev=[0xe26], succ=[0xe85, 0xe89]
    =================================
    0xe6e: ve6e(0x1) = CONST 
    0xe70: ve70(0x0) = CONST 
    0xe73: ve73 = SLOAD ve6e(0x1)
    0xe75: ve75(0x100) = CONST 
    0xe78: ve78(0x1) = EXP ve75(0x100), ve70(0x0)
    0xe7a: ve7a = DIV ve73, ve78(0x1)
    0xe7b: ve7b(0xff) = CONST 
    0xe7d: ve7d = AND ve7b(0xff), ve7a
    0xe7e: ve7e = ISZERO ve7d
    0xe7f: ve7f = ISZERO ve7e
    0xe80: ve80 = ISZERO ve7f
    0xe81: ve81(0xe89) = CONST 
    0xe84: JUMPI ve81(0xe89), ve80

    Begin block 0xe85
    prev=[0xe6d], succ=[]
    =================================
    0xe85: ve85(0x0) = CONST 
    0xe88: REVERT ve85(0x0), ve85(0x0)

    Begin block 0xe89
    prev=[0xe6d], succ=[0x614]
    =================================
    0xe8b: ve8b(0x4) = CONST 
    0xe8d: ve8d(0x0) = CONST 
    0xe8f: ve8f(0x100) = CONST 
    0xe92: ve92(0x1) = EXP ve8f(0x100), ve8d(0x0)
    0xe94: ve94 = SLOAD ve8b(0x4)
    0xe96: ve96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeab: veab(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve96(0xffffffffffffffffffffffffffffffffffffffff), ve92(0x1)
    0xeac: veac(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT veab(0xffffffffffffffffffffffffffffffffffffffff)
    0xead: vead = AND veac(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve94
    0xeb0: veb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec5: vec5 = AND veb0(0xffffffffffffffffffffffffffffffffffffffff), v606
    0xec6: vec6 = MUL vec5, ve92(0x1)
    0xec7: vec7 = OR vec6, vead
    0xec9: SSTORE ve8b(0x4), vec7
    0xecc: JUMP v5e9(0x614)

    Begin block 0x614
    prev=[0xe89], succ=[]
    =================================
    0x615: STOP 

}

function set_successful_verifier(address)() public {
    Begin block 0x616
    prev=[], succ=[0x61d, 0x621]
    =================================
    0x617: v617 = CALLVALUE 
    0x618: v618 = ISZERO v617
    0x619: v619(0x621) = CONST 
    0x61c: JUMPI v619(0x621), v618

    Begin block 0x61d
    prev=[0x616], succ=[]
    =================================
    0x61d: v61d(0x0) = CONST 
    0x620: REVERT v61d(0x0), v61d(0x0)

    Begin block 0x621
    prev=[0x616], succ=[0xecd]
    =================================
    0x622: v622(0x64d) = CONST 
    0x625: v625(0x4) = CONST 
    0x629: v629 = CALLDATALOAD v625(0x4)
    0x62a: v62a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63f: v63f = AND v62a(0xffffffffffffffffffffffffffffffffffffffff), v629
    0x641: v641(0x20) = CONST 
    0x643: v643(0x24) = ADD v641(0x20), v625(0x4)
    0x649: v649(0xecd) = CONST 
    0x64c: JUMP v649(0xecd)

    Begin block 0xecd
    prev=[0x621], succ=[0xf17, 0xf1b]
    =================================
    0xece: vece(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0xee3: vee3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef8: vef8(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND vee3(0xffffffffffffffffffffffffffffffffffffffff), vece(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xef9: vef9 = CALLER 
    0xefa: vefa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0f: vf0f = AND vefa(0xffffffffffffffffffffffffffffffffffffffff), vef9
    0xf10: vf10 = EQ vf0f, vef8(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0xf11: vf11 = ISZERO vf10
    0xf12: vf12 = ISZERO vf11
    0xf13: vf13(0xf1b) = CONST 
    0xf16: JUMPI vf13(0xf1b), vf12

    Begin block 0xf17
    prev=[0xecd], succ=[]
    =================================
    0xf17: vf17(0x0) = CONST 
    0xf1a: REVERT vf17(0x0), vf17(0x0)

    Begin block 0xf1b
    prev=[0xecd], succ=[0x64d]
    =================================
    0xf1d: vf1d(0x7) = CONST 
    0xf1f: vf1f(0x0) = CONST 
    0xf21: vf21(0x100) = CONST 
    0xf24: vf24(0x1) = EXP vf21(0x100), vf1f(0x0)
    0xf26: vf26 = SLOAD vf1d(0x7)
    0xf28: vf28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3d: vf3d(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf28(0xffffffffffffffffffffffffffffffffffffffff), vf24(0x1)
    0xf3e: vf3e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf3d(0xffffffffffffffffffffffffffffffffffffffff)
    0xf3f: vf3f = AND vf3e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf26
    0xf42: vf42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf57: vf57 = AND vf42(0xffffffffffffffffffffffffffffffffffffffff), v63f
    0xf58: vf58 = MUL vf57, vf24(0x1)
    0xf59: vf59 = OR vf58, vf3f
    0xf5b: SSTORE vf1d(0x7), vf59
    0xf5e: JUMP v622(0x64d)

    Begin block 0x64d
    prev=[0xf1b], succ=[]
    =================================
    0x64e: STOP 

}

function picops_withdraw_excess()() public {
    Begin block 0x64f
    prev=[], succ=[0x656, 0x65a]
    =================================
    0x650: v650 = CALLVALUE 
    0x651: v651 = ISZERO v650
    0x652: v652(0x65a) = CONST 
    0x655: JUMPI v652(0x65a), v651

    Begin block 0x656
    prev=[0x64f], succ=[]
    =================================
    0x656: v656(0x0) = CONST 
    0x659: REVERT v656(0x0), v656(0x0)

    Begin block 0x65a
    prev=[0x64f], succ=[0x662]
    =================================
    0x65b: v65b(0x662) = CONST 
    0x65e: v65e(0xf5f) = CONST 
    0x661: CALLPRIVATE v65e(0xf5f), v65b(0x662)

    Begin block 0x662
    prev=[0x65a], succ=[]
    =================================
    0x663: STOP 

}

function perform_withdraw(address)() public {
    Begin block 0x664
    prev=[], succ=[0x66b, 0x66f]
    =================================
    0x665: v665 = CALLVALUE 
    0x666: v666 = ISZERO v665
    0x667: v667(0x66f) = CONST 
    0x66a: JUMPI v667(0x66f), v666

    Begin block 0x66b
    prev=[0x664], succ=[]
    =================================
    0x66b: v66b(0x0) = CONST 
    0x66e: REVERT v66b(0x0), v66b(0x0)

    Begin block 0x66f
    prev=[0x664], succ=[0x69b]
    =================================
    0x670: v670(0x69b) = CONST 
    0x673: v673(0x4) = CONST 
    0x677: v677 = CALLDATALOAD v673(0x4)
    0x678: v678(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68d: v68d = AND v678(0xffffffffffffffffffffffffffffffffffffffff), v677
    0x68f: v68f(0x20) = CONST 
    0x691: v691(0x24) = ADD v68f(0x20), v673(0x4)
    0x697: v697(0x107f) = CONST 
    0x69a: CALLPRIVATE v697(0x107f), v68d, v670(0x69b)

    Begin block 0x69b
    prev=[0x66f], succ=[]
    =================================
    0x69c: STOP 

}

function 0x7b2(v7b2arg0) private {
    Begin block 0x7b2
    prev=[], succ=[0x7dc, 0x7e0]
    =================================
    0x7b3: v7b3(0x1158e460913d00000) = CONST 
    0x7bd: v7bd = ADDRESS 
    0x7be: v7be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d3: v7d3 = AND v7be(0xffffffffffffffffffffffffffffffffffffffff), v7bd
    0x7d4: v7d4 = BALANCE v7d3
    0x7d5: v7d5 = GT v7d4, v7b3(0x1158e460913d00000)
    0x7d6: v7d6 = ISZERO v7d5
    0x7d7: v7d7 = ISZERO v7d6
    0x7d8: v7d8(0x7e0) = CONST 
    0x7db: JUMPI v7d8(0x7e0), v7d7

    Begin block 0x7dc
    prev=[0x7b2], succ=[]
    =================================
    0x7dc: v7dc(0x0) = CONST 
    0x7df: REVERT v7dc(0x0), v7dc(0x0)

    Begin block 0x7e0
    prev=[0x7b2], succ=[0x7f8, 0x7fc]
    =================================
    0x7e1: v7e1(0x1) = CONST 
    0x7e3: v7e3(0x0) = CONST 
    0x7e6: v7e6 = SLOAD v7e1(0x1)
    0x7e8: v7e8(0x100) = CONST 
    0x7eb: v7eb(0x1) = EXP v7e8(0x100), v7e3(0x0)
    0x7ed: v7ed = DIV v7e6, v7eb(0x1)
    0x7ee: v7ee(0xff) = CONST 
    0x7f0: v7f0 = AND v7ee(0xff), v7ed
    0x7f1: v7f1 = ISZERO v7f0
    0x7f2: v7f2 = ISZERO v7f1
    0x7f3: v7f3 = ISZERO v7f2
    0x7f4: v7f4(0x7fc) = CONST 
    0x7f7: JUMPI v7f4(0x7fc), v7f3

    Begin block 0x7f8
    prev=[0x7e0], succ=[]
    =================================
    0x7f8: v7f8(0x0) = CONST 
    0x7fb: REVERT v7f8(0x0), v7f8(0x0)

    Begin block 0x7fc
    prev=[0x7e0], succ=[0x894, 0x898]
    =================================
    0x7fd: v7fd(0x1) = CONST 
    0x800: v800(0x0) = CONST 
    0x802: v802(0x100) = CONST 
    0x805: v805(0x1) = EXP v802(0x100), v800(0x0)
    0x807: v807 = SLOAD v7fd(0x1)
    0x809: v809(0xff) = CONST 
    0x80b: v80b(0xff) = MUL v809(0xff), v805(0x1)
    0x80c: v80c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v80b(0xff)
    0x80d: v80d = AND v80c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v807
    0x810: v810(0x0) = ISZERO v7fd(0x1)
    0x811: v811(0x1) = ISZERO v810(0x0)
    0x812: v812(0x1) = MUL v811(0x1), v805(0x1)
    0x813: v813 = OR v812(0x1), v80d
    0x815: SSTORE v7fd(0x1), v813
    0x817: v817 = ADDRESS 
    0x818: v818(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82d: v82d = AND v818(0xffffffffffffffffffffffffffffffffffffffff), v817
    0x82e: v82e = BALANCE v82d
    0x82f: v82f(0x2) = CONST 
    0x833: SSTORE v82f(0x2), v82e
    0x835: v835(0x4) = CONST 
    0x837: v837(0x0) = CONST 
    0x83a: v83a = SLOAD v835(0x4)
    0x83c: v83c(0x100) = CONST 
    0x83f: v83f(0x1) = EXP v83c(0x100), v837(0x0)
    0x841: v841 = DIV v83a, v83f(0x1)
    0x842: v842(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x857: v857 = AND v842(0xffffffffffffffffffffffffffffffffffffffff), v841
    0x858: v858(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86d: v86d = AND v858(0xffffffffffffffffffffffffffffffffffffffff), v857
    0x86e: v86e(0x8fc) = CONST 
    0x871: v871(0x2) = CONST 
    0x873: v873 = SLOAD v871(0x2)
    0x876: v876 = ISZERO v873
    0x877: v877 = MUL v876, v86e(0x8fc)
    0x879: v879(0x40) = CONST 
    0x87b: v87b = MLOAD v879(0x40)
    0x87c: v87c(0x0) = CONST 
    0x87e: v87e(0x40) = CONST 
    0x880: v880 = MLOAD v87e(0x40)
    0x883: v883 = SUB v87b, v880
    0x888: v888 = CALL v877, v86d, v873, v880, v883, v880, v87c(0x0)
    0x88e: v88e = ISZERO v888
    0x88f: v88f = ISZERO v88e
    0x890: v890(0x898) = CONST 
    0x893: JUMPI v890(0x898), v88f

    Begin block 0x894
    prev=[0x7fc], succ=[]
    =================================
    0x894: v894(0x0) = CONST 
    0x897: REVERT v894(0x0), v894(0x0)

    Begin block 0x898
    prev=[0x7fc], succ=[]
    =================================
    0x899: RETURNPRIVATE v7b2arg0

}

function 0x8a7(v8a7arg0, v8a7arg1) private {
    Begin block 0x8a7
    prev=[], succ=[0x8f4, 0x8f8]
    =================================
    0x8a8: v8a8(0x0) = CONST 
    0x8ab: v8ab(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = CONST 
    0x8c0: v8c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d5: v8d5(0x5777c72fb022ddf1185d3e2c7bb858862c134080) = AND v8c0(0xffffffffffffffffffffffffffffffffffffffff), v8ab(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x8d6: v8d6 = CALLER 
    0x8d7: v8d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ec: v8ec = AND v8d7(0xffffffffffffffffffffffffffffffffffffffff), v8d6
    0x8ed: v8ed = EQ v8ec, v8d5(0x5777c72fb022ddf1185d3e2c7bb858862c134080)
    0x8ee: v8ee = ISZERO v8ed
    0x8ef: v8ef = ISZERO v8ee
    0x8f0: v8f0(0x8f8) = CONST 
    0x8f3: JUMPI v8f0(0x8f8), v8ef

    Begin block 0x8f4
    prev=[0x8a7], succ=[]
    =================================
    0x8f4: v8f4(0x0) = CONST 
    0x8f7: REVERT v8f4(0x0), v8f4(0x0)

    Begin block 0x8f8
    prev=[0x8a7], succ=[0x90f, 0x913]
    =================================
    0x8f9: v8f9(0x1) = CONST 
    0x8fb: v8fb(0x0) = CONST 
    0x8fe: v8fe = SLOAD v8f9(0x1)
    0x900: v900(0x100) = CONST 
    0x903: v903(0x1) = EXP v900(0x100), v8fb(0x0)
    0x905: v905 = DIV v8fe, v903(0x1)
    0x906: v906(0xff) = CONST 
    0x908: v908 = AND v906(0xff), v905
    0x909: v909 = ISZERO v908
    0x90a: v90a = ISZERO v909
    0x90b: v90b(0x913) = CONST 
    0x90e: JUMPI v90b(0x913), v90a

    Begin block 0x90f
    prev=[0x8f8], succ=[]
    =================================
    0x90f: v90f(0x0) = CONST 
    0x912: REVERT v90f(0x0), v90f(0x0)

    Begin block 0x913
    prev=[0x8f8], succ=[0x920, 0x924]
    =================================
    0x914: v914(0x5) = CONST 
    0x916: v916 = SLOAD v914(0x5)
    0x917: v917 = NUMBER 
    0x918: v918 = LT v917, v916
    0x919: v919 = ISZERO v918
    0x91a: v91a = ISZERO v919
    0x91b: v91b = ISZERO v91a
    0x91c: v91c(0x924) = CONST 
    0x91f: JUMPI v91c(0x924), v91b

    Begin block 0x920
    prev=[0x913], succ=[]
    =================================
    0x920: v920(0x0) = CONST 
    0x923: REVERT v920(0x0), v920(0x0)

    Begin block 0x924
    prev=[0x913], succ=[0x9c6, 0x9ca]
    =================================
    0x929: v929(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93e: v93e = AND v929(0xffffffffffffffffffffffffffffffffffffffff), v8a7arg0
    0x93f: v93f(0x70a08231) = CONST 
    0x944: v944 = ADDRESS 
    0x945: v945(0x0) = CONST 
    0x947: v947(0x40) = CONST 
    0x949: v949 = MLOAD v947(0x40)
    0x94a: v94a(0x20) = CONST 
    0x94c: v94c = ADD v94a(0x20), v949
    0x94d: MSTORE v94c, v945(0x0)
    0x94e: v94e(0x40) = CONST 
    0x950: v950 = MLOAD v94e(0x40)
    0x952: v952(0xffffffff) = CONST 
    0x957: v957(0x70a08231) = AND v952(0xffffffff), v93f(0x70a08231)
    0x958: v958(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x976: v976(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v958(0x100000000000000000000000000000000000000000000000000000000), v957(0x70a08231)
    0x978: MSTORE v950, v976(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x979: v979(0x4) = CONST 
    0x97b: v97b = ADD v979(0x4), v950
    0x97e: v97e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x993: v993 = AND v97e(0xffffffffffffffffffffffffffffffffffffffff), v944
    0x994: v994(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a9: v9a9 = AND v994(0xffffffffffffffffffffffffffffffffffffffff), v993
    0x9ab: MSTORE v97b, v9a9
    0x9ac: v9ac(0x20) = CONST 
    0x9ae: v9ae = ADD v9ac(0x20), v97b
    0x9b2: v9b2(0x20) = CONST 
    0x9b4: v9b4(0x40) = CONST 
    0x9b6: v9b6 = MLOAD v9b4(0x40)
    0x9b9: v9b9 = SUB v9ae, v9b6
    0x9bb: v9bb(0x0) = CONST 
    0x9bf: v9bf = EXTCODESIZE v93e
    0x9c0: v9c0 = ISZERO v9bf
    0x9c1: v9c1 = ISZERO v9c0
    0x9c2: v9c2(0x9ca) = CONST 
    0x9c5: JUMPI v9c2(0x9ca), v9c1

    Begin block 0x9c6
    prev=[0x924], succ=[]
    =================================
    0x9c6: v9c6(0x0) = CONST 
    0x9c9: REVERT v9c6(0x0), v9c6(0x0)

    Begin block 0x9ca
    prev=[0x924], succ=[0x9d7, 0x9db]
    =================================
    0x9cb: v9cb(0x2c6) = CONST 
    0x9ce: v9ce = GAS 
    0x9cf: v9cf = SUB v9ce, v9cb(0x2c6)
    0x9d0: v9d0 = CALL v9cf, v93e, v9bb(0x0), v9b6, v9b9, v9b6, v9b2(0x20)
    0x9d1: v9d1 = ISZERO v9d0
    0x9d2: v9d2 = ISZERO v9d1
    0x9d3: v9d3(0x9db) = CONST 
    0x9d6: JUMPI v9d3(0x9db), v9d2

    Begin block 0x9d7
    prev=[0x9ca], succ=[]
    =================================
    0x9d7: v9d7(0x0) = CONST 
    0x9da: REVERT v9d7(0x0), v9d7(0x0)

    Begin block 0x9db
    prev=[0x9ca], succ=[0xa8e, 0xa92]
    =================================
    0x9df: v9df(0x40) = CONST 
    0x9e1: v9e1 = MLOAD v9df(0x40)
    0x9e3: v9e3 = MLOAD v9e1
    0x9e9: v9e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fe: v9fe = AND v9e9(0xffffffffffffffffffffffffffffffffffffffff), v8a7arg0
    0x9ff: v9ff(0xa9059cbb) = CONST 
    0xa04: va04 = CALLER 
    0xa06: va06(0x0) = CONST 
    0xa08: va08(0x40) = CONST 
    0xa0a: va0a = MLOAD va08(0x40)
    0xa0b: va0b(0x20) = CONST 
    0xa0d: va0d = ADD va0b(0x20), va0a
    0xa0e: MSTORE va0d, va06(0x0)
    0xa0f: va0f(0x40) = CONST 
    0xa11: va11 = MLOAD va0f(0x40)
    0xa13: va13(0xffffffff) = CONST 
    0xa18: va18(0xa9059cbb) = AND va13(0xffffffff), v9ff(0xa9059cbb)
    0xa19: va19(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xa37: va37(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL va19(0x100000000000000000000000000000000000000000000000000000000), va18(0xa9059cbb)
    0xa39: MSTORE va11, va37(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xa3a: va3a(0x4) = CONST 
    0xa3c: va3c = ADD va3a(0x4), va11
    0xa3f: va3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa54: va54 = AND va3f(0xffffffffffffffffffffffffffffffffffffffff), va04
    0xa55: va55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6a: va6a = AND va55(0xffffffffffffffffffffffffffffffffffffffff), va54
    0xa6c: MSTORE va3c, va6a
    0xa6d: va6d(0x20) = CONST 
    0xa6f: va6f = ADD va6d(0x20), va3c
    0xa72: MSTORE va6f, v9e3
    0xa73: va73(0x20) = CONST 
    0xa75: va75 = ADD va73(0x20), va6f
    0xa7a: va7a(0x20) = CONST 
    0xa7c: va7c(0x40) = CONST 
    0xa7e: va7e = MLOAD va7c(0x40)
    0xa81: va81 = SUB va75, va7e
    0xa83: va83(0x0) = CONST 
    0xa87: va87 = EXTCODESIZE v9fe
    0xa88: va88 = ISZERO va87
    0xa89: va89 = ISZERO va88
    0xa8a: va8a(0xa92) = CONST 
    0xa8d: JUMPI va8a(0xa92), va89

    Begin block 0xa8e
    prev=[0x9db], succ=[]
    =================================
    0xa8e: va8e(0x0) = CONST 
    0xa91: REVERT va8e(0x0), va8e(0x0)

    Begin block 0xa92
    prev=[0x9db], succ=[0xa9f, 0xaa3]
    =================================
    0xa93: va93(0x2c6) = CONST 
    0xa96: va96 = GAS 
    0xa97: va97 = SUB va96, va93(0x2c6)
    0xa98: va98 = CALL va97, v9fe, va83(0x0), va7e, va81, va7e, va7a(0x20)
    0xa99: va99 = ISZERO va98
    0xa9a: va9a = ISZERO va99
    0xa9b: va9b(0xaa3) = CONST 
    0xa9e: JUMPI va9b(0xaa3), va9a

    Begin block 0xa9f
    prev=[0xa92], succ=[]
    =================================
    0xa9f: va9f(0x0) = CONST 
    0xaa2: REVERT va9f(0x0), va9f(0x0)

    Begin block 0xaa3
    prev=[0xa92], succ=[0xab4, 0xab8]
    =================================
    0xaa7: vaa7(0x40) = CONST 
    0xaa9: vaa9 = MLOAD vaa7(0x40)
    0xaab: vaab = MLOAD vaa9
    0xaae: vaae = ISZERO vaab
    0xaaf: vaaf = ISZERO vaae
    0xab0: vab0(0xab8) = CONST 
    0xab3: JUMPI vab0(0xab8), vaaf

    Begin block 0xab4
    prev=[0xaa3], succ=[]
    =================================
    0xab4: vab4(0x0) = CONST 
    0xab7: REVERT vab4(0x0), vab4(0x0)

    Begin block 0xab8
    prev=[0xaa3], succ=[]
    =================================
    0xabc: RETURNPRIVATE v8a7arg1

}

function 0xb09(vb09arg0) private {
    Begin block 0xb09
    prev=[], succ=[0xb23, 0xb27]
    =================================
    0xb0a: vb0a(0x0) = CONST 
    0xb0c: vb0c(0x1) = CONST 
    0xb0e: vb0e(0x0) = CONST 
    0xb11: vb11 = SLOAD vb0c(0x1)
    0xb13: vb13(0x100) = CONST 
    0xb16: vb16(0x1) = EXP vb13(0x100), vb0e(0x0)
    0xb18: vb18 = DIV vb11, vb16(0x1)
    0xb19: vb19(0xff) = CONST 
    0xb1b: vb1b = AND vb19(0xff), vb18
    0xb1c: vb1c = ISZERO vb1b
    0xb1d: vb1d = ISZERO vb1c
    0xb1e: vb1e = ISZERO vb1d
    0xb1f: vb1f(0xb27) = CONST 
    0xb22: JUMPI vb1f(0xb27), vb1e

    Begin block 0xb23
    prev=[0xb09], succ=[]
    =================================
    0xb23: vb23(0x0) = CONST 
    0xb26: REVERT vb23(0x0), vb23(0x0)

    Begin block 0xb27
    prev=[0xb09], succ=[0xbe8, 0xbec]
    =================================
    0xb28: vb28(0x0) = CONST 
    0xb2b: vb2b = CALLER 
    0xb2c: vb2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb41: vb41 = AND vb2c(0xffffffffffffffffffffffffffffffffffffffff), vb2b
    0xb42: vb42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb57: vb57 = AND vb42(0xffffffffffffffffffffffffffffffffffffffff), vb41
    0xb59: MSTORE vb28(0x0), vb57
    0xb5a: vb5a(0x20) = CONST 
    0xb5c: vb5c(0x20) = ADD vb5a(0x20), vb28(0x0)
    0xb5f: MSTORE vb5c(0x20), vb28(0x0)
    0xb60: vb60(0x20) = CONST 
    0xb62: vb62(0x40) = ADD vb60(0x20), vb5c(0x20)
    0xb63: vb63(0x0) = CONST 
    0xb65: vb65 = SHA3 vb63(0x0), vb62(0x40)
    0xb66: vb66 = SLOAD vb65
    0xb69: vb69(0x0) = CONST 
    0xb6c: vb6c(0x0) = CONST 
    0xb6e: vb6e = CALLER 
    0xb6f: vb6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb84: vb84 = AND vb6f(0xffffffffffffffffffffffffffffffffffffffff), vb6e
    0xb85: vb85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9a: vb9a = AND vb85(0xffffffffffffffffffffffffffffffffffffffff), vb84
    0xb9c: MSTORE vb6c(0x0), vb9a
    0xb9d: vb9d(0x20) = CONST 
    0xb9f: vb9f(0x20) = ADD vb9d(0x20), vb6c(0x0)
    0xba2: MSTORE vb9f(0x20), vb69(0x0)
    0xba3: vba3(0x20) = CONST 
    0xba5: vba5(0x40) = ADD vba3(0x20), vb9f(0x20)
    0xba6: vba6(0x0) = CONST 
    0xba8: vba8 = SHA3 vba6(0x0), vba5(0x40)
    0xbab: SSTORE vba8, vb69(0x0)
    0xbad: vbad = CALLER 
    0xbae: vbae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc3: vbc3 = AND vbae(0xffffffffffffffffffffffffffffffffffffffff), vbad
    0xbc4: vbc4(0x8fc) = CONST 
    0xbca: vbca = ISZERO vb66
    0xbcb: vbcb = MUL vbca, vbc4(0x8fc)
    0xbcd: vbcd(0x40) = CONST 
    0xbcf: vbcf = MLOAD vbcd(0x40)
    0xbd0: vbd0(0x0) = CONST 
    0xbd2: vbd2(0x40) = CONST 
    0xbd4: vbd4 = MLOAD vbd2(0x40)
    0xbd7: vbd7 = SUB vbcf, vbd4
    0xbdc: vbdc = CALL vbcb, vbc3, vb66, vbd4, vbd7, vbd4, vbd0(0x0)
    0xbe2: vbe2 = ISZERO vbdc
    0xbe3: vbe3 = ISZERO vbe2
    0xbe4: vbe4(0xbec) = CONST 
    0xbe7: JUMPI vbe4(0xbec), vbe3

    Begin block 0xbe8
    prev=[0xb27], succ=[]
    =================================
    0xbe8: vbe8(0x0) = CONST 
    0xbeb: REVERT vbe8(0x0), vbe8(0x0)

    Begin block 0xbec
    prev=[0xb27], succ=[]
    =================================
    0xbee: RETURNPRIVATE vb09arg0

}

function 0xcfe(vcfearg0, vcfearg1, vcfearg2) private {
    Begin block 0xcfe
    prev=[], succ=[0xd56, 0xd5a]
    =================================
    0xcff: vcff(0x7) = CONST 
    0xd01: vd01(0x0) = CONST 
    0xd04: vd04 = SLOAD vcff(0x7)
    0xd06: vd06(0x100) = CONST 
    0xd09: vd09(0x1) = EXP vd06(0x100), vd01(0x0)
    0xd0b: vd0b = DIV vd04, vd09(0x1)
    0xd0c: vd0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd21: vd21 = AND vd0c(0xffffffffffffffffffffffffffffffffffffffff), vd0b
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), vd21
    0xd38: vd38 = CALLER 
    0xd39: vd39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4e: vd4e = AND vd39(0xffffffffffffffffffffffffffffffffffffffff), vd38
    0xd4f: vd4f = EQ vd4e, vd37
    0xd50: vd50 = ISZERO vd4f
    0xd51: vd51 = ISZERO vd50
    0xd52: vd52(0xd5a) = CONST 
    0xd55: JUMPI vd52(0xd5a), vd51

    Begin block 0xd56
    prev=[0xcfe], succ=[]
    =================================
    0xd56: vd56(0x0) = CONST 
    0xd59: REVERT vd56(0x0), vd56(0x0)

    Begin block 0xd5a
    prev=[0xcfe], succ=[0xd72, 0xd76]
    =================================
    0xd5b: vd5b(0x7) = CONST 
    0xd5d: vd5d(0x14) = CONST 
    0xd60: vd60 = SLOAD vd5b(0x7)
    0xd62: vd62(0x100) = CONST 
    0xd65: vd65(0x10000000000000000000000000000000000000000) = EXP vd62(0x100), vd5d(0x14)
    0xd67: vd67 = DIV vd60, vd65(0x10000000000000000000000000000000000000000)
    0xd68: vd68(0xff) = CONST 
    0xd6a: vd6a = AND vd68(0xff), vd67
    0xd6b: vd6b = ISZERO vd6a
    0xd6c: vd6c = ISZERO vd6b
    0xd6d: vd6d = ISZERO vd6c
    0xd6e: vd6e(0xd76) = CONST 
    0xd71: JUMPI vd6e(0xd76), vd6d

    Begin block 0xd72
    prev=[0xd5a], succ=[]
    =================================
    0xd72: vd72(0x0) = CONST 
    0xd75: REVERT vd72(0x0), vd72(0x0)

    Begin block 0xd76
    prev=[0xd5a], succ=[0xdb2, 0xdb6]
    =================================
    0xd78: vd78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8d: vd8d = AND vd78(0xffffffffffffffffffffffffffffffffffffffff), vcfearg1
    0xd8e: vd8e(0x8fc) = CONST 
    0xd94: vd94 = ISZERO vcfearg0
    0xd95: vd95 = MUL vd94, vd8e(0x8fc)
    0xd97: vd97(0x40) = CONST 
    0xd99: vd99 = MLOAD vd97(0x40)
    0xd9a: vd9a(0x0) = CONST 
    0xd9c: vd9c(0x40) = CONST 
    0xd9e: vd9e = MLOAD vd9c(0x40)
    0xda1: vda1 = SUB vd99, vd9e
    0xda6: vda6 = CALL vd95, vd8d, vcfearg0, vd9e, vda1, vd9e, vd9a(0x0)
    0xdac: vdac = ISZERO vda6
    0xdad: vdad = ISZERO vdac
    0xdae: vdae(0xdb6) = CONST 
    0xdb1: JUMPI vdae(0xdb6), vdad

    Begin block 0xdb2
    prev=[0xd76], succ=[]
    =================================
    0xdb2: vdb2(0x0) = CONST 
    0xdb5: REVERT vdb2(0x0), vdb2(0x0)

    Begin block 0xdb6
    prev=[0xd76], succ=[]
    =================================
    0xdb9: RETURNPRIVATE vcfearg2

}

function 0xf5f(vf5farg0) private {
    Begin block 0xf5f
    prev=[], succ=[0xfa2, 0xfa6]
    =================================
    0xf60: vf60(0x0) = CONST 
    0xf62: vf62(0x4) = CONST 
    0xf64: vf64(0x0) = CONST 
    0xf67: vf67 = SLOAD vf62(0x4)
    0xf69: vf69(0x100) = CONST 
    0xf6c: vf6c(0x1) = EXP vf69(0x100), vf64(0x0)
    0xf6e: vf6e = DIV vf67, vf6c(0x1)
    0xf6f: vf6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf84: vf84 = AND vf6f(0xffffffffffffffffffffffffffffffffffffffff), vf6e
    0xf85: vf85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9a: vf9a = AND vf85(0xffffffffffffffffffffffffffffffffffffffff), vf84
    0xf9b: vf9b = EQ vf9a, vf60(0x0)
    0xf9c: vf9c = ISZERO vf9b
    0xf9d: vf9d = ISZERO vf9c
    0xf9e: vf9e(0xfa6) = CONST 
    0xfa1: JUMPI vf9e(0xfa6), vf9d

    Begin block 0xfa2
    prev=[0xf5f], succ=[]
    =================================
    0xfa2: vfa2(0x0) = CONST 
    0xfa5: REVERT vfa2(0x0), vfa2(0x0)

    Begin block 0xfa6
    prev=[0xf5f], succ=[0xffe, 0x1002]
    =================================
    0xfa7: vfa7(0x7) = CONST 
    0xfa9: vfa9(0x0) = CONST 
    0xfac: vfac = SLOAD vfa7(0x7)
    0xfae: vfae(0x100) = CONST 
    0xfb1: vfb1(0x1) = EXP vfae(0x100), vfa9(0x0)
    0xfb3: vfb3 = DIV vfac, vfb1(0x1)
    0xfb4: vfb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc9: vfc9 = AND vfb4(0xffffffffffffffffffffffffffffffffffffffff), vfb3
    0xfca: vfca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfdf: vfdf = AND vfca(0xffffffffffffffffffffffffffffffffffffffff), vfc9
    0xfe0: vfe0 = CALLER 
    0xfe1: vfe1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff6: vff6 = AND vfe1(0xffffffffffffffffffffffffffffffffffffffff), vfe0
    0xff7: vff7 = EQ vff6, vfdf
    0xff8: vff8 = ISZERO vff7
    0xff9: vff9 = ISZERO vff8
    0xffa: vffa(0x1002) = CONST 
    0xffd: JUMPI vffa(0x1002), vff9

    Begin block 0xffe
    prev=[0xfa6], succ=[]
    =================================
    0xffe: vffe(0x0) = CONST 
    0x1001: REVERT vffe(0x0), vffe(0x0)

    Begin block 0x1002
    prev=[0xfa6], succ=[0x101a, 0x101e]
    =================================
    0x1003: v1003(0x7) = CONST 
    0x1005: v1005(0x14) = CONST 
    0x1008: v1008 = SLOAD v1003(0x7)
    0x100a: v100a(0x100) = CONST 
    0x100d: v100d(0x10000000000000000000000000000000000000000) = EXP v100a(0x100), v1005(0x14)
    0x100f: v100f = DIV v1008, v100d(0x10000000000000000000000000000000000000000)
    0x1010: v1010(0xff) = CONST 
    0x1012: v1012 = AND v1010(0xff), v100f
    0x1013: v1013 = ISZERO v1012
    0x1014: v1014 = ISZERO v1013
    0x1015: v1015 = ISZERO v1014
    0x1016: v1016(0x101e) = CONST 
    0x1019: JUMPI v1016(0x101e), v1015

    Begin block 0x101a
    prev=[0x1002], succ=[]
    =================================
    0x101a: v101a(0x0) = CONST 
    0x101d: REVERT v101a(0x0), v101a(0x0)

    Begin block 0x101e
    prev=[0x1002], succ=[0x1079, 0x107d]
    =================================
    0x101f: v101f(0x0) = CONST 
    0x1021: v1021(0x6) = CONST 
    0x1025: SSTORE v1021(0x6), v101f(0x0)
    0x1027: v1027 = CALLER 
    0x1028: v1028(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103d: v103d = AND v1028(0xffffffffffffffffffffffffffffffffffffffff), v1027
    0x103e: v103e(0x8fc) = CONST 
    0x1041: v1041 = ADDRESS 
    0x1042: v1042(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1057: v1057 = AND v1042(0xffffffffffffffffffffffffffffffffffffffff), v1041
    0x1058: v1058 = BALANCE v1057
    0x105b: v105b = ISZERO v1058
    0x105c: v105c = MUL v105b, v103e(0x8fc)
    0x105e: v105e(0x40) = CONST 
    0x1060: v1060 = MLOAD v105e(0x40)
    0x1061: v1061(0x0) = CONST 
    0x1063: v1063(0x40) = CONST 
    0x1065: v1065 = MLOAD v1063(0x40)
    0x1068: v1068 = SUB v1060, v1065
    0x106d: v106d = CALL v105c, v103d, v1058, v1065, v1068, v1065, v1061(0x0)
    0x1073: v1073 = ISZERO v106d
    0x1074: v1074 = ISZERO v1073
    0x1075: v1075(0x107d) = CONST 
    0x1078: JUMPI v1075(0x107d), v1074

    Begin block 0x1079
    prev=[0x101e], succ=[]
    =================================
    0x1079: v1079(0x0) = CONST 
    0x107c: REVERT v1079(0x0), v1079(0x0)

    Begin block 0x107d
    prev=[0x101e], succ=[]
    =================================
    0x107e: RETURNPRIVATE vf5farg0

}

