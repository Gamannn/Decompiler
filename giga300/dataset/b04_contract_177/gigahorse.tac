// ---- Gigahorse recovered facts ----
// Contract: b04_contract_177
// Public functions (24):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   checkContractBalance()  [0x50312c9e]
//   createTokens()  [0xb4427263]
//   crowdsaleSupply()  [0xcdcb3cdb]
//   decimals()  [0x313ce567]
//   ethFundDeposit()  [0xa81c3bdf]
//   fallback()  [0x00000000]
//   finalize(uint256)  [0x5261aea]
//   fundingEndBlock()  [0x91b43d13]
//   fundingStartBlock()  [0xd648a647]
//   isFinalized()  [0x8d4e4083]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   tokenCreationCap()  [0x6f7920fd]
//   tokenCrowdsaleCap()  [0xd6f3c45f]
//   tokenExchangeRate()  [0x4172d080]
//   tokenFundDeposit()  [0x9a0750d5]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   updateParams(uint256,uint256,uint256,uint256)  [0xb0557bf1]
//   version()  [0x54fd4d50]
// Storage (12 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x5, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x5_20_20]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// Access-guarded functions (2):
//   createTokens() guarded by 0x1
//   fallback() guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x30c52]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x21c52: v21c52(0x30c52) = CONST 
    0x21c72: JUMPI v21c52(0x30c52), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x31652]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5261aea) = CONST 
    0x3b: v3b = EQ v34, v35(0x5261aea)
    0x22652: v22652(0x31652) = CONST 
    0x22672: JUMPI v22652(0x31652), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x32052]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v34
    0x23052: v23052(0x32052) = CONST 
    0x23072: JUMPI v23052(0x32052), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x32a52]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x23a52: v23a52(0x32a52) = CONST 
    0x23a72: JUMPI v23a52(0x32a52), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x33452]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x24452: v24452(0x33452) = CONST 
    0x24472: JUMPI v24452(0x33452), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x33e52]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x24e52: v24e52(0x33e52) = CONST 
    0x24e72: JUMPI v24e52(0x33e52), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x34852]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x25852: v25852(0x34852) = CONST 
    0x25872: JUMPI v25852(0x34852), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x35252]
    =================================
    0x78: v78(0x4172d080) = CONST 
    0x7d: v7d = EQ v78(0x4172d080), v34
    0x26252: v26252(0x35252) = CONST 
    0x26272: JUMPI v26252(0x35252), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x35c52]
    =================================
    0x83: v83(0x50312c9e) = CONST 
    0x88: v88 = EQ v83(0x50312c9e), v34
    0x26c52: v26c52(0x35c52) = CONST 
    0x26c72: JUMPI v26c52(0x35c52), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x36652]
    =================================
    0x8e: v8e(0x54fd4d50) = CONST 
    0x93: v93 = EQ v8e(0x54fd4d50), v34
    0x27652: v27652(0x36652) = CONST 
    0x27672: JUMPI v27652(0x36652), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x37052]
    =================================
    0x99: v99(0x6f7920fd) = CONST 
    0x9e: v9e = EQ v99(0x6f7920fd), v34
    0x28052: v28052(0x37052) = CONST 
    0x28072: JUMPI v28052(0x37052), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x37a52]
    =================================
    0xa4: va4(0x70a08231) = CONST 
    0xa9: va9 = EQ va4(0x70a08231), v34
    0x28a52: v28a52(0x37a52) = CONST 
    0x28a72: JUMPI v28a52(0x37a52), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x38452]
    =================================
    0xaf: vaf(0x8d4e4083) = CONST 
    0xb4: vb4 = EQ vaf(0x8d4e4083), v34
    0x29452: v29452(0x38452) = CONST 
    0x29472: JUMPI v29452(0x38452), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x38e52]
    =================================
    0xba: vba(0x91b43d13) = CONST 
    0xbf: vbf = EQ vba(0x91b43d13), v34
    0x29e52: v29e52(0x38e52) = CONST 
    0x29e72: JUMPI v29e52(0x38e52), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x39852]
    =================================
    0xc5: vc5(0x95d89b41) = CONST 
    0xca: vca = EQ vc5(0x95d89b41), v34
    0x2a852: v2a852(0x39852) = CONST 
    0x2a872: JUMPI v2a852(0x39852), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x3a252]
    =================================
    0xd0: vd0(0x9a0750d5) = CONST 
    0xd5: vd5 = EQ vd0(0x9a0750d5), v34
    0x2b252: v2b252(0x3a252) = CONST 
    0x2b272: JUMPI v2b252(0x3a252), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3ac52]
    =================================
    0xdb: vdb(0xa81c3bdf) = CONST 
    0xe0: ve0 = EQ vdb(0xa81c3bdf), v34
    0x2bc52: v2bc52(0x3ac52) = CONST 
    0x2bc72: JUMPI v2bc52(0x3ac52), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x3b652]
    =================================
    0xe6: ve6(0xa9059cbb) = CONST 
    0xeb: veb = EQ ve6(0xa9059cbb), v34
    0x2c652: v2c652(0x3b652) = CONST 
    0x2c672: JUMPI v2c652(0x3b652), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x3c052]
    =================================
    0xf1: vf1(0xb0557bf1) = CONST 
    0xf6: vf6 = EQ vf1(0xb0557bf1), v34
    0x2d052: v2d052(0x3c052) = CONST 
    0x2d072: JUMPI v2d052(0x3c052), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x3ca52]
    =================================
    0xfc: vfc(0xb4427263) = CONST 
    0x101: v101 = EQ vfc(0xb4427263), v34
    0x2da52: v2da52(0x3ca52) = CONST 
    0x2da72: JUMPI v2da52(0x3ca52), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x3d452]
    =================================
    0x107: v107(0xcdcb3cdb) = CONST 
    0x10c: v10c = EQ v107(0xcdcb3cdb), v34
    0x2e452: v2e452(0x3d452) = CONST 
    0x2e472: JUMPI v2e452(0x3d452), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x3de52]
    =================================
    0x112: v112(0xd648a647) = CONST 
    0x117: v117 = EQ v112(0xd648a647), v34
    0x2ee52: v2ee52(0x3de52) = CONST 
    0x2ee72: JUMPI v2ee52(0x3de52), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x3e852]
    =================================
    0x11d: v11d(0xd6f3c45f) = CONST 
    0x122: v122 = EQ v11d(0xd6f3c45f), v34
    0x2f852: v2f852(0x3e852) = CONST 
    0x2f872: JUMPI v2f852(0x3e852), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x30c52, 0x3f252]
    =================================
    0x128: v128(0xdd62ed3e) = CONST 
    0x12d: v12d = EQ v128(0xdd62ed3e), v34
    0x30252: v30252(0x3f252) = CONST 
    0x30272: JUMPI v30252(0x3f252), v12d

    Begin block 0x30c52
    prev=[0x0, 0x127], succ=[]
    =================================
    0x30c72: v30c72(0x132) = CONST 
    0x30c92: CALLPRIVATE v30c72(0x132)

    Begin block 0x3f252
    prev=[0x127], succ=[]
    =================================
    0x3f272: v3f272(0x506) = CONST 
    0x3f292: CALLPRIVATE v3f272(0x506)

    Begin block 0x3e852
    prev=[0x11c], succ=[]
    =================================
    0x3e872: v3e872(0x4f1) = CONST 
    0x3e892: CALLPRIVATE v3e872(0x4f1)

    Begin block 0x3de52
    prev=[0x111], succ=[]
    =================================
    0x3de72: v3de72(0x4dc) = CONST 
    0x3de92: CALLPRIVATE v3de72(0x4dc)

    Begin block 0x3d452
    prev=[0x106], succ=[]
    =================================
    0x3d472: v3d472(0x4c7) = CONST 
    0x3d492: CALLPRIVATE v3d472(0x4c7)

    Begin block 0x3ca52
    prev=[0xfb], succ=[]
    =================================
    0x3ca72: v3ca72(0x4bf) = CONST 
    0x3ca92: CALLPRIVATE v3ca72(0x4bf)

    Begin block 0x3c052
    prev=[0xf0], succ=[]
    =================================
    0x3c072: v3c072(0x49e) = CONST 
    0x3c092: CALLPRIVATE v3c072(0x49e)

    Begin block 0x3b652
    prev=[0xe5], succ=[]
    =================================
    0x3b672: v3b672(0x47a) = CONST 
    0x3b692: CALLPRIVATE v3b672(0x47a)

    Begin block 0x3ac52
    prev=[0xda], succ=[]
    =================================
    0x3ac72: v3ac72(0x465) = CONST 
    0x3ac92: CALLPRIVATE v3ac72(0x465)

    Begin block 0x3a252
    prev=[0xcf], succ=[]
    =================================
    0x3a272: v3a272(0x434) = CONST 
    0x3a292: CALLPRIVATE v3a272(0x434)

    Begin block 0x39852
    prev=[0xc4], succ=[]
    =================================
    0x39872: v39872(0x41f) = CONST 
    0x39892: CALLPRIVATE v39872(0x41f)

    Begin block 0x38e52
    prev=[0xb9], succ=[]
    =================================
    0x38e72: v38e72(0x40a) = CONST 
    0x38e92: CALLPRIVATE v38e72(0x40a)

    Begin block 0x38452
    prev=[0xae], succ=[]
    =================================
    0x38472: v38472(0x3f5) = CONST 
    0x38492: CALLPRIVATE v38472(0x3f5)

    Begin block 0x37a52
    prev=[0xa3], succ=[]
    =================================
    0x37a72: v37a72(0x3d4) = CONST 
    0x37a92: CALLPRIVATE v37a72(0x3d4)

    Begin block 0x37052
    prev=[0x98], succ=[]
    =================================
    0x37072: v37072(0x3bf) = CONST 
    0x37092: CALLPRIVATE v37072(0x3bf)

    Begin block 0x36652
    prev=[0x8d], succ=[]
    =================================
    0x36672: v36672(0x3aa) = CONST 
    0x36692: CALLPRIVATE v36672(0x3aa)

    Begin block 0x35c52
    prev=[0x82], succ=[]
    =================================
    0x35c72: v35c72(0x395) = CONST 
    0x35c92: CALLPRIVATE v35c72(0x395)

    Begin block 0x35252
    prev=[0x77], succ=[]
    =================================
    0x35272: v35272(0x380) = CONST 
    0x35292: CALLPRIVATE v35272(0x380)

    Begin block 0x34852
    prev=[0x6c], succ=[]
    =================================
    0x34872: v34872(0x36b) = CONST 
    0x34892: CALLPRIVATE v34872(0x36b)

    Begin block 0x33e52
    prev=[0x61], succ=[]
    =================================
    0x33e72: v33e72(0x341) = CONST 
    0x33e92: CALLPRIVATE v33e72(0x341)

    Begin block 0x33452
    prev=[0x56], succ=[]
    =================================
    0x33472: v33472(0x31a) = CONST 
    0x33492: CALLPRIVATE v33472(0x31a)

    Begin block 0x32a52
    prev=[0x4b], succ=[]
    =================================
    0x32a72: v32a72(0x2e2) = CONST 
    0x32a92: CALLPRIVATE v32a72(0x2e2)

    Begin block 0x32052
    prev=[0x40], succ=[]
    =================================
    0x32072: v32072(0x258) = CONST 
    0x32092: CALLPRIVATE v32072(0x258)

    Begin block 0x31652
    prev=[0xd], succ=[]
    =================================
    0x31672: v31672(0x23e) = CONST 
    0x31692: CALLPRIVATE v31672(0x23e)

}

