// ---- Gigahorse recovered facts ----
// Contract: b05_contract_101
// Public functions (13):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   disable()  [0x2f2770db]
//   enable()  [0xa3907d71]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw()  [0x3ccfd60b]
// Storage (5 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0xc2]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0xc2) = CONST 
    0xa: JUMPI v7(0xc2), v6

    Begin block 0xb
    prev=[0x0], succ=[0x3e, 0x79644]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2e: v2e(0x0) = CONST 
    0x30: v30 = CALLDATALOAD v2e(0x0)
    0x31: v31 = DIV v30, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x32: v32 = AND v31, vb(0xffffffff)
    0x33: v33(0x6fdde03) = CONST 
    0x39: v39 = EQ v32, v33(0x6fdde03)
    0x71444: v71444(0x79644) = CONST 
    0x71464: JUMPI v71444(0x79644), v39

    Begin block 0x3e
    prev=[0xb], succ=[0x49, 0x7a044]
    =================================
    0x3f: v3f(0x95ea7b3) = CONST 
    0x44: v44 = EQ v3f(0x95ea7b3), v32
    0x71e44: v71e44(0x7a044) = CONST 
    0x71e64: JUMPI v71e44(0x7a044), v44

    Begin block 0x49
    prev=[0x3e], succ=[0x54, 0x7aa44]
    =================================
    0x4a: v4a(0x18160ddd) = CONST 
    0x4f: v4f = EQ v4a(0x18160ddd), v32
    0x72844: v72844(0x7aa44) = CONST 
    0x72864: JUMPI v72844(0x7aa44), v4f

    Begin block 0x54
    prev=[0x49], succ=[0x5f, 0x7b444]
    =================================
    0x55: v55(0x23b872dd) = CONST 
    0x5a: v5a = EQ v55(0x23b872dd), v32
    0x73244: v73244(0x7b444) = CONST 
    0x73264: JUMPI v73244(0x7b444), v5a

    Begin block 0x5f
    prev=[0x54], succ=[0x6a, 0x7be44]
    =================================
    0x60: v60(0x2f2770db) = CONST 
    0x65: v65 = EQ v60(0x2f2770db), v32
    0x73c44: v73c44(0x7be44) = CONST 
    0x73c64: JUMPI v73c44(0x7be44), v65

    Begin block 0x6a
    prev=[0x5f], succ=[0x75, 0x7c844]
    =================================
    0x6b: v6b(0x313ce567) = CONST 
    0x70: v70 = EQ v6b(0x313ce567), v32
    0x74644: v74644(0x7c844) = CONST 
    0x74664: JUMPI v74644(0x7c844), v70

    Begin block 0x75
    prev=[0x6a], succ=[0x80, 0x7d244]
    =================================
    0x76: v76(0x3ccfd60b) = CONST 
    0x7b: v7b = EQ v76(0x3ccfd60b), v32
    0x75044: v75044(0x7d244) = CONST 
    0x75064: JUMPI v75044(0x7d244), v7b

    Begin block 0x80
    prev=[0x75], succ=[0x8b, 0x7dc44]
    =================================
    0x81: v81(0x70a08231) = CONST 
    0x86: v86 = EQ v81(0x70a08231), v32
    0x75a44: v75a44(0x7dc44) = CONST 
    0x75a64: JUMPI v75a44(0x7dc44), v86

    Begin block 0x8b
    prev=[0x80], succ=[0x96, 0x7e644]
    =================================
    0x8c: v8c(0x8da5cb5b) = CONST 
    0x91: v91 = EQ v8c(0x8da5cb5b), v32
    0x76444: v76444(0x7e644) = CONST 
    0x76464: JUMPI v76444(0x7e644), v91

    Begin block 0x96
    prev=[0x8b], succ=[0xa1, 0x7f044]
    =================================
    0x97: v97(0x95d89b41) = CONST 
    0x9c: v9c = EQ v97(0x95d89b41), v32
    0x76e44: v76e44(0x7f044) = CONST 
    0x76e64: JUMPI v76e44(0x7f044), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x7fa44]
    =================================
    0xa2: va2(0xa3907d71) = CONST 
    0xa7: va7 = EQ va2(0xa3907d71), v32
    0x77844: v77844(0x7fa44) = CONST 
    0x77864: JUMPI v77844(0x7fa44), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x80444]
    =================================
    0xad: vad(0xa9059cbb) = CONST 
    0xb2: vb2 = EQ vad(0xa9059cbb), v32
    0x78244: v78244(0x80444) = CONST 
    0x78264: JUMPI v78244(0x80444), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x80e44]
    =================================
    0xb8: vb8(0xdd62ed3e) = CONST 
    0xbd: vbd = EQ vb8(0xdd62ed3e), v32
    0x78c44: v78c44(0x80e44) = CONST 
    0x78c64: JUMPI v78c44(0x80e44), vbd

    Begin block 0xc2
    prev=[0x0, 0xb7], succ=[0xc3]
    =================================
    0xff4: vff4(0xc3) = CONST 
    0x1014: JUMP vff4(0xc3)

    Begin block 0xc3
    prev=[0xc2], succ=[0xd0, 0xd4]
    =================================
    0xc4: vc4(0x1) = CONST 
    0xc6: vc6 = SLOAD vc4(0x1)
    0xc7: vc7(0x0) = CONST 
    0xca: vca = TIMESTAMP 
    0xcb: vcb = LT vca, vc6
    0xcc: vcc(0xd4) = CONST 
    0xcf: JUMPI vcc(0xd4), vcb

    Begin block 0xd0
    prev=[0xc3], succ=[]
    =================================
    0xd0: vd0(0x0) = CONST 
    0xd3: REVERT vd0(0x0), vd0(0x0)

    Begin block 0xd4
    prev=[0xc3], succ=[0xde]
    =================================
    0xd5: vd5(0x38d7ea4c68000) = CONST 
    0xdd: vdd = CALLVALUE 
    0x19f4: v19f4(0xde) = CONST 
    0x1a14: JUMP v19f4(0xde)

    Begin block 0xde
    prev=[0xd4], succ=[0x109]
    =================================
    0xdf: vdf(0x0) = CONST 
    0xe2: ve2 = SLOAD vdf(0x0)
    0xe6: ve6 = DIV vdd, vd5(0x38d7ea4c68000)
    0xe9: ve9 = ADD ve6, ve2
    0xeb: SSTORE vdf(0x0), ve9
    0xec: vec(0x1) = CONST 
    0xee: vee(0xa0) = CONST 
    0xf0: vf0(0x2) = CONST 
    0xf2: vf2(0x10000000000000000000000000000000000000000) = EXP vf0(0x2), vee(0xa0)
    0xf3: vf3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2(0x10000000000000000000000000000000000000000), vec(0x1)
    0xf4: vf4 = CALLER 
    0xf5: vf5 = AND vf4, vf3(0xffffffffffffffffffffffffffffffffffffffff)
    0xf7: MSTORE vdf(0x0), vf5
    0xf8: vf8(0x3) = CONST 
    0xfa: vfa(0x20) = CONST 
    0xfc: MSTORE vfa(0x20), vf8(0x3)
    0xfd: vfd(0x40) = CONST 
    0x100: v100 = SHA3 vdf(0x0), vfd(0x40)
    0x102: v102 = SLOAD v100
    0x104: v104 = ADD ve6, v102
    0x106: SSTORE v100, v104
    0x23f4: v23f4(0x109) = CONST 
    0x2414: JUMP v23f4(0x109)

    Begin block 0x109
    prev=[0xde], succ=[]
    =================================
    0x10b: STOP 

    Begin block 0x80e44
    prev=[0xb7], succ=[]
    =================================
    0x80e64: v80e64(0x3b7) = CONST 
    0x80e84: CALLPRIVATE v80e64(0x3b7)

    Begin block 0x80444
    prev=[0xac], succ=[]
    =================================
    0x80464: v80464(0x381) = CONST 
    0x80484: CALLPRIVATE v80464(0x381)

    Begin block 0x7fa44
    prev=[0xa1], succ=[]
    =================================
    0x7fa64: v7fa64(0x36c) = CONST 
    0x7fa84: CALLPRIVATE v7fa64(0x36c)

    Begin block 0x7f044
    prev=[0x96], succ=[]
    =================================
    0x7f064: v7f064(0x2e1) = CONST 
    0x7f084: CALLPRIVATE v7f064(0x2e1)

    Begin block 0x7e644
    prev=[0x8b], succ=[]
    =================================
    0x7e664: v7e664(0x2b2) = CONST 
    0x7e684: CALLPRIVATE v7e664(0x2b2)

    Begin block 0x7dc44
    prev=[0x80], succ=[]
    =================================
    0x7dc64: v7dc64(0x281) = CONST 
    0x7dc84: CALLPRIVATE v7dc64(0x281)

    Begin block 0x7d244
    prev=[0x75], succ=[]
    =================================
    0x7d264: v7d264(0x26c) = CONST 
    0x7d284: CALLPRIVATE v7d264(0x26c)

    Begin block 0x7c844
    prev=[0x6a], succ=[]
    =================================
    0x7c864: v7c864(0x243) = CONST 
    0x7c884: CALLPRIVATE v7c864(0x243)

    Begin block 0x7be44
    prev=[0x5f], succ=[]
    =================================
    0x7be64: v7be64(0x22e) = CONST 
    0x7be84: CALLPRIVATE v7be64(0x22e)

    Begin block 0x7b444
    prev=[0x54], succ=[]
    =================================
    0x7b464: v7b464(0x1f2) = CONST 
    0x7b484: CALLPRIVATE v7b464(0x1f2)

    Begin block 0x7aa44
    prev=[0x49], succ=[]
    =================================
    0x7aa64: v7aa64(0x1cd) = CONST 
    0x7aa84: CALLPRIVATE v7aa64(0x1cd)

    Begin block 0x7a044
    prev=[0x3e], succ=[]
    =================================
    0x7a064: v7a064(0x197) = CONST 
    0x7a084: CALLPRIVATE v7a064(0x197)

    Begin block 0x79644
    prev=[0xb], succ=[]
    =================================
    0x79664: v79664(0x10c) = CONST 
    0x79684: CALLPRIVATE v79664(0x10c)

}

