// ---- Gigahorse recovered facts ----
// Contract: b05_contract_037
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x26, 0xfe]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5 = CALLER 
    0x6: v6(0x0) = CONST 
    0xa: MSTORE v6(0x0), v5
    0xb: vb(0x1) = CONST 
    0xd: vd(0x20) = CONST 
    0xf: MSTORE vd(0x20), vb(0x1)
    0x10: v10(0x40) = CONST 
    0x13: v13 = SHA3 v6(0x0), v10(0x40)
    0x14: v14 = SLOAD v13
    0x19: v19(0x104c533c000) = CONST 
    0x20: v20 = EQ v19(0x104c533c000), v14
    0x21: v21 = ISZERO v20
    0x22: v22(0xfe) = CONST 
    0x25: JUMPI v22(0xfe), v21

    Begin block 0x26
    prev=[0x0], succ=[0x81, 0x8a]
    =================================
    0x26: v26(0x1) = CONST 
    0x28: v28(0xa0) = CONST 
    0x2a: v2a(0x2) = CONST 
    0x2c: v2c(0x10000000000000000000000000000000000000000) = EXP v2a(0x2), v28(0xa0)
    0x2d: v2d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c(0x10000000000000000000000000000000000000000), v26(0x1)
    0x2f: v2f = AND v5, v2d(0xffffffffffffffffffffffffffffffffffffffff)
    0x30: v30(0x0) = CONST 
    0x34: MSTORE v30(0x0), v2f
    0x35: v35(0x1) = CONST 
    0x37: v37(0x20) = CONST 
    0x39: MSTORE v37(0x20), v35(0x1)
    0x3a: v3a(0x40) = CONST 
    0x3d: v3d = SHA3 v30(0x0), v3a(0x40)
    0x3e: v3e = SLOAD v3d
    0x3f: v3f(0x64) = CONST 
    0x42: v42(0xa) = CONST 
    0x44: v44 = MUL v42(0xa), v3e
    0x45: v45(0x40) = CONST 
    0x47: v47 = MLOAD v45(0x40)
    0x4a: v4a = DIV v44, v3f(0x64)
    0x4d: v4d(0x85889bbece41bf106675a9ae3b70ee78d86c1649) = CONST 
    0x64: v64 = ISZERO v4a
    0x65: v65(0x8fc) = CONST 
    0x68: v68 = MUL v65(0x8fc), v64
    0x6c: v6c(0x0) = CONST 
    0x74: v74 = CALL v68, v4d(0x85889bbece41bf106675a9ae3b70ee78d86c1649), v4a, v47, v6c(0x0), v47, v6c(0x0)
    0x7a: v7a = ISZERO v74
    0x7c: v7c = ISZERO v7a
    0x7d: v7d(0x8a) = CONST 
    0x80: JUMPI v7d(0x8a), v7c

    Begin block 0x81
    prev=[0x26], succ=[]
    =================================
    0x81: v81 = RETURNDATASIZE 
    0x82: v82(0x0) = CONST 
    0x85: RETURNDATACOPY v82(0x0), v82(0x0), v81
    0x86: v86 = RETURNDATASIZE 
    0x87: v87(0x0) = CONST 
    0x89: REVERT v87(0x0), v86

    Begin block 0x8a
    prev=[0x26], succ=[0xcb, 0xd4]
    =================================
    0x8c: v8c(0x1) = CONST 
    0x8e: v8e(0xa0) = CONST 
    0x90: v90(0x2) = CONST 
    0x92: v92(0x10000000000000000000000000000000000000000) = EXP v90(0x2), v8e(0xa0)
    0x93: v93(0xffffffffffffffffffffffffffffffffffffffff) = SUB v92(0x10000000000000000000000000000000000000000), v8c(0x1)
    0x95: v95 = AND v5, v93(0xffffffffffffffffffffffffffffffffffffffff)
    0x96: v96(0x0) = CONST 
    0x9a: MSTORE v96(0x0), v95
    0x9b: v9b(0x1) = CONST 
    0x9d: v9d(0x20) = CONST 
    0x9f: MSTORE v9d(0x20), v9b(0x1)
    0xa0: va0(0x40) = CONST 
    0xa4: va4 = SHA3 v96(0x0), va0(0x40)
    0xa5: va5 = SLOAD va4
    0xa7: va7 = MLOAD va0(0x40)
    0xab: vab = SUB va5, v4a
    0xaf: vaf = ISZERO vab
    0xb0: vb0(0x8fc) = CONST 
    0xb3: vb3 = MUL vb0(0x8fc), vaf
    0xbe: vbe = CALL vb3, v95, vab, va7, v96(0x0), va7, v96(0x0)
    0xc4: vc4 = ISZERO vbe
    0xc6: vc6 = ISZERO vc4
    0xc7: vc7(0xd4) = CONST 
    0xca: JUMPI vc7(0xd4), vc6

    Begin block 0xcb
    prev=[0x8a], succ=[]
    =================================
    0xcb: vcb = RETURNDATASIZE 
    0xcc: vcc(0x0) = CONST 
    0xcf: RETURNDATACOPY vcc(0x0), vcc(0x0), vcb
    0xd0: vd0 = RETURNDATASIZE 
    0xd1: vd1(0x0) = CONST 
    0xd3: REVERT vd1(0x0), vd0

    Begin block 0xd4
    prev=[0x8a], succ=[0x1c7]
    =================================
    0xd6: vd6(0x1) = CONST 
    0xd8: vd8(0xa0) = CONST 
    0xda: vda(0x2) = CONST 
    0xdc: vdc(0x10000000000000000000000000000000000000000) = EXP vda(0x2), vd8(0xa0)
    0xdd: vdd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdc(0x10000000000000000000000000000000000000000), vd6(0x1)
    0xdf: vdf = AND v5, vdd(0xffffffffffffffffffffffffffffffffffffffff)
    0xe0: ve0(0x0) = CONST 
    0xe4: MSTORE ve0(0x0), vdf
    0xe5: ve5(0x20) = CONST 
    0xe9: MSTORE ve5(0x20), ve0(0x0)
    0xea: vea(0x40) = CONST 
    0xee: vee = SHA3 ve0(0x0), vea(0x40)
    0xf1: SSTORE vee, ve0(0x0)
    0xf2: vf2(0x1) = CONST 
    0xf6: MSTORE ve5(0x20), vf2(0x1)
    0xf8: vf8 = SHA3 ve0(0x0), vea(0x40)
    0xf9: SSTORE vf8, ve0(0x0)
    0xfa: vfa(0x1c7) = CONST 
    0xfd: JUMP vfa(0x1c7)

    Begin block 0x1c7
    prev=[0xd4, 0x19d], succ=[]
    =================================
    0x1cc: STOP 

    Begin block 0xfe
    prev=[0x0], succ=[0x11d, 0x19d]
    =================================
    0xff: vff(0x1) = CONST 
    0x101: v101(0xa0) = CONST 
    0x103: v103(0x2) = CONST 
    0x105: v105(0x10000000000000000000000000000000000000000) = EXP v103(0x2), v101(0xa0)
    0x106: v106(0xffffffffffffffffffffffffffffffffffffffff) = SUB v105(0x10000000000000000000000000000000000000000), vff(0x1)
    0x108: v108 = AND v5, v106(0xffffffffffffffffffffffffffffffffffffffff)
    0x109: v109(0x0) = CONST 
    0x10d: MSTORE v109(0x0), v108
    0x10e: v10e(0x1) = CONST 
    0x110: v110(0x20) = CONST 
    0x112: MSTORE v110(0x20), v10e(0x1)
    0x113: v113(0x40) = CONST 
    0x116: v116 = SHA3 v109(0x0), v113(0x40)
    0x117: v117 = SLOAD v116
    0x118: v118 = ISZERO v117
    0x119: v119(0x19d) = CONST 
    0x11c: JUMPI v119(0x19d), v118

    Begin block 0x11d
    prev=[0xfe], succ=[0x154, 0x155]
    =================================
    0x11d: v11d(0x1) = CONST 
    0x11f: v11f(0xa0) = CONST 
    0x121: v121(0x2) = CONST 
    0x123: v123(0x10000000000000000000000000000000000000000) = EXP v121(0x2), v11f(0xa0)
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffff) = SUB v123(0x10000000000000000000000000000000000000000), v11d(0x1)
    0x126: v126 = AND v5, v124(0xffffffffffffffffffffffffffffffffffffffff)
    0x127: v127(0x0) = CONST 
    0x12b: MSTORE v127(0x0), v126
    0x12c: v12c(0x20) = CONST 
    0x130: MSTORE v12c(0x20), v127(0x0)
    0x131: v131(0x40) = CONST 
    0x135: v135 = SHA3 v127(0x0), v131(0x40)
    0x136: v136 = SLOAD v135
    0x137: v137(0x1) = CONST 
    0x13b: MSTORE v12c(0x20), v137(0x1)
    0x13e: v13e = SHA3 v127(0x0), v131(0x40)
    0x13f: v13f = SLOAD v13e
    0x140: v140(0x15180) = CONST 
    0x145: v145 = TIMESTAMP 
    0x146: v146 = SUB v145, v136
    0x148: v148(0x64) = CONST 
    0x14b: v14b = DIV v13f, v148(0x64)
    0x14c: v14c = MUL v14b, v146
    0x14e: v14e(0x0) = ISZERO v140(0x15180)
    0x14f: v14f(0x1) = ISZERO v14e(0x0)
    0x150: v150(0x155) = CONST 
    0x153: JUMPI v150(0x155), v14f(0x1)

    Begin block 0x154
    prev=[0x11d], succ=[]
    =================================
    0x154: THROW 

    Begin block 0x155
    prev=[0x11d], succ=[0x162, 0x165]
    =================================
    0x156: v156 = DIV v14c, v140(0x15180)
    0x159: v159 = ADDRESS 
    0x15a: v15a = BALANCE v159
    0x15c: v15c = GT v156, v15a
    0x15d: v15d = ISZERO v15c
    0x15e: v15e(0x165) = CONST 
    0x161: JUMPI v15e(0x165), v15d

    Begin block 0x162
    prev=[0x155], succ=[0x165]
    =================================
    0x163: v163 = ADDRESS 
    0x164: v164 = BALANCE v163
    0x410: v410(0x165) = CONST 
    0x430: JUMP v410(0x165)

    Begin block 0x165
    prev=[0x155, 0x162], succ=[0x192, 0x19b]
    =================================
    0x165_0x0: v165_0 = PHI v156, v164
    0x166: v166(0x40) = CONST 
    0x168: v168 = MLOAD v166(0x40)
    0x169: v169(0x1) = CONST 
    0x16b: v16b(0xa0) = CONST 
    0x16d: v16d(0x2) = CONST 
    0x16f: v16f(0x10000000000000000000000000000000000000000) = EXP v16d(0x2), v16b(0xa0)
    0x170: v170(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f(0x10000000000000000000000000000000000000000), v169(0x1)
    0x172: v172 = AND v5, v170(0xffffffffffffffffffffffffffffffffffffffff)
    0x175: v175 = ISZERO v165_0
    0x176: v176(0x8fc) = CONST 
    0x179: v179 = MUL v176(0x8fc), v175
    0x17d: v17d(0x0) = CONST 
    0x185: v185 = CALL v179, v172, v165_0, v168, v17d(0x0), v168, v17d(0x0)
    0x18b: v18b = ISZERO v185
    0x18d: v18d = ISZERO v18b
    0x18e: v18e(0x19b) = CONST 
    0x191: JUMPI v18e(0x19b), v18d

    Begin block 0x192
    prev=[0x165], succ=[]
    =================================
    0x192: v192 = RETURNDATASIZE 
    0x193: v193(0x0) = CONST 
    0x196: RETURNDATACOPY v193(0x0), v193(0x0), v192
    0x197: v197 = RETURNDATASIZE 
    0x198: v198(0x0) = CONST 
    0x19a: REVERT v198(0x0), v197

    Begin block 0x19b
    prev=[0x165], succ=[0x19d]
    =================================
    0xe10: ve10(0x19d) = CONST 
    0xe30: JUMP ve10(0x19d)

    Begin block 0x19d
    prev=[0xfe, 0x19b], succ=[0x1c7]
    =================================
    0x19e: v19e(0x1) = CONST 
    0x1a0: v1a0(0xa0) = CONST 
    0x1a2: v1a2(0x2) = CONST 
    0x1a4: v1a4(0x10000000000000000000000000000000000000000) = EXP v1a2(0x2), v1a0(0xa0)
    0x1a5: v1a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a4(0x10000000000000000000000000000000000000000), v19e(0x1)
    0x1a7: v1a7 = AND v5, v1a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a8: v1a8(0x0) = CONST 
    0x1ac: MSTORE v1a8(0x0), v1a7
    0x1ad: v1ad(0x20) = CONST 
    0x1b1: MSTORE v1ad(0x20), v1a8(0x0)
    0x1b2: v1b2(0x40) = CONST 
    0x1b6: v1b6 = SHA3 v1a8(0x0), v1b2(0x40)
    0x1b7: v1b7 = TIMESTAMP 
    0x1b9: SSTORE v1b6, v1b7
    0x1ba: v1ba(0x1) = CONST 
    0x1be: MSTORE v1ad(0x20), v1ba(0x1)
    0x1c0: v1c0 = SHA3 v1a8(0x0), v1b2(0x40)
    0x1c2: v1c2 = SLOAD v1c0
    0x1c3: v1c3 = CALLVALUE 
    0x1c4: v1c4 = ADD v1c3, v1c2
    0x1c6: SSTORE v1c0, v1c4
    0x1810: v1810(0x1c7) = CONST 
    0x1830: JUMP v1810(0x1c7)

}

