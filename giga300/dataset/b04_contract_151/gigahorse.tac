// ---- Gigahorse recovered facts ----
// Contract: b04_contract_151
// Public functions (6):
//   adminAddress_1()  [0x23be605d]
//   adminAddress_2()  [0xb04c6a0b]
//   adminAddress_3()  [0x3b6e4ba0]
//   fallback()  [0x00000000]
//   token()  [0xfc0c546a]
//   transferDividends()  [0x741ad7a3]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x7768]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3b68: v3b68(0x7768) = CONST 
    0x3b88: JUMPI v3b68(0x7768), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x8168]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x23be605d) = CONST 
    0x3b: v3b = EQ v34, v35(0x23be605d)
    0x4568: v4568(0x8168) = CONST 
    0x4588: JUMPI v4568(0x8168), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x8b68]
    =================================
    0x41: v41(0x3b6e4ba0) = CONST 
    0x46: v46 = EQ v41(0x3b6e4ba0), v34
    0x4f68: v4f68(0x8b68) = CONST 
    0x4f88: JUMPI v4f68(0x8b68), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x9568]
    =================================
    0x4c: v4c(0x741ad7a3) = CONST 
    0x51: v51 = EQ v4c(0x741ad7a3), v34
    0x5968: v5968(0x9568) = CONST 
    0x5988: JUMPI v5968(0x9568), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x9f68]
    =================================
    0x57: v57(0xb04c6a0b) = CONST 
    0x5c: v5c = EQ v57(0xb04c6a0b), v34
    0x6368: v6368(0x9f68) = CONST 
    0x6388: JUMPI v6368(0x9f68), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x7768, 0xa968]
    =================================
    0x62: v62(0xfc0c546a) = CONST 
    0x67: v67 = EQ v62(0xfc0c546a), v34
    0x6d68: v6d68(0xa968) = CONST 
    0x6d88: JUMPI v6d68(0xa968), v67

    Begin block 0x7768
    prev=[0x0, 0x61], succ=[]
    =================================
    0x7788: v7788(0x6c) = CONST 
    0x77a8: CALLPRIVATE v7788(0x6c)

    Begin block 0xa968
    prev=[0x61], succ=[]
    =================================
    0xa988: va988(0xde) = CONST 
    0xa9a8: CALLPRIVATE va988(0xde)

    Begin block 0x9f68
    prev=[0x56], succ=[]
    =================================
    0x9f88: v9f88(0xc9) = CONST 
    0x9fa8: CALLPRIVATE v9f88(0xc9)

    Begin block 0x9568
    prev=[0x4b], succ=[]
    =================================
    0x9588: v9588(0xb4) = CONST 
    0x95a8: CALLPRIVATE v9588(0xb4)

    Begin block 0x8b68
    prev=[0x40], succ=[]
    =================================
    0x8b88: v8b88(0x9f) = CONST 
    0x8ba8: CALLPRIVATE v8b88(0x9f)

    Begin block 0x8168
    prev=[0xd], succ=[]
    =================================
    0x8188: v8188(0x6e) = CONST 
    0x81a8: CALLPRIVATE v8188(0x6e)

}

