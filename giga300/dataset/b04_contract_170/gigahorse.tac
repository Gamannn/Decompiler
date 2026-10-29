// ---- Gigahorse recovered facts ----
// Contract: b04_contract_170
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x38, 0xb5]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x0) = CONST 
    0x8: v8 = SLOAD v5(0x0)
    0x9: v9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e: v1e = AND v9(0xffffffffffffffffffffffffffffffffffffffff), v8
    0x20: MSTORE v5(0x0), v1e
    0x21: v21(0x4) = CONST 
    0x23: v23(0x20) = CONST 
    0x25: MSTORE v23(0x20), v21(0x4)
    0x26: v26(0x40) = CONST 
    0x29: v29 = SHA3 v5(0x0), v26(0x40)
    0x2a: v2a = SLOAD v29
    0x2b: v2b(0x170c) = CONST 
    0x2e: v2e = NUMBER 
    0x32: v32 = SUB v2e, v2a
    0x33: v33 = LT v32, v2b(0x170c)
    0x34: v34(0xb5) = CONST 
    0x37: JUMPI v34(0xb5), v33

    Begin block 0x38
    prev=[0x0], succ=[0x82, 0x8b]
    =================================
    0x38: v38(0x0) = CONST 
    0x3a: v3a = SLOAD v38(0x0)
    0x3b: v3b(0x1) = CONST 
    0x3d: v3d = SLOAD v3b(0x1)
    0x3e: v3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55: v55 = AND v3e(0xffffffffffffffffffffffffffffffffffffffff), v3a
    0x57: v57(0x8fc) = CONST 
    0x5b: v5b(0x64) = CONST 
    0x5e: v5e = AND v3e(0xffffffffffffffffffffffffffffffffffffffff), v3d
    0x5f: v5f = BALANCE v5e
    0x60: v60 = DIV v5f, v5b(0x64)
    0x63: v63 = ISZERO v60
    0x64: v64 = MUL v63, v57(0x8fc)
    0x66: v66(0x40) = CONST 
    0x68: v68 = MLOAD v66(0x40)
    0x69: v69(0x0) = CONST 
    0x6b: v6b(0x40) = CONST 
    0x6d: v6d = MLOAD v6b(0x40)
    0x70: v70 = SUB v68, v6d
    0x75: v75 = CALL v64, v55, v60, v6d, v70, v6d, v69(0x0)
    0x7b: v7b = ISZERO v75
    0x7d: v7d = ISZERO v7b
    0x7e: v7e(0x8b) = CONST 
    0x81: JUMPI v7e(0x8b), v7d

    Begin block 0x82
    prev=[0x38], succ=[]
    =================================
    0x82: v82 = RETURNDATASIZE 
    0x83: v83(0x0) = CONST 
    0x86: RETURNDATACOPY v83(0x0), v83(0x0), v82
    0x87: v87 = RETURNDATASIZE 
    0x88: v88(0x0) = CONST 
    0x8a: REVERT v88(0x0), v87

    Begin block 0x8b
    prev=[0x38], succ=[0xb5]
    =================================
    0x8d: v8d(0x0) = CONST 
    0x90: v90 = SLOAD v8d(0x0)
    0x91: v91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6: va6 = AND v91(0xffffffffffffffffffffffffffffffffffffffff), v90
    0xa8: MSTORE v8d(0x0), va6
    0xa9: va9(0x4) = CONST 
    0xab: vab(0x20) = CONST 
    0xad: MSTORE vab(0x20), va9(0x4)
    0xae: vae(0x40) = CONST 
    0xb1: vb1 = SHA3 v8d(0x0), vae(0x40)
    0xb2: vb2 = NUMBER 
    0xb4: SSTORE vb1, vb2
    0x310: v310(0xb5) = CONST 
    0x330: JUMP v310(0xb5)

    Begin block 0xb5
    prev=[0x0, 0x8b], succ=[0xcb, 0x129]
    =================================
    0xb6: vb6 = CALLER 
    0xb7: vb7(0x0) = CONST 
    0xbb: MSTORE vb7(0x0), vb6
    0xbc: vbc(0x2) = CONST 
    0xbe: vbe(0x20) = CONST 
    0xc0: MSTORE vbe(0x20), vbc(0x2)
    0xc1: vc1(0x40) = CONST 
    0xc4: vc4 = SHA3 vb7(0x0), vc1(0x40)
    0xc5: vc5 = SLOAD vc4
    0xc6: vc6 = ISZERO vc5
    0xc7: vc7(0x129) = CONST 
    0xca: JUMPI vc7(0x129), vc6

    Begin block 0xcb
    prev=[0xb5], succ=[0x11e, 0x127]
    =================================
    0xcb: vcb = CALLER 
    0xcc: vcc(0x0) = CONST 
    0xd0: MSTORE vcc(0x0), vcb
    0xd1: vd1(0x3) = CONST 
    0xd3: vd3(0x20) = CONST 
    0xd7: MSTORE vd3(0x20), vd1(0x3)
    0xd8: vd8(0x40) = CONST 
    0xdc: vdc = SHA3 vcc(0x0), vd8(0x40)
    0xdd: vdd = SLOAD vdc
    0xde: vde(0x2) = CONST 
    0xe2: MSTORE vd3(0x20), vde(0x2)
    0xe5: ve5 = SHA3 vcc(0x0), vd8(0x40)
    0xe6: ve6 = SLOAD ve5
    0xe7: ve7(0x8fc) = CONST 
    0xeb: veb(0x170c) = CONST 
    0xef: vef(0x64) = CONST 
    0xf2: vf2 = DIV ve6, vef(0x64)
    0xf3: vf3 = NUMBER 
    0xf7: vf7 = SUB vf3, vdd
    0xf8: vf8 = MUL vf7, vf2
    0xf9: vf9(0x5) = CONST 
    0xfb: vfb = MUL vf9(0x5), vf8
    0xfc: vfc = DIV vfb, veb(0x170c)
    0xff: vff = ISZERO vfc
    0x100: v100 = MUL vff, ve7(0x8fc)
    0x102: v102(0x40) = CONST 
    0x104: v104 = MLOAD v102(0x40)
    0x105: v105(0x0) = CONST 
    0x107: v107(0x40) = CONST 
    0x109: v109 = MLOAD v107(0x40)
    0x10c: v10c = SUB v104, v109
    0x111: v111 = CALL v100, vcb, vfc, v109, v10c, v109, v105(0x0)
    0x117: v117 = ISZERO v111
    0x119: v119 = ISZERO v117
    0x11a: v11a(0x127) = CONST 
    0x11d: JUMPI v11a(0x127), v119

    Begin block 0x11e
    prev=[0xcb], succ=[]
    =================================
    0x11e: v11e = RETURNDATASIZE 
    0x11f: v11f(0x0) = CONST 
    0x122: RETURNDATACOPY v11f(0x0), v11f(0x0), v11e
    0x123: v123 = RETURNDATASIZE 
    0x124: v124(0x0) = CONST 
    0x126: REVERT v124(0x0), v123

    Begin block 0x127
    prev=[0xcb], succ=[0x129]
    =================================
    0xd10: vd10(0x129) = CONST 
    0xd30: JUMP vd10(0x129)

    Begin block 0x129
    prev=[0xb5, 0x127], succ=[]
    =================================
    0x12a: v12a = CALLER 
    0x12b: v12b(0x0) = CONST 
    0x12f: MSTORE v12b(0x0), v12a
    0x130: v130(0x3) = CONST 
    0x132: v132(0x20) = CONST 
    0x136: MSTORE v132(0x20), v130(0x3)
    0x137: v137(0x40) = CONST 
    0x13b: v13b = SHA3 v12b(0x0), v137(0x40)
    0x13c: v13c = NUMBER 
    0x13e: SSTORE v13b, v13c
    0x13f: v13f(0x2) = CONST 
    0x143: MSTORE v132(0x20), v13f(0x2)
    0x145: v145 = SHA3 v12b(0x0), v137(0x40)
    0x147: v147 = SLOAD v145
    0x148: v148 = CALLVALUE 
    0x149: v149 = ADD v148, v147
    0x14b: SSTORE v145, v149
    0x14c: STOP 

}

