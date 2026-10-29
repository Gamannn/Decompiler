// ---- Gigahorse recovered facts ----
// Contract: b04_contract_111
// Public functions (35):
//   addOwner(address)  [0x7065cb48]
//   balance1()  [0xc45c4f58]
//   balance2()  [0x40441eec]
//   claimOwnership1()  [0x45fd9e23]
//   claimOwnership2()  [0xa75343bf]
//   fallback()  [0x00000000]
//   isBuyer(address)  [0x2a55feec]
//   isOwner(address)  [0x2f54bf6e]
//   isSuperOwner(address)  [0x133f1389]
//   maxCapTokens()  [0xbc6f9021]
//   minPaymentWei()  [0x7467bcd9]
//   owner1()  [0x73688914]
//   owner2()  [0x52709725]
//   ownerHistory(uint256)  [0x461fc090]
//   ownerHistoryCount()  [0x37034853]
//   ownerMap(address)  [0x760a81b6]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   pendingOwner1()  [0xb174734c]
//   pendingOwner2()  [0xab5366dd]
//   removeOwner(address)  [0x173825d9]
//   resume()  [0x46f7da2]
//   sellTokensForEth(address,uint256)  [0xf5af4035]
//   setMaxCapTokens(uint256)  [0x8433f614]
//   setToken(address)  [0x144fa6d7]
//   setTokenPrice(uint256)  [0x6a61e5fc]
//   token()  [0xfc0c546a]
//   tokensPerWei()  [0x22d60d17]
//   totalTokensSold()  [0x63b20117]
//   totalWeiReceived()  [0x88d12a4d]
//   transferOwnership1(address)  [0xe982d5a9]
//   transferOwnership2(address)  [0xe2b375a9]
//   weiToTokens(uint256)  [0x53aaef7d]
//   withdraw1(address)  [0xf569a2fc]
//   withdraw2(address)  [0x4eea9a8d]
// Storage (16 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, type: address[]   [from StorageOffset_Type]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (11):
//   addOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   addOwner(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   claimOwnership1() guarded by stor0x1_0_19 [owner/access-guarded]
//   claimOwnership2() guarded by stor0x3_0_19 [owner/access-guarded]
//   pause() guarded by stor0x0_0_19 [owner/access-guarded]
//   pause() guarded by stor0x2_0_19 [owner/access-guarded]
//   removeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   removeOwner(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   resume() guarded by stor0x0_0_19 [owner/access-guarded]
//   resume() guarded by stor0x2_0_19 [owner/access-guarded]
//   setMaxCapTokens(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMaxCapTokens(uint256) guarded by stor0x2_0_19 [owner/access-guarded]
//   setToken(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setToken(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   setTokenPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setTokenPrice(uint256) guarded by stor0x2_0_19 [owner/access-guarded]
//   transferOwnership1(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership2(address) guarded by stor0x2_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x253c2]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xf5c2: vf5c2(0x253c2) = CONST 
    0xf5e2: JUMPI vf5c2(0x253c2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x25dc2]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x46f7da2) = CONST 
    0x3b: v3b = EQ v34, v35(0x46f7da2)
    0xffc2: vffc2(0x25dc2) = CONST 
    0xffe2: JUMPI vffc2(0x25dc2), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x267c2]
    =================================
    0x41: v41(0x133f1389) = CONST 
    0x46: v46 = EQ v41(0x133f1389), v34
    0x109c2: v109c2(0x267c2) = CONST 
    0x109e2: JUMPI v109c2(0x267c2), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x271c2]
    =================================
    0x4c: v4c(0x144fa6d7) = CONST 
    0x51: v51 = EQ v4c(0x144fa6d7), v34
    0x113c2: v113c2(0x271c2) = CONST 
    0x113e2: JUMPI v113c2(0x271c2), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x27bc2]
    =================================
    0x57: v57(0x173825d9) = CONST 
    0x5c: v5c = EQ v57(0x173825d9), v34
    0x11dc2: v11dc2(0x27bc2) = CONST 
    0x11de2: JUMPI v11dc2(0x27bc2), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x285c2]
    =================================
    0x62: v62(0x22d60d17) = CONST 
    0x67: v67 = EQ v62(0x22d60d17), v34
    0x127c2: v127c2(0x285c2) = CONST 
    0x127e2: JUMPI v127c2(0x285c2), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x28fc2]
    =================================
    0x6d: v6d(0x2a55feec) = CONST 
    0x72: v72 = EQ v6d(0x2a55feec), v34
    0x131c2: v131c2(0x28fc2) = CONST 
    0x131e2: JUMPI v131c2(0x28fc2), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x299c2]
    =================================
    0x78: v78(0x2f54bf6e) = CONST 
    0x7d: v7d = EQ v78(0x2f54bf6e), v34
    0x13bc2: v13bc2(0x299c2) = CONST 
    0x13be2: JUMPI v13bc2(0x299c2), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2a3c2]
    =================================
    0x83: v83(0x37034853) = CONST 
    0x88: v88 = EQ v83(0x37034853), v34
    0x145c2: v145c2(0x2a3c2) = CONST 
    0x145e2: JUMPI v145c2(0x2a3c2), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2adc2]
    =================================
    0x8e: v8e(0x40441eec) = CONST 
    0x93: v93 = EQ v8e(0x40441eec), v34
    0x14fc2: v14fc2(0x2adc2) = CONST 
    0x14fe2: JUMPI v14fc2(0x2adc2), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2b7c2]
    =================================
    0x99: v99(0x45fd9e23) = CONST 
    0x9e: v9e = EQ v99(0x45fd9e23), v34
    0x159c2: v159c2(0x2b7c2) = CONST 
    0x159e2: JUMPI v159c2(0x2b7c2), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2c1c2]
    =================================
    0xa4: va4(0x461fc090) = CONST 
    0xa9: va9 = EQ va4(0x461fc090), v34
    0x163c2: v163c2(0x2c1c2) = CONST 
    0x163e2: JUMPI v163c2(0x2c1c2), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2cbc2]
    =================================
    0xaf: vaf(0x4eea9a8d) = CONST 
    0xb4: vb4 = EQ vaf(0x4eea9a8d), v34
    0x16dc2: v16dc2(0x2cbc2) = CONST 
    0x16de2: JUMPI v16dc2(0x2cbc2), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2d5c2]
    =================================
    0xba: vba(0x52709725) = CONST 
    0xbf: vbf = EQ vba(0x52709725), v34
    0x177c2: v177c2(0x2d5c2) = CONST 
    0x177e2: JUMPI v177c2(0x2d5c2), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2dfc2]
    =================================
    0xc5: vc5(0x53aaef7d) = CONST 
    0xca: vca = EQ vc5(0x53aaef7d), v34
    0x181c2: v181c2(0x2dfc2) = CONST 
    0x181e2: JUMPI v181c2(0x2dfc2), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2e9c2]
    =================================
    0xd0: vd0(0x5c975abb) = CONST 
    0xd5: vd5 = EQ vd0(0x5c975abb), v34
    0x18bc2: v18bc2(0x2e9c2) = CONST 
    0x18be2: JUMPI v18bc2(0x2e9c2), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2f3c2]
    =================================
    0xdb: vdb(0x63b20117) = CONST 
    0xe0: ve0 = EQ vdb(0x63b20117), v34
    0x195c2: v195c2(0x2f3c2) = CONST 
    0x195e2: JUMPI v195c2(0x2f3c2), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2fdc2]
    =================================
    0xe6: ve6(0x6a61e5fc) = CONST 
    0xeb: veb = EQ ve6(0x6a61e5fc), v34
    0x19fc2: v19fc2(0x2fdc2) = CONST 
    0x19fe2: JUMPI v19fc2(0x2fdc2), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x307c2]
    =================================
    0xf1: vf1(0x7065cb48) = CONST 
    0xf6: vf6 = EQ vf1(0x7065cb48), v34
    0x1a9c2: v1a9c2(0x307c2) = CONST 
    0x1a9e2: JUMPI v1a9c2(0x307c2), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x311c2]
    =================================
    0xfc: vfc(0x73688914) = CONST 
    0x101: v101 = EQ vfc(0x73688914), v34
    0x1b3c2: v1b3c2(0x311c2) = CONST 
    0x1b3e2: JUMPI v1b3c2(0x311c2), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x31bc2]
    =================================
    0x107: v107(0x7467bcd9) = CONST 
    0x10c: v10c = EQ v107(0x7467bcd9), v34
    0x1bdc2: v1bdc2(0x31bc2) = CONST 
    0x1bde2: JUMPI v1bdc2(0x31bc2), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x325c2]
    =================================
    0x112: v112(0x760a81b6) = CONST 
    0x117: v117 = EQ v112(0x760a81b6), v34
    0x1c7c2: v1c7c2(0x325c2) = CONST 
    0x1c7e2: JUMPI v1c7c2(0x325c2), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x32fc2]
    =================================
    0x11d: v11d(0x8433f614) = CONST 
    0x122: v122 = EQ v11d(0x8433f614), v34
    0x1d1c2: v1d1c2(0x32fc2) = CONST 
    0x1d1e2: JUMPI v1d1c2(0x32fc2), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x339c2]
    =================================
    0x128: v128(0x8456cb59) = CONST 
    0x12d: v12d = EQ v128(0x8456cb59), v34
    0x1dbc2: v1dbc2(0x339c2) = CONST 
    0x1dbe2: JUMPI v1dbc2(0x339c2), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x343c2]
    =================================
    0x133: v133(0x88d12a4d) = CONST 
    0x138: v138 = EQ v133(0x88d12a4d), v34
    0x1e5c2: v1e5c2(0x343c2) = CONST 
    0x1e5e2: JUMPI v1e5c2(0x343c2), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x34dc2]
    =================================
    0x13e: v13e(0xa75343bf) = CONST 
    0x143: v143 = EQ v13e(0xa75343bf), v34
    0x1efc2: v1efc2(0x34dc2) = CONST 
    0x1efe2: JUMPI v1efc2(0x34dc2), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x357c2]
    =================================
    0x149: v149(0xab5366dd) = CONST 
    0x14e: v14e = EQ v149(0xab5366dd), v34
    0x1f9c2: v1f9c2(0x357c2) = CONST 
    0x1f9e2: JUMPI v1f9c2(0x357c2), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x361c2]
    =================================
    0x154: v154(0xb174734c) = CONST 
    0x159: v159 = EQ v154(0xb174734c), v34
    0x203c2: v203c2(0x361c2) = CONST 
    0x203e2: JUMPI v203c2(0x361c2), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x169, 0x36bc2]
    =================================
    0x15f: v15f(0xbc6f9021) = CONST 
    0x164: v164 = EQ v15f(0xbc6f9021), v34
    0x20dc2: v20dc2(0x36bc2) = CONST 
    0x20de2: JUMPI v20dc2(0x36bc2), v164

    Begin block 0x169
    prev=[0x15e], succ=[0x174, 0x375c2]
    =================================
    0x16a: v16a(0xc45c4f58) = CONST 
    0x16f: v16f = EQ v16a(0xc45c4f58), v34
    0x217c2: v217c2(0x375c2) = CONST 
    0x217e2: JUMPI v217c2(0x375c2), v16f

    Begin block 0x174
    prev=[0x169], succ=[0x17f, 0x37fc2]
    =================================
    0x175: v175(0xe2b375a9) = CONST 
    0x17a: v17a = EQ v175(0xe2b375a9), v34
    0x221c2: v221c2(0x37fc2) = CONST 
    0x221e2: JUMPI v221c2(0x37fc2), v17a

    Begin block 0x17f
    prev=[0x174], succ=[0x18a, 0x389c2]
    =================================
    0x180: v180(0xe982d5a9) = CONST 
    0x185: v185 = EQ v180(0xe982d5a9), v34
    0x22bc2: v22bc2(0x389c2) = CONST 
    0x22be2: JUMPI v22bc2(0x389c2), v185

    Begin block 0x18a
    prev=[0x17f], succ=[0x195, 0x393c2]
    =================================
    0x18b: v18b(0xf569a2fc) = CONST 
    0x190: v190 = EQ v18b(0xf569a2fc), v34
    0x235c2: v235c2(0x393c2) = CONST 
    0x235e2: JUMPI v235c2(0x393c2), v190

    Begin block 0x195
    prev=[0x18a], succ=[0x1a0, 0x39dc2]
    =================================
    0x196: v196(0xf5af4035) = CONST 
    0x19b: v19b = EQ v196(0xf5af4035), v34
    0x23fc2: v23fc2(0x39dc2) = CONST 
    0x23fe2: JUMPI v23fc2(0x39dc2), v19b

    Begin block 0x1a0
    prev=[0x195], succ=[0x253c2, 0x3a7c2]
    =================================
    0x1a1: v1a1(0xfc0c546a) = CONST 
    0x1a6: v1a6 = EQ v1a1(0xfc0c546a), v34
    0x249c2: v249c2(0x3a7c2) = CONST 
    0x249e2: JUMPI v249c2(0x3a7c2), v1a6

    Begin block 0x253c2
    prev=[0x0, 0x1a0], succ=[]
    =================================
    0x253e2: v253e2(0x1ab) = CONST 
    0x25402: CALLPRIVATE v253e2(0x1ab)

    Begin block 0x3a7c2
    prev=[0x1a0], succ=[]
    =================================
    0x3a7e2: v3a7e2(0x500) = CONST 
    0x3a802: CALLPRIVATE v3a7e2(0x500)

    Begin block 0x39dc2
    prev=[0x195], succ=[]
    =================================
    0x39de2: v39de2(0x4e9) = CONST 
    0x39e02: CALLPRIVATE v39de2(0x4e9)

    Begin block 0x393c2
    prev=[0x18a], succ=[]
    =================================
    0x393e2: v393e2(0x4ca) = CONST 
    0x39402: CALLPRIVATE v393e2(0x4ca)

    Begin block 0x389c2
    prev=[0x17f], succ=[]
    =================================
    0x389e2: v389e2(0x4ab) = CONST 
    0x38a02: CALLPRIVATE v389e2(0x4ab)

    Begin block 0x37fc2
    prev=[0x174], succ=[]
    =================================
    0x37fe2: v37fe2(0x48c) = CONST 
    0x38002: CALLPRIVATE v37fe2(0x48c)

    Begin block 0x375c2
    prev=[0x169], succ=[]
    =================================
    0x375e2: v375e2(0x479) = CONST 
    0x37602: CALLPRIVATE v375e2(0x479)

    Begin block 0x36bc2
    prev=[0x15e], succ=[]
    =================================
    0x36be2: v36be2(0x466) = CONST 
    0x36c02: CALLPRIVATE v36be2(0x466)

    Begin block 0x361c2
    prev=[0x153], succ=[]
    =================================
    0x361e2: v361e2(0x453) = CONST 
    0x36202: CALLPRIVATE v361e2(0x453)

    Begin block 0x357c2
    prev=[0x148], succ=[]
    =================================
    0x357e2: v357e2(0x440) = CONST 
    0x35802: CALLPRIVATE v357e2(0x440)

    Begin block 0x34dc2
    prev=[0x13d], succ=[]
    =================================
    0x34de2: v34de2(0x42d) = CONST 
    0x34e02: CALLPRIVATE v34de2(0x42d)

    Begin block 0x343c2
    prev=[0x132], succ=[]
    =================================
    0x343e2: v343e2(0x41a) = CONST 
    0x34402: CALLPRIVATE v343e2(0x41a)

    Begin block 0x339c2
    prev=[0x127], succ=[]
    =================================
    0x339e2: v339e2(0x407) = CONST 
    0x33a02: CALLPRIVATE v339e2(0x407)

    Begin block 0x32fc2
    prev=[0x11c], succ=[]
    =================================
    0x32fe2: v32fe2(0x3f1) = CONST 
    0x33002: CALLPRIVATE v32fe2(0x3f1)

    Begin block 0x325c2
    prev=[0x111], succ=[]
    =================================
    0x325e2: v325e2(0x3d2) = CONST 
    0x32602: CALLPRIVATE v325e2(0x3d2)

    Begin block 0x31bc2
    prev=[0x106], succ=[]
    =================================
    0x31be2: v31be2(0x3bf) = CONST 
    0x31c02: CALLPRIVATE v31be2(0x3bf)

    Begin block 0x311c2
    prev=[0xfb], succ=[]
    =================================
    0x311e2: v311e2(0x3ac) = CONST 
    0x31202: CALLPRIVATE v311e2(0x3ac)

    Begin block 0x307c2
    prev=[0xf0], succ=[]
    =================================
    0x307e2: v307e2(0x38d) = CONST 
    0x30802: CALLPRIVATE v307e2(0x38d)

    Begin block 0x2fdc2
    prev=[0xe5], succ=[]
    =================================
    0x2fde2: v2fde2(0x377) = CONST 
    0x2fe02: CALLPRIVATE v2fde2(0x377)

    Begin block 0x2f3c2
    prev=[0xda], succ=[]
    =================================
    0x2f3e2: v2f3e2(0x364) = CONST 
    0x2f402: CALLPRIVATE v2f3e2(0x364)

    Begin block 0x2e9c2
    prev=[0xcf], succ=[]
    =================================
    0x2e9e2: v2e9e2(0x351) = CONST 
    0x2ea02: CALLPRIVATE v2e9e2(0x351)

    Begin block 0x2dfc2
    prev=[0xc4], succ=[]
    =================================
    0x2dfe2: v2dfe2(0x33b) = CONST 
    0x2e002: CALLPRIVATE v2dfe2(0x33b)

    Begin block 0x2d5c2
    prev=[0xb9], succ=[]
    =================================
    0x2d5e2: v2d5e2(0x328) = CONST 
    0x2d602: CALLPRIVATE v2d5e2(0x328)

    Begin block 0x2cbc2
    prev=[0xae], succ=[]
    =================================
    0x2cbe2: v2cbe2(0x309) = CONST 
    0x2cc02: CALLPRIVATE v2cbe2(0x309)

    Begin block 0x2c1c2
    prev=[0xa3], succ=[]
    =================================
    0x2c1e2: v2c1e2(0x2d7) = CONST 
    0x2c202: CALLPRIVATE v2c1e2(0x2d7)

    Begin block 0x2b7c2
    prev=[0x98], succ=[]
    =================================
    0x2b7e2: v2b7e2(0x2c4) = CONST 
    0x2b802: CALLPRIVATE v2b7e2(0x2c4)

    Begin block 0x2adc2
    prev=[0x8d], succ=[]
    =================================
    0x2ade2: v2ade2(0x2b1) = CONST 
    0x2ae02: CALLPRIVATE v2ade2(0x2b1)

    Begin block 0x2a3c2
    prev=[0x82], succ=[]
    =================================
    0x2a3e2: v2a3e2(0x29e) = CONST 
    0x2a402: CALLPRIVATE v2a3e2(0x29e)

    Begin block 0x299c2
    prev=[0x77], succ=[]
    =================================
    0x299e2: v299e2(0x27f) = CONST 
    0x29a02: CALLPRIVATE v299e2(0x27f)

    Begin block 0x28fc2
    prev=[0x6c], succ=[]
    =================================
    0x28fe2: v28fe2(0x260) = CONST 
    0x29002: CALLPRIVATE v28fe2(0x260)

    Begin block 0x285c2
    prev=[0x61], succ=[]
    =================================
    0x285e2: v285e2(0x23b) = CONST 
    0x28602: CALLPRIVATE v285e2(0x23b)

    Begin block 0x27bc2
    prev=[0x56], succ=[]
    =================================
    0x27be2: v27be2(0x21c) = CONST 
    0x27c02: CALLPRIVATE v27be2(0x21c)

    Begin block 0x271c2
    prev=[0x4b], succ=[]
    =================================
    0x271e2: v271e2(0x1fd) = CONST 
    0x27202: CALLPRIVATE v271e2(0x1fd)

    Begin block 0x267c2
    prev=[0x40], succ=[]
    =================================
    0x267e2: v267e2(0x1ca) = CONST 
    0x26802: CALLPRIVATE v267e2(0x1ca)

    Begin block 0x25dc2
    prev=[0xd], succ=[]
    =================================
    0x25de2: v25de2(0x1b7) = CONST 
    0x25e02: CALLPRIVATE v25de2(0x1b7)

}

