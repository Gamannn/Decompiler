// ---- Gigahorse recovered facts ----
// Contract: b05_contract_140
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x46, 0x4f]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x6: MSTORE v2(0x40), v0(0x80)
    0x7: v7(0x0) = CONST 
    0xa: va = SLOAD v7(0x0)
    0xb: vb(0x14) = CONST 
    0xd: vd = CALLVALUE 
    0xe: ve = DIV vd, vb(0x14)
    0x12: v12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27: v27 = AND v12(0xffffffffffffffffffffffffffffffffffffffff), va
    0x29: v29(0x8fc) = CONST 
    0x2d: v2d = ISZERO ve
    0x2e: v2e = MUL v2d, v29(0x8fc)
    0x39: v39 = CALL v2e, v27, ve, v0(0x80), v7(0x0), v0(0x80), v7(0x0)
    0x3f: v3f = ISZERO v39
    0x41: v41 = ISZERO v3f
    0x42: v42(0x4f) = CONST 
    0x45: JUMPI v42(0x4f), v41

    Begin block 0x46
    prev=[0x0], succ=[]
    =================================
    0x46: v46 = RETURNDATASIZE 
    0x47: v47(0x0) = CONST 
    0x4a: RETURNDATACOPY v47(0x0), v47(0x0), v46
    0x4b: v4b = RETURNDATASIZE 
    0x4c: v4c(0x0) = CONST 
    0x4e: REVERT v4c(0x0), v4b

    Begin block 0x4f
    prev=[0x0], succ=[0x66, 0xe1]
    =================================
    0x51: v51 = CALLER 
    0x52: v52(0x0) = CONST 
    0x56: MSTORE v52(0x0), v51
    0x57: v57(0x1) = CONST 
    0x59: v59(0x20) = CONST 
    0x5b: MSTORE v59(0x20), v57(0x1)
    0x5c: v5c(0x40) = CONST 
    0x5f: v5f = SHA3 v52(0x0), v5c(0x40)
    0x60: v60 = SLOAD v5f
    0x61: v61 = ISZERO v60
    0x62: v62(0xe1) = CONST 
    0x65: JUMPI v62(0xe1), v61

    Begin block 0x66
    prev=[0x4f], succ=[0xd6, 0xdf]
    =================================
    0x66: v66 = CALLER 
    0x67: v67(0x0) = CONST 
    0x6b: MSTORE v67(0x0), v66
    0x6c: v6c(0x2) = CONST 
    0x6e: v6e(0x20) = CONST 
    0x72: MSTORE v6e(0x20), v6c(0x2)
    0x73: v73(0x40) = CONST 
    0x77: v77 = SHA3 v67(0x0), v73(0x40)
    0x78: v78 = SLOAD v77
    0x79: v79(0x1) = CONST 
    0x7d: MSTORE v6e(0x20), v79(0x1)
    0x80: v80 = SHA3 v67(0x0), v73(0x40)
    0x81: v81 = SLOAD v80
    0x85: v85(0x170c) = CONST 
    0x89: v89(0x64) = CONST 
    0x8b: v8b(0x5) = CONST 
    0x8f: v8f = MUL v81, v8b(0x5)
    0x90: v90 = DIV v8f, v89(0x64)
    0x91: v91 = NUMBER 
    0x95: v95 = SUB v91, v78
    0x96: v96 = MUL v95, v90
    0x97: v97 = DIV v96, v85(0x170c)
    0x9b: v9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0: vb0 = AND v9b(0xffffffffffffffffffffffffffffffffffffffff), v66
    0xb1: vb1(0x8fc) = CONST 
    0xb7: vb7 = ISZERO v97
    0xb8: vb8 = MUL vb7, vb1(0x8fc)
    0xba: vba(0x40) = CONST 
    0xbc: vbc = MLOAD vba(0x40)
    0xbd: vbd(0x0) = CONST 
    0xbf: vbf(0x40) = CONST 
    0xc1: vc1 = MLOAD vbf(0x40)
    0xc4: vc4 = SUB vbc, vc1
    0xc9: vc9 = CALL vb8, vb0, v97, vc1, vc4, vc1, vbd(0x0)
    0xcf: vcf = ISZERO vc9
    0xd1: vd1 = ISZERO vcf
    0xd2: vd2(0xdf) = CONST 
    0xd5: JUMPI vd2(0xdf), vd1

    Begin block 0xd6
    prev=[0x66], succ=[]
    =================================
    0xd6: vd6 = RETURNDATASIZE 
    0xd7: vd7(0x0) = CONST 
    0xda: RETURNDATACOPY vd7(0x0), vd7(0x0), vd6
    0xdb: vdb = RETURNDATASIZE 
    0xdc: vdc(0x0) = CONST 
    0xde: REVERT vdc(0x0), vdb

    Begin block 0xdf
    prev=[0x66], succ=[0xe1]
    =================================
    0x370: v370(0xe1) = CONST 
    0x390: JUMP v370(0xe1)

    Begin block 0xe1
    prev=[0x4f, 0xdf], succ=[0x121, 0x128]
    =================================
    0xe2: ve2 = CALLER 
    0xe3: ve3(0x0) = CONST 
    0xe7: MSTORE ve3(0x0), ve2
    0xe8: ve8(0x2) = CONST 
    0xea: vea(0x20) = CONST 
    0xee: MSTORE vea(0x20), ve8(0x2)
    0xef: vef(0x40) = CONST 
    0xf3: vf3 = SHA3 ve3(0x0), vef(0x40)
    0xf4: vf4 = NUMBER 
    0xf6: SSTORE vf3, vf4
    0xf7: vf7(0x1) = CONST 
    0xfb: MSTORE vea(0x20), vf7(0x1)
    0xfd: vfd = SHA3 ve3(0x0), vef(0x40)
    0xff: vff = SLOAD vfd
    0x100: v100 = CALLVALUE 
    0x101: v101 = ADD v100, vff
    0x103: SSTORE vfd, v101
    0x104: v104 = SLOAD ve3(0x0)
    0x105: v105(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a: v11a = AND v105(0xffffffffffffffffffffffffffffffffffffffff), v104
    0x11b: v11b = EQ v11a, ve2
    0x11d: v11d(0x128) = CONST 
    0x120: JUMPI v11d(0x128), v11b

    Begin block 0x121
    prev=[0xe1], succ=[0x128]
    =================================
    0x122: v122 = NUMBER 
    0x123: v123(0x663be0) = CONST 
    0x127: v127 = EQ v123(0x663be0), v122
    0xd70: vd70(0x128) = CONST 
    0xd90: JUMP vd70(0x128)

    Begin block 0x128
    prev=[0xe1, 0x121], succ=[0x12e, 0x178]
    =================================
    0x128_0x0: v128_0 = PHI v11b, v127
    0x129: v129 = ISZERO v128_0
    0x12a: v12a(0x178) = CONST 
    0x12d: JUMPI v12a(0x178), v129

    Begin block 0x12e
    prev=[0x128], succ=[0x16d, 0x176]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: v131 = SLOAD v12e(0x0)
    0x132: v132(0x40) = CONST 
    0x134: v134 = MLOAD v132(0x40)
    0x135: v135(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c: v14c = AND v131, v135(0xffffffffffffffffffffffffffffffffffffffff)
    0x14f: v14f(0x6f05b59d3b20000) = CONST 
    0x160: v160 = CALL v12e(0x0), v14c, v14f(0x6f05b59d3b20000), v134, v12e(0x0), v134, v12e(0x0)
    0x166: v166 = ISZERO v160
    0x168: v168 = ISZERO v166
    0x169: v169(0x176) = CONST 
    0x16c: JUMPI v169(0x176), v168

    Begin block 0x16d
    prev=[0x12e], succ=[]
    =================================
    0x16d: v16d = RETURNDATASIZE 
    0x16e: v16e(0x0) = CONST 
    0x171: RETURNDATACOPY v16e(0x0), v16e(0x0), v16d
    0x172: v172 = RETURNDATASIZE 
    0x173: v173(0x0) = CONST 
    0x175: REVERT v173(0x0), v172

    Begin block 0x176
    prev=[0x12e], succ=[0x178]
    =================================
    0x1770: v1770(0x178) = CONST 
    0x1790: JUMP v1770(0x178)

    Begin block 0x178
    prev=[0x128, 0x176], succ=[]
    =================================
    0x17c: STOP 

}

