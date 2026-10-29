// ---- Gigahorse recovered facts ----
// Contract: b04_contract_125
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x19, 0x118]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x0) = CONST 
    0x8: v8(0x0) = CONST 
    0xb: vb = CALLVALUE 
    0xc: vc(0x104c533c000) = CONST 
    0x13: v13 = EQ vc(0x104c533c000), vb
    0x14: v14 = ISZERO v13
    0x15: v15(0x118) = CONST 
    0x18: JUMPI v15(0x118), v14

    Begin block 0x19
    prev=[0x0], succ=[0x81, 0x8a]
    =================================
    0x19: v19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f: v2f = AND v8(0x0), v19(0xffffffffffffffffffffffffffffffffffffffff)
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
    prev=[0x19], succ=[]
    =================================
    0x81: v81 = RETURNDATASIZE 
    0x82: v82(0x0) = CONST 
    0x85: RETURNDATACOPY v82(0x0), v82(0x0), v81
    0x86: v86 = RETURNDATASIZE 
    0x87: v87(0x0) = CONST 
    0x89: REVERT v87(0x0), v86

    Begin block 0x8a
    prev=[0x19], succ=[0xd8, 0xe1]
    =================================
    0x8c: v8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2: va2 = AND v8(0x0), v8c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa3: va3(0x0) = CONST 
    0xa7: MSTORE va3(0x0), va2
    0xa8: va8(0x1) = CONST 
    0xaa: vaa(0x20) = CONST 
    0xac: MSTORE vaa(0x20), va8(0x1)
    0xad: vad(0x40) = CONST 
    0xb1: vb1 = SHA3 va3(0x0), vad(0x40)
    0xb2: vb2 = SLOAD vb1
    0xb4: vb4 = MLOAD vad(0x40)
    0xb8: vb8 = SUB vb2, v4a
    0xbc: vbc = ISZERO vb8
    0xbd: vbd(0x8fc) = CONST 
    0xc0: vc0 = MUL vbd(0x8fc), vbc
    0xcb: vcb = CALL vc0, va2, vb8, vb4, va3(0x0), vb4, va3(0x0)
    0xd1: vd1 = ISZERO vcb
    0xd3: vd3 = ISZERO vd1
    0xd4: vd4(0xe1) = CONST 
    0xd7: JUMPI vd4(0xe1), vd3

    Begin block 0xd8
    prev=[0x8a], succ=[]
    =================================
    0xd8: vd8 = RETURNDATASIZE 
    0xd9: vd9(0x0) = CONST 
    0xdc: RETURNDATACOPY vd9(0x0), vd9(0x0), vd8
    0xdd: vdd = RETURNDATASIZE 
    0xde: vde(0x0) = CONST 
    0xe0: REVERT vde(0x0), vdd

    Begin block 0xe1
    prev=[0x8a], succ=[0x202]
    =================================
    0xe3: ve3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9: vf9 = AND v8(0x0), ve3(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa: vfa(0x0) = CONST 
    0xfe: MSTORE vfa(0x0), vf9
    0xff: vff(0x20) = CONST 
    0x103: MSTORE vff(0x20), vfa(0x0)
    0x104: v104(0x40) = CONST 
    0x108: v108 = SHA3 vfa(0x0), v104(0x40)
    0x10b: SSTORE v108, vfa(0x0)
    0x10c: v10c(0x1) = CONST 
    0x110: MSTORE vff(0x20), v10c(0x1)
    0x112: v112 = SHA3 vfa(0x0), v104(0x40)
    0x113: SSTORE v112, vfa(0x0)
    0x114: v114(0x202) = CONST 
    0x117: JUMP v114(0x202)

    Begin block 0x202
    prev=[0xe1, 0x1cb], succ=[]
    =================================
    0x207: STOP 

    Begin block 0x118
    prev=[0x0], succ=[0x131, 0x1cb]
    =================================
    0x119: v119 = CALLER 
    0x11a: v11a(0x0) = CONST 
    0x11e: MSTORE v11a(0x0), v119
    0x11f: v11f(0x1) = CONST 
    0x121: v121(0x20) = CONST 
    0x123: MSTORE v121(0x20), v11f(0x1)
    0x124: v124(0x40) = CONST 
    0x127: v127 = SHA3 v11a(0x0), v124(0x40)
    0x128: v128 = SLOAD v127
    0x12c: v12c = ISZERO v128
    0x12d: v12d(0x1cb) = CONST 
    0x130: JUMPI v12d(0x1cb), v12c

    Begin block 0x131
    prev=[0x118], succ=[0x175, 0x176]
    =================================
    0x131: v131(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x147: v147 = AND v119, v131(0xffffffffffffffffffffffffffffffffffffffff)
    0x148: v148(0x0) = CONST 
    0x14c: MSTORE v148(0x0), v147
    0x14d: v14d(0x20) = CONST 
    0x151: MSTORE v14d(0x20), v148(0x0)
    0x152: v152(0x40) = CONST 
    0x156: v156 = SHA3 v148(0x0), v152(0x40)
    0x157: v157 = SLOAD v156
    0x158: v158(0x1) = CONST 
    0x15c: MSTORE v14d(0x20), v158(0x1)
    0x15f: v15f = SHA3 v148(0x0), v152(0x40)
    0x160: v160 = SLOAD v15f
    0x161: v161(0x15180) = CONST 
    0x166: v166 = TIMESTAMP 
    0x167: v167 = SUB v166, v157
    0x169: v169(0x64) = CONST 
    0x16c: v16c = DIV v160, v169(0x64)
    0x16d: v16d = MUL v16c, v167
    0x16f: v16f(0x0) = ISZERO v161(0x15180)
    0x170: v170(0x1) = ISZERO v16f(0x0)
    0x171: v171(0x176) = CONST 
    0x174: JUMPI v171(0x176), v170(0x1)

    Begin block 0x175
    prev=[0x131], succ=[]
    =================================
    0x175: THROW 

    Begin block 0x176
    prev=[0x131], succ=[0x183, 0x186]
    =================================
    0x177: v177 = DIV v16d, v161(0x15180)
    0x17a: v17a = ADDRESS 
    0x17b: v17b = BALANCE v17a
    0x17d: v17d = GT v177, v17b
    0x17e: v17e = ISZERO v17d
    0x17f: v17f(0x186) = CONST 
    0x182: JUMPI v17f(0x186), v17e

    Begin block 0x183
    prev=[0x176], succ=[0x186]
    =================================
    0x184: v184 = ADDRESS 
    0x185: v185 = BALANCE v184
    0x464: v464(0x186) = CONST 
    0x484: JUMP v464(0x186)

    Begin block 0x186
    prev=[0x176, 0x183], succ=[0x1c0, 0x1c9]
    =================================
    0x186_0x0: v186_0 = PHI v177, v185
    0x187: v187(0x40) = CONST 
    0x189: v189 = MLOAD v187(0x40)
    0x18a: v18a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a0: v1a0 = AND v119, v18a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a3: v1a3 = ISZERO v186_0
    0x1a4: v1a4(0x8fc) = CONST 
    0x1a7: v1a7 = MUL v1a4(0x8fc), v1a3
    0x1ab: v1ab(0x0) = CONST 
    0x1b3: v1b3 = CALL v1a7, v1a0, v186_0, v189, v1ab(0x0), v189, v1ab(0x0)
    0x1b9: v1b9 = ISZERO v1b3
    0x1bb: v1bb = ISZERO v1b9
    0x1bc: v1bc(0x1c9) = CONST 
    0x1bf: JUMPI v1bc(0x1c9), v1bb

    Begin block 0x1c0
    prev=[0x186], succ=[]
    =================================
    0x1c0: v1c0 = RETURNDATASIZE 
    0x1c1: v1c1(0x0) = CONST 
    0x1c4: RETURNDATACOPY v1c1(0x0), v1c1(0x0), v1c0
    0x1c5: v1c5 = RETURNDATASIZE 
    0x1c6: v1c6(0x0) = CONST 
    0x1c8: REVERT v1c6(0x0), v1c5

    Begin block 0x1c9
    prev=[0x186], succ=[0x1cb]
    =================================
    0xe64: ve64(0x1cb) = CONST 
    0xe84: JUMP ve64(0x1cb)

    Begin block 0x1cb
    prev=[0x118, 0x1c9], succ=[0x202]
    =================================
    0x1cc: v1cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e2: v1e2 = AND v119, v1cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e3: v1e3(0x0) = CONST 
    0x1e7: MSTORE v1e3(0x0), v1e2
    0x1e8: v1e8(0x20) = CONST 
    0x1ec: MSTORE v1e8(0x20), v1e3(0x0)
    0x1ed: v1ed(0x40) = CONST 
    0x1f1: v1f1 = SHA3 v1e3(0x0), v1ed(0x40)
    0x1f2: v1f2 = TIMESTAMP 
    0x1f4: SSTORE v1f1, v1f2
    0x1f5: v1f5(0x1) = CONST 
    0x1f9: MSTORE v1e8(0x20), v1f5(0x1)
    0x1fb: v1fb = SHA3 v1e3(0x0), v1ed(0x40)
    0x1fd: v1fd = SLOAD v1fb
    0x1fe: v1fe = CALLVALUE 
    0x1ff: v1ff = ADD v1fe, v1fd
    0x201: SSTORE v1fb, v1ff
    0x1864: v1864(0x202) = CONST 
    0x1884: JUMP v1864(0x202)

}