function fallback()() public {
    Begin block 0x1ab
    prev=[], succ=[0x72f4]
    =================================
    0x1ac: v1ac(0x72f4) = CONST 
    0x1af: v1af = CALLER 
    0x1b0: v1b0 = CALLVALUE 
    0x1b1: v1b1(0x513) = CONST 
    0x1b4: CALLPRIVATE v1b1(0x513), v1b0, v1af, v1ac(0x72f4)

    Begin block 0x72f4
    prev=[0x1ab], succ=[]
    =================================
    0x72f5: STOP 

}

function resume()() public {
    Begin block 0x1b7
    prev=[], succ=[0x1be, 0x1c2]
    =================================
    0x1b8: v1b8 = CALLVALUE 
    0x1b9: v1b9 = ISZERO v1b8
    0x1ba: v1ba(0x1c2) = CONST 
    0x1bd: JUMPI v1ba(0x1c2), v1b9

    Begin block 0x1be
    prev=[0x1b7], succ=[]
    =================================
    0x1be: v1be(0x0) = CONST 
    0x1c1: REVERT v1be(0x0), v1be(0x0)

    Begin block 0x1c2
    prev=[0x1b7], succ=[0x6c1]
    =================================
    0x1c3: v1c3(0x7315) = CONST 
    0x1c6: v1c6(0x6c1) = CONST 
    0x1c9: JUMP v1c6(0x6c1)

    Begin block 0x6c1
    prev=[0x1c2], succ=[0x6ca]
    =================================
    0x6c2: v6c2(0x6ca) = CONST 
    0x6c5: v6c5 = CALLER 
    0x6c6: v6c6(0x6f2) = CONST 
    0x6c9: v6c9_0 = CALLPRIVATE v6c6(0x6f2), v6c5, v6c2(0x6ca)

    Begin block 0x6ca
    prev=[0x6c1], succ=[0x6d1, 0x6d5]
    =================================
    0x6cb: v6cb = ISZERO v6c9_0
    0x6cc: v6cc = ISZERO v6cb
    0x6cd: v6cd(0x6d5) = CONST 
    0x6d0: JUMPI v6cd(0x6d5), v6cc

    Begin block 0x6d1
    prev=[0x6ca], succ=[]
    =================================
    0x6d1: v6d1(0x0) = CONST 
    0x6d4: REVERT v6d1(0x0), v6d1(0x0)

    Begin block 0x6d5
    prev=[0x6ca], succ=[0x6e2, 0x6e6]
    =================================
    0x6d6: v6d6(0x6) = CONST 
    0x6d8: v6d8 = SLOAD v6d6(0x6)
    0x6d9: v6d9(0xff) = CONST 
    0x6db: v6db = AND v6d9(0xff), v6d8
    0x6dc: v6dc = ISZERO v6db
    0x6dd: v6dd = ISZERO v6dc
    0x6de: v6de(0x6e6) = CONST 
    0x6e1: JUMPI v6de(0x6e6), v6dd

    Begin block 0x6e2
    prev=[0x6d5], succ=[]
    =================================
    0x6e2: v6e2(0x0) = CONST 
    0x6e5: REVERT v6e2(0x0), v6e2(0x0)

    Begin block 0x6e6
    prev=[0x6d5], succ=[0x7315]
    =================================
    0x6e7: v6e7(0x6) = CONST 
    0x6ea: v6ea = SLOAD v6e7(0x6)
    0x6eb: v6eb(0xff) = CONST 
    0x6ed: v6ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v6eb(0xff)
    0x6ee: v6ee = AND v6ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v6ea
    0x6f0: SSTORE v6e7(0x6), v6ee
    0x6f1: JUMP v1c3(0x7315)

    Begin block 0x7315
    prev=[0x6e6], succ=[]
    =================================
    0x7316: STOP 

}

function isSuperOwner(address)() public {
    Begin block 0x1ca
    prev=[], succ=[0x1d1, 0x1d5]
    =================================
    0x1cb: v1cb = CALLVALUE 
    0x1cc: v1cc = ISZERO v1cb
    0x1cd: v1cd(0x1d5) = CONST 
    0x1d0: JUMPI v1cd(0x1d5), v1cc

    Begin block 0x1d1
    prev=[0x1ca], succ=[]
    =================================
    0x1d1: v1d1(0x0) = CONST 
    0x1d4: REVERT v1d1(0x0), v1d1(0x0)

    Begin block 0x1d5
    prev=[0x1ca], succ=[0x7336]
    =================================
    0x1d6: v1d6(0x7336) = CONST 
    0x1d9: v1d9(0x1) = CONST 
    0x1db: v1db(0xa0) = CONST 
    0x1dd: v1dd(0x2) = CONST 
    0x1df: v1df(0x10000000000000000000000000000000000000000) = EXP v1dd(0x2), v1db(0xa0)
    0x1e0: v1e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1df(0x10000000000000000000000000000000000000000), v1d9(0x1)
    0x1e1: v1e1(0x4) = CONST 
    0x1e3: v1e3 = CALLDATALOAD v1e1(0x4)
    0x1e4: v1e4 = AND v1e3, v1e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e5: v1e5(0x6f2) = CONST 
    0x1e8: v1e8_0 = CALLPRIVATE v1e5(0x6f2), v1e4, v1d6(0x7336)

    Begin block 0x7336
    prev=[0x1d5], succ=[]
    =================================
    0x7337: v7337(0x40) = CONST 
    0x7339: v7339 = MLOAD v7337(0x40)
    0x733b: v733b = ISZERO v1e8_0
    0x733c: v733c = ISZERO v733b
    0x733e: MSTORE v7339, v733c
    0x733f: v733f(0x20) = CONST 
    0x7341: v7341 = ADD v733f(0x20), v7339
    0x7342: v7342(0x40) = CONST 
    0x7344: v7344 = MLOAD v7342(0x40)
    0x7347: v7347 = SUB v7341, v7344
    0x7349: RETURN v7344, v7347

}

function setToken(address)() public {
    Begin block 0x1fd
    prev=[], succ=[0x204, 0x208]
    =================================
    0x1fe: v1fe = CALLVALUE 
    0x1ff: v1ff = ISZERO v1fe
    0x200: v200(0x208) = CONST 
    0x203: JUMPI v200(0x208), v1ff

    Begin block 0x204
    prev=[0x1fd], succ=[]
    =================================
    0x204: v204(0x0) = CONST 
    0x207: REVERT v204(0x0), v204(0x0)

    Begin block 0x208
    prev=[0x1fd], succ=[0x722]
    =================================
    0x209: v209(0x7369) = CONST 
    0x20c: v20c(0x1) = CONST 
    0x20e: v20e(0xa0) = CONST 
    0x210: v210(0x2) = CONST 
    0x212: v212(0x10000000000000000000000000000000000000000) = EXP v210(0x2), v20e(0xa0)
    0x213: v213(0xffffffffffffffffffffffffffffffffffffffff) = SUB v212(0x10000000000000000000000000000000000000000), v20c(0x1)
    0x214: v214(0x4) = CONST 
    0x216: v216 = CALLDATALOAD v214(0x4)
    0x217: v217 = AND v216, v213(0xffffffffffffffffffffffffffffffffffffffff)
    0x218: v218(0x722) = CONST 
    0x21b: JUMP v218(0x722)

    Begin block 0x722
    prev=[0x208], succ=[0x72b]
    =================================
    0x723: v723(0x72b) = CONST 
    0x726: v726 = CALLER 
    0x727: v727(0x6f2) = CONST 
    0x72a: v72a_0 = CALLPRIVATE v727(0x6f2), v726, v723(0x72b)

    Begin block 0x72b
    prev=[0x722], succ=[0x732, 0x736]
    =================================
    0x72c: v72c = ISZERO v72a_0
    0x72d: v72d = ISZERO v72c
    0x72e: v72e(0x736) = CONST 
    0x731: JUMPI v72e(0x736), v72d

    Begin block 0x732
    prev=[0x72b], succ=[]
    =================================
    0x732: v732(0x0) = CONST 
    0x735: REVERT v732(0x0), v732(0x0)

    Begin block 0x736
    prev=[0x72b], succ=[0x747, 0x74b]
    =================================
    0x737: v737(0x1) = CONST 
    0x739: v739(0xa0) = CONST 
    0x73b: v73b(0x2) = CONST 
    0x73d: v73d(0x10000000000000000000000000000000000000000) = EXP v73b(0x2), v739(0xa0)
    0x73e: v73e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73d(0x10000000000000000000000000000000000000000), v737(0x1)
    0x740: v740 = AND v217, v73e(0xffffffffffffffffffffffffffffffffffffffff)
    0x741: v741 = ISZERO v740
    0x742: v742 = ISZERO v741
    0x743: v743(0x74b) = CONST 
    0x746: JUMPI v743(0x74b), v742

    Begin block 0x747
    prev=[0x736], succ=[]
    =================================
    0x747: v747(0x0) = CONST 
    0x74a: REVERT v747(0x0), v747(0x0)

    Begin block 0x74b
    prev=[0x736], succ=[0x762, 0x766]
    =================================
    0x74c: v74c(0x9) = CONST 
    0x74e: v74e = SLOAD v74c(0x9)
    0x74f: v74f(0x1) = CONST 
    0x751: v751(0xa0) = CONST 
    0x753: v753(0x2) = CONST 
    0x755: v755(0x10000000000000000000000000000000000000000) = EXP v753(0x2), v751(0xa0)
    0x756: v756(0xffffffffffffffffffffffffffffffffffffffff) = SUB v755(0x10000000000000000000000000000000000000000), v74f(0x1)
    0x759: v759 = AND v756(0xffffffffffffffffffffffffffffffffffffffff), v217
    0x75b: v75b = AND v74e, v756(0xffffffffffffffffffffffffffffffffffffffff)
    0x75c: v75c = EQ v75b, v759
    0x75d: v75d = ISZERO v75c
    0x75e: v75e(0x766) = CONST 
    0x761: JUMPI v75e(0x766), v75d

    Begin block 0x762
    prev=[0x74b], succ=[]
    =================================
    0x762: v762(0x0) = CONST 
    0x765: REVERT v762(0x0), v762(0x0)

    Begin block 0x766
    prev=[0x74b], succ=[0x7369]
    =================================
    0x767: v767(0x9) = CONST 
    0x769: v769 = SLOAD v767(0x9)
    0x76a: v76a(0x1) = CONST 
    0x76c: v76c(0xa0) = CONST 
    0x76e: v76e(0x2) = CONST 
    0x770: v770(0x10000000000000000000000000000000000000000) = EXP v76e(0x2), v76c(0xa0)
    0x771: v771(0xffffffffffffffffffffffffffffffffffffffff) = SUB v770(0x10000000000000000000000000000000000000000), v76a(0x1)
    0x774: v774 = AND v217, v771(0xffffffffffffffffffffffffffffffffffffffff)
    0x776: v776 = AND v769, v771(0xffffffffffffffffffffffffffffffffffffffff)
    0x777: v777(0x29f6cac6717b2d2d00a1713b65bb0d75147a21592a15d359d4e2688a99a94916) = CONST 
    0x798: v798(0x40) = CONST 
    0x79a: v79a = MLOAD v798(0x40)
    0x79b: v79b(0x40) = CONST 
    0x79d: v79d = MLOAD v79b(0x40)
    0x7a0: v7a0 = SUB v79a, v79d
    0x7a2: LOG3 v79d, v7a0, v777(0x29f6cac6717b2d2d00a1713b65bb0d75147a21592a15d359d4e2688a99a94916), v776, v774
    0x7a3: v7a3(0x9) = CONST 
    0x7a6: v7a6 = SLOAD v7a3(0x9)
    0x7a7: v7a7(0x1) = CONST 
    0x7a9: v7a9(0xa0) = CONST 
    0x7ab: v7ab(0x2) = CONST 
    0x7ad: v7ad(0x10000000000000000000000000000000000000000) = EXP v7ab(0x2), v7a9(0xa0)
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ad(0x10000000000000000000000000000000000000000), v7a7(0x1)
    0x7af: v7af(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b0: v7b0 = AND v7af(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7a6
    0x7b1: v7b1(0x1) = CONST 
    0x7b3: v7b3(0xa0) = CONST 
    0x7b5: v7b5(0x2) = CONST 
    0x7b7: v7b7(0x10000000000000000000000000000000000000000) = EXP v7b5(0x2), v7b3(0xa0)
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b7(0x10000000000000000000000000000000000000000), v7b1(0x1)
    0x7bc: v7bc = AND v7b8(0xffffffffffffffffffffffffffffffffffffffff), v217
    0x7c0: v7c0 = OR v7bc, v7b0
    0x7c2: SSTORE v7a3(0x9), v7c0
    0x7c3: JUMP v209(0x7369)

    Begin block 0x7369
    prev=[0x766], succ=[]
    =================================
    0x736a: STOP 

}

function removeOwner(address)() public {
    Begin block 0x21c
    prev=[], succ=[0x223, 0x227]
    =================================
    0x21d: v21d = CALLVALUE 
    0x21e: v21e = ISZERO v21d
    0x21f: v21f(0x227) = CONST 
    0x222: JUMPI v21f(0x227), v21e

    Begin block 0x223
    prev=[0x21c], succ=[]
    =================================
    0x223: v223(0x0) = CONST 
    0x226: REVERT v223(0x0), v223(0x0)

    Begin block 0x227
    prev=[0x21c], succ=[0x7c4]
    =================================
    0x228: v228(0x738a) = CONST 
    0x22b: v22b(0x1) = CONST 
    0x22d: v22d(0xa0) = CONST 
    0x22f: v22f(0x2) = CONST 
    0x231: v231(0x10000000000000000000000000000000000000000) = EXP v22f(0x2), v22d(0xa0)
    0x232: v232(0xffffffffffffffffffffffffffffffffffffffff) = SUB v231(0x10000000000000000000000000000000000000000), v22b(0x1)
    0x233: v233(0x4) = CONST 
    0x235: v235 = CALLDATALOAD v233(0x4)
    0x236: v236 = AND v235, v232(0xffffffffffffffffffffffffffffffffffffffff)
    0x237: v237(0x7c4) = CONST 
    0x23a: JUMP v237(0x7c4)

    Begin block 0x7c4
    prev=[0x227], succ=[0x7cd]
    =================================
    0x7c5: v7c5(0x7cd) = CONST 
    0x7c8: v7c8 = CALLER 
    0x7c9: v7c9(0x6f2) = CONST 
    0x7cc: v7cc_0 = CALLPRIVATE v7c9(0x6f2), v7c8, v7c5(0x7cd)

    Begin block 0x7cd
    prev=[0x7c4], succ=[0x7d4, 0x7d8]
    =================================
    0x7ce: v7ce = ISZERO v7cc_0
    0x7cf: v7cf = ISZERO v7ce
    0x7d0: v7d0(0x7d8) = CONST 
    0x7d3: JUMPI v7d0(0x7d8), v7cf

    Begin block 0x7d4
    prev=[0x7cd], succ=[]
    =================================
    0x7d4: v7d4(0x0) = CONST 
    0x7d7: REVERT v7d4(0x0), v7d4(0x0)

    Begin block 0x7d8
    prev=[0x7cd], succ=[0x7fb, 0x7ff]
    =================================
    0x7d9: v7d9(0x1) = CONST 
    0x7db: v7db(0xa0) = CONST 
    0x7dd: v7dd(0x2) = CONST 
    0x7df: v7df(0x10000000000000000000000000000000000000000) = EXP v7dd(0x2), v7db(0xa0)
    0x7e0: v7e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7df(0x10000000000000000000000000000000000000000), v7d9(0x1)
    0x7e2: v7e2 = AND v236, v7e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x7e3: v7e3(0x0) = CONST 
    0x7e7: MSTORE v7e3(0x0), v7e2
    0x7e8: v7e8(0x4) = CONST 
    0x7ea: v7ea(0x20) = CONST 
    0x7ec: MSTORE v7ea(0x20), v7e8(0x4)
    0x7ed: v7ed(0x40) = CONST 
    0x7f0: v7f0 = SHA3 v7e3(0x0), v7ed(0x40)
    0x7f1: v7f1 = SLOAD v7f0
    0x7f2: v7f2(0xff) = CONST 
    0x7f4: v7f4 = AND v7f2(0xff), v7f1
    0x7f5: v7f5 = ISZERO v7f4
    0x7f6: v7f6 = ISZERO v7f5
    0x7f7: v7f7(0x7ff) = CONST 
    0x7fa: JUMPI v7f7(0x7ff), v7f6

    Begin block 0x7fb
    prev=[0x7d8], succ=[]
    =================================
    0x7fb: v7fb(0x0) = CONST 
    0x7fe: REVERT v7fb(0x0), v7fb(0x0)

    Begin block 0x7ff
    prev=[0x7d8], succ=[0x738a]
    =================================
    0x800: v800(0x1) = CONST 
    0x802: v802(0xa0) = CONST 
    0x804: v804(0x2) = CONST 
    0x806: v806(0x10000000000000000000000000000000000000000) = EXP v804(0x2), v802(0xa0)
    0x807: v807(0xffffffffffffffffffffffffffffffffffffffff) = SUB v806(0x10000000000000000000000000000000000000000), v800(0x1)
    0x809: v809 = AND v236, v807(0xffffffffffffffffffffffffffffffffffffffff)
    0x80a: v80a(0x0) = CONST 
    0x80e: MSTORE v80a(0x0), v809
    0x80f: v80f(0x4) = CONST 
    0x811: v811(0x20) = CONST 
    0x813: MSTORE v811(0x20), v80f(0x4)
    0x814: v814(0x40) = CONST 
    0x819: v819 = SHA3 v80a(0x0), v814(0x40)
    0x81b: v81b = SLOAD v819
    0x81c: v81c(0xff) = CONST 
    0x81e: v81e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v81c(0xff)
    0x81f: v81f = AND v81e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v81b
    0x821: SSTORE v819, v81f
    0x822: v822(0x6740775dd30bf47d42458b7044f4a4b0a275934f8a4f9269c8af6ab00b3a1e45) = CONST 
    0x844: v844 = MLOAD v814(0x40)
    0x845: v845(0x40) = CONST 
    0x847: v847 = MLOAD v845(0x40)
    0x84a: v84a = SUB v844, v847
    0x84c: LOG2 v847, v84a, v822(0x6740775dd30bf47d42458b7044f4a4b0a275934f8a4f9269c8af6ab00b3a1e45), v809
    0x84e: JUMP v228(0x738a)

    Begin block 0x738a
    prev=[0x7ff], succ=[]
    =================================
    0x738b: STOP 

}

function tokensPerWei()() public {
    Begin block 0x23b
    prev=[], succ=[0x242, 0x246]
    =================================
    0x23c: v23c = CALLVALUE 
    0x23d: v23d = ISZERO v23c
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x23b], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x23b], succ=[0x84f]
    =================================
    0x247: v247(0x73ab) = CONST 
    0x24a: v24a(0x84f) = CONST 
    0x24d: JUMP v24a(0x84f)

    Begin block 0x84f
    prev=[0x246], succ=[0x73ab]
    =================================
    0x850: v850(0xb) = CONST 
    0x852: v852 = SLOAD v850(0xb)
    0x854: JUMP v247(0x73ab)

    Begin block 0x73ab
    prev=[0x84f], succ=[]
    =================================
    0x73ac: v73ac(0x40) = CONST 
    0x73ae: v73ae = MLOAD v73ac(0x40)
    0x73b1: MSTORE v73ae, v852
    0x73b2: v73b2(0x20) = CONST 
    0x73b4: v73b4 = ADD v73b2(0x20), v73ae
    0x73b5: v73b5(0x40) = CONST 
    0x73b7: v73b7 = MLOAD v73b5(0x40)
    0x73ba: v73ba = SUB v73b4, v73b7
    0x73bc: RETURN v73b7, v73ba

}