function name()() public {
    Begin block 0x10c
    prev=[], succ=[0x113, 0x117]
    =================================
    0x10d: v10d = CALLVALUE 
    0x10e: v10e = ISZERO v10d
    0x10f: v10f(0x117) = CONST 
    0x112: JUMPI v10f(0x117), v10e

    Begin block 0x113
    prev=[0x10c], succ=[]
    =================================
    0x113: v113(0x0) = CONST 
    0x116: REVERT v113(0x0), v113(0x0)

    Begin block 0x117
    prev=[0x10c], succ=[0x3ee]
    =================================
    0x118: v118(0x1ec48) = CONST 
    0x11b: v11b(0x3ee) = CONST 
    0x11e: JUMP v11b(0x3ee)

    Begin block 0x3ee
    prev=[0x117], succ=[0x1ec48]
    =================================
    0x3ef: v3ef(0x40) = CONST 
    0x3f2: v3f2 = MLOAD v3ef(0x40)
    0x3f5: v3f5 = ADD v3f2, v3ef(0x40)
    0x3f6: v3f6(0x40) = CONST 
    0x3f8: MSTORE v3f6(0x40), v3f5
    0x3f9: v3f9(0x9) = CONST 
    0x3fc: MSTORE v3f2, v3f9(0x9)
    0x3fd: v3fd(0x506f7461546f6b656e0000000000000000000000000000000000000000000000) = CONST 
    0x41e: v41e(0x20) = CONST 
    0x421: v421 = ADD v3f2, v41e(0x20)
    0x422: MSTORE v421, v3fd(0x506f7461546f6b656e0000000000000000000000000000000000000000000000)
    0x424: JUMP v118(0x1ec48)

    Begin block 0x1ec48
    prev=[0x3ee], succ=[0x1430x10c]
    =================================
    0x1ec49: v1ec49(0x40) = CONST 
    0x1ec4b: v1ec4b = MLOAD v1ec49(0x40)
    0x1ec4c: v1ec4c(0x20) = CONST 
    0x1ec50: MSTORE v1ec4b, v1ec4c(0x20)
    0x1ec54: v1ec54 = ADD v1ec4b, v1ec4c(0x20)
    0x1ec58: v1ec58 = MLOAD v3f2
    0x1ec5a: MSTORE v1ec54, v1ec58
    0x1ec5b: v1ec5b(0x20) = CONST 
    0x1ec5d: v1ec5d = ADD v1ec5b(0x20), v1ec54
    0x1ec61: v1ec61 = MLOAD v3f2
    0x1ec63: v1ec63(0x20) = CONST 
    0x1ec65: v1ec65 = ADD v1ec63(0x20), v3f2
    0x1ec6a: v1ec6a(0x0) = CONST 
    0x2191d: v2191d(0x143) = CONST 
    0x2193d: JUMP v2191d(0x143)

    Begin block 0x1430x10c
    prev=[0x1ec48, 0x1540x10c], succ=[0x14c0x10c, 0x15c0x10c]
    =================================
    0x1430x10c_0x0: v14310c_0 = PHI v1ec6a(0x0), v10c157
    0x1460x10c: v10c146 = LT v14310c_0, v1ec61
    0x1470x10c: v10c147 = ISZERO v10c146
    0x1480x10c: v10c148(0x15c) = CONST 
    0x14b0x10c: JUMPI v10c148(0x15c), v10c147

    Begin block 0x14c0x10c
    prev=[0x1430x10c], succ=[0x1540x10c]
    =================================
    0x14c0x10c_0x0: v14c10c_0 = PHI v1ec6a(0x0), v10c157
    0x14e0x10c: v10c14e = ADD v1ec65, v14c10c_0
    0x14f0x10c: v10c14f = MLOAD v10c14e
    0x1520x10c: v10c152 = ADD v1ec5d, v14c10c_0
    0x1530x10c: MSTORE v10c152, v10c14f
    0x37f40x10c: v10c37f4(0x154) = CONST 
    0x38140x10c: JUMP v10c37f4(0x154)

    Begin block 0x1540x10c
    prev=[0x14c0x10c], succ=[0x1430x10c]
    =================================
    0x1540x10c_0x0: v15410c_0 = PHI v1ec6a(0x0), v10c157
    0x1550x10c: v10c155(0x20) = CONST 
    0x1570x10c: v10c157 = ADD v10c155(0x20), v15410c_0
    0x1580x10c: v10c158(0x143) = CONST 
    0x15b0x10c: JUMP v10c158(0x143)

    Begin block 0x15c0x10c
    prev=[0x1430x10c], succ=[0x1700x10c, 0x1890x10c]
    =================================
    0x1650x10c: v10c165 = ADD v1ec61, v1ec5d
    0x1670x10c: v10c167(0x1f) = CONST 
    0x1690x10c: v10c169 = AND v10c167(0x1f), v1ec61
    0x16b0x10c: v10c16b = ISZERO v10c169
    0x16c0x10c: v10c16c(0x189) = CONST 
    0x16f0x10c: JUMPI v10c16c(0x189), v10c16b

    Begin block 0x1700x10c
    prev=[0x15c0x10c], succ=[0x1890x10c]
    =================================
    0x1720x10c: v10c172 = SUB v10c165, v10c169
    0x1740x10c: v10c174 = MLOAD v10c172
    0x1750x10c: v10c175(0x1) = CONST 
    0x1780x10c: v10c178(0x20) = CONST 
    0x17a0x10c: v10c17a = SUB v10c178(0x20), v10c169
    0x17b0x10c: v10c17b(0x100) = CONST 
    0x17e0x10c: v10c17e = EXP v10c17b(0x100), v10c17a
    0x17f0x10c: v10c17f = SUB v10c17e, v10c175(0x1)
    0x1800x10c: v10c180 = NOT v10c17f
    0x1810x10c: v10c181 = AND v10c180, v10c174
    0x1830x10c: MSTORE v10c172, v10c181
    0x1840x10c: v10c184(0x20) = CONST 
    0x1860x10c: v10c186 = ADD v10c184(0x20), v10c172
    0x41f40x10c: v10c41f4(0x189) = CONST 
    0x42140x10c: JUMP v10c41f4(0x189)

    Begin block 0x1890x10c
    prev=[0x15c0x10c, 0x1700x10c], succ=[]
    =================================
    0x1890x10c_0x1: v18910c_1 = PHI v10c165, v10c186
    0x18f0x10c: v10c18f(0x40) = CONST 
    0x1910x10c: v10c191 = MLOAD v10c18f(0x40)
    0x1940x10c: v10c194 = SUB v18910c_1, v10c191
    0x1960x10c: RETURN v10c191, v10c194

}

