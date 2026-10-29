// ---- Gigahorse recovered facts ----
// Contract: b05_contract_038
// Public functions (24):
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
    prev=[], succ=[0xd, 0x3b06a]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2c06a: v2c06a(0x3b06a) = CONST 
    0x2c08a: JUMPI v2c06a(0x3b06a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3ba6a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x2ca6a: v2ca6a(0x3ba6a) = CONST 
    0x2ca8a: JUMPI v2ca6a(0x3ba6a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x3c46a]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x2d46a: v2d46a(0x3c46a) = CONST 
    0x2d48a: JUMPI v2d46a(0x3c46a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x3ce6a]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x2de6a: v2de6a(0x3ce6a) = CONST 
    0x2de8a: JUMPI v2de6a(0x3ce6a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x3d86a]
    =================================
    0x57: v57(0x2195845f) = CONST 
    0x5c: v5c = EQ v57(0x2195845f), v34
    0x2e86a: v2e86a(0x3d86a) = CONST 
    0x2e88a: JUMPI v2e86a(0x3d86a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x3e26a]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x2f26a: v2f26a(0x3e26a) = CONST 
    0x2f28a: JUMPI v2f26a(0x3e26a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x3ec6a]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x2fc6a: v2fc6a(0x3ec6a) = CONST 
    0x2fc8a: JUMPI v2fc6a(0x3ec6a), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x3f66a]
    =================================
    0x78: v78(0x3ccfd60b) = CONST 
    0x7d: v7d = EQ v78(0x3ccfd60b), v34
    0x3066a: v3066a(0x3f66a) = CONST 
    0x3068a: JUMPI v3066a(0x3f66a), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x4006a]
    =================================
    0x83: v83(0x42966c68) = CONST 
    0x88: v88 = EQ v83(0x42966c68), v34
    0x3106a: v3106a(0x4006a) = CONST 
    0x3108a: JUMPI v3106a(0x4006a), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x40a6a]
    =================================
    0x8e: v8e(0x68f8fc10) = CONST 
    0x93: v93 = EQ v8e(0x68f8fc10), v34
    0x31a6a: v31a6a(0x40a6a) = CONST 
    0x31a8a: JUMPI v31a6a(0x40a6a), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x4146a]
    =================================
    0x99: v99(0x70a08231) = CONST 
    0x9e: v9e = EQ v99(0x70a08231), v34
    0x3246a: v3246a(0x4146a) = CONST 
    0x3248a: JUMPI v3246a(0x4146a), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x41e6a]
    =================================
    0xa4: va4(0x8a56f3ee) = CONST 
    0xa9: va9 = EQ va4(0x8a56f3ee), v34
    0x32e6a: v32e6a(0x41e6a) = CONST 
    0x32e8a: JUMPI v32e6a(0x41e6a), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x4286a]
    =================================
    0xaf: vaf(0x95d89b41) = CONST 
    0xb4: vb4 = EQ vaf(0x95d89b41), v34
    0x3386a: v3386a(0x4286a) = CONST 
    0x3388a: JUMPI v3386a(0x4286a), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x4326a]
    =================================
    0xba: vba(0x9b1cbccc) = CONST 
    0xbf: vbf = EQ vba(0x9b1cbccc), v34
    0x3426a: v3426a(0x4326a) = CONST 
    0x3428a: JUMPI v3426a(0x4326a), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x43c6a]
    =================================
    0xc5: vc5(0xa9059cbb) = CONST 
    0xca: vca = EQ vc5(0xa9059cbb), v34
    0x34c6a: v34c6a(0x43c6a) = CONST 
    0x34c8a: JUMPI v34c6a(0x43c6a), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x4466a]
    =================================
    0xd0: vd0(0xc108d542) = CONST 
    0xd5: vd5 = EQ vd0(0xc108d542), v34
    0x3566a: v3566a(0x4466a) = CONST 
    0x3568a: JUMPI v3566a(0x4466a), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x4506a]
    =================================
    0xdb: vdb(0xc489744b) = CONST 
    0xe0: ve0 = EQ vdb(0xc489744b), v34
    0x3606a: v3606a(0x4506a) = CONST 
    0x3608a: JUMPI v3606a(0x4506a), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x45a6a]
    =================================
    0xe6: ve6(0xcbcb2e23) = CONST 
    0xeb: veb = EQ ve6(0xcbcb2e23), v34
    0x36a6a: v36a6a(0x45a6a) = CONST 
    0x36a8a: JUMPI v36a6a(0x45a6a), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x4646a]
    =================================
    0xf1: vf1(0xd207b7aa) = CONST 
    0xf6: vf6 = EQ vf1(0xd207b7aa), v34
    0x3746a: v3746a(0x4646a) = CONST 
    0x3748a: JUMPI v3746a(0x4646a), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x46e6a]
    =================================
    0xfc: vfc(0xd8a54360) = CONST 
    0x101: v101 = EQ vfc(0xd8a54360), v34
    0x37e6a: v37e6a(0x46e6a) = CONST 
    0x37e8a: JUMPI v37e6a(0x46e6a), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x4786a]
    =================================
    0x107: v107(0xdd62ed3e) = CONST 
    0x10c: v10c = EQ v107(0xdd62ed3e), v34
    0x3886a: v3886a(0x4786a) = CONST 
    0x3888a: JUMPI v3886a(0x4786a), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x4826a]
    =================================
    0x112: v112(0xefca2eed) = CONST 
    0x117: v117 = EQ v112(0xefca2eed), v34
    0x3926a: v3926a(0x4826a) = CONST 
    0x3928a: JUMPI v3926a(0x4826a), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x48c6a]
    =================================
    0x11d: v11d(0xf2fde38b) = CONST 
    0x122: v122 = EQ v11d(0xf2fde38b), v34
    0x39c6a: v39c6a(0x48c6a) = CONST 
    0x39c8a: JUMPI v39c6a(0x48c6a), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x3b06a, 0x4966a]
    =================================
    0x128: v128(0xf9f92be4) = CONST 
    0x12d: v12d = EQ v128(0xf9f92be4), v34
    0x3a66a: v3a66a(0x4966a) = CONST 
    0x3a68a: JUMPI v3a66a(0x4966a), v12d

    Begin block 0x3b06a
    prev=[0x0, 0x127], succ=[]
    =================================
    0x3b08a: v3b08a(0x132) = CONST 
    0x3b0aa: CALLPRIVATE v3b08a(0x132)

    Begin block 0x4966a
    prev=[0x127], succ=[]
    =================================
    0x4968a: v4968a(0x4f4) = CONST 
    0x496aa: CALLPRIVATE v4968a(0x4f4)

    Begin block 0x48c6a
    prev=[0x11c], succ=[]
    =================================
    0x48c8a: v48c8a(0x4d3) = CONST 
    0x48caa: CALLPRIVATE v48c8a(0x4d3)

    Begin block 0x4826a
    prev=[0x111], succ=[]
    =================================
    0x4828a: v4828a(0x4be) = CONST 
    0x482aa: CALLPRIVATE v4828a(0x4be)

    Begin block 0x4786a
    prev=[0x106], succ=[]
    =================================
    0x4788a: v4788a(0x497) = CONST 
    0x478aa: CALLPRIVATE v4788a(0x497)

    Begin block 0x46e6a
    prev=[0xfb], succ=[]
    =================================
    0x46e8a: v46e8a(0x482) = CONST 
    0x46eaa: CALLPRIVATE v46e8a(0x482)

    Begin block 0x4646a
    prev=[0xf0], succ=[]
    =================================
    0x4648a: v4648a(0x46d) = CONST 
    0x464aa: CALLPRIVATE v4648a(0x46d)

    Begin block 0x45a6a
    prev=[0xe5], succ=[]
    =================================
    0x45a8a: v45a8a(0x458) = CONST 
    0x45aaa: CALLPRIVATE v45a8a(0x458)

    Begin block 0x4506a
    prev=[0xda], succ=[]
    =================================
    0x4508a: v4508a(0x431) = CONST 
    0x450aa: CALLPRIVATE v4508a(0x431)

    Begin block 0x4466a
    prev=[0xcf], succ=[]
    =================================
    0x4468a: v4468a(0x41c) = CONST 
    0x446aa: CALLPRIVATE v4468a(0x41c)

    Begin block 0x43c6a
    prev=[0xc4], succ=[]
    =================================
    0x43c8a: v43c8a(0x3f8) = CONST 
    0x43caa: CALLPRIVATE v43c8a(0x3f8)

    Begin block 0x4326a
    prev=[0xb9], succ=[]
    =================================
    0x4328a: v4328a(0x3e3) = CONST 
    0x432aa: CALLPRIVATE v4328a(0x3e3)

    Begin block 0x4286a
    prev=[0xae], succ=[]
    =================================
    0x4288a: v4288a(0x3ce) = CONST 
    0x428aa: CALLPRIVATE v4288a(0x3ce)

    Begin block 0x41e6a
    prev=[0xa3], succ=[]
    =================================
    0x41e8a: v41e8a(0x3aa) = CONST 
    0x41eaa: CALLPRIVATE v41e8a(0x3aa)

    Begin block 0x4146a
    prev=[0x98], succ=[]
    =================================
    0x4148a: v4148a(0x389) = CONST 
    0x414aa: CALLPRIVATE v4148a(0x389)

    Begin block 0x40a6a
    prev=[0x8d], succ=[]
    =================================
    0x40a8a: v40a8a(0x365) = CONST 
    0x40aaa: CALLPRIVATE v40a8a(0x365)

    Begin block 0x4006a
    prev=[0x82], succ=[]
    =================================
    0x4008a: v4008a(0x34d) = CONST 
    0x400aa: CALLPRIVATE v4008a(0x34d)

    Begin block 0x3f66a
    prev=[0x77], succ=[]
    =================================
    0x3f68a: v3f68a(0x336) = CONST 
    0x3f6aa: CALLPRIVATE v3f68a(0x336)

    Begin block 0x3ec6a
    prev=[0x6c], succ=[]
    =================================
    0x3ec8a: v3ec8a(0x321) = CONST 
    0x3ecaa: CALLPRIVATE v3ec8a(0x321)

    Begin block 0x3e26a
    prev=[0x61], succ=[]
    =================================
    0x3e28a: v3e28a(0x2f7) = CONST 
    0x3e2aa: CALLPRIVATE v3e28a(0x2f7)

    Begin block 0x3d86a
    prev=[0x56], succ=[]
    =================================
    0x3d88a: v3d88a(0x2d6) = CONST 
    0x3d8aa: CALLPRIVATE v3d88a(0x2d6)

    Begin block 0x3ce6a
    prev=[0x4b], succ=[]
    =================================
    0x3ce8a: v3ce8a(0x2af) = CONST 
    0x3ceaa: CALLPRIVATE v3ce8a(0x2af)

    Begin block 0x3c46a
    prev=[0x40], succ=[]
    =================================
    0x3c48a: v3c48a(0x277) = CONST 
    0x3c4aa: CALLPRIVATE v3c48a(0x277)

    Begin block 0x3ba6a
    prev=[0xd], succ=[]
    =================================
    0x3ba8a: v3ba8a(0x1ed) = CONST 
    0x3baaa: CALLPRIVATE v3ba8a(0x1ed)

}

function fallback()() public {
    Begin block 0x132
    prev=[], succ=[0x13e, 0x1d5]
    =================================
    0x133: v133 = CALLER 
    0x134: v134 = CALLVALUE 
    0x135: v135(0x0) = CONST 
    0x138: v138 = ISZERO v134
    0x139: v139 = ISZERO v138
    0x13a: v13a(0x1d5) = CONST 
    0x13d: JUMPI v13a(0x1d5), v139

    Begin block 0x13e
    prev=[0x132], succ=[0x14a, 0x14e]
    =================================
    0x13e: v13e(0x9) = CONST 
    0x140: v140 = SLOAD v13e(0x9)
    0x141: v141(0x7) = CONST 
    0x143: v143 = SLOAD v141(0x7)
    0x144: v144 = GT v143, v140
    0x145: v145 = ISZERO v144
    0x146: v146(0x14e) = CONST 
    0x149: JUMPI v146(0x14e), v145

    Begin block 0x14a
    prev=[0x13e], succ=[]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14d: REVERT v14a(0x0), v14a(0x0)

    Begin block 0x14e
    prev=[0x13e], succ=[0x170, 0x174]
    =================================
    0x14f: v14f(0x1) = CONST 
    0x151: v151(0xa0) = CONST 
    0x153: v153(0x2) = CONST 
    0x155: v155(0x10000000000000000000000000000000000000000) = EXP v153(0x2), v151(0xa0)
    0x156: v156(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155(0x10000000000000000000000000000000000000000), v14f(0x1)
    0x158: v158 = AND v133, v156(0xffffffffffffffffffffffffffffffffffffffff)
    0x159: v159(0x0) = CONST 
    0x15d: MSTORE v159(0x0), v158
    0x15e: v15e(0x4) = CONST 
    0x160: v160(0x20) = CONST 
    0x162: MSTORE v160(0x20), v15e(0x4)
    0x163: v163(0x40) = CONST 
    0x166: v166 = SHA3 v159(0x0), v163(0x40)
    0x167: v167 = SLOAD v166
    0x168: v168(0xff) = CONST 
    0x16a: v16a = AND v168(0xff), v167
    0x16b: v16b = ISZERO v16a
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x14e], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x14e], succ=[0x182]
    =================================
    0x176: v176(0x7) = CONST 
    0x178: v178 = SLOAD v176(0x7)
    0x179: v179(0x182) = CONST 
    0x17e: v17e(0x515) = CONST 
    0x181: v181_0 = CALLPRIVATE v17e(0x515), v178, v133, v179(0x182)

    Begin block 0x182
    prev=[0x174], succ=[0x61a]
    =================================
    0x184: v184(0x1) = CONST 
    0x186: v186(0xa0) = CONST 
    0x188: v188(0x2) = CONST 
    0x18a: v18a(0x10000000000000000000000000000000000000000) = EXP v188(0x2), v186(0xa0)
    0x18b: v18b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18a(0x10000000000000000000000000000000000000000), v184(0x1)
    0x18d: v18d = AND v133, v18b(0xffffffffffffffffffffffffffffffffffffffff)
    0x18e: v18e(0x0) = CONST 
    0x192: MSTORE v18e(0x0), v18d
    0x193: v193(0x4) = CONST 
    0x195: v195(0x20) = CONST 
    0x197: MSTORE v195(0x20), v193(0x4)
    0x198: v198(0x40) = CONST 
    0x19b: v19b = SHA3 v18e(0x0), v198(0x40)
    0x19d: v19d = SLOAD v19b
    0x19e: v19e(0xff) = CONST 
    0x1a0: v1a0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v19e(0xff)
    0x1a1: v1a1 = AND v1a0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v19d
    0x1a2: v1a2(0x1) = CONST 
    0x1a4: v1a4 = OR v1a2(0x1), v1a1
    0x1a6: SSTORE v19b, v1a4
    0x1a7: v1a7(0x7) = CONST 
    0x1a9: v1a9 = SLOAD v1a7(0x7)
    0x1aa: v1aa(0x1d1) = CONST 
    0x1ae: v1ae(0xf423f) = CONST 
    0x1b3: v1b3(0x1c5) = CONST 
    0x1b7: v1b7(0xf4240) = CONST 
    0x1bb: v1bb(0xffffffff) = CONST 
    0x1c0: v1c0(0x61a) = CONST 
    0x1c3: v1c3(0x61a) = AND v1c0(0x61a), v1bb(0xffffffff)
    0x1c4: JUMP v1c3(0x61a)

    Begin block 0x61a
    prev=[0x182], succ=[0x626, 0x627]
    =================================
    0x61b: v61b(0x0) = CONST 
    0x620: v620 = ISZERO v1b7(0xf4240)
    0x621: v621 = ISZERO v620
    0x622: v622(0x627) = CONST 
    0x625: JUMPI v622(0x627), v621

    Begin block 0x626
    prev=[0x61a], succ=[]
    =================================
    0x626: THROW 

    Begin block 0x627
    prev=[0x61a], succ=[0x1c5]
    =================================
    0x628: v628 = DIV v1a9, v1b7(0xf4240)
    0x62e: JUMP v1b3(0x1c5)

    Begin block 0x1c5
    prev=[0x627], succ=[0x1d1]
    =================================
    0x1c7: v1c7(0xffffffff) = CONST 
    0x1cc: v1cc(0x62f) = CONST 
    0x1cf: v1cf(0x62f) = AND v1cc(0x62f), v1c7(0xffffffff)
    0x1d0: v1d0_0 = CALLPRIVATE v1cf(0x62f), v1ae(0xf423f), v628, v1aa(0x1d1)

    Begin block 0x1d1
    prev=[0x1c5], succ=[0x1d5]
    =================================
    0x1d2: v1d2(0x7) = CONST 
    0x1d4: SSTORE v1d2(0x7), v1d0_0
    0x1ff8: v1ff8(0x1d5) = CONST 
    0x2018: JUMP v1ff8(0x1d5)

    Begin block 0x1d5
    prev=[0x132, 0x1d1], succ=[0x1df, 0x1e8]
    =================================
    0x1d6: v1d6(0x0) = CONST 
    0x1d9: v1d9 = GT v134, v1d6(0x0)
    0x1da: v1da = ISZERO v1d9
    0x1db: v1db(0x1e8) = CONST 
    0x1de: JUMPI v1db(0x1e8), v1da

    Begin block 0x1df
    prev=[0x1d5], succ=[0x1e8]
    =================================
    0x1df: v1df(0x1e8) = CONST 
    0x1e4: v1e4(0x658) = CONST 
    0x1e7: CALLPRIVATE v1e4(0x658), v134, v133, v1df(0x1e8)

    Begin block 0x1e8
    prev=[0x1d5, 0x1df], succ=[]
    =================================
    0x1ec: STOP 

}

