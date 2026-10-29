// ---- Gigahorse recovered facts ----
// Contract: b05_contract_141
// Public functions (15):
//   bounty()  [0x943dfef1]
//   checkBalance()  [0xc71daccb]
//   checkInvestments(address)  [0x835c1154]
//   checkReferral(address)  [0xc19f80e]
//   checkWithdrawals(address)  [0x9d9fcc72]
//   diamondDividendAddr()  [0xd83f5a71]
//   fallback()  [0x00000000]
//   getBalance(address)  [0xf8b2cb4f]
//   invest(address)  [0x3f9c793]
//   minimum()  [0x52d6804d]
//   owner()  [0x8da5cb5b]
//   stakingRequirement()  [0x56d399e8]
//   step()  [0xe25fe175]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (9 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
// Access-guarded functions (1):
//   transferOwnership(address) guarded by stor0x8_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x33806]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2a206: v2a206(0x33806) = CONST 
    0x2a226: JUMPI v2a206(0x33806), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x34206]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x3f9c793) = CONST 
    0x3b: v3b = EQ v34, v35(0x3f9c793)
    0x2ac06: v2ac06(0x34206) = CONST 
    0x2ac26: JUMPI v2ac06(0x34206), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x34c06]
    =================================
    0x41: v41(0xc19f80e) = CONST 
    0x46: v46 = EQ v41(0xc19f80e), v34
    0x2b606: v2b606(0x34c06) = CONST 
    0x2b626: JUMPI v2b606(0x34c06), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x35606]
    =================================
    0x4c: v4c(0x3ccfd60b) = CONST 
    0x51: v51 = EQ v4c(0x3ccfd60b), v34
    0x2c006: v2c006(0x35606) = CONST 
    0x2c026: JUMPI v2c006(0x35606), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x36006]
    =================================
    0x57: v57(0x52d6804d) = CONST 
    0x5c: v5c = EQ v57(0x52d6804d), v34
    0x2ca06: v2ca06(0x36006) = CONST 
    0x2ca26: JUMPI v2ca06(0x36006), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x36a06]
    =================================
    0x62: v62(0x56d399e8) = CONST 
    0x67: v67 = EQ v62(0x56d399e8), v34
    0x2d406: v2d406(0x36a06) = CONST 
    0x2d426: JUMPI v2d406(0x36a06), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x37406]
    =================================
    0x6d: v6d(0x835c1154) = CONST 
    0x72: v72 = EQ v6d(0x835c1154), v34
    0x2de06: v2de06(0x37406) = CONST 
    0x2de26: JUMPI v2de06(0x37406), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x37e06]
    =================================
    0x78: v78(0x8da5cb5b) = CONST 
    0x7d: v7d = EQ v78(0x8da5cb5b), v34
    0x2e806: v2e806(0x37e06) = CONST 
    0x2e826: JUMPI v2e806(0x37e06), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x38806]
    =================================
    0x83: v83(0x943dfef1) = CONST 
    0x88: v88 = EQ v83(0x943dfef1), v34
    0x2f206: v2f206(0x38806) = CONST 
    0x2f226: JUMPI v2f206(0x38806), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x39206]
    =================================
    0x8e: v8e(0x9d9fcc72) = CONST 
    0x93: v93 = EQ v8e(0x9d9fcc72), v34
    0x2fc06: v2fc06(0x39206) = CONST 
    0x2fc26: JUMPI v2fc06(0x39206), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x39c06]
    =================================
    0x99: v99(0xc71daccb) = CONST 
    0x9e: v9e = EQ v99(0xc71daccb), v34
    0x30606: v30606(0x39c06) = CONST 
    0x30626: JUMPI v30606(0x39c06), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x3a606]
    =================================
    0xa4: va4(0xd83f5a71) = CONST 
    0xa9: va9 = EQ va4(0xd83f5a71), v34
    0x31006: v31006(0x3a606) = CONST 
    0x31026: JUMPI v31006(0x3a606), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x3b006]
    =================================
    0xaf: vaf(0xe25fe175) = CONST 
    0xb4: vb4 = EQ vaf(0xe25fe175), v34
    0x31a06: v31a06(0x3b006) = CONST 
    0x31a26: JUMPI v31a06(0x3b006), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x3ba06]
    =================================
    0xba: vba(0xf2fde38b) = CONST 
    0xbf: vbf = EQ vba(0xf2fde38b), v34
    0x32406: v32406(0x3ba06) = CONST 
    0x32426: JUMPI v32406(0x3ba06), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0x33806, 0x3c406]
    =================================
    0xc5: vc5(0xf8b2cb4f) = CONST 
    0xca: vca = EQ vc5(0xf8b2cb4f), v34
    0x32e06: v32e06(0x3c406) = CONST 
    0x32e26: JUMPI v32e06(0x3c406), vca

    Begin block 0x33806
    prev=[0x0, 0xc4], succ=[]
    =================================
    0x33826: v33826(0xcf) = CONST 
    0x33846: CALLPRIVATE v33826(0xcf)

    Begin block 0x3c406
    prev=[0xc4], succ=[]
    =================================
    0x3c426: v3c426(0x25d) = CONST 
    0x3c446: CALLPRIVATE v3c426(0x25d)

    Begin block 0x3ba06
    prev=[0xb9], succ=[]
    =================================
    0x3ba26: v3ba26(0x23c) = CONST 
    0x3ba46: CALLPRIVATE v3ba26(0x23c)

    Begin block 0x3b006
    prev=[0xae], succ=[]
    =================================
    0x3b026: v3b026(0x227) = CONST 
    0x3b046: CALLPRIVATE v3b026(0x227)

    Begin block 0x3a606
    prev=[0xa3], succ=[]
    =================================
    0x3a626: v3a626(0x212) = CONST 
    0x3a646: CALLPRIVATE v3a626(0x212)

    Begin block 0x39c06
    prev=[0x98], succ=[]
    =================================
    0x39c26: v39c26(0x1fd) = CONST 
    0x39c46: CALLPRIVATE v39c26(0x1fd)

    Begin block 0x39206
    prev=[0x8d], succ=[]
    =================================
    0x39226: v39226(0x1dc) = CONST 
    0x39246: CALLPRIVATE v39226(0x1dc)

    Begin block 0x38806
    prev=[0x82], succ=[]
    =================================
    0x38826: v38826(0x1c7) = CONST 
    0x38846: CALLPRIVATE v38826(0x1c7)

    Begin block 0x37e06
    prev=[0x77], succ=[]
    =================================
    0x37e26: v37e26(0x196) = CONST 
    0x37e46: CALLPRIVATE v37e26(0x196)

    Begin block 0x37406
    prev=[0x6c], succ=[]
    =================================
    0x37426: v37426(0x175) = CONST 
    0x37446: CALLPRIVATE v37426(0x175)

    Begin block 0x36a06
    prev=[0x61], succ=[]
    =================================
    0x36a26: v36a26(0x160) = CONST 
    0x36a46: CALLPRIVATE v36a26(0x160)

    Begin block 0x36006
    prev=[0x56], succ=[]
    =================================
    0x36026: v36026(0x14b) = CONST 
    0x36046: CALLPRIVATE v36026(0x14b)

    Begin block 0x35606
    prev=[0x4b], succ=[]
    =================================
    0x35626: v35626(0x122) = CONST 
    0x35646: CALLPRIVATE v35626(0x122)

    Begin block 0x34c06
    prev=[0x40], succ=[]
    =================================
    0x34c26: v34c26(0xef) = CONST 
    0x34c46: CALLPRIVATE v34c26(0xef)

    Begin block 0x34206
    prev=[0xd], succ=[]
    =================================
    0x34226: v34226(0xdb) = CONST 
    0x34246: CALLPRIVATE v34226(0xdb)

}

function withdraw()() public {
    Begin block 0x122
    prev=[], succ=[0x12a, 0x12e]
    =================================
    0x123: v123 = CALLVALUE 
    0x125: v125 = ISZERO v123
    0x126: v126(0x12e) = CONST 
    0x129: JUMPI v126(0x12e), v125

    Begin block 0x12a
    prev=[0x122], succ=[]
    =================================
    0x12a: v12a(0x0) = CONST 
    0x12d: REVERT v12a(0x0), v12a(0x0)

    Begin block 0x12e
    prev=[0x122], succ=[0x137]
    =================================
    0x130: v130(0x137) = CONST 
    0x133: v133(0x462) = CONST 
    0x136: v136_0 = CALLPRIVATE v133(0x462), v130(0x137)

    Begin block 0x137
    prev=[0x12e], succ=[]
    =================================
    0x138: v138(0x40) = CONST 
    0x13b: v13b = MLOAD v138(0x40)
    0x13d: v13d = ISZERO v136_0
    0x13e: v13e = ISZERO v13d
    0x140: MSTORE v13b, v13e
    0x141: v141 = MLOAD v138(0x40)
    0x145: v145 = SUB v13b, v141
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v145
    0x14a: RETURN v141, v148

}

function minimum()() public {
    Begin block 0x14b
    prev=[], succ=[0x153, 0x157]
    =================================
    0x14c: v14c = CALLVALUE 
    0x14e: v14e = ISZERO v14c
    0x14f: v14f(0x157) = CONST 
    0x152: JUMPI v14f(0x157), v14e

    Begin block 0x153
    prev=[0x14b], succ=[]
    =================================
    0x153: v153(0x0) = CONST 
    0x156: REVERT v153(0x0), v153(0x0)

    Begin block 0x157
    prev=[0x14b], succ=[0x549]
    =================================
    0x159: v159(0xae2b) = CONST 
    0x15c: v15c(0x549) = CONST 
    0x15f: JUMP v15c(0x549)

    Begin block 0x549
    prev=[0x157], succ=[0xae2b]
    =================================
    0x54a: v54a(0x5) = CONST 
    0x54c: v54c = SLOAD v54a(0x5)
    0x54e: JUMP v159(0xae2b)

    Begin block 0xae2b
    prev=[0x549], succ=[]
    =================================
    0xae2c: vae2c(0x40) = CONST 
    0xae2f: vae2f = MLOAD vae2c(0x40)
    0xae32: MSTORE vae2f, v54c
    0xae33: vae33 = MLOAD vae2c(0x40)
    0xae37: vae37 = SUB vae2f, vae33
    0xae38: vae38(0x20) = CONST 
    0xae3a: vae3a = ADD vae38(0x20), vae37
    0xae3c: RETURN vae33, vae3a

}