function approve(address,uint256)() public {
    Begin block 0x197
    prev=[], succ=[0x19e, 0x1a2]
    =================================
    0x198: v198 = CALLVALUE 
    0x199: v199 = ISZERO v198
    0x19a: v19a(0x1a2) = CONST 
    0x19d: JUMPI v19a(0x1a2), v199

    Begin block 0x19e
    prev=[0x197], succ=[]
    =================================
    0x19e: v19e(0x0) = CONST 
    0x1a1: REVERT v19e(0x0), v19e(0x0)

    Begin block 0x1a2
    prev=[0x197], succ=[0x2195d]
    =================================
    0x1a3: v1a3(0x2195d) = CONST 
    0x1a6: v1a6(0x1) = CONST 
    0x1a8: v1a8(0xa0) = CONST 
    0x1aa: v1aa(0x2) = CONST 
    0x1ac: v1ac(0x10000000000000000000000000000000000000000) = EXP v1aa(0x2), v1a8(0xa0)
    0x1ad: v1ad(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ac(0x10000000000000000000000000000000000000000), v1a6(0x1)
    0x1ae: v1ae(0x4) = CONST 
    0x1b0: v1b0 = CALLDATALOAD v1ae(0x4)
    0x1b1: v1b1 = AND v1b0, v1ad(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b2: v1b2(0x24) = CONST 
    0x1b4: v1b4 = CALLDATALOAD v1b2(0x24)
    0x1b5: v1b5(0x425) = CONST 
    0x1b8: v1b8_0 = CALLPRIVATE v1b5(0x425), v1b4, v1b1, v1a3(0x2195d)

    Begin block 0x2195d
    prev=[0x1a2], succ=[]
    =================================
    0x2195e: v2195e(0x40) = CONST 
    0x21960: v21960 = MLOAD v2195e(0x40)
    0x21962: v21962 = ISZERO v1b8_0
    0x21963: v21963 = ISZERO v21962
    0x21965: MSTORE v21960, v21963
    0x21966: v21966(0x20) = CONST 
    0x21968: v21968 = ADD v21966(0x20), v21960
    0x21969: v21969(0x40) = CONST 
    0x2196b: v2196b = MLOAD v21969(0x40)
    0x2196e: v2196e = SUB v21968, v2196b
    0x21970: RETURN v2196b, v2196e

}

function totalSupply()() public {
    Begin block 0x1cd
    prev=[], succ=[0x1d4, 0x1d8]
    =================================
    0x1ce: v1ce = CALLVALUE 
    0x1cf: v1cf = ISZERO v1ce
    0x1d0: v1d0(0x1d8) = CONST 
    0x1d3: JUMPI v1d0(0x1d8), v1cf

    Begin block 0x1d4
    prev=[0x1cd], succ=[]
    =================================
    0x1d4: v1d4(0x0) = CONST 
    0x1d7: REVERT v1d4(0x0), v1d4(0x0)

    Begin block 0x1d8
    prev=[0x1cd], succ=[0x21990]
    =================================
    0x1d9: v1d9(0x21990) = CONST 
    0x1dc: v1dc(0x492) = CONST 
    0x1df: v1df_0 = CALLPRIVATE v1dc(0x492), v1d9(0x21990)

    Begin block 0x21990
    prev=[0x1d8], succ=[]
    =================================
    0x21991: v21991(0x40) = CONST 
    0x21993: v21993 = MLOAD v21991(0x40)
    0x21996: MSTORE v21993, v1df_0
    0x21997: v21997(0x20) = CONST 
    0x21999: v21999 = ADD v21997(0x20), v21993
    0x2199a: v2199a(0x40) = CONST 
    0x2199c: v2199c = MLOAD v2199a(0x40)
    0x2199f: v2199f = SUB v21999, v2199c
    0x219a1: RETURN v2199c, v2199f

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1f2
    prev=[], succ=[0x1f9, 0x1fd]
    =================================
    0x1f3: v1f3 = CALLVALUE 
    0x1f4: v1f4 = ISZERO v1f3
    0x1f5: v1f5(0x1fd) = CONST 
    0x1f8: JUMPI v1f5(0x1fd), v1f4

    Begin block 0x1f9
    prev=[0x1f2], succ=[]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: REVERT v1f9(0x0), v1f9(0x0)

    Begin block 0x1fd
    prev=[0x1f2], succ=[0x219c1]
    =================================
    0x1fe: v1fe(0x219c1) = CONST 
    0x201: v201(0x1) = CONST 
    0x203: v203(0xa0) = CONST 
    0x205: v205(0x2) = CONST 
    0x207: v207(0x10000000000000000000000000000000000000000) = EXP v205(0x2), v203(0xa0)
    0x208: v208(0xffffffffffffffffffffffffffffffffffffffff) = SUB v207(0x10000000000000000000000000000000000000000), v201(0x1)
    0x209: v209(0x4) = CONST 
    0x20b: v20b = CALLDATALOAD v209(0x4)
    0x20d: v20d = AND v208(0xffffffffffffffffffffffffffffffffffffffff), v20b
    0x20f: v20f(0x24) = CONST 
    0x211: v211 = CALLDATALOAD v20f(0x24)
    0x212: v212 = AND v211, v208(0xffffffffffffffffffffffffffffffffffffffff)
    0x213: v213(0x44) = CONST 
    0x215: v215 = CALLDATALOAD v213(0x44)
    0x216: v216(0x499) = CONST 
    0x219: v219_0 = CALLPRIVATE v216(0x499), v215, v212, v20d, v1fe(0x219c1)

    Begin block 0x219c1
    prev=[0x1fd], succ=[]
    =================================
    0x219c2: v219c2(0x40) = CONST 
    0x219c4: v219c4 = MLOAD v219c2(0x40)
    0x219c6: v219c6 = ISZERO v219_0
    0x219c7: v219c7 = ISZERO v219c6
    0x219c9: MSTORE v219c4, v219c7
    0x219ca: v219ca(0x20) = CONST 
    0x219cc: v219cc = ADD v219ca(0x20), v219c4
    0x219cd: v219cd(0x40) = CONST 
    0x219cf: v219cf = MLOAD v219cd(0x40)
    0x219d2: v219d2 = SUB v219cc, v219cf
    0x219d4: RETURN v219cf, v219d2

}

function disable()() public {
    Begin block 0x22e
    prev=[], succ=[0x235, 0x239]
    =================================
    0x22f: v22f = CALLVALUE 
    0x230: v230 = ISZERO v22f
    0x231: v231(0x239) = CONST 
    0x234: JUMPI v231(0x239), v230

    Begin block 0x235
    prev=[0x22e], succ=[]
    =================================
    0x235: v235(0x0) = CONST 
    0x238: REVERT v235(0x0), v235(0x0)

    Begin block 0x239
    prev=[0x22e], succ=[0x219f4]
    =================================
    0x23a: v23a(0x219f4) = CONST 
    0x23d: v23d(0x5b5) = CONST 
    0x240: CALLPRIVATE v23d(0x5b5), v23a(0x219f4)

    Begin block 0x219f4
    prev=[0x239], succ=[]
    =================================
    0x219f5: STOP 

}

function decimals()() public {
    Begin block 0x243
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x244: v244 = CALLVALUE 
    0x245: v245 = ISZERO v244
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x243], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x243], succ=[0x5d7]
    =================================
    0x24f: v24f(0x256) = CONST 
    0x252: v252(0x5d7) = CONST 
    0x255: JUMP v252(0x5d7)

    Begin block 0x5d7
    prev=[0x24e], succ=[0x256]
    =================================
    0x5d8: v5d8(0x6) = CONST 
    0x5db: JUMP v24f(0x256)

    Begin block 0x256
    prev=[0x5d7], succ=[]
    =================================
    0x257: v257(0x40) = CONST 
    0x259: v259 = MLOAD v257(0x40)
    0x25a: v25a(0xff) = CONST 
    0x25e: v25e = AND v5d8(0x6), v25a(0xff)
    0x260: MSTORE v259, v25e
    0x261: v261(0x20) = CONST 
    0x263: v263 = ADD v261(0x20), v259
    0x264: v264(0x40) = CONST 
    0x266: v266 = MLOAD v264(0x40)
    0x269: v269 = SUB v263, v266
    0x26b: RETURN v266, v269

}

function withdraw()() public {
    Begin block 0x26c
    prev=[], succ=[0x273, 0x277]
    =================================
    0x26d: v26d = CALLVALUE 
    0x26e: v26e = ISZERO v26d
    0x26f: v26f(0x277) = CONST 
    0x272: JUMPI v26f(0x277), v26e

    Begin block 0x273
    prev=[0x26c], succ=[]
    =================================
    0x273: v273(0x0) = CONST 
    0x276: REVERT v273(0x0), v273(0x0)

    Begin block 0x277
    prev=[0x26c], succ=[0x21a15]
    =================================
    0x278: v278(0x21a15) = CONST 
    0x27b: v27b(0x5dc) = CONST 
    0x27e: CALLPRIVATE v27b(0x5dc), v278(0x21a15)

    Begin block 0x21a15
    prev=[0x277], succ=[]
    =================================
    0x21a16: STOP 

}

