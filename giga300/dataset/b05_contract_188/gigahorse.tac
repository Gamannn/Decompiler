// ---- Gigahorse recovered facts ----
// Contract: b05_contract_188
// Public functions (2):
//   fallback()  [0x00000000]
//   withdraw()  [0x3ccfd60b]
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xdbf8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xc7f8: vc7f8(0xdbf8) = CONST 
    0xc818: JUMPI vc7f8(0xdbf8), v8

    Begin block 0xd
    prev=[0x0], succ=[0xdbf8, 0xe5f8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x3ccfd60b) = CONST 
    0x19: v19 = EQ v14(0x3ccfd60b), v12
    0xd1f8: vd1f8(0xe5f8) = CONST 
    0xd218: JUMPI vd1f8(0xe5f8), v19

    Begin block 0xdbf8
    prev=[0x0, 0xd], succ=[]
    =================================
    0xdc18: vdc18(0x1e) = CONST 
    0xdc38: CALLPRIVATE vdc18(0x1e)

    Begin block 0xe5f8
    prev=[0xd], succ=[]
    =================================
    0xe618: ve618(0xa7) = CONST 
    0xe638: CALLPRIVATE ve618(0xa7)

}

function fallback()() public {
    Begin block 0x1e
    prev=[], succ=[]
    =================================
    0x1f: v1f = NUMBER 
    0x20: v20(0x1) = CONST 
    0x22: v22(0x0) = CONST 
    0x24: v24 = CALLER 
    0x25: v25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a: v3a = AND v25(0xffffffffffffffffffffffffffffffffffffffff), v24
    0x3b: v3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50: v50 = AND v3b(0xffffffffffffffffffffffffffffffffffffffff), v3a
    0x52: MSTORE v22(0x0), v50
    0x53: v53(0x20) = CONST 
    0x55: v55(0x20) = ADD v53(0x20), v22(0x0)
    0x58: MSTORE v55(0x20), v20(0x1)
    0x59: v59(0x20) = CONST 
    0x5b: v5b(0x40) = ADD v59(0x20), v55(0x20)
    0x5c: v5c(0x0) = CONST 
    0x5e: v5e = SHA3 v5c(0x0), v5b(0x40)
    0x61: SSTORE v5e, v1f
    0x63: v63 = CALLVALUE 
    0x64: v64(0x0) = CONST 
    0x67: v67 = CALLER 
    0x68: v68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d: v7d = AND v68(0xffffffffffffffffffffffffffffffffffffffff), v67
    0x7e: v7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93: v93 = AND v7e(0xffffffffffffffffffffffffffffffffffffffff), v7d
    0x95: MSTORE v64(0x0), v93
    0x96: v96(0x20) = CONST 
    0x98: v98(0x20) = ADD v96(0x20), v64(0x0)
    0x9b: MSTORE v98(0x20), v64(0x0)
    0x9c: v9c(0x20) = CONST 
    0x9e: v9e(0x40) = ADD v9c(0x20), v98(0x20)
    0x9f: v9f(0x0) = CONST 
    0xa1: va1 = SHA3 v9f(0x0), v9e(0x40)
    0xa4: SSTORE va1, v63
    0xa6: STOP 

}

function withdraw()() public {
    Begin block 0xa7
    prev=[], succ=[0xaf, 0xb3]
    =================================
    0xa8: va8 = CALLVALUE 
    0xaa: vaa = ISZERO va8
    0xab: vab(0xb3) = CONST 
    0xae: JUMPI vab(0xb3), vaa

    Begin block 0xaf
    prev=[0xa7], succ=[]
    =================================
    0xaf: vaf(0x0) = CONST 
    0xb2: REVERT vaf(0x0), vaf(0x0)

    Begin block 0xb3
    prev=[0xa7], succ=[0xbc]
    =================================
    0xb5: vb5(0xbc) = CONST 
    0xb8: vb8(0xbe) = CONST 
    0xbb: CALLPRIVATE vb8(0xbe), vb5(0xbc)

    Begin block 0xbc
    prev=[0xb3], succ=[]
    =================================
    0xbd: STOP 

}