function stakingRequirement()() public {
    Begin block 0x160
    prev=[], succ=[0x168, 0x16c]
    =================================
    0x161: v161 = CALLVALUE 
    0x163: v163 = ISZERO v161
    0x164: v164(0x16c) = CONST 
    0x167: JUMPI v164(0x16c), v163

    Begin block 0x168
    prev=[0x160], succ=[]
    =================================
    0x168: v168(0x0) = CONST 
    0x16b: REVERT v168(0x0), v168(0x0)

    Begin block 0x16c
    prev=[0x160], succ=[0x54f]
    =================================
    0x16e: v16e(0xae5c) = CONST 
    0x171: v171(0x54f) = CONST 
    0x174: JUMP v171(0x54f)

    Begin block 0x54f
    prev=[0x16c], succ=[0xae5c]
    =================================
    0x550: v550(0x6) = CONST 
    0x552: v552 = SLOAD v550(0x6)
    0x554: JUMP v16e(0xae5c)

    Begin block 0xae5c
    prev=[0x54f], succ=[]
    =================================
    0xae5d: vae5d(0x40) = CONST 
    0xae60: vae60 = MLOAD vae5d(0x40)
    0xae63: MSTORE vae60, v552
    0xae64: vae64 = MLOAD vae5d(0x40)
    0xae68: vae68 = SUB vae60, vae64
    0xae69: vae69(0x20) = CONST 
    0xae6b: vae6b = ADD vae69(0x20), vae68
    0xae6d: RETURN vae64, vae6b

}

function checkInvestments(address)() public {
    Begin block 0x175
    prev=[], succ=[0x17d, 0x181]
    =================================
    0x176: v176 = CALLVALUE 
    0x178: v178 = ISZERO v176
    0x179: v179(0x181) = CONST 
    0x17c: JUMPI v179(0x181), v178

    Begin block 0x17d
    prev=[0x175], succ=[]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x180: REVERT v17d(0x0), v17d(0x0)

    Begin block 0x181
    prev=[0x175], succ=[0x555]
    =================================
    0x183: v183(0xae8d) = CONST 
    0x186: v186(0x1) = CONST 
    0x188: v188(0xa0) = CONST 
    0x18a: v18a(0x2) = CONST 
    0x18c: v18c(0x10000000000000000000000000000000000000000) = EXP v18a(0x2), v188(0xa0)
    0x18d: v18d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18c(0x10000000000000000000000000000000000000000), v186(0x1)
    0x18e: v18e(0x4) = CONST 
    0x190: v190 = CALLDATALOAD v18e(0x4)
    0x191: v191 = AND v190, v18d(0xffffffffffffffffffffffffffffffffffffffff)
    0x192: v192(0x555) = CONST 
    0x195: JUMP v192(0x555)

    Begin block 0x555
    prev=[0x181], succ=[0xae8d]
    =================================
    0x556: v556(0x1) = CONST 
    0x558: v558(0xa0) = CONST 
    0x55a: v55a(0x2) = CONST 
    0x55c: v55c(0x10000000000000000000000000000000000000000) = EXP v55a(0x2), v558(0xa0)
    0x55d: v55d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55c(0x10000000000000000000000000000000000000000), v556(0x1)
    0x55e: v55e = AND v55d(0xffffffffffffffffffffffffffffffffffffffff), v191
    0x55f: v55f(0x0) = CONST 
    0x563: MSTORE v55f(0x0), v55e
    0x564: v564(0x20) = CONST 
    0x568: MSTORE v564(0x20), v55f(0x0)
    0x569: v569(0x40) = CONST 
    0x56c: v56c = SHA3 v55f(0x0), v569(0x40)
    0x56d: v56d = SLOAD v56c
    0x56f: JUMP v183(0xae8d)

    Begin block 0xae8d
    prev=[0x555], succ=[]
    =================================
    0xae8e: vae8e(0x40) = CONST 
    0xae91: vae91 = MLOAD vae8e(0x40)
    0xae94: MSTORE vae91, v56d
    0xae95: vae95 = MLOAD vae8e(0x40)
    0xae99: vae99 = SUB vae91, vae95
    0xae9a: vae9a(0x20) = CONST 
    0xae9c: vae9c = ADD vae9a(0x20), vae99
    0xae9e: RETURN vae95, vae9c

}

function owner()() public {
    Begin block 0x196
    prev=[], succ=[0x19e, 0x1a2]
    =================================
    0x197: v197 = CALLVALUE 
    0x199: v199 = ISZERO v197
    0x19a: v19a(0x1a2) = CONST 
    0x19d: JUMPI v19a(0x1a2), v199

    Begin block 0x19e
    prev=[0x196], succ=[]
    =================================
    0x19e: v19e(0x0) = CONST 
    0x1a1: REVERT v19e(0x0), v19e(0x0)

    Begin block 0x1a2
    prev=[0x196], succ=[0x570]
    =================================
    0x1a4: v1a4(0xaebe) = CONST 
    0x1a7: v1a7(0x570) = CONST 
    0x1aa: JUMP v1a7(0x570)

    Begin block 0x570
    prev=[0x1a2], succ=[0xaebe]
    =================================
    0x571: v571(0x8) = CONST 
    0x573: v573 = SLOAD v571(0x8)
    0x574: v574(0x1) = CONST 
    0x576: v576(0xa0) = CONST 
    0x578: v578(0x2) = CONST 
    0x57a: v57a(0x10000000000000000000000000000000000000000) = EXP v578(0x2), v576(0xa0)
    0x57b: v57b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v57a(0x10000000000000000000000000000000000000000), v574(0x1)
    0x57c: v57c = AND v57b(0xffffffffffffffffffffffffffffffffffffffff), v573
    0x57e: JUMP v1a4(0xaebe)

    Begin block 0xaebe
    prev=[0x570], succ=[]
    =================================
    0xaebf: vaebf(0x40) = CONST 
    0xaec2: vaec2 = MLOAD vaebf(0x40)
    0xaec3: vaec3(0x1) = CONST 
    0xaec5: vaec5(0xa0) = CONST 
    0xaec7: vaec7(0x2) = CONST 
    0xaec9: vaec9(0x10000000000000000000000000000000000000000) = EXP vaec7(0x2), vaec5(0xa0)
    0xaeca: vaeca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaec9(0x10000000000000000000000000000000000000000), vaec3(0x1)
    0xaecd: vaecd = AND v57c, vaeca(0xffffffffffffffffffffffffffffffffffffffff)
    0xaecf: MSTORE vaec2, vaecd
    0xaed0: vaed0 = MLOAD vaebf(0x40)
    0xaed4: vaed4 = SUB vaec2, vaed0
    0xaed5: vaed5(0x20) = CONST 
    0xaed7: vaed7 = ADD vaed5(0x20), vaed4
    0xaed9: RETURN vaed0, vaed7

}

function bounty()() public {
    Begin block 0x1c7
    prev=[], succ=[0x1cf, 0x1d3]
    =================================
    0x1c8: v1c8 = CALLVALUE 
    0x1ca: v1ca = ISZERO v1c8
    0x1cb: v1cb(0x1d3) = CONST 
    0x1ce: JUMPI v1cb(0x1d3), v1ca

    Begin block 0x1cf
    prev=[0x1c7], succ=[]
    =================================
    0x1cf: v1cf(0x0) = CONST 
    0x1d2: REVERT v1cf(0x0), v1cf(0x0)

    Begin block 0x1d3
    prev=[0x1c7], succ=[0xaef9]
    =================================
    0x1d5: v1d5(0xaef9) = CONST 
    0x1d8: v1d8(0x57f) = CONST 
    0x1db: CALLPRIVATE v1d8(0x57f), v1d5(0xaef9)

    Begin block 0xaef9
    prev=[0x1d3], succ=[]
    =================================
    0xaefa: STOP 

}

