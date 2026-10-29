// ---- Gigahorse recovered facts ----
// Contract: b05_contract_116
// Public functions (25):
//   HP()  [0x3d18bb7f]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   blacklist(address)  [0xf9f92be4]
//   burn(uint256)  [0x42966c68]
//   burnFrom(uint256,address)  [0x8a56f3ee]
//   buyToken(address,uint256)  [0x68f8fc10]
//   decimals()  [0x313ce567]
//   distributionFinished()  [0xc108d542]
//   fallback()  [0x00000000]
//   finishDistribution()  [0x9b1cbccc]
//   getTokenBalance(address,address)  [0xc489744b]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   tokenPerETH()  [0xd207b7aa]
//   totalDistributed()  [0xefca2eed]
//   totalRemaining()  [0xd8a54360]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   valueToGive()  [0xcbcb2e23]
//   withdraw()  [0x3ccfd60b]
//   withdrawAltcoinTokens(address)  [0x2195845f]
// Storage (10 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
// Access-guarded functions (7):
//   burn(uint256) guarded by 0x2
//   burn(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   burnFrom(uint256,address) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by 0x4
//   finishDistribution() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x3
//   withdrawAltcoinTokens(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3c3b4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2c9b4: v2c9b4(0x3c3b4) = CONST 
    0x2c9d4: JUMPI v2c9b4(0x3c3b4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x3cdb4]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x6fdde03) = CONST 
    0x22: v22 = EQ v1b, v1c(0x6fdde03)
    0x2d3b4: v2d3b4(0x3cdb4) = CONST 
    0x2d3d4: JUMPI v2d3b4(0x3cdb4), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x3d7b4]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x2ddb4: v2ddb4(0x3d7b4) = CONST 
    0x2ddd4: JUMPI v2ddb4(0x3d7b4), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x3e1b4]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x2e7b4: v2e7b4(0x3e1b4) = CONST 
    0x2e7d4: JUMPI v2e7b4(0x3e1b4), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x3ebb4]
    =================================
    0x3e: v3e(0x2195845f) = CONST 
    0x43: v43 = EQ v3e(0x2195845f), v1b
    0x2f1b4: v2f1b4(0x3ebb4) = CONST 
    0x2f1d4: JUMPI v2f1b4(0x3ebb4), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x3f5b4]
    =================================
    0x49: v49(0x23b872dd) = CONST 
    0x4e: v4e = EQ v49(0x23b872dd), v1b
    0x2fbb4: v2fbb4(0x3f5b4) = CONST 
    0x2fbd4: JUMPI v2fbb4(0x3f5b4), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x3ffb4]
    =================================
    0x54: v54(0x313ce567) = CONST 
    0x59: v59 = EQ v54(0x313ce567), v1b
    0x305b4: v305b4(0x3ffb4) = CONST 
    0x305d4: JUMPI v305b4(0x3ffb4), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x409b4]
    =================================
    0x5f: v5f(0x3ccfd60b) = CONST 
    0x64: v64 = EQ v5f(0x3ccfd60b), v1b
    0x30fb4: v30fb4(0x409b4) = CONST 
    0x30fd4: JUMPI v30fb4(0x409b4), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x413b4]
    =================================
    0x6a: v6a(0x3d18bb7f) = CONST 
    0x6f: v6f = EQ v6a(0x3d18bb7f), v1b
    0x319b4: v319b4(0x413b4) = CONST 
    0x319d4: JUMPI v319b4(0x413b4), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x41db4]
    =================================
    0x75: v75(0x42966c68) = CONST 
    0x7a: v7a = EQ v75(0x42966c68), v1b
    0x323b4: v323b4(0x41db4) = CONST 
    0x323d4: JUMPI v323b4(0x41db4), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x427b4]
    =================================
    0x80: v80(0x68f8fc10) = CONST 
    0x85: v85 = EQ v80(0x68f8fc10), v1b
    0x32db4: v32db4(0x427b4) = CONST 
    0x32dd4: JUMPI v32db4(0x427b4), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x431b4]
    =================================
    0x8b: v8b(0x70a08231) = CONST 
    0x90: v90 = EQ v8b(0x70a08231), v1b
    0x337b4: v337b4(0x431b4) = CONST 
    0x337d4: JUMPI v337b4(0x431b4), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x43bb4]
    =================================
    0x96: v96(0x8a56f3ee) = CONST 
    0x9b: v9b = EQ v96(0x8a56f3ee), v1b
    0x341b4: v341b4(0x43bb4) = CONST 
    0x341d4: JUMPI v341b4(0x43bb4), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x445b4]
    =================================
    0xa1: va1(0x95d89b41) = CONST 
    0xa6: va6 = EQ va1(0x95d89b41), v1b
    0x34bb4: v34bb4(0x445b4) = CONST 
    0x34bd4: JUMPI v34bb4(0x445b4), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x44fb4]
    =================================
    0xac: vac(0x9b1cbccc) = CONST 
    0xb1: vb1 = EQ vac(0x9b1cbccc), v1b
    0x355b4: v355b4(0x44fb4) = CONST 
    0x355d4: JUMPI v355b4(0x44fb4), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x459b4]
    =================================
    0xb7: vb7(0xa9059cbb) = CONST 
    0xbc: vbc = EQ vb7(0xa9059cbb), v1b
    0x35fb4: v35fb4(0x459b4) = CONST 
    0x35fd4: JUMPI v35fb4(0x459b4), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x463b4]
    =================================
    0xc2: vc2(0xc108d542) = CONST 
    0xc7: vc7 = EQ vc2(0xc108d542), v1b
    0x369b4: v369b4(0x463b4) = CONST 
    0x369d4: JUMPI v369b4(0x463b4), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x46db4]
    =================================
    0xcd: vcd(0xc489744b) = CONST 
    0xd2: vd2 = EQ vcd(0xc489744b), v1b
    0x373b4: v373b4(0x46db4) = CONST 
    0x373d4: JUMPI v373b4(0x46db4), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x477b4]
    =================================
    0xd8: vd8(0xcbcb2e23) = CONST 
    0xdd: vdd = EQ vd8(0xcbcb2e23), v1b
    0x37db4: v37db4(0x477b4) = CONST 
    0x37dd4: JUMPI v37db4(0x477b4), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x481b4]
    =================================
    0xe3: ve3(0xd207b7aa) = CONST 
    0xe8: ve8 = EQ ve3(0xd207b7aa), v1b
    0x387b4: v387b4(0x481b4) = CONST 
    0x387d4: JUMPI v387b4(0x481b4), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x48bb4]
    =================================
    0xee: vee(0xd8a54360) = CONST 
    0xf3: vf3 = EQ vee(0xd8a54360), v1b
    0x391b4: v391b4(0x48bb4) = CONST 
    0x391d4: JUMPI v391b4(0x48bb4), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x495b4]
    =================================
    0xf9: vf9(0xdd62ed3e) = CONST 
    0xfe: vfe = EQ vf9(0xdd62ed3e), v1b
    0x39bb4: v39bb4(0x495b4) = CONST 
    0x39bd4: JUMPI v39bb4(0x495b4), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x49fb4]
    =================================
    0x104: v104(0xefca2eed) = CONST 
    0x109: v109 = EQ v104(0xefca2eed), v1b
    0x3a5b4: v3a5b4(0x49fb4) = CONST 
    0x3a5d4: JUMPI v3a5b4(0x49fb4), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x4a9b4]
    =================================
    0x10f: v10f(0xf2fde38b) = CONST 
    0x114: v114 = EQ v10f(0xf2fde38b), v1b
    0x3afb4: v3afb4(0x4a9b4) = CONST 
    0x3afd4: JUMPI v3afb4(0x4a9b4), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x3c3b4, 0x4b3b4]
    =================================
    0x11a: v11a(0xf9f92be4) = CONST 
    0x11f: v11f = EQ v11a(0xf9f92be4), v1b
    0x3b9b4: v3b9b4(0x4b3b4) = CONST 
    0x3b9d4: JUMPI v3b9b4(0x4b3b4), v11f

    Begin block 0x3c3b4
    prev=[0x0, 0x119], succ=[]
    =================================
    0x3c3d4: v3c3d4(0x124) = CONST 
    0x3c3f4: CALLPRIVATE v3c3d4(0x124)

    Begin block 0x4b3b4
    prev=[0x119], succ=[]
    =================================
    0x4b3d4: v4b3d4(0x4fb) = CONST 
    0x4b3f4: CALLPRIVATE v4b3d4(0x4fb)

    Begin block 0x4a9b4
    prev=[0x10e], succ=[]
    =================================
    0x4a9d4: v4a9d4(0x4da) = CONST 
    0x4a9f4: CALLPRIVATE v4a9d4(0x4da)

    Begin block 0x49fb4
    prev=[0x103], succ=[]
    =================================
    0x49fd4: v49fd4(0x4c5) = CONST 
    0x49ff4: CALLPRIVATE v49fd4(0x4c5)

    Begin block 0x495b4
    prev=[0xf8], succ=[]
    =================================
    0x495d4: v495d4(0x49e) = CONST 
    0x495f4: CALLPRIVATE v495d4(0x49e)

    Begin block 0x48bb4
    prev=[0xed], succ=[]
    =================================
    0x48bd4: v48bd4(0x489) = CONST 
    0x48bf4: CALLPRIVATE v48bd4(0x489)

    Begin block 0x481b4
    prev=[0xe2], succ=[]
    =================================
    0x481d4: v481d4(0x474) = CONST 
    0x481f4: CALLPRIVATE v481d4(0x474)

    Begin block 0x477b4
    prev=[0xd7], succ=[]
    =================================
    0x477d4: v477d4(0x45f) = CONST 
    0x477f4: CALLPRIVATE v477d4(0x45f)

    Begin block 0x46db4
    prev=[0xcc], succ=[]
    =================================
    0x46dd4: v46dd4(0x438) = CONST 
    0x46df4: CALLPRIVATE v46dd4(0x438)

    Begin block 0x463b4
    prev=[0xc1], succ=[]
    =================================
    0x463d4: v463d4(0x423) = CONST 
    0x463f4: CALLPRIVATE v463d4(0x423)

    Begin block 0x459b4
    prev=[0xb6], succ=[]
    =================================
    0x459d4: v459d4(0x3ff) = CONST 
    0x459f4: CALLPRIVATE v459d4(0x3ff)

    Begin block 0x44fb4
    prev=[0xab], succ=[]
    =================================
    0x44fd4: v44fd4(0x3ea) = CONST 
    0x44ff4: CALLPRIVATE v44fd4(0x3ea)

    Begin block 0x445b4
    prev=[0xa0], succ=[]
    =================================
    0x445d4: v445d4(0x3d5) = CONST 
    0x445f4: CALLPRIVATE v445d4(0x3d5)

    Begin block 0x43bb4
    prev=[0x95], succ=[]
    =================================
    0x43bd4: v43bd4(0x3b1) = CONST 
    0x43bf4: CALLPRIVATE v43bd4(0x3b1)

    Begin block 0x431b4
    prev=[0x8a], succ=[]
    =================================
    0x431d4: v431d4(0x390) = CONST 
    0x431f4: CALLPRIVATE v431d4(0x390)

    Begin block 0x427b4
    prev=[0x7f], succ=[]
    =================================
    0x427d4: v427d4(0x36c) = CONST 
    0x427f4: CALLPRIVATE v427d4(0x36c)

    Begin block 0x41db4
    prev=[0x74], succ=[]
    =================================
    0x41dd4: v41dd4(0x354) = CONST 
    0x41df4: CALLPRIVATE v41dd4(0x354)

    Begin block 0x413b4
    prev=[0x69], succ=[]
    =================================
    0x413d4: v413d4(0x33f) = CONST 
    0x413f4: CALLPRIVATE v413d4(0x33f)

    Begin block 0x409b4
    prev=[0x5e], succ=[]
    =================================
    0x409d4: v409d4(0x328) = CONST 
    0x409f4: CALLPRIVATE v409d4(0x328)

    Begin block 0x3ffb4
    prev=[0x53], succ=[]
    =================================
    0x3ffd4: v3ffd4(0x313) = CONST 
    0x3fff4: CALLPRIVATE v3ffd4(0x313)

    Begin block 0x3f5b4
    prev=[0x48], succ=[]
    =================================
    0x3f5d4: v3f5d4(0x2e9) = CONST 
    0x3f5f4: CALLPRIVATE v3f5d4(0x2e9)

    Begin block 0x3ebb4
    prev=[0x3d], succ=[]
    =================================
    0x3ebd4: v3ebd4(0x2c8) = CONST 
    0x3ebf4: CALLPRIVATE v3ebd4(0x2c8)

    Begin block 0x3e1b4
    prev=[0x32], succ=[]
    =================================
    0x3e1d4: v3e1d4(0x2a1) = CONST 
    0x3e1f4: CALLPRIVATE v3e1d4(0x2a1)

    Begin block 0x3d7b4
    prev=[0x27], succ=[]
    =================================
    0x3d7d4: v3d7d4(0x269) = CONST 
    0x3d7f4: CALLPRIVATE v3d7d4(0x269)

    Begin block 0x3cdb4
    prev=[0xd], succ=[]
    =================================
    0x3cdd4: v3cdd4(0x1df) = CONST 
    0x3cdf4: CALLPRIVATE v3cdd4(0x1df)

}

function 0x1031(v1031arg0, v1031arg1, v1031arg2) private {
    Begin block 0x1031
    prev=[], succ=[0x103d, 0x162e5]
    =================================
    0x1034: v1034 = ADD v1031arg0, v1031arg1
    0x1037: v1037 = LT v1034, v1031arg1
    0x1038: v1038 = ISZERO v1037
    0x1039: v1039(0x162e5) = CONST 
    0x103c: JUMPI v1039(0x162e5), v1038

    Begin block 0x103d
    prev=[0x1031], succ=[]
    =================================
    0x103d: THROW 

    Begin block 0x162e5
    prev=[0x1031], succ=[]
    =================================
    0x162ea: RETURNPRIVATE v1031arg2, v1034

}

function 0x103e(v103earg0, v103earg1, v103earg2) private {
    Begin block 0x103e
    prev=[], succ=[0x1049, 0x104a]
    =================================
    0x103f: v103f(0x0) = CONST 
    0x1043: v1043 = GT v103earg0, v103earg1
    0x1044: v1044 = ISZERO v1043
    0x1045: v1045(0x104a) = CONST 
    0x1048: JUMPI v1045(0x104a), v1044

    Begin block 0x1049
    prev=[0x103e], succ=[]
    =================================
    0x1049: THROW 

    Begin block 0x104a
    prev=[0x103e], succ=[]
    =================================
    0x104d: v104d = SUB v103earg1, v103earg0
    0x104f: RETURNPRIVATE v103earg2, v104d

}

