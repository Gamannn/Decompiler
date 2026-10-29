// ---- Gigahorse recovered facts ----
// Contract: b04_contract_134
// Public functions (20):
//   _freeze()  [0x65ed50e9]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freeze(address,uint256)  [0x24bce60c]
//   freezeOf(address)  [0xcd4217c1]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unfreeze(address,uint256)  [0x7b46b80b]
//   unpause()  [0x3f4ba83a]
//   withdrawEther(uint256)  [0x3bed33ce]
// Storage (10 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x2, bytes 1-20, width 20 bytes (address-sized)   [stor0x2_1_20]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x3, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x3_20_20]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (7):
//   burn(uint256) guarded by 0x5
//   freeze(address,uint256) guarded by stor0x2_1_20 [owner/access-guarded]
//   freeze(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   pause() guarded by stor0x2_1_20 [owner/access-guarded]
//   pause() guarded by stor0x3_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x5
//   transferFrom(address,address,uint256) guarded by 0x6
//   unfreeze(address,uint256) guarded by stor0x2_1_20 [owner/access-guarded]
//   unfreeze(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   unpause() guarded by stor0x2_1_20 [owner/access-guarded]
//   unpause() guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3a20c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2da0c: v2da0c(0x3a20c) = CONST 
    0x2da2c: JUMPI v2da0c(0x3a20c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xa0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x5c975abb) = CONST 
    0x19: v19 = GT v14(0x5c975abb), v12
    0x1a: v1a(0xa0) = CONST 
    0x1d: JUMPI v1a(0xa0), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x64]
    =================================
    0x1f: v1f(0x8da5cb5b) = CONST 
    0x24: v24 = GT v1f(0x8da5cb5b), v12
    0x25: v25(0x64) = CONST 
    0x28: JUMPI v25(0x64), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x4380c]
    =================================
    0x2a: v2a(0x8da5cb5b) = CONST 
    0x2f: v2f = EQ v2a(0x8da5cb5b), v12
    0x2e40c: v2e40c(0x4380c) = CONST 
    0x2e42c: JUMPI v2e40c(0x4380c), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x4420c]
    =================================
    0x35: v35(0x95d89b41) = CONST 
    0x3a: v3a = EQ v35(0x95d89b41), v12
    0x2ee0c: v2ee0c(0x4420c) = CONST 
    0x2ee2c: JUMPI v2ee0c(0x4420c), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x44c0c]
    =================================
    0x40: v40(0xa9059cbb) = CONST 
    0x45: v45 = EQ v40(0xa9059cbb), v12
    0x2f80c: v2f80c(0x44c0c) = CONST 
    0x2f82c: JUMPI v2f80c(0x44c0c), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x4560c]
    =================================
    0x4b: v4b(0xcd4217c1) = CONST 
    0x50: v50 = EQ v4b(0xcd4217c1), v12
    0x3020c: v3020c(0x4560c) = CONST 
    0x3022c: JUMPI v3020c(0x4560c), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x4600c]
    =================================
    0x56: v56(0xdd62ed3e) = CONST 
    0x5b: v5b = EQ v56(0xdd62ed3e), v12
    0x30c0c: v30c0c(0x4600c) = CONST 
    0x30c2c: JUMPI v30c0c(0x4600c), v5b

    Begin block 0x60
    prev=[0x55], succ=[]
    =================================
    0x60: v60(0x114) = CONST 
    0x63: JUMP v60(0x114)

    Begin block 0x4600c
    prev=[0x55], succ=[]
    =================================
    0x4602c: v4602c(0x754) = CONST 
    0x4604c: CALLPRIVATE v4602c(0x754)

    Begin block 0x4560c
    prev=[0x4a], succ=[]
    =================================
    0x4562c: v4562c(0x6ef) = CONST 
    0x4564c: CALLPRIVATE v4562c(0x6ef)

    Begin block 0x44c0c
    prev=[0x3f], succ=[]
    =================================
    0x44c2c: v44c2c(0x67c) = CONST 
    0x44c4c: CALLPRIVATE v44c2c(0x67c)

    Begin block 0x4420c
    prev=[0x34], succ=[]
    =================================
    0x4422c: v4422c(0x5ec) = CONST 
    0x4424c: CALLPRIVATE v4422c(0x5ec)

    Begin block 0x4380c
    prev=[0x29], succ=[]
    =================================
    0x4382c: v4382c(0x595) = CONST 
    0x4384c: CALLPRIVATE v4382c(0x595)

    Begin block 0x64
    prev=[0x1e], succ=[0x70, 0x4060c]
    =================================
    0x66: v66(0x5c975abb) = CONST 
    0x6b: v6b = EQ v66(0x5c975abb), v12
    0x3160c: v3160c(0x4060c) = CONST 
    0x3162c: JUMPI v3160c(0x4060c), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x4100c]
    =================================
    0x71: v71(0x65ed50e9) = CONST 
    0x76: v76 = EQ v71(0x65ed50e9), v12
    0x3200c: v3200c(0x4100c) = CONST 
    0x3202c: JUMPI v3200c(0x4100c), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x41a0c]
    =================================
    0x7c: v7c(0x70a08231) = CONST 
    0x81: v81 = EQ v7c(0x70a08231), v12
    0x32a0c: v32a0c(0x41a0c) = CONST 
    0x32a2c: JUMPI v32a0c(0x41a0c), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x4240c]
    =================================
    0x87: v87(0x7b46b80b) = CONST 
    0x8c: v8c = EQ v87(0x7b46b80b), v12
    0x3340c: v3340c(0x4240c) = CONST 
    0x3342c: JUMPI v3340c(0x4240c), v8c

    Begin block 0x91
    prev=[0x86], succ=[0x9c, 0x42e0c]
    =================================
    0x92: v92(0x8456cb59) = CONST 
    0x97: v97 = EQ v92(0x8456cb59), v12
    0x33e0c: v33e0c(0x42e0c) = CONST 
    0x33e2c: JUMPI v33e0c(0x42e0c), v97

    Begin block 0x9c
    prev=[0x91], succ=[]
    =================================
    0x9c: v9c(0x114) = CONST 
    0x9f: JUMP v9c(0x114)

    Begin block 0x42e0c
    prev=[0x91], succ=[]
    =================================
    0x42e2c: v42e2c(0x57e) = CONST 
    0x42e4c: CALLPRIVATE v42e2c(0x57e)

    Begin block 0x4240c
    prev=[0x86], succ=[]
    =================================
    0x4242c: v4242c(0x50b) = CONST 
    0x4244c: CALLPRIVATE v4242c(0x50b)

    Begin block 0x41a0c
    prev=[0x7b], succ=[]
    =================================
    0x41a2c: v41a2c(0x4a6) = CONST 
    0x41a4c: CALLPRIVATE v41a2c(0x4a6)

    Begin block 0x4100c
    prev=[0x70], succ=[]
    =================================
    0x4102c: v4102c(0x44f) = CONST 
    0x4104c: CALLPRIVATE v4102c(0x44f)

    Begin block 0x4060c
    prev=[0x64], succ=[]
    =================================
    0x4062c: v4062c(0x420) = CONST 
    0x4064c: CALLPRIVATE v4062c(0x420)

    Begin block 0xa0
    prev=[0xd], succ=[0xac, 0xe7]
    =================================
    0xa2: va2(0x24bce60c) = CONST 
    0xa7: va7 = GT va2(0x24bce60c), v12
    0xa8: va8(0xe7) = CONST 
    0xab: JUMPI va8(0xe7), va7

    Begin block 0xac
    prev=[0xa0], succ=[0xb7, 0x3d40c]
    =================================
    0xad: vad(0x24bce60c) = CONST 
    0xb2: vb2 = EQ vad(0x24bce60c), v12
    0x3480c: v3480c(0x3d40c) = CONST 
    0x3482c: JUMPI v3480c(0x3d40c), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x3de0c]
    =================================
    0xb8: vb8(0x313ce567) = CONST 
    0xbd: vbd = EQ vb8(0x313ce567), v12
    0x3520c: v3520c(0x3de0c) = CONST 
    0x3522c: JUMPI v3520c(0x3de0c), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x3e80c]
    =================================
    0xc3: vc3(0x3bed33ce) = CONST 
    0xc8: vc8 = EQ vc3(0x3bed33ce), v12
    0x35c0c: v35c0c(0x3e80c) = CONST 
    0x35c2c: JUMPI v35c0c(0x3e80c), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0xd8, 0x3f20c]
    =================================
    0xce: vce(0x3f4ba83a) = CONST 
    0xd3: vd3 = EQ vce(0x3f4ba83a), v12
    0x3660c: v3660c(0x3f20c) = CONST 
    0x3662c: JUMPI v3660c(0x3f20c), vd3

    Begin block 0xd8
    prev=[0xcd], succ=[0xe3, 0x3fc0c]
    =================================
    0xd9: vd9(0x42966c68) = CONST 
    0xde: vde = EQ vd9(0x42966c68), v12
    0x3700c: v3700c(0x3fc0c) = CONST 
    0x3702c: JUMPI v3700c(0x3fc0c), vde

    Begin block 0xe3
    prev=[0xd8], succ=[]
    =================================
    0xe3: ve3(0x114) = CONST 
    0xe6: JUMP ve3(0x114)

    Begin block 0x3fc0c
    prev=[0xd8], succ=[]
    =================================
    0x3fc2c: v3fc2c(0x3cd) = CONST 
    0x3fc4c: CALLPRIVATE v3fc2c(0x3cd)

    Begin block 0x3f20c
    prev=[0xcd], succ=[]
    =================================
    0x3f22c: v3f22c(0x3b6) = CONST 
    0x3f24c: CALLPRIVATE v3f22c(0x3b6)

    Begin block 0x3e80c
    prev=[0xc2], succ=[]
    =================================
    0x3e82c: v3e82c(0x37b) = CONST 
    0x3e84c: CALLPRIVATE v3e82c(0x37b)

    Begin block 0x3de0c
    prev=[0xb7], succ=[]
    =================================
    0x3de2c: v3de2c(0x34a) = CONST 
    0x3de4c: CALLPRIVATE v3de2c(0x34a)

    Begin block 0x3d40c
    prev=[0xac], succ=[]
    =================================
    0x3d42c: v3d42c(0x2d7) = CONST 
    0x3d44c: CALLPRIVATE v3d42c(0x2d7)

    Begin block 0xe7
    prev=[0xa0], succ=[0xf3, 0x3ac0c]
    =================================
    0xe9: ve9(0x6fdde03) = CONST 
    0xee: vee = EQ ve9(0x6fdde03), v12
    0x37a0c: v37a0c(0x3ac0c) = CONST 
    0x37a2c: JUMPI v37a0c(0x3ac0c), vee

    Begin block 0xf3
    prev=[0xe7], succ=[0xfe, 0x3b60c]
    =================================
    0xf4: vf4(0x95ea7b3) = CONST 
    0xf9: vf9 = EQ vf4(0x95ea7b3), v12
    0x3840c: v3840c(0x3b60c) = CONST 
    0x3842c: JUMPI v3840c(0x3b60c), vf9

    Begin block 0xfe
    prev=[0xf3], succ=[0x109, 0x3c00c]
    =================================
    0xff: vff(0x18160ddd) = CONST 
    0x104: v104 = EQ vff(0x18160ddd), v12
    0x38e0c: v38e0c(0x3c00c) = CONST 
    0x38e2c: JUMPI v38e0c(0x3c00c), v104

    Begin block 0x109
    prev=[0xfe], succ=[0x3a20c, 0x3ca0c]
    =================================
    0x10a: v10a(0x23b872dd) = CONST 
    0x10f: v10f = EQ v10a(0x23b872dd), v12
    0x3980c: v3980c(0x3ca0c) = CONST 
    0x3982c: JUMPI v3980c(0x3ca0c), v10f

    Begin block 0x3a20c
    prev=[0x0, 0x109], succ=[]
    =================================
    0x3a22c: v3a22c(0x114) = CONST 
    0x3a24c: CALLPRIVATE v3a22c(0x114)

    Begin block 0x3ca0c
    prev=[0x109], succ=[]
    =================================
    0x3ca2c: v3ca2c(0x244) = CONST 
    0x3ca4c: CALLPRIVATE v3ca2c(0x244)

    Begin block 0x3c00c
    prev=[0xfe], succ=[]
    =================================
    0x3c02c: v3c02c(0x219) = CONST 
    0x3c04c: CALLPRIVATE v3c02c(0x219)

    Begin block 0x3b60c
    prev=[0xf3], succ=[]
    =================================
    0x3b62c: v3b62c(0x1a6) = CONST 
    0x3b64c: CALLPRIVATE v3b62c(0x1a6)

    Begin block 0x3ac0c
    prev=[0xe7], succ=[]
    =================================
    0x3ac2c: v3ac2c(0x116) = CONST 
    0x3ac4c: CALLPRIVATE v3ac2c(0x116)

}

function fallback()() public {
    Begin block 0x114
    prev=[], succ=[]
    =================================
    0x115: STOP 

}

function name()() public {
    Begin block 0x116
    prev=[], succ=[0x11e, 0x122]
    =================================
    0x117: v117 = CALLVALUE 
    0x119: v119 = ISZERO v117
    0x11a: v11a(0x122) = CONST 
    0x11d: JUMPI v11a(0x122), v119

    Begin block 0x11e
    prev=[0x116], succ=[]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x121: REVERT v11e(0x0), v11e(0x0)

    Begin block 0x122
    prev=[0x116], succ=[0x12b]
    =================================
    0x124: v124(0x12b) = CONST 
    0x127: v127(0x7d9) = CONST 
    0x12a: v12a_0, v12a_1 = CALLPRIVATE v127(0x7d9), v124(0x12b)

    Begin block 0x12b
    prev=[0x122], succ=[0x150]
    =================================
    0x12c: v12c(0x40) = CONST 
    0x12e: v12e = MLOAD v12c(0x40)
    0x131: v131(0x20) = CONST 
    0x133: v133 = ADD v131(0x20), v12e
    0x136: v136 = SUB v133, v12e
    0x138: MSTORE v12e, v136
    0x13c: v13c = MLOAD v12a_0
    0x13e: MSTORE v133, v13c
    0x13f: v13f(0x20) = CONST 
    0x141: v141 = ADD v13f(0x20), v133
    0x145: v145 = MLOAD v12a_0
    0x147: v147(0x20) = CONST 
    0x149: v149 = ADD v147(0x20), v12a_0
    0x14e: v14e(0x0) = CONST 
    0x47e6: v47e6(0x150) = CONST 
    0x4806: JUMP v47e6(0x150)

    Begin block 0x150
    prev=[0x12b, 0x159], succ=[0x159, 0x16b]
    =================================
    0x150_0x0: v150_0 = PHI v14e(0x0), v164
    0x153: v153 = LT v150_0, v145
    0x154: v154 = ISZERO v153
    0x155: v155(0x16b) = CONST 
    0x158: JUMPI v155(0x16b), v154

    Begin block 0x159
    prev=[0x150], succ=[0x150]
    =================================
    0x159_0x0: v159_0 = PHI v14e(0x0), v164
    0x15b: v15b = ADD v149, v159_0
    0x15c: v15c = MLOAD v15b
    0x15f: v15f = ADD v141, v159_0
    0x160: MSTORE v15f, v15c
    0x161: v161(0x20) = CONST 
    0x164: v164 = ADD v159_0, v161(0x20)
    0x167: v167(0x150) = CONST 
    0x16a: JUMP v167(0x150)

    Begin block 0x16b
    prev=[0x150], succ=[0x17f, 0x198]
    =================================
    0x174: v174 = ADD v145, v141
    0x176: v176(0x1f) = CONST 
    0x178: v178 = AND v176(0x1f), v145
    0x17a: v17a = ISZERO v178
    0x17b: v17b(0x198) = CONST 
    0x17e: JUMPI v17b(0x198), v17a

    Begin block 0x17f
    prev=[0x16b], succ=[0x198]
    =================================
    0x181: v181 = SUB v174, v178
    0x183: v183 = MLOAD v181
    0x184: v184(0x1) = CONST 
    0x187: v187(0x20) = CONST 
    0x189: v189 = SUB v187(0x20), v178
    0x18a: v18a(0x100) = CONST 
    0x18d: v18d = EXP v18a(0x100), v189
    0x18e: v18e = SUB v18d, v184(0x1)
    0x18f: v18f = NOT v18e
    0x190: v190 = AND v18f, v183
    0x192: MSTORE v181, v190
    0x193: v193(0x20) = CONST 
    0x195: v195 = ADD v193(0x20), v181
    0x51e6: v51e6(0x198) = CONST 
    0x5206: JUMP v51e6(0x198)

    Begin block 0x198
    prev=[0x16b, 0x17f], succ=[]
    =================================
    0x198_0x1: v198_1 = PHI v174, v195
    0x19e: v19e(0x40) = CONST 
    0x1a0: v1a0 = MLOAD v19e(0x40)
    0x1a3: v1a3 = SUB v198_1, v1a0
    0x1a5: RETURN v1a0, v1a3

}

