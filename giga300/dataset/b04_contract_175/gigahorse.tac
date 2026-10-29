// ---- Gigahorse recovered facts ----
// Contract: b04_contract_175
// Public functions (19):
//   INITIAL_SUPPLY()  [0x2ff2e9dc]
//   MAX_SUPPLY()  [0x32cb6b0c]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   decreaseAllowance(address,uint256)  [0xa457c2d7]
//   fallback()  [0x00000000]
//   increaseAllowance(address,uint256)  [0x39509351]
//   mintNew(uint256)  [0x487bddf6]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawETH(address,uint256)  [0x4782f779]
//   withdrawToken(address,uint256)  [0x9e281a98]
// Storage (7 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x5, bytes 1-20, width 20 bytes (address-sized)   [stor0x5_1_20]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2dad4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x21cd4: v21cd4(0x2dad4) = CONST 
    0x21cf4: JUMPI v21cd4(0x2dad4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x95]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x487bddf6) = CONST 
    0x19: v19 = GT v14(0x487bddf6), v12
    0x1a: v1a(0x95) = CONST 
    0x1d: JUMPI v1a(0x95), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x64]
    =================================
    0x1f: v1f(0x9e281a98) = CONST 
    0x24: v24 = GT v1f(0x9e281a98), v12
    0x25: v25(0x64) = CONST 
    0x28: JUMPI v25(0x64), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x366d4]
    =================================
    0x2a: v2a(0x9e281a98) = CONST 
    0x2f: v2f = EQ v2a(0x9e281a98), v12
    0x226d4: v226d4(0x366d4) = CONST 
    0x226f4: JUMPI v226d4(0x366d4), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x370d4]
    =================================
    0x35: v35(0xa457c2d7) = CONST 
    0x3a: v3a = EQ v35(0xa457c2d7), v12
    0x230d4: v230d4(0x370d4) = CONST 
    0x230f4: JUMPI v230d4(0x370d4), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x37ad4]
    =================================
    0x40: v40(0xa9059cbb) = CONST 
    0x45: v45 = EQ v40(0xa9059cbb), v12
    0x23ad4: v23ad4(0x37ad4) = CONST 
    0x23af4: JUMPI v23ad4(0x37ad4), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x384d4]
    =================================
    0x4b: v4b(0xdd62ed3e) = CONST 
    0x50: v50 = EQ v4b(0xdd62ed3e), v12
    0x244d4: v244d4(0x384d4) = CONST 
    0x244f4: JUMPI v244d4(0x384d4), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x38ed4]
    =================================
    0x56: v56(0xf2fde38b) = CONST 
    0x5b: v5b = EQ v56(0xf2fde38b), v12
    0x24ed4: v24ed4(0x38ed4) = CONST 
    0x24ef4: JUMPI v24ed4(0x38ed4), v5b

    Begin block 0x60
    prev=[0x55], succ=[]
    =================================
    0x60: v60(0x109) = CONST 
    0x63: JUMP v60(0x109)

    Begin block 0x38ed4
    prev=[0x55], succ=[]
    =================================
    0x38ef4: v38ef4(0x76e) = CONST 
    0x38f14: CALLPRIVATE v38ef4(0x76e)

    Begin block 0x384d4
    prev=[0x4a], succ=[]
    =================================
    0x384f4: v384f4(0x6e9) = CONST 
    0x38514: CALLPRIVATE v384f4(0x6e9)

    Begin block 0x37ad4
    prev=[0x3f], succ=[]
    =================================
    0x37af4: v37af4(0x676) = CONST 
    0x37b14: CALLPRIVATE v37af4(0x676)

    Begin block 0x370d4
    prev=[0x34], succ=[]
    =================================
    0x370f4: v370f4(0x603) = CONST 
    0x37114: CALLPRIVATE v370f4(0x603)

    Begin block 0x366d4
    prev=[0x29], succ=[]
    =================================
    0x366f4: v366f4(0x5a8) = CONST 
    0x36714: CALLPRIVATE v366f4(0x5a8)

    Begin block 0x64
    prev=[0x1e], succ=[0x70, 0x33ed4]
    =================================
    0x66: v66(0x487bddf6) = CONST 
    0x6b: v6b = EQ v66(0x487bddf6), v12
    0x258d4: v258d4(0x33ed4) = CONST 
    0x258f4: JUMPI v258d4(0x33ed4), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x348d4]
    =================================
    0x71: v71(0x70a08231) = CONST 
    0x76: v76 = EQ v71(0x70a08231), v12
    0x262d4: v262d4(0x348d4) = CONST 
    0x262f4: JUMPI v262d4(0x348d4), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x352d4]
    =================================
    0x7c: v7c(0x8da5cb5b) = CONST 
    0x81: v81 = EQ v7c(0x8da5cb5b), v12
    0x26cd4: v26cd4(0x352d4) = CONST 
    0x26cf4: JUMPI v26cd4(0x352d4), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x35cd4]
    =================================
    0x87: v87(0x95d89b41) = CONST 
    0x8c: v8c = EQ v87(0x95d89b41), v12
    0x276d4: v276d4(0x35cd4) = CONST 
    0x276f4: JUMPI v276d4(0x35cd4), v8c

    Begin block 0x91
    prev=[0x86], succ=[]
    =================================
    0x91: v91(0x109) = CONST 
    0x94: JUMP v91(0x109)

    Begin block 0x35cd4
    prev=[0x86], succ=[]
    =================================
    0x35cf4: v35cf4(0x518) = CONST 
    0x35d14: CALLPRIVATE v35cf4(0x518)

    Begin block 0x352d4
    prev=[0x7b], succ=[]
    =================================
    0x352f4: v352f4(0x4c1) = CONST 
    0x35314: CALLPRIVATE v352f4(0x4c1)

    Begin block 0x348d4
    prev=[0x70], succ=[]
    =================================
    0x348f4: v348f4(0x45c) = CONST 
    0x34914: CALLPRIVATE v348f4(0x45c)

    Begin block 0x33ed4
    prev=[0x64], succ=[]
    =================================
    0x33ef4: v33ef4(0x421) = CONST 
    0x33f14: CALLPRIVATE v33ef4(0x421)

    Begin block 0x95
    prev=[0xd], succ=[0xa1, 0xdc]
    =================================
    0x97: v97(0x2ff2e9dc) = CONST 
    0x9c: v9c = GT v97(0x2ff2e9dc), v12
    0x9d: v9d(0xdc) = CONST 
    0xa0: JUMPI v9d(0xdc), v9c

    Begin block 0xa1
    prev=[0x95], succ=[0xac, 0x30cd4]
    =================================
    0xa2: va2(0x2ff2e9dc) = CONST 
    0xa7: va7 = EQ va2(0x2ff2e9dc), v12
    0x280d4: v280d4(0x30cd4) = CONST 
    0x280f4: JUMPI v280d4(0x30cd4), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x316d4]
    =================================
    0xad: vad(0x313ce567) = CONST 
    0xb2: vb2 = EQ vad(0x313ce567), v12
    0x28ad4: v28ad4(0x316d4) = CONST 
    0x28af4: JUMPI v28ad4(0x316d4), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x320d4]
    =================================
    0xb8: vb8(0x32cb6b0c) = CONST 
    0xbd: vbd = EQ vb8(0x32cb6b0c), v12
    0x294d4: v294d4(0x320d4) = CONST 
    0x294f4: JUMPI v294d4(0x320d4), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x32ad4]
    =================================
    0xc3: vc3(0x39509351) = CONST 
    0xc8: vc8 = EQ vc3(0x39509351), v12
    0x29ed4: v29ed4(0x32ad4) = CONST 
    0x29ef4: JUMPI v29ed4(0x32ad4), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0xd8, 0x334d4]
    =================================
    0xce: vce(0x4782f779) = CONST 
    0xd3: vd3 = EQ vce(0x4782f779), v12
    0x2a8d4: v2a8d4(0x334d4) = CONST 
    0x2a8f4: JUMPI v2a8d4(0x334d4), vd3

    Begin block 0xd8
    prev=[0xcd], succ=[]
    =================================
    0xd8: vd8(0x109) = CONST 
    0xdb: JUMP vd8(0x109)

    Begin block 0x334d4
    prev=[0xcd], succ=[]
    =================================
    0x334f4: v334f4(0x3c6) = CONST 
    0x33514: CALLPRIVATE v334f4(0x3c6)

    Begin block 0x32ad4
    prev=[0xc2], succ=[]
    =================================
    0x32af4: v32af4(0x353) = CONST 
    0x32b14: CALLPRIVATE v32af4(0x353)

    Begin block 0x320d4
    prev=[0xb7], succ=[]
    =================================
    0x320f4: v320f4(0x328) = CONST 
    0x32114: CALLPRIVATE v320f4(0x328)

    Begin block 0x316d4
    prev=[0xac], succ=[]
    =================================
    0x316f4: v316f4(0x2f7) = CONST 
    0x31714: CALLPRIVATE v316f4(0x2f7)

    Begin block 0x30cd4
    prev=[0xa1], succ=[]
    =================================
    0x30cf4: v30cf4(0x2cc) = CONST 
    0x30d14: CALLPRIVATE v30cf4(0x2cc)

    Begin block 0xdc
    prev=[0x95], succ=[0xe8, 0x2e4d4]
    =================================
    0xde: vde(0x6fdde03) = CONST 
    0xe3: ve3 = EQ vde(0x6fdde03), v12
    0x2b2d4: v2b2d4(0x2e4d4) = CONST 
    0x2b2f4: JUMPI v2b2d4(0x2e4d4), ve3

    Begin block 0xe8
    prev=[0xdc], succ=[0xf3, 0x2eed4]
    =================================
    0xe9: ve9(0x95ea7b3) = CONST 
    0xee: vee = EQ ve9(0x95ea7b3), v12
    0x2bcd4: v2bcd4(0x2eed4) = CONST 
    0x2bcf4: JUMPI v2bcd4(0x2eed4), vee

    Begin block 0xf3
    prev=[0xe8], succ=[0xfe, 0x2f8d4]
    =================================
    0xf4: vf4(0x18160ddd) = CONST 
    0xf9: vf9 = EQ vf4(0x18160ddd), v12
    0x2c6d4: v2c6d4(0x2f8d4) = CONST 
    0x2c6f4: JUMPI v2c6d4(0x2f8d4), vf9

    Begin block 0xfe
    prev=[0xf3], succ=[0x2dad4, 0x302d4]
    =================================
    0xff: vff(0x23b872dd) = CONST 
    0x104: v104 = EQ vff(0x23b872dd), v12
    0x2d0d4: v2d0d4(0x302d4) = CONST 
    0x2d0f4: JUMPI v2d0d4(0x302d4), v104

    Begin block 0x2dad4
    prev=[0x0, 0xfe], succ=[]
    =================================
    0x2daf4: v2daf4(0x109) = CONST 
    0x2db14: CALLPRIVATE v2daf4(0x109)

    Begin block 0x302d4
    prev=[0xfe], succ=[]
    =================================
    0x302f4: v302f4(0x239) = CONST 
    0x30314: CALLPRIVATE v302f4(0x239)

    Begin block 0x2f8d4
    prev=[0xf3], succ=[]
    =================================
    0x2f8f4: v2f8f4(0x20e) = CONST 
    0x2f914: CALLPRIVATE v2f8f4(0x20e)

    Begin block 0x2eed4
    prev=[0xe8], succ=[]
    =================================
    0x2eef4: v2eef4(0x19b) = CONST 
    0x2ef14: CALLPRIVATE v2eef4(0x19b)

    Begin block 0x2e4d4
    prev=[0xdc], succ=[]
    =================================
    0x2e4f4: v2e4f4(0x10b) = CONST 
    0x2e514: CALLPRIVATE v2e4f4(0x10b)

}

function fallback()() public {
    Begin block 0x109
    prev=[], succ=[]
    =================================
    0x10a: STOP 

}

function name()() public {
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
    prev=[0x10b], succ=[0x120]
    =================================
    0x119: v119(0x120) = CONST 
    0x11c: v11c(0x7bf) = CONST 
    0x11f: v11f_0 = CALLPRIVATE v11c(0x7bf), v119(0x120)

    Begin block 0x120
    prev=[0x117], succ=[0x145]
    =================================
    0x121: v121(0x40) = CONST 
    0x123: v123 = MLOAD v121(0x40)
    0x126: v126(0x20) = CONST 
    0x128: v128 = ADD v126(0x20), v123
    0x12b: v12b = SUB v128, v123
    0x12d: MSTORE v123, v12b
    0x131: v131 = MLOAD v11f_0
    0x133: MSTORE v128, v131
    0x134: v134(0x20) = CONST 
    0x136: v136 = ADD v134(0x20), v128
    0x13a: v13a = MLOAD v11f_0
    0x13c: v13c(0x20) = CONST 
    0x13e: v13e = ADD v13c(0x20), v11f_0
    0x143: v143(0x0) = CONST 
    0x3670: v3670(0x145) = CONST 
    0x3690: JUMP v3670(0x145)

    Begin block 0x145
    prev=[0x120, 0x14e], succ=[0x14e, 0x160]
    =================================
    0x145_0x0: v145_0 = PHI v143(0x0), v159
    0x148: v148 = LT v145_0, v13a
    0x149: v149 = ISZERO v148
    0x14a: v14a(0x160) = CONST 
    0x14d: JUMPI v14a(0x160), v149

    Begin block 0x14e
    prev=[0x145], succ=[0x145]
    =================================
    0x14e_0x0: v14e_0 = PHI v143(0x0), v159
    0x150: v150 = ADD v13e, v14e_0
    0x151: v151 = MLOAD v150
    0x154: v154 = ADD v136, v14e_0
    0x155: MSTORE v154, v151
    0x156: v156(0x20) = CONST 
    0x159: v159 = ADD v14e_0, v156(0x20)
    0x15c: v15c(0x145) = CONST 
    0x15f: JUMP v15c(0x145)

    Begin block 0x160
    prev=[0x145], succ=[0x174, 0x18d]
    =================================
    0x169: v169 = ADD v13a, v136
    0x16b: v16b(0x1f) = CONST 
    0x16d: v16d = AND v16b(0x1f), v13a
    0x16f: v16f = ISZERO v16d
    0x170: v170(0x18d) = CONST 
    0x173: JUMPI v170(0x18d), v16f

    Begin block 0x174
    prev=[0x160], succ=[0x18d]
    =================================
    0x176: v176 = SUB v169, v16d
    0x178: v178 = MLOAD v176
    0x179: v179(0x1) = CONST 
    0x17c: v17c(0x20) = CONST 
    0x17e: v17e = SUB v17c(0x20), v16d
    0x17f: v17f(0x100) = CONST 
    0x182: v182 = EXP v17f(0x100), v17e
    0x183: v183 = SUB v182, v179(0x1)
    0x184: v184 = NOT v183
    0x185: v185 = AND v184, v178
    0x187: MSTORE v176, v185
    0x188: v188(0x20) = CONST 
    0x18a: v18a = ADD v188(0x20), v176
    0x4070: v4070(0x18d) = CONST 
    0x4090: JUMP v4070(0x18d)

    Begin block 0x18d
    prev=[0x160, 0x174], succ=[]
    =================================
    0x18d_0x1: v18d_1 = PHI v169, v18a
    0x193: v193(0x40) = CONST 
    0x195: v195 = MLOAD v193(0x40)
    0x198: v198 = SUB v18d_1, v195
    0x19a: RETURN v195, v198

}

