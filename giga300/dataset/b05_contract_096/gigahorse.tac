// ---- Gigahorse recovered facts ----
// Contract: b05_contract_096
// Public functions (20):
//   allowance(address,address)  [0xdd62ed3e]
//   amountRaised()  [0x7b3e5e7b]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   buyPrice()  [0x8620410b]
//   deadline()  [0x29dcb0cf]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   postDeadline()  [0xf993bef3]
//   setPrices(uint256)  [0xa3201daa]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (11 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x9, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x9_0_0]
//   slot 0xf, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x10, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (3):
//   burn(uint256) guarded by 0xf
//   burnFrom(address,uint256) guarded by 0x10
//   transferFrom(address,address,uint256) guarded by 0x10
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3b6b4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2eeb4: v2eeb4(0x3b6b4) = CONST 
    0x2eed4: JUMPI v2eeb4(0x3b6b4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3c0b4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2f8b4: v2f8b4(0x3c0b4) = CONST 
    0x2f8d4: JUMPI v2f8b4(0x3c0b4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x3cab4]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x302b4: v302b4(0x3cab4) = CONST 
    0x302d4: JUMPI v302b4(0x3cab4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x3d4b4]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x30cb4: v30cb4(0x3d4b4) = CONST 
    0x30cd4: JUMPI v30cb4(0x3d4b4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x3deb4]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x316b4: v316b4(0x3deb4) = CONST 
    0x316d4: JUMPI v316b4(0x3deb4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x3e8b4]
    =================================
    0x63: v63(0x29dcb0cf) = CONST 
    0x68: v68 = EQ v63(0x29dcb0cf), v35
    0x320b4: v320b4(0x3e8b4) = CONST 
    0x320d4: JUMPI v320b4(0x3e8b4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x3f2b4]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x32ab4: v32ab4(0x3f2b4) = CONST 
    0x32ad4: JUMPI v32ab4(0x3f2b4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3fcb4]
    =================================
    0x79: v79(0x42966c68) = CONST 
    0x7e: v7e = EQ v79(0x42966c68), v35
    0x334b4: v334b4(0x3fcb4) = CONST 
    0x334d4: JUMPI v334b4(0x3fcb4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x406b4]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x33eb4: v33eb4(0x406b4) = CONST 
    0x33ed4: JUMPI v33eb4(0x406b4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x410b4]
    =================================
    0x8f: v8f(0x79cc6790) = CONST 
    0x94: v94 = EQ v8f(0x79cc6790), v35
    0x348b4: v348b4(0x410b4) = CONST 
    0x348d4: JUMPI v348b4(0x410b4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x41ab4]
    =================================
    0x9a: v9a(0x7b3e5e7b) = CONST 
    0x9f: v9f = EQ v9a(0x7b3e5e7b), v35
    0x352b4: v352b4(0x41ab4) = CONST 
    0x352d4: JUMPI v352b4(0x41ab4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x424b4]
    =================================
    0xa5: va5(0x8620410b) = CONST 
    0xaa: vaa = EQ va5(0x8620410b), v35
    0x35cb4: v35cb4(0x424b4) = CONST 
    0x35cd4: JUMPI v35cb4(0x424b4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x42eb4]
    =================================
    0xb0: vb0(0x8da5cb5b) = CONST 
    0xb5: vb5 = EQ vb0(0x8da5cb5b), v35
    0x366b4: v366b4(0x42eb4) = CONST 
    0x366d4: JUMPI v366b4(0x42eb4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x438b4]
    =================================
    0xbb: vbb(0x95d89b41) = CONST 
    0xc0: vc0 = EQ vbb(0x95d89b41), v35
    0x370b4: v370b4(0x438b4) = CONST 
    0x370d4: JUMPI v370b4(0x438b4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x442b4]
    =================================
    0xc6: vc6(0xa3201daa) = CONST 
    0xcb: vcb = EQ vc6(0xa3201daa), v35
    0x37ab4: v37ab4(0x442b4) = CONST 
    0x37ad4: JUMPI v37ab4(0x442b4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x44cb4]
    =================================
    0xd1: vd1(0xa9059cbb) = CONST 
    0xd6: vd6 = EQ vd1(0xa9059cbb), v35
    0x384b4: v384b4(0x44cb4) = CONST 
    0x384d4: JUMPI v384b4(0x44cb4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x456b4]
    =================================
    0xdc: vdc(0xcae9ca51) = CONST 
    0xe1: ve1 = EQ vdc(0xcae9ca51), v35
    0x38eb4: v38eb4(0x456b4) = CONST 
    0x38ed4: JUMPI v38eb4(0x456b4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x460b4]
    =================================
    0xe7: ve7(0xdd62ed3e) = CONST 
    0xec: vec = EQ ve7(0xdd62ed3e), v35
    0x398b4: v398b4(0x460b4) = CONST 
    0x398d4: JUMPI v398b4(0x460b4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x46ab4]
    =================================
    0xf2: vf2(0xf2fde38b) = CONST 
    0xf7: vf7 = EQ vf2(0xf2fde38b), v35
    0x3a2b4: v3a2b4(0x46ab4) = CONST 
    0x3a2d4: JUMPI v3a2b4(0x46ab4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x3b6b4, 0x474b4]
    =================================
    0xfd: vfd(0xf993bef3) = CONST 
    0x102: v102 = EQ vfd(0xf993bef3), v35
    0x3acb4: v3acb4(0x474b4) = CONST 
    0x3acd4: JUMPI v3acb4(0x474b4), v102

    Begin block 0x3b6b4
    prev=[0x0, 0xfc], succ=[]
    =================================
    0x3b6d4: v3b6d4(0x107) = CONST 
    0x3b6f4: CALLPRIVATE v3b6d4(0x107)

    Begin block 0x474b4
    prev=[0xfc], succ=[]
    =================================
    0x474d4: v474d4(0x8be) = CONST 
    0x474f4: CALLPRIVATE v474d4(0x8be)

    Begin block 0x46ab4
    prev=[0xf1], succ=[]
    =================================
    0x46ad4: v46ad4(0x885) = CONST 
    0x46af4: CALLPRIVATE v46ad4(0x885)

    Begin block 0x460b4
    prev=[0xe6], succ=[]
    =================================
    0x460d4: v460d4(0x819) = CONST 
    0x460f4: CALLPRIVATE v460d4(0x819)

    Begin block 0x456b4
    prev=[0xdb], succ=[]
    =================================
    0x456d4: v456d4(0x77c) = CONST 
    0x456f4: CALLPRIVATE v456d4(0x77c)

    Begin block 0x44cb4
    prev=[0xd0], succ=[]
    =================================
    0x44cd4: v44cd4(0x73a) = CONST 
    0x44cf4: CALLPRIVATE v44cd4(0x73a)

    Begin block 0x442b4
    prev=[0xc5], succ=[]
    =================================
    0x442d4: v442d4(0x717) = CONST 
    0x442f4: CALLPRIVATE v442d4(0x717)

    Begin block 0x438b4
    prev=[0xba], succ=[]
    =================================
    0x438d4: v438d4(0x689) = CONST 
    0x438f4: CALLPRIVATE v438d4(0x689)

    Begin block 0x42eb4
    prev=[0xaf], succ=[]
    =================================
    0x42ed4: v42ed4(0x634) = CONST 
    0x42ef4: CALLPRIVATE v42ed4(0x634)

    Begin block 0x424b4
    prev=[0xa4], succ=[]
    =================================
    0x424d4: v424d4(0x60b) = CONST 
    0x424f4: CALLPRIVATE v424d4(0x60b)

    Begin block 0x41ab4
    prev=[0x99], succ=[]
    =================================
    0x41ad4: v41ad4(0x5e2) = CONST 
    0x41af4: CALLPRIVATE v41ad4(0x5e2)

    Begin block 0x410b4
    prev=[0x8e], succ=[]
    =================================
    0x410d4: v410d4(0x588) = CONST 
    0x410f4: CALLPRIVATE v410d4(0x588)

    Begin block 0x406b4
    prev=[0x83], succ=[]
    =================================
    0x406d4: v406d4(0x53b) = CONST 
    0x406f4: CALLPRIVATE v406d4(0x53b)

    Begin block 0x3fcb4
    prev=[0x78], succ=[]
    =================================
    0x3fcd4: v3fcd4(0x500) = CONST 
    0x3fcf4: CALLPRIVATE v3fcd4(0x500)

    Begin block 0x3f2b4
    prev=[0x6d], succ=[]
    =================================
    0x3f2d4: v3f2d4(0x4d1) = CONST 
    0x3f2f4: CALLPRIVATE v3f2d4(0x4d1)

    Begin block 0x3e8b4
    prev=[0x62], succ=[]
    =================================
    0x3e8d4: v3e8d4(0x4a8) = CONST 
    0x3e8f4: CALLPRIVATE v3e8d4(0x4a8)

    Begin block 0x3deb4
    prev=[0x57], succ=[]
    =================================
    0x3ded4: v3ded4(0x42f) = CONST 
    0x3def4: CALLPRIVATE v3ded4(0x42f)

    Begin block 0x3d4b4
    prev=[0x4c], succ=[]
    =================================
    0x3d4d4: v3d4d4(0x406) = CONST 
    0x3d4f4: CALLPRIVATE v3d4d4(0x406)

    Begin block 0x3cab4
    prev=[0x41], succ=[]
    =================================
    0x3cad4: v3cad4(0x3ac) = CONST 
    0x3caf4: CALLPRIVATE v3cad4(0x3ac)

    Begin block 0x3c0b4
    prev=[0xd], succ=[]
    =================================
    0x3c0d4: v3c0d4(0x31e) = CONST 
    0x3c0f4: CALLPRIVATE v3c0d4(0x31e)

}

