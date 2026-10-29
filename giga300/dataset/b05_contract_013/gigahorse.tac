// ---- Gigahorse recovered facts ----
// Contract: b05_contract_013
// Public functions (3):
//   fallback()  [0x00000000]
//   notify(address,string)  [0x4ce3445a]
//   withdraw()  [0x3ccfd60b]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x6dac]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4fac: v4fac(0x6dac) = CONST 
    0x4fcc: JUMPI v4fac(0x6dac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x77ac]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x3ccfd60b) = CONST 
    0x19: v19 = EQ v14(0x3ccfd60b), v12
    0x59ac: v59ac(0x77ac) = CONST 
    0x59cc: JUMPI v59ac(0x77ac), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x6dac, 0x81ac]
    =================================
    0x1f: v1f(0x4ce3445a) = CONST 
    0x24: v24 = EQ v1f(0x4ce3445a), v12
    0x63ac: v63ac(0x81ac) = CONST 
    0x63cc: JUMPI v63ac(0x81ac), v24

    Begin block 0x6dac
    prev=[0x0, 0x1e], succ=[]
    =================================
    0x6dcc: v6dcc(0x29) = CONST 
    0x6dec: CALLPRIVATE v6dcc(0x29)

    Begin block 0x81ac
    prev=[0x1e], succ=[]
    =================================
    0x81cc: v81cc(0x45) = CONST 
    0x81ec: CALLPRIVATE v81cc(0x45)

    Begin block 0x77ac
    prev=[0xd], succ=[]
    =================================
    0x77cc: v77cc(0x2e) = CONST 
    0x77ec: CALLPRIVATE v77cc(0x2e)

}