function 0x11b5(v11b5arg0, v11b5arg1) private {
    Begin block 0x11b5
    prev=[], succ=[0x120b, 0x1278]
    =================================
    0x11b6: v11b6(0x5) = CONST 
    0x11b8: v11b8(0x1) = CONST 
    0x11bb: v11bb = SLOAD v11b6(0x5)
    0x11bd: v11bd(0x100) = CONST 
    0x11c0: v11c0(0x100) = EXP v11bd(0x100), v11b8(0x1)
    0x11c2: v11c2 = DIV v11bb, v11c0(0x100)
    0x11c3: v11c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d8: v11d8 = AND v11c3(0xffffffffffffffffffffffffffffffffffffffff), v11c2
    0x11d9: v11d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ee: v11ee = AND v11d9(0xffffffffffffffffffffffffffffffffffffffff), v11d8
    0x11ef: v11ef = CALLER 
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1205: v1205 = AND v11f0(0xffffffffffffffffffffffffffffffffffffffff), v11ef
    0x1206: v1206 = EQ v1205, v11ee
    0x1207: v1207(0x1278) = CONST 
    0x120a: JUMPI v1207(0x1278), v1206

    Begin block 0x120b
    prev=[0x11b5], succ=[]
    =================================
    0x120b: v120b(0x40) = CONST 
    0x120d: v120d = MLOAD v120b(0x40)
    0x120e: v120e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1230: MSTORE v120d, v120e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1231: v1231(0x4) = CONST 
    0x1233: v1233 = ADD v1231(0x4), v120d
    0x1236: v1236(0x20) = CONST 
    0x1238: v1238 = ADD v1236(0x20), v1233
    0x123b: v123b = SUB v1238, v1233
    0x123d: MSTORE v1233, v123b
    0x123e: v123e(0x13) = CONST 
    0x1241: MSTORE v1238, v123e(0x13)
    0x1242: v1242(0x20) = CONST 
    0x1244: v1244 = ADD v1242(0x20), v1238
    0x1246: v1246(0x434950583a204e6f7420746865206f776e657200000000000000000000000000) = CONST 
    0x1268: MSTORE v1244, v1246(0x434950583a204e6f7420746865206f776e657200000000000000000000000000)
    0x126a: v126a(0x20) = CONST 
    0x126c: v126c = ADD v126a(0x20), v1244
    0x1270: v1270(0x40) = CONST 
    0x1272: v1272 = MLOAD v1270(0x40)
    0x1275: v1275 = SUB v126c, v1272
    0x1277: REVERT v1272, v1275

    Begin block 0x1278
    prev=[0x11b5], succ=[0x12ad, 0x10de4]
    =================================
    0x1279: v1279(0x0) = CONST 
    0x127b: v127b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1290: v1290(0x0) = AND v127b(0xffffffffffffffffffffffffffffffffffffffff), v1279(0x0)
    0x1292: v1292(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a7: v12a7 = AND v1292(0xffffffffffffffffffffffffffffffffffffffff), v11b5arg0
    0x12a8: v12a8 = EQ v12a7, v1290(0x0)
    0x12a9: v12a9(0x10de4) = CONST 
    0x12ac: JUMPI v12a9(0x10de4), v12a8

    Begin block 0x12ad
    prev=[0x1278], succ=[0x10e58]
    =================================
    0x12ae: v12ae(0x5) = CONST 
    0x12b0: v12b0(0x1) = CONST 
    0x12b2: v12b2(0x100) = CONST 
    0x12b5: v12b5(0x100) = EXP v12b2(0x100), v12b0(0x1)
    0x12b7: v12b7 = SLOAD v12ae(0x5)
    0x12b9: v12b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ce: v12ce(0xffffffffffffffffffffffffffffffffffffffff00) = MUL v12b9(0xffffffffffffffffffffffffffffffffffffffff), v12b5(0x100)
    0x12cf: v12cf(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v12ce(0xffffffffffffffffffffffffffffffffffffffff00)
    0x12d0: v12d0 = AND v12cf(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v12b7
    0x12d3: v12d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e8: v12e8 = AND v12d3(0xffffffffffffffffffffffffffffffffffffffff), v11b5arg0
    0x12e9: v12e9 = MUL v12e8, v12b5(0x100)
    0x12ea: v12ea = OR v12e9, v12d0
    0x12ec: SSTORE v12ae(0x5), v12ea
    0x8670: v8670(0x10e58) = CONST 
    0x8690: JUMP v8670(0x10e58)

    Begin block 0x10e58
    prev=[0x12ad], succ=[]
    =================================
    0x10e5a: RETURNPRIVATE v11b5arg1

    Begin block 0x10de4
    prev=[0x1278], succ=[]
    =================================
    0x10de6: RETURNPRIVATE v11b5arg1

}

function 0x12f1(v12f1arg0, v12f1arg1, v12f1arg2, v12f1arg3) private {
    Begin block 0x12f1
    prev=[], succ=[0x1327, 0x1377]
    =================================
    0x12f2: v12f2(0x0) = CONST 
    0x12f4: v12f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1309: v1309(0x0) = AND v12f4(0xffffffffffffffffffffffffffffffffffffffff), v12f2(0x0)
    0x130b: v130b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1320: v1320 = AND v130b(0xffffffffffffffffffffffffffffffffffffffff), v12f1arg2
    0x1321: v1321 = EQ v1320, v1309(0x0)
    0x1322: v1322 = ISZERO v1321
    0x1323: v1323(0x1377) = CONST 
    0x1326: JUMPI v1323(0x1377), v1322

    Begin block 0x1327
    prev=[0x12f1], succ=[]
    =================================
    0x1327: v1327(0x40) = CONST 
    0x1329: v1329 = MLOAD v1327(0x40)
    0x132a: v132a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x134c: MSTORE v1329, v132a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x134d: v134d(0x4) = CONST 
    0x134f: v134f = ADD v134d(0x4), v1329
    0x1352: v1352(0x20) = CONST 
    0x1354: v1354 = ADD v1352(0x20), v134f
    0x1357: v1357 = SUB v1354, v134f
    0x1359: MSTORE v134f, v1357
    0x135a: v135a(0x24) = CONST 
    0x135d: MSTORE v1354, v135a(0x24)
    0x135e: v135e(0x20) = CONST 
    0x1360: v1360 = ADD v135e(0x20), v1354
    0x1362: v1362(0x1add) = CONST 
    0x1365: v1365(0x24) = CONST 
    0x1368: CODECOPY v1360, v1362(0x1add), v1365(0x24)
    0x1369: v1369(0x40) = CONST 
    0x136b: v136b = ADD v1369(0x40), v1360
    0x136f: v136f(0x40) = CONST 
    0x1371: v1371 = MLOAD v136f(0x40)
    0x1374: v1374 = SUB v136b, v1371
    0x1376: REVERT v1371, v1374

    Begin block 0x1377
    prev=[0x12f1], succ=[0x13ad, 0x13fd]
    =================================
    0x1378: v1378(0x0) = CONST 
    0x137a: v137a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138f: v138f(0x0) = AND v137a(0xffffffffffffffffffffffffffffffffffffffff), v1378(0x0)
    0x1391: v1391(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a6: v13a6 = AND v1391(0xffffffffffffffffffffffffffffffffffffffff), v12f1arg1
    0x13a7: v13a7 = EQ v13a6, v138f(0x0)
    0x13a8: v13a8 = ISZERO v13a7
    0x13a9: v13a9(0x13fd) = CONST 
    0x13ac: JUMPI v13a9(0x13fd), v13a8

    Begin block 0x13ad
    prev=[0x1377], succ=[]
    =================================
    0x13ad: v13ad(0x40) = CONST 
    0x13af: v13af = MLOAD v13ad(0x40)
    0x13b0: v13b0(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x13d2: MSTORE v13af, v13b0(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x13d3: v13d3(0x4) = CONST 
    0x13d5: v13d5 = ADD v13d3(0x4), v13af
    0x13d8: v13d8(0x20) = CONST 
    0x13da: v13da = ADD v13d8(0x20), v13d5
    0x13dd: v13dd = SUB v13da, v13d5
    0x13df: MSTORE v13d5, v13dd
    0x13e0: v13e0(0x22) = CONST 
    0x13e3: MSTORE v13da, v13e0(0x22)
    0x13e4: v13e4(0x20) = CONST 
    0x13e6: v13e6 = ADD v13e4(0x20), v13da
    0x13e8: v13e8(0x1a74) = CONST 
    0x13eb: v13eb(0x22) = CONST 
    0x13ee: CODECOPY v13e6, v13e8(0x1a74), v13eb(0x22)
    0x13ef: v13ef(0x40) = CONST 
    0x13f1: v13f1 = ADD v13ef(0x40), v13e6
    0x13f5: v13f5(0x40) = CONST 
    0x13f7: v13f7 = MLOAD v13f5(0x40)
    0x13fa: v13fa = SUB v13f1, v13f7
    0x13fc: REVERT v13f7, v13fa

    Begin block 0x13fd
    prev=[0x1377], succ=[]
    =================================
    0x13ff: v13ff(0x1) = CONST 
    0x1401: v1401(0x0) = CONST 
    0x1404: v1404(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1419: v1419 = AND v1404(0xffffffffffffffffffffffffffffffffffffffff), v12f1arg2
    0x141a: v141a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142f: v142f = AND v141a(0xffffffffffffffffffffffffffffffffffffffff), v1419
    0x1431: MSTORE v1401(0x0), v142f
    0x1432: v1432(0x20) = CONST 
    0x1434: v1434(0x20) = ADD v1432(0x20), v1401(0x0)
    0x1437: MSTORE v1434(0x20), v13ff(0x1)
    0x1438: v1438(0x20) = CONST 
    0x143a: v143a(0x40) = ADD v1438(0x20), v1434(0x20)
    0x143b: v143b(0x0) = CONST 
    0x143d: v143d = SHA3 v143b(0x0), v143a(0x40)
    0x143e: v143e(0x0) = CONST 
    0x1441: v1441(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1456: v1456 = AND v1441(0xffffffffffffffffffffffffffffffffffffffff), v12f1arg1
    0x1457: v1457(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146c: v146c = AND v1457(0xffffffffffffffffffffffffffffffffffffffff), v1456
    0x146e: MSTORE v143e(0x0), v146c
    0x146f: v146f(0x20) = CONST 
    0x1471: v1471(0x20) = ADD v146f(0x20), v143e(0x0)
    0x1474: MSTORE v1471(0x20), v143d
    0x1475: v1475(0x20) = CONST 
    0x1477: v1477(0x40) = ADD v1475(0x20), v1471(0x20)
    0x1478: v1478(0x0) = CONST 
    0x147a: v147a = SHA3 v1478(0x0), v1477(0x40)
    0x147d: SSTORE v147a, v12f1arg0
    0x1480: v1480(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1495: v1495 = AND v1480(0xffffffffffffffffffffffffffffffffffffffff), v12f1arg1
    0x1497: v1497(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ac: v14ac = AND v1497(0xffffffffffffffffffffffffffffffffffffffff), v12f1arg2
    0x14ad: v14ad(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x14cf: v14cf(0x40) = CONST 
    0x14d1: v14d1 = MLOAD v14cf(0x40)
    0x14d5: MSTORE v14d1, v12f1arg0
    0x14d6: v14d6(0x20) = CONST 
    0x14d8: v14d8 = ADD v14d6(0x20), v14d1
    0x14dc: v14dc(0x40) = CONST 
    0x14de: v14de = MLOAD v14dc(0x40)
    0x14e1: v14e1 = SUB v14d8, v14de
    0x14e3: LOG3 v14de, v14e1, v14ad(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v14ac, v1495
    0x14e7: RETURNPRIVATE v12f1arg3

}

function 0x14e8(v14e8arg0, v14e8arg1, v14e8arg2, v14e8arg3) private {
    Begin block 0x14e8
    prev=[], succ=[0x151e, 0x156e]
    =================================
    0x14e9: v14e9(0x0) = CONST 
    0x14eb: v14eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1500: v1500(0x0) = AND v14eb(0xffffffffffffffffffffffffffffffffffffffff), v14e9(0x0)
    0x1502: v1502(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1517: v1517 = AND v1502(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg2
    0x1518: v1518 = EQ v1517, v1500(0x0)
    0x1519: v1519 = ISZERO v1518
    0x151a: v151a(0x156e) = CONST 
    0x151d: JUMPI v151a(0x156e), v1519

    Begin block 0x151e
    prev=[0x14e8], succ=[]
    =================================
    0x151e: v151e(0x40) = CONST 
    0x1520: v1520 = MLOAD v151e(0x40)
    0x1521: v1521(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1543: MSTORE v1520, v1521(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1544: v1544(0x4) = CONST 
    0x1546: v1546 = ADD v1544(0x4), v1520
    0x1549: v1549(0x20) = CONST 
    0x154b: v154b = ADD v1549(0x20), v1546
    0x154e: v154e = SUB v154b, v1546
    0x1550: MSTORE v1546, v154e
    0x1551: v1551(0x25) = CONST 
    0x1554: MSTORE v154b, v1551(0x25)
    0x1555: v1555(0x20) = CONST 
    0x1557: v1557 = ADD v1555(0x20), v154b
    0x1559: v1559(0x1ab8) = CONST 
    0x155c: v155c(0x25) = CONST 
    0x155f: CODECOPY v1557, v1559(0x1ab8), v155c(0x25)
    0x1560: v1560(0x40) = CONST 
    0x1562: v1562 = ADD v1560(0x40), v1557
    0x1566: v1566(0x40) = CONST 
    0x1568: v1568 = MLOAD v1566(0x40)
    0x156b: v156b = SUB v1562, v1568
    0x156d: REVERT v1568, v156b

    Begin block 0x156e
    prev=[0x14e8], succ=[0x15a4, 0x15f4]
    =================================
    0x156f: v156f(0x0) = CONST 
    0x1571: v1571(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1586: v1586(0x0) = AND v1571(0xffffffffffffffffffffffffffffffffffffffff), v156f(0x0)
    0x1588: v1588(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159d: v159d = AND v1588(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg1
    0x159e: v159e = EQ v159d, v1586(0x0)
    0x159f: v159f = ISZERO v159e
    0x15a0: v15a0(0x15f4) = CONST 
    0x15a3: JUMPI v15a0(0x15f4), v159f

    Begin block 0x15a4
    prev=[0x156e], succ=[]
    =================================
    0x15a4: v15a4(0x40) = CONST 
    0x15a6: v15a6 = MLOAD v15a4(0x40)
    0x15a7: v15a7(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x15c9: MSTORE v15a6, v15a7(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x15ca: v15ca(0x4) = CONST 
    0x15cc: v15cc = ADD v15ca(0x4), v15a6
    0x15cf: v15cf(0x20) = CONST 
    0x15d1: v15d1 = ADD v15cf(0x20), v15cc
    0x15d4: v15d4 = SUB v15d1, v15cc
    0x15d6: MSTORE v15cc, v15d4
    0x15d7: v15d7(0x23) = CONST 
    0x15da: MSTORE v15d1, v15d7(0x23)
    0x15db: v15db(0x20) = CONST 
    0x15dd: v15dd = ADD v15db(0x20), v15d1
    0x15df: v15df(0x1a51) = CONST 
    0x15e2: v15e2(0x23) = CONST 
    0x15e5: CODECOPY v15dd, v15df(0x1a51), v15e2(0x23)
    0x15e6: v15e6(0x40) = CONST 
    0x15e8: v15e8 = ADD v15e6(0x40), v15dd
    0x15ec: v15ec(0x40) = CONST 
    0x15ee: v15ee = MLOAD v15ec(0x40)
    0x15f1: v15f1 = SUB v15e8, v15ee
    0x15f3: REVERT v15ee, v15f1

    Begin block 0x15f4
    prev=[0x156e], succ=[0x1645]
    =================================
    0x15f5: v15f5(0x1645) = CONST 
    0x15f9: v15f9(0x0) = CONST 
    0x15fd: v15fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1612: v1612 = AND v15fd(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg2
    0x1613: v1613(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1628: v1628 = AND v1613(0xffffffffffffffffffffffffffffffffffffffff), v1612
    0x162a: MSTORE v15f9(0x0), v1628
    0x162b: v162b(0x20) = CONST 
    0x162d: v162d(0x20) = ADD v162b(0x20), v15f9(0x0)
    0x1630: MSTORE v162d(0x20), v15f9(0x0)
    0x1631: v1631(0x20) = CONST 
    0x1633: v1633(0x40) = ADD v1631(0x20), v162d(0x20)
    0x1634: v1634(0x0) = CONST 
    0x1636: v1636 = SHA3 v1634(0x0), v1633(0x40)
    0x1637: v1637 = SLOAD v1636
    0x1638: v1638(0x1784) = CONST 
    0x163e: v163e(0xffffffff) = CONST 
    0x1643: v1643(0x1784) = AND v163e(0xffffffff), v1638(0x1784)
    0x1644: v1644_0 = CALLPRIVATE v1643(0x1784), v14e8arg0, v1637, v15f5(0x1645)

    Begin block 0x1645
    prev=[0x15f4], succ=[0x16d8]
    =================================
    0x1646: v1646(0x0) = CONST 
    0x164a: v164a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x165f: v165f = AND v164a(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg2
    0x1660: v1660(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1675: v1675 = AND v1660(0xffffffffffffffffffffffffffffffffffffffff), v165f
    0x1677: MSTORE v1646(0x0), v1675
    0x1678: v1678(0x20) = CONST 
    0x167a: v167a(0x20) = ADD v1678(0x20), v1646(0x0)
    0x167d: MSTORE v167a(0x20), v1646(0x0)
    0x167e: v167e(0x20) = CONST 
    0x1680: v1680(0x40) = ADD v167e(0x20), v167a(0x20)
    0x1681: v1681(0x0) = CONST 
    0x1683: v1683 = SHA3 v1681(0x0), v1680(0x40)
    0x1686: SSTORE v1683, v1644_0
    0x1688: v1688(0x16d8) = CONST 
    0x168c: v168c(0x0) = CONST 
    0x1690: v1690(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a5: v16a5 = AND v1690(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg1
    0x16a6: v16a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16bb: v16bb = AND v16a6(0xffffffffffffffffffffffffffffffffffffffff), v16a5
    0x16bd: MSTORE v168c(0x0), v16bb
    0x16be: v16be(0x20) = CONST 
    0x16c0: v16c0(0x20) = ADD v16be(0x20), v168c(0x0)
    0x16c3: MSTORE v16c0(0x20), v168c(0x0)
    0x16c4: v16c4(0x20) = CONST 
    0x16c6: v16c6(0x40) = ADD v16c4(0x20), v16c0(0x20)
    0x16c7: v16c7(0x0) = CONST 
    0x16c9: v16c9 = SHA3 v16c7(0x0), v16c6(0x40)
    0x16ca: v16ca = SLOAD v16c9
    0x16cb: v16cb(0x180d) = CONST 
    0x16d1: v16d1(0xffffffff) = CONST 
    0x16d6: v16d6(0x180d) = AND v16d1(0xffffffff), v16cb(0x180d)
    0x16d7: v16d7_0 = CALLPRIVATE v16d6(0x180d), v14e8arg0, v16ca, v1688(0x16d8)

    Begin block 0x16d8
    prev=[0x1645], succ=[]
    =================================
    0x16d9: v16d9(0x0) = CONST 
    0x16dd: v16dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f2: v16f2 = AND v16dd(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg1
    0x16f3: v16f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1708: v1708 = AND v16f3(0xffffffffffffffffffffffffffffffffffffffff), v16f2
    0x170a: MSTORE v16d9(0x0), v1708
    0x170b: v170b(0x20) = CONST 
    0x170d: v170d(0x20) = ADD v170b(0x20), v16d9(0x0)
    0x1710: MSTORE v170d(0x20), v16d9(0x0)
    0x1711: v1711(0x20) = CONST 
    0x1713: v1713(0x40) = ADD v1711(0x20), v170d(0x20)
    0x1714: v1714(0x0) = CONST 
    0x1716: v1716 = SHA3 v1714(0x0), v1713(0x40)
    0x1719: SSTORE v1716, v16d7_0
    0x171c: v171c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1731: v1731 = AND v171c(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg1
    0x1733: v1733(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1748: v1748 = AND v1733(0xffffffffffffffffffffffffffffffffffffffff), v14e8arg2
    0x1749: v1749(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x176b: v176b(0x40) = CONST 
    0x176d: v176d = MLOAD v176b(0x40)
    0x1771: MSTORE v176d, v14e8arg0
    0x1772: v1772(0x20) = CONST 
    0x1774: v1774 = ADD v1772(0x20), v176d
    0x1778: v1778(0x40) = CONST 
    0x177a: v177a = MLOAD v1778(0x40)
    0x177d: v177d = SUB v1774, v177a
    0x177f: LOG3 v177a, v177d, v1749(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1748, v1731
    0x1783: RETURNPRIVATE v14e8arg3

}

function 0x1784(v1784arg0, v1784arg1, v1784arg2) private {
    Begin block 0x1784
    prev=[], succ=[0x178f, 0x17fc]
    =================================
    0x1785: v1785(0x0) = CONST 
    0x1789: v1789 = GT v1784arg0, v1784arg1
    0x178a: v178a = ISZERO v1789
    0x178b: v178b(0x17fc) = CONST 
    0x178e: JUMPI v178b(0x17fc), v178a

    Begin block 0x178f
    prev=[0x1784], succ=[]
    =================================
    0x178f: v178f(0x40) = CONST 
    0x1791: v1791 = MLOAD v178f(0x40)
    0x1792: v1792(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x17b4: MSTORE v1791, v1792(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x17b5: v17b5(0x4) = CONST 
    0x17b7: v17b7 = ADD v17b5(0x4), v1791
    0x17ba: v17ba(0x20) = CONST 
    0x17bc: v17bc = ADD v17ba(0x20), v17b7
    0x17bf: v17bf = SUB v17bc, v17b7
    0x17c1: MSTORE v17b7, v17bf
    0x17c2: v17c2(0x1e) = CONST 
    0x17c5: MSTORE v17bc, v17c2(0x1e)
    0x17c6: v17c6(0x20) = CONST 
    0x17c8: v17c8 = ADD v17c6(0x20), v17bc
    0x17ca: v17ca(0x536166654d6174683a207375627472616374696f6e206f766572666c6f770000) = CONST 
    0x17ec: MSTORE v17c8, v17ca(0x536166654d6174683a207375627472616374696f6e206f766572666c6f770000)
    0x17ee: v17ee(0x20) = CONST 
    0x17f0: v17f0 = ADD v17ee(0x20), v17c8
    0x17f4: v17f4(0x40) = CONST 
    0x17f6: v17f6 = MLOAD v17f4(0x40)
    0x17f9: v17f9 = SUB v17f0, v17f6
    0x17fb: REVERT v17f6, v17f9

    Begin block 0x17fc
    prev=[0x1784], succ=[]
    =================================
    0x17fd: v17fd(0x0) = CONST 
    0x1801: v1801 = SUB v1784arg1, v1784arg0
    0x180c: RETURNPRIVATE v1784arg2, v1801

}

function 0x180d(v180darg0, v180darg1, v180darg2) private {
    Begin block 0x180d
    prev=[], succ=[0x181e, 0x188b]
    =================================
    0x180e: v180e(0x0) = CONST 
    0x1813: v1813 = ADD v180darg1, v180darg0
    0x1818: v1818 = LT v1813, v180darg1
    0x1819: v1819 = ISZERO v1818
    0x181a: v181a(0x188b) = CONST 
    0x181d: JUMPI v181a(0x188b), v1819

    Begin block 0x181e
    prev=[0x180d], succ=[]
    =================================
    0x181e: v181e(0x40) = CONST 
    0x1820: v1820 = MLOAD v181e(0x40)
    0x1821: v1821(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1843: MSTORE v1820, v1821(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1844: v1844(0x4) = CONST 
    0x1846: v1846 = ADD v1844(0x4), v1820
    0x1849: v1849(0x20) = CONST 
    0x184b: v184b = ADD v1849(0x20), v1846
    0x184e: v184e = SUB v184b, v1846
    0x1850: MSTORE v1846, v184e
    0x1851: v1851(0x1b) = CONST 
    0x1854: MSTORE v184b, v1851(0x1b)
    0x1855: v1855(0x20) = CONST 
    0x1857: v1857 = ADD v1855(0x20), v184b
    0x1859: v1859(0x536166654d6174683a206164646974696f6e206f766572666c6f770000000000) = CONST 
    0x187b: MSTORE v1857, v1859(0x536166654d6174683a206164646974696f6e206f766572666c6f770000000000)
    0x187d: v187d(0x20) = CONST 
    0x187f: v187f = ADD v187d(0x20), v1857
    0x1883: v1883(0x40) = CONST 
    0x1885: v1885 = MLOAD v1883(0x40)
    0x1888: v1888 = SUB v187f, v1885
    0x188a: REVERT v1885, v1888

    Begin block 0x188b
    prev=[0x180d], succ=[]
    =================================
    0x1894: RETURNPRIVATE v180darg2, v1813

}

function approve(address,uint256)() public {
    Begin block 0x19b
    prev=[], succ=[0x1a3, 0x1a7]
    =================================
    0x19c: v19c = CALLVALUE 
    0x19e: v19e = ISZERO v19c
    0x19f: v19f(0x1a7) = CONST 
    0x1a2: JUMPI v19f(0x1a7), v19e

    Begin block 0x1a3
    prev=[0x19b], succ=[]
    =================================
    0x1a3: v1a3(0x0) = CONST 
    0x1a6: REVERT v1a3(0x0), v1a3(0x0)

    Begin block 0x1a7
    prev=[0x19b], succ=[0x1ba, 0x1be]
    =================================
    0x1a9: v1a9(0x1f4) = CONST 
    0x1ac: v1ac(0x4) = CONST 
    0x1af: v1af = CALLDATASIZE 
    0x1b0: v1b0 = SUB v1af, v1ac(0x4)
    0x1b1: v1b1(0x40) = CONST 
    0x1b4: v1b4 = LT v1b0, v1b1(0x40)
    0x1b5: v1b5 = ISZERO v1b4
    0x1b6: v1b6(0x1be) = CONST 
    0x1b9: JUMPI v1b6(0x1be), v1b5

    Begin block 0x1ba
    prev=[0x1a7], succ=[]
    =================================
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: REVERT v1ba(0x0), v1ba(0x0)

    Begin block 0x1be
    prev=[0x1a7], succ=[0x861]
    =================================
    0x1c0: v1c0 = ADD v1ac(0x4), v1b0
    0x1c4: v1c4 = CALLDATALOAD v1ac(0x4)
    0x1c5: v1c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da: v1da = AND v1c5(0xffffffffffffffffffffffffffffffffffffffff), v1c4
    0x1dc: v1dc(0x20) = CONST 
    0x1de: v1de = ADD v1dc(0x20), v1ac(0x4)
    0x1e4: v1e4 = CALLDATALOAD v1de
    0x1e6: v1e6(0x20) = CONST 
    0x1e8: v1e8 = ADD v1e6(0x20), v1de
    0x1f0: v1f0(0x861) = CONST 
    0x1f3: JUMP v1f0(0x861)

    Begin block 0x861
    prev=[0x1be], succ=[0x86e]
    =================================
    0x862: v862(0x0) = CONST 
    0x864: v864(0x86e) = CONST 
    0x867: v867 = CALLER 
    0x86a: v86a(0x12f1) = CONST 
    0x86d: CALLPRIVATE v86a(0x12f1), v1e4, v1da, v867, v864(0x86e)

    Begin block 0x86e
    prev=[0x861], succ=[0x1f4]
    =================================
    0x86f: v86f(0x1) = CONST 
    0x877: JUMP v1a9(0x1f4)

    Begin block 0x1f4
    prev=[0x86e], succ=[]
    =================================
    0x1f5: v1f5(0x40) = CONST 
    0x1f7: v1f7 = MLOAD v1f5(0x40)
    0x1fa: v1fa = ISZERO v86f(0x1)
    0x1fb: v1fb = ISZERO v1fa
    0x1fc: v1fc = ISZERO v1fb
    0x1fd: v1fd = ISZERO v1fc
    0x1ff: MSTORE v1f7, v1fd
    0x200: v200(0x20) = CONST 
    0x202: v202 = ADD v200(0x20), v1f7
    0x206: v206(0x40) = CONST 
    0x208: v208 = MLOAD v206(0x40)
    0x20b: v20b = SUB v202, v208
    0x20d: RETURN v208, v20b

}

function totalSupply()() public {
    Begin block 0x20e
    prev=[], succ=[0x216, 0x21a]
    =================================
    0x20f: v20f = CALLVALUE 
    0x211: v211 = ISZERO v20f
    0x212: v212(0x21a) = CONST 
    0x215: JUMPI v212(0x21a), v211

    Begin block 0x216
    prev=[0x20e], succ=[]
    =================================
    0x216: v216(0x0) = CONST 
    0x219: REVERT v216(0x0), v216(0x0)

    Begin block 0x21a
    prev=[0x20e], succ=[0x223]
    =================================
    0x21c: v21c(0x223) = CONST 
    0x21f: v21f(0x878) = CONST 
    0x222: v222_0 = CALLPRIVATE v21f(0x878), v21c(0x223)

    Begin block 0x223
    prev=[0x21a], succ=[]
    =================================
    0x224: v224(0x40) = CONST 
    0x226: v226 = MLOAD v224(0x40)
    0x22a: MSTORE v226, v222_0
    0x22b: v22b(0x20) = CONST 
    0x22d: v22d = ADD v22b(0x20), v226
    0x231: v231(0x40) = CONST 
    0x233: v233 = MLOAD v231(0x40)
    0x236: v236 = SUB v22d, v233
    0x238: RETURN v233, v236

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x239
    prev=[], succ=[0x241, 0x245]
    =================================
    0x23a: v23a = CALLVALUE 
    0x23c: v23c = ISZERO v23a
    0x23d: v23d(0x245) = CONST 
    0x240: JUMPI v23d(0x245), v23c

    Begin block 0x241
    prev=[0x239], succ=[]
    =================================
    0x241: v241(0x0) = CONST 
    0x244: REVERT v241(0x0), v241(0x0)

    Begin block 0x245
    prev=[0x239], succ=[0x258, 0x25c]
    =================================
    0x247: v247(0x2b2) = CONST 
    0x24a: v24a(0x4) = CONST 
    0x24d: v24d = CALLDATASIZE 
    0x24e: v24e = SUB v24d, v24a(0x4)
    0x24f: v24f(0x60) = CONST 
    0x252: v252 = LT v24e, v24f(0x60)
    0x253: v253 = ISZERO v252
    0x254: v254(0x25c) = CONST 
    0x257: JUMPI v254(0x25c), v253

    Begin block 0x258
    prev=[0x245], succ=[]
    =================================
    0x258: v258(0x0) = CONST 
    0x25b: REVERT v258(0x0), v258(0x0)

    Begin block 0x25c
    prev=[0x245], succ=[0x882]
    =================================
    0x25e: v25e = ADD v24a(0x4), v24e
    0x262: v262 = CALLDATALOAD v24a(0x4)
    0x263: v263(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x278: v278 = AND v263(0xffffffffffffffffffffffffffffffffffffffff), v262
    0x27a: v27a(0x20) = CONST 
    0x27c: v27c = ADD v27a(0x20), v24a(0x4)
    0x282: v282 = CALLDATALOAD v27c
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298: v298 = AND v283(0xffffffffffffffffffffffffffffffffffffffff), v282
    0x29a: v29a(0x20) = CONST 
    0x29c: v29c = ADD v29a(0x20), v27c
    0x2a2: v2a2 = CALLDATALOAD v29c
    0x2a4: v2a4(0x20) = CONST 
    0x2a6: v2a6 = ADD v2a4(0x20), v29c
    0x2ae: v2ae(0x882) = CONST 
    0x2b1: JUMP v2ae(0x882)

    Begin block 0x882
    prev=[0x25c], succ=[0x88f]
    =================================
    0x883: v883(0x0) = CONST 
    0x885: v885(0x88f) = CONST 
    0x88b: v88b(0x14e8) = CONST 
    0x88e: CALLPRIVATE v88b(0x14e8), v2a2, v298, v278, v885(0x88f)

    Begin block 0x88f
    prev=[0x882], succ=[0x923]
    =================================
    0x890: v890(0x928) = CONST 
    0x894: v894 = CALLER 
    0x895: v895(0x923) = CONST 
    0x899: v899(0x1) = CONST 
    0x89b: v89b(0x0) = CONST 
    0x89e: v89e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b3: v8b3 = AND v89e(0xffffffffffffffffffffffffffffffffffffffff), v278
    0x8b4: v8b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c9: v8c9 = AND v8b4(0xffffffffffffffffffffffffffffffffffffffff), v8b3
    0x8cb: MSTORE v89b(0x0), v8c9
    0x8cc: v8cc(0x20) = CONST 
    0x8ce: v8ce(0x20) = ADD v8cc(0x20), v89b(0x0)
    0x8d1: MSTORE v8ce(0x20), v899(0x1)
    0x8d2: v8d2(0x20) = CONST 
    0x8d4: v8d4(0x40) = ADD v8d2(0x20), v8ce(0x20)
    0x8d5: v8d5(0x0) = CONST 
    0x8d7: v8d7 = SHA3 v8d5(0x0), v8d4(0x40)
    0x8d8: v8d8(0x0) = CONST 
    0x8da: v8da = CALLER 
    0x8db: v8db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f0: v8f0 = AND v8db(0xffffffffffffffffffffffffffffffffffffffff), v8da
    0x8f1: v8f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x906: v906 = AND v8f1(0xffffffffffffffffffffffffffffffffffffffff), v8f0
    0x908: MSTORE v8d8(0x0), v906
    0x909: v909(0x20) = CONST 
    0x90b: v90b(0x20) = ADD v909(0x20), v8d8(0x0)
    0x90e: MSTORE v90b(0x20), v8d7
    0x90f: v90f(0x20) = CONST 
    0x911: v911(0x40) = ADD v90f(0x20), v90b(0x20)
    0x912: v912(0x0) = CONST 
    0x914: v914 = SHA3 v912(0x0), v911(0x40)
    0x915: v915 = SLOAD v914
    0x916: v916(0x1784) = CONST 
    0x91c: v91c(0xffffffff) = CONST 
    0x921: v921(0x1784) = AND v91c(0xffffffff), v916(0x1784)
    0x922: v922_0 = CALLPRIVATE v921(0x1784), v2a2, v915, v895(0x923)

    Begin block 0x923
    prev=[0x88f], succ=[0x928]
    =================================
    0x924: v924(0x12f1) = CONST 
    0x927: CALLPRIVATE v924(0x12f1), v922_0, v894, v278, v890(0x928)

    Begin block 0x928
    prev=[0x923], succ=[0x2b2]
    =================================
    0x929: v929(0x1) = CONST 
    0x932: JUMP v247(0x2b2)

    Begin block 0x2b2
    prev=[0x928], succ=[]
    =================================
    0x2b3: v2b3(0x40) = CONST 
    0x2b5: v2b5 = MLOAD v2b3(0x40)
    0x2b8: v2b8 = ISZERO v929(0x1)
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba = ISZERO v2b9
    0x2bb: v2bb = ISZERO v2ba
    0x2bd: MSTORE v2b5, v2bb
    0x2be: v2be(0x20) = CONST 
    0x2c0: v2c0 = ADD v2be(0x20), v2b5
    0x2c4: v2c4(0x40) = CONST 
    0x2c6: v2c6 = MLOAD v2c4(0x40)
    0x2c9: v2c9 = SUB v2c0, v2c6
    0x2cb: RETURN v2c6, v2c9

}

function INITIAL_SUPPLY()() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cc], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cc], succ=[0x933]
    =================================
    0x2da: v2da(0x2e1) = CONST 
    0x2dd: v2dd(0x933) = CONST 
    0x2e0: JUMP v2dd(0x933)

    Begin block 0x933
    prev=[0x2d8], succ=[0x2e1]
    =================================
    0x934: v934(0x2) = CONST 
    0x936: v936(0x16) = CONST 
    0x938: v938(0xa) = CONST 
    0x93a: v93a(0x21e19e0c9bab2400000) = EXP v938(0xa), v936(0x16)
    0x93b: v93b(0x43c33c1937564800000) = MUL v93a(0x21e19e0c9bab2400000), v934(0x2)
    0x93d: JUMP v2da(0x2e1)

    Begin block 0x2e1
    prev=[0x933], succ=[]
    =================================
    0x2e2: v2e2(0x40) = CONST 
    0x2e4: v2e4 = MLOAD v2e2(0x40)
    0x2e8: MSTORE v2e4, v93b(0x43c33c1937564800000)
    0x2e9: v2e9(0x20) = CONST 
    0x2eb: v2eb = ADD v2e9(0x20), v2e4
    0x2ef: v2ef(0x40) = CONST 
    0x2f1: v2f1 = MLOAD v2ef(0x40)
    0x2f4: v2f4 = SUB v2eb, v2f1
    0x2f6: RETURN v2f1, v2f4

}

function decimals()() public {
    Begin block 0x2f7
    prev=[], succ=[0x2ff, 0x303]
    =================================
    0x2f8: v2f8 = CALLVALUE 
    0x2fa: v2fa = ISZERO v2f8
    0x2fb: v2fb(0x303) = CONST 
    0x2fe: JUMPI v2fb(0x303), v2fa

    Begin block 0x2ff
    prev=[0x2f7], succ=[]
    =================================
    0x2ff: v2ff(0x0) = CONST 
    0x302: REVERT v2ff(0x0), v2ff(0x0)

    Begin block 0x303
    prev=[0x2f7], succ=[0x93e]
    =================================
    0x305: v305(0x30c) = CONST 
    0x308: v308(0x93e) = CONST 
    0x30b: JUMP v308(0x93e)

    Begin block 0x93e
    prev=[0x303], succ=[0x30c]
    =================================
    0x93f: v93f(0x0) = CONST 
    0x941: v941(0x5) = CONST 
    0x943: v943(0x0) = CONST 
    0x946: v946 = SLOAD v941(0x5)
    0x948: v948(0x100) = CONST 
    0x94b: v94b(0x1) = EXP v948(0x100), v943(0x0)
    0x94d: v94d = DIV v946, v94b(0x1)
    0x94e: v94e(0xff) = CONST 
    0x950: v950 = AND v94e(0xff), v94d
    0x954: JUMP v305(0x30c)

    Begin block 0x30c
    prev=[0x93e], succ=[]
    =================================
    0x30d: v30d(0x40) = CONST 
    0x30f: v30f = MLOAD v30d(0x40)
    0x312: v312(0xff) = CONST 
    0x314: v314 = AND v312(0xff), v950
    0x315: v315(0xff) = CONST 
    0x317: v317 = AND v315(0xff), v314
    0x319: MSTORE v30f, v317
    0x31a: v31a(0x20) = CONST 
    0x31c: v31c = ADD v31a(0x20), v30f
    0x320: v320(0x40) = CONST 
    0x322: v322 = MLOAD v320(0x40)
    0x325: v325 = SUB v31c, v322
    0x327: RETURN v322, v325

}

function MAX_SUPPLY()() public {
    Begin block 0x328
    prev=[], succ=[0x330, 0x334]
    =================================
    0x329: v329 = CALLVALUE 
    0x32b: v32b = ISZERO v329
    0x32c: v32c(0x334) = CONST 
    0x32f: JUMPI v32c(0x334), v32b

    Begin block 0x330
    prev=[0x328], succ=[]
    =================================
    0x330: v330(0x0) = CONST 
    0x333: REVERT v330(0x0), v330(0x0)

    Begin block 0x334
    prev=[0x328], succ=[0x955]
    =================================
    0x336: v336(0x33d) = CONST 
    0x339: v339(0x955) = CONST 
    0x33c: JUMP v339(0x955)

    Begin block 0x955
    prev=[0x334], succ=[0x33d]
    =================================
    0x956: v956(0x2) = CONST 
    0x958: v958(0x1c) = CONST 
    0x95a: v95a(0xa) = CONST 
    0x95c: v95c(0x204fce5e3e25026110000000) = EXP v95a(0xa), v958(0x1c)
    0x95d: v95d(0x409f9cbc7c4a04c220000000) = MUL v95c(0x204fce5e3e25026110000000), v956(0x2)
    0x95f: JUMP v336(0x33d)

    Begin block 0x33d
    prev=[0x955], succ=[]
    =================================
    0x33e: v33e(0x40) = CONST 
    0x340: v340 = MLOAD v33e(0x40)
    0x344: MSTORE v340, v95d(0x409f9cbc7c4a04c220000000)
    0x345: v345(0x20) = CONST 
    0x347: v347 = ADD v345(0x20), v340
    0x34b: v34b(0x40) = CONST 
    0x34d: v34d = MLOAD v34b(0x40)
    0x350: v350 = SUB v347, v34d
    0x352: RETURN v34d, v350

}

function increaseAllowance(address,uint256)() public {
    Begin block 0x353
    prev=[], succ=[0x35b, 0x35f]
    =================================
    0x354: v354 = CALLVALUE 
    0x356: v356 = ISZERO v354
    0x357: v357(0x35f) = CONST 
    0x35a: JUMPI v357(0x35f), v356

    Begin block 0x35b
    prev=[0x353], succ=[]
    =================================
    0x35b: v35b(0x0) = CONST 
    0x35e: REVERT v35b(0x0), v35b(0x0)

    Begin block 0x35f
    prev=[0x353], succ=[0x372, 0x376]
    =================================
    0x361: v361(0x3ac) = CONST 
    0x364: v364(0x4) = CONST 
    0x367: v367 = CALLDATASIZE 
    0x368: v368 = SUB v367, v364(0x4)
    0x369: v369(0x40) = CONST 
    0x36c: v36c = LT v368, v369(0x40)
    0x36d: v36d = ISZERO v36c
    0x36e: v36e(0x376) = CONST 
    0x371: JUMPI v36e(0x376), v36d

    Begin block 0x372
    prev=[0x35f], succ=[]
    =================================
    0x372: v372(0x0) = CONST 
    0x375: REVERT v372(0x0), v372(0x0)

    Begin block 0x376
    prev=[0x35f], succ=[0x960]
    =================================
    0x378: v378 = ADD v364(0x4), v368
    0x37c: v37c = CALLDATALOAD v364(0x4)
    0x37d: v37d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x392: v392 = AND v37d(0xffffffffffffffffffffffffffffffffffffffff), v37c
    0x394: v394(0x20) = CONST 
    0x396: v396 = ADD v394(0x20), v364(0x4)
    0x39c: v39c = CALLDATALOAD v396
    0x39e: v39e(0x20) = CONST 
    0x3a0: v3a0 = ADD v39e(0x20), v396
    0x3a8: v3a8(0x960) = CONST 
    0x3ab: JUMP v3a8(0x960)

    Begin block 0x960
    prev=[0x376], succ=[0x9f6]
    =================================
    0x961: v961(0x0) = CONST 
    0x963: v963(0x9fb) = CONST 
    0x966: v966 = CALLER 
    0x968: v968(0x9f6) = CONST 
    0x96c: v96c(0x1) = CONST 
    0x96e: v96e(0x0) = CONST 
    0x970: v970 = CALLER 
    0x971: v971(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x986: v986 = AND v971(0xffffffffffffffffffffffffffffffffffffffff), v970
    0x987: v987(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99c: v99c = AND v987(0xffffffffffffffffffffffffffffffffffffffff), v986
    0x99e: MSTORE v96e(0x0), v99c
    0x99f: v99f(0x20) = CONST 
    0x9a1: v9a1(0x20) = ADD v99f(0x20), v96e(0x0)
    0x9a4: MSTORE v9a1(0x20), v96c(0x1)
    0x9a5: v9a5(0x20) = CONST 
    0x9a7: v9a7(0x40) = ADD v9a5(0x20), v9a1(0x20)
    0x9a8: v9a8(0x0) = CONST 
    0x9aa: v9aa = SHA3 v9a8(0x0), v9a7(0x40)
    0x9ab: v9ab(0x0) = CONST 
    0x9ae: v9ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c3: v9c3 = AND v9ae(0xffffffffffffffffffffffffffffffffffffffff), v392
    0x9c4: v9c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d9: v9d9 = AND v9c4(0xffffffffffffffffffffffffffffffffffffffff), v9c3
    0x9db: MSTORE v9ab(0x0), v9d9
    0x9dc: v9dc(0x20) = CONST 
    0x9de: v9de(0x20) = ADD v9dc(0x20), v9ab(0x0)
    0x9e1: MSTORE v9de(0x20), v9aa
    0x9e2: v9e2(0x20) = CONST 
    0x9e4: v9e4(0x40) = ADD v9e2(0x20), v9de(0x20)
    0x9e5: v9e5(0x0) = CONST 
    0x9e7: v9e7 = SHA3 v9e5(0x0), v9e4(0x40)
    0x9e8: v9e8 = SLOAD v9e7
    0x9e9: v9e9(0x180d) = CONST 
    0x9ef: v9ef(0xffffffff) = CONST 
    0x9f4: v9f4(0x180d) = AND v9ef(0xffffffff), v9e9(0x180d)
    0x9f5: v9f5_0 = CALLPRIVATE v9f4(0x180d), v39c, v9e8, v968(0x9f6)

    Begin block 0x9f6
    prev=[0x960], succ=[0x9fb]
    =================================
    0x9f7: v9f7(0x12f1) = CONST 
    0x9fa: CALLPRIVATE v9f7(0x12f1), v9f5_0, v392, v966, v963(0x9fb)

    Begin block 0x9fb
    prev=[0x9f6], succ=[0x3ac]
    =================================
    0x9fc: v9fc(0x1) = CONST 
    0xa04: JUMP v361(0x3ac)

    Begin block 0x3ac
    prev=[0x9fb], succ=[]
    =================================
    0x3ad: v3ad(0x40) = CONST 
    0x3af: v3af = MLOAD v3ad(0x40)
    0x3b2: v3b2 = ISZERO v9fc(0x1)
    0x3b3: v3b3 = ISZERO v3b2
    0x3b4: v3b4 = ISZERO v3b3
    0x3b5: v3b5 = ISZERO v3b4
    0x3b7: MSTORE v3af, v3b5
    0x3b8: v3b8(0x20) = CONST 
    0x3ba: v3ba = ADD v3b8(0x20), v3af
    0x3be: v3be(0x40) = CONST 
    0x3c0: v3c0 = MLOAD v3be(0x40)
    0x3c3: v3c3 = SUB v3ba, v3c0
    0x3c5: RETURN v3c0, v3c3

}

function withdrawETH(address,uint256)() public {
    Begin block 0x3c6
    prev=[], succ=[0x3ce, 0x3d2]
    =================================
    0x3c7: v3c7 = CALLVALUE 
    0x3c9: v3c9 = ISZERO v3c7
    0x3ca: v3ca(0x3d2) = CONST 
    0x3cd: JUMPI v3ca(0x3d2), v3c9

    Begin block 0x3ce
    prev=[0x3c6], succ=[]
    =================================
    0x3ce: v3ce(0x0) = CONST 
    0x3d1: REVERT v3ce(0x0), v3ce(0x0)

    Begin block 0x3d2
    prev=[0x3c6], succ=[0x3e5, 0x3e9]
    =================================
    0x3d4: v3d4(0x41f) = CONST 
    0x3d7: v3d7(0x4) = CONST 
    0x3da: v3da = CALLDATASIZE 
    0x3db: v3db = SUB v3da, v3d7(0x4)
    0x3dc: v3dc(0x40) = CONST 
    0x3df: v3df = LT v3db, v3dc(0x40)
    0x3e0: v3e0 = ISZERO v3df
    0x3e1: v3e1(0x3e9) = CONST 
    0x3e4: JUMPI v3e1(0x3e9), v3e0

    Begin block 0x3e5
    prev=[0x3d2], succ=[]
    =================================
    0x3e5: v3e5(0x0) = CONST 
    0x3e8: REVERT v3e5(0x0), v3e5(0x0)

    Begin block 0x3e9
    prev=[0x3d2], succ=[0x41f]
    =================================
    0x3eb: v3eb = ADD v3d7(0x4), v3db
    0x3ef: v3ef = CALLDATALOAD v3d7(0x4)
    0x3f0: v3f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x405: v405 = AND v3f0(0xffffffffffffffffffffffffffffffffffffffff), v3ef
    0x407: v407(0x20) = CONST 
    0x409: v409 = ADD v407(0x20), v3d7(0x4)
    0x40f: v40f = CALLDATALOAD v409
    0x411: v411(0x20) = CONST 
    0x413: v413 = ADD v411(0x20), v409
    0x41b: v41b(0xa05) = CONST 
    0x41e: CALLPRIVATE v41b(0xa05), v40f, v405, v3d4(0x41f)

    Begin block 0x41f
    prev=[0x3e9], succ=[]
    =================================
    0x420: STOP 

}

function mintNew(uint256)() public {
    Begin block 0x421
    prev=[], succ=[0x429, 0x42d]
    =================================
    0x422: v422 = CALLVALUE 
    0x424: v424 = ISZERO v422
    0x425: v425(0x42d) = CONST 
    0x428: JUMPI v425(0x42d), v424

    Begin block 0x429
    prev=[0x421], succ=[]
    =================================
    0x429: v429(0x0) = CONST 
    0x42c: REVERT v429(0x0), v429(0x0)

    Begin block 0x42d
    prev=[0x421], succ=[0x440, 0x444]
    =================================
    0x42f: v42f(0x45a) = CONST 
    0x432: v432(0x4) = CONST 
    0x435: v435 = CALLDATASIZE 
    0x436: v436 = SUB v435, v432(0x4)
    0x437: v437(0x20) = CONST 
    0x43a: v43a = LT v436, v437(0x20)
    0x43b: v43b = ISZERO v43a
    0x43c: v43c(0x444) = CONST 
    0x43f: JUMPI v43c(0x444), v43b

    Begin block 0x440
    prev=[0x42d], succ=[]
    =================================
    0x440: v440(0x0) = CONST 
    0x443: REVERT v440(0x0), v440(0x0)

    Begin block 0x444
    prev=[0x42d], succ=[0x45a]
    =================================
    0x446: v446 = ADD v432(0x4), v436
    0x44a: v44a = CALLDATALOAD v432(0x4)
    0x44c: v44c(0x20) = CONST 
    0x44e: v44e = ADD v44c(0x20), v432(0x4)
    0x456: v456(0xc26) = CONST 
    0x459: CALLPRIVATE v456(0xc26), v44a, v42f(0x45a)

    Begin block 0x45a
    prev=[0x444], succ=[]
    =================================
    0x45b: STOP 

}

function balanceOf(address)() public {
    Begin block 0x45c
    prev=[], succ=[0x464, 0x468]
    =================================
    0x45d: v45d = CALLVALUE 
    0x45f: v45f = ISZERO v45d
    0x460: v460(0x468) = CONST 
    0x463: JUMPI v460(0x468), v45f

    Begin block 0x464
    prev=[0x45c], succ=[]
    =================================
    0x464: v464(0x0) = CONST 
    0x467: REVERT v464(0x0), v464(0x0)

    Begin block 0x468
    prev=[0x45c], succ=[0x47b, 0x47f]
    =================================
    0x46a: v46a(0x4ab) = CONST 
    0x46d: v46d(0x4) = CONST 
    0x470: v470 = CALLDATASIZE 
    0x471: v471 = SUB v470, v46d(0x4)
    0x472: v472(0x20) = CONST 
    0x475: v475 = LT v471, v472(0x20)
    0x476: v476 = ISZERO v475
    0x477: v477(0x47f) = CONST 
    0x47a: JUMPI v477(0x47f), v476

    Begin block 0x47b
    prev=[0x468], succ=[]
    =================================
    0x47b: v47b(0x0) = CONST 
    0x47e: REVERT v47b(0x0), v47b(0x0)

    Begin block 0x47f
    prev=[0x468], succ=[0x4ab]
    =================================
    0x481: v481 = ADD v46d(0x4), v471
    0x485: v485 = CALLDATALOAD v46d(0x4)
    0x486: v486(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49b: v49b = AND v486(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x49d: v49d(0x20) = CONST 
    0x49f: v49f = ADD v49d(0x20), v46d(0x4)
    0x4a7: v4a7(0xd8c) = CONST 
    0x4aa: v4aa_0 = CALLPRIVATE v4a7(0xd8c), v49b, v46a(0x4ab)

    Begin block 0x4ab
    prev=[0x47f], succ=[]
    =================================
    0x4ac: v4ac(0x40) = CONST 
    0x4ae: v4ae = MLOAD v4ac(0x40)
    0x4b2: MSTORE v4ae, v4aa_0
    0x4b3: v4b3(0x20) = CONST 
    0x4b5: v4b5 = ADD v4b3(0x20), v4ae
    0x4b9: v4b9(0x40) = CONST 
    0x4bb: v4bb = MLOAD v4b9(0x40)
    0x4be: v4be = SUB v4b5, v4bb
    0x4c0: RETURN v4bb, v4be

}

function owner()() public {
    Begin block 0x4c1
    prev=[], succ=[0x4c9, 0x4cd]
    =================================
    0x4c2: v4c2 = CALLVALUE 
    0x4c4: v4c4 = ISZERO v4c2
    0x4c5: v4c5(0x4cd) = CONST 
    0x4c8: JUMPI v4c5(0x4cd), v4c4

    Begin block 0x4c9
    prev=[0x4c1], succ=[]
    =================================
    0x4c9: v4c9(0x0) = CONST 
    0x4cc: REVERT v4c9(0x0), v4c9(0x0)

    Begin block 0x4cd
    prev=[0x4c1], succ=[0xdd4]
    =================================
    0x4cf: v4cf(0x4d6) = CONST 
    0x4d2: v4d2(0xdd4) = CONST 
    0x4d5: JUMP v4d2(0xdd4)

    Begin block 0xdd4
    prev=[0x4cd], succ=[0x4d6]
    =================================
    0xdd5: vdd5(0x5) = CONST 
    0xdd7: vdd7(0x1) = CONST 
    0xdda: vdda = SLOAD vdd5(0x5)
    0xddc: vddc(0x100) = CONST 
    0xddf: vddf(0x100) = EXP vddc(0x100), vdd7(0x1)
    0xde1: vde1 = DIV vdda, vddf(0x100)
    0xde2: vde2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf7: vdf7 = AND vde2(0xffffffffffffffffffffffffffffffffffffffff), vde1
    0xdf9: JUMP v4cf(0x4d6)

    Begin block 0x4d6
    prev=[0xdd4], succ=[]
    =================================
    0x4d7: v4d7(0x40) = CONST 
    0x4d9: v4d9 = MLOAD v4d7(0x40)
    0x4dc: v4dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f1: v4f1 = AND v4dc(0xffffffffffffffffffffffffffffffffffffffff), vdf7
    0x4f2: v4f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x507: v507 = AND v4f2(0xffffffffffffffffffffffffffffffffffffffff), v4f1
    0x509: MSTORE v4d9, v507
    0x50a: v50a(0x20) = CONST 
    0x50c: v50c = ADD v50a(0x20), v4d9
    0x510: v510(0x40) = CONST 
    0x512: v512 = MLOAD v510(0x40)
    0x515: v515 = SUB v50c, v512
    0x517: RETURN v512, v515

}

function symbol()() public {
    Begin block 0x518
    prev=[], succ=[0x520, 0x524]
    =================================
    0x519: v519 = CALLVALUE 
    0x51b: v51b = ISZERO v519
    0x51c: v51c(0x524) = CONST 
    0x51f: JUMPI v51c(0x524), v51b

    Begin block 0x520
    prev=[0x518], succ=[]
    =================================
    0x520: v520(0x0) = CONST 
    0x523: REVERT v520(0x0), v520(0x0)

    Begin block 0x524
    prev=[0x518], succ=[0x52d]
    =================================
    0x526: v526(0x52d) = CONST 
    0x529: v529(0xdfa) = CONST 
    0x52c: v52c_0 = CALLPRIVATE v529(0xdfa), v526(0x52d)

    Begin block 0x52d
    prev=[0x524], succ=[0x552]
    =================================
    0x52e: v52e(0x40) = CONST 
    0x530: v530 = MLOAD v52e(0x40)
    0x533: v533(0x20) = CONST 
    0x535: v535 = ADD v533(0x20), v530
    0x538: v538 = SUB v535, v530
    0x53a: MSTORE v530, v538
    0x53e: v53e = MLOAD v52c_0
    0x540: MSTORE v535, v53e
    0x541: v541(0x20) = CONST 
    0x543: v543 = ADD v541(0x20), v535
    0x547: v547 = MLOAD v52c_0
    0x549: v549(0x20) = CONST 
    0x54b: v54b = ADD v549(0x20), v52c_0
    0x550: v550(0x0) = CONST 
    0x4a70: v4a70(0x552) = CONST 
    0x4a90: JUMP v4a70(0x552)

    Begin block 0x552
    prev=[0x52d, 0x55b], succ=[0x55b, 0x56d]
    =================================
    0x552_0x0: v552_0 = PHI v550(0x0), v566
    0x555: v555 = LT v552_0, v547
    0x556: v556 = ISZERO v555
    0x557: v557(0x56d) = CONST 
    0x55a: JUMPI v557(0x56d), v556

    Begin block 0x55b
    prev=[0x552], succ=[0x552]
    =================================
    0x55b_0x0: v55b_0 = PHI v550(0x0), v566
    0x55d: v55d = ADD v54b, v55b_0
    0x55e: v55e = MLOAD v55d
    0x561: v561 = ADD v543, v55b_0
    0x562: MSTORE v561, v55e
    0x563: v563(0x20) = CONST 
    0x566: v566 = ADD v55b_0, v563(0x20)
    0x569: v569(0x552) = CONST 
    0x56c: JUMP v569(0x552)

    Begin block 0x56d
    prev=[0x552], succ=[0x581, 0x59a]
    =================================
    0x576: v576 = ADD v547, v543
    0x578: v578(0x1f) = CONST 
    0x57a: v57a = AND v578(0x1f), v547
    0x57c: v57c = ISZERO v57a
    0x57d: v57d(0x59a) = CONST 
    0x580: JUMPI v57d(0x59a), v57c

    Begin block 0x581
    prev=[0x56d], succ=[0x59a]
    =================================
    0x583: v583 = SUB v576, v57a
    0x585: v585 = MLOAD v583
    0x586: v586(0x1) = CONST 
    0x589: v589(0x20) = CONST 
    0x58b: v58b = SUB v589(0x20), v57a
    0x58c: v58c(0x100) = CONST 
    0x58f: v58f = EXP v58c(0x100), v58b
    0x590: v590 = SUB v58f, v586(0x1)
    0x591: v591 = NOT v590
    0x592: v592 = AND v591, v585
    0x594: MSTORE v583, v592
    0x595: v595(0x20) = CONST 
    0x597: v597 = ADD v595(0x20), v583
    0x5470: v5470(0x59a) = CONST 
    0x5490: JUMP v5470(0x59a)

    Begin block 0x59a
    prev=[0x56d, 0x581], succ=[]
    =================================
    0x59a_0x1: v59a_1 = PHI v576, v597
    0x5a0: v5a0(0x40) = CONST 
    0x5a2: v5a2 = MLOAD v5a0(0x40)
    0x5a5: v5a5 = SUB v59a_1, v5a2
    0x5a7: RETURN v5a2, v5a5

}

function withdrawToken(address,uint256)() public {
    Begin block 0x5a8
    prev=[], succ=[0x5b0, 0x5b4]
    =================================
    0x5a9: v5a9 = CALLVALUE 
    0x5ab: v5ab = ISZERO v5a9
    0x5ac: v5ac(0x5b4) = CONST 
    0x5af: JUMPI v5ac(0x5b4), v5ab

    Begin block 0x5b0
    prev=[0x5a8], succ=[]
    =================================
    0x5b0: v5b0(0x0) = CONST 
    0x5b3: REVERT v5b0(0x0), v5b0(0x0)

    Begin block 0x5b4
    prev=[0x5a8], succ=[0x5c7, 0x5cb]
    =================================
    0x5b6: v5b6(0x601) = CONST 
    0x5b9: v5b9(0x4) = CONST 
    0x5bc: v5bc = CALLDATASIZE 
    0x5bd: v5bd = SUB v5bc, v5b9(0x4)
    0x5be: v5be(0x40) = CONST 
    0x5c1: v5c1 = LT v5bd, v5be(0x40)
    0x5c2: v5c2 = ISZERO v5c1
    0x5c3: v5c3(0x5cb) = CONST 
    0x5c6: JUMPI v5c3(0x5cb), v5c2

    Begin block 0x5c7
    prev=[0x5b4], succ=[]
    =================================
    0x5c7: v5c7(0x0) = CONST 
    0x5ca: REVERT v5c7(0x0), v5c7(0x0)

    Begin block 0x5cb
    prev=[0x5b4], succ=[0x601]
    =================================
    0x5cd: v5cd = ADD v5b9(0x4), v5bd
    0x5d1: v5d1 = CALLDATALOAD v5b9(0x4)
    0x5d2: v5d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e7: v5e7 = AND v5d2(0xffffffffffffffffffffffffffffffffffffffff), v5d1
    0x5e9: v5e9(0x20) = CONST 
    0x5eb: v5eb = ADD v5e9(0x20), v5b9(0x4)
    0x5f1: v5f1 = CALLDATALOAD v5eb
    0x5f3: v5f3(0x20) = CONST 
    0x5f5: v5f5 = ADD v5f3(0x20), v5eb
    0x5fd: v5fd(0xe9c) = CONST 
    0x600: CALLPRIVATE v5fd(0xe9c), v5f1, v5e7, v5b6(0x601)

    Begin block 0x601
    prev=[0x5cb], succ=[]
    =================================
    0x602: STOP 

}

function decreaseAllowance(address,uint256)() public {
    Begin block 0x603
    prev=[], succ=[0x60b, 0x60f]
    =================================
    0x604: v604 = CALLVALUE 
    0x606: v606 = ISZERO v604
    0x607: v607(0x60f) = CONST 
    0x60a: JUMPI v607(0x60f), v606

    Begin block 0x60b
    prev=[0x603], succ=[]
    =================================
    0x60b: v60b(0x0) = CONST 
    0x60e: REVERT v60b(0x0), v60b(0x0)

    Begin block 0x60f
    prev=[0x603], succ=[0x622, 0x626]
    =================================
    0x611: v611(0x65c) = CONST 
    0x614: v614(0x4) = CONST 
    0x617: v617 = CALLDATASIZE 
    0x618: v618 = SUB v617, v614(0x4)
    0x619: v619(0x40) = CONST 
    0x61c: v61c = LT v618, v619(0x40)
    0x61d: v61d = ISZERO v61c
    0x61e: v61e(0x626) = CONST 
    0x621: JUMPI v61e(0x626), v61d

    Begin block 0x622
    prev=[0x60f], succ=[]
    =================================
    0x622: v622(0x0) = CONST 
    0x625: REVERT v622(0x0), v622(0x0)

    Begin block 0x626
    prev=[0x60f], succ=[0x1072]
    =================================
    0x628: v628 = ADD v614(0x4), v618
    0x62c: v62c = CALLDATALOAD v614(0x4)
    0x62d: v62d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x642: v642 = AND v62d(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x644: v644(0x20) = CONST 
    0x646: v646 = ADD v644(0x20), v614(0x4)
    0x64c: v64c = CALLDATALOAD v646
    0x64e: v64e(0x20) = CONST 
    0x650: v650 = ADD v64e(0x20), v646
    0x658: v658(0x1072) = CONST 
    0x65b: JUMP v658(0x1072)

    Begin block 0x1072
    prev=[0x626], succ=[0x1108]
    =================================
    0x1073: v1073(0x0) = CONST 
    0x1075: v1075(0x110d) = CONST 
    0x1078: v1078 = CALLER 
    0x107a: v107a(0x1108) = CONST 
    0x107e: v107e(0x1) = CONST 
    0x1080: v1080(0x0) = CONST 
    0x1082: v1082 = CALLER 
    0x1083: v1083(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1098: v1098 = AND v1083(0xffffffffffffffffffffffffffffffffffffffff), v1082
    0x1099: v1099(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ae: v10ae = AND v1099(0xffffffffffffffffffffffffffffffffffffffff), v1098
    0x10b0: MSTORE v1080(0x0), v10ae
    0x10b1: v10b1(0x20) = CONST 
    0x10b3: v10b3(0x20) = ADD v10b1(0x20), v1080(0x0)
    0x10b6: MSTORE v10b3(0x20), v107e(0x1)
    0x10b7: v10b7(0x20) = CONST 
    0x10b9: v10b9(0x40) = ADD v10b7(0x20), v10b3(0x20)
    0x10ba: v10ba(0x0) = CONST 
    0x10bc: v10bc = SHA3 v10ba(0x0), v10b9(0x40)
    0x10bd: v10bd(0x0) = CONST 
    0x10c0: v10c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d5: v10d5 = AND v10c0(0xffffffffffffffffffffffffffffffffffffffff), v642
    0x10d6: v10d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10eb: v10eb = AND v10d6(0xffffffffffffffffffffffffffffffffffffffff), v10d5
    0x10ed: MSTORE v10bd(0x0), v10eb
    0x10ee: v10ee(0x20) = CONST 
    0x10f0: v10f0(0x20) = ADD v10ee(0x20), v10bd(0x0)
    0x10f3: MSTORE v10f0(0x20), v10bc
    0x10f4: v10f4(0x20) = CONST 
    0x10f6: v10f6(0x40) = ADD v10f4(0x20), v10f0(0x20)
    0x10f7: v10f7(0x0) = CONST 
    0x10f9: v10f9 = SHA3 v10f7(0x0), v10f6(0x40)
    0x10fa: v10fa = SLOAD v10f9
    0x10fb: v10fb(0x1784) = CONST 
    0x1101: v1101(0xffffffff) = CONST 
    0x1106: v1106(0x1784) = AND v1101(0xffffffff), v10fb(0x1784)
    0x1107: v1107_0 = CALLPRIVATE v1106(0x1784), v64c, v10fa, v107a(0x1108)

    Begin block 0x1108
    prev=[0x1072], succ=[0x110d]
    =================================
    0x1109: v1109(0x12f1) = CONST 
    0x110c: CALLPRIVATE v1109(0x12f1), v1107_0, v642, v1078, v1075(0x110d)

    Begin block 0x110d
    prev=[0x1108], succ=[0x65c]
    =================================
    0x110e: v110e(0x1) = CONST 
    0x1116: JUMP v611(0x65c)

    Begin block 0x65c
    prev=[0x110d], succ=[]
    =================================
    0x65d: v65d(0x40) = CONST 
    0x65f: v65f = MLOAD v65d(0x40)
    0x662: v662 = ISZERO v110e(0x1)
    0x663: v663 = ISZERO v662
    0x664: v664 = ISZERO v663
    0x665: v665 = ISZERO v664
    0x667: MSTORE v65f, v665
    0x668: v668(0x20) = CONST 
    0x66a: v66a = ADD v668(0x20), v65f
    0x66e: v66e(0x40) = CONST 
    0x670: v670 = MLOAD v66e(0x40)
    0x673: v673 = SUB v66a, v670
    0x675: RETURN v670, v673

}

function transfer(address,uint256)() public {
    Begin block 0x676
    prev=[], succ=[0x67e, 0x682]
    =================================
    0x677: v677 = CALLVALUE 
    0x679: v679 = ISZERO v677
    0x67a: v67a(0x682) = CONST 
    0x67d: JUMPI v67a(0x682), v679

    Begin block 0x67e
    prev=[0x676], succ=[]
    =================================
    0x67e: v67e(0x0) = CONST 
    0x681: REVERT v67e(0x0), v67e(0x0)

    Begin block 0x682
    prev=[0x676], succ=[0x695, 0x699]
    =================================
    0x684: v684(0x6cf) = CONST 
    0x687: v687(0x4) = CONST 
    0x68a: v68a = CALLDATASIZE 
    0x68b: v68b = SUB v68a, v687(0x4)
    0x68c: v68c(0x40) = CONST 
    0x68f: v68f = LT v68b, v68c(0x40)
    0x690: v690 = ISZERO v68f
    0x691: v691(0x699) = CONST 
    0x694: JUMPI v691(0x699), v690

    Begin block 0x695
    prev=[0x682], succ=[]
    =================================
    0x695: v695(0x0) = CONST 
    0x698: REVERT v695(0x0), v695(0x0)

    Begin block 0x699
    prev=[0x682], succ=[0x1117]
    =================================
    0x69b: v69b = ADD v687(0x4), v68b
    0x69f: v69f = CALLDATALOAD v687(0x4)
    0x6a0: v6a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b5: v6b5 = AND v6a0(0xffffffffffffffffffffffffffffffffffffffff), v69f
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9 = ADD v6b7(0x20), v687(0x4)
    0x6bf: v6bf = CALLDATALOAD v6b9
    0x6c1: v6c1(0x20) = CONST 
    0x6c3: v6c3 = ADD v6c1(0x20), v6b9
    0x6cb: v6cb(0x1117) = CONST 
    0x6ce: JUMP v6cb(0x1117)

    Begin block 0x1117
    prev=[0x699], succ=[0x1124]
    =================================
    0x1118: v1118(0x0) = CONST 
    0x111a: v111a(0x1124) = CONST 
    0x111d: v111d = CALLER 
    0x1120: v1120(0x14e8) = CONST 
    0x1123: CALLPRIVATE v1120(0x14e8), v6bf, v6b5, v111d, v111a(0x1124)

    Begin block 0x1124
    prev=[0x1117], succ=[0x6cf]
    =================================
    0x1125: v1125(0x1) = CONST 
    0x112d: JUMP v684(0x6cf)

    Begin block 0x6cf
    prev=[0x1124], succ=[]
    =================================
    0x6d0: v6d0(0x40) = CONST 
    0x6d2: v6d2 = MLOAD v6d0(0x40)
    0x6d5: v6d5 = ISZERO v1125(0x1)
    0x6d6: v6d6 = ISZERO v6d5
    0x6d7: v6d7 = ISZERO v6d6
    0x6d8: v6d8 = ISZERO v6d7
    0x6da: MSTORE v6d2, v6d8
    0x6db: v6db(0x20) = CONST 
    0x6dd: v6dd = ADD v6db(0x20), v6d2
    0x6e1: v6e1(0x40) = CONST 
    0x6e3: v6e3 = MLOAD v6e1(0x40)
    0x6e6: v6e6 = SUB v6dd, v6e3
    0x6e8: RETURN v6e3, v6e6

}

function allowance(address,address)() public {
    Begin block 0x6e9
    prev=[], succ=[0x6f1, 0x6f5]
    =================================
    0x6ea: v6ea = CALLVALUE 
    0x6ec: v6ec = ISZERO v6ea
    0x6ed: v6ed(0x6f5) = CONST 
    0x6f0: JUMPI v6ed(0x6f5), v6ec

    Begin block 0x6f1
    prev=[0x6e9], succ=[]
    =================================
    0x6f1: v6f1(0x0) = CONST 
    0x6f4: REVERT v6f1(0x0), v6f1(0x0)

    Begin block 0x6f5
    prev=[0x6e9], succ=[0x708, 0x70c]
    =================================
    0x6f7: v6f7(0x758) = CONST 
    0x6fa: v6fa(0x4) = CONST 
    0x6fd: v6fd = CALLDATASIZE 
    0x6fe: v6fe = SUB v6fd, v6fa(0x4)
    0x6ff: v6ff(0x40) = CONST 
    0x702: v702 = LT v6fe, v6ff(0x40)
    0x703: v703 = ISZERO v702
    0x704: v704(0x70c) = CONST 
    0x707: JUMPI v704(0x70c), v703

    Begin block 0x708
    prev=[0x6f5], succ=[]
    =================================
    0x708: v708(0x0) = CONST 
    0x70b: REVERT v708(0x0), v708(0x0)

    Begin block 0x70c
    prev=[0x6f5], succ=[0x112e]
    =================================
    0x70e: v70e = ADD v6fa(0x4), v6fe
    0x712: v712 = CALLDATALOAD v6fa(0x4)
    0x713: v713(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x728: v728 = AND v713(0xffffffffffffffffffffffffffffffffffffffff), v712
    0x72a: v72a(0x20) = CONST 
    0x72c: v72c = ADD v72a(0x20), v6fa(0x4)
    0x732: v732 = CALLDATALOAD v72c
    0x733: v733(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x748: v748 = AND v733(0xffffffffffffffffffffffffffffffffffffffff), v732
    0x74a: v74a(0x20) = CONST 
    0x74c: v74c = ADD v74a(0x20), v72c
    0x754: v754(0x112e) = CONST 
    0x757: JUMP v754(0x112e)

    Begin block 0x112e
    prev=[0x70c], succ=[0x758]
    =================================
    0x112f: v112f(0x0) = CONST 
    0x1131: v1131(0x1) = CONST 
    0x1133: v1133(0x0) = CONST 
    0x1136: v1136(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114b: v114b = AND v1136(0xffffffffffffffffffffffffffffffffffffffff), v728
    0x114c: v114c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1161: v1161 = AND v114c(0xffffffffffffffffffffffffffffffffffffffff), v114b
    0x1163: MSTORE v1133(0x0), v1161
    0x1164: v1164(0x20) = CONST 
    0x1166: v1166(0x20) = ADD v1164(0x20), v1133(0x0)
    0x1169: MSTORE v1166(0x20), v1131(0x1)
    0x116a: v116a(0x20) = CONST 
    0x116c: v116c(0x40) = ADD v116a(0x20), v1166(0x20)
    0x116d: v116d(0x0) = CONST 
    0x116f: v116f = SHA3 v116d(0x0), v116c(0x40)
    0x1170: v1170(0x0) = CONST 
    0x1173: v1173(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1188: v1188 = AND v1173(0xffffffffffffffffffffffffffffffffffffffff), v748
    0x1189: v1189(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x119e: v119e = AND v1189(0xffffffffffffffffffffffffffffffffffffffff), v1188
    0x11a0: MSTORE v1170(0x0), v119e
    0x11a1: v11a1(0x20) = CONST 
    0x11a3: v11a3(0x20) = ADD v11a1(0x20), v1170(0x0)
    0x11a6: MSTORE v11a3(0x20), v116f
    0x11a7: v11a7(0x20) = CONST 
    0x11a9: v11a9(0x40) = ADD v11a7(0x20), v11a3(0x20)
    0x11aa: v11aa(0x0) = CONST 
    0x11ac: v11ac = SHA3 v11aa(0x0), v11a9(0x40)
    0x11ad: v11ad = SLOAD v11ac
    0x11b4: JUMP v6f7(0x758)

    Begin block 0x758
    prev=[0x112e], succ=[]
    =================================
    0x759: v759(0x40) = CONST 
    0x75b: v75b = MLOAD v759(0x40)
    0x75f: MSTORE v75b, v11ad
    0x760: v760(0x20) = CONST 
    0x762: v762 = ADD v760(0x20), v75b
    0x766: v766(0x40) = CONST 
    0x768: v768 = MLOAD v766(0x40)
    0x76b: v76b = SUB v762, v768
    0x76d: RETURN v768, v76b

}

function transferOwnership(address)() public {
    Begin block 0x76e
    prev=[], succ=[0x776, 0x77a]
    =================================
    0x76f: v76f = CALLVALUE 
    0x771: v771 = ISZERO v76f
    0x772: v772(0x77a) = CONST 
    0x775: JUMPI v772(0x77a), v771

    Begin block 0x776
    prev=[0x76e], succ=[]
    =================================
    0x776: v776(0x0) = CONST 
    0x779: REVERT v776(0x0), v776(0x0)

    Begin block 0x77a
    prev=[0x76e], succ=[0x78d, 0x791]
    =================================
    0x77c: v77c(0x7bd) = CONST 
    0x77f: v77f(0x4) = CONST 
    0x782: v782 = CALLDATASIZE 
    0x783: v783 = SUB v782, v77f(0x4)
    0x784: v784(0x20) = CONST 
    0x787: v787 = LT v783, v784(0x20)
    0x788: v788 = ISZERO v787
    0x789: v789(0x791) = CONST 
    0x78c: JUMPI v789(0x791), v788

    Begin block 0x78d
    prev=[0x77a], succ=[]
    =================================
    0x78d: v78d(0x0) = CONST 
    0x790: REVERT v78d(0x0), v78d(0x0)

    Begin block 0x791
    prev=[0x77a], succ=[0x7bd]
    =================================
    0x793: v793 = ADD v77f(0x4), v783
    0x797: v797 = CALLDATALOAD v77f(0x4)
    0x798: v798(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ad: v7ad = AND v798(0xffffffffffffffffffffffffffffffffffffffff), v797
    0x7af: v7af(0x20) = CONST 
    0x7b1: v7b1 = ADD v7af(0x20), v77f(0x4)
    0x7b9: v7b9(0x11b5) = CONST 
    0x7bc: CALLPRIVATE v7b9(0x11b5), v7ad, v77c(0x7bd)

    Begin block 0x7bd
    prev=[0x791], succ=[]
    =================================
    0x7be: STOP 

}

function 0x7bf(v7bfarg0) private {
    Begin block 0x7bf
    prev=[], succ=[0x811, 0x10d40]
    =================================
    0x7c0: v7c0(0x60) = CONST 
    0x7c2: v7c2(0x3) = CONST 
    0x7c5: v7c5 = SLOAD v7c2(0x3)
    0x7c6: v7c6(0x1) = CONST 
    0x7c9: v7c9(0x1) = CONST 
    0x7cb: v7cb = AND v7c9(0x1), v7c5
    0x7cc: v7cc = ISZERO v7cb
    0x7cd: v7cd(0x100) = CONST 
    0x7d0: v7d0 = MUL v7cd(0x100), v7cc
    0x7d1: v7d1 = SUB v7d0, v7c6(0x1)
    0x7d2: v7d2 = AND v7d1, v7c5
    0x7d3: v7d3(0x2) = CONST 
    0x7d6: v7d6 = DIV v7d2, v7d3(0x2)
    0x7d8: v7d8(0x1f) = CONST 
    0x7da: v7da = ADD v7d8(0x1f), v7d6
    0x7db: v7db(0x20) = CONST 
    0x7df: v7df = DIV v7da, v7db(0x20)
    0x7e0: v7e0 = MUL v7df, v7db(0x20)
    0x7e1: v7e1(0x20) = CONST 
    0x7e3: v7e3 = ADD v7e1(0x20), v7e0
    0x7e4: v7e4(0x40) = CONST 
    0x7e6: v7e6 = MLOAD v7e4(0x40)
    0x7e9: v7e9 = ADD v7e6, v7e3
    0x7ea: v7ea(0x40) = CONST 
    0x7ec: MSTORE v7ea(0x40), v7e9
    0x7f3: MSTORE v7e6, v7d6
    0x7f4: v7f4(0x20) = CONST 
    0x7f6: v7f6 = ADD v7f4(0x20), v7e6
    0x7f9: v7f9 = SLOAD v7c2(0x3)
    0x7fa: v7fa(0x1) = CONST 
    0x7fd: v7fd(0x1) = CONST 
    0x7ff: v7ff = AND v7fd(0x1), v7f9
    0x800: v800 = ISZERO v7ff
    0x801: v801(0x100) = CONST 
    0x804: v804 = MUL v801(0x100), v800
    0x805: v805 = SUB v804, v7fa(0x1)
    0x806: v806 = AND v805, v7f9
    0x807: v807(0x2) = CONST 
    0x80a: v80a = DIV v806, v807(0x2)
    0x80c: v80c = ISZERO v80a
    0x80d: v80d(0x10d40) = CONST 
    0x810: JUMPI v80d(0x10d40), v80c

    Begin block 0x811
    prev=[0x7bf], succ=[0x819, 0x82c]
    =================================
    0x812: v812(0x1f) = CONST 
    0x814: v814 = LT v812(0x1f), v80a
    0x815: v815(0x82c) = CONST 
    0x818: JUMPI v815(0x82c), v814

    Begin block 0x819
    prev=[0x811], succ=[0x10d69]
    =================================
    0x819: v819(0x100) = CONST 
    0x81e: v81e = SLOAD v7c2(0x3)
    0x81f: v81f = DIV v81e, v819(0x100)
    0x820: v820 = MUL v81f, v819(0x100)
    0x822: MSTORE v7f6, v820
    0x824: v824(0x20) = CONST 
    0x826: v826 = ADD v824(0x20), v7f6
    0x828: v828(0x10d69) = CONST 
    0x82b: JUMP v828(0x10d69)

    Begin block 0x10d69
    prev=[0x819], succ=[]
    =================================
    0x10d72: RETURNPRIVATE v7bfarg0, v7e6

    Begin block 0x82c
    prev=[0x811], succ=[0x83a]
    =================================
    0x82e: v82e = ADD v7f6, v80a
    0x831: v831(0x0) = CONST 
    0x833: MSTORE v831(0x0), v7c2(0x3)
    0x834: v834(0x20) = CONST 
    0x836: v836(0x0) = CONST 
    0x838: v838 = SHA3 v836(0x0), v834(0x20)
    0x5e70: v5e70(0x83a) = CONST 
    0x5e90: JUMP v5e70(0x83a)

    Begin block 0x83a
    prev=[0x82c, 0x83a], succ=[0x83a, 0x84e]
    =================================
    0x83a_0x0: v83a_0 = PHI v7f6, v846
    0x83a_0x1: v83a_1 = PHI v838, v842
    0x83c: v83c = SLOAD v83a_1
    0x83e: MSTORE v83a_0, v83c
    0x840: v840(0x1) = CONST 
    0x842: v842 = ADD v840(0x1), v83a_1
    0x844: v844(0x20) = CONST 
    0x846: v846 = ADD v844(0x20), v83a_0
    0x849: v849 = GT v82e, v846
    0x84a: v84a(0x83a) = CONST 
    0x84d: JUMPI v84a(0x83a), v849

    Begin block 0x84e
    prev=[0x83a], succ=[0x10e06]
    =================================
    0x850: v850 = SUB v846, v82e
    0x851: v851(0x1f) = CONST 
    0x853: v853 = AND v851(0x1f), v850
    0x855: v855 = ADD v82e, v853
    0x6870: v6870(0x10e06) = CONST 
    0x6890: JUMP v6870(0x10e06)

    Begin block 0x10e06
    prev=[0x84e], succ=[]
    =================================
    0x10e0f: RETURNPRIVATE v7bfarg0, v7e6

    Begin block 0x10d40
    prev=[0x7bf], succ=[]
    =================================
    0x10d49: RETURNPRIVATE v7bfarg0, v7e6

}

function 0x878(v878arg0) private {
    Begin block 0x878
    prev=[], succ=[]
    =================================
    0x879: v879(0x0) = CONST 
    0x87b: v87b(0x2) = CONST 
    0x87d: v87d = SLOAD v87b(0x2)
    0x881: RETURNPRIVATE v878arg0, v87d

}

function 0xa05(va05arg0, va05arg1, va05arg2) private {
    Begin block 0xa05
    prev=[], succ=[0xa5b, 0xac8]
    =================================
    0xa06: va06(0x5) = CONST 
    0xa08: va08(0x1) = CONST 
    0xa0b: va0b = SLOAD va06(0x5)
    0xa0d: va0d(0x100) = CONST 
    0xa10: va10(0x100) = EXP va0d(0x100), va08(0x1)
    0xa12: va12 = DIV va0b, va10(0x100)
    0xa13: va13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa28: va28 = AND va13(0xffffffffffffffffffffffffffffffffffffffff), va12
    0xa29: va29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3e: va3e = AND va29(0xffffffffffffffffffffffffffffffffffffffff), va28
    0xa3f: va3f = CALLER 
    0xa40: va40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa55: va55 = AND va40(0xffffffffffffffffffffffffffffffffffffffff), va3f
    0xa56: va56 = EQ va55, va3e
    0xa57: va57(0xac8) = CONST 
    0xa5a: JUMPI va57(0xac8), va56

    Begin block 0xa5b
    prev=[0xa05], succ=[]
    =================================
    0xa5b: va5b(0x40) = CONST 
    0xa5d: va5d = MLOAD va5b(0x40)
    0xa5e: va5e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xa80: MSTORE va5d, va5e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xa81: va81(0x4) = CONST 
    0xa83: va83 = ADD va81(0x4), va5d
    0xa86: va86(0x20) = CONST 
    0xa88: va88 = ADD va86(0x20), va83
    0xa8b: va8b = SUB va88, va83
    0xa8d: MSTORE va83, va8b
    0xa8e: va8e(0x13) = CONST 
    0xa91: MSTORE va88, va8e(0x13)
    0xa92: va92(0x20) = CONST 
    0xa94: va94 = ADD va92(0x20), va88
    0xa96: va96(0x434950583a204e6f7420746865206f776e657200000000000000000000000000) = CONST 
    0xab8: MSTORE va94, va96(0x434950583a204e6f7420746865206f776e657200000000000000000000000000)
    0xaba: vaba(0x20) = CONST 
    0xabc: vabc = ADD vaba(0x20), va94
    0xac0: vac0(0x40) = CONST 
    0xac2: vac2 = MLOAD vac0(0x40)
    0xac5: vac5 = SUB vabc, vac2
    0xac7: REVERT vac2, vac5

    Begin block 0xac8
    prev=[0xa05], succ=[0xae8, 0xb55]
    =================================
    0xaca: vaca = ADDRESS 
    0xacb: vacb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae0: vae0 = AND vacb(0xffffffffffffffffffffffffffffffffffffffff), vaca
    0xae1: vae1 = BALANCE vae0
    0xae2: vae2 = LT vae1, va05arg0
    0xae3: vae3 = ISZERO vae2
    0xae4: vae4(0xb55) = CONST 
    0xae7: JUMPI vae4(0xb55), vae3

    Begin block 0xae8
    prev=[0xac8], succ=[]
    =================================
    0xae8: vae8(0x40) = CONST 
    0xaea: vaea = MLOAD vae8(0x40)
    0xaeb: vaeb(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xb0d: MSTORE vaea, vaeb(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xb0e: vb0e(0x4) = CONST 
    0xb10: vb10 = ADD vb0e(0x4), vaea
    0xb13: vb13(0x20) = CONST 
    0xb15: vb15 = ADD vb13(0x20), vb10
    0xb18: vb18 = SUB vb15, vb10
    0xb1a: MSTORE vb10, vb18
    0xb1b: vb1b(0x17) = CONST 
    0xb1e: MSTORE vb15, vb1b(0x17)
    0xb1f: vb1f(0x20) = CONST 
    0xb21: vb21 = ADD vb1f(0x20), vb15
    0xb23: vb23(0x434950583a20416d6f756e74206e6f7420656e6f756768000000000000000000) = CONST 
    0xb45: MSTORE vb21, vb23(0x434950583a20416d6f756e74206e6f7420656e6f756768000000000000000000)
    0xb47: vb47(0x20) = CONST 
    0xb49: vb49 = ADD vb47(0x20), vb21
    0xb4d: vb4d(0x40) = CONST 
    0xb4f: vb4f = MLOAD vb4d(0x40)
    0xb52: vb52 = SUB vb49, vb4f
    0xb54: REVERT vb4f, vb52

    Begin block 0xb55
    prev=[0xac8], succ=[0xb8b, 0xbdb]
    =================================
    0xb56: vb56(0x0) = CONST 
    0xb58: vb58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6d: vb6d(0x0) = AND vb58(0xffffffffffffffffffffffffffffffffffffffff), vb56(0x0)
    0xb6f: vb6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb84: vb84 = AND vb6f(0xffffffffffffffffffffffffffffffffffffffff), va05arg1
    0xb85: vb85 = EQ vb84, vb6d(0x0)
    0xb86: vb86 = ISZERO vb85
    0xb87: vb87(0xbdb) = CONST 
    0xb8a: JUMPI vb87(0xbdb), vb86

    Begin block 0xb8b
    prev=[0xb55], succ=[]
    =================================
    0xb8b: vb8b(0x40) = CONST 
    0xb8d: vb8d = MLOAD vb8b(0x40)
    0xb8e: vb8e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xbb0: MSTORE vb8d, vb8e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xbb1: vbb1(0x4) = CONST 
    0xbb3: vbb3 = ADD vbb1(0x4), vb8d
    0xbb6: vbb6(0x20) = CONST 
    0xbb8: vbb8 = ADD vbb6(0x20), vbb3
    0xbbb: vbbb = SUB vbb8, vbb3
    0xbbd: MSTORE vbb3, vbbb
    0xbbe: vbbe(0x22) = CONST 
    0xbc1: MSTORE vbb8, vbbe(0x22)
    0xbc2: vbc2(0x20) = CONST 
    0xbc4: vbc4 = ADD vbc2(0x20), vbb8
    0xbc6: vbc6(0x1a96) = CONST 
    0xbc9: vbc9(0x22) = CONST 
    0xbcc: CODECOPY vbc4, vbc6(0x1a96), vbc9(0x22)
    0xbcd: vbcd(0x40) = CONST 
    0xbcf: vbcf = ADD vbcd(0x40), vbc4
    0xbd3: vbd3(0x40) = CONST 
    0xbd5: vbd5 = MLOAD vbd3(0x40)
    0xbd8: vbd8 = SUB vbcf, vbd5
    0xbda: REVERT vbd5, vbd8

    Begin block 0xbdb
    prev=[0xb55], succ=[0xc18, 0xc21]
    =================================
    0xbdd: vbdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf2: vbf2 = AND vbdd(0xffffffffffffffffffffffffffffffffffffffff), va05arg1
    0xbf3: vbf3(0x8fc) = CONST 
    0xbf9: vbf9 = ISZERO va05arg0
    0xbfa: vbfa = MUL vbf9, vbf3(0x8fc)
    0xbfc: vbfc(0x40) = CONST 
    0xbfe: vbfe = MLOAD vbfc(0x40)
    0xbff: vbff(0x0) = CONST 
    0xc01: vc01(0x40) = CONST 
    0xc03: vc03 = MLOAD vc01(0x40)
    0xc06: vc06 = SUB vbfe, vc03
    0xc0b: vc0b = CALL vbfa, vbf2, va05arg0, vc03, vc06, vc03, vbff(0x0)
    0xc11: vc11 = ISZERO vc0b
    0xc13: vc13 = ISZERO vc11
    0xc14: vc14(0xc21) = CONST 
    0xc17: JUMPI vc14(0xc21), vc13

    Begin block 0xc18
    prev=[0xbdb], succ=[]
    =================================
    0xc18: vc18 = RETURNDATASIZE 
    0xc19: vc19(0x0) = CONST 
    0xc1c: RETURNDATACOPY vc19(0x0), vc19(0x0), vc18
    0xc1d: vc1d = RETURNDATASIZE 
    0xc1e: vc1e(0x0) = CONST 
    0xc20: REVERT vc1e(0x0), vc1d

    Begin block 0xc21
    prev=[0xbdb], succ=[]
    =================================
    0xc25: RETURNPRIVATE va05arg2

}

function 0xc26(vc26arg0, vc26arg1) private {
    Begin block 0xc26
    prev=[], succ=[0xc7c, 0xce9]
    =================================
    0xc27: vc27(0x5) = CONST 
    0xc29: vc29(0x1) = CONST 
    0xc2c: vc2c = SLOAD vc27(0x5)
    0xc2e: vc2e(0x100) = CONST 
    0xc31: vc31(0x100) = EXP vc2e(0x100), vc29(0x1)
    0xc33: vc33 = DIV vc2c, vc31(0x100)
    0xc34: vc34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc49: vc49 = AND vc34(0xffffffffffffffffffffffffffffffffffffffff), vc33
    0xc4a: vc4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5f: vc5f = AND vc4a(0xffffffffffffffffffffffffffffffffffffffff), vc49
    0xc60: vc60 = CALLER 
    0xc61: vc61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc76: vc76 = AND vc61(0xffffffffffffffffffffffffffffffffffffffff), vc60
    0xc77: vc77 = EQ vc76, vc5f
    0xc78: vc78(0xce9) = CONST 
    0xc7b: JUMPI vc78(0xce9), vc77

    Begin block 0xc7c
    prev=[0xc26], succ=[]
    =================================
    0xc7c: vc7c(0x40) = CONST 
    0xc7e: vc7e = MLOAD vc7c(0x40)
    0xc7f: vc7f(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xca1: MSTORE vc7e, vc7f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xca2: vca2(0x4) = CONST 
    0xca4: vca4 = ADD vca2(0x4), vc7e
    0xca7: vca7(0x20) = CONST 
    0xca9: vca9 = ADD vca7(0x20), vca4
    0xcac: vcac = SUB vca9, vca4
    0xcae: MSTORE vca4, vcac
    0xcaf: vcaf(0x13) = CONST 
    0xcb2: MSTORE vca9, vcaf(0x13)
    0xcb3: vcb3(0x20) = CONST 
    0xcb5: vcb5 = ADD vcb3(0x20), vca9
    0xcb7: vcb7(0x434950583a204e6f7420746865206f776e657200000000000000000000000000) = CONST 
    0xcd9: MSTORE vcb5, vcb7(0x434950583a204e6f7420746865206f776e657200000000000000000000000000)
    0xcdb: vcdb(0x20) = CONST 
    0xcdd: vcdd = ADD vcdb(0x20), vcb5
    0xce1: vce1(0x40) = CONST 
    0xce3: vce3 = MLOAD vce1(0x40)
    0xce6: vce6 = SUB vcdd, vce3
    0xce8: REVERT vce3, vce6

    Begin block 0xce9
    prev=[0xc26], succ=[0xcf5]
    =================================
    0xcea: vcea(0xd03) = CONST 
    0xcee: vcee(0xcf5) = CONST 
    0xcf1: vcf1(0x878) = CONST 
    0xcf4: vcf4_0 = CALLPRIVATE vcf1(0x878), vcee(0xcf5)

    Begin block 0xcf5
    prev=[0xce9], succ=[0xd03]
    =================================
    0xcf6: vcf6(0x180d) = CONST 
    0xcfc: vcfc(0xffffffff) = CONST 
    0xd01: vd01(0x180d) = AND vcfc(0xffffffff), vcf6(0x180d)
    0xd02: vd02_0 = CALLPRIVATE vd01(0x180d), vc26arg0, vcf4_0, vcea(0xd03)

    Begin block 0xd03
    prev=[0xcf5], succ=[0xd12, 0xd7f]
    =================================
    0xd04: vd04(0x2) = CONST 
    0xd06: vd06(0x1c) = CONST 
    0xd08: vd08(0xa) = CONST 
    0xd0a: vd0a(0x204fce5e3e25026110000000) = EXP vd08(0xa), vd06(0x1c)
    0xd0b: vd0b(0x409f9cbc7c4a04c220000000) = MUL vd0a(0x204fce5e3e25026110000000), vd04(0x2)
    0xd0c: vd0c = LT vd0b(0x409f9cbc7c4a04c220000000), vd02_0
    0xd0d: vd0d = ISZERO vd0c
    0xd0e: vd0e(0xd7f) = CONST 
    0xd11: JUMPI vd0e(0xd7f), vd0d

    Begin block 0xd12
    prev=[0xd03], succ=[]
    =================================
    0xd12: vd12(0x40) = CONST 
    0xd14: vd14 = MLOAD vd12(0x40)
    0xd15: vd15(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xd37: MSTORE vd14, vd15(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xd38: vd38(0x4) = CONST 
    0xd3a: vd3a = ADD vd38(0x4), vd14
    0xd3d: vd3d(0x20) = CONST 
    0xd3f: vd3f = ADD vd3d(0x20), vd3a
    0xd42: vd42 = SUB vd3f, vd3a
    0xd44: MSTORE vd3a, vd42
    0xd45: vd45(0x1b) = CONST 
    0xd48: MSTORE vd3f, vd45(0x1b)
    0xd49: vd49(0x20) = CONST 
    0xd4b: vd4b = ADD vd49(0x20), vd3f
    0xd4d: vd4d(0x434950583a2043616e27742068617665206d6f726520746f6b656e0000000000) = CONST 
    0xd6f: MSTORE vd4b, vd4d(0x434950583a2043616e27742068617665206d6f726520746f6b656e0000000000)
    0xd71: vd71(0x20) = CONST 
    0xd73: vd73 = ADD vd71(0x20), vd4b
    0xd77: vd77(0x40) = CONST 
    0xd79: vd79 = MLOAD vd77(0x40)
    0xd7c: vd7c = SUB vd73, vd79
    0xd7e: REVERT vd79, vd7c

    Begin block 0xd7f
    prev=[0xd03], succ=[0x1895]
    =================================
    0xd80: vd80(0xd89) = CONST 
    0xd83: vd83 = CALLER 
    0xd85: vd85(0x1895) = CONST 
    0xd88: JUMP vd85(0x1895)

    Begin block 0x1895
    prev=[0xd7f], succ=[0x18cb, 0x1938]
    =================================
    0x1896: v1896(0x0) = CONST 
    0x1898: v1898(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ad: v18ad(0x0) = AND v1898(0xffffffffffffffffffffffffffffffffffffffff), v1896(0x0)
    0x18af: v18af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c4: v18c4 = AND v18af(0xffffffffffffffffffffffffffffffffffffffff), vd83
    0x18c5: v18c5 = EQ v18c4, v18ad(0x0)
    0x18c6: v18c6 = ISZERO v18c5
    0x18c7: v18c7(0x1938) = CONST 
    0x18ca: JUMPI v18c7(0x1938), v18c6

    Begin block 0x18cb
    prev=[0x1895], succ=[]
    =================================
    0x18cb: v18cb(0x40) = CONST 
    0x18cd: v18cd = MLOAD v18cb(0x40)
    0x18ce: v18ce(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x18f0: MSTORE v18cd, v18ce(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x18f1: v18f1(0x4) = CONST 
    0x18f3: v18f3 = ADD v18f1(0x4), v18cd
    0x18f6: v18f6(0x20) = CONST 
    0x18f8: v18f8 = ADD v18f6(0x20), v18f3
    0x18fb: v18fb = SUB v18f8, v18f3
    0x18fd: MSTORE v18f3, v18fb
    0x18fe: v18fe(0x1f) = CONST 
    0x1901: MSTORE v18f8, v18fe(0x1f)
    0x1902: v1902(0x20) = CONST 
    0x1904: v1904 = ADD v1902(0x20), v18f8
    0x1906: v1906(0x45524332303a206d696e7420746f20746865207a65726f206164647265737300) = CONST 
    0x1928: MSTORE v1904, v1906(0x45524332303a206d696e7420746f20746865207a65726f206164647265737300)
    0x192a: v192a(0x20) = CONST 
    0x192c: v192c = ADD v192a(0x20), v1904
    0x1930: v1930(0x40) = CONST 
    0x1932: v1932 = MLOAD v1930(0x40)
    0x1935: v1935 = SUB v192c, v1932
    0x1937: REVERT v1932, v1935

    Begin block 0x1938
    prev=[0x1895], succ=[0x194d]
    =================================
    0x1939: v1939(0x194d) = CONST 
    0x193d: v193d(0x2) = CONST 
    0x193f: v193f = SLOAD v193d(0x2)
    0x1940: v1940(0x180d) = CONST 
    0x1946: v1946(0xffffffff) = CONST 
    0x194b: v194b(0x180d) = AND v1946(0xffffffff), v1940(0x180d)
    0x194c: v194c_0 = CALLPRIVATE v194b(0x180d), vc26arg0, v193f, v1939(0x194d)

    Begin block 0x194d
    prev=[0x1938], succ=[0x19a4]
    =================================
    0x194e: v194e(0x2) = CONST 
    0x1952: SSTORE v194e(0x2), v194c_0
    0x1954: v1954(0x19a4) = CONST 
    0x1958: v1958(0x0) = CONST 
    0x195c: v195c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1971: v1971 = AND v195c(0xffffffffffffffffffffffffffffffffffffffff), vd83
    0x1972: v1972(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1987: v1987 = AND v1972(0xffffffffffffffffffffffffffffffffffffffff), v1971
    0x1989: MSTORE v1958(0x0), v1987
    0x198a: v198a(0x20) = CONST 
    0x198c: v198c(0x20) = ADD v198a(0x20), v1958(0x0)
    0x198f: MSTORE v198c(0x20), v1958(0x0)
    0x1990: v1990(0x20) = CONST 
    0x1992: v1992(0x40) = ADD v1990(0x20), v198c(0x20)
    0x1993: v1993(0x0) = CONST 
    0x1995: v1995 = SHA3 v1993(0x0), v1992(0x40)
    0x1996: v1996 = SLOAD v1995
    0x1997: v1997(0x180d) = CONST 
    0x199d: v199d(0xffffffff) = CONST 
    0x19a2: v19a2(0x180d) = AND v199d(0xffffffff), v1997(0x180d)
    0x19a3: v19a3_0 = CALLPRIVATE v19a2(0x180d), vc26arg0, v1996, v1954(0x19a4)

    Begin block 0x19a4
    prev=[0x194d], succ=[0xd89]
    =================================
    0x19a5: v19a5(0x0) = CONST 
    0x19a9: v19a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19be: v19be = AND v19a9(0xffffffffffffffffffffffffffffffffffffffff), vd83
    0x19bf: v19bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d4: v19d4 = AND v19bf(0xffffffffffffffffffffffffffffffffffffffff), v19be
    0x19d6: MSTORE v19a5(0x0), v19d4
    0x19d7: v19d7(0x20) = CONST 
    0x19d9: v19d9(0x20) = ADD v19d7(0x20), v19a5(0x0)
    0x19dc: MSTORE v19d9(0x20), v19a5(0x0)
    0x19dd: v19dd(0x20) = CONST 
    0x19df: v19df(0x40) = ADD v19dd(0x20), v19d9(0x20)
    0x19e0: v19e0(0x0) = CONST 
    0x19e2: v19e2 = SHA3 v19e0(0x0), v19df(0x40)
    0x19e5: SSTORE v19e2, v19a3_0
    0x19e8: v19e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19fd: v19fd = AND v19e8(0xffffffffffffffffffffffffffffffffffffffff), vd83
    0x19fe: v19fe(0x0) = CONST 
    0x1a00: v1a00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a15: v1a15(0x0) = AND v1a00(0xffffffffffffffffffffffffffffffffffffffff), v19fe(0x0)
    0x1a16: v1a16(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1a38: v1a38(0x40) = CONST 
    0x1a3a: v1a3a = MLOAD v1a38(0x40)
    0x1a3e: MSTORE v1a3a, vc26arg0
    0x1a3f: v1a3f(0x20) = CONST 
    0x1a41: v1a41 = ADD v1a3f(0x20), v1a3a
    0x1a45: v1a45(0x40) = CONST 
    0x1a47: v1a47 = MLOAD v1a45(0x40)
    0x1a4a: v1a4a = SUB v1a41, v1a47
    0x1a4c: LOG3 v1a47, v1a4a, v1a16(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1a15(0x0), v19fd
    0x1a4f: JUMP vd80(0xd89)

    Begin block 0xd89
    prev=[0x19a4], succ=[]
    =================================
    0xd8b: RETURNPRIVATE vc26arg1

}

function 0xd8c(vd8carg0, vd8carg1) private {
    Begin block 0xd8c
    prev=[], succ=[]
    =================================
    0xd8d: vd8d(0x0) = CONST 
    0xd90: vd90(0x0) = CONST 
    0xd93: vd93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda8: vda8 = AND vd93(0xffffffffffffffffffffffffffffffffffffffff), vd8carg0
    0xda9: vda9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbe: vdbe = AND vda9(0xffffffffffffffffffffffffffffffffffffffff), vda8
    0xdc0: MSTORE vd90(0x0), vdbe
    0xdc1: vdc1(0x20) = CONST 
    0xdc3: vdc3(0x20) = ADD vdc1(0x20), vd90(0x0)
    0xdc6: MSTORE vdc3(0x20), vd8d(0x0)
    0xdc7: vdc7(0x20) = CONST 
    0xdc9: vdc9(0x40) = ADD vdc7(0x20), vdc3(0x20)
    0xdca: vdca(0x0) = CONST 
    0xdcc: vdcc = SHA3 vdca(0x0), vdc9(0x40)
    0xdcd: vdcd = SLOAD vdcc
    0xdd3: RETURNPRIVATE vd8carg1, vdcd

}

function 0xdfa(vdfaarg0) private {
    Begin block 0xdfa
    prev=[], succ=[0xe4c, 0x10d92]
    =================================
    0xdfb: vdfb(0x60) = CONST 
    0xdfd: vdfd(0x4) = CONST 
    0xe00: ve00 = SLOAD vdfd(0x4)
    0xe01: ve01(0x1) = CONST 
    0xe04: ve04(0x1) = CONST 
    0xe06: ve06 = AND ve04(0x1), ve00
    0xe07: ve07 = ISZERO ve06
    0xe08: ve08(0x100) = CONST 
    0xe0b: ve0b = MUL ve08(0x100), ve07
    0xe0c: ve0c = SUB ve0b, ve01(0x1)
    0xe0d: ve0d = AND ve0c, ve00
    0xe0e: ve0e(0x2) = CONST 
    0xe11: ve11 = DIV ve0d, ve0e(0x2)
    0xe13: ve13(0x1f) = CONST 
    0xe15: ve15 = ADD ve13(0x1f), ve11
    0xe16: ve16(0x20) = CONST 
    0xe1a: ve1a = DIV ve15, ve16(0x20)
    0xe1b: ve1b = MUL ve1a, ve16(0x20)
    0xe1c: ve1c(0x20) = CONST 
    0xe1e: ve1e = ADD ve1c(0x20), ve1b
    0xe1f: ve1f(0x40) = CONST 
    0xe21: ve21 = MLOAD ve1f(0x40)
    0xe24: ve24 = ADD ve21, ve1e
    0xe25: ve25(0x40) = CONST 
    0xe27: MSTORE ve25(0x40), ve24
    0xe2e: MSTORE ve21, ve11
    0xe2f: ve2f(0x20) = CONST 
    0xe31: ve31 = ADD ve2f(0x20), ve21
    0xe34: ve34 = SLOAD vdfd(0x4)
    0xe35: ve35(0x1) = CONST 
    0xe38: ve38(0x1) = CONST 
    0xe3a: ve3a = AND ve38(0x1), ve34
    0xe3b: ve3b = ISZERO ve3a
    0xe3c: ve3c(0x100) = CONST 
    0xe3f: ve3f = MUL ve3c(0x100), ve3b
    0xe40: ve40 = SUB ve3f, ve35(0x1)
    0xe41: ve41 = AND ve40, ve34
    0xe42: ve42(0x2) = CONST 
    0xe45: ve45 = DIV ve41, ve42(0x2)
    0xe47: ve47 = ISZERO ve45
    0xe48: ve48(0x10d92) = CONST 
    0xe4b: JUMPI ve48(0x10d92), ve47

    Begin block 0xe4c
    prev=[0xdfa], succ=[0xe54, 0xe67]
    =================================
    0xe4d: ve4d(0x1f) = CONST 
    0xe4f: ve4f = LT ve4d(0x1f), ve45
    0xe50: ve50(0xe67) = CONST 
    0xe53: JUMPI ve50(0xe67), ve4f

    Begin block 0xe54
    prev=[0xe4c], succ=[0x10dbb]
    =================================
    0xe54: ve54(0x100) = CONST 
    0xe59: ve59 = SLOAD vdfd(0x4)
    0xe5a: ve5a = DIV ve59, ve54(0x100)
    0xe5b: ve5b = MUL ve5a, ve54(0x100)
    0xe5d: MSTORE ve31, ve5b
    0xe5f: ve5f(0x20) = CONST 
    0xe61: ve61 = ADD ve5f(0x20), ve31
    0xe63: ve63(0x10dbb) = CONST 
    0xe66: JUMP ve63(0x10dbb)

    Begin block 0x10dbb
    prev=[0xe54], succ=[]
    =================================
    0x10dc4: RETURNPRIVATE vdfaarg0, ve21

    Begin block 0xe67
    prev=[0xe4c], succ=[0xe75]
    =================================
    0xe69: ve69 = ADD ve31, ve45
    0xe6c: ve6c(0x0) = CONST 
    0xe6e: MSTORE ve6c(0x0), vdfd(0x4)
    0xe6f: ve6f(0x20) = CONST 
    0xe71: ve71(0x0) = CONST 
    0xe73: ve73 = SHA3 ve71(0x0), ve6f(0x20)
    0x7270: v7270(0xe75) = CONST 
    0x7290: JUMP v7270(0xe75)

    Begin block 0xe75
    prev=[0xe67, 0xe75], succ=[0xe75, 0xe89]
    =================================
    0xe75_0x0: ve75_0 = PHI ve31, ve81
    0xe75_0x1: ve75_1 = PHI ve73, ve7d
    0xe77: ve77 = SLOAD ve75_1
    0xe79: MSTORE ve75_0, ve77
    0xe7b: ve7b(0x1) = CONST 
    0xe7d: ve7d = ADD ve7b(0x1), ve75_1
    0xe7f: ve7f(0x20) = CONST 
    0xe81: ve81 = ADD ve7f(0x20), ve75_0
    0xe84: ve84 = GT ve69, ve81
    0xe85: ve85(0xe75) = CONST 
    0xe88: JUMPI ve85(0xe75), ve84

    Begin block 0xe89
    prev=[0xe75], succ=[0x10e2f]
    =================================
    0xe8b: ve8b = SUB ve81, ve69
    0xe8c: ve8c(0x1f) = CONST 
    0xe8e: ve8e = AND ve8c(0x1f), ve8b
    0xe90: ve90 = ADD ve69, ve8e
    0x7c70: v7c70(0x10e2f) = CONST 
    0x7c90: JUMP v7c70(0x10e2f)

    Begin block 0x10e2f
    prev=[0xe89], succ=[]
    =================================
    0x10e38: RETURNPRIVATE vdfaarg0, ve21

    Begin block 0x10d92
    prev=[0xdfa], succ=[]
    =================================
    0x10d9b: RETURNPRIVATE vdfaarg0, ve21

}

function 0xe9c(ve9carg0, ve9carg1, ve9carg2) private {
    Begin block 0xe9c
    prev=[], succ=[0xef2, 0xf5f]
    =================================
    0xe9d: ve9d(0x5) = CONST 
    0xe9f: ve9f(0x1) = CONST 
    0xea2: vea2 = SLOAD ve9d(0x5)
    0xea4: vea4(0x100) = CONST 
    0xea7: vea7(0x100) = EXP vea4(0x100), ve9f(0x1)
    0xea9: vea9 = DIV vea2, vea7(0x100)
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xebf: vebf = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), vea9
    0xec0: vec0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed5: ved5 = AND vec0(0xffffffffffffffffffffffffffffffffffffffff), vebf
    0xed6: ved6 = CALLER 
    0xed7: ved7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeec: veec = AND ved7(0xffffffffffffffffffffffffffffffffffffffff), ved6
    0xeed: veed = EQ veec, ved5
    0xeee: veee(0xf5f) = CONST 
    0xef1: JUMPI veee(0xf5f), veed

    Begin block 0xef2
    prev=[0xe9c], succ=[]
    =================================
    0xef2: vef2(0x40) = CONST 
    0xef4: vef4 = MLOAD vef2(0x40)
    0xef5: vef5(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xf17: MSTORE vef4, vef5(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xf18: vf18(0x4) = CONST 
    0xf1a: vf1a = ADD vf18(0x4), vef4
    0xf1d: vf1d(0x20) = CONST 
    0xf1f: vf1f = ADD vf1d(0x20), vf1a
    0xf22: vf22 = SUB vf1f, vf1a
    0xf24: MSTORE vf1a, vf22
    0xf25: vf25(0x13) = CONST 
    0xf28: MSTORE vf1f, vf25(0x13)
    0xf29: vf29(0x20) = CONST 
    0xf2b: vf2b = ADD vf29(0x20), vf1f
    0xf2d: vf2d(0x434950583a204e6f7420746865206f776e657200000000000000000000000000) = CONST 
    0xf4f: MSTORE vf2b, vf2d(0x434950583a204e6f7420746865206f776e657200000000000000000000000000)
    0xf51: vf51(0x20) = CONST 
    0xf53: vf53 = ADD vf51(0x20), vf2b
    0xf57: vf57(0x40) = CONST 
    0xf59: vf59 = MLOAD vf57(0x40)
    0xf5c: vf5c = SUB vf53, vf59
    0xf5e: REVERT vf59, vf5c

    Begin block 0xf5f
    prev=[0xe9c], succ=[0xf69]
    =================================
    0xf61: vf61(0xf69) = CONST 
    0xf64: vf64 = ADDRESS 
    0xf65: vf65(0xd8c) = CONST 
    0xf68: vf68_0 = CALLPRIVATE vf65(0xd8c), vf64, vf61(0xf69)

    Begin block 0xf69
    prev=[0xf5f], succ=[0xf70, 0xfdd]
    =================================
    0xf6a: vf6a = LT vf68_0, ve9carg0
    0xf6b: vf6b = ISZERO vf6a
    0xf6c: vf6c(0xfdd) = CONST 
    0xf6f: JUMPI vf6c(0xfdd), vf6b

    Begin block 0xf70
    prev=[0xf69], succ=[]
    =================================
    0xf70: vf70(0x40) = CONST 
    0xf72: vf72 = MLOAD vf70(0x40)
    0xf73: vf73(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xf95: MSTORE vf72, vf73(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xf96: vf96(0x4) = CONST 
    0xf98: vf98 = ADD vf96(0x4), vf72
    0xf9b: vf9b(0x20) = CONST 
    0xf9d: vf9d = ADD vf9b(0x20), vf98
    0xfa0: vfa0 = SUB vf9d, vf98
    0xfa2: MSTORE vf98, vfa0
    0xfa3: vfa3(0x17) = CONST 
    0xfa6: MSTORE vf9d, vfa3(0x17)
    0xfa7: vfa7(0x20) = CONST 
    0xfa9: vfa9 = ADD vfa7(0x20), vf9d
    0xfab: vfab(0x434950583a20416d6f756e74206e6f7420656e6f756768000000000000000000) = CONST 
    0xfcd: MSTORE vfa9, vfab(0x434950583a20416d6f756e74206e6f7420656e6f756768000000000000000000)
    0xfcf: vfcf(0x20) = CONST 
    0xfd1: vfd1 = ADD vfcf(0x20), vfa9
    0xfd5: vfd5(0x40) = CONST 
    0xfd7: vfd7 = MLOAD vfd5(0x40)
    0xfda: vfda = SUB vfd1, vfd7
    0xfdc: REVERT vfd7, vfda

    Begin block 0xfdd
    prev=[0xf69], succ=[0x1013, 0x1063]
    =================================
    0xfde: vfde(0x0) = CONST 
    0xfe0: vfe0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff5: vff5(0x0) = AND vfe0(0xffffffffffffffffffffffffffffffffffffffff), vfde(0x0)
    0xff7: vff7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100c: v100c = AND vff7(0xffffffffffffffffffffffffffffffffffffffff), ve9carg1
    0x100d: v100d = EQ v100c, vff5(0x0)
    0x100e: v100e = ISZERO v100d
    0x100f: v100f(0x1063) = CONST 
    0x1012: JUMPI v100f(0x1063), v100e

    Begin block 0x1013
    prev=[0xfdd], succ=[]
    =================================
    0x1013: v1013(0x40) = CONST 
    0x1015: v1015 = MLOAD v1013(0x40)
    0x1016: v1016(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1038: MSTORE v1015, v1016(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1039: v1039(0x4) = CONST 
    0x103b: v103b = ADD v1039(0x4), v1015
    0x103e: v103e(0x20) = CONST 
    0x1040: v1040 = ADD v103e(0x20), v103b
    0x1043: v1043 = SUB v1040, v103b
    0x1045: MSTORE v103b, v1043
    0x1046: v1046(0x22) = CONST 
    0x1049: MSTORE v1040, v1046(0x22)
    0x104a: v104a(0x20) = CONST 
    0x104c: v104c = ADD v104a(0x20), v1040
    0x104e: v104e(0x1a96) = CONST 
    0x1051: v1051(0x22) = CONST 
    0x1054: CODECOPY v104c, v104e(0x1a96), v1051(0x22)
    0x1055: v1055(0x40) = CONST 
    0x1057: v1057 = ADD v1055(0x40), v104c
    0x105b: v105b(0x40) = CONST 
    0x105d: v105d = MLOAD v105b(0x40)
    0x1060: v1060 = SUB v1057, v105d
    0x1062: REVERT v105d, v1060

    Begin block 0x1063
    prev=[0xfdd], succ=[0x106e]
    =================================
    0x1064: v1064(0x106e) = CONST 
    0x1067: v1067 = ADDRESS 
    0x106a: v106a(0x14e8) = CONST 
    0x106d: CALLPRIVATE v106a(0x14e8), ve9carg0, ve9carg1, v1067, v1064(0x106e)

    Begin block 0x106e
    prev=[0x1063], succ=[]
    =================================
    0x1071: RETURNPRIVATE ve9carg2

}