function 0x111(v111arg0) private {
    Begin block 0x111
    prev=[], succ=[0x125, 0x134]
    =================================
    0x112: v112(0x0) = CONST 
    0x114: v114 = SLOAD v112(0x0)
    0x115: v115(0x1) = CONST 
    0x117: v117(0xa0) = CONST 
    0x119: v119(0x2) = CONST 
    0x11b: v11b(0x10000000000000000000000000000000000000000) = EXP v119(0x2), v117(0xa0)
    0x11c: v11c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11b(0x10000000000000000000000000000000000000000), v115(0x1)
    0x11d: v11d = AND v11c(0xffffffffffffffffffffffffffffffffffffffff), v114
    0x11e: v11e = CALLER 
    0x11f: v11f = EQ v11e, v11d
    0x121: v121(0x134) = CONST 
    0x124: JUMPI v121(0x134), v11f

    Begin block 0x125
    prev=[0x111], succ=[0x134]
    =================================
    0x126: v126(0x1) = CONST 
    0x128: v128 = SLOAD v126(0x1)
    0x129: v129(0x1) = CONST 
    0x12b: v12b(0xa0) = CONST 
    0x12d: v12d(0x2) = CONST 
    0x12f: v12f(0x10000000000000000000000000000000000000000) = EXP v12d(0x2), v12b(0xa0)
    0x130: v130(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f(0x10000000000000000000000000000000000000000), v129(0x1)
    0x131: v131 = AND v130(0xffffffffffffffffffffffffffffffffffffffff), v128
    0x132: v132 = CALLER 
    0x133: v133 = EQ v132, v131
    0x43c: v43c(0x134) = CONST 
    0x45c: JUMP v43c(0x134)

    Begin block 0x134
    prev=[0x111, 0x125], succ=[0x13a, 0x149]
    =================================
    0x134_0x0: v134_0 = PHI v11f, v133
    0x136: v136(0x149) = CONST 
    0x139: JUMPI v136(0x149), v134_0

    Begin block 0x13a
    prev=[0x134], succ=[0x149]
    =================================
    0x13b: v13b(0x2) = CONST 
    0x13d: v13d = SLOAD v13b(0x2)
    0x13e: v13e(0x1) = CONST 
    0x140: v140(0xa0) = CONST 
    0x142: v142(0x2) = CONST 
    0x144: v144(0x10000000000000000000000000000000000000000) = EXP v142(0x2), v140(0xa0)
    0x145: v145(0xffffffffffffffffffffffffffffffffffffffff) = SUB v144(0x10000000000000000000000000000000000000000), v13e(0x1)
    0x146: v146 = AND v145(0xffffffffffffffffffffffffffffffffffffffff), v13d
    0x147: v147 = CALLER 
    0x148: v148 = EQ v147, v146
    0xe3c: ve3c(0x149) = CONST 
    0xe5c: JUMP ve3c(0x149)

    Begin block 0x149
    prev=[0x134, 0x13a], succ=[0x150, 0x154]
    =================================
    0x149_0x0: v149_0 = PHI v11f, v133, v148
    0x14a: v14a = ISZERO v149_0
    0x14b: v14b = ISZERO v14a
    0x14c: v14c(0x154) = CONST 
    0x14f: JUMPI v14c(0x154), v14b

    Begin block 0x150
    prev=[0x149], succ=[]
    =================================
    0x150: v150(0x0) = CONST 
    0x153: REVERT v150(0x0), v150(0x0)

    Begin block 0x154
    prev=[0x149], succ=[0x1b1, 0x1b5]
    =================================
    0x155: v155(0x3) = CONST 
    0x157: v157 = SLOAD v155(0x3)
    0x158: v158(0x40) = CONST 
    0x15b: v15b = MLOAD v158(0x40)
    0x15c: v15c(0xa8fc32de00000000000000000000000000000000000000000000000000000000) = CONST 
    0x17e: MSTORE v15b, v15c(0xa8fc32de00000000000000000000000000000000000000000000000000000000)
    0x180: v180 = MLOAD v158(0x40)
    0x181: v181(0x1) = CONST 
    0x183: v183(0xa0) = CONST 
    0x185: v185(0x2) = CONST 
    0x187: v187(0x10000000000000000000000000000000000000000) = EXP v185(0x2), v183(0xa0)
    0x188: v188(0xffffffffffffffffffffffffffffffffffffffff) = SUB v187(0x10000000000000000000000000000000000000000), v181(0x1)
    0x18b: v18b = AND v157, v188(0xffffffffffffffffffffffffffffffffffffffff)
    0x18d: v18d(0xa8fc32de) = CONST 
    0x193: v193 = ADDRESS 
    0x194: v194 = BALANCE v193
    0x196: v196(0x4) = CONST 
    0x19a: v19a = ADD v15b, v196(0x4)
    0x19c: v19c(0x0) = CONST 
    0x1a3: v1a3 = SUB v15b, v180
    0x1a4: v1a4 = ADD v1a3, v196(0x4)
    0x1a9: v1a9 = EXTCODESIZE v18b
    0x1aa: v1aa = ISZERO v1a9
    0x1ac: v1ac = ISZERO v1aa
    0x1ad: v1ad(0x1b5) = CONST 
    0x1b0: JUMPI v1ad(0x1b5), v1ac

    Begin block 0x1b1
    prev=[0x154], succ=[]
    =================================
    0x1b1: v1b1(0x0) = CONST 
    0x1b4: REVERT v1b1(0x0), v1b1(0x0)

    Begin block 0x1b5
    prev=[0x154], succ=[0x1c0, 0x1c9]
    =================================
    0x1b7: v1b7 = GAS 
    0x1b8: v1b8 = CALL v1b7, v18b, v194, v180, v1a4, v180, v19c(0x0)
    0x1b9: v1b9 = ISZERO v1b8
    0x1bb: v1bb = ISZERO v1b9
    0x1bc: v1bc(0x1c9) = CONST 
    0x1bf: JUMPI v1bc(0x1c9), v1bb

    Begin block 0x1c0
    prev=[0x1b5], succ=[]
    =================================
    0x1c0: v1c0 = RETURNDATASIZE 
    0x1c1: v1c1(0x0) = CONST 
    0x1c4: RETURNDATACOPY v1c1(0x0), v1c1(0x0), v1c0
    0x1c5: v1c5 = RETURNDATASIZE 
    0x1c6: v1c6(0x0) = CONST 
    0x1c8: REVERT v1c6(0x0), v1c5

    Begin block 0x1c9
    prev=[0x1b5], succ=[]
    =================================
    0x1cf: RETURNPRIVATE v111arg0

}

function fallback()() public {
    Begin block 0x6c
    prev=[], succ=[]
    =================================
    0x6d: STOP 

}

function adminAddress_1()() public {
    Begin block 0x6e
    prev=[], succ=[0x76, 0x7a]
    =================================
    0x6f: v6f = CALLVALUE 
    0x71: v71 = ISZERO v6f
    0x72: v72(0x7a) = CONST 
    0x75: JUMPI v72(0x7a), v71

    Begin block 0x76
    prev=[0x6e], succ=[]
    =================================
    0x76: v76(0x0) = CONST 
    0x79: REVERT v76(0x0), v76(0x0)

    Begin block 0x7a
    prev=[0x6e], succ=[0xf3]
    =================================
    0x7c: v7c(0x1cd8) = CONST 
    0x7f: v7f(0xf3) = CONST 
    0x82: JUMP v7f(0xf3)

    Begin block 0xf3
    prev=[0x7a], succ=[0x1cd8]
    =================================
    0xf4: vf4(0x0) = CONST 
    0xf6: vf6 = SLOAD vf4(0x0)
    0xf7: vf7(0x1) = CONST 
    0xf9: vf9(0xa0) = CONST 
    0xfb: vfb(0x2) = CONST 
    0xfd: vfd(0x10000000000000000000000000000000000000000) = EXP vfb(0x2), vf9(0xa0)
    0xfe: vfe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfd(0x10000000000000000000000000000000000000000), vf7(0x1)
    0xff: vff = AND vfe(0xffffffffffffffffffffffffffffffffffffffff), vf6
    0x101: JUMP v7c(0x1cd8)

    Begin block 0x1cd8
    prev=[0xf3], succ=[]
    =================================
    0x1cd9: v1cd9(0x40) = CONST 
    0x1cdc: v1cdc = MLOAD v1cd9(0x40)
    0x1cdd: v1cdd(0x1) = CONST 
    0x1cdf: v1cdf(0xa0) = CONST 
    0x1ce1: v1ce1(0x2) = CONST 
    0x1ce3: v1ce3(0x10000000000000000000000000000000000000000) = EXP v1ce1(0x2), v1cdf(0xa0)
    0x1ce4: v1ce4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ce3(0x10000000000000000000000000000000000000000), v1cdd(0x1)
    0x1ce7: v1ce7 = AND vff, v1ce4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ce9: MSTORE v1cdc, v1ce7
    0x1cea: v1cea = MLOAD v1cd9(0x40)
    0x1cee: v1cee = SUB v1cdc, v1cea
    0x1cef: v1cef(0x20) = CONST 
    0x1cf1: v1cf1 = ADD v1cef(0x20), v1cee
    0x1cf3: RETURN v1cea, v1cf1

}

function adminAddress_3()() public {
    Begin block 0x9f
    prev=[], succ=[0xa7, 0xab]
    =================================
    0xa0: va0 = CALLVALUE 
    0xa2: va2 = ISZERO va0
    0xa3: va3(0xab) = CONST 
    0xa6: JUMPI va3(0xab), va2

    Begin block 0xa7
    prev=[0x9f], succ=[]
    =================================
    0xa7: va7(0x0) = CONST 
    0xaa: REVERT va7(0x0), va7(0x0)

    Begin block 0xab
    prev=[0x9f], succ=[0x102]
    =================================
    0xad: vad(0x1d13) = CONST 
    0xb0: vb0(0x102) = CONST 
    0xb3: JUMP vb0(0x102)

    Begin block 0x102
    prev=[0xab], succ=[0x1d13]
    =================================
    0x103: v103(0x2) = CONST 
    0x105: v105 = SLOAD v103(0x2)
    0x106: v106(0x1) = CONST 
    0x108: v108(0xa0) = CONST 
    0x10a: v10a(0x2) = CONST 
    0x10c: v10c(0x10000000000000000000000000000000000000000) = EXP v10a(0x2), v108(0xa0)
    0x10d: v10d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10c(0x10000000000000000000000000000000000000000), v106(0x1)
    0x10e: v10e = AND v10d(0xffffffffffffffffffffffffffffffffffffffff), v105
    0x110: JUMP vad(0x1d13)

    Begin block 0x1d13
    prev=[0x102], succ=[]
    =================================
    0x1d14: v1d14(0x40) = CONST 
    0x1d17: v1d17 = MLOAD v1d14(0x40)
    0x1d18: v1d18(0x1) = CONST 
    0x1d1a: v1d1a(0xa0) = CONST 
    0x1d1c: v1d1c(0x2) = CONST 
    0x1d1e: v1d1e(0x10000000000000000000000000000000000000000) = EXP v1d1c(0x2), v1d1a(0xa0)
    0x1d1f: v1d1f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d1e(0x10000000000000000000000000000000000000000), v1d18(0x1)
    0x1d22: v1d22 = AND v10e, v1d1f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d24: MSTORE v1d17, v1d22
    0x1d25: v1d25 = MLOAD v1d14(0x40)
    0x1d29: v1d29 = SUB v1d17, v1d25
    0x1d2a: v1d2a(0x20) = CONST 
    0x1d2c: v1d2c = ADD v1d2a(0x20), v1d29
    0x1d2e: RETURN v1d25, v1d2c

}

function transferDividends()() public {
    Begin block 0xb4
    prev=[], succ=[0xbc, 0xc0]
    =================================
    0xb5: vb5 = CALLVALUE 
    0xb7: vb7 = ISZERO vb5
    0xb8: vb8(0xc0) = CONST 
    0xbb: JUMPI vb8(0xc0), vb7

    Begin block 0xbc
    prev=[0xb4], succ=[]
    =================================
    0xbc: vbc(0x0) = CONST 
    0xbf: REVERT vbc(0x0), vbc(0x0)

    Begin block 0xc0
    prev=[0xb4], succ=[0x6c0xb4]
    =================================
    0xc2: vc2(0x6c) = CONST 
    0xc5: vc5(0x111) = CONST 
    0xc8: CALLPRIVATE vc5(0x111), vc2(0x6c)

    Begin block 0x6c0xb4
    prev=[0xc0], succ=[]
    =================================
    0x6d0xb4: STOP 

}

function adminAddress_2()() public {
    Begin block 0xc9
    prev=[], succ=[0xd1, 0xd5]
    =================================
    0xca: vca = CALLVALUE 
    0xcc: vcc = ISZERO vca
    0xcd: vcd(0xd5) = CONST 
    0xd0: JUMPI vcd(0xd5), vcc

    Begin block 0xd1
    prev=[0xc9], succ=[]
    =================================
    0xd1: vd1(0x0) = CONST 
    0xd4: REVERT vd1(0x0), vd1(0x0)

    Begin block 0xd5
    prev=[0xc9], succ=[0x1d0]
    =================================
    0xd7: vd7(0x1d4e) = CONST 
    0xda: vda(0x1d0) = CONST 
    0xdd: JUMP vda(0x1d0)

    Begin block 0x1d0
    prev=[0xd5], succ=[0x1d4e]
    =================================
    0x1d1: v1d1(0x1) = CONST 
    0x1d3: v1d3 = SLOAD v1d1(0x1)
    0x1d4: v1d4(0x1) = CONST 
    0x1d6: v1d6(0xa0) = CONST 
    0x1d8: v1d8(0x2) = CONST 
    0x1da: v1da(0x10000000000000000000000000000000000000000) = EXP v1d8(0x2), v1d6(0xa0)
    0x1db: v1db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1da(0x10000000000000000000000000000000000000000), v1d4(0x1)
    0x1dc: v1dc = AND v1db(0xffffffffffffffffffffffffffffffffffffffff), v1d3
    0x1de: JUMP vd7(0x1d4e)

    Begin block 0x1d4e
    prev=[0x1d0], succ=[]
    =================================
    0x1d4f: v1d4f(0x40) = CONST 
    0x1d52: v1d52 = MLOAD v1d4f(0x40)
    0x1d53: v1d53(0x1) = CONST 
    0x1d55: v1d55(0xa0) = CONST 
    0x1d57: v1d57(0x2) = CONST 
    0x1d59: v1d59(0x10000000000000000000000000000000000000000) = EXP v1d57(0x2), v1d55(0xa0)
    0x1d5a: v1d5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d59(0x10000000000000000000000000000000000000000), v1d53(0x1)
    0x1d5d: v1d5d = AND v1dc, v1d5a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d5f: MSTORE v1d52, v1d5d
    0x1d60: v1d60 = MLOAD v1d4f(0x40)
    0x1d64: v1d64 = SUB v1d52, v1d60
    0x1d65: v1d65(0x20) = CONST 
    0x1d67: v1d67 = ADD v1d65(0x20), v1d64
    0x1d69: RETURN v1d60, v1d67

}

function token()() public {
    Begin block 0xde
    prev=[], succ=[0xe6, 0xea]
    =================================
    0xdf: vdf = CALLVALUE 
    0xe1: ve1 = ISZERO vdf
    0xe2: ve2(0xea) = CONST 
    0xe5: JUMPI ve2(0xea), ve1

    Begin block 0xe6
    prev=[0xde], succ=[]
    =================================
    0xe6: ve6(0x0) = CONST 
    0xe9: REVERT ve6(0x0), ve6(0x0)

    Begin block 0xea
    prev=[0xde], succ=[0x1df]
    =================================
    0xec: vec(0x1d89) = CONST 
    0xef: vef(0x1df) = CONST 
    0xf2: JUMP vef(0x1df)

    Begin block 0x1df
    prev=[0xea], succ=[0x1d89]
    =================================
    0x1e0: v1e0(0x3) = CONST 
    0x1e2: v1e2 = SLOAD v1e0(0x3)
    0x1e3: v1e3(0x1) = CONST 
    0x1e5: v1e5(0xa0) = CONST 
    0x1e7: v1e7(0x2) = CONST 
    0x1e9: v1e9(0x10000000000000000000000000000000000000000) = EXP v1e7(0x2), v1e5(0xa0)
    0x1ea: v1ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e9(0x10000000000000000000000000000000000000000), v1e3(0x1)
    0x1eb: v1eb = AND v1ea(0xffffffffffffffffffffffffffffffffffffffff), v1e2
    0x1ed: JUMP vec(0x1d89)

    Begin block 0x1d89
    prev=[0x1df], succ=[]
    =================================
    0x1d8a: v1d8a(0x40) = CONST 
    0x1d8d: v1d8d = MLOAD v1d8a(0x40)
    0x1d8e: v1d8e(0x1) = CONST 
    0x1d90: v1d90(0xa0) = CONST 
    0x1d92: v1d92(0x2) = CONST 
    0x1d94: v1d94(0x10000000000000000000000000000000000000000) = EXP v1d92(0x2), v1d90(0xa0)
    0x1d95: v1d95(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d94(0x10000000000000000000000000000000000000000), v1d8e(0x1)
    0x1d98: v1d98 = AND v1eb, v1d95(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d9a: MSTORE v1d8d, v1d98
    0x1d9b: v1d9b = MLOAD v1d8a(0x40)
    0x1d9f: v1d9f = SUB v1d8d, v1d9b
    0x1da0: v1da0(0x20) = CONST 
    0x1da2: v1da2 = ADD v1da0(0x20), v1d9f
    0x1da4: RETURN v1d9b, v1da2

}

