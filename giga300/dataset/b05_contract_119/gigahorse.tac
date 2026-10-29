// ---- Gigahorse recovered facts ----
// Contract: b05_contract_119
// Public functions (40):
//   _circulatingSupply()  [0xa253c06e]
//   _coldStorage()  [0xdf3a342]
//   _dev()  [0xe79ffa11]
//   _devFeesAddr()  [0x84794f8]
//   _frozenTokens()  [0x803287de]
//   _owner()  [0xb2bdfa7b]
//   _receiveEth()  [0x9478f7cf]
//   _tokePerEth()  [0xd7be503f]
//   _totalSupply()  [0x3eaaf86b]
//   addExchangePartnerAddressAndRate(address,uint256)  [0x4e2133ba]
//   addExchangePartnerTargetAddress(address)  [0x53e1509c]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   canExchange(address)  [0xe77b077f]
//   changeDev(address)  [0x88a8c95c]
//   changeDevFeesAddr(address)  [0xa9a70c0]
//   changeOwner(address)  [0xa6f9dae1]
//   changePayRate(uint256)  [0xda9c87fa]
//   contractExchangeRate(address)  [0xc1d6036b]
//   decimals()  [0x313ce567]
//   defrostFrozenTokens()  [0x6230ebda]
//   exchangePartners(address)  [0xec2f5685]
//   exchangeRates(address)  [0x85c15d9a]
//   exchangeTokensFromOtherContract(address,address,uint256)  [0x2aeacd4a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getCirculatingSupply()  [0x2b112e49]
//   getLifeVal()  [0x79e2bbea]
//   name()  [0x6fdde03]
//   payFeesToggle()  [0xc42edd61]
//   removeExchangePartnerTargetAddress(address)  [0xf4ed216c]
//   safeWithdrawal(address,uint256)  [0xd34dd1f0]
//   symbol()  [0x95d89b41]
//   toggleFreezeTokensFlag()  [0xafbddfa9]
//   toggleReceiveEth()  [0x626ebe39]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transfer(address,uint256,bytes)  [0xbe45fd62]
//   updateFeeAmount(uint256)  [0x9ea55bb0]
//   withdrawDevFees()  [0xda590d4]
// Storage (21 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x1_0_0]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x7, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x7_1_1]
//   slot 0x7, bytes 2-2, width 1 byte (bool/uint8-sized)   [stor0x7_2_2]
//   slot 0x7, bytes 3-3, width 1 byte (bool/uint8-sized)   [stor0x7_3_3]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x10, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x11, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (11):
//   addExchangePartnerAddressAndRate(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   addExchangePartnerAddressAndRate(address,uint256) guarded by stor0x4_0_19 [owner/access-guarded]
//   addExchangePartnerTargetAddress(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   addExchangePartnerTargetAddress(address) guarded by stor0x4_0_19 [owner/access-guarded]
//   changeDev(address) guarded by stor0x4_0_19 [owner/access-guarded]
//   changeDevFeesAddr(address) guarded by stor0x4_0_19 [owner/access-guarded]
//   changeOwner(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   changePayRate(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   changePayRate(uint256) guarded by stor0x4_0_19 [owner/access-guarded]
//   defrostFrozenTokens() guarded by stor0x3_0_19 [owner/access-guarded]
//   defrostFrozenTokens() guarded by stor0x4_0_19 [owner/access-guarded]
//   exchangeTokensFromOtherContract(address,address,uint256) guarded by 0x11
//   getLifeVal() guarded by stor0x3_0_19 [owner/access-guarded]
//   getLifeVal() guarded by stor0x4_0_19 [owner/access-guarded]
//   removeExchangePartnerTargetAddress(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   removeExchangePartnerTargetAddress(address) guarded by stor0x4_0_19 [owner/access-guarded]
//   updateFeeAmount(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   updateFeeAmount(uint256) guarded by stor0x4_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x11d69c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x10469c: v10469c(0x11d69c) = CONST 
    0x1046bc: JUMPI v10469c(0x11d69c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x11e09c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x10509c: v10509c(0x11e09c) = CONST 
    0x1050bc: JUMPI v10509c(0x11e09c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x11ea9c]
    =================================
    0x42: v42(0x84794f8) = CONST 
    0x47: v47 = EQ v42(0x84794f8), v35
    0x105a9c: v105a9c(0x11ea9c) = CONST 
    0x105abc: JUMPI v105a9c(0x11ea9c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x11f49c]
    =================================
    0x4d: v4d(0xa9a70c0) = CONST 
    0x52: v52 = EQ v4d(0xa9a70c0), v35
    0x10649c: v10649c(0x11f49c) = CONST 
    0x1064bc: JUMPI v10649c(0x11f49c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x11fe9c]
    =================================
    0x58: v58(0xda590d4) = CONST 
    0x5d: v5d = EQ v58(0xda590d4), v35
    0x106e9c: v106e9c(0x11fe9c) = CONST 
    0x106ebc: JUMPI v106e9c(0x11fe9c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x12089c]
    =================================
    0x63: v63(0xdf3a342) = CONST 
    0x68: v68 = EQ v63(0xdf3a342), v35
    0x10789c: v10789c(0x12089c) = CONST 
    0x1078bc: JUMPI v10789c(0x12089c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x12129c]
    =================================
    0x6e: v6e(0x12065fe0) = CONST 
    0x73: v73 = EQ v6e(0x12065fe0), v35
    0x10829c: v10829c(0x12129c) = CONST 
    0x1082bc: JUMPI v10829c(0x12129c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x121c9c]
    =================================
    0x79: v79(0x18160ddd) = CONST 
    0x7e: v7e = EQ v79(0x18160ddd), v35
    0x108c9c: v108c9c(0x121c9c) = CONST 
    0x108cbc: JUMPI v108c9c(0x121c9c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x12269c]
    =================================
    0x84: v84(0x27e235e3) = CONST 
    0x89: v89 = EQ v84(0x27e235e3), v35
    0x10969c: v10969c(0x12269c) = CONST 
    0x1096bc: JUMPI v10969c(0x12269c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x12309c]
    =================================
    0x8f: v8f(0x2aeacd4a) = CONST 
    0x94: v94 = EQ v8f(0x2aeacd4a), v35
    0x10a09c: v10a09c(0x12309c) = CONST 
    0x10a0bc: JUMPI v10a09c(0x12309c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x123a9c]
    =================================
    0x9a: v9a(0x2b112e49) = CONST 
    0x9f: v9f = EQ v9a(0x2b112e49), v35
    0x10aa9c: v10aa9c(0x123a9c) = CONST 
    0x10aabc: JUMPI v10aa9c(0x123a9c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x12449c]
    =================================
    0xa5: va5(0x313ce567) = CONST 
    0xaa: vaa = EQ va5(0x313ce567), v35
    0x10b49c: v10b49c(0x12449c) = CONST 
    0x10b4bc: JUMPI v10b49c(0x12449c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x124e9c]
    =================================
    0xb0: vb0(0x3eaaf86b) = CONST 
    0xb5: vb5 = EQ vb0(0x3eaaf86b), v35
    0x10be9c: v10be9c(0x124e9c) = CONST 
    0x10bebc: JUMPI v10be9c(0x124e9c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x12589c]
    =================================
    0xbb: vbb(0x4e2133ba) = CONST 
    0xc0: vc0 = EQ vbb(0x4e2133ba), v35
    0x10c89c: v10c89c(0x12589c) = CONST 
    0x10c8bc: JUMPI v10c89c(0x12589c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x12629c]
    =================================
    0xc6: vc6(0x53e1509c) = CONST 
    0xcb: vcb = EQ vc6(0x53e1509c), v35
    0x10d29c: v10d29c(0x12629c) = CONST 
    0x10d2bc: JUMPI v10d29c(0x12629c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x126c9c]
    =================================
    0xd1: vd1(0x6230ebda) = CONST 
    0xd6: vd6 = EQ vd1(0x6230ebda), v35
    0x10dc9c: v10dc9c(0x126c9c) = CONST 
    0x10dcbc: JUMPI v10dc9c(0x126c9c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x12769c]
    =================================
    0xdc: vdc(0x626ebe39) = CONST 
    0xe1: ve1 = EQ vdc(0x626ebe39), v35
    0x10e69c: v10e69c(0x12769c) = CONST 
    0x10e6bc: JUMPI v10e69c(0x12769c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x12809c]
    =================================
    0xe7: ve7(0x70a08231) = CONST 
    0xec: vec = EQ ve7(0x70a08231), v35
    0x10f09c: v10f09c(0x12809c) = CONST 
    0x10f0bc: JUMPI v10f09c(0x12809c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x128a9c]
    =================================
    0xf2: vf2(0x79e2bbea) = CONST 
    0xf7: vf7 = EQ vf2(0x79e2bbea), v35
    0x10fa9c: v10fa9c(0x128a9c) = CONST 
    0x10fabc: JUMPI v10fa9c(0x128a9c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x12949c]
    =================================
    0xfd: vfd(0x803287de) = CONST 
    0x102: v102 = EQ vfd(0x803287de), v35
    0x11049c: v11049c(0x12949c) = CONST 
    0x1104bc: JUMPI v11049c(0x12949c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x129e9c]
    =================================
    0x108: v108(0x85c15d9a) = CONST 
    0x10d: v10d = EQ v108(0x85c15d9a), v35
    0x110e9c: v110e9c(0x129e9c) = CONST 
    0x110ebc: JUMPI v110e9c(0x129e9c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x12a89c]
    =================================
    0x113: v113(0x88a8c95c) = CONST 
    0x118: v118 = EQ v113(0x88a8c95c), v35
    0x11189c: v11189c(0x12a89c) = CONST 
    0x1118bc: JUMPI v11189c(0x12a89c), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x12b29c]
    =================================
    0x11e: v11e(0x9478f7cf) = CONST 
    0x123: v123 = EQ v11e(0x9478f7cf), v35
    0x11229c: v11229c(0x12b29c) = CONST 
    0x1122bc: JUMPI v11229c(0x12b29c), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x12bc9c]
    =================================
    0x129: v129(0x95d89b41) = CONST 
    0x12e: v12e = EQ v129(0x95d89b41), v35
    0x112c9c: v112c9c(0x12bc9c) = CONST 
    0x112cbc: JUMPI v112c9c(0x12bc9c), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x12c69c]
    =================================
    0x134: v134(0x9ea55bb0) = CONST 
    0x139: v139 = EQ v134(0x9ea55bb0), v35
    0x11369c: v11369c(0x12c69c) = CONST 
    0x1136bc: JUMPI v11369c(0x12c69c), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x12d09c]
    =================================
    0x13f: v13f(0xa253c06e) = CONST 
    0x144: v144 = EQ v13f(0xa253c06e), v35
    0x11409c: v11409c(0x12d09c) = CONST 
    0x1140bc: JUMPI v11409c(0x12d09c), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x12da9c]
    =================================
    0x14a: v14a(0xa6f9dae1) = CONST 
    0x14f: v14f = EQ v14a(0xa6f9dae1), v35
    0x114a9c: v114a9c(0x12da9c) = CONST 
    0x114abc: JUMPI v114a9c(0x12da9c), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x12e49c]
    =================================
    0x155: v155(0xa9059cbb) = CONST 
    0x15a: v15a = EQ v155(0xa9059cbb), v35
    0x11549c: v11549c(0x12e49c) = CONST 
    0x1154bc: JUMPI v11549c(0x12e49c), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x12ee9c]
    =================================
    0x160: v160(0xafbddfa9) = CONST 
    0x165: v165 = EQ v160(0xafbddfa9), v35
    0x115e9c: v115e9c(0x12ee9c) = CONST 
    0x115ebc: JUMPI v115e9c(0x12ee9c), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x175, 0x12f89c]
    =================================
    0x16b: v16b(0xb2bdfa7b) = CONST 
    0x170: v170 = EQ v16b(0xb2bdfa7b), v35
    0x11689c: v11689c(0x12f89c) = CONST 
    0x1168bc: JUMPI v11689c(0x12f89c), v170

    Begin block 0x175
    prev=[0x16a], succ=[0x180, 0x13029c]
    =================================
    0x176: v176(0xbe45fd62) = CONST 
    0x17b: v17b = EQ v176(0xbe45fd62), v35
    0x11729c: v11729c(0x13029c) = CONST 
    0x1172bc: JUMPI v11729c(0x13029c), v17b

    Begin block 0x180
    prev=[0x175], succ=[0x18b, 0x130c9c]
    =================================
    0x181: v181(0xc1d6036b) = CONST 
    0x186: v186 = EQ v181(0xc1d6036b), v35
    0x117c9c: v117c9c(0x130c9c) = CONST 
    0x117cbc: JUMPI v117c9c(0x130c9c), v186

    Begin block 0x18b
    prev=[0x180], succ=[0x196, 0x13169c]
    =================================
    0x18c: v18c(0xc42edd61) = CONST 
    0x191: v191 = EQ v18c(0xc42edd61), v35
    0x11869c: v11869c(0x13169c) = CONST 
    0x1186bc: JUMPI v11869c(0x13169c), v191

    Begin block 0x196
    prev=[0x18b], succ=[0x1a1, 0x13209c]
    =================================
    0x197: v197(0xd34dd1f0) = CONST 
    0x19c: v19c = EQ v197(0xd34dd1f0), v35
    0x11909c: v11909c(0x13209c) = CONST 
    0x1190bc: JUMPI v11909c(0x13209c), v19c

    Begin block 0x1a1
    prev=[0x196], succ=[0x1ac, 0x132a9c]
    =================================
    0x1a2: v1a2(0xd7be503f) = CONST 
    0x1a7: v1a7 = EQ v1a2(0xd7be503f), v35
    0x119a9c: v119a9c(0x132a9c) = CONST 
    0x119abc: JUMPI v119a9c(0x132a9c), v1a7

    Begin block 0x1ac
    prev=[0x1a1], succ=[0x1b7, 0x13349c]
    =================================
    0x1ad: v1ad(0xda9c87fa) = CONST 
    0x1b2: v1b2 = EQ v1ad(0xda9c87fa), v35
    0x11a49c: v11a49c(0x13349c) = CONST 
    0x11a4bc: JUMPI v11a49c(0x13349c), v1b2

    Begin block 0x1b7
    prev=[0x1ac], succ=[0x1c2, 0x133e9c]
    =================================
    0x1b8: v1b8(0xe77b077f) = CONST 
    0x1bd: v1bd = EQ v1b8(0xe77b077f), v35
    0x11ae9c: v11ae9c(0x133e9c) = CONST 
    0x11aebc: JUMPI v11ae9c(0x133e9c), v1bd

    Begin block 0x1c2
    prev=[0x1b7], succ=[0x1cd, 0x13489c]
    =================================
    0x1c3: v1c3(0xe79ffa11) = CONST 
    0x1c8: v1c8 = EQ v1c3(0xe79ffa11), v35
    0x11b89c: v11b89c(0x13489c) = CONST 
    0x11b8bc: JUMPI v11b89c(0x13489c), v1c8

    Begin block 0x1cd
    prev=[0x1c2], succ=[0x1d8, 0x13529c]
    =================================
    0x1ce: v1ce(0xec2f5685) = CONST 
    0x1d3: v1d3 = EQ v1ce(0xec2f5685), v35
    0x11c29c: v11c29c(0x13529c) = CONST 
    0x11c2bc: JUMPI v11c29c(0x13529c), v1d3

    Begin block 0x1d8
    prev=[0x1cd], succ=[0x11d69c, 0x135c9c]
    =================================
    0x1d9: v1d9(0xf4ed216c) = CONST 
    0x1de: v1de = EQ v1d9(0xf4ed216c), v35
    0x11cc9c: v11cc9c(0x135c9c) = CONST 
    0x11ccbc: JUMPI v11cc9c(0x135c9c), v1de

    Begin block 0x11d69c
    prev=[0x0, 0x1d8], succ=[]
    =================================
    0x11d6bc: v11d6bc(0x1e3) = CONST 
    0x11d6dc: CALLPRIVATE v11d6bc(0x1e3)

    Begin block 0x135c9c
    prev=[0x1d8], succ=[]
    =================================
    0x135cbc: v135cbc(0xdd2) = CONST 
    0x135cdc: CALLPRIVATE v135cbc(0xdd2)

    Begin block 0x13529c
    prev=[0x1cd], succ=[]
    =================================
    0x1352bc: v1352bc(0xd77) = CONST 
    0x1352dc: CALLPRIVATE v1352bc(0xd77)

    Begin block 0x13489c
    prev=[0x1c2], succ=[]
    =================================
    0x1348bc: v1348bc(0xd20) = CONST 
    0x1348dc: CALLPRIVATE v1348bc(0xd20)

    Begin block 0x133e9c
    prev=[0x1b7], succ=[]
    =================================
    0x133ebc: v133ebc(0xcc5) = CONST 
    0x133edc: CALLPRIVATE v133ebc(0xcc5)

    Begin block 0x13349c
    prev=[0x1ac], succ=[]
    =================================
    0x1334bc: v1334bc(0xc98) = CONST 
    0x1334dc: CALLPRIVATE v1334bc(0xc98)

    Begin block 0x132a9c
    prev=[0x1a1], succ=[]
    =================================
    0x132abc: v132abc(0xc6d) = CONST 
    0x132adc: CALLPRIVATE v132abc(0xc6d)

    Begin block 0x13209c
    prev=[0x196], succ=[]
    =================================
    0x1320bc: v1320bc(0xc20) = CONST 
    0x1320dc: CALLPRIVATE v1320bc(0xc20)

    Begin block 0x13169c
    prev=[0x18b], succ=[]
    =================================
    0x1316bc: v1316bc(0xc09) = CONST 
    0x1316dc: CALLPRIVATE v1316bc(0xc09)

    Begin block 0x130c9c
    prev=[0x180], succ=[]
    =================================
    0x130cbc: v130cbc(0xbb2) = CONST 
    0x130cdc: CALLPRIVATE v130cbc(0xbb2)

    Begin block 0x13029c
    prev=[0x175], succ=[]
    =================================
    0x1302bc: v1302bc(0xb1f) = CONST 
    0x1302dc: CALLPRIVATE v1302bc(0xb1f)

    Begin block 0x12f89c
    prev=[0x16a], succ=[]
    =================================
    0x12f8bc: v12f8bc(0xac8) = CONST 
    0x12f8dc: CALLPRIVATE v12f8bc(0xac8)

    Begin block 0x12ee9c
    prev=[0x15f], succ=[]
    =================================
    0x12eebc: v12eebc(0xab1) = CONST 
    0x12eedc: CALLPRIVATE v12eebc(0xab1)

    Begin block 0x12e49c
    prev=[0x154], succ=[]
    =================================
    0x12e4bc: v12e4bc(0xa64) = CONST 
    0x12e4dc: CALLPRIVATE v12e4bc(0xa64)

    Begin block 0x12da9c
    prev=[0x149], succ=[]
    =================================
    0x12dabc: v12dabc(0xa21) = CONST 
    0x12dadc: CALLPRIVATE v12dabc(0xa21)

    Begin block 0x12d09c
    prev=[0x13e], succ=[]
    =================================
    0x12d0bc: v12d0bc(0x9f6) = CONST 
    0x12d0dc: CALLPRIVATE v12d0bc(0x9f6)

    Begin block 0x12c69c
    prev=[0x133], succ=[]
    =================================
    0x12c6bc: v12c6bc(0x9c9) = CONST 
    0x12c6dc: CALLPRIVATE v12c6bc(0x9c9)

    Begin block 0x12bc9c
    prev=[0x128], succ=[]
    =================================
    0x12bcbc: v12bcbc(0x939) = CONST 
    0x12bcdc: CALLPRIVATE v12bcbc(0x939)

    Begin block 0x12b29c
    prev=[0x11d], succ=[]
    =================================
    0x12b2bc: v12b2bc(0x90a) = CONST 
    0x12b2dc: CALLPRIVATE v12b2bc(0x90a)

    Begin block 0x12a89c
    prev=[0x112], succ=[]
    =================================
    0x12a8bc: v12a8bc(0x8c7) = CONST 
    0x12a8dc: CALLPRIVATE v12a8bc(0x8c7)

    Begin block 0x129e9c
    prev=[0x107], succ=[]
    =================================
    0x129ebc: v129ebc(0x870) = CONST 
    0x129edc: CALLPRIVATE v129ebc(0x870)

    Begin block 0x12949c
    prev=[0xfc], succ=[]
    =================================
    0x1294bc: v1294bc(0x845) = CONST 
    0x1294dc: CALLPRIVATE v1294bc(0x845)

    Begin block 0x128a9c
    prev=[0xf1], succ=[]
    =================================
    0x128abc: v128abc(0x81a) = CONST 
    0x128adc: CALLPRIVATE v128abc(0x81a)

    Begin block 0x12809c
    prev=[0xe6], succ=[]
    =================================
    0x1280bc: v1280bc(0x7c3) = CONST 
    0x1280dc: CALLPRIVATE v1280bc(0x7c3)

    Begin block 0x12769c
    prev=[0xdb], succ=[]
    =================================
    0x1276bc: v1276bc(0x7ac) = CONST 
    0x1276dc: CALLPRIVATE v1276bc(0x7ac)

    Begin block 0x126c9c
    prev=[0xd0], succ=[]
    =================================
    0x126cbc: v126cbc(0x795) = CONST 
    0x126cdc: CALLPRIVATE v126cbc(0x795)

    Begin block 0x12629c
    prev=[0xc5], succ=[]
    =================================
    0x1262bc: v1262bc(0x752) = CONST 
    0x1262dc: CALLPRIVATE v1262bc(0x752)

    Begin block 0x12589c
    prev=[0xba], succ=[]
    =================================
    0x1258bc: v1258bc(0x705) = CONST 
    0x1258dc: CALLPRIVATE v1258bc(0x705)

    Begin block 0x124e9c
    prev=[0xaf], succ=[]
    =================================
    0x124ebc: v124ebc(0x6da) = CONST 
    0x124edc: CALLPRIVATE v124ebc(0x6da)

    Begin block 0x12449c
    prev=[0xa4], succ=[]
    =================================
    0x1244bc: v1244bc(0x6a9) = CONST 
    0x1244dc: CALLPRIVATE v1244bc(0x6a9)

    Begin block 0x123a9c
    prev=[0x99], succ=[]
    =================================
    0x123abc: v123abc(0x67e) = CONST 
    0x123adc: CALLPRIVATE v123abc(0x67e)

    Begin block 0x12309c
    prev=[0x8e], succ=[]
    =================================
    0x1230bc: v1230bc(0x611) = CONST 
    0x1230dc: CALLPRIVATE v1230bc(0x611)

    Begin block 0x12269c
    prev=[0x83], succ=[]
    =================================
    0x1226bc: v1226bc(0x5ba) = CONST 
    0x1226dc: CALLPRIVATE v1226bc(0x5ba)

    Begin block 0x121c9c
    prev=[0x78], succ=[]
    =================================
    0x121cbc: v121cbc(0x58f) = CONST 
    0x121cdc: CALLPRIVATE v121cbc(0x58f)

    Begin block 0x12129c
    prev=[0x6d], succ=[]
    =================================
    0x1212bc: v1212bc(0x564) = CONST 
    0x1212dc: CALLPRIVATE v1212bc(0x564)

    Begin block 0x12089c
    prev=[0x62], succ=[]
    =================================
    0x1208bc: v1208bc(0x535) = CONST 
    0x1208dc: CALLPRIVATE v1208bc(0x535)

    Begin block 0x11fe9c
    prev=[0x57], succ=[]
    =================================
    0x11febc: v11febc(0x51e) = CONST 
    0x11fedc: CALLPRIVATE v11febc(0x51e)

    Begin block 0x11f49c
    prev=[0x4c], succ=[]
    =================================
    0x11f4bc: v11f4bc(0x4db) = CONST 
    0x11f4dc: CALLPRIVATE v11f4bc(0x4db)

    Begin block 0x11ea9c
    prev=[0x41], succ=[]
    =================================
    0x11eabc: v11eabc(0x484) = CONST 
    0x11eadc: CALLPRIVATE v11eabc(0x484)

    Begin block 0x11e09c
    prev=[0xd], succ=[]
    =================================
    0x11e0bc: v11e0bc(0x3f4) = CONST 
    0x11e0dc: CALLPRIVATE v11e0bc(0x3f4)

}

