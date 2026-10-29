// ---- Gigahorse recovered facts ----
// Contract: b05_contract_102
// Public functions (9):
//   TokensPerETH()  [0xe4492fcd]
//   changeEtherPrice(uint256)  [0x94679ce7]
//   destroy()  [0x83197ef0]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   tokenReward()  [0x6e66f6e9]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(uint256)  [0x2e1a7d4d]
//   withdrawTokens(address,uint256)  [0x6b091f9]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// Access-guarded functions (4):
//   changeEtherPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   destroy() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   withdraw(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x6f2e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x152e: v152e(0x6f2e) = CONST 
    0x154e: JUMPI v152e(0x6f2e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x792e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x6b091f9) = CONST 
    0x22: v22 = EQ v1b, v1c(0x6b091f9)
    0x1f2e: v1f2e(0x792e) = CONST 
    0x1f4e: JUMPI v1f2e(0x792e), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x832e]
    =================================
    0x28: v28(0x2e1a7d4d) = CONST 
    0x2d: v2d = EQ v28(0x2e1a7d4d), v1b
    0x292e: v292e(0x832e) = CONST 
    0x294e: JUMPI v292e(0x832e), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x8d2e]
    =================================
    0x33: v33(0x6e66f6e9) = CONST 
    0x38: v38 = EQ v33(0x6e66f6e9), v1b
    0x332e: v332e(0x8d2e) = CONST 
    0x334e: JUMPI v332e(0x8d2e), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x972e]
    =================================
    0x3e: v3e(0x83197ef0) = CONST 
    0x43: v43 = EQ v3e(0x83197ef0), v1b
    0x3d2e: v3d2e(0x972e) = CONST 
    0x3d4e: JUMPI v3d2e(0x972e), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0xa12e]
    =================================
    0x49: v49(0x8da5cb5b) = CONST 
    0x4e: v4e = EQ v49(0x8da5cb5b), v1b
    0x472e: v472e(0xa12e) = CONST 
    0x474e: JUMPI v472e(0xa12e), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0xab2e]
    =================================
    0x54: v54(0x94679ce7) = CONST 
    0x59: v59 = EQ v54(0x94679ce7), v1b
    0x512e: v512e(0xab2e) = CONST 
    0x514e: JUMPI v512e(0xab2e), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0xb52e]
    =================================
    0x5f: v5f(0xe4492fcd) = CONST 
    0x64: v64 = EQ v5f(0xe4492fcd), v1b
    0x5b2e: v5b2e(0xb52e) = CONST 
    0x5b4e: JUMPI v5b2e(0xb52e), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x6f2e, 0xbf2e]
    =================================
    0x6a: v6a(0xf2fde38b) = CONST 
    0x6f: v6f = EQ v6a(0xf2fde38b), v1b
    0x652e: v652e(0xbf2e) = CONST 
    0x654e: JUMPI v652e(0xbf2e), v6f

    Begin block 0x6f2e
    prev=[0x0, 0x69], succ=[]
    =================================
    0x6f4e: v6f4e(0x74) = CONST 
    0x6f6e: CALLPRIVATE v6f4e(0x74)

    Begin block 0xbf2e
    prev=[0x69], succ=[]
    =================================
    0xbf4e: vbf4e(0x213) = CONST 
    0xbf6e: CALLPRIVATE vbf4e(0x213)

    Begin block 0xb52e
    prev=[0x5e], succ=[]
    =================================
    0xb54e: vb54e(0x1ee) = CONST 
    0xb56e: CALLPRIVATE vb54e(0x1ee)

    Begin block 0xab2e
    prev=[0x53], succ=[]
    =================================
    0xab4e: vab4e(0x1d8) = CONST 
    0xab6e: CALLPRIVATE vab4e(0x1d8)

    Begin block 0xa12e
    prev=[0x48], succ=[]
    =================================
    0xa14e: va14e(0x1c5) = CONST 
    0xa16e: CALLPRIVATE va14e(0x1c5)

    Begin block 0x972e
    prev=[0x3d], succ=[]
    =================================
    0x974e: v974e(0x1b2) = CONST 
    0x976e: CALLPRIVATE v974e(0x1b2)

    Begin block 0x8d2e
    prev=[0x32], succ=[]
    =================================
    0x8d4e: v8d4e(0x183) = CONST 
    0x8d6e: CALLPRIVATE v8d4e(0x183)

    Begin block 0x832e
    prev=[0x27], succ=[]
    =================================
    0x834e: v834e(0x16d) = CONST 
    0x836e: CALLPRIVATE v834e(0x16d)

    Begin block 0x792e
    prev=[0xd], succ=[]
    =================================
    0x794e: v794e(0x149) = CONST 
    0x796e: CALLPRIVATE v794e(0x149)

}

