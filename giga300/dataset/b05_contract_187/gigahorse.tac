// ---- Gigahorse recovered facts ----
// Contract: b05_contract_187
// Public functions (2):
//   fallback()  [0x00000000]
//   zeroXSwap(address,address,bytes)  [0xab0fc46e]
// Storage: none recovered
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3244]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1e44: v1e44(0x3244) = CONST 
    0x1e64: JUMPI v1e44(0x3244), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3244, 0x3c44]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xab0fc46e) = CONST 
    0x3c: v3c = EQ v37(0xab0fc46e), v35
    0x2844: v2844(0x3c44) = CONST 
    0x2864: JUMPI v2844(0x3c44), v3c

    Begin block 0x3244
    prev=[0x0, 0xd], succ=[]
    =================================
    0x3264: v3264(0x41) = CONST 
    0x3284: CALLPRIVATE v3264(0x41)

    Begin block 0x3c44
    prev=[0xd], succ=[]
    =================================
    0x3c64: v3c64(0x43) = CONST 
    0x3c84: CALLPRIVATE v3c64(0x43)

}

function fallback()() public {
    Begin block 0x41
    prev=[], succ=[]
    =================================
    0x42: STOP 

}

function zeroXSwap(address,address,bytes)() public {
    Begin block 0x43
    prev=[], succ=[0x55, 0x59]
    =================================
    0x44: v44(0x13c) = CONST 
    0x47: v47(0x4) = CONST 
    0x4a: v4a = CALLDATASIZE 
    0x4b: v4b = SUB v4a, v47(0x4)
    0x4c: v4c(0x60) = CONST 
    0x4f: v4f = LT v4b, v4c(0x60)
    0x50: v50 = ISZERO v4f
    0x51: v51(0x59) = CONST 
    0x54: JUMPI v51(0x59), v50

    Begin block 0x55
    prev=[0x43], succ=[]
    =================================
    0x55: v55(0x0) = CONST 
    0x58: REVERT v55(0x0), v55(0x0)

    Begin block 0x59
    prev=[0x43], succ=[0xb2, 0xb6]
    =================================
    0x5b: v5b = ADD v47(0x4), v4b
    0x5f: v5f = CALLDATALOAD v47(0x4)
    0x60: v60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75: v75 = AND v60(0xffffffffffffffffffffffffffffffffffffffff), v5f
    0x77: v77(0x20) = CONST 
    0x79: v79 = ADD v77(0x20), v47(0x4)
    0x7f: v7f = CALLDATALOAD v79
    0x80: v80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95: v95 = AND v80(0xffffffffffffffffffffffffffffffffffffffff), v7f
    0x97: v97(0x20) = CONST 
    0x99: v99 = ADD v97(0x20), v79
    0x9f: v9f = CALLDATALOAD v99
    0xa1: va1(0x20) = CONST 
    0xa3: va3 = ADD va1(0x20), v99
    0xa5: va5(0x100000000) = CONST 
    0xac: vac = GT v9f, va5(0x100000000)
    0xad: vad = ISZERO vac
    0xae: vae(0xb6) = CONST 
    0xb1: JUMPI vae(0xb6), vad

    Begin block 0xb2
    prev=[0x59], succ=[]
    =================================
    0xb2: vb2(0x0) = CONST 
    0xb5: REVERT vb2(0x0), vb2(0x0)

    Begin block 0xb6
    prev=[0x59], succ=[0xc4, 0xc8]
    =================================
    0xb8: vb8 = ADD v47(0x4), v9f
    0xba: vba(0x20) = CONST 
    0xbd: vbd = ADD vb8, vba(0x20)
    0xbe: vbe = GT vbd, v5b
    0xbf: vbf = ISZERO vbe
    0xc0: vc0(0xc8) = CONST 
    0xc3: JUMPI vc0(0xc8), vbf

    Begin block 0xc4
    prev=[0xb6], succ=[]
    =================================
    0xc4: vc4(0x0) = CONST 
    0xc7: REVERT vc4(0x0), vc4(0x0)

    Begin block 0xc8
    prev=[0xb6], succ=[0xe6, 0xea]
    =================================
    0xca: vca = CALLDATALOAD vb8
    0xcc: vcc(0x20) = CONST 
    0xce: vce = ADD vcc(0x20), vb8
    0xd1: vd1(0x1) = CONST 
    0xd4: vd4 = MUL vca, vd1(0x1)
    0xd6: vd6 = ADD vce, vd4
    0xd7: vd7 = GT vd6, v5b
    0xd8: vd8(0x100000000) = CONST 
    0xdf: vdf = GT vca, vd8(0x100000000)
    0xe0: ve0 = OR vdf, vd7
    0xe1: ve1 = ISZERO ve0
    0xe2: ve2(0xea) = CONST 
    0xe5: JUMPI ve2(0xea), ve1

    Begin block 0xe6
    prev=[0xc8], succ=[]
    =================================
    0xe6: ve6(0x0) = CONST 
    0xe9: REVERT ve6(0x0), ve6(0x0)

    Begin block 0xea
    prev=[0xc8], succ=[0x13e]
    =================================
    0xef: vef(0x1f) = CONST 
    0xf1: vf1 = ADD vef(0x1f), vca
    0xf2: vf2(0x20) = CONST 
    0xf6: vf6 = DIV vf1, vf2(0x20)
    0xf7: vf7 = MUL vf6, vf2(0x20)
    0xf8: vf8(0x20) = CONST 
    0xfa: vfa = ADD vf8(0x20), vf7
    0xfb: vfb(0x40) = CONST 
    0xfd: vfd = MLOAD vfb(0x40)
    0x100: v100 = ADD vfd, vfa
    0x101: v101(0x40) = CONST 
    0x103: MSTORE v101(0x40), v100
    0x10b: MSTORE vfd, vca
    0x10c: v10c(0x20) = CONST 
    0x10e: v10e = ADD v10c(0x20), vfd
    0x114: CALLDATACOPY v10e, vce, vca
    0x115: v115(0x0) = CONST 
    0x119: v119 = ADD v10e, vca
    0x11a: MSTORE v119, v115(0x0)
    0x11b: v11b(0x1f) = CONST 
    0x11d: v11d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v11b(0x1f)
    0x11e: v11e(0x1f) = CONST 
    0x121: v121 = ADD vca, v11e(0x1f)
    0x122: v122 = AND v121, v11d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x127: v127 = ADD v10e, v122
    0x138: v138(0x13e) = CONST 
    0x13b: JUMP v138(0x13e)

    Begin block 0x13e
    prev=[0xea], succ=[0x16b]
    =================================
    0x13f: v13f(0x0) = CONST 
    0x141: v141(0x60) = CONST 
    0x144: v144(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159: v159 = AND v144(0xffffffffffffffffffffffffffffffffffffffff), v95
    0x15a: v15a = CALLVALUE 
    0x15c: v15c(0x40) = CONST 
    0x15e: v15e = MLOAD v15c(0x40)
    0x162: v162 = MLOAD vfd
    0x164: v164(0x20) = CONST 
    0x166: v166 = ADD v164(0x20), vfd
    0x4f2: v4f2(0x16b) = CONST 
    0x512: JUMP v4f2(0x16b)

    Begin block 0x16b
    prev=[0x13e, 0x176], succ=[0x176, 0x190]
    =================================
    0x16b_0x2: v16b_2 = PHI v162, v189
    0x16c: v16c(0x20) = CONST 
    0x16f: v16f = LT v16b_2, v16c(0x20)
    0x170: v170 = ISZERO v16f
    0x171: v171 = ISZERO v170
    0x172: v172(0x190) = CONST 
    0x175: JUMPI v172(0x190), v171

    Begin block 0x176
    prev=[0x16b], succ=[0x16b]
    =================================
    0x176_0x0: v176_0 = PHI v166, v183
    0x176_0x1: v176_1 = PHI v15e, v17d
    0x176_0x2: v176_2 = PHI v162, v189
    0x177: v177 = MLOAD v176_0
    0x179: MSTORE v176_1, v177
    0x17a: v17a(0x20) = CONST 
    0x17d: v17d = ADD v176_1, v17a(0x20)
    0x180: v180(0x20) = CONST 
    0x183: v183 = ADD v176_0, v180(0x20)
    0x186: v186(0x20) = CONST 
    0x189: v189 = SUB v176_2, v186(0x20)
    0x18c: v18c(0x16b) = CONST 
    0x18f: JUMP v18c(0x16b)

    Begin block 0x190
    prev=[0x16b], succ=[0x1d1, 0x1f2]
    =================================
    0x190_0x0: v190_0 = PHI v166, v183
    0x190_0x1: v190_1 = PHI v15e, v17d
    0x190_0x2: v190_2 = PHI v162, v189
    0x191: v191(0x1) = CONST 
    0x194: v194(0x20) = CONST 
    0x196: v196 = SUB v194(0x20), v190_2
    0x197: v197(0x100) = CONST 
    0x19a: v19a = EXP v197(0x100), v196
    0x19b: v19b = SUB v19a, v191(0x1)
    0x19d: v19d = NOT v19b
    0x19f: v19f = MLOAD v190_0
    0x1a0: v1a0 = AND v19f, v19d
    0x1a3: v1a3 = MLOAD v190_1
    0x1a4: v1a4 = AND v1a3, v19b
    0x1a7: v1a7 = OR v1a0, v1a4
    0x1a9: MSTORE v190_1, v1a7
    0x1b2: v1b2 = ADD v162, v15e
    0x1b6: v1b6(0x0) = CONST 
    0x1b8: v1b8(0x40) = CONST 
    0x1ba: v1ba = MLOAD v1b8(0x40)
    0x1bd: v1bd = SUB v1b2, v1ba
    0x1c1: v1c1 = GAS 
    0x1c2: v1c2 = CALL v1c1, v159, v15a, v1ba, v1bd, v1ba, v1b6(0x0)
    0x1c7: v1c7 = RETURNDATASIZE 
    0x1c9: v1c9(0x0) = CONST 
    0x1cc: v1cc = EQ v1c7, v1c9(0x0)
    0x1cd: v1cd(0x1f2) = CONST 
    0x1d0: JUMPI v1cd(0x1f2), v1cc

    Begin block 0x1d1
    prev=[0x190], succ=[0x1f7]
    =================================
    0x1d1: v1d1(0x40) = CONST 
    0x1d3: v1d3 = MLOAD v1d1(0x40)
    0x1d6: v1d6(0x1f) = CONST 
    0x1d8: v1d8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1d6(0x1f)
    0x1d9: v1d9(0x3f) = CONST 
    0x1db: v1db = RETURNDATASIZE 
    0x1dc: v1dc = ADD v1db, v1d9(0x3f)
    0x1dd: v1dd = AND v1dc, v1d8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1df: v1df = ADD v1d3, v1dd
    0x1e0: v1e0(0x40) = CONST 
    0x1e2: MSTORE v1e0(0x40), v1df
    0x1e3: v1e3 = RETURNDATASIZE 
    0x1e5: MSTORE v1d3, v1e3
    0x1e6: v1e6 = RETURNDATASIZE 
    0x1e7: v1e7(0x0) = CONST 
    0x1e9: v1e9(0x20) = CONST 
    0x1ec: v1ec = ADD v1d3, v1e9(0x20)
    0x1ed: RETURNDATACOPY v1ec, v1e7(0x0), v1e6
    0x1ee: v1ee(0x1f7) = CONST 
    0x1f1: JUMP v1ee(0x1f7)

    Begin block 0x1f7
    prev=[0x1d1, 0x1f2], succ=[0x13c]
    =================================
    0x1fd: v1fd(0xfa5810443a5de2c2781dc9a11956a8592b71e70491cff37b3f8d0798109b1b3) = CONST 
    0x21f: v21f(0x40) = CONST 
    0x221: v221 = MLOAD v21f(0x40)
    0x224: v224 = ISZERO v1c2
    0x225: v225 = ISZERO v224
    0x226: v226 = ISZERO v225
    0x227: v227 = ISZERO v226
    0x229: MSTORE v221, v227
    0x22a: v22a(0x20) = CONST 
    0x22c: v22c = ADD v22a(0x20), v221
    0x230: v230(0x40) = CONST 
    0x232: v232 = MLOAD v230(0x40)
    0x235: v235 = SUB v22c, v232
    0x237: LOG1 v232, v235, v1fd(0xfa5810443a5de2c2781dc9a11956a8592b71e70491cff37b3f8d0798109b1b3)
    0x23d: JUMP v44(0x13c)

    Begin block 0x13c
    prev=[0x1f7], succ=[]
    =================================
    0x13d: STOP 

    Begin block 0x1f2
    prev=[0x190], succ=[0x1f7]
    =================================
    0x1f3: v1f3(0x60) = CONST 
    0xef2: vef2(0x1f7) = CONST 
    0xf12: JUMP vef2(0x1f7)

}