function 0x160(v160arg0) private {
    Begin block 0x160
    prev=[], succ=[0x1be, 0x1c7]
    =================================
    0x161: v161(0x0) = CONST 
    0x165: v165 = SLOAD v161(0x0)
    0x167: v167(0x100) = CONST 
    0x16a: v16a(0x1) = EXP v167(0x100), v161(0x0)
    0x16c: v16c = DIV v165, v16a(0x1)
    0x16d: v16d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x182: v182 = AND v16d(0xffffffffffffffffffffffffffffffffffffffff), v16c
    0x183: v183(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x198: v198 = AND v183(0xffffffffffffffffffffffffffffffffffffffff), v182
    0x199: v199(0x8fc) = CONST 
    0x19c: v19c = SELFBALANCE 
    0x19f: v19f = ISZERO v19c
    0x1a0: v1a0 = MUL v19f, v199(0x8fc)
    0x1a2: v1a2(0x40) = CONST 
    0x1a4: v1a4 = MLOAD v1a2(0x40)
    0x1a5: v1a5(0x0) = CONST 
    0x1a7: v1a7(0x40) = CONST 
    0x1a9: v1a9 = MLOAD v1a7(0x40)
    0x1ac: v1ac = SUB v1a4, v1a9
    0x1b1: v1b1 = CALL v1a0, v198, v19c, v1a9, v1ac, v1a9, v1a5(0x0)
    0x1b7: v1b7 = ISZERO v1b1
    0x1b9: v1b9 = ISZERO v1b7
    0x1ba: v1ba(0x1c7) = CONST 
    0x1bd: JUMPI v1ba(0x1c7), v1b9

    Begin block 0x1be
    prev=[0x160], succ=[]
    =================================
    0x1be: v1be = RETURNDATASIZE 
    0x1bf: v1bf(0x0) = CONST 
    0x1c2: RETURNDATACOPY v1bf(0x0), v1bf(0x0), v1be
    0x1c3: v1c3 = RETURNDATASIZE 
    0x1c4: v1c4(0x0) = CONST 
    0x1c6: REVERT v1c4(0x0), v1c3

    Begin block 0x1c7
    prev=[0x160], succ=[]
    =================================
    0x1c9: RETURNPRIVATE v160arg0

}

function fallback()() public {
    Begin block 0x29
    prev=[], succ=[]
    =================================
    0x2a: v2a(0x0) = CONST 
    0x2d: REVERT v2a(0x0), v2a(0x0)

}

function withdraw()() public {
    Begin block 0x2e
    prev=[], succ=[0x36, 0x3a]
    =================================
    0x2f: v2f = CALLVALUE 
    0x31: v31 = ISZERO v2f
    0x32: v32(0x3a) = CONST 
    0x35: JUMPI v32(0x3a), v31

    Begin block 0x36
    prev=[0x2e], succ=[]
    =================================
    0x36: v36(0x0) = CONST 
    0x39: REVERT v36(0x0), v36(0x0)

    Begin block 0x3a
    prev=[0x2e], succ=[0x43]
    =================================
    0x3c: v3c(0x43) = CONST 
    0x3f: v3f(0x160) = CONST 
    0x42: CALLPRIVATE v3f(0x160), v3c(0x43)

    Begin block 0x43
    prev=[0x3a], succ=[]
    =================================
    0x44: STOP 

}

function notify(address,string)() public {
    Begin block 0x45
    prev=[], succ=[0x57, 0x5b]
    =================================
    0x46: v46(0x11e) = CONST 
    0x49: v49(0x4) = CONST 
    0x4c: v4c = CALLDATASIZE 
    0x4d: v4d = SUB v4c, v49(0x4)
    0x4e: v4e(0x40) = CONST 
    0x51: v51 = LT v4d, v4e(0x40)
    0x52: v52 = ISZERO v51
    0x53: v53(0x5b) = CONST 
    0x56: JUMPI v53(0x5b), v52

    Begin block 0x57
    prev=[0x45], succ=[]
    =================================
    0x57: v57(0x0) = CONST 
    0x5a: REVERT v57(0x0), v57(0x0)

    Begin block 0x5b
    prev=[0x45], succ=[0x94, 0x98]
    =================================
    0x5d: v5d = ADD v49(0x4), v4d
    0x61: v61 = CALLDATALOAD v49(0x4)
    0x62: v62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77: v77 = AND v62(0xffffffffffffffffffffffffffffffffffffffff), v61
    0x79: v79(0x20) = CONST 
    0x7b: v7b = ADD v79(0x20), v49(0x4)
    0x81: v81 = CALLDATALOAD v7b
    0x83: v83(0x20) = CONST 
    0x85: v85 = ADD v83(0x20), v7b
    0x87: v87(0x100000000) = CONST 
    0x8e: v8e = GT v81, v87(0x100000000)
    0x8f: v8f = ISZERO v8e
    0x90: v90(0x98) = CONST 
    0x93: JUMPI v90(0x98), v8f

    Begin block 0x94
    prev=[0x5b], succ=[]
    =================================
    0x94: v94(0x0) = CONST 
    0x97: REVERT v94(0x0), v94(0x0)

    Begin block 0x98
    prev=[0x5b], succ=[0xa6, 0xaa]
    =================================
    0x9a: v9a = ADD v49(0x4), v81
    0x9c: v9c(0x20) = CONST 
    0x9f: v9f = ADD v9a, v9c(0x20)
    0xa0: va0 = GT v9f, v5d
    0xa1: va1 = ISZERO va0
    0xa2: va2(0xaa) = CONST 
    0xa5: JUMPI va2(0xaa), va1

    Begin block 0xa6
    prev=[0x98], succ=[]
    =================================
    0xa6: va6(0x0) = CONST 
    0xa9: REVERT va6(0x0), va6(0x0)

    Begin block 0xaa
    prev=[0x98], succ=[0xc8, 0xcc]
    =================================
    0xac: vac = CALLDATALOAD v9a
    0xae: vae(0x20) = CONST 
    0xb0: vb0 = ADD vae(0x20), v9a
    0xb3: vb3(0x1) = CONST 
    0xb6: vb6 = MUL vac, vb3(0x1)
    0xb8: vb8 = ADD vb0, vb6
    0xb9: vb9 = GT vb8, v5d
    0xba: vba(0x100000000) = CONST 
    0xc1: vc1 = GT vac, vba(0x100000000)
    0xc2: vc2 = OR vc1, vb9
    0xc3: vc3 = ISZERO vc2
    0xc4: vc4(0xcc) = CONST 
    0xc7: JUMPI vc4(0xcc), vc3

    Begin block 0xc8
    prev=[0xaa], succ=[]
    =================================
    0xc8: vc8(0x0) = CONST 
    0xcb: REVERT vc8(0x0), vc8(0x0)

    Begin block 0xcc
    prev=[0xaa], succ=[0x1ca]
    =================================
    0xd1: vd1(0x1f) = CONST 
    0xd3: vd3 = ADD vd1(0x1f), vac
    0xd4: vd4(0x20) = CONST 
    0xd8: vd8 = DIV vd3, vd4(0x20)
    0xd9: vd9 = MUL vd8, vd4(0x20)
    0xda: vda(0x20) = CONST 
    0xdc: vdc = ADD vda(0x20), vd9
    0xdd: vdd(0x40) = CONST 
    0xdf: vdf = MLOAD vdd(0x40)
    0xe2: ve2 = ADD vdf, vdc
    0xe3: ve3(0x40) = CONST 
    0xe5: MSTORE ve3(0x40), ve2
    0xed: MSTORE vdf, vac
    0xee: vee(0x20) = CONST 
    0xf0: vf0 = ADD vee(0x20), vdf
    0xf6: CALLDATACOPY vf0, vb0, vac
    0xf7: vf7(0x0) = CONST 
    0xfb: vfb = ADD vf0, vac
    0xfc: MSTORE vfb, vf7(0x0)
    0xfd: vfd(0x1f) = CONST 
    0xff: vff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT vfd(0x1f)
    0x100: v100(0x1f) = CONST 
    0x103: v103 = ADD vac, v100(0x1f)
    0x104: v104 = AND v103, vff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x109: v109 = ADD vf0, v104
    0x11a: v11a(0x1ca) = CONST 
    0x11d: JUMP v11a(0x1ca)

    Begin block 0x1ca
    prev=[0xcc], succ=[0x2a1]
    =================================
    0x1cb: v1cb(0x0) = CONST 
    0x1cf: v1cf(0x40) = CONST 
    0x1d1: v1d1 = MLOAD v1cf(0x40)
    0x1d2: v1d2(0x1da) = CONST 
    0x1d6: v1d6(0x2a1) = CONST 
    0x1d9: JUMP v1d6(0x2a1)

    Begin block 0x2a1
    prev=[0x1ca], succ=[0x1da]
    =================================
    0x2a2: v2a2(0x1e0) = CONST 
    0x2a6: v2a6(0x2af) = CONST 
    0x2aa: CODECOPY v1d1, v2a6(0x2af), v2a2(0x1e0)
    0x2ab: v2ab = ADD v2a2(0x1e0), v1d1
    0x2ad: JUMP v1d2(0x1da)

    Begin block 0x1da
    prev=[0x2a1], succ=[0x22e]
    =================================
    0x1dd: v1dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f2: v1f2 = AND v1dd(0xffffffffffffffffffffffffffffffffffffffff), v77
    0x1f3: v1f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x208: v208 = AND v1f3(0xffffffffffffffffffffffffffffffffffffffff), v1f2
    0x20a: MSTORE v2ab, v208
    0x20b: v20b(0x20) = CONST 
    0x20d: v20d = ADD v20b(0x20), v2ab
    0x20f: v20f(0x20) = CONST 
    0x211: v211 = ADD v20f(0x20), v20d
    0x214: v214 = SUB v211, v2ab
    0x216: MSTORE v20d, v214
    0x21a: v21a = MLOAD vdf
    0x21c: MSTORE v211, v21a
    0x21d: v21d(0x20) = CONST 
    0x21f: v21f = ADD v21d(0x20), v211
    0x223: v223 = MLOAD vdf
    0x225: v225(0x20) = CONST 
    0x227: v227 = ADD v225(0x20), vdf
    0x22c: v22c(0x0) = CONST 
    0x9a6: v9a6(0x22e) = CONST 
    0x9c6: JUMP v9a6(0x22e)

    Begin block 0x22e
    prev=[0x1da, 0x237], succ=[0x237, 0x249]
    =================================
    0x22e_0x0: v22e_0 = PHI v22c(0x0), v242
    0x231: v231 = LT v22e_0, v223
    0x232: v232 = ISZERO v231
    0x233: v233(0x249) = CONST 
    0x236: JUMPI v233(0x249), v232

    Begin block 0x237
    prev=[0x22e], succ=[0x22e]
    =================================
    0x237_0x0: v237_0 = PHI v22c(0x0), v242
    0x239: v239 = ADD v227, v237_0
    0x23a: v23a = MLOAD v239
    0x23d: v23d = ADD v21f, v237_0
    0x23e: MSTORE v23d, v23a
    0x23f: v23f(0x20) = CONST 
    0x242: v242 = ADD v237_0, v23f(0x20)
    0x245: v245(0x22e) = CONST 
    0x248: JUMP v245(0x22e)

    Begin block 0x249
    prev=[0x22e], succ=[0x25d, 0x276]
    =================================
    0x252: v252 = ADD v223, v21f
    0x254: v254(0x1f) = CONST 
    0x256: v256 = AND v254(0x1f), v223
    0x258: v258 = ISZERO v256
    0x259: v259(0x276) = CONST 
    0x25c: JUMPI v259(0x276), v258

    Begin block 0x25d
    prev=[0x249], succ=[0x276]
    =================================
    0x25f: v25f = SUB v252, v256
    0x261: v261 = MLOAD v25f
    0x262: v262(0x1) = CONST 
    0x265: v265(0x20) = CONST 
    0x267: v267 = SUB v265(0x20), v256
    0x268: v268(0x100) = CONST 
    0x26b: v26b = EXP v268(0x100), v267
    0x26c: v26c = SUB v26b, v262(0x1)
    0x26d: v26d = NOT v26c
    0x26e: v26e = AND v26d, v261
    0x270: MSTORE v25f, v26e
    0x271: v271(0x20) = CONST 
    0x273: v273 = ADD v271(0x20), v25f
    0x13a6: v13a6(0x276) = CONST 
    0x13c6: JUMP v13a6(0x276)

    Begin block 0x276
    prev=[0x249, 0x25d], succ=[0x28f, 0x298]
    =================================
    0x276_0x1: v276_1 = PHI v252, v273
    0x27d: v27d(0x40) = CONST 
    0x27f: v27f = MLOAD v27d(0x40)
    0x282: v282 = SUB v276_1, v27f
    0x284: v284(0x0) = CONST 
    0x286: v286 = CREATE v284(0x0), v27f, v282
    0x288: v288 = ISZERO v286
    0x28a: v28a = ISZERO v288
    0x28b: v28b(0x298) = CONST 
    0x28e: JUMPI v28b(0x298), v28a

    Begin block 0x28f
    prev=[0x276], succ=[]
    =================================
    0x28f: v28f = RETURNDATASIZE 
    0x290: v290(0x0) = CONST 
    0x293: RETURNDATACOPY v290(0x0), v290(0x0), v28f
    0x294: v294 = RETURNDATASIZE 
    0x295: v295(0x0) = CONST 
    0x297: REVERT v295(0x0), v294

    Begin block 0x298
    prev=[0x276], succ=[0x11e]
    =================================
    0x2a0: JUMP v46(0x11e)

    Begin block 0x11e
    prev=[0x298], succ=[]
    =================================
    0x11f: v11f(0x40) = CONST 
    0x121: v121 = MLOAD v11f(0x40)
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139: v139 = AND v124(0xffffffffffffffffffffffffffffffffffffffff), v286
    0x13a: v13a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f: v14f = AND v13a(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x151: MSTORE v121, v14f
    0x152: v152(0x20) = CONST 
    0x154: v154 = ADD v152(0x20), v121
    0x158: v158(0x40) = CONST 
    0x15a: v15a = MLOAD v158(0x40)
    0x15d: v15d = SUB v154, v15a
    0x15f: RETURN v15a, v15d

}