function withdrawTokens(address,uint256)() public {
    Begin block 0x149
    prev=[], succ=[0x150, 0x154]
    =================================
    0x14a: v14a = CALLVALUE 
    0x14b: v14b = ISZERO v14a
    0x14c: v14c(0x154) = CONST 
    0x14f: JUMPI v14c(0x154), v14b

    Begin block 0x150
    prev=[0x149], succ=[]
    =================================
    0x150: v150(0x0) = CONST 
    0x153: REVERT v150(0x0), v150(0x0)

    Begin block 0x154
    prev=[0x149], succ=[0x98c]
    =================================
    0x155: v155(0x98c) = CONST 
    0x158: v158(0x1) = CONST 
    0x15a: v15a(0xa0) = CONST 
    0x15c: v15c(0x2) = CONST 
    0x15e: v15e(0x10000000000000000000000000000000000000000) = EXP v15c(0x2), v15a(0xa0)
    0x15f: v15f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15e(0x10000000000000000000000000000000000000000), v158(0x1)
    0x160: v160(0x4) = CONST 
    0x162: v162 = CALLDATALOAD v160(0x4)
    0x163: v163 = AND v162, v15f(0xffffffffffffffffffffffffffffffffffffffff)
    0x164: v164(0x24) = CONST 
    0x166: v166 = CALLDATALOAD v164(0x24)
    0x167: v167(0x232) = CONST 
    0x16a: CALLPRIVATE v167(0x232), v166, v163, v155(0x98c)

    Begin block 0x98c
    prev=[0x154], succ=[]
    =================================
    0x98d: STOP 

}

