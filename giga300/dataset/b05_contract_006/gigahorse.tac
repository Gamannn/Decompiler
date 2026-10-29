// ---- Gigahorse recovered facts ----
// Contract: b05_contract_006
// Public functions (8):
//   amountContributedForBlueTeam()  [0x300016f]
//   amountContributedForRedTeam()  [0x827c0241]
//   beneficiary()  [0x38af3eed]
//   claimDonation()  [0x2f4a9f85]
//   contributeBlue()  [0xd10637a5]
//   contributeRed()  [0x22e53ecb]
//   fallback()  [0x00000000]
//   whoIsWinning()  [0xb22a6c82]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x8c5c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3c5c: v3c5c(0x8c5c) = CONST 
    0x3c7c: JUMPI v3c5c(0x8c5c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x4e]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x38af3eed) = CONST 
    0x19: v19 = GT v14(0x38af3eed), v12
    0x1a: v1a(0x4e) = CONST 
    0x1d: JUMPI v1a(0x4e), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0xb45c]
    =================================
    0x1f: v1f(0x38af3eed) = CONST 
    0x24: v24 = EQ v1f(0x38af3eed), v12
    0x465c: v465c(0xb45c) = CONST 
    0x467c: JUMPI v465c(0xb45c), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0xbe5c]
    =================================
    0x2a: v2a(0x827c0241) = CONST 
    0x2f: v2f = EQ v2a(0x827c0241), v12
    0x505c: v505c(0xbe5c) = CONST 
    0x507c: JUMPI v505c(0xbe5c), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0xc85c]
    =================================
    0x35: v35(0xb22a6c82) = CONST 
    0x3a: v3a = EQ v35(0xb22a6c82), v12
    0x5a5c: v5a5c(0xc85c) = CONST 
    0x5a7c: JUMPI v5a5c(0xc85c), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0xd25c]
    =================================
    0x40: v40(0xd10637a5) = CONST 
    0x45: v45 = EQ v40(0xd10637a5), v12
    0x645c: v645c(0xd25c) = CONST 
    0x647c: JUMPI v645c(0xd25c), v45

    Begin block 0x4a
    prev=[0x3f], succ=[]
    =================================
    0x4a: v4a(0x70) = CONST 
    0x4d: JUMP v4a(0x70)

    Begin block 0xd25c
    prev=[0x3f], succ=[]
    =================================
    0xd27c: vd27c(0x12f) = CONST 
    0xd29c: CALLPRIVATE vd27c(0x12f)

    Begin block 0xc85c
    prev=[0x34], succ=[]
    =================================
    0xc87c: vc87c(0x11a) = CONST 
    0xc89c: CALLPRIVATE vc87c(0x11a)

    Begin block 0xbe5c
    prev=[0x29], succ=[]
    =================================
    0xbe7c: vbe7c(0x105) = CONST 
    0xbe9c: CALLPRIVATE vbe7c(0x105)

    Begin block 0xb45c
    prev=[0x1e], succ=[]
    =================================
    0xb47c: vb47c(0xd4) = CONST 
    0xb49c: CALLPRIVATE vb47c(0xd4)

    Begin block 0x4e
    prev=[0xd], succ=[0x5a, 0x965c]
    =================================
    0x50: v50(0x300016f) = CONST 
    0x55: v55 = EQ v50(0x300016f), v12
    0x6e5c: v6e5c(0x965c) = CONST 
    0x6e7c: JUMPI v6e5c(0x965c), v55

    Begin block 0x5a
    prev=[0x4e], succ=[0x65, 0xa05c]
    =================================
    0x5b: v5b(0x22e53ecb) = CONST 
    0x60: v60 = EQ v5b(0x22e53ecb), v12
    0x785c: v785c(0xa05c) = CONST 
    0x787c: JUMPI v785c(0xa05c), v60

    Begin block 0x65
    prev=[0x5a], succ=[0xaa5c, 0x8c5c]
    =================================
    0x66: v66(0x2f4a9f85) = CONST 
    0x6b: v6b = EQ v66(0x2f4a9f85), v12
    0x825c: v825c(0xaa5c) = CONST 
    0x827c: JUMPI v825c(0xaa5c), v6b

    Begin block 0xaa5c
    prev=[0x65], succ=[]
    =================================
    0xaa7c: vaa7c(0xbf) = CONST 
    0xaa9c: CALLPRIVATE vaa7c(0xbf)

    Begin block 0x8c5c
    prev=[0x0, 0x65], succ=[]
    =================================
    0x8c7c: v8c7c(0x70) = CONST 
    0x8c9c: CALLPRIVATE v8c7c(0x70)

    Begin block 0xa05c
    prev=[0x5a], succ=[]
    =================================
    0xa07c: va07c(0xb7) = CONST 
    0xa09c: CALLPRIVATE va07c(0xb7)

    Begin block 0x965c
    prev=[0x4e], succ=[]
    =================================
    0x967c: v967c(0x90) = CONST 
    0x969c: CALLPRIVATE v967c(0x90)

}