function fallback()() public {
    Begin block 0x132
    prev=[], succ=[0x148, 0x149]
    =================================
    0x133: v133(0x5) = CONST 
    0x135: v135 = SLOAD v133(0x5)
    0x136: v136(0x0) = CONST 
    0x139: v139(0xa0) = CONST 
    0x13b: v13b(0x2) = CONST 
    0x13d: v13d(0x10000000000000000000000000000000000000000) = EXP v13b(0x2), v139(0xa0)
    0x13f: v13f = DIV v135, v13d(0x10000000000000000000000000000000000000000)
    0x140: v140(0xff) = CONST 
    0x142: v142 = AND v140(0xff), v13f
    0x143: v143 = ISZERO v142
    0x144: v144(0x149) = CONST 
    0x147: JUMPI v144(0x149), v143

    Begin block 0x148
    prev=[0x132], succ=[]
    =================================
    0x148: THROW 

    Begin block 0x149
    prev=[0x132], succ=[0x154, 0x158]
    =================================
    0x14a: v14a(0x6) = CONST 
    0x14c: v14c = SLOAD v14a(0x6)
    0x14d: v14d = NUMBER 
    0x14e: v14e = LT v14d, v14c
    0x14f: v14f = ISZERO v14e
    0x150: v150(0x158) = CONST 
    0x153: JUMPI v150(0x158), v14f

    Begin block 0x154
    prev=[0x149], succ=[]
    =================================
    0x154: v154(0x0) = CONST 
    0x157: REVERT v154(0x0), v154(0x0)

    Begin block 0x158
    prev=[0x149], succ=[0x162, 0x166]
    =================================
    0x159: v159(0x7) = CONST 
    0x15b: v15b = SLOAD v159(0x7)
    0x15c: v15c = NUMBER 
    0x15d: v15d = LT v15c, v15b
    0x15e: v15e(0x166) = CONST 
    0x161: JUMPI v15e(0x166), v15d

    Begin block 0x162
    prev=[0x158], succ=[]
    =================================
    0x162: v162(0x0) = CONST 
    0x165: REVERT v162(0x0), v162(0x0)

    Begin block 0x166
    prev=[0x158], succ=[0x16f, 0x173]
    =================================
    0x167: v167(0x0) = CONST 
    0x169: v169 = CALLVALUE 
    0x16a: v16a = GT v169, v167(0x0)
    0x16b: v16b(0x173) = CONST 
    0x16e: JUMPI v16b(0x173), v16a

    Begin block 0x16f
    prev=[0x166], succ=[]
    =================================
    0x16f: v16f(0x0) = CONST 
    0x172: REVERT v16f(0x0), v16f(0x0)

    Begin block 0x173
    prev=[0x166], succ=[0x17f]
    =================================
    0x174: v174(0x17f) = CONST 
    0x177: v177 = CALLVALUE 
    0x178: v178(0x9) = CONST 
    0x17a: v17a = SLOAD v178(0x9)
    0x17b: v17b(0x52d) = CONST 
    0x17e: v17e_0 = CALLPRIVATE v17b(0x52d), v17a, v177, v174(0x17f)

    Begin block 0x17f
    prev=[0x173], succ=[0x18d]
    =================================
    0x182: v182(0x18d) = CONST 
    0x185: v185(0x8) = CONST 
    0x187: v187 = SLOAD v185(0x8)
    0x189: v189(0x558) = CONST 
    0x18c: v18c_0 = CALLPRIVATE v189(0x558), v17e_0, v187, v182(0x18d)

    Begin block 0x18d
    prev=[0x17f], succ=[0x19c, 0x1a0]
    =================================
    0x18e: v18e(0x8) = CONST 
    0x192: SSTORE v18e(0x8), v18c_0
    0x193: v193(0xa) = CONST 
    0x195: v195 = SLOAD v193(0xa)
    0x196: v196 = LT v195, v18c_0
    0x197: v197 = ISZERO v196
    0x198: v198(0x1a0) = CONST 
    0x19b: JUMPI v198(0x1a0), v197

    Begin block 0x19c
    prev=[0x18d], succ=[]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: REVERT v19c(0x0), v19c(0x0)

    Begin block 0x1a0
    prev=[0x18d], succ=[0x1ba]
    =================================
    0x1a1: v1a1 = CALLER 
    0x1a2: v1a2(0x0) = CONST 
    0x1a6: MSTORE v1a2(0x0), v1a1
    0x1a7: v1a7(0x1) = CONST 
    0x1a9: v1a9(0x20) = CONST 
    0x1ab: MSTORE v1a9(0x20), v1a7(0x1)
    0x1ac: v1ac(0x40) = CONST 
    0x1af: v1af = SHA3 v1a2(0x0), v1ac(0x40)
    0x1b0: v1b0 = SLOAD v1af
    0x1b1: v1b1(0x1ba) = CONST 
    0x1b6: v1b6(0x558) = CONST 
    0x1b9: v1b9_0 = CALLPRIVATE v1b6(0x558), v17e_0, v1b0, v1b1(0x1ba)

    Begin block 0x1ba
    prev=[0x1a0], succ=[0x1e8]
    =================================
    0x1bb: v1bb = CALLER 
    0x1bc: v1bc(0x0) = CONST 
    0x1c0: MSTORE v1bc(0x0), v1bb
    0x1c1: v1c1(0x1) = CONST 
    0x1c3: v1c3(0x20) = CONST 
    0x1c5: MSTORE v1c3(0x20), v1c1(0x1)
    0x1c6: v1c6(0x40) = CONST 
    0x1ca: v1ca = SHA3 v1bc(0x0), v1c6(0x40)
    0x1ce: SSTORE v1ca, v1b9_0
    0x1cf: v1cf(0x5) = CONST 
    0x1d1: v1d1 = SLOAD v1cf(0x5)
    0x1d2: v1d2(0x1) = CONST 
    0x1d4: v1d4(0xa0) = CONST 
    0x1d6: v1d6(0x2) = CONST 
    0x1d8: v1d8(0x10000000000000000000000000000000000000000) = EXP v1d6(0x2), v1d4(0xa0)
    0x1d9: v1d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d8(0x10000000000000000000000000000000000000000), v1d2(0x1)
    0x1da: v1da = AND v1d9(0xffffffffffffffffffffffffffffffffffffffff), v1d1
    0x1dc: MSTORE v1bc(0x0), v1da
    0x1dd: v1dd = SHA3 v1bc(0x0), v1c6(0x40)
    0x1de: v1de = SLOAD v1dd
    0x1df: v1df(0x1e8) = CONST 
    0x1e4: v1e4(0x572) = CONST 
    0x1e7: v1e7_0 = CALLPRIVATE v1e4(0x572), v17e_0, v1de, v1df(0x1e8)

    Begin block 0x1e8
    prev=[0x1ba], succ=[]
    =================================
    0x1e9: v1e9(0x5) = CONST 
    0x1eb: v1eb = SLOAD v1e9(0x5)
    0x1ec: v1ec(0x1) = CONST 
    0x1ee: v1ee(0xa0) = CONST 
    0x1f0: v1f0(0x2) = CONST 
    0x1f2: v1f2(0x10000000000000000000000000000000000000000) = EXP v1f0(0x2), v1ee(0xa0)
    0x1f3: v1f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f2(0x10000000000000000000000000000000000000000), v1ec(0x1)
    0x1f4: v1f4 = AND v1f3(0xffffffffffffffffffffffffffffffffffffffff), v1eb
    0x1f5: v1f5(0x0) = CONST 
    0x1f9: MSTORE v1f5(0x0), v1f4
    0x1fa: v1fa(0x1) = CONST 
    0x1fc: v1fc(0x20) = CONST 
    0x200: MSTORE v1fc(0x20), v1fa(0x1)
    0x201: v201(0x40) = CONST 
    0x206: v206 = SHA3 v1f5(0x0), v201(0x40)
    0x20a: SSTORE v206, v1e7_0
    0x20c: v20c = MLOAD v201(0x40)
    0x20f: MSTORE v20c, v17e_0
    0x211: v211 = MLOAD v201(0x40)
    0x212: v212 = CALLER 
    0x214: v214(0xc6beeccc5283af4960d692dfbf1c08ab417451793ee98abc1aba007785d4e3a2) = CONST 
    0x238: v238 = SUB v20c, v211
    0x239: v239 = ADD v238, v1fc(0x20)
    0x23b: LOG2 v211, v239, v214(0xc6beeccc5283af4960d692dfbf1c08ab417451793ee98abc1aba007785d4e3a2), v212
    0x23d: STOP 

}

function finalize(uint256)() public {
    Begin block 0x23e
    prev=[], succ=[0x246, 0x24a]
    =================================
    0x23f: v23f = CALLVALUE 
    0x241: v241 = ISZERO v23f
    0x242: v242(0x24a) = CONST 
    0x245: JUMPI v242(0x24a), v241

    Begin block 0x246
    prev=[0x23e], succ=[]
    =================================
    0x246: v246(0x0) = CONST 
    0x249: REVERT v246(0x0), v246(0x0)

    Begin block 0x24a
    prev=[0x23e], succ=[0xcce4]
    =================================
    0x24c: v24c(0xcce4) = CONST 
    0x24f: v24f(0x4) = CONST 
    0x251: v251 = CALLDATALOAD v24f(0x4)
    0x252: v252(0x589) = CONST 
    0x255: CALLPRIVATE v252(0x589), v251, v24c(0xcce4)

    Begin block 0xcce4
    prev=[0x24a], succ=[]
    =================================
    0xcce5: STOP 

}

function name()() public {
    Begin block 0x258
    prev=[], succ=[0x260, 0x264]
    =================================
    0x259: v259 = CALLVALUE 
    0x25b: v25b = ISZERO v259
    0x25c: v25c(0x264) = CONST 
    0x25f: JUMPI v25c(0x264), v25b

    Begin block 0x260
    prev=[0x258], succ=[]
    =================================
    0x260: v260(0x0) = CONST 
    0x263: REVERT v260(0x0), v260(0x0)

    Begin block 0x264
    prev=[0x258], succ=[0x60c]
    =================================
    0x266: v266(0xcd05) = CONST 
    0x269: v269(0x60c) = CONST 
    0x26c: JUMP v269(0x60c)

    Begin block 0x60c
    prev=[0x264], succ=[0xcd05]
    =================================
    0x60d: v60d(0x40) = CONST 
    0x610: v610 = MLOAD v60d(0x40)
    0x613: v613 = ADD v60d(0x40), v610
    0x616: MSTORE v60d(0x40), v613
    0x617: v617(0x8) = CONST 
    0x61a: MSTORE v610, v617(0x8)
    0x61b: v61b(0x4649524544415445000000000000000000000000000000000000000000000000) = CONST 
    0x63c: v63c(0x20) = CONST 
    0x63f: v63f = ADD v610, v63c(0x20)
    0x640: MSTORE v63f, v61b(0x4649524544415445000000000000000000000000000000000000000000000000)
    0x642: JUMP v266(0xcd05)

    Begin block 0xcd05
    prev=[0x60c], succ=[0x28f0x258]
    =================================
    0xcd06: vcd06(0x40) = CONST 
    0xcd09: vcd09 = MLOAD vcd06(0x40)
    0xcd0a: vcd0a(0x20) = CONST 
    0xcd0e: MSTORE vcd09, vcd0a(0x20)
    0xcd10: vcd10 = MLOAD v610
    0xcd13: vcd13 = ADD vcd09, vcd0a(0x20)
    0xcd14: MSTORE vcd13, vcd10
    0xcd16: vcd16 = MLOAD v610
    0xcd1d: vcd1d = ADD vcd09, vcd06(0x40)
    0xcd20: vcd20 = ADD v610, vcd0a(0x20)
    0xcd25: vcd25(0x0) = CONST 
    0xe0da: ve0da(0x28f) = CONST 
    0xe0fa: JUMP ve0da(0x28f)

    Begin block 0x28f0x258
    prev=[0xcd05, 0x2980x258], succ=[0x2980x258, 0x2a70x258]
    =================================
    0x28f0x258_0x0: v28f258_0 = PHI vcd25(0x0), v2582a2
    0x2920x258: v258292 = LT v28f258_0, vcd16
    0x2930x258: v258293 = ISZERO v258292
    0x2940x258: v258294(0x2a7) = CONST 
    0x2970x258: JUMPI v258294(0x2a7), v258293

    Begin block 0x2980x258
    prev=[0x28f0x258], succ=[0x28f0x258]
    =================================
    0x2980x258_0x0: v298258_0 = PHI vcd25(0x0), v2582a2
    0x29a0x258: v25829a = ADD v298258_0, vcd20
    0x29b0x258: v25829b = MLOAD v25829a
    0x29e0x258: v25829e = ADD v298258_0, vcd1d
    0x29f0x258: MSTORE v25829e, v25829b
    0x2a00x258: v2582a0(0x20) = CONST 
    0x2a20x258: v2582a2 = ADD v2582a0(0x20), v298258_0
    0x2a30x258: v2582a3(0x28f) = CONST 
    0x2a60x258: JUMP v2582a3(0x28f)

    Begin block 0x2a70x258
    prev=[0x28f0x258], succ=[0x2d40x258, 0x2bb0x258]
    =================================
    0x2b00x258: v2582b0 = ADD vcd16, vcd1d
    0x2b20x258: v2582b2(0x1f) = CONST 
    0x2b40x258: v2582b4 = AND v2582b2(0x1f), vcd16
    0x2b60x258: v2582b6 = ISZERO v2582b4
    0x2b70x258: v2582b7(0x2d4) = CONST 
    0x2ba0x258: JUMPI v2582b7(0x2d4), v2582b6

    Begin block 0x2d40x258
    prev=[0x2a70x258, 0x2bb0x258], succ=[]
    =================================
    0x2d40x258_0x1: v2d4258_1 = PHI v2582d1, v2582b0
    0x2da0x258: v2582da(0x40) = CONST 
    0x2dc0x258: v2582dc = MLOAD v2582da(0x40)
    0x2df0x258: v2582df = SUB v2d4258_1, v2582dc
    0x2e10x258: RETURN v2582dc, v2582df

    Begin block 0x2bb0x258
    prev=[0x2a70x258], succ=[0x2d40x258]
    =================================
    0x2bd0x258: v2582bd = SUB v2582b0, v2582b4
    0x2bf0x258: v2582bf = MLOAD v2582bd
    0x2c00x258: v2582c0(0x1) = CONST 
    0x2c30x258: v2582c3(0x20) = CONST 
    0x2c50x258: v2582c5 = SUB v2582c3(0x20), v2582b4
    0x2c60x258: v2582c6(0x100) = CONST 
    0x2c90x258: v2582c9 = EXP v2582c6(0x100), v2582c5
    0x2ca0x258: v2582ca = SUB v2582c9, v2582c0(0x1)
    0x2cb0x258: v2582cb = NOT v2582ca
    0x2cc0x258: v2582cc = AND v2582cb, v2582bf
    0x2ce0x258: MSTORE v2582bd, v2582cc
    0x2cf0x258: v2582cf(0x20) = CONST 
    0x2d10x258: v2582d1 = ADD v2582cf(0x20), v2582bd
    0x20420x258: v2582042(0x2d4) = CONST 
    0x20620x258: JUMP v2582042(0x2d4)

}

