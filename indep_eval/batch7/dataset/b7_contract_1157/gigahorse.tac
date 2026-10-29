// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1157
// Public functions (29):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   bank()  [0x76cdb03b]
//   byTokens()  [0xdec32ae8]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   disown()  [0x1e9bf0da]
//   fallback()  [0x00000000]
//   firstEntranceToSaleStateUNIX()  [0xbe140381]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   initContract()  [0x8203f5fe]
//   name()  [0x6fdde03]
//   pendingWithdrawals(address)  [0xf3f43703]
//   priceSetter()  [0x2c09bef7]
//   setAndFixTokenPriceInWei(uint256)  [0xf6f5f98]
//   setBank(address)  [0x90d23b9]
//   setPriceSetter(address)  [0x63791e3c]
//   setState(string)  [0x68794b87]
//   state()  [0xc19d93fb]
//   symbol()  [0x95d89b41]
//   tokenPriceInWei()  [0x2f8de810]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAllAndCall(address,bytes)  [0xd87692d9]
//   transferAndCall(address,uint256,bytes)  [0x4000aea0]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unfixTokenPriceInWei()  [0xf5751524]
//   withdraw()  [0x3ccfd60b]
// Storage (17 entries):
//   slot 0x0, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x0_0_0]
//   slot 0x0, bytes 1-31, width 31 bytes   [stor0x0_1_31]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: string   [from StorageOffset_Type]
//   slot 0xa, type: string   [from StorageOffset_Type]
//   slot 0xb, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xb_0_0]
//   slot 0xb, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0xb_1_1]
//   slot 0xc, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0xd, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xe, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (13):
//   approve(address,uint256) guarded by 0xc
//   approve(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   decreaseApproval(address,uint256) guarded by 0xc
//   decreaseApproval(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   disown() guarded by stor0x3_0_19 [owner/access-guarded]
//   increaseApproval(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   initContract() guarded by stor0x3_0_19 [owner/access-guarded]
//   setAndFixTokenPriceInWei(uint256) guarded by 0xc
//   setAndFixTokenPriceInWei(uint256) guarded by 0xd
//   setAndFixTokenPriceInWei(uint256) guarded by 0xe
//   setAndFixTokenPriceInWei(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   setAndFixTokenPriceInWei(uint256) guarded by stor0x4_0_19 [owner/access-guarded]
//   setBank(address) guarded by 0xc
//   setBank(address) guarded by 0xd
//   setBank(address) guarded by 0xe
//   setBank(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   setPriceSetter(address) guarded by 0xc
//   setPriceSetter(address) guarded by 0xd
//   setPriceSetter(address) guarded by 0xe
//   setPriceSetter(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   setState(string) guarded by 0xc
//   setState(string) guarded by 0xd
//   setState(string) guarded by 0xe
//   setState(string) guarded by stor0x3_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   unfixTokenPriceInWei() guarded by 0xc
//   unfixTokenPriceInWei() guarded by 0xd
//   unfixTokenPriceInWei() guarded by 0xe
//   unfixTokenPriceInWei() guarded by stor0x3_0_19 [owner/access-guarded]
//   unfixTokenPriceInWei() guarded by stor0x4_0_19 [owner/access-guarded]
//   withdraw() guarded by 0xe
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x167746]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x155546: v155546(0x167746) = CONST 
    0x155566: JUMPI v155546(0x167746), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x168146]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x155f46: v155f46(0x168146) = CONST 
    0x155f66: JUMPI v155f46(0x168146), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x168b46]
    =================================
    0x41: v41(0x90d23b9) = CONST 
    0x46: v46 = EQ v41(0x90d23b9), v34
    0x156946: v156946(0x168b46) = CONST 
    0x156966: JUMPI v156946(0x168b46), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x169546]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x157346: v157346(0x169546) = CONST 
    0x157366: JUMPI v157346(0x169546), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x169f46]
    =================================
    0x57: v57(0xf6f5f98) = CONST 
    0x5c: v5c = EQ v57(0xf6f5f98), v34
    0x157d46: v157d46(0x169f46) = CONST 
    0x157d66: JUMPI v157d46(0x169f46), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x16a946]
    =================================
    0x62: v62(0x18160ddd) = CONST 
    0x67: v67 = EQ v62(0x18160ddd), v34
    0x158746: v158746(0x16a946) = CONST 
    0x158766: JUMPI v158746(0x16a946), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x16b346]
    =================================
    0x6d: v6d(0x1e9bf0da) = CONST 
    0x72: v72 = EQ v6d(0x1e9bf0da), v34
    0x159146: v159146(0x16b346) = CONST 
    0x159166: JUMPI v159146(0x16b346), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x16bd46]
    =================================
    0x78: v78(0x23b872dd) = CONST 
    0x7d: v7d = EQ v78(0x23b872dd), v34
    0x159b46: v159b46(0x16bd46) = CONST 
    0x159b66: JUMPI v159b46(0x16bd46), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x16c746]
    =================================
    0x83: v83(0x2c09bef7) = CONST 
    0x88: v88 = EQ v83(0x2c09bef7), v34
    0x15a546: v15a546(0x16c746) = CONST 
    0x15a566: JUMPI v15a546(0x16c746), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x16d146]
    =================================
    0x8e: v8e(0x2f8de810) = CONST 
    0x93: v93 = EQ v8e(0x2f8de810), v34
    0x15af46: v15af46(0x16d146) = CONST 
    0x15af66: JUMPI v15af46(0x16d146), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x16db46]
    =================================
    0x99: v99(0x313ce567) = CONST 
    0x9e: v9e = EQ v99(0x313ce567), v34
    0x15b946: v15b946(0x16db46) = CONST 
    0x15b966: JUMPI v15b946(0x16db46), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x16e546]
    =================================
    0xa4: va4(0x3ccfd60b) = CONST 
    0xa9: va9 = EQ va4(0x3ccfd60b), v34
    0x15c346: v15c346(0x16e546) = CONST 
    0x15c366: JUMPI v15c346(0x16e546), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x16ef46]
    =================================
    0xaf: vaf(0x4000aea0) = CONST 
    0xb4: vb4 = EQ vaf(0x4000aea0), v34
    0x15cd46: v15cd46(0x16ef46) = CONST 
    0x15cd66: JUMPI v15cd46(0x16ef46), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x16f946]
    =================================
    0xba: vba(0x63791e3c) = CONST 
    0xbf: vbf = EQ vba(0x63791e3c), v34
    0x15d746: v15d746(0x16f946) = CONST 
    0x15d766: JUMPI v15d746(0x16f946), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x170346]
    =================================
    0xc5: vc5(0x66188463) = CONST 
    0xca: vca = EQ vc5(0x66188463), v34
    0x15e146: v15e146(0x170346) = CONST 
    0x15e166: JUMPI v15e146(0x170346), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x170d46]
    =================================
    0xd0: vd0(0x68794b87) = CONST 
    0xd5: vd5 = EQ vd0(0x68794b87), v34
    0x15eb46: v15eb46(0x170d46) = CONST 
    0x15eb66: JUMPI v15eb46(0x170d46), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x171746]
    =================================
    0xdb: vdb(0x70a08231) = CONST 
    0xe0: ve0 = EQ vdb(0x70a08231), v34
    0x15f546: v15f546(0x171746) = CONST 
    0x15f566: JUMPI v15f546(0x171746), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x172146]
    =================================
    0xe6: ve6(0x76cdb03b) = CONST 
    0xeb: veb = EQ ve6(0x76cdb03b), v34
    0x15ff46: v15ff46(0x172146) = CONST 
    0x15ff66: JUMPI v15ff46(0x172146), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x172b46]
    =================================
    0xf1: vf1(0x8203f5fe) = CONST 
    0xf6: vf6 = EQ vf1(0x8203f5fe), v34
    0x160946: v160946(0x172b46) = CONST 
    0x160966: JUMPI v160946(0x172b46), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x173546]
    =================================
    0xfc: vfc(0x95d89b41) = CONST 
    0x101: v101 = EQ vfc(0x95d89b41), v34
    0x161346: v161346(0x173546) = CONST 
    0x161366: JUMPI v161346(0x173546), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x173f46]
    =================================
    0x107: v107(0xa9059cbb) = CONST 
    0x10c: v10c = EQ v107(0xa9059cbb), v34
    0x161d46: v161d46(0x173f46) = CONST 
    0x161d66: JUMPI v161d46(0x173f46), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x174946]
    =================================
    0x112: v112(0xbe140381) = CONST 
    0x117: v117 = EQ v112(0xbe140381), v34
    0x162746: v162746(0x174946) = CONST 
    0x162766: JUMPI v162746(0x174946), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x175346]
    =================================
    0x11d: v11d(0xc19d93fb) = CONST 
    0x122: v122 = EQ v11d(0xc19d93fb), v34
    0x163146: v163146(0x175346) = CONST 
    0x163166: JUMPI v163146(0x175346), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x175d46]
    =================================
    0x128: v128(0xd73dd623) = CONST 
    0x12d: v12d = EQ v128(0xd73dd623), v34
    0x163b46: v163b46(0x175d46) = CONST 
    0x163b66: JUMPI v163b46(0x175d46), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x176746]
    =================================
    0x133: v133(0xd87692d9) = CONST 
    0x138: v138 = EQ v133(0xd87692d9), v34
    0x164546: v164546(0x176746) = CONST 
    0x164566: JUMPI v164546(0x176746), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x177146]
    =================================
    0x13e: v13e(0xdd62ed3e) = CONST 
    0x143: v143 = EQ v13e(0xdd62ed3e), v34
    0x164f46: v164f46(0x177146) = CONST 
    0x164f66: JUMPI v164f46(0x177146), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x177b46]
    =================================
    0x149: v149(0xdec32ae8) = CONST 
    0x14e: v14e = EQ v149(0xdec32ae8), v34
    0x165946: v165946(0x177b46) = CONST 
    0x165966: JUMPI v165946(0x177b46), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x178546]
    =================================
    0x154: v154(0xf3f43703) = CONST 
    0x159: v159 = EQ v154(0xf3f43703), v34
    0x166346: v166346(0x178546) = CONST 
    0x166366: JUMPI v166346(0x178546), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x167746, 0x178f46]
    =================================
    0x15f: v15f(0xf5751524) = CONST 
    0x164: v164 = EQ v15f(0xf5751524), v34
    0x166d46: v166d46(0x178f46) = CONST 
    0x166d66: JUMPI v166d46(0x178f46), v164

    Begin block 0x167746
    prev=[0x0, 0x15e], succ=[]
    =================================
    0x167766: v167766(0x169) = CONST 
    0x167786: CALLPRIVATE v167766(0x169)

    Begin block 0x178f46
    prev=[0x15e], succ=[]
    =================================
    0x178f66: v178f66(0x564) = CONST 
    0x178f86: CALLPRIVATE v178f66(0x564)

    Begin block 0x178546
    prev=[0x153], succ=[]
    =================================
    0x178566: v178566(0x545) = CONST 
    0x178586: CALLPRIVATE v178566(0x545)

    Begin block 0x177b46
    prev=[0x148], succ=[]
    =================================
    0x177b66: v177b66(0x53d) = CONST 
    0x177b86: CALLPRIVATE v177b66(0x53d)

    Begin block 0x177146
    prev=[0x13d], succ=[]
    =================================
    0x177166: v177166(0x518) = CONST 
    0x177186: CALLPRIVATE v177166(0x518)

    Begin block 0x176746
    prev=[0x132], succ=[]
    =================================
    0x176766: v176766(0x4ed) = CONST 
    0x176786: CALLPRIVATE v176766(0x4ed)

    Begin block 0x175d46
    prev=[0x127], succ=[]
    =================================
    0x175d66: v175d66(0x4cb) = CONST 
    0x175d86: CALLPRIVATE v175d66(0x4cb)

    Begin block 0x175346
    prev=[0x11c], succ=[]
    =================================
    0x175366: v175366(0x4b8) = CONST 
    0x175386: CALLPRIVATE v175366(0x4b8)

    Begin block 0x174946
    prev=[0x111], succ=[]
    =================================
    0x174966: v174966(0x4a5) = CONST 
    0x174986: CALLPRIVATE v174966(0x4a5)

    Begin block 0x173f46
    prev=[0x106], succ=[]
    =================================
    0x173f66: v173f66(0x483) = CONST 
    0x173f86: CALLPRIVATE v173f66(0x483)

    Begin block 0x173546
    prev=[0xfb], succ=[]
    =================================
    0x173566: v173566(0x470) = CONST 
    0x173586: CALLPRIVATE v173566(0x470)

    Begin block 0x172b46
    prev=[0xf0], succ=[]
    =================================
    0x172b66: v172b66(0x45d) = CONST 
    0x172b86: CALLPRIVATE v172b66(0x45d)

    Begin block 0x172146
    prev=[0xe5], succ=[]
    =================================
    0x172166: v172166(0x44a) = CONST 
    0x172186: CALLPRIVATE v172166(0x44a)

    Begin block 0x171746
    prev=[0xda], succ=[]
    =================================
    0x171766: v171766(0x42b) = CONST 
    0x171786: CALLPRIVATE v171766(0x42b)

    Begin block 0x170d46
    prev=[0xcf], succ=[]
    =================================
    0x170d66: v170d66(0x40d) = CONST 
    0x170d86: CALLPRIVATE v170d66(0x40d)

    Begin block 0x170346
    prev=[0xc4], succ=[]
    =================================
    0x170366: v170366(0x3eb) = CONST 
    0x170386: CALLPRIVATE v170366(0x3eb)

    Begin block 0x16f946
    prev=[0xb9], succ=[]
    =================================
    0x16f966: v16f966(0x3cc) = CONST 
    0x16f986: CALLPRIVATE v16f966(0x3cc)

    Begin block 0x16ef46
    prev=[0xae], succ=[]
    =================================
    0x16ef66: v16ef66(0x367) = CONST 
    0x16ef86: CALLPRIVATE v16ef66(0x367)

    Begin block 0x16e546
    prev=[0xa3], succ=[]
    =================================
    0x16e566: v16e566(0x354) = CONST 
    0x16e586: CALLPRIVATE v16e566(0x354)

    Begin block 0x16db46
    prev=[0x98], succ=[]
    =================================
    0x16db66: v16db66(0x32b) = CONST 
    0x16db86: CALLPRIVATE v16db66(0x32b)

    Begin block 0x16d146
    prev=[0x8d], succ=[]
    =================================
    0x16d166: v16d166(0x318) = CONST 
    0x16d186: CALLPRIVATE v16d166(0x318)

    Begin block 0x16c746
    prev=[0x82], succ=[]
    =================================
    0x16c766: v16c766(0x2e9) = CONST 
    0x16c786: CALLPRIVATE v16c766(0x2e9)

    Begin block 0x16bd46
    prev=[0x77], succ=[]
    =================================
    0x16bd66: v16bd66(0x2c1) = CONST 
    0x16bd86: CALLPRIVATE v16bd66(0x2c1)

    Begin block 0x16b346
    prev=[0x6c], succ=[]
    =================================
    0x16b366: v16b366(0x2ae) = CONST 
    0x16b386: CALLPRIVATE v16b366(0x2ae)

    Begin block 0x16a946
    prev=[0x61], succ=[]
    =================================
    0x16a966: v16a966(0x289) = CONST 
    0x16a986: CALLPRIVATE v16a966(0x289)

    Begin block 0x169f46
    prev=[0x56], succ=[]
    =================================
    0x169f66: v169f66(0x273) = CONST 
    0x169f86: CALLPRIVATE v169f66(0x273)

    Begin block 0x169546
    prev=[0x4b], succ=[]
    =================================
    0x169566: v169566(0x23d) = CONST 
    0x169586: CALLPRIVATE v169566(0x23d)

    Begin block 0x168b46
    prev=[0x40], succ=[]
    =================================
    0x168b66: v168b66(0x21c) = CONST 
    0x168b86: CALLPRIVATE v168b66(0x21c)

    Begin block 0x168146
    prev=[0xd], succ=[]
    =================================
    0x168166: v168166(0x192) = CONST 
    0x168186: CALLPRIVATE v168166(0x192)

}

function fallback()() public {
    Begin block 0x169
    prev=[], succ=[0x17c, 0x17d]
    =================================
    0x16a: v16a(0x1) = CONST 
    0x16d: v16d(0x0) = CONST 
    0x16f: v16f = SLOAD v16d(0x0)
    0x170: v170(0xff) = CONST 
    0x172: v172 = AND v170(0xff), v16f
    0x173: v173(0x2) = CONST 
    0x176: v176 = GT v172, v173(0x2)
    0x177: v177 = ISZERO v176
    0x178: v178(0x17d) = CONST 
    0x17b: JUMPI v178(0x17d), v177

    Begin block 0x17c
    prev=[0x169], succ=[]
    =================================
    0x17c: THROW 

    Begin block 0x17d
    prev=[0x169], succ=[0x183, 0x187]
    =================================
    0x17e: v17e = EQ v172, v16a(0x1)
    0x17f: v17f(0x187) = CONST 
    0x182: JUMPI v17f(0x187), v17e

    Begin block 0x183
    prev=[0x17d], succ=[]
    =================================
    0x183: v183(0x0) = CONST 
    0x186: REVERT v183(0x0), v183(0x0)

    Begin block 0x187
    prev=[0x17d], succ=[0x18f]
    =================================
    0x188: v188(0x18f) = CONST 
    0x18b: v18b(0x577) = CONST 
    0x18e: CALLPRIVATE v18b(0x577), v188(0x18f)

    Begin block 0x18f
    prev=[0x187], succ=[]
    =================================
    0x191: STOP 

}

function 0x172a(v172aarg0) private {
    Begin block 0x172a
    prev=[], succ=[0x1732]
    =================================
    0x172b: v172b(0x1732) = CONST 
    0x172e: v172e(0x1f45) = CONST 
    0x1731: v1731_0 = CALLPRIVATE v172e(0x1f45), v172b(0x1732)

    Begin block 0x1732
    prev=[0x172a], succ=[0x1782, 0x5ba21]
    =================================
    0x1733: v1733(0xa) = CONST 
    0x1736: v1736 = SLOAD v1733(0xa)
    0x1737: v1737(0x1) = CONST 
    0x173a: v173a(0x1) = CONST 
    0x173c: v173c = AND v173a(0x1), v1736
    0x173d: v173d = ISZERO v173c
    0x173e: v173e(0x100) = CONST 
    0x1741: v1741 = MUL v173e(0x100), v173d
    0x1742: v1742 = SUB v1741, v1737(0x1)
    0x1743: v1743 = AND v1742, v1736
    0x1744: v1744(0x2) = CONST 
    0x1747: v1747 = DIV v1743, v1744(0x2)
    0x1749: v1749(0x1f) = CONST 
    0x174b: v174b = ADD v1749(0x1f), v1747
    0x174c: v174c(0x20) = CONST 
    0x1750: v1750 = DIV v174b, v174c(0x20)
    0x1751: v1751 = MUL v1750, v174c(0x20)
    0x1752: v1752(0x20) = CONST 
    0x1754: v1754 = ADD v1752(0x20), v1751
    0x1755: v1755(0x40) = CONST 
    0x1757: v1757 = MLOAD v1755(0x40)
    0x175a: v175a = ADD v1757, v1754
    0x175b: v175b(0x40) = CONST 
    0x175d: MSTORE v175b(0x40), v175a
    0x1764: MSTORE v1757, v1747
    0x1765: v1765(0x20) = CONST 
    0x1767: v1767 = ADD v1765(0x20), v1757
    0x176a: v176a = SLOAD v1733(0xa)
    0x176b: v176b(0x1) = CONST 
    0x176e: v176e(0x1) = CONST 
    0x1770: v1770 = AND v176e(0x1), v176a
    0x1771: v1771 = ISZERO v1770
    0x1772: v1772(0x100) = CONST 
    0x1775: v1775 = MUL v1772(0x100), v1771
    0x1776: v1776 = SUB v1775, v176b(0x1)
    0x1777: v1777 = AND v1776, v176a
    0x1778: v1778(0x2) = CONST 
    0x177b: v177b = DIV v1777, v1778(0x2)
    0x177d: v177d = ISZERO v177b
    0x177e: v177e(0x5ba21) = CONST 
    0x1781: JUMPI v177e(0x5ba21), v177d

    Begin block 0x1782
    prev=[0x1732], succ=[0x178a, 0x8c60x172a]
    =================================
    0x1783: v1783(0x1f) = CONST 
    0x1785: v1785 = LT v1783(0x1f), v177b
    0x1786: v1786(0x8c6) = CONST 
    0x1789: JUMPI v1786(0x8c6), v1785

    Begin block 0x178a
    prev=[0x1782], succ=[0x622b0]
    =================================
    0x178a: v178a(0x100) = CONST 
    0x178f: v178f = SLOAD v1733(0xa)
    0x1790: v1790 = DIV v178f, v178a(0x100)
    0x1791: v1791 = MUL v1790, v178a(0x100)
    0x1793: MSTORE v1767, v1791
    0x1795: v1795(0x20) = CONST 
    0x1797: v1797 = ADD v1795(0x20), v1767
    0x1799: v1799(0x622b0) = CONST 
    0x179c: JUMP v1799(0x622b0)

    Begin block 0x622b0
    prev=[0x178a], succ=[0xaa9bd]
    =================================
    0x68aff: v68aff(0xaa9bd) = CONST 
    0x68b1f: JUMP v68aff(0xaa9bd)

    Begin block 0xaa9bd
    prev=[0x622b0], succ=[]
    =================================
    0xaa9bf: RETURNPRIVATE v172aarg0, v1757

    Begin block 0x8c60x172a
    prev=[0x1782], succ=[0x8d40x172a]
    =================================
    0x8c80x172a: v172a8c8 = ADD v1767, v177b
    0x8cb0x172a: v172a8cb(0x0) = CONST 
    0x8cd0x172a: MSTORE v172a8cb(0x0), v1733(0xa)
    0x8ce0x172a: v172a8ce(0x20) = CONST 
    0x8d00x172a: v172a8d0(0x0) = CONST 
    0x8d20x172a: v172a8d2 = SHA3 v172a8d0(0x0), v172a8ce(0x20)
    0x5d400x172a: v172a5d40(0x8d4) = CONST 
    0x5d600x172a: JUMP v172a5d40(0x8d4)

    Begin block 0x8d40x172a
    prev=[0x8c60x172a, 0x8d40x172a], succ=[0x8d40x172a, 0x8e80x172a]
    =================================
    0x8d40x172a_0x0: v8d4172a_0 = PHI v1767, v172a8e0
    0x8d40x172a_0x1: v8d4172a_1 = PHI v172a8dc, v172a8d2
    0x8d60x172a: v172a8d6 = SLOAD v8d4172a_1
    0x8d80x172a: MSTORE v8d4172a_0, v172a8d6
    0x8da0x172a: v172a8da(0x1) = CONST 
    0x8dc0x172a: v172a8dc = ADD v172a8da(0x1), v8d4172a_1
    0x8de0x172a: v172a8de(0x20) = CONST 
    0x8e00x172a: v172a8e0 = ADD v172a8de(0x20), v8d4172a_0
    0x8e30x172a: v172a8e3 = GT v172a8c8, v172a8e0
    0x8e40x172a: v172a8e4(0x8d4) = CONST 
    0x8e70x172a: JUMPI v172a8e4(0x8d4), v172a8e3

    Begin block 0x8e80x172a
    prev=[0x8d40x172a], succ=[0xa40c30x172a]
    =================================
    0x8ea0x172a: v172a8ea = SUB v172a8e0, v172a8c8
    0x8eb0x172a: v172a8eb(0x1f) = CONST 
    0x8ed0x172a: v172a8ed = AND v172a8eb(0x1f), v172a8ea
    0x8ef0x172a: v172a8ef = ADD v172a8c8, v172a8ed
    0x67400x172a: v172a6740(0xa40c3) = CONST 
    0x67600x172a: JUMP v172a6740(0xa40c3)

    Begin block 0xa40c30x172a
    prev=[0x8e80x172a], succ=[0xaaa6b0x172a]
    =================================
    0xaa9120x172a: v172aaa912(0xaaa6b) = CONST 
    0xaa9320x172a: JUMP v172aaa912(0xaaa6b)

    Begin block 0xaaa6b0x172a
    prev=[0xa40c30x172a], succ=[]
    =================================
    0xaaa6d0x172a: RETURNPRIVATE v172aarg0, v1757

    Begin block 0x5ba21
    prev=[0x1732], succ=[0xaa9df]
    =================================
    0x62270: v62270(0xaa9df) = CONST 
    0x62290: JUMP v62270(0xaa9df)

    Begin block 0xaa9df
    prev=[0x5ba21], succ=[]
    =================================
    0xaa9e1: RETURNPRIVATE v172aarg0, v1757

}

function 0x18d0(v18d0arg0) private {
    Begin block 0x18d0
    prev=[], succ=[0x18d8]
    =================================
    0x18d1: v18d1(0x18d8) = CONST 
    0x18d4: v18d4(0x1f45) = CONST 
    0x18d7: v18d7_0 = CALLPRIVATE v18d4(0x1f45), v18d1(0x18d8)

    Begin block 0x18d8
    prev=[0x18d0], succ=[0x18e9, 0x18ea]
    =================================
    0x18d9: v18d9(0x0) = CONST 
    0x18dc: v18dc = SLOAD v18d9(0x0)
    0x18dd: v18dd(0xff) = CONST 
    0x18df: v18df = AND v18dd(0xff), v18dc
    0x18e0: v18e0(0x2) = CONST 
    0x18e3: v18e3 = GT v18df, v18e0(0x2)
    0x18e4: v18e4 = ISZERO v18e3
    0x18e5: v18e5(0x18ea) = CONST 
    0x18e8: JUMPI v18e5(0x18ea), v18e4

    Begin block 0x18e9
    prev=[0x18d8], succ=[]
    =================================
    0x18e9: THROW 

    Begin block 0x18ea
    prev=[0x18d8], succ=[0x18f1, 0x192b]
    =================================
    0x18eb: v18eb = EQ v18df, v18d9(0x0)
    0x18ec: v18ec = ISZERO v18eb
    0x18ed: v18ed(0x192b) = CONST 
    0x18f0: JUMPI v18ed(0x192b), v18ec

    Begin block 0x18f1
    prev=[0x18ea], succ=[0x68b3f]
    =================================
    0x18f1: v18f1(0x40) = CONST 
    0x18f4: v18f4 = MLOAD v18f1(0x40)
    0x18f7: v18f7 = ADD v18f4, v18f1(0x40)
    0x18f8: v18f8(0x40) = CONST 
    0x18fa: MSTORE v18f8(0x40), v18f7
    0x18fb: v18fb(0x7) = CONST 
    0x18fe: MSTORE v18f4, v18fb(0x7)
    0x18ff: v18ff(0x50726553616c6500000000000000000000000000000000000000000000000000) = CONST 
    0x1920: v1920(0x20) = CONST 
    0x1923: v1923 = ADD v18f4, v1920(0x20)
    0x1924: MSTORE v1923, v18ff(0x50726553616c6500000000000000000000000000000000000000000000000000)
    0x1927: v1927(0x68b3f) = CONST 
    0x192a: JUMP v1927(0x68b3f)

    Begin block 0x68b3f
    prev=[0x18f1], succ=[]
    =================================
    0x68b41: RETURNPRIVATE v18d0arg0, v18f4

    Begin block 0x192b
    prev=[0x18ea], succ=[0x193d, 0x193e]
    =================================
    0x192c: v192c(0x1) = CONST 
    0x192e: v192e(0x0) = CONST 
    0x1930: v1930 = SLOAD v192e(0x0)
    0x1931: v1931(0xff) = CONST 
    0x1933: v1933 = AND v1931(0xff), v1930
    0x1934: v1934(0x2) = CONST 
    0x1937: v1937 = GT v1933, v1934(0x2)
    0x1938: v1938 = ISZERO v1937
    0x1939: v1939(0x193e) = CONST 
    0x193c: JUMPI v1939(0x193e), v1938

    Begin block 0x193d
    prev=[0x192b], succ=[]
    =================================
    0x193d: THROW 

    Begin block 0x193e
    prev=[0x192b], succ=[0x1945, 0x197f]
    =================================
    0x193f: v193f = EQ v1933, v192c(0x1)
    0x1940: v1940 = ISZERO v193f
    0x1941: v1941(0x197f) = CONST 
    0x1944: JUMPI v1941(0x197f), v1940

    Begin block 0x1945
    prev=[0x193e], succ=[0x68b61]
    =================================
    0x1945: v1945(0x40) = CONST 
    0x1948: v1948 = MLOAD v1945(0x40)
    0x194b: v194b = ADD v1948, v1945(0x40)
    0x194c: v194c(0x40) = CONST 
    0x194e: MSTORE v194c(0x40), v194b
    0x194f: v194f(0x4) = CONST 
    0x1952: MSTORE v1948, v194f(0x4)
    0x1953: v1953(0x53616c6500000000000000000000000000000000000000000000000000000000) = CONST 
    0x1974: v1974(0x20) = CONST 
    0x1977: v1977 = ADD v1948, v1974(0x20)
    0x1978: MSTORE v1977, v1953(0x53616c6500000000000000000000000000000000000000000000000000000000)
    0x197b: v197b(0x68b61) = CONST 
    0x197e: JUMP v197b(0x68b61)

    Begin block 0x68b61
    prev=[0x1945], succ=[]
    =================================
    0x68b63: RETURNPRIVATE v18d0arg0, v1948

    Begin block 0x197f
    prev=[0x193e], succ=[0x1991, 0x1992]
    =================================
    0x1980: v1980(0x2) = CONST 
    0x1982: v1982(0x0) = CONST 
    0x1984: v1984 = SLOAD v1982(0x0)
    0x1985: v1985(0xff) = CONST 
    0x1987: v1987 = AND v1985(0xff), v1984
    0x1988: v1988(0x2) = CONST 
    0x198b: v198b = GT v1987, v1988(0x2)
    0x198c: v198c = ISZERO v198b
    0x198d: v198d(0x1992) = CONST 
    0x1990: JUMPI v198d(0x1992), v198c

    Begin block 0x1991
    prev=[0x197f], succ=[]
    =================================
    0x1991: THROW 

    Begin block 0x1992
    prev=[0x197f], succ=[0x1999, 0x68b83]
    =================================
    0x1993: v1993 = EQ v1987, v1980(0x2)
    0x1994: v1994 = ISZERO v1993
    0x1995: v1995(0x68b83) = CONST 
    0x1998: JUMPI v1995(0x68b83), v1994

    Begin block 0x1999
    prev=[0x1992], succ=[]
    =================================
    0x1999: v1999(0x40) = CONST 
    0x199c: v199c = MLOAD v1999(0x40)
    0x199f: v199f = ADD v199c, v1999(0x40)
    0x19a0: v19a0(0x40) = CONST 
    0x19a2: MSTORE v19a0(0x40), v199f
    0x19a3: v19a3(0x9) = CONST 
    0x19a6: MSTORE v199c, v19a3(0x9)
    0x19a7: v19a7(0x5075626c69635573650000000000000000000000000000000000000000000000) = CONST 
    0x19c8: v19c8(0x20) = CONST 
    0x19cb: v19cb = ADD v199c, v19c8(0x20)
    0x19cc: MSTORE v19cb, v19a7(0x5075626c69635573650000000000000000000000000000000000000000000000)
    0x19d0: RETURNPRIVATE v18d0arg0, v199c

    Begin block 0x68b83
    prev=[0x1992], succ=[]
    =================================
    0x68b85: RETURNPRIVATE v18d0arg0, v18d7_0

}

function name()() public {
    Begin block 0x192
    prev=[], succ=[0x199, 0x19d]
    =================================
    0x193: v193 = CALLVALUE 
    0x194: v194 = ISZERO v193
    0x195: v195(0x19d) = CONST 
    0x198: JUMPI v195(0x19d), v194

    Begin block 0x199
    prev=[0x192], succ=[]
    =================================
    0x199: v199(0x0) = CONST 
    0x19c: REVERT v199(0x0), v199(0x0)

    Begin block 0x19d
    prev=[0x192], succ=[0x42ae0]
    =================================
    0x19e: v19e(0x42ae0) = CONST 
    0x1a1: v1a1(0x853) = CONST 
    0x1a4: v1a4_0 = CALLPRIVATE v1a1(0x853), v19e(0x42ae0)

    Begin block 0x42ae0
    prev=[0x19d], succ=[0x1c90x192]
    =================================
    0x42ae1: v42ae1(0x40) = CONST 
    0x42ae3: v42ae3 = MLOAD v42ae1(0x40)
    0x42ae4: v42ae4(0x20) = CONST 
    0x42ae8: MSTORE v42ae3, v42ae4(0x20)
    0x42aec: v42aec = ADD v42ae3, v42ae4(0x20)
    0x42af0: v42af0 = MLOAD v1a4_0
    0x42af2: MSTORE v42aec, v42af0
    0x42af3: v42af3(0x20) = CONST 
    0x42af5: v42af5 = ADD v42af3(0x20), v42aec
    0x42af9: v42af9 = MLOAD v1a4_0
    0x42afb: v42afb(0x20) = CONST 
    0x42afd: v42afd = ADD v42afb(0x20), v1a4_0
    0x42b02: v42b02(0x0) = CONST 
    0x4687b: v4687b(0x1c9) = CONST 
    0x4689b: JUMP v4687b(0x1c9)

    Begin block 0x1c90x192
    prev=[0x42ae0, 0x1d20x192], succ=[0x1e10x192, 0x1d20x192]
    =================================
    0x1c90x192_0x0: v1c9192_0 = PHI v42b02(0x0), v1921dc
    0x1cc0x192: v1921cc = LT v1c9192_0, v42af9
    0x1cd0x192: v1921cd = ISZERO v1921cc
    0x1ce0x192: v1921ce(0x1e1) = CONST 
    0x1d10x192: JUMPI v1921ce(0x1e1), v1921cd

    Begin block 0x1e10x192
    prev=[0x1c90x192], succ=[0x1f50x192, 0x20e0x192]
    =================================
    0x1ea0x192: v1921ea = ADD v42af9, v42af5
    0x1ec0x192: v1921ec(0x1f) = CONST 
    0x1ee0x192: v1921ee = AND v1921ec(0x1f), v42af9
    0x1f00x192: v1921f0 = ISZERO v1921ee
    0x1f10x192: v1921f1(0x20e) = CONST 
    0x1f40x192: JUMPI v1921f1(0x20e), v1921f0

    Begin block 0x1f50x192
    prev=[0x1e10x192], succ=[0x20e0x192]
    =================================
    0x1f70x192: v1921f7 = SUB v1921ea, v1921ee
    0x1f90x192: v1921f9 = MLOAD v1921f7
    0x1fa0x192: v1921fa(0x1) = CONST 
    0x1fd0x192: v1921fd(0x20) = CONST 
    0x1ff0x192: v1921ff = SUB v1921fd(0x20), v1921ee
    0x2000x192: v192200(0x100) = CONST 
    0x2030x192: v192203 = EXP v192200(0x100), v1921ff
    0x2040x192: v192204 = SUB v192203, v1921fa(0x1)
    0x2050x192: v192205 = NOT v192204
    0x2060x192: v192206 = AND v192205, v1921f9
    0x2080x192: MSTORE v1921f7, v192206
    0x2090x192: v192209(0x20) = CONST 
    0x20b0x192: v19220b = ADD v192209(0x20), v1921f7
    0x49400x192: v1924940(0x20e) = CONST 
    0x49600x192: JUMP v1924940(0x20e)

    Begin block 0x20e0x192
    prev=[0x1e10x192, 0x1f50x192], succ=[]
    =================================
    0x20e0x192_0x1: v20e192_1 = PHI v19220b, v1921ea
    0x2140x192: v192214(0x40) = CONST 
    0x2160x192: v192216 = MLOAD v192214(0x40)
    0x2190x192: v192219 = SUB v20e192_1, v192216
    0x21b0x192: RETURN v192216, v192219

    Begin block 0x1d20x192
    prev=[0x1c90x192], succ=[0x1c90x192]
    =================================
    0x1d20x192_0x0: v1d2192_0 = PHI v42b02(0x0), v1921dc
    0x1d40x192: v1921d4 = ADD v42afd, v1d2192_0
    0x1d50x192: v1921d5 = MLOAD v1921d4
    0x1d80x192: v1921d8 = ADD v1d2192_0, v42af5
    0x1d90x192: MSTORE v1921d8, v1921d5
    0x1da0x192: v1921da(0x20) = CONST 
    0x1dc0x192: v1921dc = ADD v1921da(0x20), v1d2192_0
    0x1dd0x192: v1921dd(0x1c9) = CONST 
    0x1e00x192: JUMP v1921dd(0x1c9)

}