function fallback()() public {
    Begin block 0x107
    prev=[], succ=[0x121, 0x125]
    =================================
    0x108: v108(0x0) = CONST 
    0x10a: v10a(0x9) = CONST 
    0x10c: v10c(0x0) = CONST 
    0x10f: v10f = SLOAD v10a(0x9)
    0x111: v111(0x100) = CONST 
    0x114: v114(0x1) = EXP v111(0x100), v10c(0x0)
    0x116: v116 = DIV v10f, v114(0x1)
    0x117: v117(0xff) = CONST 
    0x119: v119 = AND v117(0xff), v116
    0x11a: v11a = ISZERO v119
    0x11b: v11b = ISZERO v11a
    0x11c: v11c = ISZERO v11b
    0x11d: v11d(0x125) = CONST 
    0x120: JUMPI v11d(0x125), v11c

    Begin block 0x121
    prev=[0x107], succ=[]
    =================================
    0x121: v121(0x0) = CONST 
    0x124: REVERT v121(0x0), v121(0x0)

    Begin block 0x125
    prev=[0x107], succ=[0x13b, 0x13c]
    =================================
    0x126: v126(0x5) = CONST 
    0x128: v128 = SLOAD v126(0x5)
    0x129: v129(0xde0b6b3a7640000) = CONST 
    0x132: v132 = CALLVALUE 
    0x133: v133 = MUL v132, v129(0xde0b6b3a7640000)
    0x135: v135 = ISZERO v128
    0x136: v136 = ISZERO v135
    0x137: v137(0x13c) = CONST 
    0x13a: JUMPI v137(0x13c), v136

    Begin block 0x13b
    prev=[0x125], succ=[]
    =================================
    0x13b: THROW 

    Begin block 0x13c
    prev=[0x125], succ=[0x189, 0x18d]
    =================================
    0x13d: v13d = DIV v133, v128
    0x141: v141(0xf) = CONST 
    0x143: v143(0x0) = CONST 
    0x145: v145 = ADDRESS 
    0x146: v146(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b: v15b = AND v146(0xffffffffffffffffffffffffffffffffffffffff), v145
    0x15c: v15c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171: v171 = AND v15c(0xffffffffffffffffffffffffffffffffffffffff), v15b
    0x173: MSTORE v143(0x0), v171
    0x174: v174(0x20) = CONST 
    0x176: v176(0x20) = ADD v174(0x20), v143(0x0)
    0x179: MSTORE v176(0x20), v141(0xf)
    0x17a: v17a(0x20) = CONST 
    0x17c: v17c(0x40) = ADD v17a(0x20), v176(0x20)
    0x17d: v17d(0x0) = CONST 
    0x17f: v17f = SHA3 v17d(0x0), v17c(0x40)
    0x180: v180 = SLOAD v17f
    0x181: v181 = LT v180, v13d
    0x182: v182 = ISZERO v181
    0x183: v183 = ISZERO v182
    0x184: v184 = ISZERO v183
    0x185: v185(0x18d) = CONST 
    0x188: JUMPI v185(0x18d), v184

    Begin block 0x189
    prev=[0x13c], succ=[]
    =================================
    0x189: v189(0x0) = CONST 
    0x18c: REVERT v189(0x0), v189(0x0)

    Begin block 0x18d
    prev=[0x13c], succ=[0x2b0, 0x31b]
    =================================
    0x18f: v18f(0xf) = CONST 
    0x191: v191(0x0) = CONST 
    0x193: v193 = CALLER 
    0x194: v194(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a9: v1a9 = AND v194(0xffffffffffffffffffffffffffffffffffffffff), v193
    0x1aa: v1aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf: v1bf = AND v1aa(0xffffffffffffffffffffffffffffffffffffffff), v1a9
    0x1c1: MSTORE v191(0x0), v1bf
    0x1c2: v1c2(0x20) = CONST 
    0x1c4: v1c4(0x20) = ADD v1c2(0x20), v191(0x0)
    0x1c7: MSTORE v1c4(0x20), v18f(0xf)
    0x1c8: v1c8(0x20) = CONST 
    0x1ca: v1ca(0x40) = ADD v1c8(0x20), v1c4(0x20)
    0x1cb: v1cb(0x0) = CONST 
    0x1cd: v1cd = SHA3 v1cb(0x0), v1ca(0x40)
    0x1ce: v1ce(0x0) = CONST 
    0x1d2: v1d2 = SLOAD v1cd
    0x1d3: v1d3 = ADD v1d2, v13d
    0x1d9: SSTORE v1cd, v1d3
    0x1dc: v1dc(0xf) = CONST 
    0x1de: v1de(0x0) = CONST 
    0x1e0: v1e0 = ADDRESS 
    0x1e1: v1e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f6: v1f6 = AND v1e1(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x1f7: v1f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20c: v20c = AND v1f7(0xffffffffffffffffffffffffffffffffffffffff), v1f6
    0x20e: MSTORE v1de(0x0), v20c
    0x20f: v20f(0x20) = CONST 
    0x211: v211(0x20) = ADD v20f(0x20), v1de(0x0)
    0x214: MSTORE v211(0x20), v1dc(0xf)
    0x215: v215(0x20) = CONST 
    0x217: v217(0x40) = ADD v215(0x20), v211(0x20)
    0x218: v218(0x0) = CONST 
    0x21a: v21a = SHA3 v218(0x0), v217(0x40)
    0x21b: v21b(0x0) = CONST 
    0x21f: v21f = SLOAD v21a
    0x220: v220 = SUB v21f, v13d
    0x226: SSTORE v21a, v220
    0x228: v228 = CALLER 
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23e: v23e = AND v229(0xffffffffffffffffffffffffffffffffffffffff), v228
    0x23f: v23f = ADDRESS 
    0x240: v240(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x255: v255 = AND v240(0xffffffffffffffffffffffffffffffffffffffff), v23f
    0x256: v256(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x278: v278(0x40) = CONST 
    0x27a: v27a = MLOAD v278(0x40)
    0x27e: MSTORE v27a, v13d
    0x27f: v27f(0x20) = CONST 
    0x281: v281 = ADD v27f(0x20), v27a
    0x285: v285(0x40) = CONST 
    0x287: v287 = MLOAD v285(0x40)
    0x28a: v28a = SUB v281, v287
    0x28c: LOG3 v287, v28a, v256(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v255, v23e
    0x28d: v28d = CALLVALUE 
    0x28e: v28e(0x6) = CONST 
    0x290: v290(0x0) = CONST 
    0x294: v294 = SLOAD v28e(0x6)
    0x295: v295 = ADD v294, v28d
    0x29b: SSTORE v28e(0x6), v295
    0x29d: v29d(0x6f05b59d3b20000) = CONST 
    0x2a6: v2a6(0x6) = CONST 
    0x2a8: v2a8 = SLOAD v2a6(0x6)
    0x2a9: v2a9 = LT v2a8, v29d(0x6f05b59d3b20000)
    0x2aa: v2aa = ISZERO v2a9
    0x2ab: v2ab = ISZERO v2aa
    0x2ac: v2ac(0x31b) = CONST 
    0x2af: JUMPI v2ac(0x31b), v2ab

    Begin block 0x2b0
    prev=[0x18d], succ=[0x30e, 0x312]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b4: v2b4 = SLOAD v2b0(0x0)
    0x2b6: v2b6(0x100) = CONST 
    0x2b9: v2b9(0x1) = EXP v2b6(0x100), v2b0(0x0)
    0x2bb: v2bb = DIV v2b4, v2b9(0x1)
    0x2bc: v2bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d1: v2d1 = AND v2bc(0xffffffffffffffffffffffffffffffffffffffff), v2bb
    0x2d2: v2d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e7: v2e7 = AND v2d2(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0x2e8: v2e8(0x8fc) = CONST 
    0x2eb: v2eb(0x6) = CONST 
    0x2ed: v2ed = SLOAD v2eb(0x6)
    0x2f0: v2f0 = ISZERO v2ed
    0x2f1: v2f1 = MUL v2f0, v2e8(0x8fc)
    0x2f3: v2f3(0x40) = CONST 
    0x2f5: v2f5 = MLOAD v2f3(0x40)
    0x2f6: v2f6(0x0) = CONST 
    0x2f8: v2f8(0x40) = CONST 
    0x2fa: v2fa = MLOAD v2f8(0x40)
    0x2fd: v2fd = SUB v2f5, v2fa
    0x302: v302 = CALL v2f1, v2e7, v2ed, v2fa, v2fd, v2fa, v2f6(0x0)
    0x308: v308 = ISZERO v302
    0x309: v309 = ISZERO v308
    0x30a: v30a(0x312) = CONST 
    0x30d: JUMPI v30a(0x312), v309

    Begin block 0x30e
    prev=[0x2b0], succ=[]
    =================================
    0x30e: v30e(0x0) = CONST 
    0x311: REVERT v30e(0x0), v30e(0x0)

    Begin block 0x312
    prev=[0x2b0], succ=[0x31b]
    =================================
    0x313: v313(0x0) = CONST 
    0x315: v315(0x6) = CONST 
    0x319: SSTORE v315(0x6), v313(0x0)
    0x2e84: v2e84(0x31b) = CONST 
    0x2ea4: JUMP v2e84(0x31b)

    Begin block 0x31b
    prev=[0x18d, 0x312], succ=[]
    =================================
    0x31d: STOP 

}

function 0x10aa(v10aaarg0, v10aaarg1, v10aaarg2) private {
    Begin block 0x10aa
    prev=[], succ=[0x10b5]
    =================================
    0x10ab: v10ab(0x10b5) = CONST 
    0x10ae: v10ae = CALLER 
    0x10b1: v10b1(0x13f1) = CONST 
    0x10b4: CALLPRIVATE v10b1(0x13f1), v10aaarg0, v10aaarg1, v10ae, v10ab(0x10b5)

    Begin block 0x10b5
    prev=[0x10aa], succ=[]
    =================================
    0x10b8: RETURNPRIVATE v10aaarg2

}

function 0x10b9(v10b9arg0, v10b9arg1, v10b9arg2, v10b9arg3) private {
    Begin block 0x10b9
    prev=[], succ=[0x10c9]
    =================================
    0x10ba: v10ba(0x0) = CONST 
    0x10c0: v10c0(0x10c9) = CONST 
    0x10c5: v10c5(0x971) = CONST 
    0x10c8: v10c8_0 = CALLPRIVATE v10c5(0x971), v10b9arg1, v10b9arg2, v10c0(0x10c9)

    Begin block 0x10c9
    prev=[0x10b9], succ=[0x10cf, 0x122e]
    =================================
    0x10ca: v10ca = ISZERO v10c8_0
    0x10cb: v10cb(0x122e) = CONST 
    0x10ce: JUMPI v10cb(0x122e), v10ca

    Begin block 0x10cf
    prev=[0x10c9], succ=[0x11a8]
    =================================
    0x10d0: v10d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e5: v10e5 = AND v10d0(0xffffffffffffffffffffffffffffffffffffffff), v10b9arg2
    0x10e6: v10e6(0x8f4ffcb1) = CONST 
    0x10eb: v10eb = CALLER 
    0x10ed: v10ed = ADDRESS 
    0x10ef: v10ef(0x40) = CONST 
    0x10f1: v10f1 = MLOAD v10ef(0x40)
    0x10f3: v10f3(0xffffffff) = CONST 
    0x10f8: v10f8(0x8f4ffcb1) = AND v10f3(0xffffffff), v10e6(0x8f4ffcb1)
    0x10f9: v10f9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1117: v1117(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v10f9(0x100000000000000000000000000000000000000000000000000000000), v10f8(0x8f4ffcb1)
    0x1119: MSTORE v10f1, v1117(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x111a: v111a(0x4) = CONST 
    0x111c: v111c = ADD v111a(0x4), v10f1
    0x111f: v111f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1134: v1134 = AND v111f(0xffffffffffffffffffffffffffffffffffffffff), v10eb
    0x1135: v1135(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114a: v114a = AND v1135(0xffffffffffffffffffffffffffffffffffffffff), v1134
    0x114c: MSTORE v111c, v114a
    0x114d: v114d(0x20) = CONST 
    0x114f: v114f = ADD v114d(0x20), v111c
    0x1152: MSTORE v114f, v10b9arg1
    0x1153: v1153(0x20) = CONST 
    0x1155: v1155 = ADD v1153(0x20), v114f
    0x1157: v1157(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116c: v116c = AND v1157(0xffffffffffffffffffffffffffffffffffffffff), v10ed
    0x116d: v116d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1182: v1182 = AND v116d(0xffffffffffffffffffffffffffffffffffffffff), v116c
    0x1184: MSTORE v1155, v1182
    0x1185: v1185(0x20) = CONST 
    0x1187: v1187 = ADD v1185(0x20), v1155
    0x1189: v1189(0x20) = CONST 
    0x118b: v118b = ADD v1189(0x20), v1187
    0x118e: v118e = SUB v118b, v111c
    0x1190: MSTORE v1187, v118e
    0x1194: v1194 = MLOAD v10b9arg0
    0x1196: MSTORE v118b, v1194
    0x1197: v1197(0x20) = CONST 
    0x1199: v1199 = ADD v1197(0x20), v118b
    0x119d: v119d = MLOAD v10b9arg0
    0x119f: v119f(0x20) = CONST 
    0x11a1: v11a1 = ADD v119f(0x20), v10b9arg0
    0x11a6: v11a6(0x0) = CONST 
    0x9284: v9284(0x11a8) = CONST 
    0x92a4: JUMP v9284(0x11a8)

    Begin block 0x11a8
    prev=[0x10cf, 0x11b1], succ=[0x11b1, 0x11c3]
    =================================
    0x11a8_0x0: v11a8_0 = PHI v11a6(0x0), v11bc
    0x11ab: v11ab = LT v11a8_0, v119d
    0x11ac: v11ac = ISZERO v11ab
    0x11ad: v11ad(0x11c3) = CONST 
    0x11b0: JUMPI v11ad(0x11c3), v11ac

    Begin block 0x11b1
    prev=[0x11a8], succ=[0x11a8]
    =================================
    0x11b1_0x0: v11b1_0 = PHI v11a6(0x0), v11bc
    0x11b3: v11b3 = ADD v11a1, v11b1_0
    0x11b4: v11b4 = MLOAD v11b3
    0x11b7: v11b7 = ADD v1199, v11b1_0
    0x11b8: MSTORE v11b7, v11b4
    0x11b9: v11b9(0x20) = CONST 
    0x11bc: v11bc = ADD v11b1_0, v11b9(0x20)
    0x11bf: v11bf(0x11a8) = CONST 
    0x11c2: JUMP v11bf(0x11a8)

    Begin block 0x11c3
    prev=[0x11a8], succ=[0x11d7, 0x11f0]
    =================================
    0x11cc: v11cc = ADD v119d, v1199
    0x11ce: v11ce(0x1f) = CONST 
    0x11d0: v11d0 = AND v11ce(0x1f), v119d
    0x11d2: v11d2 = ISZERO v11d0
    0x11d3: v11d3(0x11f0) = CONST 
    0x11d6: JUMPI v11d3(0x11f0), v11d2

    Begin block 0x11d7
    prev=[0x11c3], succ=[0x11f0]
    =================================
    0x11d9: v11d9 = SUB v11cc, v11d0
    0x11db: v11db = MLOAD v11d9
    0x11dc: v11dc(0x1) = CONST 
    0x11df: v11df(0x20) = CONST 
    0x11e1: v11e1 = SUB v11df(0x20), v11d0
    0x11e2: v11e2(0x100) = CONST 
    0x11e5: v11e5 = EXP v11e2(0x100), v11e1
    0x11e6: v11e6 = SUB v11e5, v11dc(0x1)
    0x11e7: v11e7 = NOT v11e6
    0x11e8: v11e8 = AND v11e7, v11db
    0x11ea: MSTORE v11d9, v11e8
    0x11eb: v11eb(0x20) = CONST 
    0x11ed: v11ed = ADD v11eb(0x20), v11d9
    0x9c84: v9c84(0x11f0) = CONST 
    0x9ca4: JUMP v9c84(0x11f0)

    Begin block 0x11f0
    prev=[0x11c3, 0x11d7], succ=[0x120d, 0x1211]
    =================================
    0x11f0_0x1: v11f0_1 = PHI v11cc, v11ed
    0x11f9: v11f9(0x0) = CONST 
    0x11fb: v11fb(0x40) = CONST 
    0x11fd: v11fd = MLOAD v11fb(0x40)
    0x1200: v1200 = SUB v11f0_1, v11fd
    0x1202: v1202(0x0) = CONST 
    0x1206: v1206 = EXTCODESIZE v10e5
    0x1207: v1207 = ISZERO v1206
    0x1208: v1208 = ISZERO v1207
    0x1209: v1209(0x1211) = CONST 
    0x120c: JUMPI v1209(0x1211), v1208

    Begin block 0x120d
    prev=[0x11f0], succ=[]
    =================================
    0x120d: v120d(0x0) = CONST 
    0x1210: REVERT v120d(0x0), v120d(0x0)

    Begin block 0x1211
    prev=[0x11f0], succ=[0x121e, 0x1222]
    =================================
    0x1212: v1212(0x2c6) = CONST 
    0x1215: v1215 = GAS 
    0x1216: v1216 = SUB v1215, v1212(0x2c6)
    0x1217: v1217 = CALL v1216, v10e5, v1202(0x0), v11fd, v1200, v11fd, v11f9(0x0)
    0x1218: v1218 = ISZERO v1217
    0x1219: v1219 = ISZERO v1218
    0x121a: v121a(0x1222) = CONST 
    0x121d: JUMPI v121a(0x1222), v1219

    Begin block 0x121e
    prev=[0x1211], succ=[]
    =================================
    0x121e: v121e(0x0) = CONST 
    0x1221: REVERT v121e(0x0), v121e(0x0)

    Begin block 0x1222
    prev=[0x1211], succ=[0x17626]
    =================================
    0x1226: v1226(0x1) = CONST 
    0x122a: v122a(0x17626) = CONST 
    0x122d: JUMP v122a(0x17626)

    Begin block 0x17626
    prev=[0x1222], succ=[]
    =================================
    0x1762d: RETURNPRIVATE v10b9arg3, v1226(0x1)

    Begin block 0x122e
    prev=[0x10c9], succ=[0x17700]
    =================================
    0xa684: va684(0x17700) = CONST 
    0xa6a4: JUMP va684(0x17700)

    Begin block 0x17700
    prev=[0x122e], succ=[]
    =================================
    0x17707: RETURNPRIVATE v10b9arg3, v10ba(0x0)

}

function 0x12be(v12bearg0, v12bearg1) private {
    Begin block 0x12be
    prev=[], succ=[0x1315, 0x1319]
    =================================
    0x12bf: v12bf(0x0) = CONST 
    0x12c3: v12c3 = SLOAD v12bf(0x0)
    0x12c5: v12c5(0x100) = CONST 
    0x12c8: v12c8(0x1) = EXP v12c5(0x100), v12bf(0x0)
    0x12ca: v12ca = DIV v12c3, v12c8(0x1)
    0x12cb: v12cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e0: v12e0 = AND v12cb(0xffffffffffffffffffffffffffffffffffffffff), v12ca
    0x12e1: v12e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f6: v12f6 = AND v12e1(0xffffffffffffffffffffffffffffffffffffffff), v12e0
    0x12f7: v12f7 = CALLER 
    0x12f8: v12f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130d: v130d = AND v12f8(0xffffffffffffffffffffffffffffffffffffffff), v12f7
    0x130e: v130e = EQ v130d, v12f6
    0x130f: v130f = ISZERO v130e
    0x1310: v1310 = ISZERO v130f
    0x1311: v1311(0x1319) = CONST 
    0x1314: JUMPI v1311(0x1319), v1310

    Begin block 0x1315
    prev=[0x12be], succ=[0x1764d]
    =================================
    0x1315: v1315(0x1764d) = CONST 
    0x1318: JUMP v1315(0x1764d)

    Begin block 0x1764d
    prev=[0x1315], succ=[]
    =================================
    0x1764f: RETURNPRIVATE v12bearg1

    Begin block 0x1319
    prev=[0x12be], succ=[0x17748]
    =================================
    0x131b: v131b(0x0) = CONST 
    0x131e: v131e(0x100) = CONST 
    0x1321: v1321(0x1) = EXP v131e(0x100), v131b(0x0)
    0x1323: v1323 = SLOAD v131b(0x0)
    0x1325: v1325(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x133a: v133a(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1325(0xffffffffffffffffffffffffffffffffffffffff), v1321(0x1)
    0x133b: v133b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v133a(0xffffffffffffffffffffffffffffffffffffffff)
    0x133c: v133c = AND v133b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1323
    0x133f: v133f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1354: v1354 = AND v133f(0xffffffffffffffffffffffffffffffffffffffff), v12bearg0
    0x1355: v1355 = MUL v1354, v1321(0x1)
    0x1356: v1356 = OR v1355, v133c
    0x1358: SSTORE v131b(0x0), v1356
    0xb084: vb084(0x17748) = CONST 
    0xb0a4: JUMP vb084(0x17748)

    Begin block 0x17748
    prev=[0x1319], succ=[]
    =================================
    0x1774a: RETURNPRIVATE v12bearg1

}

function 0x135d(v135darg0) private {
    Begin block 0x135d
    prev=[], succ=[0x1369, 0x1766f]
    =================================
    0x135e: v135e(0x7) = CONST 
    0x1360: v1360 = SLOAD v135e(0x7)
    0x1361: v1361 = TIMESTAMP 
    0x1362: v1362 = LT v1361, v1360
    0x1363: v1363 = ISZERO v1362
    0x1364: v1364 = ISZERO v1363
    0x1365: v1365(0x1766f) = CONST 
    0x1368: JUMPI v1365(0x1766f), v1364

    Begin block 0x1369
    prev=[0x135d], succ=[0x13c7, 0x13cb]
    =================================
    0x1369: v1369(0x0) = CONST 
    0x136d: v136d = SLOAD v1369(0x0)
    0x136f: v136f(0x100) = CONST 
    0x1372: v1372(0x1) = EXP v136f(0x100), v1369(0x0)
    0x1374: v1374 = DIV v136d, v1372(0x1)
    0x1375: v1375(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138a: v138a = AND v1375(0xffffffffffffffffffffffffffffffffffffffff), v1374
    0x138b: v138b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a0: v13a0 = AND v138b(0xffffffffffffffffffffffffffffffffffffffff), v138a
    0x13a1: v13a1(0x8fc) = CONST 
    0x13a4: v13a4(0x6) = CONST 
    0x13a6: v13a6 = SLOAD v13a4(0x6)
    0x13a9: v13a9 = ISZERO v13a6
    0x13aa: v13aa = MUL v13a9, v13a1(0x8fc)
    0x13ac: v13ac(0x40) = CONST 
    0x13ae: v13ae = MLOAD v13ac(0x40)
    0x13af: v13af(0x0) = CONST 
    0x13b1: v13b1(0x40) = CONST 
    0x13b3: v13b3 = MLOAD v13b1(0x40)
    0x13b6: v13b6 = SUB v13ae, v13b3
    0x13bb: v13bb = CALL v13aa, v13a0, v13a6, v13b3, v13b6, v13b3, v13af(0x0)
    0x13c1: v13c1 = ISZERO v13bb
    0x13c2: v13c2 = ISZERO v13c1
    0x13c3: v13c3(0x13cb) = CONST 
    0x13c6: JUMPI v13c3(0x13cb), v13c2

    Begin block 0x13c7
    prev=[0x1369], succ=[]
    =================================
    0x13c7: v13c7(0x0) = CONST 
    0x13ca: REVERT v13c7(0x0), v13c7(0x0)

    Begin block 0x13cb
    prev=[0x1369], succ=[0x17727]
    =================================
    0x13cc: v13cc(0x0) = CONST 
    0x13ce: v13ce(0x6) = CONST 
    0x13d2: SSTORE v13ce(0x6), v13cc(0x0)
    0x13d4: v13d4(0x1) = CONST 
    0x13d6: v13d6(0x9) = CONST 
    0x13d8: v13d8(0x0) = CONST 
    0x13da: v13da(0x100) = CONST 
    0x13dd: v13dd(0x1) = EXP v13da(0x100), v13d8(0x0)
    0x13df: v13df = SLOAD v13d6(0x9)
    0x13e1: v13e1(0xff) = CONST 
    0x13e3: v13e3(0xff) = MUL v13e1(0xff), v13dd(0x1)
    0x13e4: v13e4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v13e3(0xff)
    0x13e5: v13e5 = AND v13e4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v13df
    0x13e8: v13e8(0x0) = ISZERO v13d4(0x1)
    0x13e9: v13e9(0x1) = ISZERO v13e8(0x0)
    0x13ea: v13ea(0x1) = MUL v13e9(0x1), v13dd(0x1)
    0x13eb: v13eb = OR v13ea(0x1), v13e5
    0x13ed: SSTORE v13d6(0x9), v13eb
    0xba84: vba84(0x17727) = CONST 
    0xbaa4: JUMP vba84(0x17727)

    Begin block 0x17727
    prev=[0x13cb], succ=[]
    =================================
    0x17728: RETURNPRIVATE v135darg0

    Begin block 0x1766f
    prev=[0x135d], succ=[]
    =================================
    0x17670: RETURNPRIVATE v135darg0

}

function 0x13f1(v13f1arg0, v13f1arg1, v13f1arg2, v13f1arg3) private {
    Begin block 0x13f1
    prev=[], succ=[0x1414, 0x1418]
    =================================
    0x13f2: v13f2(0x0) = CONST 
    0x13f6: v13f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140b: v140b = AND v13f6(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x140c: v140c = EQ v140b, v13f2(0x0)
    0x140d: v140d = ISZERO v140c
    0x140e: v140e = ISZERO v140d
    0x140f: v140f = ISZERO v140e
    0x1410: v1410(0x1418) = CONST 
    0x1413: JUMPI v1410(0x1418), v140f

    Begin block 0x1414
    prev=[0x13f1], succ=[]
    =================================
    0x1414: v1414(0x0) = CONST 
    0x1417: REVERT v1414(0x0), v1414(0x0)

    Begin block 0x1418
    prev=[0x13f1], succ=[0x1462, 0x1466]
    =================================
    0x141a: v141a(0xf) = CONST 
    0x141c: v141c(0x0) = CONST 
    0x141f: v141f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1434: v1434 = AND v141f(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg2
    0x1435: v1435(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144a: v144a = AND v1435(0xffffffffffffffffffffffffffffffffffffffff), v1434
    0x144c: MSTORE v141c(0x0), v144a
    0x144d: v144d(0x20) = CONST 
    0x144f: v144f(0x20) = ADD v144d(0x20), v141c(0x0)
    0x1452: MSTORE v144f(0x20), v141a(0xf)
    0x1453: v1453(0x20) = CONST 
    0x1455: v1455(0x40) = ADD v1453(0x20), v144f(0x20)
    0x1456: v1456(0x0) = CONST 
    0x1458: v1458 = SHA3 v1456(0x0), v1455(0x40)
    0x1459: v1459 = SLOAD v1458
    0x145a: v145a = LT v1459, v13f1arg0
    0x145b: v145b = ISZERO v145a
    0x145c: v145c = ISZERO v145b
    0x145d: v145d = ISZERO v145c
    0x145e: v145e(0x1466) = CONST 
    0x1461: JUMPI v145e(0x1466), v145d

    Begin block 0x1462
    prev=[0x1418], succ=[]
    =================================
    0x1462: v1462(0x0) = CONST 
    0x1465: REVERT v1462(0x0), v1462(0x0)

    Begin block 0x1466
    prev=[0x1418], succ=[0x14f0, 0x14f4]
    =================================
    0x1467: v1467(0xf) = CONST 
    0x1469: v1469(0x0) = CONST 
    0x146c: v146c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1481: v1481 = AND v146c(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x1482: v1482(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1497: v1497 = AND v1482(0xffffffffffffffffffffffffffffffffffffffff), v1481
    0x1499: MSTORE v1469(0x0), v1497
    0x149a: v149a(0x20) = CONST 
    0x149c: v149c(0x20) = ADD v149a(0x20), v1469(0x0)
    0x149f: MSTORE v149c(0x20), v1467(0xf)
    0x14a0: v14a0(0x20) = CONST 
    0x14a2: v14a2(0x40) = ADD v14a0(0x20), v149c(0x20)
    0x14a3: v14a3(0x0) = CONST 
    0x14a5: v14a5 = SHA3 v14a3(0x0), v14a2(0x40)
    0x14a6: v14a6 = SLOAD v14a5
    0x14a8: v14a8(0xf) = CONST 
    0x14aa: v14aa(0x0) = CONST 
    0x14ad: v14ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c2: v14c2 = AND v14ad(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x14c3: v14c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d8: v14d8 = AND v14c3(0xffffffffffffffffffffffffffffffffffffffff), v14c2
    0x14da: MSTORE v14aa(0x0), v14d8
    0x14db: v14db(0x20) = CONST 
    0x14dd: v14dd(0x20) = ADD v14db(0x20), v14aa(0x0)
    0x14e0: MSTORE v14dd(0x20), v14a8(0xf)
    0x14e1: v14e1(0x20) = CONST 
    0x14e3: v14e3(0x40) = ADD v14e1(0x20), v14dd(0x20)
    0x14e4: v14e4(0x0) = CONST 
    0x14e6: v14e6 = SHA3 v14e4(0x0), v14e3(0x40)
    0x14e7: v14e7 = SLOAD v14e6
    0x14e8: v14e8 = ADD v14e7, v13f1arg0
    0x14e9: v14e9 = GT v14e8, v14a6
    0x14ea: v14ea = ISZERO v14e9
    0x14eb: v14eb = ISZERO v14ea
    0x14ec: v14ec(0x14f4) = CONST 
    0x14ef: JUMPI v14ec(0x14f4), v14eb

    Begin block 0x14f0
    prev=[0x1466], succ=[]
    =================================
    0x14f0: v14f0(0x0) = CONST 
    0x14f3: REVERT v14f0(0x0), v14f0(0x0)

    Begin block 0x14f4
    prev=[0x1466], succ=[0x1700, 0x1701]
    =================================
    0x14f5: v14f5(0xf) = CONST 
    0x14f7: v14f7(0x0) = CONST 
    0x14fa: v14fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x150f: v150f = AND v14fa(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x1510: v1510(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1525: v1525 = AND v1510(0xffffffffffffffffffffffffffffffffffffffff), v150f
    0x1527: MSTORE v14f7(0x0), v1525
    0x1528: v1528(0x20) = CONST 
    0x152a: v152a(0x20) = ADD v1528(0x20), v14f7(0x0)
    0x152d: MSTORE v152a(0x20), v14f5(0xf)
    0x152e: v152e(0x20) = CONST 
    0x1530: v1530(0x40) = ADD v152e(0x20), v152a(0x20)
    0x1531: v1531(0x0) = CONST 
    0x1533: v1533 = SHA3 v1531(0x0), v1530(0x40)
    0x1534: v1534 = SLOAD v1533
    0x1535: v1535(0xf) = CONST 
    0x1537: v1537(0x0) = CONST 
    0x153a: v153a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154f: v154f = AND v153a(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg2
    0x1550: v1550(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1565: v1565 = AND v1550(0xffffffffffffffffffffffffffffffffffffffff), v154f
    0x1567: MSTORE v1537(0x0), v1565
    0x1568: v1568(0x20) = CONST 
    0x156a: v156a(0x20) = ADD v1568(0x20), v1537(0x0)
    0x156d: MSTORE v156a(0x20), v1535(0xf)
    0x156e: v156e(0x20) = CONST 
    0x1570: v1570(0x40) = ADD v156e(0x20), v156a(0x20)
    0x1571: v1571(0x0) = CONST 
    0x1573: v1573 = SHA3 v1571(0x0), v1570(0x40)
    0x1574: v1574 = SLOAD v1573
    0x1575: v1575 = ADD v1574, v1534
    0x1579: v1579(0xf) = CONST 
    0x157b: v157b(0x0) = CONST 
    0x157e: v157e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1593: v1593 = AND v157e(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg2
    0x1594: v1594(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a9: v15a9 = AND v1594(0xffffffffffffffffffffffffffffffffffffffff), v1593
    0x15ab: MSTORE v157b(0x0), v15a9
    0x15ac: v15ac(0x20) = CONST 
    0x15ae: v15ae(0x20) = ADD v15ac(0x20), v157b(0x0)
    0x15b1: MSTORE v15ae(0x20), v1579(0xf)
    0x15b2: v15b2(0x20) = CONST 
    0x15b4: v15b4(0x40) = ADD v15b2(0x20), v15ae(0x20)
    0x15b5: v15b5(0x0) = CONST 
    0x15b7: v15b7 = SHA3 v15b5(0x0), v15b4(0x40)
    0x15b8: v15b8(0x0) = CONST 
    0x15bc: v15bc = SLOAD v15b7
    0x15bd: v15bd = SUB v15bc, v13f1arg0
    0x15c3: SSTORE v15b7, v15bd
    0x15c6: v15c6(0xf) = CONST 
    0x15c8: v15c8(0x0) = CONST 
    0x15cb: v15cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e0: v15e0 = AND v15cb(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x15e1: v15e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f6: v15f6 = AND v15e1(0xffffffffffffffffffffffffffffffffffffffff), v15e0
    0x15f8: MSTORE v15c8(0x0), v15f6
    0x15f9: v15f9(0x20) = CONST 
    0x15fb: v15fb(0x20) = ADD v15f9(0x20), v15c8(0x0)
    0x15fe: MSTORE v15fb(0x20), v15c6(0xf)
    0x15ff: v15ff(0x20) = CONST 
    0x1601: v1601(0x40) = ADD v15ff(0x20), v15fb(0x20)
    0x1602: v1602(0x0) = CONST 
    0x1604: v1604 = SHA3 v1602(0x0), v1601(0x40)
    0x1605: v1605(0x0) = CONST 
    0x1609: v1609 = SLOAD v1604
    0x160a: v160a = ADD v1609, v13f1arg0
    0x1610: SSTORE v1604, v160a
    0x1613: v1613(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1628: v1628 = AND v1613(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x162a: v162a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x163f: v163f = AND v162a(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg2
    0x1640: v1640(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1662: v1662(0x40) = CONST 
    0x1664: v1664 = MLOAD v1662(0x40)
    0x1668: MSTORE v1664, v13f1arg0
    0x1669: v1669(0x20) = CONST 
    0x166b: v166b = ADD v1669(0x20), v1664
    0x166f: v166f(0x40) = CONST 
    0x1671: v1671 = MLOAD v166f(0x40)
    0x1674: v1674 = SUB v166b, v1671
    0x1676: LOG3 v1671, v1674, v1640(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v163f, v1628
    0x1678: v1678(0xf) = CONST 
    0x167a: v167a(0x0) = CONST 
    0x167d: v167d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1692: v1692 = AND v167d(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg1
    0x1693: v1693(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a8: v16a8 = AND v1693(0xffffffffffffffffffffffffffffffffffffffff), v1692
    0x16aa: MSTORE v167a(0x0), v16a8
    0x16ab: v16ab(0x20) = CONST 
    0x16ad: v16ad(0x20) = ADD v16ab(0x20), v167a(0x0)
    0x16b0: MSTORE v16ad(0x20), v1678(0xf)
    0x16b1: v16b1(0x20) = CONST 
    0x16b3: v16b3(0x40) = ADD v16b1(0x20), v16ad(0x20)
    0x16b4: v16b4(0x0) = CONST 
    0x16b6: v16b6 = SHA3 v16b4(0x0), v16b3(0x40)
    0x16b7: v16b7 = SLOAD v16b6
    0x16b8: v16b8(0xf) = CONST 
    0x16ba: v16ba(0x0) = CONST 
    0x16bd: v16bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d2: v16d2 = AND v16bd(0xffffffffffffffffffffffffffffffffffffffff), v13f1arg2
    0x16d3: v16d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e8: v16e8 = AND v16d3(0xffffffffffffffffffffffffffffffffffffffff), v16d2
    0x16ea: MSTORE v16ba(0x0), v16e8
    0x16eb: v16eb(0x20) = CONST 
    0x16ed: v16ed(0x20) = ADD v16eb(0x20), v16ba(0x0)
    0x16f0: MSTORE v16ed(0x20), v16b8(0xf)
    0x16f1: v16f1(0x20) = CONST 
    0x16f3: v16f3(0x40) = ADD v16f1(0x20), v16ed(0x20)
    0x16f4: v16f4(0x0) = CONST 
    0x16f6: v16f6 = SHA3 v16f4(0x0), v16f3(0x40)
    0x16f7: v16f7 = SLOAD v16f6
    0x16f8: v16f8 = ADD v16f7, v16b7
    0x16f9: v16f9 = EQ v16f8, v1575
    0x16fa: v16fa = ISZERO v16f9
    0x16fb: v16fb = ISZERO v16fa
    0x16fc: v16fc(0x1701) = CONST 
    0x16ff: JUMPI v16fc(0x1701), v16fb

    Begin block 0x1700
    prev=[0x14f4], succ=[]
    =================================
    0x1700: THROW 

    Begin block 0x1701
    prev=[0x14f4], succ=[]
    =================================
    0x1706: RETURNPRIVATE v13f1arg3

}

function name()() public {
    Begin block 0x31e
    prev=[], succ=[0x325, 0x329]
    =================================
    0x31f: v31f = CALLVALUE 
    0x320: v320 = ISZERO v31f
    0x321: v321(0x329) = CONST 
    0x324: JUMPI v321(0x329), v320

    Begin block 0x325
    prev=[0x31e], succ=[]
    =================================
    0x325: v325(0x0) = CONST 
    0x328: REVERT v325(0x0), v325(0x0)

    Begin block 0x329
    prev=[0x31e], succ=[0x331]
    =================================
    0x32a: v32a(0x331) = CONST 
    0x32d: v32d(0x8d3) = CONST 
    0x330: v330_0, v330_1 = CALLPRIVATE v32d(0x8d3), v32a(0x331)

    Begin block 0x331
    prev=[0x329], succ=[0x356]
    =================================
    0x332: v332(0x40) = CONST 
    0x334: v334 = MLOAD v332(0x40)
    0x337: v337(0x20) = CONST 
    0x339: v339 = ADD v337(0x20), v334
    0x33c: v33c = SUB v339, v334
    0x33e: MSTORE v334, v33c
    0x342: v342 = MLOAD v330_0
    0x344: MSTORE v339, v342
    0x345: v345(0x20) = CONST 
    0x347: v347 = ADD v345(0x20), v339
    0x34b: v34b = MLOAD v330_0
    0x34d: v34d(0x20) = CONST 
    0x34f: v34f = ADD v34d(0x20), v330_0
    0x354: v354(0x0) = CONST 
    0x3884: v3884(0x356) = CONST 
    0x38a4: JUMP v3884(0x356)

    Begin block 0x356
    prev=[0x331, 0x35f], succ=[0x35f, 0x371]
    =================================
    0x356_0x0: v356_0 = PHI v354(0x0), v36a
    0x359: v359 = LT v356_0, v34b
    0x35a: v35a = ISZERO v359
    0x35b: v35b(0x371) = CONST 
    0x35e: JUMPI v35b(0x371), v35a

    Begin block 0x35f
    prev=[0x356], succ=[0x356]
    =================================
    0x35f_0x0: v35f_0 = PHI v354(0x0), v36a
    0x361: v361 = ADD v34f, v35f_0
    0x362: v362 = MLOAD v361
    0x365: v365 = ADD v347, v35f_0
    0x366: MSTORE v365, v362
    0x367: v367(0x20) = CONST 
    0x36a: v36a = ADD v35f_0, v367(0x20)
    0x36d: v36d(0x356) = CONST 
    0x370: JUMP v36d(0x356)

    Begin block 0x371
    prev=[0x356], succ=[0x385, 0x39e]
    =================================
    0x37a: v37a = ADD v34b, v347
    0x37c: v37c(0x1f) = CONST 
    0x37e: v37e = AND v37c(0x1f), v34b
    0x380: v380 = ISZERO v37e
    0x381: v381(0x39e) = CONST 
    0x384: JUMPI v381(0x39e), v380

    Begin block 0x385
    prev=[0x371], succ=[0x39e]
    =================================
    0x387: v387 = SUB v37a, v37e
    0x389: v389 = MLOAD v387
    0x38a: v38a(0x1) = CONST 
    0x38d: v38d(0x20) = CONST 
    0x38f: v38f = SUB v38d(0x20), v37e
    0x390: v390(0x100) = CONST 
    0x393: v393 = EXP v390(0x100), v38f
    0x394: v394 = SUB v393, v38a(0x1)
    0x395: v395 = NOT v394
    0x396: v396 = AND v395, v389
    0x398: MSTORE v387, v396
    0x399: v399(0x20) = CONST 
    0x39b: v39b = ADD v399(0x20), v387
    0x4284: v4284(0x39e) = CONST 
    0x42a4: JUMP v4284(0x39e)

    Begin block 0x39e
    prev=[0x371, 0x385], succ=[]
    =================================
    0x39e_0x1: v39e_1 = PHI v37a, v39b
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: v3a6 = MLOAD v3a4(0x40)
    0x3a9: v3a9 = SUB v39e_1, v3a6
    0x3ab: RETURN v3a6, v3a9

}

function approve(address,uint256)() public {
    Begin block 0x3ac
    prev=[], succ=[0x3b3, 0x3b7]
    =================================
    0x3ad: v3ad = CALLVALUE 
    0x3ae: v3ae = ISZERO v3ad
    0x3af: v3af(0x3b7) = CONST 
    0x3b2: JUMPI v3af(0x3b7), v3ae

    Begin block 0x3b3
    prev=[0x3ac], succ=[]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b6: REVERT v3b3(0x0), v3b3(0x0)

    Begin block 0x3b7
    prev=[0x3ac], succ=[0x3ec]
    =================================
    0x3b8: v3b8(0x3ec) = CONST 
    0x3bb: v3bb(0x4) = CONST 
    0x3bf: v3bf = CALLDATALOAD v3bb(0x4)
    0x3c0: v3c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d5: v3d5 = AND v3c0(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9(0x24) = ADD v3d7(0x20), v3bb(0x4)
    0x3de: v3de = CALLDATALOAD v3d9(0x24)
    0x3e0: v3e0(0x20) = CONST 
    0x3e2: v3e2(0x44) = ADD v3e0(0x20), v3d9(0x24)
    0x3e8: v3e8(0x971) = CONST 
    0x3eb: v3eb_0 = CALLPRIVATE v3e8(0x971), v3de, v3d5, v3b8(0x3ec)

    Begin block 0x3ec
    prev=[0x3b7], succ=[]
    =================================
    0x3ed: v3ed(0x40) = CONST 
    0x3ef: v3ef = MLOAD v3ed(0x40)
    0x3f2: v3f2 = ISZERO v3eb_0
    0x3f3: v3f3 = ISZERO v3f2
    0x3f4: v3f4 = ISZERO v3f3
    0x3f5: v3f5 = ISZERO v3f4
    0x3f7: MSTORE v3ef, v3f5
    0x3f8: v3f8(0x20) = CONST 
    0x3fa: v3fa = ADD v3f8(0x20), v3ef
    0x3fe: v3fe(0x40) = CONST 
    0x400: v400 = MLOAD v3fe(0x40)
    0x403: v403 = SUB v3fa, v400
    0x405: RETURN v400, v403

}

function totalSupply()() public {
    Begin block 0x406
    prev=[], succ=[0x40d, 0x411]
    =================================
    0x407: v407 = CALLVALUE 
    0x408: v408 = ISZERO v407
    0x409: v409(0x411) = CONST 
    0x40c: JUMPI v409(0x411), v408

    Begin block 0x40d
    prev=[0x406], succ=[]
    =================================
    0x40d: v40d(0x0) = CONST 
    0x410: REVERT v40d(0x0), v40d(0x0)

    Begin block 0x411
    prev=[0x406], succ=[0xa63]
    =================================
    0x412: v412(0x419) = CONST 
    0x415: v415(0xa63) = CONST 
    0x418: JUMP v415(0xa63)

    Begin block 0xa63
    prev=[0x411], succ=[0x419]
    =================================
    0xa64: va64(0x0) = CONST 
    0xa66: va66(0x4) = CONST 
    0xa68: va68 = SLOAD va66(0x4)
    0xa6c: JUMP v412(0x419)

    Begin block 0x419
    prev=[0xa63], succ=[]
    =================================
    0x41a: v41a(0x40) = CONST 
    0x41c: v41c = MLOAD v41a(0x40)
    0x420: MSTORE v41c, va68
    0x421: v421(0x20) = CONST 
    0x423: v423 = ADD v421(0x20), v41c
    0x427: v427(0x40) = CONST 
    0x429: v429 = MLOAD v427(0x40)
    0x42c: v42c = SUB v423, v429
    0x42e: RETURN v429, v42c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x42f
    prev=[], succ=[0x436, 0x43a]
    =================================
    0x430: v430 = CALLVALUE 
    0x431: v431 = ISZERO v430
    0x432: v432(0x43a) = CONST 
    0x435: JUMPI v432(0x43a), v431

    Begin block 0x436
    prev=[0x42f], succ=[]
    =================================
    0x436: v436(0x0) = CONST 
    0x439: REVERT v436(0x0), v436(0x0)

    Begin block 0x43a
    prev=[0x42f], succ=[0xa6d]
    =================================
    0x43b: v43b(0x48e) = CONST 
    0x43e: v43e(0x4) = CONST 
    0x442: v442 = CALLDATALOAD v43e(0x4)
    0x443: v443(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x458: v458 = AND v443(0xffffffffffffffffffffffffffffffffffffffff), v442
    0x45a: v45a(0x20) = CONST 
    0x45c: v45c(0x24) = ADD v45a(0x20), v43e(0x4)
    0x461: v461 = CALLDATALOAD v45c(0x24)
    0x462: v462(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x477: v477 = AND v462(0xffffffffffffffffffffffffffffffffffffffff), v461
    0x479: v479(0x20) = CONST 
    0x47b: v47b(0x44) = ADD v479(0x20), v45c(0x24)
    0x480: v480 = CALLDATALOAD v47b(0x44)
    0x482: v482(0x20) = CONST 
    0x484: v484(0x64) = ADD v482(0x20), v47b(0x44)
    0x48a: v48a(0xa6d) = CONST 
    0x48d: JUMP v48a(0xa6d)

    Begin block 0xa6d
    prev=[0x43a], succ=[0xaf6, 0xafa]
    =================================
    0xa6e: va6e(0x0) = CONST 
    0xa70: va70(0x10) = CONST 
    0xa72: va72(0x0) = CONST 
    0xa75: va75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8a: va8a = AND va75(0xffffffffffffffffffffffffffffffffffffffff), v458
    0xa8b: va8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa0: vaa0 = AND va8b(0xffffffffffffffffffffffffffffffffffffffff), va8a
    0xaa2: MSTORE va72(0x0), vaa0
    0xaa3: vaa3(0x20) = CONST 
    0xaa5: vaa5(0x20) = ADD vaa3(0x20), va72(0x0)
    0xaa8: MSTORE vaa5(0x20), va70(0x10)
    0xaa9: vaa9(0x20) = CONST 
    0xaab: vaab(0x40) = ADD vaa9(0x20), vaa5(0x20)
    0xaac: vaac(0x0) = CONST 
    0xaae: vaae = SHA3 vaac(0x0), vaab(0x40)
    0xaaf: vaaf(0x0) = CONST 
    0xab1: vab1 = CALLER 
    0xab2: vab2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac7: vac7 = AND vab2(0xffffffffffffffffffffffffffffffffffffffff), vab1
    0xac8: vac8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadd: vadd = AND vac8(0xffffffffffffffffffffffffffffffffffffffff), vac7
    0xadf: MSTORE vaaf(0x0), vadd
    0xae0: vae0(0x20) = CONST 
    0xae2: vae2(0x20) = ADD vae0(0x20), vaaf(0x0)
    0xae5: MSTORE vae2(0x20), vaae
    0xae6: vae6(0x20) = CONST 
    0xae8: vae8(0x40) = ADD vae6(0x20), vae2(0x20)
    0xae9: vae9(0x0) = CONST 
    0xaeb: vaeb = SHA3 vae9(0x0), vae8(0x40)
    0xaec: vaec = SLOAD vaeb
    0xaee: vaee = GT v480, vaec
    0xaef: vaef = ISZERO vaee
    0xaf0: vaf0 = ISZERO vaef
    0xaf1: vaf1 = ISZERO vaf0
    0xaf2: vaf2(0xafa) = CONST 
    0xaf5: JUMPI vaf2(0xafa), vaf1

    Begin block 0xaf6
    prev=[0xa6d], succ=[]
    =================================
    0xaf6: vaf6(0x0) = CONST 
    0xaf9: REVERT vaf6(0x0), vaf6(0x0)

    Begin block 0xafa
    prev=[0xa6d], succ=[0xb8f]
    =================================
    0xafc: vafc(0x10) = CONST 
    0xafe: vafe(0x0) = CONST 
    0xb01: vb01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb16: vb16 = AND vb01(0xffffffffffffffffffffffffffffffffffffffff), v458
    0xb17: vb17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2c: vb2c = AND vb17(0xffffffffffffffffffffffffffffffffffffffff), vb16
    0xb2e: MSTORE vafe(0x0), vb2c
    0xb2f: vb2f(0x20) = CONST 
    0xb31: vb31(0x20) = ADD vb2f(0x20), vafe(0x0)
    0xb34: MSTORE vb31(0x20), vafc(0x10)
    0xb35: vb35(0x20) = CONST 
    0xb37: vb37(0x40) = ADD vb35(0x20), vb31(0x20)
    0xb38: vb38(0x0) = CONST 
    0xb3a: vb3a = SHA3 vb38(0x0), vb37(0x40)
    0xb3b: vb3b(0x0) = CONST 
    0xb3d: vb3d = CALLER 
    0xb3e: vb3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb53: vb53 = AND vb3e(0xffffffffffffffffffffffffffffffffffffffff), vb3d
    0xb54: vb54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb69: vb69 = AND vb54(0xffffffffffffffffffffffffffffffffffffffff), vb53
    0xb6b: MSTORE vb3b(0x0), vb69
    0xb6c: vb6c(0x20) = CONST 
    0xb6e: vb6e(0x20) = ADD vb6c(0x20), vb3b(0x0)
    0xb71: MSTORE vb6e(0x20), vb3a
    0xb72: vb72(0x20) = CONST 
    0xb74: vb74(0x40) = ADD vb72(0x20), vb6e(0x20)
    0xb75: vb75(0x0) = CONST 
    0xb77: vb77 = SHA3 vb75(0x0), vb74(0x40)
    0xb78: vb78(0x0) = CONST 
    0xb7c: vb7c = SLOAD vb77
    0xb7d: vb7d = SUB vb7c, v480
    0xb83: SSTORE vb77, vb7d
    0xb85: vb85(0xb8f) = CONST 
    0xb8b: vb8b(0x13f1) = CONST 
    0xb8e: CALLPRIVATE vb8b(0x13f1), v480, v477, v458, vb85(0xb8f)

    Begin block 0xb8f
    prev=[0xafa], succ=[0x48e]
    =================================
    0xb90: vb90(0x1) = CONST 
    0xb99: JUMP v43b(0x48e)

    Begin block 0x48e
    prev=[0xb8f], succ=[]
    =================================
    0x48f: v48f(0x40) = CONST 
    0x491: v491 = MLOAD v48f(0x40)
    0x494: v494 = ISZERO vb90(0x1)
    0x495: v495 = ISZERO v494
    0x496: v496 = ISZERO v495
    0x497: v497 = ISZERO v496
    0x499: MSTORE v491, v497
    0x49a: v49a(0x20) = CONST 
    0x49c: v49c = ADD v49a(0x20), v491
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5 = SUB v49c, v4a2
    0x4a7: RETURN v4a2, v4a5

}

function deadline()() public {
    Begin block 0x4a8
    prev=[], succ=[0x4af, 0x4b3]
    =================================
    0x4a9: v4a9 = CALLVALUE 
    0x4aa: v4aa = ISZERO v4a9
    0x4ab: v4ab(0x4b3) = CONST 
    0x4ae: JUMPI v4ab(0x4b3), v4aa

    Begin block 0x4af
    prev=[0x4a8], succ=[]
    =================================
    0x4af: v4af(0x0) = CONST 
    0x4b2: REVERT v4af(0x0), v4af(0x0)

    Begin block 0x4b3
    prev=[0x4a8], succ=[0xb9a]
    =================================
    0x4b4: v4b4(0x4bb) = CONST 
    0x4b7: v4b7(0xb9a) = CONST 
    0x4ba: JUMP v4b7(0xb9a)

    Begin block 0xb9a
    prev=[0x4b3], succ=[0x4bb]
    =================================
    0xb9b: vb9b(0x7) = CONST 
    0xb9d: vb9d = SLOAD vb9b(0x7)
    0xb9f: JUMP v4b4(0x4bb)

    Begin block 0x4bb
    prev=[0xb9a], succ=[]
    =================================
    0x4bc: v4bc(0x40) = CONST 
    0x4be: v4be = MLOAD v4bc(0x40)
    0x4c2: MSTORE v4be, vb9d
    0x4c3: v4c3(0x20) = CONST 
    0x4c5: v4c5 = ADD v4c3(0x20), v4be
    0x4c9: v4c9(0x40) = CONST 
    0x4cb: v4cb = MLOAD v4c9(0x40)
    0x4ce: v4ce = SUB v4c5, v4cb
    0x4d0: RETURN v4cb, v4ce

}

function decimals()() public {
    Begin block 0x4d1
    prev=[], succ=[0x4d8, 0x4dc]
    =================================
    0x4d2: v4d2 = CALLVALUE 
    0x4d3: v4d3 = ISZERO v4d2
    0x4d4: v4d4(0x4dc) = CONST 
    0x4d7: JUMPI v4d4(0x4dc), v4d3

    Begin block 0x4d8
    prev=[0x4d1], succ=[]
    =================================
    0x4d8: v4d8(0x0) = CONST 
    0x4db: REVERT v4d8(0x0), v4d8(0x0)

    Begin block 0x4dc
    prev=[0x4d1], succ=[0xba0]
    =================================
    0x4dd: v4dd(0x4e4) = CONST 
    0x4e0: v4e0(0xba0) = CONST 
    0x4e3: JUMP v4e0(0xba0)

    Begin block 0xba0
    prev=[0x4dc], succ=[0x4e4]
    =================================
    0xba1: vba1(0x3) = CONST 
    0xba3: vba3(0x0) = CONST 
    0xba6: vba6 = SLOAD vba1(0x3)
    0xba8: vba8(0x100) = CONST 
    0xbab: vbab(0x1) = EXP vba8(0x100), vba3(0x0)
    0xbad: vbad = DIV vba6, vbab(0x1)
    0xbae: vbae(0xff) = CONST 
    0xbb0: vbb0 = AND vbae(0xff), vbad
    0xbb2: JUMP v4dd(0x4e4)

    Begin block 0x4e4
    prev=[0xba0], succ=[]
    =================================
    0x4e5: v4e5(0x40) = CONST 
    0x4e7: v4e7 = MLOAD v4e5(0x40)
    0x4ea: v4ea(0xff) = CONST 
    0x4ec: v4ec = AND v4ea(0xff), vbb0
    0x4ed: v4ed(0xff) = CONST 
    0x4ef: v4ef = AND v4ed(0xff), v4ec
    0x4f1: MSTORE v4e7, v4ef
    0x4f2: v4f2(0x20) = CONST 
    0x4f4: v4f4 = ADD v4f2(0x20), v4e7
    0x4f8: v4f8(0x40) = CONST 
    0x4fa: v4fa = MLOAD v4f8(0x40)
    0x4fd: v4fd = SUB v4f4, v4fa
    0x4ff: RETURN v4fa, v4fd

}

function burn(uint256)() public {
    Begin block 0x500
    prev=[], succ=[0x507, 0x50b]
    =================================
    0x501: v501 = CALLVALUE 
    0x502: v502 = ISZERO v501
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x500], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x500], succ=[0xbb3]
    =================================
    0x50c: v50c(0x521) = CONST 
    0x50f: v50f(0x4) = CONST 
    0x513: v513 = CALLDATALOAD v50f(0x4)
    0x515: v515(0x20) = CONST 
    0x517: v517(0x24) = ADD v515(0x20), v50f(0x4)
    0x51d: v51d(0xbb3) = CONST 
    0x520: JUMP v51d(0xbb3)

    Begin block 0xbb3
    prev=[0x50b], succ=[0xbff, 0xc03]
    =================================
    0xbb4: vbb4(0x0) = CONST 
    0xbb7: vbb7(0xf) = CONST 
    0xbb9: vbb9(0x0) = CONST 
    0xbbb: vbbb = CALLER 
    0xbbc: vbbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd1: vbd1 = AND vbbc(0xffffffffffffffffffffffffffffffffffffffff), vbbb
    0xbd2: vbd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe7: vbe7 = AND vbd2(0xffffffffffffffffffffffffffffffffffffffff), vbd1
    0xbe9: MSTORE vbb9(0x0), vbe7
    0xbea: vbea(0x20) = CONST 
    0xbec: vbec(0x20) = ADD vbea(0x20), vbb9(0x0)
    0xbef: MSTORE vbec(0x20), vbb7(0xf)
    0xbf0: vbf0(0x20) = CONST 
    0xbf2: vbf2(0x40) = ADD vbf0(0x20), vbec(0x20)
    0xbf3: vbf3(0x0) = CONST 
    0xbf5: vbf5 = SHA3 vbf3(0x0), vbf2(0x40)
    0xbf6: vbf6 = SLOAD vbf5
    0xbf7: vbf7 = LT vbf6, v513
    0xbf8: vbf8 = ISZERO vbf7
    0xbf9: vbf9 = ISZERO vbf8
    0xbfa: vbfa = ISZERO vbf9
    0xbfb: vbfb(0xc03) = CONST 
    0xbfe: JUMPI vbfb(0xc03), vbfa

    Begin block 0xbff
    prev=[0xbb3], succ=[]
    =================================
    0xbff: vbff(0x0) = CONST 
    0xc02: REVERT vbff(0x0), vbff(0x0)

    Begin block 0xc03
    prev=[0xbb3], succ=[0x521]
    =================================
    0xc05: vc05(0xf) = CONST 
    0xc07: vc07(0x0) = CONST 
    0xc09: vc09 = CALLER 
    0xc0a: vc0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1f: vc1f = AND vc0a(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0xc20: vc20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc35: vc35 = AND vc20(0xffffffffffffffffffffffffffffffffffffffff), vc1f
    0xc37: MSTORE vc07(0x0), vc35
    0xc38: vc38(0x20) = CONST 
    0xc3a: vc3a(0x20) = ADD vc38(0x20), vc07(0x0)
    0xc3d: MSTORE vc3a(0x20), vc05(0xf)
    0xc3e: vc3e(0x20) = CONST 
    0xc40: vc40(0x40) = ADD vc3e(0x20), vc3a(0x20)
    0xc41: vc41(0x0) = CONST 
    0xc43: vc43 = SHA3 vc41(0x0), vc40(0x40)
    0xc44: vc44(0x0) = CONST 
    0xc48: vc48 = SLOAD vc43
    0xc49: vc49 = SUB vc48, v513
    0xc4f: SSTORE vc43, vc49
    0xc52: vc52(0x4) = CONST 
    0xc54: vc54(0x0) = CONST 
    0xc58: vc58 = SLOAD vc52(0x4)
    0xc59: vc59 = SUB vc58, v513
    0xc5f: SSTORE vc52(0x4), vc59
    0xc61: vc61 = CALLER 
    0xc62: vc62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc77: vc77 = AND vc62(0xffffffffffffffffffffffffffffffffffffffff), vc61
    0xc78: vc78(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xc9a: vc9a(0x40) = CONST 
    0xc9c: vc9c = MLOAD vc9a(0x40)
    0xca0: MSTORE vc9c, v513
    0xca1: vca1(0x20) = CONST 
    0xca3: vca3 = ADD vca1(0x20), vc9c
    0xca7: vca7(0x40) = CONST 
    0xca9: vca9 = MLOAD vca7(0x40)
    0xcac: vcac = SUB vca3, vca9
    0xcae: LOG2 vca9, vcac, vc78(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vc77
    0xcaf: vcaf(0x1) = CONST 
    0xcb6: JUMP v50c(0x521)

    Begin block 0x521
    prev=[0xc03], succ=[]
    =================================
    0x522: v522(0x40) = CONST 
    0x524: v524 = MLOAD v522(0x40)
    0x527: v527 = ISZERO vcaf(0x1)
    0x528: v528 = ISZERO v527
    0x529: v529 = ISZERO v528
    0x52a: v52a = ISZERO v529
    0x52c: MSTORE v524, v52a
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f = ADD v52d(0x20), v524
    0x533: v533(0x40) = CONST 
    0x535: v535 = MLOAD v533(0x40)
    0x538: v538 = SUB v52f, v535
    0x53a: RETURN v535, v538

}

function balanceOf(address)() public {
    Begin block 0x53b
    prev=[], succ=[0x542, 0x546]
    =================================
    0x53c: v53c = CALLVALUE 
    0x53d: v53d = ISZERO v53c
    0x53e: v53e(0x546) = CONST 
    0x541: JUMPI v53e(0x546), v53d

    Begin block 0x542
    prev=[0x53b], succ=[]
    =================================
    0x542: v542(0x0) = CONST 
    0x545: REVERT v542(0x0), v542(0x0)

    Begin block 0x546
    prev=[0x53b], succ=[0xcb7]
    =================================
    0x547: v547(0x572) = CONST 
    0x54a: v54a(0x4) = CONST 
    0x54e: v54e = CALLDATALOAD v54a(0x4)
    0x54f: v54f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x564: v564 = AND v54f(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x566: v566(0x20) = CONST 
    0x568: v568(0x24) = ADD v566(0x20), v54a(0x4)
    0x56e: v56e(0xcb7) = CONST 
    0x571: JUMP v56e(0xcb7)

    Begin block 0xcb7
    prev=[0x546], succ=[0x572]
    =================================
    0xcb8: vcb8(0x0) = CONST 
    0xcba: vcba(0xf) = CONST 
    0xcbc: vcbc(0x0) = CONST 
    0xcbf: vcbf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd4: vcd4 = AND vcbf(0xffffffffffffffffffffffffffffffffffffffff), v564
    0xcd5: vcd5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcea: vcea = AND vcd5(0xffffffffffffffffffffffffffffffffffffffff), vcd4
    0xcec: MSTORE vcbc(0x0), vcea
    0xced: vced(0x20) = CONST 
    0xcef: vcef(0x20) = ADD vced(0x20), vcbc(0x0)
    0xcf2: MSTORE vcef(0x20), vcba(0xf)
    0xcf3: vcf3(0x20) = CONST 
    0xcf5: vcf5(0x40) = ADD vcf3(0x20), vcef(0x20)
    0xcf6: vcf6(0x0) = CONST 
    0xcf8: vcf8 = SHA3 vcf6(0x0), vcf5(0x40)
    0xcf9: vcf9 = SLOAD vcf8
    0xcff: JUMP v547(0x572)

    Begin block 0x572
    prev=[0xcb7], succ=[]
    =================================
    0x573: v573(0x40) = CONST 
    0x575: v575 = MLOAD v573(0x40)
    0x579: MSTORE v575, vcf9
    0x57a: v57a(0x20) = CONST 
    0x57c: v57c = ADD v57a(0x20), v575
    0x580: v580(0x40) = CONST 
    0x582: v582 = MLOAD v580(0x40)
    0x585: v585 = SUB v57c, v582
    0x587: RETURN v582, v585

}

function burnFrom(address,uint256)() public {
    Begin block 0x588
    prev=[], succ=[0x58f, 0x593]
    =================================
    0x589: v589 = CALLVALUE 
    0x58a: v58a = ISZERO v589
    0x58b: v58b(0x593) = CONST 
    0x58e: JUMPI v58b(0x593), v58a

    Begin block 0x58f
    prev=[0x588], succ=[]
    =================================
    0x58f: v58f(0x0) = CONST 
    0x592: REVERT v58f(0x0), v58f(0x0)

    Begin block 0x593
    prev=[0x588], succ=[0xd00]
    =================================
    0x594: v594(0x5c8) = CONST 
    0x597: v597(0x4) = CONST 
    0x59b: v59b = CALLDATALOAD v597(0x4)
    0x59c: v59c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b1: v5b1 = AND v59c(0xffffffffffffffffffffffffffffffffffffffff), v59b
    0x5b3: v5b3(0x20) = CONST 
    0x5b5: v5b5(0x24) = ADD v5b3(0x20), v597(0x4)
    0x5ba: v5ba = CALLDATALOAD v5b5(0x24)
    0x5bc: v5bc(0x20) = CONST 
    0x5be: v5be(0x44) = ADD v5bc(0x20), v5b5(0x24)
    0x5c4: v5c4(0xd00) = CONST 
    0x5c7: JUMP v5c4(0xd00)

    Begin block 0xd00
    prev=[0x593], succ=[0xd4c, 0xd50]
    =================================
    0xd01: vd01(0x0) = CONST 
    0xd04: vd04(0xf) = CONST 
    0xd06: vd06(0x0) = CONST 
    0xd09: vd09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1e: vd1e = AND vd09(0xffffffffffffffffffffffffffffffffffffffff), v5b1
    0xd1f: vd1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd34: vd34 = AND vd1f(0xffffffffffffffffffffffffffffffffffffffff), vd1e
    0xd36: MSTORE vd06(0x0), vd34
    0xd37: vd37(0x20) = CONST 
    0xd39: vd39(0x20) = ADD vd37(0x20), vd06(0x0)
    0xd3c: MSTORE vd39(0x20), vd04(0xf)
    0xd3d: vd3d(0x20) = CONST 
    0xd3f: vd3f(0x40) = ADD vd3d(0x20), vd39(0x20)
    0xd40: vd40(0x0) = CONST 
    0xd42: vd42 = SHA3 vd40(0x0), vd3f(0x40)
    0xd43: vd43 = SLOAD vd42
    0xd44: vd44 = LT vd43, v5ba
    0xd45: vd45 = ISZERO vd44
    0xd46: vd46 = ISZERO vd45
    0xd47: vd47 = ISZERO vd46
    0xd48: vd48(0xd50) = CONST 
    0xd4b: JUMPI vd48(0xd50), vd47

    Begin block 0xd4c
    prev=[0xd00], succ=[]
    =================================
    0xd4c: vd4c(0x0) = CONST 
    0xd4f: REVERT vd4c(0x0), vd4c(0x0)

    Begin block 0xd50
    prev=[0xd00], succ=[0xdd7, 0xddb]
    =================================
    0xd51: vd51(0x10) = CONST 
    0xd53: vd53(0x0) = CONST 
    0xd56: vd56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6b: vd6b = AND vd56(0xffffffffffffffffffffffffffffffffffffffff), v5b1
    0xd6c: vd6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd81: vd81 = AND vd6c(0xffffffffffffffffffffffffffffffffffffffff), vd6b
    0xd83: MSTORE vd53(0x0), vd81
    0xd84: vd84(0x20) = CONST 
    0xd86: vd86(0x20) = ADD vd84(0x20), vd53(0x0)
    0xd89: MSTORE vd86(0x20), vd51(0x10)
    0xd8a: vd8a(0x20) = CONST 
    0xd8c: vd8c(0x40) = ADD vd8a(0x20), vd86(0x20)
    0xd8d: vd8d(0x0) = CONST 
    0xd8f: vd8f = SHA3 vd8d(0x0), vd8c(0x40)
    0xd90: vd90(0x0) = CONST 
    0xd92: vd92 = CALLER 
    0xd93: vd93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda8: vda8 = AND vd93(0xffffffffffffffffffffffffffffffffffffffff), vd92
    0xda9: vda9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbe: vdbe = AND vda9(0xffffffffffffffffffffffffffffffffffffffff), vda8
    0xdc0: MSTORE vd90(0x0), vdbe
    0xdc1: vdc1(0x20) = CONST 
    0xdc3: vdc3(0x20) = ADD vdc1(0x20), vd90(0x0)
    0xdc6: MSTORE vdc3(0x20), vd8f
    0xdc7: vdc7(0x20) = CONST 
    0xdc9: vdc9(0x40) = ADD vdc7(0x20), vdc3(0x20)
    0xdca: vdca(0x0) = CONST 
    0xdcc: vdcc = SHA3 vdca(0x0), vdc9(0x40)
    0xdcd: vdcd = SLOAD vdcc
    0xdcf: vdcf = GT v5ba, vdcd
    0xdd0: vdd0 = ISZERO vdcf
    0xdd1: vdd1 = ISZERO vdd0
    0xdd2: vdd2 = ISZERO vdd1
    0xdd3: vdd3(0xddb) = CONST 
    0xdd6: JUMPI vdd3(0xddb), vdd2

    Begin block 0xdd7
    prev=[0xd50], succ=[]
    =================================
    0xdd7: vdd7(0x0) = CONST 
    0xdda: REVERT vdd7(0x0), vdd7(0x0)

    Begin block 0xddb
    prev=[0xd50], succ=[0x5c8]
    =================================
    0xddd: vddd(0xf) = CONST 
    0xddf: vddf(0x0) = CONST 
    0xde2: vde2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf7: vdf7 = AND vde2(0xffffffffffffffffffffffffffffffffffffffff), v5b1
    0xdf8: vdf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0d: ve0d = AND vdf8(0xffffffffffffffffffffffffffffffffffffffff), vdf7
    0xe0f: MSTORE vddf(0x0), ve0d
    0xe10: ve10(0x20) = CONST 
    0xe12: ve12(0x20) = ADD ve10(0x20), vddf(0x0)
    0xe15: MSTORE ve12(0x20), vddd(0xf)
    0xe16: ve16(0x20) = CONST 
    0xe18: ve18(0x40) = ADD ve16(0x20), ve12(0x20)
    0xe19: ve19(0x0) = CONST 
    0xe1b: ve1b = SHA3 ve19(0x0), ve18(0x40)
    0xe1c: ve1c(0x0) = CONST 
    0xe20: ve20 = SLOAD ve1b
    0xe21: ve21 = SUB ve20, v5ba
    0xe27: SSTORE ve1b, ve21
    0xe2a: ve2a(0x10) = CONST 
    0xe2c: ve2c(0x0) = CONST 
    0xe2f: ve2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe44: ve44 = AND ve2f(0xffffffffffffffffffffffffffffffffffffffff), v5b1
    0xe45: ve45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5a: ve5a = AND ve45(0xffffffffffffffffffffffffffffffffffffffff), ve44
    0xe5c: MSTORE ve2c(0x0), ve5a
    0xe5d: ve5d(0x20) = CONST 
    0xe5f: ve5f(0x20) = ADD ve5d(0x20), ve2c(0x0)
    0xe62: MSTORE ve5f(0x20), ve2a(0x10)
    0xe63: ve63(0x20) = CONST 
    0xe65: ve65(0x40) = ADD ve63(0x20), ve5f(0x20)
    0xe66: ve66(0x0) = CONST 
    0xe68: ve68 = SHA3 ve66(0x0), ve65(0x40)
    0xe69: ve69(0x0) = CONST 
    0xe6b: ve6b = CALLER 
    0xe6c: ve6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe81: ve81 = AND ve6c(0xffffffffffffffffffffffffffffffffffffffff), ve6b
    0xe82: ve82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe97: ve97 = AND ve82(0xffffffffffffffffffffffffffffffffffffffff), ve81
    0xe99: MSTORE ve69(0x0), ve97
    0xe9a: ve9a(0x20) = CONST 
    0xe9c: ve9c(0x20) = ADD ve9a(0x20), ve69(0x0)
    0xe9f: MSTORE ve9c(0x20), ve68
    0xea0: vea0(0x20) = CONST 
    0xea2: vea2(0x40) = ADD vea0(0x20), ve9c(0x20)
    0xea3: vea3(0x0) = CONST 
    0xea5: vea5 = SHA3 vea3(0x0), vea2(0x40)
    0xea6: vea6(0x0) = CONST 
    0xeaa: veaa = SLOAD vea5
    0xeab: veab = SUB veaa, v5ba
    0xeb1: SSTORE vea5, veab
    0xeb4: veb4(0x4) = CONST 
    0xeb6: veb6(0x0) = CONST 
    0xeba: veba = SLOAD veb4(0x4)
    0xebb: vebb = SUB veba, v5ba
    0xec1: SSTORE veb4(0x4), vebb
    0xec4: vec4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed9: ved9 = AND vec4(0xffffffffffffffffffffffffffffffffffffffff), v5b1
    0xeda: veda(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xefc: vefc(0x40) = CONST 
    0xefe: vefe = MLOAD vefc(0x40)
    0xf02: MSTORE vefe, v5ba
    0xf03: vf03(0x20) = CONST 
    0xf05: vf05 = ADD vf03(0x20), vefe
    0xf09: vf09(0x40) = CONST 
    0xf0b: vf0b = MLOAD vf09(0x40)
    0xf0e: vf0e = SUB vf05, vf0b
    0xf10: LOG2 vf0b, vf0e, veda(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), ved9
    0xf11: vf11(0x1) = CONST 
    0xf19: JUMP v594(0x5c8)

    Begin block 0x5c8
    prev=[0xddb], succ=[]
    =================================
    0x5c9: v5c9(0x40) = CONST 
    0x5cb: v5cb = MLOAD v5c9(0x40)
    0x5ce: v5ce = ISZERO vf11(0x1)
    0x5cf: v5cf = ISZERO v5ce
    0x5d0: v5d0 = ISZERO v5cf
    0x5d1: v5d1 = ISZERO v5d0
    0x5d3: MSTORE v5cb, v5d1
    0x5d4: v5d4(0x20) = CONST 
    0x5d6: v5d6 = ADD v5d4(0x20), v5cb
    0x5da: v5da(0x40) = CONST 
    0x5dc: v5dc = MLOAD v5da(0x40)
    0x5df: v5df = SUB v5d6, v5dc
    0x5e1: RETURN v5dc, v5df

}

function amountRaised()() public {
    Begin block 0x5e2
    prev=[], succ=[0x5e9, 0x5ed]
    =================================
    0x5e3: v5e3 = CALLVALUE 
    0x5e4: v5e4 = ISZERO v5e3
    0x5e5: v5e5(0x5ed) = CONST 
    0x5e8: JUMPI v5e5(0x5ed), v5e4

    Begin block 0x5e9
    prev=[0x5e2], succ=[]
    =================================
    0x5e9: v5e9(0x0) = CONST 
    0x5ec: REVERT v5e9(0x0), v5e9(0x0)

    Begin block 0x5ed
    prev=[0x5e2], succ=[0xf1a]
    =================================
    0x5ee: v5ee(0x5f5) = CONST 
    0x5f1: v5f1(0xf1a) = CONST 
    0x5f4: JUMP v5f1(0xf1a)

    Begin block 0xf1a
    prev=[0x5ed], succ=[0x5f5]
    =================================
    0xf1b: vf1b(0x6) = CONST 
    0xf1d: vf1d = SLOAD vf1b(0x6)
    0xf1f: JUMP v5ee(0x5f5)

    Begin block 0x5f5
    prev=[0xf1a], succ=[]
    =================================
    0x5f6: v5f6(0x40) = CONST 
    0x5f8: v5f8 = MLOAD v5f6(0x40)
    0x5fc: MSTORE v5f8, vf1d
    0x5fd: v5fd(0x20) = CONST 
    0x5ff: v5ff = ADD v5fd(0x20), v5f8
    0x603: v603(0x40) = CONST 
    0x605: v605 = MLOAD v603(0x40)
    0x608: v608 = SUB v5ff, v605
    0x60a: RETURN v605, v608

}

function buyPrice()() public {
    Begin block 0x60b
    prev=[], succ=[0x612, 0x616]
    =================================
    0x60c: v60c = CALLVALUE 
    0x60d: v60d = ISZERO v60c
    0x60e: v60e(0x616) = CONST 
    0x611: JUMPI v60e(0x616), v60d

    Begin block 0x612
    prev=[0x60b], succ=[]
    =================================
    0x612: v612(0x0) = CONST 
    0x615: REVERT v612(0x0), v612(0x0)

    Begin block 0x616
    prev=[0x60b], succ=[0xf20]
    =================================
    0x617: v617(0x61e) = CONST 
    0x61a: v61a(0xf20) = CONST 
    0x61d: JUMP v61a(0xf20)

    Begin block 0xf20
    prev=[0x616], succ=[0x61e]
    =================================
    0xf21: vf21(0x5) = CONST 
    0xf23: vf23 = SLOAD vf21(0x5)
    0xf25: JUMP v617(0x61e)

    Begin block 0x61e
    prev=[0xf20], succ=[]
    =================================
    0x61f: v61f(0x40) = CONST 
    0x621: v621 = MLOAD v61f(0x40)
    0x625: MSTORE v621, vf23
    0x626: v626(0x20) = CONST 
    0x628: v628 = ADD v626(0x20), v621
    0x62c: v62c(0x40) = CONST 
    0x62e: v62e = MLOAD v62c(0x40)
    0x631: v631 = SUB v628, v62e
    0x633: RETURN v62e, v631

}

function owner()() public {
    Begin block 0x634
    prev=[], succ=[0x63b, 0x63f]
    =================================
    0x635: v635 = CALLVALUE 
    0x636: v636 = ISZERO v635
    0x637: v637(0x63f) = CONST 
    0x63a: JUMPI v637(0x63f), v636

    Begin block 0x63b
    prev=[0x634], succ=[]
    =================================
    0x63b: v63b(0x0) = CONST 
    0x63e: REVERT v63b(0x0), v63b(0x0)

    Begin block 0x63f
    prev=[0x634], succ=[0xf26]
    =================================
    0x640: v640(0x647) = CONST 
    0x643: v643(0xf26) = CONST 
    0x646: JUMP v643(0xf26)

    Begin block 0xf26
    prev=[0x63f], succ=[0x647]
    =================================
    0xf27: vf27(0x0) = CONST 
    0xf2b: vf2b = SLOAD vf27(0x0)
    0xf2d: vf2d(0x100) = CONST 
    0xf30: vf30(0x1) = EXP vf2d(0x100), vf27(0x0)
    0xf32: vf32 = DIV vf2b, vf30(0x1)
    0xf33: vf33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf48: vf48 = AND vf33(0xffffffffffffffffffffffffffffffffffffffff), vf32
    0xf4a: JUMP v640(0x647)

    Begin block 0x647
    prev=[0xf26], succ=[]
    =================================
    0x648: v648(0x40) = CONST 
    0x64a: v64a = MLOAD v648(0x40)
    0x64d: v64d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x662: v662 = AND v64d(0xffffffffffffffffffffffffffffffffffffffff), vf48
    0x663: v663(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x678: v678 = AND v663(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x67a: MSTORE v64a, v678
    0x67b: v67b(0x20) = CONST 
    0x67d: v67d = ADD v67b(0x20), v64a
    0x681: v681(0x40) = CONST 
    0x683: v683 = MLOAD v681(0x40)
    0x686: v686 = SUB v67d, v683
    0x688: RETURN v683, v686

}

function symbol()() public {
    Begin block 0x689
    prev=[], succ=[0x690, 0x694]
    =================================
    0x68a: v68a = CALLVALUE 
    0x68b: v68b = ISZERO v68a
    0x68c: v68c(0x694) = CONST 
    0x68f: JUMPI v68c(0x694), v68b

    Begin block 0x690
    prev=[0x689], succ=[]
    =================================
    0x690: v690(0x0) = CONST 
    0x693: REVERT v690(0x0), v690(0x0)

    Begin block 0x694
    prev=[0x689], succ=[0x69c]
    =================================
    0x695: v695(0x69c) = CONST 
    0x698: v698(0xf4b) = CONST 
    0x69b: v69b_0, v69b_1 = CALLPRIVATE v698(0xf4b), v695(0x69c)

    Begin block 0x69c
    prev=[0x694], succ=[0x6c1]
    =================================
    0x69d: v69d(0x40) = CONST 
    0x69f: v69f = MLOAD v69d(0x40)
    0x6a2: v6a2(0x20) = CONST 
    0x6a4: v6a4 = ADD v6a2(0x20), v69f
    0x6a7: v6a7 = SUB v6a4, v69f
    0x6a9: MSTORE v69f, v6a7
    0x6ad: v6ad = MLOAD v69b_0
    0x6af: MSTORE v6a4, v6ad
    0x6b0: v6b0(0x20) = CONST 
    0x6b2: v6b2 = ADD v6b0(0x20), v6a4
    0x6b6: v6b6 = MLOAD v69b_0
    0x6b8: v6b8(0x20) = CONST 
    0x6ba: v6ba = ADD v6b8(0x20), v69b_0
    0x6bf: v6bf(0x0) = CONST 
    0x4c84: v4c84(0x6c1) = CONST 
    0x4ca4: JUMP v4c84(0x6c1)

    Begin block 0x6c1
    prev=[0x69c, 0x6ca], succ=[0x6ca, 0x6dc]
    =================================
    0x6c1_0x0: v6c1_0 = PHI v6bf(0x0), v6d5
    0x6c4: v6c4 = LT v6c1_0, v6b6
    0x6c5: v6c5 = ISZERO v6c4
    0x6c6: v6c6(0x6dc) = CONST 
    0x6c9: JUMPI v6c6(0x6dc), v6c5

    Begin block 0x6ca
    prev=[0x6c1], succ=[0x6c1]
    =================================
    0x6ca_0x0: v6ca_0 = PHI v6bf(0x0), v6d5
    0x6cc: v6cc = ADD v6ba, v6ca_0
    0x6cd: v6cd = MLOAD v6cc
    0x6d0: v6d0 = ADD v6b2, v6ca_0
    0x6d1: MSTORE v6d0, v6cd
    0x6d2: v6d2(0x20) = CONST 
    0x6d5: v6d5 = ADD v6ca_0, v6d2(0x20)
    0x6d8: v6d8(0x6c1) = CONST 
    0x6db: JUMP v6d8(0x6c1)

    Begin block 0x6dc
    prev=[0x6c1], succ=[0x6f0, 0x709]
    =================================
    0x6e5: v6e5 = ADD v6b6, v6b2
    0x6e7: v6e7(0x1f) = CONST 
    0x6e9: v6e9 = AND v6e7(0x1f), v6b6
    0x6eb: v6eb = ISZERO v6e9
    0x6ec: v6ec(0x709) = CONST 
    0x6ef: JUMPI v6ec(0x709), v6eb

    Begin block 0x6f0
    prev=[0x6dc], succ=[0x709]
    =================================
    0x6f2: v6f2 = SUB v6e5, v6e9
    0x6f4: v6f4 = MLOAD v6f2
    0x6f5: v6f5(0x1) = CONST 
    0x6f8: v6f8(0x20) = CONST 
    0x6fa: v6fa = SUB v6f8(0x20), v6e9
    0x6fb: v6fb(0x100) = CONST 
    0x6fe: v6fe = EXP v6fb(0x100), v6fa
    0x6ff: v6ff = SUB v6fe, v6f5(0x1)
    0x700: v700 = NOT v6ff
    0x701: v701 = AND v700, v6f4
    0x703: MSTORE v6f2, v701
    0x704: v704(0x20) = CONST 
    0x706: v706 = ADD v704(0x20), v6f2
    0x5684: v5684(0x709) = CONST 
    0x56a4: JUMP v5684(0x709)

    Begin block 0x709
    prev=[0x6dc, 0x6f0], succ=[]
    =================================
    0x709_0x1: v709_1 = PHI v6e5, v706
    0x70f: v70f(0x40) = CONST 
    0x711: v711 = MLOAD v70f(0x40)
    0x714: v714 = SUB v709_1, v711
    0x716: RETURN v711, v714

}

function setPrices(uint256)() public {
    Begin block 0x717
    prev=[], succ=[0x71e, 0x722]
    =================================
    0x718: v718 = CALLVALUE 
    0x719: v719 = ISZERO v718
    0x71a: v71a(0x722) = CONST 
    0x71d: JUMPI v71a(0x722), v719

    Begin block 0x71e
    prev=[0x717], succ=[]
    =================================
    0x71e: v71e(0x0) = CONST 
    0x721: REVERT v71e(0x0), v71e(0x0)

    Begin block 0x722
    prev=[0x717], succ=[0x738]
    =================================
    0x723: v723(0x738) = CONST 
    0x726: v726(0x4) = CONST 
    0x72a: v72a = CALLDATALOAD v726(0x4)
    0x72c: v72c(0x20) = CONST 
    0x72e: v72e(0x24) = ADD v72c(0x20), v726(0x4)
    0x734: v734(0xfe9) = CONST 
    0x737: CALLPRIVATE v734(0xfe9), v72a, v723(0x738)

    Begin block 0x738
    prev=[0x722], succ=[]
    =================================
    0x739: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x73a
    prev=[], succ=[0x741, 0x745]
    =================================
    0x73b: v73b = CALLVALUE 
    0x73c: v73c = ISZERO v73b
    0x73d: v73d(0x745) = CONST 
    0x740: JUMPI v73d(0x745), v73c

    Begin block 0x741
    prev=[0x73a], succ=[]
    =================================
    0x741: v741(0x0) = CONST 
    0x744: REVERT v741(0x0), v741(0x0)

    Begin block 0x745
    prev=[0x73a], succ=[0x77a]
    =================================
    0x746: v746(0x77a) = CONST 
    0x749: v749(0x4) = CONST 
    0x74d: v74d = CALLDATALOAD v749(0x4)
    0x74e: v74e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x763: v763 = AND v74e(0xffffffffffffffffffffffffffffffffffffffff), v74d
    0x765: v765(0x20) = CONST 
    0x767: v767(0x24) = ADD v765(0x20), v749(0x4)
    0x76c: v76c = CALLDATALOAD v767(0x24)
    0x76e: v76e(0x20) = CONST 
    0x770: v770(0x44) = ADD v76e(0x20), v767(0x24)
    0x776: v776(0x10aa) = CONST 
    0x779: CALLPRIVATE v776(0x10aa), v76c, v763, v746(0x77a)

    Begin block 0x77a
    prev=[0x745], succ=[]
    =================================
    0x77b: STOP 

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x77c
    prev=[], succ=[0x783, 0x787]
    =================================
    0x77d: v77d = CALLVALUE 
    0x77e: v77e = ISZERO v77d
    0x77f: v77f(0x787) = CONST 
    0x782: JUMPI v77f(0x787), v77e

    Begin block 0x783
    prev=[0x77c], succ=[]
    =================================
    0x783: v783(0x0) = CONST 
    0x786: REVERT v783(0x0), v783(0x0)

    Begin block 0x787
    prev=[0x77c], succ=[0x7ff]
    =================================
    0x788: v788(0x7ff) = CONST 
    0x78b: v78b(0x4) = CONST 
    0x78f: v78f = CALLDATALOAD v78b(0x4)
    0x790: v790(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a5: v7a5 = AND v790(0xffffffffffffffffffffffffffffffffffffffff), v78f
    0x7a7: v7a7(0x20) = CONST 
    0x7a9: v7a9(0x24) = ADD v7a7(0x20), v78b(0x4)
    0x7ae: v7ae = CALLDATALOAD v7a9(0x24)
    0x7b0: v7b0(0x20) = CONST 
    0x7b2: v7b2(0x44) = ADD v7b0(0x20), v7a9(0x24)
    0x7b7: v7b7 = CALLDATALOAD v7b2(0x44)
    0x7b9: v7b9(0x20) = CONST 
    0x7bb: v7bb(0x64) = ADD v7b9(0x20), v7b2(0x44)
    0x7be: v7be = ADD v78b(0x4), v7b7
    0x7c0: v7c0 = CALLDATALOAD v7be
    0x7c2: v7c2(0x20) = CONST 
    0x7c4: v7c4 = ADD v7c2(0x20), v7be
    0x7c8: v7c8(0x1f) = CONST 
    0x7ca: v7ca = ADD v7c8(0x1f), v7c0
    0x7cb: v7cb(0x20) = CONST 
    0x7cf: v7cf = DIV v7ca, v7cb(0x20)
    0x7d0: v7d0 = MUL v7cf, v7cb(0x20)
    0x7d1: v7d1(0x20) = CONST 
    0x7d3: v7d3 = ADD v7d1(0x20), v7d0
    0x7d4: v7d4(0x40) = CONST 
    0x7d6: v7d6 = MLOAD v7d4(0x40)
    0x7d9: v7d9 = ADD v7d6, v7d3
    0x7da: v7da(0x40) = CONST 
    0x7dc: MSTORE v7da(0x40), v7d9
    0x7e4: MSTORE v7d6, v7c0
    0x7e5: v7e5(0x20) = CONST 
    0x7e7: v7e7 = ADD v7e5(0x20), v7d6
    0x7ed: CALLDATACOPY v7e7, v7c4, v7c0
    0x7ef: v7ef = ADD v7e7, v7c0
    0x7fb: v7fb(0x10b9) = CONST 
    0x7fe: v7fe_0 = CALLPRIVATE v7fb(0x10b9), v7d6, v7ae, v7a5, v788(0x7ff)

    Begin block 0x7ff
    prev=[0x787], succ=[]
    =================================
    0x800: v800(0x40) = CONST 
    0x802: v802 = MLOAD v800(0x40)
    0x805: v805 = ISZERO v7fe_0
    0x806: v806 = ISZERO v805
    0x807: v807 = ISZERO v806
    0x808: v808 = ISZERO v807
    0x80a: MSTORE v802, v808
    0x80b: v80b(0x20) = CONST 
    0x80d: v80d = ADD v80b(0x20), v802
    0x811: v811(0x40) = CONST 
    0x813: v813 = MLOAD v811(0x40)
    0x816: v816 = SUB v80d, v813
    0x818: RETURN v813, v816

}

function allowance(address,address)() public {
    Begin block 0x819
    prev=[], succ=[0x820, 0x824]
    =================================
    0x81a: v81a = CALLVALUE 
    0x81b: v81b = ISZERO v81a
    0x81c: v81c(0x824) = CONST 
    0x81f: JUMPI v81c(0x824), v81b

    Begin block 0x820
    prev=[0x819], succ=[]
    =================================
    0x820: v820(0x0) = CONST 
    0x823: REVERT v820(0x0), v820(0x0)

    Begin block 0x824
    prev=[0x819], succ=[0x1237]
    =================================
    0x825: v825(0x86f) = CONST 
    0x828: v828(0x4) = CONST 
    0x82c: v82c = CALLDATALOAD v828(0x4)
    0x82d: v82d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x842: v842 = AND v82d(0xffffffffffffffffffffffffffffffffffffffff), v82c
    0x844: v844(0x20) = CONST 
    0x846: v846(0x24) = ADD v844(0x20), v828(0x4)
    0x84b: v84b = CALLDATALOAD v846(0x24)
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x861: v861 = AND v84c(0xffffffffffffffffffffffffffffffffffffffff), v84b
    0x863: v863(0x20) = CONST 
    0x865: v865(0x44) = ADD v863(0x20), v846(0x24)
    0x86b: v86b(0x1237) = CONST 
    0x86e: JUMP v86b(0x1237)

    Begin block 0x1237
    prev=[0x824], succ=[0x86f]
    =================================
    0x1238: v1238(0x0) = CONST 
    0x123a: v123a(0x10) = CONST 
    0x123c: v123c(0x0) = CONST 
    0x123f: v123f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1254: v1254 = AND v123f(0xffffffffffffffffffffffffffffffffffffffff), v842
    0x1255: v1255(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126a: v126a = AND v1255(0xffffffffffffffffffffffffffffffffffffffff), v1254
    0x126c: MSTORE v123c(0x0), v126a
    0x126d: v126d(0x20) = CONST 
    0x126f: v126f(0x20) = ADD v126d(0x20), v123c(0x0)
    0x1272: MSTORE v126f(0x20), v123a(0x10)
    0x1273: v1273(0x20) = CONST 
    0x1275: v1275(0x40) = ADD v1273(0x20), v126f(0x20)
    0x1276: v1276(0x0) = CONST 
    0x1278: v1278 = SHA3 v1276(0x0), v1275(0x40)
    0x1279: v1279(0x0) = CONST 
    0x127c: v127c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1291: v1291 = AND v127c(0xffffffffffffffffffffffffffffffffffffffff), v861
    0x1292: v1292(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a7: v12a7 = AND v1292(0xffffffffffffffffffffffffffffffffffffffff), v1291
    0x12a9: MSTORE v1279(0x0), v12a7
    0x12aa: v12aa(0x20) = CONST 
    0x12ac: v12ac(0x20) = ADD v12aa(0x20), v1279(0x0)
    0x12af: MSTORE v12ac(0x20), v1278
    0x12b0: v12b0(0x20) = CONST 
    0x12b2: v12b2(0x40) = ADD v12b0(0x20), v12ac(0x20)
    0x12b3: v12b3(0x0) = CONST 
    0x12b5: v12b5 = SHA3 v12b3(0x0), v12b2(0x40)
    0x12b6: v12b6 = SLOAD v12b5
    0x12bd: JUMP v825(0x86f)

    Begin block 0x86f
    prev=[0x1237], succ=[]
    =================================
    0x870: v870(0x40) = CONST 
    0x872: v872 = MLOAD v870(0x40)
    0x876: MSTORE v872, v12b6
    0x877: v877(0x20) = CONST 
    0x879: v879 = ADD v877(0x20), v872
    0x87d: v87d(0x40) = CONST 
    0x87f: v87f = MLOAD v87d(0x40)
    0x882: v882 = SUB v879, v87f
    0x884: RETURN v87f, v882

}

function transferOwnership(address)() public {
    Begin block 0x885
    prev=[], succ=[0x88c, 0x890]
    =================================
    0x886: v886 = CALLVALUE 
    0x887: v887 = ISZERO v886
    0x888: v888(0x890) = CONST 
    0x88b: JUMPI v888(0x890), v887

    Begin block 0x88c
    prev=[0x885], succ=[]
    =================================
    0x88c: v88c(0x0) = CONST 
    0x88f: REVERT v88c(0x0), v88c(0x0)

    Begin block 0x890
    prev=[0x885], succ=[0x8bc]
    =================================
    0x891: v891(0x8bc) = CONST 
    0x894: v894(0x4) = CONST 
    0x898: v898 = CALLDATALOAD v894(0x4)
    0x899: v899(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ae: v8ae = AND v899(0xffffffffffffffffffffffffffffffffffffffff), v898
    0x8b0: v8b0(0x20) = CONST 
    0x8b2: v8b2(0x24) = ADD v8b0(0x20), v894(0x4)
    0x8b8: v8b8(0x12be) = CONST 
    0x8bb: CALLPRIVATE v8b8(0x12be), v8ae, v891(0x8bc)

    Begin block 0x8bc
    prev=[0x890], succ=[]
    =================================
    0x8bd: STOP 

}

function postDeadline()() public {
    Begin block 0x8be
    prev=[], succ=[0x8c5, 0x8c9]
    =================================
    0x8bf: v8bf = CALLVALUE 
    0x8c0: v8c0 = ISZERO v8bf
    0x8c1: v8c1(0x8c9) = CONST 
    0x8c4: JUMPI v8c1(0x8c9), v8c0

    Begin block 0x8c5
    prev=[0x8be], succ=[]
    =================================
    0x8c5: v8c5(0x0) = CONST 
    0x8c8: REVERT v8c5(0x0), v8c5(0x0)

    Begin block 0x8c9
    prev=[0x8be], succ=[0x8d1]
    =================================
    0x8ca: v8ca(0x8d1) = CONST 
    0x8cd: v8cd(0x135d) = CONST 
    0x8d0: CALLPRIVATE v8cd(0x135d), v8ca(0x8d1)

    Begin block 0x8d1
    prev=[0x8c9], succ=[]
    =================================
    0x8d2: STOP 

}

function 0x8d3(v8d3arg0) private {
    Begin block 0x8d3
    prev=[], succ=[0x923, 0x17568]
    =================================
    0x8d4: v8d4(0x1) = CONST 
    0x8d7: v8d7 = SLOAD v8d4(0x1)
    0x8d8: v8d8(0x1) = CONST 
    0x8db: v8db(0x1) = CONST 
    0x8dd: v8dd = AND v8db(0x1), v8d7
    0x8de: v8de = ISZERO v8dd
    0x8df: v8df(0x100) = CONST 
    0x8e2: v8e2 = MUL v8df(0x100), v8de
    0x8e3: v8e3 = SUB v8e2, v8d8(0x1)
    0x8e4: v8e4 = AND v8e3, v8d7
    0x8e5: v8e5(0x2) = CONST 
    0x8e8: v8e8 = DIV v8e4, v8e5(0x2)
    0x8ea: v8ea(0x1f) = CONST 
    0x8ec: v8ec = ADD v8ea(0x1f), v8e8
    0x8ed: v8ed(0x20) = CONST 
    0x8f1: v8f1 = DIV v8ec, v8ed(0x20)
    0x8f2: v8f2 = MUL v8f1, v8ed(0x20)
    0x8f3: v8f3(0x20) = CONST 
    0x8f5: v8f5 = ADD v8f3(0x20), v8f2
    0x8f6: v8f6(0x40) = CONST 
    0x8f8: v8f8 = MLOAD v8f6(0x40)
    0x8fb: v8fb = ADD v8f8, v8f5
    0x8fc: v8fc(0x40) = CONST 
    0x8fe: MSTORE v8fc(0x40), v8fb
    0x905: MSTORE v8f8, v8e8
    0x906: v906(0x20) = CONST 
    0x908: v908 = ADD v906(0x20), v8f8
    0x90b: v90b = SLOAD v8d4(0x1)
    0x90c: v90c(0x1) = CONST 
    0x90f: v90f(0x1) = CONST 
    0x911: v911 = AND v90f(0x1), v90b
    0x912: v912 = ISZERO v911
    0x913: v913(0x100) = CONST 
    0x916: v916 = MUL v913(0x100), v912
    0x917: v917 = SUB v916, v90c(0x1)
    0x918: v918 = AND v917, v90b
    0x919: v919(0x2) = CONST 
    0x91c: v91c = DIV v918, v919(0x2)
    0x91e: v91e = ISZERO v91c
    0x91f: v91f(0x17568) = CONST 
    0x922: JUMPI v91f(0x17568), v91e

    Begin block 0x923
    prev=[0x8d3], succ=[0x92b, 0x93e]
    =================================
    0x924: v924(0x1f) = CONST 
    0x926: v926 = LT v924(0x1f), v91c
    0x927: v927(0x93e) = CONST 
    0x92a: JUMPI v927(0x93e), v926

    Begin block 0x92b
    prev=[0x923], succ=[0x1758f]
    =================================
    0x92b: v92b(0x100) = CONST 
    0x930: v930 = SLOAD v8d4(0x1)
    0x931: v931 = DIV v930, v92b(0x100)
    0x932: v932 = MUL v931, v92b(0x100)
    0x934: MSTORE v908, v932
    0x936: v936(0x20) = CONST 
    0x938: v938 = ADD v936(0x20), v908
    0x93a: v93a(0x1758f) = CONST 
    0x93d: JUMP v93a(0x1758f)

    Begin block 0x1758f
    prev=[0x92b], succ=[]
    =================================
    0x17596: RETURNPRIVATE v8d3arg0, v8f8, v8d3arg0

    Begin block 0x93e
    prev=[0x923], succ=[0x94c]
    =================================
    0x940: v940 = ADD v908, v91c
    0x943: v943(0x0) = CONST 
    0x945: MSTORE v943(0x0), v8d4(0x1)
    0x946: v946(0x20) = CONST 
    0x948: v948(0x0) = CONST 
    0x94a: v94a = SHA3 v948(0x0), v946(0x20)
    0x6084: v6084(0x94c) = CONST 
    0x60a4: JUMP v6084(0x94c)

    Begin block 0x94c
    prev=[0x93e, 0x94c], succ=[0x94c, 0x960]
    =================================
    0x94c_0x0: v94c_0 = PHI v908, v958
    0x94c_0x1: v94c_1 = PHI v94a, v954
    0x94e: v94e = SLOAD v94c_1
    0x950: MSTORE v94c_0, v94e
    0x952: v952(0x1) = CONST 
    0x954: v954 = ADD v952(0x1), v94c_1
    0x956: v956(0x20) = CONST 
    0x958: v958 = ADD v956(0x20), v94c_0
    0x95b: v95b = GT v940, v958
    0x95c: v95c(0x94c) = CONST 
    0x95f: JUMPI v95c(0x94c), v95b

    Begin block 0x960
    prev=[0x94c], succ=[0x176b2]
    =================================
    0x962: v962 = SUB v958, v940
    0x963: v963(0x1f) = CONST 
    0x965: v965 = AND v963(0x1f), v962
    0x967: v967 = ADD v940, v965
    0x6a84: v6a84(0x176b2) = CONST 
    0x6aa4: JUMP v6a84(0x176b2)

    Begin block 0x176b2
    prev=[0x960], succ=[]
    =================================
    0x176b9: RETURNPRIVATE v8d3arg0, v8f8, v8d3arg0

    Begin block 0x17568
    prev=[0x8d3], succ=[]
    =================================
    0x1756f: RETURNPRIVATE v8d3arg0, v8f8, v8d3arg0

}

function 0x971(v971arg0, v971arg1, v971arg2) private {
    Begin block 0x971
    prev=[], succ=[]
    =================================
    0x972: v972(0x0) = CONST 
    0x975: v975(0x10) = CONST 
    0x977: v977(0x0) = CONST 
    0x979: v979 = CALLER 
    0x97a: v97a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98f: v98f = AND v97a(0xffffffffffffffffffffffffffffffffffffffff), v979
    0x990: v990(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a5: v9a5 = AND v990(0xffffffffffffffffffffffffffffffffffffffff), v98f
    0x9a7: MSTORE v977(0x0), v9a5
    0x9a8: v9a8(0x20) = CONST 
    0x9aa: v9aa(0x20) = ADD v9a8(0x20), v977(0x0)
    0x9ad: MSTORE v9aa(0x20), v975(0x10)
    0x9ae: v9ae(0x20) = CONST 
    0x9b0: v9b0(0x40) = ADD v9ae(0x20), v9aa(0x20)
    0x9b1: v9b1(0x0) = CONST 
    0x9b3: v9b3 = SHA3 v9b1(0x0), v9b0(0x40)
    0x9b4: v9b4(0x0) = CONST 
    0x9b7: v9b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cc: v9cc = AND v9b7(0xffffffffffffffffffffffffffffffffffffffff), v971arg1
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e2: v9e2 = AND v9cd(0xffffffffffffffffffffffffffffffffffffffff), v9cc
    0x9e4: MSTORE v9b4(0x0), v9e2
    0x9e5: v9e5(0x20) = CONST 
    0x9e7: v9e7(0x20) = ADD v9e5(0x20), v9b4(0x0)
    0x9ea: MSTORE v9e7(0x20), v9b3
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: v9ed(0x40) = ADD v9eb(0x20), v9e7(0x20)
    0x9ee: v9ee(0x0) = CONST 
    0x9f0: v9f0 = SHA3 v9ee(0x0), v9ed(0x40)
    0x9f3: SSTORE v9f0, v971arg0
    0x9f6: v9f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0b: va0b = AND v9f6(0xffffffffffffffffffffffffffffffffffffffff), v971arg1
    0xa0c: va0c = CALLER 
    0xa0d: va0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa22: va22 = AND va0d(0xffffffffffffffffffffffffffffffffffffffff), va0c
    0xa23: va23(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa45: va45(0x40) = CONST 
    0xa47: va47 = MLOAD va45(0x40)
    0xa4b: MSTORE va47, v971arg0
    0xa4c: va4c(0x20) = CONST 
    0xa4e: va4e = ADD va4c(0x20), va47
    0xa52: va52(0x40) = CONST 
    0xa54: va54 = MLOAD va52(0x40)
    0xa57: va57 = SUB va4e, va54
    0xa59: LOG3 va54, va57, va23(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va22, va0b
    0xa5a: va5a(0x1) = CONST 
    0xa62: RETURNPRIVATE v971arg2, va5a(0x1)

}

function 0xf4b(vf4barg0) private {
    Begin block 0xf4b
    prev=[], succ=[0xf9b, 0x175b6]
    =================================
    0xf4c: vf4c(0x2) = CONST 
    0xf4f: vf4f = SLOAD vf4c(0x2)
    0xf50: vf50(0x1) = CONST 
    0xf53: vf53(0x1) = CONST 
    0xf55: vf55 = AND vf53(0x1), vf4f
    0xf56: vf56 = ISZERO vf55
    0xf57: vf57(0x100) = CONST 
    0xf5a: vf5a = MUL vf57(0x100), vf56
    0xf5b: vf5b = SUB vf5a, vf50(0x1)
    0xf5c: vf5c = AND vf5b, vf4f
    0xf5d: vf5d(0x2) = CONST 
    0xf60: vf60 = DIV vf5c, vf5d(0x2)
    0xf62: vf62(0x1f) = CONST 
    0xf64: vf64 = ADD vf62(0x1f), vf60
    0xf65: vf65(0x20) = CONST 
    0xf69: vf69 = DIV vf64, vf65(0x20)
    0xf6a: vf6a = MUL vf69, vf65(0x20)
    0xf6b: vf6b(0x20) = CONST 
    0xf6d: vf6d = ADD vf6b(0x20), vf6a
    0xf6e: vf6e(0x40) = CONST 
    0xf70: vf70 = MLOAD vf6e(0x40)
    0xf73: vf73 = ADD vf70, vf6d
    0xf74: vf74(0x40) = CONST 
    0xf76: MSTORE vf74(0x40), vf73
    0xf7d: MSTORE vf70, vf60
    0xf7e: vf7e(0x20) = CONST 
    0xf80: vf80 = ADD vf7e(0x20), vf70
    0xf83: vf83 = SLOAD vf4c(0x2)
    0xf84: vf84(0x1) = CONST 
    0xf87: vf87(0x1) = CONST 
    0xf89: vf89 = AND vf87(0x1), vf83
    0xf8a: vf8a = ISZERO vf89
    0xf8b: vf8b(0x100) = CONST 
    0xf8e: vf8e = MUL vf8b(0x100), vf8a
    0xf8f: vf8f = SUB vf8e, vf84(0x1)
    0xf90: vf90 = AND vf8f, vf83
    0xf91: vf91(0x2) = CONST 
    0xf94: vf94 = DIV vf90, vf91(0x2)
    0xf96: vf96 = ISZERO vf94
    0xf97: vf97(0x175b6) = CONST 
    0xf9a: JUMPI vf97(0x175b6), vf96

    Begin block 0xf9b
    prev=[0xf4b], succ=[0xfa3, 0xfb6]
    =================================
    0xf9c: vf9c(0x1f) = CONST 
    0xf9e: vf9e = LT vf9c(0x1f), vf94
    0xf9f: vf9f(0xfb6) = CONST 
    0xfa2: JUMPI vf9f(0xfb6), vf9e

    Begin block 0xfa3
    prev=[0xf9b], succ=[0x175dd]
    =================================
    0xfa3: vfa3(0x100) = CONST 
    0xfa8: vfa8 = SLOAD vf4c(0x2)
    0xfa9: vfa9 = DIV vfa8, vfa3(0x100)
    0xfaa: vfaa = MUL vfa9, vfa3(0x100)
    0xfac: MSTORE vf80, vfaa
    0xfae: vfae(0x20) = CONST 
    0xfb0: vfb0 = ADD vfae(0x20), vf80
    0xfb2: vfb2(0x175dd) = CONST 
    0xfb5: JUMP vfb2(0x175dd)

    Begin block 0x175dd
    prev=[0xfa3], succ=[]
    =================================
    0x175e4: RETURNPRIVATE vf4barg0, vf70, vf4barg0

    Begin block 0xfb6
    prev=[0xf9b], succ=[0xfc4]
    =================================
    0xfb8: vfb8 = ADD vf80, vf94
    0xfbb: vfbb(0x0) = CONST 
    0xfbd: MSTORE vfbb(0x0), vf4c(0x2)
    0xfbe: vfbe(0x20) = CONST 
    0xfc0: vfc0(0x0) = CONST 
    0xfc2: vfc2 = SHA3 vfc0(0x0), vfbe(0x20)
    0x7484: v7484(0xfc4) = CONST 
    0x74a4: JUMP v7484(0xfc4)

    Begin block 0xfc4
    prev=[0xfb6, 0xfc4], succ=[0xfc4, 0xfd8]
    =================================
    0xfc4_0x0: vfc4_0 = PHI vf80, vfd0
    0xfc4_0x1: vfc4_1 = PHI vfc2, vfcc
    0xfc6: vfc6 = SLOAD vfc4_1
    0xfc8: MSTORE vfc4_0, vfc6
    0xfca: vfca(0x1) = CONST 
    0xfcc: vfcc = ADD vfca(0x1), vfc4_1
    0xfce: vfce(0x20) = CONST 
    0xfd0: vfd0 = ADD vfce(0x20), vfc4_0
    0xfd3: vfd3 = GT vfb8, vfd0
    0xfd4: vfd4(0xfc4) = CONST 
    0xfd7: JUMPI vfd4(0xfc4), vfd3

    Begin block 0xfd8
    prev=[0xfc4], succ=[0x176d9]
    =================================
    0xfda: vfda = SUB vfd0, vfb8
    0xfdb: vfdb(0x1f) = CONST 
    0xfdd: vfdd = AND vfdb(0x1f), vfda
    0xfdf: vfdf = ADD vfb8, vfdd
    0x7e84: v7e84(0x176d9) = CONST 
    0x7ea4: JUMP v7e84(0x176d9)

    Begin block 0x176d9
    prev=[0xfd8], succ=[]
    =================================
    0x176e0: RETURNPRIVATE vf4barg0, vf70, vf4barg0

    Begin block 0x175b6
    prev=[0xf4b], succ=[]
    =================================
    0x175bd: RETURNPRIVATE vf4barg0, vf70, vf4barg0

}

function 0xfe9(vfe9arg0, vfe9arg1) private {
    Begin block 0xfe9
    prev=[], succ=[0x1040, 0x1044]
    =================================
    0xfea: vfea(0x0) = CONST 
    0xfee: vfee = SLOAD vfea(0x0)
    0xff0: vff0(0x100) = CONST 
    0xff3: vff3(0x1) = EXP vff0(0x100), vfea(0x0)
    0xff5: vff5 = DIV vfee, vff3(0x1)
    0xff6: vff6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100b: v100b = AND vff6(0xffffffffffffffffffffffffffffffffffffffff), vff5
    0x100c: v100c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1021: v1021 = AND v100c(0xffffffffffffffffffffffffffffffffffffffff), v100b
    0x1022: v1022 = CALLER 
    0x1023: v1023(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1038: v1038 = AND v1023(0xffffffffffffffffffffffffffffffffffffffff), v1022
    0x1039: v1039 = EQ v1038, v1021
    0x103a: v103a = ISZERO v1039
    0x103b: v103b = ISZERO v103a
    0x103c: v103c(0x1044) = CONST 
    0x103f: JUMPI v103c(0x1044), v103b

    Begin block 0x1040
    prev=[0xfe9], succ=[]
    =================================
    0x1040: v1040(0x0) = CONST 
    0x1043: REVERT v1040(0x0), v1040(0x0)

    Begin block 0x1044
    prev=[0xfe9], succ=[0x109b, 0x109f]
    =================================
    0x1045: v1045(0x0) = CONST 
    0x1049: v1049 = SLOAD v1045(0x0)
    0x104b: v104b(0x100) = CONST 
    0x104e: v104e(0x1) = EXP v104b(0x100), v1045(0x0)
    0x1050: v1050 = DIV v1049, v104e(0x1)
    0x1051: v1051(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1066: v1066 = AND v1051(0xffffffffffffffffffffffffffffffffffffffff), v1050
    0x1067: v1067(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107c: v107c = AND v1067(0xffffffffffffffffffffffffffffffffffffffff), v1066
    0x107d: v107d = CALLER 
    0x107e: v107e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1093: v1093 = AND v107e(0xffffffffffffffffffffffffffffffffffffffff), v107d
    0x1094: v1094 = EQ v1093, v107c
    0x1095: v1095 = ISZERO v1094
    0x1096: v1096 = ISZERO v1095
    0x1097: v1097(0x109f) = CONST 
    0x109a: JUMPI v1097(0x109f), v1096

    Begin block 0x109b
    prev=[0x1044], succ=[0x17604]
    =================================
    0x109b: v109b(0x17604) = CONST 
    0x109e: JUMP v109b(0x17604)

    Begin block 0x17604
    prev=[0x109b], succ=[]
    =================================
    0x17606: RETURNPRIVATE vfe9arg1

    Begin block 0x109f
    prev=[0x1044], succ=[0x17690]
    =================================
    0x10a1: v10a1(0x5) = CONST 
    0x10a5: SSTORE v10a1(0x5), vfe9arg0
    0x8884: v8884(0x17690) = CONST 
    0x88a4: JUMP v8884(0x17690)

    Begin block 0x17690
    prev=[0x109f], succ=[]
    =================================
    0x17692: RETURNPRIVATE vfe9arg1

}