function approve(address,uint256)() public {
    Begin block 0x2e2
    prev=[], succ=[0x2ea, 0x2ee]
    =================================
    0x2e3: v2e3 = CALLVALUE 
    0x2e5: v2e5 = ISZERO v2e3
    0x2e6: v2e6(0x2ee) = CONST 
    0x2e9: JUMPI v2e6(0x2ee), v2e5

    Begin block 0x2ea
    prev=[0x2e2], succ=[]
    =================================
    0x2ea: v2ea(0x0) = CONST 
    0x2ed: REVERT v2ea(0x0), v2ea(0x0)

    Begin block 0x2ee
    prev=[0x2e2], succ=[0x643]
    =================================
    0x2f0: v2f0(0xe11a) = CONST 
    0x2f3: v2f3(0x1) = CONST 
    0x2f5: v2f5(0xa0) = CONST 
    0x2f7: v2f7(0x2) = CONST 
    0x2f9: v2f9(0x10000000000000000000000000000000000000000) = EXP v2f7(0x2), v2f5(0xa0)
    0x2fa: v2fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f9(0x10000000000000000000000000000000000000000), v2f3(0x1)
    0x2fb: v2fb(0x4) = CONST 
    0x2fd: v2fd = CALLDATALOAD v2fb(0x4)
    0x2fe: v2fe = AND v2fd, v2fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ff: v2ff(0x24) = CONST 
    0x301: v301 = CALLDATALOAD v2ff(0x24)
    0x302: v302(0x643) = CONST 
    0x305: JUMP v302(0x643)

    Begin block 0x643
    prev=[0x2ee], succ=[0xe11a]
    =================================
    0x644: v644 = CALLER 
    0x645: v645(0x0) = CONST 
    0x649: MSTORE v645(0x0), v644
    0x64a: v64a(0x2) = CONST 
    0x64c: v64c(0x20) = CONST 
    0x650: MSTORE v64c(0x20), v64a(0x2)
    0x651: v651(0x40) = CONST 
    0x655: v655 = SHA3 v645(0x0), v651(0x40)
    0x656: v656(0x1) = CONST 
    0x658: v658(0xa0) = CONST 
    0x65a: v65a(0x2) = CONST 
    0x65c: v65c(0x10000000000000000000000000000000000000000) = EXP v65a(0x2), v658(0xa0)
    0x65d: v65d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65c(0x10000000000000000000000000000000000000000), v656(0x1)
    0x65f: v65f = AND v2fe, v65d(0xffffffffffffffffffffffffffffffffffffffff)
    0x662: MSTORE v645(0x0), v65f
    0x665: MSTORE v64c(0x20), v655
    0x668: v668 = SHA3 v645(0x0), v651(0x40)
    0x66b: SSTORE v668, v301
    0x66d: v66d = MLOAD v651(0x40)
    0x670: MSTORE v66d, v301
    0x672: v672 = MLOAD v651(0x40)
    0x679: v679(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x69d: v69d = SUB v66d, v672
    0x69e: v69e = ADD v69d, v64c(0x20)
    0x6a0: LOG3 v672, v69e, v679(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v644, v65f
    0x6a2: v6a2(0x1) = CONST 
    0x6a8: JUMP v2f0(0xe11a)

    Begin block 0xe11a
    prev=[0x643], succ=[]
    =================================
    0xe11b: ve11b(0x40) = CONST 
    0xe11e: ve11e = MLOAD ve11b(0x40)
    0xe120: ve120 = ISZERO v6a2(0x1)
    0xe121: ve121 = ISZERO ve120
    0xe123: MSTORE ve11e, ve121
    0xe124: ve124 = MLOAD ve11b(0x40)
    0xe128: ve128 = SUB ve11e, ve124
    0xe129: ve129(0x20) = CONST 
    0xe12b: ve12b = ADD ve129(0x20), ve128
    0xe12d: RETURN ve124, ve12b

}

function totalSupply()() public {
    Begin block 0x31a
    prev=[], succ=[0x322, 0x326]
    =================================
    0x31b: v31b = CALLVALUE 
    0x31d: v31d = ISZERO v31b
    0x31e: v31e(0x326) = CONST 
    0x321: JUMPI v31e(0x326), v31d

    Begin block 0x322
    prev=[0x31a], succ=[]
    =================================
    0x322: v322(0x0) = CONST 
    0x325: REVERT v322(0x0), v322(0x0)

    Begin block 0x326
    prev=[0x31a], succ=[0x6a9]
    =================================
    0x328: v328(0xe14d) = CONST 
    0x32b: v32b(0x6a9) = CONST 
    0x32e: JUMP v32b(0x6a9)

    Begin block 0x6a9
    prev=[0x326], succ=[0xe14d]
    =================================
    0x6aa: v6aa(0x0) = CONST 
    0x6ac: v6ac = SLOAD v6aa(0x0)
    0x6ae: JUMP v328(0xe14d)

    Begin block 0xe14d
    prev=[0x6a9], succ=[]
    =================================
    0xe14e: ve14e(0x40) = CONST 
    0xe151: ve151 = MLOAD ve14e(0x40)
    0xe154: MSTORE ve151, v6ac
    0xe155: ve155 = MLOAD ve14e(0x40)
    0xe159: ve159 = SUB ve151, ve155
    0xe15a: ve15a(0x20) = CONST 
    0xe15c: ve15c = ADD ve15a(0x20), ve159
    0xe15e: RETURN ve155, ve15c

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x341
    prev=[], succ=[0x349, 0x34d]
    =================================
    0x342: v342 = CALLVALUE 
    0x344: v344 = ISZERO v342
    0x345: v345(0x34d) = CONST 
    0x348: JUMPI v345(0x34d), v344

    Begin block 0x349
    prev=[0x341], succ=[]
    =================================
    0x349: v349(0x0) = CONST 
    0x34c: REVERT v349(0x0), v349(0x0)

    Begin block 0x34d
    prev=[0x341], succ=[0xe17e]
    =================================
    0x34f: v34f(0xe17e) = CONST 
    0x352: v352(0x1) = CONST 
    0x354: v354(0xa0) = CONST 
    0x356: v356(0x2) = CONST 
    0x358: v358(0x10000000000000000000000000000000000000000) = EXP v356(0x2), v354(0xa0)
    0x359: v359(0xffffffffffffffffffffffffffffffffffffffff) = SUB v358(0x10000000000000000000000000000000000000000), v352(0x1)
    0x35a: v35a(0x4) = CONST 
    0x35c: v35c = CALLDATALOAD v35a(0x4)
    0x35e: v35e = AND v359(0xffffffffffffffffffffffffffffffffffffffff), v35c
    0x360: v360(0x24) = CONST 
    0x362: v362 = CALLDATALOAD v360(0x24)
    0x363: v363 = AND v362, v359(0xffffffffffffffffffffffffffffffffffffffff)
    0x364: v364(0x44) = CONST 
    0x366: v366 = CALLDATALOAD v364(0x44)
    0x367: v367(0x6af) = CONST 
    0x36a: v36a_0 = CALLPRIVATE v367(0x6af), v366, v363, v35e, v34f(0xe17e)

    Begin block 0xe17e
    prev=[0x34d], succ=[]
    =================================
    0xe17f: ve17f(0x40) = CONST 
    0xe182: ve182 = MLOAD ve17f(0x40)
    0xe184: ve184 = ISZERO v36a_0
    0xe185: ve185 = ISZERO ve184
    0xe187: MSTORE ve182, ve185
    0xe188: ve188 = MLOAD ve17f(0x40)
    0xe18c: ve18c = SUB ve182, ve188
    0xe18d: ve18d(0x20) = CONST 
    0xe18f: ve18f = ADD ve18d(0x20), ve18c
    0xe191: RETURN ve188, ve18f

}

function decimals()() public {
    Begin block 0x36b
    prev=[], succ=[0x373, 0x377]
    =================================
    0x36c: v36c = CALLVALUE 
    0x36e: v36e = ISZERO v36c
    0x36f: v36f(0x377) = CONST 
    0x372: JUMPI v36f(0x377), v36e

    Begin block 0x373
    prev=[0x36b], succ=[]
    =================================
    0x373: v373(0x0) = CONST 
    0x376: REVERT v373(0x0), v373(0x0)

    Begin block 0x377
    prev=[0x36b], succ=[0x79b]
    =================================
    0x379: v379(0xe1b1) = CONST 
    0x37c: v37c(0x79b) = CONST 
    0x37f: JUMP v37c(0x79b)

    Begin block 0x79b
    prev=[0x377], succ=[0xe1b1]
    =================================
    0x79c: v79c(0x0) = CONST 
    0x79f: JUMP v379(0xe1b1)

    Begin block 0xe1b1
    prev=[0x79b], succ=[]
    =================================
    0xe1b2: ve1b2(0x40) = CONST 
    0xe1b5: ve1b5 = MLOAD ve1b2(0x40)
    0xe1b8: MSTORE ve1b5, v79c(0x0)
    0xe1b9: ve1b9 = MLOAD ve1b2(0x40)
    0xe1bd: ve1bd = SUB ve1b5, ve1b9
    0xe1be: ve1be(0x20) = CONST 
    0xe1c0: ve1c0 = ADD ve1be(0x20), ve1bd
    0xe1c2: RETURN ve1b9, ve1c0

}

function tokenExchangeRate()() public {
    Begin block 0x380
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x381: v381 = CALLVALUE 
    0x383: v383 = ISZERO v381
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x380], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x380], succ=[0x7a0]
    =================================
    0x38e: v38e(0xe1e2) = CONST 
    0x391: v391(0x7a0) = CONST 
    0x394: JUMP v391(0x7a0)

    Begin block 0x7a0
    prev=[0x38c], succ=[0xe1e2]
    =================================
    0x7a1: v7a1(0x9) = CONST 
    0x7a3: v7a3 = SLOAD v7a1(0x9)
    0x7a5: JUMP v38e(0xe1e2)

    Begin block 0xe1e2
    prev=[0x7a0], succ=[]
    =================================
    0xe1e3: ve1e3(0x40) = CONST 
    0xe1e6: ve1e6 = MLOAD ve1e3(0x40)
    0xe1e9: MSTORE ve1e6, v7a3
    0xe1ea: ve1ea = MLOAD ve1e3(0x40)
    0xe1ee: ve1ee = SUB ve1e6, ve1ea
    0xe1ef: ve1ef(0x20) = CONST 
    0xe1f1: ve1f1 = ADD ve1ef(0x20), ve1ee
    0xe1f3: RETURN ve1ea, ve1f1

}

function checkContractBalance()() public {
    Begin block 0x395
    prev=[], succ=[0x39d, 0x3a1]
    =================================
    0x396: v396 = CALLVALUE 
    0x398: v398 = ISZERO v396
    0x399: v399(0x3a1) = CONST 
    0x39c: JUMPI v399(0x3a1), v398

    Begin block 0x39d
    prev=[0x395], succ=[]
    =================================
    0x39d: v39d(0x0) = CONST 
    0x3a0: REVERT v39d(0x0), v39d(0x0)

    Begin block 0x3a1
    prev=[0x395], succ=[0x7a6]
    =================================
    0x3a3: v3a3(0xe213) = CONST 
    0x3a6: v3a6(0x7a6) = CONST 
    0x3a9: JUMP v3a6(0x7a6)

    Begin block 0x7a6
    prev=[0x3a1], succ=[0xe213]
    =================================
    0x7a7: v7a7 = ADDRESS 
    0x7a8: v7a8 = BALANCE v7a7
    0x7aa: JUMP v3a3(0xe213)

    Begin block 0xe213
    prev=[0x7a6], succ=[]
    =================================
    0xe214: ve214(0x40) = CONST 
    0xe217: ve217 = MLOAD ve214(0x40)
    0xe21a: MSTORE ve217, v7a8
    0xe21b: ve21b = MLOAD ve214(0x40)
    0xe21f: ve21f = SUB ve217, ve21b
    0xe220: ve220(0x20) = CONST 
    0xe222: ve222 = ADD ve220(0x20), ve21f
    0xe224: RETURN ve21b, ve222

}

function version()() public {
    Begin block 0x3aa
    prev=[], succ=[0x3b2, 0x3b6]
    =================================
    0x3ab: v3ab = CALLVALUE 
    0x3ad: v3ad = ISZERO v3ab
    0x3ae: v3ae(0x3b6) = CONST 
    0x3b1: JUMPI v3ae(0x3b6), v3ad

    Begin block 0x3b2
    prev=[0x3aa], succ=[]
    =================================
    0x3b2: v3b2(0x0) = CONST 
    0x3b5: REVERT v3b2(0x0), v3b2(0x0)

    Begin block 0x3b6
    prev=[0x3aa], succ=[0xe244]
    =================================
    0x3b8: v3b8(0xe244) = CONST 
    0x3bb: v3bb(0x7ab) = CONST 
    0x3be: v3be_0, v3be_1 = CALLPRIVATE v3bb(0x7ab), v3b8(0xe244)

    Begin block 0xe244
    prev=[0x3b6], succ=[0x28f0x3aa]
    =================================
    0xe245: ve245(0x40) = CONST 
    0xe248: ve248 = MLOAD ve245(0x40)
    0xe249: ve249(0x20) = CONST 
    0xe24d: MSTORE ve248, ve249(0x20)
    0xe24f: ve24f = MLOAD v3be_0
    0xe252: ve252 = ADD ve248, ve249(0x20)
    0xe253: MSTORE ve252, ve24f
    0xe255: ve255 = MLOAD v3be_0
    0xe25c: ve25c = ADD ve248, ve245(0x40)
    0xe25f: ve25f = ADD v3be_0, ve249(0x20)
    0xe264: ve264(0x0) = CONST 
    0xf619: vf619(0x28f) = CONST 
    0xf639: JUMP vf619(0x28f)

    Begin block 0x28f0x3aa
    prev=[0xe244, 0x2980x3aa], succ=[0x2980x3aa, 0x2a70x3aa]
    =================================
    0x28f0x3aa_0x0: v28f3aa_0 = PHI ve264(0x0), v3aa2a2
    0x2920x3aa: v3aa292 = LT v28f3aa_0, ve255
    0x2930x3aa: v3aa293 = ISZERO v3aa292
    0x2940x3aa: v3aa294(0x2a7) = CONST 
    0x2970x3aa: JUMPI v3aa294(0x2a7), v3aa293

    Begin block 0x2980x3aa
    prev=[0x28f0x3aa], succ=[0x28f0x3aa]
    =================================
    0x2980x3aa_0x0: v2983aa_0 = PHI ve264(0x0), v3aa2a2
    0x29a0x3aa: v3aa29a = ADD v2983aa_0, ve25f
    0x29b0x3aa: v3aa29b = MLOAD v3aa29a
    0x29e0x3aa: v3aa29e = ADD v2983aa_0, ve25c
    0x29f0x3aa: MSTORE v3aa29e, v3aa29b
    0x2a00x3aa: v3aa2a0(0x20) = CONST 
    0x2a20x3aa: v3aa2a2 = ADD v3aa2a0(0x20), v2983aa_0
    0x2a30x3aa: v3aa2a3(0x28f) = CONST 
    0x2a60x3aa: JUMP v3aa2a3(0x28f)

    Begin block 0x2a70x3aa
    prev=[0x28f0x3aa], succ=[0x2bb0x3aa, 0x2d40x3aa]
    =================================
    0x2b00x3aa: v3aa2b0 = ADD ve255, ve25c
    0x2b20x3aa: v3aa2b2(0x1f) = CONST 
    0x2b40x3aa: v3aa2b4 = AND v3aa2b2(0x1f), ve255
    0x2b60x3aa: v3aa2b6 = ISZERO v3aa2b4
    0x2b70x3aa: v3aa2b7(0x2d4) = CONST 
    0x2ba0x3aa: JUMPI v3aa2b7(0x2d4), v3aa2b6

    Begin block 0x2bb0x3aa
    prev=[0x2a70x3aa], succ=[0x2d40x3aa]
    =================================
    0x2bd0x3aa: v3aa2bd = SUB v3aa2b0, v3aa2b4
    0x2bf0x3aa: v3aa2bf = MLOAD v3aa2bd
    0x2c00x3aa: v3aa2c0(0x1) = CONST 
    0x2c30x3aa: v3aa2c3(0x20) = CONST 
    0x2c50x3aa: v3aa2c5 = SUB v3aa2c3(0x20), v3aa2b4
    0x2c60x3aa: v3aa2c6(0x100) = CONST 
    0x2c90x3aa: v3aa2c9 = EXP v3aa2c6(0x100), v3aa2c5
    0x2ca0x3aa: v3aa2ca = SUB v3aa2c9, v3aa2c0(0x1)
    0x2cb0x3aa: v3aa2cb = NOT v3aa2ca
    0x2cc0x3aa: v3aa2cc = AND v3aa2cb, v3aa2bf
    0x2ce0x3aa: MSTORE v3aa2bd, v3aa2cc
    0x2cf0x3aa: v3aa2cf(0x20) = CONST 
    0x2d10x3aa: v3aa2d1 = ADD v3aa2cf(0x20), v3aa2bd
    0x20420x3aa: v3aa2042(0x2d4) = CONST 
    0x20620x3aa: JUMP v3aa2042(0x2d4)

    Begin block 0x2d40x3aa
    prev=[0x2a70x3aa, 0x2bb0x3aa], succ=[]
    =================================
    0x2d40x3aa_0x1: v2d43aa_1 = PHI v3aa2d1, v3aa2b0
    0x2da0x3aa: v3aa2da(0x40) = CONST 
    0x2dc0x3aa: v3aa2dc = MLOAD v3aa2da(0x40)
    0x2df0x3aa: v3aa2df = SUB v2d43aa_1, v3aa2dc
    0x2e10x3aa: RETURN v3aa2dc, v3aa2df

}