function amountContributedForRedTeam()() public {
    Begin block 0x105
    prev=[], succ=[0x10d, 0x111]
    =================================
    0x106: v106 = CALLVALUE 
    0x108: v108 = ISZERO v106
    0x109: v109(0x111) = CONST 
    0x10c: JUMPI v109(0x111), v108

    Begin block 0x10d
    prev=[0x105], succ=[]
    =================================
    0x10d: v10d(0x0) = CONST 
    0x110: REVERT v10d(0x0), v10d(0x0)

    Begin block 0x111
    prev=[0x105], succ=[0x194]
    =================================
    0x113: v113(0x1d34) = CONST 
    0x116: v116(0x194) = CONST 
    0x119: JUMP v116(0x194)

    Begin block 0x194
    prev=[0x111], succ=[0x1d34]
    =================================
    0x195: v195(0x2) = CONST 
    0x197: v197 = SLOAD v195(0x2)
    0x199: JUMP v113(0x1d34)

    Begin block 0x1d34
    prev=[0x194], succ=[]
    =================================
    0x1d35: v1d35(0x40) = CONST 
    0x1d38: v1d38 = MLOAD v1d35(0x40)
    0x1d3b: MSTORE v1d38, v197
    0x1d3c: v1d3c = MLOAD v1d35(0x40)
    0x1d40: v1d40 = SUB v1d38, v1d3c
    0x1d41: v1d41(0x20) = CONST 
    0x1d43: v1d43 = ADD v1d41(0x20), v1d40
    0x1d45: RETURN v1d3c, v1d43

}

function whoIsWinning()() public {
    Begin block 0x11a
    prev=[], succ=[0x122, 0x126]
    =================================
    0x11b: v11b = CALLVALUE 
    0x11d: v11d = ISZERO v11b
    0x11e: v11e(0x126) = CONST 
    0x121: JUMPI v11e(0x126), v11d

    Begin block 0x122
    prev=[0x11a], succ=[]
    =================================
    0x122: v122(0x0) = CONST 
    0x125: REVERT v122(0x0), v122(0x0)

    Begin block 0x126
    prev=[0x11a], succ=[0x1d65]
    =================================
    0x128: v128(0x1d65) = CONST 
    0x12b: v12b(0x19a) = CONST 
    0x12e: v12e_0 = CALLPRIVATE v12b(0x19a), v128(0x1d65)

    Begin block 0x1d65
    prev=[0x126], succ=[]
    =================================
    0x1d66: v1d66(0x40) = CONST 
    0x1d69: v1d69 = MLOAD v1d66(0x40)
    0x1d6c: MSTORE v1d69, v12e_0
    0x1d6d: v1d6d = MLOAD v1d66(0x40)
    0x1d71: v1d71 = SUB v1d69, v1d6d
    0x1d72: v1d72(0x20) = CONST 
    0x1d74: v1d74 = ADD v1d72(0x20), v1d71
    0x1d76: RETURN v1d6d, v1d74

}

