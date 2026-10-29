// ---- Gigahorse recovered facts ----
// Contract: b05_contract_045
// Public functions (4):
//   drain()  [0x9890220b]
//   fallback()  [0x00000000]
//   implementation()  [0x5c60da1b]
//   isPayable()  [0xce46e046]
// Storage (2 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x37d0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xfd0: vfd0(0x37d0) = CONST 
    0xff0: JUMPI vfd0(0x37d0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x41d0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x5c60da1b) = CONST 
    0x19: v19 = EQ v14(0x5c60da1b), v12
    0x19d0: v19d0(0x41d0) = CONST 
    0x19f0: JUMPI v19d0(0x41d0), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x4bd0]
    =================================
    0x1f: v1f(0x9890220b) = CONST 
    0x24: v24 = EQ v1f(0x9890220b), v12
    0x23d0: v23d0(0x4bd0) = CONST 
    0x23f0: JUMPI v23d0(0x4bd0), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x37d0, 0x55d0]
    =================================
    0x2a: v2a(0xce46e046) = CONST 
    0x2f: v2f = EQ v2a(0xce46e046), v12
    0x2dd0: v2dd0(0x55d0) = CONST 
    0x2df0: JUMPI v2dd0(0x55d0), v2f

    Begin block 0x37d0
    prev=[0x0, 0x29], succ=[]
    =================================
    0x37f0: v37f0(0x34) = CONST 
    0x3810: CALLPRIVATE v37f0(0x34)

    Begin block 0x55d0
    prev=[0x29], succ=[]
    =================================
    0x55f0: v55f0(0x7c) = CONST 
    0x5610: CALLPRIVATE v55f0(0x7c)

    Begin block 0x4bd0
    prev=[0x1e], succ=[]
    =================================
    0x4bf0: v4bf0(0x67) = CONST 
    0x4c10: CALLPRIVATE v4bf0(0x67)

    Begin block 0x41d0
    prev=[0xd], succ=[]
    =================================
    0x41f0: v41f0(0x36) = CONST 
    0x4210: CALLPRIVATE v41f0(0x36)

}

function fallback()() public {
    Begin block 0x34
    prev=[], succ=[]
    =================================
    0x35: STOP 

}