function 0x13d9(v13d9arg0, v13d9arg1) private {
    Begin block 0x13d9
    prev=[], succ=[0x142f, 0x149c]
    =================================
    0x13da: v13da(0x2) = CONST 
    0x13dc: v13dc(0x1) = CONST 
    0x13df: v13df = SLOAD v13da(0x2)
    0x13e1: v13e1(0x100) = CONST 
    0x13e4: v13e4(0x100) = EXP v13e1(0x100), v13dc(0x1)
    0x13e6: v13e6 = DIV v13df, v13e4(0x100)
    0x13e7: v13e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fc: v13fc = AND v13e7(0xffffffffffffffffffffffffffffffffffffffff), v13e6
    0x13fd: v13fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1412: v1412 = AND v13fd(0xffffffffffffffffffffffffffffffffffffffff), v13fc
    0x1413: v1413 = CALLER 
    0x1414: v1414(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1429: v1429 = AND v1414(0xffffffffffffffffffffffffffffffffffffffff), v1413
    0x142a: v142a = EQ v1429, v1412
    0x142b: v142b(0x149c) = CONST 
    0x142e: JUMPI v142b(0x149c), v142a

    Begin block 0x142f
    prev=[0x13d9], succ=[]
    =================================
    0x142f: v142f(0x40) = CONST 
    0x1431: v1431 = MLOAD v142f(0x40)
    0x1432: v1432(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1454: MSTORE v1431, v1432(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1455: v1455(0x4) = CONST 
    0x1457: v1457 = ADD v1455(0x4), v1431
    0x145a: v145a(0x20) = CONST 
    0x145c: v145c = ADD v145a(0x20), v1457
    0x145f: v145f = SUB v145c, v1457
    0x1461: MSTORE v1457, v145f
    0x1462: v1462(0xd) = CONST 
    0x1465: MSTORE v145c, v1462(0xd)
    0x1466: v1466(0x20) = CONST 
    0x1468: v1468 = ADD v1466(0x20), v145c
    0x146a: v146a(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000) = CONST 
    0x148c: MSTORE v1468, v146a(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000)
    0x148e: v148e(0x20) = CONST 
    0x1490: v1490 = ADD v148e(0x20), v1468
    0x1494: v1494(0x40) = CONST 
    0x1496: v1496 = MLOAD v1494(0x40)
    0x1499: v1499 = SUB v1490, v1496
    0x149b: REVERT v1496, v1499

    Begin block 0x149c
    prev=[0x13d9], succ=[0x14fb, 0x1504]
    =================================
    0x149d: v149d(0x2) = CONST 
    0x149f: v149f(0x1) = CONST 
    0x14a2: v14a2 = SLOAD v149d(0x2)
    0x14a4: v14a4(0x100) = CONST 
    0x14a7: v14a7(0x100) = EXP v14a4(0x100), v149f(0x1)
    0x14a9: v14a9 = DIV v14a2, v14a7(0x100)
    0x14aa: v14aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14bf: v14bf = AND v14aa(0xffffffffffffffffffffffffffffffffffffffff), v14a9
    0x14c0: v14c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d5: v14d5 = AND v14c0(0xffffffffffffffffffffffffffffffffffffffff), v14bf
    0x14d6: v14d6(0x8fc) = CONST 
    0x14dc: v14dc = ISZERO v13d9arg0
    0x14dd: v14dd = MUL v14dc, v14d6(0x8fc)
    0x14df: v14df(0x40) = CONST 
    0x14e1: v14e1 = MLOAD v14df(0x40)
    0x14e2: v14e2(0x0) = CONST 
    0x14e4: v14e4(0x40) = CONST 
    0x14e6: v14e6 = MLOAD v14e4(0x40)
    0x14e9: v14e9 = SUB v14e1, v14e6
    0x14ee: v14ee = CALL v14dd, v14d5, v13d9arg0, v14e6, v14e9, v14e6, v14e2(0x0)
    0x14f4: v14f4 = ISZERO v14ee
    0x14f6: v14f6 = ISZERO v14f4
    0x14f7: v14f7(0x1504) = CONST 
    0x14fa: JUMPI v14f7(0x1504), v14f6

    Begin block 0x14fb
    prev=[0x149c], succ=[]
    =================================
    0x14fb: v14fb = RETURNDATASIZE 
    0x14fc: v14fc(0x0) = CONST 
    0x14ff: RETURNDATACOPY v14fc(0x0), v14fc(0x0), v14fb
    0x1500: v1500 = RETURNDATASIZE 
    0x1501: v1501(0x0) = CONST 
    0x1503: REVERT v1501(0x0), v1500

    Begin block 0x1504
    prev=[0x149c], succ=[]
    =================================
    0x1507: RETURNPRIVATE v13d9arg1

}

function approve(address,uint256)() public {
    Begin block 0x1a6
    prev=[], succ=[0x1ae, 0x1b2]
    =================================
    0x1a7: v1a7 = CALLVALUE 
    0x1a9: v1a9 = ISZERO v1a7
    0x1aa: v1aa(0x1b2) = CONST 
    0x1ad: JUMPI v1aa(0x1b2), v1a9

    Begin block 0x1ae
    prev=[0x1a6], succ=[]
    =================================
    0x1ae: v1ae(0x0) = CONST 
    0x1b1: REVERT v1ae(0x0), v1ae(0x0)

    Begin block 0x1b2
    prev=[0x1a6], succ=[0x1c5, 0x1c9]
    =================================
    0x1b4: v1b4(0x1ff) = CONST 
    0x1b7: v1b7(0x4) = CONST 
    0x1ba: v1ba = CALLDATASIZE 
    0x1bb: v1bb = SUB v1ba, v1b7(0x4)
    0x1bc: v1bc(0x40) = CONST 
    0x1bf: v1bf = LT v1bb, v1bc(0x40)
    0x1c0: v1c0 = ISZERO v1bf
    0x1c1: v1c1(0x1c9) = CONST 
    0x1c4: JUMPI v1c1(0x1c9), v1c0

    Begin block 0x1c5
    prev=[0x1b2], succ=[]
    =================================
    0x1c5: v1c5(0x0) = CONST 
    0x1c8: REVERT v1c5(0x0), v1c5(0x0)

    Begin block 0x1c9
    prev=[0x1b2], succ=[0x877]
    =================================
    0x1cb: v1cb = ADD v1b7(0x4), v1bb
    0x1cf: v1cf = CALLDATALOAD v1b7(0x4)
    0x1d0: v1d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e5: v1e5 = AND v1d0(0xffffffffffffffffffffffffffffffffffffffff), v1cf
    0x1e7: v1e7(0x20) = CONST 
    0x1e9: v1e9 = ADD v1e7(0x20), v1b7(0x4)
    0x1ef: v1ef = CALLDATALOAD v1e9
    0x1f1: v1f1(0x20) = CONST 
    0x1f3: v1f3 = ADD v1f1(0x20), v1e9
    0x1fb: v1fb(0x877) = CONST 
    0x1fe: JUMP v1fb(0x877)

    Begin block 0x877
    prev=[0x1c9], succ=[0x88f, 0x8fc]
    =================================
    0x878: v878(0x0) = CONST 
    0x87a: v87a(0x3) = CONST 
    0x87c: v87c(0x14) = CONST 
    0x87f: v87f = SLOAD v87a(0x3)
    0x881: v881(0x100) = CONST 
    0x884: v884(0x10000000000000000000000000000000000000000) = EXP v881(0x100), v87c(0x14)
    0x886: v886 = DIV v87f, v884(0x10000000000000000000000000000000000000000)
    0x887: v887(0xff) = CONST 
    0x889: v889 = AND v887(0xff), v886
    0x88a: v88a = ISZERO v889
    0x88b: v88b(0x8fc) = CONST 
    0x88e: JUMPI v88b(0x8fc), v88a

    Begin block 0x88f
    prev=[0x877], succ=[]
    =================================
    0x88f: v88f(0x40) = CONST 
    0x891: v891 = MLOAD v88f(0x40)
    0x892: v892(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x8b4: MSTORE v891, v892(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x8b5: v8b5(0x4) = CONST 
    0x8b7: v8b7 = ADD v8b5(0x4), v891
    0x8ba: v8ba(0x20) = CONST 
    0x8bc: v8bc = ADD v8ba(0x20), v8b7
    0x8bf: v8bf = SUB v8bc, v8b7
    0x8c1: MSTORE v8b7, v8bf
    0x8c2: v8c2(0x12) = CONST 
    0x8c5: MSTORE v8bc, v8c2(0x12)
    0x8c6: v8c6(0x20) = CONST 
    0x8c8: v8c8 = ADD v8c6(0x20), v8bc
    0x8ca: v8ca(0x636f6e7472616374206973207061757365640000000000000000000000000000) = CONST 
    0x8ec: MSTORE v8c8, v8ca(0x636f6e7472616374206973207061757365640000000000000000000000000000)
    0x8ee: v8ee(0x20) = CONST 
    0x8f0: v8f0 = ADD v8ee(0x20), v8c8
    0x8f4: v8f4(0x40) = CONST 
    0x8f6: v8f6 = MLOAD v8f4(0x40)
    0x8f9: v8f9 = SUB v8f0, v8f6
    0x8fb: REVERT v8f6, v8f9

    Begin block 0x8fc
    prev=[0x877], succ=[0x905, 0x909]
    =================================
    0x8fd: v8fd(0x0) = CONST 
    0x900: v900 = GT v1ef, v8fd(0x0)
    0x901: v901(0x909) = CONST 
    0x904: JUMPI v901(0x909), v900

    Begin block 0x905
    prev=[0x8fc], succ=[]
    =================================
    0x905: v905(0x0) = CONST 
    0x908: REVERT v905(0x0), v905(0x0)

    Begin block 0x909
    prev=[0x8fc], succ=[0x1ff]
    =================================
    0x90b: v90b(0x6) = CONST 
    0x90d: v90d(0x0) = CONST 
    0x90f: v90f = CALLER 
    0x910: v910(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x925: v925 = AND v910(0xffffffffffffffffffffffffffffffffffffffff), v90f
    0x926: v926(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93b: v93b = AND v926(0xffffffffffffffffffffffffffffffffffffffff), v925
    0x93d: MSTORE v90d(0x0), v93b
    0x93e: v93e(0x20) = CONST 
    0x940: v940(0x20) = ADD v93e(0x20), v90d(0x0)
    0x943: MSTORE v940(0x20), v90b(0x6)
    0x944: v944(0x20) = CONST 
    0x946: v946(0x40) = ADD v944(0x20), v940(0x20)
    0x947: v947(0x0) = CONST 
    0x949: v949 = SHA3 v947(0x0), v946(0x40)
    0x94a: v94a(0x0) = CONST 
    0x94d: v94d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x962: v962 = AND v94d(0xffffffffffffffffffffffffffffffffffffffff), v1e5
    0x963: v963(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x978: v978 = AND v963(0xffffffffffffffffffffffffffffffffffffffff), v962
    0x97a: MSTORE v94a(0x0), v978
    0x97b: v97b(0x20) = CONST 
    0x97d: v97d(0x20) = ADD v97b(0x20), v94a(0x0)
    0x980: MSTORE v97d(0x20), v949
    0x981: v981(0x20) = CONST 
    0x983: v983(0x40) = ADD v981(0x20), v97d(0x20)
    0x984: v984(0x0) = CONST 
    0x986: v986 = SHA3 v984(0x0), v983(0x40)
    0x989: SSTORE v986, v1ef
    0x98c: v98c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a1: v9a1 = AND v98c(0xffffffffffffffffffffffffffffffffffffffff), v1e5
    0x9a2: v9a2 = CALLER 
    0x9a3: v9a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b8: v9b8 = AND v9a3(0xffffffffffffffffffffffffffffffffffffffff), v9a2
    0x9b9: v9b9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x9db: v9db(0x40) = CONST 
    0x9dd: v9dd = MLOAD v9db(0x40)
    0x9e1: MSTORE v9dd, v1ef
    0x9e2: v9e2(0x20) = CONST 
    0x9e4: v9e4 = ADD v9e2(0x20), v9dd
    0x9e8: v9e8(0x40) = CONST 
    0x9ea: v9ea = MLOAD v9e8(0x40)
    0x9ed: v9ed = SUB v9e4, v9ea
    0x9ef: LOG3 v9ea, v9ed, v9b9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v9b8, v9a1
    0x9f0: v9f0(0x1) = CONST 
    0x9f8: JUMP v1b4(0x1ff)

    Begin block 0x1ff
    prev=[0x909], succ=[]
    =================================
    0x200: v200(0x40) = CONST 
    0x202: v202 = MLOAD v200(0x40)
    0x205: v205 = ISZERO v9f0(0x1)
    0x206: v206 = ISZERO v205
    0x207: v207 = ISZERO v206
    0x208: v208 = ISZERO v207
    0x20a: MSTORE v202, v208
    0x20b: v20b(0x20) = CONST 
    0x20d: v20d = ADD v20b(0x20), v202
    0x211: v211(0x40) = CONST 
    0x213: v213 = MLOAD v211(0x40)
    0x216: v216 = SUB v20d, v213
    0x218: RETURN v213, v216

}

function 0x1e83(v1e83arg0) private {
    Begin block 0x1e83
    prev=[], succ=[0x1ed3, 0x16c7a]
    =================================
    0x1e84: v1e84(0x1) = CONST 
    0x1e87: v1e87 = SLOAD v1e84(0x1)
    0x1e88: v1e88(0x1) = CONST 
    0x1e8b: v1e8b(0x1) = CONST 
    0x1e8d: v1e8d = AND v1e8b(0x1), v1e87
    0x1e8e: v1e8e = ISZERO v1e8d
    0x1e8f: v1e8f(0x100) = CONST 
    0x1e92: v1e92 = MUL v1e8f(0x100), v1e8e
    0x1e93: v1e93 = SUB v1e92, v1e88(0x1)
    0x1e94: v1e94 = AND v1e93, v1e87
    0x1e95: v1e95(0x2) = CONST 
    0x1e98: v1e98 = DIV v1e94, v1e95(0x2)
    0x1e9a: v1e9a(0x1f) = CONST 
    0x1e9c: v1e9c = ADD v1e9a(0x1f), v1e98
    0x1e9d: v1e9d(0x20) = CONST 
    0x1ea1: v1ea1 = DIV v1e9c, v1e9d(0x20)
    0x1ea2: v1ea2 = MUL v1ea1, v1e9d(0x20)
    0x1ea3: v1ea3(0x20) = CONST 
    0x1ea5: v1ea5 = ADD v1ea3(0x20), v1ea2
    0x1ea6: v1ea6(0x40) = CONST 
    0x1ea8: v1ea8 = MLOAD v1ea6(0x40)
    0x1eab: v1eab = ADD v1ea8, v1ea5
    0x1eac: v1eac(0x40) = CONST 
    0x1eae: MSTORE v1eac(0x40), v1eab
    0x1eb5: MSTORE v1ea8, v1e98
    0x1eb6: v1eb6(0x20) = CONST 
    0x1eb8: v1eb8 = ADD v1eb6(0x20), v1ea8
    0x1ebb: v1ebb = SLOAD v1e84(0x1)
    0x1ebc: v1ebc(0x1) = CONST 
    0x1ebf: v1ebf(0x1) = CONST 
    0x1ec1: v1ec1 = AND v1ebf(0x1), v1ebb
    0x1ec2: v1ec2 = ISZERO v1ec1
    0x1ec3: v1ec3(0x100) = CONST 
    0x1ec6: v1ec6 = MUL v1ec3(0x100), v1ec2
    0x1ec7: v1ec7 = SUB v1ec6, v1ebc(0x1)
    0x1ec8: v1ec8 = AND v1ec7, v1ebb
    0x1ec9: v1ec9(0x2) = CONST 
    0x1ecc: v1ecc = DIV v1ec8, v1ec9(0x2)
    0x1ece: v1ece = ISZERO v1ecc
    0x1ecf: v1ecf(0x16c7a) = CONST 
    0x1ed2: JUMPI v1ecf(0x16c7a), v1ece

    Begin block 0x1ed3
    prev=[0x1e83], succ=[0x1edb, 0x1eee]
    =================================
    0x1ed4: v1ed4(0x1f) = CONST 
    0x1ed6: v1ed6 = LT v1ed4(0x1f), v1ecc
    0x1ed7: v1ed7(0x1eee) = CONST 
    0x1eda: JUMPI v1ed7(0x1eee), v1ed6

    Begin block 0x1edb
    prev=[0x1ed3], succ=[0x16ca1]
    =================================
    0x1edb: v1edb(0x100) = CONST 
    0x1ee0: v1ee0 = SLOAD v1e84(0x1)
    0x1ee1: v1ee1 = DIV v1ee0, v1edb(0x100)
    0x1ee2: v1ee2 = MUL v1ee1, v1edb(0x100)
    0x1ee4: MSTORE v1eb8, v1ee2
    0x1ee6: v1ee6(0x20) = CONST 
    0x1ee8: v1ee8 = ADD v1ee6(0x20), v1eb8
    0x1eea: v1eea(0x16ca1) = CONST 
    0x1eed: JUMP v1eea(0x16ca1)

    Begin block 0x16ca1
    prev=[0x1edb], succ=[]
    =================================
    0x16ca8: RETURNPRIVATE v1e83arg0, v1ea8, v1e83arg0

    Begin block 0x1eee
    prev=[0x1ed3], succ=[0x1efc]
    =================================
    0x1ef0: v1ef0 = ADD v1eb8, v1ecc
    0x1ef3: v1ef3(0x0) = CONST 
    0x1ef5: MSTORE v1ef3(0x0), v1e84(0x1)
    0x1ef6: v1ef6(0x20) = CONST 
    0x1ef8: v1ef8(0x0) = CONST 
    0x1efa: v1efa = SHA3 v1ef8(0x0), v1ef6(0x20)
    0xabe6: vabe6(0x1efc) = CONST 
    0xac06: JUMP vabe6(0x1efc)

    Begin block 0x1efc
    prev=[0x1eee, 0x1efc], succ=[0x1efc, 0x1f10]
    =================================
    0x1efc_0x0: v1efc_0 = PHI v1eb8, v1f08
    0x1efc_0x1: v1efc_1 = PHI v1efa, v1f04
    0x1efe: v1efe = SLOAD v1efc_1
    0x1f00: MSTORE v1efc_0, v1efe
    0x1f02: v1f02(0x1) = CONST 
    0x1f04: v1f04 = ADD v1f02(0x1), v1efc_1
    0x1f06: v1f06(0x20) = CONST 
    0x1f08: v1f08 = ADD v1f06(0x20), v1efc_0
    0x1f0b: v1f0b = GT v1ef0, v1f08
    0x1f0c: v1f0c(0x1efc) = CONST 
    0x1f0f: JUMPI v1f0c(0x1efc), v1f0b

    Begin block 0x1f10
    prev=[0x1efc], succ=[0x16cef]
    =================================
    0x1f12: v1f12 = SUB v1f08, v1ef0
    0x1f13: v1f13(0x1f) = CONST 
    0x1f15: v1f15 = AND v1f13(0x1f), v1f12
    0x1f17: v1f17 = ADD v1ef0, v1f15
    0xb5e6: vb5e6(0x16cef) = CONST 
    0xb606: JUMP vb5e6(0x16cef)

    Begin block 0x16cef
    prev=[0x1f10], succ=[]
    =================================
    0x16cf6: RETURNPRIVATE v1e83arg0, v1ea8, v1e83arg0

    Begin block 0x16c7a
    prev=[0x1e83], succ=[]
    =================================
    0x16c81: RETURNPRIVATE v1e83arg0, v1ea8, v1e83arg0

}

function totalSupply()() public {
    Begin block 0x219
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21a: v21a = CALLVALUE 
    0x21c: v21c = ISZERO v21a
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x219], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x219], succ=[0x9f9]
    =================================
    0x227: v227(0x22e) = CONST 
    0x22a: v22a(0x9f9) = CONST 
    0x22d: JUMP v22a(0x9f9)

    Begin block 0x9f9
    prev=[0x225], succ=[0x22e]
    =================================
    0x9fa: v9fa(0x4) = CONST 
    0x9fc: v9fc = SLOAD v9fa(0x4)
    0x9fe: JUMP v227(0x22e)

    Begin block 0x22e
    prev=[0x9f9], succ=[]
    =================================
    0x22f: v22f(0x40) = CONST 
    0x231: v231 = MLOAD v22f(0x40)
    0x235: MSTORE v231, v9fc
    0x236: v236(0x20) = CONST 
    0x238: v238 = ADD v236(0x20), v231
    0x23c: v23c(0x40) = CONST 
    0x23e: v23e = MLOAD v23c(0x40)
    0x241: v241 = SUB v238, v23e
    0x243: RETURN v23e, v241

}

function 0x233d(v233darg0, v233darg1, v233darg2) private {
    Begin block 0x233d
    prev=[], succ=[0x2348, 0x2349]
    =================================
    0x233e: v233e(0x0) = CONST 
    0x2342: v2342 = GT v233darg0, v233darg1
    0x2343: v2343 = ISZERO v2342
    0x2344: v2344(0x2349) = CONST 
    0x2347: JUMPI v2344(0x2349), v2343

    Begin block 0x2348
    prev=[0x233d], succ=[]
    =================================
    0x2348: THROW 

    Begin block 0x2349
    prev=[0x233d], succ=[]
    =================================
    0x234c: v234c = SUB v233darg1, v233darg0
    0x2353: RETURNPRIVATE v233darg2, v234c

}

function 0x2354(v2354arg0, v2354arg1, v2354arg2) private {
    Begin block 0x2354
    prev=[], succ=[0x2365, 0x2366]
    =================================
    0x2355: v2355(0x0) = CONST 
    0x235a: v235a = ADD v2354arg1, v2354arg0
    0x235f: v235f = LT v235a, v2354arg1
    0x2360: v2360 = ISZERO v235f
    0x2361: v2361(0x2366) = CONST 
    0x2364: JUMPI v2361(0x2366), v2360

    Begin block 0x2365
    prev=[0x2354], succ=[]
    =================================
    0x2365: THROW 

    Begin block 0x2366
    prev=[0x2354], succ=[]
    =================================
    0x236f: RETURNPRIVATE v2354arg2, v235a

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x244
    prev=[], succ=[0x24c, 0x250]
    =================================
    0x245: v245 = CALLVALUE 
    0x247: v247 = ISZERO v245
    0x248: v248(0x250) = CONST 
    0x24b: JUMPI v248(0x250), v247

    Begin block 0x24c
    prev=[0x244], succ=[]
    =================================
    0x24c: v24c(0x0) = CONST 
    0x24f: REVERT v24c(0x0), v24c(0x0)

    Begin block 0x250
    prev=[0x244], succ=[0x263, 0x267]
    =================================
    0x252: v252(0x2bd) = CONST 
    0x255: v255(0x4) = CONST 
    0x258: v258 = CALLDATASIZE 
    0x259: v259 = SUB v258, v255(0x4)
    0x25a: v25a(0x60) = CONST 
    0x25d: v25d = LT v259, v25a(0x60)
    0x25e: v25e = ISZERO v25d
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x250], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x250], succ=[0x9ff]
    =================================
    0x269: v269 = ADD v255(0x4), v259
    0x26d: v26d = CALLDATALOAD v255(0x4)
    0x26e: v26e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x283: v283 = AND v26e(0xffffffffffffffffffffffffffffffffffffffff), v26d
    0x285: v285(0x20) = CONST 
    0x287: v287 = ADD v285(0x20), v255(0x4)
    0x28d: v28d = CALLDATALOAD v287
    0x28e: v28e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a3: v2a3 = AND v28e(0xffffffffffffffffffffffffffffffffffffffff), v28d
    0x2a5: v2a5(0x20) = CONST 
    0x2a7: v2a7 = ADD v2a5(0x20), v287
    0x2ad: v2ad = CALLDATALOAD v2a7
    0x2af: v2af(0x20) = CONST 
    0x2b1: v2b1 = ADD v2af(0x20), v2a7
    0x2b9: v2b9(0x9ff) = CONST 
    0x2bc: JUMP v2b9(0x9ff)

    Begin block 0x9ff
    prev=[0x267], succ=[0xa17, 0xa84]
    =================================
    0xa00: va00(0x0) = CONST 
    0xa02: va02(0x3) = CONST 
    0xa04: va04(0x14) = CONST 
    0xa07: va07 = SLOAD va02(0x3)
    0xa09: va09(0x100) = CONST 
    0xa0c: va0c(0x10000000000000000000000000000000000000000) = EXP va09(0x100), va04(0x14)
    0xa0e: va0e = DIV va07, va0c(0x10000000000000000000000000000000000000000)
    0xa0f: va0f(0xff) = CONST 
    0xa11: va11 = AND va0f(0xff), va0e
    0xa12: va12 = ISZERO va11
    0xa13: va13(0xa84) = CONST 
    0xa16: JUMPI va13(0xa84), va12

    Begin block 0xa17
    prev=[0x9ff], succ=[]
    =================================
    0xa17: va17(0x40) = CONST 
    0xa19: va19 = MLOAD va17(0x40)
    0xa1a: va1a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xa3c: MSTORE va19, va1a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xa3d: va3d(0x4) = CONST 
    0xa3f: va3f = ADD va3d(0x4), va19
    0xa42: va42(0x20) = CONST 
    0xa44: va44 = ADD va42(0x20), va3f
    0xa47: va47 = SUB va44, va3f
    0xa49: MSTORE va3f, va47
    0xa4a: va4a(0x12) = CONST 
    0xa4d: MSTORE va44, va4a(0x12)
    0xa4e: va4e(0x20) = CONST 
    0xa50: va50 = ADD va4e(0x20), va44
    0xa52: va52(0x636f6e7472616374206973207061757365640000000000000000000000000000) = CONST 
    0xa74: MSTORE va50, va52(0x636f6e7472616374206973207061757365640000000000000000000000000000)
    0xa76: va76(0x20) = CONST 
    0xa78: va78 = ADD va76(0x20), va50
    0xa7c: va7c(0x40) = CONST 
    0xa7e: va7e = MLOAD va7c(0x40)
    0xa81: va81 = SUB va78, va7e
    0xa83: REVERT va7e, va81

    Begin block 0xa84
    prev=[0x9ff], succ=[0xaba, 0xb0a]
    =================================
    0xa85: va85(0x0) = CONST 
    0xa87: va87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa9c: va9c(0x0) = AND va87(0xffffffffffffffffffffffffffffffffffffffff), va85(0x0)
    0xa9e: va9e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab3: vab3 = AND va9e(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xab4: vab4 = EQ vab3, va9c(0x0)
    0xab5: vab5 = ISZERO vab4
    0xab6: vab6(0xb0a) = CONST 
    0xab9: JUMPI vab6(0xb0a), vab5

    Begin block 0xaba
    prev=[0xa84], succ=[]
    =================================
    0xaba: vaba(0x40) = CONST 
    0xabc: vabc = MLOAD vaba(0x40)
    0xabd: vabd(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xadf: MSTORE vabc, vabd(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xae0: vae0(0x4) = CONST 
    0xae2: vae2 = ADD vae0(0x4), vabc
    0xae5: vae5(0x20) = CONST 
    0xae7: vae7 = ADD vae5(0x20), vae2
    0xaea: vaea = SUB vae7, vae2
    0xaec: MSTORE vae2, vaea
    0xaed: vaed(0x25) = CONST 
    0xaf0: MSTORE vae7, vaed(0x25)
    0xaf1: vaf1(0x20) = CONST 
    0xaf3: vaf3 = ADD vaf1(0x20), vae7
    0xaf5: vaf5(0x2397) = CONST 
    0xaf8: vaf8(0x25) = CONST 
    0xafb: CODECOPY vaf3, vaf5(0x2397), vaf8(0x25)
    0xafc: vafc(0x40) = CONST 
    0xafe: vafe = ADD vafc(0x40), vaf3
    0xb02: vb02(0x40) = CONST 
    0xb04: vb04 = MLOAD vb02(0x40)
    0xb07: vb07 = SUB vafe, vb04
    0xb09: REVERT vb04, vb07

    Begin block 0xb0a
    prev=[0xa84], succ=[0xb3e, 0xb42]
    =================================
    0xb0b: vb0b = CALLER 
    0xb0c: vb0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb21: vb21 = AND vb0c(0xffffffffffffffffffffffffffffffffffffffff), vb0b
    0xb23: vb23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb38: vb38 = AND vb23(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xb39: vb39 = EQ vb38, vb21
    0xb3a: vb3a(0xb42) = CONST 
    0xb3d: JUMPI vb3a(0xb42), vb39

    Begin block 0xb3e
    prev=[0xb0a], succ=[]
    =================================
    0xb3e: vb3e(0x0) = CONST 
    0xb41: REVERT vb3e(0x0), vb3e(0x0)

    Begin block 0xb42
    prev=[0xb0a], succ=[0xb4b, 0xb4f]
    =================================
    0xb43: vb43(0x0) = CONST 
    0xb46: vb46 = GT v2ad, vb43(0x0)
    0xb47: vb47(0xb4f) = CONST 
    0xb4a: JUMPI vb47(0xb4f), vb46

    Begin block 0xb4b
    prev=[0xb42], succ=[]
    =================================
    0xb4b: vb4b(0x0) = CONST 
    0xb4e: REVERT vb4b(0x0), vb4b(0x0)

    Begin block 0xb4f
    prev=[0xb42], succ=[0xb97, 0xbe7]
    =================================
    0xb51: vb51(0x5) = CONST 
    0xb53: vb53(0x0) = CONST 
    0xb56: vb56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6b: vb6b = AND vb56(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xb6c: vb6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb81: vb81 = AND vb6c(0xffffffffffffffffffffffffffffffffffffffff), vb6b
    0xb83: MSTORE vb53(0x0), vb81
    0xb84: vb84(0x20) = CONST 
    0xb86: vb86(0x20) = ADD vb84(0x20), vb53(0x0)
    0xb89: MSTORE vb86(0x20), vb51(0x5)
    0xb8a: vb8a(0x20) = CONST 
    0xb8c: vb8c(0x40) = ADD vb8a(0x20), vb86(0x20)
    0xb8d: vb8d(0x0) = CONST 
    0xb8f: vb8f = SHA3 vb8d(0x0), vb8c(0x40)
    0xb90: vb90 = SLOAD vb8f
    0xb91: vb91 = LT vb90, v2ad
    0xb92: vb92 = ISZERO vb91
    0xb93: vb93(0xbe7) = CONST 
    0xb96: JUMPI vb93(0xbe7), vb92

    Begin block 0xb97
    prev=[0xb4f], succ=[]
    =================================
    0xb97: vb97(0x40) = CONST 
    0xb99: vb99 = MLOAD vb97(0x40)
    0xb9a: vb9a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xbbc: MSTORE vb99, vb9a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xbbd: vbbd(0x4) = CONST 
    0xbbf: vbbf = ADD vbbd(0x4), vb99
    0xbc2: vbc2(0x20) = CONST 
    0xbc4: vbc4 = ADD vbc2(0x20), vbbf
    0xbc7: vbc7 = SUB vbc4, vbbf
    0xbc9: MSTORE vbbf, vbc7
    0xbca: vbca(0x26) = CONST 
    0xbcd: MSTORE vbc4, vbca(0x26)
    0xbce: vbce(0x20) = CONST 
    0xbd0: vbd0 = ADD vbce(0x20), vbc4
    0xbd2: vbd2(0x2371) = CONST 
    0xbd5: vbd5(0x26) = CONST 
    0xbd8: CODECOPY vbd0, vbd2(0x2371), vbd5(0x26)
    0xbd9: vbd9(0x40) = CONST 
    0xbdb: vbdb = ADD vbd9(0x40), vbd0
    0xbdf: vbdf(0x40) = CONST 
    0xbe1: vbe1 = MLOAD vbdf(0x40)
    0xbe4: vbe4 = SUB vbdb, vbe1
    0xbe6: REVERT vbe1, vbe4

    Begin block 0xbe7
    prev=[0xb4f], succ=[0xc70, 0xc74]
    =================================
    0xbe8: vbe8(0x5) = CONST 
    0xbea: vbea(0x0) = CONST 
    0xbed: vbed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc02: vc02 = AND vbed(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xc03: vc03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc18: vc18 = AND vc03(0xffffffffffffffffffffffffffffffffffffffff), vc02
    0xc1a: MSTORE vbea(0x0), vc18
    0xc1b: vc1b(0x20) = CONST 
    0xc1d: vc1d(0x20) = ADD vc1b(0x20), vbea(0x0)
    0xc20: MSTORE vc1d(0x20), vbe8(0x5)
    0xc21: vc21(0x20) = CONST 
    0xc23: vc23(0x40) = ADD vc21(0x20), vc1d(0x20)
    0xc24: vc24(0x0) = CONST 
    0xc26: vc26 = SHA3 vc24(0x0), vc23(0x40)
    0xc27: vc27 = SLOAD vc26
    0xc29: vc29(0x5) = CONST 
    0xc2b: vc2b(0x0) = CONST 
    0xc2e: vc2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc43: vc43 = AND vc2e(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xc44: vc44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc59: vc59 = AND vc44(0xffffffffffffffffffffffffffffffffffffffff), vc43
    0xc5b: MSTORE vc2b(0x0), vc59
    0xc5c: vc5c(0x20) = CONST 
    0xc5e: vc5e(0x20) = ADD vc5c(0x20), vc2b(0x0)
    0xc61: MSTORE vc5e(0x20), vc29(0x5)
    0xc62: vc62(0x20) = CONST 
    0xc64: vc64(0x40) = ADD vc62(0x20), vc5e(0x20)
    0xc65: vc65(0x0) = CONST 
    0xc67: vc67 = SHA3 vc65(0x0), vc64(0x40)
    0xc68: vc68 = SLOAD vc67
    0xc69: vc69 = ADD vc68, v2ad
    0xc6a: vc6a = LT vc69, vc27
    0xc6b: vc6b = ISZERO vc6a
    0xc6c: vc6c(0xc74) = CONST 
    0xc6f: JUMPI vc6c(0xc74), vc6b

    Begin block 0xc70
    prev=[0xbe7], succ=[]
    =================================
    0xc70: vc70(0x0) = CONST 
    0xc73: REVERT vc70(0x0), vc70(0x0)

    Begin block 0xc74
    prev=[0xbe7], succ=[0xcf9, 0xd66]
    =================================
    0xc75: vc75(0x6) = CONST 
    0xc77: vc77(0x0) = CONST 
    0xc7a: vc7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8f: vc8f = AND vc7a(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xc90: vc90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca5: vca5 = AND vc90(0xffffffffffffffffffffffffffffffffffffffff), vc8f
    0xca7: MSTORE vc77(0x0), vca5
    0xca8: vca8(0x20) = CONST 
    0xcaa: vcaa(0x20) = ADD vca8(0x20), vc77(0x0)
    0xcad: MSTORE vcaa(0x20), vc75(0x6)
    0xcae: vcae(0x20) = CONST 
    0xcb0: vcb0(0x40) = ADD vcae(0x20), vcaa(0x20)
    0xcb1: vcb1(0x0) = CONST 
    0xcb3: vcb3 = SHA3 vcb1(0x0), vcb0(0x40)
    0xcb4: vcb4(0x0) = CONST 
    0xcb6: vcb6 = CALLER 
    0xcb7: vcb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccc: vccc = AND vcb7(0xffffffffffffffffffffffffffffffffffffffff), vcb6
    0xccd: vccd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce2: vce2 = AND vccd(0xffffffffffffffffffffffffffffffffffffffff), vccc
    0xce4: MSTORE vcb4(0x0), vce2
    0xce5: vce5(0x20) = CONST 
    0xce7: vce7(0x20) = ADD vce5(0x20), vcb4(0x0)
    0xcea: MSTORE vce7(0x20), vcb3
    0xceb: vceb(0x20) = CONST 
    0xced: vced(0x40) = ADD vceb(0x20), vce7(0x20)
    0xcee: vcee(0x0) = CONST 
    0xcf0: vcf0 = SHA3 vcee(0x0), vced(0x40)
    0xcf1: vcf1 = SLOAD vcf0
    0xcf3: vcf3 = GT v2ad, vcf1
    0xcf4: vcf4 = ISZERO vcf3
    0xcf5: vcf5(0xd66) = CONST 
    0xcf8: JUMPI vcf5(0xd66), vcf4

    Begin block 0xcf9
    prev=[0xc74], succ=[]
    =================================
    0xcf9: vcf9(0x40) = CONST 
    0xcfb: vcfb = MLOAD vcf9(0x40)
    0xcfc: vcfc(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xd1e: MSTORE vcfb, vcfc(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xd1f: vd1f(0x4) = CONST 
    0xd21: vd21 = ADD vd1f(0x4), vcfb
    0xd24: vd24(0x20) = CONST 
    0xd26: vd26 = ADD vd24(0x20), vd21
    0xd29: vd29 = SUB vd26, vd21
    0xd2b: MSTORE vd21, vd29
    0xd2c: vd2c(0x19) = CONST 
    0xd2f: MSTORE vd26, vd2c(0x19)
    0xd30: vd30(0x20) = CONST 
    0xd32: vd32 = ADD vd30(0x20), vd26
    0xd34: vd34(0x66726f6d20616c6c6f77616e6365206e6f7420656e6f75676800000000000000) = CONST 
    0xd56: MSTORE vd32, vd34(0x66726f6d20616c6c6f77616e6365206e6f7420656e6f75676800000000000000)
    0xd58: vd58(0x20) = CONST 
    0xd5a: vd5a = ADD vd58(0x20), vd32
    0xd5e: vd5e(0x40) = CONST 
    0xd60: vd60 = MLOAD vd5e(0x40)
    0xd63: vd63 = SUB vd5a, vd60
    0xd65: REVERT vd60, vd63

    Begin block 0xd66
    prev=[0xc74], succ=[0xdaf]
    =================================
    0xd67: vd67(0xdaf) = CONST 
    0xd6a: vd6a(0x5) = CONST 
    0xd6c: vd6c(0x0) = CONST 
    0xd6f: vd6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd84: vd84 = AND vd6f(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xd85: vd85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9a: vd9a = AND vd85(0xffffffffffffffffffffffffffffffffffffffff), vd84
    0xd9c: MSTORE vd6c(0x0), vd9a
    0xd9d: vd9d(0x20) = CONST 
    0xd9f: vd9f(0x20) = ADD vd9d(0x20), vd6c(0x0)
    0xda2: MSTORE vd9f(0x20), vd6a(0x5)
    0xda3: vda3(0x20) = CONST 
    0xda5: vda5(0x40) = ADD vda3(0x20), vd9f(0x20)
    0xda6: vda6(0x0) = CONST 
    0xda8: vda8 = SHA3 vda6(0x0), vda5(0x40)
    0xda9: vda9 = SLOAD vda8
    0xdab: vdab(0x233d) = CONST 
    0xdae: vdae_0 = CALLPRIVATE vdab(0x233d), v2ad, vda9, vd67(0xdaf)

    Begin block 0xdaf
    prev=[0xd66], succ=[0xe3b]
    =================================
    0xdb0: vdb0(0x5) = CONST 
    0xdb2: vdb2(0x0) = CONST 
    0xdb5: vdb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdca: vdca = AND vdb5(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xdcb: vdcb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde0: vde0 = AND vdcb(0xffffffffffffffffffffffffffffffffffffffff), vdca
    0xde2: MSTORE vdb2(0x0), vde0
    0xde3: vde3(0x20) = CONST 
    0xde5: vde5(0x20) = ADD vde3(0x20), vdb2(0x0)
    0xde8: MSTORE vde5(0x20), vdb0(0x5)
    0xde9: vde9(0x20) = CONST 
    0xdeb: vdeb(0x40) = ADD vde9(0x20), vde5(0x20)
    0xdec: vdec(0x0) = CONST 
    0xdee: vdee = SHA3 vdec(0x0), vdeb(0x40)
    0xdf1: SSTORE vdee, vdae_0
    0xdf3: vdf3(0xe3b) = CONST 
    0xdf6: vdf6(0x5) = CONST 
    0xdf8: vdf8(0x0) = CONST 
    0xdfb: vdfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe10: ve10 = AND vdfb(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xe11: ve11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe26: ve26 = AND ve11(0xffffffffffffffffffffffffffffffffffffffff), ve10
    0xe28: MSTORE vdf8(0x0), ve26
    0xe29: ve29(0x20) = CONST 
    0xe2b: ve2b(0x20) = ADD ve29(0x20), vdf8(0x0)
    0xe2e: MSTORE ve2b(0x20), vdf6(0x5)
    0xe2f: ve2f(0x20) = CONST 
    0xe31: ve31(0x40) = ADD ve2f(0x20), ve2b(0x20)
    0xe32: ve32(0x0) = CONST 
    0xe34: ve34 = SHA3 ve32(0x0), ve31(0x40)
    0xe35: ve35 = SLOAD ve34
    0xe37: ve37(0x2354) = CONST 
    0xe3a: ve3a_0 = CALLPRIVATE ve37(0x2354), v2ad, ve35, vdf3(0xe3b)

    Begin block 0xe3b
    prev=[0xdaf], succ=[0xf04]
    =================================
    0xe3c: ve3c(0x5) = CONST 
    0xe3e: ve3e(0x0) = CONST 
    0xe41: ve41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe56: ve56 = AND ve41(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xe57: ve57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6c: ve6c = AND ve57(0xffffffffffffffffffffffffffffffffffffffff), ve56
    0xe6e: MSTORE ve3e(0x0), ve6c
    0xe6f: ve6f(0x20) = CONST 
    0xe71: ve71(0x20) = ADD ve6f(0x20), ve3e(0x0)
    0xe74: MSTORE ve71(0x20), ve3c(0x5)
    0xe75: ve75(0x20) = CONST 
    0xe77: ve77(0x40) = ADD ve75(0x20), ve71(0x20)
    0xe78: ve78(0x0) = CONST 
    0xe7a: ve7a = SHA3 ve78(0x0), ve77(0x40)
    0xe7d: SSTORE ve7a, ve3a_0
    0xe7f: ve7f(0xf04) = CONST 
    0xe82: ve82(0x6) = CONST 
    0xe84: ve84(0x0) = CONST 
    0xe87: ve87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9c: ve9c = AND ve87(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xe9d: ve9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb2: veb2 = AND ve9d(0xffffffffffffffffffffffffffffffffffffffff), ve9c
    0xeb4: MSTORE ve84(0x0), veb2
    0xeb5: veb5(0x20) = CONST 
    0xeb7: veb7(0x20) = ADD veb5(0x20), ve84(0x0)
    0xeba: MSTORE veb7(0x20), ve82(0x6)
    0xebb: vebb(0x20) = CONST 
    0xebd: vebd(0x40) = ADD vebb(0x20), veb7(0x20)
    0xebe: vebe(0x0) = CONST 
    0xec0: vec0 = SHA3 vebe(0x0), vebd(0x40)
    0xec1: vec1(0x0) = CONST 
    0xec3: vec3 = CALLER 
    0xec4: vec4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed9: ved9 = AND vec4(0xffffffffffffffffffffffffffffffffffffffff), vec3
    0xeda: veda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeef: veef = AND veda(0xffffffffffffffffffffffffffffffffffffffff), ved9
    0xef1: MSTORE vec1(0x0), veef
    0xef2: vef2(0x20) = CONST 
    0xef4: vef4(0x20) = ADD vef2(0x20), vec1(0x0)
    0xef7: MSTORE vef4(0x20), vec0
    0xef8: vef8(0x20) = CONST 
    0xefa: vefa(0x40) = ADD vef8(0x20), vef4(0x20)
    0xefb: vefb(0x0) = CONST 
    0xefd: vefd = SHA3 vefb(0x0), vefa(0x40)
    0xefe: vefe = SLOAD vefd
    0xf00: vf00(0x233d) = CONST 
    0xf03: vf03_0 = CALLPRIVATE vf00(0x233d), v2ad, vefe, ve7f(0xf04)

    Begin block 0xf04
    prev=[0xe3b], succ=[0x2bd]
    =================================
    0xf05: vf05(0x6) = CONST 
    0xf07: vf07(0x0) = CONST 
    0xf0a: vf0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1f: vf1f = AND vf0a(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xf20: vf20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf35: vf35 = AND vf20(0xffffffffffffffffffffffffffffffffffffffff), vf1f
    0xf37: MSTORE vf07(0x0), vf35
    0xf38: vf38(0x20) = CONST 
    0xf3a: vf3a(0x20) = ADD vf38(0x20), vf07(0x0)
    0xf3d: MSTORE vf3a(0x20), vf05(0x6)
    0xf3e: vf3e(0x20) = CONST 
    0xf40: vf40(0x40) = ADD vf3e(0x20), vf3a(0x20)
    0xf41: vf41(0x0) = CONST 
    0xf43: vf43 = SHA3 vf41(0x0), vf40(0x40)
    0xf44: vf44(0x0) = CONST 
    0xf46: vf46 = CALLER 
    0xf47: vf47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5c: vf5c = AND vf47(0xffffffffffffffffffffffffffffffffffffffff), vf46
    0xf5d: vf5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf72: vf72 = AND vf5d(0xffffffffffffffffffffffffffffffffffffffff), vf5c
    0xf74: MSTORE vf44(0x0), vf72
    0xf75: vf75(0x20) = CONST 
    0xf77: vf77(0x20) = ADD vf75(0x20), vf44(0x0)
    0xf7a: MSTORE vf77(0x20), vf43
    0xf7b: vf7b(0x20) = CONST 
    0xf7d: vf7d(0x40) = ADD vf7b(0x20), vf77(0x20)
    0xf7e: vf7e(0x0) = CONST 
    0xf80: vf80 = SHA3 vf7e(0x0), vf7d(0x40)
    0xf83: SSTORE vf80, vf03_0
    0xf86: vf86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9b: vf9b = AND vf86(0xffffffffffffffffffffffffffffffffffffffff), v2a3
    0xf9d: vf9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb2: vfb2 = AND vf9d(0xffffffffffffffffffffffffffffffffffffffff), v283
    0xfb3: vfb3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xfd5: vfd5(0x40) = CONST 
    0xfd7: vfd7 = MLOAD vfd5(0x40)
    0xfdb: MSTORE vfd7, v2ad
    0xfdc: vfdc(0x20) = CONST 
    0xfde: vfde = ADD vfdc(0x20), vfd7
    0xfe2: vfe2(0x40) = CONST 
    0xfe4: vfe4 = MLOAD vfe2(0x40)
    0xfe7: vfe7 = SUB vfde, vfe4
    0xfe9: LOG3 vfe4, vfe7, vfb3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfb2, vf9b
    0xfea: vfea(0x1) = CONST 
    0xff3: JUMP v252(0x2bd)

    Begin block 0x2bd
    prev=[0xf04], succ=[]
    =================================
    0x2be: v2be(0x40) = CONST 
    0x2c0: v2c0 = MLOAD v2be(0x40)
    0x2c3: v2c3 = ISZERO vfea(0x1)
    0x2c4: v2c4 = ISZERO v2c3
    0x2c5: v2c5 = ISZERO v2c4
    0x2c6: v2c6 = ISZERO v2c5
    0x2c8: MSTORE v2c0, v2c6
    0x2c9: v2c9(0x20) = CONST 
    0x2cb: v2cb = ADD v2c9(0x20), v2c0
    0x2cf: v2cf(0x40) = CONST 
    0x2d1: v2d1 = MLOAD v2cf(0x40)
    0x2d4: v2d4 = SUB v2cb, v2d1
    0x2d6: RETURN v2d1, v2d4

}

function freeze(address,uint256)() public {
    Begin block 0x2d7
    prev=[], succ=[0x2df, 0x2e3]
    =================================
    0x2d8: v2d8 = CALLVALUE 
    0x2da: v2da = ISZERO v2d8
    0x2db: v2db(0x2e3) = CONST 
    0x2de: JUMPI v2db(0x2e3), v2da

    Begin block 0x2df
    prev=[0x2d7], succ=[]
    =================================
    0x2df: v2df(0x0) = CONST 
    0x2e2: REVERT v2df(0x0), v2df(0x0)

    Begin block 0x2e3
    prev=[0x2d7], succ=[0x2f6, 0x2fa]
    =================================
    0x2e5: v2e5(0x330) = CONST 
    0x2e8: v2e8(0x4) = CONST 
    0x2eb: v2eb = CALLDATASIZE 
    0x2ec: v2ec = SUB v2eb, v2e8(0x4)
    0x2ed: v2ed(0x40) = CONST 
    0x2f0: v2f0 = LT v2ec, v2ed(0x40)
    0x2f1: v2f1 = ISZERO v2f0
    0x2f2: v2f2(0x2fa) = CONST 
    0x2f5: JUMPI v2f2(0x2fa), v2f1

    Begin block 0x2f6
    prev=[0x2e3], succ=[]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: REVERT v2f6(0x0), v2f6(0x0)

    Begin block 0x2fa
    prev=[0x2e3], succ=[0xff4]
    =================================
    0x2fc: v2fc = ADD v2e8(0x4), v2ec
    0x300: v300 = CALLDATALOAD v2e8(0x4)
    0x301: v301(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x316: v316 = AND v301(0xffffffffffffffffffffffffffffffffffffffff), v300
    0x318: v318(0x20) = CONST 
    0x31a: v31a = ADD v318(0x20), v2e8(0x4)
    0x320: v320 = CALLDATALOAD v31a
    0x322: v322(0x20) = CONST 
    0x324: v324 = ADD v322(0x20), v31a
    0x32c: v32c(0xff4) = CONST 
    0x32f: JUMP v32c(0xff4)

    Begin block 0xff4
    prev=[0x2fa], succ=[0x100c, 0x1079]
    =================================
    0xff5: vff5(0x0) = CONST 
    0xff7: vff7(0x3) = CONST 
    0xff9: vff9(0x14) = CONST 
    0xffc: vffc = SLOAD vff7(0x3)
    0xffe: vffe(0x100) = CONST 
    0x1001: v1001(0x10000000000000000000000000000000000000000) = EXP vffe(0x100), vff9(0x14)
    0x1003: v1003 = DIV vffc, v1001(0x10000000000000000000000000000000000000000)
    0x1004: v1004(0xff) = CONST 
    0x1006: v1006 = AND v1004(0xff), v1003
    0x1007: v1007 = ISZERO v1006
    0x1008: v1008(0x1079) = CONST 
    0x100b: JUMPI v1008(0x1079), v1007

    Begin block 0x100c
    prev=[0xff4], succ=[]
    =================================
    0x100c: v100c(0x40) = CONST 
    0x100e: v100e = MLOAD v100c(0x40)
    0x100f: v100f(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1031: MSTORE v100e, v100f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1032: v1032(0x4) = CONST 
    0x1034: v1034 = ADD v1032(0x4), v100e
    0x1037: v1037(0x20) = CONST 
    0x1039: v1039 = ADD v1037(0x20), v1034
    0x103c: v103c = SUB v1039, v1034
    0x103e: MSTORE v1034, v103c
    0x103f: v103f(0x12) = CONST 
    0x1042: MSTORE v1039, v103f(0x12)
    0x1043: v1043(0x20) = CONST 
    0x1045: v1045 = ADD v1043(0x20), v1039
    0x1047: v1047(0x636f6e7472616374206973207061757365640000000000000000000000000000) = CONST 
    0x1069: MSTORE v1045, v1047(0x636f6e7472616374206973207061757365640000000000000000000000000000)
    0x106b: v106b(0x20) = CONST 
    0x106d: v106d = ADD v106b(0x20), v1045
    0x1071: v1071(0x40) = CONST 
    0x1073: v1073 = MLOAD v1071(0x40)
    0x1076: v1076 = SUB v106d, v1073
    0x1078: REVERT v1073, v1076

    Begin block 0x1079
    prev=[0xff4], succ=[0x10d0, 0x1122]
    =================================
    0x107a: v107a(0x2) = CONST 
    0x107c: v107c(0x1) = CONST 
    0x107f: v107f = SLOAD v107a(0x2)
    0x1081: v1081(0x100) = CONST 
    0x1084: v1084(0x100) = EXP v1081(0x100), v107c(0x1)
    0x1086: v1086 = DIV v107f, v1084(0x100)
    0x1087: v1087(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x109c: v109c = AND v1087(0xffffffffffffffffffffffffffffffffffffffff), v1086
    0x109d: v109d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b2: v10b2 = AND v109d(0xffffffffffffffffffffffffffffffffffffffff), v109c
    0x10b3: v10b3 = CALLER 
    0x10b4: v10b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c9: v10c9 = AND v10b4(0xffffffffffffffffffffffffffffffffffffffff), v10b3
    0x10ca: v10ca = EQ v10c9, v10b2
    0x10cc: v10cc(0x1122) = CONST 
    0x10cf: JUMPI v10cc(0x1122), v10ca

    Begin block 0x10d0
    prev=[0x1079], succ=[0x1122]
    =================================
    0x10d1: v10d1(0x3) = CONST 
    0x10d3: v10d3(0x0) = CONST 
    0x10d6: v10d6 = SLOAD v10d1(0x3)
    0x10d8: v10d8(0x100) = CONST 
    0x10db: v10db(0x1) = EXP v10d8(0x100), v10d3(0x0)
    0x10dd: v10dd = DIV v10d6, v10db(0x1)
    0x10de: v10de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f3: v10f3 = AND v10de(0xffffffffffffffffffffffffffffffffffffffff), v10dd
    0x10f4: v10f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1109: v1109 = AND v10f4(0xffffffffffffffffffffffffffffffffffffffff), v10f3
    0x110a: v110a = CALLER 
    0x110b: v110b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1120: v1120 = AND v110b(0xffffffffffffffffffffffffffffffffffffffff), v110a
    0x1121: v1121 = EQ v1120, v1109
    0x83e6: v83e6(0x1122) = CONST 
    0x8406: JUMP v83e6(0x1122)

    Begin block 0x1122
    prev=[0x1079, 0x10d0], succ=[0x1127, 0x1194]
    =================================
    0x1122_0x0: v1122_0 = PHI v10ca, v1121
    0x1123: v1123(0x1194) = CONST 
    0x1126: JUMPI v1123(0x1194), v1122_0

    Begin block 0x1127
    prev=[0x1122], succ=[]
    =================================
    0x1127: v1127(0x40) = CONST 
    0x1129: v1129 = MLOAD v1127(0x40)
    0x112a: v112a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x114c: MSTORE v1129, v112a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x114d: v114d(0x4) = CONST 
    0x114f: v114f = ADD v114d(0x4), v1129
    0x1152: v1152(0x20) = CONST 
    0x1154: v1154 = ADD v1152(0x20), v114f
    0x1157: v1157 = SUB v1154, v114f
    0x1159: MSTORE v114f, v1157
    0x115a: v115a(0xd) = CONST 
    0x115d: MSTORE v1154, v115a(0xd)
    0x115e: v115e(0x20) = CONST 
    0x1160: v1160 = ADD v115e(0x20), v1154
    0x1162: v1162(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000) = CONST 
    0x1184: MSTORE v1160, v1162(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000)
    0x1186: v1186(0x20) = CONST 
    0x1188: v1188 = ADD v1186(0x20), v1160
    0x118c: v118c(0x40) = CONST 
    0x118e: v118e = MLOAD v118c(0x40)
    0x1191: v1191 = SUB v1188, v118e
    0x1193: REVERT v118e, v1191

    Begin block 0x1194
    prev=[0x1122], succ=[0x11dc, 0x1249]
    =================================
    0x1196: v1196(0x5) = CONST 
    0x1198: v1198(0x0) = CONST 
    0x119b: v119b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b0: v11b0 = AND v119b(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x11b1: v11b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c6: v11c6 = AND v11b1(0xffffffffffffffffffffffffffffffffffffffff), v11b0
    0x11c8: MSTORE v1198(0x0), v11c6
    0x11c9: v11c9(0x20) = CONST 
    0x11cb: v11cb(0x20) = ADD v11c9(0x20), v1198(0x0)
    0x11ce: MSTORE v11cb(0x20), v1196(0x5)
    0x11cf: v11cf(0x20) = CONST 
    0x11d1: v11d1(0x40) = ADD v11cf(0x20), v11cb(0x20)
    0x11d2: v11d2(0x0) = CONST 
    0x11d4: v11d4 = SHA3 v11d2(0x0), v11d1(0x40)
    0x11d5: v11d5 = SLOAD v11d4
    0x11d6: v11d6 = LT v11d5, v320
    0x11d7: v11d7 = ISZERO v11d6
    0x11d8: v11d8(0x1249) = CONST 
    0x11db: JUMPI v11d8(0x1249), v11d7

    Begin block 0x11dc
    prev=[0x1194], succ=[]
    =================================
    0x11dc: v11dc(0x40) = CONST 
    0x11de: v11de = MLOAD v11dc(0x40)
    0x11df: v11df(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1201: MSTORE v11de, v11df(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1202: v1202(0x4) = CONST 
    0x1204: v1204 = ADD v1202(0x4), v11de
    0x1207: v1207(0x20) = CONST 
    0x1209: v1209 = ADD v1207(0x20), v1204
    0x120c: v120c = SUB v1209, v1204
    0x120e: MSTORE v1204, v120c
    0x120f: v120f(0x1a) = CONST 
    0x1212: MSTORE v1209, v120f(0x1a)
    0x1213: v1213(0x20) = CONST 
    0x1215: v1215 = ADD v1213(0x20), v1209
    0x1217: v1217(0x616464726573732062616c616e6365206e6f7420656e6f756768000000000000) = CONST 
    0x1239: MSTORE v1215, v1217(0x616464726573732062616c616e6365206e6f7420656e6f756768000000000000)
    0x123b: v123b(0x20) = CONST 
    0x123d: v123d = ADD v123b(0x20), v1215
    0x1241: v1241(0x40) = CONST 
    0x1243: v1243 = MLOAD v1241(0x40)
    0x1246: v1246 = SUB v123d, v1243
    0x1248: REVERT v1243, v1246

    Begin block 0x1249
    prev=[0x1194], succ=[0x1252, 0x1256]
    =================================
    0x124a: v124a(0x0) = CONST 
    0x124d: v124d = GT v320, v124a(0x0)
    0x124e: v124e(0x1256) = CONST 
    0x1251: JUMPI v124e(0x1256), v124d

    Begin block 0x1252
    prev=[0x1249], succ=[]
    =================================
    0x1252: v1252(0x0) = CONST 
    0x1255: REVERT v1252(0x0), v1252(0x0)

    Begin block 0x1256
    prev=[0x1249], succ=[0x129f]
    =================================
    0x1257: v1257(0x129f) = CONST 
    0x125a: v125a(0x5) = CONST 
    0x125c: v125c(0x0) = CONST 
    0x125f: v125f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1274: v1274 = AND v125f(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x1275: v1275(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x128a: v128a = AND v1275(0xffffffffffffffffffffffffffffffffffffffff), v1274
    0x128c: MSTORE v125c(0x0), v128a
    0x128d: v128d(0x20) = CONST 
    0x128f: v128f(0x20) = ADD v128d(0x20), v125c(0x0)
    0x1292: MSTORE v128f(0x20), v125a(0x5)
    0x1293: v1293(0x20) = CONST 
    0x1295: v1295(0x40) = ADD v1293(0x20), v128f(0x20)
    0x1296: v1296(0x0) = CONST 
    0x1298: v1298 = SHA3 v1296(0x0), v1295(0x40)
    0x1299: v1299 = SLOAD v1298
    0x129b: v129b(0x233d) = CONST 
    0x129e: v129e_0 = CALLPRIVATE v129b(0x233d), v320, v1299, v1257(0x129f)

    Begin block 0x129f
    prev=[0x1256], succ=[0x132b]
    =================================
    0x12a0: v12a0(0x5) = CONST 
    0x12a2: v12a2(0x0) = CONST 
    0x12a5: v12a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ba: v12ba = AND v12a5(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x12bb: v12bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d0: v12d0 = AND v12bb(0xffffffffffffffffffffffffffffffffffffffff), v12ba
    0x12d2: MSTORE v12a2(0x0), v12d0
    0x12d3: v12d3(0x20) = CONST 
    0x12d5: v12d5(0x20) = ADD v12d3(0x20), v12a2(0x0)
    0x12d8: MSTORE v12d5(0x20), v12a0(0x5)
    0x12d9: v12d9(0x20) = CONST 
    0x12db: v12db(0x40) = ADD v12d9(0x20), v12d5(0x20)
    0x12dc: v12dc(0x0) = CONST 
    0x12de: v12de = SHA3 v12dc(0x0), v12db(0x40)
    0x12e1: SSTORE v12de, v129e_0
    0x12e3: v12e3(0x132b) = CONST 
    0x12e6: v12e6(0x7) = CONST 
    0x12e8: v12e8(0x0) = CONST 
    0x12eb: v12eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1300: v1300 = AND v12eb(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x1301: v1301(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1316: v1316 = AND v1301(0xffffffffffffffffffffffffffffffffffffffff), v1300
    0x1318: MSTORE v12e8(0x0), v1316
    0x1319: v1319(0x20) = CONST 
    0x131b: v131b(0x20) = ADD v1319(0x20), v12e8(0x0)
    0x131e: MSTORE v131b(0x20), v12e6(0x7)
    0x131f: v131f(0x20) = CONST 
    0x1321: v1321(0x40) = ADD v131f(0x20), v131b(0x20)
    0x1322: v1322(0x0) = CONST 
    0x1324: v1324 = SHA3 v1322(0x0), v1321(0x40)
    0x1325: v1325 = SLOAD v1324
    0x1327: v1327(0x2354) = CONST 
    0x132a: v132a_0 = CALLPRIVATE v1327(0x2354), v320, v1325, v12e3(0x132b)

    Begin block 0x132b
    prev=[0x129f], succ=[0x330]
    =================================
    0x132c: v132c(0x7) = CONST 
    0x132e: v132e(0x0) = CONST 
    0x1331: v1331(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1346: v1346 = AND v1331(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x1347: v1347(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135c: v135c = AND v1347(0xffffffffffffffffffffffffffffffffffffffff), v1346
    0x135e: MSTORE v132e(0x0), v135c
    0x135f: v135f(0x20) = CONST 
    0x1361: v1361(0x20) = ADD v135f(0x20), v132e(0x0)
    0x1364: MSTORE v1361(0x20), v132c(0x7)
    0x1365: v1365(0x20) = CONST 
    0x1367: v1367(0x40) = ADD v1365(0x20), v1361(0x20)
    0x1368: v1368(0x0) = CONST 
    0x136a: v136a = SHA3 v1368(0x0), v1367(0x40)
    0x136d: SSTORE v136a, v132a_0
    0x1370: v1370(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1385: v1385 = AND v1370(0xffffffffffffffffffffffffffffffffffffffff), v316
    0x1386: v1386(0xf97a274face0b5517365ad396b1fdba6f68bd3135ef603e44272adba3af5a1e0) = CONST 
    0x13a8: v13a8(0x40) = CONST 
    0x13aa: v13aa = MLOAD v13a8(0x40)
    0x13ae: MSTORE v13aa, v320
    0x13af: v13af(0x20) = CONST 
    0x13b1: v13b1 = ADD v13af(0x20), v13aa
    0x13b5: v13b5(0x40) = CONST 
    0x13b7: v13b7 = MLOAD v13b5(0x40)
    0x13ba: v13ba = SUB v13b1, v13b7
    0x13bc: LOG2 v13b7, v13ba, v1386(0xf97a274face0b5517365ad396b1fdba6f68bd3135ef603e44272adba3af5a1e0), v1385
    0x13bd: v13bd(0x1) = CONST 
    0x13c5: JUMP v2e5(0x330)

    Begin block 0x330
    prev=[0x132b], succ=[]
    =================================
    0x331: v331(0x40) = CONST 
    0x333: v333 = MLOAD v331(0x40)
    0x336: v336 = ISZERO v13bd(0x1)
    0x337: v337 = ISZERO v336
    0x338: v338 = ISZERO v337
    0x339: v339 = ISZERO v338
    0x33b: MSTORE v333, v339
    0x33c: v33c(0x20) = CONST 
    0x33e: v33e = ADD v33c(0x20), v333
    0x342: v342(0x40) = CONST 
    0x344: v344 = MLOAD v342(0x40)
    0x347: v347 = SUB v33e, v344
    0x349: RETURN v344, v347

}

function decimals()() public {
    Begin block 0x34a
    prev=[], succ=[0x352, 0x356]
    =================================
    0x34b: v34b = CALLVALUE 
    0x34d: v34d = ISZERO v34b
    0x34e: v34e(0x356) = CONST 
    0x351: JUMPI v34e(0x356), v34d

    Begin block 0x352
    prev=[0x34a], succ=[]
    =================================
    0x352: v352(0x0) = CONST 
    0x355: REVERT v352(0x0), v352(0x0)

    Begin block 0x356
    prev=[0x34a], succ=[0x13c6]
    =================================
    0x358: v358(0x35f) = CONST 
    0x35b: v35b(0x13c6) = CONST 
    0x35e: JUMP v35b(0x13c6)

    Begin block 0x13c6
    prev=[0x356], succ=[0x35f]
    =================================
    0x13c7: v13c7(0x2) = CONST 
    0x13c9: v13c9(0x0) = CONST 
    0x13cc: v13cc = SLOAD v13c7(0x2)
    0x13ce: v13ce(0x100) = CONST 
    0x13d1: v13d1(0x1) = EXP v13ce(0x100), v13c9(0x0)
    0x13d3: v13d3 = DIV v13cc, v13d1(0x1)
    0x13d4: v13d4(0xff) = CONST 
    0x13d6: v13d6 = AND v13d4(0xff), v13d3
    0x13d8: JUMP v358(0x35f)

    Begin block 0x35f
    prev=[0x13c6], succ=[]
    =================================
    0x360: v360(0x40) = CONST 
    0x362: v362 = MLOAD v360(0x40)
    0x365: v365(0xff) = CONST 
    0x367: v367 = AND v365(0xff), v13d6
    0x368: v368(0xff) = CONST 
    0x36a: v36a = AND v368(0xff), v367
    0x36c: MSTORE v362, v36a
    0x36d: v36d(0x20) = CONST 
    0x36f: v36f = ADD v36d(0x20), v362
    0x373: v373(0x40) = CONST 
    0x375: v375 = MLOAD v373(0x40)
    0x378: v378 = SUB v36f, v375
    0x37a: RETURN v375, v378

}

function withdrawEther(uint256)() public {
    Begin block 0x37b
    prev=[], succ=[0x383, 0x387]
    =================================
    0x37c: v37c = CALLVALUE 
    0x37e: v37e = ISZERO v37c
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x37b], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x37b], succ=[0x39a, 0x39e]
    =================================
    0x389: v389(0x3b4) = CONST 
    0x38c: v38c(0x4) = CONST 
    0x38f: v38f = CALLDATASIZE 
    0x390: v390 = SUB v38f, v38c(0x4)
    0x391: v391(0x20) = CONST 
    0x394: v394 = LT v390, v391(0x20)
    0x395: v395 = ISZERO v394
    0x396: v396(0x39e) = CONST 
    0x399: JUMPI v396(0x39e), v395

    Begin block 0x39a
    prev=[0x387], succ=[]
    =================================
    0x39a: v39a(0x0) = CONST 
    0x39d: REVERT v39a(0x0), v39a(0x0)

    Begin block 0x39e
    prev=[0x387], succ=[0x3b4]
    =================================
    0x3a0: v3a0 = ADD v38c(0x4), v390
    0x3a4: v3a4 = CALLDATALOAD v38c(0x4)
    0x3a6: v3a6(0x20) = CONST 
    0x3a8: v3a8 = ADD v3a6(0x20), v38c(0x4)
    0x3b0: v3b0(0x13d9) = CONST 
    0x3b3: CALLPRIVATE v3b0(0x13d9), v3a4, v389(0x3b4)

    Begin block 0x3b4
    prev=[0x39e], succ=[]
    =================================
    0x3b5: STOP 

}

function unpause()() public {
    Begin block 0x3b6
    prev=[], succ=[0x3be, 0x3c2]
    =================================
    0x3b7: v3b7 = CALLVALUE 
    0x3b9: v3b9 = ISZERO v3b7
    0x3ba: v3ba(0x3c2) = CONST 
    0x3bd: JUMPI v3ba(0x3c2), v3b9

    Begin block 0x3be
    prev=[0x3b6], succ=[]
    =================================
    0x3be: v3be(0x0) = CONST 
    0x3c1: REVERT v3be(0x0), v3be(0x0)

    Begin block 0x3c2
    prev=[0x3b6], succ=[0x1508]
    =================================
    0x3c4: v3c4(0x3cb) = CONST 
    0x3c7: v3c7(0x1508) = CONST 
    0x3ca: JUMP v3c7(0x1508)

    Begin block 0x1508
    prev=[0x3c2], succ=[0x155f, 0x15b1]
    =================================
    0x1509: v1509(0x2) = CONST 
    0x150b: v150b(0x1) = CONST 
    0x150e: v150e = SLOAD v1509(0x2)
    0x1510: v1510(0x100) = CONST 
    0x1513: v1513(0x100) = EXP v1510(0x100), v150b(0x1)
    0x1515: v1515 = DIV v150e, v1513(0x100)
    0x1516: v1516(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152b: v152b = AND v1516(0xffffffffffffffffffffffffffffffffffffffff), v1515
    0x152c: v152c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1541: v1541 = AND v152c(0xffffffffffffffffffffffffffffffffffffffff), v152b
    0x1542: v1542 = CALLER 
    0x1543: v1543(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1558: v1558 = AND v1543(0xffffffffffffffffffffffffffffffffffffffff), v1542
    0x1559: v1559 = EQ v1558, v1541
    0x155b: v155b(0x15b1) = CONST 
    0x155e: JUMPI v155b(0x15b1), v1559

    Begin block 0x155f
    prev=[0x1508], succ=[0x15b1]
    =================================
    0x1560: v1560(0x3) = CONST 
    0x1562: v1562(0x0) = CONST 
    0x1565: v1565 = SLOAD v1560(0x3)
    0x1567: v1567(0x100) = CONST 
    0x156a: v156a(0x1) = EXP v1567(0x100), v1562(0x0)
    0x156c: v156c = DIV v1565, v156a(0x1)
    0x156d: v156d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1582: v1582 = AND v156d(0xffffffffffffffffffffffffffffffffffffffff), v156c
    0x1583: v1583(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1598: v1598 = AND v1583(0xffffffffffffffffffffffffffffffffffffffff), v1582
    0x1599: v1599 = CALLER 
    0x159a: v159a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15af: v15af = AND v159a(0xffffffffffffffffffffffffffffffffffffffff), v1599
    0x15b0: v15b0 = EQ v15af, v1598
    0x8de6: v8de6(0x15b1) = CONST 
    0x8e06: JUMP v8de6(0x15b1)

    Begin block 0x15b1
    prev=[0x1508, 0x155f], succ=[0x15b6, 0x1623]
    =================================
    0x15b1_0x0: v15b1_0 = PHI v1559, v15b0
    0x15b2: v15b2(0x1623) = CONST 
    0x15b5: JUMPI v15b2(0x1623), v15b1_0

    Begin block 0x15b6
    prev=[0x15b1], succ=[]
    =================================
    0x15b6: v15b6(0x40) = CONST 
    0x15b8: v15b8 = MLOAD v15b6(0x40)
    0x15b9: v15b9(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x15db: MSTORE v15b8, v15b9(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x15dc: v15dc(0x4) = CONST 
    0x15de: v15de = ADD v15dc(0x4), v15b8
    0x15e1: v15e1(0x20) = CONST 
    0x15e3: v15e3 = ADD v15e1(0x20), v15de
    0x15e6: v15e6 = SUB v15e3, v15de
    0x15e8: MSTORE v15de, v15e6
    0x15e9: v15e9(0xd) = CONST 
    0x15ec: MSTORE v15e3, v15e9(0xd)
    0x15ed: v15ed(0x20) = CONST 
    0x15ef: v15ef = ADD v15ed(0x20), v15e3
    0x15f1: v15f1(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000) = CONST 
    0x1613: MSTORE v15ef, v15f1(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000)
    0x1615: v1615(0x20) = CONST 
    0x1617: v1617 = ADD v1615(0x20), v15ef
    0x161b: v161b(0x40) = CONST 
    0x161d: v161d = MLOAD v161b(0x40)
    0x1620: v1620 = SUB v1617, v161d
    0x1622: REVERT v161d, v1620

    Begin block 0x1623
    prev=[0x15b1], succ=[0x3cb]
    =================================
    0x1624: v1624(0x0) = CONST 
    0x1626: v1626(0x3) = CONST 
    0x1628: v1628(0x14) = CONST 
    0x162a: v162a(0x100) = CONST 
    0x162d: v162d(0x10000000000000000000000000000000000000000) = EXP v162a(0x100), v1628(0x14)
    0x162f: v162f = SLOAD v1626(0x3)
    0x1631: v1631(0xff) = CONST 
    0x1633: v1633(0xff0000000000000000000000000000000000000000) = MUL v1631(0xff), v162d(0x10000000000000000000000000000000000000000)
    0x1634: v1634(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1633(0xff0000000000000000000000000000000000000000)
    0x1635: v1635 = AND v1634(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v162f
    0x1638: v1638(0x1) = ISZERO v1624(0x0)
    0x1639: v1639(0x0) = ISZERO v1638(0x1)
    0x163a: v163a(0x0) = MUL v1639(0x0), v162d(0x10000000000000000000000000000000000000000)
    0x163b: v163b = OR v163a(0x0), v1635
    0x163d: SSTORE v1626(0x3), v163b
    0x163f: v163f = CALLER 
    0x1640: v1640(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1655: v1655 = AND v1640(0xffffffffffffffffffffffffffffffffffffffff), v163f
    0x1656: v1656(0xaeb196d352664784d1900b0e7414a8face7d29f4dae8c4b0cf68ed477423bbf4) = CONST 
    0x1677: v1677(0x40) = CONST 
    0x1679: v1679 = MLOAD v1677(0x40)
    0x167a: v167a(0x40) = CONST 
    0x167c: v167c = MLOAD v167a(0x40)
    0x167f: v167f = SUB v1679, v167c
    0x1681: LOG2 v167c, v167f, v1656(0xaeb196d352664784d1900b0e7414a8face7d29f4dae8c4b0cf68ed477423bbf4), v1655
    0x1682: JUMP v3c4(0x3cb)

    Begin block 0x3cb
    prev=[0x1623], succ=[]
    =================================
    0x3cc: STOP 

}

function burn(uint256)() public {
    Begin block 0x3cd
    prev=[], succ=[0x3d5, 0x3d9]
    =================================
    0x3ce: v3ce = CALLVALUE 
    0x3d0: v3d0 = ISZERO v3ce
    0x3d1: v3d1(0x3d9) = CONST 
    0x3d4: JUMPI v3d1(0x3d9), v3d0

    Begin block 0x3d5
    prev=[0x3cd], succ=[]
    =================================
    0x3d5: v3d5(0x0) = CONST 
    0x3d8: REVERT v3d5(0x0), v3d5(0x0)

    Begin block 0x3d9
    prev=[0x3cd], succ=[0x3ec, 0x3f0]
    =================================
    0x3db: v3db(0x406) = CONST 
    0x3de: v3de(0x4) = CONST 
    0x3e1: v3e1 = CALLDATASIZE 
    0x3e2: v3e2 = SUB v3e1, v3de(0x4)
    0x3e3: v3e3(0x20) = CONST 
    0x3e6: v3e6 = LT v3e2, v3e3(0x20)
    0x3e7: v3e7 = ISZERO v3e6
    0x3e8: v3e8(0x3f0) = CONST 
    0x3eb: JUMPI v3e8(0x3f0), v3e7

    Begin block 0x3ec
    prev=[0x3d9], succ=[]
    =================================
    0x3ec: v3ec(0x0) = CONST 
    0x3ef: REVERT v3ec(0x0), v3ec(0x0)

    Begin block 0x3f0
    prev=[0x3d9], succ=[0x1683]
    =================================
    0x3f2: v3f2 = ADD v3de(0x4), v3e2
    0x3f6: v3f6 = CALLDATALOAD v3de(0x4)
    0x3f8: v3f8(0x20) = CONST 
    0x3fa: v3fa = ADD v3f8(0x20), v3de(0x4)
    0x402: v402(0x1683) = CONST 
    0x405: JUMP v402(0x1683)

    Begin block 0x1683
    prev=[0x3f0], succ=[0x169b, 0x1708]
    =================================
    0x1684: v1684(0x0) = CONST 
    0x1686: v1686(0x3) = CONST 
    0x1688: v1688(0x14) = CONST 
    0x168b: v168b = SLOAD v1686(0x3)
    0x168d: v168d(0x100) = CONST 
    0x1690: v1690(0x10000000000000000000000000000000000000000) = EXP v168d(0x100), v1688(0x14)
    0x1692: v1692 = DIV v168b, v1690(0x10000000000000000000000000000000000000000)
    0x1693: v1693(0xff) = CONST 
    0x1695: v1695 = AND v1693(0xff), v1692
    0x1696: v1696 = ISZERO v1695
    0x1697: v1697(0x1708) = CONST 
    0x169a: JUMPI v1697(0x1708), v1696

    Begin block 0x169b
    prev=[0x1683], succ=[]
    =================================
    0x169b: v169b(0x40) = CONST 
    0x169d: v169d = MLOAD v169b(0x40)
    0x169e: v169e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x16c0: MSTORE v169d, v169e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x16c1: v16c1(0x4) = CONST 
    0x16c3: v16c3 = ADD v16c1(0x4), v169d
    0x16c6: v16c6(0x20) = CONST 
    0x16c8: v16c8 = ADD v16c6(0x20), v16c3
    0x16cb: v16cb = SUB v16c8, v16c3
    0x16cd: MSTORE v16c3, v16cb
    0x16ce: v16ce(0x12) = CONST 
    0x16d1: MSTORE v16c8, v16ce(0x12)
    0x16d2: v16d2(0x20) = CONST 
    0x16d4: v16d4 = ADD v16d2(0x20), v16c8
    0x16d6: v16d6(0x636f6e7472616374206973207061757365640000000000000000000000000000) = CONST 
    0x16f8: MSTORE v16d4, v16d6(0x636f6e7472616374206973207061757365640000000000000000000000000000)
    0x16fa: v16fa(0x20) = CONST 
    0x16fc: v16fc = ADD v16fa(0x20), v16d4
    0x1700: v1700(0x40) = CONST 
    0x1702: v1702 = MLOAD v1700(0x40)
    0x1705: v1705 = SUB v16fc, v1702
    0x1707: REVERT v1702, v1705

    Begin block 0x1708
    prev=[0x1683], succ=[0x1750, 0x17bd]
    =================================
    0x170a: v170a(0x5) = CONST 
    0x170c: v170c(0x0) = CONST 
    0x170e: v170e = CALLER 
    0x170f: v170f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1724: v1724 = AND v170f(0xffffffffffffffffffffffffffffffffffffffff), v170e
    0x1725: v1725(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173a: v173a = AND v1725(0xffffffffffffffffffffffffffffffffffffffff), v1724
    0x173c: MSTORE v170c(0x0), v173a
    0x173d: v173d(0x20) = CONST 
    0x173f: v173f(0x20) = ADD v173d(0x20), v170c(0x0)
    0x1742: MSTORE v173f(0x20), v170a(0x5)
    0x1743: v1743(0x20) = CONST 
    0x1745: v1745(0x40) = ADD v1743(0x20), v173f(0x20)
    0x1746: v1746(0x0) = CONST 
    0x1748: v1748 = SHA3 v1746(0x0), v1745(0x40)
    0x1749: v1749 = SLOAD v1748
    0x174a: v174a = LT v1749, v3f6
    0x174b: v174b = ISZERO v174a
    0x174c: v174c(0x17bd) = CONST 
    0x174f: JUMPI v174c(0x17bd), v174b

    Begin block 0x1750
    prev=[0x1708], succ=[]
    =================================
    0x1750: v1750(0x40) = CONST 
    0x1752: v1752 = MLOAD v1750(0x40)
    0x1753: v1753(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1775: MSTORE v1752, v1753(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1776: v1776(0x4) = CONST 
    0x1778: v1778 = ADD v1776(0x4), v1752
    0x177b: v177b(0x20) = CONST 
    0x177d: v177d = ADD v177b(0x20), v1778
    0x1780: v1780 = SUB v177d, v1778
    0x1782: MSTORE v1778, v1780
    0x1783: v1783(0x12) = CONST 
    0x1786: MSTORE v177d, v1783(0x12)
    0x1787: v1787(0x20) = CONST 
    0x1789: v1789 = ADD v1787(0x20), v177d
    0x178b: v178b(0x62616c616e6365206e6f7420656e6f7567680000000000000000000000000000) = CONST 
    0x17ad: MSTORE v1789, v178b(0x62616c616e6365206e6f7420656e6f7567680000000000000000000000000000)
    0x17af: v17af(0x20) = CONST 
    0x17b1: v17b1 = ADD v17af(0x20), v1789
    0x17b5: v17b5(0x40) = CONST 
    0x17b7: v17b7 = MLOAD v17b5(0x40)
    0x17ba: v17ba = SUB v17b1, v17b7
    0x17bc: REVERT v17b7, v17ba

    Begin block 0x17bd
    prev=[0x1708], succ=[0x17c6, 0x17ca]
    =================================
    0x17be: v17be(0x0) = CONST 
    0x17c1: v17c1 = GT v3f6, v17be(0x0)
    0x17c2: v17c2(0x17ca) = CONST 
    0x17c5: JUMPI v17c2(0x17ca), v17c1

    Begin block 0x17c6
    prev=[0x17bd], succ=[]
    =================================
    0x17c6: v17c6(0x0) = CONST 
    0x17c9: REVERT v17c6(0x0), v17c6(0x0)

    Begin block 0x17ca
    prev=[0x17bd], succ=[0x1813]
    =================================
    0x17cb: v17cb(0x1813) = CONST 
    0x17ce: v17ce(0x5) = CONST 
    0x17d0: v17d0(0x0) = CONST 
    0x17d2: v17d2 = CALLER 
    0x17d3: v17d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17e8: v17e8 = AND v17d3(0xffffffffffffffffffffffffffffffffffffffff), v17d2
    0x17e9: v17e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17fe: v17fe = AND v17e9(0xffffffffffffffffffffffffffffffffffffffff), v17e8
    0x1800: MSTORE v17d0(0x0), v17fe
    0x1801: v1801(0x20) = CONST 
    0x1803: v1803(0x20) = ADD v1801(0x20), v17d0(0x0)
    0x1806: MSTORE v1803(0x20), v17ce(0x5)
    0x1807: v1807(0x20) = CONST 
    0x1809: v1809(0x40) = ADD v1807(0x20), v1803(0x20)
    0x180a: v180a(0x0) = CONST 
    0x180c: v180c = SHA3 v180a(0x0), v1809(0x40)
    0x180d: v180d = SLOAD v180c
    0x180f: v180f(0x233d) = CONST 
    0x1812: v1812_0 = CALLPRIVATE v180f(0x233d), v3f6, v180d, v17cb(0x1813)

    Begin block 0x1813
    prev=[0x17ca], succ=[0x1862]
    =================================
    0x1814: v1814(0x5) = CONST 
    0x1816: v1816(0x0) = CONST 
    0x1818: v1818 = CALLER 
    0x1819: v1819(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x182e: v182e = AND v1819(0xffffffffffffffffffffffffffffffffffffffff), v1818
    0x182f: v182f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1844: v1844 = AND v182f(0xffffffffffffffffffffffffffffffffffffffff), v182e
    0x1846: MSTORE v1816(0x0), v1844
    0x1847: v1847(0x20) = CONST 
    0x1849: v1849(0x20) = ADD v1847(0x20), v1816(0x0)
    0x184c: MSTORE v1849(0x20), v1814(0x5)
    0x184d: v184d(0x20) = CONST 
    0x184f: v184f(0x40) = ADD v184d(0x20), v1849(0x20)
    0x1850: v1850(0x0) = CONST 
    0x1852: v1852 = SHA3 v1850(0x0), v184f(0x40)
    0x1855: SSTORE v1852, v1812_0
    0x1857: v1857(0x1862) = CONST 
    0x185a: v185a(0x4) = CONST 
    0x185c: v185c = SLOAD v185a(0x4)
    0x185e: v185e(0x233d) = CONST 
    0x1861: v1861_0 = CALLPRIVATE v185e(0x233d), v3f6, v185c, v1857(0x1862)

    Begin block 0x1862
    prev=[0x1813], succ=[0x406]
    =================================
    0x1863: v1863(0x4) = CONST 
    0x1867: SSTORE v1863(0x4), v1861_0
    0x1869: v1869 = CALLER 
    0x186a: v186a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187f: v187f = AND v186a(0xffffffffffffffffffffffffffffffffffffffff), v1869
    0x1880: v1880(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x18a2: v18a2(0x40) = CONST 
    0x18a4: v18a4 = MLOAD v18a2(0x40)
    0x18a8: MSTORE v18a4, v3f6
    0x18a9: v18a9(0x20) = CONST 
    0x18ab: v18ab = ADD v18a9(0x20), v18a4
    0x18af: v18af(0x40) = CONST 
    0x18b1: v18b1 = MLOAD v18af(0x40)
    0x18b4: v18b4 = SUB v18ab, v18b1
    0x18b6: LOG2 v18b1, v18b4, v1880(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v187f
    0x18b7: v18b7(0x1) = CONST 
    0x18be: JUMP v3db(0x406)

    Begin block 0x406
    prev=[0x1862], succ=[]
    =================================
    0x407: v407(0x40) = CONST 
    0x409: v409 = MLOAD v407(0x40)
    0x40c: v40c = ISZERO v18b7(0x1)
    0x40d: v40d = ISZERO v40c
    0x40e: v40e = ISZERO v40d
    0x40f: v40f = ISZERO v40e
    0x411: MSTORE v409, v40f
    0x412: v412(0x20) = CONST 
    0x414: v414 = ADD v412(0x20), v409
    0x418: v418(0x40) = CONST 
    0x41a: v41a = MLOAD v418(0x40)
    0x41d: v41d = SUB v414, v41a
    0x41f: RETURN v41a, v41d

}

function paused()() public {
    Begin block 0x420
    prev=[], succ=[0x428, 0x42c]
    =================================
    0x421: v421 = CALLVALUE 
    0x423: v423 = ISZERO v421
    0x424: v424(0x42c) = CONST 
    0x427: JUMPI v424(0x42c), v423

    Begin block 0x428
    prev=[0x420], succ=[]
    =================================
    0x428: v428(0x0) = CONST 
    0x42b: REVERT v428(0x0), v428(0x0)

    Begin block 0x42c
    prev=[0x420], succ=[0x18bf]
    =================================
    0x42e: v42e(0x435) = CONST 
    0x431: v431(0x18bf) = CONST 
    0x434: JUMP v431(0x18bf)

    Begin block 0x18bf
    prev=[0x42c], succ=[0x435]
    =================================
    0x18c0: v18c0(0x3) = CONST 
    0x18c2: v18c2(0x14) = CONST 
    0x18c5: v18c5 = SLOAD v18c0(0x3)
    0x18c7: v18c7(0x100) = CONST 
    0x18ca: v18ca(0x10000000000000000000000000000000000000000) = EXP v18c7(0x100), v18c2(0x14)
    0x18cc: v18cc = DIV v18c5, v18ca(0x10000000000000000000000000000000000000000)
    0x18cd: v18cd(0xff) = CONST 
    0x18cf: v18cf = AND v18cd(0xff), v18cc
    0x18d1: JUMP v42e(0x435)

    Begin block 0x435
    prev=[0x18bf], succ=[]
    =================================
    0x436: v436(0x40) = CONST 
    0x438: v438 = MLOAD v436(0x40)
    0x43b: v43b = ISZERO v18cf
    0x43c: v43c = ISZERO v43b
    0x43d: v43d = ISZERO v43c
    0x43e: v43e = ISZERO v43d
    0x440: MSTORE v438, v43e
    0x441: v441(0x20) = CONST 
    0x443: v443 = ADD v441(0x20), v438
    0x447: v447(0x40) = CONST 
    0x449: v449 = MLOAD v447(0x40)
    0x44c: v44c = SUB v443, v449
    0x44e: RETURN v449, v44c

}

function _freeze()() public {
    Begin block 0x44f
    prev=[], succ=[0x457, 0x45b]
    =================================
    0x450: v450 = CALLVALUE 
    0x452: v452 = ISZERO v450
    0x453: v453(0x45b) = CONST 
    0x456: JUMPI v453(0x45b), v452

    Begin block 0x457
    prev=[0x44f], succ=[]
    =================================
    0x457: v457(0x0) = CONST 
    0x45a: REVERT v457(0x0), v457(0x0)

    Begin block 0x45b
    prev=[0x44f], succ=[0x18d2]
    =================================
    0x45d: v45d(0x464) = CONST 
    0x460: v460(0x18d2) = CONST 
    0x463: JUMP v460(0x18d2)

    Begin block 0x18d2
    prev=[0x45b], succ=[0x464]
    =================================
    0x18d3: v18d3(0x3) = CONST 
    0x18d5: v18d5(0x0) = CONST 
    0x18d8: v18d8 = SLOAD v18d3(0x3)
    0x18da: v18da(0x100) = CONST 
    0x18dd: v18dd(0x1) = EXP v18da(0x100), v18d5(0x0)
    0x18df: v18df = DIV v18d8, v18dd(0x1)
    0x18e0: v18e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f5: v18f5 = AND v18e0(0xffffffffffffffffffffffffffffffffffffffff), v18df
    0x18f7: JUMP v45d(0x464)

    Begin block 0x464
    prev=[0x18d2], succ=[]
    =================================
    0x465: v465(0x40) = CONST 
    0x467: v467 = MLOAD v465(0x40)
    0x46a: v46a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x47f: v47f = AND v46a(0xffffffffffffffffffffffffffffffffffffffff), v18f5
    0x480: v480(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x495: v495 = AND v480(0xffffffffffffffffffffffffffffffffffffffff), v47f
    0x497: MSTORE v467, v495
    0x498: v498(0x20) = CONST 
    0x49a: v49a = ADD v498(0x20), v467
    0x49e: v49e(0x40) = CONST 
    0x4a0: v4a0 = MLOAD v49e(0x40)
    0x4a3: v4a3 = SUB v49a, v4a0
    0x4a5: RETURN v4a0, v4a3

}

function balanceOf(address)() public {
    Begin block 0x4a6
    prev=[], succ=[0x4ae, 0x4b2]
    =================================
    0x4a7: v4a7 = CALLVALUE 
    0x4a9: v4a9 = ISZERO v4a7
    0x4aa: v4aa(0x4b2) = CONST 
    0x4ad: JUMPI v4aa(0x4b2), v4a9

    Begin block 0x4ae
    prev=[0x4a6], succ=[]
    =================================
    0x4ae: v4ae(0x0) = CONST 
    0x4b1: REVERT v4ae(0x0), v4ae(0x0)

    Begin block 0x4b2
    prev=[0x4a6], succ=[0x4c5, 0x4c9]
    =================================
    0x4b4: v4b4(0x4f5) = CONST 
    0x4b7: v4b7(0x4) = CONST 
    0x4ba: v4ba = CALLDATASIZE 
    0x4bb: v4bb = SUB v4ba, v4b7(0x4)
    0x4bc: v4bc(0x20) = CONST 
    0x4bf: v4bf = LT v4bb, v4bc(0x20)
    0x4c0: v4c0 = ISZERO v4bf
    0x4c1: v4c1(0x4c9) = CONST 
    0x4c4: JUMPI v4c1(0x4c9), v4c0

    Begin block 0x4c5
    prev=[0x4b2], succ=[]
    =================================
    0x4c5: v4c5(0x0) = CONST 
    0x4c8: REVERT v4c5(0x0), v4c5(0x0)

    Begin block 0x4c9
    prev=[0x4b2], succ=[0x18f8]
    =================================
    0x4cb: v4cb = ADD v4b7(0x4), v4bb
    0x4cf: v4cf = CALLDATALOAD v4b7(0x4)
    0x4d0: v4d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e5: v4e5 = AND v4d0(0xffffffffffffffffffffffffffffffffffffffff), v4cf
    0x4e7: v4e7(0x20) = CONST 
    0x4e9: v4e9 = ADD v4e7(0x20), v4b7(0x4)
    0x4f1: v4f1(0x18f8) = CONST 
    0x4f4: JUMP v4f1(0x18f8)

    Begin block 0x18f8
    prev=[0x4c9], succ=[0x4f5]
    =================================
    0x18f9: v18f9(0x5) = CONST 
    0x18fb: v18fb(0x20) = CONST 
    0x18fd: MSTORE v18fb(0x20), v18f9(0x5)
    0x18ff: v18ff(0x0) = CONST 
    0x1901: MSTORE v18ff(0x0), v4e5
    0x1902: v1902(0x40) = CONST 
    0x1904: v1904(0x0) = CONST 
    0x1906: v1906 = SHA3 v1904(0x0), v1902(0x40)
    0x1907: v1907(0x0) = CONST 
    0x190d: v190d = SLOAD v1906
    0x190f: JUMP v4b4(0x4f5)

    Begin block 0x4f5
    prev=[0x18f8], succ=[]
    =================================
    0x4f6: v4f6(0x40) = CONST 
    0x4f8: v4f8 = MLOAD v4f6(0x40)
    0x4fc: MSTORE v4f8, v190d
    0x4fd: v4fd(0x20) = CONST 
    0x4ff: v4ff = ADD v4fd(0x20), v4f8
    0x503: v503(0x40) = CONST 
    0x505: v505 = MLOAD v503(0x40)
    0x508: v508 = SUB v4ff, v505
    0x50a: RETURN v505, v508

}

function unfreeze(address,uint256)() public {
    Begin block 0x50b
    prev=[], succ=[0x513, 0x517]
    =================================
    0x50c: v50c = CALLVALUE 
    0x50e: v50e = ISZERO v50c
    0x50f: v50f(0x517) = CONST 
    0x512: JUMPI v50f(0x517), v50e

    Begin block 0x513
    prev=[0x50b], succ=[]
    =================================
    0x513: v513(0x0) = CONST 
    0x516: REVERT v513(0x0), v513(0x0)

    Begin block 0x517
    prev=[0x50b], succ=[0x52a, 0x52e]
    =================================
    0x519: v519(0x564) = CONST 
    0x51c: v51c(0x4) = CONST 
    0x51f: v51f = CALLDATASIZE 
    0x520: v520 = SUB v51f, v51c(0x4)
    0x521: v521(0x40) = CONST 
    0x524: v524 = LT v520, v521(0x40)
    0x525: v525 = ISZERO v524
    0x526: v526(0x52e) = CONST 
    0x529: JUMPI v526(0x52e), v525

    Begin block 0x52a
    prev=[0x517], succ=[]
    =================================
    0x52a: v52a(0x0) = CONST 
    0x52d: REVERT v52a(0x0), v52a(0x0)

    Begin block 0x52e
    prev=[0x517], succ=[0x1910]
    =================================
    0x530: v530 = ADD v51c(0x4), v520
    0x534: v534 = CALLDATALOAD v51c(0x4)
    0x535: v535(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54a: v54a = AND v535(0xffffffffffffffffffffffffffffffffffffffff), v534
    0x54c: v54c(0x20) = CONST 
    0x54e: v54e = ADD v54c(0x20), v51c(0x4)
    0x554: v554 = CALLDATALOAD v54e
    0x556: v556(0x20) = CONST 
    0x558: v558 = ADD v556(0x20), v54e
    0x560: v560(0x1910) = CONST 
    0x563: JUMP v560(0x1910)

    Begin block 0x1910
    prev=[0x52e], succ=[0x1928, 0x1995]
    =================================
    0x1911: v1911(0x0) = CONST 
    0x1913: v1913(0x3) = CONST 
    0x1915: v1915(0x14) = CONST 
    0x1918: v1918 = SLOAD v1913(0x3)
    0x191a: v191a(0x100) = CONST 
    0x191d: v191d(0x10000000000000000000000000000000000000000) = EXP v191a(0x100), v1915(0x14)
    0x191f: v191f = DIV v1918, v191d(0x10000000000000000000000000000000000000000)
    0x1920: v1920(0xff) = CONST 
    0x1922: v1922 = AND v1920(0xff), v191f
    0x1923: v1923 = ISZERO v1922
    0x1924: v1924(0x1995) = CONST 
    0x1927: JUMPI v1924(0x1995), v1923

    Begin block 0x1928
    prev=[0x1910], succ=[]
    =================================
    0x1928: v1928(0x40) = CONST 
    0x192a: v192a = MLOAD v1928(0x40)
    0x192b: v192b(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x194d: MSTORE v192a, v192b(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x194e: v194e(0x4) = CONST 
    0x1950: v1950 = ADD v194e(0x4), v192a
    0x1953: v1953(0x20) = CONST 
    0x1955: v1955 = ADD v1953(0x20), v1950
    0x1958: v1958 = SUB v1955, v1950
    0x195a: MSTORE v1950, v1958
    0x195b: v195b(0x12) = CONST 
    0x195e: MSTORE v1955, v195b(0x12)
    0x195f: v195f(0x20) = CONST 
    0x1961: v1961 = ADD v195f(0x20), v1955
    0x1963: v1963(0x636f6e7472616374206973207061757365640000000000000000000000000000) = CONST 
    0x1985: MSTORE v1961, v1963(0x636f6e7472616374206973207061757365640000000000000000000000000000)
    0x1987: v1987(0x20) = CONST 
    0x1989: v1989 = ADD v1987(0x20), v1961
    0x198d: v198d(0x40) = CONST 
    0x198f: v198f = MLOAD v198d(0x40)
    0x1992: v1992 = SUB v1989, v198f
    0x1994: REVERT v198f, v1992

    Begin block 0x1995
    prev=[0x1910], succ=[0x19ec, 0x1a3e]
    =================================
    0x1996: v1996(0x2) = CONST 
    0x1998: v1998(0x1) = CONST 
    0x199b: v199b = SLOAD v1996(0x2)
    0x199d: v199d(0x100) = CONST 
    0x19a0: v19a0(0x100) = EXP v199d(0x100), v1998(0x1)
    0x19a2: v19a2 = DIV v199b, v19a0(0x100)
    0x19a3: v19a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19b8: v19b8 = AND v19a3(0xffffffffffffffffffffffffffffffffffffffff), v19a2
    0x19b9: v19b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ce: v19ce = AND v19b9(0xffffffffffffffffffffffffffffffffffffffff), v19b8
    0x19cf: v19cf = CALLER 
    0x19d0: v19d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19e5: v19e5 = AND v19d0(0xffffffffffffffffffffffffffffffffffffffff), v19cf
    0x19e6: v19e6 = EQ v19e5, v19ce
    0x19e8: v19e8(0x1a3e) = CONST 
    0x19eb: JUMPI v19e8(0x1a3e), v19e6

    Begin block 0x19ec
    prev=[0x1995], succ=[0x1a3e]
    =================================
    0x19ed: v19ed(0x3) = CONST 
    0x19ef: v19ef(0x0) = CONST 
    0x19f2: v19f2 = SLOAD v19ed(0x3)
    0x19f4: v19f4(0x100) = CONST 
    0x19f7: v19f7(0x1) = EXP v19f4(0x100), v19ef(0x0)
    0x19f9: v19f9 = DIV v19f2, v19f7(0x1)
    0x19fa: v19fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a0f: v1a0f = AND v19fa(0xffffffffffffffffffffffffffffffffffffffff), v19f9
    0x1a10: v1a10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a25: v1a25 = AND v1a10(0xffffffffffffffffffffffffffffffffffffffff), v1a0f
    0x1a26: v1a26 = CALLER 
    0x1a27: v1a27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a3c: v1a3c = AND v1a27(0xffffffffffffffffffffffffffffffffffffffff), v1a26
    0x1a3d: v1a3d = EQ v1a3c, v1a25
    0x97e6: v97e6(0x1a3e) = CONST 
    0x9806: JUMP v97e6(0x1a3e)

    Begin block 0x1a3e
    prev=[0x1995, 0x19ec], succ=[0x1a43, 0x1ab0]
    =================================
    0x1a3e_0x0: v1a3e_0 = PHI v19e6, v1a3d
    0x1a3f: v1a3f(0x1ab0) = CONST 
    0x1a42: JUMPI v1a3f(0x1ab0), v1a3e_0

    Begin block 0x1a43
    prev=[0x1a3e], succ=[]
    =================================
    0x1a43: v1a43(0x40) = CONST 
    0x1a45: v1a45 = MLOAD v1a43(0x40)
    0x1a46: v1a46(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1a68: MSTORE v1a45, v1a46(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1a69: v1a69(0x4) = CONST 
    0x1a6b: v1a6b = ADD v1a69(0x4), v1a45
    0x1a6e: v1a6e(0x20) = CONST 
    0x1a70: v1a70 = ADD v1a6e(0x20), v1a6b
    0x1a73: v1a73 = SUB v1a70, v1a6b
    0x1a75: MSTORE v1a6b, v1a73
    0x1a76: v1a76(0xd) = CONST 
    0x1a79: MSTORE v1a70, v1a76(0xd)
    0x1a7a: v1a7a(0x20) = CONST 
    0x1a7c: v1a7c = ADD v1a7a(0x20), v1a70
    0x1a7e: v1a7e(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000) = CONST 
    0x1aa0: MSTORE v1a7c, v1a7e(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000)
    0x1aa2: v1aa2(0x20) = CONST 
    0x1aa4: v1aa4 = ADD v1aa2(0x20), v1a7c
    0x1aa8: v1aa8(0x40) = CONST 
    0x1aaa: v1aaa = MLOAD v1aa8(0x40)
    0x1aad: v1aad = SUB v1aa4, v1aaa
    0x1aaf: REVERT v1aaa, v1aad

    Begin block 0x1ab0
    prev=[0x1a3e], succ=[0x1af8, 0x1b65]
    =================================
    0x1ab2: v1ab2(0x7) = CONST 
    0x1ab4: v1ab4(0x0) = CONST 
    0x1ab7: v1ab7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1acc: v1acc = AND v1ab7(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x1acd: v1acd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae2: v1ae2 = AND v1acd(0xffffffffffffffffffffffffffffffffffffffff), v1acc
    0x1ae4: MSTORE v1ab4(0x0), v1ae2
    0x1ae5: v1ae5(0x20) = CONST 
    0x1ae7: v1ae7(0x20) = ADD v1ae5(0x20), v1ab4(0x0)
    0x1aea: MSTORE v1ae7(0x20), v1ab2(0x7)
    0x1aeb: v1aeb(0x20) = CONST 
    0x1aed: v1aed(0x40) = ADD v1aeb(0x20), v1ae7(0x20)
    0x1aee: v1aee(0x0) = CONST 
    0x1af0: v1af0 = SHA3 v1aee(0x0), v1aed(0x40)
    0x1af1: v1af1 = SLOAD v1af0
    0x1af2: v1af2 = LT v1af1, v554
    0x1af3: v1af3 = ISZERO v1af2
    0x1af4: v1af4(0x1b65) = CONST 
    0x1af7: JUMPI v1af4(0x1b65), v1af3

    Begin block 0x1af8
    prev=[0x1ab0], succ=[]
    =================================
    0x1af8: v1af8(0x40) = CONST 
    0x1afa: v1afa = MLOAD v1af8(0x40)
    0x1afb: v1afb(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1b1d: MSTORE v1afa, v1afb(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1b1e: v1b1e(0x4) = CONST 
    0x1b20: v1b20 = ADD v1b1e(0x4), v1afa
    0x1b23: v1b23(0x20) = CONST 
    0x1b25: v1b25 = ADD v1b23(0x20), v1b20
    0x1b28: v1b28 = SUB v1b25, v1b20
    0x1b2a: MSTORE v1b20, v1b28
    0x1b2b: v1b2b(0x19) = CONST 
    0x1b2e: MSTORE v1b25, v1b2b(0x19)
    0x1b2f: v1b2f(0x20) = CONST 
    0x1b31: v1b31 = ADD v1b2f(0x20), v1b25
    0x1b33: v1b33(0x667265657a652062616c616e6365206e6f7420656e6f75676800000000000000) = CONST 
    0x1b55: MSTORE v1b31, v1b33(0x667265657a652062616c616e6365206e6f7420656e6f75676800000000000000)
    0x1b57: v1b57(0x20) = CONST 
    0x1b59: v1b59 = ADD v1b57(0x20), v1b31
    0x1b5d: v1b5d(0x40) = CONST 
    0x1b5f: v1b5f = MLOAD v1b5d(0x40)
    0x1b62: v1b62 = SUB v1b59, v1b5f
    0x1b64: REVERT v1b5f, v1b62

    Begin block 0x1b65
    prev=[0x1ab0], succ=[0x1b6e, 0x1b72]
    =================================
    0x1b66: v1b66(0x0) = CONST 
    0x1b69: v1b69 = GT v554, v1b66(0x0)
    0x1b6a: v1b6a(0x1b72) = CONST 
    0x1b6d: JUMPI v1b6a(0x1b72), v1b69

    Begin block 0x1b6e
    prev=[0x1b65], succ=[]
    =================================
    0x1b6e: v1b6e(0x0) = CONST 
    0x1b71: REVERT v1b6e(0x0), v1b6e(0x0)

    Begin block 0x1b72
    prev=[0x1b65], succ=[0x1bbb]
    =================================
    0x1b73: v1b73(0x1bbb) = CONST 
    0x1b76: v1b76(0x7) = CONST 
    0x1b78: v1b78(0x0) = CONST 
    0x1b7b: v1b7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b90: v1b90 = AND v1b7b(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x1b91: v1b91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ba6: v1ba6 = AND v1b91(0xffffffffffffffffffffffffffffffffffffffff), v1b90
    0x1ba8: MSTORE v1b78(0x0), v1ba6
    0x1ba9: v1ba9(0x20) = CONST 
    0x1bab: v1bab(0x20) = ADD v1ba9(0x20), v1b78(0x0)
    0x1bae: MSTORE v1bab(0x20), v1b76(0x7)
    0x1baf: v1baf(0x20) = CONST 
    0x1bb1: v1bb1(0x40) = ADD v1baf(0x20), v1bab(0x20)
    0x1bb2: v1bb2(0x0) = CONST 
    0x1bb4: v1bb4 = SHA3 v1bb2(0x0), v1bb1(0x40)
    0x1bb5: v1bb5 = SLOAD v1bb4
    0x1bb7: v1bb7(0x233d) = CONST 
    0x1bba: v1bba_0 = CALLPRIVATE v1bb7(0x233d), v554, v1bb5, v1b73(0x1bbb)

    Begin block 0x1bbb
    prev=[0x1b72], succ=[0x1c47]
    =================================
    0x1bbc: v1bbc(0x7) = CONST 
    0x1bbe: v1bbe(0x0) = CONST 
    0x1bc1: v1bc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bd6: v1bd6 = AND v1bc1(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x1bd7: v1bd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bec: v1bec = AND v1bd7(0xffffffffffffffffffffffffffffffffffffffff), v1bd6
    0x1bee: MSTORE v1bbe(0x0), v1bec
    0x1bef: v1bef(0x20) = CONST 
    0x1bf1: v1bf1(0x20) = ADD v1bef(0x20), v1bbe(0x0)
    0x1bf4: MSTORE v1bf1(0x20), v1bbc(0x7)
    0x1bf5: v1bf5(0x20) = CONST 
    0x1bf7: v1bf7(0x40) = ADD v1bf5(0x20), v1bf1(0x20)
    0x1bf8: v1bf8(0x0) = CONST 
    0x1bfa: v1bfa = SHA3 v1bf8(0x0), v1bf7(0x40)
    0x1bfd: SSTORE v1bfa, v1bba_0
    0x1bff: v1bff(0x1c47) = CONST 
    0x1c02: v1c02(0x5) = CONST 
    0x1c04: v1c04(0x0) = CONST 
    0x1c07: v1c07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c1c: v1c1c = AND v1c07(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x1c1d: v1c1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c32: v1c32 = AND v1c1d(0xffffffffffffffffffffffffffffffffffffffff), v1c1c
    0x1c34: MSTORE v1c04(0x0), v1c32
    0x1c35: v1c35(0x20) = CONST 
    0x1c37: v1c37(0x20) = ADD v1c35(0x20), v1c04(0x0)
    0x1c3a: MSTORE v1c37(0x20), v1c02(0x5)
    0x1c3b: v1c3b(0x20) = CONST 
    0x1c3d: v1c3d(0x40) = ADD v1c3b(0x20), v1c37(0x20)
    0x1c3e: v1c3e(0x0) = CONST 
    0x1c40: v1c40 = SHA3 v1c3e(0x0), v1c3d(0x40)
    0x1c41: v1c41 = SLOAD v1c40
    0x1c43: v1c43(0x2354) = CONST 
    0x1c46: v1c46_0 = CALLPRIVATE v1c43(0x2354), v554, v1c41, v1bff(0x1c47)

    Begin block 0x1c47
    prev=[0x1bbb], succ=[0x564]
    =================================
    0x1c48: v1c48(0x5) = CONST 
    0x1c4a: v1c4a(0x0) = CONST 
    0x1c4d: v1c4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c62: v1c62 = AND v1c4d(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x1c63: v1c63(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c78: v1c78 = AND v1c63(0xffffffffffffffffffffffffffffffffffffffff), v1c62
    0x1c7a: MSTORE v1c4a(0x0), v1c78
    0x1c7b: v1c7b(0x20) = CONST 
    0x1c7d: v1c7d(0x20) = ADD v1c7b(0x20), v1c4a(0x0)
    0x1c80: MSTORE v1c7d(0x20), v1c48(0x5)
    0x1c81: v1c81(0x20) = CONST 
    0x1c83: v1c83(0x40) = ADD v1c81(0x20), v1c7d(0x20)
    0x1c84: v1c84(0x0) = CONST 
    0x1c86: v1c86 = SHA3 v1c84(0x0), v1c83(0x40)
    0x1c89: SSTORE v1c86, v1c46_0
    0x1c8c: v1c8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ca1: v1ca1 = AND v1c8c(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x1ca2: v1ca2(0x2cfce4af01bcb9d6cf6c84ee1b7c491100b8695368264146a94d71e10a63083f) = CONST 
    0x1cc4: v1cc4(0x40) = CONST 
    0x1cc6: v1cc6 = MLOAD v1cc4(0x40)
    0x1cca: MSTORE v1cc6, v554
    0x1ccb: v1ccb(0x20) = CONST 
    0x1ccd: v1ccd = ADD v1ccb(0x20), v1cc6
    0x1cd1: v1cd1(0x40) = CONST 
    0x1cd3: v1cd3 = MLOAD v1cd1(0x40)
    0x1cd6: v1cd6 = SUB v1ccd, v1cd3
    0x1cd8: LOG2 v1cd3, v1cd6, v1ca2(0x2cfce4af01bcb9d6cf6c84ee1b7c491100b8695368264146a94d71e10a63083f), v1ca1
    0x1cd9: v1cd9(0x1) = CONST 
    0x1ce1: JUMP v519(0x564)

    Begin block 0x564
    prev=[0x1c47], succ=[]
    =================================
    0x565: v565(0x40) = CONST 
    0x567: v567 = MLOAD v565(0x40)
    0x56a: v56a = ISZERO v1cd9(0x1)
    0x56b: v56b = ISZERO v56a
    0x56c: v56c = ISZERO v56b
    0x56d: v56d = ISZERO v56c
    0x56f: MSTORE v567, v56d
    0x570: v570(0x20) = CONST 
    0x572: v572 = ADD v570(0x20), v567
    0x576: v576(0x40) = CONST 
    0x578: v578 = MLOAD v576(0x40)
    0x57b: v57b = SUB v572, v578
    0x57d: RETURN v578, v57b

}

function pause()() public {
    Begin block 0x57e
    prev=[], succ=[0x586, 0x58a]
    =================================
    0x57f: v57f = CALLVALUE 
    0x581: v581 = ISZERO v57f
    0x582: v582(0x58a) = CONST 
    0x585: JUMPI v582(0x58a), v581

    Begin block 0x586
    prev=[0x57e], succ=[]
    =================================
    0x586: v586(0x0) = CONST 
    0x589: REVERT v586(0x0), v586(0x0)

    Begin block 0x58a
    prev=[0x57e], succ=[0x1ce2]
    =================================
    0x58c: v58c(0x593) = CONST 
    0x58f: v58f(0x1ce2) = CONST 
    0x592: JUMP v58f(0x1ce2)

    Begin block 0x1ce2
    prev=[0x58a], succ=[0x1d39, 0x1d8b]
    =================================
    0x1ce3: v1ce3(0x2) = CONST 
    0x1ce5: v1ce5(0x1) = CONST 
    0x1ce8: v1ce8 = SLOAD v1ce3(0x2)
    0x1cea: v1cea(0x100) = CONST 
    0x1ced: v1ced(0x100) = EXP v1cea(0x100), v1ce5(0x1)
    0x1cef: v1cef = DIV v1ce8, v1ced(0x100)
    0x1cf0: v1cf0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d05: v1d05 = AND v1cf0(0xffffffffffffffffffffffffffffffffffffffff), v1cef
    0x1d06: v1d06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d1b: v1d1b = AND v1d06(0xffffffffffffffffffffffffffffffffffffffff), v1d05
    0x1d1c: v1d1c = CALLER 
    0x1d1d: v1d1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d32: v1d32 = AND v1d1d(0xffffffffffffffffffffffffffffffffffffffff), v1d1c
    0x1d33: v1d33 = EQ v1d32, v1d1b
    0x1d35: v1d35(0x1d8b) = CONST 
    0x1d38: JUMPI v1d35(0x1d8b), v1d33

    Begin block 0x1d39
    prev=[0x1ce2], succ=[0x1d8b]
    =================================
    0x1d3a: v1d3a(0x3) = CONST 
    0x1d3c: v1d3c(0x0) = CONST 
    0x1d3f: v1d3f = SLOAD v1d3a(0x3)
    0x1d41: v1d41(0x100) = CONST 
    0x1d44: v1d44(0x1) = EXP v1d41(0x100), v1d3c(0x0)
    0x1d46: v1d46 = DIV v1d3f, v1d44(0x1)
    0x1d47: v1d47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d5c: v1d5c = AND v1d47(0xffffffffffffffffffffffffffffffffffffffff), v1d46
    0x1d5d: v1d5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d72: v1d72 = AND v1d5d(0xffffffffffffffffffffffffffffffffffffffff), v1d5c
    0x1d73: v1d73 = CALLER 
    0x1d74: v1d74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d89: v1d89 = AND v1d74(0xffffffffffffffffffffffffffffffffffffffff), v1d73
    0x1d8a: v1d8a = EQ v1d89, v1d72
    0xa1e6: va1e6(0x1d8b) = CONST 
    0xa206: JUMP va1e6(0x1d8b)

    Begin block 0x1d8b
    prev=[0x1ce2, 0x1d39], succ=[0x1d90, 0x1dfd]
    =================================
    0x1d8b_0x0: v1d8b_0 = PHI v1d33, v1d8a
    0x1d8c: v1d8c(0x1dfd) = CONST 
    0x1d8f: JUMPI v1d8c(0x1dfd), v1d8b_0

    Begin block 0x1d90
    prev=[0x1d8b], succ=[]
    =================================
    0x1d90: v1d90(0x40) = CONST 
    0x1d92: v1d92 = MLOAD v1d90(0x40)
    0x1d93: v1d93(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1db5: MSTORE v1d92, v1d93(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1db6: v1db6(0x4) = CONST 
    0x1db8: v1db8 = ADD v1db6(0x4), v1d92
    0x1dbb: v1dbb(0x20) = CONST 
    0x1dbd: v1dbd = ADD v1dbb(0x20), v1db8
    0x1dc0: v1dc0 = SUB v1dbd, v1db8
    0x1dc2: MSTORE v1db8, v1dc0
    0x1dc3: v1dc3(0xd) = CONST 
    0x1dc6: MSTORE v1dbd, v1dc3(0xd)
    0x1dc7: v1dc7(0x20) = CONST 
    0x1dc9: v1dc9 = ADD v1dc7(0x20), v1dbd
    0x1dcb: v1dcb(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000) = CONST 
    0x1ded: MSTORE v1dc9, v1dcb(0x6e6f207065726d697373696f6e00000000000000000000000000000000000000)
    0x1def: v1def(0x20) = CONST 
    0x1df1: v1df1 = ADD v1def(0x20), v1dc9
    0x1df5: v1df5(0x40) = CONST 
    0x1df7: v1df7 = MLOAD v1df5(0x40)
    0x1dfa: v1dfa = SUB v1df1, v1df7
    0x1dfc: REVERT v1df7, v1dfa

    Begin block 0x1dfd
    prev=[0x1d8b], succ=[0x593]
    =================================
    0x1dfe: v1dfe(0x1) = CONST 
    0x1e00: v1e00(0x3) = CONST 
    0x1e02: v1e02(0x14) = CONST 
    0x1e04: v1e04(0x100) = CONST 
    0x1e07: v1e07(0x10000000000000000000000000000000000000000) = EXP v1e04(0x100), v1e02(0x14)
    0x1e09: v1e09 = SLOAD v1e00(0x3)
    0x1e0b: v1e0b(0xff) = CONST 
    0x1e0d: v1e0d(0xff0000000000000000000000000000000000000000) = MUL v1e0b(0xff), v1e07(0x10000000000000000000000000000000000000000)
    0x1e0e: v1e0e(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1e0d(0xff0000000000000000000000000000000000000000)
    0x1e0f: v1e0f = AND v1e0e(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1e09
    0x1e12: v1e12(0x0) = ISZERO v1dfe(0x1)
    0x1e13: v1e13(0x1) = ISZERO v1e12(0x0)
    0x1e14: v1e14(0x10000000000000000000000000000000000000000) = MUL v1e13(0x1), v1e07(0x10000000000000000000000000000000000000000)
    0x1e15: v1e15 = OR v1e14(0x10000000000000000000000000000000000000000), v1e0f
    0x1e17: SSTORE v1e00(0x3), v1e15
    0x1e19: v1e19 = CALLER 
    0x1e1a: v1e1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e2f: v1e2f = AND v1e1a(0xffffffffffffffffffffffffffffffffffffffff), v1e19
    0x1e30: v1e30(0x5ee71a369c8672edded508e624ffc9257fa1ae6886ef32905c18e60196bca399) = CONST 
    0x1e51: v1e51(0x40) = CONST 
    0x1e53: v1e53 = MLOAD v1e51(0x40)
    0x1e54: v1e54(0x40) = CONST 
    0x1e56: v1e56 = MLOAD v1e54(0x40)
    0x1e59: v1e59 = SUB v1e53, v1e56
    0x1e5b: LOG2 v1e56, v1e59, v1e30(0x5ee71a369c8672edded508e624ffc9257fa1ae6886ef32905c18e60196bca399), v1e2f
    0x1e5c: JUMP v58c(0x593)

    Begin block 0x593
    prev=[0x1dfd], succ=[]
    =================================
    0x594: STOP 

}

function owner()() public {
    Begin block 0x595
    prev=[], succ=[0x59d, 0x5a1]
    =================================
    0x596: v596 = CALLVALUE 
    0x598: v598 = ISZERO v596
    0x599: v599(0x5a1) = CONST 
    0x59c: JUMPI v599(0x5a1), v598

    Begin block 0x59d
    prev=[0x595], succ=[]
    =================================
    0x59d: v59d(0x0) = CONST 
    0x5a0: REVERT v59d(0x0), v59d(0x0)

    Begin block 0x5a1
    prev=[0x595], succ=[0x1e5d]
    =================================
    0x5a3: v5a3(0x5aa) = CONST 
    0x5a6: v5a6(0x1e5d) = CONST 
    0x5a9: JUMP v5a6(0x1e5d)

    Begin block 0x1e5d
    prev=[0x5a1], succ=[0x5aa]
    =================================
    0x1e5e: v1e5e(0x2) = CONST 
    0x1e60: v1e60(0x1) = CONST 
    0x1e63: v1e63 = SLOAD v1e5e(0x2)
    0x1e65: v1e65(0x100) = CONST 
    0x1e68: v1e68(0x100) = EXP v1e65(0x100), v1e60(0x1)
    0x1e6a: v1e6a = DIV v1e63, v1e68(0x100)
    0x1e6b: v1e6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e80: v1e80 = AND v1e6b(0xffffffffffffffffffffffffffffffffffffffff), v1e6a
    0x1e82: JUMP v5a3(0x5aa)

    Begin block 0x5aa
    prev=[0x1e5d], succ=[]
    =================================
    0x5ab: v5ab(0x40) = CONST 
    0x5ad: v5ad = MLOAD v5ab(0x40)
    0x5b0: v5b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c5: v5c5 = AND v5b0(0xffffffffffffffffffffffffffffffffffffffff), v1e80
    0x5c6: v5c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5db: v5db = AND v5c6(0xffffffffffffffffffffffffffffffffffffffff), v5c5
    0x5dd: MSTORE v5ad, v5db
    0x5de: v5de(0x20) = CONST 
    0x5e0: v5e0 = ADD v5de(0x20), v5ad
    0x5e4: v5e4(0x40) = CONST 
    0x5e6: v5e6 = MLOAD v5e4(0x40)
    0x5e9: v5e9 = SUB v5e0, v5e6
    0x5eb: RETURN v5e6, v5e9

}

function symbol()() public {
    Begin block 0x5ec
    prev=[], succ=[0x5f4, 0x5f8]
    =================================
    0x5ed: v5ed = CALLVALUE 
    0x5ef: v5ef = ISZERO v5ed
    0x5f0: v5f0(0x5f8) = CONST 
    0x5f3: JUMPI v5f0(0x5f8), v5ef

    Begin block 0x5f4
    prev=[0x5ec], succ=[]
    =================================
    0x5f4: v5f4(0x0) = CONST 
    0x5f7: REVERT v5f4(0x0), v5f4(0x0)

    Begin block 0x5f8
    prev=[0x5ec], succ=[0x601]
    =================================
    0x5fa: v5fa(0x601) = CONST 
    0x5fd: v5fd(0x1e83) = CONST 
    0x600: v600_0, v600_1 = CALLPRIVATE v5fd(0x1e83), v5fa(0x601)

    Begin block 0x601
    prev=[0x5f8], succ=[0x626]
    =================================
    0x602: v602(0x40) = CONST 
    0x604: v604 = MLOAD v602(0x40)
    0x607: v607(0x20) = CONST 
    0x609: v609 = ADD v607(0x20), v604
    0x60c: v60c = SUB v609, v604
    0x60e: MSTORE v604, v60c
    0x612: v612 = MLOAD v600_0
    0x614: MSTORE v609, v612
    0x615: v615(0x20) = CONST 
    0x617: v617 = ADD v615(0x20), v609
    0x61b: v61b = MLOAD v600_0
    0x61d: v61d(0x20) = CONST 
    0x61f: v61f = ADD v61d(0x20), v600_0
    0x624: v624(0x0) = CONST 
    0x5be6: v5be6(0x626) = CONST 
    0x5c06: JUMP v5be6(0x626)

    Begin block 0x626
    prev=[0x601, 0x62f], succ=[0x62f, 0x641]
    =================================
    0x626_0x0: v626_0 = PHI v624(0x0), v63a
    0x629: v629 = LT v626_0, v61b
    0x62a: v62a = ISZERO v629
    0x62b: v62b(0x641) = CONST 
    0x62e: JUMPI v62b(0x641), v62a

    Begin block 0x62f
    prev=[0x626], succ=[0x626]
    =================================
    0x62f_0x0: v62f_0 = PHI v624(0x0), v63a
    0x631: v631 = ADD v61f, v62f_0
    0x632: v632 = MLOAD v631
    0x635: v635 = ADD v617, v62f_0
    0x636: MSTORE v635, v632
    0x637: v637(0x20) = CONST 
    0x63a: v63a = ADD v62f_0, v637(0x20)
    0x63d: v63d(0x626) = CONST 
    0x640: JUMP v63d(0x626)

    Begin block 0x641
    prev=[0x626], succ=[0x655, 0x66e]
    =================================
    0x64a: v64a = ADD v61b, v617
    0x64c: v64c(0x1f) = CONST 
    0x64e: v64e = AND v64c(0x1f), v61b
    0x650: v650 = ISZERO v64e
    0x651: v651(0x66e) = CONST 
    0x654: JUMPI v651(0x66e), v650

    Begin block 0x655
    prev=[0x641], succ=[0x66e]
    =================================
    0x657: v657 = SUB v64a, v64e
    0x659: v659 = MLOAD v657
    0x65a: v65a(0x1) = CONST 
    0x65d: v65d(0x20) = CONST 
    0x65f: v65f = SUB v65d(0x20), v64e
    0x660: v660(0x100) = CONST 
    0x663: v663 = EXP v660(0x100), v65f
    0x664: v664 = SUB v663, v65a(0x1)
    0x665: v665 = NOT v664
    0x666: v666 = AND v665, v659
    0x668: MSTORE v657, v666
    0x669: v669(0x20) = CONST 
    0x66b: v66b = ADD v669(0x20), v657
    0x65e6: v65e6(0x66e) = CONST 
    0x6606: JUMP v65e6(0x66e)

    Begin block 0x66e
    prev=[0x641, 0x655], succ=[]
    =================================
    0x66e_0x1: v66e_1 = PHI v64a, v66b
    0x674: v674(0x40) = CONST 
    0x676: v676 = MLOAD v674(0x40)
    0x679: v679 = SUB v66e_1, v676
    0x67b: RETURN v676, v679

}

function transfer(address,uint256)() public {
    Begin block 0x67c
    prev=[], succ=[0x684, 0x688]
    =================================
    0x67d: v67d = CALLVALUE 
    0x67f: v67f = ISZERO v67d
    0x680: v680(0x688) = CONST 
    0x683: JUMPI v680(0x688), v67f

    Begin block 0x684
    prev=[0x67c], succ=[]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: REVERT v684(0x0), v684(0x0)

    Begin block 0x688
    prev=[0x67c], succ=[0x69b, 0x69f]
    =================================
    0x68a: v68a(0x6d5) = CONST 
    0x68d: v68d(0x4) = CONST 
    0x690: v690 = CALLDATASIZE 
    0x691: v691 = SUB v690, v68d(0x4)
    0x692: v692(0x40) = CONST 
    0x695: v695 = LT v691, v692(0x40)
    0x696: v696 = ISZERO v695
    0x697: v697(0x69f) = CONST 
    0x69a: JUMPI v697(0x69f), v696

    Begin block 0x69b
    prev=[0x688], succ=[]
    =================================
    0x69b: v69b(0x0) = CONST 
    0x69e: REVERT v69b(0x0), v69b(0x0)

    Begin block 0x69f
    prev=[0x688], succ=[0x1f21]
    =================================
    0x6a1: v6a1 = ADD v68d(0x4), v691
    0x6a5: v6a5 = CALLDATALOAD v68d(0x4)
    0x6a6: v6a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6bb: v6bb = AND v6a6(0xffffffffffffffffffffffffffffffffffffffff), v6a5
    0x6bd: v6bd(0x20) = CONST 
    0x6bf: v6bf = ADD v6bd(0x20), v68d(0x4)
    0x6c5: v6c5 = CALLDATALOAD v6bf
    0x6c7: v6c7(0x20) = CONST 
    0x6c9: v6c9 = ADD v6c7(0x20), v6bf
    0x6d1: v6d1(0x1f21) = CONST 
    0x6d4: JUMP v6d1(0x1f21)

    Begin block 0x1f21
    prev=[0x69f], succ=[0x1f39, 0x1fa6]
    =================================
    0x1f22: v1f22(0x0) = CONST 
    0x1f24: v1f24(0x3) = CONST 
    0x1f26: v1f26(0x14) = CONST 
    0x1f29: v1f29 = SLOAD v1f24(0x3)
    0x1f2b: v1f2b(0x100) = CONST 
    0x1f2e: v1f2e(0x10000000000000000000000000000000000000000) = EXP v1f2b(0x100), v1f26(0x14)
    0x1f30: v1f30 = DIV v1f29, v1f2e(0x10000000000000000000000000000000000000000)
    0x1f31: v1f31(0xff) = CONST 
    0x1f33: v1f33 = AND v1f31(0xff), v1f30
    0x1f34: v1f34 = ISZERO v1f33
    0x1f35: v1f35(0x1fa6) = CONST 
    0x1f38: JUMPI v1f35(0x1fa6), v1f34

    Begin block 0x1f39
    prev=[0x1f21], succ=[]
    =================================
    0x1f39: v1f39(0x40) = CONST 
    0x1f3b: v1f3b = MLOAD v1f39(0x40)
    0x1f3c: v1f3c(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1f5e: MSTORE v1f3b, v1f3c(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1f5f: v1f5f(0x4) = CONST 
    0x1f61: v1f61 = ADD v1f5f(0x4), v1f3b
    0x1f64: v1f64(0x20) = CONST 
    0x1f66: v1f66 = ADD v1f64(0x20), v1f61
    0x1f69: v1f69 = SUB v1f66, v1f61
    0x1f6b: MSTORE v1f61, v1f69
    0x1f6c: v1f6c(0x12) = CONST 
    0x1f6f: MSTORE v1f66, v1f6c(0x12)
    0x1f70: v1f70(0x20) = CONST 
    0x1f72: v1f72 = ADD v1f70(0x20), v1f66
    0x1f74: v1f74(0x636f6e7472616374206973207061757365640000000000000000000000000000) = CONST 
    0x1f96: MSTORE v1f72, v1f74(0x636f6e7472616374206973207061757365640000000000000000000000000000)
    0x1f98: v1f98(0x20) = CONST 
    0x1f9a: v1f9a = ADD v1f98(0x20), v1f72
    0x1f9e: v1f9e(0x40) = CONST 
    0x1fa0: v1fa0 = MLOAD v1f9e(0x40)
    0x1fa3: v1fa3 = SUB v1f9a, v1fa0
    0x1fa5: REVERT v1fa0, v1fa3

    Begin block 0x1fa6
    prev=[0x1f21], succ=[0x1fdc, 0x202c]
    =================================
    0x1fa7: v1fa7(0x0) = CONST 
    0x1fa9: v1fa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fbe: v1fbe(0x0) = AND v1fa9(0xffffffffffffffffffffffffffffffffffffffff), v1fa7(0x0)
    0x1fc0: v1fc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fd5: v1fd5 = AND v1fc0(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x1fd6: v1fd6 = EQ v1fd5, v1fbe(0x0)
    0x1fd7: v1fd7 = ISZERO v1fd6
    0x1fd8: v1fd8(0x202c) = CONST 
    0x1fdb: JUMPI v1fd8(0x202c), v1fd7

    Begin block 0x1fdc
    prev=[0x1fa6], succ=[]
    =================================
    0x1fdc: v1fdc(0x40) = CONST 
    0x1fde: v1fde = MLOAD v1fdc(0x40)
    0x1fdf: v1fdf(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2001: MSTORE v1fde, v1fdf(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2002: v2002(0x4) = CONST 
    0x2004: v2004 = ADD v2002(0x4), v1fde
    0x2007: v2007(0x20) = CONST 
    0x2009: v2009 = ADD v2007(0x20), v2004
    0x200c: v200c = SUB v2009, v2004
    0x200e: MSTORE v2004, v200c
    0x200f: v200f(0x25) = CONST 
    0x2012: MSTORE v2009, v200f(0x25)
    0x2013: v2013(0x20) = CONST 
    0x2015: v2015 = ADD v2013(0x20), v2009
    0x2017: v2017(0x2397) = CONST 
    0x201a: v201a(0x25) = CONST 
    0x201d: CODECOPY v2015, v2017(0x2397), v201a(0x25)
    0x201e: v201e(0x40) = CONST 
    0x2020: v2020 = ADD v201e(0x40), v2015
    0x2024: v2024(0x40) = CONST 
    0x2026: v2026 = MLOAD v2024(0x40)
    0x2029: v2029 = SUB v2020, v2026
    0x202b: REVERT v2026, v2029

    Begin block 0x202c
    prev=[0x1fa6], succ=[0x2035, 0x2039]
    =================================
    0x202d: v202d(0x0) = CONST 
    0x2030: v2030 = GT v6c5, v202d(0x0)
    0x2031: v2031(0x2039) = CONST 
    0x2034: JUMPI v2031(0x2039), v2030

    Begin block 0x2035
    prev=[0x202c], succ=[]
    =================================
    0x2035: v2035(0x0) = CONST 
    0x2038: REVERT v2035(0x0), v2035(0x0)

    Begin block 0x2039
    prev=[0x202c], succ=[0x2080, 0x20ed]
    =================================
    0x203b: v203b(0x5) = CONST 
    0x203d: v203d(0x0) = CONST 
    0x203f: v203f = CALLER 
    0x2040: v2040(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2055: v2055 = AND v2040(0xffffffffffffffffffffffffffffffffffffffff), v203f
    0x2056: v2056(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x206b: v206b = AND v2056(0xffffffffffffffffffffffffffffffffffffffff), v2055
    0x206d: MSTORE v203d(0x0), v206b
    0x206e: v206e(0x20) = CONST 
    0x2070: v2070(0x20) = ADD v206e(0x20), v203d(0x0)
    0x2073: MSTORE v2070(0x20), v203b(0x5)
    0x2074: v2074(0x20) = CONST 
    0x2076: v2076(0x40) = ADD v2074(0x20), v2070(0x20)
    0x2077: v2077(0x0) = CONST 
    0x2079: v2079 = SHA3 v2077(0x0), v2076(0x40)
    0x207a: v207a = SLOAD v2079
    0x207b: v207b = GT v207a, v6c5
    0x207c: v207c(0x20ed) = CONST 
    0x207f: JUMPI v207c(0x20ed), v207b

    Begin block 0x2080
    prev=[0x2039], succ=[]
    =================================
    0x2080: v2080(0x40) = CONST 
    0x2082: v2082 = MLOAD v2080(0x40)
    0x2083: v2083(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x20a5: MSTORE v2082, v2083(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x20a6: v20a6(0x4) = CONST 
    0x20a8: v20a8 = ADD v20a6(0x4), v2082
    0x20ab: v20ab(0x20) = CONST 
    0x20ad: v20ad = ADD v20ab(0x20), v20a8
    0x20b0: v20b0 = SUB v20ad, v20a8
    0x20b2: MSTORE v20a8, v20b0
    0x20b3: v20b3(0x12) = CONST 
    0x20b6: MSTORE v20ad, v20b3(0x12)
    0x20b7: v20b7(0x20) = CONST 
    0x20b9: v20b9 = ADD v20b7(0x20), v20ad
    0x20bb: v20bb(0x62616c616e6365206e6f7420656e6f7574680000000000000000000000000000) = CONST 
    0x20dd: MSTORE v20b9, v20bb(0x62616c616e6365206e6f7420656e6f7574680000000000000000000000000000)
    0x20df: v20df(0x20) = CONST 
    0x20e1: v20e1 = ADD v20df(0x20), v20b9
    0x20e5: v20e5(0x40) = CONST 
    0x20e7: v20e7 = MLOAD v20e5(0x40)
    0x20ea: v20ea = SUB v20e1, v20e7
    0x20ec: REVERT v20e7, v20ea

    Begin block 0x20ed
    prev=[0x2039], succ=[0x2175, 0x2179]
    =================================
    0x20ee: v20ee(0x5) = CONST 
    0x20f0: v20f0(0x0) = CONST 
    0x20f3: v20f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2108: v2108 = AND v20f3(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x2109: v2109(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x211e: v211e = AND v2109(0xffffffffffffffffffffffffffffffffffffffff), v2108
    0x2120: MSTORE v20f0(0x0), v211e
    0x2121: v2121(0x20) = CONST 
    0x2123: v2123(0x20) = ADD v2121(0x20), v20f0(0x0)
    0x2126: MSTORE v2123(0x20), v20ee(0x5)
    0x2127: v2127(0x20) = CONST 
    0x2129: v2129(0x40) = ADD v2127(0x20), v2123(0x20)
    0x212a: v212a(0x0) = CONST 
    0x212c: v212c = SHA3 v212a(0x0), v2129(0x40)
    0x212d: v212d = SLOAD v212c
    0x212f: v212f(0x5) = CONST 
    0x2131: v2131(0x0) = CONST 
    0x2134: v2134(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2149: v2149 = AND v2134(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x214a: v214a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x215f: v215f = AND v214a(0xffffffffffffffffffffffffffffffffffffffff), v2149
    0x2161: MSTORE v2131(0x0), v215f
    0x2162: v2162(0x20) = CONST 
    0x2164: v2164(0x20) = ADD v2162(0x20), v2131(0x0)
    0x2167: MSTORE v2164(0x20), v212f(0x5)
    0x2168: v2168(0x20) = CONST 
    0x216a: v216a(0x40) = ADD v2168(0x20), v2164(0x20)
    0x216b: v216b(0x0) = CONST 
    0x216d: v216d = SHA3 v216b(0x0), v216a(0x40)
    0x216e: v216e = SLOAD v216d
    0x216f: v216f = ADD v216e, v6c5
    0x2170: v2170 = GT v216f, v212d
    0x2171: v2171(0x2179) = CONST 
    0x2174: JUMPI v2171(0x2179), v2170

    Begin block 0x2175
    prev=[0x20ed], succ=[]
    =================================
    0x2175: v2175(0x0) = CONST 
    0x2178: REVERT v2175(0x0), v2175(0x0)

    Begin block 0x2179
    prev=[0x20ed], succ=[0x21c2]
    =================================
    0x217a: v217a(0x21c2) = CONST 
    0x217d: v217d(0x5) = CONST 
    0x217f: v217f(0x0) = CONST 
    0x2181: v2181 = CALLER 
    0x2182: v2182(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2197: v2197 = AND v2182(0xffffffffffffffffffffffffffffffffffffffff), v2181
    0x2198: v2198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21ad: v21ad = AND v2198(0xffffffffffffffffffffffffffffffffffffffff), v2197
    0x21af: MSTORE v217f(0x0), v21ad
    0x21b0: v21b0(0x20) = CONST 
    0x21b2: v21b2(0x20) = ADD v21b0(0x20), v217f(0x0)
    0x21b5: MSTORE v21b2(0x20), v217d(0x5)
    0x21b6: v21b6(0x20) = CONST 
    0x21b8: v21b8(0x40) = ADD v21b6(0x20), v21b2(0x20)
    0x21b9: v21b9(0x0) = CONST 
    0x21bb: v21bb = SHA3 v21b9(0x0), v21b8(0x40)
    0x21bc: v21bc = SLOAD v21bb
    0x21be: v21be(0x233d) = CONST 
    0x21c1: v21c1_0 = CALLPRIVATE v21be(0x233d), v6c5, v21bc, v217a(0x21c2)

    Begin block 0x21c2
    prev=[0x2179], succ=[0x224e]
    =================================
    0x21c3: v21c3(0x5) = CONST 
    0x21c5: v21c5(0x0) = CONST 
    0x21c7: v21c7 = CALLER 
    0x21c8: v21c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21dd: v21dd = AND v21c8(0xffffffffffffffffffffffffffffffffffffffff), v21c7
    0x21de: v21de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f3: v21f3 = AND v21de(0xffffffffffffffffffffffffffffffffffffffff), v21dd
    0x21f5: MSTORE v21c5(0x0), v21f3
    0x21f6: v21f6(0x20) = CONST 
    0x21f8: v21f8(0x20) = ADD v21f6(0x20), v21c5(0x0)
    0x21fb: MSTORE v21f8(0x20), v21c3(0x5)
    0x21fc: v21fc(0x20) = CONST 
    0x21fe: v21fe(0x40) = ADD v21fc(0x20), v21f8(0x20)
    0x21ff: v21ff(0x0) = CONST 
    0x2201: v2201 = SHA3 v21ff(0x0), v21fe(0x40)
    0x2204: SSTORE v2201, v21c1_0
    0x2206: v2206(0x224e) = CONST 
    0x2209: v2209(0x5) = CONST 
    0x220b: v220b(0x0) = CONST 
    0x220e: v220e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2223: v2223 = AND v220e(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x2224: v2224(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2239: v2239 = AND v2224(0xffffffffffffffffffffffffffffffffffffffff), v2223
    0x223b: MSTORE v220b(0x0), v2239
    0x223c: v223c(0x20) = CONST 
    0x223e: v223e(0x20) = ADD v223c(0x20), v220b(0x0)
    0x2241: MSTORE v223e(0x20), v2209(0x5)
    0x2242: v2242(0x20) = CONST 
    0x2244: v2244(0x40) = ADD v2242(0x20), v223e(0x20)
    0x2245: v2245(0x0) = CONST 
    0x2247: v2247 = SHA3 v2245(0x0), v2244(0x40)
    0x2248: v2248 = SLOAD v2247
    0x224a: v224a(0x2354) = CONST 
    0x224d: v224d_0 = CALLPRIVATE v224a(0x2354), v6c5, v2248, v2206(0x224e)

    Begin block 0x224e
    prev=[0x21c2], succ=[0x6d5]
    =================================
    0x224f: v224f(0x5) = CONST 
    0x2251: v2251(0x0) = CONST 
    0x2254: v2254(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2269: v2269 = AND v2254(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x226a: v226a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x227f: v227f = AND v226a(0xffffffffffffffffffffffffffffffffffffffff), v2269
    0x2281: MSTORE v2251(0x0), v227f
    0x2282: v2282(0x20) = CONST 
    0x2284: v2284(0x20) = ADD v2282(0x20), v2251(0x0)
    0x2287: MSTORE v2284(0x20), v224f(0x5)
    0x2288: v2288(0x20) = CONST 
    0x228a: v228a(0x40) = ADD v2288(0x20), v2284(0x20)
    0x228b: v228b(0x0) = CONST 
    0x228d: v228d = SHA3 v228b(0x0), v228a(0x40)
    0x2290: SSTORE v228d, v224d_0
    0x2293: v2293(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22a8: v22a8 = AND v2293(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x22a9: v22a9 = CALLER 
    0x22aa: v22aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22bf: v22bf = AND v22aa(0xffffffffffffffffffffffffffffffffffffffff), v22a9
    0x22c0: v22c0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x22e2: v22e2(0x40) = CONST 
    0x22e4: v22e4 = MLOAD v22e2(0x40)
    0x22e8: MSTORE v22e4, v6c5
    0x22e9: v22e9(0x20) = CONST 
    0x22eb: v22eb = ADD v22e9(0x20), v22e4
    0x22ef: v22ef(0x40) = CONST 
    0x22f1: v22f1 = MLOAD v22ef(0x40)
    0x22f4: v22f4 = SUB v22eb, v22f1
    0x22f6: LOG3 v22f1, v22f4, v22c0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v22bf, v22a8
    0x22f7: v22f7(0x1) = CONST 
    0x22ff: JUMP v68a(0x6d5)

    Begin block 0x6d5
    prev=[0x224e], succ=[]
    =================================
    0x6d6: v6d6(0x40) = CONST 
    0x6d8: v6d8 = MLOAD v6d6(0x40)
    0x6db: v6db = ISZERO v22f7(0x1)
    0x6dc: v6dc = ISZERO v6db
    0x6dd: v6dd = ISZERO v6dc
    0x6de: v6de = ISZERO v6dd
    0x6e0: MSTORE v6d8, v6de
    0x6e1: v6e1(0x20) = CONST 
    0x6e3: v6e3 = ADD v6e1(0x20), v6d8
    0x6e7: v6e7(0x40) = CONST 
    0x6e9: v6e9 = MLOAD v6e7(0x40)
    0x6ec: v6ec = SUB v6e3, v6e9
    0x6ee: RETURN v6e9, v6ec

}

function freezeOf(address)() public {
    Begin block 0x6ef
    prev=[], succ=[0x6f7, 0x6fb]
    =================================
    0x6f0: v6f0 = CALLVALUE 
    0x6f2: v6f2 = ISZERO v6f0
    0x6f3: v6f3(0x6fb) = CONST 
    0x6f6: JUMPI v6f3(0x6fb), v6f2

    Begin block 0x6f7
    prev=[0x6ef], succ=[]
    =================================
    0x6f7: v6f7(0x0) = CONST 
    0x6fa: REVERT v6f7(0x0), v6f7(0x0)

    Begin block 0x6fb
    prev=[0x6ef], succ=[0x70e, 0x712]
    =================================
    0x6fd: v6fd(0x73e) = CONST 
    0x700: v700(0x4) = CONST 
    0x703: v703 = CALLDATASIZE 
    0x704: v704 = SUB v703, v700(0x4)
    0x705: v705(0x20) = CONST 
    0x708: v708 = LT v704, v705(0x20)
    0x709: v709 = ISZERO v708
    0x70a: v70a(0x712) = CONST 
    0x70d: JUMPI v70a(0x712), v709

    Begin block 0x70e
    prev=[0x6fb], succ=[]
    =================================
    0x70e: v70e(0x0) = CONST 
    0x711: REVERT v70e(0x0), v70e(0x0)

    Begin block 0x712
    prev=[0x6fb], succ=[0x2300]
    =================================
    0x714: v714 = ADD v700(0x4), v704
    0x718: v718 = CALLDATALOAD v700(0x4)
    0x719: v719(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72e: v72e = AND v719(0xffffffffffffffffffffffffffffffffffffffff), v718
    0x730: v730(0x20) = CONST 
    0x732: v732 = ADD v730(0x20), v700(0x4)
    0x73a: v73a(0x2300) = CONST 
    0x73d: JUMP v73a(0x2300)

    Begin block 0x2300
    prev=[0x712], succ=[0x73e]
    =================================
    0x2301: v2301(0x7) = CONST 
    0x2303: v2303(0x20) = CONST 
    0x2305: MSTORE v2303(0x20), v2301(0x7)
    0x2307: v2307(0x0) = CONST 
    0x2309: MSTORE v2307(0x0), v72e
    0x230a: v230a(0x40) = CONST 
    0x230c: v230c(0x0) = CONST 
    0x230e: v230e = SHA3 v230c(0x0), v230a(0x40)
    0x230f: v230f(0x0) = CONST 
    0x2315: v2315 = SLOAD v230e
    0x2317: JUMP v6fd(0x73e)

    Begin block 0x73e
    prev=[0x2300], succ=[]
    =================================
    0x73f: v73f(0x40) = CONST 
    0x741: v741 = MLOAD v73f(0x40)
    0x745: MSTORE v741, v2315
    0x746: v746(0x20) = CONST 
    0x748: v748 = ADD v746(0x20), v741
    0x74c: v74c(0x40) = CONST 
    0x74e: v74e = MLOAD v74c(0x40)
    0x751: v751 = SUB v748, v74e
    0x753: RETURN v74e, v751

}

function allowance(address,address)() public {
    Begin block 0x754
    prev=[], succ=[0x75c, 0x760]
    =================================
    0x755: v755 = CALLVALUE 
    0x757: v757 = ISZERO v755
    0x758: v758(0x760) = CONST 
    0x75b: JUMPI v758(0x760), v757

    Begin block 0x75c
    prev=[0x754], succ=[]
    =================================
    0x75c: v75c(0x0) = CONST 
    0x75f: REVERT v75c(0x0), v75c(0x0)

    Begin block 0x760
    prev=[0x754], succ=[0x773, 0x777]
    =================================
    0x762: v762(0x7c3) = CONST 
    0x765: v765(0x4) = CONST 
    0x768: v768 = CALLDATASIZE 
    0x769: v769 = SUB v768, v765(0x4)
    0x76a: v76a(0x40) = CONST 
    0x76d: v76d = LT v769, v76a(0x40)
    0x76e: v76e = ISZERO v76d
    0x76f: v76f(0x777) = CONST 
    0x772: JUMPI v76f(0x777), v76e

    Begin block 0x773
    prev=[0x760], succ=[]
    =================================
    0x773: v773(0x0) = CONST 
    0x776: REVERT v773(0x0), v773(0x0)

    Begin block 0x777
    prev=[0x760], succ=[0x2318]
    =================================
    0x779: v779 = ADD v765(0x4), v769
    0x77d: v77d = CALLDATALOAD v765(0x4)
    0x77e: v77e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x793: v793 = AND v77e(0xffffffffffffffffffffffffffffffffffffffff), v77d
    0x795: v795(0x20) = CONST 
    0x797: v797 = ADD v795(0x20), v765(0x4)
    0x79d: v79d = CALLDATALOAD v797
    0x79e: v79e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b3: v7b3 = AND v79e(0xffffffffffffffffffffffffffffffffffffffff), v79d
    0x7b5: v7b5(0x20) = CONST 
    0x7b7: v7b7 = ADD v7b5(0x20), v797
    0x7bf: v7bf(0x2318) = CONST 
    0x7c2: JUMP v7bf(0x2318)

    Begin block 0x2318
    prev=[0x777], succ=[0x7c3]
    =================================
    0x2319: v2319(0x6) = CONST 
    0x231b: v231b(0x20) = CONST 
    0x231d: MSTORE v231b(0x20), v2319(0x6)
    0x231f: v231f(0x0) = CONST 
    0x2321: MSTORE v231f(0x0), v793
    0x2322: v2322(0x40) = CONST 
    0x2324: v2324(0x0) = CONST 
    0x2326: v2326 = SHA3 v2324(0x0), v2322(0x40)
    0x2327: v2327(0x20) = CONST 
    0x2329: MSTORE v2327(0x20), v2326
    0x232b: v232b(0x0) = CONST 
    0x232d: MSTORE v232b(0x0), v7b3
    0x232e: v232e(0x40) = CONST 
    0x2330: v2330(0x0) = CONST 
    0x2332: v2332 = SHA3 v2330(0x0), v232e(0x40)
    0x2333: v2333(0x0) = CONST 
    0x233a: v233a = SLOAD v2332
    0x233c: JUMP v762(0x7c3)

    Begin block 0x7c3
    prev=[0x2318], succ=[]
    =================================
    0x7c4: v7c4(0x40) = CONST 
    0x7c6: v7c6 = MLOAD v7c4(0x40)
    0x7ca: MSTORE v7c6, v233a
    0x7cb: v7cb(0x20) = CONST 
    0x7cd: v7cd = ADD v7cb(0x20), v7c6
    0x7d1: v7d1(0x40) = CONST 
    0x7d3: v7d3 = MLOAD v7d1(0x40)
    0x7d6: v7d6 = SUB v7cd, v7d3
    0x7d8: RETURN v7d3, v7d6

}

function 0x7d9(v7d9arg0) private {
    Begin block 0x7d9
    prev=[], succ=[0x829, 0x16c2c]
    =================================
    0x7da: v7da(0x0) = CONST 
    0x7dd: v7dd = SLOAD v7da(0x0)
    0x7de: v7de(0x1) = CONST 
    0x7e1: v7e1(0x1) = CONST 
    0x7e3: v7e3 = AND v7e1(0x1), v7dd
    0x7e4: v7e4 = ISZERO v7e3
    0x7e5: v7e5(0x100) = CONST 
    0x7e8: v7e8 = MUL v7e5(0x100), v7e4
    0x7e9: v7e9 = SUB v7e8, v7de(0x1)
    0x7ea: v7ea = AND v7e9, v7dd
    0x7eb: v7eb(0x2) = CONST 
    0x7ee: v7ee = DIV v7ea, v7eb(0x2)
    0x7f0: v7f0(0x1f) = CONST 
    0x7f2: v7f2 = ADD v7f0(0x1f), v7ee
    0x7f3: v7f3(0x20) = CONST 
    0x7f7: v7f7 = DIV v7f2, v7f3(0x20)
    0x7f8: v7f8 = MUL v7f7, v7f3(0x20)
    0x7f9: v7f9(0x20) = CONST 
    0x7fb: v7fb = ADD v7f9(0x20), v7f8
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x801: v801 = ADD v7fe, v7fb
    0x802: v802(0x40) = CONST 
    0x804: MSTORE v802(0x40), v801
    0x80b: MSTORE v7fe, v7ee
    0x80c: v80c(0x20) = CONST 
    0x80e: v80e = ADD v80c(0x20), v7fe
    0x811: v811 = SLOAD v7da(0x0)
    0x812: v812(0x1) = CONST 
    0x815: v815(0x1) = CONST 
    0x817: v817 = AND v815(0x1), v811
    0x818: v818 = ISZERO v817
    0x819: v819(0x100) = CONST 
    0x81c: v81c = MUL v819(0x100), v818
    0x81d: v81d = SUB v81c, v812(0x1)
    0x81e: v81e = AND v81d, v811
    0x81f: v81f(0x2) = CONST 
    0x822: v822 = DIV v81e, v81f(0x2)
    0x824: v824 = ISZERO v822
    0x825: v825(0x16c2c) = CONST 
    0x828: JUMPI v825(0x16c2c), v824

    Begin block 0x829
    prev=[0x7d9], succ=[0x831, 0x844]
    =================================
    0x82a: v82a(0x1f) = CONST 
    0x82c: v82c = LT v82a(0x1f), v822
    0x82d: v82d(0x844) = CONST 
    0x830: JUMPI v82d(0x844), v82c

    Begin block 0x831
    prev=[0x829], succ=[0x16c53]
    =================================
    0x831: v831(0x100) = CONST 
    0x836: v836 = SLOAD v7da(0x0)
    0x837: v837 = DIV v836, v831(0x100)
    0x838: v838 = MUL v837, v831(0x100)
    0x83a: MSTORE v80e, v838
    0x83c: v83c(0x20) = CONST 
    0x83e: v83e = ADD v83c(0x20), v80e
    0x840: v840(0x16c53) = CONST 
    0x843: JUMP v840(0x16c53)

    Begin block 0x16c53
    prev=[0x831], succ=[]
    =================================
    0x16c5a: RETURNPRIVATE v7d9arg0, v7fe, v7d9arg0

    Begin block 0x844
    prev=[0x829], succ=[0x852]
    =================================
    0x846: v846 = ADD v80e, v822
    0x849: v849(0x0) = CONST 
    0x84b: MSTORE v849(0x0), v7da(0x0)
    0x84c: v84c(0x20) = CONST 
    0x84e: v84e(0x0) = CONST 
    0x850: v850 = SHA3 v84e(0x0), v84c(0x20)
    0x6fe6: v6fe6(0x852) = CONST 
    0x7006: JUMP v6fe6(0x852)

    Begin block 0x852
    prev=[0x844, 0x852], succ=[0x852, 0x866]
    =================================
    0x852_0x0: v852_0 = PHI v80e, v85e
    0x852_0x1: v852_1 = PHI v850, v85a
    0x854: v854 = SLOAD v852_1
    0x856: MSTORE v852_0, v854
    0x858: v858(0x1) = CONST 
    0x85a: v85a = ADD v858(0x1), v852_1
    0x85c: v85c(0x20) = CONST 
    0x85e: v85e = ADD v85c(0x20), v852_0
    0x861: v861 = GT v846, v85e
    0x862: v862(0x852) = CONST 
    0x865: JUMPI v862(0x852), v861

    Begin block 0x866
    prev=[0x852], succ=[0x16cc8]
    =================================
    0x868: v868 = SUB v85e, v846
    0x869: v869(0x1f) = CONST 
    0x86b: v86b = AND v869(0x1f), v868
    0x86d: v86d = ADD v846, v86b
    0x79e6: v79e6(0x16cc8) = CONST 
    0x7a06: JUMP v79e6(0x16cc8)

    Begin block 0x16cc8
    prev=[0x866], succ=[]
    =================================
    0x16ccf: RETURNPRIVATE v7d9arg0, v7fe, v7d9arg0

    Begin block 0x16c2c
    prev=[0x7d9], succ=[]
    =================================
    0x16c33: RETURNPRIVATE v7d9arg0, v7fe, v7d9arg0

}