function withdraw(uint256)() public {
    Begin block 0x16d
    prev=[], succ=[0x174, 0x178]
    =================================
    0x16e: v16e = CALLVALUE 
    0x16f: v16f = ISZERO v16e
    0x170: v170(0x178) = CONST 
    0x173: JUMPI v170(0x178), v16f

    Begin block 0x174
    prev=[0x16d], succ=[]
    =================================
    0x174: v174(0x0) = CONST 
    0x177: REVERT v174(0x0), v174(0x0)

    Begin block 0x178
    prev=[0x16d], succ=[0x2c0]
    =================================
    0x179: v179(0x9ad) = CONST 
    0x17c: v17c(0x4) = CONST 
    0x17e: v17e = CALLDATALOAD v17c(0x4)
    0x17f: v17f(0x2c0) = CONST 
    0x182: JUMP v17f(0x2c0)

    Begin block 0x2c0
    prev=[0x178], succ=[0x2d8, 0x2dc]
    =================================
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: v2c4 = SLOAD v2c1(0x0)
    0x2c5: v2c5 = CALLER 
    0x2c6: v2c6(0x1) = CONST 
    0x2c8: v2c8(0xa0) = CONST 
    0x2ca: v2ca(0x2) = CONST 
    0x2cc: v2cc(0x10000000000000000000000000000000000000000) = EXP v2ca(0x2), v2c8(0xa0)
    0x2cd: v2cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cc(0x10000000000000000000000000000000000000000), v2c6(0x1)
    0x2d0: v2d0 = AND v2cd(0xffffffffffffffffffffffffffffffffffffffff), v2c5
    0x2d2: v2d2 = AND v2c4, v2cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d3: v2d3 = EQ v2d2, v2d0
    0x2d4: v2d4(0x2dc) = CONST 
    0x2d7: JUMPI v2d4(0x2dc), v2d3

    Begin block 0x2d8
    prev=[0x2c0], succ=[]
    =================================
    0x2d8: v2d8(0x0) = CONST 
    0x2db: REVERT v2d8(0x0), v2d8(0x0)

    Begin block 0x2dc
    prev=[0x2c0], succ=[0x317, 0x31b]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e0: v2e0 = SLOAD v2de(0x0)
    0x2e1: v2e1(0x2386f26fc10000) = CONST 
    0x2ea: v2ea = MUL v17e, v2e1(0x2386f26fc10000)
    0x2ec: v2ec(0x1) = CONST 
    0x2ee: v2ee(0xa0) = CONST 
    0x2f0: v2f0(0x2) = CONST 
    0x2f2: v2f2(0x10000000000000000000000000000000000000000) = EXP v2f0(0x2), v2ee(0xa0)
    0x2f3: v2f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f2(0x10000000000000000000000000000000000000000), v2ec(0x1)
    0x2f4: v2f4 = AND v2f3(0xffffffffffffffffffffffffffffffffffffffff), v2e0
    0x2f6: v2f6 = ISZERO v2ea
    0x2f7: v2f7(0x8fc) = CONST 
    0x2fa: v2fa = MUL v2f7(0x8fc), v2f6
    0x2fc: v2fc(0x40) = CONST 
    0x2fe: v2fe = MLOAD v2fc(0x40)
    0x2ff: v2ff(0x0) = CONST 
    0x301: v301(0x40) = CONST 
    0x303: v303 = MLOAD v301(0x40)
    0x306: v306 = SUB v2fe, v303
    0x30b: v30b = CALL v2fa, v2f4, v2ea, v303, v306, v303, v2ff(0x0)
    0x311: v311 = ISZERO v30b
    0x312: v312 = ISZERO v311
    0x313: v313(0x31b) = CONST 
    0x316: JUMPI v313(0x31b), v312

    Begin block 0x317
    prev=[0x2dc], succ=[]
    =================================
    0x317: v317(0x0) = CONST 
    0x31a: REVERT v317(0x0), v317(0x0)

    Begin block 0x31b
    prev=[0x2dc], succ=[0x9ad]
    =================================
    0x31c: v31c(0x0) = CONST 
    0x31f: v31f = SLOAD v31c(0x0)
    0x320: v320(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x342: v342(0x1) = CONST 
    0x344: v344(0xa0) = CONST 
    0x346: v346(0x2) = CONST 
    0x348: v348(0x10000000000000000000000000000000000000000) = EXP v346(0x2), v344(0xa0)
    0x349: v349(0xffffffffffffffffffffffffffffffffffffffff) = SUB v348(0x10000000000000000000000000000000000000000), v342(0x1)
    0x34c: v34c = AND v31f, v349(0xffffffffffffffffffffffffffffffffffffffff)
    0x350: v350(0x40) = CONST 
    0x352: v352 = MLOAD v350(0x40)
    0x353: v353(0x1) = CONST 
    0x355: v355(0xa0) = CONST 
    0x357: v357(0x2) = CONST 
    0x359: v359(0x10000000000000000000000000000000000000000) = EXP v357(0x2), v355(0xa0)
    0x35a: v35a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v359(0x10000000000000000000000000000000000000000), v353(0x1)
    0x35d: v35d = AND v34c, v35a(0xffffffffffffffffffffffffffffffffffffffff)
    0x35f: MSTORE v352, v35d
    0x360: v360(0x20) = CONST 
    0x363: v363 = ADD v352, v360(0x20)
    0x367: MSTORE v363, v2ea
    0x368: v368(0x1) = ISZERO v31c(0x0)
    0x369: v369(0x0) = ISZERO v368(0x1)
    0x36a: v36a(0x40) = CONST 
    0x36e: v36e = ADD v352, v36a(0x40)
    0x372: MSTORE v36e, v369(0x0)
    0x373: v373(0x60) = CONST 
    0x377: v377 = ADD v352, v373(0x60)
    0x379: v379 = MLOAD v36a(0x40)
    0x37c: v37c = SUB v377, v379
    0x37e: LOG1 v379, v37c, v320(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x381: JUMP v179(0x9ad)

    Begin block 0x9ad
    prev=[0x31b], succ=[]
    =================================
    0x9ae: STOP 

}

function tokenReward()() public {
    Begin block 0x183
    prev=[], succ=[0x18a, 0x18e]
    =================================
    0x184: v184 = CALLVALUE 
    0x185: v185 = ISZERO v184
    0x186: v186(0x18e) = CONST 
    0x189: JUMPI v186(0x18e), v185

    Begin block 0x18a
    prev=[0x183], succ=[]
    =================================
    0x18a: v18a(0x0) = CONST 
    0x18d: REVERT v18a(0x0), v18a(0x0)

    Begin block 0x18e
    prev=[0x183], succ=[0x382]
    =================================
    0x18f: v18f(0x9ce) = CONST 
    0x192: v192(0x382) = CONST 
    0x195: JUMP v192(0x382)

    Begin block 0x382
    prev=[0x18e], succ=[0x9ce]
    =================================
    0x383: v383(0x2) = CONST 
    0x385: v385 = SLOAD v383(0x2)
    0x386: v386(0x1) = CONST 
    0x388: v388(0xa0) = CONST 
    0x38a: v38a(0x2) = CONST 
    0x38c: v38c(0x10000000000000000000000000000000000000000) = EXP v38a(0x2), v388(0xa0)
    0x38d: v38d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38c(0x10000000000000000000000000000000000000000), v386(0x1)
    0x38e: v38e = AND v38d(0xffffffffffffffffffffffffffffffffffffffff), v385
    0x390: JUMP v18f(0x9ce)

    Begin block 0x9ce
    prev=[0x382], succ=[]
    =================================
    0x9cf: v9cf(0x40) = CONST 
    0x9d1: v9d1 = MLOAD v9cf(0x40)
    0x9d2: v9d2(0x1) = CONST 
    0x9d4: v9d4(0xa0) = CONST 
    0x9d6: v9d6(0x2) = CONST 
    0x9d8: v9d8(0x10000000000000000000000000000000000000000) = EXP v9d6(0x2), v9d4(0xa0)
    0x9d9: v9d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d8(0x10000000000000000000000000000000000000000), v9d2(0x1)
    0x9dc: v9dc = AND v38e, v9d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x9de: MSTORE v9d1, v9dc
    0x9df: v9df(0x20) = CONST 
    0x9e1: v9e1 = ADD v9df(0x20), v9d1
    0x9e2: v9e2(0x40) = CONST 
    0x9e4: v9e4 = MLOAD v9e2(0x40)
    0x9e7: v9e7 = SUB v9e1, v9e4
    0x9e9: RETURN v9e4, v9e7

}

function destroy()() public {
    Begin block 0x1b2
    prev=[], succ=[0x1b9, 0x1bd]
    =================================
    0x1b3: v1b3 = CALLVALUE 
    0x1b4: v1b4 = ISZERO v1b3
    0x1b5: v1b5(0x1bd) = CONST 
    0x1b8: JUMPI v1b5(0x1bd), v1b4

    Begin block 0x1b9
    prev=[0x1b2], succ=[]
    =================================
    0x1b9: v1b9(0x0) = CONST 
    0x1bc: REVERT v1b9(0x0), v1b9(0x0)

    Begin block 0x1bd
    prev=[0x1b2], succ=[0x391]
    =================================
    0x1be: v1be(0xa09) = CONST 
    0x1c1: v1c1(0x391) = CONST 
    0x1c4: JUMP v1c1(0x391)

    Begin block 0x391
    prev=[0x1bd], succ=[0x3a8, 0x3ac]
    =================================
    0x392: v392(0x0) = CONST 
    0x394: v394 = SLOAD v392(0x0)
    0x395: v395 = CALLER 
    0x396: v396(0x1) = CONST 
    0x398: v398(0xa0) = CONST 
    0x39a: v39a(0x2) = CONST 
    0x39c: v39c(0x10000000000000000000000000000000000000000) = EXP v39a(0x2), v398(0xa0)
    0x39d: v39d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39c(0x10000000000000000000000000000000000000000), v396(0x1)
    0x3a0: v3a0 = AND v39d(0xffffffffffffffffffffffffffffffffffffffff), v395
    0x3a2: v3a2 = AND v394, v39d(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a3: v3a3 = EQ v3a2, v3a0
    0x3a4: v3a4(0x3ac) = CONST 
    0x3a7: JUMPI v3a4(0x3ac), v3a3

    Begin block 0x3a8
    prev=[0x391], succ=[]
    =================================
    0x3a8: v3a8(0x0) = CONST 
    0x3ab: REVERT v3a8(0x0), v3a8(0x0)

    Begin block 0x3ac
    prev=[0x391], succ=[]
    =================================
    0x3ad: v3ad(0x0) = CONST 
    0x3af: v3af = SLOAD v3ad(0x0)
    0x3b0: v3b0(0x1) = CONST 
    0x3b2: v3b2(0xa0) = CONST 
    0x3b4: v3b4(0x2) = CONST 
    0x3b6: v3b6(0x10000000000000000000000000000000000000000) = EXP v3b4(0x2), v3b2(0xa0)
    0x3b7: v3b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b6(0x10000000000000000000000000000000000000000), v3b0(0x1)
    0x3b8: v3b8 = AND v3b7(0xffffffffffffffffffffffffffffffffffffffff), v3af
    0x3b9: SELFDESTRUCT v3b8

}

function owner()() public {
    Begin block 0x1c5
    prev=[], succ=[0x1cc, 0x1d0]
    =================================
    0x1c6: v1c6 = CALLVALUE 
    0x1c7: v1c7 = ISZERO v1c6
    0x1c8: v1c8(0x1d0) = CONST 
    0x1cb: JUMPI v1c8(0x1d0), v1c7

    Begin block 0x1cc
    prev=[0x1c5], succ=[]
    =================================
    0x1cc: v1cc(0x0) = CONST 
    0x1cf: REVERT v1cc(0x0), v1cc(0x0)

    Begin block 0x1d0
    prev=[0x1c5], succ=[0x3ba]
    =================================
    0x1d1: v1d1(0xa2a) = CONST 
    0x1d4: v1d4(0x3ba) = CONST 
    0x1d7: JUMP v1d4(0x3ba)

    Begin block 0x3ba
    prev=[0x1d0], succ=[0xa2a]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3bd: v3bd = SLOAD v3bb(0x0)
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6 = AND v3c5(0xffffffffffffffffffffffffffffffffffffffff), v3bd
    0x3c8: JUMP v1d1(0xa2a)

    Begin block 0xa2a
    prev=[0x3ba], succ=[]
    =================================
    0xa2b: va2b(0x40) = CONST 
    0xa2d: va2d = MLOAD va2b(0x40)
    0xa2e: va2e(0x1) = CONST 
    0xa30: va30(0xa0) = CONST 
    0xa32: va32(0x2) = CONST 
    0xa34: va34(0x10000000000000000000000000000000000000000) = EXP va32(0x2), va30(0xa0)
    0xa35: va35(0xffffffffffffffffffffffffffffffffffffffff) = SUB va34(0x10000000000000000000000000000000000000000), va2e(0x1)
    0xa38: va38 = AND v3c6, va35(0xffffffffffffffffffffffffffffffffffffffff)
    0xa3a: MSTORE va2d, va38
    0xa3b: va3b(0x20) = CONST 
    0xa3d: va3d = ADD va3b(0x20), va2d
    0xa3e: va3e(0x40) = CONST 
    0xa40: va40 = MLOAD va3e(0x40)
    0xa43: va43 = SUB va3d, va40
    0xa45: RETURN va40, va43

}

function changeEtherPrice(uint256)() public {
    Begin block 0x1d8
    prev=[], succ=[0x1df, 0x1e3]
    =================================
    0x1d9: v1d9 = CALLVALUE 
    0x1da: v1da = ISZERO v1d9
    0x1db: v1db(0x1e3) = CONST 
    0x1de: JUMPI v1db(0x1e3), v1da

    Begin block 0x1df
    prev=[0x1d8], succ=[]
    =================================
    0x1df: v1df(0x0) = CONST 
    0x1e2: REVERT v1df(0x0), v1df(0x0)

    Begin block 0x1e3
    prev=[0x1d8], succ=[0x3c9]
    =================================
    0x1e4: v1e4(0xa65) = CONST 
    0x1e7: v1e7(0x4) = CONST 
    0x1e9: v1e9 = CALLDATALOAD v1e7(0x4)
    0x1ea: v1ea(0x3c9) = CONST 
    0x1ed: JUMP v1ea(0x3c9)

    Begin block 0x3c9
    prev=[0x1e3], succ=[0x3e0, 0x3e4]
    =================================
    0x3ca: v3ca(0x0) = CONST 
    0x3cc: v3cc = SLOAD v3ca(0x0)
    0x3cd: v3cd = CALLER 
    0x3ce: v3ce(0x1) = CONST 
    0x3d0: v3d0(0xa0) = CONST 
    0x3d2: v3d2(0x2) = CONST 
    0x3d4: v3d4(0x10000000000000000000000000000000000000000) = EXP v3d2(0x2), v3d0(0xa0)
    0x3d5: v3d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d4(0x10000000000000000000000000000000000000000), v3ce(0x1)
    0x3d8: v3d8 = AND v3d5(0xffffffffffffffffffffffffffffffffffffffff), v3cd
    0x3da: v3da = AND v3cc, v3d5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3db: v3db = EQ v3da, v3d8
    0x3dc: v3dc(0x3e4) = CONST 
    0x3df: JUMPI v3dc(0x3e4), v3db

    Begin block 0x3e0
    prev=[0x3c9], succ=[]
    =================================
    0x3e0: v3e0(0x0) = CONST 
    0x3e3: REVERT v3e0(0x0), v3e0(0x0)

    Begin block 0x3e4
    prev=[0x3c9], succ=[0xa65]
    =================================
    0x3e5: v3e5(0x7d) = CONST 
    0x3e7: v3e7(0x96) = CONST 
    0x3ea: v3ea = MUL v1e9, v3e7(0x96)
    0x3eb: v3eb = DIV v3ea, v3e5(0x7d)
    0x3ec: v3ec(0x1) = CONST 
    0x3ee: SSTORE v3ec(0x1), v3eb
    0x3f0: JUMP v1e4(0xa65)

    Begin block 0xa65
    prev=[0x3e4], succ=[]
    =================================
    0xa66: STOP 

}

function TokensPerETH()() public {
    Begin block 0x1ee
    prev=[], succ=[0x1f5, 0x1f9]
    =================================
    0x1ef: v1ef = CALLVALUE 
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ee], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ee], succ=[0x3f1]
    =================================
    0x1fa: v1fa(0x201) = CONST 
    0x1fd: v1fd(0x3f1) = CONST 
    0x200: JUMP v1fd(0x3f1)

    Begin block 0x3f1
    prev=[0x1f9], succ=[0x201]
    =================================
    0x3f2: v3f2(0x1) = CONST 
    0x3f4: v3f4 = SLOAD v3f2(0x1)
    0x3f6: JUMP v1fa(0x201)

    Begin block 0x201
    prev=[0x3f1], succ=[]
    =================================
    0x202: v202(0x40) = CONST 
    0x204: v204 = MLOAD v202(0x40)
    0x207: MSTORE v204, v3f4
    0x208: v208(0x20) = CONST 
    0x20a: v20a = ADD v208(0x20), v204
    0x20b: v20b(0x40) = CONST 
    0x20d: v20d = MLOAD v20b(0x40)
    0x210: v210 = SUB v20a, v20d
    0x212: RETURN v20d, v210

}

function transferOwnership(address)() public {
    Begin block 0x213
    prev=[], succ=[0x21a, 0x21e]
    =================================
    0x214: v214 = CALLVALUE 
    0x215: v215 = ISZERO v214
    0x216: v216(0x21e) = CONST 
    0x219: JUMPI v216(0x21e), v215

    Begin block 0x21a
    prev=[0x213], succ=[]
    =================================
    0x21a: v21a(0x0) = CONST 
    0x21d: REVERT v21a(0x0), v21a(0x0)

    Begin block 0x21e
    prev=[0x213], succ=[0x3f7]
    =================================
    0x21f: v21f(0xa86) = CONST 
    0x222: v222(0x1) = CONST 
    0x224: v224(0xa0) = CONST 
    0x226: v226(0x2) = CONST 
    0x228: v228(0x10000000000000000000000000000000000000000) = EXP v226(0x2), v224(0xa0)
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = SUB v228(0x10000000000000000000000000000000000000000), v222(0x1)
    0x22a: v22a(0x4) = CONST 
    0x22c: v22c = CALLDATALOAD v22a(0x4)
    0x22d: v22d = AND v22c, v229(0xffffffffffffffffffffffffffffffffffffffff)
    0x22e: v22e(0x3f7) = CONST 
    0x231: JUMP v22e(0x3f7)

    Begin block 0x3f7
    prev=[0x21e], succ=[0x40e, 0x412]
    =================================
    0x3f8: v3f8(0x0) = CONST 
    0x3fa: v3fa = SLOAD v3f8(0x0)
    0x3fb: v3fb = CALLER 
    0x3fc: v3fc(0x1) = CONST 
    0x3fe: v3fe(0xa0) = CONST 
    0x400: v400(0x2) = CONST 
    0x402: v402(0x10000000000000000000000000000000000000000) = EXP v400(0x2), v3fe(0xa0)
    0x403: v403(0xffffffffffffffffffffffffffffffffffffffff) = SUB v402(0x10000000000000000000000000000000000000000), v3fc(0x1)
    0x406: v406 = AND v403(0xffffffffffffffffffffffffffffffffffffffff), v3fb
    0x408: v408 = AND v3fa, v403(0xffffffffffffffffffffffffffffffffffffffff)
    0x409: v409 = EQ v408, v406
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x3f7], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x3f7], succ=[0x423, 0x427]
    =================================
    0x413: v413(0x1) = CONST 
    0x415: v415(0xa0) = CONST 
    0x417: v417(0x2) = CONST 
    0x419: v419(0x10000000000000000000000000000000000000000) = EXP v417(0x2), v415(0xa0)
    0x41a: v41a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v419(0x10000000000000000000000000000000000000000), v413(0x1)
    0x41c: v41c = AND v22d, v41a(0xffffffffffffffffffffffffffffffffffffffff)
    0x41d: v41d = ISZERO v41c
    0x41e: v41e = ISZERO v41d
    0x41f: v41f(0x427) = CONST 
    0x422: JUMPI v41f(0x427), v41e

    Begin block 0x423
    prev=[0x412], succ=[]
    =================================
    0x423: v423(0x0) = CONST 
    0x426: REVERT v423(0x0), v423(0x0)

    Begin block 0x427
    prev=[0x412], succ=[0xa86]
    =================================
    0x428: v428(0x0) = CONST 
    0x42a: v42a = SLOAD v428(0x0)
    0x42b: v42b(0x1) = CONST 
    0x42d: v42d(0xa0) = CONST 
    0x42f: v42f(0x2) = CONST 
    0x431: v431(0x10000000000000000000000000000000000000000) = EXP v42f(0x2), v42d(0xa0)
    0x432: v432(0xffffffffffffffffffffffffffffffffffffffff) = SUB v431(0x10000000000000000000000000000000000000000), v42b(0x1)
    0x435: v435 = AND v22d, v432(0xffffffffffffffffffffffffffffffffffffffff)
    0x437: v437 = AND v42a, v432(0xffffffffffffffffffffffffffffffffffffffff)
    0x438: v438(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x459: v459(0x40) = CONST 
    0x45b: v45b = MLOAD v459(0x40)
    0x45c: v45c(0x40) = CONST 
    0x45e: v45e = MLOAD v45c(0x40)
    0x461: v461 = SUB v45b, v45e
    0x463: LOG3 v45e, v461, v438(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v437, v435
    0x464: v464(0x0) = CONST 
    0x467: v467 = SLOAD v464(0x0)
    0x468: v468(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x47d: v47d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v468(0xffffffffffffffffffffffffffffffffffffffff)
    0x47e: v47e = AND v47d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v467
    0x47f: v47f(0x1) = CONST 
    0x481: v481(0xa0) = CONST 
    0x483: v483(0x2) = CONST 
    0x485: v485(0x10000000000000000000000000000000000000000) = EXP v483(0x2), v481(0xa0)
    0x486: v486(0xffffffffffffffffffffffffffffffffffffffff) = SUB v485(0x10000000000000000000000000000000000000000), v47f(0x1)
    0x48a: v48a = AND v486(0xffffffffffffffffffffffffffffffffffffffff), v22d
    0x48e: v48e = OR v48a, v47e
    0x490: SSTORE v464(0x0), v48e
    0x491: JUMP v21f(0xa86)

    Begin block 0xa86
    prev=[0x427], succ=[]
    =================================
    0xa87: STOP 

}

function 0x232(v232arg0, v232arg1, v232arg2) private {
    Begin block 0x232
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x233: v233(0x0) = CONST 
    0x236: v236 = SLOAD v233(0x0)
    0x237: v237 = CALLER 
    0x238: v238(0x1) = CONST 
    0x23a: v23a(0xa0) = CONST 
    0x23c: v23c(0x2) = CONST 
    0x23e: v23e(0x10000000000000000000000000000000000000000) = EXP v23c(0x2), v23a(0xa0)
    0x23f: v23f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23e(0x10000000000000000000000000000000000000000), v238(0x1)
    0x242: v242 = AND v23f(0xffffffffffffffffffffffffffffffffffffffff), v237
    0x244: v244 = AND v236, v23f(0xffffffffffffffffffffffffffffffffffffffff)
    0x245: v245 = EQ v244, v242
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x232], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x232], succ=[0x2a7, 0x2ab]
    =================================
    0x250: v250(0x0) = CONST 
    0x252: v252 = SLOAD v250(0x0)
    0x255: v255(0x1) = CONST 
    0x257: v257(0xa0) = CONST 
    0x259: v259(0x2) = CONST 
    0x25b: v25b(0x10000000000000000000000000000000000000000) = EXP v259(0x2), v257(0xa0)
    0x25c: v25c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25b(0x10000000000000000000000000000000000000000), v255(0x1)
    0x25f: v25f = AND v232arg1, v25c(0xffffffffffffffffffffffffffffffffffffffff)
    0x261: v261(0xa9059cbb) = CONST 
    0x267: v267 = AND v25c(0xffffffffffffffffffffffffffffffffffffffff), v252
    0x269: v269(0x40) = CONST 
    0x26b: v26b = MLOAD v269(0x40)
    0x26c: v26c(0xe0) = CONST 
    0x26e: v26e(0x2) = CONST 
    0x270: v270(0x100000000000000000000000000000000000000000000000000000000) = EXP v26e(0x2), v26c(0xe0)
    0x271: v271(0xffffffff) = CONST 
    0x277: v277(0xa9059cbb) = AND v261(0xa9059cbb), v271(0xffffffff)
    0x278: v278(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v277(0xa9059cbb), v270(0x100000000000000000000000000000000000000000000000000000000)
    0x27a: MSTORE v26b, v278(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x27b: v27b(0x1) = CONST 
    0x27d: v27d(0xa0) = CONST 
    0x27f: v27f(0x2) = CONST 
    0x281: v281(0x10000000000000000000000000000000000000000) = EXP v27f(0x2), v27d(0xa0)
    0x282: v282(0xffffffffffffffffffffffffffffffffffffffff) = SUB v281(0x10000000000000000000000000000000000000000), v27b(0x1)
    0x285: v285 = AND v267, v282(0xffffffffffffffffffffffffffffffffffffffff)
    0x286: v286(0x4) = CONST 
    0x289: v289 = ADD v26b, v286(0x4)
    0x28a: MSTORE v289, v285
    0x28b: v28b(0x24) = CONST 
    0x28e: v28e = ADD v26b, v28b(0x24)
    0x28f: MSTORE v28e, v232arg0
    0x290: v290(0x44) = CONST 
    0x292: v292 = ADD v290(0x44), v26b
    0x293: v293(0x0) = CONST 
    0x295: v295(0x40) = CONST 
    0x297: v297 = MLOAD v295(0x40)
    0x29a: v29a = SUB v292, v297
    0x29c: v29c(0x0) = CONST 
    0x2a0: v2a0 = EXTCODESIZE v25f
    0x2a1: v2a1 = ISZERO v2a0
    0x2a2: v2a2 = ISZERO v2a1
    0x2a3: v2a3(0x2ab) = CONST 
    0x2a6: JUMPI v2a3(0x2ab), v2a2

    Begin block 0x2a7
    prev=[0x24e], succ=[]
    =================================
    0x2a7: v2a7(0x0) = CONST 
    0x2aa: REVERT v2a7(0x0), v2a7(0x0)

    Begin block 0x2ab
    prev=[0x24e], succ=[0x2b4, 0x2b8]
    =================================
    0x2ac: v2ac = GAS 
    0x2ad: v2ad = CALL v2ac, v25f, v29c(0x0), v297, v29a, v297, v293(0x0)
    0x2ae: v2ae = ISZERO v2ad
    0x2af: v2af = ISZERO v2ae
    0x2b0: v2b0(0x2b8) = CONST 
    0x2b3: JUMPI v2b0(0x2b8), v2af

    Begin block 0x2b4
    prev=[0x2ab], succ=[]
    =================================
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: REVERT v2b4(0x0), v2b4(0x0)

    Begin block 0x2b8
    prev=[0x2ab], succ=[]
    =================================
    0x2bf: RETURNPRIVATE v232arg2

}

function fallback()() public {
    Begin block 0x74
    prev=[], succ=[0x7e, 0x82]
    =================================
    0x75: v75(0x0) = CONST 
    0x77: v77 = CALLVALUE 
    0x78: v78 = ISZERO v77
    0x79: v79 = ISZERO v78
    0x7a: v7a(0x82) = CONST 
    0x7d: JUMPI v7a(0x82), v79

    Begin block 0x7e
    prev=[0x74], succ=[]
    =================================
    0x7e: v7e(0x0) = CONST 
    0x81: REVERT v7e(0x0), v7e(0x0)

    Begin block 0x82
    prev=[0x74], succ=[0xde, 0xe2]
    =================================
    0x84: v84(0x2) = CONST 
    0x86: v86 = SLOAD v84(0x2)
    0x87: v87(0x1) = CONST 
    0x89: v89 = SLOAD v87(0x1)
    0x8a: v8a = CALLVALUE 
    0x8c: v8c(0x1) = CONST 
    0x8e: v8e(0xa0) = CONST 
    0x90: v90(0x2) = CONST 
    0x92: v92(0x10000000000000000000000000000000000000000) = EXP v90(0x2), v8e(0xa0)
    0x93: v93(0xffffffffffffffffffffffffffffffffffffffff) = SUB v92(0x10000000000000000000000000000000000000000), v8c(0x1)
    0x94: v94 = AND v93(0xffffffffffffffffffffffffffffffffffffffff), v86
    0x96: v96(0xa9059cbb) = CONST 
    0x9c: v9c = CALLER 
    0x9f: v9f = MUL v8a, v89
    0xa0: va0(0x40) = CONST 
    0xa2: va2 = MLOAD va0(0x40)
    0xa3: va3(0xe0) = CONST 
    0xa5: va5(0x2) = CONST 
    0xa7: va7(0x100000000000000000000000000000000000000000000000000000000) = EXP va5(0x2), va3(0xe0)
    0xa8: va8(0xffffffff) = CONST 
    0xae: vae(0xa9059cbb) = AND v96(0xa9059cbb), va8(0xffffffff)
    0xaf: vaf(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vae(0xa9059cbb), va7(0x100000000000000000000000000000000000000000000000000000000)
    0xb1: MSTORE va2, vaf(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xb2: vb2(0x1) = CONST 
    0xb4: vb4(0xa0) = CONST 
    0xb6: vb6(0x2) = CONST 
    0xb8: vb8(0x10000000000000000000000000000000000000000) = EXP vb6(0x2), vb4(0xa0)
    0xb9: vb9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb8(0x10000000000000000000000000000000000000000), vb2(0x1)
    0xbc: vbc = AND v9c, vb9(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd: vbd(0x4) = CONST 
    0xc0: vc0 = ADD va2, vbd(0x4)
    0xc1: MSTORE vc0, vbc
    0xc2: vc2(0x24) = CONST 
    0xc5: vc5 = ADD va2, vc2(0x24)
    0xc6: MSTORE vc5, v9f
    0xc7: vc7(0x44) = CONST 
    0xc9: vc9 = ADD vc7(0x44), va2
    0xca: vca(0x0) = CONST 
    0xcc: vcc(0x40) = CONST 
    0xce: vce = MLOAD vcc(0x40)
    0xd1: vd1 = SUB vc9, vce
    0xd3: vd3(0x0) = CONST 
    0xd7: vd7 = EXTCODESIZE v94
    0xd8: vd8 = ISZERO vd7
    0xd9: vd9 = ISZERO vd8
    0xda: vda(0xe2) = CONST 
    0xdd: JUMPI vda(0xe2), vd9

    Begin block 0xde
    prev=[0x82], succ=[]
    =================================
    0xde: vde(0x0) = CONST 
    0xe1: REVERT vde(0x0), vde(0x0)

    Begin block 0xe2
    prev=[0x82], succ=[0xeb, 0xef]
    =================================
    0xe3: ve3 = GAS 
    0xe4: ve4 = CALL ve3, v94, vd3(0x0), vce, vd1, vce, vca(0x0)
    0xe5: ve5 = ISZERO ve4
    0xe6: ve6 = ISZERO ve5
    0xe7: ve7(0xef) = CONST 
    0xea: JUMPI ve7(0xef), ve6

    Begin block 0xeb
    prev=[0xe2], succ=[]
    =================================
    0xeb: veb(0x0) = CONST 
    0xee: REVERT veb(0x0), veb(0x0)

    Begin block 0xef
    prev=[0xe2], succ=[]
    =================================
    0xf3: vf3(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x114: v114 = CALLER 
    0x116: v116(0x1) = CONST 
    0x118: v118(0x40) = CONST 
    0x11a: v11a = MLOAD v118(0x40)
    0x11b: v11b(0x1) = CONST 
    0x11d: v11d(0xa0) = CONST 
    0x11f: v11f(0x2) = CONST 
    0x121: v121(0x10000000000000000000000000000000000000000) = EXP v11f(0x2), v11d(0xa0)
    0x122: v122(0xffffffffffffffffffffffffffffffffffffffff) = SUB v121(0x10000000000000000000000000000000000000000), v11b(0x1)
    0x125: v125 = AND v114, v122(0xffffffffffffffffffffffffffffffffffffffff)
    0x127: MSTORE v11a, v125
    0x128: v128(0x20) = CONST 
    0x12b: v12b = ADD v11a, v128(0x20)
    0x12f: MSTORE v12b, v8a
    0x130: v130(0x0) = ISZERO v116(0x1)
    0x131: v131(0x1) = ISZERO v130(0x0)
    0x132: v132(0x40) = CONST 
    0x136: v136 = ADD v11a, v132(0x40)
    0x13a: MSTORE v136, v131(0x1)
    0x13b: v13b(0x60) = CONST 
    0x13f: v13f = ADD v11a, v13b(0x60)
    0x141: v141 = MLOAD v132(0x40)
    0x144: v144 = SUB v13f, v141
    0x146: LOG1 v141, v144, vf3(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x148: STOP 

}