function implementation()() public {
    Begin block 0x36
    prev=[], succ=[0x3e, 0x42]
    =================================
    0x37: v37 = CALLVALUE 
    0x39: v39 = ISZERO v37
    0x3a: v3a(0x42) = CONST 
    0x3d: JUMPI v3a(0x42), v39

    Begin block 0x3e
    prev=[0x36], succ=[]
    =================================
    0x3e: v3e(0x0) = CONST 
    0x41: REVERT v3e(0x0), v3e(0x0)

    Begin block 0x42
    prev=[0x36], succ=[0xa5]
    =================================
    0x44: v44(0x4b) = CONST 
    0x47: v47(0xa5) = CONST 
    0x4a: JUMP v47(0xa5)

    Begin block 0xa5
    prev=[0x42], succ=[0x4b]
    =================================
    0xa6: va6(0x0) = CONST 
    0xa8: va8 = SLOAD va6(0x0)
    0xa9: va9(0x1) = CONST 
    0xab: vab(0x1) = CONST 
    0xad: vad(0xa0) = CONST 
    0xaf: vaf(0x10000000000000000000000000000000000000000) = SHL vad(0xa0), vab(0x1)
    0xb0: vb0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf(0x10000000000000000000000000000000000000000), va9(0x1)
    0xb1: vb1 = AND vb0(0xffffffffffffffffffffffffffffffffffffffff), va8
    0xb3: JUMP v44(0x4b)

    Begin block 0x4b
    prev=[0xa5], succ=[]
    =================================
    0x4c: v4c(0x40) = CONST 
    0x4f: v4f = MLOAD v4c(0x40)
    0x50: v50(0x1) = CONST 
    0x52: v52(0x1) = CONST 
    0x54: v54(0xa0) = CONST 
    0x56: v56(0x10000000000000000000000000000000000000000) = SHL v54(0xa0), v52(0x1)
    0x57: v57(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56(0x10000000000000000000000000000000000000000), v50(0x1)
    0x5a: v5a = AND vb1, v57(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c: MSTORE v4f, v5a
    0x5d: v5d = MLOAD v4c(0x40)
    0x61: v61 = SUB v4f, v5d
    0x62: v62(0x20) = CONST 
    0x64: v64 = ADD v62(0x20), v61
    0x66: RETURN v5d, v64

}

function drain()() public {
    Begin block 0x67
    prev=[], succ=[0x6f, 0x73]
    =================================
    0x68: v68 = CALLVALUE 
    0x6a: v6a = ISZERO v68
    0x6b: v6b(0x73) = CONST 
    0x6e: JUMPI v6b(0x73), v6a

    Begin block 0x6f
    prev=[0x67], succ=[]
    =================================
    0x6f: v6f(0x0) = CONST 
    0x72: REVERT v6f(0x0), v6f(0x0)

    Begin block 0x73
    prev=[0x67], succ=[0x340x67]
    =================================
    0x75: v75(0x34) = CONST 
    0x78: v78(0xb4) = CONST 
    0x7b: CALLPRIVATE v78(0xb4), v75(0x34)

    Begin block 0x340x67
    prev=[0x73], succ=[]
    =================================
    0x350x67: STOP 

}

function isPayable()() public {
    Begin block 0x7c
    prev=[], succ=[0x84, 0x88]
    =================================
    0x7d: v7d = CALLVALUE 
    0x7f: v7f = ISZERO v7d
    0x80: v80(0x88) = CONST 
    0x83: JUMPI v80(0x88), v7f

    Begin block 0x84
    prev=[0x7c], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

    Begin block 0x88
    prev=[0x7c], succ=[0x148]
    =================================
    0x8a: v8a(0x91) = CONST 
    0x8d: v8d(0x148) = CONST 
    0x90: JUMP v8d(0x148)

    Begin block 0x148
    prev=[0x88], succ=[0x91]
    =================================
    0x149: v149(0x0) = CONST 
    0x14b: v14b = SLOAD v149(0x0)
    0x14c: v14c(0x1) = CONST 
    0x14e: v14e(0xa0) = CONST 
    0x150: v150(0x10000000000000000000000000000000000000000) = SHL v14e(0xa0), v14c(0x1)
    0x152: v152 = DIV v14b, v150(0x10000000000000000000000000000000000000000)
    0x153: v153(0xff) = CONST 
    0x155: v155 = AND v153(0xff), v152
    0x157: JUMP v8a(0x91)

    Begin block 0x91
    prev=[0x148], succ=[]
    =================================
    0x92: v92(0x40) = CONST 
    0x95: v95 = MLOAD v92(0x40)
    0x97: v97 = ISZERO v155
    0x98: v98 = ISZERO v97
    0x9a: MSTORE v95, v98
    0x9b: v9b = MLOAD v92(0x40)
    0x9f: v9f = SUB v95, v9b
    0xa0: va0(0x20) = CONST 
    0xa2: va2 = ADD va0(0x20), v9f
    0xa4: RETURN v9b, va2

}

function 0xb4(vb4arg0) private {
    Begin block 0xb4
    prev=[], succ=[0xc7, 0xfd]
    =================================
    0xb5: vb5(0x0) = CONST 
    0xb7: vb7 = SLOAD vb5(0x0)
    0xb8: vb8(0x1) = CONST 
    0xba: vba(0x1) = CONST 
    0xbc: vbc(0xa0) = CONST 
    0xbe: vbe(0x10000000000000000000000000000000000000000) = SHL vbc(0xa0), vba(0x1)
    0xbf: vbf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe(0x10000000000000000000000000000000000000000), vb8(0x1)
    0xc0: vc0 = AND vbf(0xffffffffffffffffffffffffffffffffffffffff), vb7
    0xc1: vc1 = CALLER 
    0xc2: vc2 = EQ vc1, vc0
    0xc3: vc3(0xfd) = CONST 
    0xc6: JUMPI vc3(0xfd), vc2

    Begin block 0xc7
    prev=[0xb4], succ=[]
    =================================
    0xc7: vc7(0x40) = CONST 
    0xc9: vc9 = MLOAD vc7(0x40)
    0xca: vca(0x461bcd) = CONST 
    0xce: vce(0xe5) = CONST 
    0xd0: vd0(0x8c379a000000000000000000000000000000000000000000000000000000000) = SHL vce(0xe5), vca(0x461bcd)
    0xd2: MSTORE vc9, vd0(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xd3: vd3(0x4) = CONST 
    0xd5: vd5 = ADD vd3(0x4), vc9
    0xd8: vd8(0x20) = CONST 
    0xda: vda = ADD vd8(0x20), vd5
    0xdd: vdd = SUB vda, vd5
    0xdf: MSTORE vd5, vdd
    0xe0: ve0(0x38) = CONST 
    0xe3: MSTORE vda, ve0(0x38)
    0xe4: ve4(0x20) = CONST 
    0xe6: ve6 = ADD ve4(0x20), vda
    0xe8: ve8(0x159) = CONST 
    0xeb: veb(0x38) = CONST 
    0xee: CODECOPY ve6, ve8(0x159), veb(0x38)
    0xef: vef(0x40) = CONST 
    0xf1: vf1 = ADD vef(0x40), ve6
    0xf5: vf5(0x40) = CONST 
    0xf7: vf7 = MLOAD vf5(0x40)
    0xfa: vfa = SUB vf1, vf7
    0xfc: REVERT vf7, vfa

    Begin block 0xfd
    prev=[0xb4], succ=[0x11d, 0x13e]
    =================================
    0xfe: vfe(0x40) = CONST 
    0x100: v100 = MLOAD vfe(0x40)
    0x101: v101 = CALLER 
    0x103: v103 = ADDRESS 
    0x104: v104 = BALANCE v103
    0x106: v106(0x0) = CONST 
    0x10d: v10d = GAS 
    0x10e: v10e = CALL v10d, v101, v104, v100, v106(0x0), v100, v106(0x0)
    0x113: v113 = RETURNDATASIZE 
    0x115: v115(0x0) = CONST 
    0x118: v118 = EQ v113, v115(0x0)
    0x119: v119(0x13e) = CONST 
    0x11c: JUMPI v119(0x13e), v118

    Begin block 0x11d
    prev=[0xfd], succ=[0x7b0]
    =================================
    0x11d: v11d(0x40) = CONST 
    0x11f: v11f = MLOAD v11d(0x40)
    0x122: v122(0x1f) = CONST 
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v122(0x1f)
    0x125: v125(0x3f) = CONST 
    0x127: v127 = RETURNDATASIZE 
    0x128: v128 = ADD v127, v125(0x3f)
    0x129: v129 = AND v128, v124(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x12b: v12b = ADD v11f, v129
    0x12c: v12c(0x40) = CONST 
    0x12e: MSTORE v12c(0x40), v12b
    0x12f: v12f = RETURNDATASIZE 
    0x131: MSTORE v11f, v12f
    0x132: v132 = RETURNDATASIZE 
    0x133: v133(0x0) = CONST 
    0x135: v135(0x20) = CONST 
    0x138: v138 = ADD v11f, v135(0x20)
    0x139: RETURNDATACOPY v138, v133(0x0), v132
    0x13a: v13a(0x7b0) = CONST 
    0x13d: JUMP v13a(0x7b0)

    Begin block 0x7b0
    prev=[0x11d], succ=[]
    =================================
    0x7b4: RETURNPRIVATE vb4arg0

    Begin block 0x13e
    prev=[0xfd], succ=[0x7d4]
    =================================
    0x13f: v13f(0x60) = CONST 
    0x3a8: v3a8(0x7d4) = CONST 
    0x3c8: JUMP v3a8(0x7d4)

    Begin block 0x7d4
    prev=[0x13e], succ=[]
    =================================
    0x7d8: RETURNPRIVATE vb4arg0

}