function balanceOf(address)() public {
    Begin block 0x281
    prev=[], succ=[0x288, 0x28c]
    =================================
    0x282: v282 = CALLVALUE 
    0x283: v283 = ISZERO v282
    0x284: v284(0x28c) = CONST 
    0x287: JUMPI v284(0x28c), v283

    Begin block 0x288
    prev=[0x281], succ=[]
    =================================
    0x288: v288(0x0) = CONST 
    0x28b: REVERT v288(0x0), v288(0x0)

    Begin block 0x28c
    prev=[0x281], succ=[0x21a36]
    =================================
    0x28d: v28d(0x21a36) = CONST 
    0x290: v290(0x1) = CONST 
    0x292: v292(0xa0) = CONST 
    0x294: v294(0x2) = CONST 
    0x296: v296(0x10000000000000000000000000000000000000000) = EXP v294(0x2), v292(0xa0)
    0x297: v297(0xffffffffffffffffffffffffffffffffffffffff) = SUB v296(0x10000000000000000000000000000000000000000), v290(0x1)
    0x298: v298(0x4) = CONST 
    0x29a: v29a = CALLDATALOAD v298(0x4)
    0x29b: v29b = AND v29a, v297(0xffffffffffffffffffffffffffffffffffffffff)
    0x29c: v29c(0x637) = CONST 
    0x29f: v29f_0 = CALLPRIVATE v29c(0x637), v29b, v28d(0x21a36)

    Begin block 0x21a36
    prev=[0x28c], succ=[]
    =================================
    0x21a37: v21a37(0x40) = CONST 
    0x21a39: v21a39 = MLOAD v21a37(0x40)
    0x21a3c: MSTORE v21a39, v29f_0
    0x21a3d: v21a3d(0x20) = CONST 
    0x21a3f: v21a3f = ADD v21a3d(0x20), v21a39
    0x21a40: v21a40(0x40) = CONST 
    0x21a42: v21a42 = MLOAD v21a40(0x40)
    0x21a45: v21a45 = SUB v21a3f, v21a42
    0x21a47: RETURN v21a42, v21a45

}

function owner()() public {
    Begin block 0x2b2
    prev=[], succ=[0x2b9, 0x2bd]
    =================================
    0x2b3: v2b3 = CALLVALUE 
    0x2b4: v2b4 = ISZERO v2b3
    0x2b5: v2b5(0x2bd) = CONST 
    0x2b8: JUMPI v2b5(0x2bd), v2b4

    Begin block 0x2b9
    prev=[0x2b2], succ=[]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: REVERT v2b9(0x0), v2b9(0x0)

    Begin block 0x2bd
    prev=[0x2b2], succ=[0x656]
    =================================
    0x2be: v2be(0x2c5) = CONST 
    0x2c1: v2c1(0x656) = CONST 
    0x2c4: JUMP v2c1(0x656)

    Begin block 0x656
    prev=[0x2bd], succ=[0x2c5]
    =================================
    0x657: v657(0x2) = CONST 
    0x659: v659 = SLOAD v657(0x2)
    0x65a: v65a(0x1) = CONST 
    0x65c: v65c(0xa0) = CONST 
    0x65e: v65e(0x2) = CONST 
    0x660: v660(0x10000000000000000000000000000000000000000) = EXP v65e(0x2), v65c(0xa0)
    0x661: v661(0xffffffffffffffffffffffffffffffffffffffff) = SUB v660(0x10000000000000000000000000000000000000000), v65a(0x1)
    0x662: v662 = AND v661(0xffffffffffffffffffffffffffffffffffffffff), v659
    0x664: JUMP v2be(0x2c5)

    Begin block 0x2c5
    prev=[0x656], succ=[]
    =================================
    0x2c6: v2c6(0x40) = CONST 
    0x2c8: v2c8 = MLOAD v2c6(0x40)
    0x2c9: v2c9(0x1) = CONST 
    0x2cb: v2cb(0xa0) = CONST 
    0x2cd: v2cd(0x2) = CONST 
    0x2cf: v2cf(0x10000000000000000000000000000000000000000) = EXP v2cd(0x2), v2cb(0xa0)
    0x2d0: v2d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cf(0x10000000000000000000000000000000000000000), v2c9(0x1)
    0x2d3: v2d3 = AND v662, v2d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d5: MSTORE v2c8, v2d3
    0x2d6: v2d6(0x20) = CONST 
    0x2d8: v2d8 = ADD v2d6(0x20), v2c8
    0x2d9: v2d9(0x40) = CONST 
    0x2db: v2db = MLOAD v2d9(0x40)
    0x2de: v2de = SUB v2d8, v2db
    0x2e0: RETURN v2db, v2de

}

function symbol()() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e8, 0x2ec]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e3: v2e3 = ISZERO v2e2
    0x2e4: v2e4(0x2ec) = CONST 
    0x2e7: JUMPI v2e4(0x2ec), v2e3

    Begin block 0x2e8
    prev=[0x2e1], succ=[]
    =================================
    0x2e8: v2e8(0x0) = CONST 
    0x2eb: REVERT v2e8(0x0), v2e8(0x0)

    Begin block 0x2ec
    prev=[0x2e1], succ=[0x665]
    =================================
    0x2ed: v2ed(0x21a67) = CONST 
    0x2f0: v2f0(0x665) = CONST 
    0x2f3: JUMP v2f0(0x665)

    Begin block 0x665
    prev=[0x2ec], succ=[0x21a67]
    =================================
    0x666: v666(0x40) = CONST 
    0x669: v669 = MLOAD v666(0x40)
    0x66c: v66c = ADD v669, v666(0x40)
    0x66d: v66d(0x40) = CONST 
    0x66f: MSTORE v66d(0x40), v66c
    0x670: v670(0x6) = CONST 
    0x673: MSTORE v669, v670(0x6)
    0x674: v674(0x504f5441544f0000000000000000000000000000000000000000000000000000) = CONST 
    0x695: v695(0x20) = CONST 
    0x698: v698 = ADD v669, v695(0x20)
    0x699: MSTORE v698, v674(0x504f5441544f0000000000000000000000000000000000000000000000000000)
    0x69b: JUMP v2ed(0x21a67)

    Begin block 0x21a67
    prev=[0x665], succ=[0x1430x2e1]
    =================================
    0x21a68: v21a68(0x40) = CONST 
    0x21a6a: v21a6a = MLOAD v21a68(0x40)
    0x21a6b: v21a6b(0x20) = CONST 
    0x21a6f: MSTORE v21a6a, v21a6b(0x20)
    0x21a73: v21a73 = ADD v21a6a, v21a6b(0x20)
    0x21a77: v21a77 = MLOAD v669
    0x21a79: MSTORE v21a73, v21a77
    0x21a7a: v21a7a(0x20) = CONST 
    0x21a7c: v21a7c = ADD v21a7a(0x20), v21a73
    0x21a80: v21a80 = MLOAD v669
    0x21a82: v21a82(0x20) = CONST 
    0x21a84: v21a84 = ADD v21a82(0x20), v669
    0x21a89: v21a89(0x0) = CONST 
    0x2473c: v2473c(0x143) = CONST 
    0x2475c: JUMP v2473c(0x143)

    Begin block 0x1430x2e1
    prev=[0x21a67, 0x1540x2e1], succ=[0x14c0x2e1, 0x15c0x2e1]
    =================================
    0x1430x2e1_0x0: v1432e1_0 = PHI v21a89(0x0), v2e1157
    0x1460x2e1: v2e1146 = LT v1432e1_0, v21a80
    0x1470x2e1: v2e1147 = ISZERO v2e1146
    0x1480x2e1: v2e1148(0x15c) = CONST 
    0x14b0x2e1: JUMPI v2e1148(0x15c), v2e1147

    Begin block 0x14c0x2e1
    prev=[0x1430x2e1], succ=[0x1540x2e1]
    =================================
    0x14c0x2e1_0x0: v14c2e1_0 = PHI v21a89(0x0), v2e1157
    0x14e0x2e1: v2e114e = ADD v21a84, v14c2e1_0
    0x14f0x2e1: v2e114f = MLOAD v2e114e
    0x1520x2e1: v2e1152 = ADD v21a7c, v14c2e1_0
    0x1530x2e1: MSTORE v2e1152, v2e114f
    0x37f40x2e1: v2e137f4(0x154) = CONST 
    0x38140x2e1: JUMP v2e137f4(0x154)

    Begin block 0x1540x2e1
    prev=[0x14c0x2e1], succ=[0x1430x2e1]
    =================================
    0x1540x2e1_0x0: v1542e1_0 = PHI v21a89(0x0), v2e1157
    0x1550x2e1: v2e1155(0x20) = CONST 
    0x1570x2e1: v2e1157 = ADD v2e1155(0x20), v1542e1_0
    0x1580x2e1: v2e1158(0x143) = CONST 
    0x15b0x2e1: JUMP v2e1158(0x143)

    Begin block 0x15c0x2e1
    prev=[0x1430x2e1], succ=[0x1890x2e1, 0x1700x2e1]
    =================================
    0x1650x2e1: v2e1165 = ADD v21a80, v21a7c
    0x1670x2e1: v2e1167(0x1f) = CONST 
    0x1690x2e1: v2e1169 = AND v2e1167(0x1f), v21a80
    0x16b0x2e1: v2e116b = ISZERO v2e1169
    0x16c0x2e1: v2e116c(0x189) = CONST 
    0x16f0x2e1: JUMPI v2e116c(0x189), v2e116b

    Begin block 0x1890x2e1
    prev=[0x1700x2e1, 0x15c0x2e1], succ=[]
    =================================
    0x1890x2e1_0x1: v1892e1_1 = PHI v2e1186, v2e1165
    0x18f0x2e1: v2e118f(0x40) = CONST 
    0x1910x2e1: v2e1191 = MLOAD v2e118f(0x40)
    0x1940x2e1: v2e1194 = SUB v1892e1_1, v2e1191
    0x1960x2e1: RETURN v2e1191, v2e1194

    Begin block 0x1700x2e1
    prev=[0x15c0x2e1], succ=[0x1890x2e1]
    =================================
    0x1720x2e1: v2e1172 = SUB v2e1165, v2e1169
    0x1740x2e1: v2e1174 = MLOAD v2e1172
    0x1750x2e1: v2e1175(0x1) = CONST 
    0x1780x2e1: v2e1178(0x20) = CONST 
    0x17a0x2e1: v2e117a = SUB v2e1178(0x20), v2e1169
    0x17b0x2e1: v2e117b(0x100) = CONST 
    0x17e0x2e1: v2e117e = EXP v2e117b(0x100), v2e117a
    0x17f0x2e1: v2e117f = SUB v2e117e, v2e1175(0x1)
    0x1800x2e1: v2e1180 = NOT v2e117f
    0x1810x2e1: v2e1181 = AND v2e1180, v2e1174
    0x1830x2e1: MSTORE v2e1172, v2e1181
    0x1840x2e1: v2e1184(0x20) = CONST 
    0x1860x2e1: v2e1186 = ADD v2e1184(0x20), v2e1172
    0x41f40x2e1: v2e141f4(0x189) = CONST 
    0x42140x2e1: JUMP v2e141f4(0x189)

}

