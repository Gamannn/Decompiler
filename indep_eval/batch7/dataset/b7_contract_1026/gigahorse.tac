// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1026
// Public functions (31):
//   absMaxFee()  [0x431e83ce]
//   absMinFee()  [0xace30883]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   batchTransfer(address[],uint256[])  [0x88d695b2]
//   calculateFee(uint256)  [0x99a5d747]
//   feeAddr()  [0x39e7fddc]
//   feePercent()  [0x7fd6f15c]
//   getAddress(bytes32)  [0x21f8a721]
//   issueCoin(address,uint256,uint256)  [0x63f80de3]
//   name()  [0x6fdde03]
//   recoverAccount(address,address)  [0xc71cbcf3]
//   recovered(uint256)  [0x13c8a376]
//   recoveredIndex(address)  [0xb2478cfe]
//   refundGas()  [0x4f6d3aed]
//   remove()  [0xa7f43779]
//   rewardTo(address,uint256)  [0xf8b71c64]
//   setAmbiAddress(address,bytes32)  [0x7948f523]
//   setFee(uint256,uint256,uint256)  [0x5b65b9ab]
//   setFeeAddr(address)  [0xb2855b4f]
//   setOperationsCallGas(uint256)  [0x8f0c724c]
//   setupTreasury(address,uint256)  [0x3f2f1596]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferCallGas()  [0xbe78bb7a]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferPool(address,address,uint256)  [0xaa64c43b]
//   txGasPriceLimit()  [0x1a1feae1]
//   unapprove(address)  [0xfbf1f78a]
//   updateRefundGas()  [0x24c65f35]
// Storage (13 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: uint256[]   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x463ec]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x463ec) = CONST 
    0xa: JUMPI v7(0x463ec), v6

    Begin block 0xb
    prev=[0x0], succ=[0x1f, 0x201d04]
    =================================
    0xb: vb(0xe0) = CONST 
    0xd: vd(0x2) = CONST 
    0xf: vf(0x100000000000000000000000000000000000000000000000000000000) = EXP vd(0x2), vb(0xe0)
    0x10: v10(0x0) = CONST 
    0x12: v12 = CALLDATALOAD v10(0x0)
    0x13: v13 = DIV v12, vf(0x100000000000000000000000000000000000000000000000000000000)
    0x14: v14(0x6fdde03) = CONST 
    0x1a: v1a = EQ v13, v14(0x6fdde03)
    0x1ee704: v1ee704(0x201d04) = CONST 
    0x1ee724: JUMPI v1ee704(0x201d04), v1a

    Begin block 0x1f
    prev=[0xb], succ=[0x2a, 0x233304]
    =================================
    0x20: v20(0x95ea7b3) = CONST 
    0x25: v25 = EQ v20(0x95ea7b3), v13
    0x1ef104: v1ef104(0x233304) = CONST 
    0x1ef124: JUMPI v1ef104(0x233304), v25

    Begin block 0x2a
    prev=[0x1f], succ=[0x35, 0x202704]
    =================================
    0x2b: v2b(0x13c8a376) = CONST 
    0x30: v30 = EQ v2b(0x13c8a376), v13
    0x1efb04: v1efb04(0x202704) = CONST 
    0x1efb24: JUMPI v1efb04(0x202704), v30

    Begin block 0x35
    prev=[0x2a], succ=[0x40, 0x203b04]
    =================================
    0x36: v36(0x18160ddd) = CONST 
    0x3b: v3b = EQ v36(0x18160ddd), v13
    0x1f0504: v1f0504(0x203b04) = CONST 
    0x1f0524: JUMPI v1f0504(0x203b04), v3b

    Begin block 0x40
    prev=[0x35], succ=[0x4b, 0x204504]
    =================================
    0x41: v41(0x1a1feae1) = CONST 
    0x46: v46 = EQ v41(0x1a1feae1), v13
    0x1f0f04: v1f0f04(0x204504) = CONST 
    0x1f0f24: JUMPI v1f0f04(0x204504), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x204f04]
    =================================
    0x4c: v4c(0x21f8a721) = CONST 
    0x51: v51 = EQ v4c(0x21f8a721), v13
    0x1f1904: v1f1904(0x204f04) = CONST 
    0x1f1924: JUMPI v1f1904(0x204f04), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x206304]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v13
    0x1f2304: v1f2304(0x206304) = CONST 
    0x1f2324: JUMPI v1f2304(0x206304), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x206d04]
    =================================
    0x62: v62(0x24c65f35) = CONST 
    0x67: v67 = EQ v62(0x24c65f35), v13
    0x1f2d04: v1f2d04(0x206d04) = CONST 
    0x1f2d24: JUMPI v1f2d04(0x206d04), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x208104]
    =================================
    0x6d: v6d(0x39e7fddc) = CONST 
    0x72: v72 = EQ v6d(0x39e7fddc), v13
    0x1f3704: v1f3704(0x208104) = CONST 
    0x1f3724: JUMPI v1f3704(0x208104), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x208b04]
    =================================
    0x78: v78(0x3f2f1596) = CONST 
    0x7d: v7d = EQ v78(0x3f2f1596), v13
    0x1f4104: v1f4104(0x208b04) = CONST 
    0x1f4124: JUMPI v1f4104(0x208b04), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x209f04]
    =================================
    0x83: v83(0x431e83ce) = CONST 
    0x88: v88 = EQ v83(0x431e83ce), v13
    0x1f4b04: v1f4b04(0x209f04) = CONST 
    0x1f4b24: JUMPI v1f4b04(0x209f04), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x20a904]
    =================================
    0x8e: v8e(0x4f6d3aed) = CONST 
    0x93: v93 = EQ v8e(0x4f6d3aed), v13
    0x1f5504: v1f5504(0x20a904) = CONST 
    0x1f5524: JUMPI v1f5504(0x20a904), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x20b304]
    =================================
    0x99: v99(0x5b65b9ab) = CONST 
    0x9e: v9e = EQ v99(0x5b65b9ab), v13
    0x1f5f04: v1f5f04(0x20b304) = CONST 
    0x1f5f24: JUMPI v1f5f04(0x20b304), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x20db04]
    =================================
    0xa4: va4(0x63f80de3) = CONST 
    0xa9: va9 = EQ va4(0x63f80de3), v13
    0x1f6904: v1f6904(0x20db04) = CONST 
    0x1f6924: JUMPI v1f6904(0x20db04), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x210304]
    =================================
    0xaf: vaf(0x70a08231) = CONST 
    0xb4: vb4 = EQ vaf(0x70a08231), v13
    0x1f7304: v1f7304(0x210304) = CONST 
    0x1f7324: JUMPI v1f7304(0x210304), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x210d04]
    =================================
    0xba: vba(0x7948f523) = CONST 
    0xbf: vbf = EQ vba(0x7948f523), v13
    0x1f7d04: v1f7d04(0x210d04) = CONST 
    0x1f7d24: JUMPI v1f7d04(0x210d04), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x211704]
    =================================
    0xc5: vc5(0x7fd6f15c) = CONST 
    0xca: vca = EQ vc5(0x7fd6f15c), v13
    0x1f8704: v1f8704(0x211704) = CONST 
    0x1f8724: JUMPI v1f8704(0x211704), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x212104]
    =================================
    0xd0: vd0(0x88d695b2) = CONST 
    0xd5: vd5 = EQ vd0(0x88d695b2), v13
    0x1f9104: v1f9104(0x212104) = CONST 
    0x1f9124: JUMPI v1f9104(0x212104), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x214904]
    =================================
    0xdb: vdb(0x8f0c724c) = CONST 
    0xe0: ve0 = EQ vdb(0x8f0c724c), v13
    0x1f9b04: v1f9b04(0x214904) = CONST 
    0x1f9b24: JUMPI v1f9b04(0x214904), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x215d04]
    =================================
    0xe6: ve6(0x99a5d747) = CONST 
    0xeb: veb = EQ ve6(0x99a5d747), v13
    0x1fa504: v1fa504(0x215d04) = CONST 
    0x1fa524: JUMPI v1fa504(0x215d04), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x216704]
    =================================
    0xf1: vf1(0xa7f43779) = CONST 
    0xf6: vf6 = EQ vf1(0xa7f43779), v13
    0x1faf04: v1faf04(0x216704) = CONST 
    0x1faf24: JUMPI v1faf04(0x216704), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x217b04]
    =================================
    0xfc: vfc(0xa9059cbb) = CONST 
    0x101: v101 = EQ vfc(0xa9059cbb), v13
    0x1fb904: v1fb904(0x217b04) = CONST 
    0x1fb924: JUMPI v1fb904(0x217b04), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x218504]
    =================================
    0x107: v107(0xaa64c43b) = CONST 
    0x10c: v10c = EQ v107(0xaa64c43b), v13
    0x1fc304: v1fc304(0x218504) = CONST 
    0x1fc324: JUMPI v1fc304(0x218504), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x219904]
    =================================
    0x112: v112(0xace30883) = CONST 
    0x117: v117 = EQ v112(0xace30883), v13
    0x1fcd04: v1fcd04(0x219904) = CONST 
    0x1fcd24: JUMPI v1fcd04(0x219904), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x21a304]
    =================================
    0x11d: v11d(0xb2478cfe) = CONST 
    0x122: v122 = EQ v11d(0xb2478cfe), v13
    0x1fd704: v1fd704(0x21a304) = CONST 
    0x1fd724: JUMPI v1fd704(0x21a304), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x21ad04]
    =================================
    0x128: v128(0xb2855b4f) = CONST 
    0x12d: v12d = EQ v128(0xb2855b4f), v13
    0x1fe104: v1fe104(0x21ad04) = CONST 
    0x1fe124: JUMPI v1fe104(0x21ad04), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x21c104]
    =================================
    0x133: v133(0xbe78bb7a) = CONST 
    0x138: v138 = EQ v133(0xbe78bb7a), v13
    0x1feb04: v1feb04(0x21c104) = CONST 
    0x1feb24: JUMPI v1feb04(0x21c104), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x21cb04]
    =================================
    0x13e: v13e(0xc71cbcf3) = CONST 
    0x143: v143 = EQ v13e(0xc71cbcf3), v13
    0x1ff504: v1ff504(0x21cb04) = CONST 
    0x1ff524: JUMPI v1ff504(0x21cb04), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x233d04]
    =================================
    0x149: v149(0xdd62ed3e) = CONST 
    0x14e: v14e = EQ v149(0xdd62ed3e), v13
    0x1fff04: v1fff04(0x233d04) = CONST 
    0x1fff24: JUMPI v1fff04(0x233d04), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x21df04]
    =================================
    0x154: v154(0xf8b71c64) = CONST 
    0x159: v159 = EQ v154(0xf8b71c64), v13
    0x200904: v200904(0x21df04) = CONST 
    0x200924: JUMPI v200904(0x21df04), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x169, 0x21f304]
    =================================
    0x15f: v15f(0xfbf1f78a) = CONST 
    0x164: v164 = EQ v15f(0xfbf1f78a), v13
    0x201304: v201304(0x21f304) = CONST 
    0x201324: JUMPI v201304(0x21f304), v164

    Begin block 0x169
    prev=[0x15e], succ=[]
    =================================
    0x16a: STOP 

    Begin block 0x21f304
    prev=[0x15e], succ=[]
    =================================
    0x21f324: v21f324(0xcb2) = CONST 
    0x21f344: CALLPRIVATE v21f324(0xcb2)

    Begin block 0x21df04
    prev=[0x153], succ=[]
    =================================
    0x21df24: v21df24(0xbf9) = CONST 
    0x21df44: CALLPRIVATE v21df24(0xbf9)

    Begin block 0x233d04
    prev=[0x148], succ=[]
    =================================
    0x233d24: v233d24(0x4a09f) = CONST 
    0x233d44: CALLPRIVATE v233d24(0x4a09f)

    Begin block 0x21cb04
    prev=[0x13d], succ=[]
    =================================
    0x21cb24: v21cb24(0xb1e) = CONST 
    0x21cb44: CALLPRIVATE v21cb24(0xb1e)

    Begin block 0x21c104
    prev=[0x132], succ=[]
    =================================
    0x21c124: v21c124(0xb15) = CONST 
    0x21c144: CALLPRIVATE v21c124(0xb15)

    Begin block 0x21ad04
    prev=[0x127], succ=[]
    =================================
    0x21ad24: v21ad24(0xa5d) = CONST 
    0x21ad44: CALLPRIVATE v21ad24(0xa5d)

    Begin block 0x21a304
    prev=[0x11c], succ=[]
    =================================
    0x21a324: v21a324(0xa45) = CONST 
    0x21a344: CALLPRIVATE v21a324(0xa45)

    Begin block 0x219904
    prev=[0x111], succ=[]
    =================================
    0x219924: v219924(0xa3c) = CONST 
    0x219944: CALLPRIVATE v219924(0xa3c)

    Begin block 0x218504
    prev=[0x106], succ=[]
    =================================
    0x218524: v218524(0x982) = CONST 
    0x218544: CALLPRIVATE v218524(0x982)

    Begin block 0x217b04
    prev=[0xfb], succ=[]
    =================================
    0x217b24: v217b24(0x95e) = CONST 
    0x217b44: CALLPRIVATE v217b24(0x95e)

    Begin block 0x216704
    prev=[0xf0], succ=[]
    =================================
    0x216724: v216724(0x8a9) = CONST 
    0x216744: CALLPRIVATE v216724(0x8a9)

    Begin block 0x215d04
    prev=[0xe5], succ=[]
    =================================
    0x215d24: v215d24(0x880) = CONST 
    0x215d44: CALLPRIVATE v215d24(0x880)

    Begin block 0x214904
    prev=[0xda], succ=[]
    =================================
    0x214924: v214924(0x7d6) = CONST 
    0x214944: CALLPRIVATE v214924(0x7d6)

    Begin block 0x212104
    prev=[0xcf], succ=[]
    =================================
    0x212124: v212124(0x678) = CONST 
    0x212144: CALLPRIVATE v212124(0x678)

    Begin block 0x211704
    prev=[0xc4], succ=[]
    =================================
    0x211724: v211724(0x66f) = CONST 
    0x211744: CALLPRIVATE v211724(0x66f)

    Begin block 0x210d04
    prev=[0xb9], succ=[]
    =================================
    0x210d24: v210d24(0x64a) = CONST 
    0x210d44: CALLPRIVATE v210d24(0x64a)

    Begin block 0x210304
    prev=[0xae], succ=[]
    =================================
    0x210324: v210324(0x613) = CONST 
    0x210344: CALLPRIVATE v210324(0x613)

    Begin block 0x20db04
    prev=[0xa3], succ=[]
    =================================
    0x20db24: v20db24(0x522) = CONST 
    0x20db44: CALLPRIVATE v20db24(0x522)

    Begin block 0x20b304
    prev=[0x98], succ=[]
    =================================
    0x20b324: v20b324(0x3fb) = CONST 
    0x20b344: CALLPRIVATE v20b324(0x3fb)

    Begin block 0x20a904
    prev=[0x8d], succ=[]
    =================================
    0x20a924: v20a924(0x3f2) = CONST 
    0x20a944: CALLPRIVATE v20a924(0x3f2)

    Begin block 0x209f04
    prev=[0x82], succ=[]
    =================================
    0x209f24: v209f24(0x3e9) = CONST 
    0x209f44: CALLPRIVATE v209f24(0x3e9)

    Begin block 0x208b04
    prev=[0x77], succ=[]
    =================================
    0x208b24: v208b24(0x337) = CONST 
    0x208b44: CALLPRIVATE v208b24(0x337)

    Begin block 0x208104
    prev=[0x6c], succ=[]
    =================================
    0x208124: v208124(0x325) = CONST 
    0x208144: CALLPRIVATE v208124(0x325)

    Begin block 0x206d04
    prev=[0x61], succ=[]
    =================================
    0x206d24: v206d24(0x26d) = CONST 
    0x206d44: CALLPRIVATE v206d24(0x26d)

    Begin block 0x206304
    prev=[0x56], succ=[]
    =================================
    0x206324: v206324(0x257) = CONST 
    0x206344: CALLPRIVATE v206324(0x257)

    Begin block 0x204f04
    prev=[0x4b], succ=[]
    =================================
    0x204f24: v204f24(0x1de) = CONST 
    0x204f44: CALLPRIVATE v204f24(0x1de)

    Begin block 0x204504
    prev=[0x40], succ=[]
    =================================
    0x204524: v204524(0x1d5) = CONST 
    0x204544: CALLPRIVATE v204524(0x1d5)

    Begin block 0x203b04
    prev=[0x35], succ=[]
    =================================
    0x203b24: v203b24(0x1cc) = CONST 
    0x203b44: CALLPRIVATE v203b24(0x1cc)

    Begin block 0x202704
    prev=[0x2a], succ=[]
    =================================
    0x202724: v202724(0x186) = CONST 
    0x202744: CALLPRIVATE v202724(0x186)

    Begin block 0x233304
    prev=[0x1f], succ=[]
    =================================
    0x233324: v233324(0x4640d) = CONST 
    0x233344: CALLPRIVATE v233324(0x4640d)

    Begin block 0x201d04
    prev=[0xb], succ=[]
    =================================
    0x201d24: v201d24(0x16b) = CONST 
    0x201d44: CALLPRIVATE v201d24(0x16b)

    Begin block 0x463ec
    prev=[0x0], succ=[]
    =================================
    0x463ed: STOP 

}

