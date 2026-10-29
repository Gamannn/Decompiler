// ---- Gigahorse recovered facts ----
// Contract: b05_contract_178
// Public functions (3):
//   balanceOf(address)  [0x70a08231]
//   fallback()  [0x00000000]
//   paymentDue(address)  [0x366f2d86]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (1):
//   fallback() guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x304c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x124c: v124c(0x304c) = CONST 
    0x126c: JUMPI v124c(0x304c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3a4c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x366f2d86) = CONST 
    0x3b: v3b = EQ v34, v35(0x366f2d86)
    0x1c4c: v1c4c(0x3a4c) = CONST 
    0x1c6c: JUMPI v1c4c(0x3a4c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x304c, 0x444c]
    =================================
    0x41: v41(0x70a08231) = CONST 
    0x46: v46 = EQ v41(0x70a08231), v34
    0x264c: v264c(0x444c) = CONST 
    0x266c: JUMPI v264c(0x444c), v46

    Begin block 0x304c
    prev=[0x0, 0x40], succ=[]
    =================================
    0x306c: v306c(0x4b) = CONST 
    0x308c: CALLPRIVATE v306c(0x4b)

    Begin block 0x444c
    prev=[0x40], succ=[]
    =================================
    0x446c: v446c(0x147) = CONST 
    0x448c: CALLPRIVATE v446c(0x147)

    Begin block 0x3a4c
    prev=[0xd], succ=[]
    =================================
    0x3a6c: v3a6c(0x107) = CONST 
    0x3a8c: CALLPRIVATE v3a6c(0x107)

}

