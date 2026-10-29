// ---- Gigahorse recovered facts ----
// Contract: pd_ccip_plasma_mainnet_0xc23071a8
// Public functions (16):
//   acceptOwnership()  [0x79ba5097]
//   getPool(address)  [0xbbe4f6db]
//   getPools(address[])  [0x5e63547a]
//   getTokenConfig(address)  [0xcb67e3b1]
//   owner()  [0x8da5cb5b]
//   setPool(address,address)  [0x4e847fc7]
//   transferOwnership(address)  [0xf2fde38b]
//   typeAndVersion()  [0x181f5a77]
//   unknown_0x10cbcf18()  [0x10cbcf18]
//   unknown_0x156194da()  [0x156194da]
//   unknown_0x3dc45772()  [0x3dc45772]
//   unknown_0x72d64a81()  [0x72d64a81]
//   unknown_0x7d3f2552()  [0x7d3f2552]
//   unknown_0xc1af6e03()  [0xc1af6e03]
//   unknown_0xddadfa8e()  [0xddadfa8e]
//   unknown_0xe677ae37()  [0xe677ae37]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => struct_442)   [from StorageOffset_Type]
//   slot 0x3, type: address[]   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (1):
//   unknown_0xe677ae37() guarded by 0x6
//   unknown_0xe677ae37() guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xe, 0x12]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x9: v9 = ISZERO v8
    0xa: va(0x12) = CONST 
    0xd: JUMPI va(0x12), v9

    Begin block 0xe
    prev=[0x0], succ=[]
    =================================
    0xe: ve(0x0) = CONST 
    0x11: REVERT ve(0x0), ve(0x0)

    Begin block 0x12
    prev=[0x0], succ=[0x24, 0x34d84]
    =================================
    0x13: v13(0x0) = CONST 
    0x15: v15 = CALLDATALOAD v13(0x0)
    0x16: v16(0xe0) = CONST 
    0x18: v18 = SHR v16(0xe0), v15
    0x1a: v1a(0x10cbcf18) = CONST 
    0x1f: v1f = EQ v1a(0x10cbcf18), v18
    0x21784: v21784(0x34d84) = CONST 
    0x217a4: JUMPI v21784(0x34d84), v1f

    Begin block 0x24
    prev=[0x12], succ=[0x2f, 0x34384]
    =================================
    0x25: v25(0x156194da) = CONST 
    0x2a: v2a = EQ v25(0x156194da), v18
    0x22184: v22184(0x34384) = CONST 
    0x221a4: JUMPI v22184(0x34384), v2a

    Begin block 0x2f
    prev=[0x24], succ=[0x3a, 0x33984]
    =================================
    0x30: v30(0x181f5a77) = CONST 
    0x35: v35 = EQ v30(0x181f5a77), v18
    0x22b84: v22b84(0x33984) = CONST 
    0x22ba4: JUMPI v22b84(0x33984), v35

    Begin block 0x3a
    prev=[0x2f], succ=[0x45, 0x32f84]
    =================================
    0x3b: v3b(0x3dc45772) = CONST 
    0x40: v40 = EQ v3b(0x3dc45772), v18
    0x23584: v23584(0x32f84) = CONST 
    0x235a4: JUMPI v23584(0x32f84), v40

    Begin block 0x45
    prev=[0x3a], succ=[0x50, 0x32584]
    =================================
    0x46: v46(0x4e847fc7) = CONST 
    0x4b: v4b = EQ v46(0x4e847fc7), v18
    0x23f84: v23f84(0x32584) = CONST 
    0x23fa4: JUMPI v23f84(0x32584), v4b

    Begin block 0x50
    prev=[0x45], succ=[0x5b, 0x31b84]
    =================================
    0x51: v51(0x5e63547a) = CONST 
    0x56: v56 = EQ v51(0x5e63547a), v18
    0x24984: v24984(0x31b84) = CONST 
    0x249a4: JUMPI v24984(0x31b84), v56

    Begin block 0x5b
    prev=[0x50], succ=[0x66, 0x31184]
    =================================
    0x5c: v5c(0x72d64a81) = CONST 
    0x61: v61 = EQ v5c(0x72d64a81), v18
    0x25384: v25384(0x31184) = CONST 
    0x253a4: JUMPI v25384(0x31184), v61

    Begin block 0x66
    prev=[0x5b], succ=[0x71, 0x30784]
    =================================
    0x67: v67(0x79ba5097) = CONST 
    0x6c: v6c = EQ v67(0x79ba5097), v18
    0x25d84: v25d84(0x30784) = CONST 
    0x25da4: JUMPI v25d84(0x30784), v6c

    Begin block 0x71
    prev=[0x66], succ=[0x7c, 0x2fd84]
    =================================
    0x72: v72(0x7d3f2552) = CONST 
    0x77: v77 = EQ v72(0x7d3f2552), v18
    0x26784: v26784(0x2fd84) = CONST 
    0x267a4: JUMPI v26784(0x2fd84), v77

    Begin block 0x7c
    prev=[0x71], succ=[0x87, 0x2f384]
    =================================
    0x7d: v7d(0x8da5cb5b) = CONST 
    0x82: v82 = EQ v7d(0x8da5cb5b), v18
    0x27184: v27184(0x2f384) = CONST 
    0x271a4: JUMPI v27184(0x2f384), v82

    Begin block 0x87
    prev=[0x7c], succ=[0x92, 0x2e984]
    =================================
    0x88: v88(0xbbe4f6db) = CONST 
    0x8d: v8d = EQ v88(0xbbe4f6db), v18
    0x27b84: v27b84(0x2e984) = CONST 
    0x27ba4: JUMPI v27b84(0x2e984), v8d

    Begin block 0x92
    prev=[0x87], succ=[0x9d, 0x2df84]
    =================================
    0x93: v93(0xc1af6e03) = CONST 
    0x98: v98 = EQ v93(0xc1af6e03), v18
    0x28584: v28584(0x2df84) = CONST 
    0x285a4: JUMPI v28584(0x2df84), v98

    Begin block 0x9d
    prev=[0x92], succ=[0xa8, 0x2d584]
    =================================
    0x9e: v9e(0xcb67e3b1) = CONST 
    0xa3: va3 = EQ v9e(0xcb67e3b1), v18
    0x28f84: v28f84(0x2d584) = CONST 
    0x28fa4: JUMPI v28f84(0x2d584), va3

    Begin block 0xa8
    prev=[0x9d], succ=[0xb3, 0x2cb84]
    =================================
    0xa9: va9(0xddadfa8e) = CONST 
    0xae: vae = EQ va9(0xddadfa8e), v18
    0x29984: v29984(0x2cb84) = CONST 
    0x299a4: JUMPI v29984(0x2cb84), vae

    Begin block 0xb3
    prev=[0xa8], succ=[0xbe, 0x2c184]
    =================================
    0xb4: vb4(0xe677ae37) = CONST 
    0xb9: vb9 = EQ vb4(0xe677ae37), v18
    0x2a384: v2a384(0x2c184) = CONST 
    0x2a3a4: JUMPI v2a384(0x2c184), vb9

    Begin block 0xbe
    prev=[0xb3], succ=[0xc8, 0x2b784]
    =================================
    0xbe: vbe(0xf2fde38b) = CONST 
    0xc3: vc3 = EQ vbe(0xf2fde38b), v18
    0x2ad84: v2ad84(0x2b784) = CONST 
    0x2ada4: JUMPI v2ad84(0x2b784), vc3

    Begin block 0xc8
    prev=[0xbe], succ=[]
    =================================
    0xc8: vc8(0x0) = CONST 
    0xcb: REVERT vc8(0x0), vc8(0x0)

    Begin block 0x2b784
    prev=[0xbe], succ=[]
    =================================
    0x2b7a4: v2b7a4(0xcc) = CONST 
    0x2b7c4: CALLPRIVATE v2b7a4(0xcc)

    Begin block 0x2c184
    prev=[0xb3], succ=[]
    =================================
    0x2c1a4: v2c1a4(0x1c1) = CONST 
    0x2c1c4: CALLPRIVATE v2c1a4(0x1c1)

    Begin block 0x2cb84
    prev=[0xa8], succ=[]
    =================================
    0x2cba4: v2cba4(0x385) = CONST 
    0x2cbc4: CALLPRIVATE v2cba4(0x385)

    Begin block 0x2d584
    prev=[0x9d], succ=[]
    =================================
    0x2d5a4: v2d5a4(0x4b5) = CONST 
    0x2d5c4: CALLPRIVATE v2d5a4(0x4b5)

    Begin block 0x2df84
    prev=[0x92], succ=[]
    =================================
    0x2dfa4: v2dfa4(0x587) = CONST 
    0x2dfc4: CALLPRIVATE v2dfa4(0x587)

    Begin block 0x2e984
    prev=[0x87], succ=[]
    =================================
    0x2e9a4: v2e9a4(0x621) = CONST 
    0x2e9c4: CALLPRIVATE v2e9a4(0x621)

    Begin block 0x2f384
    prev=[0x7c], succ=[]
    =================================
    0x2f3a4: v2f3a4(0x69f) = CONST 
    0x2f3c4: CALLPRIVATE v2f3a4(0x69f)

    Begin block 0x2fd84
    prev=[0x71], succ=[]
    =================================
    0x2fda4: v2fda4(0x6f1) = CONST 
    0x2fdc4: CALLPRIVATE v2fda4(0x6f1)

    Begin block 0x30784
    prev=[0x66], succ=[]
    =================================
    0x307a4: v307a4(0x760) = CONST 
    0x307c4: CALLPRIVATE v307a4(0x760)

    Begin block 0x31184
    prev=[0x5b], succ=[]
    =================================
    0x311a4: v311a4(0x849) = CONST 
    0x311c4: CALLPRIVATE v311a4(0x849)

    Begin block 0x31b84
    prev=[0x50], succ=[]
    =================================
    0x31ba4: v31ba4(0x8be) = CONST 
    0x31bc4: CALLPRIVATE v31ba4(0x8be)

    Begin block 0x32584
    prev=[0x45], succ=[]
    =================================
    0x325a4: v325a4(0x9b6) = CONST 
    0x325c4: CALLPRIVATE v325a4(0x9b6)

    Begin block 0x32f84
    prev=[0x3a], succ=[]
    =================================
    0x32fa4: v32fa4(0xba2) = CONST 
    0x32fc4: CALLPRIVATE v32fa4(0xba2)

    Begin block 0x33984
    prev=[0x2f], succ=[]
    =================================
    0x339a4: v339a4(0xc33) = CONST 
    0x339c4: CALLPRIVATE v339a4(0xc33)

    Begin block 0x34384
    prev=[0x24], succ=[]
    =================================
    0x343a4: v343a4(0xd45) = CONST 
    0x343c4: CALLPRIVATE v343a4(0xd45)

    Begin block 0x34d84
    prev=[0x12], succ=[]
    =================================
    0x34da4: v34da4(0xe82) = CONST 
    0x34dc4: CALLPRIVATE v34da4(0xe82)

}

