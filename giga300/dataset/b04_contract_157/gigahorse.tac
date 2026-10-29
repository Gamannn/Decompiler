// ---- Gigahorse recovered facts ----
// Contract: b04_contract_157
// Public functions (25):
//   NAME()  [0xa3f4df7e]
//   SYMBOL()  [0xf76f8d78]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   ceoAddress()  [0xa0f8168]
//   collectibleIndexToApproved(uint256)  [0x60d1ce36]
//   collectibleIndexToOwner(uint256)  [0xc61b06ae]
//   cooAddress()  [0xb047fb50]
//   createPromoCollectible(uint256,address,uint256)  [0xad731de7]
//   fallback()  [0x00000000]
//   getCollectible(uint256)  [0x72d99675]
//   implementsERC721()  [0x1051db34]
//   name()  [0x6fdde03]
//   ownerOf(uint256)  [0x6352211e]
//   payout(address)  [0xb7e9c44]
//   priceOf(uint256)  [0xb9186d7d]
//   promoCreatedCount()  [0x5e45546]
//   purchase(uint256)  [0xefef39a1]
//   setCEO(address)  [0x27d7874c]
//   setCOO(address)  [0x2ba73c15]
//   symbol()  [0x95d89b41]
//   takeOwnership(uint256)  [0xb2e6ceeb]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (11 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// Access-guarded functions (2):
//   setCEO(address) guarded by stor0x8_0_19 [owner/access-guarded]
//   setCOO(address) guarded by stor0x8_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x79450]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x69a50: v69a50(0x79450) = CONST 
    0x69a70: JUMPI v69a50(0x79450), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x79e50]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x5e45546) = CONST 
    0x3c: v3c = EQ v37(0x5e45546), v35
    0x6a450: v6a450(0x79e50) = CONST 
    0x6a470: JUMPI v6a450(0x79e50), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x7a850]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0x6ae50: v6ae50(0x7a850) = CONST 
    0x6ae70: JUMPI v6ae50(0x7a850), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x7b250]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x6b850: v6b850(0x7b250) = CONST 
    0x6b870: JUMPI v6b850(0x7b250), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x7bc50]
    =================================
    0x58: v58(0xa0f8168) = CONST 
    0x5d: v5d = EQ v58(0xa0f8168), v35
    0x6c250: v6c250(0x7bc50) = CONST 
    0x6c270: JUMPI v6c250(0x7bc50), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x7c650]
    =================================
    0x63: v63(0xb7e9c44) = CONST 
    0x68: v68 = EQ v63(0xb7e9c44), v35
    0x6cc50: v6cc50(0x7c650) = CONST 
    0x6cc70: JUMPI v6cc50(0x7c650), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x7d050]
    =================================
    0x6e: v6e(0x1051db34) = CONST 
    0x73: v73 = EQ v6e(0x1051db34), v35
    0x6d650: v6d650(0x7d050) = CONST 
    0x6d670: JUMPI v6d650(0x7d050), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x7da50]
    =================================
    0x79: v79(0x18160ddd) = CONST 
    0x7e: v7e = EQ v79(0x18160ddd), v35
    0x6e050: v6e050(0x7da50) = CONST 
    0x6e070: JUMPI v6e050(0x7da50), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x7e450]
    =================================
    0x84: v84(0x23b872dd) = CONST 
    0x89: v89 = EQ v84(0x23b872dd), v35
    0x6ea50: v6ea50(0x7e450) = CONST 
    0x6ea70: JUMPI v6ea50(0x7e450), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x7ee50]
    =================================
    0x8f: v8f(0x27d7874c) = CONST 
    0x94: v94 = EQ v8f(0x27d7874c), v35
    0x6f450: v6f450(0x7ee50) = CONST 
    0x6f470: JUMPI v6f450(0x7ee50), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x7f850]
    =================================
    0x9a: v9a(0x2ba73c15) = CONST 
    0x9f: v9f = EQ v9a(0x2ba73c15), v35
    0x6fe50: v6fe50(0x7f850) = CONST 
    0x6fe70: JUMPI v6fe50(0x7f850), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x80250]
    =================================
    0xa5: va5(0x60d1ce36) = CONST 
    0xaa: vaa = EQ va5(0x60d1ce36), v35
    0x70850: v70850(0x80250) = CONST 
    0x70870: JUMPI v70850(0x80250), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x80c50]
    =================================
    0xb0: vb0(0x6352211e) = CONST 
    0xb5: vb5 = EQ vb0(0x6352211e), v35
    0x71250: v71250(0x80c50) = CONST 
    0x71270: JUMPI v71250(0x80c50), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x81650]
    =================================
    0xbb: vbb(0x70a08231) = CONST 
    0xc0: vc0 = EQ vbb(0x70a08231), v35
    0x71c50: v71c50(0x81650) = CONST 
    0x71c70: JUMPI v71c50(0x81650), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x82050]
    =================================
    0xc6: vc6(0x72d99675) = CONST 
    0xcb: vcb = EQ vc6(0x72d99675), v35
    0x72650: v72650(0x82050) = CONST 
    0x72670: JUMPI v72650(0x82050), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x82a50]
    =================================
    0xd1: vd1(0x95d89b41) = CONST 
    0xd6: vd6 = EQ vd1(0x95d89b41), v35
    0x73050: v73050(0x82a50) = CONST 
    0x73070: JUMPI v73050(0x82a50), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x83450]
    =================================
    0xdc: vdc(0xa3f4df7e) = CONST 
    0xe1: ve1 = EQ vdc(0xa3f4df7e), v35
    0x73a50: v73a50(0x83450) = CONST 
    0x73a70: JUMPI v73a50(0x83450), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x83e50]
    =================================
    0xe7: ve7(0xa9059cbb) = CONST 
    0xec: vec = EQ ve7(0xa9059cbb), v35
    0x74450: v74450(0x83e50) = CONST 
    0x74470: JUMPI v74450(0x83e50), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x84850]
    =================================
    0xf2: vf2(0xad731de7) = CONST 
    0xf7: vf7 = EQ vf2(0xad731de7), v35
    0x74e50: v74e50(0x84850) = CONST 
    0x74e70: JUMPI v74e50(0x84850), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x85250]
    =================================
    0xfd: vfd(0xb047fb50) = CONST 
    0x102: v102 = EQ vfd(0xb047fb50), v35
    0x75850: v75850(0x85250) = CONST 
    0x75870: JUMPI v75850(0x85250), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x85c50]
    =================================
    0x108: v108(0xb2e6ceeb) = CONST 
    0x10d: v10d = EQ v108(0xb2e6ceeb), v35
    0x76250: v76250(0x85c50) = CONST 
    0x76270: JUMPI v76250(0x85c50), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x86650]
    =================================
    0x113: v113(0xb9186d7d) = CONST 
    0x118: v118 = EQ v113(0xb9186d7d), v35
    0x76c50: v76c50(0x86650) = CONST 
    0x76c70: JUMPI v76c50(0x86650), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x87050]
    =================================
    0x11e: v11e(0xc61b06ae) = CONST 
    0x123: v123 = EQ v11e(0xc61b06ae), v35
    0x77650: v77650(0x87050) = CONST 
    0x77670: JUMPI v77650(0x87050), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x87a50]
    =================================
    0x129: v129(0xefef39a1) = CONST 
    0x12e: v12e = EQ v129(0xefef39a1), v35
    0x78050: v78050(0x87a50) = CONST 
    0x78070: JUMPI v78050(0x87a50), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x79450, 0x88450]
    =================================
    0x134: v134(0xf76f8d78) = CONST 
    0x139: v139 = EQ v134(0xf76f8d78), v35
    0x78a50: v78a50(0x88450) = CONST 
    0x78a70: JUMPI v78a50(0x88450), v139

    Begin block 0x79450
    prev=[0x0, 0x133], succ=[]
    =================================
    0x79470: v79470(0x13e) = CONST 
    0x79490: CALLPRIVATE v79470(0x13e)

    Begin block 0x88450
    prev=[0x133], succ=[]
    =================================
    0x88470: v88470(0x851) = CONST 
    0x88490: CALLPRIVATE v88470(0x851)

    Begin block 0x87a50
    prev=[0x128], succ=[]
    =================================
    0x87a70: v87a70(0x839) = CONST 
    0x87a90: CALLPRIVATE v87a70(0x839)

    Begin block 0x87050
    prev=[0x11d], succ=[]
    =================================
    0x87070: v87070(0x7d6) = CONST 
    0x87090: CALLPRIVATE v87070(0x7d6)

    Begin block 0x86650
    prev=[0x112], succ=[]
    =================================
    0x86670: v86670(0x79f) = CONST 
    0x86690: CALLPRIVATE v86670(0x79f)

    Begin block 0x85c50
    prev=[0x107], succ=[]
    =================================
    0x85c70: v85c70(0x77c) = CONST 
    0x85c90: CALLPRIVATE v85c70(0x77c)

    Begin block 0x85250
    prev=[0xfc], succ=[]
    =================================
    0x85270: v85270(0x727) = CONST 
    0x85290: CALLPRIVATE v85270(0x727)

    Begin block 0x84850
    prev=[0xf1], succ=[]
    =================================
    0x84870: v84870(0x6dc) = CONST 
    0x84890: CALLPRIVATE v84870(0x6dc)

    Begin block 0x83e50
    prev=[0xe6], succ=[]
    =================================
    0x83e70: v83e70(0x69a) = CONST 
    0x83e90: CALLPRIVATE v83e70(0x69a)

    Begin block 0x83450
    prev=[0xdb], succ=[]
    =================================
    0x83470: v83470(0x60c) = CONST 
    0x83490: CALLPRIVATE v83470(0x60c)

    Begin block 0x82a50
    prev=[0xd0], succ=[]
    =================================
    0x82a70: v82a70(0x57e) = CONST 
    0x82a90: CALLPRIVATE v82a70(0x57e)

    Begin block 0x82050
    prev=[0xc5], succ=[]
    =================================
    0x82070: v82070(0x506) = CONST 
    0x82090: CALLPRIVATE v82070(0x506)

    Begin block 0x81650
    prev=[0xba], succ=[]
    =================================
    0x81670: v81670(0x4b9) = CONST 
    0x81690: CALLPRIVATE v81670(0x4b9)

    Begin block 0x80c50
    prev=[0xaf], succ=[]
    =================================
    0x80c70: v80c70(0x456) = CONST 
    0x80c90: CALLPRIVATE v80c70(0x456)

    Begin block 0x80250
    prev=[0xa4], succ=[]
    =================================
    0x80270: v80270(0x3f3) = CONST 
    0x80290: CALLPRIVATE v80270(0x3f3)

    Begin block 0x7f850
    prev=[0x99], succ=[]
    =================================
    0x7f870: v7f870(0x3ba) = CONST 
    0x7f890: CALLPRIVATE v7f870(0x3ba)

    Begin block 0x7ee50
    prev=[0x8e], succ=[]
    =================================
    0x7ee70: v7ee70(0x381) = CONST 
    0x7ee90: CALLPRIVATE v7ee70(0x381)

    Begin block 0x7e450
    prev=[0x83], succ=[]
    =================================
    0x7e470: v7e470(0x320) = CONST 
    0x7e490: CALLPRIVATE v7e470(0x320)

    Begin block 0x7da50
    prev=[0x78], succ=[]
    =================================
    0x7da70: v7da70(0x2f7) = CONST 
    0x7da90: CALLPRIVATE v7da70(0x2f7)

    Begin block 0x7d050
    prev=[0x6d], succ=[]
    =================================
    0x7d070: v7d070(0x2ca) = CONST 
    0x7d090: CALLPRIVATE v7d070(0x2ca)

    Begin block 0x7c650
    prev=[0x62], succ=[]
    =================================
    0x7c670: v7c670(0x291) = CONST 
    0x7c690: CALLPRIVATE v7c670(0x291)

    Begin block 0x7bc50
    prev=[0x57], succ=[]
    =================================
    0x7bc70: v7bc70(0x23c) = CONST 
    0x7bc90: CALLPRIVATE v7bc70(0x23c)

    Begin block 0x7b250
    prev=[0x4c], succ=[]
    =================================
    0x7b270: v7b270(0x1fa) = CONST 
    0x7b290: CALLPRIVATE v7b270(0x1fa)

    Begin block 0x7a850
    prev=[0x41], succ=[]
    =================================
    0x7a870: v7a870(0x16c) = CONST 
    0x7a890: CALLPRIVATE v7a870(0x16c)

    Begin block 0x79e50
    prev=[0xd], succ=[]
    =================================
    0x79e70: v79e70(0x143) = CONST 
    0x79e90: CALLPRIVATE v79e70(0x143)

}