function paymentDue(address)() public {
    Begin block 0x107
    prev=[], succ=[0x10f, 0x113]
    =================================
    0x108: v108 = CALLVALUE 
    0x10a: v10a = ISZERO v108
    0x10b: v10b(0x113) = CONST 
    0x10e: JUMPI v10b(0x113), v10a

    Begin block 0x10f
    prev=[0x107], succ=[]
    =================================
    0x10f: v10f(0x0) = CONST 
    0x112: REVERT v10f(0x0), v10f(0x0)

    Begin block 0x113
    prev=[0x107], succ=[0x8d4]
    =================================
    0x115: v115(0x8d4) = CONST 
    0x118: v118(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d: v12d(0x4) = CONST 
    0x12f: v12f = CALLDATALOAD v12d(0x4)
    0x130: v130 = AND v12f, v118(0xffffffffffffffffffffffffffffffffffffffff)
    0x131: v131(0x175) = CONST 
    0x134: v134_0 = CALLPRIVATE v131(0x175), v130, v115(0x8d4)

    Begin block 0x8d4
    prev=[0x113], succ=[]
    =================================
    0x8d5: v8d5(0x40) = CONST 
    0x8d8: v8d8 = MLOAD v8d5(0x40)
    0x8db: MSTORE v8d8, v134_0
    0x8dc: v8dc = MLOAD v8d5(0x40)
    0x8e0: v8e0 = SUB v8d8, v8dc
    0x8e1: v8e1(0x20) = CONST 
    0x8e3: v8e3 = ADD v8e1(0x20), v8e0
    0x8e5: RETURN v8dc, v8e3

}

function balanceOf(address)() public {
    Begin block 0x147
    prev=[], succ=[0x14f, 0x153]
    =================================
    0x148: v148 = CALLVALUE 
    0x14a: v14a = ISZERO v148
    0x14b: v14b(0x153) = CONST 
    0x14e: JUMPI v14b(0x153), v14a

    Begin block 0x14f
    prev=[0x147], succ=[]
    =================================
    0x14f: v14f(0x0) = CONST 
    0x152: REVERT v14f(0x0), v14f(0x0)

    Begin block 0x153
    prev=[0x147], succ=[0x1ba]
    =================================
    0x155: v155(0x905) = CONST 
    0x158: v158(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d: v16d(0x4) = CONST 
    0x16f: v16f = CALLDATALOAD v16d(0x4)
    0x170: v170 = AND v16f, v158(0xffffffffffffffffffffffffffffffffffffffff)
    0x171: v171(0x1ba) = CONST 
    0x174: JUMP v171(0x1ba)

    Begin block 0x1ba
    prev=[0x153], succ=[0x905]
    =================================
    0x1bb: v1bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d0: v1d0 = AND v1bb(0xffffffffffffffffffffffffffffffffffffffff), v170
    0x1d1: v1d1(0x0) = CONST 
    0x1d5: MSTORE v1d1(0x0), v1d0
    0x1d6: v1d6(0x1) = CONST 
    0x1d8: v1d8(0x20) = CONST 
    0x1da: MSTORE v1d8(0x20), v1d6(0x1)
    0x1db: v1db(0x40) = CONST 
    0x1de: v1de = SHA3 v1d1(0x0), v1db(0x40)
    0x1df: v1df = SLOAD v1de
    0x1e1: JUMP v155(0x905)

    Begin block 0x905
    prev=[0x1ba], succ=[]
    =================================
    0x906: v906(0x40) = CONST 
    0x909: v909 = MLOAD v906(0x40)
    0x90c: MSTORE v909, v1df
    0x90d: v90d = MLOAD v906(0x40)
    0x911: v911 = SUB v909, v90d
    0x912: v912(0x20) = CONST 
    0x914: v914 = ADD v912(0x20), v911
    0x916: RETURN v90d, v914

}

function 0x175(v175arg0, v175arg1) private {
    Begin block 0x175
    prev=[], succ=[]
    =================================
    0x176: v176(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18b: v18b = AND v176(0xffffffffffffffffffffffffffffffffffffffff), v175arg0
    0x18c: v18c(0x0) = CONST 
    0x190: MSTORE v18c(0x0), v18b
    0x191: v191(0x2) = CONST 
    0x193: v193(0x20) = CONST 
    0x197: MSTORE v193(0x20), v191(0x2)
    0x198: v198(0x40) = CONST 
    0x19c: v19c = SHA3 v18c(0x0), v198(0x40)
    0x19d: v19d = SLOAD v19c
    0x19e: v19e(0x1) = CONST 
    0x1a2: MSTORE v193(0x20), v19e(0x1)
    0x1a5: v1a5 = SHA3 v18c(0x0), v198(0x40)
    0x1a6: v1a6 = SLOAD v1a5
    0x1a7: v1a7(0x1770) = CONST 
    0x1aa: v1aa = NUMBER 
    0x1ae: v1ae = SUB v1aa, v19d
    0x1af: v1af(0x64) = CONST 
    0x1b4: v1b4 = MUL v191(0x2), v1a6
    0x1b5: v1b5 = DIV v1b4, v1af(0x64)
    0x1b6: v1b6 = MUL v1b5, v1ae
    0x1b7: v1b7 = DIV v1b6, v1a7(0x1770)
    0x1b9: RETURNPRIVATE v175arg1, v1b7

}

function fallback()() public {
    Begin block 0x4b
    prev=[], succ=[0x8d, 0x96]
    =================================
    0x4c: v4c(0x0) = CONST 
    0x4e: v4e = SLOAD v4c(0x0)
    0x4f: v4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64: v64 = AND v4f(0xffffffffffffffffffffffffffffffffffffffff), v4e
    0x65: v65(0x8fc) = CONST 
    0x68: v68(0x14) = CONST 
    0x6a: v6a = CALLVALUE 
    0x6b: v6b = DIV v6a, v68(0x14)
    0x6e: v6e = ISZERO v6b
    0x6f: v6f = MUL v6e, v65(0x8fc)
    0x71: v71(0x40) = CONST 
    0x73: v73 = MLOAD v71(0x40)
    0x74: v74(0x0) = CONST 
    0x76: v76(0x40) = CONST 
    0x78: v78 = MLOAD v76(0x40)
    0x7b: v7b = SUB v73, v78
    0x80: v80 = CALL v6f, v64, v6b, v78, v7b, v78, v74(0x0)
    0x86: v86 = ISZERO v80
    0x88: v88 = ISZERO v86
    0x89: v89(0x96) = CONST 
    0x8c: JUMPI v89(0x96), v88

    Begin block 0x8d
    prev=[0x4b], succ=[]
    =================================
    0x8d: v8d = RETURNDATASIZE 
    0x8e: v8e(0x0) = CONST 
    0x91: RETURNDATACOPY v8e(0x0), v8e(0x0), v8d
    0x92: v92 = RETURNDATASIZE 
    0x93: v93(0x0) = CONST 
    0x95: REVERT v93(0x0), v92

    Begin block 0x96
    prev=[0x4b], succ=[0xad, 0xe3]
    =================================
    0x98: v98 = CALLER 
    0x99: v99(0x0) = CONST 
    0x9d: MSTORE v99(0x0), v98
    0x9e: v9e(0x1) = CONST 
    0xa0: va0(0x20) = CONST 
    0xa2: MSTORE va0(0x20), v9e(0x1)
    0xa3: va3(0x40) = CONST 
    0xa6: va6 = SHA3 v99(0x0), va3(0x40)
    0xa7: va7 = SLOAD va6
    0xa8: va8 = ISZERO va7
    0xa9: va9(0xe3) = CONST 
    0xac: JUMPI va9(0xe3), va8

    Begin block 0xad
    prev=[0x96], succ=[0xb9]
    =================================
    0xad: vad = CALLER 
    0xae: vae(0x8fc) = CONST 
    0xb1: vb1(0xb9) = CONST 
    0xb5: vb5(0x175) = CONST 
    0xb8: vb8_0 = CALLPRIVATE vb5(0x175), vad, vb1(0xb9)

    Begin block 0xb9
    prev=[0xad], succ=[0xd8, 0xe1]
    =================================
    0xba: vba(0x40) = CONST 
    0xbc: vbc = MLOAD vba(0x40)
    0xbe: vbe = ISZERO vb8_0
    0xc1: vc1 = MUL vae(0x8fc), vbe
    0xc3: vc3(0x0) = CONST 
    0xcb: vcb = CALL vc1, vad, vb8_0, vbc, vc3(0x0), vbc, vc3(0x0)
    0xd1: vd1 = ISZERO vcb
    0xd3: vd3 = ISZERO vd1
    0xd4: vd4(0xe1) = CONST 
    0xd7: JUMPI vd4(0xe1), vd3

    Begin block 0xd8
    prev=[0xb9], succ=[]
    =================================
    0xd8: vd8 = RETURNDATASIZE 
    0xd9: vd9(0x0) = CONST 
    0xdc: RETURNDATACOPY vd9(0x0), vd9(0x0), vd8
    0xdd: vdd = RETURNDATASIZE 
    0xde: vde(0x0) = CONST 
    0xe0: REVERT vde(0x0), vdd

    Begin block 0xe1
    prev=[0xb9], succ=[0xe3]
    =================================
    0x43a: v43a(0xe3) = CONST 
    0x45a: JUMP v43a(0xe3)

    Begin block 0xe3
    prev=[0x96, 0xe1], succ=[]
    =================================
    0xe4: ve4 = CALLER 
    0xe5: ve5(0x0) = CONST 
    0xe9: MSTORE ve5(0x0), ve4
    0xea: vea(0x2) = CONST 
    0xec: vec(0x20) = CONST 
    0xf0: MSTORE vec(0x20), vea(0x2)
    0xf1: vf1(0x40) = CONST 
    0xf5: vf5 = SHA3 ve5(0x0), vf1(0x40)
    0xf6: vf6 = NUMBER 
    0xf8: SSTORE vf5, vf6
    0xf9: vf9(0x1) = CONST 
    0xfd: MSTORE vec(0x20), vf9(0x1)
    0xff: vff = SHA3 ve5(0x0), vf1(0x40)
    0x101: v101 = SLOAD vff
    0x102: v102 = CALLVALUE 
    0x103: v103 = ADD v102, v101
    0x105: SSTORE vff, v103
    0x106: STOP 

}