function tokenCreationCap()() public {
    Begin block 0x3bf
    prev=[], succ=[0x3c7, 0x3cb]
    =================================
    0x3c0: v3c0 = CALLVALUE 
    0x3c2: v3c2 = ISZERO v3c0
    0x3c3: v3c3(0x3cb) = CONST 
    0x3c6: JUMPI v3c3(0x3cb), v3c2

    Begin block 0x3c7
    prev=[0x3bf], succ=[]
    =================================
    0x3c7: v3c7(0x0) = CONST 
    0x3ca: REVERT v3c7(0x0), v3c7(0x0)

    Begin block 0x3cb
    prev=[0x3bf], succ=[0x839]
    =================================
    0x3cd: v3cd(0xf659) = CONST 
    0x3d0: v3d0(0x839) = CONST 
    0x3d3: JUMP v3d0(0x839)

    Begin block 0x839
    prev=[0x3cb], succ=[0xf659]
    =================================
    0x83a: v83a(0x48cab98f1671af58000000) = CONST 
    0x847: JUMP v3cd(0xf659)

    Begin block 0xf659
    prev=[0x839], succ=[]
    =================================
    0xf65a: vf65a(0x40) = CONST 
    0xf65d: vf65d = MLOAD vf65a(0x40)
    0xf660: MSTORE vf65d, v83a(0x48cab98f1671af58000000)
    0xf661: vf661 = MLOAD vf65a(0x40)
    0xf665: vf665 = SUB vf65d, vf661
    0xf666: vf666(0x20) = CONST 
    0xf668: vf668 = ADD vf666(0x20), vf665
    0xf66a: RETURN vf661, vf668

}

function balanceOf(address)() public {
    Begin block 0x3d4
    prev=[], succ=[0x3dc, 0x3e0]
    =================================
    0x3d5: v3d5 = CALLVALUE 
    0x3d7: v3d7 = ISZERO v3d5
    0x3d8: v3d8(0x3e0) = CONST 
    0x3db: JUMPI v3d8(0x3e0), v3d7

    Begin block 0x3dc
    prev=[0x3d4], succ=[]
    =================================
    0x3dc: v3dc(0x0) = CONST 
    0x3df: REVERT v3dc(0x0), v3dc(0x0)

    Begin block 0x3e0
    prev=[0x3d4], succ=[0x848]
    =================================
    0x3e2: v3e2(0xf68a) = CONST 
    0x3e5: v3e5(0x1) = CONST 
    0x3e7: v3e7(0xa0) = CONST 
    0x3e9: v3e9(0x2) = CONST 
    0x3eb: v3eb(0x10000000000000000000000000000000000000000) = EXP v3e9(0x2), v3e7(0xa0)
    0x3ec: v3ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3eb(0x10000000000000000000000000000000000000000), v3e5(0x1)
    0x3ed: v3ed(0x4) = CONST 
    0x3ef: v3ef = CALLDATALOAD v3ed(0x4)
    0x3f0: v3f0 = AND v3ef, v3ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f1: v3f1(0x848) = CONST 
    0x3f4: JUMP v3f1(0x848)

    Begin block 0x848
    prev=[0x3e0], succ=[0xf68a]
    =================================
    0x849: v849(0x1) = CONST 
    0x84b: v84b(0xa0) = CONST 
    0x84d: v84d(0x2) = CONST 
    0x84f: v84f(0x10000000000000000000000000000000000000000) = EXP v84d(0x2), v84b(0xa0)
    0x850: v850(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84f(0x10000000000000000000000000000000000000000), v849(0x1)
    0x851: v851 = AND v850(0xffffffffffffffffffffffffffffffffffffffff), v3f0
    0x852: v852(0x0) = CONST 
    0x856: MSTORE v852(0x0), v851
    0x857: v857(0x1) = CONST 
    0x859: v859(0x20) = CONST 
    0x85b: MSTORE v859(0x20), v857(0x1)
    0x85c: v85c(0x40) = CONST 
    0x85f: v85f = SHA3 v852(0x0), v85c(0x40)
    0x860: v860 = SLOAD v85f
    0x862: JUMP v3e2(0xf68a)

    Begin block 0xf68a
    prev=[0x848], succ=[]
    =================================
    0xf68b: vf68b(0x40) = CONST 
    0xf68e: vf68e = MLOAD vf68b(0x40)
    0xf691: MSTORE vf68e, v860
    0xf692: vf692 = MLOAD vf68b(0x40)
    0xf696: vf696 = SUB vf68e, vf692
    0xf697: vf697(0x20) = CONST 
    0xf699: vf699 = ADD vf697(0x20), vf696
    0xf69b: RETURN vf692, vf699

}

function isFinalized()() public {
    Begin block 0x3f5
    prev=[], succ=[0x3fd, 0x401]
    =================================
    0x3f6: v3f6 = CALLVALUE 
    0x3f8: v3f8 = ISZERO v3f6
    0x3f9: v3f9(0x401) = CONST 
    0x3fc: JUMPI v3f9(0x401), v3f8

    Begin block 0x3fd
    prev=[0x3f5], succ=[]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x400: REVERT v3fd(0x0), v3fd(0x0)

    Begin block 0x401
    prev=[0x3f5], succ=[0x863]
    =================================
    0x403: v403(0xf6bb) = CONST 
    0x406: v406(0x863) = CONST 
    0x409: JUMP v406(0x863)

    Begin block 0x863
    prev=[0x401], succ=[0xf6bb]
    =================================
    0x864: v864(0x5) = CONST 
    0x866: v866 = SLOAD v864(0x5)
    0x867: v867(0xa0) = CONST 
    0x869: v869(0x2) = CONST 
    0x86b: v86b(0x10000000000000000000000000000000000000000) = EXP v869(0x2), v867(0xa0)
    0x86d: v86d = DIV v866, v86b(0x10000000000000000000000000000000000000000)
    0x86e: v86e(0xff) = CONST 
    0x870: v870 = AND v86e(0xff), v86d
    0x872: JUMP v403(0xf6bb)

    Begin block 0xf6bb
    prev=[0x863], succ=[]
    =================================
    0xf6bc: vf6bc(0x40) = CONST 
    0xf6bf: vf6bf = MLOAD vf6bc(0x40)
    0xf6c1: vf6c1 = ISZERO v870
    0xf6c2: vf6c2 = ISZERO vf6c1
    0xf6c4: MSTORE vf6bf, vf6c2
    0xf6c5: vf6c5 = MLOAD vf6bc(0x40)
    0xf6c9: vf6c9 = SUB vf6bf, vf6c5
    0xf6ca: vf6ca(0x20) = CONST 
    0xf6cc: vf6cc = ADD vf6ca(0x20), vf6c9
    0xf6ce: RETURN vf6c5, vf6cc

}

function fundingEndBlock()() public {
    Begin block 0x40a
    prev=[], succ=[0x412, 0x416]
    =================================
    0x40b: v40b = CALLVALUE 
    0x40d: v40d = ISZERO v40b
    0x40e: v40e(0x416) = CONST 
    0x411: JUMPI v40e(0x416), v40d

    Begin block 0x412
    prev=[0x40a], succ=[]
    =================================
    0x412: v412(0x0) = CONST 
    0x415: REVERT v412(0x0), v412(0x0)

    Begin block 0x416
    prev=[0x40a], succ=[0x873]
    =================================
    0x418: v418(0xf6ee) = CONST 
    0x41b: v41b(0x873) = CONST 
    0x41e: JUMP v41b(0x873)

    Begin block 0x873
    prev=[0x416], succ=[0xf6ee]
    =================================
    0x874: v874(0x7) = CONST 
    0x876: v876 = SLOAD v874(0x7)
    0x878: JUMP v418(0xf6ee)

    Begin block 0xf6ee
    prev=[0x873], succ=[]
    =================================
    0xf6ef: vf6ef(0x40) = CONST 
    0xf6f2: vf6f2 = MLOAD vf6ef(0x40)
    0xf6f5: MSTORE vf6f2, v876
    0xf6f6: vf6f6 = MLOAD vf6ef(0x40)
    0xf6fa: vf6fa = SUB vf6f2, vf6f6
    0xf6fb: vf6fb(0x20) = CONST 
    0xf6fd: vf6fd = ADD vf6fb(0x20), vf6fa
    0xf6ff: RETURN vf6f6, vf6fd

}

function symbol()() public {
    Begin block 0x41f
    prev=[], succ=[0x427, 0x42b]
    =================================
    0x420: v420 = CALLVALUE 
    0x422: v422 = ISZERO v420
    0x423: v423(0x42b) = CONST 
    0x426: JUMPI v423(0x42b), v422

    Begin block 0x427
    prev=[0x41f], succ=[]
    =================================
    0x427: v427(0x0) = CONST 
    0x42a: REVERT v427(0x0), v427(0x0)

    Begin block 0x42b
    prev=[0x41f], succ=[0x879]
    =================================
    0x42d: v42d(0xf71f) = CONST 
    0x430: v430(0x879) = CONST 
    0x433: JUMP v430(0x879)

    Begin block 0x879
    prev=[0x42b], succ=[0xf71f]
    =================================
    0x87a: v87a(0x40) = CONST 
    0x87d: v87d = MLOAD v87a(0x40)
    0x880: v880 = ADD v87a(0x40), v87d
    0x883: MSTORE v87a(0x40), v880
    0x884: v884(0x4) = CONST 
    0x887: MSTORE v87d, v884(0x4)
    0x888: v888(0x4c49505300000000000000000000000000000000000000000000000000000000) = CONST 
    0x8a9: v8a9(0x20) = CONST 
    0x8ac: v8ac = ADD v87d, v8a9(0x20)
    0x8ad: MSTORE v8ac, v888(0x4c49505300000000000000000000000000000000000000000000000000000000)
    0x8af: JUMP v42d(0xf71f)

    Begin block 0xf71f
    prev=[0x879], succ=[0x28f0x41f]
    =================================
    0xf720: vf720(0x40) = CONST 
    0xf723: vf723 = MLOAD vf720(0x40)
    0xf724: vf724(0x20) = CONST 
    0xf728: MSTORE vf723, vf724(0x20)
    0xf72a: vf72a = MLOAD v87d
    0xf72d: vf72d = ADD vf723, vf724(0x20)
    0xf72e: MSTORE vf72d, vf72a
    0xf730: vf730 = MLOAD v87d
    0xf737: vf737 = ADD vf723, vf720(0x40)
    0xf73a: vf73a = ADD v87d, vf724(0x20)
    0xf73f: vf73f(0x0) = CONST 
    0x10af4: v10af4(0x28f) = CONST 
    0x10b14: JUMP v10af4(0x28f)

    Begin block 0x28f0x41f
    prev=[0xf71f, 0x2980x41f], succ=[0x2980x41f, 0x2a70x41f]
    =================================
    0x28f0x41f_0x0: v28f41f_0 = PHI vf73f(0x0), v41f2a2
    0x2920x41f: v41f292 = LT v28f41f_0, vf730
    0x2930x41f: v41f293 = ISZERO v41f292
    0x2940x41f: v41f294(0x2a7) = CONST 
    0x2970x41f: JUMPI v41f294(0x2a7), v41f293

    Begin block 0x2980x41f
    prev=[0x28f0x41f], succ=[0x28f0x41f]
    =================================
    0x2980x41f_0x0: v29841f_0 = PHI vf73f(0x0), v41f2a2
    0x29a0x41f: v41f29a = ADD v29841f_0, vf73a
    0x29b0x41f: v41f29b = MLOAD v41f29a
    0x29e0x41f: v41f29e = ADD v29841f_0, vf737
    0x29f0x41f: MSTORE v41f29e, v41f29b
    0x2a00x41f: v41f2a0(0x20) = CONST 
    0x2a20x41f: v41f2a2 = ADD v41f2a0(0x20), v29841f_0
    0x2a30x41f: v41f2a3(0x28f) = CONST 
    0x2a60x41f: JUMP v41f2a3(0x28f)

    Begin block 0x2a70x41f
    prev=[0x28f0x41f], succ=[0x2bb0x41f, 0x2d40x41f]
    =================================
    0x2b00x41f: v41f2b0 = ADD vf730, vf737
    0x2b20x41f: v41f2b2(0x1f) = CONST 
    0x2b40x41f: v41f2b4 = AND v41f2b2(0x1f), vf730
    0x2b60x41f: v41f2b6 = ISZERO v41f2b4
    0x2b70x41f: v41f2b7(0x2d4) = CONST 
    0x2ba0x41f: JUMPI v41f2b7(0x2d4), v41f2b6

    Begin block 0x2bb0x41f
    prev=[0x2a70x41f], succ=[0x2d40x41f]
    =================================
    0x2bd0x41f: v41f2bd = SUB v41f2b0, v41f2b4
    0x2bf0x41f: v41f2bf = MLOAD v41f2bd
    0x2c00x41f: v41f2c0(0x1) = CONST 
    0x2c30x41f: v41f2c3(0x20) = CONST 
    0x2c50x41f: v41f2c5 = SUB v41f2c3(0x20), v41f2b4
    0x2c60x41f: v41f2c6(0x100) = CONST 
    0x2c90x41f: v41f2c9 = EXP v41f2c6(0x100), v41f2c5
    0x2ca0x41f: v41f2ca = SUB v41f2c9, v41f2c0(0x1)
    0x2cb0x41f: v41f2cb = NOT v41f2ca
    0x2cc0x41f: v41f2cc = AND v41f2cb, v41f2bf
    0x2ce0x41f: MSTORE v41f2bd, v41f2cc
    0x2cf0x41f: v41f2cf(0x20) = CONST 
    0x2d10x41f: v41f2d1 = ADD v41f2cf(0x20), v41f2bd
    0x20420x41f: v41f2042(0x2d4) = CONST 
    0x20620x41f: JUMP v41f2042(0x2d4)

    Begin block 0x2d40x41f
    prev=[0x2a70x41f, 0x2bb0x41f], succ=[]
    =================================
    0x2d40x41f_0x1: v2d441f_1 = PHI v41f2d1, v41f2b0
    0x2da0x41f: v41f2da(0x40) = CONST 
    0x2dc0x41f: v41f2dc = MLOAD v41f2da(0x40)
    0x2df0x41f: v41f2df = SUB v2d441f_1, v41f2dc
    0x2e10x41f: RETURN v41f2dc, v41f2df

}

function tokenFundDeposit()() public {
    Begin block 0x434
    prev=[], succ=[0x43c, 0x440]
    =================================
    0x435: v435 = CALLVALUE 
    0x437: v437 = ISZERO v435
    0x438: v438(0x440) = CONST 
    0x43b: JUMPI v438(0x440), v437

    Begin block 0x43c
    prev=[0x434], succ=[]
    =================================
    0x43c: v43c(0x0) = CONST 
    0x43f: REVERT v43c(0x0), v43c(0x0)

    Begin block 0x440
    prev=[0x434], succ=[0x8b0]
    =================================
    0x442: v442(0x10b34) = CONST 
    0x445: v445(0x8b0) = CONST 
    0x448: JUMP v445(0x8b0)

    Begin block 0x8b0
    prev=[0x440], succ=[0x10b34]
    =================================
    0x8b1: v8b1(0x5) = CONST 
    0x8b3: v8b3 = SLOAD v8b1(0x5)
    0x8b4: v8b4(0x1) = CONST 
    0x8b6: v8b6(0xa0) = CONST 
    0x8b8: v8b8(0x2) = CONST 
    0x8ba: v8ba(0x10000000000000000000000000000000000000000) = EXP v8b8(0x2), v8b6(0xa0)
    0x8bb: v8bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ba(0x10000000000000000000000000000000000000000), v8b4(0x1)
    0x8bc: v8bc = AND v8bb(0xffffffffffffffffffffffffffffffffffffffff), v8b3
    0x8be: JUMP v442(0x10b34)

    Begin block 0x10b34
    prev=[0x8b0], succ=[]
    =================================
    0x10b35: v10b35(0x40) = CONST 
    0x10b38: v10b38 = MLOAD v10b35(0x40)
    0x10b39: v10b39(0x1) = CONST 
    0x10b3b: v10b3b(0xa0) = CONST 
    0x10b3d: v10b3d(0x2) = CONST 
    0x10b3f: v10b3f(0x10000000000000000000000000000000000000000) = EXP v10b3d(0x2), v10b3b(0xa0)
    0x10b40: v10b40(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10b3f(0x10000000000000000000000000000000000000000), v10b39(0x1)
    0x10b43: v10b43 = AND v8bc, v10b40(0xffffffffffffffffffffffffffffffffffffffff)
    0x10b45: MSTORE v10b38, v10b43
    0x10b46: v10b46 = MLOAD v10b35(0x40)
    0x10b4a: v10b4a = SUB v10b38, v10b46
    0x10b4b: v10b4b(0x20) = CONST 
    0x10b4d: v10b4d = ADD v10b4b(0x20), v10b4a
    0x10b4f: RETURN v10b46, v10b4d

}

function ethFundDeposit()() public {
    Begin block 0x465
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x466: v466 = CALLVALUE 
    0x468: v468 = ISZERO v466
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x465], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x465], succ=[0x8bf]
    =================================
    0x473: v473(0x10b6f) = CONST 
    0x476: v476(0x8bf) = CONST 
    0x479: JUMP v476(0x8bf)

    Begin block 0x8bf
    prev=[0x471], succ=[0x10b6f]
    =================================
    0x8c0: v8c0(0x4) = CONST 
    0x8c2: v8c2 = SLOAD v8c0(0x4)
    0x8c3: v8c3(0x1) = CONST 
    0x8c5: v8c5(0xa0) = CONST 
    0x8c7: v8c7(0x2) = CONST 
    0x8c9: v8c9(0x10000000000000000000000000000000000000000) = EXP v8c7(0x2), v8c5(0xa0)
    0x8ca: v8ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c9(0x10000000000000000000000000000000000000000), v8c3(0x1)
    0x8cb: v8cb = AND v8ca(0xffffffffffffffffffffffffffffffffffffffff), v8c2
    0x8cd: JUMP v473(0x10b6f)

    Begin block 0x10b6f
    prev=[0x8bf], succ=[]
    =================================
    0x10b70: v10b70(0x40) = CONST 
    0x10b73: v10b73 = MLOAD v10b70(0x40)
    0x10b74: v10b74(0x1) = CONST 
    0x10b76: v10b76(0xa0) = CONST 
    0x10b78: v10b78(0x2) = CONST 
    0x10b7a: v10b7a(0x10000000000000000000000000000000000000000) = EXP v10b78(0x2), v10b76(0xa0)
    0x10b7b: v10b7b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10b7a(0x10000000000000000000000000000000000000000), v10b74(0x1)
    0x10b7e: v10b7e = AND v8cb, v10b7b(0xffffffffffffffffffffffffffffffffffffffff)
    0x10b80: MSTORE v10b73, v10b7e
    0x10b81: v10b81 = MLOAD v10b70(0x40)
    0x10b85: v10b85 = SUB v10b73, v10b81
    0x10b86: v10b86(0x20) = CONST 
    0x10b88: v10b88 = ADD v10b86(0x20), v10b85
    0x10b8a: RETURN v10b81, v10b88

}