function 0x110c(v110carg0, v110carg1) private {
    Begin block 0x110c
    prev=[], succ=[0x1151]
    =================================
    0x110d: v110d(0x0) = CONST 
    0x1110: v1110 = CALLER 
    0x1113: v1113(0x4) = CONST 
    0x1115: v1115(0x0) = CONST 
    0x1119: MSTORE v1115(0x0), v110carg0
    0x111a: v111a(0x20) = CONST 
    0x111c: v111c(0x20) = ADD v111a(0x20), v1115(0x0)
    0x111f: MSTORE v111c(0x20), v1113(0x4)
    0x1120: v1120(0x20) = CONST 
    0x1122: v1122(0x40) = ADD v1120(0x20), v111c(0x20)
    0x1123: v1123(0x0) = CONST 
    0x1125: v1125 = SHA3 v1123(0x0), v1122(0x40)
    0x1126: v1126(0x0) = CONST 
    0x1129: v1129 = SLOAD v1125
    0x112b: v112b(0x100) = CONST 
    0x112e: v112e(0x1) = EXP v112b(0x100), v1126(0x0)
    0x1130: v1130 = DIV v1129, v112e(0x1)
    0x1131: v1131(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1146: v1146 = AND v1131(0xffffffffffffffffffffffffffffffffffffffff), v1130
    0x1149: v1149(0x1151) = CONST 
    0x114d: v114d(0x171d) = CONST 
    0x1150: v1150_0 = CALLPRIVATE v114d(0x171d), v1110, v1149(0x1151)

    Begin block 0x1151
    prev=[0x110c], succ=[0x1158, 0x115c]
    =================================
    0x1152: v1152 = ISZERO v1150_0
    0x1153: v1153 = ISZERO v1152
    0x1154: v1154(0x115c) = CONST 
    0x1157: JUMPI v1154(0x115c), v1153

    Begin block 0x1158
    prev=[0x1151], succ=[]
    =================================
    0x1158: v1158(0x0) = CONST 
    0x115b: REVERT v1158(0x0), v1158(0x0)

    Begin block 0x115c
    prev=[0x1151], succ=[0x1166]
    =================================
    0x115d: v115d(0x1166) = CONST 
    0x1162: v1162(0x16b1) = CONST 
    0x1165: v1165_0 = CALLPRIVATE v1162(0x16b1), v110carg0, v1110, v115d(0x1166)

    Begin block 0x1166
    prev=[0x115c], succ=[0x116d, 0x1171]
    =================================
    0x1167: v1167 = ISZERO v1165_0
    0x1168: v1168 = ISZERO v1167
    0x1169: v1169(0x1171) = CONST 
    0x116c: JUMPI v1169(0x1171), v1168

    Begin block 0x116d
    prev=[0x1166], succ=[]
    =================================
    0x116d: v116d(0x0) = CONST 
    0x1170: REVERT v116d(0x0), v116d(0x0)

    Begin block 0x1171
    prev=[0x1166], succ=[0x117c]
    =================================
    0x1172: v1172(0x117c) = CONST 
    0x1178: v1178(0x1756) = CONST 
    0x117b: CALLPRIVATE v1178(0x1756), v110carg0, v1110, v1146, v1172(0x117c)

    Begin block 0x117c
    prev=[0x1171], succ=[]
    =================================
    0x1180: RETURNPRIVATE v110carg1

}

function 0x1181(v1181arg0, v1181arg1) private {
    Begin block 0x1181
    prev=[], succ=[0x11a3, 0x2b74c]
    =================================
    0x1182: v1182(0x0) = CONST 
    0x1184: v1184(0x7) = CONST 
    0x1186: v1186(0x0) = CONST 
    0x118a: MSTORE v1186(0x0), v1181arg0
    0x118b: v118b(0x20) = CONST 
    0x118d: v118d(0x20) = ADD v118b(0x20), v1186(0x0)
    0x1190: MSTORE v118d(0x20), v1184(0x7)
    0x1191: v1191(0x20) = CONST 
    0x1193: v1193(0x40) = ADD v1191(0x20), v118d(0x20)
    0x1194: v1194(0x0) = CONST 
    0x1196: v1196 = SHA3 v1194(0x0), v1193(0x40)
    0x1197: v1197 = SLOAD v1196
    0x119a: v119a(0x0) = CONST 
    0x119d: v119d = EQ v1197, v119a(0x0)
    0x119e: v119e = ISZERO v119d
    0x119f: v119f(0x2b74c) = CONST 
    0x11a2: JUMPI v119f(0x2b74c), v119e

    Begin block 0x11a3
    prev=[0x1181], succ=[0x2b7de]
    =================================
    0x11a3: v11a3(0x1) = CONST 
    0x11a5: v11a5 = SLOAD v11a3(0x1)
    0xc112: vc112(0x2b7de) = CONST 
    0xc132: JUMP vc112(0x2b7de)

    Begin block 0x2b7de
    prev=[0x11a3], succ=[]
    =================================
    0x2b7e2: RETURNPRIVATE v1181arg1, v11a5

    Begin block 0x2b74c
    prev=[0x1181], succ=[]
    =================================
    0x2b750: RETURNPRIVATE v1181arg1, v1197

}

function 0x11e0(v11e0arg0, v11e0arg1) private {
    Begin block 0x11e0
    prev=[], succ=[0x1241, 0x1250]
    =================================
    0x11e1: v11e1(0x0) = CONST 
    0x11e4: v11e4(0x0) = CONST 
    0x11e7: v11e7(0x0) = CONST 
    0x11e9: v11e9(0x4) = CONST 
    0x11eb: v11eb(0x0) = CONST 
    0x11ef: MSTORE v11eb(0x0), v11e0arg0
    0x11f0: v11f0(0x20) = CONST 
    0x11f2: v11f2(0x20) = ADD v11f0(0x20), v11eb(0x0)
    0x11f5: MSTORE v11f2(0x20), v11e9(0x4)
    0x11f6: v11f6(0x20) = CONST 
    0x11f8: v11f8(0x40) = ADD v11f6(0x20), v11f2(0x20)
    0x11f9: v11f9(0x0) = CONST 
    0x11fb: v11fb = SHA3 v11f9(0x0), v11f8(0x40)
    0x11fc: v11fc(0x0) = CONST 
    0x11ff: v11ff = SLOAD v11fb
    0x1201: v1201(0x100) = CONST 
    0x1204: v1204(0x1) = EXP v1201(0x100), v11fc(0x0)
    0x1206: v1206 = DIV v11ff, v1204(0x1)
    0x1207: v1207(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121c: v121c = AND v1207(0xffffffffffffffffffffffffffffffffffffffff), v1206
    0x121f: v121f = CALLER 
    0x1222: v1222(0x7) = CONST 
    0x1224: v1224(0x0) = CONST 
    0x1228: MSTORE v1224(0x0), v11e0arg0
    0x1229: v1229(0x20) = CONST 
    0x122b: v122b(0x20) = ADD v1229(0x20), v1224(0x0)
    0x122e: MSTORE v122b(0x20), v1222(0x7)
    0x122f: v122f(0x20) = CONST 
    0x1231: v1231(0x40) = ADD v122f(0x20), v122b(0x20)
    0x1232: v1232(0x0) = CONST 
    0x1234: v1234 = SHA3 v1232(0x0), v1231(0x40)
    0x1235: v1235 = SLOAD v1234
    0x1238: v1238(0x0) = CONST 
    0x123b: v123b = EQ v1235, v1238(0x0)
    0x123c: v123c = ISZERO v123b
    0x123d: v123d(0x1250) = CONST 
    0x1240: JUMPI v123d(0x1250), v123c

    Begin block 0x1241
    prev=[0x11e0], succ=[0x124f]
    =================================
    0x1241: v1241(0x1) = CONST 
    0x1243: v1243 = SLOAD v1241(0x1)
    0x1246: v1246(0x124f) = CONST 
    0x124b: v124b(0x19ae) = CONST 
    0x124e: CALLPRIVATE v124b(0x19ae), v1243, v11e0arg0, v1246(0x124f)

    Begin block 0x124f
    prev=[0x1241], succ=[0x1250]
    =================================
    0xcb12: vcb12(0x1250) = CONST 
    0xcb32: JUMP vcb12(0x1250)

    Begin block 0x1250
    prev=[0x11e0, 0x124f], succ=[0x1259]
    =================================
    0x1251: v1251(0x1259) = CONST 
    0x1255: v1255(0x171d) = CONST 
    0x1258: v1258_0 = CALLPRIVATE v1255(0x171d), v121f, v1251(0x1259)

    Begin block 0x1259
    prev=[0x1250], succ=[0x1260, 0x1264]
    =================================
    0x125a: v125a = ISZERO v1258_0
    0x125b: v125b = ISZERO v125a
    0x125c: v125c(0x1264) = CONST 
    0x125f: JUMPI v125c(0x1264), v125b

    Begin block 0x1260
    prev=[0x1259], succ=[]
    =================================
    0x1260: v1260(0x0) = CONST 
    0x1263: REVERT v1260(0x0), v1260(0x0)

    Begin block 0x1264
    prev=[0x1259], succ=[0x126f, 0x1273]
    =================================
    0x1264_0x2: v1264_2 = PHI v1235, v1243
    0x1266: v1266 = CALLVALUE 
    0x1267: v1267 = LT v1266, v1264_2
    0x1268: v1268 = ISZERO v1267
    0x1269: v1269 = ISZERO v1268
    0x126a: v126a = ISZERO v1269
    0x126b: v126b(0x1273) = CONST 
    0x126e: JUMPI v126b(0x1273), v126a

    Begin block 0x126f
    prev=[0x1264], succ=[]
    =================================
    0x126f: v126f(0x0) = CONST 
    0x1272: REVERT v126f(0x0), v126f(0x0)

    Begin block 0x1273
    prev=[0x1264], succ=[0x1281]
    =================================
    0x1273_0x2: v1273_2 = PHI v1235, v1243
    0x1274: v1274(0x1288) = CONST 
    0x1277: v1277(0x1281) = CONST 
    0x127b: v127b(0x5e) = CONST 
    0x127d: v127d(0x1958) = CONST 
    0x1280: v1280_0 = CALLPRIVATE v127d(0x1958), v127b(0x5e), v1273_2, v1277(0x1281)

    Begin block 0x1281
    prev=[0x1273], succ=[0x1288]
    =================================
    0x1282: v1282(0x64) = CONST 
    0x1284: v1284(0x1993) = CONST 
    0x1287: v1287_0 = CALLPRIVATE v1284(0x1993), v1282(0x64), v1280_0, v1274(0x1288)

    Begin block 0x1288
    prev=[0x1281], succ=[0x1a24]
    =================================
    0x128b: v128b(0x1294) = CONST 
    0x128e: v128e = CALLVALUE 
    0x1290: v1290(0x1a24) = CONST 
    0x1293: JUMP v1290(0x1a24)

    Begin block 0x1a24
    prev=[0x1288], succ=[0x1a31, 0x1a32]
    =================================
    0x1a24_0x0: v1a24_0 = PHI v1235, v1243
    0x1a25: v1a25(0x0) = CONST 
    0x1a29: v1a29 = GT v1a24_0, v128e
    0x1a2a: v1a2a = ISZERO v1a29
    0x1a2b: v1a2b = ISZERO v1a2a
    0x1a2c: v1a2c = ISZERO v1a2b
    0x1a2d: v1a2d(0x1a32) = CONST 
    0x1a30: JUMPI v1a2d(0x1a32), v1a2c

    Begin block 0x1a31
    prev=[0x1a24], succ=[]
    =================================
    0x1a31: THROW 

    Begin block 0x1a32
    prev=[0x1a24], succ=[0x1294]
    =================================
    0x1a32_0x1: v1a32_1 = PHI v1235, v1243
    0x1a35: v1a35 = SUB v128e, v1a32_1
    0x1a3c: JUMP v128b(0x1294)

    Begin block 0x1294
    prev=[0x1a32], succ=[0x12a1, 0x12d1]
    =================================
    0x1294_0x3: v1294_3 = PHI v1235, v1243
    0x1297: v1297(0x2) = CONST 
    0x1299: v1299 = SLOAD v1297(0x2)
    0x129b: v129b = LT v1294_3, v1299
    0x129c: v129c = ISZERO v129b
    0x129d: v129d(0x12d1) = CONST 
    0x12a0: JUMPI v129d(0x12d1), v129c

    Begin block 0x12a1
    prev=[0x1294], succ=[0x12ae]
    =================================
    0x12a1: v12a1(0x12b5) = CONST 
    0x12a1_0x2: v12a1_2 = PHI v1235, v1243
    0x12a4: v12a4(0x12ae) = CONST 
    0x12a8: v12a8(0xc8) = CONST 
    0x12aa: v12aa(0x1958) = CONST 
    0x12ad: v12ad_0 = CALLPRIVATE v12aa(0x1958), v12a8(0xc8), v12a1_2, v12a4(0x12ae)

    Begin block 0x12ae
    prev=[0x12a1], succ=[0x12b5]
    =================================
    0x12af: v12af(0x5e) = CONST 
    0x12b1: v12b1(0x1993) = CONST 
    0x12b4: v12b4_0 = CALLPRIVATE v12b1(0x1993), v12af(0x5e), v12ad_0, v12a1(0x12b5)

    Begin block 0x12b5
    prev=[0x12ae], succ=[0x133a]
    =================================
    0x12b6: v12b6(0x7) = CONST 
    0x12b8: v12b8(0x0) = CONST 
    0x12bc: MSTORE v12b8(0x0), v11e0arg0
    0x12bd: v12bd(0x20) = CONST 
    0x12bf: v12bf(0x20) = ADD v12bd(0x20), v12b8(0x0)
    0x12c2: MSTORE v12bf(0x20), v12b6(0x7)
    0x12c3: v12c3(0x20) = CONST 
    0x12c5: v12c5(0x40) = ADD v12c3(0x20), v12bf(0x20)
    0x12c6: v12c6(0x0) = CONST 
    0x12c8: v12c8 = SHA3 v12c6(0x0), v12c5(0x40)
    0x12cb: SSTORE v12c8, v12b4_0
    0x12cd: v12cd(0x133a) = CONST 
    0x12d0: JUMP v12cd(0x133a)

    Begin block 0x133a
    prev=[0x12b5, 0x1339], succ=[0x1345]
    =================================
    0x133b: v133b(0x1345) = CONST 
    0x1341: v1341(0x1756) = CONST 
    0x1344: CALLPRIVATE v1341(0x1756), v11e0arg0, v121f, v121c, v133b(0x1345)

    Begin block 0x1345
    prev=[0x133a], succ=[0x143e, 0x1470]
    =================================
    0x1345_0x2: v1345_2 = PHI v1235, v1243
    0x1346: v1346(0x366e81d6675b75f581d1b7b428bc717efb1fa8b4bb542c1d26e15a1bc770baad) = CONST 
    0x1369: v1369(0x7) = CONST 
    0x136b: v136b(0x0) = CONST 
    0x136f: MSTORE v136b(0x0), v11e0arg0
    0x1370: v1370(0x20) = CONST 
    0x1372: v1372(0x20) = ADD v1370(0x20), v136b(0x0)
    0x1375: MSTORE v1372(0x20), v1369(0x7)
    0x1376: v1376(0x20) = CONST 
    0x1378: v1378(0x40) = ADD v1376(0x20), v1372(0x20)
    0x1379: v1379(0x0) = CONST 
    0x137b: v137b = SHA3 v1379(0x0), v1378(0x40)
    0x137c: v137c = SLOAD v137b
    0x137f: v137f(0x40) = CONST 
    0x1381: v1381 = MLOAD v137f(0x40)
    0x1385: MSTORE v1381, v11e0arg0
    0x1386: v1386(0x20) = CONST 
    0x1388: v1388 = ADD v1386(0x20), v1381
    0x138b: MSTORE v1388, v1345_2
    0x138c: v138c(0x20) = CONST 
    0x138e: v138e = ADD v138c(0x20), v1388
    0x1391: MSTORE v138e, v137c
    0x1392: v1392(0x20) = CONST 
    0x1394: v1394 = ADD v1392(0x20), v138e
    0x1396: v1396(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ab: v13ab = AND v1396(0xffffffffffffffffffffffffffffffffffffffff), v121c
    0x13ac: v13ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c1: v13c1 = AND v13ac(0xffffffffffffffffffffffffffffffffffffffff), v13ab
    0x13c3: MSTORE v1394, v13c1
    0x13c4: v13c4(0x20) = CONST 
    0x13c6: v13c6 = ADD v13c4(0x20), v1394
    0x13c8: v13c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13dd: v13dd = AND v13c8(0xffffffffffffffffffffffffffffffffffffffff), v121f
    0x13de: v13de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f3: v13f3 = AND v13de(0xffffffffffffffffffffffffffffffffffffffff), v13dd
    0x13f5: MSTORE v13c6, v13f3
    0x13f6: v13f6(0x20) = CONST 
    0x13f8: v13f8 = ADD v13f6(0x20), v13c6
    0x1400: v1400(0x40) = CONST 
    0x1402: v1402 = MLOAD v1400(0x40)
    0x1405: v1405 = SUB v13f8, v1402
    0x1407: LOG1 v1402, v1405, v1346(0x366e81d6675b75f581d1b7b428bc717efb1fa8b4bb542c1d26e15a1bc770baad)
    0x1408: v1408 = ADDRESS 
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v1408
    0x1420: v1420(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1435: v1435 = AND v1420(0xffffffffffffffffffffffffffffffffffffffff), v121c
    0x1436: v1436 = EQ v1435, v141e
    0x1437: v1437 = ISZERO v1436
    0x1439: v1439 = ISZERO v1437
    0x143a: v143a(0x1470) = CONST 
    0x143d: JUMPI v143a(0x1470), v1439

    Begin block 0x143e
    prev=[0x1345], succ=[0x1470]
    =================================
    0x143f: v143f(0x0) = CONST 
    0x1441: v1441(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1456: v1456(0x0) = AND v1441(0xffffffffffffffffffffffffffffffffffffffff), v143f(0x0)
    0x1458: v1458(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146d: v146d = AND v1458(0xffffffffffffffffffffffffffffffffffffffff), v121c
    0x146e: v146e = EQ v146d, v1456(0x0)
    0x146f: v146f = ISZERO v146e
    0xe912: ve912(0x1470) = CONST 
    0xe932: JUMP ve912(0x1470)

    Begin block 0x1470
    prev=[0x1345, 0x143e], succ=[0x1476, 0x14b6]
    =================================
    0x1470_0x0: v1470_0 = PHI v1437, v146f
    0x1471: v1471 = ISZERO v1470_0
    0x1472: v1472(0x14b6) = CONST 
    0x1475: JUMPI v1472(0x14b6), v1471

    Begin block 0x1476
    prev=[0x1470], succ=[0x14b1, 0x14b5]
    =================================
    0x1477: v1477(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148c: v148c = AND v1477(0xffffffffffffffffffffffffffffffffffffffff), v121c
    0x148d: v148d(0x8fc) = CONST 
    0x1493: v1493 = ISZERO v1287_0
    0x1494: v1494 = MUL v1493, v148d(0x8fc)
    0x1496: v1496(0x40) = CONST 
    0x1498: v1498 = MLOAD v1496(0x40)
    0x1499: v1499(0x0) = CONST 
    0x149b: v149b(0x40) = CONST 
    0x149d: v149d = MLOAD v149b(0x40)
    0x14a0: v14a0 = SUB v1498, v149d
    0x14a5: v14a5 = CALL v1494, v148c, v1287_0, v149d, v14a0, v149d, v1499(0x0)
    0x14ab: v14ab = ISZERO v14a5
    0x14ac: v14ac = ISZERO v14ab
    0x14ad: v14ad(0x14b5) = CONST 
    0x14b0: JUMPI v14ad(0x14b5), v14ac

    Begin block 0x14b1
    prev=[0x1476], succ=[]
    =================================
    0x14b1: v14b1(0x0) = CONST 
    0x14b4: REVERT v14b1(0x0), v14b1(0x0)

    Begin block 0x14b5
    prev=[0x1476], succ=[0x14b6]
    =================================
    0xf312: vf312(0x14b6) = CONST 
    0xf332: JUMP vf312(0x14b6)

    Begin block 0x14b6
    prev=[0x1470, 0x14b5], succ=[0x14f2, 0x14f6]
    =================================
    0x14b7: v14b7 = CALLER 
    0x14b8: v14b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14cd: v14cd = AND v14b8(0xffffffffffffffffffffffffffffffffffffffff), v14b7
    0x14ce: v14ce(0x8fc) = CONST 
    0x14d4: v14d4 = ISZERO v1a35
    0x14d5: v14d5 = MUL v14d4, v14ce(0x8fc)
    0x14d7: v14d7(0x40) = CONST 
    0x14d9: v14d9 = MLOAD v14d7(0x40)
    0x14da: v14da(0x0) = CONST 
    0x14dc: v14dc(0x40) = CONST 
    0x14de: v14de = MLOAD v14dc(0x40)
    0x14e1: v14e1 = SUB v14d9, v14de
    0x14e6: v14e6 = CALL v14d5, v14cd, v1a35, v14de, v14e1, v14de, v14da(0x0)
    0x14ec: v14ec = ISZERO v14e6
    0x14ed: v14ed = ISZERO v14ec
    0x14ee: v14ee(0x14f6) = CONST 
    0x14f1: JUMPI v14ee(0x14f6), v14ed

    Begin block 0x14f2
    prev=[0x14b6], succ=[]
    =================================
    0x14f2: v14f2(0x0) = CONST 
    0x14f5: REVERT v14f2(0x0), v14f2(0x0)

    Begin block 0x14f6
    prev=[0x14b6], succ=[]
    =================================
    0x14fd: RETURNPRIVATE v11e0arg1

    Begin block 0x12d1
    prev=[0x1294], succ=[0x12dc, 0x130c]
    =================================
    0x12d1_0x2: v12d1_2 = PHI v1235, v1243
    0x12d2: v12d2(0x3) = CONST 
    0x12d4: v12d4 = SLOAD v12d2(0x3)
    0x12d6: v12d6 = LT v12d1_2, v12d4
    0x12d7: v12d7 = ISZERO v12d6
    0x12d8: v12d8(0x130c) = CONST 
    0x12db: JUMPI v12d8(0x130c), v12d7

    Begin block 0x12dc
    prev=[0x12d1], succ=[0x12e9]
    =================================
    0x12dc: v12dc(0x12f0) = CONST 
    0x12dc_0x2: v12dc_2 = PHI v1235, v1243
    0x12df: v12df(0x12e9) = CONST 
    0x12e3: v12e3(0x78) = CONST 
    0x12e5: v12e5(0x1958) = CONST 
    0x12e8: v12e8_0 = CALLPRIVATE v12e5(0x1958), v12e3(0x78), v12dc_2, v12df(0x12e9)

    Begin block 0x12e9
    prev=[0x12dc], succ=[0x12f0]
    =================================
    0x12ea: v12ea(0x5e) = CONST 
    0x12ec: v12ec(0x1993) = CONST 
    0x12ef: v12ef_0 = CALLPRIVATE v12ec(0x1993), v12ea(0x5e), v12e8_0, v12dc(0x12f0)

    Begin block 0x12f0
    prev=[0x12e9], succ=[0x1339]
    =================================
    0x12f1: v12f1(0x7) = CONST 
    0x12f3: v12f3(0x0) = CONST 
    0x12f7: MSTORE v12f3(0x0), v11e0arg0
    0x12f8: v12f8(0x20) = CONST 
    0x12fa: v12fa(0x20) = ADD v12f8(0x20), v12f3(0x0)
    0x12fd: MSTORE v12fa(0x20), v12f1(0x7)
    0x12fe: v12fe(0x20) = CONST 
    0x1300: v1300(0x40) = ADD v12fe(0x20), v12fa(0x20)
    0x1301: v1301(0x0) = CONST 
    0x1303: v1303 = SHA3 v1301(0x0), v1300(0x40)
    0x1306: SSTORE v1303, v12ef_0
    0x1308: v1308(0x1339) = CONST 
    0x130b: JUMP v1308(0x1339)

    Begin block 0x1339
    prev=[0x12f0, 0x1321], succ=[0x133a]
    =================================
    0xdf12: vdf12(0x133a) = CONST 
    0xdf32: JUMP vdf12(0x133a)

    Begin block 0x130c
    prev=[0x12d1], succ=[0x131a]
    =================================
    0x130c_0x2: v130c_2 = PHI v1235, v1243
    0x130d: v130d(0x1321) = CONST 
    0x1310: v1310(0x131a) = CONST 
    0x1314: v1314(0x73) = CONST 
    0x1316: v1316(0x1958) = CONST 
    0x1319: v1319_0 = CALLPRIVATE v1316(0x1958), v1314(0x73), v130c_2, v1310(0x131a)

    Begin block 0x131a
    prev=[0x130c], succ=[0x1321]
    =================================
    0x131b: v131b(0x5e) = CONST 
    0x131d: v131d(0x1993) = CONST 
    0x1320: v1320_0 = CALLPRIVATE v131d(0x1993), v131b(0x5e), v1319_0, v130d(0x1321)

    Begin block 0x1321
    prev=[0x131a], succ=[0x1339]
    =================================
    0x1322: v1322(0x7) = CONST 
    0x1324: v1324(0x0) = CONST 
    0x1328: MSTORE v1324(0x0), v11e0arg0
    0x1329: v1329(0x20) = CONST 
    0x132b: v132b(0x20) = ADD v1329(0x20), v1324(0x0)
    0x132e: MSTORE v132b(0x20), v1322(0x7)
    0x132f: v132f(0x20) = CONST 
    0x1331: v1331(0x40) = ADD v132f(0x20), v132b(0x20)
    0x1332: v1332(0x0) = CONST 
    0x1334: v1334 = SHA3 v1332(0x0), v1331(0x40)
    0x1337: SSTORE v1334, v1320_0
    0xd512: vd512(0x1339) = CONST 
    0xd532: JUMP vd512(0x1339)

}

function fallback()() public {
    Begin block 0x13e
    prev=[], succ=[]
    =================================
    0x13f: v13f(0x0) = CONST 
    0x142: REVERT v13f(0x0), v13f(0x0)

}

function promoCreatedCount()() public {
    Begin block 0x143
    prev=[], succ=[0x14a, 0x14e]
    =================================
    0x144: v144 = CALLVALUE 
    0x145: v145 = ISZERO v144
    0x146: v146(0x14e) = CONST 
    0x149: JUMPI v146(0x14e), v145

    Begin block 0x14a
    prev=[0x143], succ=[]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14d: REVERT v14a(0x0), v14a(0x0)

    Begin block 0x14e
    prev=[0x143], succ=[0x8df]
    =================================
    0x14f: v14f(0x156) = CONST 
    0x152: v152(0x8df) = CONST 
    0x155: JUMP v152(0x8df)

    Begin block 0x8df
    prev=[0x14e], succ=[0x156]
    =================================
    0x8e0: v8e0(0xa) = CONST 
    0x8e2: v8e2 = SLOAD v8e0(0xa)
    0x8e4: JUMP v14f(0x156)

    Begin block 0x156
    prev=[0x8df], succ=[]
    =================================
    0x157: v157(0x40) = CONST 
    0x159: v159 = MLOAD v157(0x40)
    0x15d: MSTORE v159, v8e2
    0x15e: v15e(0x20) = CONST 
    0x160: v160 = ADD v15e(0x20), v159
    0x164: v164(0x40) = CONST 
    0x166: v166 = MLOAD v164(0x40)
    0x169: v169 = SUB v160, v166
    0x16b: RETURN v166, v169

}

function 0x1537(v1537arg0, v1537arg1, v1537arg2) private {
    Begin block 0x1537
    prev=[], succ=[]
    =================================
    0x1538: v1538(0x0) = CONST 
    0x153a: v153a(0x4) = CONST 
    0x153c: v153c(0x0) = CONST 
    0x1540: MSTORE v153c(0x0), v1537arg0
    0x1541: v1541(0x20) = CONST 
    0x1543: v1543(0x20) = ADD v1541(0x20), v153c(0x0)
    0x1546: MSTORE v1543(0x20), v153a(0x4)
    0x1547: v1547(0x20) = CONST 
    0x1549: v1549(0x40) = ADD v1547(0x20), v1543(0x20)
    0x154a: v154a(0x0) = CONST 
    0x154c: v154c = SHA3 v154a(0x0), v1549(0x40)
    0x154d: v154d(0x0) = CONST 
    0x1550: v1550 = SLOAD v154c
    0x1552: v1552(0x100) = CONST 
    0x1555: v1555(0x1) = EXP v1552(0x100), v154d(0x0)
    0x1557: v1557 = DIV v1550, v1555(0x1)
    0x1558: v1558(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x156d: v156d = AND v1558(0xffffffffffffffffffffffffffffffffffffffff), v1557
    0x156e: v156e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1583: v1583 = AND v156e(0xffffffffffffffffffffffffffffffffffffffff), v156d
    0x1585: v1585(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159a: v159a = AND v1585(0xffffffffffffffffffffffffffffffffffffffff), v1537arg1
    0x159b: v159b = EQ v159a, v1583
    0x15a2: RETURNPRIVATE v1537arg2, v159b

}

function 0x15a3(v15a3arg0, v15a3arg1) private {
    Begin block 0x15a3
    prev=[], succ=[0x15d9, 0x1656]
    =================================
    0x15a4: v15a4(0x0) = CONST 
    0x15a6: v15a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15bb: v15bb(0x0) = AND v15a6(0xffffffffffffffffffffffffffffffffffffffff), v15a4(0x0)
    0x15bd: v15bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d2: v15d2 = AND v15bd(0xffffffffffffffffffffffffffffffffffffffff), v15a3arg0
    0x15d3: v15d3 = EQ v15d2, v15bb(0x0)
    0x15d4: v15d4 = ISZERO v15d3
    0x15d5: v15d5(0x1656) = CONST 
    0x15d8: JUMPI v15d5(0x1656), v15d4

    Begin block 0x15d9
    prev=[0x15a3], succ=[0x164d, 0x1651]
    =================================
    0x15d9: v15d9(0x8) = CONST 
    0x15db: v15db(0x0) = CONST 
    0x15de: v15de = SLOAD v15d9(0x8)
    0x15e0: v15e0(0x100) = CONST 
    0x15e3: v15e3(0x1) = EXP v15e0(0x100), v15db(0x0)
    0x15e5: v15e5 = DIV v15de, v15e3(0x1)
    0x15e6: v15e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15fb: v15fb = AND v15e6(0xffffffffffffffffffffffffffffffffffffffff), v15e5
    0x15fc: v15fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1611: v1611 = AND v15fc(0xffffffffffffffffffffffffffffffffffffffff), v15fb
    0x1612: v1612(0x8fc) = CONST 
    0x1615: v1615 = ADDRESS 
    0x1616: v1616(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162b: v162b = AND v1616(0xffffffffffffffffffffffffffffffffffffffff), v1615
    0x162c: v162c = BALANCE v162b
    0x162f: v162f = ISZERO v162c
    0x1630: v1630 = MUL v162f, v1612(0x8fc)
    0x1632: v1632(0x40) = CONST 
    0x1634: v1634 = MLOAD v1632(0x40)
    0x1635: v1635(0x0) = CONST 
    0x1637: v1637(0x40) = CONST 
    0x1639: v1639 = MLOAD v1637(0x40)
    0x163c: v163c = SUB v1634, v1639
    0x1641: v1641 = CALL v1630, v1611, v162c, v1639, v163c, v1639, v1635(0x0)
    0x1647: v1647 = ISZERO v1641
    0x1648: v1648 = ISZERO v1647
    0x1649: v1649(0x1651) = CONST 
    0x164c: JUMPI v1649(0x1651), v1648

    Begin block 0x164d
    prev=[0x15d9], succ=[]
    =================================
    0x164d: v164d(0x0) = CONST 
    0x1650: REVERT v164d(0x0), v164d(0x0)

    Begin block 0x1651
    prev=[0x15d9], succ=[0x2b770]
    =================================
    0x1652: v1652(0x2b770) = CONST 
    0x1655: JUMP v1652(0x2b770)

    Begin block 0x2b770
    prev=[0x1651], succ=[]
    =================================
    0x2b772: RETURNPRIVATE v15a3arg1

    Begin block 0x1656
    prev=[0x15a3], succ=[0x16a9, 0x16ad]
    =================================
    0x1658: v1658(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x166d: v166d = AND v1658(0xffffffffffffffffffffffffffffffffffffffff), v15a3arg0
    0x166e: v166e(0x8fc) = CONST 
    0x1671: v1671 = ADDRESS 
    0x1672: v1672(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1687: v1687 = AND v1672(0xffffffffffffffffffffffffffffffffffffffff), v1671
    0x1688: v1688 = BALANCE v1687
    0x168b: v168b = ISZERO v1688
    0x168c: v168c = MUL v168b, v166e(0x8fc)
    0x168e: v168e(0x40) = CONST 
    0x1690: v1690 = MLOAD v168e(0x40)
    0x1691: v1691(0x0) = CONST 
    0x1693: v1693(0x40) = CONST 
    0x1695: v1695 = MLOAD v1693(0x40)
    0x1698: v1698 = SUB v1690, v1695
    0x169d: v169d = CALL v168c, v166d, v1688, v1695, v1698, v1695, v1691(0x0)
    0x16a3: v16a3 = ISZERO v169d
    0x16a4: v16a4 = ISZERO v16a3
    0x16a5: v16a5(0x16ad) = CONST 
    0x16a8: JUMPI v16a5(0x16ad), v16a4

    Begin block 0x16a9
    prev=[0x1656], succ=[]
    =================================
    0x16a9: v16a9(0x0) = CONST 
    0x16ac: REVERT v16a9(0x0), v16a9(0x0)

    Begin block 0x16ad
    prev=[0x1656], succ=[0x34cca]
    =================================
    0xfd12: vfd12(0x34cca) = CONST 
    0xfd32: JUMP vfd12(0x34cca)

    Begin block 0x34cca
    prev=[0x16ad], succ=[]
    =================================
    0x34ccc: RETURNPRIVATE v15a3arg1

}

function 0x16b1(v16b1arg0, v16b1arg1, v16b1arg2) private {
    Begin block 0x16b1
    prev=[], succ=[]
    =================================
    0x16b2: v16b2(0x0) = CONST 
    0x16b5: v16b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ca: v16ca = AND v16b5(0xffffffffffffffffffffffffffffffffffffffff), v16b1arg1
    0x16cb: v16cb(0x6) = CONST 
    0x16cd: v16cd(0x0) = CONST 
    0x16d1: MSTORE v16cd(0x0), v16b1arg0
    0x16d2: v16d2(0x20) = CONST 
    0x16d4: v16d4(0x20) = ADD v16d2(0x20), v16cd(0x0)
    0x16d7: MSTORE v16d4(0x20), v16cb(0x6)
    0x16d8: v16d8(0x20) = CONST 
    0x16da: v16da(0x40) = ADD v16d8(0x20), v16d4(0x20)
    0x16db: v16db(0x0) = CONST 
    0x16dd: v16dd = SHA3 v16db(0x0), v16da(0x40)
    0x16de: v16de(0x0) = CONST 
    0x16e1: v16e1 = SLOAD v16dd
    0x16e3: v16e3(0x100) = CONST 
    0x16e6: v16e6(0x1) = EXP v16e3(0x100), v16de(0x0)
    0x16e8: v16e8 = DIV v16e1, v16e6(0x1)
    0x16e9: v16e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16fe: v16fe = AND v16e9(0xffffffffffffffffffffffffffffffffffffffff), v16e8
    0x16ff: v16ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1714: v1714 = AND v16ff(0xffffffffffffffffffffffffffffffffffffffff), v16fe
    0x1715: v1715 = EQ v1714, v16ca
    0x171c: RETURNPRIVATE v16b1arg2, v1715

}

function name()() public {
    Begin block 0x16c
    prev=[], succ=[0x173, 0x177]
    =================================
    0x16d: v16d = CALLVALUE 
    0x16e: v16e = ISZERO v16d
    0x16f: v16f(0x177) = CONST 
    0x172: JUMPI v16f(0x177), v16e

    Begin block 0x173
    prev=[0x16c], succ=[]
    =================================
    0x173: v173(0x0) = CONST 
    0x176: REVERT v173(0x0), v173(0x0)

    Begin block 0x177
    prev=[0x16c], succ=[0x8e5]
    =================================
    0x178: v178(0x17f) = CONST 
    0x17b: v17b(0x8e5) = CONST 
    0x17e: JUMP v17b(0x8e5)

    Begin block 0x8e5
    prev=[0x177], succ=[0x8ed]
    =================================
    0x8e6: v8e6(0x8ed) = CONST 
    0x8e9: v8e9(0x1a3d) = CONST 
    0x8ec: v8ec_0 = CALLPRIVATE v8e9(0x1a3d), v8e6(0x8ed)

    Begin block 0x8ed
    prev=[0x8e5], succ=[0x17f]
    =================================
    0x8ee: v8ee(0x40) = CONST 
    0x8f1: v8f1 = MLOAD v8ee(0x40)
    0x8f4: v8f4 = ADD v8f1, v8ee(0x40)
    0x8f5: v8f5(0x40) = CONST 
    0x8f7: MSTORE v8f5(0x40), v8f4
    0x8f9: v8f9(0x11) = CONST 
    0x8fc: MSTORE v8f1, v8f9(0x11)
    0x8fd: v8fd(0x20) = CONST 
    0x8ff: v8ff = ADD v8fd(0x20), v8f1
    0x900: v900(0x63727970746f2d796f75436f6c6c656374000000000000000000000000000000) = CONST 
    0x922: MSTORE v8ff, v900(0x63727970746f2d796f75436f6c6c656374000000000000000000000000000000)
    0x927: JUMP v178(0x17f)

    Begin block 0x17f
    prev=[0x8ed], succ=[0x1a4]
    =================================
    0x180: v180(0x40) = CONST 
    0x182: v182 = MLOAD v180(0x40)
    0x185: v185(0x20) = CONST 
    0x187: v187 = ADD v185(0x20), v182
    0x18a: v18a = SUB v187, v182
    0x18c: MSTORE v182, v18a
    0x190: v190 = MLOAD v8f1
    0x192: MSTORE v187, v190
    0x193: v193(0x20) = CONST 
    0x195: v195 = ADD v193(0x20), v187
    0x199: v199 = MLOAD v8f1
    0x19b: v19b(0x20) = CONST 
    0x19d: v19d = ADD v19b(0x20), v8f1
    0x1a2: v1a2(0x0) = CONST 
    0x3512: v3512(0x1a4) = CONST 
    0x3532: JUMP v3512(0x1a4)

    Begin block 0x1a4
    prev=[0x17f, 0x1ad], succ=[0x1ad, 0x1bf]
    =================================
    0x1a4_0x0: v1a4_0 = PHI v1a2(0x0), v1b8
    0x1a7: v1a7 = LT v1a4_0, v199
    0x1a8: v1a8 = ISZERO v1a7
    0x1a9: v1a9(0x1bf) = CONST 
    0x1ac: JUMPI v1a9(0x1bf), v1a8

    Begin block 0x1ad
    prev=[0x1a4], succ=[0x1a4]
    =================================
    0x1ad_0x0: v1ad_0 = PHI v1a2(0x0), v1b8
    0x1af: v1af = ADD v19d, v1ad_0
    0x1b0: v1b0 = MLOAD v1af
    0x1b3: v1b3 = ADD v195, v1ad_0
    0x1b4: MSTORE v1b3, v1b0
    0x1b5: v1b5(0x20) = CONST 
    0x1b8: v1b8 = ADD v1ad_0, v1b5(0x20)
    0x1bb: v1bb(0x1a4) = CONST 
    0x1be: JUMP v1bb(0x1a4)

    Begin block 0x1bf
    prev=[0x1a4], succ=[0x1d3, 0x1ec]
    =================================
    0x1c8: v1c8 = ADD v199, v195
    0x1ca: v1ca(0x1f) = CONST 
    0x1cc: v1cc = AND v1ca(0x1f), v199
    0x1ce: v1ce = ISZERO v1cc
    0x1cf: v1cf(0x1ec) = CONST 
    0x1d2: JUMPI v1cf(0x1ec), v1ce

    Begin block 0x1d3
    prev=[0x1bf], succ=[0x1ec]
    =================================
    0x1d5: v1d5 = SUB v1c8, v1cc
    0x1d7: v1d7 = MLOAD v1d5
    0x1d8: v1d8(0x1) = CONST 
    0x1db: v1db(0x20) = CONST 
    0x1dd: v1dd = SUB v1db(0x20), v1cc
    0x1de: v1de(0x100) = CONST 
    0x1e1: v1e1 = EXP v1de(0x100), v1dd
    0x1e2: v1e2 = SUB v1e1, v1d8(0x1)
    0x1e3: v1e3 = NOT v1e2
    0x1e4: v1e4 = AND v1e3, v1d7
    0x1e6: MSTORE v1d5, v1e4
    0x1e7: v1e7(0x20) = CONST 
    0x1e9: v1e9 = ADD v1e7(0x20), v1d5
    0x3f12: v3f12(0x1ec) = CONST 
    0x3f32: JUMP v3f12(0x1ec)

    Begin block 0x1ec
    prev=[0x1bf, 0x1d3], succ=[]
    =================================
    0x1ec_0x1: v1ec_1 = PHI v1c8, v1e9
    0x1f2: v1f2(0x40) = CONST 
    0x1f4: v1f4 = MLOAD v1f2(0x40)
    0x1f7: v1f7 = SUB v1ec_1, v1f4
    0x1f9: RETURN v1f4, v1f7

}

function 0x171d(v171darg0, v171darg1) private {
    Begin block 0x171d
    prev=[], succ=[]
    =================================
    0x171e: v171e(0x0) = CONST 
    0x1721: v1721(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1736: v1736(0x0) = AND v1721(0xffffffffffffffffffffffffffffffffffffffff), v171e(0x0)
    0x1738: v1738(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174d: v174d = AND v1738(0xffffffffffffffffffffffffffffffffffffffff), v171darg0
    0x174e: v174e = EQ v174d, v1736(0x0)
    0x174f: v174f = ISZERO v174e
    0x1755: RETURNPRIVATE v171darg1, v174f

}

function 0x1756(v1756arg0, v1756arg1, v1756arg2, v1756arg3) private {
    Begin block 0x1756
    prev=[], succ=[0x182e, 0x18b4]
    =================================
    0x1757: v1757(0x5) = CONST 
    0x1759: v1759(0x0) = CONST 
    0x175c: v175c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1771: v1771 = AND v175c(0xffffffffffffffffffffffffffffffffffffffff), v1756arg1
    0x1772: v1772(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1787: v1787 = AND v1772(0xffffffffffffffffffffffffffffffffffffffff), v1771
    0x1789: MSTORE v1759(0x0), v1787
    0x178a: v178a(0x20) = CONST 
    0x178c: v178c(0x20) = ADD v178a(0x20), v1759(0x0)
    0x178f: MSTORE v178c(0x20), v1757(0x5)
    0x1790: v1790(0x20) = CONST 
    0x1792: v1792(0x40) = ADD v1790(0x20), v178c(0x20)
    0x1793: v1793(0x0) = CONST 
    0x1795: v1795 = SHA3 v1793(0x0), v1792(0x40)
    0x1796: v1796(0x0) = CONST 
    0x1799: v1799 = SLOAD v1795
    0x179e: v179e(0x1) = CONST 
    0x17a0: v17a0 = ADD v179e(0x1), v1799
    0x17a4: SSTORE v1795, v17a0
    0x17a7: v17a7(0x4) = CONST 
    0x17a9: v17a9(0x0) = CONST 
    0x17ad: MSTORE v17a9(0x0), v1756arg0
    0x17ae: v17ae(0x20) = CONST 
    0x17b0: v17b0(0x20) = ADD v17ae(0x20), v17a9(0x0)
    0x17b3: MSTORE v17b0(0x20), v17a7(0x4)
    0x17b4: v17b4(0x20) = CONST 
    0x17b6: v17b6(0x40) = ADD v17b4(0x20), v17b0(0x20)
    0x17b7: v17b7(0x0) = CONST 
    0x17b9: v17b9 = SHA3 v17b7(0x0), v17b6(0x40)
    0x17ba: v17ba(0x0) = CONST 
    0x17bc: v17bc(0x100) = CONST 
    0x17bf: v17bf(0x1) = EXP v17bc(0x100), v17ba(0x0)
    0x17c1: v17c1 = SLOAD v17b9
    0x17c3: v17c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d8: v17d8(0xffffffffffffffffffffffffffffffffffffffff) = MUL v17c3(0xffffffffffffffffffffffffffffffffffffffff), v17bf(0x1)
    0x17d9: v17d9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v17d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x17da: v17da = AND v17d9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v17c1
    0x17dd: v17dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17f2: v17f2 = AND v17dd(0xffffffffffffffffffffffffffffffffffffffff), v1756arg1
    0x17f3: v17f3 = MUL v17f2, v17bf(0x1)
    0x17f4: v17f4 = OR v17f3, v17da
    0x17f6: SSTORE v17b9, v17f4
    0x17f8: v17f8(0x0) = CONST 
    0x17fa: v17fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180f: v180f(0x0) = AND v17fa(0xffffffffffffffffffffffffffffffffffffffff), v17f8(0x0)
    0x1811: v1811(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1826: v1826 = AND v1811(0xffffffffffffffffffffffffffffffffffffffff), v1756arg2
    0x1827: v1827 = EQ v1826, v180f(0x0)
    0x1828: v1828 = ISZERO v1827
    0x1829: v1829 = ISZERO v1828
    0x182a: v182a(0x18b4) = CONST 
    0x182d: JUMPI v182a(0x18b4), v1829

    Begin block 0x182e
    prev=[0x1756], succ=[0x18b4]
    =================================
    0x182e: v182e(0x5) = CONST 
    0x1830: v1830(0x0) = CONST 
    0x1833: v1833(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1848: v1848 = AND v1833(0xffffffffffffffffffffffffffffffffffffffff), v1756arg2
    0x1849: v1849(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x185e: v185e = AND v1849(0xffffffffffffffffffffffffffffffffffffffff), v1848
    0x1860: MSTORE v1830(0x0), v185e
    0x1861: v1861(0x20) = CONST 
    0x1863: v1863(0x20) = ADD v1861(0x20), v1830(0x0)
    0x1866: MSTORE v1863(0x20), v182e(0x5)
    0x1867: v1867(0x20) = CONST 
    0x1869: v1869(0x40) = ADD v1867(0x20), v1863(0x20)
    0x186a: v186a(0x0) = CONST 
    0x186c: v186c = SHA3 v186a(0x0), v1869(0x40)
    0x186d: v186d(0x0) = CONST 
    0x1870: v1870 = SLOAD v186c
    0x1875: v1875(0x1) = CONST 
    0x1878: v1878 = SUB v1870, v1875(0x1)
    0x187c: SSTORE v186c, v1878
    0x187e: v187e(0x6) = CONST 
    0x1880: v1880(0x0) = CONST 
    0x1884: MSTORE v1880(0x0), v1756arg0
    0x1885: v1885(0x20) = CONST 
    0x1887: v1887(0x20) = ADD v1885(0x20), v1880(0x0)
    0x188a: MSTORE v1887(0x20), v187e(0x6)
    0x188b: v188b(0x20) = CONST 
    0x188d: v188d(0x40) = ADD v188b(0x20), v1887(0x20)
    0x188e: v188e(0x0) = CONST 
    0x1890: v1890 = SHA3 v188e(0x0), v188d(0x40)
    0x1891: v1891(0x0) = CONST 
    0x1893: v1893(0x100) = CONST 
    0x1896: v1896(0x1) = EXP v1893(0x100), v1891(0x0)
    0x1898: v1898 = SLOAD v1890
    0x189a: v189a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18af: v18af(0xffffffffffffffffffffffffffffffffffffffff) = MUL v189a(0xffffffffffffffffffffffffffffffffffffffff), v1896(0x1)
    0x18b0: v18b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v18af(0xffffffffffffffffffffffffffffffffffffffff)
    0x18b1: v18b1 = AND v18b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1898
    0x18b3: SSTORE v1890, v18b1
    0x10712: v10712(0x18b4) = CONST 
    0x10732: JUMP v10712(0x18b4)

    Begin block 0x18b4
    prev=[0x1756, 0x182e], succ=[]
    =================================
    0x18b5: v18b5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x18d9: v18d9(0x40) = CONST 
    0x18db: v18db = MLOAD v18d9(0x40)
    0x18de: v18de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f3: v18f3 = AND v18de(0xffffffffffffffffffffffffffffffffffffffff), v1756arg2
    0x18f4: v18f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1909: v1909 = AND v18f4(0xffffffffffffffffffffffffffffffffffffffff), v18f3
    0x190b: MSTORE v18db, v1909
    0x190c: v190c(0x20) = CONST 
    0x190e: v190e = ADD v190c(0x20), v18db
    0x1910: v1910(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1925: v1925 = AND v1910(0xffffffffffffffffffffffffffffffffffffffff), v1756arg1
    0x1926: v1926(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x193b: v193b = AND v1926(0xffffffffffffffffffffffffffffffffffffffff), v1925
    0x193d: MSTORE v190e, v193b
    0x193e: v193e(0x20) = CONST 
    0x1940: v1940 = ADD v193e(0x20), v190e
    0x1943: MSTORE v1940, v1756arg0
    0x1944: v1944(0x20) = CONST 
    0x1946: v1946 = ADD v1944(0x20), v1940
    0x194c: v194c(0x40) = CONST 
    0x194e: v194e = MLOAD v194c(0x40)
    0x1951: v1951 = SUB v1946, v194e
    0x1953: LOG1 v194e, v1951, v18b5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef)
    0x1957: RETURNPRIVATE v1756arg3

}

function 0x1958(v1958arg0, v1958arg1, v1958arg2) private {
    Begin block 0x1958
    prev=[], succ=[0x1965, 0x196d]
    =================================
    0x1959: v1959(0x0) = CONST 
    0x195c: v195c(0x0) = CONST 
    0x195f: v195f = EQ v1958arg1, v195c(0x0)
    0x1960: v1960 = ISZERO v195f
    0x1961: v1961(0x196d) = CONST 
    0x1964: JUMPI v1961(0x196d), v1960

    Begin block 0x1965
    prev=[0x1958], succ=[0x2b792]
    =================================
    0x1965: v1965(0x0) = CONST 
    0x1969: v1969(0x2b792) = CONST 
    0x196c: JUMP v1969(0x2b792)

    Begin block 0x2b792
    prev=[0x1965], succ=[]
    =================================
    0x2b798: RETURNPRIVATE v1958arg2, v1965(0x0)

    Begin block 0x196d
    prev=[0x1958], succ=[0x197d, 0x197e]
    =================================
    0x1970: v1970 = MUL v1958arg1, v1958arg0
    0x1977: v1977 = ISZERO v1958arg1
    0x1978: v1978 = ISZERO v1977
    0x1979: v1979(0x197e) = CONST 
    0x197c: JUMPI v1979(0x197e), v1978

    Begin block 0x197d
    prev=[0x196d], succ=[]
    =================================
    0x197d: THROW 

    Begin block 0x197e
    prev=[0x196d], succ=[0x1987, 0x1988]
    =================================
    0x197f: v197f = DIV v1970, v1958arg1
    0x1980: v1980 = EQ v197f, v1958arg0
    0x1981: v1981 = ISZERO v1980
    0x1982: v1982 = ISZERO v1981
    0x1983: v1983(0x1988) = CONST 
    0x1986: JUMPI v1983(0x1988), v1982

    Begin block 0x1987
    prev=[0x197e], succ=[]
    =================================
    0x1987: THROW 

    Begin block 0x1988
    prev=[0x197e], succ=[0x34ca4]
    =================================
    0x11112: v11112(0x34ca4) = CONST 
    0x11132: JUMP v11112(0x34ca4)

    Begin block 0x34ca4
    prev=[0x1988], succ=[]
    =================================
    0x34caa: RETURNPRIVATE v1958arg2, v1970

}

function 0x1993(v1993arg0, v1993arg1, v1993arg2) private {
    Begin block 0x1993
    prev=[], succ=[0x19a0, 0x19a1]
    =================================
    0x1994: v1994(0x0) = CONST 
    0x199a: v199a = ISZERO v1993arg0
    0x199b: v199b = ISZERO v199a
    0x199c: v199c(0x19a1) = CONST 
    0x199f: JUMPI v199c(0x19a1), v199b

    Begin block 0x19a0
    prev=[0x1993], succ=[]
    =================================
    0x19a0: THROW 

    Begin block 0x19a1
    prev=[0x1993], succ=[]
    =================================
    0x19a2: v19a2 = DIV v1993arg1, v1993arg0
    0x19ad: RETURNPRIVATE v1993arg2, v19a2

}

function 0x19ae(v19aearg0, v19aearg1, v19aearg2) private {
    Begin block 0x19ae
    prev=[], succ=[]
    =================================
    0x19b0: v19b0(0x7) = CONST 
    0x19b2: v19b2(0x0) = CONST 
    0x19b6: MSTORE v19b2(0x0), v19aearg1
    0x19b7: v19b7(0x20) = CONST 
    0x19b9: v19b9(0x20) = ADD v19b7(0x20), v19b2(0x0)
    0x19bc: MSTORE v19b9(0x20), v19b0(0x7)
    0x19bd: v19bd(0x20) = CONST 
    0x19bf: v19bf(0x40) = ADD v19bd(0x20), v19b9(0x20)
    0x19c0: v19c0(0x0) = CONST 
    0x19c2: v19c2 = SHA3 v19c0(0x0), v19bf(0x40)
    0x19c5: SSTORE v19c2, v19aearg0
    0x19c7: v19c7(0x0) = CONST 
    0x19cb: v19cb = SLOAD v19c7(0x0)
    0x19d0: v19d0(0x1) = CONST 
    0x19d2: v19d2 = ADD v19d0(0x1), v19cb
    0x19d6: SSTORE v19c7(0x0), v19d2
    0x19d8: v19d8(0xc5c93bdc0a92eb4fbe5d30c377b9286863856753b05e657e464e936afad9e0ef) = CONST 
    0x19fb: v19fb(0x0) = CONST 
    0x19fd: v19fd = SLOAD v19fb(0x0)
    0x19fe: v19fe(0x40) = CONST 
    0x1a00: v1a00 = MLOAD v19fe(0x40)
    0x1a04: MSTORE v1a00, v19aearg1
    0x1a05: v1a05(0x20) = CONST 
    0x1a07: v1a07 = ADD v1a05(0x20), v1a00
    0x1a0a: MSTORE v1a07, v19aearg0
    0x1a0b: v1a0b(0x20) = CONST 
    0x1a0d: v1a0d = ADD v1a0b(0x20), v1a07
    0x1a10: MSTORE v1a0d, v19fd
    0x1a11: v1a11(0x20) = CONST 
    0x1a13: v1a13 = ADD v1a11(0x20), v1a0d
    0x1a19: v1a19(0x40) = CONST 
    0x1a1b: v1a1b = MLOAD v1a19(0x40)
    0x1a1e: v1a1e = SUB v1a13, v1a1b
    0x1a20: LOG1 v1a1b, v1a1e, v19d8(0xc5c93bdc0a92eb4fbe5d30c377b9286863856753b05e657e464e936afad9e0ef)
    0x1a23: RETURNPRIVATE v19aearg2

}

function 0x1a3d(v1a3darg0) private {
    Begin block 0x1a3d
    prev=[], succ=[]
    =================================
    0x1a3e: v1a3e(0x20) = CONST 
    0x1a40: v1a40(0x40) = CONST 
    0x1a42: v1a42 = MLOAD v1a40(0x40)
    0x1a45: v1a45 = ADD v1a42, v1a3e(0x20)
    0x1a46: v1a46(0x40) = CONST 
    0x1a48: MSTORE v1a46(0x40), v1a45
    0x1a4a: v1a4a(0x0) = CONST 
    0x1a4d: MSTORE v1a42, v1a4a(0x0)
    0x1a50: RETURNPRIVATE v1a3darg0, v1a42

}

function approve(address,uint256)() public {
    Begin block 0x1fa
    prev=[], succ=[0x201, 0x205]
    =================================
    0x1fb: v1fb = CALLVALUE 
    0x1fc: v1fc = ISZERO v1fb
    0x1fd: v1fd(0x205) = CONST 
    0x200: JUMPI v1fd(0x205), v1fc

    Begin block 0x201
    prev=[0x1fa], succ=[]
    =================================
    0x201: v201(0x0) = CONST 
    0x204: REVERT v201(0x0), v201(0x0)

    Begin block 0x205
    prev=[0x1fa], succ=[0x928]
    =================================
    0x206: v206(0x23a) = CONST 
    0x209: v209(0x4) = CONST 
    0x20d: v20d = CALLDATALOAD v209(0x4)
    0x20e: v20e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x223: v223 = AND v20e(0xffffffffffffffffffffffffffffffffffffffff), v20d
    0x225: v225(0x20) = CONST 
    0x227: v227(0x24) = ADD v225(0x20), v209(0x4)
    0x22c: v22c = CALLDATALOAD v227(0x24)
    0x22e: v22e(0x20) = CONST 
    0x230: v230(0x44) = ADD v22e(0x20), v227(0x24)
    0x236: v236(0x928) = CONST 
    0x239: JUMP v236(0x928)

    Begin block 0x928
    prev=[0x205], succ=[0x932]
    =================================
    0x929: v929(0x932) = CONST 
    0x92c: v92c = CALLER 
    0x92e: v92e(0x1537) = CONST 
    0x931: v931_0 = CALLPRIVATE v92e(0x1537), v22c, v92c, v929(0x932)

    Begin block 0x932
    prev=[0x928], succ=[0x939, 0x93d]
    =================================
    0x933: v933 = ISZERO v931_0
    0x934: v934 = ISZERO v933
    0x935: v935(0x93d) = CONST 
    0x938: JUMPI v935(0x93d), v934

    Begin block 0x939
    prev=[0x932], succ=[]
    =================================
    0x939: v939(0x0) = CONST 
    0x93c: REVERT v939(0x0), v939(0x0)

    Begin block 0x93d
    prev=[0x932], succ=[0x23a]
    =================================
    0x93f: v93f(0x6) = CONST 
    0x941: v941(0x0) = CONST 
    0x945: MSTORE v941(0x0), v22c
    0x946: v946(0x20) = CONST 
    0x948: v948(0x20) = ADD v946(0x20), v941(0x0)
    0x94b: MSTORE v948(0x20), v93f(0x6)
    0x94c: v94c(0x20) = CONST 
    0x94e: v94e(0x40) = ADD v94c(0x20), v948(0x20)
    0x94f: v94f(0x0) = CONST 
    0x951: v951 = SHA3 v94f(0x0), v94e(0x40)
    0x952: v952(0x0) = CONST 
    0x954: v954(0x100) = CONST 
    0x957: v957(0x1) = EXP v954(0x100), v952(0x0)
    0x959: v959 = SLOAD v951
    0x95b: v95b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x970: v970(0xffffffffffffffffffffffffffffffffffffffff) = MUL v95b(0xffffffffffffffffffffffffffffffffffffffff), v957(0x1)
    0x971: v971(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v970(0xffffffffffffffffffffffffffffffffffffffff)
    0x972: v972 = AND v971(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v959
    0x975: v975(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98a: v98a = AND v975(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x98b: v98b = MUL v98a, v957(0x1)
    0x98c: v98c = OR v98b, v972
    0x98e: SSTORE v951, v98c
    0x991: v991(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a6: v9a6 = AND v991(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x9a7: v9a7 = CALLER 
    0x9a8: v9a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bd: v9bd = AND v9a8(0xffffffffffffffffffffffffffffffffffffffff), v9a7
    0x9be: v9be(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x9e0: v9e0(0x40) = CONST 
    0x9e2: v9e2 = MLOAD v9e0(0x40)
    0x9e6: MSTORE v9e2, v22c
    0x9e7: v9e7(0x20) = CONST 
    0x9e9: v9e9 = ADD v9e7(0x20), v9e2
    0x9ed: v9ed(0x40) = CONST 
    0x9ef: v9ef = MLOAD v9ed(0x40)
    0x9f2: v9f2 = SUB v9e9, v9ef
    0x9f4: LOG3 v9ef, v9f2, v9be(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v9bd, v9a6
    0x9f7: JUMP v206(0x23a)

    Begin block 0x23a
    prev=[0x93d], succ=[]
    =================================
    0x23b: STOP 

}

function ceoAddress()() public {
    Begin block 0x23c
    prev=[], succ=[0x243, 0x247]
    =================================
    0x23d: v23d = CALLVALUE 
    0x23e: v23e = ISZERO v23d
    0x23f: v23f(0x247) = CONST 
    0x242: JUMPI v23f(0x247), v23e

    Begin block 0x243
    prev=[0x23c], succ=[]
    =================================
    0x243: v243(0x0) = CONST 
    0x246: REVERT v243(0x0), v243(0x0)

    Begin block 0x247
    prev=[0x23c], succ=[0x9f8]
    =================================
    0x248: v248(0x24f) = CONST 
    0x24b: v24b(0x9f8) = CONST 
    0x24e: JUMP v24b(0x9f8)

    Begin block 0x9f8
    prev=[0x247], succ=[0x24f]
    =================================
    0x9f9: v9f9(0x8) = CONST 
    0x9fb: v9fb(0x0) = CONST 
    0x9fe: v9fe = SLOAD v9f9(0x8)
    0xa00: va00(0x100) = CONST 
    0xa03: va03(0x1) = EXP va00(0x100), v9fb(0x0)
    0xa05: va05 = DIV v9fe, va03(0x1)
    0xa06: va06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1b: va1b = AND va06(0xffffffffffffffffffffffffffffffffffffffff), va05
    0xa1d: JUMP v248(0x24f)

    Begin block 0x24f
    prev=[0x9f8], succ=[]
    =================================
    0x250: v250(0x40) = CONST 
    0x252: v252 = MLOAD v250(0x40)
    0x255: v255(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26a: v26a = AND v255(0xffffffffffffffffffffffffffffffffffffffff), va1b
    0x26b: v26b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x280: v280 = AND v26b(0xffffffffffffffffffffffffffffffffffffffff), v26a
    0x282: MSTORE v252, v280
    0x283: v283(0x20) = CONST 
    0x285: v285 = ADD v283(0x20), v252
    0x289: v289(0x40) = CONST 
    0x28b: v28b = MLOAD v289(0x40)
    0x28e: v28e = SUB v285, v28b
    0x290: RETURN v28b, v28e

}

function payout(address)() public {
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
    prev=[0x291], succ=[0x2c8]
    =================================
    0x29d: v29d(0x2c8) = CONST 
    0x2a0: v2a0(0x4) = CONST 
    0x2a4: v2a4 = CALLDATALOAD v2a0(0x4)
    0x2a5: v2a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ba: v2ba = AND v2a5(0xffffffffffffffffffffffffffffffffffffffff), v2a4
    0x2bc: v2bc(0x20) = CONST 
    0x2be: v2be(0x24) = ADD v2bc(0x20), v2a0(0x4)
    0x2c4: v2c4(0xa1e) = CONST 
    0x2c7: CALLPRIVATE v2c4(0xa1e), v2ba, v29d(0x2c8)

    Begin block 0x2c8
    prev=[0x29c], succ=[]
    =================================
    0x2c9: STOP 

}

function implementsERC721()() public {
    Begin block 0x2ca
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2cb: v2cb = CALLVALUE 
    0x2cc: v2cc = ISZERO v2cb
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2ca], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2ca], succ=[0xade]
    =================================
    0x2d6: v2d6(0x2dd) = CONST 
    0x2d9: v2d9(0xade) = CONST 
    0x2dc: JUMP v2d9(0xade)

    Begin block 0xade
    prev=[0x2d5], succ=[0x2dd]
    =================================
    0xadf: vadf(0x0) = CONST 
    0xae1: vae1(0x1) = CONST 
    0xae6: JUMP v2d6(0x2dd)

    Begin block 0x2dd
    prev=[0xade], succ=[]
    =================================
    0x2de: v2de(0x40) = CONST 
    0x2e0: v2e0 = MLOAD v2de(0x40)
    0x2e3: v2e3 = ISZERO vae1(0x1)
    0x2e4: v2e4 = ISZERO v2e3
    0x2e5: v2e5 = ISZERO v2e4
    0x2e6: v2e6 = ISZERO v2e5
    0x2e8: MSTORE v2e0, v2e6
    0x2e9: v2e9(0x20) = CONST 
    0x2eb: v2eb = ADD v2e9(0x20), v2e0
    0x2ef: v2ef(0x40) = CONST 
    0x2f1: v2f1 = MLOAD v2ef(0x40)
    0x2f4: v2f4 = SUB v2eb, v2f1
    0x2f6: RETURN v2f1, v2f4

}

function totalSupply()() public {
    Begin block 0x2f7
    prev=[], succ=[0x2fe, 0x302]
    =================================
    0x2f8: v2f8 = CALLVALUE 
    0x2f9: v2f9 = ISZERO v2f8
    0x2fa: v2fa(0x302) = CONST 
    0x2fd: JUMPI v2fa(0x302), v2f9

    Begin block 0x2fe
    prev=[0x2f7], succ=[]
    =================================
    0x2fe: v2fe(0x0) = CONST 
    0x301: REVERT v2fe(0x0), v2fe(0x0)

    Begin block 0x302
    prev=[0x2f7], succ=[0xae7]
    =================================
    0x303: v303(0x30a) = CONST 
    0x306: v306(0xae7) = CONST 
    0x309: JUMP v306(0xae7)

    Begin block 0xae7
    prev=[0x302], succ=[0x30a]
    =================================
    0xae8: vae8(0x0) = CONST 
    0xaea: vaea = SLOAD vae8(0x0)
    0xaec: JUMP v303(0x30a)

    Begin block 0x30a
    prev=[0xae7], succ=[]
    =================================
    0x30b: v30b(0x40) = CONST 
    0x30d: v30d = MLOAD v30b(0x40)
    0x311: MSTORE v30d, vaea
    0x312: v312(0x20) = CONST 
    0x314: v314 = ADD v312(0x20), v30d
    0x318: v318(0x40) = CONST 
    0x31a: v31a = MLOAD v318(0x40)
    0x31d: v31d = SUB v314, v31a
    0x31f: RETURN v31a, v31d

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x320
    prev=[], succ=[0x327, 0x32b]
    =================================
    0x321: v321 = CALLVALUE 
    0x322: v322 = ISZERO v321
    0x323: v323(0x32b) = CONST 
    0x326: JUMPI v323(0x32b), v322

    Begin block 0x327
    prev=[0x320], succ=[]
    =================================
    0x327: v327(0x0) = CONST 
    0x32a: REVERT v327(0x0), v327(0x0)

    Begin block 0x32b
    prev=[0x320], succ=[0x37f]
    =================================
    0x32c: v32c(0x37f) = CONST 
    0x32f: v32f(0x4) = CONST 
    0x333: v333 = CALLDATALOAD v32f(0x4)
    0x334: v334(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x349: v349 = AND v334(0xffffffffffffffffffffffffffffffffffffffff), v333
    0x34b: v34b(0x20) = CONST 
    0x34d: v34d(0x24) = ADD v34b(0x20), v32f(0x4)
    0x352: v352 = CALLDATALOAD v34d(0x24)
    0x353: v353(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x368: v368 = AND v353(0xffffffffffffffffffffffffffffffffffffffff), v352
    0x36a: v36a(0x20) = CONST 
    0x36c: v36c(0x44) = ADD v36a(0x20), v34d(0x24)
    0x371: v371 = CALLDATALOAD v36c(0x44)
    0x373: v373(0x20) = CONST 
    0x375: v375(0x64) = ADD v373(0x20), v36c(0x44)
    0x37b: v37b(0xaed) = CONST 
    0x37e: CALLPRIVATE v37b(0xaed), v371, v368, v349, v32c(0x37f)

    Begin block 0x37f
    prev=[0x32b], succ=[]
    =================================
    0x380: STOP 

}

function setCEO(address)() public {
    Begin block 0x381
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x382: v382 = CALLVALUE 
    0x383: v383 = ISZERO v382
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x381], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x381], succ=[0xb3b]
    =================================
    0x38d: v38d(0x3b8) = CONST 
    0x390: v390(0x4) = CONST 
    0x394: v394 = CALLDATALOAD v390(0x4)
    0x395: v395(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aa: v3aa = AND v395(0xffffffffffffffffffffffffffffffffffffffff), v394
    0x3ac: v3ac(0x20) = CONST 
    0x3ae: v3ae(0x24) = ADD v3ac(0x20), v390(0x4)
    0x3b4: v3b4(0xb3b) = CONST 
    0x3b7: JUMP v3b4(0xb3b)

    Begin block 0xb3b
    prev=[0x38c], succ=[0xb93, 0xb97]
    =================================
    0xb3c: vb3c(0x8) = CONST 
    0xb3e: vb3e(0x0) = CONST 
    0xb41: vb41 = SLOAD vb3c(0x8)
    0xb43: vb43(0x100) = CONST 
    0xb46: vb46(0x1) = EXP vb43(0x100), vb3e(0x0)
    0xb48: vb48 = DIV vb41, vb46(0x1)
    0xb49: vb49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5e: vb5e = AND vb49(0xffffffffffffffffffffffffffffffffffffffff), vb48
    0xb5f: vb5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb74: vb74 = AND vb5f(0xffffffffffffffffffffffffffffffffffffffff), vb5e
    0xb75: vb75 = CALLER 
    0xb76: vb76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8b: vb8b = AND vb76(0xffffffffffffffffffffffffffffffffffffffff), vb75
    0xb8c: vb8c = EQ vb8b, vb74
    0xb8d: vb8d = ISZERO vb8c
    0xb8e: vb8e = ISZERO vb8d
    0xb8f: vb8f(0xb97) = CONST 
    0xb92: JUMPI vb8f(0xb97), vb8e

    Begin block 0xb93
    prev=[0xb3b], succ=[]
    =================================
    0xb93: vb93(0x0) = CONST 
    0xb96: REVERT vb93(0x0), vb93(0x0)

    Begin block 0xb97
    prev=[0xb3b], succ=[0xbcf, 0xbd3]
    =================================
    0xb98: vb98(0x0) = CONST 
    0xb9a: vb9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbaf: vbaf(0x0) = AND vb9a(0xffffffffffffffffffffffffffffffffffffffff), vb98(0x0)
    0xbb1: vbb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc6: vbc6 = AND vbb1(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0xbc7: vbc7 = EQ vbc6, vbaf(0x0)
    0xbc8: vbc8 = ISZERO vbc7
    0xbc9: vbc9 = ISZERO vbc8
    0xbca: vbca = ISZERO vbc9
    0xbcb: vbcb(0xbd3) = CONST 
    0xbce: JUMPI vbcb(0xbd3), vbca

    Begin block 0xbcf
    prev=[0xb97], succ=[]
    =================================
    0xbcf: vbcf(0x0) = CONST 
    0xbd2: REVERT vbcf(0x0), vbcf(0x0)

    Begin block 0xbd3
    prev=[0xb97], succ=[0x3b8]
    =================================
    0xbd5: vbd5(0x8) = CONST 
    0xbd7: vbd7(0x0) = CONST 
    0xbd9: vbd9(0x100) = CONST 
    0xbdc: vbdc(0x1) = EXP vbd9(0x100), vbd7(0x0)
    0xbde: vbde = SLOAD vbd5(0x8)
    0xbe0: vbe0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf5: vbf5(0xffffffffffffffffffffffffffffffffffffffff) = MUL vbe0(0xffffffffffffffffffffffffffffffffffffffff), vbdc(0x1)
    0xbf6: vbf6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vbf5(0xffffffffffffffffffffffffffffffffffffffff)
    0xbf7: vbf7 = AND vbf6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbde
    0xbfa: vbfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0f: vc0f = AND vbfa(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0xc10: vc10 = MUL vc0f, vbdc(0x1)
    0xc11: vc11 = OR vc10, vbf7
    0xc13: SSTORE vbd5(0x8), vc11
    0xc16: JUMP v38d(0x3b8)

    Begin block 0x3b8
    prev=[0xbd3], succ=[]
    =================================
    0x3b9: STOP 

}

function setCOO(address)() public {
    Begin block 0x3ba
    prev=[], succ=[0x3c1, 0x3c5]
    =================================
    0x3bb: v3bb = CALLVALUE 
    0x3bc: v3bc = ISZERO v3bb
    0x3bd: v3bd(0x3c5) = CONST 
    0x3c0: JUMPI v3bd(0x3c5), v3bc

    Begin block 0x3c1
    prev=[0x3ba], succ=[]
    =================================
    0x3c1: v3c1(0x0) = CONST 
    0x3c4: REVERT v3c1(0x0), v3c1(0x0)

    Begin block 0x3c5
    prev=[0x3ba], succ=[0xc17]
    =================================
    0x3c6: v3c6(0x3f1) = CONST 
    0x3c9: v3c9(0x4) = CONST 
    0x3cd: v3cd = CALLDATALOAD v3c9(0x4)
    0x3ce: v3ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e3: v3e3 = AND v3ce(0xffffffffffffffffffffffffffffffffffffffff), v3cd
    0x3e5: v3e5(0x20) = CONST 
    0x3e7: v3e7(0x24) = ADD v3e5(0x20), v3c9(0x4)
    0x3ed: v3ed(0xc17) = CONST 
    0x3f0: JUMP v3ed(0xc17)

    Begin block 0xc17
    prev=[0x3c5], succ=[0xc6f, 0xc73]
    =================================
    0xc18: vc18(0x8) = CONST 
    0xc1a: vc1a(0x0) = CONST 
    0xc1d: vc1d = SLOAD vc18(0x8)
    0xc1f: vc1f(0x100) = CONST 
    0xc22: vc22(0x1) = EXP vc1f(0x100), vc1a(0x0)
    0xc24: vc24 = DIV vc1d, vc22(0x1)
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3a: vc3a = AND vc25(0xffffffffffffffffffffffffffffffffffffffff), vc24
    0xc3b: vc3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc50: vc50 = AND vc3b(0xffffffffffffffffffffffffffffffffffffffff), vc3a
    0xc51: vc51 = CALLER 
    0xc52: vc52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc67: vc67 = AND vc52(0xffffffffffffffffffffffffffffffffffffffff), vc51
    0xc68: vc68 = EQ vc67, vc50
    0xc69: vc69 = ISZERO vc68
    0xc6a: vc6a = ISZERO vc69
    0xc6b: vc6b(0xc73) = CONST 
    0xc6e: JUMPI vc6b(0xc73), vc6a

    Begin block 0xc6f
    prev=[0xc17], succ=[]
    =================================
    0xc6f: vc6f(0x0) = CONST 
    0xc72: REVERT vc6f(0x0), vc6f(0x0)

    Begin block 0xc73
    prev=[0xc17], succ=[0xcab, 0xcaf]
    =================================
    0xc74: vc74(0x0) = CONST 
    0xc76: vc76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8b: vc8b(0x0) = AND vc76(0xffffffffffffffffffffffffffffffffffffffff), vc74(0x0)
    0xc8d: vc8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca2: vca2 = AND vc8d(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0xca3: vca3 = EQ vca2, vc8b(0x0)
    0xca4: vca4 = ISZERO vca3
    0xca5: vca5 = ISZERO vca4
    0xca6: vca6 = ISZERO vca5
    0xca7: vca7(0xcaf) = CONST 
    0xcaa: JUMPI vca7(0xcaf), vca6

    Begin block 0xcab
    prev=[0xc73], succ=[]
    =================================
    0xcab: vcab(0x0) = CONST 
    0xcae: REVERT vcab(0x0), vcab(0x0)

    Begin block 0xcaf
    prev=[0xc73], succ=[0x3f1]
    =================================
    0xcb1: vcb1(0x9) = CONST 
    0xcb3: vcb3(0x0) = CONST 
    0xcb5: vcb5(0x100) = CONST 
    0xcb8: vcb8(0x1) = EXP vcb5(0x100), vcb3(0x0)
    0xcba: vcba = SLOAD vcb1(0x9)
    0xcbc: vcbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd1: vcd1(0xffffffffffffffffffffffffffffffffffffffff) = MUL vcbc(0xffffffffffffffffffffffffffffffffffffffff), vcb8(0x1)
    0xcd2: vcd2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcd1(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd3: vcd3 = AND vcd2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcba
    0xcd6: vcd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xceb: vceb = AND vcd6(0xffffffffffffffffffffffffffffffffffffffff), v3e3
    0xcec: vcec = MUL vceb, vcb8(0x1)
    0xced: vced = OR vcec, vcd3
    0xcef: SSTORE vcb1(0x9), vced
    0xcf2: JUMP v3c6(0x3f1)

    Begin block 0x3f1
    prev=[0xcaf], succ=[]
    =================================
    0x3f2: STOP 

}

function collectibleIndexToApproved(uint256)() public {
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
    prev=[0x3f3], succ=[0xcf3]
    =================================
    0x3ff: v3ff(0x414) = CONST 
    0x402: v402(0x4) = CONST 
    0x406: v406 = CALLDATALOAD v402(0x4)
    0x408: v408(0x20) = CONST 
    0x40a: v40a(0x24) = ADD v408(0x20), v402(0x4)
    0x410: v410(0xcf3) = CONST 
    0x413: JUMP v410(0xcf3)

    Begin block 0xcf3
    prev=[0x3fe], succ=[0x414]
    =================================
    0xcf4: vcf4(0x6) = CONST 
    0xcf6: vcf6(0x20) = CONST 
    0xcf8: MSTORE vcf6(0x20), vcf4(0x6)
    0xcfa: vcfa(0x0) = CONST 
    0xcfc: MSTORE vcfa(0x0), v406
    0xcfd: vcfd(0x40) = CONST 
    0xcff: vcff(0x0) = CONST 
    0xd01: vd01 = SHA3 vcff(0x0), vcfd(0x40)
    0xd02: vd02(0x0) = CONST 
    0xd06: vd06 = SLOAD vd01
    0xd08: vd08(0x100) = CONST 
    0xd0b: vd0b(0x1) = EXP vd08(0x100), vd02(0x0)
    0xd0d: vd0d = DIV vd06, vd0b(0x1)
    0xd0e: vd0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd23: vd23 = AND vd0e(0xffffffffffffffffffffffffffffffffffffffff), vd0d
    0xd25: JUMP v3ff(0x414)

    Begin block 0x414
    prev=[0xcf3], succ=[]
    =================================
    0x415: v415(0x40) = CONST 
    0x417: v417 = MLOAD v415(0x40)
    0x41a: v41a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42f: v42f = AND v41a(0xffffffffffffffffffffffffffffffffffffffff), vd23
    0x430: v430(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x445: v445 = AND v430(0xffffffffffffffffffffffffffffffffffffffff), v42f
    0x447: MSTORE v417, v445
    0x448: v448(0x20) = CONST 
    0x44a: v44a = ADD v448(0x20), v417
    0x44e: v44e(0x40) = CONST 
    0x450: v450 = MLOAD v44e(0x40)
    0x453: v453 = SUB v44a, v450
    0x455: RETURN v450, v453

}

function ownerOf(uint256)() public {
    Begin block 0x456
    prev=[], succ=[0x45d, 0x461]
    =================================
    0x457: v457 = CALLVALUE 
    0x458: v458 = ISZERO v457
    0x459: v459(0x461) = CONST 
    0x45c: JUMPI v459(0x461), v458

    Begin block 0x45d
    prev=[0x456], succ=[]
    =================================
    0x45d: v45d(0x0) = CONST 
    0x460: REVERT v45d(0x0), v45d(0x0)

    Begin block 0x461
    prev=[0x456], succ=[0x477]
    =================================
    0x462: v462(0x477) = CONST 
    0x465: v465(0x4) = CONST 
    0x469: v469 = CALLDATALOAD v465(0x4)
    0x46b: v46b(0x20) = CONST 
    0x46d: v46d(0x24) = ADD v46b(0x20), v465(0x4)
    0x473: v473(0xd26) = CONST 
    0x476: v476_0 = CALLPRIVATE v473(0xd26), v469, v462(0x477)

    Begin block 0x477
    prev=[0x461], succ=[]
    =================================
    0x478: v478(0x40) = CONST 
    0x47a: v47a = MLOAD v478(0x40)
    0x47d: v47d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x492: v492 = AND v47d(0xffffffffffffffffffffffffffffffffffffffff), v476_0
    0x493: v493(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a8: v4a8 = AND v493(0xffffffffffffffffffffffffffffffffffffffff), v492
    0x4aa: MSTORE v47a, v4a8
    0x4ab: v4ab(0x20) = CONST 
    0x4ad: v4ad = ADD v4ab(0x20), v47a
    0x4b1: v4b1(0x40) = CONST 
    0x4b3: v4b3 = MLOAD v4b1(0x40)
    0x4b6: v4b6 = SUB v4ad, v4b3
    0x4b8: RETURN v4b3, v4b6

}

function balanceOf(address)() public {
    Begin block 0x4b9
    prev=[], succ=[0x4c0, 0x4c4]
    =================================
    0x4ba: v4ba = CALLVALUE 
    0x4bb: v4bb = ISZERO v4ba
    0x4bc: v4bc(0x4c4) = CONST 
    0x4bf: JUMPI v4bc(0x4c4), v4bb

    Begin block 0x4c0
    prev=[0x4b9], succ=[]
    =================================
    0x4c0: v4c0(0x0) = CONST 
    0x4c3: REVERT v4c0(0x0), v4c0(0x0)

    Begin block 0x4c4
    prev=[0x4b9], succ=[0xd9f]
    =================================
    0x4c5: v4c5(0x4f0) = CONST 
    0x4c8: v4c8(0x4) = CONST 
    0x4cc: v4cc = CALLDATALOAD v4c8(0x4)
    0x4cd: v4cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e2: v4e2 = AND v4cd(0xffffffffffffffffffffffffffffffffffffffff), v4cc
    0x4e4: v4e4(0x20) = CONST 
    0x4e6: v4e6(0x24) = ADD v4e4(0x20), v4c8(0x4)
    0x4ec: v4ec(0xd9f) = CONST 
    0x4ef: JUMP v4ec(0xd9f)

    Begin block 0xd9f
    prev=[0x4c4], succ=[0x4f0]
    =================================
    0xda0: vda0(0x0) = CONST 
    0xda2: vda2(0x5) = CONST 
    0xda4: vda4(0x0) = CONST 
    0xda7: vda7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbc: vdbc = AND vda7(0xffffffffffffffffffffffffffffffffffffffff), v4e2
    0xdbd: vdbd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd2: vdd2 = AND vdbd(0xffffffffffffffffffffffffffffffffffffffff), vdbc
    0xdd4: MSTORE vda4(0x0), vdd2
    0xdd5: vdd5(0x20) = CONST 
    0xdd7: vdd7(0x20) = ADD vdd5(0x20), vda4(0x0)
    0xdda: MSTORE vdd7(0x20), vda2(0x5)
    0xddb: vddb(0x20) = CONST 
    0xddd: vddd(0x40) = ADD vddb(0x20), vdd7(0x20)
    0xdde: vdde(0x0) = CONST 
    0xde0: vde0 = SHA3 vdde(0x0), vddd(0x40)
    0xde1: vde1 = SLOAD vde0
    0xde7: JUMP v4c5(0x4f0)

    Begin block 0x4f0
    prev=[0xd9f], succ=[]
    =================================
    0x4f1: v4f1(0x40) = CONST 
    0x4f3: v4f3 = MLOAD v4f1(0x40)
    0x4f7: MSTORE v4f3, vde1
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4f3
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4fa, v500
    0x505: RETURN v500, v503

}

function getCollectible(uint256)() public {
    Begin block 0x506
    prev=[], succ=[0x50d, 0x511]
    =================================
    0x507: v507 = CALLVALUE 
    0x508: v508 = ISZERO v507
    0x509: v509(0x511) = CONST 
    0x50c: JUMPI v509(0x511), v508

    Begin block 0x50d
    prev=[0x506], succ=[]
    =================================
    0x50d: v50d(0x0) = CONST 
    0x510: REVERT v50d(0x0), v50d(0x0)

    Begin block 0x511
    prev=[0x506], succ=[0x527]
    =================================
    0x512: v512(0x527) = CONST 
    0x515: v515(0x4) = CONST 
    0x519: v519 = CALLDATALOAD v515(0x4)
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d(0x24) = ADD v51b(0x20), v515(0x4)
    0x523: v523(0xde8) = CONST 
    0x526: v526_0, v526_1, v526_2, v526_3 = CALLPRIVATE v523(0xde8), v519, v512(0x527)

    Begin block 0x527
    prev=[0x511], succ=[]
    =================================
    0x528: v528(0x40) = CONST 
    0x52a: v52a = MLOAD v528(0x40)
    0x52e: MSTORE v52a, v526_3
    0x52f: v52f(0x20) = CONST 
    0x531: v531 = ADD v52f(0x20), v52a
    0x534: MSTORE v531, v526_2
    0x535: v535(0x20) = CONST 
    0x537: v537 = ADD v535(0x20), v531
    0x539: v539(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54e: v54e = AND v539(0xffffffffffffffffffffffffffffffffffffffff), v526_1
    0x54f: v54f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x564: v564 = AND v54f(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x566: MSTORE v537, v564
    0x567: v567(0x20) = CONST 
    0x569: v569 = ADD v567(0x20), v537
    0x56c: MSTORE v569, v526_0
    0x56d: v56d(0x20) = CONST 
    0x56f: v56f = ADD v56d(0x20), v569
    0x576: v576(0x40) = CONST 
    0x578: v578 = MLOAD v576(0x40)
    0x57b: v57b = SUB v56f, v578
    0x57d: RETURN v578, v57b

}

function symbol()() public {
    Begin block 0x57e
    prev=[], succ=[0x585, 0x589]
    =================================
    0x57f: v57f = CALLVALUE 
    0x580: v580 = ISZERO v57f
    0x581: v581(0x589) = CONST 
    0x584: JUMPI v581(0x589), v580

    Begin block 0x585
    prev=[0x57e], succ=[]
    =================================
    0x585: v585(0x0) = CONST 
    0x588: REVERT v585(0x0), v585(0x0)

    Begin block 0x589
    prev=[0x57e], succ=[0xeb8]
    =================================
    0x58a: v58a(0x591) = CONST 
    0x58d: v58d(0xeb8) = CONST 
    0x590: JUMP v58d(0xeb8)

    Begin block 0xeb8
    prev=[0x589], succ=[0xec0]
    =================================
    0xeb9: veb9(0xec0) = CONST 
    0xebc: vebc(0x1a3d) = CONST 
    0xebf: vebf_0 = CALLPRIVATE vebc(0x1a3d), veb9(0xec0)

    Begin block 0xec0
    prev=[0xeb8], succ=[0x591]
    =================================
    0xec1: vec1(0x40) = CONST 
    0xec4: vec4 = MLOAD vec1(0x40)
    0xec7: vec7 = ADD vec4, vec1(0x40)
    0xec8: vec8(0x40) = CONST 
    0xeca: MSTORE vec8(0x40), vec7
    0xecc: vecc(0x3) = CONST 
    0xecf: MSTORE vec4, vecc(0x3)
    0xed0: ved0(0x20) = CONST 
    0xed2: ved2 = ADD ved0(0x20), vec4
    0xed3: ved3(0x4359430000000000000000000000000000000000000000000000000000000000) = CONST 
    0xef5: MSTORE ved2, ved3(0x4359430000000000000000000000000000000000000000000000000000000000)
    0xefa: JUMP v58a(0x591)

    Begin block 0x591
    prev=[0xec0], succ=[0x5b6]
    =================================
    0x592: v592(0x40) = CONST 
    0x594: v594 = MLOAD v592(0x40)
    0x597: v597(0x20) = CONST 
    0x599: v599 = ADD v597(0x20), v594
    0x59c: v59c = SUB v599, v594
    0x59e: MSTORE v594, v59c
    0x5a2: v5a2 = MLOAD vec4
    0x5a4: MSTORE v599, v5a2
    0x5a5: v5a5(0x20) = CONST 
    0x5a7: v5a7 = ADD v5a5(0x20), v599
    0x5ab: v5ab = MLOAD vec4
    0x5ad: v5ad(0x20) = CONST 
    0x5af: v5af = ADD v5ad(0x20), vec4
    0x5b4: v5b4(0x0) = CONST 
    0x4912: v4912(0x5b6) = CONST 
    0x4932: JUMP v4912(0x5b6)

    Begin block 0x5b6
    prev=[0x591, 0x5bf], succ=[0x5bf, 0x5d1]
    =================================
    0x5b6_0x0: v5b6_0 = PHI v5b4(0x0), v5ca
    0x5b9: v5b9 = LT v5b6_0, v5ab
    0x5ba: v5ba = ISZERO v5b9
    0x5bb: v5bb(0x5d1) = CONST 
    0x5be: JUMPI v5bb(0x5d1), v5ba

    Begin block 0x5bf
    prev=[0x5b6], succ=[0x5b6]
    =================================
    0x5bf_0x0: v5bf_0 = PHI v5b4(0x0), v5ca
    0x5c1: v5c1 = ADD v5af, v5bf_0
    0x5c2: v5c2 = MLOAD v5c1
    0x5c5: v5c5 = ADD v5a7, v5bf_0
    0x5c6: MSTORE v5c5, v5c2
    0x5c7: v5c7(0x20) = CONST 
    0x5ca: v5ca = ADD v5bf_0, v5c7(0x20)
    0x5cd: v5cd(0x5b6) = CONST 
    0x5d0: JUMP v5cd(0x5b6)

    Begin block 0x5d1
    prev=[0x5b6], succ=[0x5e5, 0x5fe]
    =================================
    0x5da: v5da = ADD v5ab, v5a7
    0x5dc: v5dc(0x1f) = CONST 
    0x5de: v5de = AND v5dc(0x1f), v5ab
    0x5e0: v5e0 = ISZERO v5de
    0x5e1: v5e1(0x5fe) = CONST 
    0x5e4: JUMPI v5e1(0x5fe), v5e0

    Begin block 0x5e5
    prev=[0x5d1], succ=[0x5fe]
    =================================
    0x5e7: v5e7 = SUB v5da, v5de
    0x5e9: v5e9 = MLOAD v5e7
    0x5ea: v5ea(0x1) = CONST 
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef = SUB v5ed(0x20), v5de
    0x5f0: v5f0(0x100) = CONST 
    0x5f3: v5f3 = EXP v5f0(0x100), v5ef
    0x5f4: v5f4 = SUB v5f3, v5ea(0x1)
    0x5f5: v5f5 = NOT v5f4
    0x5f6: v5f6 = AND v5f5, v5e9
    0x5f8: MSTORE v5e7, v5f6
    0x5f9: v5f9(0x20) = CONST 
    0x5fb: v5fb = ADD v5f9(0x20), v5e7
    0x5312: v5312(0x5fe) = CONST 
    0x5332: JUMP v5312(0x5fe)

    Begin block 0x5fe
    prev=[0x5d1, 0x5e5], succ=[]
    =================================
    0x5fe_0x1: v5fe_1 = PHI v5da, v5fb
    0x604: v604(0x40) = CONST 
    0x606: v606 = MLOAD v604(0x40)
    0x609: v609 = SUB v5fe_1, v606
    0x60b: RETURN v606, v609

}

function NAME()() public {
    Begin block 0x60c
    prev=[], succ=[0x613, 0x617]
    =================================
    0x60d: v60d = CALLVALUE 
    0x60e: v60e = ISZERO v60d
    0x60f: v60f(0x617) = CONST 
    0x612: JUMPI v60f(0x617), v60e

    Begin block 0x613
    prev=[0x60c], succ=[]
    =================================
    0x613: v613(0x0) = CONST 
    0x616: REVERT v613(0x0), v613(0x0)

    Begin block 0x617
    prev=[0x60c], succ=[0xefb]
    =================================
    0x618: v618(0x61f) = CONST 
    0x61b: v61b(0xefb) = CONST 
    0x61e: JUMP v61b(0xefb)

    Begin block 0xefb
    prev=[0x617], succ=[0x61f]
    =================================
    0xefc: vefc(0x40) = CONST 
    0xeff: veff = MLOAD vefc(0x40)
    0xf02: vf02 = ADD veff, vefc(0x40)
    0xf03: vf03(0x40) = CONST 
    0xf05: MSTORE vf03(0x40), vf02
    0xf07: vf07(0x11) = CONST 
    0xf0a: MSTORE veff, vf07(0x11)
    0xf0b: vf0b(0x20) = CONST 
    0xf0d: vf0d = ADD vf0b(0x20), veff
    0xf0e: vf0e(0x63727970746f2d796f75436f6c6c656374000000000000000000000000000000) = CONST 
    0xf30: MSTORE vf0d, vf0e(0x63727970746f2d796f75436f6c6c656374000000000000000000000000000000)
    0xf33: JUMP v618(0x61f)

    Begin block 0x61f
    prev=[0xefb], succ=[0x644]
    =================================
    0x620: v620(0x40) = CONST 
    0x622: v622 = MLOAD v620(0x40)
    0x625: v625(0x20) = CONST 
    0x627: v627 = ADD v625(0x20), v622
    0x62a: v62a = SUB v627, v622
    0x62c: MSTORE v622, v62a
    0x630: v630 = MLOAD veff
    0x632: MSTORE v627, v630
    0x633: v633(0x20) = CONST 
    0x635: v635 = ADD v633(0x20), v627
    0x639: v639 = MLOAD veff
    0x63b: v63b(0x20) = CONST 
    0x63d: v63d = ADD v63b(0x20), veff
    0x642: v642(0x0) = CONST 
    0x5d12: v5d12(0x644) = CONST 
    0x5d32: JUMP v5d12(0x644)

    Begin block 0x644
    prev=[0x61f, 0x64d], succ=[0x64d, 0x65f]
    =================================
    0x644_0x0: v644_0 = PHI v642(0x0), v658
    0x647: v647 = LT v644_0, v639
    0x648: v648 = ISZERO v647
    0x649: v649(0x65f) = CONST 
    0x64c: JUMPI v649(0x65f), v648

    Begin block 0x64d
    prev=[0x644], succ=[0x644]
    =================================
    0x64d_0x0: v64d_0 = PHI v642(0x0), v658
    0x64f: v64f = ADD v63d, v64d_0
    0x650: v650 = MLOAD v64f
    0x653: v653 = ADD v635, v64d_0
    0x654: MSTORE v653, v650
    0x655: v655(0x20) = CONST 
    0x658: v658 = ADD v64d_0, v655(0x20)
    0x65b: v65b(0x644) = CONST 
    0x65e: JUMP v65b(0x644)

    Begin block 0x65f
    prev=[0x644], succ=[0x673, 0x68c]
    =================================
    0x668: v668 = ADD v639, v635
    0x66a: v66a(0x1f) = CONST 
    0x66c: v66c = AND v66a(0x1f), v639
    0x66e: v66e = ISZERO v66c
    0x66f: v66f(0x68c) = CONST 
    0x672: JUMPI v66f(0x68c), v66e

    Begin block 0x673
    prev=[0x65f], succ=[0x68c]
    =================================
    0x675: v675 = SUB v668, v66c
    0x677: v677 = MLOAD v675
    0x678: v678(0x1) = CONST 
    0x67b: v67b(0x20) = CONST 
    0x67d: v67d = SUB v67b(0x20), v66c
    0x67e: v67e(0x100) = CONST 
    0x681: v681 = EXP v67e(0x100), v67d
    0x682: v682 = SUB v681, v678(0x1)
    0x683: v683 = NOT v682
    0x684: v684 = AND v683, v677
    0x686: MSTORE v675, v684
    0x687: v687(0x20) = CONST 
    0x689: v689 = ADD v687(0x20), v675
    0x6712: v6712(0x68c) = CONST 
    0x6732: JUMP v6712(0x68c)

    Begin block 0x68c
    prev=[0x65f, 0x673], succ=[]
    =================================
    0x68c_0x1: v68c_1 = PHI v668, v689
    0x692: v692(0x40) = CONST 
    0x694: v694 = MLOAD v692(0x40)
    0x697: v697 = SUB v68c_1, v694
    0x699: RETURN v694, v697

}

function transfer(address,uint256)() public {
    Begin block 0x69a
    prev=[], succ=[0x6a1, 0x6a5]
    =================================
    0x69b: v69b = CALLVALUE 
    0x69c: v69c = ISZERO v69b
    0x69d: v69d(0x6a5) = CONST 
    0x6a0: JUMPI v69d(0x6a5), v69c

    Begin block 0x6a1
    prev=[0x69a], succ=[]
    =================================
    0x6a1: v6a1(0x0) = CONST 
    0x6a4: REVERT v6a1(0x0), v6a1(0x0)

    Begin block 0x6a5
    prev=[0x69a], succ=[0x6da]
    =================================
    0x6a6: v6a6(0x6da) = CONST 
    0x6a9: v6a9(0x4) = CONST 
    0x6ad: v6ad = CALLDATALOAD v6a9(0x4)
    0x6ae: v6ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c3: v6c3 = AND v6ae(0xffffffffffffffffffffffffffffffffffffffff), v6ad
    0x6c5: v6c5(0x20) = CONST 
    0x6c7: v6c7(0x24) = ADD v6c5(0x20), v6a9(0x4)
    0x6cc: v6cc = CALLDATALOAD v6c7(0x24)
    0x6ce: v6ce(0x20) = CONST 
    0x6d0: v6d0(0x44) = ADD v6ce(0x20), v6c7(0x24)
    0x6d6: v6d6(0xf34) = CONST 
    0x6d9: CALLPRIVATE v6d6(0xf34), v6cc, v6c3, v6a6(0x6da)

    Begin block 0x6da
    prev=[0x6a5], succ=[]
    =================================
    0x6db: STOP 

}

function createPromoCollectible(uint256,address,uint256)() public {
    Begin block 0x6dc
    prev=[], succ=[0x6e3, 0x6e7]
    =================================
    0x6dd: v6dd = CALLVALUE 
    0x6de: v6de = ISZERO v6dd
    0x6df: v6df(0x6e7) = CONST 
    0x6e2: JUMPI v6df(0x6e7), v6de

    Begin block 0x6e3
    prev=[0x6dc], succ=[]
    =================================
    0x6e3: v6e3(0x0) = CONST 
    0x6e6: REVERT v6e3(0x0), v6e3(0x0)

    Begin block 0x6e7
    prev=[0x6dc], succ=[0x725]
    =================================
    0x6e8: v6e8(0x725) = CONST 
    0x6eb: v6eb(0x4) = CONST 
    0x6ef: v6ef = CALLDATALOAD v6eb(0x4)
    0x6f1: v6f1(0x20) = CONST 
    0x6f3: v6f3(0x24) = ADD v6f1(0x20), v6eb(0x4)
    0x6f8: v6f8 = CALLDATALOAD v6f3(0x24)
    0x6f9: v6f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x70e: v70e = AND v6f9(0xffffffffffffffffffffffffffffffffffffffff), v6f8
    0x710: v710(0x20) = CONST 
    0x712: v712(0x44) = ADD v710(0x20), v6f3(0x24)
    0x717: v717 = CALLDATALOAD v712(0x44)
    0x719: v719(0x20) = CONST 
    0x71b: v71b(0x64) = ADD v719(0x20), v712(0x44)
    0x721: v721(0xf6c) = CONST 
    0x724: CALLPRIVATE v721(0xf6c), v717, v70e, v6ef, v6e8(0x725)

    Begin block 0x725
    prev=[0x6e7], succ=[]
    =================================
    0x726: STOP 

}

function cooAddress()() public {
    Begin block 0x727
    prev=[], succ=[0x72e, 0x732]
    =================================
    0x728: v728 = CALLVALUE 
    0x729: v729 = ISZERO v728
    0x72a: v72a(0x732) = CONST 
    0x72d: JUMPI v72a(0x732), v729

    Begin block 0x72e
    prev=[0x727], succ=[]
    =================================
    0x72e: v72e(0x0) = CONST 
    0x731: REVERT v72e(0x0), v72e(0x0)

    Begin block 0x732
    prev=[0x727], succ=[0x10e6]
    =================================
    0x733: v733(0x73a) = CONST 
    0x736: v736(0x10e6) = CONST 
    0x739: JUMP v736(0x10e6)

    Begin block 0x10e6
    prev=[0x732], succ=[0x73a]
    =================================
    0x10e7: v10e7(0x9) = CONST 
    0x10e9: v10e9(0x0) = CONST 
    0x10ec: v10ec = SLOAD v10e7(0x9)
    0x10ee: v10ee(0x100) = CONST 
    0x10f1: v10f1(0x1) = EXP v10ee(0x100), v10e9(0x0)
    0x10f3: v10f3 = DIV v10ec, v10f1(0x1)
    0x10f4: v10f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1109: v1109 = AND v10f4(0xffffffffffffffffffffffffffffffffffffffff), v10f3
    0x110b: JUMP v733(0x73a)

    Begin block 0x73a
    prev=[0x10e6], succ=[]
    =================================
    0x73b: v73b(0x40) = CONST 
    0x73d: v73d = MLOAD v73b(0x40)
    0x740: v740(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x755: v755 = AND v740(0xffffffffffffffffffffffffffffffffffffffff), v1109
    0x756: v756(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76b: v76b = AND v756(0xffffffffffffffffffffffffffffffffffffffff), v755
    0x76d: MSTORE v73d, v76b
    0x76e: v76e(0x20) = CONST 
    0x770: v770 = ADD v76e(0x20), v73d
    0x774: v774(0x40) = CONST 
    0x776: v776 = MLOAD v774(0x40)
    0x779: v779 = SUB v770, v776
    0x77b: RETURN v776, v779

}

function takeOwnership(uint256)() public {
    Begin block 0x77c
    prev=[], succ=[0x783, 0x787]
    =================================
    0x77d: v77d = CALLVALUE 
    0x77e: v77e = ISZERO v77d
    0x77f: v77f(0x787) = CONST 
    0x782: JUMPI v77f(0x787), v77e

    Begin block 0x783
    prev=[0x77c], succ=[]
    =================================
    0x783: v783(0x0) = CONST 
    0x786: REVERT v783(0x0), v783(0x0)

    Begin block 0x787
    prev=[0x77c], succ=[0x79d]
    =================================
    0x788: v788(0x79d) = CONST 
    0x78b: v78b(0x4) = CONST 
    0x78f: v78f = CALLDATALOAD v78b(0x4)
    0x791: v791(0x20) = CONST 
    0x793: v793(0x24) = ADD v791(0x20), v78b(0x4)
    0x799: v799(0x110c) = CONST 
    0x79c: CALLPRIVATE v799(0x110c), v78f, v788(0x79d)

    Begin block 0x79d
    prev=[0x787], succ=[]
    =================================
    0x79e: STOP 

}

function priceOf(uint256)() public {
    Begin block 0x79f
    prev=[], succ=[0x7a6, 0x7aa]
    =================================
    0x7a0: v7a0 = CALLVALUE 
    0x7a1: v7a1 = ISZERO v7a0
    0x7a2: v7a2(0x7aa) = CONST 
    0x7a5: JUMPI v7a2(0x7aa), v7a1

    Begin block 0x7a6
    prev=[0x79f], succ=[]
    =================================
    0x7a6: v7a6(0x0) = CONST 
    0x7a9: REVERT v7a6(0x0), v7a6(0x0)

    Begin block 0x7aa
    prev=[0x79f], succ=[0x7c0]
    =================================
    0x7ab: v7ab(0x7c0) = CONST 
    0x7ae: v7ae(0x4) = CONST 
    0x7b2: v7b2 = CALLDATALOAD v7ae(0x4)
    0x7b4: v7b4(0x20) = CONST 
    0x7b6: v7b6(0x24) = ADD v7b4(0x20), v7ae(0x4)
    0x7bc: v7bc(0x1181) = CONST 
    0x7bf: v7bf_0 = CALLPRIVATE v7bc(0x1181), v7b2, v7ab(0x7c0)

    Begin block 0x7c0
    prev=[0x7aa], succ=[]
    =================================
    0x7c1: v7c1(0x40) = CONST 
    0x7c3: v7c3 = MLOAD v7c1(0x40)
    0x7c7: MSTORE v7c3, v7bf_0
    0x7c8: v7c8(0x20) = CONST 
    0x7ca: v7ca = ADD v7c8(0x20), v7c3
    0x7ce: v7ce(0x40) = CONST 
    0x7d0: v7d0 = MLOAD v7ce(0x40)
    0x7d3: v7d3 = SUB v7ca, v7d0
    0x7d5: RETURN v7d0, v7d3

}

function collectibleIndexToOwner(uint256)() public {
    Begin block 0x7d6
    prev=[], succ=[0x7dd, 0x7e1]
    =================================
    0x7d7: v7d7 = CALLVALUE 
    0x7d8: v7d8 = ISZERO v7d7
    0x7d9: v7d9(0x7e1) = CONST 
    0x7dc: JUMPI v7d9(0x7e1), v7d8

    Begin block 0x7dd
    prev=[0x7d6], succ=[]
    =================================
    0x7dd: v7dd(0x0) = CONST 
    0x7e0: REVERT v7dd(0x0), v7dd(0x0)

    Begin block 0x7e1
    prev=[0x7d6], succ=[0x11ad]
    =================================
    0x7e2: v7e2(0x7f7) = CONST 
    0x7e5: v7e5(0x4) = CONST 
    0x7e9: v7e9 = CALLDATALOAD v7e5(0x4)
    0x7eb: v7eb(0x20) = CONST 
    0x7ed: v7ed(0x24) = ADD v7eb(0x20), v7e5(0x4)
    0x7f3: v7f3(0x11ad) = CONST 
    0x7f6: JUMP v7f3(0x11ad)

    Begin block 0x11ad
    prev=[0x7e1], succ=[0x7f7]
    =================================
    0x11ae: v11ae(0x4) = CONST 
    0x11b0: v11b0(0x20) = CONST 
    0x11b2: MSTORE v11b0(0x20), v11ae(0x4)
    0x11b4: v11b4(0x0) = CONST 
    0x11b6: MSTORE v11b4(0x0), v7e9
    0x11b7: v11b7(0x40) = CONST 
    0x11b9: v11b9(0x0) = CONST 
    0x11bb: v11bb = SHA3 v11b9(0x0), v11b7(0x40)
    0x11bc: v11bc(0x0) = CONST 
    0x11c0: v11c0 = SLOAD v11bb
    0x11c2: v11c2(0x100) = CONST 
    0x11c5: v11c5(0x1) = EXP v11c2(0x100), v11bc(0x0)
    0x11c7: v11c7 = DIV v11c0, v11c5(0x1)
    0x11c8: v11c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11dd: v11dd = AND v11c8(0xffffffffffffffffffffffffffffffffffffffff), v11c7
    0x11df: JUMP v7e2(0x7f7)

    Begin block 0x7f7
    prev=[0x11ad], succ=[]
    =================================
    0x7f8: v7f8(0x40) = CONST 
    0x7fa: v7fa = MLOAD v7f8(0x40)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x812: v812 = AND v7fd(0xffffffffffffffffffffffffffffffffffffffff), v11dd
    0x813: v813(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x828: v828 = AND v813(0xffffffffffffffffffffffffffffffffffffffff), v812
    0x82a: MSTORE v7fa, v828
    0x82b: v82b(0x20) = CONST 
    0x82d: v82d = ADD v82b(0x20), v7fa
    0x831: v831(0x40) = CONST 
    0x833: v833 = MLOAD v831(0x40)
    0x836: v836 = SUB v82d, v833
    0x838: RETURN v833, v836

}

function purchase(uint256)() public {
    Begin block 0x839
    prev=[], succ=[0x84f]
    =================================
    0x83a: v83a(0x84f) = CONST 
    0x83d: v83d(0x4) = CONST 
    0x841: v841 = CALLDATALOAD v83d(0x4)
    0x843: v843(0x20) = CONST 
    0x845: v845(0x24) = ADD v843(0x20), v83d(0x4)
    0x84b: v84b(0x11e0) = CONST 
    0x84e: CALLPRIVATE v84b(0x11e0), v841, v83a(0x84f)

    Begin block 0x84f
    prev=[0x839], succ=[]
    =================================
    0x850: STOP 

}

function SYMBOL()() public {
    Begin block 0x851
    prev=[], succ=[0x858, 0x85c]
    =================================
    0x852: v852 = CALLVALUE 
    0x853: v853 = ISZERO v852
    0x854: v854(0x85c) = CONST 
    0x857: JUMPI v854(0x85c), v853

    Begin block 0x858
    prev=[0x851], succ=[]
    =================================
    0x858: v858(0x0) = CONST 
    0x85b: REVERT v858(0x0), v858(0x0)

    Begin block 0x85c
    prev=[0x851], succ=[0x14fe]
    =================================
    0x85d: v85d(0x864) = CONST 
    0x860: v860(0x14fe) = CONST 
    0x863: JUMP v860(0x14fe)

    Begin block 0x14fe
    prev=[0x85c], succ=[0x864]
    =================================
    0x14ff: v14ff(0x40) = CONST 
    0x1502: v1502 = MLOAD v14ff(0x40)
    0x1505: v1505 = ADD v1502, v14ff(0x40)
    0x1506: v1506(0x40) = CONST 
    0x1508: MSTORE v1506(0x40), v1505
    0x150a: v150a(0x3) = CONST 
    0x150d: MSTORE v1502, v150a(0x3)
    0x150e: v150e(0x20) = CONST 
    0x1510: v1510 = ADD v150e(0x20), v1502
    0x1511: v1511(0x4359430000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1533: MSTORE v1510, v1511(0x4359430000000000000000000000000000000000000000000000000000000000)
    0x1536: JUMP v85d(0x864)

    Begin block 0x864
    prev=[0x14fe], succ=[0x889]
    =================================
    0x865: v865(0x40) = CONST 
    0x867: v867 = MLOAD v865(0x40)
    0x86a: v86a(0x20) = CONST 
    0x86c: v86c = ADD v86a(0x20), v867
    0x86f: v86f = SUB v86c, v867
    0x871: MSTORE v867, v86f
    0x875: v875 = MLOAD v1502
    0x877: MSTORE v86c, v875
    0x878: v878(0x20) = CONST 
    0x87a: v87a = ADD v878(0x20), v86c
    0x87e: v87e = MLOAD v1502
    0x880: v880(0x20) = CONST 
    0x882: v882 = ADD v880(0x20), v1502
    0x887: v887(0x0) = CONST 
    0x7112: v7112(0x889) = CONST 
    0x7132: JUMP v7112(0x889)

    Begin block 0x889
    prev=[0x864, 0x892], succ=[0x892, 0x8a4]
    =================================
    0x889_0x0: v889_0 = PHI v887(0x0), v89d
    0x88c: v88c = LT v889_0, v87e
    0x88d: v88d = ISZERO v88c
    0x88e: v88e(0x8a4) = CONST 
    0x891: JUMPI v88e(0x8a4), v88d

    Begin block 0x892
    prev=[0x889], succ=[0x889]
    =================================
    0x892_0x0: v892_0 = PHI v887(0x0), v89d
    0x894: v894 = ADD v882, v892_0
    0x895: v895 = MLOAD v894
    0x898: v898 = ADD v87a, v892_0
    0x899: MSTORE v898, v895
    0x89a: v89a(0x20) = CONST 
    0x89d: v89d = ADD v892_0, v89a(0x20)
    0x8a0: v8a0(0x889) = CONST 
    0x8a3: JUMP v8a0(0x889)

    Begin block 0x8a4
    prev=[0x889], succ=[0x8b8, 0x8d1]
    =================================
    0x8ad: v8ad = ADD v87e, v87a
    0x8af: v8af(0x1f) = CONST 
    0x8b1: v8b1 = AND v8af(0x1f), v87e
    0x8b3: v8b3 = ISZERO v8b1
    0x8b4: v8b4(0x8d1) = CONST 
    0x8b7: JUMPI v8b4(0x8d1), v8b3

    Begin block 0x8b8
    prev=[0x8a4], succ=[0x8d1]
    =================================
    0x8ba: v8ba = SUB v8ad, v8b1
    0x8bc: v8bc = MLOAD v8ba
    0x8bd: v8bd(0x1) = CONST 
    0x8c0: v8c0(0x20) = CONST 
    0x8c2: v8c2 = SUB v8c0(0x20), v8b1
    0x8c3: v8c3(0x100) = CONST 
    0x8c6: v8c6 = EXP v8c3(0x100), v8c2
    0x8c7: v8c7 = SUB v8c6, v8bd(0x1)
    0x8c8: v8c8 = NOT v8c7
    0x8c9: v8c9 = AND v8c8, v8bc
    0x8cb: MSTORE v8ba, v8c9
    0x8cc: v8cc(0x20) = CONST 
    0x8ce: v8ce = ADD v8cc(0x20), v8ba
    0x7b12: v7b12(0x8d1) = CONST 
    0x7b32: JUMP v7b12(0x8d1)

    Begin block 0x8d1
    prev=[0x8a4, 0x8b8], succ=[]
    =================================
    0x8d1_0x1: v8d1_1 = PHI v8ad, v8ce
    0x8d7: v8d7(0x40) = CONST 
    0x8d9: v8d9 = MLOAD v8d7(0x40)
    0x8dc: v8dc = SUB v8d1_1, v8d9
    0x8de: RETURN v8d9, v8dc

}

function 0xa1e(va1earg0, va1earg1) private {
    Begin block 0xa1e
    prev=[], succ=[0xa75, 0xac7]
    =================================
    0xa1f: va1f(0x8) = CONST 
    0xa21: va21(0x0) = CONST 
    0xa24: va24 = SLOAD va1f(0x8)
    0xa26: va26(0x100) = CONST 
    0xa29: va29(0x1) = EXP va26(0x100), va21(0x0)
    0xa2b: va2b = DIV va24, va29(0x1)
    0xa2c: va2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa41: va41 = AND va2c(0xffffffffffffffffffffffffffffffffffffffff), va2b
    0xa42: va42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa57: va57 = AND va42(0xffffffffffffffffffffffffffffffffffffffff), va41
    0xa58: va58 = CALLER 
    0xa59: va59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6e: va6e = AND va59(0xffffffffffffffffffffffffffffffffffffffff), va58
    0xa6f: va6f = EQ va6e, va57
    0xa71: va71(0xac7) = CONST 
    0xa74: JUMPI va71(0xac7), va6f

    Begin block 0xa75
    prev=[0xa1e], succ=[0xac7]
    =================================
    0xa76: va76(0x9) = CONST 
    0xa78: va78(0x0) = CONST 
    0xa7b: va7b = SLOAD va76(0x9)
    0xa7d: va7d(0x100) = CONST 
    0xa80: va80(0x1) = EXP va7d(0x100), va78(0x0)
    0xa82: va82 = DIV va7b, va80(0x1)
    0xa83: va83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa98: va98 = AND va83(0xffffffffffffffffffffffffffffffffffffffff), va82
    0xa99: va99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaae: vaae = AND va99(0xffffffffffffffffffffffffffffffffffffffff), va98
    0xaaf: vaaf = CALLER 
    0xab0: vab0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac5: vac5 = AND vab0(0xffffffffffffffffffffffffffffffffffffffff), vaaf
    0xac6: vac6 = EQ vac5, vaae
    0x8512: v8512(0xac7) = CONST 
    0x8532: JUMP v8512(0xac7)

    Begin block 0xac7
    prev=[0xa1e, 0xa75], succ=[0xace, 0xad2]
    =================================
    0xac7_0x0: vac7_0 = PHI va6f, vac6
    0xac8: vac8 = ISZERO vac7_0
    0xac9: vac9 = ISZERO vac8
    0xaca: vaca(0xad2) = CONST 
    0xacd: JUMPI vaca(0xad2), vac9

    Begin block 0xace
    prev=[0xac7], succ=[]
    =================================
    0xace: vace(0x0) = CONST 
    0xad1: REVERT vace(0x0), vace(0x0)

    Begin block 0xad2
    prev=[0xac7], succ=[0xadb]
    =================================
    0xad3: vad3(0xadb) = CONST 
    0xad7: vad7(0x15a3) = CONST 
    0xada: CALLPRIVATE vad7(0x15a3), va1earg0, vad3(0xadb)

    Begin block 0xadb
    prev=[0xad2], succ=[]
    =================================
    0xadd: RETURNPRIVATE va1earg1

}

function 0xaed(vaedarg0, vaedarg1, vaedarg2, vaedarg3) private {
    Begin block 0xaed
    prev=[], succ=[0xaf7]
    =================================
    0xaee: vaee(0xaf7) = CONST 
    0xaf3: vaf3(0x1537) = CONST 
    0xaf6: vaf6_0 = CALLPRIVATE vaf3(0x1537), vaedarg0, vaedarg2, vaee(0xaf7)

    Begin block 0xaf7
    prev=[0xaed], succ=[0xafe, 0xb02]
    =================================
    0xaf8: vaf8 = ISZERO vaf6_0
    0xaf9: vaf9 = ISZERO vaf8
    0xafa: vafa(0xb02) = CONST 
    0xafd: JUMPI vafa(0xb02), vaf9

    Begin block 0xafe
    prev=[0xaf7], succ=[]
    =================================
    0xafe: vafe(0x0) = CONST 
    0xb01: REVERT vafe(0x0), vafe(0x0)

    Begin block 0xb02
    prev=[0xaf7], succ=[0xb0c]
    =================================
    0xb03: vb03(0xb0c) = CONST 
    0xb08: vb08(0x16b1) = CONST 
    0xb0b: vb0b_0 = CALLPRIVATE vb08(0x16b1), vaedarg0, vaedarg1, vb03(0xb0c)

    Begin block 0xb0c
    prev=[0xb02], succ=[0xb13, 0xb17]
    =================================
    0xb0d: vb0d = ISZERO vb0b_0
    0xb0e: vb0e = ISZERO vb0d
    0xb0f: vb0f(0xb17) = CONST 
    0xb12: JUMPI vb0f(0xb17), vb0e

    Begin block 0xb13
    prev=[0xb0c], succ=[]
    =================================
    0xb13: vb13(0x0) = CONST 
    0xb16: REVERT vb13(0x0), vb13(0x0)

    Begin block 0xb17
    prev=[0xb0c], succ=[0xb20]
    =================================
    0xb18: vb18(0xb20) = CONST 
    0xb1c: vb1c(0x171d) = CONST 
    0xb1f: vb1f_0 = CALLPRIVATE vb1c(0x171d), vaedarg1, vb18(0xb20)

    Begin block 0xb20
    prev=[0xb17], succ=[0xb27, 0xb2b]
    =================================
    0xb21: vb21 = ISZERO vb1f_0
    0xb22: vb22 = ISZERO vb21
    0xb23: vb23(0xb2b) = CONST 
    0xb26: JUMPI vb23(0xb2b), vb22

    Begin block 0xb27
    prev=[0xb20], succ=[]
    =================================
    0xb27: vb27(0x0) = CONST 
    0xb2a: REVERT vb27(0x0), vb27(0x0)

    Begin block 0xb2b
    prev=[0xb20], succ=[0xb36]
    =================================
    0xb2c: vb2c(0xb36) = CONST 
    0xb32: vb32(0x1756) = CONST 
    0xb35: CALLPRIVATE vb32(0x1756), vaedarg0, vaedarg1, vaedarg2, vb2c(0xb36)

    Begin block 0xb36
    prev=[0xb2b], succ=[]
    =================================
    0xb3a: RETURNPRIVATE vaedarg3

}

function 0xd26(vd26arg0, vd26arg1) private {
    Begin block 0xd26
    prev=[], succ=[0xd96, 0xd9a]
    =================================
    0xd27: vd27(0x0) = CONST 
    0xd29: vd29(0x4) = CONST 
    0xd2b: vd2b(0x0) = CONST 
    0xd2f: MSTORE vd2b(0x0), vd26arg0
    0xd30: vd30(0x20) = CONST 
    0xd32: vd32(0x20) = ADD vd30(0x20), vd2b(0x0)
    0xd35: MSTORE vd32(0x20), vd29(0x4)
    0xd36: vd36(0x20) = CONST 
    0xd38: vd38(0x40) = ADD vd36(0x20), vd32(0x20)
    0xd39: vd39(0x0) = CONST 
    0xd3b: vd3b = SHA3 vd39(0x0), vd38(0x40)
    0xd3c: vd3c(0x0) = CONST 
    0xd3f: vd3f = SLOAD vd3b
    0xd41: vd41(0x100) = CONST 
    0xd44: vd44(0x1) = EXP vd41(0x100), vd3c(0x0)
    0xd46: vd46 = DIV vd3f, vd44(0x1)
    0xd47: vd47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5c: vd5c = AND vd47(0xffffffffffffffffffffffffffffffffffffffff), vd46
    0xd5f: vd5f(0x0) = CONST 
    0xd61: vd61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd76: vd76(0x0) = AND vd61(0xffffffffffffffffffffffffffffffffffffffff), vd5f(0x0)
    0xd78: vd78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8d: vd8d = AND vd78(0xffffffffffffffffffffffffffffffffffffffff), vd5c
    0xd8e: vd8e = EQ vd8d, vd76(0x0)
    0xd8f: vd8f = ISZERO vd8e
    0xd90: vd90 = ISZERO vd8f
    0xd91: vd91 = ISZERO vd90
    0xd92: vd92(0xd9a) = CONST 
    0xd95: JUMPI vd92(0xd9a), vd91

    Begin block 0xd96
    prev=[0xd26], succ=[]
    =================================
    0xd96: vd96(0x0) = CONST 
    0xd99: REVERT vd96(0x0), vd96(0x0)

    Begin block 0xd9a
    prev=[0xd26], succ=[]
    =================================
    0xd9e: RETURNPRIVATE vd26arg1, vd5c

}

function 0xde8(vde8arg0, vde8arg1) private {
    Begin block 0xde8
    prev=[], succ=[0xe47, 0xe4c]
    =================================
    0xde9: vde9(0x0) = CONST 
    0xdec: vdec(0x0) = CONST 
    0xdf2: vdf2(0x7) = CONST 
    0xdf4: vdf4(0x0) = CONST 
    0xdf8: MSTORE vdf4(0x0), vde8arg0
    0xdf9: vdf9(0x20) = CONST 
    0xdfb: vdfb(0x20) = ADD vdf9(0x20), vdf4(0x0)
    0xdfe: MSTORE vdfb(0x20), vdf2(0x7)
    0xdff: vdff(0x20) = CONST 
    0xe01: ve01(0x40) = ADD vdff(0x20), vdfb(0x20)
    0xe02: ve02(0x0) = CONST 
    0xe04: ve04 = SHA3 ve02(0x0), ve01(0x40)
    0xe05: ve05 = SLOAD ve04
    0xe08: ve08(0x4) = CONST 
    0xe0a: ve0a(0x0) = CONST 
    0xe0e: MSTORE ve0a(0x0), vde8arg0
    0xe0f: ve0f(0x20) = CONST 
    0xe11: ve11(0x20) = ADD ve0f(0x20), ve0a(0x0)
    0xe14: MSTORE ve11(0x20), ve08(0x4)
    0xe15: ve15(0x20) = CONST 
    0xe17: ve17(0x40) = ADD ve15(0x20), ve11(0x20)
    0xe18: ve18(0x0) = CONST 
    0xe1a: ve1a = SHA3 ve18(0x0), ve17(0x40)
    0xe1b: ve1b(0x0) = CONST 
    0xe1e: ve1e = SLOAD ve1a
    0xe20: ve20(0x100) = CONST 
    0xe23: ve23(0x1) = EXP ve20(0x100), ve1b(0x0)
    0xe25: ve25 = DIV ve1e, ve23(0x1)
    0xe26: ve26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3b: ve3b = AND ve26(0xffffffffffffffffffffffffffffffffffffffff), ve25
    0xe3e: ve3e(0x0) = CONST 
    0xe41: ve41 = EQ ve05, ve3e(0x0)
    0xe42: ve42 = ISZERO ve41
    0xe43: ve43(0xe4c) = CONST 
    0xe46: JUMPI ve43(0xe4c), ve42

    Begin block 0xe47
    prev=[0xde8], succ=[0xe4c]
    =================================
    0xe47: ve47(0x1) = CONST 
    0xe49: ve49 = SLOAD ve47(0x1)
    0x8f12: v8f12(0xe4c) = CONST 
    0x8f32: JUMP v8f12(0xe4c)

    Begin block 0xe4c
    prev=[0xde8, 0xe47], succ=[0xe57, 0xe72]
    =================================
    0xe4c_0x2: ve4c_2 = PHI ve05, ve49
    0xe4d: ve4d(0x2) = CONST 
    0xe4f: ve4f = SLOAD ve4d(0x2)
    0xe51: ve51 = LT ve4c_2, ve4f
    0xe52: ve52 = ISZERO ve51
    0xe53: ve53(0xe72) = CONST 
    0xe56: JUMPI ve53(0xe72), ve52

    Begin block 0xe57
    prev=[0xe4c], succ=[0xe64]
    =================================
    0xe57: ve57(0xe6b) = CONST 
    0xe57_0x2: ve57_2 = PHI ve05, ve49
    0xe5a: ve5a(0xe64) = CONST 
    0xe5e: ve5e(0xc8) = CONST 
    0xe60: ve60(0x1958) = CONST 
    0xe63: ve63_0 = CALLPRIVATE ve60(0x1958), ve5e(0xc8), ve57_2, ve5a(0xe64)

    Begin block 0xe64
    prev=[0xe57], succ=[0xe6b]
    =================================
    0xe65: ve65(0x5e) = CONST 
    0xe67: ve67(0x1993) = CONST 
    0xe6a: ve6a_0 = CALLPRIVATE ve67(0x1993), ve65(0x5e), ve63_0, ve57(0xe6b)

    Begin block 0xe6b
    prev=[0xe64], succ=[0x22284]
    =================================
    0xe6e: ve6e(0x22284) = CONST 
    0xe71: JUMP ve6e(0x22284)

    Begin block 0x22284
    prev=[0xe6b], succ=[]
    =================================
    0x22284_0x2: v22284_2 = PHI ve05, ve49
    0x2228a: RETURNPRIVATE vde8arg1, ve6a_0, ve3b, v22284_2, vde8arg0

    Begin block 0xe72
    prev=[0xe4c], succ=[0xe7d, 0xe98]
    =================================
    0xe72_0x2: ve72_2 = PHI ve05, ve49
    0xe73: ve73(0x3) = CONST 
    0xe75: ve75 = SLOAD ve73(0x3)
    0xe77: ve77 = LT ve72_2, ve75
    0xe78: ve78 = ISZERO ve77
    0xe79: ve79(0xe98) = CONST 
    0xe7c: JUMPI ve79(0xe98), ve78

    Begin block 0xe7d
    prev=[0xe72], succ=[0xe8a]
    =================================
    0xe7d: ve7d(0xe91) = CONST 
    0xe7d_0x2: ve7d_2 = PHI ve05, ve49
    0xe80: ve80(0xe8a) = CONST 
    0xe84: ve84(0x78) = CONST 
    0xe86: ve86(0x1958) = CONST 
    0xe89: ve89_0 = CALLPRIVATE ve86(0x1958), ve84(0x78), ve7d_2, ve80(0xe8a)

    Begin block 0xe8a
    prev=[0xe7d], succ=[0xe91]
    =================================
    0xe8b: ve8b(0x5e) = CONST 
    0xe8d: ve8d(0x1993) = CONST 
    0xe90: ve90_0 = CALLPRIVATE ve8d(0x1993), ve8b(0x5e), ve89_0, ve7d(0xe91)

    Begin block 0xe91
    prev=[0xe8a], succ=[0x222aa]
    =================================
    0xe94: ve94(0x222aa) = CONST 
    0xe97: JUMP ve94(0x222aa)

    Begin block 0x222aa
    prev=[0xe91], succ=[0x34cec]
    =================================
    0x2b70c: v2b70c(0x34cec) = CONST 
    0x2b72c: JUMP v2b70c(0x34cec)

    Begin block 0x34cec
    prev=[0x222aa], succ=[]
    =================================
    0x34cec_0x2: v34cec_2 = PHI ve05, ve49
    0x34cf2: RETURNPRIVATE vde8arg1, ve90_0, ve3b, v34cec_2, vde8arg0

    Begin block 0xe98
    prev=[0xe72], succ=[0xea6]
    =================================
    0xe98_0x2: ve98_2 = PHI ve05, ve49
    0xe99: ve99(0xead) = CONST 
    0xe9c: ve9c(0xea6) = CONST 
    0xea0: vea0(0x73) = CONST 
    0xea2: vea2(0x1958) = CONST 
    0xea5: vea5_0 = CALLPRIVATE vea2(0x1958), vea0(0x73), ve98_2, ve9c(0xea6)

    Begin block 0xea6
    prev=[0xe98], succ=[0xead]
    =================================
    0xea7: vea7(0x5e) = CONST 
    0xea9: vea9(0x1993) = CONST 
    0xeac: veac_0 = CALLPRIVATE vea9(0x1993), vea7(0x5e), vea5_0, ve99(0xead)

    Begin block 0xead
    prev=[0xea6], succ=[0x2b802]
    =================================
    0x9912: v9912(0x2b802) = CONST 
    0x9932: JUMP v9912(0x2b802)

    Begin block 0x2b802
    prev=[0xead], succ=[0x34d12]
    =================================
    0x34c64: v34c64(0x34d12) = CONST 
    0x34c84: JUMP v34c64(0x34d12)

    Begin block 0x34d12
    prev=[0x2b802], succ=[]
    =================================
    0x34d12_0x2: v34d12_2 = PHI ve05, ve49
    0x34d18: RETURNPRIVATE vde8arg1, veac_0, ve3b, v34d12_2, vde8arg0

}

function 0xf34(vf34arg0, vf34arg1, vf34arg2) private {
    Begin block 0xf34
    prev=[], succ=[0xf3e]
    =================================
    0xf35: vf35(0xf3e) = CONST 
    0xf38: vf38 = CALLER 
    0xf3a: vf3a(0x1537) = CONST 
    0xf3d: vf3d_0 = CALLPRIVATE vf3a(0x1537), vf34arg0, vf38, vf35(0xf3e)

    Begin block 0xf3e
    prev=[0xf34], succ=[0xf45, 0xf49]
    =================================
    0xf3f: vf3f = ISZERO vf3d_0
    0xf40: vf40 = ISZERO vf3f
    0xf41: vf41(0xf49) = CONST 
    0xf44: JUMPI vf41(0xf49), vf40

    Begin block 0xf45
    prev=[0xf3e], succ=[]
    =================================
    0xf45: vf45(0x0) = CONST 
    0xf48: REVERT vf45(0x0), vf45(0x0)

    Begin block 0xf49
    prev=[0xf3e], succ=[0xf52]
    =================================
    0xf4a: vf4a(0xf52) = CONST 
    0xf4e: vf4e(0x171d) = CONST 
    0xf51: vf51_0 = CALLPRIVATE vf4e(0x171d), vf34arg1, vf4a(0xf52)

    Begin block 0xf52
    prev=[0xf49], succ=[0xf59, 0xf5d]
    =================================
    0xf53: vf53 = ISZERO vf51_0
    0xf54: vf54 = ISZERO vf53
    0xf55: vf55(0xf5d) = CONST 
    0xf58: JUMPI vf55(0xf5d), vf54

    Begin block 0xf59
    prev=[0xf52], succ=[]
    =================================
    0xf59: vf59(0x0) = CONST 
    0xf5c: REVERT vf59(0x0), vf59(0x0)

    Begin block 0xf5d
    prev=[0xf52], succ=[0xf68]
    =================================
    0xf5e: vf5e(0xf68) = CONST 
    0xf61: vf61 = CALLER 
    0xf64: vf64(0x1756) = CONST 
    0xf67: CALLPRIVATE vf64(0x1756), vf34arg0, vf34arg1, vf61, vf5e(0xf68)

    Begin block 0xf68
    prev=[0xf5d], succ=[]
    =================================
    0xf6b: RETURNPRIVATE vf34arg2

}

function 0xf6c(vf6carg0, vf6carg1, vf6carg2, vf6carg3) private {
    Begin block 0xf6c
    prev=[], succ=[0xfc6, 0xfca]
    =================================
    0xf6d: vf6d(0x0) = CONST 
    0xf6f: vf6f(0x9) = CONST 
    0xf71: vf71(0x0) = CONST 
    0xf74: vf74 = SLOAD vf6f(0x9)
    0xf76: vf76(0x100) = CONST 
    0xf79: vf79(0x1) = EXP vf76(0x100), vf71(0x0)
    0xf7b: vf7b = DIV vf74, vf79(0x1)
    0xf7c: vf7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf91: vf91 = AND vf7c(0xffffffffffffffffffffffffffffffffffffffff), vf7b
    0xf92: vf92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa7: vfa7 = AND vf92(0xffffffffffffffffffffffffffffffffffffffff), vf91
    0xfa8: vfa8 = CALLER 
    0xfa9: vfa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbe: vfbe = AND vfa9(0xffffffffffffffffffffffffffffffffffffffff), vfa8
    0xfbf: vfbf = EQ vfbe, vfa7
    0xfc0: vfc0 = ISZERO vfbf
    0xfc1: vfc1 = ISZERO vfc0
    0xfc2: vfc2(0xfca) = CONST 
    0xfc5: JUMPI vfc2(0xfca), vfc1

    Begin block 0xfc6
    prev=[0xf6c], succ=[]
    =================================
    0xfc6: vfc6(0x0) = CONST 
    0xfc9: REVERT vfc6(0x0), vfc6(0x0)

    Begin block 0xfca
    prev=[0xf6c], succ=[0x1034, 0x1038]
    =================================
    0xfcb: vfcb(0x0) = CONST 
    0xfcd: vfcd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe2: vfe2(0x0) = AND vfcd(0xffffffffffffffffffffffffffffffffffffffff), vfcb(0x0)
    0xfe3: vfe3(0x4) = CONST 
    0xfe5: vfe5(0x0) = CONST 
    0xfe9: MSTORE vfe5(0x0), vf6carg2
    0xfea: vfea(0x20) = CONST 
    0xfec: vfec(0x20) = ADD vfea(0x20), vfe5(0x0)
    0xfef: MSTORE vfec(0x20), vfe3(0x4)
    0xff0: vff0(0x20) = CONST 
    0xff2: vff2(0x40) = ADD vff0(0x20), vfec(0x20)
    0xff3: vff3(0x0) = CONST 
    0xff5: vff5 = SHA3 vff3(0x0), vff2(0x40)
    0xff6: vff6(0x0) = CONST 
    0xff9: vff9 = SLOAD vff5
    0xffb: vffb(0x100) = CONST 
    0xffe: vffe(0x1) = EXP vffb(0x100), vff6(0x0)
    0x1000: v1000 = DIV vff9, vffe(0x1)
    0x1001: v1001(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1016: v1016 = AND v1001(0xffffffffffffffffffffffffffffffffffffffff), v1000
    0x1017: v1017(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102c: v102c = AND v1017(0xffffffffffffffffffffffffffffffffffffffff), v1016
    0x102d: v102d = EQ v102c, vfe2(0x0)
    0x102e: v102e = ISZERO v102d
    0x102f: v102f = ISZERO v102e
    0x1030: v1030(0x1038) = CONST 
    0x1033: JUMPI v1030(0x1038), v102f

    Begin block 0x1034
    prev=[0xfca], succ=[]
    =================================
    0x1034: v1034(0x0) = CONST 
    0x1037: REVERT v1034(0x0), v1034(0x0)

    Begin block 0x1038
    prev=[0xfca], succ=[0x1046, 0x104a]
    =================================
    0x1039: v1039(0x1388) = CONST 
    0x103c: v103c(0xa) = CONST 
    0x103e: v103e = SLOAD v103c(0xa)
    0x103f: v103f = LT v103e, v1039(0x1388)
    0x1040: v1040 = ISZERO v103f
    0x1041: v1041 = ISZERO v1040
    0x1042: v1042(0x104a) = CONST 
    0x1045: JUMPI v1042(0x104a), v1041

    Begin block 0x1046
    prev=[0x1038], succ=[]
    =================================
    0x1046: v1046(0x0) = CONST 
    0x1049: REVERT v1046(0x0), v1046(0x0)

    Begin block 0x104a
    prev=[0x1038], succ=[0x1083, 0x10a8]
    =================================
    0x104e: v104e(0x0) = CONST 
    0x1050: v1050(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1065: v1065(0x0) = AND v1050(0xffffffffffffffffffffffffffffffffffffffff), v104e(0x0)
    0x1067: v1067(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107c: v107c = AND v1067(0xffffffffffffffffffffffffffffffffffffffff), vf6carg1
    0x107d: v107d = EQ v107c, v1065(0x0)
    0x107e: v107e = ISZERO v107d
    0x107f: v107f(0x10a8) = CONST 
    0x1082: JUMPI v107f(0x10a8), v107e

    Begin block 0x1083
    prev=[0x104a], succ=[0x10a8]
    =================================
    0x1083: v1083(0x9) = CONST 
    0x1085: v1085(0x0) = CONST 
    0x1088: v1088 = SLOAD v1083(0x9)
    0x108a: v108a(0x100) = CONST 
    0x108d: v108d(0x1) = EXP v108a(0x100), v1085(0x0)
    0x108f: v108f = DIV v1088, v108d(0x1)
    0x1090: v1090(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a5: v10a5 = AND v1090(0xffffffffffffffffffffffffffffffffffffffff), v108f
    0xad12: vad12(0x10a8) = CONST 
    0xad32: JUMP vad12(0x10a8)

    Begin block 0x10a8
    prev=[0x104a, 0x1083], succ=[0x10b3, 0x10b8]
    =================================
    0x10a9: v10a9(0x0) = CONST 
    0x10ac: v10ac = GT vf6carg0, v10a9(0x0)
    0x10ad: v10ad = ISZERO v10ac
    0x10ae: v10ae = ISZERO v10ad
    0x10af: v10af(0x10b8) = CONST 
    0x10b2: JUMPI v10af(0x10b8), v10ae

    Begin block 0x10b3
    prev=[0x10a8], succ=[0x10b8]
    =================================
    0x10b3: v10b3(0x1) = CONST 
    0x10b5: v10b5 = SLOAD v10b3(0x1)
    0xb712: vb712(0x10b8) = CONST 
    0xb732: JUMP vb712(0x10b8)

    Begin block 0x10b8
    prev=[0x10a8, 0x10b3], succ=[0x10d4]
    =================================
    0x10b8_0x1: v10b8_1 = PHI v10b5, vf6carg0
    0x10b9: v10b9(0xa) = CONST 
    0x10bb: v10bb(0x0) = CONST 
    0x10be: v10be = SLOAD v10b9(0xa)
    0x10c3: v10c3(0x1) = CONST 
    0x10c5: v10c5 = ADD v10c3(0x1), v10be
    0x10c9: SSTORE v10b9(0xa), v10c5
    0x10cb: v10cb(0x10d4) = CONST 
    0x10d0: v10d0(0x19ae) = CONST 
    0x10d3: CALLPRIVATE v10d0(0x19ae), v10b8_1, vf6carg2, v10cb(0x10d4)

    Begin block 0x10d4
    prev=[0x10b8], succ=[0x10e0]
    =================================
    0x10d4_0x0: v10d4_0 = PHI v10a5, vf6carg1
    0x10d5: v10d5(0x10e0) = CONST 
    0x10d8: v10d8(0x0) = CONST 
    0x10dc: v10dc(0x1756) = CONST 
    0x10df: CALLPRIVATE v10dc(0x1756), vf6carg2, v10d4_0, v10d8(0x0), v10d5(0x10e0)

    Begin block 0x10e0
    prev=[0x10d4], succ=[]
    =================================
    0x10e5: RETURNPRIVATE vf6carg3

}

