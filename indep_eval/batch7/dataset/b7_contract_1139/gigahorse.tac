// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1139
// Public functions (7):
//   fallback()  [0x00000000]
//   getResult(uint256,uint256)  [0x949f80c5]
//   makeRandomResult(uint256,uint256,uint256,uint256)  [0x9732b33a]
//   master()  [0xee97f7f3]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   unpause()  [0x3f4ba83a]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
// Access-guarded functions (3):
//   makeRandomResult(uint256,uint256,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   pause() guarded by stor0x0_0_19 [owner/access-guarded]
//   unpause() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xb942]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x7342: v7342(0xb942) = CONST 
    0x7362: JUMPI v7342(0xb942), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xc342]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x3f4ba83a) = CONST 
    0x3b: v3b = EQ v34, v35(0x3f4ba83a)
    0x7d42: v7d42(0xc342) = CONST 
    0x7d62: JUMPI v7d42(0xc342), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0xcd42]
    =================================
    0x41: v41(0x5c975abb) = CONST 
    0x46: v46 = EQ v41(0x5c975abb), v34
    0x8742: v8742(0xcd42) = CONST 
    0x8762: JUMPI v8742(0xcd42), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xd742]
    =================================
    0x4c: v4c(0x8456cb59) = CONST 
    0x51: v51 = EQ v4c(0x8456cb59), v34
    0x9142: v9142(0xd742) = CONST 
    0x9162: JUMPI v9142(0xd742), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xe142]
    =================================
    0x57: v57(0x949f80c5) = CONST 
    0x5c: v5c = EQ v57(0x949f80c5), v34
    0x9b42: v9b42(0xe142) = CONST 
    0x9b62: JUMPI v9b42(0xe142), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0xeb42]
    =================================
    0x62: v62(0x9732b33a) = CONST 
    0x67: v67 = EQ v62(0x9732b33a), v34
    0xa542: va542(0xeb42) = CONST 
    0xa562: JUMPI va542(0xeb42), v67

    Begin block 0x6c
    prev=[0x61], succ=[0xb942, 0xf542]
    =================================
    0x6d: v6d(0xee97f7f3) = CONST 
    0x72: v72 = EQ v6d(0xee97f7f3), v34
    0xaf42: vaf42(0xf542) = CONST 
    0xaf62: JUMPI vaf42(0xf542), v72

    Begin block 0xb942
    prev=[0x0, 0x6c], succ=[]
    =================================
    0xb962: vb962(0x77) = CONST 
    0xb982: CALLPRIVATE vb962(0x77)

    Begin block 0xf542
    prev=[0x6c], succ=[]
    =================================
    0xf562: vf562(0x11f) = CONST 
    0xf582: CALLPRIVATE vf562(0x11f)

    Begin block 0xeb42
    prev=[0x61], succ=[]
    =================================
    0xeb62: veb62(0xfe) = CONST 
    0xeb82: CALLPRIVATE veb62(0xfe)

    Begin block 0xe142
    prev=[0x56], succ=[]
    =================================
    0xe162: ve162(0xd1) = CONST 
    0xe182: CALLPRIVATE ve162(0xd1)

    Begin block 0xd742
    prev=[0x4b], succ=[]
    =================================
    0xd762: vd762(0xbc) = CONST 
    0xd782: CALLPRIVATE vd762(0xbc)

    Begin block 0xcd42
    prev=[0x40], succ=[]
    =================================
    0xcd62: vcd62(0x93) = CONST 
    0xcd82: CALLPRIVATE vcd62(0x93)

    Begin block 0xc342
    prev=[0xd], succ=[]
    =================================
    0xc362: vc362(0x7c) = CONST 
    0xc382: CALLPRIVATE vc362(0x7c)

}