function 0x1af3(v1af3arg0, v1af3arg1, v1af3arg2, v1af3arg3) private {
    Begin block 0x1af3
    prev=[], succ=[0x1b11, 0x1b30]
    =================================
    0x1af4: v1af4(0x3) = CONST 
    0x1af6: v1af6 = SLOAD v1af4(0x3)
    0x1af7: v1af7(0x0) = CONST 
    0x1afa: v1afa(0x2) = CONST 
    0x1afd: v1afd = CALLER 
    0x1afe: v1afe(0x1) = CONST 
    0x1b00: v1b00(0xa0) = CONST 
    0x1b02: v1b02(0x2) = CONST 
    0x1b04: v1b04(0x10000000000000000000000000000000000000000) = EXP v1b02(0x2), v1b00(0xa0)
    0x1b05: v1b05(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b04(0x10000000000000000000000000000000000000000), v1afe(0x1)
    0x1b08: v1b08 = AND v1b05(0xffffffffffffffffffffffffffffffffffffffff), v1afd
    0x1b0a: v1b0a = AND v1af6, v1b05(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b0b: v1b0b = EQ v1b0a, v1b08
    0x1b0d: v1b0d(0x1b30) = CONST 
    0x1b10: JUMPI v1b0d(0x1b30), v1b0b

    Begin block 0x1b11
    prev=[0x1af3], succ=[0x1b1c, 0x1b1d]
    =================================
    0x1b13: v1b13(0x2) = CONST 
    0x1b16: v1b16 = GT v1afa(0x2), v1b13(0x2)
    0x1b17: v1b17 = ISZERO v1b16
    0x1b18: v1b18(0x1b1d) = CONST 
    0x1b1b: JUMPI v1b18(0x1b1d), v1b17

    Begin block 0x1b1c
    prev=[0x1b11], succ=[]
    =================================
    0x1b1c: THROW 

    Begin block 0x1b1d
    prev=[0x1b11], succ=[0x1b2d, 0x1b2e]
    =================================
    0x1b1e: v1b1e(0x0) = CONST 
    0x1b20: v1b20 = SLOAD v1b1e(0x0)
    0x1b21: v1b21(0xff) = CONST 
    0x1b23: v1b23 = AND v1b21(0xff), v1b20
    0x1b24: v1b24(0x2) = CONST 
    0x1b27: v1b27 = GT v1b23, v1b24(0x2)
    0x1b28: v1b28 = ISZERO v1b27
    0x1b29: v1b29(0x1b2e) = CONST 
    0x1b2c: JUMPI v1b29(0x1b2e), v1b28

    Begin block 0x1b2d
    prev=[0x1b1d], succ=[]
    =================================
    0x1b2d: THROW 

    Begin block 0x1b2e
    prev=[0x1b1d], succ=[0x1b30]
    =================================
    0x1b2f: v1b2f = EQ v1b23, v1afa(0x2)
    0x1c540: v1c540(0x1b30) = CONST 
    0x1c560: JUMP v1c540(0x1b30)

    Begin block 0x1b30
    prev=[0x1af3, 0x1b2e], succ=[0x1b37, 0x1b3b]
    =================================
    0x1b30_0x0: v1b30_0 = PHI v1b0b, v1b2f
    0x1b31: v1b31 = ISZERO v1b30_0
    0x1b32: v1b32 = ISZERO v1b31
    0x1b33: v1b33(0x1b3b) = CONST 
    0x1b36: JUMPI v1b33(0x1b3b), v1b32

    Begin block 0x1b37
    prev=[0x1b30], succ=[]
    =================================
    0x1b37: v1b37(0x0) = CONST 
    0x1b3a: REVERT v1b37(0x0), v1b37(0x0)

    Begin block 0x1b3b
    prev=[0x1b30], succ=[0x1b9a]
    =================================
    0x1b3c: v1b3c(0x1b9a) = CONST 
    0x1b40: v1b40(0xd) = CONST 
    0x1b42: v1b42(0x0) = CONST 
    0x1b44: v1b44 = CALLER 
    0x1b45: v1b45(0x1) = CONST 
    0x1b47: v1b47(0xa0) = CONST 
    0x1b49: v1b49(0x2) = CONST 
    0x1b4b: v1b4b(0x10000000000000000000000000000000000000000) = EXP v1b49(0x2), v1b47(0xa0)
    0x1b4c: v1b4c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b4b(0x10000000000000000000000000000000000000000), v1b45(0x1)
    0x1b4d: v1b4d = AND v1b4c(0xffffffffffffffffffffffffffffffffffffffff), v1b44
    0x1b4e: v1b4e(0x1) = CONST 
    0x1b50: v1b50(0xa0) = CONST 
    0x1b52: v1b52(0x2) = CONST 
    0x1b54: v1b54(0x10000000000000000000000000000000000000000) = EXP v1b52(0x2), v1b50(0xa0)
    0x1b55: v1b55(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b54(0x10000000000000000000000000000000000000000), v1b4e(0x1)
    0x1b56: v1b56 = AND v1b55(0xffffffffffffffffffffffffffffffffffffffff), v1b4d
    0x1b58: MSTORE v1b42(0x0), v1b56
    0x1b59: v1b59(0x20) = CONST 
    0x1b5b: v1b5b(0x20) = ADD v1b59(0x20), v1b42(0x0)
    0x1b5e: MSTORE v1b5b(0x20), v1b40(0xd)
    0x1b5f: v1b5f(0x20) = CONST 
    0x1b61: v1b61(0x40) = ADD v1b5f(0x20), v1b5b(0x20)
    0x1b62: v1b62(0x0) = CONST 
    0x1b64: v1b64 = SHA3 v1b62(0x0), v1b61(0x40)
    0x1b65: v1b65 = SLOAD v1b64
    0x1b6a: v1b6a(0x1f) = CONST 
    0x1b6c: v1b6c = ADD v1b6a(0x1f), v1af3arg0
    0x1b6d: v1b6d(0x20) = CONST 
    0x1b71: v1b71 = DIV v1b6c, v1b6d(0x20)
    0x1b72: v1b72 = MUL v1b71, v1b6d(0x20)
    0x1b73: v1b73(0x20) = CONST 
    0x1b75: v1b75 = ADD v1b73(0x20), v1b72
    0x1b76: v1b76(0x40) = CONST 
    0x1b78: v1b78 = MLOAD v1b76(0x40)
    0x1b7b: v1b7b = ADD v1b78, v1b75
    0x1b7c: v1b7c(0x40) = CONST 
    0x1b7e: MSTORE v1b7c(0x40), v1b7b
    0x1b81: MSTORE v1b78, v1af3arg0
    0x1b85: v1b85(0x20) = CONST 
    0x1b88: v1b88 = ADD v1b78, v1b85(0x20)
    0x1b8e: CALLDATACOPY v1b88, v1af3arg1, v1af3arg0
    0x1b90: v1b90(0xec1) = CONST 
    0x1b99: v1b99_0 = CALLPRIVATE v1b90(0xec1), v1b78, v1b65, v1af3arg2, v1b3c(0x1b9a)

    Begin block 0x1b9a
    prev=[0x1b3b], succ=[]
    =================================
    0x1ba2: RETURNPRIVATE v1af3arg3, v1b99_0

}

function 0x1ccd(v1ccdarg0) private {
    Begin block 0x1ccd
    prev=[], succ=[0x1ce3, 0x1cec]
    =================================
    0x1cce: v1cce(0xb) = CONST 
    0x1cd0: v1cd0 = SLOAD v1cce(0xb)
    0x1cd1: v1cd1(0x0) = CONST 
    0x1cd6: v1cd6(0x100) = CONST 
    0x1cda: v1cda = DIV v1cd0, v1cd6(0x100)
    0x1cdb: v1cdb(0xff) = CONST 
    0x1cdd: v1cdd = AND v1cdb(0xff), v1cda
    0x1cde: v1cde = ISZERO v1cdd
    0x1cdf: v1cdf(0x1cec) = CONST 
    0x1ce2: JUMPI v1cdf(0x1cec), v1cde

    Begin block 0x1ce3
    prev=[0x1ccd], succ=[0x68ba5]
    =================================
    0x1ce3: v1ce3(0x6) = CONST 
    0x1ce5: v1ce5 = SLOAD v1ce3(0x6)
    0x1ce8: v1ce8(0x68ba5) = CONST 
    0x1ceb: JUMP v1ce8(0x68ba5)

    Begin block 0x68ba5
    prev=[0x1ce3], succ=[]
    =================================
    0x68ba8: RETURNPRIVATE v1ccdarg0, v1ce5

    Begin block 0x1cec
    prev=[0x1ccd], succ=[0x1cf6, 0x1cfe]
    =================================
    0x1ced: v1ced(0x2) = CONST 
    0x1cef: v1cef = SLOAD v1ced(0x2)
    0x1cf0: v1cf0 = ISZERO v1cef
    0x1cf1: v1cf1 = ISZERO v1cf0
    0x1cf2: v1cf2(0x1cfe) = CONST 
    0x1cf5: JUMPI v1cf2(0x1cfe), v1cf1

    Begin block 0x1cf6
    prev=[0x1cec], succ=[0x68bc8]
    =================================
    0x1cf6: v1cf6(0x0) = CONST 
    0x1cfa: v1cfa(0x68bc8) = CONST 
    0x1cfd: JUMP v1cfa(0x68bc8)

    Begin block 0x68bc8
    prev=[0x1cf6], succ=[]
    =================================
    0x68bcb: RETURNPRIVATE v1ccdarg0, v1cf6(0x0)

    Begin block 0x1cfe
    prev=[0x1cec], succ=[0x68beb]
    =================================
    0x1cff: v1cff(0x1d1a) = CONST 
    0x1d02: v1d02(0x15180) = CONST 
    0x1d06: v1d06(0x68beb) = CONST 
    0x1d09: v1d09(0x2) = CONST 
    0x1d0b: v1d0b = SLOAD v1d09(0x2)
    0x1d0c: v1d0c = TIMESTAMP 
    0x1d0d: v1d0d(0x1d2c) = CONST 
    0x1d13: v1d13(0xffffffff) = CONST 
    0x1d18: v1d18(0x1d2c) = AND v1d13(0xffffffff), v1d0d(0x1d2c)
    0x1d19: v1d19_0 = CALLPRIVATE v1d18(0x1d2c), v1d0b, v1d0c, v1d06(0x68beb)

    Begin block 0x68beb
    prev=[0x1cfe], succ=[0x1d1a]
    =================================
    0x68bed: v68bed(0xffffffff) = CONST 
    0x68bf2: v68bf2(0x1dae) = CONST 
    0x68bf5: v68bf5(0x1dae) = AND v68bf2(0x1dae), v68bed(0xffffffff)
    0x68bf6: v68bf6_0 = CALLPRIVATE v68bf5(0x1dae), v1d02(0x15180), v1d19_0, v1cff(0x1d1a)

    Begin block 0x1d1a
    prev=[0x68beb], succ=[0x1d25]
    =================================
    0x1d1d: v1d1d(0x1d25) = CONST 
    0x1d21: v1d21(0x1ef5) = CONST 
    0x1d24: v1d24_0 = CALLPRIVATE v1d21(0x1ef5), v68bf6_0, v1d1d(0x1d25)

    Begin block 0x1d25
    prev=[0x1d1a], succ=[0xaa974]
    =================================
    0x1ed40: v1ed40(0xaa974) = CONST 
    0x1ed60: JUMP v1ed40(0xaa974)

    Begin block 0xaa974
    prev=[0x1d25], succ=[]
    =================================
    0xaa977: RETURNPRIVATE v1ccdarg0, v1d24_0

}

function 0x1d2c(v1d2carg0, v1d2carg1, v1d2carg2) private {
    Begin block 0x1d2c
    prev=[], succ=[0x1d37, 0x1d38]
    =================================
    0x1d2d: v1d2d(0x0) = CONST 
    0x1d31: v1d31 = GT v1d2carg0, v1d2carg1
    0x1d32: v1d32 = ISZERO v1d31
    0x1d33: v1d33(0x1d38) = CONST 
    0x1d36: JUMPI v1d33(0x1d38), v1d32

    Begin block 0x1d37
    prev=[0x1d2c], succ=[]
    =================================
    0x1d37: THROW 

    Begin block 0x1d38
    prev=[0x1d2c], succ=[]
    =================================
    0x1d3b: v1d3b = SUB v1d2carg1, v1d2carg0
    0x1d3d: RETURNPRIVATE v1d2carg2, v1d3b

}

function 0x1d3e(v1d3earg0, v1d3earg1, v1d3earg2) private {
    Begin block 0x1d3e
    prev=[], succ=[0x68c16]
    =================================
    0x1d3f: v1d3f(0x0) = CONST 
    0x1d41: v1d41(0x68c16) = CONST 
    0x1d46: v1d46(0xffffffff) = CONST 
    0x1d4b: v1d4b(0x1dae) = CONST 
    0x1d4e: v1d4e(0x1dae) = AND v1d4b(0x1dae), v1d46(0xffffffff)
    0x1d4f: v1d4f_0 = CALLPRIVATE v1d4e(0x1dae), v1d3earg0, v1d3earg1, v1d41(0x68c16)

    Begin block 0x68c16
    prev=[0x1d3e], succ=[]
    =================================
    0x68c1c: RETURNPRIVATE v1d3earg2, v1d4f_0

}

function 0x1d57(v1d57arg0, v1d57arg1, v1d57arg2) private {
    Begin block 0x1d57
    prev=[], succ=[0x68c3c]
    =================================
    0x1d58: v1d58(0x0) = CONST 
    0x1d5a: v1d5a(0x68c3c) = CONST 
    0x1d5f: v1d5f(0xffffffff) = CONST 
    0x1d64: v1d64(0x1d83) = CONST 
    0x1d67: v1d67(0x1d83) = AND v1d64(0x1d83), v1d5f(0xffffffff)
    0x1d68: v1d68_0 = CALLPRIVATE v1d67(0x1d83), v1d57arg0, v1d57arg1, v1d5a(0x68c3c)

    Begin block 0x68c3c
    prev=[0x1d57], succ=[]
    =================================
    0x68c42: RETURNPRIVATE v1d57arg2, v1d68_0

}

function 0x1d69(v1d69arg0, v1d69arg1, v1d69arg2) private {
    Begin block 0x1d69
    prev=[], succ=[0x1d77, 0x68c62]
    =================================
    0x1d6a: v1d6a(0x0) = CONST 
    0x1d6e: v1d6e = ADD v1d69arg0, v1d69arg1
    0x1d71: v1d71 = LT v1d6e, v1d69arg1
    0x1d72: v1d72 = ISZERO v1d71
    0x1d73: v1d73(0x68c62) = CONST 
    0x1d76: JUMPI v1d73(0x68c62), v1d72

    Begin block 0x1d77
    prev=[0x1d69], succ=[]
    =================================
    0x1d77: THROW 

    Begin block 0x68c62
    prev=[0x1d69], succ=[0xaaa45]
    =================================
    0x8662a: v8662a(0xaaa45) = CONST 
    0x8664a: JUMP v8662a(0xaaa45)

    Begin block 0xaaa45
    prev=[0x68c62], succ=[]
    =================================
    0xaaa4b: RETURNPRIVATE v1d69arg2, v1d6e

}

function 0x1d83(v1d83arg0, v1d83arg1, v1d83arg2) private {
    Begin block 0x1d83
    prev=[], succ=[0x1d8e, 0x1d96]
    =================================
    0x1d84: v1d84(0x0) = CONST 
    0x1d88: v1d88 = ISZERO v1d83arg1
    0x1d89: v1d89 = ISZERO v1d88
    0x1d8a: v1d8a(0x1d96) = CONST 
    0x1d8d: JUMPI v1d8a(0x1d96), v1d89

    Begin block 0x1d8e
    prev=[0x1d83], succ=[0x8666a]
    =================================
    0x1d8e: v1d8e(0x0) = CONST 
    0x1d92: v1d92(0x8666a) = CONST 
    0x1d95: JUMP v1d92(0x8666a)

    Begin block 0x8666a
    prev=[0x1d8e], succ=[]
    =================================
    0x86670: RETURNPRIVATE v1d83arg2, v1d8e(0x0)

    Begin block 0x1d96
    prev=[0x1d83], succ=[0x1da5, 0x1da6]
    =================================
    0x1d9a: v1d9a = MUL v1d83arg0, v1d83arg1
    0x1d9f: v1d9f = ISZERO v1d83arg1
    0x1da0: v1da0 = ISZERO v1d9f
    0x1da1: v1da1(0x1da6) = CONST 
    0x1da4: JUMPI v1da1(0x1da6), v1da0

    Begin block 0x1da5
    prev=[0x1d96], succ=[]
    =================================
    0x1da5: THROW 

    Begin block 0x1da6
    prev=[0x1d96], succ=[0x1dad, 0x86690]
    =================================
    0x1da7: v1da7 = DIV v1d9a, v1d83arg1
    0x1da8: v1da8 = EQ v1da7, v1d83arg0
    0x1da9: v1da9(0x86690) = CONST 
    0x1dac: JUMPI v1da9(0x86690), v1da8

    Begin block 0x1dad
    prev=[0x1da6], succ=[]
    =================================
    0x1dad: THROW 

    Begin block 0x86690
    prev=[0x1da6], succ=[0xaaa8d]
    =================================
    0xa4058: va4058(0xaaa8d) = CONST 
    0xa4078: JUMP va4058(0xaaa8d)

    Begin block 0xaaa8d
    prev=[0x86690], succ=[]
    =================================
    0xaaa93: RETURNPRIVATE v1d83arg2, v1d9a

}

function 0x1dae(v1daearg0, v1daearg1, v1daearg2) private {
    Begin block 0x1dae
    prev=[], succ=[0x1dbb, 0x1dbc]
    =================================
    0x1daf: v1daf(0x0) = CONST 
    0x1db5: v1db5 = ISZERO v1daearg0
    0x1db6: v1db6 = ISZERO v1db5
    0x1db7: v1db7(0x1dbc) = CONST 
    0x1dba: JUMPI v1db7(0x1dbc), v1db6

    Begin block 0x1dbb
    prev=[0x1dae], succ=[]
    =================================
    0x1dbb: THROW 

    Begin block 0x1dbc
    prev=[0x1dae], succ=[]
    =================================
    0x1dbd: v1dbd = DIV v1daearg1, v1daearg0
    0x1dc4: RETURNPRIVATE v1daearg2, v1dbd

}

function 0x1dc5(v1dc5arg0) private {
    Begin block 0x1dc5
    prev=[], succ=[0x1dda, 0x1ddb]
    =================================
    0x1dc6: v1dc6(0x8) = CONST 
    0x1dc8: v1dc8 = SLOAD v1dc6(0x8)
    0x1dc9: v1dc9(0x1) = CONST 
    0x1dcb: v1dcb(0xa0) = CONST 
    0x1dcd: v1dcd(0x2) = CONST 
    0x1dcf: v1dcf(0x10000000000000000000000000000000000000000) = EXP v1dcd(0x2), v1dcb(0xa0)
    0x1dd0: v1dd0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1dcf(0x10000000000000000000000000000000000000000), v1dc9(0x1)
    0x1dd1: v1dd1 = ADDRESS 
    0x1dd2: v1dd2 = AND v1dd1, v1dd0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1dd3: v1dd3 = BALANCE v1dd2
    0x1dd4: v1dd4 = LT v1dd3, v1dc8
    0x1dd5: v1dd5 = ISZERO v1dd4
    0x1dd6: v1dd6(0x1ddb) = CONST 
    0x1dd9: JUMPI v1dd6(0x1ddb), v1dd5

    Begin block 0x1dda
    prev=[0x1dc5], succ=[]
    =================================
    0x1dda: THROW 

    Begin block 0x1ddb
    prev=[0x1dc5], succ=[]
    =================================
    0x1ddc: RETURNPRIVATE v1dc5arg0

}

function 0x1ef5(v1ef5arg0, v1ef5arg1) private {
    Begin block 0x1ef5
    prev=[], succ=[0x1f00, 0x1f17]
    =================================
    0x1ef6: v1ef6(0x0) = CONST 
    0x1ef8: v1ef8(0xb) = CONST 
    0x1efb: v1efb = GT v1ef5arg0, v1ef8(0xb)
    0x1efc: v1efc(0x1f17) = CONST 
    0x1eff: JUMPI v1efc(0x1f17), v1efb

    Begin block 0x1f00
    prev=[0x1ef5], succ=[0x1f10]
    =================================
    0x1f00: v1f00(0x1f10) = CONST 
    0x1f04: v1f04(0x1) = CONST 
    0x1f06: v1f06(0xffffffff) = CONST 
    0x1f0b: v1f0b(0x1d69) = CONST 
    0x1f0e: v1f0e(0x1d69) = AND v1f0b(0x1d69), v1f06(0xffffffff)
    0x1f0f: v1f0f_0 = CALLPRIVATE v1f0e(0x1d69), v1f04(0x1), v1ef5arg0, v1f00(0x1f10)

    Begin block 0x1f10
    prev=[0x1f00], succ=[0x1f1b]
    =================================
    0x1f13: v1f13(0x1f1b) = CONST 
    0x1f16: JUMP v1f13(0x1f1b)

    Begin block 0x1f1b
    prev=[0x1f10, 0x1f17], succ=[0xa4098]
    =================================
    0x1f1b_0x0: v1f1b_0 = PHI v1f19(0xc), v1f0f_0
    0x1f1c: v1f1c(0xb) = CONST 
    0x1f1e: v1f1e = SLOAD v1f1c(0xb)
    0x1f1f: v1f1f(0x1f3f) = CONST 
    0x1f23: v1f23(0xff) = CONST 
    0x1f25: v1f25 = AND v1f23(0xff), v1f1e
    0x1f26: v1f26(0xa) = CONST 
    0x1f28: v1f28 = EXP v1f26(0xa), v1f25
    0x1f29: v1f29(0xa4098) = CONST 
    0x1f2d: v1f2d(0x38d7ea4c68000) = CONST 
    0x1f35: v1f35(0xffffffff) = CONST 
    0x1f3a: v1f3a(0x1d83) = CONST 
    0x1f3d: v1f3d(0x1d83) = AND v1f3a(0x1d83), v1f35(0xffffffff)
    0x1f3e: v1f3e_0 = CALLPRIVATE v1f3d(0x1d83), v1f2d(0x38d7ea4c68000), v1f1b_0, v1f29(0xa4098)

    Begin block 0xa4098
    prev=[0x1f1b], succ=[0x1f3f]
    =================================
    0xa409a: va409a(0xffffffff) = CONST 
    0xa409f: va409f(0x1dae) = CONST 
    0xa40a2: va40a2(0x1dae) = AND va409f(0x1dae), va409a(0xffffffff)
    0xa40a3: va40a3_0 = CALLPRIVATE va40a2(0x1dae), v1f28, v1f3e_0, v1f1f(0x1f3f)

    Begin block 0x1f3f
    prev=[0xa4098], succ=[]
    =================================
    0x1f44: RETURNPRIVATE v1ef5arg1, va40a3_0

    Begin block 0x1f17
    prev=[0x1ef5], succ=[0x1f1b]
    =================================
    0x1f19: v1f19(0xc) = CONST 
    0x21540: v21540(0x1f1b) = CONST 
    0x21560: JUMP v21540(0x1f1b)

}

function 0x1f45(v1f45arg0) private {
    Begin block 0x1f45
    prev=[], succ=[]
    =================================
    0x1f46: v1f46(0x20) = CONST 
    0x1f48: v1f48(0x40) = CONST 
    0x1f4a: v1f4a = MLOAD v1f48(0x40)
    0x1f4d: v1f4d = ADD v1f4a, v1f46(0x20)
    0x1f4e: v1f4e(0x40) = CONST 
    0x1f50: MSTORE v1f4e(0x40), v1f4d
    0x1f51: v1f51(0x0) = CONST 
    0x1f54: MSTORE v1f4a, v1f51(0x0)
    0x1f56: RETURNPRIVATE v1f45arg0, v1f4a

}

function setBank(address)() public {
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
    prev=[0x21c], succ=[0x8fc]
    =================================
    0x228: v228(0x468bb) = CONST 
    0x22b: v22b(0x1) = CONST 
    0x22d: v22d(0xa0) = CONST 
    0x22f: v22f(0x2) = CONST 
    0x231: v231(0x10000000000000000000000000000000000000000) = EXP v22f(0x2), v22d(0xa0)
    0x232: v232(0xffffffffffffffffffffffffffffffffffffffff) = SUB v231(0x10000000000000000000000000000000000000000), v22b(0x1)
    0x233: v233(0x4) = CONST 
    0x235: v235 = CALLDATALOAD v233(0x4)
    0x236: v236 = AND v235, v232(0xffffffffffffffffffffffffffffffffffffffff)
    0x237: v237(0x8fc) = CONST 
    0x23a: JUMP v237(0x8fc)

    Begin block 0x8fc
    prev=[0x227], succ=[0x910, 0x927]
    =================================
    0x8fe: v8fe(0x1) = CONST 
    0x900: v900(0xa0) = CONST 
    0x902: v902(0x2) = CONST 
    0x904: v904(0x10000000000000000000000000000000000000000) = EXP v902(0x2), v900(0xa0)
    0x905: v905(0xffffffffffffffffffffffffffffffffffffffff) = SUB v904(0x10000000000000000000000000000000000000000), v8fe(0x1)
    0x907: v907 = AND v236, v905(0xffffffffffffffffffffffffffffffffffffffff)
    0x908: v908 = ISZERO v907
    0x90a: v90a = ISZERO v908
    0x90c: v90c(0x927) = CONST 
    0x90f: JUMPI v90c(0x927), v908

    Begin block 0x910
    prev=[0x8fc], succ=[0x927]
    =================================
    0x911: v911 = ADDRESS 
    0x912: v912(0x1) = CONST 
    0x914: v914(0xa0) = CONST 
    0x916: v916(0x2) = CONST 
    0x918: v918(0x10000000000000000000000000000000000000000) = EXP v916(0x2), v914(0xa0)
    0x919: v919(0xffffffffffffffffffffffffffffffffffffffff) = SUB v918(0x10000000000000000000000000000000000000000), v912(0x1)
    0x91a: v91a = AND v919(0xffffffffffffffffffffffffffffffffffffffff), v911
    0x91c: v91c(0x1) = CONST 
    0x91e: v91e(0xa0) = CONST 
    0x920: v920(0x2) = CONST 
    0x922: v922(0x10000000000000000000000000000000000000000) = EXP v920(0x2), v91e(0xa0)
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffff) = SUB v922(0x10000000000000000000000000000000000000000), v91c(0x1)
    0x924: v924 = AND v923(0xffffffffffffffffffffffffffffffffffffffff), v236
    0x925: v925 = EQ v924, v91a
    0x926: v926 = ISZERO v925
    0x7b40: v7b40(0x927) = CONST 
    0x7b60: JUMP v7b40(0x927)

    Begin block 0x927
    prev=[0x8fc, 0x910], succ=[0x92e, 0x932]
    =================================
    0x927_0x0: v927_0 = PHI v90a, v926
    0x928: v928 = ISZERO v927_0
    0x929: v929 = ISZERO v928
    0x92a: v92a(0x932) = CONST 
    0x92d: JUMPI v92a(0x932), v929

    Begin block 0x92e
    prev=[0x927], succ=[]
    =================================
    0x92e: v92e(0x0) = CONST 
    0x931: REVERT v92e(0x0), v92e(0x0)

    Begin block 0x932
    prev=[0x927], succ=[0x949, 0x94d]
    =================================
    0x933: v933(0x3) = CONST 
    0x935: v935 = SLOAD v933(0x3)
    0x936: v936 = CALLER 
    0x937: v937(0x1) = CONST 
    0x939: v939(0xa0) = CONST 
    0x93b: v93b(0x2) = CONST 
    0x93d: v93d(0x10000000000000000000000000000000000000000) = EXP v93b(0x2), v939(0xa0)
    0x93e: v93e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v93d(0x10000000000000000000000000000000000000000), v937(0x1)
    0x941: v941 = AND v93e(0xffffffffffffffffffffffffffffffffffffffff), v936
    0x943: v943 = AND v935, v93e(0xffffffffffffffffffffffffffffffffffffffff)
    0x944: v944 = EQ v943, v941
    0x945: v945(0x94d) = CONST 
    0x948: JUMPI v945(0x94d), v944

    Begin block 0x949
    prev=[0x932], succ=[]
    =================================
    0x949: v949(0x0) = CONST 
    0x94c: REVERT v949(0x0), v949(0x0)

    Begin block 0x94d
    prev=[0x932], succ=[0x957, 0x973]
    =================================
    0x94e: v94e(0x2) = CONST 
    0x950: v950 = SLOAD v94e(0x2)
    0x951: v951 = ISZERO v950
    0x953: v953(0x973) = CONST 
    0x956: JUMPI v953(0x973), v951

    Begin block 0x957
    prev=[0x94d], succ=[0x970]
    =================================
    0x958: v958(0xbdd800) = CONST 
    0x95c: v95c(0x970) = CONST 
    0x95f: v95f(0x2) = CONST 
    0x961: v961 = SLOAD v95f(0x2)
    0x962: v962 = TIMESTAMP 
    0x963: v963(0x1d2c) = CONST 
    0x969: v969(0xffffffff) = CONST 
    0x96e: v96e(0x1d2c) = AND v969(0xffffffff), v963(0x1d2c)
    0x96f: v96f_0 = CALLPRIVATE v96e(0x1d2c), v961, v962, v95c(0x970)

    Begin block 0x970
    prev=[0x957], succ=[0x973]
    =================================
    0x971: v971 = GT v96f_0, v958(0xbdd800)
    0x972: v972 = ISZERO v971
    0x8540: v8540(0x973) = CONST 
    0x8560: JUMP v8540(0x973)

    Begin block 0x973
    prev=[0x94d, 0x970], succ=[0x979, 0x98f]
    =================================
    0x973_0x0: v973_0 = PHI v951, v972
    0x975: v975(0x98f) = CONST 
    0x978: JUMPI v975(0x98f), v973_0

    Begin block 0x979
    prev=[0x973], succ=[0x98b, 0x98c]
    =================================
    0x97a: v97a(0x2) = CONST 
    0x97c: v97c(0x0) = CONST 
    0x97e: v97e = SLOAD v97c(0x0)
    0x97f: v97f(0xff) = CONST 
    0x981: v981 = AND v97f(0xff), v97e
    0x982: v982(0x2) = CONST 
    0x985: v985 = GT v981, v982(0x2)
    0x986: v986 = ISZERO v985
    0x987: v987(0x98c) = CONST 
    0x98a: JUMPI v987(0x98c), v986

    Begin block 0x98b
    prev=[0x979], succ=[]
    =================================
    0x98b: THROW 

    Begin block 0x98c
    prev=[0x979], succ=[0x98f]
    =================================
    0x98d: v98d = EQ v981, v97a(0x2)
    0x98e: v98e = ISZERO v98d
    0x8f40: v8f40(0x98f) = CONST 
    0x8f60: JUMP v8f40(0x98f)

    Begin block 0x98f
    prev=[0x973, 0x98c], succ=[0x996, 0x99a]
    =================================
    0x98f_0x0: v98f_0 = PHI v951, v972, v98e
    0x990: v990 = ISZERO v98f_0
    0x991: v991 = ISZERO v990
    0x992: v992(0x99a) = CONST 
    0x995: JUMPI v992(0x99a), v991

    Begin block 0x996
    prev=[0x98f], succ=[]
    =================================
    0x996: v996(0x0) = CONST 
    0x999: REVERT v996(0x0), v996(0x0)

    Begin block 0x99a
    prev=[0x98f], succ=[0x9ab, 0x9af]
    =================================
    0x99b: v99b(0x1) = CONST 
    0x99d: v99d(0xa0) = CONST 
    0x99f: v99f(0x2) = CONST 
    0x9a1: v9a1(0x10000000000000000000000000000000000000000) = EXP v99f(0x2), v99d(0xa0)
    0x9a2: v9a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a1(0x10000000000000000000000000000000000000000), v99b(0x1)
    0x9a4: v9a4 = AND v236, v9a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a5: v9a5 = ISZERO v9a4
    0x9a6: v9a6 = ISZERO v9a5
    0x9a7: v9a7(0x9af) = CONST 
    0x9aa: JUMPI v9a7(0x9af), v9a6

    Begin block 0x9ab
    prev=[0x99a], succ=[]
    =================================
    0x9ab: v9ab(0x0) = CONST 
    0x9ae: REVERT v9ab(0x0), v9ab(0x0)

    Begin block 0x9af
    prev=[0x99a], succ=[0x468bb]
    =================================
    0x9b1: v9b1(0x5) = CONST 
    0x9b4: v9b4 = SLOAD v9b1(0x5)
    0x9b5: v9b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ca: v9ca(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v9b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x9cb: v9cb = AND v9ca(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v9b4
    0x9cc: v9cc(0x1) = CONST 
    0x9ce: v9ce(0xa0) = CONST 
    0x9d0: v9d0(0x2) = CONST 
    0x9d2: v9d2(0x10000000000000000000000000000000000000000) = EXP v9d0(0x2), v9ce(0xa0)
    0x9d3: v9d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d2(0x10000000000000000000000000000000000000000), v9cc(0x1)
    0x9d7: v9d7 = AND v9d3(0xffffffffffffffffffffffffffffffffffffffff), v236
    0x9db: v9db = OR v9d7, v9cb
    0x9dd: SSTORE v9b1(0x5), v9db
    0x9de: JUMP v228(0x468bb)

    Begin block 0x468bb
    prev=[0x9af], succ=[]
    =================================
    0x468bc: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x23d
    prev=[], succ=[0x244, 0x248]
    =================================
    0x23e: v23e = CALLVALUE 
    0x23f: v23f = ISZERO v23e
    0x240: v240(0x248) = CONST 
    0x243: JUMPI v240(0x248), v23f

    Begin block 0x244
    prev=[0x23d], succ=[]
    =================================
    0x244: v244(0x0) = CONST 
    0x247: REVERT v244(0x0), v244(0x0)

    Begin block 0x248
    prev=[0x23d], succ=[0x9df]
    =================================
    0x249: v249(0x468dc) = CONST 
    0x24c: v24c(0x1) = CONST 
    0x24e: v24e(0xa0) = CONST 
    0x250: v250(0x2) = CONST 
    0x252: v252(0x10000000000000000000000000000000000000000) = EXP v250(0x2), v24e(0xa0)
    0x253: v253(0xffffffffffffffffffffffffffffffffffffffff) = SUB v252(0x10000000000000000000000000000000000000000), v24c(0x1)
    0x254: v254(0x4) = CONST 
    0x256: v256 = CALLDATALOAD v254(0x4)
    0x257: v257 = AND v256, v253(0xffffffffffffffffffffffffffffffffffffffff)
    0x258: v258(0x24) = CONST 
    0x25a: v25a = CALLDATALOAD v258(0x24)
    0x25b: v25b(0x9df) = CONST 
    0x25e: JUMP v25b(0x9df)

    Begin block 0x9df
    prev=[0x248], succ=[0x9fd, 0xa1c]
    =================================
    0x9e0: v9e0(0x3) = CONST 
    0x9e2: v9e2 = SLOAD v9e0(0x3)
    0x9e3: v9e3(0x0) = CONST 
    0x9e6: v9e6(0x2) = CONST 
    0x9e9: v9e9 = CALLER 
    0x9ea: v9ea(0x1) = CONST 
    0x9ec: v9ec(0xa0) = CONST 
    0x9ee: v9ee(0x2) = CONST 
    0x9f0: v9f0(0x10000000000000000000000000000000000000000) = EXP v9ee(0x2), v9ec(0xa0)
    0x9f1: v9f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f0(0x10000000000000000000000000000000000000000), v9ea(0x1)
    0x9f4: v9f4 = AND v9f1(0xffffffffffffffffffffffffffffffffffffffff), v9e9
    0x9f6: v9f6 = AND v9e2, v9f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f7: v9f7 = EQ v9f6, v9f4
    0x9f9: v9f9(0xa1c) = CONST 
    0x9fc: JUMPI v9f9(0xa1c), v9f7

    Begin block 0x9fd
    prev=[0x9df], succ=[0xa08, 0xa09]
    =================================
    0x9ff: v9ff(0x2) = CONST 
    0xa02: va02 = GT v9e6(0x2), v9ff(0x2)
    0xa03: va03 = ISZERO va02
    0xa04: va04(0xa09) = CONST 
    0xa07: JUMPI va04(0xa09), va03

    Begin block 0xa08
    prev=[0x9fd], succ=[]
    =================================
    0xa08: THROW 

    Begin block 0xa09
    prev=[0x9fd], succ=[0xa19, 0xa1a]
    =================================
    0xa0a: va0a(0x0) = CONST 
    0xa0c: va0c = SLOAD va0a(0x0)
    0xa0d: va0d(0xff) = CONST 
    0xa0f: va0f = AND va0d(0xff), va0c
    0xa10: va10(0x2) = CONST 
    0xa13: va13 = GT va0f, va10(0x2)
    0xa14: va14 = ISZERO va13
    0xa15: va15(0xa1a) = CONST 
    0xa18: JUMPI va15(0xa1a), va14

    Begin block 0xa19
    prev=[0xa09], succ=[]
    =================================
    0xa19: THROW 

    Begin block 0xa1a
    prev=[0xa09], succ=[0xa1c]
    =================================
    0xa1b: va1b = EQ va0f, v9e6(0x2)
    0x9940: v9940(0xa1c) = CONST 
    0x9960: JUMP v9940(0xa1c)

    Begin block 0xa1c
    prev=[0x9df, 0xa1a], succ=[0xa23, 0xa27]
    =================================
    0xa1c_0x0: va1c_0 = PHI v9f7, va1b
    0xa1d: va1d = ISZERO va1c_0
    0xa1e: va1e = ISZERO va1d
    0xa1f: va1f(0xa27) = CONST 
    0xa22: JUMPI va1f(0xa27), va1e

    Begin block 0xa23
    prev=[0xa1c], succ=[]
    =================================
    0xa23: va23(0x0) = CONST 
    0xa26: REVERT va23(0x0), va23(0x0)

    Begin block 0xa27
    prev=[0xa1c], succ=[0xa3b, 0xa52]
    =================================
    0xa29: va29(0x1) = CONST 
    0xa2b: va2b(0xa0) = CONST 
    0xa2d: va2d(0x2) = CONST 
    0xa2f: va2f(0x10000000000000000000000000000000000000000) = EXP va2d(0x2), va2b(0xa0)
    0xa30: va30(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2f(0x10000000000000000000000000000000000000000), va29(0x1)
    0xa32: va32 = AND v257, va30(0xffffffffffffffffffffffffffffffffffffffff)
    0xa33: va33 = ISZERO va32
    0xa35: va35 = ISZERO va33
    0xa37: va37(0xa52) = CONST 
    0xa3a: JUMPI va37(0xa52), va33

    Begin block 0xa3b
    prev=[0xa27], succ=[0xa52]
    =================================
    0xa3c: va3c = ADDRESS 
    0xa3d: va3d(0x1) = CONST 
    0xa3f: va3f(0xa0) = CONST 
    0xa41: va41(0x2) = CONST 
    0xa43: va43(0x10000000000000000000000000000000000000000) = EXP va41(0x2), va3f(0xa0)
    0xa44: va44(0xffffffffffffffffffffffffffffffffffffffff) = SUB va43(0x10000000000000000000000000000000000000000), va3d(0x1)
    0xa45: va45 = AND va44(0xffffffffffffffffffffffffffffffffffffffff), va3c
    0xa47: va47(0x1) = CONST 
    0xa49: va49(0xa0) = CONST 
    0xa4b: va4b(0x2) = CONST 
    0xa4d: va4d(0x10000000000000000000000000000000000000000) = EXP va4b(0x2), va49(0xa0)
    0xa4e: va4e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va4d(0x10000000000000000000000000000000000000000), va47(0x1)
    0xa4f: va4f = AND va4e(0xffffffffffffffffffffffffffffffffffffffff), v257
    0xa50: va50 = EQ va4f, va45
    0xa51: va51 = ISZERO va50
    0xa340: va340(0xa52) = CONST 
    0xa360: JUMP va340(0xa52)

    Begin block 0xa52
    prev=[0xa27, 0xa3b], succ=[0xa59, 0xa5d]
    =================================
    0xa52_0x0: va52_0 = PHI va35, va51
    0xa53: va53 = ISZERO va52_0
    0xa54: va54 = ISZERO va53
    0xa55: va55(0xa5d) = CONST 
    0xa58: JUMPI va55(0xa5d), va54

    Begin block 0xa59
    prev=[0xa52], succ=[]
    =================================
    0xa59: va59(0x0) = CONST 
    0xa5c: REVERT va59(0x0), va59(0x0)

    Begin block 0xa5d
    prev=[0xa52], succ=[0xa65, 0xa8d]
    =================================
    0xa5f: va5f = ISZERO v25a
    0xa61: va61(0xa8d) = CONST 
    0xa64: JUMPI va61(0xa8d), va5f

    Begin block 0xa65
    prev=[0xa5d], succ=[0xa8d]
    =================================
    0xa66: va66(0x1) = CONST 
    0xa68: va68(0xa0) = CONST 
    0xa6a: va6a(0x2) = CONST 
    0xa6c: va6c(0x10000000000000000000000000000000000000000) = EXP va6a(0x2), va68(0xa0)
    0xa6d: va6d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6c(0x10000000000000000000000000000000000000000), va66(0x1)
    0xa6e: va6e = CALLER 
    0xa70: va70 = AND va6d(0xffffffffffffffffffffffffffffffffffffffff), va6e
    0xa71: va71(0x0) = CONST 
    0xa75: MSTORE va71(0x0), va70
    0xa76: va76(0xc) = CONST 
    0xa78: va78(0x20) = CONST 
    0xa7c: MSTORE va78(0x20), va76(0xc)
    0xa7d: va7d(0x40) = CONST 
    0xa81: va81 = SHA3 va71(0x0), va7d(0x40)
    0xa84: va84 = AND v257, va6d(0xffffffffffffffffffffffffffffffffffffffff)
    0xa86: MSTORE va71(0x0), va84
    0xa89: MSTORE va78(0x20), va81
    0xa8a: va8a = SHA3 va71(0x0), va7d(0x40)
    0xa8b: va8b = SLOAD va8a
    0xa8c: va8c = ISZERO va8b
    0xad40: vad40(0xa8d) = CONST 
    0xad60: JUMP vad40(0xa8d)

    Begin block 0xa8d
    prev=[0xa5d, 0xa65], succ=[0xa94, 0xa98]
    =================================
    0xa8d_0x0: va8d_0 = PHI va5f, va8c
    0xa8e: va8e = ISZERO va8d_0
    0xa8f: va8f = ISZERO va8e
    0xa90: va90(0xa98) = CONST 
    0xa93: JUMPI va90(0xa98), va8f

    Begin block 0xa94
    prev=[0xa8d], succ=[]
    =================================
    0xa94: va94(0x0) = CONST 
    0xa97: REVERT va94(0x0), va94(0x0)

    Begin block 0xa98
    prev=[0xa8d], succ=[0x468dc]
    =================================
    0xa99: va99(0x1) = CONST 
    0xa9b: va9b(0xa0) = CONST 
    0xa9d: va9d(0x2) = CONST 
    0xa9f: va9f(0x10000000000000000000000000000000000000000) = EXP va9d(0x2), va9b(0xa0)
    0xaa0: vaa0(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9f(0x10000000000000000000000000000000000000000), va99(0x1)
    0xaa1: vaa1 = CALLER 
    0xaa3: vaa3 = AND vaa0(0xffffffffffffffffffffffffffffffffffffffff), vaa1
    0xaa4: vaa4(0x0) = CONST 
    0xaa8: MSTORE vaa4(0x0), vaa3
    0xaa9: vaa9(0xc) = CONST 
    0xaab: vaab(0x20) = CONST 
    0xaaf: MSTORE vaab(0x20), vaa9(0xc)
    0xab0: vab0(0x40) = CONST 
    0xab4: vab4 = SHA3 vaa4(0x0), vab0(0x40)
    0xab7: vab7 = AND v257, vaa0(0xffffffffffffffffffffffffffffffffffffffff)
    0xaba: MSTORE vaa4(0x0), vab7
    0xabe: MSTORE vaab(0x20), vab4
    0xac2: vac2 = SHA3 vaa4(0x0), vab0(0x40)
    0xac5: SSTORE vac2, v25a
    0xac6: vac6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xaea: vaea = MLOAD vab0(0x40)
    0xaed: MSTORE vaea, v25a
    0xaee: vaee(0x20) = CONST 
    0xaf0: vaf0 = ADD vaee(0x20), vaea
    0xaf1: vaf1(0x40) = CONST 
    0xaf3: vaf3 = MLOAD vaf1(0x40)
    0xaf6: vaf6 = SUB vaf0, vaf3
    0xaf8: LOG3 vaf3, vaf6, vac6(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vaa3, vab7
    0xafa: vafa(0x1) = CONST 
    0xb02: JUMP v249(0x468dc)

    Begin block 0x468dc
    prev=[0xa98], succ=[]
    =================================
    0x468dd: v468dd(0x40) = CONST 
    0x468df: v468df = MLOAD v468dd(0x40)
    0x468e1: v468e1 = ISZERO vafa(0x1)
    0x468e2: v468e2 = ISZERO v468e1
    0x468e4: MSTORE v468df, v468e2
    0x468e5: v468e5(0x20) = CONST 
    0x468e7: v468e7 = ADD v468e5(0x20), v468df
    0x468e8: v468e8(0x40) = CONST 
    0x468ea: v468ea = MLOAD v468e8(0x40)
    0x468ed: v468ed = SUB v468e7, v468ea
    0x468ef: RETURN v468ea, v468ed

}

function setAndFixTokenPriceInWei(uint256)() public {
    Begin block 0x273
    prev=[], succ=[0x27a, 0x27e]
    =================================
    0x274: v274 = CALLVALUE 
    0x275: v275 = ISZERO v274
    0x276: v276(0x27e) = CONST 
    0x279: JUMPI v276(0x27e), v275

    Begin block 0x27a
    prev=[0x273], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

    Begin block 0x27e
    prev=[0x273], succ=[0xb03]
    =================================
    0x27f: v27f(0x4690f) = CONST 
    0x282: v282(0x4) = CONST 
    0x284: v284 = CALLDATALOAD v282(0x4)
    0x285: v285(0xb03) = CONST 
    0x288: JUMP v285(0xb03)

    Begin block 0xb03
    prev=[0x27e], succ=[0xb0d, 0xb29]
    =================================
    0xb04: vb04(0x2) = CONST 
    0xb06: vb06 = SLOAD vb04(0x2)
    0xb07: vb07 = ISZERO vb06
    0xb09: vb09(0xb29) = CONST 
    0xb0c: JUMPI vb09(0xb29), vb07

    Begin block 0xb0d
    prev=[0xb03], succ=[0xb26]
    =================================
    0xb0e: vb0e(0xbdd800) = CONST 
    0xb12: vb12(0xb26) = CONST 
    0xb15: vb15(0x2) = CONST 
    0xb17: vb17 = SLOAD vb15(0x2)
    0xb18: vb18 = TIMESTAMP 
    0xb19: vb19(0x1d2c) = CONST 
    0xb1f: vb1f(0xffffffff) = CONST 
    0xb24: vb24(0x1d2c) = AND vb1f(0xffffffff), vb19(0x1d2c)
    0xb25: vb25_0 = CALLPRIVATE vb24(0x1d2c), vb17, vb18, vb12(0xb26)

    Begin block 0xb26
    prev=[0xb0d], succ=[0xb29]
    =================================
    0xb27: vb27 = GT vb25_0, vb0e(0xbdd800)
    0xb28: vb28 = ISZERO vb27
    0xb740: vb740(0xb29) = CONST 
    0xb760: JUMP vb740(0xb29)

    Begin block 0xb29
    prev=[0xb03, 0xb26], succ=[0xb2f, 0xb45]
    =================================
    0xb29_0x0: vb29_0 = PHI vb07, vb28
    0xb2b: vb2b(0xb45) = CONST 
    0xb2e: JUMPI vb2b(0xb45), vb29_0

    Begin block 0xb2f
    prev=[0xb29], succ=[0xb41, 0xb42]
    =================================
    0xb30: vb30(0x2) = CONST 
    0xb32: vb32(0x0) = CONST 
    0xb34: vb34 = SLOAD vb32(0x0)
    0xb35: vb35(0xff) = CONST 
    0xb37: vb37 = AND vb35(0xff), vb34
    0xb38: vb38(0x2) = CONST 
    0xb3b: vb3b = GT vb37, vb38(0x2)
    0xb3c: vb3c = ISZERO vb3b
    0xb3d: vb3d(0xb42) = CONST 
    0xb40: JUMPI vb3d(0xb42), vb3c

    Begin block 0xb41
    prev=[0xb2f], succ=[]
    =================================
    0xb41: THROW 

    Begin block 0xb42
    prev=[0xb2f], succ=[0xb45]
    =================================
    0xb43: vb43 = EQ vb37, vb30(0x2)
    0xb44: vb44 = ISZERO vb43
    0xc140: vc140(0xb45) = CONST 
    0xc160: JUMP vc140(0xb45)

    Begin block 0xb45
    prev=[0xb29, 0xb42], succ=[0xb4c, 0xb50]
    =================================
    0xb45_0x0: vb45_0 = PHI vb07, vb28, vb44
    0xb46: vb46 = ISZERO vb45_0
    0xb47: vb47 = ISZERO vb46
    0xb48: vb48(0xb50) = CONST 
    0xb4b: JUMPI vb48(0xb50), vb47

    Begin block 0xb4c
    prev=[0xb45], succ=[]
    =================================
    0xb4c: vb4c(0x0) = CONST 
    0xb4f: REVERT vb4c(0x0), vb4c(0x0)

    Begin block 0xb50
    prev=[0xb45], succ=[0xb68, 0xb7b]
    =================================
    0xb51: vb51(0x3) = CONST 
    0xb53: vb53 = SLOAD vb51(0x3)
    0xb54: vb54 = CALLER 
    0xb55: vb55(0x1) = CONST 
    0xb57: vb57(0xa0) = CONST 
    0xb59: vb59(0x2) = CONST 
    0xb5b: vb5b(0x10000000000000000000000000000000000000000) = EXP vb59(0x2), vb57(0xa0)
    0xb5c: vb5c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5b(0x10000000000000000000000000000000000000000), vb55(0x1)
    0xb5f: vb5f = AND vb5c(0xffffffffffffffffffffffffffffffffffffffff), vb54
    0xb61: vb61 = AND vb53, vb5c(0xffffffffffffffffffffffffffffffffffffffff)
    0xb62: vb62 = EQ vb61, vb5f
    0xb64: vb64(0xb7b) = CONST 
    0xb67: JUMPI vb64(0xb7b), vb62

    Begin block 0xb68
    prev=[0xb50], succ=[0xb7b]
    =================================
    0xb69: vb69(0x4) = CONST 
    0xb6b: vb6b = SLOAD vb69(0x4)
    0xb6c: vb6c = CALLER 
    0xb6d: vb6d(0x1) = CONST 
    0xb6f: vb6f(0xa0) = CONST 
    0xb71: vb71(0x2) = CONST 
    0xb73: vb73(0x10000000000000000000000000000000000000000) = EXP vb71(0x2), vb6f(0xa0)
    0xb74: vb74(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb73(0x10000000000000000000000000000000000000000), vb6d(0x1)
    0xb77: vb77 = AND vb74(0xffffffffffffffffffffffffffffffffffffffff), vb6c
    0xb79: vb79 = AND vb6b, vb74(0xffffffffffffffffffffffffffffffffffffffff)
    0xb7a: vb7a = EQ vb79, vb77
    0xcb40: vcb40(0xb7b) = CONST 
    0xcb60: JUMP vcb40(0xb7b)

    Begin block 0xb7b
    prev=[0xb50, 0xb68], succ=[0xb82, 0xb86]
    =================================
    0xb7b_0x0: vb7b_0 = PHI vb62, vb7a
    0xb7c: vb7c = ISZERO vb7b_0
    0xb7d: vb7d = ISZERO vb7c
    0xb7e: vb7e(0xb86) = CONST 
    0xb81: JUMPI vb7e(0xb86), vb7d

    Begin block 0xb82
    prev=[0xb7b], succ=[]
    =================================
    0xb82: vb82(0x0) = CONST 
    0xb85: REVERT vb82(0x0), vb82(0x0)

    Begin block 0xb86
    prev=[0xb7b], succ=[0x4690f]
    =================================
    0xb87: vb87(0xb) = CONST 
    0xb8a: vb8a = SLOAD vb87(0xb)
    0xb8b: vb8b(0xff00) = CONST 
    0xb8e: vb8e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT vb8b(0xff00)
    0xb8f: vb8f = AND vb8e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vb8a
    0xb90: vb90(0x100) = CONST 
    0xb95: vb95 = OR vb90(0x100), vb8f
    0xb99: SSTORE vb87(0xb), vb95
    0xb9a: vb9a(0x6) = CONST 
    0xb9e: SSTORE vb9a(0x6), v284
    0xb9f: vb9f(0x1) = CONST 
    0xba1: vba1(0xa0) = CONST 
    0xba3: vba3(0x2) = CONST 
    0xba5: vba5(0x10000000000000000000000000000000000000000) = EXP vba3(0x2), vba1(0xa0)
    0xba6: vba6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba5(0x10000000000000000000000000000000000000000), vb9f(0x1)
    0xba7: vba7 = CALLER 
    0xba8: vba8 = AND vba7, vba6(0xffffffffffffffffffffffffffffffffffffffff)
    0xbaa: vbaa(0x1f5a7db2ed856277a2ace32d94edf854ab01019e7dd852065f1d739d9ac5d170) = CONST 
    0xbce: vbce = DIV vb95, vb90(0x100)
    0xbcf: vbcf(0xff) = CONST 
    0xbd1: vbd1 = AND vbcf(0xff), vbce
    0xbd2: vbd2(0x40) = CONST 
    0xbd4: vbd4 = MLOAD vbd2(0x40)
    0xbd7: MSTORE vbd4, v284
    0xbd8: vbd8 = ISZERO vbd1
    0xbd9: vbd9 = ISZERO vbd8
    0xbda: vbda(0x20) = CONST 
    0xbdd: vbdd = ADD vbd4, vbda(0x20)
    0xbde: MSTORE vbdd, vbd9
    0xbdf: vbdf(0x40) = CONST 
    0xbe3: vbe3 = ADD vbdf(0x40), vbd4
    0xbe5: vbe5 = MLOAD vbdf(0x40)
    0xbe8: vbe8 = SUB vbe3, vbe5
    0xbea: LOG2 vbe5, vbe8, vbaa(0x1f5a7db2ed856277a2ace32d94edf854ab01019e7dd852065f1d739d9ac5d170), vba8
    0xbec: JUMP v27f(0x4690f)

    Begin block 0x4690f
    prev=[0xb86], succ=[]
    =================================
    0x46910: STOP 

}

function totalSupply()() public {
    Begin block 0x289
    prev=[], succ=[0x290, 0x294]
    =================================
    0x28a: v28a = CALLVALUE 
    0x28b: v28b = ISZERO v28a
    0x28c: v28c(0x294) = CONST 
    0x28f: JUMPI v28c(0x294), v28b

    Begin block 0x290
    prev=[0x289], succ=[]
    =================================
    0x290: v290(0x0) = CONST 
    0x293: REVERT v290(0x0), v290(0x0)

    Begin block 0x294
    prev=[0x289], succ=[0xbed]
    =================================
    0x295: v295(0x46930) = CONST 
    0x298: v298(0xbed) = CONST 
    0x29b: JUMP v298(0xbed)

    Begin block 0xbed
    prev=[0x294], succ=[0x46930]
    =================================
    0xbee: vbee(0x7) = CONST 
    0xbf0: vbf0 = SLOAD vbee(0x7)
    0xbf2: JUMP v295(0x46930)

    Begin block 0x46930
    prev=[0xbed], succ=[]
    =================================
    0x46931: v46931(0x40) = CONST 
    0x46933: v46933 = MLOAD v46931(0x40)
    0x46936: MSTORE v46933, vbf0
    0x46937: v46937(0x20) = CONST 
    0x46939: v46939 = ADD v46937(0x20), v46933
    0x4693a: v4693a(0x40) = CONST 
    0x4693c: v4693c = MLOAD v4693a(0x40)
    0x4693f: v4693f = SUB v46939, v4693c
    0x46941: RETURN v4693c, v4693f

}

function disown()() public {
    Begin block 0x2ae
    prev=[], succ=[0x2b5, 0x2b9]
    =================================
    0x2af: v2af = CALLVALUE 
    0x2b0: v2b0 = ISZERO v2af
    0x2b1: v2b1(0x2b9) = CONST 
    0x2b4: JUMPI v2b1(0x2b9), v2b0

    Begin block 0x2b5
    prev=[0x2ae], succ=[]
    =================================
    0x2b5: v2b5(0x0) = CONST 
    0x2b8: REVERT v2b5(0x0), v2b5(0x0)

    Begin block 0x2b9
    prev=[0x2ae], succ=[0xbf3]
    =================================
    0x2ba: v2ba(0x46961) = CONST 
    0x2bd: v2bd(0xbf3) = CONST 
    0x2c0: JUMP v2bd(0xbf3)

    Begin block 0xbf3
    prev=[0x2b9], succ=[0xc06, 0xc07]
    =================================
    0xbf4: vbf4(0x2) = CONST 
    0xbf7: vbf7(0x0) = CONST 
    0xbf9: vbf9 = SLOAD vbf7(0x0)
    0xbfa: vbfa(0xff) = CONST 
    0xbfc: vbfc = AND vbfa(0xff), vbf9
    0xbfd: vbfd(0x2) = CONST 
    0xc00: vc00 = GT vbfc, vbfd(0x2)
    0xc01: vc01 = ISZERO vc00
    0xc02: vc02(0xc07) = CONST 
    0xc05: JUMPI vc02(0xc07), vc01

    Begin block 0xc06
    prev=[0xbf3], succ=[]
    =================================
    0xc06: THROW 

    Begin block 0xc07
    prev=[0xbf3], succ=[0xc0d, 0xc11]
    =================================
    0xc08: vc08 = EQ vbfc, vbf4(0x2)
    0xc09: vc09(0xc11) = CONST 
    0xc0c: JUMPI vc09(0xc11), vc08

    Begin block 0xc0d
    prev=[0xc07], succ=[]
    =================================
    0xc0d: vc0d(0x0) = CONST 
    0xc10: REVERT vc0d(0x0), vc0d(0x0)

    Begin block 0xc11
    prev=[0xc07], succ=[0xc28, 0xc2c]
    =================================
    0xc12: vc12(0x3) = CONST 
    0xc14: vc14 = SLOAD vc12(0x3)
    0xc15: vc15 = CALLER 
    0xc16: vc16(0x1) = CONST 
    0xc18: vc18(0xa0) = CONST 
    0xc1a: vc1a(0x2) = CONST 
    0xc1c: vc1c(0x10000000000000000000000000000000000000000) = EXP vc1a(0x2), vc18(0xa0)
    0xc1d: vc1d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc1c(0x10000000000000000000000000000000000000000), vc16(0x1)
    0xc20: vc20 = AND vc1d(0xffffffffffffffffffffffffffffffffffffffff), vc15
    0xc22: vc22 = AND vc14, vc1d(0xffffffffffffffffffffffffffffffffffffffff)
    0xc23: vc23 = EQ vc22, vc20
    0xc24: vc24(0xc2c) = CONST 
    0xc27: JUMPI vc24(0xc2c), vc23

    Begin block 0xc28
    prev=[0xc11], succ=[]
    =================================
    0xc28: vc28(0x0) = CONST 
    0xc2b: REVERT vc28(0x0), vc28(0x0)

    Begin block 0xc2c
    prev=[0xc11], succ=[0x46961]
    =================================
    0xc2e: vc2e(0x3) = CONST 
    0xc31: vc31 = SLOAD vc2e(0x3)
    0xc32: vc32(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc47: vc47(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc32(0xffffffffffffffffffffffffffffffffffffffff)
    0xc48: vc48 = AND vc47(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc31
    0xc4a: SSTORE vc2e(0x3), vc48
    0xc4b: JUMP v2ba(0x46961)

    Begin block 0x46961
    prev=[0xc2c], succ=[]
    =================================
    0x46962: STOP 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2c1
    prev=[], succ=[0x2c8, 0x2cc]
    =================================
    0x2c2: v2c2 = CALLVALUE 
    0x2c3: v2c3 = ISZERO v2c2
    0x2c4: v2c4(0x2cc) = CONST 
    0x2c7: JUMPI v2c4(0x2cc), v2c3

    Begin block 0x2c8
    prev=[0x2c1], succ=[]
    =================================
    0x2c8: v2c8(0x0) = CONST 
    0x2cb: REVERT v2c8(0x0), v2c8(0x0)

    Begin block 0x2cc
    prev=[0x2c1], succ=[0xc4c]
    =================================
    0x2cd: v2cd(0x46982) = CONST 
    0x2d0: v2d0(0x1) = CONST 
    0x2d2: v2d2(0xa0) = CONST 
    0x2d4: v2d4(0x2) = CONST 
    0x2d6: v2d6(0x10000000000000000000000000000000000000000) = EXP v2d4(0x2), v2d2(0xa0)
    0x2d7: v2d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d6(0x10000000000000000000000000000000000000000), v2d0(0x1)
    0x2d8: v2d8(0x4) = CONST 
    0x2da: v2da = CALLDATALOAD v2d8(0x4)
    0x2dc: v2dc = AND v2d7(0xffffffffffffffffffffffffffffffffffffffff), v2da
    0x2de: v2de(0x24) = CONST 
    0x2e0: v2e0 = CALLDATALOAD v2de(0x24)
    0x2e1: v2e1 = AND v2e0, v2d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e2: v2e2(0x44) = CONST 
    0x2e4: v2e4 = CALLDATALOAD v2e2(0x44)
    0x2e5: v2e5(0xc4c) = CONST 
    0x2e8: JUMP v2e5(0xc4c)

    Begin block 0xc4c
    prev=[0x2cc], succ=[0xc6a, 0xc89]
    =================================
    0xc4d: vc4d(0x3) = CONST 
    0xc4f: vc4f = SLOAD vc4d(0x3)
    0xc50: vc50(0x0) = CONST 
    0xc53: vc53(0x2) = CONST 
    0xc56: vc56 = CALLER 
    0xc57: vc57(0x1) = CONST 
    0xc59: vc59(0xa0) = CONST 
    0xc5b: vc5b(0x2) = CONST 
    0xc5d: vc5d(0x10000000000000000000000000000000000000000) = EXP vc5b(0x2), vc59(0xa0)
    0xc5e: vc5e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5d(0x10000000000000000000000000000000000000000), vc57(0x1)
    0xc61: vc61 = AND vc5e(0xffffffffffffffffffffffffffffffffffffffff), vc56
    0xc63: vc63 = AND vc4f, vc5e(0xffffffffffffffffffffffffffffffffffffffff)
    0xc64: vc64 = EQ vc63, vc61
    0xc66: vc66(0xc89) = CONST 
    0xc69: JUMPI vc66(0xc89), vc64

    Begin block 0xc6a
    prev=[0xc4c], succ=[0xc75, 0xc76]
    =================================
    0xc6c: vc6c(0x2) = CONST 
    0xc6f: vc6f = GT vc53(0x2), vc6c(0x2)
    0xc70: vc70 = ISZERO vc6f
    0xc71: vc71(0xc76) = CONST 
    0xc74: JUMPI vc71(0xc76), vc70

    Begin block 0xc75
    prev=[0xc6a], succ=[]
    =================================
    0xc75: THROW 

    Begin block 0xc76
    prev=[0xc6a], succ=[0xc86, 0xc87]
    =================================
    0xc77: vc77(0x0) = CONST 
    0xc79: vc79 = SLOAD vc77(0x0)
    0xc7a: vc7a(0xff) = CONST 
    0xc7c: vc7c = AND vc7a(0xff), vc79
    0xc7d: vc7d(0x2) = CONST 
    0xc80: vc80 = GT vc7c, vc7d(0x2)
    0xc81: vc81 = ISZERO vc80
    0xc82: vc82(0xc87) = CONST 
    0xc85: JUMPI vc82(0xc87), vc81

    Begin block 0xc86
    prev=[0xc76], succ=[]
    =================================
    0xc86: THROW 

    Begin block 0xc87
    prev=[0xc76], succ=[0xc89]
    =================================
    0xc88: vc88 = EQ vc7c, vc53(0x2)
    0xd540: vd540(0xc89) = CONST 
    0xd560: JUMP vd540(0xc89)

    Begin block 0xc89
    prev=[0xc4c, 0xc87], succ=[0xc90, 0xc94]
    =================================
    0xc89_0x0: vc89_0 = PHI vc64, vc88
    0xc8a: vc8a = ISZERO vc89_0
    0xc8b: vc8b = ISZERO vc8a
    0xc8c: vc8c(0xc94) = CONST 
    0xc8f: JUMPI vc8c(0xc94), vc8b

    Begin block 0xc90
    prev=[0xc89], succ=[]
    =================================
    0xc90: vc90(0x0) = CONST 
    0xc93: REVERT vc90(0x0), vc90(0x0)

    Begin block 0xc94
    prev=[0xc89], succ=[0xca8, 0xcbf]
    =================================
    0xc96: vc96(0x1) = CONST 
    0xc98: vc98(0xa0) = CONST 
    0xc9a: vc9a(0x2) = CONST 
    0xc9c: vc9c(0x10000000000000000000000000000000000000000) = EXP vc9a(0x2), vc98(0xa0)
    0xc9d: vc9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc9c(0x10000000000000000000000000000000000000000), vc96(0x1)
    0xc9f: vc9f = AND v2e1, vc9d(0xffffffffffffffffffffffffffffffffffffffff)
    0xca0: vca0 = ISZERO vc9f
    0xca2: vca2 = ISZERO vca0
    0xca4: vca4(0xcbf) = CONST 
    0xca7: JUMPI vca4(0xcbf), vca0

    Begin block 0xca8
    prev=[0xc94], succ=[0xcbf]
    =================================
    0xca9: vca9 = ADDRESS 
    0xcaa: vcaa(0x1) = CONST 
    0xcac: vcac(0xa0) = CONST 
    0xcae: vcae(0x2) = CONST 
    0xcb0: vcb0(0x10000000000000000000000000000000000000000) = EXP vcae(0x2), vcac(0xa0)
    0xcb1: vcb1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb0(0x10000000000000000000000000000000000000000), vcaa(0x1)
    0xcb2: vcb2 = AND vcb1(0xffffffffffffffffffffffffffffffffffffffff), vca9
    0xcb4: vcb4(0x1) = CONST 
    0xcb6: vcb6(0xa0) = CONST 
    0xcb8: vcb8(0x2) = CONST 
    0xcba: vcba(0x10000000000000000000000000000000000000000) = EXP vcb8(0x2), vcb6(0xa0)
    0xcbb: vcbb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcba(0x10000000000000000000000000000000000000000), vcb4(0x1)
    0xcbc: vcbc = AND vcbb(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0xcbd: vcbd = EQ vcbc, vcb2
    0xcbe: vcbe = ISZERO vcbd
    0xdf40: vdf40(0xcbf) = CONST 
    0xdf60: JUMP vdf40(0xcbf)

    Begin block 0xcbf
    prev=[0xc94, 0xca8], succ=[0xcc6, 0xcca]
    =================================
    0xcbf_0x0: vcbf_0 = PHI vca2, vcbe
    0xcc0: vcc0 = ISZERO vcbf_0
    0xcc1: vcc1 = ISZERO vcc0
    0xcc2: vcc2(0xcca) = CONST 
    0xcc5: JUMPI vcc2(0xcca), vcc1

    Begin block 0xcc6
    prev=[0xcbf], succ=[]
    =================================
    0xcc6: vcc6(0x0) = CONST 
    0xcc9: REVERT vcc6(0x0), vcc6(0x0)

    Begin block 0xcca
    prev=[0xcbf], succ=[0xcf3]
    =================================
    0xccb: vccb(0x1) = CONST 
    0xccd: vccd(0xa0) = CONST 
    0xccf: vccf(0x2) = CONST 
    0xcd1: vcd1(0x10000000000000000000000000000000000000000) = EXP vccf(0x2), vccd(0xa0)
    0xcd2: vcd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcd1(0x10000000000000000000000000000000000000000), vccb(0x1)
    0xcd4: vcd4 = AND v2dc, vcd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd5: vcd5(0x0) = CONST 
    0xcd9: MSTORE vcd5(0x0), vcd4
    0xcda: vcda(0xd) = CONST 
    0xcdc: vcdc(0x20) = CONST 
    0xcde: MSTORE vcdc(0x20), vcda(0xd)
    0xcdf: vcdf(0x40) = CONST 
    0xce2: vce2 = SHA3 vcd5(0x0), vcdf(0x40)
    0xce3: vce3 = SLOAD vce2
    0xce4: vce4(0xcf3) = CONST 
    0xce9: vce9(0xffffffff) = CONST 
    0xcee: vcee(0x1d2c) = CONST 
    0xcf1: vcf1(0x1d2c) = AND vcee(0x1d2c), vce9(0xffffffff)
    0xcf2: vcf2_0 = CALLPRIVATE vcf1(0x1d2c), v2e4, vce3, vce4(0xcf3)

    Begin block 0xcf3
    prev=[0xcca], succ=[0xd28]
    =================================
    0xcf4: vcf4(0x1) = CONST 
    0xcf6: vcf6(0xa0) = CONST 
    0xcf8: vcf8(0x2) = CONST 
    0xcfa: vcfa(0x10000000000000000000000000000000000000000) = EXP vcf8(0x2), vcf6(0xa0)
    0xcfb: vcfb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcfa(0x10000000000000000000000000000000000000000), vcf4(0x1)
    0xcfe: vcfe = AND v2dc, vcfb(0xffffffffffffffffffffffffffffffffffffffff)
    0xcff: vcff(0x0) = CONST 
    0xd03: MSTORE vcff(0x0), vcfe
    0xd04: vd04(0xd) = CONST 
    0xd06: vd06(0x20) = CONST 
    0xd08: MSTORE vd06(0x20), vd04(0xd)
    0xd09: vd09(0x40) = CONST 
    0xd0d: vd0d = SHA3 vcff(0x0), vd09(0x40)
    0xd11: SSTORE vd0d, vcf2_0
    0xd14: vd14 = AND v2e1, vcfb(0xffffffffffffffffffffffffffffffffffffffff)
    0xd16: MSTORE vcff(0x0), vd14
    0xd17: vd17 = SHA3 vcff(0x0), vd09(0x40)
    0xd18: vd18 = SLOAD vd17
    0xd19: vd19(0xd28) = CONST 
    0xd1e: vd1e(0xffffffff) = CONST 
    0xd23: vd23(0x1d69) = CONST 
    0xd26: vd26(0x1d69) = AND vd23(0x1d69), vd1e(0xffffffff)
    0xd27: vd27_0 = CALLPRIVATE vd26(0x1d69), v2e4, vd18, vd19(0xd28)

    Begin block 0xd28
    prev=[0xcf3], succ=[0xd70]
    =================================
    0xd29: vd29(0x1) = CONST 
    0xd2b: vd2b(0xa0) = CONST 
    0xd2d: vd2d(0x2) = CONST 
    0xd2f: vd2f(0x10000000000000000000000000000000000000000) = EXP vd2d(0x2), vd2b(0xa0)
    0xd30: vd30(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd2f(0x10000000000000000000000000000000000000000), vd29(0x1)
    0xd33: vd33 = AND v2e1, vd30(0xffffffffffffffffffffffffffffffffffffffff)
    0xd34: vd34(0x0) = CONST 
    0xd38: MSTORE vd34(0x0), vd33
    0xd39: vd39(0xd) = CONST 
    0xd3b: vd3b(0x20) = CONST 
    0xd3f: MSTORE vd3b(0x20), vd39(0xd)
    0xd40: vd40(0x40) = CONST 
    0xd44: vd44 = SHA3 vd34(0x0), vd40(0x40)
    0xd48: SSTORE vd44, vd27_0
    0xd4b: vd4b = AND vd30(0xffffffffffffffffffffffffffffffffffffffff), v2dc
    0xd4d: MSTORE vd34(0x0), vd4b
    0xd4e: vd4e(0xc) = CONST 
    0xd51: MSTORE vd3b(0x20), vd4e(0xc)
    0xd54: vd54 = SHA3 vd34(0x0), vd40(0x40)
    0xd55: vd55 = CALLER 
    0xd58: vd58 = AND vd30(0xffffffffffffffffffffffffffffffffffffffff), vd55
    0xd5a: MSTORE vd34(0x0), vd58
    0xd5e: MSTORE vd3b(0x20), vd54
    0xd5f: vd5f = SHA3 vd34(0x0), vd40(0x40)
    0xd60: vd60 = SLOAD vd5f
    0xd61: vd61(0xd70) = CONST 
    0xd66: vd66(0xffffffff) = CONST 
    0xd6b: vd6b(0x1d2c) = CONST 
    0xd6e: vd6e(0x1d2c) = AND vd6b(0x1d2c), vd66(0xffffffff)
    0xd6f: vd6f_0 = CALLPRIVATE vd6e(0x1d2c), v2e4, vd60, vd61(0xd70)

    Begin block 0xd70
    prev=[0xd28], succ=[0x46982]
    =================================
    0xd71: vd71(0x1) = CONST 
    0xd73: vd73(0xa0) = CONST 
    0xd75: vd75(0x2) = CONST 
    0xd77: vd77(0x10000000000000000000000000000000000000000) = EXP vd75(0x2), vd73(0xa0)
    0xd78: vd78(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd77(0x10000000000000000000000000000000000000000), vd71(0x1)
    0xd7b: vd7b = AND v2dc, vd78(0xffffffffffffffffffffffffffffffffffffffff)
    0xd7c: vd7c(0x0) = CONST 
    0xd80: MSTORE vd7c(0x0), vd7b
    0xd81: vd81(0xc) = CONST 
    0xd83: vd83(0x20) = CONST 
    0xd87: MSTORE vd83(0x20), vd81(0xc)
    0xd88: vd88(0x40) = CONST 
    0xd8c: vd8c = SHA3 vd7c(0x0), vd88(0x40)
    0xd8d: vd8d = CALLER 
    0xd8f: vd8f = AND vd78(0xffffffffffffffffffffffffffffffffffffffff), vd8d
    0xd91: MSTORE vd7c(0x0), vd8f
    0xd94: MSTORE vd83(0x20), vd8c
    0xd98: vd98 = SHA3 vd7c(0x0), vd88(0x40)
    0xd9c: SSTORE vd98, vd6f_0
    0xd9f: vd9f = AND v2e1, vd78(0xffffffffffffffffffffffffffffffffffffffff)
    0xda1: vda1(0x0) = CONST 
    0xda4: vda4 = MLOAD vda1(0x0)
    0xda5: vda5(0x20) = CONST 
    0xda7: vda7(0x1f58) = CONST 
    0xdaf: MSTORE vda1(0x0), vda4
    0xdb3: vdb3 = MLOAD vd88(0x40)
    0xdb6: MSTORE vdb3, v2e4
    0xdb7: vdb7(0x20) = CONST 
    0xdb9: vdb9 = ADD vdb7(0x20), vdb3
    0xdba: vdba(0x40) = CONST 
    0xdbc: vdbc = MLOAD vdba(0x40)
    0xdbf: vdbf = SUB vdb9, vdbc
    0xdc1: LOG3 vdbc, vdbf, v17b766(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd7b, vd9f
    0xdc3: vdc3(0x1) = CONST 
    0xdcc: JUMP v2cd(0x46982)
    0x17b766: v17b766(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x46982
    prev=[0xd70], succ=[]
    =================================
    0x46983: v46983(0x40) = CONST 
    0x46985: v46985 = MLOAD v46983(0x40)
    0x46987: v46987 = ISZERO vdc3(0x1)
    0x46988: v46988 = ISZERO v46987
    0x4698a: MSTORE v46985, v46988
    0x4698b: v4698b(0x20) = CONST 
    0x4698d: v4698d = ADD v4698b(0x20), v46985
    0x4698e: v4698e(0x40) = CONST 
    0x46990: v46990 = MLOAD v4698e(0x40)
    0x46993: v46993 = SUB v4698d, v46990
    0x46995: RETURN v46990, v46993

}

function priceSetter()() public {
    Begin block 0x2e9
    prev=[], succ=[0x2f0, 0x2f4]
    =================================
    0x2ea: v2ea = CALLVALUE 
    0x2eb: v2eb = ISZERO v2ea
    0x2ec: v2ec(0x2f4) = CONST 
    0x2ef: JUMPI v2ec(0x2f4), v2eb

    Begin block 0x2f0
    prev=[0x2e9], succ=[]
    =================================
    0x2f0: v2f0(0x0) = CONST 
    0x2f3: REVERT v2f0(0x0), v2f0(0x0)

    Begin block 0x2f4
    prev=[0x2e9], succ=[0xdcd]
    =================================
    0x2f5: v2f5(0x469b5) = CONST 
    0x2f8: v2f8(0xdcd) = CONST 
    0x2fb: JUMP v2f8(0xdcd)

    Begin block 0xdcd
    prev=[0x2f4], succ=[0x469b5]
    =================================
    0xdce: vdce(0x4) = CONST 
    0xdd0: vdd0 = SLOAD vdce(0x4)
    0xdd1: vdd1(0x1) = CONST 
    0xdd3: vdd3(0xa0) = CONST 
    0xdd5: vdd5(0x2) = CONST 
    0xdd7: vdd7(0x10000000000000000000000000000000000000000) = EXP vdd5(0x2), vdd3(0xa0)
    0xdd8: vdd8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdd7(0x10000000000000000000000000000000000000000), vdd1(0x1)
    0xdd9: vdd9 = AND vdd8(0xffffffffffffffffffffffffffffffffffffffff), vdd0
    0xddb: JUMP v2f5(0x469b5)

    Begin block 0x469b5
    prev=[0xdcd], succ=[]
    =================================
    0x469b6: v469b6(0x40) = CONST 
    0x469b8: v469b8 = MLOAD v469b6(0x40)
    0x469b9: v469b9(0x1) = CONST 
    0x469bb: v469bb(0xa0) = CONST 
    0x469bd: v469bd(0x2) = CONST 
    0x469bf: v469bf(0x10000000000000000000000000000000000000000) = EXP v469bd(0x2), v469bb(0xa0)
    0x469c0: v469c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v469bf(0x10000000000000000000000000000000000000000), v469b9(0x1)
    0x469c3: v469c3 = AND vdd9, v469c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x469c5: MSTORE v469b8, v469c3
    0x469c6: v469c6(0x20) = CONST 
    0x469c8: v469c8 = ADD v469c6(0x20), v469b8
    0x469c9: v469c9(0x40) = CONST 
    0x469cb: v469cb = MLOAD v469c9(0x40)
    0x469ce: v469ce = SUB v469c8, v469cb
    0x469d0: RETURN v469cb, v469ce

}

function tokenPriceInWei()() public {
    Begin block 0x318
    prev=[], succ=[0x31f, 0x323]
    =================================
    0x319: v319 = CALLVALUE 
    0x31a: v31a = ISZERO v319
    0x31b: v31b(0x323) = CONST 
    0x31e: JUMPI v31b(0x323), v31a

    Begin block 0x31f
    prev=[0x318], succ=[]
    =================================
    0x31f: v31f(0x0) = CONST 
    0x322: REVERT v31f(0x0), v31f(0x0)

    Begin block 0x323
    prev=[0x318], succ=[0x469f0]
    =================================
    0x324: v324(0x469f0) = CONST 
    0x327: v327(0xddc) = CONST 
    0x32a: v32a_0 = CALLPRIVATE v327(0xddc), v324(0x469f0)

    Begin block 0x469f0
    prev=[0x323], succ=[]
    =================================
    0x469f1: v469f1(0x40) = CONST 
    0x469f3: v469f3 = MLOAD v469f1(0x40)
    0x469f6: MSTORE v469f3, v32a_0
    0x469f7: v469f7(0x20) = CONST 
    0x469f9: v469f9 = ADD v469f7(0x20), v469f3
    0x469fa: v469fa(0x40) = CONST 
    0x469fc: v469fc = MLOAD v469fa(0x40)
    0x469ff: v469ff = SUB v469f9, v469fc
    0x46a01: RETURN v469fc, v469ff

}

function decimals()() public {
    Begin block 0x32b
    prev=[], succ=[0x332, 0x336]
    =================================
    0x32c: v32c = CALLVALUE 
    0x32d: v32d = ISZERO v32c
    0x32e: v32e(0x336) = CONST 
    0x331: JUMPI v32e(0x336), v32d

    Begin block 0x332
    prev=[0x32b], succ=[]
    =================================
    0x332: v332(0x0) = CONST 
    0x335: REVERT v332(0x0), v332(0x0)

    Begin block 0x336
    prev=[0x32b], succ=[0xdeb]
    =================================
    0x337: v337(0x33e) = CONST 
    0x33a: v33a(0xdeb) = CONST 
    0x33d: JUMP v33a(0xdeb)

    Begin block 0xdeb
    prev=[0x336], succ=[0x33e]
    =================================
    0xdec: vdec(0xb) = CONST 
    0xdee: vdee = SLOAD vdec(0xb)
    0xdef: vdef(0xff) = CONST 
    0xdf1: vdf1 = AND vdef(0xff), vdee
    0xdf3: JUMP v337(0x33e)

    Begin block 0x33e
    prev=[0xdeb], succ=[]
    =================================
    0x33f: v33f(0x40) = CONST 
    0x341: v341 = MLOAD v33f(0x40)
    0x342: v342(0xff) = CONST 
    0x346: v346 = AND vdf1, v342(0xff)
    0x348: MSTORE v341, v346
    0x349: v349(0x20) = CONST 
    0x34b: v34b = ADD v349(0x20), v341
    0x34c: v34c(0x40) = CONST 
    0x34e: v34e = MLOAD v34c(0x40)
    0x351: v351 = SUB v34b, v34e
    0x353: RETURN v34e, v351

}

function withdraw()() public {
    Begin block 0x354
    prev=[], succ=[0x35b, 0x35f]
    =================================
    0x355: v355 = CALLVALUE 
    0x356: v356 = ISZERO v355
    0x357: v357(0x35f) = CONST 
    0x35a: JUMPI v357(0x35f), v356

    Begin block 0x35b
    prev=[0x354], succ=[]
    =================================
    0x35b: v35b(0x0) = CONST 
    0x35e: REVERT v35b(0x0), v35b(0x0)

    Begin block 0x35f
    prev=[0x354], succ=[0xdf4]
    =================================
    0x360: v360(0x46a21) = CONST 
    0x363: v363(0xdf4) = CONST 
    0x366: JUMP v363(0xdf4)

    Begin block 0xdf4
    prev=[0x35f], succ=[0xe15, 0xe19]
    =================================
    0xdf5: vdf5(0x1) = CONST 
    0xdf7: vdf7(0xa0) = CONST 
    0xdf9: vdf9(0x2) = CONST 
    0xdfb: vdfb(0x10000000000000000000000000000000000000000) = EXP vdf9(0x2), vdf7(0xa0)
    0xdfc: vdfc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdfb(0x10000000000000000000000000000000000000000), vdf5(0x1)
    0xdfd: vdfd = CALLER 
    0xdfe: vdfe = AND vdfd, vdfc(0xffffffffffffffffffffffffffffffffffffffff)
    0xdff: vdff(0x0) = CONST 
    0xe03: MSTORE vdff(0x0), vdfe
    0xe04: ve04(0xe) = CONST 
    0xe06: ve06(0x20) = CONST 
    0xe08: MSTORE ve06(0x20), ve04(0xe)
    0xe09: ve09(0x40) = CONST 
    0xe0c: ve0c = SHA3 vdff(0x0), ve09(0x40)
    0xe0d: ve0d = SLOAD ve0c
    0xe10: ve10 = GT ve0d, vdff(0x0)
    0xe11: ve11(0xe19) = CONST 
    0xe14: JUMPI ve11(0xe19), ve10

    Begin block 0xe15
    prev=[0xdf4], succ=[]
    =================================
    0xe15: ve15(0x0) = CONST 
    0xe18: REVERT ve15(0x0), ve15(0x0)

    Begin block 0xe19
    prev=[0xdf4], succ=[0xe45]
    =================================
    0xe1a: ve1a(0x1) = CONST 
    0xe1c: ve1c(0xa0) = CONST 
    0xe1e: ve1e(0x2) = CONST 
    0xe20: ve20(0x10000000000000000000000000000000000000000) = EXP ve1e(0x2), ve1c(0xa0)
    0xe21: ve21(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve20(0x10000000000000000000000000000000000000000), ve1a(0x1)
    0xe22: ve22 = CALLER 
    0xe23: ve23 = AND ve22, ve21(0xffffffffffffffffffffffffffffffffffffffff)
    0xe24: ve24(0x0) = CONST 
    0xe28: MSTORE ve24(0x0), ve23
    0xe29: ve29(0xe) = CONST 
    0xe2b: ve2b(0x20) = CONST 
    0xe2d: MSTORE ve2b(0x20), ve29(0xe)
    0xe2e: ve2e(0x40) = CONST 
    0xe31: ve31 = SHA3 ve24(0x0), ve2e(0x40)
    0xe32: SSTORE ve31, ve24(0x0)
    0xe33: ve33(0x8) = CONST 
    0xe35: ve35 = SLOAD ve33(0x8)
    0xe36: ve36(0xe45) = CONST 
    0xe3b: ve3b(0xffffffff) = CONST 
    0xe40: ve40(0x1d2c) = CONST 
    0xe43: ve43(0x1d2c) = AND ve40(0x1d2c), ve3b(0xffffffff)
    0xe44: ve44_0 = CALLPRIVATE ve43(0x1d2c), ve0d, ve35, ve36(0xe45)

    Begin block 0xe45
    prev=[0xe19], succ=[0xe75, 0xe79]
    =================================
    0xe46: ve46(0x8) = CONST 
    0xe48: SSTORE ve46(0x8), ve44_0
    0xe49: ve49(0x1) = CONST 
    0xe4b: ve4b(0xa0) = CONST 
    0xe4d: ve4d(0x2) = CONST 
    0xe4f: ve4f(0x10000000000000000000000000000000000000000) = EXP ve4d(0x2), ve4b(0xa0)
    0xe50: ve50(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve4f(0x10000000000000000000000000000000000000000), ve49(0x1)
    0xe51: ve51 = CALLER 
    0xe52: ve52 = AND ve51, ve50(0xffffffffffffffffffffffffffffffffffffffff)
    0xe54: ve54 = ISZERO ve0d
    0xe55: ve55(0x8fc) = CONST 
    0xe58: ve58 = MUL ve55(0x8fc), ve54
    0xe5a: ve5a(0x40) = CONST 
    0xe5c: ve5c = MLOAD ve5a(0x40)
    0xe5d: ve5d(0x0) = CONST 
    0xe5f: ve5f(0x40) = CONST 
    0xe61: ve61 = MLOAD ve5f(0x40)
    0xe64: ve64 = SUB ve5c, ve61
    0xe69: ve69 = CALL ve58, ve52, ve0d, ve61, ve64, ve61, ve5d(0x0)
    0xe6f: ve6f = ISZERO ve69
    0xe70: ve70 = ISZERO ve6f
    0xe71: ve71(0xe79) = CONST 
    0xe74: JUMPI ve71(0xe79), ve70

    Begin block 0xe75
    prev=[0xe45], succ=[]
    =================================
    0xe75: ve75(0x0) = CONST 
    0xe78: REVERT ve75(0x0), ve75(0x0)

    Begin block 0xe79
    prev=[0xe45], succ=[0xe81]
    =================================
    0xe7a: ve7a(0xe81) = CONST 
    0xe7d: ve7d(0x1dc5) = CONST 
    0xe80: CALLPRIVATE ve7d(0x1dc5), ve7a(0xe81)

    Begin block 0xe81
    prev=[0xe79], succ=[0x46a21]
    =================================
    0xe82: ve82 = CALLER 
    0xe83: ve83(0x1) = CONST 
    0xe85: ve85(0xa0) = CONST 
    0xe87: ve87(0x2) = CONST 
    0xe89: ve89(0x10000000000000000000000000000000000000000) = EXP ve87(0x2), ve85(0xa0)
    0xe8a: ve8a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve89(0x10000000000000000000000000000000000000000), ve83(0x1)
    0xe8b: ve8b = AND ve8a(0xffffffffffffffffffffffffffffffffffffffff), ve82
    0xe8c: ve8c(0x7fcf532c15f0a6db0bd6d0e038bea71d30d808c7d98cb3bf7268a95bf5081b65) = CONST 
    0xeae: veae(0x40) = CONST 
    0xeb0: veb0 = MLOAD veae(0x40)
    0xeb3: MSTORE veb0, ve0d
    0xeb4: veb4(0x20) = CONST 
    0xeb6: veb6 = ADD veb4(0x20), veb0
    0xeb7: veb7(0x40) = CONST 
    0xeb9: veb9 = MLOAD veb7(0x40)
    0xebc: vebc = SUB veb6, veb9
    0xebe: LOG2 veb9, vebc, ve8c(0x7fcf532c15f0a6db0bd6d0e038bea71d30d808c7d98cb3bf7268a95bf5081b65), ve8b
    0xec0: JUMP v360(0x46a21)

    Begin block 0x46a21
    prev=[0xe81], succ=[]
    =================================
    0x46a22: STOP 

}

function transferAndCall(address,uint256,bytes)() public {
    Begin block 0x367
    prev=[], succ=[0x36e, 0x372]
    =================================
    0x368: v368 = CALLVALUE 
    0x369: v369 = ISZERO v368
    0x36a: v36a(0x372) = CONST 
    0x36d: JUMPI v36a(0x372), v369

    Begin block 0x36e
    prev=[0x367], succ=[]
    =================================
    0x36e: v36e(0x0) = CONST 
    0x371: REVERT v36e(0x0), v36e(0x0)

    Begin block 0x372
    prev=[0x367], succ=[0x46a42]
    =================================
    0x373: v373(0x46a42) = CONST 
    0x376: v376(0x4) = CONST 
    0x379: v379 = CALLDATALOAD v376(0x4)
    0x37a: v37a(0x1) = CONST 
    0x37c: v37c(0xa0) = CONST 
    0x37e: v37e(0x2) = CONST 
    0x380: v380(0x10000000000000000000000000000000000000000) = EXP v37e(0x2), v37c(0xa0)
    0x381: v381(0xffffffffffffffffffffffffffffffffffffffff) = SUB v380(0x10000000000000000000000000000000000000000), v37a(0x1)
    0x382: v382 = AND v381(0xffffffffffffffffffffffffffffffffffffffff), v379
    0x384: v384(0x24) = CONST 
    0x387: v387 = CALLDATALOAD v384(0x24)
    0x38a: v38a(0x64) = CONST 
    0x38d: v38d(0x44) = CONST 
    0x38f: v38f = CALLDATALOAD v38d(0x44)
    0x392: v392 = ADD v38f, v384(0x24)
    0x395: v395 = ADD v376(0x4), v38f
    0x396: v396 = CALLDATALOAD v395
    0x398: v398(0x20) = CONST 
    0x39a: v39a(0x1f) = CONST 
    0x39d: v39d = ADD v396, v39a(0x1f)
    0x3a0: v3a0 = DIV v39d, v398(0x20)
    0x3a2: v3a2 = MUL v398(0x20), v3a0
    0x3a3: v3a3 = ADD v3a2, v398(0x20)
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: v3a6 = MLOAD v3a4(0x40)
    0x3a9: v3a9 = ADD v3a6, v3a3
    0x3aa: v3aa(0x40) = CONST 
    0x3ac: MSTORE v3aa(0x40), v3a9
    0x3af: MSTORE v3a6, v396
    0x3b3: v3b3(0x20) = CONST 
    0x3b6: v3b6 = ADD v3a6, v3b3(0x20)
    0x3bc: CALLDATACOPY v3b6, v392, v396
    0x3c1: v3c1(0xec1) = CONST 
    0x3cb: v3cb_0 = CALLPRIVATE v3c1(0xec1), v3a6, v387, v382, v373(0x46a42)

    Begin block 0x46a42
    prev=[0x372], succ=[]
    =================================
    0x46a43: v46a43(0x40) = CONST 
    0x46a45: v46a45 = MLOAD v46a43(0x40)
    0x46a47: v46a47 = ISZERO v3cb_0
    0x46a48: v46a48 = ISZERO v46a47
    0x46a4a: MSTORE v46a45, v46a48
    0x46a4b: v46a4b(0x20) = CONST 
    0x46a4d: v46a4d = ADD v46a4b(0x20), v46a45
    0x46a4e: v46a4e(0x40) = CONST 
    0x46a50: v46a50 = MLOAD v46a4e(0x40)
    0x46a53: v46a53 = SUB v46a4d, v46a50
    0x46a55: RETURN v46a50, v46a53

}

function setPriceSetter(address)() public {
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
    prev=[0x3cc], succ=[0x10bd]
    =================================
    0x3d8: v3d8(0x46a75) = CONST 
    0x3db: v3db(0x1) = CONST 
    0x3dd: v3dd(0xa0) = CONST 
    0x3df: v3df(0x2) = CONST 
    0x3e1: v3e1(0x10000000000000000000000000000000000000000) = EXP v3df(0x2), v3dd(0xa0)
    0x3e2: v3e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e1(0x10000000000000000000000000000000000000000), v3db(0x1)
    0x3e3: v3e3(0x4) = CONST 
    0x3e5: v3e5 = CALLDATALOAD v3e3(0x4)
    0x3e6: v3e6 = AND v3e5, v3e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e7: v3e7(0x10bd) = CONST 
    0x3ea: JUMP v3e7(0x10bd)

    Begin block 0x10bd
    prev=[0x3d7], succ=[0x10d4, 0x10d8]
    =================================
    0x10be: v10be(0x3) = CONST 
    0x10c0: v10c0 = SLOAD v10be(0x3)
    0x10c1: v10c1 = CALLER 
    0x10c2: v10c2(0x1) = CONST 
    0x10c4: v10c4(0xa0) = CONST 
    0x10c6: v10c6(0x2) = CONST 
    0x10c8: v10c8(0x10000000000000000000000000000000000000000) = EXP v10c6(0x2), v10c4(0xa0)
    0x10c9: v10c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10c8(0x10000000000000000000000000000000000000000), v10c2(0x1)
    0x10cc: v10cc = AND v10c9(0xffffffffffffffffffffffffffffffffffffffff), v10c1
    0x10ce: v10ce = AND v10c0, v10c9(0xffffffffffffffffffffffffffffffffffffffff)
    0x10cf: v10cf = EQ v10ce, v10cc
    0x10d0: v10d0(0x10d8) = CONST 
    0x10d3: JUMPI v10d0(0x10d8), v10cf

    Begin block 0x10d4
    prev=[0x10bd], succ=[]
    =================================
    0x10d4: v10d4(0x0) = CONST 
    0x10d7: REVERT v10d4(0x0), v10d4(0x0)

    Begin block 0x10d8
    prev=[0x10bd], succ=[0x10e2, 0x10fe]
    =================================
    0x10d9: v10d9(0x2) = CONST 
    0x10db: v10db = SLOAD v10d9(0x2)
    0x10dc: v10dc = ISZERO v10db
    0x10de: v10de(0x10fe) = CONST 
    0x10e1: JUMPI v10de(0x10fe), v10dc

    Begin block 0x10e2
    prev=[0x10d8], succ=[0x10fb]
    =================================
    0x10e3: v10e3(0xbdd800) = CONST 
    0x10e7: v10e7(0x10fb) = CONST 
    0x10ea: v10ea(0x2) = CONST 
    0x10ec: v10ec = SLOAD v10ea(0x2)
    0x10ed: v10ed = TIMESTAMP 
    0x10ee: v10ee(0x1d2c) = CONST 
    0x10f4: v10f4(0xffffffff) = CONST 
    0x10f9: v10f9(0x1d2c) = AND v10f4(0xffffffff), v10ee(0x1d2c)
    0x10fa: v10fa_0 = CALLPRIVATE v10f9(0x1d2c), v10ec, v10ed, v10e7(0x10fb)

    Begin block 0x10fb
    prev=[0x10e2], succ=[0x10fe]
    =================================
    0x10fc: v10fc = GT v10fa_0, v10e3(0xbdd800)
    0x10fd: v10fd = ISZERO v10fc
    0x11b40: v11b40(0x10fe) = CONST 
    0x11b60: JUMP v11b40(0x10fe)

    Begin block 0x10fe
    prev=[0x10d8, 0x10fb], succ=[0x1104, 0x111a]
    =================================
    0x10fe_0x0: v10fe_0 = PHI v10dc, v10fd
    0x1100: v1100(0x111a) = CONST 
    0x1103: JUMPI v1100(0x111a), v10fe_0

    Begin block 0x1104
    prev=[0x10fe], succ=[0x1116, 0x1117]
    =================================
    0x1105: v1105(0x2) = CONST 
    0x1107: v1107(0x0) = CONST 
    0x1109: v1109 = SLOAD v1107(0x0)
    0x110a: v110a(0xff) = CONST 
    0x110c: v110c = AND v110a(0xff), v1109
    0x110d: v110d(0x2) = CONST 
    0x1110: v1110 = GT v110c, v110d(0x2)
    0x1111: v1111 = ISZERO v1110
    0x1112: v1112(0x1117) = CONST 
    0x1115: JUMPI v1112(0x1117), v1111

    Begin block 0x1116
    prev=[0x1104], succ=[]
    =================================
    0x1116: THROW 

    Begin block 0x1117
    prev=[0x1104], succ=[0x111a]
    =================================
    0x1118: v1118 = EQ v110c, v1105(0x2)
    0x1119: v1119 = ISZERO v1118
    0x12540: v12540(0x111a) = CONST 
    0x12560: JUMP v12540(0x111a)

    Begin block 0x111a
    prev=[0x10fe, 0x1117], succ=[0x1121, 0x1125]
    =================================
    0x111a_0x0: v111a_0 = PHI v10dc, v10fd, v1119
    0x111b: v111b = ISZERO v111a_0
    0x111c: v111c = ISZERO v111b
    0x111d: v111d(0x1125) = CONST 
    0x1120: JUMPI v111d(0x1125), v111c

    Begin block 0x1121
    prev=[0x111a], succ=[]
    =================================
    0x1121: v1121(0x0) = CONST 
    0x1124: REVERT v1121(0x0), v1121(0x0)

    Begin block 0x1125
    prev=[0x111a], succ=[0x46a75]
    =================================
    0x1126: v1126(0x4) = CONST 
    0x1129: v1129 = SLOAD v1126(0x4)
    0x112a: v112a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113f: v113f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v112a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1140: v1140 = AND v113f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1129
    0x1141: v1141(0x1) = CONST 
    0x1143: v1143(0xa0) = CONST 
    0x1145: v1145(0x2) = CONST 
    0x1147: v1147(0x10000000000000000000000000000000000000000) = EXP v1145(0x2), v1143(0xa0)
    0x1148: v1148(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1147(0x10000000000000000000000000000000000000000), v1141(0x1)
    0x114c: v114c = AND v1148(0xffffffffffffffffffffffffffffffffffffffff), v3e6
    0x1150: v1150 = OR v114c, v1140
    0x1152: SSTORE v1126(0x4), v1150
    0x1153: JUMP v3d8(0x46a75)

    Begin block 0x46a75
    prev=[0x1125], succ=[]
    =================================
    0x46a76: STOP 

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x3eb
    prev=[], succ=[0x3f2, 0x3f6]
    =================================
    0x3ec: v3ec = CALLVALUE 
    0x3ed: v3ed = ISZERO v3ec
    0x3ee: v3ee(0x3f6) = CONST 
    0x3f1: JUMPI v3ee(0x3f6), v3ed

    Begin block 0x3f2
    prev=[0x3eb], succ=[]
    =================================
    0x3f2: v3f2(0x0) = CONST 
    0x3f5: REVERT v3f2(0x0), v3f2(0x0)

    Begin block 0x3f6
    prev=[0x3eb], succ=[0x1154]
    =================================
    0x3f7: v3f7(0x46a96) = CONST 
    0x3fa: v3fa(0x1) = CONST 
    0x3fc: v3fc(0xa0) = CONST 
    0x3fe: v3fe(0x2) = CONST 
    0x400: v400(0x10000000000000000000000000000000000000000) = EXP v3fe(0x2), v3fc(0xa0)
    0x401: v401(0xffffffffffffffffffffffffffffffffffffffff) = SUB v400(0x10000000000000000000000000000000000000000), v3fa(0x1)
    0x402: v402(0x4) = CONST 
    0x404: v404 = CALLDATALOAD v402(0x4)
    0x405: v405 = AND v404, v401(0xffffffffffffffffffffffffffffffffffffffff)
    0x406: v406(0x24) = CONST 
    0x408: v408 = CALLDATALOAD v406(0x24)
    0x409: v409(0x1154) = CONST 
    0x40c: JUMP v409(0x1154)

    Begin block 0x1154
    prev=[0x3f6], succ=[0x1174, 0x1193]
    =================================
    0x1155: v1155(0x3) = CONST 
    0x1157: v1157 = SLOAD v1155(0x3)
    0x1158: v1158(0x0) = CONST 
    0x115d: v115d(0x2) = CONST 
    0x1160: v1160 = CALLER 
    0x1161: v1161(0x1) = CONST 
    0x1163: v1163(0xa0) = CONST 
    0x1165: v1165(0x2) = CONST 
    0x1167: v1167(0x10000000000000000000000000000000000000000) = EXP v1165(0x2), v1163(0xa0)
    0x1168: v1168(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1167(0x10000000000000000000000000000000000000000), v1161(0x1)
    0x116b: v116b = AND v1168(0xffffffffffffffffffffffffffffffffffffffff), v1160
    0x116d: v116d = AND v1157, v1168(0xffffffffffffffffffffffffffffffffffffffff)
    0x116e: v116e = EQ v116d, v116b
    0x1170: v1170(0x1193) = CONST 
    0x1173: JUMPI v1170(0x1193), v116e

    Begin block 0x1174
    prev=[0x1154], succ=[0x117f, 0x1180]
    =================================
    0x1176: v1176(0x2) = CONST 
    0x1179: v1179 = GT v115d(0x2), v1176(0x2)
    0x117a: v117a = ISZERO v1179
    0x117b: v117b(0x1180) = CONST 
    0x117e: JUMPI v117b(0x1180), v117a

    Begin block 0x117f
    prev=[0x1174], succ=[]
    =================================
    0x117f: THROW 

    Begin block 0x1180
    prev=[0x1174], succ=[0x1190, 0x1191]
    =================================
    0x1181: v1181(0x0) = CONST 
    0x1183: v1183 = SLOAD v1181(0x0)
    0x1184: v1184(0xff) = CONST 
    0x1186: v1186 = AND v1184(0xff), v1183
    0x1187: v1187(0x2) = CONST 
    0x118a: v118a = GT v1186, v1187(0x2)
    0x118b: v118b = ISZERO v118a
    0x118c: v118c(0x1191) = CONST 
    0x118f: JUMPI v118c(0x1191), v118b

    Begin block 0x1190
    prev=[0x1180], succ=[]
    =================================
    0x1190: THROW 

    Begin block 0x1191
    prev=[0x1180], succ=[0x1193]
    =================================
    0x1192: v1192 = EQ v1186, v115d(0x2)
    0x12f40: v12f40(0x1193) = CONST 
    0x12f60: JUMP v12f40(0x1193)

    Begin block 0x1193
    prev=[0x1154, 0x1191], succ=[0x119a, 0x119e]
    =================================
    0x1193_0x0: v1193_0 = PHI v116e, v1192
    0x1194: v1194 = ISZERO v1193_0
    0x1195: v1195 = ISZERO v1194
    0x1196: v1196(0x119e) = CONST 
    0x1199: JUMPI v1196(0x119e), v1195

    Begin block 0x119a
    prev=[0x1193], succ=[]
    =================================
    0x119a: v119a(0x0) = CONST 
    0x119d: REVERT v119a(0x0), v119a(0x0)

    Begin block 0x119e
    prev=[0x1193], succ=[0x11b2, 0x11c9]
    =================================
    0x11a0: v11a0(0x1) = CONST 
    0x11a2: v11a2(0xa0) = CONST 
    0x11a4: v11a4(0x2) = CONST 
    0x11a6: v11a6(0x10000000000000000000000000000000000000000) = EXP v11a4(0x2), v11a2(0xa0)
    0x11a7: v11a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11a6(0x10000000000000000000000000000000000000000), v11a0(0x1)
    0x11a9: v11a9 = AND v405, v11a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x11aa: v11aa = ISZERO v11a9
    0x11ac: v11ac = ISZERO v11aa
    0x11ae: v11ae(0x11c9) = CONST 
    0x11b1: JUMPI v11ae(0x11c9), v11aa

    Begin block 0x11b2
    prev=[0x119e], succ=[0x11c9]
    =================================
    0x11b3: v11b3 = ADDRESS 
    0x11b4: v11b4(0x1) = CONST 
    0x11b6: v11b6(0xa0) = CONST 
    0x11b8: v11b8(0x2) = CONST 
    0x11ba: v11ba(0x10000000000000000000000000000000000000000) = EXP v11b8(0x2), v11b6(0xa0)
    0x11bb: v11bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11ba(0x10000000000000000000000000000000000000000), v11b4(0x1)
    0x11bc: v11bc = AND v11bb(0xffffffffffffffffffffffffffffffffffffffff), v11b3
    0x11be: v11be(0x1) = CONST 
    0x11c0: v11c0(0xa0) = CONST 
    0x11c2: v11c2(0x2) = CONST 
    0x11c4: v11c4(0x10000000000000000000000000000000000000000) = EXP v11c2(0x2), v11c0(0xa0)
    0x11c5: v11c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11c4(0x10000000000000000000000000000000000000000), v11be(0x1)
    0x11c6: v11c6 = AND v11c5(0xffffffffffffffffffffffffffffffffffffffff), v405
    0x11c7: v11c7 = EQ v11c6, v11bc
    0x11c8: v11c8 = ISZERO v11c7
    0x13940: v13940(0x11c9) = CONST 
    0x13960: JUMP v13940(0x11c9)

    Begin block 0x11c9
    prev=[0x119e, 0x11b2], succ=[0x11d0, 0x11d4]
    =================================
    0x11c9_0x0: v11c9_0 = PHI v11ac, v11c8
    0x11ca: v11ca = ISZERO v11c9_0
    0x11cb: v11cb = ISZERO v11ca
    0x11cc: v11cc(0x11d4) = CONST 
    0x11cf: JUMPI v11cc(0x11d4), v11cb

    Begin block 0x11d0
    prev=[0x11c9], succ=[]
    =================================
    0x11d0: v11d0(0x0) = CONST 
    0x11d3: REVERT v11d0(0x0), v11d0(0x0)

    Begin block 0x11d4
    prev=[0x11c9], succ=[0x1205, 0x1231]
    =================================
    0x11d5: v11d5(0x1) = CONST 
    0x11d7: v11d7(0xa0) = CONST 
    0x11d9: v11d9(0x2) = CONST 
    0x11db: v11db(0x10000000000000000000000000000000000000000) = EXP v11d9(0x2), v11d7(0xa0)
    0x11dc: v11dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11db(0x10000000000000000000000000000000000000000), v11d5(0x1)
    0x11dd: v11dd = CALLER 
    0x11df: v11df = AND v11dc(0xffffffffffffffffffffffffffffffffffffffff), v11dd
    0x11e0: v11e0(0x0) = CONST 
    0x11e4: MSTORE v11e0(0x0), v11df
    0x11e5: v11e5(0xc) = CONST 
    0x11e7: v11e7(0x20) = CONST 
    0x11eb: MSTORE v11e7(0x20), v11e5(0xc)
    0x11ec: v11ec(0x40) = CONST 
    0x11f0: v11f0 = SHA3 v11e0(0x0), v11ec(0x40)
    0x11f3: v11f3 = AND v405, v11dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x11f5: MSTORE v11e0(0x0), v11f3
    0x11f8: MSTORE v11e7(0x20), v11f0
    0x11f9: v11f9 = SHA3 v11e0(0x0), v11ec(0x40)
    0x11fa: v11fa = SLOAD v11f9
    0x11ff: v11ff = GT v408, v11fa
    0x1200: v1200 = ISZERO v11ff
    0x1201: v1201(0x1231) = CONST 
    0x1204: JUMPI v1201(0x1231), v1200

    Begin block 0x1205
    prev=[0x11d4], succ=[0x1268]
    =================================
    0x1205: v1205(0x1) = CONST 
    0x1207: v1207(0xa0) = CONST 
    0x1209: v1209(0x2) = CONST 
    0x120b: v120b(0x10000000000000000000000000000000000000000) = EXP v1209(0x2), v1207(0xa0)
    0x120c: v120c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v120b(0x10000000000000000000000000000000000000000), v1205(0x1)
    0x120d: v120d = CALLER 
    0x120f: v120f = AND v120c(0xffffffffffffffffffffffffffffffffffffffff), v120d
    0x1210: v1210(0x0) = CONST 
    0x1214: MSTORE v1210(0x0), v120f
    0x1215: v1215(0xc) = CONST 
    0x1217: v1217(0x20) = CONST 
    0x121b: MSTORE v1217(0x20), v1215(0xc)
    0x121c: v121c(0x40) = CONST 
    0x1220: v1220 = SHA3 v1210(0x0), v121c(0x40)
    0x1223: v1223 = AND v405, v120c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1225: MSTORE v1210(0x0), v1223
    0x1228: MSTORE v1217(0x20), v1220
    0x122b: v122b = SHA3 v1210(0x0), v121c(0x40)
    0x122c: SSTORE v122b, v1210(0x0)
    0x122d: v122d(0x1268) = CONST 
    0x1230: JUMP v122d(0x1268)

    Begin block 0x1268
    prev=[0x1205, 0x1241], succ=[0x46a96]
    =================================
    0x1269: v1269(0x1) = CONST 
    0x126b: v126b(0xa0) = CONST 
    0x126d: v126d(0x2) = CONST 
    0x126f: v126f(0x10000000000000000000000000000000000000000) = EXP v126d(0x2), v126b(0xa0)
    0x1270: v1270(0xffffffffffffffffffffffffffffffffffffffff) = SUB v126f(0x10000000000000000000000000000000000000000), v1269(0x1)
    0x1271: v1271 = CALLER 
    0x1273: v1273 = AND v1270(0xffffffffffffffffffffffffffffffffffffffff), v1271
    0x1274: v1274(0x0) = CONST 
    0x1278: MSTORE v1274(0x0), v1273
    0x1279: v1279(0xc) = CONST 
    0x127b: v127b(0x20) = CONST 
    0x127f: MSTORE v127b(0x20), v1279(0xc)
    0x1280: v1280(0x40) = CONST 
    0x1284: v1284 = SHA3 v1274(0x0), v1280(0x40)
    0x1287: v1287 = AND v405, v1270(0xffffffffffffffffffffffffffffffffffffffff)
    0x128a: MSTORE v1274(0x0), v1287
    0x128e: MSTORE v127b(0x20), v1284
    0x1292: v1292 = SHA3 v1274(0x0), v1280(0x40)
    0x1293: v1293 = SLOAD v1292
    0x1294: v1294(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x12b6: v12b6 = MLOAD v1280(0x40)
    0x12b9: MSTORE v12b6, v1293
    0x12ba: v12ba(0x20) = CONST 
    0x12bc: v12bc = ADD v12ba(0x20), v12b6
    0x12bd: v12bd(0x40) = CONST 
    0x12bf: v12bf = MLOAD v12bd(0x40)
    0x12c2: v12c2 = SUB v12bc, v12bf
    0x12c4: LOG3 v12bf, v12c2, v1294(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1273, v1287
    0x12c6: v12c6(0x1) = CONST 
    0x12cf: JUMP v3f7(0x46a96)

    Begin block 0x46a96
    prev=[0x1268], succ=[]
    =================================
    0x46a97: v46a97(0x40) = CONST 
    0x46a99: v46a99 = MLOAD v46a97(0x40)
    0x46a9b: v46a9b = ISZERO v12c6(0x1)
    0x46a9c: v46a9c = ISZERO v46a9b
    0x46a9e: MSTORE v46a99, v46a9c
    0x46a9f: v46a9f(0x20) = CONST 
    0x46aa1: v46aa1 = ADD v46a9f(0x20), v46a99
    0x46aa2: v46aa2(0x40) = CONST 
    0x46aa4: v46aa4 = MLOAD v46aa2(0x40)
    0x46aa7: v46aa7 = SUB v46aa1, v46aa4
    0x46aa9: RETURN v46aa4, v46aa7

    Begin block 0x1231
    prev=[0x11d4], succ=[0x1241]
    =================================
    0x1232: v1232(0x1241) = CONST 
    0x1237: v1237(0xffffffff) = CONST 
    0x123c: v123c(0x1d2c) = CONST 
    0x123f: v123f(0x1d2c) = AND v123c(0x1d2c), v1237(0xffffffff)
    0x1240: v1240_0 = CALLPRIVATE v123f(0x1d2c), v408, v11fa, v1232(0x1241)

    Begin block 0x1241
    prev=[0x1231], succ=[0x1268]
    =================================
    0x1242: v1242(0x1) = CONST 
    0x1244: v1244(0xa0) = CONST 
    0x1246: v1246(0x2) = CONST 
    0x1248: v1248(0x10000000000000000000000000000000000000000) = EXP v1246(0x2), v1244(0xa0)
    0x1249: v1249(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1248(0x10000000000000000000000000000000000000000), v1242(0x1)
    0x124a: v124a = CALLER 
    0x124c: v124c = AND v1249(0xffffffffffffffffffffffffffffffffffffffff), v124a
    0x124d: v124d(0x0) = CONST 
    0x1251: MSTORE v124d(0x0), v124c
    0x1252: v1252(0xc) = CONST 
    0x1254: v1254(0x20) = CONST 
    0x1258: MSTORE v1254(0x20), v1252(0xc)
    0x1259: v1259(0x40) = CONST 
    0x125d: v125d = SHA3 v124d(0x0), v1259(0x40)
    0x1260: v1260 = AND v405, v1249(0xffffffffffffffffffffffffffffffffffffffff)
    0x1262: MSTORE v124d(0x0), v1260
    0x1265: MSTORE v1254(0x20), v125d
    0x1266: v1266 = SHA3 v124d(0x0), v1259(0x40)
    0x1267: SSTORE v1266, v1240_0
    0x14340: v14340(0x1268) = CONST 
    0x14360: JUMP v14340(0x1268)

}

function setState(string)() public {
    Begin block 0x40d
    prev=[], succ=[0x414, 0x418]
    =================================
    0x40e: v40e = CALLVALUE 
    0x40f: v40f = ISZERO v40e
    0x410: v410(0x418) = CONST 
    0x413: JUMPI v410(0x418), v40f

    Begin block 0x414
    prev=[0x40d], succ=[]
    =================================
    0x414: v414(0x0) = CONST 
    0x417: REVERT v414(0x0), v414(0x0)

    Begin block 0x418
    prev=[0x40d], succ=[0x12d0]
    =================================
    0x419: v419(0x46ac9) = CONST 
    0x41c: v41c(0x4) = CONST 
    0x41f: v41f = CALLDATALOAD v41c(0x4)
    0x420: v420(0x24) = CONST 
    0x423: v423 = ADD v41f, v420(0x24)
    0x425: v425 = ADD v41c(0x4), v41f
    0x426: v426 = CALLDATALOAD v425
    0x427: v427(0x12d0) = CONST 
    0x42a: JUMP v427(0x12d0)

    Begin block 0x12d0
    prev=[0x418], succ=[0x12e7, 0x12eb]
    =================================
    0x12d1: v12d1(0x3) = CONST 
    0x12d3: v12d3 = SLOAD v12d1(0x3)
    0x12d4: v12d4 = CALLER 
    0x12d5: v12d5(0x1) = CONST 
    0x12d7: v12d7(0xa0) = CONST 
    0x12d9: v12d9(0x2) = CONST 
    0x12db: v12db(0x10000000000000000000000000000000000000000) = EXP v12d9(0x2), v12d7(0xa0)
    0x12dc: v12dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12db(0x10000000000000000000000000000000000000000), v12d5(0x1)
    0x12df: v12df = AND v12dc(0xffffffffffffffffffffffffffffffffffffffff), v12d4
    0x12e1: v12e1 = AND v12d3, v12dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x12e2: v12e2 = EQ v12e1, v12df
    0x12e3: v12e3(0x12eb) = CONST 
    0x12e6: JUMPI v12e3(0x12eb), v12e2

    Begin block 0x12e7
    prev=[0x12d0], succ=[]
    =================================
    0x12e7: v12e7(0x0) = CONST 
    0x12ea: REVERT v12e7(0x0), v12e7(0x0)

    Begin block 0x12eb
    prev=[0x12d0], succ=[0x12f5, 0x1311]
    =================================
    0x12ec: v12ec(0x2) = CONST 
    0x12ee: v12ee = SLOAD v12ec(0x2)
    0x12ef: v12ef = ISZERO v12ee
    0x12f1: v12f1(0x1311) = CONST 
    0x12f4: JUMPI v12f1(0x1311), v12ef

    Begin block 0x12f5
    prev=[0x12eb], succ=[0x130e]
    =================================
    0x12f6: v12f6(0xbdd800) = CONST 
    0x12fa: v12fa(0x130e) = CONST 
    0x12fd: v12fd(0x2) = CONST 
    0x12ff: v12ff = SLOAD v12fd(0x2)
    0x1300: v1300 = TIMESTAMP 
    0x1301: v1301(0x1d2c) = CONST 
    0x1307: v1307(0xffffffff) = CONST 
    0x130c: v130c(0x1d2c) = AND v1307(0xffffffff), v1301(0x1d2c)
    0x130d: v130d_0 = CALLPRIVATE v130c(0x1d2c), v12ff, v1300, v12fa(0x130e)

    Begin block 0x130e
    prev=[0x12f5], succ=[0x1311]
    =================================
    0x130f: v130f = GT v130d_0, v12f6(0xbdd800)
    0x1310: v1310 = ISZERO v130f
    0x14d40: v14d40(0x1311) = CONST 
    0x14d60: JUMP v14d40(0x1311)

    Begin block 0x1311
    prev=[0x12eb, 0x130e], succ=[0x1317, 0x132d]
    =================================
    0x1311_0x0: v1311_0 = PHI v12ef, v1310
    0x1313: v1313(0x132d) = CONST 
    0x1316: JUMPI v1313(0x132d), v1311_0

    Begin block 0x1317
    prev=[0x1311], succ=[0x1329, 0x132a]
    =================================
    0x1318: v1318(0x2) = CONST 
    0x131a: v131a(0x0) = CONST 
    0x131c: v131c = SLOAD v131a(0x0)
    0x131d: v131d(0xff) = CONST 
    0x131f: v131f = AND v131d(0xff), v131c
    0x1320: v1320(0x2) = CONST 
    0x1323: v1323 = GT v131f, v1320(0x2)
    0x1324: v1324 = ISZERO v1323
    0x1325: v1325(0x132a) = CONST 
    0x1328: JUMPI v1325(0x132a), v1324

    Begin block 0x1329
    prev=[0x1317], succ=[]
    =================================
    0x1329: THROW 

    Begin block 0x132a
    prev=[0x1317], succ=[0x132d]
    =================================
    0x132b: v132b = EQ v131f, v1318(0x2)
    0x132c: v132c = ISZERO v132b
    0x15740: v15740(0x132d) = CONST 
    0x15760: JUMP v15740(0x132d)

    Begin block 0x132d
    prev=[0x1311, 0x132a], succ=[0x1334, 0x1338]
    =================================
    0x132d_0x0: v132d_0 = PHI v12ef, v1310, v132c
    0x132e: v132e = ISZERO v132d_0
    0x132f: v132f = ISZERO v132e
    0x1330: v1330(0x1338) = CONST 
    0x1333: JUMPI v1330(0x1338), v132f

    Begin block 0x1334
    prev=[0x132d], succ=[]
    =================================
    0x1334: v1334(0x0) = CONST 
    0x1337: REVERT v1334(0x0), v1334(0x0)

    Begin block 0x1338
    prev=[0x132d], succ=[0x137c]
    =================================
    0x1339: v1339(0x40) = CONST 
    0x133c: v133c = MLOAD v1339(0x40)
    0x133f: v133f = ADD v133c, v1339(0x40)
    0x1340: v1340(0x40) = CONST 
    0x1344: MSTORE v1340(0x40), v133f
    0x1345: v1345(0x7) = CONST 
    0x1348: MSTORE v133c, v1345(0x7)
    0x1349: v1349(0x50726553616c6500000000000000000000000000000000000000000000000000) = CONST 
    0x136a: v136a(0x20) = CONST 
    0x136d: v136d = ADD v133c, v136a(0x20)
    0x136e: MSTORE v136d, v1349(0x50726553616c6500000000000000000000000000000000000000000000000000)
    0x136f: v136f = MLOAD v1340(0x40)
    0x1373: v1373 = MLOAD v133c
    0x1375: v1375(0x20) = CONST 
    0x1377: v1377 = ADD v1375(0x20), v133c
    0x16140: v16140(0x137c) = CONST 
    0x16160: JUMP v16140(0x137c)

    Begin block 0x137c
    prev=[0x1338, 0x1385], succ=[0x1385, 0x139b]
    =================================
    0x137c_0x2: v137c_2 = PHI v1373, v138e
    0x137d: v137d(0x20) = CONST 
    0x1380: v1380 = LT v137c_2, v137d(0x20)
    0x1381: v1381(0x139b) = CONST 
    0x1384: JUMPI v1381(0x139b), v1380

    Begin block 0x1385
    prev=[0x137c], succ=[0x137c]
    =================================
    0x1385_0x0: v1385_0 = PHI v1377, v1396
    0x1385_0x1: v1385_1 = PHI v136f, v1394
    0x1385_0x2: v1385_2 = PHI v1373, v138e
    0x1386: v1386 = MLOAD v1385_0
    0x1388: MSTORE v1385_1, v1386
    0x1389: v1389(0x1f) = CONST 
    0x138b: v138b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1389(0x1f)
    0x138e: v138e = ADD v1385_2, v138b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1390: v1390(0x20) = CONST 
    0x1394: v1394 = ADD v1390(0x20), v1385_1
    0x1396: v1396 = ADD v1390(0x20), v1385_0
    0x1397: v1397(0x137c) = CONST 
    0x139a: JUMP v1397(0x137c)

    Begin block 0x139b
    prev=[0x137c], succ=[0x13ed, 0x1404]
    =================================
    0x139b_0x0: v139b_0 = PHI v1377, v1396
    0x139b_0x1: v139b_1 = PHI v136f, v1394
    0x139b_0x2: v139b_2 = PHI v1373, v138e
    0x139c: v139c(0x1) = CONST 
    0x139f: v139f(0x20) = CONST 
    0x13a1: v13a1 = SUB v139f(0x20), v139b_2
    0x13a2: v13a2(0x100) = CONST 
    0x13a5: v13a5 = EXP v13a2(0x100), v13a1
    0x13a6: v13a6 = SUB v13a5, v139c(0x1)
    0x13a8: v13a8 = NOT v13a6
    0x13aa: v13aa = MLOAD v139b_0
    0x13ab: v13ab = AND v13aa, v13a8
    0x13ae: v13ae = MLOAD v139b_1
    0x13af: v13af = AND v13ae, v13a6
    0x13b0: v13b0 = OR v13af, v13ab
    0x13b3: MSTORE v139b_1, v13b0
    0x13ba: v13ba = ADD v1373, v136f
    0x13bd: v13bd(0x40) = CONST 
    0x13c2: v13c2 = MLOAD v13bd(0x40)
    0x13c6: v13c6 = SUB v13ba, v13c2
    0x13c8: v13c8 = SHA3 v13c2, v13c6
    0x13cb: v13cb(0x40) = CONST 
    0x13cd: v13cd = MLOAD v13cb(0x40)
    0x13d4: CALLDATACOPY v13cd, v423, v426
    0x13d6: v13d6 = ADD v13cd, v426
    0x13de: v13de(0x40) = CONST 
    0x13e0: v13e0 = MLOAD v13de(0x40)
    0x13e4: v13e4 = SUB v13d6, v13e0
    0x13e6: v13e6 = SHA3 v13e0, v13e4
    0x13e7: v13e7 = EQ v13e6, v13c8
    0x13e8: v13e8 = ISZERO v13e7
    0x13e9: v13e9(0x1404) = CONST 
    0x13ec: JUMPI v13e9(0x1404), v13e8

    Begin block 0x13ed
    prev=[0x139b], succ=[0x13fa]
    =================================
    0x13ed: v13ed(0x0) = CONST 
    0x13f0: v13f0 = SLOAD v13ed(0x0)
    0x13f3: v13f3(0xff) = CONST 
    0x13f5: v13f5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v13f3(0xff)
    0x13f6: v13f6 = AND v13f5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v13f0
    0x13f7: v13f7(0x1) = CONST 
    0x16b40: v16b40(0x13fa) = CONST 
    0x16b60: JUMP v16b40(0x13fa)

    Begin block 0x13fa
    prev=[0x13ed, 0x14c6, 0x158e], succ=[0x15a6]
    =================================
    0x13fa_0x0: v13fa_0 = PHI v13ed(0x0), v14cb(0x1), v1592(0x2)
    0x13fa_0x1: v13fa_1 = PHI v13f7(0x1), v14cb(0x1), v159a(0x1)
    0x13fa_0x2: v13fa_2 = PHI v13f6, v14d2, v1599
    0x13fa_0x3: v13fa_3 = PHI v13ed(0x0), v14c7(0x0), v158e(0x0)
    0x13fb: v13fb = MUL v13fa_0, v13fa_1
    0x13fc: v13fc = OR v13fb, v13fa_2
    0x13fe: SSTORE v13fa_3, v13fc
    0x1400: v1400(0x15a6) = CONST 
    0x1403: JUMP v1400(0x15a6)

    Begin block 0x15a6
    prev=[0x13fa], succ=[0x15e8, 0x15e9]
    =================================
    0x15a7: v15a7(0x0) = CONST 
    0x15a9: v15a9 = SLOAD v15a7(0x0)
    0x15aa: v15aa(0x1) = CONST 
    0x15ac: v15ac(0xa0) = CONST 
    0x15ae: v15ae(0x2) = CONST 
    0x15b0: v15b0(0x10000000000000000000000000000000000000000) = EXP v15ae(0x2), v15ac(0xa0)
    0x15b1: v15b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15b0(0x10000000000000000000000000000000000000000), v15aa(0x1)
    0x15b2: v15b2 = CALLER 
    0x15b3: v15b3 = AND v15b2, v15b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x15b5: v15b5(0x20628e08e5aabb4d0033fdf39ce214d8b24483924acea1be5c168206746d5a37) = CONST 
    0x15d7: v15d7(0xff) = CONST 
    0x15d9: v15d9 = AND v15d7(0xff), v15a9
    0x15da: v15da(0x40) = CONST 
    0x15dc: v15dc = MLOAD v15da(0x40)
    0x15df: v15df(0x2) = CONST 
    0x15e2: v15e2 = GT v15d9, v15df(0x2)
    0x15e3: v15e3 = ISZERO v15e2
    0x15e4: v15e4(0x15e9) = CONST 
    0x15e7: JUMPI v15e4(0x15e9), v15e3

    Begin block 0x15e8
    prev=[0x15a6], succ=[]
    =================================
    0x15e8: THROW 

    Begin block 0x15e9
    prev=[0x15a6], succ=[0x46ac9]
    =================================
    0x15ea: v15ea(0xff) = CONST 
    0x15ec: v15ec = AND v15ea(0xff), v15d9
    0x15ee: MSTORE v15dc, v15ec
    0x15ef: v15ef(0x20) = CONST 
    0x15f1: v15f1 = ADD v15ef(0x20), v15dc
    0x15f5: v15f5(0x40) = CONST 
    0x15f7: v15f7 = MLOAD v15f5(0x40)
    0x15fa: v15fa = SUB v15f1, v15f7
    0x15fc: LOG2 v15f7, v15fa, v15b5(0x20628e08e5aabb4d0033fdf39ce214d8b24483924acea1be5c168206746d5a37), v15b3
    0x15ff: JUMP v419(0x46ac9)

    Begin block 0x46ac9
    prev=[0x15e9], succ=[]
    =================================
    0x46aca: STOP 

    Begin block 0x1404
    prev=[0x139b], succ=[0x1448]
    =================================
    0x1405: v1405(0x40) = CONST 
    0x1408: v1408 = MLOAD v1405(0x40)
    0x140b: v140b = ADD v1408, v1405(0x40)
    0x140c: v140c(0x40) = CONST 
    0x1410: MSTORE v140c(0x40), v140b
    0x1411: v1411(0x4) = CONST 
    0x1414: MSTORE v1408, v1411(0x4)
    0x1415: v1415(0x53616c6500000000000000000000000000000000000000000000000000000000) = CONST 
    0x1436: v1436(0x20) = CONST 
    0x1439: v1439 = ADD v1408, v1436(0x20)
    0x143a: MSTORE v1439, v1415(0x53616c6500000000000000000000000000000000000000000000000000000000)
    0x143b: v143b = MLOAD v140c(0x40)
    0x143f: v143f = MLOAD v1408
    0x1441: v1441(0x20) = CONST 
    0x1443: v1443 = ADD v1441(0x20), v1408
    0x17540: v17540(0x1448) = CONST 
    0x17560: JUMP v17540(0x1448)

    Begin block 0x1448
    prev=[0x1404, 0x1451], succ=[0x1451, 0x1467]
    =================================
    0x1448_0x2: v1448_2 = PHI v143f, v145a
    0x1449: v1449(0x20) = CONST 
    0x144c: v144c = LT v1448_2, v1449(0x20)
    0x144d: v144d(0x1467) = CONST 
    0x1450: JUMPI v144d(0x1467), v144c

    Begin block 0x1451
    prev=[0x1448], succ=[0x1448]
    =================================
    0x1451_0x0: v1451_0 = PHI v1443, v1462
    0x1451_0x1: v1451_1 = PHI v143b, v1460
    0x1451_0x2: v1451_2 = PHI v143f, v145a
    0x1452: v1452 = MLOAD v1451_0
    0x1454: MSTORE v1451_1, v1452
    0x1455: v1455(0x1f) = CONST 
    0x1457: v1457(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1455(0x1f)
    0x145a: v145a = ADD v1451_2, v1457(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x145c: v145c(0x20) = CONST 
    0x1460: v1460 = ADD v145c(0x20), v1451_1
    0x1462: v1462 = ADD v145c(0x20), v1451_0
    0x1463: v1463(0x1448) = CONST 
    0x1466: JUMP v1463(0x1448)

    Begin block 0x1467
    prev=[0x1448], succ=[0x14b9, 0x14d9]
    =================================
    0x1467_0x0: v1467_0 = PHI v1443, v1462
    0x1467_0x1: v1467_1 = PHI v143b, v1460
    0x1467_0x2: v1467_2 = PHI v143f, v145a
    0x1468: v1468(0x1) = CONST 
    0x146b: v146b(0x20) = CONST 
    0x146d: v146d = SUB v146b(0x20), v1467_2
    0x146e: v146e(0x100) = CONST 
    0x1471: v1471 = EXP v146e(0x100), v146d
    0x1472: v1472 = SUB v1471, v1468(0x1)
    0x1474: v1474 = NOT v1472
    0x1476: v1476 = MLOAD v1467_0
    0x1477: v1477 = AND v1476, v1474
    0x147a: v147a = MLOAD v1467_1
    0x147b: v147b = AND v147a, v1472
    0x147c: v147c = OR v147b, v1477
    0x147f: MSTORE v1467_1, v147c
    0x1486: v1486 = ADD v143f, v143b
    0x1489: v1489(0x40) = CONST 
    0x148e: v148e = MLOAD v1489(0x40)
    0x1492: v1492 = SUB v1486, v148e
    0x1494: v1494 = SHA3 v148e, v1492
    0x1497: v1497(0x40) = CONST 
    0x1499: v1499 = MLOAD v1497(0x40)
    0x14a0: CALLDATACOPY v1499, v423, v426
    0x14a2: v14a2 = ADD v1499, v426
    0x14aa: v14aa(0x40) = CONST 
    0x14ac: v14ac = MLOAD v14aa(0x40)
    0x14b0: v14b0 = SUB v14a2, v14ac
    0x14b2: v14b2 = SHA3 v14ac, v14b0
    0x14b3: v14b3 = EQ v14b2, v1494
    0x14b4: v14b4 = ISZERO v14b3
    0x14b5: v14b5(0x14d9) = CONST 
    0x14b8: JUMPI v14b5(0x14d9), v14b4

    Begin block 0x14b9
    prev=[0x1467], succ=[0x14c2, 0x14c6]
    =================================
    0x14b9: v14b9(0x2) = CONST 
    0x14bb: v14bb = SLOAD v14b9(0x2)
    0x14bc: v14bc = ISZERO v14bb
    0x14bd: v14bd = ISZERO v14bc
    0x14be: v14be(0x14c6) = CONST 
    0x14c1: JUMPI v14be(0x14c6), v14bd

    Begin block 0x14c2
    prev=[0x14b9], succ=[0x14c6]
    =================================
    0x14c2: v14c2 = TIMESTAMP 
    0x14c3: v14c3(0x2) = CONST 
    0x14c5: SSTORE v14c3(0x2), v14c2
    0x17f40: v17f40(0x14c6) = CONST 
    0x17f60: JUMP v17f40(0x14c6)

    Begin block 0x14c6
    prev=[0x14b9, 0x14c2], succ=[0x13fa]
    =================================
    0x14c7: v14c7(0x0) = CONST 
    0x14ca: v14ca = SLOAD v14c7(0x0)
    0x14cb: v14cb(0x1) = CONST 
    0x14cf: v14cf(0xff) = CONST 
    0x14d1: v14d1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v14cf(0xff)
    0x14d2: v14d2 = AND v14d1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v14ca
    0x14d5: v14d5(0x13fa) = CONST 
    0x14d8: JUMP v14d5(0x13fa)

    Begin block 0x14d9
    prev=[0x1467], succ=[0x151d]
    =================================
    0x14da: v14da(0x40) = CONST 
    0x14dd: v14dd = MLOAD v14da(0x40)
    0x14e0: v14e0 = ADD v14dd, v14da(0x40)
    0x14e1: v14e1(0x40) = CONST 
    0x14e5: MSTORE v14e1(0x40), v14e0
    0x14e6: v14e6(0x9) = CONST 
    0x14e9: MSTORE v14dd, v14e6(0x9)
    0x14ea: v14ea(0x5075626c69635573650000000000000000000000000000000000000000000000) = CONST 
    0x150b: v150b(0x20) = CONST 
    0x150e: v150e = ADD v14dd, v150b(0x20)
    0x150f: MSTORE v150e, v14ea(0x5075626c69635573650000000000000000000000000000000000000000000000)
    0x1510: v1510 = MLOAD v14e1(0x40)
    0x1514: v1514 = MLOAD v14dd
    0x1516: v1516(0x20) = CONST 
    0x1518: v1518 = ADD v1516(0x20), v14dd
    0x18940: v18940(0x151d) = CONST 
    0x18960: JUMP v18940(0x151d)

    Begin block 0x151d
    prev=[0x14d9, 0x1526], succ=[0x1526, 0x153c]
    =================================
    0x151d_0x2: v151d_2 = PHI v1514, v152f
    0x151e: v151e(0x20) = CONST 
    0x1521: v1521 = LT v151d_2, v151e(0x20)
    0x1522: v1522(0x153c) = CONST 
    0x1525: JUMPI v1522(0x153c), v1521

    Begin block 0x1526
    prev=[0x151d], succ=[0x151d]
    =================================
    0x1526_0x0: v1526_0 = PHI v1518, v1537
    0x1526_0x1: v1526_1 = PHI v1510, v1535
    0x1526_0x2: v1526_2 = PHI v1514, v152f
    0x1527: v1527 = MLOAD v1526_0
    0x1529: MSTORE v1526_1, v1527
    0x152a: v152a(0x1f) = CONST 
    0x152c: v152c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v152a(0x1f)
    0x152f: v152f = ADD v1526_2, v152c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1531: v1531(0x20) = CONST 
    0x1535: v1535 = ADD v1531(0x20), v1526_1
    0x1537: v1537 = ADD v1531(0x20), v1526_0
    0x1538: v1538(0x151d) = CONST 
    0x153b: JUMP v1538(0x151d)

    Begin block 0x153c
    prev=[0x151d], succ=[0x158e, 0x15a1]
    =================================
    0x153c_0x0: v153c_0 = PHI v1518, v1537
    0x153c_0x1: v153c_1 = PHI v1510, v1535
    0x153c_0x2: v153c_2 = PHI v1514, v152f
    0x153d: v153d(0x1) = CONST 
    0x1540: v1540(0x20) = CONST 
    0x1542: v1542 = SUB v1540(0x20), v153c_2
    0x1543: v1543(0x100) = CONST 
    0x1546: v1546 = EXP v1543(0x100), v1542
    0x1547: v1547 = SUB v1546, v153d(0x1)
    0x1549: v1549 = NOT v1547
    0x154b: v154b = MLOAD v153c_0
    0x154c: v154c = AND v154b, v1549
    0x154f: v154f = MLOAD v153c_1
    0x1550: v1550 = AND v154f, v1547
    0x1551: v1551 = OR v1550, v154c
    0x1554: MSTORE v153c_1, v1551
    0x155b: v155b = ADD v1514, v1510
    0x155e: v155e(0x40) = CONST 
    0x1563: v1563 = MLOAD v155e(0x40)
    0x1567: v1567 = SUB v155b, v1563
    0x1569: v1569 = SHA3 v1563, v1567
    0x156c: v156c(0x40) = CONST 
    0x156e: v156e = MLOAD v156c(0x40)
    0x1575: CALLDATACOPY v156e, v423, v426
    0x1577: v1577 = ADD v156e, v426
    0x157f: v157f(0x40) = CONST 
    0x1581: v1581 = MLOAD v157f(0x40)
    0x1585: v1585 = SUB v1577, v1581
    0x1587: v1587 = SHA3 v1581, v1585
    0x1588: v1588 = EQ v1587, v1569
    0x1589: v1589 = ISZERO v1588
    0x158a: v158a(0x15a1) = CONST 
    0x158d: JUMPI v158a(0x15a1), v1589

    Begin block 0x158e
    prev=[0x153c], succ=[0x13fa]
    =================================
    0x158e: v158e(0x0) = CONST 
    0x1591: v1591 = SLOAD v158e(0x0)
    0x1592: v1592(0x2) = CONST 
    0x1596: v1596(0xff) = CONST 
    0x1598: v1598(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1596(0xff)
    0x1599: v1599 = AND v1598(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1591
    0x159a: v159a(0x1) = CONST 
    0x159d: v159d(0x13fa) = CONST 
    0x15a0: JUMP v159d(0x13fa)

    Begin block 0x15a1
    prev=[0x153c], succ=[]
    =================================
    0x15a2: v15a2(0x0) = CONST 
    0x15a5: REVERT v15a2(0x0), v15a2(0x0)

}

function balanceOf(address)() public {
    Begin block 0x42b
    prev=[], succ=[0x432, 0x436]
    =================================
    0x42c: v42c = CALLVALUE 
    0x42d: v42d = ISZERO v42c
    0x42e: v42e(0x436) = CONST 
    0x431: JUMPI v42e(0x436), v42d

    Begin block 0x432
    prev=[0x42b], succ=[]
    =================================
    0x432: v432(0x0) = CONST 
    0x435: REVERT v432(0x0), v432(0x0)

    Begin block 0x436
    prev=[0x42b], succ=[0x1600]
    =================================
    0x437: v437(0x46aea) = CONST 
    0x43a: v43a(0x1) = CONST 
    0x43c: v43c(0xa0) = CONST 
    0x43e: v43e(0x2) = CONST 
    0x440: v440(0x10000000000000000000000000000000000000000) = EXP v43e(0x2), v43c(0xa0)
    0x441: v441(0xffffffffffffffffffffffffffffffffffffffff) = SUB v440(0x10000000000000000000000000000000000000000), v43a(0x1)
    0x442: v442(0x4) = CONST 
    0x444: v444 = CALLDATALOAD v442(0x4)
    0x445: v445 = AND v444, v441(0xffffffffffffffffffffffffffffffffffffffff)
    0x446: v446(0x1600) = CONST 
    0x449: JUMP v446(0x1600)

    Begin block 0x1600
    prev=[0x436], succ=[0x46aea]
    =================================
    0x1601: v1601(0x1) = CONST 
    0x1603: v1603(0xa0) = CONST 
    0x1605: v1605(0x2) = CONST 
    0x1607: v1607(0x10000000000000000000000000000000000000000) = EXP v1605(0x2), v1603(0xa0)
    0x1608: v1608(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1607(0x10000000000000000000000000000000000000000), v1601(0x1)
    0x1609: v1609 = AND v1608(0xffffffffffffffffffffffffffffffffffffffff), v445
    0x160a: v160a(0x0) = CONST 
    0x160e: MSTORE v160a(0x0), v1609
    0x160f: v160f(0xd) = CONST 
    0x1611: v1611(0x20) = CONST 
    0x1613: MSTORE v1611(0x20), v160f(0xd)
    0x1614: v1614(0x40) = CONST 
    0x1617: v1617 = SHA3 v160a(0x0), v1614(0x40)
    0x1618: v1618 = SLOAD v1617
    0x161a: JUMP v437(0x46aea)

    Begin block 0x46aea
    prev=[0x1600], succ=[]
    =================================
    0x46aeb: v46aeb(0x40) = CONST 
    0x46aed: v46aed = MLOAD v46aeb(0x40)
    0x46af0: MSTORE v46aed, v1618
    0x46af1: v46af1(0x20) = CONST 
    0x46af3: v46af3 = ADD v46af1(0x20), v46aed
    0x46af4: v46af4(0x40) = CONST 
    0x46af6: v46af6 = MLOAD v46af4(0x40)
    0x46af9: v46af9 = SUB v46af3, v46af6
    0x46afb: RETURN v46af6, v46af9

}

function bank()() public {
    Begin block 0x44a
    prev=[], succ=[0x451, 0x455]
    =================================
    0x44b: v44b = CALLVALUE 
    0x44c: v44c = ISZERO v44b
    0x44d: v44d(0x455) = CONST 
    0x450: JUMPI v44d(0x455), v44c

    Begin block 0x451
    prev=[0x44a], succ=[]
    =================================
    0x451: v451(0x0) = CONST 
    0x454: REVERT v451(0x0), v451(0x0)

    Begin block 0x455
    prev=[0x44a], succ=[0x161b]
    =================================
    0x456: v456(0x46b1b) = CONST 
    0x459: v459(0x161b) = CONST 
    0x45c: JUMP v459(0x161b)

    Begin block 0x161b
    prev=[0x455], succ=[0x46b1b]
    =================================
    0x161c: v161c(0x5) = CONST 
    0x161e: v161e = SLOAD v161c(0x5)
    0x161f: v161f(0x1) = CONST 
    0x1621: v1621(0xa0) = CONST 
    0x1623: v1623(0x2) = CONST 
    0x1625: v1625(0x10000000000000000000000000000000000000000) = EXP v1623(0x2), v1621(0xa0)
    0x1626: v1626(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1625(0x10000000000000000000000000000000000000000), v161f(0x1)
    0x1627: v1627 = AND v1626(0xffffffffffffffffffffffffffffffffffffffff), v161e
    0x1629: JUMP v456(0x46b1b)

    Begin block 0x46b1b
    prev=[0x161b], succ=[]
    =================================
    0x46b1c: v46b1c(0x40) = CONST 
    0x46b1e: v46b1e = MLOAD v46b1c(0x40)
    0x46b1f: v46b1f(0x1) = CONST 
    0x46b21: v46b21(0xa0) = CONST 
    0x46b23: v46b23(0x2) = CONST 
    0x46b25: v46b25(0x10000000000000000000000000000000000000000) = EXP v46b23(0x2), v46b21(0xa0)
    0x46b26: v46b26(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46b25(0x10000000000000000000000000000000000000000), v46b1f(0x1)
    0x46b29: v46b29 = AND v1627, v46b26(0xffffffffffffffffffffffffffffffffffffffff)
    0x46b2b: MSTORE v46b1e, v46b29
    0x46b2c: v46b2c(0x20) = CONST 
    0x46b2e: v46b2e = ADD v46b2c(0x20), v46b1e
    0x46b2f: v46b2f(0x40) = CONST 
    0x46b31: v46b31 = MLOAD v46b2f(0x40)
    0x46b34: v46b34 = SUB v46b2e, v46b31
    0x46b36: RETURN v46b31, v46b34

}

function initContract()() public {
    Begin block 0x45d
    prev=[], succ=[0x464, 0x468]
    =================================
    0x45e: v45e = CALLVALUE 
    0x45f: v45f = ISZERO v45e
    0x460: v460(0x468) = CONST 
    0x463: JUMPI v460(0x468), v45f

    Begin block 0x464
    prev=[0x45d], succ=[]
    =================================
    0x464: v464(0x0) = CONST 
    0x467: REVERT v464(0x0), v464(0x0)

    Begin block 0x468
    prev=[0x45d], succ=[0x162a]
    =================================
    0x469: v469(0x46b56) = CONST 
    0x46c: v46c(0x162a) = CONST 
    0x46f: JUMP v46c(0x162a)

    Begin block 0x162a
    prev=[0x468], succ=[0x1644, 0x1648]
    =================================
    0x162b: v162b(0x3) = CONST 
    0x162d: v162d = SLOAD v162b(0x3)
    0x162e: v162e(0x0) = CONST 
    0x1631: v1631 = CALLER 
    0x1632: v1632(0x1) = CONST 
    0x1634: v1634(0xa0) = CONST 
    0x1636: v1636(0x2) = CONST 
    0x1638: v1638(0x10000000000000000000000000000000000000000) = EXP v1636(0x2), v1634(0xa0)
    0x1639: v1639(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1638(0x10000000000000000000000000000000000000000), v1632(0x1)
    0x163c: v163c = AND v1639(0xffffffffffffffffffffffffffffffffffffffff), v1631
    0x163e: v163e = AND v162d, v1639(0xffffffffffffffffffffffffffffffffffffffff)
    0x163f: v163f = EQ v163e, v163c
    0x1640: v1640(0x1648) = CONST 
    0x1643: JUMPI v1640(0x1648), v163f

    Begin block 0x1644
    prev=[0x162a], succ=[]
    =================================
    0x1644: v1644(0x0) = CONST 
    0x1647: REVERT v1644(0x0), v1644(0x0)

    Begin block 0x1648
    prev=[0x162a], succ=[0x1653, 0x165f]
    =================================
    0x1649: v1649(0x1) = CONST 
    0x164b: v164b = SLOAD v1649(0x1)
    0x164c: v164c = ISZERO v164b
    0x164e: v164e = ISZERO v164c
    0x164f: v164f(0x165f) = CONST 
    0x1652: JUMPI v164f(0x165f), v164e

    Begin block 0x1653
    prev=[0x1648], succ=[0x165f]
    =================================
    0x1654: v1654(0xb) = CONST 
    0x1656: v1656 = SLOAD v1654(0xb)
    0x1657: v1657(0x0) = CONST 
    0x1659: v1659(0xff) = CONST 
    0x165d: v165d = AND v1656, v1659(0xff)
    0x165e: v165e = GT v165d, v1657(0x0)
    0x19340: v19340(0x165f) = CONST 
    0x19360: JUMP v19340(0x165f)

    Begin block 0x165f
    prev=[0x1648, 0x1653], succ=[0x1666, 0x166a]
    =================================
    0x165f_0x0: v165f_0 = PHI v164c, v165e
    0x1660: v1660 = ISZERO v165f_0
    0x1661: v1661 = ISZERO v1660
    0x1662: v1662(0x166a) = CONST 
    0x1665: JUMPI v1662(0x166a), v1661

    Begin block 0x1666
    prev=[0x165f], succ=[]
    =================================
    0x1666: v1666(0x0) = CONST 
    0x1669: REVERT v1666(0x0), v1666(0x0)

    Begin block 0x166a
    prev=[0x165f], succ=[0x1686]
    =================================
    0x166b: v166b(0xb) = CONST 
    0x166d: v166d = SLOAD v166b(0xb)
    0x166e: v166e(0x1686) = CONST 
    0x1672: v1672(0x3e8) = CONST 
    0x1676: v1676(0xff) = CONST 
    0x1678: v1678 = AND v1676(0xff), v166d
    0x1679: v1679(0xa) = CONST 
    0x167b: v167b = EXP v1679(0xa), v1678
    0x167c: v167c(0xffffffff) = CONST 
    0x1681: v1681(0x1d83) = CONST 
    0x1684: v1684(0x1d83) = AND v1681(0x1d83), v167c(0xffffffff)
    0x1685: v1685_0 = CALLPRIVATE v1684(0x1d83), v167b, v1672(0x3e8), v166e(0x1686)

    Begin block 0x1686
    prev=[0x166a], succ=[0x16a7]
    =================================
    0x1687: v1687(0x1) = CONST 
    0x1689: SSTORE v1687(0x1), v1685_0
    0x168a: v168a(0xb) = CONST 
    0x168c: v168c = SLOAD v168a(0xb)
    0x168d: v168d(0x16a7) = CONST 
    0x1691: v1691(0x5f5e100) = CONST 
    0x1697: v1697(0xff) = CONST 
    0x1699: v1699 = AND v1697(0xff), v168c
    0x169a: v169a(0xa) = CONST 
    0x169c: v169c = EXP v169a(0xa), v1699
    0x169d: v169d(0xffffffff) = CONST 
    0x16a2: v16a2(0x1d83) = CONST 
    0x16a5: v16a5(0x1d83) = AND v16a2(0x1d83), v169d(0xffffffff)
    0x16a6: v16a6_0 = CALLPRIVATE v16a5(0x1d83), v169c, v1691(0x5f5e100), v168d(0x16a7)

    Begin block 0x16a7
    prev=[0x1686], succ=[0x5b9f6]
    =================================
    0x16a8: v16a8(0x7) = CONST 
    0x16ac: SSTORE v16a8(0x7), v16a6_0
    0x16ad: v16ad(0x16c4) = CONST 
    0x16b1: v16b1(0x64) = CONST 
    0x16b4: v16b4(0x5b9f6) = CONST 
    0x16b8: v16b8(0x46) = CONST 
    0x16ba: v16ba(0xffffffff) = CONST 
    0x16bf: v16bf(0x1d83) = CONST 
    0x16c2: v16c2(0x1d83) = AND v16bf(0x1d83), v16ba(0xffffffff)
    0x16c3: v16c3_0 = CALLPRIVATE v16c2(0x1d83), v16b8(0x46), v16a6_0, v16b4(0x5b9f6)

    Begin block 0x5b9f6
    prev=[0x16a7], succ=[0x16c4]
    =================================
    0x5b9f8: v5b9f8(0xffffffff) = CONST 
    0x5b9fd: v5b9fd(0x1dae) = CONST 
    0x5ba00: v5ba00(0x1dae) = AND v5b9fd(0x1dae), v5b9f8(0xffffffff)
    0x5ba01: v5ba01_0 = CALLPRIVATE v5ba00(0x1dae), v16b1(0x64), v16c3_0, v16ad(0x16c4)

    Begin block 0x16c4
    prev=[0x5b9f6], succ=[0x16f1]
    =================================
    0x16c5: v16c5(0x1) = CONST 
    0x16c7: v16c7(0xa0) = CONST 
    0x16c9: v16c9(0x2) = CONST 
    0x16cb: v16cb(0x10000000000000000000000000000000000000000) = EXP v16c9(0x2), v16c7(0xa0)
    0x16cc: v16cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16cb(0x10000000000000000000000000000000000000000), v16c5(0x1)
    0x16cd: v16cd = CALLER 
    0x16ce: v16ce = AND v16cd, v16cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x16cf: v16cf(0x0) = CONST 
    0x16d3: MSTORE v16cf(0x0), v16ce
    0x16d4: v16d4(0xd) = CONST 
    0x16d6: v16d6(0x20) = CONST 
    0x16d8: MSTORE v16d6(0x20), v16d4(0xd)
    0x16d9: v16d9(0x40) = CONST 
    0x16dc: v16dc = SHA3 v16cf(0x0), v16d9(0x40)
    0x16df: SSTORE v16dc, v5ba01_0
    0x16e0: v16e0(0x7) = CONST 
    0x16e2: v16e2 = SLOAD v16e0(0x7)
    0x16e3: v16e3(0x16f1) = CONST 
    0x16e7: v16e7(0xffffffff) = CONST 
    0x16ec: v16ec(0x1d2c) = CONST 
    0x16ef: v16ef(0x1d2c) = AND v16ec(0x1d2c), v16e7(0xffffffff)
    0x16f0: v16f0_0 = CALLPRIVATE v16ef(0x1d2c), v5ba01_0, v16e2, v16e3(0x16f1)

    Begin block 0x16f1
    prev=[0x16c4], succ=[0x46b56]
    =================================
    0x16f2: v16f2(0x1) = CONST 
    0x16f4: v16f4(0xa0) = CONST 
    0x16f6: v16f6(0x2) = CONST 
    0x16f8: v16f8(0x10000000000000000000000000000000000000000) = EXP v16f6(0x2), v16f4(0xa0)
    0x16f9: v16f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f8(0x10000000000000000000000000000000000000000), v16f2(0x1)
    0x16fa: v16fa = ADDRESS 
    0x16fc: v16fc = AND v16f9(0xffffffffffffffffffffffffffffffffffffffff), v16fa
    0x16fd: v16fd(0x0) = CONST 
    0x1701: MSTORE v16fd(0x0), v16fc
    0x1702: v1702(0xd) = CONST 
    0x1704: v1704(0x20) = CONST 
    0x1708: MSTORE v1704(0x20), v1702(0xd)
    0x1709: v1709(0x40) = CONST 
    0x170d: v170d = SHA3 v16fd(0x0), v1709(0x40)
    0x1710: SSTORE v170d, v16f0_0
    0x1711: v1711(0xc) = CONST 
    0x1714: MSTORE v1704(0x20), v1711(0xc)
    0x1717: v1717 = SHA3 v16fd(0x0), v1709(0x40)
    0x1718: v1718(0x3) = CONST 
    0x171a: v171a = SLOAD v1718(0x3)
    0x171d: v171d = AND v16f9(0xffffffffffffffffffffffffffffffffffffffff), v171a
    0x171f: MSTORE v16fd(0x0), v171d
    0x1722: MSTORE v1704(0x20), v1717
    0x1723: v1723 = SHA3 v16fd(0x0), v1709(0x40)
    0x1724: SSTORE v1723, v16f0_0
    0x1726: v1726(0x1) = CONST 
    0x1729: JUMP v469(0x46b56)

    Begin block 0x46b56
    prev=[0x16f1], succ=[]
    =================================
    0x46b57: v46b57(0x40) = CONST 
    0x46b59: v46b59 = MLOAD v46b57(0x40)
    0x46b5b: v46b5b = ISZERO v1726(0x1)
    0x46b5c: v46b5c = ISZERO v46b5b
    0x46b5e: MSTORE v46b59, v46b5c
    0x46b5f: v46b5f(0x20) = CONST 
    0x46b61: v46b61 = ADD v46b5f(0x20), v46b59
    0x46b62: v46b62(0x40) = CONST 
    0x46b64: v46b64 = MLOAD v46b62(0x40)
    0x46b67: v46b67 = SUB v46b61, v46b64
    0x46b69: RETURN v46b64, v46b67

}

function symbol()() public {
    Begin block 0x470
    prev=[], succ=[0x477, 0x47b]
    =================================
    0x471: v471 = CALLVALUE 
    0x472: v472 = ISZERO v471
    0x473: v473(0x47b) = CONST 
    0x476: JUMPI v473(0x47b), v472

    Begin block 0x477
    prev=[0x470], succ=[]
    =================================
    0x477: v477(0x0) = CONST 
    0x47a: REVERT v477(0x0), v477(0x0)

    Begin block 0x47b
    prev=[0x470], succ=[0x46b89]
    =================================
    0x47c: v47c(0x46b89) = CONST 
    0x47f: v47f(0x172a) = CONST 
    0x482: v482_0 = CALLPRIVATE v47f(0x172a), v47c(0x46b89)

    Begin block 0x46b89
    prev=[0x47b], succ=[0x1c90x470]
    =================================
    0x46b8a: v46b8a(0x40) = CONST 
    0x46b8c: v46b8c = MLOAD v46b8a(0x40)
    0x46b8d: v46b8d(0x20) = CONST 
    0x46b91: MSTORE v46b8c, v46b8d(0x20)
    0x46b95: v46b95 = ADD v46b8c, v46b8d(0x20)
    0x46b99: v46b99 = MLOAD v482_0
    0x46b9b: MSTORE v46b95, v46b99
    0x46b9c: v46b9c(0x20) = CONST 
    0x46b9e: v46b9e = ADD v46b9c(0x20), v46b95
    0x46ba2: v46ba2 = MLOAD v482_0
    0x46ba4: v46ba4(0x20) = CONST 
    0x46ba6: v46ba6 = ADD v46ba4(0x20), v482_0
    0x46bab: v46bab(0x0) = CONST 
    0x4a924: v4a924(0x1c9) = CONST 
    0x4a944: JUMP v4a924(0x1c9)

    Begin block 0x1c90x470
    prev=[0x46b89, 0x1d20x470], succ=[0x1e10x470, 0x1d20x470]
    =================================
    0x1c90x470_0x0: v1c9470_0 = PHI v46bab(0x0), v4701dc
    0x1cc0x470: v4701cc = LT v1c9470_0, v46ba2
    0x1cd0x470: v4701cd = ISZERO v4701cc
    0x1ce0x470: v4701ce(0x1e1) = CONST 
    0x1d10x470: JUMPI v4701ce(0x1e1), v4701cd

    Begin block 0x1e10x470
    prev=[0x1c90x470], succ=[0x1f50x470, 0x20e0x470]
    =================================
    0x1ea0x470: v4701ea = ADD v46ba2, v46b9e
    0x1ec0x470: v4701ec(0x1f) = CONST 
    0x1ee0x470: v4701ee = AND v4701ec(0x1f), v46ba2
    0x1f00x470: v4701f0 = ISZERO v4701ee
    0x1f10x470: v4701f1(0x20e) = CONST 
    0x1f40x470: JUMPI v4701f1(0x20e), v4701f0

    Begin block 0x1f50x470
    prev=[0x1e10x470], succ=[0x20e0x470]
    =================================
    0x1f70x470: v4701f7 = SUB v4701ea, v4701ee
    0x1f90x470: v4701f9 = MLOAD v4701f7
    0x1fa0x470: v4701fa(0x1) = CONST 
    0x1fd0x470: v4701fd(0x20) = CONST 
    0x1ff0x470: v4701ff = SUB v4701fd(0x20), v4701ee
    0x2000x470: v470200(0x100) = CONST 
    0x2030x470: v470203 = EXP v470200(0x100), v4701ff
    0x2040x470: v470204 = SUB v470203, v4701fa(0x1)
    0x2050x470: v470205 = NOT v470204
    0x2060x470: v470206 = AND v470205, v4701f9
    0x2080x470: MSTORE v4701f7, v470206
    0x2090x470: v470209(0x20) = CONST 
    0x20b0x470: v47020b = ADD v470209(0x20), v4701f7
    0x49400x470: v4704940(0x20e) = CONST 
    0x49600x470: JUMP v4704940(0x20e)

    Begin block 0x20e0x470
    prev=[0x1e10x470, 0x1f50x470], succ=[]
    =================================
    0x20e0x470_0x1: v20e470_1 = PHI v47020b, v4701ea
    0x2140x470: v470214(0x40) = CONST 
    0x2160x470: v470216 = MLOAD v470214(0x40)
    0x2190x470: v470219 = SUB v20e470_1, v470216
    0x21b0x470: RETURN v470216, v470219

    Begin block 0x1d20x470
    prev=[0x1c90x470], succ=[0x1c90x470]
    =================================
    0x1d20x470_0x0: v1d2470_0 = PHI v46bab(0x0), v4701dc
    0x1d40x470: v4701d4 = ADD v46ba6, v1d2470_0
    0x1d50x470: v4701d5 = MLOAD v4701d4
    0x1d80x470: v4701d8 = ADD v1d2470_0, v46b9e
    0x1d90x470: MSTORE v4701d8, v4701d5
    0x1da0x470: v4701da(0x20) = CONST 
    0x1dc0x470: v4701dc = ADD v4701da(0x20), v1d2470_0
    0x1dd0x470: v4701dd(0x1c9) = CONST 
    0x1e00x470: JUMP v4701dd(0x1c9)

}

function transfer(address,uint256)() public {
    Begin block 0x483
    prev=[], succ=[0x48a, 0x48e]
    =================================
    0x484: v484 = CALLVALUE 
    0x485: v485 = ISZERO v484
    0x486: v486(0x48e) = CONST 
    0x489: JUMPI v486(0x48e), v485

    Begin block 0x48a
    prev=[0x483], succ=[]
    =================================
    0x48a: v48a(0x0) = CONST 
    0x48d: REVERT v48a(0x0), v48a(0x0)

    Begin block 0x48e
    prev=[0x483], succ=[0x179d]
    =================================
    0x48f: v48f(0x4a964) = CONST 
    0x492: v492(0x1) = CONST 
    0x494: v494(0xa0) = CONST 
    0x496: v496(0x2) = CONST 
    0x498: v498(0x10000000000000000000000000000000000000000) = EXP v496(0x2), v494(0xa0)
    0x499: v499(0xffffffffffffffffffffffffffffffffffffffff) = SUB v498(0x10000000000000000000000000000000000000000), v492(0x1)
    0x49a: v49a(0x4) = CONST 
    0x49c: v49c = CALLDATALOAD v49a(0x4)
    0x49d: v49d = AND v49c, v499(0xffffffffffffffffffffffffffffffffffffffff)
    0x49e: v49e(0x24) = CONST 
    0x4a0: v4a0 = CALLDATALOAD v49e(0x24)
    0x4a1: v4a1(0x179d) = CONST 
    0x4a4: JUMP v4a1(0x179d)

    Begin block 0x179d
    prev=[0x48e], succ=[0x17bb, 0x17da]
    =================================
    0x179e: v179e(0x3) = CONST 
    0x17a0: v17a0 = SLOAD v179e(0x3)
    0x17a1: v17a1(0x0) = CONST 
    0x17a4: v17a4(0x2) = CONST 
    0x17a7: v17a7 = CALLER 
    0x17a8: v17a8(0x1) = CONST 
    0x17aa: v17aa(0xa0) = CONST 
    0x17ac: v17ac(0x2) = CONST 
    0x17ae: v17ae(0x10000000000000000000000000000000000000000) = EXP v17ac(0x2), v17aa(0xa0)
    0x17af: v17af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17ae(0x10000000000000000000000000000000000000000), v17a8(0x1)
    0x17b2: v17b2 = AND v17af(0xffffffffffffffffffffffffffffffffffffffff), v17a7
    0x17b4: v17b4 = AND v17a0, v17af(0xffffffffffffffffffffffffffffffffffffffff)
    0x17b5: v17b5 = EQ v17b4, v17b2
    0x17b7: v17b7(0x17da) = CONST 
    0x17ba: JUMPI v17b7(0x17da), v17b5

    Begin block 0x17bb
    prev=[0x179d], succ=[0x17c6, 0x17c7]
    =================================
    0x17bd: v17bd(0x2) = CONST 
    0x17c0: v17c0 = GT v17a4(0x2), v17bd(0x2)
    0x17c1: v17c1 = ISZERO v17c0
    0x17c2: v17c2(0x17c7) = CONST 
    0x17c5: JUMPI v17c2(0x17c7), v17c1

    Begin block 0x17c6
    prev=[0x17bb], succ=[]
    =================================
    0x17c6: THROW 

    Begin block 0x17c7
    prev=[0x17bb], succ=[0x17d7, 0x17d8]
    =================================
    0x17c8: v17c8(0x0) = CONST 
    0x17ca: v17ca = SLOAD v17c8(0x0)
    0x17cb: v17cb(0xff) = CONST 
    0x17cd: v17cd = AND v17cb(0xff), v17ca
    0x17ce: v17ce(0x2) = CONST 
    0x17d1: v17d1 = GT v17cd, v17ce(0x2)
    0x17d2: v17d2 = ISZERO v17d1
    0x17d3: v17d3(0x17d8) = CONST 
    0x17d6: JUMPI v17d3(0x17d8), v17d2

    Begin block 0x17d7
    prev=[0x17c7], succ=[]
    =================================
    0x17d7: THROW 

    Begin block 0x17d8
    prev=[0x17c7], succ=[0x17da]
    =================================
    0x17d9: v17d9 = EQ v17cd, v17a4(0x2)
    0x19d40: v19d40(0x17da) = CONST 
    0x19d60: JUMP v19d40(0x17da)

    Begin block 0x17da
    prev=[0x179d, 0x17d8], succ=[0x17e1, 0x17e5]
    =================================
    0x17da_0x0: v17da_0 = PHI v17b5, v17d9
    0x17db: v17db = ISZERO v17da_0
    0x17dc: v17dc = ISZERO v17db
    0x17dd: v17dd(0x17e5) = CONST 
    0x17e0: JUMPI v17dd(0x17e5), v17dc

    Begin block 0x17e1
    prev=[0x17da], succ=[]
    =================================
    0x17e1: v17e1(0x0) = CONST 
    0x17e4: REVERT v17e1(0x0), v17e1(0x0)

    Begin block 0x17e5
    prev=[0x17da], succ=[0x17f9, 0x1810]
    =================================
    0x17e7: v17e7(0x1) = CONST 
    0x17e9: v17e9(0xa0) = CONST 
    0x17eb: v17eb(0x2) = CONST 
    0x17ed: v17ed(0x10000000000000000000000000000000000000000) = EXP v17eb(0x2), v17e9(0xa0)
    0x17ee: v17ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17ed(0x10000000000000000000000000000000000000000), v17e7(0x1)
    0x17f0: v17f0 = AND v49d, v17ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x17f1: v17f1 = ISZERO v17f0
    0x17f3: v17f3 = ISZERO v17f1
    0x17f5: v17f5(0x1810) = CONST 
    0x17f8: JUMPI v17f5(0x1810), v17f1

    Begin block 0x17f9
    prev=[0x17e5], succ=[0x1810]
    =================================
    0x17fa: v17fa = ADDRESS 
    0x17fb: v17fb(0x1) = CONST 
    0x17fd: v17fd(0xa0) = CONST 
    0x17ff: v17ff(0x2) = CONST 
    0x1801: v1801(0x10000000000000000000000000000000000000000) = EXP v17ff(0x2), v17fd(0xa0)
    0x1802: v1802(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1801(0x10000000000000000000000000000000000000000), v17fb(0x1)
    0x1803: v1803 = AND v1802(0xffffffffffffffffffffffffffffffffffffffff), v17fa
    0x1805: v1805(0x1) = CONST 
    0x1807: v1807(0xa0) = CONST 
    0x1809: v1809(0x2) = CONST 
    0x180b: v180b(0x10000000000000000000000000000000000000000) = EXP v1809(0x2), v1807(0xa0)
    0x180c: v180c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v180b(0x10000000000000000000000000000000000000000), v1805(0x1)
    0x180d: v180d = AND v180c(0xffffffffffffffffffffffffffffffffffffffff), v49d
    0x180e: v180e = EQ v180d, v1803
    0x180f: v180f = ISZERO v180e
    0x1a740: v1a740(0x1810) = CONST 
    0x1a760: JUMP v1a740(0x1810)

    Begin block 0x1810
    prev=[0x17e5, 0x17f9], succ=[0x1817, 0x181b]
    =================================
    0x1810_0x0: v1810_0 = PHI v17f3, v180f
    0x1811: v1811 = ISZERO v1810_0
    0x1812: v1812 = ISZERO v1811
    0x1813: v1813(0x181b) = CONST 
    0x1816: JUMPI v1813(0x181b), v1812

    Begin block 0x1817
    prev=[0x1810], succ=[]
    =================================
    0x1817: v1817(0x0) = CONST 
    0x181a: REVERT v1817(0x0), v1817(0x0)

    Begin block 0x181b
    prev=[0x1810], succ=[0x1844]
    =================================
    0x181c: v181c(0x1) = CONST 
    0x181e: v181e(0xa0) = CONST 
    0x1820: v1820(0x2) = CONST 
    0x1822: v1822(0x10000000000000000000000000000000000000000) = EXP v1820(0x2), v181e(0xa0)
    0x1823: v1823(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1822(0x10000000000000000000000000000000000000000), v181c(0x1)
    0x1824: v1824 = CALLER 
    0x1825: v1825 = AND v1824, v1823(0xffffffffffffffffffffffffffffffffffffffff)
    0x1826: v1826(0x0) = CONST 
    0x182a: MSTORE v1826(0x0), v1825
    0x182b: v182b(0xd) = CONST 
    0x182d: v182d(0x20) = CONST 
    0x182f: MSTORE v182d(0x20), v182b(0xd)
    0x1830: v1830(0x40) = CONST 
    0x1833: v1833 = SHA3 v1826(0x0), v1830(0x40)
    0x1834: v1834 = SLOAD v1833
    0x1835: v1835(0x1844) = CONST 
    0x183a: v183a(0xffffffff) = CONST 
    0x183f: v183f(0x1d2c) = CONST 
    0x1842: v1842(0x1d2c) = AND v183f(0x1d2c), v183a(0xffffffff)
    0x1843: v1843_0 = CALLPRIVATE v1842(0x1d2c), v4a0, v1834, v1835(0x1844)

    Begin block 0x1844
    prev=[0x181b], succ=[0x1879]
    =================================
    0x1845: v1845(0x1) = CONST 
    0x1847: v1847(0xa0) = CONST 
    0x1849: v1849(0x2) = CONST 
    0x184b: v184b(0x10000000000000000000000000000000000000000) = EXP v1849(0x2), v1847(0xa0)
    0x184c: v184c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v184b(0x10000000000000000000000000000000000000000), v1845(0x1)
    0x184d: v184d = CALLER 
    0x184f: v184f = AND v184c(0xffffffffffffffffffffffffffffffffffffffff), v184d
    0x1850: v1850(0x0) = CONST 
    0x1854: MSTORE v1850(0x0), v184f
    0x1855: v1855(0xd) = CONST 
    0x1857: v1857(0x20) = CONST 
    0x1859: MSTORE v1857(0x20), v1855(0xd)
    0x185a: v185a(0x40) = CONST 
    0x185e: v185e = SHA3 v1850(0x0), v185a(0x40)
    0x1862: SSTORE v185e, v1843_0
    0x1865: v1865 = AND v49d, v184c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1867: MSTORE v1850(0x0), v1865
    0x1868: v1868 = SHA3 v1850(0x0), v185a(0x40)
    0x1869: v1869 = SLOAD v1868
    0x186a: v186a(0x1879) = CONST 
    0x186f: v186f(0xffffffff) = CONST 
    0x1874: v1874(0x1d69) = CONST 
    0x1877: v1877(0x1d69) = AND v1874(0x1d69), v186f(0xffffffff)
    0x1878: v1878_0 = CALLPRIVATE v1877(0x1d69), v4a0, v1869, v186a(0x1879)

    Begin block 0x1879
    prev=[0x1844], succ=[0x4a964]
    =================================
    0x187a: v187a(0x1) = CONST 
    0x187c: v187c(0xa0) = CONST 
    0x187e: v187e(0x2) = CONST 
    0x1880: v1880(0x10000000000000000000000000000000000000000) = EXP v187e(0x2), v187c(0xa0)
    0x1881: v1881(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1880(0x10000000000000000000000000000000000000000), v187a(0x1)
    0x1884: v1884 = AND v49d, v1881(0xffffffffffffffffffffffffffffffffffffffff)
    0x1885: v1885(0x0) = CONST 
    0x1889: MSTORE v1885(0x0), v1884
    0x188a: v188a(0xd) = CONST 
    0x188c: v188c(0x20) = CONST 
    0x188e: MSTORE v188c(0x20), v188a(0xd)
    0x188f: v188f(0x40) = CONST 
    0x1894: v1894 = SHA3 v1885(0x0), v188f(0x40)
    0x1898: SSTORE v1894, v1878_0
    0x189a: v189a = CALLER 
    0x189d: v189d = AND v1881(0xffffffffffffffffffffffffffffffffffffffff), v189a
    0x189f: v189f(0x0) = CONST 
    0x18a2: v18a2 = MLOAD v189f(0x0)
    0x18a3: v18a3(0x20) = CONST 
    0x18a5: v18a5(0x1f58) = CONST 
    0x18ad: MSTORE v189f(0x0), v18a2
    0x18b1: v18b1 = MLOAD v188f(0x40)
    0x18b4: MSTORE v18b1, v4a0
    0x18b5: v18b5(0x20) = CONST 
    0x18b7: v18b7 = ADD v18b5(0x20), v18b1
    0x18b8: v18b8(0x40) = CONST 
    0x18ba: v18ba = MLOAD v18b8(0x40)
    0x18bd: v18bd = SUB v18b7, v18ba
    0x18bf: LOG3 v18ba, v18bd, v17df66(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v189d, v1884
    0x18c1: v18c1(0x1) = CONST 
    0x18c9: JUMP v48f(0x4a964)
    0x17df66: v17df66(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x4a964
    prev=[0x1879], succ=[]
    =================================
    0x4a965: v4a965(0x40) = CONST 
    0x4a967: v4a967 = MLOAD v4a965(0x40)
    0x4a969: v4a969 = ISZERO v18c1(0x1)
    0x4a96a: v4a96a = ISZERO v4a969
    0x4a96c: MSTORE v4a967, v4a96a
    0x4a96d: v4a96d(0x20) = CONST 
    0x4a96f: v4a96f = ADD v4a96d(0x20), v4a967
    0x4a970: v4a970(0x40) = CONST 
    0x4a972: v4a972 = MLOAD v4a970(0x40)
    0x4a975: v4a975 = SUB v4a96f, v4a972
    0x4a977: RETURN v4a972, v4a975

}

function firstEntranceToSaleStateUNIX()() public {
    Begin block 0x4a5
    prev=[], succ=[0x4ac, 0x4b0]
    =================================
    0x4a6: v4a6 = CALLVALUE 
    0x4a7: v4a7 = ISZERO v4a6
    0x4a8: v4a8(0x4b0) = CONST 
    0x4ab: JUMPI v4a8(0x4b0), v4a7

    Begin block 0x4ac
    prev=[0x4a5], succ=[]
    =================================
    0x4ac: v4ac(0x0) = CONST 
    0x4af: REVERT v4ac(0x0), v4ac(0x0)

    Begin block 0x4b0
    prev=[0x4a5], succ=[0x18ca]
    =================================
    0x4b1: v4b1(0x4a997) = CONST 
    0x4b4: v4b4(0x18ca) = CONST 
    0x4b7: JUMP v4b4(0x18ca)

    Begin block 0x18ca
    prev=[0x4b0], succ=[0x4a997]
    =================================
    0x18cb: v18cb(0x2) = CONST 
    0x18cd: v18cd = SLOAD v18cb(0x2)
    0x18cf: JUMP v4b1(0x4a997)

    Begin block 0x4a997
    prev=[0x18ca], succ=[]
    =================================
    0x4a998: v4a998(0x40) = CONST 
    0x4a99a: v4a99a = MLOAD v4a998(0x40)
    0x4a99d: MSTORE v4a99a, v18cd
    0x4a99e: v4a99e(0x20) = CONST 
    0x4a9a0: v4a9a0 = ADD v4a99e(0x20), v4a99a
    0x4a9a1: v4a9a1(0x40) = CONST 
    0x4a9a3: v4a9a3 = MLOAD v4a9a1(0x40)
    0x4a9a6: v4a9a6 = SUB v4a9a0, v4a9a3
    0x4a9a8: RETURN v4a9a3, v4a9a6

}

function state()() public {
    Begin block 0x4b8
    prev=[], succ=[0x4bf, 0x4c3]
    =================================
    0x4b9: v4b9 = CALLVALUE 
    0x4ba: v4ba = ISZERO v4b9
    0x4bb: v4bb(0x4c3) = CONST 
    0x4be: JUMPI v4bb(0x4c3), v4ba

    Begin block 0x4bf
    prev=[0x4b8], succ=[]
    =================================
    0x4bf: v4bf(0x0) = CONST 
    0x4c2: REVERT v4bf(0x0), v4bf(0x0)

    Begin block 0x4c3
    prev=[0x4b8], succ=[0x4a9c8]
    =================================
    0x4c4: v4c4(0x4a9c8) = CONST 
    0x4c7: v4c7(0x18d0) = CONST 
    0x4ca: v4ca_0 = CALLPRIVATE v4c7(0x18d0), v4c4(0x4a9c8)

    Begin block 0x4a9c8
    prev=[0x4c3], succ=[0x1c90x4b8]
    =================================
    0x4a9c9: v4a9c9(0x40) = CONST 
    0x4a9cb: v4a9cb = MLOAD v4a9c9(0x40)
    0x4a9cc: v4a9cc(0x20) = CONST 
    0x4a9d0: MSTORE v4a9cb, v4a9cc(0x20)
    0x4a9d4: v4a9d4 = ADD v4a9cb, v4a9cc(0x20)
    0x4a9d8: v4a9d8 = MLOAD v4ca_0
    0x4a9da: MSTORE v4a9d4, v4a9d8
    0x4a9db: v4a9db(0x20) = CONST 
    0x4a9dd: v4a9dd = ADD v4a9db(0x20), v4a9d4
    0x4a9e1: v4a9e1 = MLOAD v4ca_0
    0x4a9e3: v4a9e3(0x20) = CONST 
    0x4a9e5: v4a9e5 = ADD v4a9e3(0x20), v4ca_0
    0x4a9ea: v4a9ea(0x0) = CONST 
    0x4e763: v4e763(0x1c9) = CONST 
    0x4e783: JUMP v4e763(0x1c9)

    Begin block 0x1c90x4b8
    prev=[0x4a9c8, 0x1d20x4b8], succ=[0x1d20x4b8, 0x1e10x4b8]
    =================================
    0x1c90x4b8_0x0: v1c94b8_0 = PHI v4a9ea(0x0), v4b81dc
    0x1cc0x4b8: v4b81cc = LT v1c94b8_0, v4a9e1
    0x1cd0x4b8: v4b81cd = ISZERO v4b81cc
    0x1ce0x4b8: v4b81ce(0x1e1) = CONST 
    0x1d10x4b8: JUMPI v4b81ce(0x1e1), v4b81cd

    Begin block 0x1d20x4b8
    prev=[0x1c90x4b8], succ=[0x1c90x4b8]
    =================================
    0x1d20x4b8_0x0: v1d24b8_0 = PHI v4a9ea(0x0), v4b81dc
    0x1d40x4b8: v4b81d4 = ADD v4a9e5, v1d24b8_0
    0x1d50x4b8: v4b81d5 = MLOAD v4b81d4
    0x1d80x4b8: v4b81d8 = ADD v1d24b8_0, v4a9dd
    0x1d90x4b8: MSTORE v4b81d8, v4b81d5
    0x1da0x4b8: v4b81da(0x20) = CONST 
    0x1dc0x4b8: v4b81dc = ADD v4b81da(0x20), v1d24b8_0
    0x1dd0x4b8: v4b81dd(0x1c9) = CONST 
    0x1e00x4b8: JUMP v4b81dd(0x1c9)

    Begin block 0x1e10x4b8
    prev=[0x1c90x4b8], succ=[0x20e0x4b8, 0x1f50x4b8]
    =================================
    0x1ea0x4b8: v4b81ea = ADD v4a9e1, v4a9dd
    0x1ec0x4b8: v4b81ec(0x1f) = CONST 
    0x1ee0x4b8: v4b81ee = AND v4b81ec(0x1f), v4a9e1
    0x1f00x4b8: v4b81f0 = ISZERO v4b81ee
    0x1f10x4b8: v4b81f1(0x20e) = CONST 
    0x1f40x4b8: JUMPI v4b81f1(0x20e), v4b81f0

    Begin block 0x20e0x4b8
    prev=[0x1e10x4b8, 0x1f50x4b8], succ=[]
    =================================
    0x20e0x4b8_0x1: v20e4b8_1 = PHI v4b820b, v4b81ea
    0x2140x4b8: v4b8214(0x40) = CONST 
    0x2160x4b8: v4b8216 = MLOAD v4b8214(0x40)
    0x2190x4b8: v4b8219 = SUB v20e4b8_1, v4b8216
    0x21b0x4b8: RETURN v4b8216, v4b8219

    Begin block 0x1f50x4b8
    prev=[0x1e10x4b8], succ=[0x20e0x4b8]
    =================================
    0x1f70x4b8: v4b81f7 = SUB v4b81ea, v4b81ee
    0x1f90x4b8: v4b81f9 = MLOAD v4b81f7
    0x1fa0x4b8: v4b81fa(0x1) = CONST 
    0x1fd0x4b8: v4b81fd(0x20) = CONST 
    0x1ff0x4b8: v4b81ff = SUB v4b81fd(0x20), v4b81ee
    0x2000x4b8: v4b8200(0x100) = CONST 
    0x2030x4b8: v4b8203 = EXP v4b8200(0x100), v4b81ff
    0x2040x4b8: v4b8204 = SUB v4b8203, v4b81fa(0x1)
    0x2050x4b8: v4b8205 = NOT v4b8204
    0x2060x4b8: v4b8206 = AND v4b8205, v4b81f9
    0x2080x4b8: MSTORE v4b81f7, v4b8206
    0x2090x4b8: v4b8209(0x20) = CONST 
    0x20b0x4b8: v4b820b = ADD v4b8209(0x20), v4b81f7
    0x49400x4b8: v4b84940(0x20e) = CONST 
    0x49600x4b8: JUMP v4b84940(0x20e)

}

function increaseApproval(address,uint256)() public {
    Begin block 0x4cb
    prev=[], succ=[0x4d2, 0x4d6]
    =================================
    0x4cc: v4cc = CALLVALUE 
    0x4cd: v4cd = ISZERO v4cc
    0x4ce: v4ce(0x4d6) = CONST 
    0x4d1: JUMPI v4ce(0x4d6), v4cd

    Begin block 0x4d2
    prev=[0x4cb], succ=[]
    =================================
    0x4d2: v4d2(0x0) = CONST 
    0x4d5: REVERT v4d2(0x0), v4d2(0x0)

    Begin block 0x4d6
    prev=[0x4cb], succ=[0x19d1]
    =================================
    0x4d7: v4d7(0x4e7a3) = CONST 
    0x4da: v4da(0x1) = CONST 
    0x4dc: v4dc(0xa0) = CONST 
    0x4de: v4de(0x2) = CONST 
    0x4e0: v4e0(0x10000000000000000000000000000000000000000) = EXP v4de(0x2), v4dc(0xa0)
    0x4e1: v4e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e0(0x10000000000000000000000000000000000000000), v4da(0x1)
    0x4e2: v4e2(0x4) = CONST 
    0x4e4: v4e4 = CALLDATALOAD v4e2(0x4)
    0x4e5: v4e5 = AND v4e4, v4e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e6: v4e6(0x24) = CONST 
    0x4e8: v4e8 = CALLDATALOAD v4e6(0x24)
    0x4e9: v4e9(0x19d1) = CONST 
    0x4ec: JUMP v4e9(0x19d1)

    Begin block 0x19d1
    prev=[0x4d6], succ=[0x19ef, 0x1a0e]
    =================================
    0x19d2: v19d2(0x3) = CONST 
    0x19d4: v19d4 = SLOAD v19d2(0x3)
    0x19d5: v19d5(0x0) = CONST 
    0x19d8: v19d8(0x2) = CONST 
    0x19db: v19db = CALLER 
    0x19dc: v19dc(0x1) = CONST 
    0x19de: v19de(0xa0) = CONST 
    0x19e0: v19e0(0x2) = CONST 
    0x19e2: v19e2(0x10000000000000000000000000000000000000000) = EXP v19e0(0x2), v19de(0xa0)
    0x19e3: v19e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19e2(0x10000000000000000000000000000000000000000), v19dc(0x1)
    0x19e6: v19e6 = AND v19e3(0xffffffffffffffffffffffffffffffffffffffff), v19db
    0x19e8: v19e8 = AND v19d4, v19e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x19e9: v19e9 = EQ v19e8, v19e6
    0x19eb: v19eb(0x1a0e) = CONST 
    0x19ee: JUMPI v19eb(0x1a0e), v19e9

    Begin block 0x19ef
    prev=[0x19d1], succ=[0x19fa, 0x19fb]
    =================================
    0x19f1: v19f1(0x2) = CONST 
    0x19f4: v19f4 = GT v19d8(0x2), v19f1(0x2)
    0x19f5: v19f5 = ISZERO v19f4
    0x19f6: v19f6(0x19fb) = CONST 
    0x19f9: JUMPI v19f6(0x19fb), v19f5

    Begin block 0x19fa
    prev=[0x19ef], succ=[]
    =================================
    0x19fa: THROW 

    Begin block 0x19fb
    prev=[0x19ef], succ=[0x1a0b, 0x1a0c]
    =================================
    0x19fc: v19fc(0x0) = CONST 
    0x19fe: v19fe = SLOAD v19fc(0x0)
    0x19ff: v19ff(0xff) = CONST 
    0x1a01: v1a01 = AND v19ff(0xff), v19fe
    0x1a02: v1a02(0x2) = CONST 
    0x1a05: v1a05 = GT v1a01, v1a02(0x2)
    0x1a06: v1a06 = ISZERO v1a05
    0x1a07: v1a07(0x1a0c) = CONST 
    0x1a0a: JUMPI v1a07(0x1a0c), v1a06

    Begin block 0x1a0b
    prev=[0x19fb], succ=[]
    =================================
    0x1a0b: THROW 

    Begin block 0x1a0c
    prev=[0x19fb], succ=[0x1a0e]
    =================================
    0x1a0d: v1a0d = EQ v1a01, v19d8(0x2)
    0x1b140: v1b140(0x1a0e) = CONST 
    0x1b160: JUMP v1b140(0x1a0e)

    Begin block 0x1a0e
    prev=[0x19d1, 0x1a0c], succ=[0x1a15, 0x1a19]
    =================================
    0x1a0e_0x0: v1a0e_0 = PHI v19e9, v1a0d
    0x1a0f: v1a0f = ISZERO v1a0e_0
    0x1a10: v1a10 = ISZERO v1a0f
    0x1a11: v1a11(0x1a19) = CONST 
    0x1a14: JUMPI v1a11(0x1a19), v1a10

    Begin block 0x1a15
    prev=[0x1a0e], succ=[]
    =================================
    0x1a15: v1a15(0x0) = CONST 
    0x1a18: REVERT v1a15(0x0), v1a15(0x0)

    Begin block 0x1a19
    prev=[0x1a0e], succ=[0x1a2d, 0x1a44]
    =================================
    0x1a1b: v1a1b(0x1) = CONST 
    0x1a1d: v1a1d(0xa0) = CONST 
    0x1a1f: v1a1f(0x2) = CONST 
    0x1a21: v1a21(0x10000000000000000000000000000000000000000) = EXP v1a1f(0x2), v1a1d(0xa0)
    0x1a22: v1a22(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a21(0x10000000000000000000000000000000000000000), v1a1b(0x1)
    0x1a24: v1a24 = AND v4e5, v1a22(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a25: v1a25 = ISZERO v1a24
    0x1a27: v1a27 = ISZERO v1a25
    0x1a29: v1a29(0x1a44) = CONST 
    0x1a2c: JUMPI v1a29(0x1a44), v1a25

    Begin block 0x1a2d
    prev=[0x1a19], succ=[0x1a44]
    =================================
    0x1a2e: v1a2e = ADDRESS 
    0x1a2f: v1a2f(0x1) = CONST 
    0x1a31: v1a31(0xa0) = CONST 
    0x1a33: v1a33(0x2) = CONST 
    0x1a35: v1a35(0x10000000000000000000000000000000000000000) = EXP v1a33(0x2), v1a31(0xa0)
    0x1a36: v1a36(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a35(0x10000000000000000000000000000000000000000), v1a2f(0x1)
    0x1a37: v1a37 = AND v1a36(0xffffffffffffffffffffffffffffffffffffffff), v1a2e
    0x1a39: v1a39(0x1) = CONST 
    0x1a3b: v1a3b(0xa0) = CONST 
    0x1a3d: v1a3d(0x2) = CONST 
    0x1a3f: v1a3f(0x10000000000000000000000000000000000000000) = EXP v1a3d(0x2), v1a3b(0xa0)
    0x1a40: v1a40(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a3f(0x10000000000000000000000000000000000000000), v1a39(0x1)
    0x1a41: v1a41 = AND v1a40(0xffffffffffffffffffffffffffffffffffffffff), v4e5
    0x1a42: v1a42 = EQ v1a41, v1a37
    0x1a43: v1a43 = ISZERO v1a42
    0x1bb40: v1bb40(0x1a44) = CONST 
    0x1bb60: JUMP v1bb40(0x1a44)

    Begin block 0x1a44
    prev=[0x1a19, 0x1a2d], succ=[0x1a4b, 0x1a4f]
    =================================
    0x1a44_0x0: v1a44_0 = PHI v1a27, v1a43
    0x1a45: v1a45 = ISZERO v1a44_0
    0x1a46: v1a46 = ISZERO v1a45
    0x1a47: v1a47(0x1a4f) = CONST 
    0x1a4a: JUMPI v1a47(0x1a4f), v1a46

    Begin block 0x1a4b
    prev=[0x1a44], succ=[]
    =================================
    0x1a4b: v1a4b(0x0) = CONST 
    0x1a4e: REVERT v1a4b(0x0), v1a4b(0x0)

    Begin block 0x1a4f
    prev=[0x1a44], succ=[0x1a85]
    =================================
    0x1a50: v1a50(0x1) = CONST 
    0x1a52: v1a52(0xa0) = CONST 
    0x1a54: v1a54(0x2) = CONST 
    0x1a56: v1a56(0x10000000000000000000000000000000000000000) = EXP v1a54(0x2), v1a52(0xa0)
    0x1a57: v1a57(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a56(0x10000000000000000000000000000000000000000), v1a50(0x1)
    0x1a58: v1a58 = CALLER 
    0x1a5a: v1a5a = AND v1a57(0xffffffffffffffffffffffffffffffffffffffff), v1a58
    0x1a5b: v1a5b(0x0) = CONST 
    0x1a5f: MSTORE v1a5b(0x0), v1a5a
    0x1a60: v1a60(0xc) = CONST 
    0x1a62: v1a62(0x20) = CONST 
    0x1a66: MSTORE v1a62(0x20), v1a60(0xc)
    0x1a67: v1a67(0x40) = CONST 
    0x1a6b: v1a6b = SHA3 v1a5b(0x0), v1a67(0x40)
    0x1a6e: v1a6e = AND v4e5, v1a57(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a70: MSTORE v1a5b(0x0), v1a6e
    0x1a73: MSTORE v1a62(0x20), v1a6b
    0x1a74: v1a74 = SHA3 v1a5b(0x0), v1a67(0x40)
    0x1a75: v1a75 = SLOAD v1a74
    0x1a76: v1a76(0x1a85) = CONST 
    0x1a7b: v1a7b(0xffffffff) = CONST 
    0x1a80: v1a80(0x1d69) = CONST 
    0x1a83: v1a83(0x1d69) = AND v1a80(0x1d69), v1a7b(0xffffffff)
    0x1a84: v1a84_0 = CALLPRIVATE v1a83(0x1d69), v4e8, v1a75, v1a76(0x1a85)

    Begin block 0x1a85
    prev=[0x1a4f], succ=[0x4e7a3]
    =================================
    0x1a86: v1a86(0x1) = CONST 
    0x1a88: v1a88(0xa0) = CONST 
    0x1a8a: v1a8a(0x2) = CONST 
    0x1a8c: v1a8c(0x10000000000000000000000000000000000000000) = EXP v1a8a(0x2), v1a88(0xa0)
    0x1a8d: v1a8d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a8c(0x10000000000000000000000000000000000000000), v1a86(0x1)
    0x1a8e: v1a8e = CALLER 
    0x1a90: v1a90 = AND v1a8d(0xffffffffffffffffffffffffffffffffffffffff), v1a8e
    0x1a91: v1a91(0x0) = CONST 
    0x1a95: MSTORE v1a91(0x0), v1a90
    0x1a96: v1a96(0xc) = CONST 
    0x1a98: v1a98(0x20) = CONST 
    0x1a9c: MSTORE v1a98(0x20), v1a96(0xc)
    0x1a9d: v1a9d(0x40) = CONST 
    0x1aa1: v1aa1 = SHA3 v1a91(0x0), v1a9d(0x40)
    0x1aa4: v1aa4 = AND v4e5, v1a8d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1aa7: MSTORE v1a91(0x0), v1aa4
    0x1aab: MSTORE v1a98(0x20), v1aa1
    0x1aaf: v1aaf = SHA3 v1a91(0x0), v1a9d(0x40)
    0x1ab2: SSTORE v1aaf, v1a84_0
    0x1ab7: v1ab7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1ada: v1ada = MLOAD v1a9d(0x40)
    0x1add: MSTORE v1ada, v1a84_0
    0x1ade: v1ade(0x20) = CONST 
    0x1ae0: v1ae0 = ADD v1ade(0x20), v1ada
    0x1ae1: v1ae1(0x40) = CONST 
    0x1ae3: v1ae3 = MLOAD v1ae1(0x40)
    0x1ae6: v1ae6 = SUB v1ae0, v1ae3
    0x1ae8: LOG3 v1ae3, v1ae6, v1ab7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1a90, v1aa4
    0x1aea: v1aea(0x1) = CONST 
    0x1af2: JUMP v4d7(0x4e7a3)

    Begin block 0x4e7a3
    prev=[0x1a85], succ=[]
    =================================
    0x4e7a4: v4e7a4(0x40) = CONST 
    0x4e7a6: v4e7a6 = MLOAD v4e7a4(0x40)
    0x4e7a8: v4e7a8 = ISZERO v1aea(0x1)
    0x4e7a9: v4e7a9 = ISZERO v4e7a8
    0x4e7ab: MSTORE v4e7a6, v4e7a9
    0x4e7ac: v4e7ac(0x20) = CONST 
    0x4e7ae: v4e7ae = ADD v4e7ac(0x20), v4e7a6
    0x4e7af: v4e7af(0x40) = CONST 
    0x4e7b1: v4e7b1 = MLOAD v4e7af(0x40)
    0x4e7b4: v4e7b4 = SUB v4e7ae, v4e7b1
    0x4e7b6: RETURN v4e7b1, v4e7b4

}

function transferAllAndCall(address,bytes)() public {
    Begin block 0x4ed
    prev=[], succ=[0x4f4, 0x4f8]
    =================================
    0x4ee: v4ee = CALLVALUE 
    0x4ef: v4ef = ISZERO v4ee
    0x4f0: v4f0(0x4f8) = CONST 
    0x4f3: JUMPI v4f0(0x4f8), v4ef

    Begin block 0x4f4
    prev=[0x4ed], succ=[]
    =================================
    0x4f4: v4f4(0x0) = CONST 
    0x4f7: REVERT v4f4(0x0), v4f4(0x0)

    Begin block 0x4f8
    prev=[0x4ed], succ=[0x4e7d6]
    =================================
    0x4f9: v4f9(0x4e7d6) = CONST 
    0x4fc: v4fc(0x4) = CONST 
    0x4ff: v4ff = CALLDATALOAD v4fc(0x4)
    0x500: v500(0x1) = CONST 
    0x502: v502(0xa0) = CONST 
    0x504: v504(0x2) = CONST 
    0x506: v506(0x10000000000000000000000000000000000000000) = EXP v504(0x2), v502(0xa0)
    0x507: v507(0xffffffffffffffffffffffffffffffffffffffff) = SUB v506(0x10000000000000000000000000000000000000000), v500(0x1)
    0x508: v508 = AND v507(0xffffffffffffffffffffffffffffffffffffffff), v4ff
    0x50a: v50a(0x24) = CONST 
    0x50d: v50d = CALLDATALOAD v50a(0x24)
    0x510: v510 = ADD v50d, v50a(0x24)
    0x512: v512 = ADD v4fc(0x4), v50d
    0x513: v513 = CALLDATALOAD v512
    0x514: v514(0x1af3) = CONST 
    0x517: v517_0 = CALLPRIVATE v514(0x1af3), v513, v510, v508, v4f9(0x4e7d6)

    Begin block 0x4e7d6
    prev=[0x4f8], succ=[]
    =================================
    0x4e7d7: v4e7d7(0x40) = CONST 
    0x4e7d9: v4e7d9 = MLOAD v4e7d7(0x40)
    0x4e7db: v4e7db = ISZERO v517_0
    0x4e7dc: v4e7dc = ISZERO v4e7db
    0x4e7de: MSTORE v4e7d9, v4e7dc
    0x4e7df: v4e7df(0x20) = CONST 
    0x4e7e1: v4e7e1 = ADD v4e7df(0x20), v4e7d9
    0x4e7e2: v4e7e2(0x40) = CONST 
    0x4e7e4: v4e7e4 = MLOAD v4e7e2(0x40)
    0x4e7e7: v4e7e7 = SUB v4e7e1, v4e7e4
    0x4e7e9: RETURN v4e7e4, v4e7e7

}

function allowance(address,address)() public {
    Begin block 0x518
    prev=[], succ=[0x51f, 0x523]
    =================================
    0x519: v519 = CALLVALUE 
    0x51a: v51a = ISZERO v519
    0x51b: v51b(0x523) = CONST 
    0x51e: JUMPI v51b(0x523), v51a

    Begin block 0x51f
    prev=[0x518], succ=[]
    =================================
    0x51f: v51f(0x0) = CONST 
    0x522: REVERT v51f(0x0), v51f(0x0)

    Begin block 0x523
    prev=[0x518], succ=[0x1ba3]
    =================================
    0x524: v524(0x4e809) = CONST 
    0x527: v527(0x1) = CONST 
    0x529: v529(0xa0) = CONST 
    0x52b: v52b(0x2) = CONST 
    0x52d: v52d(0x10000000000000000000000000000000000000000) = EXP v52b(0x2), v529(0xa0)
    0x52e: v52e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52d(0x10000000000000000000000000000000000000000), v527(0x1)
    0x52f: v52f(0x4) = CONST 
    0x531: v531 = CALLDATALOAD v52f(0x4)
    0x533: v533 = AND v52e(0xffffffffffffffffffffffffffffffffffffffff), v531
    0x535: v535(0x24) = CONST 
    0x537: v537 = CALLDATALOAD v535(0x24)
    0x538: v538 = AND v537, v52e(0xffffffffffffffffffffffffffffffffffffffff)
    0x539: v539(0x1ba3) = CONST 
    0x53c: JUMP v539(0x1ba3)

    Begin block 0x1ba3
    prev=[0x523], succ=[0x4e809]
    =================================
    0x1ba4: v1ba4(0x1) = CONST 
    0x1ba6: v1ba6(0xa0) = CONST 
    0x1ba8: v1ba8(0x2) = CONST 
    0x1baa: v1baa(0x10000000000000000000000000000000000000000) = EXP v1ba8(0x2), v1ba6(0xa0)
    0x1bab: v1bab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1baa(0x10000000000000000000000000000000000000000), v1ba4(0x1)
    0x1bae: v1bae = AND v1bab(0xffffffffffffffffffffffffffffffffffffffff), v533
    0x1baf: v1baf(0x0) = CONST 
    0x1bb3: MSTORE v1baf(0x0), v1bae
    0x1bb4: v1bb4(0xc) = CONST 
    0x1bb6: v1bb6(0x20) = CONST 
    0x1bba: MSTORE v1bb6(0x20), v1bb4(0xc)
    0x1bbb: v1bbb(0x40) = CONST 
    0x1bbf: v1bbf = SHA3 v1baf(0x0), v1bbb(0x40)
    0x1bc3: v1bc3 = AND v1bab(0xffffffffffffffffffffffffffffffffffffffff), v538
    0x1bc5: MSTORE v1baf(0x0), v1bc3
    0x1bc9: MSTORE v1bb6(0x20), v1bbf
    0x1bca: v1bca = SHA3 v1baf(0x0), v1bbb(0x40)
    0x1bcb: v1bcb = SLOAD v1bca
    0x1bcd: JUMP v524(0x4e809)

    Begin block 0x4e809
    prev=[0x1ba3], succ=[]
    =================================
    0x4e80a: v4e80a(0x40) = CONST 
    0x4e80c: v4e80c = MLOAD v4e80a(0x40)
    0x4e80f: MSTORE v4e80c, v1bcb
    0x4e810: v4e810(0x20) = CONST 
    0x4e812: v4e812 = ADD v4e810(0x20), v4e80c
    0x4e813: v4e813(0x40) = CONST 
    0x4e815: v4e815 = MLOAD v4e813(0x40)
    0x4e818: v4e818 = SUB v4e812, v4e815
    0x4e81a: RETURN v4e815, v4e818

}

function byTokens()() public {
    Begin block 0x53d
    prev=[], succ=[0x4e83a]
    =================================
    0x53e: v53e(0x4e83a) = CONST 
    0x541: v541(0x577) = CONST 
    0x544: CALLPRIVATE v541(0x577), v53e(0x4e83a)

    Begin block 0x4e83a
    prev=[0x53d], succ=[]
    =================================
    0x4e83b: STOP 

}

function pendingWithdrawals(address)() public {
    Begin block 0x545
    prev=[], succ=[0x54c, 0x550]
    =================================
    0x546: v546 = CALLVALUE 
    0x547: v547 = ISZERO v546
    0x548: v548(0x550) = CONST 
    0x54b: JUMPI v548(0x550), v547

    Begin block 0x54c
    prev=[0x545], succ=[]
    =================================
    0x54c: v54c(0x0) = CONST 
    0x54f: REVERT v54c(0x0), v54c(0x0)

    Begin block 0x550
    prev=[0x545], succ=[0x1bce]
    =================================
    0x551: v551(0x4e85b) = CONST 
    0x554: v554(0x1) = CONST 
    0x556: v556(0xa0) = CONST 
    0x558: v558(0x2) = CONST 
    0x55a: v55a(0x10000000000000000000000000000000000000000) = EXP v558(0x2), v556(0xa0)
    0x55b: v55b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55a(0x10000000000000000000000000000000000000000), v554(0x1)
    0x55c: v55c(0x4) = CONST 
    0x55e: v55e = CALLDATALOAD v55c(0x4)
    0x55f: v55f = AND v55e, v55b(0xffffffffffffffffffffffffffffffffffffffff)
    0x560: v560(0x1bce) = CONST 
    0x563: JUMP v560(0x1bce)

    Begin block 0x1bce
    prev=[0x550], succ=[0x4e85b]
    =================================
    0x1bcf: v1bcf(0x1) = CONST 
    0x1bd1: v1bd1(0xa0) = CONST 
    0x1bd3: v1bd3(0x2) = CONST 
    0x1bd5: v1bd5(0x10000000000000000000000000000000000000000) = EXP v1bd3(0x2), v1bd1(0xa0)
    0x1bd6: v1bd6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bd5(0x10000000000000000000000000000000000000000), v1bcf(0x1)
    0x1bd7: v1bd7 = AND v1bd6(0xffffffffffffffffffffffffffffffffffffffff), v55f
    0x1bd8: v1bd8(0x0) = CONST 
    0x1bdc: MSTORE v1bd8(0x0), v1bd7
    0x1bdd: v1bdd(0xe) = CONST 
    0x1bdf: v1bdf(0x20) = CONST 
    0x1be1: MSTORE v1bdf(0x20), v1bdd(0xe)
    0x1be2: v1be2(0x40) = CONST 
    0x1be5: v1be5 = SHA3 v1bd8(0x0), v1be2(0x40)
    0x1be6: v1be6 = SLOAD v1be5
    0x1be8: JUMP v551(0x4e85b)

    Begin block 0x4e85b
    prev=[0x1bce], succ=[]
    =================================
    0x4e85c: v4e85c(0x40) = CONST 
    0x4e85e: v4e85e = MLOAD v4e85c(0x40)
    0x4e861: MSTORE v4e85e, v1be6
    0x4e862: v4e862(0x20) = CONST 
    0x4e864: v4e864 = ADD v4e862(0x20), v4e85e
    0x4e865: v4e865(0x40) = CONST 
    0x4e867: v4e867 = MLOAD v4e865(0x40)
    0x4e86a: v4e86a = SUB v4e864, v4e867
    0x4e86c: RETURN v4e867, v4e86a

}

function unfixTokenPriceInWei()() public {
    Begin block 0x564
    prev=[], succ=[0x56b, 0x56f]
    =================================
    0x565: v565 = CALLVALUE 
    0x566: v566 = ISZERO v565
    0x567: v567(0x56f) = CONST 
    0x56a: JUMPI v567(0x56f), v566

    Begin block 0x56b
    prev=[0x564], succ=[]
    =================================
    0x56b: v56b(0x0) = CONST 
    0x56e: REVERT v56b(0x0), v56b(0x0)

    Begin block 0x56f
    prev=[0x564], succ=[0x1be9]
    =================================
    0x570: v570(0x4e88c) = CONST 
    0x573: v573(0x1be9) = CONST 
    0x576: JUMP v573(0x1be9)

    Begin block 0x1be9
    prev=[0x56f], succ=[0x1bf3, 0x1c0f]
    =================================
    0x1bea: v1bea(0x2) = CONST 
    0x1bec: v1bec = SLOAD v1bea(0x2)
    0x1bed: v1bed = ISZERO v1bec
    0x1bef: v1bef(0x1c0f) = CONST 
    0x1bf2: JUMPI v1bef(0x1c0f), v1bed

    Begin block 0x1bf3
    prev=[0x1be9], succ=[0x1c0c]
    =================================
    0x1bf4: v1bf4(0xbdd800) = CONST 
    0x1bf8: v1bf8(0x1c0c) = CONST 
    0x1bfb: v1bfb(0x2) = CONST 
    0x1bfd: v1bfd = SLOAD v1bfb(0x2)
    0x1bfe: v1bfe = TIMESTAMP 
    0x1bff: v1bff(0x1d2c) = CONST 
    0x1c05: v1c05(0xffffffff) = CONST 
    0x1c0a: v1c0a(0x1d2c) = AND v1c05(0xffffffff), v1bff(0x1d2c)
    0x1c0b: v1c0b_0 = CALLPRIVATE v1c0a(0x1d2c), v1bfd, v1bfe, v1bf8(0x1c0c)

    Begin block 0x1c0c
    prev=[0x1bf3], succ=[0x1c0f]
    =================================
    0x1c0d: v1c0d = GT v1c0b_0, v1bf4(0xbdd800)
    0x1c0e: v1c0e = ISZERO v1c0d
    0x1cf40: v1cf40(0x1c0f) = CONST 
    0x1cf60: JUMP v1cf40(0x1c0f)

    Begin block 0x1c0f
    prev=[0x1be9, 0x1c0c], succ=[0x1c15, 0x1c2b]
    =================================
    0x1c0f_0x0: v1c0f_0 = PHI v1bed, v1c0e
    0x1c11: v1c11(0x1c2b) = CONST 
    0x1c14: JUMPI v1c11(0x1c2b), v1c0f_0

    Begin block 0x1c15
    prev=[0x1c0f], succ=[0x1c27, 0x1c28]
    =================================
    0x1c16: v1c16(0x2) = CONST 
    0x1c18: v1c18(0x0) = CONST 
    0x1c1a: v1c1a = SLOAD v1c18(0x0)
    0x1c1b: v1c1b(0xff) = CONST 
    0x1c1d: v1c1d = AND v1c1b(0xff), v1c1a
    0x1c1e: v1c1e(0x2) = CONST 
    0x1c21: v1c21 = GT v1c1d, v1c1e(0x2)
    0x1c22: v1c22 = ISZERO v1c21
    0x1c23: v1c23(0x1c28) = CONST 
    0x1c26: JUMPI v1c23(0x1c28), v1c22

    Begin block 0x1c27
    prev=[0x1c15], succ=[]
    =================================
    0x1c27: THROW 

    Begin block 0x1c28
    prev=[0x1c15], succ=[0x1c2b]
    =================================
    0x1c29: v1c29 = EQ v1c1d, v1c16(0x2)
    0x1c2a: v1c2a = ISZERO v1c29
    0x1d940: v1d940(0x1c2b) = CONST 
    0x1d960: JUMP v1d940(0x1c2b)

    Begin block 0x1c2b
    prev=[0x1c0f, 0x1c28], succ=[0x1c32, 0x1c36]
    =================================
    0x1c2b_0x0: v1c2b_0 = PHI v1bed, v1c0e, v1c2a
    0x1c2c: v1c2c = ISZERO v1c2b_0
    0x1c2d: v1c2d = ISZERO v1c2c
    0x1c2e: v1c2e(0x1c36) = CONST 
    0x1c31: JUMPI v1c2e(0x1c36), v1c2d

    Begin block 0x1c32
    prev=[0x1c2b], succ=[]
    =================================
    0x1c32: v1c32(0x0) = CONST 
    0x1c35: REVERT v1c32(0x0), v1c32(0x0)

    Begin block 0x1c36
    prev=[0x1c2b], succ=[0x1c4e, 0x1c61]
    =================================
    0x1c37: v1c37(0x3) = CONST 
    0x1c39: v1c39 = SLOAD v1c37(0x3)
    0x1c3a: v1c3a = CALLER 
    0x1c3b: v1c3b(0x1) = CONST 
    0x1c3d: v1c3d(0xa0) = CONST 
    0x1c3f: v1c3f(0x2) = CONST 
    0x1c41: v1c41(0x10000000000000000000000000000000000000000) = EXP v1c3f(0x2), v1c3d(0xa0)
    0x1c42: v1c42(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c41(0x10000000000000000000000000000000000000000), v1c3b(0x1)
    0x1c45: v1c45 = AND v1c42(0xffffffffffffffffffffffffffffffffffffffff), v1c3a
    0x1c47: v1c47 = AND v1c39, v1c42(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c48: v1c48 = EQ v1c47, v1c45
    0x1c4a: v1c4a(0x1c61) = CONST 
    0x1c4d: JUMPI v1c4a(0x1c61), v1c48

    Begin block 0x1c4e
    prev=[0x1c36], succ=[0x1c61]
    =================================
    0x1c4f: v1c4f(0x4) = CONST 
    0x1c51: v1c51 = SLOAD v1c4f(0x4)
    0x1c52: v1c52 = CALLER 
    0x1c53: v1c53(0x1) = CONST 
    0x1c55: v1c55(0xa0) = CONST 
    0x1c57: v1c57(0x2) = CONST 
    0x1c59: v1c59(0x10000000000000000000000000000000000000000) = EXP v1c57(0x2), v1c55(0xa0)
    0x1c5a: v1c5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c59(0x10000000000000000000000000000000000000000), v1c53(0x1)
    0x1c5d: v1c5d = AND v1c5a(0xffffffffffffffffffffffffffffffffffffffff), v1c52
    0x1c5f: v1c5f = AND v1c51, v1c5a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c60: v1c60 = EQ v1c5f, v1c5d
    0x1e340: v1e340(0x1c61) = CONST 
    0x1e360: JUMP v1e340(0x1c61)

    Begin block 0x1c61
    prev=[0x1c36, 0x1c4e], succ=[0x1c68, 0x1c6c]
    =================================
    0x1c61_0x0: v1c61_0 = PHI v1c48, v1c60
    0x1c62: v1c62 = ISZERO v1c61_0
    0x1c63: v1c63 = ISZERO v1c62
    0x1c64: v1c64(0x1c6c) = CONST 
    0x1c67: JUMPI v1c64(0x1c6c), v1c63

    Begin block 0x1c68
    prev=[0x1c61], succ=[]
    =================================
    0x1c68: v1c68(0x0) = CONST 
    0x1c6b: REVERT v1c68(0x0), v1c68(0x0)

    Begin block 0x1c6c
    prev=[0x1c61], succ=[0x4e88c]
    =================================
    0x1c6d: v1c6d(0xb) = CONST 
    0x1c70: v1c70 = SLOAD v1c6d(0xb)
    0x1c71: v1c71(0xff00) = CONST 
    0x1c74: v1c74(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1c71(0xff00)
    0x1c75: v1c75 = AND v1c74(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1c70
    0x1c79: SSTORE v1c6d(0xb), v1c75
    0x1c7a: v1c7a(0x6) = CONST 
    0x1c7c: v1c7c = SLOAD v1c7a(0x6)
    0x1c7d: v1c7d(0x1) = CONST 
    0x1c7f: v1c7f(0xa0) = CONST 
    0x1c81: v1c81(0x2) = CONST 
    0x1c83: v1c83(0x10000000000000000000000000000000000000000) = EXP v1c81(0x2), v1c7f(0xa0)
    0x1c84: v1c84(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c83(0x10000000000000000000000000000000000000000), v1c7d(0x1)
    0x1c85: v1c85 = CALLER 
    0x1c86: v1c86 = AND v1c85, v1c84(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c88: v1c88(0x1f5a7db2ed856277a2ace32d94edf854ab01019e7dd852065f1d739d9ac5d170) = CONST 
    0x1cab: v1cab(0x100) = CONST 
    0x1caf: v1caf = DIV v1c75, v1cab(0x100)
    0x1cb0: v1cb0(0xff) = CONST 
    0x1cb2: v1cb2 = AND v1cb0(0xff), v1caf
    0x1cb3: v1cb3(0x40) = CONST 
    0x1cb5: v1cb5 = MLOAD v1cb3(0x40)
    0x1cb8: MSTORE v1cb5, v1c7c
    0x1cb9: v1cb9 = ISZERO v1cb2
    0x1cba: v1cba = ISZERO v1cb9
    0x1cbb: v1cbb(0x20) = CONST 
    0x1cbe: v1cbe = ADD v1cb5, v1cbb(0x20)
    0x1cbf: MSTORE v1cbe, v1cba
    0x1cc0: v1cc0(0x40) = CONST 
    0x1cc4: v1cc4 = ADD v1cc0(0x40), v1cb5
    0x1cc6: v1cc6 = MLOAD v1cc0(0x40)
    0x1cc9: v1cc9 = SUB v1cc4, v1cc6
    0x1ccb: LOG2 v1cc6, v1cc9, v1c88(0x1f5a7db2ed856277a2ace32d94edf854ab01019e7dd852065f1d739d9ac5d170), v1c86
    0x1ccc: JUMP v570(0x4e88c)

    Begin block 0x4e88c
    prev=[0x1c6c], succ=[]
    =================================
    0x4e88d: STOP 

}

function 0x577(v577arg0) private {
    Begin block 0x577
    prev=[], succ=[0x58f, 0x590]
    =================================
    0x578: v578(0x0) = CONST 
    0x57d: v57d(0x1) = CONST 
    0x580: v580(0x0) = CONST 
    0x582: v582 = SLOAD v580(0x0)
    0x583: v583(0xff) = CONST 
    0x585: v585 = AND v583(0xff), v582
    0x586: v586(0x2) = CONST 
    0x589: v589 = GT v585, v586(0x2)
    0x58a: v58a = ISZERO v589
    0x58b: v58b(0x590) = CONST 
    0x58e: JUMPI v58b(0x590), v58a

    Begin block 0x58f
    prev=[0x577], succ=[]
    =================================
    0x58f: THROW 

    Begin block 0x590
    prev=[0x577], succ=[0x596, 0x59a]
    =================================
    0x591: v591 = EQ v585, v57d(0x1)
    0x592: v592(0x59a) = CONST 
    0x595: JUMPI v592(0x59a), v591

    Begin block 0x596
    prev=[0x590], succ=[]
    =================================
    0x596: v596(0x0) = CONST 
    0x599: REVERT v596(0x0), v596(0x0)

    Begin block 0x59a
    prev=[0x590], succ=[0x5bc, 0x5c0]
    =================================
    0x59b: v59b(0x1) = CONST 
    0x59d: v59d = SLOAD v59b(0x1)
    0x59e: v59e(0x1) = CONST 
    0x5a0: v5a0(0xa0) = CONST 
    0x5a2: v5a2(0x2) = CONST 
    0x5a4: v5a4(0x10000000000000000000000000000000000000000) = EXP v5a2(0x2), v5a0(0xa0)
    0x5a5: v5a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a4(0x10000000000000000000000000000000000000000), v59e(0x1)
    0x5a6: v5a6 = CALLER 
    0x5a7: v5a7 = AND v5a6, v5a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x5a8: v5a8(0x0) = CONST 
    0x5ac: MSTORE v5a8(0x0), v5a7
    0x5ad: v5ad(0xd) = CONST 
    0x5af: v5af(0x20) = CONST 
    0x5b1: MSTORE v5af(0x20), v5ad(0xd)
    0x5b2: v5b2(0x40) = CONST 
    0x5b5: v5b5 = SHA3 v5a8(0x0), v5b2(0x40)
    0x5b6: v5b6 = SLOAD v5b5
    0x5b7: v5b7 = LT v5b6, v59d
    0x5b8: v5b8(0x5c0) = CONST 
    0x5bb: JUMPI v5b8(0x5c0), v5b7

    Begin block 0x5bc
    prev=[0x59a], succ=[]
    =================================
    0x5bc: v5bc(0x0) = CONST 
    0x5bf: REVERT v5bc(0x0), v5bc(0x0)

    Begin block 0x5c0
    prev=[0x59a], succ=[0x5c8]
    =================================
    0x5c1: v5c1(0x5c8) = CONST 
    0x5c4: v5c4(0x1ccd) = CONST 
    0x5c7: v5c7_0 = CALLPRIVATE v5c4(0x1ccd), v5c1(0x5c8)

    Begin block 0x5c8
    prev=[0x5c0], succ=[0x5d5, 0x5d9]
    =================================
    0x5c9: v5c9(0x6) = CONST 
    0x5cd: SSTORE v5c9(0x6), v5c7_0
    0x5ce: v5ce = CALLVALUE 
    0x5cf: v5cf = LT v5ce, v5c7_0
    0x5d0: v5d0 = ISZERO v5cf
    0x5d1: v5d1(0x5d9) = CONST 
    0x5d4: JUMPI v5d1(0x5d9), v5d0

    Begin block 0x5d5
    prev=[0x5c8], succ=[]
    =================================
    0x5d5: v5d5(0x0) = CONST 
    0x5d8: REVERT v5d5(0x0), v5d5(0x0)

    Begin block 0x5d9
    prev=[0x5c8], succ=[0x604]
    =================================
    0x5da: v5da(0x1) = CONST 
    0x5dc: v5dc(0xa0) = CONST 
    0x5de: v5de(0x2) = CONST 
    0x5e0: v5e0(0x10000000000000000000000000000000000000000) = EXP v5de(0x2), v5dc(0xa0)
    0x5e1: v5e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e0(0x10000000000000000000000000000000000000000), v5da(0x1)
    0x5e2: v5e2 = CALLER 
    0x5e3: v5e3 = AND v5e2, v5e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e4: v5e4(0x0) = CONST 
    0x5e8: MSTORE v5e4(0x0), v5e3
    0x5e9: v5e9(0xd) = CONST 
    0x5eb: v5eb(0x20) = CONST 
    0x5ed: MSTORE v5eb(0x20), v5e9(0xd)
    0x5ee: v5ee(0x40) = CONST 
    0x5f1: v5f1 = SHA3 v5e4(0x0), v5ee(0x40)
    0x5f2: v5f2 = SLOAD v5f1
    0x5f3: v5f3(0x1) = CONST 
    0x5f5: v5f5 = SLOAD v5f3(0x1)
    0x5f6: v5f6(0x604) = CONST 
    0x5fa: v5fa(0xffffffff) = CONST 
    0x5ff: v5ff(0x1d2c) = CONST 
    0x602: v602(0x1d2c) = AND v5ff(0x1d2c), v5fa(0xffffffff)
    0x603: v603_0 = CALLPRIVATE v602(0x1d2c), v5f2, v5f5, v5f6(0x604)

    Begin block 0x604
    prev=[0x5d9], succ=[0x612]
    =================================
    0x607: v607(0x612) = CONST 
    0x60a: v60a = CALLVALUE 
    0x60b: v60b(0x6) = CONST 
    0x60d: v60d = SLOAD v60b(0x6)
    0x60e: v60e(0x1d3e) = CONST 
    0x611: v611_0 = CALLPRIVATE v60e(0x1d3e), v60d, v60a, v607(0x612)

    Begin block 0x612
    prev=[0x604], succ=[0x61d, 0x699]
    =================================
    0x617: v617 = GT v611_0, v603_0
    0x618: v618 = ISZERO v617
    0x619: v619(0x699) = CONST 
    0x61c: JUMPI v619(0x699), v618

    Begin block 0x61d
    prev=[0x612], succ=[0x62b]
    =================================
    0x620: v620(0x62b) = CONST 
    0x624: v624(0x6) = CONST 
    0x626: v626 = SLOAD v624(0x6)
    0x627: v627(0x1d57) = CONST 
    0x62a: v62a_0 = CALLPRIVATE v627(0x1d57), v626, v603_0, v620(0x62b)

    Begin block 0x62b
    prev=[0x61d], succ=[0x63d]
    =================================
    0x62e: v62e(0x63d) = CONST 
    0x631: v631 = CALLVALUE 
    0x633: v633(0xffffffff) = CONST 
    0x638: v638(0x1d2c) = CONST 
    0x63b: v63b(0x1d2c) = AND v638(0x1d2c), v633(0xffffffff)
    0x63c: v63c_0 = CALLPRIVATE v63b(0x1d2c), v62a_0, v631, v62e(0x63d)

    Begin block 0x63d
    prev=[0x62b], succ=[0x669]
    =================================
    0x63e: v63e(0x1) = CONST 
    0x640: v640(0xa0) = CONST 
    0x642: v642(0x2) = CONST 
    0x644: v644(0x10000000000000000000000000000000000000000) = EXP v642(0x2), v640(0xa0)
    0x645: v645(0xffffffffffffffffffffffffffffffffffffffff) = SUB v644(0x10000000000000000000000000000000000000000), v63e(0x1)
    0x646: v646 = CALLER 
    0x647: v647 = AND v646, v645(0xffffffffffffffffffffffffffffffffffffffff)
    0x648: v648(0x0) = CONST 
    0x64c: MSTORE v648(0x0), v647
    0x64d: v64d(0xe) = CONST 
    0x64f: v64f(0x20) = CONST 
    0x651: MSTORE v64f(0x20), v64d(0xe)
    0x652: v652(0x40) = CONST 
    0x655: v655 = SHA3 v648(0x0), v652(0x40)
    0x656: v656 = SLOAD v655
    0x65a: v65a(0x669) = CONST 
    0x65f: v65f(0xffffffff) = CONST 
    0x664: v664(0x1d69) = CONST 
    0x667: v667(0x1d69) = AND v664(0x1d69), v65f(0xffffffff)
    0x668: v668_0 = CALLPRIVATE v667(0x1d69), v63c_0, v656, v65a(0x669)

    Begin block 0x669
    prev=[0x63d], succ=[0x695]
    =================================
    0x66a: v66a(0x1) = CONST 
    0x66c: v66c(0xa0) = CONST 
    0x66e: v66e(0x2) = CONST 
    0x670: v670(0x10000000000000000000000000000000000000000) = EXP v66e(0x2), v66c(0xa0)
    0x671: v671(0xffffffffffffffffffffffffffffffffffffffff) = SUB v670(0x10000000000000000000000000000000000000000), v66a(0x1)
    0x672: v672 = CALLER 
    0x673: v673 = AND v672, v671(0xffffffffffffffffffffffffffffffffffffffff)
    0x674: v674(0x0) = CONST 
    0x678: MSTORE v674(0x0), v673
    0x679: v679(0xe) = CONST 
    0x67b: v67b(0x20) = CONST 
    0x67d: MSTORE v67b(0x20), v679(0xe)
    0x67e: v67e(0x40) = CONST 
    0x681: v681 = SHA3 v674(0x0), v67e(0x40)
    0x682: SSTORE v681, v668_0
    0x683: v683(0x8) = CONST 
    0x685: v685 = SLOAD v683(0x8)
    0x686: v686(0x695) = CONST 
    0x68b: v68b(0xffffffff) = CONST 
    0x690: v690(0x1d69) = CONST 
    0x693: v693(0x1d69) = AND v690(0x1d69), v68b(0xffffffff)
    0x694: v694_0 = CALLPRIVATE v693(0x1d69), v63c_0, v685, v686(0x695)

    Begin block 0x695
    prev=[0x669], succ=[0x699]
    =================================
    0x696: v696(0x8) = CONST 
    0x698: SSTORE v696(0x8), v694_0
    0x5340: v5340(0x699) = CONST 
    0x5360: JUMP v5340(0x699)

    Begin block 0x699
    prev=[0x612, 0x695], succ=[0x6c2]
    =================================
    0x699_0x3: v699_3 = PHI v611_0, v603_0
    0x69a: v69a(0x1) = CONST 
    0x69c: v69c(0xa0) = CONST 
    0x69e: v69e(0x2) = CONST 
    0x6a0: v6a0(0x10000000000000000000000000000000000000000) = EXP v69e(0x2), v69c(0xa0)
    0x6a1: v6a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a0(0x10000000000000000000000000000000000000000), v69a(0x1)
    0x6a2: v6a2 = ADDRESS 
    0x6a3: v6a3 = AND v6a2, v6a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x6a4: v6a4(0x0) = CONST 
    0x6a8: MSTORE v6a4(0x0), v6a3
    0x6a9: v6a9(0xd) = CONST 
    0x6ab: v6ab(0x20) = CONST 
    0x6ad: MSTORE v6ab(0x20), v6a9(0xd)
    0x6ae: v6ae(0x40) = CONST 
    0x6b1: v6b1 = SHA3 v6a4(0x0), v6ae(0x40)
    0x6b2: v6b2 = SLOAD v6b1
    0x6b3: v6b3(0x6c2) = CONST 
    0x6b8: v6b8(0xffffffff) = CONST 
    0x6bd: v6bd(0x1d2c) = CONST 
    0x6c0: v6c0(0x1d2c) = AND v6bd(0x1d2c), v6b8(0xffffffff)
    0x6c1: v6c1_0 = CALLPRIVATE v6c0(0x1d2c), v699_3, v6b2, v6b3(0x6c2)

    Begin block 0x6c2
    prev=[0x699], succ=[0x6f8]
    =================================
    0x6c2_0x4: v6c2_4 = PHI v611_0, v603_0
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5(0xa0) = CONST 
    0x6c7: v6c7(0x2) = CONST 
    0x6c9: v6c9(0x10000000000000000000000000000000000000000) = EXP v6c7(0x2), v6c5(0xa0)
    0x6ca: v6ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c9(0x10000000000000000000000000000000000000000), v6c3(0x1)
    0x6cb: v6cb = ADDRESS 
    0x6cd: v6cd = AND v6ca(0xffffffffffffffffffffffffffffffffffffffff), v6cb
    0x6ce: v6ce(0x0) = CONST 
    0x6d2: MSTORE v6ce(0x0), v6cd
    0x6d3: v6d3(0xd) = CONST 
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: MSTORE v6d5(0x20), v6d3(0xd)
    0x6d8: v6d8(0x40) = CONST 
    0x6dc: v6dc = SHA3 v6ce(0x0), v6d8(0x40)
    0x6e0: SSTORE v6dc, v6c1_0
    0x6e1: v6e1 = CALLER 
    0x6e4: v6e4 = AND v6ca(0xffffffffffffffffffffffffffffffffffffffff), v6e1
    0x6e6: MSTORE v6ce(0x0), v6e4
    0x6e7: v6e7 = SHA3 v6ce(0x0), v6d8(0x40)
    0x6e8: v6e8 = SLOAD v6e7
    0x6e9: v6e9(0x6f8) = CONST 
    0x6ee: v6ee(0xffffffff) = CONST 
    0x6f3: v6f3(0x1d69) = CONST 
    0x6f6: v6f6(0x1d69) = AND v6f3(0x1d69), v6ee(0xffffffff)
    0x6f7: v6f7_0 = CALLPRIVATE v6f6(0x1d69), v6c2_4, v6e8, v6e9(0x6f8)

    Begin block 0x6f8
    prev=[0x6c2], succ=[0x744]
    =================================
    0x6f9: v6f9(0x1) = CONST 
    0x6fb: v6fb(0xa0) = CONST 
    0x6fd: v6fd(0x2) = CONST 
    0x6ff: v6ff(0x10000000000000000000000000000000000000000) = EXP v6fd(0x2), v6fb(0xa0)
    0x700: v700(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ff(0x10000000000000000000000000000000000000000), v6f9(0x1)
    0x701: v701 = CALLER 
    0x703: v703 = AND v700(0xffffffffffffffffffffffffffffffffffffffff), v701
    0x704: v704(0x0) = CONST 
    0x708: MSTORE v704(0x0), v703
    0x709: v709(0xd) = CONST 
    0x70b: v70b(0x20) = CONST 
    0x70d: MSTORE v70b(0x20), v709(0xd)
    0x70e: v70e(0x40) = CONST 
    0x711: v711 = SHA3 v704(0x0), v70e(0x40)
    0x715: SSTORE v711, v6f7_0
    0x716: v716(0x3) = CONST 
    0x718: v718 = SLOAD v716(0x3)
    0x719: v719(0x8) = CONST 
    0x71b: v71b = SLOAD v719(0x8)
    0x71e: v71e = AND v700(0xffffffffffffffffffffffffffffffffffffffff), v718
    0x720: v720(0x8fc) = CONST 
    0x724: v724(0x75c) = CONST 
    0x728: v728(0x64) = CONST 
    0x72b: v72b(0x4e8ad) = CONST 
    0x72f: v72f(0x5) = CONST 
    0x732: v732(0x744) = CONST 
    0x736: v736 = ADDRESS 
    0x737: v737 = AND v736, v700(0xffffffffffffffffffffffffffffffffffffffff)
    0x738: v738 = BALANCE v737
    0x73a: v73a(0xffffffff) = CONST 
    0x73f: v73f(0x1d2c) = CONST 
    0x742: v742(0x1d2c) = AND v73f(0x1d2c), v73a(0xffffffff)
    0x743: v743_0 = CALLPRIVATE v742(0x1d2c), v71b, v738, v732(0x744)

    Begin block 0x744
    prev=[0x6f8], succ=[0x4e8ad]
    =================================
    0x746: v746(0xffffffff) = CONST 
    0x74b: v74b(0x1d83) = CONST 
    0x74e: v74e(0x1d83) = AND v74b(0x1d83), v746(0xffffffff)
    0x74f: v74f_0 = CALLPRIVATE v74e(0x1d83), v72f(0x5), v743_0, v72b(0x4e8ad)

    Begin block 0x4e8ad
    prev=[0x744], succ=[0x75c]
    =================================
    0x4e8af: v4e8af(0xffffffff) = CONST 
    0x4e8b4: v4e8b4(0x1dae) = CONST 
    0x4e8b7: v4e8b7(0x1dae) = AND v4e8b4(0x1dae), v4e8af(0xffffffff)
    0x4e8b8: v4e8b8_0 = CALLPRIVATE v4e8b7(0x1dae), v728(0x64), v74f_0, v724(0x75c)

    Begin block 0x75c
    prev=[0x4e8ad], succ=[0x77d, 0x781]
    =================================
    0x75f: v75f = ISZERO v4e8b8_0
    0x760: v760 = MUL v75f, v720(0x8fc)
    0x762: v762(0x40) = CONST 
    0x764: v764 = MLOAD v762(0x40)
    0x765: v765(0x0) = CONST 
    0x767: v767(0x40) = CONST 
    0x769: v769 = MLOAD v767(0x40)
    0x76c: v76c = SUB v764, v769
    0x771: v771 = CALL v760, v71e, v4e8b8_0, v769, v76c, v769, v765(0x0)
    0x777: v777 = ISZERO v771
    0x778: v778 = ISZERO v777
    0x779: v779(0x781) = CONST 
    0x77c: JUMPI v779(0x781), v778

    Begin block 0x77d
    prev=[0x75c], succ=[]
    =================================
    0x77d: v77d(0x0) = CONST 
    0x780: REVERT v77d(0x0), v77d(0x0)

    Begin block 0x781
    prev=[0x75c], succ=[0x7aa]
    =================================
    0x782: v782(0x5) = CONST 
    0x784: v784 = SLOAD v782(0x5)
    0x785: v785(0x8) = CONST 
    0x787: v787 = SLOAD v785(0x8)
    0x788: v788(0x1) = CONST 
    0x78a: v78a(0xa0) = CONST 
    0x78c: v78c(0x2) = CONST 
    0x78e: v78e(0x10000000000000000000000000000000000000000) = EXP v78c(0x2), v78a(0xa0)
    0x78f: v78f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78e(0x10000000000000000000000000000000000000000), v788(0x1)
    0x792: v792 = AND v78f(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x794: v794(0x8fc) = CONST 
    0x798: v798(0x7aa) = CONST 
    0x79c: v79c = ADDRESS 
    0x79d: v79d = AND v79c, v78f(0xffffffffffffffffffffffffffffffffffffffff)
    0x79e: v79e = BALANCE v79d
    0x7a0: v7a0(0xffffffff) = CONST 
    0x7a5: v7a5(0x1d2c) = CONST 
    0x7a8: v7a8(0x1d2c) = AND v7a5(0x1d2c), v7a0(0xffffffff)
    0x7a9: v7a9_0 = CALLPRIVATE v7a8(0x1d2c), v787, v79e, v798(0x7aa)

    Begin block 0x7aa
    prev=[0x781], succ=[0x7cb, 0x7cf]
    =================================
    0x7ad: v7ad = ISZERO v7a9_0
    0x7ae: v7ae = MUL v7ad, v794(0x8fc)
    0x7b0: v7b0(0x40) = CONST 
    0x7b2: v7b2 = MLOAD v7b0(0x40)
    0x7b3: v7b3(0x0) = CONST 
    0x7b5: v7b5(0x40) = CONST 
    0x7b7: v7b7 = MLOAD v7b5(0x40)
    0x7ba: v7ba = SUB v7b2, v7b7
    0x7bf: v7bf = CALL v7ae, v792, v7a9_0, v7b7, v7ba, v7b7, v7b3(0x0)
    0x7c5: v7c5 = ISZERO v7bf
    0x7c6: v7c6 = ISZERO v7c5
    0x7c7: v7c7(0x7cf) = CONST 
    0x7ca: JUMPI v7c7(0x7cf), v7c6

    Begin block 0x7cb
    prev=[0x7aa], succ=[]
    =================================
    0x7cb: v7cb(0x0) = CONST 
    0x7ce: REVERT v7cb(0x0), v7cb(0x0)

    Begin block 0x7cf
    prev=[0x7aa], succ=[0x7d7]
    =================================
    0x7d0: v7d0(0x7d7) = CONST 
    0x7d3: v7d3(0x1dc5) = CONST 
    0x7d6: CALLPRIVATE v7d3(0x1dc5), v7d0(0x7d7)

    Begin block 0x7d7
    prev=[0x7cf], succ=[]
    =================================
    0x7d7_0x3: v7d7_3 = PHI v611_0, v603_0
    0x7d8: v7d8 = CALLER 
    0x7d9: v7d9(0x1) = CONST 
    0x7db: v7db(0xa0) = CONST 
    0x7dd: v7dd(0x2) = CONST 
    0x7df: v7df(0x10000000000000000000000000000000000000000) = EXP v7dd(0x2), v7db(0xa0)
    0x7e0: v7e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7df(0x10000000000000000000000000000000000000000), v7d9(0x1)
    0x7e1: v7e1 = AND v7e0(0xffffffffffffffffffffffffffffffffffffffff), v7d8
    0x7e2: v7e2 = ADDRESS 
    0x7e3: v7e3(0x1) = CONST 
    0x7e5: v7e5(0xa0) = CONST 
    0x7e7: v7e7(0x2) = CONST 
    0x7e9: v7e9(0x10000000000000000000000000000000000000000) = EXP v7e7(0x2), v7e5(0xa0)
    0x7ea: v7ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e9(0x10000000000000000000000000000000000000000), v7e3(0x1)
    0x7eb: v7eb = AND v7ea(0xffffffffffffffffffffffffffffffffffffffff), v7e2
    0x7ec: v7ec(0x0) = CONST 
    0x7ef: v7ef = MLOAD v7ec(0x0)
    0x7f0: v7f0(0x20) = CONST 
    0x7f2: v7f2(0x1f58) = CONST 
    0x7fa: MSTORE v7ec(0x0), v7ef
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x801: MSTORE v7fe, v7d7_3
    0x802: v802(0x20) = CONST 
    0x804: v804 = ADD v802(0x20), v7fe
    0x805: v805(0x40) = CONST 
    0x807: v807 = MLOAD v805(0x40)
    0x80a: v80a = SUB v804, v807
    0x80c: LOG3 v807, v80a, v17a366(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7eb, v7e1
    0x80d: v80d(0x6) = CONST 
    0x80f: v80f = SLOAD v80d(0x6)
    0x810: v810 = CALLER 
    0x811: v811(0x1) = CONST 
    0x813: v813(0xa0) = CONST 
    0x815: v815(0x2) = CONST 
    0x817: v817(0x10000000000000000000000000000000000000000) = EXP v815(0x2), v813(0xa0)
    0x818: v818(0xffffffffffffffffffffffffffffffffffffffff) = SUB v817(0x10000000000000000000000000000000000000000), v811(0x1)
    0x819: v819 = AND v818(0xffffffffffffffffffffffffffffffffffffffff), v810
    0x81a: v81a(0x5fb60baabe7cf733eb57af000c64fd127b00865bcc5f520b73e6d8290a37211c) = CONST 
    0x83c: v83c(0x40) = CONST 
    0x83e: v83e = MLOAD v83c(0x40)
    0x841: MSTORE v83e, v7d7_3
    0x842: v842(0x20) = CONST 
    0x844: v844 = ADD v842(0x20), v83e
    0x845: v845(0x40) = CONST 
    0x847: v847 = MLOAD v845(0x40)
    0x84a: v84a = SUB v844, v847
    0x84c: LOG3 v847, v84a, v81a(0x5fb60baabe7cf733eb57af000c64fd127b00865bcc5f520b73e6d8290a37211c), v819, v80f
    0x852: RETURNPRIVATE v577arg0
    0x17a366: v17a366(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

function 0x853(v853arg0) private {
    Begin block 0x853
    prev=[], succ=[0x85b]
    =================================
    0x854: v854(0x85b) = CONST 
    0x857: v857(0x1f45) = CONST 
    0x85a: v85a_0 = CALLPRIVATE v857(0x1f45), v854(0x85b)

    Begin block 0x85b
    prev=[0x853], succ=[0x8ab, 0x4e8d8]
    =================================
    0x85c: v85c(0x9) = CONST 
    0x85f: v85f = SLOAD v85c(0x9)
    0x860: v860(0x1) = CONST 
    0x863: v863(0x1) = CONST 
    0x865: v865 = AND v863(0x1), v85f
    0x866: v866 = ISZERO v865
    0x867: v867(0x100) = CONST 
    0x86a: v86a = MUL v867(0x100), v866
    0x86b: v86b = SUB v86a, v860(0x1)
    0x86c: v86c = AND v86b, v85f
    0x86d: v86d(0x2) = CONST 
    0x870: v870 = DIV v86c, v86d(0x2)
    0x872: v872(0x1f) = CONST 
    0x874: v874 = ADD v872(0x1f), v870
    0x875: v875(0x20) = CONST 
    0x879: v879 = DIV v874, v875(0x20)
    0x87a: v87a = MUL v879, v875(0x20)
    0x87b: v87b(0x20) = CONST 
    0x87d: v87d = ADD v87b(0x20), v87a
    0x87e: v87e(0x40) = CONST 
    0x880: v880 = MLOAD v87e(0x40)
    0x883: v883 = ADD v880, v87d
    0x884: v884(0x40) = CONST 
    0x886: MSTORE v884(0x40), v883
    0x88d: MSTORE v880, v870
    0x88e: v88e(0x20) = CONST 
    0x890: v890 = ADD v88e(0x20), v880
    0x893: v893 = SLOAD v85c(0x9)
    0x894: v894(0x1) = CONST 
    0x897: v897(0x1) = CONST 
    0x899: v899 = AND v897(0x1), v893
    0x89a: v89a = ISZERO v899
    0x89b: v89b(0x100) = CONST 
    0x89e: v89e = MUL v89b(0x100), v89a
    0x89f: v89f = SUB v89e, v894(0x1)
    0x8a0: v8a0 = AND v89f, v893
    0x8a1: v8a1(0x2) = CONST 
    0x8a4: v8a4 = DIV v8a0, v8a1(0x2)
    0x8a6: v8a6 = ISZERO v8a4
    0x8a7: v8a7(0x4e8d8) = CONST 
    0x8aa: JUMPI v8a7(0x4e8d8), v8a6

    Begin block 0x8ab
    prev=[0x85b], succ=[0x8b3, 0x8c60x853]
    =================================
    0x8ac: v8ac(0x1f) = CONST 
    0x8ae: v8ae = LT v8ac(0x1f), v8a4
    0x8af: v8af(0x8c6) = CONST 
    0x8b2: JUMPI v8af(0x8c6), v8ae

    Begin block 0x8b3
    prev=[0x8ab], succ=[0x55167]
    =================================
    0x8b3: v8b3(0x100) = CONST 
    0x8b8: v8b8 = SLOAD v85c(0x9)
    0x8b9: v8b9 = DIV v8b8, v8b3(0x100)
    0x8ba: v8ba = MUL v8b9, v8b3(0x100)
    0x8bc: MSTORE v890, v8ba
    0x8be: v8be(0x20) = CONST 
    0x8c0: v8c0 = ADD v8be(0x20), v890
    0x8c2: v8c2(0x55167) = CONST 
    0x8c5: JUMP v8c2(0x55167)

    Begin block 0x55167
    prev=[0x8b3], succ=[0xaaa01]
    =================================
    0x5b9b6: v5b9b6(0xaaa01) = CONST 
    0x5b9d6: JUMP v5b9b6(0xaaa01)

    Begin block 0xaaa01
    prev=[0x55167], succ=[]
    =================================
    0xaaa03: RETURNPRIVATE v853arg0, v880

    Begin block 0x8c60x853
    prev=[0x8ab], succ=[0x8d40x853]
    =================================
    0x8c80x853: v8538c8 = ADD v890, v8a4
    0x8cb0x853: v8538cb(0x0) = CONST 
    0x8cd0x853: MSTORE v8538cb(0x0), v85c(0x9)
    0x8ce0x853: v8538ce(0x20) = CONST 
    0x8d00x853: v8538d0(0x0) = CONST 
    0x8d20x853: v8538d2 = SHA3 v8538d0(0x0), v8538ce(0x20)
    0x5d400x853: v8535d40(0x8d4) = CONST 
    0x5d600x853: JUMP v8535d40(0x8d4)

    Begin block 0x8d40x853
    prev=[0x8d40x853, 0x8c60x853], succ=[0x8e80x853, 0x8d40x853]
    =================================
    0x8d40x853_0x0: v8d4853_0 = PHI v890, v8538e0
    0x8d40x853_0x1: v8d4853_1 = PHI v8538d2, v8538dc
    0x8d60x853: v8538d6 = SLOAD v8d4853_1
    0x8d80x853: MSTORE v8d4853_0, v8538d6
    0x8da0x853: v8538da(0x1) = CONST 
    0x8dc0x853: v8538dc = ADD v8538da(0x1), v8d4853_1
    0x8de0x853: v8538de(0x20) = CONST 
    0x8e00x853: v8538e0 = ADD v8538de(0x20), v8d4853_0
    0x8e30x853: v8538e3 = GT v8538c8, v8538e0
    0x8e40x853: v8538e4(0x8d4) = CONST 
    0x8e70x853: JUMPI v8538e4(0x8d4), v8538e3

    Begin block 0x8e80x853
    prev=[0x8d40x853], succ=[0xa40c30x853]
    =================================
    0x8ea0x853: v8538ea = SUB v8538e0, v8538c8
    0x8eb0x853: v8538eb(0x1f) = CONST 
    0x8ed0x853: v8538ed = AND v8538eb(0x1f), v8538ea
    0x8ef0x853: v8538ef = ADD v8538c8, v8538ed
    0x67400x853: v8536740(0xa40c3) = CONST 
    0x67600x853: JUMP v8536740(0xa40c3)

    Begin block 0xa40c30x853
    prev=[0x8e80x853], succ=[0xaaa6b0x853]
    =================================
    0xaa9120x853: v853aa912(0xaaa6b) = CONST 
    0xaa9320x853: JUMP v853aa912(0xaaa6b)

    Begin block 0xaaa6b0x853
    prev=[0xa40c30x853], succ=[]
    =================================
    0xaaa6d0x853: RETURNPRIVATE v853arg0, v880

    Begin block 0x4e8d8
    prev=[0x85b], succ=[0xaaa23]
    =================================
    0x55127: v55127(0xaaa23) = CONST 
    0x55147: JUMP v55127(0xaaa23)

    Begin block 0xaaa23
    prev=[0x4e8d8], succ=[]
    =================================
    0xaaa25: RETURNPRIVATE v853arg0, v880

}

function 0xddc(vddcarg0) private {
    Begin block 0xddc
    prev=[], succ=[0xde6]
    =================================
    0xddd: vddd(0x0) = CONST 
    0xddf: vddf(0xde6) = CONST 
    0xde2: vde2(0x1ccd) = CONST 
    0xde5: vde5_0 = CALLPRIVATE vde2(0x1ccd), vddf(0xde6)

    Begin block 0xde6
    prev=[0xddc], succ=[]
    =================================
    0xdea: RETURNPRIVATE vddcarg0, vde5_0

}

function 0xec1(vec1arg0, vec1arg1, vec1arg2, vec1arg3) private {
    Begin block 0xec1
    prev=[], succ=[0xedf, 0xefe]
    =================================
    0xec2: vec2(0x3) = CONST 
    0xec4: vec4 = SLOAD vec2(0x3)
    0xec5: vec5(0x0) = CONST 
    0xec8: vec8(0x2) = CONST 
    0xecb: vecb = CALLER 
    0xecc: vecc(0x1) = CONST 
    0xece: vece(0xa0) = CONST 
    0xed0: ved0(0x2) = CONST 
    0xed2: ved2(0x10000000000000000000000000000000000000000) = EXP ved0(0x2), vece(0xa0)
    0xed3: ved3(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved2(0x10000000000000000000000000000000000000000), vecc(0x1)
    0xed6: ved6 = AND ved3(0xffffffffffffffffffffffffffffffffffffffff), vecb
    0xed8: ved8 = AND vec4, ved3(0xffffffffffffffffffffffffffffffffffffffff)
    0xed9: ved9 = EQ ved8, ved6
    0xedb: vedb(0xefe) = CONST 
    0xede: JUMPI vedb(0xefe), ved9

    Begin block 0xedf
    prev=[0xec1], succ=[0xeea, 0xeeb]
    =================================
    0xee1: vee1(0x2) = CONST 
    0xee4: vee4 = GT vec8(0x2), vee1(0x2)
    0xee5: vee5 = ISZERO vee4
    0xee6: vee6(0xeeb) = CONST 
    0xee9: JUMPI vee6(0xeeb), vee5

    Begin block 0xeea
    prev=[0xedf], succ=[]
    =================================
    0xeea: THROW 

    Begin block 0xeeb
    prev=[0xedf], succ=[0xefb, 0xefc]
    =================================
    0xeec: veec(0x0) = CONST 
    0xeee: veee = SLOAD veec(0x0)
    0xeef: veef(0xff) = CONST 
    0xef1: vef1 = AND veef(0xff), veee
    0xef2: vef2(0x2) = CONST 
    0xef5: vef5 = GT vef1, vef2(0x2)
    0xef6: vef6 = ISZERO vef5
    0xef7: vef7(0xefc) = CONST 
    0xefa: JUMPI vef7(0xefc), vef6

    Begin block 0xefb
    prev=[0xeeb], succ=[]
    =================================
    0xefb: THROW 

    Begin block 0xefc
    prev=[0xeeb], succ=[0xefe]
    =================================
    0xefd: vefd = EQ vef1, vec8(0x2)
    0xe940: ve940(0xefe) = CONST 
    0xe960: JUMP ve940(0xefe)

    Begin block 0xefe
    prev=[0xec1, 0xefc], succ=[0xf05, 0xf09]
    =================================
    0xefe_0x0: vefe_0 = PHI ved9, vefd
    0xeff: veff = ISZERO vefe_0
    0xf00: vf00 = ISZERO veff
    0xf01: vf01(0xf09) = CONST 
    0xf04: JUMPI vf01(0xf09), vf00

    Begin block 0xf05
    prev=[0xefe], succ=[]
    =================================
    0xf05: vf05(0x0) = CONST 
    0xf08: REVERT vf05(0x0), vf05(0x0)

    Begin block 0xf09
    prev=[0xefe], succ=[0xf1d, 0xf34]
    =================================
    0xf0b: vf0b(0x1) = CONST 
    0xf0d: vf0d(0xa0) = CONST 
    0xf0f: vf0f(0x2) = CONST 
    0xf11: vf11(0x10000000000000000000000000000000000000000) = EXP vf0f(0x2), vf0d(0xa0)
    0xf12: vf12(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf11(0x10000000000000000000000000000000000000000), vf0b(0x1)
    0xf14: vf14 = AND vec1arg2, vf12(0xffffffffffffffffffffffffffffffffffffffff)
    0xf15: vf15 = ISZERO vf14
    0xf17: vf17 = ISZERO vf15
    0xf19: vf19(0xf34) = CONST 
    0xf1c: JUMPI vf19(0xf34), vf15

    Begin block 0xf1d
    prev=[0xf09], succ=[0xf34]
    =================================
    0xf1e: vf1e = ADDRESS 
    0xf1f: vf1f(0x1) = CONST 
    0xf21: vf21(0xa0) = CONST 
    0xf23: vf23(0x2) = CONST 
    0xf25: vf25(0x10000000000000000000000000000000000000000) = EXP vf23(0x2), vf21(0xa0)
    0xf26: vf26(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf25(0x10000000000000000000000000000000000000000), vf1f(0x1)
    0xf27: vf27 = AND vf26(0xffffffffffffffffffffffffffffffffffffffff), vf1e
    0xf29: vf29(0x1) = CONST 
    0xf2b: vf2b(0xa0) = CONST 
    0xf2d: vf2d(0x2) = CONST 
    0xf2f: vf2f(0x10000000000000000000000000000000000000000) = EXP vf2d(0x2), vf2b(0xa0)
    0xf30: vf30(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2f(0x10000000000000000000000000000000000000000), vf29(0x1)
    0xf31: vf31 = AND vf30(0xffffffffffffffffffffffffffffffffffffffff), vec1arg2
    0xf32: vf32 = EQ vf31, vf27
    0xf33: vf33 = ISZERO vf32
    0xf340: vf340(0xf34) = CONST 
    0xf360: JUMP vf340(0xf34)

    Begin block 0xf34
    prev=[0xf09, 0xf1d], succ=[0xf3b, 0xf3f]
    =================================
    0xf34_0x0: vf34_0 = PHI vf17, vf33
    0xf35: vf35 = ISZERO vf34_0
    0xf36: vf36 = ISZERO vf35
    0xf37: vf37(0xf3f) = CONST 
    0xf3a: JUMPI vf37(0xf3f), vf36

    Begin block 0xf3b
    prev=[0xf34], succ=[]
    =================================
    0xf3b: vf3b(0x0) = CONST 
    0xf3e: REVERT vf3b(0x0), vf3b(0x0)

    Begin block 0xf3f
    prev=[0xf34], succ=[0xf68]
    =================================
    0xf40: vf40(0x1) = CONST 
    0xf42: vf42(0xa0) = CONST 
    0xf44: vf44(0x2) = CONST 
    0xf46: vf46(0x10000000000000000000000000000000000000000) = EXP vf44(0x2), vf42(0xa0)
    0xf47: vf47(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf46(0x10000000000000000000000000000000000000000), vf40(0x1)
    0xf48: vf48 = CALLER 
    0xf49: vf49 = AND vf48, vf47(0xffffffffffffffffffffffffffffffffffffffff)
    0xf4a: vf4a(0x0) = CONST 
    0xf4e: MSTORE vf4a(0x0), vf49
    0xf4f: vf4f(0xd) = CONST 
    0xf51: vf51(0x20) = CONST 
    0xf53: MSTORE vf51(0x20), vf4f(0xd)
    0xf54: vf54(0x40) = CONST 
    0xf57: vf57 = SHA3 vf4a(0x0), vf54(0x40)
    0xf58: vf58 = SLOAD vf57
    0xf59: vf59(0xf68) = CONST 
    0xf5e: vf5e(0xffffffff) = CONST 
    0xf63: vf63(0x1d2c) = CONST 
    0xf66: vf66(0x1d2c) = AND vf63(0x1d2c), vf5e(0xffffffff)
    0xf67: vf67_0 = CALLPRIVATE vf66(0x1d2c), vec1arg1, vf58, vf59(0xf68)

    Begin block 0xf68
    prev=[0xf3f], succ=[0xf9d]
    =================================
    0xf69: vf69(0x1) = CONST 
    0xf6b: vf6b(0xa0) = CONST 
    0xf6d: vf6d(0x2) = CONST 
    0xf6f: vf6f(0x10000000000000000000000000000000000000000) = EXP vf6d(0x2), vf6b(0xa0)
    0xf70: vf70(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf6f(0x10000000000000000000000000000000000000000), vf69(0x1)
    0xf71: vf71 = CALLER 
    0xf73: vf73 = AND vf70(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0xf74: vf74(0x0) = CONST 
    0xf78: MSTORE vf74(0x0), vf73
    0xf79: vf79(0xd) = CONST 
    0xf7b: vf7b(0x20) = CONST 
    0xf7d: MSTORE vf7b(0x20), vf79(0xd)
    0xf7e: vf7e(0x40) = CONST 
    0xf82: vf82 = SHA3 vf74(0x0), vf7e(0x40)
    0xf86: SSTORE vf82, vf67_0
    0xf89: vf89 = AND vec1arg2, vf70(0xffffffffffffffffffffffffffffffffffffffff)
    0xf8b: MSTORE vf74(0x0), vf89
    0xf8c: vf8c = SHA3 vf74(0x0), vf7e(0x40)
    0xf8d: vf8d = SLOAD vf8c
    0xf8e: vf8e(0xf9d) = CONST 
    0xf93: vf93(0xffffffff) = CONST 
    0xf98: vf98(0x1d69) = CONST 
    0xf9b: vf9b(0x1d69) = AND vf98(0x1d69), vf93(0xffffffff)
    0xf9c: vf9c_0 = CALLPRIVATE vf9b(0x1d69), vec1arg1, vf8d, vf8e(0xf9d)

    Begin block 0xf9d
    prev=[0xf68], succ=[0x1ddd]
    =================================
    0xf9e: vf9e(0x1) = CONST 
    0xfa0: vfa0(0xa0) = CONST 
    0xfa2: vfa2(0x2) = CONST 
    0xfa4: vfa4(0x10000000000000000000000000000000000000000) = EXP vfa2(0x2), vfa0(0xa0)
    0xfa5: vfa5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa4(0x10000000000000000000000000000000000000000), vf9e(0x1)
    0xfa8: vfa8 = AND vec1arg2, vfa5(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa9: vfa9(0x0) = CONST 
    0xfad: MSTORE vfa9(0x0), vfa8
    0xfae: vfae(0xd) = CONST 
    0xfb0: vfb0(0x20) = CONST 
    0xfb2: MSTORE vfb0(0x20), vfae(0xd)
    0xfb3: vfb3(0x40) = CONST 
    0xfb8: vfb8 = SHA3 vfa9(0x0), vfb3(0x40)
    0xfbc: SSTORE vfb8, vf9c_0
    0xfbe: vfbe = CALLER 
    0xfc1: vfc1 = AND vfa5(0xffffffffffffffffffffffffffffffffffffffff), vfbe
    0xfc3: vfc3(0x0) = CONST 
    0xfc6: vfc6 = MLOAD vfc3(0x0)
    0xfc7: vfc7(0x20) = CONST 
    0xfc9: vfc9(0x1f58) = CONST 
    0xfd1: MSTORE vfc3(0x0), vfc6
    0xfd5: vfd5 = MLOAD vfb3(0x40)
    0xfd8: MSTORE vfd5, vec1arg1
    0xfd9: vfd9(0x20) = CONST 
    0xfdb: vfdb = ADD vfd9(0x20), vfd5
    0xfdc: vfdc(0x40) = CONST 
    0xfde: vfde = MLOAD vfdc(0x40)
    0xfe1: vfe1 = SUB vfdb, vfde
    0xfe3: LOG3 vfde, vfe1, v17cb66(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfc1, vfa8
    0xfe4: vfe4(0xfec) = CONST 
    0xfe8: vfe8(0x1ddd) = CONST 
    0xfeb: JUMP vfe8(0x1ddd)
    0x17cb66: v17cb66(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1ddd
    prev=[0xf9d], succ=[0xfec]
    =================================
    0x1dde: v1dde(0x0) = CONST 
    0x1de1: v1de1 = EXTCODESIZE vec1arg2
    0x1de2: v1de2 = GT v1de1, v1dde(0x0)
    0x1de4: JUMP vfe4(0xfec)

    Begin block 0xfec
    prev=[0x1ddd], succ=[0xff2, 0x10b1]
    =================================
    0xfed: vfed = ISZERO v1de2
    0xfee: vfee(0x10b1) = CONST 
    0xff1: JUMPI vfee(0x10b1), vfed

    Begin block 0xff2
    prev=[0xfec], succ=[0x1de5]
    =================================
    0xff2: vff2(0xffc) = CONST 
    0xff8: vff8(0x1de5) = CONST 
    0xffb: JUMP vff8(0x1de5)

    Begin block 0x1de5
    prev=[0xff2], succ=[0x1e6f]
    =================================
    0x1de7: v1de7(0x1) = CONST 
    0x1de9: v1de9(0xa0) = CONST 
    0x1deb: v1deb(0x2) = CONST 
    0x1ded: v1ded(0x10000000000000000000000000000000000000000) = EXP v1deb(0x2), v1de9(0xa0)
    0x1dee: v1dee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ded(0x10000000000000000000000000000000000000000), v1de7(0x1)
    0x1df0: v1df0 = AND vec1arg2, v1dee(0xffffffffffffffffffffffffffffffffffffffff)
    0x1df1: v1df1(0xc0ee0b8a) = CONST 
    0x1df6: v1df6 = CALLER 
    0x1df9: v1df9(0x0) = CONST 
    0x1dfb: v1dfb(0x40) = CONST 
    0x1dfd: v1dfd = MLOAD v1dfb(0x40)
    0x1dfe: v1dfe(0x20) = CONST 
    0x1e00: v1e00 = ADD v1dfe(0x20), v1dfd
    0x1e01: MSTORE v1e00, v1df9(0x0)
    0x1e02: v1e02(0x40) = CONST 
    0x1e04: v1e04 = MLOAD v1e02(0x40)
    0x1e06: v1e06(0xffffffff) = CONST 
    0x1e0b: v1e0b(0xc0ee0b8a) = AND v1e06(0xffffffff), v1df1(0xc0ee0b8a)
    0x1e0c: v1e0c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1e2a: v1e2a(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v1e0c(0x100000000000000000000000000000000000000000000000000000000), v1e0b(0xc0ee0b8a)
    0x1e2c: MSTORE v1e04, v1e2a(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x1e2d: v1e2d(0x4) = CONST 
    0x1e2f: v1e2f = ADD v1e2d(0x4), v1e04
    0x1e32: v1e32(0x1) = CONST 
    0x1e34: v1e34(0xa0) = CONST 
    0x1e36: v1e36(0x2) = CONST 
    0x1e38: v1e38(0x10000000000000000000000000000000000000000) = EXP v1e36(0x2), v1e34(0xa0)
    0x1e39: v1e39(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e38(0x10000000000000000000000000000000000000000), v1e32(0x1)
    0x1e3a: v1e3a = AND v1e39(0xffffffffffffffffffffffffffffffffffffffff), v1df6
    0x1e3b: v1e3b(0x1) = CONST 
    0x1e3d: v1e3d(0xa0) = CONST 
    0x1e3f: v1e3f(0x2) = CONST 
    0x1e41: v1e41(0x10000000000000000000000000000000000000000) = EXP v1e3f(0x2), v1e3d(0xa0)
    0x1e42: v1e42(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e41(0x10000000000000000000000000000000000000000), v1e3b(0x1)
    0x1e43: v1e43 = AND v1e42(0xffffffffffffffffffffffffffffffffffffffff), v1e3a
    0x1e45: MSTORE v1e2f, v1e43
    0x1e46: v1e46(0x20) = CONST 
    0x1e48: v1e48 = ADD v1e46(0x20), v1e2f
    0x1e4b: MSTORE v1e48, vec1arg1
    0x1e4c: v1e4c(0x20) = CONST 
    0x1e4e: v1e4e = ADD v1e4c(0x20), v1e48
    0x1e50: v1e50(0x20) = CONST 
    0x1e52: v1e52 = ADD v1e50(0x20), v1e4e
    0x1e55: v1e55 = SUB v1e52, v1e2f
    0x1e57: MSTORE v1e4e, v1e55
    0x1e5b: v1e5b = MLOAD vec1arg0
    0x1e5d: MSTORE v1e52, v1e5b
    0x1e5e: v1e5e(0x20) = CONST 
    0x1e60: v1e60 = ADD v1e5e(0x20), v1e52
    0x1e64: v1e64 = MLOAD vec1arg0
    0x1e66: v1e66(0x20) = CONST 
    0x1e68: v1e68 = ADD v1e66(0x20), vec1arg0
    0x1e6d: v1e6d(0x0) = CONST 
    0x20140: v20140(0x1e6f) = CONST 
    0x20160: JUMP v20140(0x1e6f)

    Begin block 0x1e6f
    prev=[0x1de5, 0x1e78], succ=[0x1e78, 0x1e87]
    =================================
    0x1e6f_0x0: v1e6f_0 = PHI v1e6d(0x0), v1e82
    0x1e72: v1e72 = LT v1e6f_0, v1e64
    0x1e73: v1e73 = ISZERO v1e72
    0x1e74: v1e74(0x1e87) = CONST 
    0x1e77: JUMPI v1e74(0x1e87), v1e73

    Begin block 0x1e78
    prev=[0x1e6f], succ=[0x1e6f]
    =================================
    0x1e78_0x0: v1e78_0 = PHI v1e6d(0x0), v1e82
    0x1e7a: v1e7a = ADD v1e68, v1e78_0
    0x1e7b: v1e7b = MLOAD v1e7a
    0x1e7e: v1e7e = ADD v1e78_0, v1e60
    0x1e7f: MSTORE v1e7e, v1e7b
    0x1e80: v1e80(0x20) = CONST 
    0x1e82: v1e82 = ADD v1e80(0x20), v1e78_0
    0x1e83: v1e83(0x1e6f) = CONST 
    0x1e86: JUMP v1e83(0x1e6f)

    Begin block 0x1e87
    prev=[0x1e6f], succ=[0x1e9b, 0x1eb4]
    =================================
    0x1e90: v1e90 = ADD v1e64, v1e60
    0x1e92: v1e92(0x1f) = CONST 
    0x1e94: v1e94 = AND v1e92(0x1f), v1e64
    0x1e96: v1e96 = ISZERO v1e94
    0x1e97: v1e97(0x1eb4) = CONST 
    0x1e9a: JUMPI v1e97(0x1eb4), v1e96

    Begin block 0x1e9b
    prev=[0x1e87], succ=[0x1eb4]
    =================================
    0x1e9d: v1e9d = SUB v1e90, v1e94
    0x1e9f: v1e9f = MLOAD v1e9d
    0x1ea0: v1ea0(0x1) = CONST 
    0x1ea3: v1ea3(0x20) = CONST 
    0x1ea5: v1ea5 = SUB v1ea3(0x20), v1e94
    0x1ea6: v1ea6(0x100) = CONST 
    0x1ea9: v1ea9 = EXP v1ea6(0x100), v1ea5
    0x1eaa: v1eaa = SUB v1ea9, v1ea0(0x1)
    0x1eab: v1eab = NOT v1eaa
    0x1eac: v1eac = AND v1eab, v1e9f
    0x1eae: MSTORE v1e9d, v1eac
    0x1eaf: v1eaf(0x20) = CONST 
    0x1eb1: v1eb1 = ADD v1eaf(0x20), v1e9d
    0x20b40: v20b40(0x1eb4) = CONST 
    0x20b60: JUMP v20b40(0x1eb4)

    Begin block 0x1eb4
    prev=[0x1e87, 0x1e9b], succ=[0x1ed0, 0x1ed4]
    =================================
    0x1eb4_0x1: v1eb4_1 = PHI v1e90, v1eb1
    0x1ebc: v1ebc(0x20) = CONST 
    0x1ebe: v1ebe(0x40) = CONST 
    0x1ec0: v1ec0 = MLOAD v1ebe(0x40)
    0x1ec3: v1ec3 = SUB v1eb4_1, v1ec0
    0x1ec5: v1ec5(0x0) = CONST 
    0x1ec9: v1ec9 = EXTCODESIZE v1df0
    0x1eca: v1eca = ISZERO v1ec9
    0x1ecb: v1ecb = ISZERO v1eca
    0x1ecc: v1ecc(0x1ed4) = CONST 
    0x1ecf: JUMPI v1ecc(0x1ed4), v1ecb

    Begin block 0x1ed0
    prev=[0x1eb4], succ=[]
    =================================
    0x1ed0: v1ed0(0x0) = CONST 
    0x1ed3: REVERT v1ed0(0x0), v1ed0(0x0)

    Begin block 0x1ed4
    prev=[0x1eb4], succ=[0x1ee1, 0x1ee5]
    =================================
    0x1ed5: v1ed5(0x2c6) = CONST 
    0x1ed8: v1ed8 = GAS 
    0x1ed9: v1ed9 = SUB v1ed8, v1ed5(0x2c6)
    0x1eda: v1eda = CALL v1ed9, v1df0, v1ec5(0x0), v1ec0, v1ec3, v1ec0, v1ebc(0x20)
    0x1edb: v1edb = ISZERO v1eda
    0x1edc: v1edc = ISZERO v1edb
    0x1edd: v1edd(0x1ee5) = CONST 
    0x1ee0: JUMPI v1edd(0x1ee5), v1edc

    Begin block 0x1ee1
    prev=[0x1ed4], succ=[]
    =================================
    0x1ee1: v1ee1(0x0) = CONST 
    0x1ee4: REVERT v1ee1(0x0), v1ee1(0x0)

    Begin block 0x1ee5
    prev=[0x1ed4], succ=[0xffc]
    =================================
    0x1ee9: v1ee9(0x40) = CONST 
    0x1eeb: v1eeb = MLOAD v1ee9(0x40)
    0x1eed: v1eed = MLOAD v1eeb
    0x1ef4: JUMP vff2(0xffc)

    Begin block 0xffc
    prev=[0x1ee5], succ=[0x105d]
    =================================
    0xffe: vffe(0x1) = CONST 
    0x1000: v1000(0xa0) = CONST 
    0x1002: v1002(0x2) = CONST 
    0x1004: v1004(0x10000000000000000000000000000000000000000) = EXP v1002(0x2), v1000(0xa0)
    0x1005: v1005(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1004(0x10000000000000000000000000000000000000000), vffe(0x1)
    0x1006: v1006 = AND v1005(0xffffffffffffffffffffffffffffffffffffffff), vec1arg2
    0x1007: v1007 = CALLER 
    0x1008: v1008(0x1) = CONST 
    0x100a: v100a(0xa0) = CONST 
    0x100c: v100c(0x2) = CONST 
    0x100e: v100e(0x10000000000000000000000000000000000000000) = EXP v100c(0x2), v100a(0xa0)
    0x100f: v100f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v100e(0x10000000000000000000000000000000000000000), v1008(0x1)
    0x1010: v1010 = AND v100f(0xffffffffffffffffffffffffffffffffffffffff), v1007
    0x1011: v1011(0xe19260aff97b920c7df27010903aeb9c8d2be5d310a2c67824cf3f15396e4c16) = CONST 
    0x1034: v1034(0x40) = CONST 
    0x1036: v1036 = MLOAD v1034(0x40)
    0x1039: MSTORE v1036, vec1arg1
    0x103a: v103a(0x40) = CONST 
    0x103c: v103c(0x20) = CONST 
    0x103f: v103f = ADD v1036, v103c(0x20)
    0x1042: MSTORE v103f, v103a(0x40)
    0x1045: v1045 = ADD v1036, v103a(0x40)
    0x1049: v1049 = MLOAD vec1arg0
    0x104b: MSTORE v1045, v1049
    0x104c: v104c(0x20) = CONST 
    0x104e: v104e = ADD v104c(0x20), v1045
    0x1052: v1052 = MLOAD vec1arg0
    0x1054: v1054(0x20) = CONST 
    0x1056: v1056 = ADD v1054(0x20), vec1arg0
    0x105b: v105b(0x0) = CONST 
    0xfd40: vfd40(0x105d) = CONST 
    0xfd60: JUMP vfd40(0x105d)

    Begin block 0x105d
    prev=[0xffc, 0x1066], succ=[0x1066, 0x1075]
    =================================
    0x105d_0x0: v105d_0 = PHI v105b(0x0), v1070
    0x1060: v1060 = LT v105d_0, v1052
    0x1061: v1061 = ISZERO v1060
    0x1062: v1062(0x1075) = CONST 
    0x1065: JUMPI v1062(0x1075), v1061

    Begin block 0x1066
    prev=[0x105d], succ=[0x105d]
    =================================
    0x1066_0x0: v1066_0 = PHI v105b(0x0), v1070
    0x1068: v1068 = ADD v1056, v1066_0
    0x1069: v1069 = MLOAD v1068
    0x106c: v106c = ADD v1066_0, v104e
    0x106d: MSTORE v106c, v1069
    0x106e: v106e(0x20) = CONST 
    0x1070: v1070 = ADD v106e(0x20), v1066_0
    0x1071: v1071(0x105d) = CONST 
    0x1074: JUMP v1071(0x105d)

    Begin block 0x1075
    prev=[0x105d], succ=[0x1089, 0x10a2]
    =================================
    0x107e: v107e = ADD v1052, v104e
    0x1080: v1080(0x1f) = CONST 
    0x1082: v1082 = AND v1080(0x1f), v1052
    0x1084: v1084 = ISZERO v1082
    0x1085: v1085(0x10a2) = CONST 
    0x1088: JUMPI v1085(0x10a2), v1084

    Begin block 0x1089
    prev=[0x1075], succ=[0x10a2]
    =================================
    0x108b: v108b = SUB v107e, v1082
    0x108d: v108d = MLOAD v108b
    0x108e: v108e(0x1) = CONST 
    0x1091: v1091(0x20) = CONST 
    0x1093: v1093 = SUB v1091(0x20), v1082
    0x1094: v1094(0x100) = CONST 
    0x1097: v1097 = EXP v1094(0x100), v1093
    0x1098: v1098 = SUB v1097, v108e(0x1)
    0x1099: v1099 = NOT v1098
    0x109a: v109a = AND v1099, v108d
    0x109c: MSTORE v108b, v109a
    0x109d: v109d(0x20) = CONST 
    0x109f: v109f = ADD v109d(0x20), v108b
    0x10740: v10740(0x10a2) = CONST 
    0x10760: JUMP v10740(0x10a2)

    Begin block 0x10a2
    prev=[0x1075, 0x1089], succ=[0x10b1]
    =================================
    0x10a2_0x1: v10a2_1 = PHI v107e, v109f
    0x10a9: v10a9(0x40) = CONST 
    0x10ab: v10ab = MLOAD v10a9(0x40)
    0x10ae: v10ae = SUB v10a2_1, v10ab
    0x10b0: LOG3 v10ab, v10ae, v1011(0xe19260aff97b920c7df27010903aeb9c8d2be5d310a2c67824cf3f15396e4c16), v1010, v1006
    0x11140: v11140(0x10b1) = CONST 
    0x11160: JUMP v11140(0x10b1)

    Begin block 0x10b1
    prev=[0xfec, 0x10a2], succ=[]
    =================================
    0x10b3: v10b3(0x1) = CONST 
    0x10bc: RETURNPRIVATE vec1arg3, v10b3(0x1)

}