function transfer(address,uint256)() public {
    Begin block 0x47a
    prev=[], succ=[0x482, 0x486]
    =================================
    0x47b: v47b = CALLVALUE 
    0x47d: v47d = ISZERO v47b
    0x47e: v47e(0x486) = CONST 
    0x481: JUMPI v47e(0x486), v47d

    Begin block 0x482
    prev=[0x47a], succ=[]
    =================================
    0x482: v482(0x0) = CONST 
    0x485: REVERT v482(0x0), v482(0x0)

    Begin block 0x486
    prev=[0x47a], succ=[0x10baa]
    =================================
    0x488: v488(0x10baa) = CONST 
    0x48b: v48b(0x1) = CONST 
    0x48d: v48d(0xa0) = CONST 
    0x48f: v48f(0x2) = CONST 
    0x491: v491(0x10000000000000000000000000000000000000000) = EXP v48f(0x2), v48d(0xa0)
    0x492: v492(0xffffffffffffffffffffffffffffffffffffffff) = SUB v491(0x10000000000000000000000000000000000000000), v48b(0x1)
    0x493: v493(0x4) = CONST 
    0x495: v495 = CALLDATALOAD v493(0x4)
    0x496: v496 = AND v495, v492(0xffffffffffffffffffffffffffffffffffffffff)
    0x497: v497(0x24) = CONST 
    0x499: v499 = CALLDATALOAD v497(0x24)
    0x49a: v49a(0x8ce) = CONST 
    0x49d: v49d_0 = CALLPRIVATE v49a(0x8ce), v499, v496, v488(0x10baa)

    Begin block 0x10baa
    prev=[0x486], succ=[]
    =================================
    0x10bab: v10bab(0x40) = CONST 
    0x10bae: v10bae = MLOAD v10bab(0x40)
    0x10bb0: v10bb0 = ISZERO v49d_0
    0x10bb1: v10bb1 = ISZERO v10bb0
    0x10bb3: MSTORE v10bae, v10bb1
    0x10bb4: v10bb4 = MLOAD v10bab(0x40)
    0x10bb8: v10bb8 = SUB v10bae, v10bb4
    0x10bb9: v10bb9(0x20) = CONST 
    0x10bbb: v10bbb = ADD v10bb9(0x20), v10bb8
    0x10bbd: RETURN v10bb4, v10bbb

}

function updateParams(uint256,uint256,uint256,uint256)() public {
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
    prev=[0x49e], succ=[0x967]
    =================================
    0x4ac: v4ac(0x10bdd) = CONST 
    0x4af: v4af(0x4) = CONST 
    0x4b1: v4b1 = CALLDATALOAD v4af(0x4)
    0x4b2: v4b2(0x24) = CONST 
    0x4b4: v4b4 = CALLDATALOAD v4b2(0x24)
    0x4b5: v4b5(0x44) = CONST 
    0x4b7: v4b7 = CALLDATALOAD v4b5(0x44)
    0x4b8: v4b8(0x64) = CONST 
    0x4ba: v4ba = CALLDATALOAD v4b8(0x64)
    0x4bb: v4bb(0x967) = CONST 
    0x4be: JUMP v4bb(0x967)

    Begin block 0x967
    prev=[0x4aa], succ=[0x971, 0x972]
    =================================
    0x968: v968(0x6) = CONST 
    0x96a: v96a = SLOAD v968(0x6)
    0x96b: v96b = NUMBER 
    0x96c: v96c = LT v96b, v96a
    0x96d: v96d(0x972) = CONST 
    0x970: JUMPI v96d(0x972), v96c

    Begin block 0x971
    prev=[0x967], succ=[]
    =================================
    0x971: THROW 

    Begin block 0x972
    prev=[0x967], succ=[0x985, 0x986]
    =================================
    0x973: v973(0x5) = CONST 
    0x975: v975 = SLOAD v973(0x5)
    0x976: v976(0xa0) = CONST 
    0x978: v978(0x2) = CONST 
    0x97a: v97a(0x10000000000000000000000000000000000000000) = EXP v978(0x2), v976(0xa0)
    0x97c: v97c = DIV v975, v97a(0x10000000000000000000000000000000000000000)
    0x97d: v97d(0xff) = CONST 
    0x97f: v97f = AND v97d(0xff), v97c
    0x980: v980 = ISZERO v97f
    0x981: v981(0x986) = CONST 
    0x984: JUMPI v981(0x986), v980

    Begin block 0x985
    prev=[0x972], succ=[]
    =================================
    0x985: THROW 

    Begin block 0x986
    prev=[0x972], succ=[0x10bdd]
    =================================
    0x987: v987(0x9) = CONST 
    0x98c: SSTORE v987(0x9), v4b1
    0x98d: v98d(0xa) = CONST 
    0x992: SSTORE v98d(0xa), v4b4
    0x993: v993(0x6) = CONST 
    0x995: SSTORE v993(0x6), v4b7
    0x996: v996(0x7) = CONST 
    0x998: SSTORE v996(0x7), v4ba
    0x999: JUMP v4ac(0x10bdd)

    Begin block 0x10bdd
    prev=[0x986], succ=[]
    =================================
    0x10bde: STOP 

}

