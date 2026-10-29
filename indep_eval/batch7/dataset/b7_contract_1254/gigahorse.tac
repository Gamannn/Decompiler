// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1254
// Public functions (41):
//   DEV_TEAM_HOLDER()  [0x1ca4399b]
//   DEV_TEAM_STAKE()  [0x150a0]
//   DIVISOR_STAKE()  [0x3f423afe]
//   EARLY_CONTRIBUTION_DURATION()  [0x67198207]
//   FOUNDATION_HOLDER()  [0x23967d78]
//   FOUNDATION_STAKE()  [0x8d6cd879]
//   MAX_CONTRIBUTION_DURATION()  [0xe9d8d3d7]
//   MAX_OPEN_SOLD()  [0x2f86f2ee]
//   MINERS_HOLDER()  [0x8261c4c7]
//   MINERS_STAKE()  [0xed0b01cf]
//   OPEN_SALE_STAKE()  [0x91aadff6]
//   PRESALE_HOLDER()  [0xca75b954]
//   PRESALE_RESERVERED_AMOUNT()  [0x74aa9e2c]
//   PRICE_RATE_FIRST()  [0xbdf75a6a]
//   PRICE_RATE_LAST()  [0xdbf19cb]
//   PRICE_RATE_SECOND()  [0x773ef38e]
//   WAN_TOTAL_SUPPLY()  [0xb6d8f59d]
//   acceptOwnership()  [0x79ba5097]
//   buyWanCoin(address)  [0xdf4ebd9d]
//   changeOwner(address)  [0xa6f9dae1]
//   changeWalletAddress(address)  [0xec8edf7a]
//   claimTokens(address)  [0xdf8de3e7]
//   earlyReserveBeginTime()  [0xef80c53a]
//   earlyUserQuotas(address)  [0x3da3b272]
//   endTime()  [0x3197cbb6]
//   fullWhiteList(address)  [0xfcdbe6df]
//   halt()  [0x5ed7ca5b]
//   halted()  [0xb9b8af0b]
//   newOwner()  [0xd4ee1d90]
//   normalBuyLimit()  [0x15c8d628]
//   openSoldTokens()  [0xb2450b15]
//   owner()  [0x8da5cb5b]
//   priceRate()  [0xceb791d9]
//   saleNotEnd()  [0x4f93995d]
//   setEarlyWhitelistQuotas(address[],uint256,uint256)  [0x72ce64f]
//   setLaterWhiteList(address[],uint256)  [0x85f77693]
//   setNormalBuyLimit(uint256)  [0x40a50a5e]
//   startTime()  [0x78e97925]
//   unHalt()  [0x76865eea]
//   wanToken()  [0x847e27d9]
//   wanport()  [0x7f0bd881]
// Storage (13 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x8_0_0]
//   slot 0x8, bytes 1-20, width 20 bytes (address-sized)   [stor0x8_1_20]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x1dc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x1dc) = CONST 
    0xa: JUMPI v7(0x1dc), v6

    Begin block 0xb
    prev=[0x0], succ=[0x24, 0x271314]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x150a0) = CONST 
    0x1f: v1f = EQ v19, v1a(0x150a0)
    0x257914: v257914(0x271314) = CONST 
    0x257934: JUMPI v257914(0x271314), v1f

    Begin block 0x24
    prev=[0xb], succ=[0x2f, 0x271d14]
    =================================
    0x25: v25(0x72ce64f) = CONST 
    0x2a: v2a = EQ v25(0x72ce64f), v19
    0x258314: v258314(0x271d14) = CONST 
    0x258334: JUMPI v258314(0x271d14), v2a

    Begin block 0x2f
    prev=[0x24], succ=[0x3a, 0x272714]
    =================================
    0x30: v30(0xdbf19cb) = CONST 
    0x35: v35 = EQ v30(0xdbf19cb), v19
    0x258d14: v258d14(0x272714) = CONST 
    0x258d34: JUMPI v258d14(0x272714), v35

    Begin block 0x3a
    prev=[0x2f], succ=[0x45, 0x273114]
    =================================
    0x3b: v3b(0x15c8d628) = CONST 
    0x40: v40 = EQ v3b(0x15c8d628), v19
    0x259714: v259714(0x273114) = CONST 
    0x259734: JUMPI v259714(0x273114), v40

    Begin block 0x45
    prev=[0x3a], succ=[0x50, 0x273b14]
    =================================
    0x46: v46(0x1ca4399b) = CONST 
    0x4b: v4b = EQ v46(0x1ca4399b), v19
    0x25a114: v25a114(0x273b14) = CONST 
    0x25a134: JUMPI v25a114(0x273b14), v4b

    Begin block 0x50
    prev=[0x45], succ=[0x5b, 0x274514]
    =================================
    0x51: v51(0x23967d78) = CONST 
    0x56: v56 = EQ v51(0x23967d78), v19
    0x25ab14: v25ab14(0x274514) = CONST 
    0x25ab34: JUMPI v25ab14(0x274514), v56

    Begin block 0x5b
    prev=[0x50], succ=[0x66, 0x274f14]
    =================================
    0x5c: v5c(0x2f86f2ee) = CONST 
    0x61: v61 = EQ v5c(0x2f86f2ee), v19
    0x25b514: v25b514(0x274f14) = CONST 
    0x25b534: JUMPI v25b514(0x274f14), v61

    Begin block 0x66
    prev=[0x5b], succ=[0x71, 0x275914]
    =================================
    0x67: v67(0x3197cbb6) = CONST 
    0x6c: v6c = EQ v67(0x3197cbb6), v19
    0x25bf14: v25bf14(0x275914) = CONST 
    0x25bf34: JUMPI v25bf14(0x275914), v6c

    Begin block 0x71
    prev=[0x66], succ=[0x7c, 0x276314]
    =================================
    0x72: v72(0x3da3b272) = CONST 
    0x77: v77 = EQ v72(0x3da3b272), v19
    0x25c914: v25c914(0x276314) = CONST 
    0x25c934: JUMPI v25c914(0x276314), v77

    Begin block 0x7c
    prev=[0x71], succ=[0x87, 0x276d14]
    =================================
    0x7d: v7d(0x3f423afe) = CONST 
    0x82: v82 = EQ v7d(0x3f423afe), v19
    0x25d314: v25d314(0x276d14) = CONST 
    0x25d334: JUMPI v25d314(0x276d14), v82

    Begin block 0x87
    prev=[0x7c], succ=[0x92, 0x277714]
    =================================
    0x88: v88(0x40a50a5e) = CONST 
    0x8d: v8d = EQ v88(0x40a50a5e), v19
    0x25dd14: v25dd14(0x277714) = CONST 
    0x25dd34: JUMPI v25dd14(0x277714), v8d

    Begin block 0x92
    prev=[0x87], succ=[0x9d, 0x278114]
    =================================
    0x93: v93(0x4f93995d) = CONST 
    0x98: v98 = EQ v93(0x4f93995d), v19
    0x25e714: v25e714(0x278114) = CONST 
    0x25e734: JUMPI v25e714(0x278114), v98

    Begin block 0x9d
    prev=[0x92], succ=[0xa8, 0x278b14]
    =================================
    0x9e: v9e(0x5ed7ca5b) = CONST 
    0xa3: va3 = EQ v9e(0x5ed7ca5b), v19
    0x25f114: v25f114(0x278b14) = CONST 
    0x25f134: JUMPI v25f114(0x278b14), va3

    Begin block 0xa8
    prev=[0x9d], succ=[0xb3, 0x279514]
    =================================
    0xa9: va9(0x67198207) = CONST 
    0xae: vae = EQ va9(0x67198207), v19
    0x25fb14: v25fb14(0x279514) = CONST 
    0x25fb34: JUMPI v25fb14(0x279514), vae

    Begin block 0xb3
    prev=[0xa8], succ=[0xbe, 0x279f14]
    =================================
    0xb4: vb4(0x74aa9e2c) = CONST 
    0xb9: vb9 = EQ vb4(0x74aa9e2c), v19
    0x260514: v260514(0x279f14) = CONST 
    0x260534: JUMPI v260514(0x279f14), vb9

    Begin block 0xbe
    prev=[0xb3], succ=[0xc9, 0x27a914]
    =================================
    0xbf: vbf(0x76865eea) = CONST 
    0xc4: vc4 = EQ vbf(0x76865eea), v19
    0x260f14: v260f14(0x27a914) = CONST 
    0x260f34: JUMPI v260f14(0x27a914), vc4

    Begin block 0xc9
    prev=[0xbe], succ=[0xd4, 0x27b314]
    =================================
    0xca: vca(0x773ef38e) = CONST 
    0xcf: vcf = EQ vca(0x773ef38e), v19
    0x261914: v261914(0x27b314) = CONST 
    0x261934: JUMPI v261914(0x27b314), vcf

    Begin block 0xd4
    prev=[0xc9], succ=[0xdf, 0x27bd14]
    =================================
    0xd5: vd5(0x78e97925) = CONST 
    0xda: vda = EQ vd5(0x78e97925), v19
    0x262314: v262314(0x27bd14) = CONST 
    0x262334: JUMPI v262314(0x27bd14), vda

    Begin block 0xdf
    prev=[0xd4], succ=[0xea, 0x27c714]
    =================================
    0xe0: ve0(0x79ba5097) = CONST 
    0xe5: ve5 = EQ ve0(0x79ba5097), v19
    0x262d14: v262d14(0x27c714) = CONST 
    0x262d34: JUMPI v262d14(0x27c714), ve5

    Begin block 0xea
    prev=[0xdf], succ=[0xf5, 0x27d114]
    =================================
    0xeb: veb(0x7f0bd881) = CONST 
    0xf0: vf0 = EQ veb(0x7f0bd881), v19
    0x263714: v263714(0x27d114) = CONST 
    0x263734: JUMPI v263714(0x27d114), vf0

    Begin block 0xf5
    prev=[0xea], succ=[0x100, 0x27db14]
    =================================
    0xf6: vf6(0x8261c4c7) = CONST 
    0xfb: vfb = EQ vf6(0x8261c4c7), v19
    0x264114: v264114(0x27db14) = CONST 
    0x264134: JUMPI v264114(0x27db14), vfb

    Begin block 0x100
    prev=[0xf5], succ=[0x10b, 0x27e514]
    =================================
    0x101: v101(0x847e27d9) = CONST 
    0x106: v106 = EQ v101(0x847e27d9), v19
    0x264b14: v264b14(0x27e514) = CONST 
    0x264b34: JUMPI v264b14(0x27e514), v106

    Begin block 0x10b
    prev=[0x100], succ=[0x116, 0x27ef14]
    =================================
    0x10c: v10c(0x85f77693) = CONST 
    0x111: v111 = EQ v10c(0x85f77693), v19
    0x265514: v265514(0x27ef14) = CONST 
    0x265534: JUMPI v265514(0x27ef14), v111

    Begin block 0x116
    prev=[0x10b], succ=[0x121, 0x27f914]
    =================================
    0x117: v117(0x8d6cd879) = CONST 
    0x11c: v11c = EQ v117(0x8d6cd879), v19
    0x265f14: v265f14(0x27f914) = CONST 
    0x265f34: JUMPI v265f14(0x27f914), v11c

    Begin block 0x121
    prev=[0x116], succ=[0x12c, 0x280314]
    =================================
    0x122: v122(0x8da5cb5b) = CONST 
    0x127: v127 = EQ v122(0x8da5cb5b), v19
    0x266914: v266914(0x280314) = CONST 
    0x266934: JUMPI v266914(0x280314), v127

    Begin block 0x12c
    prev=[0x121], succ=[0x137, 0x280d14]
    =================================
    0x12d: v12d(0x91aadff6) = CONST 
    0x132: v132 = EQ v12d(0x91aadff6), v19
    0x267314: v267314(0x280d14) = CONST 
    0x267334: JUMPI v267314(0x280d14), v132

    Begin block 0x137
    prev=[0x12c], succ=[0x142, 0x281714]
    =================================
    0x138: v138(0xa6f9dae1) = CONST 
    0x13d: v13d = EQ v138(0xa6f9dae1), v19
    0x267d14: v267d14(0x281714) = CONST 
    0x267d34: JUMPI v267d14(0x281714), v13d

    Begin block 0x142
    prev=[0x137], succ=[0x14d, 0x282114]
    =================================
    0x143: v143(0xb2450b15) = CONST 
    0x148: v148 = EQ v143(0xb2450b15), v19
    0x268714: v268714(0x282114) = CONST 
    0x268734: JUMPI v268714(0x282114), v148

    Begin block 0x14d
    prev=[0x142], succ=[0x158, 0x282b14]
    =================================
    0x14e: v14e(0xb6d8f59d) = CONST 
    0x153: v153 = EQ v14e(0xb6d8f59d), v19
    0x269114: v269114(0x282b14) = CONST 
    0x269134: JUMPI v269114(0x282b14), v153

    Begin block 0x158
    prev=[0x14d], succ=[0x163, 0x283514]
    =================================
    0x159: v159(0xb9b8af0b) = CONST 
    0x15e: v15e = EQ v159(0xb9b8af0b), v19
    0x269b14: v269b14(0x283514) = CONST 
    0x269b34: JUMPI v269b14(0x283514), v15e

    Begin block 0x163
    prev=[0x158], succ=[0x16e, 0x283f14]
    =================================
    0x164: v164(0xbdf75a6a) = CONST 
    0x169: v169 = EQ v164(0xbdf75a6a), v19
    0x26a514: v26a514(0x283f14) = CONST 
    0x26a534: JUMPI v26a514(0x283f14), v169

    Begin block 0x16e
    prev=[0x163], succ=[0x179, 0x284914]
    =================================
    0x16f: v16f(0xca75b954) = CONST 
    0x174: v174 = EQ v16f(0xca75b954), v19
    0x26af14: v26af14(0x284914) = CONST 
    0x26af34: JUMPI v26af14(0x284914), v174

    Begin block 0x179
    prev=[0x16e], succ=[0x184, 0x285314]
    =================================
    0x17a: v17a(0xceb791d9) = CONST 
    0x17f: v17f = EQ v17a(0xceb791d9), v19
    0x26b914: v26b914(0x285314) = CONST 
    0x26b934: JUMPI v26b914(0x285314), v17f

    Begin block 0x184
    prev=[0x179], succ=[0x18f, 0x285d14]
    =================================
    0x185: v185(0xd4ee1d90) = CONST 
    0x18a: v18a = EQ v185(0xd4ee1d90), v19
    0x26c314: v26c314(0x285d14) = CONST 
    0x26c334: JUMPI v26c314(0x285d14), v18a

    Begin block 0x18f
    prev=[0x184], succ=[0x19a, 0x286714]
    =================================
    0x190: v190(0xdf4ebd9d) = CONST 
    0x195: v195 = EQ v190(0xdf4ebd9d), v19
    0x26cd14: v26cd14(0x286714) = CONST 
    0x26cd34: JUMPI v26cd14(0x286714), v195

    Begin block 0x19a
    prev=[0x18f], succ=[0x1a5, 0x287114]
    =================================
    0x19b: v19b(0xdf8de3e7) = CONST 
    0x1a0: v1a0 = EQ v19b(0xdf8de3e7), v19
    0x26d714: v26d714(0x287114) = CONST 
    0x26d734: JUMPI v26d714(0x287114), v1a0

    Begin block 0x1a5
    prev=[0x19a], succ=[0x1b0, 0x287b14]
    =================================
    0x1a6: v1a6(0xe9d8d3d7) = CONST 
    0x1ab: v1ab = EQ v1a6(0xe9d8d3d7), v19
    0x26e114: v26e114(0x287b14) = CONST 
    0x26e134: JUMPI v26e114(0x287b14), v1ab

    Begin block 0x1b0
    prev=[0x1a5], succ=[0x1bb, 0x288514]
    =================================
    0x1b1: v1b1(0xec8edf7a) = CONST 
    0x1b6: v1b6 = EQ v1b1(0xec8edf7a), v19
    0x26eb14: v26eb14(0x288514) = CONST 
    0x26eb34: JUMPI v26eb14(0x288514), v1b6

    Begin block 0x1bb
    prev=[0x1b0], succ=[0x1c6, 0x288f14]
    =================================
    0x1bc: v1bc(0xed0b01cf) = CONST 
    0x1c1: v1c1 = EQ v1bc(0xed0b01cf), v19
    0x26f514: v26f514(0x288f14) = CONST 
    0x26f534: JUMPI v26f514(0x288f14), v1c1

    Begin block 0x1c6
    prev=[0x1bb], succ=[0x1d1, 0x289914]
    =================================
    0x1c7: v1c7(0xef80c53a) = CONST 
    0x1cc: v1cc = EQ v1c7(0xef80c53a), v19
    0x26ff14: v26ff14(0x289914) = CONST 
    0x26ff34: JUMPI v26ff14(0x289914), v1cc

    Begin block 0x1d1
    prev=[0x1c6], succ=[0x1dc, 0x28a314]
    =================================
    0x1d2: v1d2(0xfcdbe6df) = CONST 
    0x1d7: v1d7 = EQ v1d2(0xfcdbe6df), v19
    0x270914: v270914(0x28a314) = CONST 
    0x270934: JUMPI v270914(0x28a314), v1d7

    Begin block 0x1dc
    prev=[0x0, 0x1d1], succ=[0x4a968]
    =================================
    0x1dd: v1dd(0x4a968) = CONST 
    0x2484: v2484(0x1e0) = CONST 
    0x24a4: CALLPRIVATE v2484(0x1e0), v1dd(0x4a968)

    Begin block 0x4a968
    prev=[0x1dc], succ=[]
    =================================
    0x4a969: STOP 

    Begin block 0x28a314
    prev=[0x1d1], succ=[]
    =================================
    0x28a334: v28a334(0x832) = CONST 
    0x28a354: CALLPRIVATE v28a334(0x832)

    Begin block 0x289914
    prev=[0x1c6], succ=[]
    =================================
    0x289934: v289934(0x80d) = CONST 
    0x289954: CALLPRIVATE v289934(0x80d)

    Begin block 0x288f14
    prev=[0x1bb], succ=[]
    =================================
    0x288f34: v288f34(0x7e8) = CONST 
    0x288f54: CALLPRIVATE v288f34(0x7e8)

    Begin block 0x288514
    prev=[0x1b0], succ=[]
    =================================
    0x288534: v288534(0x7c7) = CONST 
    0x288554: CALLPRIVATE v288534(0x7c7)

    Begin block 0x287b14
    prev=[0x1a5], succ=[]
    =================================
    0x287b34: v287b34(0x7a2) = CONST 
    0x287b54: CALLPRIVATE v287b34(0x7a2)

    Begin block 0x287114
    prev=[0x19a], succ=[]
    =================================
    0x287134: v287134(0x781) = CONST 
    0x287154: CALLPRIVATE v287134(0x781)

    Begin block 0x286714
    prev=[0x18f], succ=[]
    =================================
    0x286734: v286734(0x759) = CONST 
    0x286754: CALLPRIVATE v286734(0x759)

    Begin block 0x285d14
    prev=[0x184], succ=[]
    =================================
    0x285d34: v285d34(0x72a) = CONST 
    0x285d54: CALLPRIVATE v285d34(0x72a)

    Begin block 0x285314
    prev=[0x179], succ=[]
    =================================
    0x285334: v285334(0x705) = CONST 
    0x285354: CALLPRIVATE v285334(0x705)

    Begin block 0x284914
    prev=[0x16e], succ=[]
    =================================
    0x284934: v284934(0x6d6) = CONST 
    0x284954: CALLPRIVATE v284934(0x6d6)

    Begin block 0x283f14
    prev=[0x163], succ=[]
    =================================
    0x283f34: v283f34(0x6b1) = CONST 
    0x283f54: CALLPRIVATE v283f34(0x6b1)

    Begin block 0x283514
    prev=[0x158], succ=[]
    =================================
    0x283534: v283534(0x68a) = CONST 
    0x283554: CALLPRIVATE v283534(0x68a)

    Begin block 0x282b14
    prev=[0x14d], succ=[]
    =================================
    0x282b34: v282b34(0x665) = CONST 
    0x282b54: CALLPRIVATE v282b34(0x665)

    Begin block 0x282114
    prev=[0x142], succ=[]
    =================================
    0x282134: v282134(0x640) = CONST 
    0x282154: CALLPRIVATE v282134(0x640)

    Begin block 0x281714
    prev=[0x137], succ=[]
    =================================
    0x281734: v281734(0x61f) = CONST 
    0x281754: CALLPRIVATE v281734(0x61f)

    Begin block 0x280d14
    prev=[0x12c], succ=[]
    =================================
    0x280d34: v280d34(0x5fa) = CONST 
    0x280d54: CALLPRIVATE v280d34(0x5fa)

    Begin block 0x280314
    prev=[0x121], succ=[]
    =================================
    0x280334: v280334(0x5cb) = CONST 
    0x280354: CALLPRIVATE v280334(0x5cb)

    Begin block 0x27f914
    prev=[0x116], succ=[]
    =================================
    0x27f934: v27f934(0x5a6) = CONST 
    0x27f954: CALLPRIVATE v27f934(0x5a6)

    Begin block 0x27ef14
    prev=[0x10b], succ=[]
    =================================
    0x27ef34: v27ef34(0x553) = CONST 
    0x27ef54: CALLPRIVATE v27ef34(0x553)

    Begin block 0x27e514
    prev=[0x100], succ=[]
    =================================
    0x27e534: v27e534(0x524) = CONST 
    0x27e554: CALLPRIVATE v27e534(0x524)

    Begin block 0x27db14
    prev=[0xf5], succ=[]
    =================================
    0x27db34: v27db34(0x4f5) = CONST 
    0x27db54: CALLPRIVATE v27db34(0x4f5)

    Begin block 0x27d114
    prev=[0xea], succ=[]
    =================================
    0x27d134: v27d134(0x4c6) = CONST 
    0x27d154: CALLPRIVATE v27d134(0x4c6)

    Begin block 0x27c714
    prev=[0xdf], succ=[]
    =================================
    0x27c734: v27c734(0x4b1) = CONST 
    0x27c754: CALLPRIVATE v27c734(0x4b1)

    Begin block 0x27bd14
    prev=[0xd4], succ=[]
    =================================
    0x27bd34: v27bd34(0x48c) = CONST 
    0x27bd54: CALLPRIVATE v27bd34(0x48c)

    Begin block 0x27b314
    prev=[0xc9], succ=[]
    =================================
    0x27b334: v27b334(0x467) = CONST 
    0x27b354: CALLPRIVATE v27b334(0x467)

    Begin block 0x27a914
    prev=[0xbe], succ=[]
    =================================
    0x27a934: v27a934(0x452) = CONST 
    0x27a954: CALLPRIVATE v27a934(0x452)

    Begin block 0x279f14
    prev=[0xb3], succ=[]
    =================================
    0x279f34: v279f34(0x42d) = CONST 
    0x279f54: CALLPRIVATE v279f34(0x42d)

    Begin block 0x279514
    prev=[0xa8], succ=[]
    =================================
    0x279534: v279534(0x408) = CONST 
    0x279554: CALLPRIVATE v279534(0x408)

    Begin block 0x278b14
    prev=[0x9d], succ=[]
    =================================
    0x278b34: v278b34(0x3f3) = CONST 
    0x278b54: CALLPRIVATE v278b34(0x3f3)

    Begin block 0x278114
    prev=[0x92], succ=[]
    =================================
    0x278134: v278134(0x3cc) = CONST 
    0x278154: CALLPRIVATE v278134(0x3cc)

    Begin block 0x277714
    prev=[0x87], succ=[]
    =================================
    0x277734: v277734(0x3b4) = CONST 
    0x277754: CALLPRIVATE v277734(0x3b4)

    Begin block 0x276d14
    prev=[0x7c], succ=[]
    =================================
    0x276d34: v276d34(0x38f) = CONST 
    0x276d54: CALLPRIVATE v276d34(0x38f)

    Begin block 0x276314
    prev=[0x71], succ=[]
    =================================
    0x276334: v276334(0x35e) = CONST 
    0x276354: CALLPRIVATE v276334(0x35e)

    Begin block 0x275914
    prev=[0x66], succ=[]
    =================================
    0x275934: v275934(0x339) = CONST 
    0x275954: CALLPRIVATE v275934(0x339)

    Begin block 0x274f14
    prev=[0x5b], succ=[]
    =================================
    0x274f34: v274f34(0x314) = CONST 
    0x274f54: CALLPRIVATE v274f34(0x314)

    Begin block 0x274514
    prev=[0x50], succ=[]
    =================================
    0x274534: v274534(0x2e5) = CONST 
    0x274554: CALLPRIVATE v274534(0x2e5)

    Begin block 0x273b14
    prev=[0x45], succ=[]
    =================================
    0x273b34: v273b34(0x2b6) = CONST 
    0x273b54: CALLPRIVATE v273b34(0x2b6)

    Begin block 0x273114
    prev=[0x3a], succ=[]
    =================================
    0x273134: v273134(0x291) = CONST 
    0x273154: CALLPRIVATE v273134(0x291)

    Begin block 0x272714
    prev=[0x2f], succ=[]
    =================================
    0x272734: v272734(0x26c) = CONST 
    0x272754: CALLPRIVATE v272734(0x26c)

    Begin block 0x271d14
    prev=[0x24], succ=[]
    =================================
    0x271d34: v271d34(0x214) = CONST 
    0x271d54: CALLPRIVATE v271d34(0x214)

    Begin block 0x271314
    prev=[0xb], succ=[]
    =================================
    0x271334: v271334(0x1ef) = CONST 
    0x271354: CALLPRIVATE v271334(0x1ef)

}