function name()() public {
    Begin block 0x1ed
    prev=[], succ=[0x1f5, 0x1f9]
    =================================
    0x1ee: v1ee = CALLVALUE 
    0x1f0: v1f0 = ISZERO v1ee
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ed], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ed], succ=[0x73b]
    =================================
    0x1fb: v1fb(0x10850) = CONST 
    0x1fe: v1fe(0x73b) = CONST 
    0x201: JUMP v1fe(0x73b)

    Begin block 0x73b
    prev=[0x1f9], succ=[0x10850]
    =================================
    0x73c: v73c(0x40) = CONST 
    0x73f: v73f = MLOAD v73c(0x40)
    0x742: v742 = ADD v73c(0x40), v73f
    0x745: MSTORE v73c(0x40), v742
    0x746: v746(0xa) = CONST 
    0x749: MSTORE v73f, v746(0xa)
    0x74a: v74a(0x466143616920436f696e00000000000000000000000000000000000000000000) = CONST 
    0x76b: v76b(0x20) = CONST 
    0x76e: v76e = ADD v73f, v76b(0x20)
    0x76f: MSTORE v76e, v74a(0x466143616920436f696e00000000000000000000000000000000000000000000)
    0x771: JUMP v1fb(0x10850)

    Begin block 0x10850
    prev=[0x73b], succ=[0x2240x1ed]
    =================================
    0x10851: v10851(0x40) = CONST 
    0x10854: v10854 = MLOAD v10851(0x40)
    0x10855: v10855(0x20) = CONST 
    0x10859: MSTORE v10854, v10855(0x20)
    0x1085b: v1085b = MLOAD v73f
    0x1085e: v1085e = ADD v10854, v10855(0x20)
    0x1085f: MSTORE v1085e, v1085b
    0x10861: v10861 = MLOAD v73f
    0x10868: v10868 = ADD v10854, v10851(0x40)
    0x1086b: v1086b = ADD v73f, v10855(0x20)
    0x10870: v10870(0x0) = CONST 
    0x13046: v13046(0x224) = CONST 
    0x13066: JUMP v13046(0x224)

    Begin block 0x2240x1ed
    prev=[0x10850, 0x22d0x1ed], succ=[0x22d0x1ed, 0x23c0x1ed]
    =================================
    0x2240x1ed_0x0: v2241ed_0 = PHI v10870(0x0), v1ed237
    0x2270x1ed: v1ed227 = LT v2241ed_0, v10861
    0x2280x1ed: v1ed228 = ISZERO v1ed227
    0x2290x1ed: v1ed229(0x23c) = CONST 
    0x22c0x1ed: JUMPI v1ed229(0x23c), v1ed228

    Begin block 0x22d0x1ed
    prev=[0x2240x1ed], succ=[0x2240x1ed]
    =================================
    0x22d0x1ed_0x0: v22d1ed_0 = PHI v10870(0x0), v1ed237
    0x22f0x1ed: v1ed22f = ADD v22d1ed_0, v1086b
    0x2300x1ed: v1ed230 = MLOAD v1ed22f
    0x2330x1ed: v1ed233 = ADD v22d1ed_0, v10868
    0x2340x1ed: MSTORE v1ed233, v1ed230
    0x2350x1ed: v1ed235(0x20) = CONST 
    0x2370x1ed: v1ed237 = ADD v1ed235(0x20), v22d1ed_0
    0x2380x1ed: v1ed238(0x224) = CONST 
    0x23b0x1ed: JUMP v1ed238(0x224)

    Begin block 0x23c0x1ed
    prev=[0x2240x1ed], succ=[0x2500x1ed, 0x2690x1ed]
    =================================
    0x2450x1ed: v1ed245 = ADD v10861, v10868
    0x2470x1ed: v1ed247(0x1f) = CONST 
    0x2490x1ed: v1ed249 = AND v1ed247(0x1f), v10861
    0x24b0x1ed: v1ed24b = ISZERO v1ed249
    0x24c0x1ed: v1ed24c(0x269) = CONST 
    0x24f0x1ed: JUMPI v1ed24c(0x269), v1ed24b

    Begin block 0x2500x1ed
    prev=[0x23c0x1ed], succ=[0x2690x1ed]
    =================================
    0x2520x1ed: v1ed252 = SUB v1ed245, v1ed249
    0x2540x1ed: v1ed254 = MLOAD v1ed252
    0x2550x1ed: v1ed255(0x1) = CONST 
    0x2580x1ed: v1ed258(0x20) = CONST 
    0x25a0x1ed: v1ed25a = SUB v1ed258(0x20), v1ed249
    0x25b0x1ed: v1ed25b(0x100) = CONST 
    0x25e0x1ed: v1ed25e = EXP v1ed25b(0x100), v1ed25a
    0x25f0x1ed: v1ed25f = SUB v1ed25e, v1ed255(0x1)
    0x2600x1ed: v1ed260 = NOT v1ed25f
    0x2610x1ed: v1ed261 = AND v1ed260, v1ed254
    0x2630x1ed: MSTORE v1ed252, v1ed261
    0x2640x1ed: v1ed264(0x20) = CONST 
    0x2660x1ed: v1ed266 = ADD v1ed264(0x20), v1ed252
    0x33f80x1ed: v1ed33f8(0x269) = CONST 
    0x34180x1ed: JUMP v1ed33f8(0x269)

    Begin block 0x2690x1ed
    prev=[0x23c0x1ed, 0x2500x1ed], succ=[]
    =================================
    0x2690x1ed_0x1: v2691ed_1 = PHI v1ed266, v1ed245
    0x26f0x1ed: v1ed26f(0x40) = CONST 
    0x2710x1ed: v1ed271 = MLOAD v1ed26f(0x40)
    0x2740x1ed: v1ed274 = SUB v2691ed_1, v1ed271
    0x2760x1ed: RETURN v1ed271, v1ed274

}

function approve(address,uint256)() public {
    Begin block 0x277
    prev=[], succ=[0x27f, 0x283]
    =================================
    0x278: v278 = CALLVALUE 
    0x27a: v27a = ISZERO v278
    0x27b: v27b(0x283) = CONST 
    0x27e: JUMPI v27b(0x283), v27a

    Begin block 0x27f
    prev=[0x277], succ=[]
    =================================
    0x27f: v27f(0x0) = CONST 
    0x282: REVERT v27f(0x0), v27f(0x0)

    Begin block 0x283
    prev=[0x277], succ=[0x13086]
    =================================
    0x285: v285(0x13086) = CONST 
    0x288: v288(0x1) = CONST 
    0x28a: v28a(0xa0) = CONST 
    0x28c: v28c(0x2) = CONST 
    0x28e: v28e(0x10000000000000000000000000000000000000000) = EXP v28c(0x2), v28a(0xa0)
    0x28f: v28f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28e(0x10000000000000000000000000000000000000000), v288(0x1)
    0x290: v290(0x4) = CONST 
    0x292: v292 = CALLDATALOAD v290(0x4)
    0x293: v293 = AND v292, v28f(0xffffffffffffffffffffffffffffffffffffffff)
    0x294: v294(0x24) = CONST 
    0x296: v296 = CALLDATALOAD v294(0x24)
    0x297: v297(0x772) = CONST 
    0x29a: v29a_0 = CALLPRIVATE v297(0x772), v296, v293, v285(0x13086)

    Begin block 0x13086
    prev=[0x283], succ=[]
    =================================
    0x13087: v13087(0x40) = CONST 
    0x1308a: v1308a = MLOAD v13087(0x40)
    0x1308c: v1308c = ISZERO v29a_0
    0x1308d: v1308d = ISZERO v1308c
    0x1308f: MSTORE v1308a, v1308d
    0x13090: v13090 = MLOAD v13087(0x40)
    0x13094: v13094 = SUB v1308a, v13090
    0x13095: v13095(0x20) = CONST 
    0x13097: v13097 = ADD v13095(0x20), v13094
    0x13099: RETURN v13090, v13097

}

function totalSupply()() public {
    Begin block 0x2af
    prev=[], succ=[0x2b7, 0x2bb]
    =================================
    0x2b0: v2b0 = CALLVALUE 
    0x2b2: v2b2 = ISZERO v2b0
    0x2b3: v2b3(0x2bb) = CONST 
    0x2b6: JUMPI v2b3(0x2bb), v2b2

    Begin block 0x2b7
    prev=[0x2af], succ=[]
    =================================
    0x2b7: v2b7(0x0) = CONST 
    0x2ba: REVERT v2b7(0x0), v2b7(0x0)

    Begin block 0x2bb
    prev=[0x2af], succ=[0x819]
    =================================
    0x2bd: v2bd(0x130b9) = CONST 
    0x2c0: v2c0(0x819) = CONST 
    0x2c3: JUMP v2c0(0x819)

    Begin block 0x819
    prev=[0x2bb], succ=[0x130b9]
    =================================
    0x81a: v81a(0x5) = CONST 
    0x81c: v81c = SLOAD v81a(0x5)
    0x81e: JUMP v2bd(0x130b9)

    Begin block 0x130b9
    prev=[0x819], succ=[]
    =================================
    0x130ba: v130ba(0x40) = CONST 
    0x130bd: v130bd = MLOAD v130ba(0x40)
    0x130c0: MSTORE v130bd, v81c
    0x130c1: v130c1 = MLOAD v130ba(0x40)
    0x130c5: v130c5 = SUB v130bd, v130c1
    0x130c6: v130c6(0x20) = CONST 
    0x130c8: v130c8 = ADD v130c6(0x20), v130c5
    0x130ca: RETURN v130c1, v130c8

}