function checkWithdrawals(address)() public {
    Begin block 0x1dc
    prev=[], succ=[0x1e4, 0x1e8]
    =================================
    0x1dd: v1dd = CALLVALUE 
    0x1df: v1df = ISZERO v1dd
    0x1e0: v1e0(0x1e8) = CONST 
    0x1e3: JUMPI v1e0(0x1e8), v1df

    Begin block 0x1e4
    prev=[0x1dc], succ=[]
    =================================
    0x1e4: v1e4(0x0) = CONST 
    0x1e7: REVERT v1e4(0x0), v1e4(0x0)

    Begin block 0x1e8
    prev=[0x1dc], succ=[0x61a]
    =================================
    0x1ea: v1ea(0xaf1a) = CONST 
    0x1ed: v1ed(0x1) = CONST 
    0x1ef: v1ef(0xa0) = CONST 
    0x1f1: v1f1(0x2) = CONST 
    0x1f3: v1f3(0x10000000000000000000000000000000000000000) = EXP v1f1(0x2), v1ef(0xa0)
    0x1f4: v1f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f3(0x10000000000000000000000000000000000000000), v1ed(0x1)
    0x1f5: v1f5(0x4) = CONST 
    0x1f7: v1f7 = CALLDATALOAD v1f5(0x4)
    0x1f8: v1f8 = AND v1f7, v1f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f9: v1f9(0x61a) = CONST 
    0x1fc: JUMP v1f9(0x61a)

    Begin block 0x61a
    prev=[0x1e8], succ=[0xaf1a]
    =================================
    0x61b: v61b(0x1) = CONST 
    0x61d: v61d(0xa0) = CONST 
    0x61f: v61f(0x2) = CONST 
    0x621: v621(0x10000000000000000000000000000000000000000) = EXP v61f(0x2), v61d(0xa0)
    0x622: v622(0xffffffffffffffffffffffffffffffffffffffff) = SUB v621(0x10000000000000000000000000000000000000000), v61b(0x1)
    0x623: v623 = AND v622(0xffffffffffffffffffffffffffffffffffffffff), v1f8
    0x624: v624(0x0) = CONST 
    0x628: MSTORE v624(0x0), v623
    0x629: v629(0x2) = CONST 
    0x62b: v62b(0x20) = CONST 
    0x62d: MSTORE v62b(0x20), v629(0x2)
    0x62e: v62e(0x40) = CONST 
    0x631: v631 = SHA3 v624(0x0), v62e(0x40)
    0x632: v632 = SLOAD v631
    0x634: JUMP v1ea(0xaf1a)

    Begin block 0xaf1a
    prev=[0x61a], succ=[]
    =================================
    0xaf1b: vaf1b(0x40) = CONST 
    0xaf1e: vaf1e = MLOAD vaf1b(0x40)
    0xaf21: MSTORE vaf1e, v632
    0xaf22: vaf22 = MLOAD vaf1b(0x40)
    0xaf26: vaf26 = SUB vaf1e, vaf22
    0xaf27: vaf27(0x20) = CONST 
    0xaf29: vaf29 = ADD vaf27(0x20), vaf26
    0xaf2b: RETURN vaf22, vaf29

}

function checkBalance()() public {
    Begin block 0x1fd
    prev=[], succ=[0x205, 0x209]
    =================================
    0x1fe: v1fe = CALLVALUE 
    0x200: v200 = ISZERO v1fe
    0x201: v201(0x209) = CONST 
    0x204: JUMPI v201(0x209), v200

    Begin block 0x205
    prev=[0x1fd], succ=[]
    =================================
    0x205: v205(0x0) = CONST 
    0x208: REVERT v205(0x0), v205(0x0)

    Begin block 0x209
    prev=[0x1fd], succ=[0xaf4b]
    =================================
    0x20b: v20b(0xaf4b) = CONST 
    0x20e: v20e(0x635) = CONST 
    0x211: v211_0 = CALLPRIVATE v20e(0x635), v20b(0xaf4b)

    Begin block 0xaf4b
    prev=[0x209], succ=[]
    =================================
    0xaf4c: vaf4c(0x40) = CONST 
    0xaf4f: vaf4f = MLOAD vaf4c(0x40)
    0xaf52: MSTORE vaf4f, v211_0
    0xaf53: vaf53 = MLOAD vaf4c(0x40)
    0xaf57: vaf57 = SUB vaf4f, vaf53
    0xaf58: vaf58(0x20) = CONST 
    0xaf5a: vaf5a = ADD vaf58(0x20), vaf57
    0xaf5c: RETURN vaf53, vaf5a

}