function createTokens()() public {
    Begin block 0x4bf
    prev=[], succ=[0x99a]
    =================================
    0x4c0: v4c0(0x10bfe) = CONST 
    0x4c3: v4c3(0x99a) = CONST 
    0x4c6: JUMP v4c3(0x99a)

    Begin block 0x99a
    prev=[0x4bf], succ=[0x9b0, 0x9b4]
    =================================
    0x99b: v99b(0x5) = CONST 
    0x99d: v99d = SLOAD v99b(0x5)
    0x99e: v99e(0x0) = CONST 
    0x9a1: v9a1(0xa0) = CONST 
    0x9a3: v9a3(0x2) = CONST 
    0x9a5: v9a5(0x10000000000000000000000000000000000000000) = EXP v9a3(0x2), v9a1(0xa0)
    0x9a7: v9a7 = DIV v99d, v9a5(0x10000000000000000000000000000000000000000)
    0x9a8: v9a8(0xff) = CONST 
    0x9aa: v9aa = AND v9a8(0xff), v9a7
    0x9ab: v9ab = ISZERO v9aa
    0x9ac: v9ac(0x9b4) = CONST 
    0x9af: JUMPI v9ac(0x9b4), v9ab

    Begin block 0x9b0
    prev=[0x99a], succ=[]
    =================================
    0x9b0: v9b0(0x0) = CONST 
    0x9b3: REVERT v9b0(0x0), v9b0(0x0)

    Begin block 0x9b4
    prev=[0x99a], succ=[0x9bf, 0x9c3]
    =================================
    0x9b5: v9b5(0x6) = CONST 
    0x9b7: v9b7 = SLOAD v9b5(0x6)
    0x9b8: v9b8 = NUMBER 
    0x9b9: v9b9 = LT v9b8, v9b7
    0x9ba: v9ba = ISZERO v9b9
    0x9bb: v9bb(0x9c3) = CONST 
    0x9be: JUMPI v9bb(0x9c3), v9ba

    Begin block 0x9bf
    prev=[0x9b4], succ=[]
    =================================
    0x9bf: v9bf(0x0) = CONST 
    0x9c2: REVERT v9bf(0x0), v9bf(0x0)

    Begin block 0x9c3
    prev=[0x9b4], succ=[0x9cd, 0x9d1]
    =================================
    0x9c4: v9c4(0x7) = CONST 
    0x9c6: v9c6 = SLOAD v9c4(0x7)
    0x9c7: v9c7 = NUMBER 
    0x9c8: v9c8 = LT v9c7, v9c6
    0x9c9: v9c9(0x9d1) = CONST 
    0x9cc: JUMPI v9c9(0x9d1), v9c8

    Begin block 0x9cd
    prev=[0x9c3], succ=[]
    =================================
    0x9cd: v9cd(0x0) = CONST 
    0x9d0: REVERT v9cd(0x0), v9cd(0x0)

    Begin block 0x9d1
    prev=[0x9c3], succ=[0x9da, 0x9de]
    =================================
    0x9d2: v9d2(0x0) = CONST 
    0x9d4: v9d4 = CALLVALUE 
    0x9d5: v9d5 = GT v9d4, v9d2(0x0)
    0x9d6: v9d6(0x9de) = CONST 
    0x9d9: JUMPI v9d6(0x9de), v9d5

    Begin block 0x9da
    prev=[0x9d1], succ=[]
    =================================
    0x9da: v9da(0x0) = CONST 
    0x9dd: REVERT v9da(0x0), v9da(0x0)

    Begin block 0x9de
    prev=[0x9d1], succ=[0x9ea]
    =================================
    0x9df: v9df(0x9ea) = CONST 
    0x9e2: v9e2 = CALLVALUE 
    0x9e3: v9e3(0x9) = CONST 
    0x9e5: v9e5 = SLOAD v9e3(0x9)
    0x9e6: v9e6(0x52d) = CONST 
    0x9e9: v9e9_0 = CALLPRIVATE v9e6(0x52d), v9e5, v9e2, v9df(0x9ea)

    Begin block 0x9ea
    prev=[0x9de], succ=[0x9f8]
    =================================
    0x9ed: v9ed(0x9f8) = CONST 
    0x9f0: v9f0(0x8) = CONST 
    0x9f2: v9f2 = SLOAD v9f0(0x8)
    0x9f4: v9f4(0x558) = CONST 
    0x9f7: v9f7_0 = CALLPRIVATE v9f4(0x558), v9e9_0, v9f2, v9ed(0x9f8)

    Begin block 0x9f8
    prev=[0x9ea], succ=[0xa07, 0xa0b]
    =================================
    0x9f9: v9f9(0x8) = CONST 
    0x9fd: SSTORE v9f9(0x8), v9f7_0
    0x9fe: v9fe(0xa) = CONST 
    0xa00: va00 = SLOAD v9fe(0xa)
    0xa01: va01 = LT va00, v9f7_0
    0xa02: va02 = ISZERO va01
    0xa03: va03(0xa0b) = CONST 
    0xa06: JUMPI va03(0xa0b), va02

    Begin block 0xa07
    prev=[0x9f8], succ=[]
    =================================
    0xa07: va07(0x0) = CONST 
    0xa0a: REVERT va07(0x0), va07(0x0)

    Begin block 0xa0b
    prev=[0x9f8], succ=[0xa25]
    =================================
    0xa0c: va0c = CALLER 
    0xa0d: va0d(0x0) = CONST 
    0xa11: MSTORE va0d(0x0), va0c
    0xa12: va12(0x1) = CONST 
    0xa14: va14(0x20) = CONST 
    0xa16: MSTORE va14(0x20), va12(0x1)
    0xa17: va17(0x40) = CONST 
    0xa1a: va1a = SHA3 va0d(0x0), va17(0x40)
    0xa1b: va1b = SLOAD va1a
    0xa1c: va1c(0xa25) = CONST 
    0xa21: va21(0x558) = CONST 
    0xa24: va24_0 = CALLPRIVATE va21(0x558), v9e9_0, va1b, va1c(0xa25)

    Begin block 0xa25
    prev=[0xa0b], succ=[0xa53]
    =================================
    0xa26: va26 = CALLER 
    0xa27: va27(0x0) = CONST 
    0xa2b: MSTORE va27(0x0), va26
    0xa2c: va2c(0x1) = CONST 
    0xa2e: va2e(0x20) = CONST 
    0xa30: MSTORE va2e(0x20), va2c(0x1)
    0xa31: va31(0x40) = CONST 
    0xa35: va35 = SHA3 va27(0x0), va31(0x40)
    0xa39: SSTORE va35, va24_0
    0xa3a: va3a(0x5) = CONST 
    0xa3c: va3c = SLOAD va3a(0x5)
    0xa3d: va3d(0x1) = CONST 
    0xa3f: va3f(0xa0) = CONST 
    0xa41: va41(0x2) = CONST 
    0xa43: va43(0x10000000000000000000000000000000000000000) = EXP va41(0x2), va3f(0xa0)
    0xa44: va44(0xffffffffffffffffffffffffffffffffffffffff) = SUB va43(0x10000000000000000000000000000000000000000), va3d(0x1)
    0xa45: va45 = AND va44(0xffffffffffffffffffffffffffffffffffffffff), va3c
    0xa47: MSTORE va27(0x0), va45
    0xa48: va48 = SHA3 va27(0x0), va31(0x40)
    0xa49: va49 = SLOAD va48
    0xa4a: va4a(0xa53) = CONST 
    0xa4f: va4f(0x572) = CONST 
    0xa52: va52_0 = CALLPRIVATE va4f(0x572), v9e9_0, va49, va4a(0xa53)

    Begin block 0xa53
    prev=[0xa25], succ=[0x10bfe]
    =================================
    0xa54: va54(0x5) = CONST 
    0xa56: va56 = SLOAD va54(0x5)
    0xa57: va57(0x1) = CONST 
    0xa59: va59(0xa0) = CONST 
    0xa5b: va5b(0x2) = CONST 
    0xa5d: va5d(0x10000000000000000000000000000000000000000) = EXP va5b(0x2), va59(0xa0)
    0xa5e: va5e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5d(0x10000000000000000000000000000000000000000), va57(0x1)
    0xa5f: va5f = AND va5e(0xffffffffffffffffffffffffffffffffffffffff), va56
    0xa60: va60(0x0) = CONST 
    0xa64: MSTORE va60(0x0), va5f
    0xa65: va65(0x1) = CONST 
    0xa67: va67(0x20) = CONST 
    0xa6b: MSTORE va67(0x20), va65(0x1)
    0xa6c: va6c(0x40) = CONST 
    0xa71: va71 = SHA3 va60(0x0), va6c(0x40)
    0xa75: SSTORE va71, va52_0
    0xa77: va77 = MLOAD va6c(0x40)
    0xa7a: MSTORE va77, v9e9_0
    0xa7c: va7c = MLOAD va6c(0x40)
    0xa7d: va7d = CALLER 
    0xa7f: va7f(0xc6beeccc5283af4960d692dfbf1c08ab417451793ee98abc1aba007785d4e3a2) = CONST 
    0xaa3: vaa3 = SUB va77, va7c
    0xaa4: vaa4 = ADD vaa3, va67(0x20)
    0xaa6: LOG2 va7c, vaa4, va7f(0xc6beeccc5283af4960d692dfbf1c08ab417451793ee98abc1aba007785d4e3a2), va7d
    0xaa8: JUMP v4c0(0x10bfe)

    Begin block 0x10bfe
    prev=[0xa53], succ=[]
    =================================
    0x10bff: STOP 

}

function crowdsaleSupply()() public {
    Begin block 0x4c7
    prev=[], succ=[0x4cf, 0x4d3]
    =================================
    0x4c8: v4c8 = CALLVALUE 
    0x4ca: v4ca = ISZERO v4c8
    0x4cb: v4cb(0x4d3) = CONST 
    0x4ce: JUMPI v4cb(0x4d3), v4ca

    Begin block 0x4cf
    prev=[0x4c7], succ=[]
    =================================
    0x4cf: v4cf(0x0) = CONST 
    0x4d2: REVERT v4cf(0x0), v4cf(0x0)

    Begin block 0x4d3
    prev=[0x4c7], succ=[0xaa9]
    =================================
    0x4d5: v4d5(0x10c1f) = CONST 
    0x4d8: v4d8(0xaa9) = CONST 
    0x4db: JUMP v4d8(0xaa9)

    Begin block 0xaa9
    prev=[0x4d3], succ=[0x10c1f]
    =================================
    0xaaa: vaaa(0x8) = CONST 
    0xaac: vaac = SLOAD vaaa(0x8)
    0xaae: JUMP v4d5(0x10c1f)

    Begin block 0x10c1f
    prev=[0xaa9], succ=[]
    =================================
    0x10c20: v10c20(0x40) = CONST 
    0x10c23: v10c23 = MLOAD v10c20(0x40)
    0x10c26: MSTORE v10c23, vaac
    0x10c27: v10c27 = MLOAD v10c20(0x40)
    0x10c2b: v10c2b = SUB v10c23, v10c27
    0x10c2c: v10c2c(0x20) = CONST 
    0x10c2e: v10c2e = ADD v10c2c(0x20), v10c2b
    0x10c30: RETURN v10c27, v10c2e

}

function fundingStartBlock()() public {
    Begin block 0x4dc
    prev=[], succ=[0x4e4, 0x4e8]
    =================================
    0x4dd: v4dd = CALLVALUE 
    0x4df: v4df = ISZERO v4dd
    0x4e0: v4e0(0x4e8) = CONST 
    0x4e3: JUMPI v4e0(0x4e8), v4df

    Begin block 0x4e4
    prev=[0x4dc], succ=[]
    =================================
    0x4e4: v4e4(0x0) = CONST 
    0x4e7: REVERT v4e4(0x0), v4e4(0x0)

    Begin block 0x4e8
    prev=[0x4dc], succ=[0xaaf]
    =================================
    0x4ea: v4ea(0x10c50) = CONST 
    0x4ed: v4ed(0xaaf) = CONST 
    0x4f0: JUMP v4ed(0xaaf)

    Begin block 0xaaf
    prev=[0x4e8], succ=[0x10c50]
    =================================
    0xab0: vab0(0x6) = CONST 
    0xab2: vab2 = SLOAD vab0(0x6)
    0xab4: JUMP v4ea(0x10c50)

    Begin block 0x10c50
    prev=[0xaaf], succ=[]
    =================================
    0x10c51: v10c51(0x40) = CONST 
    0x10c54: v10c54 = MLOAD v10c51(0x40)
    0x10c57: MSTORE v10c54, vab2
    0x10c58: v10c58 = MLOAD v10c51(0x40)
    0x10c5c: v10c5c = SUB v10c54, v10c58
    0x10c5d: v10c5d(0x20) = CONST 
    0x10c5f: v10c5f = ADD v10c5d(0x20), v10c5c
    0x10c61: RETURN v10c58, v10c5f

}

function tokenCrowdsaleCap()() public {
    Begin block 0x4f1
    prev=[], succ=[0x4f9, 0x4fd]
    =================================
    0x4f2: v4f2 = CALLVALUE 
    0x4f4: v4f4 = ISZERO v4f2
    0x4f5: v4f5(0x4fd) = CONST 
    0x4f8: JUMPI v4f5(0x4fd), v4f4

    Begin block 0x4f9
    prev=[0x4f1], succ=[]
    =================================
    0x4f9: v4f9(0x0) = CONST 
    0x4fc: REVERT v4f9(0x0), v4f9(0x0)

    Begin block 0x4fd
    prev=[0x4f1], succ=[0xab5]
    =================================
    0x4ff: v4ff(0x10c81) = CONST 
    0x502: v502(0xab5) = CONST 
    0x505: JUMP v502(0xab5)

    Begin block 0xab5
    prev=[0x4fd], succ=[0x10c81]
    =================================
    0xab6: vab6(0xa) = CONST 
    0xab8: vab8 = SLOAD vab6(0xa)
    0xaba: JUMP v4ff(0x10c81)

    Begin block 0x10c81
    prev=[0xab5], succ=[]
    =================================
    0x10c82: v10c82(0x40) = CONST 
    0x10c85: v10c85 = MLOAD v10c82(0x40)
    0x10c88: MSTORE v10c85, vab8
    0x10c89: v10c89 = MLOAD v10c82(0x40)
    0x10c8d: v10c8d = SUB v10c85, v10c89
    0x10c8e: v10c8e(0x20) = CONST 
    0x10c90: v10c90 = ADD v10c8e(0x20), v10c8d
    0x10c92: RETURN v10c89, v10c90

}

