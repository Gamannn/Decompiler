// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1228
// Public functions (27):
//   DISPUTE_THRESHOLD()  [0xb9e9c8b4]
//   EXPIRATION()  [0xbb4b5734]
//   NETWORK_FEE()  [0x9be5c024]
//   ODDS_1()  [0xfaf374a4]
//   _createMarket(address,uint256,bytes32,uint256,uint256,uint256,bytes32)  [0x186704b4]
//   collect(uint256,bytes32)  [0xf3692c3e]
//   collectTestDrive(uint256,address,bytes32)  [0x67d528ad]
//   createMarket(uint256,bytes32,uint256,uint256,uint256,bytes32)  [0xca5f001f]
//   createMarketForShurikenUser(address,uint256,bytes32,uint256,uint256,uint256,bytes32)  [0x9ea1f193]
//   dispute(uint256,bytes32)  [0xde847ff8]
//   disputeTestDrive(uint256,address,bytes32)  [0x9ff14934]
//   fallback()  [0x00000000]
//   getMatchedData(uint256,uint256,address,uint256)  [0xd320ac30]
//   getOpenData(uint256,uint256,address,uint256)  [0x5f25794a]
//   init(uint256,uint256,uint256,bytes32)  [0x4394f6f3]
//   initTestDrive(uint256,uint256,uint256,address,bytes32)  [0xb86c8cf4]
//   markets(uint256)  [0xb1283e77]
//   refund(uint256,bytes32)  [0x71eedb88]
//   report(uint256,uint256,bytes32)  [0xda676f20]
//   resolve(uint256,uint256,bytes32)  [0xa7d07c82]
//   root()  [0xebf0c717]
//   shake(uint256,uint256,uint256,address,uint256,bytes32)  [0xdecea642]
//   shakeTestDrive(uint256,uint256,address,uint256,address,uint256,bytes32)  [0x9d56ded4]
//   total()  [0x2ddbd13a]
//   uninit(uint256,uint256,uint256,uint256,bytes32)  [0xa420d8d9]
//   uninitTestDrive(uint256,uint256,uint256,address,uint256,bytes32)  [0xf2076405]
//   withdrawTrial()  [0x6361c0eb]
// Storage (8 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: struct_1302[]   [from StorageOffset_Type]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, type: mapping (uint256 => struct_1096)   [from StorageOffset_Type]
// Access-guarded functions (7):
//   getMatchedData(uint256,uint256,address,uint256) guarded by stor0x5_0_19 [owner/access-guarded]
//   getOpenData(uint256,uint256,address,uint256) guarded by stor0x5_0_19 [owner/access-guarded]
//   refund(uint256,bytes32) guarded by 0x7
//   resolve(uint256,uint256,bytes32) guarded by stor0x5_0_19 [owner/access-guarded]
//   uninit(uint256,uint256,uint256,uint256,bytes32) guarded by 0x7
//   uninitTestDrive(uint256,uint256,uint256,address,uint256,bytes32) guarded by stor0x5_0_19 [owner/access-guarded]
//   withdrawTrial() guarded by stor0x5_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x5dbec]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4cdec: v4cdec(0x5dbec) = CONST 
    0x4ce0c: JUMPI v4cdec(0x5dbec), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x5e5ec]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x186704b4) = CONST 
    0x3b: v3b = EQ v34, v35(0x186704b4)
    0x4d7ec: v4d7ec(0x5e5ec) = CONST 
    0x4d80c: JUMPI v4d7ec(0x5e5ec), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x5efec]
    =================================
    0x41: v41(0x2ddbd13a) = CONST 
    0x46: v46 = EQ v41(0x2ddbd13a), v34
    0x4e1ec: v4e1ec(0x5efec) = CONST 
    0x4e20c: JUMPI v4e1ec(0x5efec), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x5f9ec]
    =================================
    0x4c: v4c(0x4394f6f3) = CONST 
    0x51: v51 = EQ v4c(0x4394f6f3), v34
    0x4ebec: v4ebec(0x5f9ec) = CONST 
    0x4ec0c: JUMPI v4ebec(0x5f9ec), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x603ec]
    =================================
    0x57: v57(0x5f25794a) = CONST 
    0x5c: v5c = EQ v57(0x5f25794a), v34
    0x4f5ec: v4f5ec(0x603ec) = CONST 
    0x4f60c: JUMPI v4f5ec(0x603ec), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x60dec]
    =================================
    0x62: v62(0x6361c0eb) = CONST 
    0x67: v67 = EQ v62(0x6361c0eb), v34
    0x4ffec: v4ffec(0x60dec) = CONST 
    0x5000c: JUMPI v4ffec(0x60dec), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x617ec]
    =================================
    0x6d: v6d(0x67d528ad) = CONST 
    0x72: v72 = EQ v6d(0x67d528ad), v34
    0x509ec: v509ec(0x617ec) = CONST 
    0x50a0c: JUMPI v509ec(0x617ec), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x621ec]
    =================================
    0x78: v78(0x71eedb88) = CONST 
    0x7d: v7d = EQ v78(0x71eedb88), v34
    0x513ec: v513ec(0x621ec) = CONST 
    0x5140c: JUMPI v513ec(0x621ec), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x62bec]
    =================================
    0x83: v83(0x9be5c024) = CONST 
    0x88: v88 = EQ v83(0x9be5c024), v34
    0x51dec: v51dec(0x62bec) = CONST 
    0x51e0c: JUMPI v51dec(0x62bec), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x635ec]
    =================================
    0x8e: v8e(0x9d56ded4) = CONST 
    0x93: v93 = EQ v8e(0x9d56ded4), v34
    0x527ec: v527ec(0x635ec) = CONST 
    0x5280c: JUMPI v527ec(0x635ec), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x63fec]
    =================================
    0x99: v99(0x9ea1f193) = CONST 
    0x9e: v9e = EQ v99(0x9ea1f193), v34
    0x531ec: v531ec(0x63fec) = CONST 
    0x5320c: JUMPI v531ec(0x63fec), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x649ec]
    =================================
    0xa4: va4(0x9ff14934) = CONST 
    0xa9: va9 = EQ va4(0x9ff14934), v34
    0x53bec: v53bec(0x649ec) = CONST 
    0x53c0c: JUMPI v53bec(0x649ec), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x653ec]
    =================================
    0xaf: vaf(0xa420d8d9) = CONST 
    0xb4: vb4 = EQ vaf(0xa420d8d9), v34
    0x545ec: v545ec(0x653ec) = CONST 
    0x5460c: JUMPI v545ec(0x653ec), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x65dec]
    =================================
    0xba: vba(0xa7d07c82) = CONST 
    0xbf: vbf = EQ vba(0xa7d07c82), v34
    0x54fec: v54fec(0x65dec) = CONST 
    0x5500c: JUMPI v54fec(0x65dec), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x667ec]
    =================================
    0xc5: vc5(0xb1283e77) = CONST 
    0xca: vca = EQ vc5(0xb1283e77), v34
    0x559ec: v559ec(0x667ec) = CONST 
    0x55a0c: JUMPI v559ec(0x667ec), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x671ec]
    =================================
    0xd0: vd0(0xb86c8cf4) = CONST 
    0xd5: vd5 = EQ vd0(0xb86c8cf4), v34
    0x563ec: v563ec(0x671ec) = CONST 
    0x5640c: JUMPI v563ec(0x671ec), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x67bec]
    =================================
    0xdb: vdb(0xb9e9c8b4) = CONST 
    0xe0: ve0 = EQ vdb(0xb9e9c8b4), v34
    0x56dec: v56dec(0x67bec) = CONST 
    0x56e0c: JUMPI v56dec(0x67bec), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x685ec]
    =================================
    0xe6: ve6(0xbb4b5734) = CONST 
    0xeb: veb = EQ ve6(0xbb4b5734), v34
    0x577ec: v577ec(0x685ec) = CONST 
    0x5780c: JUMPI v577ec(0x685ec), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x68fec]
    =================================
    0xf1: vf1(0xca5f001f) = CONST 
    0xf6: vf6 = EQ vf1(0xca5f001f), v34
    0x581ec: v581ec(0x68fec) = CONST 
    0x5820c: JUMPI v581ec(0x68fec), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x699ec]
    =================================
    0xfc: vfc(0xd320ac30) = CONST 
    0x101: v101 = EQ vfc(0xd320ac30), v34
    0x58bec: v58bec(0x699ec) = CONST 
    0x58c0c: JUMPI v58bec(0x699ec), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x6a3ec]
    =================================
    0x107: v107(0xda676f20) = CONST 
    0x10c: v10c = EQ v107(0xda676f20), v34
    0x595ec: v595ec(0x6a3ec) = CONST 
    0x5960c: JUMPI v595ec(0x6a3ec), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x6adec]
    =================================
    0x112: v112(0xde847ff8) = CONST 
    0x117: v117 = EQ v112(0xde847ff8), v34
    0x59fec: v59fec(0x6adec) = CONST 
    0x5a00c: JUMPI v59fec(0x6adec), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x6b7ec]
    =================================
    0x11d: v11d(0xdecea642) = CONST 
    0x122: v122 = EQ v11d(0xdecea642), v34
    0x5a9ec: v5a9ec(0x6b7ec) = CONST 
    0x5aa0c: JUMPI v5a9ec(0x6b7ec), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x6c1ec]
    =================================
    0x128: v128(0xebf0c717) = CONST 
    0x12d: v12d = EQ v128(0xebf0c717), v34
    0x5b3ec: v5b3ec(0x6c1ec) = CONST 
    0x5b40c: JUMPI v5b3ec(0x6c1ec), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x6cbec]
    =================================
    0x133: v133(0xf2076405) = CONST 
    0x138: v138 = EQ v133(0xf2076405), v34
    0x5bdec: v5bdec(0x6cbec) = CONST 
    0x5be0c: JUMPI v5bdec(0x6cbec), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x6d5ec]
    =================================
    0x13e: v13e(0xf3692c3e) = CONST 
    0x143: v143 = EQ v13e(0xf3692c3e), v34
    0x5c7ec: v5c7ec(0x6d5ec) = CONST 
    0x5c80c: JUMPI v5c7ec(0x6d5ec), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x5dbec, 0x6dfec]
    =================================
    0x149: v149(0xfaf374a4) = CONST 
    0x14e: v14e = EQ v149(0xfaf374a4), v34
    0x5d1ec: v5d1ec(0x6dfec) = CONST 
    0x5d20c: JUMPI v5d1ec(0x6dfec), v14e

    Begin block 0x5dbec
    prev=[0x0, 0x148], succ=[]
    =================================
    0x5dc0c: v5dc0c(0x153) = CONST 
    0x5dc2c: CALLPRIVATE v5dc0c(0x153)

    Begin block 0x6dfec
    prev=[0x148], succ=[]
    =================================
    0x6e00c: v6e00c(0x540) = CONST 
    0x6e02c: CALLPRIVATE v6e00c(0x540)

    Begin block 0x6d5ec
    prev=[0x13d], succ=[]
    =================================
    0x6d60c: v6d60c(0x525) = CONST 
    0x6d62c: CALLPRIVATE v6d60c(0x525)

    Begin block 0x6cbec
    prev=[0x132], succ=[]
    =================================
    0x6cc0c: v6cc0c(0x4f5) = CONST 
    0x6cc2c: CALLPRIVATE v6cc0c(0x4f5)

    Begin block 0x6c1ec
    prev=[0x127], succ=[]
    =================================
    0x6c20c: v6c20c(0x4c4) = CONST 
    0x6c22c: CALLPRIVATE v6c20c(0x4c4)

    Begin block 0x6b7ec
    prev=[0x11c], succ=[]
    =================================
    0x6b80c: v6b80c(0x4a1) = CONST 
    0x6b82c: CALLPRIVATE v6b80c(0x4a1)

    Begin block 0x6adec
    prev=[0x111], succ=[]
    =================================
    0x6ae0c: v6ae0c(0x486) = CONST 
    0x6ae2c: CALLPRIVATE v6ae0c(0x486)

    Begin block 0x6a3ec
    prev=[0x106], succ=[]
    =================================
    0x6a40c: v6a40c(0x468) = CONST 
    0x6a42c: CALLPRIVATE v6a40c(0x468)

    Begin block 0x699ec
    prev=[0xfb], succ=[]
    =================================
    0x69a0c: v69a0c(0x43e) = CONST 
    0x69a2c: CALLPRIVATE v69a0c(0x43e)

    Begin block 0x68fec
    prev=[0xf0], succ=[]
    =================================
    0x6900c: v6900c(0x417) = CONST 
    0x6902c: CALLPRIVATE v6900c(0x417)

    Begin block 0x685ec
    prev=[0xe5], succ=[]
    =================================
    0x6860c: v6860c(0x402) = CONST 
    0x6862c: CALLPRIVATE v6860c(0x402)

    Begin block 0x67bec
    prev=[0xda], succ=[]
    =================================
    0x67c0c: v67c0c(0x3ed) = CONST 
    0x67c2c: CALLPRIVATE v67c0c(0x3ed)

    Begin block 0x671ec
    prev=[0xcf], succ=[]
    =================================
    0x6720c: v6720c(0x3cd) = CONST 
    0x6722c: CALLPRIVATE v6720c(0x3cd)

    Begin block 0x667ec
    prev=[0xc4], succ=[]
    =================================
    0x6680c: v6680c(0x34a) = CONST 
    0x6682c: CALLPRIVATE v6680c(0x34a)

    Begin block 0x65dec
    prev=[0xb9], succ=[]
    =================================
    0x65e0c: v65e0c(0x32c) = CONST 
    0x65e2c: CALLPRIVATE v65e0c(0x32c)

    Begin block 0x653ec
    prev=[0xae], succ=[]
    =================================
    0x6540c: v6540c(0x308) = CONST 
    0x6542c: CALLPRIVATE v6540c(0x308)

    Begin block 0x649ec
    prev=[0xa3], succ=[]
    =================================
    0x64a0c: v64a0c(0x2e1) = CONST 
    0x64a2c: CALLPRIVATE v64a0c(0x2e1)

    Begin block 0x63fec
    prev=[0x98], succ=[]
    =================================
    0x6400c: v6400c(0x2ae) = CONST 
    0x6402c: CALLPRIVATE v6400c(0x2ae)

    Begin block 0x635ec
    prev=[0x8d], succ=[]
    =================================
    0x6360c: v6360c(0x284) = CONST 
    0x6362c: CALLPRIVATE v6360c(0x284)

    Begin block 0x62bec
    prev=[0x82], succ=[]
    =================================
    0x62c0c: v62c0c(0x26f) = CONST 
    0x62c2c: CALLPRIVATE v62c0c(0x26f)

    Begin block 0x621ec
    prev=[0x77], succ=[]
    =================================
    0x6220c: v6220c(0x254) = CONST 
    0x6222c: CALLPRIVATE v6220c(0x254)

    Begin block 0x617ec
    prev=[0x6c], succ=[]
    =================================
    0x6180c: v6180c(0x22d) = CONST 
    0x6182c: CALLPRIVATE v6180c(0x22d)

    Begin block 0x60dec
    prev=[0x61], succ=[]
    =================================
    0x60e0c: v60e0c(0x218) = CONST 
    0x60e2c: CALLPRIVATE v60e0c(0x218)

    Begin block 0x603ec
    prev=[0x56], succ=[]
    =================================
    0x6040c: v6040c(0x1c8) = CONST 
    0x6042c: CALLPRIVATE v6040c(0x1c8)

    Begin block 0x5f9ec
    prev=[0x4b], succ=[]
    =================================
    0x5fa0c: v5fa0c(0x1b4) = CONST 
    0x5fa2c: CALLPRIVATE v5fa0c(0x1b4)

    Begin block 0x5efec
    prev=[0x40], succ=[]
    =================================
    0x5f00c: v5f00c(0x18d) = CONST 
    0x5f02c: CALLPRIVATE v5f00c(0x18d)

    Begin block 0x5e5ec
    prev=[0xd], succ=[]
    =================================
    0x5e60c: v5e60c(0x158) = CONST 
    0x5e62c: CALLPRIVATE v5e60c(0x158)

}

