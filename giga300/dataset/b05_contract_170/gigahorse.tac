// ---- Gigahorse recovered facts ----
// Contract: b05_contract_170
// Public functions (29):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   buyToken()  [0xa4821719]
//   changeEndBlock(uint256)  [0x82222674]
//   decimals()  [0x313ce567]
//   drain()  [0x9890220b]
//   emergencyFlag()  [0xb4007cda]
//   emergencyToggle()  [0xa53598]
//   ethFundDeposit()  [0xa81c3bdf]
//   fallback()  [0x00000000]
//   finalBlockNumber()  [0x7007adc9]
//   fundingEndBlock()  [0x91b43d13]
//   fundingStartBlock()  [0xd648a647]
//   minTokenPurchaseAmount()  [0x96a942c7]
//   mint(address,uint256)  [0x40c10f19]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   preSaleBlockNumber()  [0x52030899]
//   symbol()  [0x95d89b41]
//   tokenCreationCap()  [0x6f7920fd]
//   tokenCreationPreSaleCap()  [0x37d044cd]
//   tokenCrowdsaleRate()  [0xdd8d149d]
//   tokenPreSaleRate()  [0x2213c7db]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   version()  [0x54fd4d50]
// Storage (9 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (3):
//   changeEndBlock(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   emergencyToggle() guarded by stor0x3_0_19 [owner/access-guarded]
//   mint(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x47d1e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x35b1e: v35b1e(0x47d1e) = CONST 
    0x35b3e: JUMPI v35b1e(0x47d1e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x4871e]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa53598) = CONST 
    0x3b: v3b = EQ v37(0xa53598), v35
    0x3651e: v3651e(0x4871e) = CONST 
    0x3653e: JUMPI v3651e(0x4871e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x4911e]
    =================================
    0x41: v41(0x6fdde03) = CONST 
    0x46: v46 = EQ v41(0x6fdde03), v35
    0x36f1e: v36f1e(0x4911e) = CONST 
    0x36f3e: JUMPI v36f1e(0x4911e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x49b1e]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v35
    0x3791e: v3791e(0x49b1e) = CONST 
    0x3793e: JUMPI v3791e(0x49b1e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x4a51e]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v35
    0x3831e: v3831e(0x4a51e) = CONST 
    0x3833e: JUMPI v3831e(0x4a51e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x4af1e]
    =================================
    0x62: v62(0x2213c7db) = CONST 
    0x67: v67 = EQ v62(0x2213c7db), v35
    0x38d1e: v38d1e(0x4af1e) = CONST 
    0x38d3e: JUMPI v38d1e(0x4af1e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x4b91e]
    =================================
    0x6d: v6d(0x23b872dd) = CONST 
    0x72: v72 = EQ v6d(0x23b872dd), v35
    0x3971e: v3971e(0x4b91e) = CONST 
    0x3973e: JUMPI v3971e(0x4b91e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x4c31e]
    =================================
    0x78: v78(0x313ce567) = CONST 
    0x7d: v7d = EQ v78(0x313ce567), v35
    0x3a11e: v3a11e(0x4c31e) = CONST 
    0x3a13e: JUMPI v3a11e(0x4c31e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x4cd1e]
    =================================
    0x83: v83(0x37d044cd) = CONST 
    0x88: v88 = EQ v83(0x37d044cd), v35
    0x3ab1e: v3ab1e(0x4cd1e) = CONST 
    0x3ab3e: JUMPI v3ab1e(0x4cd1e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x4d71e]
    =================================
    0x8e: v8e(0x40c10f19) = CONST 
    0x93: v93 = EQ v8e(0x40c10f19), v35
    0x3b51e: v3b51e(0x4d71e) = CONST 
    0x3b53e: JUMPI v3b51e(0x4d71e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x4e11e]
    =================================
    0x99: v99(0x52030899) = CONST 
    0x9e: v9e = EQ v99(0x52030899), v35
    0x3bf1e: v3bf1e(0x4e11e) = CONST 
    0x3bf3e: JUMPI v3bf1e(0x4e11e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x4eb1e]
    =================================
    0xa4: va4(0x54fd4d50) = CONST 
    0xa9: va9 = EQ va4(0x54fd4d50), v35
    0x3c91e: v3c91e(0x4eb1e) = CONST 
    0x3c93e: JUMPI v3c91e(0x4eb1e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x4f51e]
    =================================
    0xaf: vaf(0x6f7920fd) = CONST 
    0xb4: vb4 = EQ vaf(0x6f7920fd), v35
    0x3d31e: v3d31e(0x4f51e) = CONST 
    0x3d33e: JUMPI v3d31e(0x4f51e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x4ff1e]
    =================================
    0xba: vba(0x7007adc9) = CONST 
    0xbf: vbf = EQ vba(0x7007adc9), v35
    0x3dd1e: v3dd1e(0x4ff1e) = CONST 
    0x3dd3e: JUMPI v3dd1e(0x4ff1e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x5091e]
    =================================
    0xc5: vc5(0x70a08231) = CONST 
    0xca: vca = EQ vc5(0x70a08231), v35
    0x3e71e: v3e71e(0x5091e) = CONST 
    0x3e73e: JUMPI v3e71e(0x5091e), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x5131e]
    =================================
    0xd0: vd0(0x82222674) = CONST 
    0xd5: vd5 = EQ vd0(0x82222674), v35
    0x3f11e: v3f11e(0x5131e) = CONST 
    0x3f13e: JUMPI v3f11e(0x5131e), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x51d1e]
    =================================
    0xdb: vdb(0x8da5cb5b) = CONST 
    0xe0: ve0 = EQ vdb(0x8da5cb5b), v35
    0x3fb1e: v3fb1e(0x51d1e) = CONST 
    0x3fb3e: JUMPI v3fb1e(0x51d1e), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x5271e]
    =================================
    0xe6: ve6(0x91b43d13) = CONST 
    0xeb: veb = EQ ve6(0x91b43d13), v35
    0x4051e: v4051e(0x5271e) = CONST 
    0x4053e: JUMPI v4051e(0x5271e), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x5311e]
    =================================
    0xf1: vf1(0x95d89b41) = CONST 
    0xf6: vf6 = EQ vf1(0x95d89b41), v35
    0x40f1e: v40f1e(0x5311e) = CONST 
    0x40f3e: JUMPI v40f1e(0x5311e), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x53b1e]
    =================================
    0xfc: vfc(0x96a942c7) = CONST 
    0x101: v101 = EQ vfc(0x96a942c7), v35
    0x4191e: v4191e(0x53b1e) = CONST 
    0x4193e: JUMPI v4191e(0x53b1e), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x5451e]
    =================================
    0x107: v107(0x9890220b) = CONST 
    0x10c: v10c = EQ v107(0x9890220b), v35
    0x4231e: v4231e(0x5451e) = CONST 
    0x4233e: JUMPI v4231e(0x5451e), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x54f1e]
    =================================
    0x112: v112(0xa4821719) = CONST 
    0x117: v117 = EQ v112(0xa4821719), v35
    0x42d1e: v42d1e(0x54f1e) = CONST 
    0x42d3e: JUMPI v42d1e(0x54f1e), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x5591e]
    =================================
    0x11d: v11d(0xa81c3bdf) = CONST 
    0x122: v122 = EQ v11d(0xa81c3bdf), v35
    0x4371e: v4371e(0x5591e) = CONST 
    0x4373e: JUMPI v4371e(0x5591e), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x5631e]
    =================================
    0x128: v128(0xa9059cbb) = CONST 
    0x12d: v12d = EQ v128(0xa9059cbb), v35
    0x4411e: v4411e(0x5631e) = CONST 
    0x4413e: JUMPI v4411e(0x5631e), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x56d1e]
    =================================
    0x133: v133(0xb4007cda) = CONST 
    0x138: v138 = EQ v133(0xb4007cda), v35
    0x44b1e: v44b1e(0x56d1e) = CONST 
    0x44b3e: JUMPI v44b1e(0x56d1e), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x5771e]
    =================================
    0x13e: v13e(0xd648a647) = CONST 
    0x143: v143 = EQ v13e(0xd648a647), v35
    0x4551e: v4551e(0x5771e) = CONST 
    0x4553e: JUMPI v4551e(0x5771e), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x5811e]
    =================================
    0x149: v149(0xdd62ed3e) = CONST 
    0x14e: v14e = EQ v149(0xdd62ed3e), v35
    0x45f1e: v45f1e(0x5811e) = CONST 
    0x45f3e: JUMPI v45f1e(0x5811e), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x58b1e]
    =================================
    0x154: v154(0xdd8d149d) = CONST 
    0x159: v159 = EQ v154(0xdd8d149d), v35
    0x4691e: v4691e(0x58b1e) = CONST 
    0x4693e: JUMPI v4691e(0x58b1e), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x47d1e, 0x5951e]
    =================================
    0x15f: v15f(0xf2fde38b) = CONST 
    0x164: v164 = EQ v15f(0xf2fde38b), v35
    0x4731e: v4731e(0x5951e) = CONST 
    0x4733e: JUMPI v4731e(0x5951e), v164

    Begin block 0x47d1e
    prev=[0x0, 0x15e], succ=[]
    =================================
    0x47d3e: v47d3e(0x169) = CONST 
    0x47d5e: CALLPRIVATE v47d3e(0x169)

    Begin block 0x5951e
    prev=[0x15e], succ=[]
    =================================
    0x5953e: v5953e(0x862) = CONST 
    0x5955e: CALLPRIVATE v5953e(0x862)

    Begin block 0x58b1e
    prev=[0x153], succ=[]
    =================================
    0x58b3e: v58b3e(0x839) = CONST 
    0x58b5e: CALLPRIVATE v58b3e(0x839)

    Begin block 0x5811e
    prev=[0x148], succ=[]
    =================================
    0x5813e: v5813e(0x7cd) = CONST 
    0x5815e: CALLPRIVATE v5813e(0x7cd)

    Begin block 0x5771e
    prev=[0x13d], succ=[]
    =================================
    0x5773e: v5773e(0x7a4) = CONST 
    0x5775e: CALLPRIVATE v5773e(0x7a4)

    Begin block 0x56d1e
    prev=[0x132], succ=[]
    =================================
    0x56d3e: v56d3e(0x777) = CONST 
    0x56d5e: CALLPRIVATE v56d3e(0x777)

    Begin block 0x5631e
    prev=[0x127], succ=[]
    =================================
    0x5633e: v5633e(0x71d) = CONST 
    0x5635e: CALLPRIVATE v5633e(0x71d)

    Begin block 0x5591e
    prev=[0x11c], succ=[]
    =================================
    0x5593e: v5593e(0x6c8) = CONST 
    0x5595e: CALLPRIVATE v5593e(0x6c8)

    Begin block 0x54f1e
    prev=[0x111], succ=[]
    =================================
    0x54f3e: v54f3e(0x6be) = CONST 
    0x54f5e: CALLPRIVATE v54f3e(0x6be)

    Begin block 0x5451e
    prev=[0x106], succ=[]
    =================================
    0x5453e: v5453e(0x6a9) = CONST 
    0x5455e: CALLPRIVATE v5453e(0x6a9)

    Begin block 0x53b1e
    prev=[0xfb], succ=[]
    =================================
    0x53b3e: v53b3e(0x680) = CONST 
    0x53b5e: CALLPRIVATE v53b3e(0x680)

    Begin block 0x5311e
    prev=[0xf0], succ=[]
    =================================
    0x5313e: v5313e(0x5f2) = CONST 
    0x5315e: CALLPRIVATE v5313e(0x5f2)

    Begin block 0x5271e
    prev=[0xe5], succ=[]
    =================================
    0x5273e: v5273e(0x5c9) = CONST 
    0x5275e: CALLPRIVATE v5273e(0x5c9)

    Begin block 0x51d1e
    prev=[0xda], succ=[]
    =================================
    0x51d3e: v51d3e(0x574) = CONST 
    0x51d5e: CALLPRIVATE v51d3e(0x574)

    Begin block 0x5131e
    prev=[0xcf], succ=[]
    =================================
    0x5133e: v5133e(0x53d) = CONST 
    0x5135e: CALLPRIVATE v5133e(0x53d)

    Begin block 0x5091e
    prev=[0xc4], succ=[]
    =================================
    0x5093e: v5093e(0x4f0) = CONST 
    0x5095e: CALLPRIVATE v5093e(0x4f0)

    Begin block 0x4ff1e
    prev=[0xb9], succ=[]
    =================================
    0x4ff3e: v4ff3e(0x4c7) = CONST 
    0x4ff5e: CALLPRIVATE v4ff3e(0x4c7)

    Begin block 0x4f51e
    prev=[0xae], succ=[]
    =================================
    0x4f53e: v4f53e(0x49e) = CONST 
    0x4f55e: CALLPRIVATE v4f53e(0x49e)

    Begin block 0x4eb1e
    prev=[0xa3], succ=[]
    =================================
    0x4eb3e: v4eb3e(0x410) = CONST 
    0x4eb5e: CALLPRIVATE v4eb3e(0x410)

    Begin block 0x4e11e
    prev=[0x98], succ=[]
    =================================
    0x4e13e: v4e13e(0x3e7) = CONST 
    0x4e15e: CALLPRIVATE v4e13e(0x3e7)

    Begin block 0x4d71e
    prev=[0x8d], succ=[]
    =================================
    0x4d73e: v4d73e(0x38d) = CONST 
    0x4d75e: CALLPRIVATE v4d73e(0x38d)

    Begin block 0x4cd1e
    prev=[0x82], succ=[]
    =================================
    0x4cd3e: v4cd3e(0x364) = CONST 
    0x4cd5e: CALLPRIVATE v4cd3e(0x364)

    Begin block 0x4c31e
    prev=[0x77], succ=[]
    =================================
    0x4c33e: v4c33e(0x33b) = CONST 
    0x4c35e: CALLPRIVATE v4c33e(0x33b)

    Begin block 0x4b91e
    prev=[0x6c], succ=[]
    =================================
    0x4b93e: v4b93e(0x2c2) = CONST 
    0x4b95e: CALLPRIVATE v4b93e(0x2c2)

    Begin block 0x4af1e
    prev=[0x61], succ=[]
    =================================
    0x4af3e: v4af3e(0x299) = CONST 
    0x4af5e: CALLPRIVATE v4af3e(0x299)

    Begin block 0x4a51e
    prev=[0x56], succ=[]
    =================================
    0x4a53e: v4a53e(0x270) = CONST 
    0x4a55e: CALLPRIVATE v4a53e(0x270)

    Begin block 0x49b1e
    prev=[0x4b], succ=[]
    =================================
    0x49b3e: v49b3e(0x216) = CONST 
    0x49b5e: CALLPRIVATE v49b3e(0x216)

    Begin block 0x4911e
    prev=[0x40], succ=[]
    =================================
    0x4913e: v4913e(0x188) = CONST 
    0x4915e: CALLPRIVATE v4913e(0x188)

    Begin block 0x4871e
    prev=[0xd], succ=[]
    =================================
    0x4873e: v4873e(0x173) = CONST 
    0x4875e: CALLPRIVATE v4873e(0x173)

}