function diamondDividendAddr()() public {
    Begin block 0x212
    prev=[], succ=[0x21a, 0x21e]
    =================================
    0x213: v213 = CALLVALUE 
    0x215: v215 = ISZERO v213
    0x216: v216(0x21e) = CONST 
    0x219: JUMPI v216(0x21e), v215

    Begin block 0x21a
    prev=[0x212], succ=[]
    =================================
    0x21a: v21a(0x0) = CONST 
    0x21d: REVERT v21a(0x0), v21a(0x0)

    Begin block 0x21e
    prev=[0x212], succ=[0x645]
    =================================
    0x220: v220(0xaf7c) = CONST 
    0x223: v223(0x645) = CONST 
    0x226: JUMP v223(0x645)

    Begin block 0x645
    prev=[0x21e], succ=[0xaf7c]
    =================================
    0x646: v646(0x7) = CONST 
    0x648: v648 = SLOAD v646(0x7)
    0x649: v649(0x1) = CONST 
    0x64b: v64b(0xa0) = CONST 
    0x64d: v64d(0x2) = CONST 
    0x64f: v64f(0x10000000000000000000000000000000000000000) = EXP v64d(0x2), v64b(0xa0)
    0x650: v650(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64f(0x10000000000000000000000000000000000000000), v649(0x1)
    0x651: v651 = AND v650(0xffffffffffffffffffffffffffffffffffffffff), v648
    0x653: JUMP v220(0xaf7c)

    Begin block 0xaf7c
    prev=[0x645], succ=[]
    =================================
    0xaf7d: vaf7d(0x40) = CONST 
    0xaf80: vaf80 = MLOAD vaf7d(0x40)
    0xaf81: vaf81(0x1) = CONST 
    0xaf83: vaf83(0xa0) = CONST 
    0xaf85: vaf85(0x2) = CONST 
    0xaf87: vaf87(0x10000000000000000000000000000000000000000) = EXP vaf85(0x2), vaf83(0xa0)
    0xaf88: vaf88(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf87(0x10000000000000000000000000000000000000000), vaf81(0x1)
    0xaf8b: vaf8b = AND v651, vaf88(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf8d: MSTORE vaf80, vaf8b
    0xaf8e: vaf8e = MLOAD vaf7d(0x40)
    0xaf92: vaf92 = SUB vaf80, vaf8e
    0xaf93: vaf93(0x20) = CONST 
    0xaf95: vaf95 = ADD vaf93(0x20), vaf92
    0xaf97: RETURN vaf8e, vaf95

}

function step()() public {
    Begin block 0x227
    prev=[], succ=[0x22f, 0x233]
    =================================
    0x228: v228 = CALLVALUE 
    0x22a: v22a = ISZERO v228
    0x22b: v22b(0x233) = CONST 
    0x22e: JUMPI v22b(0x233), v22a

    Begin block 0x22f
    prev=[0x227], succ=[]
    =================================
    0x22f: v22f(0x0) = CONST 
    0x232: REVERT v22f(0x0), v22f(0x0)

    Begin block 0x233
    prev=[0x227], succ=[0x654]
    =================================
    0x235: v235(0xafb7) = CONST 
    0x238: v238(0x654) = CONST 
    0x23b: JUMP v238(0x654)

    Begin block 0x654
    prev=[0x233], succ=[0xafb7]
    =================================
    0x655: v655(0x4) = CONST 
    0x657: v657 = SLOAD v655(0x4)
    0x659: JUMP v235(0xafb7)

    Begin block 0xafb7
    prev=[0x654], succ=[]
    =================================
    0xafb8: vafb8(0x40) = CONST 
    0xafbb: vafbb = MLOAD vafb8(0x40)
    0xafbe: MSTORE vafbb, v657
    0xafbf: vafbf = MLOAD vafb8(0x40)
    0xafc3: vafc3 = SUB vafbb, vafbf
    0xafc4: vafc4(0x20) = CONST 
    0xafc6: vafc6 = ADD vafc4(0x20), vafc3
    0xafc8: RETURN vafbf, vafc6

}

function transferOwnership(address)() public {
    Begin block 0x23c
    prev=[], succ=[0x244, 0x248]
    =================================
    0x23d: v23d = CALLVALUE 
    0x23f: v23f = ISZERO v23d
    0x240: v240(0x248) = CONST 
    0x243: JUMPI v240(0x248), v23f

    Begin block 0x244
    prev=[0x23c], succ=[]
    =================================
    0x244: v244(0x0) = CONST 
    0x247: REVERT v244(0x0), v244(0x0)

    Begin block 0x248
    prev=[0x23c], succ=[0x65a]
    =================================
    0x24a: v24a(0xafe8) = CONST 
    0x24d: v24d(0x1) = CONST 
    0x24f: v24f(0xa0) = CONST 
    0x251: v251(0x2) = CONST 
    0x253: v253(0x10000000000000000000000000000000000000000) = EXP v251(0x2), v24f(0xa0)
    0x254: v254(0xffffffffffffffffffffffffffffffffffffffff) = SUB v253(0x10000000000000000000000000000000000000000), v24d(0x1)
    0x255: v255(0x4) = CONST 
    0x257: v257 = CALLDATALOAD v255(0x4)
    0x258: v258 = AND v257, v254(0xffffffffffffffffffffffffffffffffffffffff)
    0x259: v259(0x65a) = CONST 
    0x25c: JUMP v259(0x65a)

    Begin block 0x65a
    prev=[0x248], succ=[0x66d, 0x671]
    =================================
    0x65b: v65b(0x8) = CONST 
    0x65d: v65d = SLOAD v65b(0x8)
    0x65e: v65e(0x1) = CONST 
    0x660: v660(0xa0) = CONST 
    0x662: v662(0x2) = CONST 
    0x664: v664(0x10000000000000000000000000000000000000000) = EXP v662(0x2), v660(0xa0)
    0x665: v665(0xffffffffffffffffffffffffffffffffffffffff) = SUB v664(0x10000000000000000000000000000000000000000), v65e(0x1)
    0x666: v666 = AND v665(0xffffffffffffffffffffffffffffffffffffffff), v65d
    0x667: v667 = CALLER 
    0x668: v668 = EQ v667, v666
    0x669: v669(0x671) = CONST 
    0x66c: JUMPI v669(0x671), v668

    Begin block 0x66d
    prev=[0x65a], succ=[]
    =================================
    0x66d: v66d(0x0) = CONST 
    0x670: REVERT v66d(0x0), v66d(0x0)

    Begin block 0x671
    prev=[0x65a], succ=[0x682, 0x686]
    =================================
    0x672: v672(0x1) = CONST 
    0x674: v674(0xa0) = CONST 
    0x676: v676(0x2) = CONST 
    0x678: v678(0x10000000000000000000000000000000000000000) = EXP v676(0x2), v674(0xa0)
    0x679: v679(0xffffffffffffffffffffffffffffffffffffffff) = SUB v678(0x10000000000000000000000000000000000000000), v672(0x1)
    0x67b: v67b = AND v258, v679(0xffffffffffffffffffffffffffffffffffffffff)
    0x67c: v67c = ISZERO v67b
    0x67d: v67d = ISZERO v67c
    0x67e: v67e(0x686) = CONST 
    0x681: JUMPI v67e(0x686), v67d

    Begin block 0x682
    prev=[0x671], succ=[]
    =================================
    0x682: v682(0x0) = CONST 
    0x685: REVERT v682(0x0), v682(0x0)

    Begin block 0x686
    prev=[0x671], succ=[0xafe8]
    =================================
    0x687: v687(0x8) = CONST 
    0x689: v689 = SLOAD v687(0x8)
    0x68a: v68a(0x40) = CONST 
    0x68c: v68c = MLOAD v68a(0x40)
    0x68d: v68d(0x1) = CONST 
    0x68f: v68f(0xa0) = CONST 
    0x691: v691(0x2) = CONST 
    0x693: v693(0x10000000000000000000000000000000000000000) = EXP v691(0x2), v68f(0xa0)
    0x694: v694(0xffffffffffffffffffffffffffffffffffffffff) = SUB v693(0x10000000000000000000000000000000000000000), v68d(0x1)
    0x697: v697 = AND v258, v694(0xffffffffffffffffffffffffffffffffffffffff)
    0x699: v699 = AND v689, v694(0xffffffffffffffffffffffffffffffffffffffff)
    0x69b: v69b(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x6bd: v6bd(0x0) = CONST 
    0x6c0: LOG3 v68c, v6bd(0x0), v69b(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v699, v697
    0x6c1: v6c1(0x8) = CONST 
    0x6c4: v6c4 = SLOAD v6c1(0x8)
    0x6c5: v6c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6da: v6da(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v6c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x6db: v6db = AND v6da(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v6c4
    0x6dc: v6dc(0x1) = CONST 
    0x6de: v6de(0xa0) = CONST 
    0x6e0: v6e0(0x2) = CONST 
    0x6e2: v6e2(0x10000000000000000000000000000000000000000) = EXP v6e0(0x2), v6de(0xa0)
    0x6e3: v6e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e2(0x10000000000000000000000000000000000000000), v6dc(0x1)
    0x6e7: v6e7 = AND v6e3(0xffffffffffffffffffffffffffffffffffffffff), v258
    0x6eb: v6eb = OR v6e7, v6db
    0x6ed: SSTORE v6c1(0x8), v6eb
    0x6ee: JUMP v24a(0xafe8)

    Begin block 0xafe8
    prev=[0x686], succ=[]
    =================================
    0xafe9: STOP 

}

function getBalance(address)() public {
    Begin block 0x25d
    prev=[], succ=[0x265, 0x269]
    =================================
    0x25e: v25e = CALLVALUE 
    0x260: v260 = ISZERO v25e
    0x261: v261(0x269) = CONST 
    0x264: JUMPI v261(0x269), v260

    Begin block 0x265
    prev=[0x25d], succ=[]
    =================================
    0x265: v265(0x0) = CONST 
    0x268: REVERT v265(0x0), v265(0x0)

    Begin block 0x269
    prev=[0x25d], succ=[0xb009]
    =================================
    0x26b: v26b(0xb009) = CONST 
    0x26e: v26e(0x1) = CONST 
    0x270: v270(0xa0) = CONST 
    0x272: v272(0x2) = CONST 
    0x274: v274(0x10000000000000000000000000000000000000000) = EXP v272(0x2), v270(0xa0)
    0x275: v275(0xffffffffffffffffffffffffffffffffffffffff) = SUB v274(0x10000000000000000000000000000000000000000), v26e(0x1)
    0x276: v276(0x4) = CONST 
    0x278: v278 = CALLDATALOAD v276(0x4)
    0x279: v279 = AND v278, v275(0xffffffffffffffffffffffffffffffffffffffff)
    0x27a: v27a(0x6ef) = CONST 
    0x27d: v27d_0 = CALLPRIVATE v27a(0x6ef), v279, v26b(0xb009)

    Begin block 0xb009
    prev=[0x269], succ=[]
    =================================
    0xb00a: vb00a(0x40) = CONST 
    0xb00d: vb00d = MLOAD vb00a(0x40)
    0xb010: MSTORE vb00d, v27d_0
    0xb011: vb011 = MLOAD vb00a(0x40)
    0xb015: vb015 = SUB vb00d, vb011
    0xb016: vb016(0x20) = CONST 
    0xb018: vb018 = ADD vb016(0x20), vb015
    0xb01a: RETURN vb011, vb018

}

function 0x27e(v27earg0, v27earg1) private {
    Begin block 0x27e
    prev=[], succ=[0x28c, 0x290]
    =================================
    0x27f: v27f(0x5) = CONST 
    0x281: v281 = SLOAD v27f(0x5)
    0x282: v282(0x0) = CONST 
    0x285: v285 = CALLVALUE 
    0x286: v286 = LT v285, v281
    0x287: v287 = ISZERO v286
    0x288: v288(0x290) = CONST 
    0x28b: JUMPI v288(0x290), v287

    Begin block 0x28c
    prev=[0x27e], succ=[]
    =================================
    0x28c: v28c(0x0) = CONST 
    0x28f: REVERT v28c(0x0), v28c(0x0)

    Begin block 0x290
    prev=[0x27e], succ=[0x2a5, 0x2bc]
    =================================
    0x292: v292 = CALLER 
    0x293: v293(0x1) = CONST 
    0x295: v295(0xa0) = CONST 
    0x297: v297(0x2) = CONST 
    0x299: v299(0x10000000000000000000000000000000000000000) = EXP v297(0x2), v295(0xa0)
    0x29a: v29a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v299(0x10000000000000000000000000000000000000000), v293(0x1)
    0x29c: v29c = AND v27earg0, v29a(0xffffffffffffffffffffffffffffffffffffffff)
    0x29d: v29d = ISZERO v29c
    0x29f: v29f = ISZERO v29d
    0x2a1: v2a1(0x2bc) = CONST 
    0x2a4: JUMPI v2a1(0x2bc), v29d

    Begin block 0x2a5
    prev=[0x290], succ=[0x2bc]
    =================================
    0x2a7: v2a7(0x1) = CONST 
    0x2a9: v2a9(0xa0) = CONST 
    0x2ab: v2ab(0x2) = CONST 
    0x2ad: v2ad(0x10000000000000000000000000000000000000000) = EXP v2ab(0x2), v2a9(0xa0)
    0x2ae: v2ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ad(0x10000000000000000000000000000000000000000), v2a7(0x1)
    0x2af: v2af = AND v2ae(0xffffffffffffffffffffffffffffffffffffffff), v292
    0x2b1: v2b1(0x1) = CONST 
    0x2b3: v2b3(0xa0) = CONST 
    0x2b5: v2b5(0x2) = CONST 
    0x2b7: v2b7(0x10000000000000000000000000000000000000000) = EXP v2b5(0x2), v2b3(0xa0)
    0x2b8: v2b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b7(0x10000000000000000000000000000000000000000), v2b1(0x1)
    0x2b9: v2b9 = AND v2b8(0xffffffffffffffffffffffffffffffffffffffff), v27earg0
    0x2ba: v2ba = EQ v2b9, v2af
    0x2bb: v2bb = ISZERO v2ba
    0x10ac: v10ac(0x2bc) = CONST 
    0x10cc: JUMP v10ac(0x2bc)

    Begin block 0x2bc
    prev=[0x290, 0x2a5], succ=[0x2c3, 0x2e2]
    =================================
    0x2bc_0x0: v2bc_0 = PHI v29f, v2bb
    0x2be: v2be = ISZERO v2bc_0
    0x2bf: v2bf(0x2e2) = CONST 
    0x2c2: JUMPI v2bf(0x2e2), v2be

    Begin block 0x2c3
    prev=[0x2bc], succ=[0x2e2]
    =================================
    0x2c4: v2c4(0x6) = CONST 
    0x2c6: v2c6 = SLOAD v2c4(0x6)
    0x2c7: v2c7(0x1) = CONST 
    0x2c9: v2c9(0xa0) = CONST 
    0x2cb: v2cb(0x2) = CONST 
    0x2cd: v2cd(0x10000000000000000000000000000000000000000) = EXP v2cb(0x2), v2c9(0xa0)
    0x2ce: v2ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cd(0x10000000000000000000000000000000000000000), v2c7(0x1)
    0x2d0: v2d0 = AND v27earg0, v2ce(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d1: v2d1(0x0) = CONST 
    0x2d5: MSTORE v2d1(0x0), v2d0
    0x2d6: v2d6(0x20) = CONST 
    0x2da: MSTORE v2d6(0x20), v2d1(0x0)
    0x2db: v2db(0x40) = CONST 
    0x2de: v2de = SHA3 v2d1(0x0), v2db(0x40)
    0x2df: v2df = SLOAD v2de
    0x2e0: v2e0 = LT v2df, v2c6
    0x2e1: v2e1 = ISZERO v2e0
    0x1aac: v1aac(0x2e2) = CONST 
    0x1acc: JUMP v1aac(0x2e2)

    Begin block 0x2e2
    prev=[0x2bc, 0x2c3], succ=[0x2e8, 0x34b]
    =================================
    0x2e2_0x0: v2e2_0 = PHI v29f, v2bb, v2e1
    0x2e3: v2e3 = ISZERO v2e2_0
    0x2e4: v2e4(0x34b) = CONST 
    0x2e7: JUMPI v2e4(0x34b), v2e3

    Begin block 0x2e8
    prev=[0x2e2], succ=[0xb03a]
    =================================
    0x2e8: v2e8(0x331) = CONST 
    0x2eb: v2eb(0x30c) = CONST 
    0x2ee: v2ee(0x64) = CONST 
    0x2f0: v2f0(0xb03a) = CONST 
    0x2f3: v2f3 = CALLVALUE 
    0x2f4: v2f4(0x5) = CONST 
    0x2f6: v2f6(0xffffffff) = CONST 
    0x2fb: v2fb(0x7ad) = CONST 
    0x2fe: v2fe(0x7ad) = AND v2fb(0x7ad), v2f6(0xffffffff)
    0x2ff: v2ff_0 = CALLPRIVATE v2fe(0x7ad), v2f4(0x5), v2f3, v2f0(0xb03a)

    Begin block 0xb03a
    prev=[0x2e8], succ=[0x30c]
    =================================
    0xb03c: vb03c(0xffffffff) = CONST 
    0xb041: vb041(0x7e3) = CONST 
    0xb044: vb044(0x7e3) = AND vb041(0x7e3), vb03c(0xffffffff)
    0xb045: vb045_0 = CALLPRIVATE vb044(0x7e3), v2ee(0x64), v2ff_0, v2eb(0x30c)

    Begin block 0x30c
    prev=[0xb03a], succ=[0x331]
    =================================
    0x30d: v30d(0x1) = CONST 
    0x30f: v30f(0xa0) = CONST 
    0x311: v311(0x2) = CONST 
    0x313: v313(0x10000000000000000000000000000000000000000) = EXP v311(0x2), v30f(0xa0)
    0x314: v314(0xffffffffffffffffffffffffffffffffffffffff) = SUB v313(0x10000000000000000000000000000000000000000), v30d(0x1)
    0x316: v316 = AND v27earg0, v314(0xffffffffffffffffffffffffffffffffffffffff)
    0x317: v317(0x0) = CONST 
    0x31b: MSTORE v317(0x0), v316
    0x31c: v31c(0x3) = CONST 
    0x31e: v31e(0x20) = CONST 
    0x320: MSTORE v31e(0x20), v31c(0x3)
    0x321: v321(0x40) = CONST 
    0x324: v324 = SHA3 v317(0x0), v321(0x40)
    0x325: v325 = SLOAD v324
    0x327: v327(0xffffffff) = CONST 
    0x32c: v32c(0x7fa) = CONST 
    0x32f: v32f(0x7fa) = AND v32c(0x7fa), v327(0xffffffff)
    0x330: v330_0 = CALLPRIVATE v32f(0x7fa), vb045_0, v325, v2e8(0x331)

    Begin block 0x331
    prev=[0x30c], succ=[0x34b]
    =================================
    0x332: v332(0x1) = CONST 
    0x334: v334(0xa0) = CONST 
    0x336: v336(0x2) = CONST 
    0x338: v338(0x10000000000000000000000000000000000000000) = EXP v336(0x2), v334(0xa0)
    0x339: v339(0xffffffffffffffffffffffffffffffffffffffff) = SUB v338(0x10000000000000000000000000000000000000000), v332(0x1)
    0x33b: v33b = AND v27earg0, v339(0xffffffffffffffffffffffffffffffffffffffff)
    0x33c: v33c(0x0) = CONST 
    0x340: MSTORE v33c(0x0), v33b
    0x341: v341(0x3) = CONST 
    0x343: v343(0x20) = CONST 
    0x345: MSTORE v343(0x20), v341(0x3)
    0x346: v346(0x40) = CONST 
    0x349: v349 = SHA3 v33c(0x0), v346(0x40)
    0x34a: SSTORE v349, v330_0
    0x24ac: v24ac(0x34b) = CONST 
    0x24cc: JUMP v24ac(0x34b)

    Begin block 0x34b
    prev=[0x2e2, 0x331], succ=[0x362, 0x37f]
    =================================
    0x34c: v34c = CALLER 
    0x34d: v34d(0x0) = CONST 
    0x351: MSTORE v34d(0x0), v34c
    0x352: v352(0x20) = CONST 
    0x356: MSTORE v352(0x20), v34d(0x0)
    0x357: v357(0x40) = CONST 
    0x35a: v35a = SHA3 v34d(0x0), v357(0x40)
    0x35b: v35b = SLOAD v35a
    0x35c: v35c = GT v35b, v34d(0x0)
    0x35d: v35d = ISZERO v35c
    0x35e: v35e(0x37f) = CONST 
    0x361: JUMPI v35e(0x37f), v35d

    Begin block 0x362
    prev=[0x34b], succ=[0x369]
    =================================
    0x362: v362(0x369) = CONST 
    0x365: v365(0x462) = CONST 
    0x368: v368_0 = CALLPRIVATE v365(0x462), v362(0x369)

    Begin block 0x369
    prev=[0x362], succ=[0x36f, 0x37f]
    =================================
    0x36a: v36a = ISZERO v368_0
    0x36b: v36b(0x37f) = CONST 
    0x36e: JUMPI v36b(0x37f), v36a

    Begin block 0x36f
    prev=[0x369], succ=[0x37f]
    =================================
    0x36f: v36f = CALLER 
    0x370: v370(0x0) = CONST 
    0x374: MSTORE v370(0x0), v36f
    0x375: v375(0x2) = CONST 
    0x377: v377(0x20) = CONST 
    0x379: MSTORE v377(0x20), v375(0x2)
    0x37a: v37a(0x40) = CONST 
    0x37d: v37d = SHA3 v370(0x0), v37a(0x40)
    0x37e: SSTORE v37d, v370(0x0)
    0x2eac: v2eac(0x37f) = CONST 
    0x2ecc: JUMP v2eac(0x37f)

    Begin block 0x37f
    prev=[0x34b, 0x369, 0x36f], succ=[0x39f]
    =================================
    0x380: v380 = CALLER 
    0x381: v381(0x0) = CONST 
    0x385: MSTORE v381(0x0), v380
    0x386: v386(0x20) = CONST 
    0x38a: MSTORE v386(0x20), v381(0x0)
    0x38b: v38b(0x40) = CONST 
    0x38e: v38e = SHA3 v381(0x0), v38b(0x40)
    0x38f: v38f = SLOAD v38e
    0x390: v390(0x39f) = CONST 
    0x394: v394 = CALLVALUE 
    0x395: v395(0xffffffff) = CONST 
    0x39a: v39a(0x7fa) = CONST 
    0x39d: v39d(0x7fa) = AND v39a(0x7fa), v395(0xffffffff)
    0x39e: v39e_0 = CALLPRIVATE v39d(0x7fa), v394, v38f, v390(0x39f)

    Begin block 0x39f
    prev=[0x37f], succ=[0xb065]
    =================================
    0x3a0: v3a0 = CALLER 
    0x3a1: v3a1(0x0) = CONST 
    0x3a5: MSTORE v3a1(0x0), v3a0
    0x3a6: v3a6(0x20) = CONST 
    0x3aa: MSTORE v3a6(0x20), v3a1(0x0)
    0x3ab: v3ab(0x40) = CONST 
    0x3af: v3af = SHA3 v3a1(0x0), v3ab(0x40)
    0x3b3: SSTORE v3af, v39e_0
    0x3b4: v3b4(0x1) = CONST 
    0x3b7: MSTORE v3a6(0x20), v3b4(0x1)
    0x3b8: v3b8 = SHA3 v3a1(0x0), v3ab(0x40)
    0x3b9: v3b9 = TIMESTAMP 
    0x3bb: SSTORE v3b8, v3b9
    0x3bc: v3bc(0x7) = CONST 
    0x3be: v3be = SLOAD v3bc(0x7)
    0x3bf: v3bf(0x1) = CONST 
    0x3c1: v3c1(0xa0) = CONST 
    0x3c3: v3c3(0x2) = CONST 
    0x3c5: v3c5(0x10000000000000000000000000000000000000000) = EXP v3c3(0x2), v3c1(0xa0)
    0x3c6: v3c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c5(0x10000000000000000000000000000000000000000), v3bf(0x1)
    0x3c7: v3c7 = AND v3c6(0xffffffffffffffffffffffffffffffffffffffff), v3be
    0x3c8: v3c8(0x8fc) = CONST 
    0x3cb: v3cb(0x3e0) = CONST 
    0x3ce: v3ce(0x64) = CONST 
    0x3d0: v3d0(0xb065) = CONST 
    0x3d3: v3d3 = CALLVALUE 
    0x3d4: v3d4(0x5) = CONST 
    0x3d6: v3d6(0xffffffff) = CONST 
    0x3db: v3db(0x7ad) = CONST 
    0x3de: v3de(0x7ad) = AND v3db(0x7ad), v3d6(0xffffffff)
    0x3df: v3df_0 = CALLPRIVATE v3de(0x7ad), v3d4(0x5), v3d3, v3d0(0xb065)

    Begin block 0xb065
    prev=[0x39f], succ=[0x3e0]
    =================================
    0xb067: vb067(0xffffffff) = CONST 
    0xb06c: vb06c(0x7e3) = CONST 
    0xb06f: vb06f(0x7e3) = AND vb06c(0x7e3), vb067(0xffffffff)
    0xb070: vb070_0 = CALLPRIVATE vb06f(0x7e3), v3ce(0x64), v3df_0, v3cb(0x3e0)

    Begin block 0x3e0
    prev=[0xb065], succ=[0x3ff, 0x408]
    =================================
    0x3e1: v3e1(0x40) = CONST 
    0x3e3: v3e3 = MLOAD v3e1(0x40)
    0x3e5: v3e5 = ISZERO vb070_0
    0x3e8: v3e8 = MUL v3c8(0x8fc), v3e5
    0x3ea: v3ea(0x0) = CONST 
    0x3f2: v3f2 = CALL v3e8, v3c7, vb070_0, v3e3, v3ea(0x0), v3e3, v3ea(0x0)
    0x3f8: v3f8 = ISZERO v3f2
    0x3fa: v3fa = ISZERO v3f8
    0x3fb: v3fb(0x408) = CONST 
    0x3fe: JUMPI v3fb(0x408), v3fa

    Begin block 0x3ff
    prev=[0x3e0], succ=[]
    =================================
    0x3ff: v3ff = RETURNDATASIZE 
    0x400: v400(0x0) = CONST 
    0x403: RETURNDATACOPY v400(0x0), v400(0x0), v3ff
    0x404: v404 = RETURNDATASIZE 
    0x405: v405(0x0) = CONST 
    0x407: REVERT v405(0x0), v404

    Begin block 0x408
    prev=[0x3e0], succ=[]
    =================================
    0x40a: v40a(0x40) = CONST 
    0x40d: v40d = MLOAD v40a(0x40)
    0x40e: v40e = CALLER 
    0x410: MSTORE v40d, v40e
    0x411: v411 = CALLVALUE 
    0x412: v412(0x20) = CONST 
    0x415: v415 = ADD v40d, v412(0x20)
    0x416: MSTORE v415, v411
    0x418: v418 = MLOAD v40a(0x40)
    0x419: v419(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x43e: v43e = SUB v40d, v418
    0x441: v441 = ADD v40a(0x40), v43e
    0x443: LOG1 v418, v441, v419(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x446: RETURNPRIVATE v27earg1

}

function 0x447(v447arg0, v447arg1) private {
    Begin block 0x447
    prev=[], succ=[]
    =================================
    0x448: v448(0x1) = CONST 
    0x44a: v44a(0xa0) = CONST 
    0x44c: v44c(0x2) = CONST 
    0x44e: v44e(0x10000000000000000000000000000000000000000) = EXP v44c(0x2), v44a(0xa0)
    0x44f: v44f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44e(0x10000000000000000000000000000000000000000), v448(0x1)
    0x450: v450 = AND v44f(0xffffffffffffffffffffffffffffffffffffffff), v447arg0
    0x451: v451(0x0) = CONST 
    0x455: MSTORE v451(0x0), v450
    0x456: v456(0x3) = CONST 
    0x458: v458(0x20) = CONST 
    0x45a: MSTORE v458(0x20), v456(0x3)
    0x45b: v45b(0x40) = CONST 
    0x45e: v45e = SHA3 v451(0x0), v45b(0x40)
    0x45f: v45f = SLOAD v45e
    0x461: RETURNPRIVATE v447arg1, v45f

}

function 0x462(v462arg0) private {
    Begin block 0x462
    prev=[], succ=[0x47b, 0x47f]
    =================================
    0x463: v463 = CALLER 
    0x464: v464(0x0) = CONST 
    0x468: MSTORE v464(0x0), v463
    0x469: v469(0x1) = CONST 
    0x46b: v46b(0x20) = CONST 
    0x46d: MSTORE v46b(0x20), v469(0x1)
    0x46e: v46e(0x40) = CONST 
    0x471: v471 = SHA3 v464(0x0), v46e(0x40)
    0x472: v472 = SLOAD v471
    0x476: v476 = LT v464(0x0), v472
    0x477: v477(0x47f) = CONST 
    0x47a: JUMPI v477(0x47f), v476

    Begin block 0x47b
    prev=[0x462], succ=[]
    =================================
    0x47b: v47b(0x0) = CONST 
    0x47e: REVERT v47b(0x0), v47b(0x0)

    Begin block 0x47f
    prev=[0x462], succ=[0x488]
    =================================
    0x480: v480(0x488) = CONST 
    0x483: v483 = CALLER 
    0x484: v484(0x6ef) = CONST 
    0x487: v487_0 = CALLPRIVATE v484(0x6ef), v483, v480(0x488)

    Begin block 0x488
    prev=[0x47f], succ=[0x494, 0x540]
    =================================
    0x48b: v48b = ADDRESS 
    0x48c: v48c = BALANCE v48b
    0x48e: v48e = LT v487_0, v48c
    0x48f: v48f = ISZERO v48e
    0x490: v490(0x540) = CONST 
    0x493: JUMPI v490(0x540), v48f

    Begin block 0x494
    prev=[0x488], succ=[0x49d, 0xb090]
    =================================
    0x494: v494(0x0) = CONST 
    0x497: v497 = GT v487_0, v494(0x0)
    0x498: v498 = ISZERO v497
    0x499: v499(0xb090) = CONST 
    0x49c: JUMPI v499(0xb090), v498

    Begin block 0x49d
    prev=[0x494], succ=[0x4bc]
    =================================
    0x49d: v49d = CALLER 
    0x49e: v49e(0x0) = CONST 
    0x4a2: MSTORE v49e(0x0), v49d
    0x4a3: v4a3(0x2) = CONST 
    0x4a5: v4a5(0x20) = CONST 
    0x4a7: MSTORE v4a5(0x20), v4a3(0x2)
    0x4a8: v4a8(0x40) = CONST 
    0x4ab: v4ab = SHA3 v49e(0x0), v4a8(0x40)
    0x4ac: v4ac = SLOAD v4ab
    0x4ad: v4ad(0x4bc) = CONST 
    0x4b2: v4b2(0xffffffff) = CONST 
    0x4b7: v4b7(0x7fa) = CONST 
    0x4ba: v4ba(0x7fa) = AND v4b7(0x7fa), v4b2(0xffffffff)
    0x4bb: v4bb_0 = CALLPRIVATE v4ba(0x7fa), v487_0, v4ac, v4ad(0x4bc)

    Begin block 0x4bc
    prev=[0x49d], succ=[0x4f1, 0x4fa]
    =================================
    0x4bd: v4bd = CALLER 
    0x4be: v4be(0x0) = CONST 
    0x4c2: MSTORE v4be(0x0), v4bd
    0x4c3: v4c3(0x2) = CONST 
    0x4c5: v4c5(0x20) = CONST 
    0x4c7: MSTORE v4c5(0x20), v4c3(0x2)
    0x4c8: v4c8(0x40) = CONST 
    0x4cc: v4cc = SHA3 v4be(0x0), v4c8(0x40)
    0x4d0: SSTORE v4cc, v4bb_0
    0x4d2: v4d2 = MLOAD v4c8(0x40)
    0x4d6: v4d6 = ISZERO v487_0
    0x4d7: v4d7(0x8fc) = CONST 
    0x4da: v4da = MUL v4d7(0x8fc), v4d6
    0x4e4: v4e4 = CALL v4da, v4bd, v487_0, v4d2, v4be(0x0), v4d2, v4be(0x0)
    0x4ea: v4ea = ISZERO v4e4
    0x4ec: v4ec = ISZERO v4ea
    0x4ed: v4ed(0x4fa) = CONST 
    0x4f0: JUMPI v4ed(0x4fa), v4ec

    Begin block 0x4f1
    prev=[0x4bc], succ=[]
    =================================
    0x4f1: v4f1 = RETURNDATASIZE 
    0x4f2: v4f2(0x0) = CONST 
    0x4f5: RETURNDATACOPY v4f2(0x0), v4f2(0x0), v4f1
    0x4f6: v4f6 = RETURNDATASIZE 
    0x4f7: v4f7(0x0) = CONST 
    0x4f9: REVERT v4f7(0x0), v4f6

    Begin block 0x4fa
    prev=[0x4bc], succ=[0x14fee]
    =================================
    0x4fc: v4fc(0x40) = CONST 
    0x4ff: v4ff = MLOAD v4fc(0x40)
    0x500: v500 = CALLER 
    0x502: MSTORE v4ff, v500
    0x503: v503(0x20) = CONST 
    0x506: v506 = ADD v4ff, v503(0x20)
    0x509: MSTORE v506, v487_0
    0x50b: v50b = MLOAD v4fc(0x40)
    0x50c: v50c(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x531: v531 = SUB v4ff, v50b
    0x534: v534 = ADD v4fc(0x40), v531
    0x536: LOG1 v50b, v534, v50c(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x38ac: v38ac(0x14fee) = CONST 
    0x38cc: JUMP v38ac(0x14fee)

    Begin block 0x14fee
    prev=[0x4fa], succ=[0x150a7]
    =================================
    0x14fef: v14fef(0x1) = CONST 
    0x14ff3: v14ff3(0x150a7) = CONST 
    0x14ff6: JUMP v14ff3(0x150a7)

    Begin block 0x150a7
    prev=[0x14fee], succ=[]
    =================================
    0x150aa: RETURNPRIVATE v462arg0, v14fef(0x1)

    Begin block 0xb090
    prev=[0x494], succ=[0x150f0]
    =================================
    0xb091: vb091(0x1) = CONST 
    0xb095: vb095(0x150f0) = CONST 
    0xb098: JUMP vb095(0x150f0)

    Begin block 0x150f0
    prev=[0xb090], succ=[]
    =================================
    0x150f3: RETURNPRIVATE v462arg0, vb091(0x1)

    Begin block 0x540
    prev=[0x488], succ=[0x15016]
    =================================
    0x541: v541(0x0) = CONST 
    0x42ac: v42ac(0x15016) = CONST 
    0x42cc: JUMP v42ac(0x15016)

    Begin block 0x15016
    prev=[0x540], succ=[]
    =================================
    0x15019: RETURNPRIVATE v462arg0, v541(0x0)

}

function 0x57f(v57farg0) private {
    Begin block 0x57f
    prev=[], succ=[0x58a]
    =================================
    0x580: v580(0x0) = CONST 
    0x582: v582(0x58a) = CONST 
    0x585: v585 = CALLER 
    0x586: v586(0x447) = CONST 
    0x589: v589_0 = CALLPRIVATE v586(0x447), v585, v582(0x58a)

    Begin block 0x58a
    prev=[0x57f], succ=[0x597, 0xb0db]
    =================================
    0x58b: v58b(0x5) = CONST 
    0x58d: v58d = SLOAD v58b(0x5)
    0x592: v592 = LT v589_0, v58d
    0x593: v593(0xb0db) = CONST 
    0x596: JUMPI v593(0xb0db), v592

    Begin block 0x597
    prev=[0x58a], succ=[0x5a0, 0xb0fd]
    =================================
    0x597: v597 = ADDRESS 
    0x598: v598 = BALANCE v597
    0x59a: v59a = LT v589_0, v598
    0x59b: v59b = ISZERO v59a
    0x59c: v59c(0xb0fd) = CONST 
    0x59f: JUMPI v59c(0xb0fd), v59b

    Begin block 0x5a0
    prev=[0x597], succ=[0x5d1, 0x5da]
    =================================
    0x5a0: v5a0 = CALLER 
    0x5a1: v5a1(0x0) = CONST 
    0x5a5: MSTORE v5a1(0x0), v5a0
    0x5a6: v5a6(0x3) = CONST 
    0x5a8: v5a8(0x20) = CONST 
    0x5aa: MSTORE v5a8(0x20), v5a6(0x3)
    0x5ab: v5ab(0x40) = CONST 
    0x5af: v5af = SHA3 v5a1(0x0), v5ab(0x40)
    0x5b2: SSTORE v5af, v5a1(0x0)
    0x5b3: v5b3 = MLOAD v5ab(0x40)
    0x5b5: v5b5 = ISZERO v589_0
    0x5b6: v5b6(0x8fc) = CONST 
    0x5b9: v5b9 = MUL v5b6(0x8fc), v5b5
    0x5c4: v5c4 = CALL v5b9, v5a0, v589_0, v5b3, v5a1(0x0), v5b3, v5a1(0x0)
    0x5ca: v5ca = ISZERO v5c4
    0x5cc: v5cc = ISZERO v5ca
    0x5cd: v5cd(0x5da) = CONST 
    0x5d0: JUMPI v5cd(0x5da), v5cc

    Begin block 0x5d1
    prev=[0x5a0], succ=[]
    =================================
    0x5d1: v5d1 = RETURNDATASIZE 
    0x5d2: v5d2(0x0) = CONST 
    0x5d5: RETURNDATACOPY v5d2(0x0), v5d2(0x0), v5d1
    0x5d6: v5d6 = RETURNDATASIZE 
    0x5d7: v5d7(0x0) = CONST 
    0x5d9: REVERT v5d7(0x0), v5d6

    Begin block 0x5da
    prev=[0x5a0], succ=[0x15039]
    =================================
    0x5dc: v5dc(0x40) = CONST 
    0x5df: v5df = MLOAD v5dc(0x40)
    0x5e0: v5e0 = CALLER 
    0x5e2: MSTORE v5df, v5e0
    0x5e3: v5e3(0x20) = CONST 
    0x5e6: v5e6 = ADD v5df, v5e3(0x20)
    0x5e9: MSTORE v5e6, v589_0
    0x5eb: v5eb = MLOAD v5dc(0x40)
    0x5ec: v5ec(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8) = CONST 
    0x611: v611 = SUB v5df, v5eb
    0x614: v614 = ADD v5dc(0x40), v611
    0x616: LOG1 v5eb, v614, v5ec(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8)
    0x4cac: v4cac(0x15039) = CONST 
    0x4ccc: JUMP v4cac(0x15039)

    Begin block 0x15039
    prev=[0x5da], succ=[]
    =================================
    0x1503b: RETURNPRIVATE v57farg0

    Begin block 0xb0fd
    prev=[0x597], succ=[]
    =================================
    0xb0ff: RETURNPRIVATE v57farg0

    Begin block 0xb0db
    prev=[0x58a], succ=[]
    =================================
    0xb0dd: RETURNPRIVATE v57farg0

}

function 0x635(v635arg0) private {
    Begin block 0x635
    prev=[], succ=[0x640]
    =================================
    0x636: v636(0x0) = CONST 
    0x638: v638(0x640) = CONST 
    0x63b: v63b = CALLER 
    0x63c: v63c(0x6ef) = CONST 
    0x63f: v63f_0 = CALLPRIVATE v63c(0x6ef), v63b, v638(0x640)

    Begin block 0x640
    prev=[0x635], succ=[]
    =================================
    0x644: RETURNPRIVATE v635arg0, v63f_0

}

function 0x6ef(v6efarg0, v6efarg1) private {
    Begin block 0x6ef
    prev=[], succ=[0xb11f]
    =================================
    0x6f0: v6f0(0x1) = CONST 
    0x6f2: v6f2(0xa0) = CONST 
    0x6f4: v6f4(0x2) = CONST 
    0x6f6: v6f6(0x10000000000000000000000000000000000000000) = EXP v6f4(0x2), v6f2(0xa0)
    0x6f7: v6f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f6(0x10000000000000000000000000000000000000000), v6f0(0x1)
    0x6f9: v6f9 = AND v6efarg0, v6f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x6fa: v6fa(0x0) = CONST 
    0x6fe: MSTORE v6fa(0x0), v6f9
    0x6ff: v6ff(0x1) = CONST 
    0x701: v701(0x20) = CONST 
    0x703: MSTORE v701(0x20), v6ff(0x1)
    0x704: v704(0x40) = CONST 
    0x707: v707 = SHA3 v6fa(0x0), v704(0x40)
    0x708: v708 = SLOAD v707
    0x711: v711(0x728) = CONST 
    0x715: v715(0x3c) = CONST 
    0x718: v718(0xb11f) = CONST 
    0x71c: v71c = TIMESTAMP 
    0x71e: v71e(0xffffffff) = CONST 
    0x723: v723(0x809) = CONST 
    0x726: v726(0x809) = AND v723(0x809), v71e(0xffffffff)
    0x727: v727_0 = CALLPRIVATE v726(0x809), v708, v71c, v718(0xb11f)

    Begin block 0xb11f
    prev=[0x6ef], succ=[0x728]
    =================================
    0xb121: vb121(0xffffffff) = CONST 
    0xb126: vb126(0x7e3) = CONST 
    0xb129: vb129(0x7e3) = AND vb126(0x7e3), vb121(0xffffffff)
    0xb12a: vb12a_0 = CALLPRIVATE vb129(0x7e3), v715(0x3c), v727_0, v711(0x728)

    Begin block 0x728
    prev=[0xb11f], succ=[0xb14a]
    =================================
    0x729: v729(0x4) = CONST 
    0x72b: v72b = SLOAD v729(0x4)
    0x72c: v72c(0x1) = CONST 
    0x72e: v72e(0xa0) = CONST 
    0x730: v730(0x2) = CONST 
    0x732: v732(0x10000000000000000000000000000000000000000) = EXP v730(0x2), v72e(0xa0)
    0x733: v733(0xffffffffffffffffffffffffffffffffffffffff) = SUB v732(0x10000000000000000000000000000000000000000), v72c(0x1)
    0x735: v735 = AND v6efarg0, v733(0xffffffffffffffffffffffffffffffffffffffff)
    0x736: v736(0x0) = CONST 
    0x73a: MSTORE v736(0x0), v735
    0x73b: v73b(0x20) = CONST 
    0x73f: MSTORE v73b(0x20), v736(0x0)
    0x740: v740(0x40) = CONST 
    0x743: v743 = SHA3 v736(0x0), v740(0x40)
    0x744: v744 = SLOAD v743
    0x748: v748(0x75e) = CONST 
    0x74c: v74c(0x64) = CONST 
    0x74f: v74f(0xb14a) = CONST 
    0x754: v754(0xffffffff) = CONST 
    0x759: v759(0x7ad) = CONST 
    0x75c: v75c(0x7ad) = AND v759(0x7ad), v754(0xffffffff)
    0x75d: v75d_0 = CALLPRIVATE v75c(0x7ad), v72b, v744, v74f(0xb14a)

    Begin block 0xb14a
    prev=[0x728], succ=[0x75e]
    =================================
    0xb14c: vb14c(0xffffffff) = CONST 
    0xb151: vb151(0x7e3) = CONST 
    0xb154: vb154(0x7e3) = AND vb151(0x7e3), vb14c(0xffffffff)
    0xb155: vb155_0 = CALLPRIVATE vb154(0x7e3), v74c(0x64), v75d_0, v748(0x75e)

    Begin block 0x75e
    prev=[0xb14a], succ=[0xb175]
    =================================
    0x761: v761(0x776) = CONST 
    0x764: v764(0x5a0) = CONST 
    0x767: v767(0xb175) = CONST 
    0x76c: v76c(0xffffffff) = CONST 
    0x771: v771(0x7ad) = CONST 
    0x774: v774(0x7ad) = AND v771(0x7ad), v76c(0xffffffff)
    0x775: v775_0 = CALLPRIVATE v774(0x7ad), vb12a_0, vb155_0, v767(0xb175)

    Begin block 0xb175
    prev=[0x75e], succ=[0x776]
    =================================
    0xb177: vb177(0xffffffff) = CONST 
    0xb17c: vb17c(0x7e3) = CONST 
    0xb17f: vb17f(0x7e3) = AND vb17c(0x7e3), vb177(0xffffffff)
    0xb180: vb180_0 = CALLPRIVATE vb17f(0x7e3), v764(0x5a0), v775_0, v761(0x776)

    Begin block 0x776
    prev=[0xb175], succ=[0x7a3]
    =================================
    0x777: v777(0x1) = CONST 
    0x779: v779(0xa0) = CONST 
    0x77b: v77b(0x2) = CONST 
    0x77d: v77d(0x10000000000000000000000000000000000000000) = EXP v77b(0x2), v779(0xa0)
    0x77e: v77e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77d(0x10000000000000000000000000000000000000000), v777(0x1)
    0x780: v780 = AND v6efarg0, v77e(0xffffffffffffffffffffffffffffffffffffffff)
    0x781: v781(0x0) = CONST 
    0x785: MSTORE v781(0x0), v780
    0x786: v786(0x2) = CONST 
    0x788: v788(0x20) = CONST 
    0x78a: MSTORE v788(0x20), v786(0x2)
    0x78b: v78b(0x40) = CONST 
    0x78e: v78e = SHA3 v781(0x0), v78b(0x40)
    0x78f: v78f = SLOAD v78e
    0x793: v793(0x7a3) = CONST 
    0x799: v799(0xffffffff) = CONST 
    0x79e: v79e(0x809) = CONST 
    0x7a1: v7a1(0x809) = AND v79e(0x809), v799(0xffffffff)
    0x7a2: v7a2_0 = CALLPRIVATE v7a1(0x809), v78f, vb180_0, v793(0x7a3)

    Begin block 0x7a3
    prev=[0x776], succ=[]
    =================================
    0x7ac: RETURNPRIVATE v6efarg1, v7a2_0

}

function 0x7ad(v7adarg0, v7adarg1, v7adarg2) private {
    Begin block 0x7ad
    prev=[], succ=[0x7b8, 0x7c0]
    =================================
    0x7ae: v7ae(0x0) = CONST 
    0x7b2: v7b2 = ISZERO v7adarg1
    0x7b3: v7b3 = ISZERO v7b2
    0x7b4: v7b4(0x7c0) = CONST 
    0x7b7: JUMPI v7b4(0x7c0), v7b3

    Begin block 0x7b8
    prev=[0x7ad], succ=[0xb1a0]
    =================================
    0x7b8: v7b8(0x0) = CONST 
    0x7bc: v7bc(0xb1a0) = CONST 
    0x7bf: JUMP v7bc(0xb1a0)

    Begin block 0xb1a0
    prev=[0x7b8], succ=[]
    =================================
    0xb1a6: RETURNPRIVATE v7adarg2, v7b8(0x0)

    Begin block 0x7c0
    prev=[0x7ad], succ=[0x7cf, 0x7d0]
    =================================
    0x7c4: v7c4 = MUL v7adarg0, v7adarg1
    0x7c9: v7c9 = ISZERO v7adarg1
    0x7ca: v7ca = ISZERO v7c9
    0x7cb: v7cb(0x7d0) = CONST 
    0x7ce: JUMPI v7cb(0x7d0), v7ca

    Begin block 0x7cf
    prev=[0x7c0], succ=[]
    =================================
    0x7cf: THROW 

    Begin block 0x7d0
    prev=[0x7c0], succ=[0x7d7, 0xb1c6]
    =================================
    0x7d1: v7d1 = DIV v7c4, v7adarg1
    0x7d2: v7d2 = EQ v7d1, v7adarg0
    0x7d3: v7d3(0xb1c6) = CONST 
    0x7d6: JUMPI v7d3(0xb1c6), v7d2

    Begin block 0x7d7
    prev=[0x7d0], succ=[]
    =================================
    0x7d7: THROW 

    Begin block 0xb1c6
    prev=[0x7d0], succ=[0x15081]
    =================================
    0x1009a: v1009a(0x15081) = CONST 
    0x100ba: JUMP v1009a(0x15081)

    Begin block 0x15081
    prev=[0xb1c6], succ=[]
    =================================
    0x15087: RETURNPRIVATE v7adarg2, v7c4

}

function 0x7e3(v7e3arg0, v7e3arg1, v7e3arg2) private {
    Begin block 0x7e3
    prev=[], succ=[0x7f0, 0x7f1]
    =================================
    0x7e4: v7e4(0x0) = CONST 
    0x7ea: v7ea = ISZERO v7e3arg0
    0x7eb: v7eb = ISZERO v7ea
    0x7ec: v7ec(0x7f1) = CONST 
    0x7ef: JUMPI v7ec(0x7f1), v7eb

    Begin block 0x7f0
    prev=[0x7e3], succ=[]
    =================================
    0x7f0: THROW 

    Begin block 0x7f1
    prev=[0x7e3], succ=[]
    =================================
    0x7f2: v7f2 = DIV v7e3arg1, v7e3arg0
    0x7f9: RETURNPRIVATE v7e3arg2, v7f2

}

function 0x7fa(v7faarg0, v7faarg1, v7faarg2) private {
    Begin block 0x7fa
    prev=[], succ=[0x808, 0x100da]
    =================================
    0x7fb: v7fb(0x0) = CONST 
    0x7ff: v7ff = ADD v7faarg0, v7faarg1
    0x802: v802 = LT v7ff, v7faarg1
    0x803: v803 = ISZERO v802
    0x804: v804(0x100da) = CONST 
    0x807: JUMPI v804(0x100da), v803

    Begin block 0x808
    prev=[0x7fa], succ=[]
    =================================
    0x808: THROW 

    Begin block 0x100da
    prev=[0x7fa], succ=[0x150ca]
    =================================
    0x14fae: v14fae(0x150ca) = CONST 
    0x14fce: JUMP v14fae(0x150ca)

    Begin block 0x150ca
    prev=[0x100da], succ=[]
    =================================
    0x150d0: RETURNPRIVATE v7faarg2, v7ff

}

function 0x809(v809arg0, v809arg1, v809arg2) private {
    Begin block 0x809
    prev=[], succ=[0x814, 0x815]
    =================================
    0x80a: v80a(0x0) = CONST 
    0x80e: v80e = GT v809arg0, v809arg1
    0x80f: v80f = ISZERO v80e
    0x810: v810(0x815) = CONST 
    0x813: JUMPI v810(0x815), v80f

    Begin block 0x814
    prev=[0x809], succ=[]
    =================================
    0x814: THROW 

    Begin block 0x815
    prev=[0x809], succ=[]
    =================================
    0x818: v818 = SUB v809arg1, v809arg0
    0x81a: RETURNPRIVATE v809arg2, v818

}

function fallback()() public {
    Begin block 0xcf
    prev=[], succ=[0xadb8]
    =================================
    0xd0: vd0(0xadb8) = CONST 
    0xd3: vd3(0x0) = CONST 
    0xd5: vd5(0x27e) = CONST 
    0xd8: CALLPRIVATE vd5(0x27e), vd3(0x0), vd0(0xadb8)

    Begin block 0xadb8
    prev=[0xcf], succ=[]
    =================================
    0xadb9: STOP 

}

function invest(address)() public {
    Begin block 0xdb
    prev=[], succ=[0xadd9]
    =================================
    0xdc: vdc(0xadd9) = CONST 
    0xdf: vdf(0x1) = CONST 
    0xe1: ve1(0xa0) = CONST 
    0xe3: ve3(0x2) = CONST 
    0xe5: ve5(0x10000000000000000000000000000000000000000) = EXP ve3(0x2), ve1(0xa0)
    0xe6: ve6(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve5(0x10000000000000000000000000000000000000000), vdf(0x1)
    0xe7: ve7(0x4) = CONST 
    0xe9: ve9 = CALLDATALOAD ve7(0x4)
    0xea: vea = AND ve9, ve6(0xffffffffffffffffffffffffffffffffffffffff)
    0xeb: veb(0x27e) = CONST 
    0xee: CALLPRIVATE veb(0x27e), vea, vdc(0xadd9)

    Begin block 0xadd9
    prev=[0xdb], succ=[]
    =================================
    0xadda: STOP 

}

function checkReferral(address)() public {
    Begin block 0xef
    prev=[], succ=[0xf7, 0xfb]
    =================================
    0xf0: vf0 = CALLVALUE 
    0xf2: vf2 = ISZERO vf0
    0xf3: vf3(0xfb) = CONST 
    0xf6: JUMPI vf3(0xfb), vf2

    Begin block 0xf7
    prev=[0xef], succ=[]
    =================================
    0xf7: vf7(0x0) = CONST 
    0xfa: REVERT vf7(0x0), vf7(0x0)

    Begin block 0xfb
    prev=[0xef], succ=[0xadfa]
    =================================
    0xfd: vfd(0xadfa) = CONST 
    0x100: v100(0x1) = CONST 
    0x102: v102(0xa0) = CONST 
    0x104: v104(0x2) = CONST 
    0x106: v106(0x10000000000000000000000000000000000000000) = EXP v104(0x2), v102(0xa0)
    0x107: v107(0xffffffffffffffffffffffffffffffffffffffff) = SUB v106(0x10000000000000000000000000000000000000000), v100(0x1)
    0x108: v108(0x4) = CONST 
    0x10a: v10a = CALLDATALOAD v108(0x4)
    0x10b: v10b = AND v10a, v107(0xffffffffffffffffffffffffffffffffffffffff)
    0x10c: v10c(0x447) = CONST 
    0x10f: v10f_0 = CALLPRIVATE v10c(0x447), v10b, vfd(0xadfa)

    Begin block 0xadfa
    prev=[0xfb], succ=[]
    =================================
    0xadfb: vadfb(0x40) = CONST 
    0xadfe: vadfe = MLOAD vadfb(0x40)
    0xae01: MSTORE vadfe, v10f_0
    0xae02: vae02 = MLOAD vadfb(0x40)
    0xae06: vae06 = SUB vadfe, vae02
    0xae07: vae07(0x20) = CONST 
    0xae09: vae09 = ADD vae07(0x20), vae06
    0xae0b: RETURN vae02, vae09

}