function 0x102a(v102aarg0, v102aarg1, v102aarg2) private {
    Begin block 0x102a
    prev=[], succ=[0x1035, 0x1036]
    =================================
    0x102b: v102b(0x0) = CONST 
    0x102f: v102f = GT v102aarg0, v102aarg1
    0x1030: v1030 = ISZERO v102f
    0x1031: v1031(0x1036) = CONST 
    0x1034: JUMPI v1031(0x1036), v1030

    Begin block 0x1035
    prev=[0x102a], succ=[]
    =================================
    0x1035: THROW 

    Begin block 0x1036
    prev=[0x102a], succ=[0x103b]
    =================================
    0x103a: v103a = SUB v102aarg1, v102aarg0
    0x21884: v21884(0x103b) = CONST 
    0x218a4: JUMP v21884(0x103b)

    Begin block 0x103b
    prev=[0x1036], succ=[]
    =================================
    0x1040: RETURNPRIVATE v102aarg2, v103a

}

function 0x1041(v1041arg0, v1041arg1, v1041arg2, v1041arg3) private {
    Begin block 0x1041
    prev=[], succ=[0x104d, 0x1051]
    =================================
    0x1042: v1042(0x0) = CONST 
    0x1044: v1044 = CALLVALUE 
    0x1047: v1047 = LT v1044, v1041arg1
    0x1048: v1048 = ISZERO v1047
    0x1049: v1049(0x1051) = CONST 
    0x104c: JUMPI v1049(0x1051), v1048

    Begin block 0x104d
    prev=[0x1041], succ=[]
    =================================
    0x104d: v104d(0x0) = CONST 
    0x1050: REVERT v104d(0x0), v104d(0x0)

    Begin block 0x1051
    prev=[0x1041], succ=[0x105b, 0x1172]
    =================================
    0x1052: v1052(0x0) = CONST 
    0x1055: v1055 = GT v1041arg1, v1052(0x0)
    0x1056: v1056 = ISZERO v1055
    0x1057: v1057(0x1172) = CONST 
    0x105a: JUMPI v1057(0x1172), v1056

    Begin block 0x105b
    prev=[0x1051], succ=[0x10ba, 0x10be]
    =================================
    0x105b: v105b(0x8) = CONST 
    0x105d: v105d = SLOAD v105b(0x8)
    0x105e: v105e(0x100) = CONST 
    0x1062: v1062 = DIV v105d, v105e(0x100)
    0x1063: v1063(0x1) = CONST 
    0x1065: v1065(0xa0) = CONST 
    0x1067: v1067(0x2) = CONST 
    0x1069: v1069(0x10000000000000000000000000000000000000000) = EXP v1067(0x2), v1065(0xa0)
    0x106a: v106a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1069(0x10000000000000000000000000000000000000000), v1063(0x1)
    0x106b: v106b = AND v106a(0xffffffffffffffffffffffffffffffffffffffff), v1062
    0x106c: v106c(0x79c65068) = CONST 
    0x1073: v1073(0x0) = CONST 
    0x1075: v1075(0x40) = CONST 
    0x1077: v1077 = MLOAD v1075(0x40)
    0x1078: v1078(0x20) = CONST 
    0x107a: v107a = ADD v1078(0x20), v1077
    0x107b: MSTORE v107a, v1073(0x0)
    0x107c: v107c(0x40) = CONST 
    0x107e: v107e = MLOAD v107c(0x40)
    0x107f: v107f(0xe0) = CONST 
    0x1081: v1081(0x2) = CONST 
    0x1083: v1083(0x100000000000000000000000000000000000000000000000000000000) = EXP v1081(0x2), v107f(0xe0)
    0x1084: v1084(0xffffffff) = CONST 
    0x108a: v108a(0x79c65068) = AND v106c(0x79c65068), v1084(0xffffffff)
    0x108b: v108b(0x79c6506800000000000000000000000000000000000000000000000000000000) = MUL v108a(0x79c65068), v1083(0x100000000000000000000000000000000000000000000000000000000)
    0x108d: MSTORE v107e, v108b(0x79c6506800000000000000000000000000000000000000000000000000000000)
    0x108e: v108e(0x1) = CONST 
    0x1090: v1090(0xa0) = CONST 
    0x1092: v1092(0x2) = CONST 
    0x1094: v1094(0x10000000000000000000000000000000000000000) = EXP v1092(0x2), v1090(0xa0)
    0x1095: v1095(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1094(0x10000000000000000000000000000000000000000), v108e(0x1)
    0x1098: v1098 = AND v1041arg2, v1095(0xffffffffffffffffffffffffffffffffffffffff)
    0x1099: v1099(0x4) = CONST 
    0x109c: v109c = ADD v107e, v1099(0x4)
    0x109d: MSTORE v109c, v1098
    0x109e: v109e(0x24) = CONST 
    0x10a1: v10a1 = ADD v107e, v109e(0x24)
    0x10a2: MSTORE v10a1, v1041arg0
    0x10a3: v10a3(0x44) = CONST 
    0x10a5: v10a5 = ADD v10a3(0x44), v107e
    0x10a6: v10a6(0x20) = CONST 
    0x10a8: v10a8(0x40) = CONST 
    0x10aa: v10aa = MLOAD v10a8(0x40)
    0x10ad: v10ad = SUB v10a5, v10aa
    0x10af: v10af(0x0) = CONST 
    0x10b3: v10b3 = EXTCODESIZE v106b
    0x10b4: v10b4 = ISZERO v10b3
    0x10b5: v10b5 = ISZERO v10b4
    0x10b6: v10b6(0x10be) = CONST 
    0x10b9: JUMPI v10b6(0x10be), v10b5

    Begin block 0x10ba
    prev=[0x105b], succ=[]
    =================================
    0x10ba: v10ba(0x0) = CONST 
    0x10bd: REVERT v10ba(0x0), v10ba(0x0)

    Begin block 0x10be
    prev=[0x105b], succ=[0x10cb, 0x10cf]
    =================================
    0x10bf: v10bf(0x2c6) = CONST 
    0x10c2: v10c2 = GAS 
    0x10c3: v10c3 = SUB v10c2, v10bf(0x2c6)
    0x10c4: v10c4 = CALL v10c3, v106b, v10af(0x0), v10aa, v10ad, v10aa, v10a6(0x20)
    0x10c5: v10c5 = ISZERO v10c4
    0x10c6: v10c6 = ISZERO v10c5
    0x10c7: v10c7(0x10cf) = CONST 
    0x10ca: JUMPI v10c7(0x10cf), v10c6

    Begin block 0x10cb
    prev=[0x10be], succ=[]
    =================================
    0x10cb: v10cb(0x0) = CONST 
    0x10ce: REVERT v10cb(0x0), v10cb(0x0)

    Begin block 0x10cf
    prev=[0x10be], succ=[0x10e0, 0x10e4]
    =================================
    0x10d3: v10d3(0x40) = CONST 
    0x10d5: v10d5 = MLOAD v10d3(0x40)
    0x10d7: v10d7 = MLOAD v10d5
    0x10da: v10da = ISZERO v10d7
    0x10db: v10db = ISZERO v10da
    0x10dc: v10dc(0x10e4) = CONST 
    0x10df: JUMPI v10dc(0x10e4), v10db

    Begin block 0x10e0
    prev=[0x10cf], succ=[]
    =================================
    0x10e0: v10e0(0x0) = CONST 
    0x10e3: REVERT v10e0(0x0), v10e0(0x0)

    Begin block 0x10e4
    prev=[0x10cf], succ=[0x1113, 0x1117]
    =================================
    0x10e5: v10e5(0x3) = CONST 
    0x10e7: v10e7 = SLOAD v10e5(0x3)
    0x10e8: v10e8(0x1) = CONST 
    0x10ea: v10ea(0xa0) = CONST 
    0x10ec: v10ec(0x2) = CONST 
    0x10ee: v10ee(0x10000000000000000000000000000000000000000) = EXP v10ec(0x2), v10ea(0xa0)
    0x10ef: v10ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10ee(0x10000000000000000000000000000000000000000), v10e8(0x1)
    0x10f0: v10f0 = AND v10ef(0xffffffffffffffffffffffffffffffffffffffff), v10e7
    0x10f2: v10f2 = ISZERO v1041arg1
    0x10f3: v10f3(0x8fc) = CONST 
    0x10f6: v10f6 = MUL v10f3(0x8fc), v10f2
    0x10f8: v10f8(0x40) = CONST 
    0x10fa: v10fa = MLOAD v10f8(0x40)
    0x10fb: v10fb(0x0) = CONST 
    0x10fd: v10fd(0x40) = CONST 
    0x10ff: v10ff = MLOAD v10fd(0x40)
    0x1102: v1102 = SUB v10fa, v10ff
    0x1107: v1107 = CALL v10f6, v10f0, v1041arg1, v10ff, v1102, v10ff, v10fb(0x0)
    0x110d: v110d = ISZERO v1107
    0x110e: v110e = ISZERO v110d
    0x110f: v110f(0x1117) = CONST 
    0x1112: JUMPI v110f(0x1117), v110e

    Begin block 0x1113
    prev=[0x10e4], succ=[]
    =================================
    0x1113: v1113(0x0) = CONST 
    0x1116: REVERT v1113(0x0), v1113(0x0)

    Begin block 0x1117
    prev=[0x10e4], succ=[0x112a]
    =================================
    0x1118: v1118(0x7) = CONST 
    0x111a: v111a = SLOAD v1118(0x7)
    0x111b: v111b(0x112a) = CONST 
    0x1120: v1120(0xffffffff) = CONST 
    0x1125: v1125(0x1202) = CONST 
    0x1128: v1128(0x1202) = AND v1125(0x1202), v1120(0xffffffff)
    0x1129: v1129_0 = CALLPRIVATE v1128(0x1202), v1041arg0, v111a, v111b(0x112a)

    Begin block 0x112a
    prev=[0x1117], succ=[0x1172]
    =================================
    0x112b: v112b(0x7) = CONST 
    0x112d: SSTORE v112b(0x7), v1129_0
    0x112e: v112e(0x1) = CONST 
    0x1130: v1130(0xa0) = CONST 
    0x1132: v1132(0x2) = CONST 
    0x1134: v1134(0x10000000000000000000000000000000000000000) = EXP v1132(0x2), v1130(0xa0)
    0x1135: v1135(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1134(0x10000000000000000000000000000000000000000), v112e(0x1)
    0x1137: v1137 = AND v1041arg2, v1135(0xffffffffffffffffffffffffffffffffffffffff)
    0x1138: v1138(0xa3ed4207b1480804a4590a74f4b9cc310dc0fc839af8d10e2141ca3b72fd9348) = CONST 
    0x115b: v115b(0x40) = CONST 
    0x115d: v115d = MLOAD v115b(0x40)
    0x1160: MSTORE v115d, v1041arg1
    0x1161: v1161(0x20) = CONST 
    0x1164: v1164 = ADD v115d, v1161(0x20)
    0x1165: MSTORE v1164, v1041arg0
    0x1166: v1166(0x40) = CONST 
    0x116a: v116a = ADD v1166(0x40), v115d
    0x116c: v116c = MLOAD v1166(0x40)
    0x116f: v116f = SUB v116a, v116c
    0x1171: LOG2 v116c, v116f, v1138(0xa3ed4207b1480804a4590a74f4b9cc310dc0fc839af8d10e2141ca3b72fd9348), v1137
    0x22284: v22284(0x1172) = CONST 
    0x222a4: JUMP v22284(0x1172)

    Begin block 0x1172
    prev=[0x1051, 0x112a], succ=[0x1182]
    =================================
    0x1173: v1173(0x1182) = CONST 
    0x1176: v1176 = CALLVALUE 
    0x1178: v1178(0xffffffff) = CONST 
    0x117d: v117d(0x102a) = CONST 
    0x1180: v1180(0x102a) = AND v117d(0x102a), v1178(0xffffffff)
    0x1181: v1181_0 = CALLPRIVATE v1180(0x102a), v1041arg1, v1176, v1173(0x1182)

    Begin block 0x1182
    prev=[0x1172], succ=[0x118e, 0x97d70]
    =================================
    0x1185: v1185(0x0) = CONST 
    0x1188: v1188 = GT v1181_0, v1185(0x0)
    0x1189: v1189 = ISZERO v1188
    0x118a: v118a(0x97d70) = CONST 
    0x118d: JUMPI v118a(0x97d70), v1189

    Begin block 0x118e
    prev=[0x1182], succ=[0x11ba, 0x97d95]
    =================================
    0x118e: v118e(0x1) = CONST 
    0x1190: v1190(0xa0) = CONST 
    0x1192: v1192(0x2) = CONST 
    0x1194: v1194(0x10000000000000000000000000000000000000000) = EXP v1192(0x2), v1190(0xa0)
    0x1195: v1195(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1194(0x10000000000000000000000000000000000000000), v118e(0x1)
    0x1196: v1196 = CALLER 
    0x1197: v1197 = AND v1196, v1195(0xffffffffffffffffffffffffffffffffffffffff)
    0x1199: v1199 = ISZERO v1181_0
    0x119a: v119a(0x8fc) = CONST 
    0x119d: v119d = MUL v119a(0x8fc), v1199
    0x119f: v119f(0x40) = CONST 
    0x11a1: v11a1 = MLOAD v119f(0x40)
    0x11a2: v11a2(0x0) = CONST 
    0x11a4: v11a4(0x40) = CONST 
    0x11a6: v11a6 = MLOAD v11a4(0x40)
    0x11a9: v11a9 = SUB v11a1, v11a6
    0x11ae: v11ae = CALL v119d, v1197, v1181_0, v11a6, v11a9, v11a6, v11a2(0x0)
    0x11b4: v11b4 = ISZERO v11ae
    0x11b5: v11b5 = ISZERO v11b4
    0x11b6: v11b6(0x97d95) = CONST 
    0x11b9: JUMPI v11b6(0x97d95), v11b5

    Begin block 0x11ba
    prev=[0x118e], succ=[]
    =================================
    0x11ba: v11ba(0x0) = CONST 
    0x11bd: REVERT v11ba(0x0), v11ba(0x0)

    Begin block 0x97d95
    prev=[0x118e], succ=[]
    =================================
    0x97d9a: RETURNPRIVATE v1041arg3

    Begin block 0x97d70
    prev=[0x1182], succ=[]
    =================================
    0x97d75: RETURNPRIVATE v1041arg3

}

function 0x11c6(v11c6arg0, v11c6arg1) private {
    Begin block 0x11c6
    prev=[], succ=[0x11d3]
    =================================
    0x11c7: v11c7(0x0) = CONST 
    0x11ca: v11ca(0x0) = CONST 
    0x11cc: v11cc(0x11d3) = CONST 
    0x11cf: v11cf(0xd1e) = CONST 
    0x11d2: v11d2_0 = CALLPRIVATE v11cf(0xd1e), v11cc(0x11d3)

    Begin block 0x11d3
    prev=[0x11c6], succ=[0x11e2, 0x11e9]
    =================================
    0x11d4: v11d4 = CALLVALUE 
    0x11d6: v11d6 = MUL v11d2_0, v11d4
    0x11dd: v11dd = LT v11c6arg0, v11d6
    0x11de: v11de(0x11e9) = CONST 
    0x11e1: JUMPI v11de(0x11e9), v11dd

    Begin block 0x11e2
    prev=[0x11d3], succ=[0x97dba]
    =================================
    0x11e2: v11e2 = CALLVALUE 
    0x11e5: v11e5(0x97dba) = CONST 
    0x11e8: JUMP v11e5(0x97dba)

    Begin block 0x97dba
    prev=[0x11e2], succ=[0x12bb98]
    =================================
    0xbb643: vbb643(0x12bb98) = CONST 
    0xbb663: JUMP vbb643(0x12bb98)

    Begin block 0x12bb98
    prev=[0x97dba], succ=[]
    =================================
    0x12bb9d: RETURNPRIVATE v11c6arg1, v11d6, v11e2

    Begin block 0x11e9
    prev=[0x11d3], succ=[0x11f3, 0x11f4]
    =================================
    0x11ed: v11ed = ISZERO v11d2_0
    0x11ee: v11ee = ISZERO v11ed
    0x11ef: v11ef(0x11f4) = CONST 
    0x11f2: JUMPI v11ef(0x11f4), v11ee

    Begin block 0x11f3
    prev=[0x11e9], succ=[]
    =================================
    0x11f3: THROW 

    Begin block 0x11f4
    prev=[0x11e9], succ=[0xdb56e]
    =================================
    0x11f5: v11f5 = DIV v11c6arg0, v11d2_0
    0x24084: v24084(0xdb56e) = CONST 
    0x240a4: JUMP v24084(0xdb56e)

    Begin block 0xdb56e
    prev=[0x11f4], succ=[0x12bbe2]
    =================================
    0xfedf7: vfedf7(0x12bbe2) = CONST 
    0xfee17: JUMP vfedf7(0x12bbe2)

    Begin block 0x12bbe2
    prev=[0xdb56e], succ=[]
    =================================
    0x12bbe7: RETURNPRIVATE v11c6arg1, v11c6arg0, v11f5

}

function 0x1202(v1202arg0, v1202arg1, v1202arg2) private {
    Begin block 0x1202
    prev=[], succ=[0x1210, 0xbb683]
    =================================
    0x1203: v1203(0x0) = CONST 
    0x1207: v1207 = ADD v1202arg0, v1202arg1
    0x120a: v120a = LT v1207, v1202arg1
    0x120b: v120b = ISZERO v120a
    0x120c: v120c(0xbb683) = CONST 
    0x120f: JUMPI v120c(0xbb683), v120b

    Begin block 0x1210
    prev=[0x1202], succ=[]
    =================================
    0x1210: THROW 

    Begin block 0xbb683
    prev=[0x1202], succ=[0x12bc74]
    =================================
    0xdb4e8: vdb4e8(0x12bc74) = CONST 
    0xdb508: JUMP vdb4e8(0x12bc74)

    Begin block 0x12bc74
    prev=[0xbb683], succ=[]
    =================================
    0x12bc7a: RETURNPRIVATE v1202arg2, v1207

}

function 0x1e0(v1e0arg0) private {
    Begin block 0x1e0
    prev=[], succ=[0x1e9]
    =================================
    0x1e1: v1e1(0x1e9) = CONST 
    0x1e4: v1e4 = CALLER 
    0x1e5: v1e5(0x863) = CONST 
    0x1e8: v1e8_0 = CALLPRIVATE v1e5(0x863), v1e4, v1e1(0x1e9)

    Begin block 0x1e9
    prev=[0x1e0], succ=[0xdb528]
    =================================
    0x2e84: v2e84(0xdb528) = CONST 
    0x2ea4: JUMP v2e84(0xdb528)

    Begin block 0xdb528
    prev=[0x1e9], succ=[]
    =================================
    0xdb529: RETURNPRIVATE v1e0arg0

}

function DEV_TEAM_STAKE()() public {
    Begin block 0x1ef
    prev=[], succ=[0x1f6, 0x1fa]
    =================================
    0x1f0: v1f0 = CALLVALUE 
    0x1f1: v1f1 = ISZERO v1f0
    0x1f2: v1f2(0x1fa) = CONST 
    0x1f5: JUMPI v1f2(0x1fa), v1f1

    Begin block 0x1f6
    prev=[0x1ef], succ=[]
    =================================
    0x1f6: v1f6(0x0) = CONST 
    0x1f9: REVERT v1f6(0x0), v1f6(0x0)

    Begin block 0x1fa
    prev=[0x1ef], succ=[0x95d]
    =================================
    0x1fb: v1fb(0x4a989) = CONST 
    0x1fe: v1fe(0x95d) = CONST 
    0x201: JUMP v1fe(0x95d)

    Begin block 0x95d
    prev=[0x1fa], succ=[0x4a989]
    =================================
    0x95e: v95e(0xc8) = CONST 
    0x961: JUMP v1fb(0x4a989)

    Begin block 0x4a989
    prev=[0x95d], succ=[]
    =================================
    0x4a98a: v4a98a(0x40) = CONST 
    0x4a98c: v4a98c = MLOAD v4a98a(0x40)
    0x4a98f: MSTORE v4a98c, v95e(0xc8)
    0x4a990: v4a990(0x20) = CONST 
    0x4a992: v4a992 = ADD v4a990(0x20), v4a98c
    0x4a993: v4a993(0x40) = CONST 
    0x4a995: v4a995 = MLOAD v4a993(0x40)
    0x4a998: v4a998 = SUB v4a992, v4a995
    0x4a99a: RETURN v4a995, v4a998

}

function setEarlyWhitelistQuotas(address[],uint256,uint256)() public {
    Begin block 0x214
    prev=[], succ=[0x21b, 0x21f]
    =================================
    0x215: v215 = CALLVALUE 
    0x216: v216 = ISZERO v215
    0x217: v217(0x21f) = CONST 
    0x21a: JUMPI v217(0x21f), v216

    Begin block 0x21b
    prev=[0x214], succ=[]
    =================================
    0x21b: v21b(0x0) = CONST 
    0x21e: REVERT v21b(0x0), v21b(0x0)

    Begin block 0x21f
    prev=[0x214], succ=[0x4a9ba]
    =================================
    0x220: v220(0x4a9ba) = CONST 
    0x223: v223(0x4) = CONST 
    0x225: v225(0x24) = CONST 
    0x228: v228 = CALLDATALOAD v223(0x4)
    0x22b: v22b = ADD v228, v225(0x24)
    0x22e: v22e = ADD v223(0x4), v228
    0x22f: v22f = CALLDATALOAD v22e
    0x231: v231(0x20) = CONST 
    0x235: v235 = MUL v231(0x20), v22f
    0x236: v236 = ADD v235, v231(0x20)
    0x237: v237(0x40) = CONST 
    0x239: v239 = MLOAD v237(0x40)
    0x23c: v23c = ADD v239, v236
    0x23d: v23d(0x40) = CONST 
    0x23f: MSTORE v23d(0x40), v23c
    0x247: MSTORE v239, v22f
    0x248: v248(0x20) = CONST 
    0x24a: v24a = ADD v248(0x20), v239
    0x24d: v24d(0x20) = CONST 
    0x24f: v24f = MUL v24d(0x20), v22f
    0x253: CALLDATACOPY v24a, v22b, v24f
    0x25a: v25a = CALLDATALOAD v225(0x24)
    0x25c: v25c(0x20) = CONST 
    0x25e: v25e(0x44) = ADD v25c(0x20), v225(0x24)
    0x25f: v25f = CALLDATALOAD v25e(0x44)
    0x262: v262(0x962) = CONST 
    0x269: CALLPRIVATE v262(0x962), v25f, v25a, v239, v220(0x4a9ba)

    Begin block 0x4a9ba
    prev=[0x21f], succ=[]
    =================================
    0x4a9bb: STOP 

}

function PRICE_RATE_LAST()() public {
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
    prev=[0x26c], succ=[0xa26]
    =================================
    0x278: v278(0x4a9db) = CONST 
    0x27b: v27b(0xa26) = CONST 
    0x27e: JUMP v27b(0xa26)

    Begin block 0xa26
    prev=[0x277], succ=[0x4a9db]
    =================================
    0xa27: va27(0x2ee) = CONST 
    0xa2b: JUMP v278(0x4a9db)

    Begin block 0x4a9db
    prev=[0xa26], succ=[]
    =================================
    0x4a9dc: v4a9dc(0x40) = CONST 
    0x4a9de: v4a9de = MLOAD v4a9dc(0x40)
    0x4a9e1: MSTORE v4a9de, va27(0x2ee)
    0x4a9e2: v4a9e2(0x20) = CONST 
    0x4a9e4: v4a9e4 = ADD v4a9e2(0x20), v4a9de
    0x4a9e5: v4a9e5(0x40) = CONST 
    0x4a9e7: v4a9e7 = MLOAD v4a9e5(0x40)
    0x4a9ea: v4a9ea = SUB v4a9e4, v4a9e7
    0x4a9ec: RETURN v4a9e7, v4a9ea

}

function normalBuyLimit()() public {
    Begin block 0x291
    prev=[], succ=[0x298, 0x29c]
    =================================
    0x292: v292 = CALLVALUE 
    0x293: v293 = ISZERO v292
    0x294: v294(0x29c) = CONST 
    0x297: JUMPI v294(0x29c), v293

    Begin block 0x298
    prev=[0x291], succ=[]
    =================================
    0x298: v298(0x0) = CONST 
    0x29b: REVERT v298(0x0), v298(0x0)

    Begin block 0x29c
    prev=[0x291], succ=[0xa2c]
    =================================
    0x29d: v29d(0x4aa0c) = CONST 
    0x2a0: v2a0(0xa2c) = CONST 
    0x2a3: JUMP v2a0(0xa2c)

    Begin block 0xa2c
    prev=[0x29c], succ=[0x4aa0c]
    =================================
    0xa2d: va2d(0xb) = CONST 
    0xa2f: va2f = SLOAD va2d(0xb)
    0xa31: JUMP v29d(0x4aa0c)

    Begin block 0x4aa0c
    prev=[0xa2c], succ=[]
    =================================
    0x4aa0d: v4aa0d(0x40) = CONST 
    0x4aa0f: v4aa0f = MLOAD v4aa0d(0x40)
    0x4aa12: MSTORE v4aa0f, va2f
    0x4aa13: v4aa13(0x20) = CONST 
    0x4aa15: v4aa15 = ADD v4aa13(0x20), v4aa0f
    0x4aa16: v4aa16(0x40) = CONST 
    0x4aa18: v4aa18 = MLOAD v4aa16(0x40)
    0x4aa1b: v4aa1b = SUB v4aa15, v4aa18
    0x4aa1d: RETURN v4aa18, v4aa1b

}

function DEV_TEAM_HOLDER()() public {
    Begin block 0x2b6
    prev=[], succ=[0x2bd, 0x2c1]
    =================================
    0x2b7: v2b7 = CALLVALUE 
    0x2b8: v2b8 = ISZERO v2b7
    0x2b9: v2b9(0x2c1) = CONST 
    0x2bc: JUMPI v2b9(0x2c1), v2b8

    Begin block 0x2bd
    prev=[0x2b6], succ=[]
    =================================
    0x2bd: v2bd(0x0) = CONST 
    0x2c0: REVERT v2bd(0x0), v2bd(0x0)

    Begin block 0x2c1
    prev=[0x2b6], succ=[0xa32]
    =================================
    0x2c2: v2c2(0x4aa3d) = CONST 
    0x2c5: v2c5(0xa32) = CONST 
    0x2c8: JUMP v2c5(0xa32)

    Begin block 0xa32
    prev=[0x2c1], succ=[0x4aa3d]
    =================================
    0xa33: va33(0x1cdc69b1eb8bcce29311c01092bdcc92f8f8f) = CONST 
    0xa48: JUMP v2c2(0x4aa3d)

    Begin block 0x4aa3d
    prev=[0xa32], succ=[]
    =================================
    0x4aa3e: v4aa3e(0x40) = CONST 
    0x4aa40: v4aa40 = MLOAD v4aa3e(0x40)
    0x4aa41: v4aa41(0x1) = CONST 
    0x4aa43: v4aa43(0xa0) = CONST 
    0x4aa45: v4aa45(0x2) = CONST 
    0x4aa47: v4aa47(0x10000000000000000000000000000000000000000) = EXP v4aa45(0x2), v4aa43(0xa0)
    0x4aa48: v4aa48(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4aa47(0x10000000000000000000000000000000000000000), v4aa41(0x1)
    0x4aa4b: v4aa4b = AND va33(0x1cdc69b1eb8bcce29311c01092bdcc92f8f8f), v4aa48(0xffffffffffffffffffffffffffffffffffffffff)
    0x4aa4d: MSTORE v4aa40, v4aa4b
    0x4aa4e: v4aa4e(0x20) = CONST 
    0x4aa50: v4aa50 = ADD v4aa4e(0x20), v4aa40
    0x4aa51: v4aa51(0x40) = CONST 
    0x4aa53: v4aa53 = MLOAD v4aa51(0x40)
    0x4aa56: v4aa56 = SUB v4aa50, v4aa53
    0x4aa58: RETURN v4aa53, v4aa56

}

function FOUNDATION_HOLDER()() public {
    Begin block 0x2e5
    prev=[], succ=[0x2ec, 0x2f0]
    =================================
    0x2e6: v2e6 = CALLVALUE 
    0x2e7: v2e7 = ISZERO v2e6
    0x2e8: v2e8(0x2f0) = CONST 
    0x2eb: JUMPI v2e8(0x2f0), v2e7

    Begin block 0x2ec
    prev=[0x2e5], succ=[]
    =================================
    0x2ec: v2ec(0x0) = CONST 
    0x2ef: REVERT v2ec(0x0), v2ec(0x0)

    Begin block 0x2f0
    prev=[0x2e5], succ=[0xa49]
    =================================
    0x2f1: v2f1(0x4aa78) = CONST 
    0x2f4: v2f4(0xa49) = CONST 
    0x2f7: JUMP v2f4(0xa49)

    Begin block 0xa49
    prev=[0x2f0], succ=[0x4aa78]
    =================================
    0xa4a: va4a(0xdb4023b32008c45e62add57de256a9399752d4) = CONST 
    0xa5f: JUMP v2f1(0x4aa78)

    Begin block 0x4aa78
    prev=[0xa49], succ=[]
    =================================
    0x4aa79: v4aa79(0x40) = CONST 
    0x4aa7b: v4aa7b = MLOAD v4aa79(0x40)
    0x4aa7c: v4aa7c(0x1) = CONST 
    0x4aa7e: v4aa7e(0xa0) = CONST 
    0x4aa80: v4aa80(0x2) = CONST 
    0x4aa82: v4aa82(0x10000000000000000000000000000000000000000) = EXP v4aa80(0x2), v4aa7e(0xa0)
    0x4aa83: v4aa83(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4aa82(0x10000000000000000000000000000000000000000), v4aa7c(0x1)
    0x4aa86: v4aa86 = AND va4a(0xdb4023b32008c45e62add57de256a9399752d4), v4aa83(0xffffffffffffffffffffffffffffffffffffffff)
    0x4aa88: MSTORE v4aa7b, v4aa86
    0x4aa89: v4aa89(0x20) = CONST 
    0x4aa8b: v4aa8b = ADD v4aa89(0x20), v4aa7b
    0x4aa8c: v4aa8c(0x40) = CONST 
    0x4aa8e: v4aa8e = MLOAD v4aa8c(0x40)
    0x4aa91: v4aa91 = SUB v4aa8b, v4aa8e
    0x4aa93: RETURN v4aa8e, v4aa91

}

function MAX_OPEN_SOLD()() public {
    Begin block 0x314
    prev=[], succ=[0x31b, 0x31f]
    =================================
    0x315: v315 = CALLVALUE 
    0x316: v316 = ISZERO v315
    0x317: v317(0x31f) = CONST 
    0x31a: JUMPI v317(0x31f), v316

    Begin block 0x31b
    prev=[0x314], succ=[]
    =================================
    0x31b: v31b(0x0) = CONST 
    0x31e: REVERT v31b(0x0), v31b(0x0)

    Begin block 0x31f
    prev=[0x314], succ=[0xa60]
    =================================
    0x320: v320(0x4aab3) = CONST 
    0x323: v323(0xa60) = CONST 
    0x326: JUMP v323(0xa60)

    Begin block 0xa60
    prev=[0x31f], succ=[0x4aab3]
    =================================
    0xa61: va61(0x2) = CONST 
    0xa63: va63 = SLOAD va61(0x2)
    0xa65: JUMP v320(0x4aab3)

    Begin block 0x4aab3
    prev=[0xa60], succ=[]
    =================================
    0x4aab4: v4aab4(0x40) = CONST 
    0x4aab6: v4aab6 = MLOAD v4aab4(0x40)
    0x4aab9: MSTORE v4aab6, va63
    0x4aaba: v4aaba(0x20) = CONST 
    0x4aabc: v4aabc = ADD v4aaba(0x20), v4aab6
    0x4aabd: v4aabd(0x40) = CONST 
    0x4aabf: v4aabf = MLOAD v4aabd(0x40)
    0x4aac2: v4aac2 = SUB v4aabc, v4aabf
    0x4aac4: RETURN v4aabf, v4aac2

}

function endTime()() public {
    Begin block 0x339
    prev=[], succ=[0x340, 0x344]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33b: v33b = ISZERO v33a
    0x33c: v33c(0x344) = CONST 
    0x33f: JUMPI v33c(0x344), v33b

    Begin block 0x340
    prev=[0x339], succ=[]
    =================================
    0x340: v340(0x0) = CONST 
    0x343: REVERT v340(0x0), v340(0x0)

    Begin block 0x344
    prev=[0x339], succ=[0xa66]
    =================================
    0x345: v345(0x4aae4) = CONST 
    0x348: v348(0xa66) = CONST 
    0x34b: JUMP v348(0xa66)

    Begin block 0xa66
    prev=[0x344], succ=[0x4aae4]
    =================================
    0xa67: va67(0x6) = CONST 
    0xa69: va69 = SLOAD va67(0x6)
    0xa6b: JUMP v345(0x4aae4)

    Begin block 0x4aae4
    prev=[0xa66], succ=[]
    =================================
    0x4aae5: v4aae5(0x40) = CONST 
    0x4aae7: v4aae7 = MLOAD v4aae5(0x40)
    0x4aaea: MSTORE v4aae7, va69
    0x4aaeb: v4aaeb(0x20) = CONST 
    0x4aaed: v4aaed = ADD v4aaeb(0x20), v4aae7
    0x4aaee: v4aaee(0x40) = CONST 
    0x4aaf0: v4aaf0 = MLOAD v4aaee(0x40)
    0x4aaf3: v4aaf3 = SUB v4aaed, v4aaf0
    0x4aaf5: RETURN v4aaf0, v4aaf3

}

function earlyUserQuotas(address)() public {
    Begin block 0x35e
    prev=[], succ=[0x365, 0x369]
    =================================
    0x35f: v35f = CALLVALUE 
    0x360: v360 = ISZERO v35f
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x35e], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

    Begin block 0x369
    prev=[0x35e], succ=[0xa6c]
    =================================
    0x36a: v36a(0x4ab15) = CONST 
    0x36d: v36d(0x1) = CONST 
    0x36f: v36f(0xa0) = CONST 
    0x371: v371(0x2) = CONST 
    0x373: v373(0x10000000000000000000000000000000000000000) = EXP v371(0x2), v36f(0xa0)
    0x374: v374(0xffffffffffffffffffffffffffffffffffffffff) = SUB v373(0x10000000000000000000000000000000000000000), v36d(0x1)
    0x375: v375(0x4) = CONST 
    0x377: v377 = CALLDATALOAD v375(0x4)
    0x378: v378 = AND v377, v374(0xffffffffffffffffffffffffffffffffffffffff)
    0x379: v379(0xa6c) = CONST 
    0x37c: JUMP v379(0xa6c)

    Begin block 0xa6c
    prev=[0x369], succ=[0x4ab15]
    =================================
    0xa6d: va6d(0x9) = CONST 
    0xa6f: va6f(0x20) = CONST 
    0xa71: MSTORE va6f(0x20), va6d(0x9)
    0xa72: va72(0x0) = CONST 
    0xa76: MSTORE va72(0x0), v378
    0xa77: va77(0x40) = CONST 
    0xa7a: va7a = SHA3 va72(0x0), va77(0x40)
    0xa7b: va7b = SLOAD va7a
    0xa7d: JUMP v36a(0x4ab15)

    Begin block 0x4ab15
    prev=[0xa6c], succ=[]
    =================================
    0x4ab16: v4ab16(0x40) = CONST 
    0x4ab18: v4ab18 = MLOAD v4ab16(0x40)
    0x4ab1b: MSTORE v4ab18, va7b
    0x4ab1c: v4ab1c(0x20) = CONST 
    0x4ab1e: v4ab1e = ADD v4ab1c(0x20), v4ab18
    0x4ab1f: v4ab1f(0x40) = CONST 
    0x4ab21: v4ab21 = MLOAD v4ab1f(0x40)
    0x4ab24: v4ab24 = SUB v4ab1e, v4ab21
    0x4ab26: RETURN v4ab21, v4ab24

}

function DIVISOR_STAKE()() public {
    Begin block 0x38f
    prev=[], succ=[0x396, 0x39a]
    =================================
    0x390: v390 = CALLVALUE 
    0x391: v391 = ISZERO v390
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x38f], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x38f], succ=[0xa7e]
    =================================
    0x39b: v39b(0x4ab46) = CONST 
    0x39e: v39e(0xa7e) = CONST 
    0x3a1: JUMP v39e(0xa7e)

    Begin block 0xa7e
    prev=[0x39a], succ=[0x4ab46]
    =================================
    0xa7f: va7f(0x3e8) = CONST 
    0xa83: JUMP v39b(0x4ab46)

    Begin block 0x4ab46
    prev=[0xa7e], succ=[]
    =================================
    0x4ab47: v4ab47(0x40) = CONST 
    0x4ab49: v4ab49 = MLOAD v4ab47(0x40)
    0x4ab4c: MSTORE v4ab49, va7f(0x3e8)
    0x4ab4d: v4ab4d(0x20) = CONST 
    0x4ab4f: v4ab4f = ADD v4ab4d(0x20), v4ab49
    0x4ab50: v4ab50(0x40) = CONST 
    0x4ab52: v4ab52 = MLOAD v4ab50(0x40)
    0x4ab55: v4ab55 = SUB v4ab4f, v4ab52
    0x4ab57: RETURN v4ab52, v4ab55

}

function setNormalBuyLimit(uint256)() public {
    Begin block 0x3b4
    prev=[], succ=[0x3bb, 0x3bf]
    =================================
    0x3b5: v3b5 = CALLVALUE 
    0x3b6: v3b6 = ISZERO v3b5
    0x3b7: v3b7(0x3bf) = CONST 
    0x3ba: JUMPI v3b7(0x3bf), v3b6

    Begin block 0x3bb
    prev=[0x3b4], succ=[]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3be: REVERT v3bb(0x0), v3bb(0x0)

    Begin block 0x3bf
    prev=[0x3b4], succ=[0x4ab77]
    =================================
    0x3c0: v3c0(0x4ab77) = CONST 
    0x3c3: v3c3(0x4) = CONST 
    0x3c5: v3c5 = CALLDATALOAD v3c3(0x4)
    0x3c6: v3c6(0xa84) = CONST 
    0x3c9: CALLPRIVATE v3c6(0xa84), v3c5, v3c0(0x4ab77)

    Begin block 0x4ab77
    prev=[0x3bf], succ=[]
    =================================
    0x4ab78: STOP 

}

function saleNotEnd()() public {
    Begin block 0x3cc
    prev=[], succ=[0x3d3, 0x3d7]
    =================================
    0x3cd: v3cd = CALLVALUE 
    0x3ce: v3ce = ISZERO v3cd
    0x3cf: v3cf(0x3d7) = CONST 
    0x3d2: JUMPI v3cf(0x3d7), v3ce

    Begin block 0x3d3
    prev=[0x3cc], succ=[]
    =================================
    0x3d3: v3d3(0x0) = CONST 
    0x3d6: REVERT v3d3(0x0), v3d3(0x0)

    Begin block 0x3d7
    prev=[0x3cc], succ=[0x4ab98]
    =================================
    0x3d8: v3d8(0x4ab98) = CONST 
    0x3db: v3db(0xad3) = CONST 
    0x3de: v3de_0 = CALLPRIVATE v3db(0xad3), v3d8(0x4ab98)

    Begin block 0x4ab98
    prev=[0x3d7], succ=[]
    =================================
    0x4ab99: v4ab99(0x40) = CONST 
    0x4ab9b: v4ab9b = MLOAD v4ab99(0x40)
    0x4ab9d: v4ab9d = ISZERO v3de_0
    0x4ab9e: v4ab9e = ISZERO v4ab9d
    0x4aba0: MSTORE v4ab9b, v4ab9e
    0x4aba1: v4aba1(0x20) = CONST 
    0x4aba3: v4aba3 = ADD v4aba1(0x20), v4ab9b
    0x4aba4: v4aba4(0x40) = CONST 
    0x4aba6: v4aba6 = MLOAD v4aba4(0x40)
    0x4aba9: v4aba9 = SUB v4aba3, v4aba6
    0x4abab: RETURN v4aba6, v4aba9

}

function halt()() public {
    Begin block 0x3f3
    prev=[], succ=[0x3fa, 0x3fe]
    =================================
    0x3f4: v3f4 = CALLVALUE 
    0x3f5: v3f5 = ISZERO v3f4
    0x3f6: v3f6(0x3fe) = CONST 
    0x3f9: JUMPI v3f6(0x3fe), v3f5

    Begin block 0x3fa
    prev=[0x3f3], succ=[]
    =================================
    0x3fa: v3fa(0x0) = CONST 
    0x3fd: REVERT v3fa(0x0), v3fa(0x0)

    Begin block 0x3fe
    prev=[0x3f3], succ=[0x4abcb]
    =================================
    0x3ff: v3ff(0x4abcb) = CONST 
    0x402: v402(0xaef) = CONST 
    0x405: CALLPRIVATE v402(0xaef), v3ff(0x4abcb)

    Begin block 0x4abcb
    prev=[0x3fe], succ=[]
    =================================
    0x4abcc: STOP 

}

function EARLY_CONTRIBUTION_DURATION()() public {
    Begin block 0x408
    prev=[], succ=[0x40f, 0x413]
    =================================
    0x409: v409 = CALLVALUE 
    0x40a: v40a = ISZERO v409
    0x40b: v40b(0x413) = CONST 
    0x40e: JUMPI v40b(0x413), v40a

    Begin block 0x40f
    prev=[0x408], succ=[]
    =================================
    0x40f: v40f(0x0) = CONST 
    0x412: REVERT v40f(0x0), v40f(0x0)

    Begin block 0x413
    prev=[0x408], succ=[0xb1b]
    =================================
    0x414: v414(0x4abec) = CONST 
    0x417: v417(0xb1b) = CONST 
    0x41a: JUMP v417(0xb1b)

    Begin block 0xb1b
    prev=[0x413], succ=[0x4abec]
    =================================
    0xb1c: vb1c(0x15180) = CONST 
    0xb21: JUMP v414(0x4abec)

    Begin block 0x4abec
    prev=[0xb1b], succ=[]
    =================================
    0x4abed: v4abed(0x40) = CONST 
    0x4abef: v4abef = MLOAD v4abed(0x40)
    0x4abf2: MSTORE v4abef, vb1c(0x15180)
    0x4abf3: v4abf3(0x20) = CONST 
    0x4abf5: v4abf5 = ADD v4abf3(0x20), v4abef
    0x4abf6: v4abf6(0x40) = CONST 
    0x4abf8: v4abf8 = MLOAD v4abf6(0x40)
    0x4abfb: v4abfb = SUB v4abf5, v4abf8
    0x4abfd: RETURN v4abf8, v4abfb

}

function PRESALE_RESERVERED_AMOUNT()() public {
    Begin block 0x42d
    prev=[], succ=[0x434, 0x438]
    =================================
    0x42e: v42e = CALLVALUE 
    0x42f: v42f = ISZERO v42e
    0x430: v430(0x438) = CONST 
    0x433: JUMPI v430(0x438), v42f

    Begin block 0x434
    prev=[0x42d], succ=[]
    =================================
    0x434: v434(0x0) = CONST 
    0x437: REVERT v434(0x0), v434(0x0)

    Begin block 0x438
    prev=[0x42d], succ=[0xb22]
    =================================
    0x439: v439(0x4ac1d) = CONST 
    0x43c: v43c(0xb22) = CONST 
    0x43f: JUMP v43c(0xb22)

    Begin block 0xb22
    prev=[0x438], succ=[0x4ac1d]
    =================================
    0xb23: vb23(0x22556046b3c0d21a1c0000) = CONST 
    0xb30: JUMP v439(0x4ac1d)

    Begin block 0x4ac1d
    prev=[0xb22], succ=[]
    =================================
    0x4ac1e: v4ac1e(0x40) = CONST 
    0x4ac20: v4ac20 = MLOAD v4ac1e(0x40)
    0x4ac23: MSTORE v4ac20, vb23(0x22556046b3c0d21a1c0000)
    0x4ac24: v4ac24(0x20) = CONST 
    0x4ac26: v4ac26 = ADD v4ac24(0x20), v4ac20
    0x4ac27: v4ac27(0x40) = CONST 
    0x4ac29: v4ac29 = MLOAD v4ac27(0x40)
    0x4ac2c: v4ac2c = SUB v4ac26, v4ac29
    0x4ac2e: RETURN v4ac29, v4ac2c

}

function unHalt()() public {
    Begin block 0x452
    prev=[], succ=[0x459, 0x45d]
    =================================
    0x453: v453 = CALLVALUE 
    0x454: v454 = ISZERO v453
    0x455: v455(0x45d) = CONST 
    0x458: JUMPI v455(0x45d), v454

    Begin block 0x459
    prev=[0x452], succ=[]
    =================================
    0x459: v459(0x0) = CONST 
    0x45c: REVERT v459(0x0), v459(0x0)

    Begin block 0x45d
    prev=[0x452], succ=[0x4ac4e]
    =================================
    0x45e: v45e(0x4ac4e) = CONST 
    0x461: v461(0xb31) = CONST 
    0x464: CALLPRIVATE v461(0xb31), v45e(0x4ac4e)

    Begin block 0x4ac4e
    prev=[0x45d], succ=[]
    =================================
    0x4ac4f: STOP 

}

function PRICE_RATE_SECOND()() public {
    Begin block 0x467
    prev=[], succ=[0x46e, 0x472]
    =================================
    0x468: v468 = CALLVALUE 
    0x469: v469 = ISZERO v468
    0x46a: v46a(0x472) = CONST 
    0x46d: JUMPI v46a(0x472), v469

    Begin block 0x46e
    prev=[0x467], succ=[]
    =================================
    0x46e: v46e(0x0) = CONST 
    0x471: REVERT v46e(0x0), v46e(0x0)

    Begin block 0x472
    prev=[0x467], succ=[0xb5a]
    =================================
    0x473: v473(0x4ac6f) = CONST 
    0x476: v476(0xb5a) = CONST 
    0x479: JUMP v476(0xb5a)

    Begin block 0xb5a
    prev=[0x472], succ=[0x4ac6f]
    =================================
    0xb5b: vb5b(0x316) = CONST 
    0xb5f: JUMP v473(0x4ac6f)

    Begin block 0x4ac6f
    prev=[0xb5a], succ=[]
    =================================
    0x4ac70: v4ac70(0x40) = CONST 
    0x4ac72: v4ac72 = MLOAD v4ac70(0x40)
    0x4ac75: MSTORE v4ac72, vb5b(0x316)
    0x4ac76: v4ac76(0x20) = CONST 
    0x4ac78: v4ac78 = ADD v4ac76(0x20), v4ac72
    0x4ac79: v4ac79(0x40) = CONST 
    0x4ac7b: v4ac7b = MLOAD v4ac79(0x40)
    0x4ac7e: v4ac7e = SUB v4ac78, v4ac7b
    0x4ac80: RETURN v4ac7b, v4ac7e

}

function startTime()() public {
    Begin block 0x48c
    prev=[], succ=[0x493, 0x497]
    =================================
    0x48d: v48d = CALLVALUE 
    0x48e: v48e = ISZERO v48d
    0x48f: v48f(0x497) = CONST 
    0x492: JUMPI v48f(0x497), v48e

    Begin block 0x493
    prev=[0x48c], succ=[]
    =================================
    0x493: v493(0x0) = CONST 
    0x496: REVERT v493(0x0), v493(0x0)

    Begin block 0x497
    prev=[0x48c], succ=[0xb60]
    =================================
    0x498: v498(0x4aca0) = CONST 
    0x49b: v49b(0xb60) = CONST 
    0x49e: JUMP v49b(0xb60)

    Begin block 0xb60
    prev=[0x497], succ=[0x4aca0]
    =================================
    0xb61: vb61(0x5) = CONST 
    0xb63: vb63 = SLOAD vb61(0x5)
    0xb65: JUMP v498(0x4aca0)

    Begin block 0x4aca0
    prev=[0xb60], succ=[]
    =================================
    0x4aca1: v4aca1(0x40) = CONST 
    0x4aca3: v4aca3 = MLOAD v4aca1(0x40)
    0x4aca6: MSTORE v4aca3, vb63
    0x4aca7: v4aca7(0x20) = CONST 
    0x4aca9: v4aca9 = ADD v4aca7(0x20), v4aca3
    0x4acaa: v4acaa(0x40) = CONST 
    0x4acac: v4acac = MLOAD v4acaa(0x40)
    0x4acaf: v4acaf = SUB v4aca9, v4acac
    0x4acb1: RETURN v4acac, v4acaf

}

function acceptOwnership()() public {
    Begin block 0x4b1
    prev=[], succ=[0x4b8, 0x4bc]
    =================================
    0x4b2: v4b2 = CALLVALUE 
    0x4b3: v4b3 = ISZERO v4b2
    0x4b4: v4b4(0x4bc) = CONST 
    0x4b7: JUMPI v4b4(0x4bc), v4b3

    Begin block 0x4b8
    prev=[0x4b1], succ=[]
    =================================
    0x4b8: v4b8(0x0) = CONST 
    0x4bb: REVERT v4b8(0x0), v4b8(0x0)

    Begin block 0x4bc
    prev=[0x4b1], succ=[0x4acd1]
    =================================
    0x4bd: v4bd(0x4acd1) = CONST 
    0x4c0: v4c0(0xb66) = CONST 
    0x4c3: CALLPRIVATE v4c0(0xb66), v4bd(0x4acd1)

    Begin block 0x4acd1
    prev=[0x4bc], succ=[]
    =================================
    0x4acd2: STOP 

}

function wanport()() public {
    Begin block 0x4c6
    prev=[], succ=[0x4cd, 0x4d1]
    =================================
    0x4c7: v4c7 = CALLVALUE 
    0x4c8: v4c8 = ISZERO v4c7
    0x4c9: v4c9(0x4d1) = CONST 
    0x4cc: JUMPI v4c9(0x4d1), v4c8

    Begin block 0x4cd
    prev=[0x4c6], succ=[]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: REVERT v4cd(0x0), v4cd(0x0)

    Begin block 0x4d1
    prev=[0x4c6], succ=[0xbb0]
    =================================
    0x4d2: v4d2(0x4acf2) = CONST 
    0x4d5: v4d5(0xbb0) = CONST 
    0x4d8: JUMP v4d5(0xbb0)

    Begin block 0xbb0
    prev=[0x4d1], succ=[0x4acf2]
    =================================
    0xbb1: vbb1(0x3) = CONST 
    0xbb3: vbb3 = SLOAD vbb1(0x3)
    0xbb4: vbb4(0x1) = CONST 
    0xbb6: vbb6(0xa0) = CONST 
    0xbb8: vbb8(0x2) = CONST 
    0xbba: vbba(0x10000000000000000000000000000000000000000) = EXP vbb8(0x2), vbb6(0xa0)
    0xbbb: vbbb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbba(0x10000000000000000000000000000000000000000), vbb4(0x1)
    0xbbc: vbbc = AND vbbb(0xffffffffffffffffffffffffffffffffffffffff), vbb3
    0xbbe: JUMP v4d2(0x4acf2)

    Begin block 0x4acf2
    prev=[0xbb0], succ=[]
    =================================
    0x4acf3: v4acf3(0x40) = CONST 
    0x4acf5: v4acf5 = MLOAD v4acf3(0x40)
    0x4acf6: v4acf6(0x1) = CONST 
    0x4acf8: v4acf8(0xa0) = CONST 
    0x4acfa: v4acfa(0x2) = CONST 
    0x4acfc: v4acfc(0x10000000000000000000000000000000000000000) = EXP v4acfa(0x2), v4acf8(0xa0)
    0x4acfd: v4acfd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4acfc(0x10000000000000000000000000000000000000000), v4acf6(0x1)
    0x4ad00: v4ad00 = AND vbbc, v4acfd(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ad02: MSTORE v4acf5, v4ad00
    0x4ad03: v4ad03(0x20) = CONST 
    0x4ad05: v4ad05 = ADD v4ad03(0x20), v4acf5
    0x4ad06: v4ad06(0x40) = CONST 
    0x4ad08: v4ad08 = MLOAD v4ad06(0x40)
    0x4ad0b: v4ad0b = SUB v4ad05, v4ad08
    0x4ad0d: RETURN v4ad08, v4ad0b

}

function MINERS_HOLDER()() public {
    Begin block 0x4f5
    prev=[], succ=[0x4fc, 0x500]
    =================================
    0x4f6: v4f6 = CALLVALUE 
    0x4f7: v4f7 = ISZERO v4f6
    0x4f8: v4f8(0x500) = CONST 
    0x4fb: JUMPI v4f8(0x500), v4f7

    Begin block 0x4fc
    prev=[0x4f5], succ=[]
    =================================
    0x4fc: v4fc(0x0) = CONST 
    0x4ff: REVERT v4fc(0x0), v4fc(0x0)

    Begin block 0x500
    prev=[0x4f5], succ=[0xbbf]
    =================================
    0x501: v501(0x4ad2d) = CONST 
    0x504: v504(0xbbf) = CONST 
    0x507: JUMP v504(0xbbf)

    Begin block 0xbbf
    prev=[0x500], succ=[0x4ad2d]
    =================================
    0xbc0: vbc0(0xf870d11ea43aa1c4c715c61dc045e32d232787) = CONST 
    0xbd5: JUMP v501(0x4ad2d)

    Begin block 0x4ad2d
    prev=[0xbbf], succ=[]
    =================================
    0x4ad2e: v4ad2e(0x40) = CONST 
    0x4ad30: v4ad30 = MLOAD v4ad2e(0x40)
    0x4ad31: v4ad31(0x1) = CONST 
    0x4ad33: v4ad33(0xa0) = CONST 
    0x4ad35: v4ad35(0x2) = CONST 
    0x4ad37: v4ad37(0x10000000000000000000000000000000000000000) = EXP v4ad35(0x2), v4ad33(0xa0)
    0x4ad38: v4ad38(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ad37(0x10000000000000000000000000000000000000000), v4ad31(0x1)
    0x4ad3b: v4ad3b = AND vbc0(0xf870d11ea43aa1c4c715c61dc045e32d232787), v4ad38(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ad3d: MSTORE v4ad30, v4ad3b
    0x4ad3e: v4ad3e(0x20) = CONST 
    0x4ad40: v4ad40 = ADD v4ad3e(0x20), v4ad30
    0x4ad41: v4ad41(0x40) = CONST 
    0x4ad43: v4ad43 = MLOAD v4ad41(0x40)
    0x4ad46: v4ad46 = SUB v4ad40, v4ad43
    0x4ad48: RETURN v4ad43, v4ad46

}

function wanToken()() public {
    Begin block 0x524
    prev=[], succ=[0x52b, 0x52f]
    =================================
    0x525: v525 = CALLVALUE 
    0x526: v526 = ISZERO v525
    0x527: v527(0x52f) = CONST 
    0x52a: JUMPI v527(0x52f), v526

    Begin block 0x52b
    prev=[0x524], succ=[]
    =================================
    0x52b: v52b(0x0) = CONST 
    0x52e: REVERT v52b(0x0), v52b(0x0)

    Begin block 0x52f
    prev=[0x524], succ=[0xbd6]
    =================================
    0x530: v530(0x4ad68) = CONST 
    0x533: v533(0xbd6) = CONST 
    0x536: JUMP v533(0xbd6)

    Begin block 0xbd6
    prev=[0x52f], succ=[0x4ad68]
    =================================
    0xbd7: vbd7(0x8) = CONST 
    0xbd9: vbd9 = SLOAD vbd7(0x8)
    0xbda: vbda(0x100) = CONST 
    0xbde: vbde = DIV vbd9, vbda(0x100)
    0xbdf: vbdf(0x1) = CONST 
    0xbe1: vbe1(0xa0) = CONST 
    0xbe3: vbe3(0x2) = CONST 
    0xbe5: vbe5(0x10000000000000000000000000000000000000000) = EXP vbe3(0x2), vbe1(0xa0)
    0xbe6: vbe6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe5(0x10000000000000000000000000000000000000000), vbdf(0x1)
    0xbe7: vbe7 = AND vbe6(0xffffffffffffffffffffffffffffffffffffffff), vbde
    0xbe9: JUMP v530(0x4ad68)

    Begin block 0x4ad68
    prev=[0xbd6], succ=[]
    =================================
    0x4ad69: v4ad69(0x40) = CONST 
    0x4ad6b: v4ad6b = MLOAD v4ad69(0x40)
    0x4ad6c: v4ad6c(0x1) = CONST 
    0x4ad6e: v4ad6e(0xa0) = CONST 
    0x4ad70: v4ad70(0x2) = CONST 
    0x4ad72: v4ad72(0x10000000000000000000000000000000000000000) = EXP v4ad70(0x2), v4ad6e(0xa0)
    0x4ad73: v4ad73(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ad72(0x10000000000000000000000000000000000000000), v4ad6c(0x1)
    0x4ad76: v4ad76 = AND vbe7, v4ad73(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ad78: MSTORE v4ad6b, v4ad76
    0x4ad79: v4ad79(0x20) = CONST 
    0x4ad7b: v4ad7b = ADD v4ad79(0x20), v4ad6b
    0x4ad7c: v4ad7c(0x40) = CONST 
    0x4ad7e: v4ad7e = MLOAD v4ad7c(0x40)
    0x4ad81: v4ad81 = SUB v4ad7b, v4ad7e
    0x4ad83: RETURN v4ad7e, v4ad81

}

function setLaterWhiteList(address[],uint256)() public {
    Begin block 0x553
    prev=[], succ=[0x55a, 0x55e]
    =================================
    0x554: v554 = CALLVALUE 
    0x555: v555 = ISZERO v554
    0x556: v556(0x55e) = CONST 
    0x559: JUMPI v556(0x55e), v555

    Begin block 0x55a
    prev=[0x553], succ=[]
    =================================
    0x55a: v55a(0x0) = CONST 
    0x55d: REVERT v55a(0x0), v55a(0x0)

    Begin block 0x55e
    prev=[0x553], succ=[0x4ada3]
    =================================
    0x55f: v55f(0x4ada3) = CONST 
    0x562: v562(0x4) = CONST 
    0x564: v564(0x24) = CONST 
    0x567: v567 = CALLDATALOAD v562(0x4)
    0x56a: v56a = ADD v567, v564(0x24)
    0x56d: v56d = ADD v562(0x4), v567
    0x56e: v56e = CALLDATALOAD v56d
    0x570: v570(0x20) = CONST 
    0x574: v574 = MUL v570(0x20), v56e
    0x575: v575 = ADD v574, v570(0x20)
    0x576: v576(0x40) = CONST 
    0x578: v578 = MLOAD v576(0x40)
    0x57b: v57b = ADD v578, v575
    0x57c: v57c(0x40) = CONST 
    0x57e: MSTORE v57c(0x40), v57b
    0x586: MSTORE v578, v56e
    0x587: v587(0x20) = CONST 
    0x589: v589 = ADD v587(0x20), v578
    0x58c: v58c(0x20) = CONST 
    0x58e: v58e = MUL v58c(0x20), v56e
    0x592: CALLDATACOPY v589, v56a, v58e
    0x599: v599 = CALLDATALOAD v564(0x24)
    0x59c: v59c(0xbea) = CONST 
    0x5a3: CALLPRIVATE v59c(0xbea), v599, v578, v55f(0x4ada3)

    Begin block 0x4ada3
    prev=[0x55e], succ=[]
    =================================
    0x4ada4: STOP 

}

function FOUNDATION_STAKE()() public {
    Begin block 0x5a6
    prev=[], succ=[0x5ad, 0x5b1]
    =================================
    0x5a7: v5a7 = CALLVALUE 
    0x5a8: v5a8 = ISZERO v5a7
    0x5a9: v5a9(0x5b1) = CONST 
    0x5ac: JUMPI v5a9(0x5b1), v5a8

    Begin block 0x5ad
    prev=[0x5a6], succ=[]
    =================================
    0x5ad: v5ad(0x0) = CONST 
    0x5b0: REVERT v5ad(0x0), v5ad(0x0)

    Begin block 0x5b1
    prev=[0x5a6], succ=[0xc81]
    =================================
    0x5b2: v5b2(0x4adc4) = CONST 
    0x5b5: v5b5(0xc81) = CONST 
    0x5b8: JUMP v5b5(0xc81)

    Begin block 0xc81
    prev=[0x5b1], succ=[0x4adc4]
    =================================
    0xc82: vc82(0xbe) = CONST 
    0xc85: JUMP v5b2(0x4adc4)

    Begin block 0x4adc4
    prev=[0xc81], succ=[]
    =================================
    0x4adc5: v4adc5(0x40) = CONST 
    0x4adc7: v4adc7 = MLOAD v4adc5(0x40)
    0x4adca: MSTORE v4adc7, vc82(0xbe)
    0x4adcb: v4adcb(0x20) = CONST 
    0x4adcd: v4adcd = ADD v4adcb(0x20), v4adc7
    0x4adce: v4adce(0x40) = CONST 
    0x4add0: v4add0 = MLOAD v4adce(0x40)
    0x4add3: v4add3 = SUB v4adcd, v4add0
    0x4add5: RETURN v4add0, v4add3

}

function owner()() public {
    Begin block 0x5cb
    prev=[], succ=[0x5d2, 0x5d6]
    =================================
    0x5cc: v5cc = CALLVALUE 
    0x5cd: v5cd = ISZERO v5cc
    0x5ce: v5ce(0x5d6) = CONST 
    0x5d1: JUMPI v5ce(0x5d6), v5cd

    Begin block 0x5d2
    prev=[0x5cb], succ=[]
    =================================
    0x5d2: v5d2(0x0) = CONST 
    0x5d5: REVERT v5d2(0x0), v5d2(0x0)

    Begin block 0x5d6
    prev=[0x5cb], succ=[0xc86]
    =================================
    0x5d7: v5d7(0x4adf5) = CONST 
    0x5da: v5da(0xc86) = CONST 
    0x5dd: JUMP v5da(0xc86)

    Begin block 0xc86
    prev=[0x5d6], succ=[0x4adf5]
    =================================
    0xc87: vc87(0x0) = CONST 
    0xc89: vc89 = SLOAD vc87(0x0)
    0xc8a: vc8a(0x1) = CONST 
    0xc8c: vc8c(0xa0) = CONST 
    0xc8e: vc8e(0x2) = CONST 
    0xc90: vc90(0x10000000000000000000000000000000000000000) = EXP vc8e(0x2), vc8c(0xa0)
    0xc91: vc91(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc90(0x10000000000000000000000000000000000000000), vc8a(0x1)
    0xc92: vc92 = AND vc91(0xffffffffffffffffffffffffffffffffffffffff), vc89
    0xc94: JUMP v5d7(0x4adf5)

    Begin block 0x4adf5
    prev=[0xc86], succ=[]
    =================================
    0x4adf6: v4adf6(0x40) = CONST 
    0x4adf8: v4adf8 = MLOAD v4adf6(0x40)
    0x4adf9: v4adf9(0x1) = CONST 
    0x4adfb: v4adfb(0xa0) = CONST 
    0x4adfd: v4adfd(0x2) = CONST 
    0x4adff: v4adff(0x10000000000000000000000000000000000000000) = EXP v4adfd(0x2), v4adfb(0xa0)
    0x4ae00: v4ae00(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4adff(0x10000000000000000000000000000000000000000), v4adf9(0x1)
    0x4ae03: v4ae03 = AND vc92, v4ae00(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ae05: MSTORE v4adf8, v4ae03
    0x4ae06: v4ae06(0x20) = CONST 
    0x4ae08: v4ae08 = ADD v4ae06(0x20), v4adf8
    0x4ae09: v4ae09(0x40) = CONST 
    0x4ae0b: v4ae0b = MLOAD v4ae09(0x40)
    0x4ae0e: v4ae0e = SUB v4ae08, v4ae0b
    0x4ae10: RETURN v4ae0b, v4ae0e

}

function OPEN_SALE_STAKE()() public {
    Begin block 0x5fa
    prev=[], succ=[0x601, 0x605]
    =================================
    0x5fb: v5fb = CALLVALUE 
    0x5fc: v5fc = ISZERO v5fb
    0x5fd: v5fd(0x605) = CONST 
    0x600: JUMPI v5fd(0x605), v5fc

    Begin block 0x601
    prev=[0x5fa], succ=[]
    =================================
    0x601: v601(0x0) = CONST 
    0x604: REVERT v601(0x0), v601(0x0)

    Begin block 0x605
    prev=[0x5fa], succ=[0xc95]
    =================================
    0x606: v606(0x4ae30) = CONST 
    0x609: v609(0xc95) = CONST 
    0x60c: JUMP v609(0xc95)

    Begin block 0xc95
    prev=[0x605], succ=[0x4ae30]
    =================================
    0xc96: vc96(0x1fe) = CONST 
    0xc9a: JUMP v606(0x4ae30)

    Begin block 0x4ae30
    prev=[0xc95], succ=[]
    =================================
    0x4ae31: v4ae31(0x40) = CONST 
    0x4ae33: v4ae33 = MLOAD v4ae31(0x40)
    0x4ae36: MSTORE v4ae33, vc96(0x1fe)
    0x4ae37: v4ae37(0x20) = CONST 
    0x4ae39: v4ae39 = ADD v4ae37(0x20), v4ae33
    0x4ae3a: v4ae3a(0x40) = CONST 
    0x4ae3c: v4ae3c = MLOAD v4ae3a(0x40)
    0x4ae3f: v4ae3f = SUB v4ae39, v4ae3c
    0x4ae41: RETURN v4ae3c, v4ae3f

}

function changeOwner(address)() public {
    Begin block 0x61f
    prev=[], succ=[0x626, 0x62a]
    =================================
    0x620: v620 = CALLVALUE 
    0x621: v621 = ISZERO v620
    0x622: v622(0x62a) = CONST 
    0x625: JUMPI v622(0x62a), v621

    Begin block 0x626
    prev=[0x61f], succ=[]
    =================================
    0x626: v626(0x0) = CONST 
    0x629: REVERT v626(0x0), v626(0x0)

    Begin block 0x62a
    prev=[0x61f], succ=[0x4ae61]
    =================================
    0x62b: v62b(0x4ae61) = CONST 
    0x62e: v62e(0x1) = CONST 
    0x630: v630(0xa0) = CONST 
    0x632: v632(0x2) = CONST 
    0x634: v634(0x10000000000000000000000000000000000000000) = EXP v632(0x2), v630(0xa0)
    0x635: v635(0xffffffffffffffffffffffffffffffffffffffff) = SUB v634(0x10000000000000000000000000000000000000000), v62e(0x1)
    0x636: v636(0x4) = CONST 
    0x638: v638 = CALLDATALOAD v636(0x4)
    0x639: v639 = AND v638, v635(0xffffffffffffffffffffffffffffffffffffffff)
    0x63a: v63a(0xc9b) = CONST 
    0x63d: CALLPRIVATE v63a(0xc9b), v639, v62b(0x4ae61)

    Begin block 0x4ae61
    prev=[0x62a], succ=[]
    =================================
    0x4ae62: STOP 

}

function openSoldTokens()() public {
    Begin block 0x640
    prev=[], succ=[0x647, 0x64b]
    =================================
    0x641: v641 = CALLVALUE 
    0x642: v642 = ISZERO v641
    0x643: v643(0x64b) = CONST 
    0x646: JUMPI v643(0x64b), v642

    Begin block 0x647
    prev=[0x640], succ=[]
    =================================
    0x647: v647(0x0) = CONST 
    0x64a: REVERT v647(0x0), v647(0x0)

    Begin block 0x64b
    prev=[0x640], succ=[0xce3]
    =================================
    0x64c: v64c(0x4ae82) = CONST 
    0x64f: v64f(0xce3) = CONST 
    0x652: JUMP v64f(0xce3)

    Begin block 0xce3
    prev=[0x64b], succ=[0x4ae82]
    =================================
    0xce4: vce4(0x7) = CONST 
    0xce6: vce6 = SLOAD vce4(0x7)
    0xce8: JUMP v64c(0x4ae82)

    Begin block 0x4ae82
    prev=[0xce3], succ=[]
    =================================
    0x4ae83: v4ae83(0x40) = CONST 
    0x4ae85: v4ae85 = MLOAD v4ae83(0x40)
    0x4ae88: MSTORE v4ae85, vce6
    0x4ae89: v4ae89(0x20) = CONST 
    0x4ae8b: v4ae8b = ADD v4ae89(0x20), v4ae85
    0x4ae8c: v4ae8c(0x40) = CONST 
    0x4ae8e: v4ae8e = MLOAD v4ae8c(0x40)
    0x4ae91: v4ae91 = SUB v4ae8b, v4ae8e
    0x4ae93: RETURN v4ae8e, v4ae91

}

function WAN_TOTAL_SUPPLY()() public {
    Begin block 0x665
    prev=[], succ=[0x66c, 0x670]
    =================================
    0x666: v666 = CALLVALUE 
    0x667: v667 = ISZERO v666
    0x668: v668(0x670) = CONST 
    0x66b: JUMPI v668(0x670), v667

    Begin block 0x66c
    prev=[0x665], succ=[]
    =================================
    0x66c: v66c(0x0) = CONST 
    0x66f: REVERT v66c(0x0), v66c(0x0)

    Begin block 0x670
    prev=[0x665], succ=[0xce9]
    =================================
    0x671: v671(0x4aeb3) = CONST 
    0x674: v674(0xce9) = CONST 
    0x677: JUMP v674(0xce9)

    Begin block 0xce9
    prev=[0x670], succ=[0x4aeb3]
    =================================
    0xcea: vcea(0xadb53acfa41aee12000000) = CONST 
    0xcf7: JUMP v671(0x4aeb3)

    Begin block 0x4aeb3
    prev=[0xce9], succ=[]
    =================================
    0x4aeb4: v4aeb4(0x40) = CONST 
    0x4aeb6: v4aeb6 = MLOAD v4aeb4(0x40)
    0x4aeb9: MSTORE v4aeb6, vcea(0xadb53acfa41aee12000000)
    0x4aeba: v4aeba(0x20) = CONST 
    0x4aebc: v4aebc = ADD v4aeba(0x20), v4aeb6
    0x4aebd: v4aebd(0x40) = CONST 
    0x4aebf: v4aebf = MLOAD v4aebd(0x40)
    0x4aec2: v4aec2 = SUB v4aebc, v4aebf
    0x4aec4: RETURN v4aebf, v4aec2

}

function halted()() public {
    Begin block 0x68a
    prev=[], succ=[0x691, 0x695]
    =================================
    0x68b: v68b = CALLVALUE 
    0x68c: v68c = ISZERO v68b
    0x68d: v68d(0x695) = CONST 
    0x690: JUMPI v68d(0x695), v68c

    Begin block 0x691
    prev=[0x68a], succ=[]
    =================================
    0x691: v691(0x0) = CONST 
    0x694: REVERT v691(0x0), v691(0x0)

    Begin block 0x695
    prev=[0x68a], succ=[0xcf8]
    =================================
    0x696: v696(0x4aee4) = CONST 
    0x699: v699(0xcf8) = CONST 
    0x69c: JUMP v699(0xcf8)

    Begin block 0xcf8
    prev=[0x695], succ=[0x4aee4]
    =================================
    0xcf9: vcf9(0x8) = CONST 
    0xcfb: vcfb = SLOAD vcf9(0x8)
    0xcfc: vcfc(0xff) = CONST 
    0xcfe: vcfe = AND vcfc(0xff), vcfb
    0xd00: JUMP v696(0x4aee4)

    Begin block 0x4aee4
    prev=[0xcf8], succ=[]
    =================================
    0x4aee5: v4aee5(0x40) = CONST 
    0x4aee7: v4aee7 = MLOAD v4aee5(0x40)
    0x4aee9: v4aee9 = ISZERO vcfe
    0x4aeea: v4aeea = ISZERO v4aee9
    0x4aeec: MSTORE v4aee7, v4aeea
    0x4aeed: v4aeed(0x20) = CONST 
    0x4aeef: v4aeef = ADD v4aeed(0x20), v4aee7
    0x4aef0: v4aef0(0x40) = CONST 
    0x4aef2: v4aef2 = MLOAD v4aef0(0x40)
    0x4aef5: v4aef5 = SUB v4aeef, v4aef2
    0x4aef7: RETURN v4aef2, v4aef5

}

function PRICE_RATE_FIRST()() public {
    Begin block 0x6b1
    prev=[], succ=[0x6b8, 0x6bc]
    =================================
    0x6b2: v6b2 = CALLVALUE 
    0x6b3: v6b3 = ISZERO v6b2
    0x6b4: v6b4(0x6bc) = CONST 
    0x6b7: JUMPI v6b4(0x6bc), v6b3

    Begin block 0x6b8
    prev=[0x6b1], succ=[]
    =================================
    0x6b8: v6b8(0x0) = CONST 
    0x6bb: REVERT v6b8(0x0), v6b8(0x0)

    Begin block 0x6bc
    prev=[0x6b1], succ=[0xd01]
    =================================
    0x6bd: v6bd(0x4af17) = CONST 
    0x6c0: v6c0(0xd01) = CONST 
    0x6c3: JUMP v6c0(0xd01)

    Begin block 0xd01
    prev=[0x6bc], succ=[0x4af17]
    =================================
    0xd02: vd02(0x370) = CONST 
    0xd06: JUMP v6bd(0x4af17)

    Begin block 0x4af17
    prev=[0xd01], succ=[]
    =================================
    0x4af18: v4af18(0x40) = CONST 
    0x4af1a: v4af1a = MLOAD v4af18(0x40)
    0x4af1d: MSTORE v4af1a, vd02(0x370)
    0x4af1e: v4af1e(0x20) = CONST 
    0x4af20: v4af20 = ADD v4af1e(0x20), v4af1a
    0x4af21: v4af21(0x40) = CONST 
    0x4af23: v4af23 = MLOAD v4af21(0x40)
    0x4af26: v4af26 = SUB v4af20, v4af23
    0x4af28: RETURN v4af23, v4af26

}

function PRESALE_HOLDER()() public {
    Begin block 0x6d6
    prev=[], succ=[0x6dd, 0x6e1]
    =================================
    0x6d7: v6d7 = CALLVALUE 
    0x6d8: v6d8 = ISZERO v6d7
    0x6d9: v6d9(0x6e1) = CONST 
    0x6dc: JUMPI v6d9(0x6e1), v6d8

    Begin block 0x6dd
    prev=[0x6d6], succ=[]
    =================================
    0x6dd: v6dd(0x0) = CONST 
    0x6e0: REVERT v6dd(0x0), v6dd(0x0)

    Begin block 0x6e1
    prev=[0x6d6], succ=[0xd07]
    =================================
    0x6e2: v6e2(0x4af48) = CONST 
    0x6e5: v6e5(0xd07) = CONST 
    0x6e8: JUMP v6e5(0xd07)

    Begin block 0xd07
    prev=[0x6e1], succ=[0x4af48]
    =================================
    0xd08: vd08(0x577c25a81fa2401c5246f4a7d5ebaffa4b00aa) = CONST 
    0xd1d: JUMP v6e2(0x4af48)

    Begin block 0x4af48
    prev=[0xd07], succ=[]
    =================================
    0x4af49: v4af49(0x40) = CONST 
    0x4af4b: v4af4b = MLOAD v4af49(0x40)
    0x4af4c: v4af4c(0x1) = CONST 
    0x4af4e: v4af4e(0xa0) = CONST 
    0x4af50: v4af50(0x2) = CONST 
    0x4af52: v4af52(0x10000000000000000000000000000000000000000) = EXP v4af50(0x2), v4af4e(0xa0)
    0x4af53: v4af53(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4af52(0x10000000000000000000000000000000000000000), v4af4c(0x1)
    0x4af56: v4af56 = AND vd08(0x577c25a81fa2401c5246f4a7d5ebaffa4b00aa), v4af53(0xffffffffffffffffffffffffffffffffffffffff)
    0x4af58: MSTORE v4af4b, v4af56
    0x4af59: v4af59(0x20) = CONST 
    0x4af5b: v4af5b = ADD v4af59(0x20), v4af4b
    0x4af5c: v4af5c(0x40) = CONST 
    0x4af5e: v4af5e = MLOAD v4af5c(0x40)
    0x4af61: v4af61 = SUB v4af5b, v4af5e
    0x4af63: RETURN v4af5e, v4af61

}

function priceRate()() public {
    Begin block 0x705
    prev=[], succ=[0x70c, 0x710]
    =================================
    0x706: v706 = CALLVALUE 
    0x707: v707 = ISZERO v706
    0x708: v708(0x710) = CONST 
    0x70b: JUMPI v708(0x710), v707

    Begin block 0x70c
    prev=[0x705], succ=[]
    =================================
    0x70c: v70c(0x0) = CONST 
    0x70f: REVERT v70c(0x0), v70c(0x0)

    Begin block 0x710
    prev=[0x705], succ=[0x4af83]
    =================================
    0x711: v711(0x4af83) = CONST 
    0x714: v714(0xd1e) = CONST 
    0x717: v717_0 = CALLPRIVATE v714(0xd1e), v711(0x4af83)

    Begin block 0x4af83
    prev=[0x710], succ=[]
    =================================
    0x4af84: v4af84(0x40) = CONST 
    0x4af86: v4af86 = MLOAD v4af84(0x40)
    0x4af89: MSTORE v4af86, v717_0
    0x4af8a: v4af8a(0x20) = CONST 
    0x4af8c: v4af8c = ADD v4af8a(0x20), v4af86
    0x4af8d: v4af8d(0x40) = CONST 
    0x4af8f: v4af8f = MLOAD v4af8d(0x40)
    0x4af92: v4af92 = SUB v4af8c, v4af8f
    0x4af94: RETURN v4af8f, v4af92

}

function newOwner()() public {
    Begin block 0x72a
    prev=[], succ=[0x731, 0x735]
    =================================
    0x72b: v72b = CALLVALUE 
    0x72c: v72c = ISZERO v72b
    0x72d: v72d(0x735) = CONST 
    0x730: JUMPI v72d(0x735), v72c

    Begin block 0x731
    prev=[0x72a], succ=[]
    =================================
    0x731: v731(0x0) = CONST 
    0x734: REVERT v731(0x0), v731(0x0)

    Begin block 0x735
    prev=[0x72a], succ=[0xd9d]
    =================================
    0x736: v736(0x4afb4) = CONST 
    0x739: v739(0xd9d) = CONST 
    0x73c: JUMP v739(0xd9d)

    Begin block 0xd9d
    prev=[0x735], succ=[0x4afb4]
    =================================
    0xd9e: vd9e(0x1) = CONST 
    0xda0: vda0 = SLOAD vd9e(0x1)
    0xda1: vda1(0x1) = CONST 
    0xda3: vda3(0xa0) = CONST 
    0xda5: vda5(0x2) = CONST 
    0xda7: vda7(0x10000000000000000000000000000000000000000) = EXP vda5(0x2), vda3(0xa0)
    0xda8: vda8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda7(0x10000000000000000000000000000000000000000), vda1(0x1)
    0xda9: vda9 = AND vda8(0xffffffffffffffffffffffffffffffffffffffff), vda0
    0xdab: JUMP v736(0x4afb4)

    Begin block 0x4afb4
    prev=[0xd9d], succ=[]
    =================================
    0x4afb5: v4afb5(0x40) = CONST 
    0x4afb7: v4afb7 = MLOAD v4afb5(0x40)
    0x4afb8: v4afb8(0x1) = CONST 
    0x4afba: v4afba(0xa0) = CONST 
    0x4afbc: v4afbc(0x2) = CONST 
    0x4afbe: v4afbe(0x10000000000000000000000000000000000000000) = EXP v4afbc(0x2), v4afba(0xa0)
    0x4afbf: v4afbf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4afbe(0x10000000000000000000000000000000000000000), v4afb8(0x1)
    0x4afc2: v4afc2 = AND vda9, v4afbf(0xffffffffffffffffffffffffffffffffffffffff)
    0x4afc4: MSTORE v4afb7, v4afc2
    0x4afc5: v4afc5(0x20) = CONST 
    0x4afc7: v4afc7 = ADD v4afc5(0x20), v4afb7
    0x4afc8: v4afc8(0x40) = CONST 
    0x4afca: v4afca = MLOAD v4afc8(0x40)
    0x4afcd: v4afcd = SUB v4afc7, v4afca
    0x4afcf: RETURN v4afca, v4afcd

}

function buyWanCoin(address)() public {
    Begin block 0x759
    prev=[], succ=[0x4afef]
    =================================
    0x75a: v75a(0x4afef) = CONST 
    0x75d: v75d(0x1) = CONST 
    0x75f: v75f(0xa0) = CONST 
    0x761: v761(0x2) = CONST 
    0x763: v763(0x10000000000000000000000000000000000000000) = EXP v761(0x2), v75f(0xa0)
    0x764: v764(0xffffffffffffffffffffffffffffffffffffffff) = SUB v763(0x10000000000000000000000000000000000000000), v75d(0x1)
    0x765: v765(0x4) = CONST 
    0x767: v767 = CALLDATALOAD v765(0x4)
    0x768: v768 = AND v767, v764(0xffffffffffffffffffffffffffffffffffffffff)
    0x769: v769(0x863) = CONST 
    0x76c: v76c_0 = CALLPRIVATE v769(0x863), v768, v75a(0x4afef)

    Begin block 0x4afef
    prev=[0x759], succ=[]
    =================================
    0x4aff0: v4aff0(0x40) = CONST 
    0x4aff2: v4aff2 = MLOAD v4aff0(0x40)
    0x4aff4: v4aff4 = ISZERO v76c_0
    0x4aff5: v4aff5 = ISZERO v4aff4
    0x4aff7: MSTORE v4aff2, v4aff5
    0x4aff8: v4aff8(0x20) = CONST 
    0x4affa: v4affa = ADD v4aff8(0x20), v4aff2
    0x4affb: v4affb(0x40) = CONST 
    0x4affd: v4affd = MLOAD v4affb(0x40)
    0x4b000: v4b000 = SUB v4affa, v4affd
    0x4b002: RETURN v4affd, v4b000

}

function claimTokens(address)() public {
    Begin block 0x781
    prev=[], succ=[0x788, 0x78c]
    =================================
    0x782: v782 = CALLVALUE 
    0x783: v783 = ISZERO v782
    0x784: v784(0x78c) = CONST 
    0x787: JUMPI v784(0x78c), v783

    Begin block 0x788
    prev=[0x781], succ=[]
    =================================
    0x788: v788(0x0) = CONST 
    0x78b: REVERT v788(0x0), v788(0x0)

    Begin block 0x78c
    prev=[0x781], succ=[0x4b022]
    =================================
    0x78d: v78d(0x4b022) = CONST 
    0x790: v790(0x1) = CONST 
    0x792: v792(0xa0) = CONST 
    0x794: v794(0x2) = CONST 
    0x796: v796(0x10000000000000000000000000000000000000000) = EXP v794(0x2), v792(0xa0)
    0x797: v797(0xffffffffffffffffffffffffffffffffffffffff) = SUB v796(0x10000000000000000000000000000000000000000), v790(0x1)
    0x798: v798(0x4) = CONST 
    0x79a: v79a = CALLDATALOAD v798(0x4)
    0x79b: v79b = AND v79a, v797(0xffffffffffffffffffffffffffffffffffffffff)
    0x79c: v79c(0xdac) = CONST 
    0x79f: CALLPRIVATE v79c(0xdac), v79b, v78d(0x4b022)

    Begin block 0x4b022
    prev=[0x78c], succ=[]
    =================================
    0x4b023: STOP 

}

function MAX_CONTRIBUTION_DURATION()() public {
    Begin block 0x7a2
    prev=[], succ=[0x7a9, 0x7ad]
    =================================
    0x7a3: v7a3 = CALLVALUE 
    0x7a4: v7a4 = ISZERO v7a3
    0x7a5: v7a5(0x7ad) = CONST 
    0x7a8: JUMPI v7a5(0x7ad), v7a4

    Begin block 0x7a9
    prev=[0x7a2], succ=[]
    =================================
    0x7a9: v7a9(0x0) = CONST 
    0x7ac: REVERT v7a9(0x0), v7a9(0x0)

    Begin block 0x7ad
    prev=[0x7a2], succ=[0xe39]
    =================================
    0x7ae: v7ae(0x4b043) = CONST 
    0x7b1: v7b1(0xe39) = CONST 
    0x7b4: JUMP v7b1(0xe39)

    Begin block 0xe39
    prev=[0x7ad], succ=[0x4b043]
    =================================
    0xe3a: ve3a(0x1baf80) = CONST 
    0xe3f: JUMP v7ae(0x4b043)

    Begin block 0x4b043
    prev=[0xe39], succ=[]
    =================================
    0x4b044: v4b044(0x40) = CONST 
    0x4b046: v4b046 = MLOAD v4b044(0x40)
    0x4b049: MSTORE v4b046, ve3a(0x1baf80)
    0x4b04a: v4b04a(0x20) = CONST 
    0x4b04c: v4b04c = ADD v4b04a(0x20), v4b046
    0x4b04d: v4b04d(0x40) = CONST 
    0x4b04f: v4b04f = MLOAD v4b04d(0x40)
    0x4b052: v4b052 = SUB v4b04c, v4b04f
    0x4b054: RETURN v4b04f, v4b052

}

function changeWalletAddress(address)() public {
    Begin block 0x7c7
    prev=[], succ=[0x7ce, 0x7d2]
    =================================
    0x7c8: v7c8 = CALLVALUE 
    0x7c9: v7c9 = ISZERO v7c8
    0x7ca: v7ca(0x7d2) = CONST 
    0x7cd: JUMPI v7ca(0x7d2), v7c9

    Begin block 0x7ce
    prev=[0x7c7], succ=[]
    =================================
    0x7ce: v7ce(0x0) = CONST 
    0x7d1: REVERT v7ce(0x0), v7ce(0x0)

    Begin block 0x7d2
    prev=[0x7c7], succ=[0x4b074]
    =================================
    0x7d3: v7d3(0x4b074) = CONST 
    0x7d6: v7d6(0x1) = CONST 
    0x7d8: v7d8(0xa0) = CONST 
    0x7da: v7da(0x2) = CONST 
    0x7dc: v7dc(0x10000000000000000000000000000000000000000) = EXP v7da(0x2), v7d8(0xa0)
    0x7dd: v7dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7dc(0x10000000000000000000000000000000000000000), v7d6(0x1)
    0x7de: v7de(0x4) = CONST 
    0x7e0: v7e0 = CALLDATALOAD v7de(0x4)
    0x7e1: v7e1 = AND v7e0, v7dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x7e2: v7e2(0xe40) = CONST 
    0x7e5: CALLPRIVATE v7e2(0xe40), v7e1, v7d3(0x4b074)

    Begin block 0x4b074
    prev=[0x7d2], succ=[]
    =================================
    0x4b075: STOP 

}

function MINERS_STAKE()() public {
    Begin block 0x7e8
    prev=[], succ=[0x7ef, 0x7f3]
    =================================
    0x7e9: v7e9 = CALLVALUE 
    0x7ea: v7ea = ISZERO v7e9
    0x7eb: v7eb(0x7f3) = CONST 
    0x7ee: JUMPI v7eb(0x7f3), v7ea

    Begin block 0x7ef
    prev=[0x7e8], succ=[]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: REVERT v7ef(0x0), v7ef(0x0)

    Begin block 0x7f3
    prev=[0x7e8], succ=[0xe88]
    =================================
    0x7f4: v7f4(0x4b095) = CONST 
    0x7f7: v7f7(0xe88) = CONST 
    0x7fa: JUMP v7f7(0xe88)

    Begin block 0xe88
    prev=[0x7f3], succ=[0x4b095]
    =================================
    0xe89: ve89(0x64) = CONST 
    0xe8c: JUMP v7f4(0x4b095)

    Begin block 0x4b095
    prev=[0xe88], succ=[]
    =================================
    0x4b096: v4b096(0x40) = CONST 
    0x4b098: v4b098 = MLOAD v4b096(0x40)
    0x4b09b: MSTORE v4b098, ve89(0x64)
    0x4b09c: v4b09c(0x20) = CONST 
    0x4b09e: v4b09e = ADD v4b09c(0x20), v4b098
    0x4b09f: v4b09f(0x40) = CONST 
    0x4b0a1: v4b0a1 = MLOAD v4b09f(0x40)
    0x4b0a4: v4b0a4 = SUB v4b09e, v4b0a1
    0x4b0a6: RETURN v4b0a1, v4b0a4

}

function earlyReserveBeginTime()() public {
    Begin block 0x80d
    prev=[], succ=[0x814, 0x818]
    =================================
    0x80e: v80e = CALLVALUE 
    0x80f: v80f = ISZERO v80e
    0x810: v810(0x818) = CONST 
    0x813: JUMPI v810(0x818), v80f

    Begin block 0x814
    prev=[0x80d], succ=[]
    =================================
    0x814: v814(0x0) = CONST 
    0x817: REVERT v814(0x0), v814(0x0)

    Begin block 0x818
    prev=[0x80d], succ=[0xe8d]
    =================================
    0x819: v819(0x4b0c6) = CONST 
    0x81c: v81c(0xe8d) = CONST 
    0x81f: JUMP v81c(0xe8d)

    Begin block 0xe8d
    prev=[0x818], succ=[0x4b0c6]
    =================================
    0xe8e: ve8e(0x4) = CONST 
    0xe90: ve90 = SLOAD ve8e(0x4)
    0xe92: JUMP v819(0x4b0c6)

    Begin block 0x4b0c6
    prev=[0xe8d], succ=[]
    =================================
    0x4b0c7: v4b0c7(0x40) = CONST 
    0x4b0c9: v4b0c9 = MLOAD v4b0c7(0x40)
    0x4b0cc: MSTORE v4b0c9, ve90
    0x4b0cd: v4b0cd(0x20) = CONST 
    0x4b0cf: v4b0cf = ADD v4b0cd(0x20), v4b0c9
    0x4b0d0: v4b0d0(0x40) = CONST 
    0x4b0d2: v4b0d2 = MLOAD v4b0d0(0x40)
    0x4b0d5: v4b0d5 = SUB v4b0cf, v4b0d2
    0x4b0d7: RETURN v4b0d2, v4b0d5

}

function fullWhiteList(address)() public {
    Begin block 0x832
    prev=[], succ=[0x839, 0x83d]
    =================================
    0x833: v833 = CALLVALUE 
    0x834: v834 = ISZERO v833
    0x835: v835(0x83d) = CONST 
    0x838: JUMPI v835(0x83d), v834

    Begin block 0x839
    prev=[0x832], succ=[]
    =================================
    0x839: v839(0x0) = CONST 
    0x83c: REVERT v839(0x0), v839(0x0)

    Begin block 0x83d
    prev=[0x832], succ=[0xe93]
    =================================
    0x83e: v83e(0x4b0f7) = CONST 
    0x841: v841(0x1) = CONST 
    0x843: v843(0xa0) = CONST 
    0x845: v845(0x2) = CONST 
    0x847: v847(0x10000000000000000000000000000000000000000) = EXP v845(0x2), v843(0xa0)
    0x848: v848(0xffffffffffffffffffffffffffffffffffffffff) = SUB v847(0x10000000000000000000000000000000000000000), v841(0x1)
    0x849: v849(0x4) = CONST 
    0x84b: v84b = CALLDATALOAD v849(0x4)
    0x84c: v84c = AND v84b, v848(0xffffffffffffffffffffffffffffffffffffffff)
    0x84d: v84d(0xe93) = CONST 
    0x850: JUMP v84d(0xe93)

    Begin block 0xe93
    prev=[0x83d], succ=[0x4b0f7]
    =================================
    0xe94: ve94(0xa) = CONST 
    0xe96: ve96(0x20) = CONST 
    0xe98: MSTORE ve96(0x20), ve94(0xa)
    0xe99: ve99(0x0) = CONST 
    0xe9d: MSTORE ve99(0x0), v84c
    0xe9e: ve9e(0x40) = CONST 
    0xea1: vea1 = SHA3 ve99(0x0), ve9e(0x40)
    0xea2: vea2 = SLOAD vea1
    0xea4: JUMP v83e(0x4b0f7)

    Begin block 0x4b0f7
    prev=[0xe93], succ=[]
    =================================
    0x4b0f8: v4b0f8(0x40) = CONST 
    0x4b0fa: v4b0fa = MLOAD v4b0f8(0x40)
    0x4b0fd: MSTORE v4b0fa, vea2
    0x4b0fe: v4b0fe(0x20) = CONST 
    0x4b100: v4b100 = ADD v4b0fe(0x20), v4b0fa
    0x4b101: v4b101(0x40) = CONST 
    0x4b103: v4b103 = MLOAD v4b101(0x40)
    0x4b106: v4b106 = SUB v4b100, v4b103
    0x4b108: RETURN v4b103, v4b106

}

function 0x863(v863arg0, v863arg1) private {
    Begin block 0x863
    prev=[], succ=[0x872, 0x876]
    =================================
    0x864: v864(0x8) = CONST 
    0x866: v866 = SLOAD v864(0x8)
    0x867: v867(0x0) = CONST 
    0x86a: v86a(0xff) = CONST 
    0x86c: v86c = AND v86a(0xff), v866
    0x86d: v86d = ISZERO v86c
    0x86e: v86e(0x876) = CONST 
    0x871: JUMPI v86e(0x876), v86d

    Begin block 0x872
    prev=[0x863], succ=[]
    =================================
    0x872: v872(0x0) = CONST 
    0x875: REVERT v872(0x0), v872(0x0)

    Begin block 0x876
    prev=[0x863], succ=[0x889, 0x88d]
    =================================
    0x877: v877(0x3) = CONST 
    0x879: v879 = SLOAD v877(0x3)
    0x87a: v87a(0x1) = CONST 
    0x87c: v87c(0xa0) = CONST 
    0x87e: v87e(0x2) = CONST 
    0x880: v880(0x10000000000000000000000000000000000000000) = EXP v87e(0x2), v87c(0xa0)
    0x881: v881(0xffffffffffffffffffffffffffffffffffffffff) = SUB v880(0x10000000000000000000000000000000000000000), v87a(0x1)
    0x882: v882 = AND v881(0xffffffffffffffffffffffffffffffffffffffff), v879
    0x883: v883 = ISZERO v882
    0x884: v884 = ISZERO v883
    0x885: v885(0x88d) = CONST 
    0x888: JUMPI v885(0x88d), v884

    Begin block 0x889
    prev=[0x876], succ=[]
    =================================
    0x889: v889(0x0) = CONST 
    0x88c: REVERT v889(0x0), v889(0x0)

    Begin block 0x88d
    prev=[0x876], succ=[0x899, 0x89d]
    =================================
    0x88e: v88e(0x2) = CONST 
    0x890: v890 = SLOAD v88e(0x2)
    0x891: v891(0x7) = CONST 
    0x893: v893 = SLOAD v891(0x7)
    0x894: v894 = LT v893, v890
    0x895: v895(0x89d) = CONST 
    0x898: JUMPI v895(0x89d), v894

    Begin block 0x899
    prev=[0x88d], succ=[]
    =================================
    0x899: v899(0x0) = CONST 
    0x89c: REVERT v899(0x0), v899(0x0)

    Begin block 0x89d
    prev=[0x88d], succ=[0x8aa, 0x8ae]
    =================================
    0x89e: v89e(0x4) = CONST 
    0x8a0: v8a0 = SLOAD v89e(0x4)
    0x8a1: v8a1 = TIMESTAMP 
    0x8a4: v8a4 = LT v8a1, v8a0
    0x8a5: v8a5 = ISZERO v8a4
    0x8a6: v8a6(0x8ae) = CONST 
    0x8a9: JUMPI v8a6(0x8ae), v8a5

    Begin block 0x8aa
    prev=[0x89d], succ=[]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ad: REVERT v8aa(0x0), v8aa(0x0)

    Begin block 0x8ae
    prev=[0x89d], succ=[0x8ba, 0x8be]
    =================================
    0x8af: v8af(0x6) = CONST 
    0x8b1: v8b1 = SLOAD v8af(0x6)
    0x8b2: v8b2 = TIMESTAMP 
    0x8b5: v8b5 = LT v8b2, v8b1
    0x8b6: v8b6(0x8be) = CONST 
    0x8b9: JUMPI v8b6(0x8be), v8b5

    Begin block 0x8ba
    prev=[0x8ae], succ=[]
    =================================
    0x8ba: v8ba(0x0) = CONST 
    0x8bd: REVERT v8ba(0x0), v8ba(0x0)

    Begin block 0x8be
    prev=[0x8ae], succ=[0x8cf, 0x8d3]
    =================================
    0x8bf: v8bf(0x1) = CONST 
    0x8c1: v8c1(0xa0) = CONST 
    0x8c3: v8c3(0x2) = CONST 
    0x8c5: v8c5(0x10000000000000000000000000000000000000000) = EXP v8c3(0x2), v8c1(0xa0)
    0x8c6: v8c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c5(0x10000000000000000000000000000000000000000), v8bf(0x1)
    0x8c8: v8c8 = AND v863arg0, v8c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c9: v8c9 = ISZERO v8c8
    0x8ca: v8ca = ISZERO v8c9
    0x8cb: v8cb(0x8d3) = CONST 
    0x8ce: JUMPI v8cb(0x8d3), v8ca

    Begin block 0x8cf
    prev=[0x8be], succ=[]
    =================================
    0x8cf: v8cf(0x0) = CONST 
    0x8d2: REVERT v8cf(0x0), v8cf(0x0)

    Begin block 0x8d3
    prev=[0x8be], succ=[0x8e4, 0x8e8]
    =================================
    0x8d4: v8d4(0x16345785d8a0000) = CONST 
    0x8dd: v8dd = CALLVALUE 
    0x8de: v8de = LT v8dd, v8d4(0x16345785d8a0000)
    0x8df: v8df = ISZERO v8de
    0x8e0: v8e0(0x8e8) = CONST 
    0x8e3: JUMPI v8e0(0x8e8), v8df

    Begin block 0x8e4
    prev=[0x8d3], succ=[]
    =================================
    0x8e4: v8e4(0x0) = CONST 
    0x8e7: REVERT v8e4(0x0), v8e4(0x0)

    Begin block 0x8e8
    prev=[0x8d3], succ=[0x8f1]
    =================================
    0x8e9: v8e9(0x8f1) = CONST 
    0x8ec: v8ec = CALLER 
    0x8ed: v8ed(0xea5) = CONST 
    0x8f0: v8f0_0 = CALLPRIVATE v8ed(0xea5), v8ec, v8e9(0x8f1)

    Begin block 0x8f1
    prev=[0x8e8], succ=[0x8f7, 0x8fb]
    =================================
    0x8f2: v8f2 = ISZERO v8f0_0
    0x8f3: v8f3(0x8fb) = CONST 
    0x8f6: JUMPI v8f3(0x8fb), v8f2

    Begin block 0x8f7
    prev=[0x8f1], succ=[]
    =================================
    0x8f7: v8f7(0x0) = CONST 
    0x8fa: REVERT v8f7(0x0), v8f7(0x0)

    Begin block 0x8fb
    prev=[0x8f1], succ=[0x907, 0x90e]
    =================================
    0x8fc: v8fc(0x5) = CONST 
    0x8fe: v8fe = SLOAD v8fc(0x5)
    0x8ff: v8ff = TIMESTAMP 
    0x900: v900 = LT v8ff, v8fe
    0x902: v902 = ISZERO v900
    0x903: v903(0x90e) = CONST 
    0x906: JUMPI v903(0x90e), v902

    Begin block 0x907
    prev=[0x8fb], succ=[0x90e]
    =================================
    0x908: v908(0x4) = CONST 
    0x90a: v90a = SLOAD v908(0x4)
    0x90b: v90b = TIMESTAMP 
    0x90c: v90c = LT v90b, v90a
    0x90d: v90d = ISZERO v90c
    0x3884: v3884(0x90e) = CONST 
    0x38a4: JUMP v3884(0x90e)

    Begin block 0x90e
    prev=[0x8fb, 0x907], succ=[0x914, 0x921]
    =================================
    0x90e_0x0: v90e_0 = PHI v900, v90d
    0x90f: v90f = ISZERO v90e_0
    0x910: v910(0x921) = CONST 
    0x913: JUMPI v910(0x921), v90f

    Begin block 0x914
    prev=[0x90e], succ=[0x91c]
    =================================
    0x914: v914(0x91c) = CONST 
    0x918: v918(0xed2) = CONST 
    0x91b: CALLPRIVATE v918(0xed2), v863arg0, v914(0x91c)

    Begin block 0x91c
    prev=[0x914], succ=[0x94b]
    =================================
    0x91d: v91d(0x94b) = CONST 
    0x920: JUMP v91d(0x94b)

    Begin block 0x94b
    prev=[0x91c, 0x942], succ=[0x94c]
    =================================
    0x4284: v4284(0x94c) = CONST 
    0x42a4: JUMP v4284(0x94c)

    Begin block 0x94c
    prev=[0x94b], succ=[0x951]
    =================================
    0x94d: v94d(0x1) = CONST 
    0x4c84: v4c84(0x951) = CONST 
    0x4ca4: JUMP v4c84(0x951)

    Begin block 0x951
    prev=[0x94c], succ=[0x952]
    =================================
    0x5684: v5684(0x952) = CONST 
    0x56a4: JUMP v5684(0x952)

    Begin block 0x952
    prev=[0x951], succ=[0x9540x863]
    =================================
    0x6084: v6084(0x954) = CONST 
    0x60a4: JUMP v6084(0x954)

    Begin block 0x9540x863
    prev=[0x952], succ=[0x9560x863]
    =================================
    0x6a840x863: v8636a84(0x956) = CONST 
    0x6aa40x863: JUMP v8636a84(0x956)

    Begin block 0x9560x863
    prev=[0x9540x863], succ=[0x9570x863]
    =================================
    0x74840x863: v8637484(0x957) = CONST 
    0x74a40x863: JUMP v8637484(0x957)

    Begin block 0x9570x863
    prev=[0x9560x863], succ=[0x9580x863]
    =================================
    0x7e840x863: v8637e84(0x958) = CONST 
    0x7ea40x863: JUMP v8637e84(0x958)

    Begin block 0x9580x863
    prev=[0x9570x863], succ=[]
    =================================
    0x95c0x863: RETURNPRIVATE v863arg1, v94d(0x1)

    Begin block 0x921
    prev=[0x90e], succ=[0x92f, 0x933]
    =================================
    0x922: v922(0xba43b7400) = CONST 
    0x928: v928 = GASPRICE 
    0x929: v929 = GT v928, v922(0xba43b7400)
    0x92a: v92a = ISZERO v929
    0x92b: v92b(0x933) = CONST 
    0x92e: JUMPI v92b(0x933), v92a

    Begin block 0x92f
    prev=[0x921], succ=[]
    =================================
    0x92f: v92f(0x0) = CONST 
    0x932: REVERT v92f(0x0), v92f(0x0)

    Begin block 0x933
    prev=[0x921], succ=[0x93e, 0x942]
    =================================
    0x934: v934(0xb) = CONST 
    0x936: v936 = SLOAD v934(0xb)
    0x937: v937 = CALLVALUE 
    0x938: v938 = GT v937, v936
    0x939: v939 = ISZERO v938
    0x93a: v93a(0x942) = CONST 
    0x93d: JUMPI v93a(0x942), v939

    Begin block 0x93e
    prev=[0x933], succ=[]
    =================================
    0x93e: v93e(0x0) = CONST 
    0x941: REVERT v93e(0x0), v93e(0x0)

    Begin block 0x942
    prev=[0x933], succ=[0x94b]
    =================================
    0x943: v943(0x94b) = CONST 
    0x947: v947(0xf74) = CONST 
    0x94a: CALLPRIVATE v947(0xf74), v863arg0, v943(0x94b)

}

function 0x962(v962arg0, v962arg1, v962arg2, v962arg3) private {
    Begin block 0x962
    prev=[], succ=[0x97a, 0x97e]
    =================================
    0x963: v963(0x0) = CONST 
    0x966: v966 = SLOAD v963(0x0)
    0x967: v967 = CALLER 
    0x968: v968(0x1) = CONST 
    0x96a: v96a(0xa0) = CONST 
    0x96c: v96c(0x2) = CONST 
    0x96e: v96e(0x10000000000000000000000000000000000000000) = EXP v96c(0x2), v96a(0xa0)
    0x96f: v96f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96e(0x10000000000000000000000000000000000000000), v968(0x1)
    0x972: v972 = AND v96f(0xffffffffffffffffffffffffffffffffffffffff), v967
    0x974: v974 = AND v966, v96f(0xffffffffffffffffffffffffffffffffffffffff)
    0x975: v975 = EQ v974, v972
    0x976: v976(0x97e) = CONST 
    0x979: JUMPI v976(0x97e), v975

    Begin block 0x97a
    prev=[0x962], succ=[]
    =================================
    0x97a: v97a(0x0) = CONST 
    0x97d: REVERT v97a(0x0), v97a(0x0)

    Begin block 0x97e
    prev=[0x962], succ=[0x98a, 0x98e]
    =================================
    0x97f: v97f(0x4) = CONST 
    0x981: v981 = SLOAD v97f(0x4)
    0x982: v982 = TIMESTAMP 
    0x985: v985 = LT v982, v981
    0x986: v986(0x98e) = CONST 
    0x989: JUMPI v986(0x98e), v985

    Begin block 0x98a
    prev=[0x97e], succ=[]
    =================================
    0x98a: v98a(0x0) = CONST 
    0x98d: REVERT v98a(0x0), v98a(0x0)

    Begin block 0x98e
    prev=[0x97e], succ=[0x993]
    =================================
    0x98f: v98f(0x0) = CONST 
    0x8884: v8884(0x993) = CONST 
    0x88a4: JUMP v8884(0x993)

    Begin block 0x993
    prev=[0x98e, 0xa11], succ=[0x99d, 0xa1c0x962]
    =================================
    0x993_0x1: v993_1 = PHI v98f(0x0), va16
    0x995: v995 = MLOAD v962arg2
    0x997: v997 = LT v993_1, v995
    0x998: v998 = ISZERO v997
    0x999: v999(0xa1c) = CONST 
    0x99c: JUMPI v999(0xa1c), v998

    Begin block 0x99d
    prev=[0x993], succ=[0x9ac, 0x9ad]
    =================================
    0x99d_0x1: v99d_1 = PHI v98f(0x0), va16
    0x99e: v99e(0x9) = CONST 
    0x9a0: v9a0(0x0) = CONST 
    0x9a5: v9a5 = MLOAD v962arg2
    0x9a7: v9a7 = LT v99d_1, v9a5
    0x9a8: v9a8(0x9ad) = CONST 
    0x9ab: JUMPI v9a8(0x9ad), v9a7

    Begin block 0x9ac
    prev=[0x99d], succ=[]
    =================================
    0x9ac: THROW 

    Begin block 0x9ad
    prev=[0x99d], succ=[0x9eb, 0x9ec]
    =================================
    0x9ad_0x0: v9ad_0 = PHI v98f(0x0), va16
    0x9ad_0x6: v9ad_6 = PHI v98f(0x0), va16
    0x9af: v9af(0x20) = CONST 
    0x9b1: v9b1 = ADD v9af(0x20), v962arg2
    0x9b3: v9b3(0x20) = CONST 
    0x9b5: v9b5 = MUL v9b3(0x20), v9ad_0
    0x9b6: v9b6 = ADD v9b5, v9b1
    0x9b7: v9b7 = MLOAD v9b6
    0x9b8: v9b8(0x1) = CONST 
    0x9ba: v9ba(0xa0) = CONST 
    0x9bc: v9bc(0x2) = CONST 
    0x9be: v9be(0x10000000000000000000000000000000000000000) = EXP v9bc(0x2), v9ba(0xa0)
    0x9bf: v9bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9be(0x10000000000000000000000000000000000000000), v9b8(0x1)
    0x9c0: v9c0 = AND v9bf(0xffffffffffffffffffffffffffffffffffffffff), v9b7
    0x9c1: v9c1(0x1) = CONST 
    0x9c3: v9c3(0xa0) = CONST 
    0x9c5: v9c5(0x2) = CONST 
    0x9c7: v9c7(0x10000000000000000000000000000000000000000) = EXP v9c5(0x2), v9c3(0xa0)
    0x9c8: v9c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c7(0x10000000000000000000000000000000000000000), v9c1(0x1)
    0x9c9: v9c9 = AND v9c8(0xffffffffffffffffffffffffffffffffffffffff), v9c0
    0x9cb: MSTORE v9a0(0x0), v9c9
    0x9cc: v9cc(0x20) = CONST 
    0x9ce: v9ce = ADD v9cc(0x20), v9a0(0x0)
    0x9d1: MSTORE v9ce, v99e(0x9)
    0x9d2: v9d2(0x20) = CONST 
    0x9d4: v9d4 = ADD v9d2(0x20), v9ce
    0x9d5: v9d5(0x0) = CONST 
    0x9d7: v9d7 = SHA3 v9d5(0x0), v9d4
    0x9da: SSTORE v9d7, v962arg1
    0x9dd: v9dd(0xa) = CONST 
    0x9df: v9df(0x0) = CONST 
    0x9e4: v9e4 = MLOAD v962arg2
    0x9e6: v9e6 = LT v9ad_6, v9e4
    0x9e7: v9e7(0x9ec) = CONST 
    0x9ea: JUMPI v9e7(0x9ec), v9e6

    Begin block 0x9eb
    prev=[0x9ad], succ=[]
    =================================
    0x9eb: THROW 

    Begin block 0x9ec
    prev=[0x9ad], succ=[0xa11]
    =================================
    0x9ec_0x0: v9ec_0 = PHI v98f(0x0), va16
    0x9ee: v9ee(0x20) = CONST 
    0x9f0: v9f0 = ADD v9ee(0x20), v962arg2
    0x9f2: v9f2(0x20) = CONST 
    0x9f4: v9f4 = MUL v9f2(0x20), v9ec_0
    0x9f5: v9f5 = ADD v9f4, v9f0
    0x9f6: v9f6 = MLOAD v9f5
    0x9f7: v9f7(0x1) = CONST 
    0x9f9: v9f9(0xa0) = CONST 
    0x9fb: v9fb(0x2) = CONST 
    0x9fd: v9fd(0x10000000000000000000000000000000000000000) = EXP v9fb(0x2), v9f9(0xa0)
    0x9fe: v9fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9fd(0x10000000000000000000000000000000000000000), v9f7(0x1)
    0x9ff: v9ff = AND v9fe(0xffffffffffffffffffffffffffffffffffffffff), v9f6
    0xa01: MSTORE v9df(0x0), v9ff
    0xa02: va02(0x20) = CONST 
    0xa05: va05 = ADD v9df(0x0), va02(0x20)
    0xa09: MSTORE va05, v9dd(0xa)
    0xa0a: va0a(0x40) = CONST 
    0xa0c: va0c = ADD va0a(0x40), v9df(0x0)
    0xa0d: va0d(0x0) = CONST 
    0xa0f: va0f = SHA3 va0d(0x0), va0c
    0xa10: SSTORE va0f, v962arg0
    0x9284: v9284(0xa11) = CONST 
    0x92a4: JUMP v9284(0xa11)

    Begin block 0xa11
    prev=[0x9ec], succ=[0x993]
    =================================
    0xa11_0x1: va11_1 = PHI v98f(0x0), va16
    0xa12: va12(0x1) = CONST 
    0xa16: va16 = ADD va11_1, va12(0x1)
    0xa18: va18(0x993) = CONST 
    0xa1b: JUMP va18(0x993)

    Begin block 0xa1c0x962
    prev=[0x993], succ=[0xa1d0x962]
    =================================
    0x9c840x962: v9629c84(0xa1d) = CONST 
    0x9ca40x962: JUMP v9629c84(0xa1d)

    Begin block 0xa1d0x962
    prev=[0xa1c0x962], succ=[0xa1e0x962]
    =================================
    0xa6840x962: v962a684(0xa1e) = CONST 
    0xa6a40x962: JUMP v962a684(0xa1e)

    Begin block 0xa1e0x962
    prev=[0xa1d0x962], succ=[0xdb5490x962]
    =================================
    0xb0840x962: v962b084(0xdb549) = CONST 
    0xb0a40x962: JUMP v962b084(0xdb549)

    Begin block 0xdb5490x962
    prev=[0xa1e0x962], succ=[]
    =================================
    0xdb54e0x962: RETURNPRIVATE v962arg3

}

function 0xa84(va84arg0, va84arg1) private {
    Begin block 0xa84
    prev=[], succ=[0xa97, 0xa9b]
    =================================
    0xa85: va85(0x3) = CONST 
    0xa87: va87 = SLOAD va85(0x3)
    0xa88: va88(0x1) = CONST 
    0xa8a: va8a(0xa0) = CONST 
    0xa8c: va8c(0x2) = CONST 
    0xa8e: va8e(0x10000000000000000000000000000000000000000) = EXP va8c(0x2), va8a(0xa0)
    0xa8f: va8f(0xffffffffffffffffffffffffffffffffffffffff) = SUB va8e(0x10000000000000000000000000000000000000000), va88(0x1)
    0xa90: va90 = AND va8f(0xffffffffffffffffffffffffffffffffffffffff), va87
    0xa91: va91 = ISZERO va90
    0xa92: va92 = ISZERO va91
    0xa93: va93(0xa9b) = CONST 
    0xa96: JUMPI va93(0xa9b), va92

    Begin block 0xa97
    prev=[0xa84], succ=[]
    =================================
    0xa97: va97(0x0) = CONST 
    0xa9a: REVERT va97(0x0), va97(0x0)

    Begin block 0xa9b
    prev=[0xa84], succ=[0xab2, 0xab6]
    =================================
    0xa9c: va9c(0x0) = CONST 
    0xa9e: va9e = SLOAD va9c(0x0)
    0xa9f: va9f = CALLER 
    0xaa0: vaa0(0x1) = CONST 
    0xaa2: vaa2(0xa0) = CONST 
    0xaa4: vaa4(0x2) = CONST 
    0xaa6: vaa6(0x10000000000000000000000000000000000000000) = EXP vaa4(0x2), vaa2(0xa0)
    0xaa7: vaa7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa6(0x10000000000000000000000000000000000000000), vaa0(0x1)
    0xaaa: vaaa = AND vaa7(0xffffffffffffffffffffffffffffffffffffffff), va9f
    0xaac: vaac = AND va9e, vaa7(0xffffffffffffffffffffffffffffffffffffffff)
    0xaad: vaad = EQ vaac, vaaa
    0xaae: vaae(0xab6) = CONST 
    0xab1: JUMPI vaae(0xab6), vaad

    Begin block 0xab2
    prev=[0xa9b], succ=[]
    =================================
    0xab2: vab2(0x0) = CONST 
    0xab5: REVERT vab2(0x0), vab2(0x0)

    Begin block 0xab6
    prev=[0xa9b], succ=[0xac2, 0xac6]
    =================================
    0xab7: vab7(0x6) = CONST 
    0xab9: vab9 = SLOAD vab7(0x6)
    0xaba: vaba = TIMESTAMP 
    0xabd: vabd = LT vaba, vab9
    0xabe: vabe(0xac6) = CONST 
    0xac1: JUMPI vabe(0xac6), vabd

    Begin block 0xac2
    prev=[0xab6], succ=[]
    =================================
    0xac2: vac2(0x0) = CONST 
    0xac5: REVERT vac2(0x0), vac2(0x0)

    Begin block 0xac6
    prev=[0xab6], succ=[0xacc]
    =================================
    0xac7: vac7(0xb) = CONST 
    0xacb: SSTORE vac7(0xb), va84arg0
    0xba84: vba84(0xacc) = CONST 
    0xbaa4: JUMP vba84(0xacc)

    Begin block 0xacc
    prev=[0xac6], succ=[0xacd]
    =================================
    0xc484: vc484(0xacd) = CONST 
    0xc4a4: JUMP vc484(0xacd)

    Begin block 0xacd
    prev=[0xacc], succ=[0xacf]
    =================================
    0xce84: vce84(0xacf) = CONST 
    0xcea4: JUMP vce84(0xacf)

    Begin block 0xacf
    prev=[0xacd], succ=[0xad0]
    =================================
    0xd884: vd884(0xad0) = CONST 
    0xd8a4: JUMP vd884(0xad0)

    Begin block 0xad0
    prev=[0xacf], succ=[]
    =================================
    0xad2: RETURNPRIVATE va84arg1

}

function 0xad3(vad3arg0) private {
    Begin block 0xad3
    prev=[], succ=[0xae1, 0x4b128]
    =================================
    0xad4: vad4(0x0) = CONST 
    0xad6: vad6(0x6) = CONST 
    0xad8: vad8 = SLOAD vad6(0x6)
    0xad9: vad9 = TIMESTAMP 
    0xada: vada = LT vad9, vad8
    0xadc: vadc = ISZERO vada
    0xadd: vadd(0x4b128) = CONST 
    0xae0: JUMPI vadd(0x4b128), vadc

    Begin block 0xae1
    prev=[0xad3], succ=[0xfee37]
    =================================
    0xae2: vae2(0x2) = CONST 
    0xae4: vae4 = SLOAD vae2(0x2)
    0xae5: vae5(0x7) = CONST 
    0xae7: vae7 = SLOAD vae5(0x7)
    0xae8: vae8 = LT vae7, vae4
    0xe284: ve284(0xfee37) = CONST 
    0xe2a4: JUMP ve284(0xfee37)

    Begin block 0xfee37
    prev=[0xae1], succ=[0x12bc07]
    =================================
    0x10cfd2: v10cfd2(0x12bc07) = CONST 
    0x10cff2: JUMP v10cfd2(0x12bc07)

    Begin block 0x12bc07
    prev=[0xfee37], succ=[]
    =================================
    0x12bc09: RETURNPRIVATE vad3arg0, vae8

    Begin block 0x4b128
    prev=[0xad3], succ=[0x12bb76]
    =================================
    0x592c3: v592c3(0x12bb76) = CONST 
    0x592e3: JUMP v592c3(0x12bb76)

    Begin block 0x12bb76
    prev=[0x4b128], succ=[]
    =================================
    0x12bb78: RETURNPRIVATE vad3arg0, vada

}

function 0xaef(vaefarg0) private {
    Begin block 0xaef
    prev=[], succ=[0xb06, 0xb0a]
    =================================
    0xaf0: vaf0(0x3) = CONST 
    0xaf2: vaf2 = SLOAD vaf0(0x3)
    0xaf3: vaf3 = CALLER 
    0xaf4: vaf4(0x1) = CONST 
    0xaf6: vaf6(0xa0) = CONST 
    0xaf8: vaf8(0x2) = CONST 
    0xafa: vafa(0x10000000000000000000000000000000000000000) = EXP vaf8(0x2), vaf6(0xa0)
    0xafb: vafb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vafa(0x10000000000000000000000000000000000000000), vaf4(0x1)
    0xafe: vafe = AND vafb(0xffffffffffffffffffffffffffffffffffffffff), vaf3
    0xb00: vb00 = AND vaf2, vafb(0xffffffffffffffffffffffffffffffffffffffff)
    0xb01: vb01 = EQ vb00, vafe
    0xb02: vb02(0xb0a) = CONST 
    0xb05: JUMPI vb02(0xb0a), vb01

    Begin block 0xb06
    prev=[0xaef], succ=[]
    =================================
    0xb06: vb06(0x0) = CONST 
    0xb09: REVERT vb06(0x0), vb06(0x0)

    Begin block 0xb0a
    prev=[0xaef], succ=[0xb18]
    =================================
    0xb0b: vb0b(0x8) = CONST 
    0xb0e: vb0e = SLOAD vb0b(0x8)
    0xb0f: vb0f(0xff) = CONST 
    0xb11: vb11(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb0f(0xff)
    0xb12: vb12 = AND vb11(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb0e
    0xb13: vb13(0x1) = CONST 
    0xb15: vb15 = OR vb13(0x1), vb12
    0xb17: SSTORE vb0b(0x8), vb15
    0xf684: vf684(0xb18) = CONST 
    0xf6a4: JUMP vf684(0xb18)

    Begin block 0xb18
    prev=[0xb0a], succ=[0xb19]
    =================================
    0x10084: v10084(0xb19) = CONST 
    0x100a4: JUMP v10084(0xb19)

    Begin block 0xb19
    prev=[0xb18], succ=[]
    =================================
    0xb1a: RETURNPRIVATE vaefarg0

}

function 0xb31(vb31arg0) private {
    Begin block 0xb31
    prev=[], succ=[0xb48, 0xb4c]
    =================================
    0xb32: vb32(0x3) = CONST 
    0xb34: vb34 = SLOAD vb32(0x3)
    0xb35: vb35 = CALLER 
    0xb36: vb36(0x1) = CONST 
    0xb38: vb38(0xa0) = CONST 
    0xb3a: vb3a(0x2) = CONST 
    0xb3c: vb3c(0x10000000000000000000000000000000000000000) = EXP vb3a(0x2), vb38(0xa0)
    0xb3d: vb3d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb3c(0x10000000000000000000000000000000000000000), vb36(0x1)
    0xb40: vb40 = AND vb3d(0xffffffffffffffffffffffffffffffffffffffff), vb35
    0xb42: vb42 = AND vb34, vb3d(0xffffffffffffffffffffffffffffffffffffffff)
    0xb43: vb43 = EQ vb42, vb40
    0xb44: vb44(0xb4c) = CONST 
    0xb47: JUMPI vb44(0xb4c), vb43

    Begin block 0xb48
    prev=[0xb31], succ=[]
    =================================
    0xb48: vb48(0x0) = CONST 
    0xb4b: REVERT vb48(0x0), vb48(0x0)

    Begin block 0xb4c
    prev=[0xb31], succ=[0xb57]
    =================================
    0xb4d: vb4d(0x8) = CONST 
    0xb50: vb50 = SLOAD vb4d(0x8)
    0xb51: vb51(0xff) = CONST 
    0xb53: vb53(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb51(0xff)
    0xb54: vb54 = AND vb53(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb50
    0xb56: SSTORE vb4d(0x8), vb54
    0x10a84: v10a84(0xb57) = CONST 
    0x10aa4: JUMP v10a84(0xb57)

    Begin block 0xb57
    prev=[0xb4c], succ=[0xb58]
    =================================
    0x11484: v11484(0xb58) = CONST 
    0x114a4: JUMP v11484(0xb58)

    Begin block 0xb58
    prev=[0xb57], succ=[]
    =================================
    0xb59: RETURNPRIVATE vb31arg0

}

function 0xb66(vb66arg0) private {
    Begin block 0xb66
    prev=[], succ=[0xb7e, 0x59303]
    =================================
    0xb67: vb67(0x1) = CONST 
    0xb69: vb69 = SLOAD vb67(0x1)
    0xb6a: vb6a = CALLER 
    0xb6b: vb6b(0x1) = CONST 
    0xb6d: vb6d(0xa0) = CONST 
    0xb6f: vb6f(0x2) = CONST 
    0xb71: vb71(0x10000000000000000000000000000000000000000) = EXP vb6f(0x2), vb6d(0xa0)
    0xb72: vb72(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb71(0x10000000000000000000000000000000000000000), vb6b(0x1)
    0xb75: vb75 = AND vb72(0xffffffffffffffffffffffffffffffffffffffff), vb6a
    0xb77: vb77 = AND vb69, vb72(0xffffffffffffffffffffffffffffffffffffffff)
    0xb78: vb78 = EQ vb77, vb75
    0xb79: vb79 = ISZERO vb78
    0xb7a: vb7a(0x59303) = CONST 
    0xb7d: JUMPI vb7a(0x59303), vb79

    Begin block 0xb7e
    prev=[0xb66], succ=[0xbad]
    =================================
    0xb7e: vb7e(0x1) = CONST 
    0xb80: vb80 = SLOAD vb7e(0x1)
    0xb81: vb81(0x0) = CONST 
    0xb84: vb84 = SLOAD vb81(0x0)
    0xb85: vb85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9a: vb9a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb85(0xffffffffffffffffffffffffffffffffffffffff)
    0xb9b: vb9b = AND vb9a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb84
    0xb9c: vb9c(0x1) = CONST 
    0xb9e: vb9e(0xa0) = CONST 
    0xba0: vba0(0x2) = CONST 
    0xba2: vba2(0x10000000000000000000000000000000000000000) = EXP vba0(0x2), vb9e(0xa0)
    0xba3: vba3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba2(0x10000000000000000000000000000000000000000), vb9c(0x1)
    0xba6: vba6 = AND vb80, vba3(0xffffffffffffffffffffffffffffffffffffffff)
    0xbaa: vbaa = OR vba6, vb9b
    0xbac: SSTORE vb81(0x0), vbaa
    0x11e84: v11e84(0xbad) = CONST 
    0x11ea4: JUMP v11e84(0xbad)

    Begin block 0xbad
    prev=[0xb7e], succ=[0xbae]
    =================================
    0x12884: v12884(0xbae) = CONST 
    0x128a4: JUMP v12884(0xbae)

    Begin block 0xbae
    prev=[0xbad], succ=[]
    =================================
    0xbaf: RETURNPRIVATE vb66arg0

    Begin block 0x59303
    prev=[0xb66], succ=[]
    =================================
    0x59304: RETURNPRIVATE vb66arg0

}

function 0xbea(vbeaarg0, vbeaarg1, vbeaarg2) private {
    Begin block 0xbea
    prev=[], succ=[0xc02, 0xc06]
    =================================
    0xbeb: vbeb(0x0) = CONST 
    0xbee: vbee = SLOAD vbeb(0x0)
    0xbef: vbef = CALLER 
    0xbf0: vbf0(0x1) = CONST 
    0xbf2: vbf2(0xa0) = CONST 
    0xbf4: vbf4(0x2) = CONST 
    0xbf6: vbf6(0x10000000000000000000000000000000000000000) = EXP vbf4(0x2), vbf2(0xa0)
    0xbf7: vbf7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbf6(0x10000000000000000000000000000000000000000), vbf0(0x1)
    0xbfa: vbfa = AND vbf7(0xffffffffffffffffffffffffffffffffffffffff), vbef
    0xbfc: vbfc = AND vbee, vbf7(0xffffffffffffffffffffffffffffffffffffffff)
    0xbfd: vbfd = EQ vbfc, vbfa
    0xbfe: vbfe(0xc06) = CONST 
    0xc01: JUMPI vbfe(0xc06), vbfd

    Begin block 0xc02
    prev=[0xbea], succ=[]
    =================================
    0xc02: vc02(0x0) = CONST 
    0xc05: REVERT vc02(0x0), vc02(0x0)

    Begin block 0xc06
    prev=[0xbea], succ=[0xc12, 0xc16]
    =================================
    0xc07: vc07(0x6) = CONST 
    0xc09: vc09 = SLOAD vc07(0x6)
    0xc0a: vc0a = TIMESTAMP 
    0xc0d: vc0d = LT vc0a, vc09
    0xc0e: vc0e(0xc16) = CONST 
    0xc11: JUMPI vc0e(0xc16), vc0d

    Begin block 0xc12
    prev=[0xc06], succ=[]
    =================================
    0xc12: vc12(0x0) = CONST 
    0xc15: REVERT vc12(0x0), vc12(0x0)

    Begin block 0xc16
    prev=[0xc06], succ=[0xc1e]
    =================================
    0xc17: vc17(0xc1e) = CONST 
    0xc1a: vc1a(0xad3) = CONST 
    0xc1d: vc1d_0 = CALLPRIVATE vc1a(0xad3), vc17(0xc1e)

    Begin block 0xc1e
    prev=[0xc16], succ=[0xc25, 0xc29]
    =================================
    0xc1f: vc1f = ISZERO vc1d_0
    0xc20: vc20 = ISZERO vc1f
    0xc21: vc21(0xc29) = CONST 
    0xc24: JUMPI vc21(0xc29), vc20

    Begin block 0xc25
    prev=[0xc1e], succ=[]
    =================================
    0xc25: vc25(0x0) = CONST 
    0xc28: REVERT vc25(0x0), vc25(0x0)

    Begin block 0xc29
    prev=[0xc1e], succ=[0xc2e]
    =================================
    0xc2a: vc2a(0x0) = CONST 
    0x13284: v13284(0xc2e) = CONST 
    0x132a4: JUMP v13284(0xc2e)

    Begin block 0xc2e
    prev=[0xc29, 0xc6d], succ=[0xc38, 0x59324]
    =================================
    0xc2e_0x1: vc2e_1 = PHI vc2a(0x0), vc72
    0xc30: vc30 = MLOAD vbeaarg1
    0xc32: vc32 = LT vc2e_1, vc30
    0xc33: vc33 = ISZERO vc32
    0xc34: vc34(0x59324) = CONST 
    0xc37: JUMPI vc34(0x59324), vc33

    Begin block 0xc38
    prev=[0xc2e], succ=[0xc47, 0xc48]
    =================================
    0xc38_0x1: vc38_1 = PHI vc2a(0x0), vc72
    0xc39: vc39(0xa) = CONST 
    0xc3b: vc3b(0x0) = CONST 
    0xc40: vc40 = MLOAD vbeaarg1
    0xc42: vc42 = LT vc38_1, vc40
    0xc43: vc43(0xc48) = CONST 
    0xc46: JUMPI vc43(0xc48), vc42

    Begin block 0xc47
    prev=[0xc38], succ=[]
    =================================
    0xc47: THROW 

    Begin block 0xc48
    prev=[0xc38], succ=[0xc6d]
    =================================
    0xc48_0x0: vc48_0 = PHI vc2a(0x0), vc72
    0xc4a: vc4a(0x20) = CONST 
    0xc4c: vc4c = ADD vc4a(0x20), vbeaarg1
    0xc4e: vc4e(0x20) = CONST 
    0xc50: vc50 = MUL vc4e(0x20), vc48_0
    0xc51: vc51 = ADD vc50, vc4c
    0xc52: vc52 = MLOAD vc51
    0xc53: vc53(0x1) = CONST 
    0xc55: vc55(0xa0) = CONST 
    0xc57: vc57(0x2) = CONST 
    0xc59: vc59(0x10000000000000000000000000000000000000000) = EXP vc57(0x2), vc55(0xa0)
    0xc5a: vc5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc59(0x10000000000000000000000000000000000000000), vc53(0x1)
    0xc5b: vc5b = AND vc5a(0xffffffffffffffffffffffffffffffffffffffff), vc52
    0xc5d: MSTORE vc3b(0x0), vc5b
    0xc5e: vc5e(0x20) = CONST 
    0xc61: vc61 = ADD vc3b(0x0), vc5e(0x20)
    0xc65: MSTORE vc61, vc39(0xa)
    0xc66: vc66(0x40) = CONST 
    0xc68: vc68 = ADD vc66(0x40), vc3b(0x0)
    0xc69: vc69(0x0) = CONST 
    0xc6b: vc6b = SHA3 vc69(0x0), vc68
    0xc6c: SSTORE vc6b, vbeaarg0
    0x13c84: v13c84(0xc6d) = CONST 
    0x13ca4: JUMP v13c84(0xc6d)

    Begin block 0xc6d
    prev=[0xc48], succ=[0xc2e]
    =================================
    0xc6d_0x1: vc6d_1 = PHI vc2a(0x0), vc72
    0xc6e: vc6e(0x1) = CONST 
    0xc72: vc72 = ADD vc6d_1, vc6e(0x1)
    0xc74: vc74(0xc2e) = CONST 
    0xc77: JUMP vc74(0xc2e)

    Begin block 0x59324
    prev=[0xc2e], succ=[]
    =================================
    0x59329: RETURNPRIVATE vbeaarg2

}

function 0xc9b(vc9barg0, vc9barg1) private {
    Begin block 0xc9b
    prev=[], succ=[0xcb2, 0xcb6]
    =================================
    0xc9c: vc9c(0x0) = CONST 
    0xc9e: vc9e = SLOAD vc9c(0x0)
    0xc9f: vc9f = CALLER 
    0xca0: vca0(0x1) = CONST 
    0xca2: vca2(0xa0) = CONST 
    0xca4: vca4(0x2) = CONST 
    0xca6: vca6(0x10000000000000000000000000000000000000000) = EXP vca4(0x2), vca2(0xa0)
    0xca7: vca7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca6(0x10000000000000000000000000000000000000000), vca0(0x1)
    0xcaa: vcaa = AND vca7(0xffffffffffffffffffffffffffffffffffffffff), vc9f
    0xcac: vcac = AND vc9e, vca7(0xffffffffffffffffffffffffffffffffffffffff)
    0xcad: vcad = EQ vcac, vcaa
    0xcae: vcae(0xcb6) = CONST 
    0xcb1: JUMPI vcae(0xcb6), vcad

    Begin block 0xcb2
    prev=[0xc9b], succ=[]
    =================================
    0xcb2: vcb2(0x0) = CONST 
    0xcb5: REVERT vcb2(0x0), vcb2(0x0)

    Begin block 0xcb6
    prev=[0xc9b], succ=[0xcdf]
    =================================
    0xcb7: vcb7(0x1) = CONST 
    0xcba: vcba = SLOAD vcb7(0x1)
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd0: vcd0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcbb(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd1: vcd1 = AND vcd0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcba
    0xcd2: vcd2(0x1) = CONST 
    0xcd4: vcd4(0xa0) = CONST 
    0xcd6: vcd6(0x2) = CONST 
    0xcd8: vcd8(0x10000000000000000000000000000000000000000) = EXP vcd6(0x2), vcd4(0xa0)
    0xcd9: vcd9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcd8(0x10000000000000000000000000000000000000000), vcd2(0x1)
    0xcdb: vcdb = AND vc9barg0, vcd9(0xffffffffffffffffffffffffffffffffffffffff)
    0xcdc: vcdc = OR vcdb, vcd1
    0xcde: SSTORE vcb7(0x1), vcdc
    0x16484: v16484(0xcdf) = CONST 
    0x164a4: JUMP v16484(0xcdf)

    Begin block 0xcdf
    prev=[0xcb6], succ=[0xce0]
    =================================
    0x16e84: v16e84(0xce0) = CONST 
    0x16ea4: JUMP v16e84(0xce0)

    Begin block 0xce0
    prev=[0xcdf], succ=[]
    =================================
    0xce2: RETURNPRIVATE vc9barg1

}

function 0xd1e(vd1earg0) private {
    Begin block 0xd1e
    prev=[], succ=[0xd2d, 0xd38]
    =================================
    0xd1f: vd1f(0x0) = CONST 
    0xd21: vd21 = TIMESTAMP 
    0xd22: vd22(0x4) = CONST 
    0xd24: vd24 = SLOAD vd22(0x4)
    0xd25: vd25 = GT vd24, vd21
    0xd26: vd26 = ISZERO vd25
    0xd28: vd28 = ISZERO vd26
    0xd29: vd29(0xd38) = CONST 
    0xd2c: JUMPI vd29(0xd38), vd28

    Begin block 0xd2d
    prev=[0xd1e], succ=[0xd38]
    =================================
    0xd2e: vd2e(0x5) = CONST 
    0xd30: vd30 = SLOAD vd2e(0x5)
    0xd31: vd31(0x93a80) = CONST 
    0xd35: vd35 = ADD vd31(0x93a80), vd30
    0xd36: vd36 = TIMESTAMP 
    0xd37: vd37 = LT vd36, vd35
    0x17884: v17884(0xd38) = CONST 
    0x178a4: JUMP v17884(0xd38)

    Begin block 0xd38
    prev=[0xd1e, 0xd2d], succ=[0xd3e, 0xd46]
    =================================
    0xd38_0x0: vd38_0 = PHI vd26, vd37
    0xd39: vd39 = ISZERO vd38_0
    0xd3a: vd3a(0xd46) = CONST 
    0xd3d: JUMPI vd3a(0xd46), vd39

    Begin block 0xd3e
    prev=[0xd38], succ=[0x59349]
    =================================
    0xd3f: vd3f(0x370) = CONST 
    0xd42: vd42(0x59349) = CONST 
    0xd45: JUMP vd42(0x59349)

    Begin block 0x59349
    prev=[0xd3e], succ=[]
    =================================
    0x5934b: RETURNPRIVATE vd1earg0, vd3f(0x370)

    Begin block 0xd46
    prev=[0xd38], succ=[0xd58, 0xd63]
    =================================
    0xd47: vd47 = TIMESTAMP 
    0xd48: vd48(0x5) = CONST 
    0xd4a: vd4a = SLOAD vd48(0x5)
    0xd4b: vd4b(0x93a80) = CONST 
    0xd4f: vd4f = ADD vd4b(0x93a80), vd4a
    0xd50: vd50 = GT vd4f, vd47
    0xd51: vd51 = ISZERO vd50
    0xd53: vd53 = ISZERO vd51
    0xd54: vd54(0xd63) = CONST 
    0xd57: JUMPI vd54(0xd63), vd53

    Begin block 0xd58
    prev=[0xd46], succ=[0xd63]
    =================================
    0xd59: vd59(0x5) = CONST 
    0xd5b: vd5b = SLOAD vd59(0x5)
    0xd5c: vd5c(0x127500) = CONST 
    0xd60: vd60 = ADD vd5c(0x127500), vd5b
    0xd61: vd61 = TIMESTAMP 
    0xd62: vd62 = LT vd61, vd60
    0x18284: v18284(0xd63) = CONST 
    0x182a4: JUMP v18284(0xd63)

    Begin block 0xd63
    prev=[0xd46, 0xd58], succ=[0xd69, 0xd71]
    =================================
    0xd63_0x0: vd63_0 = PHI vd51, vd62
    0xd64: vd64 = ISZERO vd63_0
    0xd65: vd65(0xd71) = CONST 
    0xd68: JUMPI vd65(0xd71), vd64

    Begin block 0xd69
    prev=[0xd63], succ=[0x5936b]
    =================================
    0xd6a: vd6a(0x316) = CONST 
    0xd6d: vd6d(0x5936b) = CONST 
    0xd70: JUMP vd6d(0x5936b)

    Begin block 0x5936b
    prev=[0xd69], succ=[]
    =================================
    0x5936d: RETURNPRIVATE vd1earg0, vd6a(0x316)

    Begin block 0xd71
    prev=[0xd63], succ=[0xd83, 0xd89]
    =================================
    0xd72: vd72 = TIMESTAMP 
    0xd73: vd73(0x5) = CONST 
    0xd75: vd75 = SLOAD vd73(0x5)
    0xd76: vd76(0x127500) = CONST 
    0xd7a: vd7a = ADD vd76(0x127500), vd75
    0xd7b: vd7b = GT vd7a, vd72
    0xd7c: vd7c = ISZERO vd7b
    0xd7e: vd7e = ISZERO vd7c
    0xd7f: vd7f(0xd89) = CONST 
    0xd82: JUMPI vd7f(0xd89), vd7e

    Begin block 0xd83
    prev=[0xd71], succ=[0xd89]
    =================================
    0xd84: vd84(0x6) = CONST 
    0xd86: vd86 = SLOAD vd84(0x6)
    0xd87: vd87 = TIMESTAMP 
    0xd88: vd88 = LT vd87, vd86
    0x18c84: v18c84(0xd89) = CONST 
    0x18ca4: JUMP v18c84(0xd89)

    Begin block 0xd89
    prev=[0xd71, 0xd83], succ=[0xd8f, 0xd97]
    =================================
    0xd89_0x0: vd89_0 = PHI vd7c, vd88
    0xd8a: vd8a = ISZERO vd89_0
    0xd8b: vd8b(0xd97) = CONST 
    0xd8e: JUMPI vd8b(0xd97), vd8a

    Begin block 0xd8f
    prev=[0xd89], succ=[0x5938d]
    =================================
    0xd90: vd90(0x2ee) = CONST 
    0xd93: vd93(0x5938d) = CONST 
    0xd96: JUMP vd93(0x5938d)

    Begin block 0x5938d
    prev=[0xd8f], succ=[]
    =================================
    0x5938f: RETURNPRIVATE vd1earg0, vd90(0x2ee)

    Begin block 0xd97
    prev=[0xd89], succ=[]
    =================================
    0xd98: THROW 

}

function 0xdac(vdacarg0, vdacarg1) private {
    Begin block 0xdac
    prev=[], succ=[0xdb7, 0xdc0]
    =================================
    0xdad: vdad(0x6) = CONST 
    0xdaf: vdaf = SLOAD vdad(0x6)
    0xdb0: vdb0 = TIMESTAMP 
    0xdb1: vdb1 = GT vdb0, vdaf
    0xdb3: vdb3(0xdc0) = CONST 
    0xdb6: JUMPI vdb3(0xdc0), vdb1

    Begin block 0xdb7
    prev=[0xdac], succ=[0xdc0]
    =================================
    0xdb8: vdb8(0x2) = CONST 
    0xdba: vdba = SLOAD vdb8(0x2)
    0xdbb: vdbb(0x7) = CONST 
    0xdbd: vdbd = SLOAD vdbb(0x7)
    0xdbe: vdbe = LT vdbd, vdba
    0xdbf: vdbf = ISZERO vdbe
    0x1a084: v1a084(0xdc0) = CONST 
    0x1a0a4: JUMP v1a084(0xdc0)

    Begin block 0xdc0
    prev=[0xdac, 0xdb7], succ=[0xdc7, 0xdcb]
    =================================
    0xdc0_0x0: vdc0_0 = PHI vdb1, vdbf
    0xdc1: vdc1 = ISZERO vdc0_0
    0xdc2: vdc2 = ISZERO vdc1
    0xdc3: vdc3(0xdcb) = CONST 
    0xdc6: JUMPI vdc3(0xdcb), vdc2

    Begin block 0xdc7
    prev=[0xdc0], succ=[]
    =================================
    0xdc7: vdc7(0x0) = CONST 
    0xdca: REVERT vdc7(0x0), vdc7(0x0)

    Begin block 0xdcb
    prev=[0xdc0], succ=[0xe1c, 0xe20]
    =================================
    0xdcc: vdcc(0x8) = CONST 
    0xdce: vdce = SLOAD vdcc(0x8)
    0xdcf: vdcf(0x100) = CONST 
    0xdd3: vdd3 = DIV vdce, vdcf(0x100)
    0xdd4: vdd4(0x1) = CONST 
    0xdd6: vdd6(0xa0) = CONST 
    0xdd8: vdd8(0x2) = CONST 
    0xdda: vdda(0x10000000000000000000000000000000000000000) = EXP vdd8(0x2), vdd6(0xa0)
    0xddb: vddb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdda(0x10000000000000000000000000000000000000000), vdd4(0x1)
    0xddc: vddc = AND vddb(0xffffffffffffffffffffffffffffffffffffffff), vdd3
    0xddd: vddd(0xdf8de3e7) = CONST 
    0xde3: vde3(0x40) = CONST 
    0xde5: vde5 = MLOAD vde3(0x40)
    0xde6: vde6(0xe0) = CONST 
    0xde8: vde8(0x2) = CONST 
    0xdea: vdea(0x100000000000000000000000000000000000000000000000000000000) = EXP vde8(0x2), vde6(0xe0)
    0xdeb: vdeb(0xffffffff) = CONST 
    0xdf1: vdf1(0xdf8de3e7) = AND vddd(0xdf8de3e7), vdeb(0xffffffff)
    0xdf2: vdf2(0xdf8de3e700000000000000000000000000000000000000000000000000000000) = MUL vdf1(0xdf8de3e7), vdea(0x100000000000000000000000000000000000000000000000000000000)
    0xdf4: MSTORE vde5, vdf2(0xdf8de3e700000000000000000000000000000000000000000000000000000000)
    0xdf5: vdf5(0x1) = CONST 
    0xdf7: vdf7(0xa0) = CONST 
    0xdf9: vdf9(0x2) = CONST 
    0xdfb: vdfb(0x10000000000000000000000000000000000000000) = EXP vdf9(0x2), vdf7(0xa0)
    0xdfc: vdfc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdfb(0x10000000000000000000000000000000000000000), vdf5(0x1)
    0xdff: vdff = AND vdacarg0, vdfc(0xffffffffffffffffffffffffffffffffffffffff)
    0xe00: ve00(0x4) = CONST 
    0xe03: ve03 = ADD vde5, ve00(0x4)
    0xe04: MSTORE ve03, vdff
    0xe05: ve05(0x24) = CONST 
    0xe07: ve07 = ADD ve05(0x24), vde5
    0xe08: ve08(0x0) = CONST 
    0xe0a: ve0a(0x40) = CONST 
    0xe0c: ve0c = MLOAD ve0a(0x40)
    0xe0f: ve0f = SUB ve07, ve0c
    0xe11: ve11(0x0) = CONST 
    0xe15: ve15 = EXTCODESIZE vddc
    0xe16: ve16 = ISZERO ve15
    0xe17: ve17 = ISZERO ve16
    0xe18: ve18(0xe20) = CONST 
    0xe1b: JUMPI ve18(0xe20), ve17

    Begin block 0xe1c
    prev=[0xdcb], succ=[]
    =================================
    0xe1c: ve1c(0x0) = CONST 
    0xe1f: REVERT ve1c(0x0), ve1c(0x0)

    Begin block 0xe20
    prev=[0xdcb], succ=[0xe2d, 0x593af]
    =================================
    0xe21: ve21(0x2c6) = CONST 
    0xe24: ve24 = GAS 
    0xe25: ve25 = SUB ve24, ve21(0x2c6)
    0xe26: ve26 = CALL ve25, vddc, ve11(0x0), ve0c, ve0f, ve0c, ve08(0x0)
    0xe27: ve27 = ISZERO ve26
    0xe28: ve28 = ISZERO ve27
    0xe29: ve29(0x593af) = CONST 
    0xe2c: JUMPI ve29(0x593af), ve28

    Begin block 0xe2d
    prev=[0xe20], succ=[]
    =================================
    0xe2d: ve2d(0x0) = CONST 
    0xe30: REVERT ve2d(0x0), ve2d(0x0)

    Begin block 0x593af
    prev=[0xe20], succ=[]
    =================================
    0x593b4: RETURNPRIVATE vdacarg1

}

function 0xe40(ve40arg0, ve40arg1) private {
    Begin block 0xe40
    prev=[], succ=[0xe57, 0xe5b]
    =================================
    0xe41: ve41(0x3) = CONST 
    0xe43: ve43 = SLOAD ve41(0x3)
    0xe44: ve44 = CALLER 
    0xe45: ve45(0x1) = CONST 
    0xe47: ve47(0xa0) = CONST 
    0xe49: ve49(0x2) = CONST 
    0xe4b: ve4b(0x10000000000000000000000000000000000000000) = EXP ve49(0x2), ve47(0xa0)
    0xe4c: ve4c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve4b(0x10000000000000000000000000000000000000000), ve45(0x1)
    0xe4f: ve4f = AND ve4c(0xffffffffffffffffffffffffffffffffffffffff), ve44
    0xe51: ve51 = AND ve43, ve4c(0xffffffffffffffffffffffffffffffffffffffff)
    0xe52: ve52 = EQ ve51, ve4f
    0xe53: ve53(0xe5b) = CONST 
    0xe56: JUMPI ve53(0xe5b), ve52

    Begin block 0xe57
    prev=[0xe40], succ=[]
    =================================
    0xe57: ve57(0x0) = CONST 
    0xe5a: REVERT ve57(0x0), ve57(0x0)

    Begin block 0xe5b
    prev=[0xe40], succ=[0xe84]
    =================================
    0xe5c: ve5c(0x3) = CONST 
    0xe5f: ve5f = SLOAD ve5c(0x3)
    0xe60: ve60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe75: ve75(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve60(0xffffffffffffffffffffffffffffffffffffffff)
    0xe76: ve76 = AND ve75(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve5f
    0xe77: ve77(0x1) = CONST 
    0xe79: ve79(0xa0) = CONST 
    0xe7b: ve7b(0x2) = CONST 
    0xe7d: ve7d(0x10000000000000000000000000000000000000000) = EXP ve7b(0x2), ve79(0xa0)
    0xe7e: ve7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve7d(0x10000000000000000000000000000000000000000), ve77(0x1)
    0xe80: ve80 = AND ve40arg0, ve7e(0xffffffffffffffffffffffffffffffffffffffff)
    0xe81: ve81 = OR ve80, ve76
    0xe83: SSTORE ve5c(0x3), ve81
    0x1be84: v1be84(0xe84) = CONST 
    0x1bea4: JUMP v1be84(0xe84)

    Begin block 0xe84
    prev=[0xe5b], succ=[0xe85]
    =================================
    0x1c884: v1c884(0xe85) = CONST 
    0x1c8a4: JUMP v1c884(0xe85)

    Begin block 0xe85
    prev=[0xe84], succ=[]
    =================================
    0xe87: RETURNPRIVATE ve40arg1

}

function 0xea5(vea5arg0, vea5arg1) private {
    Begin block 0xea5
    prev=[], succ=[0xeb9, 0xec1]
    =================================
    0xea6: vea6(0x0) = CONST 
    0xea9: vea9(0x1) = CONST 
    0xeab: veab(0xa0) = CONST 
    0xead: vead(0x2) = CONST 
    0xeaf: veaf(0x10000000000000000000000000000000000000000) = EXP vead(0x2), veab(0xa0)
    0xeb0: veb0(0xffffffffffffffffffffffffffffffffffffffff) = SUB veaf(0x10000000000000000000000000000000000000000), vea9(0x1)
    0xeb2: veb2 = AND vea5arg0, veb0(0xffffffffffffffffffffffffffffffffffffffff)
    0xeb3: veb3 = ISZERO veb2
    0xeb4: veb4 = ISZERO veb3
    0xeb5: veb5(0xec1) = CONST 
    0xeb8: JUMPI veb5(0xec1), veb4

    Begin block 0xeb9
    prev=[0xea5], succ=[0x9540xea5]
    =================================
    0xeb9: veb9(0x0) = CONST 
    0xebd: vebd(0x954) = CONST 
    0xec0: JUMP vebd(0x954)

    Begin block 0x9540xea5
    prev=[0xeb9], succ=[0x9560xea5]
    =================================
    0x6a840xea5: vea56a84(0x956) = CONST 
    0x6aa40xea5: JUMP vea56a84(0x956)

    Begin block 0x9560xea5
    prev=[0x9540xea5], succ=[0x9570xea5]
    =================================
    0x74840xea5: vea57484(0x957) = CONST 
    0x74a40xea5: JUMP vea57484(0x957)

    Begin block 0x9570xea5
    prev=[0x9560xea5], succ=[0x9580xea5]
    =================================
    0x7e840xea5: vea57e84(0x958) = CONST 
    0x7ea40xea5: JUMP vea57e84(0x958)

    Begin block 0x9580xea5
    prev=[0x9570xea5], succ=[]
    =================================
    0x95c0xea5: RETURNPRIVATE vea5arg1, veb9(0x0)

    Begin block 0xec1
    prev=[0xea5], succ=[0xecc]
    =================================
    0xec3: vec3 = EXTCODESIZE vea5arg0
    0xec6: vec6(0x0) = CONST 
    0xec9: vec9 = GT vec3, vec6(0x0)
    0x1d284: v1d284(0xecc) = CONST 
    0x1d2a4: JUMP v1d284(0xecc)

    Begin block 0xecc
    prev=[0xec1], succ=[]
    =================================
    0xed1: RETURNPRIVATE vea5arg1, vec9

}

function 0xed2(ved2arg0, ved2arg1) private {
    Begin block 0xed2
    prev=[], succ=[0xef5, 0xef9]
    =================================
    0xed3: ved3(0x1) = CONST 
    0xed5: ved5(0xa0) = CONST 
    0xed7: ved7(0x2) = CONST 
    0xed9: ved9(0x10000000000000000000000000000000000000000) = EXP ved7(0x2), ved5(0xa0)
    0xeda: veda(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved9(0x10000000000000000000000000000000000000000), ved3(0x1)
    0xedc: vedc = AND ved2arg0, veda(0xffffffffffffffffffffffffffffffffffffffff)
    0xedd: vedd(0x0) = CONST 
    0xee1: MSTORE vedd(0x0), vedc
    0xee2: vee2(0x9) = CONST 
    0xee4: vee4(0x20) = CONST 
    0xee6: MSTORE vee4(0x20), vee2(0x9)
    0xee7: vee7(0x40) = CONST 
    0xeea: veea = SHA3 vedd(0x0), vee7(0x40)
    0xeeb: veeb = SLOAD veea
    0xef0: vef0 = GT veeb, vedd(0x0)
    0xef1: vef1(0xef9) = CONST 
    0xef4: JUMPI vef1(0xef9), vef0

    Begin block 0xef5
    prev=[0xed2], succ=[]
    =================================
    0xef5: vef5(0x0) = CONST 
    0xef8: REVERT vef5(0x0), vef5(0x0)

    Begin block 0xef9
    prev=[0xed2], succ=[0xf09]
    =================================
    0xefa: vefa(0xf09) = CONST 
    0xefe: vefe = CALLVALUE 
    0xeff: veff(0xffffffff) = CONST 
    0xf04: vf04(0xfe1) = CONST 
    0xf07: vf07(0xfe1) = AND vf04(0xfe1), veff(0xffffffff)
    0xf08: vf08_0 = CALLPRIVATE vf07(0xfe1), vefe, veeb, vefa(0xf09)

    Begin block 0xf09
    prev=[0xef9], succ=[0xf1d]
    =================================
    0xf0c: vf0c(0xf1d) = CONST 
    0xf10: vf10(0x370) = CONST 
    0xf13: vf13(0xffffffff) = CONST 
    0xf18: vf18(0xffb) = CONST 
    0xf1b: vf1b(0xffb) = AND vf18(0xffb), vf13(0xffffffff)
    0xf1c: vf1c_0 = CALLPRIVATE vf1b(0xffb), vf10(0x370), vf08_0, vf0c(0xf1d)

    Begin block 0xf1d
    prev=[0xf09], succ=[0xf49]
    =================================
    0xf1e: vf1e(0x1) = CONST 
    0xf20: vf20(0xa0) = CONST 
    0xf22: vf22(0x2) = CONST 
    0xf24: vf24(0x10000000000000000000000000000000000000000) = EXP vf22(0x2), vf20(0xa0)
    0xf25: vf25(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf24(0x10000000000000000000000000000000000000000), vf1e(0x1)
    0xf27: vf27 = AND ved2arg0, vf25(0xffffffffffffffffffffffffffffffffffffffff)
    0xf28: vf28(0x0) = CONST 
    0xf2c: MSTORE vf28(0x0), vf27
    0xf2d: vf2d(0x9) = CONST 
    0xf2f: vf2f(0x20) = CONST 
    0xf31: MSTORE vf2f(0x20), vf2d(0x9)
    0xf32: vf32(0x40) = CONST 
    0xf35: vf35 = SHA3 vf28(0x0), vf32(0x40)
    0xf36: vf36 = SLOAD vf35
    0xf3a: vf3a(0xf49) = CONST 
    0xf3f: vf3f(0xffffffff) = CONST 
    0xf44: vf44(0x102a) = CONST 
    0xf47: vf47(0x102a) = AND vf44(0x102a), vf3f(0xffffffff)
    0xf48: vf48_0 = CALLPRIVATE vf47(0x102a), vf08_0, vf36, vf3a(0xf49)

    Begin block 0xf49
    prev=[0xf1d], succ=[0x593d4]
    =================================
    0xf4a: vf4a(0x1) = CONST 
    0xf4c: vf4c(0xa0) = CONST 
    0xf4e: vf4e(0x2) = CONST 
    0xf50: vf50(0x10000000000000000000000000000000000000000) = EXP vf4e(0x2), vf4c(0xa0)
    0xf51: vf51(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf50(0x10000000000000000000000000000000000000000), vf4a(0x1)
    0xf53: vf53 = AND ved2arg0, vf51(0xffffffffffffffffffffffffffffffffffffffff)
    0xf54: vf54(0x0) = CONST 
    0xf58: MSTORE vf54(0x0), vf53
    0xf59: vf59(0x9) = CONST 
    0xf5b: vf5b(0x20) = CONST 
    0xf5d: MSTORE vf5b(0x20), vf59(0x9)
    0xf5e: vf5e(0x40) = CONST 
    0xf61: vf61 = SHA3 vf54(0x0), vf5e(0x40)
    0xf62: SSTORE vf61, vf48_0
    0xf63: vf63(0x593d4) = CONST 
    0xf69: vf69(0x1041) = CONST 
    0xf6c: CALLPRIVATE vf69(0x1041), vf1c_0, vf08_0, ved2arg0, vf63(0x593d4)

    Begin block 0x593d4
    prev=[0xf49], succ=[]
    =================================
    0x593d9: RETURNPRIVATE ved2arg1

}

function 0xf74(vf74arg0, vf74arg1) private {
    Begin block 0xf74
    prev=[], succ=[0xf98, 0xf9c]
    =================================
    0xf75: vf75(0x1) = CONST 
    0xf77: vf77(0xa0) = CONST 
    0xf79: vf79(0x2) = CONST 
    0xf7b: vf7b(0x10000000000000000000000000000000000000000) = EXP vf79(0x2), vf77(0xa0)
    0xf7c: vf7c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf7b(0x10000000000000000000000000000000000000000), vf75(0x1)
    0xf7e: vf7e = AND vf74arg0, vf7c(0xffffffffffffffffffffffffffffffffffffffff)
    0xf7f: vf7f(0x0) = CONST 
    0xf83: MSTORE vf7f(0x0), vf7e
    0xf84: vf84(0xa) = CONST 
    0xf86: vf86(0x20) = CONST 
    0xf88: MSTORE vf86(0x20), vf84(0xa)
    0xf89: vf89(0x40) = CONST 
    0xf8c: vf8c = SHA3 vf7f(0x0), vf89(0x40)
    0xf8d: vf8d = SLOAD vf8c
    0xf93: vf93 = GT vf8d, vf7f(0x0)
    0xf94: vf94(0xf9c) = CONST 
    0xf97: JUMPI vf94(0xf9c), vf93

    Begin block 0xf98
    prev=[0xf74], succ=[]
    =================================
    0xf98: vf98(0x0) = CONST 
    0xf9b: REVERT vf98(0x0), vf98(0x0)

    Begin block 0xf9c
    prev=[0xf74], succ=[0xfb1]
    =================================
    0xf9d: vf9d(0x7) = CONST 
    0xf9f: vf9f = SLOAD vf9d(0x7)
    0xfa0: vfa0(0x2) = CONST 
    0xfa2: vfa2 = SLOAD vfa0(0x2)
    0xfa3: vfa3(0xfb1) = CONST 
    0xfa7: vfa7(0xffffffff) = CONST 
    0xfac: vfac(0x102a) = CONST 
    0xfaf: vfaf(0x102a) = AND vfac(0x102a), vfa7(0xffffffff)
    0xfb0: vfb0_0 = CALLPRIVATE vfaf(0x102a), vf9f, vfa2, vfa3(0xfb1)

    Begin block 0xfb1
    prev=[0xf9c], succ=[0xfbc, 0xfc0]
    =================================
    0xfb4: vfb4(0x0) = CONST 
    0xfb7: vfb7 = GT vfb0_0, vfb4(0x0)
    0xfb8: vfb8(0xfc0) = CONST 
    0xfbb: JUMPI vfb8(0xfc0), vfb7

    Begin block 0xfbc
    prev=[0xfb1], succ=[]
    =================================
    0xfbc: vfbc(0x0) = CONST 
    0xfbf: REVERT vfbc(0x0), vfbc(0x0)

    Begin block 0xfc0
    prev=[0xfb1], succ=[0xfc9]
    =================================
    0xfc1: vfc1(0xfc9) = CONST 
    0xfc5: vfc5(0x11c6) = CONST 
    0xfc8: vfc8_0, vfc8_1 = CALLPRIVATE vfc5(0x11c6), vfb0_0, vfc1(0xfc9)

    Begin block 0xfc9
    prev=[0xfc0], succ=[0xa1c0xf74]
    =================================
    0xfcf: vfcf(0xa1c) = CONST 
    0xfd5: vfd5(0x1041) = CONST 
    0xfd8: CALLPRIVATE vfd5(0x1041), vfc8_0, vfc8_1, vf74arg0, vfcf(0xa1c)

    Begin block 0xa1c0xf74
    prev=[0xfc9], succ=[0xa1d0xf74]
    =================================
    0x9c840xf74: vf749c84(0xa1d) = CONST 
    0x9ca40xf74: JUMP vf749c84(0xa1d)

    Begin block 0xa1d0xf74
    prev=[0xa1c0xf74], succ=[0xa1e0xf74]
    =================================
    0xa6840xf74: vf74a684(0xa1e) = CONST 
    0xa6a40xf74: JUMP vf74a684(0xa1e)

    Begin block 0xa1e0xf74
    prev=[0xa1d0xf74], succ=[0xdb5490xf74]
    =================================
    0xb0840xf74: vf74b084(0xdb549) = CONST 
    0xb0a40xf74: JUMP vf74b084(0xdb549)

    Begin block 0xdb5490xf74
    prev=[0xa1e0xf74], succ=[]
    =================================
    0xdb54e0xf74: RETURNPRIVATE vf74arg1

}

function 0xfe1(vfe1arg0, vfe1arg1, vfe1arg2) private {
    Begin block 0xfe1
    prev=[], succ=[0xfeb, 0xff0]
    =================================
    0xfe2: vfe2(0x0) = CONST 
    0xfe6: vfe6 = LT vfe1arg1, vfe1arg0
    0xfe7: vfe7(0xff0) = CONST 
    0xfea: JUMPI vfe7(0xff0), vfe6

    Begin block 0xfeb
    prev=[0xfe1], succ=[0x593f9]
    =================================
    0xfec: vfec(0x593f9) = CONST 
    0xfef: JUMP vfec(0x593f9)

    Begin block 0x593f9
    prev=[0xfeb], succ=[0x12bc4f]
    =================================
    0x77e8b: v77e8b(0x12bc4f) = CONST 
    0x77eab: JUMP v77e8b(0x12bc4f)

    Begin block 0x12bc4f
    prev=[0x593f9], succ=[]
    =================================
    0x12bc54: RETURNPRIVATE vfe1arg2, vfe1arg0

    Begin block 0xff0
    prev=[0xfe1], succ=[0x10d034]
    =================================
    0x1f084: v1f084(0x10d034) = CONST 
    0x1f0a4: JUMP v1f084(0x10d034)

    Begin block 0x10d034
    prev=[0xff0], succ=[0x12bbbd]
    =================================
    0x12bac6: v12bac6(0x12bbbd) = CONST 
    0x12bae6: JUMP v12bac6(0x12bbbd)

    Begin block 0x12bbbd
    prev=[0x10d034], succ=[]
    =================================
    0x12bbc2: RETURNPRIVATE vfe1arg2, vfe1arg1

}

function 0xffb(vffbarg0, vffbarg1, vffbarg2) private {
    Begin block 0xffb
    prev=[], succ=[0x1008, 0x1017]
    =================================
    0xffc: vffc(0x0) = CONST 
    0x1000: v1000 = MUL vffbarg0, vffbarg1
    0x1002: v1002 = ISZERO vffbarg1
    0x1004: v1004(0x1017) = CONST 
    0x1007: JUMPI v1004(0x1017), v1002

    Begin block 0x1008
    prev=[0xffb], succ=[0x1013, 0x1014]
    =================================
    0x100d: v100d = ISZERO vffbarg1
    0x100e: v100e = ISZERO v100d
    0x100f: v100f(0x1014) = CONST 
    0x1012: JUMPI v100f(0x1014), v100e

    Begin block 0x1013
    prev=[0x1008], succ=[]
    =================================
    0x1013: THROW 

    Begin block 0x1014
    prev=[0x1008], succ=[0x1017]
    =================================
    0x1015: v1015 = DIV v1000, vffbarg1
    0x1016: v1016 = EQ v1015, vffbarg0
    0x20484: v20484(0x1017) = CONST 
    0x204a4: JUMP v20484(0x1017)

    Begin block 0x1017
    prev=[0xffb, 0x1014], succ=[0x101e, 0x77ecb]
    =================================
    0x1017_0x0: v1017_0 = PHI v1002, v1016
    0x1018: v1018 = ISZERO v1017_0
    0x1019: v1019 = ISZERO v1018
    0x101a: v101a(0x77ecb) = CONST 
    0x101d: JUMPI v101a(0x77ecb), v1019

    Begin block 0x101e
    prev=[0x1017], succ=[]
    =================================
    0x101e: THROW 

    Begin block 0x77ecb
    prev=[0x1017], succ=[0x12bc29]
    =================================
    0x97d30: v97d30(0x12bc29) = CONST 
    0x97d50: JUMP v97d30(0x12bc29)

    Begin block 0x12bc29
    prev=[0x77ecb], succ=[]
    =================================
    0x12bc2f: RETURNPRIVATE vffbarg2, v1000

}