function 0x1141(v1141arg0) private {
    Begin block 0x1141
    prev=[], succ=[0x1199, 0x119d]
    =================================
    0x1142: v1142(0x3) = CONST 
    0x1144: v1144(0x0) = CONST 
    0x1147: v1147 = SLOAD v1142(0x3)
    0x1149: v1149(0x100) = CONST 
    0x114c: v114c(0x1) = EXP v1149(0x100), v1144(0x0)
    0x114e: v114e = DIV v1147, v114c(0x1)
    0x114f: v114f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1164: v1164 = AND v114f(0xffffffffffffffffffffffffffffffffffffffff), v114e
    0x1165: v1165(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117a: v117a = AND v1165(0xffffffffffffffffffffffffffffffffffffffff), v1164
    0x117b: v117b = CALLER 
    0x117c: v117c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1191: v1191 = AND v117c(0xffffffffffffffffffffffffffffffffffffffff), v117b
    0x1192: v1192 = EQ v1191, v117a
    0x1193: v1193 = ISZERO v1192
    0x1194: v1194 = ISZERO v1193
    0x1195: v1195(0x119d) = CONST 
    0x1198: JUMPI v1195(0x119d), v1194

    Begin block 0x1199
    prev=[0x1141], succ=[]
    =================================
    0x1199: v1199(0x0) = CONST 
    0x119c: REVERT v1199(0x0), v1199(0x0)

    Begin block 0x119d
    prev=[0x1141], succ=[0x1204, 0x1208]
    =================================
    0x119e: v119e(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12) = CONST 
    0x11b3: v11b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c8: v11c8(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12) = AND v11b3(0xffffffffffffffffffffffffffffffffffffffff), v119e(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12)
    0x11c9: v11c9(0x8fc) = CONST 
    0x11cc: v11cc = ADDRESS 
    0x11cd: v11cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e2: v11e2 = AND v11cd(0xffffffffffffffffffffffffffffffffffffffff), v11cc
    0x11e3: v11e3 = BALANCE v11e2
    0x11e6: v11e6 = ISZERO v11e3
    0x11e7: v11e7 = MUL v11e6, v11c9(0x8fc)
    0x11e9: v11e9(0x40) = CONST 
    0x11eb: v11eb = MLOAD v11e9(0x40)
    0x11ec: v11ec(0x0) = CONST 
    0x11ee: v11ee(0x40) = CONST 
    0x11f0: v11f0 = MLOAD v11ee(0x40)
    0x11f3: v11f3 = SUB v11eb, v11f0
    0x11f8: v11f8 = CALL v11e7, v11c8(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12), v11e3, v11f0, v11f3, v11f0, v11ec(0x0)
    0x11fe: v11fe = ISZERO v11f8
    0x11ff: v11ff = ISZERO v11fe
    0x1200: v1200(0x1208) = CONST 
    0x1203: JUMPI v1200(0x1208), v11ff

    Begin block 0x1204
    prev=[0x119d], succ=[]
    =================================
    0x1204: v1204(0x0) = CONST 
    0x1207: REVERT v1204(0x0), v1204(0x0)

    Begin block 0x1208
    prev=[0x119d], succ=[]
    =================================
    0x1209: RETURNPRIVATE v1141arg0

}

function 0x120a(v120aarg0) private {
    Begin block 0x120a
    prev=[], succ=[0x1212]
    =================================
    0x120b: v120b(0x1212) = CONST 
    0x120e: v120e(0x89b) = CONST 
    0x1211: CALLPRIVATE v120e(0x89b), v120b(0x1212)

    Begin block 0x1212
    prev=[0x120a], succ=[]
    =================================
    0x1213: RETURNPRIVATE v120aarg0

}

function 0x122c(v122carg0, v122carg1, v122carg2) private {
    Begin block 0x122c
    prev=[], succ=[0x1278, 0x127d]
    =================================
    0x122d: v122d(0x0) = CONST 
    0x1230: v1230(0x1) = CONST 
    0x1232: v1232(0x0) = CONST 
    0x1234: v1234 = CALLER 
    0x1235: v1235(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124a: v124a = AND v1235(0xffffffffffffffffffffffffffffffffffffffff), v1234
    0x124b: v124b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1260: v1260 = AND v124b(0xffffffffffffffffffffffffffffffffffffffff), v124a
    0x1262: MSTORE v1232(0x0), v1260
    0x1263: v1263(0x20) = CONST 
    0x1265: v1265(0x20) = ADD v1263(0x20), v1232(0x0)
    0x1268: MSTORE v1265(0x20), v1230(0x1)
    0x1269: v1269(0x20) = CONST 
    0x126b: v126b(0x40) = ADD v1269(0x20), v1265(0x20)
    0x126c: v126c(0x0) = CONST 
    0x126e: v126e = SHA3 v126c(0x0), v126b(0x40)
    0x126f: v126f = SLOAD v126e
    0x1270: v1270 = LT v126f, v122carg0
    0x1271: v1271 = ISZERO v1270
    0x1273: v1273 = ISZERO v1271
    0x1274: v1274(0x127d) = CONST 
    0x1277: JUMPI v1274(0x127d), v1273

    Begin block 0x1278
    prev=[0x122c], succ=[0x127d]
    =================================
    0x1279: v1279(0x0) = CONST 
    0x127c: v127c = GT v122carg0, v1279(0x0)
    0x99d6: v99d6(0x127d) = CONST 
    0x99f6: JUMP v99d6(0x127d)

    Begin block 0x127d
    prev=[0x122c, 0x1278], succ=[0x1283, 0x138a]
    =================================
    0x127d_0x0: v127d_0 = PHI v1271, v127c
    0x127e: v127e = ISZERO v127d_0
    0x127f: v127f(0x138a) = CONST 
    0x1282: JUMPI v127f(0x138a), v127e

    Begin block 0x1283
    prev=[0x127d], succ=[0x1ac80]
    =================================
    0x1284: v1284(0x1) = CONST 
    0x1286: v1286(0x0) = CONST 
    0x1288: v1288 = CALLER 
    0x1289: v1289(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129e: v129e = AND v1289(0xffffffffffffffffffffffffffffffffffffffff), v1288
    0x129f: v129f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b4: v12b4 = AND v129f(0xffffffffffffffffffffffffffffffffffffffff), v129e
    0x12b6: MSTORE v1286(0x0), v12b4
    0x12b7: v12b7(0x20) = CONST 
    0x12b9: v12b9(0x20) = ADD v12b7(0x20), v1286(0x0)
    0x12bc: MSTORE v12b9(0x20), v1284(0x1)
    0x12bd: v12bd(0x20) = CONST 
    0x12bf: v12bf(0x40) = ADD v12bd(0x20), v12b9(0x20)
    0x12c0: v12c0(0x0) = CONST 
    0x12c2: v12c2 = SHA3 v12c0(0x0), v12bf(0x40)
    0x12c3: v12c3(0x0) = CONST 
    0x12c7: v12c7 = SLOAD v12c2
    0x12c8: v12c8 = SUB v12c7, v122carg0
    0x12ce: SSTORE v12c2, v12c8
    0x12d1: v12d1(0x1) = CONST 
    0x12d3: v12d3(0x0) = CONST 
    0x12d6: v12d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12eb: v12eb = AND v12d6(0xffffffffffffffffffffffffffffffffffffffff), v122carg1
    0x12ec: v12ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1301: v1301 = AND v12ec(0xffffffffffffffffffffffffffffffffffffffff), v12eb
    0x1303: MSTORE v12d3(0x0), v1301
    0x1304: v1304(0x20) = CONST 
    0x1306: v1306(0x20) = ADD v1304(0x20), v12d3(0x0)
    0x1309: MSTORE v1306(0x20), v12d1(0x1)
    0x130a: v130a(0x20) = CONST 
    0x130c: v130c(0x40) = ADD v130a(0x20), v1306(0x20)
    0x130d: v130d(0x0) = CONST 
    0x130f: v130f = SHA3 v130d(0x0), v130c(0x40)
    0x1310: v1310(0x0) = CONST 
    0x1314: v1314 = SLOAD v130f
    0x1315: v1315 = ADD v1314, v122carg0
    0x131b: SSTORE v130f, v1315
    0x131e: v131e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1333: v1333 = AND v131e(0xffffffffffffffffffffffffffffffffffffffff), v122carg1
    0x1334: v1334 = CALLER 
    0x1335: v1335(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x134a: v134a = AND v1335(0xffffffffffffffffffffffffffffffffffffffff), v1334
    0x134b: v134b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x136d: v136d(0x40) = CONST 
    0x136f: v136f = MLOAD v136d(0x40)
    0x1373: MSTORE v136f, v122carg0
    0x1374: v1374(0x20) = CONST 
    0x1376: v1376 = ADD v1374(0x20), v136f
    0x137a: v137a(0x40) = CONST 
    0x137c: v137c = MLOAD v137a(0x40)
    0x137f: v137f = SUB v1376, v137c
    0x1381: LOG3 v137c, v137f, v134b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v134a, v1333
    0x1382: v1382(0x1) = CONST 
    0x1386: v1386(0x1ac80) = CONST 
    0x1389: JUMP v1386(0x1ac80)

    Begin block 0x1ac80
    prev=[0x1283], succ=[]
    =================================
    0x1ac85: RETURNPRIVATE v122carg2, v1382(0x1)

    Begin block 0x138a
    prev=[0x127d], succ=[0x1ad31]
    =================================
    0x138b: v138b(0x0) = CONST 
    0xa3d6: va3d6(0x1ad31) = CONST 
    0xa3f6: JUMP va3d6(0x1ad31)

    Begin block 0x1ad31
    prev=[0x138a], succ=[]
    =================================
    0x1ad36: RETURNPRIVATE v122carg2, v138b(0x0)

}

function 0x143b(v143barg0, v143barg1) private {
    Begin block 0x143b
    prev=[], succ=[0x1493, 0x1497]
    =================================
    0x143c: v143c(0x3) = CONST 
    0x143e: v143e(0x0) = CONST 
    0x1441: v1441 = SLOAD v143c(0x3)
    0x1443: v1443(0x100) = CONST 
    0x1446: v1446(0x1) = EXP v1443(0x100), v143e(0x0)
    0x1448: v1448 = DIV v1441, v1446(0x1)
    0x1449: v1449(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145e: v145e = AND v1449(0xffffffffffffffffffffffffffffffffffffffff), v1448
    0x145f: v145f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1474: v1474 = AND v145f(0xffffffffffffffffffffffffffffffffffffffff), v145e
    0x1475: v1475 = CALLER 
    0x1476: v1476(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148b: v148b = AND v1476(0xffffffffffffffffffffffffffffffffffffffff), v1475
    0x148c: v148c = EQ v148b, v1474
    0x148d: v148d = ISZERO v148c
    0x148e: v148e = ISZERO v148d
    0x148f: v148f(0x1497) = CONST 
    0x1492: JUMPI v148f(0x1497), v148e

    Begin block 0x1493
    prev=[0x143b], succ=[]
    =================================
    0x1493: v1493(0x0) = CONST 
    0x1496: REVERT v1493(0x0), v1493(0x0)

    Begin block 0x1497
    prev=[0x143b], succ=[0x14ce, 0x1aca5]
    =================================
    0x1498: v1498(0x0) = CONST 
    0x149a: v149a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14af: v14af(0x0) = AND v149a(0xffffffffffffffffffffffffffffffffffffffff), v1498(0x0)
    0x14b1: v14b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c6: v14c6 = AND v14b1(0xffffffffffffffffffffffffffffffffffffffff), v143barg0
    0x14c7: v14c7 = EQ v14c6, v14af(0x0)
    0x14c8: v14c8 = ISZERO v14c7
    0x14c9: v14c9 = ISZERO v14c8
    0x14ca: v14ca(0x1aca5) = CONST 
    0x14cd: JUMPI v14ca(0x1aca5), v14c9

    Begin block 0x14ce
    prev=[0x1497], succ=[0x1ad0f]
    =================================
    0x14cf: v14cf(0x3) = CONST 
    0x14d1: v14d1(0x0) = CONST 
    0x14d3: v14d3(0x100) = CONST 
    0x14d6: v14d6(0x1) = EXP v14d3(0x100), v14d1(0x0)
    0x14d8: v14d8 = SLOAD v14cf(0x3)
    0x14da: v14da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ef: v14ef(0xffffffffffffffffffffffffffffffffffffffff) = MUL v14da(0xffffffffffffffffffffffffffffffffffffffff), v14d6(0x1)
    0x14f0: v14f0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v14ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x14f1: v14f1 = AND v14f0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v14d8
    0x14f4: v14f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1509: v1509 = AND v14f4(0xffffffffffffffffffffffffffffffffffffffff), v143barg0
    0x150a: v150a = MUL v1509, v14d6(0x1)
    0x150b: v150b = OR v150a, v14f1
    0x150d: SSTORE v14cf(0x3), v150b
    0xadd6: vadd6(0x1ad0f) = CONST 
    0xadf6: JUMP vadd6(0x1ad0f)

    Begin block 0x1ad0f
    prev=[0x14ce], succ=[]
    =================================
    0x1ad11: RETURNPRIVATE v143barg1

    Begin block 0x1aca5
    prev=[0x1497], succ=[]
    =================================
    0x1aca7: RETURNPRIVATE v143barg1

}

function 0x1512(v1512arg0) private {
    Begin block 0x1512
    prev=[], succ=[0x1523]
    =================================
    0x1513: v1513(0x0) = CONST 
    0x1515: v1515(0x1523) = CONST 
    0x1518: v1518(0x6) = CONST 
    0x151a: v151a = SLOAD v1518(0x6)
    0x151b: v151b(0x295f1) = CONST 
    0x151f: v151f(0x1586) = CONST 
    0x1522: v1522_0 = CALLPRIVATE v151f(0x1586), v151b(0x295f1), v151a, v1515(0x1523)

    Begin block 0x1523
    prev=[0x1512], succ=[0x152c, 0x153b]
    =================================
    0x1524: v1524 = NUMBER 
    0x1525: v1525 = LT v1524, v1522_0
    0x1527: v1527 = ISZERO v1525
    0x1528: v1528(0x153b) = CONST 
    0x152b: JUMPI v1528(0x153b), v1527

    Begin block 0x152c
    prev=[0x1523], succ=[0x153b]
    =================================
    0x152d: v152d(0x12) = CONST 
    0x152f: v152f(0xa) = CONST 
    0x1531: v1531(0xde0b6b3a7640000) = EXP v152f(0xa), v152d(0x12)
    0x1532: v1532(0x989680) = CONST 
    0x1536: v1536(0x84595161401484a000000) = MUL v1532(0x989680), v1531(0xde0b6b3a7640000)
    0x1537: v1537(0x0) = CONST 
    0x1539: v1539 = SLOAD v1537(0x0)
    0x153a: v153a = LT v1539, v1536(0x84595161401484a000000)
    0xb7d6: vb7d6(0x153b) = CONST 
    0xb7f6: JUMP vb7d6(0x153b)

    Begin block 0x153b
    prev=[0x1523, 0x152c], succ=[0x1541, 0x154a]
    =================================
    0x153b_0x0: v153b_0 = PHI v1525, v153a
    0x153c: v153c = ISZERO v153b_0
    0x153d: v153d(0x154a) = CONST 
    0x1540: JUMPI v153d(0x154a), v153c

    Begin block 0x1541
    prev=[0x153b], succ=[0x1acc7]
    =================================
    0x1541: v1541(0x36b) = CONST 
    0x1546: v1546(0x1acc7) = CONST 
    0x1549: JUMP v1546(0x1acc7)

    Begin block 0x1acc7
    prev=[0x1541], succ=[]
    =================================
    0x1acc9: RETURNPRIVATE v1512arg0, v1541(0x36b)

    Begin block 0x154a
    prev=[0x153b], succ=[0x1ad7d]
    =================================
    0x154b: v154b(0x2bc) = CONST 
    0xc1d6: vc1d6(0x1ad7d) = CONST 
    0xc1f6: JUMP vc1d6(0x1ad7d)

    Begin block 0x1ad7d
    prev=[0x154a], succ=[]
    =================================
    0x1ad7f: RETURNPRIVATE v1512arg0, v154b(0x2bc)

}

function 0x1553(v1553arg0, v1553arg1, v1553arg2) private {
    Begin block 0x1553
    prev=[], succ=[0x1565, 0x1574]
    =================================
    0x1554: v1554(0x0) = CONST 
    0x1559: v1559 = MUL v1553arg1, v1553arg0
    0x155c: v155c(0x0) = CONST 
    0x155f: v155f = EQ v1553arg1, v155c(0x0)
    0x1561: v1561(0x1574) = CONST 
    0x1564: JUMPI v1561(0x1574), v155f

    Begin block 0x1565
    prev=[0x1553], succ=[0x1570, 0x1571]
    =================================
    0x156a: v156a = ISZERO v1553arg1
    0x156b: v156b = ISZERO v156a
    0x156c: v156c(0x1571) = CONST 
    0x156f: JUMPI v156c(0x1571), v156b

    Begin block 0x1570
    prev=[0x1565], succ=[]
    =================================
    0x1570: THROW 

    Begin block 0x1571
    prev=[0x1565], succ=[0x1574]
    =================================
    0x1572: v1572 = DIV v1559, v1553arg1
    0x1573: v1573 = EQ v1572, v1553arg0
    0xcbd6: vcbd6(0x1574) = CONST 
    0xcbf6: JUMP vcbd6(0x1574)

    Begin block 0x1574
    prev=[0x1553, 0x1571], succ=[0x157b, 0x157c]
    =================================
    0x1574_0x0: v1574_0 = PHI v155f, v1573
    0x1575: v1575 = ISZERO v1574_0
    0x1576: v1576 = ISZERO v1575
    0x1577: v1577(0x157c) = CONST 
    0x157a: JUMPI v1577(0x157c), v1576

    Begin block 0x157b
    prev=[0x1574], succ=[]
    =================================
    0x157b: THROW 

    Begin block 0x157c
    prev=[0x1574], succ=[]
    =================================
    0x1585: RETURNPRIVATE v1553arg2, v1559

}

function 0x1586(v1586arg0, v1586arg1, v1586arg2) private {
    Begin block 0x1586
    prev=[], succ=[0x1599, 0x159e]
    =================================
    0x1587: v1587(0x0) = CONST 
    0x158c: v158c = ADD v1586arg1, v1586arg0
    0x1591: v1591 = LT v158c, v1586arg1
    0x1592: v1592 = ISZERO v1591
    0x1594: v1594 = ISZERO v1592
    0x1595: v1595(0x159e) = CONST 
    0x1598: JUMPI v1595(0x159e), v1594

    Begin block 0x1599
    prev=[0x1586], succ=[0x159e]
    =================================
    0x159c: v159c = LT v158c, v1586arg0
    0x159d: v159d = ISZERO v159c
    0xd5d6: vd5d6(0x159e) = CONST 
    0xd5f6: JUMP vd5d6(0x159e)

    Begin block 0x159e
    prev=[0x1586, 0x1599], succ=[0x15a5, 0x15a6]
    =================================
    0x159e_0x0: v159e_0 = PHI v1592, v159d
    0x159f: v159f = ISZERO v159e_0
    0x15a0: v15a0 = ISZERO v159f
    0x15a1: v15a1(0x15a6) = CONST 
    0x15a4: JUMPI v15a1(0x15a6), v15a0

    Begin block 0x15a5
    prev=[0x159e], succ=[]
    =================================
    0x15a5: THROW 

    Begin block 0x15a6
    prev=[0x159e], succ=[]
    =================================
    0x15af: RETURNPRIVATE v1586arg2, v158c

}

function fallback()() public {
    Begin block 0x169
    prev=[], succ=[0x171]
    =================================
    0x16a: v16a(0x171) = CONST 
    0x16d: v16d(0x89b) = CONST 
    0x170: CALLPRIVATE v16d(0x89b), v16a(0x171)

    Begin block 0x171
    prev=[0x169], succ=[]
    =================================
    0x172: STOP 

}

function emergencyToggle()() public {
    Begin block 0x173
    prev=[], succ=[0x17a, 0x17e]
    =================================
    0x174: v174 = CALLVALUE 
    0x175: v175 = ISZERO v174
    0x176: v176(0x17e) = CONST 
    0x179: JUMPI v176(0x17e), v175

    Begin block 0x17a
    prev=[0x173], succ=[]
    =================================
    0x17a: v17a(0x0) = CONST 
    0x17d: REVERT v17a(0x0), v17a(0x0)

    Begin block 0x17e
    prev=[0x173], succ=[0x9bb]
    =================================
    0x17f: v17f(0x186) = CONST 
    0x182: v182(0x9bb) = CONST 
    0x185: JUMP v182(0x9bb)

    Begin block 0x9bb
    prev=[0x17e], succ=[0xa13, 0xa17]
    =================================
    0x9bc: v9bc(0x3) = CONST 
    0x9be: v9be(0x0) = CONST 
    0x9c1: v9c1 = SLOAD v9bc(0x3)
    0x9c3: v9c3(0x100) = CONST 
    0x9c6: v9c6(0x1) = EXP v9c3(0x100), v9be(0x0)
    0x9c8: v9c8 = DIV v9c1, v9c6(0x1)
    0x9c9: v9c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9de: v9de = AND v9c9(0xffffffffffffffffffffffffffffffffffffffff), v9c8
    0x9df: v9df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f4: v9f4 = AND v9df(0xffffffffffffffffffffffffffffffffffffffff), v9de
    0x9f5: v9f5 = CALLER 
    0x9f6: v9f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0b: va0b = AND v9f6(0xffffffffffffffffffffffffffffffffffffffff), v9f5
    0xa0c: va0c = EQ va0b, v9f4
    0xa0d: va0d = ISZERO va0c
    0xa0e: va0e = ISZERO va0d
    0xa0f: va0f(0xa17) = CONST 
    0xa12: JUMPI va0f(0xa17), va0e

    Begin block 0xa13
    prev=[0x9bb], succ=[]
    =================================
    0xa13: va13(0x0) = CONST 
    0xa16: REVERT va13(0x0), va13(0x0)

    Begin block 0xa17
    prev=[0x9bb], succ=[0x186]
    =================================
    0xa18: va18(0x5) = CONST 
    0xa1a: va1a(0x0) = CONST 
    0xa1d: va1d = SLOAD va18(0x5)
    0xa1f: va1f(0x100) = CONST 
    0xa22: va22(0x1) = EXP va1f(0x100), va1a(0x0)
    0xa24: va24 = DIV va1d, va22(0x1)
    0xa25: va25(0xff) = CONST 
    0xa27: va27 = AND va25(0xff), va24
    0xa28: va28 = ISZERO va27
    0xa29: va29(0x5) = CONST 
    0xa2b: va2b(0x0) = CONST 
    0xa2d: va2d(0x100) = CONST 
    0xa30: va30(0x1) = EXP va2d(0x100), va2b(0x0)
    0xa32: va32 = SLOAD va29(0x5)
    0xa34: va34(0xff) = CONST 
    0xa36: va36(0xff) = MUL va34(0xff), va30(0x1)
    0xa37: va37(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va36(0xff)
    0xa38: va38 = AND va37(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va32
    0xa3b: va3b = ISZERO va28
    0xa3c: va3c = ISZERO va3b
    0xa3d: va3d = MUL va3c, va30(0x1)
    0xa3e: va3e = OR va3d, va38
    0xa40: SSTORE va29(0x5), va3e
    0xa42: JUMP v17f(0x186)

    Begin block 0x186
    prev=[0xa17], succ=[]
    =================================
    0x187: STOP 

}

function name()() public {
    Begin block 0x188
    prev=[], succ=[0x18f, 0x193]
    =================================
    0x189: v189 = CALLVALUE 
    0x18a: v18a = ISZERO v189
    0x18b: v18b(0x193) = CONST 
    0x18e: JUMPI v18b(0x193), v18a

    Begin block 0x18f
    prev=[0x188], succ=[]
    =================================
    0x18f: v18f(0x0) = CONST 
    0x192: REVERT v18f(0x0), v18f(0x0)

    Begin block 0x193
    prev=[0x188], succ=[0xa43]
    =================================
    0x194: v194(0x19b) = CONST 
    0x197: v197(0xa43) = CONST 
    0x19a: JUMP v197(0xa43)

    Begin block 0xa43
    prev=[0x193], succ=[0x19b]
    =================================
    0xa44: va44(0x40) = CONST 
    0xa47: va47 = MLOAD va44(0x40)
    0xa4a: va4a = ADD va47, va44(0x40)
    0xa4b: va4b(0x40) = CONST 
    0xa4d: MSTORE va4b(0x40), va4a
    0xa4f: va4f(0x7) = CONST 
    0xa52: MSTORE va47, va4f(0x7)
    0xa53: va53(0x20) = CONST 
    0xa55: va55 = ADD va53(0x20), va47
    0xa56: va56(0x474c58436f696e00000000000000000000000000000000000000000000000000) = CONST 
    0xa78: MSTORE va55, va56(0x474c58436f696e00000000000000000000000000000000000000000000000000)
    0xa7b: JUMP v194(0x19b)

    Begin block 0x19b
    prev=[0xa43], succ=[0x1c0]
    =================================
    0x19c: v19c(0x40) = CONST 
    0x19e: v19e = MLOAD v19c(0x40)
    0x1a1: v1a1(0x20) = CONST 
    0x1a3: v1a3 = ADD v1a1(0x20), v19e
    0x1a6: v1a6 = SUB v1a3, v19e
    0x1a8: MSTORE v19e, v1a6
    0x1ac: v1ac = MLOAD va47
    0x1ae: MSTORE v1a3, v1ac
    0x1af: v1af(0x20) = CONST 
    0x1b1: v1b1 = ADD v1af(0x20), v1a3
    0x1b5: v1b5 = MLOAD va47
    0x1b7: v1b7(0x20) = CONST 
    0x1b9: v1b9 = ADD v1b7(0x20), va47
    0x1be: v1be(0x0) = CONST 
    0x2bd6: v2bd6(0x1c0) = CONST 
    0x2bf6: JUMP v2bd6(0x1c0)

    Begin block 0x1c0
    prev=[0x19b, 0x1c9], succ=[0x1c9, 0x1db]
    =================================
    0x1c0_0x0: v1c0_0 = PHI v1be(0x0), v1d4
    0x1c3: v1c3 = LT v1c0_0, v1b5
    0x1c4: v1c4 = ISZERO v1c3
    0x1c5: v1c5(0x1db) = CONST 
    0x1c8: JUMPI v1c5(0x1db), v1c4

    Begin block 0x1c9
    prev=[0x1c0], succ=[0x1c0]
    =================================
    0x1c9_0x0: v1c9_0 = PHI v1be(0x0), v1d4
    0x1cb: v1cb = ADD v1b9, v1c9_0
    0x1cc: v1cc = MLOAD v1cb
    0x1cf: v1cf = ADD v1b1, v1c9_0
    0x1d0: MSTORE v1cf, v1cc
    0x1d1: v1d1(0x20) = CONST 
    0x1d4: v1d4 = ADD v1c9_0, v1d1(0x20)
    0x1d7: v1d7(0x1c0) = CONST 
    0x1da: JUMP v1d7(0x1c0)

    Begin block 0x1db
    prev=[0x1c0], succ=[0x1ef, 0x208]
    =================================
    0x1e4: v1e4 = ADD v1b5, v1b1
    0x1e6: v1e6(0x1f) = CONST 
    0x1e8: v1e8 = AND v1e6(0x1f), v1b5
    0x1ea: v1ea = ISZERO v1e8
    0x1eb: v1eb(0x208) = CONST 
    0x1ee: JUMPI v1eb(0x208), v1ea

    Begin block 0x1ef
    prev=[0x1db], succ=[0x208]
    =================================
    0x1f1: v1f1 = SUB v1e4, v1e8
    0x1f3: v1f3 = MLOAD v1f1
    0x1f4: v1f4(0x1) = CONST 
    0x1f7: v1f7(0x20) = CONST 
    0x1f9: v1f9 = SUB v1f7(0x20), v1e8
    0x1fa: v1fa(0x100) = CONST 
    0x1fd: v1fd = EXP v1fa(0x100), v1f9
    0x1fe: v1fe = SUB v1fd, v1f4(0x1)
    0x1ff: v1ff = NOT v1fe
    0x200: v200 = AND v1ff, v1f3
    0x202: MSTORE v1f1, v200
    0x203: v203(0x20) = CONST 
    0x205: v205 = ADD v203(0x20), v1f1
    0x35d6: v35d6(0x208) = CONST 
    0x35f6: JUMP v35d6(0x208)

    Begin block 0x208
    prev=[0x1db, 0x1ef], succ=[]
    =================================
    0x208_0x1: v208_1 = PHI v1e4, v205
    0x20e: v20e(0x40) = CONST 
    0x210: v210 = MLOAD v20e(0x40)
    0x213: v213 = SUB v208_1, v210
    0x215: RETURN v210, v213

}

function approve(address,uint256)() public {
    Begin block 0x216
    prev=[], succ=[0x21d, 0x221]
    =================================
    0x217: v217 = CALLVALUE 
    0x218: v218 = ISZERO v217
    0x219: v219(0x221) = CONST 
    0x21c: JUMPI v219(0x221), v218

    Begin block 0x21d
    prev=[0x216], succ=[]
    =================================
    0x21d: v21d(0x0) = CONST 
    0x220: REVERT v21d(0x0), v21d(0x0)

    Begin block 0x221
    prev=[0x216], succ=[0xa7c]
    =================================
    0x222: v222(0x256) = CONST 
    0x225: v225(0x4) = CONST 
    0x229: v229 = CALLDATALOAD v225(0x4)
    0x22a: v22a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23f: v23f = AND v22a(0xffffffffffffffffffffffffffffffffffffffff), v229
    0x241: v241(0x20) = CONST 
    0x243: v243(0x24) = ADD v241(0x20), v225(0x4)
    0x248: v248 = CALLDATALOAD v243(0x24)
    0x24a: v24a(0x20) = CONST 
    0x24c: v24c(0x44) = ADD v24a(0x20), v243(0x24)
    0x252: v252(0xa7c) = CONST 
    0x255: JUMP v252(0xa7c)

    Begin block 0xa7c
    prev=[0x221], succ=[0x256]
    =================================
    0xa7d: va7d(0x0) = CONST 
    0xa80: va80(0x2) = CONST 
    0xa82: va82(0x0) = CONST 
    0xa84: va84 = CALLER 
    0xa85: va85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa9a: va9a = AND va85(0xffffffffffffffffffffffffffffffffffffffff), va84
    0xa9b: va9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab0: vab0 = AND va9b(0xffffffffffffffffffffffffffffffffffffffff), va9a
    0xab2: MSTORE va82(0x0), vab0
    0xab3: vab3(0x20) = CONST 
    0xab5: vab5(0x20) = ADD vab3(0x20), va82(0x0)
    0xab8: MSTORE vab5(0x20), va80(0x2)
    0xab9: vab9(0x20) = CONST 
    0xabb: vabb(0x40) = ADD vab9(0x20), vab5(0x20)
    0xabc: vabc(0x0) = CONST 
    0xabe: vabe = SHA3 vabc(0x0), vabb(0x40)
    0xabf: vabf(0x0) = CONST 
    0xac2: vac2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad7: vad7 = AND vac2(0xffffffffffffffffffffffffffffffffffffffff), v23f
    0xad8: vad8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaed: vaed = AND vad8(0xffffffffffffffffffffffffffffffffffffffff), vad7
    0xaef: MSTORE vabf(0x0), vaed
    0xaf0: vaf0(0x20) = CONST 
    0xaf2: vaf2(0x20) = ADD vaf0(0x20), vabf(0x0)
    0xaf5: MSTORE vaf2(0x20), vabe
    0xaf6: vaf6(0x20) = CONST 
    0xaf8: vaf8(0x40) = ADD vaf6(0x20), vaf2(0x20)
    0xaf9: vaf9(0x0) = CONST 
    0xafb: vafb = SHA3 vaf9(0x0), vaf8(0x40)
    0xafe: SSTORE vafb, v248
    0xb01: vb01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb16: vb16 = AND vb01(0xffffffffffffffffffffffffffffffffffffffff), v23f
    0xb17: vb17 = CALLER 
    0xb18: vb18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2d: vb2d = AND vb18(0xffffffffffffffffffffffffffffffffffffffff), vb17
    0xb2e: vb2e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xb50: vb50(0x40) = CONST 
    0xb52: vb52 = MLOAD vb50(0x40)
    0xb56: MSTORE vb52, v248
    0xb57: vb57(0x20) = CONST 
    0xb59: vb59 = ADD vb57(0x20), vb52
    0xb5d: vb5d(0x40) = CONST 
    0xb5f: vb5f = MLOAD vb5d(0x40)
    0xb62: vb62 = SUB vb59, vb5f
    0xb64: LOG3 vb5f, vb62, vb2e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vb2d, vb16
    0xb65: vb65(0x1) = CONST 
    0xb6d: JUMP v222(0x256)

    Begin block 0x256
    prev=[0xa7c], succ=[]
    =================================
    0x257: v257(0x40) = CONST 
    0x259: v259 = MLOAD v257(0x40)
    0x25c: v25c = ISZERO vb65(0x1)
    0x25d: v25d = ISZERO v25c
    0x25e: v25e = ISZERO v25d
    0x25f: v25f = ISZERO v25e
    0x261: MSTORE v259, v25f
    0x262: v262(0x20) = CONST 
    0x264: v264 = ADD v262(0x20), v259
    0x268: v268(0x40) = CONST 
    0x26a: v26a = MLOAD v268(0x40)
    0x26d: v26d = SUB v264, v26a
    0x26f: RETURN v26a, v26d

}

function totalSupply()() public {
    Begin block 0x270
    prev=[], succ=[0x277, 0x27b]
    =================================
    0x271: v271 = CALLVALUE 
    0x272: v272 = ISZERO v271
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x270], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x270], succ=[0xb6e]
    =================================
    0x27c: v27c(0x283) = CONST 
    0x27f: v27f(0xb6e) = CONST 
    0x282: JUMP v27f(0xb6e)

    Begin block 0xb6e
    prev=[0x27b], succ=[0x283]
    =================================
    0xb6f: vb6f(0x0) = CONST 
    0xb71: vb71 = SLOAD vb6f(0x0)
    0xb73: JUMP v27c(0x283)

    Begin block 0x283
    prev=[0xb6e], succ=[]
    =================================
    0x284: v284(0x40) = CONST 
    0x286: v286 = MLOAD v284(0x40)
    0x28a: MSTORE v286, vb71
    0x28b: v28b(0x20) = CONST 
    0x28d: v28d = ADD v28b(0x20), v286
    0x291: v291(0x40) = CONST 
    0x293: v293 = MLOAD v291(0x40)
    0x296: v296 = SUB v28d, v293
    0x298: RETURN v293, v296

}

function tokenPreSaleRate()() public {
    Begin block 0x299
    prev=[], succ=[0x2a0, 0x2a4]
    =================================
    0x29a: v29a = CALLVALUE 
    0x29b: v29b = ISZERO v29a
    0x29c: v29c(0x2a4) = CONST 
    0x29f: JUMPI v29c(0x2a4), v29b

    Begin block 0x2a0
    prev=[0x299], succ=[]
    =================================
    0x2a0: v2a0(0x0) = CONST 
    0x2a3: REVERT v2a0(0x0), v2a0(0x0)

    Begin block 0x2a4
    prev=[0x299], succ=[0xb74]
    =================================
    0x2a5: v2a5(0x2ac) = CONST 
    0x2a8: v2a8(0xb74) = CONST 
    0x2ab: JUMP v2a8(0xb74)

    Begin block 0xb74
    prev=[0x2a4], succ=[0x2ac]
    =================================
    0xb75: vb75(0x36b) = CONST 
    0xb79: JUMP v2a5(0x2ac)

    Begin block 0x2ac
    prev=[0xb74], succ=[]
    =================================
    0x2ad: v2ad(0x40) = CONST 
    0x2af: v2af = MLOAD v2ad(0x40)
    0x2b3: MSTORE v2af, vb75(0x36b)
    0x2b4: v2b4(0x20) = CONST 
    0x2b6: v2b6 = ADD v2b4(0x20), v2af
    0x2ba: v2ba(0x40) = CONST 
    0x2bc: v2bc = MLOAD v2ba(0x40)
    0x2bf: v2bf = SUB v2b6, v2bc
    0x2c1: RETURN v2bc, v2bf

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2c2
    prev=[], succ=[0x2c9, 0x2cd]
    =================================
    0x2c3: v2c3 = CALLVALUE 
    0x2c4: v2c4 = ISZERO v2c3
    0x2c5: v2c5(0x2cd) = CONST 
    0x2c8: JUMPI v2c5(0x2cd), v2c4

    Begin block 0x2c9
    prev=[0x2c2], succ=[]
    =================================
    0x2c9: v2c9(0x0) = CONST 
    0x2cc: REVERT v2c9(0x0), v2c9(0x0)

    Begin block 0x2cd
    prev=[0x2c2], succ=[0x321]
    =================================
    0x2ce: v2ce(0x321) = CONST 
    0x2d1: v2d1(0x4) = CONST 
    0x2d5: v2d5 = CALLDATALOAD v2d1(0x4)
    0x2d6: v2d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2eb: v2eb = AND v2d6(0xffffffffffffffffffffffffffffffffffffffff), v2d5
    0x2ed: v2ed(0x20) = CONST 
    0x2ef: v2ef(0x24) = ADD v2ed(0x20), v2d1(0x4)
    0x2f4: v2f4 = CALLDATALOAD v2ef(0x24)
    0x2f5: v2f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30a: v30a = AND v2f5(0xffffffffffffffffffffffffffffffffffffffff), v2f4
    0x30c: v30c(0x20) = CONST 
    0x30e: v30e(0x44) = ADD v30c(0x20), v2ef(0x24)
    0x313: v313 = CALLDATALOAD v30e(0x44)
    0x315: v315(0x20) = CONST 
    0x317: v317(0x64) = ADD v315(0x20), v30e(0x44)
    0x31d: v31d(0xb7a) = CONST 
    0x320: v320_0 = CALLPRIVATE v31d(0xb7a), v313, v30a, v2eb, v2ce(0x321)

    Begin block 0x321
    prev=[0x2cd], succ=[]
    =================================
    0x322: v322(0x40) = CONST 
    0x324: v324 = MLOAD v322(0x40)
    0x327: v327 = ISZERO v320_0
    0x328: v328 = ISZERO v327
    0x329: v329 = ISZERO v328
    0x32a: v32a = ISZERO v329
    0x32c: MSTORE v324, v32a
    0x32d: v32d(0x20) = CONST 
    0x32f: v32f = ADD v32d(0x20), v324
    0x333: v333(0x40) = CONST 
    0x335: v335 = MLOAD v333(0x40)
    0x338: v338 = SUB v32f, v335
    0x33a: RETURN v335, v338

}

function decimals()() public {
    Begin block 0x33b
    prev=[], succ=[0x342, 0x346]
    =================================
    0x33c: v33c = CALLVALUE 
    0x33d: v33d = ISZERO v33c
    0x33e: v33e(0x346) = CONST 
    0x341: JUMPI v33e(0x346), v33d

    Begin block 0x342
    prev=[0x33b], succ=[]
    =================================
    0x342: v342(0x0) = CONST 
    0x345: REVERT v342(0x0), v342(0x0)

    Begin block 0x346
    prev=[0x33b], succ=[0xdf6]
    =================================
    0x347: v347(0x34e) = CONST 
    0x34a: v34a(0xdf6) = CONST 
    0x34d: JUMP v34a(0xdf6)

    Begin block 0xdf6
    prev=[0x346], succ=[0x34e]
    =================================
    0xdf7: vdf7(0x12) = CONST 
    0xdfa: JUMP v347(0x34e)

    Begin block 0x34e
    prev=[0xdf6], succ=[]
    =================================
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x355: MSTORE v351, vdf7(0x12)
    0x356: v356(0x20) = CONST 
    0x358: v358 = ADD v356(0x20), v351
    0x35c: v35c(0x40) = CONST 
    0x35e: v35e = MLOAD v35c(0x40)
    0x361: v361 = SUB v358, v35e
    0x363: RETURN v35e, v361

}

function tokenCreationPreSaleCap()() public {
    Begin block 0x364
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x365: v365 = CALLVALUE 
    0x366: v366 = ISZERO v365
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x364], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x364], succ=[0xdfb]
    =================================
    0x370: v370(0x377) = CONST 
    0x373: v373(0xdfb) = CONST 
    0x376: JUMP v373(0xdfb)

    Begin block 0xdfb
    prev=[0x36f], succ=[0x377]
    =================================
    0xdfc: vdfc(0x12) = CONST 
    0xdfe: vdfe(0xa) = CONST 
    0xe00: ve00(0xde0b6b3a7640000) = EXP vdfe(0xa), vdfc(0x12)
    0xe01: ve01(0x989680) = CONST 
    0xe05: ve05(0x84595161401484a000000) = MUL ve01(0x989680), ve00(0xde0b6b3a7640000)
    0xe07: JUMP v370(0x377)

    Begin block 0x377
    prev=[0xdfb], succ=[]
    =================================
    0x378: v378(0x40) = CONST 
    0x37a: v37a = MLOAD v378(0x40)
    0x37e: MSTORE v37a, ve05(0x84595161401484a000000)
    0x37f: v37f(0x20) = CONST 
    0x381: v381 = ADD v37f(0x20), v37a
    0x385: v385(0x40) = CONST 
    0x387: v387 = MLOAD v385(0x40)
    0x38a: v38a = SUB v381, v387
    0x38c: RETURN v387, v38a

}

function mint(address,uint256)() public {
    Begin block 0x38d
    prev=[], succ=[0x394, 0x398]
    =================================
    0x38e: v38e = CALLVALUE 
    0x38f: v38f = ISZERO v38e
    0x390: v390(0x398) = CONST 
    0x393: JUMPI v390(0x398), v38f

    Begin block 0x394
    prev=[0x38d], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x397: REVERT v394(0x0), v394(0x0)

    Begin block 0x398
    prev=[0x38d], succ=[0xe08]
    =================================
    0x399: v399(0x3cd) = CONST 
    0x39c: v39c(0x4) = CONST 
    0x3a0: v3a0 = CALLDATALOAD v39c(0x4)
    0x3a1: v3a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b6: v3b6 = AND v3a1(0xffffffffffffffffffffffffffffffffffffffff), v3a0
    0x3b8: v3b8(0x20) = CONST 
    0x3ba: v3ba(0x24) = ADD v3b8(0x20), v39c(0x4)
    0x3bf: v3bf = CALLDATALOAD v3ba(0x24)
    0x3c1: v3c1(0x20) = CONST 
    0x3c3: v3c3(0x44) = ADD v3c1(0x20), v3ba(0x24)
    0x3c9: v3c9(0xe08) = CONST 
    0x3cc: JUMP v3c9(0xe08)

    Begin block 0xe08
    prev=[0x398], succ=[0xe62, 0xe66]
    =================================
    0xe09: ve09(0x0) = CONST 
    0xe0b: ve0b(0x3) = CONST 
    0xe0d: ve0d(0x0) = CONST 
    0xe10: ve10 = SLOAD ve0b(0x3)
    0xe12: ve12(0x100) = CONST 
    0xe15: ve15(0x1) = EXP ve12(0x100), ve0d(0x0)
    0xe17: ve17 = DIV ve10, ve15(0x1)
    0xe18: ve18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2d: ve2d = AND ve18(0xffffffffffffffffffffffffffffffffffffffff), ve17
    0xe2e: ve2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe43: ve43 = AND ve2e(0xffffffffffffffffffffffffffffffffffffffff), ve2d
    0xe44: ve44 = CALLER 
    0xe45: ve45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5a: ve5a = AND ve45(0xffffffffffffffffffffffffffffffffffffffff), ve44
    0xe5b: ve5b = EQ ve5a, ve43
    0xe5c: ve5c = ISZERO ve5b
    0xe5d: ve5d = ISZERO ve5c
    0xe5e: ve5e(0xe66) = CONST 
    0xe61: JUMPI ve5e(0xe66), ve5d

    Begin block 0xe62
    prev=[0xe08], succ=[]
    =================================
    0xe62: ve62(0x0) = CONST 
    0xe65: REVERT ve62(0x0), ve62(0x0)

    Begin block 0xe66
    prev=[0xe08], succ=[0xe7c, 0xe80]
    =================================
    0xe67: ve67(0x5) = CONST 
    0xe69: ve69(0x0) = CONST 
    0xe6c: ve6c = SLOAD ve67(0x5)
    0xe6e: ve6e(0x100) = CONST 
    0xe71: ve71(0x1) = EXP ve6e(0x100), ve69(0x0)
    0xe73: ve73 = DIV ve6c, ve71(0x1)
    0xe74: ve74(0xff) = CONST 
    0xe76: ve76 = AND ve74(0xff), ve73
    0xe77: ve77 = ISZERO ve76
    0xe78: ve78(0xe80) = CONST 
    0xe7b: JUMPI ve78(0xe80), ve77

    Begin block 0xe7c
    prev=[0xe66], succ=[]
    =================================
    0xe7c: ve7c(0x0) = CONST 
    0xe7f: REVERT ve7c(0x0), ve7c(0x0)

    Begin block 0xe80
    prev=[0xe66], succ=[0xe8c]
    =================================
    0xe81: ve81(0xe8c) = CONST 
    0xe84: ve84(0x0) = CONST 
    0xe86: ve86 = SLOAD ve84(0x0)
    0xe88: ve88(0x1586) = CONST 
    0xe8b: ve8b_0 = CALLPRIVATE ve88(0x1586), v3bf, ve86, ve81(0xe8c)

    Begin block 0xe8c
    prev=[0xe80], succ=[0xea7, 0xeab]
    =================================
    0xe8d: ve8d(0x0) = CONST 
    0xe91: SSTORE ve8d(0x0), ve8b_0
    0xe93: ve93(0x12) = CONST 
    0xe95: ve95(0xa) = CONST 
    0xe97: ve97(0xde0b6b3a7640000) = EXP ve95(0xa), ve93(0x12)
    0xe98: ve98(0x2faf080) = CONST 
    0xe9d: ve9d(0x295be96e64066972000000) = MUL ve98(0x2faf080), ve97(0xde0b6b3a7640000)
    0xe9e: ve9e(0x0) = CONST 
    0xea0: vea0 = SLOAD ve9e(0x0)
    0xea1: vea1 = GT vea0, ve9d(0x295be96e64066972000000)
    0xea2: vea2 = ISZERO vea1
    0xea3: vea3(0xeab) = CONST 
    0xea6: JUMPI vea3(0xeab), vea2

    Begin block 0xea7
    prev=[0xe8c], succ=[]
    =================================
    0xea7: vea7(0x0) = CONST 
    0xeaa: REVERT vea7(0x0), vea7(0x0)

    Begin block 0xeab
    prev=[0xe8c], succ=[0x3cd]
    =================================
    0xead: vead(0x1) = CONST 
    0xeaf: veaf(0x0) = CONST 
    0xeb2: veb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec7: vec7 = AND veb2(0xffffffffffffffffffffffffffffffffffffffff), v3b6
    0xec8: vec8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedd: vedd = AND vec8(0xffffffffffffffffffffffffffffffffffffffff), vec7
    0xedf: MSTORE veaf(0x0), vedd
    0xee0: vee0(0x20) = CONST 
    0xee2: vee2(0x20) = ADD vee0(0x20), veaf(0x0)
    0xee5: MSTORE vee2(0x20), vead(0x1)
    0xee6: vee6(0x20) = CONST 
    0xee8: vee8(0x40) = ADD vee6(0x20), vee2(0x20)
    0xee9: vee9(0x0) = CONST 
    0xeeb: veeb = SHA3 vee9(0x0), vee8(0x40)
    0xeec: veec(0x0) = CONST 
    0xef0: vef0 = SLOAD veeb
    0xef1: vef1 = ADD vef0, v3bf
    0xef7: SSTORE veeb, vef1
    0xefa: vefa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0f: vf0f = AND vefa(0xffffffffffffffffffffffffffffffffffffffff), v3b6
    0xf10: vf10(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0xf32: vf32(0x40) = CONST 
    0xf34: vf34 = MLOAD vf32(0x40)
    0xf38: MSTORE vf34, v3bf
    0xf39: vf39(0x20) = CONST 
    0xf3b: vf3b = ADD vf39(0x20), vf34
    0xf3f: vf3f(0x40) = CONST 
    0xf41: vf41 = MLOAD vf3f(0x40)
    0xf44: vf44 = SUB vf3b, vf41
    0xf46: LOG2 vf41, vf44, vf10(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), vf0f
    0xf47: vf47(0x1) = CONST 
    0xf4f: JUMP v399(0x3cd)

    Begin block 0x3cd
    prev=[0xeab], succ=[]
    =================================
    0x3ce: v3ce(0x40) = CONST 
    0x3d0: v3d0 = MLOAD v3ce(0x40)
    0x3d3: v3d3 = ISZERO vf47(0x1)
    0x3d4: v3d4 = ISZERO v3d3
    0x3d5: v3d5 = ISZERO v3d4
    0x3d6: v3d6 = ISZERO v3d5
    0x3d8: MSTORE v3d0, v3d6
    0x3d9: v3d9(0x20) = CONST 
    0x3db: v3db = ADD v3d9(0x20), v3d0
    0x3df: v3df(0x40) = CONST 
    0x3e1: v3e1 = MLOAD v3df(0x40)
    0x3e4: v3e4 = SUB v3db, v3e1
    0x3e6: RETURN v3e1, v3e4

}

function preSaleBlockNumber()() public {
    Begin block 0x3e7
    prev=[], succ=[0x3ee, 0x3f2]
    =================================
    0x3e8: v3e8 = CALLVALUE 
    0x3e9: v3e9 = ISZERO v3e8
    0x3ea: v3ea(0x3f2) = CONST 
    0x3ed: JUMPI v3ea(0x3f2), v3e9

    Begin block 0x3ee
    prev=[0x3e7], succ=[]
    =================================
    0x3ee: v3ee(0x0) = CONST 
    0x3f1: REVERT v3ee(0x0), v3ee(0x0)

    Begin block 0x3f2
    prev=[0x3e7], succ=[0xf50]
    =================================
    0x3f3: v3f3(0x3fa) = CONST 
    0x3f6: v3f6(0xf50) = CONST 
    0x3f9: JUMP v3f6(0xf50)

    Begin block 0xf50
    prev=[0x3f2], succ=[0x3fa]
    =================================
    0xf51: vf51(0x295f1) = CONST 
    0xf56: JUMP v3f3(0x3fa)

    Begin block 0x3fa
    prev=[0xf50], succ=[]
    =================================
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x401: MSTORE v3fd, vf51(0x295f1)
    0x402: v402(0x20) = CONST 
    0x404: v404 = ADD v402(0x20), v3fd
    0x408: v408(0x40) = CONST 
    0x40a: v40a = MLOAD v408(0x40)
    0x40d: v40d = SUB v404, v40a
    0x40f: RETURN v40a, v40d

}

function version()() public {
    Begin block 0x410
    prev=[], succ=[0x417, 0x41b]
    =================================
    0x411: v411 = CALLVALUE 
    0x412: v412 = ISZERO v411
    0x413: v413(0x41b) = CONST 
    0x416: JUMPI v413(0x41b), v412

    Begin block 0x417
    prev=[0x410], succ=[]
    =================================
    0x417: v417(0x0) = CONST 
    0x41a: REVERT v417(0x0), v417(0x0)

    Begin block 0x41b
    prev=[0x410], succ=[0x423]
    =================================
    0x41c: v41c(0x423) = CONST 
    0x41f: v41f(0xf57) = CONST 
    0x422: v422_0, v422_1 = CALLPRIVATE v41f(0xf57), v41c(0x423)

    Begin block 0x423
    prev=[0x41b], succ=[0x448]
    =================================
    0x424: v424(0x40) = CONST 
    0x426: v426 = MLOAD v424(0x40)
    0x429: v429(0x20) = CONST 
    0x42b: v42b = ADD v429(0x20), v426
    0x42e: v42e = SUB v42b, v426
    0x430: MSTORE v426, v42e
    0x434: v434 = MLOAD v422_0
    0x436: MSTORE v42b, v434
    0x437: v437(0x20) = CONST 
    0x439: v439 = ADD v437(0x20), v42b
    0x43d: v43d = MLOAD v422_0
    0x43f: v43f(0x20) = CONST 
    0x441: v441 = ADD v43f(0x20), v422_0
    0x446: v446(0x0) = CONST 
    0x3fd6: v3fd6(0x448) = CONST 
    0x3ff6: JUMP v3fd6(0x448)

    Begin block 0x448
    prev=[0x423, 0x451], succ=[0x451, 0x463]
    =================================
    0x448_0x0: v448_0 = PHI v446(0x0), v45c
    0x44b: v44b = LT v448_0, v43d
    0x44c: v44c = ISZERO v44b
    0x44d: v44d(0x463) = CONST 
    0x450: JUMPI v44d(0x463), v44c

    Begin block 0x451
    prev=[0x448], succ=[0x448]
    =================================
    0x451_0x0: v451_0 = PHI v446(0x0), v45c
    0x453: v453 = ADD v441, v451_0
    0x454: v454 = MLOAD v453
    0x457: v457 = ADD v439, v451_0
    0x458: MSTORE v457, v454
    0x459: v459(0x20) = CONST 
    0x45c: v45c = ADD v451_0, v459(0x20)
    0x45f: v45f(0x448) = CONST 
    0x462: JUMP v45f(0x448)

    Begin block 0x463
    prev=[0x448], succ=[0x477, 0x490]
    =================================
    0x46c: v46c = ADD v43d, v439
    0x46e: v46e(0x1f) = CONST 
    0x470: v470 = AND v46e(0x1f), v43d
    0x472: v472 = ISZERO v470
    0x473: v473(0x490) = CONST 
    0x476: JUMPI v473(0x490), v472

    Begin block 0x477
    prev=[0x463], succ=[0x490]
    =================================
    0x479: v479 = SUB v46c, v470
    0x47b: v47b = MLOAD v479
    0x47c: v47c(0x1) = CONST 
    0x47f: v47f(0x20) = CONST 
    0x481: v481 = SUB v47f(0x20), v470
    0x482: v482(0x100) = CONST 
    0x485: v485 = EXP v482(0x100), v481
    0x486: v486 = SUB v485, v47c(0x1)
    0x487: v487 = NOT v486
    0x488: v488 = AND v487, v47b
    0x48a: MSTORE v479, v488
    0x48b: v48b(0x20) = CONST 
    0x48d: v48d = ADD v48b(0x20), v479
    0x49d6: v49d6(0x490) = CONST 
    0x49f6: JUMP v49d6(0x490)

    Begin block 0x490
    prev=[0x463, 0x477], succ=[]
    =================================
    0x490_0x1: v490_1 = PHI v46c, v48d
    0x496: v496(0x40) = CONST 
    0x498: v498 = MLOAD v496(0x40)
    0x49b: v49b = SUB v490_1, v498
    0x49d: RETURN v498, v49b

}

function tokenCreationCap()() public {
    Begin block 0x49e
    prev=[], succ=[0x4a5, 0x4a9]
    =================================
    0x49f: v49f = CALLVALUE 
    0x4a0: v4a0 = ISZERO v49f
    0x4a1: v4a1(0x4a9) = CONST 
    0x4a4: JUMPI v4a1(0x4a9), v4a0

    Begin block 0x4a5
    prev=[0x49e], succ=[]
    =================================
    0x4a5: v4a5(0x0) = CONST 
    0x4a8: REVERT v4a5(0x0), v4a5(0x0)

    Begin block 0x4a9
    prev=[0x49e], succ=[0xff5]
    =================================
    0x4aa: v4aa(0x4b1) = CONST 
    0x4ad: v4ad(0xff5) = CONST 
    0x4b0: JUMP v4ad(0xff5)

    Begin block 0xff5
    prev=[0x4a9], succ=[0x4b1]
    =================================
    0xff6: vff6(0x12) = CONST 
    0xff8: vff8(0xa) = CONST 
    0xffa: vffa(0xde0b6b3a7640000) = EXP vff8(0xa), vff6(0x12)
    0xffb: vffb(0x2faf080) = CONST 
    0x1000: v1000(0x295be96e64066972000000) = MUL vffb(0x2faf080), vffa(0xde0b6b3a7640000)
    0x1002: JUMP v4aa(0x4b1)

    Begin block 0x4b1
    prev=[0xff5], succ=[]
    =================================
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b8: MSTORE v4b4, v1000(0x295be96e64066972000000)
    0x4b9: v4b9(0x20) = CONST 
    0x4bb: v4bb = ADD v4b9(0x20), v4b4
    0x4bf: v4bf(0x40) = CONST 
    0x4c1: v4c1 = MLOAD v4bf(0x40)
    0x4c4: v4c4 = SUB v4bb, v4c1
    0x4c6: RETURN v4c1, v4c4

}

function finalBlockNumber()() public {
    Begin block 0x4c7
    prev=[], succ=[0x4ce, 0x4d2]
    =================================
    0x4c8: v4c8 = CALLVALUE 
    0x4c9: v4c9 = ISZERO v4c8
    0x4ca: v4ca(0x4d2) = CONST 
    0x4cd: JUMPI v4ca(0x4d2), v4c9

    Begin block 0x4ce
    prev=[0x4c7], succ=[]
    =================================
    0x4ce: v4ce(0x0) = CONST 
    0x4d1: REVERT v4ce(0x0), v4ce(0x0)

    Begin block 0x4d2
    prev=[0x4c7], succ=[0x1003]
    =================================
    0x4d3: v4d3(0x4da) = CONST 
    0x4d6: v4d6(0x1003) = CONST 
    0x4d9: JUMP v4d6(0x1003)

    Begin block 0x1003
    prev=[0x4d2], succ=[0x4da]
    =================================
    0x1004: v1004(0x8) = CONST 
    0x1006: v1006 = SLOAD v1004(0x8)
    0x1008: JUMP v4d3(0x4da)

    Begin block 0x4da
    prev=[0x1003], succ=[]
    =================================
    0x4db: v4db(0x40) = CONST 
    0x4dd: v4dd = MLOAD v4db(0x40)
    0x4e1: MSTORE v4dd, v1006
    0x4e2: v4e2(0x20) = CONST 
    0x4e4: v4e4 = ADD v4e2(0x20), v4dd
    0x4e8: v4e8(0x40) = CONST 
    0x4ea: v4ea = MLOAD v4e8(0x40)
    0x4ed: v4ed = SUB v4e4, v4ea
    0x4ef: RETURN v4ea, v4ed

}

function balanceOf(address)() public {
    Begin block 0x4f0
    prev=[], succ=[0x4f7, 0x4fb]
    =================================
    0x4f1: v4f1 = CALLVALUE 
    0x4f2: v4f2 = ISZERO v4f1
    0x4f3: v4f3(0x4fb) = CONST 
    0x4f6: JUMPI v4f3(0x4fb), v4f2

    Begin block 0x4f7
    prev=[0x4f0], succ=[]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: REVERT v4f7(0x0), v4f7(0x0)

    Begin block 0x4fb
    prev=[0x4f0], succ=[0x1009]
    =================================
    0x4fc: v4fc(0x527) = CONST 
    0x4ff: v4ff(0x4) = CONST 
    0x503: v503 = CALLDATALOAD v4ff(0x4)
    0x504: v504(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x519: v519 = AND v504(0xffffffffffffffffffffffffffffffffffffffff), v503
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d(0x24) = ADD v51b(0x20), v4ff(0x4)
    0x523: v523(0x1009) = CONST 
    0x526: JUMP v523(0x1009)

    Begin block 0x1009
    prev=[0x4fb], succ=[0x527]
    =================================
    0x100a: v100a(0x0) = CONST 
    0x100c: v100c(0x1) = CONST 
    0x100e: v100e(0x0) = CONST 
    0x1011: v1011(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1026: v1026 = AND v1011(0xffffffffffffffffffffffffffffffffffffffff), v519
    0x1027: v1027(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103c: v103c = AND v1027(0xffffffffffffffffffffffffffffffffffffffff), v1026
    0x103e: MSTORE v100e(0x0), v103c
    0x103f: v103f(0x20) = CONST 
    0x1041: v1041(0x20) = ADD v103f(0x20), v100e(0x0)
    0x1044: MSTORE v1041(0x20), v100c(0x1)
    0x1045: v1045(0x20) = CONST 
    0x1047: v1047(0x40) = ADD v1045(0x20), v1041(0x20)
    0x1048: v1048(0x0) = CONST 
    0x104a: v104a = SHA3 v1048(0x0), v1047(0x40)
    0x104b: v104b = SLOAD v104a
    0x1051: JUMP v4fc(0x527)

    Begin block 0x527
    prev=[0x1009], succ=[]
    =================================
    0x528: v528(0x40) = CONST 
    0x52a: v52a = MLOAD v528(0x40)
    0x52e: MSTORE v52a, v104b
    0x52f: v52f(0x20) = CONST 
    0x531: v531 = ADD v52f(0x20), v52a
    0x535: v535(0x40) = CONST 
    0x537: v537 = MLOAD v535(0x40)
    0x53a: v53a = SUB v531, v537
    0x53c: RETURN v537, v53a

}

function changeEndBlock(uint256)() public {
    Begin block 0x53d
    prev=[], succ=[0x544, 0x548]
    =================================
    0x53e: v53e = CALLVALUE 
    0x53f: v53f = ISZERO v53e
    0x540: v540(0x548) = CONST 
    0x543: JUMPI v540(0x548), v53f

    Begin block 0x544
    prev=[0x53d], succ=[]
    =================================
    0x544: v544(0x0) = CONST 
    0x547: REVERT v544(0x0), v544(0x0)

    Begin block 0x548
    prev=[0x53d], succ=[0x1052]
    =================================
    0x549: v549(0x55e) = CONST 
    0x54c: v54c(0x4) = CONST 
    0x550: v550 = CALLDATALOAD v54c(0x4)
    0x552: v552(0x20) = CONST 
    0x554: v554(0x24) = ADD v552(0x20), v54c(0x4)
    0x55a: v55a(0x1052) = CONST 
    0x55d: JUMP v55a(0x1052)

    Begin block 0x1052
    prev=[0x548], succ=[0x10ac, 0x10b0]
    =================================
    0x1053: v1053(0x0) = CONST 
    0x1055: v1055(0x3) = CONST 
    0x1057: v1057(0x0) = CONST 
    0x105a: v105a = SLOAD v1055(0x3)
    0x105c: v105c(0x100) = CONST 
    0x105f: v105f(0x1) = EXP v105c(0x100), v1057(0x0)
    0x1061: v1061 = DIV v105a, v105f(0x1)
    0x1062: v1062(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1077: v1077 = AND v1062(0xffffffffffffffffffffffffffffffffffffffff), v1061
    0x1078: v1078(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108d: v108d = AND v1078(0xffffffffffffffffffffffffffffffffffffffff), v1077
    0x108e: v108e = CALLER 
    0x108f: v108f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a4: v10a4 = AND v108f(0xffffffffffffffffffffffffffffffffffffffff), v108e
    0x10a5: v10a5 = EQ v10a4, v108d
    0x10a6: v10a6 = ISZERO v10a5
    0x10a7: v10a7 = ISZERO v10a6
    0x10a8: v10a8(0x10b0) = CONST 
    0x10ab: JUMPI v10a8(0x10b0), v10a7

    Begin block 0x10ac
    prev=[0x1052], succ=[]
    =================================
    0x10ac: v10ac(0x0) = CONST 
    0x10af: REVERT v10ac(0x0), v10ac(0x0)

    Begin block 0x10b0
    prev=[0x1052], succ=[0x10bc, 0x10c0]
    =================================
    0x10b1: v10b1(0x6) = CONST 
    0x10b3: v10b3 = SLOAD v10b1(0x6)
    0x10b5: v10b5 = GT v550, v10b3
    0x10b6: v10b6 = ISZERO v10b5
    0x10b7: v10b7 = ISZERO v10b6
    0x10b8: v10b8(0x10c0) = CONST 
    0x10bb: JUMPI v10b8(0x10c0), v10b7

    Begin block 0x10bc
    prev=[0x10b0], succ=[]
    =================================
    0x10bc: v10bc(0x0) = CONST 
    0x10bf: REVERT v10bc(0x0), v10bc(0x0)

    Begin block 0x10c0
    prev=[0x10b0], succ=[0x55e]
    =================================
    0x10c2: v10c2(0x7) = CONST 
    0x10c6: SSTORE v10c2(0x7), v550
    0x10c8: v10c8(0x7) = CONST 
    0x10ca: v10ca = SLOAD v10c8(0x7)
    0x10d0: JUMP v549(0x55e)

    Begin block 0x55e
    prev=[0x10c0], succ=[]
    =================================
    0x55f: v55f(0x40) = CONST 
    0x561: v561 = MLOAD v55f(0x40)
    0x565: MSTORE v561, v10ca
    0x566: v566(0x20) = CONST 
    0x568: v568 = ADD v566(0x20), v561
    0x56c: v56c(0x40) = CONST 
    0x56e: v56e = MLOAD v56c(0x40)
    0x571: v571 = SUB v568, v56e
    0x573: RETURN v56e, v571

}

function owner()() public {
    Begin block 0x574
    prev=[], succ=[0x57b, 0x57f]
    =================================
    0x575: v575 = CALLVALUE 
    0x576: v576 = ISZERO v575
    0x577: v577(0x57f) = CONST 
    0x57a: JUMPI v577(0x57f), v576

    Begin block 0x57b
    prev=[0x574], succ=[]
    =================================
    0x57b: v57b(0x0) = CONST 
    0x57e: REVERT v57b(0x0), v57b(0x0)

    Begin block 0x57f
    prev=[0x574], succ=[0x10d1]
    =================================
    0x580: v580(0x587) = CONST 
    0x583: v583(0x10d1) = CONST 
    0x586: JUMP v583(0x10d1)

    Begin block 0x10d1
    prev=[0x57f], succ=[0x587]
    =================================
    0x10d2: v10d2(0x3) = CONST 
    0x10d4: v10d4(0x0) = CONST 
    0x10d7: v10d7 = SLOAD v10d2(0x3)
    0x10d9: v10d9(0x100) = CONST 
    0x10dc: v10dc(0x1) = EXP v10d9(0x100), v10d4(0x0)
    0x10de: v10de = DIV v10d7, v10dc(0x1)
    0x10df: v10df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f4: v10f4 = AND v10df(0xffffffffffffffffffffffffffffffffffffffff), v10de
    0x10f6: JUMP v580(0x587)

    Begin block 0x587
    prev=[0x10d1], succ=[]
    =================================
    0x588: v588(0x40) = CONST 
    0x58a: v58a = MLOAD v588(0x40)
    0x58d: v58d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a2: v5a2 = AND v58d(0xffffffffffffffffffffffffffffffffffffffff), v10f4
    0x5a3: v5a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b8: v5b8 = AND v5a3(0xffffffffffffffffffffffffffffffffffffffff), v5a2
    0x5ba: MSTORE v58a, v5b8
    0x5bb: v5bb(0x20) = CONST 
    0x5bd: v5bd = ADD v5bb(0x20), v58a
    0x5c1: v5c1(0x40) = CONST 
    0x5c3: v5c3 = MLOAD v5c1(0x40)
    0x5c6: v5c6 = SUB v5bd, v5c3
    0x5c8: RETURN v5c3, v5c6

}

function fundingEndBlock()() public {
    Begin block 0x5c9
    prev=[], succ=[0x5d0, 0x5d4]
    =================================
    0x5ca: v5ca = CALLVALUE 
    0x5cb: v5cb = ISZERO v5ca
    0x5cc: v5cc(0x5d4) = CONST 
    0x5cf: JUMPI v5cc(0x5d4), v5cb

    Begin block 0x5d0
    prev=[0x5c9], succ=[]
    =================================
    0x5d0: v5d0(0x0) = CONST 
    0x5d3: REVERT v5d0(0x0), v5d0(0x0)

    Begin block 0x5d4
    prev=[0x5c9], succ=[0x10f7]
    =================================
    0x5d5: v5d5(0x5dc) = CONST 
    0x5d8: v5d8(0x10f7) = CONST 
    0x5db: JUMP v5d8(0x10f7)

    Begin block 0x10f7
    prev=[0x5d4], succ=[0x5dc]
    =================================
    0x10f8: v10f8(0x7) = CONST 
    0x10fa: v10fa = SLOAD v10f8(0x7)
    0x10fc: JUMP v5d5(0x5dc)

    Begin block 0x5dc
    prev=[0x10f7], succ=[]
    =================================
    0x5dd: v5dd(0x40) = CONST 
    0x5df: v5df = MLOAD v5dd(0x40)
    0x5e3: MSTORE v5df, v10fa
    0x5e4: v5e4(0x20) = CONST 
    0x5e6: v5e6 = ADD v5e4(0x20), v5df
    0x5ea: v5ea(0x40) = CONST 
    0x5ec: v5ec = MLOAD v5ea(0x40)
    0x5ef: v5ef = SUB v5e6, v5ec
    0x5f1: RETURN v5ec, v5ef

}

function symbol()() public {
    Begin block 0x5f2
    prev=[], succ=[0x5f9, 0x5fd]
    =================================
    0x5f3: v5f3 = CALLVALUE 
    0x5f4: v5f4 = ISZERO v5f3
    0x5f5: v5f5(0x5fd) = CONST 
    0x5f8: JUMPI v5f5(0x5fd), v5f4

    Begin block 0x5f9
    prev=[0x5f2], succ=[]
    =================================
    0x5f9: v5f9(0x0) = CONST 
    0x5fc: REVERT v5f9(0x0), v5f9(0x0)

    Begin block 0x5fd
    prev=[0x5f2], succ=[0x10fd]
    =================================
    0x5fe: v5fe(0x605) = CONST 
    0x601: v601(0x10fd) = CONST 
    0x604: JUMP v601(0x10fd)

    Begin block 0x10fd
    prev=[0x5fd], succ=[0x605]
    =================================
    0x10fe: v10fe(0x40) = CONST 
    0x1101: v1101 = MLOAD v10fe(0x40)
    0x1104: v1104 = ADD v1101, v10fe(0x40)
    0x1105: v1105(0x40) = CONST 
    0x1107: MSTORE v1105(0x40), v1104
    0x1109: v1109(0x4) = CONST 
    0x110c: MSTORE v1101, v1109(0x4)
    0x110d: v110d(0x20) = CONST 
    0x110f: v110f = ADD v110d(0x20), v1101
    0x1110: v1110(0x474c584300000000000000000000000000000000000000000000000000000000) = CONST 
    0x1132: MSTORE v110f, v1110(0x474c584300000000000000000000000000000000000000000000000000000000)
    0x1135: JUMP v5fe(0x605)

    Begin block 0x605
    prev=[0x10fd], succ=[0x62a]
    =================================
    0x606: v606(0x40) = CONST 
    0x608: v608 = MLOAD v606(0x40)
    0x60b: v60b(0x20) = CONST 
    0x60d: v60d = ADD v60b(0x20), v608
    0x610: v610 = SUB v60d, v608
    0x612: MSTORE v608, v610
    0x616: v616 = MLOAD v1101
    0x618: MSTORE v60d, v616
    0x619: v619(0x20) = CONST 
    0x61b: v61b = ADD v619(0x20), v60d
    0x61f: v61f = MLOAD v1101
    0x621: v621(0x20) = CONST 
    0x623: v623 = ADD v621(0x20), v1101
    0x628: v628(0x0) = CONST 
    0x53d6: v53d6(0x62a) = CONST 
    0x53f6: JUMP v53d6(0x62a)

    Begin block 0x62a
    prev=[0x605, 0x633], succ=[0x633, 0x645]
    =================================
    0x62a_0x0: v62a_0 = PHI v628(0x0), v63e
    0x62d: v62d = LT v62a_0, v61f
    0x62e: v62e = ISZERO v62d
    0x62f: v62f(0x645) = CONST 
    0x632: JUMPI v62f(0x645), v62e

    Begin block 0x633
    prev=[0x62a], succ=[0x62a]
    =================================
    0x633_0x0: v633_0 = PHI v628(0x0), v63e
    0x635: v635 = ADD v623, v633_0
    0x636: v636 = MLOAD v635
    0x639: v639 = ADD v61b, v633_0
    0x63a: MSTORE v639, v636
    0x63b: v63b(0x20) = CONST 
    0x63e: v63e = ADD v633_0, v63b(0x20)
    0x641: v641(0x62a) = CONST 
    0x644: JUMP v641(0x62a)

    Begin block 0x645
    prev=[0x62a], succ=[0x659, 0x672]
    =================================
    0x64e: v64e = ADD v61f, v61b
    0x650: v650(0x1f) = CONST 
    0x652: v652 = AND v650(0x1f), v61f
    0x654: v654 = ISZERO v652
    0x655: v655(0x672) = CONST 
    0x658: JUMPI v655(0x672), v654

    Begin block 0x659
    prev=[0x645], succ=[0x672]
    =================================
    0x65b: v65b = SUB v64e, v652
    0x65d: v65d = MLOAD v65b
    0x65e: v65e(0x1) = CONST 
    0x661: v661(0x20) = CONST 
    0x663: v663 = SUB v661(0x20), v652
    0x664: v664(0x100) = CONST 
    0x667: v667 = EXP v664(0x100), v663
    0x668: v668 = SUB v667, v65e(0x1)
    0x669: v669 = NOT v668
    0x66a: v66a = AND v669, v65d
    0x66c: MSTORE v65b, v66a
    0x66d: v66d(0x20) = CONST 
    0x66f: v66f = ADD v66d(0x20), v65b
    0x5dd6: v5dd6(0x672) = CONST 
    0x5df6: JUMP v5dd6(0x672)

    Begin block 0x672
    prev=[0x645, 0x659], succ=[]
    =================================
    0x672_0x1: v672_1 = PHI v64e, v66f
    0x678: v678(0x40) = CONST 
    0x67a: v67a = MLOAD v678(0x40)
    0x67d: v67d = SUB v672_1, v67a
    0x67f: RETURN v67a, v67d

}

function minTokenPurchaseAmount()() public {
    Begin block 0x680
    prev=[], succ=[0x687, 0x68b]
    =================================
    0x681: v681 = CALLVALUE 
    0x682: v682 = ISZERO v681
    0x683: v683(0x68b) = CONST 
    0x686: JUMPI v683(0x68b), v682

    Begin block 0x687
    prev=[0x680], succ=[]
    =================================
    0x687: v687(0x0) = CONST 
    0x68a: REVERT v687(0x0), v687(0x0)

    Begin block 0x68b
    prev=[0x680], succ=[0x1136]
    =================================
    0x68c: v68c(0x693) = CONST 
    0x68f: v68f(0x1136) = CONST 
    0x692: JUMP v68f(0x1136)

    Begin block 0x1136
    prev=[0x68b], succ=[0x693]
    =================================
    0x1137: v1137(0x1c6bf526340000) = CONST 
    0x1140: JUMP v68c(0x693)

    Begin block 0x693
    prev=[0x1136], succ=[]
    =================================
    0x694: v694(0x40) = CONST 
    0x696: v696 = MLOAD v694(0x40)
    0x69a: MSTORE v696, v1137(0x1c6bf526340000)
    0x69b: v69b(0x20) = CONST 
    0x69d: v69d = ADD v69b(0x20), v696
    0x6a1: v6a1(0x40) = CONST 
    0x6a3: v6a3 = MLOAD v6a1(0x40)
    0x6a6: v6a6 = SUB v69d, v6a3
    0x6a8: RETURN v6a3, v6a6

}

function drain()() public {
    Begin block 0x6a9
    prev=[], succ=[0x6b0, 0x6b4]
    =================================
    0x6aa: v6aa = CALLVALUE 
    0x6ab: v6ab = ISZERO v6aa
    0x6ac: v6ac(0x6b4) = CONST 
    0x6af: JUMPI v6ac(0x6b4), v6ab

    Begin block 0x6b0
    prev=[0x6a9], succ=[]
    =================================
    0x6b0: v6b0(0x0) = CONST 
    0x6b3: REVERT v6b0(0x0), v6b0(0x0)

    Begin block 0x6b4
    prev=[0x6a9], succ=[0x6bc]
    =================================
    0x6b5: v6b5(0x6bc) = CONST 
    0x6b8: v6b8(0x1141) = CONST 
    0x6bb: CALLPRIVATE v6b8(0x1141), v6b5(0x6bc)

    Begin block 0x6bc
    prev=[0x6b4], succ=[]
    =================================
    0x6bd: STOP 

}

function buyToken()() public {
    Begin block 0x6be
    prev=[], succ=[0x6c6]
    =================================
    0x6bf: v6bf(0x6c6) = CONST 
    0x6c2: v6c2(0x120a) = CONST 
    0x6c5: CALLPRIVATE v6c2(0x120a), v6bf(0x6c6)

    Begin block 0x6c6
    prev=[0x6be], succ=[]
    =================================
    0x6c7: STOP 

}

function ethFundDeposit()() public {
    Begin block 0x6c8
    prev=[], succ=[0x6cf, 0x6d3]
    =================================
    0x6c9: v6c9 = CALLVALUE 
    0x6ca: v6ca = ISZERO v6c9
    0x6cb: v6cb(0x6d3) = CONST 
    0x6ce: JUMPI v6cb(0x6d3), v6ca

    Begin block 0x6cf
    prev=[0x6c8], succ=[]
    =================================
    0x6cf: v6cf(0x0) = CONST 
    0x6d2: REVERT v6cf(0x0), v6cf(0x0)

    Begin block 0x6d3
    prev=[0x6c8], succ=[0x1214]
    =================================
    0x6d4: v6d4(0x6db) = CONST 
    0x6d7: v6d7(0x1214) = CONST 
    0x6da: JUMP v6d7(0x1214)

    Begin block 0x1214
    prev=[0x6d3], succ=[0x6db]
    =================================
    0x1215: v1215(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12) = CONST 
    0x122b: JUMP v6d4(0x6db)

    Begin block 0x6db
    prev=[0x1214], succ=[]
    =================================
    0x6dc: v6dc(0x40) = CONST 
    0x6de: v6de = MLOAD v6dc(0x40)
    0x6e1: v6e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6f6: v6f6 = AND v6e1(0xffffffffffffffffffffffffffffffffffffffff), v1215(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12)
    0x6f7: v6f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x70c: v70c = AND v6f7(0xffffffffffffffffffffffffffffffffffffffff), v6f6
    0x70e: MSTORE v6de, v70c
    0x70f: v70f(0x20) = CONST 
    0x711: v711 = ADD v70f(0x20), v6de
    0x715: v715(0x40) = CONST 
    0x717: v717 = MLOAD v715(0x40)
    0x71a: v71a = SUB v711, v717
    0x71c: RETURN v717, v71a

}

function transfer(address,uint256)() public {
    Begin block 0x71d
    prev=[], succ=[0x724, 0x728]
    =================================
    0x71e: v71e = CALLVALUE 
    0x71f: v71f = ISZERO v71e
    0x720: v720(0x728) = CONST 
    0x723: JUMPI v720(0x728), v71f

    Begin block 0x724
    prev=[0x71d], succ=[]
    =================================
    0x724: v724(0x0) = CONST 
    0x727: REVERT v724(0x0), v724(0x0)

    Begin block 0x728
    prev=[0x71d], succ=[0x75d]
    =================================
    0x729: v729(0x75d) = CONST 
    0x72c: v72c(0x4) = CONST 
    0x730: v730 = CALLDATALOAD v72c(0x4)
    0x731: v731(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x746: v746 = AND v731(0xffffffffffffffffffffffffffffffffffffffff), v730
    0x748: v748(0x20) = CONST 
    0x74a: v74a(0x24) = ADD v748(0x20), v72c(0x4)
    0x74f: v74f = CALLDATALOAD v74a(0x24)
    0x751: v751(0x20) = CONST 
    0x753: v753(0x44) = ADD v751(0x20), v74a(0x24)
    0x759: v759(0x122c) = CONST 
    0x75c: v75c_0 = CALLPRIVATE v759(0x122c), v74f, v746, v729(0x75d)

    Begin block 0x75d
    prev=[0x728], succ=[]
    =================================
    0x75e: v75e(0x40) = CONST 
    0x760: v760 = MLOAD v75e(0x40)
    0x763: v763 = ISZERO v75c_0
    0x764: v764 = ISZERO v763
    0x765: v765 = ISZERO v764
    0x766: v766 = ISZERO v765
    0x768: MSTORE v760, v766
    0x769: v769(0x20) = CONST 
    0x76b: v76b = ADD v769(0x20), v760
    0x76f: v76f(0x40) = CONST 
    0x771: v771 = MLOAD v76f(0x40)
    0x774: v774 = SUB v76b, v771
    0x776: RETURN v771, v774

}

function emergencyFlag()() public {
    Begin block 0x777
    prev=[], succ=[0x77e, 0x782]
    =================================
    0x778: v778 = CALLVALUE 
    0x779: v779 = ISZERO v778
    0x77a: v77a(0x782) = CONST 
    0x77d: JUMPI v77a(0x782), v779

    Begin block 0x77e
    prev=[0x777], succ=[]
    =================================
    0x77e: v77e(0x0) = CONST 
    0x781: REVERT v77e(0x0), v77e(0x0)

    Begin block 0x782
    prev=[0x777], succ=[0x1395]
    =================================
    0x783: v783(0x78a) = CONST 
    0x786: v786(0x1395) = CONST 
    0x789: JUMP v786(0x1395)

    Begin block 0x1395
    prev=[0x782], succ=[0x78a]
    =================================
    0x1396: v1396(0x5) = CONST 
    0x1398: v1398(0x0) = CONST 
    0x139b: v139b = SLOAD v1396(0x5)
    0x139d: v139d(0x100) = CONST 
    0x13a0: v13a0(0x1) = EXP v139d(0x100), v1398(0x0)
    0x13a2: v13a2 = DIV v139b, v13a0(0x1)
    0x13a3: v13a3(0xff) = CONST 
    0x13a5: v13a5 = AND v13a3(0xff), v13a2
    0x13a7: JUMP v783(0x78a)

    Begin block 0x78a
    prev=[0x1395], succ=[]
    =================================
    0x78b: v78b(0x40) = CONST 
    0x78d: v78d = MLOAD v78b(0x40)
    0x790: v790 = ISZERO v13a5
    0x791: v791 = ISZERO v790
    0x792: v792 = ISZERO v791
    0x793: v793 = ISZERO v792
    0x795: MSTORE v78d, v793
    0x796: v796(0x20) = CONST 
    0x798: v798 = ADD v796(0x20), v78d
    0x79c: v79c(0x40) = CONST 
    0x79e: v79e = MLOAD v79c(0x40)
    0x7a1: v7a1 = SUB v798, v79e
    0x7a3: RETURN v79e, v7a1

}

function fundingStartBlock()() public {
    Begin block 0x7a4
    prev=[], succ=[0x7ab, 0x7af]
    =================================
    0x7a5: v7a5 = CALLVALUE 
    0x7a6: v7a6 = ISZERO v7a5
    0x7a7: v7a7(0x7af) = CONST 
    0x7aa: JUMPI v7a7(0x7af), v7a6

    Begin block 0x7ab
    prev=[0x7a4], succ=[]
    =================================
    0x7ab: v7ab(0x0) = CONST 
    0x7ae: REVERT v7ab(0x0), v7ab(0x0)

    Begin block 0x7af
    prev=[0x7a4], succ=[0x13a8]
    =================================
    0x7b0: v7b0(0x7b7) = CONST 
    0x7b3: v7b3(0x13a8) = CONST 
    0x7b6: JUMP v7b3(0x13a8)

    Begin block 0x13a8
    prev=[0x7af], succ=[0x7b7]
    =================================
    0x13a9: v13a9(0x6) = CONST 
    0x13ab: v13ab = SLOAD v13a9(0x6)
    0x13ad: JUMP v7b0(0x7b7)

    Begin block 0x7b7
    prev=[0x13a8], succ=[]
    =================================
    0x7b8: v7b8(0x40) = CONST 
    0x7ba: v7ba = MLOAD v7b8(0x40)
    0x7be: MSTORE v7ba, v13ab
    0x7bf: v7bf(0x20) = CONST 
    0x7c1: v7c1 = ADD v7bf(0x20), v7ba
    0x7c5: v7c5(0x40) = CONST 
    0x7c7: v7c7 = MLOAD v7c5(0x40)
    0x7ca: v7ca = SUB v7c1, v7c7
    0x7cc: RETURN v7c7, v7ca

}

function allowance(address,address)() public {
    Begin block 0x7cd
    prev=[], succ=[0x7d4, 0x7d8]
    =================================
    0x7ce: v7ce = CALLVALUE 
    0x7cf: v7cf = ISZERO v7ce
    0x7d0: v7d0(0x7d8) = CONST 
    0x7d3: JUMPI v7d0(0x7d8), v7cf

    Begin block 0x7d4
    prev=[0x7cd], succ=[]
    =================================
    0x7d4: v7d4(0x0) = CONST 
    0x7d7: REVERT v7d4(0x0), v7d4(0x0)

    Begin block 0x7d8
    prev=[0x7cd], succ=[0x13ae]
    =================================
    0x7d9: v7d9(0x823) = CONST 
    0x7dc: v7dc(0x4) = CONST 
    0x7e0: v7e0 = CALLDATALOAD v7dc(0x4)
    0x7e1: v7e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f6: v7f6 = AND v7e1(0xffffffffffffffffffffffffffffffffffffffff), v7e0
    0x7f8: v7f8(0x20) = CONST 
    0x7fa: v7fa(0x24) = ADD v7f8(0x20), v7dc(0x4)
    0x7ff: v7ff = CALLDATALOAD v7fa(0x24)
    0x800: v800(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x815: v815 = AND v800(0xffffffffffffffffffffffffffffffffffffffff), v7ff
    0x817: v817(0x20) = CONST 
    0x819: v819(0x44) = ADD v817(0x20), v7fa(0x24)
    0x81f: v81f(0x13ae) = CONST 
    0x822: JUMP v81f(0x13ae)

    Begin block 0x13ae
    prev=[0x7d8], succ=[0x823]
    =================================
    0x13af: v13af(0x0) = CONST 
    0x13b1: v13b1(0x2) = CONST 
    0x13b3: v13b3(0x0) = CONST 
    0x13b6: v13b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13cb: v13cb = AND v13b6(0xffffffffffffffffffffffffffffffffffffffff), v7f6
    0x13cc: v13cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e1: v13e1 = AND v13cc(0xffffffffffffffffffffffffffffffffffffffff), v13cb
    0x13e3: MSTORE v13b3(0x0), v13e1
    0x13e4: v13e4(0x20) = CONST 
    0x13e6: v13e6(0x20) = ADD v13e4(0x20), v13b3(0x0)
    0x13e9: MSTORE v13e6(0x20), v13b1(0x2)
    0x13ea: v13ea(0x20) = CONST 
    0x13ec: v13ec(0x40) = ADD v13ea(0x20), v13e6(0x20)
    0x13ed: v13ed(0x0) = CONST 
    0x13ef: v13ef = SHA3 v13ed(0x0), v13ec(0x40)
    0x13f0: v13f0(0x0) = CONST 
    0x13f3: v13f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1408: v1408 = AND v13f3(0xffffffffffffffffffffffffffffffffffffffff), v815
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v1408
    0x1420: MSTORE v13f0(0x0), v141e
    0x1421: v1421(0x20) = CONST 
    0x1423: v1423(0x20) = ADD v1421(0x20), v13f0(0x0)
    0x1426: MSTORE v1423(0x20), v13ef
    0x1427: v1427(0x20) = CONST 
    0x1429: v1429(0x40) = ADD v1427(0x20), v1423(0x20)
    0x142a: v142a(0x0) = CONST 
    0x142c: v142c = SHA3 v142a(0x0), v1429(0x40)
    0x142d: v142d = SLOAD v142c
    0x1434: JUMP v7d9(0x823)

    Begin block 0x823
    prev=[0x13ae], succ=[]
    =================================
    0x824: v824(0x40) = CONST 
    0x826: v826 = MLOAD v824(0x40)
    0x82a: MSTORE v826, v142d
    0x82b: v82b(0x20) = CONST 
    0x82d: v82d = ADD v82b(0x20), v826
    0x831: v831(0x40) = CONST 
    0x833: v833 = MLOAD v831(0x40)
    0x836: v836 = SUB v82d, v833
    0x838: RETURN v833, v836

}

function tokenCrowdsaleRate()() public {
    Begin block 0x839
    prev=[], succ=[0x840, 0x844]
    =================================
    0x83a: v83a = CALLVALUE 
    0x83b: v83b = ISZERO v83a
    0x83c: v83c(0x844) = CONST 
    0x83f: JUMPI v83c(0x844), v83b

    Begin block 0x840
    prev=[0x839], succ=[]
    =================================
    0x840: v840(0x0) = CONST 
    0x843: REVERT v840(0x0), v840(0x0)

    Begin block 0x844
    prev=[0x839], succ=[0x1435]
    =================================
    0x845: v845(0x84c) = CONST 
    0x848: v848(0x1435) = CONST 
    0x84b: JUMP v848(0x1435)

    Begin block 0x1435
    prev=[0x844], succ=[0x84c]
    =================================
    0x1436: v1436(0x2bc) = CONST 
    0x143a: JUMP v845(0x84c)

    Begin block 0x84c
    prev=[0x1435], succ=[]
    =================================
    0x84d: v84d(0x40) = CONST 
    0x84f: v84f = MLOAD v84d(0x40)
    0x853: MSTORE v84f, v1436(0x2bc)
    0x854: v854(0x20) = CONST 
    0x856: v856 = ADD v854(0x20), v84f
    0x85a: v85a(0x40) = CONST 
    0x85c: v85c = MLOAD v85a(0x40)
    0x85f: v85f = SUB v856, v85c
    0x861: RETURN v85c, v85f

}

function transferOwnership(address)() public {
    Begin block 0x862
    prev=[], succ=[0x869, 0x86d]
    =================================
    0x863: v863 = CALLVALUE 
    0x864: v864 = ISZERO v863
    0x865: v865(0x86d) = CONST 
    0x868: JUMPI v865(0x86d), v864

    Begin block 0x869
    prev=[0x862], succ=[]
    =================================
    0x869: v869(0x0) = CONST 
    0x86c: REVERT v869(0x0), v869(0x0)

    Begin block 0x86d
    prev=[0x862], succ=[0x899]
    =================================
    0x86e: v86e(0x899) = CONST 
    0x871: v871(0x4) = CONST 
    0x875: v875 = CALLDATALOAD v871(0x4)
    0x876: v876(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88b: v88b = AND v876(0xffffffffffffffffffffffffffffffffffffffff), v875
    0x88d: v88d(0x20) = CONST 
    0x88f: v88f(0x24) = ADD v88d(0x20), v871(0x4)
    0x895: v895(0x143b) = CONST 
    0x898: CALLPRIVATE v895(0x143b), v88b, v86e(0x899)

    Begin block 0x899
    prev=[0x86d], succ=[]
    =================================
    0x89a: STOP 

}

function 0x89b(v89barg0) private {
    Begin block 0x89b
    prev=[], succ=[0x8b4, 0x8b8]
    =================================
    0x89c: v89c(0x0) = CONST 
    0x89f: v89f(0x5) = CONST 
    0x8a1: v8a1(0x0) = CONST 
    0x8a4: v8a4 = SLOAD v89f(0x5)
    0x8a6: v8a6(0x100) = CONST 
    0x8a9: v8a9(0x1) = EXP v8a6(0x100), v8a1(0x0)
    0x8ab: v8ab = DIV v8a4, v8a9(0x1)
    0x8ac: v8ac(0xff) = CONST 
    0x8ae: v8ae = AND v8ac(0xff), v8ab
    0x8af: v8af = ISZERO v8ae
    0x8b0: v8b0(0x8b8) = CONST 
    0x8b3: JUMPI v8b0(0x8b8), v8af

    Begin block 0x8b4
    prev=[0x89b], succ=[]
    =================================
    0x8b4: v8b4(0x0) = CONST 
    0x8b7: REVERT v8b4(0x0), v8b4(0x0)

    Begin block 0x8b8
    prev=[0x89b], succ=[0x8c3, 0x8c7]
    =================================
    0x8b9: v8b9(0x7) = CONST 
    0x8bb: v8bb = SLOAD v8b9(0x7)
    0x8bc: v8bc = NUMBER 
    0x8bd: v8bd = GT v8bc, v8bb
    0x8be: v8be = ISZERO v8bd
    0x8bf: v8bf(0x8c7) = CONST 
    0x8c2: JUMPI v8bf(0x8c7), v8be

    Begin block 0x8c3
    prev=[0x8b8], succ=[]
    =================================
    0x8c3: v8c3(0x0) = CONST 
    0x8c6: REVERT v8c3(0x0), v8c3(0x0)

    Begin block 0x8c7
    prev=[0x8b8], succ=[0x8d7, 0x8db]
    =================================
    0x8c8: v8c8(0x1c6bf526340000) = CONST 
    0x8d0: v8d0 = CALLVALUE 
    0x8d1: v8d1 = LT v8d0, v8c8(0x1c6bf526340000)
    0x8d2: v8d2 = ISZERO v8d1
    0x8d3: v8d3(0x8db) = CONST 
    0x8d6: JUMPI v8d3(0x8db), v8d2

    Begin block 0x8d7
    prev=[0x8c7], succ=[]
    =================================
    0x8d7: v8d7(0x0) = CONST 
    0x8da: REVERT v8d7(0x0), v8d7(0x0)

    Begin block 0x8db
    prev=[0x8c7], succ=[0x8e3]
    =================================
    0x8dc: v8dc(0x8e3) = CONST 
    0x8df: v8df(0x1512) = CONST 
    0x8e2: v8e2_0 = CALLPRIVATE v8df(0x1512), v8dc(0x8e3)

    Begin block 0x8e3
    prev=[0x8db], succ=[0x8ef]
    =================================
    0x8e6: v8e6(0x8ef) = CONST 
    0x8e9: v8e9 = CALLVALUE 
    0x8eb: v8eb(0x1553) = CONST 
    0x8ee: v8ee_0 = CALLPRIVATE v8eb(0x1553), v8e2_0, v8e9, v8e6(0x8ef)

    Begin block 0x8ef
    prev=[0x8e3], succ=[0x8fd]
    =================================
    0x8f2: v8f2(0x8fd) = CONST 
    0x8f5: v8f5(0x0) = CONST 
    0x8f7: v8f7 = SLOAD v8f5(0x0)
    0x8f9: v8f9(0x1586) = CONST 
    0x8fc: v8fc_0 = CALLPRIVATE v8f9(0x1586), v8ee_0, v8f7, v8f2(0x8fd)

    Begin block 0x8fd
    prev=[0x8ef], succ=[0x918, 0x91c]
    =================================
    0x8fe: v8fe(0x0) = CONST 
    0x902: SSTORE v8fe(0x0), v8fc_0
    0x904: v904(0x12) = CONST 
    0x906: v906(0xa) = CONST 
    0x908: v908(0xde0b6b3a7640000) = EXP v906(0xa), v904(0x12)
    0x909: v909(0x2faf080) = CONST 
    0x90e: v90e(0x295be96e64066972000000) = MUL v909(0x2faf080), v908(0xde0b6b3a7640000)
    0x90f: v90f(0x0) = CONST 
    0x911: v911 = SLOAD v90f(0x0)
    0x912: v912 = GT v911, v90e(0x295be96e64066972000000)
    0x913: v913 = ISZERO v912
    0x914: v914(0x91c) = CONST 
    0x917: JUMPI v914(0x91c), v913

    Begin block 0x918
    prev=[0x8fd], succ=[]
    =================================
    0x918: v918(0x0) = CONST 
    0x91b: REVERT v918(0x0), v918(0x0)

    Begin block 0x91c
    prev=[0x8fd], succ=[]
    =================================
    0x91e: v91e(0x1) = CONST 
    0x920: v920(0x0) = CONST 
    0x922: v922 = CALLER 
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x938: v938 = AND v923(0xffffffffffffffffffffffffffffffffffffffff), v922
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94e: v94e = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v938
    0x950: MSTORE v920(0x0), v94e
    0x951: v951(0x20) = CONST 
    0x953: v953(0x20) = ADD v951(0x20), v920(0x0)
    0x956: MSTORE v953(0x20), v91e(0x1)
    0x957: v957(0x20) = CONST 
    0x959: v959(0x40) = ADD v957(0x20), v953(0x20)
    0x95a: v95a(0x0) = CONST 
    0x95c: v95c = SHA3 v95a(0x0), v959(0x40)
    0x95d: v95d(0x0) = CONST 
    0x961: v961 = SLOAD v95c
    0x962: v962 = ADD v961, v8ee_0
    0x968: SSTORE v95c, v962
    0x96a: v96a = CALLER 
    0x96b: v96b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x980: v980 = AND v96b(0xffffffffffffffffffffffffffffffffffffffff), v96a
    0x981: v981(0x7c37559e14c7b9ef0cdfd21ed9db1405efe242941f7ea455ff35ca61586b331c) = CONST 
    0x9a3: v9a3(0x40) = CONST 
    0x9a5: v9a5 = MLOAD v9a3(0x40)
    0x9a9: MSTORE v9a5, v8ee_0
    0x9aa: v9aa(0x20) = CONST 
    0x9ac: v9ac = ADD v9aa(0x20), v9a5
    0x9b0: v9b0(0x40) = CONST 
    0x9b2: v9b2 = MLOAD v9b0(0x40)
    0x9b5: v9b5 = SUB v9ac, v9b2
    0x9b7: LOG2 v9b2, v9b5, v981(0x7c37559e14c7b9ef0cdfd21ed9db1405efe242941f7ea455ff35ca61586b331c), v980
    0x9ba: RETURNPRIVATE v89barg0

}

function 0xb7a(vb7aarg0, vb7aarg1, vb7aarg2, vb7aarg3) private {
    Begin block 0xb7a
    prev=[], succ=[0xbc6, 0xc47]
    =================================
    0xb7b: vb7b(0x0) = CONST 
    0xb7e: vb7e(0x1) = CONST 
    0xb80: vb80(0x0) = CONST 
    0xb83: vb83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb98: vb98 = AND vb83(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg2
    0xb99: vb99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbae: vbae = AND vb99(0xffffffffffffffffffffffffffffffffffffffff), vb98
    0xbb0: MSTORE vb80(0x0), vbae
    0xbb1: vbb1(0x20) = CONST 
    0xbb3: vbb3(0x20) = ADD vbb1(0x20), vb80(0x0)
    0xbb6: MSTORE vbb3(0x20), vb7e(0x1)
    0xbb7: vbb7(0x20) = CONST 
    0xbb9: vbb9(0x40) = ADD vbb7(0x20), vbb3(0x20)
    0xbba: vbba(0x0) = CONST 
    0xbbc: vbbc = SHA3 vbba(0x0), vbb9(0x40)
    0xbbd: vbbd = SLOAD vbbc
    0xbbe: vbbe = LT vbbd, vb7aarg0
    0xbbf: vbbf = ISZERO vbbe
    0xbc1: vbc1 = ISZERO vbbf
    0xbc2: vbc2(0xc47) = CONST 
    0xbc5: JUMPI vbc2(0xc47), vbc1

    Begin block 0xbc6
    prev=[0xb7a], succ=[0xc47]
    =================================
    0xbc8: vbc8(0x2) = CONST 
    0xbca: vbca(0x0) = CONST 
    0xbcd: vbcd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe2: vbe2 = AND vbcd(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg2
    0xbe3: vbe3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf8: vbf8 = AND vbe3(0xffffffffffffffffffffffffffffffffffffffff), vbe2
    0xbfa: MSTORE vbca(0x0), vbf8
    0xbfb: vbfb(0x20) = CONST 
    0xbfd: vbfd(0x20) = ADD vbfb(0x20), vbca(0x0)
    0xc00: MSTORE vbfd(0x20), vbc8(0x2)
    0xc01: vc01(0x20) = CONST 
    0xc03: vc03(0x40) = ADD vc01(0x20), vbfd(0x20)
    0xc04: vc04(0x0) = CONST 
    0xc06: vc06 = SHA3 vc04(0x0), vc03(0x40)
    0xc07: vc07(0x0) = CONST 
    0xc09: vc09 = CALLER 
    0xc0a: vc0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1f: vc1f = AND vc0a(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0xc20: vc20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc35: vc35 = AND vc20(0xffffffffffffffffffffffffffffffffffffffff), vc1f
    0xc37: MSTORE vc07(0x0), vc35
    0xc38: vc38(0x20) = CONST 
    0xc3a: vc3a(0x20) = ADD vc38(0x20), vc07(0x0)
    0xc3d: MSTORE vc3a(0x20), vc06
    0xc3e: vc3e(0x20) = CONST 
    0xc40: vc40(0x40) = ADD vc3e(0x20), vc3a(0x20)
    0xc41: vc41(0x0) = CONST 
    0xc43: vc43 = SHA3 vc41(0x0), vc40(0x40)
    0xc44: vc44 = SLOAD vc43
    0xc45: vc45 = LT vc44, vb7aarg0
    0xc46: vc46 = ISZERO vc45
    0x67d6: v67d6(0xc47) = CONST 
    0x67f6: JUMP v67d6(0xc47)

    Begin block 0xc47
    prev=[0xb7a, 0xbc6], succ=[0xc4e, 0xc53]
    =================================
    0xc47_0x0: vc47_0 = PHI vbbf, vc46
    0xc49: vc49 = ISZERO vc47_0
    0xc4a: vc4a(0xc53) = CONST 
    0xc4d: JUMPI vc4a(0xc53), vc49

    Begin block 0xc4e
    prev=[0xc47], succ=[0xc53]
    =================================
    0xc4f: vc4f(0x0) = CONST 
    0xc52: vc52 = GT vb7aarg0, vc4f(0x0)
    0x71d6: v71d6(0xc53) = CONST 
    0x71f6: JUMP v71d6(0xc53)

    Begin block 0xc53
    prev=[0xc47, 0xc4e], succ=[0xc59, 0xdea]
    =================================
    0xc53_0x0: vc53_0 = PHI vbbf, vc46, vc52
    0xc54: vc54 = ISZERO vc53_0
    0xc55: vc55(0xdea) = CONST 
    0xc58: JUMPI vc55(0xdea), vc54

    Begin block 0xc59
    prev=[0xc53], succ=[0x1ac0c]
    =================================
    0xc5a: vc5a(0x1) = CONST 
    0xc5c: vc5c(0x0) = CONST 
    0xc5f: vc5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc74: vc74 = AND vc5f(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg1
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8a: vc8a = AND vc75(0xffffffffffffffffffffffffffffffffffffffff), vc74
    0xc8c: MSTORE vc5c(0x0), vc8a
    0xc8d: vc8d(0x20) = CONST 
    0xc8f: vc8f(0x20) = ADD vc8d(0x20), vc5c(0x0)
    0xc92: MSTORE vc8f(0x20), vc5a(0x1)
    0xc93: vc93(0x20) = CONST 
    0xc95: vc95(0x40) = ADD vc93(0x20), vc8f(0x20)
    0xc96: vc96(0x0) = CONST 
    0xc98: vc98 = SHA3 vc96(0x0), vc95(0x40)
    0xc99: vc99(0x0) = CONST 
    0xc9d: vc9d = SLOAD vc98
    0xc9e: vc9e = ADD vc9d, vb7aarg0
    0xca4: SSTORE vc98, vc9e
    0xca7: vca7(0x1) = CONST 
    0xca9: vca9(0x0) = CONST 
    0xcac: vcac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc1: vcc1 = AND vcac(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg2
    0xcc2: vcc2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd7: vcd7 = AND vcc2(0xffffffffffffffffffffffffffffffffffffffff), vcc1
    0xcd9: MSTORE vca9(0x0), vcd7
    0xcda: vcda(0x20) = CONST 
    0xcdc: vcdc(0x20) = ADD vcda(0x20), vca9(0x0)
    0xcdf: MSTORE vcdc(0x20), vca7(0x1)
    0xce0: vce0(0x20) = CONST 
    0xce2: vce2(0x40) = ADD vce0(0x20), vcdc(0x20)
    0xce3: vce3(0x0) = CONST 
    0xce5: vce5 = SHA3 vce3(0x0), vce2(0x40)
    0xce6: vce6(0x0) = CONST 
    0xcea: vcea = SLOAD vce5
    0xceb: vceb = SUB vcea, vb7aarg0
    0xcf1: SSTORE vce5, vceb
    0xcf4: vcf4(0x2) = CONST 
    0xcf6: vcf6(0x0) = CONST 
    0xcf9: vcf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0e: vd0e = AND vcf9(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg2
    0xd0f: vd0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd24: vd24 = AND vd0f(0xffffffffffffffffffffffffffffffffffffffff), vd0e
    0xd26: MSTORE vcf6(0x0), vd24
    0xd27: vd27(0x20) = CONST 
    0xd29: vd29(0x20) = ADD vd27(0x20), vcf6(0x0)
    0xd2c: MSTORE vd29(0x20), vcf4(0x2)
    0xd2d: vd2d(0x20) = CONST 
    0xd2f: vd2f(0x40) = ADD vd2d(0x20), vd29(0x20)
    0xd30: vd30(0x0) = CONST 
    0xd32: vd32 = SHA3 vd30(0x0), vd2f(0x40)
    0xd33: vd33(0x0) = CONST 
    0xd35: vd35 = CALLER 
    0xd36: vd36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4b: vd4b = AND vd36(0xffffffffffffffffffffffffffffffffffffffff), vd35
    0xd4c: vd4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd61: vd61 = AND vd4c(0xffffffffffffffffffffffffffffffffffffffff), vd4b
    0xd63: MSTORE vd33(0x0), vd61
    0xd64: vd64(0x20) = CONST 
    0xd66: vd66(0x20) = ADD vd64(0x20), vd33(0x0)
    0xd69: MSTORE vd66(0x20), vd32
    0xd6a: vd6a(0x20) = CONST 
    0xd6c: vd6c(0x40) = ADD vd6a(0x20), vd66(0x20)
    0xd6d: vd6d(0x0) = CONST 
    0xd6f: vd6f = SHA3 vd6d(0x0), vd6c(0x40)
    0xd70: vd70(0x0) = CONST 
    0xd74: vd74 = SLOAD vd6f
    0xd75: vd75 = SUB vd74, vb7aarg0
    0xd7b: SSTORE vd6f, vd75
    0xd7e: vd7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd93: vd93 = AND vd7e(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg1
    0xd95: vd95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdaa: vdaa = AND vd95(0xffffffffffffffffffffffffffffffffffffffff), vb7aarg2
    0xdab: vdab(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xdcd: vdcd(0x40) = CONST 
    0xdcf: vdcf = MLOAD vdcd(0x40)
    0xdd3: MSTORE vdcf, vb7aarg0
    0xdd4: vdd4(0x20) = CONST 
    0xdd6: vdd6 = ADD vdd4(0x20), vdcf
    0xdda: vdda(0x40) = CONST 
    0xddc: vddc = MLOAD vdda(0x40)
    0xddf: vddf = SUB vdd6, vddc
    0xde1: LOG3 vddc, vddf, vdab(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vdaa, vd93
    0xde2: vde2(0x1) = CONST 
    0xde6: vde6(0x1ac0c) = CONST 
    0xde9: JUMP vde6(0x1ac0c)

    Begin block 0x1ac0c
    prev=[0xc59], succ=[]
    =================================
    0x1ac12: RETURNPRIVATE vb7aarg3, vde2(0x1)

    Begin block 0xdea
    prev=[0xc53], succ=[0x1ace9]
    =================================
    0xdeb: vdeb(0x0) = CONST 
    0x7bd6: v7bd6(0x1ace9) = CONST 
    0x7bf6: JUMP v7bd6(0x1ace9)

    Begin block 0x1ace9
    prev=[0xdea], succ=[]
    =================================
    0x1acef: RETURNPRIVATE vb7aarg3, vdeb(0x0)

}

function 0xf57(vf57arg0) private {
    Begin block 0xf57
    prev=[], succ=[0xfa7, 0x1ac32]
    =================================
    0xf58: vf58(0x4) = CONST 
    0xf5b: vf5b = SLOAD vf58(0x4)
    0xf5c: vf5c(0x1) = CONST 
    0xf5f: vf5f(0x1) = CONST 
    0xf61: vf61 = AND vf5f(0x1), vf5b
    0xf62: vf62 = ISZERO vf61
    0xf63: vf63(0x100) = CONST 
    0xf66: vf66 = MUL vf63(0x100), vf62
    0xf67: vf67 = SUB vf66, vf5c(0x1)
    0xf68: vf68 = AND vf67, vf5b
    0xf69: vf69(0x2) = CONST 
    0xf6c: vf6c = DIV vf68, vf69(0x2)
    0xf6e: vf6e(0x1f) = CONST 
    0xf70: vf70 = ADD vf6e(0x1f), vf6c
    0xf71: vf71(0x20) = CONST 
    0xf75: vf75 = DIV vf70, vf71(0x20)
    0xf76: vf76 = MUL vf75, vf71(0x20)
    0xf77: vf77(0x20) = CONST 
    0xf79: vf79 = ADD vf77(0x20), vf76
    0xf7a: vf7a(0x40) = CONST 
    0xf7c: vf7c = MLOAD vf7a(0x40)
    0xf7f: vf7f = ADD vf7c, vf79
    0xf80: vf80(0x40) = CONST 
    0xf82: MSTORE vf80(0x40), vf7f
    0xf89: MSTORE vf7c, vf6c
    0xf8a: vf8a(0x20) = CONST 
    0xf8c: vf8c = ADD vf8a(0x20), vf7c
    0xf8f: vf8f = SLOAD vf58(0x4)
    0xf90: vf90(0x1) = CONST 
    0xf93: vf93(0x1) = CONST 
    0xf95: vf95 = AND vf93(0x1), vf8f
    0xf96: vf96 = ISZERO vf95
    0xf97: vf97(0x100) = CONST 
    0xf9a: vf9a = MUL vf97(0x100), vf96
    0xf9b: vf9b = SUB vf9a, vf90(0x1)
    0xf9c: vf9c = AND vf9b, vf8f
    0xf9d: vf9d(0x2) = CONST 
    0xfa0: vfa0 = DIV vf9c, vf9d(0x2)
    0xfa2: vfa2 = ISZERO vfa0
    0xfa3: vfa3(0x1ac32) = CONST 
    0xfa6: JUMPI vfa3(0x1ac32), vfa2

    Begin block 0xfa7
    prev=[0xf57], succ=[0xfaf, 0xfc2]
    =================================
    0xfa8: vfa8(0x1f) = CONST 
    0xfaa: vfaa = LT vfa8(0x1f), vfa0
    0xfab: vfab(0xfc2) = CONST 
    0xfae: JUMPI vfab(0xfc2), vfaa

    Begin block 0xfaf
    prev=[0xfa7], succ=[0x1ac59]
    =================================
    0xfaf: vfaf(0x100) = CONST 
    0xfb4: vfb4 = SLOAD vf58(0x4)
    0xfb5: vfb5 = DIV vfb4, vfaf(0x100)
    0xfb6: vfb6 = MUL vfb5, vfaf(0x100)
    0xfb8: MSTORE vf8c, vfb6
    0xfba: vfba(0x20) = CONST 
    0xfbc: vfbc = ADD vfba(0x20), vf8c
    0xfbe: vfbe(0x1ac59) = CONST 
    0xfc1: JUMP vfbe(0x1ac59)

    Begin block 0x1ac59
    prev=[0xfaf], succ=[]
    =================================
    0x1ac60: RETURNPRIVATE vf57arg0, vf7c, vf57arg0

    Begin block 0xfc2
    prev=[0xfa7], succ=[0xfd0]
    =================================
    0xfc4: vfc4 = ADD vf8c, vfa0
    0xfc7: vfc7(0x0) = CONST 
    0xfc9: MSTORE vfc7(0x0), vf58(0x4)
    0xfca: vfca(0x20) = CONST 
    0xfcc: vfcc(0x0) = CONST 
    0xfce: vfce = SHA3 vfcc(0x0), vfca(0x20)
    0x85d6: v85d6(0xfd0) = CONST 
    0x85f6: JUMP v85d6(0xfd0)

    Begin block 0xfd0
    prev=[0xfc2, 0xfd0], succ=[0xfd0, 0xfe4]
    =================================
    0xfd0_0x0: vfd0_0 = PHI vf8c, vfdc
    0xfd0_0x1: vfd0_1 = PHI vfce, vfd8
    0xfd2: vfd2 = SLOAD vfd0_1
    0xfd4: MSTORE vfd0_0, vfd2
    0xfd6: vfd6(0x1) = CONST 
    0xfd8: vfd8 = ADD vfd6(0x1), vfd0_1
    0xfda: vfda(0x20) = CONST 
    0xfdc: vfdc = ADD vfda(0x20), vfd0_0
    0xfdf: vfdf = GT vfc4, vfdc
    0xfe0: vfe0(0xfd0) = CONST 
    0xfe3: JUMPI vfe0(0xfd0), vfdf

    Begin block 0xfe4
    prev=[0xfd0], succ=[0x1ad56]
    =================================
    0xfe6: vfe6 = SUB vfdc, vfc4
    0xfe7: vfe7(0x1f) = CONST 
    0xfe9: vfe9 = AND vfe7(0x1f), vfe6
    0xfeb: vfeb = ADD vfc4, vfe9
    0x8fd6: v8fd6(0x1ad56) = CONST 
    0x8ff6: JUMP v8fd6(0x1ad56)

    Begin block 0x1ad56
    prev=[0xfe4], succ=[]
    =================================
    0x1ad5d: RETURNPRIVATE vf57arg0, vf7c, vf57arg0

    Begin block 0x1ac32
    prev=[0xf57], succ=[]
    =================================
    0x1ac39: RETURNPRIVATE vf57arg0, vf7c, vf57arg0

}

