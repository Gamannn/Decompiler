// ---- Gigahorse recovered facts ----
// Contract: b05_contract_028
// Public functions (16):
//   fallback()  [0x00000000]
//   makeSale(uint256)  [0x364083f4]
//   owner()  [0x8da5cb5b]
//   relayContractAddress()  [0xdfa93d64]
//   saleFee()  [0x178021e3]
//   setRelayContractAddress(address)  [0x2d2bcd37]
//   setSaleFee(uint256)  [0xbdcafc55]
//   setTokenContractAddress(address)  [0xb23d4854]
//   setTokenReward(uint256)  [0x4fe01d38]
//   setWithdrawAddress(address)  [0x3ab1a494]
//   tokenContractAddress()  [0x82edaf94]
//   tokenReward()  [0x6e66f6e9]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferOwnership(address)  [0xf2fde38b]
//   version()  [0x54fd4d50]
//   withdrawEther()  [0x7362377b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
// Access-guarded functions (7):
//   setRelayContractAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setSaleFee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setTokenContractAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setTokenReward(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setWithdrawAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x21668]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x17668: v17668(0x21668) = CONST 
    0x17688: JUMPI v17668(0x21668), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x16c68]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x178021e3) = CONST 
    0x3c: v3c = EQ v37(0x178021e3), v35
    0x18068: v18068(0x16c68) = CONST 
    0x18088: JUMPI v18068(0x16c68), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x22068]
    =================================
    0x42: v42(0x2d2bcd37) = CONST 
    0x47: v47 = EQ v42(0x2d2bcd37), v35
    0x18a68: v18a68(0x22068) = CONST 
    0x18a88: JUMPI v18a68(0x22068), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x22a68]
    =================================
    0x4d: v4d(0x364083f4) = CONST 
    0x52: v52 = EQ v4d(0x364083f4), v35
    0x19468: v19468(0x22a68) = CONST 
    0x19488: JUMPI v19468(0x22a68), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x23468]
    =================================
    0x58: v58(0x3ab1a494) = CONST 
    0x5d: v5d = EQ v58(0x3ab1a494), v35
    0x19e68: v19e68(0x23468) = CONST 
    0x19e88: JUMPI v19e68(0x23468), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x23e68]
    =================================
    0x63: v63(0x4fe01d38) = CONST 
    0x68: v68 = EQ v63(0x4fe01d38), v35
    0x1a868: v1a868(0x23e68) = CONST 
    0x1a888: JUMPI v1a868(0x23e68), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x24868]
    =================================
    0x6e: v6e(0x54fd4d50) = CONST 
    0x73: v73 = EQ v6e(0x54fd4d50), v35
    0x1b268: v1b268(0x24868) = CONST 
    0x1b288: JUMPI v1b268(0x24868), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x25268]
    =================================
    0x79: v79(0x6e66f6e9) = CONST 
    0x7e: v7e = EQ v79(0x6e66f6e9), v35
    0x1bc68: v1bc68(0x25268) = CONST 
    0x1bc88: JUMPI v1bc68(0x25268), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x25c68]
    =================================
    0x84: v84(0x7362377b) = CONST 
    0x89: v89 = EQ v84(0x7362377b), v35
    0x1c668: v1c668(0x25c68) = CONST 
    0x1c688: JUMPI v1c668(0x25c68), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x26668]
    =================================
    0x8f: v8f(0x82edaf94) = CONST 
    0x94: v94 = EQ v8f(0x82edaf94), v35
    0x1d068: v1d068(0x26668) = CONST 
    0x1d088: JUMPI v1d068(0x26668), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x27068]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x1da68: v1da68(0x27068) = CONST 
    0x1da88: JUMPI v1da68(0x27068), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x27a68]
    =================================
    0xa5: va5(0xb23d4854) = CONST 
    0xaa: vaa = EQ va5(0xb23d4854), v35
    0x1e468: v1e468(0x27a68) = CONST 
    0x1e488: JUMPI v1e468(0x27a68), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x28468]
    =================================
    0xb0: vb0(0xbdcafc55) = CONST 
    0xb5: vb5 = EQ vb0(0xbdcafc55), v35
    0x1ee68: v1ee68(0x28468) = CONST 
    0x1ee88: JUMPI v1ee68(0x28468), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x28e68]
    =================================
    0xbb: vbb(0xdc39d06d) = CONST 
    0xc0: vc0 = EQ vbb(0xdc39d06d), v35
    0x1f868: v1f868(0x28e68) = CONST 
    0x1f888: JUMPI v1f868(0x28e68), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x29868]
    =================================
    0xc6: vc6(0xdfa93d64) = CONST 
    0xcb: vcb = EQ vc6(0xdfa93d64), v35
    0x20268: v20268(0x29868) = CONST 
    0x20288: JUMPI v20268(0x29868), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0x21668, 0x2a268]
    =================================
    0xd1: vd1(0xf2fde38b) = CONST 
    0xd6: vd6 = EQ vd1(0xf2fde38b), v35
    0x20c68: v20c68(0x2a268) = CONST 
    0x20c88: JUMPI v20c68(0x2a268), vd6

    Begin block 0x21668
    prev=[0x0, 0xd0], succ=[]
    =================================
    0x21688: v21688(0xdb) = CONST 
    0x216a8: CALLPRIVATE v21688(0xdb)

    Begin block 0x2a268
    prev=[0xd0], succ=[]
    =================================
    0x2a288: v2a288(0x425) = CONST 
    0x2a2a8: CALLPRIVATE v2a288(0x425)

    Begin block 0x29868
    prev=[0xc5], succ=[]
    =================================
    0x29888: v29888(0x3ce) = CONST 
    0x298a8: CALLPRIVATE v29888(0x3ce)

    Begin block 0x28e68
    prev=[0xba], succ=[]
    =================================
    0x28e88: v28e88(0x369) = CONST 
    0x28ea8: CALLPRIVATE v28e88(0x369)

    Begin block 0x28468
    prev=[0xaf], succ=[]
    =================================
    0x28488: v28488(0x33c) = CONST 
    0x284a8: CALLPRIVATE v28488(0x33c)

    Begin block 0x27a68
    prev=[0xa4], succ=[]
    =================================
    0x27a88: v27a88(0x2f9) = CONST 
    0x27aa8: CALLPRIVATE v27a88(0x2f9)

    Begin block 0x27068
    prev=[0x99], succ=[]
    =================================
    0x27088: v27088(0x2a2) = CONST 
    0x270a8: CALLPRIVATE v27088(0x2a2)

    Begin block 0x26668
    prev=[0x8e], succ=[]
    =================================
    0x26688: v26688(0x24b) = CONST 
    0x266a8: CALLPRIVATE v26688(0x24b)

    Begin block 0x25c68
    prev=[0x83], succ=[]
    =================================
    0x25c88: v25c88(0x234) = CONST 
    0x25ca8: CALLPRIVATE v25c88(0x234)

    Begin block 0x25268
    prev=[0x78], succ=[]
    =================================
    0x25288: v25288(0x209) = CONST 
    0x252a8: CALLPRIVATE v25288(0x209)

    Begin block 0x24868
    prev=[0x6d], succ=[]
    =================================
    0x24888: v24888(0x1de) = CONST 
    0x248a8: CALLPRIVATE v24888(0x1de)

    Begin block 0x23e68
    prev=[0x62], succ=[]
    =================================
    0x23e88: v23e88(0x1b1) = CONST 
    0x23ea8: CALLPRIVATE v23e88(0x1b1)

    Begin block 0x23468
    prev=[0x57], succ=[]
    =================================
    0x23488: v23488(0x16e) = CONST 
    0x234a8: CALLPRIVATE v23488(0x16e)

    Begin block 0x22a68
    prev=[0x4c], succ=[]
    =================================
    0x22a88: v22a88(0x14e) = CONST 
    0x22aa8: CALLPRIVATE v22a88(0x14e)

    Begin block 0x22068
    prev=[0x41], succ=[]
    =================================
    0x22088: v22088(0x10b) = CONST 
    0x220a8: CALLPRIVATE v22088(0x10b)

    Begin block 0x16c68
    prev=[0xd], succ=[]
    =================================
    0x16c88: v16c88(0xe0) = CONST 
    0x16ca8: CALLPRIVATE v16c88(0xe0)

}