function enable()() public {
    Begin block 0x36c
    prev=[], succ=[0x373, 0x377]
    =================================
    0x36d: v36d = CALLVALUE 
    0x36e: v36e = ISZERO v36d
    0x36f: v36f(0x377) = CONST 
    0x372: JUMPI v36f(0x377), v36e

    Begin block 0x373
    prev=[0x36c], succ=[]
    =================================
    0x373: v373(0x0) = CONST 
    0x376: REVERT v373(0x0), v373(0x0)

    Begin block 0x377
    prev=[0x36c], succ=[0x2477c]
    =================================
    0x378: v378(0x2477c) = CONST 
    0x37b: v37b(0x69c) = CONST 
    0x37e: CALLPRIVATE v37b(0x69c), v378(0x2477c)

    Begin block 0x2477c
    prev=[0x377], succ=[]
    =================================
    0x2477d: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x381
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x382: v382 = CALLVALUE 
    0x383: v383 = ISZERO v382
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x381], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x381], succ=[0x2479d]
    =================================
    0x38d: v38d(0x2479d) = CONST 
    0x390: v390(0x1) = CONST 
    0x392: v392(0xa0) = CONST 
    0x394: v394(0x2) = CONST 
    0x396: v396(0x10000000000000000000000000000000000000000) = EXP v394(0x2), v392(0xa0)
    0x397: v397(0xffffffffffffffffffffffffffffffffffffffff) = SUB v396(0x10000000000000000000000000000000000000000), v390(0x1)
    0x398: v398(0x4) = CONST 
    0x39a: v39a = CALLDATALOAD v398(0x4)
    0x39b: v39b = AND v39a, v397(0xffffffffffffffffffffffffffffffffffffffff)
    0x39c: v39c(0x24) = CONST 
    0x39e: v39e = CALLDATALOAD v39c(0x24)
    0x39f: v39f(0x6c3) = CONST 
    0x3a2: v3a2_0 = CALLPRIVATE v39f(0x6c3), v39e, v39b, v38d(0x2479d)

    Begin block 0x2479d
    prev=[0x38c], succ=[]
    =================================
    0x2479e: v2479e(0x40) = CONST 
    0x247a0: v247a0 = MLOAD v2479e(0x40)
    0x247a2: v247a2 = ISZERO v3a2_0
    0x247a3: v247a3 = ISZERO v247a2
    0x247a5: MSTORE v247a0, v247a3
    0x247a6: v247a6(0x20) = CONST 
    0x247a8: v247a8 = ADD v247a6(0x20), v247a0
    0x247a9: v247a9(0x40) = CONST 
    0x247ab: v247ab = MLOAD v247a9(0x40)
    0x247ae: v247ae = SUB v247a8, v247ab
    0x247b0: RETURN v247ab, v247ae

}

function allowance(address,address)() public {
    Begin block 0x3b7
    prev=[], succ=[0x3be, 0x3c2]
    =================================
    0x3b8: v3b8 = CALLVALUE 
    0x3b9: v3b9 = ISZERO v3b8
    0x3ba: v3ba(0x3c2) = CONST 
    0x3bd: JUMPI v3ba(0x3c2), v3b9

    Begin block 0x3be
    prev=[0x3b7], succ=[]
    =================================
    0x3be: v3be(0x0) = CONST 
    0x3c1: REVERT v3be(0x0), v3be(0x0)

    Begin block 0x3c2
    prev=[0x3b7], succ=[0x247d0]
    =================================
    0x3c3: v3c3(0x247d0) = CONST 
    0x3c6: v3c6(0x1) = CONST 
    0x3c8: v3c8(0xa0) = CONST 
    0x3ca: v3ca(0x2) = CONST 
    0x3cc: v3cc(0x10000000000000000000000000000000000000000) = EXP v3ca(0x2), v3c8(0xa0)
    0x3cd: v3cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cc(0x10000000000000000000000000000000000000000), v3c6(0x1)
    0x3ce: v3ce(0x4) = CONST 
    0x3d0: v3d0 = CALLDATALOAD v3ce(0x4)
    0x3d2: v3d2 = AND v3cd(0xffffffffffffffffffffffffffffffffffffffff), v3d0
    0x3d4: v3d4(0x24) = CONST 
    0x3d6: v3d6 = CALLDATALOAD v3d4(0x24)
    0x3d7: v3d7 = AND v3d6, v3cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d8: v3d8(0x792) = CONST 
    0x3db: v3db_0 = CALLPRIVATE v3d8(0x792), v3d7, v3d2, v3c3(0x247d0)

    Begin block 0x247d0
    prev=[0x3c2], succ=[]
    =================================
    0x247d1: v247d1(0x40) = CONST 
    0x247d3: v247d3 = MLOAD v247d1(0x40)
    0x247d6: MSTORE v247d3, v3db_0
    0x247d7: v247d7(0x20) = CONST 
    0x247d9: v247d9 = ADD v247d7(0x20), v247d3
    0x247da: v247da(0x40) = CONST 
    0x247dc: v247dc = MLOAD v247da(0x40)
    0x247df: v247df = SUB v247d9, v247dc
    0x247e1: RETURN v247dc, v247df

}