function isBuyer(address)() public {
    Begin block 0x260
    prev=[], succ=[0x267, 0x26b]
    =================================
    0x261: v261 = CALLVALUE 
    0x262: v262 = ISZERO v261
    0x263: v263(0x26b) = CONST 
    0x266: JUMPI v263(0x26b), v262

    Begin block 0x267
    prev=[0x260], succ=[]
    =================================
    0x267: v267(0x0) = CONST 
    0x26a: REVERT v267(0x0), v267(0x0)

    Begin block 0x26b
    prev=[0x260], succ=[0x855]
    =================================
    0x26c: v26c(0x73dc) = CONST 
    0x26f: v26f(0x1) = CONST 
    0x271: v271(0xa0) = CONST 
    0x273: v273(0x2) = CONST 
    0x275: v275(0x10000000000000000000000000000000000000000) = EXP v273(0x2), v271(0xa0)
    0x276: v276(0xffffffffffffffffffffffffffffffffffffffff) = SUB v275(0x10000000000000000000000000000000000000000), v26f(0x1)
    0x277: v277(0x4) = CONST 
    0x279: v279 = CALLDATALOAD v277(0x4)
    0x27a: v27a = AND v279, v276(0xffffffffffffffffffffffffffffffffffffffff)
    0x27b: v27b(0x855) = CONST 
    0x27e: JUMP v27b(0x855)

    Begin block 0x855
    prev=[0x26b], succ=[0x73dc]
    =================================
    0x856: v856(0xf) = CONST 
    0x858: v858(0x20) = CONST 
    0x85a: MSTORE v858(0x20), v856(0xf)
    0x85b: v85b(0x0) = CONST 
    0x85f: MSTORE v85b(0x0), v27a
    0x860: v860(0x40) = CONST 
    0x863: v863 = SHA3 v85b(0x0), v860(0x40)
    0x864: v864 = SLOAD v863
    0x865: v865(0xff) = CONST 
    0x867: v867 = AND v865(0xff), v864
    0x869: JUMP v26c(0x73dc)

    Begin block 0x73dc
    prev=[0x855], succ=[]
    =================================
    0x73dd: v73dd(0x40) = CONST 
    0x73df: v73df = MLOAD v73dd(0x40)
    0x73e1: v73e1 = ISZERO v867
    0x73e2: v73e2 = ISZERO v73e1
    0x73e4: MSTORE v73df, v73e2
    0x73e5: v73e5(0x20) = CONST 
    0x73e7: v73e7 = ADD v73e5(0x20), v73df
    0x73e8: v73e8(0x40) = CONST 
    0x73ea: v73ea = MLOAD v73e8(0x40)
    0x73ed: v73ed = SUB v73e7, v73ea
    0x73ef: RETURN v73ea, v73ed

}

function isOwner(address)() public {
    Begin block 0x27f
    prev=[], succ=[0x286, 0x28a]
    =================================
    0x280: v280 = CALLVALUE 
    0x281: v281 = ISZERO v280
    0x282: v282(0x28a) = CONST 
    0x285: JUMPI v282(0x28a), v281

    Begin block 0x286
    prev=[0x27f], succ=[]
    =================================
    0x286: v286(0x0) = CONST 
    0x289: REVERT v286(0x0), v286(0x0)

    Begin block 0x28a
    prev=[0x27f], succ=[0x740f]
    =================================
    0x28b: v28b(0x740f) = CONST 
    0x28e: v28e(0x1) = CONST 
    0x290: v290(0xa0) = CONST 
    0x292: v292(0x2) = CONST 
    0x294: v294(0x10000000000000000000000000000000000000000) = EXP v292(0x2), v290(0xa0)
    0x295: v295(0xffffffffffffffffffffffffffffffffffffffff) = SUB v294(0x10000000000000000000000000000000000000000), v28e(0x1)
    0x296: v296(0x4) = CONST 
    0x298: v298 = CALLDATALOAD v296(0x4)
    0x299: v299 = AND v298, v295(0xffffffffffffffffffffffffffffffffffffffff)
    0x29a: v29a(0x86a) = CONST 
    0x29d: v29d_0 = CALLPRIVATE v29a(0x86a), v299, v28b(0x740f)

    Begin block 0x740f
    prev=[0x28a], succ=[]
    =================================
    0x7410: v7410(0x40) = CONST 
    0x7412: v7412 = MLOAD v7410(0x40)
    0x7414: v7414 = ISZERO v29d_0
    0x7415: v7415 = ISZERO v7414
    0x7417: MSTORE v7412, v7415
    0x7418: v7418(0x20) = CONST 
    0x741a: v741a = ADD v7418(0x20), v7412
    0x741b: v741b(0x40) = CONST 
    0x741d: v741d = MLOAD v741b(0x40)
    0x7420: v7420 = SUB v741a, v741d
    0x7422: RETURN v741d, v7420

}

function ownerHistoryCount()() public {
    Begin block 0x29e
    prev=[], succ=[0x2a5, 0x2a9]
    =================================
    0x29f: v29f = CALLVALUE 
    0x2a0: v2a0 = ISZERO v29f
    0x2a1: v2a1(0x2a9) = CONST 
    0x2a4: JUMPI v2a1(0x2a9), v2a0

    Begin block 0x2a5
    prev=[0x29e], succ=[]
    =================================
    0x2a5: v2a5(0x0) = CONST 
    0x2a8: REVERT v2a5(0x0), v2a5(0x0)

    Begin block 0x2a9
    prev=[0x29e], succ=[0x7442]
    =================================
    0x2aa: v2aa(0x7442) = CONST 
    0x2ad: v2ad(0x89a) = CONST 
    0x2b0: v2b0_0 = CALLPRIVATE v2ad(0x89a), v2aa(0x7442)

    Begin block 0x7442
    prev=[0x2a9], succ=[]
    =================================
    0x7443: v7443(0x40) = CONST 
    0x7445: v7445 = MLOAD v7443(0x40)
    0x7448: MSTORE v7445, v2b0_0
    0x7449: v7449(0x20) = CONST 
    0x744b: v744b = ADD v7449(0x20), v7445
    0x744c: v744c(0x40) = CONST 
    0x744e: v744e = MLOAD v744c(0x40)
    0x7451: v7451 = SUB v744b, v744e
    0x7453: RETURN v744e, v7451

}

function balance2()() public {
    Begin block 0x2b1
    prev=[], succ=[0x2b8, 0x2bc]
    =================================
    0x2b2: v2b2 = CALLVALUE 
    0x2b3: v2b3 = ISZERO v2b2
    0x2b4: v2b4(0x2bc) = CONST 
    0x2b7: JUMPI v2b4(0x2bc), v2b3

    Begin block 0x2b8
    prev=[0x2b1], succ=[]
    =================================
    0x2b8: v2b8(0x0) = CONST 
    0x2bb: REVERT v2b8(0x0), v2b8(0x0)

    Begin block 0x2bc
    prev=[0x2b1], succ=[0x8a1]
    =================================
    0x2bd: v2bd(0x7473) = CONST 
    0x2c0: v2c0(0x8a1) = CONST 
    0x2c3: JUMP v2c0(0x8a1)

    Begin block 0x8a1
    prev=[0x2bc], succ=[0x7473]
    =================================
    0x8a2: v8a2(0x8) = CONST 
    0x8a4: v8a4 = SLOAD v8a2(0x8)
    0x8a6: JUMP v2bd(0x7473)

    Begin block 0x7473
    prev=[0x8a1], succ=[]
    =================================
    0x7474: v7474(0x40) = CONST 
    0x7476: v7476 = MLOAD v7474(0x40)
    0x7479: MSTORE v7476, v8a4
    0x747a: v747a(0x20) = CONST 
    0x747c: v747c = ADD v747a(0x20), v7476
    0x747d: v747d(0x40) = CONST 
    0x747f: v747f = MLOAD v747d(0x40)
    0x7482: v7482 = SUB v747c, v747f
    0x7484: RETURN v747f, v7482

}

function claimOwnership1()() public {
    Begin block 0x2c4
    prev=[], succ=[0x2cb, 0x2cf]
    =================================
    0x2c5: v2c5 = CALLVALUE 
    0x2c6: v2c6 = ISZERO v2c5
    0x2c7: v2c7(0x2cf) = CONST 
    0x2ca: JUMPI v2c7(0x2cf), v2c6

    Begin block 0x2cb
    prev=[0x2c4], succ=[]
    =================================
    0x2cb: v2cb(0x0) = CONST 
    0x2ce: REVERT v2cb(0x0), v2cb(0x0)

    Begin block 0x2cf
    prev=[0x2c4], succ=[0x8a7]
    =================================
    0x2d0: v2d0(0x74a4) = CONST 
    0x2d3: v2d3(0x8a7) = CONST 
    0x2d6: JUMP v2d3(0x8a7)

    Begin block 0x8a7
    prev=[0x2cf], succ=[0x8be, 0x8c2]
    =================================
    0x8a8: v8a8(0x1) = CONST 
    0x8aa: v8aa = SLOAD v8a8(0x1)
    0x8ab: v8ab = CALLER 
    0x8ac: v8ac(0x1) = CONST 
    0x8ae: v8ae(0xa0) = CONST 
    0x8b0: v8b0(0x2) = CONST 
    0x8b2: v8b2(0x10000000000000000000000000000000000000000) = EXP v8b0(0x2), v8ae(0xa0)
    0x8b3: v8b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b2(0x10000000000000000000000000000000000000000), v8ac(0x1)
    0x8b6: v8b6 = AND v8b3(0xffffffffffffffffffffffffffffffffffffffff), v8ab
    0x8b8: v8b8 = AND v8aa, v8b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8b9: v8b9 = EQ v8b8, v8b6
    0x8ba: v8ba(0x8c2) = CONST 
    0x8bd: JUMPI v8ba(0x8c2), v8b9

    Begin block 0x8be
    prev=[0x8a7], succ=[]
    =================================
    0x8be: v8be(0x0) = CONST 
    0x8c1: REVERT v8be(0x0), v8be(0x0)

    Begin block 0x8c2
    prev=[0x8a7], succ=[0x74a4]
    =================================
    0x8c3: v8c3(0x1) = CONST 
    0x8c6: v8c6 = SLOAD v8c3(0x1)
    0x8c7: v8c7(0x0) = CONST 
    0x8ca: v8ca = SLOAD v8c7(0x0)
    0x8cb: v8cb(0x1) = CONST 
    0x8cd: v8cd(0xa0) = CONST 
    0x8cf: v8cf(0x2) = CONST 
    0x8d1: v8d1(0x10000000000000000000000000000000000000000) = EXP v8cf(0x2), v8cd(0xa0)
    0x8d2: v8d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d1(0x10000000000000000000000000000000000000000), v8cb(0x1)
    0x8d3: v8d3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d6: v8d6 = AND v8d3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v8ca
    0x8d7: v8d7(0x1) = CONST 
    0x8d9: v8d9(0xa0) = CONST 
    0x8db: v8db(0x2) = CONST 
    0x8dd: v8dd(0x10000000000000000000000000000000000000000) = EXP v8db(0x2), v8d9(0xa0)
    0x8de: v8de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8dd(0x10000000000000000000000000000000000000000), v8d7(0x1)
    0x8e0: v8e0 = AND v8c6, v8de(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e1: v8e1 = OR v8e0, v8d6
    0x8e4: SSTORE v8c7(0x0), v8e1
    0x8e5: v8e5 = AND v8d3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v8c6
    0x8e7: SSTORE v8c3(0x1), v8e5
    0x8e8: JUMP v2d0(0x74a4)

    Begin block 0x74a4
    prev=[0x8c2], succ=[]
    =================================
    0x74a5: STOP 

}

function ownerHistory(uint256)() public {
    Begin block 0x2d7
    prev=[], succ=[0x2de, 0x2e2]
    =================================
    0x2d8: v2d8 = CALLVALUE 
    0x2d9: v2d9 = ISZERO v2d8
    0x2da: v2da(0x2e2) = CONST 
    0x2dd: JUMPI v2da(0x2e2), v2d9

    Begin block 0x2de
    prev=[0x2d7], succ=[]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e1: REVERT v2de(0x0), v2de(0x0)

    Begin block 0x2e2
    prev=[0x2d7], succ=[0x8e9]
    =================================
    0x2e3: v2e3(0x74c5) = CONST 
    0x2e6: v2e6(0x4) = CONST 
    0x2e8: v2e8 = CALLDATALOAD v2e6(0x4)
    0x2e9: v2e9(0x8e9) = CONST 
    0x2ec: JUMP v2e9(0x8e9)

    Begin block 0x8e9
    prev=[0x2e2], succ=[0x8f6, 0x8f7]
    =================================
    0x8ea: v8ea(0x5) = CONST 
    0x8ed: v8ed = SLOAD v8ea(0x5)
    0x8f1: v8f1 = LT v2e8, v8ed
    0x8f2: v8f2(0x8f7) = CONST 
    0x8f5: JUMPI v8f2(0x8f7), v8f1

    Begin block 0x8f6
    prev=[0x8e9], succ=[]
    =================================
    0x8f6: THROW 

    Begin block 0x8f7
    prev=[0x8e9], succ=[0x74c5]
    =================================
    0x8f8: v8f8(0x0) = CONST 
    0x8fc: MSTORE v8f8(0x0), v8ea(0x5)
    0x8fd: v8fd(0x20) = CONST 
    0x901: v901 = SHA3 v8f8(0x0), v8fd(0x20)
    0x902: v902 = ADD v901, v2e8
    0x903: v903 = SLOAD v902
    0x904: v904(0x1) = CONST 
    0x906: v906(0xa0) = CONST 
    0x908: v908(0x2) = CONST 
    0x90a: v90a(0x10000000000000000000000000000000000000000) = EXP v908(0x2), v906(0xa0)
    0x90b: v90b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v90a(0x10000000000000000000000000000000000000000), v904(0x1)
    0x90c: v90c = AND v90b(0xffffffffffffffffffffffffffffffffffffffff), v903
    0x910: JUMP v2e3(0x74c5)

    Begin block 0x74c5
    prev=[0x8f7], succ=[]
    =================================
    0x74c6: v74c6(0x40) = CONST 
    0x74c8: v74c8 = MLOAD v74c6(0x40)
    0x74c9: v74c9(0x1) = CONST 
    0x74cb: v74cb(0xa0) = CONST 
    0x74cd: v74cd(0x2) = CONST 
    0x74cf: v74cf(0x10000000000000000000000000000000000000000) = EXP v74cd(0x2), v74cb(0xa0)
    0x74d0: v74d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74cf(0x10000000000000000000000000000000000000000), v74c9(0x1)
    0x74d3: v74d3 = AND v90c, v74d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x74d5: MSTORE v74c8, v74d3
    0x74d6: v74d6(0x20) = CONST 
    0x74d8: v74d8 = ADD v74d6(0x20), v74c8
    0x74d9: v74d9(0x40) = CONST 
    0x74db: v74db = MLOAD v74d9(0x40)
    0x74de: v74de = SUB v74d8, v74db
    0x74e0: RETURN v74db, v74de

}

function withdraw2(address)() public {
    Begin block 0x309
    prev=[], succ=[0x310, 0x314]
    =================================
    0x30a: v30a = CALLVALUE 
    0x30b: v30b = ISZERO v30a
    0x30c: v30c(0x314) = CONST 
    0x30f: JUMPI v30c(0x314), v30b

    Begin block 0x310
    prev=[0x309], succ=[]
    =================================
    0x310: v310(0x0) = CONST 
    0x313: REVERT v310(0x0), v310(0x0)

    Begin block 0x314
    prev=[0x309], succ=[0x7500]
    =================================
    0x315: v315(0x7500) = CONST 
    0x318: v318(0x1) = CONST 
    0x31a: v31a(0xa0) = CONST 
    0x31c: v31c(0x2) = CONST 
    0x31e: v31e(0x10000000000000000000000000000000000000000) = EXP v31c(0x2), v31a(0xa0)
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v31e(0x10000000000000000000000000000000000000000), v318(0x1)
    0x320: v320(0x4) = CONST 
    0x322: v322 = CALLDATALOAD v320(0x4)
    0x323: v323 = AND v322, v31f(0xffffffffffffffffffffffffffffffffffffffff)
    0x324: v324(0x911) = CONST 
    0x327: CALLPRIVATE v324(0x911), v323, v315(0x7500)

    Begin block 0x7500
    prev=[0x314], succ=[]
    =================================
    0x7501: STOP 

}

function owner2()() public {
    Begin block 0x328
    prev=[], succ=[0x32f, 0x333]
    =================================
    0x329: v329 = CALLVALUE 
    0x32a: v32a = ISZERO v329
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x328], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x328], succ=[0x96f]
    =================================
    0x334: v334(0x7521) = CONST 
    0x337: v337(0x96f) = CONST 
    0x33a: JUMP v337(0x96f)

    Begin block 0x96f
    prev=[0x333], succ=[0x7521]
    =================================
    0x970: v970(0x2) = CONST 
    0x972: v972 = SLOAD v970(0x2)
    0x973: v973(0x1) = CONST 
    0x975: v975(0xa0) = CONST 
    0x977: v977(0x2) = CONST 
    0x979: v979(0x10000000000000000000000000000000000000000) = EXP v977(0x2), v975(0xa0)
    0x97a: v97a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v979(0x10000000000000000000000000000000000000000), v973(0x1)
    0x97b: v97b = AND v97a(0xffffffffffffffffffffffffffffffffffffffff), v972
    0x97d: JUMP v334(0x7521)

    Begin block 0x7521
    prev=[0x96f], succ=[]
    =================================
    0x7522: v7522(0x40) = CONST 
    0x7524: v7524 = MLOAD v7522(0x40)
    0x7525: v7525(0x1) = CONST 
    0x7527: v7527(0xa0) = CONST 
    0x7529: v7529(0x2) = CONST 
    0x752b: v752b(0x10000000000000000000000000000000000000000) = EXP v7529(0x2), v7527(0xa0)
    0x752c: v752c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v752b(0x10000000000000000000000000000000000000000), v7525(0x1)
    0x752f: v752f = AND v97b, v752c(0xffffffffffffffffffffffffffffffffffffffff)
    0x7531: MSTORE v7524, v752f
    0x7532: v7532(0x20) = CONST 
    0x7534: v7534 = ADD v7532(0x20), v7524
    0x7535: v7535(0x40) = CONST 
    0x7537: v7537 = MLOAD v7535(0x40)
    0x753a: v753a = SUB v7534, v7537
    0x753c: RETURN v7537, v753a

}

