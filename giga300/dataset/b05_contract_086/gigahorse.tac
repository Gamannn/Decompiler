// ---- Gigahorse recovered facts ----
// Contract: b05_contract_086
// Public functions (4):
//   ReturnEthToEthero()  [0x21141de0]
//   ethero()  [0xccfb3ce9]
//   fallback()  [0x00000000]
//   investFund()  [0x9abced4c]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x412c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x192c: v192c(0x412c) = CONST 
    0x194c: JUMPI v192c(0x412c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x4b2c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x21141de0) = CONST 
    0x3b: v3b = EQ v34, v35(0x21141de0)
    0x232c: v232c(0x4b2c) = CONST 
    0x234c: JUMPI v232c(0x4b2c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x552c]
    =================================
    0x41: v41(0x9abced4c) = CONST 
    0x46: v46 = EQ v41(0x9abced4c), v34
    0x2d2c: v2d2c(0x552c) = CONST 
    0x2d4c: JUMPI v2d2c(0x552c), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x412c, 0x5f2c]
    =================================
    0x4c: v4c(0xccfb3ce9) = CONST 
    0x51: v51 = EQ v4c(0xccfb3ce9), v34
    0x372c: v372c(0x5f2c) = CONST 
    0x374c: JUMPI v372c(0x5f2c), v51

    Begin block 0x412c
    prev=[0x0, 0x4b], succ=[]
    =================================
    0x414c: v414c(0x56) = CONST 
    0x416c: CALLPRIVATE v414c(0x56)

    Begin block 0x5f2c
    prev=[0x4b], succ=[]
    =================================
    0x5f4c: v5f4c(0xe5) = CONST 
    0x5f6c: CALLPRIVATE v5f4c(0xe5)

    Begin block 0x552c
    prev=[0x40], succ=[]
    =================================
    0x554c: v554c(0xbe) = CONST 
    0x556c: CALLPRIVATE v554c(0xbe)

    Begin block 0x4b2c
    prev=[0xd], succ=[]
    =================================
    0x4b4c: v4b4c(0x95) = CONST 
    0x4b6c: CALLPRIVATE v4b4c(0x95)

}

