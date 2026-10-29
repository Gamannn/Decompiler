// ---- Gigahorse recovered facts ----
// Contract: b04_contract_198
// Public functions (5):
//   fallback()  [0x00000000]
//   getInfo()  [0x5a9b0b89]
//   invest()  [0xe8b5e51f]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (1):
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xe688]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xb488: vb488(0xe688) = CONST 
    0xb4a8: JUMPI vb488(0xe688), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xf088]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3ccfd60b) = CONST 
    0x3c: v3c = EQ v37(0x3ccfd60b), v35
    0xbe88: vbe88(0xf088) = CONST 
    0xbea8: JUMPI vbe88(0xf088), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xfa88]
    =================================
    0x42: v42(0x5a9b0b89) = CONST 
    0x47: v47 = EQ v42(0x5a9b0b89), v35
    0xc888: vc888(0xfa88) = CONST 
    0xc8a8: JUMPI vc888(0xfa88), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x10488]
    =================================
    0x4d: v4d(0xe8b5e51f) = CONST 
    0x52: v52 = EQ v4d(0xe8b5e51f), v35
    0xd288: vd288(0x10488) = CONST 
    0xd2a8: JUMPI vd288(0x10488), v52

    Begin block 0x57
    prev=[0x4c], succ=[0xe688, 0x10e88]
    =================================
    0x58: v58(0xf2fde38b) = CONST 
    0x5d: v5d = EQ v58(0xf2fde38b), v35
    0xdc88: vdc88(0x10e88) = CONST 
    0xdca8: JUMPI vdc88(0x10e88), v5d

    Begin block 0xe688
    prev=[0x0, 0x57], succ=[]
    =================================
    0xe6a8: ve6a8(0x62) = CONST 
    0xe6c8: CALLPRIVATE ve6a8(0x62)

    Begin block 0x10e88
    prev=[0x57], succ=[]
    =================================
    0x10ea8: v10ea8(0xc6) = CONST 
    0x10ec8: CALLPRIVATE v10ea8(0xc6)

    Begin block 0x10488
    prev=[0x4c], succ=[]
    =================================
    0x104a8: v104a8(0xbc) = CONST 
    0x104c8: CALLPRIVATE v104a8(0xbc)

    Begin block 0xfa88
    prev=[0x41], succ=[]
    =================================
    0xfaa8: vfaa8(0x83) = CONST 
    0xfac8: CALLPRIVATE vfaa8(0x83)

    Begin block 0xf088
    prev=[0xd], succ=[]
    =================================
    0xf0a8: vf0a8(0x6c) = CONST 
    0xf0c8: CALLPRIVATE vf0a8(0x6c)

}