function allowance(address,address)() public {
    Begin block 0x506
    prev=[], succ=[0x50e, 0x512]
    =================================
    0x507: v507 = CALLVALUE 
    0x509: v509 = ISZERO v507
    0x50a: v50a(0x512) = CONST 
    0x50d: JUMPI v50a(0x512), v509

    Begin block 0x50e
    prev=[0x506], succ=[]
    =================================
    0x50e: v50e(0x0) = CONST 
    0x511: REVERT v50e(0x0), v50e(0x0)

    Begin block 0x512
    prev=[0x506], succ=[0xabb]
    =================================
    0x514: v514(0x10cb2) = CONST 
    0x517: v517(0x1) = CONST 
    0x519: v519(0xa0) = CONST 
    0x51b: v51b(0x2) = CONST 
    0x51d: v51d(0x10000000000000000000000000000000000000000) = EXP v51b(0x2), v519(0xa0)
    0x51e: v51e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51d(0x10000000000000000000000000000000000000000), v517(0x1)
    0x51f: v51f(0x4) = CONST 
    0x521: v521 = CALLDATALOAD v51f(0x4)
    0x523: v523 = AND v51e(0xffffffffffffffffffffffffffffffffffffffff), v521
    0x525: v525(0x24) = CONST 
    0x527: v527 = CALLDATALOAD v525(0x24)
    0x528: v528 = AND v527, v51e(0xffffffffffffffffffffffffffffffffffffffff)
    0x529: v529(0xabb) = CONST 
    0x52c: JUMP v529(0xabb)

    Begin block 0xabb
    prev=[0x512], succ=[0x10cb2]
    =================================
    0xabc: vabc(0x1) = CONST 
    0xabe: vabe(0xa0) = CONST 
    0xac0: vac0(0x2) = CONST 
    0xac2: vac2(0x10000000000000000000000000000000000000000) = EXP vac0(0x2), vabe(0xa0)
    0xac3: vac3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vac2(0x10000000000000000000000000000000000000000), vabc(0x1)
    0xac6: vac6 = AND vac3(0xffffffffffffffffffffffffffffffffffffffff), v523
    0xac7: vac7(0x0) = CONST 
    0xacb: MSTORE vac7(0x0), vac6
    0xacc: vacc(0x2) = CONST 
    0xace: vace(0x20) = CONST 
    0xad2: MSTORE vace(0x20), vacc(0x2)
    0xad3: vad3(0x40) = CONST 
    0xad7: vad7 = SHA3 vac7(0x0), vad3(0x40)
    0xadb: vadb = AND vac3(0xffffffffffffffffffffffffffffffffffffffff), v528
    0xadd: MSTORE vac7(0x0), vadb
    0xae1: MSTORE vace(0x20), vad7
    0xae2: vae2 = SHA3 vac7(0x0), vad3(0x40)
    0xae3: vae3 = SLOAD vae2
    0xae5: JUMP v514(0x10cb2)

    Begin block 0x10cb2
    prev=[0xabb], succ=[]
    =================================
    0x10cb3: v10cb3(0x40) = CONST 
    0x10cb6: v10cb6 = MLOAD v10cb3(0x40)
    0x10cb9: MSTORE v10cb6, vae3
    0x10cba: v10cba = MLOAD v10cb3(0x40)
    0x10cbe: v10cbe = SUB v10cb6, v10cba
    0x10cbf: v10cbf(0x20) = CONST 
    0x10cc1: v10cc1 = ADD v10cbf(0x20), v10cbe
    0x10cc3: RETURN v10cba, v10cc1

}

function 0x52d(v52darg0, v52darg1, v52darg2) private {
    Begin block 0x52d
    prev=[], succ=[0x53a, 0x5490x52d]
    =================================
    0x52e: v52e(0x0) = CONST 
    0x532: v532 = MUL v52darg0, v52darg1
    0x534: v534 = ISZERO v52darg1
    0x536: v536(0x549) = CONST 
    0x539: JUMPI v536(0x549), v534

    Begin block 0x53a
    prev=[0x52d], succ=[0x545, 0x546]
    =================================
    0x53f: v53f = ISZERO v52darg1
    0x540: v540 = ISZERO v53f
    0x541: v541(0x546) = CONST 
    0x544: JUMPI v541(0x546), v540

    Begin block 0x545
    prev=[0x53a], succ=[]
    =================================
    0x545: THROW 

    Begin block 0x546
    prev=[0x53a], succ=[0x5490x52d]
    =================================
    0x547: v547 = DIV v532, v52darg1
    0x548: v548 = EQ v547, v52darg0
    0x2a42: v2a42(0x549) = CONST 
    0x2a62: JUMP v2a42(0x549)

    Begin block 0x5490x52d
    prev=[0x52d, 0x546], succ=[0x5500x52d, 0x10ce30x52d]
    =================================
    0x5490x52d_0x0: v54952d_0 = PHI v534, v548
    0x54a0x52d: v52d54a = ISZERO v54952d_0
    0x54b0x52d: v52d54b = ISZERO v52d54a
    0x54c0x52d: v52d54c(0x10ce3) = CONST 
    0x54f0x52d: JUMPI v52d54c(0x10ce3), v52d54b

    Begin block 0x5500x52d
    prev=[0x5490x52d], succ=[]
    =================================
    0x5500x52d: THROW 

    Begin block 0x10ce30x52d
    prev=[0x5490x52d], succ=[]
    =================================
    0x10ce90x52d: RETURNPRIVATE v52darg2, v532

}

function 0x558(v558arg0, v558arg1, v558arg2) private {
    Begin block 0x558
    prev=[], succ=[0x568, 0x5490x558]
    =================================
    0x559: v559(0x0) = CONST 
    0x55d: v55d = ADD v558arg0, v558arg1
    0x560: v560 = LT v55d, v558arg1
    0x562: v562 = ISZERO v560
    0x564: v564(0x549) = CONST 
    0x567: JUMPI v564(0x549), v560

    Begin block 0x568
    prev=[0x558], succ=[0x571, 0x10d09]
    =================================
    0x56b: v56b = LT v55d, v558arg0
    0x56c: v56c = ISZERO v56b
    0x56d: v56d(0x10d09) = CONST 
    0x570: JUMPI v56d(0x10d09), v56c

    Begin block 0x571
    prev=[0x568], succ=[]
    =================================
    0x571: THROW 

    Begin block 0x10d09
    prev=[0x568], succ=[]
    =================================
    0x10d0f: RETURNPRIVATE v558arg2, v55d

    Begin block 0x5490x558
    prev=[0x558], succ=[0x5500x558, 0x10ce30x558]
    =================================
    0x54a0x558: v55854a = ISZERO v562
    0x54b0x558: v55854b = ISZERO v55854a
    0x54c0x558: v55854c(0x10ce3) = CONST 
    0x54f0x558: JUMPI v55854c(0x10ce3), v55854b

    Begin block 0x5500x558
    prev=[0x5490x558], succ=[]
    =================================
    0x5500x558: THROW 

    Begin block 0x10ce30x558
    prev=[0x5490x558], succ=[]
    =================================
    0x10ce90x558: RETURNPRIVATE v558arg2, v55d

}

function 0x572(v572arg0, v572arg1, v572arg2) private {
    Begin block 0x572
    prev=[], succ=[0x57d, 0x57e]
    =================================
    0x573: v573(0x0) = CONST 
    0x577: v577 = GT v572arg0, v572arg1
    0x578: v578 = ISZERO v577
    0x579: v579(0x57e) = CONST 
    0x57c: JUMPI v579(0x57e), v578

    Begin block 0x57d
    prev=[0x572], succ=[]
    =================================
    0x57d: THROW 

    Begin block 0x57e
    prev=[0x572], succ=[0x10ded]
    =================================
    0x582: v582 = SUB v572arg1, v572arg0
    0x3442: v3442(0x10ded) = CONST 
    0x3462: JUMP v3442(0x10ded)

    Begin block 0x10ded
    prev=[0x57e], succ=[]
    =================================
    0x10df2: RETURNPRIVATE v572arg2, v582

}