function 0x425(v425arg0, v425arg1, v425arg2) private {
    Begin block 0x425
    prev=[], succ=[0x2e8f3]
    =================================
    0x426: v426(0x1) = CONST 
    0x428: v428(0xa0) = CONST 
    0x42a: v42a(0x2) = CONST 
    0x42c: v42c(0x10000000000000000000000000000000000000000) = EXP v42a(0x2), v428(0xa0)
    0x42d: v42d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42c(0x10000000000000000000000000000000000000000), v426(0x1)
    0x42e: v42e = CALLER 
    0x430: v430 = AND v42d(0xffffffffffffffffffffffffffffffffffffffff), v42e
    0x431: v431(0x0) = CONST 
    0x435: MSTORE v431(0x0), v430
    0x436: v436(0x4) = CONST 
    0x438: v438(0x20) = CONST 
    0x43c: MSTORE v438(0x20), v436(0x4)
    0x43d: v43d(0x40) = CONST 
    0x441: v441 = SHA3 v431(0x0), v43d(0x40)
    0x444: v444 = AND v425arg1, v42d(0xffffffffffffffffffffffffffffffffffffffff)
    0x447: MSTORE v431(0x0), v444
    0x44b: MSTORE v438(0x20), v441
    0x44e: v44e = SHA3 v431(0x0), v43d(0x40)
    0x451: SSTORE v44e, v425arg0
    0x456: v456(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x47a: v47a = MLOAD v43d(0x40)
    0x47d: MSTORE v47a, v425arg0
    0x47e: v47e(0x20) = CONST 
    0x480: v480 = ADD v47e(0x20), v47a
    0x481: v481(0x40) = CONST 
    0x483: v483 = MLOAD v481(0x40)
    0x486: v486 = SUB v480, v483
    0x488: LOG3 v483, v486, v456(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v430, v444
    0x48a: v48a(0x1) = CONST 
    0x69f4: v69f4(0x2e8f3) = CONST 
    0x6a14: JUMP v69f4(0x2e8f3)

    Begin block 0x2e8f3
    prev=[0x425], succ=[]
    =================================
    0x2e8f8: RETURNPRIVATE v425arg2, v48a(0x1)

}

function 0x492(v492arg0) private {
    Begin block 0x492
    prev=[], succ=[0x496]
    =================================
    0x493: v493(0x0) = CONST 
    0x495: v495 = SLOAD v493(0x0)
    0x73f4: v73f4(0x496) = CONST 
    0x7414: JUMP v73f4(0x496)

    Begin block 0x496
    prev=[0x492], succ=[]
    =================================
    0x498: RETURNPRIVATE v492arg0, v495

}

function 0x499(v499arg0, v499arg1, v499arg2, v499arg3) private {
    Begin block 0x499
    prev=[], succ=[0x4bd, 0x4e9]
    =================================
    0x49a: v49a(0x1) = CONST 
    0x49c: v49c(0xa0) = CONST 
    0x49e: v49e(0x2) = CONST 
    0x4a0: v4a0(0x10000000000000000000000000000000000000000) = EXP v49e(0x2), v49c(0xa0)
    0x4a1: v4a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a0(0x10000000000000000000000000000000000000000), v49a(0x1)
    0x4a3: v4a3 = AND v499arg2, v4a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a4: v4a4(0x0) = CONST 
    0x4a8: MSTORE v4a4(0x0), v4a3
    0x4a9: v4a9(0x3) = CONST 
    0x4ab: v4ab(0x20) = CONST 
    0x4ad: MSTORE v4ab(0x20), v4a9(0x3)
    0x4ae: v4ae(0x40) = CONST 
    0x4b1: v4b1 = SHA3 v4a4(0x0), v4ae(0x40)
    0x4b2: v4b2 = SLOAD v4b1
    0x4b5: v4b5 = LT v4b2, v499arg0
    0x4b7: v4b7 = ISZERO v4b5
    0x4b9: v4b9(0x4e9) = CONST 
    0x4bc: JUMPI v4b9(0x4e9), v4b5

    Begin block 0x4bd
    prev=[0x499], succ=[0x4e9]
    =================================
    0x4be: v4be(0x1) = CONST 
    0x4c0: v4c0(0xa0) = CONST 
    0x4c2: v4c2(0x2) = CONST 
    0x4c4: v4c4(0x10000000000000000000000000000000000000000) = EXP v4c2(0x2), v4c0(0xa0)
    0x4c5: v4c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c4(0x10000000000000000000000000000000000000000), v4be(0x1)
    0x4c8: v4c8 = AND v499arg2, v4c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c9: v4c9(0x0) = CONST 
    0x4cd: MSTORE v4c9(0x0), v4c8
    0x4ce: v4ce(0x4) = CONST 
    0x4d0: v4d0(0x20) = CONST 
    0x4d4: MSTORE v4d0(0x20), v4ce(0x4)
    0x4d5: v4d5(0x40) = CONST 
    0x4d9: v4d9 = SHA3 v4c9(0x0), v4d5(0x40)
    0x4da: v4da = CALLER 
    0x4dd: v4dd = AND v4c5(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0x4df: MSTORE v4c9(0x0), v4dd
    0x4e2: MSTORE v4d0(0x20), v4d9
    0x4e3: v4e3 = SHA3 v4c9(0x0), v4d5(0x40)
    0x4e4: v4e4 = SLOAD v4e3
    0x4e7: v4e7 = LT v4e4, v499arg0
    0x4e8: v4e8 = ISZERO v4e7
    0x7df4: v7df4(0x4e9) = CONST 
    0x7e14: JUMP v7df4(0x4e9)

    Begin block 0x4e9
    prev=[0x499, 0x4bd], succ=[0x4f0, 0x4f5]
    =================================
    0x4e9_0x0: v4e9_0 = PHI v4b7, v4e8
    0x4eb: v4eb = ISZERO v4e9_0
    0x4ec: v4ec(0x4f5) = CONST 
    0x4ef: JUMPI v4ec(0x4f5), v4eb

    Begin block 0x4f0
    prev=[0x4e9], succ=[0x4f5]
    =================================
    0x4f1: v4f1(0x0) = CONST 
    0x4f4: v4f4 = GT v499arg0, v4f1(0x0)
    0x87f4: v87f4(0x4f5) = CONST 
    0x8814: JUMP v87f4(0x4f5)

    Begin block 0x4f5
    prev=[0x4e9, 0x4f0], succ=[0x4fc, 0x51a]
    =================================
    0x4f5_0x0: v4f5_0 = PHI v4b7, v4e8, v4f4
    0x4f7: v4f7 = ISZERO v4f5_0
    0x4f8: v4f8(0x51a) = CONST 
    0x4fb: JUMPI v4f8(0x51a), v4f7

    Begin block 0x4fc
    prev=[0x4f5], succ=[0x51a]
    =================================
    0x4fd: v4fd(0x1) = CONST 
    0x4ff: v4ff(0xa0) = CONST 
    0x501: v501(0x2) = CONST 
    0x503: v503(0x10000000000000000000000000000000000000000) = EXP v501(0x2), v4ff(0xa0)
    0x504: v504(0xffffffffffffffffffffffffffffffffffffffff) = SUB v503(0x10000000000000000000000000000000000000000), v4fd(0x1)
    0x506: v506 = AND v499arg1, v504(0xffffffffffffffffffffffffffffffffffffffff)
    0x507: v507(0x0) = CONST 
    0x50b: MSTORE v507(0x0), v506
    0x50c: v50c(0x3) = CONST 
    0x50e: v50e(0x20) = CONST 
    0x510: MSTORE v50e(0x20), v50c(0x3)
    0x511: v511(0x40) = CONST 
    0x514: v514 = SHA3 v507(0x0), v511(0x40)
    0x515: v515 = SLOAD v514
    0x518: v518 = ADD v515, v499arg0
    0x519: v519 = GT v518, v515
    0x91f4: v91f4(0x51a) = CONST 
    0x9214: JUMP v91f4(0x51a)

    Begin block 0x51a
    prev=[0x4f5, 0x4fc], succ=[0x520, 0x5a9]
    =================================
    0x51a_0x0: v51a_0 = PHI v4b7, v4e8, v4f4, v519
    0x51b: v51b = ISZERO v51a_0
    0x51c: v51c(0x5a9) = CONST 
    0x51f: JUMPI v51c(0x5a9), v51b

    Begin block 0x520
    prev=[0x51a], succ=[0x24801]
    =================================
    0x520: v520(0x1) = CONST 
    0x522: v522(0xa0) = CONST 
    0x524: v524(0x2) = CONST 
    0x526: v526(0x10000000000000000000000000000000000000000) = EXP v524(0x2), v522(0xa0)
    0x527: v527(0xffffffffffffffffffffffffffffffffffffffff) = SUB v526(0x10000000000000000000000000000000000000000), v520(0x1)
    0x52a: v52a = AND v499arg2, v527(0xffffffffffffffffffffffffffffffffffffffff)
    0x52b: v52b(0x0) = CONST 
    0x52f: MSTORE v52b(0x0), v52a
    0x530: v530(0x3) = CONST 
    0x532: v532(0x20) = CONST 
    0x536: MSTORE v532(0x20), v530(0x3)
    0x537: v537(0x40) = CONST 
    0x53b: v53b = SHA3 v52b(0x0), v537(0x40)
    0x53d: v53d = SLOAD v53b
    0x540: v540 = SUB v53d, v499arg0
    0x542: SSTORE v53b, v540
    0x543: v543(0x4) = CONST 
    0x546: MSTORE v532(0x20), v543(0x4)
    0x549: v549 = SHA3 v52b(0x0), v537(0x40)
    0x54a: v54a = CALLER 
    0x54c: v54c = AND v527(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x54e: MSTORE v52b(0x0), v54c
    0x550: MSTORE v532(0x20), v549
    0x553: v553 = SHA3 v52b(0x0), v537(0x40)
    0x555: v555 = SLOAD v553
    0x558: v558 = SUB v555, v499arg0
    0x55a: SSTORE v553, v558
    0x55d: v55d = AND v499arg1, v527(0xffffffffffffffffffffffffffffffffffffffff)
    0x560: MSTORE v52b(0x0), v55d
    0x563: MSTORE v532(0x20), v530(0x3)
    0x567: v567 = SHA3 v52b(0x0), v537(0x40)
    0x569: v569 = SLOAD v567
    0x56b: v56b = ADD v499arg0, v569
    0x56d: SSTORE v567, v56b
    0x56f: v56f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x593: v593 = MLOAD v537(0x40)
    0x596: MSTORE v593, v499arg0
    0x597: v597(0x20) = CONST 
    0x599: v599 = ADD v597(0x20), v593
    0x59a: v59a(0x40) = CONST 
    0x59c: v59c = MLOAD v59a(0x40)
    0x59f: v59f = SUB v599, v59c
    0x5a1: LOG3 v59c, v59f, v56f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v52a, v55d
    0x5a3: v5a3(0x1) = CONST 
    0x5a5: v5a5(0x24801) = CONST 
    0x5a8: JUMP v5a5(0x24801)

    Begin block 0x24801
    prev=[0x520], succ=[0x38a0c]
    =================================
    0x2e848: v2e848(0x38a0c) = CONST 
    0x2e868: JUMP v2e848(0x38a0c)

    Begin block 0x38a0c
    prev=[0x24801], succ=[]
    =================================
    0x38a12: RETURNPRIVATE v499arg3, v5a3(0x1)

    Begin block 0x5a9
    prev=[0x51a], succ=[0x2e939]
    =================================
    0x5ab: v5ab(0x0) = CONST 
    0x9bf4: v9bf4(0x2e939) = CONST 
    0x9c14: JUMP v9bf4(0x2e939)

    Begin block 0x2e939
    prev=[0x5a9], succ=[0x389e6]
    =================================
    0x38980: v38980(0x389e6) = CONST 
    0x389a0: JUMP v38980(0x389e6)

    Begin block 0x389e6
    prev=[0x2e939], succ=[]
    =================================
    0x389ec: RETURNPRIVATE v499arg3, v5ab(0x0)

}

function 0x5b5(v5b5arg0) private {
    Begin block 0x5b5
    prev=[], succ=[0x5cc, 0x5d0]
    =================================
    0x5b6: v5b6(0x2) = CONST 
    0x5b8: v5b8 = SLOAD v5b6(0x2)
    0x5b9: v5b9 = CALLER 
    0x5ba: v5ba(0x1) = CONST 
    0x5bc: v5bc(0xa0) = CONST 
    0x5be: v5be(0x2) = CONST 
    0x5c0: v5c0(0x10000000000000000000000000000000000000000) = EXP v5be(0x2), v5bc(0xa0)
    0x5c1: v5c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c0(0x10000000000000000000000000000000000000000), v5ba(0x1)
    0x5c4: v5c4 = AND v5c1(0xffffffffffffffffffffffffffffffffffffffff), v5b9
    0x5c6: v5c6 = AND v5b8, v5c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5c7: v5c7 = EQ v5c6, v5c4
    0x5c8: v5c8(0x5d0) = CONST 
    0x5cb: JUMPI v5c8(0x5d0), v5c7

    Begin block 0x5cc
    prev=[0x5b5], succ=[]
    =================================
    0x5cc: v5cc(0x0) = CONST 
    0x5cf: REVERT v5cc(0x0), v5cc(0x0)

    Begin block 0x5d0
    prev=[0x5b5], succ=[0x2e918]
    =================================
    0x5d1: v5d1 = TIMESTAMP 
    0x5d2: v5d2(0x1) = CONST 
    0x5d4: SSTORE v5d2(0x1), v5d1
    0xaff4: vaff4(0x2e918) = CONST 
    0xb014: JUMP vaff4(0x2e918)

    Begin block 0x2e918
    prev=[0x5d0], succ=[]
    =================================
    0x2e919: RETURNPRIVATE v5b5arg0

}

function 0x5dc(v5dcarg0) private {
    Begin block 0x5dc
    prev=[], succ=[0x5f3, 0x5f7]
    =================================
    0x5dd: v5dd(0x2) = CONST 
    0x5df: v5df = SLOAD v5dd(0x2)
    0x5e0: v5e0 = CALLER 
    0x5e1: v5e1(0x1) = CONST 
    0x5e3: v5e3(0xa0) = CONST 
    0x5e5: v5e5(0x2) = CONST 
    0x5e7: v5e7(0x10000000000000000000000000000000000000000) = EXP v5e5(0x2), v5e3(0xa0)
    0x5e8: v5e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e7(0x10000000000000000000000000000000000000000), v5e1(0x1)
    0x5eb: v5eb = AND v5e8(0xffffffffffffffffffffffffffffffffffffffff), v5e0
    0x5ed: v5ed = AND v5df, v5e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ee: v5ee = EQ v5ed, v5eb
    0x5ef: v5ef(0x5f7) = CONST 
    0x5f2: JUMPI v5ef(0x5f7), v5ee

    Begin block 0x5f3
    prev=[0x5dc], succ=[]
    =================================
    0x5f3: v5f3(0x0) = CONST 
    0x5f6: REVERT v5f3(0x0), v5f3(0x0)

    Begin block 0x5f7
    prev=[0x5dc], succ=[0x630, 0x2e888]
    =================================
    0x5f8: v5f8 = CALLER 
    0x5f9: v5f9(0x1) = CONST 
    0x5fb: v5fb(0xa0) = CONST 
    0x5fd: v5fd(0x2) = CONST 
    0x5ff: v5ff(0x10000000000000000000000000000000000000000) = EXP v5fd(0x2), v5fb(0xa0)
    0x600: v600(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ff(0x10000000000000000000000000000000000000000), v5f9(0x1)
    0x601: v601 = AND v600(0xffffffffffffffffffffffffffffffffffffffff), v5f8
    0x602: v602(0x8fc) = CONST 
    0x605: v605 = ADDRESS 
    0x606: v606(0x1) = CONST 
    0x608: v608(0xa0) = CONST 
    0x60a: v60a(0x2) = CONST 
    0x60c: v60c(0x10000000000000000000000000000000000000000) = EXP v60a(0x2), v608(0xa0)
    0x60d: v60d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v60c(0x10000000000000000000000000000000000000000), v606(0x1)
    0x60e: v60e = AND v60d(0xffffffffffffffffffffffffffffffffffffffff), v605
    0x60f: v60f = BALANCE v60e
    0x612: v612 = ISZERO v60f
    0x613: v613 = MUL v612, v602(0x8fc)
    0x615: v615(0x40) = CONST 
    0x617: v617 = MLOAD v615(0x40)
    0x618: v618(0x0) = CONST 
    0x61a: v61a(0x40) = CONST 
    0x61c: v61c = MLOAD v61a(0x40)
    0x61f: v61f = SUB v617, v61c
    0x624: v624 = CALL v613, v601, v60f, v61c, v61f, v61c, v618(0x0)
    0x62a: v62a = ISZERO v624
    0x62b: v62b = ISZERO v62a
    0x62c: v62c(0x2e888) = CONST 
    0x62f: JUMPI v62c(0x2e888), v62b

    Begin block 0x630
    prev=[0x5f7], succ=[]
    =================================
    0x630: v630(0x0) = CONST 
    0x633: REVERT v630(0x0), v630(0x0)

    Begin block 0x2e888
    prev=[0x5f7], succ=[]
    =================================
    0x2e889: RETURNPRIVATE v5dcarg0

}

function 0x637(v637arg0, v637arg1) private {
    Begin block 0x637
    prev=[], succ=[0x651]
    =================================
    0x638: v638(0x1) = CONST 
    0x63a: v63a(0xa0) = CONST 
    0x63c: v63c(0x2) = CONST 
    0x63e: v63e(0x10000000000000000000000000000000000000000) = EXP v63c(0x2), v63a(0xa0)
    0x63f: v63f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63e(0x10000000000000000000000000000000000000000), v638(0x1)
    0x641: v641 = AND v637arg0, v63f(0xffffffffffffffffffffffffffffffffffffffff)
    0x642: v642(0x0) = CONST 
    0x646: MSTORE v642(0x0), v641
    0x647: v647(0x3) = CONST 
    0x649: v649(0x20) = CONST 
    0x64b: MSTORE v649(0x20), v647(0x3)
    0x64c: v64c(0x40) = CONST 
    0x64f: v64f = SHA3 v642(0x0), v64c(0x40)
    0x650: v650 = SLOAD v64f
    0xc3f4: vc3f4(0x651) = CONST 
    0xc414: JUMP vc3f4(0x651)

    Begin block 0x651
    prev=[0x637], succ=[]
    =================================
    0x655: RETURNPRIVATE v637arg1, v650

}

function 0x69c(v69carg0) private {
    Begin block 0x69c
    prev=[], succ=[0x6b3, 0x6b7]
    =================================
    0x69d: v69d(0x2) = CONST 
    0x69f: v69f = SLOAD v69d(0x2)
    0x6a0: v6a0 = CALLER 
    0x6a1: v6a1(0x1) = CONST 
    0x6a3: v6a3(0xa0) = CONST 
    0x6a5: v6a5(0x2) = CONST 
    0x6a7: v6a7(0x10000000000000000000000000000000000000000) = EXP v6a5(0x2), v6a3(0xa0)
    0x6a8: v6a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a7(0x10000000000000000000000000000000000000000), v6a1(0x1)
    0x6ab: v6ab = AND v6a8(0xffffffffffffffffffffffffffffffffffffffff), v6a0
    0x6ad: v6ad = AND v69f, v6a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ae: v6ae = EQ v6ad, v6ab
    0x6af: v6af(0x6b7) = CONST 
    0x6b2: JUMPI v6af(0x6b7), v6ae

    Begin block 0x6b3
    prev=[0x69c], succ=[]
    =================================
    0x6b3: v6b3(0x0) = CONST 
    0x6b6: REVERT v6b3(0x0), v6b3(0x0)

    Begin block 0x6b7
    prev=[0x69c], succ=[0x6c1]
    =================================
    0x6b8: v6b8(0x93a80) = CONST 
    0x6bc: v6bc = TIMESTAMP 
    0x6bd: v6bd = ADD v6bc, v6b8(0x93a80)
    0x6be: v6be(0x1) = CONST 
    0x6c0: SSTORE v6be(0x1), v6bd
    0xcdf4: vcdf4(0x6c1) = CONST 
    0xce14: JUMP vcdf4(0x6c1)

    Begin block 0x6c1
    prev=[0x6b7], succ=[]
    =================================
    0x6c2: RETURNPRIVATE v69carg0

}

function 0x6c3(v6c3arg0, v6c3arg1, v6c3arg2) private {
    Begin block 0x6c3
    prev=[], succ=[0x6e7, 0x6ec]
    =================================
    0x6c4: v6c4(0x1) = CONST 
    0x6c6: v6c6(0xa0) = CONST 
    0x6c8: v6c8(0x2) = CONST 
    0x6ca: v6ca(0x10000000000000000000000000000000000000000) = EXP v6c8(0x2), v6c6(0xa0)
    0x6cb: v6cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ca(0x10000000000000000000000000000000000000000), v6c4(0x1)
    0x6cc: v6cc = CALLER 
    0x6cd: v6cd = AND v6cc, v6cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ce: v6ce(0x0) = CONST 
    0x6d2: MSTORE v6ce(0x0), v6cd
    0x6d3: v6d3(0x3) = CONST 
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: MSTORE v6d5(0x20), v6d3(0x3)
    0x6d8: v6d8(0x40) = CONST 
    0x6db: v6db = SHA3 v6ce(0x0), v6d8(0x40)
    0x6dc: v6dc = SLOAD v6db
    0x6df: v6df = LT v6dc, v6c3arg0
    0x6e1: v6e1 = ISZERO v6df
    0x6e3: v6e3(0x6ec) = CONST 
    0x6e6: JUMPI v6e3(0x6ec), v6df

    Begin block 0x6e7
    prev=[0x6c3], succ=[0x6ec]
    =================================
    0x6e8: v6e8(0x0) = CONST 
    0x6eb: v6eb = GT v6c3arg0, v6e8(0x0)
    0xd7f4: vd7f4(0x6ec) = CONST 
    0xd814: JUMP vd7f4(0x6ec)

    Begin block 0x6ec
    prev=[0x6c3, 0x6e7], succ=[0x6f3, 0x711]
    =================================
    0x6ec_0x0: v6ec_0 = PHI v6e1, v6eb
    0x6ee: v6ee = ISZERO v6ec_0
    0x6ef: v6ef(0x711) = CONST 
    0x6f2: JUMPI v6ef(0x711), v6ee

    Begin block 0x6f3
    prev=[0x6ec], succ=[0x711]
    =================================
    0x6f4: v6f4(0x1) = CONST 
    0x6f6: v6f6(0xa0) = CONST 
    0x6f8: v6f8(0x2) = CONST 
    0x6fa: v6fa(0x10000000000000000000000000000000000000000) = EXP v6f8(0x2), v6f6(0xa0)
    0x6fb: v6fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fa(0x10000000000000000000000000000000000000000), v6f4(0x1)
    0x6fd: v6fd = AND v6c3arg1, v6fb(0xffffffffffffffffffffffffffffffffffffffff)
    0x6fe: v6fe(0x0) = CONST 
    0x702: MSTORE v6fe(0x0), v6fd
    0x703: v703(0x3) = CONST 
    0x705: v705(0x20) = CONST 
    0x707: MSTORE v705(0x20), v703(0x3)
    0x708: v708(0x40) = CONST 
    0x70b: v70b = SHA3 v6fe(0x0), v708(0x40)
    0x70c: v70c = SLOAD v70b
    0x70f: v70f = ADD v70c, v6c3arg0
    0x710: v710 = GT v70f, v70c
    0xe1f4: ve1f4(0x711) = CONST 
    0xe214: JUMP ve1f4(0x711)

    Begin block 0x711
    prev=[0x6ec, 0x6f3], succ=[0x717, 0x783]
    =================================
    0x711_0x0: v711_0 = PHI v6e1, v6eb, v710
    0x712: v712 = ISZERO v711_0
    0x713: v713(0x783) = CONST 
    0x716: JUMPI v713(0x783), v712

    Begin block 0x717
    prev=[0x711], succ=[0x2e8a9]
    =================================
    0x717: v717(0x1) = CONST 
    0x719: v719(0xa0) = CONST 
    0x71b: v71b(0x2) = CONST 
    0x71d: v71d(0x10000000000000000000000000000000000000000) = EXP v71b(0x2), v719(0xa0)
    0x71e: v71e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71d(0x10000000000000000000000000000000000000000), v717(0x1)
    0x71f: v71f = CALLER 
    0x721: v721 = AND v71e(0xffffffffffffffffffffffffffffffffffffffff), v71f
    0x722: v722(0x0) = CONST 
    0x726: MSTORE v722(0x0), v721
    0x727: v727(0x3) = CONST 
    0x729: v729(0x20) = CONST 
    0x72b: MSTORE v729(0x20), v727(0x3)
    0x72c: v72c(0x40) = CONST 
    0x730: v730 = SHA3 v722(0x0), v72c(0x40)
    0x732: v732 = SLOAD v730
    0x735: v735 = SUB v732, v6c3arg0
    0x737: SSTORE v730, v735
    0x73a: v73a = AND v6c3arg1, v71e(0xffffffffffffffffffffffffffffffffffffffff)
    0x73d: MSTORE v722(0x0), v73a
    0x741: v741 = SHA3 v722(0x0), v72c(0x40)
    0x743: v743 = SLOAD v741
    0x745: v745 = ADD v6c3arg0, v743
    0x747: SSTORE v741, v745
    0x749: v749(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x76d: v76d = MLOAD v72c(0x40)
    0x770: MSTORE v76d, v6c3arg0
    0x771: v771(0x20) = CONST 
    0x773: v773 = ADD v771(0x20), v76d
    0x774: v774(0x40) = CONST 
    0x776: v776 = MLOAD v774(0x40)
    0x779: v779 = SUB v773, v776
    0x77b: LOG3 v776, v779, v749(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v721, v73a
    0x77d: v77d(0x1) = CONST 
    0x77f: v77f(0x2e8a9) = CONST 
    0x782: JUMP v77f(0x2e8a9)

    Begin block 0x2e8a9
    prev=[0x717], succ=[]
    =================================
    0x2e8ae: RETURNPRIVATE v6c3arg2, v77d(0x1)

    Begin block 0x783
    prev=[0x711], succ=[0x2e8ce]
    =================================
    0x785: v785(0x0) = CONST 
    0x787: v787(0x2e8ce) = CONST 
    0x78a: JUMP v787(0x2e8ce)

    Begin block 0x2e8ce
    prev=[0x783], succ=[]
    =================================
    0x2e8d3: RETURNPRIVATE v6c3arg2, v785(0x0)

}

function 0x792(v792arg0, v792arg1, v792arg2) private {
    Begin block 0x792
    prev=[], succ=[0x7b9]
    =================================
    0x793: v793(0x1) = CONST 
    0x795: v795(0xa0) = CONST 
    0x797: v797(0x2) = CONST 
    0x799: v799(0x10000000000000000000000000000000000000000) = EXP v797(0x2), v795(0xa0)
    0x79a: v79a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v799(0x10000000000000000000000000000000000000000), v793(0x1)
    0x79d: v79d = AND v792arg1, v79a(0xffffffffffffffffffffffffffffffffffffffff)
    0x79e: v79e(0x0) = CONST 
    0x7a2: MSTORE v79e(0x0), v79d
    0x7a3: v7a3(0x4) = CONST 
    0x7a5: v7a5(0x20) = CONST 
    0x7a9: MSTORE v7a5(0x20), v7a3(0x4)
    0x7aa: v7aa(0x40) = CONST 
    0x7ae: v7ae = SHA3 v79e(0x0), v7aa(0x40)
    0x7b1: v7b1 = AND v792arg0, v79a(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b3: MSTORE v79e(0x0), v7b1
    0x7b6: MSTORE v7a5(0x20), v7ae
    0x7b7: v7b7 = SHA3 v79e(0x0), v7aa(0x40)
    0x7b8: v7b8 = SLOAD v7b7
    0xf5f4: vf5f4(0x7b9) = CONST 
    0xf614: JUMP vf5f4(0x7b9)

    Begin block 0x7b9
    prev=[0x792], succ=[]
    =================================
    0x7be: RETURNPRIVATE v792arg2, v7b8

}