function 0x1034(v1034arg0, v1034arg1) private {
    Begin block 0x1034
    prev=[], succ=[0x10bf, 0x10c3]
    =================================
    0x1035: v1035(0x0) = CONST 
    0x1038: v1038(0x0) = CONST 
    0x103b: v103b(0x4) = CONST 
    0x103d: v103d(0x0) = CONST 
    0x1040: v1040 = SLOAD v103b(0x4)
    0x1042: v1042(0x100) = CONST 
    0x1045: v1045(0x1) = EXP v1042(0x100), v103d(0x0)
    0x1047: v1047 = DIV v1040, v1045(0x1)
    0x1048: v1048(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105d: v105d = AND v1048(0xffffffffffffffffffffffffffffffffffffffff), v1047
    0x1061: v1061(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1076: v1076 = AND v1061(0xffffffffffffffffffffffffffffffffffffffff), v105d
    0x1077: v1077(0x8da5cb5b) = CONST 
    0x107c: v107c(0x40) = CONST 
    0x107e: v107e = MLOAD v107c(0x40)
    0x1080: v1080(0xffffffff) = CONST 
    0x1085: v1085(0x8da5cb5b) = AND v1080(0xffffffff), v1077(0x8da5cb5b)
    0x1086: v1086(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x10a4: v10a4(0x8da5cb5b00000000000000000000000000000000000000000000000000000000) = MUL v1086(0x100000000000000000000000000000000000000000000000000000000), v1085(0x8da5cb5b)
    0x10a6: MSTORE v107e, v10a4(0x8da5cb5b00000000000000000000000000000000000000000000000000000000)
    0x10a7: v10a7(0x4) = CONST 
    0x10a9: v10a9 = ADD v10a7(0x4), v107e
    0x10aa: v10aa(0x20) = CONST 
    0x10ac: v10ac(0x40) = CONST 
    0x10ae: v10ae = MLOAD v10ac(0x40)
    0x10b1: v10b1 = SUB v10a9, v10ae
    0x10b3: v10b3(0x0) = CONST 
    0x10b7: v10b7 = EXTCODESIZE v1076
    0x10b8: v10b8 = ISZERO v10b7
    0x10ba: v10ba = ISZERO v10b8
    0x10bb: v10bb(0x10c3) = CONST 
    0x10be: JUMPI v10bb(0x10c3), v10ba

    Begin block 0x10bf
    prev=[0x1034], succ=[]
    =================================
    0x10bf: v10bf(0x0) = CONST 
    0x10c2: REVERT v10bf(0x0), v10bf(0x0)

    Begin block 0x10c3
    prev=[0x1034], succ=[0x10ce, 0x10d7]
    =================================
    0x10c5: v10c5 = GAS 
    0x10c6: v10c6 = CALL v10c5, v1076, v10b3(0x0), v10ae, v10b1, v10ae, v10aa(0x20)
    0x10c7: v10c7 = ISZERO v10c6
    0x10c9: v10c9 = ISZERO v10c7
    0x10ca: v10ca(0x10d7) = CONST 
    0x10cd: JUMPI v10ca(0x10d7), v10c9

    Begin block 0x10ce
    prev=[0x10c3], succ=[]
    =================================
    0x10ce: v10ce = RETURNDATASIZE 
    0x10cf: v10cf(0x0) = CONST 
    0x10d2: RETURNDATACOPY v10cf(0x0), v10cf(0x0), v10ce
    0x10d3: v10d3 = RETURNDATASIZE 
    0x10d4: v10d4(0x0) = CONST 
    0x10d6: REVERT v10d4(0x0), v10d3

    Begin block 0x10d7
    prev=[0x10c3], succ=[0x10e9, 0x10ed]
    =================================
    0x10dc: v10dc(0x40) = CONST 
    0x10de: v10de = MLOAD v10dc(0x40)
    0x10df: v10df = RETURNDATASIZE 
    0x10e0: v10e0(0x20) = CONST 
    0x10e3: v10e3 = LT v10df, v10e0(0x20)
    0x10e4: v10e4 = ISZERO v10e3
    0x10e5: v10e5(0x10ed) = CONST 
    0x10e8: JUMPI v10e5(0x10ed), v10e4

    Begin block 0x10e9
    prev=[0x10d7], succ=[]
    =================================
    0x10e9: v10e9(0x0) = CONST 
    0x10ec: REVERT v10e9(0x0), v10e9(0x0)

    Begin block 0x10ed
    prev=[0x10d7], succ=[0x1197, 0x119b]
    =================================
    0x10ef: v10ef = ADD v10de, v10df
    0x10f3: v10f3 = MLOAD v10de
    0x10f5: v10f5(0x20) = CONST 
    0x10f7: v10f7 = ADD v10f5(0x20), v10de
    0x1102: v1102(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1117: v1117 = AND v1102(0xffffffffffffffffffffffffffffffffffffffff), v105d
    0x1118: v1118(0x70a08231) = CONST 
    0x111e: v111e(0x40) = CONST 
    0x1120: v1120 = MLOAD v111e(0x40)
    0x1122: v1122(0xffffffff) = CONST 
    0x1127: v1127(0x70a08231) = AND v1122(0xffffffff), v1118(0x70a08231)
    0x1128: v1128(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1146: v1146(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1128(0x100000000000000000000000000000000000000000000000000000000), v1127(0x70a08231)
    0x1148: MSTORE v1120, v1146(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1149: v1149(0x4) = CONST 
    0x114b: v114b = ADD v1149(0x4), v1120
    0x114e: v114e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1163: v1163 = AND v114e(0xffffffffffffffffffffffffffffffffffffffff), v10f3
    0x1164: v1164(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1179: v1179 = AND v1164(0xffffffffffffffffffffffffffffffffffffffff), v1163
    0x117b: MSTORE v114b, v1179
    0x117c: v117c(0x20) = CONST 
    0x117e: v117e = ADD v117c(0x20), v114b
    0x1182: v1182(0x20) = CONST 
    0x1184: v1184(0x40) = CONST 
    0x1186: v1186 = MLOAD v1184(0x40)
    0x1189: v1189 = SUB v117e, v1186
    0x118b: v118b(0x0) = CONST 
    0x118f: v118f = EXTCODESIZE v1117
    0x1190: v1190 = ISZERO v118f
    0x1192: v1192 = ISZERO v1190
    0x1193: v1193(0x119b) = CONST 
    0x1196: JUMPI v1193(0x119b), v1192

    Begin block 0x1197
    prev=[0x10ed], succ=[]
    =================================
    0x1197: v1197(0x0) = CONST 
    0x119a: REVERT v1197(0x0), v1197(0x0)

    Begin block 0x119b
    prev=[0x10ed], succ=[0x11a6, 0x11af]
    =================================
    0x119d: v119d = GAS 
    0x119e: v119e = CALL v119d, v1117, v118b(0x0), v1186, v1189, v1186, v1182(0x20)
    0x119f: v119f = ISZERO v119e
    0x11a1: v11a1 = ISZERO v119f
    0x11a2: v11a2(0x11af) = CONST 
    0x11a5: JUMPI v11a2(0x11af), v11a1

    Begin block 0x11a6
    prev=[0x119b], succ=[]
    =================================
    0x11a6: v11a6 = RETURNDATASIZE 
    0x11a7: v11a7(0x0) = CONST 
    0x11aa: RETURNDATACOPY v11a7(0x0), v11a7(0x0), v11a6
    0x11ab: v11ab = RETURNDATASIZE 
    0x11ac: v11ac(0x0) = CONST 
    0x11ae: REVERT v11ac(0x0), v11ab

    Begin block 0x11af
    prev=[0x119b], succ=[0x11c1, 0x11c5]
    =================================
    0x11b4: v11b4(0x40) = CONST 
    0x11b6: v11b6 = MLOAD v11b4(0x40)
    0x11b7: v11b7 = RETURNDATASIZE 
    0x11b8: v11b8(0x20) = CONST 
    0x11bb: v11bb = LT v11b7, v11b8(0x20)
    0x11bc: v11bc = ISZERO v11bb
    0x11bd: v11bd(0x11c5) = CONST 
    0x11c0: JUMPI v11bd(0x11c5), v11bc

    Begin block 0x11c1
    prev=[0x11af], succ=[]
    =================================
    0x11c1: v11c1(0x0) = CONST 
    0x11c4: REVERT v11c1(0x0), v11c1(0x0)

    Begin block 0x11c5
    prev=[0x11af], succ=[0x12a3, 0x12a7]
    =================================
    0x11c7: v11c7 = ADD v11b6, v11b7
    0x11cb: v11cb = MLOAD v11b6
    0x11cd: v11cd(0x20) = CONST 
    0x11cf: v11cf = ADD v11cd(0x20), v11b6
    0x11da: v11da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ef: v11ef = AND v11da(0xffffffffffffffffffffffffffffffffffffffff), v105d
    0x11f0: v11f0(0xdd62ed3e) = CONST 
    0x11f6: v11f6 = ADDRESS 
    0x11f7: v11f7(0x40) = CONST 
    0x11f9: v11f9 = MLOAD v11f7(0x40)
    0x11fb: v11fb(0xffffffff) = CONST 
    0x1200: v1200(0xdd62ed3e) = AND v11fb(0xffffffff), v11f0(0xdd62ed3e)
    0x1201: v1201(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x121f: v121f(0xdd62ed3e00000000000000000000000000000000000000000000000000000000) = MUL v1201(0x100000000000000000000000000000000000000000000000000000000), v1200(0xdd62ed3e)
    0x1221: MSTORE v11f9, v121f(0xdd62ed3e00000000000000000000000000000000000000000000000000000000)
    0x1222: v1222(0x4) = CONST 
    0x1224: v1224 = ADD v1222(0x4), v11f9
    0x1227: v1227(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123c: v123c = AND v1227(0xffffffffffffffffffffffffffffffffffffffff), v10f3
    0x123d: v123d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1252: v1252 = AND v123d(0xffffffffffffffffffffffffffffffffffffffff), v123c
    0x1254: MSTORE v1224, v1252
    0x1255: v1255(0x20) = CONST 
    0x1257: v1257 = ADD v1255(0x20), v1224
    0x1259: v1259(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126e: v126e = AND v1259(0xffffffffffffffffffffffffffffffffffffffff), v11f6
    0x126f: v126f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1284: v1284 = AND v126f(0xffffffffffffffffffffffffffffffffffffffff), v126e
    0x1286: MSTORE v1257, v1284
    0x1287: v1287(0x20) = CONST 
    0x1289: v1289 = ADD v1287(0x20), v1257
    0x128e: v128e(0x20) = CONST 
    0x1290: v1290(0x40) = CONST 
    0x1292: v1292 = MLOAD v1290(0x40)
    0x1295: v1295 = SUB v1289, v1292
    0x1297: v1297(0x0) = CONST 
    0x129b: v129b = EXTCODESIZE v11ef
    0x129c: v129c = ISZERO v129b
    0x129e: v129e = ISZERO v129c
    0x129f: v129f(0x12a7) = CONST 
    0x12a2: JUMPI v129f(0x12a7), v129e

    Begin block 0x12a3
    prev=[0x11c5], succ=[]
    =================================
    0x12a3: v12a3(0x0) = CONST 
    0x12a6: REVERT v12a3(0x0), v12a3(0x0)

    Begin block 0x12a7
    prev=[0x11c5], succ=[0x12b2, 0x12bb]
    =================================
    0x12a9: v12a9 = GAS 
    0x12aa: v12aa = CALL v12a9, v11ef, v1297(0x0), v1292, v1295, v1292, v128e(0x20)
    0x12ab: v12ab = ISZERO v12aa
    0x12ad: v12ad = ISZERO v12ab
    0x12ae: v12ae(0x12bb) = CONST 
    0x12b1: JUMPI v12ae(0x12bb), v12ad

    Begin block 0x12b2
    prev=[0x12a7], succ=[]
    =================================
    0x12b2: v12b2 = RETURNDATASIZE 
    0x12b3: v12b3(0x0) = CONST 
    0x12b6: RETURNDATACOPY v12b3(0x0), v12b3(0x0), v12b2
    0x12b7: v12b7 = RETURNDATASIZE 
    0x12b8: v12b8(0x0) = CONST 
    0x12ba: REVERT v12b8(0x0), v12b7

    Begin block 0x12bb
    prev=[0x12a7], succ=[0x12cd, 0x12d1]
    =================================
    0x12c0: v12c0(0x40) = CONST 
    0x12c2: v12c2 = MLOAD v12c0(0x40)
    0x12c3: v12c3 = RETURNDATASIZE 
    0x12c4: v12c4(0x20) = CONST 
    0x12c7: v12c7 = LT v12c3, v12c4(0x20)
    0x12c8: v12c8 = ISZERO v12c7
    0x12c9: v12c9(0x12d1) = CONST 
    0x12cc: JUMPI v12c9(0x12d1), v12c8

    Begin block 0x12cd
    prev=[0x12bb], succ=[]
    =================================
    0x12cd: v12cd(0x0) = CONST 
    0x12d0: REVERT v12cd(0x0), v12cd(0x0)

    Begin block 0x12d1
    prev=[0x12bb], succ=[0x12f1, 0x12f8]
    =================================
    0x12d3: v12d3 = ADD v12c2, v12c3
    0x12d7: v12d7 = MLOAD v12c2
    0x12d9: v12d9(0x20) = CONST 
    0x12db: v12db = ADD v12d9(0x20), v12c2
    0x12e5: v12e5(0x1) = CONST 
    0x12e7: v12e7 = SLOAD v12e5(0x1)
    0x12e9: v12e9 = LT v11cb, v12e7
    0x12ea: v12ea = ISZERO v12e9
    0x12ec: v12ec = ISZERO v12ea
    0x12ed: v12ed(0x12f8) = CONST 
    0x12f0: JUMPI v12ed(0x12f8), v12ec

    Begin block 0x12f1
    prev=[0x12d1], succ=[0x12f8]
    =================================
    0x12f2: v12f2(0x1) = CONST 
    0x12f4: v12f4 = SLOAD v12f2(0x1)
    0x12f6: v12f6 = LT v12d7, v12f4
    0x12f7: v12f7 = ISZERO v12f6
    0x50a6: v50a6(0x12f8) = CONST 
    0x50c6: JUMP v50a6(0x12f8)

    Begin block 0x12f8
    prev=[0x12d1, 0x12f1], succ=[0x12fe, 0xb5d2]
    =================================
    0x12f8_0x0: v12f8_0 = PHI v12ea, v12f7
    0x12f9: v12f9 = ISZERO v12f8_0
    0x12fa: v12fa(0xb5d2) = CONST 
    0x12fd: JUMPI v12fa(0xb5d2), v12f9

    Begin block 0x12fe
    prev=[0x12f8], succ=[0x13d2, 0x13d6]
    =================================
    0x12ff: v12ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1314: v1314 = AND v12ff(0xffffffffffffffffffffffffffffffffffffffff), v105d
    0x1315: v1315(0x23b872dd) = CONST 
    0x131c: v131c(0x1) = CONST 
    0x131e: v131e = SLOAD v131c(0x1)
    0x131f: v131f(0x40) = CONST 
    0x1321: v1321 = MLOAD v131f(0x40)
    0x1323: v1323(0xffffffff) = CONST 
    0x1328: v1328(0x23b872dd) = AND v1323(0xffffffff), v1315(0x23b872dd)
    0x1329: v1329(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1347: v1347(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v1329(0x100000000000000000000000000000000000000000000000000000000), v1328(0x23b872dd)
    0x1349: MSTORE v1321, v1347(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x134a: v134a(0x4) = CONST 
    0x134c: v134c = ADD v134a(0x4), v1321
    0x134f: v134f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1364: v1364 = AND v134f(0xffffffffffffffffffffffffffffffffffffffff), v10f3
    0x1365: v1365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137a: v137a = AND v1365(0xffffffffffffffffffffffffffffffffffffffff), v1364
    0x137c: MSTORE v134c, v137a
    0x137d: v137d(0x20) = CONST 
    0x137f: v137f = ADD v137d(0x20), v134c
    0x1381: v1381(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1396: v1396 = AND v1381(0xffffffffffffffffffffffffffffffffffffffff), v1034arg0
    0x1397: v1397(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ac: v13ac = AND v1397(0xffffffffffffffffffffffffffffffffffffffff), v1396
    0x13ae: MSTORE v137f, v13ac
    0x13af: v13af(0x20) = CONST 
    0x13b1: v13b1 = ADD v13af(0x20), v137f
    0x13b4: MSTORE v13b1, v131e
    0x13b5: v13b5(0x20) = CONST 
    0x13b7: v13b7 = ADD v13b5(0x20), v13b1
    0x13bd: v13bd(0x20) = CONST 
    0x13bf: v13bf(0x40) = CONST 
    0x13c1: v13c1 = MLOAD v13bf(0x40)
    0x13c4: v13c4 = SUB v13b7, v13c1
    0x13c6: v13c6(0x0) = CONST 
    0x13ca: v13ca = EXTCODESIZE v1314
    0x13cb: v13cb = ISZERO v13ca
    0x13cd: v13cd = ISZERO v13cb
    0x13ce: v13ce(0x13d6) = CONST 
    0x13d1: JUMPI v13ce(0x13d6), v13cd

    Begin block 0x13d2
    prev=[0x12fe], succ=[]
    =================================
    0x13d2: v13d2(0x0) = CONST 
    0x13d5: REVERT v13d2(0x0), v13d2(0x0)

    Begin block 0x13d6
    prev=[0x12fe], succ=[0x13e1, 0x13ea]
    =================================
    0x13d8: v13d8 = GAS 
    0x13d9: v13d9 = CALL v13d8, v1314, v13c6(0x0), v13c1, v13c4, v13c1, v13bd(0x20)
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
    prev=[0x13d6], succ=[0x13fc, 0x1400]
    =================================
    0x13ef: v13ef(0x40) = CONST 
    0x13f1: v13f1 = MLOAD v13ef(0x40)
    0x13f2: v13f2 = RETURNDATASIZE 
    0x13f3: v13f3(0x20) = CONST 
    0x13f6: v13f6 = LT v13f2, v13f3(0x20)
    0x13f7: v13f7 = ISZERO v13f6
    0x13f8: v13f8(0x1400) = CONST 
    0x13fb: JUMPI v13f8(0x1400), v13f7

    Begin block 0x13fc
    prev=[0x13ea], succ=[]
    =================================
    0x13fc: v13fc(0x0) = CONST 
    0x13ff: REVERT v13fc(0x0), v13fc(0x0)

    Begin block 0x1400
    prev=[0x13ea], succ=[0xb61e]
    =================================
    0x1402: v1402 = ADD v13f1, v13f2
    0x1406: v1406 = MLOAD v13f1
    0x1408: v1408(0x20) = CONST 
    0x140a: v140a = ADD v1408(0x20), v13f1
    0x5aa6: v5aa6(0xb61e) = CONST 
    0x5ac6: JUMP v5aa6(0xb61e)

    Begin block 0xb61e
    prev=[0x1400], succ=[]
    =================================
    0xb624: RETURNPRIVATE v1034arg1

    Begin block 0xb5d2
    prev=[0x12f8], succ=[]
    =================================
    0xb5d8: RETURNPRIVATE v1034arg1

}

function setRelayContractAddress(address)() public {
    Begin block 0x10b
    prev=[], succ=[0x113, 0x117]
    =================================
    0x10c: v10c = CALLVALUE 
    0x10e: v10e = ISZERO v10c
    0x10f: v10f(0x117) = CONST 
    0x112: JUMPI v10f(0x117), v10e

    Begin block 0x113
    prev=[0x10b], succ=[]
    =================================
    0x113: v113(0x0) = CONST 
    0x116: REVERT v113(0x0), v113(0x0)

    Begin block 0x117
    prev=[0x10b], succ=[0x46e]
    =================================
    0x119: v119(0x14c) = CONST 
    0x11c: v11c(0x4) = CONST 
    0x11f: v11f = CALLDATASIZE 
    0x120: v120 = SUB v11f, v11c(0x4)
    0x122: v122 = ADD v11c(0x4), v120
    0x126: v126 = CALLDATALOAD v11c(0x4)
    0x127: v127(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c: v13c = AND v127(0xffffffffffffffffffffffffffffffffffffffff), v126
    0x13e: v13e(0x20) = CONST 
    0x140: v140(0x24) = ADD v13e(0x20), v11c(0x4)
    0x148: v148(0x46e) = CONST 
    0x14b: JUMP v148(0x46e)

    Begin block 0x46e
    prev=[0x117], succ=[0x4c5, 0x4c9]
    =================================
    0x46f: v46f(0x0) = CONST 
    0x473: v473 = SLOAD v46f(0x0)
    0x475: v475(0x100) = CONST 
    0x478: v478(0x1) = EXP v475(0x100), v46f(0x0)
    0x47a: v47a = DIV v473, v478(0x1)
    0x47b: v47b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x490: v490 = AND v47b(0xffffffffffffffffffffffffffffffffffffffff), v47a
    0x491: v491(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a6: v4a6 = AND v491(0xffffffffffffffffffffffffffffffffffffffff), v490
    0x4a7: v4a7 = CALLER 
    0x4a8: v4a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bd: v4bd = AND v4a8(0xffffffffffffffffffffffffffffffffffffffff), v4a7
    0x4be: v4be = EQ v4bd, v4a6
    0x4bf: v4bf = ISZERO v4be
    0x4c0: v4c0 = ISZERO v4bf
    0x4c1: v4c1(0x4c9) = CONST 
    0x4c4: JUMPI v4c1(0x4c9), v4c0

    Begin block 0x4c5
    prev=[0x46e], succ=[]
    =================================
    0x4c5: v4c5(0x0) = CONST 
    0x4c8: REVERT v4c5(0x0), v4c5(0x0)

    Begin block 0x4c9
    prev=[0x46e], succ=[0x501, 0x505]
    =================================
    0x4ca: v4ca(0x0) = CONST 
    0x4cc: v4cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e1: v4e1(0x0) = AND v4cc(0xffffffffffffffffffffffffffffffffffffffff), v4ca(0x0)
    0x4e3: v4e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f8: v4f8 = AND v4e3(0xffffffffffffffffffffffffffffffffffffffff), v13c
    0x4f9: v4f9 = EQ v4f8, v4e1(0x0)
    0x4fa: v4fa = ISZERO v4f9
    0x4fb: v4fb = ISZERO v4fa
    0x4fc: v4fc = ISZERO v4fb
    0x4fd: v4fd(0x505) = CONST 
    0x500: JUMPI v4fd(0x505), v4fc

    Begin block 0x501
    prev=[0x4c9], succ=[]
    =================================
    0x501: v501(0x0) = CONST 
    0x504: REVERT v501(0x0), v501(0x0)

    Begin block 0x505
    prev=[0x4c9], succ=[0x14c]
    =================================
    0x507: v507(0x3) = CONST 
    0x509: v509(0x0) = CONST 
    0x50b: v50b(0x100) = CONST 
    0x50e: v50e(0x1) = EXP v50b(0x100), v509(0x0)
    0x510: v510 = SLOAD v507(0x3)
    0x512: v512(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x527: v527(0xffffffffffffffffffffffffffffffffffffffff) = MUL v512(0xffffffffffffffffffffffffffffffffffffffff), v50e(0x1)
    0x528: v528(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v527(0xffffffffffffffffffffffffffffffffffffffff)
    0x529: v529 = AND v528(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v510
    0x52c: v52c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x541: v541 = AND v52c(0xffffffffffffffffffffffffffffffffffffffff), v13c
    0x542: v542 = MUL v541, v50e(0x1)
    0x543: v543 = OR v542, v529
    0x545: SSTORE v507(0x3), v543
    0x548: JUMP v119(0x14c)

    Begin block 0x14c
    prev=[0x505], succ=[]
    =================================
    0x14d: STOP 

}

function makeSale(uint256)() public {
    Begin block 0x14e
    prev=[], succ=[0x16c]
    =================================
    0x14f: v14f(0x16c) = CONST 
    0x152: v152(0x4) = CONST 
    0x155: v155 = CALLDATASIZE 
    0x156: v156 = SUB v155, v152(0x4)
    0x158: v158 = ADD v152(0x4), v156
    0x15c: v15c = CALLDATALOAD v152(0x4)
    0x15e: v15e(0x20) = CONST 
    0x160: v160(0x24) = ADD v15e(0x20), v152(0x4)
    0x168: v168(0x549) = CONST 
    0x16b: CALLPRIVATE v168(0x549), v15c, v14f(0x16c)

    Begin block 0x16c
    prev=[0x14e], succ=[]
    =================================
    0x16d: STOP 

}

function setWithdrawAddress(address)() public {
    Begin block 0x16e
    prev=[], succ=[0x176, 0x17a]
    =================================
    0x16f: v16f = CALLVALUE 
    0x171: v171 = ISZERO v16f
    0x172: v172(0x17a) = CONST 
    0x175: JUMPI v172(0x17a), v171

    Begin block 0x176
    prev=[0x16e], succ=[]
    =================================
    0x176: v176(0x0) = CONST 
    0x179: REVERT v176(0x0), v176(0x0)

    Begin block 0x17a
    prev=[0x16e], succ=[0x931]
    =================================
    0x17c: v17c(0x1af) = CONST 
    0x17f: v17f(0x4) = CONST 
    0x182: v182 = CALLDATASIZE 
    0x183: v183 = SUB v182, v17f(0x4)
    0x185: v185 = ADD v17f(0x4), v183
    0x189: v189 = CALLDATALOAD v17f(0x4)
    0x18a: v18a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f: v19f = AND v18a(0xffffffffffffffffffffffffffffffffffffffff), v189
    0x1a1: v1a1(0x20) = CONST 
    0x1a3: v1a3(0x24) = ADD v1a1(0x20), v17f(0x4)
    0x1ab: v1ab(0x931) = CONST 
    0x1ae: JUMP v1ab(0x931)

    Begin block 0x931
    prev=[0x17a], succ=[0x988, 0x98c]
    =================================
    0x932: v932(0x0) = CONST 
    0x936: v936 = SLOAD v932(0x0)
    0x938: v938(0x100) = CONST 
    0x93b: v93b(0x1) = EXP v938(0x100), v932(0x0)
    0x93d: v93d = DIV v936, v93b(0x1)
    0x93e: v93e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x953: v953 = AND v93e(0xffffffffffffffffffffffffffffffffffffffff), v93d
    0x954: v954(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x969: v969 = AND v954(0xffffffffffffffffffffffffffffffffffffffff), v953
    0x96a: v96a = CALLER 
    0x96b: v96b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x980: v980 = AND v96b(0xffffffffffffffffffffffffffffffffffffffff), v96a
    0x981: v981 = EQ v980, v969
    0x982: v982 = ISZERO v981
    0x983: v983 = ISZERO v982
    0x984: v984(0x98c) = CONST 
    0x987: JUMPI v984(0x98c), v983

    Begin block 0x988
    prev=[0x931], succ=[]
    =================================
    0x988: v988(0x0) = CONST 
    0x98b: REVERT v988(0x0), v988(0x0)

    Begin block 0x98c
    prev=[0x931], succ=[0x9c4, 0x9c8]
    =================================
    0x98d: v98d(0x0) = CONST 
    0x98f: v98f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a4: v9a4(0x0) = AND v98f(0xffffffffffffffffffffffffffffffffffffffff), v98d(0x0)
    0x9a6: v9a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bb: v9bb = AND v9a6(0xffffffffffffffffffffffffffffffffffffffff), v19f
    0x9bc: v9bc = EQ v9bb, v9a4(0x0)
    0x9bd: v9bd = ISZERO v9bc
    0x9be: v9be = ISZERO v9bd
    0x9bf: v9bf = ISZERO v9be
    0x9c0: v9c0(0x9c8) = CONST 
    0x9c3: JUMPI v9c0(0x9c8), v9bf

    Begin block 0x9c4
    prev=[0x98c], succ=[]
    =================================
    0x9c4: v9c4(0x0) = CONST 
    0x9c7: REVERT v9c4(0x0), v9c4(0x0)

    Begin block 0x9c8
    prev=[0x98c], succ=[0x1af]
    =================================
    0x9ca: v9ca(0x6) = CONST 
    0x9cc: v9cc(0x0) = CONST 
    0x9ce: v9ce(0x100) = CONST 
    0x9d1: v9d1(0x1) = EXP v9ce(0x100), v9cc(0x0)
    0x9d3: v9d3 = SLOAD v9ca(0x6)
    0x9d5: v9d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ea: v9ea(0xffffffffffffffffffffffffffffffffffffffff) = MUL v9d5(0xffffffffffffffffffffffffffffffffffffffff), v9d1(0x1)
    0x9eb: v9eb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v9ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ec: v9ec = AND v9eb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v9d3
    0x9ef: v9ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa04: va04 = AND v9ef(0xffffffffffffffffffffffffffffffffffffffff), v19f
    0xa05: va05 = MUL va04, v9d1(0x1)
    0xa06: va06 = OR va05, v9ec
    0xa08: SSTORE v9ca(0x6), va06
    0xa0b: JUMP v17c(0x1af)

    Begin block 0x1af
    prev=[0x9c8], succ=[]
    =================================
    0x1b0: STOP 

}

function setTokenReward(uint256)() public {
    Begin block 0x1b1
    prev=[], succ=[0x1b9, 0x1bd]
    =================================
    0x1b2: v1b2 = CALLVALUE 
    0x1b4: v1b4 = ISZERO v1b2
    0x1b5: v1b5(0x1bd) = CONST 
    0x1b8: JUMPI v1b5(0x1bd), v1b4

    Begin block 0x1b9
    prev=[0x1b1], succ=[]
    =================================
    0x1b9: v1b9(0x0) = CONST 
    0x1bc: REVERT v1b9(0x0), v1b9(0x0)

    Begin block 0x1bd
    prev=[0x1b1], succ=[0xa0c]
    =================================
    0x1bf: v1bf(0x1dc) = CONST 
    0x1c2: v1c2(0x4) = CONST 
    0x1c5: v1c5 = CALLDATASIZE 
    0x1c6: v1c6 = SUB v1c5, v1c2(0x4)
    0x1c8: v1c8 = ADD v1c2(0x4), v1c6
    0x1cc: v1cc = CALLDATALOAD v1c2(0x4)
    0x1ce: v1ce(0x20) = CONST 
    0x1d0: v1d0(0x24) = ADD v1ce(0x20), v1c2(0x4)
    0x1d8: v1d8(0xa0c) = CONST 
    0x1db: JUMP v1d8(0xa0c)

    Begin block 0xa0c
    prev=[0x1bd], succ=[0xa63, 0xa67]
    =================================
    0xa0d: va0d(0x0) = CONST 
    0xa11: va11 = SLOAD va0d(0x0)
    0xa13: va13(0x100) = CONST 
    0xa16: va16(0x1) = EXP va13(0x100), va0d(0x0)
    0xa18: va18 = DIV va11, va16(0x1)
    0xa19: va19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2e: va2e = AND va19(0xffffffffffffffffffffffffffffffffffffffff), va18
    0xa2f: va2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa44: va44 = AND va2f(0xffffffffffffffffffffffffffffffffffffffff), va2e
    0xa45: va45 = CALLER 
    0xa46: va46(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5b: va5b = AND va46(0xffffffffffffffffffffffffffffffffffffffff), va45
    0xa5c: va5c = EQ va5b, va44
    0xa5d: va5d = ISZERO va5c
    0xa5e: va5e = ISZERO va5d
    0xa5f: va5f(0xa67) = CONST 
    0xa62: JUMPI va5f(0xa67), va5e

    Begin block 0xa63
    prev=[0xa0c], succ=[]
    =================================
    0xa63: va63(0x0) = CONST 
    0xa66: REVERT va63(0x0), va63(0x0)

    Begin block 0xa67
    prev=[0xa0c], succ=[0x1dc]
    =================================
    0xa69: va69(0x1) = CONST 
    0xa6d: SSTORE va69(0x1), v1cc
    0xa70: JUMP v1bf(0x1dc)

    Begin block 0x1dc
    prev=[0xa67], succ=[]
    =================================
    0x1dd: STOP 

}

function version()() public {
    Begin block 0x1de
    prev=[], succ=[0x1e6, 0x1ea]
    =================================
    0x1df: v1df = CALLVALUE 
    0x1e1: v1e1 = ISZERO v1df
    0x1e2: v1e2(0x1ea) = CONST 
    0x1e5: JUMPI v1e2(0x1ea), v1e1

    Begin block 0x1e6
    prev=[0x1de], succ=[]
    =================================
    0x1e6: v1e6(0x0) = CONST 
    0x1e9: REVERT v1e6(0x0), v1e6(0x0)

    Begin block 0x1ea
    prev=[0x1de], succ=[0xa71]
    =================================
    0x1ec: v1ec(0x1f3) = CONST 
    0x1ef: v1ef(0xa71) = CONST 
    0x1f2: JUMP v1ef(0xa71)

    Begin block 0xa71
    prev=[0x1ea], succ=[0x1f3]
    =================================
    0xa72: va72(0x5) = CONST 
    0xa74: va74 = SLOAD va72(0x5)
    0xa76: JUMP v1ec(0x1f3)

    Begin block 0x1f3
    prev=[0xa71], succ=[]
    =================================
    0x1f4: v1f4(0x40) = CONST 
    0x1f6: v1f6 = MLOAD v1f4(0x40)
    0x1fa: MSTORE v1f6, va74
    0x1fb: v1fb(0x20) = CONST 
    0x1fd: v1fd = ADD v1fb(0x20), v1f6
    0x201: v201(0x40) = CONST 
    0x203: v203 = MLOAD v201(0x40)
    0x206: v206 = SUB v1fd, v203
    0x208: RETURN v203, v206

}

function tokenReward()() public {
    Begin block 0x209
    prev=[], succ=[0x211, 0x215]
    =================================
    0x20a: v20a = CALLVALUE 
    0x20c: v20c = ISZERO v20a
    0x20d: v20d(0x215) = CONST 
    0x210: JUMPI v20d(0x215), v20c

    Begin block 0x211
    prev=[0x209], succ=[]
    =================================
    0x211: v211(0x0) = CONST 
    0x214: REVERT v211(0x0), v211(0x0)

    Begin block 0x215
    prev=[0x209], succ=[0xa77]
    =================================
    0x217: v217(0x21e) = CONST 
    0x21a: v21a(0xa77) = CONST 
    0x21d: JUMP v21a(0xa77)

    Begin block 0xa77
    prev=[0x215], succ=[0x21e]
    =================================
    0xa78: va78(0x1) = CONST 
    0xa7a: va7a = SLOAD va78(0x1)
    0xa7c: JUMP v217(0x21e)

    Begin block 0x21e
    prev=[0xa77], succ=[]
    =================================
    0x21f: v21f(0x40) = CONST 
    0x221: v221 = MLOAD v21f(0x40)
    0x225: MSTORE v221, va7a
    0x226: v226(0x20) = CONST 
    0x228: v228 = ADD v226(0x20), v221
    0x22c: v22c(0x40) = CONST 
    0x22e: v22e = MLOAD v22c(0x40)
    0x231: v231 = SUB v228, v22e
    0x233: RETURN v22e, v231

}

function withdrawEther()() public {
    Begin block 0x234
    prev=[], succ=[0x23c, 0x240]
    =================================
    0x235: v235 = CALLVALUE 
    0x237: v237 = ISZERO v235
    0x238: v238(0x240) = CONST 
    0x23b: JUMPI v238(0x240), v237

    Begin block 0x23c
    prev=[0x234], succ=[]
    =================================
    0x23c: v23c(0x0) = CONST 
    0x23f: REVERT v23c(0x0), v23c(0x0)

    Begin block 0x240
    prev=[0x234], succ=[0x249]
    =================================
    0x242: v242(0x249) = CONST 
    0x245: v245(0xa7d) = CONST 
    0x248: CALLPRIVATE v245(0xa7d), v242(0x249)

    Begin block 0x249
    prev=[0x240], succ=[]
    =================================
    0x24a: STOP 

}

function tokenContractAddress()() public {
    Begin block 0x24b
    prev=[], succ=[0x253, 0x257]
    =================================
    0x24c: v24c = CALLVALUE 
    0x24e: v24e = ISZERO v24c
    0x24f: v24f(0x257) = CONST 
    0x252: JUMPI v24f(0x257), v24e

    Begin block 0x253
    prev=[0x24b], succ=[]
    =================================
    0x253: v253(0x0) = CONST 
    0x256: REVERT v253(0x0), v253(0x0)

    Begin block 0x257
    prev=[0x24b], succ=[0xb5b]
    =================================
    0x259: v259(0x260) = CONST 
    0x25c: v25c(0xb5b) = CONST 
    0x25f: JUMP v25c(0xb5b)

    Begin block 0xb5b
    prev=[0x257], succ=[0x260]
    =================================
    0xb5c: vb5c(0x4) = CONST 
    0xb5e: vb5e(0x0) = CONST 
    0xb61: vb61 = SLOAD vb5c(0x4)
    0xb63: vb63(0x100) = CONST 
    0xb66: vb66(0x1) = EXP vb63(0x100), vb5e(0x0)
    0xb68: vb68 = DIV vb61, vb66(0x1)
    0xb69: vb69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7e: vb7e = AND vb69(0xffffffffffffffffffffffffffffffffffffffff), vb68
    0xb80: JUMP v259(0x260)

    Begin block 0x260
    prev=[0xb5b], succ=[]
    =================================
    0x261: v261(0x40) = CONST 
    0x263: v263 = MLOAD v261(0x40)
    0x266: v266(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27b: v27b = AND v266(0xffffffffffffffffffffffffffffffffffffffff), vb7e
    0x27c: v27c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x291: v291 = AND v27c(0xffffffffffffffffffffffffffffffffffffffff), v27b
    0x293: MSTORE v263, v291
    0x294: v294(0x20) = CONST 
    0x296: v296 = ADD v294(0x20), v263
    0x29a: v29a(0x40) = CONST 
    0x29c: v29c = MLOAD v29a(0x40)
    0x29f: v29f = SUB v296, v29c
    0x2a1: RETURN v29c, v29f

}

function owner()() public {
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
    prev=[0x2a2], succ=[0xb81]
    =================================
    0x2b0: v2b0(0x2b7) = CONST 
    0x2b3: v2b3(0xb81) = CONST 
    0x2b6: JUMP v2b3(0xb81)

    Begin block 0xb81
    prev=[0x2ae], succ=[0x2b7]
    =================================
    0xb82: vb82(0x0) = CONST 
    0xb86: vb86 = SLOAD vb82(0x0)
    0xb88: vb88(0x100) = CONST 
    0xb8b: vb8b(0x1) = EXP vb88(0x100), vb82(0x0)
    0xb8d: vb8d = DIV vb86, vb8b(0x1)
    0xb8e: vb8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba3: vba3 = AND vb8e(0xffffffffffffffffffffffffffffffffffffffff), vb8d
    0xba5: JUMP v2b0(0x2b7)

    Begin block 0x2b7
    prev=[0xb81], succ=[]
    =================================
    0x2b8: v2b8(0x40) = CONST 
    0x2ba: v2ba = MLOAD v2b8(0x40)
    0x2bd: v2bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d2: v2d2 = AND v2bd(0xffffffffffffffffffffffffffffffffffffffff), vba3
    0x2d3: v2d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e8: v2e8 = AND v2d3(0xffffffffffffffffffffffffffffffffffffffff), v2d2
    0x2ea: MSTORE v2ba, v2e8
    0x2eb: v2eb(0x20) = CONST 
    0x2ed: v2ed = ADD v2eb(0x20), v2ba
    0x2f1: v2f1(0x40) = CONST 
    0x2f3: v2f3 = MLOAD v2f1(0x40)
    0x2f6: v2f6 = SUB v2ed, v2f3
    0x2f8: RETURN v2f3, v2f6

}

function setTokenContractAddress(address)() public {
    Begin block 0x2f9
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fa: v2fa = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fa
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2f9], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2f9], succ=[0xba6]
    =================================
    0x307: v307(0x33a) = CONST 
    0x30a: v30a(0x4) = CONST 
    0x30d: v30d = CALLDATASIZE 
    0x30e: v30e = SUB v30d, v30a(0x4)
    0x310: v310 = ADD v30a(0x4), v30e
    0x314: v314 = CALLDATALOAD v30a(0x4)
    0x315: v315(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x32a: v32a = AND v315(0xffffffffffffffffffffffffffffffffffffffff), v314
    0x32c: v32c(0x20) = CONST 
    0x32e: v32e(0x24) = ADD v32c(0x20), v30a(0x4)
    0x336: v336(0xba6) = CONST 
    0x339: JUMP v336(0xba6)

    Begin block 0xba6
    prev=[0x305], succ=[0xbfd, 0xc01]
    =================================
    0xba7: vba7(0x0) = CONST 
    0xbab: vbab = SLOAD vba7(0x0)
    0xbad: vbad(0x100) = CONST 
    0xbb0: vbb0(0x1) = EXP vbad(0x100), vba7(0x0)
    0xbb2: vbb2 = DIV vbab, vbb0(0x1)
    0xbb3: vbb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc8: vbc8 = AND vbb3(0xffffffffffffffffffffffffffffffffffffffff), vbb2
    0xbc9: vbc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbde: vbde = AND vbc9(0xffffffffffffffffffffffffffffffffffffffff), vbc8
    0xbdf: vbdf = CALLER 
    0xbe0: vbe0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf5: vbf5 = AND vbe0(0xffffffffffffffffffffffffffffffffffffffff), vbdf
    0xbf6: vbf6 = EQ vbf5, vbde
    0xbf7: vbf7 = ISZERO vbf6
    0xbf8: vbf8 = ISZERO vbf7
    0xbf9: vbf9(0xc01) = CONST 
    0xbfc: JUMPI vbf9(0xc01), vbf8

    Begin block 0xbfd
    prev=[0xba6], succ=[]
    =================================
    0xbfd: vbfd(0x0) = CONST 
    0xc00: REVERT vbfd(0x0), vbfd(0x0)

    Begin block 0xc01
    prev=[0xba6], succ=[0xc39, 0xc3d]
    =================================
    0xc02: vc02(0x0) = CONST 
    0xc04: vc04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc19: vc19(0x0) = AND vc04(0xffffffffffffffffffffffffffffffffffffffff), vc02(0x0)
    0xc1b: vc1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc30: vc30 = AND vc1b(0xffffffffffffffffffffffffffffffffffffffff), v32a
    0xc31: vc31 = EQ vc30, vc19(0x0)
    0xc32: vc32 = ISZERO vc31
    0xc33: vc33 = ISZERO vc32
    0xc34: vc34 = ISZERO vc33
    0xc35: vc35(0xc3d) = CONST 
    0xc38: JUMPI vc35(0xc3d), vc34

    Begin block 0xc39
    prev=[0xc01], succ=[]
    =================================
    0xc39: vc39(0x0) = CONST 
    0xc3c: REVERT vc39(0x0), vc39(0x0)

    Begin block 0xc3d
    prev=[0xc01], succ=[0x33a]
    =================================
    0xc3f: vc3f(0x4) = CONST 
    0xc41: vc41(0x0) = CONST 
    0xc43: vc43(0x100) = CONST 
    0xc46: vc46(0x1) = EXP vc43(0x100), vc41(0x0)
    0xc48: vc48 = SLOAD vc3f(0x4)
    0xc4a: vc4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5f: vc5f(0xffffffffffffffffffffffffffffffffffffffff) = MUL vc4a(0xffffffffffffffffffffffffffffffffffffffff), vc46(0x1)
    0xc60: vc60(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc5f(0xffffffffffffffffffffffffffffffffffffffff)
    0xc61: vc61 = AND vc60(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc48
    0xc64: vc64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc79: vc79 = AND vc64(0xffffffffffffffffffffffffffffffffffffffff), v32a
    0xc7a: vc7a = MUL vc79, vc46(0x1)
    0xc7b: vc7b = OR vc7a, vc61
    0xc7d: SSTORE vc3f(0x4), vc7b
    0xc80: JUMP v307(0x33a)

    Begin block 0x33a
    prev=[0xc3d], succ=[]
    =================================
    0x33b: STOP 

}

function setSaleFee(uint256)() public {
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
    prev=[0x33c], succ=[0xc81]
    =================================
    0x34a: v34a(0x367) = CONST 
    0x34d: v34d(0x4) = CONST 
    0x350: v350 = CALLDATASIZE 
    0x351: v351 = SUB v350, v34d(0x4)
    0x353: v353 = ADD v34d(0x4), v351
    0x357: v357 = CALLDATALOAD v34d(0x4)
    0x359: v359(0x20) = CONST 
    0x35b: v35b(0x24) = ADD v359(0x20), v34d(0x4)
    0x363: v363(0xc81) = CONST 
    0x366: JUMP v363(0xc81)

    Begin block 0xc81
    prev=[0x348], succ=[0xcd8, 0xcdc]
    =================================
    0xc82: vc82(0x0) = CONST 
    0xc86: vc86 = SLOAD vc82(0x0)
    0xc88: vc88(0x100) = CONST 
    0xc8b: vc8b(0x1) = EXP vc88(0x100), vc82(0x0)
    0xc8d: vc8d = DIV vc86, vc8b(0x1)
    0xc8e: vc8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca3: vca3 = AND vc8e(0xffffffffffffffffffffffffffffffffffffffff), vc8d
    0xca4: vca4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb9: vcb9 = AND vca4(0xffffffffffffffffffffffffffffffffffffffff), vca3
    0xcba: vcba = CALLER 
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd0: vcd0 = AND vcbb(0xffffffffffffffffffffffffffffffffffffffff), vcba
    0xcd1: vcd1 = EQ vcd0, vcb9
    0xcd2: vcd2 = ISZERO vcd1
    0xcd3: vcd3 = ISZERO vcd2
    0xcd4: vcd4(0xcdc) = CONST 
    0xcd7: JUMPI vcd4(0xcdc), vcd3

    Begin block 0xcd8
    prev=[0xc81], succ=[]
    =================================
    0xcd8: vcd8(0x0) = CONST 
    0xcdb: REVERT vcd8(0x0), vcd8(0x0)

    Begin block 0xcdc
    prev=[0xc81], succ=[0x367]
    =================================
    0xcde: vcde(0x2) = CONST 
    0xce2: SSTORE vcde(0x2), v357
    0xce5: JUMP v34a(0x367)

    Begin block 0x367
    prev=[0xcdc], succ=[]
    =================================
    0x368: STOP 

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x369
    prev=[], succ=[0x371, 0x375]
    =================================
    0x36a: v36a = CALLVALUE 
    0x36c: v36c = ISZERO v36a
    0x36d: v36d(0x375) = CONST 
    0x370: JUMPI v36d(0x375), v36c

    Begin block 0x371
    prev=[0x369], succ=[]
    =================================
    0x371: v371(0x0) = CONST 
    0x374: REVERT v371(0x0), v371(0x0)

    Begin block 0x375
    prev=[0x369], succ=[0xce6]
    =================================
    0x377: v377(0x3b4) = CONST 
    0x37a: v37a(0x4) = CONST 
    0x37d: v37d = CALLDATASIZE 
    0x37e: v37e = SUB v37d, v37a(0x4)
    0x380: v380 = ADD v37a(0x4), v37e
    0x384: v384 = CALLDATALOAD v37a(0x4)
    0x385: v385(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39a: v39a = AND v385(0xffffffffffffffffffffffffffffffffffffffff), v384
    0x39c: v39c(0x20) = CONST 
    0x39e: v39e(0x24) = ADD v39c(0x20), v37a(0x4)
    0x3a4: v3a4 = CALLDATALOAD v39e(0x24)
    0x3a6: v3a6(0x20) = CONST 
    0x3a8: v3a8(0x44) = ADD v3a6(0x20), v39e(0x24)
    0x3b0: v3b0(0xce6) = CONST 
    0x3b3: JUMP v3b0(0xce6)

    Begin block 0xce6
    prev=[0x375], succ=[0xd3f, 0xd43]
    =================================
    0xce7: vce7(0x0) = CONST 
    0xcea: vcea(0x0) = CONST 
    0xced: vced = SLOAD vce7(0x0)
    0xcef: vcef(0x100) = CONST 
    0xcf2: vcf2(0x1) = EXP vcef(0x100), vcea(0x0)
    0xcf4: vcf4 = DIV vced, vcf2(0x1)
    0xcf5: vcf5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0a: vd0a = AND vcf5(0xffffffffffffffffffffffffffffffffffffffff), vcf4
    0xd0b: vd0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd20: vd20 = AND vd0b(0xffffffffffffffffffffffffffffffffffffffff), vd0a
    0xd21: vd21 = CALLER 
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), vd21
    0xd38: vd38 = EQ vd37, vd20
    0xd39: vd39 = ISZERO vd38
    0xd3a: vd3a = ISZERO vd39
    0xd3b: vd3b(0xd43) = CONST 
    0xd3e: JUMPI vd3b(0xd43), vd3a

    Begin block 0xd3f
    prev=[0xce6], succ=[]
    =================================
    0xd3f: vd3f(0x0) = CONST 
    0xd42: REVERT vd3f(0x0), vd3f(0x0)

    Begin block 0xd43
    prev=[0xce6], succ=[0xe03, 0xe07]
    =================================
    0xd45: vd45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5a: vd5a = AND vd45(0xffffffffffffffffffffffffffffffffffffffff), v39a
    0xd5b: vd5b(0xa9059cbb) = CONST 
    0xd60: vd60(0x0) = CONST 
    0xd64: vd64 = SLOAD vd60(0x0)
    0xd66: vd66(0x100) = CONST 
    0xd69: vd69(0x1) = EXP vd66(0x100), vd60(0x0)
    0xd6b: vd6b = DIV vd64, vd69(0x1)
    0xd6c: vd6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd81: vd81 = AND vd6c(0xffffffffffffffffffffffffffffffffffffffff), vd6b
    0xd83: vd83(0x40) = CONST 
    0xd85: vd85 = MLOAD vd83(0x40)
    0xd87: vd87(0xffffffff) = CONST 
    0xd8c: vd8c(0xa9059cbb) = AND vd87(0xffffffff), vd5b(0xa9059cbb)
    0xd8d: vd8d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xdab: vdab(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vd8d(0x100000000000000000000000000000000000000000000000000000000), vd8c(0xa9059cbb)
    0xdad: MSTORE vd85, vdab(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xdae: vdae(0x4) = CONST 
    0xdb0: vdb0 = ADD vdae(0x4), vd85
    0xdb3: vdb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc8: vdc8 = AND vdb3(0xffffffffffffffffffffffffffffffffffffffff), vd81
    0xdc9: vdc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdde: vdde = AND vdc9(0xffffffffffffffffffffffffffffffffffffffff), vdc8
    0xde0: MSTORE vdb0, vdde
    0xde1: vde1(0x20) = CONST 
    0xde3: vde3 = ADD vde1(0x20), vdb0
    0xde6: MSTORE vde3, v3a4
    0xde7: vde7(0x20) = CONST 
    0xde9: vde9 = ADD vde7(0x20), vde3
    0xdee: vdee(0x20) = CONST 
    0xdf0: vdf0(0x40) = CONST 
    0xdf2: vdf2 = MLOAD vdf0(0x40)
    0xdf5: vdf5 = SUB vde9, vdf2
    0xdf7: vdf7(0x0) = CONST 
    0xdfb: vdfb = EXTCODESIZE vd5a
    0xdfc: vdfc = ISZERO vdfb
    0xdfe: vdfe = ISZERO vdfc
    0xdff: vdff(0xe07) = CONST 
    0xe02: JUMPI vdff(0xe07), vdfe

    Begin block 0xe03
    prev=[0xd43], succ=[]
    =================================
    0xe03: ve03(0x0) = CONST 
    0xe06: REVERT ve03(0x0), ve03(0x0)

    Begin block 0xe07
    prev=[0xd43], succ=[0xe12, 0xe1b]
    =================================
    0xe09: ve09 = GAS 
    0xe0a: ve0a = CALL ve09, vd5a, vdf7(0x0), vdf2, vdf5, vdf2, vdee(0x20)
    0xe0b: ve0b = ISZERO ve0a
    0xe0d: ve0d = ISZERO ve0b
    0xe0e: ve0e(0xe1b) = CONST 
    0xe11: JUMPI ve0e(0xe1b), ve0d

    Begin block 0xe12
    prev=[0xe07], succ=[]
    =================================
    0xe12: ve12 = RETURNDATASIZE 
    0xe13: ve13(0x0) = CONST 
    0xe16: RETURNDATACOPY ve13(0x0), ve13(0x0), ve12
    0xe17: ve17 = RETURNDATASIZE 
    0xe18: ve18(0x0) = CONST 
    0xe1a: REVERT ve18(0x0), ve17

    Begin block 0xe1b
    prev=[0xe07], succ=[0xe2d, 0xe31]
    =================================
    0xe20: ve20(0x40) = CONST 
    0xe22: ve22 = MLOAD ve20(0x40)
    0xe23: ve23 = RETURNDATASIZE 
    0xe24: ve24(0x20) = CONST 
    0xe27: ve27 = LT ve23, ve24(0x20)
    0xe28: ve28 = ISZERO ve27
    0xe29: ve29(0xe31) = CONST 
    0xe2c: JUMPI ve29(0xe31), ve28

    Begin block 0xe2d
    prev=[0xe1b], succ=[]
    =================================
    0xe2d: ve2d(0x0) = CONST 
    0xe30: REVERT ve2d(0x0), ve2d(0x0)

    Begin block 0xe31
    prev=[0xe1b], succ=[0x3b4]
    =================================
    0xe33: ve33 = ADD ve22, ve23
    0xe37: ve37 = MLOAD ve22
    0xe39: ve39(0x20) = CONST 
    0xe3b: ve3b = ADD ve39(0x20), ve22
    0xe49: JUMP v377(0x3b4)

    Begin block 0x3b4
    prev=[0xe31], succ=[]
    =================================
    0x3b5: v3b5(0x40) = CONST 
    0x3b7: v3b7 = MLOAD v3b5(0x40)
    0x3ba: v3ba = ISZERO ve37
    0x3bb: v3bb = ISZERO v3ba
    0x3bc: v3bc = ISZERO v3bb
    0x3bd: v3bd = ISZERO v3bc
    0x3bf: MSTORE v3b7, v3bd
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v3b7
    0x3c6: v3c6(0x40) = CONST 
    0x3c8: v3c8 = MLOAD v3c6(0x40)
    0x3cb: v3cb = SUB v3c2, v3c8
    0x3cd: RETURN v3c8, v3cb

}

function relayContractAddress()() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d1: v3d1 = ISZERO v3cf
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3ce], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3ce], succ=[0xe4a]
    =================================
    0x3dc: v3dc(0x3e3) = CONST 
    0x3df: v3df(0xe4a) = CONST 
    0x3e2: JUMP v3df(0xe4a)

    Begin block 0xe4a
    prev=[0x3da], succ=[0x3e3]
    =================================
    0xe4b: ve4b(0x3) = CONST 
    0xe4d: ve4d(0x0) = CONST 
    0xe50: ve50 = SLOAD ve4b(0x3)
    0xe52: ve52(0x100) = CONST 
    0xe55: ve55(0x1) = EXP ve52(0x100), ve4d(0x0)
    0xe57: ve57 = DIV ve50, ve55(0x1)
    0xe58: ve58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6d: ve6d = AND ve58(0xffffffffffffffffffffffffffffffffffffffff), ve57
    0xe6f: JUMP v3dc(0x3e3)

    Begin block 0x3e3
    prev=[0xe4a], succ=[]
    =================================
    0x3e4: v3e4(0x40) = CONST 
    0x3e6: v3e6 = MLOAD v3e4(0x40)
    0x3e9: v3e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fe: v3fe = AND v3e9(0xffffffffffffffffffffffffffffffffffffffff), ve6d
    0x3ff: v3ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x414: v414 = AND v3ff(0xffffffffffffffffffffffffffffffffffffffff), v3fe
    0x416: MSTORE v3e6, v414
    0x417: v417(0x20) = CONST 
    0x419: v419 = ADD v417(0x20), v3e6
    0x41d: v41d(0x40) = CONST 
    0x41f: v41f = MLOAD v41d(0x40)
    0x422: v422 = SUB v419, v41f
    0x424: RETURN v41f, v422

}

function transferOwnership(address)() public {
    Begin block 0x425
    prev=[], succ=[0x42d, 0x431]
    =================================
    0x426: v426 = CALLVALUE 
    0x428: v428 = ISZERO v426
    0x429: v429(0x431) = CONST 
    0x42c: JUMPI v429(0x431), v428

    Begin block 0x42d
    prev=[0x425], succ=[]
    =================================
    0x42d: v42d(0x0) = CONST 
    0x430: REVERT v42d(0x0), v42d(0x0)

    Begin block 0x431
    prev=[0x425], succ=[0xe70]
    =================================
    0x433: v433(0x466) = CONST 
    0x436: v436(0x4) = CONST 
    0x439: v439 = CALLDATASIZE 
    0x43a: v43a = SUB v439, v436(0x4)
    0x43c: v43c = ADD v436(0x4), v43a
    0x440: v440 = CALLDATALOAD v436(0x4)
    0x441: v441(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x456: v456 = AND v441(0xffffffffffffffffffffffffffffffffffffffff), v440
    0x458: v458(0x20) = CONST 
    0x45a: v45a(0x24) = ADD v458(0x20), v436(0x4)
    0x462: v462(0xe70) = CONST 
    0x465: JUMP v462(0xe70)

    Begin block 0xe70
    prev=[0x431], succ=[0xec7, 0xecb]
    =================================
    0xe71: ve71(0x0) = CONST 
    0xe75: ve75 = SLOAD ve71(0x0)
    0xe77: ve77(0x100) = CONST 
    0xe7a: ve7a(0x1) = EXP ve77(0x100), ve71(0x0)
    0xe7c: ve7c = DIV ve75, ve7a(0x1)
    0xe7d: ve7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe92: ve92 = AND ve7d(0xffffffffffffffffffffffffffffffffffffffff), ve7c
    0xe93: ve93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea8: vea8 = AND ve93(0xffffffffffffffffffffffffffffffffffffffff), ve92
    0xea9: vea9 = CALLER 
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebf: vebf = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), vea9
    0xec0: vec0 = EQ vebf, vea8
    0xec1: vec1 = ISZERO vec0
    0xec2: vec2 = ISZERO vec1
    0xec3: vec3(0xecb) = CONST 
    0xec6: JUMPI vec3(0xecb), vec2

    Begin block 0xec7
    prev=[0xe70], succ=[]
    =================================
    0xec7: vec7(0x0) = CONST 
    0xeca: REVERT vec7(0x0), vec7(0x0)

    Begin block 0xecb
    prev=[0xe70], succ=[0xf03, 0xf07]
    =================================
    0xecc: vecc(0x0) = CONST 
    0xece: vece(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee3: vee3(0x0) = AND vece(0xffffffffffffffffffffffffffffffffffffffff), vecc(0x0)
    0xee5: vee5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefa: vefa = AND vee5(0xffffffffffffffffffffffffffffffffffffffff), v456
    0xefb: vefb = EQ vefa, vee3(0x0)
    0xefc: vefc = ISZERO vefb
    0xefd: vefd = ISZERO vefc
    0xefe: vefe = ISZERO vefd
    0xeff: veff(0xf07) = CONST 
    0xf02: JUMPI veff(0xf07), vefe

    Begin block 0xf03
    prev=[0xecb], succ=[]
    =================================
    0xf03: vf03(0x0) = CONST 
    0xf06: REVERT vf03(0x0), vf03(0x0)

    Begin block 0xf07
    prev=[0xecb], succ=[0x466]
    =================================
    0xf09: vf09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1e: vf1e = AND vf09(0xffffffffffffffffffffffffffffffffffffffff), v456
    0xf1f: vf1f(0x0) = CONST 
    0xf23: vf23 = SLOAD vf1f(0x0)
    0xf25: vf25(0x100) = CONST 
    0xf28: vf28(0x1) = EXP vf25(0x100), vf1f(0x0)
    0xf2a: vf2a = DIV vf23, vf28(0x1)
    0xf2b: vf2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf40: vf40 = AND vf2b(0xffffffffffffffffffffffffffffffffffffffff), vf2a
    0xf41: vf41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf56: vf56 = AND vf41(0xffffffffffffffffffffffffffffffffffffffff), vf40
    0xf57: vf57(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xf78: vf78(0x40) = CONST 
    0xf7a: vf7a = MLOAD vf78(0x40)
    0xf7b: vf7b(0x40) = CONST 
    0xf7d: vf7d = MLOAD vf7b(0x40)
    0xf80: vf80 = SUB vf7a, vf7d
    0xf82: LOG3 vf7d, vf80, vf57(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vf56, vf1e
    0xf84: vf84(0x0) = CONST 
    0xf87: vf87(0x100) = CONST 
    0xf8a: vf8a(0x1) = EXP vf87(0x100), vf84(0x0)
    0xf8c: vf8c = SLOAD vf84(0x0)
    0xf8e: vf8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa3: vfa3(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf8e(0xffffffffffffffffffffffffffffffffffffffff), vf8a(0x1)
    0xfa4: vfa4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vfa3(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa5: vfa5 = AND vfa4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf8c
    0xfa8: vfa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbd: vfbd = AND vfa8(0xffffffffffffffffffffffffffffffffffffffff), v456
    0xfbe: vfbe = MUL vfbd, vf8a(0x1)
    0xfbf: vfbf = OR vfbe, vfa5
    0xfc1: SSTORE vf84(0x0), vfbf
    0xfc4: JUMP v433(0x466)

    Begin block 0x466
    prev=[0xf07], succ=[]
    =================================
    0x467: STOP 

}

function 0x549(v549arg0, v549arg1) private {
    Begin block 0x549
    prev=[], succ=[0x564, 0x568]
    =================================
    0x54a: v54a(0x0) = CONST 
    0x54d: v54d(0x0) = CONST 
    0x550: v550(0x0) = CONST 
    0x553: v553(0x0) = CONST 
    0x556: v556(0x0) = CONST 
    0x559: v559(0x0) = CONST 
    0x55c: v55c = EQ v549arg0, v559(0x0)
    0x55d: v55d = ISZERO v55c
    0x55e: v55e = ISZERO v55d
    0x55f: v55f = ISZERO v55e
    0x560: v560(0x568) = CONST 
    0x563: JUMPI v560(0x568), v55f

    Begin block 0x564
    prev=[0x549], succ=[]
    =================================
    0x564: v564(0x0) = CONST 
    0x567: REVERT v564(0x0), v564(0x0)

    Begin block 0x568
    prev=[0x549], succ=[0x5ed, 0x5f1]
    =================================
    0x569: v569(0x3) = CONST 
    0x56b: v56b(0x0) = CONST 
    0x56e: v56e = SLOAD v569(0x3)
    0x570: v570(0x100) = CONST 
    0x573: v573(0x1) = EXP v570(0x100), v56b(0x0)
    0x575: v575 = DIV v56e, v573(0x1)
    0x576: v576(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58b: v58b = AND v576(0xffffffffffffffffffffffffffffffffffffffff), v575
    0x58f: v58f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a4: v5a4 = AND v58f(0xffffffffffffffffffffffffffffffffffffffff), v58b
    0x5a5: v5a5(0x6793d383) = CONST 
    0x5aa: v5aa(0x40) = CONST 
    0x5ac: v5ac = MLOAD v5aa(0x40)
    0x5ae: v5ae(0xffffffff) = CONST 
    0x5b3: v5b3(0x6793d383) = AND v5ae(0xffffffff), v5a5(0x6793d383)
    0x5b4: v5b4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x5d2: v5d2(0x6793d38300000000000000000000000000000000000000000000000000000000) = MUL v5b4(0x100000000000000000000000000000000000000000000000000000000), v5b3(0x6793d383)
    0x5d4: MSTORE v5ac, v5d2(0x6793d38300000000000000000000000000000000000000000000000000000000)
    0x5d5: v5d5(0x4) = CONST 
    0x5d7: v5d7 = ADD v5d5(0x4), v5ac
    0x5d8: v5d8(0x20) = CONST 
    0x5da: v5da(0x40) = CONST 
    0x5dc: v5dc = MLOAD v5da(0x40)
    0x5df: v5df = SUB v5d7, v5dc
    0x5e1: v5e1(0x0) = CONST 
    0x5e5: v5e5 = EXTCODESIZE v5a4
    0x5e6: v5e6 = ISZERO v5e5
    0x5e8: v5e8 = ISZERO v5e6
    0x5e9: v5e9(0x5f1) = CONST 
    0x5ec: JUMPI v5e9(0x5f1), v5e8

    Begin block 0x5ed
    prev=[0x568], succ=[]
    =================================
    0x5ed: v5ed(0x0) = CONST 
    0x5f0: REVERT v5ed(0x0), v5ed(0x0)

    Begin block 0x5f1
    prev=[0x568], succ=[0x5fc, 0x605]
    =================================
    0x5f3: v5f3 = GAS 
    0x5f4: v5f4 = CALL v5f3, v5a4, v5e1(0x0), v5dc, v5df, v5dc, v5d8(0x20)
    0x5f5: v5f5 = ISZERO v5f4
    0x5f7: v5f7 = ISZERO v5f5
    0x5f8: v5f8(0x605) = CONST 
    0x5fb: JUMPI v5f8(0x605), v5f7

    Begin block 0x5fc
    prev=[0x5f1], succ=[]
    =================================
    0x5fc: v5fc = RETURNDATASIZE 
    0x5fd: v5fd(0x0) = CONST 
    0x600: RETURNDATACOPY v5fd(0x0), v5fd(0x0), v5fc
    0x601: v601 = RETURNDATASIZE 
    0x602: v602(0x0) = CONST 
    0x604: REVERT v602(0x0), v601

    Begin block 0x605
    prev=[0x5f1], succ=[0x617, 0x61b]
    =================================
    0x60a: v60a(0x40) = CONST 
    0x60c: v60c = MLOAD v60a(0x40)
    0x60d: v60d = RETURNDATASIZE 
    0x60e: v60e(0x20) = CONST 
    0x611: v611 = LT v60d, v60e(0x20)
    0x612: v612 = ISZERO v611
    0x613: v613(0x61b) = CONST 
    0x616: JUMPI v613(0x61b), v612

    Begin block 0x617
    prev=[0x605], succ=[]
    =================================
    0x617: v617(0x0) = CONST 
    0x61a: REVERT v617(0x0), v617(0x0)

    Begin block 0x61b
    prev=[0x605], succ=[0x69c, 0x6a0]
    =================================
    0x61d: v61d = ADD v60c, v60d
    0x621: v621 = MLOAD v60c
    0x623: v623(0x20) = CONST 
    0x625: v625 = ADD v623(0x20), v60c
    0x633: v633(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x648: v648 = AND v633(0xffffffffffffffffffffffffffffffffffffffff), v621
    0x649: v649(0x720ed642) = CONST 
    0x64f: v64f(0x40) = CONST 
    0x651: v651 = MLOAD v64f(0x40)
    0x653: v653(0xffffffff) = CONST 
    0x658: v658(0x720ed642) = AND v653(0xffffffff), v649(0x720ed642)
    0x659: v659(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x677: v677(0x720ed64200000000000000000000000000000000000000000000000000000000) = MUL v659(0x100000000000000000000000000000000000000000000000000000000), v658(0x720ed642)
    0x679: MSTORE v651, v677(0x720ed64200000000000000000000000000000000000000000000000000000000)
    0x67a: v67a(0x4) = CONST 
    0x67c: v67c = ADD v67a(0x4), v651
    0x680: MSTORE v67c, v549arg0
    0x681: v681(0x20) = CONST 
    0x683: v683 = ADD v681(0x20), v67c
    0x687: v687(0xa0) = CONST 
    0x689: v689(0x40) = CONST 
    0x68b: v68b = MLOAD v689(0x40)
    0x68e: v68e = SUB v683, v68b
    0x690: v690(0x0) = CONST 
    0x694: v694 = EXTCODESIZE v648
    0x695: v695 = ISZERO v694
    0x697: v697 = ISZERO v695
    0x698: v698(0x6a0) = CONST 
    0x69b: JUMPI v698(0x6a0), v697

    Begin block 0x69c
    prev=[0x61b], succ=[]
    =================================
    0x69c: v69c(0x0) = CONST 
    0x69f: REVERT v69c(0x0), v69c(0x0)

    Begin block 0x6a0
    prev=[0x61b], succ=[0x6ab, 0x6b4]
    =================================
    0x6a2: v6a2 = GAS 
    0x6a3: v6a3 = CALL v6a2, v648, v690(0x0), v68b, v68e, v68b, v687(0xa0)
    0x6a4: v6a4 = ISZERO v6a3
    0x6a6: v6a6 = ISZERO v6a4
    0x6a7: v6a7(0x6b4) = CONST 
    0x6aa: JUMPI v6a7(0x6b4), v6a6

    Begin block 0x6ab
    prev=[0x6a0], succ=[]
    =================================
    0x6ab: v6ab = RETURNDATASIZE 
    0x6ac: v6ac(0x0) = CONST 
    0x6af: RETURNDATACOPY v6ac(0x0), v6ac(0x0), v6ab
    0x6b0: v6b0 = RETURNDATASIZE 
    0x6b1: v6b1(0x0) = CONST 
    0x6b3: REVERT v6b1(0x0), v6b0

    Begin block 0x6b4
    prev=[0x6a0], succ=[0x6c6, 0x6ca]
    =================================
    0x6b9: v6b9(0x40) = CONST 
    0x6bb: v6bb = MLOAD v6b9(0x40)
    0x6bc: v6bc = RETURNDATASIZE 
    0x6bd: v6bd(0xa0) = CONST 
    0x6c0: v6c0 = LT v6bc, v6bd(0xa0)
    0x6c1: v6c1 = ISZERO v6c0
    0x6c2: v6c2(0x6ca) = CONST 
    0x6c5: JUMPI v6c2(0x6ca), v6c1

    Begin block 0x6c6
    prev=[0x6b4], succ=[]
    =================================
    0x6c6: v6c6(0x0) = CONST 
    0x6c9: REVERT v6c6(0x0), v6c6(0x0)

    Begin block 0x6ca
    prev=[0x6b4], succ=[0x722, 0x726]
    =================================
    0x6cc: v6cc = ADD v6bb, v6bc
    0x6d0: v6d0 = MLOAD v6bb
    0x6d2: v6d2(0x20) = CONST 
    0x6d4: v6d4 = ADD v6d2(0x20), v6bb
    0x6da: v6da = MLOAD v6d4
    0x6dc: v6dc(0x20) = CONST 
    0x6de: v6de = ADD v6dc(0x20), v6d4
    0x6e4: v6e4 = MLOAD v6de
    0x6e6: v6e6(0x20) = CONST 
    0x6e8: v6e8 = ADD v6e6(0x20), v6de
    0x6ee: v6ee = MLOAD v6e8
    0x6f0: v6f0(0x20) = CONST 
    0x6f2: v6f2 = ADD v6f0(0x20), v6e8
    0x6f8: v6f8 = MLOAD v6f2
    0x6fa: v6fa(0x20) = CONST 
    0x6fc: v6fc = ADD v6fa(0x20), v6f2
    0x719: v719 = CALLVALUE 
    0x71a: v71a = LT v719, v6d0
    0x71b: v71b = ISZERO v71a
    0x71c: v71c = ISZERO v71b
    0x71d: v71d = ISZERO v71c
    0x71e: v71e(0x726) = CONST 
    0x721: JUMPI v71e(0x726), v71d

    Begin block 0x722
    prev=[0x6ca], succ=[]
    =================================
    0x722: v722(0x0) = CONST 
    0x725: REVERT v722(0x0), v722(0x0)

    Begin block 0x726
    prev=[0x6ca], succ=[0x736, 0x740]
    =================================
    0x727: v727(0x0) = CONST 
    0x72a: v72a(0x0) = CONST 
    0x72c: v72c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v72a(0x0)
    0x72d: v72d = AND v72c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6da
    0x72e: v72e = EQ v72d, v727(0x0)
    0x72f: v72f = ISZERO v72e
    0x731: v731 = ISZERO v72f
    0x732: v732(0x740) = CONST 
    0x735: JUMPI v732(0x740), v731

    Begin block 0x736
    prev=[0x726], succ=[0x740]
    =================================
    0x737: v737(0x0) = CONST 
    0x73a: v73a(0x0) = CONST 
    0x73c: v73c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v73a(0x0)
    0x73d: v73d = AND v73c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6e4
    0x73e: v73e = EQ v73d, v737(0x0)
    0x73f: v73f = ISZERO v73e
    0x28a6: v28a6(0x740) = CONST 
    0x28c6: JUMP v28a6(0x740)

    Begin block 0x740
    prev=[0x726, 0x736], succ=[0x747, 0x779]
    =================================
    0x740_0x0: v740_0 = PHI v72f, v73f
    0x742: v742 = ISZERO v740_0
    0x743: v743(0x779) = CONST 
    0x746: JUMPI v743(0x779), v742

    Begin block 0x747
    prev=[0x740], succ=[0x779]
    =================================
    0x748: v748(0x0) = CONST 
    0x74a: v74a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75f: v75f(0x0) = AND v74a(0xffffffffffffffffffffffffffffffffffffffff), v748(0x0)
    0x761: v761(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x776: v776 = AND v761(0xffffffffffffffffffffffffffffffffffffffff), v6ee
    0x777: v777 = EQ v776, v75f(0x0)
    0x778: v778 = ISZERO v777
    0x32a6: v32a6(0x779) = CONST 
    0x32c6: JUMP v32a6(0x779)

    Begin block 0x779
    prev=[0x740, 0x747], succ=[0x780, 0x7a5]
    =================================
    0x779_0x0: v779_0 = PHI v72f, v73f, v778
    0x77b: v77b = ISZERO v779_0
    0x77c: v77c(0x7a5) = CONST 
    0x77f: JUMPI v77c(0x7a5), v77b

    Begin block 0x780
    prev=[0x779], succ=[0x7a5]
    =================================
    0x781: v781(0x0) = CONST 
    0x784: v784(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a1: v7a1(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v784(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x7a2: v7a2 = AND v7a1(0xffffffff00000000000000000000000000000000000000000000000000000000), v6f8
    0x7a3: v7a3 = EQ v7a2, v781(0x0)
    0x7a4: v7a4 = ISZERO v7a3
    0x3ca6: v3ca6(0x7a5) = CONST 
    0x3cc6: JUMP v3ca6(0x7a5)

    Begin block 0x7a5
    prev=[0x779, 0x780], succ=[0x7ac, 0x7b0]
    =================================
    0x7a5_0x0: v7a5_0 = PHI v72f, v73f, v778, v7a4
    0x7a6: v7a6 = ISZERO v7a5_0
    0x7a7: v7a7 = ISZERO v7a6
    0x7a8: v7a8(0x7b0) = CONST 
    0x7ab: JUMPI v7a8(0x7b0), v7a7

    Begin block 0x7ac
    prev=[0x7a5], succ=[]
    =================================
    0x7ac: v7ac(0x0) = CONST 
    0x7af: REVERT v7ac(0x0), v7ac(0x0)

    Begin block 0x7b0
    prev=[0x7a5], succ=[0x7ca]
    =================================
    0x7b1: v7b1(0x7d8) = CONST 
    0x7b4: v7b4(0x64) = CONST 
    0x7b6: v7b6(0x7ca) = CONST 
    0x7b9: v7b9(0x2) = CONST 
    0x7bb: v7bb = SLOAD v7b9(0x2)
    0x7bc: v7bc = CALLVALUE 
    0x7bd: v7bd(0xfc5) = CONST 
    0x7c3: v7c3(0xffffffff) = CONST 
    0x7c8: v7c8(0xfc5) = AND v7c3(0xffffffff), v7bd(0xfc5)
    0x7c9: v7c9_0 = CALLPRIVATE v7c8(0xfc5), v7bb, v7bc, v7b6(0x7ca)

    Begin block 0x7ca
    prev=[0x7b0], succ=[0x1000]
    =================================
    0x7cb: v7cb(0x1000) = CONST 
    0x7d1: v7d1(0xffffffff) = CONST 
    0x7d6: v7d6(0x1000) = AND v7d1(0xffffffff), v7cb(0x1000)
    0x7d7: JUMP v7d6(0x1000)

    Begin block 0x1000
    prev=[0x7ca], succ=[0x100d, 0x100e]
    =================================
    0x1001: v1001(0x0) = CONST 
    0x1007: v1007 = ISZERO v7b4(0x64)
    0x1008: v1008 = ISZERO v1007
    0x1009: v1009(0x100e) = CONST 
    0x100c: JUMPI v1009(0x100e), v1008

    Begin block 0x100d
    prev=[0x1000], succ=[]
    =================================
    0x100d: THROW 

    Begin block 0x100e
    prev=[0x1000], succ=[0x7d8]
    =================================
    0x100f: v100f = DIV v7c9_0, v7b4(0x64)
    0x101a: JUMP v7b1(0x7d8)

    Begin block 0x7d8
    prev=[0x100e], succ=[0x101b]
    =================================
    0x7db: v7db(0x7ed) = CONST 
    0x7df: v7df = CALLVALUE 
    0x7e0: v7e0(0x101b) = CONST 
    0x7e6: v7e6(0xffffffff) = CONST 
    0x7eb: v7eb(0x101b) = AND v7e6(0xffffffff), v7e0(0x101b)
    0x7ec: JUMP v7eb(0x101b)

    Begin block 0x101b
    prev=[0x7d8], succ=[0x1028, 0x1029]
    =================================
    0x101c: v101c(0x0) = CONST 
    0x1020: v1020 = GT v100f, v7df
    0x1021: v1021 = ISZERO v1020
    0x1022: v1022 = ISZERO v1021
    0x1023: v1023 = ISZERO v1022
    0x1024: v1024(0x1029) = CONST 
    0x1027: JUMPI v1024(0x1029), v1023

    Begin block 0x1028
    prev=[0x101b], succ=[]
    =================================
    0x1028: THROW 

    Begin block 0x1029
    prev=[0x101b], succ=[0x7ed]
    =================================
    0x102c: v102c = SUB v7df, v100f
    0x1033: JUMP v7db(0x7ed)

    Begin block 0x7ed
    prev=[0x1029], succ=[0x8dd]
    =================================
    0x7f0: v7f0 = CALLER 
    0x7f1: v7f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x806: v806 = AND v7f1(0xffffffffffffffffffffffffffffffffffffffff), v7f0
    0x808: v808(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81d: v81d = AND v808(0xffffffffffffffffffffffffffffffffffffffff), v6ee
    0x81e: v81e(0x4105f8c731aaa84c12d86975966efd88e9c4c8d5df4fa14f4f2d03ee9ed3422a) = CONST 
    0x842: v842 = TIMESTAMP 
    0x843: v843(0x1) = CONST 
    0x845: v845 = SLOAD v843(0x1)
    0x848: v848(0x40) = CONST 
    0x84a: v84a = MLOAD v848(0x40)
    0x84d: v84d(0x0) = CONST 
    0x84f: v84f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v84d(0x0)
    0x850: v850 = AND v84f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6e4
    0x851: v851(0x0) = CONST 
    0x853: v853(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v851(0x0)
    0x854: v854 = AND v853(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v850
    0x856: MSTORE v84a, v854
    0x857: v857(0x20) = CONST 
    0x859: v859 = ADD v857(0x20), v84a
    0x85b: v85b(0x0) = CONST 
    0x85d: v85d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v85b(0x0)
    0x85e: v85e = AND v85d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v6da
    0x85f: v85f(0x0) = CONST 
    0x861: v861(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v85f(0x0)
    0x862: v862 = AND v861(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v85e
    0x864: MSTORE v859, v862
    0x865: v865(0x20) = CONST 
    0x867: v867 = ADD v865(0x20), v859
    0x86a: MSTORE v867, v6d0
    0x86b: v86b(0x20) = CONST 
    0x86d: v86d = ADD v86b(0x20), v867
    0x870: MSTORE v86d, v842
    0x871: v871(0x20) = CONST 
    0x873: v873 = ADD v871(0x20), v86d
    0x876: MSTORE v873, v845
    0x877: v877(0x20) = CONST 
    0x879: v879 = ADD v877(0x20), v873
    0x87c: MSTORE v879, v100f
    0x87d: v87d(0x20) = CONST 
    0x87f: v87f = ADD v87d(0x20), v879
    0x881: v881(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89e: v89e(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v881(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x89f: v89f = AND v89e(0xffffffff00000000000000000000000000000000000000000000000000000000), v6f8
    0x8a0: v8a0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bd: v8bd(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v8a0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x8be: v8be = AND v8bd(0xffffffff00000000000000000000000000000000000000000000000000000000), v89f
    0x8c0: MSTORE v87f, v8be
    0x8c1: v8c1(0x20) = CONST 
    0x8c3: v8c3 = ADD v8c1(0x20), v87f
    0x8cd: v8cd(0x40) = CONST 
    0x8cf: v8cf = MLOAD v8cd(0x40)
    0x8d2: v8d2 = SUB v8c3, v8cf
    0x8d4: LOG3 v8cf, v8d2, v81e(0x4105f8c731aaa84c12d86975966efd88e9c4c8d5df4fa14f4f2d03ee9ed3422a), v81d, v806
    0x8d5: v8d5(0x8dd) = CONST 
    0x8d9: v8d9(0x1034) = CONST 
    0x8dc: CALLPRIVATE v8d9(0x1034), v6ee, v8d5(0x8dd)

    Begin block 0x8dd
    prev=[0x7ed], succ=[0x91a, 0x923]
    =================================
    0x8df: v8df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f4: v8f4 = AND v8df(0xffffffffffffffffffffffffffffffffffffffff), v6ee
    0x8f5: v8f5(0x8fc) = CONST 
    0x8fb: v8fb = ISZERO v102c
    0x8fc: v8fc = MUL v8fb, v8f5(0x8fc)
    0x8fe: v8fe(0x40) = CONST 
    0x900: v900 = MLOAD v8fe(0x40)
    0x901: v901(0x0) = CONST 
    0x903: v903(0x40) = CONST 
    0x905: v905 = MLOAD v903(0x40)
    0x908: v908 = SUB v900, v905
    0x90d: v90d = CALL v8fc, v8f4, v102c, v905, v908, v905, v901(0x0)
    0x913: v913 = ISZERO v90d
    0x915: v915 = ISZERO v913
    0x916: v916(0x923) = CONST 
    0x919: JUMPI v916(0x923), v915

    Begin block 0x91a
    prev=[0x8dd], succ=[]
    =================================
    0x91a: v91a = RETURNDATASIZE 
    0x91b: v91b(0x0) = CONST 
    0x91e: RETURNDATACOPY v91b(0x0), v91b(0x0), v91a
    0x91f: v91f = RETURNDATASIZE 
    0x920: v920(0x0) = CONST 
    0x922: REVERT v920(0x0), v91f

    Begin block 0x923
    prev=[0x8dd], succ=[]
    =================================
    0x930: RETURNPRIVATE v549arg1

}

function 0xa7d(va7darg0) private {
    Begin block 0xa7d
    prev=[], succ=[0xad5, 0xad9]
    =================================
    0xa7e: va7e(0x6) = CONST 
    0xa80: va80(0x0) = CONST 
    0xa83: va83 = SLOAD va7e(0x6)
    0xa85: va85(0x100) = CONST 
    0xa88: va88(0x1) = EXP va85(0x100), va80(0x0)
    0xa8a: va8a = DIV va83, va88(0x1)
    0xa8b: va8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa0: vaa0 = AND va8b(0xffffffffffffffffffffffffffffffffffffffff), va8a
    0xaa1: vaa1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab6: vab6 = AND vaa1(0xffffffffffffffffffffffffffffffffffffffff), vaa0
    0xab7: vab7 = CALLER 
    0xab8: vab8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xacd: vacd = AND vab8(0xffffffffffffffffffffffffffffffffffffffff), vab7
    0xace: vace = EQ vacd, vab6
    0xacf: vacf = ISZERO vace
    0xad0: vad0 = ISZERO vacf
    0xad1: vad1(0xad9) = CONST 
    0xad4: JUMPI vad1(0xad9), vad0

    Begin block 0xad5
    prev=[0xa7d], succ=[]
    =================================
    0xad5: vad5(0x0) = CONST 
    0xad8: REVERT vad5(0x0), vad5(0x0)

    Begin block 0xad9
    prev=[0xa7d], succ=[0xb4f, 0xb58]
    =================================
    0xada: vada(0x6) = CONST 
    0xadc: vadc(0x0) = CONST 
    0xadf: vadf = SLOAD vada(0x6)
    0xae1: vae1(0x100) = CONST 
    0xae4: vae4(0x1) = EXP vae1(0x100), vadc(0x0)
    0xae6: vae6 = DIV vadf, vae4(0x1)
    0xae7: vae7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafc: vafc = AND vae7(0xffffffffffffffffffffffffffffffffffffffff), vae6
    0xafd: vafd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb12: vb12 = AND vafd(0xffffffffffffffffffffffffffffffffffffffff), vafc
    0xb13: vb13(0x8fc) = CONST 
    0xb16: vb16 = ADDRESS 
    0xb17: vb17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2c: vb2c = AND vb17(0xffffffffffffffffffffffffffffffffffffffff), vb16
    0xb2d: vb2d = BALANCE vb2c
    0xb30: vb30 = ISZERO vb2d
    0xb31: vb31 = MUL vb30, vb13(0x8fc)
    0xb33: vb33(0x40) = CONST 
    0xb35: vb35 = MLOAD vb33(0x40)
    0xb36: vb36(0x0) = CONST 
    0xb38: vb38(0x40) = CONST 
    0xb3a: vb3a = MLOAD vb38(0x40)
    0xb3d: vb3d = SUB vb35, vb3a
    0xb42: vb42 = CALL vb31, vb12, vb2d, vb3a, vb3d, vb3a, vb36(0x0)
    0xb48: vb48 = ISZERO vb42
    0xb4a: vb4a = ISZERO vb48
    0xb4b: vb4b(0xb58) = CONST 
    0xb4e: JUMPI vb4b(0xb58), vb4a

    Begin block 0xb4f
    prev=[0xad9], succ=[]
    =================================
    0xb4f: vb4f = RETURNDATASIZE 
    0xb50: vb50(0x0) = CONST 
    0xb53: RETURNDATACOPY vb50(0x0), vb50(0x0), vb4f
    0xb54: vb54 = RETURNDATASIZE 
    0xb55: vb55(0x0) = CONST 
    0xb57: REVERT vb55(0x0), vb54

    Begin block 0xb58
    prev=[0xad9], succ=[]
    =================================
    0xb5a: RETURNPRIVATE va7darg0

}

function fallback()() public {
    Begin block 0xdb
    prev=[], succ=[]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xdf: REVERT vdc(0x0), vdc(0x0)

}

function saleFee()() public {
    Begin block 0xe0
    prev=[], succ=[0xe8, 0xec]
    =================================
    0xe1: ve1 = CALLVALUE 
    0xe3: ve3 = ISZERO ve1
    0xe4: ve4(0xec) = CONST 
    0xe7: JUMPI ve4(0xec), ve3

    Begin block 0xe8
    prev=[0xe0], succ=[]
    =================================
    0xe8: ve8(0x0) = CONST 
    0xeb: REVERT ve8(0x0), ve8(0x0)

    Begin block 0xec
    prev=[0xe0], succ=[0x468]
    =================================
    0xee: vee(0xf5) = CONST 
    0xf1: vf1(0x468) = CONST 
    0xf4: JUMP vf1(0x468)

    Begin block 0x468
    prev=[0xec], succ=[0xf5]
    =================================
    0x469: v469(0x2) = CONST 
    0x46b: v46b = SLOAD v469(0x2)
    0x46d: JUMP vee(0xf5)

    Begin block 0xf5
    prev=[0x468], succ=[]
    =================================
    0xf6: vf6(0x40) = CONST 
    0xf8: vf8 = MLOAD vf6(0x40)
    0xfc: MSTORE vf8, v46b
    0xfd: vfd(0x20) = CONST 
    0xff: vff = ADD vfd(0x20), vf8
    0x103: v103(0x40) = CONST 
    0x105: v105 = MLOAD v103(0x40)
    0x108: v108 = SUB vff, v105
    0x10a: RETURN v105, v108

}

function 0xfc5(vfc5arg0, vfc5arg1, vfc5arg2) private {
    Begin block 0xfc5
    prev=[], succ=[0xfd2, 0xfda]
    =================================
    0xfc6: vfc6(0x0) = CONST 
    0xfc9: vfc9(0x0) = CONST 
    0xfcc: vfcc = EQ vfc5arg1, vfc9(0x0)
    0xfcd: vfcd = ISZERO vfcc
    0xfce: vfce(0xfda) = CONST 
    0xfd1: JUMPI vfce(0xfda), vfcd

    Begin block 0xfd2
    prev=[0xfc5], succ=[0xb5ac]
    =================================
    0xfd2: vfd2(0x0) = CONST 
    0xfd6: vfd6(0xb5ac) = CONST 
    0xfd9: JUMP vfd6(0xb5ac)

    Begin block 0xb5ac
    prev=[0xfd2], succ=[]
    =================================
    0xb5b2: RETURNPRIVATE vfc5arg2, vfd2(0x0)

    Begin block 0xfda
    prev=[0xfc5], succ=[0xfea, 0xfeb]
    =================================
    0xfdd: vfdd = MUL vfc5arg1, vfc5arg0
    0xfe4: vfe4 = ISZERO vfc5arg1
    0xfe5: vfe5 = ISZERO vfe4
    0xfe6: vfe6(0xfeb) = CONST 
    0xfe9: JUMPI vfe6(0xfeb), vfe5

    Begin block 0xfea
    prev=[0xfda], succ=[]
    =================================
    0xfea: THROW 

    Begin block 0xfeb
    prev=[0xfda], succ=[0xff4, 0xff5]
    =================================
    0xfec: vfec = DIV vfdd, vfc5arg1
    0xfed: vfed = EQ vfec, vfc5arg0
    0xfee: vfee = ISZERO vfed
    0xfef: vfef = ISZERO vfee
    0xff0: vff0(0xff5) = CONST 
    0xff3: JUMPI vff0(0xff5), vfef

    Begin block 0xff4
    prev=[0xfeb], succ=[]
    =================================
    0xff4: THROW 

    Begin block 0xff5
    prev=[0xfeb], succ=[0xb5f8]
    =================================
    0x46a6: v46a6(0xb5f8) = CONST 
    0x46c6: JUMP v46a6(0xb5f8)

    Begin block 0xb5f8
    prev=[0xff5], succ=[]
    =================================
    0xb5fe: RETURNPRIVATE vfc5arg2, vfdd

}