function 0x589(v589arg0, v589arg1) private {
    Begin block 0x589
    prev=[], succ=[0x59c, 0x59d]
    =================================
    0x58a: v58a(0x5) = CONST 
    0x58c: v58c = SLOAD v58a(0x5)
    0x58d: v58d(0xa0) = CONST 
    0x58f: v58f(0x2) = CONST 
    0x591: v591(0x10000000000000000000000000000000000000000) = EXP v58f(0x2), v58d(0xa0)
    0x593: v593 = DIV v58c, v591(0x10000000000000000000000000000000000000000)
    0x594: v594(0xff) = CONST 
    0x596: v596 = AND v594(0xff), v593
    0x597: v597 = ISZERO v596
    0x598: v598(0x59d) = CONST 
    0x59b: JUMPI v598(0x59d), v597

    Begin block 0x59c
    prev=[0x589], succ=[]
    =================================
    0x59c: THROW 

    Begin block 0x59d
    prev=[0x589], succ=[0x5ca, 0x5ce]
    =================================
    0x59e: v59e(0x5) = CONST 
    0x5a1: v5a1 = SLOAD v59e(0x5)
    0x5a2: v5a2(0xff0000000000000000000000000000000000000000) = CONST 
    0x5b8: v5b8(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v5a2(0xff0000000000000000000000000000000000000000)
    0x5b9: v5b9 = AND v5b8(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v5a1
    0x5ba: v5ba(0xa0) = CONST 
    0x5bc: v5bc(0x2) = CONST 
    0x5be: v5be(0x10000000000000000000000000000000000000000) = EXP v5bc(0x2), v5ba(0xa0)
    0x5bf: v5bf = OR v5be(0x10000000000000000000000000000000000000000), v5b9
    0x5c1: SSTORE v59e(0x5), v5bf
    0x5c2: v5c2 = ADDRESS 
    0x5c3: v5c3 = BALANCE v5c2
    0x5c5: v5c5 = LT v589arg0, v5c3
    0x5c6: v5c6(0x5ce) = CONST 
    0x5c9: JUMPI v5c6(0x5ce), v5c5

    Begin block 0x5ca
    prev=[0x59d], succ=[]
    =================================
    0x5ca: v5ca(0x0) = CONST 
    0x5cd: REVERT v5ca(0x0), v5ca(0x0)

    Begin block 0x5ce
    prev=[0x59d], succ=[0x5ff, 0x608]
    =================================
    0x5cf: v5cf(0x4) = CONST 
    0x5d1: v5d1 = SLOAD v5cf(0x4)
    0x5d2: v5d2(0x40) = CONST 
    0x5d4: v5d4 = MLOAD v5d2(0x40)
    0x5d5: v5d5(0x1) = CONST 
    0x5d7: v5d7(0xa0) = CONST 
    0x5d9: v5d9(0x2) = CONST 
    0x5db: v5db(0x10000000000000000000000000000000000000000) = EXP v5d9(0x2), v5d7(0xa0)
    0x5dc: v5dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5db(0x10000000000000000000000000000000000000000), v5d5(0x1)
    0x5df: v5df = AND v5d1, v5dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e2: v5e2 = ISZERO v589arg0
    0x5e3: v5e3(0x8fc) = CONST 
    0x5e6: v5e6 = MUL v5e3(0x8fc), v5e2
    0x5ea: v5ea(0x0) = CONST 
    0x5f2: v5f2 = CALL v5e6, v5df, v589arg0, v5d4, v5ea(0x0), v5d4, v5ea(0x0)
    0x5f8: v5f8 = ISZERO v5f2
    0x5fa: v5fa = ISZERO v5f8
    0x5fb: v5fb(0x608) = CONST 
    0x5fe: JUMPI v5fb(0x608), v5fa

    Begin block 0x5ff
    prev=[0x5ce], succ=[]
    =================================
    0x5ff: v5ff = RETURNDATASIZE 
    0x600: v600(0x0) = CONST 
    0x603: RETURNDATACOPY v600(0x0), v600(0x0), v5ff
    0x604: v604 = RETURNDATASIZE 
    0x605: v605(0x0) = CONST 
    0x607: REVERT v605(0x0), v604

    Begin block 0x608
    prev=[0x5ce], succ=[]
    =================================
    0x60b: RETURNPRIVATE v589arg1

}

function 0x6af(v6afarg0, v6afarg1, v6afarg2, v6afarg3) private {
    Begin block 0x6af
    prev=[], succ=[0x6d2, 0x6fa]
    =================================
    0x6b0: v6b0(0x1) = CONST 
    0x6b2: v6b2(0xa0) = CONST 
    0x6b4: v6b4(0x2) = CONST 
    0x6b6: v6b6(0x10000000000000000000000000000000000000000) = EXP v6b4(0x2), v6b2(0xa0)
    0x6b7: v6b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b6(0x10000000000000000000000000000000000000000), v6b0(0x1)
    0x6b9: v6b9 = AND v6afarg2, v6b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ba: v6ba(0x0) = CONST 
    0x6be: MSTORE v6ba(0x0), v6b9
    0x6bf: v6bf(0x1) = CONST 
    0x6c1: v6c1(0x20) = CONST 
    0x6c3: MSTORE v6c1(0x20), v6bf(0x1)
    0x6c4: v6c4(0x40) = CONST 
    0x6c7: v6c7 = SHA3 v6ba(0x0), v6c4(0x40)
    0x6c8: v6c8 = SLOAD v6c7
    0x6ca: v6ca = GT v6afarg0, v6c8
    0x6cc: v6cc = ISZERO v6ca
    0x6ce: v6ce(0x6fa) = CONST 
    0x6d1: JUMPI v6ce(0x6fa), v6ca

    Begin block 0x6d2
    prev=[0x6af], succ=[0x6fa]
    =================================
    0x6d3: v6d3(0x1) = CONST 
    0x6d5: v6d5(0xa0) = CONST 
    0x6d7: v6d7(0x2) = CONST 
    0x6d9: v6d9(0x10000000000000000000000000000000000000000) = EXP v6d7(0x2), v6d5(0xa0)
    0x6da: v6da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d9(0x10000000000000000000000000000000000000000), v6d3(0x1)
    0x6dc: v6dc = AND v6afarg2, v6da(0xffffffffffffffffffffffffffffffffffffffff)
    0x6dd: v6dd(0x0) = CONST 
    0x6e1: MSTORE v6dd(0x0), v6dc
    0x6e2: v6e2(0x2) = CONST 
    0x6e4: v6e4(0x20) = CONST 
    0x6e8: MSTORE v6e4(0x20), v6e2(0x2)
    0x6e9: v6e9(0x40) = CONST 
    0x6ed: v6ed = SHA3 v6dd(0x0), v6e9(0x40)
    0x6ee: v6ee = CALLER 
    0x6f0: MSTORE v6dd(0x0), v6ee
    0x6f3: MSTORE v6e4(0x20), v6ed
    0x6f5: v6f5 = SHA3 v6dd(0x0), v6e9(0x40)
    0x6f6: v6f6 = SLOAD v6f5
    0x6f8: v6f8 = GT v6afarg0, v6f6
    0x6f9: v6f9 = ISZERO v6f8
    0x3e42: v3e42(0x6fa) = CONST 
    0x3e62: JUMP v3e42(0x6fa)

    Begin block 0x6fa
    prev=[0x6af, 0x6d2], succ=[0x701, 0x706]
    =================================
    0x6fa_0x0: v6fa_0 = PHI v6cc, v6f9
    0x6fc: v6fc = ISZERO v6fa_0
    0x6fd: v6fd(0x706) = CONST 
    0x700: JUMPI v6fd(0x706), v6fc

    Begin block 0x701
    prev=[0x6fa], succ=[0x706]
    =================================
    0x702: v702(0x0) = CONST 
    0x705: v705 = GT v6afarg0, v702(0x0)
    0x4842: v4842(0x706) = CONST 
    0x4862: JUMP v4842(0x706)

    Begin block 0x706
    prev=[0x6fa, 0x701], succ=[0x70c, 0x791]
    =================================
    0x706_0x0: v706_0 = PHI v6cc, v6f9, v705
    0x707: v707 = ISZERO v706_0
    0x708: v708(0x791) = CONST 
    0x70b: JUMPI v708(0x791), v707

    Begin block 0x70c
    prev=[0x706], succ=[0x10d2f]
    =================================
    0x70c: v70c(0x1) = CONST 
    0x70e: v70e(0xa0) = CONST 
    0x710: v710(0x2) = CONST 
    0x712: v712(0x10000000000000000000000000000000000000000) = EXP v710(0x2), v70e(0xa0)
    0x713: v713(0xffffffffffffffffffffffffffffffffffffffff) = SUB v712(0x10000000000000000000000000000000000000000), v70c(0x1)
    0x716: v716 = AND v6afarg1, v713(0xffffffffffffffffffffffffffffffffffffffff)
    0x717: v717(0x0) = CONST 
    0x71b: MSTORE v717(0x0), v716
    0x71c: v71c(0x1) = CONST 
    0x71e: v71e(0x20) = CONST 
    0x722: MSTORE v71e(0x20), v71c(0x1)
    0x723: v723(0x40) = CONST 
    0x727: v727 = SHA3 v717(0x0), v723(0x40)
    0x729: v729 = SLOAD v727
    0x72b: v72b = ADD v6afarg0, v729
    0x72d: SSTORE v727, v72b
    0x730: v730 = AND v6afarg2, v713(0xffffffffffffffffffffffffffffffffffffffff)
    0x733: MSTORE v717(0x0), v730
    0x736: v736 = SHA3 v717(0x0), v723(0x40)
    0x738: v738 = SLOAD v736
    0x73b: v73b = SUB v738, v6afarg0
    0x73d: SSTORE v736, v73b
    0x73e: v73e(0x2) = CONST 
    0x741: MSTORE v71e(0x20), v73e(0x2)
    0x744: v744 = SHA3 v717(0x0), v723(0x40)
    0x745: v745 = CALLER 
    0x747: MSTORE v717(0x0), v745
    0x749: MSTORE v71e(0x20), v744
    0x74d: v74d = SHA3 v717(0x0), v723(0x40)
    0x74f: v74f = SLOAD v74d
    0x752: v752 = SUB v74f, v6afarg0
    0x754: SSTORE v74d, v752
    0x756: v756 = MLOAD v723(0x40)
    0x759: MSTORE v756, v6afarg0
    0x75b: v75b = MLOAD v723(0x40)
    0x760: v760(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x784: v784 = SUB v756, v75b
    0x787: v787 = ADD v71e(0x20), v784
    0x789: LOG3 v75b, v787, v760(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v730, v716
    0x78b: v78b(0x1) = CONST 
    0x78d: v78d(0x10d2f) = CONST 
    0x790: JUMP v78d(0x10d2f)

    Begin block 0x10d2f
    prev=[0x70c], succ=[]
    =================================
    0x10d35: RETURNPRIVATE v6afarg3, v78b(0x1)

    Begin block 0x791
    prev=[0x706], succ=[]
    =================================
    0x793: v793(0x0) = CONST 
    0x79a: RETURNPRIVATE v6afarg3, v793(0x0)

}

function 0x7ab(v7abarg0) private {
    Begin block 0x7ab
    prev=[], succ=[0x7eb, 0x10d55]
    =================================
    0x7ac: v7ac(0x3) = CONST 
    0x7af: v7af = SLOAD v7ac(0x3)
    0x7b0: v7b0(0x40) = CONST 
    0x7b3: v7b3 = MLOAD v7b0(0x40)
    0x7b4: v7b4(0x20) = CONST 
    0x7b6: v7b6(0x2) = CONST 
    0x7b8: v7b8(0x1) = CONST 
    0x7bb: v7bb = AND v7af, v7b8(0x1)
    0x7bc: v7bc = ISZERO v7bb
    0x7bd: v7bd(0x100) = CONST 
    0x7c0: v7c0 = MUL v7bd(0x100), v7bc
    0x7c1: v7c1(0x0) = CONST 
    0x7c3: v7c3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v7c1(0x0)
    0x7c4: v7c4 = ADD v7c3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v7c0
    0x7c7: v7c7 = AND v7af, v7c4
    0x7cb: v7cb = DIV v7c7, v7b6(0x2)
    0x7cc: v7cc(0x1f) = CONST 
    0x7cf: v7cf = ADD v7cb, v7cc(0x1f)
    0x7d2: v7d2 = DIV v7cf, v7b4(0x20)
    0x7d4: v7d4 = MUL v7b4(0x20), v7d2
    0x7d6: v7d6 = ADD v7b3, v7d4
    0x7d8: v7d8 = ADD v7b4(0x20), v7d6
    0x7db: MSTORE v7b0(0x40), v7d8
    0x7de: MSTORE v7b3, v7cb
    0x7e2: v7e2 = ADD v7b3, v7b4(0x20)
    0x7e6: v7e6 = ISZERO v7cb
    0x7e7: v7e7(0x10d55) = CONST 
    0x7ea: JUMPI v7e7(0x10d55), v7e6

    Begin block 0x7eb
    prev=[0x7ab], succ=[0x7f3, 0x806]
    =================================
    0x7ec: v7ec(0x1f) = CONST 
    0x7ee: v7ee = LT v7ec(0x1f), v7cb
    0x7ef: v7ef(0x806) = CONST 
    0x7f2: JUMPI v7ef(0x806), v7ee

    Begin block 0x7f3
    prev=[0x7eb], succ=[0x10d7c]
    =================================
    0x7f3: v7f3(0x100) = CONST 
    0x7f8: v7f8 = SLOAD v7ac(0x3)
    0x7f9: v7f9 = DIV v7f8, v7f3(0x100)
    0x7fa: v7fa = MUL v7f9, v7f3(0x100)
    0x7fc: MSTORE v7e2, v7fa
    0x7fe: v7fe(0x20) = CONST 
    0x800: v800 = ADD v7fe(0x20), v7e2
    0x802: v802(0x10d7c) = CONST 
    0x805: JUMP v802(0x10d7c)

    Begin block 0x10d7c
    prev=[0x7f3], succ=[]
    =================================
    0x10d83: RETURNPRIVATE v7abarg0, v7b3, v7abarg0

    Begin block 0x806
    prev=[0x7eb], succ=[0x814]
    =================================
    0x808: v808 = ADD v7e2, v7cb
    0x80b: v80b(0x0) = CONST 
    0x80d: MSTORE v80b(0x0), v7ac(0x3)
    0x80e: v80e(0x20) = CONST 
    0x810: v810(0x0) = CONST 
    0x812: v812 = SHA3 v810(0x0), v80e(0x20)
    0x5242: v5242(0x814) = CONST 
    0x5262: JUMP v5242(0x814)

    Begin block 0x814
    prev=[0x806, 0x814], succ=[0x814, 0x828]
    =================================
    0x814_0x0: v814_0 = PHI v7e2, v820
    0x814_0x1: v814_1 = PHI v812, v81c
    0x816: v816 = SLOAD v814_1
    0x818: MSTORE v814_0, v816
    0x81a: v81a(0x1) = CONST 
    0x81c: v81c = ADD v81a(0x1), v814_1
    0x81e: v81e(0x20) = CONST 
    0x820: v820 = ADD v81e(0x20), v814_0
    0x823: v823 = GT v808, v820
    0x824: v824(0x814) = CONST 
    0x827: JUMPI v824(0x814), v823

    Begin block 0x828
    prev=[0x814], succ=[0x10e12]
    =================================
    0x82a: v82a = SUB v820, v808
    0x82b: v82b(0x1f) = CONST 
    0x82d: v82d = AND v82b(0x1f), v82a
    0x82f: v82f = ADD v808, v82d
    0x5c42: v5c42(0x10e12) = CONST 
    0x5c62: JUMP v5c42(0x10e12)

    Begin block 0x10e12
    prev=[0x828], succ=[]
    =================================
    0x10e19: RETURNPRIVATE v7abarg0, v7b3, v7abarg0

    Begin block 0x10d55
    prev=[0x7ab], succ=[]
    =================================
    0x10d5c: RETURNPRIVATE v7abarg0, v7b3, v7abarg0

}

function 0x8ce(v8cearg0, v8cearg1, v8cearg2) private {
    Begin block 0x8ce
    prev=[], succ=[0x8e8, 0x8ed]
    =================================
    0x8cf: v8cf = CALLER 
    0x8d0: v8d0(0x0) = CONST 
    0x8d4: MSTORE v8d0(0x0), v8cf
    0x8d5: v8d5(0x1) = CONST 
    0x8d7: v8d7(0x20) = CONST 
    0x8d9: MSTORE v8d7(0x20), v8d5(0x1)
    0x8da: v8da(0x40) = CONST 
    0x8dd: v8dd = SHA3 v8d0(0x0), v8da(0x40)
    0x8de: v8de = SLOAD v8dd
    0x8e0: v8e0 = GT v8cearg0, v8de
    0x8e2: v8e2 = ISZERO v8e0
    0x8e4: v8e4(0x8ed) = CONST 
    0x8e7: JUMPI v8e4(0x8ed), v8e0

    Begin block 0x8e8
    prev=[0x8ce], succ=[0x8ed]
    =================================
    0x8e9: v8e9(0x0) = CONST 
    0x8ec: v8ec = GT v8cearg0, v8e9(0x0)
    0x6642: v6642(0x8ed) = CONST 
    0x6662: JUMP v6642(0x8ed)

    Begin block 0x8ed
    prev=[0x8ce, 0x8e8], succ=[0x8f3, 0x95f]
    =================================
    0x8ed_0x0: v8ed_0 = PHI v8e2, v8ec
    0x8ee: v8ee = ISZERO v8ed_0
    0x8ef: v8ef(0x95f) = CONST 
    0x8f2: JUMPI v8ef(0x95f), v8ee

    Begin block 0x8f3
    prev=[0x8ed], succ=[0x10da3]
    =================================
    0x8f3: v8f3 = CALLER 
    0x8f4: v8f4(0x0) = CONST 
    0x8f8: MSTORE v8f4(0x0), v8f3
    0x8f9: v8f9(0x1) = CONST 
    0x8fb: v8fb(0x20) = CONST 
    0x8ff: MSTORE v8fb(0x20), v8f9(0x1)
    0x900: v900(0x40) = CONST 
    0x904: v904 = SHA3 v8f4(0x0), v900(0x40)
    0x906: v906 = SLOAD v904
    0x909: v909 = SUB v906, v8cearg0
    0x90b: SSTORE v904, v909
    0x90c: v90c(0x1) = CONST 
    0x90e: v90e(0xa0) = CONST 
    0x910: v910(0x2) = CONST 
    0x912: v912(0x10000000000000000000000000000000000000000) = EXP v910(0x2), v90e(0xa0)
    0x913: v913(0xffffffffffffffffffffffffffffffffffffffff) = SUB v912(0x10000000000000000000000000000000000000000), v90c(0x1)
    0x915: v915 = AND v8cearg1, v913(0xffffffffffffffffffffffffffffffffffffffff)
    0x918: MSTORE v8f4(0x0), v915
    0x91c: v91c = SHA3 v8f4(0x0), v900(0x40)
    0x91e: v91e = SLOAD v91c
    0x920: v920 = ADD v8cearg0, v91e
    0x922: SSTORE v91c, v920
    0x924: v924 = MLOAD v900(0x40)
    0x927: MSTORE v924, v8cearg0
    0x929: v929 = MLOAD v900(0x40)
    0x92d: v92d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x952: v952 = SUB v924, v929
    0x955: v955 = ADD v8fb(0x20), v952
    0x957: LOG3 v929, v955, v92d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v8f3, v915
    0x959: v959(0x1) = CONST 
    0x95b: v95b(0x10da3) = CONST 
    0x95e: JUMP v95b(0x10da3)

    Begin block 0x10da3
    prev=[0x8f3], succ=[]
    =================================
    0x10da8: RETURNPRIVATE v8cearg2, v959(0x1)

    Begin block 0x95f
    prev=[0x8ed], succ=[0x10dc8]
    =================================
    0x961: v961(0x0) = CONST 
    0x963: v963(0x10dc8) = CONST 
    0x966: JUMP v963(0x10dc8)

    Begin block 0x10dc8
    prev=[0x95f], succ=[]
    =================================
    0x10dcd: RETURNPRIVATE v8cearg2, v961(0x0)

}