function fallback()() public {
    Begin block 0x124
    prev=[], succ=[0x130, 0x1c7]
    =================================
    0x125: v125 = CALLER 
    0x126: v126 = CALLVALUE 
    0x127: v127(0x0) = CONST 
    0x12a: v12a = ISZERO v126
    0x12b: v12b = ISZERO v12a
    0x12c: v12c(0x1c7) = CONST 
    0x12f: JUMPI v12c(0x1c7), v12b

    Begin block 0x130
    prev=[0x124], succ=[0x13c, 0x140]
    =================================
    0x130: v130(0x9) = CONST 
    0x132: v132 = SLOAD v130(0x9)
    0x133: v133(0x7) = CONST 
    0x135: v135 = SLOAD v133(0x7)
    0x136: v136 = GT v135, v132
    0x137: v137 = ISZERO v136
    0x138: v138(0x140) = CONST 
    0x13b: JUMPI v138(0x140), v137

    Begin block 0x13c
    prev=[0x130], succ=[]
    =================================
    0x13c: v13c(0x0) = CONST 
    0x13f: REVERT v13c(0x0), v13c(0x0)

    Begin block 0x140
    prev=[0x130], succ=[0x162, 0x166]
    =================================
    0x141: v141(0x1) = CONST 
    0x143: v143(0xa0) = CONST 
    0x145: v145(0x2) = CONST 
    0x147: v147(0x10000000000000000000000000000000000000000) = EXP v145(0x2), v143(0xa0)
    0x148: v148(0xffffffffffffffffffffffffffffffffffffffff) = SUB v147(0x10000000000000000000000000000000000000000), v141(0x1)
    0x14a: v14a = AND v125, v148(0xffffffffffffffffffffffffffffffffffffffff)
    0x14b: v14b(0x0) = CONST 
    0x14f: MSTORE v14b(0x0), v14a
    0x150: v150(0x4) = CONST 
    0x152: v152(0x20) = CONST 
    0x154: MSTORE v152(0x20), v150(0x4)
    0x155: v155(0x40) = CONST 
    0x158: v158 = SHA3 v14b(0x0), v155(0x40)
    0x159: v159 = SLOAD v158
    0x15a: v15a(0xff) = CONST 
    0x15c: v15c = AND v15a(0xff), v159
    0x15d: v15d = ISZERO v15c
    0x15e: v15e(0x166) = CONST 
    0x161: JUMPI v15e(0x166), v15d

    Begin block 0x162
    prev=[0x140], succ=[]
    =================================
    0x162: v162(0x0) = CONST 
    0x165: REVERT v162(0x0), v162(0x0)

    Begin block 0x166
    prev=[0x140], succ=[0x174]
    =================================
    0x168: v168(0x7) = CONST 
    0x16a: v16a = SLOAD v168(0x7)
    0x16b: v16b(0x174) = CONST 
    0x170: v170(0x51c) = CONST 
    0x173: v173_0 = CALLPRIVATE v170(0x51c), v16a, v125, v16b(0x174)

    Begin block 0x174
    prev=[0x166], succ=[0x621]
    =================================
    0x176: v176(0x1) = CONST 
    0x178: v178(0xa0) = CONST 
    0x17a: v17a(0x2) = CONST 
    0x17c: v17c(0x10000000000000000000000000000000000000000) = EXP v17a(0x2), v178(0xa0)
    0x17d: v17d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17c(0x10000000000000000000000000000000000000000), v176(0x1)
    0x17f: v17f = AND v125, v17d(0xffffffffffffffffffffffffffffffffffffffff)
    0x180: v180(0x0) = CONST 
    0x184: MSTORE v180(0x0), v17f
    0x185: v185(0x4) = CONST 
    0x187: v187(0x20) = CONST 
    0x189: MSTORE v187(0x20), v185(0x4)
    0x18a: v18a(0x40) = CONST 
    0x18d: v18d = SHA3 v180(0x0), v18a(0x40)
    0x18f: v18f = SLOAD v18d
    0x190: v190(0xff) = CONST 
    0x192: v192(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v190(0xff)
    0x193: v193 = AND v192(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v18f
    0x194: v194(0x1) = CONST 
    0x196: v196 = OR v194(0x1), v193
    0x198: SSTORE v18d, v196
    0x199: v199(0x7) = CONST 
    0x19b: v19b = SLOAD v199(0x7)
    0x19c: v19c(0x1c3) = CONST 
    0x1a0: v1a0(0xf423f) = CONST 
    0x1a5: v1a5(0x1b7) = CONST 
    0x1a9: v1a9(0xf4240) = CONST 
    0x1ad: v1ad(0xffffffff) = CONST 
    0x1b2: v1b2(0x621) = CONST 
    0x1b5: v1b5(0x621) = AND v1b2(0x621), v1ad(0xffffffff)
    0x1b6: JUMP v1b5(0x621)

    Begin block 0x621
    prev=[0x174], succ=[0x62d, 0x62e]
    =================================
    0x622: v622(0x0) = CONST 
    0x627: v627 = ISZERO v1a9(0xf4240)
    0x628: v628 = ISZERO v627
    0x629: v629(0x62e) = CONST 
    0x62c: JUMPI v629(0x62e), v628

    Begin block 0x62d
    prev=[0x621], succ=[]
    =================================
    0x62d: THROW 

    Begin block 0x62e
    prev=[0x621], succ=[0x1b7]
    =================================
    0x62f: v62f = DIV v19b, v1a9(0xf4240)
    0x635: JUMP v1a5(0x1b7)

    Begin block 0x1b7
    prev=[0x62e], succ=[0x1c3]
    =================================
    0x1b9: v1b9(0xffffffff) = CONST 
    0x1be: v1be(0x636) = CONST 
    0x1c1: v1c1(0x636) = AND v1be(0x636), v1b9(0xffffffff)
    0x1c2: v1c2_0 = CALLPRIVATE v1c1(0x636), v1a0(0xf423f), v62f, v19c(0x1c3)

    Begin block 0x1c3
    prev=[0x1b7], succ=[0x1c7]
    =================================
    0x1c4: v1c4(0x7) = CONST 
    0x1c6: SSTORE v1c4(0x7), v1c2_0
    0x2112: v2112(0x1c7) = CONST 
    0x2132: JUMP v2112(0x1c7)

    Begin block 0x1c7
    prev=[0x124, 0x1c3], succ=[0x1d1, 0x1da]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: v1cb = GT v126, v1c8(0x0)
    0x1cc: v1cc = ISZERO v1cb
    0x1cd: v1cd(0x1da) = CONST 
    0x1d0: JUMPI v1cd(0x1da), v1cc

    Begin block 0x1d1
    prev=[0x1c7], succ=[0x1da]
    =================================
    0x1d1: v1d1(0x1da) = CONST 
    0x1d6: v1d6(0x65f) = CONST 
    0x1d9: CALLPRIVATE v1d6(0x65f), v126, v125, v1d1(0x1da)

    Begin block 0x1da
    prev=[0x1c7, 0x1d1], succ=[]
    =================================
    0x1de: STOP 

}

function name()() public {
    Begin block 0x1df
    prev=[], succ=[0x1e7, 0x1eb]
    =================================
    0x1e0: v1e0 = CALLVALUE 
    0x1e2: v1e2 = ISZERO v1e0
    0x1e3: v1e3(0x1eb) = CONST 
    0x1e6: JUMPI v1e3(0x1eb), v1e2

    Begin block 0x1e7
    prev=[0x1df], succ=[]
    =================================
    0x1e7: v1e7(0x0) = CONST 
    0x1ea: REVERT v1e7(0x0), v1e7(0x0)

    Begin block 0x1eb
    prev=[0x1df], succ=[0x745]
    =================================
    0x1ed: v1ed(0x10a84) = CONST 
    0x1f0: v1f0(0x745) = CONST 
    0x1f3: JUMP v1f0(0x745)

    Begin block 0x745
    prev=[0x1eb], succ=[0x10a84]
    =================================
    0x746: v746(0x40) = CONST 
    0x749: v749 = MLOAD v746(0x40)
    0x74c: v74c = ADD v746(0x40), v749
    0x74f: MSTORE v746(0x40), v74c
    0x750: v750(0xa) = CONST 
    0x753: MSTORE v749, v750(0xa)
    0x754: v754(0x4554484552204368697000000000000000000000000000000000000000000000) = CONST 
    0x775: v775(0x20) = CONST 
    0x778: v778 = ADD v749, v775(0x20)
    0x779: MSTORE v778, v754(0x4554484552204368697000000000000000000000000000000000000000000000)
    0x77b: JUMP v1ed(0x10a84)

    Begin block 0x10a84
    prev=[0x745], succ=[0x2160x1df]
    =================================
    0x10a85: v10a85(0x40) = CONST 
    0x10a88: v10a88 = MLOAD v10a85(0x40)
    0x10a89: v10a89(0x20) = CONST 
    0x10a8d: MSTORE v10a88, v10a89(0x20)
    0x10a8f: v10a8f = MLOAD v749
    0x10a92: v10a92 = ADD v10a88, v10a89(0x20)
    0x10a93: MSTORE v10a92, v10a8f
    0x10a95: v10a95 = MLOAD v749
    0x10a9c: v10a9c = ADD v10a88, v10a85(0x40)
    0x10a9f: v10a9f = ADD v749, v10a89(0x20)
    0x10aa4: v10aa4(0x0) = CONST 
    0x133a2: v133a2(0x216) = CONST 
    0x133c2: JUMP v133a2(0x216)

    Begin block 0x2160x1df
    prev=[0x10a84, 0x21f0x1df], succ=[0x22e0x1df, 0x21f0x1df]
    =================================
    0x2160x1df_0x0: v2161df_0 = PHI v10aa4(0x0), v1df229
    0x2190x1df: v1df219 = LT v2161df_0, v10a95
    0x21a0x1df: v1df21a = ISZERO v1df219
    0x21b0x1df: v1df21b(0x22e) = CONST 
    0x21e0x1df: JUMPI v1df21b(0x22e), v1df21a

    Begin block 0x22e0x1df
    prev=[0x2160x1df], succ=[0x25b0x1df, 0x2420x1df]
    =================================
    0x2370x1df: v1df237 = ADD v10a95, v10a9c
    0x2390x1df: v1df239(0x1f) = CONST 
    0x23b0x1df: v1df23b = AND v1df239(0x1f), v10a95
    0x23d0x1df: v1df23d = ISZERO v1df23b
    0x23e0x1df: v1df23e(0x25b) = CONST 
    0x2410x1df: JUMPI v1df23e(0x25b), v1df23d

    Begin block 0x25b0x1df
    prev=[0x22e0x1df, 0x2420x1df], succ=[]
    =================================
    0x25b0x1df_0x1: v25b1df_1 = PHI v1df237, v1df258
    0x2610x1df: v1df261(0x40) = CONST 
    0x2630x1df: v1df263 = MLOAD v1df261(0x40)
    0x2660x1df: v1df266 = SUB v25b1df_1, v1df263
    0x2680x1df: RETURN v1df263, v1df266

    Begin block 0x2420x1df
    prev=[0x22e0x1df], succ=[0x25b0x1df]
    =================================
    0x2440x1df: v1df244 = SUB v1df237, v1df23b
    0x2460x1df: v1df246 = MLOAD v1df244
    0x2470x1df: v1df247(0x1) = CONST 
    0x24a0x1df: v1df24a(0x20) = CONST 
    0x24c0x1df: v1df24c = SUB v1df24a(0x20), v1df23b
    0x24d0x1df: v1df24d(0x100) = CONST 
    0x2500x1df: v1df250 = EXP v1df24d(0x100), v1df24c
    0x2510x1df: v1df251 = SUB v1df250, v1df247(0x1)
    0x2520x1df: v1df252 = NOT v1df251
    0x2530x1df: v1df253 = AND v1df252, v1df246
    0x2550x1df: MSTORE v1df244, v1df253
    0x2560x1df: v1df256(0x20) = CONST 
    0x2580x1df: v1df258 = ADD v1df256(0x20), v1df244
    0x35120x1df: v1df3512(0x25b) = CONST 
    0x35320x1df: JUMP v1df3512(0x25b)

    Begin block 0x21f0x1df
    prev=[0x2160x1df], succ=[0x2160x1df]
    =================================
    0x21f0x1df_0x0: v21f1df_0 = PHI v10aa4(0x0), v1df229
    0x2210x1df: v1df221 = ADD v21f1df_0, v10a9f
    0x2220x1df: v1df222 = MLOAD v1df221
    0x2250x1df: v1df225 = ADD v21f1df_0, v10a9c
    0x2260x1df: MSTORE v1df225, v1df222
    0x2270x1df: v1df227(0x20) = CONST 
    0x2290x1df: v1df229 = ADD v1df227(0x20), v21f1df_0
    0x22a0x1df: v1df22a(0x216) = CONST 
    0x22d0x1df: JUMP v1df22a(0x216)

}

function approve(address,uint256)() public {
    Begin block 0x269
    prev=[], succ=[0x271, 0x275]
    =================================
    0x26a: v26a = CALLVALUE 
    0x26c: v26c = ISZERO v26a
    0x26d: v26d(0x275) = CONST 
    0x270: JUMPI v26d(0x275), v26c

    Begin block 0x271
    prev=[0x269], succ=[]
    =================================
    0x271: v271(0x0) = CONST 
    0x274: REVERT v271(0x0), v271(0x0)

    Begin block 0x275
    prev=[0x269], succ=[0x133e2]
    =================================
    0x277: v277(0x133e2) = CONST 
    0x27a: v27a(0x1) = CONST 
    0x27c: v27c(0xa0) = CONST 
    0x27e: v27e(0x2) = CONST 
    0x280: v280(0x10000000000000000000000000000000000000000) = EXP v27e(0x2), v27c(0xa0)
    0x281: v281(0xffffffffffffffffffffffffffffffffffffffff) = SUB v280(0x10000000000000000000000000000000000000000), v27a(0x1)
    0x282: v282(0x4) = CONST 
    0x284: v284 = CALLDATALOAD v282(0x4)
    0x285: v285 = AND v284, v281(0xffffffffffffffffffffffffffffffffffffffff)
    0x286: v286(0x24) = CONST 
    0x288: v288 = CALLDATALOAD v286(0x24)
    0x289: v289(0x77c) = CONST 
    0x28c: v28c_0 = CALLPRIVATE v289(0x77c), v288, v285, v277(0x133e2)

    Begin block 0x133e2
    prev=[0x275], succ=[]
    =================================
    0x133e3: v133e3(0x40) = CONST 
    0x133e6: v133e6 = MLOAD v133e3(0x40)
    0x133e8: v133e8 = ISZERO v28c_0
    0x133e9: v133e9 = ISZERO v133e8
    0x133eb: MSTORE v133e6, v133e9
    0x133ec: v133ec = MLOAD v133e3(0x40)
    0x133f0: v133f0 = SUB v133e6, v133ec
    0x133f1: v133f1(0x20) = CONST 
    0x133f3: v133f3 = ADD v133f1(0x20), v133f0
    0x133f5: RETURN v133ec, v133f3

}

function totalSupply()() public {
    Begin block 0x2a1
    prev=[], succ=[0x2a9, 0x2ad]
    =================================
    0x2a2: v2a2 = CALLVALUE 
    0x2a4: v2a4 = ISZERO v2a2
    0x2a5: v2a5(0x2ad) = CONST 
    0x2a8: JUMPI v2a5(0x2ad), v2a4

    Begin block 0x2a9
    prev=[0x2a1], succ=[]
    =================================
    0x2a9: v2a9(0x0) = CONST 
    0x2ac: REVERT v2a9(0x0), v2a9(0x0)

    Begin block 0x2ad
    prev=[0x2a1], succ=[0x824]
    =================================
    0x2af: v2af(0x13415) = CONST 
    0x2b2: v2b2(0x824) = CONST 
    0x2b5: JUMP v2b2(0x824)

    Begin block 0x824
    prev=[0x2ad], succ=[0x13415]
    =================================
    0x825: v825(0x5) = CONST 
    0x827: v827 = SLOAD v825(0x5)
    0x829: JUMP v2af(0x13415)

    Begin block 0x13415
    prev=[0x824], succ=[]
    =================================
    0x13416: v13416(0x40) = CONST 
    0x13419: v13419 = MLOAD v13416(0x40)
    0x1341c: MSTORE v13419, v827
    0x1341d: v1341d = MLOAD v13416(0x40)
    0x13421: v13421 = SUB v13419, v1341d
    0x13422: v13422(0x20) = CONST 
    0x13424: v13424 = ADD v13422(0x20), v13421
    0x13426: RETURN v1341d, v13424

}

function withdrawAltcoinTokens(address)() public {
    Begin block 0x2c8
    prev=[], succ=[0x2d0, 0x2d4]
    =================================
    0x2c9: v2c9 = CALLVALUE 
    0x2cb: v2cb = ISZERO v2c9
    0x2cc: v2cc(0x2d4) = CONST 
    0x2cf: JUMPI v2cc(0x2d4), v2cb

    Begin block 0x2d0
    prev=[0x2c8], succ=[]
    =================================
    0x2d0: v2d0(0x0) = CONST 
    0x2d3: REVERT v2d0(0x0), v2d0(0x0)

    Begin block 0x2d4
    prev=[0x2c8], succ=[0x82a]
    =================================
    0x2d6: v2d6(0x13446) = CONST 
    0x2d9: v2d9(0x1) = CONST 
    0x2db: v2db(0xa0) = CONST 
    0x2dd: v2dd(0x2) = CONST 
    0x2df: v2df(0x10000000000000000000000000000000000000000) = EXP v2dd(0x2), v2db(0xa0)
    0x2e0: v2e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2df(0x10000000000000000000000000000000000000000), v2d9(0x1)
    0x2e1: v2e1(0x4) = CONST 
    0x2e3: v2e3 = CALLDATALOAD v2e1(0x4)
    0x2e4: v2e4 = AND v2e3, v2e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e5: v2e5(0x82a) = CONST 
    0x2e8: JUMP v2e5(0x82a)

    Begin block 0x82a
    prev=[0x2d4], succ=[0x848, 0x84c]
    =================================
    0x82b: v82b(0x1) = CONST 
    0x82d: v82d = SLOAD v82b(0x1)
    0x82e: v82e(0x0) = CONST 
    0x835: v835 = CALLER 
    0x836: v836(0x1) = CONST 
    0x838: v838(0xa0) = CONST 
    0x83a: v83a(0x2) = CONST 
    0x83c: v83c(0x10000000000000000000000000000000000000000) = EXP v83a(0x2), v838(0xa0)
    0x83d: v83d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83c(0x10000000000000000000000000000000000000000), v836(0x1)
    0x840: v840 = AND v83d(0xffffffffffffffffffffffffffffffffffffffff), v835
    0x842: v842 = AND v82d, v83d(0xffffffffffffffffffffffffffffffffffffffff)
    0x843: v843 = EQ v842, v840
    0x844: v844(0x84c) = CONST 
    0x847: JUMPI v844(0x84c), v843

    Begin block 0x848
    prev=[0x82a], succ=[]
    =================================
    0x848: v848(0x0) = CONST 
    0x84b: REVERT v848(0x0), v848(0x0)

    Begin block 0x84c
    prev=[0x82a], succ=[0x8a6, 0x8aa]
    =================================
    0x851: v851(0x1) = CONST 
    0x853: v853(0xa0) = CONST 
    0x855: v855(0x2) = CONST 
    0x857: v857(0x10000000000000000000000000000000000000000) = EXP v855(0x2), v853(0xa0)
    0x858: v858(0xffffffffffffffffffffffffffffffffffffffff) = SUB v857(0x10000000000000000000000000000000000000000), v851(0x1)
    0x859: v859 = AND v858(0xffffffffffffffffffffffffffffffffffffffff), v2e4
    0x85a: v85a(0x70a08231) = CONST 
    0x85f: v85f = ADDRESS 
    0x860: v860(0x40) = CONST 
    0x862: v862 = MLOAD v860(0x40)
    0x864: v864(0xffffffff) = CONST 
    0x869: v869(0x70a08231) = AND v864(0xffffffff), v85a(0x70a08231)
    0x86a: v86a(0xe0) = CONST 
    0x86c: v86c(0x2) = CONST 
    0x86e: v86e(0x100000000000000000000000000000000000000000000000000000000) = EXP v86c(0x2), v86a(0xe0)
    0x86f: v86f(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v86e(0x100000000000000000000000000000000000000000000000000000000), v869(0x70a08231)
    0x871: MSTORE v862, v86f(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x872: v872(0x4) = CONST 
    0x874: v874 = ADD v872(0x4), v862
    0x877: v877(0x1) = CONST 
    0x879: v879(0xa0) = CONST 
    0x87b: v87b(0x2) = CONST 
    0x87d: v87d(0x10000000000000000000000000000000000000000) = EXP v87b(0x2), v879(0xa0)
    0x87e: v87e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v87d(0x10000000000000000000000000000000000000000), v877(0x1)
    0x87f: v87f = AND v87e(0xffffffffffffffffffffffffffffffffffffffff), v85f
    0x880: v880(0x1) = CONST 
    0x882: v882(0xa0) = CONST 
    0x884: v884(0x2) = CONST 
    0x886: v886(0x10000000000000000000000000000000000000000) = EXP v884(0x2), v882(0xa0)
    0x887: v887(0xffffffffffffffffffffffffffffffffffffffff) = SUB v886(0x10000000000000000000000000000000000000000), v880(0x1)
    0x888: v888 = AND v887(0xffffffffffffffffffffffffffffffffffffffff), v87f
    0x88a: MSTORE v874, v888
    0x88b: v88b(0x20) = CONST 
    0x88d: v88d = ADD v88b(0x20), v874
    0x891: v891(0x20) = CONST 
    0x893: v893(0x40) = CONST 
    0x895: v895 = MLOAD v893(0x40)
    0x898: v898 = SUB v88d, v895
    0x89a: v89a(0x0) = CONST 
    0x89e: v89e = EXTCODESIZE v859
    0x89f: v89f = ISZERO v89e
    0x8a1: v8a1 = ISZERO v89f
    0x8a2: v8a2(0x8aa) = CONST 
    0x8a5: JUMPI v8a2(0x8aa), v8a1

    Begin block 0x8a6
    prev=[0x84c], succ=[]
    =================================
    0x8a6: v8a6(0x0) = CONST 
    0x8a9: REVERT v8a6(0x0), v8a6(0x0)

    Begin block 0x8aa
    prev=[0x84c], succ=[0x8b5, 0x8be]
    =================================
    0x8ac: v8ac = GAS 
    0x8ad: v8ad = CALL v8ac, v859, v89a(0x0), v895, v898, v895, v891(0x20)
    0x8ae: v8ae = ISZERO v8ad
    0x8b0: v8b0 = ISZERO v8ae
    0x8b1: v8b1(0x8be) = CONST 
    0x8b4: JUMPI v8b1(0x8be), v8b0

    Begin block 0x8b5
    prev=[0x8aa], succ=[]
    =================================
    0x8b5: v8b5 = RETURNDATASIZE 
    0x8b6: v8b6(0x0) = CONST 
    0x8b9: RETURNDATACOPY v8b6(0x0), v8b6(0x0), v8b5
    0x8ba: v8ba = RETURNDATASIZE 
    0x8bb: v8bb(0x0) = CONST 
    0x8bd: REVERT v8bb(0x0), v8ba

    Begin block 0x8be
    prev=[0x8aa], succ=[0x8d0, 0x8d4]
    =================================
    0x8c3: v8c3(0x40) = CONST 
    0x8c5: v8c5 = MLOAD v8c3(0x40)
    0x8c6: v8c6 = RETURNDATASIZE 
    0x8c7: v8c7(0x20) = CONST 
    0x8ca: v8ca = LT v8c6, v8c7(0x20)
    0x8cb: v8cb = ISZERO v8ca
    0x8cc: v8cc(0x8d4) = CONST 
    0x8cf: JUMPI v8cc(0x8d4), v8cb

    Begin block 0x8d0
    prev=[0x8be], succ=[]
    =================================
    0x8d0: v8d0(0x0) = CONST 
    0x8d3: REVERT v8d0(0x0), v8d0(0x0)

    Begin block 0x8d4
    prev=[0x8be], succ=[0x944, 0x948]
    =================================
    0x8d6: v8d6 = MLOAD v8c5
    0x8d7: v8d7(0x1) = CONST 
    0x8d9: v8d9 = SLOAD v8d7(0x1)
    0x8da: v8da(0x40) = CONST 
    0x8dd: v8dd = MLOAD v8da(0x40)
    0x8de: v8de(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x900: MSTORE v8dd, v8de(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x901: v901(0x1) = CONST 
    0x903: v903(0xa0) = CONST 
    0x905: v905(0x2) = CONST 
    0x907: v907(0x10000000000000000000000000000000000000000) = EXP v905(0x2), v903(0xa0)
    0x908: v908(0xffffffffffffffffffffffffffffffffffffffff) = SUB v907(0x10000000000000000000000000000000000000000), v901(0x1)
    0x90b: v90b = AND v908(0xffffffffffffffffffffffffffffffffffffffff), v8d9
    0x90c: v90c(0x4) = CONST 
    0x90f: v90f = ADD v8dd, v90c(0x4)
    0x910: MSTORE v90f, v90b
    0x911: v911(0x24) = CONST 
    0x914: v914 = ADD v8dd, v911(0x24)
    0x917: MSTORE v914, v8d6
    0x919: v919 = MLOAD v8da(0x40)
    0x91f: v91f = AND v2e4, v908(0xffffffffffffffffffffffffffffffffffffffff)
    0x921: v921(0xa9059cbb) = CONST 
    0x927: v927(0x44) = CONST 
    0x92b: v92b = ADD v8dd, v927(0x44)
    0x92d: v92d(0x20) = CONST 
    0x935: v935 = SUB v8dd, v919
    0x936: v936 = ADD v935, v927(0x44)
    0x938: v938(0x0) = CONST 
    0x93c: v93c = EXTCODESIZE v91f
    0x93d: v93d = ISZERO v93c
    0x93f: v93f = ISZERO v93d
    0x940: v940(0x948) = CONST 
    0x943: JUMPI v940(0x948), v93f

    Begin block 0x944
    prev=[0x8d4], succ=[]
    =================================
    0x944: v944(0x0) = CONST 
    0x947: REVERT v944(0x0), v944(0x0)

    Begin block 0x948
    prev=[0x8d4], succ=[0x953, 0x95c]
    =================================
    0x94a: v94a = GAS 
    0x94b: v94b = CALL v94a, v91f, v938(0x0), v919, v936, v919, v92d(0x20)
    0x94c: v94c = ISZERO v94b
    0x94e: v94e = ISZERO v94c
    0x94f: v94f(0x95c) = CONST 
    0x952: JUMPI v94f(0x95c), v94e

    Begin block 0x953
    prev=[0x948], succ=[]
    =================================
    0x953: v953 = RETURNDATASIZE 
    0x954: v954(0x0) = CONST 
    0x957: RETURNDATACOPY v954(0x0), v954(0x0), v953
    0x958: v958 = RETURNDATASIZE 
    0x959: v959(0x0) = CONST 
    0x95b: REVERT v959(0x0), v958

    Begin block 0x95c
    prev=[0x948], succ=[0x96e, 0x972]
    =================================
    0x961: v961(0x40) = CONST 
    0x963: v963 = MLOAD v961(0x40)
    0x964: v964 = RETURNDATASIZE 
    0x965: v965(0x20) = CONST 
    0x968: v968 = LT v964, v965(0x20)
    0x969: v969 = ISZERO v968
    0x96a: v96a(0x972) = CONST 
    0x96d: JUMPI v96a(0x972), v969

    Begin block 0x96e
    prev=[0x95c], succ=[]
    =================================
    0x96e: v96e(0x0) = CONST 
    0x971: REVERT v96e(0x0), v96e(0x0)

    Begin block 0x972
    prev=[0x95c], succ=[0x13446]
    =================================
    0x974: v974 = MLOAD v963
    0x97b: JUMP v2d6(0x13446)

    Begin block 0x13446
    prev=[0x972], succ=[]
    =================================
    0x13447: v13447(0x40) = CONST 
    0x1344a: v1344a = MLOAD v13447(0x40)
    0x1344c: v1344c = ISZERO v974
    0x1344d: v1344d = ISZERO v1344c
    0x1344f: MSTORE v1344a, v1344d
    0x13450: v13450 = MLOAD v13447(0x40)
    0x13454: v13454 = SUB v1344a, v13450
    0x13455: v13455(0x20) = CONST 
    0x13457: v13457 = ADD v13455(0x20), v13454
    0x13459: RETURN v13450, v13457

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2e9
    prev=[], succ=[0x2f1, 0x2f5]
    =================================
    0x2ea: v2ea = CALLVALUE 
    0x2ec: v2ec = ISZERO v2ea
    0x2ed: v2ed(0x2f5) = CONST 
    0x2f0: JUMPI v2ed(0x2f5), v2ec

    Begin block 0x2f1
    prev=[0x2e9], succ=[]
    =================================
    0x2f1: v2f1(0x0) = CONST 
    0x2f4: REVERT v2f1(0x0), v2f1(0x0)

    Begin block 0x2f5
    prev=[0x2e9], succ=[0x97c]
    =================================
    0x2f7: v2f7(0x13479) = CONST 
    0x2fa: v2fa(0x1) = CONST 
    0x2fc: v2fc(0xa0) = CONST 
    0x2fe: v2fe(0x2) = CONST 
    0x300: v300(0x10000000000000000000000000000000000000000) = EXP v2fe(0x2), v2fc(0xa0)
    0x301: v301(0xffffffffffffffffffffffffffffffffffffffff) = SUB v300(0x10000000000000000000000000000000000000000), v2fa(0x1)
    0x302: v302(0x4) = CONST 
    0x304: v304 = CALLDATALOAD v302(0x4)
    0x306: v306 = AND v301(0xffffffffffffffffffffffffffffffffffffffff), v304
    0x308: v308(0x24) = CONST 
    0x30a: v30a = CALLDATALOAD v308(0x24)
    0x30b: v30b = AND v30a, v301(0xffffffffffffffffffffffffffffffffffffffff)
    0x30c: v30c(0x44) = CONST 
    0x30e: v30e = CALLDATALOAD v30c(0x44)
    0x30f: v30f(0x97c) = CONST 
    0x312: JUMP v30f(0x97c)

    Begin block 0x97c
    prev=[0x2f5], succ=[0x98a, 0x98b]
    =================================
    0x97d: v97d(0x0) = CONST 
    0x97f: v97f(0x60) = CONST 
    0x981: v981(0x64) = CONST 
    0x983: v983 = CALLDATASIZE 
    0x984: v984 = LT v983, v981(0x64)
    0x985: v985 = ISZERO v984
    0x986: v986(0x98b) = CONST 
    0x989: JUMPI v986(0x98b), v985

    Begin block 0x98a
    prev=[0x97c], succ=[]
    =================================
    0x98a: THROW 

    Begin block 0x98b
    prev=[0x97c], succ=[0x99c, 0x9a0]
    =================================
    0x98c: v98c(0x1) = CONST 
    0x98e: v98e(0xa0) = CONST 
    0x990: v990(0x2) = CONST 
    0x992: v992(0x10000000000000000000000000000000000000000) = EXP v990(0x2), v98e(0xa0)
    0x993: v993(0xffffffffffffffffffffffffffffffffffffffff) = SUB v992(0x10000000000000000000000000000000000000000), v98c(0x1)
    0x995: v995 = AND v30b, v993(0xffffffffffffffffffffffffffffffffffffffff)
    0x996: v996 = ISZERO v995
    0x997: v997 = ISZERO v996
    0x998: v998(0x9a0) = CONST 
    0x99b: JUMPI v998(0x9a0), v997

    Begin block 0x99c
    prev=[0x98b], succ=[]
    =================================
    0x99c: v99c(0x0) = CONST 
    0x99f: REVERT v99c(0x0), v99c(0x0)

    Begin block 0x9a0
    prev=[0x98b], succ=[0x9c1, 0x9c5]
    =================================
    0x9a1: v9a1(0x1) = CONST 
    0x9a3: v9a3(0xa0) = CONST 
    0x9a5: v9a5(0x2) = CONST 
    0x9a7: v9a7(0x10000000000000000000000000000000000000000) = EXP v9a5(0x2), v9a3(0xa0)
    0x9a8: v9a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a7(0x10000000000000000000000000000000000000000), v9a1(0x1)
    0x9aa: v9aa = AND v306, v9a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ab: v9ab(0x0) = CONST 
    0x9af: MSTORE v9ab(0x0), v9aa
    0x9b0: v9b0(0x2) = CONST 
    0x9b2: v9b2(0x20) = CONST 
    0x9b4: MSTORE v9b2(0x20), v9b0(0x2)
    0x9b5: v9b5(0x40) = CONST 
    0x9b8: v9b8 = SHA3 v9ab(0x0), v9b5(0x40)
    0x9b9: v9b9 = SLOAD v9b8
    0x9bb: v9bb = GT v30e, v9b9
    0x9bc: v9bc = ISZERO v9bb
    0x9bd: v9bd(0x9c5) = CONST 
    0x9c0: JUMPI v9bd(0x9c5), v9bc

    Begin block 0x9c1
    prev=[0x9a0], succ=[]
    =================================
    0x9c1: v9c1(0x0) = CONST 
    0x9c4: REVERT v9c1(0x0), v9c1(0x0)

    Begin block 0x9c5
    prev=[0x9a0], succ=[0x9f4, 0x9f8]
    =================================
    0x9c6: v9c6(0x1) = CONST 
    0x9c8: v9c8(0xa0) = CONST 
    0x9ca: v9ca(0x2) = CONST 
    0x9cc: v9cc(0x10000000000000000000000000000000000000000) = EXP v9ca(0x2), v9c8(0xa0)
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9cc(0x10000000000000000000000000000000000000000), v9c6(0x1)
    0x9d0: v9d0 = AND v306, v9cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d1: v9d1(0x0) = CONST 
    0x9d5: MSTORE v9d1(0x0), v9d0
    0x9d6: v9d6(0x3) = CONST 
    0x9d8: v9d8(0x20) = CONST 
    0x9dc: MSTORE v9d8(0x20), v9d6(0x3)
    0x9dd: v9dd(0x40) = CONST 
    0x9e1: v9e1 = SHA3 v9d1(0x0), v9dd(0x40)
    0x9e2: v9e2 = CALLER 
    0x9e5: v9e5 = AND v9cd(0xffffffffffffffffffffffffffffffffffffffff), v9e2
    0x9e7: MSTORE v9d1(0x0), v9e5
    0x9ea: MSTORE v9d8(0x20), v9e1
    0x9eb: v9eb = SHA3 v9d1(0x0), v9dd(0x40)
    0x9ec: v9ec = SLOAD v9eb
    0x9ee: v9ee = GT v30e, v9ec
    0x9ef: v9ef = ISZERO v9ee
    0x9f0: v9f0(0x9f8) = CONST 
    0x9f3: JUMPI v9f0(0x9f8), v9ef

    Begin block 0x9f4
    prev=[0x9c5], succ=[]
    =================================
    0x9f4: v9f4(0x0) = CONST 
    0x9f7: REVERT v9f4(0x0), v9f4(0x0)

    Begin block 0x9f8
    prev=[0x9c5], succ=[0xa21]
    =================================
    0x9f9: v9f9(0x1) = CONST 
    0x9fb: v9fb(0xa0) = CONST 
    0x9fd: v9fd(0x2) = CONST 
    0x9ff: v9ff(0x10000000000000000000000000000000000000000) = EXP v9fd(0x2), v9fb(0xa0)
    0xa00: va00(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ff(0x10000000000000000000000000000000000000000), v9f9(0x1)
    0xa02: va02 = AND v306, va00(0xffffffffffffffffffffffffffffffffffffffff)
    0xa03: va03(0x0) = CONST 
    0xa07: MSTORE va03(0x0), va02
    0xa08: va08(0x2) = CONST 
    0xa0a: va0a(0x20) = CONST 
    0xa0c: MSTORE va0a(0x20), va08(0x2)
    0xa0d: va0d(0x40) = CONST 
    0xa10: va10 = SHA3 va03(0x0), va0d(0x40)
    0xa11: va11 = SLOAD va10
    0xa12: va12(0xa21) = CONST 
    0xa17: va17(0xffffffff) = CONST 
    0xa1c: va1c(0x103e) = CONST 
    0xa1f: va1f(0x103e) = AND va1c(0x103e), va17(0xffffffff)
    0xa20: va20_0 = CALLPRIVATE va1f(0x103e), v30e, va11, va12(0xa21)

    Begin block 0xa21
    prev=[0x9f8], succ=[0xa64]
    =================================
    0xa22: va22(0x1) = CONST 
    0xa24: va24(0xa0) = CONST 
    0xa26: va26(0x2) = CONST 
    0xa28: va28(0x10000000000000000000000000000000000000000) = EXP va26(0x2), va24(0xa0)
    0xa29: va29(0xffffffffffffffffffffffffffffffffffffffff) = SUB va28(0x10000000000000000000000000000000000000000), va22(0x1)
    0xa2c: va2c = AND v306, va29(0xffffffffffffffffffffffffffffffffffffffff)
    0xa2d: va2d(0x0) = CONST 
    0xa31: MSTORE va2d(0x0), va2c
    0xa32: va32(0x2) = CONST 
    0xa34: va34(0x20) = CONST 
    0xa38: MSTORE va34(0x20), va32(0x2)
    0xa39: va39(0x40) = CONST 
    0xa3d: va3d = SHA3 va2d(0x0), va39(0x40)
    0xa41: SSTORE va3d, va20_0
    0xa42: va42(0x3) = CONST 
    0xa45: MSTORE va34(0x20), va42(0x3)
    0xa48: va48 = SHA3 va2d(0x0), va39(0x40)
    0xa49: va49 = CALLER 
    0xa4c: va4c = AND va29(0xffffffffffffffffffffffffffffffffffffffff), va49
    0xa4e: MSTORE va2d(0x0), va4c
    0xa52: MSTORE va34(0x20), va48
    0xa53: va53 = SHA3 va2d(0x0), va39(0x40)
    0xa54: va54 = SLOAD va53
    0xa55: va55(0xa64) = CONST 
    0xa5a: va5a(0xffffffff) = CONST 
    0xa5f: va5f(0x103e) = CONST 
    0xa62: va62(0x103e) = AND va5f(0x103e), va5a(0xffffffff)
    0xa63: va63_0 = CALLPRIVATE va62(0x103e), v30e, va54, va55(0xa64)

    Begin block 0xa64
    prev=[0xa21], succ=[0xaaa]
    =================================
    0xa65: va65(0x1) = CONST 
    0xa67: va67(0xa0) = CONST 
    0xa69: va69(0x2) = CONST 
    0xa6b: va6b(0x10000000000000000000000000000000000000000) = EXP va69(0x2), va67(0xa0)
    0xa6c: va6c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6b(0x10000000000000000000000000000000000000000), va65(0x1)
    0xa6f: va6f = AND v306, va6c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa70: va70(0x0) = CONST 
    0xa74: MSTORE va70(0x0), va6f
    0xa75: va75(0x3) = CONST 
    0xa77: va77(0x20) = CONST 
    0xa7b: MSTORE va77(0x20), va75(0x3)
    0xa7c: va7c(0x40) = CONST 
    0xa80: va80 = SHA3 va70(0x0), va7c(0x40)
    0xa81: va81 = CALLER 
    0xa83: va83 = AND va6c(0xffffffffffffffffffffffffffffffffffffffff), va81
    0xa85: MSTORE va70(0x0), va83
    0xa87: MSTORE va77(0x20), va80
    0xa8a: va8a = SHA3 va70(0x0), va7c(0x40)
    0xa8e: SSTORE va8a, va63_0
    0xa91: va91 = AND v30b, va6c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa93: MSTORE va70(0x0), va91
    0xa94: va94(0x2) = CONST 
    0xa98: MSTORE va77(0x20), va94(0x2)
    0xa99: va99 = SHA3 va70(0x0), va7c(0x40)
    0xa9a: va9a = SLOAD va99
    0xa9b: va9b(0xaaa) = CONST 
    0xaa0: vaa0(0xffffffff) = CONST 
    0xaa5: vaa5(0x1031) = CONST 
    0xaa8: vaa8(0x1031) = AND vaa5(0x1031), vaa0(0xffffffff)
    0xaa9: vaa9_0 = CALLPRIVATE vaa8(0x1031), v30e, va9a, va9b(0xaaa)

    Begin block 0xaaa
    prev=[0xa64], succ=[0x13479]
    =================================
    0xaab: vaab(0x1) = CONST 
    0xaad: vaad(0xa0) = CONST 
    0xaaf: vaaf(0x2) = CONST 
    0xab1: vab1(0x10000000000000000000000000000000000000000) = EXP vaaf(0x2), vaad(0xa0)
    0xab2: vab2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vab1(0x10000000000000000000000000000000000000000), vaab(0x1)
    0xab5: vab5 = AND v30b, vab2(0xffffffffffffffffffffffffffffffffffffffff)
    0xab6: vab6(0x0) = CONST 
    0xaba: MSTORE vab6(0x0), vab5
    0xabb: vabb(0x2) = CONST 
    0xabd: vabd(0x20) = CONST 
    0xac1: MSTORE vabd(0x20), vabb(0x2)
    0xac2: vac2(0x40) = CONST 
    0xac7: vac7 = SHA3 vab6(0x0), vac2(0x40)
    0xacb: SSTORE vac7, vaa9_0
    0xacd: vacd = MLOAD vac2(0x40)
    0xad0: MSTORE vacd, v30e
    0xad2: vad2 = MLOAD vac2(0x40)
    0xad7: vad7 = AND v306, vab2(0xffffffffffffffffffffffffffffffffffffffff)
    0xad9: vad9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xafe: vafe = SUB vacd, vad2
    0xaff: vaff = ADD vafe, vabd(0x20)
    0xb01: LOG3 vad2, vaff, vad9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vad7, vab5
    0xb03: vb03(0x1) = CONST 
    0xb0b: JUMP v2f7(0x13479)

    Begin block 0x13479
    prev=[0xaaa], succ=[]
    =================================
    0x1347a: v1347a(0x40) = CONST 
    0x1347d: v1347d = MLOAD v1347a(0x40)
    0x1347f: v1347f = ISZERO vb03(0x1)
    0x13480: v13480 = ISZERO v1347f
    0x13482: MSTORE v1347d, v13480
    0x13483: v13483 = MLOAD v1347a(0x40)
    0x13487: v13487 = SUB v1347d, v13483
    0x13488: v13488(0x20) = CONST 
    0x1348a: v1348a = ADD v13488(0x20), v13487
    0x1348c: RETURN v13483, v1348a

}

function decimals()() public {
    Begin block 0x313
    prev=[], succ=[0x31b, 0x31f]
    =================================
    0x314: v314 = CALLVALUE 
    0x316: v316 = ISZERO v314
    0x317: v317(0x31f) = CONST 
    0x31a: JUMPI v317(0x31f), v316

    Begin block 0x31b
    prev=[0x313], succ=[]
    =================================
    0x31b: v31b(0x0) = CONST 
    0x31e: REVERT v31b(0x0), v31b(0x0)

    Begin block 0x31f
    prev=[0x313], succ=[0xb0c]
    =================================
    0x321: v321(0x134ac) = CONST 
    0x324: v324(0xb0c) = CONST 
    0x327: JUMP v324(0xb0c)

    Begin block 0xb0c
    prev=[0x31f], succ=[0x134ac]
    =================================
    0xb0d: vb0d(0x12) = CONST 
    0xb10: JUMP v321(0x134ac)

    Begin block 0x134ac
    prev=[0xb0c], succ=[]
    =================================
    0x134ad: v134ad(0x40) = CONST 
    0x134b0: v134b0 = MLOAD v134ad(0x40)
    0x134b3: MSTORE v134b0, vb0d(0x12)
    0x134b4: v134b4 = MLOAD v134ad(0x40)
    0x134b8: v134b8 = SUB v134b0, v134b4
    0x134b9: v134b9(0x20) = CONST 
    0x134bb: v134bb = ADD v134b9(0x20), v134b8
    0x134bd: RETURN v134b4, v134bb

}

function withdraw()() public {
    Begin block 0x328
    prev=[], succ=[0x330, 0x334]
    =================================
    0x329: v329 = CALLVALUE 
    0x32b: v32b = ISZERO v329
    0x32c: v32c(0x334) = CONST 
    0x32f: JUMPI v32c(0x334), v32b

    Begin block 0x330
    prev=[0x328], succ=[]
    =================================
    0x330: v330(0x0) = CONST 
    0x333: REVERT v330(0x0), v330(0x0)

    Begin block 0x334
    prev=[0x328], succ=[0x134dd]
    =================================
    0x336: v336(0x134dd) = CONST 
    0x339: v339(0xb11) = CONST 
    0x33c: CALLPRIVATE v339(0xb11), v336(0x134dd)

    Begin block 0x134dd
    prev=[0x334], succ=[]
    =================================
    0x134de: STOP 

}

function HP()() public {
    Begin block 0x33f
    prev=[], succ=[0x347, 0x34b]
    =================================
    0x340: v340 = CALLVALUE 
    0x342: v342 = ISZERO v340
    0x343: v343(0x34b) = CONST 
    0x346: JUMPI v343(0x34b), v342

    Begin block 0x347
    prev=[0x33f], succ=[]
    =================================
    0x347: v347(0x0) = CONST 
    0x34a: REVERT v347(0x0), v347(0x0)

    Begin block 0x34b
    prev=[0x33f], succ=[0x134fe]
    =================================
    0x34d: v34d(0x134fe) = CONST 
    0x350: v350(0xb78) = CONST 
    0x353: CALLPRIVATE v350(0xb78), v34d(0x134fe)

    Begin block 0x134fe
    prev=[0x34b], succ=[]
    =================================
    0x134ff: STOP 

}

function burn(uint256)() public {
    Begin block 0x354
    prev=[], succ=[0x35c, 0x360]
    =================================
    0x355: v355 = CALLVALUE 
    0x357: v357 = ISZERO v355
    0x358: v358(0x360) = CONST 
    0x35b: JUMPI v358(0x360), v357

    Begin block 0x35c
    prev=[0x354], succ=[]
    =================================
    0x35c: v35c(0x0) = CONST 
    0x35f: REVERT v35c(0x0), v35c(0x0)

    Begin block 0x360
    prev=[0x354], succ=[0xbc4]
    =================================
    0x362: v362(0x1351f) = CONST 
    0x365: v365(0x4) = CONST 
    0x367: v367 = CALLDATALOAD v365(0x4)
    0x368: v368(0xbc4) = CONST 
    0x36b: JUMP v368(0xbc4)

    Begin block 0xbc4
    prev=[0x360], succ=[0xbde, 0xbe2]
    =================================
    0xbc5: vbc5(0x1) = CONST 
    0xbc7: vbc7 = SLOAD vbc5(0x1)
    0xbc8: vbc8(0x0) = CONST 
    0xbcb: vbcb = CALLER 
    0xbcc: vbcc(0x1) = CONST 
    0xbce: vbce(0xa0) = CONST 
    0xbd0: vbd0(0x2) = CONST 
    0xbd2: vbd2(0x10000000000000000000000000000000000000000) = EXP vbd0(0x2), vbce(0xa0)
    0xbd3: vbd3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd2(0x10000000000000000000000000000000000000000), vbcc(0x1)
    0xbd6: vbd6 = AND vbd3(0xffffffffffffffffffffffffffffffffffffffff), vbcb
    0xbd8: vbd8 = AND vbc7, vbd3(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd9: vbd9 = EQ vbd8, vbd6
    0xbda: vbda(0xbe2) = CONST 
    0xbdd: JUMPI vbda(0xbe2), vbd9

    Begin block 0xbde
    prev=[0xbc4], succ=[]
    =================================
    0xbde: vbde(0x0) = CONST 
    0xbe1: REVERT vbde(0x0), vbde(0x0)

    Begin block 0xbe2
    prev=[0xbc4], succ=[0xc03, 0xc07]
    =================================
    0xbe3: vbe3(0x1) = CONST 
    0xbe5: vbe5(0xa0) = CONST 
    0xbe7: vbe7(0x2) = CONST 
    0xbe9: vbe9(0x10000000000000000000000000000000000000000) = EXP vbe7(0x2), vbe5(0xa0)
    0xbea: vbea(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe9(0x10000000000000000000000000000000000000000), vbe3(0x1)
    0xbeb: vbeb = CALLER 
    0xbec: vbec = AND vbeb, vbea(0xffffffffffffffffffffffffffffffffffffffff)
    0xbed: vbed(0x0) = CONST 
    0xbf1: MSTORE vbed(0x0), vbec
    0xbf2: vbf2(0x2) = CONST 
    0xbf4: vbf4(0x20) = CONST 
    0xbf6: MSTORE vbf4(0x20), vbf2(0x2)
    0xbf7: vbf7(0x40) = CONST 
    0xbfa: vbfa = SHA3 vbed(0x0), vbf7(0x40)
    0xbfb: vbfb = SLOAD vbfa
    0xbfd: vbfd = GT v367, vbfb
    0xbfe: vbfe = ISZERO vbfd
    0xbff: vbff(0xc07) = CONST 
    0xc02: JUMPI vbff(0xc07), vbfe

    Begin block 0xc03
    prev=[0xbe2], succ=[]
    =================================
    0xc03: vc03(0x0) = CONST 
    0xc06: REVERT vc03(0x0), vc03(0x0)

    Begin block 0xc07
    prev=[0xbe2], succ=[0x16193]
    =================================
    0xc09: vc09 = CALLER 
    0xc0a: vc0a(0x1) = CONST 
    0xc0c: vc0c(0xa0) = CONST 
    0xc0e: vc0e(0x2) = CONST 
    0xc10: vc10(0x10000000000000000000000000000000000000000) = EXP vc0e(0x2), vc0c(0xa0)
    0xc11: vc11(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc10(0x10000000000000000000000000000000000000000), vc0a(0x1)
    0xc13: vc13 = AND vc09, vc11(0xffffffffffffffffffffffffffffffffffffffff)
    0xc14: vc14(0x0) = CONST 
    0xc18: MSTORE vc14(0x0), vc13
    0xc19: vc19(0x2) = CONST 
    0xc1b: vc1b(0x20) = CONST 
    0xc1d: MSTORE vc1b(0x20), vc19(0x2)
    0xc1e: vc1e(0x40) = CONST 
    0xc21: vc21 = SHA3 vc14(0x0), vc1e(0x40)
    0xc22: vc22 = SLOAD vc21
    0xc23: vc23(0x16193) = CONST 
    0xc28: vc28(0x103e) = CONST 
    0xc2b: vc2b_0 = CALLPRIVATE vc28(0x103e), v367, vc22, vc23(0x16193)

    Begin block 0x16193
    prev=[0xc07], succ=[0x16351]
    =================================
    0x16194: v16194(0x1) = CONST 
    0x16196: v16196(0xa0) = CONST 
    0x16198: v16198(0x2) = CONST 
    0x1619a: v1619a(0x10000000000000000000000000000000000000000) = EXP v16198(0x2), v16196(0xa0)
    0x1619b: v1619b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1619a(0x10000000000000000000000000000000000000000), v16194(0x1)
    0x1619d: v1619d = AND vc09, v1619b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1619e: v1619e(0x0) = CONST 
    0x161a2: MSTORE v1619e(0x0), v1619d
    0x161a3: v161a3(0x2) = CONST 
    0x161a5: v161a5(0x20) = CONST 
    0x161a7: MSTORE v161a5(0x20), v161a3(0x2)
    0x161a8: v161a8(0x40) = CONST 
    0x161ab: v161ab = SHA3 v1619e(0x0), v161a8(0x40)
    0x161ac: SSTORE v161ab, vc2b_0
    0x161ad: v161ad(0x5) = CONST 
    0x161af: v161af = SLOAD v161ad(0x5)
    0x161b0: v161b0(0x16351) = CONST 
    0x161b5: v161b5(0xffffffff) = CONST 
    0x161ba: v161ba(0x103e) = CONST 
    0x161bd: v161bd(0x103e) = AND v161ba(0x103e), v161b5(0xffffffff)
    0x161be: v161be_0 = CALLPRIVATE v161bd(0x103e), v367, v161af, v161b0(0x16351)

    Begin block 0x16351
    prev=[0x16193], succ=[0x16420]
    =================================
    0x16352: v16352(0x5) = CONST 
    0x16354: SSTORE v16352(0x5), v161be_0
    0x16355: v16355(0x8) = CONST 
    0x16357: v16357 = SLOAD v16355(0x8)
    0x16358: v16358(0x16420) = CONST 
    0x1635d: v1635d(0xffffffff) = CONST 
    0x16362: v16362(0x103e) = CONST 
    0x16365: v16365(0x103e) = AND v16362(0x103e), v1635d(0xffffffff)
    0x16366: v16366_0 = CALLPRIVATE v16365(0x103e), v367, v16357, v16358(0x16420)

    Begin block 0x16420
    prev=[0x16351], succ=[0x1351f]
    =================================
    0x16421: v16421(0x8) = CONST 
    0x16423: SSTORE v16421(0x8), v16366_0
    0x16424: v16424(0x40) = CONST 
    0x16427: v16427 = MLOAD v16424(0x40)
    0x1642a: MSTORE v16427, v367
    0x1642c: v1642c = MLOAD v16424(0x40)
    0x1642d: v1642d(0x1) = CONST 
    0x1642f: v1642f(0xa0) = CONST 
    0x16431: v16431(0x2) = CONST 
    0x16433: v16433(0x10000000000000000000000000000000000000000) = EXP v16431(0x2), v1642f(0xa0)
    0x16434: v16434(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16433(0x10000000000000000000000000000000000000000), v1642d(0x1)
    0x16436: v16436 = AND vc09, v16434(0xffffffffffffffffffffffffffffffffffffffff)
    0x16438: v16438(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1645d: v1645d = SUB v16427, v1642c
    0x1645e: v1645e(0x20) = CONST 
    0x16460: v16460 = ADD v1645e(0x20), v1645d
    0x16462: LOG2 v1642c, v16460, v16438(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v16436
    0x16465: JUMP v362(0x1351f)

    Begin block 0x1351f
    prev=[0x16420], succ=[]
    =================================
    0x13520: STOP 

}

function buyToken(address,uint256)() public {
    Begin block 0x36c
    prev=[], succ=[0x374, 0x378]
    =================================
    0x36d: v36d = CALLVALUE 
    0x36f: v36f = ISZERO v36d
    0x370: v370(0x378) = CONST 
    0x373: JUMPI v370(0x378), v36f

    Begin block 0x374
    prev=[0x36c], succ=[]
    =================================
    0x374: v374(0x0) = CONST 
    0x377: REVERT v374(0x0), v374(0x0)

    Begin block 0x378
    prev=[0x36c], succ=[0x13540]
    =================================
    0x37a: v37a(0x13540) = CONST 
    0x37d: v37d(0x1) = CONST 
    0x37f: v37f(0xa0) = CONST 
    0x381: v381(0x2) = CONST 
    0x383: v383(0x10000000000000000000000000000000000000000) = EXP v381(0x2), v37f(0xa0)
    0x384: v384(0xffffffffffffffffffffffffffffffffffffffff) = SUB v383(0x10000000000000000000000000000000000000000), v37d(0x1)
    0x385: v385(0x4) = CONST 
    0x387: v387 = CALLDATALOAD v385(0x4)
    0x388: v388 = AND v387, v384(0xffffffffffffffffffffffffffffffffffffffff)
    0x389: v389(0x24) = CONST 
    0x38b: v38b = CALLDATALOAD v389(0x24)
    0x38c: v38c(0x65f) = CONST 
    0x38f: CALLPRIVATE v38c(0x65f), v38b, v388, v37a(0x13540)

    Begin block 0x13540
    prev=[0x378], succ=[]
    =================================
    0x13541: STOP 

}

function balanceOf(address)() public {
    Begin block 0x390
    prev=[], succ=[0x398, 0x39c]
    =================================
    0x391: v391 = CALLVALUE 
    0x393: v393 = ISZERO v391
    0x394: v394(0x39c) = CONST 
    0x397: JUMPI v394(0x39c), v393

    Begin block 0x398
    prev=[0x390], succ=[]
    =================================
    0x398: v398(0x0) = CONST 
    0x39b: REVERT v398(0x0), v398(0x0)

    Begin block 0x39c
    prev=[0x390], succ=[0xcb4]
    =================================
    0x39e: v39e(0x13561) = CONST 
    0x3a1: v3a1(0x1) = CONST 
    0x3a3: v3a3(0xa0) = CONST 
    0x3a5: v3a5(0x2) = CONST 
    0x3a7: v3a7(0x10000000000000000000000000000000000000000) = EXP v3a5(0x2), v3a3(0xa0)
    0x3a8: v3a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a7(0x10000000000000000000000000000000000000000), v3a1(0x1)
    0x3a9: v3a9(0x4) = CONST 
    0x3ab: v3ab = CALLDATALOAD v3a9(0x4)
    0x3ac: v3ac = AND v3ab, v3a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ad: v3ad(0xcb4) = CONST 
    0x3b0: JUMP v3ad(0xcb4)

    Begin block 0xcb4
    prev=[0x39c], succ=[0x13561]
    =================================
    0xcb5: vcb5(0x1) = CONST 
    0xcb7: vcb7(0xa0) = CONST 
    0xcb9: vcb9(0x2) = CONST 
    0xcbb: vcbb(0x10000000000000000000000000000000000000000) = EXP vcb9(0x2), vcb7(0xa0)
    0xcbc: vcbc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcbb(0x10000000000000000000000000000000000000000), vcb5(0x1)
    0xcbd: vcbd = AND vcbc(0xffffffffffffffffffffffffffffffffffffffff), v3ac
    0xcbe: vcbe(0x0) = CONST 
    0xcc2: MSTORE vcbe(0x0), vcbd
    0xcc3: vcc3(0x2) = CONST 
    0xcc5: vcc5(0x20) = CONST 
    0xcc7: MSTORE vcc5(0x20), vcc3(0x2)
    0xcc8: vcc8(0x40) = CONST 
    0xccb: vccb = SHA3 vcbe(0x0), vcc8(0x40)
    0xccc: vccc = SLOAD vccb
    0xcce: JUMP v39e(0x13561)

    Begin block 0x13561
    prev=[0xcb4], succ=[]
    =================================
    0x13562: v13562(0x40) = CONST 
    0x13565: v13565 = MLOAD v13562(0x40)
    0x13568: MSTORE v13565, vccc
    0x13569: v13569 = MLOAD v13562(0x40)
    0x1356d: v1356d = SUB v13565, v13569
    0x1356e: v1356e(0x20) = CONST 
    0x13570: v13570 = ADD v1356e(0x20), v1356d
    0x13572: RETURN v13569, v13570

}

function burnFrom(uint256,address)() public {
    Begin block 0x3b1
    prev=[], succ=[0x3b9, 0x3bd]
    =================================
    0x3b2: v3b2 = CALLVALUE 
    0x3b4: v3b4 = ISZERO v3b2
    0x3b5: v3b5(0x3bd) = CONST 
    0x3b8: JUMPI v3b5(0x3bd), v3b4

    Begin block 0x3b9
    prev=[0x3b1], succ=[]
    =================================
    0x3b9: v3b9(0x0) = CONST 
    0x3bc: REVERT v3b9(0x0), v3b9(0x0)

    Begin block 0x3bd
    prev=[0x3b1], succ=[0xccf]
    =================================
    0x3bf: v3bf(0x13592) = CONST 
    0x3c2: v3c2(0x4) = CONST 
    0x3c4: v3c4 = CALLDATALOAD v3c2(0x4)
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0xa0) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xa0)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd(0x24) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cd(0x24)
    0x3d0: v3d0 = AND v3cf, v3cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d1: v3d1(0xccf) = CONST 
    0x3d4: JUMP v3d1(0xccf)

    Begin block 0xccf
    prev=[0x3bd], succ=[0xce6, 0xcea]
    =================================
    0xcd0: vcd0(0x1) = CONST 
    0xcd2: vcd2 = SLOAD vcd0(0x1)
    0xcd3: vcd3 = CALLER 
    0xcd4: vcd4(0x1) = CONST 
    0xcd6: vcd6(0xa0) = CONST 
    0xcd8: vcd8(0x2) = CONST 
    0xcda: vcda(0x10000000000000000000000000000000000000000) = EXP vcd8(0x2), vcd6(0xa0)
    0xcdb: vcdb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcda(0x10000000000000000000000000000000000000000), vcd4(0x1)
    0xcde: vcde = AND vcdb(0xffffffffffffffffffffffffffffffffffffffff), vcd3
    0xce0: vce0 = AND vcd2, vcdb(0xffffffffffffffffffffffffffffffffffffffff)
    0xce1: vce1 = EQ vce0, vcde
    0xce2: vce2(0xcea) = CONST 
    0xce5: JUMPI vce2(0xcea), vce1

    Begin block 0xce6
    prev=[0xccf], succ=[]
    =================================
    0xce6: vce6(0x0) = CONST 
    0xce9: REVERT vce6(0x0), vce6(0x0)

    Begin block 0xcea
    prev=[0xccf], succ=[0xd0b, 0xd0f]
    =================================
    0xceb: vceb(0x1) = CONST 
    0xced: vced(0xa0) = CONST 
    0xcef: vcef(0x2) = CONST 
    0xcf1: vcf1(0x10000000000000000000000000000000000000000) = EXP vcef(0x2), vced(0xa0)
    0xcf2: vcf2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcf1(0x10000000000000000000000000000000000000000), vceb(0x1)
    0xcf4: vcf4 = AND v3d0, vcf2(0xffffffffffffffffffffffffffffffffffffffff)
    0xcf5: vcf5(0x0) = CONST 
    0xcf9: MSTORE vcf5(0x0), vcf4
    0xcfa: vcfa(0x2) = CONST 
    0xcfc: vcfc(0x20) = CONST 
    0xcfe: MSTORE vcfc(0x20), vcfa(0x2)
    0xcff: vcff(0x40) = CONST 
    0xd02: vd02 = SHA3 vcf5(0x0), vcff(0x40)
    0xd03: vd03 = SLOAD vd02
    0xd05: vd05 = GT v3c4, vd03
    0xd06: vd06 = ISZERO vd05
    0xd07: vd07(0xd0f) = CONST 
    0xd0a: JUMPI vd07(0xd0f), vd06

    Begin block 0xd0b
    prev=[0xcea], succ=[]
    =================================
    0xd0b: vd0b(0x0) = CONST 
    0xd0e: REVERT vd0b(0x0), vd0b(0x0)

    Begin block 0xd0f
    prev=[0xcea], succ=[0x16278]
    =================================
    0xd10: vd10(0x1) = CONST 
    0xd12: vd12(0xa0) = CONST 
    0xd14: vd14(0x2) = CONST 
    0xd16: vd16(0x10000000000000000000000000000000000000000) = EXP vd14(0x2), vd12(0xa0)
    0xd17: vd17(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd16(0x10000000000000000000000000000000000000000), vd10(0x1)
    0xd19: vd19 = AND v3d0, vd17(0xffffffffffffffffffffffffffffffffffffffff)
    0xd1a: vd1a(0x0) = CONST 
    0xd1e: MSTORE vd1a(0x0), vd19
    0xd1f: vd1f(0x2) = CONST 
    0xd21: vd21(0x20) = CONST 
    0xd23: MSTORE vd21(0x20), vd1f(0x2)
    0xd24: vd24(0x40) = CONST 
    0xd27: vd27 = SHA3 vd1a(0x0), vd24(0x40)
    0xd28: vd28 = SLOAD vd27
    0xd29: vd29(0x16278) = CONST 
    0xd2e: vd2e(0xffffffff) = CONST 
    0xd33: vd33(0x103e) = CONST 
    0xd36: vd36(0x103e) = AND vd33(0x103e), vd2e(0xffffffff)
    0xd37: vd37_0 = CALLPRIVATE vd36(0x103e), v3c4, vd28, vd29(0x16278)

    Begin block 0x16278
    prev=[0xd0f], succ=[0x163eb]
    =================================
    0x16279: v16279(0x1) = CONST 
    0x1627b: v1627b(0xa0) = CONST 
    0x1627d: v1627d(0x2) = CONST 
    0x1627f: v1627f(0x10000000000000000000000000000000000000000) = EXP v1627d(0x2), v1627b(0xa0)
    0x16280: v16280(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1627f(0x10000000000000000000000000000000000000000), v16279(0x1)
    0x16282: v16282 = AND v3d0, v16280(0xffffffffffffffffffffffffffffffffffffffff)
    0x16283: v16283(0x0) = CONST 
    0x16287: MSTORE v16283(0x0), v16282
    0x16288: v16288(0x2) = CONST 
    0x1628a: v1628a(0x20) = CONST 
    0x1628c: MSTORE v1628a(0x20), v16288(0x2)
    0x1628d: v1628d(0x40) = CONST 
    0x16290: v16290 = SHA3 v16283(0x0), v1628d(0x40)
    0x16291: SSTORE v16290, vd37_0
    0x16292: v16292(0x5) = CONST 
    0x16294: v16294 = SLOAD v16292(0x5)
    0x16295: v16295(0x163eb) = CONST 
    0x1629a: v1629a(0xffffffff) = CONST 
    0x1629f: v1629f(0x103e) = CONST 
    0x162a2: v162a2(0x103e) = AND v1629f(0x103e), v1629a(0xffffffff)
    0x162a3: v162a3_0 = CALLPRIVATE v162a2(0x103e), v3c4, v16294, v16295(0x163eb)

    Begin block 0x163eb
    prev=[0x16278], succ=[0x16485]
    =================================
    0x163ec: v163ec(0x5) = CONST 
    0x163ee: SSTORE v163ec(0x5), v162a3_0
    0x163ef: v163ef(0x8) = CONST 
    0x163f1: v163f1 = SLOAD v163ef(0x8)
    0x163f2: v163f2(0x16485) = CONST 
    0x163f7: v163f7(0xffffffff) = CONST 
    0x163fc: v163fc(0x103e) = CONST 
    0x163ff: v163ff(0x103e) = AND v163fc(0x103e), v163f7(0xffffffff)
    0x16400: v16400_0 = CALLPRIVATE v163ff(0x103e), v3c4, v163f1, v163f2(0x16485)

    Begin block 0x16485
    prev=[0x163eb], succ=[0x13592]
    =================================
    0x16486: v16486(0x8) = CONST 
    0x16488: SSTORE v16486(0x8), v16400_0
    0x16489: v16489(0x40) = CONST 
    0x1648c: v1648c = MLOAD v16489(0x40)
    0x1648f: MSTORE v1648c, v3c4
    0x16491: v16491 = MLOAD v16489(0x40)
    0x16492: v16492(0x1) = CONST 
    0x16494: v16494(0xa0) = CONST 
    0x16496: v16496(0x2) = CONST 
    0x16498: v16498(0x10000000000000000000000000000000000000000) = EXP v16496(0x2), v16494(0xa0)
    0x16499: v16499(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16498(0x10000000000000000000000000000000000000000), v16492(0x1)
    0x1649b: v1649b = AND v3d0, v16499(0xffffffffffffffffffffffffffffffffffffffff)
    0x1649d: v1649d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x164c2: v164c2 = SUB v1648c, v16491
    0x164c3: v164c3(0x20) = CONST 
    0x164c5: v164c5 = ADD v164c3(0x20), v164c2
    0x164c7: LOG2 v16491, v164c5, v1649d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v1649b
    0x164ca: JUMP v3bf(0x13592)

    Begin block 0x13592
    prev=[0x16485], succ=[]
    =================================
    0x13593: STOP 

}

function symbol()() public {
    Begin block 0x3d5
    prev=[], succ=[0x3dd, 0x3e1]
    =================================
    0x3d6: v3d6 = CALLVALUE 
    0x3d8: v3d8 = ISZERO v3d6
    0x3d9: v3d9(0x3e1) = CONST 
    0x3dc: JUMPI v3d9(0x3e1), v3d8

    Begin block 0x3dd
    prev=[0x3d5], succ=[]
    =================================
    0x3dd: v3dd(0x0) = CONST 
    0x3e0: REVERT v3dd(0x0), v3dd(0x0)

    Begin block 0x3e1
    prev=[0x3d5], succ=[0xd38]
    =================================
    0x3e3: v3e3(0x135b3) = CONST 
    0x3e6: v3e6(0xd38) = CONST 
    0x3e9: JUMP v3e6(0xd38)

    Begin block 0xd38
    prev=[0x3e1], succ=[0x135b3]
    =================================
    0xd39: vd39(0x40) = CONST 
    0xd3c: vd3c = MLOAD vd39(0x40)
    0xd3f: vd3f = ADD vd39(0x40), vd3c
    0xd42: MSTORE vd39(0x40), vd3f
    0xd43: vd43(0x3) = CONST 
    0xd46: MSTORE vd3c, vd43(0x3)
    0xd47: vd47(0x4543480000000000000000000000000000000000000000000000000000000000) = CONST 
    0xd68: vd68(0x20) = CONST 
    0xd6b: vd6b = ADD vd3c, vd68(0x20)
    0xd6c: MSTORE vd6b, vd47(0x4543480000000000000000000000000000000000000000000000000000000000)
    0xd6e: JUMP v3e3(0x135b3)

    Begin block 0x135b3
    prev=[0xd38], succ=[0x2160x3d5]
    =================================
    0x135b4: v135b4(0x40) = CONST 
    0x135b7: v135b7 = MLOAD v135b4(0x40)
    0x135b8: v135b8(0x20) = CONST 
    0x135bc: MSTORE v135b7, v135b8(0x20)
    0x135be: v135be = MLOAD vd3c
    0x135c1: v135c1 = ADD v135b7, v135b8(0x20)
    0x135c2: MSTORE v135c1, v135be
    0x135c4: v135c4 = MLOAD vd3c
    0x135cb: v135cb = ADD v135b7, v135b4(0x40)
    0x135ce: v135ce = ADD vd3c, v135b8(0x20)
    0x135d3: v135d3(0x0) = CONST 
    0x15ed1: v15ed1(0x216) = CONST 
    0x15ef1: JUMP v15ed1(0x216)

    Begin block 0x2160x3d5
    prev=[0x135b3, 0x21f0x3d5], succ=[0x22e0x3d5, 0x21f0x3d5]
    =================================
    0x2160x3d5_0x0: v2163d5_0 = PHI v135d3(0x0), v3d5229
    0x2190x3d5: v3d5219 = LT v2163d5_0, v135c4
    0x21a0x3d5: v3d521a = ISZERO v3d5219
    0x21b0x3d5: v3d521b(0x22e) = CONST 
    0x21e0x3d5: JUMPI v3d521b(0x22e), v3d521a

    Begin block 0x22e0x3d5
    prev=[0x2160x3d5], succ=[0x25b0x3d5, 0x2420x3d5]
    =================================
    0x2370x3d5: v3d5237 = ADD v135c4, v135cb
    0x2390x3d5: v3d5239(0x1f) = CONST 
    0x23b0x3d5: v3d523b = AND v3d5239(0x1f), v135c4
    0x23d0x3d5: v3d523d = ISZERO v3d523b
    0x23e0x3d5: v3d523e(0x25b) = CONST 
    0x2410x3d5: JUMPI v3d523e(0x25b), v3d523d

    Begin block 0x25b0x3d5
    prev=[0x22e0x3d5, 0x2420x3d5], succ=[]
    =================================
    0x25b0x3d5_0x1: v25b3d5_1 = PHI v3d5237, v3d5258
    0x2610x3d5: v3d5261(0x40) = CONST 
    0x2630x3d5: v3d5263 = MLOAD v3d5261(0x40)
    0x2660x3d5: v3d5266 = SUB v25b3d5_1, v3d5263
    0x2680x3d5: RETURN v3d5263, v3d5266

    Begin block 0x2420x3d5
    prev=[0x22e0x3d5], succ=[0x25b0x3d5]
    =================================
    0x2440x3d5: v3d5244 = SUB v3d5237, v3d523b
    0x2460x3d5: v3d5246 = MLOAD v3d5244
    0x2470x3d5: v3d5247(0x1) = CONST 
    0x24a0x3d5: v3d524a(0x20) = CONST 
    0x24c0x3d5: v3d524c = SUB v3d524a(0x20), v3d523b
    0x24d0x3d5: v3d524d(0x100) = CONST 
    0x2500x3d5: v3d5250 = EXP v3d524d(0x100), v3d524c
    0x2510x3d5: v3d5251 = SUB v3d5250, v3d5247(0x1)
    0x2520x3d5: v3d5252 = NOT v3d5251
    0x2530x3d5: v3d5253 = AND v3d5252, v3d5246
    0x2550x3d5: MSTORE v3d5244, v3d5253
    0x2560x3d5: v3d5256(0x20) = CONST 
    0x2580x3d5: v3d5258 = ADD v3d5256(0x20), v3d5244
    0x35120x3d5: v3d53512(0x25b) = CONST 
    0x35320x3d5: JUMP v3d53512(0x25b)

    Begin block 0x21f0x3d5
    prev=[0x2160x3d5], succ=[0x2160x3d5]
    =================================
    0x21f0x3d5_0x0: v21f3d5_0 = PHI v135d3(0x0), v3d5229
    0x2210x3d5: v3d5221 = ADD v21f3d5_0, v135ce
    0x2220x3d5: v3d5222 = MLOAD v3d5221
    0x2250x3d5: v3d5225 = ADD v21f3d5_0, v135cb
    0x2260x3d5: MSTORE v3d5225, v3d5222
    0x2270x3d5: v3d5227(0x20) = CONST 
    0x2290x3d5: v3d5229 = ADD v3d5227(0x20), v21f3d5_0
    0x22a0x3d5: v3d522a(0x216) = CONST 
    0x22d0x3d5: JUMP v3d522a(0x216)

}

function finishDistribution()() public {
    Begin block 0x3ea
    prev=[], succ=[0x3f2, 0x3f6]
    =================================
    0x3eb: v3eb = CALLVALUE 
    0x3ed: v3ed = ISZERO v3eb
    0x3ee: v3ee(0x3f6) = CONST 
    0x3f1: JUMPI v3ee(0x3f6), v3ed

    Begin block 0x3f2
    prev=[0x3ea], succ=[]
    =================================
    0x3f2: v3f2(0x0) = CONST 
    0x3f5: REVERT v3f2(0x0), v3f2(0x0)

    Begin block 0x3f6
    prev=[0x3ea], succ=[0xd6f]
    =================================
    0x3f8: v3f8(0x15f11) = CONST 
    0x3fb: v3fb(0xd6f) = CONST 
    0x3fe: JUMP v3fb(0xd6f)

    Begin block 0xd6f
    prev=[0x3f6], succ=[0xd89, 0xd8d]
    =================================
    0xd70: vd70(0x1) = CONST 
    0xd72: vd72 = SLOAD vd70(0x1)
    0xd73: vd73(0x0) = CONST 
    0xd76: vd76 = CALLER 
    0xd77: vd77(0x1) = CONST 
    0xd79: vd79(0xa0) = CONST 
    0xd7b: vd7b(0x2) = CONST 
    0xd7d: vd7d(0x10000000000000000000000000000000000000000) = EXP vd7b(0x2), vd79(0xa0)
    0xd7e: vd7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd7d(0x10000000000000000000000000000000000000000), vd77(0x1)
    0xd81: vd81 = AND vd7e(0xffffffffffffffffffffffffffffffffffffffff), vd76
    0xd83: vd83 = AND vd72, vd7e(0xffffffffffffffffffffffffffffffffffffffff)
    0xd84: vd84 = EQ vd83, vd81
    0xd85: vd85(0xd8d) = CONST 
    0xd88: JUMPI vd85(0xd8d), vd84

    Begin block 0xd89
    prev=[0xd6f], succ=[]
    =================================
    0xd89: vd89(0x0) = CONST 
    0xd8c: REVERT vd89(0x0), vd89(0x0)

    Begin block 0xd8d
    prev=[0xd6f], succ=[0xd99, 0xd9d]
    =================================
    0xd8e: vd8e(0xa) = CONST 
    0xd90: vd90 = SLOAD vd8e(0xa)
    0xd91: vd91(0xff) = CONST 
    0xd93: vd93 = AND vd91(0xff), vd90
    0xd94: vd94 = ISZERO vd93
    0xd95: vd95(0xd9d) = CONST 
    0xd98: JUMPI vd95(0xd9d), vd94

    Begin block 0xd99
    prev=[0xd8d], succ=[]
    =================================
    0xd99: vd99(0x0) = CONST 
    0xd9c: REVERT vd99(0x0), vd99(0x0)

    Begin block 0xd9d
    prev=[0xd8d], succ=[0x15f11]
    =================================
    0xd9e: vd9e(0xa) = CONST 
    0xda1: vda1 = SLOAD vd9e(0xa)
    0xda2: vda2(0xff) = CONST 
    0xda4: vda4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vda2(0xff)
    0xda5: vda5 = AND vda4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vda1
    0xda6: vda6(0x1) = CONST 
    0xda8: vda8 = OR vda6(0x1), vda5
    0xdaa: SSTORE vd9e(0xa), vda8
    0xdab: vdab(0x40) = CONST 
    0xdad: vdad = MLOAD vdab(0x40)
    0xdae: vdae(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0xdd0: vdd0(0x0) = CONST 
    0xdd3: LOG1 vdad, vdd0(0x0), vdae(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0xdd5: vdd5(0x1) = CONST 
    0xdd8: JUMP v3f8(0x15f11)

    Begin block 0x15f11
    prev=[0xd9d], succ=[]
    =================================
    0x15f12: v15f12(0x40) = CONST 
    0x15f15: v15f15 = MLOAD v15f12(0x40)
    0x15f17: v15f17 = ISZERO vdd5(0x1)
    0x15f18: v15f18 = ISZERO v15f17
    0x15f1a: MSTORE v15f15, v15f18
    0x15f1b: v15f1b = MLOAD v15f12(0x40)
    0x15f1f: v15f1f = SUB v15f15, v15f1b
    0x15f20: v15f20(0x20) = CONST 
    0x15f22: v15f22 = ADD v15f20(0x20), v15f1f
    0x15f24: RETURN v15f1b, v15f22

}

function transfer(address,uint256)() public {
    Begin block 0x3ff
    prev=[], succ=[0x407, 0x40b]
    =================================
    0x400: v400 = CALLVALUE 
    0x402: v402 = ISZERO v400
    0x403: v403(0x40b) = CONST 
    0x406: JUMPI v403(0x40b), v402

    Begin block 0x407
    prev=[0x3ff], succ=[]
    =================================
    0x407: v407(0x0) = CONST 
    0x40a: REVERT v407(0x0), v407(0x0)

    Begin block 0x40b
    prev=[0x3ff], succ=[0xdd9]
    =================================
    0x40d: v40d(0x15f44) = CONST 
    0x410: v410(0x1) = CONST 
    0x412: v412(0xa0) = CONST 
    0x414: v414(0x2) = CONST 
    0x416: v416(0x10000000000000000000000000000000000000000) = EXP v414(0x2), v412(0xa0)
    0x417: v417(0xffffffffffffffffffffffffffffffffffffffff) = SUB v416(0x10000000000000000000000000000000000000000), v410(0x1)
    0x418: v418(0x4) = CONST 
    0x41a: v41a = CALLDATALOAD v418(0x4)
    0x41b: v41b = AND v41a, v417(0xffffffffffffffffffffffffffffffffffffffff)
    0x41c: v41c(0x24) = CONST 
    0x41e: v41e = CALLDATALOAD v41c(0x24)
    0x41f: v41f(0xdd9) = CONST 
    0x422: JUMP v41f(0xdd9)

    Begin block 0xdd9
    prev=[0x40b], succ=[0xde7, 0xde8]
    =================================
    0xdda: vdda(0x0) = CONST 
    0xddc: vddc(0x40) = CONST 
    0xdde: vdde(0x44) = CONST 
    0xde0: vde0 = CALLDATASIZE 
    0xde1: vde1 = LT vde0, vdde(0x44)
    0xde2: vde2 = ISZERO vde1
    0xde3: vde3(0xde8) = CONST 
    0xde6: JUMPI vde3(0xde8), vde2

    Begin block 0xde7
    prev=[0xdd9], succ=[]
    =================================
    0xde7: THROW 

    Begin block 0xde8
    prev=[0xdd9], succ=[0xdf9, 0xdfd]
    =================================
    0xde9: vde9(0x1) = CONST 
    0xdeb: vdeb(0xa0) = CONST 
    0xded: vded(0x2) = CONST 
    0xdef: vdef(0x10000000000000000000000000000000000000000) = EXP vded(0x2), vdeb(0xa0)
    0xdf0: vdf0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdef(0x10000000000000000000000000000000000000000), vde9(0x1)
    0xdf2: vdf2 = AND v41b, vdf0(0xffffffffffffffffffffffffffffffffffffffff)
    0xdf3: vdf3 = ISZERO vdf2
    0xdf4: vdf4 = ISZERO vdf3
    0xdf5: vdf5(0xdfd) = CONST 
    0xdf8: JUMPI vdf5(0xdfd), vdf4

    Begin block 0xdf9
    prev=[0xde8], succ=[]
    =================================
    0xdf9: vdf9(0x0) = CONST 
    0xdfc: REVERT vdf9(0x0), vdf9(0x0)

    Begin block 0xdfd
    prev=[0xde8], succ=[0xe1e, 0xe22]
    =================================
    0xdfe: vdfe(0x1) = CONST 
    0xe00: ve00(0xa0) = CONST 
    0xe02: ve02(0x2) = CONST 
    0xe04: ve04(0x10000000000000000000000000000000000000000) = EXP ve02(0x2), ve00(0xa0)
    0xe05: ve05(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve04(0x10000000000000000000000000000000000000000), vdfe(0x1)
    0xe06: ve06 = CALLER 
    0xe07: ve07 = AND ve06, ve05(0xffffffffffffffffffffffffffffffffffffffff)
    0xe08: ve08(0x0) = CONST 
    0xe0c: MSTORE ve08(0x0), ve07
    0xe0d: ve0d(0x2) = CONST 
    0xe0f: ve0f(0x20) = CONST 
    0xe11: MSTORE ve0f(0x20), ve0d(0x2)
    0xe12: ve12(0x40) = CONST 
    0xe15: ve15 = SHA3 ve08(0x0), ve12(0x40)
    0xe16: ve16 = SLOAD ve15
    0xe18: ve18 = GT v41e, ve16
    0xe19: ve19 = ISZERO ve18
    0xe1a: ve1a(0xe22) = CONST 
    0xe1d: JUMPI ve1a(0xe22), ve19

    Begin block 0xe1e
    prev=[0xdfd], succ=[]
    =================================
    0xe1e: ve1e(0x0) = CONST 
    0xe21: REVERT ve1e(0x0), ve1e(0x0)

    Begin block 0xe22
    prev=[0xdfd], succ=[0xe4b]
    =================================
    0xe23: ve23(0x1) = CONST 
    0xe25: ve25(0xa0) = CONST 
    0xe27: ve27(0x2) = CONST 
    0xe29: ve29(0x10000000000000000000000000000000000000000) = EXP ve27(0x2), ve25(0xa0)
    0xe2a: ve2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve29(0x10000000000000000000000000000000000000000), ve23(0x1)
    0xe2b: ve2b = CALLER 
    0xe2c: ve2c = AND ve2b, ve2a(0xffffffffffffffffffffffffffffffffffffffff)
    0xe2d: ve2d(0x0) = CONST 
    0xe31: MSTORE ve2d(0x0), ve2c
    0xe32: ve32(0x2) = CONST 
    0xe34: ve34(0x20) = CONST 
    0xe36: MSTORE ve34(0x20), ve32(0x2)
    0xe37: ve37(0x40) = CONST 
    0xe3a: ve3a = SHA3 ve2d(0x0), ve37(0x40)
    0xe3b: ve3b = SLOAD ve3a
    0xe3c: ve3c(0xe4b) = CONST 
    0xe41: ve41(0xffffffff) = CONST 
    0xe46: ve46(0x103e) = CONST 
    0xe49: ve49(0x103e) = AND ve46(0x103e), ve41(0xffffffff)
    0xe4a: ve4a_0 = CALLPRIVATE ve49(0x103e), v41e, ve3b, ve3c(0xe4b)

    Begin block 0xe4b
    prev=[0xe22], succ=[0xe80]
    =================================
    0xe4c: ve4c(0x1) = CONST 
    0xe4e: ve4e(0xa0) = CONST 
    0xe50: ve50(0x2) = CONST 
    0xe52: ve52(0x10000000000000000000000000000000000000000) = EXP ve50(0x2), ve4e(0xa0)
    0xe53: ve53(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve52(0x10000000000000000000000000000000000000000), ve4c(0x1)
    0xe54: ve54 = CALLER 
    0xe56: ve56 = AND ve53(0xffffffffffffffffffffffffffffffffffffffff), ve54
    0xe57: ve57(0x0) = CONST 
    0xe5b: MSTORE ve57(0x0), ve56
    0xe5c: ve5c(0x2) = CONST 
    0xe5e: ve5e(0x20) = CONST 
    0xe60: MSTORE ve5e(0x20), ve5c(0x2)
    0xe61: ve61(0x40) = CONST 
    0xe65: ve65 = SHA3 ve57(0x0), ve61(0x40)
    0xe69: SSTORE ve65, ve4a_0
    0xe6c: ve6c = AND v41b, ve53(0xffffffffffffffffffffffffffffffffffffffff)
    0xe6e: MSTORE ve57(0x0), ve6c
    0xe6f: ve6f = SHA3 ve57(0x0), ve61(0x40)
    0xe70: ve70 = SLOAD ve6f
    0xe71: ve71(0xe80) = CONST 
    0xe76: ve76(0xffffffff) = CONST 
    0xe7b: ve7b(0x1031) = CONST 
    0xe7e: ve7e(0x1031) = AND ve7b(0x1031), ve76(0xffffffff)
    0xe7f: ve7f_0 = CALLPRIVATE ve7e(0x1031), v41e, ve70, ve71(0xe80)

    Begin block 0xe80
    prev=[0xe4b], succ=[0x15f44]
    =================================
    0xe81: ve81(0x1) = CONST 
    0xe83: ve83(0xa0) = CONST 
    0xe85: ve85(0x2) = CONST 
    0xe87: ve87(0x10000000000000000000000000000000000000000) = EXP ve85(0x2), ve83(0xa0)
    0xe88: ve88(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve87(0x10000000000000000000000000000000000000000), ve81(0x1)
    0xe8b: ve8b = AND v41b, ve88(0xffffffffffffffffffffffffffffffffffffffff)
    0xe8c: ve8c(0x0) = CONST 
    0xe90: MSTORE ve8c(0x0), ve8b
    0xe91: ve91(0x2) = CONST 
    0xe93: ve93(0x20) = CONST 
    0xe97: MSTORE ve93(0x20), ve91(0x2)
    0xe98: ve98(0x40) = CONST 
    0xe9d: ve9d = SHA3 ve8c(0x0), ve98(0x40)
    0xea1: SSTORE ve9d, ve7f_0
    0xea3: vea3 = MLOAD ve98(0x40)
    0xea6: MSTORE vea3, v41e
    0xea8: vea8 = MLOAD ve98(0x40)
    0xeab: veab = CALLER 
    0xeae: veae = AND ve88(0xffffffffffffffffffffffffffffffffffffffff), veab
    0xeb0: veb0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xed5: ved5 = SUB vea3, vea8
    0xed6: ved6 = ADD ved5, ve93(0x20)
    0xed8: LOG3 vea8, ved6, veb0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), veae, ve8b
    0xeda: veda(0x1) = CONST 
    0xee1: JUMP v40d(0x15f44)

    Begin block 0x15f44
    prev=[0xe80], succ=[]
    =================================
    0x15f45: v15f45(0x40) = CONST 
    0x15f48: v15f48 = MLOAD v15f45(0x40)
    0x15f4a: v15f4a = ISZERO veda(0x1)
    0x15f4b: v15f4b = ISZERO v15f4a
    0x15f4d: MSTORE v15f48, v15f4b
    0x15f4e: v15f4e = MLOAD v15f45(0x40)
    0x15f52: v15f52 = SUB v15f48, v15f4e
    0x15f53: v15f53(0x20) = CONST 
    0x15f55: v15f55 = ADD v15f53(0x20), v15f52
    0x15f57: RETURN v15f4e, v15f55

}

function distributionFinished()() public {
    Begin block 0x423
    prev=[], succ=[0x42b, 0x42f]
    =================================
    0x424: v424 = CALLVALUE 
    0x426: v426 = ISZERO v424
    0x427: v427(0x42f) = CONST 
    0x42a: JUMPI v427(0x42f), v426

    Begin block 0x42b
    prev=[0x423], succ=[]
    =================================
    0x42b: v42b(0x0) = CONST 
    0x42e: REVERT v42b(0x0), v42b(0x0)

    Begin block 0x42f
    prev=[0x423], succ=[0xee2]
    =================================
    0x431: v431(0x15f77) = CONST 
    0x434: v434(0xee2) = CONST 
    0x437: JUMP v434(0xee2)

    Begin block 0xee2
    prev=[0x42f], succ=[0x15f77]
    =================================
    0xee3: vee3(0xa) = CONST 
    0xee5: vee5 = SLOAD vee3(0xa)
    0xee6: vee6(0xff) = CONST 
    0xee8: vee8 = AND vee6(0xff), vee5
    0xeea: JUMP v431(0x15f77)

    Begin block 0x15f77
    prev=[0xee2], succ=[]
    =================================
    0x15f78: v15f78(0x40) = CONST 
    0x15f7b: v15f7b = MLOAD v15f78(0x40)
    0x15f7d: v15f7d = ISZERO vee8
    0x15f7e: v15f7e = ISZERO v15f7d
    0x15f80: MSTORE v15f7b, v15f7e
    0x15f81: v15f81 = MLOAD v15f78(0x40)
    0x15f85: v15f85 = SUB v15f7b, v15f81
    0x15f86: v15f86(0x20) = CONST 
    0x15f88: v15f88 = ADD v15f86(0x20), v15f85
    0x15f8a: RETURN v15f81, v15f88

}

function getTokenBalance(address,address)() public {
    Begin block 0x438
    prev=[], succ=[0x440, 0x444]
    =================================
    0x439: v439 = CALLVALUE 
    0x43b: v43b = ISZERO v439
    0x43c: v43c(0x444) = CONST 
    0x43f: JUMPI v43c(0x444), v43b

    Begin block 0x440
    prev=[0x438], succ=[]
    =================================
    0x440: v440(0x0) = CONST 
    0x443: REVERT v440(0x0), v440(0x0)

    Begin block 0x444
    prev=[0x438], succ=[0xeeb]
    =================================
    0x446: v446(0x15faa) = CONST 
    0x449: v449(0x1) = CONST 
    0x44b: v44b(0xa0) = CONST 
    0x44d: v44d(0x2) = CONST 
    0x44f: v44f(0x10000000000000000000000000000000000000000) = EXP v44d(0x2), v44b(0xa0)
    0x450: v450(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44f(0x10000000000000000000000000000000000000000), v449(0x1)
    0x451: v451(0x4) = CONST 
    0x453: v453 = CALLDATALOAD v451(0x4)
    0x455: v455 = AND v450(0xffffffffffffffffffffffffffffffffffffffff), v453
    0x457: v457(0x24) = CONST 
    0x459: v459 = CALLDATALOAD v457(0x24)
    0x45a: v45a = AND v459, v450(0xffffffffffffffffffffffffffffffffffffffff)
    0x45b: v45b(0xeeb) = CONST 
    0x45e: JUMP v45b(0xeeb)

    Begin block 0xeeb
    prev=[0x444], succ=[0xf4a, 0xf4e]
    =================================
    0xeec: veec(0x0) = CONST 
    0xeef: veef(0x0) = CONST 
    0xef5: vef5(0x1) = CONST 
    0xef7: vef7(0xa0) = CONST 
    0xef9: vef9(0x2) = CONST 
    0xefb: vefb(0x10000000000000000000000000000000000000000) = EXP vef9(0x2), vef7(0xa0)
    0xefc: vefc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vefb(0x10000000000000000000000000000000000000000), vef5(0x1)
    0xefd: vefd = AND vefc(0xffffffffffffffffffffffffffffffffffffffff), v455
    0xefe: vefe(0x70a08231) = CONST 
    0xf04: vf04(0x40) = CONST 
    0xf06: vf06 = MLOAD vf04(0x40)
    0xf08: vf08(0xffffffff) = CONST 
    0xf0d: vf0d(0x70a08231) = AND vf08(0xffffffff), vefe(0x70a08231)
    0xf0e: vf0e(0xe0) = CONST 
    0xf10: vf10(0x2) = CONST 
    0xf12: vf12(0x100000000000000000000000000000000000000000000000000000000) = EXP vf10(0x2), vf0e(0xe0)
    0xf13: vf13(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vf12(0x100000000000000000000000000000000000000000000000000000000), vf0d(0x70a08231)
    0xf15: MSTORE vf06, vf13(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xf16: vf16(0x4) = CONST 
    0xf18: vf18 = ADD vf16(0x4), vf06
    0xf1b: vf1b(0x1) = CONST 
    0xf1d: vf1d(0xa0) = CONST 
    0xf1f: vf1f(0x2) = CONST 
    0xf21: vf21(0x10000000000000000000000000000000000000000) = EXP vf1f(0x2), vf1d(0xa0)
    0xf22: vf22(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf21(0x10000000000000000000000000000000000000000), vf1b(0x1)
    0xf23: vf23 = AND vf22(0xffffffffffffffffffffffffffffffffffffffff), v45a
    0xf24: vf24(0x1) = CONST 
    0xf26: vf26(0xa0) = CONST 
    0xf28: vf28(0x2) = CONST 
    0xf2a: vf2a(0x10000000000000000000000000000000000000000) = EXP vf28(0x2), vf26(0xa0)
    0xf2b: vf2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2a(0x10000000000000000000000000000000000000000), vf24(0x1)
    0xf2c: vf2c = AND vf2b(0xffffffffffffffffffffffffffffffffffffffff), vf23
    0xf2e: MSTORE vf18, vf2c
    0xf2f: vf2f(0x20) = CONST 
    0xf31: vf31 = ADD vf2f(0x20), vf18
    0xf35: vf35(0x20) = CONST 
    0xf37: vf37(0x40) = CONST 
    0xf39: vf39 = MLOAD vf37(0x40)
    0xf3c: vf3c = SUB vf31, vf39
    0xf3e: vf3e(0x0) = CONST 
    0xf42: vf42 = EXTCODESIZE vefd
    0xf43: vf43 = ISZERO vf42
    0xf45: vf45 = ISZERO vf43
    0xf46: vf46(0xf4e) = CONST 
    0xf49: JUMPI vf46(0xf4e), vf45

    Begin block 0xf4a
    prev=[0xeeb], succ=[]
    =================================
    0xf4a: vf4a(0x0) = CONST 
    0xf4d: REVERT vf4a(0x0), vf4a(0x0)

    Begin block 0xf4e
    prev=[0xeeb], succ=[0xf59, 0xf62]
    =================================
    0xf50: vf50 = GAS 
    0xf51: vf51 = CALL vf50, vefd, vf3e(0x0), vf39, vf3c, vf39, vf35(0x20)
    0xf52: vf52 = ISZERO vf51
    0xf54: vf54 = ISZERO vf52
    0xf55: vf55(0xf62) = CONST 
    0xf58: JUMPI vf55(0xf62), vf54

    Begin block 0xf59
    prev=[0xf4e], succ=[]
    =================================
    0xf59: vf59 = RETURNDATASIZE 
    0xf5a: vf5a(0x0) = CONST 
    0xf5d: RETURNDATACOPY vf5a(0x0), vf5a(0x0), vf59
    0xf5e: vf5e = RETURNDATASIZE 
    0xf5f: vf5f(0x0) = CONST 
    0xf61: REVERT vf5f(0x0), vf5e

    Begin block 0xf62
    prev=[0xf4e], succ=[0xf74, 0xf78]
    =================================
    0xf67: vf67(0x40) = CONST 
    0xf69: vf69 = MLOAD vf67(0x40)
    0xf6a: vf6a = RETURNDATASIZE 
    0xf6b: vf6b(0x20) = CONST 
    0xf6e: vf6e = LT vf6a, vf6b(0x20)
    0xf6f: vf6f = ISZERO vf6e
    0xf70: vf70(0xf78) = CONST 
    0xf73: JUMPI vf70(0xf78), vf6f

    Begin block 0xf74
    prev=[0xf62], succ=[]
    =================================
    0xf74: vf74(0x0) = CONST 
    0xf77: REVERT vf74(0x0), vf74(0x0)

    Begin block 0xf78
    prev=[0xf62], succ=[0x15faa]
    =================================
    0xf7a: vf7a = MLOAD vf69
    0xf82: JUMP v446(0x15faa)

    Begin block 0x15faa
    prev=[0xf78], succ=[]
    =================================
    0x15fab: v15fab(0x40) = CONST 
    0x15fae: v15fae = MLOAD v15fab(0x40)
    0x15fb1: MSTORE v15fae, vf7a
    0x15fb2: v15fb2 = MLOAD v15fab(0x40)
    0x15fb6: v15fb6 = SUB v15fae, v15fb2
    0x15fb7: v15fb7(0x20) = CONST 
    0x15fb9: v15fb9 = ADD v15fb7(0x20), v15fb6
    0x15fbb: RETURN v15fb2, v15fb9

}

function valueToGive()() public {
    Begin block 0x45f
    prev=[], succ=[0x467, 0x46b]
    =================================
    0x460: v460 = CALLVALUE 
    0x462: v462 = ISZERO v460
    0x463: v463(0x46b) = CONST 
    0x466: JUMPI v463(0x46b), v462

    Begin block 0x467
    prev=[0x45f], succ=[]
    =================================
    0x467: v467(0x0) = CONST 
    0x46a: REVERT v467(0x0), v467(0x0)

    Begin block 0x46b
    prev=[0x45f], succ=[0xf83]
    =================================
    0x46d: v46d(0x15fdb) = CONST 
    0x470: v470(0xf83) = CONST 
    0x473: JUMP v470(0xf83)

    Begin block 0xf83
    prev=[0x46b], succ=[0x15fdb]
    =================================
    0xf84: vf84(0x7) = CONST 
    0xf86: vf86 = SLOAD vf84(0x7)
    0xf88: JUMP v46d(0x15fdb)

    Begin block 0x15fdb
    prev=[0xf83], succ=[]
    =================================
    0x15fdc: v15fdc(0x40) = CONST 
    0x15fdf: v15fdf = MLOAD v15fdc(0x40)
    0x15fe2: MSTORE v15fdf, vf86
    0x15fe3: v15fe3 = MLOAD v15fdc(0x40)
    0x15fe7: v15fe7 = SUB v15fdf, v15fe3
    0x15fe8: v15fe8(0x20) = CONST 
    0x15fea: v15fea = ADD v15fe8(0x20), v15fe7
    0x15fec: RETURN v15fe3, v15fea

}

function tokenPerETH()() public {
    Begin block 0x474
    prev=[], succ=[0x47c, 0x480]
    =================================
    0x475: v475 = CALLVALUE 
    0x477: v477 = ISZERO v475
    0x478: v478(0x480) = CONST 
    0x47b: JUMPI v478(0x480), v477

    Begin block 0x47c
    prev=[0x474], succ=[]
    =================================
    0x47c: v47c(0x0) = CONST 
    0x47f: REVERT v47c(0x0), v47c(0x0)

    Begin block 0x480
    prev=[0x474], succ=[0xf89]
    =================================
    0x482: v482(0x1600c) = CONST 
    0x485: v485(0xf89) = CONST 
    0x488: JUMP v485(0xf89)

    Begin block 0xf89
    prev=[0x480], succ=[0x1600c]
    =================================
    0xf8a: vf8a(0x6) = CONST 
    0xf8c: vf8c = SLOAD vf8a(0x6)
    0xf8e: JUMP v482(0x1600c)

    Begin block 0x1600c
    prev=[0xf89], succ=[]
    =================================
    0x1600d: v1600d(0x40) = CONST 
    0x16010: v16010 = MLOAD v1600d(0x40)
    0x16013: MSTORE v16010, vf8c
    0x16014: v16014 = MLOAD v1600d(0x40)
    0x16018: v16018 = SUB v16010, v16014
    0x16019: v16019(0x20) = CONST 
    0x1601b: v1601b = ADD v16019(0x20), v16018
    0x1601d: RETURN v16014, v1601b

}

function totalRemaining()() public {
    Begin block 0x489
    prev=[], succ=[0x491, 0x495]
    =================================
    0x48a: v48a = CALLVALUE 
    0x48c: v48c = ISZERO v48a
    0x48d: v48d(0x495) = CONST 
    0x490: JUMPI v48d(0x495), v48c

    Begin block 0x491
    prev=[0x489], succ=[]
    =================================
    0x491: v491(0x0) = CONST 
    0x494: REVERT v491(0x0), v491(0x0)

    Begin block 0x495
    prev=[0x489], succ=[0xf8f]
    =================================
    0x497: v497(0x1603d) = CONST 
    0x49a: v49a(0xf8f) = CONST 
    0x49d: JUMP v49a(0xf8f)

    Begin block 0xf8f
    prev=[0x495], succ=[0x1603d]
    =================================
    0xf90: vf90(0x9) = CONST 
    0xf92: vf92 = SLOAD vf90(0x9)
    0xf94: JUMP v497(0x1603d)

    Begin block 0x1603d
    prev=[0xf8f], succ=[]
    =================================
    0x1603e: v1603e(0x40) = CONST 
    0x16041: v16041 = MLOAD v1603e(0x40)
    0x16044: MSTORE v16041, vf92
    0x16045: v16045 = MLOAD v1603e(0x40)
    0x16049: v16049 = SUB v16041, v16045
    0x1604a: v1604a(0x20) = CONST 
    0x1604c: v1604c = ADD v1604a(0x20), v16049
    0x1604e: RETURN v16045, v1604c

}

function allowance(address,address)() public {
    Begin block 0x49e
    prev=[], succ=[0x4a6, 0x4aa]
    =================================
    0x49f: v49f = CALLVALUE 
    0x4a1: v4a1 = ISZERO v49f
    0x4a2: v4a2(0x4aa) = CONST 
    0x4a5: JUMPI v4a2(0x4aa), v4a1

    Begin block 0x4a6
    prev=[0x49e], succ=[]
    =================================
    0x4a6: v4a6(0x0) = CONST 
    0x4a9: REVERT v4a6(0x0), v4a6(0x0)

    Begin block 0x4aa
    prev=[0x49e], succ=[0xf95]
    =================================
    0x4ac: v4ac(0x1606e) = CONST 
    0x4af: v4af(0x1) = CONST 
    0x4b1: v4b1(0xa0) = CONST 
    0x4b3: v4b3(0x2) = CONST 
    0x4b5: v4b5(0x10000000000000000000000000000000000000000) = EXP v4b3(0x2), v4b1(0xa0)
    0x4b6: v4b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b5(0x10000000000000000000000000000000000000000), v4af(0x1)
    0x4b7: v4b7(0x4) = CONST 
    0x4b9: v4b9 = CALLDATALOAD v4b7(0x4)
    0x4bb: v4bb = AND v4b6(0xffffffffffffffffffffffffffffffffffffffff), v4b9
    0x4bd: v4bd(0x24) = CONST 
    0x4bf: v4bf = CALLDATALOAD v4bd(0x24)
    0x4c0: v4c0 = AND v4bf, v4b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c1: v4c1(0xf95) = CONST 
    0x4c4: JUMP v4c1(0xf95)

    Begin block 0xf95
    prev=[0x4aa], succ=[0x1606e]
    =================================
    0xf96: vf96(0x1) = CONST 
    0xf98: vf98(0xa0) = CONST 
    0xf9a: vf9a(0x2) = CONST 
    0xf9c: vf9c(0x10000000000000000000000000000000000000000) = EXP vf9a(0x2), vf98(0xa0)
    0xf9d: vf9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf9c(0x10000000000000000000000000000000000000000), vf96(0x1)
    0xfa0: vfa0 = AND vf9d(0xffffffffffffffffffffffffffffffffffffffff), v4bb
    0xfa1: vfa1(0x0) = CONST 
    0xfa5: MSTORE vfa1(0x0), vfa0
    0xfa6: vfa6(0x3) = CONST 
    0xfa8: vfa8(0x20) = CONST 
    0xfac: MSTORE vfa8(0x20), vfa6(0x3)
    0xfad: vfad(0x40) = CONST 
    0xfb1: vfb1 = SHA3 vfa1(0x0), vfad(0x40)
    0xfb5: vfb5 = AND vf9d(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0xfb7: MSTORE vfa1(0x0), vfb5
    0xfbb: MSTORE vfa8(0x20), vfb1
    0xfbc: vfbc = SHA3 vfa1(0x0), vfad(0x40)
    0xfbd: vfbd = SLOAD vfbc
    0xfbf: JUMP v4ac(0x1606e)

    Begin block 0x1606e
    prev=[0xf95], succ=[]
    =================================
    0x1606f: v1606f(0x40) = CONST 
    0x16072: v16072 = MLOAD v1606f(0x40)
    0x16075: MSTORE v16072, vfbd
    0x16076: v16076 = MLOAD v1606f(0x40)
    0x1607a: v1607a = SUB v16072, v16076
    0x1607b: v1607b(0x20) = CONST 
    0x1607d: v1607d = ADD v1607b(0x20), v1607a
    0x1607f: RETURN v16076, v1607d

}

function totalDistributed()() public {
    Begin block 0x4c5
    prev=[], succ=[0x4cd, 0x4d1]
    =================================
    0x4c6: v4c6 = CALLVALUE 
    0x4c8: v4c8 = ISZERO v4c6
    0x4c9: v4c9(0x4d1) = CONST 
    0x4cc: JUMPI v4c9(0x4d1), v4c8

    Begin block 0x4cd
    prev=[0x4c5], succ=[]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: REVERT v4cd(0x0), v4cd(0x0)

    Begin block 0x4d1
    prev=[0x4c5], succ=[0xfc0]
    =================================
    0x4d3: v4d3(0x1609f) = CONST 
    0x4d6: v4d6(0xfc0) = CONST 
    0x4d9: JUMP v4d6(0xfc0)

    Begin block 0xfc0
    prev=[0x4d1], succ=[0x1609f]
    =================================
    0xfc1: vfc1(0x8) = CONST 
    0xfc3: vfc3 = SLOAD vfc1(0x8)
    0xfc5: JUMP v4d3(0x1609f)

    Begin block 0x1609f
    prev=[0xfc0], succ=[]
    =================================
    0x160a0: v160a0(0x40) = CONST 
    0x160a3: v160a3 = MLOAD v160a0(0x40)
    0x160a6: MSTORE v160a3, vfc3
    0x160a7: v160a7 = MLOAD v160a0(0x40)
    0x160ab: v160ab = SUB v160a3, v160a7
    0x160ac: v160ac(0x20) = CONST 
    0x160ae: v160ae = ADD v160ac(0x20), v160ab
    0x160b0: RETURN v160a7, v160ae

}

function transferOwnership(address)() public {
    Begin block 0x4da
    prev=[], succ=[0x4e2, 0x4e6]
    =================================
    0x4db: v4db = CALLVALUE 
    0x4dd: v4dd = ISZERO v4db
    0x4de: v4de(0x4e6) = CONST 
    0x4e1: JUMPI v4de(0x4e6), v4dd

    Begin block 0x4e2
    prev=[0x4da], succ=[]
    =================================
    0x4e2: v4e2(0x0) = CONST 
    0x4e5: REVERT v4e2(0x0), v4e2(0x0)

    Begin block 0x4e6
    prev=[0x4da], succ=[0x160d0]
    =================================
    0x4e8: v4e8(0x160d0) = CONST 
    0x4eb: v4eb(0x1) = CONST 
    0x4ed: v4ed(0xa0) = CONST 
    0x4ef: v4ef(0x2) = CONST 
    0x4f1: v4f1(0x10000000000000000000000000000000000000000) = EXP v4ef(0x2), v4ed(0xa0)
    0x4f2: v4f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f1(0x10000000000000000000000000000000000000000), v4eb(0x1)
    0x4f3: v4f3(0x4) = CONST 
    0x4f5: v4f5 = CALLDATALOAD v4f3(0x4)
    0x4f6: v4f6 = AND v4f5, v4f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f7: v4f7(0xfc6) = CONST 
    0x4fa: CALLPRIVATE v4f7(0xfc6), v4f6, v4e8(0x160d0)

    Begin block 0x160d0
    prev=[0x4e6], succ=[]
    =================================
    0x160d1: STOP 

}

function blacklist(address)() public {
    Begin block 0x4fb
    prev=[], succ=[0x503, 0x507]
    =================================
    0x4fc: v4fc = CALLVALUE 
    0x4fe: v4fe = ISZERO v4fc
    0x4ff: v4ff(0x507) = CONST 
    0x502: JUMPI v4ff(0x507), v4fe

    Begin block 0x503
    prev=[0x4fb], succ=[]
    =================================
    0x503: v503(0x0) = CONST 
    0x506: REVERT v503(0x0), v503(0x0)

    Begin block 0x507
    prev=[0x4fb], succ=[0x101c]
    =================================
    0x509: v509(0x160f1) = CONST 
    0x50c: v50c(0x1) = CONST 
    0x50e: v50e(0xa0) = CONST 
    0x510: v510(0x2) = CONST 
    0x512: v512(0x10000000000000000000000000000000000000000) = EXP v510(0x2), v50e(0xa0)
    0x513: v513(0xffffffffffffffffffffffffffffffffffffffff) = SUB v512(0x10000000000000000000000000000000000000000), v50c(0x1)
    0x514: v514(0x4) = CONST 
    0x516: v516 = CALLDATALOAD v514(0x4)
    0x517: v517 = AND v516, v513(0xffffffffffffffffffffffffffffffffffffffff)
    0x518: v518(0x101c) = CONST 
    0x51b: JUMP v518(0x101c)

    Begin block 0x101c
    prev=[0x507], succ=[0x160f1]
    =================================
    0x101d: v101d(0x4) = CONST 
    0x101f: v101f(0x20) = CONST 
    0x1021: MSTORE v101f(0x20), v101d(0x4)
    0x1022: v1022(0x0) = CONST 
    0x1026: MSTORE v1022(0x0), v517
    0x1027: v1027(0x40) = CONST 
    0x102a: v102a = SHA3 v1022(0x0), v1027(0x40)
    0x102b: v102b = SLOAD v102a
    0x102c: v102c(0xff) = CONST 
    0x102e: v102e = AND v102c(0xff), v102b
    0x1030: JUMP v509(0x160f1)

    Begin block 0x160f1
    prev=[0x101c], succ=[]
    =================================
    0x160f2: v160f2(0x40) = CONST 
    0x160f5: v160f5 = MLOAD v160f2(0x40)
    0x160f7: v160f7 = ISZERO v102e
    0x160f8: v160f8 = ISZERO v160f7
    0x160fa: MSTORE v160f5, v160f8
    0x160fb: v160fb = MLOAD v160f2(0x40)
    0x160ff: v160ff = SUB v160f5, v160fb
    0x16100: v16100(0x20) = CONST 
    0x16102: v16102 = ADD v16100(0x20), v160ff
    0x16104: RETURN v160fb, v16102

}

function 0x51c(v51carg0, v51carg1, v51carg2) private {
    Begin block 0x51c
    prev=[], succ=[0x52b, 0x52f]
    =================================
    0x51d: v51d(0xa) = CONST 
    0x51f: v51f = SLOAD v51d(0xa)
    0x520: v520(0x0) = CONST 
    0x523: v523(0xff) = CONST 
    0x525: v525 = AND v523(0xff), v51f
    0x526: v526 = ISZERO v525
    0x527: v527(0x52f) = CONST 
    0x52a: JUMPI v527(0x52f), v526

    Begin block 0x52b
    prev=[0x51c], succ=[]
    =================================
    0x52b: v52b(0x0) = CONST 
    0x52e: REVERT v52b(0x0), v52b(0x0)

    Begin block 0x52f
    prev=[0x51c], succ=[0x542]
    =================================
    0x530: v530(0x8) = CONST 
    0x532: v532 = SLOAD v530(0x8)
    0x533: v533(0x542) = CONST 
    0x538: v538(0xffffffff) = CONST 
    0x53d: v53d(0x1031) = CONST 
    0x540: v540(0x1031) = AND v53d(0x1031), v538(0xffffffff)
    0x541: v541_0 = CALLPRIVATE v540(0x1031), v51carg0, v532, v533(0x542)

    Begin block 0x542
    prev=[0x52f], succ=[0x558]
    =================================
    0x543: v543(0x8) = CONST 
    0x545: SSTORE v543(0x8), v541_0
    0x546: v546(0x9) = CONST 
    0x548: v548 = SLOAD v546(0x9)
    0x549: v549(0x558) = CONST 
    0x54e: v54e(0xffffffff) = CONST 
    0x553: v553(0x103e) = CONST 
    0x556: v556(0x103e) = AND v553(0x103e), v54e(0xffffffff)
    0x557: v557_0 = CALLPRIVATE v556(0x103e), v51carg0, v548, v549(0x558)

    Begin block 0x558
    prev=[0x542], succ=[0x584]
    =================================
    0x559: v559(0x9) = CONST 
    0x55b: SSTORE v559(0x9), v557_0
    0x55c: v55c(0x1) = CONST 
    0x55e: v55e(0xa0) = CONST 
    0x560: v560(0x2) = CONST 
    0x562: v562(0x10000000000000000000000000000000000000000) = EXP v560(0x2), v55e(0xa0)
    0x563: v563(0xffffffffffffffffffffffffffffffffffffffff) = SUB v562(0x10000000000000000000000000000000000000000), v55c(0x1)
    0x565: v565 = AND v51carg1, v563(0xffffffffffffffffffffffffffffffffffffffff)
    0x566: v566(0x0) = CONST 
    0x56a: MSTORE v566(0x0), v565
    0x56b: v56b(0x2) = CONST 
    0x56d: v56d(0x20) = CONST 
    0x56f: MSTORE v56d(0x20), v56b(0x2)
    0x570: v570(0x40) = CONST 
    0x573: v573 = SHA3 v566(0x0), v570(0x40)
    0x574: v574 = SLOAD v573
    0x575: v575(0x584) = CONST 
    0x57a: v57a(0xffffffff) = CONST 
    0x57f: v57f(0x1031) = CONST 
    0x582: v582(0x1031) = AND v57f(0x1031), v57a(0xffffffff)
    0x583: v583_0 = CALLPRIVATE v582(0x1031), v51carg0, v574, v575(0x584)

    Begin block 0x584
    prev=[0x558], succ=[0x1630a]
    =================================
    0x585: v585(0x1) = CONST 
    0x587: v587(0xa0) = CONST 
    0x589: v589(0x2) = CONST 
    0x58b: v58b(0x10000000000000000000000000000000000000000) = EXP v589(0x2), v587(0xa0)
    0x58c: v58c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v58b(0x10000000000000000000000000000000000000000), v585(0x1)
    0x58e: v58e = AND v51carg1, v58c(0xffffffffffffffffffffffffffffffffffffffff)
    0x58f: v58f(0x0) = CONST 
    0x593: MSTORE v58f(0x0), v58e
    0x594: v594(0x2) = CONST 
    0x596: v596(0x20) = CONST 
    0x59a: MSTORE v596(0x20), v594(0x2)
    0x59b: v59b(0x40) = CONST 
    0x5a0: v5a0 = SHA3 v58f(0x0), v59b(0x40)
    0x5a4: SSTORE v5a0, v583_0
    0x5a6: v5a6 = MLOAD v59b(0x40)
    0x5a9: MSTORE v5a6, v51carg0
    0x5ab: v5ab = MLOAD v59b(0x40)
    0x5ae: v5ae(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0x5d3: v5d3 = SUB v5a6, v5ab
    0x5d4: v5d4 = ADD v5d3, v596(0x20)
    0x5d6: LOG2 v5ab, v5d4, v5ae(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), v58e
    0x5d7: v5d7(0x40) = CONST 
    0x5da: v5da = MLOAD v5d7(0x40)
    0x5dd: MSTORE v5da, v51carg0
    0x5df: v5df = MLOAD v5d7(0x40)
    0x5e0: v5e0(0x1) = CONST 
    0x5e2: v5e2(0xa0) = CONST 
    0x5e4: v5e4(0x2) = CONST 
    0x5e6: v5e6(0x10000000000000000000000000000000000000000) = EXP v5e4(0x2), v5e2(0xa0)
    0x5e7: v5e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e6(0x10000000000000000000000000000000000000000), v5e0(0x1)
    0x5e9: v5e9 = AND v51carg1, v5e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x5eb: v5eb(0x0) = CONST 
    0x5ee: v5ee(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x612: v612 = SUB v5da, v5df
    0x613: v613(0x20) = CONST 
    0x615: v615 = ADD v613(0x20), v612
    0x617: LOG3 v5df, v615, v5ee(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v5eb(0x0), v5e9
    0x619: v619(0x1) = CONST 
    0x3f12: v3f12(0x1630a) = CONST 
    0x3f32: JUMP v3f12(0x1630a)

    Begin block 0x1630a
    prev=[0x584], succ=[]
    =================================
    0x1630f: RETURNPRIVATE v51carg2, v619(0x1)

}

function 0x636(v636arg0, v636arg1, v636arg2) private {
    Begin block 0x636
    prev=[], succ=[0x640, 0x647]
    =================================
    0x637: v637(0x0) = CONST 
    0x63a: v63a = ISZERO v636arg1
    0x63b: v63b = ISZERO v63a
    0x63c: v63c(0x647) = CONST 
    0x63f: JUMPI v63c(0x647), v63b

    Begin block 0x640
    prev=[0x636], succ=[0x16124]
    =================================
    0x641: v641(0x0) = CONST 
    0x643: v643(0x16124) = CONST 
    0x646: JUMP v643(0x16124)

    Begin block 0x16124
    prev=[0x640], succ=[]
    =================================
    0x16129: RETURNPRIVATE v636arg2, v641(0x0)

    Begin block 0x647
    prev=[0x636], succ=[0x656, 0x657]
    =================================
    0x64b: v64b = MUL v636arg0, v636arg1
    0x650: v650 = ISZERO v636arg1
    0x651: v651 = ISZERO v650
    0x652: v652(0x657) = CONST 
    0x655: JUMPI v652(0x657), v651

    Begin block 0x656
    prev=[0x647], succ=[]
    =================================
    0x656: THROW 

    Begin block 0x657
    prev=[0x647], succ=[0x65e, 0x16149]
    =================================
    0x658: v658 = DIV v64b, v636arg1
    0x659: v659 = EQ v658, v636arg0
    0x65a: v65a(0x16149) = CONST 
    0x65d: JUMPI v65a(0x16149), v659

    Begin block 0x65e
    prev=[0x657], succ=[]
    =================================
    0x65e: THROW 

    Begin block 0x16149
    prev=[0x657], succ=[]
    =================================
    0x1614e: RETURNPRIVATE v636arg2, v64b

}

function 0x65f(v65farg0, v65farg1, v65farg2) private {
    Begin block 0x65f
    prev=[], succ=[0x670, 0x674]
    =================================
    0x660: v660(0xa) = CONST 
    0x662: v662 = SLOAD v660(0xa)
    0x663: v663(0x0) = CONST 
    0x668: v668(0xff) = CONST 
    0x66a: v66a = AND v668(0xff), v662
    0x66b: v66b = ISZERO v66a
    0x66c: v66c(0x674) = CONST 
    0x66f: JUMPI v66c(0x674), v66b

    Begin block 0x670
    prev=[0x65f], succ=[]
    =================================
    0x670: v670(0x0) = CONST 
    0x673: REVERT v670(0x0), v670(0x0)

    Begin block 0x674
    prev=[0x65f], succ=[0x691]
    =================================
    0x675: v675(0x6) = CONST 
    0x677: v677 = SLOAD v675(0x6)
    0x678: v678(0xde0b6b3a7640000) = CONST 
    0x682: v682(0x691) = CONST 
    0x687: v687(0xffffffff) = CONST 
    0x68c: v68c(0x636) = CONST 
    0x68f: v68f(0x636) = AND v68c(0x636), v687(0xffffffff)
    0x690: v690_0 = CALLPRIVATE v68f(0x636), v65farg0, v677, v682(0x691)

    Begin block 0x691
    prev=[0x674], succ=[0x699, 0x69a]
    =================================
    0x693: v693 = ISZERO v678(0xde0b6b3a7640000)
    0x694: v694 = ISZERO v693
    0x695: v695(0x69a) = CONST 
    0x698: JUMPI v695(0x69a), v694

    Begin block 0x699
    prev=[0x691], succ=[]
    =================================
    0x699: THROW 

    Begin block 0x69a
    prev=[0x691], succ=[0x6b3, 0x6bf]
    =================================
    0x69b: v69b = DIV v690_0, v678(0xde0b6b3a7640000)
    0x69e: v69e(0x0) = CONST 
    0x6a2: v6a2(0x2386f26fc10000) = CONST 
    0x6ab: v6ab = LT v65farg0, v6a2(0x2386f26fc10000)
    0x6ac: v6ac = ISZERO v6ab
    0x6ae: v6ae = ISZERO v6ac
    0x6af: v6af(0x6bf) = CONST 
    0x6b2: JUMPI v6af(0x6bf), v6ae

    Begin block 0x6b3
    prev=[0x69a], succ=[0x6bf]
    =================================
    0x6b4: v6b4(0x16345785d8a0000) = CONST 
    0x6be: v6be = LT v65farg0, v6b4(0x16345785d8a0000)
    0x4912: v4912(0x6bf) = CONST 
    0x4932: JUMP v4912(0x6bf)

    Begin block 0x6bf
    prev=[0x69a, 0x6b3], succ=[0x6c5, 0x6cd]
    =================================
    0x6bf_0x0: v6bf_0 = PHI v6ac, v6be
    0x6c0: v6c0 = ISZERO v6bf_0
    0x6c1: v6c1(0x6cd) = CONST 
    0x6c4: JUMPI v6c1(0x6cd), v6c0

    Begin block 0x6c5
    prev=[0x6bf], succ=[0x6cd]
    =================================
    0x6c6: v6c6(0x64) = CONST 
    0x6c8: v6c8(0xa) = CONST 
    0x6cb: v6cb = MUL v69b, v6c8(0xa)
    0x6cc: v6cc = DIV v6cb, v6c6(0x64)
    0x5312: v5312(0x6cd) = CONST 
    0x5332: JUMP v5312(0x6cd)

    Begin block 0x6cd
    prev=[0x6bf, 0x6c5], succ=[0x6e0, 0x6ec]
    =================================
    0x6ce: v6ce(0x16345785d8a0000) = CONST 
    0x6d8: v6d8 = LT v65farg0, v6ce(0x16345785d8a0000)
    0x6d9: v6d9 = ISZERO v6d8
    0x6db: v6db = ISZERO v6d9
    0x6dc: v6dc(0x6ec) = CONST 
    0x6df: JUMPI v6dc(0x6ec), v6db

    Begin block 0x6e0
    prev=[0x6cd], succ=[0x6ec]
    =================================
    0x6e1: v6e1(0xde0b6b3a7640000) = CONST 
    0x6eb: v6eb = LT v65farg0, v6e1(0xde0b6b3a7640000)
    0x5d12: v5d12(0x6ec) = CONST 
    0x5d32: JUMP v5d12(0x6ec)

    Begin block 0x6ec
    prev=[0x6cd, 0x6e0], succ=[0x6f2, 0x6fa]
    =================================
    0x6ec_0x0: v6ec_0 = PHI v6d9, v6eb
    0x6ed: v6ed = ISZERO v6ec_0
    0x6ee: v6ee(0x6fa) = CONST 
    0x6f1: JUMPI v6ee(0x6fa), v6ed

    Begin block 0x6f2
    prev=[0x6ec], succ=[0x6fa]
    =================================
    0x6f3: v6f3(0x64) = CONST 
    0x6f5: v6f5(0x14) = CONST 
    0x6f8: v6f8 = MUL v69b, v6f5(0x14)
    0x6f9: v6f9 = DIV v6f8, v6f3(0x64)
    0x6712: v6712(0x6fa) = CONST 
    0x6732: JUMP v6712(0x6fa)

    Begin block 0x6fa
    prev=[0x6ec, 0x6f2], succ=[0x70a, 0x712]
    =================================
    0x6fb: v6fb(0xde0b6b3a7640000) = CONST 
    0x705: v705 = LT v65farg0, v6fb(0xde0b6b3a7640000)
    0x706: v706(0x712) = CONST 
    0x709: JUMPI v706(0x712), v705

    Begin block 0x70a
    prev=[0x6fa], succ=[0x712]
    =================================
    0x70b: v70b(0x64) = CONST 
    0x70d: v70d(0x1e) = CONST 
    0x710: v710 = MUL v69b, v70d(0x1e)
    0x711: v711 = DIV v710, v70b(0x64)
    0x7112: v7112(0x712) = CONST 
    0x7132: JUMP v7112(0x712)

    Begin block 0x712
    prev=[0x6fa, 0x70a], succ=[0x722]
    =================================
    0x712_0x0: v712_0 = PHI v69e(0x0), v6cc, v6f9, v711
    0x713: v713(0x722) = CONST 
    0x718: v718(0xffffffff) = CONST 
    0x71d: v71d(0x1031) = CONST 
    0x720: v720(0x1031) = AND v71d(0x1031), v718(0xffffffff)
    0x721: v721_0 = CALLPRIVATE v720(0x1031), v712_0, v69b, v713(0x722)

    Begin block 0x722
    prev=[0x712], succ=[0x730, 0x734]
    =================================
    0x723: v723(0x9) = CONST 
    0x725: v725 = SLOAD v723(0x9)
    0x72a: v72a = GT v721_0, v725
    0x72b: v72b = ISZERO v72a
    0x72c: v72c(0x734) = CONST 
    0x72f: JUMPI v72c(0x734), v72b

    Begin block 0x730
    prev=[0x722], succ=[]
    =================================
    0x730: v730(0x0) = CONST 
    0x733: REVERT v730(0x0), v730(0x0)

    Begin block 0x734
    prev=[0x722], succ=[0x73e]
    =================================
    0x735: v735(0x73e) = CONST 
    0x73a: v73a(0x51c) = CONST 
    0x73d: v73d_0 = CALLPRIVATE v73a(0x51c), v721_0, v65farg1, v735(0x73e)

    Begin block 0x73e
    prev=[0x734], succ=[]
    =================================
    0x744: RETURNPRIVATE v65farg2

}

function 0x77c(v77carg0, v77carg1, v77carg2) private {
    Begin block 0x77c
    prev=[], succ=[0x788, 0x7b1]
    =================================
    0x77d: v77d(0x0) = CONST 
    0x780: v780 = ISZERO v77carg0
    0x782: v782 = ISZERO v780
    0x784: v784(0x7b1) = CONST 
    0x787: JUMPI v784(0x7b1), v780

    Begin block 0x788
    prev=[0x77c], succ=[0x7b1]
    =================================
    0x789: v789(0x1) = CONST 
    0x78b: v78b(0xa0) = CONST 
    0x78d: v78d(0x2) = CONST 
    0x78f: v78f(0x10000000000000000000000000000000000000000) = EXP v78d(0x2), v78b(0xa0)
    0x790: v790(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78f(0x10000000000000000000000000000000000000000), v789(0x1)
    0x791: v791 = CALLER 
    0x793: v793 = AND v790(0xffffffffffffffffffffffffffffffffffffffff), v791
    0x794: v794(0x0) = CONST 
    0x798: MSTORE v794(0x0), v793
    0x799: v799(0x3) = CONST 
    0x79b: v79b(0x20) = CONST 
    0x79f: MSTORE v79b(0x20), v799(0x3)
    0x7a0: v7a0(0x40) = CONST 
    0x7a4: v7a4 = SHA3 v794(0x0), v7a0(0x40)
    0x7a7: v7a7 = AND v77carg1, v790(0xffffffffffffffffffffffffffffffffffffffff)
    0x7a9: MSTORE v794(0x0), v7a7
    0x7ac: MSTORE v79b(0x20), v7a4
    0x7ad: v7ad = SHA3 v794(0x0), v7a0(0x40)
    0x7ae: v7ae = SLOAD v7ad
    0x7af: v7af = ISZERO v7ae
    0x7b0: v7b0 = ISZERO v7af
    0x7b12: v7b12(0x7b1) = CONST 
    0x7b32: JUMP v7b12(0x7b1)

    Begin block 0x7b1
    prev=[0x77c, 0x788], succ=[0x7b7, 0x7be]
    =================================
    0x7b1_0x0: v7b1_0 = PHI v782, v7b0
    0x7b2: v7b2 = ISZERO v7b1_0
    0x7b3: v7b3(0x7be) = CONST 
    0x7b6: JUMPI v7b3(0x7be), v7b2

    Begin block 0x7b7
    prev=[0x7b1], succ=[0x1616e]
    =================================
    0x7b8: v7b8(0x0) = CONST 
    0x7ba: v7ba(0x1616e) = CONST 
    0x7bd: JUMP v7ba(0x1616e)

    Begin block 0x1616e
    prev=[0x7b7], succ=[]
    =================================
    0x16173: RETURNPRIVATE v77carg2, v7b8(0x0)

    Begin block 0x7be
    prev=[0x7b1], succ=[]
    =================================
    0x7bf: v7bf(0x1) = CONST 
    0x7c1: v7c1(0xa0) = CONST 
    0x7c3: v7c3(0x2) = CONST 
    0x7c5: v7c5(0x10000000000000000000000000000000000000000) = EXP v7c3(0x2), v7c1(0xa0)
    0x7c6: v7c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c5(0x10000000000000000000000000000000000000000), v7bf(0x1)
    0x7c7: v7c7 = CALLER 
    0x7c9: v7c9 = AND v7c6(0xffffffffffffffffffffffffffffffffffffffff), v7c7
    0x7ca: v7ca(0x0) = CONST 
    0x7ce: MSTORE v7ca(0x0), v7c9
    0x7cf: v7cf(0x3) = CONST 
    0x7d1: v7d1(0x20) = CONST 
    0x7d5: MSTORE v7d1(0x20), v7cf(0x3)
    0x7d6: v7d6(0x40) = CONST 
    0x7da: v7da = SHA3 v7ca(0x0), v7d6(0x40)
    0x7dd: v7dd = AND v77carg1, v7c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x7e0: MSTORE v7ca(0x0), v7dd
    0x7e3: MSTORE v7d1(0x20), v7da
    0x7e7: v7e7 = SHA3 v7ca(0x0), v7d6(0x40)
    0x7ea: SSTORE v7e7, v77carg0
    0x7ec: v7ec = MLOAD v7d6(0x40)
    0x7ef: MSTORE v7ec, v77carg0
    0x7f1: v7f1 = MLOAD v7d6(0x40)
    0x7f2: v7f2(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x816: v816 = SUB v7ec, v7f1
    0x819: v819 = ADD v7d1(0x20), v816
    0x81b: LOG3 v7f1, v819, v7f2(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v7c9, v7dd
    0x81d: v81d(0x1) = CONST 
    0x823: RETURNPRIVATE v77carg2, v81d(0x1)

}

function 0xb11(vb11arg0) private {
    Begin block 0xb11
    prev=[], succ=[0xb2d, 0xb31]
    =================================
    0xb12: vb12(0x1) = CONST 
    0xb14: vb14 = SLOAD vb12(0x1)
    0xb15: vb15(0x0) = CONST 
    0xb1a: vb1a = CALLER 
    0xb1b: vb1b(0x1) = CONST 
    0xb1d: vb1d(0xa0) = CONST 
    0xb1f: vb1f(0x2) = CONST 
    0xb21: vb21(0x10000000000000000000000000000000000000000) = EXP vb1f(0x2), vb1d(0xa0)
    0xb22: vb22(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb21(0x10000000000000000000000000000000000000000), vb1b(0x1)
    0xb25: vb25 = AND vb22(0xffffffffffffffffffffffffffffffffffffffff), vb1a
    0xb27: vb27 = AND vb14, vb22(0xffffffffffffffffffffffffffffffffffffffff)
    0xb28: vb28 = EQ vb27, vb25
    0xb29: vb29(0xb31) = CONST 
    0xb2c: JUMPI vb29(0xb31), vb28

    Begin block 0xb2d
    prev=[0xb11], succ=[]
    =================================
    0xb2d: vb2d(0x0) = CONST 
    0xb30: REVERT vb2d(0x0), vb2d(0x0)

    Begin block 0xb31
    prev=[0xb11], succ=[0xb6a, 0xb73]
    =================================
    0xb34: vb34(0x1) = CONST 
    0xb36: vb36 = SLOAD vb34(0x1)
    0xb37: vb37(0x40) = CONST 
    0xb39: vb39 = MLOAD vb37(0x40)
    0xb3a: vb3a = ADDRESS 
    0xb3c: vb3c(0x1) = CONST 
    0xb3e: vb3e(0xa0) = CONST 
    0xb40: vb40(0x2) = CONST 
    0xb42: vb42(0x10000000000000000000000000000000000000000) = EXP vb40(0x2), vb3e(0xa0)
    0xb43: vb43(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb42(0x10000000000000000000000000000000000000000), vb3c(0x1)
    0xb46: vb46 = AND vb3a, vb43(0xffffffffffffffffffffffffffffffffffffffff)
    0xb47: vb47 = BALANCE vb46
    0xb4a: vb4a = AND vb36, vb43(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4d: vb4d = ISZERO vb47
    0xb4e: vb4e(0x8fc) = CONST 
    0xb51: vb51 = MUL vb4e(0x8fc), vb4d
    0xb55: vb55(0x0) = CONST 
    0xb5d: vb5d = CALL vb51, vb4a, vb47, vb39, vb55(0x0), vb39, vb55(0x0)
    0xb63: vb63 = ISZERO vb5d
    0xb65: vb65 = ISZERO vb63
    0xb66: vb66(0xb73) = CONST 
    0xb69: JUMPI vb66(0xb73), vb65

    Begin block 0xb6a
    prev=[0xb31], succ=[]
    =================================
    0xb6a: vb6a = RETURNDATASIZE 
    0xb6b: vb6b(0x0) = CONST 
    0xb6e: RETURNDATACOPY vb6b(0x0), vb6b(0x0), vb6a
    0xb6f: vb6f = RETURNDATASIZE 
    0xb70: vb70(0x0) = CONST 
    0xb72: REVERT vb70(0x0), vb6f

    Begin block 0xb73
    prev=[0xb31], succ=[]
    =================================
    0xb77: RETURNPRIVATE vb11arg0

}

function 0xb78(vb78arg0) private {
    Begin block 0xb78
    prev=[], succ=[0xbc0]
    =================================
    0xb79: vb79(0x1) = CONST 
    0xb7c: vb7c = SLOAD vb79(0x1)
    0xb7d: vb7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb92: vb92(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb7d(0xffffffffffffffffffffffffffffffffffffffff)
    0xb93: vb93 = AND vb92(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb7c
    0xb94: vb94 = CALLER 
    0xb95: vb95(0x1) = CONST 
    0xb97: vb97(0xa0) = CONST 
    0xb99: vb99(0x2) = CONST 
    0xb9b: vb9b(0x10000000000000000000000000000000000000000) = EXP vb99(0x2), vb97(0xa0)
    0xb9c: vb9c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9b(0x10000000000000000000000000000000000000000), vb95(0x1)
    0xb9f: vb9f = AND vb9c(0xffffffffffffffffffffffffffffffffffffffff), vb94
    0xba3: vba3 = OR vb9f, vb93
    0xba7: SSTORE vb79(0x1), vba3
    0xba8: vba8(0x813f3978f89409844000000) = CONST 
    0xbb6: vbb6(0xbc0) = CONST 
    0xbba: vbba = AND vb9c(0xffffffffffffffffffffffffffffffffffffffff), vba3
    0xbbc: vbbc(0x51c) = CONST 
    0xbbf: vbbf_0 = CALLPRIVATE vbbc(0x51c), vba8(0x813f3978f89409844000000), vbba, vbb6(0xbc0)

    Begin block 0xbc0
    prev=[0xb78], succ=[]
    =================================
    0xbc3: RETURNPRIVATE vb78arg0

}

function 0xfc6(vfc6arg0, vfc6arg1) private {
    Begin block 0xfc6
    prev=[], succ=[0xfdd, 0xfe1]
    =================================
    0xfc7: vfc7(0x1) = CONST 
    0xfc9: vfc9 = SLOAD vfc7(0x1)
    0xfca: vfca = CALLER 
    0xfcb: vfcb(0x1) = CONST 
    0xfcd: vfcd(0xa0) = CONST 
    0xfcf: vfcf(0x2) = CONST 
    0xfd1: vfd1(0x10000000000000000000000000000000000000000) = EXP vfcf(0x2), vfcd(0xa0)
    0xfd2: vfd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfd1(0x10000000000000000000000000000000000000000), vfcb(0x1)
    0xfd5: vfd5 = AND vfd2(0xffffffffffffffffffffffffffffffffffffffff), vfca
    0xfd7: vfd7 = AND vfc9, vfd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xfd8: vfd8 = EQ vfd7, vfd5
    0xfd9: vfd9(0xfe1) = CONST 
    0xfdc: JUMPI vfd9(0xfe1), vfd8

    Begin block 0xfdd
    prev=[0xfc6], succ=[]
    =================================
    0xfdd: vfdd(0x0) = CONST 
    0xfe0: REVERT vfdd(0x0), vfdd(0x0)

    Begin block 0xfe1
    prev=[0xfc6], succ=[0xff1, 0x162c3]
    =================================
    0xfe2: vfe2(0x1) = CONST 
    0xfe4: vfe4(0xa0) = CONST 
    0xfe6: vfe6(0x2) = CONST 
    0xfe8: vfe8(0x10000000000000000000000000000000000000000) = EXP vfe6(0x2), vfe4(0xa0)
    0xfe9: vfe9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfe8(0x10000000000000000000000000000000000000000), vfe2(0x1)
    0xfeb: vfeb = AND vfc6arg0, vfe9(0xffffffffffffffffffffffffffffffffffffffff)
    0xfec: vfec = ISZERO vfeb
    0xfed: vfed(0x162c3) = CONST 
    0xff0: JUMPI vfed(0x162c3), vfec

    Begin block 0xff1
    prev=[0xfe1], succ=[0x1632f]
    =================================
    0xff1: vff1(0x1) = CONST 
    0xff4: vff4 = SLOAD vff1(0x1)
    0xff5: vff5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100a: v100a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vff5(0xffffffffffffffffffffffffffffffffffffffff)
    0x100b: v100b = AND v100a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vff4
    0x100c: v100c(0x1) = CONST 
    0x100e: v100e(0xa0) = CONST 
    0x1010: v1010(0x2) = CONST 
    0x1012: v1012(0x10000000000000000000000000000000000000000) = EXP v1010(0x2), v100e(0xa0)
    0x1013: v1013(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1012(0x10000000000000000000000000000000000000000), v100c(0x1)
    0x1015: v1015 = AND vfc6arg0, v1013(0xffffffffffffffffffffffffffffffffffffffff)
    0x1016: v1016 = OR v1015, v100b
    0x1018: SSTORE vff1(0x1), v1016
    0x8512: v8512(0x1632f) = CONST 
    0x8532: JUMP v8512(0x1632f)

    Begin block 0x1632f
    prev=[0xff1], succ=[]
    =================================
    0x16331: RETURNPRIVATE vfc6arg1

    Begin block 0x162c3
    prev=[0xfe1], succ=[]
    =================================
    0x162c5: RETURNPRIVATE vfc6arg1

}