function withdrawAltcoinTokens(address)() public {
    Begin block 0x2d6
    prev=[], succ=[0x2de, 0x2e2]
    =================================
    0x2d7: v2d7 = CALLVALUE 
    0x2d9: v2d9 = ISZERO v2d7
    0x2da: v2da(0x2e2) = CONST 
    0x2dd: JUMPI v2da(0x2e2), v2d9

    Begin block 0x2de
    prev=[0x2d6], succ=[]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e1: REVERT v2de(0x0), v2de(0x0)

    Begin block 0x2e2
    prev=[0x2d6], succ=[0x81f]
    =================================
    0x2e4: v2e4(0x130ea) = CONST 
    0x2e7: v2e7(0x1) = CONST 
    0x2e9: v2e9(0xa0) = CONST 
    0x2eb: v2eb(0x2) = CONST 
    0x2ed: v2ed(0x10000000000000000000000000000000000000000) = EXP v2eb(0x2), v2e9(0xa0)
    0x2ee: v2ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ed(0x10000000000000000000000000000000000000000), v2e7(0x1)
    0x2ef: v2ef(0x4) = CONST 
    0x2f1: v2f1 = CALLDATALOAD v2ef(0x4)
    0x2f2: v2f2 = AND v2f1, v2ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f3: v2f3(0x81f) = CONST 
    0x2f6: JUMP v2f3(0x81f)

    Begin block 0x81f
    prev=[0x2e2], succ=[0x839, 0x83d]
    =================================
    0x820: v820(0x1) = CONST 
    0x822: v822 = SLOAD v820(0x1)
    0x823: v823(0x0) = CONST 
    0x82a: v82a(0x1) = CONST 
    0x82c: v82c(0xa0) = CONST 
    0x82e: v82e(0x2) = CONST 
    0x830: v830(0x10000000000000000000000000000000000000000) = EXP v82e(0x2), v82c(0xa0)
    0x831: v831(0xffffffffffffffffffffffffffffffffffffffff) = SUB v830(0x10000000000000000000000000000000000000000), v82a(0x1)
    0x832: v832 = AND v831(0xffffffffffffffffffffffffffffffffffffffff), v822
    0x833: v833 = CALLER 
    0x834: v834 = EQ v833, v832
    0x835: v835(0x83d) = CONST 
    0x838: JUMPI v835(0x83d), v834

    Begin block 0x839
    prev=[0x81f], succ=[]
    =================================
    0x839: v839(0x0) = CONST 
    0x83c: REVERT v839(0x0), v839(0x0)

    Begin block 0x83d
    prev=[0x81f], succ=[0x89d, 0x8a1]
    =================================
    0x83e: v83e(0x40) = CONST 
    0x841: v841 = MLOAD v83e(0x40)
    0x842: v842(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x864: MSTORE v841, v842(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x865: v865 = ADDRESS 
    0x866: v866(0x4) = CONST 
    0x869: v869 = ADD v841, v866(0x4)
    0x86a: MSTORE v869, v865
    0x86c: v86c = MLOAD v83e(0x40)
    0x870: v870(0x1) = CONST 
    0x872: v872(0xa0) = CONST 
    0x874: v874(0x2) = CONST 
    0x876: v876(0x10000000000000000000000000000000000000000) = EXP v874(0x2), v872(0xa0)
    0x877: v877(0xffffffffffffffffffffffffffffffffffffffff) = SUB v876(0x10000000000000000000000000000000000000000), v870(0x1)
    0x879: v879 = AND v2f2, v877(0xffffffffffffffffffffffffffffffffffffffff)
    0x87b: v87b(0x70a08231) = CONST 
    0x881: v881(0x24) = CONST 
    0x885: v885 = ADD v841, v881(0x24)
    0x887: v887(0x20) = CONST 
    0x88e: v88e = SUB v841, v86c
    0x88f: v88f = ADD v88e, v881(0x24)
    0x891: v891(0x0) = CONST 
    0x895: v895 = EXTCODESIZE v879
    0x896: v896 = ISZERO v895
    0x898: v898 = ISZERO v896
    0x899: v899(0x8a1) = CONST 
    0x89c: JUMPI v899(0x8a1), v898

    Begin block 0x89d
    prev=[0x83d], succ=[]
    =================================
    0x89d: v89d(0x0) = CONST 
    0x8a0: REVERT v89d(0x0), v89d(0x0)

    Begin block 0x8a1
    prev=[0x83d], succ=[0x8ac, 0x8b5]
    =================================
    0x8a3: v8a3 = GAS 
    0x8a4: v8a4 = CALL v8a3, v879, v891(0x0), v86c, v88f, v86c, v887(0x20)
    0x8a5: v8a5 = ISZERO v8a4
    0x8a7: v8a7 = ISZERO v8a5
    0x8a8: v8a8(0x8b5) = CONST 
    0x8ab: JUMPI v8a8(0x8b5), v8a7

    Begin block 0x8ac
    prev=[0x8a1], succ=[]
    =================================
    0x8ac: v8ac = RETURNDATASIZE 
    0x8ad: v8ad(0x0) = CONST 
    0x8b0: RETURNDATACOPY v8ad(0x0), v8ad(0x0), v8ac
    0x8b1: v8b1 = RETURNDATASIZE 
    0x8b2: v8b2(0x0) = CONST 
    0x8b4: REVERT v8b2(0x0), v8b1

    Begin block 0x8b5
    prev=[0x8a1], succ=[0x8c7, 0x8cb]
    =================================
    0x8ba: v8ba(0x40) = CONST 
    0x8bc: v8bc = MLOAD v8ba(0x40)
    0x8bd: v8bd = RETURNDATASIZE 
    0x8be: v8be(0x20) = CONST 
    0x8c1: v8c1 = LT v8bd, v8be(0x20)
    0x8c2: v8c2 = ISZERO v8c1
    0x8c3: v8c3(0x8cb) = CONST 
    0x8c6: JUMPI v8c3(0x8cb), v8c2

    Begin block 0x8c7
    prev=[0x8b5], succ=[]
    =================================
    0x8c7: v8c7(0x0) = CONST 
    0x8ca: REVERT v8c7(0x0), v8c7(0x0)

    Begin block 0x8cb
    prev=[0x8b5], succ=[0x93b, 0x93f]
    =================================
    0x8cd: v8cd = MLOAD v8bc
    0x8ce: v8ce(0x1) = CONST 
    0x8d0: v8d0 = SLOAD v8ce(0x1)
    0x8d1: v8d1(0x40) = CONST 
    0x8d4: v8d4 = MLOAD v8d1(0x40)
    0x8d5: v8d5(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x8f7: MSTORE v8d4, v8d5(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x8f8: v8f8(0x1) = CONST 
    0x8fa: v8fa(0xa0) = CONST 
    0x8fc: v8fc(0x2) = CONST 
    0x8fe: v8fe(0x10000000000000000000000000000000000000000) = EXP v8fc(0x2), v8fa(0xa0)
    0x8ff: v8ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8fe(0x10000000000000000000000000000000000000000), v8f8(0x1)
    0x902: v902 = AND v8ff(0xffffffffffffffffffffffffffffffffffffffff), v8d0
    0x903: v903(0x4) = CONST 
    0x906: v906 = ADD v8d4, v903(0x4)
    0x907: MSTORE v906, v902
    0x908: v908(0x24) = CONST 
    0x90b: v90b = ADD v8d4, v908(0x24)
    0x90e: MSTORE v90b, v8cd
    0x910: v910 = MLOAD v8d1(0x40)
    0x916: v916 = AND v2f2, v8ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x918: v918(0xa9059cbb) = CONST 
    0x91e: v91e(0x44) = CONST 
    0x922: v922 = ADD v8d4, v91e(0x44)
    0x924: v924(0x20) = CONST 
    0x92c: v92c = SUB v8d4, v910
    0x92d: v92d = ADD v92c, v91e(0x44)
    0x92f: v92f(0x0) = CONST 
    0x933: v933 = EXTCODESIZE v916
    0x934: v934 = ISZERO v933
    0x936: v936 = ISZERO v934
    0x937: v937(0x93f) = CONST 
    0x93a: JUMPI v937(0x93f), v936

    Begin block 0x93b
    prev=[0x8cb], succ=[]
    =================================
    0x93b: v93b(0x0) = CONST 
    0x93e: REVERT v93b(0x0), v93b(0x0)

    Begin block 0x93f
    prev=[0x8cb], succ=[0x94a, 0x953]
    =================================
    0x941: v941 = GAS 
    0x942: v942 = CALL v941, v916, v92f(0x0), v910, v92d, v910, v924(0x20)
    0x943: v943 = ISZERO v942
    0x945: v945 = ISZERO v943
    0x946: v946(0x953) = CONST 
    0x949: JUMPI v946(0x953), v945

    Begin block 0x94a
    prev=[0x93f], succ=[]
    =================================
    0x94a: v94a = RETURNDATASIZE 
    0x94b: v94b(0x0) = CONST 
    0x94e: RETURNDATACOPY v94b(0x0), v94b(0x0), v94a
    0x94f: v94f = RETURNDATASIZE 
    0x950: v950(0x0) = CONST 
    0x952: REVERT v950(0x0), v94f

    Begin block 0x953
    prev=[0x93f], succ=[0x965, 0x969]
    =================================
    0x958: v958(0x40) = CONST 
    0x95a: v95a = MLOAD v958(0x40)
    0x95b: v95b = RETURNDATASIZE 
    0x95c: v95c(0x20) = CONST 
    0x95f: v95f = LT v95b, v95c(0x20)
    0x960: v960 = ISZERO v95f
    0x961: v961(0x969) = CONST 
    0x964: JUMPI v961(0x969), v960

    Begin block 0x965
    prev=[0x953], succ=[]
    =================================
    0x965: v965(0x0) = CONST 
    0x968: REVERT v965(0x0), v965(0x0)

    Begin block 0x969
    prev=[0x953], succ=[0x130ea]
    =================================
    0x96b: v96b = MLOAD v95a
    0x972: JUMP v2e4(0x130ea)

    Begin block 0x130ea
    prev=[0x969], succ=[]
    =================================
    0x130eb: v130eb(0x40) = CONST 
    0x130ee: v130ee = MLOAD v130eb(0x40)
    0x130f0: v130f0 = ISZERO v96b
    0x130f1: v130f1 = ISZERO v130f0
    0x130f3: MSTORE v130ee, v130f1
    0x130f4: v130f4 = MLOAD v130eb(0x40)
    0x130f8: v130f8 = SUB v130ee, v130f4
    0x130f9: v130f9(0x20) = CONST 
    0x130fb: v130fb = ADD v130f9(0x20), v130f8
    0x130fd: RETURN v130f4, v130fb

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2f7
    prev=[], succ=[0x2ff, 0x303]
    =================================
    0x2f8: v2f8 = CALLVALUE 
    0x2fa: v2fa = ISZERO v2f8
    0x2fb: v2fb(0x303) = CONST 
    0x2fe: JUMPI v2fb(0x303), v2fa

    Begin block 0x2ff
    prev=[0x2f7], succ=[]
    =================================
    0x2ff: v2ff(0x0) = CONST 
    0x302: REVERT v2ff(0x0), v2ff(0x0)

    Begin block 0x303
    prev=[0x2f7], succ=[0x973]
    =================================
    0x305: v305(0x1311d) = CONST 
    0x308: v308(0x1) = CONST 
    0x30a: v30a(0xa0) = CONST 
    0x30c: v30c(0x2) = CONST 
    0x30e: v30e(0x10000000000000000000000000000000000000000) = EXP v30c(0x2), v30a(0xa0)
    0x30f: v30f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30e(0x10000000000000000000000000000000000000000), v308(0x1)
    0x310: v310(0x4) = CONST 
    0x312: v312 = CALLDATALOAD v310(0x4)
    0x314: v314 = AND v30f(0xffffffffffffffffffffffffffffffffffffffff), v312
    0x316: v316(0x24) = CONST 
    0x318: v318 = CALLDATALOAD v316(0x24)
    0x319: v319 = AND v318, v30f(0xffffffffffffffffffffffffffffffffffffffff)
    0x31a: v31a(0x44) = CONST 
    0x31c: v31c = CALLDATALOAD v31a(0x44)
    0x31d: v31d(0x973) = CONST 
    0x320: JUMP v31d(0x973)

    Begin block 0x973
    prev=[0x303], succ=[0x981, 0x982]
    =================================
    0x974: v974(0x0) = CONST 
    0x976: v976(0x60) = CONST 
    0x978: v978(0x64) = CONST 
    0x97a: v97a = CALLDATASIZE 
    0x97b: v97b = LT v97a, v978(0x64)
    0x97c: v97c = ISZERO v97b
    0x97d: v97d(0x982) = CONST 
    0x980: JUMPI v97d(0x982), v97c

    Begin block 0x981
    prev=[0x973], succ=[]
    =================================
    0x981: THROW 

    Begin block 0x982
    prev=[0x973], succ=[0x993, 0x997]
    =================================
    0x983: v983(0x1) = CONST 
    0x985: v985(0xa0) = CONST 
    0x987: v987(0x2) = CONST 
    0x989: v989(0x10000000000000000000000000000000000000000) = EXP v987(0x2), v985(0xa0)
    0x98a: v98a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v989(0x10000000000000000000000000000000000000000), v983(0x1)
    0x98c: v98c = AND v319, v98a(0xffffffffffffffffffffffffffffffffffffffff)
    0x98d: v98d = ISZERO v98c
    0x98e: v98e = ISZERO v98d
    0x98f: v98f(0x997) = CONST 
    0x992: JUMPI v98f(0x997), v98e

    Begin block 0x993
    prev=[0x982], succ=[]
    =================================
    0x993: v993(0x0) = CONST 
    0x996: REVERT v993(0x0), v993(0x0)

    Begin block 0x997
    prev=[0x982], succ=[0x9b8, 0x9bc]
    =================================
    0x998: v998(0x1) = CONST 
    0x99a: v99a(0xa0) = CONST 
    0x99c: v99c(0x2) = CONST 
    0x99e: v99e(0x10000000000000000000000000000000000000000) = EXP v99c(0x2), v99a(0xa0)
    0x99f: v99f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v99e(0x10000000000000000000000000000000000000000), v998(0x1)
    0x9a1: v9a1 = AND v314, v99f(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a2: v9a2(0x0) = CONST 
    0x9a6: MSTORE v9a2(0x0), v9a1
    0x9a7: v9a7(0x2) = CONST 
    0x9a9: v9a9(0x20) = CONST 
    0x9ab: MSTORE v9a9(0x20), v9a7(0x2)
    0x9ac: v9ac(0x40) = CONST 
    0x9af: v9af = SHA3 v9a2(0x0), v9ac(0x40)
    0x9b0: v9b0 = SLOAD v9af
    0x9b2: v9b2 = GT v31c, v9b0
    0x9b3: v9b3 = ISZERO v9b2
    0x9b4: v9b4(0x9bc) = CONST 
    0x9b7: JUMPI v9b4(0x9bc), v9b3

    Begin block 0x9b8
    prev=[0x997], succ=[]
    =================================
    0x9b8: v9b8(0x0) = CONST 
    0x9bb: REVERT v9b8(0x0), v9b8(0x0)

    Begin block 0x9bc
    prev=[0x997], succ=[0x9e8, 0x9ec]
    =================================
    0x9bd: v9bd(0x1) = CONST 
    0x9bf: v9bf(0xa0) = CONST 
    0x9c1: v9c1(0x2) = CONST 
    0x9c3: v9c3(0x10000000000000000000000000000000000000000) = EXP v9c1(0x2), v9bf(0xa0)
    0x9c4: v9c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c3(0x10000000000000000000000000000000000000000), v9bd(0x1)
    0x9c6: v9c6 = AND v314, v9c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x9c7: v9c7(0x0) = CONST 
    0x9cb: MSTORE v9c7(0x0), v9c6
    0x9cc: v9cc(0x3) = CONST 
    0x9ce: v9ce(0x20) = CONST 
    0x9d2: MSTORE v9ce(0x20), v9cc(0x3)
    0x9d3: v9d3(0x40) = CONST 
    0x9d7: v9d7 = SHA3 v9c7(0x0), v9d3(0x40)
    0x9d8: v9d8 = CALLER 
    0x9da: MSTORE v9c7(0x0), v9d8
    0x9dd: MSTORE v9ce(0x20), v9d7
    0x9df: v9df = SHA3 v9c7(0x0), v9d3(0x40)
    0x9e0: v9e0 = SLOAD v9df
    0x9e2: v9e2 = GT v31c, v9e0
    0x9e3: v9e3 = ISZERO v9e2
    0x9e4: v9e4(0x9ec) = CONST 
    0x9e7: JUMPI v9e4(0x9ec), v9e3

    Begin block 0x9e8
    prev=[0x9bc], succ=[]
    =================================
    0x9e8: v9e8(0x0) = CONST 
    0x9eb: REVERT v9e8(0x0), v9e8(0x0)

    Begin block 0x9ec
    prev=[0x9bc], succ=[0xa15]
    =================================
    0x9ed: v9ed(0x1) = CONST 
    0x9ef: v9ef(0xa0) = CONST 
    0x9f1: v9f1(0x2) = CONST 
    0x9f3: v9f3(0x10000000000000000000000000000000000000000) = EXP v9f1(0x2), v9ef(0xa0)
    0x9f4: v9f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f3(0x10000000000000000000000000000000000000000), v9ed(0x1)
    0x9f6: v9f6 = AND v314, v9f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f7: v9f7(0x0) = CONST 
    0x9fb: MSTORE v9f7(0x0), v9f6
    0x9fc: v9fc(0x2) = CONST 
    0x9fe: v9fe(0x20) = CONST 
    0xa00: MSTORE v9fe(0x20), v9fc(0x2)
    0xa01: va01(0x40) = CONST 
    0xa04: va04 = SHA3 v9f7(0x0), va01(0x40)
    0xa05: va05 = SLOAD va04
    0xa06: va06(0xa15) = CONST 
    0xa0b: va0b(0xffffffff) = CONST 
    0xa10: va10(0xfbd) = CONST 
    0xa13: va13(0xfbd) = AND va10(0xfbd), va0b(0xffffffff)
    0xa14: va14_0 = CALLPRIVATE va13(0xfbd), v31c, va05, va06(0xa15)

    Begin block 0xa15
    prev=[0x9ec], succ=[0xa52]
    =================================
    0xa16: va16(0x1) = CONST 
    0xa18: va18(0xa0) = CONST 
    0xa1a: va1a(0x2) = CONST 
    0xa1c: va1c(0x10000000000000000000000000000000000000000) = EXP va1a(0x2), va18(0xa0)
    0xa1d: va1d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1c(0x10000000000000000000000000000000000000000), va16(0x1)
    0xa1f: va1f = AND v314, va1d(0xffffffffffffffffffffffffffffffffffffffff)
    0xa20: va20(0x0) = CONST 
    0xa24: MSTORE va20(0x0), va1f
    0xa25: va25(0x2) = CONST 
    0xa27: va27(0x20) = CONST 
    0xa2b: MSTORE va27(0x20), va25(0x2)
    0xa2c: va2c(0x40) = CONST 
    0xa30: va30 = SHA3 va20(0x0), va2c(0x40)
    0xa34: SSTORE va30, va14_0
    0xa35: va35(0x3) = CONST 
    0xa38: MSTORE va27(0x20), va35(0x3)
    0xa3b: va3b = SHA3 va20(0x0), va2c(0x40)
    0xa3c: va3c = CALLER 
    0xa3e: MSTORE va20(0x0), va3c
    0xa40: MSTORE va27(0x20), va3b
    0xa41: va41 = SHA3 va20(0x0), va2c(0x40)
    0xa42: va42 = SLOAD va41
    0xa43: va43(0xa52) = CONST 
    0xa48: va48(0xffffffff) = CONST 
    0xa4d: va4d(0xfbd) = CONST 
    0xa50: va50(0xfbd) = AND va4d(0xfbd), va48(0xffffffff)
    0xa51: va51_0 = CALLPRIVATE va50(0xfbd), v31c, va42, va43(0xa52)

    Begin block 0xa52
    prev=[0xa15], succ=[0xa96]
    =================================
    0xa53: va53(0x1) = CONST 
    0xa55: va55(0xa0) = CONST 
    0xa57: va57(0x2) = CONST 
    0xa59: va59(0x10000000000000000000000000000000000000000) = EXP va57(0x2), va55(0xa0)
    0xa5a: va5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va59(0x10000000000000000000000000000000000000000), va53(0x1)
    0xa5d: va5d = AND v314, va5a(0xffffffffffffffffffffffffffffffffffffffff)
    0xa5e: va5e(0x0) = CONST 
    0xa62: MSTORE va5e(0x0), va5d
    0xa63: va63(0x3) = CONST 
    0xa65: va65(0x20) = CONST 
    0xa69: MSTORE va65(0x20), va63(0x3)
    0xa6a: va6a(0x40) = CONST 
    0xa6e: va6e = SHA3 va5e(0x0), va6a(0x40)
    0xa6f: va6f = CALLER 
    0xa71: MSTORE va5e(0x0), va6f
    0xa73: MSTORE va65(0x20), va6e
    0xa76: va76 = SHA3 va5e(0x0), va6a(0x40)
    0xa7a: SSTORE va76, va51_0
    0xa7d: va7d = AND v319, va5a(0xffffffffffffffffffffffffffffffffffffffff)
    0xa7f: MSTORE va5e(0x0), va7d
    0xa80: va80(0x2) = CONST 
    0xa84: MSTORE va65(0x20), va80(0x2)
    0xa85: va85 = SHA3 va5e(0x0), va6a(0x40)
    0xa86: va86 = SLOAD va85
    0xa87: va87(0xa96) = CONST 
    0xa8c: va8c(0xffffffff) = CONST 
    0xa91: va91(0xfb0) = CONST 
    0xa94: va94(0xfb0) = AND va91(0xfb0), va8c(0xffffffff)
    0xa95: va95_0 = CALLPRIVATE va94(0xfb0), v31c, va86, va87(0xa96)

    Begin block 0xa96
    prev=[0xa52], succ=[0x1311d]
    =================================
    0xa97: va97(0x1) = CONST 
    0xa99: va99(0xa0) = CONST 
    0xa9b: va9b(0x2) = CONST 
    0xa9d: va9d(0x10000000000000000000000000000000000000000) = EXP va9b(0x2), va99(0xa0)
    0xa9e: va9e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9d(0x10000000000000000000000000000000000000000), va97(0x1)
    0xaa1: vaa1 = AND v319, va9e(0xffffffffffffffffffffffffffffffffffffffff)
    0xaa2: vaa2(0x0) = CONST 
    0xaa6: MSTORE vaa2(0x0), vaa1
    0xaa7: vaa7(0x2) = CONST 
    0xaa9: vaa9(0x20) = CONST 
    0xaad: MSTORE vaa9(0x20), vaa7(0x2)
    0xaae: vaae(0x40) = CONST 
    0xab3: vab3 = SHA3 vaa2(0x0), vaae(0x40)
    0xab7: SSTORE vab3, va95_0
    0xab9: vab9 = MLOAD vaae(0x40)
    0xabc: MSTORE vab9, v31c
    0xabe: vabe = MLOAD vaae(0x40)
    0xac3: vac3 = AND v314, va9e(0xffffffffffffffffffffffffffffffffffffffff)
    0xac5: vac5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xaea: vaea = SUB vab9, vabe
    0xaeb: vaeb = ADD vaea, vaa9(0x20)
    0xaed: LOG3 vabe, vaeb, vac5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vac3, vaa1
    0xaef: vaef(0x1) = CONST 
    0xaf7: JUMP v305(0x1311d)

    Begin block 0x1311d
    prev=[0xa96], succ=[]
    =================================
    0x1311e: v1311e(0x40) = CONST 
    0x13121: v13121 = MLOAD v1311e(0x40)
    0x13123: v13123 = ISZERO vaef(0x1)
    0x13124: v13124 = ISZERO v13123
    0x13126: MSTORE v13121, v13124
    0x13127: v13127 = MLOAD v1311e(0x40)
    0x1312b: v1312b = SUB v13121, v13127
    0x1312c: v1312c(0x20) = CONST 
    0x1312e: v1312e = ADD v1312c(0x20), v1312b
    0x13130: RETURN v13127, v1312e

}

function decimals()() public {
    Begin block 0x321
    prev=[], succ=[0x329, 0x32d]
    =================================
    0x322: v322 = CALLVALUE 
    0x324: v324 = ISZERO v322
    0x325: v325(0x32d) = CONST 
    0x328: JUMPI v325(0x32d), v324

    Begin block 0x329
    prev=[0x321], succ=[]
    =================================
    0x329: v329(0x0) = CONST 
    0x32c: REVERT v329(0x0), v329(0x0)

    Begin block 0x32d
    prev=[0x321], succ=[0xaf8]
    =================================
    0x32f: v32f(0x13150) = CONST 
    0x332: v332(0xaf8) = CONST 
    0x335: JUMP v332(0xaf8)

    Begin block 0xaf8
    prev=[0x32d], succ=[0x13150]
    =================================
    0xaf9: vaf9(0x12) = CONST 
    0xafc: JUMP v32f(0x13150)

    Begin block 0x13150
    prev=[0xaf8], succ=[]
    =================================
    0x13151: v13151(0x40) = CONST 
    0x13154: v13154 = MLOAD v13151(0x40)
    0x13157: MSTORE v13154, vaf9(0x12)
    0x13158: v13158 = MLOAD v13151(0x40)
    0x1315c: v1315c = SUB v13154, v13158
    0x1315d: v1315d(0x20) = CONST 
    0x1315f: v1315f = ADD v1315d(0x20), v1315c
    0x13161: RETURN v13158, v1315f

}

function withdraw()() public {
    Begin block 0x336
    prev=[], succ=[0x33e, 0x342]
    =================================
    0x337: v337 = CALLVALUE 
    0x339: v339 = ISZERO v337
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x336], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x336], succ=[0x13181]
    =================================
    0x344: v344(0x13181) = CONST 
    0x347: v347(0xafd) = CONST 
    0x34a: CALLPRIVATE v347(0xafd), v344(0x13181)

    Begin block 0x13181
    prev=[0x342], succ=[]
    =================================
    0x13182: STOP 

}

function burn(uint256)() public {
    Begin block 0x34d
    prev=[], succ=[0x355, 0x359]
    =================================
    0x34e: v34e = CALLVALUE 
    0x350: v350 = ISZERO v34e
    0x351: v351(0x359) = CONST 
    0x354: JUMPI v351(0x359), v350

    Begin block 0x355
    prev=[0x34d], succ=[]
    =================================
    0x355: v355(0x0) = CONST 
    0x358: REVERT v355(0x0), v355(0x0)

    Begin block 0x359
    prev=[0x34d], succ=[0xb5f]
    =================================
    0x35b: v35b(0x131a2) = CONST 
    0x35e: v35e(0x4) = CONST 
    0x360: v360 = CALLDATALOAD v35e(0x4)
    0x361: v361(0xb5f) = CONST 
    0x364: JUMP v361(0xb5f)

    Begin block 0xb5f
    prev=[0x359], succ=[0xb75, 0xb79]
    =================================
    0xb60: vb60(0x1) = CONST 
    0xb62: vb62 = SLOAD vb60(0x1)
    0xb63: vb63(0x0) = CONST 
    0xb66: vb66(0x1) = CONST 
    0xb68: vb68(0xa0) = CONST 
    0xb6a: vb6a(0x2) = CONST 
    0xb6c: vb6c(0x10000000000000000000000000000000000000000) = EXP vb6a(0x2), vb68(0xa0)
    0xb6d: vb6d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb6c(0x10000000000000000000000000000000000000000), vb66(0x1)
    0xb6e: vb6e = AND vb6d(0xffffffffffffffffffffffffffffffffffffffff), vb62
    0xb6f: vb6f = CALLER 
    0xb70: vb70 = EQ vb6f, vb6e
    0xb71: vb71(0xb79) = CONST 
    0xb74: JUMPI vb71(0xb79), vb70

    Begin block 0xb75
    prev=[0xb5f], succ=[]
    =================================
    0xb75: vb75(0x0) = CONST 
    0xb78: REVERT vb75(0x0), vb75(0x0)

    Begin block 0xb79
    prev=[0xb5f], succ=[0xb91, 0xb95]
    =================================
    0xb7a: vb7a = CALLER 
    0xb7b: vb7b(0x0) = CONST 
    0xb7f: MSTORE vb7b(0x0), vb7a
    0xb80: vb80(0x2) = CONST 
    0xb82: vb82(0x20) = CONST 
    0xb84: MSTORE vb82(0x20), vb80(0x2)
    0xb85: vb85(0x40) = CONST 
    0xb88: vb88 = SHA3 vb7b(0x0), vb85(0x40)
    0xb89: vb89 = SLOAD vb88
    0xb8b: vb8b = GT v360, vb89
    0xb8c: vb8c = ISZERO vb8b
    0xb8d: vb8d(0xb95) = CONST 
    0xb90: JUMPI vb8d(0xb95), vb8c

    Begin block 0xb91
    prev=[0xb79], succ=[]
    =================================
    0xb91: vb91(0x0) = CONST 
    0xb94: REVERT vb91(0x0), vb91(0x0)

    Begin block 0xb95
    prev=[0xb79], succ=[0x15cee]
    =================================
    0xb97: vb97 = CALLER 
    0xb98: vb98(0x0) = CONST 
    0xb9c: MSTORE vb98(0x0), vb97
    0xb9d: vb9d(0x2) = CONST 
    0xb9f: vb9f(0x20) = CONST 
    0xba1: MSTORE vb9f(0x20), vb9d(0x2)
    0xba2: vba2(0x40) = CONST 
    0xba5: vba5 = SHA3 vb98(0x0), vba2(0x40)
    0xba6: vba6 = SLOAD vba5
    0xba7: vba7(0x15cee) = CONST 
    0xbac: vbac(0xffffffff) = CONST 
    0xbb1: vbb1(0xfbd) = CONST 
    0xbb4: vbb4(0xfbd) = AND vbb1(0xfbd), vbac(0xffffffff)
    0xbb5: vbb5_0 = CALLPRIVATE vbb4(0xfbd), v360, vba6, vba7(0x15cee)

    Begin block 0x15cee
    prev=[0xb95], succ=[0x15fab]
    =================================
    0x15cef: v15cef(0x1) = CONST 
    0x15cf1: v15cf1(0xa0) = CONST 
    0x15cf3: v15cf3(0x2) = CONST 
    0x15cf5: v15cf5(0x10000000000000000000000000000000000000000) = EXP v15cf3(0x2), v15cf1(0xa0)
    0x15cf6: v15cf6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15cf5(0x10000000000000000000000000000000000000000), v15cef(0x1)
    0x15cf8: v15cf8 = AND vb97, v15cf6(0xffffffffffffffffffffffffffffffffffffffff)
    0x15cf9: v15cf9(0x0) = CONST 
    0x15cfd: MSTORE v15cf9(0x0), v15cf8
    0x15cfe: v15cfe(0x2) = CONST 
    0x15d00: v15d00(0x20) = CONST 
    0x15d02: MSTORE v15d00(0x20), v15cfe(0x2)
    0x15d03: v15d03(0x40) = CONST 
    0x15d06: v15d06 = SHA3 v15cf9(0x0), v15d03(0x40)
    0x15d07: SSTORE v15d06, vbb5_0
    0x15d08: v15d08(0x5) = CONST 
    0x15d0a: v15d0a = SLOAD v15d08(0x5)
    0x15d0b: v15d0b(0x15fab) = CONST 
    0x15d10: v15d10(0xffffffff) = CONST 
    0x15d15: v15d15(0xfbd) = CONST 
    0x15d18: v15d18(0xfbd) = AND v15d15(0xfbd), v15d10(0xffffffff)
    0x15d19: v15d19_0 = CALLPRIVATE v15d18(0xfbd), v360, v15d0a, v15d0b(0x15fab)

    Begin block 0x15fab
    prev=[0x15cee], succ=[0x15fe0]
    =================================
    0x15fac: v15fac(0x5) = CONST 
    0x15fae: SSTORE v15fac(0x5), v15d19_0
    0x15faf: v15faf(0x8) = CONST 
    0x15fb1: v15fb1 = SLOAD v15faf(0x8)
    0x15fb2: v15fb2(0x15fe0) = CONST 
    0x15fb7: v15fb7(0xffffffff) = CONST 
    0x15fbc: v15fbc(0xfbd) = CONST 
    0x15fbf: v15fbf(0xfbd) = AND v15fbc(0xfbd), v15fb7(0xffffffff)
    0x15fc0: v15fc0_0 = CALLPRIVATE v15fbf(0xfbd), v360, v15fb1, v15fb2(0x15fe0)

    Begin block 0x15fe0
    prev=[0x15fab], succ=[0x131a2]
    =================================
    0x15fe1: v15fe1(0x8) = CONST 
    0x15fe3: SSTORE v15fe1(0x8), v15fc0_0
    0x15fe4: v15fe4(0x40) = CONST 
    0x15fe7: v15fe7 = MLOAD v15fe4(0x40)
    0x15fea: MSTORE v15fe7, v360
    0x15fec: v15fec = MLOAD v15fe4(0x40)
    0x15fed: v15fed(0x1) = CONST 
    0x15fef: v15fef(0xa0) = CONST 
    0x15ff1: v15ff1(0x2) = CONST 
    0x15ff3: v15ff3(0x10000000000000000000000000000000000000000) = EXP v15ff1(0x2), v15fef(0xa0)
    0x15ff4: v15ff4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15ff3(0x10000000000000000000000000000000000000000), v15fed(0x1)
    0x15ff6: v15ff6 = AND vb97, v15ff4(0xffffffffffffffffffffffffffffffffffffffff)
    0x15ff8: v15ff8(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1601d: v1601d = SUB v15fe7, v15fec
    0x1601e: v1601e(0x20) = CONST 
    0x16020: v16020 = ADD v1601e(0x20), v1601d
    0x16022: LOG2 v15fec, v16020, v15ff8(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v15ff6
    0x16025: JUMP v35b(0x131a2)

    Begin block 0x131a2
    prev=[0x15fe0], succ=[]
    =================================
    0x131a3: STOP 

}

function buyToken(address,uint256)() public {
    Begin block 0x365
    prev=[], succ=[0x36d, 0x371]
    =================================
    0x366: v366 = CALLVALUE 
    0x368: v368 = ISZERO v366
    0x369: v369(0x371) = CONST 
    0x36c: JUMPI v369(0x371), v368

    Begin block 0x36d
    prev=[0x365], succ=[]
    =================================
    0x36d: v36d(0x0) = CONST 
    0x370: REVERT v36d(0x0), v36d(0x0)

    Begin block 0x371
    prev=[0x365], succ=[0x131c3]
    =================================
    0x373: v373(0x131c3) = CONST 
    0x376: v376(0x1) = CONST 
    0x378: v378(0xa0) = CONST 
    0x37a: v37a(0x2) = CONST 
    0x37c: v37c(0x10000000000000000000000000000000000000000) = EXP v37a(0x2), v378(0xa0)
    0x37d: v37d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37c(0x10000000000000000000000000000000000000000), v376(0x1)
    0x37e: v37e(0x4) = CONST 
    0x380: v380 = CALLDATALOAD v37e(0x4)
    0x381: v381 = AND v380, v37d(0xffffffffffffffffffffffffffffffffffffffff)
    0x382: v382(0x24) = CONST 
    0x384: v384 = CALLDATALOAD v382(0x24)
    0x385: v385(0x658) = CONST 
    0x388: CALLPRIVATE v385(0x658), v384, v381, v373(0x131c3)

    Begin block 0x131c3
    prev=[0x371], succ=[]
    =================================
    0x131c4: STOP 

}

function balanceOf(address)() public {
    Begin block 0x389
    prev=[], succ=[0x391, 0x395]
    =================================
    0x38a: v38a = CALLVALUE 
    0x38c: v38c = ISZERO v38a
    0x38d: v38d(0x395) = CONST 
    0x390: JUMPI v38d(0x395), v38c

    Begin block 0x391
    prev=[0x389], succ=[]
    =================================
    0x391: v391(0x0) = CONST 
    0x394: REVERT v391(0x0), v391(0x0)

    Begin block 0x395
    prev=[0x389], succ=[0xc3e]
    =================================
    0x397: v397(0x131e4) = CONST 
    0x39a: v39a(0x1) = CONST 
    0x39c: v39c(0xa0) = CONST 
    0x39e: v39e(0x2) = CONST 
    0x3a0: v3a0(0x10000000000000000000000000000000000000000) = EXP v39e(0x2), v39c(0xa0)
    0x3a1: v3a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a0(0x10000000000000000000000000000000000000000), v39a(0x1)
    0x3a2: v3a2(0x4) = CONST 
    0x3a4: v3a4 = CALLDATALOAD v3a2(0x4)
    0x3a5: v3a5 = AND v3a4, v3a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a6: v3a6(0xc3e) = CONST 
    0x3a9: JUMP v3a6(0xc3e)

    Begin block 0xc3e
    prev=[0x395], succ=[0x131e4]
    =================================
    0xc3f: vc3f(0x1) = CONST 
    0xc41: vc41(0xa0) = CONST 
    0xc43: vc43(0x2) = CONST 
    0xc45: vc45(0x10000000000000000000000000000000000000000) = EXP vc43(0x2), vc41(0xa0)
    0xc46: vc46(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc45(0x10000000000000000000000000000000000000000), vc3f(0x1)
    0xc47: vc47 = AND vc46(0xffffffffffffffffffffffffffffffffffffffff), v3a5
    0xc48: vc48(0x0) = CONST 
    0xc4c: MSTORE vc48(0x0), vc47
    0xc4d: vc4d(0x2) = CONST 
    0xc4f: vc4f(0x20) = CONST 
    0xc51: MSTORE vc4f(0x20), vc4d(0x2)
    0xc52: vc52(0x40) = CONST 
    0xc55: vc55 = SHA3 vc48(0x0), vc52(0x40)
    0xc56: vc56 = SLOAD vc55
    0xc58: JUMP v397(0x131e4)

    Begin block 0x131e4
    prev=[0xc3e], succ=[]
    =================================
    0x131e5: v131e5(0x40) = CONST 
    0x131e8: v131e8 = MLOAD v131e5(0x40)
    0x131eb: MSTORE v131e8, vc56
    0x131ec: v131ec = MLOAD v131e5(0x40)
    0x131f0: v131f0 = SUB v131e8, v131ec
    0x131f1: v131f1(0x20) = CONST 
    0x131f3: v131f3 = ADD v131f1(0x20), v131f0
    0x131f5: RETURN v131ec, v131f3

}

function burnFrom(uint256,address)() public {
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
    prev=[0x3aa], succ=[0xc59]
    =================================
    0x3b8: v3b8(0x13215) = CONST 
    0x3bb: v3bb(0x4) = CONST 
    0x3bd: v3bd = CALLDATALOAD v3bb(0x4)
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6(0x24) = CONST 
    0x3c8: v3c8 = CALLDATALOAD v3c6(0x24)
    0x3c9: v3c9 = AND v3c8, v3c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ca: v3ca(0xc59) = CONST 
    0x3cd: JUMP v3ca(0xc59)

    Begin block 0xc59
    prev=[0x3b6], succ=[0xc6c, 0xc70]
    =================================
    0xc5a: vc5a(0x1) = CONST 
    0xc5c: vc5c = SLOAD vc5a(0x1)
    0xc5d: vc5d(0x1) = CONST 
    0xc5f: vc5f(0xa0) = CONST 
    0xc61: vc61(0x2) = CONST 
    0xc63: vc63(0x10000000000000000000000000000000000000000) = EXP vc61(0x2), vc5f(0xa0)
    0xc64: vc64(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc63(0x10000000000000000000000000000000000000000), vc5d(0x1)
    0xc65: vc65 = AND vc64(0xffffffffffffffffffffffffffffffffffffffff), vc5c
    0xc66: vc66 = CALLER 
    0xc67: vc67 = EQ vc66, vc65
    0xc68: vc68(0xc70) = CONST 
    0xc6b: JUMPI vc68(0xc70), vc67

    Begin block 0xc6c
    prev=[0xc59], succ=[]
    =================================
    0xc6c: vc6c(0x0) = CONST 
    0xc6f: REVERT vc6c(0x0), vc6c(0x0)

    Begin block 0xc70
    prev=[0xc59], succ=[0xc91, 0xc95]
    =================================
    0xc71: vc71(0x1) = CONST 
    0xc73: vc73(0xa0) = CONST 
    0xc75: vc75(0x2) = CONST 
    0xc77: vc77(0x10000000000000000000000000000000000000000) = EXP vc75(0x2), vc73(0xa0)
    0xc78: vc78(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc77(0x10000000000000000000000000000000000000000), vc71(0x1)
    0xc7a: vc7a = AND v3c9, vc78(0xffffffffffffffffffffffffffffffffffffffff)
    0xc7b: vc7b(0x0) = CONST 
    0xc7f: MSTORE vc7b(0x0), vc7a
    0xc80: vc80(0x2) = CONST 
    0xc82: vc82(0x20) = CONST 
    0xc84: MSTORE vc82(0x20), vc80(0x2)
    0xc85: vc85(0x40) = CONST 
    0xc88: vc88 = SHA3 vc7b(0x0), vc85(0x40)
    0xc89: vc89 = SLOAD vc88
    0xc8b: vc8b = GT v3bd, vc89
    0xc8c: vc8c = ISZERO vc8b
    0xc8d: vc8d(0xc95) = CONST 
    0xc90: JUMPI vc8d(0xc95), vc8c

    Begin block 0xc91
    prev=[0xc70], succ=[]
    =================================
    0xc91: vc91(0x0) = CONST 
    0xc94: REVERT vc91(0x0), vc91(0x0)

    Begin block 0xc95
    prev=[0xc70], succ=[0x15dd3]
    =================================
    0xc96: vc96(0x1) = CONST 
    0xc98: vc98(0xa0) = CONST 
    0xc9a: vc9a(0x2) = CONST 
    0xc9c: vc9c(0x10000000000000000000000000000000000000000) = EXP vc9a(0x2), vc98(0xa0)
    0xc9d: vc9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc9c(0x10000000000000000000000000000000000000000), vc96(0x1)
    0xc9f: vc9f = AND v3c9, vc9d(0xffffffffffffffffffffffffffffffffffffffff)
    0xca0: vca0(0x0) = CONST 
    0xca4: MSTORE vca0(0x0), vc9f
    0xca5: vca5(0x2) = CONST 
    0xca7: vca7(0x20) = CONST 
    0xca9: MSTORE vca7(0x20), vca5(0x2)
    0xcaa: vcaa(0x40) = CONST 
    0xcad: vcad = SHA3 vca0(0x0), vcaa(0x40)
    0xcae: vcae = SLOAD vcad
    0xcaf: vcaf(0x15dd3) = CONST 
    0xcb4: vcb4(0xffffffff) = CONST 
    0xcb9: vcb9(0xfbd) = CONST 
    0xcbc: vcbc(0xfbd) = AND vcb9(0xfbd), vcb4(0xffffffff)
    0xcbd: vcbd_0 = CALLPRIVATE vcbc(0xfbd), v3bd, vcae, vcaf(0x15dd3)

    Begin block 0x15dd3
    prev=[0xc95], succ=[0x15eac]
    =================================
    0x15dd4: v15dd4(0x1) = CONST 
    0x15dd6: v15dd6(0xa0) = CONST 
    0x15dd8: v15dd8(0x2) = CONST 
    0x15dda: v15dda(0x10000000000000000000000000000000000000000) = EXP v15dd8(0x2), v15dd6(0xa0)
    0x15ddb: v15ddb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15dda(0x10000000000000000000000000000000000000000), v15dd4(0x1)
    0x15ddd: v15ddd = AND v3c9, v15ddb(0xffffffffffffffffffffffffffffffffffffffff)
    0x15dde: v15dde(0x0) = CONST 
    0x15de2: MSTORE v15dde(0x0), v15ddd
    0x15de3: v15de3(0x2) = CONST 
    0x15de5: v15de5(0x20) = CONST 
    0x15de7: MSTORE v15de5(0x20), v15de3(0x2)
    0x15de8: v15de8(0x40) = CONST 
    0x15deb: v15deb = SHA3 v15dde(0x0), v15de8(0x40)
    0x15dec: SSTORE v15deb, vcbd_0
    0x15ded: v15ded(0x5) = CONST 
    0x15def: v15def = SLOAD v15ded(0x5)
    0x15df0: v15df0(0x15eac) = CONST 
    0x15df5: v15df5(0xffffffff) = CONST 
    0x15dfa: v15dfa(0xfbd) = CONST 
    0x15dfd: v15dfd(0xfbd) = AND v15dfa(0xfbd), v15df5(0xffffffff)
    0x15dfe: v15dfe_0 = CALLPRIVATE v15dfd(0xfbd), v3bd, v15def, v15df0(0x15eac)

    Begin block 0x15eac
    prev=[0x15dd3], succ=[0x15ee1]
    =================================
    0x15ead: v15ead(0x5) = CONST 
    0x15eaf: SSTORE v15ead(0x5), v15dfe_0
    0x15eb0: v15eb0(0x8) = CONST 
    0x15eb2: v15eb2 = SLOAD v15eb0(0x8)
    0x15eb3: v15eb3(0x15ee1) = CONST 
    0x15eb8: v15eb8(0xffffffff) = CONST 
    0x15ebd: v15ebd(0xfbd) = CONST 
    0x15ec0: v15ec0(0xfbd) = AND v15ebd(0xfbd), v15eb8(0xffffffff)
    0x15ec1: v15ec1_0 = CALLPRIVATE v15ec0(0xfbd), v3bd, v15eb2, v15eb3(0x15ee1)

    Begin block 0x15ee1
    prev=[0x15eac], succ=[0x13215]
    =================================
    0x15ee2: v15ee2(0x8) = CONST 
    0x15ee4: SSTORE v15ee2(0x8), v15ec1_0
    0x15ee5: v15ee5(0x40) = CONST 
    0x15ee8: v15ee8 = MLOAD v15ee5(0x40)
    0x15eeb: MSTORE v15ee8, v3bd
    0x15eed: v15eed = MLOAD v15ee5(0x40)
    0x15eee: v15eee(0x1) = CONST 
    0x15ef0: v15ef0(0xa0) = CONST 
    0x15ef2: v15ef2(0x2) = CONST 
    0x15ef4: v15ef4(0x10000000000000000000000000000000000000000) = EXP v15ef2(0x2), v15ef0(0xa0)
    0x15ef5: v15ef5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15ef4(0x10000000000000000000000000000000000000000), v15eee(0x1)
    0x15ef7: v15ef7 = AND v3c9, v15ef5(0xffffffffffffffffffffffffffffffffffffffff)
    0x15ef9: v15ef9(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x15f1e: v15f1e = SUB v15ee8, v15eed
    0x15f1f: v15f1f(0x20) = CONST 
    0x15f21: v15f21 = ADD v15f1f(0x20), v15f1e
    0x15f23: LOG2 v15eed, v15f21, v15ef9(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v15ef7
    0x15f26: JUMP v3b8(0x13215)

    Begin block 0x13215
    prev=[0x15ee1], succ=[]
    =================================
    0x13216: STOP 

}

function symbol()() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d1: v3d1 = ISZERO v3cf
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3ce], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3ce], succ=[0xcbe]
    =================================
    0x3dc: v3dc(0x13236) = CONST 
    0x3df: v3df(0xcbe) = CONST 
    0x3e2: JUMP v3df(0xcbe)

    Begin block 0xcbe
    prev=[0x3da], succ=[0x13236]
    =================================
    0xcbf: vcbf(0x40) = CONST 
    0xcc2: vcc2 = MLOAD vcbf(0x40)
    0xcc5: vcc5 = ADD vcbf(0x40), vcc2
    0xcc8: MSTORE vcbf(0x40), vcc5
    0xcc9: vcc9(0x3) = CONST 
    0xccc: MSTORE vcc2, vcc9(0x3)
    0xccd: vccd(0x4643430000000000000000000000000000000000000000000000000000000000) = CONST 
    0xcee: vcee(0x20) = CONST 
    0xcf1: vcf1 = ADD vcc2, vcee(0x20)
    0xcf2: MSTORE vcf1, vccd(0x4643430000000000000000000000000000000000000000000000000000000000)
    0xcf4: JUMP v3dc(0x13236)

    Begin block 0x13236
    prev=[0xcbe], succ=[0x2240x3ce]
    =================================
    0x13237: v13237(0x40) = CONST 
    0x1323a: v1323a = MLOAD v13237(0x40)
    0x1323b: v1323b(0x20) = CONST 
    0x1323f: MSTORE v1323a, v1323b(0x20)
    0x13241: v13241 = MLOAD vcc2
    0x13244: v13244 = ADD v1323a, v1323b(0x20)
    0x13245: MSTORE v13244, v13241
    0x13247: v13247 = MLOAD vcc2
    0x1324e: v1324e = ADD v1323a, v13237(0x40)
    0x13251: v13251 = ADD vcc2, v1323b(0x20)
    0x13256: v13256(0x0) = CONST 
    0x15a2c: v15a2c(0x224) = CONST 
    0x15a4c: JUMP v15a2c(0x224)

    Begin block 0x2240x3ce
    prev=[0x13236, 0x22d0x3ce], succ=[0x22d0x3ce, 0x23c0x3ce]
    =================================
    0x2240x3ce_0x0: v2243ce_0 = PHI v13256(0x0), v3ce237
    0x2270x3ce: v3ce227 = LT v2243ce_0, v13247
    0x2280x3ce: v3ce228 = ISZERO v3ce227
    0x2290x3ce: v3ce229(0x23c) = CONST 
    0x22c0x3ce: JUMPI v3ce229(0x23c), v3ce228

    Begin block 0x22d0x3ce
    prev=[0x2240x3ce], succ=[0x2240x3ce]
    =================================
    0x22d0x3ce_0x0: v22d3ce_0 = PHI v13256(0x0), v3ce237
    0x22f0x3ce: v3ce22f = ADD v22d3ce_0, v13251
    0x2300x3ce: v3ce230 = MLOAD v3ce22f
    0x2330x3ce: v3ce233 = ADD v22d3ce_0, v1324e
    0x2340x3ce: MSTORE v3ce233, v3ce230
    0x2350x3ce: v3ce235(0x20) = CONST 
    0x2370x3ce: v3ce237 = ADD v3ce235(0x20), v22d3ce_0
    0x2380x3ce: v3ce238(0x224) = CONST 
    0x23b0x3ce: JUMP v3ce238(0x224)

    Begin block 0x23c0x3ce
    prev=[0x2240x3ce], succ=[0x2690x3ce, 0x2500x3ce]
    =================================
    0x2450x3ce: v3ce245 = ADD v13247, v1324e
    0x2470x3ce: v3ce247(0x1f) = CONST 
    0x2490x3ce: v3ce249 = AND v3ce247(0x1f), v13247
    0x24b0x3ce: v3ce24b = ISZERO v3ce249
    0x24c0x3ce: v3ce24c(0x269) = CONST 
    0x24f0x3ce: JUMPI v3ce24c(0x269), v3ce24b

    Begin block 0x2690x3ce
    prev=[0x2500x3ce, 0x23c0x3ce], succ=[]
    =================================
    0x2690x3ce_0x1: v2693ce_1 = PHI v3ce266, v3ce245
    0x26f0x3ce: v3ce26f(0x40) = CONST 
    0x2710x3ce: v3ce271 = MLOAD v3ce26f(0x40)
    0x2740x3ce: v3ce274 = SUB v2693ce_1, v3ce271
    0x2760x3ce: RETURN v3ce271, v3ce274

    Begin block 0x2500x3ce
    prev=[0x23c0x3ce], succ=[0x2690x3ce]
    =================================
    0x2520x3ce: v3ce252 = SUB v3ce245, v3ce249
    0x2540x3ce: v3ce254 = MLOAD v3ce252
    0x2550x3ce: v3ce255(0x1) = CONST 
    0x2580x3ce: v3ce258(0x20) = CONST 
    0x25a0x3ce: v3ce25a = SUB v3ce258(0x20), v3ce249
    0x25b0x3ce: v3ce25b(0x100) = CONST 
    0x25e0x3ce: v3ce25e = EXP v3ce25b(0x100), v3ce25a
    0x25f0x3ce: v3ce25f = SUB v3ce25e, v3ce255(0x1)
    0x2600x3ce: v3ce260 = NOT v3ce25f
    0x2610x3ce: v3ce261 = AND v3ce260, v3ce254
    0x2630x3ce: MSTORE v3ce252, v3ce261
    0x2640x3ce: v3ce264(0x20) = CONST 
    0x2660x3ce: v3ce266 = ADD v3ce264(0x20), v3ce252
    0x33f80x3ce: v3ce33f8(0x269) = CONST 
    0x34180x3ce: JUMP v3ce33f8(0x269)

}

function finishDistribution()() public {
    Begin block 0x3e3
    prev=[], succ=[0x3eb, 0x3ef]
    =================================
    0x3e4: v3e4 = CALLVALUE 
    0x3e6: v3e6 = ISZERO v3e4
    0x3e7: v3e7(0x3ef) = CONST 
    0x3ea: JUMPI v3e7(0x3ef), v3e6

    Begin block 0x3eb
    prev=[0x3e3], succ=[]
    =================================
    0x3eb: v3eb(0x0) = CONST 
    0x3ee: REVERT v3eb(0x0), v3eb(0x0)

    Begin block 0x3ef
    prev=[0x3e3], succ=[0xcf5]
    =================================
    0x3f1: v3f1(0x15a6c) = CONST 
    0x3f4: v3f4(0xcf5) = CONST 
    0x3f7: JUMP v3f4(0xcf5)

    Begin block 0xcf5
    prev=[0x3ef], succ=[0xd0b, 0xd0f]
    =================================
    0xcf6: vcf6(0x1) = CONST 
    0xcf8: vcf8 = SLOAD vcf6(0x1)
    0xcf9: vcf9(0x0) = CONST 
    0xcfc: vcfc(0x1) = CONST 
    0xcfe: vcfe(0xa0) = CONST 
    0xd00: vd00(0x2) = CONST 
    0xd02: vd02(0x10000000000000000000000000000000000000000) = EXP vd00(0x2), vcfe(0xa0)
    0xd03: vd03(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd02(0x10000000000000000000000000000000000000000), vcfc(0x1)
    0xd04: vd04 = AND vd03(0xffffffffffffffffffffffffffffffffffffffff), vcf8
    0xd05: vd05 = CALLER 
    0xd06: vd06 = EQ vd05, vd04
    0xd07: vd07(0xd0f) = CONST 
    0xd0a: JUMPI vd07(0xd0f), vd06

    Begin block 0xd0b
    prev=[0xcf5], succ=[]
    =================================
    0xd0b: vd0b(0x0) = CONST 
    0xd0e: REVERT vd0b(0x0), vd0b(0x0)

    Begin block 0xd0f
    prev=[0xcf5], succ=[0xd1b, 0xd1f]
    =================================
    0xd10: vd10(0xa) = CONST 
    0xd12: vd12 = SLOAD vd10(0xa)
    0xd13: vd13(0xff) = CONST 
    0xd15: vd15 = AND vd13(0xff), vd12
    0xd16: vd16 = ISZERO vd15
    0xd17: vd17(0xd1f) = CONST 
    0xd1a: JUMPI vd17(0xd1f), vd16

    Begin block 0xd1b
    prev=[0xd0f], succ=[]
    =================================
    0xd1b: vd1b(0x0) = CONST 
    0xd1e: REVERT vd1b(0x0), vd1b(0x0)

    Begin block 0xd1f
    prev=[0xd0f], succ=[0x15a6c]
    =================================
    0xd20: vd20(0xa) = CONST 
    0xd23: vd23 = SLOAD vd20(0xa)
    0xd24: vd24(0xff) = CONST 
    0xd26: vd26(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vd24(0xff)
    0xd27: vd27 = AND vd26(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vd23
    0xd28: vd28(0x1) = CONST 
    0xd2a: vd2a = OR vd28(0x1), vd27
    0xd2c: SSTORE vd20(0xa), vd2a
    0xd2d: vd2d(0x40) = CONST 
    0xd2f: vd2f = MLOAD vd2d(0x40)
    0xd30: vd30(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0xd52: vd52(0x0) = CONST 
    0xd55: LOG1 vd2f, vd52(0x0), vd30(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0xd57: vd57(0x1) = CONST 
    0xd5a: JUMP v3f1(0x15a6c)

    Begin block 0x15a6c
    prev=[0xd1f], succ=[]
    =================================
    0x15a6d: v15a6d(0x40) = CONST 
    0x15a70: v15a70 = MLOAD v15a6d(0x40)
    0x15a72: v15a72 = ISZERO vd57(0x1)
    0x15a73: v15a73 = ISZERO v15a72
    0x15a75: MSTORE v15a70, v15a73
    0x15a76: v15a76 = MLOAD v15a6d(0x40)
    0x15a7a: v15a7a = SUB v15a70, v15a76
    0x15a7b: v15a7b(0x20) = CONST 
    0x15a7d: v15a7d = ADD v15a7b(0x20), v15a7a
    0x15a7f: RETURN v15a76, v15a7d

}

function transfer(address,uint256)() public {
    Begin block 0x3f8
    prev=[], succ=[0x400, 0x404]
    =================================
    0x3f9: v3f9 = CALLVALUE 
    0x3fb: v3fb = ISZERO v3f9
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3f8], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3f8], succ=[0xd5b]
    =================================
    0x406: v406(0x15a9f) = CONST 
    0x409: v409(0x1) = CONST 
    0x40b: v40b(0xa0) = CONST 
    0x40d: v40d(0x2) = CONST 
    0x40f: v40f(0x10000000000000000000000000000000000000000) = EXP v40d(0x2), v40b(0xa0)
    0x410: v410(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40f(0x10000000000000000000000000000000000000000), v409(0x1)
    0x411: v411(0x4) = CONST 
    0x413: v413 = CALLDATALOAD v411(0x4)
    0x414: v414 = AND v413, v410(0xffffffffffffffffffffffffffffffffffffffff)
    0x415: v415(0x24) = CONST 
    0x417: v417 = CALLDATALOAD v415(0x24)
    0x418: v418(0xd5b) = CONST 
    0x41b: JUMP v418(0xd5b)

    Begin block 0xd5b
    prev=[0x404], succ=[0xd69, 0xd6a]
    =================================
    0xd5c: vd5c(0x0) = CONST 
    0xd5e: vd5e(0x40) = CONST 
    0xd60: vd60(0x44) = CONST 
    0xd62: vd62 = CALLDATASIZE 
    0xd63: vd63 = LT vd62, vd60(0x44)
    0xd64: vd64 = ISZERO vd63
    0xd65: vd65(0xd6a) = CONST 
    0xd68: JUMPI vd65(0xd6a), vd64

    Begin block 0xd69
    prev=[0xd5b], succ=[]
    =================================
    0xd69: THROW 

    Begin block 0xd6a
    prev=[0xd5b], succ=[0xd7b, 0xd7f]
    =================================
    0xd6b: vd6b(0x1) = CONST 
    0xd6d: vd6d(0xa0) = CONST 
    0xd6f: vd6f(0x2) = CONST 
    0xd71: vd71(0x10000000000000000000000000000000000000000) = EXP vd6f(0x2), vd6d(0xa0)
    0xd72: vd72(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd71(0x10000000000000000000000000000000000000000), vd6b(0x1)
    0xd74: vd74 = AND v414, vd72(0xffffffffffffffffffffffffffffffffffffffff)
    0xd75: vd75 = ISZERO vd74
    0xd76: vd76 = ISZERO vd75
    0xd77: vd77(0xd7f) = CONST 
    0xd7a: JUMPI vd77(0xd7f), vd76

    Begin block 0xd7b
    prev=[0xd6a], succ=[]
    =================================
    0xd7b: vd7b(0x0) = CONST 
    0xd7e: REVERT vd7b(0x0), vd7b(0x0)

    Begin block 0xd7f
    prev=[0xd6a], succ=[0xd97, 0xd9b]
    =================================
    0xd80: vd80 = CALLER 
    0xd81: vd81(0x0) = CONST 
    0xd85: MSTORE vd81(0x0), vd80
    0xd86: vd86(0x2) = CONST 
    0xd88: vd88(0x20) = CONST 
    0xd8a: MSTORE vd88(0x20), vd86(0x2)
    0xd8b: vd8b(0x40) = CONST 
    0xd8e: vd8e = SHA3 vd81(0x0), vd8b(0x40)
    0xd8f: vd8f = SLOAD vd8e
    0xd91: vd91 = GT v417, vd8f
    0xd92: vd92 = ISZERO vd91
    0xd93: vd93(0xd9b) = CONST 
    0xd96: JUMPI vd93(0xd9b), vd92

    Begin block 0xd97
    prev=[0xd7f], succ=[]
    =================================
    0xd97: vd97(0x0) = CONST 
    0xd9a: REVERT vd97(0x0), vd97(0x0)

    Begin block 0xd9b
    prev=[0xd7f], succ=[0xdbb]
    =================================
    0xd9c: vd9c = CALLER 
    0xd9d: vd9d(0x0) = CONST 
    0xda1: MSTORE vd9d(0x0), vd9c
    0xda2: vda2(0x2) = CONST 
    0xda4: vda4(0x20) = CONST 
    0xda6: MSTORE vda4(0x20), vda2(0x2)
    0xda7: vda7(0x40) = CONST 
    0xdaa: vdaa = SHA3 vd9d(0x0), vda7(0x40)
    0xdab: vdab = SLOAD vdaa
    0xdac: vdac(0xdbb) = CONST 
    0xdb1: vdb1(0xffffffff) = CONST 
    0xdb6: vdb6(0xfbd) = CONST 
    0xdb9: vdb9(0xfbd) = AND vdb6(0xfbd), vdb1(0xffffffff)
    0xdba: vdba_0 = CALLPRIVATE vdb9(0xfbd), v417, vdab, vdac(0xdbb)

    Begin block 0xdbb
    prev=[0xd9b], succ=[0xded]
    =================================
    0xdbc: vdbc = CALLER 
    0xdbd: vdbd(0x0) = CONST 
    0xdc1: MSTORE vdbd(0x0), vdbc
    0xdc2: vdc2(0x2) = CONST 
    0xdc4: vdc4(0x20) = CONST 
    0xdc6: MSTORE vdc4(0x20), vdc2(0x2)
    0xdc7: vdc7(0x40) = CONST 
    0xdcb: vdcb = SHA3 vdbd(0x0), vdc7(0x40)
    0xdcf: SSTORE vdcb, vdba_0
    0xdd0: vdd0(0x1) = CONST 
    0xdd2: vdd2(0xa0) = CONST 
    0xdd4: vdd4(0x2) = CONST 
    0xdd6: vdd6(0x10000000000000000000000000000000000000000) = EXP vdd4(0x2), vdd2(0xa0)
    0xdd7: vdd7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdd6(0x10000000000000000000000000000000000000000), vdd0(0x1)
    0xdd9: vdd9 = AND v414, vdd7(0xffffffffffffffffffffffffffffffffffffffff)
    0xddb: MSTORE vdbd(0x0), vdd9
    0xddc: vddc = SHA3 vdbd(0x0), vdc7(0x40)
    0xddd: vddd = SLOAD vddc
    0xdde: vdde(0xded) = CONST 
    0xde3: vde3(0xffffffff) = CONST 
    0xde8: vde8(0xfb0) = CONST 
    0xdeb: vdeb(0xfb0) = AND vde8(0xfb0), vde3(0xffffffff)
    0xdec: vdec_0 = CALLPRIVATE vdeb(0xfb0), v417, vddd, vdde(0xded)

    Begin block 0xded
    prev=[0xdbb], succ=[0x15a9f]
    =================================
    0xdee: vdee(0x1) = CONST 
    0xdf0: vdf0(0xa0) = CONST 
    0xdf2: vdf2(0x2) = CONST 
    0xdf4: vdf4(0x10000000000000000000000000000000000000000) = EXP vdf2(0x2), vdf0(0xa0)
    0xdf5: vdf5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdf4(0x10000000000000000000000000000000000000000), vdee(0x1)
    0xdf7: vdf7 = AND v414, vdf5(0xffffffffffffffffffffffffffffffffffffffff)
    0xdf8: vdf8(0x0) = CONST 
    0xdfc: MSTORE vdf8(0x0), vdf7
    0xdfd: vdfd(0x2) = CONST 
    0xdff: vdff(0x20) = CONST 
    0xe03: MSTORE vdff(0x20), vdfd(0x2)
    0xe04: ve04(0x40) = CONST 
    0xe09: ve09 = SHA3 vdf8(0x0), ve04(0x40)
    0xe0d: SSTORE ve09, vdec_0
    0xe0f: ve0f = MLOAD ve04(0x40)
    0xe12: MSTORE ve0f, v417
    0xe14: ve14 = MLOAD ve04(0x40)
    0xe17: ve17 = CALLER 
    0xe19: ve19(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xe3d: ve3d = SUB ve0f, ve14
    0xe40: ve40 = ADD vdff(0x20), ve3d
    0xe42: LOG3 ve14, ve40, ve19(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve17, vdf7
    0xe44: ve44(0x1) = CONST 
    0xe4b: JUMP v406(0x15a9f)

    Begin block 0x15a9f
    prev=[0xded], succ=[]
    =================================
    0x15aa0: v15aa0(0x40) = CONST 
    0x15aa3: v15aa3 = MLOAD v15aa0(0x40)
    0x15aa5: v15aa5 = ISZERO ve44(0x1)
    0x15aa6: v15aa6 = ISZERO v15aa5
    0x15aa8: MSTORE v15aa3, v15aa6
    0x15aa9: v15aa9 = MLOAD v15aa0(0x40)
    0x15aad: v15aad = SUB v15aa3, v15aa9
    0x15aae: v15aae(0x20) = CONST 
    0x15ab0: v15ab0 = ADD v15aae(0x20), v15aad
    0x15ab2: RETURN v15aa9, v15ab0

}

function distributionFinished()() public {
    Begin block 0x41c
    prev=[], succ=[0x424, 0x428]
    =================================
    0x41d: v41d = CALLVALUE 
    0x41f: v41f = ISZERO v41d
    0x420: v420(0x428) = CONST 
    0x423: JUMPI v420(0x428), v41f

    Begin block 0x424
    prev=[0x41c], succ=[]
    =================================
    0x424: v424(0x0) = CONST 
    0x427: REVERT v424(0x0), v424(0x0)

    Begin block 0x428
    prev=[0x41c], succ=[0xe4c]
    =================================
    0x42a: v42a(0x15ad2) = CONST 
    0x42d: v42d(0xe4c) = CONST 
    0x430: JUMP v42d(0xe4c)

    Begin block 0xe4c
    prev=[0x428], succ=[0x15ad2]
    =================================
    0xe4d: ve4d(0xa) = CONST 
    0xe4f: ve4f = SLOAD ve4d(0xa)
    0xe50: ve50(0xff) = CONST 
    0xe52: ve52 = AND ve50(0xff), ve4f
    0xe54: JUMP v42a(0x15ad2)

    Begin block 0x15ad2
    prev=[0xe4c], succ=[]
    =================================
    0x15ad3: v15ad3(0x40) = CONST 
    0x15ad6: v15ad6 = MLOAD v15ad3(0x40)
    0x15ad8: v15ad8 = ISZERO ve52
    0x15ad9: v15ad9 = ISZERO v15ad8
    0x15adb: MSTORE v15ad6, v15ad9
    0x15adc: v15adc = MLOAD v15ad3(0x40)
    0x15ae0: v15ae0 = SUB v15ad6, v15adc
    0x15ae1: v15ae1(0x20) = CONST 
    0x15ae3: v15ae3 = ADD v15ae1(0x20), v15ae0
    0x15ae5: RETURN v15adc, v15ae3

}

function getTokenBalance(address,address)() public {
    Begin block 0x431
    prev=[], succ=[0x439, 0x43d]
    =================================
    0x432: v432 = CALLVALUE 
    0x434: v434 = ISZERO v432
    0x435: v435(0x43d) = CONST 
    0x438: JUMPI v435(0x43d), v434

    Begin block 0x439
    prev=[0x431], succ=[]
    =================================
    0x439: v439(0x0) = CONST 
    0x43c: REVERT v439(0x0), v439(0x0)

    Begin block 0x43d
    prev=[0x431], succ=[0xe55]
    =================================
    0x43f: v43f(0x15b05) = CONST 
    0x442: v442(0x1) = CONST 
    0x444: v444(0xa0) = CONST 
    0x446: v446(0x2) = CONST 
    0x448: v448(0x10000000000000000000000000000000000000000) = EXP v446(0x2), v444(0xa0)
    0x449: v449(0xffffffffffffffffffffffffffffffffffffffff) = SUB v448(0x10000000000000000000000000000000000000000), v442(0x1)
    0x44a: v44a(0x4) = CONST 
    0x44c: v44c = CALLDATALOAD v44a(0x4)
    0x44e: v44e = AND v449(0xffffffffffffffffffffffffffffffffffffffff), v44c
    0x450: v450(0x24) = CONST 
    0x452: v452 = CALLDATALOAD v450(0x24)
    0x453: v453 = AND v452, v449(0xffffffffffffffffffffffffffffffffffffffff)
    0x454: v454(0xe55) = CONST 
    0x457: JUMP v454(0xe55)

    Begin block 0xe55
    prev=[0x43d], succ=[0xecd, 0xed1]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe59: ve59(0x0) = CONST 
    0xe5f: ve5f(0x1) = CONST 
    0xe61: ve61(0xa0) = CONST 
    0xe63: ve63(0x2) = CONST 
    0xe65: ve65(0x10000000000000000000000000000000000000000) = EXP ve63(0x2), ve61(0xa0)
    0xe66: ve66(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve65(0x10000000000000000000000000000000000000000), ve5f(0x1)
    0xe67: ve67 = AND ve66(0xffffffffffffffffffffffffffffffffffffffff), v44e
    0xe68: ve68(0x70a08231) = CONST 
    0xe6e: ve6e(0x40) = CONST 
    0xe70: ve70 = MLOAD ve6e(0x40)
    0xe72: ve72(0xffffffff) = CONST 
    0xe77: ve77(0x70a08231) = AND ve72(0xffffffff), ve68(0x70a08231)
    0xe78: ve78(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xe96: ve96(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL ve78(0x100000000000000000000000000000000000000000000000000000000), ve77(0x70a08231)
    0xe98: MSTORE ve70, ve96(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xe99: ve99(0x4) = CONST 
    0xe9b: ve9b = ADD ve99(0x4), ve70
    0xe9e: ve9e(0x1) = CONST 
    0xea0: vea0(0xa0) = CONST 
    0xea2: vea2(0x2) = CONST 
    0xea4: vea4(0x10000000000000000000000000000000000000000) = EXP vea2(0x2), vea0(0xa0)
    0xea5: vea5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vea4(0x10000000000000000000000000000000000000000), ve9e(0x1)
    0xea6: vea6 = AND vea5(0xffffffffffffffffffffffffffffffffffffffff), v453
    0xea7: vea7(0x1) = CONST 
    0xea9: vea9(0xa0) = CONST 
    0xeab: veab(0x2) = CONST 
    0xead: vead(0x10000000000000000000000000000000000000000) = EXP veab(0x2), vea9(0xa0)
    0xeae: veae(0xffffffffffffffffffffffffffffffffffffffff) = SUB vead(0x10000000000000000000000000000000000000000), vea7(0x1)
    0xeaf: veaf = AND veae(0xffffffffffffffffffffffffffffffffffffffff), vea6
    0xeb1: MSTORE ve9b, veaf
    0xeb2: veb2(0x20) = CONST 
    0xeb4: veb4 = ADD veb2(0x20), ve9b
    0xeb8: veb8(0x20) = CONST 
    0xeba: veba(0x40) = CONST 
    0xebc: vebc = MLOAD veba(0x40)
    0xebf: vebf = SUB veb4, vebc
    0xec1: vec1(0x0) = CONST 
    0xec5: vec5 = EXTCODESIZE ve67
    0xec6: vec6 = ISZERO vec5
    0xec8: vec8 = ISZERO vec6
    0xec9: vec9(0xed1) = CONST 
    0xecc: JUMPI vec9(0xed1), vec8

    Begin block 0xecd
    prev=[0xe55], succ=[]
    =================================
    0xecd: vecd(0x0) = CONST 
    0xed0: REVERT vecd(0x0), vecd(0x0)

    Begin block 0xed1
    prev=[0xe55], succ=[0xedc, 0xee5]
    =================================
    0xed3: ved3 = GAS 
    0xed4: ved4 = CALL ved3, ve67, vec1(0x0), vebc, vebf, vebc, veb8(0x20)
    0xed5: ved5 = ISZERO ved4
    0xed7: ved7 = ISZERO ved5
    0xed8: ved8(0xee5) = CONST 
    0xedb: JUMPI ved8(0xee5), ved7

    Begin block 0xedc
    prev=[0xed1], succ=[]
    =================================
    0xedc: vedc = RETURNDATASIZE 
    0xedd: vedd(0x0) = CONST 
    0xee0: RETURNDATACOPY vedd(0x0), vedd(0x0), vedc
    0xee1: vee1 = RETURNDATASIZE 
    0xee2: vee2(0x0) = CONST 
    0xee4: REVERT vee2(0x0), vee1

    Begin block 0xee5
    prev=[0xed1], succ=[0xef7, 0xefb]
    =================================
    0xeea: veea(0x40) = CONST 
    0xeec: veec = MLOAD veea(0x40)
    0xeed: veed = RETURNDATASIZE 
    0xeee: veee(0x20) = CONST 
    0xef1: vef1 = LT veed, veee(0x20)
    0xef2: vef2 = ISZERO vef1
    0xef3: vef3(0xefb) = CONST 
    0xef6: JUMPI vef3(0xefb), vef2

    Begin block 0xef7
    prev=[0xee5], succ=[]
    =================================
    0xef7: vef7(0x0) = CONST 
    0xefa: REVERT vef7(0x0), vef7(0x0)

    Begin block 0xefb
    prev=[0xee5], succ=[0x15b05]
    =================================
    0xefd: vefd = MLOAD veec
    0xf05: JUMP v43f(0x15b05)

    Begin block 0x15b05
    prev=[0xefb], succ=[]
    =================================
    0x15b06: v15b06(0x40) = CONST 
    0x15b09: v15b09 = MLOAD v15b06(0x40)
    0x15b0c: MSTORE v15b09, vefd
    0x15b0d: v15b0d = MLOAD v15b06(0x40)
    0x15b11: v15b11 = SUB v15b09, v15b0d
    0x15b12: v15b12(0x20) = CONST 
    0x15b14: v15b14 = ADD v15b12(0x20), v15b11
    0x15b16: RETURN v15b0d, v15b14

}

function valueToGive()() public {
    Begin block 0x458
    prev=[], succ=[0x460, 0x464]
    =================================
    0x459: v459 = CALLVALUE 
    0x45b: v45b = ISZERO v459
    0x45c: v45c(0x464) = CONST 
    0x45f: JUMPI v45c(0x464), v45b

    Begin block 0x460
    prev=[0x458], succ=[]
    =================================
    0x460: v460(0x0) = CONST 
    0x463: REVERT v460(0x0), v460(0x0)

    Begin block 0x464
    prev=[0x458], succ=[0xf06]
    =================================
    0x466: v466(0x15b36) = CONST 
    0x469: v469(0xf06) = CONST 
    0x46c: JUMP v469(0xf06)

    Begin block 0xf06
    prev=[0x464], succ=[0x15b36]
    =================================
    0xf07: vf07(0x7) = CONST 
    0xf09: vf09 = SLOAD vf07(0x7)
    0xf0b: JUMP v466(0x15b36)

    Begin block 0x15b36
    prev=[0xf06], succ=[]
    =================================
    0x15b37: v15b37(0x40) = CONST 
    0x15b3a: v15b3a = MLOAD v15b37(0x40)
    0x15b3d: MSTORE v15b3a, vf09
    0x15b3e: v15b3e = MLOAD v15b37(0x40)
    0x15b42: v15b42 = SUB v15b3a, v15b3e
    0x15b43: v15b43(0x20) = CONST 
    0x15b45: v15b45 = ADD v15b43(0x20), v15b42
    0x15b47: RETURN v15b3e, v15b45

}

function tokenPerETH()() public {
    Begin block 0x46d
    prev=[], succ=[0x475, 0x479]
    =================================
    0x46e: v46e = CALLVALUE 
    0x470: v470 = ISZERO v46e
    0x471: v471(0x479) = CONST 
    0x474: JUMPI v471(0x479), v470

    Begin block 0x475
    prev=[0x46d], succ=[]
    =================================
    0x475: v475(0x0) = CONST 
    0x478: REVERT v475(0x0), v475(0x0)

    Begin block 0x479
    prev=[0x46d], succ=[0xf0c]
    =================================
    0x47b: v47b(0x15b67) = CONST 
    0x47e: v47e(0xf0c) = CONST 
    0x481: JUMP v47e(0xf0c)

    Begin block 0xf0c
    prev=[0x479], succ=[0x15b67]
    =================================
    0xf0d: vf0d(0x6) = CONST 
    0xf0f: vf0f = SLOAD vf0d(0x6)
    0xf11: JUMP v47b(0x15b67)

    Begin block 0x15b67
    prev=[0xf0c], succ=[]
    =================================
    0x15b68: v15b68(0x40) = CONST 
    0x15b6b: v15b6b = MLOAD v15b68(0x40)
    0x15b6e: MSTORE v15b6b, vf0f
    0x15b6f: v15b6f = MLOAD v15b68(0x40)
    0x15b73: v15b73 = SUB v15b6b, v15b6f
    0x15b74: v15b74(0x20) = CONST 
    0x15b76: v15b76 = ADD v15b74(0x20), v15b73
    0x15b78: RETURN v15b6f, v15b76

}

function totalRemaining()() public {
    Begin block 0x482
    prev=[], succ=[0x48a, 0x48e]
    =================================
    0x483: v483 = CALLVALUE 
    0x485: v485 = ISZERO v483
    0x486: v486(0x48e) = CONST 
    0x489: JUMPI v486(0x48e), v485

    Begin block 0x48a
    prev=[0x482], succ=[]
    =================================
    0x48a: v48a(0x0) = CONST 
    0x48d: REVERT v48a(0x0), v48a(0x0)

    Begin block 0x48e
    prev=[0x482], succ=[0xf12]
    =================================
    0x490: v490(0x15b98) = CONST 
    0x493: v493(0xf12) = CONST 
    0x496: JUMP v493(0xf12)

    Begin block 0xf12
    prev=[0x48e], succ=[0x15b98]
    =================================
    0xf13: vf13(0x9) = CONST 
    0xf15: vf15 = SLOAD vf13(0x9)
    0xf17: JUMP v490(0x15b98)

    Begin block 0x15b98
    prev=[0xf12], succ=[]
    =================================
    0x15b99: v15b99(0x40) = CONST 
    0x15b9c: v15b9c = MLOAD v15b99(0x40)
    0x15b9f: MSTORE v15b9c, vf15
    0x15ba0: v15ba0 = MLOAD v15b99(0x40)
    0x15ba4: v15ba4 = SUB v15b9c, v15ba0
    0x15ba5: v15ba5(0x20) = CONST 
    0x15ba7: v15ba7 = ADD v15ba5(0x20), v15ba4
    0x15ba9: RETURN v15ba0, v15ba7

}

function allowance(address,address)() public {
    Begin block 0x497
    prev=[], succ=[0x49f, 0x4a3]
    =================================
    0x498: v498 = CALLVALUE 
    0x49a: v49a = ISZERO v498
    0x49b: v49b(0x4a3) = CONST 
    0x49e: JUMPI v49b(0x4a3), v49a

    Begin block 0x49f
    prev=[0x497], succ=[]
    =================================
    0x49f: v49f(0x0) = CONST 
    0x4a2: REVERT v49f(0x0), v49f(0x0)

    Begin block 0x4a3
    prev=[0x497], succ=[0xf18]
    =================================
    0x4a5: v4a5(0x15bc9) = CONST 
    0x4a8: v4a8(0x1) = CONST 
    0x4aa: v4aa(0xa0) = CONST 
    0x4ac: v4ac(0x2) = CONST 
    0x4ae: v4ae(0x10000000000000000000000000000000000000000) = EXP v4ac(0x2), v4aa(0xa0)
    0x4af: v4af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ae(0x10000000000000000000000000000000000000000), v4a8(0x1)
    0x4b0: v4b0(0x4) = CONST 
    0x4b2: v4b2 = CALLDATALOAD v4b0(0x4)
    0x4b4: v4b4 = AND v4af(0xffffffffffffffffffffffffffffffffffffffff), v4b2
    0x4b6: v4b6(0x24) = CONST 
    0x4b8: v4b8 = CALLDATALOAD v4b6(0x24)
    0x4b9: v4b9 = AND v4b8, v4af(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ba: v4ba(0xf18) = CONST 
    0x4bd: JUMP v4ba(0xf18)

    Begin block 0xf18
    prev=[0x4a3], succ=[0x15bc9]
    =================================
    0xf19: vf19(0x1) = CONST 
    0xf1b: vf1b(0xa0) = CONST 
    0xf1d: vf1d(0x2) = CONST 
    0xf1f: vf1f(0x10000000000000000000000000000000000000000) = EXP vf1d(0x2), vf1b(0xa0)
    0xf20: vf20(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf1f(0x10000000000000000000000000000000000000000), vf19(0x1)
    0xf23: vf23 = AND vf20(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0xf24: vf24(0x0) = CONST 
    0xf28: MSTORE vf24(0x0), vf23
    0xf29: vf29(0x3) = CONST 
    0xf2b: vf2b(0x20) = CONST 
    0xf2f: MSTORE vf2b(0x20), vf29(0x3)
    0xf30: vf30(0x40) = CONST 
    0xf34: vf34 = SHA3 vf24(0x0), vf30(0x40)
    0xf38: vf38 = AND vf20(0xffffffffffffffffffffffffffffffffffffffff), v4b9
    0xf3a: MSTORE vf24(0x0), vf38
    0xf3e: MSTORE vf2b(0x20), vf34
    0xf3f: vf3f = SHA3 vf24(0x0), vf30(0x40)
    0xf40: vf40 = SLOAD vf3f
    0xf42: JUMP v4a5(0x15bc9)

    Begin block 0x15bc9
    prev=[0xf18], succ=[]
    =================================
    0x15bca: v15bca(0x40) = CONST 
    0x15bcd: v15bcd = MLOAD v15bca(0x40)
    0x15bd0: MSTORE v15bcd, vf40
    0x15bd1: v15bd1 = MLOAD v15bca(0x40)
    0x15bd5: v15bd5 = SUB v15bcd, v15bd1
    0x15bd6: v15bd6(0x20) = CONST 
    0x15bd8: v15bd8 = ADD v15bd6(0x20), v15bd5
    0x15bda: RETURN v15bd1, v15bd8

}

function totalDistributed()() public {
    Begin block 0x4be
    prev=[], succ=[0x4c6, 0x4ca]
    =================================
    0x4bf: v4bf = CALLVALUE 
    0x4c1: v4c1 = ISZERO v4bf
    0x4c2: v4c2(0x4ca) = CONST 
    0x4c5: JUMPI v4c2(0x4ca), v4c1

    Begin block 0x4c6
    prev=[0x4be], succ=[]
    =================================
    0x4c6: v4c6(0x0) = CONST 
    0x4c9: REVERT v4c6(0x0), v4c6(0x0)

    Begin block 0x4ca
    prev=[0x4be], succ=[0xf43]
    =================================
    0x4cc: v4cc(0x15bfa) = CONST 
    0x4cf: v4cf(0xf43) = CONST 
    0x4d2: JUMP v4cf(0xf43)

    Begin block 0xf43
    prev=[0x4ca], succ=[0x15bfa]
    =================================
    0xf44: vf44(0x8) = CONST 
    0xf46: vf46 = SLOAD vf44(0x8)
    0xf48: JUMP v4cc(0x15bfa)

    Begin block 0x15bfa
    prev=[0xf43], succ=[]
    =================================
    0x15bfb: v15bfb(0x40) = CONST 
    0x15bfe: v15bfe = MLOAD v15bfb(0x40)
    0x15c01: MSTORE v15bfe, vf46
    0x15c02: v15c02 = MLOAD v15bfb(0x40)
    0x15c06: v15c06 = SUB v15bfe, v15c02
    0x15c07: v15c07(0x20) = CONST 
    0x15c09: v15c09 = ADD v15c07(0x20), v15c06
    0x15c0b: RETURN v15c02, v15c09

}

function transferOwnership(address)() public {
    Begin block 0x4d3
    prev=[], succ=[0x4db, 0x4df]
    =================================
    0x4d4: v4d4 = CALLVALUE 
    0x4d6: v4d6 = ISZERO v4d4
    0x4d7: v4d7(0x4df) = CONST 
    0x4da: JUMPI v4d7(0x4df), v4d6

    Begin block 0x4db
    prev=[0x4d3], succ=[]
    =================================
    0x4db: v4db(0x0) = CONST 
    0x4de: REVERT v4db(0x0), v4db(0x0)

    Begin block 0x4df
    prev=[0x4d3], succ=[0x15c2b]
    =================================
    0x4e1: v4e1(0x15c2b) = CONST 
    0x4e4: v4e4(0x1) = CONST 
    0x4e6: v4e6(0xa0) = CONST 
    0x4e8: v4e8(0x2) = CONST 
    0x4ea: v4ea(0x10000000000000000000000000000000000000000) = EXP v4e8(0x2), v4e6(0xa0)
    0x4eb: v4eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ea(0x10000000000000000000000000000000000000000), v4e4(0x1)
    0x4ec: v4ec(0x4) = CONST 
    0x4ee: v4ee = CALLDATALOAD v4ec(0x4)
    0x4ef: v4ef = AND v4ee, v4eb(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f0: v4f0(0xf49) = CONST 
    0x4f3: CALLPRIVATE v4f0(0xf49), v4ef, v4e1(0x15c2b)

    Begin block 0x15c2b
    prev=[0x4df], succ=[]
    =================================
    0x15c2c: STOP 

}

function blacklist(address)() public {
    Begin block 0x4f4
    prev=[], succ=[0x4fc, 0x500]
    =================================
    0x4f5: v4f5 = CALLVALUE 
    0x4f7: v4f7 = ISZERO v4f5
    0x4f8: v4f8(0x500) = CONST 
    0x4fb: JUMPI v4f8(0x500), v4f7

    Begin block 0x4fc
    prev=[0x4f4], succ=[]
    =================================
    0x4fc: v4fc(0x0) = CONST 
    0x4ff: REVERT v4fc(0x0), v4fc(0x0)

    Begin block 0x500
    prev=[0x4f4], succ=[0xf9b]
    =================================
    0x502: v502(0x15c4c) = CONST 
    0x505: v505(0x1) = CONST 
    0x507: v507(0xa0) = CONST 
    0x509: v509(0x2) = CONST 
    0x50b: v50b(0x10000000000000000000000000000000000000000) = EXP v509(0x2), v507(0xa0)
    0x50c: v50c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50b(0x10000000000000000000000000000000000000000), v505(0x1)
    0x50d: v50d(0x4) = CONST 
    0x50f: v50f = CALLDATALOAD v50d(0x4)
    0x510: v510 = AND v50f, v50c(0xffffffffffffffffffffffffffffffffffffffff)
    0x511: v511(0xf9b) = CONST 
    0x514: JUMP v511(0xf9b)

    Begin block 0xf9b
    prev=[0x500], succ=[0x15c4c]
    =================================
    0xf9c: vf9c(0x4) = CONST 
    0xf9e: vf9e(0x20) = CONST 
    0xfa0: MSTORE vf9e(0x20), vf9c(0x4)
    0xfa1: vfa1(0x0) = CONST 
    0xfa5: MSTORE vfa1(0x0), v510
    0xfa6: vfa6(0x40) = CONST 
    0xfa9: vfa9 = SHA3 vfa1(0x0), vfa6(0x40)
    0xfaa: vfaa = SLOAD vfa9
    0xfab: vfab(0xff) = CONST 
    0xfad: vfad = AND vfab(0xff), vfaa
    0xfaf: JUMP v502(0x15c4c)

    Begin block 0x15c4c
    prev=[0xf9b], succ=[]
    =================================
    0x15c4d: v15c4d(0x40) = CONST 
    0x15c50: v15c50 = MLOAD v15c4d(0x40)
    0x15c52: v15c52 = ISZERO vfad
    0x15c53: v15c53 = ISZERO v15c52
    0x15c55: MSTORE v15c50, v15c53
    0x15c56: v15c56 = MLOAD v15c4d(0x40)
    0x15c5a: v15c5a = SUB v15c50, v15c56
    0x15c5b: v15c5b(0x20) = CONST 
    0x15c5d: v15c5d = ADD v15c5b(0x20), v15c5a
    0x15c5f: RETURN v15c56, v15c5d

}

function 0x515(v515arg0, v515arg1, v515arg2) private {
    Begin block 0x515
    prev=[], succ=[0x524, 0x528]
    =================================
    0x516: v516(0xa) = CONST 
    0x518: v518 = SLOAD v516(0xa)
    0x519: v519(0x0) = CONST 
    0x51c: v51c(0xff) = CONST 
    0x51e: v51e = AND v51c(0xff), v518
    0x51f: v51f = ISZERO v51e
    0x520: v520(0x528) = CONST 
    0x523: JUMPI v520(0x528), v51f

    Begin block 0x524
    prev=[0x515], succ=[]
    =================================
    0x524: v524(0x0) = CONST 
    0x527: REVERT v524(0x0), v524(0x0)

    Begin block 0x528
    prev=[0x515], succ=[0x53b]
    =================================
    0x529: v529(0x8) = CONST 
    0x52b: v52b = SLOAD v529(0x8)
    0x52c: v52c(0x53b) = CONST 
    0x531: v531(0xffffffff) = CONST 
    0x536: v536(0xfb0) = CONST 
    0x539: v539(0xfb0) = AND v536(0xfb0), v531(0xffffffff)
    0x53a: v53a_0 = CALLPRIVATE v539(0xfb0), v515arg0, v52b, v52c(0x53b)

    Begin block 0x53b
    prev=[0x528], succ=[0x551]
    =================================
    0x53c: v53c(0x8) = CONST 
    0x53e: SSTORE v53c(0x8), v53a_0
    0x53f: v53f(0x9) = CONST 
    0x541: v541 = SLOAD v53f(0x9)
    0x542: v542(0x551) = CONST 
    0x547: v547(0xffffffff) = CONST 
    0x54c: v54c(0xfbd) = CONST 
    0x54f: v54f(0xfbd) = AND v54c(0xfbd), v547(0xffffffff)
    0x550: v550_0 = CALLPRIVATE v54f(0xfbd), v515arg0, v541, v542(0x551)

    Begin block 0x551
    prev=[0x53b], succ=[0x57d]
    =================================
    0x552: v552(0x9) = CONST 
    0x554: SSTORE v552(0x9), v550_0
    0x555: v555(0x1) = CONST 
    0x557: v557(0xa0) = CONST 
    0x559: v559(0x2) = CONST 
    0x55b: v55b(0x10000000000000000000000000000000000000000) = EXP v559(0x2), v557(0xa0)
    0x55c: v55c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55b(0x10000000000000000000000000000000000000000), v555(0x1)
    0x55e: v55e = AND v515arg1, v55c(0xffffffffffffffffffffffffffffffffffffffff)
    0x55f: v55f(0x0) = CONST 
    0x563: MSTORE v55f(0x0), v55e
    0x564: v564(0x2) = CONST 
    0x566: v566(0x20) = CONST 
    0x568: MSTORE v566(0x20), v564(0x2)
    0x569: v569(0x40) = CONST 
    0x56c: v56c = SHA3 v55f(0x0), v569(0x40)
    0x56d: v56d = SLOAD v56c
    0x56e: v56e(0x57d) = CONST 
    0x573: v573(0xffffffff) = CONST 
    0x578: v578(0xfb0) = CONST 
    0x57b: v57b(0xfb0) = AND v578(0xfb0), v573(0xffffffff)
    0x57c: v57c_0 = CALLPRIVATE v57b(0xfb0), v515arg0, v56d, v56e(0x57d)

    Begin block 0x57d
    prev=[0x551], succ=[0x15e65]
    =================================
    0x57e: v57e(0x1) = CONST 
    0x580: v580(0xa0) = CONST 
    0x582: v582(0x2) = CONST 
    0x584: v584(0x10000000000000000000000000000000000000000) = EXP v582(0x2), v580(0xa0)
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = SUB v584(0x10000000000000000000000000000000000000000), v57e(0x1)
    0x587: v587 = AND v515arg1, v585(0xffffffffffffffffffffffffffffffffffffffff)
    0x588: v588(0x0) = CONST 
    0x58c: MSTORE v588(0x0), v587
    0x58d: v58d(0x2) = CONST 
    0x58f: v58f(0x20) = CONST 
    0x593: MSTORE v58f(0x20), v58d(0x2)
    0x594: v594(0x40) = CONST 
    0x599: v599 = SHA3 v588(0x0), v594(0x40)
    0x59d: SSTORE v599, v57c_0
    0x59f: v59f = MLOAD v594(0x40)
    0x5a2: MSTORE v59f, v515arg0
    0x5a4: v5a4 = MLOAD v594(0x40)
    0x5a7: v5a7(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0x5cc: v5cc = SUB v59f, v5a4
    0x5cd: v5cd = ADD v5cc, v58f(0x20)
    0x5cf: LOG2 v5a4, v5cd, v5a7(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), v587
    0x5d0: v5d0(0x40) = CONST 
    0x5d3: v5d3 = MLOAD v5d0(0x40)
    0x5d6: MSTORE v5d3, v515arg0
    0x5d8: v5d8 = MLOAD v5d0(0x40)
    0x5d9: v5d9(0x1) = CONST 
    0x5db: v5db(0xa0) = CONST 
    0x5dd: v5dd(0x2) = CONST 
    0x5df: v5df(0x10000000000000000000000000000000000000000) = EXP v5dd(0x2), v5db(0xa0)
    0x5e0: v5e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5df(0x10000000000000000000000000000000000000000), v5d9(0x1)
    0x5e2: v5e2 = AND v515arg1, v5e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e4: v5e4(0x0) = CONST 
    0x5e7: v5e7(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x60b: v60b = SUB v5d3, v5d8
    0x60c: v60c(0x20) = CONST 
    0x60e: v60e = ADD v60c(0x20), v60b
    0x610: LOG3 v5d8, v60e, v5e7(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v5e4(0x0), v5e2
    0x612: v612(0x1) = CONST 
    0x3df8: v3df8(0x15e65) = CONST 
    0x3e18: JUMP v3df8(0x15e65)

    Begin block 0x15e65
    prev=[0x57d], succ=[]
    =================================
    0x15e6a: RETURNPRIVATE v515arg2, v612(0x1)

}

function 0x62f(v62farg0, v62farg1, v62farg2) private {
    Begin block 0x62f
    prev=[], succ=[0x639, 0x640]
    =================================
    0x630: v630(0x0) = CONST 
    0x633: v633 = ISZERO v62farg1
    0x634: v634 = ISZERO v633
    0x635: v635(0x640) = CONST 
    0x638: JUMPI v635(0x640), v634

    Begin block 0x639
    prev=[0x62f], succ=[0x15c7f]
    =================================
    0x63a: v63a(0x0) = CONST 
    0x63c: v63c(0x15c7f) = CONST 
    0x63f: JUMP v63c(0x15c7f)

    Begin block 0x15c7f
    prev=[0x639], succ=[]
    =================================
    0x15c84: RETURNPRIVATE v62farg2, v63a(0x0)

    Begin block 0x640
    prev=[0x62f], succ=[0x64f, 0x650]
    =================================
    0x644: v644 = MUL v62farg0, v62farg1
    0x649: v649 = ISZERO v62farg1
    0x64a: v64a = ISZERO v649
    0x64b: v64b(0x650) = CONST 
    0x64e: JUMPI v64b(0x650), v64a

    Begin block 0x64f
    prev=[0x640], succ=[]
    =================================
    0x64f: THROW 

    Begin block 0x650
    prev=[0x640], succ=[0x657, 0x15ca4]
    =================================
    0x651: v651 = DIV v644, v62farg1
    0x652: v652 = EQ v651, v62farg0
    0x653: v653(0x15ca4) = CONST 
    0x656: JUMPI v653(0x15ca4), v652

    Begin block 0x657
    prev=[0x650], succ=[]
    =================================
    0x657: THROW 

    Begin block 0x15ca4
    prev=[0x650], succ=[]
    =================================
    0x15ca9: RETURNPRIVATE v62farg2, v644

}

function 0x658(v658arg0, v658arg1, v658arg2) private {
    Begin block 0x658
    prev=[], succ=[0x669, 0x66d]
    =================================
    0x659: v659(0xa) = CONST 
    0x65b: v65b = SLOAD v659(0xa)
    0x65c: v65c(0x0) = CONST 
    0x661: v661(0xff) = CONST 
    0x663: v663 = AND v661(0xff), v65b
    0x664: v664 = ISZERO v663
    0x665: v665(0x66d) = CONST 
    0x668: JUMPI v665(0x66d), v664

    Begin block 0x669
    prev=[0x658], succ=[]
    =================================
    0x669: v669(0x0) = CONST 
    0x66c: REVERT v669(0x0), v669(0x0)

    Begin block 0x66d
    prev=[0x658], succ=[0x68a]
    =================================
    0x66e: v66e(0x6) = CONST 
    0x670: v670 = SLOAD v66e(0x6)
    0x671: v671(0xde0b6b3a7640000) = CONST 
    0x67b: v67b(0x68a) = CONST 
    0x680: v680(0xffffffff) = CONST 
    0x685: v685(0x62f) = CONST 
    0x688: v688(0x62f) = AND v685(0x62f), v680(0xffffffff)
    0x689: v689_0 = CALLPRIVATE v688(0x62f), v658arg0, v670, v67b(0x68a)

    Begin block 0x68a
    prev=[0x66d], succ=[0x692, 0x693]
    =================================
    0x68c: v68c = ISZERO v671(0xde0b6b3a7640000)
    0x68d: v68d = ISZERO v68c
    0x68e: v68e(0x693) = CONST 
    0x691: JUMPI v68e(0x693), v68d

    Begin block 0x692
    prev=[0x68a], succ=[]
    =================================
    0x692: THROW 

    Begin block 0x693
    prev=[0x68a], succ=[0x6ac, 0x6b8]
    =================================
    0x694: v694 = DIV v689_0, v671(0xde0b6b3a7640000)
    0x697: v697(0x0) = CONST 
    0x69b: v69b(0x2386f26fc10000) = CONST 
    0x6a4: v6a4 = LT v658arg0, v69b(0x2386f26fc10000)
    0x6a5: v6a5 = ISZERO v6a4
    0x6a7: v6a7 = ISZERO v6a5
    0x6a8: v6a8(0x6b8) = CONST 
    0x6ab: JUMPI v6a8(0x6b8), v6a7

    Begin block 0x6ac
    prev=[0x693], succ=[0x6b8]
    =================================
    0x6ad: v6ad(0x16345785d8a0000) = CONST 
    0x6b7: v6b7 = LT v658arg0, v6ad(0x16345785d8a0000)
    0x47f8: v47f8(0x6b8) = CONST 
    0x4818: JUMP v47f8(0x6b8)

    Begin block 0x6b8
    prev=[0x693, 0x6ac], succ=[0x6be, 0x6c3]
    =================================
    0x6b8_0x0: v6b8_0 = PHI v6a5, v6b7
    0x6b9: v6b9 = ISZERO v6b8_0
    0x6ba: v6ba(0x6c3) = CONST 
    0x6bd: JUMPI v6ba(0x6c3), v6b9

    Begin block 0x6be
    prev=[0x6b8], succ=[0x6c3]
    =================================
    0x6bf: v6bf(0x64) = CONST 
    0x6c2: v6c2 = DIV v694, v6bf(0x64)
    0x51f8: v51f8(0x6c3) = CONST 
    0x5218: JUMP v51f8(0x6c3)

    Begin block 0x6c3
    prev=[0x6b8, 0x6be], succ=[0x6d6, 0x6e2]
    =================================
    0x6c4: v6c4(0x16345785d8a0000) = CONST 
    0x6ce: v6ce = LT v658arg0, v6c4(0x16345785d8a0000)
    0x6cf: v6cf = ISZERO v6ce
    0x6d1: v6d1 = ISZERO v6cf
    0x6d2: v6d2(0x6e2) = CONST 
    0x6d5: JUMPI v6d2(0x6e2), v6d1

    Begin block 0x6d6
    prev=[0x6c3], succ=[0x6e2]
    =================================
    0x6d7: v6d7(0xde0b6b3a7640000) = CONST 
    0x6e1: v6e1 = LT v658arg0, v6d7(0xde0b6b3a7640000)
    0x5bf8: v5bf8(0x6e2) = CONST 
    0x5c18: JUMP v5bf8(0x6e2)

    Begin block 0x6e2
    prev=[0x6c3, 0x6d6], succ=[0x6e8, 0x6f0]
    =================================
    0x6e2_0x0: v6e2_0 = PHI v6cf, v6e1
    0x6e3: v6e3 = ISZERO v6e2_0
    0x6e4: v6e4(0x6f0) = CONST 
    0x6e7: JUMPI v6e4(0x6f0), v6e3

    Begin block 0x6e8
    prev=[0x6e2], succ=[0x6f0]
    =================================
    0x6e9: v6e9(0x64) = CONST 
    0x6eb: v6eb(0x4) = CONST 
    0x6ee: v6ee = MUL v694, v6eb(0x4)
    0x6ef: v6ef = DIV v6ee, v6e9(0x64)
    0x65f8: v65f8(0x6f0) = CONST 
    0x6618: JUMP v65f8(0x6f0)

    Begin block 0x6f0
    prev=[0x6e2, 0x6e8], succ=[0x700, 0x708]
    =================================
    0x6f1: v6f1(0xde0b6b3a7640000) = CONST 
    0x6fb: v6fb = LT v658arg0, v6f1(0xde0b6b3a7640000)
    0x6fc: v6fc(0x708) = CONST 
    0x6ff: JUMPI v6fc(0x708), v6fb

    Begin block 0x700
    prev=[0x6f0], succ=[0x708]
    =================================
    0x701: v701(0x64) = CONST 
    0x703: v703(0x28) = CONST 
    0x706: v706 = MUL v694, v703(0x28)
    0x707: v707 = DIV v706, v701(0x64)
    0x6ff8: v6ff8(0x708) = CONST 
    0x7018: JUMP v6ff8(0x708)

    Begin block 0x708
    prev=[0x6f0, 0x700], succ=[0x718]
    =================================
    0x708_0x0: v708_0 = PHI v697(0x0), v6c2, v6ef, v707
    0x709: v709(0x718) = CONST 
    0x70e: v70e(0xffffffff) = CONST 
    0x713: v713(0xfb0) = CONST 
    0x716: v716(0xfb0) = AND v713(0xfb0), v70e(0xffffffff)
    0x717: v717_0 = CALLPRIVATE v716(0xfb0), v708_0, v694, v709(0x718)

    Begin block 0x718
    prev=[0x708], succ=[0x726, 0x72a]
    =================================
    0x719: v719(0x9) = CONST 
    0x71b: v71b = SLOAD v719(0x9)
    0x720: v720 = GT v717_0, v71b
    0x721: v721 = ISZERO v720
    0x722: v722(0x72a) = CONST 
    0x725: JUMPI v722(0x72a), v721

    Begin block 0x726
    prev=[0x718], succ=[]
    =================================
    0x726: v726(0x0) = CONST 
    0x729: REVERT v726(0x0), v726(0x0)

    Begin block 0x72a
    prev=[0x718], succ=[0x734]
    =================================
    0x72b: v72b(0x734) = CONST 
    0x730: v730(0x515) = CONST 
    0x733: v733_0 = CALLPRIVATE v730(0x515), v717_0, v658arg1, v72b(0x734)

    Begin block 0x734
    prev=[0x72a], succ=[]
    =================================
    0x73a: RETURNPRIVATE v658arg2

}

function 0x772(v772arg0, v772arg1, v772arg2) private {
    Begin block 0x772
    prev=[], succ=[0x77e, 0x7a5]
    =================================
    0x773: v773(0x0) = CONST 
    0x776: v776 = ISZERO v772arg0
    0x778: v778 = ISZERO v776
    0x77a: v77a(0x7a5) = CONST 
    0x77d: JUMPI v77a(0x7a5), v776

    Begin block 0x77e
    prev=[0x772], succ=[0x7a5]
    =================================
    0x77f: v77f = CALLER 
    0x780: v780(0x0) = CONST 
    0x784: MSTORE v780(0x0), v77f
    0x785: v785(0x3) = CONST 
    0x787: v787(0x20) = CONST 
    0x78b: MSTORE v787(0x20), v785(0x3)
    0x78c: v78c(0x40) = CONST 
    0x790: v790 = SHA3 v780(0x0), v78c(0x40)
    0x791: v791(0x1) = CONST 
    0x793: v793(0xa0) = CONST 
    0x795: v795(0x2) = CONST 
    0x797: v797(0x10000000000000000000000000000000000000000) = EXP v795(0x2), v793(0xa0)
    0x798: v798(0xffffffffffffffffffffffffffffffffffffffff) = SUB v797(0x10000000000000000000000000000000000000000), v791(0x1)
    0x79a: v79a = AND v772arg1, v798(0xffffffffffffffffffffffffffffffffffffffff)
    0x79c: MSTORE v780(0x0), v79a
    0x79f: MSTORE v787(0x20), v790
    0x7a1: v7a1 = SHA3 v780(0x0), v78c(0x40)
    0x7a2: v7a2 = SLOAD v7a1
    0x7a3: v7a3 = ISZERO v7a2
    0x7a4: v7a4 = ISZERO v7a3
    0x79f8: v79f8(0x7a5) = CONST 
    0x7a18: JUMP v79f8(0x7a5)

    Begin block 0x7a5
    prev=[0x772, 0x77e], succ=[0x7ab, 0x7b2]
    =================================
    0x7a5_0x0: v7a5_0 = PHI v778, v7a4
    0x7a6: v7a6 = ISZERO v7a5_0
    0x7a7: v7a7(0x7b2) = CONST 
    0x7aa: JUMPI v7a7(0x7b2), v7a6

    Begin block 0x7ab
    prev=[0x7a5], succ=[0x15cc9]
    =================================
    0x7ac: v7ac(0x0) = CONST 
    0x7ae: v7ae(0x15cc9) = CONST 
    0x7b1: JUMP v7ae(0x15cc9)

    Begin block 0x15cc9
    prev=[0x7ab], succ=[]
    =================================
    0x15cce: RETURNPRIVATE v772arg2, v7ac(0x0)

    Begin block 0x7b2
    prev=[0x7a5], succ=[]
    =================================
    0x7b3: v7b3 = CALLER 
    0x7b4: v7b4(0x0) = CONST 
    0x7b8: MSTORE v7b4(0x0), v7b3
    0x7b9: v7b9(0x3) = CONST 
    0x7bb: v7bb(0x20) = CONST 
    0x7bf: MSTORE v7bb(0x20), v7b9(0x3)
    0x7c0: v7c0(0x40) = CONST 
    0x7c4: v7c4 = SHA3 v7b4(0x0), v7c0(0x40)
    0x7c5: v7c5(0x1) = CONST 
    0x7c7: v7c7(0xa0) = CONST 
    0x7c9: v7c9(0x2) = CONST 
    0x7cb: v7cb(0x10000000000000000000000000000000000000000) = EXP v7c9(0x2), v7c7(0xa0)
    0x7cc: v7cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7cb(0x10000000000000000000000000000000000000000), v7c5(0x1)
    0x7ce: v7ce = AND v772arg1, v7cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x7d1: MSTORE v7b4(0x0), v7ce
    0x7d4: MSTORE v7bb(0x20), v7c4
    0x7d8: v7d8 = SHA3 v7b4(0x0), v7c0(0x40)
    0x7db: SSTORE v7d8, v772arg0
    0x7dd: v7dd = MLOAD v7c0(0x40)
    0x7e0: MSTORE v7dd, v772arg0
    0x7e2: v7e2 = MLOAD v7c0(0x40)
    0x7e6: v7e6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x80b: v80b = SUB v7dd, v7e2
    0x80e: v80e = ADD v7bb(0x20), v80b
    0x810: LOG3 v7e2, v80e, v7e6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v7b3, v7ce
    0x812: v812(0x1) = CONST 
    0x818: RETURNPRIVATE v772arg2, v812(0x1)

}

function 0xafd(vafdarg0) private {
    Begin block 0xafd
    prev=[], succ=[0xb15, 0xb19]
    =================================
    0xafe: vafe(0x1) = CONST 
    0xb00: vb00 = SLOAD vafe(0x1)
    0xb01: vb01(0x0) = CONST 
    0xb06: vb06(0x1) = CONST 
    0xb08: vb08(0xa0) = CONST 
    0xb0a: vb0a(0x2) = CONST 
    0xb0c: vb0c(0x10000000000000000000000000000000000000000) = EXP vb0a(0x2), vb08(0xa0)
    0xb0d: vb0d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb0c(0x10000000000000000000000000000000000000000), vb06(0x1)
    0xb0e: vb0e = AND vb0d(0xffffffffffffffffffffffffffffffffffffffff), vb00
    0xb0f: vb0f = CALLER 
    0xb10: vb10 = EQ vb0f, vb0e
    0xb11: vb11(0xb19) = CONST 
    0xb14: JUMPI vb11(0xb19), vb10

    Begin block 0xb15
    prev=[0xafd], succ=[]
    =================================
    0xb15: vb15(0x0) = CONST 
    0xb18: REVERT vb15(0x0), vb15(0x0)

    Begin block 0xb19
    prev=[0xafd], succ=[0xb51, 0xb5a]
    =================================
    0xb1c: vb1c(0x1) = CONST 
    0xb1e: vb1e = SLOAD vb1c(0x1)
    0xb1f: vb1f(0x40) = CONST 
    0xb21: vb21 = MLOAD vb1f(0x40)
    0xb22: vb22 = ADDRESS 
    0xb25: vb25 = BALANCE vb22
    0xb27: vb27(0x1) = CONST 
    0xb29: vb29(0xa0) = CONST 
    0xb2b: vb2b(0x2) = CONST 
    0xb2d: vb2d(0x10000000000000000000000000000000000000000) = EXP vb2b(0x2), vb29(0xa0)
    0xb2e: vb2e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb2d(0x10000000000000000000000000000000000000000), vb27(0x1)
    0xb31: vb31 = AND vb1e, vb2e(0xffffffffffffffffffffffffffffffffffffffff)
    0xb33: vb33(0x8fc) = CONST 
    0xb37: vb37 = ISZERO vb25
    0xb38: vb38 = MUL vb37, vb33(0x8fc)
    0xb3c: vb3c(0x0) = CONST 
    0xb44: vb44 = CALL vb38, vb31, vb25, vb21, vb3c(0x0), vb21, vb3c(0x0)
    0xb4a: vb4a = ISZERO vb44
    0xb4c: vb4c = ISZERO vb4a
    0xb4d: vb4d(0xb5a) = CONST 
    0xb50: JUMPI vb4d(0xb5a), vb4c

    Begin block 0xb51
    prev=[0xb19], succ=[]
    =================================
    0xb51: vb51 = RETURNDATASIZE 
    0xb52: vb52(0x0) = CONST 
    0xb55: RETURNDATACOPY vb52(0x0), vb52(0x0), vb51
    0xb56: vb56 = RETURNDATASIZE 
    0xb57: vb57(0x0) = CONST 
    0xb59: REVERT vb57(0x0), vb56

    Begin block 0xb5a
    prev=[0xb19], succ=[]
    =================================
    0xb5e: RETURNPRIVATE vafdarg0

}

function 0xf49(vf49arg0, vf49arg1) private {
    Begin block 0xf49
    prev=[], succ=[0xf5c, 0xf60]
    =================================
    0xf4a: vf4a(0x1) = CONST 
    0xf4c: vf4c = SLOAD vf4a(0x1)
    0xf4d: vf4d(0x1) = CONST 
    0xf4f: vf4f(0xa0) = CONST 
    0xf51: vf51(0x2) = CONST 
    0xf53: vf53(0x10000000000000000000000000000000000000000) = EXP vf51(0x2), vf4f(0xa0)
    0xf54: vf54(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf53(0x10000000000000000000000000000000000000000), vf4d(0x1)
    0xf55: vf55 = AND vf54(0xffffffffffffffffffffffffffffffffffffffff), vf4c
    0xf56: vf56 = CALLER 
    0xf57: vf57 = EQ vf56, vf55
    0xf58: vf58(0xf60) = CONST 
    0xf5b: JUMPI vf58(0xf60), vf57

    Begin block 0xf5c
    prev=[0xf49], succ=[]
    =================================
    0xf5c: vf5c(0x0) = CONST 
    0xf5f: REVERT vf5c(0x0), vf5c(0x0)

    Begin block 0xf60
    prev=[0xf49], succ=[0xf70, 0x15e1e]
    =================================
    0xf61: vf61(0x1) = CONST 
    0xf63: vf63(0xa0) = CONST 
    0xf65: vf65(0x2) = CONST 
    0xf67: vf67(0x10000000000000000000000000000000000000000) = EXP vf65(0x2), vf63(0xa0)
    0xf68: vf68(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf67(0x10000000000000000000000000000000000000000), vf61(0x1)
    0xf6a: vf6a = AND vf49arg0, vf68(0xffffffffffffffffffffffffffffffffffffffff)
    0xf6b: vf6b = ISZERO vf6a
    0xf6c: vf6c(0x15e1e) = CONST 
    0xf6f: JUMPI vf6c(0x15e1e), vf6b

    Begin block 0xf70
    prev=[0xf60], succ=[0x15e8a]
    =================================
    0xf70: vf70(0x1) = CONST 
    0xf73: vf73 = SLOAD vf70(0x1)
    0xf74: vf74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf89: vf89(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf74(0xffffffffffffffffffffffffffffffffffffffff)
    0xf8a: vf8a = AND vf89(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf73
    0xf8b: vf8b(0x1) = CONST 
    0xf8d: vf8d(0xa0) = CONST 
    0xf8f: vf8f(0x2) = CONST 
    0xf91: vf91(0x10000000000000000000000000000000000000000) = EXP vf8f(0x2), vf8d(0xa0)
    0xf92: vf92(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf91(0x10000000000000000000000000000000000000000), vf8b(0x1)
    0xf94: vf94 = AND vf49arg0, vf92(0xffffffffffffffffffffffffffffffffffffffff)
    0xf95: vf95 = OR vf94, vf8a
    0xf97: SSTORE vf70(0x1), vf95
    0x83f8: v83f8(0x15e8a) = CONST 
    0x8418: JUMP v83f8(0x15e8a)

    Begin block 0x15e8a
    prev=[0xf70], succ=[]
    =================================
    0x15e8c: RETURNPRIVATE vf49arg1

    Begin block 0x15e1e
    prev=[0xf60], succ=[]
    =================================
    0x15e20: RETURNPRIVATE vf49arg1

}

function 0xfb0(vfb0arg0, vfb0arg1, vfb0arg2) private {
    Begin block 0xfb0
    prev=[], succ=[0xfbc, 0x15e40]
    =================================
    0xfb3: vfb3 = ADD vfb0arg0, vfb0arg1
    0xfb6: vfb6 = LT vfb3, vfb0arg1
    0xfb7: vfb7 = ISZERO vfb6
    0xfb8: vfb8(0x15e40) = CONST 
    0xfbb: JUMPI vfb8(0x15e40), vfb7

    Begin block 0xfbc
    prev=[0xfb0], succ=[]
    =================================
    0xfbc: THROW 

    Begin block 0x15e40
    prev=[0xfb0], succ=[]
    =================================
    0x15e45: RETURNPRIVATE vfb0arg2, vfb3

}

function 0xfbd(vfbdarg0, vfbdarg1, vfbdarg2) private {
    Begin block 0xfbd
    prev=[], succ=[0xfc8, 0xfc9]
    =================================
    0xfbe: vfbe(0x0) = CONST 
    0xfc2: vfc2 = GT vfbdarg0, vfbdarg1
    0xfc3: vfc3 = ISZERO vfc2
    0xfc4: vfc4(0xfc9) = CONST 
    0xfc7: JUMPI vfc4(0xfc9), vfc3

    Begin block 0xfc8
    prev=[0xfbd], succ=[]
    =================================
    0xfc8: THROW 

    Begin block 0xfc9
    prev=[0xfbd], succ=[]
    =================================
    0xfcc: vfcc = SUB vfbdarg1, vfbdarg0
    0xfce: RETURNPRIVATE vfbdarg2, vfcc

}