function 0xbe(vbearg0) private {
    Begin block 0xbe
    prev=[], succ=[0xf2, 0x142]
    =================================
    0xbf: vbf = CALLER 
    0xc0: vc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5: vd5 = AND vc0(0xffffffffffffffffffffffffffffffffffffffff), vbf
    0xd6: vd6 = ORIGIN 
    0xd7: vd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec: vec = AND vd7(0xffffffffffffffffffffffffffffffffffffffff), vd6
    0xed: ved = EQ vec, vd5
    0xee: vee(0x142) = CONST 
    0xf1: JUMPI vee(0x142), ved

    Begin block 0xf2
    prev=[0xbe], succ=[]
    =================================
    0xf2: vf2(0x40) = CONST 
    0xf4: vf4 = MLOAD vf2(0x40)
    0xf5: vf5(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x117: MSTORE vf4, vf5(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x118: v118(0x4) = CONST 
    0x11a: v11a = ADD v118(0x4), vf4
    0x11d: v11d(0x20) = CONST 
    0x11f: v11f = ADD v11d(0x20), v11a
    0x122: v122 = SUB v11f, v11a
    0x124: MSTORE v11a, v122
    0x125: v125(0x21) = CONST 
    0x128: MSTORE v11f, v125(0x21)
    0x129: v129(0x20) = CONST 
    0x12b: v12b = ADD v129(0x20), v11f
    0x12d: v12d(0x2a0) = CONST 
    0x130: v130(0x21) = CONST 
    0x133: CODECOPY v12b, v12d(0x2a0), v130(0x21)
    0x134: v134(0x40) = CONST 
    0x136: v136 = ADD v134(0x40), v12b
    0x13a: v13a(0x40) = CONST 
    0x13c: v13c = MLOAD v13a(0x40)
    0x13f: v13f = SUB v136, v13c
    0x141: REVERT v13c, v13f

    Begin block 0x142
    prev=[0xbe], succ=[0x191, 0x344c]
    =================================
    0x143: v143(0x0) = CONST 
    0x145: v145(0x1) = CONST 
    0x147: v147(0x0) = CONST 
    0x149: v149 = CALLER 
    0x14a: v14a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f: v15f = AND v14a(0xffffffffffffffffffffffffffffffffffffffff), v149
    0x160: v160(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x175: v175 = AND v160(0xffffffffffffffffffffffffffffffffffffffff), v15f
    0x177: MSTORE v147(0x0), v175
    0x178: v178(0x20) = CONST 
    0x17a: v17a(0x20) = ADD v178(0x20), v147(0x0)
    0x17d: MSTORE v17a(0x20), v145(0x1)
    0x17e: v17e(0x20) = CONST 
    0x180: v180(0x40) = ADD v17e(0x20), v17a(0x20)
    0x181: v181(0x0) = CONST 
    0x183: v183 = SHA3 v181(0x0), v180(0x40)
    0x184: v184 = SLOAD v183
    0x185: v185 = NUMBER 
    0x186: v186 = SUB v185, v184
    0x189: v189(0x64) = CONST 
    0x18c: v18c = GT v186, v189(0x64)
    0x18d: v18d(0x344c) = CONST 
    0x190: JUMPI v18d(0x344c), v18c

    Begin block 0x191
    prev=[0x142], succ=[0x1de, 0x1df]
    =================================
    0x191: v191(0x0) = CONST 
    0x193: v193(0x64) = CONST 
    0x196: v196(0x64) = CONST 
    0x198: v198 = ADD v196(0x64), v186
    0x199: v199(0x0) = CONST 
    0x19c: v19c = CALLER 
    0x19d: v19d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b2: v1b2 = AND v19d(0xffffffffffffffffffffffffffffffffffffffff), v19c
    0x1b3: v1b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c8: v1c8 = AND v1b3(0xffffffffffffffffffffffffffffffffffffffff), v1b2
    0x1ca: MSTORE v199(0x0), v1c8
    0x1cb: v1cb(0x20) = CONST 
    0x1cd: v1cd(0x20) = ADD v1cb(0x20), v199(0x0)
    0x1d0: MSTORE v1cd(0x20), v199(0x0)
    0x1d1: v1d1(0x20) = CONST 
    0x1d3: v1d3(0x40) = ADD v1d1(0x20), v1cd(0x20)
    0x1d4: v1d4(0x0) = CONST 
    0x1d6: v1d6 = SHA3 v1d4(0x0), v1d3(0x40)
    0x1d7: v1d7 = SLOAD v1d6
    0x1d8: v1d8 = MUL v1d7, v198
    0x1da: v1da(0x1df) = CONST 
    0x1dd: JUMPI v1da(0x1df), v193(0x64)

    Begin block 0x1de
    prev=[0x191], succ=[]
    =================================
    0x1de: THROW 

    Begin block 0x1df
    prev=[0x191], succ=[0x1ed, 0x209]
    =================================
    0x1e0: v1e0 = DIV v1d8, v193(0x64)
    0x1e3: v1e3(0x0) = CONST 
    0x1e6: v1e6 = GT v1e0, v1e3(0x0)
    0x1e8: v1e8 = ISZERO v1e6
    0x1e9: v1e9(0x209) = CONST 
    0x1ec: JUMPI v1e9(0x209), v1e8

    Begin block 0x1ed
    prev=[0x1df], succ=[0x209]
    =================================
    0x1ee: v1ee = ADDRESS 
    0x1ef: v1ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x204: v204 = AND v1ef(0xffffffffffffffffffffffffffffffffffffffff), v1ee
    0x205: v205 = BALANCE v204
    0x207: v207 = GT v1e0, v205
    0x208: v208 = ISZERO v207
    0x5f6: v5f6(0x209) = CONST 
    0x616: JUMP v5f6(0x209)

    Begin block 0x209
    prev=[0x1df, 0x1ed], succ=[0x20f, 0x346e]
    =================================
    0x209_0x0: v209_0 = PHI v1e6, v208
    0x20a: v20a = ISZERO v209_0
    0x20b: v20b(0x346e) = CONST 
    0x20e: JUMPI v20b(0x346e), v20a

    Begin block 0x20f
    prev=[0x209], succ=[0x24b, 0x254]
    =================================
    0x20f: v20f = CALLER 
    0x210: v210(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x225: v225 = AND v210(0xffffffffffffffffffffffffffffffffffffffff), v20f
    0x226: v226(0x8fc) = CONST 
    0x22c: v22c = ISZERO v1e0
    0x22d: v22d = MUL v22c, v226(0x8fc)
    0x22f: v22f(0x40) = CONST 
    0x231: v231 = MLOAD v22f(0x40)
    0x232: v232(0x0) = CONST 
    0x234: v234(0x40) = CONST 
    0x236: v236 = MLOAD v234(0x40)
    0x239: v239 = SUB v231, v236
    0x23e: v23e = CALL v22d, v225, v1e0, v236, v239, v236, v232(0x0)
    0x244: v244 = ISZERO v23e
    0x246: v246 = ISZERO v244
    0x247: v247(0x254) = CONST 
    0x24a: JUMPI v247(0x254), v246

    Begin block 0x24b
    prev=[0x20f], succ=[]
    =================================
    0x24b: v24b = RETURNDATASIZE 
    0x24c: v24c(0x0) = CONST 
    0x24f: RETURNDATACOPY v24c(0x0), v24c(0x0), v24b
    0x250: v250 = RETURNDATASIZE 
    0x251: v251(0x0) = CONST 
    0x253: REVERT v251(0x0), v250

    Begin block 0x254
    prev=[0x20f], succ=[0x4c0a]
    =================================
    0x256: v256(0x0) = CONST 
    0x259: v259(0x0) = CONST 
    0x25b: v25b = CALLER 
    0x25c: v25c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x271: v271 = AND v25c(0xffffffffffffffffffffffffffffffffffffffff), v25b
    0x272: v272(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x287: v287 = AND v272(0xffffffffffffffffffffffffffffffffffffffff), v271
    0x289: MSTORE v259(0x0), v287
    0x28a: v28a(0x20) = CONST 
    0x28c: v28c(0x20) = ADD v28a(0x20), v259(0x0)
    0x28f: MSTORE v28c(0x20), v256(0x0)
    0x290: v290(0x20) = CONST 
    0x292: v292(0x40) = ADD v290(0x20), v28c(0x20)
    0x293: v293(0x0) = CONST 
    0x295: v295 = SHA3 v293(0x0), v292(0x40)
    0x298: SSTORE v295, v256(0x0)
    0xff6: vff6(0x4c0a) = CONST 
    0x1016: JUMP vff6(0x4c0a)

    Begin block 0x4c0a
    prev=[0x254], succ=[0x63c8]
    =================================
    0x6366: v6366(0x63c8) = CONST 
    0x6386: JUMP v6366(0x63c8)

    Begin block 0x63c8
    prev=[0x4c0a], succ=[]
    =================================
    0x63ca: RETURNPRIVATE vbearg0

    Begin block 0x346e
    prev=[0x209], succ=[0x63ea]
    =================================
    0x4bca: v4bca(0x63ea) = CONST 
    0x4bea: JUMP v4bca(0x63ea)

    Begin block 0x63ea
    prev=[0x346e], succ=[]
    =================================
    0x63ec: RETURNPRIVATE vbearg0

    Begin block 0x344c
    prev=[0x142], succ=[]
    =================================
    0x344e: RETURNPRIVATE vbearg0

}