function weiToTokens(uint256)() public {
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
    prev=[0x33b], succ=[0x755c]
    =================================
    0x347: v347(0x755c) = CONST 
    0x34a: v34a(0x4) = CONST 
    0x34c: v34c = CALLDATALOAD v34a(0x4)
    0x34d: v34d(0x97e) = CONST 
    0x350: v350_0 = CALLPRIVATE v34d(0x97e), v34c, v347(0x755c)

    Begin block 0x755c
    prev=[0x346], succ=[]
    =================================
    0x755d: v755d(0x40) = CONST 
    0x755f: v755f = MLOAD v755d(0x40)
    0x7562: MSTORE v755f, v350_0
    0x7563: v7563(0x20) = CONST 
    0x7565: v7565 = ADD v7563(0x20), v755f
    0x7566: v7566(0x40) = CONST 
    0x7568: v7568 = MLOAD v7566(0x40)
    0x756b: v756b = SUB v7565, v7568
    0x756d: RETURN v7568, v756b

}

function paused()() public {
    Begin block 0x351
    prev=[], succ=[0x358, 0x35c]
    =================================
    0x352: v352 = CALLVALUE 
    0x353: v353 = ISZERO v352
    0x354: v354(0x35c) = CONST 
    0x357: JUMPI v354(0x35c), v353

    Begin block 0x358
    prev=[0x351], succ=[]
    =================================
    0x358: v358(0x0) = CONST 
    0x35b: REVERT v358(0x0), v358(0x0)

    Begin block 0x35c
    prev=[0x351], succ=[0x995]
    =================================
    0x35d: v35d(0x758d) = CONST 
    0x360: v360(0x995) = CONST 
    0x363: JUMP v360(0x995)

    Begin block 0x995
    prev=[0x35c], succ=[0x758d]
    =================================
    0x996: v996(0x6) = CONST 
    0x998: v998 = SLOAD v996(0x6)
    0x999: v999(0xff) = CONST 
    0x99b: v99b = AND v999(0xff), v998
    0x99d: JUMP v35d(0x758d)

    Begin block 0x758d
    prev=[0x995], succ=[]
    =================================
    0x758e: v758e(0x40) = CONST 
    0x7590: v7590 = MLOAD v758e(0x40)
    0x7592: v7592 = ISZERO v99b
    0x7593: v7593 = ISZERO v7592
    0x7595: MSTORE v7590, v7593
    0x7596: v7596(0x20) = CONST 
    0x7598: v7598 = ADD v7596(0x20), v7590
    0x7599: v7599(0x40) = CONST 
    0x759b: v759b = MLOAD v7599(0x40)
    0x759e: v759e = SUB v7598, v759b
    0x75a0: RETURN v759b, v759e

}

function totalTokensSold()() public {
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
    prev=[0x364], succ=[0x99e]
    =================================
    0x370: v370(0x75c0) = CONST 
    0x373: v373(0x99e) = CONST 
    0x376: JUMP v373(0x99e)

    Begin block 0x99e
    prev=[0x36f], succ=[0x75c0]
    =================================
    0x99f: v99f(0xd) = CONST 
    0x9a1: v9a1 = SLOAD v99f(0xd)
    0x9a3: JUMP v370(0x75c0)

    Begin block 0x75c0
    prev=[0x99e], succ=[]
    =================================
    0x75c1: v75c1(0x40) = CONST 
    0x75c3: v75c3 = MLOAD v75c1(0x40)
    0x75c6: MSTORE v75c3, v9a1
    0x75c7: v75c7(0x20) = CONST 
    0x75c9: v75c9 = ADD v75c7(0x20), v75c3
    0x75ca: v75ca(0x40) = CONST 
    0x75cc: v75cc = MLOAD v75ca(0x40)
    0x75cf: v75cf = SUB v75c9, v75cc
    0x75d1: RETURN v75cc, v75cf

}

function setTokenPrice(uint256)() public {
    Begin block 0x377
    prev=[], succ=[0x37e, 0x382]
    =================================
    0x378: v378 = CALLVALUE 
    0x379: v379 = ISZERO v378
    0x37a: v37a(0x382) = CONST 
    0x37d: JUMPI v37a(0x382), v379

    Begin block 0x37e
    prev=[0x377], succ=[]
    =================================
    0x37e: v37e(0x0) = CONST 
    0x381: REVERT v37e(0x0), v37e(0x0)

    Begin block 0x382
    prev=[0x377], succ=[0x9a4]
    =================================
    0x383: v383(0x75f1) = CONST 
    0x386: v386(0x4) = CONST 
    0x388: v388 = CALLDATALOAD v386(0x4)
    0x389: v389(0x9a4) = CONST 
    0x38c: JUMP v389(0x9a4)

    Begin block 0x9a4
    prev=[0x382], succ=[0x9ad]
    =================================
    0x9a5: v9a5(0x9ad) = CONST 
    0x9a8: v9a8 = CALLER 
    0x9a9: v9a9(0x6f2) = CONST 
    0x9ac: v9ac_0 = CALLPRIVATE v9a9(0x6f2), v9a8, v9a5(0x9ad)

    Begin block 0x9ad
    prev=[0x9a4], succ=[0x9b4, 0x9b8]
    =================================
    0x9ae: v9ae = ISZERO v9ac_0
    0x9af: v9af = ISZERO v9ae
    0x9b0: v9b0(0x9b8) = CONST 
    0x9b3: JUMPI v9b0(0x9b8), v9af

    Begin block 0x9b4
    prev=[0x9ad], succ=[]
    =================================
    0x9b4: v9b4(0x0) = CONST 
    0x9b7: REVERT v9b4(0x0), v9b4(0x0)

    Begin block 0x9b8
    prev=[0x9ad], succ=[0x9c1, 0x9c5]
    =================================
    0x9b9: v9b9(0x0) = CONST 
    0x9bc: v9bc = GT v388, v9b9(0x0)
    0x9bd: v9bd(0x9c5) = CONST 
    0x9c0: JUMPI v9bd(0x9c5), v9bc

    Begin block 0x9c1
    prev=[0x9b8], succ=[]
    =================================
    0x9c1: v9c1(0x0) = CONST 
    0x9c4: REVERT v9c1(0x0), v9c1(0x0)

    Begin block 0x9c5
    prev=[0x9b8], succ=[0x75f1]
    =================================
    0x9c6: v9c6(0x9764a880a23c0bd1482cfeffd1cd3452b170f0c91f86edb4bc86aa133e0b72a7) = CONST 
    0x9e7: v9e7(0xb) = CONST 
    0x9e9: v9e9 = SLOAD v9e7(0xb)
    0x9eb: v9eb(0x40) = CONST 
    0x9ed: v9ed = MLOAD v9eb(0x40)
    0x9f0: MSTORE v9ed, v9e9
    0x9f1: v9f1(0x20) = CONST 
    0x9f4: v9f4 = ADD v9ed, v9f1(0x20)
    0x9f5: MSTORE v9f4, v388
    0x9f6: v9f6(0x40) = CONST 
    0x9fa: v9fa = ADD v9f6(0x40), v9ed
    0x9fc: v9fc = MLOAD v9f6(0x40)
    0x9ff: v9ff = SUB v9fa, v9fc
    0xa01: LOG1 v9fc, v9ff, v9c6(0x9764a880a23c0bd1482cfeffd1cd3452b170f0c91f86edb4bc86aa133e0b72a7)
    0xa02: va02(0xb) = CONST 
    0xa04: SSTORE va02(0xb), v388
    0xa05: JUMP v383(0x75f1)

    Begin block 0x75f1
    prev=[0x9c5], succ=[]
    =================================
    0x75f2: STOP 

}