function 0x109(v109arg0) private {
    Begin block 0x109
    prev=[], succ=[0x11c, 0x120]
    =================================
    0x10a: v10a(0x0) = CONST 
    0x10c: v10c(0x2386f26fc10000) = CONST 
    0x114: v114 = CALLVALUE 
    0x115: v115 = GT v114, v10c(0x2386f26fc10000)
    0x116: v116 = ISZERO v115
    0x117: v117 = ISZERO v116
    0x118: v118(0x120) = CONST 
    0x11b: JUMPI v118(0x120), v117

    Begin block 0x11c
    prev=[0x109], succ=[]
    =================================
    0x11c: v11c(0x0) = CONST 
    0x11f: REVERT v11c(0x0), v11c(0x0)

    Begin block 0x120
    prev=[0x109], succ=[0x16f]
    =================================
    0x121: v121(0x0) = CONST 
    0x125: v125 = SLOAD v121(0x0)
    0x127: v127(0x100) = CONST 
    0x12a: v12a(0x1) = EXP v127(0x100), v121(0x0)
    0x12c: v12c = DIV v125, v12a(0x1)
    0x12d: v12d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142: v142 = AND v12d(0xffffffffffffffffffffffffffffffffffffffff), v12c
    0x143: v143(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158: v158 = AND v143(0xffffffffffffffffffffffffffffffffffffffff), v142
    0x159: v159(0x8fc) = CONST 
    0x15c: v15c(0x16f) = CONST 
    0x15f: v15f(0x5) = CONST 
    0x161: v161 = CALLVALUE 
    0x162: v162(0xb4f) = CONST 
    0x168: v168(0xffffffff) = CONST 
    0x16d: v16d(0xb4f) = AND v168(0xffffffff), v162(0xb4f)
    0x16e: v16e_0 = CALLPRIVATE v16d(0xb4f), v15f(0x5), v161, v15c(0x16f)

    Begin block 0x16f
    prev=[0x120], succ=[0x191, 0x19a]
    =================================
    0x172: v172 = ISZERO v16e_0
    0x173: v173 = MUL v172, v159(0x8fc)
    0x175: v175(0x40) = CONST 
    0x177: v177 = MLOAD v175(0x40)
    0x178: v178(0x0) = CONST 
    0x17a: v17a(0x40) = CONST 
    0x17c: v17c = MLOAD v17a(0x40)
    0x17f: v17f = SUB v177, v17c
    0x184: v184 = CALL v173, v158, v16e_0, v17c, v17f, v17c, v178(0x0)
    0x18a: v18a = ISZERO v184
    0x18c: v18c = ISZERO v18a
    0x18d: v18d(0x19a) = CONST 
    0x190: JUMPI v18d(0x19a), v18c

    Begin block 0x191
    prev=[0x16f], succ=[]
    =================================
    0x191: v191 = RETURNDATASIZE 
    0x192: v192(0x0) = CONST 
    0x195: RETURNDATACOPY v192(0x0), v192(0x0), v191
    0x196: v196 = RETURNDATASIZE 
    0x197: v197(0x0) = CONST 
    0x199: REVERT v197(0x0), v196

    Begin block 0x19a
    prev=[0x16f], succ=[0x1e4, 0x500]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19e: v19e(0x1) = CONST 
    0x1a0: v1a0(0x0) = CONST 
    0x1a2: v1a2 = CALLER 
    0x1a3: v1a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b8: v1b8 = AND v1a3(0xffffffffffffffffffffffffffffffffffffffff), v1a2
    0x1b9: v1b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ce: v1ce = AND v1b9(0xffffffffffffffffffffffffffffffffffffffff), v1b8
    0x1d0: MSTORE v1a0(0x0), v1ce
    0x1d1: v1d1(0x20) = CONST 
    0x1d3: v1d3(0x20) = ADD v1d1(0x20), v1a0(0x0)
    0x1d6: MSTORE v1d3(0x20), v19e(0x1)
    0x1d7: v1d7(0x20) = CONST 
    0x1d9: v1d9(0x40) = ADD v1d7(0x20), v1d3(0x20)
    0x1da: v1da(0x0) = CONST 
    0x1dc: v1dc = SHA3 v1da(0x0), v1d9(0x40)
    0x1dd: v1dd = SLOAD v1dc
    0x1de: v1de = GT v1dd, v19c(0x0)
    0x1df: v1df = ISZERO v1de
    0x1e0: v1e0(0x500) = CONST 
    0x1e3: JUMPI v1e0(0x500), v1df

    Begin block 0x1e4
    prev=[0x19a], succ=[0x245]
    =================================
    0x1e4: v1e4(0x339) = CONST 
    0x1e7: v1e7(0x15180) = CONST 
    0x1eb: v1eb(0x32b) = CONST 
    0x1ee: v1ee(0x253) = CONST 
    0x1f1: v1f1(0x64) = CONST 
    0x1f3: v1f3(0x245) = CONST 
    0x1f6: v1f6(0x3) = CONST 
    0x1f8: v1f8(0x1) = CONST 
    0x1fa: v1fa(0x0) = CONST 
    0x1fc: v1fc = CALLER 
    0x1fd: v1fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x212: v212 = AND v1fd(0xffffffffffffffffffffffffffffffffffffffff), v1fc
    0x213: v213(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x228: v228 = AND v213(0xffffffffffffffffffffffffffffffffffffffff), v212
    0x22a: MSTORE v1fa(0x0), v228
    0x22b: v22b(0x20) = CONST 
    0x22d: v22d(0x20) = ADD v22b(0x20), v1fa(0x0)
    0x230: MSTORE v22d(0x20), v1f8(0x1)
    0x231: v231(0x20) = CONST 
    0x233: v233(0x40) = ADD v231(0x20), v22d(0x20)
    0x234: v234(0x0) = CONST 
    0x236: v236 = SHA3 v234(0x0), v233(0x40)
    0x237: v237 = SLOAD v236
    0x238: v238(0xb79) = CONST 
    0x23e: v23e(0xffffffff) = CONST 
    0x243: v243(0xb79) = AND v23e(0xffffffff), v238(0xb79)
    0x244: v244_0 = CALLPRIVATE v243(0xb79), v1f6(0x3), v237, v1f3(0x245)

    Begin block 0x245
    prev=[0x1e4], succ=[0x253]
    =================================
    0x246: v246(0xb4f) = CONST 
    0x24c: v24c(0xffffffff) = CONST 
    0x251: v251(0xb4f) = AND v24c(0xffffffff), v246(0xb4f)
    0x252: v252_0 = CALLPRIVATE v251(0xb4f), v1f1(0x64), v244_0, v1ee(0x253)

    Begin block 0x253
    prev=[0x245], succ=[0x2af]
    =================================
    0x254: v254(0x31d) = CONST 
    0x257: v257(0x2bd) = CONST 
    0x25a: v25a(0x15180) = CONST 
    0x25e: v25e(0x2af) = CONST 
    0x261: v261(0x3) = CONST 
    0x263: v263(0x0) = CONST 
    0x265: v265 = CALLER 
    0x266: v266(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27b: v27b = AND v266(0xffffffffffffffffffffffffffffffffffffffff), v265
    0x27c: v27c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x291: v291 = AND v27c(0xffffffffffffffffffffffffffffffffffffffff), v27b
    0x293: MSTORE v263(0x0), v291
    0x294: v294(0x20) = CONST 
    0x296: v296(0x20) = ADD v294(0x20), v263(0x0)
    0x299: MSTORE v296(0x20), v261(0x3)
    0x29a: v29a(0x20) = CONST 
    0x29c: v29c(0x40) = ADD v29a(0x20), v296(0x20)
    0x29d: v29d(0x0) = CONST 
    0x29f: v29f = SHA3 v29d(0x0), v29c(0x40)
    0x2a0: v2a0 = SLOAD v29f
    0x2a1: v2a1 = TIMESTAMP 
    0x2a2: v2a2(0xbb7) = CONST 
    0x2a8: v2a8(0xffffffff) = CONST 
    0x2ad: v2ad(0xbb7) = AND v2a8(0xffffffff), v2a2(0xbb7)
    0x2ae: v2ae_0 = CALLPRIVATE v2ad(0xbb7), v2a0, v2a1, v25e(0x2af)

    Begin block 0x2af
    prev=[0x253], succ=[0x2bd]
    =================================
    0x2b0: v2b0(0xbd8) = CONST 
    0x2b6: v2b6(0xffffffff) = CONST 
    0x2bb: v2bb(0xbd8) = AND v2b6(0xffffffff), v2b0(0xbd8)
    0x2bc: v2bc_0 = CALLPRIVATE v2bb(0xbd8), v25a(0x15180), v2ae_0, v257(0x2bd)

    Begin block 0x2bd
    prev=[0x2af], succ=[0x30f]
    =================================
    0x2be: v2be(0x30f) = CONST 
    0x2c1: v2c1(0x3) = CONST 
    0x2c3: v2c3(0x0) = CONST 
    0x2c5: v2c5 = CALLER 
    0x2c6: v2c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2db: v2db = AND v2c6(0xffffffffffffffffffffffffffffffffffffffff), v2c5
    0x2dc: v2dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f1: v2f1 = AND v2dc(0xffffffffffffffffffffffffffffffffffffffff), v2db
    0x2f3: MSTORE v2c3(0x0), v2f1
    0x2f4: v2f4(0x20) = CONST 
    0x2f6: v2f6(0x20) = ADD v2f4(0x20), v2c3(0x0)
    0x2f9: MSTORE v2f6(0x20), v2c1(0x3)
    0x2fa: v2fa(0x20) = CONST 
    0x2fc: v2fc(0x40) = ADD v2fa(0x20), v2f6(0x20)
    0x2fd: v2fd(0x0) = CONST 
    0x2ff: v2ff = SHA3 v2fd(0x0), v2fc(0x40)
    0x300: v300 = SLOAD v2ff
    0x301: v301 = TIMESTAMP 
    0x302: v302(0xbb7) = CONST 
    0x308: v308(0xffffffff) = CONST 
    0x30d: v30d(0xbb7) = AND v308(0xffffffff), v302(0xbb7)
    0x30e: v30e_0 = CALLPRIVATE v30d(0xbb7), v300, v301, v2be(0x30f)

    Begin block 0x30f
    prev=[0x2bd], succ=[0x31d]
    =================================
    0x310: v310(0xbb7) = CONST 
    0x316: v316(0xffffffff) = CONST 
    0x31b: v31b(0xbb7) = AND v316(0xffffffff), v310(0xbb7)
    0x31c: v31c_0 = CALLPRIVATE v31b(0xbb7), v2bc_0, v30e_0, v254(0x31d)

    Begin block 0x31d
    prev=[0x30f], succ=[0x32b]
    =================================
    0x31e: v31e(0xb79) = CONST 
    0x324: v324(0xffffffff) = CONST 
    0x329: v329(0xb79) = AND v324(0xffffffff), v31e(0xb79)
    0x32a: v32a_0 = CALLPRIVATE v329(0xb79), v252_0, v31c_0, v1eb(0x32b)

    Begin block 0x32b
    prev=[0x31d], succ=[0x339]
    =================================
    0x32c: v32c(0xb4f) = CONST 
    0x332: v332(0xffffffff) = CONST 
    0x337: v337(0xb4f) = AND v332(0xffffffff), v32c(0xb4f)
    0x338: v338_0 = CALLPRIVATE v337(0xb4f), v1e7(0x15180), v32a_0, v1e4(0x339)

    Begin block 0x339
    prev=[0x32b], succ=[0x346, 0x422]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x33f: v33f = EQ v338_0, v33c(0x0)
    0x340: v340 = ISZERO v33f
    0x341: v341 = ISZERO v340
    0x342: v342(0x422) = CONST 
    0x345: JUMPI v342(0x422), v341

    Begin block 0x346
    prev=[0x339], succ=[0x397]
    =================================
    0x346: v346(0x397) = CONST 
    0x34a: v34a(0x2) = CONST 
    0x34c: v34c(0x0) = CONST 
    0x34e: v34e = CALLER 
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x364: v364 = AND v34f(0xffffffffffffffffffffffffffffffffffffffff), v34e
    0x365: v365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37a: v37a = AND v365(0xffffffffffffffffffffffffffffffffffffffff), v364
    0x37c: MSTORE v34c(0x0), v37a
    0x37d: v37d(0x20) = CONST 
    0x37f: v37f(0x20) = ADD v37d(0x20), v34c(0x0)
    0x382: MSTORE v37f(0x20), v34a(0x2)
    0x383: v383(0x20) = CONST 
    0x385: v385(0x40) = ADD v383(0x20), v37f(0x20)
    0x386: v386(0x0) = CONST 
    0x388: v388 = SHA3 v386(0x0), v385(0x40)
    0x389: v389 = SLOAD v388
    0x38a: v38a(0xbfd) = CONST 
    0x390: v390(0xffffffff) = CONST 
    0x395: v395(0xbfd) = AND v390(0xffffffff), v38a(0xbfd)
    0x396: v396_0 = CALLPRIVATE v395(0xbfd), v338_0, v389, v346(0x397)

    Begin block 0x397
    prev=[0x346], succ=[0x417, 0x420]
    =================================
    0x398: v398(0x2) = CONST 
    0x39a: v39a(0x0) = CONST 
    0x39c: v39c = CALLER 
    0x39d: v39d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b2: v3b2 = AND v39d(0xffffffffffffffffffffffffffffffffffffffff), v39c
    0x3b3: v3b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c8: v3c8 = AND v3b3(0xffffffffffffffffffffffffffffffffffffffff), v3b2
    0x3ca: MSTORE v39a(0x0), v3c8
    0x3cb: v3cb(0x20) = CONST 
    0x3cd: v3cd(0x20) = ADD v3cb(0x20), v39a(0x0)
    0x3d0: MSTORE v3cd(0x20), v398(0x2)
    0x3d1: v3d1(0x20) = CONST 
    0x3d3: v3d3(0x40) = ADD v3d1(0x20), v3cd(0x20)
    0x3d4: v3d4(0x0) = CONST 
    0x3d6: v3d6 = SHA3 v3d4(0x0), v3d3(0x40)
    0x3d9: SSTORE v3d6, v396_0
    0x3db: v3db = CALLER 
    0x3dc: v3dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f1: v3f1 = AND v3dc(0xffffffffffffffffffffffffffffffffffffffff), v3db
    0x3f2: v3f2(0x8fc) = CONST 
    0x3f8: v3f8 = ISZERO v338_0
    0x3f9: v3f9 = MUL v3f8, v3f2(0x8fc)
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x3fe: v3fe(0x0) = CONST 
    0x400: v400(0x40) = CONST 
    0x402: v402 = MLOAD v400(0x40)
    0x405: v405 = SUB v3fd, v402
    0x40a: v40a = CALL v3f9, v3f1, v338_0, v402, v405, v402, v3fe(0x0)
    0x410: v410 = ISZERO v40a
    0x412: v412 = ISZERO v410
    0x413: v413(0x420) = CONST 
    0x416: JUMPI v413(0x420), v412

    Begin block 0x417
    prev=[0x397], succ=[]
    =================================
    0x417: v417 = RETURNDATASIZE 
    0x418: v418(0x0) = CONST 
    0x41b: RETURNDATACOPY v418(0x0), v418(0x0), v417
    0x41c: v41c = RETURNDATASIZE 
    0x41d: v41d(0x0) = CONST 
    0x41f: REVERT v41d(0x0), v41c

    Begin block 0x420
    prev=[0x397], succ=[0x422]
    =================================
    0x18b2: v18b2(0x422) = CONST 
    0x18d2: JUMP v18b2(0x422)

    Begin block 0x422
    prev=[0x339, 0x420], succ=[0x4b8]
    =================================
    0x423: v423 = TIMESTAMP 
    0x424: v424(0x3) = CONST 
    0x426: v426(0x0) = CONST 
    0x428: v428 = CALLER 
    0x429: v429(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43e: v43e = AND v429(0xffffffffffffffffffffffffffffffffffffffff), v428
    0x43f: v43f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x454: v454 = AND v43f(0xffffffffffffffffffffffffffffffffffffffff), v43e
    0x456: MSTORE v426(0x0), v454
    0x457: v457(0x20) = CONST 
    0x459: v459(0x20) = ADD v457(0x20), v426(0x0)
    0x45c: MSTORE v459(0x20), v424(0x3)
    0x45d: v45d(0x20) = CONST 
    0x45f: v45f(0x40) = ADD v45d(0x20), v459(0x20)
    0x460: v460(0x0) = CONST 
    0x462: v462 = SHA3 v460(0x0), v45f(0x40)
    0x465: SSTORE v462, v423
    0x467: v467(0x4b8) = CONST 
    0x46a: v46a = CALLVALUE 
    0x46b: v46b(0x1) = CONST 
    0x46d: v46d(0x0) = CONST 
    0x46f: v46f = CALLER 
    0x470: v470(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x485: v485 = AND v470(0xffffffffffffffffffffffffffffffffffffffff), v46f
    0x486: v486(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49b: v49b = AND v486(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x49d: MSTORE v46d(0x0), v49b
    0x49e: v49e(0x20) = CONST 
    0x4a0: v4a0(0x20) = ADD v49e(0x20), v46d(0x0)
    0x4a3: MSTORE v4a0(0x20), v46b(0x1)
    0x4a4: v4a4(0x20) = CONST 
    0x4a6: v4a6(0x40) = ADD v4a4(0x20), v4a0(0x20)
    0x4a7: v4a7(0x0) = CONST 
    0x4a9: v4a9 = SHA3 v4a7(0x0), v4a6(0x40)
    0x4aa: v4aa = SLOAD v4a9
    0x4ab: v4ab(0xbfd) = CONST 
    0x4b1: v4b1(0xffffffff) = CONST 
    0x4b6: v4b6(0xbfd) = AND v4b1(0xffffffff), v4ab(0xbfd)
    0x4b7: v4b7_0 = CALLPRIVATE v4b6(0xbfd), v46a, v4aa, v467(0x4b8)

    Begin block 0x4b8
    prev=[0x422], succ=[0x59c4]
    =================================
    0x4b9: v4b9(0x1) = CONST 
    0x4bb: v4bb(0x0) = CONST 
    0x4bd: v4bd = CALLER 
    0x4be: v4be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d3: v4d3 = AND v4be(0xffffffffffffffffffffffffffffffffffffffff), v4bd
    0x4d4: v4d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e9: v4e9 = AND v4d4(0xffffffffffffffffffffffffffffffffffffffff), v4d3
    0x4eb: MSTORE v4bb(0x0), v4e9
    0x4ec: v4ec(0x20) = CONST 
    0x4ee: v4ee(0x20) = ADD v4ec(0x20), v4bb(0x0)
    0x4f1: MSTORE v4ee(0x20), v4b9(0x1)
    0x4f2: v4f2(0x20) = CONST 
    0x4f4: v4f4(0x40) = ADD v4f2(0x20), v4ee(0x20)
    0x4f5: v4f5(0x0) = CONST 
    0x4f7: v4f7 = SHA3 v4f5(0x0), v4f4(0x40)
    0x4fa: SSTORE v4f7, v4b7_0
    0x4fc: v4fc(0x59c4) = CONST 
    0x4ff: JUMP v4fc(0x59c4)

    Begin block 0x59c4
    prev=[0x4b8], succ=[]
    =================================
    0x59c6: RETURNPRIVATE v109arg0

    Begin block 0x500
    prev=[0x19a], succ=[0x5a32]
    =================================
    0x501: v501 = TIMESTAMP 
    0x502: v502(0x3) = CONST 
    0x504: v504(0x0) = CONST 
    0x506: v506 = CALLER 
    0x507: v507(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x51c: v51c = AND v507(0xffffffffffffffffffffffffffffffffffffffff), v506
    0x51d: v51d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x532: v532 = AND v51d(0xffffffffffffffffffffffffffffffffffffffff), v51c
    0x534: MSTORE v504(0x0), v532
    0x535: v535(0x20) = CONST 
    0x537: v537(0x20) = ADD v535(0x20), v504(0x0)
    0x53a: MSTORE v537(0x20), v502(0x3)
    0x53b: v53b(0x20) = CONST 
    0x53d: v53d(0x40) = ADD v53b(0x20), v537(0x20)
    0x53e: v53e(0x0) = CONST 
    0x540: v540 = SHA3 v53e(0x0), v53d(0x40)
    0x543: SSTORE v540, v501
    0x545: v545 = CALLVALUE 
    0x546: v546(0x1) = CONST 
    0x548: v548(0x0) = CONST 
    0x54a: v54a = CALLER 
    0x54b: v54b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x560: v560 = AND v54b(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0x561: v561(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x576: v576 = AND v561(0xffffffffffffffffffffffffffffffffffffffff), v560
    0x578: MSTORE v548(0x0), v576
    0x579: v579(0x20) = CONST 
    0x57b: v57b(0x20) = ADD v579(0x20), v548(0x0)
    0x57e: MSTORE v57b(0x20), v546(0x1)
    0x57f: v57f(0x20) = CONST 
    0x581: v581(0x40) = ADD v57f(0x20), v57b(0x20)
    0x582: v582(0x0) = CONST 
    0x584: v584 = SHA3 v582(0x0), v581(0x40)
    0x587: SSTORE v584, v545
    0x22b2: v22b2(0x5a32) = CONST 
    0x22d2: JUMP v22b2(0x5a32)

    Begin block 0x5a32
    prev=[0x500], succ=[]
    =================================
    0x5a34: RETURNPRIVATE v109arg0

}

function 0x58c(v58carg0) private {
    Begin block 0x58c
    prev=[], succ=[0x5f0]
    =================================
    0x58d: v58d(0x0) = CONST 
    0x58f: v58f(0x6e4) = CONST 
    0x592: v592(0x15180) = CONST 
    0x596: v596(0x6d6) = CONST 
    0x599: v599(0x5fe) = CONST 
    0x59c: v59c(0x64) = CONST 
    0x59e: v59e(0x5f0) = CONST 
    0x5a1: v5a1(0x3) = CONST 
    0x5a3: v5a3(0x1) = CONST 
    0x5a5: v5a5(0x0) = CONST 
    0x5a7: v5a7 = CALLER 
    0x5a8: v5a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5bd: v5bd = AND v5a8(0xffffffffffffffffffffffffffffffffffffffff), v5a7
    0x5be: v5be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d3: v5d3 = AND v5be(0xffffffffffffffffffffffffffffffffffffffff), v5bd
    0x5d5: MSTORE v5a5(0x0), v5d3
    0x5d6: v5d6(0x20) = CONST 
    0x5d8: v5d8(0x20) = ADD v5d6(0x20), v5a5(0x0)
    0x5db: MSTORE v5d8(0x20), v5a3(0x1)
    0x5dc: v5dc(0x20) = CONST 
    0x5de: v5de(0x40) = ADD v5dc(0x20), v5d8(0x20)
    0x5df: v5df(0x0) = CONST 
    0x5e1: v5e1 = SHA3 v5df(0x0), v5de(0x40)
    0x5e2: v5e2 = SLOAD v5e1
    0x5e3: v5e3(0xb79) = CONST 
    0x5e9: v5e9(0xffffffff) = CONST 
    0x5ee: v5ee(0xb79) = AND v5e9(0xffffffff), v5e3(0xb79)
    0x5ef: v5ef_0 = CALLPRIVATE v5ee(0xb79), v5a1(0x3), v5e2, v59e(0x5f0)

    Begin block 0x5f0
    prev=[0x58c], succ=[0x5fe]
    =================================
    0x5f1: v5f1(0xb4f) = CONST 
    0x5f7: v5f7(0xffffffff) = CONST 
    0x5fc: v5fc(0xb4f) = AND v5f7(0xffffffff), v5f1(0xb4f)
    0x5fd: v5fd_0 = CALLPRIVATE v5fc(0xb4f), v59c(0x64), v5ef_0, v599(0x5fe)

    Begin block 0x5fe
    prev=[0x5f0], succ=[0x65a]
    =================================
    0x5ff: v5ff(0x6c8) = CONST 
    0x602: v602(0x668) = CONST 
    0x605: v605(0x15180) = CONST 
    0x609: v609(0x65a) = CONST 
    0x60c: v60c(0x3) = CONST 
    0x60e: v60e(0x0) = CONST 
    0x610: v610 = CALLER 
    0x611: v611(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x626: v626 = AND v611(0xffffffffffffffffffffffffffffffffffffffff), v610
    0x627: v627(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63c: v63c = AND v627(0xffffffffffffffffffffffffffffffffffffffff), v626
    0x63e: MSTORE v60e(0x0), v63c
    0x63f: v63f(0x20) = CONST 
    0x641: v641(0x20) = ADD v63f(0x20), v60e(0x0)
    0x644: MSTORE v641(0x20), v60c(0x3)
    0x645: v645(0x20) = CONST 
    0x647: v647(0x40) = ADD v645(0x20), v641(0x20)
    0x648: v648(0x0) = CONST 
    0x64a: v64a = SHA3 v648(0x0), v647(0x40)
    0x64b: v64b = SLOAD v64a
    0x64c: v64c = TIMESTAMP 
    0x64d: v64d(0xbb7) = CONST 
    0x653: v653(0xffffffff) = CONST 
    0x658: v658(0xbb7) = AND v653(0xffffffff), v64d(0xbb7)
    0x659: v659_0 = CALLPRIVATE v658(0xbb7), v64b, v64c, v609(0x65a)

    Begin block 0x65a
    prev=[0x5fe], succ=[0x668]
    =================================
    0x65b: v65b(0xbd8) = CONST 
    0x661: v661(0xffffffff) = CONST 
    0x666: v666(0xbd8) = AND v661(0xffffffff), v65b(0xbd8)
    0x667: v667_0 = CALLPRIVATE v666(0xbd8), v605(0x15180), v659_0, v602(0x668)

    Begin block 0x668
    prev=[0x65a], succ=[0x6ba]
    =================================
    0x669: v669(0x6ba) = CONST 
    0x66c: v66c(0x3) = CONST 
    0x66e: v66e(0x0) = CONST 
    0x670: v670 = CALLER 
    0x671: v671(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x686: v686 = AND v671(0xffffffffffffffffffffffffffffffffffffffff), v670
    0x687: v687(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69c: v69c = AND v687(0xffffffffffffffffffffffffffffffffffffffff), v686
    0x69e: MSTORE v66e(0x0), v69c
    0x69f: v69f(0x20) = CONST 
    0x6a1: v6a1(0x20) = ADD v69f(0x20), v66e(0x0)
    0x6a4: MSTORE v6a1(0x20), v66c(0x3)
    0x6a5: v6a5(0x20) = CONST 
    0x6a7: v6a7(0x40) = ADD v6a5(0x20), v6a1(0x20)
    0x6a8: v6a8(0x0) = CONST 
    0x6aa: v6aa = SHA3 v6a8(0x0), v6a7(0x40)
    0x6ab: v6ab = SLOAD v6aa
    0x6ac: v6ac = TIMESTAMP 
    0x6ad: v6ad(0xbb7) = CONST 
    0x6b3: v6b3(0xffffffff) = CONST 
    0x6b8: v6b8(0xbb7) = AND v6b3(0xffffffff), v6ad(0xbb7)
    0x6b9: v6b9_0 = CALLPRIVATE v6b8(0xbb7), v6ab, v6ac, v669(0x6ba)

    Begin block 0x6ba
    prev=[0x668], succ=[0x6c8]
    =================================
    0x6bb: v6bb(0xbb7) = CONST 
    0x6c1: v6c1(0xffffffff) = CONST 
    0x6c6: v6c6(0xbb7) = AND v6c1(0xffffffff), v6bb(0xbb7)
    0x6c7: v6c7_0 = CALLPRIVATE v6c6(0xbb7), v667_0, v6b9_0, v5ff(0x6c8)

    Begin block 0x6c8
    prev=[0x6ba], succ=[0x6d6]
    =================================
    0x6c9: v6c9(0xb79) = CONST 
    0x6cf: v6cf(0xffffffff) = CONST 
    0x6d4: v6d4(0xb79) = AND v6cf(0xffffffff), v6c9(0xb79)
    0x6d5: v6d5_0 = CALLPRIVATE v6d4(0xb79), v5fd_0, v6c7_0, v596(0x6d6)

    Begin block 0x6d6
    prev=[0x6c8], succ=[0x6e4]
    =================================
    0x6d7: v6d7(0xb4f) = CONST 
    0x6dd: v6dd(0xffffffff) = CONST 
    0x6e2: v6e2(0xb4f) = AND v6dd(0xffffffff), v6d7(0xb4f)
    0x6e3: v6e3_0 = CALLPRIVATE v6e2(0xb4f), v592(0x15180), v6d5_0, v58f(0x6e4)

    Begin block 0x6e4
    prev=[0x6d6], succ=[0x6f0, 0x6f4]
    =================================
    0x6e7: v6e7(0x0) = CONST 
    0x6ea: v6ea = EQ v6e3_0, v6e7(0x0)
    0x6eb: v6eb = ISZERO v6ea
    0x6ec: v6ec(0x6f4) = CONST 
    0x6ef: JUMPI v6ec(0x6f4), v6eb

    Begin block 0x6f0
    prev=[0x6e4], succ=[]
    =================================
    0x6f0: v6f0(0x0) = CONST 
    0x6f3: REVERT v6f0(0x0), v6f0(0x0)

    Begin block 0x6f4
    prev=[0x6e4], succ=[0x746]
    =================================
    0x6f5: v6f5(0x746) = CONST 
    0x6f9: v6f9(0x2) = CONST 
    0x6fb: v6fb(0x0) = CONST 
    0x6fd: v6fd = CALLER 
    0x6fe: v6fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x713: v713 = AND v6fe(0xffffffffffffffffffffffffffffffffffffffff), v6fd
    0x714: v714(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x729: v729 = AND v714(0xffffffffffffffffffffffffffffffffffffffff), v713
    0x72b: MSTORE v6fb(0x0), v729
    0x72c: v72c(0x20) = CONST 
    0x72e: v72e(0x20) = ADD v72c(0x20), v6fb(0x0)
    0x731: MSTORE v72e(0x20), v6f9(0x2)
    0x732: v732(0x20) = CONST 
    0x734: v734(0x40) = ADD v732(0x20), v72e(0x20)
    0x735: v735(0x0) = CONST 
    0x737: v737 = SHA3 v735(0x0), v734(0x40)
    0x738: v738 = SLOAD v737
    0x739: v739(0xbfd) = CONST 
    0x73f: v73f(0xffffffff) = CONST 
    0x744: v744(0xbfd) = AND v73f(0xffffffff), v739(0xbfd)
    0x745: v745_0 = CALLPRIVATE v744(0xbfd), v6e3_0, v738, v6f5(0x746)

    Begin block 0x746
    prev=[0x6f4], succ=[0x7e5]
    =================================
    0x747: v747(0x2) = CONST 
    0x749: v749(0x0) = CONST 
    0x74b: v74b = CALLER 
    0x74c: v74c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x761: v761 = AND v74c(0xffffffffffffffffffffffffffffffffffffffff), v74b
    0x762: v762(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x777: v777 = AND v762(0xffffffffffffffffffffffffffffffffffffffff), v761
    0x779: MSTORE v749(0x0), v777
    0x77a: v77a(0x20) = CONST 
    0x77c: v77c(0x20) = ADD v77a(0x20), v749(0x0)
    0x77f: MSTORE v77c(0x20), v747(0x2)
    0x780: v780(0x20) = CONST 
    0x782: v782(0x40) = ADD v780(0x20), v77c(0x20)
    0x783: v783(0x0) = CONST 
    0x785: v785 = SHA3 v783(0x0), v782(0x40)
    0x788: SSTORE v785, v745_0
    0x78a: v78a(0x802) = CONST 
    0x78d: v78d(0x7f3) = CONST 
    0x790: v790(0x15180) = CONST 
    0x794: v794(0x7e5) = CONST 
    0x797: v797(0x3) = CONST 
    0x799: v799(0x0) = CONST 
    0x79b: v79b = CALLER 
    0x79c: v79c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b1: v7b1 = AND v79c(0xffffffffffffffffffffffffffffffffffffffff), v79b
    0x7b2: v7b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c7: v7c7 = AND v7b2(0xffffffffffffffffffffffffffffffffffffffff), v7b1
    0x7c9: MSTORE v799(0x0), v7c7
    0x7ca: v7ca(0x20) = CONST 
    0x7cc: v7cc(0x20) = ADD v7ca(0x20), v799(0x0)
    0x7cf: MSTORE v7cc(0x20), v797(0x3)
    0x7d0: v7d0(0x20) = CONST 
    0x7d2: v7d2(0x40) = ADD v7d0(0x20), v7cc(0x20)
    0x7d3: v7d3(0x0) = CONST 
    0x7d5: v7d5 = SHA3 v7d3(0x0), v7d2(0x40)
    0x7d6: v7d6 = SLOAD v7d5
    0x7d7: v7d7 = TIMESTAMP 
    0x7d8: v7d8(0xbb7) = CONST 
    0x7de: v7de(0xffffffff) = CONST 
    0x7e3: v7e3(0xbb7) = AND v7de(0xffffffff), v7d8(0xbb7)
    0x7e4: v7e4_0 = CALLPRIVATE v7e3(0xbb7), v7d6, v7d7, v794(0x7e5)

    Begin block 0x7e5
    prev=[0x746], succ=[0x7f3]
    =================================
    0x7e6: v7e6(0xbd8) = CONST 
    0x7ec: v7ec(0xffffffff) = CONST 
    0x7f1: v7f1(0xbd8) = AND v7ec(0xffffffff), v7e6(0xbd8)
    0x7f2: v7f2_0 = CALLPRIVATE v7f1(0xbd8), v790(0x15180), v7e4_0, v78d(0x7f3)

    Begin block 0x7f3
    prev=[0x7e5], succ=[0x802]
    =================================
    0x7f4: v7f4 = TIMESTAMP 
    0x7f5: v7f5(0xbb7) = CONST 
    0x7fb: v7fb(0xffffffff) = CONST 
    0x800: v800(0xbb7) = AND v7fb(0xffffffff), v7f5(0xbb7)
    0x801: v801_0 = CALLPRIVATE v800(0xbb7), v7f2_0, v7f4, v78a(0x802)

    Begin block 0x802
    prev=[0x7f3], succ=[0x882, 0x88b]
    =================================
    0x803: v803(0x3) = CONST 
    0x805: v805(0x0) = CONST 
    0x807: v807 = CALLER 
    0x808: v808(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81d: v81d = AND v808(0xffffffffffffffffffffffffffffffffffffffff), v807
    0x81e: v81e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x833: v833 = AND v81e(0xffffffffffffffffffffffffffffffffffffffff), v81d
    0x835: MSTORE v805(0x0), v833
    0x836: v836(0x20) = CONST 
    0x838: v838(0x20) = ADD v836(0x20), v805(0x0)
    0x83b: MSTORE v838(0x20), v803(0x3)
    0x83c: v83c(0x20) = CONST 
    0x83e: v83e(0x40) = ADD v83c(0x20), v838(0x20)
    0x83f: v83f(0x0) = CONST 
    0x841: v841 = SHA3 v83f(0x0), v83e(0x40)
    0x844: SSTORE v841, v801_0
    0x846: v846 = CALLER 
    0x847: v847(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x85c: v85c = AND v847(0xffffffffffffffffffffffffffffffffffffffff), v846
    0x85d: v85d(0x8fc) = CONST 
    0x863: v863 = ISZERO v6e3_0
    0x864: v864 = MUL v863, v85d(0x8fc)
    0x866: v866(0x40) = CONST 
    0x868: v868 = MLOAD v866(0x40)
    0x869: v869(0x0) = CONST 
    0x86b: v86b(0x40) = CONST 
    0x86d: v86d = MLOAD v86b(0x40)
    0x870: v870 = SUB v868, v86d
    0x875: v875 = CALL v864, v85c, v6e3_0, v86d, v870, v86d, v869(0x0)
    0x87b: v87b = ISZERO v875
    0x87d: v87d = ISZERO v87b
    0x87e: v87e(0x88b) = CONST 
    0x881: JUMPI v87e(0x88b), v87d

    Begin block 0x882
    prev=[0x802], succ=[]
    =================================
    0x882: v882 = RETURNDATASIZE 
    0x883: v883(0x0) = CONST 
    0x886: RETURNDATACOPY v883(0x0), v883(0x0), v882
    0x887: v887 = RETURNDATASIZE 
    0x888: v888(0x0) = CONST 
    0x88a: REVERT v888(0x0), v887

    Begin block 0x88b
    prev=[0x802], succ=[]
    =================================
    0x88e: RETURNPRIVATE v58carg0

}

function fallback()() public {
    Begin block 0x62
    prev=[], succ=[0x6a]
    =================================
    0x63: v63(0x6a) = CONST 
    0x66: v66(0x109) = CONST 
    0x69: CALLPRIVATE v66(0x109), v63(0x6a)

    Begin block 0x6a
    prev=[0x62], succ=[]
    =================================
    0x6b: STOP 

}

function withdraw()() public {
    Begin block 0x6c
    prev=[], succ=[0x74, 0x78]
    =================================
    0x6d: v6d = CALLVALUE 
    0x6f: v6f = ISZERO v6d
    0x70: v70(0x78) = CONST 
    0x73: JUMPI v70(0x78), v6f

    Begin block 0x74
    prev=[0x6c], succ=[]
    =================================
    0x74: v74(0x0) = CONST 
    0x77: REVERT v74(0x0), v74(0x0)

    Begin block 0x78
    prev=[0x6c], succ=[0x81]
    =================================
    0x7a: v7a(0x81) = CONST 
    0x7d: v7d(0x58c) = CONST 
    0x80: CALLPRIVATE v7d(0x58c), v7a(0x81)

    Begin block 0x81
    prev=[0x78], succ=[]
    =================================
    0x82: STOP 

}

function getInfo()() public {
    Begin block 0x83
    prev=[], succ=[0x8b, 0x8f]
    =================================
    0x84: v84 = CALLVALUE 
    0x86: v86 = ISZERO v84
    0x87: v87(0x8f) = CONST 
    0x8a: JUMPI v87(0x8f), v86

    Begin block 0x8b
    prev=[0x83], succ=[]
    =================================
    0x8b: v8b(0x0) = CONST 
    0x8e: REVERT v8b(0x0), v8b(0x0)

    Begin block 0x8f
    prev=[0x83], succ=[0x98]
    =================================
    0x91: v91(0x98) = CONST 
    0x94: v94(0x88f) = CONST 
    0x97: v97_0, v97_1, v97_2 = CALLPRIVATE v94(0x88f), v91(0x98)

    Begin block 0x98
    prev=[0x8f], succ=[]
    =================================
    0x99: v99(0x40) = CONST 
    0x9b: v9b = MLOAD v99(0x40)
    0x9f: MSTORE v9b, v97_2
    0xa0: va0(0x20) = CONST 
    0xa2: va2 = ADD va0(0x20), v9b
    0xa5: MSTORE va2, v97_1
    0xa6: va6(0x20) = CONST 
    0xa8: va8 = ADD va6(0x20), va2
    0xab: MSTORE va8, v97_0
    0xac: vac(0x20) = CONST 
    0xae: vae = ADD vac(0x20), va8
    0xb4: vb4(0x40) = CONST 
    0xb6: vb6 = MLOAD vb4(0x40)
    0xb9: vb9 = SUB vae, vb6
    0xbb: RETURN vb6, vb9

}

function 0x88f(v88farg0) private {
    Begin block 0x88f
    prev=[], succ=[0x97a]
    =================================
    0x890: v890(0x0) = CONST 
    0x893: v893(0x0) = CONST 
    0x895: v895(0x1) = CONST 
    0x897: v897(0x0) = CONST 
    0x899: v899 = CALLER 
    0x89a: v89a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8af: v8af = AND v89a(0xffffffffffffffffffffffffffffffffffffffff), v899
    0x8b0: v8b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c5: v8c5 = AND v8b0(0xffffffffffffffffffffffffffffffffffffffff), v8af
    0x8c7: MSTORE v897(0x0), v8c5
    0x8c8: v8c8(0x20) = CONST 
    0x8ca: v8ca(0x20) = ADD v8c8(0x20), v897(0x0)
    0x8cd: MSTORE v8ca(0x20), v895(0x1)
    0x8ce: v8ce(0x20) = CONST 
    0x8d0: v8d0(0x40) = ADD v8ce(0x20), v8ca(0x20)
    0x8d1: v8d1(0x0) = CONST 
    0x8d3: v8d3 = SHA3 v8d1(0x0), v8d0(0x40)
    0x8d4: v8d4 = SLOAD v8d3
    0x8d7: v8d7(0x2) = CONST 
    0x8d9: v8d9(0x0) = CONST 
    0x8db: v8db = CALLER 
    0x8dc: v8dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f1: v8f1 = AND v8dc(0xffffffffffffffffffffffffffffffffffffffff), v8db
    0x8f2: v8f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x907: v907 = AND v8f2(0xffffffffffffffffffffffffffffffffffffffff), v8f1
    0x909: MSTORE v8d9(0x0), v907
    0x90a: v90a(0x20) = CONST 
    0x90c: v90c(0x20) = ADD v90a(0x20), v8d9(0x0)
    0x90f: MSTORE v90c(0x20), v8d7(0x2)
    0x910: v910(0x20) = CONST 
    0x912: v912(0x40) = ADD v910(0x20), v90c(0x20)
    0x913: v913(0x0) = CONST 
    0x915: v915 = SHA3 v913(0x0), v912(0x40)
    0x916: v916 = SLOAD v915
    0x919: v919(0xa6e) = CONST 
    0x91c: v91c(0x15180) = CONST 
    0x920: v920(0xa60) = CONST 
    0x923: v923(0x988) = CONST 
    0x926: v926(0x64) = CONST 
    0x928: v928(0x97a) = CONST 
    0x92b: v92b(0x3) = CONST 
    0x92d: v92d(0x1) = CONST 
    0x92f: v92f(0x0) = CONST 
    0x931: v931 = CALLER 
    0x932: v932(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x947: v947 = AND v932(0xffffffffffffffffffffffffffffffffffffffff), v931
    0x948: v948(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95d: v95d = AND v948(0xffffffffffffffffffffffffffffffffffffffff), v947
    0x95f: MSTORE v92f(0x0), v95d
    0x960: v960(0x20) = CONST 
    0x962: v962(0x20) = ADD v960(0x20), v92f(0x0)
    0x965: MSTORE v962(0x20), v92d(0x1)
    0x966: v966(0x20) = CONST 
    0x968: v968(0x40) = ADD v966(0x20), v962(0x20)
    0x969: v969(0x0) = CONST 
    0x96b: v96b = SHA3 v969(0x0), v968(0x40)
    0x96c: v96c = SLOAD v96b
    0x96d: v96d(0xb79) = CONST 
    0x973: v973(0xffffffff) = CONST 
    0x978: v978(0xb79) = AND v973(0xffffffff), v96d(0xb79)
    0x979: v979_0 = CALLPRIVATE v978(0xb79), v92b(0x3), v96c, v928(0x97a)

    Begin block 0x97a
    prev=[0x88f], succ=[0x988]
    =================================
    0x97b: v97b(0xb4f) = CONST 
    0x981: v981(0xffffffff) = CONST 
    0x986: v986(0xb4f) = AND v981(0xffffffff), v97b(0xb4f)
    0x987: v987_0 = CALLPRIVATE v986(0xb4f), v926(0x64), v979_0, v923(0x988)

    Begin block 0x988
    prev=[0x97a], succ=[0x9e4]
    =================================
    0x989: v989(0xa52) = CONST 
    0x98c: v98c(0x9f2) = CONST 
    0x98f: v98f(0x15180) = CONST 
    0x993: v993(0x9e4) = CONST 
    0x996: v996(0x3) = CONST 
    0x998: v998(0x0) = CONST 
    0x99a: v99a = CALLER 
    0x99b: v99b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b0: v9b0 = AND v99b(0xffffffffffffffffffffffffffffffffffffffff), v99a
    0x9b1: v9b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c6: v9c6 = AND v9b1(0xffffffffffffffffffffffffffffffffffffffff), v9b0
    0x9c8: MSTORE v998(0x0), v9c6
    0x9c9: v9c9(0x20) = CONST 
    0x9cb: v9cb(0x20) = ADD v9c9(0x20), v998(0x0)
    0x9ce: MSTORE v9cb(0x20), v996(0x3)
    0x9cf: v9cf(0x20) = CONST 
    0x9d1: v9d1(0x40) = ADD v9cf(0x20), v9cb(0x20)
    0x9d2: v9d2(0x0) = CONST 
    0x9d4: v9d4 = SHA3 v9d2(0x0), v9d1(0x40)
    0x9d5: v9d5 = SLOAD v9d4
    0x9d6: v9d6 = TIMESTAMP 
    0x9d7: v9d7(0xbb7) = CONST 
    0x9dd: v9dd(0xffffffff) = CONST 
    0x9e2: v9e2(0xbb7) = AND v9dd(0xffffffff), v9d7(0xbb7)
    0x9e3: v9e3_0 = CALLPRIVATE v9e2(0xbb7), v9d5, v9d6, v993(0x9e4)

    Begin block 0x9e4
    prev=[0x988], succ=[0x9f2]
    =================================
    0x9e5: v9e5(0xbd8) = CONST 
    0x9eb: v9eb(0xffffffff) = CONST 
    0x9f0: v9f0(0xbd8) = AND v9eb(0xffffffff), v9e5(0xbd8)
    0x9f1: v9f1_0 = CALLPRIVATE v9f0(0xbd8), v98f(0x15180), v9e3_0, v98c(0x9f2)

    Begin block 0x9f2
    prev=[0x9e4], succ=[0xa44]
    =================================
    0x9f3: v9f3(0xa44) = CONST 
    0x9f6: v9f6(0x3) = CONST 
    0x9f8: v9f8(0x0) = CONST 
    0x9fa: v9fa = CALLER 
    0x9fb: v9fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa10: va10 = AND v9fb(0xffffffffffffffffffffffffffffffffffffffff), v9fa
    0xa11: va11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa26: va26 = AND va11(0xffffffffffffffffffffffffffffffffffffffff), va10
    0xa28: MSTORE v9f8(0x0), va26
    0xa29: va29(0x20) = CONST 
    0xa2b: va2b(0x20) = ADD va29(0x20), v9f8(0x0)
    0xa2e: MSTORE va2b(0x20), v9f6(0x3)
    0xa2f: va2f(0x20) = CONST 
    0xa31: va31(0x40) = ADD va2f(0x20), va2b(0x20)
    0xa32: va32(0x0) = CONST 
    0xa34: va34 = SHA3 va32(0x0), va31(0x40)
    0xa35: va35 = SLOAD va34
    0xa36: va36 = TIMESTAMP 
    0xa37: va37(0xbb7) = CONST 
    0xa3d: va3d(0xffffffff) = CONST 
    0xa42: va42(0xbb7) = AND va3d(0xffffffff), va37(0xbb7)
    0xa43: va43_0 = CALLPRIVATE va42(0xbb7), va35, va36, v9f3(0xa44)

    Begin block 0xa44
    prev=[0x9f2], succ=[0xa52]
    =================================
    0xa45: va45(0xbb7) = CONST 
    0xa4b: va4b(0xffffffff) = CONST 
    0xa50: va50(0xbb7) = AND va4b(0xffffffff), va45(0xbb7)
    0xa51: va51_0 = CALLPRIVATE va50(0xbb7), v9f1_0, va43_0, v989(0xa52)

    Begin block 0xa52
    prev=[0xa44], succ=[0xa60]
    =================================
    0xa53: va53(0xb79) = CONST 
    0xa59: va59(0xffffffff) = CONST 
    0xa5e: va5e(0xb79) = AND va59(0xffffffff), va53(0xb79)
    0xa5f: va5f_0 = CALLPRIVATE va5e(0xb79), v987_0, va51_0, v920(0xa60)

    Begin block 0xa60
    prev=[0xa52], succ=[0xa6e]
    =================================
    0xa61: va61(0xb4f) = CONST 
    0xa67: va67(0xffffffff) = CONST 
    0xa6c: va6c(0xb4f) = AND va67(0xffffffff), va61(0xb4f)
    0xa6d: va6d_0 = CALLPRIVATE va6c(0xb4f), v91c(0x15180), va5f_0, v919(0xa6e)

    Begin block 0xa6e
    prev=[0xa60], succ=[]
    =================================
    0xa74: RETURNPRIVATE v88farg0, va6d_0, v916, v8d4

}

function 0xb4f(vb4farg0, vb4farg1, vb4farg2) private {
    Begin block 0xb4f
    prev=[], succ=[0xb5d, 0xb61]
    =================================
    0xb50: vb50(0x0) = CONST 
    0xb53: vb53(0x0) = CONST 
    0xb56: vb56 = GT vb4farg0, vb53(0x0)
    0xb57: vb57 = ISZERO vb56
    0xb58: vb58 = ISZERO vb57
    0xb59: vb59(0xb61) = CONST 
    0xb5c: JUMPI vb59(0xb61), vb58

    Begin block 0xb5d
    prev=[0xb4f], succ=[]
    =================================
    0xb5d: vb5d(0x0) = CONST 
    0xb60: REVERT vb5d(0x0), vb5d(0x0)

    Begin block 0xb61
    prev=[0xb4f], succ=[0xb6b, 0xb6c]
    =================================
    0xb65: vb65 = ISZERO vb4farg0
    0xb66: vb66 = ISZERO vb65
    0xb67: vb67(0xb6c) = CONST 
    0xb6a: JUMPI vb67(0xb6c), vb66

    Begin block 0xb6b
    prev=[0xb61], succ=[]
    =================================
    0xb6b: THROW 

    Begin block 0xb6c
    prev=[0xb61], succ=[]
    =================================
    0xb6d: vb6d = DIV vb4farg1, vb4farg0
    0xb78: RETURNPRIVATE vb4farg2, vb6d

}

function 0xb79(vb79arg0, vb79arg1, vb79arg2) private {
    Begin block 0xb79
    prev=[], succ=[0xb86, 0xb8e]
    =================================
    0xb7a: vb7a(0x0) = CONST 
    0xb7d: vb7d(0x0) = CONST 
    0xb80: vb80 = EQ vb79arg1, vb7d(0x0)
    0xb81: vb81 = ISZERO vb80
    0xb82: vb82(0xb8e) = CONST 
    0xb85: JUMPI vb82(0xb8e), vb81

    Begin block 0xb86
    prev=[0xb79], succ=[0x59e6]
    =================================
    0xb86: vb86(0x0) = CONST 
    0xb8a: vb8a(0x59e6) = CONST 
    0xb8d: JUMP vb8a(0x59e6)

    Begin block 0x59e6
    prev=[0xb86], succ=[]
    =================================
    0x59ec: RETURNPRIVATE vb79arg2, vb86(0x0)

    Begin block 0xb8e
    prev=[0xb79], succ=[0xb9e, 0xb9f]
    =================================
    0xb91: vb91 = MUL vb79arg1, vb79arg0
    0xb98: vb98 = ISZERO vb79arg1
    0xb99: vb99 = ISZERO vb98
    0xb9a: vb9a(0xb9f) = CONST 
    0xb9d: JUMPI vb9a(0xb9f), vb99

    Begin block 0xb9e
    prev=[0xb8e], succ=[]
    =================================
    0xb9e: THROW 

    Begin block 0xb9f
    prev=[0xb8e], succ=[0xba8, 0xbac]
    =================================
    0xba0: vba0 = DIV vb91, vb79arg1
    0xba1: vba1 = EQ vba0, vb79arg0
    0xba2: vba2 = ISZERO vba1
    0xba3: vba3 = ISZERO vba2
    0xba4: vba4(0xbac) = CONST 
    0xba7: JUMPI vba4(0xbac), vba3

    Begin block 0xba8
    prev=[0xb9f], succ=[]
    =================================
    0xba8: vba8(0x0) = CONST 
    0xbab: REVERT vba8(0x0), vba8(0x0)

    Begin block 0xbac
    prev=[0xb9f], succ=[0x5a0c]
    =================================
    0x2cb2: v2cb2(0x5a0c) = CONST 
    0x2cd2: JUMP v2cb2(0x5a0c)

    Begin block 0x5a0c
    prev=[0xbac], succ=[]
    =================================
    0x5a12: RETURNPRIVATE vb79arg2, vb91

}

function 0xbb7(vbb7arg0, vbb7arg1, vbb7arg2) private {
    Begin block 0xbb7
    prev=[], succ=[0xbc5, 0xbc9]
    =================================
    0xbb8: vbb8(0x0) = CONST 
    0xbbd: vbbd = GT vbb7arg0, vbb7arg1
    0xbbe: vbbe = ISZERO vbbd
    0xbbf: vbbf = ISZERO vbbe
    0xbc0: vbc0 = ISZERO vbbf
    0xbc1: vbc1(0xbc9) = CONST 
    0xbc4: JUMPI vbc1(0xbc9), vbc0

    Begin block 0xbc5
    prev=[0xbb7], succ=[]
    =================================
    0xbc5: vbc5(0x0) = CONST 
    0xbc8: REVERT vbc5(0x0), vbc5(0x0)

    Begin block 0xbc9
    prev=[0xbb7], succ=[]
    =================================
    0xbcc: vbcc = SUB vbb7arg1, vbb7arg0
    0xbd7: RETURNPRIVATE vbb7arg2, vbcc

}

function invest()() public {
    Begin block 0xbc
    prev=[], succ=[0xc4]
    =================================
    0xbd: vbd(0xc4) = CONST 
    0xc0: vc0(0x109) = CONST 
    0xc3: CALLPRIVATE vc0(0x109), vbd(0xc4)

    Begin block 0xc4
    prev=[0xbc], succ=[]
    =================================
    0xc5: STOP 

}

function 0xbd8(vbd8arg0, vbd8arg1, vbd8arg2) private {
    Begin block 0xbd8
    prev=[], succ=[0xbe5, 0xbe9]
    =================================
    0xbd9: vbd9(0x0) = CONST 
    0xbdd: vbdd = EQ vbd8arg0, vbd9(0x0)
    0xbde: vbde = ISZERO vbdd
    0xbdf: vbdf = ISZERO vbde
    0xbe0: vbe0 = ISZERO vbdf
    0xbe1: vbe1(0xbe9) = CONST 
    0xbe4: JUMPI vbe1(0xbe9), vbe0

    Begin block 0xbe5
    prev=[0xbd8], succ=[]
    =================================
    0xbe5: vbe5(0x0) = CONST 
    0xbe8: REVERT vbe5(0x0), vbe5(0x0)

    Begin block 0xbe9
    prev=[0xbd8], succ=[0xbf3, 0xbf4]
    =================================
    0xbed: vbed = ISZERO vbd8arg0
    0xbee: vbee = ISZERO vbed
    0xbef: vbef(0xbf4) = CONST 
    0xbf2: JUMPI vbef(0xbf4), vbee

    Begin block 0xbf3
    prev=[0xbe9], succ=[]
    =================================
    0xbf3: THROW 

    Begin block 0xbf4
    prev=[0xbe9], succ=[]
    =================================
    0xbf5: vbf5 = MOD vbd8arg1, vbd8arg0
    0xbfc: RETURNPRIVATE vbd8arg2, vbf5

}

function 0xbfd(vbfdarg0, vbfdarg1, vbfdarg2) private {
    Begin block 0xbfd
    prev=[], succ=[0xc10, 0xc14]
    =================================
    0xbfe: vbfe(0x0) = CONST 
    0xc03: vc03 = ADD vbfdarg1, vbfdarg0
    0xc08: vc08 = LT vc03, vbfdarg1
    0xc09: vc09 = ISZERO vc08
    0xc0a: vc0a = ISZERO vc09
    0xc0b: vc0b = ISZERO vc0a
    0xc0c: vc0c(0xc14) = CONST 
    0xc0f: JUMPI vc0c(0xc14), vc0b

    Begin block 0xc10
    prev=[0xbfd], succ=[]
    =================================
    0xc10: vc10(0x0) = CONST 
    0xc13: REVERT vc10(0x0), vc10(0x0)

    Begin block 0xc14
    prev=[0xbfd], succ=[]
    =================================
    0xc1d: RETURNPRIVATE vbfdarg2, vc03

}

function transferOwnership(address)() public {
    Begin block 0xc6
    prev=[], succ=[0xce, 0xd2]
    =================================
    0xc7: vc7 = CALLVALUE 
    0xc9: vc9 = ISZERO vc7
    0xca: vca(0xd2) = CONST 
    0xcd: JUMPI vca(0xd2), vc9

    Begin block 0xce
    prev=[0xc6], succ=[]
    =================================
    0xce: vce(0x0) = CONST 
    0xd1: REVERT vce(0x0), vce(0x0)

    Begin block 0xd2
    prev=[0xc6], succ=[0xa75]
    =================================
    0xd4: vd4(0x107) = CONST 
    0xd7: vd7(0x4) = CONST 
    0xda: vda = CALLDATASIZE 
    0xdb: vdb = SUB vda, vd7(0x4)
    0xdd: vdd = ADD vd7(0x4), vdb
    0xe1: ve1 = CALLDATALOAD vd7(0x4)
    0xe2: ve2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7: vf7 = AND ve2(0xffffffffffffffffffffffffffffffffffffffff), ve1
    0xf9: vf9(0x20) = CONST 
    0xfb: vfb(0x24) = ADD vf9(0x20), vd7(0x4)
    0x103: v103(0xa75) = CONST 
    0x106: JUMP v103(0xa75)

    Begin block 0xa75
    prev=[0xd2], succ=[0xacc, 0xad0]
    =================================
    0xa76: va76(0x0) = CONST 
    0xa7a: va7a = SLOAD va76(0x0)
    0xa7c: va7c(0x100) = CONST 
    0xa7f: va7f(0x1) = EXP va7c(0x100), va76(0x0)
    0xa81: va81 = DIV va7a, va7f(0x1)
    0xa82: va82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa97: va97 = AND va82(0xffffffffffffffffffffffffffffffffffffffff), va81
    0xa98: va98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaad: vaad = AND va98(0xffffffffffffffffffffffffffffffffffffffff), va97
    0xaae: vaae = CALLER 
    0xaaf: vaaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac4: vac4 = AND vaaf(0xffffffffffffffffffffffffffffffffffffffff), vaae
    0xac5: vac5 = EQ vac4, vaad
    0xac6: vac6 = ISZERO vac5
    0xac7: vac7 = ISZERO vac6
    0xac8: vac8(0xad0) = CONST 
    0xacb: JUMPI vac8(0xad0), vac7

    Begin block 0xacc
    prev=[0xa75], succ=[]
    =================================
    0xacc: vacc(0x0) = CONST 
    0xacf: REVERT vacc(0x0), vacc(0x0)

    Begin block 0xad0
    prev=[0xa75], succ=[0xb08, 0xb0c]
    =================================
    0xad1: vad1(0x0) = CONST 
    0xad3: vad3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae8: vae8(0x0) = AND vad3(0xffffffffffffffffffffffffffffffffffffffff), vad1(0x0)
    0xaea: vaea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaff: vaff = AND vaea(0xffffffffffffffffffffffffffffffffffffffff), vf7
    0xb00: vb00 = EQ vaff, vae8(0x0)
    0xb01: vb01 = ISZERO vb00
    0xb02: vb02 = ISZERO vb01
    0xb03: vb03 = ISZERO vb02
    0xb04: vb04(0xb0c) = CONST 
    0xb07: JUMPI vb04(0xb0c), vb03

    Begin block 0xb08
    prev=[0xad0], succ=[]
    =================================
    0xb08: vb08(0x0) = CONST 
    0xb0b: REVERT vb08(0x0), vb08(0x0)

    Begin block 0xb0c
    prev=[0xad0], succ=[0x107]
    =================================
    0xb0e: vb0e(0x0) = CONST 
    0xb11: vb11(0x100) = CONST 
    0xb14: vb14(0x1) = EXP vb11(0x100), vb0e(0x0)
    0xb16: vb16 = SLOAD vb0e(0x0)
    0xb18: vb18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2d: vb2d(0xffffffffffffffffffffffffffffffffffffffff) = MUL vb18(0xffffffffffffffffffffffffffffffffffffffff), vb14(0x1)
    0xb2e: vb2e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb2d(0xffffffffffffffffffffffffffffffffffffffff)
    0xb2f: vb2f = AND vb2e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb16
    0xb32: vb32(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb47: vb47 = AND vb32(0xffffffffffffffffffffffffffffffffffffffff), vf7
    0xb48: vb48 = MUL vb47, vb14(0x1)
    0xb49: vb49 = OR vb48, vb2f
    0xb4b: SSTORE vb0e(0x0), vb49
    0xb4e: JUMP vd4(0x107)

    Begin block 0x107
    prev=[0xb0c], succ=[]
    =================================
    0x108: STOP 

}