function 0x123(v123arg0) private {
    Begin block 0x123
    prev=[], succ=[0x146, 0x1ac]
    =================================
    0x124: v124(0x0) = CONST 
    0x127: v127 = SLOAD v124(0x0)
    0x12a: v12a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f: v13f = AND v12a(0xffffffffffffffffffffffffffffffffffffffff), v127
    0x140: v140 = CALLER 
    0x141: v141 = EQ v140, v13f
    0x142: v142(0x1ac) = CONST 
    0x145: JUMPI v142(0x1ac), v141

    Begin block 0x146
    prev=[0x123], succ=[]
    =================================
    0x146: v146(0x40) = CONST 
    0x149: v149 = MLOAD v146(0x40)
    0x14a: v14a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x16c: MSTORE v149, v14a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x16d: v16d(0x20) = CONST 
    0x16f: v16f(0x4) = CONST 
    0x172: v172 = ADD v149, v16f(0x4)
    0x173: MSTORE v172, v16d(0x20)
    0x174: v174(0xe) = CONST 
    0x176: v176(0x24) = CONST 
    0x179: v179 = ADD v149, v176(0x24)
    0x17a: MSTORE v179, v174(0xe)
    0x17b: v17b(0x4f6e6c79204865726f2063616c6c000000000000000000000000000000000000) = CONST 
    0x19c: v19c(0x44) = CONST 
    0x19f: v19f = ADD v149, v19c(0x44)
    0x1a0: MSTORE v19f, v17b(0x4f6e6c79204865726f2063616c6c000000000000000000000000000000000000)
    0x1a2: v1a2 = MLOAD v146(0x40)
    0x1a6: v1a6 = SUB v149, v1a2
    0x1a7: v1a7(0x64) = CONST 
    0x1a9: v1a9 = ADD v1a7(0x64), v1a6
    0x1ab: REVERT v1a2, v1a9

    Begin block 0x1ac
    prev=[0x123], succ=[0x1ba, 0x220]
    =================================
    0x1ae: v1ae(0x2) = CONST 
    0x1b0: v1b0 = SLOAD v1ae(0x2)
    0x1b1: v1b1 = ADDRESS 
    0x1b2: v1b2 = BALANCE v1b1
    0x1b5: v1b5 = GT v1b2, v1b0
    0x1b6: v1b6(0x220) = CONST 
    0x1b9: JUMPI v1b6(0x220), v1b5

    Begin block 0x1ba
    prev=[0x1ac], succ=[]
    =================================
    0x1ba: v1ba(0x40) = CONST 
    0x1bd: v1bd = MLOAD v1ba(0x40)
    0x1be: v1be(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1e0: MSTORE v1bd, v1be(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1e1: v1e1(0x20) = CONST 
    0x1e3: v1e3(0x4) = CONST 
    0x1e6: v1e6 = ADD v1bd, v1e3(0x4)
    0x1e9: MSTORE v1e6, v1e1(0x20)
    0x1ea: v1ea(0x24) = CONST 
    0x1ed: v1ed = ADD v1bd, v1ea(0x24)
    0x1ee: MSTORE v1ed, v1e1(0x20)
    0x1ef: v1ef(0x4e6f7420656e6f7567682066756e647320666f72207472616e73616374696f6e) = CONST 
    0x210: v210(0x44) = CONST 
    0x213: v213 = ADD v1bd, v210(0x44)
    0x214: MSTORE v213, v1ef(0x4e6f7420656e6f7567682066756e647320666f72207472616e73616374696f6e)
    0x216: v216 = MLOAD v1ba(0x40)
    0x21a: v21a = SUB v1bd, v216
    0x21b: v21b(0x64) = CONST 
    0x21d: v21d = ADD v21b(0x64), v21a
    0x21f: REVERT v216, v21d

    Begin block 0x220
    prev=[0x1ac], succ=[0x25a, 0x29a]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: v224 = SLOAD v221(0x0)
    0x225: v225(0x2) = CONST 
    0x227: v227 = SLOAD v225(0x2)
    0x228: v228(0x40) = CONST 
    0x22a: v22a = MLOAD v228(0x40)
    0x22b: v22b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x242: v242 = AND v224, v22b(0xffffffffffffffffffffffffffffffffffffffff)
    0x246: v246 = ADDRESS 
    0x247: v247 = BALANCE v246
    0x24f: v24f = CALL v227, v242, v247, v22a, v221(0x0), v22a, v221(0x0)
    0x255: v255 = ISZERO v24f
    0x256: v256(0x29a) = CONST 
    0x259: JUMPI v256(0x29a), v255

    Begin block 0x25a
    prev=[0x220], succ=[0xc60]
    =================================
    0x25a: v25a(0x40) = CONST 
    0x25d: v25d = MLOAD v25a(0x40)
    0x260: MSTORE v25d, v1b2
    0x262: v262 = MLOAD v25a(0x40)
    0x263: v263(0x76e5b587e3e381e002814d89587631f3504f1d47acb00808a00d1a186fe0bd37) = CONST 
    0x287: v287 = SUB v25d, v262
    0x288: v288(0x20) = CONST 
    0x28a: v28a = ADD v288(0x20), v287
    0x28c: LOG1 v262, v28a, v263(0x76e5b587e3e381e002814d89587631f3504f1d47acb00808a00d1a186fe0bd37)
    0x28d: v28d = ADDRESS 
    0x28e: v28e = BALANCE v28d
    0x28f: v28f(0x1) = CONST 
    0x293: SSTORE v28f(0x1), v28e
    0x296: v296(0xc60) = CONST 
    0x299: JUMP v296(0xc60)

    Begin block 0xc60
    prev=[0x25a], succ=[]
    =================================
    0xc63: RETURNPRIVATE v123arg0, v28f(0x1)

    Begin block 0x29a
    prev=[0x220], succ=[0xc83]
    =================================
    0x29b: v29b(0x0) = CONST 
    0x600: v600(0xc83) = CONST 
    0x620: JUMP v600(0xc83)

    Begin block 0xc83
    prev=[0x29a], succ=[]
    =================================
    0xc86: RETURNPRIVATE v123arg0, v29b(0x0)

}

function fallback()() public {
    Begin block 0x56
    prev=[], succ=[]
    =================================
    0x57: v57(0x1) = CONST 
    0x5a: v5a = SLOAD v57(0x1)
    0x5b: v5b = CALLVALUE 
    0x5e: v5e = ADD v5b, v5a
    0x61: SSTORE v57(0x1), v5e
    0x62: v62(0x40) = CONST 
    0x65: v65 = MLOAD v62(0x40)
    0x68: MSTORE v65, v5b
    0x69: v69 = MLOAD v62(0x40)
    0x6a: v6a(0x7f3ce3c8c7fe5ed25ddecdfdb320da77b36887fa7e35b0debee427103497dde6) = CONST 
    0x8e: v8e = SUB v65, v69
    0x8f: v8f(0x20) = CONST 
    0x91: v91 = ADD v8f(0x20), v8e
    0x93: LOG1 v69, v91, v6a(0x7f3ce3c8c7fe5ed25ddecdfdb320da77b36887fa7e35b0debee427103497dde6)
    0x94: STOP 

}

function ReturnEthToEthero()() public {
    Begin block 0x95
    prev=[], succ=[0x9d, 0xa1]
    =================================
    0x96: v96 = CALLVALUE 
    0x98: v98 = ISZERO v96
    0x99: v99(0xa1) = CONST 
    0x9c: JUMPI v99(0xa1), v98

    Begin block 0x9d
    prev=[0x95], succ=[]
    =================================
    0x9d: v9d(0x0) = CONST 
    0xa0: REVERT v9d(0x0), v9d(0x0)

    Begin block 0xa1
    prev=[0x95], succ=[0xaa]
    =================================
    0xa3: va3(0xaa) = CONST 
    0xa6: va6(0x123) = CONST 
    0xa9: va9_0 = CALLPRIVATE va6(0x123), va3(0xaa)

    Begin block 0xaa
    prev=[0xa1], succ=[]
    =================================
    0xab: vab(0x40) = CONST 
    0xae: vae = MLOAD vab(0x40)
    0xb0: vb0 = ISZERO va9_0
    0xb1: vb1 = ISZERO vb0
    0xb3: MSTORE vae, vb1
    0xb4: vb4 = MLOAD vab(0x40)
    0xb8: vb8 = SUB vae, vb4
    0xb9: vb9(0x20) = CONST 
    0xbb: vbb = ADD vb9(0x20), vb8
    0xbd: RETURN vb4, vbb

}

function investFund()() public {
    Begin block 0xbe
    prev=[], succ=[0xc6, 0xca]
    =================================
    0xbf: vbf = CALLVALUE 
    0xc1: vc1 = ISZERO vbf
    0xc2: vc2(0xca) = CONST 
    0xc5: JUMPI vc2(0xca), vc1

    Begin block 0xc6
    prev=[0xbe], succ=[]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: REVERT vc6(0x0), vc6(0x0)

    Begin block 0xca
    prev=[0xbe], succ=[0x2a3]
    =================================
    0xcc: vcc(0xd3) = CONST 
    0xcf: vcf(0x2a3) = CONST 
    0xd2: JUMP vcf(0x2a3)

    Begin block 0x2a3
    prev=[0xca], succ=[0xd3]
    =================================
    0x2a4: v2a4(0x1) = CONST 
    0x2a6: v2a6 = SLOAD v2a4(0x1)
    0x2a8: JUMP vcc(0xd3)

    Begin block 0xd3
    prev=[0x2a3], succ=[]
    =================================
    0xd4: vd4(0x40) = CONST 
    0xd7: vd7 = MLOAD vd4(0x40)
    0xda: MSTORE vd7, v2a6
    0xdb: vdb = MLOAD vd4(0x40)
    0xdf: vdf = SUB vd7, vdb
    0xe0: ve0(0x20) = CONST 
    0xe2: ve2 = ADD ve0(0x20), vdf
    0xe4: RETURN vdb, ve2

}

function ethero()() public {
    Begin block 0xe5
    prev=[], succ=[0xed, 0xf1]
    =================================
    0xe6: ve6 = CALLVALUE 
    0xe8: ve8 = ISZERO ve6
    0xe9: ve9(0xf1) = CONST 
    0xec: JUMPI ve9(0xf1), ve8

    Begin block 0xed
    prev=[0xe5], succ=[]
    =================================
    0xed: ved(0x0) = CONST 
    0xf0: REVERT ved(0x0), ved(0x0)

    Begin block 0xf1
    prev=[0xe5], succ=[0x2a9]
    =================================
    0xf3: vf3(0xfa) = CONST 
    0xf6: vf6(0x2a9) = CONST 
    0xf9: JUMP vf6(0x2a9)

    Begin block 0x2a9
    prev=[0xf1], succ=[0xfa]
    =================================
    0x2aa: v2aa(0x0) = CONST 
    0x2ac: v2ac = SLOAD v2aa(0x0)
    0x2ad: v2ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c2: v2c2 = AND v2ad(0xffffffffffffffffffffffffffffffffffffffff), v2ac
    0x2c4: JUMP vf3(0xfa)

    Begin block 0xfa
    prev=[0x2a9], succ=[]
    =================================
    0xfb: vfb(0x40) = CONST 
    0xfe: vfe = MLOAD vfb(0x40)
    0xff: vff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116: v116 = AND v2c2, vff(0xffffffffffffffffffffffffffffffffffffffff)
    0x118: MSTORE vfe, v116
    0x119: v119 = MLOAD vfb(0x40)
    0x11d: v11d = SUB vfe, v119
    0x11e: v11e(0x20) = CONST 
    0x120: v120 = ADD v11e(0x20), v11d
    0x122: RETURN v119, v120

}