function contributeBlue()() public {
    Begin block 0x12f
    prev=[], succ=[0x1cb]
    =================================
    0x130: v130(0x1d96) = CONST 
    0x133: v133(0x1cb) = CONST 
    0x136: JUMP v133(0x1cb)

    Begin block 0x1cb
    prev=[0x12f], succ=[0x1d96]
    =================================
    0x1cc: v1cc(0x1) = CONST 
    0x1cf: v1cf = SLOAD v1cc(0x1)
    0x1d0: v1d0 = CALLVALUE 
    0x1d1: v1d1 = ADD v1d0, v1cf
    0x1d3: SSTORE v1cc(0x1), v1d1
    0x1d4: JUMP v130(0x1d96)

    Begin block 0x1d96
    prev=[0x1cb], succ=[]
    =================================
    0x1d97: STOP 

}

function 0x147(v147arg0) private {
    Begin block 0x147
    prev=[], succ=[0x179, 0x182]
    =================================
    0x148: v148(0x0) = CONST 
    0x14b: v14b = SLOAD v148(0x0)
    0x14c: v14c(0x40) = CONST 
    0x14e: v14e = MLOAD v14c(0x40)
    0x14f: v14f(0x1) = CONST 
    0x151: v151(0x1) = CONST 
    0x153: v153(0xa0) = CONST 
    0x155: v155(0x10000000000000000000000000000000000000000) = SHL v153(0xa0), v151(0x1)
    0x156: v156(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155(0x10000000000000000000000000000000000000000), v14f(0x1)
    0x159: v159 = AND v14b, v156(0xffffffffffffffffffffffffffffffffffffffff)
    0x15b: v15b = ADDRESS 
    0x15c: v15c = BALANCE v15b
    0x15e: v15e = ISZERO v15c
    0x15f: v15f(0x8fc) = CONST 
    0x162: v162 = MUL v15f(0x8fc), v15e
    0x16c: v16c = CALL v162, v159, v15c, v14e, v148(0x0), v14e, v148(0x0)
    0x172: v172 = ISZERO v16c
    0x174: v174 = ISZERO v172
    0x175: v175(0x182) = CONST 
    0x178: JUMPI v175(0x182), v174

    Begin block 0x179
    prev=[0x147], succ=[]
    =================================
    0x179: v179 = RETURNDATASIZE 
    0x17a: v17a(0x0) = CONST 
    0x17d: RETURNDATACOPY v17a(0x0), v17a(0x0), v179
    0x17e: v17e = RETURNDATASIZE 
    0x17f: v17f(0x0) = CONST 
    0x181: REVERT v17f(0x0), v17e

    Begin block 0x182
    prev=[0x147], succ=[]
    =================================
    0x184: RETURNPRIVATE v147arg0

}

function 0x19a(v19aarg0) private {
    Begin block 0x19a
    prev=[], succ=[0x1a9, 0x1b0]
    =================================
    0x19b: v19b(0x0) = CONST 
    0x19d: v19d(0x2) = CONST 
    0x19f: v19f = SLOAD v19d(0x2)
    0x1a0: v1a0(0x1) = CONST 
    0x1a2: v1a2 = SLOAD v1a0(0x1)
    0x1a3: v1a3 = GT v1a2, v19f
    0x1a4: v1a4 = ISZERO v1a3
    0x1a5: v1a5(0x1b0) = CONST 
    0x1a8: JUMPI v1a5(0x1b0), v1a4

    Begin block 0x1a9
    prev=[0x19a], succ=[0x1db7]
    =================================
    0x1aa: v1aa(0x1) = CONST 
    0x1ac: v1ac(0x1db7) = CONST 
    0x1af: JUMP v1ac(0x1db7)

    Begin block 0x1db7
    prev=[0x1a9], succ=[]
    =================================
    0x1db9: RETURNPRIVATE v19aarg0, v1aa(0x1)

    Begin block 0x1b0
    prev=[0x19a], succ=[0x1bd, 0x1c4]
    =================================
    0x1b1: v1b1(0x2) = CONST 
    0x1b3: v1b3 = SLOAD v1b1(0x2)
    0x1b4: v1b4(0x1) = CONST 
    0x1b6: v1b6 = SLOAD v1b4(0x1)
    0x1b7: v1b7 = LT v1b6, v1b3
    0x1b8: v1b8 = ISZERO v1b7
    0x1b9: v1b9(0x1c4) = CONST 
    0x1bc: JUMPI v1b9(0x1c4), v1b8

    Begin block 0x1bd
    prev=[0x1b0], succ=[0x1dd9]
    =================================
    0x1be: v1be(0x2) = CONST 
    0x1c0: v1c0(0x1dd9) = CONST 
    0x1c3: JUMP v1c0(0x1dd9)

    Begin block 0x1dd9
    prev=[0x1bd], succ=[]
    =================================
    0x1ddb: RETURNPRIVATE v19aarg0, v1be(0x2)

    Begin block 0x1c4
    prev=[0x1b0], succ=[0x1dfb]
    =================================
    0x1c6: v1c6(0x0) = CONST 
    0xe20: ve20(0x1dfb) = CONST 
    0xe40: JUMP ve20(0x1dfb)

    Begin block 0x1dfb
    prev=[0x1c4], succ=[]
    =================================
    0x1dfd: RETURNPRIVATE v19aarg0, v1c6(0x0)

}

function fallback()() public {
    Begin block 0x70
    prev=[], succ=[0x79, 0x85]
    =================================
    0x71: v71(0x2) = CONST 
    0x73: v73 = CALLVALUE 
    0x74: v74 = MOD v73, v71(0x2)
    0x75: v75(0x85) = CONST 
    0x78: JUMPI v75(0x85), v74

    Begin block 0x79
    prev=[0x70], succ=[0x1ca0]
    =================================
    0x79: v79(0x2) = CONST 
    0x7c: v7c = SLOAD v79(0x2)
    0x7d: v7d = CALLVALUE 
    0x7e: v7e = ADD v7d, v7c
    0x80: SSTORE v79(0x2), v7e
    0x81: v81(0x1ca0) = CONST 
    0x84: JUMP v81(0x1ca0)

    Begin block 0x1ca0
    prev=[0x79], succ=[]
    =================================
    0x1ca1: STOP 

    Begin block 0x85
    prev=[0x70], succ=[0x1e1d]
    =================================
    0x86: v86(0x1) = CONST 
    0x89: v89 = SLOAD v86(0x1)
    0x8a: v8a = CALLVALUE 
    0x8b: v8b = ADD v8a, v89
    0x8d: SSTORE v86(0x1), v8b
    0x420: v420(0x1e1d) = CONST 
    0x440: JUMP v420(0x1e1d)

    Begin block 0x1e1d
    prev=[0x85], succ=[]
    =================================
    0x1e1e: STOP 

}

function amountContributedForBlueTeam()() public {
    Begin block 0x90
    prev=[], succ=[0x98, 0x9c]
    =================================
    0x91: v91 = CALLVALUE 
    0x93: v93 = ISZERO v91
    0x94: v94(0x9c) = CONST 
    0x97: JUMPI v94(0x9c), v93

    Begin block 0x98
    prev=[0x90], succ=[]
    =================================
    0x98: v98(0x0) = CONST 
    0x9b: REVERT v98(0x0), v98(0x0)

    Begin block 0x9c
    prev=[0x90], succ=[0x137]
    =================================
    0x9e: v9e(0x1cc1) = CONST 
    0xa1: va1(0x137) = CONST 
    0xa4: JUMP va1(0x137)

    Begin block 0x137
    prev=[0x9c], succ=[0x1cc1]
    =================================
    0x138: v138(0x1) = CONST 
    0x13a: v13a = SLOAD v138(0x1)
    0x13c: JUMP v9e(0x1cc1)

    Begin block 0x1cc1
    prev=[0x137], succ=[]
    =================================
    0x1cc2: v1cc2(0x40) = CONST 
    0x1cc5: v1cc5 = MLOAD v1cc2(0x40)
    0x1cc8: MSTORE v1cc5, v13a
    0x1cc9: v1cc9 = MLOAD v1cc2(0x40)
    0x1ccd: v1ccd = SUB v1cc5, v1cc9
    0x1cce: v1cce(0x20) = CONST 
    0x1cd0: v1cd0 = ADD v1cce(0x20), v1ccd
    0x1cd2: RETURN v1cc9, v1cd0

}

function contributeRed()() public {
    Begin block 0xb7
    prev=[], succ=[0x13d]
    =================================
    0xb8: vb8(0x1cf2) = CONST 
    0xbb: vbb(0x13d) = CONST 
    0xbe: JUMP vbb(0x13d)

    Begin block 0x13d
    prev=[0xb7], succ=[0x1cf2]
    =================================
    0x13e: v13e(0x2) = CONST 
    0x141: v141 = SLOAD v13e(0x2)
    0x142: v142 = CALLVALUE 
    0x143: v143 = ADD v142, v141
    0x145: SSTORE v13e(0x2), v143
    0x146: JUMP vb8(0x1cf2)

    Begin block 0x1cf2
    prev=[0x13d], succ=[]
    =================================
    0x1cf3: STOP 

}

function claimDonation()() public {
    Begin block 0xbf
    prev=[], succ=[0xc7, 0xcb]
    =================================
    0xc0: vc0 = CALLVALUE 
    0xc2: vc2 = ISZERO vc0
    0xc3: vc3(0xcb) = CONST 
    0xc6: JUMPI vc3(0xcb), vc2

    Begin block 0xc7
    prev=[0xbf], succ=[]
    =================================
    0xc7: vc7(0x0) = CONST 
    0xca: REVERT vc7(0x0), vc7(0x0)

    Begin block 0xcb
    prev=[0xbf], succ=[0x1d13]
    =================================
    0xcd: vcd(0x1d13) = CONST 
    0xd0: vd0(0x147) = CONST 
    0xd3: CALLPRIVATE vd0(0x147), vcd(0x1d13)

    Begin block 0x1d13
    prev=[0xcb], succ=[]
    =================================
    0x1d14: STOP 

}

function beneficiary()() public {
    Begin block 0xd4
    prev=[], succ=[0xe0, 0xdc]
    =================================
    0xd5: vd5 = CALLVALUE 
    0xd7: vd7 = ISZERO vd5
    0xd8: vd8(0xe0) = CONST 
    0xdb: JUMPI vd8(0xe0), vd7

    Begin block 0xe0
    prev=[0xd4], succ=[0x185]
    =================================
    0xe2: ve2(0xe9) = CONST 
    0xe5: ve5(0x185) = CONST 
    0xe8: JUMP ve5(0x185)

    Begin block 0x185
    prev=[0xe0], succ=[0xe9]
    =================================
    0x186: v186(0x0) = CONST 
    0x188: v188 = SLOAD v186(0x0)
    0x189: v189(0x1) = CONST 
    0x18b: v18b(0x1) = CONST 
    0x18d: v18d(0xa0) = CONST 
    0x18f: v18f(0x10000000000000000000000000000000000000000) = SHL v18d(0xa0), v18b(0x1)
    0x190: v190(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18f(0x10000000000000000000000000000000000000000), v189(0x1)
    0x191: v191 = AND v190(0xffffffffffffffffffffffffffffffffffffffff), v188
    0x193: JUMP ve2(0xe9)

    Begin block 0xe9
    prev=[0x185], succ=[]
    =================================
    0xea: vea(0x40) = CONST 
    0xed: ved = MLOAD vea(0x40)
    0xee: vee(0x1) = CONST 
    0xf0: vf0(0x1) = CONST 
    0xf2: vf2(0xa0) = CONST 
    0xf4: vf4(0x10000000000000000000000000000000000000000) = SHL vf2(0xa0), vf0(0x1)
    0xf5: vf5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf4(0x10000000000000000000000000000000000000000), vee(0x1)
    0xf8: vf8 = AND v191, vf5(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa: MSTORE ved, vf8
    0xfb: vfb = MLOAD vea(0x40)
    0xff: vff = SUB ved, vfb
    0x100: v100(0x20) = CONST 
    0x102: v102 = ADD v100(0x20), vff
    0x104: RETURN vfb, v102

    Begin block 0xdc
    prev=[0xd4], succ=[]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xdf: REVERT vdc(0x0), vdc(0x0)

}