function 0x12c3(v12c3arg0, v12c3arg1, v12c3arg2, v12c3arg3, v12c3arg4) private {
    Begin block 0x12c3
    prev=[], succ=[0x12e2, 0x1782]
    =================================
    0x12c4: v12c4(0x0) = CONST 
    0x12c6: v12c6(0x0) = CONST 
    0x12c8: v12c8(0x0) = CONST 
    0x12ca: v12ca(0x14dd) = CONST 
    0x12d1: v12d1(0x0) = CONST 
    0x12d3: v12d3(0x0) = CONST 
    0x12d5: v12d5(0x5) = CONST 
    0x12d7: v12d7(0x0) = CONST 
    0x12da: v12da = SLOAD v12d5(0x5)
    0x12dc: v12dc = LT v12c3arg0, v12da
    0x12dd: v12dd = ISZERO v12dc
    0x12de: v12de(0x1782) = CONST 
    0x12e1: JUMPI v12de(0x1782), v12dd

    Begin block 0x12e2
    prev=[0x12c3], succ=[0x9d4f9]
    =================================
    0x12e2: v12e2(0x9d4f9) = CONST 
    0x12e5: JUMP v12e2(0x9d4f9)

    Begin block 0x9d4f9
    prev=[0x12e2], succ=[0x14dd]
    =================================
    0x9d501: JUMP v12ca(0x14dd)

    Begin block 0x14dd
    prev=[0xbd58e, 0xbd566, 0x9d4f9, 0xf715f], succ=[0x14e4, 0x151f]
    =================================
    0x14dd_0x0: v14dd_0 = PHI v12d1(0x0), v1775(0x1), v179d(0x0), v1800(0x0)
    0x14de: v14de = ISZERO v14dd_0
    0x14df: v14df = ISZERO v14de
    0x14e0: v14e0(0x151f) = CONST 
    0x14e3: JUMPI v14e0(0x151f), v14df

    Begin block 0x14e4
    prev=[0x14dd], succ=[0xbd514]
    =================================
    0x14e4: v14e4 = CALLER 
    0x14e5: v14e5(0x1) = CONST 
    0x14e7: v14e7(0xa0) = CONST 
    0x14e9: v14e9(0x2) = CONST 
    0x14eb: v14eb(0x10000000000000000000000000000000000000000) = EXP v14e9(0x2), v14e7(0xa0)
    0x14ec: v14ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14eb(0x10000000000000000000000000000000000000000), v14e5(0x1)
    0x14ed: v14ed = AND v14ec(0xffffffffffffffffffffffffffffffffffffffff), v14e4
    0x14ee: v14ee = ORIGIN 
    0x14ef: v14ef(0x1) = CONST 
    0x14f1: v14f1(0xa0) = CONST 
    0x14f3: v14f3(0x2) = CONST 
    0x14f5: v14f5(0x10000000000000000000000000000000000000000) = EXP v14f3(0x2), v14f1(0xa0)
    0x14f6: v14f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14f5(0x10000000000000000000000000000000000000000), v14ef(0x1)
    0x14f7: v14f7 = AND v14f6(0xffffffffffffffffffffffffffffffffffffffff), v14ee
    0x14f8: v14f8(0x2) = CONST 
    0x14fa: v14fa(0x0) = CONST 
    0x14fd: v14fd = MLOAD v14fa(0x0)
    0x14fe: v14fe(0x20) = CONST 
    0x1500: v1500(0x19cc) = CONST 
    0x1508: MSTORE v14fa(0x0), v14fd
    0x1509: v1509(0x40) = CONST 
    0x150b: v150b = MLOAD v1509(0x40)
    0x150f: v150f(0x40) = CONST 
    0x1511: v1511 = MLOAD v150f(0x40)
    0x1514: v1514 = SUB v150b, v1511
    0x1516: LOG4 v1511, v1514, v22c524(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425), v14f8(0x2), v14f7, v14ed
    0x1517: v1517(0x0) = CONST 
    0x151b: v151b(0xbd514) = CONST 
    0x151e: JUMP v151b(0xbd514)
    0x22c524: v22c524(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425) = CONST 

    Begin block 0xbd514
    prev=[0x14e4], succ=[]
    =================================
    0xbd51d: RETURNPRIVATE v12c3arg4, v1517(0x0)

    Begin block 0x151f
    prev=[0x14dd], succ=[0x1548]
    =================================
    0x1520: v1520(0x1548) = CONST 
    0x1523: v1523(0x656c636f696e506f530000000000000000000000000000000000000000000000) = CONST 
    0x1544: v1544(0x1e5) = CONST 
    0x1547: v1547_0 = CALLPRIVATE v1544(0x1e5), v1523(0x656c636f696e506f530000000000000000000000000000000000000000000000), v1520(0x1548)

    Begin block 0x1548
    prev=[0x151f], succ=[0x13e6]
    =================================
    0x154b: v154b(0x13e6) = CONST 
    0x154e: v154e(0x656c636f696e506f540000000000000000000000000000000000000000000000) = CONST 
    0x156f: v156f(0x1e5) = CONST 
    0x1572: v1572_0 = CALLPRIVATE v156f(0x1e5), v154e(0x656c636f696e506f540000000000000000000000000000000000000000000000), v154b(0x13e6)

    Begin block 0x13e6
    prev=[0x1548], succ=[0x13fa, 0x1457]
    =================================
    0x13e9: v13e9(0x1) = CONST 
    0x13eb: v13eb(0xa0) = CONST 
    0x13ed: v13ed(0x2) = CONST 
    0x13ef: v13ef(0x10000000000000000000000000000000000000000) = EXP v13ed(0x2), v13eb(0xa0)
    0x13f0: v13f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13ef(0x10000000000000000000000000000000000000000), v13e9(0x1)
    0x13f2: v13f2 = AND v1547_0, v13f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x13f3: v13f3(0x0) = CONST 
    0x13f5: v13f5 = EQ v13f3(0x0), v13f2
    0x13f6: v13f6(0x1457) = CONST 
    0x13f9: JUMPI v13f6(0x1457), v13f5

    Begin block 0x13fa
    prev=[0x13e6], succ=[0x22a7c4, 0x22a784]
    =================================
    0x13fb: v13fb(0x1) = CONST 
    0x13fd: v13fd(0xa0) = CONST 
    0x13ff: v13ff(0x2) = CONST 
    0x1401: v1401(0x10000000000000000000000000000000000000000) = EXP v13ff(0x2), v13fd(0xa0)
    0x1402: v1402(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1401(0x10000000000000000000000000000000000000000), v13fb(0x1)
    0x1403: v1403 = AND v1402(0xffffffffffffffffffffffffffffffffffffffff), v1547_0
    0x1404: v1404(0xba45b0b8) = CONST 
    0x140b: v140b(0x40) = CONST 
    0x140d: v140d = MLOAD v140b(0x40)
    0x140f: v140f(0xe0) = CONST 
    0x1411: v1411(0x2) = CONST 
    0x1413: v1413(0x100000000000000000000000000000000000000000000000000000000) = EXP v1411(0x2), v140f(0xe0)
    0x1414: v1414(0xba45b0b800000000000000000000000000000000000000000000000000000000) = MUL v1413(0x100000000000000000000000000000000000000000000000000000000), v1404(0xba45b0b8)
    0x1416: MSTORE v140d, v1414(0xba45b0b800000000000000000000000000000000000000000000000000000000)
    0x1417: v1417(0x4) = CONST 
    0x1419: v1419 = ADD v1417(0x4), v140d
    0x141c: v141c(0x1) = CONST 
    0x141e: v141e(0xa0) = CONST 
    0x1420: v1420(0x2) = CONST 
    0x1422: v1422(0x10000000000000000000000000000000000000000) = EXP v1420(0x2), v141e(0xa0)
    0x1423: v1423(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1422(0x10000000000000000000000000000000000000000), v141c(0x1)
    0x1424: v1424 = AND v1423(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg2
    0x1426: MSTORE v1419, v1424
    0x1427: v1427(0x20) = CONST 
    0x1429: v1429 = ADD v1427(0x20), v1419
    0x142b: v142b(0x1) = CONST 
    0x142d: v142d(0xa0) = CONST 
    0x142f: v142f(0x2) = CONST 
    0x1431: v1431(0x10000000000000000000000000000000000000000) = EXP v142f(0x2), v142d(0xa0)
    0x1432: v1432(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1431(0x10000000000000000000000000000000000000000), v142b(0x1)
    0x1433: v1433 = AND v1432(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg1
    0x1435: MSTORE v1429, v1433
    0x1436: v1436(0x20) = CONST 
    0x1438: v1438 = ADD v1436(0x20), v1429
    0x143d: v143d(0x0) = CONST 
    0x143f: v143f(0x40) = CONST 
    0x1441: v1441 = MLOAD v143f(0x40)
    0x1444: v1444 = SUB v1438, v1441
    0x1446: v1446(0x0) = CONST 
    0x1449: v1449(0x61da) = CONST 
    0x144c: v144c = GAS 
    0x144d: v144d = SUB v144c, v1449(0x61da)
    0x144e: v144e = CALL v144d, v1403, v1446(0x0), v1441, v1444, v1441, v143d(0x0)
    0x144f: v144f = ISZERO v144e
    0x1450: v1450(0x2) = CONST 
    0x22a724: v22a724 = ISZERO v144f
    0x22a744: v22a744(0x22a7c4) = CONST 
    0x22a764: JUMPI v22a744(0x22a7c4), v22a724

    Begin block 0x22a7c4
    prev=[0x13fa], succ=[0x1457]
    =================================
    0x1ffc6: v1ffc6(0x1457) = CONST 
    0x1ffe6: JUMP v1ffc6(0x1457)

    Begin block 0x1457
    prev=[0x13e6, 0x22a7c4], succ=[0x1469, 0x9d5dc]
    =================================
    0x1458: v1458(0x1) = CONST 
    0x145a: v145a(0xa0) = CONST 
    0x145c: v145c(0x2) = CONST 
    0x145e: v145e(0x10000000000000000000000000000000000000000) = EXP v145c(0x2), v145a(0xa0)
    0x145f: v145f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v145e(0x10000000000000000000000000000000000000000), v1458(0x1)
    0x1461: v1461 = AND v1572_0, v145f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1462: v1462(0x0) = CONST 
    0x1464: v1464 = EQ v1462(0x0), v1461
    0x1465: v1465(0x9d5dc) = CONST 
    0x1468: JUMPI v1465(0x9d5dc), v1464

    Begin block 0x1469
    prev=[0x1457], succ=[0x22b184, 0x22b1c4]
    =================================
    0x146a: v146a(0x1) = CONST 
    0x146c: v146c(0xa0) = CONST 
    0x146e: v146e(0x2) = CONST 
    0x1470: v1470(0x10000000000000000000000000000000000000000) = EXP v146e(0x2), v146c(0xa0)
    0x1471: v1471(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1470(0x10000000000000000000000000000000000000000), v146a(0x1)
    0x1472: v1472 = AND v1471(0xffffffffffffffffffffffffffffffffffffffff), v1572_0
    0x1473: v1473(0xbeabacc8) = CONST 
    0x147b: v147b(0x40) = CONST 
    0x147d: v147d = MLOAD v147b(0x40)
    0x147f: v147f(0xe0) = CONST 
    0x1481: v1481(0x2) = CONST 
    0x1483: v1483(0x100000000000000000000000000000000000000000000000000000000) = EXP v1481(0x2), v147f(0xe0)
    0x1484: v1484(0xbeabacc800000000000000000000000000000000000000000000000000000000) = MUL v1483(0x100000000000000000000000000000000000000000000000000000000), v1473(0xbeabacc8)
    0x1486: MSTORE v147d, v1484(0xbeabacc800000000000000000000000000000000000000000000000000000000)
    0x1487: v1487(0x4) = CONST 
    0x1489: v1489 = ADD v1487(0x4), v147d
    0x148c: v148c(0x1) = CONST 
    0x148e: v148e(0xa0) = CONST 
    0x1490: v1490(0x2) = CONST 
    0x1492: v1492(0x10000000000000000000000000000000000000000) = EXP v1490(0x2), v148e(0xa0)
    0x1493: v1493(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1492(0x10000000000000000000000000000000000000000), v148c(0x1)
    0x1494: v1494 = AND v1493(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg2
    0x1496: MSTORE v1489, v1494
    0x1497: v1497(0x20) = CONST 
    0x1499: v1499 = ADD v1497(0x20), v1489
    0x149b: v149b(0x1) = CONST 
    0x149d: v149d(0xa0) = CONST 
    0x149f: v149f(0x2) = CONST 
    0x14a1: v14a1(0x10000000000000000000000000000000000000000) = EXP v149f(0x2), v149d(0xa0)
    0x14a2: v14a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14a1(0x10000000000000000000000000000000000000000), v149b(0x1)
    0x14a3: v14a3 = AND v14a2(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg1
    0x14a5: MSTORE v1499, v14a3
    0x14a6: v14a6(0x20) = CONST 
    0x14a8: v14a8 = ADD v14a6(0x20), v1499
    0x14ab: MSTORE v14a8, v12c3arg0
    0x14ac: v14ac(0x20) = CONST 
    0x14ae: v14ae = ADD v14ac(0x20), v14a8
    0x14b4: v14b4(0x0) = CONST 
    0x14b6: v14b6(0x40) = CONST 
    0x14b8: v14b8 = MLOAD v14b6(0x40)
    0x14bb: v14bb = SUB v14ae, v14b8
    0x14bd: v14bd(0x0) = CONST 
    0x14c0: v14c0(0x61da) = CONST 
    0x14c3: v14c3 = GAS 
    0x14c4: v14c4 = SUB v14c3, v14c0(0x61da)
    0x14c5: v14c5 = CALL v14c4, v1472, v14bd(0x0), v14b8, v14bb, v14b8, v14b4(0x0)
    0x14c6: v14c6 = ISZERO v14c5
    0x14c7: v14c7(0x2) = CONST 
    0x22b124: v22b124 = ISZERO v14c6
    0x22b144: v22b144(0x22b1c4) = CONST 
    0x22b164: JUMPI v22b144(0x22b1c4), v22b124

    Begin block 0x22b184
    prev=[0x1469], succ=[]
    =================================
    0x22b1a4: THROW 

    Begin block 0x22b1c4
    prev=[0x1469], succ=[0xd71d5]
    =================================
    0x209c6: v209c6(0xd71d5) = CONST 
    0x209e6: JUMP v209c6(0xd71d5)

    Begin block 0xd71d5
    prev=[0x22b1c4], succ=[0xf7369]
    =================================
    0xd71d6: vd71d6(0x1) = CONST 
    0xf70cd: vf70cd(0xf7369) = CONST 
    0xf70ed: JUMP vf70cd(0xf7369)

    Begin block 0xf7369
    prev=[0xd71d5], succ=[]
    =================================
    0xf7372: RETURNPRIVATE v12c3arg4, vd71d6(0x1)

    Begin block 0x9d5dc
    prev=[0x1457], succ=[0xf72f5]
    =================================
    0x9d5dd: v9d5dd(0x1) = CONST 
    0xbd4d4: vbd4d4(0xf72f5) = CONST 
    0xbd4f4: JUMP vbd4d4(0xf72f5)

    Begin block 0xf72f5
    prev=[0x9d5dc], succ=[]
    =================================
    0xf72fe: RETURNPRIVATE v12c3arg4, v9d5dd(0x1)

    Begin block 0x22a784
    prev=[0x13fa], succ=[]
    =================================
    0x22a7a4: THROW 

    Begin block 0x1782
    prev=[0x12c3], succ=[0x179d, 0x17a5]
    =================================
    0x1784: v1784(0x1) = CONST 
    0x1786: v1786(0xa0) = CONST 
    0x1788: v1788(0x2) = CONST 
    0x178a: v178a(0x10000000000000000000000000000000000000000) = EXP v1788(0x2), v1786(0xa0)
    0x178b: v178b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178a(0x10000000000000000000000000000000000000000), v1784(0x1)
    0x178c: v178c = AND v178b(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg1
    0x178e: v178e(0x1) = CONST 
    0x1790: v1790(0xa0) = CONST 
    0x1792: v1792(0x2) = CONST 
    0x1794: v1794(0x10000000000000000000000000000000000000000) = EXP v1792(0x2), v1790(0xa0)
    0x1795: v1795(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1794(0x10000000000000000000000000000000000000000), v178e(0x1)
    0x1796: v1796 = AND v1795(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg2
    0x1797: v1797 = EQ v1796, v178c
    0x1798: v1798 = ISZERO v1797
    0x1799: v1799(0x17a5) = CONST 
    0x179c: JUMPI v1799(0x17a5), v1798

    Begin block 0x179d
    prev=[0x1782], succ=[0xbd566]
    =================================
    0x179d: v179d(0x0) = CONST 
    0x17a1: v17a1(0xbd566) = CONST 
    0x17a4: JUMP v17a1(0xbd566)

    Begin block 0xbd566
    prev=[0x179d], succ=[0x14dd]
    =================================
    0xbd56e: JUMP v12ca(0x14dd)

    Begin block 0x17a5
    prev=[0x1782], succ=[0x230b84, 0x230bc4]
    =================================
    0x17a7: v17a7(0x1) = CONST 
    0x17a9: v17a9(0xa0) = CONST 
    0x17ab: v17ab(0x2) = CONST 
    0x17ad: v17ad(0x10000000000000000000000000000000000000000) = EXP v17ab(0x2), v17a9(0xa0)
    0x17ae: v17ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17ad(0x10000000000000000000000000000000000000000), v17a7(0x1)
    0x17af: v17af = AND v17ae(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg3
    0x17b0: v17b0(0xf8b2cb4f) = CONST 
    0x17b6: v17b6(0x40) = CONST 
    0x17b8: v17b8 = MLOAD v17b6(0x40)
    0x17ba: v17ba(0xe0) = CONST 
    0x17bc: v17bc(0x2) = CONST 
    0x17be: v17be(0x100000000000000000000000000000000000000000000000000000000) = EXP v17bc(0x2), v17ba(0xe0)
    0x17bf: v17bf(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000) = MUL v17be(0x100000000000000000000000000000000000000000000000000000000), v17b0(0xf8b2cb4f)
    0x17c1: MSTORE v17b8, v17bf(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000)
    0x17c2: v17c2(0x4) = CONST 
    0x17c4: v17c4 = ADD v17c2(0x4), v17b8
    0x17c7: v17c7(0x1) = CONST 
    0x17c9: v17c9(0xa0) = CONST 
    0x17cb: v17cb(0x2) = CONST 
    0x17cd: v17cd(0x10000000000000000000000000000000000000000) = EXP v17cb(0x2), v17c9(0xa0)
    0x17ce: v17ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17cd(0x10000000000000000000000000000000000000000), v17c7(0x1)
    0x17cf: v17cf = AND v17ce(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg2
    0x17d1: MSTORE v17c4, v17cf
    0x17d2: v17d2(0x20) = CONST 
    0x17d4: v17d4 = ADD v17d2(0x20), v17c4
    0x17d8: v17d8(0x20) = CONST 
    0x17da: v17da(0x40) = CONST 
    0x17dc: v17dc = MLOAD v17da(0x40)
    0x17df: v17df = SUB v17d4, v17dc
    0x17e1: v17e1(0x0) = CONST 
    0x17e4: v17e4(0x61da) = CONST 
    0x17e7: v17e7 = GAS 
    0x17e8: v17e8 = SUB v17e7, v17e4(0x61da)
    0x17e9: v17e9 = CALL v17e8, v17af, v17e1(0x0), v17dc, v17df, v17dc, v17d8(0x20)
    0x17ea: v17ea = ISZERO v17e9
    0x17eb: v17eb(0x2) = CONST 
    0x230b24: v230b24 = ISZERO v17ea
    0x230b44: v230b44(0x230bc4) = CONST 
    0x230b64: JUMPI v230b44(0x230bc4), v230b24

    Begin block 0x230b84
    prev=[0x17a5], succ=[]
    =================================
    0x230ba4: THROW 

    Begin block 0x230bc4
    prev=[0x17a5], succ=[0x1800, 0x1808]
    =================================
    0x17f1: v17f1(0x40) = CONST 
    0x17f3: v17f3 = MLOAD v17f1(0x40)
    0x17f4: v17f4 = MLOAD v17f3
    0x17fa: v17fa = LT v17f4, v12c3arg0
    0x17fb: v17fb = ISZERO v17fa
    0x17fc: v17fc(0x1808) = CONST 
    0x17ff: JUMPI v17fc(0x1808), v17fb

    Begin block 0x1800
    prev=[0x230bc4], succ=[0xbd58e]
    =================================
    0x1800: v1800(0x0) = CONST 
    0x1804: v1804(0xbd58e) = CONST 
    0x1807: JUMP v1804(0xbd58e)

    Begin block 0xbd58e
    prev=[0x1800], succ=[0x14dd]
    =================================
    0xbd596: JUMP v12ca(0x14dd)

    Begin block 0x1808
    prev=[0x230bc4], succ=[0x231584, 0x2315c4]
    =================================
    0x1809: v1809(0x1774) = CONST 
    0x1810: v1810(0x0) = CONST 
    0x1812: v1812(0x0) = CONST 
    0x1815: v1815(0x1) = CONST 
    0x1817: v1817(0xa0) = CONST 
    0x1819: v1819(0x2) = CONST 
    0x181b: v181b(0x10000000000000000000000000000000000000000) = EXP v1819(0x2), v1817(0xa0)
    0x181c: v181c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v181b(0x10000000000000000000000000000000000000000), v1815(0x1)
    0x181d: v181d = AND v181c(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg3
    0x181e: v181e(0x7bc6fad) = CONST 
    0x1825: v1825(0x0) = CONST 
    0x1827: v1827(0x0) = CONST 
    0x1829: v1829(0x40) = CONST 
    0x182b: v182b = MLOAD v1829(0x40)
    0x182d: v182d(0xe0) = CONST 
    0x182f: v182f(0x2) = CONST 
    0x1831: v1831(0x100000000000000000000000000000000000000000000000000000000) = EXP v182f(0x2), v182d(0xe0)
    0x1832: v1832(0x7bc6fad00000000000000000000000000000000000000000000000000000000) = MUL v1831(0x100000000000000000000000000000000000000000000000000000000), v181e(0x7bc6fad)
    0x1834: MSTORE v182b, v1832(0x7bc6fad00000000000000000000000000000000000000000000000000000000)
    0x1835: v1835(0x4) = CONST 
    0x1837: v1837 = ADD v1835(0x4), v182b
    0x183a: v183a(0x1) = CONST 
    0x183c: v183c(0xa0) = CONST 
    0x183e: v183e(0x2) = CONST 
    0x1840: v1840(0x10000000000000000000000000000000000000000) = EXP v183e(0x2), v183c(0xa0)
    0x1841: v1841(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1840(0x10000000000000000000000000000000000000000), v183a(0x1)
    0x1842: v1842 = AND v1841(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg2
    0x1844: MSTORE v1837, v1842
    0x1845: v1845(0x20) = CONST 
    0x1847: v1847 = ADD v1845(0x20), v1837
    0x184a: MSTORE v1847, v12c3arg0
    0x184b: v184b(0x20) = CONST 
    0x184d: v184d = ADD v184b(0x20), v1847
    0x184f: v184f(0x1) = CONST 
    0x1851: v1851(0x0) = MUL v184f(0x1), v1825(0x0)
    0x1853: MSTORE v184d, v1851(0x0)
    0x1854: v1854(0x20) = CONST 
    0x1856: v1856 = ADD v1854(0x20), v184d
    0x1859: MSTORE v1856, v1827(0x0)
    0x185a: v185a(0x20) = CONST 
    0x185c: v185c = ADD v185a(0x20), v1856
    0x1863: v1863(0x20) = CONST 
    0x1865: v1865(0x40) = CONST 
    0x1867: v1867 = MLOAD v1865(0x40)
    0x186a: v186a = SUB v185c, v1867
    0x186c: v186c(0x0) = CONST 
    0x186f: v186f(0x61da) = CONST 
    0x1872: v1872 = GAS 
    0x1873: v1873 = SUB v1872, v186f(0x61da)
    0x1874: v1874 = CALL v1873, v181d, v186c(0x0), v1867, v186a, v1867, v1863(0x20)
    0x1875: v1875 = ISZERO v1874
    0x1876: v1876(0x2) = CONST 
    0x231524: v231524 = ISZERO v1875
    0x231544: v231544(0x2315c4) = CONST 
    0x231564: JUMPI v231544(0x2315c4), v231524

    Begin block 0x231584
    prev=[0x1808], succ=[]
    =================================
    0x2315a4: THROW 

    Begin block 0x2315c4
    prev=[0x1808], succ=[0x1887]
    =================================
    0x187b: v187b(0x1887) = CONST 
    0x1883: v1883(0x887) = CONST 
    0x1886: v1886_0 = CALLPRIVATE v1883(0x887), v12c3arg0, v187b(0x1887)

    Begin block 0x1887
    prev=[0x2315c4], succ=[0x231f84, 0x231fc4]
    =================================
    0x188c: v188c = SUB v12c3arg0, v1886_0
    0x1890: v1890(0x1) = CONST 
    0x1892: v1892(0xa0) = CONST 
    0x1894: v1894(0x2) = CONST 
    0x1896: v1896(0x10000000000000000000000000000000000000000) = EXP v1894(0x2), v1892(0xa0)
    0x1897: v1897(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1896(0x10000000000000000000000000000000000000000), v1890(0x1)
    0x1898: v1898 = AND v1897(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg3
    0x1899: v1899(0xec2ac54e) = CONST 
    0x18a0: v18a0(0x0) = CONST 
    0x18a2: v18a2(0x0) = CONST 
    0x18a4: v18a4(0x40) = CONST 
    0x18a6: v18a6 = MLOAD v18a4(0x40)
    0x18a8: v18a8(0xe0) = CONST 
    0x18aa: v18aa(0x2) = CONST 
    0x18ac: v18ac(0x100000000000000000000000000000000000000000000000000000000) = EXP v18aa(0x2), v18a8(0xe0)
    0x18ad: v18ad(0xec2ac54e00000000000000000000000000000000000000000000000000000000) = MUL v18ac(0x100000000000000000000000000000000000000000000000000000000), v1899(0xec2ac54e)
    0x18af: MSTORE v18a6, v18ad(0xec2ac54e00000000000000000000000000000000000000000000000000000000)
    0x18b0: v18b0(0x4) = CONST 
    0x18b2: v18b2 = ADD v18b0(0x4), v18a6
    0x18b5: v18b5(0x1) = CONST 
    0x18b7: v18b7(0xa0) = CONST 
    0x18b9: v18b9(0x2) = CONST 
    0x18bb: v18bb(0x10000000000000000000000000000000000000000) = EXP v18b9(0x2), v18b7(0xa0)
    0x18bc: v18bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18bb(0x10000000000000000000000000000000000000000), v18b5(0x1)
    0x18bd: v18bd = AND v18bc(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg1
    0x18bf: MSTORE v18b2, v18bd
    0x18c0: v18c0(0x20) = CONST 
    0x18c2: v18c2 = ADD v18c0(0x20), v18b2
    0x18c5: MSTORE v18c2, v188c
    0x18c6: v18c6(0x20) = CONST 
    0x18c8: v18c8 = ADD v18c6(0x20), v18c2
    0x18ca: v18ca(0x1) = CONST 
    0x18cc: v18cc(0x0) = MUL v18ca(0x1), v18a0(0x0)
    0x18ce: MSTORE v18c8, v18cc(0x0)
    0x18cf: v18cf(0x20) = CONST 
    0x18d1: v18d1 = ADD v18cf(0x20), v18c8
    0x18d4: MSTORE v18d1, v18a2(0x0)
    0x18d5: v18d5(0x20) = CONST 
    0x18d7: v18d7 = ADD v18d5(0x20), v18d1
    0x18de: v18de(0x20) = CONST 
    0x18e0: v18e0(0x40) = CONST 
    0x18e2: v18e2 = MLOAD v18e0(0x40)
    0x18e5: v18e5 = SUB v18d7, v18e2
    0x18e7: v18e7(0x0) = CONST 
    0x18ea: v18ea(0x61da) = CONST 
    0x18ed: v18ed = GAS 
    0x18ee: v18ee = SUB v18ed, v18ea(0x61da)
    0x18ef: v18ef = CALL v18ee, v1898, v18e7(0x0), v18e2, v18e5, v18e2, v18de(0x20)
    0x18f0: v18f0 = ISZERO v18ef
    0x18f1: v18f1(0x2) = CONST 
    0x231f24: v231f24 = ISZERO v18f0
    0x231f44: v231f44(0x231fc4) = CONST 
    0x231f64: JUMPI v231f44(0x231fc4), v231f24

    Begin block 0x231f84
    prev=[0x1887], succ=[]
    =================================
    0x231fa4: THROW 

    Begin block 0x231fc4
    prev=[0x1887], succ=[0x1944, 0xbd5b6]
    =================================
    0x18f7: v18f7(0x40) = CONST 
    0x18fa: v18fa = MLOAD v18f7(0x40)
    0x18fd: MSTORE v18fa, v12c3arg0
    0x18ff: v18ff = MLOAD v18f7(0x40)
    0x1900: v1900(0x1) = CONST 
    0x1902: v1902(0xa0) = CONST 
    0x1904: v1904(0x2) = CONST 
    0x1906: v1906(0x10000000000000000000000000000000000000000) = EXP v1904(0x2), v1902(0xa0)
    0x1907: v1907(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1906(0x10000000000000000000000000000000000000000), v1900(0x1)
    0x190a: v190a = AND v1907(0xffffffffffffffffffffffffffffffffffffffff), v12c3arg1
    0x190e: v190e = AND v12c3arg2, v1907(0xffffffffffffffffffffffffffffffffffffffff)
    0x1910: v1910(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1935: v1935 = SUB v18fa, v18ff
    0x1936: v1936(0x20) = CONST 
    0x1938: v1938 = ADD v1936(0x20), v1935
    0x193a: LOG3 v18ff, v1938, v1910(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v190e, v190a
    0x193b: v193b(0x0) = CONST 
    0x193e: v193e = GT v1886_0, v193b(0x0)
    0x193f: v193f = ISZERO v193e
    0x1940: v1940(0xbd5b6) = CONST 
    0x1943: JUMPI v1940(0xbd5b6), v193f

    Begin block 0x1944
    prev=[0x231fc4], succ=[0x232984, 0x2329c4]
    =================================
    0x1944: v1944(0x40) = CONST 
    0x1947: v1947 = MLOAD v1944(0x40)
    0x1948: v1948(0x8) = CONST 
    0x194a: v194a = SLOAD v1948(0x8)
    0x194b: v194b(0xec2ac54e00000000000000000000000000000000000000000000000000000000) = CONST 
    0x196d: MSTORE v1947, v194b(0xec2ac54e00000000000000000000000000000000000000000000000000000000)
    0x196e: v196e(0x1) = CONST 
    0x1970: v1970(0xa0) = CONST 
    0x1972: v1972(0x2) = CONST 
    0x1974: v1974(0x10000000000000000000000000000000000000000) = EXP v1972(0x2), v1970(0xa0)
    0x1975: v1975(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1974(0x10000000000000000000000000000000000000000), v196e(0x1)
    0x1978: v1978 = AND v1975(0xffffffffffffffffffffffffffffffffffffffff), v194a
    0x1979: v1979(0x4) = CONST 
    0x197c: v197c = ADD v1947, v1979(0x4)
    0x197d: MSTORE v197c, v1978
    0x197e: v197e(0x24) = CONST 
    0x1981: v1981 = ADD v1947, v197e(0x24)
    0x1984: MSTORE v1981, v1886_0
    0x1985: v1985(0x0) = CONST 
    0x1987: v1987(0x44) = CONST 
    0x198a: v198a = ADD v1947, v1987(0x44)
    0x198d: MSTORE v198a, v1985(0x0)
    0x198e: v198e(0x64) = CONST 
    0x1991: v1991 = ADD v1947, v198e(0x64)
    0x1994: MSTORE v1991, v1985(0x0)
    0x1996: v1996 = MLOAD v1944(0x40)
    0x1999: v1999 = AND v12c3arg3, v1975(0xffffffffffffffffffffffffffffffffffffffff)
    0x199b: v199b(0xec2ac54e) = CONST 
    0x19a1: v19a1(0x84) = CONST 
    0x19a5: v19a5 = ADD v19a1(0x84), v1947
    0x19a7: v19a7(0x20) = CONST 
    0x19ae: v19ae = SUB v1947, v1996
    0x19b1: v19b1 = ADD v19a1(0x84), v19ae
    0x19b6: v19b6(0x61da) = CONST 
    0x19b9: v19b9 = GAS 
    0x19ba: v19ba = SUB v19b9, v19b6(0x61da)
    0x19bb: v19bb = CALL v19ba, v1999, v1985(0x0), v1996, v19b1, v1996, v19a7(0x20)
    0x19bc: v19bc = ISZERO v19bb
    0x19bd: v19bd(0x2) = CONST 
    0x232924: v232924 = ISZERO v19bc
    0x232944: v232944(0x2329c4) = CONST 
    0x232964: JUMPI v232944(0x2329c4), v232924

    Begin block 0x232984
    prev=[0x1944], succ=[]
    =================================
    0x2329a4: THROW 

    Begin block 0x2329c4
    prev=[0x1944], succ=[0xf7187]
    =================================
    0x231c6: v231c6(0xf7187) = CONST 
    0x231e6: JUMP v231c6(0xf7187)

    Begin block 0xf7187
    prev=[0x2329c4], succ=[0x1774]
    =================================
    0xf718e: JUMP v1809(0x1774)

    Begin block 0x1774
    prev=[0xbd5b6, 0xf7187], succ=[0xf715f]
    =================================
    0x1775: v1775(0x1) = CONST 
    0x227c6: v227c6(0xf715f) = CONST 
    0x227e6: JUMP v227c6(0xf715f)

    Begin block 0xf715f
    prev=[0x1774], succ=[0x14dd]
    =================================
    0xf7167: JUMP v12ca(0x14dd)

    Begin block 0xbd5b6
    prev=[0x231fc4], succ=[0x1774]
    =================================
    0xbd5bd: JUMP v1809(0x1774)

}

function 0x133b(v133barg0, v133barg1, v133barg2) private {
    Begin block 0x133b
    prev=[0x1344], succ=[0x1344, 0x16fd]
    =================================
    0x133b_0x0: v133b_0 = PHI v134a, v133barg0
    0x133e: v133e = GT v133barg1, v133b_0
    0x133f: v133f = ISZERO v133e
    0x1340: v1340(0x16fd) = CONST 
    0x1343: JUMPI v1340(0x16fd), v133f

    Begin block 0x1344
    prev=[0x133b], succ=[0x133b]
    =================================
    0x1344: v1344(0x0) = CONST 
    0x1344_0x0: v1344_0 = PHI v134a, v133barg0
    0x1347: SSTORE v1344_0, v1344(0x0)
    0x1348: v1348(0x1) = CONST 
    0x134a: v134a = ADD v1348(0x1), v1344_0
    0x134b: v134b(0x133b) = CONST 
    0x134e: JUMP v134b(0x133b)

    Begin block 0x133b
    prev=[0x1344], succ=[0x1344, 0x16fd]
    =================================
    0x133b_0x0: v133b_0 = PHI v134a, v133barg0
    0x133e: v133e = GT v133barg1, v133b_0
    0x133f: v133f = ISZERO v133e
    0x1340: v1340(0x16fd) = CONST 
    0x1343: JUMPI v1340(0x16fd), v133f

    Begin block 0x16fd
    prev=[0x133b], succ=[]
    =================================
    0x1700: RETURNPRIVATE v133barg2, v133barg1

}

function name()() public {
    Begin block 0x16b
    prev=[], succ=[0xbd60e]
    =================================
    0x16c: v16c(0x4dd31) = CONST 
    0x16f: v16f(0x1) = CONST 
    0x171: v171 = SLOAD v16f(0x1)
    0x173: JUMP v33c6(0xbd60e)
    0x33c6: v33c6(0xbd60e) = CONST 

    Begin block 0xbd60e
    prev=[0x16b], succ=[]
    =================================
    0xbd60f: vbd60f(0x40) = CONST 
    0xbd612: vbd612 = MLOAD vbd60f(0x40)
    0xbd615: MSTORE vbd612, v171
    0xbd616: vbd616 = MLOAD vbd60f(0x40)
    0xbd61a: vbd61a = SUB vbd612, vbd616
    0xbd61b: vbd61b(0x20) = CONST 
    0xbd61d: vbd61d = ADD vbd61b(0x20), vbd61a
    0xbd61f: RETURN vbd616, vbd61d

}

function recovered(uint256)() public {
    Begin block 0x186
    prev=[], succ=[0x203184, 0x2031c4]
    =================================
    0x187: v187(0x4dd93) = CONST 
    0x18a: v18a(0x4) = CONST 
    0x18c: v18c = CALLDATALOAD v18a(0x4)
    0x18d: v18d(0x3) = CONST 
    0x190: v190 = SLOAD v18d(0x3)
    0x194: v194 = LT v18c, v190
    0x195: v195 = ISZERO v194
    0x196: v196(0x2) = CONST 
    0x203124: v203124 = ISZERO v195
    0x203144: v203144(0x2031c4) = CONST 
    0x203164: JUMPI v203144(0x2031c4), v203124

    Begin block 0x203184
    prev=[0x186], succ=[]
    =================================
    0x2031a4: THROW 

    Begin block 0x2031c4
    prev=[0x186], succ=[0x4dd93]
    =================================
    0x19b: v19b(0x0) = CONST 
    0x19d: MSTORE v19b(0x0), v18d(0x3)
    0x19e: v19e(0xc2575a0e9e593c00f959f8c92f12db2869c3395a3b0502d05e2516446f71f85b) = CONST 
    0x1bf: v1bf = ADD v19e(0xc2575a0e9e593c00f959f8c92f12db2869c3395a3b0502d05e2516446f71f85b), v18c
    0x1c0: v1c0 = SLOAD v1bf
    0x1c1: v1c1(0x1) = CONST 
    0x1c3: v1c3(0xa0) = CONST 
    0x1c5: v1c5(0x2) = CONST 
    0x1c7: v1c7(0x10000000000000000000000000000000000000000) = EXP v1c5(0x2), v1c3(0xa0)
    0x1c8: v1c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c7(0x10000000000000000000000000000000000000000), v1c1(0x1)
    0x1c9: v1c9 = AND v1c8(0xffffffffffffffffffffffffffffffffffffffff), v1c0
    0x1cb: JUMP v187(0x4dd93)

    Begin block 0x4dd93
    prev=[0x2031c4], succ=[]
    =================================
    0x4dd94: v4dd94(0x40) = CONST 
    0x4dd97: v4dd97 = MLOAD v4dd94(0x40)
    0x4dd98: v4dd98(0x1) = CONST 
    0x4dd9a: v4dd9a(0xa0) = CONST 
    0x4dd9c: v4dd9c(0x2) = CONST 
    0x4dd9e: v4dd9e(0x10000000000000000000000000000000000000000) = EXP v4dd9c(0x2), v4dd9a(0xa0)
    0x4dd9f: v4dd9f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4dd9e(0x10000000000000000000000000000000000000000), v4dd98(0x1)
    0x4dda3: v4dda3 = AND v4dd9f(0xffffffffffffffffffffffffffffffffffffffff), v1c9
    0x4dda5: MSTORE v4dd97, v4dda3
    0x4dda6: v4dda6 = MLOAD v4dd94(0x40)
    0x4ddaa: v4ddaa = SUB v4dd97, v4dda6
    0x4ddab: v4ddab(0x20) = CONST 
    0x4ddad: v4ddad = ADD v4ddab(0x20), v4ddaa
    0x4ddaf: RETURN v4dda6, v4ddad

}

function totalSupply()() public {
    Begin block 0x1cc
    prev=[], succ=[0xbd663]
    =================================
    0x1cd: v1cd(0x4ddcf) = CONST 
    0x1d0: v1d0(0x4) = CONST 
    0x1d2: v1d2 = SLOAD v1d0(0x4)
    0x1d4: JUMP v47c6(0xbd663)
    0x47c6: v47c6(0xbd663) = CONST 

    Begin block 0xbd663
    prev=[0x1cc], succ=[]
    =================================
    0xbd664: vbd664(0x40) = CONST 
    0xbd667: vbd667 = MLOAD vbd664(0x40)
    0xbd66a: MSTORE vbd667, v1d2
    0xbd66b: vbd66b = MLOAD vbd664(0x40)
    0xbd66f: vbd66f = SUB vbd667, vbd66b
    0xbd670: vbd670(0x20) = CONST 
    0xbd672: vbd672 = ADD vbd670(0x20), vbd66f
    0xbd674: RETURN vbd66b, vbd672

}

function txGasPriceLimit()() public {
    Begin block 0x1d5
    prev=[], succ=[0xbd5dd]
    =================================
    0x1d6: v1d6(0x4de00) = CONST 
    0x1d9: v1d9(0x9) = CONST 
    0x1db: v1db = SLOAD v1d9(0x9)
    0x1dd: JUMP v51c6(0xbd5dd)
    0x51c6: v51c6(0xbd5dd) = CONST 

    Begin block 0xbd5dd
    prev=[0x1d5], succ=[]
    =================================
    0xbd5de: vbd5de(0x40) = CONST 
    0xbd5e1: vbd5e1 = MLOAD vbd5de(0x40)
    0xbd5e4: MSTORE vbd5e1, v1db
    0xbd5e5: vbd5e5 = MLOAD vbd5de(0x40)
    0xbd5e9: vbd5e9 = SUB vbd5e1, vbd5e5
    0xbd5ea: vbd5ea(0x20) = CONST 
    0xbd5ec: vbd5ec = ADD vbd5ea(0x20), vbd5e9
    0xbd5ee: RETURN vbd5e5, vbd5ec

}

function getAddress(bytes32)() public {
    Begin block 0x1de
    prev=[], succ=[0x4de31]
    =================================
    0x1df: v1df(0x4de31) = CONST 
    0x1e2: v1e2(0x4) = CONST 
    0x1e4: v1e4 = CALLDATALOAD v1e2(0x4)
    0x5bc6: v5bc6(0x1e5) = CONST 
    0x5be6: v5be6_0 = CALLPRIVATE v5bc6(0x1e5), v1e4, v1df(0x4de31)

    Begin block 0x4de31
    prev=[0x1de], succ=[]
    =================================
    0x4de32: v4de32(0x40) = CONST 
    0x4de35: v4de35 = MLOAD v4de32(0x40)
    0x4de36: v4de36(0x1) = CONST 
    0x4de38: v4de38(0xa0) = CONST 
    0x4de3a: v4de3a(0x2) = CONST 
    0x4de3c: v4de3c(0x10000000000000000000000000000000000000000) = EXP v4de3a(0x2), v4de38(0xa0)
    0x4de3d: v4de3d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4de3c(0x10000000000000000000000000000000000000000), v4de36(0x1)
    0x4de41: v4de41 = AND v4de3d(0xffffffffffffffffffffffffffffffffffffffff), v5be6_0
    0x4de43: MSTORE v4de35, v4de41
    0x4de44: v4de44 = MLOAD v4de32(0x40)
    0x4de48: v4de48 = SUB v4de35, v4de44
    0x4de49: v4de49(0x20) = CONST 
    0x4de4b: v4de4b = ADD v4de49(0x20), v4de48
    0x4de4d: RETURN v4de44, v4de4b

}

function 0x1e5(v1e5arg0, v1e5arg1) private {
    Begin block 0x1e5
    prev=[], succ=[0x2059c4, 0x205984]
    =================================
    0x1e6: v1e6(0x40) = CONST 
    0x1e9: v1e9 = MLOAD v1e6(0x40)
    0x1ea: v1ea(0x0) = CONST 
    0x1ed: v1ed = SLOAD v1ea(0x0)
    0x1ee: v1ee(0x2ade6c3600000000000000000000000000000000000000000000000000000000) = CONST 
    0x210: MSTORE v1e9, v1ee(0x2ade6c3600000000000000000000000000000000000000000000000000000000)
    0x211: v211(0x4) = CONST 
    0x214: v214 = ADD v1e9, v211(0x4)
    0x217: MSTORE v214, v1e5arg0
    0x219: v219 = MLOAD v1e6(0x40)
    0x21c: v21c(0x1) = CONST 
    0x21e: v21e(0xa0) = CONST 
    0x220: v220(0x2) = CONST 
    0x222: v222(0x10000000000000000000000000000000000000000) = EXP v220(0x2), v21e(0xa0)
    0x223: v223(0xffffffffffffffffffffffffffffffffffffffff) = SUB v222(0x10000000000000000000000000000000000000000), v21c(0x1)
    0x224: v224 = AND v223(0xffffffffffffffffffffffffffffffffffffffff), v1ed
    0x226: v226(0x2ade6c36) = CONST 
    0x22c: v22c(0x24) = CONST 
    0x230: v230 = ADD v22c(0x24), v1e9
    0x232: v232(0x20) = CONST 
    0x239: v239 = SUB v1e9, v219
    0x23a: v23a = ADD v239, v22c(0x24)
    0x23e: v23e(0x61da) = CONST 
    0x241: v241 = GAS 
    0x242: v242 = SUB v241, v23e(0x61da)
    0x243: v243 = CALL v242, v224, v1ea(0x0), v219, v23a, v219, v232(0x20)
    0x244: v244 = ISZERO v243
    0x245: v245(0x2) = CONST 
    0x205924: v205924 = ISZERO v244
    0x205944: v205944(0x2059c4) = CONST 
    0x205964: JUMPI v205944(0x2059c4), v205924

    Begin block 0x2059c4
    prev=[0x1e5], succ=[0xbd63f]
    =================================
    0x24b: v24b(0x40) = CONST 
    0x24d: v24d = MLOAD v24b(0x40)
    0x24e: v24e = MLOAD v24d
    0x65c6: v65c6(0xbd63f) = CONST 
    0x65e6: JUMP v65c6(0xbd63f)

    Begin block 0xbd63f
    prev=[0x2059c4], succ=[]
    =================================
    0xbd643: RETURNPRIVATE v1e5arg1, v24e

    Begin block 0x205984
    prev=[0x1e5], succ=[]
    =================================
    0x2059a4: THROW 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x257
    prev=[], succ=[0x4de6d]
    =================================
    0x258: v258(0x4de6d) = CONST 
    0x25b: v25b(0x4) = CONST 
    0x25d: v25d = CALLDATALOAD v25b(0x4)
    0x25e: v25e(0x24) = CONST 
    0x260: v260 = CALLDATALOAD v25e(0x24)
    0x261: v261(0x44) = CONST 
    0x263: v263 = CALLDATALOAD v261(0x44)
    0x264: v264(0x0) = CONST 
    0x6fc6: v6fc6(0xbd6b9) = CONST 
    0x6fe6: v6fe6_0 = CALLPRIVATE v6fc6(0xbd6b9), v264(0x0), v263, v260, v25d, v258(0x4de6d)

    Begin block 0x4de6d
    prev=[0x257], succ=[]
    =================================
    0x4de6e: v4de6e(0x40) = CONST 
    0x4de71: v4de71 = MLOAD v4de6e(0x40)
    0x4de74: MSTORE v4de71, v6fe6_0
    0x4de75: v4de75 = MLOAD v4de6e(0x40)
    0x4de79: v4de79 = SUB v4de71, v4de75
    0x4de7a: v4de7a(0x20) = CONST 
    0x4de7c: v4de7c = ADD v4de7a(0x20), v4de79
    0x4de7e: RETURN v4de75, v4de7c

}

function updateRefundGas()() public {
    Begin block 0x26d
    prev=[], succ=[0x2a0, 0x305]
    =================================
    0x26e: v26e(0x4de9e) = CONST 
    0x271: v271(0x0) = CONST 
    0x274: v274 = SLOAD v271(0x0)
    0x279: v279(0x99) = CONST 
    0x27b: v27b(0x2) = CONST 
    0x27d: v27d(0x200000000000000000000000000000000000000) = EXP v27b(0x2), v279(0x99)
    0x27e: v27e(0x31bab93932b731bca7bbb732b9) = CONST 
    0x28c: v28c(0x63757272656e63794f776e657200000000000000000000000000000000000000) = MUL v27e(0x31bab93932b731bca7bbb732b9), v27d(0x200000000000000000000000000000000000000)
    0x28e: v28e(0x1) = CONST 
    0x290: v290(0xa0) = CONST 
    0x292: v292(0x2) = CONST 
    0x294: v294(0x10000000000000000000000000000000000000000) = EXP v292(0x2), v290(0xa0)
    0x295: v295(0xffffffffffffffffffffffffffffffffffffffff) = SUB v294(0x10000000000000000000000000000000000000000), v28e(0x1)
    0x296: v296 = AND v295(0xffffffffffffffffffffffffffffffffffffffff), v274
    0x298: v298 = EQ v271(0x0), v296
    0x29a: v29a = ISZERO v298
    0x29c: v29c(0x305) = CONST 
    0x29f: JUMPI v29c(0x305), v298

    Begin block 0x2a0
    prev=[0x26d], succ=[0x207784, 0x2077c4]
    =================================
    0x2a1: v2a1(0x40) = CONST 
    0x2a4: v2a4 = MLOAD v2a1(0x40)
    0x2a6: v2a6 = SLOAD v271(0x0)
    0x2a7: v2a7(0x1) = CONST 
    0x2a9: v2a9 = SLOAD v2a7(0x1)
    0x2aa: v2aa(0xe4) = CONST 
    0x2ac: v2ac(0x2) = CONST 
    0x2ae: v2ae(0x1000000000000000000000000000000000000000000000000000000000) = EXP v2ac(0x2), v2aa(0xe4)
    0x2af: v2af(0xa1add51) = CONST 
    0x2b4: v2b4(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v2af(0xa1add51), v2ae(0x1000000000000000000000000000000000000000000000000000000000)
    0x2b6: MSTORE v2a4, v2b4(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x2b7: v2b7(0x4) = CONST 
    0x2ba: v2ba = ADD v2a4, v2b7(0x4)
    0x2bb: MSTORE v2ba, v2a9
    0x2bc: v2bc(0x24) = CONST 
    0x2bf: v2bf = ADD v2a4, v2bc(0x24)
    0x2c2: MSTORE v2bf, v28c(0x63757272656e63794f776e657200000000000000000000000000000000000000)
    0x2c3: v2c3 = CALLER 
    0x2c4: v2c4(0x1) = CONST 
    0x2c6: v2c6(0xa0) = CONST 
    0x2c8: v2c8(0x2) = CONST 
    0x2ca: v2ca(0x10000000000000000000000000000000000000000) = EXP v2c8(0x2), v2c6(0xa0)
    0x2cb: v2cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ca(0x10000000000000000000000000000000000000000), v2c4(0x1)
    0x2ce: v2ce = AND v2cb(0xffffffffffffffffffffffffffffffffffffffff), v2c3
    0x2cf: v2cf(0x44) = CONST 
    0x2d2: v2d2 = ADD v2a4, v2cf(0x44)
    0x2d3: MSTORE v2d2, v2ce
    0x2d5: v2d5 = MLOAD v2a1(0x40)
    0x2d7: v2d7 = AND v2cb(0xffffffffffffffffffffffffffffffffffffffff), v2a6
    0x2d9: v2d9(0xa1add510) = CONST 
    0x2df: v2df(0x64) = CONST 
    0x2e3: v2e3 = ADD v2df(0x64), v2a4
    0x2e5: v2e5(0x20) = CONST 
    0x2ed: v2ed = SUB v2a4, v2d5
    0x2ee: v2ee = ADD v2ed, v2df(0x64)
    0x2f2: v2f2(0x61da) = CONST 
    0x2f5: v2f5 = GAS 
    0x2f6: v2f6 = SUB v2f5, v2f2(0x61da)
    0x2f7: v2f7 = CALL v2f6, v2d7, v271(0x0), v2d5, v2ee, v2d5, v2e5(0x20)
    0x2f8: v2f8 = ISZERO v2f7
    0x2f9: v2f9(0x2) = CONST 
    0x207724: v207724 = ISZERO v2f8
    0x207744: v207744(0x2077c4) = CONST 
    0x207764: JUMPI v207744(0x2077c4), v207724

    Begin block 0x207784
    prev=[0x2a0], succ=[]
    =================================
    0x2077a4: THROW 

    Begin block 0x2077c4
    prev=[0x2a0], succ=[0x305]
    =================================
    0x2ff: v2ff(0x40) = CONST 
    0x301: v301 = MLOAD v2ff(0x40)
    0x302: v302 = MLOAD v301
    0x79c6: v79c6(0x305) = CONST 
    0x79e6: JUMP v79c6(0x305)

    Begin block 0x305
    prev=[0x26d, 0x2077c4], succ=[0x30b, 0xce4]
    =================================
    0x305_0x0: v305_0 = PHI v29a, v302
    0x306: v306 = ISZERO v305_0
    0x307: v307(0xce4) = CONST 
    0x30a: JUMPI v307(0xce4), v306

    Begin block 0x30b
    prev=[0x305], succ=[0xceb]
    =================================
    0x30b: v30b = GAS 
    0x30e: v30e = GASPRICE 
    0x30f: v30f(0xb) = CONST 
    0x311: v311(0x0) = CONST 
    0x314: v314 = SLOAD v30f(0xb)
    0x315: v315 = GAS 
    0x317: v317 = SUB v30b, v315
    0x318: v318 = ADD v317, v314
    0x319: v319 = MUL v318, v30e
    0x31c: v31c(0xceb) = CONST 
    0x31f: v31f(0x1) = CONST 
    0x321: v321(0xd0c) = CONST 
    0x324: v324_0 = CALLPRIVATE v321(0xd0c), v31f(0x1), v31c(0xceb)

    Begin block 0xceb
    prev=[0x30b], succ=[0xcf2, 0xd1e]
    =================================
    0xcec: vcec = ISZERO v324_0
    0xced: vced = ISZERO vcec
    0xcee: vcee(0xd1e) = CONST 
    0xcf1: JUMPI vcee(0xd1e), vced

    Begin block 0xcf2
    prev=[0xceb], succ=[0x4e4fa]
    =================================
    0xcf2: vcf2(0x0) = CONST 
    0xcf7: vcf7(0x4e4fa) = CONST 
    0xcfa: JUMP vcf7(0x4e4fa)

    Begin block 0x4e4fa
    prev=[0xcf2], succ=[0x4de9e]
    =================================
    0x4e4fe: JUMP v26e(0x4de9e)

    Begin block 0x4de9e
    prev=[0x4e542, 0x4e4fa, 0xbd71b], succ=[]
    =================================
    0x4de9e_0x0: v4de9e_0 = PHI v271(0x0), vcf2(0x0), vd21
    0x4de9f: v4de9f(0x40) = CONST 
    0x4dea2: v4dea2 = MLOAD v4de9f(0x40)
    0x4dea5: MSTORE v4dea2, v4de9e_0
    0x4dea6: v4dea6 = MLOAD v4de9f(0x40)
    0x4deaa: v4deaa = SUB v4dea2, v4dea6
    0x4deab: v4deab(0x20) = CONST 
    0x4dead: v4dead = ADD v4deab(0x20), v4deaa
    0x4deaf: RETURN v4dea6, v4dead

    Begin block 0xd1e
    prev=[0xceb], succ=[0x4e542]
    =================================
    0xd1f: vd1f = GAS 
    0xd21: vd21 = SUB v30b, vd1f
    0xd22: vd22(0xb) = CONST 
    0xd26: SSTORE vd22(0xb), vd21
    0xd29: vd29(0x4e542) = CONST 
    0xd2e: JUMP vd29(0x4e542)

    Begin block 0x4e542
    prev=[0xd1e], succ=[0x4de9e]
    =================================
    0x4e546: JUMP v26e(0x4de9e)

    Begin block 0xce4
    prev=[0x305], succ=[0xbd71b]
    =================================
    0x187c6: v187c6(0xbd71b) = CONST 
    0x187e6: JUMP v187c6(0xbd71b)

    Begin block 0xbd71b
    prev=[0xce4], succ=[0x4de9e]
    =================================
    0xbd71f: JUMP v26e(0x4de9e)

}

function feeAddr()() public {
    Begin block 0x325
    prev=[], succ=[0xbd6df]
    =================================
    0x326: v326(0x4decf) = CONST 
    0x329: v329(0x8) = CONST 
    0x32b: v32b = SLOAD v329(0x8)
    0x32c: v32c(0x1) = CONST 
    0x32e: v32e(0xa0) = CONST 
    0x330: v330(0x2) = CONST 
    0x332: v332(0x10000000000000000000000000000000000000000) = EXP v330(0x2), v32e(0xa0)
    0x333: v333(0xffffffffffffffffffffffffffffffffffffffff) = SUB v332(0x10000000000000000000000000000000000000000), v32c(0x1)
    0x334: v334 = AND v333(0xffffffffffffffffffffffffffffffffffffffff), v32b
    0x336: JUMP v83c6(0xbd6df)
    0x83c6: v83c6(0xbd6df) = CONST 

    Begin block 0xbd6df
    prev=[0x325], succ=[]
    =================================
    0xbd6e0: vbd6e0(0x40) = CONST 
    0xbd6e3: vbd6e3 = MLOAD vbd6e0(0x40)
    0xbd6e4: vbd6e4(0x1) = CONST 
    0xbd6e6: vbd6e6(0xa0) = CONST 
    0xbd6e8: vbd6e8(0x2) = CONST 
    0xbd6ea: vbd6ea(0x10000000000000000000000000000000000000000) = EXP vbd6e8(0x2), vbd6e6(0xa0)
    0xbd6eb: vbd6eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd6ea(0x10000000000000000000000000000000000000000), vbd6e4(0x1)
    0xbd6ef: vbd6ef = AND vbd6eb(0xffffffffffffffffffffffffffffffffffffffff), v334
    0xbd6f1: MSTORE vbd6e3, vbd6ef
    0xbd6f2: vbd6f2 = MLOAD vbd6e0(0x40)
    0xbd6f6: vbd6f6 = SUB vbd6e3, vbd6f2
    0xbd6f7: vbd6f7(0x20) = CONST 
    0xbd6f9: vbd6f9 = ADD vbd6f7(0x20), vbd6f6
    0xbd6fb: RETURN vbd6f2, vbd6f9

}

function setupTreasury(address,uint256)() public {
    Begin block 0x337
    prev=[], succ=[0x36c, 0x3d1]
    =================================
    0x338: v338(0x4df0b) = CONST 
    0x33b: v33b(0x4) = CONST 
    0x33d: v33d = CALLDATALOAD v33b(0x4)
    0x33e: v33e(0x24) = CONST 
    0x340: v340 = CALLDATALOAD v33e(0x24)
    0x341: v341(0x0) = CONST 
    0x344: v344 = SLOAD v341(0x0)
    0x345: v345(0x99) = CONST 
    0x347: v347(0x2) = CONST 
    0x349: v349(0x200000000000000000000000000000000000000) = EXP v347(0x2), v345(0x99)
    0x34a: v34a(0x31bab93932b731bca7bbb732b9) = CONST 
    0x358: v358(0x63757272656e63794f776e657200000000000000000000000000000000000000) = MUL v34a(0x31bab93932b731bca7bbb732b9), v349(0x200000000000000000000000000000000000000)
    0x35a: v35a(0x1) = CONST 
    0x35c: v35c(0xa0) = CONST 
    0x35e: v35e(0x2) = CONST 
    0x360: v360(0x10000000000000000000000000000000000000000) = EXP v35e(0x2), v35c(0xa0)
    0x361: v361(0xffffffffffffffffffffffffffffffffffffffff) = SUB v360(0x10000000000000000000000000000000000000000), v35a(0x1)
    0x362: v362 = AND v361(0xffffffffffffffffffffffffffffffffffffffff), v344
    0x364: v364 = EQ v341(0x0), v362
    0x366: v366 = ISZERO v364
    0x368: v368(0x3d1) = CONST 
    0x36b: JUMPI v368(0x3d1), v364

    Begin block 0x36c
    prev=[0x337], succ=[0x209584, 0x2095c4]
    =================================
    0x36d: v36d(0x40) = CONST 
    0x370: v370 = MLOAD v36d(0x40)
    0x372: v372 = SLOAD v341(0x0)
    0x373: v373(0x1) = CONST 
    0x375: v375 = SLOAD v373(0x1)
    0x376: v376(0xe4) = CONST 
    0x378: v378(0x2) = CONST 
    0x37a: v37a(0x1000000000000000000000000000000000000000000000000000000000) = EXP v378(0x2), v376(0xe4)
    0x37b: v37b(0xa1add51) = CONST 
    0x380: v380(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v37b(0xa1add51), v37a(0x1000000000000000000000000000000000000000000000000000000000)
    0x382: MSTORE v370, v380(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x383: v383(0x4) = CONST 
    0x386: v386 = ADD v370, v383(0x4)
    0x387: MSTORE v386, v375
    0x388: v388(0x24) = CONST 
    0x38b: v38b = ADD v370, v388(0x24)
    0x38e: MSTORE v38b, v358(0x63757272656e63794f776e657200000000000000000000000000000000000000)
    0x38f: v38f = CALLER 
    0x390: v390(0x1) = CONST 
    0x392: v392(0xa0) = CONST 
    0x394: v394(0x2) = CONST 
    0x396: v396(0x10000000000000000000000000000000000000000) = EXP v394(0x2), v392(0xa0)
    0x397: v397(0xffffffffffffffffffffffffffffffffffffffff) = SUB v396(0x10000000000000000000000000000000000000000), v390(0x1)
    0x39a: v39a = AND v397(0xffffffffffffffffffffffffffffffffffffffff), v38f
    0x39b: v39b(0x44) = CONST 
    0x39e: v39e = ADD v370, v39b(0x44)
    0x39f: MSTORE v39e, v39a
    0x3a1: v3a1 = MLOAD v36d(0x40)
    0x3a3: v3a3 = AND v397(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x3a5: v3a5(0xa1add510) = CONST 
    0x3ab: v3ab(0x64) = CONST 
    0x3af: v3af = ADD v3ab(0x64), v370
    0x3b1: v3b1(0x20) = CONST 
    0x3b9: v3b9 = SUB v370, v3a1
    0x3ba: v3ba = ADD v3b9, v3ab(0x64)
    0x3be: v3be(0x61da) = CONST 
    0x3c1: v3c1 = GAS 
    0x3c2: v3c2 = SUB v3c1, v3be(0x61da)
    0x3c3: v3c3 = CALL v3c2, v3a3, v341(0x0), v3a1, v3ba, v3a1, v3b1(0x20)
    0x3c4: v3c4 = ISZERO v3c3
    0x3c5: v3c5(0x2) = CONST 
    0x209524: v209524 = ISZERO v3c4
    0x209544: v209544(0x2095c4) = CONST 
    0x209564: JUMPI v209544(0x2095c4), v209524

    Begin block 0x209584
    prev=[0x36c], succ=[]
    =================================
    0x2095a4: THROW 

    Begin block 0x2095c4
    prev=[0x36c], succ=[0x3d1]
    =================================
    0x3cb: v3cb(0x40) = CONST 
    0x3cd: v3cd = MLOAD v3cb(0x40)
    0x3ce: v3ce = MLOAD v3cd
    0x8dc6: v8dc6(0x3d1) = CONST 
    0x8de6: JUMP v8dc6(0x3d1)

    Begin block 0x3d1
    prev=[0x337, 0x2095c4], succ=[0x3d7, 0x4df3c]
    =================================
    0x3d1_0x0: v3d1_0 = PHI v366, v3ce
    0x3d2: v3d2 = ISZERO v3d1_0
    0x3d3: v3d3(0x4df3c) = CONST 
    0x3d6: JUMPI v3d3(0x4df3c), v3d2

    Begin block 0x3d7
    prev=[0x3d1], succ=[0x3e0, 0xdb8]
    =================================
    0x3d8: v3d8(0x0) = CONST 
    0x3da: v3da = EQ v3d8(0x0), v340
    0x3db: v3db = ISZERO v3da
    0x3dc: v3dc(0xdb8) = CONST 
    0x3df: JUMPI v3dc(0xdb8), v3db

    Begin block 0x3e0
    prev=[0x3d7], succ=[0x4df62]
    =================================
    0x3e0: v3e0(0x0) = CONST 
    0x3e5: v3e5(0x4df62) = CONST 
    0x3e8: JUMP v3e5(0x4df62)

    Begin block 0x4df62
    prev=[0x3e0], succ=[0x4df0b]
    =================================
    0x4df67: JUMP v338(0x4df0b)

    Begin block 0x4df0b
    prev=[0x4df3c, 0x4df62, 0x67dc0], succ=[]
    =================================
    0x4df0b_0x0: v4df0b_0 = PHI v341(0x0), v3e0(0x0), ve21(0x1)
    0x4df0c: v4df0c(0x40) = CONST 
    0x4df0f: v4df0f = MLOAD v4df0c(0x40)
    0x4df12: MSTORE v4df0f, v4df0b_0
    0x4df13: v4df13 = MLOAD v4df0c(0x40)
    0x4df17: v4df17 = SUB v4df0f, v4df13
    0x4df18: v4df18(0x20) = CONST 
    0x4df1a: v4df1a = ADD v4df18(0x20), v4df17
    0x4df1c: RETURN v4df13, v4df1a

    Begin block 0xdb8
    prev=[0x3d7], succ=[0xdda, 0xe16]
    =================================
    0xdb9: vdb9(0xc) = CONST 
    0xdbc: vdbc = SLOAD vdb9(0xc)
    0xdbd: vdbd(0x1) = CONST 
    0xdbf: vdbf(0xa0) = CONST 
    0xdc1: vdc1(0x2) = CONST 
    0xdc3: vdc3(0x10000000000000000000000000000000000000000) = EXP vdc1(0x2), vdbf(0xa0)
    0xdc4: vdc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdc3(0x10000000000000000000000000000000000000000), vdbd(0x1)
    0xdc5: vdc5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vdc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xdc6: vdc6 = AND vdc5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vdbc
    0xdc8: vdc8 = OR v33d, vdc6
    0xdca: SSTORE vdb9(0xc), vdc8
    0xdcb: vdcb(0x9) = CONST 
    0xdcf: SSTORE vdcb(0x9), v340
    0xdd0: vdd0(0x0) = CONST 
    0xdd2: vdd2 = CALLVALUE 
    0xdd3: vdd3 = GT vdd2, vdd0(0x0)
    0xdd5: vdd5 = ISZERO vdd3
    0xdd6: vdd6(0xe16) = CONST 
    0xdd9: JUMPI vdd6(0xe16), vdd5

    Begin block 0xdda
    prev=[0xdb8], succ=[0xe16]
    =================================
    0xddb: vddb(0xc) = CONST 
    0xddd: vddd(0x0) = CONST 
    0xde0: vde0 = SLOAD vddb(0xc)
    0xde2: vde2(0x100) = CONST 
    0xde5: vde5(0x1) = EXP vde2(0x100), vddd(0x0)
    0xde7: vde7 = DIV vde0, vde5(0x1)
    0xde8: vde8(0x1) = CONST 
    0xdea: vdea(0xa0) = CONST 
    0xdec: vdec(0x2) = CONST 
    0xdee: vdee(0x10000000000000000000000000000000000000000) = EXP vdec(0x2), vdea(0xa0)
    0xdef: vdef(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdee(0x10000000000000000000000000000000000000000), vde8(0x1)
    0xdf0: vdf0 = AND vdef(0xffffffffffffffffffffffffffffffffffffffff), vde7
    0xdf1: vdf1(0x1) = CONST 
    0xdf3: vdf3(0xa0) = CONST 
    0xdf5: vdf5(0x2) = CONST 
    0xdf7: vdf7(0x10000000000000000000000000000000000000000) = EXP vdf5(0x2), vdf3(0xa0)
    0xdf8: vdf8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdf7(0x10000000000000000000000000000000000000000), vdf1(0x1)
    0xdf9: vdf9 = AND vdf8(0xffffffffffffffffffffffffffffffffffffffff), vdf0
    0xdfa: vdfa(0x0) = CONST 
    0xdfc: vdfc = CALLVALUE 
    0xdfd: vdfd(0x40) = CONST 
    0xdff: vdff = MLOAD vdfd(0x40)
    0xe03: ve03(0x0) = CONST 
    0xe05: ve05(0x40) = CONST 
    0xe07: ve07 = MLOAD ve05(0x40)
    0xe0a: ve0a = SUB vdff, ve07
    0xe0f: ve0f = CALL vdfa(0x0), vdf9, vdfc, ve07, ve0a, ve07, ve03(0x0)
    0xe15: ve15 = ISZERO ve0f
    0x1afc6: v1afc6(0xe16) = CONST 
    0x1afe6: JUMP v1afc6(0xe16)

    Begin block 0xe16
    prev=[0xdb8, 0xdda], succ=[0xe1c, 0xe20]
    =================================
    0xe16_0x0: ve16_0 = PHI vdd3, ve15
    0xe17: ve17 = ISZERO ve16_0
    0xe18: ve18(0xe20) = CONST 
    0xe1b: JUMPI ve18(0xe20), ve17

    Begin block 0xe1c
    prev=[0xe16], succ=[]
    =================================
    0xe1c: ve1c(0x2) = CONST 
    0x220724: THROW 

    Begin block 0xe20
    prev=[0xe16], succ=[0x67dc0]
    =================================
    0xe21: ve21(0x1) = CONST 
    0xe26: ve26(0x67dc0) = CONST 
    0xe29: JUMP ve26(0x67dc0)

    Begin block 0x67dc0
    prev=[0xe20], succ=[0x4df0b]
    =================================
    0x67dc5: JUMP v338(0x4df0b)

    Begin block 0x4df3c
    prev=[0x3d1], succ=[0x4df0b]
    =================================
    0x4df42: JUMP v338(0x4df0b)

}

function absMaxFee()() public {
    Begin block 0x3e9
    prev=[], succ=[0xbd73f]
    =================================
    0x3ea: v3ea(0x4df87) = CONST 
    0x3ed: v3ed(0x7) = CONST 
    0x3ef: v3ef = SLOAD v3ed(0x7)
    0x3f1: JUMP v97c6(0xbd73f)
    0x97c6: v97c6(0xbd73f) = CONST 

    Begin block 0xbd73f
    prev=[0x3e9], succ=[]
    =================================
    0xbd740: vbd740(0x40) = CONST 
    0xbd743: vbd743 = MLOAD vbd740(0x40)
    0xbd746: MSTORE vbd743, v3ef
    0xbd747: vbd747 = MLOAD vbd740(0x40)
    0xbd74b: vbd74b = SUB vbd743, vbd747
    0xbd74c: vbd74c(0x20) = CONST 
    0xbd74e: vbd74e = ADD vbd74c(0x20), vbd74b
    0xbd750: RETURN vbd747, vbd74e

}

function refundGas()() public {
    Begin block 0x3f2
    prev=[], succ=[0xbd770]
    =================================
    0x3f3: v3f3(0x4dfb8) = CONST 
    0x3f6: v3f6(0xb) = CONST 
    0x3f8: v3f8 = SLOAD v3f6(0xb)
    0x3fa: JUMP va1c6(0xbd770)
    0xa1c6: va1c6(0xbd770) = CONST 

    Begin block 0xbd770
    prev=[0x3f2], succ=[]
    =================================
    0xbd771: vbd771(0x40) = CONST 
    0xbd774: vbd774 = MLOAD vbd771(0x40)
    0xbd777: MSTORE vbd774, v3f8
    0xbd778: vbd778 = MLOAD vbd771(0x40)
    0xbd77c: vbd77c = SUB vbd774, vbd778
    0xbd77d: vbd77d(0x20) = CONST 
    0xbd77f: vbd77f = ADD vbd77d(0x20), vbd77c
    0xbd781: RETURN vbd778, vbd77f

}

function setFee(uint256,uint256,uint256)() public {
    Begin block 0x3fb
    prev=[], succ=[0x440, 0x4a5]
    =================================
    0x3fc: v3fc(0x4dfe9) = CONST 
    0x3ff: v3ff(0x4) = CONST 
    0x401: v401 = CALLDATALOAD v3ff(0x4)
    0x402: v402(0x24) = CONST 
    0x404: v404 = CALLDATALOAD v402(0x24)
    0x405: v405(0x44) = CONST 
    0x407: v407 = CALLDATALOAD v405(0x44)
    0x408: v408(0x0) = CONST 
    0x40b: v40b = SLOAD v408(0x0)
    0x40c: v40c(0x63726f6e00000000000000000000000000000000000000000000000000000000) = CONST 
    0x42e: v42e(0x1) = CONST 
    0x430: v430(0xa0) = CONST 
    0x432: v432(0x2) = CONST 
    0x434: v434(0x10000000000000000000000000000000000000000) = EXP v432(0x2), v430(0xa0)
    0x435: v435(0xffffffffffffffffffffffffffffffffffffffff) = SUB v434(0x10000000000000000000000000000000000000000), v42e(0x1)
    0x436: v436 = AND v435(0xffffffffffffffffffffffffffffffffffffffff), v40b
    0x438: v438 = EQ v408(0x0), v436
    0x43a: v43a = ISZERO v438
    0x43c: v43c(0x4a5) = CONST 
    0x43f: JUMPI v43c(0x4a5), v438

    Begin block 0x440
    prev=[0x3fb], succ=[0x20bdc4, 0x20bd84]
    =================================
    0x441: v441(0x40) = CONST 
    0x444: v444 = MLOAD v441(0x40)
    0x446: v446 = SLOAD v408(0x0)
    0x447: v447(0x1) = CONST 
    0x449: v449 = SLOAD v447(0x1)
    0x44a: v44a(0xe4) = CONST 
    0x44c: v44c(0x2) = CONST 
    0x44e: v44e(0x1000000000000000000000000000000000000000000000000000000000) = EXP v44c(0x2), v44a(0xe4)
    0x44f: v44f(0xa1add51) = CONST 
    0x454: v454(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v44f(0xa1add51), v44e(0x1000000000000000000000000000000000000000000000000000000000)
    0x456: MSTORE v444, v454(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x457: v457(0x4) = CONST 
    0x45a: v45a = ADD v444, v457(0x4)
    0x45b: MSTORE v45a, v449
    0x45c: v45c(0x24) = CONST 
    0x45f: v45f = ADD v444, v45c(0x24)
    0x462: MSTORE v45f, v40c(0x63726f6e00000000000000000000000000000000000000000000000000000000)
    0x463: v463 = CALLER 
    0x464: v464(0x1) = CONST 
    0x466: v466(0xa0) = CONST 
    0x468: v468(0x2) = CONST 
    0x46a: v46a(0x10000000000000000000000000000000000000000) = EXP v468(0x2), v466(0xa0)
    0x46b: v46b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46a(0x10000000000000000000000000000000000000000), v464(0x1)
    0x46e: v46e = AND v46b(0xffffffffffffffffffffffffffffffffffffffff), v463
    0x46f: v46f(0x44) = CONST 
    0x472: v472 = ADD v444, v46f(0x44)
    0x473: MSTORE v472, v46e
    0x475: v475 = MLOAD v441(0x40)
    0x477: v477 = AND v46b(0xffffffffffffffffffffffffffffffffffffffff), v446
    0x479: v479(0xa1add510) = CONST 
    0x47f: v47f(0x64) = CONST 
    0x483: v483 = ADD v47f(0x64), v444
    0x485: v485(0x20) = CONST 
    0x48d: v48d = SUB v444, v475
    0x48e: v48e = ADD v48d, v47f(0x64)
    0x492: v492(0x61da) = CONST 
    0x495: v495 = GAS 
    0x496: v496 = SUB v495, v492(0x61da)
    0x497: v497 = CALL v496, v477, v408(0x0), v475, v48e, v475, v485(0x20)
    0x498: v498 = ISZERO v497
    0x499: v499(0x2) = CONST 
    0x20bd24: v20bd24 = ISZERO v498
    0x20bd44: v20bd44(0x20bdc4) = CONST 
    0x20bd64: JUMPI v20bd44(0x20bdc4), v20bd24

    Begin block 0x20bdc4
    prev=[0x440], succ=[0x4a5]
    =================================
    0x49f: v49f(0x40) = CONST 
    0x4a1: v4a1 = MLOAD v49f(0x40)
    0x4a2: v4a2 = MLOAD v4a1
    0xabc6: vabc6(0x4a5) = CONST 
    0xabe6: JUMP vabc6(0x4a5)

    Begin block 0x4a5
    prev=[0x3fb, 0x20bdc4], succ=[0x4ab, 0x4e01a]
    =================================
    0x4a5_0x0: v4a5_0 = PHI v43a, v4a2
    0x4a6: v4a6 = ISZERO v4a5_0
    0x4a7: v4a7(0x4e01a) = CONST 
    0x4aa: JUMPI v4a7(0x4e01a), v4a6

    Begin block 0x4ab
    prev=[0x4a5], succ=[0x4bc, 0x4c1]
    =================================
    0x4ab: v4ab(0x4e041) = CONST 
    0x4b1: v4b1(0x0) = CONST 
    0x4b3: v4b3(0x0) = CONST 
    0x4b6: v4b6 = LT v401, v4b3(0x0)
    0x4b8: v4b8(0x4c1) = CONST 
    0x4bb: JUMPI v4b8(0x4c1), v4b6

    Begin block 0x4bc
    prev=[0x4ab], succ=[0x4c1]
    =================================
    0x4bd: v4bd(0x0) = CONST 
    0x4c0: v4c0 = LT v404, v4bd(0x0)
    0xb5c6: vb5c6(0x4c1) = CONST 
    0xb5e6: JUMP vb5c6(0x4c1)

    Begin block 0x4c1
    prev=[0x4ab, 0x4bc], succ=[0x4c7, 0x4cd]
    =================================
    0x4c1_0x0: v4c1_0 = PHI v4b6, v4c0
    0x4c3: v4c3(0x4cd) = CONST 
    0x4c6: JUMPI v4c3(0x4cd), v4c1_0

    Begin block 0x4c7
    prev=[0x4c1], succ=[0x4cd]
    =================================
    0x4c8: v4c8(0x2710) = CONST 
    0x4cc: v4cc = GT v404, v4c8(0x2710)
    0xbfc6: vbfc6(0x4cd) = CONST 
    0xbfe6: JUMP vbfc6(0x4cd)

    Begin block 0x4cd
    prev=[0x4c1, 0x4c7], succ=[0x4d3, 0x4d8]
    =================================
    0x4cd_0x0: v4cd_0 = PHI v4b6, v4c0, v4cc
    0x4cf: v4cf(0x4d8) = CONST 
    0x4d2: JUMPI v4cf(0x4d8), v4cd_0

    Begin block 0x4d3
    prev=[0x4cd], succ=[0x4d8]
    =================================
    0x4d4: v4d4(0x0) = CONST 
    0x4d7: v4d7 = LT v407, v4d4(0x0)
    0xc9c6: vc9c6(0x4d8) = CONST 
    0xc9e6: JUMP vc9c6(0x4d8)

    Begin block 0x4d8
    prev=[0x4cd, 0x4d3], succ=[0x4de, 0x4e2]
    =================================
    0x4d8_0x0: v4d8_0 = PHI v4b6, v4c0, v4cc, v4d7
    0x4da: v4da(0x4e2) = CONST 
    0x4dd: JUMPI v4da(0x4e2), v4d8_0

    Begin block 0x4de
    prev=[0x4d8], succ=[0x4e2]
    =================================
    0x4e1: v4e1 = LT v407, v401
    0xd3c6: vd3c6(0x4e2) = CONST 
    0xd3e6: JUMP vd3c6(0x4e2)

    Begin block 0x4e2
    prev=[0x4d8, 0x4de], succ=[0x4e8, 0x13ca]
    =================================
    0x4e2_0x0: v4e2_0 = PHI v4b6, v4c0, v4cc, v4d7, v4e1
    0x4e3: v4e3 = ISZERO v4e2_0
    0x4e4: v4e4(0x13ca) = CONST 
    0x4e7: JUMPI v4e4(0x13ca), v4e3

    Begin block 0x4e8
    prev=[0x4e2], succ=[0x4e068]
    =================================
    0x4e8: v4e8 = CALLER 
    0x4e9: v4e9(0x1) = CONST 
    0x4eb: v4eb(0xa0) = CONST 
    0x4ed: v4ed(0x2) = CONST 
    0x4ef: v4ef(0x10000000000000000000000000000000000000000) = EXP v4ed(0x2), v4eb(0xa0)
    0x4f0: v4f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ef(0x10000000000000000000000000000000000000000), v4e9(0x1)
    0x4f1: v4f1 = AND v4f0(0xffffffffffffffffffffffffffffffffffffffff), v4e8
    0x4f2: v4f2 = ORIGIN 
    0x4f3: v4f3(0x1) = CONST 
    0x4f5: v4f5(0xa0) = CONST 
    0x4f7: v4f7(0x2) = CONST 
    0x4f9: v4f9(0x10000000000000000000000000000000000000000) = EXP v4f7(0x2), v4f5(0xa0)
    0x4fa: v4fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f9(0x10000000000000000000000000000000000000000), v4f3(0x1)
    0x4fb: v4fb = AND v4fa(0xffffffffffffffffffffffffffffffffffffffff), v4f2
    0x4fc: v4fc(0x1) = CONST 
    0x4fe: v4fe(0x0) = CONST 
    0x501: v501 = MLOAD v4fe(0x0)
    0x502: v502(0x20) = CONST 
    0x504: v504(0x19cc) = CONST 
    0x50c: MSTORE v4fe(0x0), v501
    0x50d: v50d(0x40) = CONST 
    0x50f: v50f = MLOAD v50d(0x40)
    0x513: v513(0x40) = CONST 
    0x515: v515 = MLOAD v513(0x40)
    0x518: v518 = SUB v50f, v515
    0x51a: LOG4 v515, v518, v20d124(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425), v4fc(0x1), v4fb, v4f1
    0x51c: v51c(0x0) = CONST 
    0x51e: v51e(0x4e068) = CONST 
    0x521: JUMP v51e(0x4e068)
    0x20d124: v20d124(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425) = CONST 

    Begin block 0x4e068
    prev=[0x4e8], succ=[0x4e041]
    =================================
    0x4e06e: JUMP v4ab(0x4e041)

    Begin block 0x4e041
    prev=[0x4e068, 0x9d5b6], succ=[0xf7210]
    =================================
    0x4e045: v4e045(0xf7210) = CONST 
    0x4e048: JUMP v4e045(0xf7210)

    Begin block 0xf7210
    prev=[0x4e041], succ=[0x4dfe9]
    =================================
    0xf7216: JUMP v3fc(0x4dfe9)

    Begin block 0x4dfe9
    prev=[0x4e01a, 0xf7210], succ=[]
    =================================
    0x4dfe9_0x0: v4dfe9_0 = PHI v408(0x0), v51c(0x0), v13db(0x1)
    0x4dfea: v4dfea(0x40) = CONST 
    0x4dfed: v4dfed = MLOAD v4dfea(0x40)
    0x4dff0: MSTORE v4dfed, v4dfe9_0
    0x4dff1: v4dff1 = MLOAD v4dfea(0x40)
    0x4dff5: v4dff5 = SUB v4dfed, v4dff1
    0x4dff6: v4dff6(0x20) = CONST 
    0x4dff8: v4dff8 = ADD v4dff6(0x20), v4dff5
    0x4dffa: RETURN v4dff1, v4dff8

    Begin block 0x13ca
    prev=[0x4e2], succ=[0x9d5b6]
    =================================
    0x13cc: v13cc(0x5) = CONST 
    0x13d0: SSTORE v13cc(0x5), v401
    0x13d1: v13d1(0x6) = CONST 
    0x13d5: SSTORE v13d1(0x6), v404
    0x13d6: v13d6(0x7) = CONST 
    0x13da: SSTORE v13d6(0x7), v407
    0x13db: v13db(0x1) = CONST 
    0x13dd: v13dd(0x9d5b6) = CONST 
    0x13e0: JUMP v13dd(0x9d5b6)

    Begin block 0x9d5b6
    prev=[0x13ca], succ=[0x4e041]
    =================================
    0x9d5bc: JUMP v4ab(0x4e041)

    Begin block 0x4e01a
    prev=[0x4a5], succ=[0x4dfe9]
    =================================
    0x4e021: JUMP v3fc(0x4dfe9)

    Begin block 0x20bd84
    prev=[0x440], succ=[]
    =================================
    0x20bda4: THROW 

}

function approve(address,uint256)() public {
    Begin block 0x4640d
    prev=[], succ=[0xf71ae]
    =================================
    0x4640e: v4640e(0xf71ae) = CONST 
    0x46411: v46411(0x4) = CONST 
    0x46413: v46413 = CALLDATALOAD v46411(0x4)
    0x46414: v46414(0x24) = CONST 
    0x46416: v46416 = CALLDATALOAD v46414(0x24)
    0x46417: v46417(0x0) = CONST 
    0x4a05f: v4a05f(0xf72d0) = CONST 
    0x4a07f: v4a07f_0 = CALLPRIVATE v4a05f(0xf72d0), v46417(0x0), v46416, v46413, v4640e(0xf71ae)

    Begin block 0xf71ae
    prev=[0x4640d], succ=[]
    =================================
    0xf71af: vf71af(0x40) = CONST 
    0xf71b2: vf71b2 = MLOAD vf71af(0x40)
    0xf71b5: MSTORE vf71b2, v4a07f_0
    0xf71b6: vf71b6 = MLOAD vf71af(0x40)
    0xf71ba: vf71ba = SUB vf71b2, vf71b6
    0xf71bb: vf71bb(0x20) = CONST 
    0xf71bd: vf71bd = ADD vf71bb(0x20), vf71ba
    0xf71bf: RETURN vf71b6, vf71bd

}

function allowance(address,address)() public {
    Begin block 0x4a09f
    prev=[], succ=[0xf71df]
    =================================
    0x4a0a0: v4a0a0(0xf71df) = CONST 
    0x4a0a3: v4a0a3(0x4) = CONST 
    0x4a0a5: v4a0a5 = CALLDATALOAD v4a0a3(0x4)
    0x4a0a6: v4a0a6(0x24) = CONST 
    0x4a0a8: v4a0a8 = CALLDATALOAD v4a0a6(0x24)
    0x4a0a9: v4a0a9(0x0) = CONST 
    0x4dcf1: v4dcf1(0xf731e) = CONST 
    0x4dd11: v4dd11_0 = CALLPRIVATE v4dcf1(0xf731e), v4a0a9(0x0), v4a0a8, v4a0a5, v4a0a0(0xf71df)

    Begin block 0xf71df
    prev=[0x4a09f], succ=[]
    =================================
    0xf71e0: vf71e0(0x40) = CONST 
    0xf71e3: vf71e3 = MLOAD vf71e0(0x40)
    0xf71e6: MSTORE vf71e3, v4dd11_0
    0xf71e7: vf71e7 = MLOAD vf71e0(0x40)
    0xf71eb: vf71eb = SUB vf71e3, vf71e7
    0xf71ec: vf71ec(0x20) = CONST 
    0xf71ee: vf71ee = ADD vf71ec(0x20), vf71eb
    0xf71f0: RETURN vf71e7, vf71ee

}

function issueCoin(address,uint256,uint256)() public {
    Begin block 0x522
    prev=[], succ=[0x55c, 0x5c1]
    =================================
    0x523: v523(0x4e08e) = CONST 
    0x526: v526(0x4) = CONST 
    0x528: v528 = CALLDATALOAD v526(0x4)
    0x529: v529(0x24) = CONST 
    0x52b: v52b = CALLDATALOAD v529(0x24)
    0x52c: v52c(0x44) = CONST 
    0x52e: v52e = CALLDATALOAD v52c(0x44)
    0x52f: v52f(0x0) = CONST 
    0x532: v532 = SLOAD v52f(0x0)
    0x535: v535(0x99) = CONST 
    0x537: v537(0x2) = CONST 
    0x539: v539(0x200000000000000000000000000000000000000) = EXP v537(0x2), v535(0x99)
    0x53a: v53a(0x31bab93932b731bca7bbb732b9) = CONST 
    0x548: v548(0x63757272656e63794f776e657200000000000000000000000000000000000000) = MUL v53a(0x31bab93932b731bca7bbb732b9), v539(0x200000000000000000000000000000000000000)
    0x54a: v54a(0x1) = CONST 
    0x54c: v54c(0xa0) = CONST 
    0x54e: v54e(0x2) = CONST 
    0x550: v550(0x10000000000000000000000000000000000000000) = EXP v54e(0x2), v54c(0xa0)
    0x551: v551(0xffffffffffffffffffffffffffffffffffffffff) = SUB v550(0x10000000000000000000000000000000000000000), v54a(0x1)
    0x552: v552 = AND v551(0xffffffffffffffffffffffffffffffffffffffff), v532
    0x554: v554 = EQ v52f(0x0), v552
    0x556: v556 = ISZERO v554
    0x558: v558(0x5c1) = CONST 
    0x55b: JUMPI v558(0x5c1), v554

    Begin block 0x55c
    prev=[0x522], succ=[0x20e584, 0x20e5c4]
    =================================
    0x55d: v55d(0x40) = CONST 
    0x560: v560 = MLOAD v55d(0x40)
    0x562: v562 = SLOAD v52f(0x0)
    0x563: v563(0x1) = CONST 
    0x565: v565 = SLOAD v563(0x1)
    0x566: v566(0xe4) = CONST 
    0x568: v568(0x2) = CONST 
    0x56a: v56a(0x1000000000000000000000000000000000000000000000000000000000) = EXP v568(0x2), v566(0xe4)
    0x56b: v56b(0xa1add51) = CONST 
    0x570: v570(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v56b(0xa1add51), v56a(0x1000000000000000000000000000000000000000000000000000000000)
    0x572: MSTORE v560, v570(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x573: v573(0x4) = CONST 
    0x576: v576 = ADD v560, v573(0x4)
    0x577: MSTORE v576, v565
    0x578: v578(0x24) = CONST 
    0x57b: v57b = ADD v560, v578(0x24)
    0x57e: MSTORE v57b, v548(0x63757272656e63794f776e657200000000000000000000000000000000000000)
    0x57f: v57f = CALLER 
    0x580: v580(0x1) = CONST 
    0x582: v582(0xa0) = CONST 
    0x584: v584(0x2) = CONST 
    0x586: v586(0x10000000000000000000000000000000000000000) = EXP v584(0x2), v582(0xa0)
    0x587: v587(0xffffffffffffffffffffffffffffffffffffffff) = SUB v586(0x10000000000000000000000000000000000000000), v580(0x1)
    0x58a: v58a = AND v587(0xffffffffffffffffffffffffffffffffffffffff), v57f
    0x58b: v58b(0x44) = CONST 
    0x58e: v58e = ADD v560, v58b(0x44)
    0x58f: MSTORE v58e, v58a
    0x591: v591 = MLOAD v55d(0x40)
    0x593: v593 = AND v587(0xffffffffffffffffffffffffffffffffffffffff), v562
    0x595: v595(0xa1add510) = CONST 
    0x59b: v59b(0x64) = CONST 
    0x59f: v59f = ADD v59b(0x64), v560
    0x5a1: v5a1(0x20) = CONST 
    0x5a9: v5a9 = SUB v560, v591
    0x5aa: v5aa = ADD v5a9, v59b(0x64)
    0x5ae: v5ae(0x61da) = CONST 
    0x5b1: v5b1 = GAS 
    0x5b2: v5b2 = SUB v5b1, v5ae(0x61da)
    0x5b3: v5b3 = CALL v5b2, v593, v52f(0x0), v591, v5aa, v591, v5a1(0x20)
    0x5b4: v5b4 = ISZERO v5b3
    0x5b5: v5b5(0x2) = CONST 
    0x20e524: v20e524 = ISZERO v5b4
    0x20e544: v20e544(0x20e5c4) = CONST 
    0x20e564: JUMPI v20e544(0x20e5c4), v20e524

    Begin block 0x20e584
    prev=[0x55c], succ=[]
    =================================
    0x20e5a4: THROW 

    Begin block 0x20e5c4
    prev=[0x55c], succ=[0x5c1]
    =================================
    0x5bb: v5bb(0x40) = CONST 
    0x5bd: v5bd = MLOAD v5bb(0x40)
    0x5be: v5be = MLOAD v5bd
    0xddc6: vddc6(0x5c1) = CONST 
    0xdde6: JUMP vddc6(0x5c1)

    Begin block 0x5c1
    prev=[0x522, 0x20e5c4], succ=[0x5c7, 0xe32]
    =================================
    0x5c1_0x0: v5c1_0 = PHI v556, v5be
    0x5c2: v5c2 = ISZERO v5c1_0
    0x5c3: v5c3(0xe32) = CONST 
    0x5c6: JUMPI v5c3(0xe32), v5c2

    Begin block 0x5c7
    prev=[0x5c1], succ=[0x5d3, 0xe3b]
    =================================
    0x5c7: v5c7(0x4) = CONST 
    0x5c9: v5c9 = SLOAD v5c7(0x4)
    0x5ca: v5ca(0x0) = CONST 
    0x5cd: v5cd = GT v5c9, v5ca(0x0)
    0x5ce: v5ce = ISZERO v5cd
    0x5cf: v5cf(0xe3b) = CONST 
    0x5d2: JUMPI v5cf(0xe3b), v5ce

    Begin block 0x5d3
    prev=[0x5c7], succ=[0xbd7a1]
    =================================
    0x5d3: v5d3 = CALLER 
    0x5d4: v5d4(0x1) = CONST 
    0x5d6: v5d6(0xa0) = CONST 
    0x5d8: v5d8(0x2) = CONST 
    0x5da: v5da(0x10000000000000000000000000000000000000000) = EXP v5d8(0x2), v5d6(0xa0)
    0x5db: v5db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5da(0x10000000000000000000000000000000000000000), v5d4(0x1)
    0x5dc: v5dc = AND v5db(0xffffffffffffffffffffffffffffffffffffffff), v5d3
    0x5dd: v5dd = ORIGIN 
    0x5de: v5de(0x1) = CONST 
    0x5e0: v5e0(0xa0) = CONST 
    0x5e2: v5e2(0x2) = CONST 
    0x5e4: v5e4(0x10000000000000000000000000000000000000000) = EXP v5e2(0x2), v5e0(0xa0)
    0x5e5: v5e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e4(0x10000000000000000000000000000000000000000), v5de(0x1)
    0x5e6: v5e6 = AND v5e5(0xffffffffffffffffffffffffffffffffffffffff), v5dd
    0x5e7: v5e7(0x6) = CONST 
    0x5e9: v5e9(0x0) = CONST 
    0x5ec: v5ec = MLOAD v5e9(0x0)
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef(0x19cc) = CONST 
    0x5f7: MSTORE v5e9(0x0), v5ec
    0x5f8: v5f8(0x40) = CONST 
    0x5fa: v5fa = MLOAD v5f8(0x40)
    0x5fe: v5fe(0x40) = CONST 
    0x600: v600 = MLOAD v5fe(0x40)
    0x603: v603 = SUB v5fa, v600
    0x605: LOG4 v600, v603, v20f924(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425), v5e7(0x6), v5e6, v5dc
    0x606: v606(0x0) = CONST 
    0xe7c6: ve7c6(0xbd7a1) = CONST 
    0xe7e6: JUMP ve7c6(0xbd7a1)
    0x20f924: v20f924(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425) = CONST 

    Begin block 0xbd7a1
    prev=[0x5d3], succ=[0x4e08e]
    =================================
    0xbd7a8: JUMP v523(0x4e08e)

    Begin block 0x4e08e
    prev=[0xe32, 0x67e0b, 0xbd7a1], succ=[]
    =================================
    0x4e08e_0x0: v4e08e_0 = PHI v52f(0x0), v606(0x0), veae
    0x4e08f: v4e08f(0x40) = CONST 
    0x4e092: v4e092 = MLOAD v4e08f(0x40)
    0x4e095: MSTORE v4e092, v4e08e_0
    0x4e096: v4e096 = MLOAD v4e08f(0x40)
    0x4e09a: v4e09a = SUB v4e092, v4e096
    0x4e09b: v4e09b(0x20) = CONST 
    0x4e09d: v4e09d = ADD v4e09b(0x20), v4e09a
    0x4e09f: RETURN v4e096, v4e09d

    Begin block 0xe3b
    prev=[0x5c7], succ=[0xe43]
    =================================
    0xe3c: ve3c(0xe43) = CONST 
    0xe3f: ve3f(0x61f) = CONST 
    0xe42: ve42_0 = CALLPRIVATE ve3f(0x61f), ve3c(0xe43)

    Begin block 0xe43
    prev=[0xe3b], succ=[0x2211c4, 0x221184]
    =================================
    0xe44: ve44(0x1) = CONST 
    0xe46: ve46(0xa0) = CONST 
    0xe48: ve48(0x2) = CONST 
    0xe4a: ve4a(0x10000000000000000000000000000000000000000) = EXP ve48(0x2), ve46(0xa0)
    0xe4b: ve4b(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve4a(0x10000000000000000000000000000000000000000), ve44(0x1)
    0xe4c: ve4c = AND ve4b(0xffffffffffffffffffffffffffffffffffffffff), ve42_0
    0xe4d: ve4d(0xec2ac54e) = CONST 
    0xe54: ve54(0x0) = CONST 
    0xe56: ve56(0x0) = CONST 
    0xe58: ve58(0x40) = CONST 
    0xe5a: ve5a = MLOAD ve58(0x40)
    0xe5c: ve5c(0xe0) = CONST 
    0xe5e: ve5e(0x2) = CONST 
    0xe60: ve60(0x100000000000000000000000000000000000000000000000000000000) = EXP ve5e(0x2), ve5c(0xe0)
    0xe61: ve61(0xec2ac54e00000000000000000000000000000000000000000000000000000000) = MUL ve60(0x100000000000000000000000000000000000000000000000000000000), ve4d(0xec2ac54e)
    0xe63: MSTORE ve5a, ve61(0xec2ac54e00000000000000000000000000000000000000000000000000000000)
    0xe64: ve64(0x4) = CONST 
    0xe66: ve66 = ADD ve64(0x4), ve5a
    0xe69: ve69(0x1) = CONST 
    0xe6b: ve6b(0xa0) = CONST 
    0xe6d: ve6d(0x2) = CONST 
    0xe6f: ve6f(0x10000000000000000000000000000000000000000) = EXP ve6d(0x2), ve6b(0xa0)
    0xe70: ve70(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve6f(0x10000000000000000000000000000000000000000), ve69(0x1)
    0xe71: ve71 = AND ve70(0xffffffffffffffffffffffffffffffffffffffff), v528
    0xe73: MSTORE ve66, ve71
    0xe74: ve74(0x20) = CONST 
    0xe76: ve76 = ADD ve74(0x20), ve66
    0xe79: MSTORE ve76, v52b
    0xe7a: ve7a(0x20) = CONST 
    0xe7c: ve7c = ADD ve7a(0x20), ve76
    0xe7e: ve7e(0x1) = CONST 
    0xe80: ve80(0x0) = MUL ve7e(0x1), ve54(0x0)
    0xe82: MSTORE ve7c, ve80(0x0)
    0xe83: ve83(0x20) = CONST 
    0xe85: ve85 = ADD ve83(0x20), ve7c
    0xe88: MSTORE ve85, ve56(0x0)
    0xe89: ve89(0x20) = CONST 
    0xe8b: ve8b = ADD ve89(0x20), ve85
    0xe92: ve92(0x20) = CONST 
    0xe94: ve94(0x40) = CONST 
    0xe96: ve96 = MLOAD ve94(0x40)
    0xe99: ve99 = SUB ve8b, ve96
    0xe9b: ve9b(0x0) = CONST 
    0xe9e: ve9e(0x61da) = CONST 
    0xea1: vea1 = GAS 
    0xea2: vea2 = SUB vea1, ve9e(0x61da)
    0xea3: vea3 = CALL vea2, ve4c, ve9b(0x0), ve96, ve99, ve96, ve92(0x20)
    0xea4: vea4 = ISZERO vea3
    0xea5: vea5(0x2) = CONST 
    0x221124: v221124 = ISZERO vea4
    0x221144: v221144(0x2211c4) = CONST 
    0x221164: JUMPI v221144(0x2211c4), v221124

    Begin block 0x2211c4
    prev=[0xe43], succ=[0x67e0b]
    =================================
    0xeab: veab(0x40) = CONST 
    0xead: vead = MLOAD veab(0x40)
    0xeae: veae = MLOAD vead
    0xeaf: veaf(0x4) = CONST 
    0xeb3: SSTORE veaf(0x4), v52e
    0xeb9: veb9(0x67e0b) = CONST 
    0xebf: JUMP veb9(0x67e0b)

    Begin block 0x67e0b
    prev=[0x2211c4], succ=[0x4e08e]
    =================================
    0x67e12: JUMP v523(0x4e08e)

    Begin block 0x221184
    prev=[0xe43], succ=[]
    =================================
    0x2211a4: THROW 

    Begin block 0xe32
    prev=[0x5c1], succ=[0x4e08e]
    =================================
    0xe3a: JUMP v523(0x4e08e)

}

function balanceOf(address)() public {
    Begin block 0x613
    prev=[], succ=[0xec0]
    =================================
    0x614: v614(0x4e0bf) = CONST 
    0x617: v617(0x4) = CONST 
    0x619: v619 = CALLDATALOAD v617(0x4)
    0x61a: v61a(0x0) = CONST 
    0x61c: v61c(0xec0) = CONST 
    0xf1c6: vf1c6(0x61f) = CONST 
    0xf1e6: vf1e6_0 = CALLPRIVATE vf1c6(0x61f), v61c(0xec0)

    Begin block 0xec0
    prev=[0x613], succ=[0x221bc4, 0x221b84]
    =================================
    0xec1: vec1(0x1) = CONST 
    0xec3: vec3(0xa0) = CONST 
    0xec5: vec5(0x2) = CONST 
    0xec7: vec7(0x10000000000000000000000000000000000000000) = EXP vec5(0x2), vec3(0xa0)
    0xec8: vec8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec7(0x10000000000000000000000000000000000000000), vec1(0x1)
    0xec9: vec9 = AND vec8(0xffffffffffffffffffffffffffffffffffffffff), vf1e6_0
    0xeca: veca(0xf8b2cb4f) = CONST 
    0xed0: ved0(0x40) = CONST 
    0xed2: ved2 = MLOAD ved0(0x40)
    0xed4: ved4(0xe0) = CONST 
    0xed6: ved6(0x2) = CONST 
    0xed8: ved8(0x100000000000000000000000000000000000000000000000000000000) = EXP ved6(0x2), ved4(0xe0)
    0xed9: ved9(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000) = MUL ved8(0x100000000000000000000000000000000000000000000000000000000), veca(0xf8b2cb4f)
    0xedb: MSTORE ved2, ved9(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000)
    0xedc: vedc(0x4) = CONST 
    0xede: vede = ADD vedc(0x4), ved2
    0xee1: vee1(0x1) = CONST 
    0xee3: vee3(0xa0) = CONST 
    0xee5: vee5(0x2) = CONST 
    0xee7: vee7(0x10000000000000000000000000000000000000000) = EXP vee5(0x2), vee3(0xa0)
    0xee8: vee8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vee7(0x10000000000000000000000000000000000000000), vee1(0x1)
    0xee9: vee9 = AND vee8(0xffffffffffffffffffffffffffffffffffffffff), v619
    0xeeb: MSTORE vede, vee9
    0xeec: veec(0x20) = CONST 
    0xeee: veee = ADD veec(0x20), vede
    0xef2: vef2(0x20) = CONST 
    0xef4: vef4(0x40) = CONST 
    0xef6: vef6 = MLOAD vef4(0x40)
    0xef9: vef9 = SUB veee, vef6
    0xefb: vefb(0x0) = CONST 
    0xefe: vefe(0x61da) = CONST 
    0xf01: vf01 = GAS 
    0xf02: vf02 = SUB vf01, vefe(0x61da)
    0xf03: vf03 = CALL vf02, vec9, vefb(0x0), vef6, vef9, vef6, vef2(0x20)
    0xf04: vf04 = ISZERO vf03
    0xf05: vf05(0x2) = CONST 
    0x221b24: v221b24 = ISZERO vf04
    0x221b44: v221b44(0x221bc4) = CONST 
    0x221b64: JUMPI v221b44(0x221bc4), v221b24

    Begin block 0x221bc4
    prev=[0xec0], succ=[0x67e32]
    =================================
    0xf0b: vf0b(0x40) = CONST 
    0xf0d: vf0d = MLOAD vf0b(0x40)
    0xf0e: vf0e = MLOAD vf0d
    0xf11: vf11(0x67e32) = CONST 
    0xf16: JUMP vf11(0x67e32)

    Begin block 0x67e32
    prev=[0x221bc4], succ=[0x4e0bf]
    =================================
    0x67e36: JUMP v614(0x4e0bf)

    Begin block 0x4e0bf
    prev=[0x67e32], succ=[]
    =================================
    0x4e0c0: v4e0c0(0x40) = CONST 
    0x4e0c3: v4e0c3 = MLOAD v4e0c0(0x40)
    0x4e0c6: MSTORE v4e0c3, vf0e
    0x4e0c7: v4e0c7 = MLOAD v4e0c0(0x40)
    0x4e0cb: v4e0cb = SUB v4e0c3, v4e0c7
    0x4e0cc: v4e0cc(0x20) = CONST 
    0x4e0ce: v4e0ce = ADD v4e0cc(0x20), v4e0cb
    0x4e0d0: RETURN v4e0c7, v4e0ce

    Begin block 0x221b84
    prev=[0xec0], succ=[]
    =================================
    0x221ba4: THROW 

}

function 0x61f(v61farg0) private {
    Begin block 0x61f
    prev=[], succ=[0x13e1]
    =================================
    0x620: v620(0x0) = CONST 
    0x622: v622(0x13e1) = CONST 
    0x625: v625(0x656c636f696e4462000000000000000000000000000000000000000000000000) = CONST 
    0x646: v646(0x1e5) = CONST 
    0x649: v649_0 = CALLPRIVATE v646(0x1e5), v625(0x656c636f696e4462000000000000000000000000000000000000000000000000), v622(0x13e1)

    Begin block 0x13e1
    prev=[0x61f], succ=[]
    =================================
    0x13e5: RETURNPRIVATE v61farg0, v649_0

}

function setAmbiAddress(address,bytes32)() public {
    Begin block 0x64a
    prev=[], succ=[0x66b, 0xf39]
    =================================
    0x64b: v64b(0x4e0f0) = CONST 
    0x64e: v64e(0x4) = CONST 
    0x650: v650 = CALLDATALOAD v64e(0x4)
    0x651: v651(0x24) = CONST 
    0x653: v653 = CALLDATALOAD v651(0x24)
    0x654: v654(0x0) = CONST 
    0x657: v657 = SLOAD v654(0x0)
    0x65c: v65c(0x1) = CONST 
    0x65e: v65e(0xa0) = CONST 
    0x660: v660(0x2) = CONST 
    0x662: v662(0x10000000000000000000000000000000000000000) = EXP v660(0x2), v65e(0xa0)
    0x663: v663(0xffffffffffffffffffffffffffffffffffffffff) = SUB v662(0x10000000000000000000000000000000000000000), v65c(0x1)
    0x664: v664 = AND v663(0xffffffffffffffffffffffffffffffffffffffff), v657
    0x666: v666 = EQ v654(0x0), v664
    0x667: v667(0xf39) = CONST 
    0x66a: JUMPI v667(0xf39), v666

    Begin block 0x66b
    prev=[0x64a], succ=[0x4e121]
    =================================
    0x66b: v66b(0x4e121) = CONST 
    0x66e: JUMP v66b(0x4e121)

    Begin block 0x4e121
    prev=[0x66b], succ=[0x4e0f0]
    =================================
    0x4e128: JUMP v64b(0x4e0f0)

    Begin block 0x4e0f0
    prev=[0x4e121, 0x9d434, 0xf7282, 0xf72a9], succ=[]
    =================================
    0x4e0f0_0x0: v4e0f0_0 = PHI v654(0x0), v1000(0x0), v67e57(0x1), v82946(0x1)
    0x4e0f1: v4e0f1(0x40) = CONST 
    0x4e0f4: v4e0f4 = MLOAD v4e0f1(0x40)
    0x4e0f7: MSTORE v4e0f4, v4e0f0_0
    0x4e0f8: v4e0f8 = MLOAD v4e0f1(0x40)
    0x4e0fc: v4e0fc = SUB v4e0f4, v4e0f8
    0x4e0fd: v4e0fd(0x20) = CONST 
    0x4e0ff: v4e0ff = ADD v4e0fd(0x20), v4e0fc
    0x4e101: RETURN v4e0f8, v4e0ff

    Begin block 0xf39
    prev=[0x64a], succ=[0x222584, 0x2225c4]
    =================================
    0xf3d: vf3d = ADDRESS 
    0xf3e: vf3e(0x1) = CONST 
    0xf40: vf40(0xa0) = CONST 
    0xf42: vf42(0x2) = CONST 
    0xf44: vf44(0x10000000000000000000000000000000000000000) = EXP vf42(0x2), vf40(0xa0)
    0xf45: vf45(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf44(0x10000000000000000000000000000000000000000), vf3e(0x1)
    0xf46: vf46 = AND vf45(0xffffffffffffffffffffffffffffffffffffffff), vf3d
    0xf48: vf48(0x1) = CONST 
    0xf4a: vf4a(0xa0) = CONST 
    0xf4c: vf4c(0x2) = CONST 
    0xf4e: vf4e(0x10000000000000000000000000000000000000000) = EXP vf4c(0x2), vf4a(0xa0)
    0xf4f: vf4f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf4e(0x10000000000000000000000000000000000000000), vf48(0x1)
    0xf50: vf50 = AND vf4f(0xffffffffffffffffffffffffffffffffffffffff), v650
    0xf51: vf51(0x2ade6c36) = CONST 
    0xf57: vf57(0x40) = CONST 
    0xf59: vf59 = MLOAD vf57(0x40)
    0xf5b: vf5b(0xe0) = CONST 
    0xf5d: vf5d(0x2) = CONST 
    0xf5f: vf5f(0x100000000000000000000000000000000000000000000000000000000) = EXP vf5d(0x2), vf5b(0xe0)
    0xf60: vf60(0x2ade6c3600000000000000000000000000000000000000000000000000000000) = MUL vf5f(0x100000000000000000000000000000000000000000000000000000000), vf51(0x2ade6c36)
    0xf62: MSTORE vf59, vf60(0x2ade6c3600000000000000000000000000000000000000000000000000000000)
    0xf63: vf63(0x4) = CONST 
    0xf65: vf65 = ADD vf63(0x4), vf59
    0xf69: MSTORE vf65, v653
    0xf6a: vf6a(0x20) = CONST 
    0xf6c: vf6c = ADD vf6a(0x20), vf65
    0xf70: vf70(0x20) = CONST 
    0xf72: vf72(0x40) = CONST 
    0xf74: vf74 = MLOAD vf72(0x40)
    0xf77: vf77 = SUB vf6c, vf74
    0xf79: vf79(0x0) = CONST 
    0xf7c: vf7c(0x61da) = CONST 
    0xf7f: vf7f = GAS 
    0xf80: vf80 = SUB vf7f, vf7c(0x61da)
    0xf81: vf81 = CALL vf80, vf50, vf79(0x0), vf74, vf77, vf74, vf70(0x20)
    0xf82: vf82 = ISZERO vf81
    0xf83: vf83(0x2) = CONST 
    0x222524: v222524 = ISZERO vf82
    0x222544: v222544(0x2225c4) = CONST 
    0x222564: JUMPI v222544(0x2225c4), v222524

    Begin block 0x222584
    prev=[0xf39], succ=[]
    =================================
    0x2225a4: THROW 

    Begin block 0x2225c4
    prev=[0xf39], succ=[0xf9f, 0x67e56]
    =================================
    0xf89: vf89(0x40) = CONST 
    0xf8b: vf8b = MLOAD vf89(0x40)
    0xf8c: vf8c = MLOAD vf8b
    0xf8d: vf8d(0x1) = CONST 
    0xf8f: vf8f(0xa0) = CONST 
    0xf91: vf91(0x2) = CONST 
    0xf93: vf93(0x10000000000000000000000000000000000000000) = EXP vf91(0x2), vf8f(0xa0)
    0xf94: vf94(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf93(0x10000000000000000000000000000000000000000), vf8d(0x1)
    0xf95: vf95 = AND vf94(0xffffffffffffffffffffffffffffffffffffffff), vf8c
    0xf98: vf98 = EQ vf46, vf95
    0xf9b: vf9b(0x67e56) = CONST 
    0xf9e: JUMPI vf9b(0x67e56), vf98

    Begin block 0xf9f
    prev=[0x2225c4], succ=[0x222fc4, 0x222f84]
    =================================
    0xfa0: vfa0(0x1) = CONST 
    0xfa2: vfa2(0xa0) = CONST 
    0xfa4: vfa4(0x2) = CONST 
    0xfa6: vfa6(0x10000000000000000000000000000000000000000) = EXP vfa4(0x2), vfa2(0xa0)
    0xfa7: vfa7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa6(0x10000000000000000000000000000000000000000), vfa0(0x1)
    0xfa8: vfa8 = AND vfa7(0xffffffffffffffffffffffffffffffffffffffff), v650
    0xfa9: vfa9(0x76849376) = CONST 
    0xfaf: vfaf = ADDRESS 
    0xfb0: vfb0(0x40) = CONST 
    0xfb2: vfb2 = MLOAD vfb0(0x40)
    0xfb4: vfb4(0xe0) = CONST 
    0xfb6: vfb6(0x2) = CONST 
    0xfb8: vfb8(0x100000000000000000000000000000000000000000000000000000000) = EXP vfb6(0x2), vfb4(0xe0)
    0xfb9: vfb9(0x7684937600000000000000000000000000000000000000000000000000000000) = MUL vfb8(0x100000000000000000000000000000000000000000000000000000000), vfa9(0x76849376)
    0xfbb: MSTORE vfb2, vfb9(0x7684937600000000000000000000000000000000000000000000000000000000)
    0xfbc: vfbc(0x4) = CONST 
    0xfbe: vfbe = ADD vfbc(0x4), vfb2
    0xfc2: MSTORE vfbe, v653
    0xfc3: vfc3(0x20) = CONST 
    0xfc5: vfc5 = ADD vfc3(0x20), vfbe
    0xfc7: vfc7(0x1) = CONST 
    0xfc9: vfc9(0xa0) = CONST 
    0xfcb: vfcb(0x2) = CONST 
    0xfcd: vfcd(0x10000000000000000000000000000000000000000) = EXP vfcb(0x2), vfc9(0xa0)
    0xfce: vfce(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfcd(0x10000000000000000000000000000000000000000), vfc7(0x1)
    0xfcf: vfcf = AND vfce(0xffffffffffffffffffffffffffffffffffffffff), vfaf
    0xfd1: MSTORE vfc5, vfcf
    0xfd2: vfd2(0x20) = CONST 
    0xfd4: vfd4 = ADD vfd2(0x20), vfc5
    0xfd9: vfd9(0x20) = CONST 
    0xfdb: vfdb(0x40) = CONST 
    0xfdd: vfdd = MLOAD vfdb(0x40)
    0xfe0: vfe0 = SUB vfd4, vfdd
    0xfe2: vfe2(0x0) = CONST 
    0xfe5: vfe5(0x61da) = CONST 
    0xfe8: vfe8 = GAS 
    0xfe9: vfe9 = SUB vfe8, vfe5(0x61da)
    0xfea: vfea = CALL vfe9, vfa8, vfe2(0x0), vfdd, vfe0, vfdd, vfd9(0x20)
    0xfeb: vfeb = ISZERO vfea
    0xfec: vfec(0x2) = CONST 
    0x222f24: v222f24 = ISZERO vfeb
    0x222f44: v222f44(0x222fc4) = CONST 
    0x222f64: JUMPI v222f44(0x222fc4), v222f24

    Begin block 0x222fc4
    prev=[0xf9f], succ=[0x1000, 0x82945]
    =================================
    0xff2: vff2(0x40) = CONST 
    0xff4: vff4 = MLOAD vff2(0x40)
    0xff5: vff5 = MLOAD vff4
    0xffa: vffa = ISZERO vff5
    0xffb: vffb = ISZERO vffa
    0xffc: vffc(0x82945) = CONST 
    0xfff: JUMPI vffc(0x82945), vffb

    Begin block 0x1000
    prev=[0x222fc4], succ=[0x9d434]
    =================================
    0x1000: v1000(0x0) = CONST 
    0x1004: v1004(0x9d434) = CONST 
    0x1007: JUMP v1004(0x9d434)

    Begin block 0x9d434
    prev=[0x1000], succ=[0x4e0f0]
    =================================
    0x9d43b: JUMP v64b(0x4e0f0)

    Begin block 0x82945
    prev=[0x222fc4], succ=[0xf72a9]
    =================================
    0x82946: v82946(0x1) = CONST 
    0x8294a: SSTORE v82946(0x1), v653
    0x8294b: v8294b(0x0) = CONST 
    0x8294e: v8294e = SLOAD v8294b(0x0)
    0x8294f: v8294f(0x1) = CONST 
    0x82951: v82951(0xa0) = CONST 
    0x82953: v82953(0x2) = CONST 
    0x82955: v82955(0x10000000000000000000000000000000000000000) = EXP v82953(0x2), v82951(0xa0)
    0x82956: v82956(0xffffffffffffffffffffffffffffffffffffffff) = SUB v82955(0x10000000000000000000000000000000000000000), v8294f(0x1)
    0x82957: v82957(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v82956(0xffffffffffffffffffffffffffffffffffffffff)
    0x82958: v82958 = AND v82957(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v8294e
    0x8295a: v8295a = OR v650, v82958
    0x8295c: SSTORE v8294b(0x0), v8295a
    0x9d3f4: v9d3f4(0xf72a9) = CONST 
    0x9d414: JUMP v9d3f4(0xf72a9)

    Begin block 0xf72a9
    prev=[0x82945], succ=[0x4e0f0]
    =================================
    0xf72b0: JUMP v64b(0x4e0f0)

    Begin block 0x222f84
    prev=[0xf9f], succ=[]
    =================================
    0x222fa4: THROW 

    Begin block 0x67e56
    prev=[0x2225c4], succ=[0xf7282]
    =================================
    0x67e57: v67e57(0x1) = CONST 
    0x67e5b: SSTORE v67e57(0x1), v653
    0x67e5c: v67e5c(0x0) = CONST 
    0x67e5f: v67e5f = SLOAD v67e5c(0x0)
    0x67e60: v67e60(0x1) = CONST 
    0x67e62: v67e62(0xa0) = CONST 
    0x67e64: v67e64(0x2) = CONST 
    0x67e66: v67e66(0x10000000000000000000000000000000000000000) = EXP v67e64(0x2), v67e62(0xa0)
    0x67e67: v67e67(0xffffffffffffffffffffffffffffffffffffffff) = SUB v67e66(0x10000000000000000000000000000000000000000), v67e60(0x1)
    0x67e68: v67e68(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v67e67(0xffffffffffffffffffffffffffffffffffffffff)
    0x67e69: v67e69 = AND v67e68(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v67e5f
    0x67e6b: v67e6b = OR v650, v67e69
    0x67e6d: SSTORE v67e5c(0x0), v67e6b
    0x82905: v82905(0xf7282) = CONST 
    0x82925: JUMP v82905(0xf7282)

    Begin block 0xf7282
    prev=[0x67e56], succ=[0x4e0f0]
    =================================
    0xf7289: JUMP v64b(0x4e0f0)

}

function feePercent()() public {
    Begin block 0x66f
    prev=[], succ=[0xbd7c8]
    =================================
    0x670: v670(0x4e148) = CONST 
    0x673: v673(0x6) = CONST 
    0x675: v675 = SLOAD v673(0x6)
    0x677: JUMP vfbc6(0xbd7c8)
    0xfbc6: vfbc6(0xbd7c8) = CONST 

    Begin block 0xbd7c8
    prev=[0x66f], succ=[]
    =================================
    0xbd7c9: vbd7c9(0x40) = CONST 
    0xbd7cc: vbd7cc = MLOAD vbd7c9(0x40)
    0xbd7cf: MSTORE vbd7cc, v675
    0xbd7d0: vbd7d0 = MLOAD vbd7c9(0x40)
    0xbd7d4: vbd7d4 = SUB vbd7cc, vbd7d0
    0xbd7d5: vbd7d5(0x20) = CONST 
    0xbd7d7: vbd7d7 = ADD vbd7d5(0x20), vbd7d4
    0xbd7d9: RETURN vbd7d0, vbd7d7

}

function batchTransfer(address[],uint256[])() public {
    Begin block 0x678
    prev=[], succ=[0x726, 0x78b]
    =================================
    0x679: v679(0x40) = CONST 
    0x67c: v67c = MLOAD v679(0x40)
    0x67d: v67d(0x4) = CONST 
    0x680: v680 = CALLDATALOAD v67d(0x4)
    0x683: v683 = ADD v67d(0x4), v680
    0x684: v684 = CALLDATALOAD v683
    0x685: v685(0x20) = CONST 
    0x689: v689 = MUL v685(0x20), v684
    0x68c: v68c = ADD v67c, v689
    0x68e: v68e = ADD v685(0x20), v68c
    0x691: MSTORE v679(0x40), v68e
    0x694: MSTORE v67c, v684
    0x695: v695(0x4e179) = CONST 
    0x69b: v69b(0x24) = CONST 
    0x6a1: v6a1 = ADD v69b(0x24), v680
    0x6a8: v6a8 = ADD v67c, v685(0x20)
    0x6af: CALLDATACOPY v6a8, v6a1, v689
    0x6b2: v6b2(0x40) = CONST 
    0x6b5: v6b5 = MLOAD v6b2(0x40)
    0x6b7: v6b7 = CALLDATALOAD v69b(0x24)
    0x6ba: v6ba = ADD v67d(0x4), v6b7
    0x6bb: v6bb = CALLDATALOAD v6ba
    0x6bc: v6bc(0x20) = CONST 
    0x6c0: v6c0 = MUL v6bc(0x20), v6bb
    0x6c3: v6c3 = ADD v6b5, v6c0
    0x6c5: v6c5 = ADD v6bc(0x20), v6c3
    0x6c8: MSTORE v6b2(0x40), v6c5
    0x6cb: MSTORE v6b5, v6bb
    0x6cf: v6cf(0x44) = CONST 
    0x6d8: v6d8 = ADD v69b(0x24), v6b7
    0x6e1: v6e1 = ADD v6b5, v6bc(0x20)
    0x6e8: CALLDATACOPY v6e1, v6d8, v6c0
    0x6f3: v6f3(0x0) = CONST 
    0x6f6: v6f6 = SLOAD v6f3(0x0)
    0x6ff: v6ff(0x99) = CONST 
    0x701: v701(0x2) = CONST 
    0x703: v703(0x200000000000000000000000000000000000000) = EXP v701(0x2), v6ff(0x99)
    0x704: v704(0x31bab93932b731bca7bbb732b9) = CONST 
    0x712: v712(0x63757272656e63794f776e657200000000000000000000000000000000000000) = MUL v704(0x31bab93932b731bca7bbb732b9), v703(0x200000000000000000000000000000000000000)
    0x714: v714(0x1) = CONST 
    0x716: v716(0xa0) = CONST 
    0x718: v718(0x2) = CONST 
    0x71a: v71a(0x10000000000000000000000000000000000000000) = EXP v718(0x2), v716(0xa0)
    0x71b: v71b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71a(0x10000000000000000000000000000000000000000), v714(0x1)
    0x71c: v71c = AND v71b(0xffffffffffffffffffffffffffffffffffffffff), v6f6
    0x71e: v71e = EQ v6f3(0x0), v71c
    0x720: v720 = ISZERO v71e
    0x722: v722(0x78b) = CONST 
    0x725: JUMPI v722(0x78b), v71e

    Begin block 0x726
    prev=[0x678], succ=[0x212bc4, 0x212b84]
    =================================
    0x727: v727(0x40) = CONST 
    0x72a: v72a = MLOAD v727(0x40)
    0x72c: v72c = SLOAD v6f3(0x0)
    0x72d: v72d(0x1) = CONST 
    0x72f: v72f = SLOAD v72d(0x1)
    0x730: v730(0xe4) = CONST 
    0x732: v732(0x2) = CONST 
    0x734: v734(0x1000000000000000000000000000000000000000000000000000000000) = EXP v732(0x2), v730(0xe4)
    0x735: v735(0xa1add51) = CONST 
    0x73a: v73a(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v735(0xa1add51), v734(0x1000000000000000000000000000000000000000000000000000000000)
    0x73c: MSTORE v72a, v73a(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x73d: v73d(0x4) = CONST 
    0x740: v740 = ADD v72a, v73d(0x4)
    0x741: MSTORE v740, v72f
    0x742: v742(0x24) = CONST 
    0x745: v745 = ADD v72a, v742(0x24)
    0x748: MSTORE v745, v712(0x63757272656e63794f776e657200000000000000000000000000000000000000)
    0x749: v749 = CALLER 
    0x74a: v74a(0x1) = CONST 
    0x74c: v74c(0xa0) = CONST 
    0x74e: v74e(0x2) = CONST 
    0x750: v750(0x10000000000000000000000000000000000000000) = EXP v74e(0x2), v74c(0xa0)
    0x751: v751(0xffffffffffffffffffffffffffffffffffffffff) = SUB v750(0x10000000000000000000000000000000000000000), v74a(0x1)
    0x754: v754 = AND v751(0xffffffffffffffffffffffffffffffffffffffff), v749
    0x755: v755(0x44) = CONST 
    0x758: v758 = ADD v72a, v755(0x44)
    0x759: MSTORE v758, v754
    0x75b: v75b = MLOAD v727(0x40)
    0x75d: v75d = AND v751(0xffffffffffffffffffffffffffffffffffffffff), v72c
    0x75f: v75f(0xa1add510) = CONST 
    0x765: v765(0x64) = CONST 
    0x769: v769 = ADD v765(0x64), v72a
    0x76b: v76b(0x20) = CONST 
    0x773: v773 = SUB v72a, v75b
    0x774: v774 = ADD v773, v765(0x64)
    0x778: v778(0x61da) = CONST 
    0x77b: v77b = GAS 
    0x77c: v77c = SUB v77b, v778(0x61da)
    0x77d: v77d = CALL v77c, v75d, v6f3(0x0), v75b, v774, v75b, v76b(0x20)
    0x77e: v77e = ISZERO v77d
    0x77f: v77f(0x2) = CONST 
    0x212b24: v212b24 = ISZERO v77e
    0x212b44: v212b44(0x212bc4) = CONST 
    0x212b64: JUMPI v212b44(0x212bc4), v212b24

    Begin block 0x212bc4
    prev=[0x726], succ=[0x78b]
    =================================
    0x785: v785(0x40) = CONST 
    0x787: v787 = MLOAD v785(0x40)
    0x788: v788 = MLOAD v787
    0x105c6: v105c6(0x78b) = CONST 
    0x105e6: JUMP v105c6(0x78b)

    Begin block 0x78b
    prev=[0x678, 0x212bc4], succ=[0x791, 0x1008]
    =================================
    0x78b_0x0: v78b_0 = PHI v720, v788
    0x78c: v78c = ISZERO v78b_0
    0x78d: v78d(0x1008) = CONST 
    0x790: JUMPI v78d(0x1008), v78c

    Begin block 0x791
    prev=[0x78b], succ=[0x79a, 0x1014]
    =================================
    0x792: v792 = MLOAD v6b5
    0x794: v794 = MLOAD v67c
    0x795: v795 = EQ v794, v792
    0x796: v796(0x1014) = CONST 
    0x799: JUMPI v796(0x1014), v795

    Begin block 0x79a
    prev=[0x791], succ=[0x4e1aa]
    =================================
    0x79a: v79a = CALLER 
    0x79b: v79b(0x1) = CONST 
    0x79d: v79d(0xa0) = CONST 
    0x79f: v79f(0x2) = CONST 
    0x7a1: v7a1(0x10000000000000000000000000000000000000000) = EXP v79f(0x2), v79d(0xa0)
    0x7a2: v7a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a1(0x10000000000000000000000000000000000000000), v79b(0x1)
    0x7a3: v7a3 = AND v7a2(0xffffffffffffffffffffffffffffffffffffffff), v79a
    0x7a4: v7a4 = ORIGIN 
    0x7a5: v7a5(0x1) = CONST 
    0x7a7: v7a7(0xa0) = CONST 
    0x7a9: v7a9(0x2) = CONST 
    0x7ab: v7ab(0x10000000000000000000000000000000000000000) = EXP v7a9(0x2), v7a7(0xa0)
    0x7ac: v7ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ab(0x10000000000000000000000000000000000000000), v7a5(0x1)
    0x7ad: v7ad = AND v7ac(0xffffffffffffffffffffffffffffffffffffffff), v7a4
    0x7ae: v7ae(0x7) = CONST 
    0x7b0: v7b0(0x0) = CONST 
    0x7b3: v7b3 = MLOAD v7b0(0x0)
    0x7b4: v7b4(0x20) = CONST 
    0x7b6: v7b6(0x19cc) = CONST 
    0x7be: MSTORE v7b0(0x0), v7b3
    0x7bf: v7bf(0x40) = CONST 
    0x7c1: v7c1 = MLOAD v7bf(0x40)
    0x7c5: v7c5(0x40) = CONST 
    0x7c7: v7c7 = MLOAD v7c5(0x40)
    0x7ca: v7ca = SUB v7c1, v7c7
    0x7cc: LOG4 v7c7, v7ca, v213f24(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425), v7ae(0x7), v7ad, v7a3
    0x7cd: v7cd(0x0) = CONST 
    0x7d2: v7d2(0x4e1aa) = CONST 
    0x7d5: JUMP v7d2(0x4e1aa)
    0x213f24: v213f24(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425) = CONST 

    Begin block 0x4e1aa
    prev=[0x79a], succ=[0x4e179]
    =================================
    0x4e1b3: JUMP v695(0x4e179)

    Begin block 0x4e179
    prev=[0x4e1aa, 0x9d45b, 0x9d484, 0xd7187], succ=[]
    =================================
    0x4e179_0x0: v4e179_0 = PHI v6f3(0x0), v7cd(0x0), v10ea(0x0), v1286(0x1)
    0x4e17a: v4e17a(0x40) = CONST 
    0x4e17d: v4e17d = MLOAD v4e17a(0x40)
    0x4e180: MSTORE v4e17d, v4e179_0
    0x4e181: v4e181 = MLOAD v4e17a(0x40)
    0x4e185: v4e185 = SUB v4e17d, v4e181
    0x4e186: v4e186(0x20) = CONST 
    0x4e188: v4e188 = ADD v4e186(0x20), v4e185
    0x4e18a: RETURN v4e181, v4e188

    Begin block 0x1014
    prev=[0x791], succ=[0x101d]
    =================================
    0x1015: v1015(0x0) = CONST 
    0x1019: v1019(0x0) = CONST 
    0x1cdc6: v1cdc6(0x101d) = CONST 
    0x1cde6: JUMP v1cdc6(0x101d)

    Begin block 0x101d
    prev=[0x1014, 0x2239c4], succ=[0x102a, 0x1051]
    =================================
    0x101d_0x3: v101d_3 = PHI v1019(0x0), v104b
    0x101f: v101f = MLOAD v6b5
    0x1021: v1021(0xff) = CONST 
    0x1023: v1023 = AND v1021(0xff), v101d_3
    0x1024: v1024 = LT v1023, v101f
    0x1025: v1025 = ISZERO v1024
    0x1026: v1026(0x1051) = CONST 
    0x1029: JUMPI v1026(0x1051), v1025

    Begin block 0x102a
    prev=[0x101d], succ=[0x223984, 0x2239c4]
    =================================
    0x102a_0x3: v102a_3 = PHI v1019(0x0), v104b
    0x102c: v102c(0xff) = CONST 
    0x102e: v102e = AND v102c(0xff), v102a_3
    0x1030: v1030 = MLOAD v6b5
    0x1032: v1032 = LT v102e, v1030
    0x1033: v1033 = ISZERO v1032
    0x1034: v1034(0x2) = CONST 
    0x223924: v223924 = ISZERO v1033
    0x223944: v223944(0x2239c4) = CONST 
    0x223964: JUMPI v223944(0x2239c4), v223924

    Begin block 0x223984
    prev=[0x102a], succ=[]
    =================================
    0x2239a4: THROW 

    Begin block 0x2239c4
    prev=[0x102a], succ=[0x101d]
    =================================
    0x1038: v1038(0x20) = CONST 
    0x103c: v103c = MUL v1038(0x20), v102e
    0x103f: v103f = ADD v6b5, v103c
    0x1040: v1040 = ADD v103f, v1038(0x20)
    0x1041: v1041 = MLOAD v1040
    0x1044: v1044 = ADD v2239c4_6, v1041
    0x1046: v1046(0x1) = CONST 
    0x104b: v104b = ADD v1046(0x1), v2239c4_5
    0x104d: v104d(0x101d) = CONST 
    0x1050: JUMP v104d(0x101d)
    0x2239c4_0x5: v2239c4_5 = PHI v1019(0x0), v104b
    0x2239c4_0x6: v2239c4_6 = PHI v1015(0x0), v1044

    Begin block 0x1051
    prev=[0x101d], succ=[0x1059]
    =================================
    0x1052: v1052(0x1059) = CONST 
    0x1055: v1055(0x61f) = CONST 
    0x1058: v1058_0 = CALLPRIVATE v1055(0x61f), v1052(0x1059)

    Begin block 0x1059
    prev=[0x1051], succ=[0x224384, 0x2243c4]
    =================================
    0x105e: v105e(0x1) = CONST 
    0x1060: v1060(0xa0) = CONST 
    0x1062: v1062(0x2) = CONST 
    0x1064: v1064(0x10000000000000000000000000000000000000000) = EXP v1062(0x2), v1060(0xa0)
    0x1065: v1065(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1064(0x10000000000000000000000000000000000000000), v105e(0x1)
    0x1066: v1066 = AND v1065(0xffffffffffffffffffffffffffffffffffffffff), v1058_0
    0x1067: v1067(0xf8b2cb4f) = CONST 
    0x106c: v106c = CALLER 
    0x106d: v106d(0x40) = CONST 
    0x106f: v106f = MLOAD v106d(0x40)
    0x1071: v1071(0xe0) = CONST 
    0x1073: v1073(0x2) = CONST 
    0x1075: v1075(0x100000000000000000000000000000000000000000000000000000000) = EXP v1073(0x2), v1071(0xe0)
    0x1076: v1076(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000) = MUL v1075(0x100000000000000000000000000000000000000000000000000000000), v1067(0xf8b2cb4f)
    0x1078: MSTORE v106f, v1076(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000)
    0x1079: v1079(0x4) = CONST 
    0x107b: v107b = ADD v1079(0x4), v106f
    0x107e: v107e(0x1) = CONST 
    0x1080: v1080(0xa0) = CONST 
    0x1082: v1082(0x2) = CONST 
    0x1084: v1084(0x10000000000000000000000000000000000000000) = EXP v1082(0x2), v1080(0xa0)
    0x1085: v1085(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1084(0x10000000000000000000000000000000000000000), v107e(0x1)
    0x1086: v1086 = AND v1085(0xffffffffffffffffffffffffffffffffffffffff), v106c
    0x1088: MSTORE v107b, v1086
    0x1089: v1089(0x20) = CONST 
    0x108b: v108b = ADD v1089(0x20), v107b
    0x108f: v108f(0x20) = CONST 
    0x1091: v1091(0x40) = CONST 
    0x1093: v1093 = MLOAD v1091(0x40)
    0x1096: v1096 = SUB v108b, v1093
    0x1098: v1098(0x0) = CONST 
    0x109b: v109b(0x61da) = CONST 
    0x109e: v109e = GAS 
    0x109f: v109f = SUB v109e, v109b(0x61da)
    0x10a0: v10a0 = CALL v109f, v1066, v1098(0x0), v1093, v1096, v1093, v108f(0x20)
    0x10a1: v10a1 = ISZERO v10a0
    0x10a2: v10a2(0x2) = CONST 
    0x224324: v224324 = ISZERO v10a1
    0x224344: v224344(0x2243c4) = CONST 
    0x224364: JUMPI v224344(0x2243c4), v224324

    Begin block 0x224384
    prev=[0x1059], succ=[]
    =================================
    0x2243a4: THROW 

    Begin block 0x2243c4
    prev=[0x1059], succ=[0x10b7, 0x10f3]
    =================================
    0x10a8: v10a8(0x40) = CONST 
    0x10aa: v10aa = MLOAD v10a8(0x40)
    0x10ab: v10ab = MLOAD v10aa
    0x10af: v10af = LT v10ab, v2243c4_3
    0x10b0: v10b0 = ISZERO v10af
    0x10b3: v10b3(0x10f3) = CONST 
    0x10b6: JUMPI v10b3(0x10f3), v10b0
    0x2243c4_0x3: v2243c4_3 = PHI v1015(0x0), v1044

    Begin block 0x10b7
    prev=[0x2243c4], succ=[0x9d45b]
    =================================
    0x10b7: v10b7 = CALLER 
    0x10b8: v10b8(0x1) = CONST 
    0x10ba: v10ba(0xa0) = CONST 
    0x10bc: v10bc(0x2) = CONST 
    0x10be: v10be(0x10000000000000000000000000000000000000000) = EXP v10bc(0x2), v10ba(0xa0)
    0x10bf: v10bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10be(0x10000000000000000000000000000000000000000), v10b8(0x1)
    0x10c0: v10c0 = AND v10bf(0xffffffffffffffffffffffffffffffffffffffff), v10b7
    0x10c1: v10c1 = ORIGIN 
    0x10c2: v10c2(0x1) = CONST 
    0x10c4: v10c4(0xa0) = CONST 
    0x10c6: v10c6(0x2) = CONST 
    0x10c8: v10c8(0x10000000000000000000000000000000000000000) = EXP v10c6(0x2), v10c4(0xa0)
    0x10c9: v10c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10c8(0x10000000000000000000000000000000000000000), v10c2(0x1)
    0x10ca: v10ca = AND v10c9(0xffffffffffffffffffffffffffffffffffffffff), v10c1
    0x10cb: v10cb(0x8) = CONST 
    0x10cd: v10cd(0x0) = CONST 
    0x10d0: v10d0 = MLOAD v10cd(0x0)
    0x10d1: v10d1(0x20) = CONST 
    0x10d3: v10d3(0x19cc) = CONST 
    0x10db: MSTORE v10cd(0x0), v10d0
    0x10dc: v10dc(0x40) = CONST 
    0x10de: v10de = MLOAD v10dc(0x40)
    0x10e2: v10e2(0x40) = CONST 
    0x10e4: v10e4 = MLOAD v10e2(0x40)
    0x10e7: v10e7 = SUB v10de, v10e4
    0x10e9: LOG4 v10e4, v10e7, v225724(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425), v10cb(0x8), v10ca, v10c0
    0x10ea: v10ea(0x0) = CONST 
    0x10ef: v10ef(0x9d45b) = CONST 
    0x10f2: JUMP v10ef(0x9d45b)
    0x225724: v225724(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425) = CONST 

    Begin block 0x9d45b
    prev=[0x10b7], succ=[0x4e179]
    =================================
    0x9d464: JUMP v695(0x4e179)

    Begin block 0x10f3
    prev=[0x2243c4], succ=[0x226184, 0x2261c4]
    =================================
    0x10f3_0x4: v10f3_4 = PHI v1015(0x0), v1044
    0x10f5: v10f5(0x1) = CONST 
    0x10f7: v10f7(0xa0) = CONST 
    0x10f9: v10f9(0x2) = CONST 
    0x10fb: v10fb(0x10000000000000000000000000000000000000000) = EXP v10f9(0x2), v10f7(0xa0)
    0x10fc: v10fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10fb(0x10000000000000000000000000000000000000000), v10f5(0x1)
    0x10fd: v10fd = AND v10fc(0xffffffffffffffffffffffffffffffffffffffff), v1058_0
    0x10fe: v10fe(0x7bc6fad) = CONST 
    0x1103: v1103 = CALLER 
    0x1105: v1105(0x0) = CONST 
    0x1107: v1107(0x0) = CONST 
    0x1109: v1109(0x40) = CONST 
    0x110b: v110b = MLOAD v1109(0x40)
    0x110d: v110d(0xe0) = CONST 
    0x110f: v110f(0x2) = CONST 
    0x1111: v1111(0x100000000000000000000000000000000000000000000000000000000) = EXP v110f(0x2), v110d(0xe0)
    0x1112: v1112(0x7bc6fad00000000000000000000000000000000000000000000000000000000) = MUL v1111(0x100000000000000000000000000000000000000000000000000000000), v10fe(0x7bc6fad)
    0x1114: MSTORE v110b, v1112(0x7bc6fad00000000000000000000000000000000000000000000000000000000)
    0x1115: v1115(0x4) = CONST 
    0x1117: v1117 = ADD v1115(0x4), v110b
    0x111a: v111a(0x1) = CONST 
    0x111c: v111c(0xa0) = CONST 
    0x111e: v111e(0x2) = CONST 
    0x1120: v1120(0x10000000000000000000000000000000000000000) = EXP v111e(0x2), v111c(0xa0)
    0x1121: v1121(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1120(0x10000000000000000000000000000000000000000), v111a(0x1)
    0x1122: v1122 = AND v1121(0xffffffffffffffffffffffffffffffffffffffff), v1103
    0x1124: MSTORE v1117, v1122
    0x1125: v1125(0x20) = CONST 
    0x1127: v1127 = ADD v1125(0x20), v1117
    0x112a: MSTORE v1127, v10f3_4
    0x112b: v112b(0x20) = CONST 
    0x112d: v112d = ADD v112b(0x20), v1127
    0x112f: v112f(0x1) = CONST 
    0x1131: v1131(0x0) = MUL v112f(0x1), v1105(0x0)
    0x1133: MSTORE v112d, v1131(0x0)
    0x1134: v1134(0x20) = CONST 
    0x1136: v1136 = ADD v1134(0x20), v112d
    0x1139: MSTORE v1136, v1107(0x0)
    0x113a: v113a(0x20) = CONST 
    0x113c: v113c = ADD v113a(0x20), v1136
    0x1143: v1143(0x20) = CONST 
    0x1145: v1145(0x40) = CONST 
    0x1147: v1147 = MLOAD v1145(0x40)
    0x114a: v114a = SUB v113c, v1147
    0x114c: v114c(0x0) = CONST 
    0x114f: v114f(0x61da) = CONST 
    0x1152: v1152 = GAS 
    0x1153: v1153 = SUB v1152, v114f(0x61da)
    0x1154: v1154 = CALL v1153, v10fd, v114c(0x0), v1147, v114a, v1147, v1143(0x20)
    0x1155: v1155 = ISZERO v1154
    0x1156: v1156(0x2) = CONST 
    0x226124: v226124 = ISZERO v1155
    0x226144: v226144(0x2261c4) = CONST 
    0x226164: JUMPI v226144(0x2261c4), v226124

    Begin block 0x226184
    prev=[0x10f3], succ=[]
    =================================
    0x2261a4: THROW 

    Begin block 0x2261c4
    prev=[0x10f3], succ=[0x1161]
    =================================
    0x115b: v115b(0x0) = CONST 
    0x1d7c6: v1d7c6(0x1161) = CONST 
    0x1d7e6: JUMP v1d7c6(0x1161)

    Begin block 0x1161
    prev=[0x2261c4, 0x2293c4], succ=[0x116e, 0x1285]
    =================================
    0x1161_0x1: v1161_1 = PHI v115b(0x0), v127f
    0x1163: v1163 = MLOAD v67c
    0x1165: v1165(0xff) = CONST 
    0x1167: v1167 = AND v1165(0xff), v1161_1
    0x1168: v1168 = LT v1167, v1163
    0x1169: v1169 = ISZERO v1168
    0x116a: v116a(0x1285) = CONST 
    0x116d: JUMPI v116a(0x1285), v1169

    Begin block 0x116e
    prev=[0x1161], succ=[0x226bc4, 0x226b84]
    =================================
    0x116e_0x1: v116e_1 = PHI v115b(0x0), v127f
    0x116f: v116f(0x1) = CONST 
    0x1171: v1171(0xa0) = CONST 
    0x1173: v1173(0x2) = CONST 
    0x1175: v1175(0x10000000000000000000000000000000000000000) = EXP v1173(0x2), v1171(0xa0)
    0x1176: v1176(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1175(0x10000000000000000000000000000000000000000), v116f(0x1)
    0x1177: v1177 = AND v1176(0xffffffffffffffffffffffffffffffffffffffff), v1058_0
    0x1178: v1178(0xec2ac54e) = CONST 
    0x117f: v117f(0xff) = CONST 
    0x1181: v1181 = AND v117f(0xff), v116e_1
    0x1183: v1183 = MLOAD v67c
    0x1185: v1185 = LT v1181, v1183
    0x1186: v1186 = ISZERO v1185
    0x1187: v1187(0x2) = CONST 
    0x226b24: v226b24 = ISZERO v1186
    0x226b44: v226b44(0x226bc4) = CONST 
    0x226b64: JUMPI v226b44(0x226bc4), v226b24

    Begin block 0x226bc4
    prev=[0x116e], succ=[0x227584, 0x2275c4]
    =================================
    0x118c: v118c(0x20) = CONST 
    0x118e: v118e = ADD v118c(0x20), v67c
    0x1190: v1190(0x20) = CONST 
    0x1192: v1192 = MUL v1190(0x20), v1181
    0x1193: v1193 = ADD v1192, v118e
    0x1194: v1194 = MLOAD v1193
    0x1197: v1197(0xff) = CONST 
    0x1199: v1199 = AND v1197(0xff), v226bc4_5
    0x119b: v119b = MLOAD v6b5
    0x119d: v119d = LT v1199, v119b
    0x119e: v119e = ISZERO v119d
    0x119f: v119f(0x2) = CONST 
    0x226bc4_0x5: v226bc4_5 = PHI v115b(0x0), v127f
    0x227524: v227524 = ISZERO v119e
    0x227544: v227544(0x2275c4) = CONST 
    0x227564: JUMPI v227544(0x2275c4), v227524

    Begin block 0x227584
    prev=[0x226bc4], succ=[]
    =================================
    0x2275a4: THROW 

    Begin block 0x2275c4
    prev=[0x226bc4], succ=[0x227f84, 0x227fc4]
    =================================
    0x11a4: v11a4(0x20) = CONST 
    0x11a6: v11a6 = ADD v11a4(0x20), v6b5
    0x11a8: v11a8(0x20) = CONST 
    0x11aa: v11aa = MUL v11a8(0x20), v1199
    0x11ab: v11ab = ADD v11aa, v11a6
    0x11ac: v11ac = MLOAD v11ab
    0x11ad: v11ad(0x0) = CONST 
    0x11af: v11af(0x0) = CONST 
    0x11b1: v11b1(0x40) = CONST 
    0x11b3: v11b3 = MLOAD v11b1(0x40)
    0x11b5: v11b5(0xe0) = CONST 
    0x11b7: v11b7(0x2) = CONST 
    0x11b9: v11b9(0x100000000000000000000000000000000000000000000000000000000) = EXP v11b7(0x2), v11b5(0xe0)
    0x11ba: v11ba = MUL v11b9(0x100000000000000000000000000000000000000000000000000000000), v1178(0xec2ac54e)
    0x11bc: MSTORE v11b3, v11ba
    0x11bd: v11bd(0x4) = CONST 
    0x11bf: v11bf = ADD v11bd(0x4), v11b3
    0x11c2: v11c2(0x1) = CONST 
    0x11c4: v11c4(0xa0) = CONST 
    0x11c6: v11c6(0x2) = CONST 
    0x11c8: v11c8(0x10000000000000000000000000000000000000000) = EXP v11c6(0x2), v11c4(0xa0)
    0x11c9: v11c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11c8(0x10000000000000000000000000000000000000000), v11c2(0x1)
    0x11ca: v11ca = AND v11c9(0xffffffffffffffffffffffffffffffffffffffff), v1194
    0x11cc: MSTORE v11bf, v11ca
    0x11cd: v11cd(0x20) = CONST 
    0x11cf: v11cf = ADD v11cd(0x20), v11bf
    0x11d2: MSTORE v11cf, v11ac
    0x11d3: v11d3(0x20) = CONST 
    0x11d5: v11d5 = ADD v11d3(0x20), v11cf
    0x11d7: v11d7(0x1) = CONST 
    0x11d9: v11d9(0x0) = MUL v11d7(0x1), v11ad(0x0)
    0x11db: MSTORE v11d5, v11d9(0x0)
    0x11dc: v11dc(0x20) = CONST 
    0x11de: v11de = ADD v11dc(0x20), v11d5
    0x11e1: MSTORE v11de, v11af(0x0)
    0x11e2: v11e2(0x20) = CONST 
    0x11e4: v11e4 = ADD v11e2(0x20), v11de
    0x11eb: v11eb(0x20) = CONST 
    0x11ed: v11ed(0x40) = CONST 
    0x11ef: v11ef = MLOAD v11ed(0x40)
    0x11f2: v11f2 = SUB v11e4, v11ef
    0x11f4: v11f4(0x0) = CONST 
    0x11f7: v11f7(0x61da) = CONST 
    0x11fa: v11fa = GAS 
    0x11fb: v11fb = SUB v11fa, v11f7(0x61da)
    0x11fc: v11fc = CALL v11fb, v1177, v11f4(0x0), v11ef, v11f2, v11ef, v11eb(0x20)
    0x11fd: v11fd = ISZERO v11fc
    0x11fe: v11fe(0x2) = CONST 
    0x227f24: v227f24 = ISZERO v11fd
    0x227f44: v227f44(0x227fc4) = CONST 
    0x227f64: JUMPI v227f44(0x227fc4), v227f24

    Begin block 0x227f84
    prev=[0x2275c4], succ=[]
    =================================
    0x227fa4: THROW 

    Begin block 0x227fc4
    prev=[0x2275c4], succ=[0x228984, 0x2289c4]
    =================================
    0x1205: v1205 = MLOAD v67c
    0x1209: v1209(0xff) = CONST 
    0x120c: v120c = AND v227fc4_4, v1209(0xff)
    0x120f: v120f = LT v120c, v1205
    0x1210: v1210 = ISZERO v120f
    0x1211: v1211(0x2) = CONST 
    0x227fc4_0x4: v227fc4_4 = PHI v115b(0x0), v127f
    0x228924: v228924 = ISZERO v1210
    0x228944: v228944(0x2289c4) = CONST 
    0x228964: JUMPI v228944(0x2289c4), v228924

    Begin block 0x228984
    prev=[0x227fc4], succ=[]
    =================================
    0x2289a4: THROW 

    Begin block 0x2289c4
    prev=[0x227fc4], succ=[0x229384, 0x2293c4]
    =================================
    0x1216: v1216(0x20) = CONST 
    0x1218: v1218 = ADD v1216(0x20), v67c
    0x121a: v121a(0x20) = CONST 
    0x121c: v121c = MUL v121a(0x20), v120c
    0x121d: v121d = ADD v121c, v1218
    0x121e: v121e = MLOAD v121d
    0x121f: v121f(0x1) = CONST 
    0x1221: v1221(0xa0) = CONST 
    0x1223: v1223(0x2) = CONST 
    0x1225: v1225(0x10000000000000000000000000000000000000000) = EXP v1223(0x2), v1221(0xa0)
    0x1226: v1226(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1225(0x10000000000000000000000000000000000000000), v121f(0x1)
    0x1227: v1227 = AND v1226(0xffffffffffffffffffffffffffffffffffffffff), v121e
    0x1228: v1228 = CALLER 
    0x1229: v1229(0x1) = CONST 
    0x122b: v122b(0xa0) = CONST 
    0x122d: v122d(0x2) = CONST 
    0x122f: v122f(0x10000000000000000000000000000000000000000) = EXP v122d(0x2), v122b(0xa0)
    0x1230: v1230(0xffffffffffffffffffffffffffffffffffffffff) = SUB v122f(0x10000000000000000000000000000000000000000), v1229(0x1)
    0x1231: v1231 = AND v1230(0xffffffffffffffffffffffffffffffffffffffff), v1228
    0x1232: v1232(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1255: v1255(0xff) = CONST 
    0x1257: v1257 = AND v1255(0xff), v2289c4_3
    0x1259: v1259 = MLOAD v6b5
    0x125b: v125b = LT v1257, v1259
    0x125c: v125c = ISZERO v125b
    0x125d: v125d(0x2) = CONST 
    0x2289c4_0x3: v2289c4_3 = PHI v115b(0x0), v127f
    0x229324: v229324 = ISZERO v125c
    0x229344: v229344(0x2293c4) = CONST 
    0x229364: JUMPI v229344(0x2293c4), v229324

    Begin block 0x229384
    prev=[0x2289c4], succ=[]
    =================================
    0x2293a4: THROW 

    Begin block 0x2293c4
    prev=[0x2289c4], succ=[0x1161]
    =================================
    0x1261: v1261(0x40) = CONST 
    0x1264: v1264 = MLOAD v1261(0x40)
    0x1265: v1265(0x20) = CONST 
    0x1269: v1269 = MUL v1265(0x20), v1257
    0x126c: v126c = ADD v6b5, v1269
    0x126e: v126e = ADD v1265(0x20), v126c
    0x126f: v126f = MLOAD v126e
    0x1271: MSTORE v1264, v126f
    0x1272: v1272 = MLOAD v1261(0x40)
    0x1276: v1276 = SUB v1264, v1272
    0x1277: v1277 = ADD v1276, v1265(0x20)
    0x1279: LOG3 v1272, v1277, v1232(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1231, v1227
    0x127a: v127a(0x1) = CONST 
    0x127f: v127f = ADD v127a(0x1), v2293c4_6
    0x1281: v1281(0x1161) = CONST 
    0x1284: JUMP v1281(0x1161)
    0x2293c4_0x6: v2293c4_6 = PHI v115b(0x0), v127f

    Begin block 0x226b84
    prev=[0x116e], succ=[]
    =================================
    0x226ba4: THROW 

    Begin block 0x1285
    prev=[0x1161], succ=[0x9d484]
    =================================
    0x1286: v1286(0x1) = CONST 
    0x128b: v128b(0x9d484) = CONST 
    0x128e: JUMP v128b(0x9d484)

    Begin block 0x9d484
    prev=[0x1285], succ=[0x4e179]
    =================================
    0x9d48d: JUMP v695(0x4e179)

    Begin block 0x1008
    prev=[0x78b], succ=[0xd7187]
    =================================
    0x1c3c6: v1c3c6(0xd7187) = CONST 
    0x1c3e6: JUMP v1c3c6(0xd7187)

    Begin block 0xd7187
    prev=[0x1008], succ=[0x4e179]
    =================================
    0xd7190: JUMP v695(0x4e179)

    Begin block 0x212b84
    prev=[0x726], succ=[]
    =================================
    0x212ba4: THROW 

}

function setOperationsCallGas(uint256)() public {
    Begin block 0x7d6
    prev=[], succ=[0x808, 0x86d]
    =================================
    0x7d7: v7d7(0x4e1d3) = CONST 
    0x7da: v7da(0x4) = CONST 
    0x7dc: v7dc = CALLDATALOAD v7da(0x4)
    0x7dd: v7dd(0x0) = CONST 
    0x7e0: v7e0 = SLOAD v7dd(0x0)
    0x7e1: v7e1(0x99) = CONST 
    0x7e3: v7e3(0x2) = CONST 
    0x7e5: v7e5(0x200000000000000000000000000000000000000) = EXP v7e3(0x2), v7e1(0x99)
    0x7e6: v7e6(0x31bab93932b731bca7bbb732b9) = CONST 
    0x7f4: v7f4(0x63757272656e63794f776e657200000000000000000000000000000000000000) = MUL v7e6(0x31bab93932b731bca7bbb732b9), v7e5(0x200000000000000000000000000000000000000)
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8(0xa0) = CONST 
    0x7fa: v7fa(0x2) = CONST 
    0x7fc: v7fc(0x10000000000000000000000000000000000000000) = EXP v7fa(0x2), v7f8(0xa0)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fc(0x10000000000000000000000000000000000000000), v7f6(0x1)
    0x7fe: v7fe = AND v7fd(0xffffffffffffffffffffffffffffffffffffffff), v7e0
    0x800: v800 = EQ v7dd(0x0), v7fe
    0x802: v802 = ISZERO v800
    0x804: v804(0x86d) = CONST 
    0x807: JUMPI v804(0x86d), v800

    Begin block 0x808
    prev=[0x7d6], succ=[0x215384, 0x2153c4]
    =================================
    0x809: v809(0x40) = CONST 
    0x80c: v80c = MLOAD v809(0x40)
    0x80e: v80e = SLOAD v7dd(0x0)
    0x80f: v80f(0x1) = CONST 
    0x811: v811 = SLOAD v80f(0x1)
    0x812: v812(0xe4) = CONST 
    0x814: v814(0x2) = CONST 
    0x816: v816(0x1000000000000000000000000000000000000000000000000000000000) = EXP v814(0x2), v812(0xe4)
    0x817: v817(0xa1add51) = CONST 
    0x81c: v81c(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v817(0xa1add51), v816(0x1000000000000000000000000000000000000000000000000000000000)
    0x81e: MSTORE v80c, v81c(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x81f: v81f(0x4) = CONST 
    0x822: v822 = ADD v80c, v81f(0x4)
    0x823: MSTORE v822, v811
    0x824: v824(0x24) = CONST 
    0x827: v827 = ADD v80c, v824(0x24)
    0x82a: MSTORE v827, v7f4(0x63757272656e63794f776e657200000000000000000000000000000000000000)
    0x82b: v82b = CALLER 
    0x82c: v82c(0x1) = CONST 
    0x82e: v82e(0xa0) = CONST 
    0x830: v830(0x2) = CONST 
    0x832: v832(0x10000000000000000000000000000000000000000) = EXP v830(0x2), v82e(0xa0)
    0x833: v833(0xffffffffffffffffffffffffffffffffffffffff) = SUB v832(0x10000000000000000000000000000000000000000), v82c(0x1)
    0x836: v836 = AND v833(0xffffffffffffffffffffffffffffffffffffffff), v82b
    0x837: v837(0x44) = CONST 
    0x83a: v83a = ADD v80c, v837(0x44)
    0x83b: MSTORE v83a, v836
    0x83d: v83d = MLOAD v809(0x40)
    0x83f: v83f = AND v833(0xffffffffffffffffffffffffffffffffffffffff), v80e
    0x841: v841(0xa1add510) = CONST 
    0x847: v847(0x64) = CONST 
    0x84b: v84b = ADD v847(0x64), v80c
    0x84d: v84d(0x20) = CONST 
    0x855: v855 = SUB v80c, v83d
    0x856: v856 = ADD v855, v847(0x64)
    0x85a: v85a(0x61da) = CONST 
    0x85d: v85d = GAS 
    0x85e: v85e = SUB v85d, v85a(0x61da)
    0x85f: v85f = CALL v85e, v83f, v7dd(0x0), v83d, v856, v83d, v84d(0x20)
    0x860: v860 = ISZERO v85f
    0x861: v861(0x2) = CONST 
    0x215324: v215324 = ISZERO v860
    0x215344: v215344(0x2153c4) = CONST 
    0x215364: JUMPI v215344(0x2153c4), v215324

    Begin block 0x215384
    prev=[0x808], succ=[]
    =================================
    0x2153a4: THROW 

    Begin block 0x2153c4
    prev=[0x808], succ=[0x86d]
    =================================
    0x867: v867(0x40) = CONST 
    0x869: v869 = MLOAD v867(0x40)
    0x86a: v86a = MLOAD v869
    0x10fc6: v10fc6(0x86d) = CONST 
    0x10fe6: JUMP v10fc6(0x86d)

    Begin block 0x86d
    prev=[0x7d6, 0x2153c4], succ=[0x873, 0x4e204]
    =================================
    0x86d_0x0: v86d_0 = PHI v802, v86a
    0x86e: v86e = ISZERO v86d_0
    0x86f: v86f(0x4e204) = CONST 
    0x872: JUMPI v86f(0x4e204), v86e

    Begin block 0x873
    prev=[0x86d], succ=[0x4e229]
    =================================
    0x875: v875(0xa) = CONST 
    0x879: SSTORE v875(0xa), v7dc
    0x87a: v87a(0x1) = CONST 
    0x87c: v87c(0x4e229) = CONST 
    0x87f: JUMP v87c(0x4e229)

    Begin block 0x4e229
    prev=[0x873], succ=[0x4e1d3]
    =================================
    0x4e22d: JUMP v7d7(0x4e1d3)

    Begin block 0x4e1d3
    prev=[0x4e204, 0x4e229], succ=[]
    =================================
    0x4e1d3_0x0: v4e1d3_0 = PHI v7dd(0x0), v87a(0x1)
    0x4e1d4: v4e1d4(0x40) = CONST 
    0x4e1d7: v4e1d7 = MLOAD v4e1d4(0x40)
    0x4e1da: MSTORE v4e1d7, v4e1d3_0
    0x4e1db: v4e1db = MLOAD v4e1d4(0x40)
    0x4e1df: v4e1df = SUB v4e1d7, v4e1db
    0x4e1e0: v4e1e0(0x20) = CONST 
    0x4e1e2: v4e1e2 = ADD v4e1e0(0x20), v4e1df
    0x4e1e4: RETURN v4e1db, v4e1e2

    Begin block 0x4e204
    prev=[0x86d], succ=[0x4e1d3]
    =================================
    0x4e209: JUMP v7d7(0x4e1d3)

}

function calculateFee(uint256)() public {
    Begin block 0x880
    prev=[], succ=[0x4e24d]
    =================================
    0x881: v881(0x4e24d) = CONST 
    0x884: v884(0x4) = CONST 
    0x886: v886 = CALLDATALOAD v884(0x4)
    0x119c6: v119c6(0x887) = CONST 
    0x119e6: v119e6_0 = CALLPRIVATE v119c6(0x887), v886, v881(0x4e24d)

    Begin block 0x4e24d
    prev=[0x880], succ=[]
    =================================
    0x4e24e: v4e24e(0x40) = CONST 
    0x4e251: v4e251 = MLOAD v4e24e(0x40)
    0x4e254: MSTORE v4e251, v119e6_0
    0x4e255: v4e255 = MLOAD v4e24e(0x40)
    0x4e259: v4e259 = SUB v4e251, v4e255
    0x4e25a: v4e25a(0x20) = CONST 
    0x4e25c: v4e25c = ADD v4e25a(0x20), v4e259
    0x4e25e: RETURN v4e255, v4e25c

}

function 0x887(v887arg0, v887arg1) private {
    Begin block 0x887
    prev=[], succ=[0x8a0, 0x1299]
    =================================
    0x888: v888(0x6) = CONST 
    0x88a: v88a = SLOAD v888(0x6)
    0x88b: v88b(0x5) = CONST 
    0x88d: v88d = SLOAD v88b(0x5)
    0x88e: v88e(0x0) = CONST 
    0x891: v891(0x2710) = CONST 
    0x896: v896 = MUL v887arg0, v88a
    0x897: v897 = DIV v896, v891(0x2710)
    0x89a: v89a = LT v897, v88d
    0x89b: v89b = ISZERO v89a
    0x89c: v89c(0x1299) = CONST 
    0x89f: JUMPI v89c(0x1299), v89b

    Begin block 0x8a0
    prev=[0x887], succ=[0x4e27e]
    =================================
    0x8a0: v8a0(0x5) = CONST 
    0x8a2: v8a2 = SLOAD v8a0(0x5)
    0x8a5: v8a5(0x4e27e) = CONST 
    0x8a8: JUMP v8a5(0x4e27e)

    Begin block 0x4e27e
    prev=[0x8a0], succ=[]
    =================================
    0x4e283: RETURNPRIVATE v887arg1, v8a2

    Begin block 0x1299
    prev=[0x887], succ=[0x128f, 0x12a4]
    =================================
    0x129a: v129a(0x7) = CONST 
    0x129c: v129c = SLOAD v129a(0x7)
    0x129e: v129e = GT v897, v129c
    0x129f: v129f = ISZERO v129e
    0x12a0: v12a0(0x128f) = CONST 
    0x12a3: JUMPI v12a0(0x128f), v129f

    Begin block 0x128f
    prev=[0x1299], succ=[0xd71b0]
    =================================
    0x1e1c6: v1e1c6(0xd71b0) = CONST 
    0x1e1e6: JUMP v1e1c6(0xd71b0)

    Begin block 0xd71b0
    prev=[0x128f], succ=[]
    =================================
    0xd71b5: RETURNPRIVATE v887arg1, v897

    Begin block 0x12a4
    prev=[0x1299], succ=[0x9d4ad]
    =================================
    0x12a4: v12a4(0x7) = CONST 
    0x12a6: v12a6 = SLOAD v12a4(0x7)
    0x12a9: v12a9(0x9d4ad) = CONST 
    0x12ac: JUMP v12a9(0x9d4ad)

    Begin block 0x9d4ad
    prev=[0x12a4], succ=[]
    =================================
    0x9d4b2: RETURNPRIVATE v887arg1, v12a6

}

function remove()() public {
    Begin block 0x8a9
    prev=[], succ=[0x8e5, 0x94d]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ad: v8ad = SLOAD v8aa(0x0)
    0x8ae: v8ae(0x4e2a3) = CONST 
    0x8b2: v8b2(0x6f776e6572000000000000000000000000000000000000000000000000000000) = CONST 
    0x8d4: v8d4(0x1) = CONST 
    0x8d6: v8d6(0xa0) = CONST 
    0x8d8: v8d8(0x2) = CONST 
    0x8da: v8da(0x10000000000000000000000000000000000000000) = EXP v8d8(0x2), v8d6(0xa0)
    0x8db: v8db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8da(0x10000000000000000000000000000000000000000), v8d4(0x1)
    0x8dc: v8dc = AND v8db(0xffffffffffffffffffffffffffffffffffffffff), v8ad
    0x8dd: v8dd = EQ v8dc, v8aa(0x0)
    0x8df: v8df = ISZERO v8dd
    0x8e1: v8e1(0x94d) = CONST 
    0x8e4: JUMPI v8e1(0x94d), v8dd

    Begin block 0x8e5
    prev=[0x8a9], succ=[0x2171c4, 0x217184]
    =================================
    0x8e6: v8e6(0x40) = CONST 
    0x8e9: v8e9 = MLOAD v8e6(0x40)
    0x8ea: v8ea(0x0) = CONST 
    0x8ed: v8ed = SLOAD v8ea(0x0)
    0x8ee: v8ee(0x1) = CONST 
    0x8f0: v8f0 = SLOAD v8ee(0x1)
    0x8f1: v8f1(0xe4) = CONST 
    0x8f3: v8f3(0x2) = CONST 
    0x8f5: v8f5(0x1000000000000000000000000000000000000000000000000000000000) = EXP v8f3(0x2), v8f1(0xe4)
    0x8f6: v8f6(0xa1add51) = CONST 
    0x8fb: v8fb(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v8f6(0xa1add51), v8f5(0x1000000000000000000000000000000000000000000000000000000000)
    0x8fd: MSTORE v8e9, v8fb(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x8fe: v8fe(0x4) = CONST 
    0x901: v901 = ADD v8e9, v8fe(0x4)
    0x902: MSTORE v901, v8f0
    0x903: v903(0x24) = CONST 
    0x906: v906 = ADD v8e9, v903(0x24)
    0x909: MSTORE v906, v8b2(0x6f776e6572000000000000000000000000000000000000000000000000000000)
    0x90a: v90a = CALLER 
    0x90b: v90b(0x1) = CONST 
    0x90d: v90d(0xa0) = CONST 
    0x90f: v90f(0x2) = CONST 
    0x911: v911(0x10000000000000000000000000000000000000000) = EXP v90f(0x2), v90d(0xa0)
    0x912: v912(0xffffffffffffffffffffffffffffffffffffffff) = SUB v911(0x10000000000000000000000000000000000000000), v90b(0x1)
    0x915: v915 = AND v912(0xffffffffffffffffffffffffffffffffffffffff), v90a
    0x916: v916(0x44) = CONST 
    0x919: v919 = ADD v8e9, v916(0x44)
    0x91a: MSTORE v919, v915
    0x91c: v91c = MLOAD v8e6(0x40)
    0x91e: v91e = AND v912(0xffffffffffffffffffffffffffffffffffffffff), v8ed
    0x920: v920(0xa1add510) = CONST 
    0x926: v926(0x64) = CONST 
    0x92a: v92a = ADD v926(0x64), v8e9
    0x92c: v92c(0x20) = CONST 
    0x932: v932 = SUB v8e9, v91c
    0x935: v935 = ADD v926(0x64), v932
    0x93a: v93a(0x61da) = CONST 
    0x93d: v93d = GAS 
    0x93e: v93e = SUB v93d, v93a(0x61da)
    0x93f: v93f = CALL v93e, v91e, v8ea(0x0), v91c, v935, v91c, v92c(0x20)
    0x940: v940 = ISZERO v93f
    0x941: v941(0x2) = CONST 
    0x217124: v217124 = ISZERO v940
    0x217144: v217144(0x2171c4) = CONST 
    0x217164: JUMPI v217144(0x2171c4), v217124

    Begin block 0x2171c4
    prev=[0x8e5], succ=[0x94d]
    =================================
    0x947: v947(0x40) = CONST 
    0x949: v949 = MLOAD v947(0x40)
    0x94a: v94a = MLOAD v949
    0x123c6: v123c6(0x94d) = CONST 
    0x123e6: JUMP v123c6(0x94d)

    Begin block 0x94d
    prev=[0x8a9, 0x2171c4], succ=[0x953, 0x12ad]
    =================================
    0x94d_0x0: v94d_0 = PHI v8df, v94a
    0x94e: v94e = ISZERO v94d_0
    0x94f: v94f(0x12ad) = CONST 
    0x952: JUMPI v94f(0x12ad), v94e

    Begin block 0x953
    prev=[0x94d], succ=[]
    =================================
    0x953: v953 = CALLER 
    0x954: v954(0x1) = CONST 
    0x956: v956(0xa0) = CONST 
    0x958: v958(0x2) = CONST 
    0x95a: v95a(0x10000000000000000000000000000000000000000) = EXP v958(0x2), v956(0xa0)
    0x95b: v95b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95a(0x10000000000000000000000000000000000000000), v954(0x1)
    0x95c: v95c = AND v95b(0xffffffffffffffffffffffffffffffffffffffff), v953
    0x95d: SELFDESTRUCT v95c

    Begin block 0x12ad
    prev=[0x94d], succ=[0x4e2a3]
    =================================
    0x12af: JUMP v8ae(0x4e2a3)

    Begin block 0x4e2a3
    prev=[0x12ad], succ=[]
    =================================
    0x4e2a4: STOP 

    Begin block 0x217184
    prev=[0x8e5], succ=[]
    =================================
    0x2171a4: THROW 

}

function transfer(address,uint256)() public {
    Begin block 0x95e
    prev=[], succ=[0x12bf]
    =================================
    0x95f: v95f(0x4e2c4) = CONST 
    0x962: v962(0x4) = CONST 
    0x964: v964 = CALLDATALOAD v962(0x4)
    0x965: v965(0x24) = CONST 
    0x967: v967 = CALLDATALOAD v965(0x24)
    0x968: v968(0x0) = CONST 
    0x96a: v96a(0x0) = CONST 
    0x96c: v96c(0x0) = CONST 
    0x96e: v96e(0xa) = CONST 
    0x970: v970(0x0) = CONST 
    0x973: v973 = SLOAD v96e(0xa)
    0x974: v974 = GAS 
    0x975: v975 = ADD v974, v973
    0x978: v978(0x12b0) = CONST 
    0x97b: v97b(0x12bf) = CONST 
    0x97e: v97e(0x61f) = CONST 
    0x981: v981_0 = CALLPRIVATE v97e(0x61f), v97b(0x12bf)

    Begin block 0x12bf
    prev=[0x95e], succ=[0x12b0]
    =================================
    0x12c0: v12c0 = CALLER 
    0x1ebc6: v1ebc6(0x12c3) = CONST 
    0x1ebe6: v1ebe6_0 = CALLPRIVATE v1ebc6(0x12c3), v967, v964, v12c0, v981_0, v978(0x12b0)

    Begin block 0x12b0
    prev=[0x12bf], succ=[0xcfb, 0x12b7]
    =================================
    0x12b1: v12b1 = ISZERO v1ebe6_0
    0x12b2: v12b2 = ISZERO v12b1
    0x12b3: v12b3(0xcfb) = CONST 
    0x12b6: JUMPI v12b3(0xcfb), v12b2

    Begin block 0xcfb
    prev=[0x12b0], succ=[0x12e6]
    =================================
    0xcfc: vcfc(0xb) = CONST 
    0xcfe: vcfe = SLOAD vcfc(0xb)
    0xcff: vcff = GASPRICE 
    0xd01: vd01 = GAS 
    0xd03: vd03 = SUB v975, vd01
    0xd04: vd04 = ADD vd03, vcfe
    0xd05: vd05 = MUL vd04, vcff
    0xd08: vd08(0x12e6) = CONST 
    0x191c6: v191c6(0xd0c) = CONST 
    0x191e6: v191e6_0 = CALLPRIVATE v191c6(0xd0c), vd05, vd08(0x12e6)

    Begin block 0x12e6
    prev=[0xcfb], succ=[0x9d521]
    =================================
    0x12e9: v12e9(0x9d521) = CONST 
    0x12ec: JUMP v12e9(0x9d521)

    Begin block 0x9d521
    prev=[0x12e6], succ=[0x4e2c4]
    =================================
    0x9d528: JUMP v95f(0x4e2c4)

    Begin block 0x4e2c4
    prev=[0x9d4d2, 0x9d521], succ=[]
    =================================
    0x4e2c4_0x0: v4e2c4_0 = PHI v12b7(0x0), v191e6_0
    0x4e2c5: v4e2c5(0x40) = CONST 
    0x4e2c8: v4e2c8 = MLOAD v4e2c5(0x40)
    0x4e2cb: MSTORE v4e2c8, v4e2c4_0
    0x4e2cc: v4e2cc = MLOAD v4e2c5(0x40)
    0x4e2d0: v4e2d0 = SUB v4e2c8, v4e2cc
    0x4e2d1: v4e2d1(0x20) = CONST 
    0x4e2d3: v4e2d3 = ADD v4e2d1(0x20), v4e2d0
    0x4e2d5: RETURN v4e2cc, v4e2d3

    Begin block 0x12b7
    prev=[0x12b0], succ=[0x9d4d2]
    =================================
    0x12b7: v12b7(0x0) = CONST 
    0x12bb: v12bb(0x9d4d2) = CONST 
    0x12be: JUMP v12bb(0x9d4d2)

    Begin block 0x9d4d2
    prev=[0x12b7], succ=[0x4e2c4]
    =================================
    0x9d4d9: JUMP v95f(0x4e2c4)

}

function transferPool(address,address,uint256)() public {
    Begin block 0x982
    prev=[], succ=[0x9c7, 0xa2c]
    =================================
    0x983: v983(0x4e2f5) = CONST 
    0x986: v986(0x4) = CONST 
    0x988: v988 = CALLDATALOAD v986(0x4)
    0x989: v989(0x24) = CONST 
    0x98b: v98b = CALLDATALOAD v989(0x24)
    0x98c: v98c(0x44) = CONST 
    0x98e: v98e = CALLDATALOAD v98c(0x44)
    0x98f: v98f(0x0) = CONST 
    0x992: v992 = SLOAD v98f(0x0)
    0x993: v993(0x706f6f6c00000000000000000000000000000000000000000000000000000000) = CONST 
    0x9b5: v9b5(0x1) = CONST 
    0x9b7: v9b7(0xa0) = CONST 
    0x9b9: v9b9(0x2) = CONST 
    0x9bb: v9bb(0x10000000000000000000000000000000000000000) = EXP v9b9(0x2), v9b7(0xa0)
    0x9bc: v9bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9bb(0x10000000000000000000000000000000000000000), v9b5(0x1)
    0x9bd: v9bd = AND v9bc(0xffffffffffffffffffffffffffffffffffffffff), v992
    0x9bf: v9bf = EQ v98f(0x0), v9bd
    0x9c1: v9c1 = ISZERO v9bf
    0x9c3: v9c3(0xa2c) = CONST 
    0x9c6: JUMPI v9c3(0xa2c), v9bf

    Begin block 0x9c7
    prev=[0x982], succ=[0x218f84, 0x218fc4]
    =================================
    0x9c8: v9c8(0x40) = CONST 
    0x9cb: v9cb = MLOAD v9c8(0x40)
    0x9cd: v9cd = SLOAD v98f(0x0)
    0x9ce: v9ce(0x1) = CONST 
    0x9d0: v9d0 = SLOAD v9ce(0x1)
    0x9d1: v9d1(0xe4) = CONST 
    0x9d3: v9d3(0x2) = CONST 
    0x9d5: v9d5(0x1000000000000000000000000000000000000000000000000000000000) = EXP v9d3(0x2), v9d1(0xe4)
    0x9d6: v9d6(0xa1add51) = CONST 
    0x9db: v9db(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v9d6(0xa1add51), v9d5(0x1000000000000000000000000000000000000000000000000000000000)
    0x9dd: MSTORE v9cb, v9db(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x9de: v9de(0x4) = CONST 
    0x9e1: v9e1 = ADD v9cb, v9de(0x4)
    0x9e2: MSTORE v9e1, v9d0
    0x9e3: v9e3(0x24) = CONST 
    0x9e6: v9e6 = ADD v9cb, v9e3(0x24)
    0x9e9: MSTORE v9e6, v993(0x706f6f6c00000000000000000000000000000000000000000000000000000000)
    0x9ea: v9ea = CALLER 
    0x9eb: v9eb(0x1) = CONST 
    0x9ed: v9ed(0xa0) = CONST 
    0x9ef: v9ef(0x2) = CONST 
    0x9f1: v9f1(0x10000000000000000000000000000000000000000) = EXP v9ef(0x2), v9ed(0xa0)
    0x9f2: v9f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f1(0x10000000000000000000000000000000000000000), v9eb(0x1)
    0x9f5: v9f5 = AND v9f2(0xffffffffffffffffffffffffffffffffffffffff), v9ea
    0x9f6: v9f6(0x44) = CONST 
    0x9f9: v9f9 = ADD v9cb, v9f6(0x44)
    0x9fa: MSTORE v9f9, v9f5
    0x9fc: v9fc = MLOAD v9c8(0x40)
    0x9fe: v9fe = AND v9f2(0xffffffffffffffffffffffffffffffffffffffff), v9cd
    0xa00: va00(0xa1add510) = CONST 
    0xa06: va06(0x64) = CONST 
    0xa0a: va0a = ADD va06(0x64), v9cb
    0xa0c: va0c(0x20) = CONST 
    0xa14: va14 = SUB v9cb, v9fc
    0xa15: va15 = ADD va14, va06(0x64)
    0xa19: va19(0x61da) = CONST 
    0xa1c: va1c = GAS 
    0xa1d: va1d = SUB va1c, va19(0x61da)
    0xa1e: va1e = CALL va1d, v9fe, v98f(0x0), v9fc, va15, v9fc, va0c(0x20)
    0xa1f: va1f = ISZERO va1e
    0xa20: va20(0x2) = CONST 
    0x218f24: v218f24 = ISZERO va1f
    0x218f44: v218f44(0x218fc4) = CONST 
    0x218f64: JUMPI v218f44(0x218fc4), v218f24

    Begin block 0x218f84
    prev=[0x9c7], succ=[]
    =================================
    0x218fa4: THROW 

    Begin block 0x218fc4
    prev=[0x9c7], succ=[0xa2c]
    =================================
    0xa26: va26(0x40) = CONST 
    0xa28: va28 = MLOAD va26(0x40)
    0xa29: va29 = MLOAD va28
    0x12dc6: v12dc6(0xa2c) = CONST 
    0x12de6: JUMP v12dc6(0xa2c)

    Begin block 0xa2c
    prev=[0x982, 0x218fc4], succ=[0xa32, 0x4e326]
    =================================
    0xa2c_0x0: va2c_0 = PHI v9c1, va29
    0xa2d: va2d = ISZERO va2c_0
    0xa2e: va2e(0x4e326) = CONST 
    0xa31: JUMPI va2e(0x4e326), va2d

    Begin block 0xa32
    prev=[0xa2c], succ=[0x12ed]
    =================================
    0xa32: va32(0x4e34d) = CONST 
    0xa35: va35(0x12ed) = CONST 
    0xa38: va38(0x61f) = CONST 
    0xa3b: va3b_0 = CALLPRIVATE va38(0x61f), va35(0x12ed)

    Begin block 0x12ed
    prev=[0xa32], succ=[0x4e34d]
    =================================
    0x12f1: v12f1(0x12c3) = CONST 
    0x12f4: v12f4_0 = CALLPRIVATE v12f1(0x12c3), v98e, v98b, v988, va3b_0, va32(0x4e34d)

    Begin block 0x4e34d
    prev=[0x12ed], succ=[0xf725c]
    =================================
    0x4e351: v4e351(0xf725c) = CONST 
    0x4e354: JUMP v4e351(0xf725c)

    Begin block 0xf725c
    prev=[0x4e34d], succ=[0x4e2f5]
    =================================
    0xf7262: JUMP v983(0x4e2f5)

    Begin block 0x4e2f5
    prev=[0x4e326, 0xf725c], succ=[]
    =================================
    0x4e2f5_0x0: v4e2f5_0 = PHI v98f(0x0), v12f4_0
    0x4e2f6: v4e2f6(0x40) = CONST 
    0x4e2f9: v4e2f9 = MLOAD v4e2f6(0x40)
    0x4e2fc: MSTORE v4e2f9, v4e2f5_0
    0x4e2fd: v4e2fd = MLOAD v4e2f6(0x40)
    0x4e301: v4e301 = SUB v4e2f9, v4e2fd
    0x4e302: v4e302(0x20) = CONST 
    0x4e304: v4e304 = ADD v4e302(0x20), v4e301
    0x4e306: RETURN v4e2fd, v4e304

    Begin block 0x4e326
    prev=[0xa2c], succ=[0x4e2f5]
    =================================
    0x4e32d: JUMP v983(0x4e2f5)

}

function absMinFee()() public {
    Begin block 0xa3c
    prev=[], succ=[0xbd7f9]
    =================================
    0xa3d: va3d(0x4e374) = CONST 
    0xa40: va40(0x5) = CONST 
    0xa42: va42 = SLOAD va40(0x5)
    0xa44: JUMP v137c6(0xbd7f9)
    0x137c6: v137c6(0xbd7f9) = CONST 

    Begin block 0xbd7f9
    prev=[0xa3c], succ=[]
    =================================
    0xbd7fa: vbd7fa(0x40) = CONST 
    0xbd7fd: vbd7fd = MLOAD vbd7fa(0x40)
    0xbd800: MSTORE vbd7fd, va42
    0xbd801: vbd801 = MLOAD vbd7fa(0x40)
    0xbd805: vbd805 = SUB vbd7fd, vbd801
    0xbd806: vbd806(0x20) = CONST 
    0xbd808: vbd808 = ADD vbd806(0x20), vbd805
    0xbd80a: RETURN vbd801, vbd808

}

function recoveredIndex(address)() public {
    Begin block 0xa45
    prev=[], succ=[0xbd82a]
    =================================
    0xa46: va46(0x4e3a5) = CONST 
    0xa49: va49(0x4) = CONST 
    0xa4b: va4b = CALLDATALOAD va49(0x4)
    0xa4c: va4c(0x2) = CONST 
    0xa4e: va4e(0x20) = CONST 
    0xa50: MSTORE va4e(0x20), va4c(0x2)
    0xa51: va51(0x0) = CONST 
    0xa55: MSTORE va51(0x0), va4b
    0xa56: va56(0x40) = CONST 
    0xa59: va59 = SHA3 va51(0x0), va56(0x40)
    0xa5a: va5a = SLOAD va59
    0xa5c: JUMP v141c6(0xbd82a)
    0x141c6: v141c6(0xbd82a) = CONST 

    Begin block 0xbd82a
    prev=[0xa45], succ=[]
    =================================
    0xbd82b: vbd82b(0x40) = CONST 
    0xbd82e: vbd82e = MLOAD vbd82b(0x40)
    0xbd831: MSTORE vbd82e, va5a
    0xbd832: vbd832 = MLOAD vbd82b(0x40)
    0xbd836: vbd836 = SUB vbd82e, vbd832
    0xbd837: vbd837(0x20) = CONST 
    0xbd839: vbd839 = ADD vbd837(0x20), vbd836
    0xbd83b: RETURN vbd832, vbd839

}

function setFeeAddr(address)() public {
    Begin block 0xa5d
    prev=[], succ=[0xa91, 0xaf9]
    =================================
    0xa5e: va5e(0x4e3d6) = CONST 
    0xa61: va61(0x4) = CONST 
    0xa63: va63 = CALLDATALOAD va61(0x4)
    0xa64: va64(0x0) = CONST 
    0xa67: va67 = SLOAD va64(0x0)
    0xa68: va68(0x99) = CONST 
    0xa6a: va6a(0x2) = CONST 
    0xa6c: va6c(0x200000000000000000000000000000000000000) = EXP va6a(0x2), va68(0x99)
    0xa6d: va6d(0x31bab93932b731bca7bbb732b9) = CONST 
    0xa7b: va7b(0x63757272656e63794f776e657200000000000000000000000000000000000000) = MUL va6d(0x31bab93932b731bca7bbb732b9), va6c(0x200000000000000000000000000000000000000)
    0xa7d: va7d(0x1) = CONST 
    0xa7f: va7f(0xa0) = CONST 
    0xa81: va81(0x2) = CONST 
    0xa83: va83(0x10000000000000000000000000000000000000000) = EXP va81(0x2), va7f(0xa0)
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = SUB va83(0x10000000000000000000000000000000000000000), va7d(0x1)
    0xa88: va88 = AND va84(0xffffffffffffffffffffffffffffffffffffffff), va67
    0xa89: va89 = EQ va88, va64(0x0)
    0xa8b: va8b = ISZERO va89
    0xa8d: va8d(0xaf9) = CONST 
    0xa90: JUMPI va8d(0xaf9), va89

    Begin block 0xa91
    prev=[0xa5d], succ=[0x21b784, 0x21b7c4]
    =================================
    0xa92: va92(0x40) = CONST 
    0xa95: va95 = MLOAD va92(0x40)
    0xa96: va96(0x0) = CONST 
    0xa99: va99 = SLOAD va96(0x0)
    0xa9a: va9a(0x1) = CONST 
    0xa9c: va9c = SLOAD va9a(0x1)
    0xa9d: va9d(0xe4) = CONST 
    0xa9f: va9f(0x2) = CONST 
    0xaa1: vaa1(0x1000000000000000000000000000000000000000000000000000000000) = EXP va9f(0x2), va9d(0xe4)
    0xaa2: vaa2(0xa1add51) = CONST 
    0xaa7: vaa7(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL vaa2(0xa1add51), vaa1(0x1000000000000000000000000000000000000000000000000000000000)
    0xaa9: MSTORE va95, vaa7(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0xaaa: vaaa(0x4) = CONST 
    0xaad: vaad = ADD va95, vaaa(0x4)
    0xaae: MSTORE vaad, va9c
    0xaaf: vaaf(0x24) = CONST 
    0xab2: vab2 = ADD va95, vaaf(0x24)
    0xab5: MSTORE vab2, va7b(0x63757272656e63794f776e657200000000000000000000000000000000000000)
    0xab6: vab6 = CALLER 
    0xab7: vab7(0x1) = CONST 
    0xab9: vab9(0xa0) = CONST 
    0xabb: vabb(0x2) = CONST 
    0xabd: vabd(0x10000000000000000000000000000000000000000) = EXP vabb(0x2), vab9(0xa0)
    0xabe: vabe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vabd(0x10000000000000000000000000000000000000000), vab7(0x1)
    0xac1: vac1 = AND vabe(0xffffffffffffffffffffffffffffffffffffffff), vab6
    0xac2: vac2(0x44) = CONST 
    0xac5: vac5 = ADD va95, vac2(0x44)
    0xac6: MSTORE vac5, vac1
    0xac8: vac8 = MLOAD va92(0x40)
    0xaca: vaca = AND vabe(0xffffffffffffffffffffffffffffffffffffffff), va99
    0xacc: vacc(0xa1add510) = CONST 
    0xad2: vad2(0x64) = CONST 
    0xad6: vad6 = ADD vad2(0x64), va95
    0xad8: vad8(0x20) = CONST 
    0xade: vade = SUB va95, vac8
    0xae1: vae1 = ADD vad2(0x64), vade
    0xae6: vae6(0x61da) = CONST 
    0xae9: vae9 = GAS 
    0xaea: vaea = SUB vae9, vae6(0x61da)
    0xaeb: vaeb = CALL vaea, vaca, va96(0x0), vac8, vae1, vac8, vad8(0x20)
    0xaec: vaec = ISZERO vaeb
    0xaed: vaed(0x2) = CONST 
    0x21b724: v21b724 = ISZERO vaec
    0x21b744: v21b744(0x21b7c4) = CONST 
    0x21b764: JUMPI v21b744(0x21b7c4), v21b724

    Begin block 0x21b784
    prev=[0xa91], succ=[]
    =================================
    0x21b7a4: THROW 

    Begin block 0x21b7c4
    prev=[0xa91], succ=[0xaf9]
    =================================
    0xaf3: vaf3(0x40) = CONST 
    0xaf5: vaf5 = MLOAD vaf3(0x40)
    0xaf6: vaf6 = MLOAD vaf5
    0x14bc6: v14bc6(0xaf9) = CONST 
    0x14be6: JUMP v14bc6(0xaf9)

    Begin block 0xaf9
    prev=[0xa5d, 0x21b7c4], succ=[0xaff, 0x4e3f7]
    =================================
    0xaf9_0x0: vaf9_0 = PHI va8b, vaf6
    0xafa: vafa = ISZERO vaf9_0
    0xafb: vafb(0x4e3f7) = CONST 
    0xafe: JUMPI vafb(0x4e3f7), vafa

    Begin block 0xaff
    prev=[0xaf9], succ=[0xbd85b]
    =================================
    0xaff: vaff(0x8) = CONST 
    0xb02: vb02 = SLOAD vaff(0x8)
    0xb03: vb03(0x1) = CONST 
    0xb05: vb05(0xa0) = CONST 
    0xb07: vb07(0x2) = CONST 
    0xb09: vb09(0x10000000000000000000000000000000000000000) = EXP vb07(0x2), vb05(0xa0)
    0xb0a: vb0a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb09(0x10000000000000000000000000000000000000000), vb03(0x1)
    0xb0b: vb0b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb0a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb0c: vb0c = AND vb0b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb02
    0xb0e: vb0e = OR va63, vb0c
    0xb10: SSTORE vaff(0x8), vb0e
    0x155c6: v155c6(0xbd85b) = CONST 
    0x155e6: JUMP v155c6(0xbd85b)

    Begin block 0xbd85b
    prev=[0xaff], succ=[0x4e3d6]
    =================================
    0xbd85e: JUMP va5e(0x4e3d6)

    Begin block 0x4e3d6
    prev=[0xbd85b, 0x4e3f7], succ=[]
    =================================
    0x4e3d7: STOP 

    Begin block 0x4e3f7
    prev=[0xaf9], succ=[0x4e3d6]
    =================================
    0x4e3fa: JUMP va5e(0x4e3d6)

}

function transferCallGas()() public {
    Begin block 0xb15
    prev=[], succ=[0xbd87e]
    =================================
    0xb16: vb16(0x4e41a) = CONST 
    0xb19: vb19(0xa) = CONST 
    0xb1b: vb1b = SLOAD vb19(0xa)
    0xb1d: JUMP v15fc6(0xbd87e)
    0x15fc6: v15fc6(0xbd87e) = CONST 

    Begin block 0xbd87e
    prev=[0xb15], succ=[]
    =================================
    0xbd87f: vbd87f(0x40) = CONST 
    0xbd882: vbd882 = MLOAD vbd87f(0x40)
    0xbd885: MSTORE vbd882, vb1b
    0xbd886: vbd886 = MLOAD vbd87f(0x40)
    0xbd88a: vbd88a = SUB vbd882, vbd886
    0xbd88b: vbd88b(0x20) = CONST 
    0xbd88d: vbd88d = ADD vbd88b(0x20), vbd88a
    0xbd88f: RETURN vbd886, vbd88d

}

function recoverAccount(address,address)() public {
    Begin block 0xb1e
    prev=[], succ=[0xb60, 0xbc8]
    =================================
    0xb1f: vb1f(0x4e44b) = CONST 
    0xb22: vb22(0x4) = CONST 
    0xb24: vb24 = CALLDATALOAD vb22(0x4)
    0xb25: vb25(0x24) = CONST 
    0xb27: vb27 = CALLDATALOAD vb25(0x24)
    0xb28: vb28(0x0) = CONST 
    0xb2b: vb2b = SLOAD vb28(0x0)
    0xb2c: vb2c(0x7265636f76657279000000000000000000000000000000000000000000000000) = CONST 
    0xb4e: vb4e(0x1) = CONST 
    0xb50: vb50(0xa0) = CONST 
    0xb52: vb52(0x2) = CONST 
    0xb54: vb54(0x10000000000000000000000000000000000000000) = EXP vb52(0x2), vb50(0xa0)
    0xb55: vb55(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb54(0x10000000000000000000000000000000000000000), vb4e(0x1)
    0xb56: vb56 = AND vb55(0xffffffffffffffffffffffffffffffffffffffff), vb2b
    0xb58: vb58 = EQ vb28(0x0), vb56
    0xb5a: vb5a = ISZERO vb58
    0xb5c: vb5c(0xbc8) = CONST 
    0xb5f: JUMPI vb5c(0xbc8), vb58

    Begin block 0xb60
    prev=[0xb1e], succ=[0x21d584, 0x21d5c4]
    =================================
    0xb62: vb62 = SLOAD vb28(0x0)
    0xb63: vb63(0x1) = CONST 
    0xb65: vb65 = SLOAD vb63(0x1)
    0xb66: vb66(0x40) = CONST 
    0xb69: vb69 = MLOAD vb66(0x40)
    0xb6a: vb6a(0xe4) = CONST 
    0xb6c: vb6c(0x2) = CONST 
    0xb6e: vb6e(0x1000000000000000000000000000000000000000000000000000000000) = EXP vb6c(0x2), vb6a(0xe4)
    0xb6f: vb6f(0xa1add51) = CONST 
    0xb74: vb74(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL vb6f(0xa1add51), vb6e(0x1000000000000000000000000000000000000000000000000000000000)
    0xb76: MSTORE vb69, vb74(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0xb77: vb77(0x4) = CONST 
    0xb7a: vb7a = ADD vb69, vb77(0x4)
    0xb7e: MSTORE vb7a, vb65
    0xb7f: vb7f(0x24) = CONST 
    0xb82: vb82 = ADD vb69, vb7f(0x24)
    0xb85: MSTORE vb82, vb2c(0x7265636f76657279000000000000000000000000000000000000000000000000)
    0xb86: vb86 = CALLER 
    0xb87: vb87(0x1) = CONST 
    0xb89: vb89(0xa0) = CONST 
    0xb8b: vb8b(0x2) = CONST 
    0xb8d: vb8d(0x10000000000000000000000000000000000000000) = EXP vb8b(0x2), vb89(0xa0)
    0xb8e: vb8e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb8d(0x10000000000000000000000000000000000000000), vb87(0x1)
    0xb91: vb91 = AND vb8e(0xffffffffffffffffffffffffffffffffffffffff), vb86
    0xb92: vb92(0x44) = CONST 
    0xb95: vb95 = ADD vb69, vb92(0x44)
    0xb96: MSTORE vb95, vb91
    0xb98: vb98 = MLOAD vb66(0x40)
    0xb9a: vb9a = AND vb62, vb8e(0xffffffffffffffffffffffffffffffffffffffff)
    0xb9c: vb9c(0xa1add510) = CONST 
    0xba2: vba2(0x64) = CONST 
    0xba6: vba6 = ADD vba2(0x64), vb69
    0xba8: vba8(0x20) = CONST 
    0xbb0: vbb0 = SUB vb69, vb98
    0xbb1: vbb1 = ADD vbb0, vba2(0x64)
    0xbb5: vbb5(0x61da) = CONST 
    0xbb8: vbb8 = GAS 
    0xbb9: vbb9 = SUB vbb8, vbb5(0x61da)
    0xbba: vbba = CALL vbb9, vb9a, vb28(0x0), vb98, vbb1, vb98, vba8(0x20)
    0xbbb: vbbb = ISZERO vbba
    0xbbc: vbbc(0x2) = CONST 
    0x21d524: v21d524 = ISZERO vbbb
    0x21d544: v21d544(0x21d5c4) = CONST 
    0x21d564: JUMPI v21d544(0x21d5c4), v21d524

    Begin block 0x21d584
    prev=[0xb60], succ=[]
    =================================
    0x21d5a4: THROW 

    Begin block 0x21d5c4
    prev=[0xb60], succ=[0xbc8]
    =================================
    0xbc2: vbc2(0x40) = CONST 
    0xbc4: vbc4 = MLOAD vbc2(0x40)
    0xbc5: vbc5 = MLOAD vbc4
    0x169c6: v169c6(0xbc8) = CONST 
    0x169e6: JUMP v169c6(0xbc8)

    Begin block 0xbc8
    prev=[0xb1e, 0x21d5c4], succ=[0xbce, 0x4e47c]
    =================================
    0xbc8_0x0: vbc8_0 = PHI vb5a, vbc5
    0xbc9: vbc9 = ISZERO vbc8_0
    0xbca: vbca(0x4e47c) = CONST 
    0xbcd: JUMPI vbca(0x4e47c), vbc9

    Begin block 0xbce
    prev=[0xbc8], succ=[0xbef, 0x12f5]
    =================================
    0xbce: vbce(0x1) = CONST 
    0xbd0: vbd0(0xa0) = CONST 
    0xbd2: vbd2(0x2) = CONST 
    0xbd4: vbd4(0x10000000000000000000000000000000000000000) = EXP vbd2(0x2), vbd0(0xa0)
    0xbd5: vbd5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd4(0x10000000000000000000000000000000000000000), vbce(0x1)
    0xbd7: vbd7 = AND vb24, vbd5(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd8: vbd8(0x0) = CONST 
    0xbdc: MSTORE vbd8(0x0), vbd7
    0xbdd: vbdd(0x2) = CONST 
    0xbdf: vbdf(0x20) = CONST 
    0xbe1: MSTORE vbdf(0x20), vbdd(0x2)
    0xbe2: vbe2(0x40) = CONST 
    0xbe5: vbe5 = SHA3 vbd8(0x0), vbe2(0x40)
    0xbe6: vbe6 = SLOAD vbe5
    0xbe9: vbe9 = EQ vbd8(0x0), vbe6
    0xbea: vbea = ISZERO vbe9
    0xbeb: vbeb(0x12f5) = CONST 
    0xbee: JUMPI vbeb(0x12f5), vbea

    Begin block 0xbef
    prev=[0xbce], succ=[0x1305]
    =================================
    0xbef: vbef(0x12fc) = CONST 
    0xbf2: vbf2(0x1305) = CONST 
    0xbf5: vbf5(0x61f) = CONST 
    0xbf8: vbf8_0 = CALLPRIVATE vbf5(0x61f), vbf2(0x1305)

    Begin block 0x1305
    prev=[0xbef], succ=[0x1327, 0x1573]
    =================================
    0x1308: v1308(0x3) = CONST 
    0x130b: v130b = SLOAD v1308(0x3)
    0x130c: v130c(0x1) = CONST 
    0x130f: v130f = ADD v130b, v130c(0x1)
    0x1312: SSTORE v1308(0x3), v130f
    0x1313: v1313(0x0) = CONST 
    0x131f: v131f = ISZERO v130b
    0x1322: v1322 = GT v131f, v130f
    0x1323: v1323(0x1573) = CONST 
    0x1326: JUMPI v1323(0x1573), v1322

    Begin block 0x1327
    prev=[0x1305], succ=[0x1573]
    =================================
    0x1329: v1329(0x0) = CONST 
    0x132b: MSTORE v1329(0x0), v1308(0x3)
    0x132c: v132c(0x20) = CONST 
    0x132e: v132e(0x0) = CONST 
    0x1330: v1330 = SHA3 v132e(0x0), v132c(0x20)
    0x1333: v1333 = ADD v1330, v130b
    0x1335: v1335 = ADD v1330, v130f
    0x1336: v1336(0x1573) = CONST 
    0x1f5c6: v1f5c6(0x133b) = CONST 
    0x1f5e6: v1f5e6_0 = CALLPRIVATE v1f5c6(0x133b), v1335, v1333, v1336(0x1573)

    Begin block 0x1573
    prev=[0x1305, 0x1327], succ=[0x22cfc4, 0x22cf84]
    =================================
    0x157a: v157a(0x3) = CONST 
    0x157c: v157c(0x0) = CONST 
    0x1581: v1581 = SLOAD v157a(0x3)
    0x1583: v1583 = LT v130b, v1581
    0x1584: v1584 = ISZERO v1583
    0x1585: v1585(0x2) = CONST 
    0x22cf24: v22cf24 = ISZERO v1584
    0x22cf44: v22cf44(0x22cfc4) = CONST 
    0x22cf64: JUMPI v22cf44(0x22cfc4), v22cf24

    Begin block 0x22cfc4
    prev=[0x1573], succ=[0x22d984, 0x22d9c4]
    =================================
    0x158c: v158c(0xc2575a0e9e593c00f959f8c92f12db2869c3395a3b0502d05e2516446f71f85b) = CONST 
    0x15ae: v15ae = ADD v130b, v158c(0xc2575a0e9e593c00f959f8c92f12db2869c3395a3b0502d05e2516446f71f85b)
    0x15b0: v15b0 = SLOAD v15ae
    0x15b1: v15b1(0x1) = CONST 
    0x15b3: v15b3(0xa0) = CONST 
    0x15b5: v15b5(0x2) = CONST 
    0x15b7: v15b7(0x10000000000000000000000000000000000000000) = EXP v15b5(0x2), v15b3(0xa0)
    0x15b8: v15b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15b7(0x10000000000000000000000000000000000000000), v15b1(0x1)
    0x15b9: v15b9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v15b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x15ba: v15ba = AND v15b9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v15b0
    0x15bc: v15bc = OR vb24, v15ba
    0x15be: SSTORE v15ae, v15bc
    0x15bf: v15bf(0x1) = CONST 
    0x15c1: v15c1(0xa0) = CONST 
    0x15c3: v15c3(0x2) = CONST 
    0x15c5: v15c5(0x10000000000000000000000000000000000000000) = EXP v15c3(0x2), v15c1(0xa0)
    0x15c6: v15c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15c5(0x10000000000000000000000000000000000000000), v15bf(0x1)
    0x15c9: v15c9 = AND v15c6(0xffffffffffffffffffffffffffffffffffffffff), vb24
    0x15ca: v15ca(0x0) = CONST 
    0x15ce: MSTORE v15ca(0x0), v15c9
    0x15cf: v15cf(0x2) = CONST 
    0x15d1: v15d1(0x20) = CONST 
    0x15d5: MSTORE v15d1(0x20), v15cf(0x2)
    0x15d6: v15d6(0x40) = CONST 
    0x15da: v15da = SHA3 v15ca(0x0), v15d6(0x40)
    0x15dd: SSTORE v15da, v130b
    0x15df: v15df = MLOAD v15d6(0x40)
    0x15e0: v15e0(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000) = CONST 
    0x1602: MSTORE v15df, v15e0(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000)
    0x1603: v1603(0x4) = CONST 
    0x1606: v1606 = ADD v15df, v1603(0x4)
    0x160a: MSTORE v1606, v15c9
    0x160b: v160b = MLOAD v15d6(0x40)
    0x160e: v160e = AND vbf8_0, v15c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1610: v1610(0xf8b2cb4f) = CONST 
    0x1616: v1616(0x24) = CONST 
    0x161a: v161a = ADD v1616(0x24), v15df
    0x161f: v161f = SUB v15df, v160b
    0x1620: v1620 = ADD v161f, v1616(0x24)
    0x1625: v1625(0x61da) = CONST 
    0x1628: v1628 = GAS 
    0x1629: v1629 = SUB v1628, v1625(0x61da)
    0x162a: v162a = CALL v1629, v160e, v15ca(0x0), v160b, v1620, v160b, v15d1(0x20)
    0x162b: v162b = ISZERO v162a
    0x162c: v162c(0x2) = CONST 
    0x22d924: v22d924 = ISZERO v162b
    0x22d944: v22d944(0x22d9c4) = CONST 
    0x22d964: JUMPI v22d944(0x22d9c4), v22d924

    Begin block 0x22d984
    prev=[0x22cfc4], succ=[]
    =================================
    0x22d9a4: THROW 

    Begin block 0x22d9c4
    prev=[0x22cfc4], succ=[0x22e384, 0x22e3c4]
    =================================
    0x1632: v1632(0x40) = CONST 
    0x1635: v1635 = MLOAD v1632(0x40)
    0x1637: v1637 = MLOAD v1635
    0x1638: v1638(0x7bc6fad00000000000000000000000000000000000000000000000000000000) = CONST 
    0x165a: MSTORE v1635, v1638(0x7bc6fad00000000000000000000000000000000000000000000000000000000)
    0x165b: v165b(0x1) = CONST 
    0x165d: v165d(0xa0) = CONST 
    0x165f: v165f(0x2) = CONST 
    0x1661: v1661(0x10000000000000000000000000000000000000000) = EXP v165f(0x2), v165d(0xa0)
    0x1662: v1662(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1661(0x10000000000000000000000000000000000000000), v165b(0x1)
    0x1664: v1664 = AND vb24, v1662(0xffffffffffffffffffffffffffffffffffffffff)
    0x1665: v1665(0x4) = CONST 
    0x1668: v1668 = ADD v1635, v1665(0x4)
    0x1669: MSTORE v1668, v1664
    0x166a: v166a(0x24) = CONST 
    0x166d: v166d = ADD v1635, v166a(0x24)
    0x1670: MSTORE v166d, v1637
    0x1671: v1671(0x0) = CONST 
    0x1673: v1673(0x44) = CONST 
    0x1676: v1676 = ADD v1635, v1673(0x44)
    0x1679: MSTORE v1676, v1671(0x0)
    0x167a: v167a(0x64) = CONST 
    0x167d: v167d = ADD v1635, v167a(0x64)
    0x1680: MSTORE v167d, v1671(0x0)
    0x1682: v1682 = MLOAD v1632(0x40)
    0x1686: v1686(0x7bc6fad) = CONST 
    0x168c: v168c(0x84) = CONST 
    0x1690: v1690 = ADD v168c(0x84), v1635
    0x1692: v1692(0x20) = CONST 
    0x1699: v1699 = SUB v1635, v1682
    0x169c: v169c = ADD v168c(0x84), v1699
    0x16a1: v16a1(0x61da) = CONST 
    0x16a4: v16a4 = GAS 
    0x16a5: v16a5 = SUB v16a4, v16a1(0x61da)
    0x16a6: v16a6 = CALL v16a5, v160e, v1671(0x0), v1682, v169c, v1682, v1692(0x20)
    0x16a7: v16a7 = ISZERO v16a6
    0x16a8: v16a8(0x2) = CONST 
    0x22e324: v22e324 = ISZERO v16a7
    0x22e344: v22e344(0x22e3c4) = CONST 
    0x22e364: JUMPI v22e344(0x22e3c4), v22e324

    Begin block 0x22e384
    prev=[0x22d9c4], succ=[]
    =================================
    0x22e3a4: THROW 

    Begin block 0x22e3c4
    prev=[0x22d9c4], succ=[0x16bc, 0x1701]
    =================================
    0x16ae: v16ae(0x40) = CONST 
    0x16b0: v16b0 = MLOAD v16ae(0x40)
    0x16b1: v16b1 = MLOAD v16b0
    0x16b6: v16b6 = ISZERO v16b1
    0x16b7: v16b7 = ISZERO v16b6
    0x16b8: v16b8(0x1701) = CONST 
    0x16bb: JUMPI v16b8(0x1701), v16b7

    Begin block 0x16bc
    prev=[0x22e3c4], succ=[0xf7136]
    =================================
    0x16bc: v16bc = CALLER 
    0x16bd: v16bd(0x1) = CONST 
    0x16bf: v16bf(0xa0) = CONST 
    0x16c1: v16c1(0x2) = CONST 
    0x16c3: v16c3(0x10000000000000000000000000000000000000000) = EXP v16c1(0x2), v16bf(0xa0)
    0x16c4: v16c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16c3(0x10000000000000000000000000000000000000000), v16bd(0x1)
    0x16c5: v16c5 = AND v16c4(0xffffffffffffffffffffffffffffffffffffffff), v16bc
    0x16c6: v16c6 = ORIGIN 
    0x16c7: v16c7(0x1) = CONST 
    0x16c9: v16c9(0xa0) = CONST 
    0x16cb: v16cb(0x2) = CONST 
    0x16cd: v16cd(0x10000000000000000000000000000000000000000) = EXP v16cb(0x2), v16c9(0xa0)
    0x16ce: v16ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16cd(0x10000000000000000000000000000000000000000), v16c7(0x1)
    0x16cf: v16cf = AND v16ce(0xffffffffffffffffffffffffffffffffffffffff), v16c6
    0x16d0: v16d0(0x5) = CONST 
    0x16d2: v16d2(0x0) = CONST 
    0x16d5: v16d5 = MLOAD v16d2(0x0)
    0x16d6: v16d6(0x20) = CONST 
    0x16d8: v16d8(0x19cc) = CONST 
    0x16e0: MSTORE v16d2(0x0), v16d5
    0x16e1: v16e1(0x40) = CONST 
    0x16e3: v16e3 = MLOAD v16e1(0x40)
    0x16e7: v16e7(0x40) = CONST 
    0x16e9: v16e9 = MLOAD v16e7(0x40)
    0x16ec: v16ec = SUB v16e3, v16e9
    0x16ee: LOG4 v16e9, v16ec, v22f724(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425), v16d0(0x5), v16cf, v16c5
    0x16ef: v16ef(0x0) = CONST 
    0x21dc6: v21dc6(0xf7136) = CONST 
    0x21de6: JUMP v21dc6(0xf7136)
    0x22f724: v22f724(0x4be6c20aede7dc7a2a5f9377a665a16687d76e6c5c6e8016cad407f7d5218425) = CONST 

    Begin block 0xf7136
    prev=[0x16bc], succ=[0x12fc]
    =================================
    0xf713f: JUMP vbef(0x12fc)

    Begin block 0x12fc
    prev=[0xbd53d, 0xf7136], succ=[0x9d56d]
    =================================
    0x1301: v1301(0x9d56d) = CONST 
    0x1304: JUMP v1301(0x9d56d)

    Begin block 0x9d56d
    prev=[0x12fc], succ=[0x4e44b]
    =================================
    0x9d572: JUMP vb1f(0x4e44b)

    Begin block 0x4e44b
    prev=[0x4e47c, 0x9d548, 0x9d56d], succ=[]
    =================================
    0x4e44b_0x0: v4e44b_0 = PHI vb28(0x0), v16ef(0x0), v1769(0x1)
    0x4e44c: v4e44c(0x40) = CONST 
    0x4e44f: v4e44f = MLOAD v4e44c(0x40)
    0x4e452: MSTORE v4e44f, v4e44b_0
    0x4e453: v4e453 = MLOAD v4e44c(0x40)
    0x4e457: v4e457 = SUB v4e44f, v4e453
    0x4e458: v4e458(0x20) = CONST 
    0x4e45a: v4e45a = ADD v4e458(0x20), v4e457
    0x4e45c: RETURN v4e453, v4e45a

    Begin block 0x1701
    prev=[0x22e3c4], succ=[0x2301c4, 0x230184]
    =================================
    0x1703: v1703(0x1) = CONST 
    0x1705: v1705(0xa0) = CONST 
    0x1707: v1707(0x2) = CONST 
    0x1709: v1709(0x10000000000000000000000000000000000000000) = EXP v1707(0x2), v1705(0xa0)
    0x170a: v170a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1709(0x10000000000000000000000000000000000000000), v1703(0x1)
    0x170b: v170b = AND v170a(0xffffffffffffffffffffffffffffffffffffffff), vbf8_0
    0x170c: v170c(0xec2ac54e) = CONST 
    0x1713: v1713(0x0) = CONST 
    0x1715: v1715(0x0) = CONST 
    0x1717: v1717(0x40) = CONST 
    0x1719: v1719 = MLOAD v1717(0x40)
    0x171b: v171b(0xe0) = CONST 
    0x171d: v171d(0x2) = CONST 
    0x171f: v171f(0x100000000000000000000000000000000000000000000000000000000) = EXP v171d(0x2), v171b(0xe0)
    0x1720: v1720(0xec2ac54e00000000000000000000000000000000000000000000000000000000) = MUL v171f(0x100000000000000000000000000000000000000000000000000000000), v170c(0xec2ac54e)
    0x1722: MSTORE v1719, v1720(0xec2ac54e00000000000000000000000000000000000000000000000000000000)
    0x1723: v1723(0x4) = CONST 
    0x1725: v1725 = ADD v1723(0x4), v1719
    0x1728: v1728(0x1) = CONST 
    0x172a: v172a(0xa0) = CONST 
    0x172c: v172c(0x2) = CONST 
    0x172e: v172e(0x10000000000000000000000000000000000000000) = EXP v172c(0x2), v172a(0xa0)
    0x172f: v172f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v172e(0x10000000000000000000000000000000000000000), v1728(0x1)
    0x1730: v1730 = AND v172f(0xffffffffffffffffffffffffffffffffffffffff), vb27
    0x1732: MSTORE v1725, v1730
    0x1733: v1733(0x20) = CONST 
    0x1735: v1735 = ADD v1733(0x20), v1725
    0x1738: MSTORE v1735, v1637
    0x1739: v1739(0x20) = CONST 
    0x173b: v173b = ADD v1739(0x20), v1735
    0x173d: v173d(0x1) = CONST 
    0x173f: v173f(0x0) = MUL v173d(0x1), v1713(0x0)
    0x1741: MSTORE v173b, v173f(0x0)
    0x1742: v1742(0x20) = CONST 
    0x1744: v1744 = ADD v1742(0x20), v173b
    0x1747: MSTORE v1744, v1715(0x0)
    0x1748: v1748(0x20) = CONST 
    0x174a: v174a = ADD v1748(0x20), v1744
    0x1751: v1751(0x20) = CONST 
    0x1753: v1753(0x40) = CONST 
    0x1755: v1755 = MLOAD v1753(0x40)
    0x1758: v1758 = SUB v174a, v1755
    0x175a: v175a(0x0) = CONST 
    0x175d: v175d(0x61da) = CONST 
    0x1760: v1760 = GAS 
    0x1761: v1761 = SUB v1760, v175d(0x61da)
    0x1762: v1762 = CALL v1761, v170b, v175a(0x0), v1755, v1758, v1755, v1751(0x20)
    0x1763: v1763 = ISZERO v1762
    0x1764: v1764(0x2) = CONST 
    0x230124: v230124 = ISZERO v1763
    0x230144: v230144(0x2301c4) = CONST 
    0x230164: JUMPI v230144(0x2301c4), v230124

    Begin block 0x2301c4
    prev=[0x1701], succ=[0xbd53d]
    =================================
    0x1769: v1769(0x1) = CONST 
    0x176d: v176d(0xbd53d) = CONST 
    0x1773: JUMP v176d(0xbd53d)

    Begin block 0xbd53d
    prev=[0x2301c4], succ=[0x12fc]
    =================================
    0xbd546: JUMP vbef(0x12fc)

    Begin block 0x230184
    prev=[0x1701], succ=[]
    =================================
    0x2301a4: THROW 

    Begin block 0x22cf84
    prev=[0x1573], succ=[]
    =================================
    0x22cfa4: THROW 

    Begin block 0x12f5
    prev=[0xbce], succ=[0x9d548]
    =================================
    0x12f8: v12f8(0x9d548) = CONST 
    0x12fb: JUMP v12f8(0x9d548)

    Begin block 0x9d548
    prev=[0x12f5], succ=[0x4e44b]
    =================================
    0x9d54d: JUMP vb1f(0x4e44b)

    Begin block 0x4e47c
    prev=[0xbc8], succ=[0x4e44b]
    =================================
    0x4e482: JUMP vb1f(0x4e44b)

}

function 0xbd6b9(vbd6b9arg0, vbd6b9arg1, vbd6b9arg2, vbd6b9arg3, vbd6b9arg4) private {
    Begin block 0xbd6b9
    prev=[], succ=[]
    =================================
    0xbd6bf: RETURNPRIVATE vbd6b9arg4, vbd6b9arg0

}

function rewardTo(address,uint256)() public {
    Begin block 0xbf9
    prev=[], succ=[0xc3d, 0xca5]
    =================================
    0xbfa: vbfa(0x4e4a2) = CONST 
    0xbfd: vbfd(0x4) = CONST 
    0xbff: vbff = CALLDATALOAD vbfd(0x4)
    0xc00: vc00(0x24) = CONST 
    0xc02: vc02 = CALLDATALOAD vc00(0x24)
    0xc03: vc03(0x0) = CONST 
    0xc06: vc06 = SLOAD vc03(0x0)
    0xc09: vc09(0x7265776172640000000000000000000000000000000000000000000000000000) = CONST 
    0xc2b: vc2b(0x1) = CONST 
    0xc2d: vc2d(0xa0) = CONST 
    0xc2f: vc2f(0x2) = CONST 
    0xc31: vc31(0x10000000000000000000000000000000000000000) = EXP vc2f(0x2), vc2d(0xa0)
    0xc32: vc32(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc31(0x10000000000000000000000000000000000000000), vc2b(0x1)
    0xc33: vc33 = AND vc32(0xffffffffffffffffffffffffffffffffffffffff), vc06
    0xc35: vc35 = EQ vc03(0x0), vc33
    0xc37: vc37 = ISZERO vc35
    0xc39: vc39(0xca5) = CONST 
    0xc3c: JUMPI vc39(0xca5), vc35

    Begin block 0xc3d
    prev=[0xbf9], succ=[0x21e9c4, 0x21e984]
    =================================
    0xc3f: vc3f = SLOAD vc03(0x0)
    0xc40: vc40(0x1) = CONST 
    0xc42: vc42 = SLOAD vc40(0x1)
    0xc43: vc43(0x40) = CONST 
    0xc46: vc46 = MLOAD vc43(0x40)
    0xc47: vc47(0xe4) = CONST 
    0xc49: vc49(0x2) = CONST 
    0xc4b: vc4b(0x1000000000000000000000000000000000000000000000000000000000) = EXP vc49(0x2), vc47(0xe4)
    0xc4c: vc4c(0xa1add51) = CONST 
    0xc51: vc51(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL vc4c(0xa1add51), vc4b(0x1000000000000000000000000000000000000000000000000000000000)
    0xc53: MSTORE vc46, vc51(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0xc54: vc54(0x4) = CONST 
    0xc57: vc57 = ADD vc46, vc54(0x4)
    0xc5b: MSTORE vc57, vc42
    0xc5c: vc5c(0x24) = CONST 
    0xc5f: vc5f = ADD vc46, vc5c(0x24)
    0xc62: MSTORE vc5f, vc09(0x7265776172640000000000000000000000000000000000000000000000000000)
    0xc63: vc63 = CALLER 
    0xc64: vc64(0x1) = CONST 
    0xc66: vc66(0xa0) = CONST 
    0xc68: vc68(0x2) = CONST 
    0xc6a: vc6a(0x10000000000000000000000000000000000000000) = EXP vc68(0x2), vc66(0xa0)
    0xc6b: vc6b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc6a(0x10000000000000000000000000000000000000000), vc64(0x1)
    0xc6e: vc6e = AND vc6b(0xffffffffffffffffffffffffffffffffffffffff), vc63
    0xc6f: vc6f(0x44) = CONST 
    0xc72: vc72 = ADD vc46, vc6f(0x44)
    0xc73: MSTORE vc72, vc6e
    0xc75: vc75 = MLOAD vc43(0x40)
    0xc77: vc77 = AND vc3f, vc6b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc79: vc79(0xa1add510) = CONST 
    0xc7f: vc7f(0x64) = CONST 
    0xc83: vc83 = ADD vc7f(0x64), vc46
    0xc85: vc85(0x20) = CONST 
    0xc8d: vc8d = SUB vc46, vc75
    0xc8e: vc8e = ADD vc8d, vc7f(0x64)
    0xc92: vc92(0x61da) = CONST 
    0xc95: vc95 = GAS 
    0xc96: vc96 = SUB vc95, vc92(0x61da)
    0xc97: vc97 = CALL vc96, vc77, vc03(0x0), vc75, vc8e, vc75, vc85(0x20)
    0xc98: vc98 = ISZERO vc97
    0xc99: vc99(0x2) = CONST 
    0x21e924: v21e924 = ISZERO vc98
    0x21e944: v21e944(0x21e9c4) = CONST 
    0x21e964: JUMPI v21e944(0x21e9c4), v21e924

    Begin block 0x21e9c4
    prev=[0xc3d], succ=[0xca5]
    =================================
    0xc9f: vc9f(0x40) = CONST 
    0xca1: vca1 = MLOAD vc9f(0x40)
    0xca2: vca2 = MLOAD vca1
    0x173c6: v173c6(0xca5) = CONST 
    0x173e6: JUMP v173c6(0xca5)

    Begin block 0xca5
    prev=[0xbf9, 0x21e9c4], succ=[0xcab, 0x4e4d3]
    =================================
    0xca5_0x0: vca5_0 = PHI vc37, vca2
    0xca6: vca6 = ISZERO vca5_0
    0xca7: vca7(0x4e4d3) = CONST 
    0xcaa: JUMPI vca7(0x4e4d3), vca6

    Begin block 0xcab
    prev=[0xca5], succ=[0xd2f]
    =================================
    0xcab: vcab(0xd2f) = CONST 
    0xcae: vcae(0x61f) = CONST 
    0xcb1: vcb1_0 = CALLPRIVATE vcae(0x61f), vcab(0xd2f)

    Begin block 0xd2f
    prev=[0xcab], succ=[0x21fd84, 0x21fdc4]
    =================================
    0xd30: vd30(0x1) = CONST 
    0xd32: vd32(0xa0) = CONST 
    0xd34: vd34(0x2) = CONST 
    0xd36: vd36(0x10000000000000000000000000000000000000000) = EXP vd34(0x2), vd32(0xa0)
    0xd37: vd37(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd36(0x10000000000000000000000000000000000000000), vd30(0x1)
    0xd38: vd38 = AND vd37(0xffffffffffffffffffffffffffffffffffffffff), vcb1_0
    0xd39: vd39(0xec2ac54e) = CONST 
    0xd40: vd40(0x0) = CONST 
    0xd42: vd42(0x0) = CONST 
    0xd44: vd44(0x40) = CONST 
    0xd46: vd46 = MLOAD vd44(0x40)
    0xd48: vd48(0xe0) = CONST 
    0xd4a: vd4a(0x2) = CONST 
    0xd4c: vd4c(0x100000000000000000000000000000000000000000000000000000000) = EXP vd4a(0x2), vd48(0xe0)
    0xd4d: vd4d(0xec2ac54e00000000000000000000000000000000000000000000000000000000) = MUL vd4c(0x100000000000000000000000000000000000000000000000000000000), vd39(0xec2ac54e)
    0xd4f: MSTORE vd46, vd4d(0xec2ac54e00000000000000000000000000000000000000000000000000000000)
    0xd50: vd50(0x4) = CONST 
    0xd52: vd52 = ADD vd50(0x4), vd46
    0xd55: vd55(0x1) = CONST 
    0xd57: vd57(0xa0) = CONST 
    0xd59: vd59(0x2) = CONST 
    0xd5b: vd5b(0x10000000000000000000000000000000000000000) = EXP vd59(0x2), vd57(0xa0)
    0xd5c: vd5c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd5b(0x10000000000000000000000000000000000000000), vd55(0x1)
    0xd5d: vd5d = AND vd5c(0xffffffffffffffffffffffffffffffffffffffff), vbff
    0xd5f: MSTORE vd52, vd5d
    0xd60: vd60(0x20) = CONST 
    0xd62: vd62 = ADD vd60(0x20), vd52
    0xd65: MSTORE vd62, vc02
    0xd66: vd66(0x20) = CONST 
    0xd68: vd68 = ADD vd66(0x20), vd62
    0xd6a: vd6a(0x1) = CONST 
    0xd6c: vd6c(0x0) = MUL vd6a(0x1), vd40(0x0)
    0xd6e: MSTORE vd68, vd6c(0x0)
    0xd6f: vd6f(0x20) = CONST 
    0xd71: vd71 = ADD vd6f(0x20), vd68
    0xd74: MSTORE vd71, vd42(0x0)
    0xd75: vd75(0x20) = CONST 
    0xd77: vd77 = ADD vd75(0x20), vd71
    0xd7e: vd7e(0x20) = CONST 
    0xd80: vd80(0x40) = CONST 
    0xd82: vd82 = MLOAD vd80(0x40)
    0xd85: vd85 = SUB vd77, vd82
    0xd87: vd87(0x0) = CONST 
    0xd8a: vd8a(0x61da) = CONST 
    0xd8d: vd8d = GAS 
    0xd8e: vd8e = SUB vd8d, vd8a(0x61da)
    0xd8f: vd8f = CALL vd8e, vd38, vd87(0x0), vd82, vd85, vd82, vd7e(0x20)
    0xd90: vd90 = ISZERO vd8f
    0xd91: vd91(0x2) = CONST 
    0x21fd24: v21fd24 = ISZERO vd90
    0x21fd44: v21fd44(0x21fdc4) = CONST 
    0x21fd64: JUMPI v21fd44(0x21fdc4), v21fd24

    Begin block 0x21fd84
    prev=[0xd2f], succ=[]
    =================================
    0x21fda4: THROW 

    Begin block 0x21fdc4
    prev=[0xd2f], succ=[0xda4, 0x4e566]
    =================================
    0xd97: vd97(0x40) = CONST 
    0xd99: vd99 = MLOAD vd97(0x40)
    0xd9a: vd9a = MLOAD vd99
    0xd9f: vd9f = ISZERO vd9a
    0xda0: vda0(0x4e566) = CONST 
    0xda3: JUMPI vda0(0x4e566), vd9f

    Begin block 0xda4
    prev=[0x21fdc4], succ=[0xbd8e0]
    =================================
    0xda4: vda4(0x4) = CONST 
    0xda7: vda7 = SLOAD vda4(0x4)
    0xda9: vda9 = ADD vc02, vda7
    0xdab: SSTORE vda4(0x4), vda9
    0x19bc6: v19bc6(0xbd8e0) = CONST 
    0x19be6: JUMP v19bc6(0xbd8e0)

    Begin block 0xbd8e0
    prev=[0xda4], succ=[0xf7343]
    =================================
    0xd70fa: vd70fa(0xf7343) = CONST 
    0xd711a: JUMP vd70fa(0xf7343)

    Begin block 0xf7343
    prev=[0xbd8e0], succ=[0x4e4a2]
    =================================
    0xf7349: JUMP vbfa(0x4e4a2)

    Begin block 0x4e4a2
    prev=[0x4e4d3, 0xf7236, 0xf7343], succ=[]
    =================================
    0x4e4a2_0x0: v4e4a2_0 = PHI vc03(0x0), vd9a
    0x4e4a3: v4e4a3(0x40) = CONST 
    0x4e4a6: v4e4a6 = MLOAD v4e4a3(0x40)
    0x4e4a9: MSTORE v4e4a6, v4e4a2_0
    0x4e4aa: v4e4aa = MLOAD v4e4a3(0x40)
    0x4e4ae: v4e4ae = SUB v4e4a6, v4e4aa
    0x4e4af: v4e4af(0x20) = CONST 
    0x4e4b1: v4e4b1 = ADD v4e4af(0x20), v4e4ae
    0x4e4b3: RETURN v4e4aa, v4e4b1

    Begin block 0x4e566
    prev=[0x21fdc4], succ=[0xf7236]
    =================================
    0x67d80: v67d80(0xf7236) = CONST 
    0x67da0: JUMP v67d80(0xf7236)

    Begin block 0xf7236
    prev=[0x4e566], succ=[0x4e4a2]
    =================================
    0xf723c: JUMP vbfa(0x4e4a2)

    Begin block 0x4e4d3
    prev=[0xca5], succ=[0x4e4a2]
    =================================
    0x4e4da: JUMP vbfa(0x4e4a2)

    Begin block 0x21e984
    prev=[0xc3d], succ=[]
    =================================
    0x21e9a4: THROW 

}

function unapprove(address)() public {
    Begin block 0xcb2
    prev=[], succ=[0xbd8af]
    =================================
    0xcb3: vcb3(0x0) = CONST 
    0x17dc6: v17dc6(0xbd8af) = CONST 
    0x17de6: JUMP v17dc6(0xbd8af)

    Begin block 0xbd8af
    prev=[0xcb2], succ=[]
    =================================
    0xbd8b0: vbd8b0(0x40) = CONST 
    0xbd8b3: vbd8b3 = MLOAD vbd8b0(0x40)
    0xbd8b6: MSTORE vbd8b3, vcb3(0x0)
    0xbd8b7: vbd8b7 = MLOAD vbd8b0(0x40)
    0xbd8bb: vbd8bb = SUB vbd8b3, vbd8b7
    0xbd8bc: vbd8bc(0x20) = CONST 
    0xbd8be: vbd8be = ADD vbd8bc(0x20), vbd8bb
    0xbd8c0: RETURN vbd8b7, vbd8be

}

function 0xd0c(vd0carg0, vd0carg1) private {
    Begin block 0xd0c
    prev=[], succ=[0xd1a, 0x134f]
    =================================
    0xd0d: vd0d(0x9) = CONST 
    0xd0f: vd0f = SLOAD vd0d(0x9)
    0xd10: vd10(0x0) = CONST 
    0xd13: vd13 = GASPRICE 
    0xd14: vd14 = GT vd13, vd0f
    0xd15: vd15 = ISZERO vd14
    0xd16: vd16(0x134f) = CONST 
    0xd19: JUMPI vd16(0x134f), vd15

    Begin block 0xd1a
    prev=[0xd0c], succ=[0x4e51e]
    =================================
    0xd1a: vd1a(0x4e51e) = CONST 
    0xd1d: JUMP vd1a(0x4e51e)

    Begin block 0x4e51e
    prev=[0xd1a], succ=[]
    =================================
    0x4e522: RETURNPRIVATE vd0carg1, vd10(0x0)

    Begin block 0x134f
    prev=[0xd0c], succ=[0x229d84, 0x229dc4]
    =================================
    0x1350: v1350(0x40) = CONST 
    0x1353: v1353 = MLOAD v1350(0x40)
    0x1354: v1354(0xc) = CONST 
    0x1356: v1356 = SLOAD v1354(0xc)
    0x1357: v1357(0xf3fef3a300000000000000000000000000000000000000000000000000000000) = CONST 
    0x1379: MSTORE v1353, v1357(0xf3fef3a300000000000000000000000000000000000000000000000000000000)
    0x137a: v137a = ORIGIN 
    0x137b: v137b(0x1) = CONST 
    0x137d: v137d(0xa0) = CONST 
    0x137f: v137f(0x2) = CONST 
    0x1381: v1381(0x10000000000000000000000000000000000000000) = EXP v137f(0x2), v137d(0xa0)
    0x1382: v1382(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1381(0x10000000000000000000000000000000000000000), v137b(0x1)
    0x1385: v1385 = AND v1382(0xffffffffffffffffffffffffffffffffffffffff), v137a
    0x1386: v1386(0x4) = CONST 
    0x1389: v1389 = ADD v1353, v1386(0x4)
    0x138a: MSTORE v1389, v1385
    0x138b: v138b(0x24) = CONST 
    0x138e: v138e = ADD v1353, v138b(0x24)
    0x1391: MSTORE v138e, vd0carg0
    0x1393: v1393 = MLOAD v1350(0x40)
    0x1395: v1395 = AND v1382(0xffffffffffffffffffffffffffffffffffffffff), v1356
    0x1397: v1397(0xf3fef3a3) = CONST 
    0x139d: v139d(0x44) = CONST 
    0x13a1: v13a1 = ADD v139d(0x44), v1353
    0x13a3: v13a3(0x20) = CONST 
    0x13ab: v13ab = SUB v1353, v1393
    0x13ac: v13ac = ADD v13ab, v139d(0x44)
    0x13ae: v13ae(0x0) = CONST 
    0x13b1: v13b1(0x61da) = CONST 
    0x13b4: v13b4 = GAS 
    0x13b5: v13b5 = SUB v13b4, v13b1(0x61da)
    0x13b6: v13b6 = CALL v13b5, v1395, v13ae(0x0), v1393, v13ac, v1393, v13a3(0x20)
    0x13b7: v13b7 = ISZERO v13b6
    0x13b8: v13b8(0x2) = CONST 
    0x229d24: v229d24 = ISZERO v13b7
    0x229d44: v229d44(0x229dc4) = CONST 
    0x229d64: JUMPI v229d44(0x229dc4), v229d24

    Begin block 0x229d84
    prev=[0x134f], succ=[]
    =================================
    0x229da4: THROW 

    Begin block 0x229dc4
    prev=[0x134f], succ=[0x9d592]
    =================================
    0x13be: v13be(0x40) = CONST 
    0x13c0: v13c0 = MLOAD v13be(0x40)
    0x13c1: v13c1 = MLOAD v13c0
    0x13c4: v13c4(0x9d592) = CONST 
    0x13c9: JUMP v13c4(0x9d592)

    Begin block 0x9d592
    prev=[0x229dc4], succ=[]
    =================================
    0x9d596: RETURNPRIVATE vd0carg1, v13c1

}

function 0xf72d0(vf72d0arg0, vf72d0arg1, vf72d0arg2, vf72d0arg3) private {
    Begin block 0xf72d0
    prev=[], succ=[]
    =================================
    0xf72d5: RETURNPRIVATE vf72d0arg3, vf72d0arg0

}

function 0xf731e(vf731earg0, vf731earg1, vf731earg2, vf731earg3) private {
    Begin block 0xf731e
    prev=[], succ=[]
    =================================
    0xf7323: RETURNPRIVATE vf731earg3, vf731earg0

}