function 0x1000(v1000arg0, v1000arg1) private {
    Begin block 0x1000
    prev=[], succ=[0x1010, 0x30de]
    =================================
    0x1001: v1001(0xffffffffffffffff) = CONST 
    0x100b: v100b = GT v1000arg0, v1001(0xffffffffffffffff)
    0x100c: v100c(0x30de) = CONST 
    0x100f: JUMPI v100c(0x30de), v100b

    Begin block 0x1010
    prev=[0x1000], succ=[]
    =================================
    0x1010: v1010(0x5) = CONST 
    0x1012: v1012 = SHL v1010(0x5), v1000arg0
    0x1013: v1013(0x20) = CONST 
    0x1015: v1015 = ADD v1013(0x20), v1012
    0x1017: RETURNPRIVATE v1000arg1, v1015

    Begin block 0x30de
    prev=[0x1000], succ=[]
    =================================
    0x30df: v30df(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3100: v3100(0x0) = CONST 
    0x3102: MSTORE v3100(0x0), v30df(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x3103: v3103(0x41) = CONST 
    0x3105: v3105(0x4) = CONST 
    0x3107: MSTORE v3105(0x4), v3103(0x41)
    0x3108: v3108(0x24) = CONST 
    0x310a: v310a(0x0) = CONST 
    0x310c: REVERT v310a(0x0), v3108(0x24)

}

function 0x1018(v1018arg0, v1018arg1) private {
    Begin block 0x1018
    prev=[], succ=[0x1022]
    =================================
    0x101a: v101a(0x1022) = CONST 
    0x101e: v101e(0x1000) = CONST 
    0x1021: v1021_0 = CALLPRIVATE v101e(0x1000), v1018arg0, v101a(0x1022)

    Begin block 0x1022
    prev=[0x1018], succ=[0x102f]
    =================================
    0x1023: v1023(0x102f) = CONST 
    0x1026: v1026(0x40) = CONST 
    0x1028: v1028 = MLOAD v1026(0x40)
    0x102b: v102b(0xf6f) = CONST 
    0x102e: CALLPRIVATE v102b(0xf6f), v1028, v1021_0, v1023(0x102f)

    Begin block 0x102f
    prev=[0x1022], succ=[0x105d]
    =================================
    0x1032: MSTORE v1028, v1018arg0
    0x1033: v1033(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = CONST 
    0x1054: v1054(0x105d) = CONST 
    0x1059: v1059(0x1000) = CONST 
    0x105c: v105c_0 = CALLPRIVATE v1059(0x1000), v1018arg0, v1054(0x105d)

    Begin block 0x105d
    prev=[0x102f], succ=[]
    =================================
    0x105e: v105e = ADD v105c_0, v1033(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1060: v1060(0x20) = CONST 
    0x1062: v1062 = CALLDATASIZE 
    0x1064: v1064 = ADD v1028, v1060(0x20)
    0x1065: CALLDATACOPY v1064, v1062, v105e
    0x1066: RETURNPRIVATE v1018arg1, v1028

}

function 0x1067(v1067arg0, v1067arg1, v1067arg2) private {
    Begin block 0x1067
    prev=[], succ=[0x1071, 0x312c]
    =================================
    0x1069: v1069 = MLOAD v1067arg0
    0x106b: v106b = LT v1067arg1, v1069
    0x106c: v106c = ISZERO v106b
    0x106d: v106d(0x312c) = CONST 
    0x1070: JUMPI v106d(0x312c), v106c

    Begin block 0x1071
    prev=[0x1067], succ=[]
    =================================
    0x1071: v1071(0x20) = CONST 
    0x1074: v1074(0x5) = CONST 
    0x1076: v1076 = SHL v1074(0x5), v1067arg1
    0x1077: v1077 = ADD v1076, v1067arg0
    0x1078: v1078 = ADD v1077, v1071(0x20)
    0x107a: RETURNPRIVATE v1067arg2, v1078

    Begin block 0x312c
    prev=[0x1067], succ=[]
    =================================
    0x312d: v312d(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x314e: v314e(0x0) = CONST 
    0x3150: MSTORE v314e(0x0), v312d(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x3151: v3151(0x32) = CONST 
    0x3153: v3153(0x4) = CONST 
    0x3155: MSTORE v3153(0x4), v3151(0x32)
    0x3156: v3156(0x24) = CONST 
    0x3158: v3158(0x0) = CONST 
    0x315a: REVERT v3158(0x0), v3156(0x24)

}

function 0x10aa(v10aaarg0, v10aaarg1, v10aaarg2) private {
    Begin block 0x10aa
    prev=[], succ=[0x10b6, 0x317a]
    =================================
    0x10ae: v10ae = ADD v10aaarg0, v10aaarg1
    0x10b1: v10b1 = GT v10aaarg0, v10ae
    0x10b2: v10b2(0x317a) = CONST 
    0x10b5: JUMPI v10b2(0x317a), v10b1

    Begin block 0x10b6
    prev=[0x10aa], succ=[]
    =================================
    0x10b6: RETURNPRIVATE v10aaarg2, v10ae

    Begin block 0x317a
    prev=[0x10aa], succ=[]
    =================================
    0x317b: v317b(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x319c: v319c(0x0) = CONST 
    0x319e: MSTORE v319c(0x0), v317b(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x319f: v319f(0x11) = CONST 
    0x31a1: v31a1(0x4) = CONST 
    0x31a3: MSTORE v31a1(0x4), v319f(0x11)
    0x31a4: v31a4(0x24) = CONST 
    0x31a6: v31a6(0x0) = CONST 
    0x31a8: REVERT v31a6(0x0), v31a4(0x24)

}

function 0x10e6(v10e6arg0, v10e6arg1, v10e6arg2) private {
    Begin block 0x10e6
    prev=[], succ=[0x10fe, 0x11df]
    =================================
    0x10e7: v10e7(0xffffffffffffffff) = CONST 
    0x10f0: v10f0(0x3) = CONST 
    0x10f2: v10f2 = SLOAD v10f0(0x3)
    0x10f4: v10f4 = AND v10e6arg0, v10e7(0xffffffffffffffff)
    0x10f8: v10f8 = LT v10f4, v10f2
    0x10f9: v10f9 = ISZERO v10f8
    0x10fa: v10fa(0x11df) = CONST 
    0x10fd: JUMPI v10fa(0x11df), v10f9

    Begin block 0x10fe
    prev=[0x10e6], succ=[0x1113]
    =================================
    0x10fe: v10fe(0xffffffffffffffff) = CONST 
    0x1107: v1107 = AND v10fe(0xffffffffffffffff), v10e6arg1
    0x110a: v110a(0x1113) = CONST 
    0x110f: v110f(0x10aa) = CONST 
    0x1112: v1112_0 = CALLPRIVATE v110f(0x10aa), v1107, v10f4, v110a(0x1113)

    Begin block 0x1113
    prev=[0x10fe], succ=[0x1119, 0x11ce]
    =================================
    0x1114: v1114 = GT v1112_0, v10f2
    0x1115: v1115(0x11ce) = CONST 
    0x1118: JUMPI v1115(0x11ce), v1114

    Begin block 0x1119
    prev=[0x1113, 0x11da], succ=[0x1124]
    =================================
    0x1119_0x1: v1119_1 = PHI v1107, v11d1
    0x111c: v111c(0x1124) = CONST 
    0x1120: v1120(0x1018) = CONST 
    0x1123: v1123_0 = CALLPRIVATE v1120(0x1018), v1119_1, v111c(0x1124)

    Begin block 0x1124
    prev=[0x1119], succ=[0x112d]
    =================================
    0x1126: v1126(0x0) = CONST 
    0x1129: v1129(0x3) = CONST 
    0x112b: v112b = SLOAD v1129(0x3)
    0x8518: v8518(0x112d) = CONST 
    0x8538: JUMP v8518(0x112d)

    Begin block 0x112d
    prev=[0x1124, 0x119a], succ=[0x1135, 0x113b]
    =================================
    0x112d_0x0: v112d_0 = PHI v1126(0x0), v119c
    0x112d_0x2: v112d_2 = PHI v1107, v11d1
    0x1130: v1130 = LT v112d_0, v112d_2
    0x1131: v1131(0x113b) = CONST 
    0x1134: JUMPI v1131(0x113b), v1130

    Begin block 0x1135
    prev=[0x112d], succ=[]
    =================================
    0x113a: RETURNPRIVATE v10e6arg2, v1123_0

    Begin block 0x113b
    prev=[0x112d], succ=[0x1145]
    =================================
    0x113b_0x0: v113b_0 = PHI v1126(0x0), v119c
    0x113c: v113c(0x1145) = CONST 
    0x1141: v1141(0x10aa) = CONST 
    0x1144: v1144_0 = CALLPRIVATE v1141(0x10aa), v10f4, v113b_0, v113c(0x1145)

    Begin block 0x1145
    prev=[0x113b], succ=[0x1150, 0x11a1]
    =================================
    0x1146: v1146(0x0) = CONST 
    0x114a: v114a = LT v1144_0, v112b
    0x114b: v114b = ISZERO v114a
    0x114c: v114c(0x11a1) = CONST 
    0x114f: JUMPI v114c(0x11a1), v114b

    Begin block 0x1150
    prev=[0x1145], succ=[0x119a]
    =================================
    0x1150: v1150(0x3) = CONST 
    0x1150_0x2: v1150_2 = PHI v1126(0x0), v119c
    0x1153: MSTORE v1146(0x0), v1150(0x3)
    0x1154: v1154(0xc2575a0e9e593c00f959f8c92f12db2869c3395a3b0502d05e2516446f71f85b) = CONST 
    0x1175: v1175 = ADD v1154(0xc2575a0e9e593c00f959f8c92f12db2869c3395a3b0502d05e2516446f71f85b), v1144_0
    0x1176: v1176 = SLOAD v1175
    0x1177: v1177(0x1) = CONST 
    0x117b: v117b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1190: v1190 = AND v117b(0xffffffffffffffffffffffffffffffffffffffff), v1176
    0x1191: v1191(0x119a) = CONST 
    0x1196: v1196(0x1067) = CONST 
    0x1199: v1199_0 = CALLPRIVATE v1196(0x1067), v1123_0, v1150_2, v1191(0x119a)

    Begin block 0x119a
    prev=[0x1150], succ=[0x112d]
    =================================
    0x119a_0x2: v119a_2 = PHI v1126(0x0), v119c
    0x119b: MSTORE v1199_0, v1190
    0x119c: v119c = ADD v119a_2, v1177(0x1)
    0x119d: v119d(0x112d) = CONST 
    0x11a0: JUMP v119d(0x112d)

    Begin block 0x11a1
    prev=[0x1145], succ=[]
    =================================
    0x11a3: v11a3(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x11c4: v11c4(0x24) = CONST 
    0x11c7: MSTORE v1146(0x0), v11a3(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x11c8: v11c8(0x32) = CONST 
    0x11ca: v11ca(0x4) = CONST 
    0x11cc: MSTORE v11ca(0x4), v11c8(0x32)
    0x11cd: REVERT v1146(0x0), v11c4(0x24)

    Begin block 0x11ce
    prev=[0x1113], succ=[0x11da, 0x31c8]
    =================================
    0x11d1: v11d1 = SUB v10f2, v10f4
    0x11d5: v11d5 = GT v11d1, v10f2
    0x11d6: v11d6(0x31c8) = CONST 
    0x11d9: JUMPI v11d6(0x31c8), v11d5

    Begin block 0x11da
    prev=[0x11ce], succ=[0x1119]
    =================================
    0x11da: v11da = CODESIZE 
    0x11db: v11db(0x1119) = CONST 
    0x11de: JUMP v11db(0x1119)

    Begin block 0x31c8
    prev=[0x11ce], succ=[]
    =================================
    0x31c9: v31c9(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x31ea: v31ea(0x0) = CONST 
    0x31ec: MSTORE v31ea(0x0), v31c9(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x31ed: v31ed(0x11) = CONST 
    0x31ef: v31ef(0x4) = CONST 
    0x31f1: MSTORE v31ef(0x4), v31ed(0x11)
    0x31f2: v31f2(0x24) = CONST 
    0x31f4: v31f4(0x0) = CONST 
    0x31f6: REVERT v31f4(0x0), v31f2(0x24)

    Begin block 0x11df
    prev=[0x10e6], succ=[]
    =================================
    0x11e3: v11e3(0x60) = CONST 
    0x11e6: RETURNPRIVATE v10e6arg2, v11e3(0x60)

}

function 0x11e7(v11e7arg0) private {
    Begin block 0x11e7
    prev=[], succ=[0x1207, 0x1208]
    =================================
    0x11e8: v11e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11fd: v11fd(0x1) = CONST 
    0x11ff: v11ff = SLOAD v11fd(0x1)
    0x1200: v1200 = AND v11ff, v11e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1201: v1201 = CALLER 
    0x1202: v1202 = SUB v1201, v1200
    0x1203: v1203(0x1208) = CONST 
    0x1206: JUMPI v1203(0x1208), v1202

    Begin block 0x1207
    prev=[0x11e7], succ=[]
    =================================
    0x1207: RETURNPRIVATE v11e7arg0

    Begin block 0x1208
    prev=[0x11e7], succ=[]
    =================================
    0x1209: v1209(0x2b5c74de00000000000000000000000000000000000000000000000000000000) = CONST 
    0x122a: v122a(0x0) = CONST 
    0x122c: MSTORE v122a(0x0), v1209(0x2b5c74de00000000000000000000000000000000000000000000000000000000)
    0x122d: v122d(0x4) = CONST 
    0x122f: v122f(0x0) = CONST 
    0x1231: REVERT v122f(0x0), v122d(0x4)

}

function 0x1232(v1232arg0, v1232arg1, v1232arg2) private {
    Begin block 0x1232
    prev=[], succ=[0x123c, 0x3216]
    =================================
    0x1234: v1234 = SLOAD v1232arg0
    0x1236: v1236 = LT v1232arg1, v1234
    0x1237: v1237 = ISZERO v1236
    0x1238: v1238(0x3216) = CONST 
    0x123b: JUMPI v1238(0x3216), v1237

    Begin block 0x123c
    prev=[0x1232], succ=[]
    =================================
    0x123c: v123c(0x0) = CONST 
    0x123e: MSTORE v123c(0x0), v1232arg0
    0x123f: v123f(0x20) = CONST 
    0x1241: v1241(0x0) = CONST 
    0x1243: v1243 = SHA3 v1241(0x0), v123f(0x20)
    0x1244: v1244 = ADD v1243, v1232arg1
    0x1246: v1246(0x0) = CONST 
    0x1249: RETURNPRIVATE v1232arg2, v1246(0x0), v1244

    Begin block 0x3216
    prev=[0x1232], succ=[]
    =================================
    0x3217: v3217(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3238: v3238(0x0) = CONST 
    0x323a: MSTORE v3238(0x0), v3217(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x323b: v323b(0x32) = CONST 
    0x323d: v323d(0x4) = CONST 
    0x323f: MSTORE v323d(0x4), v323b(0x32)
    0x3240: v3240(0x24) = CONST 
    0x3242: v3242(0x0) = CONST 
    0x3244: REVERT v3242(0x0), v3240(0x24)

}

function 0x13e0(v13e0arg0, v13e0arg1) private {
    Begin block 0x13e0
    prev=[], succ=[0x13f8, 0x143a0x13e0]
    =================================
    0x13e2: v13e2(0x0) = CONST 
    0x13e4: MSTORE v13e2(0x0), v13e0arg0
    0x13e5: v13e5(0x6) = CONST 
    0x13e7: v13e7(0x20) = CONST 
    0x13e9: MSTORE v13e7(0x20), v13e5(0x6)
    0x13ea: v13ea(0x40) = CONST 
    0x13ec: v13ec(0x0) = CONST 
    0x13ee: v13ee = SHA3 v13ec(0x0), v13ea(0x40)
    0x13ef: v13ef = SLOAD v13ee
    0x13f0: v13f0 = ISZERO v13ef
    0x13f1: v13f1(0x0) = CONST 
    0x13f3: v13f3 = EQ v13f1(0x0), v13f0
    0x13f4: v13f4(0x143a) = CONST 
    0x13f7: JUMPI v13f4(0x143a), v13f3

    Begin block 0x13f8
    prev=[0x13e0], succ=[0x140c, 0x3300]
    =================================
    0x13f8: v13f8(0x5) = CONST 
    0x13fa: v13fa = SLOAD v13f8(0x5)
    0x13fb: v13fb(0x10000000000000000) = CONST 
    0x1406: v1406 = LT v13fa, v13fb(0x10000000000000000)
    0x1407: v1407 = ISZERO v1406
    0x1408: v1408(0x3300) = CONST 
    0x140b: JUMPI v1408(0x3300), v1407

    Begin block 0x140c
    prev=[0x13f8], succ=[0x10b2a]
    =================================
    0x140c: v140c(0x1421) = CONST 
    0x140f: v140f(0x10b2a) = CONST 
    0x1413: v1413(0x1) = CONST 
    0x1417: v1417 = ADD v13fa, v1413(0x1)
    0x1418: v1418(0x5) = CONST 
    0x141a: SSTORE v1418(0x5), v1417
    0x141b: v141b(0x5) = CONST 
    0x141d: v141d(0x1232) = CONST 
    0x1420: v1420_0, v1420_1 = CALLPRIVATE v141d(0x1232), v141b(0x5), v13fa, v140f(0x10b2a)

    Begin block 0x10b2a
    prev=[0x140c], succ=[0x1421]
    =================================
    0x10b2e: v10b2e = SLOAD v1420_1
    0x10b30: v10b30(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b52: v10b52(0x3) = CONST 
    0x10b54: v10b54 = SHL v10b52(0x3), v1420_0
    0x10b57: v10b57 = SHL v10b54, v13e0arg0
    0x10b59: v10b59 = SHL v10b54, v10b30(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x10b5a: v10b5a = NOT v10b59
    0x10b5b: v10b5b = AND v10b5a, v10b2e
    0x10b5c: v10b5c = OR v10b5b, v10b57
    0x10b5e: JUMP v140c(0x1421)

    Begin block 0x1421
    prev=[0x10b2a], succ=[]
    =================================
    0x1423: SSTORE v1420_1, v10b5c
    0x1424: v1424(0x5) = CONST 
    0x1426: v1426 = SLOAD v1424(0x5)
    0x1428: v1428(0x0) = CONST 
    0x142a: MSTORE v1428(0x0), v13e0arg0
    0x142b: v142b(0x6) = CONST 
    0x142d: v142d(0x20) = CONST 
    0x142f: MSTORE v142d(0x20), v142b(0x6)
    0x1430: v1430(0x40) = CONST 
    0x1432: v1432(0x0) = CONST 
    0x1434: v1434 = SHA3 v1432(0x0), v1430(0x40)
    0x1435: SSTORE v1434, v1426
    0x1436: v1436(0x1) = CONST 
    0x1439: RETURNPRIVATE v13e0arg1, v1436(0x1)

    Begin block 0x3300
    prev=[0x13f8], succ=[]
    =================================
    0x3301: v3301(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3322: v3322(0x0) = CONST 
    0x3324: MSTORE v3322(0x0), v3301(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x3325: v3325(0x41) = CONST 
    0x3327: v3327(0x4) = CONST 
    0x3329: MSTORE v3327(0x4), v3325(0x41)
    0x332a: v332a(0x24) = CONST 
    0x332c: v332c(0x0) = CONST 
    0x332e: REVERT v332c(0x0), v332a(0x24)

    Begin block 0x143a0x13e0
    prev=[0x13e0], succ=[]
    =================================
    0x143c0x13e0: v13e0143c(0x0) = CONST 
    0x143f0x13e0: RETURNPRIVATE v13e0arg1, v13e0143c(0x0)

}

function 0x1440(v1440arg0, v1440arg1) private {
    Begin block 0x1440
    prev=[], succ=[0x1458, 0x143a0x1440]
    =================================
    0x1442: v1442(0x0) = CONST 
    0x1444: MSTORE v1442(0x0), v1440arg0
    0x1445: v1445(0x4) = CONST 
    0x1447: v1447(0x20) = CONST 
    0x1449: MSTORE v1447(0x20), v1445(0x4)
    0x144a: v144a(0x40) = CONST 
    0x144c: v144c(0x0) = CONST 
    0x144e: v144e = SHA3 v144c(0x0), v144a(0x40)
    0x144f: v144f = SLOAD v144e
    0x1450: v1450 = ISZERO v144f
    0x1451: v1451(0x0) = CONST 
    0x1453: v1453 = EQ v1451(0x0), v1450
    0x1454: v1454(0x143a) = CONST 
    0x1457: JUMPI v1454(0x143a), v1453

    Begin block 0x1458
    prev=[0x1440], succ=[0x146c, 0x334e]
    =================================
    0x1458: v1458(0x3) = CONST 
    0x145a: v145a = SLOAD v1458(0x3)
    0x145b: v145b(0x10000000000000000) = CONST 
    0x1466: v1466 = LT v145a, v145b(0x10000000000000000)
    0x1467: v1467 = ISZERO v1466
    0x1468: v1468(0x334e) = CONST 
    0x146b: JUMPI v1468(0x334e), v1467

    Begin block 0x146c
    prev=[0x1458], succ=[0x10b7e]
    =================================
    0x146c: v146c(0x1481) = CONST 
    0x146f: v146f(0x10b7e) = CONST 
    0x1473: v1473(0x1) = CONST 
    0x1477: v1477 = ADD v145a, v1473(0x1)
    0x1478: v1478(0x3) = CONST 
    0x147a: SSTORE v1478(0x3), v1477
    0x147b: v147b(0x3) = CONST 
    0x147d: v147d(0x1232) = CONST 
    0x1480: v1480_0, v1480_1 = CALLPRIVATE v147d(0x1232), v147b(0x3), v145a, v146f(0x10b7e)

    Begin block 0x10b7e
    prev=[0x146c], succ=[0x1481]
    =================================
    0x10b82: v10b82 = SLOAD v1480_1
    0x10b84: v10b84(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ba6: v10ba6(0x3) = CONST 
    0x10ba8: v10ba8 = SHL v10ba6(0x3), v1480_0
    0x10bab: v10bab = SHL v10ba8, v1440arg0
    0x10bad: v10bad = SHL v10ba8, v10b84(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x10bae: v10bae = NOT v10bad
    0x10baf: v10baf = AND v10bae, v10b82
    0x10bb0: v10bb0 = OR v10baf, v10bab
    0x10bb2: JUMP v146c(0x1481)

    Begin block 0x1481
    prev=[0x10b7e], succ=[]
    =================================
    0x1483: SSTORE v1480_1, v10bb0
    0x1484: v1484(0x3) = CONST 
    0x1486: v1486 = SLOAD v1484(0x3)
    0x1488: v1488(0x0) = CONST 
    0x148a: MSTORE v1488(0x0), v1440arg0
    0x148b: v148b(0x4) = CONST 
    0x148d: v148d(0x20) = CONST 
    0x148f: MSTORE v148d(0x20), v148b(0x4)
    0x1490: v1490(0x40) = CONST 
    0x1492: v1492(0x0) = CONST 
    0x1494: v1494 = SHA3 v1492(0x0), v1490(0x40)
    0x1495: SSTORE v1494, v1486
    0x1496: v1496(0x1) = CONST 
    0x1499: RETURNPRIVATE v1440arg1, v1496(0x1)

    Begin block 0x334e
    prev=[0x1458], succ=[]
    =================================
    0x334f: v334f(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3370: v3370(0x0) = CONST 
    0x3372: MSTORE v3370(0x0), v334f(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x3373: v3373(0x41) = CONST 
    0x3375: v3375(0x4) = CONST 
    0x3377: MSTORE v3375(0x4), v3373(0x41)
    0x3378: v3378(0x24) = CONST 
    0x337a: v337a(0x0) = CONST 
    0x337c: REVERT v337a(0x0), v3378(0x24)

    Begin block 0x143a0x1440
    prev=[0x1440], succ=[]
    =================================
    0x143c0x1440: v1440143c(0x0) = CONST 
    0x143f0x1440: RETURNPRIVATE v1440arg1, v1440143c(0x0)

}

function 0xe677ae37() public {
    Begin block 0x1c1
    prev=[], succ=[0x1c7, 0x29b4]
    =================================
    0x1c2: v1c2 = CALLVALUE 
    0x1c3: v1c3(0x29b4) = CONST 
    0x1c6: JUMPI v1c3(0x29b4), v1c2

    Begin block 0x1c7
    prev=[0x1c1], succ=[0x1f1, 0x29d8]
    =================================
    0x1c7: v1c7(0x40) = CONST 
    0x1c9: v1c9(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x1ea: v1ea = CALLDATASIZE 
    0x1eb: v1eb = ADD v1ea, v1c9(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x1ec: v1ec = SLT v1eb, v1c7(0x40)
    0x1ed: v1ed(0x29d8) = CONST 
    0x1f0: JUMPI v1ed(0x29d8), v1ec

    Begin block 0x1f1
    prev=[0x1c7], succ=[0x1f8]
    =================================
    0x1f1: v1f1(0x1f8) = CONST 
    0x1f4: v1f4(0xf0d) = CONST 
    0x1f7: v1f7_0 = CALLPRIVATE v1f4(0xf0d), v1f1(0x1f8)

    Begin block 0x1f8
    prev=[0x1f1], succ=[0x200]
    =================================
    0x1f9: v1f9(0x200) = CONST 
    0x1fc: v1fc(0xf30) = CONST 
    0x1ff: v1ff_0 = CALLPRIVATE v1fc(0xf30), v1f9(0x200)

    Begin block 0x200
    prev=[0x1f8], succ=[0x217]
    =================================
    0x201: v201(0x217) = CONST 
    0x204: v204 = CALLER 
    0x205: v205(0x0) = CONST 
    0x207: MSTORE v205(0x0), v204
    0x208: v208(0x6) = CONST 
    0x20a: v20a(0x20) = CONST 
    0x20c: MSTORE v20a(0x20), v208(0x6)
    0x20d: v20d(0x40) = CONST 
    0x20f: v20f(0x0) = CONST 
    0x211: v211 = SHA3 v20f(0x0), v20d(0x40)
    0x212: v212 = SLOAD v211
    0x213: v213 = ISZERO v212
    0x214: v214 = ISZERO v213
    0x216: JUMP v201(0x217)

    Begin block 0x217
    prev=[0x200], succ=[0x21e, 0x363]
    =================================
    0x218: v218 = ISZERO v214
    0x21a: v21a(0x363) = CONST 
    0x21d: JUMPI v21a(0x363), v218

    Begin block 0x21e
    prev=[0x217, 0x363], succ=[0x223, 0x335]
    =================================
    0x21e_0x0: v21e_0 = PHI v218, v380
    0x21f: v21f(0x335) = CONST 
    0x222: JUMPI v21f(0x335), v21e_0

    Begin block 0x223
    prev=[0x21e], succ=[0x240, 0x30b]
    =================================
    0x223: v223(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x238: v238 = AND v223(0xffffffffffffffffffffffffffffffffffffffff), v1ff_0
    0x23b: v23b = ISZERO v238
    0x23c: v23c(0x30b) = CONST 
    0x23f: JUMPI v23c(0x30b), v23b

    Begin block 0x240
    prev=[0x223], succ=[0x280, 0x2dd]
    =================================
    0x240: v240(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x255: v255 = AND v240(0xffffffffffffffffffffffffffffffffffffffff), v1f7_0
    0x257: v257(0x0) = CONST 
    0x259: MSTORE v257(0x0), v255
    0x25a: v25a(0x2) = CONST 
    0x25c: v25c(0x20) = CONST 
    0x25e: MSTORE v25c(0x20), v25a(0x2)
    0x25f: v25f(0x40) = CONST 
    0x261: v261(0x0) = CONST 
    0x263: v263 = SHA3 v261(0x0), v25f(0x40)
    0x264: v264(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27a: v27a = SLOAD v263
    0x27b: v27b = AND v27a, v264(0xffffffffffffffffffffffffffffffffffffffff)
    0x27c: v27c(0x2dd) = CONST 
    0x27f: JUMPI v27c(0x2dd), v27b

    Begin block 0x280
    prev=[0x240], succ=[0x2b6]
    =================================
    0x280: v280(0x1) = CONST 
    0x282: v282 = ADD v280(0x1), v263
    0x284: v284 = SLOAD v282
    0x285: v285(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x2a6: v2a6 = AND v285(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v284
    0x2a8: v2a8 = OR v238, v2a6
    0x2aa: SSTORE v282, v2a8
    0x2ab: v2ab(0x0) = CONST 
    0x2ae: v2ae(0x2b6) = CONST 
    0x2b2: v2b2(0x1440) = CONST 
    0x2b5: v2b5_0 = CALLPRIVATE v2b2(0x1440), v255, v2ae(0x2b6)

    Begin block 0x2b6
    prev=[0x280], succ=[]
    =================================
    0x2b8: v2b8(0xc54c3051ff16e63bb9203214432372aca006c589e3653619b577a3265675b716) = CONST 
    0x2db: LOG4 v2ab(0x0), v2ab(0x0), v2b8(0xc54c3051ff16e63bb9203214432372aca006c589e3653619b577a3265675b716), v255, v2ab(0x0), v238
    0x2dc: STOP 

    Begin block 0x2dd
    prev=[0x240], succ=[]
    =================================
    0x2df: v2df(0x45ed80e900000000000000000000000000000000000000000000000000000000) = CONST 
    0x300: v300(0x0) = CONST 
    0x302: MSTORE v300(0x0), v2df(0x45ed80e900000000000000000000000000000000000000000000000000000000)
    0x303: v303(0x4) = CONST 
    0x305: MSTORE v303(0x4), v255
    0x306: v306(0x24) = CONST 
    0x308: v308(0x0) = CONST 
    0x30a: REVERT v308(0x0), v306(0x24)

    Begin block 0x30b
    prev=[0x223], succ=[]
    =================================
    0x30c: v30c(0xd92e233d00000000000000000000000000000000000000000000000000000000) = CONST 
    0x32d: v32d(0x0) = CONST 
    0x32f: MSTORE v32d(0x0), v30c(0xd92e233d00000000000000000000000000000000000000000000000000000000)
    0x330: v330(0x4) = CONST 
    0x332: v332(0x0) = CONST 
    0x334: REVERT v332(0x0), v330(0x4)

    Begin block 0x335
    prev=[0x21e], succ=[]
    =================================
    0x336: v336(0x51ca1ec300000000000000000000000000000000000000000000000000000000) = CONST 
    0x357: v357(0x0) = CONST 
    0x359: MSTORE v357(0x0), v336(0x51ca1ec300000000000000000000000000000000000000000000000000000000)
    0x35a: v35a = CALLER 
    0x35b: v35b(0x4) = CONST 
    0x35d: MSTORE v35b(0x4), v35a
    0x35e: v35e(0x24) = CONST 
    0x360: v360(0x0) = CONST 
    0x362: REVERT v360(0x0), v35e(0x24)

    Begin block 0x363
    prev=[0x217], succ=[0x21e]
    =================================
    0x365: v365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37a: v37a(0x1) = CONST 
    0x37c: v37c = SLOAD v37a(0x1)
    0x37d: v37d = AND v37c, v365(0xffffffffffffffffffffffffffffffffffffffff)
    0x37e: v37e = CALLER 
    0x37f: v37f = EQ v37e, v37d
    0x380: v380 = ISZERO v37f
    0x381: v381(0x21e) = CONST 
    0x384: JUMP v381(0x21e)

    Begin block 0x29d8
    prev=[0x1c7], succ=[]
    =================================
    0x29d9: v29d9(0x0) = CONST 
    0x29dc: REVERT v29d9(0x0), v29d9(0x0)

    Begin block 0x29b4
    prev=[0x1c1], succ=[]
    =================================
    0x29b5: v29b5(0x0) = CONST 
    0x29b8: REVERT v29b5(0x0), v29b5(0x0)

}

function 0xddadfa8e() public {
    Begin block 0x385
    prev=[], succ=[0x38b, 0x29fc]
    =================================
    0x386: v386 = CALLVALUE 
    0x387: v387(0x29fc) = CONST 
    0x38a: JUMPI v387(0x29fc), v386

    Begin block 0x38b
    prev=[0x385], succ=[0x3b5, 0x2a20]
    =================================
    0x38b: v38b(0x40) = CONST 
    0x38d: v38d(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x3ae: v3ae = CALLDATASIZE 
    0x3af: v3af = ADD v3ae, v38d(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x3b0: v3b0 = SLT v3af, v38b(0x40)
    0x3b1: v3b1(0x2a20) = CONST 
    0x3b4: JUMPI v3b1(0x2a20), v3b0

    Begin block 0x3b5
    prev=[0x38b], succ=[0x3bc]
    =================================
    0x3b5: v3b5(0x3bc) = CONST 
    0x3b8: v3b8(0xf0d) = CONST 
    0x3bb: v3bb_0 = CALLPRIVATE v3b8(0xf0d), v3b5(0x3bc)

    Begin block 0x3bc
    prev=[0x3b5], succ=[0x3d9]
    =================================
    0x3bd: v3bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d2: v3d2(0x3d9) = CONST 
    0x3d5: v3d5(0xf30) = CONST 
    0x3d8: v3d8_0 = CALLPRIVATE v3d5(0xf30), v3d2(0x3d9)

    Begin block 0x3d9
    prev=[0x3bc], succ=[0x408, 0x2a44]
    =================================
    0x3db: v3db = AND v3bb_0, v3bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x3de: v3de(0x0) = CONST 
    0x3e0: MSTORE v3de(0x0), v3db
    0x3e1: v3e1(0x2) = CONST 
    0x3e3: v3e3(0x20) = CONST 
    0x3e5: MSTORE v3e3(0x20), v3e1(0x2)
    0x3e6: v3e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd(0x0) = CONST 
    0x3ff: v3ff = SHA3 v3fd(0x0), v3fb(0x40)
    0x400: v400 = SLOAD v3ff
    0x401: v401 = AND v400, v3e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x402: v402 = CALLER 
    0x403: v403 = SUB v402, v401
    0x404: v404(0x2a44) = CONST 
    0x407: JUMPI v404(0x2a44), v403

    Begin block 0x408
    prev=[0x3d9], succ=[]
    =================================
    0x408: v408(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41f: v41f(0x0) = CONST 
    0x421: MSTORE v41f(0x0), v3db
    0x422: v422(0x2) = CONST 
    0x424: v424(0x20) = CONST 
    0x426: MSTORE v424(0x20), v422(0x2)
    0x427: v427(0x1) = CONST 
    0x429: v429(0x40) = CONST 
    0x42b: v42b(0x0) = CONST 
    0x42d: v42d = SHA3 v42b(0x0), v429(0x40)
    0x42e: v42e = ADD v42d, v427(0x1)
    0x431: v431 = AND v3d8_0, v408(0xffffffffffffffffffffffffffffffffffffffff)
    0x432: v432(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x454: v454 = SLOAD v42e
    0x455: v455 = AND v454, v432(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x456: v456 = OR v455, v431
    0x458: SSTORE v42e, v456
    0x459: v459 = AND v3d8_0, v408(0xffffffffffffffffffffffffffffffffffffffff)
    0x45b: v45b = CALLER 
    0x45d: v45d(0xc54c3051ff16e63bb9203214432372aca006c589e3653619b577a3265675b716) = CONST 
    0x47e: v47e(0x0) = CONST 
    0x481: LOG4 v47e(0x0), v47e(0x0), v45d(0xc54c3051ff16e63bb9203214432372aca006c589e3653619b577a3265675b716), v3db, v45b, v459
    0x482: STOP 

    Begin block 0x2a44
    prev=[0x3d9], succ=[]
    =================================
    0x2a46: v2a46(0xed5d85b500000000000000000000000000000000000000000000000000000000) = CONST 
    0x2a67: v2a67(0x0) = CONST 
    0x2a69: MSTORE v2a67(0x0), v2a46(0xed5d85b500000000000000000000000000000000000000000000000000000000)
    0x2a6a: v2a6a = CALLER 
    0x2a6b: v2a6b(0x4) = CONST 
    0x2a6d: MSTORE v2a6b(0x4), v2a6a
    0x2a6e: v2a6e(0x24) = CONST 
    0x2a70: MSTORE v2a6e(0x24), v3db
    0x2a71: v2a71(0x44) = CONST 
    0x2a73: v2a73(0x0) = CONST 
    0x2a75: REVERT v2a73(0x0), v2a71(0x44)

    Begin block 0x2a20
    prev=[0x38b], succ=[]
    =================================
    0x2a21: v2a21(0x0) = CONST 
    0x2a24: REVERT v2a21(0x0), v2a21(0x0)

    Begin block 0x29fc
    prev=[0x385], succ=[]
    =================================
    0x29fd: v29fd(0x0) = CONST 
    0x2a00: REVERT v29fd(0x0), v29fd(0x0)

}

function getTokenConfig(address)() public {
    Begin block 0x4b5
    prev=[], succ=[0x4bb, 0x2a95]
    =================================
    0x4b6: v4b6 = CALLVALUE 
    0x4b7: v4b7(0x2a95) = CONST 
    0x4ba: JUMPI v4b7(0x2a95), v4b6

    Begin block 0x4bb
    prev=[0x4b5], succ=[0x4e5, 0x2ab9]
    =================================
    0x4bb: v4bb(0x20) = CONST 
    0x4bd: v4bd(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x4de: v4de = CALLDATASIZE 
    0x4df: v4df = ADD v4de, v4bd(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x4e0: v4e0 = SLT v4df, v4bb(0x20)
    0x4e1: v4e1(0x2ab9) = CONST 
    0x4e4: JUMPI v4e1(0x2ab9), v4e0

    Begin block 0x4e5
    prev=[0x4bb], succ=[0x501]
    =================================
    0x4e5: v4e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4fa: v4fa(0x501) = CONST 
    0x4fd: v4fd(0xf0d) = CONST 
    0x500: v500_0 = CALLPRIVATE v4fd(0xf0d), v4fa(0x501)

    Begin block 0x501
    prev=[0x4e5], succ=[0x510]
    =================================
    0x502: v502(0x0) = CONST 
    0x504: v504(0x40) = CONST 
    0x507: v507 = MLOAD v504(0x40)
    0x508: v508(0x510) = CONST 
    0x50c: v50c(0xf53) = CONST 
    0x50f: CALLPRIVATE v50c(0xf53), v507, v508(0x510)

    Begin block 0x510
    prev=[0x501], succ=[0x54c]
    =================================
    0x513: MSTORE v507, v502(0x0)
    0x515: v515(0x20) = CONST 
    0x518: v518 = ADD v507, v515(0x20)
    0x519: MSTORE v518, v502(0x0)
    0x51a: v51a = ADD v507, v504(0x40)
    0x51b: MSTORE v51a, v502(0x0)
    0x51c: v51c = AND v500_0, v4e5(0xffffffffffffffffffffffffffffffffffffffff)
    0x51d: v51d(0x0) = CONST 
    0x51f: MSTORE v51d(0x0), v51c
    0x520: v520(0x2) = CONST 
    0x522: v522(0x20) = CONST 
    0x524: MSTORE v522(0x20), v520(0x2)
    0x525: v525(0x60) = CONST 
    0x527: v527(0x40) = CONST 
    0x529: v529(0x0) = CONST 
    0x52b: v52b = SHA3 v529(0x0), v527(0x40)
    0x52c: v52c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x541: v541(0x40) = CONST 
    0x543: v543 = MLOAD v541(0x40)
    0x544: v544(0x54c) = CONST 
    0x548: v548(0xf53) = CONST 
    0x54b: CALLPRIVATE v548(0xf53), v543, v544(0x54c)

    Begin block 0x54c
    prev=[0x510], succ=[]
    =================================
    0x550: v550 = SLOAD v52b
    0x551: v551 = AND v550, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x555: MSTORE v543, v551
    0x556: v556(0x40) = CONST 
    0x559: v559(0x2) = CONST 
    0x55c: v55c(0x1) = CONST 
    0x55f: v55f = ADD v52b, v55c(0x1)
    0x560: v560 = SLOAD v55f
    0x561: v561 = AND v560, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x563: v563(0x20) = CONST 
    0x566: v566 = ADD v543, v563(0x20)
    0x569: MSTORE v566, v561
    0x56a: v56a = ADD v52b, v559(0x2)
    0x56b: v56b = SLOAD v56a
    0x56c: v56c = AND v56b, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x56e: v56e = ADD v543, v556(0x40)
    0x571: MSTORE v56e, v56c
    0x572: v572(0x40) = CONST 
    0x574: v574 = MLOAD v572(0x40)
    0x577: MSTORE v574, v551
    0x578: v578 = MLOAD v566
    0x579: v579 = AND v578, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x57a: v57a(0x20) = CONST 
    0x57d: v57d = ADD v574, v57a(0x20)
    0x57e: MSTORE v57d, v579
    0x57f: v57f = MLOAD v56e
    0x580: v580 = AND v57f, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x581: v581(0x40) = CONST 
    0x584: v584 = ADD v574, v581(0x40)
    0x585: MSTORE v584, v580
    0x586: RETURN v574, v525(0x60)

    Begin block 0x2ab9
    prev=[0x4bb], succ=[]
    =================================
    0x2aba: v2aba(0x0) = CONST 
    0x2abd: REVERT v2aba(0x0), v2aba(0x0)

    Begin block 0x2a95
    prev=[0x4b5], succ=[]
    =================================
    0x2a96: v2a96(0x0) = CONST 
    0x2a99: REVERT v2a96(0x0), v2a96(0x0)

}

function 0xc1af6e03() public {
    Begin block 0x587
    prev=[], succ=[0x58d, 0x2add]
    =================================
    0x588: v588 = CALLVALUE 
    0x589: v589(0x2add) = CONST 
    0x58c: JUMPI v589(0x2add), v588

    Begin block 0x58d
    prev=[0x587], succ=[0x5b7, 0x2b01]
    =================================
    0x58d: v58d(0x40) = CONST 
    0x58f: v58f(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x5b0: v5b0 = CALLDATASIZE 
    0x5b1: v5b1 = ADD v5b0, v58f(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x5b2: v5b2 = SLT v5b1, v58d(0x40)
    0x5b3: v5b3(0x2b01) = CONST 
    0x5b6: JUMPI v5b3(0x2b01), v5b2

    Begin block 0x5b7
    prev=[0x58d], succ=[0x5c0]
    =================================
    0x5b7: v5b7(0x20) = CONST 
    0x5b9: v5b9(0x5c0) = CONST 
    0x5bc: v5bc(0xf0d) = CONST 
    0x5bf: v5bf_0 = CALLPRIVATE v5bc(0xf0d), v5b9(0x5c0)

    Begin block 0x5c0
    prev=[0x5b7], succ=[0x5dd]
    =================================
    0x5c1: v5c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d6: v5d6(0x5dd) = CONST 
    0x5d9: v5d9(0xf30) = CONST 
    0x5dc: v5dc_0 = CALLPRIVATE v5d9(0xf30), v5d6(0x5dd)

    Begin block 0x5dd
    prev=[0x5c0], succ=[]
    =================================
    0x5df: v5df = AND v5bf_0, v5c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e0: v5e0(0x0) = CONST 
    0x5e2: MSTORE v5e0(0x0), v5df
    0x5e3: v5e3(0x2) = CONST 
    0x5e6: MSTORE v5b7(0x20), v5e3(0x2)
    0x5e7: v5e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5fc: v5fc(0x40) = CONST 
    0x5fe: v5fe(0x0) = CONST 
    0x600: v600 = SHA3 v5fe(0x0), v5fc(0x40)
    0x601: v601 = SLOAD v600
    0x602: v602 = AND v601, v5e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x603: v603(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x618: v618(0x40) = CONST 
    0x61a: v61a = MLOAD v618(0x40)
    0x61c: v61c = AND v5dc_0, v603(0xffffffffffffffffffffffffffffffffffffffff)
    0x61d: v61d = EQ v61c, v602
    0x61f: MSTORE v61a, v61d
    0x620: RETURN v61a, v5b7(0x20)

    Begin block 0x2b01
    prev=[0x58d], succ=[]
    =================================
    0x2b02: v2b02(0x0) = CONST 
    0x2b05: REVERT v2b02(0x0), v2b02(0x0)

    Begin block 0x2add
    prev=[0x587], succ=[]
    =================================
    0x2ade: v2ade(0x0) = CONST 
    0x2ae1: REVERT v2ade(0x0), v2ade(0x0)

}

function getPool(address)() public {
    Begin block 0x621
    prev=[], succ=[0x627, 0x2b25]
    =================================
    0x622: v622 = CALLVALUE 
    0x623: v623(0x2b25) = CONST 
    0x626: JUMPI v623(0x2b25), v622

    Begin block 0x627
    prev=[0x621], succ=[0x651, 0x2b49]
    =================================
    0x627: v627(0x20) = CONST 
    0x629: v629(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x64a: v64a = CALLDATASIZE 
    0x64b: v64b = ADD v64a, v629(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x64c: v64c = SLT v64b, v627(0x20)
    0x64d: v64d(0x2b49) = CONST 
    0x650: JUMPI v64d(0x2b49), v64c

    Begin block 0x651
    prev=[0x627], succ=[0x66d]
    =================================
    0x651: v651(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x666: v666(0x66d) = CONST 
    0x669: v669(0xf0d) = CONST 
    0x66c: v66c_0 = CALLPRIVATE v669(0xf0d), v666(0x66d)

    Begin block 0x66d
    prev=[0x651], succ=[]
    =================================
    0x66e: v66e = AND v66c_0, v651(0xffffffffffffffffffffffffffffffffffffffff)
    0x66f: v66f(0x0) = CONST 
    0x671: MSTORE v66f(0x0), v66e
    0x672: v672(0x2) = CONST 
    0x674: v674(0x20) = CONST 
    0x676: MSTORE v674(0x20), v672(0x2)
    0x677: v677(0x20) = CONST 
    0x679: v679(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68e: v68e(0x2) = CONST 
    0x690: v690(0x40) = CONST 
    0x692: v692(0x0) = CONST 
    0x694: v694 = SHA3 v692(0x0), v690(0x40)
    0x695: v695 = ADD v694, v68e(0x2)
    0x696: v696 = SLOAD v695
    0x697: v697 = AND v696, v679(0xffffffffffffffffffffffffffffffffffffffff)
    0x698: v698(0x40) = CONST 
    0x69a: v69a = MLOAD v698(0x40)
    0x69d: MSTORE v69a, v697
    0x69e: RETURN v69a, v677(0x20)

    Begin block 0x2b49
    prev=[0x627], succ=[]
    =================================
    0x2b4a: v2b4a(0x0) = CONST 
    0x2b4d: REVERT v2b4a(0x0), v2b4a(0x0)

    Begin block 0x2b25
    prev=[0x621], succ=[]
    =================================
    0x2b26: v2b26(0x0) = CONST 
    0x2b29: REVERT v2b26(0x0), v2b26(0x0)

}

function owner()() public {
    Begin block 0x69f
    prev=[], succ=[0x6a5, 0x2b6d]
    =================================
    0x6a0: v6a0 = CALLVALUE 
    0x6a1: v6a1(0x2b6d) = CONST 
    0x6a4: JUMPI v6a1(0x2b6d), v6a0

    Begin block 0x6a5
    prev=[0x69f], succ=[0x6cf, 0x2b91]
    =================================
    0x6a5: v6a5(0x0) = CONST 
    0x6a7: v6a7(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x6c8: v6c8 = CALLDATASIZE 
    0x6c9: v6c9 = ADD v6c8, v6a7(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x6ca: v6ca = SLT v6c9, v6a5(0x0)
    0x6cb: v6cb(0x2b91) = CONST 
    0x6ce: JUMPI v6cb(0x2b91), v6ca

    Begin block 0x6cf
    prev=[0x6a5], succ=[]
    =================================
    0x6cf: v6cf(0x20) = CONST 
    0x6d1: v6d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e6: v6e6(0x1) = CONST 
    0x6e8: v6e8 = SLOAD v6e6(0x1)
    0x6e9: v6e9 = AND v6e8, v6d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ea: v6ea(0x40) = CONST 
    0x6ec: v6ec = MLOAD v6ea(0x40)
    0x6ef: MSTORE v6ec, v6e9
    0x6f0: RETURN v6ec, v6cf(0x20)

    Begin block 0x2b91
    prev=[0x6a5], succ=[]
    =================================
    0x2b92: v2b92(0x0) = CONST 
    0x2b95: REVERT v2b92(0x0), v2b92(0x0)

    Begin block 0x2b6d
    prev=[0x69f], succ=[]
    =================================
    0x2b6e: v2b6e(0x0) = CONST 
    0x2b71: REVERT v2b6e(0x0), v2b6e(0x0)

}

function 0x7d3f2552() public {
    Begin block 0x6f1
    prev=[], succ=[0x6f7, 0x2bb5]
    =================================
    0x6f2: v6f2 = CALLVALUE 
    0x6f3: v6f3(0x2bb5) = CONST 
    0x6f6: JUMPI v6f3(0x2bb5), v6f2

    Begin block 0x6f7
    prev=[0x6f1], succ=[0x721, 0x2bd9]
    =================================
    0x6f7: v6f7(0x20) = CONST 
    0x6f9: v6f9(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x71a: v71a = CALLDATASIZE 
    0x71b: v71b = ADD v71a, v6f9(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x71c: v71c = SLT v71b, v6f7(0x20)
    0x71d: v71d(0x2bd9) = CONST 
    0x720: JUMPI v71d(0x2bd9), v71c

    Begin block 0x721
    prev=[0x6f7], succ=[0x742]
    =================================
    0x721: v721(0x20) = CONST 
    0x723: v723(0x756) = CONST 
    0x726: v726(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x73b: v73b(0x742) = CONST 
    0x73e: v73e(0xf0d) = CONST 
    0x741: v741_0 = CALLPRIVATE v73e(0xf0d), v73b(0x742)

    Begin block 0x742
    prev=[0x721], succ=[0x756]
    =================================
    0x743: v743 = AND v741_0, v726(0xffffffffffffffffffffffffffffffffffffffff)
    0x744: v744(0x0) = CONST 
    0x746: MSTORE v744(0x0), v743
    0x747: v747(0x6) = CONST 
    0x749: v749(0x20) = CONST 
    0x74b: MSTORE v749(0x20), v747(0x6)
    0x74c: v74c(0x40) = CONST 
    0x74e: v74e(0x0) = CONST 
    0x750: v750 = SHA3 v74e(0x0), v74c(0x40)
    0x751: v751 = SLOAD v750
    0x752: v752 = ISZERO v751
    0x753: v753 = ISZERO v752
    0x755: JUMP v723(0x756)

    Begin block 0x756
    prev=[0x742], succ=[]
    =================================
    0x757: v757(0x40) = CONST 
    0x759: v759 = MLOAD v757(0x40)
    0x75b: v75b = ISZERO v753
    0x75c: v75c = ISZERO v75b
    0x75e: MSTORE v759, v75c
    0x75f: RETURN v759, v721(0x20)

    Begin block 0x2bd9
    prev=[0x6f7], succ=[]
    =================================
    0x2bda: v2bda(0x0) = CONST 
    0x2bdd: REVERT v2bda(0x0), v2bda(0x0)

    Begin block 0x2bb5
    prev=[0x6f1], succ=[]
    =================================
    0x2bb6: v2bb6(0x0) = CONST 
    0x2bb9: REVERT v2bb6(0x0), v2bb6(0x0)

}

function acceptOwnership()() public {
    Begin block 0x760
    prev=[], succ=[0x766, 0x2bfd]
    =================================
    0x761: v761 = CALLVALUE 
    0x762: v762(0x2bfd) = CONST 
    0x765: JUMPI v762(0x2bfd), v761

    Begin block 0x766
    prev=[0x760], succ=[0x790, 0x2c21]
    =================================
    0x766: v766(0x0) = CONST 
    0x768: v768(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x789: v789 = CALLDATASIZE 
    0x78a: v78a = ADD v789, v768(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x78b: v78b = SLT v78a, v766(0x0)
    0x78c: v78c(0x2c21) = CONST 
    0x78f: JUMPI v78c(0x2c21), v78b

    Begin block 0x790
    prev=[0x766], succ=[0x7b0, 0x81f]
    =================================
    0x790: v790(0x0) = CONST 
    0x792: v792 = SLOAD v790(0x0)
    0x793: v793(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a9: v7a9 = AND v792, v793(0xffffffffffffffffffffffffffffffffffffffff)
    0x7aa: v7aa = CALLER 
    0x7ab: v7ab = SUB v7aa, v7a9
    0x7ac: v7ac(0x81f) = CONST 
    0x7af: JUMPI v7ac(0x81f), v7ab

    Begin block 0x7b0
    prev=[0x790], succ=[]
    =================================
    0x7b0: v7b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x7d1: v7d1(0x1) = CONST 
    0x7d3: v7d3 = SLOAD v7d1(0x1)
    0x7d5: v7d5 = CALLER 
    0x7d8: v7d8 = AND v7d3, v7b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x7d9: v7d9 = OR v7d8, v7d5
    0x7da: v7da(0x1) = CONST 
    0x7dc: SSTORE v7da(0x1), v7d9
    0x7dd: v7dd = AND v792, v7b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x7de: v7de(0x0) = CONST 
    0x7e0: SSTORE v7de(0x0), v7dd
    0x7e1: v7e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f6: v7f6 = CALLER 
    0x7f8: v7f8 = AND v7d3, v7e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f9: v7f9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x81a: v81a(0x0) = CONST 
    0x81d: LOG3 v81a(0x0), v81a(0x0), v7f9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v7f8, v7f6
    0x81e: STOP 

    Begin block 0x81f
    prev=[0x790], succ=[]
    =================================
    0x820: v820(0x2b543c600000000000000000000000000000000000000000000000000000000) = CONST 
    0x841: v841(0x0) = CONST 
    0x843: MSTORE v841(0x0), v820(0x2b543c600000000000000000000000000000000000000000000000000000000)
    0x844: v844(0x4) = CONST 
    0x846: v846(0x0) = CONST 
    0x848: REVERT v846(0x0), v844(0x4)

    Begin block 0x2c21
    prev=[0x766], succ=[]
    =================================
    0x2c22: v2c22(0x0) = CONST 
    0x2c25: REVERT v2c22(0x0), v2c22(0x0)

    Begin block 0x2bfd
    prev=[0x760], succ=[]
    =================================
    0x2bfe: v2bfe(0x0) = CONST 
    0x2c01: REVERT v2bfe(0x0), v2bfe(0x0)

}

function 0x72d64a81() public {
    Begin block 0x849
    prev=[], succ=[0x84f, 0x2c45]
    =================================
    0x84a: v84a = CALLVALUE 
    0x84b: v84b(0x2c45) = CONST 
    0x84e: JUMPI v84b(0x2c45), v84a

    Begin block 0x84f
    prev=[0x849], succ=[0x879, 0x2c69]
    =================================
    0x84f: v84f(0x40) = CONST 
    0x851: v851(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x872: v872 = CALLDATASIZE 
    0x873: v873 = ADD v872, v851(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x874: v874 = SLT v873, v84f(0x40)
    0x875: v875(0x2c69) = CONST 
    0x878: JUMPI v875(0x2c69), v874

    Begin block 0x879
    prev=[0x84f], succ=[0x88d, 0x2c8d]
    =================================
    0x879: v879(0x4) = CONST 
    0x87b: v87b = CALLDATALOAD v879(0x4)
    0x87c: v87c(0xffffffffffffffff) = CONST 
    0x886: v886 = AND v87b, v87c(0xffffffffffffffff)
    0x888: v888 = SUB v87b, v886
    0x889: v889(0x2c8d) = CONST 
    0x88c: JUMPI v889(0x2c8d), v888

    Begin block 0x88d
    prev=[0x879], succ=[0x8a2, 0x2cb1]
    =================================
    0x88d: v88d(0x24) = CONST 
    0x88f: v88f = CALLDATALOAD v88d(0x24)
    0x891: v891(0xffffffffffffffff) = CONST 
    0x89b: v89b = AND v88f, v891(0xffffffffffffffff)
    0x89d: v89d = SUB v88f, v89b
    0x89e: v89e(0x2cb1) = CONST 
    0x8a1: JUMPI v89e(0x2cb1), v89d

    Begin block 0x8a2
    prev=[0x88d], succ=[0x8ae]
    =================================
    0x8a2: v8a2(0x10a90) = CONST 
    0x8a6: v8a6(0x8ae) = CONST 
    0x8aa: v8aa(0x10e6) = CONST 
    0x8ad: v8ad_0 = CALLPRIVATE v8aa(0x10e6), v87b, v88f, v8a6(0x8ae)

    Begin block 0x8ae
    prev=[0x8a2], succ=[0x10a90]
    =================================
    0x8af: v8af(0x40) = CONST 
    0x8b1: v8b1 = MLOAD v8af(0x40)
    0x8b6: v8b6(0xfb0) = CONST 
    0x8b9: v8b9_0 = CALLPRIVATE v8b6(0xfb0), v8b1, v8ad_0, v8a2(0x10a90)

    Begin block 0x10a90
    prev=[0x8ae], succ=[]
    =================================
    0x10a91: v10a91 = SUB v8b9_0, v8b1
    0x10a93: RETURN v8b1, v10a91

    Begin block 0x2cb1
    prev=[0x88d], succ=[]
    =================================
    0x2cb2: v2cb2(0x0) = CONST 
    0x2cb5: REVERT v2cb2(0x0), v2cb2(0x0)

    Begin block 0x2c8d
    prev=[0x879], succ=[]
    =================================
    0x2c8e: v2c8e(0x0) = CONST 
    0x2c91: REVERT v2c8e(0x0), v2c8e(0x0)

    Begin block 0x2c69
    prev=[0x84f], succ=[]
    =================================
    0x2c6a: v2c6a(0x0) = CONST 
    0x2c6d: REVERT v2c6a(0x0), v2c6a(0x0)

    Begin block 0x2c45
    prev=[0x849], succ=[]
    =================================
    0x2c46: v2c46(0x0) = CONST 
    0x2c49: REVERT v2c46(0x0), v2c46(0x0)

}

function getPools(address[])() public {
    Begin block 0x8be
    prev=[], succ=[0x8c4, 0x2cd5]
    =================================
    0x8bf: v8bf = CALLVALUE 
    0x8c0: v8c0(0x2cd5) = CONST 
    0x8c3: JUMPI v8c0(0x2cd5), v8bf

    Begin block 0x8c4
    prev=[0x8be], succ=[0x8ee, 0x2cf9]
    =================================
    0x8c4: v8c4(0x20) = CONST 
    0x8c6: v8c6(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x8e7: v8e7 = CALLDATASIZE 
    0x8e8: v8e8 = ADD v8e7, v8c6(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x8e9: v8e9 = SLT v8e8, v8c4(0x20)
    0x8ea: v8ea(0x2cf9) = CONST 
    0x8ed: JUMPI v8ea(0x2cf9), v8e9

    Begin block 0x8ee
    prev=[0x8c4], succ=[0x900, 0x2d1d]
    =================================
    0x8ee: v8ee(0x4) = CONST 
    0x8f0: v8f0 = CALLDATALOAD v8ee(0x4)
    0x8f1: v8f1(0xffffffffffffffff) = CONST 
    0x8fb: v8fb = GT v8f0, v8f1(0xffffffffffffffff)
    0x8fc: v8fc(0x2d1d) = CONST 
    0x8ff: JUMPI v8fc(0x2d1d), v8fb

    Begin block 0x900
    prev=[0x8ee], succ=[0x90b, 0x2d41]
    =================================
    0x900: v900 = CALLDATASIZE 
    0x901: v901(0x23) = CONST 
    0x904: v904 = ADD v8f0, v901(0x23)
    0x905: v905 = SLT v904, v900
    0x906: v906 = ISZERO v905
    0x907: v907(0x2d41) = CONST 
    0x90a: JUMPI v907(0x2d41), v906

    Begin block 0x90b
    prev=[0x900], succ=[0x91f, 0x2d65]
    =================================
    0x90c: v90c(0x4) = CONST 
    0x90e: v90e = ADD v90c(0x4), v8f0
    0x90f: v90f = CALLDATALOAD v90e
    0x910: v910(0xffffffffffffffff) = CONST 
    0x91a: v91a = GT v90f, v910(0xffffffffffffffff)
    0x91b: v91b(0x2d65) = CONST 
    0x91e: JUMPI v91b(0x2d65), v91a

    Begin block 0x91f
    prev=[0x90b], succ=[0x92e, 0x2d89]
    =================================
    0x91f: v91f = CALLDATASIZE 
    0x920: v920(0x24) = CONST 
    0x923: v923(0x5) = CONST 
    0x925: v925 = SHL v923(0x5), v90f
    0x927: v927 = ADD v8f0, v925
    0x928: v928 = ADD v927, v920(0x24)
    0x929: v929 = GT v928, v91f
    0x92a: v92a(0x2d89) = CONST 
    0x92d: JUMPI v92a(0x2d89), v929

    Begin block 0x92e
    prev=[0x91f], succ=[0x936]
    =================================
    0x92e: v92e(0x936) = CONST 
    0x932: v932(0x1018) = CONST 
    0x935: v935_0 = CALLPRIVATE v932(0x1018), v90f, v92e(0x936)

    Begin block 0x936
    prev=[0x92e], succ=[0x939]
    =================================
    0x937: v937(0x0) = CONST 
    0x6718: v6718(0x939) = CONST 
    0x6738: JUMP v6718(0x939)

    Begin block 0x939
    prev=[0x936, 0x99d], succ=[0x942, 0x9a8]
    =================================
    0x939_0x0: v939_0 = PHI v937(0x0), v99f
    0x93c: v93c = LT v939_0, v90f
    0x93d: v93d = ISZERO v93c
    0x93e: v93e(0x9a8) = CONST 
    0x941: JUMPI v93e(0x9a8), v93d

    Begin block 0x942
    prev=[0x939], succ=[0x96c, 0x2dad]
    =================================
    0x942: v942(0x0) = CONST 
    0x942_0x0: v942_0 = PHI v937(0x0), v99f
    0x944: v944(0x24) = CONST 
    0x947: v947(0x5) = CONST 
    0x949: v949 = SHL v947(0x5), v942_0
    0x94b: v94b = ADD v8f0, v949
    0x94c: v94c = ADD v94b, v944(0x24)
    0x94d: v94d = CALLDATALOAD v94c
    0x94e: v94e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x964: v964 = AND v94d, v94e(0xffffffffffffffffffffffffffffffffffffffff)
    0x967: v967 = SUB v94d, v964
    0x968: v968(0x2dad) = CONST 
    0x96b: JUMPI v968(0x2dad), v967

    Begin block 0x96c
    prev=[0x942], succ=[0x99d]
    =================================
    0x96c: v96c(0x2) = CONST 
    0x96c_0x2: v96c_2 = PHI v937(0x0), v99f
    0x96e: v96e(0x40) = CONST 
    0x971: v971(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x987: v987(0x1) = CONST 
    0x98b: MSTORE v942(0x0), v964
    0x98d: v98d(0x20) = CONST 
    0x98f: MSTORE v98d(0x20), v96c(0x2)
    0x990: v990 = SHA3 v942(0x0), v96e(0x40)
    0x991: v991 = ADD v990, v96c(0x2)
    0x992: v992 = SLOAD v991
    0x993: v993 = AND v992, v971(0xffffffffffffffffffffffffffffffffffffffff)
    0x994: v994(0x99d) = CONST 
    0x999: v999(0x1067) = CONST 
    0x99c: v99c_0 = CALLPRIVATE v999(0x1067), v935_0, v96c_2, v994(0x99d)

    Begin block 0x99d
    prev=[0x96c], succ=[0x939]
    =================================
    0x99d_0x2: v99d_2 = PHI v937(0x0), v99f
    0x99e: MSTORE v99c_0, v993
    0x99f: v99f = ADD v99d_2, v987(0x1)
    0x9a0: v9a0(0x939) = CONST 
    0x9a3: JUMP v9a0(0x939)

    Begin block 0x2dad
    prev=[0x942], succ=[]
    =================================
    0x2db0: REVERT v942(0x0), v942(0x0)

    Begin block 0x9a8
    prev=[0x939], succ=[0x10ab3]
    =================================
    0x9a9: v9a9(0x40) = CONST 
    0x9ab: v9ab = MLOAD v9a9(0x40)
    0x9ad: v9ad(0x10ab3) = CONST 
    0x9b2: v9b2(0xfb0) = CONST 
    0x9b5: v9b5_0 = CALLPRIVATE v9b2(0xfb0), v9ab, v935_0, v9ad(0x10ab3)

    Begin block 0x10ab3
    prev=[0x9a8], succ=[]
    =================================
    0x10ab4: v10ab4 = SUB v9b5_0, v9ab
    0x10ab6: RETURN v9ab, v10ab4

    Begin block 0x2d89
    prev=[0x91f], succ=[]
    =================================
    0x2d8a: v2d8a(0x0) = CONST 
    0x2d8d: REVERT v2d8a(0x0), v2d8a(0x0)

    Begin block 0x2d65
    prev=[0x90b], succ=[]
    =================================
    0x2d66: v2d66(0x0) = CONST 
    0x2d69: REVERT v2d66(0x0), v2d66(0x0)

    Begin block 0x2d41
    prev=[0x900], succ=[]
    =================================
    0x2d42: v2d42(0x0) = CONST 
    0x2d45: REVERT v2d42(0x0), v2d42(0x0)

    Begin block 0x2d1d
    prev=[0x8ee], succ=[]
    =================================
    0x2d1e: v2d1e(0x0) = CONST 
    0x2d21: REVERT v2d1e(0x0), v2d1e(0x0)

    Begin block 0x2cf9
    prev=[0x8c4], succ=[]
    =================================
    0x2cfa: v2cfa(0x0) = CONST 
    0x2cfd: REVERT v2cfa(0x0), v2cfa(0x0)

    Begin block 0x2cd5
    prev=[0x8be], succ=[]
    =================================
    0x2cd6: v2cd6(0x0) = CONST 
    0x2cd9: REVERT v2cd6(0x0), v2cd6(0x0)

}

function setPool(address,address)() public {
    Begin block 0x9b6
    prev=[], succ=[0x9bc, 0x2dd0]
    =================================
    0x9b7: v9b7 = CALLVALUE 
    0x9b8: v9b8(0x2dd0) = CONST 
    0x9bb: JUMPI v9b8(0x2dd0), v9b7

    Begin block 0x9bc
    prev=[0x9b6], succ=[0x9e6, 0x2df4]
    =================================
    0x9bc: v9bc(0x40) = CONST 
    0x9be: v9be(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0x9df: v9df = CALLDATASIZE 
    0x9e0: v9e0 = ADD v9df, v9be(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0x9e1: v9e1 = SLT v9e0, v9bc(0x40)
    0x9e2: v9e2(0x2df4) = CONST 
    0x9e5: JUMPI v9e2(0x2df4), v9e1

    Begin block 0x9e6
    prev=[0x9bc], succ=[0x9ed]
    =================================
    0x9e6: v9e6(0x9ed) = CONST 
    0x9e9: v9e9(0xf0d) = CONST 
    0x9ec: v9ec_0 = CALLPRIVATE v9e9(0xf0d), v9e6(0x9ed)

    Begin block 0x9ed
    prev=[0x9e6], succ=[0xa0a]
    =================================
    0x9ee: v9ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa03: va03(0xa0a) = CONST 
    0xa06: va06(0xf30) = CONST 
    0xa09: va09_0 = CALLPRIVATE va06(0xf30), va03(0xa0a)

    Begin block 0xa0a
    prev=[0x9ed], succ=[0xa39, 0x2e18]
    =================================
    0xa0c: va0c = AND v9ec_0, v9ee(0xffffffffffffffffffffffffffffffffffffffff)
    0xa0f: va0f(0x0) = CONST 
    0xa11: MSTORE va0f(0x0), va0c
    0xa12: va12(0x2) = CONST 
    0xa14: va14(0x20) = CONST 
    0xa16: MSTORE va14(0x20), va12(0x2)
    0xa17: va17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2c: va2c(0x40) = CONST 
    0xa2e: va2e(0x0) = CONST 
    0xa30: va30 = SHA3 va2e(0x0), va2c(0x40)
    0xa31: va31 = SLOAD va30
    0xa32: va32 = AND va31, va17(0xffffffffffffffffffffffffffffffffffffffff)
    0xa33: va33 = CALLER 
    0xa34: va34 = SUB va33, va32
    0xa35: va35(0x2e18) = CONST 
    0xa38: JUMPI va35(0x2e18), va34

    Begin block 0xa39
    prev=[0xa0a], succ=[0xa58, 0xb0c]
    =================================
    0xa39: va39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4e: va4e = AND va39(0xffffffffffffffffffffffffffffffffffffffff), va09_0
    0xa51: va51 = ISZERO va4e
    0xa52: va52 = ISZERO va51
    0xa54: va54(0xb0c) = CONST 
    0xa57: JUMPI va54(0xb0c), va52

    Begin block 0xa58
    prev=[0xa39, 0xb51], succ=[0xa5d, 0xadf]
    =================================
    0xa58_0x0: va58_0 = PHI va52, vb53
    0xa59: va59(0xadf) = CONST 
    0xa5c: JUMPI va59(0xadf), va58_0

    Begin block 0xa5d
    prev=[0xa58], succ=[0xab7, 0xab8]
    =================================
    0xa5e: va5e(0x0) = CONST 
    0xa60: MSTORE va5e(0x0), va0c
    0xa61: va61(0x2) = CONST 
    0xa63: va63(0x20) = CONST 
    0xa65: MSTORE va63(0x20), va61(0x2)
    0xa66: va66(0x2) = CONST 
    0xa68: va68(0x40) = CONST 
    0xa6a: va6a(0x0) = CONST 
    0xa6c: va6c = SHA3 va6a(0x0), va68(0x40)
    0xa6d: va6d = ADD va6c, va66(0x2)
    0xa6f: va6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa85: va85 = SLOAD va6d
    0xa86: va86 = AND va85, va6f(0xffffffffffffffffffffffffffffffffffffffff)
    0xa89: va89(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0xaab: vaab = SLOAD va6d
    0xaac: vaac = AND vaab, va89(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xaad: vaad = OR vaac, va4e
    0xaaf: SSTORE va6d, vaad
    0xab2: vab2 = SUB va86, va4e
    0xab3: vab3(0xab8) = CONST 
    0xab6: JUMPI vab3(0xab8), vab2

    Begin block 0xab7
    prev=[0xa5d], succ=[]
    =================================
    0xab7: STOP 

    Begin block 0xab8
    prev=[0xa5d], succ=[]
    =================================
    0xab9: vab9(0x754449ec3aff3bd528bfce43ae9319c4a381b67fcd1d20097b3b24dacaecc35d) = CONST 
    0xada: vada(0x0) = CONST 
    0xadd: LOG4 vada(0x0), vada(0x0), vab9(0x754449ec3aff3bd528bfce43ae9319c4a381b67fcd1d20097b3b24dacaecc35d), va0c, va86, va4e
    0xade: STOP 

    Begin block 0xadf
    prev=[0xa58], succ=[]
    =================================
    0xae0: vae0(0x962b60e600000000000000000000000000000000000000000000000000000000) = CONST 
    0xb01: vb01(0x0) = CONST 
    0xb03: MSTORE vb01(0x0), vae0(0x962b60e600000000000000000000000000000000000000000000000000000000)
    0xb04: vb04(0x4) = CONST 
    0xb06: MSTORE vb04(0x4), va0c
    0xb07: vb07(0x24) = CONST 
    0xb09: vb09(0x0) = CONST 
    0xb0b: REVERT vb09(0x0), vb07(0x24)

    Begin block 0xb0c
    prev=[0xa39], succ=[0xb4a, 0xb96]
    =================================
    0xb0e: vb0e(0x40) = CONST 
    0xb10: vb10 = MLOAD vb0e(0x40)
    0xb11: vb11(0x240028e800000000000000000000000000000000000000000000000000000000) = CONST 
    0xb33: MSTORE vb10, vb11(0x240028e800000000000000000000000000000000000000000000000000000000)
    0xb35: vb35(0x4) = CONST 
    0xb38: vb38 = ADD vb10, vb35(0x4)
    0xb39: MSTORE vb38, va0c
    0xb3a: vb3a(0x20) = CONST 
    0xb3d: vb3d(0x24) = CONST 
    0xb41: vb41 = GAS 
    0xb42: vb42 = STATICCALL vb41, va4e, vb10, vb3d(0x24), vb10, vb3a(0x20)
    0xb45: vb45 = ISZERO vb42
    0xb46: vb46(0xb96) = CONST 
    0xb49: JUMPI vb46(0xb96), vb45

    Begin block 0xb4a
    prev=[0xb0c], succ=[0xb51, 0xb58]
    =================================
    0xb4a: vb4a(0x0) = CONST 
    0xb4d: vb4d(0xb58) = CONST 
    0xb50: JUMPI vb4d(0xb58), vb42

    Begin block 0xb51
    prev=[0xb4a, 0xb85], succ=[0xa58]
    =================================
    0xb51_0x1: vb51_1 = PHI vb4a(0x0), vb7a
    0xb53: vb53 = ISZERO vb51_1
    0xb54: vb54(0xa58) = CONST 
    0xb57: JUMP vb54(0xa58)

    Begin block 0xb58
    prev=[0xb4a], succ=[0xb64, 0xb8e]
    =================================
    0xb59: vb59(0x20) = CONST 
    0xb5c: vb5c = RETURNDATASIZE 
    0xb5d: vb5d(0x20) = CONST 
    0xb5f: vb5f = GT vb5d(0x20), vb5c
    0xb60: vb60(0xb8e) = CONST 
    0xb63: JUMPI vb60(0xb8e), vb5f

    Begin block 0xb64
    prev=[0xb58, 0xb8e], succ=[0xb71]
    =================================
    0xb64_0x1: vb64_1 = PHI vb59(0x20), vb8f
    0xb66: vb66(0xb71) = CONST 
    0xb69: vb69(0x20) = CONST 
    0xb6d: vb6d(0xf6f) = CONST 
    0xb70: CALLPRIVATE vb6d(0xf6f), vb10, vb64_1, vb66(0xb71)

    Begin block 0xb71
    prev=[0xb64], succ=[0xb7a, 0x2e69]
    =================================
    0xb71_0x0: vb71_0 = PHI vb59(0x20), vb8f
    0xb73: vb73 = ADD vb10, vb71_0
    0xb74: vb74 = SUB vb73, vb10
    0xb75: vb75 = SLT vb74, vb69(0x20)
    0xb76: vb76(0x2e69) = CONST 
    0xb79: JUMPI vb76(0x2e69), vb75

    Begin block 0xb7a
    prev=[0xb71], succ=[0xb85, 0xb8b]
    =================================
    0xb7a: vb7a = MLOAD vb10
    0xb7d: vb7d = ISZERO vb7a
    0xb7e: vb7e = ISZERO vb7d
    0xb80: vb80 = SUB vb7a, vb7e
    0xb81: vb81(0xb8b) = CONST 
    0xb84: JUMPI vb81(0xb8b), vb80

    Begin block 0xb85
    prev=[0xb7a], succ=[0xb51]
    =================================
    0xb87: vb87(0xb51) = CONST 
    0xb8a: JUMP vb87(0xb51)

    Begin block 0xb8b
    prev=[0xb7a], succ=[]
    =================================
    0xb8d: REVERT vb4a(0x0), vb4a(0x0)

    Begin block 0x2e69
    prev=[0xb71], succ=[]
    =================================
    0x2e6c: REVERT vb4a(0x0), vb4a(0x0)

    Begin block 0xb8e
    prev=[0xb58], succ=[0xb64]
    =================================
    0xb8f: vb8f = RETURNDATASIZE 
    0xb92: vb92(0xb64) = CONST 
    0xb95: JUMP vb92(0xb64)

    Begin block 0xb96
    prev=[0xb0c], succ=[]
    =================================
    0xb97: vb97(0x40) = CONST 
    0xb99: vb99 = MLOAD vb97(0x40)
    0xb9a: vb9a = RETURNDATASIZE 
    0xb9b: vb9b(0x0) = CONST 
    0xb9e: RETURNDATACOPY vb99, vb9b(0x0), vb9a
    0xb9f: vb9f = RETURNDATASIZE 
    0xba1: REVERT vb99, vb9f

    Begin block 0x2e18
    prev=[0xa0a], succ=[]
    =================================
    0x2e1a: v2e1a(0xed5d85b500000000000000000000000000000000000000000000000000000000) = CONST 
    0x2e3b: v2e3b(0x0) = CONST 
    0x2e3d: MSTORE v2e3b(0x0), v2e1a(0xed5d85b500000000000000000000000000000000000000000000000000000000)
    0x2e3e: v2e3e = CALLER 
    0x2e3f: v2e3f(0x4) = CONST 
    0x2e41: MSTORE v2e3f(0x4), v2e3e
    0x2e42: v2e42(0x24) = CONST 
    0x2e44: MSTORE v2e42(0x24), va0c
    0x2e45: v2e45(0x44) = CONST 
    0x2e47: v2e47(0x0) = CONST 
    0x2e49: REVERT v2e47(0x0), v2e45(0x44)

    Begin block 0x2df4
    prev=[0x9bc], succ=[]
    =================================
    0x2df5: v2df5(0x0) = CONST 
    0x2df8: REVERT v2df5(0x0), v2df5(0x0)

    Begin block 0x2dd0
    prev=[0x9b6], succ=[]
    =================================
    0x2dd1: v2dd1(0x0) = CONST 
    0x2dd4: REVERT v2dd1(0x0), v2dd1(0x0)

}

function 0x3dc45772() public {
    Begin block 0xba2
    prev=[], succ=[0xba8, 0x2e8c]
    =================================
    0xba3: vba3 = CALLVALUE 
    0xba4: vba4(0x2e8c) = CONST 
    0xba7: JUMPI vba4(0x2e8c), vba3

    Begin block 0xba8
    prev=[0xba2], succ=[0xbd2, 0x2eb0]
    =================================
    0xba8: vba8(0x20) = CONST 
    0xbaa: vbaa(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0xbcb: vbcb = CALLDATASIZE 
    0xbcc: vbcc = ADD vbcb, vbaa(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0xbcd: vbcd = SLT vbcc, vba8(0x20)
    0xbce: vbce(0x2eb0) = CONST 
    0xbd1: JUMPI vbce(0x2eb0), vbcd

    Begin block 0xbd2
    prev=[0xba8], succ=[0xbee]
    =================================
    0xbd2: vbd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe7: vbe7(0xbee) = CONST 
    0xbea: vbea(0xf0d) = CONST 
    0xbed: vbed_0 = CALLPRIVATE vbea(0xf0d), vbe7(0xbee)

    Begin block 0xbee
    prev=[0xbd2], succ=[0xbf6]
    =================================
    0xbef: vbef(0xbf6) = CONST 
    0xbf2: vbf2(0x11e7) = CONST 
    0xbf5: CALLPRIVATE vbf2(0x11e7), vbef(0xbf6)

    Begin block 0xbf6
    prev=[0xbee], succ=[0xc00]
    =================================
    0xbf7: vbf7 = AND vbed_0, vbd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xbf8: vbf8(0xc00) = CONST 
    0xbfc: vbfc(0x13e0) = CONST 
    0xbff: vbff_0 = CALLPRIVATE vbfc(0x13e0), vbf7, vbf8(0xc00)

    Begin block 0xc00
    prev=[0xbf6], succ=[0xc05, 0xc06]
    =================================
    0xc01: vc01(0xc06) = CONST 
    0xc04: JUMPI vc01(0xc06), vbff_0

    Begin block 0xc05
    prev=[0xc00], succ=[]
    =================================
    0xc05: STOP 

    Begin block 0xc06
    prev=[0xc00], succ=[]
    =================================
    0xc07: vc07(0x20) = CONST 
    0xc09: vc09(0x3cabf004338366bfeaeb610ad827cb58d16b588017c509501f2c97c83caae7b2) = CONST 
    0xc2b: vc2b(0x40) = CONST 
    0xc2d: vc2d = MLOAD vc2b(0x40)
    0xc30: MSTORE vc2d, vbf7
    0xc31: LOG1 vc2d, vc07(0x20), vc09(0x3cabf004338366bfeaeb610ad827cb58d16b588017c509501f2c97c83caae7b2)
    0xc32: STOP 

    Begin block 0x2eb0
    prev=[0xba8], succ=[]
    =================================
    0x2eb1: v2eb1(0x0) = CONST 
    0x2eb4: REVERT v2eb1(0x0), v2eb1(0x0)

    Begin block 0x2e8c
    prev=[0xba2], succ=[]
    =================================
    0x2e8d: v2e8d(0x0) = CONST 
    0x2e90: REVERT v2e8d(0x0), v2e8d(0x0)

}

function typeAndVersion()() public {
    Begin block 0xc33
    prev=[], succ=[0xc39, 0x2ed4]
    =================================
    0xc34: vc34 = CALLVALUE 
    0xc35: vc35(0x2ed4) = CONST 
    0xc38: JUMPI vc35(0x2ed4), vc34

    Begin block 0xc39
    prev=[0xc33], succ=[0xc63, 0x2ef8]
    =================================
    0xc39: vc39(0x0) = CONST 
    0xc3b: vc3b(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0xc5c: vc5c = CALLDATASIZE 
    0xc5d: vc5d = ADD vc5c, vc3b(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0xc5e: vc5e = SLT vc5d, vc39(0x0)
    0xc5f: vc5f(0x2ef8) = CONST 
    0xc62: JUMPI vc5f(0x2ef8), vc5e

    Begin block 0xc63
    prev=[0xc39], succ=[0xc7d, 0x2f1c]
    =================================
    0xc63: vc63(0x40) = CONST 
    0xc65: vc65 = MLOAD vc63(0x40)
    0xc66: vc66(0x40) = CONST 
    0xc69: vc69 = ADD vc65, vc66(0x40)
    0xc6c: vc6c = LT vc69, vc65
    0xc6d: vc6d(0xffffffffffffffff) = CONST 
    0xc77: vc77 = GT vc69, vc6d(0xffffffffffffffff)
    0xc78: vc78 = OR vc77, vc6c
    0xc79: vc79(0x2f1c) = CONST 
    0xc7c: JUMPI vc79(0x2f1c), vc78

    Begin block 0xc7d
    prev=[0xc63], succ=[0xcbe]
    =================================
    0xc7d: vc7d(0x40) = CONST 
    0xc7f: MSTORE vc7d(0x40), vc69
    0xc80: vc80(0x18) = CONST 
    0xc83: MSTORE vc65, vc80(0x18)
    0xc84: vc84(0x546f6b656e41646d696e526567697374727920312e352e300000000000000000) = CONST 
    0xca5: vca5(0x20) = CONST 
    0xca8: vca8 = ADD vc65, vca5(0x20)
    0xca9: MSTORE vca8, vc84(0x546f6b656e41646d696e526567697374727920312e352e300000000000000000)
    0xcaa: vcaa(0x40) = CONST 
    0xcac: vcac = MLOAD vcaa(0x40)
    0xcae: vcae(0x20) = CONST 
    0xcb1: MSTORE vcac, vcae(0x20)
    0xcb4: vcb4 = MLOAD vc65
    0xcb7: vcb7(0x20) = CONST 
    0xcba: vcba = ADD vcac, vcb7(0x20)
    0xcbb: MSTORE vcba, vcb4
    0xcbc: vcbc(0x0) = CONST 
    0x7118: v7118(0xcbe) = CONST 
    0x7138: JUMP v7118(0xcbe)

    Begin block 0xcbe
    prev=[0xc7d, 0xcfe], succ=[0xcc6, 0xcfe]
    =================================
    0xcbe_0x0: vcbe_0 = PHI vcbc(0x0), vd11
    0xcc1: vcc1 = LT vcbe_0, vcb4
    0xcc2: vcc2(0xcfe) = CONST 
    0xcc5: JUMPI vcc2(0xcfe), vcc1

    Begin block 0xcc6
    prev=[0xcbe], succ=[]
    =================================
    0xcc8: vcc8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = CONST 
    0xce9: vce9(0x1f) = CONST 
    0xcec: vcec(0x0) = CONST 
    0xcee: vcee(0x40) = CONST 
    0xcf3: vcf3 = ADD vcac, vcb4
    0xcf4: vcf4 = ADD vcf3, vcee(0x40)
    0xcf5: MSTORE vcf4, vcec(0x0)
    0xcf6: vcf6 = ADD vcb4, vce9(0x1f)
    0xcf7: vcf7 = AND vcf6, vcc8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xcf9: vcf9 = ADD vcac, vcf7
    0xcfa: vcfa = SUB vcf9, vcac
    0xcfb: vcfb = ADD vcfa, vcee(0x40)
    0xcfd: RETURN vcac, vcfb

    Begin block 0xcfe
    prev=[0xcbe], succ=[0xcbe]
    =================================
    0xcfe_0x0: vcfe_0 = PHI vcbc(0x0), vd11
    0xcff: vcff(0x20) = CONST 
    0xd03: vd03 = ADD vcfe_0, vc65
    0xd05: vd05 = ADD vcff(0x20), vd03
    0xd06: vd06 = MLOAD vd05
    0xd07: vd07(0x40) = CONST 
    0xd0b: vd0b = ADD vcfe_0, vcac
    0xd0c: vd0c = ADD vd0b, vd07(0x40)
    0xd0d: MSTORE vd0c, vd06
    0xd11: vd11 = ADD vcff(0x20), vcfe_0
    0xd12: vd12(0xcbe) = CONST 
    0xd15: JUMP vd12(0xcbe)

    Begin block 0x2f1c
    prev=[0xc63], succ=[]
    =================================
    0x2f1d: v2f1d(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f3e: v2f3e(0x0) = CONST 
    0x2f40: MSTORE v2f3e(0x0), v2f1d(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x2f41: v2f41(0x41) = CONST 
    0x2f43: v2f43(0x4) = CONST 
    0x2f45: MSTORE v2f43(0x4), v2f41(0x41)
    0x2f46: v2f46(0x24) = CONST 
    0x2f48: v2f48(0x0) = CONST 
    0x2f4a: REVERT v2f48(0x0), v2f46(0x24)

    Begin block 0x2ef8
    prev=[0xc39], succ=[]
    =================================
    0x2ef9: v2ef9(0x0) = CONST 
    0x2efc: REVERT v2ef9(0x0), v2ef9(0x0)

    Begin block 0x2ed4
    prev=[0xc33], succ=[]
    =================================
    0x2ed5: v2ed5(0x0) = CONST 
    0x2ed8: REVERT v2ed5(0x0), v2ed5(0x0)

}

function transferOwnership(address)() public {
    Begin block 0xcc
    prev=[], succ=[0xd2, 0x296c]
    =================================
    0xcd: vcd = CALLVALUE 
    0xce: vce(0x296c) = CONST 
    0xd1: JUMPI vce(0x296c), vcd

    Begin block 0xd2
    prev=[0xcc], succ=[0xfc, 0x2990]
    =================================
    0xd2: vd2(0x20) = CONST 
    0xd4: vd4(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0xf5: vf5 = CALLDATASIZE 
    0xf6: vf6 = ADD vf5, vd4(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0xf7: vf7 = SLT vf6, vd2(0x20)
    0xf8: vf8(0x2990) = CONST 
    0xfb: JUMPI vf8(0x2990), vf7

    Begin block 0xfc
    prev=[0xd2], succ=[0x118]
    =================================
    0xfc: vfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111: v111(0x118) = CONST 
    0x114: v114(0xf0d) = CONST 
    0x117: v117_0 = CALLPRIVATE v114(0xf0d), v111(0x118)

    Begin block 0x118
    prev=[0xfc], succ=[0x120]
    =================================
    0x119: v119(0x120) = CONST 
    0x11c: v11c(0x11e7) = CONST 
    0x11f: CALLPRIVATE v11c(0x11e7), v119(0x120)

    Begin block 0x120
    prev=[0x118], succ=[0x129, 0x192]
    =================================
    0x121: v121 = AND v117_0, vfc(0xffffffffffffffffffffffffffffffffffffffff)
    0x122: v122 = CALLER 
    0x124: v124 = EQ v121, v122
    0x125: v125(0x192) = CONST 
    0x128: JUMPI v125(0x192), v124

    Begin block 0x129
    prev=[0x120], succ=[]
    =================================
    0x12a: v12a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x14b: v14b(0x0) = CONST 
    0x14d: v14d = SLOAD v14b(0x0)
    0x14e: v14e = AND v14d, v12a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x14f: v14f = OR v14e, v121
    0x150: v150(0x0) = CONST 
    0x152: SSTORE v150(0x0), v14f
    0x153: v153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168: v168(0x1) = CONST 
    0x16a: v16a = SLOAD v168(0x1)
    0x16b: v16b = AND v16a, v153(0xffffffffffffffffffffffffffffffffffffffff)
    0x16c: v16c(0xed8889f560326eb138920d842192f0eb3dd22b4f139c87a2c57538e05bae1278) = CONST 
    0x18d: v18d(0x0) = CONST 
    0x190: LOG3 v18d(0x0), v18d(0x0), v16c(0xed8889f560326eb138920d842192f0eb3dd22b4f139c87a2c57538e05bae1278), v16b, v121
    0x191: STOP 

    Begin block 0x192
    prev=[0x120], succ=[]
    =================================
    0x193: v193(0xdad89dca00000000000000000000000000000000000000000000000000000000) = CONST 
    0x1b4: v1b4(0x0) = CONST 
    0x1b6: MSTORE v1b4(0x0), v193(0xdad89dca00000000000000000000000000000000000000000000000000000000)
    0x1b7: v1b7(0x4) = CONST 
    0x1b9: v1b9(0x0) = CONST 
    0x1bb: REVERT v1b9(0x0), v1b7(0x4)

    Begin block 0x2990
    prev=[0xd2], succ=[]
    =================================
    0x2991: v2991(0x0) = CONST 
    0x2994: REVERT v2991(0x0), v2991(0x0)

    Begin block 0x296c
    prev=[0xcc], succ=[]
    =================================
    0x296d: v296d(0x0) = CONST 
    0x2970: REVERT v296d(0x0), v296d(0x0)

}

function 0x156194da() public {
    Begin block 0xd45
    prev=[], succ=[0xd4b, 0x2f6a]
    =================================
    0xd46: vd46 = CALLVALUE 
    0xd47: vd47(0x2f6a) = CONST 
    0xd4a: JUMPI vd47(0x2f6a), vd46

    Begin block 0xd4b
    prev=[0xd45], succ=[0xd75, 0x2f8e]
    =================================
    0xd4b: vd4b(0x20) = CONST 
    0xd4d: vd4d(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0xd6e: vd6e = CALLDATASIZE 
    0xd6f: vd6f = ADD vd6e, vd4d(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0xd70: vd70 = SLT vd6f, vd4b(0x20)
    0xd71: vd71(0x2f8e) = CONST 
    0xd74: JUMPI vd71(0x2f8e), vd70

    Begin block 0xd75
    prev=[0xd4b], succ=[0xd91]
    =================================
    0xd75: vd75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8a: vd8a(0xd91) = CONST 
    0xd8d: vd8d(0xf0d) = CONST 
    0xd90: vd90_0 = CALLPRIVATE vd8d(0xf0d), vd8a(0xd91)

    Begin block 0xd91
    prev=[0xd75], succ=[0xdc4, 0xe50]
    =================================
    0xd92: vd92 = AND vd90_0, vd75(0xffffffffffffffffffffffffffffffffffffffff)
    0xd94: vd94(0x0) = CONST 
    0xd96: MSTORE vd94(0x0), vd92
    0xd97: vd97(0x2) = CONST 
    0xd99: vd99(0x20) = CONST 
    0xd9b: MSTORE vd99(0x20), vd97(0x2)
    0xd9c: vd9c(0x40) = CONST 
    0xd9e: vd9e(0x0) = CONST 
    0xda0: vda0 = SHA3 vd9e(0x0), vd9c(0x40)
    0xda1: vda1(0x1) = CONST 
    0xda4: vda4 = ADD vda0, vda1(0x1)
    0xda6: vda6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbc: vdbc = SLOAD vda4
    0xdbd: vdbd = AND vdbc, vda6(0xffffffffffffffffffffffffffffffffffffffff)
    0xdbe: vdbe = CALLER 
    0xdbf: vdbf = SUB vdbe, vdbd
    0xdc0: vdc0(0xe50) = CONST 
    0xdc3: JUMPI vdc0(0xe50), vdbf

    Begin block 0xdc4
    prev=[0xd91], succ=[]
    =================================
    0xdc4: vdc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd9: vdd9 = CALLER 
    0xdda: vdda = AND vdd9, vdc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xddb: vddb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0xdfd: vdfd = SLOAD vda0
    0xdfe: vdfe = AND vdfd, vddb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xdff: vdff = OR vdfe, vdda
    0xe01: SSTORE vda0, vdff
    0xe02: ve02(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0xe24: ve24 = SLOAD vda4
    0xe25: ve25 = AND ve24, ve02(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xe27: SSTORE vda4, ve25
    0xe28: ve28 = CALLER 
    0xe2a: ve2a(0x399b55200f7f639a63d76efe3dcfa9156ce367058d6b673041b84a628885f5a7) = CONST 
    0xe4b: ve4b(0x0) = CONST 
    0xe4e: LOG3 ve4b(0x0), ve4b(0x0), ve2a(0x399b55200f7f639a63d76efe3dcfa9156ce367058d6b673041b84a628885f5a7), vd92, ve28
    0xe4f: STOP 

    Begin block 0xe50
    prev=[0xd91], succ=[]
    =================================
    0xe52: ve52(0x3edffe7500000000000000000000000000000000000000000000000000000000) = CONST 
    0xe73: ve73(0x0) = CONST 
    0xe75: MSTORE ve73(0x0), ve52(0x3edffe7500000000000000000000000000000000000000000000000000000000)
    0xe76: ve76 = CALLER 
    0xe77: ve77(0x4) = CONST 
    0xe79: MSTORE ve77(0x4), ve76
    0xe7a: ve7a(0x24) = CONST 
    0xe7c: MSTORE ve7a(0x24), vd92
    0xe7d: ve7d(0x44) = CONST 
    0xe7f: ve7f(0x0) = CONST 
    0xe81: REVERT ve7f(0x0), ve7d(0x44)

    Begin block 0x2f8e
    prev=[0xd4b], succ=[]
    =================================
    0x2f8f: v2f8f(0x0) = CONST 
    0x2f92: REVERT v2f8f(0x0), v2f8f(0x0)

    Begin block 0x2f6a
    prev=[0xd45], succ=[]
    =================================
    0x2f6b: v2f6b(0x0) = CONST 
    0x2f6e: REVERT v2f6b(0x0), v2f6b(0x0)

}

function 0x10cbcf18() public {
    Begin block 0xe82
    prev=[], succ=[0xe88, 0x2fb2]
    =================================
    0xe83: ve83 = CALLVALUE 
    0xe84: ve84(0x2fb2) = CONST 
    0xe87: JUMPI ve84(0x2fb2), ve83

    Begin block 0xe88
    prev=[0xe82], succ=[0xeb2, 0x2fd6]
    =================================
    0xe88: ve88(0x20) = CONST 
    0xe8a: ve8a(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc) = CONST 
    0xeab: veab = CALLDATASIZE 
    0xeac: veac = ADD veab, ve8a(0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffc)
    0xead: vead = SLT veac, ve88(0x20)
    0xeae: veae(0x2fd6) = CONST 
    0xeb1: JUMPI veae(0x2fd6), vead

    Begin block 0xeb2
    prev=[0xe88], succ=[0xece]
    =================================
    0xeb2: veb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec7: vec7(0xece) = CONST 
    0xeca: veca(0xf0d) = CONST 
    0xecd: vecd_0 = CALLPRIVATE veca(0xf0d), vec7(0xece)

    Begin block 0xece
    prev=[0xeb2], succ=[0xed6]
    =================================
    0xecf: vecf(0xed6) = CONST 
    0xed2: ved2(0x11e7) = CONST 
    0xed5: CALLPRIVATE ved2(0x11e7), vecf(0xed6)

    Begin block 0xed6
    prev=[0xece], succ=[0x124a]
    =================================
    0xed7: ved7 = AND vecd_0, veb2(0xffffffffffffffffffffffffffffffffffffffff)
    0xed8: ved8(0xee0) = CONST 
    0xedc: vedc(0x124a) = CONST 
    0xedf: JUMP vedc(0x124a)

    Begin block 0x124a
    prev=[0xed6], succ=[0x1260, 0x13d9]
    =================================
    0x124b: v124b(0x0) = CONST 
    0x124f: MSTORE v124b(0x0), ved7
    0x1250: v1250(0x6) = CONST 
    0x1252: v1252(0x20) = CONST 
    0x1254: MSTORE v1252(0x20), v1250(0x6)
    0x1255: v1255(0x40) = CONST 
    0x1258: v1258 = SHA3 v124b(0x0), v1255(0x40)
    0x1259: v1259 = SLOAD v1258
    0x125b: v125b = ISZERO v1259
    0x125c: v125c(0x13d9) = CONST 
    0x125f: JUMPI v125c(0x13d9), v125b

    Begin block 0x1260
    prev=[0x124a], succ=[0x128a, 0x3264]
    =================================
    0x1260: v1260(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1282: v1282 = ADD v1259, v1260(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1285: v1285 = GT v1282, v1259
    0x1286: v1286(0x3264) = CONST 
    0x1289: JUMPI v1286(0x3264), v1285

    Begin block 0x128a
    prev=[0x1260], succ=[0x12b8, 0x32b2]
    =================================
    0x128a: v128a(0x5) = CONST 
    0x128c: v128c = SLOAD v128a(0x5)
    0x128e: v128e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b0: v12b0 = ADD v128c, v128e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x12b3: v12b3 = GT v12b0, v128c
    0x12b4: v12b4(0x32b2) = CONST 
    0x12b7: JUMPI v12b4(0x32b2), v12b3

    Begin block 0x12b8
    prev=[0x128a], succ=[0x12bf, 0x136a]
    =================================
    0x12ba: v12ba = SUB v1282, v12b0
    0x12bb: v12bb(0x136a) = CONST 
    0x12be: JUMPI v12bb(0x136a), v12ba

    Begin block 0x12bf
    prev=[0x12b8, 0x13c1], succ=[0x12cc, 0x133b]
    =================================
    0x12c3: v12c3(0x5) = CONST 
    0x12c5: v12c5 = SLOAD v12c3(0x5)
    0x12c7: v12c7 = ISZERO v12c5
    0x12c8: v12c8(0x133b) = CONST 
    0x12cb: JUMPI v12c8(0x133b), v12c7

    Begin block 0x12cc
    prev=[0x12bf], succ=[0x12f8]
    =================================
    0x12cc: v12cc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ed: v12ed = ADD v12cc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v12c5
    0x12ee: v12ee(0x12f8) = CONST 
    0x12f2: v12f2(0x5) = CONST 
    0x12f4: v12f4(0x1232) = CONST 
    0x12f7: v12f7_0, v12f7_1 = CALLPRIVATE v12f4(0x1232), v12f2(0x5), v12ed, v12ee(0x12f8)

    Begin block 0x12f8
    prev=[0x12cc], succ=[0xee0]
    =================================
    0x12f9: v12f9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131b: v131b = SLOAD v12f7_1
    0x131d: v131d(0x3) = CONST 
    0x131f: v131f = SHL v131d(0x3), v12f7_0
    0x1320: v1320 = SHL v131f, v12f9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1321: v1321 = NOT v1320
    0x1322: v1322 = AND v1321, v131b
    0x1324: SSTORE v12f7_1, v1322
    0x1325: v1325(0x5) = CONST 
    0x1327: SSTORE v1325(0x5), v12ed
    0x1328: v1328(0x0) = CONST 
    0x132a: MSTORE v1328(0x0), ved7
    0x132b: v132b(0x6) = CONST 
    0x132d: v132d(0x20) = CONST 
    0x132f: MSTORE v132d(0x20), v132b(0x6)
    0x1330: v1330(0x0) = CONST 
    0x1332: v1332(0x40) = CONST 
    0x1335: v1335 = SHA3 v1330(0x0), v1332(0x40)
    0x1336: SSTORE v1335, v1330(0x0)
    0x1337: v1337(0x1) = CONST 
    0x133a: JUMP ved8(0xee0)

    Begin block 0xee0
    prev=[0x12f8, 0x13d9], succ=[0xee5, 0xee6]
    =================================
    0xee0_0x0: vee0_0 = PHI v1337(0x1), v13dc(0x0)
    0xee1: vee1(0xee6) = CONST 
    0xee4: JUMPI vee1(0xee6), vee0_0

    Begin block 0xee5
    prev=[0xee0], succ=[]
    =================================
    0xee5: STOP 

    Begin block 0xee6
    prev=[0xee0], succ=[]
    =================================
    0xee7: vee7(0x93eaa26dcb9275e56bacb1d33fdbf402262da6f0f4baf2a6e2cd154b73f387f8) = CONST 
    0xf08: vf08(0x0) = CONST 
    0xf0b: LOG2 vf08(0x0), vf08(0x0), vee7(0x93eaa26dcb9275e56bacb1d33fdbf402262da6f0f4baf2a6e2cd154b73f387f8), ved7
    0xf0c: STOP 

    Begin block 0x133b
    prev=[0x12bf], succ=[]
    =================================
    0x133c: v133c(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x135d: v135d(0x0) = CONST 
    0x135f: MSTORE v135d(0x0), v133c(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x1360: v1360(0x31) = CONST 
    0x1362: v1362(0x4) = CONST 
    0x1364: MSTORE v1362(0x4), v1360(0x31)
    0x1365: v1365(0x24) = CONST 
    0x1367: v1367(0x0) = CONST 
    0x1369: REVERT v1367(0x0), v1365(0x24)

    Begin block 0x136a
    prev=[0x12b8], succ=[0x137b]
    =================================
    0x136b: v136b(0x13c1) = CONST 
    0x136e: v136e(0x137b) = CONST 
    0x1371: v1371(0x10ad6) = CONST 
    0x1375: v1375(0x5) = CONST 
    0x1377: v1377(0x1232) = CONST 
    0x137a: v137a_0, v137a_1 = CALLPRIVATE v1377(0x1232), v1375(0x5), v12b0, v136e(0x137b)

    Begin block 0x137b
    prev=[0x136a], succ=[0x10ad6]
    =================================
    0x137d: v137d = SLOAD v137a_1
    0x137f: v137f(0x3) = CONST 
    0x1381: v1381 = SHL v137f(0x3), v137a_0
    0x1382: v1382 = SHR v1381, v137d
    0x1386: v1386(0x5) = CONST 
    0x1388: v1388(0x1232) = CONST 
    0x138b: v138b_0, v138b_1 = CALLPRIVATE v1388(0x1232), v1386(0x5), v1282, v1371(0x10ad6)

    Begin block 0x10ad6
    prev=[0x137b], succ=[0x13c1]
    =================================
    0x10ada: v10ada = SLOAD v138b_1
    0x10adc: v10adc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10afe: v10afe(0x3) = CONST 
    0x10b00: v10b00 = SHL v10afe(0x3), v138b_0
    0x10b03: v10b03 = SHL v10b00, v1382
    0x10b05: v10b05 = SHL v10b00, v10adc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x10b06: v10b06 = NOT v10b05
    0x10b07: v10b07 = AND v10b06, v10ada
    0x10b08: v10b08 = OR v10b07, v10b03
    0x10b0a: JUMP v136b(0x13c1)

    Begin block 0x13c1
    prev=[0x10ad6], succ=[0x12bf]
    =================================
    0x13c3: SSTORE v138b_1, v10b08
    0x13c4: v13c4(0x0) = CONST 
    0x13c6: MSTORE v13c4(0x0), v1382
    0x13c7: v13c7(0x6) = CONST 
    0x13c9: v13c9(0x20) = CONST 
    0x13cb: MSTORE v13c9(0x20), v13c7(0x6)
    0x13cc: v13cc(0x40) = CONST 
    0x13ce: v13ce(0x0) = CONST 
    0x13d0: v13d0 = SHA3 v13ce(0x0), v13cc(0x40)
    0x13d1: SSTORE v13d0, v1259
    0x13d2: v13d2 = CODESIZE 
    0x13d5: v13d5(0x12bf) = CONST 
    0x13d8: JUMP v13d5(0x12bf)

    Begin block 0x32b2
    prev=[0x128a], succ=[]
    =================================
    0x32b3: v32b3(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x32d4: v32d4(0x0) = CONST 
    0x32d6: MSTORE v32d4(0x0), v32b3(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x32d7: v32d7(0x11) = CONST 
    0x32d9: v32d9(0x4) = CONST 
    0x32db: MSTORE v32d9(0x4), v32d7(0x11)
    0x32dc: v32dc(0x24) = CONST 
    0x32de: v32de(0x0) = CONST 
    0x32e0: REVERT v32de(0x0), v32dc(0x24)

    Begin block 0x3264
    prev=[0x1260], succ=[]
    =================================
    0x3265: v3265(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3286: v3286(0x0) = CONST 
    0x3288: MSTORE v3286(0x0), v3265(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x3289: v3289(0x11) = CONST 
    0x328b: v328b(0x4) = CONST 
    0x328d: MSTORE v328b(0x4), v3289(0x11)
    0x328e: v328e(0x24) = CONST 
    0x3290: v3290(0x0) = CONST 
    0x3292: REVERT v3290(0x0), v328e(0x24)

    Begin block 0x13d9
    prev=[0x124a], succ=[0xee0]
    =================================
    0x13dc: v13dc(0x0) = CONST 
    0x13df: JUMP ved8(0xee0)

    Begin block 0x2fd6
    prev=[0xe88], succ=[]
    =================================
    0x2fd7: v2fd7(0x0) = CONST 
    0x2fda: REVERT v2fd7(0x0), v2fd7(0x0)

    Begin block 0x2fb2
    prev=[0xe82], succ=[]
    =================================
    0x2fb3: v2fb3(0x0) = CONST 
    0x2fb6: REVERT v2fb3(0x0), v2fb3(0x0)

}

function 0xf0d(vf0darg0) private {
    Begin block 0xf0d
    prev=[], succ=[0xf2f, 0x2ffa]
    =================================
    0xf0e: vf0e(0x4) = CONST 
    0xf10: vf10 = CALLDATALOAD vf0e(0x4)
    0xf12: vf12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf28: vf28 = AND vf10, vf12(0xffffffffffffffffffffffffffffffffffffffff)
    0xf2a: vf2a = SUB vf10, vf28
    0xf2b: vf2b(0x2ffa) = CONST 
    0xf2e: JUMPI vf2b(0x2ffa), vf2a

    Begin block 0xf2f
    prev=[0xf0d], succ=[]
    =================================
    0xf2f: RETURNPRIVATE vf0darg0, vf10

    Begin block 0x2ffa
    prev=[0xf0d], succ=[]
    =================================
    0x2ffb: v2ffb(0x0) = CONST 
    0x2ffe: REVERT v2ffb(0x0), v2ffb(0x0)

}

function 0xf30(vf30arg0) private {
    Begin block 0xf30
    prev=[], succ=[0xf52, 0x301e]
    =================================
    0xf31: vf31(0x24) = CONST 
    0xf33: vf33 = CALLDATALOAD vf31(0x24)
    0xf35: vf35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4b: vf4b = AND vf33, vf35(0xffffffffffffffffffffffffffffffffffffffff)
    0xf4d: vf4d = SUB vf33, vf4b
    0xf4e: vf4e(0x301e) = CONST 
    0xf51: JUMPI vf4e(0x301e), vf4d

    Begin block 0xf52
    prev=[0xf30], succ=[]
    =================================
    0xf52: RETURNPRIVATE vf30arg0, vf33

    Begin block 0x301e
    prev=[0xf30], succ=[]
    =================================
    0x301f: v301f(0x0) = CONST 
    0x3022: REVERT v301f(0x0), v301f(0x0)

}

function 0xf53(vf53arg0, vf53arg1) private {
    Begin block 0xf53
    prev=[], succ=[0xf6b, 0x3042]
    =================================
    0xf54: vf54(0x60) = CONST 
    0xf57: vf57 = ADD vf53arg0, vf54(0x60)
    0xf5a: vf5a = LT vf57, vf53arg0
    0xf5b: vf5b(0xffffffffffffffff) = CONST 
    0xf65: vf65 = GT vf57, vf5b(0xffffffffffffffff)
    0xf66: vf66 = OR vf65, vf5a
    0xf67: vf67(0x3042) = CONST 
    0xf6a: JUMPI vf67(0x3042), vf66

    Begin block 0xf6b
    prev=[0xf53], succ=[]
    =================================
    0xf6b: vf6b(0x40) = CONST 
    0xf6d: MSTORE vf6b(0x40), vf57
    0xf6e: RETURNPRIVATE vf53arg1

    Begin block 0x3042
    prev=[0xf53], succ=[]
    =================================
    0x3043: v3043(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3064: v3064(0x0) = CONST 
    0x3066: MSTORE v3064(0x0), v3043(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x3067: v3067(0x41) = CONST 
    0x3069: v3069(0x4) = CONST 
    0x306b: MSTORE v3069(0x4), v3067(0x41)
    0x306c: v306c(0x24) = CONST 
    0x306e: v306e(0x0) = CONST 
    0x3070: REVERT v306e(0x0), v306c(0x24)

}

function 0xf6f(vf6farg0, vf6farg1, vf6farg2) private {
    Begin block 0xf6f
    prev=[], succ=[0xfac, 0x3090]
    =================================
    0xf71: vf71(0x1f) = CONST 
    0xf73: vf73(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = CONST 
    0xf95: vf95 = ADD vf6farg1, vf71(0x1f)
    0xf96: vf96 = AND vf95, vf73(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xf98: vf98 = ADD vf6farg0, vf96
    0xf9b: vf9b = LT vf98, vf6farg0
    0xf9c: vf9c(0xffffffffffffffff) = CONST 
    0xfa6: vfa6 = GT vf98, vf9c(0xffffffffffffffff)
    0xfa7: vfa7 = OR vfa6, vf9b
    0xfa8: vfa8(0x3090) = CONST 
    0xfab: JUMPI vfa8(0x3090), vfa7

    Begin block 0xfac
    prev=[0xf6f], succ=[]
    =================================
    0xfac: vfac(0x40) = CONST 
    0xfae: MSTORE vfac(0x40), vf98
    0xfaf: RETURNPRIVATE vf6farg2

    Begin block 0x3090
    prev=[0xf6f], succ=[]
    =================================
    0x3091: v3091(0x4e487b7100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30b2: v30b2(0x0) = CONST 
    0x30b4: MSTORE v30b2(0x0), v3091(0x4e487b7100000000000000000000000000000000000000000000000000000000)
    0x30b5: v30b5(0x41) = CONST 
    0x30b7: v30b7(0x4) = CONST 
    0x30b9: MSTORE v30b7(0x4), v30b5(0x41)
    0x30ba: v30ba(0x24) = CONST 
    0x30bc: v30bc(0x0) = CONST 
    0x30be: REVERT v30bc(0x0), v30ba(0x24)

}

function 0xfb0(vfb0arg0, vfb0arg1, vfb0arg2) private {
    Begin block 0xfb0
    prev=[], succ=[0xfc7]
    =================================
    0xfb1: vfb1(0x20) = CONST 
    0xfb3: vfb3(0x40) = CONST 
    0xfb7: vfb7 = ADD vfb0arg0, vfb1(0x20)
    0xfbb: MSTORE vfb0arg0, vfb1(0x20)
    0xfbd: vfbd = MLOAD vfb0arg1
    0xfc0: MSTORE vfb7, vfbd
    0xfc1: vfc1 = ADD vfb0arg0, vfb3(0x40)
    0xfc3: vfc3 = ADD vfb0arg1, vfb1(0x20)
    0xfc5: vfc5(0x0) = CONST 
    0x7b18: v7b18(0xfc7) = CONST 
    0x7b38: JUMP v7b18(0xfc7)

    Begin block 0xfc7
    prev=[0xfb0, 0xfd4], succ=[0xfcf, 0xfd4]
    =================================
    0xfc7_0x0: vfc7_0 = PHI vfc5(0x0), vffb
    0xfca: vfca = LT vfc7_0, vfbd
    0xfcb: vfcb(0xfd4) = CONST 
    0xfce: JUMPI vfcb(0xfd4), vfca

    Begin block 0xfcf
    prev=[0xfc7], succ=[]
    =================================
    0xfcf_0x3: vfcf_3 = PHI vfc1, vff3
    0xfd3: RETURNPRIVATE vfb0arg2, vfcf_3

    Begin block 0xfd4
    prev=[0xfc7], succ=[0xfc7]
    =================================
    0xfd4_0x0: vfd4_0 = PHI vfc5(0x0), vffb
    0xfd4_0x2: vfd4_2 = PHI vfc3, vff7
    0xfd4_0x3: vfd4_3 = PHI vfc1, vff3
    0xfd6: vfd6 = MLOAD vfd4_2
    0xfd7: vfd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfec: vfec = AND vfd7(0xffffffffffffffffffffffffffffffffffffffff), vfd6
    0xfee: MSTORE vfd4_3, vfec
    0xfef: vfef(0x20) = CONST 
    0xff3: vff3 = ADD vfef(0x20), vfd4_3
    0xff7: vff7 = ADD vfd4_2, vfef(0x20)
    0xff9: vff9(0x1) = CONST 
    0xffb: vffb = ADD vff9(0x1), vfd4_0
    0xffc: vffc(0xfc7) = CONST 
    0xfff: JUMP vffc(0xfc7)

}