function 0x1213(v1213arg0, v1213arg1, v1213arg2, v1213arg3, v1213arg4, v1213arg5) private {
    Begin block 0x1213
    prev=[], succ=[0x1226, 0x122a]
    =================================
    0x1214: v1214(0x5) = CONST 
    0x1216: v1216 = SLOAD v1214(0x5)
    0x1217: v1217(0x1) = CONST 
    0x1219: v1219(0xa0) = CONST 
    0x121b: v121b(0x2) = CONST 
    0x121d: v121d(0x10000000000000000000000000000000000000000) = EXP v121b(0x2), v1219(0xa0)
    0x121e: v121e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v121d(0x10000000000000000000000000000000000000000), v1217(0x1)
    0x121f: v121f = AND v121e(0xffffffffffffffffffffffffffffffffffffffff), v1216
    0x1220: v1220 = CALLER 
    0x1221: v1221 = EQ v1220, v121f
    0x1222: v1222(0x122a) = CONST 
    0x1225: JUMPI v1222(0x122a), v1221

    Begin block 0x1226
    prev=[0x1213], succ=[]
    =================================
    0x1226: v1226(0x0) = CONST 
    0x1229: REVERT v1226(0x0), v1226(0x0)

    Begin block 0x122a
    prev=[0x1213], succ=[0x129b]
    =================================
    0x122b: v122b(0x1) = CONST 
    0x122d: v122d(0xa0) = CONST 
    0x122f: v122f(0x2) = CONST 
    0x1231: v1231(0x10000000000000000000000000000000000000000) = EXP v122f(0x2), v122d(0xa0)
    0x1232: v1232(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1231(0x10000000000000000000000000000000000000000), v122b(0x1)
    0x1234: v1234 = AND v1213arg1, v1232(0xffffffffffffffffffffffffffffffffffffffff)
    0x1235: v1235(0x0) = CONST 
    0x1239: MSTORE v1235(0x0), v1234
    0x123a: v123a(0x7) = CONST 
    0x123c: v123c(0x20) = CONST 
    0x1240: MSTORE v123c(0x20), v123a(0x7)
    0x1241: v1241(0x40) = CONST 
    0x1245: v1245 = SHA3 v1235(0x0), v1241(0x40)
    0x1248: SSTORE v1245, v1213arg4
    0x1249: v1249(0x1) = CONST 
    0x124d: v124d = ADD v1245, v1249(0x1)
    0x1250: SSTORE v124d, v1213arg3
    0x1253: MSTORE v1235(0x0), v1213arg2
    0x1254: v1254(0x3) = CONST 
    0x1257: v1257 = ADD v1245, v1254(0x3)
    0x1259: MSTORE v123c(0x20), v1257
    0x125c: v125c = SHA3 v1235(0x0), v1241(0x40)
    0x125e: v125e = SLOAD v125c
    0x125f: v125f = CALLVALUE 
    0x1262: v1262 = ADD v125f, v125e
    0x1265: SSTORE v125c, v1262
    0x1268: MSTORE v1235(0x0), v1213arg4
    0x1269: v1269(0x4) = CONST 
    0x126c: v126c = ADD v1245, v1269(0x4)
    0x126e: MSTORE v123c(0x20), v126c
    0x1271: v1271 = SHA3 v1235(0x0), v1241(0x40)
    0x1273: v1273 = SLOAD v1271
    0x1276: v1276 = ADD v125f, v1273
    0x1279: SSTORE v1271, v1276
    0x127d: MSTORE v1235(0x0), v1234
    0x127e: MSTORE v123c(0x20), v123a(0x7)
    0x127f: v127f(0x2) = CONST 
    0x1283: v1283 = ADD v1245, v127f(0x2)
    0x1285: v1285 = SLOAD v1283
    0x1286: v1286(0xff) = CONST 
    0x1288: v1288(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1286(0xff)
    0x1289: v1289 = AND v1288(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1285
    0x128c: v128c = OR v1249(0x1), v1289
    0x128e: SSTORE v1283, v128c
    0x128f: v128f(0x129b) = CONST 
    0x1297: v1297(0x18c0) = CONST 
    0x129a: CALLPRIVATE v1297(0x18c0), v1213arg0, v1213arg1, v1213arg2, v1213arg3, v1213arg4, v128f(0x129b)

    Begin block 0x129b
    prev=[0x122a], succ=[]
    =================================
    0x12a1: RETURNPRIVATE v1213arg5

}

function 0x12ae(v12aearg0, v12aearg1, v12aearg2, v12aearg3, v12aearg4, v12aearg5, v12aearg6) private {
    Begin block 0x12ae
    prev=[], succ=[0x26670]
    =================================
    0x12af: v12af(0x26670) = CONST 
    0x12b2: v12b2 = CALLER 
    0x12b9: v12b9(0x555) = CONST 
    0x12bc: CALLPRIVATE v12b9(0x555), v12aearg0, v12aearg1, v12aearg2, v12aearg3, v12aearg4, v12aearg5, v12b2, v12af(0x26670)

    Begin block 0x26670
    prev=[0x12ae], succ=[]
    =================================
    0x26677: RETURNPRIVATE v12aearg6

}

function 0x13fb(v13fbarg0, v13fbarg1, v13fbarg2) private {
    Begin block 0x13fb
    prev=[], succ=[0x140c, 0x140d]
    =================================
    0x13fd: v13fd(0x0) = CONST 
    0x13ff: v13ff(0x4) = CONST 
    0x1403: v1403 = SLOAD v13ff(0x4)
    0x1405: v1405 = LT v13fbarg1, v1403
    0x1406: v1406 = ISZERO v1405
    0x1407: v1407 = ISZERO v1406
    0x1408: v1408(0x140d) = CONST 
    0x140b: JUMPI v1408(0x140d), v1407

    Begin block 0x140c
    prev=[0x13fb], succ=[]
    =================================
    0x140c: THROW 

    Begin block 0x140d
    prev=[0x13fb], succ=[0x143e, 0x147b]
    =================================
    0x140e: v140e(0x0) = CONST 
    0x1412: MSTORE v140e(0x0), v13ff(0x4)
    0x1413: v1413(0x20) = CONST 
    0x1417: v1417 = SHA3 v140e(0x0), v1413(0x20)
    0x1418: v1418 = CALLER 
    0x141a: MSTORE v140e(0x0), v1418
    0x141b: v141b(0xe) = CONST 
    0x141d: v141d(0x10) = CONST 
    0x1421: v1421 = MUL v13fbarg1, v141d(0x10)
    0x1422: v1422 = ADD v1421, v1417
    0x1426: v1426 = ADD v1422, v141b(0xe)
    0x1428: MSTORE v1413(0x20), v1426
    0x1429: v1429(0x40) = CONST 
    0x142d: v142d = SHA3 v140e(0x0), v1429(0x40)
    0x142e: v142e(0x1) = CONST 
    0x1431: MSTORE v140e(0x0), v142e(0x1)
    0x1434: MSTORE v1413(0x20), v142d
    0x1436: v1436 = SHA3 v140e(0x0), v1429(0x40)
    0x1437: v1437 = SLOAD v1436
    0x1438: v1438 = GT v1437, v13fd(0x0)
    0x143a: v143a(0x147b) = CONST 
    0x143d: JUMPI v143a(0x147b), v1438

    Begin block 0x143e
    prev=[0x140d], succ=[0x144e, 0x144f]
    =================================
    0x143f: v143f(0x0) = CONST 
    0x1441: v1441(0x4) = CONST 
    0x1445: v1445 = SLOAD v1441(0x4)
    0x1447: v1447 = LT v13fbarg1, v1445
    0x1448: v1448 = ISZERO v1447
    0x1449: v1449 = ISZERO v1448
    0x144a: v144a(0x144f) = CONST 
    0x144d: JUMPI v144a(0x144f), v1449

    Begin block 0x144e
    prev=[0x143e], succ=[]
    =================================
    0x144e: THROW 

    Begin block 0x144f
    prev=[0x143e], succ=[0x147b]
    =================================
    0x1450: v1450(0x0) = CONST 
    0x1454: MSTORE v1450(0x0), v1441(0x4)
    0x1455: v1455(0x20) = CONST 
    0x1459: v1459 = SHA3 v1450(0x0), v1455(0x20)
    0x145a: v145a = CALLER 
    0x145c: MSTORE v1450(0x0), v145a
    0x145d: v145d(0xe) = CONST 
    0x145f: v145f(0x10) = CONST 
    0x1463: v1463 = MUL v13fbarg1, v145f(0x10)
    0x1464: v1464 = ADD v1463, v1459
    0x1468: v1468 = ADD v1464, v145d(0xe)
    0x146a: MSTORE v1455(0x20), v1468
    0x146b: v146b(0x40) = CONST 
    0x146f: v146f = SHA3 v1450(0x0), v146b(0x40)
    0x1470: v1470(0x2) = CONST 
    0x1473: MSTORE v1450(0x0), v1470(0x2)
    0x1476: MSTORE v1455(0x20), v146f
    0x1478: v1478 = SHA3 v1450(0x0), v146b(0x40)
    0x1479: v1479 = SLOAD v1478
    0x147a: v147a = GT v1479, v143f(0x0)
    0xcce4: vcce4(0x147b) = CONST 
    0xcd04: JUMP vcce4(0x147b)

    Begin block 0x147b
    prev=[0x140d, 0x144f], succ=[0x1481, 0x14be]
    =================================
    0x147b_0x0: v147b_0 = PHI v1438, v147a
    0x147d: v147d(0x14be) = CONST 
    0x1480: JUMPI v147d(0x14be), v147b_0

    Begin block 0x1481
    prev=[0x147b], succ=[0x1491, 0x1492]
    =================================
    0x1482: v1482(0x0) = CONST 
    0x1484: v1484(0x4) = CONST 
    0x1488: v1488 = SLOAD v1484(0x4)
    0x148a: v148a = LT v13fbarg1, v1488
    0x148b: v148b = ISZERO v148a
    0x148c: v148c = ISZERO v148b
    0x148d: v148d(0x1492) = CONST 
    0x1490: JUMPI v148d(0x1492), v148c

    Begin block 0x1491
    prev=[0x1481], succ=[]
    =================================
    0x1491: THROW 

    Begin block 0x1492
    prev=[0x1481], succ=[0x14be]
    =================================
    0x1493: v1493(0x0) = CONST 
    0x1497: MSTORE v1493(0x0), v1484(0x4)
    0x1498: v1498(0x20) = CONST 
    0x149c: v149c = SHA3 v1493(0x0), v1498(0x20)
    0x149d: v149d = CALLER 
    0x149f: MSTORE v1493(0x0), v149d
    0x14a0: v14a0(0xd) = CONST 
    0x14a2: v14a2(0x10) = CONST 
    0x14a6: v14a6 = MUL v13fbarg1, v14a2(0x10)
    0x14a7: v14a7 = ADD v14a6, v149c
    0x14ab: v14ab = ADD v14a7, v14a0(0xd)
    0x14ad: MSTORE v1498(0x20), v14ab
    0x14ae: v14ae(0x40) = CONST 
    0x14b2: v14b2 = SHA3 v1493(0x0), v14ae(0x40)
    0x14b3: v14b3(0x1) = CONST 
    0x14b6: MSTORE v1493(0x0), v14b3(0x1)
    0x14b9: MSTORE v1498(0x20), v14b2
    0x14bb: v14bb = SHA3 v1493(0x0), v14ae(0x40)
    0x14bc: v14bc = SLOAD v14bb
    0x14bd: v14bd = GT v14bc, v1482(0x0)
    0xd6e4: vd6e4(0x14be) = CONST 
    0xd704: JUMP vd6e4(0x14be)

    Begin block 0x14be
    prev=[0x147b, 0x1492], succ=[0x14c4, 0x1501]
    =================================
    0x14be_0x0: v14be_0 = PHI v1438, v147a, v14bd
    0x14c0: v14c0(0x1501) = CONST 
    0x14c3: JUMPI v14c0(0x1501), v14be_0

    Begin block 0x14c4
    prev=[0x14be], succ=[0x14d4, 0x14d5]
    =================================
    0x14c5: v14c5(0x0) = CONST 
    0x14c7: v14c7(0x4) = CONST 
    0x14cb: v14cb = SLOAD v14c7(0x4)
    0x14cd: v14cd = LT v13fbarg1, v14cb
    0x14ce: v14ce = ISZERO v14cd
    0x14cf: v14cf = ISZERO v14ce
    0x14d0: v14d0(0x14d5) = CONST 
    0x14d3: JUMPI v14d0(0x14d5), v14cf

    Begin block 0x14d4
    prev=[0x14c4], succ=[]
    =================================
    0x14d4: THROW 

    Begin block 0x14d5
    prev=[0x14c4], succ=[0x1501]
    =================================
    0x14d6: v14d6(0x0) = CONST 
    0x14da: MSTORE v14d6(0x0), v14c7(0x4)
    0x14db: v14db(0x20) = CONST 
    0x14df: v14df = SHA3 v14d6(0x0), v14db(0x20)
    0x14e0: v14e0 = CALLER 
    0x14e2: MSTORE v14d6(0x0), v14e0
    0x14e3: v14e3(0xd) = CONST 
    0x14e5: v14e5(0x10) = CONST 
    0x14e9: v14e9 = MUL v13fbarg1, v14e5(0x10)
    0x14ea: v14ea = ADD v14e9, v14df
    0x14ee: v14ee = ADD v14ea, v14e3(0xd)
    0x14f0: MSTORE v14db(0x20), v14ee
    0x14f1: v14f1(0x40) = CONST 
    0x14f5: v14f5 = SHA3 v14d6(0x0), v14f1(0x40)
    0x14f6: v14f6(0x2) = CONST 
    0x14f9: MSTORE v14d6(0x0), v14f6(0x2)
    0x14fc: MSTORE v14db(0x20), v14f5
    0x14fe: v14fe = SHA3 v14d6(0x0), v14f1(0x40)
    0x14ff: v14ff = SLOAD v14fe
    0x1500: v1500 = GT v14ff, v14c5(0x0)
    0xe0e4: ve0e4(0x1501) = CONST 
    0xe104: JUMP ve0e4(0x1501)

    Begin block 0x1501
    prev=[0x14be, 0x14d5], succ=[0x1508, 0x150c]
    =================================
    0x1501_0x0: v1501_0 = PHI v1438, v147a, v14bd, v1500
    0x1502: v1502 = ISZERO v1501_0
    0x1503: v1503 = ISZERO v1502
    0x1504: v1504(0x150c) = CONST 
    0x1507: JUMPI v1504(0x150c), v1503

    Begin block 0x1508
    prev=[0x1501], succ=[]
    =================================
    0x1508: v1508(0x0) = CONST 
    0x150b: REVERT v1508(0x0), v1508(0x0)

    Begin block 0x150c
    prev=[0x1501], succ=[0x26697]
    =================================
    0x150d: v150d(0x26697) = CONST 
    0x1511: v1511 = CALLER 
    0x1513: v1513(0x22fb) = CONST 
    0x1516: CALLPRIVATE v1513(0x22fb), v13fbarg0, v1511, v13fbarg1, v150d(0x26697)

    Begin block 0x26697
    prev=[0x150c], succ=[]
    =================================
    0x2669b: RETURNPRIVATE v13fbarg2

}

function 0x1517(v1517arg0, v1517arg1, v1517arg2, v1517arg3, v1517arg4, v1517arg5, v1517arg6) private {
    Begin block 0x1517
    prev=[], succ=[0x266bb]
    =================================
    0x1518: v1518(0x266bb) = CONST 
    0x151d: v151d = CALLER 
    0x1522: v1522(0x1cb2) = CONST 
    0x1525: CALLPRIVATE v1522(0x1cb2), v1517arg0, v1517arg1, v1517arg2, v1517arg3, v151d, v1517arg4, v1517arg5, v1518(0x266bb)

    Begin block 0x266bb
    prev=[0x1517], succ=[]
    =================================
    0x266c2: RETURNPRIVATE v1517arg6

}

function fallback()() public {
    Begin block 0x153
    prev=[], succ=[]
    =================================
    0x154: v154(0x0) = CONST 
    0x157: REVERT v154(0x0), v154(0x0)

}

function _createMarket(address,uint256,bytes32,uint256,uint256,uint256,bytes32)() public {
    Begin block 0x158
    prev=[], succ=[0x160, 0x164]
    =================================
    0x159: v159 = CALLVALUE 
    0x15b: v15b = ISZERO v159
    0x15c: v15c(0x164) = CONST 
    0x15f: JUMPI v15c(0x164), v15b

    Begin block 0x160
    prev=[0x158], succ=[]
    =================================
    0x160: v160(0x0) = CONST 
    0x163: REVERT v160(0x0), v160(0x0)

    Begin block 0x164
    prev=[0x158], succ=[0x26228]
    =================================
    0x166: v166(0x26228) = CONST 
    0x169: v169(0x1) = CONST 
    0x16b: v16b(0xa0) = CONST 
    0x16d: v16d(0x2) = CONST 
    0x16f: v16f(0x10000000000000000000000000000000000000000) = EXP v16d(0x2), v16b(0xa0)
    0x170: v170(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f(0x10000000000000000000000000000000000000000), v169(0x1)
    0x171: v171(0x4) = CONST 
    0x173: v173 = CALLDATALOAD v171(0x4)
    0x174: v174 = AND v173, v170(0xffffffffffffffffffffffffffffffffffffffff)
    0x175: v175(0x24) = CONST 
    0x177: v177 = CALLDATALOAD v175(0x24)
    0x178: v178(0x44) = CONST 
    0x17a: v17a = CALLDATALOAD v178(0x44)
    0x17b: v17b(0x64) = CONST 
    0x17d: v17d = CALLDATALOAD v17b(0x64)
    0x17e: v17e(0x84) = CONST 
    0x180: v180 = CALLDATALOAD v17e(0x84)
    0x181: v181(0xa4) = CONST 
    0x183: v183 = CALLDATALOAD v181(0xa4)
    0x184: v184(0xc4) = CONST 
    0x186: v186 = CALLDATALOAD v184(0xc4)
    0x187: v187(0x555) = CONST 
    0x18a: CALLPRIVATE v187(0x555), v186, v183, v180, v17d, v17a, v177, v174, v166(0x26228)

    Begin block 0x26228
    prev=[0x164], succ=[]
    =================================
    0x26229: STOP 

}

function 0x179e(v179earg0, v179earg1, v179earg2) private {
    Begin block 0x179e
    prev=[], succ=[0x17af, 0x17b0]
    =================================
    0x17a0: v17a0(0x0) = CONST 
    0x17a2: v17a2(0x4) = CONST 
    0x17a6: v17a6 = SLOAD v17a2(0x4)
    0x17a8: v17a8 = LT v179earg1, v17a6
    0x17a9: v17a9 = ISZERO v17a8
    0x17aa: v17aa = ISZERO v17a9
    0x17ab: v17ab(0x17b0) = CONST 
    0x17ae: JUMPI v17ab(0x17b0), v17aa

    Begin block 0x17af
    prev=[0x179e], succ=[]
    =================================
    0x17af: THROW 

    Begin block 0x17b0
    prev=[0x179e], succ=[0x17e1, 0x181e]
    =================================
    0x17b1: v17b1(0x0) = CONST 
    0x17b5: MSTORE v17b1(0x0), v17a2(0x4)
    0x17b6: v17b6(0x20) = CONST 
    0x17ba: v17ba = SHA3 v17b1(0x0), v17b6(0x20)
    0x17bb: v17bb = CALLER 
    0x17bd: MSTORE v17b1(0x0), v17bb
    0x17be: v17be(0xe) = CONST 
    0x17c0: v17c0(0x10) = CONST 
    0x17c4: v17c4 = MUL v179earg1, v17c0(0x10)
    0x17c5: v17c5 = ADD v17c4, v17ba
    0x17c9: v17c9 = ADD v17c5, v17be(0xe)
    0x17cb: MSTORE v17b6(0x20), v17c9
    0x17cc: v17cc(0x40) = CONST 
    0x17d0: v17d0 = SHA3 v17b1(0x0), v17cc(0x40)
    0x17d1: v17d1(0x1) = CONST 
    0x17d4: MSTORE v17b1(0x0), v17d1(0x1)
    0x17d7: MSTORE v17b6(0x20), v17d0
    0x17d9: v17d9 = SHA3 v17b1(0x0), v17cc(0x40)
    0x17da: v17da = SLOAD v17d9
    0x17db: v17db = GT v17da, v17a0(0x0)
    0x17dd: v17dd(0x181e) = CONST 
    0x17e0: JUMPI v17dd(0x181e), v17db

    Begin block 0x17e1
    prev=[0x17b0], succ=[0x17f1, 0x17f2]
    =================================
    0x17e2: v17e2(0x0) = CONST 
    0x17e4: v17e4(0x4) = CONST 
    0x17e8: v17e8 = SLOAD v17e4(0x4)
    0x17ea: v17ea = LT v179earg1, v17e8
    0x17eb: v17eb = ISZERO v17ea
    0x17ec: v17ec = ISZERO v17eb
    0x17ed: v17ed(0x17f2) = CONST 
    0x17f0: JUMPI v17ed(0x17f2), v17ec

    Begin block 0x17f1
    prev=[0x17e1], succ=[]
    =================================
    0x17f1: THROW 

    Begin block 0x17f2
    prev=[0x17e1], succ=[0x181e]
    =================================
    0x17f3: v17f3(0x0) = CONST 
    0x17f7: MSTORE v17f3(0x0), v17e4(0x4)
    0x17f8: v17f8(0x20) = CONST 
    0x17fc: v17fc = SHA3 v17f3(0x0), v17f8(0x20)
    0x17fd: v17fd = CALLER 
    0x17ff: MSTORE v17f3(0x0), v17fd
    0x1800: v1800(0xe) = CONST 
    0x1802: v1802(0x10) = CONST 
    0x1806: v1806 = MUL v179earg1, v1802(0x10)
    0x1807: v1807 = ADD v1806, v17fc
    0x180b: v180b = ADD v1807, v1800(0xe)
    0x180d: MSTORE v17f8(0x20), v180b
    0x180e: v180e(0x40) = CONST 
    0x1812: v1812 = SHA3 v17f3(0x0), v180e(0x40)
    0x1813: v1813(0x2) = CONST 
    0x1816: MSTORE v17f3(0x0), v1813(0x2)
    0x1819: MSTORE v17f8(0x20), v1812
    0x181b: v181b = SHA3 v17f3(0x0), v180e(0x40)
    0x181c: v181c = SLOAD v181b
    0x181d: v181d = GT v181c, v17e2(0x0)
    0xfee4: vfee4(0x181e) = CONST 
    0xff04: JUMP vfee4(0x181e)

    Begin block 0x181e
    prev=[0x17b0, 0x17f2], succ=[0x1824, 0x1861]
    =================================
    0x181e_0x0: v181e_0 = PHI v17db, v181d
    0x1820: v1820(0x1861) = CONST 
    0x1823: JUMPI v1820(0x1861), v181e_0

    Begin block 0x1824
    prev=[0x181e], succ=[0x1834, 0x1835]
    =================================
    0x1825: v1825(0x0) = CONST 
    0x1827: v1827(0x4) = CONST 
    0x182b: v182b = SLOAD v1827(0x4)
    0x182d: v182d = LT v179earg1, v182b
    0x182e: v182e = ISZERO v182d
    0x182f: v182f = ISZERO v182e
    0x1830: v1830(0x1835) = CONST 
    0x1833: JUMPI v1830(0x1835), v182f

    Begin block 0x1834
    prev=[0x1824], succ=[]
    =================================
    0x1834: THROW 

    Begin block 0x1835
    prev=[0x1824], succ=[0x1861]
    =================================
    0x1836: v1836(0x0) = CONST 
    0x183a: MSTORE v1836(0x0), v1827(0x4)
    0x183b: v183b(0x20) = CONST 
    0x183f: v183f = SHA3 v1836(0x0), v183b(0x20)
    0x1840: v1840 = CALLER 
    0x1842: MSTORE v1836(0x0), v1840
    0x1843: v1843(0xd) = CONST 
    0x1845: v1845(0x10) = CONST 
    0x1849: v1849 = MUL v179earg1, v1845(0x10)
    0x184a: v184a = ADD v1849, v183f
    0x184e: v184e = ADD v184a, v1843(0xd)
    0x1850: MSTORE v183b(0x20), v184e
    0x1851: v1851(0x40) = CONST 
    0x1855: v1855 = SHA3 v1836(0x0), v1851(0x40)
    0x1856: v1856(0x1) = CONST 
    0x1859: MSTORE v1836(0x0), v1856(0x1)
    0x185c: MSTORE v183b(0x20), v1855
    0x185e: v185e = SHA3 v1836(0x0), v1851(0x40)
    0x185f: v185f = SLOAD v185e
    0x1860: v1860 = GT v185f, v1825(0x0)
    0x108e4: v108e4(0x1861) = CONST 
    0x10904: JUMP v108e4(0x1861)

    Begin block 0x1861
    prev=[0x181e, 0x1835], succ=[0x1867, 0x18a4]
    =================================
    0x1861_0x0: v1861_0 = PHI v17db, v181d, v1860
    0x1863: v1863(0x18a4) = CONST 
    0x1866: JUMPI v1863(0x18a4), v1861_0

    Begin block 0x1867
    prev=[0x1861], succ=[0x1877, 0x1878]
    =================================
    0x1868: v1868(0x0) = CONST 
    0x186a: v186a(0x4) = CONST 
    0x186e: v186e = SLOAD v186a(0x4)
    0x1870: v1870 = LT v179earg1, v186e
    0x1871: v1871 = ISZERO v1870
    0x1872: v1872 = ISZERO v1871
    0x1873: v1873(0x1878) = CONST 
    0x1876: JUMPI v1873(0x1878), v1872

    Begin block 0x1877
    prev=[0x1867], succ=[]
    =================================
    0x1877: THROW 

    Begin block 0x1878
    prev=[0x1867], succ=[0x18a4]
    =================================
    0x1879: v1879(0x0) = CONST 
    0x187d: MSTORE v1879(0x0), v186a(0x4)
    0x187e: v187e(0x20) = CONST 
    0x1882: v1882 = SHA3 v1879(0x0), v187e(0x20)
    0x1883: v1883 = CALLER 
    0x1885: MSTORE v1879(0x0), v1883
    0x1886: v1886(0xd) = CONST 
    0x1888: v1888(0x10) = CONST 
    0x188c: v188c = MUL v179earg1, v1888(0x10)
    0x188d: v188d = ADD v188c, v1882
    0x1891: v1891 = ADD v188d, v1886(0xd)
    0x1893: MSTORE v187e(0x20), v1891
    0x1894: v1894(0x40) = CONST 
    0x1898: v1898 = SHA3 v1879(0x0), v1894(0x40)
    0x1899: v1899(0x2) = CONST 
    0x189c: MSTORE v1879(0x0), v1899(0x2)
    0x189f: MSTORE v187e(0x20), v1898
    0x18a1: v18a1 = SHA3 v1879(0x0), v1894(0x40)
    0x18a2: v18a2 = SLOAD v18a1
    0x18a3: v18a3 = GT v18a2, v1868(0x0)
    0x112e4: v112e4(0x18a4) = CONST 
    0x11304: JUMP v112e4(0x18a4)

    Begin block 0x18a4
    prev=[0x1861, 0x1878], succ=[0x18ab, 0x18af]
    =================================
    0x18a4_0x0: v18a4_0 = PHI v17db, v181d, v1860, v18a3
    0x18a5: v18a5 = ISZERO v18a4_0
    0x18a6: v18a6 = ISZERO v18a5
    0x18a7: v18a7(0x18af) = CONST 
    0x18aa: JUMPI v18a7(0x18af), v18a6

    Begin block 0x18ab
    prev=[0x18a4], succ=[]
    =================================
    0x18ab: v18ab(0x0) = CONST 
    0x18ae: REVERT v18ab(0x0), v18ab(0x0)

    Begin block 0x18af
    prev=[0x18a4], succ=[0x266e2]
    =================================
    0x18b0: v18b0(0x266e2) = CONST 
    0x18b4: v18b4 = CALLER 
    0x18b6: v18b6(0x19e9) = CONST 
    0x18b9: CALLPRIVATE v18b6(0x19e9), v179earg0, v18b4, v179earg1, v18b0(0x266e2)

    Begin block 0x266e2
    prev=[0x18af], succ=[]
    =================================
    0x266e6: RETURNPRIVATE v179earg2

}

function 0x18c0(v18c0arg0, v18c0arg1, v18c0arg2, v18c0arg3, v18c0arg4, v18c0arg5) private {
    Begin block 0x18c0
    prev=[], succ=[0x18d0, 0x18d1]
    =================================
    0x18c1: v18c1(0x0) = CONST 
    0x18c3: v18c3(0x4) = CONST 
    0x18c7: v18c7 = SLOAD v18c3(0x4)
    0x18c9: v18c9 = LT v18c0arg4, v18c7
    0x18ca: v18ca = ISZERO v18c9
    0x18cb: v18cb = ISZERO v18ca
    0x18cc: v18cc(0x18d1) = CONST 
    0x18cf: JUMPI v18cc(0x18d1), v18cb

    Begin block 0x18d0
    prev=[0x18c0], succ=[]
    =================================
    0x18d0: THROW 

    Begin block 0x18d1
    prev=[0x18c0], succ=[0x18ef, 0x18f3]
    =================================
    0x18d3: v18d3(0x0) = CONST 
    0x18d5: MSTORE v18d3(0x0), v18c3(0x4)
    0x18d6: v18d6(0x20) = CONST 
    0x18d8: v18d8(0x0) = CONST 
    0x18da: v18da = SHA3 v18d8(0x0), v18d6(0x20)
    0x18dc: v18dc(0x10) = CONST 
    0x18de: v18de = MUL v18dc(0x10), v18c0arg4
    0x18df: v18df = ADD v18de, v18da
    0x18e3: v18e3(0x3) = CONST 
    0x18e5: v18e5 = ADD v18e3(0x3), v18df
    0x18e6: v18e6 = SLOAD v18e5
    0x18e7: v18e7 = TIMESTAMP 
    0x18e8: v18e8 = LT v18e7, v18e6
    0x18e9: v18e9 = ISZERO v18e8
    0x18ea: v18ea = ISZERO v18e9
    0x18eb: v18eb(0x18f3) = CONST 
    0x18ee: JUMPI v18eb(0x18f3), v18ea

    Begin block 0x18ef
    prev=[0x18d1], succ=[]
    =================================
    0x18ef: v18ef(0x0) = CONST 
    0x18f2: REVERT v18ef(0x0), v18ef(0x0)

    Begin block 0x18f3
    prev=[0x18d1], succ=[0x1900, 0x1904]
    =================================
    0x18f4: v18f4(0x6) = CONST 
    0x18f7: v18f7 = ADD v18df, v18f4(0x6)
    0x18f8: v18f8 = SLOAD v18f7
    0x18f9: v18f9(0x1) = CONST 
    0x18fb: v18fb = EQ v18f9(0x1), v18f8
    0x18fc: v18fc(0x1904) = CONST 
    0x18ff: JUMPI v18fc(0x1904), v18fb

    Begin block 0x1900
    prev=[0x18f3], succ=[]
    =================================
    0x1900: v1900(0x0) = CONST 
    0x1903: REVERT v1900(0x0), v1900(0x0)

    Begin block 0x1904
    prev=[0x18f3], succ=[]
    =================================
    0x1905: v1905(0x1) = CONST 
    0x1907: v1907(0xa0) = CONST 
    0x1909: v1909(0x2) = CONST 
    0x190b: v190b(0x10000000000000000000000000000000000000000) = EXP v1909(0x2), v1907(0xa0)
    0x190c: v190c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v190b(0x10000000000000000000000000000000000000000), v1905(0x1)
    0x190e: v190e = AND v18c0arg1, v190c(0xffffffffffffffffffffffffffffffffffffffff)
    0x190f: v190f(0x0) = CONST 
    0x1913: MSTORE v190f(0x0), v190e
    0x1914: v1914(0xd) = CONST 
    0x1917: v1917 = ADD v18df, v1914(0xd)
    0x1918: v1918(0x20) = CONST 
    0x191c: MSTORE v1918(0x20), v1917
    0x191d: v191d(0x40) = CONST 
    0x1921: v1921 = SHA3 v190f(0x0), v191d(0x40)
    0x1924: MSTORE v190f(0x0), v18c0arg3
    0x1926: MSTORE v1918(0x20), v1921
    0x1929: v1929 = SHA3 v190f(0x0), v191d(0x40)
    0x192b: v192b = SLOAD v1929
    0x192c: v192c = CALLVALUE 
    0x192f: v192f = ADD v192c, v192b
    0x1931: SSTORE v1929, v192f
    0x1934: MSTORE v190f(0x0), v18c0arg2
    0x1935: v1935(0x2) = CONST 
    0x1939: v1939 = ADD v1929, v1935(0x2)
    0x193b: MSTORE v1918(0x20), v1939
    0x193f: v193f = SHA3 v190f(0x0), v191d(0x40)
    0x1941: v1941 = SLOAD v193f
    0x1943: v1943 = ADD v192c, v1941
    0x1945: SSTORE v193f, v1943
    0x1946: v1946(0x9) = CONST 
    0x1949: v1949 = ADD v18df, v1946(0x9)
    0x194b: v194b = SLOAD v1949
    0x194e: v194e = ADD v192c, v194b
    0x1951: SSTORE v1949, v194e
    0x1953: v1953 = MLOAD v191d(0x40)
    0x1956: MSTORE v1953, v18c0arg4
    0x1959: v1959 = ADD v1953, v1918(0x20)
    0x195c: MSTORE v1959, v18c0arg0
    0x195e: v195e = MLOAD v191d(0x40)
    0x195f: v195f(0x21c02be65fa434a2e6b80a50c93b2654e65a53835f1b04697e4b5c09175beb13) = CONST 
    0x1984: v1984 = SUB v1953, v195e
    0x1987: v1987 = ADD v191d(0x40), v1984
    0x1989: LOG1 v195e, v1987, v195f(0x21c02be65fa434a2e6b80a50c93b2654e65a53835f1b04697e4b5c09175beb13)
    0x198a: v198a(0x1) = CONST 
    0x198c: v198c(0xa0) = CONST 
    0x198e: v198e(0x2) = CONST 
    0x1990: v1990(0x10000000000000000000000000000000000000000) = EXP v198e(0x2), v198c(0xa0)
    0x1991: v1991(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1990(0x10000000000000000000000000000000000000000), v198a(0x1)
    0x1993: v1993 = AND v18c0arg1, v1991(0xffffffffffffffffffffffffffffffffffffffff)
    0x1994: v1994(0x0) = CONST 
    0x1998: MSTORE v1994(0x0), v1993
    0x1999: v1999(0xd) = CONST 
    0x199c: v199c = ADD v18df, v1999(0xd)
    0x199d: v199d(0x20) = CONST 
    0x19a1: MSTORE v199d(0x20), v199c
    0x19a2: v19a2(0x40) = CONST 
    0x19a6: v19a6 = SHA3 v1994(0x0), v19a2(0x40)
    0x19a9: MSTORE v1994(0x0), v18c0arg3
    0x19ab: MSTORE v199d(0x20), v19a6
    0x19af: v19af = SHA3 v1994(0x0), v19a2(0x40)
    0x19b0: v19b0 = SLOAD v19af
    0x19b2: v19b2 = MLOAD v19a2(0x40)
    0x19b5: MSTORE v19b2, v19b0
    0x19b7: v19b7 = MLOAD v19a2(0x40)
    0x19b8: v19b8(0x72db17618faa0dcae9145af507e210a9234e6659a2f96e8bd184a05dfcdb78f0) = CONST 
    0x19dc: v19dc = SUB v19b2, v19b7
    0x19df: v19df = ADD v199d(0x20), v19dc
    0x19e1: LOG1 v19b7, v19df, v19b8(0x72db17618faa0dcae9145af507e210a9234e6659a2f96e8bd184a05dfcdb78f0)
    0x19e8: RETURNPRIVATE v18c0arg5

}

function total()() public {
    Begin block 0x18d
    prev=[], succ=[0x195, 0x199]
    =================================
    0x18e: v18e = CALLVALUE 
    0x190: v190 = ISZERO v18e
    0x191: v191(0x199) = CONST 
    0x194: JUMPI v191(0x199), v190

    Begin block 0x195
    prev=[0x18d], succ=[]
    =================================
    0x195: v195(0x0) = CONST 
    0x198: REVERT v195(0x0), v195(0x0)

    Begin block 0x199
    prev=[0x18d], succ=[0x825]
    =================================
    0x19b: v19b(0x26249) = CONST 
    0x19e: v19e(0x825) = CONST 
    0x1a1: JUMP v19e(0x825)

    Begin block 0x825
    prev=[0x199], succ=[0x26249]
    =================================
    0x826: v826(0x6) = CONST 
    0x828: v828 = SLOAD v826(0x6)
    0x82a: JUMP v19b(0x26249)

    Begin block 0x26249
    prev=[0x825], succ=[]
    =================================
    0x2624a: v2624a(0x40) = CONST 
    0x2624d: v2624d = MLOAD v2624a(0x40)
    0x26250: MSTORE v2624d, v828
    0x26251: v26251 = MLOAD v2624a(0x40)
    0x26255: v26255 = SUB v2624d, v26251
    0x26256: v26256(0x20) = CONST 
    0x26258: v26258 = ADD v26256(0x20), v26255
    0x2625a: RETURN v26251, v26258

}

function 0x19e9(v19e9arg0, v19e9arg1, v19e9arg2, v19e9arg3) private {
    Begin block 0x19e9
    prev=[], succ=[0x19fd, 0x19fe]
    =================================
    0x19ea: v19ea(0x0) = CONST 
    0x19ed: v19ed(0x0) = CONST 
    0x19f0: v19f0(0x4) = CONST 
    0x19f4: v19f4 = SLOAD v19f0(0x4)
    0x19f6: v19f6 = LT v19e9arg2, v19f4
    0x19f7: v19f7 = ISZERO v19f6
    0x19f8: v19f8 = ISZERO v19f7
    0x19f9: v19f9(0x19fe) = CONST 
    0x19fc: JUMPI v19f9(0x19fe), v19f8

    Begin block 0x19fd
    prev=[0x19e9], succ=[]
    =================================
    0x19fd: THROW 

    Begin block 0x19fe
    prev=[0x19e9], succ=[0x1a1d, 0x1a21]
    =================================
    0x1a00: v1a00(0x0) = CONST 
    0x1a02: MSTORE v1a00(0x0), v19f0(0x4)
    0x1a03: v1a03(0x20) = CONST 
    0x1a05: v1a05(0x0) = CONST 
    0x1a07: v1a07 = SHA3 v1a05(0x0), v1a03(0x20)
    0x1a09: v1a09(0x10) = CONST 
    0x1a0b: v1a0b = MUL v1a09(0x10), v19e9arg2
    0x1a0c: v1a0c = ADD v1a0b, v1a07
    0x1a10: v1a10(0x6) = CONST 
    0x1a12: v1a12 = ADD v1a10(0x6), v1a0c
    0x1a13: v1a13 = SLOAD v1a12
    0x1a14: v1a14(0x2) = CONST 
    0x1a16: v1a16 = EQ v1a14(0x2), v1a13
    0x1a17: v1a17 = ISZERO v1a16
    0x1a18: v1a18 = ISZERO v1a17
    0x1a19: v1a19(0x1a21) = CONST 
    0x1a1c: JUMPI v1a19(0x1a21), v1a18

    Begin block 0x1a1d
    prev=[0x19fe], succ=[]
    =================================
    0x1a1d: v1a1d(0x0) = CONST 
    0x1a20: REVERT v1a1d(0x0), v1a1d(0x0)

    Begin block 0x1a21
    prev=[0x19fe], succ=[0x1a2d, 0x1a31]
    =================================
    0x1a22: v1a22(0x5) = CONST 
    0x1a25: v1a25 = ADD v1a0c, v1a22(0x5)
    0x1a26: v1a26 = SLOAD v1a25
    0x1a27: v1a27 = TIMESTAMP 
    0x1a28: v1a28 = GT v1a27, v1a26
    0x1a29: v1a29(0x1a31) = CONST 
    0x1a2c: JUMPI v1a29(0x1a31), v1a28

    Begin block 0x1a2d
    prev=[0x1a21], succ=[]
    =================================
    0x1a2d: v1a2d(0x0) = CONST 
    0x1a30: REVERT v1a2d(0x0), v1a2d(0x0)

    Begin block 0x1a31
    prev=[0x1a21], succ=[0x1a7a, 0x1a7b]
    =================================
    0x1a32: v1a32(0x1) = CONST 
    0x1a36: v1a36 = ADD v1a0c, v1a32(0x1)
    0x1a37: v1a37 = SLOAD v1a36
    0x1a38: v1a38(0x1) = CONST 
    0x1a3a: v1a3a(0xa0) = CONST 
    0x1a3c: v1a3c(0x2) = CONST 
    0x1a3e: v1a3e(0x10000000000000000000000000000000000000000) = EXP v1a3c(0x2), v1a3a(0xa0)
    0x1a3f: v1a3f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a3e(0x10000000000000000000000000000000000000000), v1a38(0x1)
    0x1a41: v1a41 = AND v19e9arg1, v1a3f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a42: v1a42(0x0) = CONST 
    0x1a46: MSTORE v1a42(0x0), v1a41
    0x1a47: v1a47(0xe) = CONST 
    0x1a4a: v1a4a = ADD v1a0c, v1a47(0xe)
    0x1a4b: v1a4b(0x20) = CONST 
    0x1a4f: MSTORE v1a4b(0x20), v1a4a
    0x1a50: v1a50(0x40) = CONST 
    0x1a54: v1a54 = SHA3 v1a42(0x0), v1a50(0x40)
    0x1a55: v1a55(0x7) = CONST 
    0x1a58: v1a58 = ADD v1a0c, v1a55(0x7)
    0x1a59: v1a59 = SLOAD v1a58
    0x1a5b: MSTORE v1a42(0x0), v1a59
    0x1a5e: MSTORE v1a4b(0x20), v1a54
    0x1a60: v1a60 = SHA3 v1a42(0x0), v1a50(0x40)
    0x1a63: v1a63 = ADD v1a32(0x1), v1a60
    0x1a64: v1a64 = SLOAD v1a63
    0x1a65: v1a65(0x64) = CONST 
    0x1a68: v1a68 = MUL v1a37, v1a64
    0x1a69: v1a69 = DIV v1a68, v1a65(0x64)
    0x1a6c: v1a6c(0x64) = CONST 
    0x1a6e: v1a6e(0x0) = CONST 
    0x1a70: v1a70 = SLOAD v1a6e(0x0)
    0x1a72: v1a72 = MUL v1a69, v1a70
    0x1a74: v1a74(0x0) = ISZERO v1a6c(0x64)
    0x1a75: v1a75(0x1) = ISZERO v1a74(0x0)
    0x1a76: v1a76(0x1a7b) = CONST 
    0x1a79: JUMPI v1a76(0x1a7b), v1a75(0x1)

    Begin block 0x1a7a
    prev=[0x1a31], succ=[]
    =================================
    0x1a7a: THROW 

    Begin block 0x1a7b
    prev=[0x1a31], succ=[0x1adf, 0x1ae3]
    =================================
    0x1a7c: v1a7c(0x1) = CONST 
    0x1a7e: v1a7e(0xa0) = CONST 
    0x1a80: v1a80(0x2) = CONST 
    0x1a82: v1a82(0x10000000000000000000000000000000000000000) = EXP v1a80(0x2), v1a7e(0xa0)
    0x1a83: v1a83(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a82(0x10000000000000000000000000000000000000000), v1a7c(0x1)
    0x1a85: v1a85 = AND v19e9arg1, v1a83(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a86: v1a86(0x0) = CONST 
    0x1a8a: MSTORE v1a86(0x0), v1a85
    0x1a8b: v1a8b(0xe) = CONST 
    0x1a8e: v1a8e = ADD v1a0c, v1a8b(0xe)
    0x1a8f: v1a8f(0x20) = CONST 
    0x1a93: MSTORE v1a8f(0x20), v1a8e
    0x1a94: v1a94(0x40) = CONST 
    0x1a98: v1a98 = SHA3 v1a86(0x0), v1a94(0x40)
    0x1a99: v1a99(0x7) = CONST 
    0x1a9c: v1a9c = ADD v1a0c, v1a99(0x7)
    0x1a9d: v1a9d = SLOAD v1a9c
    0x1a9f: MSTORE v1a86(0x0), v1a9d
    0x1aa1: MSTORE v1a8f(0x20), v1a98
    0x1aa4: v1aa4 = SHA3 v1a86(0x0), v1a94(0x40)
    0x1aa5: v1aa5(0x1) = CONST 
    0x1aa9: v1aa9 = ADD v1aa5(0x1), v1aa4
    0x1aaa: v1aaa = SLOAD v1aa9
    0x1aad: MSTORE v1a86(0x0), v1a85
    0x1aae: v1aae(0xd) = CONST 
    0x1ab1: v1ab1 = ADD v1a0c, v1aae(0xd)
    0x1ab3: MSTORE v1a8f(0x20), v1ab1
    0x1ab6: v1ab6 = SHA3 v1a86(0x0), v1a94(0x40)
    0x1ab9: MSTORE v1a86(0x0), v1aa5(0x1)
    0x1abc: MSTORE v1a8f(0x20), v1ab6
    0x1abf: v1abf = SHA3 v1a86(0x0), v1a94(0x40)
    0x1ac0: v1ac0 = SLOAD v1abf
    0x1ac1: v1ac1(0x2) = CONST 
    0x1ac4: MSTORE v1a86(0x0), v1ac1(0x2)
    0x1ac7: v1ac7 = SHA3 v1a86(0x0), v1a94(0x40)
    0x1ac8: v1ac8 = SLOAD v1ac7
    0x1acc: v1acc = DIV v1a72, v1a6c(0x64)
    0x1ad0: v1ad0 = ADD v1ac0, v1aaa
    0x1ad3: v1ad3 = ADD v1ac8, v1ad0
    0x1ad8: v1ad8 = SUB v1ad3, v1a69
    0x1ad9: v1ad9 = LT v1ad8, v1a86(0x0)
    0x1ada: v1ada = ISZERO v1ad9
    0x1adb: v1adb(0x1ae3) = CONST 
    0x1ade: JUMPI v1adb(0x1ae3), v1ada

    Begin block 0x1adf
    prev=[0x1a7b], succ=[]
    =================================
    0x1adf: v1adf(0x0) = CONST 
    0x1ae2: REVERT v1adf(0x0), v1adf(0x0)

    Begin block 0x1ae3
    prev=[0x1a7b], succ=[0x1aef, 0x1af3]
    =================================
    0x1ae4: v1ae4(0x0) = CONST 
    0x1ae8: v1ae8 = SUB v1a69, v1acc
    0x1ae9: v1ae9 = LT v1ae8, v1ae4(0x0)
    0x1aea: v1aea = ISZERO v1ae9
    0x1aeb: v1aeb(0x1af3) = CONST 
    0x1aee: JUMPI v1aeb(0x1af3), v1aea

    Begin block 0x1aef
    prev=[0x1ae3], succ=[]
    =================================
    0x1aef: v1aef(0x0) = CONST 
    0x1af2: REVERT v1aef(0x0), v1aef(0x0)

    Begin block 0x1af3
    prev=[0x1ae3], succ=[0x1bac, 0x1bb5]
    =================================
    0x1af4: v1af4(0x1) = CONST 
    0x1af6: v1af6(0xa0) = CONST 
    0x1af8: v1af8(0x2) = CONST 
    0x1afa: v1afa(0x10000000000000000000000000000000000000000) = EXP v1af8(0x2), v1af6(0xa0)
    0x1afb: v1afb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1afa(0x10000000000000000000000000000000000000000), v1af4(0x1)
    0x1afd: v1afd = AND v19e9arg1, v1afb(0xffffffffffffffffffffffffffffffffffffffff)
    0x1afe: v1afe(0x0) = CONST 
    0x1b02: MSTORE v1afe(0x0), v1afd
    0x1b03: v1b03(0xd) = CONST 
    0x1b06: v1b06 = ADD v1a0c, v1b03(0xd)
    0x1b07: v1b07(0x20) = CONST 
    0x1b0b: MSTORE v1b07(0x20), v1b06
    0x1b0c: v1b0c(0x40) = CONST 
    0x1b10: v1b10 = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b11: v1b11(0x1) = CONST 
    0x1b15: MSTORE v1afe(0x0), v1b11(0x1)
    0x1b18: MSTORE v1b07(0x20), v1b10
    0x1b1b: v1b1b = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b1d: v1b1d = SLOAD v1b1b
    0x1b1e: v1b1e(0x9) = CONST 
    0x1b21: v1b21 = ADD v1a0c, v1b1e(0x9)
    0x1b23: v1b23 = SLOAD v1b21
    0x1b27: v1b27 = SUB v1b23, v1b1d
    0x1b2a: SSTORE v1b21, v1b27
    0x1b2b: v1b2b(0x2) = CONST 
    0x1b2f: MSTORE v1afe(0x0), v1b2b(0x2)
    0x1b32: v1b32 = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b34: v1b34 = SLOAD v1b32
    0x1b37: v1b37 = SUB v1b27, v1b34
    0x1b3a: SSTORE v1b21, v1b37
    0x1b3d: MSTORE v1afe(0x0), v1afd
    0x1b3e: v1b3e(0xe) = CONST 
    0x1b41: v1b41 = ADD v1a0c, v1b3e(0xe)
    0x1b43: MSTORE v1b07(0x20), v1b41
    0x1b46: v1b46 = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b49: MSTORE v1afe(0x0), v1b11(0x1)
    0x1b4c: MSTORE v1b07(0x20), v1b46
    0x1b4f: v1b4f = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b51: v1b51 = SLOAD v1b4f
    0x1b52: v1b52(0x8) = CONST 
    0x1b55: v1b55 = ADD v1a0c, v1b52(0x8)
    0x1b57: v1b57 = SLOAD v1b55
    0x1b5b: v1b5b = SUB v1b57, v1b51
    0x1b5e: SSTORE v1b55, v1b5b
    0x1b61: MSTORE v1afe(0x0), v1b2b(0x2)
    0x1b64: v1b64 = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b66: v1b66 = SLOAD v1b64
    0x1b69: v1b69 = SUB v1b5b, v1b66
    0x1b6b: SSTORE v1b55, v1b69
    0x1b6f: SSTORE v1b1b, v1afe(0x0)
    0x1b73: SSTORE v1b32, v1afe(0x0)
    0x1b76: SSTORE v1b4f, v1afe(0x0)
    0x1b7a: SSTORE v1b64, v1afe(0x0)
    0x1b7b: v1b7b(0x7) = CONST 
    0x1b7e: v1b7e = ADD v1a0c, v1b7b(0x7)
    0x1b7f: v1b7f = SLOAD v1b7e
    0x1b81: MSTORE v1afe(0x0), v1b7f
    0x1b84: v1b84 = SHA3 v1afe(0x0), v1b0c(0x40)
    0x1b87: v1b87 = ADD v1b11(0x1), v1b84
    0x1b8a: SSTORE v1b87, v1afe(0x0)
    0x1b8b: v1b8b = MLOAD v1b0c(0x40)
    0x1b8e: v1b8e = SUB v1ad3, v1a69
    0x1b90: v1b90 = ISZERO v1b8e
    0x1b91: v1b91(0x8fc) = CONST 
    0x1b94: v1b94 = MUL v1b91(0x8fc), v1b90
    0x1b9f: v1b9f = CALL v1b94, v1afd, v1b8e, v1b8b, v1afe(0x0), v1b8b, v1afe(0x0)
    0x1ba5: v1ba5 = ISZERO v1b9f
    0x1ba7: v1ba7 = ISZERO v1ba5
    0x1ba8: v1ba8(0x1bb5) = CONST 
    0x1bab: JUMPI v1ba8(0x1bb5), v1ba7

    Begin block 0x1bac
    prev=[0x1af3], succ=[]
    =================================
    0x1bac: v1bac = RETURNDATASIZE 
    0x1bad: v1bad(0x0) = CONST 
    0x1bb0: RETURNDATACOPY v1bad(0x0), v1bad(0x0), v1bac
    0x1bb1: v1bb1 = RETURNDATASIZE 
    0x1bb2: v1bb2(0x0) = CONST 
    0x1bb4: REVERT v1bb2(0x0), v1bb1

    Begin block 0x1bb5
    prev=[0x1af3], succ=[0x1be7, 0x1bf0]
    =================================
    0x1bb8: v1bb8 = SLOAD v1a0c
    0x1bb9: v1bb9(0x40) = CONST 
    0x1bbb: v1bbb = MLOAD v1bb9(0x40)
    0x1bbc: v1bbc(0x1) = CONST 
    0x1bbe: v1bbe(0xa0) = CONST 
    0x1bc0: v1bc0(0x2) = CONST 
    0x1bc2: v1bc2(0x10000000000000000000000000000000000000000) = EXP v1bc0(0x2), v1bbe(0xa0)
    0x1bc3: v1bc3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bc2(0x10000000000000000000000000000000000000000), v1bbc(0x1)
    0x1bc6: v1bc6 = AND v1bb8, v1bc3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bca: v1bca = SUB v1a69, v1acc
    0x1bcc: v1bcc = ISZERO v1bca
    0x1bcd: v1bcd(0x8fc) = CONST 
    0x1bd0: v1bd0 = MUL v1bcd(0x8fc), v1bcc
    0x1bd2: v1bd2(0x0) = CONST 
    0x1bda: v1bda = CALL v1bd0, v1bc6, v1bca, v1bbb, v1bd2(0x0), v1bbb, v1bd2(0x0)
    0x1be0: v1be0 = ISZERO v1bda
    0x1be2: v1be2 = ISZERO v1be0
    0x1be3: v1be3(0x1bf0) = CONST 
    0x1be6: JUMPI v1be3(0x1bf0), v1be2

    Begin block 0x1be7
    prev=[0x1bb5], succ=[]
    =================================
    0x1be7: v1be7 = RETURNDATASIZE 
    0x1be8: v1be8(0x0) = CONST 
    0x1beb: RETURNDATACOPY v1be8(0x0), v1be8(0x0), v1be7
    0x1bec: v1bec = RETURNDATASIZE 
    0x1bed: v1bed(0x0) = CONST 
    0x1bef: REVERT v1bed(0x0), v1bec

    Begin block 0x1bf0
    prev=[0x1bb5], succ=[0x1c22, 0x1c2b]
    =================================
    0x1bf2: v1bf2(0x5) = CONST 
    0x1bf4: v1bf4 = SLOAD v1bf2(0x5)
    0x1bf5: v1bf5(0x40) = CONST 
    0x1bf7: v1bf7 = MLOAD v1bf5(0x40)
    0x1bf8: v1bf8(0x1) = CONST 
    0x1bfa: v1bfa(0xa0) = CONST 
    0x1bfc: v1bfc(0x2) = CONST 
    0x1bfe: v1bfe(0x10000000000000000000000000000000000000000) = EXP v1bfc(0x2), v1bfa(0xa0)
    0x1bff: v1bff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bfe(0x10000000000000000000000000000000000000000), v1bf8(0x1)
    0x1c02: v1c02 = AND v1bf4, v1bff(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c05: v1c05 = ISZERO v1acc
    0x1c06: v1c06(0x8fc) = CONST 
    0x1c09: v1c09 = MUL v1c06(0x8fc), v1c05
    0x1c0d: v1c0d(0x0) = CONST 
    0x1c15: v1c15 = CALL v1c09, v1c02, v1acc, v1bf7, v1c0d(0x0), v1bf7, v1c0d(0x0)
    0x1c1b: v1c1b = ISZERO v1c15
    0x1c1d: v1c1d = ISZERO v1c1b
    0x1c1e: v1c1e(0x1c2b) = CONST 
    0x1c21: JUMPI v1c1e(0x1c2b), v1c1d

    Begin block 0x1c22
    prev=[0x1bf0], succ=[]
    =================================
    0x1c22: v1c22 = RETURNDATASIZE 
    0x1c23: v1c23(0x0) = CONST 
    0x1c26: RETURNDATACOPY v1c23(0x0), v1c23(0x0), v1c22
    0x1c27: v1c27 = RETURNDATASIZE 
    0x1c28: v1c28(0x0) = CONST 
    0x1c2a: REVERT v1c28(0x0), v1c27

    Begin block 0x1c2b
    prev=[0x1bf0], succ=[]
    =================================
    0x1c2d: v1c2d(0x40) = CONST 
    0x1c30: v1c30 = MLOAD v1c2d(0x40)
    0x1c33: MSTORE v1c30, v19e9arg2
    0x1c34: v1c34(0x20) = CONST 
    0x1c37: v1c37 = ADD v1c30, v1c34(0x20)
    0x1c3a: MSTORE v1c37, v19e9arg0
    0x1c3c: v1c3c = MLOAD v1c2d(0x40)
    0x1c3d: v1c3d(0x524cfe0d33d142e24b3c16c7f11234b23eae5fe14f95d328f3991837dc56d314) = CONST 
    0x1c62: v1c62 = SUB v1c30, v1c3c
    0x1c65: v1c65 = ADD v1c2d(0x40), v1c62
    0x1c67: LOG1 v1c3c, v1c65, v1c3d(0x524cfe0d33d142e24b3c16c7f11234b23eae5fe14f95d328f3991837dc56d314)
    0x1c68: v1c68(0x40) = CONST 
    0x1c6b: v1c6b = MLOAD v1c68(0x40)
    0x1c6e: MSTORE v1c6b, v1acc
    0x1c71: v1c71 = SUB v1a69, v1acc
    0x1c72: v1c72(0x20) = CONST 
    0x1c75: v1c75 = ADD v1c6b, v1c72(0x20)
    0x1c76: MSTORE v1c75, v1c71
    0x1c79: v1c79 = SUB v1ad3, v1a69
    0x1c7c: v1c7c = ADD v1c68(0x40), v1c6b
    0x1c7d: MSTORE v1c7c, v1c79
    0x1c7f: v1c7f = MLOAD v1c68(0x40)
    0x1c80: v1c80(0x8de0c4178df0ca7d776c505c09fe7699d34fb83545c4b23c03fc2e8746160488) = CONST 
    0x1ca4: v1ca4 = SUB v1c6b, v1c7f
    0x1ca5: v1ca5(0x60) = CONST 
    0x1ca7: v1ca7 = ADD v1ca5(0x60), v1ca4
    0x1ca9: LOG1 v1c7f, v1ca7, v1c80(0x8de0c4178df0ca7d776c505c09fe7699d34fb83545c4b23c03fc2e8746160488)
    0x1cb1: RETURNPRIVATE v19e9arg3

}

function init(uint256,uint256,uint256,bytes32)() public {
    Begin block 0x1b4
    prev=[], succ=[0x2627a]
    =================================
    0x1b5: v1b5(0x2627a) = CONST 
    0x1b8: v1b8(0x4) = CONST 
    0x1ba: v1ba = CALLDATALOAD v1b8(0x4)
    0x1bb: v1bb(0x24) = CONST 
    0x1bd: v1bd = CALLDATALOAD v1bb(0x24)
    0x1be: v1be(0x44) = CONST 
    0x1c0: v1c0 = CALLDATALOAD v1be(0x44)
    0x1c1: v1c1(0x64) = CONST 
    0x1c3: v1c3 = CALLDATALOAD v1c1(0x64)
    0x1c4: v1c4(0x82b) = CONST 
    0x1c7: CALLPRIVATE v1c4(0x82b), v1c3, v1c0, v1bd, v1ba, v1b5(0x2627a)

    Begin block 0x2627a
    prev=[0x1b4], succ=[]
    =================================
    0x2627b: STOP 

}

function getOpenData(uint256,uint256,address,uint256)() public {
    Begin block 0x1c8
    prev=[], succ=[0x1d0, 0x1d4]
    =================================
    0x1c9: v1c9 = CALLVALUE 
    0x1cb: v1cb = ISZERO v1c9
    0x1cc: v1cc(0x1d4) = CONST 
    0x1cf: JUMPI v1cc(0x1d4), v1cb

    Begin block 0x1d0
    prev=[0x1c8], succ=[]
    =================================
    0x1d0: v1d0(0x0) = CONST 
    0x1d3: REVERT v1d0(0x0), v1d0(0x0)

    Begin block 0x1d4
    prev=[0x1c8], succ=[0x83e]
    =================================
    0x1d6: v1d6(0x2629b) = CONST 
    0x1d9: v1d9(0x4) = CONST 
    0x1db: v1db = CALLDATALOAD v1d9(0x4)
    0x1dc: v1dc(0x24) = CONST 
    0x1de: v1de = CALLDATALOAD v1dc(0x24)
    0x1df: v1df(0x1) = CONST 
    0x1e1: v1e1(0xa0) = CONST 
    0x1e3: v1e3(0x2) = CONST 
    0x1e5: v1e5(0x10000000000000000000000000000000000000000) = EXP v1e3(0x2), v1e1(0xa0)
    0x1e6: v1e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e5(0x10000000000000000000000000000000000000000), v1df(0x1)
    0x1e7: v1e7(0x44) = CONST 
    0x1e9: v1e9 = CALLDATALOAD v1e7(0x44)
    0x1ea: v1ea = AND v1e9, v1e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1eb: v1eb(0x64) = CONST 
    0x1ed: v1ed = CALLDATALOAD v1eb(0x64)
    0x1ee: v1ee(0x83e) = CONST 
    0x1f1: JUMP v1ee(0x83e)

    Begin block 0x83e
    prev=[0x1d4], succ=[0x85e, 0x862]
    =================================
    0x83f: v83f(0x5) = CONST 
    0x841: v841 = SLOAD v83f(0x5)
    0x842: v842(0x0) = CONST 
    0x84f: v84f(0x1) = CONST 
    0x851: v851(0xa0) = CONST 
    0x853: v853(0x2) = CONST 
    0x855: v855(0x10000000000000000000000000000000000000000) = EXP v853(0x2), v851(0xa0)
    0x856: v856(0xffffffffffffffffffffffffffffffffffffffff) = SUB v855(0x10000000000000000000000000000000000000000), v84f(0x1)
    0x857: v857 = AND v856(0xffffffffffffffffffffffffffffffffffffffff), v841
    0x858: v858 = CALLER 
    0x859: v859 = EQ v858, v857
    0x85a: v85a(0x862) = CONST 
    0x85d: JUMPI v85a(0x862), v859

    Begin block 0x85e
    prev=[0x83e], succ=[]
    =================================
    0x85e: v85e(0x0) = CONST 
    0x861: REVERT v85e(0x0), v85e(0x0)

    Begin block 0x862
    prev=[0x83e], succ=[0x86f, 0x870]
    =================================
    0x863: v863(0x4) = CONST 
    0x866: v866 = SLOAD v863(0x4)
    0x86a: v86a = LT v1db, v866
    0x86b: v86b(0x870) = CONST 
    0x86e: JUMPI v86b(0x870), v86a

    Begin block 0x86f
    prev=[0x862], succ=[]
    =================================
    0x86f: THROW 

    Begin block 0x870
    prev=[0x862], succ=[0x2629b]
    =================================
    0x871: v871(0x0) = CONST 
    0x875: MSTORE v871(0x0), v863(0x4)
    0x876: v876(0x20) = CONST 
    0x87a: v87a = SHA3 v871(0x0), v876(0x20)
    0x87b: v87b(0x1) = CONST 
    0x87d: v87d(0xa0) = CONST 
    0x87f: v87f(0x2) = CONST 
    0x881: v881(0x10000000000000000000000000000000000000000) = EXP v87f(0x2), v87d(0xa0)
    0x882: v882(0xffffffffffffffffffffffffffffffffffffffff) = SUB v881(0x10000000000000000000000000000000000000000), v87b(0x1)
    0x886: v886 = AND v882(0xffffffffffffffffffffffffffffffffffffffff), v1ea
    0x888: MSTORE v871(0x0), v886
    0x889: v889(0x10) = CONST 
    0x88e: v88e = MUL v889(0x10), v1db
    0x891: v891 = ADD v87a, v88e
    0x892: v892(0xd) = CONST 
    0x894: v894 = ADD v892(0xd), v891
    0x896: MSTORE v876(0x20), v894
    0x897: v897(0x40) = CONST 
    0x89b: v89b = SHA3 v871(0x0), v897(0x40)
    0x89e: MSTORE v871(0x0), v1de
    0x8a1: MSTORE v876(0x20), v89b
    0x8a4: v8a4 = SHA3 v871(0x0), v897(0x40)
    0x8a6: v8a6 = SLOAD v8a4
    0x8a7: v8a7(0x1) = CONST 
    0x8aa: v8aa = ADD v8a4, v8a7(0x1)
    0x8ab: v8ab = SLOAD v8aa
    0x8ae: MSTORE v871(0x0), v1ed
    0x8af: v8af(0x2) = CONST 
    0x8b3: v8b3 = ADD v8a4, v8af(0x2)
    0x8b6: MSTORE v876(0x20), v8b3
    0x8b9: v8b9 = SHA3 v871(0x0), v897(0x40)
    0x8ba: v8ba = SLOAD v8b9
    0x8c9: JUMP v1d6(0x2629b)

    Begin block 0x2629b
    prev=[0x870], succ=[]
    =================================
    0x2629c: v2629c(0x40) = CONST 
    0x2629f: v2629f = MLOAD v2629c(0x40)
    0x262a2: MSTORE v2629f, v8a6
    0x262a3: v262a3(0x20) = CONST 
    0x262a6: v262a6 = ADD v2629f, v262a3(0x20)
    0x262aa: MSTORE v262a6, v8ab
    0x262ad: v262ad = ADD v2629c(0x40), v2629f
    0x262b1: MSTORE v262ad, v1ed
    0x262b2: v262b2(0x60) = CONST 
    0x262b5: v262b5 = ADD v2629f, v262b2(0x60)
    0x262b6: MSTORE v262b5, v8ba
    0x262b7: v262b7 = MLOAD v2629c(0x40)
    0x262bb: v262bb = SUB v2629f, v262b7
    0x262bc: v262bc(0x80) = CONST 
    0x262be: v262be = ADD v262bc(0x80), v262bb
    0x262c0: RETURN v262b7, v262be

}

function 0x1cb2(v1cb2arg0, v1cb2arg1, v1cb2arg2, v1cb2arg3, v1cb2arg4, v1cb2arg5, v1cb2arg6, v1cb2arg7) private {
    Begin block 0x1cb2
    prev=[], succ=[0x1cca, 0x1cce]
    =================================
    0x1cb3: v1cb3(0x0) = CONST 
    0x1cba: v1cba(0x1) = CONST 
    0x1cbc: v1cbc(0xa0) = CONST 
    0x1cbe: v1cbe(0x2) = CONST 
    0x1cc0: v1cc0(0x10000000000000000000000000000000000000000) = EXP v1cbe(0x2), v1cbc(0xa0)
    0x1cc1: v1cc1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cc0(0x10000000000000000000000000000000000000000), v1cba(0x1)
    0x1cc3: v1cc3 = AND v1cb2arg2, v1cc1(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cc4: v1cc4 = ISZERO v1cc3
    0x1cc5: v1cc5 = ISZERO v1cc4
    0x1cc6: v1cc6(0x1cce) = CONST 
    0x1cc9: JUMPI v1cc6(0x1cce), v1cc5

    Begin block 0x1cca
    prev=[0x1cb2], succ=[]
    =================================
    0x1cca: v1cca(0x0) = CONST 
    0x1ccd: REVERT v1cca(0x0), v1cca(0x0)

    Begin block 0x1cce
    prev=[0x1cb2], succ=[0x1cd9, 0x1cdd]
    =================================
    0x1ccf: v1ccf(0x1) = CONST 
    0x1cd1: v1cd1 = SLOAD v1ccf(0x1)
    0x1cd3: v1cd3 = LT v1cb2arg3, v1cd1
    0x1cd4: v1cd4 = ISZERO v1cd3
    0x1cd5: v1cd5(0x1cdd) = CONST 
    0x1cd8: JUMPI v1cd5(0x1cdd), v1cd4

    Begin block 0x1cd9
    prev=[0x1cce], succ=[]
    =================================
    0x1cd9: v1cd9(0x0) = CONST 
    0x1cdc: REVERT v1cd9(0x0), v1cd9(0x0)

    Begin block 0x1cdd
    prev=[0x1cce], succ=[0x1ce8, 0x1cec]
    =================================
    0x1cde: v1cde(0x1) = CONST 
    0x1ce0: v1ce0 = SLOAD v1cde(0x1)
    0x1ce2: v1ce2 = LT v1cb2arg1, v1ce0
    0x1ce3: v1ce3 = ISZERO v1ce2
    0x1ce4: v1ce4(0x1cec) = CONST 
    0x1ce7: JUMPI v1ce4(0x1cec), v1ce3

    Begin block 0x1ce8
    prev=[0x1cdd], succ=[]
    =================================
    0x1ce8: v1ce8(0x0) = CONST 
    0x1ceb: REVERT v1ce8(0x0), v1ce8(0x0)

    Begin block 0x1cec
    prev=[0x1cdd], succ=[0x1cf9, 0x1cfa]
    =================================
    0x1ced: v1ced(0x4) = CONST 
    0x1cf0: v1cf0 = SLOAD v1ced(0x4)
    0x1cf4: v1cf4 = LT v1cb2arg6, v1cf0
    0x1cf5: v1cf5(0x1cfa) = CONST 
    0x1cf8: JUMPI v1cf5(0x1cfa), v1cf4

    Begin block 0x1cf9
    prev=[0x1cec], succ=[]
    =================================
    0x1cf9: THROW 

    Begin block 0x1cfa
    prev=[0x1cec], succ=[0x1d19, 0x1d1d]
    =================================
    0x1cfc: v1cfc(0x0) = CONST 
    0x1cfe: MSTORE v1cfc(0x0), v1ced(0x4)
    0x1cff: v1cff(0x20) = CONST 
    0x1d01: v1d01(0x0) = CONST 
    0x1d03: v1d03 = SHA3 v1d01(0x0), v1cff(0x20)
    0x1d05: v1d05(0x10) = CONST 
    0x1d07: v1d07 = MUL v1d05(0x10), v1cb2arg6
    0x1d08: v1d08 = ADD v1d07, v1d03
    0x1d0c: v1d0c(0x6) = CONST 
    0x1d0e: v1d0e = ADD v1d0c(0x6), v1d08
    0x1d0f: v1d0f = SLOAD v1d0e
    0x1d10: v1d10(0x1) = CONST 
    0x1d12: v1d12 = EQ v1d10(0x1), v1d0f
    0x1d13: v1d13 = ISZERO v1d12
    0x1d14: v1d14 = ISZERO v1d13
    0x1d15: v1d15(0x1d1d) = CONST 
    0x1d18: JUMPI v1d15(0x1d1d), v1d14

    Begin block 0x1d19
    prev=[0x1cfa], succ=[]
    =================================
    0x1d19: v1d19(0x0) = CONST 
    0x1d1c: REVERT v1d19(0x0), v1d19(0x0)

    Begin block 0x1d1d
    prev=[0x1cfa], succ=[0x1d29, 0x1d2d]
    =================================
    0x1d1e: v1d1e(0x3) = CONST 
    0x1d21: v1d21 = ADD v1d08, v1d1e(0x3)
    0x1d22: v1d22 = SLOAD v1d21
    0x1d23: v1d23 = TIMESTAMP 
    0x1d24: v1d24 = LT v1d23, v1d22
    0x1d25: v1d25(0x1d2d) = CONST 
    0x1d28: JUMPI v1d25(0x1d2d), v1d24

    Begin block 0x1d29
    prev=[0x1d1d], succ=[]
    =================================
    0x1d29: v1d29(0x0) = CONST 
    0x1d2c: REVERT v1d29(0x0), v1d29(0x0)

    Begin block 0x1d2d
    prev=[0x1d1d], succ=[0x1d82, 0x1d83]
    =================================
    0x1d2f: v1d2f(0x3) = CONST 
    0x1d31: v1d31 = SUB v1d2f(0x3), v1cb2arg5
    0x1d34: v1d34 = CALLVALUE 
    0x1d38: v1d38(0xd) = CONST 
    0x1d3a: v1d3a = ADD v1d38(0xd), v1d08
    0x1d3b: v1d3b(0x0) = CONST 
    0x1d3e: v1d3e(0x1) = CONST 
    0x1d40: v1d40(0xa0) = CONST 
    0x1d42: v1d42(0x2) = CONST 
    0x1d44: v1d44(0x10000000000000000000000000000000000000000) = EXP v1d42(0x2), v1d40(0xa0)
    0x1d45: v1d45(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d44(0x10000000000000000000000000000000000000000), v1d3e(0x1)
    0x1d46: v1d46 = AND v1d45(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg2
    0x1d47: v1d47(0x1) = CONST 
    0x1d49: v1d49(0xa0) = CONST 
    0x1d4b: v1d4b(0x2) = CONST 
    0x1d4d: v1d4d(0x10000000000000000000000000000000000000000) = EXP v1d4b(0x2), v1d49(0xa0)
    0x1d4e: v1d4e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d4d(0x10000000000000000000000000000000000000000), v1d47(0x1)
    0x1d4f: v1d4f = AND v1d4e(0xffffffffffffffffffffffffffffffffffffffff), v1d46
    0x1d51: MSTORE v1d3b(0x0), v1d4f
    0x1d52: v1d52(0x20) = CONST 
    0x1d54: v1d54(0x20) = ADD v1d52(0x20), v1d3b(0x0)
    0x1d57: MSTORE v1d54(0x20), v1d3a
    0x1d58: v1d58(0x20) = CONST 
    0x1d5a: v1d5a(0x40) = ADD v1d58(0x20), v1d54(0x20)
    0x1d5b: v1d5b(0x0) = CONST 
    0x1d5d: v1d5d = SHA3 v1d5b(0x0), v1d5a(0x40)
    0x1d5e: v1d5e(0x0) = CONST 
    0x1d62: MSTORE v1d5e(0x0), v1d31
    0x1d63: v1d63(0x20) = CONST 
    0x1d65: v1d65(0x20) = ADD v1d63(0x20), v1d5e(0x0)
    0x1d68: MSTORE v1d65(0x20), v1d5d
    0x1d69: v1d69(0x20) = CONST 
    0x1d6b: v1d6b(0x40) = ADD v1d69(0x20), v1d65(0x20)
    0x1d6c: v1d6c(0x0) = CONST 
    0x1d6e: v1d6e = SHA3 v1d6c(0x0), v1d6b(0x40)
    0x1d6f: v1d6f(0x0) = CONST 
    0x1d71: v1d71 = ADD v1d6f(0x0), v1d6e
    0x1d72: v1d72 = SLOAD v1d71
    0x1d75: v1d75(0x1) = CONST 
    0x1d77: v1d77 = SLOAD v1d75(0x1)
    0x1d7a: v1d7a = MUL v1d34, v1cb2arg3
    0x1d7c: v1d7c = ISZERO v1d77
    0x1d7d: v1d7d = ISZERO v1d7c
    0x1d7e: v1d7e(0x1d83) = CONST 
    0x1d81: JUMPI v1d7e(0x1d83), v1d7d

    Begin block 0x1d82
    prev=[0x1d2d], succ=[]
    =================================
    0x1d82: THROW 

    Begin block 0x1d83
    prev=[0x1d2d], succ=[0x1d94, 0x1d95]
    =================================
    0x1d84: v1d84 = DIV v1d7a, v1d77
    0x1d87: v1d87(0x1) = CONST 
    0x1d89: v1d89 = SLOAD v1d87(0x1)
    0x1d8c: v1d8c = MUL v1d72, v1cb2arg1
    0x1d8e: v1d8e = ISZERO v1d89
    0x1d8f: v1d8f = ISZERO v1d8e
    0x1d90: v1d90(0x1d95) = CONST 
    0x1d93: JUMPI v1d90(0x1d95), v1d8f

    Begin block 0x1d94
    prev=[0x1d83], succ=[]
    =================================
    0x1d94: THROW 

    Begin block 0x1d95
    prev=[0x1d83], succ=[0x1da1, 0x1dac]
    =================================
    0x1d96: v1d96 = DIV v1d8c, v1d89
    0x1d9b: v1d9b = LT v1d84, v1d96
    0x1d9c: v1d9c = ISZERO v1d9b
    0x1d9d: v1d9d(0x1dac) = CONST 
    0x1da0: JUMPI v1d9d(0x1dac), v1d9c

    Begin block 0x1da1
    prev=[0x1d95], succ=[0x1db5]
    =================================
    0x1da4: v1da4 = SUB v1d84, v1d34
    0x1da8: v1da8(0x1db5) = CONST 
    0x1dab: JUMP v1da8(0x1db5)

    Begin block 0x1db5
    prev=[0x1da1, 0x1dac], succ=[0x1dc7, 0x1dcb]
    =================================
    0x1db6: v1db6(0x1) = CONST 
    0x1db8: v1db8 = SLOAD v1db6(0x1)
    0x1dbb: v1dbb = SUB v1cb2arg3, v1db8
    0x1dbd: v1dbd = MUL v1cb2arg1, v1dbb
    0x1dc0: v1dc0 = MUL v1cb2arg3, v1db8
    0x1dc1: v1dc1 = LT v1dc0, v1dbd
    0x1dc2: v1dc2 = ISZERO v1dc1
    0x1dc3: v1dc3(0x1dcb) = CONST 
    0x1dc6: JUMPI v1dc3(0x1dcb), v1dc2

    Begin block 0x1dc7
    prev=[0x1db5], succ=[]
    =================================
    0x1dc7: v1dc7(0x0) = CONST 
    0x1dca: REVERT v1dc7(0x0), v1dc7(0x0)

    Begin block 0x1dcb
    prev=[0x1db5], succ=[0x1e04, 0x1e08]
    =================================
    0x1dcb_0x2: v1dcb_2 = PHI v1d72, v1da4
    0x1dcc: v1dcc(0x1) = CONST 
    0x1dce: v1dce(0xa0) = CONST 
    0x1dd0: v1dd0(0x2) = CONST 
    0x1dd2: v1dd2(0x10000000000000000000000000000000000000000) = EXP v1dd0(0x2), v1dce(0xa0)
    0x1dd3: v1dd3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1dd2(0x10000000000000000000000000000000000000000), v1dcc(0x1)
    0x1dd5: v1dd5 = AND v1cb2arg2, v1dd3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1dd6: v1dd6(0x0) = CONST 
    0x1dda: MSTORE v1dd6(0x0), v1dd5
    0x1ddb: v1ddb(0xd) = CONST 
    0x1dde: v1dde = ADD v1d08, v1ddb(0xd)
    0x1ddf: v1ddf(0x20) = CONST 
    0x1de3: MSTORE v1ddf(0x20), v1dde
    0x1de4: v1de4(0x40) = CONST 
    0x1de8: v1de8 = SHA3 v1dd6(0x0), v1de4(0x40)
    0x1deb: MSTORE v1dd6(0x0), v1d31
    0x1ded: MSTORE v1ddf(0x20), v1de8
    0x1df0: v1df0 = SHA3 v1dd6(0x0), v1de4(0x40)
    0x1df3: MSTORE v1dd6(0x0), v1cb2arg1
    0x1df4: v1df4(0x2) = CONST 
    0x1df6: v1df6 = ADD v1df4(0x2), v1df0
    0x1df9: MSTORE v1ddf(0x20), v1df6
    0x1dfb: v1dfb = SHA3 v1dd6(0x0), v1de4(0x40)
    0x1dfc: v1dfc = SLOAD v1dfb
    0x1dfe: v1dfe = GT v1dcb_2, v1dfc
    0x1dff: v1dff = ISZERO v1dfe
    0x1e00: v1e00(0x1e08) = CONST 
    0x1e03: JUMPI v1e00(0x1e08), v1dff

    Begin block 0x1e04
    prev=[0x1dcb], succ=[]
    =================================
    0x1e04: v1e04(0x0) = CONST 
    0x1e07: REVERT v1e04(0x0), v1e04(0x0)

    Begin block 0x1e08
    prev=[0x1dcb], succ=[0x1e36, 0x1e3a]
    =================================
    0x1e08_0x2: v1e08_2 = PHI v1d72, v1da4
    0x1e09: v1e09(0x1) = CONST 
    0x1e0b: v1e0b(0xa0) = CONST 
    0x1e0d: v1e0d(0x2) = CONST 
    0x1e0f: v1e0f(0x10000000000000000000000000000000000000000) = EXP v1e0d(0x2), v1e0b(0xa0)
    0x1e10: v1e10(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e0f(0x10000000000000000000000000000000000000000), v1e09(0x1)
    0x1e12: v1e12 = AND v1cb2arg2, v1e10(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e13: v1e13(0x0) = CONST 
    0x1e17: MSTORE v1e13(0x0), v1e12
    0x1e18: v1e18(0xd) = CONST 
    0x1e1b: v1e1b = ADD v1d08, v1e18(0xd)
    0x1e1c: v1e1c(0x20) = CONST 
    0x1e20: MSTORE v1e1c(0x20), v1e1b
    0x1e21: v1e21(0x40) = CONST 
    0x1e25: v1e25 = SHA3 v1e13(0x0), v1e21(0x40)
    0x1e28: MSTORE v1e13(0x0), v1d31
    0x1e2b: MSTORE v1e1c(0x20), v1e25
    0x1e2d: v1e2d = SHA3 v1e13(0x0), v1e21(0x40)
    0x1e2e: v1e2e = SLOAD v1e2d
    0x1e30: v1e30 = GT v1e08_2, v1e2e
    0x1e31: v1e31 = ISZERO v1e30
    0x1e32: v1e32(0x1e3a) = CONST 
    0x1e35: JUMPI v1e32(0x1e3a), v1e31

    Begin block 0x1e36
    prev=[0x1e08], succ=[]
    =================================
    0x1e36: v1e36(0x0) = CONST 
    0x1e39: REVERT v1e36(0x0), v1e36(0x0)

    Begin block 0x1e3a
    prev=[0x1e08], succ=[]
    =================================
    0x1e3a_0x0: v1e3a_0 = PHI v1d84, v1d96
    0x1e3a_0x1: v1e3a_1 = PHI v1d84, v1d96
    0x1e3a_0x2: v1e3a_2 = PHI v1d72, v1da4
    0x1e3a_0x3: v1e3a_3 = PHI v1d34, v1daf
    0x1e3d: v1e3d(0xd) = CONST 
    0x1e3f: v1e3f = ADD v1e3d(0xd), v1d08
    0x1e40: v1e40(0x0) = CONST 
    0x1e43: v1e43(0x1) = CONST 
    0x1e45: v1e45(0xa0) = CONST 
    0x1e47: v1e47(0x2) = CONST 
    0x1e49: v1e49(0x10000000000000000000000000000000000000000) = EXP v1e47(0x2), v1e45(0xa0)
    0x1e4a: v1e4a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e49(0x10000000000000000000000000000000000000000), v1e43(0x1)
    0x1e4b: v1e4b = AND v1e4a(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg2
    0x1e4c: v1e4c(0x1) = CONST 
    0x1e4e: v1e4e(0xa0) = CONST 
    0x1e50: v1e50(0x2) = CONST 
    0x1e52: v1e52(0x10000000000000000000000000000000000000000) = EXP v1e50(0x2), v1e4e(0xa0)
    0x1e53: v1e53(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e52(0x10000000000000000000000000000000000000000), v1e4c(0x1)
    0x1e54: v1e54 = AND v1e53(0xffffffffffffffffffffffffffffffffffffffff), v1e4b
    0x1e56: MSTORE v1e40(0x0), v1e54
    0x1e57: v1e57(0x20) = CONST 
    0x1e59: v1e59(0x20) = ADD v1e57(0x20), v1e40(0x0)
    0x1e5c: MSTORE v1e59(0x20), v1e3f
    0x1e5d: v1e5d(0x20) = CONST 
    0x1e5f: v1e5f(0x40) = ADD v1e5d(0x20), v1e59(0x20)
    0x1e60: v1e60(0x0) = CONST 
    0x1e62: v1e62 = SHA3 v1e60(0x0), v1e5f(0x40)
    0x1e63: v1e63(0x0) = CONST 
    0x1e67: MSTORE v1e63(0x0), v1d31
    0x1e68: v1e68(0x20) = CONST 
    0x1e6a: v1e6a(0x20) = ADD v1e68(0x20), v1e63(0x0)
    0x1e6d: MSTORE v1e6a(0x20), v1e62
    0x1e6e: v1e6e(0x20) = CONST 
    0x1e70: v1e70(0x40) = ADD v1e6e(0x20), v1e6a(0x20)
    0x1e71: v1e71(0x0) = CONST 
    0x1e73: v1e73 = SHA3 v1e71(0x0), v1e70(0x40)
    0x1e74: v1e74(0x2) = CONST 
    0x1e76: v1e76 = ADD v1e74(0x2), v1e73
    0x1e77: v1e77(0x0) = CONST 
    0x1e7b: MSTORE v1e77(0x0), v1cb2arg1
    0x1e7c: v1e7c(0x20) = CONST 
    0x1e7e: v1e7e(0x20) = ADD v1e7c(0x20), v1e77(0x0)
    0x1e81: MSTORE v1e7e(0x20), v1e76
    0x1e82: v1e82(0x20) = CONST 
    0x1e84: v1e84(0x40) = ADD v1e82(0x20), v1e7e(0x20)
    0x1e85: v1e85(0x0) = CONST 
    0x1e87: v1e87 = SHA3 v1e85(0x0), v1e84(0x40)
    0x1e88: v1e88(0x0) = CONST 
    0x1e8c: v1e8c = SLOAD v1e87
    0x1e8d: v1e8d = SUB v1e8c, v1e3a_2
    0x1e93: SSTORE v1e87, v1e8d
    0x1e97: v1e97(0xd) = CONST 
    0x1e99: v1e99 = ADD v1e97(0xd), v1d08
    0x1e9a: v1e9a(0x0) = CONST 
    0x1e9d: v1e9d(0x1) = CONST 
    0x1e9f: v1e9f(0xa0) = CONST 
    0x1ea1: v1ea1(0x2) = CONST 
    0x1ea3: v1ea3(0x10000000000000000000000000000000000000000) = EXP v1ea1(0x2), v1e9f(0xa0)
    0x1ea4: v1ea4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ea3(0x10000000000000000000000000000000000000000), v1e9d(0x1)
    0x1ea5: v1ea5 = AND v1ea4(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg2
    0x1ea6: v1ea6(0x1) = CONST 
    0x1ea8: v1ea8(0xa0) = CONST 
    0x1eaa: v1eaa(0x2) = CONST 
    0x1eac: v1eac(0x10000000000000000000000000000000000000000) = EXP v1eaa(0x2), v1ea8(0xa0)
    0x1ead: v1ead(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1eac(0x10000000000000000000000000000000000000000), v1ea6(0x1)
    0x1eae: v1eae = AND v1ead(0xffffffffffffffffffffffffffffffffffffffff), v1ea5
    0x1eb0: MSTORE v1e9a(0x0), v1eae
    0x1eb1: v1eb1(0x20) = CONST 
    0x1eb3: v1eb3(0x20) = ADD v1eb1(0x20), v1e9a(0x0)
    0x1eb6: MSTORE v1eb3(0x20), v1e99
    0x1eb7: v1eb7(0x20) = CONST 
    0x1eb9: v1eb9(0x40) = ADD v1eb7(0x20), v1eb3(0x20)
    0x1eba: v1eba(0x0) = CONST 
    0x1ebc: v1ebc = SHA3 v1eba(0x0), v1eb9(0x40)
    0x1ebd: v1ebd(0x0) = CONST 
    0x1ec1: MSTORE v1ebd(0x0), v1d31
    0x1ec2: v1ec2(0x20) = CONST 
    0x1ec4: v1ec4(0x20) = ADD v1ec2(0x20), v1ebd(0x0)
    0x1ec7: MSTORE v1ec4(0x20), v1ebc
    0x1ec8: v1ec8(0x20) = CONST 
    0x1eca: v1eca(0x40) = ADD v1ec8(0x20), v1ec4(0x20)
    0x1ecb: v1ecb(0x0) = CONST 
    0x1ecd: v1ecd = SHA3 v1ecb(0x0), v1eca(0x40)
    0x1ece: v1ece(0x0) = CONST 
    0x1ed0: v1ed0 = ADD v1ece(0x0), v1ecd
    0x1ed1: v1ed1(0x0) = CONST 
    0x1ed5: v1ed5 = SLOAD v1ed0
    0x1ed6: v1ed6 = SUB v1ed5, v1e3a_2
    0x1edc: SSTORE v1ed0, v1ed6
    0x1ee0: v1ee0(0x9) = CONST 
    0x1ee2: v1ee2 = ADD v1ee0(0x9), v1d08
    0x1ee3: v1ee3(0x0) = CONST 
    0x1ee7: v1ee7 = SLOAD v1ee2
    0x1ee8: v1ee8 = SUB v1ee7, v1e3a_2
    0x1eee: SSTORE v1ee2, v1ee8
    0x1ef2: v1ef2(0xe) = CONST 
    0x1ef4: v1ef4 = ADD v1ef2(0xe), v1d08
    0x1ef5: v1ef5(0x0) = CONST 
    0x1ef8: v1ef8(0x1) = CONST 
    0x1efa: v1efa(0xa0) = CONST 
    0x1efc: v1efc(0x2) = CONST 
    0x1efe: v1efe(0x10000000000000000000000000000000000000000) = EXP v1efc(0x2), v1efa(0xa0)
    0x1eff: v1eff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1efe(0x10000000000000000000000000000000000000000), v1ef8(0x1)
    0x1f00: v1f00 = AND v1eff(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg2
    0x1f01: v1f01(0x1) = CONST 
    0x1f03: v1f03(0xa0) = CONST 
    0x1f05: v1f05(0x2) = CONST 
    0x1f07: v1f07(0x10000000000000000000000000000000000000000) = EXP v1f05(0x2), v1f03(0xa0)
    0x1f08: v1f08(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f07(0x10000000000000000000000000000000000000000), v1f01(0x1)
    0x1f09: v1f09 = AND v1f08(0xffffffffffffffffffffffffffffffffffffffff), v1f00
    0x1f0b: MSTORE v1ef5(0x0), v1f09
    0x1f0c: v1f0c(0x20) = CONST 
    0x1f0e: v1f0e(0x20) = ADD v1f0c(0x20), v1ef5(0x0)
    0x1f11: MSTORE v1f0e(0x20), v1ef4
    0x1f12: v1f12(0x20) = CONST 
    0x1f14: v1f14(0x40) = ADD v1f12(0x20), v1f0e(0x20)
    0x1f15: v1f15(0x0) = CONST 
    0x1f17: v1f17 = SHA3 v1f15(0x0), v1f14(0x40)
    0x1f18: v1f18(0x0) = CONST 
    0x1f1c: MSTORE v1f18(0x0), v1d31
    0x1f1d: v1f1d(0x20) = CONST 
    0x1f1f: v1f1f(0x20) = ADD v1f1d(0x20), v1f18(0x0)
    0x1f22: MSTORE v1f1f(0x20), v1f17
    0x1f23: v1f23(0x20) = CONST 
    0x1f25: v1f25(0x40) = ADD v1f23(0x20), v1f1f(0x20)
    0x1f26: v1f26(0x0) = CONST 
    0x1f28: v1f28 = SHA3 v1f26(0x0), v1f25(0x40)
    0x1f29: v1f29(0x2) = CONST 
    0x1f2b: v1f2b = ADD v1f29(0x2), v1f28
    0x1f2c: v1f2c(0x0) = CONST 
    0x1f30: MSTORE v1f2c(0x0), v1cb2arg1
    0x1f31: v1f31(0x20) = CONST 
    0x1f33: v1f33(0x20) = ADD v1f31(0x20), v1f2c(0x0)
    0x1f36: MSTORE v1f33(0x20), v1f2b
    0x1f37: v1f37(0x20) = CONST 
    0x1f39: v1f39(0x40) = ADD v1f37(0x20), v1f33(0x20)
    0x1f3a: v1f3a(0x0) = CONST 
    0x1f3c: v1f3c = SHA3 v1f3a(0x0), v1f39(0x40)
    0x1f3d: v1f3d(0x0) = CONST 
    0x1f41: v1f41 = SLOAD v1f3c
    0x1f42: v1f42 = ADD v1f41, v1e3a_2
    0x1f48: SSTORE v1f3c, v1f42
    0x1f4c: v1f4c(0xe) = CONST 
    0x1f4e: v1f4e = ADD v1f4c(0xe), v1d08
    0x1f4f: v1f4f(0x0) = CONST 
    0x1f52: v1f52(0x1) = CONST 
    0x1f54: v1f54(0xa0) = CONST 
    0x1f56: v1f56(0x2) = CONST 
    0x1f58: v1f58(0x10000000000000000000000000000000000000000) = EXP v1f56(0x2), v1f54(0xa0)
    0x1f59: v1f59(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f58(0x10000000000000000000000000000000000000000), v1f52(0x1)
    0x1f5a: v1f5a = AND v1f59(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg2
    0x1f5b: v1f5b(0x1) = CONST 
    0x1f5d: v1f5d(0xa0) = CONST 
    0x1f5f: v1f5f(0x2) = CONST 
    0x1f61: v1f61(0x10000000000000000000000000000000000000000) = EXP v1f5f(0x2), v1f5d(0xa0)
    0x1f62: v1f62(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f61(0x10000000000000000000000000000000000000000), v1f5b(0x1)
    0x1f63: v1f63 = AND v1f62(0xffffffffffffffffffffffffffffffffffffffff), v1f5a
    0x1f65: MSTORE v1f4f(0x0), v1f63
    0x1f66: v1f66(0x20) = CONST 
    0x1f68: v1f68(0x20) = ADD v1f66(0x20), v1f4f(0x0)
    0x1f6b: MSTORE v1f68(0x20), v1f4e
    0x1f6c: v1f6c(0x20) = CONST 
    0x1f6e: v1f6e(0x40) = ADD v1f6c(0x20), v1f68(0x20)
    0x1f6f: v1f6f(0x0) = CONST 
    0x1f71: v1f71 = SHA3 v1f6f(0x0), v1f6e(0x40)
    0x1f72: v1f72(0x0) = CONST 
    0x1f76: MSTORE v1f72(0x0), v1d31
    0x1f77: v1f77(0x20) = CONST 
    0x1f79: v1f79(0x20) = ADD v1f77(0x20), v1f72(0x0)
    0x1f7c: MSTORE v1f79(0x20), v1f71
    0x1f7d: v1f7d(0x20) = CONST 
    0x1f7f: v1f7f(0x40) = ADD v1f7d(0x20), v1f79(0x20)
    0x1f80: v1f80(0x0) = CONST 
    0x1f82: v1f82 = SHA3 v1f80(0x0), v1f7f(0x40)
    0x1f83: v1f83(0x0) = CONST 
    0x1f85: v1f85 = ADD v1f83(0x0), v1f82
    0x1f86: v1f86(0x0) = CONST 
    0x1f8a: v1f8a = SLOAD v1f85
    0x1f8b: v1f8b = ADD v1f8a, v1e3a_2
    0x1f91: SSTORE v1f85, v1f8b
    0x1f95: v1f95(0xe) = CONST 
    0x1f97: v1f97 = ADD v1f95(0xe), v1d08
    0x1f98: v1f98(0x0) = CONST 
    0x1f9b: v1f9b(0x1) = CONST 
    0x1f9d: v1f9d(0xa0) = CONST 
    0x1f9f: v1f9f(0x2) = CONST 
    0x1fa1: v1fa1(0x10000000000000000000000000000000000000000) = EXP v1f9f(0x2), v1f9d(0xa0)
    0x1fa2: v1fa2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1fa1(0x10000000000000000000000000000000000000000), v1f9b(0x1)
    0x1fa3: v1fa3 = AND v1fa2(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg2
    0x1fa4: v1fa4(0x1) = CONST 
    0x1fa6: v1fa6(0xa0) = CONST 
    0x1fa8: v1fa8(0x2) = CONST 
    0x1faa: v1faa(0x10000000000000000000000000000000000000000) = EXP v1fa8(0x2), v1fa6(0xa0)
    0x1fab: v1fab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1faa(0x10000000000000000000000000000000000000000), v1fa4(0x1)
    0x1fac: v1fac = AND v1fab(0xffffffffffffffffffffffffffffffffffffffff), v1fa3
    0x1fae: MSTORE v1f98(0x0), v1fac
    0x1faf: v1faf(0x20) = CONST 
    0x1fb1: v1fb1(0x20) = ADD v1faf(0x20), v1f98(0x0)
    0x1fb4: MSTORE v1fb1(0x20), v1f97
    0x1fb5: v1fb5(0x20) = CONST 
    0x1fb7: v1fb7(0x40) = ADD v1fb5(0x20), v1fb1(0x20)
    0x1fb8: v1fb8(0x0) = CONST 
    0x1fba: v1fba = SHA3 v1fb8(0x0), v1fb7(0x40)
    0x1fbb: v1fbb(0x0) = CONST 
    0x1fbf: MSTORE v1fbb(0x0), v1d31
    0x1fc0: v1fc0(0x20) = CONST 
    0x1fc2: v1fc2(0x20) = ADD v1fc0(0x20), v1fbb(0x0)
    0x1fc5: MSTORE v1fc2(0x20), v1fba
    0x1fc6: v1fc6(0x20) = CONST 
    0x1fc8: v1fc8(0x40) = ADD v1fc6(0x20), v1fc2(0x20)
    0x1fc9: v1fc9(0x0) = CONST 
    0x1fcb: v1fcb = SHA3 v1fc9(0x0), v1fc8(0x40)
    0x1fcc: v1fcc(0x1) = CONST 
    0x1fce: v1fce = ADD v1fcc(0x1), v1fcb
    0x1fcf: v1fcf(0x0) = CONST 
    0x1fd3: v1fd3 = SLOAD v1fce
    0x1fd4: v1fd4 = ADD v1fd3, v1e3a_0
    0x1fda: SSTORE v1fce, v1fd4
    0x1fde: v1fde(0x8) = CONST 
    0x1fe0: v1fe0 = ADD v1fde(0x8), v1d08
    0x1fe1: v1fe1(0x0) = CONST 
    0x1fe5: v1fe5 = SLOAD v1fe0
    0x1fe6: v1fe6 = ADD v1fe5, v1e3a_2
    0x1fec: SSTORE v1fe0, v1fe6
    0x1ff0: v1ff0(0xc) = CONST 
    0x1ff2: v1ff2 = ADD v1ff0(0xc), v1d08
    0x1ff3: v1ff3(0x0) = CONST 
    0x1ff7: MSTORE v1ff3(0x0), v1d31
    0x1ff8: v1ff8(0x20) = CONST 
    0x1ffa: v1ffa(0x20) = ADD v1ff8(0x20), v1ff3(0x0)
    0x1ffd: MSTORE v1ffa(0x20), v1ff2
    0x1ffe: v1ffe(0x20) = CONST 
    0x2000: v2000(0x40) = ADD v1ffe(0x20), v1ffa(0x20)
    0x2001: v2001(0x0) = CONST 
    0x2003: v2003 = SHA3 v2001(0x0), v2000(0x40)
    0x2004: v2004(0x0) = CONST 
    0x2008: v2008 = SLOAD v2003
    0x2009: v2009 = ADD v2008, v1e3a_2
    0x200f: SSTORE v2003, v2009
    0x2013: v2013(0xe) = CONST 
    0x2015: v2015 = ADD v2013(0xe), v1d08
    0x2016: v2016(0x0) = CONST 
    0x2019: v2019(0x1) = CONST 
    0x201b: v201b(0xa0) = CONST 
    0x201d: v201d(0x2) = CONST 
    0x201f: v201f(0x10000000000000000000000000000000000000000) = EXP v201d(0x2), v201b(0xa0)
    0x2020: v2020(0xffffffffffffffffffffffffffffffffffffffff) = SUB v201f(0x10000000000000000000000000000000000000000), v2019(0x1)
    0x2021: v2021 = AND v2020(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg4
    0x2022: v2022(0x1) = CONST 
    0x2024: v2024(0xa0) = CONST 
    0x2026: v2026(0x2) = CONST 
    0x2028: v2028(0x10000000000000000000000000000000000000000) = EXP v2026(0x2), v2024(0xa0)
    0x2029: v2029(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2028(0x10000000000000000000000000000000000000000), v2022(0x1)
    0x202a: v202a = AND v2029(0xffffffffffffffffffffffffffffffffffffffff), v2021
    0x202c: MSTORE v2016(0x0), v202a
    0x202d: v202d(0x20) = CONST 
    0x202f: v202f(0x20) = ADD v202d(0x20), v2016(0x0)
    0x2032: MSTORE v202f(0x20), v2015
    0x2033: v2033(0x20) = CONST 
    0x2035: v2035(0x40) = ADD v2033(0x20), v202f(0x20)
    0x2036: v2036(0x0) = CONST 
    0x2038: v2038 = SHA3 v2036(0x0), v2035(0x40)
    0x2039: v2039(0x0) = CONST 
    0x203d: MSTORE v2039(0x0), v1cb2arg5
    0x203e: v203e(0x20) = CONST 
    0x2040: v2040(0x20) = ADD v203e(0x20), v2039(0x0)
    0x2043: MSTORE v2040(0x20), v2038
    0x2044: v2044(0x20) = CONST 
    0x2046: v2046(0x40) = ADD v2044(0x20), v2040(0x20)
    0x2047: v2047(0x0) = CONST 
    0x2049: v2049 = SHA3 v2047(0x0), v2046(0x40)
    0x204a: v204a(0x2) = CONST 
    0x204c: v204c = ADD v204a(0x2), v2049
    0x204d: v204d(0x0) = CONST 
    0x2051: MSTORE v204d(0x0), v1cb2arg3
    0x2052: v2052(0x20) = CONST 
    0x2054: v2054(0x20) = ADD v2052(0x20), v204d(0x0)
    0x2057: MSTORE v2054(0x20), v204c
    0x2058: v2058(0x20) = CONST 
    0x205a: v205a(0x40) = ADD v2058(0x20), v2054(0x20)
    0x205b: v205b(0x0) = CONST 
    0x205d: v205d = SHA3 v205b(0x0), v205a(0x40)
    0x205e: v205e(0x0) = CONST 
    0x2062: v2062 = SLOAD v205d
    0x2063: v2063 = ADD v2062, v1e3a_3
    0x2069: SSTORE v205d, v2063
    0x206d: v206d(0xe) = CONST 
    0x206f: v206f = ADD v206d(0xe), v1d08
    0x2070: v2070(0x0) = CONST 
    0x2073: v2073(0x1) = CONST 
    0x2075: v2075(0xa0) = CONST 
    0x2077: v2077(0x2) = CONST 
    0x2079: v2079(0x10000000000000000000000000000000000000000) = EXP v2077(0x2), v2075(0xa0)
    0x207a: v207a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2079(0x10000000000000000000000000000000000000000), v2073(0x1)
    0x207b: v207b = AND v207a(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg4
    0x207c: v207c(0x1) = CONST 
    0x207e: v207e(0xa0) = CONST 
    0x2080: v2080(0x2) = CONST 
    0x2082: v2082(0x10000000000000000000000000000000000000000) = EXP v2080(0x2), v207e(0xa0)
    0x2083: v2083(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2082(0x10000000000000000000000000000000000000000), v207c(0x1)
    0x2084: v2084 = AND v2083(0xffffffffffffffffffffffffffffffffffffffff), v207b
    0x2086: MSTORE v2070(0x0), v2084
    0x2087: v2087(0x20) = CONST 
    0x2089: v2089(0x20) = ADD v2087(0x20), v2070(0x0)
    0x208c: MSTORE v2089(0x20), v206f
    0x208d: v208d(0x20) = CONST 
    0x208f: v208f(0x40) = ADD v208d(0x20), v2089(0x20)
    0x2090: v2090(0x0) = CONST 
    0x2092: v2092 = SHA3 v2090(0x0), v208f(0x40)
    0x2093: v2093(0x0) = CONST 
    0x2097: MSTORE v2093(0x0), v1cb2arg5
    0x2098: v2098(0x20) = CONST 
    0x209a: v209a(0x20) = ADD v2098(0x20), v2093(0x0)
    0x209d: MSTORE v209a(0x20), v2092
    0x209e: v209e(0x20) = CONST 
    0x20a0: v20a0(0x40) = ADD v209e(0x20), v209a(0x20)
    0x20a1: v20a1(0x0) = CONST 
    0x20a3: v20a3 = SHA3 v20a1(0x0), v20a0(0x40)
    0x20a4: v20a4(0x0) = CONST 
    0x20a6: v20a6 = ADD v20a4(0x0), v20a3
    0x20a7: v20a7(0x0) = CONST 
    0x20ab: v20ab = SLOAD v20a6
    0x20ac: v20ac = ADD v20ab, v1e3a_3
    0x20b2: SSTORE v20a6, v20ac
    0x20b6: v20b6(0xe) = CONST 
    0x20b8: v20b8 = ADD v20b6(0xe), v1d08
    0x20b9: v20b9(0x0) = CONST 
    0x20bc: v20bc(0x1) = CONST 
    0x20be: v20be(0xa0) = CONST 
    0x20c0: v20c0(0x2) = CONST 
    0x20c2: v20c2(0x10000000000000000000000000000000000000000) = EXP v20c0(0x2), v20be(0xa0)
    0x20c3: v20c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20c2(0x10000000000000000000000000000000000000000), v20bc(0x1)
    0x20c4: v20c4 = AND v20c3(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg4
    0x20c5: v20c5(0x1) = CONST 
    0x20c7: v20c7(0xa0) = CONST 
    0x20c9: v20c9(0x2) = CONST 
    0x20cb: v20cb(0x10000000000000000000000000000000000000000) = EXP v20c9(0x2), v20c7(0xa0)
    0x20cc: v20cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20cb(0x10000000000000000000000000000000000000000), v20c5(0x1)
    0x20cd: v20cd = AND v20cc(0xffffffffffffffffffffffffffffffffffffffff), v20c4
    0x20cf: MSTORE v20b9(0x0), v20cd
    0x20d0: v20d0(0x20) = CONST 
    0x20d2: v20d2(0x20) = ADD v20d0(0x20), v20b9(0x0)
    0x20d5: MSTORE v20d2(0x20), v20b8
    0x20d6: v20d6(0x20) = CONST 
    0x20d8: v20d8(0x40) = ADD v20d6(0x20), v20d2(0x20)
    0x20d9: v20d9(0x0) = CONST 
    0x20db: v20db = SHA3 v20d9(0x0), v20d8(0x40)
    0x20dc: v20dc(0x0) = CONST 
    0x20e0: MSTORE v20dc(0x0), v1cb2arg5
    0x20e1: v20e1(0x20) = CONST 
    0x20e3: v20e3(0x20) = ADD v20e1(0x20), v20dc(0x0)
    0x20e6: MSTORE v20e3(0x20), v20db
    0x20e7: v20e7(0x20) = CONST 
    0x20e9: v20e9(0x40) = ADD v20e7(0x20), v20e3(0x20)
    0x20ea: v20ea(0x0) = CONST 
    0x20ec: v20ec = SHA3 v20ea(0x0), v20e9(0x40)
    0x20ed: v20ed(0x1) = CONST 
    0x20ef: v20ef = ADD v20ed(0x1), v20ec
    0x20f0: v20f0(0x0) = CONST 
    0x20f4: v20f4 = SLOAD v20ef
    0x20f5: v20f5 = ADD v20f4, v1e3a_1
    0x20fb: SSTORE v20ef, v20f5
    0x20ff: v20ff(0x8) = CONST 
    0x2101: v2101 = ADD v20ff(0x8), v1d08
    0x2102: v2102(0x0) = CONST 
    0x2106: v2106 = SLOAD v2101
    0x2107: v2107 = ADD v2106, v1e3a_3
    0x210d: SSTORE v2101, v2107
    0x2111: v2111(0xc) = CONST 
    0x2113: v2113 = ADD v2111(0xc), v1d08
    0x2114: v2114(0x0) = CONST 
    0x2118: MSTORE v2114(0x0), v1cb2arg5
    0x2119: v2119(0x20) = CONST 
    0x211b: v211b(0x20) = ADD v2119(0x20), v2114(0x0)
    0x211e: MSTORE v211b(0x20), v2113
    0x211f: v211f(0x20) = CONST 
    0x2121: v2121(0x40) = ADD v211f(0x20), v211b(0x20)
    0x2122: v2122(0x0) = CONST 
    0x2124: v2124 = SHA3 v2122(0x0), v2121(0x40)
    0x2125: v2125(0x0) = CONST 
    0x2129: v2129 = SLOAD v2124
    0x212a: v212a = ADD v2129, v1e3a_3
    0x2130: SSTORE v2124, v212a
    0x2132: v2132(0x6a5ee55c9df2daa4375d2b5e4ec8b9e5662f1863207bcbe6e38c6f5fe3c24300) = CONST 
    0x2155: v2155(0x40) = CONST 
    0x2157: v2157 = MLOAD v2155(0x40)
    0x215b: MSTORE v2157, v1cb2arg6
    0x215c: v215c(0x20) = CONST 
    0x215e: v215e = ADD v215c(0x20), v2157
    0x2160: v2160(0x0) = CONST 
    0x2162: v2162(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2160(0x0)
    0x2163: v2163 = AND v2162(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1cb2arg0
    0x2164: v2164(0x0) = CONST 
    0x2166: v2166(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2164(0x0)
    0x2167: v2167 = AND v2166(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v2163
    0x2169: MSTORE v215e, v2167
    0x216a: v216a(0x20) = CONST 
    0x216c: v216c = ADD v216a(0x20), v215e
    0x2171: v2171(0x40) = CONST 
    0x2173: v2173 = MLOAD v2171(0x40)
    0x2176: v2176 = SUB v216c, v2173
    0x2178: LOG1 v2173, v2176, v2132(0x6a5ee55c9df2daa4375d2b5e4ec8b9e5662f1863207bcbe6e38c6f5fe3c24300)
    0x2179: v2179(0x7bc2bdf03b14356e89aa86930df0003eebc752e6ec9983a77e36d4306a7e696e) = CONST 
    0x219b: v219b(0xe) = CONST 
    0x219d: v219d = ADD v219b(0xe), v1d08
    0x219e: v219e(0x0) = CONST 
    0x21a1: v21a1(0x1) = CONST 
    0x21a3: v21a3(0xa0) = CONST 
    0x21a5: v21a5(0x2) = CONST 
    0x21a7: v21a7(0x10000000000000000000000000000000000000000) = EXP v21a5(0x2), v21a3(0xa0)
    0x21a8: v21a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21a7(0x10000000000000000000000000000000000000000), v21a1(0x1)
    0x21a9: v21a9 = AND v21a8(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg4
    0x21aa: v21aa(0x1) = CONST 
    0x21ac: v21ac(0xa0) = CONST 
    0x21ae: v21ae(0x2) = CONST 
    0x21b0: v21b0(0x10000000000000000000000000000000000000000) = EXP v21ae(0x2), v21ac(0xa0)
    0x21b1: v21b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21b0(0x10000000000000000000000000000000000000000), v21aa(0x1)
    0x21b2: v21b2 = AND v21b1(0xffffffffffffffffffffffffffffffffffffffff), v21a9
    0x21b4: MSTORE v219e(0x0), v21b2
    0x21b5: v21b5(0x20) = CONST 
    0x21b7: v21b7(0x20) = ADD v21b5(0x20), v219e(0x0)
    0x21ba: MSTORE v21b7(0x20), v219d
    0x21bb: v21bb(0x20) = CONST 
    0x21bd: v21bd(0x40) = ADD v21bb(0x20), v21b7(0x20)
    0x21be: v21be(0x0) = CONST 
    0x21c0: v21c0 = SHA3 v21be(0x0), v21bd(0x40)
    0x21c1: v21c1(0x0) = CONST 
    0x21c5: MSTORE v21c1(0x0), v1cb2arg5
    0x21c6: v21c6(0x20) = CONST 
    0x21c8: v21c8(0x20) = ADD v21c6(0x20), v21c1(0x0)
    0x21cb: MSTORE v21c8(0x20), v21c0
    0x21cc: v21cc(0x20) = CONST 
    0x21ce: v21ce(0x40) = ADD v21cc(0x20), v21c8(0x20)
    0x21cf: v21cf(0x0) = CONST 
    0x21d1: v21d1 = SHA3 v21cf(0x0), v21ce(0x40)
    0x21d2: v21d2(0x0) = CONST 
    0x21d4: v21d4 = ADD v21d2(0x0), v21d1
    0x21d5: v21d5 = SLOAD v21d4
    0x21d7: v21d7(0xe) = CONST 
    0x21d9: v21d9 = ADD v21d7(0xe), v1d08
    0x21da: v21da(0x0) = CONST 
    0x21dd: v21dd(0x1) = CONST 
    0x21df: v21df(0xa0) = CONST 
    0x21e1: v21e1(0x2) = CONST 
    0x21e3: v21e3(0x10000000000000000000000000000000000000000) = EXP v21e1(0x2), v21df(0xa0)
    0x21e4: v21e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21e3(0x10000000000000000000000000000000000000000), v21dd(0x1)
    0x21e5: v21e5 = AND v21e4(0xffffffffffffffffffffffffffffffffffffffff), v1cb2arg4
    0x21e6: v21e6(0x1) = CONST 
    0x21e8: v21e8(0xa0) = CONST 
    0x21ea: v21ea(0x2) = CONST 
    0x21ec: v21ec(0x10000000000000000000000000000000000000000) = EXP v21ea(0x2), v21e8(0xa0)
    0x21ed: v21ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21ec(0x10000000000000000000000000000000000000000), v21e6(0x1)
    0x21ee: v21ee = AND v21ed(0xffffffffffffffffffffffffffffffffffffffff), v21e5
    0x21f0: MSTORE v21da(0x0), v21ee
    0x21f1: v21f1(0x20) = CONST 
    0x21f3: v21f3(0x20) = ADD v21f1(0x20), v21da(0x0)
    0x21f6: MSTORE v21f3(0x20), v21d9
    0x21f7: v21f7(0x20) = CONST 
    0x21f9: v21f9(0x40) = ADD v21f7(0x20), v21f3(0x20)
    0x21fa: v21fa(0x0) = CONST 
    0x21fc: v21fc = SHA3 v21fa(0x0), v21f9(0x40)
    0x21fd: v21fd(0x0) = CONST 
    0x2201: MSTORE v21fd(0x0), v1cb2arg5
    0x2202: v2202(0x20) = CONST 
    0x2204: v2204(0x20) = ADD v2202(0x20), v21fd(0x0)
    0x2207: MSTORE v2204(0x20), v21fc
    0x2208: v2208(0x20) = CONST 
    0x220a: v220a(0x40) = ADD v2208(0x20), v2204(0x20)
    0x220b: v220b(0x0) = CONST 
    0x220d: v220d = SHA3 v220b(0x0), v220a(0x40)
    0x220e: v220e(0x1) = CONST 
    0x2210: v2210 = ADD v220e(0x1), v220d
    0x2211: v2211 = SLOAD v2210
    0x2212: v2212(0x40) = CONST 
    0x2214: v2214 = MLOAD v2212(0x40)
    0x2218: MSTORE v2214, v21d5
    0x2219: v2219(0x20) = CONST 
    0x221b: v221b = ADD v2219(0x20), v2214
    0x221e: MSTORE v221b, v2211
    0x221f: v221f(0x20) = CONST 
    0x2221: v2221 = ADD v221f(0x20), v221b
    0x2226: v2226(0x40) = CONST 
    0x2228: v2228 = MLOAD v2226(0x40)
    0x222b: v222b = SUB v2221, v2228
    0x222d: LOG1 v2228, v222b, v2179(0x7bc2bdf03b14356e89aa86930df0003eebc752e6ec9983a77e36d4306a7e696e)
    0x222e: v222e(0x1) = CONST 
    0x2230: v2230(0xa0) = CONST 
    0x2232: v2232(0x2) = CONST 
    0x2234: v2234(0x10000000000000000000000000000000000000000) = EXP v2232(0x2), v2230(0xa0)
    0x2235: v2235(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2234(0x10000000000000000000000000000000000000000), v222e(0x1)
    0x2237: v2237 = AND v1cb2arg2, v2235(0xffffffffffffffffffffffffffffffffffffffff)
    0x2238: v2238(0x0) = CONST 
    0x223c: MSTORE v2238(0x0), v2237
    0x223d: v223d(0xe) = CONST 
    0x2240: v2240 = ADD v1d08, v223d(0xe)
    0x2241: v2241(0x20) = CONST 
    0x2245: MSTORE v2241(0x20), v2240
    0x2246: v2246(0x40) = CONST 
    0x224a: v224a = SHA3 v2238(0x0), v2246(0x40)
    0x224d: MSTORE v2238(0x0), v1d31
    0x224f: MSTORE v2241(0x20), v224a
    0x2253: v2253 = SHA3 v2238(0x0), v2246(0x40)
    0x2255: v2255 = SLOAD v2253
    0x2256: v2256(0x1) = CONST 
    0x225a: v225a = ADD v2253, v2256(0x1)
    0x225b: v225b = SLOAD v225a
    0x225d: v225d = MLOAD v2246(0x40)
    0x2260: MSTORE v225d, v2255
    0x2263: v2263 = ADD v225d, v2241(0x20)
    0x2267: MSTORE v2263, v225b
    0x2269: v2269 = MLOAD v2246(0x40)
    0x226a: v226a(0x23664a17f87e2ab3ac3130a5341e46a8e241ffc60cf8c93e685e820528f985f) = CONST 
    0x228f: v228f = SUB v225d, v2269
    0x2292: v2292 = ADD v2246(0x40), v228f
    0x2294: LOG1 v2269, v2292, v226a(0x23664a17f87e2ab3ac3130a5341e46a8e241ffc60cf8c93e685e820528f985f)
    0x2295: v2295(0x1) = CONST 
    0x2297: v2297(0xa0) = CONST 
    0x2299: v2299(0x2) = CONST 
    0x229b: v229b(0x10000000000000000000000000000000000000000) = EXP v2299(0x2), v2297(0xa0)
    0x229c: v229c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v229b(0x10000000000000000000000000000000000000000), v2295(0x1)
    0x229e: v229e = AND v1cb2arg2, v229c(0xffffffffffffffffffffffffffffffffffffffff)
    0x229f: v229f(0x0) = CONST 
    0x22a3: MSTORE v229f(0x0), v229e
    0x22a4: v22a4(0xd) = CONST 
    0x22a7: v22a7 = ADD v1d08, v22a4(0xd)
    0x22a8: v22a8(0x20) = CONST 
    0x22ac: MSTORE v22a8(0x20), v22a7
    0x22ad: v22ad(0x40) = CONST 
    0x22b1: v22b1 = SHA3 v229f(0x0), v22ad(0x40)
    0x22b4: MSTORE v229f(0x0), v1d31
    0x22b6: MSTORE v22a8(0x20), v22b1
    0x22ba: v22ba = SHA3 v229f(0x0), v22ad(0x40)
    0x22bb: v22bb = SLOAD v22ba
    0x22bd: v22bd = MLOAD v22ad(0x40)
    0x22c0: MSTORE v22bd, v22bb
    0x22c2: v22c2 = MLOAD v22ad(0x40)
    0x22c3: v22c3(0xae77fdea615e7c9b213003d6210d211971694401b2dc8d193ecd5640ab80caea) = CONST 
    0x22e7: v22e7 = SUB v22bd, v22c2
    0x22ea: v22ea = ADD v22a8(0x20), v22e7
    0x22ec: LOG1 v22c2, v22ea, v22c3(0xae77fdea615e7c9b213003d6210d211971694401b2dc8d193ecd5640ab80caea)
    0x22fa: RETURNPRIVATE v1cb2arg7

    Begin block 0x1dac
    prev=[0x1d95], succ=[0x1db5]
    =================================
    0x1daf: v1daf = SUB v1d96, v1d72
    0x11ce4: v11ce4(0x1db5) = CONST 
    0x11d04: JUMP v11ce4(0x1db5)

}

function withdrawTrial()() public {
    Begin block 0x218
    prev=[], succ=[0x220, 0x224]
    =================================
    0x219: v219 = CALLVALUE 
    0x21b: v21b = ISZERO v219
    0x21c: v21c(0x224) = CONST 
    0x21f: JUMPI v21c(0x224), v21b

    Begin block 0x220
    prev=[0x218], succ=[]
    =================================
    0x220: v220(0x0) = CONST 
    0x223: REVERT v220(0x0), v220(0x0)

    Begin block 0x224
    prev=[0x218], succ=[0x8ca]
    =================================
    0x226: v226(0x262e0) = CONST 
    0x229: v229(0x8ca) = CONST 
    0x22c: JUMP v229(0x8ca)

    Begin block 0x8ca
    prev=[0x224], succ=[0x8dd, 0x8e1]
    =================================
    0x8cb: v8cb(0x5) = CONST 
    0x8cd: v8cd = SLOAD v8cb(0x5)
    0x8ce: v8ce(0x1) = CONST 
    0x8d0: v8d0(0xa0) = CONST 
    0x8d2: v8d2(0x2) = CONST 
    0x8d4: v8d4(0x10000000000000000000000000000000000000000) = EXP v8d2(0x2), v8d0(0xa0)
    0x8d5: v8d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d4(0x10000000000000000000000000000000000000000), v8ce(0x1)
    0x8d6: v8d6 = AND v8d5(0xffffffffffffffffffffffffffffffffffffffff), v8cd
    0x8d7: v8d7 = CALLER 
    0x8d8: v8d8 = EQ v8d7, v8d6
    0x8d9: v8d9(0x8e1) = CONST 
    0x8dc: JUMPI v8d9(0x8e1), v8d8

    Begin block 0x8dd
    prev=[0x8ca], succ=[]
    =================================
    0x8dd: v8dd(0x0) = CONST 
    0x8e0: REVERT v8dd(0x0), v8dd(0x0)

    Begin block 0x8e1
    prev=[0x8ca], succ=[0x914, 0x91d]
    =================================
    0x8e2: v8e2(0x5) = CONST 
    0x8e4: v8e4 = SLOAD v8e2(0x5)
    0x8e5: v8e5(0x6) = CONST 
    0x8e7: v8e7 = SLOAD v8e5(0x6)
    0x8e8: v8e8(0x40) = CONST 
    0x8ea: v8ea = MLOAD v8e8(0x40)
    0x8eb: v8eb(0x1) = CONST 
    0x8ed: v8ed(0xa0) = CONST 
    0x8ef: v8ef(0x2) = CONST 
    0x8f1: v8f1(0x10000000000000000000000000000000000000000) = EXP v8ef(0x2), v8ed(0xa0)
    0x8f2: v8f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f1(0x10000000000000000000000000000000000000000), v8eb(0x1)
    0x8f5: v8f5 = AND v8e4, v8f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f8: v8f8 = ISZERO v8e7
    0x8f9: v8f9(0x8fc) = CONST 
    0x8fc: v8fc = MUL v8f9(0x8fc), v8f8
    0x8ff: v8ff(0x0) = CONST 
    0x907: v907 = CALL v8fc, v8f5, v8e7, v8ea, v8ff(0x0), v8ea, v8ff(0x0)
    0x90d: v90d = ISZERO v907
    0x90f: v90f = ISZERO v90d
    0x910: v910(0x91d) = CONST 
    0x913: JUMPI v910(0x91d), v90f

    Begin block 0x914
    prev=[0x8e1], succ=[]
    =================================
    0x914: v914 = RETURNDATASIZE 
    0x915: v915(0x0) = CONST 
    0x918: RETURNDATACOPY v915(0x0), v915(0x0), v914
    0x919: v919 = RETURNDATASIZE 
    0x91a: v91a(0x0) = CONST 
    0x91c: REVERT v91a(0x0), v919

    Begin block 0x91d
    prev=[0x8e1], succ=[0x262e0]
    =================================
    0x91f: v91f(0x6) = CONST 
    0x921: v921 = SLOAD v91f(0x6)
    0x922: v922(0x40) = CONST 
    0x925: v925 = MLOAD v922(0x40)
    0x928: MSTORE v925, v921
    0x929: v929 = MLOAD v922(0x40)
    0x92a: v92a(0x55695de6b26d7ad9f5c580e5fe6656fe136d9217b3468db21fef3b3f8f89ff49) = CONST 
    0x94e: v94e = SUB v925, v929
    0x94f: v94f(0x20) = CONST 
    0x951: v951 = ADD v94f(0x20), v94e
    0x953: LOG1 v929, v951, v92a(0x55695de6b26d7ad9f5c580e5fe6656fe136d9217b3468db21fef3b3f8f89ff49)
    0x954: v954(0x0) = CONST 
    0x956: v956(0x6) = CONST 
    0x958: SSTORE v956(0x6), v954(0x0)
    0x959: JUMP v226(0x262e0)

    Begin block 0x262e0
    prev=[0x91d], succ=[]
    =================================
    0x262e1: STOP 

}

function collectTestDrive(uint256,address,bytes32)() public {
    Begin block 0x22d
    prev=[], succ=[0x235, 0x239]
    =================================
    0x22e: v22e = CALLVALUE 
    0x230: v230 = ISZERO v22e
    0x231: v231(0x239) = CONST 
    0x234: JUMPI v231(0x239), v230

    Begin block 0x235
    prev=[0x22d], succ=[]
    =================================
    0x235: v235(0x0) = CONST 
    0x238: REVERT v235(0x0), v235(0x0)

    Begin block 0x239
    prev=[0x22d], succ=[0x26301]
    =================================
    0x23b: v23b(0x26301) = CONST 
    0x23e: v23e(0x4) = CONST 
    0x240: v240 = CALLDATALOAD v23e(0x4)
    0x241: v241(0x1) = CONST 
    0x243: v243(0xa0) = CONST 
    0x245: v245(0x2) = CONST 
    0x247: v247(0x10000000000000000000000000000000000000000) = EXP v245(0x2), v243(0xa0)
    0x248: v248(0xffffffffffffffffffffffffffffffffffffffff) = SUB v247(0x10000000000000000000000000000000000000000), v241(0x1)
    0x249: v249(0x24) = CONST 
    0x24b: v24b = CALLDATALOAD v249(0x24)
    0x24c: v24c = AND v24b, v248(0xffffffffffffffffffffffffffffffffffffffff)
    0x24d: v24d(0x44) = CONST 
    0x24f: v24f = CALLDATALOAD v24d(0x44)
    0x250: v250(0x95a) = CONST 
    0x253: CALLPRIVATE v250(0x95a), v24f, v24c, v240, v23b(0x26301)

    Begin block 0x26301
    prev=[0x239], succ=[]
    =================================
    0x26302: STOP 

}

function 0x22fb(v22fbarg0, v22fbarg1, v22fbarg2, v22fbarg3) private {
    Begin block 0x22fb
    prev=[], succ=[0x230f, 0x2310]
    =================================
    0x22fc: v22fc(0x0) = CONST 
    0x22ff: v22ff(0x0) = CONST 
    0x2302: v2302(0x4) = CONST 
    0x2306: v2306 = SLOAD v2302(0x4)
    0x2308: v2308 = LT v22fbarg2, v2306
    0x2309: v2309 = ISZERO v2308
    0x230a: v230a = ISZERO v2309
    0x230b: v230b(0x2310) = CONST 
    0x230e: JUMPI v230b(0x2310), v230a

    Begin block 0x230f
    prev=[0x22fb], succ=[]
    =================================
    0x230f: THROW 

    Begin block 0x2310
    prev=[0x22fb], succ=[0x232f, 0x2333]
    =================================
    0x2312: v2312(0x0) = CONST 
    0x2314: MSTORE v2312(0x0), v2302(0x4)
    0x2315: v2315(0x20) = CONST 
    0x2317: v2317(0x0) = CONST 
    0x2319: v2319 = SHA3 v2317(0x0), v2315(0x20)
    0x231b: v231b(0x10) = CONST 
    0x231d: v231d = MUL v231b(0x10), v22fbarg2
    0x231e: v231e = ADD v231d, v2319
    0x2322: v2322(0x5) = CONST 
    0x2324: v2324 = ADD v2322(0x5), v231e
    0x2325: v2325 = SLOAD v2324
    0x2326: v2326 = TIMESTAMP 
    0x2327: v2327 = GT v2326, v2325
    0x2328: v2328 = ISZERO v2327
    0x2329: v2329 = ISZERO v2328
    0x232a: v232a = ISZERO v2329
    0x232b: v232b(0x2333) = CONST 
    0x232e: JUMPI v232b(0x2333), v232a

    Begin block 0x232f
    prev=[0x2310], succ=[]
    =================================
    0x232f: v232f(0x0) = CONST 
    0x2332: REVERT v232f(0x0), v232f(0x0)

    Begin block 0x2333
    prev=[0x2310], succ=[0x2340, 0x2344]
    =================================
    0x2334: v2334(0x6) = CONST 
    0x2337: v2337 = ADD v231e, v2334(0x6)
    0x2338: v2338 = SLOAD v2337
    0x2339: v2339(0x2) = CONST 
    0x233b: v233b = EQ v2339(0x2), v2338
    0x233c: v233c(0x2344) = CONST 
    0x233f: JUMPI v233c(0x2344), v233b

    Begin block 0x2340
    prev=[0x2333], succ=[]
    =================================
    0x2340: v2340(0x0) = CONST 
    0x2343: REVERT v2340(0x0), v2340(0x0)

    Begin block 0x2344
    prev=[0x2333], succ=[0x2352, 0x2356]
    =================================
    0x2345: v2345(0xb) = CONST 
    0x2348: v2348 = ADD v231e, v2345(0xb)
    0x2349: v2349 = SLOAD v2348
    0x234a: v234a(0xff) = CONST 
    0x234c: v234c = AND v234a(0xff), v2349
    0x234d: v234d = ISZERO v234c
    0x234e: v234e(0x2356) = CONST 
    0x2351: JUMPI v234e(0x2356), v234d

    Begin block 0x2352
    prev=[0x2344], succ=[]
    =================================
    0x2352: v2352(0x0) = CONST 
    0x2355: REVERT v2352(0x0), v2352(0x0)

    Begin block 0x2356
    prev=[0x2344], succ=[0x237a, 0x237e]
    =================================
    0x2357: v2357(0x1) = CONST 
    0x2359: v2359(0xa0) = CONST 
    0x235b: v235b(0x2) = CONST 
    0x235d: v235d(0x10000000000000000000000000000000000000000) = EXP v235b(0x2), v2359(0xa0)
    0x235e: v235e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v235d(0x10000000000000000000000000000000000000000), v2357(0x1)
    0x2360: v2360 = AND v22fbarg1, v235e(0xffffffffffffffffffffffffffffffffffffffff)
    0x2361: v2361(0x0) = CONST 
    0x2365: MSTORE v2361(0x0), v2360
    0x2366: v2366(0xf) = CONST 
    0x2369: v2369 = ADD v231e, v2366(0xf)
    0x236a: v236a(0x20) = CONST 
    0x236c: MSTORE v236a(0x20), v2369
    0x236d: v236d(0x40) = CONST 
    0x2370: v2370 = SHA3 v2361(0x0), v236d(0x40)
    0x2371: v2371 = SLOAD v2370
    0x2372: v2372(0xff) = CONST 
    0x2374: v2374 = AND v2372(0xff), v2371
    0x2375: v2375 = ISZERO v2374
    0x2376: v2376(0x237e) = CONST 
    0x2379: JUMPI v2376(0x237e), v2375

    Begin block 0x237a
    prev=[0x2356], succ=[]
    =================================
    0x237a: v237a(0x0) = CONST 
    0x237d: REVERT v237a(0x0), v237a(0x0)

    Begin block 0x237e
    prev=[0x2356], succ=[0x23b8, 0x240a]
    =================================
    0x2382: v2382(0x1) = CONST 
    0x2384: v2384(0xa0) = CONST 
    0x2386: v2386(0x2) = CONST 
    0x2388: v2388(0x10000000000000000000000000000000000000000) = EXP v2386(0x2), v2384(0xa0)
    0x2389: v2389(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2388(0x10000000000000000000000000000000000000000), v2382(0x1)
    0x238b: v238b = AND v22fbarg1, v2389(0xffffffffffffffffffffffffffffffffffffffff)
    0x238c: v238c(0x0) = CONST 
    0x2390: MSTORE v238c(0x0), v238b
    0x2391: v2391(0xf) = CONST 
    0x2394: v2394 = ADD v231e, v2391(0xf)
    0x2395: v2395(0x20) = CONST 
    0x2397: MSTORE v2395(0x20), v2394
    0x2398: v2398(0x40) = CONST 
    0x239b: v239b = SHA3 v238c(0x0), v2398(0x40)
    0x239d: v239d = SLOAD v239b
    0x239e: v239e(0xff) = CONST 
    0x23a0: v23a0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v239e(0xff)
    0x23a1: v23a1 = AND v23a0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v239d
    0x23a2: v23a2(0x1) = CONST 
    0x23a4: v23a4 = OR v23a2(0x1), v23a1
    0x23a6: SSTORE v239b, v23a4
    0x23a7: v23a7(0x7) = CONST 
    0x23aa: v23aa = ADD v231e, v23a7(0x7)
    0x23ab: v23ab = SLOAD v23aa
    0x23ac: v23ac(0x3) = CONST 
    0x23ae: v23ae = SUB v23ac(0x3), v23ab
    0x23b2: v23b2 = ISZERO v23ae
    0x23b3: v23b3 = ISZERO v23b2
    0x23b4: v23b4(0x240a) = CONST 
    0x23b7: JUMPI v23b4(0x240a), v23b3

    Begin block 0x23b8
    prev=[0x237e], succ=[0x243e]
    =================================
    0x23ba: v23ba(0x1) = CONST 
    0x23bc: v23bc(0xa0) = CONST 
    0x23be: v23be(0x2) = CONST 
    0x23c0: v23c0(0x10000000000000000000000000000000000000000) = EXP v23be(0x2), v23bc(0xa0)
    0x23c1: v23c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23c0(0x10000000000000000000000000000000000000000), v23ba(0x1)
    0x23c3: v23c3 = AND v22fbarg1, v23c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x23c4: v23c4(0x0) = CONST 
    0x23c8: MSTORE v23c4(0x0), v23c3
    0x23c9: v23c9(0xe) = CONST 
    0x23cc: v23cc = ADD v231e, v23c9(0xe)
    0x23cd: v23cd(0x20) = CONST 
    0x23d1: MSTORE v23cd(0x20), v23cc
    0x23d2: v23d2(0x40) = CONST 
    0x23d6: v23d6 = SHA3 v23c4(0x0), v23d2(0x40)
    0x23d7: v23d7(0x1) = CONST 
    0x23db: MSTORE v23c4(0x0), v23d7(0x1)
    0x23de: MSTORE v23cd(0x20), v23d6
    0x23e1: v23e1 = SHA3 v23c4(0x0), v23d2(0x40)
    0x23e2: v23e2 = SLOAD v23e1
    0x23e3: v23e3(0x2) = CONST 
    0x23e7: MSTORE v23c4(0x0), v23e3(0x2)
    0x23ea: v23ea = SHA3 v23c4(0x0), v23d2(0x40)
    0x23eb: v23eb = SLOAD v23ea
    0x23ee: MSTORE v23c4(0x0), v23d7(0x1)
    0x23ef: v23ef(0xc) = CONST 
    0x23f2: v23f2 = ADD v231e, v23ef(0xc)
    0x23f5: MSTORE v23cd(0x20), v23f2
    0x23f8: v23f8 = SHA3 v23c4(0x0), v23d2(0x40)
    0x23f9: v23f9 = SLOAD v23f8
    0x23fc: MSTORE v23c4(0x0), v23e3(0x2)
    0x2400: v2400 = SHA3 v23c4(0x0), v23d2(0x40)
    0x2401: v2401 = SLOAD v2400
    0x2403: v2403 = ADD v23eb, v23e2
    0x2405: v2405 = ADD v2401, v23f9
    0x2406: v2406(0x243e) = CONST 
    0x2409: JUMP v2406(0x243e)

    Begin block 0x243e
    prev=[0x23b8, 0x240a], succ=[0x2447, 0x244b]
    =================================
    0x243e_0x1: v243e_1 = PHI v2403, v2432
    0x243f: v243f(0x0) = CONST 
    0x2442: v2442 = GT v243e_1, v243f(0x0)
    0x2443: v2443(0x244b) = CONST 
    0x2446: JUMPI v2443(0x244b), v2442

    Begin block 0x2447
    prev=[0x243e], succ=[]
    =================================
    0x2447: v2447(0x0) = CONST 
    0x244a: REVERT v2447(0x0), v2447(0x0)

    Begin block 0x244b
    prev=[0x243e], succ=[0x2468, 0x246f]
    =================================
    0x244b_0x0: v244b_0 = PHI v2405, v243d
    0x244b_0x1: v244b_1 = PHI v2403, v2432
    0x244c: v244c(0xa) = CONST 
    0x244f: v244f = ADD v231e, v244c(0xa)
    0x2451: v2451 = SLOAD v244f
    0x2453: v2453 = ADD v244b_1, v2451
    0x2457: SSTORE v244f, v2453
    0x2458: v2458(0x2) = CONST 
    0x245a: v245a = SLOAD v2458(0x2)
    0x245c: v245c = MUL v244b_0, v245a
    0x245d: v245d(0x64) = CONST 
    0x2461: v2461 = MUL v2453, v245d(0x64)
    0x2462: v2462 = GT v2461, v245c
    0x2463: v2463 = ISZERO v2462
    0x2464: v2464(0x246f) = CONST 
    0x2467: JUMPI v2464(0x246f), v2463

    Begin block 0x2468
    prev=[0x244b], succ=[0x246f]
    =================================
    0x2468: v2468(0x3) = CONST 
    0x246a: v246a(0x6) = CONST 
    0x246d: v246d = ADD v231e, v246a(0x6)
    0x246e: SSTORE v246d, v2468(0x3)
    0x130e4: v130e4(0x246f) = CONST 
    0x13104: JUMP v130e4(0x246f)

    Begin block 0x246f
    prev=[0x244b, 0x2468], succ=[]
    =================================
    0x2470: v2470(0x7) = CONST 
    0x2473: v2473 = ADD v231e, v2470(0x7)
    0x2474: v2474 = SLOAD v2473
    0x2475: v2475(0x6) = CONST 
    0x2478: v2478 = ADD v231e, v2475(0x6)
    0x2479: v2479 = SLOAD v2478
    0x247a: v247a(0x40) = CONST 
    0x247d: v247d = MLOAD v247a(0x40)
    0x2480: MSTORE v247d, v22fbarg2
    0x2481: v2481(0x20) = CONST 
    0x2484: v2484 = ADD v247d, v2481(0x20)
    0x2488: MSTORE v2484, v2474
    0x248b: v248b = ADD v247a(0x40), v247d
    0x248f: MSTORE v248b, v2479
    0x2490: v2490(0x60) = CONST 
    0x2493: v2493 = ADD v247d, v2490(0x60)
    0x2496: MSTORE v2493, v22fbarg0
    0x2497: v2497 = MLOAD v247a(0x40)
    0x2498: v2498(0xdd7d48172250f28f2f2cfacf6a0a57c2000ba8a850bf0a04f32bd6786050c473) = CONST 
    0x24bc: v24bc = SUB v247d, v2497
    0x24bd: v24bd(0x80) = CONST 
    0x24bf: v24bf = ADD v24bd(0x80), v24bc
    0x24c1: LOG1 v2497, v24bf, v2498(0xdd7d48172250f28f2f2cfacf6a0a57c2000ba8a850bf0a04f32bd6786050c473)
    0x24c9: RETURNPRIVATE v22fbarg3

    Begin block 0x240a
    prev=[0x237e], succ=[0x243e]
    =================================
    0x240d: v240d(0x1) = CONST 
    0x240f: v240f(0xa0) = CONST 
    0x2411: v2411(0x2) = CONST 
    0x2413: v2413(0x10000000000000000000000000000000000000000) = EXP v2411(0x2), v240f(0xa0)
    0x2414: v2414(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2413(0x10000000000000000000000000000000000000000), v240d(0x1)
    0x2416: v2416 = AND v22fbarg1, v2414(0xffffffffffffffffffffffffffffffffffffffff)
    0x2417: v2417(0x0) = CONST 
    0x241b: MSTORE v2417(0x0), v2416
    0x241c: v241c(0xe) = CONST 
    0x241f: v241f = ADD v231e, v241c(0xe)
    0x2420: v2420(0x20) = CONST 
    0x2424: MSTORE v2420(0x20), v241f
    0x2425: v2425(0x40) = CONST 
    0x2429: v2429 = SHA3 v2417(0x0), v2425(0x40)
    0x242c: MSTORE v2417(0x0), v23ae
    0x242e: MSTORE v2420(0x20), v2429
    0x2431: v2431 = SHA3 v2417(0x0), v2425(0x40)
    0x2432: v2432 = SLOAD v2431
    0x2433: v2433(0xc) = CONST 
    0x2436: v2436 = ADD v231e, v2433(0xc)
    0x2439: MSTORE v2420(0x20), v2436
    0x243c: v243c = SHA3 v2417(0x0), v2425(0x40)
    0x243d: v243d = SLOAD v243c
    0x126e4: v126e4(0x243e) = CONST 
    0x12704: JUMP v126e4(0x243e)

}

function refund(uint256,bytes32)() public {
    Begin block 0x254
    prev=[], succ=[0x25c, 0x260]
    =================================
    0x255: v255 = CALLVALUE 
    0x257: v257 = ISZERO v255
    0x258: v258(0x260) = CONST 
    0x25b: JUMPI v258(0x260), v257

    Begin block 0x25c
    prev=[0x254], succ=[]
    =================================
    0x25c: v25c(0x0) = CONST 
    0x25f: REVERT v25c(0x0), v25c(0x0)

    Begin block 0x260
    prev=[0x254], succ=[0x981]
    =================================
    0x262: v262(0x26322) = CONST 
    0x265: v265(0x4) = CONST 
    0x267: v267 = CALLDATALOAD v265(0x4)
    0x268: v268(0x24) = CONST 
    0x26a: v26a = CALLDATALOAD v268(0x24)
    0x26b: v26b(0x981) = CONST 
    0x26e: JUMP v26b(0x981)

    Begin block 0x981
    prev=[0x260], succ=[0x997, 0x998]
    =================================
    0x982: v982(0x0) = CONST 
    0x985: v985(0x0) = CONST 
    0x988: v988(0x0) = CONST 
    0x98a: v98a(0x4) = CONST 
    0x98e: v98e = SLOAD v98a(0x4)
    0x990: v990 = LT v267, v98e
    0x991: v991 = ISZERO v990
    0x992: v992 = ISZERO v991
    0x993: v993(0x998) = CONST 
    0x996: JUMPI v993(0x998), v992

    Begin block 0x997
    prev=[0x981], succ=[]
    =================================
    0x997: THROW 

    Begin block 0x998
    prev=[0x981], succ=[0x9c9, 0xa06]
    =================================
    0x999: v999(0x0) = CONST 
    0x99d: MSTORE v999(0x0), v98a(0x4)
    0x99e: v99e(0x20) = CONST 
    0x9a2: v9a2 = SHA3 v999(0x0), v99e(0x20)
    0x9a3: v9a3 = CALLER 
    0x9a5: MSTORE v999(0x0), v9a3
    0x9a6: v9a6(0xe) = CONST 
    0x9a8: v9a8(0x10) = CONST 
    0x9ac: v9ac = MUL v267, v9a8(0x10)
    0x9ad: v9ad = ADD v9ac, v9a2
    0x9b1: v9b1 = ADD v9ad, v9a6(0xe)
    0x9b3: MSTORE v99e(0x20), v9b1
    0x9b4: v9b4(0x40) = CONST 
    0x9b8: v9b8 = SHA3 v999(0x0), v9b4(0x40)
    0x9b9: v9b9(0x1) = CONST 
    0x9bc: MSTORE v999(0x0), v9b9(0x1)
    0x9bf: MSTORE v99e(0x20), v9b8
    0x9c1: v9c1 = SHA3 v999(0x0), v9b4(0x40)
    0x9c2: v9c2 = SLOAD v9c1
    0x9c3: v9c3 = GT v9c2, v988(0x0)
    0x9c5: v9c5(0xa06) = CONST 
    0x9c8: JUMPI v9c5(0xa06), v9c3

    Begin block 0x9c9
    prev=[0x998], succ=[0x9d9, 0x9da]
    =================================
    0x9ca: v9ca(0x0) = CONST 
    0x9cc: v9cc(0x4) = CONST 
    0x9d0: v9d0 = SLOAD v9cc(0x4)
    0x9d2: v9d2 = LT v267, v9d0
    0x9d3: v9d3 = ISZERO v9d2
    0x9d4: v9d4 = ISZERO v9d3
    0x9d5: v9d5(0x9da) = CONST 
    0x9d8: JUMPI v9d5(0x9da), v9d4

    Begin block 0x9d9
    prev=[0x9c9], succ=[]
    =================================
    0x9d9: THROW 

    Begin block 0x9da
    prev=[0x9c9], succ=[0xa06]
    =================================
    0x9db: v9db(0x0) = CONST 
    0x9df: MSTORE v9db(0x0), v9cc(0x4)
    0x9e0: v9e0(0x20) = CONST 
    0x9e4: v9e4 = SHA3 v9db(0x0), v9e0(0x20)
    0x9e5: v9e5 = CALLER 
    0x9e7: MSTORE v9db(0x0), v9e5
    0x9e8: v9e8(0xe) = CONST 
    0x9ea: v9ea(0x10) = CONST 
    0x9ee: v9ee = MUL v267, v9ea(0x10)
    0x9ef: v9ef = ADD v9ee, v9e4
    0x9f3: v9f3 = ADD v9ef, v9e8(0xe)
    0x9f5: MSTORE v9e0(0x20), v9f3
    0x9f6: v9f6(0x40) = CONST 
    0x9fa: v9fa = SHA3 v9db(0x0), v9f6(0x40)
    0x9fb: v9fb(0x2) = CONST 
    0x9fe: MSTORE v9db(0x0), v9fb(0x2)
    0xa01: MSTORE v9e0(0x20), v9fa
    0xa03: va03 = SHA3 v9db(0x0), v9f6(0x40)
    0xa04: va04 = SLOAD va03
    0xa05: va05 = GT va04, v9ca(0x0)
    0x4ae4: v4ae4(0xa06) = CONST 
    0x4b04: JUMP v4ae4(0xa06)

    Begin block 0xa06
    prev=[0x998, 0x9da], succ=[0xa0c, 0xa49]
    =================================
    0xa06_0x0: va06_0 = PHI v9c3, va05
    0xa08: va08(0xa49) = CONST 
    0xa0b: JUMPI va08(0xa49), va06_0

    Begin block 0xa0c
    prev=[0xa06], succ=[0xa1c, 0xa1d]
    =================================
    0xa0d: va0d(0x0) = CONST 
    0xa0f: va0f(0x4) = CONST 
    0xa13: va13 = SLOAD va0f(0x4)
    0xa15: va15 = LT v267, va13
    0xa16: va16 = ISZERO va15
    0xa17: va17 = ISZERO va16
    0xa18: va18(0xa1d) = CONST 
    0xa1b: JUMPI va18(0xa1d), va17

    Begin block 0xa1c
    prev=[0xa0c], succ=[]
    =================================
    0xa1c: THROW 

    Begin block 0xa1d
    prev=[0xa0c], succ=[0xa49]
    =================================
    0xa1e: va1e(0x0) = CONST 
    0xa22: MSTORE va1e(0x0), va0f(0x4)
    0xa23: va23(0x20) = CONST 
    0xa27: va27 = SHA3 va1e(0x0), va23(0x20)
    0xa28: va28 = CALLER 
    0xa2a: MSTORE va1e(0x0), va28
    0xa2b: va2b(0xd) = CONST 
    0xa2d: va2d(0x10) = CONST 
    0xa31: va31 = MUL v267, va2d(0x10)
    0xa32: va32 = ADD va31, va27
    0xa36: va36 = ADD va32, va2b(0xd)
    0xa38: MSTORE va23(0x20), va36
    0xa39: va39(0x40) = CONST 
    0xa3d: va3d = SHA3 va1e(0x0), va39(0x40)
    0xa3e: va3e(0x1) = CONST 
    0xa41: MSTORE va1e(0x0), va3e(0x1)
    0xa44: MSTORE va23(0x20), va3d
    0xa46: va46 = SHA3 va1e(0x0), va39(0x40)
    0xa47: va47 = SLOAD va46
    0xa48: va48 = GT va47, va0d(0x0)
    0x54e4: v54e4(0xa49) = CONST 
    0x5504: JUMP v54e4(0xa49)

    Begin block 0xa49
    prev=[0xa06, 0xa1d], succ=[0xa4f, 0xa8c]
    =================================
    0xa49_0x0: va49_0 = PHI v9c3, va05, va48
    0xa4b: va4b(0xa8c) = CONST 
    0xa4e: JUMPI va4b(0xa8c), va49_0

    Begin block 0xa4f
    prev=[0xa49], succ=[0xa5f, 0xa60]
    =================================
    0xa50: va50(0x0) = CONST 
    0xa52: va52(0x4) = CONST 
    0xa56: va56 = SLOAD va52(0x4)
    0xa58: va58 = LT v267, va56
    0xa59: va59 = ISZERO va58
    0xa5a: va5a = ISZERO va59
    0xa5b: va5b(0xa60) = CONST 
    0xa5e: JUMPI va5b(0xa60), va5a

    Begin block 0xa5f
    prev=[0xa4f], succ=[]
    =================================
    0xa5f: THROW 

    Begin block 0xa60
    prev=[0xa4f], succ=[0xa8c]
    =================================
    0xa61: va61(0x0) = CONST 
    0xa65: MSTORE va61(0x0), va52(0x4)
    0xa66: va66(0x20) = CONST 
    0xa6a: va6a = SHA3 va61(0x0), va66(0x20)
    0xa6b: va6b = CALLER 
    0xa6d: MSTORE va61(0x0), va6b
    0xa6e: va6e(0xd) = CONST 
    0xa70: va70(0x10) = CONST 
    0xa74: va74 = MUL v267, va70(0x10)
    0xa75: va75 = ADD va74, va6a
    0xa79: va79 = ADD va75, va6e(0xd)
    0xa7b: MSTORE va66(0x20), va79
    0xa7c: va7c(0x40) = CONST 
    0xa80: va80 = SHA3 va61(0x0), va7c(0x40)
    0xa81: va81(0x2) = CONST 
    0xa84: MSTORE va61(0x0), va81(0x2)
    0xa87: MSTORE va66(0x20), va80
    0xa89: va89 = SHA3 va61(0x0), va7c(0x40)
    0xa8a: va8a = SLOAD va89
    0xa8b: va8b = GT va8a, va50(0x0)
    0x5ee4: v5ee4(0xa8c) = CONST 
    0x5f04: JUMP v5ee4(0xa8c)

    Begin block 0xa8c
    prev=[0xa49, 0xa60], succ=[0xa93, 0xa97]
    =================================
    0xa8c_0x0: va8c_0 = PHI v9c3, va05, va48, va8b
    0xa8d: va8d = ISZERO va8c_0
    0xa8e: va8e = ISZERO va8d
    0xa8f: va8f(0xa97) = CONST 
    0xa92: JUMPI va8f(0xa97), va8e

    Begin block 0xa93
    prev=[0xa8c], succ=[]
    =================================
    0xa93: va93(0x0) = CONST 
    0xa96: REVERT va93(0x0), va93(0x0)

    Begin block 0xa97
    prev=[0xa8c], succ=[0xaa4, 0xaa5]
    =================================
    0xa98: va98(0x4) = CONST 
    0xa9b: va9b = SLOAD va98(0x4)
    0xa9f: va9f = LT v267, va9b
    0xaa0: vaa0(0xaa5) = CONST 
    0xaa3: JUMPI vaa0(0xaa5), va9f

    Begin block 0xaa4
    prev=[0xa97], succ=[]
    =================================
    0xaa4: THROW 

    Begin block 0xaa5
    prev=[0xa97], succ=[0xac3, 0xacc]
    =================================
    0xaa7: vaa7(0x0) = CONST 
    0xaa9: MSTORE vaa7(0x0), va98(0x4)
    0xaaa: vaaa(0x20) = CONST 
    0xaac: vaac(0x0) = CONST 
    0xaae: vaae = SHA3 vaac(0x0), vaaa(0x20)
    0xab0: vab0(0x10) = CONST 
    0xab2: vab2 = MUL vab0(0x10), v267
    0xab3: vab3 = ADD vab2, vaae
    0xab7: vab7(0x6) = CONST 
    0xab9: vab9 = ADD vab7(0x6), vab3
    0xaba: vaba = SLOAD vab9
    0xabb: vabb(0x1) = CONST 
    0xabd: vabd = EQ vabb(0x1), vaba
    0xabf: vabf(0xacc) = CONST 
    0xac2: JUMPI vabf(0xacc), vabd

    Begin block 0xac3
    prev=[0xaa5], succ=[0xacc]
    =================================
    0xac5: vac5(0x7) = CONST 
    0xac7: vac7 = ADD vac5(0x7), vab3
    0xac8: vac8 = SLOAD vac7
    0xac9: vac9(0x3) = CONST 
    0xacb: vacb = EQ vac9(0x3), vac8
    0x68e4: v68e4(0xacc) = CONST 
    0x6904: JUMP v68e4(0xacc)

    Begin block 0xacc
    prev=[0xaa5, 0xac3], succ=[0xad3, 0xad7]
    =================================
    0xacc_0x0: vacc_0 = PHI vabd, vacb
    0xacd: vacd = ISZERO vacc_0
    0xace: vace = ISZERO vacd
    0xacf: vacf(0xad7) = CONST 
    0xad2: JUMPI vacf(0xad7), vace

    Begin block 0xad3
    prev=[0xacc], succ=[]
    =================================
    0xad3: vad3(0x0) = CONST 
    0xad6: REVERT vad3(0x0), vad3(0x0)

    Begin block 0xad7
    prev=[0xacc], succ=[0xae3, 0xae7]
    =================================
    0xad8: vad8(0x4) = CONST 
    0xadb: vadb = ADD vab3, vad8(0x4)
    0xadc: vadc = SLOAD vadb
    0xadd: vadd = TIMESTAMP 
    0xade: vade = GT vadd, vadc
    0xadf: vadf(0xae7) = CONST 
    0xae2: JUMPI vadf(0xae7), vade

    Begin block 0xae3
    prev=[0xad7], succ=[]
    =================================
    0xae3: vae3(0x0) = CONST 
    0xae6: REVERT vae3(0x0), vae3(0x0)

    Begin block 0xae7
    prev=[0xad7], succ=[0xb43, 0xb47]
    =================================
    0xae8: vae8 = CALLER 
    0xae9: vae9(0x0) = CONST 
    0xaed: MSTORE vae9(0x0), vae8
    0xaee: vaee(0xe) = CONST 
    0xaf1: vaf1 = ADD vab3, vaee(0xe)
    0xaf2: vaf2(0x20) = CONST 
    0xaf6: MSTORE vaf2(0x20), vaf1
    0xaf7: vaf7(0x40) = CONST 
    0xafb: vafb = SHA3 vae9(0x0), vaf7(0x40)
    0xafc: vafc(0x1) = CONST 
    0xb00: MSTORE vae9(0x0), vafc(0x1)
    0xb03: MSTORE vaf2(0x20), vafb
    0xb06: vb06 = SHA3 vae9(0x0), vaf7(0x40)
    0xb07: vb07 = SLOAD vb06
    0xb08: vb08(0x2) = CONST 
    0xb0c: MSTORE vae9(0x0), vb08(0x2)
    0xb0f: vb0f = SHA3 vae9(0x0), vaf7(0x40)
    0xb10: vb10 = SLOAD vb0f
    0xb13: MSTORE vae9(0x0), vae8
    0xb14: vb14(0xd) = CONST 
    0xb17: vb17 = ADD vab3, vb14(0xd)
    0xb19: MSTORE vaf2(0x20), vb17
    0xb1c: vb1c = SHA3 vae9(0x0), vaf7(0x40)
    0xb1f: MSTORE vae9(0x0), vafc(0x1)
    0xb23: MSTORE vaf2(0x20), vb1c
    0xb26: vb26 = SHA3 vae9(0x0), vaf7(0x40)
    0xb27: vb27 = SLOAD vb26
    0xb2a: MSTORE vae9(0x0), vb08(0x2)
    0xb2d: vb2d = SHA3 vae9(0x0), vaf7(0x40)
    0xb2e: vb2e = SLOAD vb2d
    0xb32: vb32 = ADD vb07, v982(0x0)
    0xb35: vb35 = ADD vb10, vb32
    0xb38: vb38 = ADD vb27, vb35
    0xb3b: vb3b = ADD vb2e, vb38
    0xb3e: vb3e = GT vb3b, vae9(0x0)
    0xb3f: vb3f(0xb47) = CONST 
    0xb42: JUMPI vb3f(0xb47), vb3e

    Begin block 0xb43
    prev=[0xae7], succ=[]
    =================================
    0xb43: vb43(0x0) = CONST 
    0xb46: REVERT vb43(0x0), vb43(0x0)

    Begin block 0xb47
    prev=[0xae7], succ=[0xbab, 0xbdd]
    =================================
    0xb48: vb48 = CALLER 
    0xb49: vb49(0x0) = CONST 
    0xb4d: MSTORE vb49(0x0), vb48
    0xb4e: vb4e(0xe) = CONST 
    0xb51: vb51 = ADD vab3, vb4e(0xe)
    0xb52: vb52(0x20) = CONST 
    0xb56: MSTORE vb52(0x20), vb51
    0xb57: vb57(0x40) = CONST 
    0xb5b: vb5b = SHA3 vb49(0x0), vb57(0x40)
    0xb5c: vb5c(0x1) = CONST 
    0xb60: MSTORE vb49(0x0), vb5c(0x1)
    0xb63: MSTORE vb52(0x20), vb5b
    0xb66: vb66 = SHA3 vb49(0x0), vb57(0x40)
    0xb69: SSTORE vb66, vb49(0x0)
    0xb6a: vb6a(0x2) = CONST 
    0xb6e: MSTORE vb49(0x0), vb6a(0x2)
    0xb71: vb71 = SHA3 vb49(0x0), vb57(0x40)
    0xb74: SSTORE vb71, vb49(0x0)
    0xb77: MSTORE vb49(0x0), vb48
    0xb78: vb78(0xd) = CONST 
    0xb7b: vb7b = ADD vab3, vb78(0xd)
    0xb7d: MSTORE vb52(0x20), vb7b
    0xb80: vb80 = SHA3 vb49(0x0), vb57(0x40)
    0xb83: MSTORE vb49(0x0), vb5c(0x1)
    0xb86: MSTORE vb52(0x20), vb80
    0xb89: vb89 = SHA3 vb49(0x0), vb57(0x40)
    0xb8c: SSTORE vb89, vb49(0x0)
    0xb8f: MSTORE vb49(0x0), vb6a(0x2)
    0xb92: vb92 = SHA3 vb49(0x0), vb57(0x40)
    0xb95: SSTORE vb92, vb49(0x0)
    0xb98: MSTORE vb49(0x0), vb48
    0xb99: vb99(0x7) = CONST 
    0xb9d: MSTORE vb52(0x20), vb99(0x7)
    0xb9f: vb9f = SHA3 vb49(0x0), vb57(0x40)
    0xba0: vba0 = ADD vb9f, vb6a(0x2)
    0xba1: vba1 = SLOAD vba0
    0xba2: vba2(0xff) = CONST 
    0xba4: vba4 = AND vba2(0xff), vba1
    0xba5: vba5 = ISZERO vba4
    0xba6: vba6 = ISZERO vba5
    0xba7: vba7(0xbdd) = CONST 
    0xbaa: JUMPI vba7(0xbdd), vba6

    Begin block 0xbab
    prev=[0xb47], succ=[0xbce, 0xbd7]
    =================================
    0xbab: vbab(0x40) = CONST 
    0xbad: vbad = MLOAD vbab(0x40)
    0xbae: vbae = CALLER 
    0xbb1: vbb1 = ISZERO vb3b
    0xbb2: vbb2(0x8fc) = CONST 
    0xbb5: vbb5 = MUL vbb2(0x8fc), vbb1
    0xbb9: vbb9(0x0) = CONST 
    0xbc1: vbc1 = CALL vbb5, vbae, vb3b, vbad, vbb9(0x0), vbad, vbb9(0x0)
    0xbc7: vbc7 = ISZERO vbc1
    0xbc9: vbc9 = ISZERO vbc7
    0xbca: vbca(0xbd7) = CONST 
    0xbcd: JUMPI vbca(0xbd7), vbc9

    Begin block 0xbce
    prev=[0xbab], succ=[]
    =================================
    0xbce: vbce = RETURNDATASIZE 
    0xbcf: vbcf(0x0) = CONST 
    0xbd2: RETURNDATACOPY vbcf(0x0), vbcf(0x0), vbce
    0xbd3: vbd3 = RETURNDATASIZE 
    0xbd4: vbd4(0x0) = CONST 
    0xbd6: REVERT vbd4(0x0), vbd3

    Begin block 0xbd7
    prev=[0xbab], succ=[0xc3c]
    =================================
    0xbd9: vbd9(0xc3c) = CONST 
    0xbdc: JUMP vbd9(0xc3c)

    Begin block 0xc3c
    prev=[0xbd7, 0xc3a], succ=[0x26322]
    =================================
    0xc3c_0x2: vc3c_2 = PHI vb3b, vbff
    0xc3d: vc3d(0x40) = CONST 
    0xc40: vc40 = MLOAD vc3d(0x40)
    0xc43: MSTORE vc40, v267
    0xc44: vc44(0x20) = CONST 
    0xc47: vc47 = ADD vc40, vc44(0x20)
    0xc4a: MSTORE vc47, v26a
    0xc4c: vc4c = MLOAD vc3d(0x40)
    0xc4d: vc4d(0x6fe9fe9590d9b235fcb84468bf92bf905ca3795c7c284fa06eec9b10776ea4b4) = CONST 
    0xc72: vc72 = SUB vc40, vc4c
    0xc75: vc75 = ADD vc3d(0x40), vc72
    0xc77: LOG1 vc4c, vc75, vc4d(0x6fe9fe9590d9b235fcb84468bf92bf905ca3795c7c284fa06eec9b10776ea4b4)
    0xc78: vc78(0x40) = CONST 
    0xc7b: vc7b = MLOAD vc78(0x40)
    0xc7e: MSTORE vc7b, vc3c_2
    0xc80: vc80 = MLOAD vc78(0x40)
    0xc81: vc81(0xe518c6999b8fc54688a71bb20779df78e259f03f0118b6e5c13099dd3dd4ebf4) = CONST 
    0xca5: vca5 = SUB vc7b, vc80
    0xca6: vca6(0x20) = CONST 
    0xca8: vca8 = ADD vca6(0x20), vca5
    0xcaa: LOG1 vc80, vca8, vc81(0xe518c6999b8fc54688a71bb20779df78e259f03f0118b6e5c13099dd3dd4ebf4)
    0xcb1: JUMP v262(0x26322)

    Begin block 0x26322
    prev=[0xc3c], succ=[]
    =================================
    0x26323: STOP 

    Begin block 0xbdd
    prev=[0xb47], succ=[0xc09, 0xc0d]
    =================================
    0xbde: vbde = CALLER 
    0xbdf: vbdf(0x0) = CONST 
    0xbe3: MSTORE vbdf(0x0), vbde
    0xbe4: vbe4(0x7) = CONST 
    0xbe6: vbe6(0x20) = CONST 
    0xbea: MSTORE vbe6(0x20), vbe4(0x7)
    0xbeb: vbeb(0x40) = CONST 
    0xbef: vbef = SHA3 vbdf(0x0), vbeb(0x40)
    0xbf2: MSTORE vbdf(0x0), v267
    0xbf3: vbf3(0x4) = CONST 
    0xbf5: vbf5 = ADD vbf3(0x4), vbef
    0xbf8: MSTORE vbe6(0x20), vbf5
    0xbfa: vbfa = SHA3 vbdf(0x0), vbeb(0x40)
    0xbfb: vbfb = SLOAD vbfa
    0xbff: vbff = SUB vb3b, vbfb
    0xc04: vc04 = GT vbff, vbdf(0x0)
    0xc05: vc05(0xc0d) = CONST 
    0xc08: JUMPI vc05(0xc0d), vc04

    Begin block 0xc09
    prev=[0xbdd], succ=[]
    =================================
    0xc09: vc09(0x0) = CONST 
    0xc0c: REVERT vc09(0x0), vc09(0x0)

    Begin block 0xc0d
    prev=[0xbdd], succ=[0xc31, 0xc3a]
    =================================
    0xc0e: vc0e(0x40) = CONST 
    0xc10: vc10 = MLOAD vc0e(0x40)
    0xc11: vc11 = CALLER 
    0xc14: vc14 = ISZERO vbff
    0xc15: vc15(0x8fc) = CONST 
    0xc18: vc18 = MUL vc15(0x8fc), vc14
    0xc1c: vc1c(0x0) = CONST 
    0xc24: vc24 = CALL vc18, vc11, vbff, vc10, vc1c(0x0), vc10, vc1c(0x0)
    0xc2a: vc2a = ISZERO vc24
    0xc2c: vc2c = ISZERO vc2a
    0xc2d: vc2d(0xc3a) = CONST 
    0xc30: JUMPI vc2d(0xc3a), vc2c

    Begin block 0xc31
    prev=[0xc0d], succ=[]
    =================================
    0xc31: vc31 = RETURNDATASIZE 
    0xc32: vc32(0x0) = CONST 
    0xc35: RETURNDATACOPY vc32(0x0), vc32(0x0), vc31
    0xc36: vc36 = RETURNDATASIZE 
    0xc37: vc37(0x0) = CONST 
    0xc39: REVERT vc37(0x0), vc36

    Begin block 0xc3a
    prev=[0xc0d], succ=[0xc3c]
    =================================
    0x72e4: v72e4(0xc3c) = CONST 
    0x7304: JUMP v72e4(0xc3c)

}

function NETWORK_FEE()() public {
    Begin block 0x26f
    prev=[], succ=[0x277, 0x27b]
    =================================
    0x270: v270 = CALLVALUE 
    0x272: v272 = ISZERO v270
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x26f], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x26f], succ=[0xcb2]
    =================================
    0x27d: v27d(0x26343) = CONST 
    0x280: v280(0xcb2) = CONST 
    0x283: JUMP v280(0xcb2)

    Begin block 0xcb2
    prev=[0x27b], succ=[0x26343]
    =================================
    0xcb3: vcb3(0x0) = CONST 
    0xcb5: vcb5 = SLOAD vcb3(0x0)
    0xcb7: JUMP v27d(0x26343)

    Begin block 0x26343
    prev=[0xcb2], succ=[]
    =================================
    0x26344: v26344(0x40) = CONST 
    0x26347: v26347 = MLOAD v26344(0x40)
    0x2634a: MSTORE v26347, vcb5
    0x2634b: v2634b = MLOAD v26344(0x40)
    0x2634f: v2634f = SUB v26347, v2634b
    0x26350: v26350(0x20) = CONST 
    0x26352: v26352 = ADD v26350(0x20), v2634f
    0x26354: RETURN v2634b, v26352

}

function shakeTestDrive(uint256,uint256,address,uint256,address,uint256,bytes32)() public {
    Begin block 0x284
    prev=[], succ=[0x26374]
    =================================
    0x285: v285(0x26374) = CONST 
    0x288: v288(0x4) = CONST 
    0x28a: v28a = CALLDATALOAD v288(0x4)
    0x28b: v28b(0x24) = CONST 
    0x28d: v28d = CALLDATALOAD v28b(0x24)
    0x28e: v28e(0x1) = CONST 
    0x290: v290(0xa0) = CONST 
    0x292: v292(0x2) = CONST 
    0x294: v294(0x10000000000000000000000000000000000000000) = EXP v292(0x2), v290(0xa0)
    0x295: v295(0xffffffffffffffffffffffffffffffffffffffff) = SUB v294(0x10000000000000000000000000000000000000000), v28e(0x1)
    0x296: v296(0x44) = CONST 
    0x298: v298 = CALLDATALOAD v296(0x44)
    0x29a: v29a = AND v295(0xffffffffffffffffffffffffffffffffffffffff), v298
    0x29c: v29c(0x64) = CONST 
    0x29e: v29e = CALLDATALOAD v29c(0x64)
    0x2a0: v2a0(0x84) = CONST 
    0x2a2: v2a2 = CALLDATALOAD v2a0(0x84)
    0x2a3: v2a3 = AND v2a2, v295(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a4: v2a4(0xa4) = CONST 
    0x2a6: v2a6 = CALLDATALOAD v2a4(0xa4)
    0x2a7: v2a7(0xc4) = CONST 
    0x2a9: v2a9 = CALLDATALOAD v2a7(0xc4)
    0x2aa: v2aa(0xcb8) = CONST 
    0x2ad: CALLPRIVATE v2aa(0xcb8), v2a9, v2a6, v2a3, v29e, v29a, v28d, v28a, v285(0x26374)

    Begin block 0x26374
    prev=[0x284], succ=[]
    =================================
    0x26375: STOP 

}

function createMarketForShurikenUser(address,uint256,bytes32,uint256,uint256,uint256,bytes32)() public {
    Begin block 0x2ae
    prev=[], succ=[0x2b6, 0x2ba]
    =================================
    0x2af: v2af = CALLVALUE 
    0x2b1: v2b1 = ISZERO v2af
    0x2b2: v2b2(0x2ba) = CONST 
    0x2b5: JUMPI v2b2(0x2ba), v2b1

    Begin block 0x2b6
    prev=[0x2ae], succ=[]
    =================================
    0x2b6: v2b6(0x0) = CONST 
    0x2b9: REVERT v2b6(0x0), v2b6(0x0)

    Begin block 0x2ba
    prev=[0x2ae], succ=[0x26395]
    =================================
    0x2bc: v2bc(0x26395) = CONST 
    0x2bf: v2bf(0x1) = CONST 
    0x2c1: v2c1(0xa0) = CONST 
    0x2c3: v2c3(0x2) = CONST 
    0x2c5: v2c5(0x10000000000000000000000000000000000000000) = EXP v2c3(0x2), v2c1(0xa0)
    0x2c6: v2c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c5(0x10000000000000000000000000000000000000000), v2bf(0x1)
    0x2c7: v2c7(0x4) = CONST 
    0x2c9: v2c9 = CALLDATALOAD v2c7(0x4)
    0x2ca: v2ca = AND v2c9, v2c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cb: v2cb(0x24) = CONST 
    0x2cd: v2cd = CALLDATALOAD v2cb(0x24)
    0x2ce: v2ce(0x44) = CONST 
    0x2d0: v2d0 = CALLDATALOAD v2ce(0x44)
    0x2d1: v2d1(0x64) = CONST 
    0x2d3: v2d3 = CALLDATALOAD v2d1(0x64)
    0x2d4: v2d4(0x84) = CONST 
    0x2d6: v2d6 = CALLDATALOAD v2d4(0x84)
    0x2d7: v2d7(0xa4) = CONST 
    0x2d9: v2d9 = CALLDATALOAD v2d7(0xa4)
    0x2da: v2da(0xc4) = CONST 
    0x2dc: v2dc = CALLDATALOAD v2da(0xc4)
    0x2dd: v2dd(0xd4b) = CONST 
    0x2e0: CALLPRIVATE v2dd(0xd4b), v2dc, v2d9, v2d6, v2d3, v2d0, v2cd, v2ca, v2bc(0x26395)

    Begin block 0x26395
    prev=[0x2ba], succ=[]
    =================================
    0x26396: STOP 

}

function disputeTestDrive(uint256,address,bytes32)() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e2
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e1], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e1], succ=[0x263b6]
    =================================
    0x2ef: v2ef(0x263b6) = CONST 
    0x2f2: v2f2(0x4) = CONST 
    0x2f4: v2f4 = CALLDATALOAD v2f2(0x4)
    0x2f5: v2f5(0x1) = CONST 
    0x2f7: v2f7(0xa0) = CONST 
    0x2f9: v2f9(0x2) = CONST 
    0x2fb: v2fb(0x10000000000000000000000000000000000000000) = EXP v2f9(0x2), v2f7(0xa0)
    0x2fc: v2fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fb(0x10000000000000000000000000000000000000000), v2f5(0x1)
    0x2fd: v2fd(0x24) = CONST 
    0x2ff: v2ff = CALLDATALOAD v2fd(0x24)
    0x300: v300 = AND v2ff, v2fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x301: v301(0x44) = CONST 
    0x303: v303 = CALLDATALOAD v301(0x44)
    0x304: v304(0xd71) = CONST 
    0x307: CALLPRIVATE v304(0xd71), v303, v300, v2f4, v2ef(0x263b6)

    Begin block 0x263b6
    prev=[0x2ed], succ=[]
    =================================
    0x263b7: STOP 

}

function uninit(uint256,uint256,uint256,uint256,bytes32)() public {
    Begin block 0x308
    prev=[], succ=[0x310, 0x314]
    =================================
    0x309: v309 = CALLVALUE 
    0x30b: v30b = ISZERO v309
    0x30c: v30c(0x314) = CONST 
    0x30f: JUMPI v30c(0x314), v30b

    Begin block 0x310
    prev=[0x308], succ=[]
    =================================
    0x310: v310(0x0) = CONST 
    0x313: REVERT v310(0x0), v310(0x0)

    Begin block 0x314
    prev=[0x308], succ=[0xde0]
    =================================
    0x316: v316(0x263d7) = CONST 
    0x319: v319(0x4) = CONST 
    0x31b: v31b = CALLDATALOAD v319(0x4)
    0x31c: v31c(0x24) = CONST 
    0x31e: v31e = CALLDATALOAD v31c(0x24)
    0x31f: v31f(0x44) = CONST 
    0x321: v321 = CALLDATALOAD v31f(0x44)
    0x322: v322(0x64) = CONST 
    0x324: v324 = CALLDATALOAD v322(0x64)
    0x325: v325(0x84) = CONST 
    0x327: v327 = CALLDATALOAD v325(0x84)
    0x328: v328(0xde0) = CONST 
    0x32b: JUMP v328(0xde0)

    Begin block 0xde0
    prev=[0x314], succ=[0xdf4, 0xdf5]
    =================================
    0xde1: vde1(0x0) = CONST 
    0xde5: vde5(0x0) = CONST 
    0xde7: vde7(0x4) = CONST 
    0xdeb: vdeb = SLOAD vde7(0x4)
    0xded: vded = LT v31b, vdeb
    0xdee: vdee = ISZERO vded
    0xdef: vdef = ISZERO vdee
    0xdf0: vdf0(0xdf5) = CONST 
    0xdf3: JUMPI vdf0(0xdf5), vdef

    Begin block 0xdf4
    prev=[0xde0], succ=[]
    =================================
    0xdf4: THROW 

    Begin block 0xdf5
    prev=[0xde0], succ=[0xe26, 0xe63]
    =================================
    0xdf6: vdf6(0x0) = CONST 
    0xdfa: MSTORE vdf6(0x0), vde7(0x4)
    0xdfb: vdfb(0x20) = CONST 
    0xdff: vdff = SHA3 vdf6(0x0), vdfb(0x20)
    0xe00: ve00 = CALLER 
    0xe02: MSTORE vdf6(0x0), ve00
    0xe03: ve03(0xe) = CONST 
    0xe05: ve05(0x10) = CONST 
    0xe09: ve09 = MUL v31b, ve05(0x10)
    0xe0a: ve0a = ADD ve09, vdff
    0xe0e: ve0e = ADD ve0a, ve03(0xe)
    0xe10: MSTORE vdfb(0x20), ve0e
    0xe11: ve11(0x40) = CONST 
    0xe15: ve15 = SHA3 vdf6(0x0), ve11(0x40)
    0xe16: ve16(0x1) = CONST 
    0xe19: MSTORE vdf6(0x0), ve16(0x1)
    0xe1c: MSTORE vdfb(0x20), ve15
    0xe1e: ve1e = SHA3 vdf6(0x0), ve11(0x40)
    0xe1f: ve1f = SLOAD ve1e
    0xe20: ve20 = GT ve1f, vde5(0x0)
    0xe22: ve22(0xe63) = CONST 
    0xe25: JUMPI ve22(0xe63), ve20

    Begin block 0xe26
    prev=[0xdf5], succ=[0xe36, 0xe37]
    =================================
    0xe27: ve27(0x0) = CONST 
    0xe29: ve29(0x4) = CONST 
    0xe2d: ve2d = SLOAD ve29(0x4)
    0xe2f: ve2f = LT v31b, ve2d
    0xe30: ve30 = ISZERO ve2f
    0xe31: ve31 = ISZERO ve30
    0xe32: ve32(0xe37) = CONST 
    0xe35: JUMPI ve32(0xe37), ve31

    Begin block 0xe36
    prev=[0xe26], succ=[]
    =================================
    0xe36: THROW 

    Begin block 0xe37
    prev=[0xe26], succ=[0xe63]
    =================================
    0xe38: ve38(0x0) = CONST 
    0xe3c: MSTORE ve38(0x0), ve29(0x4)
    0xe3d: ve3d(0x20) = CONST 
    0xe41: ve41 = SHA3 ve38(0x0), ve3d(0x20)
    0xe42: ve42 = CALLER 
    0xe44: MSTORE ve38(0x0), ve42
    0xe45: ve45(0xe) = CONST 
    0xe47: ve47(0x10) = CONST 
    0xe4b: ve4b = MUL v31b, ve47(0x10)
    0xe4c: ve4c = ADD ve4b, ve41
    0xe50: ve50 = ADD ve4c, ve45(0xe)
    0xe52: MSTORE ve3d(0x20), ve50
    0xe53: ve53(0x40) = CONST 
    0xe57: ve57 = SHA3 ve38(0x0), ve53(0x40)
    0xe58: ve58(0x2) = CONST 
    0xe5b: MSTORE ve38(0x0), ve58(0x2)
    0xe5e: MSTORE ve3d(0x20), ve57
    0xe60: ve60 = SHA3 ve38(0x0), ve53(0x40)
    0xe61: ve61 = SLOAD ve60
    0xe62: ve62 = GT ve61, ve27(0x0)
    0x86e4: v86e4(0xe63) = CONST 
    0x8704: JUMP v86e4(0xe63)

    Begin block 0xe63
    prev=[0xdf5, 0xe37], succ=[0xe69, 0xea6]
    =================================
    0xe63_0x0: ve63_0 = PHI ve20, ve62
    0xe65: ve65(0xea6) = CONST 
    0xe68: JUMPI ve65(0xea6), ve63_0

    Begin block 0xe69
    prev=[0xe63], succ=[0xe79, 0xe7a]
    =================================
    0xe6a: ve6a(0x0) = CONST 
    0xe6c: ve6c(0x4) = CONST 
    0xe70: ve70 = SLOAD ve6c(0x4)
    0xe72: ve72 = LT v31b, ve70
    0xe73: ve73 = ISZERO ve72
    0xe74: ve74 = ISZERO ve73
    0xe75: ve75(0xe7a) = CONST 
    0xe78: JUMPI ve75(0xe7a), ve74

    Begin block 0xe79
    prev=[0xe69], succ=[]
    =================================
    0xe79: THROW 

    Begin block 0xe7a
    prev=[0xe69], succ=[0xea6]
    =================================
    0xe7b: ve7b(0x0) = CONST 
    0xe7f: MSTORE ve7b(0x0), ve6c(0x4)
    0xe80: ve80(0x20) = CONST 
    0xe84: ve84 = SHA3 ve7b(0x0), ve80(0x20)
    0xe85: ve85 = CALLER 
    0xe87: MSTORE ve7b(0x0), ve85
    0xe88: ve88(0xd) = CONST 
    0xe8a: ve8a(0x10) = CONST 
    0xe8e: ve8e = MUL v31b, ve8a(0x10)
    0xe8f: ve8f = ADD ve8e, ve84
    0xe93: ve93 = ADD ve8f, ve88(0xd)
    0xe95: MSTORE ve80(0x20), ve93
    0xe96: ve96(0x40) = CONST 
    0xe9a: ve9a = SHA3 ve7b(0x0), ve96(0x40)
    0xe9b: ve9b(0x1) = CONST 
    0xe9e: MSTORE ve7b(0x0), ve9b(0x1)
    0xea1: MSTORE ve80(0x20), ve9a
    0xea3: vea3 = SHA3 ve7b(0x0), ve96(0x40)
    0xea4: vea4 = SLOAD vea3
    0xea5: vea5 = GT vea4, ve6a(0x0)
    0x90e4: v90e4(0xea6) = CONST 
    0x9104: JUMP v90e4(0xea6)

    Begin block 0xea6
    prev=[0xe63, 0xe7a], succ=[0xeac, 0xee9]
    =================================
    0xea6_0x0: vea6_0 = PHI ve20, ve62, vea5
    0xea8: vea8(0xee9) = CONST 
    0xeab: JUMPI vea8(0xee9), vea6_0

    Begin block 0xeac
    prev=[0xea6], succ=[0xebc, 0xebd]
    =================================
    0xead: vead(0x0) = CONST 
    0xeaf: veaf(0x4) = CONST 
    0xeb3: veb3 = SLOAD veaf(0x4)
    0xeb5: veb5 = LT v31b, veb3
    0xeb6: veb6 = ISZERO veb5
    0xeb7: veb7 = ISZERO veb6
    0xeb8: veb8(0xebd) = CONST 
    0xebb: JUMPI veb8(0xebd), veb7

    Begin block 0xebc
    prev=[0xeac], succ=[]
    =================================
    0xebc: THROW 

    Begin block 0xebd
    prev=[0xeac], succ=[0xee9]
    =================================
    0xebe: vebe(0x0) = CONST 
    0xec2: MSTORE vebe(0x0), veaf(0x4)
    0xec3: vec3(0x20) = CONST 
    0xec7: vec7 = SHA3 vebe(0x0), vec3(0x20)
    0xec8: vec8 = CALLER 
    0xeca: MSTORE vebe(0x0), vec8
    0xecb: vecb(0xd) = CONST 
    0xecd: vecd(0x10) = CONST 
    0xed1: ved1 = MUL v31b, vecd(0x10)
    0xed2: ved2 = ADD ved1, vec7
    0xed6: ved6 = ADD ved2, vecb(0xd)
    0xed8: MSTORE vec3(0x20), ved6
    0xed9: ved9(0x40) = CONST 
    0xedd: vedd = SHA3 vebe(0x0), ved9(0x40)
    0xede: vede(0x2) = CONST 
    0xee1: MSTORE vebe(0x0), vede(0x2)
    0xee4: MSTORE vec3(0x20), vedd
    0xee6: vee6 = SHA3 vebe(0x0), ved9(0x40)
    0xee7: vee7 = SLOAD vee6
    0xee8: vee8 = GT vee7, vead(0x0)
    0x9ae4: v9ae4(0xee9) = CONST 
    0x9b04: JUMP v9ae4(0xee9)

    Begin block 0xee9
    prev=[0xea6, 0xebd], succ=[0xef0, 0xef4]
    =================================
    0xee9_0x0: vee9_0 = PHI ve20, ve62, vea5, vee8
    0xeea: veea = ISZERO vee9_0
    0xeeb: veeb = ISZERO veea
    0xeec: veec(0xef4) = CONST 
    0xeef: JUMPI veec(0xef4), veeb

    Begin block 0xef0
    prev=[0xee9], succ=[]
    =================================
    0xef0: vef0(0x0) = CONST 
    0xef3: REVERT vef0(0x0), vef0(0x0)

    Begin block 0xef4
    prev=[0xee9], succ=[0xf01, 0xf02]
    =================================
    0xef5: vef5(0x4) = CONST 
    0xef8: vef8 = SLOAD vef5(0x4)
    0xefc: vefc = LT v31b, vef8
    0xefd: vefd(0xf02) = CONST 
    0xf00: JUMPI vefd(0xf02), vefc

    Begin block 0xf01
    prev=[0xef4], succ=[]
    =================================
    0xf01: THROW 

    Begin block 0xf02
    prev=[0xef4], succ=[0xf2d, 0xf43]
    =================================
    0xf03: vf03(0x0) = CONST 
    0xf07: MSTORE vf03(0x0), vef5(0x4)
    0xf08: vf08(0x20) = CONST 
    0xf0c: vf0c = SHA3 vf03(0x0), vf08(0x20)
    0xf0d: vf0d = CALLER 
    0xf0f: MSTORE vf03(0x0), vf0d
    0xf10: vf10(0x7) = CONST 
    0xf14: MSTORE vf08(0x20), vf10(0x7)
    0xf15: vf15(0x40) = CONST 
    0xf19: vf19 = SHA3 vf03(0x0), vf15(0x40)
    0xf1a: vf1a = SLOAD vf19
    0xf1b: vf1b(0x10) = CONST 
    0xf1f: vf1f = MUL v31b, vf1b(0x10)
    0xf22: vf22 = ADD vf0c, vf1f
    0xf26: vf26 = EQ v31b, vf1a
    0xf28: vf28 = ISZERO vf26
    0xf29: vf29(0xf43) = CONST 
    0xf2c: JUMPI vf29(0xf43), vf28

    Begin block 0xf2d
    prev=[0xf02], succ=[0xf43]
    =================================
    0xf2e: vf2e = CALLER 
    0xf2f: vf2f(0x0) = CONST 
    0xf33: MSTORE vf2f(0x0), vf2e
    0xf34: vf34(0x7) = CONST 
    0xf36: vf36(0x20) = CONST 
    0xf38: MSTORE vf36(0x20), vf34(0x7)
    0xf39: vf39(0x40) = CONST 
    0xf3c: vf3c = SHA3 vf2f(0x0), vf39(0x40)
    0xf3d: vf3d(0x1) = CONST 
    0xf3f: vf3f = ADD vf3d(0x1), vf3c
    0xf40: vf40 = SLOAD vf3f
    0xf42: vf42 = EQ v31e, vf40
    0xa4e4: va4e4(0xf43) = CONST 
    0xa504: JUMP va4e4(0xf43)

    Begin block 0xf43
    prev=[0xf02, 0xf2d], succ=[0xf49, 0xf69]
    =================================
    0xf43_0x0: vf43_0 = PHI vf26, vf42
    0xf44: vf44 = ISZERO vf43_0
    0xf45: vf45(0xf69) = CONST 
    0xf48: JUMPI vf45(0xf69), vf44

    Begin block 0xf49
    prev=[0xf43], succ=[0xf69]
    =================================
    0xf49: vf49 = CALLER 
    0xf4a: vf4a(0x0) = CONST 
    0xf4e: MSTORE vf4a(0x0), vf49
    0xf4f: vf4f(0x7) = CONST 
    0xf51: vf51(0x20) = CONST 
    0xf55: MSTORE vf51(0x20), vf4f(0x7)
    0xf56: vf56(0x40) = CONST 
    0xf5a: vf5a = SHA3 vf4a(0x0), vf56(0x40)
    0xf5d: MSTORE vf4a(0x0), v324
    0xf5e: vf5e(0x3) = CONST 
    0xf60: vf60 = ADD vf5e(0x3), vf5a
    0xf63: MSTORE vf51(0x20), vf60
    0xf65: vf65 = SHA3 vf4a(0x0), vf56(0x40)
    0xf66: vf66 = SLOAD vf65
    0xaee4: vaee4(0xf69) = CONST 
    0xaf04: JUMP vaee4(0xf69)

    Begin block 0xf69
    prev=[0xf43, 0xf49], succ=[0xf91, 0xf95]
    =================================
    0xf69_0x1: vf69_1 = PHI vde1(0x0), vf66
    0xf6a: vf6a = CALLER 
    0xf6b: vf6b(0x0) = CONST 
    0xf6f: MSTORE vf6b(0x0), vf6a
    0xf70: vf70(0xd) = CONST 
    0xf73: vf73 = ADD vf22, vf70(0xd)
    0xf74: vf74(0x20) = CONST 
    0xf78: MSTORE vf74(0x20), vf73
    0xf79: vf79(0x40) = CONST 
    0xf7d: vf7d = SHA3 vf6b(0x0), vf79(0x40)
    0xf80: MSTORE vf6b(0x0), v31e
    0xf83: MSTORE vf74(0x20), vf7d
    0xf85: vf85 = SHA3 vf6b(0x0), vf79(0x40)
    0xf86: vf86 = SLOAD vf85
    0xf89: vf89 = SUB vf86, vf69_1
    0xf8b: vf8b = GT v321, vf89
    0xf8c: vf8c = ISZERO vf8b
    0xf8d: vf8d(0xf95) = CONST 
    0xf90: JUMPI vf8d(0xf95), vf8c

    Begin block 0xf91
    prev=[0xf69], succ=[]
    =================================
    0xf91: vf91(0x0) = CONST 
    0xf94: REVERT vf91(0x0), vf91(0x0)

    Begin block 0xf95
    prev=[0xf69], succ=[0xfc8, 0xfcc]
    =================================
    0xf95_0x1: vf95_1 = PHI vde1(0x0), vf66
    0xf96: vf96 = CALLER 
    0xf97: vf97(0x0) = CONST 
    0xf9b: MSTORE vf97(0x0), vf96
    0xf9c: vf9c(0xd) = CONST 
    0xf9f: vf9f = ADD vf22, vf9c(0xd)
    0xfa0: vfa0(0x20) = CONST 
    0xfa4: MSTORE vfa0(0x20), vf9f
    0xfa5: vfa5(0x40) = CONST 
    0xfa9: vfa9 = SHA3 vf97(0x0), vfa5(0x40)
    0xfac: MSTORE vf97(0x0), v31e
    0xfae: MSTORE vfa0(0x20), vfa9
    0xfb1: vfb1 = SHA3 vf97(0x0), vfa5(0x40)
    0xfb4: MSTORE vf97(0x0), v324
    0xfb5: vfb5(0x2) = CONST 
    0xfb7: vfb7 = ADD vfb5(0x2), vfb1
    0xfba: MSTORE vfa0(0x20), vfb7
    0xfbc: vfbc = SHA3 vf97(0x0), vfa5(0x40)
    0xfbd: vfbd = SLOAD vfbc
    0xfc0: vfc0 = SUB vfbd, vf95_1
    0xfc2: vfc2 = GT v321, vfc0
    0xfc3: vfc3 = ISZERO vfc2
    0xfc4: vfc4(0xfcc) = CONST 
    0xfc7: JUMPI vfc4(0xfcc), vfc3

    Begin block 0xfc8
    prev=[0xf95], succ=[]
    =================================
    0xfc8: vfc8(0x0) = CONST 
    0xfcb: REVERT vfc8(0x0), vfc8(0x0)

    Begin block 0xfcc
    prev=[0xf95], succ=[0x102c, 0x1035]
    =================================
    0xfcd: vfcd = CALLER 
    0xfce: vfce(0x0) = CONST 
    0xfd2: MSTORE vfce(0x0), vfcd
    0xfd3: vfd3(0xd) = CONST 
    0xfd6: vfd6 = ADD vf22, vfd3(0xd)
    0xfd7: vfd7(0x20) = CONST 
    0xfdb: MSTORE vfd7(0x20), vfd6
    0xfdc: vfdc(0x40) = CONST 
    0xfe0: vfe0 = SHA3 vfce(0x0), vfdc(0x40)
    0xfe3: MSTORE vfce(0x0), v31e
    0xfe5: MSTORE vfd7(0x20), vfe0
    0xfe8: vfe8 = SHA3 vfce(0x0), vfdc(0x40)
    0xfea: vfea = SLOAD vfe8
    0xfed: vfed = SUB vfea, v321
    0xfef: SSTORE vfe8, vfed
    0xff2: MSTORE vfce(0x0), v324
    0xff3: vff3(0x2) = CONST 
    0xff5: vff5 = ADD vff3(0x2), vfe8
    0xff8: MSTORE vfd7(0x20), vff5
    0xffb: vffb = SHA3 vfce(0x0), vfdc(0x40)
    0xffd: vffd = SLOAD vffb
    0x1000: v1000 = SUB vffd, v321
    0x1002: SSTORE vffb, v1000
    0x1003: v1003(0x9) = CONST 
    0x1006: v1006 = ADD vf22, v1003(0x9)
    0x1008: v1008 = SLOAD v1006
    0x100b: v100b = SUB v1008, v321
    0x100d: SSTORE v1006, v100b
    0x100e: v100e = MLOAD vfdc(0x40)
    0x1010: v1010 = ISZERO v321
    0x1011: v1011(0x8fc) = CONST 
    0x1014: v1014 = MUL v1011(0x8fc), v1010
    0x101f: v101f = CALL v1014, vfcd, v321, v100e, vfce(0x0), v100e, vfce(0x0)
    0x1025: v1025 = ISZERO v101f
    0x1027: v1027 = ISZERO v1025
    0x1028: v1028(0x1035) = CONST 
    0x102b: JUMPI v1028(0x1035), v1027

    Begin block 0x102c
    prev=[0xfcc], succ=[]
    =================================
    0x102c: v102c = RETURNDATASIZE 
    0x102d: v102d(0x0) = CONST 
    0x1030: RETURNDATACOPY v102d(0x0), v102d(0x0), v102c
    0x1031: v1031 = RETURNDATASIZE 
    0x1032: v1032(0x0) = CONST 
    0x1034: REVERT v1032(0x0), v1031

    Begin block 0x1035
    prev=[0xfcc], succ=[0x263d7]
    =================================
    0x1037: v1037(0x40) = CONST 
    0x103a: v103a = MLOAD v1037(0x40)
    0x103d: MSTORE v103a, v31b
    0x103e: v103e(0x20) = CONST 
    0x1041: v1041 = ADD v103a, v103e(0x20)
    0x1044: MSTORE v1041, v327
    0x1046: v1046 = MLOAD v1037(0x40)
    0x1047: v1047(0xab0e14e0a016fa8a0d17ecf0051bf0b27117e332369e6660521a8969574c272d) = CONST 
    0x106c: v106c = SUB v103a, v1046
    0x106f: v106f = ADD v1037(0x40), v106c
    0x1071: LOG1 v1046, v106f, v1047(0xab0e14e0a016fa8a0d17ecf0051bf0b27117e332369e6660521a8969574c272d)
    0x1072: v1072 = CALLER 
    0x1073: v1073(0x0) = CONST 
    0x1077: MSTORE v1073(0x0), v1072
    0x1078: v1078(0xd) = CONST 
    0x107b: v107b = ADD vf22, v1078(0xd)
    0x107c: v107c(0x20) = CONST 
    0x1080: MSTORE v107c(0x20), v107b
    0x1081: v1081(0x40) = CONST 
    0x1085: v1085 = SHA3 v1073(0x0), v1081(0x40)
    0x1088: MSTORE v1073(0x0), v31e
    0x108a: MSTORE v107c(0x20), v1085
    0x108e: v108e = SHA3 v1073(0x0), v1081(0x40)
    0x108f: v108f = SLOAD v108e
    0x1091: v1091 = MLOAD v1081(0x40)
    0x1094: MSTORE v1091, v108f
    0x1096: v1096 = MLOAD v1081(0x40)
    0x1097: v1097(0x30f13748a6589be9202bec03bb7695d7130248949254c600de71e04ad970633c) = CONST 
    0x10bb: v10bb = SUB v1091, v1096
    0x10be: v10be = ADD v107c(0x20), v10bb
    0x10c0: LOG1 v1096, v10be, v1097(0x30f13748a6589be9202bec03bb7695d7130248949254c600de71e04ad970633c)
    0x10c9: JUMP v316(0x263d7)

    Begin block 0x263d7
    prev=[0x1035], succ=[]
    =================================
    0x263d8: STOP 

}

function resolve(uint256,uint256,bytes32)() public {
    Begin block 0x32c
    prev=[], succ=[0x334, 0x338]
    =================================
    0x32d: v32d = CALLVALUE 
    0x32f: v32f = ISZERO v32d
    0x330: v330(0x338) = CONST 
    0x333: JUMPI v330(0x338), v32f

    Begin block 0x334
    prev=[0x32c], succ=[]
    =================================
    0x334: v334(0x0) = CONST 
    0x337: REVERT v334(0x0), v334(0x0)

    Begin block 0x338
    prev=[0x32c], succ=[0x10ca]
    =================================
    0x33a: v33a(0x263f8) = CONST 
    0x33d: v33d(0x4) = CONST 
    0x33f: v33f = CALLDATALOAD v33d(0x4)
    0x340: v340(0x24) = CONST 
    0x342: v342 = CALLDATALOAD v340(0x24)
    0x343: v343(0x44) = CONST 
    0x345: v345 = CALLDATALOAD v343(0x44)
    0x346: v346(0x10ca) = CONST 
    0x349: JUMP v346(0x10ca)

    Begin block 0x10ca
    prev=[0x338], succ=[0x10e0, 0x10e4]
    =================================
    0x10cb: v10cb(0x5) = CONST 
    0x10cd: v10cd = SLOAD v10cb(0x5)
    0x10ce: v10ce(0x0) = CONST 
    0x10d1: v10d1(0x1) = CONST 
    0x10d3: v10d3(0xa0) = CONST 
    0x10d5: v10d5(0x2) = CONST 
    0x10d7: v10d7(0x10000000000000000000000000000000000000000) = EXP v10d5(0x2), v10d3(0xa0)
    0x10d8: v10d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10d7(0x10000000000000000000000000000000000000000), v10d1(0x1)
    0x10d9: v10d9 = AND v10d8(0xffffffffffffffffffffffffffffffffffffffff), v10cd
    0x10da: v10da = CALLER 
    0x10db: v10db = EQ v10da, v10d9
    0x10dc: v10dc(0x10e4) = CONST 
    0x10df: JUMPI v10dc(0x10e4), v10db

    Begin block 0x10e0
    prev=[0x10ca], succ=[]
    =================================
    0x10e0: v10e0(0x0) = CONST 
    0x10e3: REVERT v10e0(0x0), v10e0(0x0)

    Begin block 0x10e4
    prev=[0x10ca], succ=[0x10f1, 0x10f2]
    =================================
    0x10e5: v10e5(0x4) = CONST 
    0x10e8: v10e8 = SLOAD v10e5(0x4)
    0x10ec: v10ec = LT v33f, v10e8
    0x10ed: v10ed(0x10f2) = CONST 
    0x10f0: JUMPI v10ed(0x10f2), v10ec

    Begin block 0x10f1
    prev=[0x10e4], succ=[]
    =================================
    0x10f1: THROW 

    Begin block 0x10f2
    prev=[0x10e4], succ=[0x1111, 0x1115]
    =================================
    0x10f4: v10f4(0x0) = CONST 
    0x10f6: MSTORE v10f4(0x0), v10e5(0x4)
    0x10f7: v10f7(0x20) = CONST 
    0x10f9: v10f9(0x0) = CONST 
    0x10fb: v10fb = SHA3 v10f9(0x0), v10f7(0x20)
    0x10fd: v10fd(0x10) = CONST 
    0x10ff: v10ff = MUL v10fd(0x10), v33f
    0x1100: v1100 = ADD v10ff, v10fb
    0x1104: v1104(0x6) = CONST 
    0x1106: v1106 = ADD v1104(0x6), v1100
    0x1107: v1107 = SLOAD v1106
    0x1108: v1108(0x3) = CONST 
    0x110a: v110a = EQ v1108(0x3), v1107
    0x110b: v110b = ISZERO v110a
    0x110c: v110c = ISZERO v110b
    0x110d: v110d(0x1115) = CONST 
    0x1110: JUMPI v110d(0x1115), v110c

    Begin block 0x1111
    prev=[0x10f2], succ=[]
    =================================
    0x1111: v1111(0x0) = CONST 
    0x1114: REVERT v1111(0x0), v1111(0x0)

    Begin block 0x1115
    prev=[0x10f2], succ=[0x111f, 0x1124]
    =================================
    0x1117: v1117(0x1) = CONST 
    0x1119: v1119 = EQ v1117(0x1), v342
    0x111b: v111b(0x1124) = CONST 
    0x111e: JUMPI v111b(0x1124), v1119

    Begin block 0x111f
    prev=[0x1115], succ=[0x1124]
    =================================
    0x1121: v1121(0x2) = CONST 
    0x1123: v1123 = EQ v1121(0x2), v342
    0xb8e4: vb8e4(0x1124) = CONST 
    0xb904: JUMP vb8e4(0x1124)

    Begin block 0x1124
    prev=[0x1115, 0x111f], succ=[0x112a, 0x112f]
    =================================
    0x1124_0x0: v1124_0 = PHI v1119, v1123
    0x1126: v1126(0x112f) = CONST 
    0x1129: JUMPI v1126(0x112f), v1124_0

    Begin block 0x112a
    prev=[0x1124], succ=[0x112f]
    =================================
    0x112c: v112c(0x3) = CONST 
    0x112e: v112e = EQ v112c(0x3), v342
    0xc2e4: vc2e4(0x112f) = CONST 
    0xc304: JUMP vc2e4(0x112f)

    Begin block 0x112f
    prev=[0x1124, 0x112a], succ=[0x1136, 0x113a]
    =================================
    0x112f_0x0: v112f_0 = PHI v1119, v1123, v112e
    0x1130: v1130 = ISZERO v112f_0
    0x1131: v1131 = ISZERO v1130
    0x1132: v1132(0x113a) = CONST 
    0x1135: JUMPI v1132(0x113a), v1131

    Begin block 0x1136
    prev=[0x112f], succ=[]
    =================================
    0x1136: v1136(0x0) = CONST 
    0x1139: REVERT v1136(0x0), v1136(0x0)

    Begin block 0x113a
    prev=[0x112f], succ=[0x263f8]
    =================================
    0x113b: v113b(0xb) = CONST 
    0x113e: v113e = ADD v1100, v113b(0xb)
    0x1140: v1140 = SLOAD v113e
    0x1141: v1141(0xff) = CONST 
    0x1143: v1143(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1141(0xff)
    0x1144: v1144 = AND v1143(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1140
    0x1145: v1145(0x1) = CONST 
    0x1147: v1147 = OR v1145(0x1), v1144
    0x1149: SSTORE v113e, v1147
    0x114a: v114a(0x7) = CONST 
    0x114d: v114d = ADD v1100, v114a(0x7)
    0x1150: SSTORE v114d, v342
    0x1151: v1151(0x2) = CONST 
    0x1153: v1153(0x6) = CONST 
    0x1156: v1156 = ADD v1100, v1153(0x6)
    0x1157: SSTORE v1156, v1151(0x2)
    0x1158: v1158(0x40) = CONST 
    0x115b: v115b = MLOAD v1158(0x40)
    0x115e: MSTORE v115b, v33f
    0x115f: v115f(0x20) = CONST 
    0x1162: v1162 = ADD v115b, v115f(0x20)
    0x1165: MSTORE v1162, v345
    0x1167: v1167 = MLOAD v1158(0x40)
    0x1168: v1168(0x43db73c3d115ee5896bed665630bc1f24065e21274b5dbc4acc4a84bb682d58a) = CONST 
    0x118d: v118d = SUB v115b, v1167
    0x1190: v1190 = ADD v1158(0x40), v118d
    0x1192: LOG1 v1167, v1190, v1168(0x43db73c3d115ee5896bed665630bc1f24065e21274b5dbc4acc4a84bb682d58a)
    0x1197: JUMP v33a(0x263f8)

    Begin block 0x263f8
    prev=[0x113a], succ=[]
    =================================
    0x263f9: STOP 

}

function markets(uint256)() public {
    Begin block 0x34a
    prev=[], succ=[0x352, 0x356]
    =================================
    0x34b: v34b = CALLVALUE 
    0x34d: v34d = ISZERO v34b
    0x34e: v34e(0x356) = CONST 
    0x351: JUMPI v34e(0x356), v34d

    Begin block 0x352
    prev=[0x34a], succ=[]
    =================================
    0x352: v352(0x0) = CONST 
    0x355: REVERT v352(0x0), v352(0x0)

    Begin block 0x356
    prev=[0x34a], succ=[0x1198]
    =================================
    0x358: v358(0x362) = CONST 
    0x35b: v35b(0x4) = CONST 
    0x35d: v35d = CALLDATALOAD v35b(0x4)
    0x35e: v35e(0x1198) = CONST 
    0x361: JUMP v35e(0x1198)

    Begin block 0x1198
    prev=[0x356], succ=[0x11a5, 0x11a6]
    =================================
    0x1199: v1199(0x4) = CONST 
    0x119c: v119c = SLOAD v1199(0x4)
    0x11a0: v11a0 = LT v35d, v119c
    0x11a1: v11a1(0x11a6) = CONST 
    0x11a4: JUMPI v11a1(0x11a6), v11a0

    Begin block 0x11a5
    prev=[0x1198], succ=[]
    =================================
    0x11a5: THROW 

    Begin block 0x11a6
    prev=[0x1198], succ=[0x362]
    =================================
    0x11a7: v11a7(0x0) = CONST 
    0x11ab: MSTORE v11a7(0x0), v1199(0x4)
    0x11ac: v11ac(0x20) = CONST 
    0x11b0: v11b0 = SHA3 v11a7(0x0), v11ac(0x20)
    0x11b1: v11b1(0x10) = CONST 
    0x11b5: v11b5 = MUL v35d, v11b1(0x10)
    0x11b6: v11b6 = ADD v11b5, v11b0
    0x11b8: v11b8 = SLOAD v11b6
    0x11b9: v11b9(0x1) = CONST 
    0x11bc: v11bc = ADD v11b6, v11b9(0x1)
    0x11bd: v11bd = SLOAD v11bc
    0x11be: v11be(0x2) = CONST 
    0x11c1: v11c1 = ADD v11b6, v11be(0x2)
    0x11c2: v11c2 = SLOAD v11c1
    0x11c3: v11c3(0x3) = CONST 
    0x11c6: v11c6 = ADD v11b6, v11c3(0x3)
    0x11c7: v11c7 = SLOAD v11c6
    0x11c8: v11c8(0x4) = CONST 
    0x11cb: v11cb = ADD v11b6, v11c8(0x4)
    0x11cc: v11cc = SLOAD v11cb
    0x11cd: v11cd(0x5) = CONST 
    0x11d0: v11d0 = ADD v11b6, v11cd(0x5)
    0x11d1: v11d1 = SLOAD v11d0
    0x11d2: v11d2(0x6) = CONST 
    0x11d5: v11d5 = ADD v11b6, v11d2(0x6)
    0x11d6: v11d6 = SLOAD v11d5
    0x11d7: v11d7(0x7) = CONST 
    0x11da: v11da = ADD v11b6, v11d7(0x7)
    0x11db: v11db = SLOAD v11da
    0x11dc: v11dc(0x8) = CONST 
    0x11df: v11df = ADD v11b6, v11dc(0x8)
    0x11e0: v11e0 = SLOAD v11df
    0x11e1: v11e1(0x9) = CONST 
    0x11e4: v11e4 = ADD v11b6, v11e1(0x9)
    0x11e5: v11e5 = SLOAD v11e4
    0x11e6: v11e6(0xa) = CONST 
    0x11e9: v11e9 = ADD v11b6, v11e6(0xa)
    0x11ea: v11ea = SLOAD v11e9
    0x11eb: v11eb(0xb) = CONST 
    0x11ef: v11ef = ADD v11b6, v11eb(0xb)
    0x11f0: v11f0 = SLOAD v11ef
    0x11f1: v11f1(0x1) = CONST 
    0x11f3: v11f3(0xa0) = CONST 
    0x11f5: v11f5(0x2) = CONST 
    0x11f7: v11f7(0x10000000000000000000000000000000000000000) = EXP v11f5(0x2), v11f3(0xa0)
    0x11f8: v11f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11f7(0x10000000000000000000000000000000000000000), v11f1(0x1)
    0x11fb: v11fb = AND v11b8, v11f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x120e: v120e(0xff) = CONST 
    0x1210: v1210 = AND v120e(0xff), v11f0
    0x1212: JUMP v358(0x362)

    Begin block 0x362
    prev=[0x11a6], succ=[]
    =================================
    0x363: v363(0x40) = CONST 
    0x366: v366 = MLOAD v363(0x40)
    0x367: v367(0x1) = CONST 
    0x369: v369(0xa0) = CONST 
    0x36b: v36b(0x2) = CONST 
    0x36d: v36d(0x10000000000000000000000000000000000000000) = EXP v36b(0x2), v369(0xa0)
    0x36e: v36e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36d(0x10000000000000000000000000000000000000000), v367(0x1)
    0x371: v371 = AND v11fb, v36e(0xffffffffffffffffffffffffffffffffffffffff)
    0x373: MSTORE v366, v371
    0x374: v374(0x20) = CONST 
    0x377: v377 = ADD v366, v374(0x20)
    0x37b: MSTORE v377, v11bd
    0x37e: v37e = ADD v363(0x40), v366
    0x382: MSTORE v37e, v11c2
    0x383: v383(0x60) = CONST 
    0x386: v386 = ADD v366, v383(0x60)
    0x38a: MSTORE v386, v11c7
    0x38b: v38b(0x80) = CONST 
    0x38e: v38e = ADD v366, v38b(0x80)
    0x392: MSTORE v38e, v11cc
    0x393: v393(0xa0) = CONST 
    0x396: v396 = ADD v366, v393(0xa0)
    0x39a: MSTORE v396, v11d1
    0x39b: v39b(0xc0) = CONST 
    0x39e: v39e = ADD v366, v39b(0xc0)
    0x3a2: MSTORE v39e, v11d6
    0x3a3: v3a3(0xe0) = CONST 
    0x3a6: v3a6 = ADD v366, v3a3(0xe0)
    0x3a7: MSTORE v3a6, v11db
    0x3a8: v3a8(0x100) = CONST 
    0x3ac: v3ac = ADD v366, v3a8(0x100)
    0x3ad: MSTORE v3ac, v11e0
    0x3ae: v3ae(0x120) = CONST 
    0x3b2: v3b2 = ADD v366, v3ae(0x120)
    0x3b3: MSTORE v3b2, v11e5
    0x3b4: v3b4(0x140) = CONST 
    0x3b8: v3b8 = ADD v366, v3b4(0x140)
    0x3b9: MSTORE v3b8, v11ea
    0x3ba: v3ba = ISZERO v1210
    0x3bb: v3bb = ISZERO v3ba
    0x3bc: v3bc(0x160) = CONST 
    0x3c0: v3c0 = ADD v366, v3bc(0x160)
    0x3c1: MSTORE v3c0, v3bb
    0x3c2: v3c2 = MLOAD v363(0x40)
    0x3c6: v3c6 = SUB v366, v3c2
    0x3c7: v3c7(0x180) = CONST 
    0x3ca: v3ca = ADD v3c7(0x180), v3c6
    0x3cc: RETURN v3c2, v3ca

}

function initTestDrive(uint256,uint256,uint256,address,bytes32)() public {
    Begin block 0x3cd
    prev=[], succ=[0x26419]
    =================================
    0x3ce: v3ce(0x26419) = CONST 
    0x3d1: v3d1(0x4) = CONST 
    0x3d3: v3d3 = CALLDATALOAD v3d1(0x4)
    0x3d4: v3d4(0x24) = CONST 
    0x3d6: v3d6 = CALLDATALOAD v3d4(0x24)
    0x3d7: v3d7(0x44) = CONST 
    0x3d9: v3d9 = CALLDATALOAD v3d7(0x44)
    0x3da: v3da(0x1) = CONST 
    0x3dc: v3dc(0xa0) = CONST 
    0x3de: v3de(0x2) = CONST 
    0x3e0: v3e0(0x10000000000000000000000000000000000000000) = EXP v3de(0x2), v3dc(0xa0)
    0x3e1: v3e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e0(0x10000000000000000000000000000000000000000), v3da(0x1)
    0x3e2: v3e2(0x64) = CONST 
    0x3e4: v3e4 = CALLDATALOAD v3e2(0x64)
    0x3e5: v3e5 = AND v3e4, v3e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e6: v3e6(0x84) = CONST 
    0x3e8: v3e8 = CALLDATALOAD v3e6(0x84)
    0x3e9: v3e9(0x1213) = CONST 
    0x3ec: CALLPRIVATE v3e9(0x1213), v3e8, v3e5, v3d9, v3d6, v3d3, v3ce(0x26419)

    Begin block 0x26419
    prev=[0x3cd], succ=[]
    =================================
    0x2641a: STOP 

}

function DISPUTE_THRESHOLD()() public {
    Begin block 0x3ed
    prev=[], succ=[0x3f5, 0x3f9]
    =================================
    0x3ee: v3ee = CALLVALUE 
    0x3f0: v3f0 = ISZERO v3ee
    0x3f1: v3f1(0x3f9) = CONST 
    0x3f4: JUMPI v3f1(0x3f9), v3f0

    Begin block 0x3f5
    prev=[0x3ed], succ=[]
    =================================
    0x3f5: v3f5(0x0) = CONST 
    0x3f8: REVERT v3f5(0x0), v3f5(0x0)

    Begin block 0x3f9
    prev=[0x3ed], succ=[0x12a2]
    =================================
    0x3fb: v3fb(0x2643a) = CONST 
    0x3fe: v3fe(0x12a2) = CONST 
    0x401: JUMP v3fe(0x12a2)

    Begin block 0x12a2
    prev=[0x3f9], succ=[0x2643a]
    =================================
    0x12a3: v12a3(0x2) = CONST 
    0x12a5: v12a5 = SLOAD v12a3(0x2)
    0x12a7: JUMP v3fb(0x2643a)

    Begin block 0x2643a
    prev=[0x12a2], succ=[]
    =================================
    0x2643b: v2643b(0x40) = CONST 
    0x2643e: v2643e = MLOAD v2643b(0x40)
    0x26441: MSTORE v2643e, v12a5
    0x26442: v26442 = MLOAD v2643b(0x40)
    0x26446: v26446 = SUB v2643e, v26442
    0x26447: v26447(0x20) = CONST 
    0x26449: v26449 = ADD v26447(0x20), v26446
    0x2644b: RETURN v26442, v26449

}

function EXPIRATION()() public {
    Begin block 0x402
    prev=[], succ=[0x40a, 0x40e]
    =================================
    0x403: v403 = CALLVALUE 
    0x405: v405 = ISZERO v403
    0x406: v406(0x40e) = CONST 
    0x409: JUMPI v406(0x40e), v405

    Begin block 0x40a
    prev=[0x402], succ=[]
    =================================
    0x40a: v40a(0x0) = CONST 
    0x40d: REVERT v40a(0x0), v40a(0x0)

    Begin block 0x40e
    prev=[0x402], succ=[0x12a8]
    =================================
    0x410: v410(0x2646b) = CONST 
    0x413: v413(0x12a8) = CONST 
    0x416: JUMP v413(0x12a8)

    Begin block 0x12a8
    prev=[0x40e], succ=[0x2646b]
    =================================
    0x12a9: v12a9(0x3) = CONST 
    0x12ab: v12ab = SLOAD v12a9(0x3)
    0x12ad: JUMP v410(0x2646b)

    Begin block 0x2646b
    prev=[0x12a8], succ=[]
    =================================
    0x2646c: v2646c(0x40) = CONST 
    0x2646f: v2646f = MLOAD v2646c(0x40)
    0x26472: MSTORE v2646f, v12ab
    0x26473: v26473 = MLOAD v2646c(0x40)
    0x26477: v26477 = SUB v2646f, v26473
    0x26478: v26478(0x20) = CONST 
    0x2647a: v2647a = ADD v26478(0x20), v26477
    0x2647c: RETURN v26473, v2647a

}

function createMarket(uint256,bytes32,uint256,uint256,uint256,bytes32)() public {
    Begin block 0x417
    prev=[], succ=[0x41f, 0x423]
    =================================
    0x418: v418 = CALLVALUE 
    0x41a: v41a = ISZERO v418
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x417], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x417], succ=[0x2649c]
    =================================
    0x425: v425(0x2649c) = CONST 
    0x428: v428(0x4) = CONST 
    0x42a: v42a = CALLDATALOAD v428(0x4)
    0x42b: v42b(0x24) = CONST 
    0x42d: v42d = CALLDATALOAD v42b(0x24)
    0x42e: v42e(0x44) = CONST 
    0x430: v430 = CALLDATALOAD v42e(0x44)
    0x431: v431(0x64) = CONST 
    0x433: v433 = CALLDATALOAD v431(0x64)
    0x434: v434(0x84) = CONST 
    0x436: v436 = CALLDATALOAD v434(0x84)
    0x437: v437(0xa4) = CONST 
    0x439: v439 = CALLDATALOAD v437(0xa4)
    0x43a: v43a(0x12ae) = CONST 
    0x43d: CALLPRIVATE v43a(0x12ae), v439, v436, v433, v430, v42d, v42a, v425(0x2649c)

    Begin block 0x2649c
    prev=[0x423], succ=[]
    =================================
    0x2649d: STOP 

}

function getMatchedData(uint256,uint256,address,uint256)() public {
    Begin block 0x43e
    prev=[], succ=[0x446, 0x44a]
    =================================
    0x43f: v43f = CALLVALUE 
    0x441: v441 = ISZERO v43f
    0x442: v442(0x44a) = CONST 
    0x445: JUMPI v442(0x44a), v441

    Begin block 0x446
    prev=[0x43e], succ=[]
    =================================
    0x446: v446(0x0) = CONST 
    0x449: REVERT v446(0x0), v446(0x0)

    Begin block 0x44a
    prev=[0x43e], succ=[0x12c5]
    =================================
    0x44c: v44c(0x264bd) = CONST 
    0x44f: v44f(0x4) = CONST 
    0x451: v451 = CALLDATALOAD v44f(0x4)
    0x452: v452(0x24) = CONST 
    0x454: v454 = CALLDATALOAD v452(0x24)
    0x455: v455(0x1) = CONST 
    0x457: v457(0xa0) = CONST 
    0x459: v459(0x2) = CONST 
    0x45b: v45b(0x10000000000000000000000000000000000000000) = EXP v459(0x2), v457(0xa0)
    0x45c: v45c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45b(0x10000000000000000000000000000000000000000), v455(0x1)
    0x45d: v45d(0x44) = CONST 
    0x45f: v45f = CALLDATALOAD v45d(0x44)
    0x460: v460 = AND v45f, v45c(0xffffffffffffffffffffffffffffffffffffffff)
    0x461: v461(0x64) = CONST 
    0x463: v463 = CALLDATALOAD v461(0x64)
    0x464: v464(0x12c5) = CONST 
    0x467: JUMP v464(0x12c5)

    Begin block 0x12c5
    prev=[0x44a], succ=[0x12e5, 0x12e9]
    =================================
    0x12c6: v12c6(0x5) = CONST 
    0x12c8: v12c8 = SLOAD v12c6(0x5)
    0x12c9: v12c9(0x0) = CONST 
    0x12d6: v12d6(0x1) = CONST 
    0x12d8: v12d8(0xa0) = CONST 
    0x12da: v12da(0x2) = CONST 
    0x12dc: v12dc(0x10000000000000000000000000000000000000000) = EXP v12da(0x2), v12d8(0xa0)
    0x12dd: v12dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12dc(0x10000000000000000000000000000000000000000), v12d6(0x1)
    0x12de: v12de = AND v12dd(0xffffffffffffffffffffffffffffffffffffffff), v12c8
    0x12df: v12df = CALLER 
    0x12e0: v12e0 = EQ v12df, v12de
    0x12e1: v12e1(0x12e9) = CONST 
    0x12e4: JUMPI v12e1(0x12e9), v12e0

    Begin block 0x12e5
    prev=[0x12c5], succ=[]
    =================================
    0x12e5: v12e5(0x0) = CONST 
    0x12e8: REVERT v12e5(0x0), v12e5(0x0)

    Begin block 0x12e9
    prev=[0x12c5], succ=[0x12f6, 0x12f7]
    =================================
    0x12ea: v12ea(0x4) = CONST 
    0x12ed: v12ed = SLOAD v12ea(0x4)
    0x12f1: v12f1 = LT v451, v12ed
    0x12f2: v12f2(0x12f7) = CONST 
    0x12f5: JUMPI v12f2(0x12f7), v12f1

    Begin block 0x12f6
    prev=[0x12e9], succ=[]
    =================================
    0x12f6: THROW 

    Begin block 0x12f7
    prev=[0x12e9], succ=[0x264bd]
    =================================
    0x12f8: v12f8(0x0) = CONST 
    0x12fc: MSTORE v12f8(0x0), v12ea(0x4)
    0x12fd: v12fd(0x20) = CONST 
    0x1301: v1301 = SHA3 v12f8(0x0), v12fd(0x20)
    0x1302: v1302(0x1) = CONST 
    0x1304: v1304(0xa0) = CONST 
    0x1306: v1306(0x2) = CONST 
    0x1308: v1308(0x10000000000000000000000000000000000000000) = EXP v1306(0x2), v1304(0xa0)
    0x1309: v1309(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1308(0x10000000000000000000000000000000000000000), v1302(0x1)
    0x130d: v130d = AND v1309(0xffffffffffffffffffffffffffffffffffffffff), v460
    0x130f: MSTORE v12f8(0x0), v130d
    0x1310: v1310(0x10) = CONST 
    0x1315: v1315 = MUL v1310(0x10), v451
    0x1318: v1318 = ADD v1301, v1315
    0x1319: v1319(0xe) = CONST 
    0x131b: v131b = ADD v1319(0xe), v1318
    0x131d: MSTORE v12fd(0x20), v131b
    0x131e: v131e(0x40) = CONST 
    0x1322: v1322 = SHA3 v12f8(0x0), v131e(0x40)
    0x1325: MSTORE v12f8(0x0), v454
    0x1328: MSTORE v12fd(0x20), v1322
    0x132b: v132b = SHA3 v12f8(0x0), v131e(0x40)
    0x132d: v132d = SLOAD v132b
    0x132e: v132e(0x1) = CONST 
    0x1331: v1331 = ADD v132b, v132e(0x1)
    0x1332: v1332 = SLOAD v1331
    0x1335: MSTORE v12f8(0x0), v463
    0x1336: v1336(0x2) = CONST 
    0x133a: v133a = ADD v132b, v1336(0x2)
    0x133d: MSTORE v12fd(0x20), v133a
    0x1340: v1340 = SHA3 v12f8(0x0), v131e(0x40)
    0x1341: v1341 = SLOAD v1340
    0x1350: JUMP v44c(0x264bd)

    Begin block 0x264bd
    prev=[0x12f7], succ=[]
    =================================
    0x264be: v264be(0x40) = CONST 
    0x264c1: v264c1 = MLOAD v264be(0x40)
    0x264c4: MSTORE v264c1, v132d
    0x264c5: v264c5(0x20) = CONST 
    0x264c8: v264c8 = ADD v264c1, v264c5(0x20)
    0x264cc: MSTORE v264c8, v1332
    0x264cf: v264cf = ADD v264be(0x40), v264c1
    0x264d3: MSTORE v264cf, v463
    0x264d4: v264d4(0x60) = CONST 
    0x264d7: v264d7 = ADD v264c1, v264d4(0x60)
    0x264d8: MSTORE v264d7, v1341
    0x264d9: v264d9 = MLOAD v264be(0x40)
    0x264dd: v264dd = SUB v264c1, v264d9
    0x264de: v264de(0x80) = CONST 
    0x264e0: v264e0 = ADD v264de(0x80), v264dd
    0x264e2: RETURN v264d9, v264e0

}

function report(uint256,uint256,bytes32)() public {
    Begin block 0x468
    prev=[], succ=[0x470, 0x474]
    =================================
    0x469: v469 = CALLVALUE 
    0x46b: v46b = ISZERO v469
    0x46c: v46c(0x474) = CONST 
    0x46f: JUMPI v46c(0x474), v46b

    Begin block 0x470
    prev=[0x468], succ=[]
    =================================
    0x470: v470(0x0) = CONST 
    0x473: REVERT v470(0x0), v470(0x0)

    Begin block 0x474
    prev=[0x468], succ=[0x1351]
    =================================
    0x476: v476(0x26502) = CONST 
    0x479: v479(0x4) = CONST 
    0x47b: v47b = CALLDATALOAD v479(0x4)
    0x47c: v47c(0x24) = CONST 
    0x47e: v47e = CALLDATALOAD v47c(0x24)
    0x47f: v47f(0x44) = CONST 
    0x481: v481 = CALLDATALOAD v47f(0x44)
    0x482: v482(0x1351) = CONST 
    0x485: JUMP v482(0x1351)

    Begin block 0x1351
    prev=[0x474], succ=[0x1361, 0x1362]
    =================================
    0x1352: v1352(0x0) = CONST 
    0x1354: v1354(0x4) = CONST 
    0x1358: v1358 = SLOAD v1354(0x4)
    0x135a: v135a = LT v47b, v1358
    0x135b: v135b = ISZERO v135a
    0x135c: v135c = ISZERO v135b
    0x135d: v135d(0x1362) = CONST 
    0x1360: JUMPI v135d(0x1362), v135c

    Begin block 0x1361
    prev=[0x1351], succ=[]
    =================================
    0x1361: THROW 

    Begin block 0x1362
    prev=[0x1351], succ=[0x1381, 0x1385]
    =================================
    0x1364: v1364(0x0) = CONST 
    0x1366: MSTORE v1364(0x0), v1354(0x4)
    0x1367: v1367(0x20) = CONST 
    0x1369: v1369(0x0) = CONST 
    0x136b: v136b = SHA3 v1369(0x0), v1367(0x20)
    0x136d: v136d(0x10) = CONST 
    0x136f: v136f = MUL v136d(0x10), v47b
    0x1370: v1370 = ADD v136f, v136b
    0x1374: v1374(0x4) = CONST 
    0x1376: v1376 = ADD v1374(0x4), v1370
    0x1377: v1377 = SLOAD v1376
    0x1378: v1378 = TIMESTAMP 
    0x1379: v1379 = GT v1378, v1377
    0x137a: v137a = ISZERO v1379
    0x137b: v137b = ISZERO v137a
    0x137c: v137c = ISZERO v137b
    0x137d: v137d(0x1385) = CONST 
    0x1380: JUMPI v137d(0x1385), v137c

    Begin block 0x1381
    prev=[0x1362], succ=[]
    =================================
    0x1381: v1381(0x0) = CONST 
    0x1384: REVERT v1381(0x0), v1381(0x0)

    Begin block 0x1385
    prev=[0x1362], succ=[0x1397, 0x139b]
    =================================
    0x1387: v1387 = SLOAD v1370
    0x1388: v1388(0x1) = CONST 
    0x138a: v138a(0xa0) = CONST 
    0x138c: v138c(0x2) = CONST 
    0x138e: v138e(0x10000000000000000000000000000000000000000) = EXP v138c(0x2), v138a(0xa0)
    0x138f: v138f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v138e(0x10000000000000000000000000000000000000000), v1388(0x1)
    0x1390: v1390 = AND v138f(0xffffffffffffffffffffffffffffffffffffffff), v1387
    0x1391: v1391 = CALLER 
    0x1392: v1392 = EQ v1391, v1390
    0x1393: v1393(0x139b) = CONST 
    0x1396: JUMPI v1393(0x139b), v1392

    Begin block 0x1397
    prev=[0x1385], succ=[]
    =================================
    0x1397: v1397(0x0) = CONST 
    0x139a: REVERT v1397(0x0), v1397(0x0)

    Begin block 0x139b
    prev=[0x1385], succ=[0x13a8, 0x13ac]
    =================================
    0x139c: v139c(0x6) = CONST 
    0x139f: v139f = ADD v1370, v139c(0x6)
    0x13a0: v13a0 = SLOAD v139f
    0x13a1: v13a1(0x1) = CONST 
    0x13a3: v13a3 = EQ v13a1(0x1), v13a0
    0x13a4: v13a4(0x13ac) = CONST 
    0x13a7: JUMPI v13a4(0x13ac), v13a3

    Begin block 0x13a8
    prev=[0x139b], succ=[]
    =================================
    0x13a8: v13a8(0x0) = CONST 
    0x13ab: REVERT v13a8(0x0), v13a8(0x0)

    Begin block 0x13ac
    prev=[0x139b], succ=[0x26502]
    =================================
    0x13ad: v13ad(0x7) = CONST 
    0x13b0: v13b0 = ADD v1370, v13ad(0x7)
    0x13b3: SSTORE v13b0, v47e
    0x13b4: v13b4(0x2) = CONST 
    0x13b6: v13b6(0x6) = CONST 
    0x13b9: v13b9 = ADD v1370, v13b6(0x6)
    0x13ba: SSTORE v13b9, v13b4(0x2)
    0x13bb: v13bb(0x40) = CONST 
    0x13be: v13be = MLOAD v13bb(0x40)
    0x13c1: MSTORE v13be, v47b
    0x13c2: v13c2(0x20) = CONST 
    0x13c5: v13c5 = ADD v13be, v13c2(0x20)
    0x13c8: MSTORE v13c5, v481
    0x13ca: v13ca = MLOAD v13bb(0x40)
    0x13cb: v13cb(0x71c8b3ac7d9125fc562f0e493b93c79c2f22d445820a039344e6732d22871d3c) = CONST 
    0x13f0: v13f0 = SUB v13be, v13ca
    0x13f3: v13f3 = ADD v13bb(0x40), v13f0
    0x13f5: LOG1 v13ca, v13f3, v13cb(0x71c8b3ac7d9125fc562f0e493b93c79c2f22d445820a039344e6732d22871d3c)
    0x13fa: JUMP v476(0x26502)

    Begin block 0x26502
    prev=[0x13ac], succ=[]
    =================================
    0x26503: STOP 

}

function dispute(uint256,bytes32)() public {
    Begin block 0x486
    prev=[], succ=[0x48e, 0x492]
    =================================
    0x487: v487 = CALLVALUE 
    0x489: v489 = ISZERO v487
    0x48a: v48a(0x492) = CONST 
    0x48d: JUMPI v48a(0x492), v489

    Begin block 0x48e
    prev=[0x486], succ=[]
    =================================
    0x48e: v48e(0x0) = CONST 
    0x491: REVERT v48e(0x0), v48e(0x0)

    Begin block 0x492
    prev=[0x486], succ=[0x26523]
    =================================
    0x494: v494(0x26523) = CONST 
    0x497: v497(0x4) = CONST 
    0x499: v499 = CALLDATALOAD v497(0x4)
    0x49a: v49a(0x24) = CONST 
    0x49c: v49c = CALLDATALOAD v49a(0x24)
    0x49d: v49d(0x13fb) = CONST 
    0x4a0: CALLPRIVATE v49d(0x13fb), v49c, v499, v494(0x26523)

    Begin block 0x26523
    prev=[0x492], succ=[]
    =================================
    0x26524: STOP 

}

function shake(uint256,uint256,uint256,address,uint256,bytes32)() public {
    Begin block 0x4a1
    prev=[], succ=[0x26544]
    =================================
    0x4a2: v4a2(0x26544) = CONST 
    0x4a5: v4a5(0x4) = CONST 
    0x4a7: v4a7 = CALLDATALOAD v4a5(0x4)
    0x4a8: v4a8(0x24) = CONST 
    0x4aa: v4aa = CALLDATALOAD v4a8(0x24)
    0x4ab: v4ab(0x44) = CONST 
    0x4ad: v4ad = CALLDATALOAD v4ab(0x44)
    0x4ae: v4ae(0x1) = CONST 
    0x4b0: v4b0(0xa0) = CONST 
    0x4b2: v4b2(0x2) = CONST 
    0x4b4: v4b4(0x10000000000000000000000000000000000000000) = EXP v4b2(0x2), v4b0(0xa0)
    0x4b5: v4b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b4(0x10000000000000000000000000000000000000000), v4ae(0x1)
    0x4b6: v4b6(0x64) = CONST 
    0x4b8: v4b8 = CALLDATALOAD v4b6(0x64)
    0x4b9: v4b9 = AND v4b8, v4b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ba: v4ba(0x84) = CONST 
    0x4bc: v4bc = CALLDATALOAD v4ba(0x84)
    0x4bd: v4bd(0xa4) = CONST 
    0x4bf: v4bf = CALLDATALOAD v4bd(0xa4)
    0x4c0: v4c0(0x1517) = CONST 
    0x4c3: CALLPRIVATE v4c0(0x1517), v4bf, v4bc, v4b9, v4ad, v4aa, v4a7, v4a2(0x26544)

    Begin block 0x26544
    prev=[0x4a1], succ=[]
    =================================
    0x26545: STOP 

}

function root()() public {
    Begin block 0x4c4
    prev=[], succ=[0x4cc, 0x4d0]
    =================================
    0x4c5: v4c5 = CALLVALUE 
    0x4c7: v4c7 = ISZERO v4c5
    0x4c8: v4c8(0x4d0) = CONST 
    0x4cb: JUMPI v4c8(0x4d0), v4c7

    Begin block 0x4cc
    prev=[0x4c4], succ=[]
    =================================
    0x4cc: v4cc(0x0) = CONST 
    0x4cf: REVERT v4cc(0x0), v4cc(0x0)

    Begin block 0x4d0
    prev=[0x4c4], succ=[0x1526]
    =================================
    0x4d2: v4d2(0x4d9) = CONST 
    0x4d5: v4d5(0x1526) = CONST 
    0x4d8: JUMP v4d5(0x1526)

    Begin block 0x1526
    prev=[0x4d0], succ=[0x4d9]
    =================================
    0x1527: v1527(0x5) = CONST 
    0x1529: v1529 = SLOAD v1527(0x5)
    0x152a: v152a(0x1) = CONST 
    0x152c: v152c(0xa0) = CONST 
    0x152e: v152e(0x2) = CONST 
    0x1530: v1530(0x10000000000000000000000000000000000000000) = EXP v152e(0x2), v152c(0xa0)
    0x1531: v1531(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1530(0x10000000000000000000000000000000000000000), v152a(0x1)
    0x1532: v1532 = AND v1531(0xffffffffffffffffffffffffffffffffffffffff), v1529
    0x1534: JUMP v4d2(0x4d9)

    Begin block 0x4d9
    prev=[0x1526], succ=[]
    =================================
    0x4da: v4da(0x40) = CONST 
    0x4dd: v4dd = MLOAD v4da(0x40)
    0x4de: v4de(0x1) = CONST 
    0x4e0: v4e0(0xa0) = CONST 
    0x4e2: v4e2(0x2) = CONST 
    0x4e4: v4e4(0x10000000000000000000000000000000000000000) = EXP v4e2(0x2), v4e0(0xa0)
    0x4e5: v4e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e4(0x10000000000000000000000000000000000000000), v4de(0x1)
    0x4e8: v4e8 = AND v1532, v4e5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ea: MSTORE v4dd, v4e8
    0x4eb: v4eb = MLOAD v4da(0x40)
    0x4ef: v4ef = SUB v4dd, v4eb
    0x4f0: v4f0(0x20) = CONST 
    0x4f2: v4f2 = ADD v4f0(0x20), v4ef
    0x4f4: RETURN v4eb, v4f2

}

function uninitTestDrive(uint256,uint256,uint256,address,uint256,bytes32)() public {
    Begin block 0x4f5
    prev=[], succ=[0x4fd, 0x501]
    =================================
    0x4f6: v4f6 = CALLVALUE 
    0x4f8: v4f8 = ISZERO v4f6
    0x4f9: v4f9(0x501) = CONST 
    0x4fc: JUMPI v4f9(0x501), v4f8

    Begin block 0x4fd
    prev=[0x4f5], succ=[]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x500: REVERT v4fd(0x0), v4fd(0x0)

    Begin block 0x501
    prev=[0x4f5], succ=[0x1535]
    =================================
    0x503: v503(0x26565) = CONST 
    0x506: v506(0x4) = CONST 
    0x508: v508 = CALLDATALOAD v506(0x4)
    0x509: v509(0x24) = CONST 
    0x50b: v50b = CALLDATALOAD v509(0x24)
    0x50c: v50c(0x44) = CONST 
    0x50e: v50e = CALLDATALOAD v50c(0x44)
    0x50f: v50f(0x1) = CONST 
    0x511: v511(0xa0) = CONST 
    0x513: v513(0x2) = CONST 
    0x515: v515(0x10000000000000000000000000000000000000000) = EXP v513(0x2), v511(0xa0)
    0x516: v516(0xffffffffffffffffffffffffffffffffffffffff) = SUB v515(0x10000000000000000000000000000000000000000), v50f(0x1)
    0x517: v517(0x64) = CONST 
    0x519: v519 = CALLDATALOAD v517(0x64)
    0x51a: v51a = AND v519, v516(0xffffffffffffffffffffffffffffffffffffffff)
    0x51b: v51b(0x84) = CONST 
    0x51d: v51d = CALLDATALOAD v51b(0x84)
    0x51e: v51e(0xa4) = CONST 
    0x520: v520 = CALLDATALOAD v51e(0xa4)
    0x521: v521(0x1535) = CONST 
    0x524: JUMP v521(0x1535)

    Begin block 0x1535
    prev=[0x501], succ=[0x154b, 0x154f]
    =================================
    0x1536: v1536(0x5) = CONST 
    0x1538: v1538 = SLOAD v1536(0x5)
    0x1539: v1539(0x0) = CONST 
    0x153c: v153c(0x1) = CONST 
    0x153e: v153e(0xa0) = CONST 
    0x1540: v1540(0x2) = CONST 
    0x1542: v1542(0x10000000000000000000000000000000000000000) = EXP v1540(0x2), v153e(0xa0)
    0x1543: v1543(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1542(0x10000000000000000000000000000000000000000), v153c(0x1)
    0x1544: v1544 = AND v1543(0xffffffffffffffffffffffffffffffffffffffff), v1538
    0x1545: v1545 = CALLER 
    0x1546: v1546 = EQ v1545, v1544
    0x1547: v1547(0x154f) = CONST 
    0x154a: JUMPI v1547(0x154f), v1546

    Begin block 0x154b
    prev=[0x1535], succ=[]
    =================================
    0x154b: v154b(0x0) = CONST 
    0x154e: REVERT v154b(0x0), v154b(0x0)

    Begin block 0x154f
    prev=[0x1535], succ=[0x1571, 0x1590]
    =================================
    0x1550: v1550(0x1) = CONST 
    0x1552: v1552(0xa0) = CONST 
    0x1554: v1554(0x2) = CONST 
    0x1556: v1556(0x10000000000000000000000000000000000000000) = EXP v1554(0x2), v1552(0xa0)
    0x1557: v1557(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1556(0x10000000000000000000000000000000000000000), v1550(0x1)
    0x1559: v1559 = AND v51a, v1557(0xffffffffffffffffffffffffffffffffffffffff)
    0x155a: v155a(0x0) = CONST 
    0x155e: MSTORE v155a(0x0), v1559
    0x155f: v155f(0x7) = CONST 
    0x1561: v1561(0x20) = CONST 
    0x1563: MSTORE v1561(0x20), v155f(0x7)
    0x1564: v1564(0x40) = CONST 
    0x1567: v1567 = SHA3 v155a(0x0), v1564(0x40)
    0x1568: v1568 = SLOAD v1567
    0x156a: v156a = EQ v508, v1568
    0x156c: v156c = ISZERO v156a
    0x156d: v156d(0x1590) = CONST 
    0x1570: JUMPI v156d(0x1590), v156c

    Begin block 0x1571
    prev=[0x154f], succ=[0x1590]
    =================================
    0x1572: v1572(0x1) = CONST 
    0x1574: v1574(0xa0) = CONST 
    0x1576: v1576(0x2) = CONST 
    0x1578: v1578(0x10000000000000000000000000000000000000000) = EXP v1576(0x2), v1574(0xa0)
    0x1579: v1579(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1578(0x10000000000000000000000000000000000000000), v1572(0x1)
    0x157b: v157b = AND v51a, v1579(0xffffffffffffffffffffffffffffffffffffffff)
    0x157c: v157c(0x0) = CONST 
    0x1580: MSTORE v157c(0x0), v157b
    0x1581: v1581(0x7) = CONST 
    0x1583: v1583(0x20) = CONST 
    0x1585: MSTORE v1583(0x20), v1581(0x7)
    0x1586: v1586(0x40) = CONST 
    0x1589: v1589 = SHA3 v157c(0x0), v1586(0x40)
    0x158a: v158a(0x1) = CONST 
    0x158c: v158c = ADD v158a(0x1), v1589
    0x158d: v158d = SLOAD v158c
    0x158f: v158f = EQ v50b, v158d
    0xeae4: veae4(0x1590) = CONST 
    0xeb04: JUMP veae4(0x1590)

    Begin block 0x1590
    prev=[0x154f, 0x1571], succ=[0x1597, 0x15c0]
    =================================
    0x1590_0x0: v1590_0 = PHI v156a, v158f
    0x1592: v1592 = ISZERO v1590_0
    0x1593: v1593(0x15c0) = CONST 
    0x1596: JUMPI v1593(0x15c0), v1592

    Begin block 0x1597
    prev=[0x1590], succ=[0x15c0]
    =================================
    0x1598: v1598(0x1) = CONST 
    0x159a: v159a(0xa0) = CONST 
    0x159c: v159c(0x2) = CONST 
    0x159e: v159e(0x10000000000000000000000000000000000000000) = EXP v159c(0x2), v159a(0xa0)
    0x159f: v159f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v159e(0x10000000000000000000000000000000000000000), v1598(0x1)
    0x15a1: v15a1 = AND v51a, v159f(0xffffffffffffffffffffffffffffffffffffffff)
    0x15a2: v15a2(0x0) = CONST 
    0x15a6: MSTORE v15a2(0x0), v15a1
    0x15a7: v15a7(0x7) = CONST 
    0x15a9: v15a9(0x20) = CONST 
    0x15ad: MSTORE v15a9(0x20), v15a7(0x7)
    0x15ae: v15ae(0x40) = CONST 
    0x15b2: v15b2 = SHA3 v15a2(0x0), v15ae(0x40)
    0x15b5: MSTORE v15a2(0x0), v50e
    0x15b6: v15b6(0x3) = CONST 
    0x15b8: v15b8 = ADD v15b6(0x3), v15b2
    0x15bb: MSTORE v15a9(0x20), v15b8
    0x15bd: v15bd = SHA3 v15a2(0x0), v15ae(0x40)
    0x15be: v15be = SLOAD v15bd
    0x15bf: v15bf = GT v15be, v15a2(0x0)
    0xf4e4: vf4e4(0x15c0) = CONST 
    0xf504: JUMP vf4e4(0x15c0)

    Begin block 0x15c0
    prev=[0x1590, 0x1597], succ=[0x15c7, 0x15cb]
    =================================
    0x15c0_0x0: v15c0_0 = PHI v156a, v158f, v15bf
    0x15c1: v15c1 = ISZERO v15c0_0
    0x15c2: v15c2 = ISZERO v15c1
    0x15c3: v15c3(0x15cb) = CONST 
    0x15c6: JUMPI v15c3(0x15cb), v15c2

    Begin block 0x15c7
    prev=[0x15c0], succ=[]
    =================================
    0x15c7: v15c7(0x0) = CONST 
    0x15ca: REVERT v15c7(0x0), v15c7(0x0)

    Begin block 0x15cb
    prev=[0x15c0], succ=[0x1619, 0x161a]
    =================================
    0x15cc: v15cc(0x1) = CONST 
    0x15ce: v15ce(0xa0) = CONST 
    0x15d0: v15d0(0x2) = CONST 
    0x15d2: v15d2(0x10000000000000000000000000000000000000000) = EXP v15d0(0x2), v15ce(0xa0)
    0x15d3: v15d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15d2(0x10000000000000000000000000000000000000000), v15cc(0x1)
    0x15d5: v15d5 = AND v51a, v15d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x15d6: v15d6(0x0) = CONST 
    0x15da: MSTORE v15d6(0x0), v15d5
    0x15db: v15db(0x7) = CONST 
    0x15dd: v15dd(0x20) = CONST 
    0x15e1: MSTORE v15dd(0x20), v15db(0x7)
    0x15e2: v15e2(0x40) = CONST 
    0x15e6: v15e6 = SHA3 v15d6(0x0), v15e2(0x40)
    0x15e9: MSTORE v15d6(0x0), v50e
    0x15ea: v15ea(0x3) = CONST 
    0x15ed: v15ed = ADD v15e6, v15ea(0x3)
    0x15ef: MSTORE v15dd(0x20), v15ed
    0x15f2: v15f2 = SHA3 v15d6(0x0), v15e2(0x40)
    0x15f4: v15f4 = SLOAD v15f2
    0x15f7: v15f7 = SUB v15f4, v51d
    0x15f9: SSTORE v15f2, v15f7
    0x15fc: MSTORE v15d6(0x0), v508
    0x15fd: v15fd(0x4) = CONST 
    0x1601: v1601 = ADD v15fd(0x4), v15e6
    0x1604: MSTORE v15dd(0x20), v1601
    0x1607: v1607 = SHA3 v15d6(0x0), v15e2(0x40)
    0x1609: v1609 = SLOAD v1607
    0x160c: v160c = SUB v1609, v51d
    0x160e: SSTORE v1607, v160c
    0x1610: v1610 = SLOAD v15fd(0x4)
    0x1614: v1614 = LT v508, v1610
    0x1615: v1615(0x161a) = CONST 
    0x1618: JUMPI v1615(0x161a), v1614

    Begin block 0x1619
    prev=[0x15cb], succ=[]
    =================================
    0x1619: THROW 

    Begin block 0x161a
    prev=[0x15cb], succ=[0x1657, 0x165b]
    =================================
    0x161b: v161b(0x0) = CONST 
    0x161f: MSTORE v161b(0x0), v15fd(0x4)
    0x1620: v1620(0x20) = CONST 
    0x1624: v1624 = SHA3 v161b(0x0), v1620(0x20)
    0x1625: v1625(0x1) = CONST 
    0x1627: v1627(0xa0) = CONST 
    0x1629: v1629(0x2) = CONST 
    0x162b: v162b(0x10000000000000000000000000000000000000000) = EXP v1629(0x2), v1627(0xa0)
    0x162c: v162c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v162b(0x10000000000000000000000000000000000000000), v1625(0x1)
    0x162e: v162e = AND v51a, v162c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1630: MSTORE v161b(0x0), v162e
    0x1631: v1631(0xd) = CONST 
    0x1633: v1633(0x10) = CONST 
    0x1637: v1637 = MUL v508, v1633(0x10)
    0x1638: v1638 = ADD v1637, v1624
    0x163b: v163b = ADD v1638, v1631(0xd)
    0x163d: MSTORE v1620(0x20), v163b
    0x163e: v163e(0x40) = CONST 
    0x1642: v1642 = SHA3 v161b(0x0), v163e(0x40)
    0x1645: MSTORE v161b(0x0), v50b
    0x1648: MSTORE v1620(0x20), v1642
    0x164b: v164b = SHA3 v161b(0x0), v163e(0x40)
    0x164c: v164c = SLOAD v164b
    0x1651: v1651 = GT v51d, v164c
    0x1652: v1652 = ISZERO v1651
    0x1653: v1653(0x165b) = CONST 
    0x1656: JUMPI v1653(0x165b), v1652

    Begin block 0x1657
    prev=[0x161a], succ=[]
    =================================
    0x1657: v1657(0x0) = CONST 
    0x165a: REVERT v1657(0x0), v1657(0x0)

    Begin block 0x165b
    prev=[0x161a], succ=[0x1694, 0x1698]
    =================================
    0x165c: v165c(0x1) = CONST 
    0x165e: v165e(0xa0) = CONST 
    0x1660: v1660(0x2) = CONST 
    0x1662: v1662(0x10000000000000000000000000000000000000000) = EXP v1660(0x2), v165e(0xa0)
    0x1663: v1663(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1662(0x10000000000000000000000000000000000000000), v165c(0x1)
    0x1665: v1665 = AND v51a, v1663(0xffffffffffffffffffffffffffffffffffffffff)
    0x1666: v1666(0x0) = CONST 
    0x166a: MSTORE v1666(0x0), v1665
    0x166b: v166b(0xd) = CONST 
    0x166e: v166e = ADD v1638, v166b(0xd)
    0x166f: v166f(0x20) = CONST 
    0x1673: MSTORE v166f(0x20), v166e
    0x1674: v1674(0x40) = CONST 
    0x1678: v1678 = SHA3 v1666(0x0), v1674(0x40)
    0x167b: MSTORE v1666(0x0), v50b
    0x167d: MSTORE v166f(0x20), v1678
    0x1680: v1680 = SHA3 v1666(0x0), v1674(0x40)
    0x1683: MSTORE v1666(0x0), v50e
    0x1684: v1684(0x2) = CONST 
    0x1686: v1686 = ADD v1684(0x2), v1680
    0x1689: MSTORE v166f(0x20), v1686
    0x168b: v168b = SHA3 v1666(0x0), v1674(0x40)
    0x168c: v168c = SLOAD v168b
    0x168e: v168e = GT v51d, v168c
    0x168f: v168f = ISZERO v168e
    0x1690: v1690(0x1698) = CONST 
    0x1693: JUMPI v1690(0x1698), v168f

    Begin block 0x1694
    prev=[0x165b], succ=[]
    =================================
    0x1694: v1694(0x0) = CONST 
    0x1697: REVERT v1694(0x0), v1694(0x0)

    Begin block 0x1698
    prev=[0x165b], succ=[0x16a5, 0x16a9]
    =================================
    0x1699: v1699(0x9) = CONST 
    0x169c: v169c = ADD v1638, v1699(0x9)
    0x169d: v169d = SLOAD v169c
    0x169f: v169f = GT v51d, v169d
    0x16a0: v16a0 = ISZERO v169f
    0x16a1: v16a1(0x16a9) = CONST 
    0x16a4: JUMPI v16a1(0x16a9), v16a0

    Begin block 0x16a5
    prev=[0x1698], succ=[]
    =================================
    0x16a5: v16a5(0x0) = CONST 
    0x16a8: REVERT v16a5(0x0), v16a5(0x0)

    Begin block 0x16a9
    prev=[0x1698], succ=[0x16ff, 0x1703]
    =================================
    0x16aa: v16aa(0x1) = CONST 
    0x16ac: v16ac(0xa0) = CONST 
    0x16ae: v16ae(0x2) = CONST 
    0x16b0: v16b0(0x10000000000000000000000000000000000000000) = EXP v16ae(0x2), v16ac(0xa0)
    0x16b1: v16b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16b0(0x10000000000000000000000000000000000000000), v16aa(0x1)
    0x16b3: v16b3 = AND v51a, v16b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x16b4: v16b4(0x0) = CONST 
    0x16b8: MSTORE v16b4(0x0), v16b3
    0x16b9: v16b9(0xd) = CONST 
    0x16bc: v16bc = ADD v1638, v16b9(0xd)
    0x16bd: v16bd(0x20) = CONST 
    0x16c1: MSTORE v16bd(0x20), v16bc
    0x16c2: v16c2(0x40) = CONST 
    0x16c6: v16c6 = SHA3 v16b4(0x0), v16c2(0x40)
    0x16c9: MSTORE v16b4(0x0), v50b
    0x16cb: MSTORE v16bd(0x20), v16c6
    0x16ce: v16ce = SHA3 v16b4(0x0), v16c2(0x40)
    0x16d0: v16d0 = SLOAD v16ce
    0x16d3: v16d3 = SUB v16d0, v51d
    0x16d5: SSTORE v16ce, v16d3
    0x16d8: MSTORE v16b4(0x0), v50e
    0x16d9: v16d9(0x2) = CONST 
    0x16db: v16db = ADD v16d9(0x2), v16ce
    0x16de: MSTORE v16bd(0x20), v16db
    0x16e0: v16e0 = SHA3 v16b4(0x0), v16c2(0x40)
    0x16e2: v16e2 = SLOAD v16e0
    0x16e5: v16e5 = SUB v16e2, v51d
    0x16e7: SSTORE v16e0, v16e5
    0x16e8: v16e8(0x9) = CONST 
    0x16eb: v16eb = ADD v1638, v16e8(0x9)
    0x16ed: v16ed = SLOAD v16eb
    0x16f0: v16f0 = SUB v16ed, v51d
    0x16f2: SSTORE v16eb, v16f0
    0x16f3: v16f3(0x6) = CONST 
    0x16f5: v16f5 = SLOAD v16f3(0x6)
    0x16f8: v16f8 = ADD v51d, v16f5
    0x16f9: v16f9 = LT v16f8, v16f5
    0x16fa: v16fa = ISZERO v16f9
    0x16fb: v16fb(0x1703) = CONST 
    0x16fe: JUMPI v16fb(0x1703), v16fa

    Begin block 0x16ff
    prev=[0x16a9], succ=[]
    =================================
    0x16ff: v16ff(0x0) = CONST 
    0x1702: REVERT v16ff(0x0), v16ff(0x0)

    Begin block 0x1703
    prev=[0x16a9], succ=[0x26565]
    =================================
    0x1704: v1704(0x6) = CONST 
    0x1707: v1707 = SLOAD v1704(0x6)
    0x1709: v1709 = ADD v51d, v1707
    0x170b: SSTORE v1704(0x6), v1709
    0x170c: v170c(0x40) = CONST 
    0x170f: v170f = MLOAD v170c(0x40)
    0x1712: MSTORE v170f, v508
    0x1713: v1713(0x20) = CONST 
    0x1716: v1716 = ADD v170f, v1713(0x20)
    0x1719: MSTORE v1716, v520
    0x171b: v171b = MLOAD v170c(0x40)
    0x171c: v171c(0xab0e14e0a016fa8a0d17ecf0051bf0b27117e332369e6660521a8969574c272d) = CONST 
    0x1741: v1741 = SUB v170f, v171b
    0x1744: v1744 = ADD v170c(0x40), v1741
    0x1746: LOG1 v171b, v1744, v171c(0xab0e14e0a016fa8a0d17ecf0051bf0b27117e332369e6660521a8969574c272d)
    0x1747: v1747 = CALLER 
    0x1748: v1748(0x0) = CONST 
    0x174c: MSTORE v1748(0x0), v1747
    0x174d: v174d(0xd) = CONST 
    0x1750: v1750 = ADD v1638, v174d(0xd)
    0x1751: v1751(0x20) = CONST 
    0x1755: MSTORE v1751(0x20), v1750
    0x1756: v1756(0x40) = CONST 
    0x175a: v175a = SHA3 v1748(0x0), v1756(0x40)
    0x175d: MSTORE v1748(0x0), v50b
    0x175f: MSTORE v1751(0x20), v175a
    0x1763: v1763 = SHA3 v1748(0x0), v1756(0x40)
    0x1764: v1764 = SLOAD v1763
    0x1766: v1766 = MLOAD v1756(0x40)
    0x1769: MSTORE v1766, v1764
    0x176b: v176b = MLOAD v1756(0x40)
    0x176c: v176c(0x30f13748a6589be9202bec03bb7695d7130248949254c600de71e04ad970633c) = CONST 
    0x1790: v1790 = SUB v1766, v176b
    0x1793: v1793 = ADD v1751(0x20), v1790
    0x1795: LOG1 v176b, v1793, v176c(0x30f13748a6589be9202bec03bb7695d7130248949254c600de71e04ad970633c)
    0x179d: JUMP v503(0x26565)

    Begin block 0x26565
    prev=[0x1703], succ=[]
    =================================
    0x26566: STOP 

}

function collect(uint256,bytes32)() public {
    Begin block 0x525
    prev=[], succ=[0x52d, 0x531]
    =================================
    0x526: v526 = CALLVALUE 
    0x528: v528 = ISZERO v526
    0x529: v529(0x531) = CONST 
    0x52c: JUMPI v529(0x531), v528

    Begin block 0x52d
    prev=[0x525], succ=[]
    =================================
    0x52d: v52d(0x0) = CONST 
    0x530: REVERT v52d(0x0), v52d(0x0)

    Begin block 0x531
    prev=[0x525], succ=[0x26586]
    =================================
    0x533: v533(0x26586) = CONST 
    0x536: v536(0x4) = CONST 
    0x538: v538 = CALLDATALOAD v536(0x4)
    0x539: v539(0x24) = CONST 
    0x53b: v53b = CALLDATALOAD v539(0x24)
    0x53c: v53c(0x179e) = CONST 
    0x53f: CALLPRIVATE v53c(0x179e), v53b, v538, v533(0x26586)

    Begin block 0x26586
    prev=[0x531], succ=[]
    =================================
    0x26587: STOP 

}

function ODDS_1()() public {
    Begin block 0x540
    prev=[], succ=[0x548, 0x54c]
    =================================
    0x541: v541 = CALLVALUE 
    0x543: v543 = ISZERO v541
    0x544: v544(0x54c) = CONST 
    0x547: JUMPI v544(0x54c), v543

    Begin block 0x548
    prev=[0x540], succ=[]
    =================================
    0x548: v548(0x0) = CONST 
    0x54b: REVERT v548(0x0), v548(0x0)

    Begin block 0x54c
    prev=[0x540], succ=[0x18ba]
    =================================
    0x54e: v54e(0x265a7) = CONST 
    0x551: v551(0x18ba) = CONST 
    0x554: JUMP v551(0x18ba)

    Begin block 0x18ba
    prev=[0x54c], succ=[0x265a7]
    =================================
    0x18bb: v18bb(0x1) = CONST 
    0x18bd: v18bd = SLOAD v18bb(0x1)
    0x18bf: JUMP v54e(0x265a7)

    Begin block 0x265a7
    prev=[0x18ba], succ=[]
    =================================
    0x265a8: v265a8(0x40) = CONST 
    0x265ab: v265ab = MLOAD v265a8(0x40)
    0x265ae: MSTORE v265ab, v18bd
    0x265af: v265af = MLOAD v265a8(0x40)
    0x265b3: v265b3 = SUB v265ab, v265af
    0x265b4: v265b4(0x20) = CONST 
    0x265b6: v265b6 = ADD v265b4(0x20), v265b3
    0x265b8: RETURN v265af, v265b6

}

function 0x555(v555arg0, v555arg1, v555arg2, v555arg3, v555arg4, v555arg5, v555arg6, v555arg7) private {
    Begin block 0x555
    prev=[], succ=[0x24ca]
    =================================
    0x556: v556(0x55d) = CONST 
    0x559: v559(0x24ca) = CONST 
    0x55c: JUMP v559(0x24ca)

    Begin block 0x24ca
    prev=[0x555], succ=[0x55d]
    =================================
    0x24cb: v24cb(0x180) = CONST 
    0x24ce: v24ce(0x40) = CONST 
    0x24d0: v24d0 = MLOAD v24ce(0x40)
    0x24d3: v24d3 = ADD v24d0, v24cb(0x180)
    0x24d4: v24d4(0x40) = CONST 
    0x24d6: MSTORE v24d4(0x40), v24d3
    0x24d8: v24d8(0x0) = CONST 
    0x24da: v24da(0x1) = CONST 
    0x24dc: v24dc(0xa0) = CONST 
    0x24de: v24de(0x2) = CONST 
    0x24e0: v24e0(0x10000000000000000000000000000000000000000) = EXP v24de(0x2), v24dc(0xa0)
    0x24e1: v24e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v24e0(0x10000000000000000000000000000000000000000), v24da(0x1)
    0x24e2: v24e2(0x0) = AND v24e1(0xffffffffffffffffffffffffffffffffffffffff), v24d8(0x0)
    0x24e4: MSTORE v24d0, v24e2(0x0)
    0x24e5: v24e5(0x20) = CONST 
    0x24e7: v24e7 = ADD v24e5(0x20), v24d0
    0x24e8: v24e8(0x0) = CONST 
    0x24eb: MSTORE v24e7, v24e8(0x0)
    0x24ec: v24ec(0x20) = CONST 
    0x24ee: v24ee = ADD v24ec(0x20), v24e7
    0x24ef: v24ef(0x0) = CONST 
    0x24f2: v24f2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v24ef(0x0)
    0x24f3: v24f3(0x0) = AND v24f2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v24ef(0x0)
    0x24f5: MSTORE v24ee, v24f3(0x0)
    0x24f6: v24f6(0x20) = CONST 
    0x24f8: v24f8 = ADD v24f6(0x20), v24ee
    0x24f9: v24f9(0x0) = CONST 
    0x24fc: MSTORE v24f8, v24f9(0x0)
    0x24fd: v24fd(0x20) = CONST 
    0x24ff: v24ff = ADD v24fd(0x20), v24f8
    0x2500: v2500(0x0) = CONST 
    0x2503: MSTORE v24ff, v2500(0x0)
    0x2504: v2504(0x20) = CONST 
    0x2506: v2506 = ADD v2504(0x20), v24ff
    0x2507: v2507(0x0) = CONST 
    0x250a: MSTORE v2506, v2507(0x0)
    0x250b: v250b(0x20) = CONST 
    0x250d: v250d = ADD v250b(0x20), v2506
    0x250e: v250e(0x0) = CONST 
    0x2511: MSTORE v250d, v250e(0x0)
    0x2512: v2512(0x20) = CONST 
    0x2514: v2514 = ADD v2512(0x20), v250d
    0x2515: v2515(0x0) = CONST 
    0x2518: MSTORE v2514, v2515(0x0)
    0x2519: v2519(0x20) = CONST 
    0x251b: v251b = ADD v2519(0x20), v2514
    0x251c: v251c(0x0) = CONST 
    0x251f: MSTORE v251b, v251c(0x0)
    0x2520: v2520(0x20) = CONST 
    0x2522: v2522 = ADD v2520(0x20), v251b
    0x2523: v2523(0x0) = CONST 
    0x2526: MSTORE v2522, v2523(0x0)
    0x2527: v2527(0x20) = CONST 
    0x2529: v2529 = ADD v2527(0x20), v2522
    0x252a: v252a(0x0) = CONST 
    0x252d: MSTORE v2529, v252a(0x0)
    0x252e: v252e(0x20) = CONST 
    0x2530: v2530 = ADD v252e(0x20), v2529
    0x2531: v2531(0x0) = CONST 
    0x2533: v2533(0x1) = ISZERO v2531(0x0)
    0x2534: v2534(0x0) = ISZERO v2533(0x1)
    0x2536: MSTORE v2530, v2534(0x0)
    0x2539: JUMP v556(0x55d)

    Begin block 0x55d
    prev=[0x24ca], succ=[]
    =================================
    0x55e: v55e(0x1) = CONST 
    0x560: v560(0xa0) = CONST 
    0x562: v562(0x2) = CONST 
    0x564: v564(0x10000000000000000000000000000000000000000) = EXP v562(0x2), v560(0xa0)
    0x565: v565(0xffffffffffffffffffffffffffffffffffffffff) = SUB v564(0x10000000000000000000000000000000000000000), v55e(0x1)
    0x568: v568 = AND v565(0xffffffffffffffffffffffffffffffffffffffff), v555arg6
    0x56a: MSTORE v24d0, v568
    0x56b: v56b(0x20) = CONST 
    0x56f: v56f = ADD v24d0, v56b(0x20)
    0x572: MSTORE v56f, v555arg5
    0x573: v573(0x40) = CONST 
    0x577: v577 = ADD v24d0, v573(0x40)
    0x57a: MSTORE v577, v555arg4
    0x57b: v57b = TIMESTAMP 
    0x57d: v57d = ADD v555arg3, v57b
    0x57e: v57e(0x60) = CONST 
    0x582: v582 = ADD v24d0, v57e(0x60)
    0x585: MSTORE v582, v57d
    0x588: v588 = ADD v555arg2, v57d
    0x589: v589(0x80) = CONST 
    0x58d: v58d = ADD v24d0, v589(0x80)
    0x590: MSTORE v58d, v588
    0x593: v593 = ADD v555arg1, v588
    0x594: v594(0xa0) = CONST 
    0x598: v598 = ADD v24d0, v594(0xa0)
    0x59b: MSTORE v598, v593
    0x59c: v59c(0x1) = CONST 
    0x59e: v59e(0xc0) = CONST 
    0x5a1: v5a1 = ADD v24d0, v59e(0xc0)
    0x5a4: MSTORE v5a1, v59c(0x1)
    0x5a5: v5a5(0x4) = CONST 
    0x5a8: v5a8 = SLOAD v5a5(0x4)
    0x5ab: v5ab = ADD v5a8, v59c(0x1)
    0x5ad: SSTORE v5a5(0x4), v5ab
    0x5ae: v5ae(0x0) = CONST 
    0x5b2: MSTORE v5ae(0x0), v5a5(0x4)
    0x5b4: v5b4 = MLOAD v24d0
    0x5b5: v5b5(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19b) = CONST 
    0x5d6: v5d6(0x10) = CONST 
    0x5da: v5da = MUL v5a8, v5d6(0x10)
    0x5dd: v5dd = ADD v5da, v5b5(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19b)
    0x5df: v5df = SLOAD v5dd
    0x5e0: v5e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f5: v5f5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v5e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f6: v5f6 = AND v5f5(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v5df
    0x5fa: v5fa = AND v565(0xffffffffffffffffffffffffffffffffffffffff), v5b4
    0x5fb: v5fb = OR v5fa, v5f6
    0x5fe: SSTORE v5dd, v5fb
    0x600: v600 = MLOAD v56f
    0x601: v601(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19c) = CONST 
    0x623: v623 = ADD v5da, v601(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19c)
    0x624: SSTORE v623, v600
    0x626: v626 = MLOAD v577
    0x627: v627(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19d) = CONST 
    0x649: v649 = ADD v5da, v627(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19d)
    0x64a: SSTORE v649, v626
    0x64c: v64c = MLOAD v582
    0x64d: v64d(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19e) = CONST 
    0x66f: v66f = ADD v5da, v64d(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19e)
    0x672: SSTORE v66f, v64c
    0x674: v674 = MLOAD v58d
    0x675: v675(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19f) = CONST 
    0x697: v697 = ADD v5da, v675(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd19f)
    0x69a: SSTORE v697, v674
    0x69c: v69c = MLOAD v598
    0x69d: v69d(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a0) = CONST 
    0x6bf: v6bf = ADD v5da, v69d(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a0)
    0x6c2: SSTORE v6bf, v69c
    0x6c4: v6c4 = MLOAD v5a1
    0x6c5: v6c5(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a1) = CONST 
    0x6e7: v6e7 = ADD v5da, v6c5(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a1)
    0x6e8: SSTORE v6e7, v6c4
    0x6e9: v6e9(0xe0) = CONST 
    0x6ec: v6ec = ADD v24d0, v6e9(0xe0)
    0x6ed: v6ed = MLOAD v6ec
    0x6ee: v6ee(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a2) = CONST 
    0x710: v710 = ADD v5da, v6ee(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a2)
    0x711: SSTORE v710, v6ed
    0x712: v712(0x100) = CONST 
    0x716: v716 = ADD v24d0, v712(0x100)
    0x717: v717 = MLOAD v716
    0x718: v718(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a3) = CONST 
    0x73a: v73a = ADD v5da, v718(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a3)
    0x73b: SSTORE v73a, v717
    0x73c: v73c(0x120) = CONST 
    0x740: v740 = ADD v24d0, v73c(0x120)
    0x741: v741 = MLOAD v740
    0x742: v742(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a4) = CONST 
    0x764: v764 = ADD v5da, v742(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a4)
    0x765: SSTORE v764, v741
    0x766: v766(0x140) = CONST 
    0x76a: v76a = ADD v24d0, v766(0x140)
    0x76b: v76b = MLOAD v76a
    0x76c: v76c(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a5) = CONST 
    0x78e: v78e = ADD v5da, v76c(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a5)
    0x78f: SSTORE v78e, v76b
    0x790: v790(0x160) = CONST 
    0x794: v794 = ADD v24d0, v790(0x160)
    0x795: v795 = MLOAD v794
    0x796: v796(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a6) = CONST 
    0x7b9: v7b9 = ADD v5da, v796(0x8a35acfbc15ff81a39ae7d344fd709f28e8600b4aa8c65c6b64bfe7fe36bd1a6)
    0x7bb: v7bb = SLOAD v7b9
    0x7bc: v7bc(0xff) = CONST 
    0x7be: v7be(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v7bc(0xff)
    0x7bf: v7bf = AND v7be(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v7bb
    0x7c1: v7c1 = ISZERO v795
    0x7c2: v7c2 = ISZERO v7c1
    0x7c6: v7c6 = OR v7c2, v7bf
    0x7c9: SSTORE v7b9, v7c6
    0x7cb: v7cb = SLOAD v5a5(0x4)
    0x7cd: v7cd = MLOAD v573(0x40)
    0x7ce: v7ce(0x0) = CONST 
    0x7d0: v7d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v7ce(0x0)
    0x7d4: v7d4 = ADD v7d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v7cb
    0x7d6: MSTORE v7cd, v7d4
    0x7d9: v7d9 = ADD v7cd, v56b(0x20)
    0x7da: MSTORE v7d9, v64c
    0x7dd: v7dd = ADD v573(0x40), v7cd
    0x7e1: MSTORE v7dd, v674
    0x7e4: v7e4 = ADD v7cd, v57e(0x60)
    0x7e8: MSTORE v7e4, v69c
    0x7eb: v7eb = ADD v7cd, v589(0x80)
    0x7ee: MSTORE v7eb, v555arg0
    0x7f0: v7f0 = MLOAD v573(0x40)
    0x7f1: v7f1(0xaa5c0a6819295b2492061903684215eee9e29438fc72c1bd7d1805aee6f9036d) = CONST 
    0x816: v816 = SUB v7cd, v7f0
    0x819: v819 = ADD v594(0xa0), v816
    0x81b: LOG1 v7f0, v819, v7f1(0xaa5c0a6819295b2492061903684215eee9e29438fc72c1bd7d1805aee6f9036d)
    0x824: RETURNPRIVATE v555arg7

}

function 0x82b(v82barg0, v82barg1, v82barg2, v82barg3, v82barg4) private {
    Begin block 0x82b
    prev=[], succ=[0x838]
    =================================
    0x82c: v82c(0x838) = CONST 
    0x832: v832 = CALLER 
    0x834: v834(0x18c0) = CONST 
    0x837: CALLPRIVATE v834(0x18c0), v82barg0, v832, v82barg1, v82barg2, v82barg3, v82c(0x838)

    Begin block 0x838
    prev=[0x82b], succ=[]
    =================================
    0x83d: RETURNPRIVATE v82barg4

}

function 0x95a(v95aarg0, v95aarg1, v95aarg2, v95aarg3) private {
    Begin block 0x95a
    prev=[], succ=[0x96d, 0x971]
    =================================
    0x95b: v95b(0x5) = CONST 
    0x95d: v95d = SLOAD v95b(0x5)
    0x95e: v95e(0x1) = CONST 
    0x960: v960(0xa0) = CONST 
    0x962: v962(0x2) = CONST 
    0x964: v964(0x10000000000000000000000000000000000000000) = EXP v962(0x2), v960(0xa0)
    0x965: v965(0xffffffffffffffffffffffffffffffffffffffff) = SUB v964(0x10000000000000000000000000000000000000000), v95e(0x1)
    0x966: v966 = AND v965(0xffffffffffffffffffffffffffffffffffffffff), v95d
    0x967: v967 = CALLER 
    0x968: v968 = EQ v967, v966
    0x969: v969(0x971) = CONST 
    0x96c: JUMPI v969(0x971), v968

    Begin block 0x96d
    prev=[0x95a], succ=[]
    =================================
    0x96d: v96d(0x0) = CONST 
    0x970: REVERT v96d(0x0), v96d(0x0)

    Begin block 0x971
    prev=[0x95a], succ=[0x265d8]
    =================================
    0x972: v972(0x265d8) = CONST 
    0x978: v978(0x19e9) = CONST 
    0x97b: CALLPRIVATE v978(0x19e9), v95aarg0, v95aarg1, v95aarg2, v972(0x265d8)

    Begin block 0x265d8
    prev=[0x971], succ=[]
    =================================
    0x265dc: RETURNPRIVATE v95aarg3

}

function 0xcb8(vcb8arg0, vcb8arg1, vcb8arg2, vcb8arg3, vcb8arg4, vcb8arg5, vcb8arg6, vcb8arg7) private {
    Begin block 0xcb8
    prev=[], succ=[0xccb, 0xccf]
    =================================
    0xcb9: vcb9(0x5) = CONST 
    0xcbb: vcbb = SLOAD vcb9(0x5)
    0xcbc: vcbc(0x1) = CONST 
    0xcbe: vcbe(0xa0) = CONST 
    0xcc0: vcc0(0x2) = CONST 
    0xcc2: vcc2(0x10000000000000000000000000000000000000000) = EXP vcc0(0x2), vcbe(0xa0)
    0xcc3: vcc3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc2(0x10000000000000000000000000000000000000000), vcbc(0x1)
    0xcc4: vcc4 = AND vcc3(0xffffffffffffffffffffffffffffffffffffffff), vcbb
    0xcc5: vcc5 = CALLER 
    0xcc6: vcc6 = EQ vcc5, vcc4
    0xcc7: vcc7(0xccf) = CONST 
    0xcca: JUMPI vcc7(0xccf), vcc6

    Begin block 0xccb
    prev=[0xcb8], succ=[]
    =================================
    0xccb: vccb(0x0) = CONST 
    0xcce: REVERT vccb(0x0), vccb(0x0)

    Begin block 0xccf
    prev=[0xcb8], succ=[0x265fc]
    =================================
    0xcd0: vcd0(0x1) = CONST 
    0xcd2: vcd2(0xa0) = CONST 
    0xcd4: vcd4(0x2) = CONST 
    0xcd6: vcd6(0x10000000000000000000000000000000000000000) = EXP vcd4(0x2), vcd2(0xa0)
    0xcd7: vcd7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcd6(0x10000000000000000000000000000000000000000), vcd0(0x1)
    0xcd9: vcd9 = AND vcb8arg4, vcd7(0xffffffffffffffffffffffffffffffffffffffff)
    0xcda: vcda(0x0) = CONST 
    0xcde: MSTORE vcda(0x0), vcd9
    0xcdf: vcdf(0x7) = CONST 
    0xce1: vce1(0x20) = CONST 
    0xce5: MSTORE vce1(0x20), vcdf(0x7)
    0xce6: vce6(0x40) = CONST 
    0xcea: vcea = SHA3 vcda(0x0), vce6(0x40)
    0xced: SSTORE vcea, vcb8arg6
    0xcee: vcee(0x1) = CONST 
    0xcf2: vcf2 = ADD vcea, vcee(0x1)
    0xcf5: SSTORE vcf2, vcb8arg5
    0xcf8: MSTORE vcda(0x0), vcb8arg3
    0xcf9: vcf9(0x3) = CONST 
    0xcfc: vcfc = ADD vcea, vcf9(0x3)
    0xcfe: MSTORE vce1(0x20), vcfc
    0xd01: vd01 = SHA3 vcda(0x0), vce6(0x40)
    0xd03: vd03 = SLOAD vd01
    0xd04: vd04 = CALLVALUE 
    0xd07: vd07 = ADD vd04, vd03
    0xd0a: SSTORE vd01, vd07
    0xd0d: MSTORE vcda(0x0), vcb8arg6
    0xd0e: vd0e(0x4) = CONST 
    0xd11: vd11 = ADD vcea, vd0e(0x4)
    0xd13: MSTORE vce1(0x20), vd11
    0xd16: vd16 = SHA3 vcda(0x0), vce6(0x40)
    0xd18: vd18 = SLOAD vd16
    0xd1b: vd1b = ADD vd04, vd18
    0xd1e: SSTORE vd16, vd1b
    0xd22: MSTORE vcda(0x0), vcd9
    0xd23: MSTORE vce1(0x20), vcdf(0x7)
    0xd24: vd24(0x2) = CONST 
    0xd28: vd28 = ADD vcea, vd24(0x2)
    0xd2a: vd2a = SLOAD vd28
    0xd2b: vd2b(0xff) = CONST 
    0xd2d: vd2d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vd2b(0xff)
    0xd2e: vd2e = AND vd2d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vd2a
    0xd31: vd31 = OR vcee(0x1), vd2e
    0xd33: SSTORE vd28, vd31
    0xd34: vd34(0x265fc) = CONST 
    0xd3e: vd3e(0x1cb2) = CONST 
    0xd41: CALLPRIVATE vd3e(0x1cb2), vcb8arg0, vcb8arg1, vcb8arg2, vcb8arg3, vcb8arg4, vcb8arg5, vcb8arg6, vd34(0x265fc)

    Begin block 0x265fc
    prev=[0xccf], succ=[]
    =================================
    0x26604: RETURNPRIVATE vcb8arg7

}

function 0xd4b(vd4barg0, vd4barg1, vd4barg2, vd4barg3, vd4barg4, vd4barg5, vd4barg6, vd4barg7) private {
    Begin block 0xd4b
    prev=[], succ=[0xd5e, 0xd62]
    =================================
    0xd4c: vd4c(0x5) = CONST 
    0xd4e: vd4e = SLOAD vd4c(0x5)
    0xd4f: vd4f(0x1) = CONST 
    0xd51: vd51(0xa0) = CONST 
    0xd53: vd53(0x2) = CONST 
    0xd55: vd55(0x10000000000000000000000000000000000000000) = EXP vd53(0x2), vd51(0xa0)
    0xd56: vd56(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd55(0x10000000000000000000000000000000000000000), vd4f(0x1)
    0xd57: vd57 = AND vd56(0xffffffffffffffffffffffffffffffffffffffff), vd4e
    0xd58: vd58 = CALLER 
    0xd59: vd59 = EQ vd58, vd57
    0xd5a: vd5a(0xd62) = CONST 
    0xd5d: JUMPI vd5a(0xd62), vd59

    Begin block 0xd5e
    prev=[0xd4b], succ=[]
    =================================
    0xd5e: vd5e(0x0) = CONST 
    0xd61: REVERT vd5e(0x0), vd5e(0x0)

    Begin block 0xd62
    prev=[0xd4b], succ=[0x26624]
    =================================
    0xd63: vd63(0x26624) = CONST 
    0xd6d: vd6d(0x555) = CONST 
    0xd70: CALLPRIVATE vd6d(0x555), vd4barg0, vd4barg1, vd4barg2, vd4barg3, vd4barg4, vd4barg5, vd4barg6, vd63(0x26624)

    Begin block 0x26624
    prev=[0xd62], succ=[]
    =================================
    0x2662c: RETURNPRIVATE vd4barg7

}

function 0xd71(vd71arg0, vd71arg1, vd71arg2, vd71arg3) private {
    Begin block 0xd71
    prev=[], succ=[0xd84, 0xd88]
    =================================
    0xd72: vd72(0x5) = CONST 
    0xd74: vd74 = SLOAD vd72(0x5)
    0xd75: vd75(0x1) = CONST 
    0xd77: vd77(0xa0) = CONST 
    0xd79: vd79(0x2) = CONST 
    0xd7b: vd7b(0x10000000000000000000000000000000000000000) = EXP vd79(0x2), vd77(0xa0)
    0xd7c: vd7c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd7b(0x10000000000000000000000000000000000000000), vd75(0x1)
    0xd7d: vd7d = AND vd7c(0xffffffffffffffffffffffffffffffffffffffff), vd74
    0xd7e: vd7e = CALLER 
    0xd7f: vd7f = EQ vd7e, vd7d
    0xd80: vd80(0xd88) = CONST 
    0xd83: JUMPI vd80(0xd88), vd7f

    Begin block 0xd84
    prev=[0xd71], succ=[]
    =================================
    0xd84: vd84(0x0) = CONST 
    0xd87: REVERT vd84(0x0), vd84(0x0)

    Begin block 0xd88
    prev=[0xd71], succ=[0xdaa, 0xdca]
    =================================
    0xd89: vd89(0x1) = CONST 
    0xd8b: vd8b(0xa0) = CONST 
    0xd8d: vd8d(0x2) = CONST 
    0xd8f: vd8f(0x10000000000000000000000000000000000000000) = EXP vd8d(0x2), vd8b(0xa0)
    0xd90: vd90(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd8f(0x10000000000000000000000000000000000000000), vd89(0x1)
    0xd92: vd92 = AND vd71arg1, vd90(0xffffffffffffffffffffffffffffffffffffffff)
    0xd93: vd93(0x0) = CONST 
    0xd97: MSTORE vd93(0x0), vd92
    0xd98: vd98(0x7) = CONST 
    0xd9a: vd9a(0x20) = CONST 
    0xd9c: MSTORE vd9a(0x20), vd98(0x7)
    0xd9d: vd9d(0x40) = CONST 
    0xda0: vda0 = SHA3 vd93(0x0), vd9d(0x40)
    0xda1: vda1 = SLOAD vda0
    0xda3: vda3 = EQ vd71arg2, vda1
    0xda5: vda5 = ISZERO vda3
    0xda6: vda6(0xdca) = CONST 
    0xda9: JUMPI vda6(0xdca), vda5

    Begin block 0xdaa
    prev=[0xd88], succ=[0xdca]
    =================================
    0xdab: vdab(0x1) = CONST 
    0xdad: vdad(0xa0) = CONST 
    0xdaf: vdaf(0x2) = CONST 
    0xdb1: vdb1(0x10000000000000000000000000000000000000000) = EXP vdaf(0x2), vdad(0xa0)
    0xdb2: vdb2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb1(0x10000000000000000000000000000000000000000), vdab(0x1)
    0xdb4: vdb4 = AND vd71arg1, vdb2(0xffffffffffffffffffffffffffffffffffffffff)
    0xdb5: vdb5(0x0) = CONST 
    0xdb9: MSTORE vdb5(0x0), vdb4
    0xdba: vdba(0x7) = CONST 
    0xdbc: vdbc(0x20) = CONST 
    0xdbe: MSTORE vdbc(0x20), vdba(0x7)
    0xdbf: vdbf(0x40) = CONST 
    0xdc2: vdc2 = SHA3 vdb5(0x0), vdbf(0x40)
    0xdc3: vdc3(0x2) = CONST 
    0xdc5: vdc5 = ADD vdc3(0x2), vdc2
    0xdc6: vdc6 = SLOAD vdc5
    0xdc7: vdc7(0xff) = CONST 
    0xdc9: vdc9 = AND vdc7(0xff), vdc6
    0x7ce4: v7ce4(0xdca) = CONST 
    0x7d04: JUMP v7ce4(0xdca)

    Begin block 0xdca
    prev=[0xd88, 0xdaa], succ=[0xdd1, 0xdd5]
    =================================
    0xdca_0x0: vdca_0 = PHI vda3, vdc9
    0xdcb: vdcb = ISZERO vdca_0
    0xdcc: vdcc = ISZERO vdcb
    0xdcd: vdcd(0xdd5) = CONST 
    0xdd0: JUMPI vdcd(0xdd5), vdcc

    Begin block 0xdd1
    prev=[0xdca], succ=[]
    =================================
    0xdd1: vdd1(0x0) = CONST 
    0xdd4: REVERT vdd1(0x0), vdd1(0x0)

    Begin block 0xdd5
    prev=[0xdca], succ=[0x2664c]
    =================================
    0xdd6: vdd6(0x2664c) = CONST 
    0xddc: vddc(0x22fb) = CONST 
    0xddf: CALLPRIVATE vddc(0x22fb), vd71arg0, vd71arg1, vd71arg2, vdd6(0x2664c)

    Begin block 0x2664c
    prev=[0xdd5], succ=[]
    =================================
    0x26650: RETURNPRIVATE vd71arg3

}