function addOwner(address)() public {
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
    prev=[0x38d], succ=[0xa06]
    =================================
    0x399: v399(0x7612) = CONST 
    0x39c: v39c(0x1) = CONST 
    0x39e: v39e(0xa0) = CONST 
    0x3a0: v3a0(0x2) = CONST 
    0x3a2: v3a2(0x10000000000000000000000000000000000000000) = EXP v3a0(0x2), v39e(0xa0)
    0x3a3: v3a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a2(0x10000000000000000000000000000000000000000), v39c(0x1)
    0x3a4: v3a4(0x4) = CONST 
    0x3a6: v3a6 = CALLDATALOAD v3a4(0x4)
    0x3a7: v3a7 = AND v3a6, v3a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a8: v3a8(0xa06) = CONST 
    0x3ab: JUMP v3a8(0xa06)

    Begin block 0xa06
    prev=[0x398], succ=[0xa0f]
    =================================
    0xa07: va07(0xa0f) = CONST 
    0xa0a: va0a = CALLER 
    0xa0b: va0b(0x6f2) = CONST 
    0xa0e: va0e_0 = CALLPRIVATE va0b(0x6f2), va0a, va07(0xa0f)

    Begin block 0xa0f
    prev=[0xa06], succ=[0xa16, 0xa1a]
    =================================
    0xa10: va10 = ISZERO va0e_0
    0xa11: va11 = ISZERO va10
    0xa12: va12(0xa1a) = CONST 
    0xa15: JUMPI va12(0xa1a), va11

    Begin block 0xa16
    prev=[0xa0f], succ=[]
    =================================
    0xa16: va16(0x0) = CONST 
    0xa19: REVERT va16(0x0), va16(0x0)

    Begin block 0xa1a
    prev=[0xa0f], succ=[0xa2b, 0xa2f]
    =================================
    0xa1b: va1b(0x1) = CONST 
    0xa1d: va1d(0xa0) = CONST 
    0xa1f: va1f(0x2) = CONST 
    0xa21: va21(0x10000000000000000000000000000000000000000) = EXP va1f(0x2), va1d(0xa0)
    0xa22: va22(0xffffffffffffffffffffffffffffffffffffffff) = SUB va21(0x10000000000000000000000000000000000000000), va1b(0x1)
    0xa24: va24 = AND v3a7, va22(0xffffffffffffffffffffffffffffffffffffffff)
    0xa25: va25 = ISZERO va24
    0xa26: va26 = ISZERO va25
    0xa27: va27(0xa2f) = CONST 
    0xa2a: JUMPI va27(0xa2f), va26

    Begin block 0xa2b
    prev=[0xa1a], succ=[]
    =================================
    0xa2b: va2b(0x0) = CONST 
    0xa2e: REVERT va2b(0x0), va2b(0x0)

    Begin block 0xa2f
    prev=[0xa1a], succ=[0xa51, 0xa55]
    =================================
    0xa30: va30(0x1) = CONST 
    0xa32: va32(0xa0) = CONST 
    0xa34: va34(0x2) = CONST 
    0xa36: va36(0x10000000000000000000000000000000000000000) = EXP va34(0x2), va32(0xa0)
    0xa37: va37(0xffffffffffffffffffffffffffffffffffffffff) = SUB va36(0x10000000000000000000000000000000000000000), va30(0x1)
    0xa39: va39 = AND v3a7, va37(0xffffffffffffffffffffffffffffffffffffffff)
    0xa3a: va3a(0x0) = CONST 
    0xa3e: MSTORE va3a(0x0), va39
    0xa3f: va3f(0x4) = CONST 
    0xa41: va41(0x20) = CONST 
    0xa43: MSTORE va41(0x20), va3f(0x4)
    0xa44: va44(0x40) = CONST 
    0xa47: va47 = SHA3 va3a(0x0), va44(0x40)
    0xa48: va48 = SLOAD va47
    0xa49: va49(0xff) = CONST 
    0xa4b: va4b = AND va49(0xff), va48
    0xa4c: va4c = ISZERO va4b
    0xa4d: va4d(0xa55) = CONST 
    0xa50: JUMPI va4d(0xa55), va4c

    Begin block 0xa51
    prev=[0xa2f], succ=[]
    =================================
    0xa51: va51(0x0) = CONST 
    0xa54: REVERT va51(0x0), va51(0x0)

    Begin block 0xa55
    prev=[0xa2f], succ=[0xa8d]
    =================================
    0xa56: va56(0x1) = CONST 
    0xa58: va58(0xa0) = CONST 
    0xa5a: va5a(0x2) = CONST 
    0xa5c: va5c(0x10000000000000000000000000000000000000000) = EXP va5a(0x2), va58(0xa0)
    0xa5d: va5d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5c(0x10000000000000000000000000000000000000000), va56(0x1)
    0xa5f: va5f = AND v3a7, va5d(0xffffffffffffffffffffffffffffffffffffffff)
    0xa60: va60(0x0) = CONST 
    0xa64: MSTORE va60(0x0), va5f
    0xa65: va65(0x4) = CONST 
    0xa67: va67(0x20) = CONST 
    0xa69: MSTORE va67(0x20), va65(0x4)
    0xa6a: va6a(0x40) = CONST 
    0xa6d: va6d = SHA3 va60(0x0), va6a(0x40)
    0xa6f: va6f = SLOAD va6d
    0xa70: va70(0xff) = CONST 
    0xa72: va72(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va70(0xff)
    0xa73: va73 = AND va72(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va6f
    0xa74: va74(0x1) = CONST 
    0xa78: va78 = OR va74(0x1), va73
    0xa7b: SSTORE va6d, va78
    0xa7c: va7c(0x5) = CONST 
    0xa7f: va7f = SLOAD va7c(0x5)
    0xa83: va83 = ADD va7f, va74(0x1)
    0xa84: va84(0xa8d) = CONST 
    0xa89: va89(0xd23) = CONST 
    0xa8c: CALLPRIVATE va89(0xd23), va83, va7c(0x5), va84(0xa8d)

    Begin block 0xa8d
    prev=[0xa55], succ=[0x7612]
    =================================
    0xa8f: va8f(0x0) = CONST 
    0xa93: MSTORE va8f(0x0), va7c(0x5)
    0xa94: va94(0x20) = CONST 
    0xa98: va98 = SHA3 va8f(0x0), va94(0x20)
    0xa99: va99 = ADD va98, va7f
    0xa9b: va9b = SLOAD va99
    0xa9c: va9c(0x1) = CONST 
    0xa9e: va9e(0xa0) = CONST 
    0xaa0: vaa0(0x2) = CONST 
    0xaa2: vaa2(0x10000000000000000000000000000000000000000) = EXP vaa0(0x2), va9e(0xa0)
    0xaa3: vaa3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa2(0x10000000000000000000000000000000000000000), va9c(0x1)
    0xaa4: vaa4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaa3(0xffffffffffffffffffffffffffffffffffffffff)
    0xaa5: vaa5 = AND vaa4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va9b
    0xaa6: vaa6(0x1) = CONST 
    0xaa8: vaa8(0xa0) = CONST 
    0xaaa: vaaa(0x2) = CONST 
    0xaac: vaac(0x10000000000000000000000000000000000000000) = EXP vaaa(0x2), vaa8(0xa0)
    0xaad: vaad(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaac(0x10000000000000000000000000000000000000000), vaa6(0x1)
    0xaaf: vaaf = AND v3a7, vaad(0xffffffffffffffffffffffffffffffffffffffff)
    0xab2: vab2 = OR vaaf, vaa5
    0xab5: SSTORE va99, vab2
    0xab6: vab6(0x775e4f247a7723929d271ccf476b51fb4284053cb3fd6cf3400228a9c02dbb8) = CONST 
    0xad7: vad7(0x40) = CONST 
    0xad9: vad9 = MLOAD vad7(0x40)
    0xada: vada(0x40) = CONST 
    0xadc: vadc = MLOAD vada(0x40)
    0xadf: vadf = SUB vad9, vadc
    0xae1: LOG2 vadc, vadf, vab6(0x775e4f247a7723929d271ccf476b51fb4284053cb3fd6cf3400228a9c02dbb8), vaaf
    0xae3: JUMP v399(0x7612)

    Begin block 0x7612
    prev=[0xa8d], succ=[]
    =================================
    0x7613: STOP 

}

function owner1()() public {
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
    prev=[0x3ac], succ=[0xae4]
    =================================
    0x3b8: v3b8(0x7633) = CONST 
    0x3bb: v3bb(0xae4) = CONST 
    0x3be: JUMP v3bb(0xae4)

    Begin block 0xae4
    prev=[0x3b7], succ=[0x7633]
    =================================
    0xae5: vae5(0x0) = CONST 
    0xae7: vae7 = SLOAD vae5(0x0)
    0xae8: vae8(0x1) = CONST 
    0xaea: vaea(0xa0) = CONST 
    0xaec: vaec(0x2) = CONST 
    0xaee: vaee(0x10000000000000000000000000000000000000000) = EXP vaec(0x2), vaea(0xa0)
    0xaef: vaef(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaee(0x10000000000000000000000000000000000000000), vae8(0x1)
    0xaf0: vaf0 = AND vaef(0xffffffffffffffffffffffffffffffffffffffff), vae7
    0xaf2: JUMP v3b8(0x7633)

    Begin block 0x7633
    prev=[0xae4], succ=[]
    =================================
    0x7634: v7634(0x40) = CONST 
    0x7636: v7636 = MLOAD v7634(0x40)
    0x7637: v7637(0x1) = CONST 
    0x7639: v7639(0xa0) = CONST 
    0x763b: v763b(0x2) = CONST 
    0x763d: v763d(0x10000000000000000000000000000000000000000) = EXP v763b(0x2), v7639(0xa0)
    0x763e: v763e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v763d(0x10000000000000000000000000000000000000000), v7637(0x1)
    0x7641: v7641 = AND vaf0, v763e(0xffffffffffffffffffffffffffffffffffffffff)
    0x7643: MSTORE v7636, v7641
    0x7644: v7644(0x20) = CONST 
    0x7646: v7646 = ADD v7644(0x20), v7636
    0x7647: v7647(0x40) = CONST 
    0x7649: v7649 = MLOAD v7647(0x40)
    0x764c: v764c = SUB v7646, v7649
    0x764e: RETURN v7649, v764c

}

function minPaymentWei()() public {
    Begin block 0x3bf
    prev=[], succ=[0x3c6, 0x3ca]
    =================================
    0x3c0: v3c0 = CALLVALUE 
    0x3c1: v3c1 = ISZERO v3c0
    0x3c2: v3c2(0x3ca) = CONST 
    0x3c5: JUMPI v3c2(0x3ca), v3c1

    Begin block 0x3c6
    prev=[0x3bf], succ=[]
    =================================
    0x3c6: v3c6(0x0) = CONST 
    0x3c9: REVERT v3c6(0x0), v3c6(0x0)

    Begin block 0x3ca
    prev=[0x3bf], succ=[0xaf3]
    =================================
    0x3cb: v3cb(0x766e) = CONST 
    0x3ce: v3ce(0xaf3) = CONST 
    0x3d1: JUMP v3ce(0xaf3)

    Begin block 0xaf3
    prev=[0x3ca], succ=[0x766e]
    =================================
    0xaf4: vaf4(0xa) = CONST 
    0xaf6: vaf6 = SLOAD vaf4(0xa)
    0xaf8: JUMP v3cb(0x766e)

    Begin block 0x766e
    prev=[0xaf3], succ=[]
    =================================
    0x766f: v766f(0x40) = CONST 
    0x7671: v7671 = MLOAD v766f(0x40)
    0x7674: MSTORE v7671, vaf6
    0x7675: v7675(0x20) = CONST 
    0x7677: v7677 = ADD v7675(0x20), v7671
    0x7678: v7678(0x40) = CONST 
    0x767a: v767a = MLOAD v7678(0x40)
    0x767d: v767d = SUB v7677, v767a
    0x767f: RETURN v767a, v767d

}

function ownerMap(address)() public {
    Begin block 0x3d2
    prev=[], succ=[0x3d9, 0x3dd]
    =================================
    0x3d3: v3d3 = CALLVALUE 
    0x3d4: v3d4 = ISZERO v3d3
    0x3d5: v3d5(0x3dd) = CONST 
    0x3d8: JUMPI v3d5(0x3dd), v3d4

    Begin block 0x3d9
    prev=[0x3d2], succ=[]
    =================================
    0x3d9: v3d9(0x0) = CONST 
    0x3dc: REVERT v3d9(0x0), v3d9(0x0)

    Begin block 0x3dd
    prev=[0x3d2], succ=[0xaf9]
    =================================
    0x3de: v3de(0x769f) = CONST 
    0x3e1: v3e1(0x1) = CONST 
    0x3e3: v3e3(0xa0) = CONST 
    0x3e5: v3e5(0x2) = CONST 
    0x3e7: v3e7(0x10000000000000000000000000000000000000000) = EXP v3e5(0x2), v3e3(0xa0)
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e7(0x10000000000000000000000000000000000000000), v3e1(0x1)
    0x3e9: v3e9(0x4) = CONST 
    0x3eb: v3eb = CALLDATALOAD v3e9(0x4)
    0x3ec: v3ec = AND v3eb, v3e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ed: v3ed(0xaf9) = CONST 
    0x3f0: JUMP v3ed(0xaf9)

    Begin block 0xaf9
    prev=[0x3dd], succ=[0x769f]
    =================================
    0xafa: vafa(0x4) = CONST 
    0xafc: vafc(0x20) = CONST 
    0xafe: MSTORE vafc(0x20), vafa(0x4)
    0xaff: vaff(0x0) = CONST 
    0xb03: MSTORE vaff(0x0), v3ec
    0xb04: vb04(0x40) = CONST 
    0xb07: vb07 = SHA3 vaff(0x0), vb04(0x40)
    0xb08: vb08 = SLOAD vb07
    0xb09: vb09(0xff) = CONST 
    0xb0b: vb0b = AND vb09(0xff), vb08
    0xb0d: JUMP v3de(0x769f)

    Begin block 0x769f
    prev=[0xaf9], succ=[]
    =================================
    0x76a0: v76a0(0x40) = CONST 
    0x76a2: v76a2 = MLOAD v76a0(0x40)
    0x76a4: v76a4 = ISZERO vb0b
    0x76a5: v76a5 = ISZERO v76a4
    0x76a7: MSTORE v76a2, v76a5
    0x76a8: v76a8(0x20) = CONST 
    0x76aa: v76aa = ADD v76a8(0x20), v76a2
    0x76ab: v76ab(0x40) = CONST 
    0x76ad: v76ad = MLOAD v76ab(0x40)
    0x76b0: v76b0 = SUB v76aa, v76ad
    0x76b2: RETURN v76ad, v76b0

}

function setMaxCapTokens(uint256)() public {
    Begin block 0x3f1
    prev=[], succ=[0x3f8, 0x3fc]
    =================================
    0x3f2: v3f2 = CALLVALUE 
    0x3f3: v3f3 = ISZERO v3f2
    0x3f4: v3f4(0x3fc) = CONST 
    0x3f7: JUMPI v3f4(0x3fc), v3f3

    Begin block 0x3f8
    prev=[0x3f1], succ=[]
    =================================
    0x3f8: v3f8(0x0) = CONST 
    0x3fb: REVERT v3f8(0x0), v3f8(0x0)

    Begin block 0x3fc
    prev=[0x3f1], succ=[0xb0e]
    =================================
    0x3fd: v3fd(0x76d2) = CONST 
    0x400: v400(0x4) = CONST 
    0x402: v402 = CALLDATALOAD v400(0x4)
    0x403: v403(0xb0e) = CONST 
    0x406: JUMP v403(0xb0e)

    Begin block 0xb0e
    prev=[0x3fc], succ=[0xb17]
    =================================
    0xb0f: vb0f(0xb17) = CONST 
    0xb12: vb12 = CALLER 
    0xb13: vb13(0x6f2) = CONST 
    0xb16: vb16_0 = CALLPRIVATE vb13(0x6f2), vb12, vb0f(0xb17)

    Begin block 0xb17
    prev=[0xb0e], succ=[0xb1e, 0xb22]
    =================================
    0xb18: vb18 = ISZERO vb16_0
    0xb19: vb19 = ISZERO vb18
    0xb1a: vb1a(0xb22) = CONST 
    0xb1d: JUMPI vb1a(0xb22), vb19

    Begin block 0xb1e
    prev=[0xb17], succ=[]
    =================================
    0xb1e: vb1e(0x0) = CONST 
    0xb21: REVERT vb1e(0x0), vb1e(0x0)

    Begin block 0xb22
    prev=[0xb17], succ=[0xb2b, 0xb2f]
    =================================
    0xb23: vb23(0x0) = CONST 
    0xb26: vb26 = GT v402, vb23(0x0)
    0xb27: vb27(0xb2f) = CONST 
    0xb2a: JUMPI vb27(0xb2f), vb26

    Begin block 0xb2b
    prev=[0xb22], succ=[]
    =================================
    0xb2b: vb2b(0x0) = CONST 
    0xb2e: REVERT vb2b(0x0), vb2b(0x0)

    Begin block 0xb2f
    prev=[0xb22], succ=[0x76d2]
    =================================
    0xb30: vb30(0x7685e8a6e8433d579334c4cd9620b739642e9d4754adb1a1f4232d1dce059901) = CONST 
    0xb51: vb51(0xc) = CONST 
    0xb53: vb53 = SLOAD vb51(0xc)
    0xb55: vb55(0x40) = CONST 
    0xb57: vb57 = MLOAD vb55(0x40)
    0xb5a: MSTORE vb57, vb53
    0xb5b: vb5b(0x20) = CONST 
    0xb5e: vb5e = ADD vb57, vb5b(0x20)
    0xb5f: MSTORE vb5e, v402
    0xb60: vb60(0x40) = CONST 
    0xb64: vb64 = ADD vb60(0x40), vb57
    0xb66: vb66 = MLOAD vb60(0x40)
    0xb69: vb69 = SUB vb64, vb66
    0xb6b: LOG1 vb66, vb69, vb30(0x7685e8a6e8433d579334c4cd9620b739642e9d4754adb1a1f4232d1dce059901)
    0xb6c: vb6c(0xc) = CONST 
    0xb6e: SSTORE vb6c(0xc), v402
    0xb6f: JUMP v3fd(0x76d2)

    Begin block 0x76d2
    prev=[0xb2f], succ=[]
    =================================
    0x76d3: STOP 

}

function pause()() public {
    Begin block 0x407
    prev=[], succ=[0x40e, 0x412]
    =================================
    0x408: v408 = CALLVALUE 
    0x409: v409 = ISZERO v408
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x407], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x407], succ=[0xb70]
    =================================
    0x413: v413(0x76f3) = CONST 
    0x416: v416(0xb70) = CONST 
    0x419: JUMP v416(0xb70)

    Begin block 0xb70
    prev=[0x412], succ=[0xb79]
    =================================
    0xb71: vb71(0xb79) = CONST 
    0xb74: vb74 = CALLER 
    0xb75: vb75(0x6f2) = CONST 
    0xb78: vb78_0 = CALLPRIVATE vb75(0x6f2), vb74, vb71(0xb79)

    Begin block 0xb79
    prev=[0xb70], succ=[0xb80, 0xb84]
    =================================
    0xb7a: vb7a = ISZERO vb78_0
    0xb7b: vb7b = ISZERO vb7a
    0xb7c: vb7c(0xb84) = CONST 
    0xb7f: JUMPI vb7c(0xb84), vb7b

    Begin block 0xb80
    prev=[0xb79], succ=[]
    =================================
    0xb80: vb80(0x0) = CONST 
    0xb83: REVERT vb80(0x0), vb80(0x0)

    Begin block 0xb84
    prev=[0xb79], succ=[0x76f3]
    =================================
    0xb85: vb85(0x6) = CONST 
    0xb88: vb88 = SLOAD vb85(0x6)
    0xb89: vb89(0xff) = CONST 
    0xb8b: vb8b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb89(0xff)
    0xb8c: vb8c = AND vb8b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb88
    0xb8d: vb8d(0x1) = CONST 
    0xb8f: vb8f = OR vb8d(0x1), vb8c
    0xb91: SSTORE vb85(0x6), vb8f
    0xb92: JUMP v413(0x76f3)

    Begin block 0x76f3
    prev=[0xb84], succ=[]
    =================================
    0x76f4: STOP 

}

function totalWeiReceived()() public {
    Begin block 0x41a
    prev=[], succ=[0x421, 0x425]
    =================================
    0x41b: v41b = CALLVALUE 
    0x41c: v41c = ISZERO v41b
    0x41d: v41d(0x425) = CONST 
    0x420: JUMPI v41d(0x425), v41c

    Begin block 0x421
    prev=[0x41a], succ=[]
    =================================
    0x421: v421(0x0) = CONST 
    0x424: REVERT v421(0x0), v421(0x0)

    Begin block 0x425
    prev=[0x41a], succ=[0xb93]
    =================================
    0x426: v426(0x7714) = CONST 
    0x429: v429(0xb93) = CONST 
    0x42c: JUMP v429(0xb93)

    Begin block 0xb93
    prev=[0x425], succ=[0x7714]
    =================================
    0xb94: vb94(0xe) = CONST 
    0xb96: vb96 = SLOAD vb94(0xe)
    0xb98: JUMP v426(0x7714)

    Begin block 0x7714
    prev=[0xb93], succ=[]
    =================================
    0x7715: v7715(0x40) = CONST 
    0x7717: v7717 = MLOAD v7715(0x40)
    0x771a: MSTORE v7717, vb96
    0x771b: v771b(0x20) = CONST 
    0x771d: v771d = ADD v771b(0x20), v7717
    0x771e: v771e(0x40) = CONST 
    0x7720: v7720 = MLOAD v771e(0x40)
    0x7723: v7723 = SUB v771d, v7720
    0x7725: RETURN v7720, v7723

}

function claimOwnership2()() public {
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
    prev=[0x42d], succ=[0xb99]
    =================================
    0x439: v439(0x7745) = CONST 
    0x43c: v43c(0xb99) = CONST 
    0x43f: JUMP v43c(0xb99)

    Begin block 0xb99
    prev=[0x438], succ=[0xbb0, 0xbb4]
    =================================
    0xb9a: vb9a(0x3) = CONST 
    0xb9c: vb9c = SLOAD vb9a(0x3)
    0xb9d: vb9d = CALLER 
    0xb9e: vb9e(0x1) = CONST 
    0xba0: vba0(0xa0) = CONST 
    0xba2: vba2(0x2) = CONST 
    0xba4: vba4(0x10000000000000000000000000000000000000000) = EXP vba2(0x2), vba0(0xa0)
    0xba5: vba5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba4(0x10000000000000000000000000000000000000000), vb9e(0x1)
    0xba8: vba8 = AND vba5(0xffffffffffffffffffffffffffffffffffffffff), vb9d
    0xbaa: vbaa = AND vb9c, vba5(0xffffffffffffffffffffffffffffffffffffffff)
    0xbab: vbab = EQ vbaa, vba8
    0xbac: vbac(0xbb4) = CONST 
    0xbaf: JUMPI vbac(0xbb4), vbab

    Begin block 0xbb0
    prev=[0xb99], succ=[]
    =================================
    0xbb0: vbb0(0x0) = CONST 
    0xbb3: REVERT vbb0(0x0), vbb0(0x0)

    Begin block 0xbb4
    prev=[0xb99], succ=[0x7745]
    =================================
    0xbb5: vbb5(0x3) = CONST 
    0xbb8: vbb8 = SLOAD vbb5(0x3)
    0xbb9: vbb9(0x2) = CONST 
    0xbbc: vbbc = SLOAD vbb9(0x2)
    0xbbd: vbbd(0x1) = CONST 
    0xbbf: vbbf(0xa0) = CONST 
    0xbc1: vbc1(0x2) = CONST 
    0xbc3: vbc3(0x10000000000000000000000000000000000000000) = EXP vbc1(0x2), vbbf(0xa0)
    0xbc4: vbc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc3(0x10000000000000000000000000000000000000000), vbbd(0x1)
    0xbc5: vbc5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vbc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xbc8: vbc8 = AND vbc5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbbc
    0xbc9: vbc9(0x1) = CONST 
    0xbcb: vbcb(0xa0) = CONST 
    0xbcd: vbcd(0x2) = CONST 
    0xbcf: vbcf(0x10000000000000000000000000000000000000000) = EXP vbcd(0x2), vbcb(0xa0)
    0xbd0: vbd0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbcf(0x10000000000000000000000000000000000000000), vbc9(0x1)
    0xbd2: vbd2 = AND vbb8, vbd0(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd3: vbd3 = OR vbd2, vbc8
    0xbd6: SSTORE vbb9(0x2), vbd3
    0xbd7: vbd7 = AND vbc5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbb8
    0xbd9: SSTORE vbb5(0x3), vbd7
    0xbda: JUMP v439(0x7745)

    Begin block 0x7745
    prev=[0xbb4], succ=[]
    =================================
    0x7746: STOP 

}

function pendingOwner2()() public {
    Begin block 0x440
    prev=[], succ=[0x447, 0x44b]
    =================================
    0x441: v441 = CALLVALUE 
    0x442: v442 = ISZERO v441
    0x443: v443(0x44b) = CONST 
    0x446: JUMPI v443(0x44b), v442

    Begin block 0x447
    prev=[0x440], succ=[]
    =================================
    0x447: v447(0x0) = CONST 
    0x44a: REVERT v447(0x0), v447(0x0)

    Begin block 0x44b
    prev=[0x440], succ=[0xbdb]
    =================================
    0x44c: v44c(0x7766) = CONST 
    0x44f: v44f(0xbdb) = CONST 
    0x452: JUMP v44f(0xbdb)

    Begin block 0xbdb
    prev=[0x44b], succ=[0x7766]
    =================================
    0xbdc: vbdc(0x3) = CONST 
    0xbde: vbde = SLOAD vbdc(0x3)
    0xbdf: vbdf(0x1) = CONST 
    0xbe1: vbe1(0xa0) = CONST 
    0xbe3: vbe3(0x2) = CONST 
    0xbe5: vbe5(0x10000000000000000000000000000000000000000) = EXP vbe3(0x2), vbe1(0xa0)
    0xbe6: vbe6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe5(0x10000000000000000000000000000000000000000), vbdf(0x1)
    0xbe7: vbe7 = AND vbe6(0xffffffffffffffffffffffffffffffffffffffff), vbde
    0xbe9: JUMP v44c(0x7766)

    Begin block 0x7766
    prev=[0xbdb], succ=[]
    =================================
    0x7767: v7767(0x40) = CONST 
    0x7769: v7769 = MLOAD v7767(0x40)
    0x776a: v776a(0x1) = CONST 
    0x776c: v776c(0xa0) = CONST 
    0x776e: v776e(0x2) = CONST 
    0x7770: v7770(0x10000000000000000000000000000000000000000) = EXP v776e(0x2), v776c(0xa0)
    0x7771: v7771(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7770(0x10000000000000000000000000000000000000000), v776a(0x1)
    0x7774: v7774 = AND vbe7, v7771(0xffffffffffffffffffffffffffffffffffffffff)
    0x7776: MSTORE v7769, v7774
    0x7777: v7777(0x20) = CONST 
    0x7779: v7779 = ADD v7777(0x20), v7769
    0x777a: v777a(0x40) = CONST 
    0x777c: v777c = MLOAD v777a(0x40)
    0x777f: v777f = SUB v7779, v777c
    0x7781: RETURN v777c, v777f

}

function pendingOwner1()() public {
    Begin block 0x453
    prev=[], succ=[0x45a, 0x45e]
    =================================
    0x454: v454 = CALLVALUE 
    0x455: v455 = ISZERO v454
    0x456: v456(0x45e) = CONST 
    0x459: JUMPI v456(0x45e), v455

    Begin block 0x45a
    prev=[0x453], succ=[]
    =================================
    0x45a: v45a(0x0) = CONST 
    0x45d: REVERT v45a(0x0), v45a(0x0)

    Begin block 0x45e
    prev=[0x453], succ=[0xbea]
    =================================
    0x45f: v45f(0x77a1) = CONST 
    0x462: v462(0xbea) = CONST 
    0x465: JUMP v462(0xbea)

    Begin block 0xbea
    prev=[0x45e], succ=[0x77a1]
    =================================
    0xbeb: vbeb(0x1) = CONST 
    0xbed: vbed = SLOAD vbeb(0x1)
    0xbee: vbee(0x1) = CONST 
    0xbf0: vbf0(0xa0) = CONST 
    0xbf2: vbf2(0x2) = CONST 
    0xbf4: vbf4(0x10000000000000000000000000000000000000000) = EXP vbf2(0x2), vbf0(0xa0)
    0xbf5: vbf5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbf4(0x10000000000000000000000000000000000000000), vbee(0x1)
    0xbf6: vbf6 = AND vbf5(0xffffffffffffffffffffffffffffffffffffffff), vbed
    0xbf8: JUMP v45f(0x77a1)

    Begin block 0x77a1
    prev=[0xbea], succ=[]
    =================================
    0x77a2: v77a2(0x40) = CONST 
    0x77a4: v77a4 = MLOAD v77a2(0x40)
    0x77a5: v77a5(0x1) = CONST 
    0x77a7: v77a7(0xa0) = CONST 
    0x77a9: v77a9(0x2) = CONST 
    0x77ab: v77ab(0x10000000000000000000000000000000000000000) = EXP v77a9(0x2), v77a7(0xa0)
    0x77ac: v77ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77ab(0x10000000000000000000000000000000000000000), v77a5(0x1)
    0x77af: v77af = AND vbf6, v77ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x77b1: MSTORE v77a4, v77af
    0x77b2: v77b2(0x20) = CONST 
    0x77b4: v77b4 = ADD v77b2(0x20), v77a4
    0x77b5: v77b5(0x40) = CONST 
    0x77b7: v77b7 = MLOAD v77b5(0x40)
    0x77ba: v77ba = SUB v77b4, v77b7
    0x77bc: RETURN v77b7, v77ba

}

function maxCapTokens()() public {
    Begin block 0x466
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x467: v467 = CALLVALUE 
    0x468: v468 = ISZERO v467
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x466], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x466], succ=[0xbf9]
    =================================
    0x472: v472(0x77dc) = CONST 
    0x475: v475(0xbf9) = CONST 
    0x478: JUMP v475(0xbf9)

    Begin block 0xbf9
    prev=[0x471], succ=[0x77dc]
    =================================
    0xbfa: vbfa(0xc) = CONST 
    0xbfc: vbfc = SLOAD vbfa(0xc)
    0xbfe: JUMP v472(0x77dc)

    Begin block 0x77dc
    prev=[0xbf9], succ=[]
    =================================
    0x77dd: v77dd(0x40) = CONST 
    0x77df: v77df = MLOAD v77dd(0x40)
    0x77e2: MSTORE v77df, vbfc
    0x77e3: v77e3(0x20) = CONST 
    0x77e5: v77e5 = ADD v77e3(0x20), v77df
    0x77e6: v77e6(0x40) = CONST 
    0x77e8: v77e8 = MLOAD v77e6(0x40)
    0x77eb: v77eb = SUB v77e5, v77e8
    0x77ed: RETURN v77e8, v77eb

}

function balance1()() public {
    Begin block 0x479
    prev=[], succ=[0x480, 0x484]
    =================================
    0x47a: v47a = CALLVALUE 
    0x47b: v47b = ISZERO v47a
    0x47c: v47c(0x484) = CONST 
    0x47f: JUMPI v47c(0x484), v47b

    Begin block 0x480
    prev=[0x479], succ=[]
    =================================
    0x480: v480(0x0) = CONST 
    0x483: REVERT v480(0x0), v480(0x0)

    Begin block 0x484
    prev=[0x479], succ=[0xbff]
    =================================
    0x485: v485(0x780d) = CONST 
    0x488: v488(0xbff) = CONST 
    0x48b: JUMP v488(0xbff)

    Begin block 0xbff
    prev=[0x484], succ=[0x780d]
    =================================
    0xc00: vc00(0x7) = CONST 
    0xc02: vc02 = SLOAD vc00(0x7)
    0xc04: JUMP v485(0x780d)

    Begin block 0x780d
    prev=[0xbff], succ=[]
    =================================
    0x780e: v780e(0x40) = CONST 
    0x7810: v7810 = MLOAD v780e(0x40)
    0x7813: MSTORE v7810, vc02
    0x7814: v7814(0x20) = CONST 
    0x7816: v7816 = ADD v7814(0x20), v7810
    0x7817: v7817(0x40) = CONST 
    0x7819: v7819 = MLOAD v7817(0x40)
    0x781c: v781c = SUB v7816, v7819
    0x781e: RETURN v7819, v781c

}

function transferOwnership2(address)() public {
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
    prev=[0x48c], succ=[0xc05]
    =================================
    0x498: v498(0x783e) = CONST 
    0x49b: v49b(0x1) = CONST 
    0x49d: v49d(0xa0) = CONST 
    0x49f: v49f(0x2) = CONST 
    0x4a1: v4a1(0x10000000000000000000000000000000000000000) = EXP v49f(0x2), v49d(0xa0)
    0x4a2: v4a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a1(0x10000000000000000000000000000000000000000), v49b(0x1)
    0x4a3: v4a3(0x4) = CONST 
    0x4a5: v4a5 = CALLDATALOAD v4a3(0x4)
    0x4a6: v4a6 = AND v4a5, v4a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a7: v4a7(0xc05) = CONST 
    0x4aa: JUMP v4a7(0xc05)

    Begin block 0xc05
    prev=[0x497], succ=[0xc1c, 0xc20]
    =================================
    0xc06: vc06(0x2) = CONST 
    0xc08: vc08 = SLOAD vc06(0x2)
    0xc09: vc09 = CALLER 
    0xc0a: vc0a(0x1) = CONST 
    0xc0c: vc0c(0xa0) = CONST 
    0xc0e: vc0e(0x2) = CONST 
    0xc10: vc10(0x10000000000000000000000000000000000000000) = EXP vc0e(0x2), vc0c(0xa0)
    0xc11: vc11(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc10(0x10000000000000000000000000000000000000000), vc0a(0x1)
    0xc14: vc14 = AND vc11(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0xc16: vc16 = AND vc08, vc11(0xffffffffffffffffffffffffffffffffffffffff)
    0xc17: vc17 = EQ vc16, vc14
    0xc18: vc18(0xc20) = CONST 
    0xc1b: JUMPI vc18(0xc20), vc17

    Begin block 0xc1c
    prev=[0xc05], succ=[]
    =================================
    0xc1c: vc1c(0x0) = CONST 
    0xc1f: REVERT vc1c(0x0), vc1c(0x0)

    Begin block 0xc20
    prev=[0xc05], succ=[0x783e]
    =================================
    0xc21: vc21(0x3) = CONST 
    0xc24: vc24 = SLOAD vc21(0x3)
    0xc25: vc25(0x1) = CONST 
    0xc27: vc27(0xa0) = CONST 
    0xc29: vc29(0x2) = CONST 
    0xc2b: vc2b(0x10000000000000000000000000000000000000000) = EXP vc29(0x2), vc27(0xa0)
    0xc2c: vc2c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc2b(0x10000000000000000000000000000000000000000), vc25(0x1)
    0xc2d: vc2d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc2c(0xffffffffffffffffffffffffffffffffffffffff)
    0xc2e: vc2e = AND vc2d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc24
    0xc2f: vc2f(0x1) = CONST 
    0xc31: vc31(0xa0) = CONST 
    0xc33: vc33(0x2) = CONST 
    0xc35: vc35(0x10000000000000000000000000000000000000000) = EXP vc33(0x2), vc31(0xa0)
    0xc36: vc36(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc35(0x10000000000000000000000000000000000000000), vc2f(0x1)
    0xc3a: vc3a = AND vc36(0xffffffffffffffffffffffffffffffffffffffff), v4a6
    0xc3e: vc3e = OR vc3a, vc2e
    0xc40: SSTORE vc21(0x3), vc3e
    0xc41: JUMP v498(0x783e)

    Begin block 0x783e
    prev=[0xc20], succ=[]
    =================================
    0x783f: STOP 

}

function transferOwnership1(address)() public {
    Begin block 0x4ab
    prev=[], succ=[0x4b2, 0x4b6]
    =================================
    0x4ac: v4ac = CALLVALUE 
    0x4ad: v4ad = ISZERO v4ac
    0x4ae: v4ae(0x4b6) = CONST 
    0x4b1: JUMPI v4ae(0x4b6), v4ad

    Begin block 0x4b2
    prev=[0x4ab], succ=[]
    =================================
    0x4b2: v4b2(0x0) = CONST 
    0x4b5: REVERT v4b2(0x0), v4b2(0x0)

    Begin block 0x4b6
    prev=[0x4ab], succ=[0xc42]
    =================================
    0x4b7: v4b7(0x785f) = CONST 
    0x4ba: v4ba(0x1) = CONST 
    0x4bc: v4bc(0xa0) = CONST 
    0x4be: v4be(0x2) = CONST 
    0x4c0: v4c0(0x10000000000000000000000000000000000000000) = EXP v4be(0x2), v4bc(0xa0)
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c0(0x10000000000000000000000000000000000000000), v4ba(0x1)
    0x4c2: v4c2(0x4) = CONST 
    0x4c4: v4c4 = CALLDATALOAD v4c2(0x4)
    0x4c5: v4c5 = AND v4c4, v4c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c6: v4c6(0xc42) = CONST 
    0x4c9: JUMP v4c6(0xc42)

    Begin block 0xc42
    prev=[0x4b6], succ=[0xc59, 0xc5d]
    =================================
    0xc43: vc43(0x0) = CONST 
    0xc45: vc45 = SLOAD vc43(0x0)
    0xc46: vc46 = CALLER 
    0xc47: vc47(0x1) = CONST 
    0xc49: vc49(0xa0) = CONST 
    0xc4b: vc4b(0x2) = CONST 
    0xc4d: vc4d(0x10000000000000000000000000000000000000000) = EXP vc4b(0x2), vc49(0xa0)
    0xc4e: vc4e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc4d(0x10000000000000000000000000000000000000000), vc47(0x1)
    0xc51: vc51 = AND vc4e(0xffffffffffffffffffffffffffffffffffffffff), vc46
    0xc53: vc53 = AND vc45, vc4e(0xffffffffffffffffffffffffffffffffffffffff)
    0xc54: vc54 = EQ vc53, vc51
    0xc55: vc55(0xc5d) = CONST 
    0xc58: JUMPI vc55(0xc5d), vc54

    Begin block 0xc59
    prev=[0xc42], succ=[]
    =================================
    0xc59: vc59(0x0) = CONST 
    0xc5c: REVERT vc59(0x0), vc59(0x0)

    Begin block 0xc5d
    prev=[0xc42], succ=[0x785f]
    =================================
    0xc5e: vc5e(0x1) = CONST 
    0xc61: vc61 = SLOAD vc5e(0x1)
    0xc62: vc62(0x1) = CONST 
    0xc64: vc64(0xa0) = CONST 
    0xc66: vc66(0x2) = CONST 
    0xc68: vc68(0x10000000000000000000000000000000000000000) = EXP vc66(0x2), vc64(0xa0)
    0xc69: vc69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc68(0x10000000000000000000000000000000000000000), vc62(0x1)
    0xc6a: vc6a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc69(0xffffffffffffffffffffffffffffffffffffffff)
    0xc6b: vc6b = AND vc6a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc61
    0xc6c: vc6c(0x1) = CONST 
    0xc6e: vc6e(0xa0) = CONST 
    0xc70: vc70(0x2) = CONST 
    0xc72: vc72(0x10000000000000000000000000000000000000000) = EXP vc70(0x2), vc6e(0xa0)
    0xc73: vc73(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc72(0x10000000000000000000000000000000000000000), vc6c(0x1)
    0xc77: vc77 = AND vc73(0xffffffffffffffffffffffffffffffffffffffff), v4c5
    0xc7b: vc7b = OR vc77, vc6b
    0xc7d: SSTORE vc5e(0x1), vc7b
    0xc7e: JUMP v4b7(0x785f)

    Begin block 0x785f
    prev=[0xc5d], succ=[]
    =================================
    0x7860: STOP 

}

function withdraw1(address)() public {
    Begin block 0x4ca
    prev=[], succ=[0x4d1, 0x4d5]
    =================================
    0x4cb: v4cb = CALLVALUE 
    0x4cc: v4cc = ISZERO v4cb
    0x4cd: v4cd(0x4d5) = CONST 
    0x4d0: JUMPI v4cd(0x4d5), v4cc

    Begin block 0x4d1
    prev=[0x4ca], succ=[]
    =================================
    0x4d1: v4d1(0x0) = CONST 
    0x4d4: REVERT v4d1(0x0), v4d1(0x0)

    Begin block 0x4d5
    prev=[0x4ca], succ=[0x7880]
    =================================
    0x4d6: v4d6(0x7880) = CONST 
    0x4d9: v4d9(0x1) = CONST 
    0x4db: v4db(0xa0) = CONST 
    0x4dd: v4dd(0x2) = CONST 
    0x4df: v4df(0x10000000000000000000000000000000000000000) = EXP v4dd(0x2), v4db(0xa0)
    0x4e0: v4e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4df(0x10000000000000000000000000000000000000000), v4d9(0x1)
    0x4e1: v4e1(0x4) = CONST 
    0x4e3: v4e3 = CALLDATALOAD v4e1(0x4)
    0x4e4: v4e4 = AND v4e3, v4e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e5: v4e5(0xc7f) = CONST 
    0x4e8: CALLPRIVATE v4e5(0xc7f), v4e4, v4d6(0x7880)

    Begin block 0x7880
    prev=[0x4d5], succ=[]
    =================================
    0x7881: STOP 

}

function sellTokensForEth(address,uint256)() public {
    Begin block 0x4e9
    prev=[], succ=[0x78a1]
    =================================
    0x4ea: v4ea(0x78a1) = CONST 
    0x4ed: v4ed(0x1) = CONST 
    0x4ef: v4ef(0xa0) = CONST 
    0x4f1: v4f1(0x2) = CONST 
    0x4f3: v4f3(0x10000000000000000000000000000000000000000) = EXP v4f1(0x2), v4ef(0xa0)
    0x4f4: v4f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f3(0x10000000000000000000000000000000000000000), v4ed(0x1)
    0x4f5: v4f5(0x4) = CONST 
    0x4f7: v4f7 = CALLDATALOAD v4f5(0x4)
    0x4f8: v4f8 = AND v4f7, v4f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f9: v4f9(0x24) = CONST 
    0x4fb: v4fb = CALLDATALOAD v4f9(0x24)
    0x4fc: v4fc(0x513) = CONST 
    0x4ff: CALLPRIVATE v4fc(0x513), v4fb, v4f8, v4ea(0x78a1)

    Begin block 0x78a1
    prev=[0x4e9], succ=[]
    =================================
    0x78a2: STOP 

}

function token()() public {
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
    prev=[0x500], succ=[0xcda]
    =================================
    0x50c: v50c(0x78c2) = CONST 
    0x50f: v50f(0xcda) = CONST 
    0x512: JUMP v50f(0xcda)

    Begin block 0xcda
    prev=[0x50b], succ=[0x78c2]
    =================================
    0xcdb: vcdb(0x9) = CONST 
    0xcdd: vcdd = SLOAD vcdb(0x9)
    0xcde: vcde(0x1) = CONST 
    0xce0: vce0(0xa0) = CONST 
    0xce2: vce2(0x2) = CONST 
    0xce4: vce4(0x10000000000000000000000000000000000000000) = EXP vce2(0x2), vce0(0xa0)
    0xce5: vce5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vce4(0x10000000000000000000000000000000000000000), vcde(0x1)
    0xce6: vce6 = AND vce5(0xffffffffffffffffffffffffffffffffffffffff), vcdd
    0xce8: JUMP v50c(0x78c2)

    Begin block 0x78c2
    prev=[0xcda], succ=[]
    =================================
    0x78c3: v78c3(0x40) = CONST 
    0x78c5: v78c5 = MLOAD v78c3(0x40)
    0x78c6: v78c6(0x1) = CONST 
    0x78c8: v78c8(0xa0) = CONST 
    0x78ca: v78ca(0x2) = CONST 
    0x78cc: v78cc(0x10000000000000000000000000000000000000000) = EXP v78ca(0x2), v78c8(0xa0)
    0x78cd: v78cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78cc(0x10000000000000000000000000000000000000000), v78c6(0x1)
    0x78d0: v78d0 = AND vce6, v78cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x78d2: MSTORE v78c5, v78d0
    0x78d3: v78d3(0x20) = CONST 
    0x78d5: v78d5 = ADD v78d3(0x20), v78c5
    0x78d6: v78d6(0x40) = CONST 
    0x78d8: v78d8 = MLOAD v78d6(0x40)
    0x78db: v78db = SUB v78d5, v78d8
    0x78dd: RETURN v78d8, v78db

}

function 0x513(v513arg0, v513arg1, v513arg2) private {
    Begin block 0x513
    prev=[], succ=[0x524, 0x528]
    =================================
    0x514: v514(0x6) = CONST 
    0x516: v516 = SLOAD v514(0x6)
    0x517: v517(0x0) = CONST 
    0x51c: v51c(0xff) = CONST 
    0x51e: v51e = AND v51c(0xff), v516
    0x51f: v51f = ISZERO v51e
    0x520: v520(0x528) = CONST 
    0x523: JUMPI v520(0x528), v51f

    Begin block 0x524
    prev=[0x513], succ=[]
    =================================
    0x524: v524(0x0) = CONST 
    0x527: REVERT v524(0x0), v524(0x0)

    Begin block 0x528
    prev=[0x513], succ=[0x533, 0x537]
    =================================
    0x529: v529(0xa) = CONST 
    0x52b: v52b = SLOAD v529(0xa)
    0x52d: v52d = LT v513arg0, v52b
    0x52e: v52e = ISZERO v52d
    0x52f: v52f(0x537) = CONST 
    0x532: JUMPI v52f(0x537), v52e

    Begin block 0x533
    prev=[0x528], succ=[]
    =================================
    0x533: v533(0x0) = CONST 
    0x536: REVERT v533(0x0), v533(0x0)

    Begin block 0x537
    prev=[0x528], succ=[0x540]
    =================================
    0x538: v538(0x540) = CONST 
    0x53c: v53c(0x97e) = CONST 
    0x53f: v53f_0 = CALLPRIVATE v53c(0x97e), v513arg0, v538(0x540)

    Begin block 0x540
    prev=[0x537], succ=[0x55a]
    =================================
    0x543: v543(0xc) = CONST 
    0x545: v545 = SLOAD v543(0xc)
    0x546: v546(0x55a) = CONST 
    0x54a: v54a(0xd) = CONST 
    0x54c: v54c = SLOAD v54a(0xd)
    0x54d: v54d(0xce9) = CONST 
    0x553: v553(0xffffffff) = CONST 
    0x558: v558(0xce9) = AND v553(0xffffffff), v54d(0xce9)
    0x559: v559_0 = CALLPRIVATE v558(0xce9), v53f_0, v54c, v546(0x55a)

    Begin block 0x55a
    prev=[0x540], succ=[0x561, 0x565]
    =================================
    0x55b: v55b = GT v559_0, v545
    0x55c: v55c = ISZERO v55b
    0x55d: v55d(0x565) = CONST 
    0x560: JUMPI v55d(0x565), v55c

    Begin block 0x561
    prev=[0x55a], succ=[]
    =================================
    0x561: v561(0x0) = CONST 
    0x564: REVERT v561(0x0), v561(0x0)

    Begin block 0x565
    prev=[0x55a], succ=[0x5d9, 0x5dd]
    =================================
    0x566: v566(0x9) = CONST 
    0x568: v568 = SLOAD v566(0x9)
    0x569: v569(0x1) = CONST 
    0x56b: v56b(0xa0) = CONST 
    0x56d: v56d(0x2) = CONST 
    0x56f: v56f(0x10000000000000000000000000000000000000000) = EXP v56d(0x2), v56b(0xa0)
    0x570: v570(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56f(0x10000000000000000000000000000000000000000), v569(0x1)
    0x571: v571 = AND v570(0xffffffffffffffffffffffffffffffffffffffff), v568
    0x572: v572(0x6c197ff5) = CONST 
    0x579: v579(0x0) = CONST 
    0x57b: v57b(0x40) = CONST 
    0x57d: v57d = MLOAD v57b(0x40)
    0x57e: v57e(0x20) = CONST 
    0x580: v580 = ADD v57e(0x20), v57d
    0x581: MSTORE v580, v579(0x0)
    0x582: v582(0x40) = CONST 
    0x584: v584 = MLOAD v582(0x40)
    0x585: v585(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x5a3: v5a3(0xffffffff) = CONST 
    0x5a9: v5a9(0x6c197ff5) = AND v572(0x6c197ff5), v5a3(0xffffffff)
    0x5aa: v5aa(0x6c197ff500000000000000000000000000000000000000000000000000000000) = MUL v5a9(0x6c197ff5), v585(0x100000000000000000000000000000000000000000000000000000000)
    0x5ac: MSTORE v584, v5aa(0x6c197ff500000000000000000000000000000000000000000000000000000000)
    0x5ad: v5ad(0x1) = CONST 
    0x5af: v5af(0xa0) = CONST 
    0x5b1: v5b1(0x2) = CONST 
    0x5b3: v5b3(0x10000000000000000000000000000000000000000) = EXP v5b1(0x2), v5af(0xa0)
    0x5b4: v5b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b3(0x10000000000000000000000000000000000000000), v5ad(0x1)
    0x5b7: v5b7 = AND v513arg1, v5b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b8: v5b8(0x4) = CONST 
    0x5bb: v5bb = ADD v584, v5b8(0x4)
    0x5bc: MSTORE v5bb, v5b7
    0x5bd: v5bd(0x24) = CONST 
    0x5c0: v5c0 = ADD v584, v5bd(0x24)
    0x5c1: MSTORE v5c0, v53f_0
    0x5c2: v5c2(0x44) = CONST 
    0x5c4: v5c4 = ADD v5c2(0x44), v584
    0x5c5: v5c5(0x20) = CONST 
    0x5c7: v5c7(0x40) = CONST 
    0x5c9: v5c9 = MLOAD v5c7(0x40)
    0x5cc: v5cc = SUB v5c4, v5c9
    0x5ce: v5ce(0x0) = CONST 
    0x5d2: v5d2 = EXTCODESIZE v571
    0x5d3: v5d3 = ISZERO v5d2
    0x5d4: v5d4 = ISZERO v5d3
    0x5d5: v5d5(0x5dd) = CONST 
    0x5d8: JUMPI v5d5(0x5dd), v5d4

    Begin block 0x5d9
    prev=[0x565], succ=[]
    =================================
    0x5d9: v5d9(0x0) = CONST 
    0x5dc: REVERT v5d9(0x0), v5d9(0x0)

    Begin block 0x5dd
    prev=[0x565], succ=[0x5ea, 0x5ee]
    =================================
    0x5de: v5de(0x2c6) = CONST 
    0x5e1: v5e1 = GAS 
    0x5e2: v5e2 = SUB v5e1, v5de(0x2c6)
    0x5e3: v5e3 = CALL v5e2, v571, v5ce(0x0), v5c9, v5cc, v5c9, v5c5(0x20)
    0x5e4: v5e4 = ISZERO v5e3
    0x5e5: v5e5 = ISZERO v5e4
    0x5e6: v5e6(0x5ee) = CONST 
    0x5e9: JUMPI v5e6(0x5ee), v5e5

    Begin block 0x5ea
    prev=[0x5dd], succ=[]
    =================================
    0x5ea: v5ea(0x0) = CONST 
    0x5ed: REVERT v5ea(0x0), v5ea(0x0)

    Begin block 0x5ee
    prev=[0x5dd], succ=[0x5ff, 0x603]
    =================================
    0x5f2: v5f2(0x40) = CONST 
    0x5f4: v5f4 = MLOAD v5f2(0x40)
    0x5f6: v5f6 = MLOAD v5f4
    0x5f9: v5f9 = ISZERO v5f6
    0x5fa: v5fa = ISZERO v5f9
    0x5fb: v5fb(0x603) = CONST 
    0x5fe: JUMPI v5fb(0x603), v5fa

    Begin block 0x5ff
    prev=[0x5ee], succ=[]
    =================================
    0x5ff: v5ff(0x0) = CONST 
    0x602: REVERT v5ff(0x0), v5ff(0x0)

    Begin block 0x603
    prev=[0x5ee], succ=[0x616]
    =================================
    0x604: v604(0xd) = CONST 
    0x606: v606 = SLOAD v604(0xd)
    0x607: v607(0x616) = CONST 
    0x60c: v60c(0xffffffff) = CONST 
    0x611: v611(0xce9) = CONST 
    0x614: v614(0xce9) = AND v611(0xce9), v60c(0xffffffff)
    0x615: v615_0 = CALLPRIVATE v614(0xce9), v53f_0, v606, v607(0x616)

    Begin block 0x616
    prev=[0x603], succ=[0x62c]
    =================================
    0x617: v617(0xd) = CONST 
    0x619: SSTORE v617(0xd), v615_0
    0x61a: v61a(0xe) = CONST 
    0x61c: v61c = SLOAD v61a(0xe)
    0x61d: v61d(0x62c) = CONST 
    0x622: v622(0xffffffff) = CONST 
    0x627: v627(0xce9) = CONST 
    0x62a: v62a(0xce9) = AND v627(0xce9), v622(0xffffffff)
    0x62b: v62b_0 = CALLPRIVATE v62a(0xce9), v513arg0, v61c, v61d(0x62c)

    Begin block 0x62c
    prev=[0x616], succ=[0x6a0]
    =================================
    0x62d: v62d(0xe) = CONST 
    0x62f: SSTORE v62d(0xe), v62b_0
    0x630: v630(0x1) = CONST 
    0x632: v632(0xa0) = CONST 
    0x634: v634(0x2) = CONST 
    0x636: v636(0x10000000000000000000000000000000000000000) = EXP v634(0x2), v632(0xa0)
    0x637: v637(0xffffffffffffffffffffffffffffffffffffffff) = SUB v636(0x10000000000000000000000000000000000000000), v630(0x1)
    0x639: v639 = AND v513arg1, v637(0xffffffffffffffffffffffffffffffffffffffff)
    0x63a: v63a(0x0) = CONST 
    0x63e: MSTORE v63a(0x0), v639
    0x63f: v63f(0xf) = CONST 
    0x641: v641(0x20) = CONST 
    0x643: MSTORE v641(0x20), v63f(0xf)
    0x644: v644(0x40) = CONST 
    0x649: v649 = SHA3 v63a(0x0), v644(0x40)
    0x64b: v64b = SLOAD v649
    0x64c: v64c(0xff) = CONST 
    0x64e: v64e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v64c(0xff)
    0x64f: v64f = AND v64e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v64b
    0x650: v650(0x1) = CONST 
    0x652: v652 = OR v650(0x1), v64f
    0x654: SSTORE v649, v652
    0x655: v655(0x9f2aa993778384d1a464178bc602fe2f113364d0faad0eb68cbff639d2932bcb) = CONST 
    0x679: v679 = MLOAD v644(0x40)
    0x67c: MSTORE v679, v513arg0
    0x67d: v67d(0x20) = CONST 
    0x67f: v67f = ADD v67d(0x20), v679
    0x680: v680(0x40) = CONST 
    0x682: v682 = MLOAD v680(0x40)
    0x685: v685 = SUB v67f, v682
    0x687: LOG2 v682, v685, v655(0x9f2aa993778384d1a464178bc602fe2f113364d0faad0eb68cbff639d2932bcb), v639
    0x689: v689(0x7) = CONST 
    0x68b: v68b = SLOAD v689(0x7)
    0x68c: v68c(0x2) = CONST 
    0x68f: v68f = DIV v513arg0, v68c(0x2)
    0x691: v691(0x6a0) = CONST 
    0x696: v696(0xffffffff) = CONST 
    0x69b: v69b(0xce9) = CONST 
    0x69e: v69e(0xce9) = AND v69b(0xce9), v696(0xffffffff)
    0x69f: v69f_0 = CALLPRIVATE v69e(0xce9), v68f, v68b, v691(0x6a0)

    Begin block 0x6a0
    prev=[0x62c], succ=[0x6b8]
    =================================
    0x6a1: v6a1(0x7) = CONST 
    0x6a3: SSTORE v6a1(0x7), v69f_0
    0x6a4: v6a4(0x8) = CONST 
    0x6a6: v6a6 = SLOAD v6a4(0x8)
    0x6a7: v6a7(0x6b8) = CONST 
    0x6ad: v6ad = SUB v513arg0, v68f
    0x6ae: v6ae(0xffffffff) = CONST 
    0x6b3: v6b3(0xce9) = CONST 
    0x6b6: v6b6(0xce9) = AND v6b3(0xce9), v6ae(0xffffffff)
    0x6b7: v6b7_0 = CALLPRIVATE v6b6(0xce9), v6ad, v6a6, v6a7(0x6b8)

    Begin block 0x6b8
    prev=[0x6a0], succ=[]
    =================================
    0x6b9: v6b9(0x8) = CONST 
    0x6bb: SSTORE v6b9(0x8), v6b7_0
    0x6c0: RETURNPRIVATE v513arg2

}

function 0x6f2(v6f2arg0, v6f2arg1) private {
    Begin block 0x6f2
    prev=[], succ=[0x70a, 0x78fd]
    =================================
    0x6f3: v6f3(0x0) = CONST 
    0x6f6: v6f6 = SLOAD v6f3(0x0)
    0x6f7: v6f7(0x1) = CONST 
    0x6f9: v6f9(0xa0) = CONST 
    0x6fb: v6fb(0x2) = CONST 
    0x6fd: v6fd(0x10000000000000000000000000000000000000000) = EXP v6fb(0x2), v6f9(0xa0)
    0x6fe: v6fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fd(0x10000000000000000000000000000000000000000), v6f7(0x1)
    0x701: v701 = AND v6fe(0xffffffffffffffffffffffffffffffffffffffff), v6f2arg0
    0x703: v703 = AND v6f6, v6fe(0xffffffffffffffffffffffffffffffffffffffff)
    0x704: v704 = EQ v703, v701
    0x706: v706(0x78fd) = CONST 
    0x709: JUMPI v706(0x78fd), v704

    Begin block 0x70a
    prev=[0x6f2], succ=[0x7aaa]
    =================================
    0x70b: v70b(0x2) = CONST 
    0x70d: v70d = SLOAD v70b(0x2)
    0x70e: v70e(0x1) = CONST 
    0x710: v710(0xa0) = CONST 
    0x712: v712(0x2) = CONST 
    0x714: v714(0x10000000000000000000000000000000000000000) = EXP v712(0x2), v710(0xa0)
    0x715: v715(0xffffffffffffffffffffffffffffffffffffffff) = SUB v714(0x10000000000000000000000000000000000000000), v70e(0x1)
    0x718: v718 = AND v715(0xffffffffffffffffffffffffffffffffffffffff), v6f2arg0
    0x71a: v71a = AND v70d, v715(0xffffffffffffffffffffffffffffffffffffffff)
    0x71b: v71b = EQ v71a, v718
    0x1b4a: v1b4a(0x7aaa) = CONST 
    0x1b6a: JUMP v1b4a(0x7aaa)

    Begin block 0x7aaa
    prev=[0x70a], succ=[]
    =================================
    0x7aaf: RETURNPRIVATE v6f2arg1, v71b

    Begin block 0x78fd
    prev=[0x6f2], succ=[]
    =================================
    0x7902: RETURNPRIVATE v6f2arg1, v704

}

function 0x86a(v86aarg0, v86aarg1) private {
    Begin block 0x86a
    prev=[], succ=[0x875]
    =================================
    0x86b: v86b(0x0) = CONST 
    0x86d: v86d(0x875) = CONST 
    0x871: v871(0x6f2) = CONST 
    0x874: v874_0 = CALLPRIVATE v871(0x6f2), v86aarg0, v86d(0x875)

    Begin block 0x875
    prev=[0x86a], succ=[0x87b, 0x7922]
    =================================
    0x877: v877(0x7922) = CONST 
    0x87a: JUMPI v877(0x7922), v874_0

    Begin block 0x87b
    prev=[0x875], succ=[]
    =================================
    0x87d: v87d(0x1) = CONST 
    0x87f: v87f(0xa0) = CONST 
    0x881: v881(0x2) = CONST 
    0x883: v883(0x10000000000000000000000000000000000000000) = EXP v881(0x2), v87f(0xa0)
    0x884: v884(0xffffffffffffffffffffffffffffffffffffffff) = SUB v883(0x10000000000000000000000000000000000000000), v87d(0x1)
    0x885: v885 = AND v884(0xffffffffffffffffffffffffffffffffffffffff), v86aarg0
    0x886: v886(0x0) = CONST 
    0x88a: MSTORE v886(0x0), v885
    0x88b: v88b(0x4) = CONST 
    0x88d: v88d(0x20) = CONST 
    0x88f: MSTORE v88d(0x20), v88b(0x4)
    0x890: v890(0x40) = CONST 
    0x893: v893 = SHA3 v886(0x0), v890(0x40)
    0x894: v894 = SLOAD v893
    0x895: v895(0xff) = CONST 
    0x897: v897 = AND v895(0xff), v894
    0x899: RETURNPRIVATE v86aarg1, v897

    Begin block 0x7922
    prev=[0x875], succ=[]
    =================================
    0x7927: RETURNPRIVATE v86aarg1, v874_0

}

function 0x89a(v89aarg0) private {
    Begin block 0x89a
    prev=[], succ=[0x7acf]
    =================================
    0x89b: v89b(0x5) = CONST 
    0x89d: v89d = SLOAD v89b(0x5)
    0x254a: v254a(0x7acf) = CONST 
    0x256a: JUMP v254a(0x7acf)

    Begin block 0x7acf
    prev=[0x89a], succ=[]
    =================================
    0x7ad1: RETURNPRIVATE v89aarg0, v89d

}

function 0x911(v911arg0, v911arg1) private {
    Begin block 0x911
    prev=[], succ=[0x928, 0x92c]
    =================================
    0x912: v912(0x2) = CONST 
    0x914: v914 = SLOAD v912(0x2)
    0x915: v915 = CALLER 
    0x916: v916(0x1) = CONST 
    0x918: v918(0xa0) = CONST 
    0x91a: v91a(0x2) = CONST 
    0x91c: v91c(0x10000000000000000000000000000000000000000) = EXP v91a(0x2), v918(0xa0)
    0x91d: v91d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91c(0x10000000000000000000000000000000000000000), v916(0x1)
    0x920: v920 = AND v91d(0xffffffffffffffffffffffffffffffffffffffff), v915
    0x922: v922 = AND v914, v91d(0xffffffffffffffffffffffffffffffffffffffff)
    0x923: v923 = EQ v922, v920
    0x924: v924(0x92c) = CONST 
    0x927: JUMPI v924(0x92c), v923

    Begin block 0x928
    prev=[0x911], succ=[]
    =================================
    0x928: v928(0x0) = CONST 
    0x92b: REVERT v928(0x0), v928(0x0)

    Begin block 0x92c
    prev=[0x911], succ=[0x938, 0x7947]
    =================================
    0x92d: v92d(0x0) = CONST 
    0x92f: v92f(0x8) = CONST 
    0x931: v931 = SLOAD v92f(0x8)
    0x932: v932 = GT v931, v92d(0x0)
    0x933: v933 = ISZERO v932
    0x934: v934(0x7947) = CONST 
    0x937: JUMPI v934(0x7947), v933

    Begin block 0x938
    prev=[0x92c], succ=[0x968, 0x7969]
    =================================
    0x939: v939(0x1) = CONST 
    0x93b: v93b(0xa0) = CONST 
    0x93d: v93d(0x2) = CONST 
    0x93f: v93f(0x10000000000000000000000000000000000000000) = EXP v93d(0x2), v93b(0xa0)
    0x940: v940(0xffffffffffffffffffffffffffffffffffffffff) = SUB v93f(0x10000000000000000000000000000000000000000), v939(0x1)
    0x941: v941 = AND v940(0xffffffffffffffffffffffffffffffffffffffff), v911arg0
    0x942: v942(0x8fc) = CONST 
    0x945: v945(0x8) = CONST 
    0x947: v947 = SLOAD v945(0x8)
    0x94a: v94a = ISZERO v947
    0x94b: v94b = MUL v94a, v942(0x8fc)
    0x94d: v94d(0x40) = CONST 
    0x94f: v94f = MLOAD v94d(0x40)
    0x950: v950(0x0) = CONST 
    0x952: v952(0x40) = CONST 
    0x954: v954 = MLOAD v952(0x40)
    0x957: v957 = SUB v94f, v954
    0x95c: v95c = CALL v94b, v941, v947, v954, v957, v954, v950(0x0)
    0x962: v962 = ISZERO v95c
    0x963: v963 = ISZERO v962
    0x964: v964(0x7969) = CONST 
    0x967: JUMPI v964(0x7969), v963

    Begin block 0x968
    prev=[0x938], succ=[]
    =================================
    0x968: v968(0x0) = CONST 
    0x96b: REVERT v968(0x0), v968(0x0)

    Begin block 0x7969
    prev=[0x938], succ=[]
    =================================
    0x796b: RETURNPRIVATE v911arg1

    Begin block 0x7947
    prev=[0x92c], succ=[]
    =================================
    0x7949: RETURNPRIVATE v911arg1

}

function 0x97e(v97earg0, v97earg1) private {
    Begin block 0x97e
    prev=[], succ=[0x798b]
    =================================
    0x97f: v97f(0x0) = CONST 
    0x981: v981(0x798b) = CONST 
    0x984: v984(0xb) = CONST 
    0x986: v986 = SLOAD v984(0xb)
    0x988: v988(0xcff) = CONST 
    0x98e: v98e(0xffffffff) = CONST 
    0x993: v993(0xcff) = AND v98e(0xffffffff), v988(0xcff)
    0x994: v994_0 = CALLPRIVATE v993(0xcff), v986, v97earg0, v981(0x798b)

    Begin block 0x798b
    prev=[0x97e], succ=[]
    =================================
    0x7990: RETURNPRIVATE v97earg1, v994_0

}

function 0xc7f(vc7farg0, vc7farg1) private {
    Begin block 0xc7f
    prev=[], succ=[0xc96, 0xc9a]
    =================================
    0xc80: vc80(0x0) = CONST 
    0xc82: vc82 = SLOAD vc80(0x0)
    0xc83: vc83 = CALLER 
    0xc84: vc84(0x1) = CONST 
    0xc86: vc86(0xa0) = CONST 
    0xc88: vc88(0x2) = CONST 
    0xc8a: vc8a(0x10000000000000000000000000000000000000000) = EXP vc88(0x2), vc86(0xa0)
    0xc8b: vc8b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc8a(0x10000000000000000000000000000000000000000), vc84(0x1)
    0xc8e: vc8e = AND vc8b(0xffffffffffffffffffffffffffffffffffffffff), vc83
    0xc90: vc90 = AND vc82, vc8b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc91: vc91 = EQ vc90, vc8e
    0xc92: vc92(0xc9a) = CONST 
    0xc95: JUMPI vc92(0xc9a), vc91

    Begin block 0xc96
    prev=[0xc7f], succ=[]
    =================================
    0xc96: vc96(0x0) = CONST 
    0xc99: REVERT vc96(0x0), vc96(0x0)

    Begin block 0xc9a
    prev=[0xc7f], succ=[0xca6, 0x79b0]
    =================================
    0xc9b: vc9b(0x0) = CONST 
    0xc9d: vc9d(0x7) = CONST 
    0xc9f: vc9f = SLOAD vc9d(0x7)
    0xca0: vca0 = GT vc9f, vc9b(0x0)
    0xca1: vca1 = ISZERO vca0
    0xca2: vca2(0x79b0) = CONST 
    0xca5: JUMPI vca2(0x79b0), vca1

    Begin block 0xca6
    prev=[0xc9a], succ=[0xcd6, 0x79d2]
    =================================
    0xca7: vca7(0x1) = CONST 
    0xca9: vca9(0xa0) = CONST 
    0xcab: vcab(0x2) = CONST 
    0xcad: vcad(0x10000000000000000000000000000000000000000) = EXP vcab(0x2), vca9(0xa0)
    0xcae: vcae(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcad(0x10000000000000000000000000000000000000000), vca7(0x1)
    0xcaf: vcaf = AND vcae(0xffffffffffffffffffffffffffffffffffffffff), vc7farg0
    0xcb0: vcb0(0x8fc) = CONST 
    0xcb3: vcb3(0x7) = CONST 
    0xcb5: vcb5 = SLOAD vcb3(0x7)
    0xcb8: vcb8 = ISZERO vcb5
    0xcb9: vcb9 = MUL vcb8, vcb0(0x8fc)
    0xcbb: vcbb(0x40) = CONST 
    0xcbd: vcbd = MLOAD vcbb(0x40)
    0xcbe: vcbe(0x0) = CONST 
    0xcc0: vcc0(0x40) = CONST 
    0xcc2: vcc2 = MLOAD vcc0(0x40)
    0xcc5: vcc5 = SUB vcbd, vcc2
    0xcca: vcca = CALL vcb9, vcaf, vcb5, vcc2, vcc5, vcc2, vcbe(0x0)
    0xcd0: vcd0 = ISZERO vcca
    0xcd1: vcd1 = ISZERO vcd0
    0xcd2: vcd2(0x79d2) = CONST 
    0xcd5: JUMPI vcd2(0x79d2), vcd1

    Begin block 0xcd6
    prev=[0xca6], succ=[]
    =================================
    0xcd6: vcd6(0x0) = CONST 
    0xcd9: REVERT vcd6(0x0), vcd6(0x0)

    Begin block 0x79d2
    prev=[0xca6], succ=[]
    =================================
    0x79d4: RETURNPRIVATE vc7farg1

    Begin block 0x79b0
    prev=[0xc9a], succ=[]
    =================================
    0x79b2: RETURNPRIVATE vc7farg1

}

function 0xce9(vce9arg0, vce9arg1, vce9arg2) private {
    Begin block 0xce9
    prev=[], succ=[0xcf7, 0x79f4]
    =================================
    0xcea: vcea(0x0) = CONST 
    0xcee: vcee = ADD vce9arg0, vce9arg1
    0xcf1: vcf1 = LT vcee, vce9arg1
    0xcf2: vcf2 = ISZERO vcf1
    0xcf3: vcf3(0x79f4) = CONST 
    0xcf6: JUMPI vcf3(0x79f4), vcf2

    Begin block 0xcf7
    prev=[0xce9], succ=[]
    =================================
    0xcf7: THROW 

    Begin block 0x79f4
    prev=[0xce9], succ=[]
    =================================
    0x79fa: RETURNPRIVATE vce9arg2, vcee

}

function 0xcff(vcffarg0, vcffarg1, vcffarg2) private {
    Begin block 0xcff
    prev=[], succ=[0xd0c, 0xd1b]
    =================================
    0xd00: vd00(0x0) = CONST 
    0xd04: vd04 = MUL vcffarg0, vcffarg1
    0xd06: vd06 = ISZERO vcffarg1
    0xd08: vd08(0xd1b) = CONST 
    0xd0b: JUMPI vd08(0xd1b), vd06

    Begin block 0xd0c
    prev=[0xcff], succ=[0xd17, 0xd18]
    =================================
    0xd11: vd11 = ISZERO vcffarg1
    0xd12: vd12 = ISZERO vd11
    0xd13: vd13(0xd18) = CONST 
    0xd16: JUMPI vd13(0xd18), vd12

    Begin block 0xd17
    prev=[0xd0c], succ=[]
    =================================
    0xd17: THROW 

    Begin block 0xd18
    prev=[0xd0c], succ=[0xd1b]
    =================================
    0xd19: vd19 = DIV vd04, vcffarg1
    0xd1a: vd1a = EQ vd19, vcffarg0
    0x2f4a: v2f4a(0xd1b) = CONST 
    0x2f6a: JUMP v2f4a(0xd1b)

    Begin block 0xd1b
    prev=[0xcff, 0xd18], succ=[0xd22, 0x7a1a]
    =================================
    0xd1b_0x0: vd1b_0 = PHI vd06, vd1a
    0xd1c: vd1c = ISZERO vd1b_0
    0xd1d: vd1d = ISZERO vd1c
    0xd1e: vd1e(0x7a1a) = CONST 
    0xd21: JUMPI vd1e(0x7a1a), vd1d

    Begin block 0xd22
    prev=[0xd1b], succ=[]
    =================================
    0xd22: THROW 

    Begin block 0x7a1a
    prev=[0xd1b], succ=[]
    =================================
    0x7a20: RETURNPRIVATE vcffarg2, vd04

}

function 0xd23(vd23arg0, vd23arg1, vd23arg2) private {
    Begin block 0xd23
    prev=[], succ=[0xd31, 0x7a40]
    =================================
    0xd25: vd25 = SLOAD vd23arg1
    0xd28: SSTORE vd23arg1, vd23arg0
    0xd2b: vd2b = ISZERO vd25
    0xd2c: vd2c = GT vd2b, vd23arg0
    0xd2d: vd2d(0x7a40) = CONST 
    0xd30: JUMPI vd2d(0x7a40), vd2c

    Begin block 0xd31
    prev=[0xd23], succ=[0x7a64]
    =================================
    0xd31: vd31(0x0) = CONST 
    0xd35: MSTORE vd31(0x0), vd23arg1
    0xd36: vd36(0x20) = CONST 
    0xd39: vd39 = SHA3 vd31(0x0), vd36(0x20)
    0xd3a: vd3a(0x7a64) = CONST 
    0xd3f: vd3f = ADD vd39, vd25
    0xd42: vd42 = ADD vd23arg0, vd39
    0xd43: vd43(0xd4c) = CONST 
    0xd46: vd46_0 = CALLPRIVATE vd43(0xd4c), vd42, vd3f, vd3a(0x7a64)

    Begin block 0x7a64
    prev=[0xd31], succ=[]
    =================================
    0x7a68: RETURNPRIVATE vd23arg2

    Begin block 0x7a40
    prev=[0xd23], succ=[]
    =================================
    0x7a44: RETURNPRIVATE vd23arg2

}

function 0xd4c(vd4carg0, vd4carg1, vd4carg2) private {
    Begin block 0xd4c
    prev=[], succ=[0x7a88]
    =================================
    0xd4d: vd4d(0x7a88) = CONST 
    0x394a: v394a(0xd52) = CONST 
    0x396a: v396a_0 = CALLPRIVATE v394a(0xd52), vd4carg0, vd4carg1, vd4d(0x7a88)

    Begin block 0x7a88
    prev=[0xd4c], succ=[]
    =================================
    0x7a8a: RETURNPRIVATE vd4carg2, v396a_0

}

function 0xd52(vd52arg0, vd52arg1, vd52arg2) private {
    Begin block 0xd52
    prev=[0xd5b], succ=[0xd5b, 0xd66]
    =================================
    0xd52_0x0: vd52_0 = PHI vd61, vd52arg0
    0xd55: vd55 = GT vd52arg1, vd52_0
    0xd56: vd56 = ISZERO vd55
    0xd57: vd57(0xd66) = CONST 
    0xd5a: JUMPI vd57(0xd66), vd56

    Begin block 0xd5b
    prev=[0xd52], succ=[0xd52]
    =================================
    0xd5b: vd5b(0x0) = CONST 
    0xd5b_0x0: vd5b_0 = PHI vd61, vd52arg0
    0xd5e: SSTORE vd5b_0, vd5b(0x0)
    0xd5f: vd5f(0x1) = CONST 
    0xd61: vd61 = ADD vd5f(0x1), vd5b_0
    0xd62: vd62(0xd52) = CONST 
    0xd65: JUMP vd62(0xd52)

    Begin block 0xd52
    prev=[0xd5b], succ=[0xd5b, 0xd66]
    =================================
    0xd52_0x0: vd52_0 = PHI vd61, vd52arg0
    0xd55: vd55 = GT vd52arg1, vd52_0
    0xd56: vd56 = ISZERO vd55
    0xd57: vd57(0xd66) = CONST 
    0xd5a: JUMPI vd57(0xd66), vd56

    Begin block 0xd66
    prev=[0xd52], succ=[]
    =================================
    0xd69: RETURNPRIVATE vd52arg2, vd52arg1

}