function master()() public {
    Begin block 0x11f
    prev=[], succ=[0x127, 0x12b]
    =================================
    0x120: v120 = CALLVALUE 
    0x122: v122 = ISZERO v120
    0x123: v123(0x12b) = CONST 
    0x126: JUMPI v123(0x12b), v122

    Begin block 0x127
    prev=[0x11f], succ=[]
    =================================
    0x127: v127(0x0) = CONST 
    0x12a: REVERT v127(0x0), v127(0x0)

    Begin block 0x12b
    prev=[0x11f], succ=[0x3aa]
    =================================
    0x12d: v12d(0x134) = CONST 
    0x130: v130(0x3aa) = CONST 
    0x133: JUMP v130(0x3aa)

    Begin block 0x3aa
    prev=[0x12b], succ=[0x134]
    =================================
    0x3ab: v3ab(0x0) = CONST 
    0x3ad: v3ad = SLOAD v3ab(0x0)
    0x3ae: v3ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c3: v3c3 = AND v3ae(0xffffffffffffffffffffffffffffffffffffffff), v3ad
    0x3c5: JUMP v12d(0x134)

    Begin block 0x134
    prev=[0x3aa], succ=[]
    =================================
    0x135: v135(0x40) = CONST 
    0x138: v138 = MLOAD v135(0x40)
    0x139: v139(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x150: v150 = AND v3c3, v139(0xffffffffffffffffffffffffffffffffffffffff)
    0x152: MSTORE v138, v150
    0x153: v153 = MLOAD v135(0x40)
    0x157: v157 = SUB v138, v153
    0x158: v158(0x20) = CONST 
    0x15a: v15a = ADD v158(0x20), v157
    0x15c: RETURN v153, v15a

}

function 0x3c6(v3c6arg0, v3c6arg1, v3c6arg2) private {
    Begin block 0x3c6
    prev=[], succ=[0x3d2, 0x3d6]
    =================================
    0x3c9: v3c9 = ADD v3c6arg0, v3c6arg1
    0x3cc: v3cc = LT v3c9, v3c6arg1
    0x3cd: v3cd = ISZERO v3cc
    0x3ce: v3ce(0x3d6) = CONST 
    0x3d1: JUMPI v3ce(0x3d6), v3cd

    Begin block 0x3d2
    prev=[0x3c6], succ=[]
    =================================
    0x3d2: v3d2(0x0) = CONST 
    0x3d5: REVERT v3d2(0x0), v3d2(0x0)

    Begin block 0x3d6
    prev=[0x3c6], succ=[]
    =================================
    0x3db: RETURNPRIVATE v3c6arg2, v3c9

}

function fallback()() public {
    Begin block 0x77
    prev=[], succ=[]
    =================================
    0x78: v78(0x0) = CONST 
    0x7b: REVERT v78(0x0), v78(0x0)

}

function unpause()() public {
    Begin block 0x7c
    prev=[], succ=[0x84, 0x88]
    =================================
    0x7d: v7d = CALLVALUE 
    0x7f: v7f = ISZERO v7d
    0x80: v80(0x88) = CONST 
    0x83: JUMPI v80(0x88), v7f

    Begin block 0x84
    prev=[0x7c], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

    Begin block 0x88
    prev=[0x7c], succ=[0x15d]
    =================================
    0x8a: v8a(0x3888) = CONST 
    0x8d: v8d(0x15d) = CONST 
    0x90: JUMP v8d(0x15d)

    Begin block 0x15d
    prev=[0x88], succ=[0x16a, 0x16e]
    =================================
    0x15e: v15e(0x2) = CONST 
    0x160: v160 = SLOAD v15e(0x2)
    0x161: v161(0xff) = CONST 
    0x163: v163 = AND v161(0xff), v160
    0x164: v164 = ISZERO v163
    0x165: v165 = ISZERO v164
    0x166: v166(0x16e) = CONST 
    0x169: JUMPI v166(0x16e), v165

    Begin block 0x16a
    prev=[0x15d], succ=[]
    =================================
    0x16a: v16a(0x0) = CONST 
    0x16d: REVERT v16a(0x0), v16a(0x0)

    Begin block 0x16e
    prev=[0x15d], succ=[0x18e, 0x192]
    =================================
    0x16f: v16f(0x0) = CONST 
    0x171: v171 = SLOAD v16f(0x0)
    0x172: v172(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187: v187 = AND v172(0xffffffffffffffffffffffffffffffffffffffff), v171
    0x188: v188 = CALLER 
    0x189: v189 = EQ v188, v187
    0x18a: v18a(0x192) = CONST 
    0x18d: JUMPI v18a(0x192), v189

    Begin block 0x18e
    prev=[0x16e], succ=[]
    =================================
    0x18e: v18e(0x0) = CONST 
    0x191: REVERT v18e(0x0), v18e(0x0)

    Begin block 0x192
    prev=[0x16e], succ=[0x3888]
    =================================
    0x193: v193(0x2) = CONST 
    0x196: v196 = SLOAD v193(0x2)
    0x197: v197(0xff) = CONST 
    0x199: v199(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v197(0xff)
    0x19a: v19a = AND v199(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v196
    0x19c: SSTORE v193(0x2), v19a
    0x19d: JUMP v8a(0x3888)

    Begin block 0x3888
    prev=[0x192], succ=[]
    =================================
    0x3889: STOP 

}

function paused()() public {
    Begin block 0x93
    prev=[], succ=[0x9b, 0x9f]
    =================================
    0x94: v94 = CALLVALUE 
    0x96: v96 = ISZERO v94
    0x97: v97(0x9f) = CONST 
    0x9a: JUMPI v97(0x9f), v96

    Begin block 0x9b
    prev=[0x93], succ=[]
    =================================
    0x9b: v9b(0x0) = CONST 
    0x9e: REVERT v9b(0x0), v9b(0x0)

    Begin block 0x9f
    prev=[0x93], succ=[0x19e]
    =================================
    0xa1: va1(0x38a9) = CONST 
    0xa4: va4(0x19e) = CONST 
    0xa7: JUMP va4(0x19e)

    Begin block 0x19e
    prev=[0x9f], succ=[0x38a9]
    =================================
    0x19f: v19f(0x2) = CONST 
    0x1a1: v1a1 = SLOAD v19f(0x2)
    0x1a2: v1a2(0xff) = CONST 
    0x1a4: v1a4 = AND v1a2(0xff), v1a1
    0x1a6: JUMP va1(0x38a9)

    Begin block 0x38a9
    prev=[0x19e], succ=[]
    =================================
    0x38aa: v38aa(0x40) = CONST 
    0x38ad: v38ad = MLOAD v38aa(0x40)
    0x38af: v38af = ISZERO v1a4
    0x38b0: v38b0 = ISZERO v38af
    0x38b2: MSTORE v38ad, v38b0
    0x38b3: v38b3 = MLOAD v38aa(0x40)
    0x38b7: v38b7 = SUB v38ad, v38b3
    0x38b8: v38b8(0x20) = CONST 
    0x38ba: v38ba = ADD v38b8(0x20), v38b7
    0x38bc: RETURN v38b3, v38ba

}

function pause()() public {
    Begin block 0xbc
    prev=[], succ=[0xc4, 0xc8]
    =================================
    0xbd: vbd = CALLVALUE 
    0xbf: vbf = ISZERO vbd
    0xc0: vc0(0xc8) = CONST 
    0xc3: JUMPI vc0(0xc8), vbf

    Begin block 0xc4
    prev=[0xbc], succ=[]
    =================================
    0xc4: vc4(0x0) = CONST 
    0xc7: REVERT vc4(0x0), vc4(0x0)

    Begin block 0xc8
    prev=[0xbc], succ=[0x1a7]
    =================================
    0xca: vca(0x38dc) = CONST 
    0xcd: vcd(0x1a7) = CONST 
    0xd0: JUMP vcd(0x1a7)

    Begin block 0x1a7
    prev=[0xc8], succ=[0x1b3, 0x1b7]
    =================================
    0x1a8: v1a8(0x2) = CONST 
    0x1aa: v1aa = SLOAD v1a8(0x2)
    0x1ab: v1ab(0xff) = CONST 
    0x1ad: v1ad = AND v1ab(0xff), v1aa
    0x1ae: v1ae = ISZERO v1ad
    0x1af: v1af(0x1b7) = CONST 
    0x1b2: JUMPI v1af(0x1b7), v1ae

    Begin block 0x1b3
    prev=[0x1a7], succ=[]
    =================================
    0x1b3: v1b3(0x0) = CONST 
    0x1b6: REVERT v1b3(0x0), v1b3(0x0)

    Begin block 0x1b7
    prev=[0x1a7], succ=[0x1d7, 0x1db]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1ba: v1ba = SLOAD v1b8(0x0)
    0x1bb: v1bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d0: v1d0 = AND v1bb(0xffffffffffffffffffffffffffffffffffffffff), v1ba
    0x1d1: v1d1 = CALLER 
    0x1d2: v1d2 = EQ v1d1, v1d0
    0x1d3: v1d3(0x1db) = CONST 
    0x1d6: JUMPI v1d3(0x1db), v1d2

    Begin block 0x1d7
    prev=[0x1b7], succ=[]
    =================================
    0x1d7: v1d7(0x0) = CONST 
    0x1da: REVERT v1d7(0x0), v1d7(0x0)

    Begin block 0x1db
    prev=[0x1b7], succ=[0x38dc]
    =================================
    0x1dc: v1dc(0x2) = CONST 
    0x1df: v1df = SLOAD v1dc(0x2)
    0x1e0: v1e0(0xff) = CONST 
    0x1e2: v1e2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1e0(0xff)
    0x1e3: v1e3 = AND v1e2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1df
    0x1e4: v1e4(0x1) = CONST 
    0x1e6: v1e6 = OR v1e4(0x1), v1e3
    0x1e8: SSTORE v1dc(0x2), v1e6
    0x1e9: JUMP vca(0x38dc)

    Begin block 0x38dc
    prev=[0x1db], succ=[]
    =================================
    0x38dd: STOP 

}

function getResult(uint256,uint256)() public {
    Begin block 0xd1
    prev=[], succ=[0xd9, 0xdd]
    =================================
    0xd2: vd2 = CALLVALUE 
    0xd4: vd4 = ISZERO vd2
    0xd5: vd5(0xdd) = CONST 
    0xd8: JUMPI vd5(0xdd), vd4

    Begin block 0xd9
    prev=[0xd1], succ=[]
    =================================
    0xd9: vd9(0x0) = CONST 
    0xdc: REVERT vd9(0x0), vd9(0x0)

    Begin block 0xdd
    prev=[0xd1], succ=[0x1ea]
    =================================
    0xdf: vdf(0xec) = CONST 
    0xe2: ve2(0x4) = CONST 
    0xe4: ve4 = CALLDATALOAD ve2(0x4)
    0xe5: ve5(0x24) = CONST 
    0xe7: ve7 = CALLDATALOAD ve5(0x24)
    0xe8: ve8(0x1ea) = CONST 
    0xeb: JUMP ve8(0x1ea)

    Begin block 0x1ea
    prev=[0xdd], succ=[0x1f4, 0x1f8]
    =================================
    0x1eb: v1eb(0x0) = CONST 
    0x1ef: v1ef = GT ve4, v1eb(0x0)
    0x1f0: v1f0(0x1f8) = CONST 
    0x1f3: JUMPI v1f0(0x1f8), v1ef

    Begin block 0x1f4
    prev=[0x1ea], succ=[]
    =================================
    0x1f4: v1f4(0x0) = CONST 
    0x1f7: REVERT v1f4(0x0), v1f4(0x0)

    Begin block 0x1f8
    prev=[0x1ea], succ=[0x201, 0x205]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: v1fc = GT ve7, v1f9(0x0)
    0x1fd: v1fd(0x205) = CONST 
    0x200: JUMPI v1fd(0x205), v1fc

    Begin block 0x201
    prev=[0x1f8], succ=[]
    =================================
    0x201: v201(0x0) = CONST 
    0x204: REVERT v201(0x0), v201(0x0)

    Begin block 0x205
    prev=[0x1f8], succ=[0x225, 0x229]
    =================================
    0x206: v206(0x0) = CONST 
    0x20a: MSTORE v206(0x0), ve4
    0x20b: v20b(0x1) = CONST 
    0x20d: v20d(0x20) = CONST 
    0x211: MSTORE v20d(0x20), v20b(0x1)
    0x212: v212(0x40) = CONST 
    0x216: v216 = SHA3 v206(0x0), v212(0x40)
    0x219: MSTORE v206(0x0), ve7
    0x21c: MSTORE v20d(0x20), v216
    0x21e: v21e = SHA3 v206(0x0), v212(0x40)
    0x21f: v21f = SLOAD v21e
    0x220: v220 = GT v21f, v206(0x0)
    0x221: v221(0x229) = CONST 
    0x224: JUMPI v221(0x229), v220

    Begin block 0x225
    prev=[0x205], succ=[]
    =================================
    0x225: v225(0x0) = CONST 
    0x228: REVERT v225(0x0), v225(0x0)

    Begin block 0x229
    prev=[0x205], succ=[0xec]
    =================================
    0x22b: v22b(0x0) = CONST 
    0x22f: MSTORE v22b(0x0), ve4
    0x230: v230(0x1) = CONST 
    0x232: v232(0x20) = CONST 
    0x236: MSTORE v232(0x20), v230(0x1)
    0x237: v237(0x40) = CONST 
    0x23b: v23b = SHA3 v22b(0x0), v237(0x40)
    0x23e: MSTORE v22b(0x0), ve7
    0x241: MSTORE v232(0x20), v23b
    0x243: v243 = SHA3 v22b(0x0), v237(0x40)
    0x244: v244 = SLOAD v243
    0x246: JUMP vdf(0xec)

    Begin block 0xec
    prev=[0x229], succ=[]
    =================================
    0xed: ved(0x40) = CONST 
    0xf0: vf0 = MLOAD ved(0x40)
    0xf3: MSTORE vf0, v244
    0xf4: vf4 = MLOAD ved(0x40)
    0xf8: vf8 = SUB vf0, vf4
    0xf9: vf9(0x20) = CONST 
    0xfb: vfb = ADD vf9(0x20), vf8
    0xfd: RETURN vf4, vfb

}

function makeRandomResult(uint256,uint256,uint256,uint256)() public {
    Begin block 0xfe
    prev=[], succ=[0x106, 0x10a]
    =================================
    0xff: vff = CALLVALUE 
    0x101: v101 = ISZERO vff
    0x102: v102(0x10a) = CONST 
    0x105: JUMPI v102(0x10a), v101

    Begin block 0x106
    prev=[0xfe], succ=[]
    =================================
    0x106: v106(0x0) = CONST 
    0x109: REVERT v106(0x0), v106(0x0)

    Begin block 0x10a
    prev=[0xfe], succ=[0x247]
    =================================
    0x10c: v10c(0x38fd) = CONST 
    0x10f: v10f(0x4) = CONST 
    0x111: v111 = CALLDATALOAD v10f(0x4)
    0x112: v112(0x24) = CONST 
    0x114: v114 = CALLDATALOAD v112(0x24)
    0x115: v115(0x44) = CONST 
    0x117: v117 = CALLDATALOAD v115(0x44)
    0x118: v118(0x64) = CONST 
    0x11a: v11a = CALLDATALOAD v118(0x64)
    0x11b: v11b(0x247) = CONST 
    0x11e: JUMP v11b(0x247)

    Begin block 0x247
    prev=[0x10a], succ=[0x26a, 0x26e]
    =================================
    0x248: v248(0x0) = CONST 
    0x24b: v24b = SLOAD v248(0x0)
    0x24e: v24e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x263: v263 = AND v24e(0xffffffffffffffffffffffffffffffffffffffff), v24b
    0x264: v264 = CALLER 
    0x265: v265 = EQ v264, v263
    0x266: v266(0x26e) = CONST 
    0x269: JUMPI v266(0x26e), v265

    Begin block 0x26a
    prev=[0x247], succ=[]
    =================================
    0x26a: v26a(0x0) = CONST 
    0x26d: REVERT v26a(0x0), v26a(0x0)

    Begin block 0x26e
    prev=[0x247], succ=[0x277, 0x27b]
    =================================
    0x26f: v26f(0x0) = CONST 
    0x272: v272 = GT v111, v26f(0x0)
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x26e], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x26e], succ=[0x284, 0x288]
    =================================
    0x27c: v27c(0x0) = CONST 
    0x27f: v27f = GT v114, v27c(0x0)
    0x280: v280(0x288) = CONST 
    0x283: JUMPI v280(0x288), v27f

    Begin block 0x284
    prev=[0x27b], succ=[]
    =================================
    0x284: v284(0x0) = CONST 
    0x287: REVERT v284(0x0), v284(0x0)

    Begin block 0x288
    prev=[0x27b], succ=[0x292, 0x296]
    =================================
    0x289: v289(0x0) = CONST 
    0x28c: v28c = LT v117, v289(0x0)
    0x28d: v28d = ISZERO v28c
    0x28e: v28e(0x296) = CONST 
    0x291: JUMPI v28e(0x296), v28d

    Begin block 0x292
    prev=[0x288], succ=[]
    =================================
    0x292: v292(0x0) = CONST 
    0x295: REVERT v292(0x0), v292(0x0)

    Begin block 0x296
    prev=[0x288], succ=[0x29f, 0x2a3]
    =================================
    0x297: v297(0x0) = CONST 
    0x29a: v29a = GT v11a, v297(0x0)
    0x29b: v29b(0x2a3) = CONST 
    0x29e: JUMPI v29b(0x2a3), v29a

    Begin block 0x29f
    prev=[0x296], succ=[]
    =================================
    0x29f: v29f(0x0) = CONST 
    0x2a2: REVERT v29f(0x0), v29f(0x0)

    Begin block 0x2a3
    prev=[0x296], succ=[0x2c4, 0x2c8]
    =================================
    0x2a4: v2a4(0x0) = CONST 
    0x2a8: MSTORE v2a4(0x0), v111
    0x2a9: v2a9(0x1) = CONST 
    0x2ab: v2ab(0x20) = CONST 
    0x2af: MSTORE v2ab(0x20), v2a9(0x1)
    0x2b0: v2b0(0x40) = CONST 
    0x2b4: v2b4 = SHA3 v2a4(0x0), v2b0(0x40)
    0x2b7: MSTORE v2a4(0x0), v114
    0x2ba: MSTORE v2ab(0x20), v2b4
    0x2bc: v2bc = SHA3 v2a4(0x0), v2b0(0x40)
    0x2bd: v2bd = SLOAD v2bc
    0x2be: v2be = GT v2bd, v2a4(0x0)
    0x2bf: v2bf = ISZERO v2be
    0x2c0: v2c0(0x2c8) = CONST 
    0x2c3: JUMPI v2c0(0x2c8), v2bf

    Begin block 0x2c4
    prev=[0x2a3], succ=[]
    =================================
    0x2c4: v2c4(0x0) = CONST 
    0x2c7: REVERT v2c4(0x0), v2c4(0x0)

    Begin block 0x2c8
    prev=[0x2a3], succ=[0x2d4, 0x2d8]
    =================================
    0x2c9: v2c9(0xf4240) = CONST 
    0x2ce: v2ce = GT v11a, v2c9(0xf4240)
    0x2cf: v2cf = ISZERO v2ce
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2c8], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2c8], succ=[0x3986]
    =================================
    0x2da: v2da(0x2fd) = CONST 
    0x2de: v2de(0x3930) = CONST 
    0x2e5: v2e5 = TIMESTAMP 
    0x2e6: v2e6 = DIFFICULTY 
    0x2e7: v2e7(0xffffffff) = CONST 
    0x2ec: v2ec(0x3c6) = CONST 
    0x2ef: v2ef(0x3c6) = AND v2ec(0x3c6), v2e7(0xffffffff)
    0x2f0: v2f0_0 = CALLPRIVATE v2ef(0x3c6), v2e6, v2e5, v1214(0x3986)
    0x814: v814(0x395b) = CONST 
    0x1214: v1214(0x3986) = CONST 

    Begin block 0x3986
    prev=[0x2d8], succ=[0x395b]
    =================================
    0x3988: v3988(0xffffffff) = CONST 
    0x398d: v398d(0x3c6) = CONST 
    0x3990: v3990(0x3c6) = AND v398d(0x3c6), v3988(0xffffffff)
    0x3991: v3991_0 = CALLPRIVATE v3990(0x3c6), v111, v2f0_0, v814(0x395b)

    Begin block 0x395b
    prev=[0x3986], succ=[0x3930]
    =================================
    0x395d: v395d(0xffffffff) = CONST 
    0x3962: v3962(0x3c6) = CONST 
    0x3965: v3965(0x3c6) = AND v3962(0x3c6), v395d(0xffffffff)
    0x3966: v3966_0 = CALLPRIVATE v3965(0x3c6), v114, v3991_0, v2de(0x3930)

    Begin block 0x3930
    prev=[0x395b], succ=[0x2fd]
    =================================
    0x3932: v3932(0xffffffff) = CONST 
    0x3937: v3937(0x3c6) = CONST 
    0x393a: v393a(0x3c6) = AND v3937(0x3c6), v3932(0xffffffff)
    0x393b: v393b_0 = CALLPRIVATE v393a(0x3c6), v117, v3966_0, v2da(0x2fd)

    Begin block 0x2fd
    prev=[0x3930], succ=[0x32c]
    =================================
    0x2fe: v2fe(0x40) = CONST 
    0x300: v300 = MLOAD v2fe(0x40)
    0x301: v301(0x20) = CONST 
    0x303: v303 = ADD v301(0x20), v300
    0x307: MSTORE v303, v393b_0
    0x308: v308(0x20) = CONST 
    0x30a: v30a = ADD v308(0x20), v303
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x311: v311(0x20) = CONST 
    0x315: v315 = SUB v30a, v310
    0x316: v316 = SUB v315, v311(0x20)
    0x318: MSTORE v310, v316
    0x31a: v31a(0x40) = CONST 
    0x31c: MSTORE v31a(0x40), v30a
    0x31d: v31d(0x40) = CONST 
    0x31f: v31f = MLOAD v31d(0x40)
    0x323: v323 = MLOAD v310
    0x325: v325(0x20) = CONST 
    0x327: v327 = ADD v325(0x20), v310
    0x1c14: v1c14(0x32c) = CONST 
    0x1c34: JUMP v1c14(0x32c)

    Begin block 0x32c
    prev=[0x2fd, 0x335], succ=[0x335, 0x34b]
    =================================
    0x32c_0x2: v32c_2 = PHI v323, v33e
    0x32d: v32d(0x20) = CONST 
    0x330: v330 = LT v32c_2, v32d(0x20)
    0x331: v331(0x34b) = CONST 
    0x334: JUMPI v331(0x34b), v330

    Begin block 0x335
    prev=[0x32c], succ=[0x32c]
    =================================
    0x335_0x0: v335_0 = PHI v327, v346
    0x335_0x1: v335_1 = PHI v31f, v344
    0x335_0x2: v335_2 = PHI v323, v33e
    0x336: v336 = MLOAD v335_0
    0x338: MSTORE v335_1, v336
    0x339: v339(0x1f) = CONST 
    0x33b: v33b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v339(0x1f)
    0x33e: v33e = ADD v335_2, v33b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x340: v340(0x20) = CONST 
    0x344: v344 = ADD v340(0x20), v335_1
    0x346: v346 = ADD v340(0x20), v335_0
    0x347: v347(0x32c) = CONST 
    0x34a: JUMP v347(0x32c)

    Begin block 0x34b
    prev=[0x32c], succ=[0x380, 0x381]
    =================================
    0x34b_0x0: v34b_0 = PHI v327, v346
    0x34b_0x1: v34b_1 = PHI v31f, v344
    0x34b_0x2: v34b_2 = PHI v323, v33e
    0x34c: v34c = MLOAD v34b_0
    0x34e: v34e = MLOAD v34b_1
    0x34f: v34f(0x20) = CONST 
    0x354: v354 = SUB v34f(0x20), v34b_2
    0x355: v355(0x100) = CONST 
    0x358: v358 = EXP v355(0x100), v354
    0x359: v359(0x0) = CONST 
    0x35b: v35b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v359(0x0)
    0x35c: v35c = ADD v35b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v358
    0x35e: v35e = NOT v35c
    0x361: v361 = AND v34c, v35e
    0x363: v363 = AND v34e, v35c
    0x367: v367 = OR v363, v361
    0x369: MSTORE v34b_1, v367
    0x36a: v36a(0x40) = CONST 
    0x36c: v36c = MLOAD v36a(0x40)
    0x36e: v36e = ADD v31f, v323
    0x371: v371 = SUB v36e, v36c
    0x374: v374 = SHA3 v36c, v371
    0x37a: v37a = ISZERO v11a
    0x37b: v37b = ISZERO v37a
    0x37c: v37c(0x381) = CONST 
    0x37f: JUMPI v37c(0x381), v37b

    Begin block 0x380
    prev=[0x34b], succ=[]
    =================================
    0x380: THROW 

    Begin block 0x381
    prev=[0x34b], succ=[0x38fd]
    =================================
    0x382: v382(0x0) = CONST 
    0x386: MSTORE v382(0x0), v111
    0x387: v387(0x1) = CONST 
    0x389: v389(0x20) = CONST 
    0x38d: MSTORE v389(0x20), v387(0x1)
    0x38e: v38e(0x40) = CONST 
    0x392: v392 = SHA3 v382(0x0), v38e(0x40)
    0x395: MSTORE v382(0x0), v114
    0x398: MSTORE v389(0x20), v392
    0x39c: v39c = SHA3 v382(0x0), v38e(0x40)
    0x39e: v39e = MOD v374, v11a
    0x3a1: SSTORE v39c, v39e
    0x3a9: JUMP v10c(0x38fd)

    Begin block 0x38fd
    prev=[0x381], succ=[]
    =================================
    0x38fe: v38fe(0x40) = CONST 
    0x3901: v3901 = MLOAD v38fe(0x40)
    0x3903: v3903 = ISZERO v387(0x1)
    0x3904: v3904 = ISZERO v3903
    0x3906: MSTORE v3901, v3904
    0x3907: v3907 = MLOAD v38fe(0x40)
    0x390b: v390b = SUB v3901, v3907
    0x390c: v390c(0x20) = CONST 
    0x390e: v390e = ADD v390c(0x20), v390b
    0x3910: RETURN v3907, v390e

}