function 0x162c(v162carg0) private {
    Begin block 0x162c
    prev=[], succ=[0x1683, 0x16d5]
    =================================
    0x162d: v162d(0x4) = CONST 
    0x162f: v162f(0x0) = CONST 
    0x1632: v1632 = SLOAD v162d(0x4)
    0x1634: v1634(0x100) = CONST 
    0x1637: v1637(0x1) = EXP v1634(0x100), v162f(0x0)
    0x1639: v1639 = DIV v1632, v1637(0x1)
    0x163a: v163a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164f: v164f = AND v163a(0xffffffffffffffffffffffffffffffffffffffff), v1639
    0x1650: v1650(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1665: v1665 = AND v1650(0xffffffffffffffffffffffffffffffffffffffff), v164f
    0x1666: v1666 = CALLER 
    0x1667: v1667(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x167c: v167c = AND v1667(0xffffffffffffffffffffffffffffffffffffffff), v1666
    0x167d: v167d = EQ v167c, v1665
    0x167f: v167f(0x16d5) = CONST 
    0x1682: JUMPI v167f(0x16d5), v167d

    Begin block 0x1683
    prev=[0x162c], succ=[0x16d5]
    =================================
    0x1684: v1684(0x3) = CONST 
    0x1686: v1686(0x0) = CONST 
    0x1689: v1689 = SLOAD v1684(0x3)
    0x168b: v168b(0x100) = CONST 
    0x168e: v168e(0x1) = EXP v168b(0x100), v1686(0x0)
    0x1690: v1690 = DIV v1689, v168e(0x1)
    0x1691: v1691(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a6: v16a6 = AND v1691(0xffffffffffffffffffffffffffffffffffffffff), v1690
    0x16a7: v16a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16bc: v16bc = AND v16a7(0xffffffffffffffffffffffffffffffffffffffff), v16a6
    0x16bd: v16bd = CALLER 
    0x16be: v16be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d3: v16d3 = AND v16be(0xffffffffffffffffffffffffffffffffffffffff), v16bd
    0x16d4: v16d4 = EQ v16d3, v16bc
    0xea70: vea70(0x16d5) = CONST 
    0xea90: JUMP vea70(0x16d5)

    Begin block 0x16d5
    prev=[0x162c, 0x1683], succ=[0x16dc, 0x16e0]
    =================================
    0x16d5_0x0: v16d5_0 = PHI v167d, v16d4
    0x16d6: v16d6 = ISZERO v16d5_0
    0x16d7: v16d7 = ISZERO v16d6
    0x16d8: v16d8(0x16e0) = CONST 
    0x16db: JUMPI v16d8(0x16e0), v16d7

    Begin block 0x16dc
    prev=[0x16d5], succ=[]
    =================================
    0x16dc: v16dc(0x0) = CONST 
    0x16df: REVERT v16dc(0x0), v16dc(0x0)

    Begin block 0x16e0
    prev=[0x16d5], succ=[0x16f7, 0x1716]
    =================================
    0x16e1: v16e1(0x7) = CONST 
    0x16e3: v16e3(0x1) = CONST 
    0x16e6: v16e6 = SLOAD v16e1(0x7)
    0x16e8: v16e8(0x100) = CONST 
    0x16eb: v16eb(0x100) = EXP v16e8(0x100), v16e3(0x1)
    0x16ed: v16ed = DIV v16e6, v16eb(0x100)
    0x16ee: v16ee(0xff) = CONST 
    0x16f0: v16f0 = AND v16ee(0xff), v16ed
    0x16f1: v16f1 = ISZERO v16f0
    0x16f2: v16f2 = ISZERO v16f1
    0x16f3: v16f3(0x1716) = CONST 
    0x16f6: JUMPI v16f3(0x1716), v16f2

    Begin block 0x16f7
    prev=[0x16e0], succ=[0x3658e]
    =================================
    0x16f7: v16f7(0x1) = CONST 
    0x16f9: v16f9(0x7) = CONST 
    0x16fb: v16fb(0x1) = CONST 
    0x16fd: v16fd(0x100) = CONST 
    0x1700: v1700(0x100) = EXP v16fd(0x100), v16fb(0x1)
    0x1702: v1702 = SLOAD v16f9(0x7)
    0x1704: v1704(0xff) = CONST 
    0x1706: v1706(0xff00) = MUL v1704(0xff), v1700(0x100)
    0x1707: v1707(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1706(0xff00)
    0x1708: v1708 = AND v1707(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1702
    0x170b: v170b(0x0) = ISZERO v16f7(0x1)
    0x170c: v170c(0x1) = ISZERO v170b(0x0)
    0x170d: v170d(0x100) = MUL v170c(0x1), v1700(0x100)
    0x170e: v170e = OR v170d(0x100), v1708
    0x1710: SSTORE v16f9(0x7), v170e
    0x1712: v1712(0x3658e) = CONST 
    0x1715: JUMP v1712(0x3658e)

    Begin block 0x3658e
    prev=[0x16f7], succ=[]
    =================================
    0x3658f: RETURNPRIVATE v162carg0

    Begin block 0x1716
    prev=[0x16e0], succ=[0x5c44e]
    =================================
    0x1717: v1717(0x0) = CONST 
    0x1719: v1719(0x7) = CONST 
    0x171b: v171b(0x1) = CONST 
    0x171d: v171d(0x100) = CONST 
    0x1720: v1720(0x100) = EXP v171d(0x100), v171b(0x1)
    0x1722: v1722 = SLOAD v1719(0x7)
    0x1724: v1724(0xff) = CONST 
    0x1726: v1726(0xff00) = MUL v1724(0xff), v1720(0x100)
    0x1727: v1727(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1726(0xff00)
    0x1728: v1728 = AND v1727(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1722
    0x172b: v172b(0x1) = ISZERO v1717(0x0)
    0x172c: v172c(0x0) = ISZERO v172b(0x1)
    0x172d: v172d(0x0) = MUL v172c(0x0), v1720(0x100)
    0x172e: v172e = OR v172d(0x0), v1728
    0x1730: SSTORE v1719(0x7), v172e
    0xf470: vf470(0x5c44e) = CONST 
    0xf490: JUMP vf470(0x5c44e)

    Begin block 0x5c44e
    prev=[0x1716], succ=[]
    =================================
    0x5c44f: RETURNPRIVATE v162carg0

}

function 0x1734(v1734arg0, v1734arg1) private {
    Begin block 0x1734
    prev=[], succ=[]
    =================================
    0x1735: v1735(0x0) = CONST 
    0x1737: v1737(0xf) = CONST 
    0x1739: v1739(0x0) = CONST 
    0x173c: v173c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1751: v1751 = AND v173c(0xffffffffffffffffffffffffffffffffffffffff), v1734arg0
    0x1752: v1752(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1767: v1767 = AND v1752(0xffffffffffffffffffffffffffffffffffffffff), v1751
    0x1769: MSTORE v1739(0x0), v1767
    0x176a: v176a(0x20) = CONST 
    0x176c: v176c(0x20) = ADD v176a(0x20), v1739(0x0)
    0x176f: MSTORE v176c(0x20), v1737(0xf)
    0x1770: v1770(0x20) = CONST 
    0x1772: v1772(0x40) = ADD v1770(0x20), v176c(0x20)
    0x1773: v1773(0x0) = CONST 
    0x1775: v1775 = SHA3 v1773(0x0), v1772(0x40)
    0x1776: v1776 = SLOAD v1775
    0x177c: RETURNPRIVATE v1734arg1, v1776

}

function 0x190c(v190carg0) private {
    Begin block 0x190c
    prev=[], succ=[0x195c, 0x365af]
    =================================
    0x190d: v190d(0x2) = CONST 
    0x1910: v1910 = SLOAD v190d(0x2)
    0x1911: v1911(0x1) = CONST 
    0x1914: v1914(0x1) = CONST 
    0x1916: v1916 = AND v1914(0x1), v1910
    0x1917: v1917 = ISZERO v1916
    0x1918: v1918(0x100) = CONST 
    0x191b: v191b = MUL v1918(0x100), v1917
    0x191c: v191c = SUB v191b, v1911(0x1)
    0x191d: v191d = AND v191c, v1910
    0x191e: v191e(0x2) = CONST 
    0x1921: v1921 = DIV v191d, v191e(0x2)
    0x1923: v1923(0x1f) = CONST 
    0x1925: v1925 = ADD v1923(0x1f), v1921
    0x1926: v1926(0x20) = CONST 
    0x192a: v192a = DIV v1925, v1926(0x20)
    0x192b: v192b = MUL v192a, v1926(0x20)
    0x192c: v192c(0x20) = CONST 
    0x192e: v192e = ADD v192c(0x20), v192b
    0x192f: v192f(0x40) = CONST 
    0x1931: v1931 = MLOAD v192f(0x40)
    0x1934: v1934 = ADD v1931, v192e
    0x1935: v1935(0x40) = CONST 
    0x1937: MSTORE v1935(0x40), v1934
    0x193e: MSTORE v1931, v1921
    0x193f: v193f(0x20) = CONST 
    0x1941: v1941 = ADD v193f(0x20), v1931
    0x1944: v1944 = SLOAD v190d(0x2)
    0x1945: v1945(0x1) = CONST 
    0x1948: v1948(0x1) = CONST 
    0x194a: v194a = AND v1948(0x1), v1944
    0x194b: v194b = ISZERO v194a
    0x194c: v194c(0x100) = CONST 
    0x194f: v194f = MUL v194c(0x100), v194b
    0x1950: v1950 = SUB v194f, v1945(0x1)
    0x1951: v1951 = AND v1950, v1944
    0x1952: v1952(0x2) = CONST 
    0x1955: v1955 = DIV v1951, v1952(0x2)
    0x1957: v1957 = ISZERO v1955
    0x1958: v1958(0x365af) = CONST 
    0x195b: JUMPI v1958(0x365af), v1957

    Begin block 0x195c
    prev=[0x190c], succ=[0x1964, 0x1977]
    =================================
    0x195d: v195d(0x1f) = CONST 
    0x195f: v195f = LT v195d(0x1f), v1955
    0x1960: v1960(0x1977) = CONST 
    0x1963: JUMPI v1960(0x1977), v195f

    Begin block 0x1964
    prev=[0x195c], succ=[0x365d6]
    =================================
    0x1964: v1964(0x100) = CONST 
    0x1969: v1969 = SLOAD v190d(0x2)
    0x196a: v196a = DIV v1969, v1964(0x100)
    0x196b: v196b = MUL v196a, v1964(0x100)
    0x196d: MSTORE v1941, v196b
    0x196f: v196f(0x20) = CONST 
    0x1971: v1971 = ADD v196f(0x20), v1941
    0x1973: v1973(0x365d6) = CONST 
    0x1976: JUMP v1973(0x365d6)

    Begin block 0x365d6
    prev=[0x1964], succ=[]
    =================================
    0x365dd: RETURNPRIVATE v190carg0, v1931, v190carg0

    Begin block 0x1977
    prev=[0x195c], succ=[0x1985]
    =================================
    0x1979: v1979 = ADD v1941, v1955
    0x197c: v197c(0x0) = CONST 
    0x197e: MSTORE v197c(0x0), v190d(0x2)
    0x197f: v197f(0x20) = CONST 
    0x1981: v1981(0x0) = CONST 
    0x1983: v1983 = SHA3 v1981(0x0), v197f(0x20)
    0x10870: v10870(0x1985) = CONST 
    0x10890: JUMP v10870(0x1985)

    Begin block 0x1985
    prev=[0x1977, 0x1985], succ=[0x1985, 0x1999]
    =================================
    0x1985_0x0: v1985_0 = PHI v1941, v1991
    0x1985_0x1: v1985_1 = PHI v1983, v198d
    0x1987: v1987 = SLOAD v1985_1
    0x1989: MSTORE v1985_0, v1987
    0x198b: v198b(0x1) = CONST 
    0x198d: v198d = ADD v198b(0x1), v1985_1
    0x198f: v198f(0x20) = CONST 
    0x1991: v1991 = ADD v198f(0x20), v1985_0
    0x1994: v1994 = GT v1979, v1991
    0x1995: v1995(0x1985) = CONST 
    0x1998: JUMPI v1995(0x1985), v1994

    Begin block 0x1999
    prev=[0x1985], succ=[0x5c496]
    =================================
    0x199b: v199b = SUB v1991, v1979
    0x199c: v199c(0x1f) = CONST 
    0x199e: v199e = AND v199c(0x1f), v199b
    0x19a0: v19a0 = ADD v1979, v199e
    0x11270: v11270(0x5c496) = CONST 
    0x11290: JUMP v11270(0x5c496)

    Begin block 0x5c496
    prev=[0x1999], succ=[]
    =================================
    0x5c49d: RETURNPRIVATE v190carg0, v1931, v190carg0

    Begin block 0x365af
    prev=[0x190c], succ=[]
    =================================
    0x365b6: RETURNPRIVATE v190carg0, v1931, v190carg0

}

function 0x1b2e(v1b2earg0, v1b2earg1, v1b2earg2) private {
    Begin block 0x1b2e
    prev=[], succ=[0x1b7a, 0x1b7e]
    =================================
    0x1b2f: v1b2f(0x0) = CONST 
    0x1b32: v1b32(0xf) = CONST 
    0x1b34: v1b34(0x0) = CONST 
    0x1b36: v1b36 = CALLER 
    0x1b37: v1b37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b4c: v1b4c = AND v1b37(0xffffffffffffffffffffffffffffffffffffffff), v1b36
    0x1b4d: v1b4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b62: v1b62 = AND v1b4d(0xffffffffffffffffffffffffffffffffffffffff), v1b4c
    0x1b64: MSTORE v1b34(0x0), v1b62
    0x1b65: v1b65(0x20) = CONST 
    0x1b67: v1b67(0x20) = ADD v1b65(0x20), v1b34(0x0)
    0x1b6a: MSTORE v1b67(0x20), v1b32(0xf)
    0x1b6b: v1b6b(0x20) = CONST 
    0x1b6d: v1b6d(0x40) = ADD v1b6b(0x20), v1b67(0x20)
    0x1b6e: v1b6e(0x0) = CONST 
    0x1b70: v1b70 = SHA3 v1b6e(0x0), v1b6d(0x40)
    0x1b71: v1b71 = SLOAD v1b70
    0x1b72: v1b72 = LT v1b71, v1b2earg0
    0x1b73: v1b73 = ISZERO v1b72
    0x1b74: v1b74 = ISZERO v1b73
    0x1b75: v1b75 = ISZERO v1b74
    0x1b76: v1b76(0x1b7e) = CONST 
    0x1b79: JUMPI v1b76(0x1b7e), v1b75

    Begin block 0x1b7a
    prev=[0x1b2e], succ=[]
    =================================
    0x1b7a: v1b7a(0x0) = CONST 
    0x1b7d: REVERT v1b7a(0x0), v1b7a(0x0)

    Begin block 0x1b7e
    prev=[0x1b2e], succ=[0x1bb3, 0x1c83]
    =================================
    0x1b7f: v1b7f = ADDRESS 
    0x1b80: v1b80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b95: v1b95 = AND v1b80(0xffffffffffffffffffffffffffffffffffffffff), v1b7f
    0x1b97: v1b97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bac: v1bac = AND v1b97(0xffffffffffffffffffffffffffffffffffffffff), v1b2earg1
    0x1bad: v1bad = EQ v1bac, v1b95
    0x1bae: v1bae = ISZERO v1bad
    0x1baf: v1baf(0x1c83) = CONST 
    0x1bb2: JUMPI v1baf(0x1c83), v1bae

    Begin block 0x1bb3
    prev=[0x1b7e], succ=[0x1bbe]
    =================================
    0x1bb3: v1bb3(0x1bbe) = CONST 
    0x1bb6: v1bb6(0xc) = CONST 
    0x1bb8: v1bb8 = SLOAD v1bb6(0xc)
    0x1bba: v1bba(0xe82) = CONST 
    0x1bbd: v1bbd_0 = CALLPRIVATE v1bba(0xe82), v1b2earg0, v1bb8, v1bb3(0x1bbe)

    Begin block 0x1bbe
    prev=[0x1bb3], succ=[0x1bd0]
    =================================
    0x1bbf: v1bbf(0xc) = CONST 
    0x1bc3: SSTORE v1bbf(0xc), v1bbd_0
    0x1bc5: v1bc5(0x1bd6) = CONST 
    0x1bc8: v1bc8(0x1bd0) = CONST 
    0x1bcb: v1bcb = CALLER 
    0x1bcc: v1bcc(0x1734) = CONST 
    0x1bcf: v1bcf_0 = CALLPRIVATE v1bcc(0x1734), v1bcb, v1bc8(0x1bd0)

    Begin block 0x1bd0
    prev=[0x1bbe], succ=[0x1bd6]
    =================================
    0x1bd2: v1bd2(0xe66) = CONST 
    0x1bd5: v1bd5_0 = CALLPRIVATE v1bd2(0xe66), v1b2earg0, v1bcf_0, v1bc5(0x1bd6)

    Begin block 0x1bd6
    prev=[0x1bd0], succ=[0x365fd]
    =================================
    0x1bd7: v1bd7(0xf) = CONST 
    0x1bd9: v1bd9(0x0) = CONST 
    0x1bdb: v1bdb = CALLER 
    0x1bdc: v1bdc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf1: v1bf1 = AND v1bdc(0xffffffffffffffffffffffffffffffffffffffff), v1bdb
    0x1bf2: v1bf2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c07: v1c07 = AND v1bf2(0xffffffffffffffffffffffffffffffffffffffff), v1bf1
    0x1c09: MSTORE v1bd9(0x0), v1c07
    0x1c0a: v1c0a(0x20) = CONST 
    0x1c0c: v1c0c(0x20) = ADD v1c0a(0x20), v1bd9(0x0)
    0x1c0f: MSTORE v1c0c(0x20), v1bd7(0xf)
    0x1c10: v1c10(0x20) = CONST 
    0x1c12: v1c12(0x40) = ADD v1c10(0x20), v1c0c(0x20)
    0x1c13: v1c13(0x0) = CONST 
    0x1c15: v1c15 = SHA3 v1c13(0x0), v1c12(0x40)
    0x1c18: SSTORE v1c15, v1bd5_0
    0x1c1b: v1c1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c30: v1c30 = AND v1c1b(0xffffffffffffffffffffffffffffffffffffffff), v1b2earg1
    0x1c31: v1c31 = CALLER 
    0x1c32: v1c32(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c47: v1c47 = AND v1c32(0xffffffffffffffffffffffffffffffffffffffff), v1c31
    0x1c48: v1c48(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1c6a: v1c6a(0x40) = CONST 
    0x1c6c: v1c6c = MLOAD v1c6a(0x40)
    0x1c70: MSTORE v1c6c, v1b2earg0
    0x1c71: v1c71(0x20) = CONST 
    0x1c73: v1c73 = ADD v1c71(0x20), v1c6c
    0x1c77: v1c77(0x40) = CONST 
    0x1c79: v1c79 = MLOAD v1c77(0x40)
    0x1c7c: v1c7c = SUB v1c73, v1c79
    0x1c7e: LOG3 v1c79, v1c7c, v1c48(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1c47, v1c30
    0x1c7f: v1c7f(0x365fd) = CONST 
    0x1c82: JUMP v1c7f(0x365fd)

    Begin block 0x365fd
    prev=[0x1bd6], succ=[]
    =================================
    0x36601: RETURNPRIVATE v1b2earg2

    Begin block 0x1c83
    prev=[0x1b7e], succ=[0x1c92, 0x1ca0]
    =================================
    0x1c85: v1c85 = EXTCODESIZE v1b2earg1
    0x1c88: v1c88(0x0) = CONST 
    0x1c8b: v1c8b = EQ v1c85, v1c88(0x0)
    0x1c8c: v1c8c = ISZERO v1c8b
    0x1c8d: v1c8d = ISZERO v1c8c
    0x1c8e: v1c8e(0x1ca0) = CONST 
    0x1c91: JUMPI v1c8e(0x1ca0), v1c8d

    Begin block 0x1c92
    prev=[0x1c83], succ=[0x1c9b]
    =================================
    0x1c92: v1c92(0x1c9b) = CONST 
    0x1c97: v1c97(0x272a) = CONST 
    0x1c9a: CALLPRIVATE v1c97(0x272a), v1b2earg0, v1b2earg1, v1c92(0x1c9b)

    Begin block 0x1c9b
    prev=[0x1c92], succ=[0x36621]
    =================================
    0x1c9c: v1c9c(0x36621) = CONST 
    0x1c9f: JUMP v1c9c(0x36621)

    Begin block 0x36621
    prev=[0x1c9b], succ=[0x82315]
    =================================
    0x482aa: v482aa(0x82315) = CONST 
    0x482ca: JUMP v482aa(0x82315)

    Begin block 0x82315
    prev=[0x36621], succ=[]
    =================================
    0x82319: RETURNPRIVATE v1b2earg2

    Begin block 0x1ca0
    prev=[0x1c83], succ=[0x1cac]
    =================================
    0x1ca1: v1ca1(0x1cb2) = CONST 
    0x1ca4: v1ca4(0x1cac) = CONST 
    0x1ca7: v1ca7 = CALLER 
    0x1ca8: v1ca8(0x1734) = CONST 
    0x1cab: v1cab_0 = CALLPRIVATE v1ca8(0x1734), v1ca7, v1ca4(0x1cac)

    Begin block 0x1cac
    prev=[0x1ca0], succ=[0x1cb2]
    =================================
    0x1cae: v1cae(0xe66) = CONST 
    0x1cb1: v1cb1_0 = CALLPRIVATE v1cae(0xe66), v1b2earg0, v1cab_0, v1ca1(0x1cb2)

    Begin block 0x1cb2
    prev=[0x1cac], succ=[0x1d3e]
    =================================
    0x1cb3: v1cb3(0xf) = CONST 
    0x1cb5: v1cb5(0x0) = CONST 
    0x1cb7: v1cb7 = CALLER 
    0x1cb8: v1cb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ccd: v1ccd = AND v1cb8(0xffffffffffffffffffffffffffffffffffffffff), v1cb7
    0x1cce: v1cce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ce3: v1ce3 = AND v1cce(0xffffffffffffffffffffffffffffffffffffffff), v1ccd
    0x1ce5: MSTORE v1cb5(0x0), v1ce3
    0x1ce6: v1ce6(0x20) = CONST 
    0x1ce8: v1ce8(0x20) = ADD v1ce6(0x20), v1cb5(0x0)
    0x1ceb: MSTORE v1ce8(0x20), v1cb3(0xf)
    0x1cec: v1cec(0x20) = CONST 
    0x1cee: v1cee(0x40) = ADD v1cec(0x20), v1ce8(0x20)
    0x1cef: v1cef(0x0) = CONST 
    0x1cf1: v1cf1 = SHA3 v1cef(0x0), v1cee(0x40)
    0x1cf4: SSTORE v1cf1, v1cb1_0
    0x1cf6: v1cf6(0x1d3e) = CONST 
    0x1cf9: v1cf9(0xf) = CONST 
    0x1cfb: v1cfb(0x0) = CONST 
    0x1cfe: v1cfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d13: v1d13 = AND v1cfe(0xffffffffffffffffffffffffffffffffffffffff), v1b2earg1
    0x1d14: v1d14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d29: v1d29 = AND v1d14(0xffffffffffffffffffffffffffffffffffffffff), v1d13
    0x1d2b: MSTORE v1cfb(0x0), v1d29
    0x1d2c: v1d2c(0x20) = CONST 
    0x1d2e: v1d2e(0x20) = ADD v1d2c(0x20), v1cfb(0x0)
    0x1d31: MSTORE v1d2e(0x20), v1cf9(0xf)
    0x1d32: v1d32(0x20) = CONST 
    0x1d34: v1d34(0x40) = ADD v1d32(0x20), v1d2e(0x20)
    0x1d35: v1d35(0x0) = CONST 
    0x1d37: v1d37 = SHA3 v1d35(0x0), v1d34(0x40)
    0x1d38: v1d38 = SLOAD v1d37
    0x1d3a: v1d3a(0xe82) = CONST 
    0x1d3d: v1d3d_0 = CALLPRIVATE v1d3a(0xe82), v1b2earg0, v1d38, v1cf6(0x1d3e)

    Begin block 0x1d3e
    prev=[0x1cb2], succ=[0x5c4e1]
    =================================
    0x1d3f: v1d3f(0xf) = CONST 
    0x1d41: v1d41(0x0) = CONST 
    0x1d44: v1d44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d59: v1d59 = AND v1d44(0xffffffffffffffffffffffffffffffffffffffff), v1b2earg1
    0x1d5a: v1d5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d6f: v1d6f = AND v1d5a(0xffffffffffffffffffffffffffffffffffffffff), v1d59
    0x1d71: MSTORE v1d41(0x0), v1d6f
    0x1d72: v1d72(0x20) = CONST 
    0x1d74: v1d74(0x20) = ADD v1d72(0x20), v1d41(0x0)
    0x1d77: MSTORE v1d74(0x20), v1d3f(0xf)
    0x1d78: v1d78(0x20) = CONST 
    0x1d7a: v1d7a(0x40) = ADD v1d78(0x20), v1d74(0x20)
    0x1d7b: v1d7b(0x0) = CONST 
    0x1d7d: v1d7d = SHA3 v1d7b(0x0), v1d7a(0x40)
    0x1d80: SSTORE v1d7d, v1d3d_0
    0x1d83: v1d83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d98: v1d98 = AND v1d83(0xffffffffffffffffffffffffffffffffffffffff), v1b2earg1
    0x1d99: v1d99 = CALLER 
    0x1d9a: v1d9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1daf: v1daf = AND v1d9a(0xffffffffffffffffffffffffffffffffffffffff), v1d99
    0x1db0: v1db0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1dd2: v1dd2(0x40) = CONST 
    0x1dd4: v1dd4 = MLOAD v1dd2(0x40)
    0x1dd8: MSTORE v1dd4, v1b2earg0
    0x1dd9: v1dd9(0x20) = CONST 
    0x1ddb: v1ddb = ADD v1dd9(0x20), v1dd4
    0x1ddf: v1ddf(0x40) = CONST 
    0x1de1: v1de1 = MLOAD v1ddf(0x40)
    0x1de4: v1de4 = SUB v1ddb, v1de1
    0x1de6: LOG3 v1de1, v1de4, v1db0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1daf, v1d98
    0x13070: v13070(0x5c4e1) = CONST 
    0x13090: JUMP v13070(0x5c4e1)

    Begin block 0x5c4e1
    prev=[0x1d3e], succ=[0x822cc]
    =================================
    0x6e16a: v6e16a(0x822cc) = CONST 
    0x6e18a: JUMP v6e16a(0x822cc)

    Begin block 0x822cc
    prev=[0x5c4e1], succ=[]
    =================================
    0x822d0: RETURNPRIVATE v1b2earg2

}

function 0x1ded(v1dedarg0) private {
    Begin block 0x1ded
    prev=[], succ=[0x1e44, 0x1e96]
    =================================
    0x1dee: v1dee(0x4) = CONST 
    0x1df0: v1df0(0x0) = CONST 
    0x1df3: v1df3 = SLOAD v1dee(0x4)
    0x1df5: v1df5(0x100) = CONST 
    0x1df8: v1df8(0x1) = EXP v1df5(0x100), v1df0(0x0)
    0x1dfa: v1dfa = DIV v1df3, v1df8(0x1)
    0x1dfb: v1dfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e10: v1e10 = AND v1dfb(0xffffffffffffffffffffffffffffffffffffffff), v1dfa
    0x1e11: v1e11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e26: v1e26 = AND v1e11(0xffffffffffffffffffffffffffffffffffffffff), v1e10
    0x1e27: v1e27 = CALLER 
    0x1e28: v1e28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e3d: v1e3d = AND v1e28(0xffffffffffffffffffffffffffffffffffffffff), v1e27
    0x1e3e: v1e3e = EQ v1e3d, v1e26
    0x1e40: v1e40(0x1e96) = CONST 
    0x1e43: JUMPI v1e40(0x1e96), v1e3e

    Begin block 0x1e44
    prev=[0x1ded], succ=[0x1e96]
    =================================
    0x1e45: v1e45(0x3) = CONST 
    0x1e47: v1e47(0x0) = CONST 
    0x1e4a: v1e4a = SLOAD v1e45(0x3)
    0x1e4c: v1e4c(0x100) = CONST 
    0x1e4f: v1e4f(0x1) = EXP v1e4c(0x100), v1e47(0x0)
    0x1e51: v1e51 = DIV v1e4a, v1e4f(0x1)
    0x1e52: v1e52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e67: v1e67 = AND v1e52(0xffffffffffffffffffffffffffffffffffffffff), v1e51
    0x1e68: v1e68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e7d: v1e7d = AND v1e68(0xffffffffffffffffffffffffffffffffffffffff), v1e67
    0x1e7e: v1e7e = CALLER 
    0x1e7f: v1e7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e94: v1e94 = AND v1e7f(0xffffffffffffffffffffffffffffffffffffffff), v1e7e
    0x1e95: v1e95 = EQ v1e94, v1e7d
    0x14470: v14470(0x1e96) = CONST 
    0x14490: JUMP v14470(0x1e96)

    Begin block 0x1e96
    prev=[0x1ded, 0x1e44], succ=[0x1e9d, 0x1ea1]
    =================================
    0x1e96_0x0: v1e96_0 = PHI v1e3e, v1e95
    0x1e97: v1e97 = ISZERO v1e96_0
    0x1e98: v1e98 = ISZERO v1e97
    0x1e99: v1e99(0x1ea1) = CONST 
    0x1e9c: JUMPI v1e99(0x1ea1), v1e98

    Begin block 0x1e9d
    prev=[0x1e96], succ=[]
    =================================
    0x1e9d: v1e9d(0x0) = CONST 
    0x1ea0: REVERT v1e9d(0x0), v1e9d(0x0)

    Begin block 0x1ea1
    prev=[0x1e96], succ=[0x1eb8, 0x1ed7]
    =================================
    0x1ea2: v1ea2(0x7) = CONST 
    0x1ea4: v1ea4(0x0) = CONST 
    0x1ea7: v1ea7 = SLOAD v1ea2(0x7)
    0x1ea9: v1ea9(0x100) = CONST 
    0x1eac: v1eac(0x1) = EXP v1ea9(0x100), v1ea4(0x0)
    0x1eae: v1eae = DIV v1ea7, v1eac(0x1)
    0x1eaf: v1eaf(0xff) = CONST 
    0x1eb1: v1eb1 = AND v1eaf(0xff), v1eae
    0x1eb2: v1eb2 = ISZERO v1eb1
    0x1eb3: v1eb3 = ISZERO v1eb2
    0x1eb4: v1eb4(0x1ed7) = CONST 
    0x1eb7: JUMPI v1eb4(0x1ed7), v1eb3

    Begin block 0x1eb8
    prev=[0x1ea1], succ=[0x482ea]
    =================================
    0x1eb8: v1eb8(0x1) = CONST 
    0x1eba: v1eba(0x7) = CONST 
    0x1ebc: v1ebc(0x0) = CONST 
    0x1ebe: v1ebe(0x100) = CONST 
    0x1ec1: v1ec1(0x1) = EXP v1ebe(0x100), v1ebc(0x0)
    0x1ec3: v1ec3 = SLOAD v1eba(0x7)
    0x1ec5: v1ec5(0xff) = CONST 
    0x1ec7: v1ec7(0xff) = MUL v1ec5(0xff), v1ec1(0x1)
    0x1ec8: v1ec8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1ec7(0xff)
    0x1ec9: v1ec9 = AND v1ec8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1ec3
    0x1ecc: v1ecc(0x0) = ISZERO v1eb8(0x1)
    0x1ecd: v1ecd(0x1) = ISZERO v1ecc(0x0)
    0x1ece: v1ece(0x1) = MUL v1ecd(0x1), v1ec1(0x1)
    0x1ecf: v1ecf = OR v1ece(0x1), v1ec9
    0x1ed1: SSTORE v1eba(0x7), v1ecf
    0x1ed3: v1ed3(0x482ea) = CONST 
    0x1ed6: JUMP v1ed3(0x482ea)

    Begin block 0x482ea
    prev=[0x1eb8], succ=[]
    =================================
    0x482eb: RETURNPRIVATE v1dedarg0

    Begin block 0x1ed7
    prev=[0x1ea1], succ=[0x5c42d]
    =================================
    0x1ed8: v1ed8(0x0) = CONST 
    0x1eda: v1eda(0x7) = CONST 
    0x1edc: v1edc(0x0) = CONST 
    0x1ede: v1ede(0x100) = CONST 
    0x1ee1: v1ee1(0x1) = EXP v1ede(0x100), v1edc(0x0)
    0x1ee3: v1ee3 = SLOAD v1eda(0x7)
    0x1ee5: v1ee5(0xff) = CONST 
    0x1ee7: v1ee7(0xff) = MUL v1ee5(0xff), v1ee1(0x1)
    0x1ee8: v1ee8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1ee7(0xff)
    0x1ee9: v1ee9 = AND v1ee8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1ee3
    0x1eec: v1eec(0x1) = ISZERO v1ed8(0x0)
    0x1eed: v1eed(0x0) = ISZERO v1eec(0x1)
    0x1eee: v1eee(0x0) = MUL v1eed(0x0), v1ee1(0x1)
    0x1eef: v1eef = OR v1eee(0x0), v1ee9
    0x1ef1: SSTORE v1eda(0x7), v1eef
    0x14e70: v14e70(0x5c42d) = CONST 
    0x14e90: JUMP v14e70(0x5c42d)

    Begin block 0x5c42d
    prev=[0x1ed7], succ=[]
    =================================
    0x5c42e: RETURNPRIVATE v1dedarg0

}

function fallback()() public {
    Begin block 0x1e3
    prev=[], succ=[0x1ef, 0x200]
    =================================
    0x1e4: v1e4(0x0) = CONST 
    0x1e7: v1e7 = CALLVALUE 
    0x1e8: v1e8 = GT v1e7, v1e4(0x0)
    0x1ea: v1ea = ISZERO v1e8
    0x1eb: v1eb(0x200) = CONST 
    0x1ee: JUMPI v1eb(0x200), v1ea

    Begin block 0x1ef
    prev=[0x1e3], succ=[0x200]
    =================================
    0x1f0: v1f0(0x7) = CONST 
    0x1f2: v1f2(0x1) = CONST 
    0x1f5: v1f5 = SLOAD v1f0(0x7)
    0x1f7: v1f7(0x100) = CONST 
    0x1fa: v1fa(0x100) = EXP v1f7(0x100), v1f2(0x1)
    0x1fc: v1fc = DIV v1f5, v1fa(0x100)
    0x1fd: v1fd(0xff) = CONST 
    0x1ff: v1ff = AND v1fd(0xff), v1fc
    0x5470: v5470(0x200) = CONST 
    0x5490: JUMP v5470(0x200)

    Begin block 0x200
    prev=[0x1e3, 0x1ef], succ=[0x207, 0x20b]
    =================================
    0x200_0x0: v200_0 = PHI v1e8, v1ff
    0x201: v201 = ISZERO v200_0
    0x202: v202 = ISZERO v201
    0x203: v203(0x20b) = CONST 
    0x206: JUMPI v203(0x20b), v202

    Begin block 0x207
    prev=[0x200], succ=[]
    =================================
    0x207: v207(0x0) = CONST 
    0x20a: REVERT v207(0x0), v207(0x0)

    Begin block 0x20b
    prev=[0x200], succ=[0xe15]
    =================================
    0x20c: v20c(0x228) = CONST 
    0x20f: v20f(0x220) = CONST 
    0x212: v212 = CALLVALUE 
    0x213: v213(0xde0b6b3a7640000) = CONST 
    0x21c: v21c(0xe15) = CONST 
    0x21f: JUMP v21c(0xe15)

    Begin block 0xe15
    prev=[0x20b], succ=[0xe22, 0xe23]
    =================================
    0xe16: ve16(0x0) = CONST 
    0xe1c: ve1c = ISZERO v213(0xde0b6b3a7640000)
    0xe1d: ve1d = ISZERO ve1c
    0xe1e: ve1e(0xe23) = CONST 
    0xe21: JUMPI ve1e(0xe23), ve1d

    Begin block 0xe22
    prev=[0xe15], succ=[]
    =================================
    0xe22: THROW 

    Begin block 0xe23
    prev=[0xe15], succ=[0x220]
    =================================
    0xe24: ve24 = DIV v212, v213(0xde0b6b3a7640000)
    0xe2f: JUMP v20f(0x220)

    Begin block 0x220
    prev=[0xe23], succ=[0x228]
    =================================
    0x221: v221(0x6) = CONST 
    0x223: v223 = SLOAD v221(0x6)
    0x224: v224(0xe30) = CONST 
    0x227: v227_0 = CALLPRIVATE v224(0xe30), v223, ve24, v20c(0x228)

    Begin block 0x228
    prev=[0x220], succ=[0x237, 0x23b]
    =================================
    0x22c: v22c(0xc) = CONST 
    0x22e: v22e = SLOAD v22c(0xc)
    0x22f: v22f = LT v22e, v227_0
    0x230: v230 = ISZERO v22f
    0x231: v231 = ISZERO v230
    0x232: v232 = ISZERO v231
    0x233: v233(0x23b) = CONST 
    0x236: JUMPI v233(0x23b), v232

    Begin block 0x237
    prev=[0x228], succ=[]
    =================================
    0x237: v237(0x0) = CONST 
    0x23a: REVERT v237(0x0), v237(0x0)

    Begin block 0x23b
    prev=[0x228], succ=[0x247]
    =================================
    0x23c: v23c(0x247) = CONST 
    0x23f: v23f(0xc) = CONST 
    0x241: v241 = SLOAD v23f(0xc)
    0x243: v243(0xe66) = CONST 
    0x246: v246_0 = CALLPRIVATE v243(0xe66), v227_0, v241, v23c(0x247)

    Begin block 0x247
    prev=[0x23b], succ=[0x296]
    =================================
    0x248: v248(0xc) = CONST 
    0x24c: SSTORE v248(0xc), v246_0
    0x24e: v24e(0x296) = CONST 
    0x251: v251(0xf) = CONST 
    0x253: v253(0x0) = CONST 
    0x255: v255 = CALLER 
    0x256: v256(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26b: v26b = AND v256(0xffffffffffffffffffffffffffffffffffffffff), v255
    0x26c: v26c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x281: v281 = AND v26c(0xffffffffffffffffffffffffffffffffffffffff), v26b
    0x283: MSTORE v253(0x0), v281
    0x284: v284(0x20) = CONST 
    0x286: v286(0x20) = ADD v284(0x20), v253(0x0)
    0x289: MSTORE v286(0x20), v251(0xf)
    0x28a: v28a(0x20) = CONST 
    0x28c: v28c(0x40) = ADD v28a(0x20), v286(0x20)
    0x28d: v28d(0x0) = CONST 
    0x28f: v28f = SHA3 v28d(0x0), v28c(0x40)
    0x290: v290 = SLOAD v28f
    0x292: v292(0xe82) = CONST 
    0x295: v295_0 = CALLPRIVATE v292(0xe82), v227_0, v290, v24e(0x296)

    Begin block 0x296
    prev=[0x247], succ=[0x2e5]
    =================================
    0x297: v297(0xf) = CONST 
    0x299: v299(0x0) = CONST 
    0x29b: v29b = CALLER 
    0x29c: v29c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b1: v2b1 = AND v29c(0xffffffffffffffffffffffffffffffffffffffff), v29b
    0x2b2: v2b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c7: v2c7 = AND v2b2(0xffffffffffffffffffffffffffffffffffffffff), v2b1
    0x2c9: MSTORE v299(0x0), v2c7
    0x2ca: v2ca(0x20) = CONST 
    0x2cc: v2cc(0x20) = ADD v2ca(0x20), v299(0x0)
    0x2cf: MSTORE v2cc(0x20), v297(0xf)
    0x2d0: v2d0(0x20) = CONST 
    0x2d2: v2d2(0x40) = ADD v2d0(0x20), v2cc(0x20)
    0x2d3: v2d3(0x0) = CONST 
    0x2d5: v2d5 = SHA3 v2d3(0x0), v2d2(0x40)
    0x2d8: SSTORE v2d5, v295_0
    0x2da: v2da(0x2e5) = CONST 
    0x2dd: v2dd(0xd) = CONST 
    0x2df: v2df = SLOAD v2dd(0xd)
    0x2e1: v2e1(0xe82) = CONST 
    0x2e4: v2e4_0 = CALLPRIVATE v2e1(0xe82), v227_0, v2df, v2da(0x2e5)

    Begin block 0x2e5
    prev=[0x296], succ=[0x35c]
    =================================
    0x2e6: v2e6(0xd) = CONST 
    0x2ea: SSTORE v2e6(0xd), v2e4_0
    0x2ec: v2ec = CALLER 
    0x2ed: v2ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x302: v302 = AND v2ed(0xffffffffffffffffffffffffffffffffffffffff), v2ec
    0x303: v303 = ADDRESS 
    0x304: v304(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x319: v319 = AND v304(0xffffffffffffffffffffffffffffffffffffffff), v303
    0x31a: v31a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x33c: v33c(0x40) = CONST 
    0x33e: v33e = MLOAD v33c(0x40)
    0x342: MSTORE v33e, v227_0
    0x343: v343(0x20) = CONST 
    0x345: v345 = ADD v343(0x20), v33e
    0x349: v349(0x40) = CONST 
    0x34b: v34b = MLOAD v349(0x40)
    0x34e: v34e = SUB v345, v34b
    0x350: LOG3 v34b, v34e, v31a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v319, v302
    0x351: v351(0x35c) = CONST 
    0x354: v354(0x9) = CONST 
    0x356: v356 = SLOAD v354(0x9)
    0x357: v357 = CALLVALUE 
    0x358: v358(0xe82) = CONST 
    0x35b: v35b_0 = CALLPRIVATE v358(0xe82), v357, v356, v351(0x35c)

    Begin block 0x35c
    prev=[0x2e5], succ=[0x378, 0x3f1]
    =================================
    0x35d: v35d(0x9) = CONST 
    0x361: SSTORE v35d(0x9), v35b_0
    0x363: v363(0x7) = CONST 
    0x365: v365(0x2) = CONST 
    0x368: v368 = SLOAD v363(0x7)
    0x36a: v36a(0x100) = CONST 
    0x36d: v36d(0x10000) = EXP v36a(0x100), v365(0x2)
    0x36f: v36f = DIV v368, v36d(0x10000)
    0x370: v370(0xff) = CONST 
    0x372: v372 = AND v370(0xff), v36f
    0x373: v373 = ISZERO v372
    0x374: v374(0x3f1) = CONST 
    0x377: JUMPI v374(0x3f1), v373

    Begin block 0x378
    prev=[0x35c], succ=[0x38e, 0x3b7]
    =================================
    0x378: v378(0x7) = CONST 
    0x37a: v37a(0x3) = CONST 
    0x37d: v37d = SLOAD v378(0x7)
    0x37f: v37f(0x100) = CONST 
    0x382: v382(0x1000000) = EXP v37f(0x100), v37a(0x3)
    0x384: v384 = DIV v37d, v382(0x1000000)
    0x385: v385(0xff) = CONST 
    0x387: v387 = AND v385(0xff), v384
    0x388: v388 = ISZERO v387
    0x389: v389 = ISZERO v388
    0x38a: v38a(0x3b7) = CONST 
    0x38d: JUMPI v38a(0x3b7), v389

    Begin block 0x38e
    prev=[0x378], succ=[0x39b, 0x3b6]
    =================================
    0x38e: v38e(0xa) = CONST 
    0x390: v390 = SLOAD v38e(0xa)
    0x391: v391(0x9) = CONST 
    0x393: v393 = SLOAD v391(0x9)
    0x394: v394 = LT v393, v390
    0x395: v395 = ISZERO v394
    0x396: v396 = ISZERO v395
    0x397: v397(0x3b6) = CONST 
    0x39a: JUMPI v397(0x3b6), v396

    Begin block 0x39b
    prev=[0x38e], succ=[0x3b6]
    =================================
    0x39b: v39b(0x1) = CONST 
    0x39d: v39d(0x7) = CONST 
    0x39f: v39f(0x3) = CONST 
    0x3a1: v3a1(0x100) = CONST 
    0x3a4: v3a4(0x1000000) = EXP v3a1(0x100), v39f(0x3)
    0x3a6: v3a6 = SLOAD v39d(0x7)
    0x3a8: v3a8(0xff) = CONST 
    0x3aa: v3aa(0xff000000) = MUL v3a8(0xff), v3a4(0x1000000)
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff) = NOT v3aa(0xff000000)
    0x3ac: v3ac = AND v3ab(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff), v3a6
    0x3af: v3af(0x0) = ISZERO v39b(0x1)
    0x3b0: v3b0(0x1) = ISZERO v3af(0x0)
    0x3b1: v3b1(0x1000000) = MUL v3b0(0x1), v3a4(0x1000000)
    0x3b2: v3b2 = OR v3b1(0x1000000), v3ac
    0x3b4: SSTORE v39d(0x7), v3b2
    0x5e70: v5e70(0x3b6) = CONST 
    0x5e90: JUMP v5e70(0x3b6)

    Begin block 0x3b6
    prev=[0x38e, 0x39b], succ=[0x3b7]
    =================================
    0x6870: v6870(0x3b7) = CONST 
    0x6890: JUMP v6870(0x3b7)

    Begin block 0x3b7
    prev=[0x378, 0x3b6], succ=[0x3cd, 0x3f0]
    =================================
    0x3b8: v3b8(0x7) = CONST 
    0x3ba: v3ba(0x3) = CONST 
    0x3bd: v3bd = SLOAD v3b8(0x7)
    0x3bf: v3bf(0x100) = CONST 
    0x3c2: v3c2(0x1000000) = EXP v3bf(0x100), v3ba(0x3)
    0x3c4: v3c4 = DIV v3bd, v3c2(0x1000000)
    0x3c5: v3c5(0xff) = CONST 
    0x3c7: v3c7 = AND v3c5(0xff), v3c4
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9(0x3f0) = CONST 
    0x3cc: JUMPI v3c9(0x3f0), v3c8

    Begin block 0x3cd
    prev=[0x3b7], succ=[0x3e2, 0x3e3]
    =================================
    0x3cd: v3cd(0x3e9) = CONST 
    0x3d0: v3d0(0xb) = CONST 
    0x3d2: v3d2 = SLOAD v3d0(0xb)
    0x3d3: v3d3(0x2710) = CONST 
    0x3d6: v3d6(0x8) = CONST 
    0x3d8: v3d8 = SLOAD v3d6(0x8)
    0x3d9: v3d9 = CALLVALUE 
    0x3da: v3da = MUL v3d9, v3d8
    0x3dc: v3dc(0x0) = ISZERO v3d3(0x2710)
    0x3dd: v3dd(0x1) = ISZERO v3dc(0x0)
    0x3de: v3de(0x3e3) = CONST 
    0x3e1: JUMPI v3de(0x3e3), v3dd(0x1)

    Begin block 0x3e2
    prev=[0x3cd], succ=[]
    =================================
    0x3e2: THROW 

    Begin block 0x3e3
    prev=[0x3cd], succ=[0xe820x1e3]
    =================================
    0x3e4: v3e4 = DIV v3da, v3d3(0x2710)
    0x3e5: v3e5(0xe82) = CONST 
    0x3e8: JUMP v3e5(0xe82)

    Begin block 0xe820x1e3
    prev=[0x3e3], succ=[0xe950x1e3, 0xe990x1e3]
    =================================
    0xe830x1e3: v1e3e83(0x0) = CONST 
    0xe880x1e3: v1e3e88 = ADD v3d2, v3e4
    0xe8d0x1e3: v1e3e8d = LT v1e3e88, v3d2
    0xe8e0x1e3: v1e3e8e = ISZERO v1e3e8d
    0xe8f0x1e3: v1e3e8f = ISZERO v1e3e8e
    0xe900x1e3: v1e3e90 = ISZERO v1e3e8f
    0xe910x1e3: v1e3e91(0xe99) = CONST 
    0xe940x1e3: JUMPI v1e3e91(0xe99), v1e3e90

    Begin block 0xe950x1e3
    prev=[0xe820x1e3], succ=[]
    =================================
    0xe950x1e3: v1e3e95(0x0) = CONST 
    0xe980x1e3: REVERT v1e3e95(0x0), v1e3e95(0x0)

    Begin block 0xe990x1e3
    prev=[0xe820x1e3], succ=[0x3e9]
    =================================
    0xea20x1e3: JUMP v3cd(0x3e9)

    Begin block 0x3e9
    prev=[0xe990x1e3], succ=[0x3f0]
    =================================
    0x3ea: v3ea(0xb) = CONST 
    0x3ee: SSTORE v3ea(0xb), v1e3e88
    0x7270: v7270(0x3f0) = CONST 
    0x7290: JUMP v7270(0x3f0)

    Begin block 0x3f0
    prev=[0x3b7, 0x3e9], succ=[0x3f1]
    =================================
    0x7c70: v7c70(0x3f1) = CONST 
    0x7c90: JUMP v7c70(0x3f1)

    Begin block 0x3f1
    prev=[0x35c, 0x3f0], succ=[]
    =================================
    0x3f3: STOP 

}

function 0x1f1b(v1f1barg0, v1f1barg1, v1f1barg2, v1f1barg3) private {
    Begin block 0x1f1b
    prev=[], succ=[0x1f67, 0x1f6b]
    =================================
    0x1f1c: v1f1c(0x0) = CONST 
    0x1f1f: v1f1f(0xf) = CONST 
    0x1f21: v1f21(0x0) = CONST 
    0x1f23: v1f23 = CALLER 
    0x1f24: v1f24(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f39: v1f39 = AND v1f24(0xffffffffffffffffffffffffffffffffffffffff), v1f23
    0x1f3a: v1f3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f4f: v1f4f = AND v1f3a(0xffffffffffffffffffffffffffffffffffffffff), v1f39
    0x1f51: MSTORE v1f21(0x0), v1f4f
    0x1f52: v1f52(0x20) = CONST 
    0x1f54: v1f54(0x20) = ADD v1f52(0x20), v1f21(0x0)
    0x1f57: MSTORE v1f54(0x20), v1f1f(0xf)
    0x1f58: v1f58(0x20) = CONST 
    0x1f5a: v1f5a(0x40) = ADD v1f58(0x20), v1f54(0x20)
    0x1f5b: v1f5b(0x0) = CONST 
    0x1f5d: v1f5d = SHA3 v1f5b(0x0), v1f5a(0x40)
    0x1f5e: v1f5e = SLOAD v1f5d
    0x1f5f: v1f5f = LT v1f5e, v1f1barg1
    0x1f60: v1f60 = ISZERO v1f5f
    0x1f61: v1f61 = ISZERO v1f60
    0x1f62: v1f62 = ISZERO v1f61
    0x1f63: v1f63(0x1f6b) = CONST 
    0x1f66: JUMPI v1f63(0x1f6b), v1f62

    Begin block 0x1f67
    prev=[0x1f1b], succ=[]
    =================================
    0x1f67: v1f67(0x0) = CONST 
    0x1f6a: REVERT v1f67(0x0), v1f67(0x0)

    Begin block 0x1f6b
    prev=[0x1f1b], succ=[0x1fa0, 0x2070]
    =================================
    0x1f6c: v1f6c = ADDRESS 
    0x1f6d: v1f6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f82: v1f82 = AND v1f6d(0xffffffffffffffffffffffffffffffffffffffff), v1f6c
    0x1f84: v1f84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f99: v1f99 = AND v1f84(0xffffffffffffffffffffffffffffffffffffffff), v1f1barg2
    0x1f9a: v1f9a = EQ v1f99, v1f82
    0x1f9b: v1f9b = ISZERO v1f9a
    0x1f9c: v1f9c(0x2070) = CONST 
    0x1f9f: JUMPI v1f9c(0x2070), v1f9b

    Begin block 0x1fa0
    prev=[0x1f6b], succ=[0x1fab]
    =================================
    0x1fa0: v1fa0(0x1fab) = CONST 
    0x1fa3: v1fa3(0xc) = CONST 
    0x1fa5: v1fa5 = SLOAD v1fa3(0xc)
    0x1fa7: v1fa7(0xe82) = CONST 
    0x1faa: v1faa_0 = CALLPRIVATE v1fa7(0xe82), v1f1barg1, v1fa5, v1fa0(0x1fab)

    Begin block 0x1fab
    prev=[0x1fa0], succ=[0x1fbd]
    =================================
    0x1fac: v1fac(0xc) = CONST 
    0x1fb0: SSTORE v1fac(0xc), v1faa_0
    0x1fb2: v1fb2(0x1fc3) = CONST 
    0x1fb5: v1fb5(0x1fbd) = CONST 
    0x1fb8: v1fb8 = CALLER 
    0x1fb9: v1fb9(0x1734) = CONST 
    0x1fbc: v1fbc_0 = CALLPRIVATE v1fb9(0x1734), v1fb8, v1fb5(0x1fbd)

    Begin block 0x1fbd
    prev=[0x1fab], succ=[0x1fc3]
    =================================
    0x1fbf: v1fbf(0xe66) = CONST 
    0x1fc2: v1fc2_0 = CALLPRIVATE v1fbf(0xe66), v1f1barg1, v1fbc_0, v1fb2(0x1fc3)

    Begin block 0x1fc3
    prev=[0x1fbd], succ=[0x4830b]
    =================================
    0x1fc4: v1fc4(0xf) = CONST 
    0x1fc6: v1fc6(0x0) = CONST 
    0x1fc8: v1fc8 = CALLER 
    0x1fc9: v1fc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fde: v1fde = AND v1fc9(0xffffffffffffffffffffffffffffffffffffffff), v1fc8
    0x1fdf: v1fdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ff4: v1ff4 = AND v1fdf(0xffffffffffffffffffffffffffffffffffffffff), v1fde
    0x1ff6: MSTORE v1fc6(0x0), v1ff4
    0x1ff7: v1ff7(0x20) = CONST 
    0x1ff9: v1ff9(0x20) = ADD v1ff7(0x20), v1fc6(0x0)
    0x1ffc: MSTORE v1ff9(0x20), v1fc4(0xf)
    0x1ffd: v1ffd(0x20) = CONST 
    0x1fff: v1fff(0x40) = ADD v1ffd(0x20), v1ff9(0x20)
    0x2000: v2000(0x0) = CONST 
    0x2002: v2002 = SHA3 v2000(0x0), v1fff(0x40)
    0x2005: SSTORE v2002, v1fc2_0
    0x2008: v2008(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x201d: v201d = AND v2008(0xffffffffffffffffffffffffffffffffffffffff), v1f1barg2
    0x201e: v201e = CALLER 
    0x201f: v201f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2034: v2034 = AND v201f(0xffffffffffffffffffffffffffffffffffffffff), v201e
    0x2035: v2035(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2057: v2057(0x40) = CONST 
    0x2059: v2059 = MLOAD v2057(0x40)
    0x205d: MSTORE v2059, v1f1barg1
    0x205e: v205e(0x20) = CONST 
    0x2060: v2060 = ADD v205e(0x20), v2059
    0x2064: v2064(0x40) = CONST 
    0x2066: v2066 = MLOAD v2064(0x40)
    0x2069: v2069 = SUB v2060, v2066
    0x206b: LOG3 v2066, v2069, v2035(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2034, v201d
    0x206c: v206c(0x4830b) = CONST 
    0x206f: JUMP v206c(0x4830b)

    Begin block 0x4830b
    prev=[0x1fc3], succ=[]
    =================================
    0x48310: RETURNPRIVATE v1f1barg3

    Begin block 0x2070
    prev=[0x1f6b], succ=[0x207f, 0x208d]
    =================================
    0x2072: v2072 = EXTCODESIZE v1f1barg2
    0x2075: v2075(0x0) = CONST 
    0x2078: v2078 = EQ v2072, v2075(0x0)
    0x2079: v2079 = ISZERO v2078
    0x207a: v207a = ISZERO v2079
    0x207b: v207b(0x208d) = CONST 
    0x207e: JUMPI v207b(0x208d), v207a

    Begin block 0x207f
    prev=[0x2070], succ=[0x2088]
    =================================
    0x207f: v207f(0x2088) = CONST 
    0x2084: v2084(0x272a) = CONST 
    0x2087: CALLPRIVATE v2084(0x272a), v1f1barg1, v1f1barg2, v207f(0x2088)

    Begin block 0x2088
    prev=[0x207f], succ=[0x48330]
    =================================
    0x2089: v2089(0x48330) = CONST 
    0x208c: JUMP v2089(0x48330)

    Begin block 0x48330
    prev=[0x2088], succ=[0x82339]
    =================================
    0x5c3cc: v5c3cc(0x82339) = CONST 
    0x5c3ec: JUMP v5c3cc(0x82339)

    Begin block 0x82339
    prev=[0x48330], succ=[]
    =================================
    0x8233e: RETURNPRIVATE v1f1barg3

    Begin block 0x208d
    prev=[0x2070], succ=[0x2099]
    =================================
    0x208e: v208e(0x209f) = CONST 
    0x2091: v2091(0x2099) = CONST 
    0x2094: v2094 = CALLER 
    0x2095: v2095(0x1734) = CONST 
    0x2098: v2098_0 = CALLPRIVATE v2095(0x1734), v2094, v2091(0x2099)

    Begin block 0x2099
    prev=[0x208d], succ=[0x209f]
    =================================
    0x209b: v209b(0xe66) = CONST 
    0x209e: v209e_0 = CALLPRIVATE v209b(0xe66), v1f1barg1, v2098_0, v208e(0x209f)

    Begin block 0x209f
    prev=[0x2099], succ=[0x212b]
    =================================
    0x20a0: v20a0(0xf) = CONST 
    0x20a2: v20a2(0x0) = CONST 
    0x20a4: v20a4 = CALLER 
    0x20a5: v20a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20ba: v20ba = AND v20a5(0xffffffffffffffffffffffffffffffffffffffff), v20a4
    0x20bb: v20bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20d0: v20d0 = AND v20bb(0xffffffffffffffffffffffffffffffffffffffff), v20ba
    0x20d2: MSTORE v20a2(0x0), v20d0
    0x20d3: v20d3(0x20) = CONST 
    0x20d5: v20d5(0x20) = ADD v20d3(0x20), v20a2(0x0)
    0x20d8: MSTORE v20d5(0x20), v20a0(0xf)
    0x20d9: v20d9(0x20) = CONST 
    0x20db: v20db(0x40) = ADD v20d9(0x20), v20d5(0x20)
    0x20dc: v20dc(0x0) = CONST 
    0x20de: v20de = SHA3 v20dc(0x0), v20db(0x40)
    0x20e1: SSTORE v20de, v209e_0
    0x20e3: v20e3(0x212b) = CONST 
    0x20e6: v20e6(0xf) = CONST 
    0x20e8: v20e8(0x0) = CONST 
    0x20eb: v20eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2100: v2100 = AND v20eb(0xffffffffffffffffffffffffffffffffffffffff), v1f1barg2
    0x2101: v2101(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2116: v2116 = AND v2101(0xffffffffffffffffffffffffffffffffffffffff), v2100
    0x2118: MSTORE v20e8(0x0), v2116
    0x2119: v2119(0x20) = CONST 
    0x211b: v211b(0x20) = ADD v2119(0x20), v20e8(0x0)
    0x211e: MSTORE v211b(0x20), v20e6(0xf)
    0x211f: v211f(0x20) = CONST 
    0x2121: v2121(0x40) = ADD v211f(0x20), v211b(0x20)
    0x2122: v2122(0x0) = CONST 
    0x2124: v2124 = SHA3 v2122(0x0), v2121(0x40)
    0x2125: v2125 = SLOAD v2124
    0x2127: v2127(0xe82) = CONST 
    0x212a: v212a_0 = CALLPRIVATE v2127(0xe82), v1f1barg1, v2125, v20e3(0x212b)

    Begin block 0x212b
    prev=[0x209f], succ=[0x6e1aa]
    =================================
    0x212c: v212c(0xf) = CONST 
    0x212e: v212e(0x0) = CONST 
    0x2131: v2131(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2146: v2146 = AND v2131(0xffffffffffffffffffffffffffffffffffffffff), v1f1barg2
    0x2147: v2147(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x215c: v215c = AND v2147(0xffffffffffffffffffffffffffffffffffffffff), v2146
    0x215e: MSTORE v212e(0x0), v215c
    0x215f: v215f(0x20) = CONST 
    0x2161: v2161(0x20) = ADD v215f(0x20), v212e(0x0)
    0x2164: MSTORE v2161(0x20), v212c(0xf)
    0x2165: v2165(0x20) = CONST 
    0x2167: v2167(0x40) = ADD v2165(0x20), v2161(0x20)
    0x2168: v2168(0x0) = CONST 
    0x216a: v216a = SHA3 v2168(0x0), v2167(0x40)
    0x216d: SSTORE v216a, v212a_0
    0x2170: v2170(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2185: v2185 = AND v2170(0xffffffffffffffffffffffffffffffffffffffff), v1f1barg2
    0x2186: v2186 = CALLER 
    0x2187: v2187(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x219c: v219c = AND v2187(0xffffffffffffffffffffffffffffffffffffffff), v2186
    0x219d: v219d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x21bf: v21bf(0x40) = CONST 
    0x21c1: v21c1 = MLOAD v21bf(0x40)
    0x21c5: MSTORE v21c1, v1f1barg1
    0x21c6: v21c6(0x20) = CONST 
    0x21c8: v21c8 = ADD v21c6(0x20), v21c1
    0x21cc: v21cc(0x40) = CONST 
    0x21ce: v21ce = MLOAD v21cc(0x40)
    0x21d1: v21d1 = SUB v21c8, v21ce
    0x21d3: LOG3 v21ce, v21d1, v219d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v219c, v2185
    0x15870: v15870(0x6e1aa) = CONST 
    0x15890: JUMP v15870(0x6e1aa)

    Begin block 0x6e1aa
    prev=[0x212b], succ=[0x822f0]
    =================================
    0x82246: v82246(0x822f0) = CONST 
    0x82266: JUMP v82246(0x822f0)

    Begin block 0x822f0
    prev=[0x6e1aa], succ=[]
    =================================
    0x822f5: RETURNPRIVATE v1f1barg3

}

function 0x2224(v2224arg0) private {
    Begin block 0x2224
    prev=[], succ=[0x227b, 0x22cd]
    =================================
    0x2225: v2225(0x4) = CONST 
    0x2227: v2227(0x0) = CONST 
    0x222a: v222a = SLOAD v2225(0x4)
    0x222c: v222c(0x100) = CONST 
    0x222f: v222f(0x1) = EXP v222c(0x100), v2227(0x0)
    0x2231: v2231 = DIV v222a, v222f(0x1)
    0x2232: v2232(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2247: v2247 = AND v2232(0xffffffffffffffffffffffffffffffffffffffff), v2231
    0x2248: v2248(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x225d: v225d = AND v2248(0xffffffffffffffffffffffffffffffffffffffff), v2247
    0x225e: v225e = CALLER 
    0x225f: v225f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2274: v2274 = AND v225f(0xffffffffffffffffffffffffffffffffffffffff), v225e
    0x2275: v2275 = EQ v2274, v225d
    0x2277: v2277(0x22cd) = CONST 
    0x227a: JUMPI v2277(0x22cd), v2275

    Begin block 0x227b
    prev=[0x2224], succ=[0x22cd]
    =================================
    0x227c: v227c(0x3) = CONST 
    0x227e: v227e(0x0) = CONST 
    0x2281: v2281 = SLOAD v227c(0x3)
    0x2283: v2283(0x100) = CONST 
    0x2286: v2286(0x1) = EXP v2283(0x100), v227e(0x0)
    0x2288: v2288 = DIV v2281, v2286(0x1)
    0x2289: v2289(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x229e: v229e = AND v2289(0xffffffffffffffffffffffffffffffffffffffff), v2288
    0x229f: v229f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b4: v22b4 = AND v229f(0xffffffffffffffffffffffffffffffffffffffff), v229e
    0x22b5: v22b5 = CALLER 
    0x22b6: v22b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22cb: v22cb = AND v22b6(0xffffffffffffffffffffffffffffffffffffffff), v22b5
    0x22cc: v22cc = EQ v22cb, v22b4
    0x16c70: v16c70(0x22cd) = CONST 
    0x16c90: JUMP v16c70(0x22cd)

    Begin block 0x22cd
    prev=[0x2224, 0x227b], succ=[0x22d4, 0x22d8]
    =================================
    0x22cd_0x0: v22cd_0 = PHI v2275, v22cc
    0x22ce: v22ce = ISZERO v22cd_0
    0x22cf: v22cf = ISZERO v22ce
    0x22d0: v22d0(0x22d8) = CONST 
    0x22d3: JUMPI v22d0(0x22d8), v22cf

    Begin block 0x22d4
    prev=[0x22cd], succ=[]
    =================================
    0x22d4: v22d4(0x0) = CONST 
    0x22d7: REVERT v22d4(0x0), v22d4(0x0)

    Begin block 0x22d8
    prev=[0x22cd], succ=[0x22ee, 0x230d]
    =================================
    0x22d9: v22d9(0x7) = CONST 
    0x22db: v22db(0x3) = CONST 
    0x22de: v22de = SLOAD v22d9(0x7)
    0x22e0: v22e0(0x100) = CONST 
    0x22e3: v22e3(0x1000000) = EXP v22e0(0x100), v22db(0x3)
    0x22e5: v22e5 = DIV v22de, v22e3(0x1000000)
    0x22e6: v22e6(0xff) = CONST 
    0x22e8: v22e8 = AND v22e6(0xff), v22e5
    0x22e9: v22e9 = ISZERO v22e8
    0x22ea: v22ea(0x230d) = CONST 
    0x22ed: JUMPI v22ea(0x230d), v22e9

    Begin block 0x22ee
    prev=[0x22d8], succ=[0x5c40c]
    =================================
    0x22ee: v22ee(0x0) = CONST 
    0x22f0: v22f0(0x7) = CONST 
    0x22f2: v22f2(0x3) = CONST 
    0x22f4: v22f4(0x100) = CONST 
    0x22f7: v22f7(0x1000000) = EXP v22f4(0x100), v22f2(0x3)
    0x22f9: v22f9 = SLOAD v22f0(0x7)
    0x22fb: v22fb(0xff) = CONST 
    0x22fd: v22fd(0xff000000) = MUL v22fb(0xff), v22f7(0x1000000)
    0x22fe: v22fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff) = NOT v22fd(0xff000000)
    0x22ff: v22ff = AND v22fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff), v22f9
    0x2302: v2302(0x1) = ISZERO v22ee(0x0)
    0x2303: v2303(0x0) = ISZERO v2302(0x1)
    0x2304: v2304(0x0) = MUL v2303(0x0), v22f7(0x1000000)
    0x2305: v2305 = OR v2304(0x0), v22ff
    0x2307: SSTORE v22f0(0x7), v2305
    0x2309: v2309(0x5c40c) = CONST 
    0x230c: JUMP v2309(0x5c40c)

    Begin block 0x5c40c
    prev=[0x22ee], succ=[]
    =================================
    0x5c40d: RETURNPRIVATE v2224arg0

    Begin block 0x230d
    prev=[0x22d8], succ=[0x822ab]
    =================================
    0x230e: v230e(0x1) = CONST 
    0x2310: v2310(0x7) = CONST 
    0x2312: v2312(0x3) = CONST 
    0x2314: v2314(0x100) = CONST 
    0x2317: v2317(0x1000000) = EXP v2314(0x100), v2312(0x3)
    0x2319: v2319 = SLOAD v2310(0x7)
    0x231b: v231b(0xff) = CONST 
    0x231d: v231d(0xff000000) = MUL v231b(0xff), v2317(0x1000000)
    0x231e: v231e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff) = NOT v231d(0xff000000)
    0x231f: v231f = AND v231e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffffff), v2319
    0x2322: v2322(0x0) = ISZERO v230e(0x1)
    0x2323: v2323(0x1) = ISZERO v2322(0x0)
    0x2324: v2324(0x1000000) = MUL v2323(0x1), v2317(0x1000000)
    0x2325: v2325 = OR v2324(0x1000000), v231f
    0x2327: SSTORE v2310(0x7), v2325
    0x17670: v17670(0x822ab) = CONST 
    0x17690: JUMP v17670(0x822ab)

    Begin block 0x822ab
    prev=[0x230d], succ=[]
    =================================
    0x822ac: RETURNPRIVATE v2224arg0

}

function 0x232b(v232barg0, v232barg1, v232barg2) private {
    Begin block 0x232b
    prev=[], succ=[0x2385, 0x2389]
    =================================
    0x232c: v232c(0x0) = CONST 
    0x232e: v232e(0x3) = CONST 
    0x2330: v2330(0x0) = CONST 
    0x2333: v2333 = SLOAD v232e(0x3)
    0x2335: v2335(0x100) = CONST 
    0x2338: v2338(0x1) = EXP v2335(0x100), v2330(0x0)
    0x233a: v233a = DIV v2333, v2338(0x1)
    0x233b: v233b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2350: v2350 = AND v233b(0xffffffffffffffffffffffffffffffffffffffff), v233a
    0x2351: v2351(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2366: v2366 = AND v2351(0xffffffffffffffffffffffffffffffffffffffff), v2350
    0x2367: v2367 = CALLER 
    0x2368: v2368(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x237d: v237d = AND v2368(0xffffffffffffffffffffffffffffffffffffffff), v2367
    0x237e: v237e = EQ v237d, v2366
    0x237f: v237f = ISZERO v237e
    0x2380: v2380 = ISZERO v237f
    0x2381: v2381(0x2389) = CONST 
    0x2384: JUMPI v2381(0x2389), v2380

    Begin block 0x2385
    prev=[0x232b], succ=[]
    =================================
    0x2385: v2385(0x0) = CONST 
    0x2388: REVERT v2385(0x0), v2385(0x0)

    Begin block 0x2389
    prev=[0x232b], succ=[0x239b]
    =================================
    0x238a: v238a(0x239b) = CONST 
    0x238e: v238e(0xde0b6b3a7640000) = CONST 
    0x2397: v2397(0xe30) = CONST 
    0x239a: v239a_0 = CALLPRIVATE v2397(0xe30), v238e(0xde0b6b3a7640000), v232barg0, v238a(0x239b)

    Begin block 0x239b
    prev=[0x2389], succ=[0x23b3, 0x243c]
    =================================
    0x239e: v239e(0x7) = CONST 
    0x23a0: v23a0(0x2) = CONST 
    0x23a3: v23a3 = SLOAD v239e(0x7)
    0x23a5: v23a5(0x100) = CONST 
    0x23a8: v23a8(0x10000) = EXP v23a5(0x100), v23a0(0x2)
    0x23aa: v23aa = DIV v23a3, v23a8(0x10000)
    0x23ab: v23ab(0xff) = CONST 
    0x23ad: v23ad = AND v23ab(0xff), v23aa
    0x23ae: v23ae = ISZERO v23ad
    0x23af: v23af(0x243c) = CONST 
    0x23b2: JUMPI v23af(0x243c), v23ae

    Begin block 0x23b3
    prev=[0x239b], succ=[0x23c8, 0x2433]
    =================================
    0x23b3: v23b3(0x7) = CONST 
    0x23b5: v23b5(0x3) = CONST 
    0x23b8: v23b8 = SLOAD v23b3(0x7)
    0x23ba: v23ba(0x100) = CONST 
    0x23bd: v23bd(0x1000000) = EXP v23ba(0x100), v23b5(0x3)
    0x23bf: v23bf = DIV v23b8, v23bd(0x1000000)
    0x23c0: v23c0(0xff) = CONST 
    0x23c2: v23c2 = AND v23c0(0xff), v23bf
    0x23c3: v23c3 = ISZERO v23c2
    0x23c4: v23c4(0x2433) = CONST 
    0x23c7: JUMPI v23c4(0x2433), v23c3

    Begin block 0x23c8
    prev=[0x23b3], succ=[0x2428, 0x2431]
    =================================
    0x23c8: v23c8(0x5) = CONST 
    0x23ca: v23ca(0x0) = CONST 
    0x23cd: v23cd = SLOAD v23c8(0x5)
    0x23cf: v23cf(0x100) = CONST 
    0x23d2: v23d2(0x1) = EXP v23cf(0x100), v23ca(0x0)
    0x23d4: v23d4 = DIV v23cd, v23d2(0x1)
    0x23d5: v23d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23ea: v23ea = AND v23d5(0xffffffffffffffffffffffffffffffffffffffff), v23d4
    0x23eb: v23eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2400: v2400 = AND v23eb(0xffffffffffffffffffffffffffffffffffffffff), v23ea
    0x2401: v2401(0x8fc) = CONST 
    0x2404: v2404(0xb) = CONST 
    0x2406: v2406 = SLOAD v2404(0xb)
    0x2409: v2409 = ISZERO v2406
    0x240a: v240a = MUL v2409, v2401(0x8fc)
    0x240c: v240c(0x40) = CONST 
    0x240e: v240e = MLOAD v240c(0x40)
    0x240f: v240f(0x0) = CONST 
    0x2411: v2411(0x40) = CONST 
    0x2413: v2413 = MLOAD v2411(0x40)
    0x2416: v2416 = SUB v240e, v2413
    0x241b: v241b = CALL v240a, v2400, v2406, v2413, v2416, v2413, v240f(0x0)
    0x2421: v2421 = ISZERO v241b
    0x2423: v2423 = ISZERO v2421
    0x2424: v2424(0x2431) = CONST 
    0x2427: JUMPI v2424(0x2431), v2423

    Begin block 0x2428
    prev=[0x23c8], succ=[]
    =================================
    0x2428: v2428 = RETURNDATASIZE 
    0x2429: v2429(0x0) = CONST 
    0x242c: RETURNDATACOPY v2429(0x0), v2429(0x0), v2428
    0x242d: v242d = RETURNDATASIZE 
    0x242e: v242e(0x0) = CONST 
    0x2430: REVERT v242e(0x0), v242d

    Begin block 0x2431
    prev=[0x23c8], succ=[0x2433]
    =================================
    0x18070: v18070(0x2433) = CONST 
    0x18090: JUMP v18070(0x2433)

    Begin block 0x2433
    prev=[0x23b3, 0x2431], succ=[0x243c]
    =================================
    0x2434: v2434(0x0) = CONST 
    0x2436: v2436(0xb) = CONST 
    0x243a: SSTORE v2436(0xb), v2434(0x0)
    0x18a70: v18a70(0x243c) = CONST 
    0x18a90: JUMP v18a70(0x243c)

    Begin block 0x243c
    prev=[0x239b, 0x2433], succ=[0x245e, 0x2462]
    =================================
    0x243d: v243d = ADDRESS 
    0x243e: v243e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2453: v2453 = AND v243e(0xffffffffffffffffffffffffffffffffffffffff), v243d
    0x2454: v2454 = BALANCE v2453
    0x2456: v2456 = GT v239a_0, v2454
    0x2457: v2457 = ISZERO v2456
    0x2458: v2458 = ISZERO v2457
    0x2459: v2459 = ISZERO v2458
    0x245a: v245a(0x2462) = CONST 
    0x245d: JUMPI v245a(0x2462), v2459

    Begin block 0x245e
    prev=[0x243c], succ=[]
    =================================
    0x245e: v245e(0x0) = CONST 
    0x2461: REVERT v245e(0x0), v245e(0x0)

    Begin block 0x2462
    prev=[0x243c], succ=[0x249f, 0x24a8]
    =================================
    0x2464: v2464(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2479: v2479 = AND v2464(0xffffffffffffffffffffffffffffffffffffffff), v232barg1
    0x247a: v247a(0x8fc) = CONST 
    0x2480: v2480 = ISZERO v239a_0
    0x2481: v2481 = MUL v2480, v247a(0x8fc)
    0x2483: v2483(0x40) = CONST 
    0x2485: v2485 = MLOAD v2483(0x40)
    0x2486: v2486(0x0) = CONST 
    0x2488: v2488(0x40) = CONST 
    0x248a: v248a = MLOAD v2488(0x40)
    0x248d: v248d = SUB v2485, v248a
    0x2492: v2492 = CALL v2481, v2479, v239a_0, v248a, v248d, v248a, v2486(0x0)
    0x2498: v2498 = ISZERO v2492
    0x249a: v249a = ISZERO v2498
    0x249b: v249b(0x24a8) = CONST 
    0x249e: JUMPI v249b(0x24a8), v249a

    Begin block 0x249f
    prev=[0x2462], succ=[]
    =================================
    0x249f: v249f = RETURNDATASIZE 
    0x24a0: v24a0(0x0) = CONST 
    0x24a3: RETURNDATACOPY v24a0(0x0), v24a0(0x0), v249f
    0x24a4: v24a4 = RETURNDATASIZE 
    0x24a5: v24a5(0x0) = CONST 
    0x24a7: REVERT v24a5(0x0), v24a4

    Begin block 0x24a8
    prev=[0x2462], succ=[]
    =================================
    0x24ad: RETURNPRIVATE v232barg2

}

function 0x272a(v272aarg0, v272aarg1, v272aarg2) private {
    Begin block 0x272a
    prev=[], succ=[0x277e, 0x2782]
    =================================
    0x272b: v272b(0x10) = CONST 
    0x272d: v272d(0x0) = CONST 
    0x2730: v2730(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2745: v2745 = AND v2730(0xffffffffffffffffffffffffffffffffffffffff), v272aarg1
    0x2746: v2746(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x275b: v275b = AND v2746(0xffffffffffffffffffffffffffffffffffffffff), v2745
    0x275d: MSTORE v272d(0x0), v275b
    0x275e: v275e(0x20) = CONST 
    0x2760: v2760(0x20) = ADD v275e(0x20), v272d(0x0)
    0x2763: MSTORE v2760(0x20), v272b(0x10)
    0x2764: v2764(0x20) = CONST 
    0x2766: v2766(0x40) = ADD v2764(0x20), v2760(0x20)
    0x2767: v2767(0x0) = CONST 
    0x2769: v2769 = SHA3 v2767(0x0), v2766(0x40)
    0x276a: v276a(0x0) = CONST 
    0x276d: v276d = SLOAD v2769
    0x276f: v276f(0x100) = CONST 
    0x2772: v2772(0x1) = EXP v276f(0x100), v276a(0x0)
    0x2774: v2774 = DIV v276d, v2772(0x1)
    0x2775: v2775(0xff) = CONST 
    0x2777: v2777 = AND v2775(0xff), v2774
    0x2778: v2778 = ISZERO v2777
    0x2779: v2779 = ISZERO v2778
    0x277a: v277a(0x2782) = CONST 
    0x277d: JUMPI v277a(0x2782), v2779

    Begin block 0x277e
    prev=[0x272a], succ=[]
    =================================
    0x277e: v277e(0x0) = CONST 
    0x2781: REVERT v277e(0x0), v277e(0x0)

    Begin block 0x2782
    prev=[0x272a], succ=[0x290d]
    =================================
    0x2783: v2783(0x278e) = CONST 
    0x2787: v2787 = ADDRESS 
    0x2788: v2788 = CALLER 
    0x278a: v278a(0x290d) = CONST 
    0x278d: JUMP v278a(0x290d)

    Begin block 0x290d
    prev=[0x2782], succ=[0x29e6, 0x29ea]
    =================================
    0x290e: v290e(0x0) = CONST 
    0x2915: v2915(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x292a: v292a = AND v2915(0xffffffffffffffffffffffffffffffffffffffff), v272aarg1
    0x292b: v292b(0x2aeacd4a) = CONST 
    0x2933: v2933(0x40) = CONST 
    0x2935: v2935 = MLOAD v2933(0x40)
    0x2937: v2937(0xffffffff) = CONST 
    0x293c: v293c(0x2aeacd4a) = AND v2937(0xffffffff), v292b(0x2aeacd4a)
    0x293d: v293d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x295b: v295b(0x2aeacd4a00000000000000000000000000000000000000000000000000000000) = MUL v293d(0x100000000000000000000000000000000000000000000000000000000), v293c(0x2aeacd4a)
    0x295d: MSTORE v2935, v295b(0x2aeacd4a00000000000000000000000000000000000000000000000000000000)
    0x295e: v295e(0x4) = CONST 
    0x2960: v2960 = ADD v295e(0x4), v2935
    0x2963: v2963(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2978: v2978 = AND v2963(0xffffffffffffffffffffffffffffffffffffffff), v2787
    0x2979: v2979(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298e: v298e = AND v2979(0xffffffffffffffffffffffffffffffffffffffff), v2978
    0x2990: MSTORE v2960, v298e
    0x2991: v2991(0x20) = CONST 
    0x2993: v2993 = ADD v2991(0x20), v2960
    0x2995: v2995(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29aa: v29aa = AND v2995(0xffffffffffffffffffffffffffffffffffffffff), v2788
    0x29ab: v29ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29c0: v29c0 = AND v29ab(0xffffffffffffffffffffffffffffffffffffffff), v29aa
    0x29c2: MSTORE v2993, v29c0
    0x29c3: v29c3(0x20) = CONST 
    0x29c5: v29c5 = ADD v29c3(0x20), v2993
    0x29c8: MSTORE v29c5, v272aarg0
    0x29c9: v29c9(0x20) = CONST 
    0x29cb: v29cb = ADD v29c9(0x20), v29c5
    0x29d1: v29d1(0x0) = CONST 
    0x29d3: v29d3(0x40) = CONST 
    0x29d5: v29d5 = MLOAD v29d3(0x40)
    0x29d8: v29d8 = SUB v29cb, v29d5
    0x29da: v29da(0x0) = CONST 
    0x29de: v29de = EXTCODESIZE v292a
    0x29df: v29df = ISZERO v29de
    0x29e1: v29e1 = ISZERO v29df
    0x29e2: v29e2(0x29ea) = CONST 
    0x29e5: JUMPI v29e2(0x29ea), v29e1

    Begin block 0x29e6
    prev=[0x290d], succ=[]
    =================================
    0x29e6: v29e6(0x0) = CONST 
    0x29e9: REVERT v29e6(0x0), v29e6(0x0)

    Begin block 0x29ea
    prev=[0x290d], succ=[0x29f5, 0x29fe]
    =================================
    0x29ec: v29ec = GAS 
    0x29ed: v29ed = CALL v29ec, v292a, v29da(0x0), v29d5, v29d8, v29d5, v29d1(0x0)
    0x29ee: v29ee = ISZERO v29ed
    0x29f0: v29f0 = ISZERO v29ee
    0x29f1: v29f1(0x29fe) = CONST 
    0x29f4: JUMPI v29f1(0x29fe), v29f0

    Begin block 0x29f5
    prev=[0x29ea], succ=[]
    =================================
    0x29f5: v29f5 = RETURNDATASIZE 
    0x29f6: v29f6(0x0) = CONST 
    0x29f9: RETURNDATACOPY v29f6(0x0), v29f6(0x0), v29f5
    0x29fa: v29fa = RETURNDATASIZE 
    0x29fb: v29fb(0x0) = CONST 
    0x29fd: REVERT v29fb(0x0), v29fa

    Begin block 0x29fe
    prev=[0x29ea], succ=[0x278e]
    =================================
    0x2a03: v2a03(0x1) = CONST 
    0x2a0e: JUMP v2783(0x278e)

    Begin block 0x278e
    prev=[0x29fe], succ=[0x2795, 0x2799]
    =================================
    0x278f: v278f = ISZERO v2a03(0x1)
    0x2790: v2790 = ISZERO v278f
    0x2791: v2791(0x2799) = CONST 
    0x2794: JUMPI v2791(0x2799), v2790

    Begin block 0x2795
    prev=[0x278e], succ=[]
    =================================
    0x2795: v2795(0x0) = CONST 
    0x2798: REVERT v2795(0x0), v2795(0x0)

    Begin block 0x2799
    prev=[0x278e], succ=[0x27af, 0x27c5]
    =================================
    0x279a: v279a(0x7) = CONST 
    0x279c: v279c(0x0) = CONST 
    0x279f: v279f = SLOAD v279a(0x7)
    0x27a1: v27a1(0x100) = CONST 
    0x27a4: v27a4(0x1) = EXP v27a1(0x100), v279c(0x0)
    0x27a6: v27a6 = DIV v279f, v27a4(0x1)
    0x27a7: v27a7(0xff) = CONST 
    0x27a9: v27a9 = AND v27a7(0xff), v27a6
    0x27aa: v27aa = ISZERO v27a9
    0x27ab: v27ab(0x27c5) = CONST 
    0x27ae: JUMPI v27ab(0x27c5), v27aa

    Begin block 0x27af
    prev=[0x2799], succ=[0x27ba]
    =================================
    0x27af: v27af(0x27ba) = CONST 
    0x27b2: v27b2(0xe) = CONST 
    0x27b4: v27b4 = SLOAD v27b2(0xe)
    0x27b6: v27b6(0xe82) = CONST 
    0x27b9: v27b9_0 = CALLPRIVATE v27b6(0xe82), v272aarg0, v27b4, v27af(0x27ba)

    Begin block 0x27ba
    prev=[0x27af], succ=[0x27d8]
    =================================
    0x27bb: v27bb(0xe) = CONST 
    0x27bf: SSTORE v27bb(0xe), v27b9_0
    0x27c1: v27c1(0x27d8) = CONST 
    0x27c4: JUMP v27c1(0x27d8)

    Begin block 0x27d8
    prev=[0x27ba, 0x27d1], succ=[0x27e4]
    =================================
    0x27d9: v27d9(0x27ea) = CONST 
    0x27dc: v27dc(0x27e4) = CONST 
    0x27df: v27df = CALLER 
    0x27e0: v27e0(0x1734) = CONST 
    0x27e3: v27e3_0 = CALLPRIVATE v27e0(0x1734), v27df, v27dc(0x27e4)

    Begin block 0x27e4
    prev=[0x27d8], succ=[0x27ea]
    =================================
    0x27e6: v27e6(0xe66) = CONST 
    0x27e9: v27e9_0 = CALLPRIVATE v27e6(0xe66), v272aarg0, v27e3_0, v27d9(0x27ea)

    Begin block 0x27ea
    prev=[0x27e4], succ=[0x2839]
    =================================
    0x27eb: v27eb(0xf) = CONST 
    0x27ed: v27ed(0x0) = CONST 
    0x27ef: v27ef = CALLER 
    0x27f0: v27f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2805: v2805 = AND v27f0(0xffffffffffffffffffffffffffffffffffffffff), v27ef
    0x2806: v2806(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x281b: v281b = AND v2806(0xffffffffffffffffffffffffffffffffffffffff), v2805
    0x281d: MSTORE v27ed(0x0), v281b
    0x281e: v281e(0x20) = CONST 
    0x2820: v2820(0x20) = ADD v281e(0x20), v27ed(0x0)
    0x2823: MSTORE v2820(0x20), v27eb(0xf)
    0x2824: v2824(0x20) = CONST 
    0x2826: v2826(0x40) = ADD v2824(0x20), v2820(0x20)
    0x2827: v2827(0x0) = CONST 
    0x2829: v2829 = SHA3 v2827(0x0), v2826(0x40)
    0x282c: SSTORE v2829, v27e9_0
    0x282e: v282e(0x2839) = CONST 
    0x2831: v2831(0xd) = CONST 
    0x2833: v2833 = SLOAD v2831(0xd)
    0x2835: v2835(0xe66) = CONST 
    0x2838: v2838_0 = CALLPRIVATE v2835(0xe66), v272aarg0, v2833, v282e(0x2839)

    Begin block 0x2839
    prev=[0x27ea], succ=[]
    =================================
    0x283a: v283a(0xd) = CONST 
    0x283e: SSTORE v283a(0xd), v2838_0
    0x2841: v2841(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2856: v2856 = AND v2841(0xffffffffffffffffffffffffffffffffffffffff), v272aarg1
    0x2857: v2857 = CALLER 
    0x2858: v2858(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x286d: v286d = AND v2858(0xffffffffffffffffffffffffffffffffffffffff), v2857
    0x286e: v286e(0xbfe8a577be0467bcfe71ce2e21108360b107663d704696fa9c7b60c715365bb3) = CONST 
    0x2890: v2890(0x40) = CONST 
    0x2892: v2892 = MLOAD v2890(0x40)
    0x2896: MSTORE v2892, v272aarg0
    0x2897: v2897(0x20) = CONST 
    0x2899: v2899 = ADD v2897(0x20), v2892
    0x289d: v289d(0x40) = CONST 
    0x289f: v289f = MLOAD v289d(0x40)
    0x28a2: v28a2 = SUB v2899, v289f
    0x28a4: LOG3 v289f, v28a2, v286e(0xbfe8a577be0467bcfe71ce2e21108360b107663d704696fa9c7b60c715365bb3), v286d, v2856
    0x28a5: v28a5 = ADDRESS 
    0x28a6: v28a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28bb: v28bb = AND v28a6(0xffffffffffffffffffffffffffffffffffffffff), v28a5
    0x28bc: v28bc = CALLER 
    0x28bd: v28bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28d2: v28d2 = AND v28bd(0xffffffffffffffffffffffffffffffffffffffff), v28bc
    0x28d3: v28d3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x28f5: v28f5(0x40) = CONST 
    0x28f7: v28f7 = MLOAD v28f5(0x40)
    0x28fb: MSTORE v28f7, v272aarg0
    0x28fc: v28fc(0x20) = CONST 
    0x28fe: v28fe = ADD v28fc(0x20), v28f7
    0x2902: v2902(0x40) = CONST 
    0x2904: v2904 = MLOAD v2902(0x40)
    0x2907: v2907 = SUB v28fe, v2904
    0x2909: LOG3 v2904, v2907, v28d3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v28d2, v28bb
    0x290c: RETURNPRIVATE v272aarg2

    Begin block 0x27c5
    prev=[0x2799], succ=[0x27d1]
    =================================
    0x27c6: v27c6(0x27d1) = CONST 
    0x27c9: v27c9(0xc) = CONST 
    0x27cb: v27cb = SLOAD v27c9(0xc)
    0x27cd: v27cd(0xe82) = CONST 
    0x27d0: v27d0_0 = CALLPRIVATE v27cd(0xe82), v272aarg0, v27cb, v27c6(0x27d1)

    Begin block 0x27d1
    prev=[0x27c5], succ=[0x27d8]
    =================================
    0x27d2: v27d2(0xc) = CONST 
    0x27d6: SSTORE v27d2(0xc), v27d0_0
    0x1b270: v1b270(0x27d8) = CONST 
    0x1b290: JUMP v1b270(0x27d8)

}

function name()() public {
    Begin block 0x3f4
    prev=[], succ=[0x3fc, 0x400]
    =================================
    0x3f5: v3f5 = CALLVALUE 
    0x3f7: v3f7 = ISZERO v3f5
    0x3f8: v3f8(0x400) = CONST 
    0x3fb: JUMPI v3f8(0x400), v3f7

    Begin block 0x3fc
    prev=[0x3f4], succ=[]
    =================================
    0x3fc: v3fc(0x0) = CONST 
    0x3ff: REVERT v3fc(0x0), v3fc(0x0)

    Begin block 0x400
    prev=[0x3f4], succ=[0x409]
    =================================
    0x402: v402(0x409) = CONST 
    0x405: v405(0xea3) = CONST 
    0x408: v408_0, v408_1 = CALLPRIVATE v405(0xea3), v402(0x409)

    Begin block 0x409
    prev=[0x400], succ=[0x42e]
    =================================
    0x40a: v40a(0x40) = CONST 
    0x40c: v40c = MLOAD v40a(0x40)
    0x40f: v40f(0x20) = CONST 
    0x411: v411 = ADD v40f(0x20), v40c
    0x414: v414 = SUB v411, v40c
    0x416: MSTORE v40c, v414
    0x41a: v41a = MLOAD v408_0
    0x41c: MSTORE v411, v41a
    0x41d: v41d(0x20) = CONST 
    0x41f: v41f = ADD v41d(0x20), v411
    0x423: v423 = MLOAD v408_0
    0x425: v425(0x20) = CONST 
    0x427: v427 = ADD v425(0x20), v408_0
    0x42c: v42c(0x0) = CONST 
    0x8670: v8670(0x42e) = CONST 
    0x8690: JUMP v8670(0x42e)

    Begin block 0x42e
    prev=[0x409, 0x437], succ=[0x437, 0x449]
    =================================
    0x42e_0x0: v42e_0 = PHI v42c(0x0), v442
    0x431: v431 = LT v42e_0, v423
    0x432: v432 = ISZERO v431
    0x433: v433(0x449) = CONST 
    0x436: JUMPI v433(0x449), v432

    Begin block 0x437
    prev=[0x42e], succ=[0x42e]
    =================================
    0x437_0x0: v437_0 = PHI v42c(0x0), v442
    0x439: v439 = ADD v427, v437_0
    0x43a: v43a = MLOAD v439
    0x43d: v43d = ADD v41f, v437_0
    0x43e: MSTORE v43d, v43a
    0x43f: v43f(0x20) = CONST 
    0x442: v442 = ADD v437_0, v43f(0x20)
    0x445: v445(0x42e) = CONST 
    0x448: JUMP v445(0x42e)

    Begin block 0x449
    prev=[0x42e], succ=[0x45d, 0x476]
    =================================
    0x452: v452 = ADD v423, v41f
    0x454: v454(0x1f) = CONST 
    0x456: v456 = AND v454(0x1f), v423
    0x458: v458 = ISZERO v456
    0x459: v459(0x476) = CONST 
    0x45c: JUMPI v459(0x476), v458

    Begin block 0x45d
    prev=[0x449], succ=[0x476]
    =================================
    0x45f: v45f = SUB v452, v456
    0x461: v461 = MLOAD v45f
    0x462: v462(0x1) = CONST 
    0x465: v465(0x20) = CONST 
    0x467: v467 = SUB v465(0x20), v456
    0x468: v468(0x100) = CONST 
    0x46b: v46b = EXP v468(0x100), v467
    0x46c: v46c = SUB v46b, v462(0x1)
    0x46d: v46d = NOT v46c
    0x46e: v46e = AND v46d, v461
    0x470: MSTORE v45f, v46e
    0x471: v471(0x20) = CONST 
    0x473: v473 = ADD v471(0x20), v45f
    0x9070: v9070(0x476) = CONST 
    0x9090: JUMP v9070(0x476)

    Begin block 0x476
    prev=[0x449, 0x45d], succ=[]
    =================================
    0x476_0x1: v476_1 = PHI v452, v473
    0x47c: v47c(0x40) = CONST 
    0x47e: v47e = MLOAD v47c(0x40)
    0x481: v481 = SUB v476_1, v47e
    0x483: RETURN v47e, v481

}

function _devFeesAddr()() public {
    Begin block 0x484
    prev=[], succ=[0x48c, 0x490]
    =================================
    0x485: v485 = CALLVALUE 
    0x487: v487 = ISZERO v485
    0x488: v488(0x490) = CONST 
    0x48b: JUMPI v488(0x490), v487

    Begin block 0x48c
    prev=[0x484], succ=[]
    =================================
    0x48c: v48c(0x0) = CONST 
    0x48f: REVERT v48c(0x0), v48c(0x0)

    Begin block 0x490
    prev=[0x484], succ=[0xf41]
    =================================
    0x492: v492(0x499) = CONST 
    0x495: v495(0xf41) = CONST 
    0x498: JUMP v495(0xf41)

    Begin block 0xf41
    prev=[0x490], succ=[0x499]
    =================================
    0xf42: vf42(0x5) = CONST 
    0xf44: vf44(0x0) = CONST 
    0xf47: vf47 = SLOAD vf42(0x5)
    0xf49: vf49(0x100) = CONST 
    0xf4c: vf4c(0x1) = EXP vf49(0x100), vf44(0x0)
    0xf4e: vf4e = DIV vf47, vf4c(0x1)
    0xf4f: vf4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf64: vf64 = AND vf4f(0xffffffffffffffffffffffffffffffffffffffff), vf4e
    0xf66: JUMP v492(0x499)

    Begin block 0x499
    prev=[0xf41], succ=[]
    =================================
    0x49a: v49a(0x40) = CONST 
    0x49c: v49c = MLOAD v49a(0x40)
    0x49f: v49f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b4: v4b4 = AND v49f(0xffffffffffffffffffffffffffffffffffffffff), vf64
    0x4b5: v4b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ca: v4ca = AND v4b5(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0x4cc: MSTORE v49c, v4ca
    0x4cd: v4cd(0x20) = CONST 
    0x4cf: v4cf = ADD v4cd(0x20), v49c
    0x4d3: v4d3(0x40) = CONST 
    0x4d5: v4d5 = MLOAD v4d3(0x40)
    0x4d8: v4d8 = SUB v4cf, v4d5
    0x4da: RETURN v4d5, v4d8

}

function changeDevFeesAddr(address)() public {
    Begin block 0x4db
    prev=[], succ=[0x4e3, 0x4e7]
    =================================
    0x4dc: v4dc = CALLVALUE 
    0x4de: v4de = ISZERO v4dc
    0x4df: v4df(0x4e7) = CONST 
    0x4e2: JUMPI v4df(0x4e7), v4de

    Begin block 0x4e3
    prev=[0x4db], succ=[]
    =================================
    0x4e3: v4e3(0x0) = CONST 
    0x4e6: REVERT v4e3(0x0), v4e3(0x0)

    Begin block 0x4e7
    prev=[0x4db], succ=[0xf67]
    =================================
    0x4e9: v4e9(0x51c) = CONST 
    0x4ec: v4ec(0x4) = CONST 
    0x4ef: v4ef = CALLDATASIZE 
    0x4f0: v4f0 = SUB v4ef, v4ec(0x4)
    0x4f2: v4f2 = ADD v4ec(0x4), v4f0
    0x4f6: v4f6 = CALLDATALOAD v4ec(0x4)
    0x4f7: v4f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50c: v50c = AND v4f7(0xffffffffffffffffffffffffffffffffffffffff), v4f6
    0x50e: v50e(0x20) = CONST 
    0x510: v510(0x24) = ADD v50e(0x20), v4ec(0x4)
    0x518: v518(0xf67) = CONST 
    0x51b: JUMP v518(0xf67)

    Begin block 0xf67
    prev=[0x4e7], succ=[0xfbf, 0xfc3]
    =================================
    0xf68: vf68(0x4) = CONST 
    0xf6a: vf6a(0x0) = CONST 
    0xf6d: vf6d = SLOAD vf68(0x4)
    0xf6f: vf6f(0x100) = CONST 
    0xf72: vf72(0x1) = EXP vf6f(0x100), vf6a(0x0)
    0xf74: vf74 = DIV vf6d, vf72(0x1)
    0xf75: vf75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8a: vf8a = AND vf75(0xffffffffffffffffffffffffffffffffffffffff), vf74
    0xf8b: vf8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa0: vfa0 = AND vf8b(0xffffffffffffffffffffffffffffffffffffffff), vf8a
    0xfa1: vfa1 = CALLER 
    0xfa2: vfa2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb7: vfb7 = AND vfa2(0xffffffffffffffffffffffffffffffffffffffff), vfa1
    0xfb8: vfb8 = EQ vfb7, vfa0
    0xfb9: vfb9 = ISZERO vfb8
    0xfba: vfba = ISZERO vfb9
    0xfbb: vfbb(0xfc3) = CONST 
    0xfbe: JUMPI vfbb(0xfc3), vfba

    Begin block 0xfbf
    prev=[0xf67], succ=[]
    =================================
    0xfbf: vfbf(0x0) = CONST 
    0xfc2: REVERT vfbf(0x0), vfbf(0x0)

    Begin block 0xfc3
    prev=[0xf67], succ=[0x51c]
    =================================
    0xfc5: vfc5(0x5) = CONST 
    0xfc7: vfc7(0x0) = CONST 
    0xfc9: vfc9(0x100) = CONST 
    0xfcc: vfcc(0x1) = EXP vfc9(0x100), vfc7(0x0)
    0xfce: vfce = SLOAD vfc5(0x5)
    0xfd0: vfd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe5: vfe5(0xffffffffffffffffffffffffffffffffffffffff) = MUL vfd0(0xffffffffffffffffffffffffffffffffffffffff), vfcc(0x1)
    0xfe6: vfe6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vfe5(0xffffffffffffffffffffffffffffffffffffffff)
    0xfe7: vfe7 = AND vfe6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vfce
    0xfea: vfea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfff: vfff = AND vfea(0xffffffffffffffffffffffffffffffffffffffff), v50c
    0x1000: v1000 = MUL vfff, vfcc(0x1)
    0x1001: v1001 = OR v1000, vfe7
    0x1003: SSTORE vfc5(0x5), v1001
    0x1006: JUMP v4e9(0x51c)

    Begin block 0x51c
    prev=[0xfc3], succ=[]
    =================================
    0x51d: STOP 

}

function withdrawDevFees()() public {
    Begin block 0x51e
    prev=[], succ=[0x526, 0x52a]
    =================================
    0x51f: v51f = CALLVALUE 
    0x521: v521 = ISZERO v51f
    0x522: v522(0x52a) = CONST 
    0x525: JUMPI v522(0x52a), v521

    Begin block 0x526
    prev=[0x51e], succ=[]
    =================================
    0x526: v526(0x0) = CONST 
    0x529: REVERT v526(0x0), v526(0x0)

    Begin block 0x52a
    prev=[0x51e], succ=[0x1007]
    =================================
    0x52c: v52c(0x533) = CONST 
    0x52f: v52f(0x1007) = CONST 
    0x532: JUMP v52f(0x1007)

    Begin block 0x1007
    prev=[0x52a], succ=[0x101e, 0x1022]
    =================================
    0x1008: v1008(0x7) = CONST 
    0x100a: v100a(0x3) = CONST 
    0x100d: v100d = SLOAD v1008(0x7)
    0x100f: v100f(0x100) = CONST 
    0x1012: v1012(0x1000000) = EXP v100f(0x100), v100a(0x3)
    0x1014: v1014 = DIV v100d, v1012(0x1000000)
    0x1015: v1015(0xff) = CONST 
    0x1017: v1017 = AND v1015(0xff), v1014
    0x1018: v1018 = ISZERO v1017
    0x1019: v1019 = ISZERO v1018
    0x101a: v101a(0x1022) = CONST 
    0x101d: JUMPI v101a(0x1022), v1019

    Begin block 0x101e
    prev=[0x1007], succ=[]
    =================================
    0x101e: v101e(0x0) = CONST 
    0x1021: REVERT v101e(0x0), v101e(0x0)

    Begin block 0x1022
    prev=[0x1007], succ=[0x1083, 0x108c]
    =================================
    0x1023: v1023(0x5) = CONST 
    0x1025: v1025(0x0) = CONST 
    0x1028: v1028 = SLOAD v1023(0x5)
    0x102a: v102a(0x100) = CONST 
    0x102d: v102d(0x1) = EXP v102a(0x100), v1025(0x0)
    0x102f: v102f = DIV v1028, v102d(0x1)
    0x1030: v1030(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1045: v1045 = AND v1030(0xffffffffffffffffffffffffffffffffffffffff), v102f
    0x1046: v1046(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x105b: v105b = AND v1046(0xffffffffffffffffffffffffffffffffffffffff), v1045
    0x105c: v105c(0x8fc) = CONST 
    0x105f: v105f(0xb) = CONST 
    0x1061: v1061 = SLOAD v105f(0xb)
    0x1064: v1064 = ISZERO v1061
    0x1065: v1065 = MUL v1064, v105c(0x8fc)
    0x1067: v1067(0x40) = CONST 
    0x1069: v1069 = MLOAD v1067(0x40)
    0x106a: v106a(0x0) = CONST 
    0x106c: v106c(0x40) = CONST 
    0x106e: v106e = MLOAD v106c(0x40)
    0x1071: v1071 = SUB v1069, v106e
    0x1076: v1076 = CALL v1065, v105b, v1061, v106e, v1071, v106e, v106a(0x0)
    0x107c: v107c = ISZERO v1076
    0x107e: v107e = ISZERO v107c
    0x107f: v107f(0x108c) = CONST 
    0x1082: JUMPI v107f(0x108c), v107e

    Begin block 0x1083
    prev=[0x1022], succ=[]
    =================================
    0x1083: v1083 = RETURNDATASIZE 
    0x1084: v1084(0x0) = CONST 
    0x1087: RETURNDATACOPY v1084(0x0), v1084(0x0), v1083
    0x1088: v1088 = RETURNDATASIZE 
    0x1089: v1089(0x0) = CONST 
    0x108b: REVERT v1089(0x0), v1088

    Begin block 0x108c
    prev=[0x1022], succ=[0x533]
    =================================
    0x108e: v108e(0x0) = CONST 
    0x1090: v1090(0xb) = CONST 
    0x1094: SSTORE v1090(0xb), v108e(0x0)
    0x1096: JUMP v52c(0x533)

    Begin block 0x533
    prev=[0x108c], succ=[]
    =================================
    0x534: STOP 

}

function _coldStorage()() public {
    Begin block 0x535
    prev=[], succ=[0x53d, 0x541]
    =================================
    0x536: v536 = CALLVALUE 
    0x538: v538 = ISZERO v536
    0x539: v539(0x541) = CONST 
    0x53c: JUMPI v539(0x541), v538

    Begin block 0x53d
    prev=[0x535], succ=[]
    =================================
    0x53d: v53d(0x0) = CONST 
    0x540: REVERT v53d(0x0), v53d(0x0)

    Begin block 0x541
    prev=[0x535], succ=[0x1097]
    =================================
    0x543: v543(0x54a) = CONST 
    0x546: v546(0x1097) = CONST 
    0x549: JUMP v546(0x1097)

    Begin block 0x1097
    prev=[0x541], succ=[0x54a]
    =================================
    0x1098: v1098(0x7) = CONST 
    0x109a: v109a(0x0) = CONST 
    0x109d: v109d = SLOAD v1098(0x7)
    0x109f: v109f(0x100) = CONST 
    0x10a2: v10a2(0x1) = EXP v109f(0x100), v109a(0x0)
    0x10a4: v10a4 = DIV v109d, v10a2(0x1)
    0x10a5: v10a5(0xff) = CONST 
    0x10a7: v10a7 = AND v10a5(0xff), v10a4
    0x10a9: JUMP v543(0x54a)

    Begin block 0x54a
    prev=[0x1097], succ=[]
    =================================
    0x54b: v54b(0x40) = CONST 
    0x54d: v54d = MLOAD v54b(0x40)
    0x550: v550 = ISZERO v10a7
    0x551: v551 = ISZERO v550
    0x552: v552 = ISZERO v551
    0x553: v553 = ISZERO v552
    0x555: MSTORE v54d, v553
    0x556: v556(0x20) = CONST 
    0x558: v558 = ADD v556(0x20), v54d
    0x55c: v55c(0x40) = CONST 
    0x55e: v55e = MLOAD v55c(0x40)
    0x561: v561 = SUB v558, v55e
    0x563: RETURN v55e, v561

}

function getBalance()() public {
    Begin block 0x564
    prev=[], succ=[0x56c, 0x570]
    =================================
    0x565: v565 = CALLVALUE 
    0x567: v567 = ISZERO v565
    0x568: v568(0x570) = CONST 
    0x56b: JUMPI v568(0x570), v567

    Begin block 0x56c
    prev=[0x564], succ=[]
    =================================
    0x56c: v56c(0x0) = CONST 
    0x56f: REVERT v56c(0x0), v56c(0x0)

    Begin block 0x570
    prev=[0x564], succ=[0x10aa]
    =================================
    0x572: v572(0x579) = CONST 
    0x575: v575(0x10aa) = CONST 
    0x578: JUMP v575(0x10aa)

    Begin block 0x10aa
    prev=[0x570], succ=[0x579]
    =================================
    0x10ab: v10ab(0x0) = CONST 
    0x10ad: v10ad = ADDRESS 
    0x10ae: v10ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c3: v10c3 = AND v10ae(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x10c4: v10c4 = BALANCE v10c3
    0x10c8: JUMP v572(0x579)

    Begin block 0x579
    prev=[0x10aa], succ=[]
    =================================
    0x57a: v57a(0x40) = CONST 
    0x57c: v57c = MLOAD v57a(0x40)
    0x580: MSTORE v57c, v10c4
    0x581: v581(0x20) = CONST 
    0x583: v583 = ADD v581(0x20), v57c
    0x587: v587(0x40) = CONST 
    0x589: v589 = MLOAD v587(0x40)
    0x58c: v58c = SUB v583, v589
    0x58e: RETURN v589, v58c

}

function totalSupply()() public {
    Begin block 0x58f
    prev=[], succ=[0x597, 0x59b]
    =================================
    0x590: v590 = CALLVALUE 
    0x592: v592 = ISZERO v590
    0x593: v593(0x59b) = CONST 
    0x596: JUMPI v593(0x59b), v592

    Begin block 0x597
    prev=[0x58f], succ=[]
    =================================
    0x597: v597(0x0) = CONST 
    0x59a: REVERT v597(0x0), v597(0x0)

    Begin block 0x59b
    prev=[0x58f], succ=[0x10c9]
    =================================
    0x59d: v59d(0x5a4) = CONST 
    0x5a0: v5a0(0x10c9) = CONST 
    0x5a3: JUMP v5a0(0x10c9)

    Begin block 0x10c9
    prev=[0x59b], succ=[0x5a4]
    =================================
    0x10ca: v10ca(0x0) = CONST 
    0x10cc: v10cc(0xc) = CONST 
    0x10ce: v10ce = SLOAD v10cc(0xc)
    0x10d2: JUMP v59d(0x5a4)

    Begin block 0x5a4
    prev=[0x10c9], succ=[]
    =================================
    0x5a5: v5a5(0x40) = CONST 
    0x5a7: v5a7 = MLOAD v5a5(0x40)
    0x5ab: MSTORE v5a7, v10ce
    0x5ac: v5ac(0x20) = CONST 
    0x5ae: v5ae = ADD v5ac(0x20), v5a7
    0x5b2: v5b2(0x40) = CONST 
    0x5b4: v5b4 = MLOAD v5b2(0x40)
    0x5b7: v5b7 = SUB v5ae, v5b4
    0x5b9: RETURN v5b4, v5b7

}

function balances(address)() public {
    Begin block 0x5ba
    prev=[], succ=[0x5c2, 0x5c6]
    =================================
    0x5bb: v5bb = CALLVALUE 
    0x5bd: v5bd = ISZERO v5bb
    0x5be: v5be(0x5c6) = CONST 
    0x5c1: JUMPI v5be(0x5c6), v5bd

    Begin block 0x5c2
    prev=[0x5ba], succ=[]
    =================================
    0x5c2: v5c2(0x0) = CONST 
    0x5c5: REVERT v5c2(0x0), v5c2(0x0)

    Begin block 0x5c6
    prev=[0x5ba], succ=[0x10d3]
    =================================
    0x5c8: v5c8(0x5fb) = CONST 
    0x5cb: v5cb(0x4) = CONST 
    0x5ce: v5ce = CALLDATASIZE 
    0x5cf: v5cf = SUB v5ce, v5cb(0x4)
    0x5d1: v5d1 = ADD v5cb(0x4), v5cf
    0x5d5: v5d5 = CALLDATALOAD v5cb(0x4)
    0x5d6: v5d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5eb: v5eb = AND v5d6(0xffffffffffffffffffffffffffffffffffffffff), v5d5
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef(0x24) = ADD v5ed(0x20), v5cb(0x4)
    0x5f7: v5f7(0x10d3) = CONST 
    0x5fa: JUMP v5f7(0x10d3)

    Begin block 0x10d3
    prev=[0x5c6], succ=[0x5fb]
    =================================
    0x10d4: v10d4(0xf) = CONST 
    0x10d6: v10d6(0x20) = CONST 
    0x10d8: MSTORE v10d6(0x20), v10d4(0xf)
    0x10da: v10da(0x0) = CONST 
    0x10dc: MSTORE v10da(0x0), v5eb
    0x10dd: v10dd(0x40) = CONST 
    0x10df: v10df(0x0) = CONST 
    0x10e1: v10e1 = SHA3 v10df(0x0), v10dd(0x40)
    0x10e2: v10e2(0x0) = CONST 
    0x10e8: v10e8 = SLOAD v10e1
    0x10ea: JUMP v5c8(0x5fb)

    Begin block 0x5fb
    prev=[0x10d3], succ=[]
    =================================
    0x5fc: v5fc(0x40) = CONST 
    0x5fe: v5fe = MLOAD v5fc(0x40)
    0x602: MSTORE v5fe, v10e8
    0x603: v603(0x20) = CONST 
    0x605: v605 = ADD v603(0x20), v5fe
    0x609: v609(0x40) = CONST 
    0x60b: v60b = MLOAD v609(0x40)
    0x60e: v60e = SUB v605, v60b
    0x610: RETURN v60b, v60e

}

function exchangeTokensFromOtherContract(address,address,uint256)() public {
    Begin block 0x611
    prev=[], succ=[0x619, 0x61d]
    =================================
    0x612: v612 = CALLVALUE 
    0x614: v614 = ISZERO v612
    0x615: v615(0x61d) = CONST 
    0x618: JUMPI v615(0x61d), v614

    Begin block 0x619
    prev=[0x611], succ=[]
    =================================
    0x619: v619(0x0) = CONST 
    0x61c: REVERT v619(0x0), v619(0x0)

    Begin block 0x61d
    prev=[0x611], succ=[0x10eb]
    =================================
    0x61f: v61f(0x67c) = CONST 
    0x622: v622(0x4) = CONST 
    0x625: v625 = CALLDATASIZE 
    0x626: v626 = SUB v625, v622(0x4)
    0x628: v628 = ADD v622(0x4), v626
    0x62c: v62c = CALLDATALOAD v622(0x4)
    0x62d: v62d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x642: v642 = AND v62d(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x644: v644(0x20) = CONST 
    0x646: v646(0x24) = ADD v644(0x20), v622(0x4)
    0x64c: v64c = CALLDATALOAD v646(0x24)
    0x64d: v64d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x662: v662 = AND v64d(0xffffffffffffffffffffffffffffffffffffffff), v64c
    0x664: v664(0x20) = CONST 
    0x666: v666(0x44) = ADD v664(0x20), v646(0x24)
    0x66c: v66c = CALLDATALOAD v666(0x44)
    0x66e: v66e(0x20) = CONST 
    0x670: v670(0x64) = ADD v66e(0x20), v666(0x44)
    0x678: v678(0x10eb) = CONST 
    0x67b: JUMP v678(0x10eb)

    Begin block 0x10eb
    prev=[0x61d], succ=[0x1136, 0x113a]
    =================================
    0x10ec: v10ec(0x0) = CONST 
    0x10ef: v10ef(0x11) = CONST 
    0x10f1: v10f1(0x0) = CONST 
    0x10f3: v10f3 = CALLER 
    0x10f4: v10f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1109: v1109 = AND v10f4(0xffffffffffffffffffffffffffffffffffffffff), v10f3
    0x110a: v110a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111f: v111f = AND v110a(0xffffffffffffffffffffffffffffffffffffffff), v1109
    0x1121: MSTORE v10f1(0x0), v111f
    0x1122: v1122(0x20) = CONST 
    0x1124: v1124(0x20) = ADD v1122(0x20), v10f1(0x0)
    0x1127: MSTORE v1124(0x20), v10ef(0x11)
    0x1128: v1128(0x20) = CONST 
    0x112a: v112a(0x40) = ADD v1128(0x20), v1124(0x20)
    0x112b: v112b(0x0) = CONST 
    0x112d: v112d = SHA3 v112b(0x0), v112a(0x40)
    0x112e: v112e = SLOAD v112d
    0x112f: v112f = GT v112e, v10ec(0x0)
    0x1130: v1130 = ISZERO v112f
    0x1131: v1131 = ISZERO v1130
    0x1132: v1132(0x113a) = CONST 
    0x1135: JUMPI v1132(0x113a), v1131

    Begin block 0x1136
    prev=[0x10eb], succ=[]
    =================================
    0x1136: v1136(0x0) = CONST 
    0x1139: REVERT v1136(0x0), v1136(0x0)

    Begin block 0x113a
    prev=[0x10eb], succ=[0x1183]
    =================================
    0x113b: v113b(0x1183) = CONST 
    0x113f: v113f(0x11) = CONST 
    0x1141: v1141(0x0) = CONST 
    0x1144: v1144(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1159: v1159 = AND v1144(0xffffffffffffffffffffffffffffffffffffffff), v642
    0x115a: v115a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116f: v116f = AND v115a(0xffffffffffffffffffffffffffffffffffffffff), v1159
    0x1171: MSTORE v1141(0x0), v116f
    0x1172: v1172(0x20) = CONST 
    0x1174: v1174(0x20) = ADD v1172(0x20), v1141(0x0)
    0x1177: MSTORE v1174(0x20), v113f(0x11)
    0x1178: v1178(0x20) = CONST 
    0x117a: v117a(0x40) = ADD v1178(0x20), v1174(0x20)
    0x117b: v117b(0x0) = CONST 
    0x117d: v117d = SHA3 v117b(0x0), v117a(0x40)
    0x117e: v117e = SLOAD v117d
    0x117f: v117f(0xe30) = CONST 
    0x1182: v1182_0 = CALLPRIVATE v117f(0xe30), v117e, v66c, v113b(0x1183)

    Begin block 0x1183
    prev=[0x113a], succ=[0x1192, 0x1196]
    =================================
    0x1186: v1186(0xc) = CONST 
    0x1188: v1188 = SLOAD v1186(0xc)
    0x118a: v118a = GT v1182_0, v1188
    0x118b: v118b = ISZERO v118a
    0x118c: v118c = ISZERO v118b
    0x118d: v118d = ISZERO v118c
    0x118e: v118e(0x1196) = CONST 
    0x1191: JUMPI v118e(0x1196), v118d

    Begin block 0x1192
    prev=[0x1183], succ=[]
    =================================
    0x1192: v1192(0x0) = CONST 
    0x1195: REVERT v1192(0x0), v1192(0x0)

    Begin block 0x1196
    prev=[0x1183], succ=[0x11df]
    =================================
    0x1197: v1197(0x11df) = CONST 
    0x119a: v119a(0xf) = CONST 
    0x119c: v119c(0x0) = CONST 
    0x119f: v119f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b4: v11b4 = AND v119f(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x11b5: v11b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ca: v11ca = AND v11b5(0xffffffffffffffffffffffffffffffffffffffff), v11b4
    0x11cc: MSTORE v119c(0x0), v11ca
    0x11cd: v11cd(0x20) = CONST 
    0x11cf: v11cf(0x20) = ADD v11cd(0x20), v119c(0x0)
    0x11d2: MSTORE v11cf(0x20), v119a(0xf)
    0x11d3: v11d3(0x20) = CONST 
    0x11d5: v11d5(0x40) = ADD v11d3(0x20), v11cf(0x20)
    0x11d6: v11d6(0x0) = CONST 
    0x11d8: v11d8 = SHA3 v11d6(0x0), v11d5(0x40)
    0x11d9: v11d9 = SLOAD v11d8
    0x11db: v11db(0xe82) = CONST 
    0x11de: v11de_0 = CALLPRIVATE v11db(0xe82), v1182_0, v11d9, v1197(0x11df)

    Begin block 0x11df
    prev=[0x1196], succ=[0x122e]
    =================================
    0x11e0: v11e0(0xf) = CONST 
    0x11e2: v11e2(0x0) = CONST 
    0x11e5: v11e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11fa: v11fa = AND v11e5(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x11fb: v11fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1210: v1210 = AND v11fb(0xffffffffffffffffffffffffffffffffffffffff), v11fa
    0x1212: MSTORE v11e2(0x0), v1210
    0x1213: v1213(0x20) = CONST 
    0x1215: v1215(0x20) = ADD v1213(0x20), v11e2(0x0)
    0x1218: MSTORE v1215(0x20), v11e0(0xf)
    0x1219: v1219(0x20) = CONST 
    0x121b: v121b(0x40) = ADD v1219(0x20), v1215(0x20)
    0x121c: v121c(0x0) = CONST 
    0x121e: v121e = SHA3 v121c(0x0), v121b(0x40)
    0x1221: SSTORE v121e, v11de_0
    0x1223: v1223(0x122e) = CONST 
    0x1226: v1226(0xc) = CONST 
    0x1228: v1228 = SLOAD v1226(0xc)
    0x122a: v122a(0xe66) = CONST 
    0x122d: v122d_0 = CALLPRIVATE v122a(0xe66), v1182_0, v1228, v1223(0x122e)

    Begin block 0x122e
    prev=[0x11df], succ=[0x1240]
    =================================
    0x122f: v122f(0xc) = CONST 
    0x1233: SSTORE v122f(0xc), v122d_0
    0x1235: v1235(0x1240) = CONST 
    0x1238: v1238(0xd) = CONST 
    0x123a: v123a = SLOAD v1238(0xd)
    0x123c: v123c(0xe82) = CONST 
    0x123f: v123f_0 = CALLPRIVATE v123c(0xe82), v1182_0, v123a, v1235(0x1240)

    Begin block 0x1240
    prev=[0x122e], succ=[0x67c]
    =================================
    0x1241: v1241(0xd) = CONST 
    0x1245: SSTORE v1241(0xd), v123f_0
    0x1248: v1248(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125d: v125d = AND v1248(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x125f: v125f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1274: v1274 = AND v125f(0xffffffffffffffffffffffffffffffffffffffff), v642
    0x1275: v1275(0xbfe8a577be0467bcfe71ce2e21108360b107663d704696fa9c7b60c715365bb3) = CONST 
    0x1297: v1297(0x40) = CONST 
    0x1299: v1299 = MLOAD v1297(0x40)
    0x129d: MSTORE v1299, v1182_0
    0x129e: v129e(0x20) = CONST 
    0x12a0: v12a0 = ADD v129e(0x20), v1299
    0x12a4: v12a4(0x40) = CONST 
    0x12a6: v12a6 = MLOAD v12a4(0x40)
    0x12a9: v12a9 = SUB v12a0, v12a6
    0x12ab: LOG3 v12a6, v12a9, v1275(0xbfe8a577be0467bcfe71ce2e21108360b107663d704696fa9c7b60c715365bb3), v1274, v125d
    0x12ad: v12ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c2: v12c2 = AND v12ad(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x12c3: v12c3 = ADDRESS 
    0x12c4: v12c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d9: v12d9 = AND v12c4(0xffffffffffffffffffffffffffffffffffffffff), v12c3
    0x12da: v12da(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x12fc: v12fc(0x40) = CONST 
    0x12fe: v12fe = MLOAD v12fc(0x40)
    0x1302: MSTORE v12fe, v1182_0
    0x1303: v1303(0x20) = CONST 
    0x1305: v1305 = ADD v1303(0x20), v12fe
    0x1309: v1309(0x40) = CONST 
    0x130b: v130b = MLOAD v1309(0x40)
    0x130e: v130e = SUB v1305, v130b
    0x1310: LOG3 v130b, v130e, v12da(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v12d9, v12c2
    0x1315: JUMP v61f(0x67c)

    Begin block 0x67c
    prev=[0x1240], succ=[]
    =================================
    0x67d: STOP 

}

function getCirculatingSupply()() public {
    Begin block 0x67e
    prev=[], succ=[0x686, 0x68a]
    =================================
    0x67f: v67f = CALLVALUE 
    0x681: v681 = ISZERO v67f
    0x682: v682(0x68a) = CONST 
    0x685: JUMPI v682(0x68a), v681

    Begin block 0x686
    prev=[0x67e], succ=[]
    =================================
    0x686: v686(0x0) = CONST 
    0x689: REVERT v686(0x0), v686(0x0)

    Begin block 0x68a
    prev=[0x67e], succ=[0x1316]
    =================================
    0x68c: v68c(0x693) = CONST 
    0x68f: v68f(0x1316) = CONST 
    0x692: JUMP v68f(0x1316)

    Begin block 0x1316
    prev=[0x68a], succ=[0x693]
    =================================
    0x1317: v1317(0x0) = CONST 
    0x1319: v1319(0xd) = CONST 
    0x131b: v131b = SLOAD v1319(0xd)
    0x131f: JUMP v68c(0x693)

    Begin block 0x693
    prev=[0x1316], succ=[]
    =================================
    0x694: v694(0x40) = CONST 
    0x696: v696 = MLOAD v694(0x40)
    0x69a: MSTORE v696, v131b
    0x69b: v69b(0x20) = CONST 
    0x69d: v69d = ADD v69b(0x20), v696
    0x6a1: v6a1(0x40) = CONST 
    0x6a3: v6a3 = MLOAD v6a1(0x40)
    0x6a6: v6a6 = SUB v69d, v6a3
    0x6a8: RETURN v6a3, v6a6

}

function decimals()() public {
    Begin block 0x6a9
    prev=[], succ=[0x6b1, 0x6b5]
    =================================
    0x6aa: v6aa = CALLVALUE 
    0x6ac: v6ac = ISZERO v6aa
    0x6ad: v6ad(0x6b5) = CONST 
    0x6b0: JUMPI v6ad(0x6b5), v6ac

    Begin block 0x6b1
    prev=[0x6a9], succ=[]
    =================================
    0x6b1: v6b1(0x0) = CONST 
    0x6b4: REVERT v6b1(0x0), v6b1(0x0)

    Begin block 0x6b5
    prev=[0x6a9], succ=[0x1320]
    =================================
    0x6b7: v6b7(0x6be) = CONST 
    0x6ba: v6ba(0x1320) = CONST 
    0x6bd: JUMP v6ba(0x1320)

    Begin block 0x1320
    prev=[0x6b5], succ=[0x6be]
    =================================
    0x1321: v1321(0x1) = CONST 
    0x1323: v1323(0x0) = CONST 
    0x1326: v1326 = SLOAD v1321(0x1)
    0x1328: v1328(0x100) = CONST 
    0x132b: v132b(0x1) = EXP v1328(0x100), v1323(0x0)
    0x132d: v132d = DIV v1326, v132b(0x1)
    0x132e: v132e(0xff) = CONST 
    0x1330: v1330 = AND v132e(0xff), v132d
    0x1332: JUMP v6b7(0x6be)

    Begin block 0x6be
    prev=[0x1320], succ=[]
    =================================
    0x6bf: v6bf(0x40) = CONST 
    0x6c1: v6c1 = MLOAD v6bf(0x40)
    0x6c4: v6c4(0xff) = CONST 
    0x6c6: v6c6 = AND v6c4(0xff), v1330
    0x6c7: v6c7(0xff) = CONST 
    0x6c9: v6c9 = AND v6c7(0xff), v6c6
    0x6cb: MSTORE v6c1, v6c9
    0x6cc: v6cc(0x20) = CONST 
    0x6ce: v6ce = ADD v6cc(0x20), v6c1
    0x6d2: v6d2(0x40) = CONST 
    0x6d4: v6d4 = MLOAD v6d2(0x40)
    0x6d7: v6d7 = SUB v6ce, v6d4
    0x6d9: RETURN v6d4, v6d7

}

function _totalSupply()() public {
    Begin block 0x6da
    prev=[], succ=[0x6e2, 0x6e6]
    =================================
    0x6db: v6db = CALLVALUE 
    0x6dd: v6dd = ISZERO v6db
    0x6de: v6de(0x6e6) = CONST 
    0x6e1: JUMPI v6de(0x6e6), v6dd

    Begin block 0x6e2
    prev=[0x6da], succ=[]
    =================================
    0x6e2: v6e2(0x0) = CONST 
    0x6e5: REVERT v6e2(0x0), v6e2(0x0)

    Begin block 0x6e6
    prev=[0x6da], succ=[0x1333]
    =================================
    0x6e8: v6e8(0x6ef) = CONST 
    0x6eb: v6eb(0x1333) = CONST 
    0x6ee: JUMP v6eb(0x1333)

    Begin block 0x1333
    prev=[0x6e6], succ=[0x6ef]
    =================================
    0x1334: v1334(0xc) = CONST 
    0x1336: v1336 = SLOAD v1334(0xc)
    0x1338: JUMP v6e8(0x6ef)

    Begin block 0x6ef
    prev=[0x1333], succ=[]
    =================================
    0x6f0: v6f0(0x40) = CONST 
    0x6f2: v6f2 = MLOAD v6f0(0x40)
    0x6f6: MSTORE v6f2, v1336
    0x6f7: v6f7(0x20) = CONST 
    0x6f9: v6f9 = ADD v6f7(0x20), v6f2
    0x6fd: v6fd(0x40) = CONST 
    0x6ff: v6ff = MLOAD v6fd(0x40)
    0x702: v702 = SUB v6f9, v6ff
    0x704: RETURN v6ff, v702

}

function addExchangePartnerAddressAndRate(address,uint256)() public {
    Begin block 0x705
    prev=[], succ=[0x70d, 0x711]
    =================================
    0x706: v706 = CALLVALUE 
    0x708: v708 = ISZERO v706
    0x709: v709(0x711) = CONST 
    0x70c: JUMPI v709(0x711), v708

    Begin block 0x70d
    prev=[0x705], succ=[]
    =================================
    0x70d: v70d(0x0) = CONST 
    0x710: REVERT v70d(0x0), v70d(0x0)

    Begin block 0x711
    prev=[0x705], succ=[0x1339]
    =================================
    0x713: v713(0x750) = CONST 
    0x716: v716(0x4) = CONST 
    0x719: v719 = CALLDATASIZE 
    0x71a: v71a = SUB v719, v716(0x4)
    0x71c: v71c = ADD v716(0x4), v71a
    0x720: v720 = CALLDATALOAD v716(0x4)
    0x721: v721(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x736: v736 = AND v721(0xffffffffffffffffffffffffffffffffffffffff), v720
    0x738: v738(0x20) = CONST 
    0x73a: v73a(0x24) = ADD v738(0x20), v716(0x4)
    0x740: v740 = CALLDATALOAD v73a(0x24)
    0x742: v742(0x20) = CONST 
    0x744: v744(0x44) = ADD v742(0x20), v73a(0x24)
    0x74c: v74c(0x1339) = CONST 
    0x74f: JUMP v74c(0x1339)

    Begin block 0x1339
    prev=[0x711], succ=[0x1392, 0x13e4]
    =================================
    0x133a: v133a(0x0) = CONST 
    0x133c: v133c(0x4) = CONST 
    0x133e: v133e(0x0) = CONST 
    0x1341: v1341 = SLOAD v133c(0x4)
    0x1343: v1343(0x100) = CONST 
    0x1346: v1346(0x1) = EXP v1343(0x100), v133e(0x0)
    0x1348: v1348 = DIV v1341, v1346(0x1)
    0x1349: v1349(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135e: v135e = AND v1349(0xffffffffffffffffffffffffffffffffffffffff), v1348
    0x135f: v135f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1374: v1374 = AND v135f(0xffffffffffffffffffffffffffffffffffffffff), v135e
    0x1375: v1375 = CALLER 
    0x1376: v1376(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138b: v138b = AND v1376(0xffffffffffffffffffffffffffffffffffffffff), v1375
    0x138c: v138c = EQ v138b, v1374
    0x138e: v138e(0x13e4) = CONST 
    0x1391: JUMPI v138e(0x13e4), v138c

    Begin block 0x1392
    prev=[0x1339], succ=[0x13e4]
    =================================
    0x1393: v1393(0x3) = CONST 
    0x1395: v1395(0x0) = CONST 
    0x1398: v1398 = SLOAD v1393(0x3)
    0x139a: v139a(0x100) = CONST 
    0x139d: v139d(0x1) = EXP v139a(0x100), v1395(0x0)
    0x139f: v139f = DIV v1398, v139d(0x1)
    0x13a0: v13a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b5: v13b5 = AND v13a0(0xffffffffffffffffffffffffffffffffffffffff), v139f
    0x13b6: v13b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13cb: v13cb = AND v13b6(0xffffffffffffffffffffffffffffffffffffffff), v13b5
    0x13cc: v13cc = CALLER 
    0x13cd: v13cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e2: v13e2 = AND v13cd(0xffffffffffffffffffffffffffffffffffffffff), v13cc
    0x13e3: v13e3 = EQ v13e2, v13cb
    0xcc70: vcc70(0x13e4) = CONST 
    0xcc90: JUMP vcc70(0x13e4)

    Begin block 0x13e4
    prev=[0x1339, 0x1392], succ=[0x13eb, 0x13ef]
    =================================
    0x13e4_0x0: v13e4_0 = PHI v138c, v13e3
    0x13e5: v13e5 = ISZERO v13e4_0
    0x13e6: v13e6 = ISZERO v13e5
    0x13e7: v13e7(0x13ef) = CONST 
    0x13ea: JUMPI v13e7(0x13ef), v13e6

    Begin block 0x13eb
    prev=[0x13e4], succ=[]
    =================================
    0x13eb: v13eb(0x0) = CONST 
    0x13ee: REVERT v13eb(0x0), v13eb(0x0)

    Begin block 0x13ef
    prev=[0x13e4], succ=[0x13fe, 0x1402]
    =================================
    0x13f1: v13f1 = EXTCODESIZE v736
    0x13f4: v13f4(0x0) = CONST 
    0x13f7: v13f7 = GT v13f1, v13f4(0x0)
    0x13f8: v13f8 = ISZERO v13f7
    0x13f9: v13f9 = ISZERO v13f8
    0x13fa: v13fa(0x1402) = CONST 
    0x13fd: JUMPI v13fa(0x1402), v13f9

    Begin block 0x13fe
    prev=[0x13ef], succ=[]
    =================================
    0x13fe: v13fe(0x0) = CONST 
    0x1401: REVERT v13fe(0x0), v13fe(0x0)

    Begin block 0x1402
    prev=[0x13ef], succ=[0x750]
    =================================
    0x1404: v1404(0x11) = CONST 
    0x1406: v1406(0x0) = CONST 
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v736
    0x141f: v141f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1434: v1434 = AND v141f(0xffffffffffffffffffffffffffffffffffffffff), v141e
    0x1436: MSTORE v1406(0x0), v1434
    0x1437: v1437(0x20) = CONST 
    0x1439: v1439(0x20) = ADD v1437(0x20), v1406(0x0)
    0x143c: MSTORE v1439(0x20), v1404(0x11)
    0x143d: v143d(0x20) = CONST 
    0x143f: v143f(0x40) = ADD v143d(0x20), v1439(0x20)
    0x1440: v1440(0x0) = CONST 
    0x1442: v1442 = SHA3 v1440(0x0), v143f(0x40)
    0x1445: SSTORE v1442, v740
    0x144a: JUMP v713(0x750)

    Begin block 0x750
    prev=[0x1402], succ=[]
    =================================
    0x751: STOP 

}

function addExchangePartnerTargetAddress(address)() public {
    Begin block 0x752
    prev=[], succ=[0x75a, 0x75e]
    =================================
    0x753: v753 = CALLVALUE 
    0x755: v755 = ISZERO v753
    0x756: v756(0x75e) = CONST 
    0x759: JUMPI v756(0x75e), v755

    Begin block 0x75a
    prev=[0x752], succ=[]
    =================================
    0x75a: v75a(0x0) = CONST 
    0x75d: REVERT v75a(0x0), v75a(0x0)

    Begin block 0x75e
    prev=[0x752], succ=[0x144b]
    =================================
    0x760: v760(0x793) = CONST 
    0x763: v763(0x4) = CONST 
    0x766: v766 = CALLDATASIZE 
    0x767: v767 = SUB v766, v763(0x4)
    0x769: v769 = ADD v763(0x4), v767
    0x76d: v76d = CALLDATALOAD v763(0x4)
    0x76e: v76e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x783: v783 = AND v76e(0xffffffffffffffffffffffffffffffffffffffff), v76d
    0x785: v785(0x20) = CONST 
    0x787: v787(0x24) = ADD v785(0x20), v763(0x4)
    0x78f: v78f(0x144b) = CONST 
    0x792: JUMP v78f(0x144b)

    Begin block 0x144b
    prev=[0x75e], succ=[0x14a2, 0x14f4]
    =================================
    0x144c: v144c(0x4) = CONST 
    0x144e: v144e(0x0) = CONST 
    0x1451: v1451 = SLOAD v144c(0x4)
    0x1453: v1453(0x100) = CONST 
    0x1456: v1456(0x1) = EXP v1453(0x100), v144e(0x0)
    0x1458: v1458 = DIV v1451, v1456(0x1)
    0x1459: v1459(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146e: v146e = AND v1459(0xffffffffffffffffffffffffffffffffffffffff), v1458
    0x146f: v146f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1484: v1484 = AND v146f(0xffffffffffffffffffffffffffffffffffffffff), v146e
    0x1485: v1485 = CALLER 
    0x1486: v1486(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x149b: v149b = AND v1486(0xffffffffffffffffffffffffffffffffffffffff), v1485
    0x149c: v149c = EQ v149b, v1484
    0x149e: v149e(0x14f4) = CONST 
    0x14a1: JUMPI v149e(0x14f4), v149c

    Begin block 0x14a2
    prev=[0x144b], succ=[0x14f4]
    =================================
    0x14a3: v14a3(0x3) = CONST 
    0x14a5: v14a5(0x0) = CONST 
    0x14a8: v14a8 = SLOAD v14a3(0x3)
    0x14aa: v14aa(0x100) = CONST 
    0x14ad: v14ad(0x1) = EXP v14aa(0x100), v14a5(0x0)
    0x14af: v14af = DIV v14a8, v14ad(0x1)
    0x14b0: v14b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c5: v14c5 = AND v14b0(0xffffffffffffffffffffffffffffffffffffffff), v14af
    0x14c6: v14c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14db: v14db = AND v14c6(0xffffffffffffffffffffffffffffffffffffffff), v14c5
    0x14dc: v14dc = CALLER 
    0x14dd: v14dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f2: v14f2 = AND v14dd(0xffffffffffffffffffffffffffffffffffffffff), v14dc
    0x14f3: v14f3 = EQ v14f2, v14db
    0xd670: vd670(0x14f4) = CONST 
    0xd690: JUMP vd670(0x14f4)

    Begin block 0x14f4
    prev=[0x144b, 0x14a2], succ=[0x14fb, 0x14ff]
    =================================
    0x14f4_0x0: v14f4_0 = PHI v149c, v14f3
    0x14f5: v14f5 = ISZERO v14f4_0
    0x14f6: v14f6 = ISZERO v14f5
    0x14f7: v14f7(0x14ff) = CONST 
    0x14fa: JUMPI v14f7(0x14ff), v14f6

    Begin block 0x14fb
    prev=[0x14f4], succ=[]
    =================================
    0x14fb: v14fb(0x0) = CONST 
    0x14fe: REVERT v14fb(0x0), v14fb(0x0)

    Begin block 0x14ff
    prev=[0x14f4], succ=[0x793]
    =================================
    0x1500: v1500(0x1) = CONST 
    0x1502: v1502(0x10) = CONST 
    0x1504: v1504(0x0) = CONST 
    0x1507: v1507(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x151c: v151c = AND v1507(0xffffffffffffffffffffffffffffffffffffffff), v783
    0x151d: v151d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1532: v1532 = AND v151d(0xffffffffffffffffffffffffffffffffffffffff), v151c
    0x1534: MSTORE v1504(0x0), v1532
    0x1535: v1535(0x20) = CONST 
    0x1537: v1537(0x20) = ADD v1535(0x20), v1504(0x0)
    0x153a: MSTORE v1537(0x20), v1502(0x10)
    0x153b: v153b(0x20) = CONST 
    0x153d: v153d(0x40) = ADD v153b(0x20), v1537(0x20)
    0x153e: v153e(0x0) = CONST 
    0x1540: v1540 = SHA3 v153e(0x0), v153d(0x40)
    0x1541: v1541(0x0) = CONST 
    0x1543: v1543(0x100) = CONST 
    0x1546: v1546(0x1) = EXP v1543(0x100), v1541(0x0)
    0x1548: v1548 = SLOAD v1540
    0x154a: v154a(0xff) = CONST 
    0x154c: v154c(0xff) = MUL v154a(0xff), v1546(0x1)
    0x154d: v154d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v154c(0xff)
    0x154e: v154e = AND v154d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1548
    0x1551: v1551(0x0) = ISZERO v1500(0x1)
    0x1552: v1552(0x1) = ISZERO v1551(0x0)
    0x1553: v1553(0x1) = MUL v1552(0x1), v1546(0x1)
    0x1554: v1554 = OR v1553(0x1), v154e
    0x1556: SSTORE v1540, v1554
    0x1559: JUMP v760(0x793)

    Begin block 0x793
    prev=[0x14ff], succ=[]
    =================================
    0x794: STOP 

}

function defrostFrozenTokens()() public {
    Begin block 0x795
    prev=[], succ=[0x79d, 0x7a1]
    =================================
    0x796: v796 = CALLVALUE 
    0x798: v798 = ISZERO v796
    0x799: v799(0x7a1) = CONST 
    0x79c: JUMPI v799(0x7a1), v798

    Begin block 0x79d
    prev=[0x795], succ=[]
    =================================
    0x79d: v79d(0x0) = CONST 
    0x7a0: REVERT v79d(0x0), v79d(0x0)

    Begin block 0x7a1
    prev=[0x795], succ=[0x155a]
    =================================
    0x7a3: v7a3(0x7aa) = CONST 
    0x7a6: v7a6(0x155a) = CONST 
    0x7a9: JUMP v7a6(0x155a)

    Begin block 0x155a
    prev=[0x7a1], succ=[0x15b1, 0x1603]
    =================================
    0x155b: v155b(0x4) = CONST 
    0x155d: v155d(0x0) = CONST 
    0x1560: v1560 = SLOAD v155b(0x4)
    0x1562: v1562(0x100) = CONST 
    0x1565: v1565(0x1) = EXP v1562(0x100), v155d(0x0)
    0x1567: v1567 = DIV v1560, v1565(0x1)
    0x1568: v1568(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157d: v157d = AND v1568(0xffffffffffffffffffffffffffffffffffffffff), v1567
    0x157e: v157e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1593: v1593 = AND v157e(0xffffffffffffffffffffffffffffffffffffffff), v157d
    0x1594: v1594 = CALLER 
    0x1595: v1595(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15aa: v15aa = AND v1595(0xffffffffffffffffffffffffffffffffffffffff), v1594
    0x15ab: v15ab = EQ v15aa, v1593
    0x15ad: v15ad(0x1603) = CONST 
    0x15b0: JUMPI v15ad(0x1603), v15ab

    Begin block 0x15b1
    prev=[0x155a], succ=[0x1603]
    =================================
    0x15b2: v15b2(0x3) = CONST 
    0x15b4: v15b4(0x0) = CONST 
    0x15b7: v15b7 = SLOAD v15b2(0x3)
    0x15b9: v15b9(0x100) = CONST 
    0x15bc: v15bc(0x1) = EXP v15b9(0x100), v15b4(0x0)
    0x15be: v15be = DIV v15b7, v15bc(0x1)
    0x15bf: v15bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d4: v15d4 = AND v15bf(0xffffffffffffffffffffffffffffffffffffffff), v15be
    0x15d5: v15d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ea: v15ea = AND v15d5(0xffffffffffffffffffffffffffffffffffffffff), v15d4
    0x15eb: v15eb = CALLER 
    0x15ec: v15ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1601: v1601 = AND v15ec(0xffffffffffffffffffffffffffffffffffffffff), v15eb
    0x1602: v1602 = EQ v1601, v15ea
    0xe070: ve070(0x1603) = CONST 
    0xe090: JUMP ve070(0x1603)

    Begin block 0x1603
    prev=[0x155a, 0x15b1], succ=[0x160a, 0x160e]
    =================================
    0x1603_0x0: v1603_0 = PHI v15ab, v1602
    0x1604: v1604 = ISZERO v1603_0
    0x1605: v1605 = ISZERO v1604
    0x1606: v1606(0x160e) = CONST 
    0x1609: JUMPI v1606(0x160e), v1605

    Begin block 0x160a
    prev=[0x1603], succ=[]
    =================================
    0x160a: v160a(0x0) = CONST 
    0x160d: REVERT v160a(0x0), v160a(0x0)

    Begin block 0x160e
    prev=[0x1603], succ=[0x161c]
    =================================
    0x160f: v160f(0x161c) = CONST 
    0x1612: v1612(0xc) = CONST 
    0x1614: v1614 = SLOAD v1612(0xc)
    0x1615: v1615(0xe) = CONST 
    0x1617: v1617 = SLOAD v1615(0xe)
    0x1618: v1618(0xe82) = CONST 
    0x161b: v161b_0 = CALLPRIVATE v1618(0xe82), v1617, v1614, v160f(0x161c)

    Begin block 0x161c
    prev=[0x160e], succ=[0x7aa]
    =================================
    0x161d: v161d(0xc) = CONST 
    0x1621: SSTORE v161d(0xc), v161b_0
    0x1623: v1623(0x0) = CONST 
    0x1625: v1625(0xe) = CONST 
    0x1629: SSTORE v1625(0xe), v1623(0x0)
    0x162b: JUMP v7a3(0x7aa)

    Begin block 0x7aa
    prev=[0x161c], succ=[]
    =================================
    0x7ab: STOP 

}

function toggleReceiveEth()() public {
    Begin block 0x7ac
    prev=[], succ=[0x7b4, 0x7b8]
    =================================
    0x7ad: v7ad = CALLVALUE 
    0x7af: v7af = ISZERO v7ad
    0x7b0: v7b0(0x7b8) = CONST 
    0x7b3: JUMPI v7b0(0x7b8), v7af

    Begin block 0x7b4
    prev=[0x7ac], succ=[]
    =================================
    0x7b4: v7b4(0x0) = CONST 
    0x7b7: REVERT v7b4(0x0), v7b4(0x0)

    Begin block 0x7b8
    prev=[0x7ac], succ=[0x7c1]
    =================================
    0x7ba: v7ba(0x7c1) = CONST 
    0x7bd: v7bd(0x162c) = CONST 
    0x7c0: CALLPRIVATE v7bd(0x162c), v7ba(0x7c1)

    Begin block 0x7c1
    prev=[0x7b8], succ=[]
    =================================
    0x7c2: STOP 

}

function balanceOf(address)() public {
    Begin block 0x7c3
    prev=[], succ=[0x7cb, 0x7cf]
    =================================
    0x7c4: v7c4 = CALLVALUE 
    0x7c6: v7c6 = ISZERO v7c4
    0x7c7: v7c7(0x7cf) = CONST 
    0x7ca: JUMPI v7c7(0x7cf), v7c6

    Begin block 0x7cb
    prev=[0x7c3], succ=[]
    =================================
    0x7cb: v7cb(0x0) = CONST 
    0x7ce: REVERT v7cb(0x0), v7cb(0x0)

    Begin block 0x7cf
    prev=[0x7c3], succ=[0x804]
    =================================
    0x7d1: v7d1(0x804) = CONST 
    0x7d4: v7d4(0x4) = CONST 
    0x7d7: v7d7 = CALLDATASIZE 
    0x7d8: v7d8 = SUB v7d7, v7d4(0x4)
    0x7da: v7da = ADD v7d4(0x4), v7d8
    0x7de: v7de = CALLDATALOAD v7d4(0x4)
    0x7df: v7df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f4: v7f4 = AND v7df(0xffffffffffffffffffffffffffffffffffffffff), v7de
    0x7f6: v7f6(0x20) = CONST 
    0x7f8: v7f8(0x24) = ADD v7f6(0x20), v7d4(0x4)
    0x800: v800(0x1734) = CONST 
    0x803: v803_0 = CALLPRIVATE v800(0x1734), v7f4, v7d1(0x804)

    Begin block 0x804
    prev=[0x7cf], succ=[]
    =================================
    0x805: v805(0x40) = CONST 
    0x807: v807 = MLOAD v805(0x40)
    0x80b: MSTORE v807, v803_0
    0x80c: v80c(0x20) = CONST 
    0x80e: v80e = ADD v80c(0x20), v807
    0x812: v812(0x40) = CONST 
    0x814: v814 = MLOAD v812(0x40)
    0x817: v817 = SUB v80e, v814
    0x819: RETURN v814, v817

}

function getLifeVal()() public {
    Begin block 0x81a
    prev=[], succ=[0x822, 0x826]
    =================================
    0x81b: v81b = CALLVALUE 
    0x81d: v81d = ISZERO v81b
    0x81e: v81e(0x826) = CONST 
    0x821: JUMPI v81e(0x826), v81d

    Begin block 0x822
    prev=[0x81a], succ=[]
    =================================
    0x822: v822(0x0) = CONST 
    0x825: REVERT v822(0x0), v822(0x0)

    Begin block 0x826
    prev=[0x81a], succ=[0x177d]
    =================================
    0x828: v828(0x82f) = CONST 
    0x82b: v82b(0x177d) = CONST 
    0x82e: JUMP v82b(0x177d)

    Begin block 0x177d
    prev=[0x826], succ=[0x17d6, 0x1828]
    =================================
    0x177e: v177e(0x0) = CONST 
    0x1780: v1780(0x3) = CONST 
    0x1782: v1782(0x0) = CONST 
    0x1785: v1785 = SLOAD v1780(0x3)
    0x1787: v1787(0x100) = CONST 
    0x178a: v178a(0x1) = EXP v1787(0x100), v1782(0x0)
    0x178c: v178c = DIV v1785, v178a(0x1)
    0x178d: v178d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17a2: v17a2 = AND v178d(0xffffffffffffffffffffffffffffffffffffffff), v178c
    0x17a3: v17a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b8: v17b8 = AND v17a3(0xffffffffffffffffffffffffffffffffffffffff), v17a2
    0x17b9: v17b9 = CALLER 
    0x17ba: v17ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17cf: v17cf = AND v17ba(0xffffffffffffffffffffffffffffffffffffffff), v17b9
    0x17d0: v17d0 = EQ v17cf, v17b8
    0x17d2: v17d2(0x1828) = CONST 
    0x17d5: JUMPI v17d2(0x1828), v17d0

    Begin block 0x17d6
    prev=[0x177d], succ=[0x1828]
    =================================
    0x17d7: v17d7(0x4) = CONST 
    0x17d9: v17d9(0x0) = CONST 
    0x17dc: v17dc = SLOAD v17d7(0x4)
    0x17de: v17de(0x100) = CONST 
    0x17e1: v17e1(0x1) = EXP v17de(0x100), v17d9(0x0)
    0x17e3: v17e3 = DIV v17dc, v17e1(0x1)
    0x17e4: v17e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17f9: v17f9 = AND v17e4(0xffffffffffffffffffffffffffffffffffffffff), v17e3
    0x17fa: v17fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180f: v180f = AND v17fa(0xffffffffffffffffffffffffffffffffffffffff), v17f9
    0x1810: v1810 = CALLER 
    0x1811: v1811(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1826: v1826 = AND v1811(0xffffffffffffffffffffffffffffffffffffffff), v1810
    0x1827: v1827 = EQ v1826, v180f
    0xfe70: vfe70(0x1828) = CONST 
    0xfe90: JUMP vfe70(0x1828)

    Begin block 0x1828
    prev=[0x177d, 0x17d6], succ=[0x182f, 0x1833]
    =================================
    0x1828_0x0: v1828_0 = PHI v17d0, v1827
    0x1829: v1829 = ISZERO v1828_0
    0x182a: v182a = ISZERO v1829
    0x182b: v182b(0x1833) = CONST 
    0x182e: JUMPI v182b(0x1833), v182a

    Begin block 0x182f
    prev=[0x1828], succ=[]
    =================================
    0x182f: v182f(0x0) = CONST 
    0x1832: REVERT v182f(0x0), v182f(0x0)

    Begin block 0x1833
    prev=[0x1828], succ=[0x82f]
    =================================
    0x1834: v1834(0x9) = CONST 
    0x1836: v1836 = SLOAD v1834(0x9)
    0x183a: JUMP v828(0x82f)

    Begin block 0x82f
    prev=[0x1833], succ=[]
    =================================
    0x830: v830(0x40) = CONST 
    0x832: v832 = MLOAD v830(0x40)
    0x836: MSTORE v832, v1836
    0x837: v837(0x20) = CONST 
    0x839: v839 = ADD v837(0x20), v832
    0x83d: v83d(0x40) = CONST 
    0x83f: v83f = MLOAD v83d(0x40)
    0x842: v842 = SUB v839, v83f
    0x844: RETURN v83f, v842

}

function _frozenTokens()() public {
    Begin block 0x845
    prev=[], succ=[0x84d, 0x851]
    =================================
    0x846: v846 = CALLVALUE 
    0x848: v848 = ISZERO v846
    0x849: v849(0x851) = CONST 
    0x84c: JUMPI v849(0x851), v848

    Begin block 0x84d
    prev=[0x845], succ=[]
    =================================
    0x84d: v84d(0x0) = CONST 
    0x850: REVERT v84d(0x0), v84d(0x0)

    Begin block 0x851
    prev=[0x845], succ=[0x183b]
    =================================
    0x853: v853(0x85a) = CONST 
    0x856: v856(0x183b) = CONST 
    0x859: JUMP v856(0x183b)

    Begin block 0x183b
    prev=[0x851], succ=[0x85a]
    =================================
    0x183c: v183c(0xe) = CONST 
    0x183e: v183e = SLOAD v183c(0xe)
    0x1840: JUMP v853(0x85a)

    Begin block 0x85a
    prev=[0x183b], succ=[]
    =================================
    0x85b: v85b(0x40) = CONST 
    0x85d: v85d = MLOAD v85b(0x40)
    0x861: MSTORE v85d, v183e
    0x862: v862(0x20) = CONST 
    0x864: v864 = ADD v862(0x20), v85d
    0x868: v868(0x40) = CONST 
    0x86a: v86a = MLOAD v868(0x40)
    0x86d: v86d = SUB v864, v86a
    0x86f: RETURN v86a, v86d

}

function exchangeRates(address)() public {
    Begin block 0x870
    prev=[], succ=[0x878, 0x87c]
    =================================
    0x871: v871 = CALLVALUE 
    0x873: v873 = ISZERO v871
    0x874: v874(0x87c) = CONST 
    0x877: JUMPI v874(0x87c), v873

    Begin block 0x878
    prev=[0x870], succ=[]
    =================================
    0x878: v878(0x0) = CONST 
    0x87b: REVERT v878(0x0), v878(0x0)

    Begin block 0x87c
    prev=[0x870], succ=[0x1841]
    =================================
    0x87e: v87e(0x8b1) = CONST 
    0x881: v881(0x4) = CONST 
    0x884: v884 = CALLDATASIZE 
    0x885: v885 = SUB v884, v881(0x4)
    0x887: v887 = ADD v881(0x4), v885
    0x88b: v88b = CALLDATALOAD v881(0x4)
    0x88c: v88c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a1: v8a1 = AND v88c(0xffffffffffffffffffffffffffffffffffffffff), v88b
    0x8a3: v8a3(0x20) = CONST 
    0x8a5: v8a5(0x24) = ADD v8a3(0x20), v881(0x4)
    0x8ad: v8ad(0x1841) = CONST 
    0x8b0: JUMP v8ad(0x1841)

    Begin block 0x1841
    prev=[0x87c], succ=[0x8b1]
    =================================
    0x1842: v1842(0x11) = CONST 
    0x1844: v1844(0x20) = CONST 
    0x1846: MSTORE v1844(0x20), v1842(0x11)
    0x1848: v1848(0x0) = CONST 
    0x184a: MSTORE v1848(0x0), v8a1
    0x184b: v184b(0x40) = CONST 
    0x184d: v184d(0x0) = CONST 
    0x184f: v184f = SHA3 v184d(0x0), v184b(0x40)
    0x1850: v1850(0x0) = CONST 
    0x1856: v1856 = SLOAD v184f
    0x1858: JUMP v87e(0x8b1)

    Begin block 0x8b1
    prev=[0x1841], succ=[]
    =================================
    0x8b2: v8b2(0x40) = CONST 
    0x8b4: v8b4 = MLOAD v8b2(0x40)
    0x8b8: MSTORE v8b4, v1856
    0x8b9: v8b9(0x20) = CONST 
    0x8bb: v8bb = ADD v8b9(0x20), v8b4
    0x8bf: v8bf(0x40) = CONST 
    0x8c1: v8c1 = MLOAD v8bf(0x40)
    0x8c4: v8c4 = SUB v8bb, v8c1
    0x8c6: RETURN v8c1, v8c4

}

function changeDev(address)() public {
    Begin block 0x8c7
    prev=[], succ=[0x8cf, 0x8d3]
    =================================
    0x8c8: v8c8 = CALLVALUE 
    0x8ca: v8ca = ISZERO v8c8
    0x8cb: v8cb(0x8d3) = CONST 
    0x8ce: JUMPI v8cb(0x8d3), v8ca

    Begin block 0x8cf
    prev=[0x8c7], succ=[]
    =================================
    0x8cf: v8cf(0x0) = CONST 
    0x8d2: REVERT v8cf(0x0), v8cf(0x0)

    Begin block 0x8d3
    prev=[0x8c7], succ=[0x1859]
    =================================
    0x8d5: v8d5(0x908) = CONST 
    0x8d8: v8d8(0x4) = CONST 
    0x8db: v8db = CALLDATASIZE 
    0x8dc: v8dc = SUB v8db, v8d8(0x4)
    0x8de: v8de = ADD v8d8(0x4), v8dc
    0x8e2: v8e2 = CALLDATALOAD v8d8(0x4)
    0x8e3: v8e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f8: v8f8 = AND v8e3(0xffffffffffffffffffffffffffffffffffffffff), v8e2
    0x8fa: v8fa(0x20) = CONST 
    0x8fc: v8fc(0x24) = ADD v8fa(0x20), v8d8(0x4)
    0x904: v904(0x1859) = CONST 
    0x907: JUMP v904(0x1859)

    Begin block 0x1859
    prev=[0x8d3], succ=[0x18b1, 0x18b5]
    =================================
    0x185a: v185a(0x4) = CONST 
    0x185c: v185c(0x0) = CONST 
    0x185f: v185f = SLOAD v185a(0x4)
    0x1861: v1861(0x100) = CONST 
    0x1864: v1864(0x1) = EXP v1861(0x100), v185c(0x0)
    0x1866: v1866 = DIV v185f, v1864(0x1)
    0x1867: v1867(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187c: v187c = AND v1867(0xffffffffffffffffffffffffffffffffffffffff), v1866
    0x187d: v187d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1892: v1892 = AND v187d(0xffffffffffffffffffffffffffffffffffffffff), v187c
    0x1893: v1893 = CALLER 
    0x1894: v1894(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a9: v18a9 = AND v1894(0xffffffffffffffffffffffffffffffffffffffff), v1893
    0x18aa: v18aa = EQ v18a9, v1892
    0x18ab: v18ab = ISZERO v18aa
    0x18ac: v18ac = ISZERO v18ab
    0x18ad: v18ad(0x18b5) = CONST 
    0x18b0: JUMPI v18ad(0x18b5), v18ac

    Begin block 0x18b1
    prev=[0x1859], succ=[]
    =================================
    0x18b1: v18b1(0x0) = CONST 
    0x18b4: REVERT v18b1(0x0), v18b1(0x0)

    Begin block 0x18b5
    prev=[0x1859], succ=[0x908]
    =================================
    0x18b7: v18b7(0x3) = CONST 
    0x18b9: v18b9(0x0) = CONST 
    0x18bb: v18bb(0x100) = CONST 
    0x18be: v18be(0x1) = EXP v18bb(0x100), v18b9(0x0)
    0x18c0: v18c0 = SLOAD v18b7(0x3)
    0x18c2: v18c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d7: v18d7(0xffffffffffffffffffffffffffffffffffffffff) = MUL v18c2(0xffffffffffffffffffffffffffffffffffffffff), v18be(0x1)
    0x18d8: v18d8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v18d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x18d9: v18d9 = AND v18d8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v18c0
    0x18dc: v18dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f1: v18f1 = AND v18dc(0xffffffffffffffffffffffffffffffffffffffff), v8f8
    0x18f2: v18f2 = MUL v18f1, v18be(0x1)
    0x18f3: v18f3 = OR v18f2, v18d9
    0x18f5: SSTORE v18b7(0x3), v18f3
    0x18f8: JUMP v8d5(0x908)

    Begin block 0x908
    prev=[0x18b5], succ=[]
    =================================
    0x909: STOP 

}

function _receiveEth()() public {
    Begin block 0x90a
    prev=[], succ=[0x912, 0x916]
    =================================
    0x90b: v90b = CALLVALUE 
    0x90d: v90d = ISZERO v90b
    0x90e: v90e(0x916) = CONST 
    0x911: JUMPI v90e(0x916), v90d

    Begin block 0x912
    prev=[0x90a], succ=[]
    =================================
    0x912: v912(0x0) = CONST 
    0x915: REVERT v912(0x0), v912(0x0)

    Begin block 0x916
    prev=[0x90a], succ=[0x18f9]
    =================================
    0x918: v918(0x91f) = CONST 
    0x91b: v91b(0x18f9) = CONST 
    0x91e: JUMP v91b(0x18f9)

    Begin block 0x18f9
    prev=[0x916], succ=[0x91f]
    =================================
    0x18fa: v18fa(0x7) = CONST 
    0x18fc: v18fc(0x1) = CONST 
    0x18ff: v18ff = SLOAD v18fa(0x7)
    0x1901: v1901(0x100) = CONST 
    0x1904: v1904(0x100) = EXP v1901(0x100), v18fc(0x1)
    0x1906: v1906 = DIV v18ff, v1904(0x100)
    0x1907: v1907(0xff) = CONST 
    0x1909: v1909 = AND v1907(0xff), v1906
    0x190b: JUMP v918(0x91f)

    Begin block 0x91f
    prev=[0x18f9], succ=[]
    =================================
    0x920: v920(0x40) = CONST 
    0x922: v922 = MLOAD v920(0x40)
    0x925: v925 = ISZERO v1909
    0x926: v926 = ISZERO v925
    0x927: v927 = ISZERO v926
    0x928: v928 = ISZERO v927
    0x92a: MSTORE v922, v928
    0x92b: v92b(0x20) = CONST 
    0x92d: v92d = ADD v92b(0x20), v922
    0x931: v931(0x40) = CONST 
    0x933: v933 = MLOAD v931(0x40)
    0x936: v936 = SUB v92d, v933
    0x938: RETURN v933, v936

}

function symbol()() public {
    Begin block 0x939
    prev=[], succ=[0x941, 0x945]
    =================================
    0x93a: v93a = CALLVALUE 
    0x93c: v93c = ISZERO v93a
    0x93d: v93d(0x945) = CONST 
    0x940: JUMPI v93d(0x945), v93c

    Begin block 0x941
    prev=[0x939], succ=[]
    =================================
    0x941: v941(0x0) = CONST 
    0x944: REVERT v941(0x0), v941(0x0)

    Begin block 0x945
    prev=[0x939], succ=[0x94e]
    =================================
    0x947: v947(0x94e) = CONST 
    0x94a: v94a(0x190c) = CONST 
    0x94d: v94d_0, v94d_1 = CALLPRIVATE v94a(0x190c), v947(0x94e)

    Begin block 0x94e
    prev=[0x945], succ=[0x973]
    =================================
    0x94f: v94f(0x40) = CONST 
    0x951: v951 = MLOAD v94f(0x40)
    0x954: v954(0x20) = CONST 
    0x956: v956 = ADD v954(0x20), v951
    0x959: v959 = SUB v956, v951
    0x95b: MSTORE v951, v959
    0x95f: v95f = MLOAD v94d_0
    0x961: MSTORE v956, v95f
    0x962: v962(0x20) = CONST 
    0x964: v964 = ADD v962(0x20), v956
    0x968: v968 = MLOAD v94d_0
    0x96a: v96a(0x20) = CONST 
    0x96c: v96c = ADD v96a(0x20), v94d_0
    0x971: v971(0x0) = CONST 
    0x9a70: v9a70(0x973) = CONST 
    0x9a90: JUMP v9a70(0x973)

    Begin block 0x973
    prev=[0x94e, 0x97c], succ=[0x97c, 0x98e]
    =================================
    0x973_0x0: v973_0 = PHI v971(0x0), v987
    0x976: v976 = LT v973_0, v968
    0x977: v977 = ISZERO v976
    0x978: v978(0x98e) = CONST 
    0x97b: JUMPI v978(0x98e), v977

    Begin block 0x97c
    prev=[0x973], succ=[0x973]
    =================================
    0x97c_0x0: v97c_0 = PHI v971(0x0), v987
    0x97e: v97e = ADD v96c, v97c_0
    0x97f: v97f = MLOAD v97e
    0x982: v982 = ADD v964, v97c_0
    0x983: MSTORE v982, v97f
    0x984: v984(0x20) = CONST 
    0x987: v987 = ADD v97c_0, v984(0x20)
    0x98a: v98a(0x973) = CONST 
    0x98d: JUMP v98a(0x973)

    Begin block 0x98e
    prev=[0x973], succ=[0x9a2, 0x9bb]
    =================================
    0x997: v997 = ADD v968, v964
    0x999: v999(0x1f) = CONST 
    0x99b: v99b = AND v999(0x1f), v968
    0x99d: v99d = ISZERO v99b
    0x99e: v99e(0x9bb) = CONST 
    0x9a1: JUMPI v99e(0x9bb), v99d

    Begin block 0x9a2
    prev=[0x98e], succ=[0x9bb]
    =================================
    0x9a4: v9a4 = SUB v997, v99b
    0x9a6: v9a6 = MLOAD v9a4
    0x9a7: v9a7(0x1) = CONST 
    0x9aa: v9aa(0x20) = CONST 
    0x9ac: v9ac = SUB v9aa(0x20), v99b
    0x9ad: v9ad(0x100) = CONST 
    0x9b0: v9b0 = EXP v9ad(0x100), v9ac
    0x9b1: v9b1 = SUB v9b0, v9a7(0x1)
    0x9b2: v9b2 = NOT v9b1
    0x9b3: v9b3 = AND v9b2, v9a6
    0x9b5: MSTORE v9a4, v9b3
    0x9b6: v9b6(0x20) = CONST 
    0x9b8: v9b8 = ADD v9b6(0x20), v9a4
    0xa470: va470(0x9bb) = CONST 
    0xa490: JUMP va470(0x9bb)

    Begin block 0x9bb
    prev=[0x98e, 0x9a2], succ=[]
    =================================
    0x9bb_0x1: v9bb_1 = PHI v997, v9b8
    0x9c1: v9c1(0x40) = CONST 
    0x9c3: v9c3 = MLOAD v9c1(0x40)
    0x9c6: v9c6 = SUB v9bb_1, v9c3
    0x9c8: RETURN v9c3, v9c6

}

function updateFeeAmount(uint256)() public {
    Begin block 0x9c9
    prev=[], succ=[0x9d1, 0x9d5]
    =================================
    0x9ca: v9ca = CALLVALUE 
    0x9cc: v9cc = ISZERO v9ca
    0x9cd: v9cd(0x9d5) = CONST 
    0x9d0: JUMPI v9cd(0x9d5), v9cc

    Begin block 0x9d1
    prev=[0x9c9], succ=[]
    =================================
    0x9d1: v9d1(0x0) = CONST 
    0x9d4: REVERT v9d1(0x0), v9d1(0x0)

    Begin block 0x9d5
    prev=[0x9c9], succ=[0x19aa]
    =================================
    0x9d7: v9d7(0x9f4) = CONST 
    0x9da: v9da(0x4) = CONST 
    0x9dd: v9dd = CALLDATASIZE 
    0x9de: v9de = SUB v9dd, v9da(0x4)
    0x9e0: v9e0 = ADD v9da(0x4), v9de
    0x9e4: v9e4 = CALLDATALOAD v9da(0x4)
    0x9e6: v9e6(0x20) = CONST 
    0x9e8: v9e8(0x24) = ADD v9e6(0x20), v9da(0x4)
    0x9f0: v9f0(0x19aa) = CONST 
    0x9f3: JUMP v9f0(0x19aa)

    Begin block 0x19aa
    prev=[0x9d5], succ=[0x1a01, 0x1a53]
    =================================
    0x19ab: v19ab(0x4) = CONST 
    0x19ad: v19ad(0x0) = CONST 
    0x19b0: v19b0 = SLOAD v19ab(0x4)
    0x19b2: v19b2(0x100) = CONST 
    0x19b5: v19b5(0x1) = EXP v19b2(0x100), v19ad(0x0)
    0x19b7: v19b7 = DIV v19b0, v19b5(0x1)
    0x19b8: v19b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19cd: v19cd = AND v19b8(0xffffffffffffffffffffffffffffffffffffffff), v19b7
    0x19ce: v19ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19e3: v19e3 = AND v19ce(0xffffffffffffffffffffffffffffffffffffffff), v19cd
    0x19e4: v19e4 = CALLER 
    0x19e5: v19e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19fa: v19fa = AND v19e5(0xffffffffffffffffffffffffffffffffffffffff), v19e4
    0x19fb: v19fb = EQ v19fa, v19e3
    0x19fd: v19fd(0x1a53) = CONST 
    0x1a00: JUMPI v19fd(0x1a53), v19fb

    Begin block 0x1a01
    prev=[0x19aa], succ=[0x1a53]
    =================================
    0x1a02: v1a02(0x3) = CONST 
    0x1a04: v1a04(0x0) = CONST 
    0x1a07: v1a07 = SLOAD v1a02(0x3)
    0x1a09: v1a09(0x100) = CONST 
    0x1a0c: v1a0c(0x1) = EXP v1a09(0x100), v1a04(0x0)
    0x1a0e: v1a0e = DIV v1a07, v1a0c(0x1)
    0x1a0f: v1a0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a24: v1a24 = AND v1a0f(0xffffffffffffffffffffffffffffffffffffffff), v1a0e
    0x1a25: v1a25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a3a: v1a3a = AND v1a25(0xffffffffffffffffffffffffffffffffffffffff), v1a24
    0x1a3b: v1a3b = CALLER 
    0x1a3c: v1a3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a51: v1a51 = AND v1a3c(0xffffffffffffffffffffffffffffffffffffffff), v1a3b
    0x1a52: v1a52 = EQ v1a51, v1a3a
    0x11c70: v11c70(0x1a53) = CONST 
    0x11c90: JUMP v11c70(0x1a53)

    Begin block 0x1a53
    prev=[0x19aa, 0x1a01], succ=[0x1a5a, 0x1a5e]
    =================================
    0x1a53_0x0: v1a53_0 = PHI v19fb, v1a52
    0x1a54: v1a54 = ISZERO v1a53_0
    0x1a55: v1a55 = ISZERO v1a54
    0x1a56: v1a56(0x1a5e) = CONST 
    0x1a59: JUMPI v1a56(0x1a5e), v1a55

    Begin block 0x1a5a
    prev=[0x1a53], succ=[]
    =================================
    0x1a5a: v1a5a(0x0) = CONST 
    0x1a5d: REVERT v1a5a(0x0), v1a5a(0x0)

    Begin block 0x1a5e
    prev=[0x1a53], succ=[0x1a6a, 0x1a70]
    =================================
    0x1a5f: v1a5f(0x0) = CONST 
    0x1a62: v1a62 = LT v9e4, v1a5f(0x0)
    0x1a63: v1a63 = ISZERO v1a62
    0x1a65: v1a65 = ISZERO v1a63
    0x1a66: v1a66(0x1a70) = CONST 
    0x1a69: JUMPI v1a66(0x1a70), v1a65

    Begin block 0x1a6a
    prev=[0x1a5e], succ=[0x1a70]
    =================================
    0x1a6b: v1a6b(0x64) = CONST 
    0x1a6e: v1a6e = GT v9e4, v1a6b(0x64)
    0x1a6f: v1a6f = ISZERO v1a6e
    0x12670: v12670(0x1a70) = CONST 
    0x12690: JUMP v12670(0x1a70)

    Begin block 0x1a70
    prev=[0x1a5e, 0x1a6a], succ=[0x1a77, 0x1a7b]
    =================================
    0x1a70_0x0: v1a70_0 = PHI v1a63, v1a6f
    0x1a71: v1a71 = ISZERO v1a70_0
    0x1a72: v1a72 = ISZERO v1a71
    0x1a73: v1a73(0x1a7b) = CONST 
    0x1a76: JUMPI v1a73(0x1a7b), v1a72

    Begin block 0x1a77
    prev=[0x1a70], succ=[]
    =================================
    0x1a77: v1a77(0x0) = CONST 
    0x1a7a: REVERT v1a77(0x0), v1a77(0x0)

    Begin block 0x1a7b
    prev=[0x1a70], succ=[0x9f4]
    =================================
    0x1a7c: v1a7c(0x64) = CONST 
    0x1a7f: v1a7f = MUL v9e4, v1a7c(0x64)
    0x1a80: v1a80(0x8) = CONST 
    0x1a84: SSTORE v1a80(0x8), v1a7f
    0x1a87: JUMP v9d7(0x9f4)

    Begin block 0x9f4
    prev=[0x1a7b], succ=[]
    =================================
    0x9f5: STOP 

}

function _circulatingSupply()() public {
    Begin block 0x9f6
    prev=[], succ=[0x9fe, 0xa02]
    =================================
    0x9f7: v9f7 = CALLVALUE 
    0x9f9: v9f9 = ISZERO v9f7
    0x9fa: v9fa(0xa02) = CONST 
    0x9fd: JUMPI v9fa(0xa02), v9f9

    Begin block 0x9fe
    prev=[0x9f6], succ=[]
    =================================
    0x9fe: v9fe(0x0) = CONST 
    0xa01: REVERT v9fe(0x0), v9fe(0x0)

    Begin block 0xa02
    prev=[0x9f6], succ=[0x1a88]
    =================================
    0xa04: va04(0xa0b) = CONST 
    0xa07: va07(0x1a88) = CONST 
    0xa0a: JUMP va07(0x1a88)

    Begin block 0x1a88
    prev=[0xa02], succ=[0xa0b]
    =================================
    0x1a89: v1a89(0xd) = CONST 
    0x1a8b: v1a8b = SLOAD v1a89(0xd)
    0x1a8d: JUMP va04(0xa0b)

    Begin block 0xa0b
    prev=[0x1a88], succ=[]
    =================================
    0xa0c: va0c(0x40) = CONST 
    0xa0e: va0e = MLOAD va0c(0x40)
    0xa12: MSTORE va0e, v1a8b
    0xa13: va13(0x20) = CONST 
    0xa15: va15 = ADD va13(0x20), va0e
    0xa19: va19(0x40) = CONST 
    0xa1b: va1b = MLOAD va19(0x40)
    0xa1e: va1e = SUB va15, va1b
    0xa20: RETURN va1b, va1e

}

function changeOwner(address)() public {
    Begin block 0xa21
    prev=[], succ=[0xa29, 0xa2d]
    =================================
    0xa22: va22 = CALLVALUE 
    0xa24: va24 = ISZERO va22
    0xa25: va25(0xa2d) = CONST 
    0xa28: JUMPI va25(0xa2d), va24

    Begin block 0xa29
    prev=[0xa21], succ=[]
    =================================
    0xa29: va29(0x0) = CONST 
    0xa2c: REVERT va29(0x0), va29(0x0)

    Begin block 0xa2d
    prev=[0xa21], succ=[0x1a8e]
    =================================
    0xa2f: va2f(0xa62) = CONST 
    0xa32: va32(0x4) = CONST 
    0xa35: va35 = CALLDATASIZE 
    0xa36: va36 = SUB va35, va32(0x4)
    0xa38: va38 = ADD va32(0x4), va36
    0xa3c: va3c = CALLDATALOAD va32(0x4)
    0xa3d: va3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa52: va52 = AND va3d(0xffffffffffffffffffffffffffffffffffffffff), va3c
    0xa54: va54(0x20) = CONST 
    0xa56: va56(0x24) = ADD va54(0x20), va32(0x4)
    0xa5e: va5e(0x1a8e) = CONST 
    0xa61: JUMP va5e(0x1a8e)

    Begin block 0x1a8e
    prev=[0xa2d], succ=[0x1ae6, 0x1aea]
    =================================
    0x1a8f: v1a8f(0x3) = CONST 
    0x1a91: v1a91(0x0) = CONST 
    0x1a94: v1a94 = SLOAD v1a8f(0x3)
    0x1a96: v1a96(0x100) = CONST 
    0x1a99: v1a99(0x1) = EXP v1a96(0x100), v1a91(0x0)
    0x1a9b: v1a9b = DIV v1a94, v1a99(0x1)
    0x1a9c: v1a9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ab1: v1ab1 = AND v1a9c(0xffffffffffffffffffffffffffffffffffffffff), v1a9b
    0x1ab2: v1ab2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ac7: v1ac7 = AND v1ab2(0xffffffffffffffffffffffffffffffffffffffff), v1ab1
    0x1ac8: v1ac8 = CALLER 
    0x1ac9: v1ac9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ade: v1ade = AND v1ac9(0xffffffffffffffffffffffffffffffffffffffff), v1ac8
    0x1adf: v1adf = EQ v1ade, v1ac7
    0x1ae0: v1ae0 = ISZERO v1adf
    0x1ae1: v1ae1 = ISZERO v1ae0
    0x1ae2: v1ae2(0x1aea) = CONST 
    0x1ae5: JUMPI v1ae2(0x1aea), v1ae1

    Begin block 0x1ae6
    prev=[0x1a8e], succ=[]
    =================================
    0x1ae6: v1ae6(0x0) = CONST 
    0x1ae9: REVERT v1ae6(0x0), v1ae6(0x0)

    Begin block 0x1aea
    prev=[0x1a8e], succ=[0xa62]
    =================================
    0x1aec: v1aec(0x4) = CONST 
    0x1aee: v1aee(0x0) = CONST 
    0x1af0: v1af0(0x100) = CONST 
    0x1af3: v1af3(0x1) = EXP v1af0(0x100), v1aee(0x0)
    0x1af5: v1af5 = SLOAD v1aec(0x4)
    0x1af7: v1af7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b0c: v1b0c(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1af7(0xffffffffffffffffffffffffffffffffffffffff), v1af3(0x1)
    0x1b0d: v1b0d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1b0c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b0e: v1b0e = AND v1b0d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1af5
    0x1b11: v1b11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b26: v1b26 = AND v1b11(0xffffffffffffffffffffffffffffffffffffffff), va52
    0x1b27: v1b27 = MUL v1b26, v1af3(0x1)
    0x1b28: v1b28 = OR v1b27, v1b0e
    0x1b2a: SSTORE v1aec(0x4), v1b28
    0x1b2d: JUMP va2f(0xa62)

    Begin block 0xa62
    prev=[0x1aea], succ=[]
    =================================
    0xa63: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0xa64
    prev=[], succ=[0xa6c, 0xa70]
    =================================
    0xa65: va65 = CALLVALUE 
    0xa67: va67 = ISZERO va65
    0xa68: va68(0xa70) = CONST 
    0xa6b: JUMPI va68(0xa70), va67

    Begin block 0xa6c
    prev=[0xa64], succ=[]
    =================================
    0xa6c: va6c(0x0) = CONST 
    0xa6f: REVERT va6c(0x0), va6c(0x0)

    Begin block 0xa70
    prev=[0xa64], succ=[0xaaf]
    =================================
    0xa72: va72(0xaaf) = CONST 
    0xa75: va75(0x4) = CONST 
    0xa78: va78 = CALLDATASIZE 
    0xa79: va79 = SUB va78, va75(0x4)
    0xa7b: va7b = ADD va75(0x4), va79
    0xa7f: va7f = CALLDATALOAD va75(0x4)
    0xa80: va80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa95: va95 = AND va80(0xffffffffffffffffffffffffffffffffffffffff), va7f
    0xa97: va97(0x20) = CONST 
    0xa99: va99(0x24) = ADD va97(0x20), va75(0x4)
    0xa9f: va9f = CALLDATALOAD va99(0x24)
    0xaa1: vaa1(0x20) = CONST 
    0xaa3: vaa3(0x44) = ADD vaa1(0x20), va99(0x24)
    0xaab: vaab(0x1b2e) = CONST 
    0xaae: CALLPRIVATE vaab(0x1b2e), va9f, va95, va72(0xaaf)

    Begin block 0xaaf
    prev=[0xa70], succ=[]
    =================================
    0xab0: STOP 

}

function toggleFreezeTokensFlag()() public {
    Begin block 0xab1
    prev=[], succ=[0xab9, 0xabd]
    =================================
    0xab2: vab2 = CALLVALUE 
    0xab4: vab4 = ISZERO vab2
    0xab5: vab5(0xabd) = CONST 
    0xab8: JUMPI vab5(0xabd), vab4

    Begin block 0xab9
    prev=[0xab1], succ=[]
    =================================
    0xab9: vab9(0x0) = CONST 
    0xabc: REVERT vab9(0x0), vab9(0x0)

    Begin block 0xabd
    prev=[0xab1], succ=[0xac6]
    =================================
    0xabf: vabf(0xac6) = CONST 
    0xac2: vac2(0x1ded) = CONST 
    0xac5: CALLPRIVATE vac2(0x1ded), vabf(0xac6)

    Begin block 0xac6
    prev=[0xabd], succ=[]
    =================================
    0xac7: STOP 

}

function _owner()() public {
    Begin block 0xac8
    prev=[], succ=[0xad0, 0xad4]
    =================================
    0xac9: vac9 = CALLVALUE 
    0xacb: vacb = ISZERO vac9
    0xacc: vacc(0xad4) = CONST 
    0xacf: JUMPI vacc(0xad4), vacb

    Begin block 0xad0
    prev=[0xac8], succ=[]
    =================================
    0xad0: vad0(0x0) = CONST 
    0xad3: REVERT vad0(0x0), vad0(0x0)

    Begin block 0xad4
    prev=[0xac8], succ=[0x1ef5]
    =================================
    0xad6: vad6(0xadd) = CONST 
    0xad9: vad9(0x1ef5) = CONST 
    0xadc: JUMP vad9(0x1ef5)

    Begin block 0x1ef5
    prev=[0xad4], succ=[0xadd]
    =================================
    0x1ef6: v1ef6(0x3) = CONST 
    0x1ef8: v1ef8(0x0) = CONST 
    0x1efb: v1efb = SLOAD v1ef6(0x3)
    0x1efd: v1efd(0x100) = CONST 
    0x1f00: v1f00(0x1) = EXP v1efd(0x100), v1ef8(0x0)
    0x1f02: v1f02 = DIV v1efb, v1f00(0x1)
    0x1f03: v1f03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f18: v1f18 = AND v1f03(0xffffffffffffffffffffffffffffffffffffffff), v1f02
    0x1f1a: JUMP vad6(0xadd)

    Begin block 0xadd
    prev=[0x1ef5], succ=[]
    =================================
    0xade: vade(0x40) = CONST 
    0xae0: vae0 = MLOAD vade(0x40)
    0xae3: vae3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf8: vaf8 = AND vae3(0xffffffffffffffffffffffffffffffffffffffff), v1f18
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0e: vb0e = AND vaf9(0xffffffffffffffffffffffffffffffffffffffff), vaf8
    0xb10: MSTORE vae0, vb0e
    0xb11: vb11(0x20) = CONST 
    0xb13: vb13 = ADD vb11(0x20), vae0
    0xb17: vb17(0x40) = CONST 
    0xb19: vb19 = MLOAD vb17(0x40)
    0xb1c: vb1c = SUB vb13, vb19
    0xb1e: RETURN vb19, vb1c

}

function transfer(address,uint256,bytes)() public {
    Begin block 0xb1f
    prev=[], succ=[0xb27, 0xb2b]
    =================================
    0xb20: vb20 = CALLVALUE 
    0xb22: vb22 = ISZERO vb20
    0xb23: vb23(0xb2b) = CONST 
    0xb26: JUMPI vb23(0xb2b), vb22

    Begin block 0xb27
    prev=[0xb1f], succ=[]
    =================================
    0xb27: vb27(0x0) = CONST 
    0xb2a: REVERT vb27(0x0), vb27(0x0)

    Begin block 0xb2b
    prev=[0xb1f], succ=[0xbb0]
    =================================
    0xb2d: vb2d(0xbb0) = CONST 
    0xb30: vb30(0x4) = CONST 
    0xb33: vb33 = CALLDATASIZE 
    0xb34: vb34 = SUB vb33, vb30(0x4)
    0xb36: vb36 = ADD vb30(0x4), vb34
    0xb3a: vb3a = CALLDATALOAD vb30(0x4)
    0xb3b: vb3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb50: vb50 = AND vb3b(0xffffffffffffffffffffffffffffffffffffffff), vb3a
    0xb52: vb52(0x20) = CONST 
    0xb54: vb54(0x24) = ADD vb52(0x20), vb30(0x4)
    0xb5a: vb5a = CALLDATALOAD vb54(0x24)
    0xb5c: vb5c(0x20) = CONST 
    0xb5e: vb5e(0x44) = ADD vb5c(0x20), vb54(0x24)
    0xb64: vb64 = CALLDATALOAD vb5e(0x44)
    0xb66: vb66(0x20) = CONST 
    0xb68: vb68(0x64) = ADD vb66(0x20), vb5e(0x44)
    0xb6b: vb6b = ADD vb30(0x4), vb64
    0xb6d: vb6d = CALLDATALOAD vb6b
    0xb6f: vb6f(0x20) = CONST 
    0xb71: vb71 = ADD vb6f(0x20), vb6b
    0xb75: vb75(0x1f) = CONST 
    0xb77: vb77 = ADD vb75(0x1f), vb6d
    0xb78: vb78(0x20) = CONST 
    0xb7c: vb7c = DIV vb77, vb78(0x20)
    0xb7d: vb7d = MUL vb7c, vb78(0x20)
    0xb7e: vb7e(0x20) = CONST 
    0xb80: vb80 = ADD vb7e(0x20), vb7d
    0xb81: vb81(0x40) = CONST 
    0xb83: vb83 = MLOAD vb81(0x40)
    0xb86: vb86 = ADD vb83, vb80
    0xb87: vb87(0x40) = CONST 
    0xb89: MSTORE vb87(0x40), vb86
    0xb91: MSTORE vb83, vb6d
    0xb92: vb92(0x20) = CONST 
    0xb94: vb94 = ADD vb92(0x20), vb83
    0xb9a: CALLDATACOPY vb94, vb71, vb6d
    0xb9c: vb9c = ADD vb94, vb6d
    0xbac: vbac(0x1f1b) = CONST 
    0xbaf: CALLPRIVATE vbac(0x1f1b), vb83, vb5a, vb50, vb2d(0xbb0)

    Begin block 0xbb0
    prev=[0xb2b], succ=[]
    =================================
    0xbb1: STOP 

}

function contractExchangeRate(address)() public {
    Begin block 0xbb2
    prev=[], succ=[0xbba, 0xbbe]
    =================================
    0xbb3: vbb3 = CALLVALUE 
    0xbb5: vbb5 = ISZERO vbb3
    0xbb6: vbb6(0xbbe) = CONST 
    0xbb9: JUMPI vbb6(0xbbe), vbb5

    Begin block 0xbba
    prev=[0xbb2], succ=[]
    =================================
    0xbba: vbba(0x0) = CONST 
    0xbbd: REVERT vbba(0x0), vbba(0x0)

    Begin block 0xbbe
    prev=[0xbb2], succ=[0x21db]
    =================================
    0xbc0: vbc0(0xbf3) = CONST 
    0xbc3: vbc3(0x4) = CONST 
    0xbc6: vbc6 = CALLDATASIZE 
    0xbc7: vbc7 = SUB vbc6, vbc3(0x4)
    0xbc9: vbc9 = ADD vbc3(0x4), vbc7
    0xbcd: vbcd = CALLDATALOAD vbc3(0x4)
    0xbce: vbce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe3: vbe3 = AND vbce(0xffffffffffffffffffffffffffffffffffffffff), vbcd
    0xbe5: vbe5(0x20) = CONST 
    0xbe7: vbe7(0x24) = ADD vbe5(0x20), vbc3(0x4)
    0xbef: vbef(0x21db) = CONST 
    0xbf2: JUMP vbef(0x21db)

    Begin block 0x21db
    prev=[0xbbe], succ=[0xbf3]
    =================================
    0x21dc: v21dc(0x0) = CONST 
    0x21de: v21de(0x11) = CONST 
    0x21e0: v21e0(0x0) = CONST 
    0x21e3: v21e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f8: v21f8 = AND v21e3(0xffffffffffffffffffffffffffffffffffffffff), vbe3
    0x21f9: v21f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x220e: v220e = AND v21f9(0xffffffffffffffffffffffffffffffffffffffff), v21f8
    0x2210: MSTORE v21e0(0x0), v220e
    0x2211: v2211(0x20) = CONST 
    0x2213: v2213(0x20) = ADD v2211(0x20), v21e0(0x0)
    0x2216: MSTORE v2213(0x20), v21de(0x11)
    0x2217: v2217(0x20) = CONST 
    0x2219: v2219(0x40) = ADD v2217(0x20), v2213(0x20)
    0x221a: v221a(0x0) = CONST 
    0x221c: v221c = SHA3 v221a(0x0), v2219(0x40)
    0x221d: v221d = SLOAD v221c
    0x2223: JUMP vbc0(0xbf3)

    Begin block 0xbf3
    prev=[0x21db], succ=[]
    =================================
    0xbf4: vbf4(0x40) = CONST 
    0xbf6: vbf6 = MLOAD vbf4(0x40)
    0xbfa: MSTORE vbf6, v221d
    0xbfb: vbfb(0x20) = CONST 
    0xbfd: vbfd = ADD vbfb(0x20), vbf6
    0xc01: vc01(0x40) = CONST 
    0xc03: vc03 = MLOAD vc01(0x40)
    0xc06: vc06 = SUB vbfd, vc03
    0xc08: RETURN vc03, vc06

}

function payFeesToggle()() public {
    Begin block 0xc09
    prev=[], succ=[0xc11, 0xc15]
    =================================
    0xc0a: vc0a = CALLVALUE 
    0xc0c: vc0c = ISZERO vc0a
    0xc0d: vc0d(0xc15) = CONST 
    0xc10: JUMPI vc0d(0xc15), vc0c

    Begin block 0xc11
    prev=[0xc09], succ=[]
    =================================
    0xc11: vc11(0x0) = CONST 
    0xc14: REVERT vc11(0x0), vc11(0x0)

    Begin block 0xc15
    prev=[0xc09], succ=[0xc1e]
    =================================
    0xc17: vc17(0xc1e) = CONST 
    0xc1a: vc1a(0x2224) = CONST 
    0xc1d: CALLPRIVATE vc1a(0x2224), vc17(0xc1e)

    Begin block 0xc1e
    prev=[0xc15], succ=[]
    =================================
    0xc1f: STOP 

}

function safeWithdrawal(address,uint256)() public {
    Begin block 0xc20
    prev=[], succ=[0xc28, 0xc2c]
    =================================
    0xc21: vc21 = CALLVALUE 
    0xc23: vc23 = ISZERO vc21
    0xc24: vc24(0xc2c) = CONST 
    0xc27: JUMPI vc24(0xc2c), vc23

    Begin block 0xc28
    prev=[0xc20], succ=[]
    =================================
    0xc28: vc28(0x0) = CONST 
    0xc2b: REVERT vc28(0x0), vc28(0x0)

    Begin block 0xc2c
    prev=[0xc20], succ=[0xc6b]
    =================================
    0xc2e: vc2e(0xc6b) = CONST 
    0xc31: vc31(0x4) = CONST 
    0xc34: vc34 = CALLDATASIZE 
    0xc35: vc35 = SUB vc34, vc31(0x4)
    0xc37: vc37 = ADD vc31(0x4), vc35
    0xc3b: vc3b = CALLDATALOAD vc31(0x4)
    0xc3c: vc3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc51: vc51 = AND vc3c(0xffffffffffffffffffffffffffffffffffffffff), vc3b
    0xc53: vc53(0x20) = CONST 
    0xc55: vc55(0x24) = ADD vc53(0x20), vc31(0x4)
    0xc5b: vc5b = CALLDATALOAD vc55(0x24)
    0xc5d: vc5d(0x20) = CONST 
    0xc5f: vc5f(0x44) = ADD vc5d(0x20), vc55(0x24)
    0xc67: vc67(0x232b) = CONST 
    0xc6a: CALLPRIVATE vc67(0x232b), vc5b, vc51, vc2e(0xc6b)

    Begin block 0xc6b
    prev=[0xc2c], succ=[]
    =================================
    0xc6c: STOP 

}

function _tokePerEth()() public {
    Begin block 0xc6d
    prev=[], succ=[0xc75, 0xc79]
    =================================
    0xc6e: vc6e = CALLVALUE 
    0xc70: vc70 = ISZERO vc6e
    0xc71: vc71(0xc79) = CONST 
    0xc74: JUMPI vc71(0xc79), vc70

    Begin block 0xc75
    prev=[0xc6d], succ=[]
    =================================
    0xc75: vc75(0x0) = CONST 
    0xc78: REVERT vc75(0x0), vc75(0x0)

    Begin block 0xc79
    prev=[0xc6d], succ=[0x24ae]
    =================================
    0xc7b: vc7b(0xc82) = CONST 
    0xc7e: vc7e(0x24ae) = CONST 
    0xc81: JUMP vc7e(0x24ae)

    Begin block 0x24ae
    prev=[0xc79], succ=[0xc82]
    =================================
    0x24af: v24af(0x6) = CONST 
    0x24b1: v24b1 = SLOAD v24af(0x6)
    0x24b3: JUMP vc7b(0xc82)

    Begin block 0xc82
    prev=[0x24ae], succ=[]
    =================================
    0xc83: vc83(0x40) = CONST 
    0xc85: vc85 = MLOAD vc83(0x40)
    0xc89: MSTORE vc85, v24b1
    0xc8a: vc8a(0x20) = CONST 
    0xc8c: vc8c = ADD vc8a(0x20), vc85
    0xc90: vc90(0x40) = CONST 
    0xc92: vc92 = MLOAD vc90(0x40)
    0xc95: vc95 = SUB vc8c, vc92
    0xc97: RETURN vc92, vc95

}

function changePayRate(uint256)() public {
    Begin block 0xc98
    prev=[], succ=[0xca0, 0xca4]
    =================================
    0xc99: vc99 = CALLVALUE 
    0xc9b: vc9b = ISZERO vc99
    0xc9c: vc9c(0xca4) = CONST 
    0xc9f: JUMPI vc9c(0xca4), vc9b

    Begin block 0xca0
    prev=[0xc98], succ=[]
    =================================
    0xca0: vca0(0x0) = CONST 
    0xca3: REVERT vca0(0x0), vca0(0x0)

    Begin block 0xca4
    prev=[0xc98], succ=[0x24b4]
    =================================
    0xca6: vca6(0xcc3) = CONST 
    0xca9: vca9(0x4) = CONST 
    0xcac: vcac = CALLDATASIZE 
    0xcad: vcad = SUB vcac, vca9(0x4)
    0xcaf: vcaf = ADD vca9(0x4), vcad
    0xcb3: vcb3 = CALLDATALOAD vca9(0x4)
    0xcb5: vcb5(0x20) = CONST 
    0xcb7: vcb7(0x24) = ADD vcb5(0x20), vca9(0x4)
    0xcbf: vcbf(0x24b4) = CONST 
    0xcc2: JUMP vcbf(0x24b4)

    Begin block 0x24b4
    prev=[0xca4], succ=[0x250b, 0x255d]
    =================================
    0x24b5: v24b5(0x3) = CONST 
    0x24b7: v24b7(0x0) = CONST 
    0x24ba: v24ba = SLOAD v24b5(0x3)
    0x24bc: v24bc(0x100) = CONST 
    0x24bf: v24bf(0x1) = EXP v24bc(0x100), v24b7(0x0)
    0x24c1: v24c1 = DIV v24ba, v24bf(0x1)
    0x24c2: v24c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24d7: v24d7 = AND v24c2(0xffffffffffffffffffffffffffffffffffffffff), v24c1
    0x24d8: v24d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24ed: v24ed = AND v24d8(0xffffffffffffffffffffffffffffffffffffffff), v24d7
    0x24ee: v24ee = CALLER 
    0x24ef: v24ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2504: v2504 = AND v24ef(0xffffffffffffffffffffffffffffffffffffffff), v24ee
    0x2505: v2505 = EQ v2504, v24ed
    0x2507: v2507(0x255d) = CONST 
    0x250a: JUMPI v2507(0x255d), v2505

    Begin block 0x250b
    prev=[0x24b4], succ=[0x255d]
    =================================
    0x250c: v250c(0x4) = CONST 
    0x250e: v250e(0x0) = CONST 
    0x2511: v2511 = SLOAD v250c(0x4)
    0x2513: v2513(0x100) = CONST 
    0x2516: v2516(0x1) = EXP v2513(0x100), v250e(0x0)
    0x2518: v2518 = DIV v2511, v2516(0x1)
    0x2519: v2519(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x252e: v252e = AND v2519(0xffffffffffffffffffffffffffffffffffffffff), v2518
    0x252f: v252f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2544: v2544 = AND v252f(0xffffffffffffffffffffffffffffffffffffffff), v252e
    0x2545: v2545 = CALLER 
    0x2546: v2546(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x255b: v255b = AND v2546(0xffffffffffffffffffffffffffffffffffffffff), v2545
    0x255c: v255c = EQ v255b, v2544
    0x19470: v19470(0x255d) = CONST 
    0x19490: JUMP v19470(0x255d)

    Begin block 0x255d
    prev=[0x24b4, 0x250b], succ=[0x2564, 0x256a]
    =================================
    0x255d_0x0: v255d_0 = PHI v2505, v255c
    0x255f: v255f = ISZERO v255d_0
    0x2560: v2560(0x256a) = CONST 
    0x2563: JUMPI v2560(0x256a), v255f

    Begin block 0x2564
    prev=[0x255d], succ=[0x256a]
    =================================
    0x2565: v2565(0x0) = CONST 
    0x2568: v2568 = LT vcb3, v2565(0x0)
    0x2569: v2569 = ISZERO v2568
    0x19e70: v19e70(0x256a) = CONST 
    0x19e90: JUMP v19e70(0x256a)

    Begin block 0x256a
    prev=[0x255d, 0x2564], succ=[0x2571, 0x2575]
    =================================
    0x256a_0x0: v256a_0 = PHI v2505, v255c, v2569
    0x256b: v256b = ISZERO v256a_0
    0x256c: v256c = ISZERO v256b
    0x256d: v256d(0x2575) = CONST 
    0x2570: JUMPI v256d(0x2575), v256c

    Begin block 0x2571
    prev=[0x256a], succ=[]
    =================================
    0x2571: v2571(0x0) = CONST 
    0x2574: REVERT v2571(0x0), v2571(0x0)

    Begin block 0x2575
    prev=[0x256a], succ=[0xcc3]
    =================================
    0x2577: v2577(0x6) = CONST 
    0x257b: SSTORE v2577(0x6), vcb3
    0x257e: JUMP vca6(0xcc3)

    Begin block 0xcc3
    prev=[0x2575], succ=[]
    =================================
    0xcc4: STOP 

}

function canExchange(address)() public {
    Begin block 0xcc5
    prev=[], succ=[0xccd, 0xcd1]
    =================================
    0xcc6: vcc6 = CALLVALUE 
    0xcc8: vcc8 = ISZERO vcc6
    0xcc9: vcc9(0xcd1) = CONST 
    0xccc: JUMPI vcc9(0xcd1), vcc8

    Begin block 0xccd
    prev=[0xcc5], succ=[]
    =================================
    0xccd: vccd(0x0) = CONST 
    0xcd0: REVERT vccd(0x0), vccd(0x0)

    Begin block 0xcd1
    prev=[0xcc5], succ=[0x257f]
    =================================
    0xcd3: vcd3(0xd06) = CONST 
    0xcd6: vcd6(0x4) = CONST 
    0xcd9: vcd9 = CALLDATASIZE 
    0xcda: vcda = SUB vcd9, vcd6(0x4)
    0xcdc: vcdc = ADD vcd6(0x4), vcda
    0xce0: vce0 = CALLDATALOAD vcd6(0x4)
    0xce1: vce1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf6: vcf6 = AND vce1(0xffffffffffffffffffffffffffffffffffffffff), vce0
    0xcf8: vcf8(0x20) = CONST 
    0xcfa: vcfa(0x24) = ADD vcf8(0x20), vcd6(0x4)
    0xd02: vd02(0x257f) = CONST 
    0xd05: JUMP vd02(0x257f)

    Begin block 0x257f
    prev=[0xcd1], succ=[0xd06]
    =================================
    0x2580: v2580(0x0) = CONST 
    0x2582: v2582(0x10) = CONST 
    0x2584: v2584(0x0) = CONST 
    0x2587: v2587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x259c: v259c = AND v2587(0xffffffffffffffffffffffffffffffffffffffff), vcf6
    0x259d: v259d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25b2: v25b2 = AND v259d(0xffffffffffffffffffffffffffffffffffffffff), v259c
    0x25b4: MSTORE v2584(0x0), v25b2
    0x25b5: v25b5(0x20) = CONST 
    0x25b7: v25b7(0x20) = ADD v25b5(0x20), v2584(0x0)
    0x25ba: MSTORE v25b7(0x20), v2582(0x10)
    0x25bb: v25bb(0x20) = CONST 
    0x25bd: v25bd(0x40) = ADD v25bb(0x20), v25b7(0x20)
    0x25be: v25be(0x0) = CONST 
    0x25c0: v25c0 = SHA3 v25be(0x0), v25bd(0x40)
    0x25c1: v25c1(0x0) = CONST 
    0x25c4: v25c4 = SLOAD v25c0
    0x25c6: v25c6(0x100) = CONST 
    0x25c9: v25c9(0x1) = EXP v25c6(0x100), v25c1(0x0)
    0x25cb: v25cb = DIV v25c4, v25c9(0x1)
    0x25cc: v25cc(0xff) = CONST 
    0x25ce: v25ce = AND v25cc(0xff), v25cb
    0x25d4: JUMP vcd3(0xd06)

    Begin block 0xd06
    prev=[0x257f], succ=[]
    =================================
    0xd07: vd07(0x40) = CONST 
    0xd09: vd09 = MLOAD vd07(0x40)
    0xd0c: vd0c = ISZERO v25ce
    0xd0d: vd0d = ISZERO vd0c
    0xd0e: vd0e = ISZERO vd0d
    0xd0f: vd0f = ISZERO vd0e
    0xd11: MSTORE vd09, vd0f
    0xd12: vd12(0x20) = CONST 
    0xd14: vd14 = ADD vd12(0x20), vd09
    0xd18: vd18(0x40) = CONST 
    0xd1a: vd1a = MLOAD vd18(0x40)
    0xd1d: vd1d = SUB vd14, vd1a
    0xd1f: RETURN vd1a, vd1d

}

function _dev()() public {
    Begin block 0xd20
    prev=[], succ=[0xd28, 0xd2c]
    =================================
    0xd21: vd21 = CALLVALUE 
    0xd23: vd23 = ISZERO vd21
    0xd24: vd24(0xd2c) = CONST 
    0xd27: JUMPI vd24(0xd2c), vd23

    Begin block 0xd28
    prev=[0xd20], succ=[]
    =================================
    0xd28: vd28(0x0) = CONST 
    0xd2b: REVERT vd28(0x0), vd28(0x0)

    Begin block 0xd2c
    prev=[0xd20], succ=[0x25d5]
    =================================
    0xd2e: vd2e(0xd35) = CONST 
    0xd31: vd31(0x25d5) = CONST 
    0xd34: JUMP vd31(0x25d5)

    Begin block 0x25d5
    prev=[0xd2c], succ=[0xd35]
    =================================
    0x25d6: v25d6(0x4) = CONST 
    0x25d8: v25d8(0x0) = CONST 
    0x25db: v25db = SLOAD v25d6(0x4)
    0x25dd: v25dd(0x100) = CONST 
    0x25e0: v25e0(0x1) = EXP v25dd(0x100), v25d8(0x0)
    0x25e2: v25e2 = DIV v25db, v25e0(0x1)
    0x25e3: v25e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25f8: v25f8 = AND v25e3(0xffffffffffffffffffffffffffffffffffffffff), v25e2
    0x25fa: JUMP vd2e(0xd35)

    Begin block 0xd35
    prev=[0x25d5], succ=[]
    =================================
    0xd36: vd36(0x40) = CONST 
    0xd38: vd38 = MLOAD vd36(0x40)
    0xd3b: vd3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd50: vd50 = AND vd3b(0xffffffffffffffffffffffffffffffffffffffff), v25f8
    0xd51: vd51(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd66: vd66 = AND vd51(0xffffffffffffffffffffffffffffffffffffffff), vd50
    0xd68: MSTORE vd38, vd66
    0xd69: vd69(0x20) = CONST 
    0xd6b: vd6b = ADD vd69(0x20), vd38
    0xd6f: vd6f(0x40) = CONST 
    0xd71: vd71 = MLOAD vd6f(0x40)
    0xd74: vd74 = SUB vd6b, vd71
    0xd76: RETURN vd71, vd74

}

function exchangePartners(address)() public {
    Begin block 0xd77
    prev=[], succ=[0xd7f, 0xd83]
    =================================
    0xd78: vd78 = CALLVALUE 
    0xd7a: vd7a = ISZERO vd78
    0xd7b: vd7b(0xd83) = CONST 
    0xd7e: JUMPI vd7b(0xd83), vd7a

    Begin block 0xd7f
    prev=[0xd77], succ=[]
    =================================
    0xd7f: vd7f(0x0) = CONST 
    0xd82: REVERT vd7f(0x0), vd7f(0x0)

    Begin block 0xd83
    prev=[0xd77], succ=[0x25fb]
    =================================
    0xd85: vd85(0xdb8) = CONST 
    0xd88: vd88(0x4) = CONST 
    0xd8b: vd8b = CALLDATASIZE 
    0xd8c: vd8c = SUB vd8b, vd88(0x4)
    0xd8e: vd8e = ADD vd88(0x4), vd8c
    0xd92: vd92 = CALLDATALOAD vd88(0x4)
    0xd93: vd93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda8: vda8 = AND vd93(0xffffffffffffffffffffffffffffffffffffffff), vd92
    0xdaa: vdaa(0x20) = CONST 
    0xdac: vdac(0x24) = ADD vdaa(0x20), vd88(0x4)
    0xdb4: vdb4(0x25fb) = CONST 
    0xdb7: JUMP vdb4(0x25fb)

    Begin block 0x25fb
    prev=[0xd83], succ=[0xdb8]
    =================================
    0x25fc: v25fc(0x10) = CONST 
    0x25fe: v25fe(0x20) = CONST 
    0x2600: MSTORE v25fe(0x20), v25fc(0x10)
    0x2602: v2602(0x0) = CONST 
    0x2604: MSTORE v2602(0x0), vda8
    0x2605: v2605(0x40) = CONST 
    0x2607: v2607(0x0) = CONST 
    0x2609: v2609 = SHA3 v2607(0x0), v2605(0x40)
    0x260a: v260a(0x0) = CONST 
    0x260e: v260e = SLOAD v2609
    0x2610: v2610(0x100) = CONST 
    0x2613: v2613(0x1) = EXP v2610(0x100), v260a(0x0)
    0x2615: v2615 = DIV v260e, v2613(0x1)
    0x2616: v2616(0xff) = CONST 
    0x2618: v2618 = AND v2616(0xff), v2615
    0x261a: JUMP vd85(0xdb8)

    Begin block 0xdb8
    prev=[0x25fb], succ=[]
    =================================
    0xdb9: vdb9(0x40) = CONST 
    0xdbb: vdbb = MLOAD vdb9(0x40)
    0xdbe: vdbe = ISZERO v2618
    0xdbf: vdbf = ISZERO vdbe
    0xdc0: vdc0 = ISZERO vdbf
    0xdc1: vdc1 = ISZERO vdc0
    0xdc3: MSTORE vdbb, vdc1
    0xdc4: vdc4(0x20) = CONST 
    0xdc6: vdc6 = ADD vdc4(0x20), vdbb
    0xdca: vdca(0x40) = CONST 
    0xdcc: vdcc = MLOAD vdca(0x40)
    0xdcf: vdcf = SUB vdc6, vdcc
    0xdd1: RETURN vdcc, vdcf

}

function removeExchangePartnerTargetAddress(address)() public {
    Begin block 0xdd2
    prev=[], succ=[0xdda, 0xdde]
    =================================
    0xdd3: vdd3 = CALLVALUE 
    0xdd5: vdd5 = ISZERO vdd3
    0xdd6: vdd6(0xdde) = CONST 
    0xdd9: JUMPI vdd6(0xdde), vdd5

    Begin block 0xdda
    prev=[0xdd2], succ=[]
    =================================
    0xdda: vdda(0x0) = CONST 
    0xddd: REVERT vdda(0x0), vdda(0x0)

    Begin block 0xdde
    prev=[0xdd2], succ=[0x261b]
    =================================
    0xde0: vde0(0xe13) = CONST 
    0xde3: vde3(0x4) = CONST 
    0xde6: vde6 = CALLDATASIZE 
    0xde7: vde7 = SUB vde6, vde3(0x4)
    0xde9: vde9 = ADD vde3(0x4), vde7
    0xded: vded = CALLDATALOAD vde3(0x4)
    0xdee: vdee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe03: ve03 = AND vdee(0xffffffffffffffffffffffffffffffffffffffff), vded
    0xe05: ve05(0x20) = CONST 
    0xe07: ve07(0x24) = ADD ve05(0x20), vde3(0x4)
    0xe0f: ve0f(0x261b) = CONST 
    0xe12: JUMP ve0f(0x261b)

    Begin block 0x261b
    prev=[0xdde], succ=[0x2672, 0x26c4]
    =================================
    0x261c: v261c(0x4) = CONST 
    0x261e: v261e(0x0) = CONST 
    0x2621: v2621 = SLOAD v261c(0x4)
    0x2623: v2623(0x100) = CONST 
    0x2626: v2626(0x1) = EXP v2623(0x100), v261e(0x0)
    0x2628: v2628 = DIV v2621, v2626(0x1)
    0x2629: v2629(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x263e: v263e = AND v2629(0xffffffffffffffffffffffffffffffffffffffff), v2628
    0x263f: v263f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2654: v2654 = AND v263f(0xffffffffffffffffffffffffffffffffffffffff), v263e
    0x2655: v2655 = CALLER 
    0x2656: v2656(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x266b: v266b = AND v2656(0xffffffffffffffffffffffffffffffffffffffff), v2655
    0x266c: v266c = EQ v266b, v2654
    0x266e: v266e(0x26c4) = CONST 
    0x2671: JUMPI v266e(0x26c4), v266c

    Begin block 0x2672
    prev=[0x261b], succ=[0x26c4]
    =================================
    0x2673: v2673(0x3) = CONST 
    0x2675: v2675(0x0) = CONST 
    0x2678: v2678 = SLOAD v2673(0x3)
    0x267a: v267a(0x100) = CONST 
    0x267d: v267d(0x1) = EXP v267a(0x100), v2675(0x0)
    0x267f: v267f = DIV v2678, v267d(0x1)
    0x2680: v2680(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2695: v2695 = AND v2680(0xffffffffffffffffffffffffffffffffffffffff), v267f
    0x2696: v2696(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26ab: v26ab = AND v2696(0xffffffffffffffffffffffffffffffffffffffff), v2695
    0x26ac: v26ac = CALLER 
    0x26ad: v26ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26c2: v26c2 = AND v26ad(0xffffffffffffffffffffffffffffffffffffffff), v26ac
    0x26c3: v26c3 = EQ v26c2, v26ab
    0x1a870: v1a870(0x26c4) = CONST 
    0x1a890: JUMP v1a870(0x26c4)

    Begin block 0x26c4
    prev=[0x261b, 0x2672], succ=[0x26cb, 0x26cf]
    =================================
    0x26c4_0x0: v26c4_0 = PHI v266c, v26c3
    0x26c5: v26c5 = ISZERO v26c4_0
    0x26c6: v26c6 = ISZERO v26c5
    0x26c7: v26c7(0x26cf) = CONST 
    0x26ca: JUMPI v26c7(0x26cf), v26c6

    Begin block 0x26cb
    prev=[0x26c4], succ=[]
    =================================
    0x26cb: v26cb(0x0) = CONST 
    0x26ce: REVERT v26cb(0x0), v26cb(0x0)

    Begin block 0x26cf
    prev=[0x26c4], succ=[0xe13]
    =================================
    0x26d0: v26d0(0x0) = CONST 
    0x26d2: v26d2(0x10) = CONST 
    0x26d4: v26d4(0x0) = CONST 
    0x26d7: v26d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26ec: v26ec = AND v26d7(0xffffffffffffffffffffffffffffffffffffffff), ve03
    0x26ed: v26ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2702: v2702 = AND v26ed(0xffffffffffffffffffffffffffffffffffffffff), v26ec
    0x2704: MSTORE v26d4(0x0), v2702
    0x2705: v2705(0x20) = CONST 
    0x2707: v2707(0x20) = ADD v2705(0x20), v26d4(0x0)
    0x270a: MSTORE v2707(0x20), v26d2(0x10)
    0x270b: v270b(0x20) = CONST 
    0x270d: v270d(0x40) = ADD v270b(0x20), v2707(0x20)
    0x270e: v270e(0x0) = CONST 
    0x2710: v2710 = SHA3 v270e(0x0), v270d(0x40)
    0x2711: v2711(0x0) = CONST 
    0x2713: v2713(0x100) = CONST 
    0x2716: v2716(0x1) = EXP v2713(0x100), v2711(0x0)
    0x2718: v2718 = SLOAD v2710
    0x271a: v271a(0xff) = CONST 
    0x271c: v271c(0xff) = MUL v271a(0xff), v2716(0x1)
    0x271d: v271d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v271c(0xff)
    0x271e: v271e = AND v271d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2718
    0x2721: v2721(0x1) = ISZERO v26d0(0x0)
    0x2722: v2722(0x0) = ISZERO v2721(0x1)
    0x2723: v2723(0x0) = MUL v2722(0x0), v2716(0x1)
    0x2724: v2724 = OR v2723(0x0), v271e
    0x2726: SSTORE v2710, v2724
    0x2729: JUMP vde0(0xe13)

    Begin block 0xe13
    prev=[0x26cf], succ=[]
    =================================
    0xe14: STOP 

}

function 0xe30(ve30arg0, ve30arg1, ve30arg2) private {
    Begin block 0xe30
    prev=[], succ=[0xe42, 0xe51]
    =================================
    0xe31: ve31(0x0) = CONST 
    0xe36: ve36 = MUL ve30arg1, ve30arg0
    0xe39: ve39(0x0) = CONST 
    0xe3c: ve3c = EQ ve30arg1, ve39(0x0)
    0xe3e: ve3e(0xe51) = CONST 
    0xe41: JUMPI ve3e(0xe51), ve3c

    Begin block 0xe42
    prev=[0xe30], succ=[0xe4d, 0xe4e]
    =================================
    0xe47: ve47 = ISZERO ve30arg1
    0xe48: ve48 = ISZERO ve47
    0xe49: ve49(0xe4e) = CONST 
    0xe4c: JUMPI ve49(0xe4e), ve48

    Begin block 0xe4d
    prev=[0xe42], succ=[]
    =================================
    0xe4d: THROW 

    Begin block 0xe4e
    prev=[0xe42], succ=[0xe51]
    =================================
    0xe4f: ve4f = DIV ve36, ve30arg1
    0xe50: ve50 = EQ ve4f, ve30arg0
    0xae70: vae70(0xe51) = CONST 
    0xae90: JUMP vae70(0xe51)

    Begin block 0xe51
    prev=[0xe30, 0xe4e], succ=[0xe58, 0xe5c]
    =================================
    0xe51_0x0: ve51_0 = PHI ve3c, ve50
    0xe52: ve52 = ISZERO ve51_0
    0xe53: ve53 = ISZERO ve52
    0xe54: ve54(0xe5c) = CONST 
    0xe57: JUMPI ve54(0xe5c), ve53

    Begin block 0xe58
    prev=[0xe51], succ=[]
    =================================
    0xe58: ve58(0x0) = CONST 
    0xe5b: REVERT ve58(0x0), ve58(0x0)

    Begin block 0xe5c
    prev=[0xe51], succ=[]
    =================================
    0xe65: RETURNPRIVATE ve30arg2, ve36

}

function 0xe66(ve66arg0, ve66arg1, ve66arg2) private {
    Begin block 0xe66
    prev=[], succ=[0xe73, 0xe77]
    =================================
    0xe67: ve67(0x0) = CONST 
    0xe6b: ve6b = GT ve66arg0, ve66arg1
    0xe6c: ve6c = ISZERO ve6b
    0xe6d: ve6d = ISZERO ve6c
    0xe6e: ve6e = ISZERO ve6d
    0xe6f: ve6f(0xe77) = CONST 
    0xe72: JUMPI ve6f(0xe77), ve6e

    Begin block 0xe73
    prev=[0xe66], succ=[]
    =================================
    0xe73: ve73(0x0) = CONST 
    0xe76: REVERT ve73(0x0), ve73(0x0)

    Begin block 0xe77
    prev=[0xe66], succ=[]
    =================================
    0xe7a: ve7a = SUB ve66arg1, ve66arg0
    0xe81: RETURNPRIVATE ve66arg2, ve7a

}

function 0xe82(ve82arg0, ve82arg1, ve82arg2) private {
    Begin block 0xe82
    prev=[], succ=[0xe990xe82, 0xe950xe82]
    =================================
    0xe83: ve83(0x0) = CONST 
    0xe88: ve88 = ADD ve82arg1, ve82arg0
    0xe8d: ve8d = LT ve88, ve82arg1
    0xe8e: ve8e = ISZERO ve8d
    0xe8f: ve8f = ISZERO ve8e
    0xe90: ve90 = ISZERO ve8f
    0xe91: ve91(0xe99) = CONST 
    0xe94: JUMPI ve91(0xe99), ve90

    Begin block 0xe990xe82
    prev=[0xe82], succ=[]
    =================================
    0xea20xe82: RETURNPRIVATE ve82arg2, ve88

    Begin block 0xe950xe82
    prev=[0xe82], succ=[]
    =================================
    0xe950xe82: ve82e95(0x0) = CONST 
    0xe980xe82: REVERT ve82e95(0x0), ve82e95(0x0)

}

function 0xea3(vea3arg0) private {
    Begin block 0xea3
    prev=[], succ=[0xef3, 0x36540]
    =================================
    0xea4: vea4(0x0) = CONST 
    0xea7: vea7 = SLOAD vea4(0x0)
    0xea8: vea8(0x1) = CONST 
    0xeab: veab(0x1) = CONST 
    0xead: vead = AND veab(0x1), vea7
    0xeae: veae = ISZERO vead
    0xeaf: veaf(0x100) = CONST 
    0xeb2: veb2 = MUL veaf(0x100), veae
    0xeb3: veb3 = SUB veb2, vea8(0x1)
    0xeb4: veb4 = AND veb3, vea7
    0xeb5: veb5(0x2) = CONST 
    0xeb8: veb8 = DIV veb4, veb5(0x2)
    0xeba: veba(0x1f) = CONST 
    0xebc: vebc = ADD veba(0x1f), veb8
    0xebd: vebd(0x20) = CONST 
    0xec1: vec1 = DIV vebc, vebd(0x20)
    0xec2: vec2 = MUL vec1, vebd(0x20)
    0xec3: vec3(0x20) = CONST 
    0xec5: vec5 = ADD vec3(0x20), vec2
    0xec6: vec6(0x40) = CONST 
    0xec8: vec8 = MLOAD vec6(0x40)
    0xecb: vecb = ADD vec8, vec5
    0xecc: vecc(0x40) = CONST 
    0xece: MSTORE vecc(0x40), vecb
    0xed5: MSTORE vec8, veb8
    0xed6: ved6(0x20) = CONST 
    0xed8: ved8 = ADD ved6(0x20), vec8
    0xedb: vedb = SLOAD vea4(0x0)
    0xedc: vedc(0x1) = CONST 
    0xedf: vedf(0x1) = CONST 
    0xee1: vee1 = AND vedf(0x1), vedb
    0xee2: vee2 = ISZERO vee1
    0xee3: vee3(0x100) = CONST 
    0xee6: vee6 = MUL vee3(0x100), vee2
    0xee7: vee7 = SUB vee6, vedc(0x1)
    0xee8: vee8 = AND vee7, vedb
    0xee9: vee9(0x2) = CONST 
    0xeec: veec = DIV vee8, vee9(0x2)
    0xeee: veee = ISZERO veec
    0xeef: veef(0x36540) = CONST 
    0xef2: JUMPI veef(0x36540), veee

    Begin block 0xef3
    prev=[0xea3], succ=[0xefb, 0xf0e]
    =================================
    0xef4: vef4(0x1f) = CONST 
    0xef6: vef6 = LT vef4(0x1f), veec
    0xef7: vef7(0xf0e) = CONST 
    0xefa: JUMPI vef7(0xf0e), vef6

    Begin block 0xefb
    prev=[0xef3], succ=[0x36567]
    =================================
    0xefb: vefb(0x100) = CONST 
    0xf00: vf00 = SLOAD vea4(0x0)
    0xf01: vf01 = DIV vf00, vefb(0x100)
    0xf02: vf02 = MUL vf01, vefb(0x100)
    0xf04: MSTORE ved8, vf02
    0xf06: vf06(0x20) = CONST 
    0xf08: vf08 = ADD vf06(0x20), ved8
    0xf0a: vf0a(0x36567) = CONST 
    0xf0d: JUMP vf0a(0x36567)

    Begin block 0x36567
    prev=[0xefb], succ=[]
    =================================
    0x3656e: RETURNPRIVATE vea3arg0, vec8, vea3arg0

    Begin block 0xf0e
    prev=[0xef3], succ=[0xf1c]
    =================================
    0xf10: vf10 = ADD ved8, veec
    0xf13: vf13(0x0) = CONST 
    0xf15: MSTORE vf13(0x0), vea4(0x0)
    0xf16: vf16(0x20) = CONST 
    0xf18: vf18(0x0) = CONST 
    0xf1a: vf1a = SHA3 vf18(0x0), vf16(0x20)
    0xb870: vb870(0xf1c) = CONST 
    0xb890: JUMP vb870(0xf1c)

    Begin block 0xf1c
    prev=[0xf0e, 0xf1c], succ=[0xf1c, 0xf30]
    =================================
    0xf1c_0x0: vf1c_0 = PHI ved8, vf28
    0xf1c_0x1: vf1c_1 = PHI vf1a, vf24
    0xf1e: vf1e = SLOAD vf1c_1
    0xf20: MSTORE vf1c_0, vf1e
    0xf22: vf22(0x1) = CONST 
    0xf24: vf24 = ADD vf22(0x1), vf1c_1
    0xf26: vf26(0x20) = CONST 
    0xf28: vf28 = ADD vf26(0x20), vf1c_0
    0xf2b: vf2b = GT vf10, vf28
    0xf2c: vf2c(0xf1c) = CONST 
    0xf2f: JUMPI vf2c(0xf1c), vf2b

    Begin block 0xf30
    prev=[0xf1c], succ=[0x5c46f]
    =================================
    0xf32: vf32 = SUB vf28, vf10
    0xf33: vf33(0x1f) = CONST 
    0xf35: vf35 = AND vf33(0x1f), vf32
    0xf37: vf37 = ADD vf10, vf35
    0xc270: vc270(0x5c46f) = CONST 
    0xc290: JUMP vc270(0x5c46f)

    Begin block 0x5c46f
    prev=[0xf30], succ=[]
    =================================
    0x5c476: RETURNPRIVATE vea3arg0, vec8, vea3arg0

    Begin block 0x36540
    prev=[0xea3], succ=[]
    =================================
    0x36547: RETURNPRIVATE vea3arg0, vec8, vea3arg0

}

