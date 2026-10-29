// ---- Gigahorse recovered facts ----
// Contract: b05_contract_109
// Public functions (8):
//   createToken(uint256,string,uint8,string)  [0x95de8674]
//   fallback()  [0x00000000]
//   nsys()  [0x1eb9e467]
//   owner()  [0x8da5cb5b]
//   setNameSys(address)  [0x1e1758f8]
//   setOwner(address)  [0x13af4035]
//   setWallet(address)  [0xdeaa59df]
//   wallet()  [0x521eb273]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// Access-guarded functions (3):
//   setNameSys(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setWallet(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x80784]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x7b784: v7b784(0x80784) = CONST 
    0x7b7a4: JUMPI v7b784(0x80784), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x81184]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x13af4035) = CONST 
    0x3c: v3c = EQ v37(0x13af4035), v35
    0x7c184: v7c184(0x81184) = CONST 
    0x7c1a4: JUMPI v7c184(0x81184), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x81b84]
    =================================
    0x42: v42(0x1e1758f8) = CONST 
    0x47: v47 = EQ v42(0x1e1758f8), v35
    0x7cb84: v7cb84(0x81b84) = CONST 
    0x7cba4: JUMPI v7cb84(0x81b84), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x82584]
    =================================
    0x4d: v4d(0x1eb9e467) = CONST 
    0x52: v52 = EQ v4d(0x1eb9e467), v35
    0x7d584: v7d584(0x82584) = CONST 
    0x7d5a4: JUMPI v7d584(0x82584), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x82f84]
    =================================
    0x58: v58(0x521eb273) = CONST 
    0x5d: v5d = EQ v58(0x521eb273), v35
    0x7df84: v7df84(0x82f84) = CONST 
    0x7dfa4: JUMPI v7df84(0x82f84), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x83984]
    =================================
    0x63: v63(0x8da5cb5b) = CONST 
    0x68: v68 = EQ v63(0x8da5cb5b), v35
    0x7e984: v7e984(0x83984) = CONST 
    0x7e9a4: JUMPI v7e984(0x83984), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x84384]
    =================================
    0x6e: v6e(0x95de8674) = CONST 
    0x73: v73 = EQ v6e(0x95de8674), v35
    0x7f384: v7f384(0x84384) = CONST 
    0x7f3a4: JUMPI v7f384(0x84384), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x80784, 0x84d84]
    =================================
    0x79: v79(0xdeaa59df) = CONST 
    0x7e: v7e = EQ v79(0xdeaa59df), v35
    0x7fd84: v7fd84(0x84d84) = CONST 
    0x7fda4: JUMPI v7fd84(0x84d84), v7e

    Begin block 0x80784
    prev=[0x0, 0x78], succ=[]
    =================================
    0x807a4: v807a4(0x83) = CONST 
    0x807c4: CALLPRIVATE v807a4(0x83)

    Begin block 0x84d84
    prev=[0x78], succ=[]
    =================================
    0x84da4: v84da4(0x2cc) = CONST 
    0x84dc4: CALLPRIVATE v84da4(0x2cc)

    Begin block 0x84384
    prev=[0x6d], succ=[]
    =================================
    0x843a4: v843a4(0x213) = CONST 
    0x843c4: CALLPRIVATE v843a4(0x213)

    Begin block 0x83984
    prev=[0x62], succ=[]
    =================================
    0x839a4: v839a4(0x1bc) = CONST 
    0x839c4: CALLPRIVATE v839a4(0x1bc)

    Begin block 0x82f84
    prev=[0x57], succ=[]
    =================================
    0x82fa4: v82fa4(0x165) = CONST 
    0x82fc4: CALLPRIVATE v82fa4(0x165)

    Begin block 0x82584
    prev=[0x4c], succ=[]
    =================================
    0x825a4: v825a4(0x10e) = CONST 
    0x825c4: CALLPRIVATE v825a4(0x10e)

    Begin block 0x81b84
    prev=[0x41], succ=[]
    =================================
    0x81ba4: v81ba4(0xcb) = CONST 
    0x81bc4: CALLPRIVATE v81ba4(0xcb)

    Begin block 0x81184
    prev=[0xd], succ=[]
    =================================
    0x811a4: v811a4(0x88) = CONST 
    0x811c4: CALLPRIVATE v811a4(0x88)

}

function nsys()() public {
    Begin block 0x10e
    prev=[], succ=[0x116, 0x11a]
    =================================
    0x10f: v10f = CALLVALUE 
    0x111: v111 = ISZERO v10f
    0x112: v112(0x11a) = CONST 
    0x115: JUMPI v112(0x11a), v111

    Begin block 0x116
    prev=[0x10e], succ=[]
    =================================
    0x116: v116(0x0) = CONST 
    0x119: REVERT v116(0x0), v116(0x0)

    Begin block 0x11a
    prev=[0x10e], succ=[0x44c]
    =================================
    0x11c: v11c(0x123) = CONST 
    0x11f: v11f(0x44c) = CONST 
    0x122: JUMP v11f(0x44c)

    Begin block 0x44c
    prev=[0x11a], succ=[0x123]
    =================================
    0x44d: v44d(0x1) = CONST 
    0x44f: v44f(0x0) = CONST 
    0x452: v452 = SLOAD v44d(0x1)
    0x454: v454(0x100) = CONST 
    0x457: v457(0x1) = EXP v454(0x100), v44f(0x0)
    0x459: v459 = DIV v452, v457(0x1)
    0x45a: v45a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x46f: v46f = AND v45a(0xffffffffffffffffffffffffffffffffffffffff), v459
    0x471: JUMP v11c(0x123)

    Begin block 0x123
    prev=[0x44c], succ=[]
    =================================
    0x124: v124(0x40) = CONST 
    0x126: v126 = MLOAD v124(0x40)
    0x129: v129(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e: v13e = AND v129(0xffffffffffffffffffffffffffffffffffffffff), v46f
    0x13f: v13f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154: v154 = AND v13f(0xffffffffffffffffffffffffffffffffffffffff), v13e
    0x156: MSTORE v126, v154
    0x157: v157(0x20) = CONST 
    0x159: v159 = ADD v157(0x20), v126
    0x15d: v15d(0x40) = CONST 
    0x15f: v15f = MLOAD v15d(0x40)
    0x162: v162 = SUB v159, v15f
    0x164: RETURN v15f, v162

}

function wallet()() public {
    Begin block 0x165
    prev=[], succ=[0x16d, 0x171]
    =================================
    0x166: v166 = CALLVALUE 
    0x168: v168 = ISZERO v166
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0x165], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0x165], succ=[0x472]
    =================================
    0x173: v173(0x17a) = CONST 
    0x176: v176(0x472) = CONST 
    0x179: JUMP v176(0x472)

    Begin block 0x472
    prev=[0x171], succ=[0x17a]
    =================================
    0x473: v473(0x2) = CONST 
    0x475: v475(0x0) = CONST 
    0x478: v478 = SLOAD v473(0x2)
    0x47a: v47a(0x100) = CONST 
    0x47d: v47d(0x1) = EXP v47a(0x100), v475(0x0)
    0x47f: v47f = DIV v478, v47d(0x1)
    0x480: v480(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x495: v495 = AND v480(0xffffffffffffffffffffffffffffffffffffffff), v47f
    0x497: JUMP v173(0x17a)

    Begin block 0x17a
    prev=[0x472], succ=[]
    =================================
    0x17b: v17b(0x40) = CONST 
    0x17d: v17d = MLOAD v17b(0x40)
    0x180: v180(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195: v195 = AND v180(0xffffffffffffffffffffffffffffffffffffffff), v495
    0x196: v196(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ab: v1ab = AND v196(0xffffffffffffffffffffffffffffffffffffffff), v195
    0x1ad: MSTORE v17d, v1ab
    0x1ae: v1ae(0x20) = CONST 
    0x1b0: v1b0 = ADD v1ae(0x20), v17d
    0x1b4: v1b4(0x40) = CONST 
    0x1b6: v1b6 = MLOAD v1b4(0x40)
    0x1b9: v1b9 = SUB v1b0, v1b6
    0x1bb: RETURN v1b6, v1b9

}

function owner()() public {
    Begin block 0x1bc
    prev=[], succ=[0x1c4, 0x1c8]
    =================================
    0x1bd: v1bd = CALLVALUE 
    0x1bf: v1bf = ISZERO v1bd
    0x1c0: v1c0(0x1c8) = CONST 
    0x1c3: JUMPI v1c0(0x1c8), v1bf

    Begin block 0x1c4
    prev=[0x1bc], succ=[]
    =================================
    0x1c4: v1c4(0x0) = CONST 
    0x1c7: REVERT v1c4(0x0), v1c4(0x0)

    Begin block 0x1c8
    prev=[0x1bc], succ=[0x498]
    =================================
    0x1ca: v1ca(0x1d1) = CONST 
    0x1cd: v1cd(0x498) = CONST 
    0x1d0: JUMP v1cd(0x498)

    Begin block 0x498
    prev=[0x1c8], succ=[0x1d1]
    =================================
    0x499: v499(0x0) = CONST 
    0x49d: v49d = SLOAD v499(0x0)
    0x49f: v49f(0x100) = CONST 
    0x4a2: v4a2(0x1) = EXP v49f(0x100), v499(0x0)
    0x4a4: v4a4 = DIV v49d, v4a2(0x1)
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ba: v4ba = AND v4a5(0xffffffffffffffffffffffffffffffffffffffff), v4a4
    0x4bc: JUMP v1ca(0x1d1)

    Begin block 0x1d1
    prev=[0x498], succ=[]
    =================================
    0x1d2: v1d2(0x40) = CONST 
    0x1d4: v1d4 = MLOAD v1d2(0x40)
    0x1d7: v1d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ec: v1ec = AND v1d7(0xffffffffffffffffffffffffffffffffffffffff), v4ba
    0x1ed: v1ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x202: v202 = AND v1ed(0xffffffffffffffffffffffffffffffffffffffff), v1ec
    0x204: MSTORE v1d4, v202
    0x205: v205(0x20) = CONST 
    0x207: v207 = ADD v205(0x20), v1d4
    0x20b: v20b(0x40) = CONST 
    0x20d: v20d = MLOAD v20b(0x40)
    0x210: v210 = SUB v207, v20d
    0x212: RETURN v20d, v210

}

function createToken(uint256,string,uint8,string)() public {
    Begin block 0x213
    prev=[], succ=[0x2ca]
    =================================
    0x214: v214(0x2ca) = CONST 
    0x217: v217(0x4) = CONST 
    0x21a: v21a = CALLDATASIZE 
    0x21b: v21b = SUB v21a, v217(0x4)
    0x21d: v21d = ADD v217(0x4), v21b
    0x221: v221 = CALLDATALOAD v217(0x4)
    0x223: v223(0x20) = CONST 
    0x225: v225(0x24) = ADD v223(0x20), v217(0x4)
    0x22b: v22b = CALLDATALOAD v225(0x24)
    0x22d: v22d(0x20) = CONST 
    0x22f: v22f(0x44) = ADD v22d(0x20), v225(0x24)
    0x232: v232 = ADD v217(0x4), v22b
    0x234: v234 = CALLDATALOAD v232
    0x236: v236(0x20) = CONST 
    0x238: v238 = ADD v236(0x20), v232
    0x23c: v23c(0x1f) = CONST 
    0x23e: v23e = ADD v23c(0x1f), v234
    0x23f: v23f(0x20) = CONST 
    0x243: v243 = DIV v23e, v23f(0x20)
    0x244: v244 = MUL v243, v23f(0x20)
    0x245: v245(0x20) = CONST 
    0x247: v247 = ADD v245(0x20), v244
    0x248: v248(0x40) = CONST 
    0x24a: v24a = MLOAD v248(0x40)
    0x24d: v24d = ADD v24a, v247
    0x24e: v24e(0x40) = CONST 
    0x250: MSTORE v24e(0x40), v24d
    0x258: MSTORE v24a, v234
    0x259: v259(0x20) = CONST 
    0x25b: v25b = ADD v259(0x20), v24a
    0x261: CALLDATACOPY v25b, v238, v234
    0x263: v263 = ADD v25b, v234
    0x271: v271 = CALLDATALOAD v22f(0x44)
    0x272: v272(0xff) = CONST 
    0x274: v274 = AND v272(0xff), v271
    0x276: v276(0x20) = CONST 
    0x278: v278(0x64) = ADD v276(0x20), v22f(0x44)
    0x27e: v27e = CALLDATALOAD v278(0x64)
    0x280: v280(0x20) = CONST 
    0x282: v282(0x84) = ADD v280(0x20), v278(0x64)
    0x285: v285 = ADD v217(0x4), v27e
    0x287: v287 = CALLDATALOAD v285
    0x289: v289(0x20) = CONST 
    0x28b: v28b = ADD v289(0x20), v285
    0x28f: v28f(0x1f) = CONST 
    0x291: v291 = ADD v28f(0x1f), v287
    0x292: v292(0x20) = CONST 
    0x296: v296 = DIV v291, v292(0x20)
    0x297: v297 = MUL v296, v292(0x20)
    0x298: v298(0x20) = CONST 
    0x29a: v29a = ADD v298(0x20), v297
    0x29b: v29b(0x40) = CONST 
    0x29d: v29d = MLOAD v29b(0x40)
    0x2a0: v2a0 = ADD v29d, v29a
    0x2a1: v2a1(0x40) = CONST 
    0x2a3: MSTORE v2a1(0x40), v2a0
    0x2ab: MSTORE v29d, v287
    0x2ac: v2ac(0x20) = CONST 
    0x2ae: v2ae = ADD v2ac(0x20), v29d
    0x2b4: CALLDATACOPY v2ae, v28b, v287
    0x2b6: v2b6 = ADD v2ae, v287
    0x2c6: v2c6(0x4bd) = CONST 
    0x2c9: CALLPRIVATE v2c6(0x4bd), v29d, v274, v24a, v221, v214(0x2ca)

    Begin block 0x2ca
    prev=[0x213], succ=[]
    =================================
    0x2cb: STOP 

}

function setWallet(address)() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cc], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cc], succ=[0xe5e]
    =================================
    0x2da: v2da(0x30d) = CONST 
    0x2dd: v2dd(0x4) = CONST 
    0x2e0: v2e0 = CALLDATASIZE 
    0x2e1: v2e1 = SUB v2e0, v2dd(0x4)
    0x2e3: v2e3 = ADD v2dd(0x4), v2e1
    0x2e7: v2e7 = CALLDATALOAD v2dd(0x4)
    0x2e8: v2e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fd: v2fd = AND v2e8(0xffffffffffffffffffffffffffffffffffffffff), v2e7
    0x2ff: v2ff(0x20) = CONST 
    0x301: v301(0x24) = ADD v2ff(0x20), v2dd(0x4)
    0x309: v309(0xe5e) = CONST 
    0x30c: JUMP v309(0xe5e)

    Begin block 0xe5e
    prev=[0x2d8], succ=[0xeb5, 0xeb9]
    =================================
    0xe5f: ve5f(0x0) = CONST 
    0xe63: ve63 = SLOAD ve5f(0x0)
    0xe65: ve65(0x100) = CONST 
    0xe68: ve68(0x1) = EXP ve65(0x100), ve5f(0x0)
    0xe6a: ve6a = DIV ve63, ve68(0x1)
    0xe6b: ve6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe80: ve80 = AND ve6b(0xffffffffffffffffffffffffffffffffffffffff), ve6a
    0xe81: ve81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe96: ve96 = AND ve81(0xffffffffffffffffffffffffffffffffffffffff), ve80
    0xe97: ve97 = CALLER 
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xead: vead = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), ve97
    0xeae: veae = EQ vead, ve96
    0xeaf: veaf = ISZERO veae
    0xeb0: veb0 = ISZERO veaf
    0xeb1: veb1(0xeb9) = CONST 
    0xeb4: JUMPI veb1(0xeb9), veb0

    Begin block 0xeb5
    prev=[0xe5e], succ=[]
    =================================
    0xeb5: veb5(0x0) = CONST 
    0xeb8: REVERT veb5(0x0), veb5(0x0)

    Begin block 0xeb9
    prev=[0xe5e], succ=[0x30d]
    =================================
    0xebb: vebb(0x2) = CONST 
    0xebd: vebd(0x0) = CONST 
    0xebf: vebf(0x100) = CONST 
    0xec2: vec2(0x1) = EXP vebf(0x100), vebd(0x0)
    0xec4: vec4 = SLOAD vebb(0x2)
    0xec6: vec6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedb: vedb(0xffffffffffffffffffffffffffffffffffffffff) = MUL vec6(0xffffffffffffffffffffffffffffffffffffffff), vec2(0x1)
    0xedc: vedc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vedb(0xffffffffffffffffffffffffffffffffffffffff)
    0xedd: vedd = AND vedc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vec4
    0xee0: vee0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef5: vef5 = AND vee0(0xffffffffffffffffffffffffffffffffffffffff), v2fd
    0xef6: vef6 = MUL vef5, vec2(0x1)
    0xef7: vef7 = OR vef6, vedd
    0xef9: SSTORE vebb(0x2), vef7
    0xefc: JUMP v2da(0x30d)

    Begin block 0x30d
    prev=[0xeb9], succ=[]
    =================================
    0x30e: STOP 

}

function 0x4bd(v4bdarg0, v4bdarg1, v4bdarg2, v4bdarg3, v4bdarg4) private {
    Begin block 0x4bd
    prev=[], succ=[0xefd]
    =================================
    0x4be: v4be(0x0) = CONST 
    0x4c1: v4c1(0x4c8) = CONST 
    0x4c4: v4c4(0xefd) = CONST 
    0x4c7: JUMP v4c4(0xefd)

    Begin block 0xefd
    prev=[0x4bd], succ=[0x4c8]
    =================================
    0xefe: vefe(0x40) = CONST 
    0xf00: vf00 = MLOAD vefe(0x40)
    0xf01: vf01(0x1a81) = CONST 
    0xf05: vf05(0xf0e) = CONST 
    0xf09: CODECOPY vf00, vf05(0xf0e), vf01(0x1a81)
    0xf0a: vf0a = ADD vf01(0x1a81), vf00
    0xf0c: JUMP v4c1(0x4c8)

    Begin block 0x4c8
    prev=[0xefd], succ=[0x4db, 0x4e4]
    =================================
    0x4c9: v4c9(0x40) = CONST 
    0x4cb: v4cb = MLOAD v4c9(0x40)
    0x4ce: v4ce = SUB vf0a, v4cb
    0x4d0: v4d0(0x0) = CONST 
    0x4d2: v4d2 = CREATE v4d0(0x0), v4cb, v4ce
    0x4d4: v4d4 = ISZERO v4d2
    0x4d6: v4d6 = ISZERO v4d4
    0x4d7: v4d7(0x4e4) = CONST 
    0x4da: JUMPI v4d7(0x4e4), v4d6

    Begin block 0x4db
    prev=[0x4c8], succ=[]
    =================================
    0x4db: v4db = RETURNDATASIZE 
    0x4dc: v4dc(0x0) = CONST 
    0x4df: RETURNDATACOPY v4dc(0x0), v4dc(0x0), v4db
    0x4e0: v4e0 = RETURNDATASIZE 
    0x4e1: v4e1(0x0) = CONST 
    0x4e3: REVERT v4e1(0x0), v4e0

    Begin block 0x4e4
    prev=[0x4c8], succ=[0x569, 0x56d]
    =================================
    0x4e8: v4e8(0x1) = CONST 
    0x4ea: v4ea(0x0) = CONST 
    0x4ed: v4ed = SLOAD v4e8(0x1)
    0x4ef: v4ef(0x100) = CONST 
    0x4f2: v4f2(0x1) = EXP v4ef(0x100), v4ea(0x0)
    0x4f4: v4f4 = DIV v4ed, v4f2(0x1)
    0x4f5: v4f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50a: v50a = AND v4f5(0xffffffffffffffffffffffffffffffffffffffff), v4f4
    0x50b: v50b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x520: v520 = AND v50b(0xffffffffffffffffffffffffffffffffffffffff), v50a
    0x521: v521(0x13faede6) = CONST 
    0x526: v526(0x40) = CONST 
    0x528: v528 = MLOAD v526(0x40)
    0x52a: v52a(0xffffffff) = CONST 
    0x52f: v52f(0x13faede6) = AND v52a(0xffffffff), v521(0x13faede6)
    0x530: v530(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x54e: v54e(0x13faede600000000000000000000000000000000000000000000000000000000) = MUL v530(0x100000000000000000000000000000000000000000000000000000000), v52f(0x13faede6)
    0x550: MSTORE v528, v54e(0x13faede600000000000000000000000000000000000000000000000000000000)
    0x551: v551(0x4) = CONST 
    0x553: v553 = ADD v551(0x4), v528
    0x554: v554(0x20) = CONST 
    0x556: v556(0x40) = CONST 
    0x558: v558 = MLOAD v556(0x40)
    0x55b: v55b = SUB v553, v558
    0x55d: v55d(0x0) = CONST 
    0x561: v561 = EXTCODESIZE v520
    0x562: v562 = ISZERO v561
    0x564: v564 = ISZERO v562
    0x565: v565(0x56d) = CONST 
    0x568: JUMPI v565(0x56d), v564

    Begin block 0x569
    prev=[0x4e4], succ=[]
    =================================
    0x569: v569(0x0) = CONST 
    0x56c: REVERT v569(0x0), v569(0x0)

    Begin block 0x56d
    prev=[0x4e4], succ=[0x578, 0x581]
    =================================
    0x56f: v56f = GAS 
    0x570: v570 = CALL v56f, v520, v55d(0x0), v558, v55b, v558, v554(0x20)
    0x571: v571 = ISZERO v570
    0x573: v573 = ISZERO v571
    0x574: v574(0x581) = CONST 
    0x577: JUMPI v574(0x581), v573

    Begin block 0x578
    prev=[0x56d], succ=[]
    =================================
    0x578: v578 = RETURNDATASIZE 
    0x579: v579(0x0) = CONST 
    0x57c: RETURNDATACOPY v579(0x0), v579(0x0), v578
    0x57d: v57d = RETURNDATASIZE 
    0x57e: v57e(0x0) = CONST 
    0x580: REVERT v57e(0x0), v57d

    Begin block 0x581
    prev=[0x56d], succ=[0x593, 0x597]
    =================================
    0x586: v586(0x40) = CONST 
    0x588: v588 = MLOAD v586(0x40)
    0x589: v589 = RETURNDATASIZE 
    0x58a: v58a(0x20) = CONST 
    0x58d: v58d = LT v589, v58a(0x20)
    0x58e: v58e = ISZERO v58d
    0x58f: v58f(0x597) = CONST 
    0x592: JUMPI v58f(0x597), v58e

    Begin block 0x593
    prev=[0x581], succ=[]
    =================================
    0x593: v593(0x0) = CONST 
    0x596: REVERT v593(0x0), v593(0x0)

    Begin block 0x597
    prev=[0x581], succ=[0x5b4, 0xa10]
    =================================
    0x599: v599 = ADD v588, v589
    0x59d: v59d = MLOAD v588
    0x59f: v59f(0x20) = CONST 
    0x5a1: v5a1 = ADD v59f(0x20), v588
    0x5ac: v5ac = CALLVALUE 
    0x5ad: v5ad = LT v5ac, v59d
    0x5ae: v5ae = ISZERO v5ad
    0x5af: v5af = ISZERO v5ae
    0x5b0: v5b0(0xa10) = CONST 
    0x5b3: JUMPI v5b0(0xa10), v5af

    Begin block 0x5b4
    prev=[0x597], succ=[0x612, 0x61b]
    =================================
    0x5b4: v5b4(0x2) = CONST 
    0x5b6: v5b6(0x0) = CONST 
    0x5b9: v5b9 = SLOAD v5b4(0x2)
    0x5bb: v5bb(0x100) = CONST 
    0x5be: v5be(0x1) = EXP v5bb(0x100), v5b6(0x0)
    0x5c0: v5c0 = DIV v5b9, v5be(0x1)
    0x5c1: v5c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d6: v5d6 = AND v5c1(0xffffffffffffffffffffffffffffffffffffffff), v5c0
    0x5d7: v5d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ec: v5ec = AND v5d7(0xffffffffffffffffffffffffffffffffffffffff), v5d6
    0x5ed: v5ed(0x8fc) = CONST 
    0x5f0: v5f0 = CALLVALUE 
    0x5f3: v5f3 = ISZERO v5f0
    0x5f4: v5f4 = MUL v5f3, v5ed(0x8fc)
    0x5f6: v5f6(0x40) = CONST 
    0x5f8: v5f8 = MLOAD v5f6(0x40)
    0x5f9: v5f9(0x0) = CONST 
    0x5fb: v5fb(0x40) = CONST 
    0x5fd: v5fd = MLOAD v5fb(0x40)
    0x600: v600 = SUB v5f8, v5fd
    0x605: v605 = CALL v5f4, v5ec, v5f0, v5fd, v600, v5fd, v5f9(0x0)
    0x60b: v60b = ISZERO v605
    0x60d: v60d = ISZERO v60b
    0x60e: v60e(0x61b) = CONST 
    0x611: JUMPI v60e(0x61b), v60d

    Begin block 0x612
    prev=[0x5b4], succ=[]
    =================================
    0x612: v612 = RETURNDATASIZE 
    0x613: v613(0x0) = CONST 
    0x616: RETURNDATACOPY v613(0x0), v613(0x0), v612
    0x617: v617 = RETURNDATASIZE 
    0x618: v618(0x0) = CONST 
    0x61a: REVERT v618(0x0), v617

    Begin block 0x61b
    prev=[0x5b4], succ=[0x6d5]
    =================================
    0x61e: v61e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x633: v633 = AND v61e(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x634: v634(0x8047cf41) = CONST 
    0x63d: v63d = CALLER 
    0x63e: v63e(0x40) = CONST 
    0x640: v640 = MLOAD v63e(0x40)
    0x642: v642(0xffffffff) = CONST 
    0x647: v647(0x8047cf41) = AND v642(0xffffffff), v634(0x8047cf41)
    0x648: v648(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x666: v666(0x8047cf4100000000000000000000000000000000000000000000000000000000) = MUL v648(0x100000000000000000000000000000000000000000000000000000000), v647(0x8047cf41)
    0x668: MSTORE v640, v666(0x8047cf4100000000000000000000000000000000000000000000000000000000)
    0x669: v669(0x4) = CONST 
    0x66b: v66b = ADD v669(0x4), v640
    0x66f: MSTORE v66b, v4bdarg3
    0x670: v670(0x20) = CONST 
    0x672: v672 = ADD v670(0x20), v66b
    0x674: v674(0x20) = CONST 
    0x676: v676 = ADD v674(0x20), v672
    0x678: v678(0xff) = CONST 
    0x67a: v67a = AND v678(0xff), v4bdarg1
    0x67b: v67b(0xff) = CONST 
    0x67d: v67d = AND v67b(0xff), v67a
    0x67f: MSTORE v676, v67d
    0x680: v680(0x20) = CONST 
    0x682: v682 = ADD v680(0x20), v676
    0x684: v684(0x20) = CONST 
    0x686: v686 = ADD v684(0x20), v682
    0x688: v688(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69d: v69d = AND v688(0xffffffffffffffffffffffffffffffffffffffff), v63d
    0x69e: v69e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b3: v6b3 = AND v69e(0xffffffffffffffffffffffffffffffffffffffff), v69d
    0x6b5: MSTORE v686, v6b3
    0x6b6: v6b6(0x20) = CONST 
    0x6b8: v6b8 = ADD v6b6(0x20), v686
    0x6bb: v6bb = SUB v6b8, v66b
    0x6bd: MSTORE v672, v6bb
    0x6c1: v6c1 = MLOAD v4bdarg2
    0x6c3: MSTORE v6b8, v6c1
    0x6c4: v6c4(0x20) = CONST 
    0x6c6: v6c6 = ADD v6c4(0x20), v6b8
    0x6ca: v6ca = MLOAD v4bdarg2
    0x6cc: v6cc(0x20) = CONST 
    0x6ce: v6ce = ADD v6cc(0x20), v4bdarg2
    0x6d3: v6d3(0x0) = CONST 
    0x5392: v5392(0x6d5) = CONST 
    0x53b2: JUMP v5392(0x6d5)

    Begin block 0x6d5
    prev=[0x61b, 0x6de], succ=[0x6de, 0x6f0]
    =================================
    0x6d5_0x0: v6d5_0 = PHI v6d3(0x0), v6e9
    0x6d8: v6d8 = LT v6d5_0, v6ca
    0x6d9: v6d9 = ISZERO v6d8
    0x6da: v6da(0x6f0) = CONST 
    0x6dd: JUMPI v6da(0x6f0), v6d9

    Begin block 0x6de
    prev=[0x6d5], succ=[0x6d5]
    =================================
    0x6de_0x0: v6de_0 = PHI v6d3(0x0), v6e9
    0x6e0: v6e0 = ADD v6ce, v6de_0
    0x6e1: v6e1 = MLOAD v6e0
    0x6e4: v6e4 = ADD v6c6, v6de_0
    0x6e5: MSTORE v6e4, v6e1
    0x6e6: v6e6(0x20) = CONST 
    0x6e9: v6e9 = ADD v6de_0, v6e6(0x20)
    0x6ec: v6ec(0x6d5) = CONST 
    0x6ef: JUMP v6ec(0x6d5)

    Begin block 0x6f0
    prev=[0x6d5], succ=[0x704, 0x71d]
    =================================
    0x6f9: v6f9 = ADD v6ca, v6c6
    0x6fb: v6fb(0x1f) = CONST 
    0x6fd: v6fd = AND v6fb(0x1f), v6ca
    0x6ff: v6ff = ISZERO v6fd
    0x700: v700(0x71d) = CONST 
    0x703: JUMPI v700(0x71d), v6ff

    Begin block 0x704
    prev=[0x6f0], succ=[0x71d]
    =================================
    0x706: v706 = SUB v6f9, v6fd
    0x708: v708 = MLOAD v706
    0x709: v709(0x1) = CONST 
    0x70c: v70c(0x20) = CONST 
    0x70e: v70e = SUB v70c(0x20), v6fd
    0x70f: v70f(0x100) = CONST 
    0x712: v712 = EXP v70f(0x100), v70e
    0x713: v713 = SUB v712, v709(0x1)
    0x714: v714 = NOT v713
    0x715: v715 = AND v714, v708
    0x717: MSTORE v706, v715
    0x718: v718(0x20) = CONST 
    0x71a: v71a = ADD v718(0x20), v706
    0x5d92: v5d92(0x71d) = CONST 
    0x5db2: JUMP v5d92(0x71d)

    Begin block 0x71d
    prev=[0x6f0, 0x704], succ=[0x73b]
    =================================
    0x71d_0x1: v71d_1 = PHI v6f9, v71a
    0x721: v721 = SUB v71d_1, v66b
    0x723: MSTORE v682, v721
    0x727: v727 = MLOAD v4bdarg0
    0x729: MSTORE v71d_1, v727
    0x72a: v72a(0x20) = CONST 
    0x72c: v72c = ADD v72a(0x20), v71d_1
    0x730: v730 = MLOAD v4bdarg0
    0x732: v732(0x20) = CONST 
    0x734: v734 = ADD v732(0x20), v4bdarg0
    0x739: v739(0x0) = CONST 
    0x6792: v6792(0x73b) = CONST 
    0x67b2: JUMP v6792(0x73b)

    Begin block 0x73b
    prev=[0x71d, 0x744], succ=[0x744, 0x756]
    =================================
    0x73b_0x0: v73b_0 = PHI v739(0x0), v74f
    0x73e: v73e = LT v73b_0, v730
    0x73f: v73f = ISZERO v73e
    0x740: v740(0x756) = CONST 
    0x743: JUMPI v740(0x756), v73f

    Begin block 0x744
    prev=[0x73b], succ=[0x73b]
    =================================
    0x744_0x0: v744_0 = PHI v739(0x0), v74f
    0x746: v746 = ADD v734, v744_0
    0x747: v747 = MLOAD v746
    0x74a: v74a = ADD v72c, v744_0
    0x74b: MSTORE v74a, v747
    0x74c: v74c(0x20) = CONST 
    0x74f: v74f = ADD v744_0, v74c(0x20)
    0x752: v752(0x73b) = CONST 
    0x755: JUMP v752(0x73b)

    Begin block 0x756
    prev=[0x73b], succ=[0x76a, 0x783]
    =================================
    0x75f: v75f = ADD v730, v72c
    0x761: v761(0x1f) = CONST 
    0x763: v763 = AND v761(0x1f), v730
    0x765: v765 = ISZERO v763
    0x766: v766(0x783) = CONST 
    0x769: JUMPI v766(0x783), v765

    Begin block 0x76a
    prev=[0x756], succ=[0x783]
    =================================
    0x76c: v76c = SUB v75f, v763
    0x76e: v76e = MLOAD v76c
    0x76f: v76f(0x1) = CONST 
    0x772: v772(0x20) = CONST 
    0x774: v774 = SUB v772(0x20), v763
    0x775: v775(0x100) = CONST 
    0x778: v778 = EXP v775(0x100), v774
    0x779: v779 = SUB v778, v76f(0x1)
    0x77a: v77a = NOT v779
    0x77b: v77b = AND v77a, v76e
    0x77d: MSTORE v76c, v77b
    0x77e: v77e(0x20) = CONST 
    0x780: v780 = ADD v77e(0x20), v76c
    0x7192: v7192(0x783) = CONST 
    0x71b2: JUMP v7192(0x783)

    Begin block 0x783
    prev=[0x756, 0x76a], succ=[0x7a3, 0x7a7]
    =================================
    0x783_0x1: v783_1 = PHI v75f, v780
    0x78e: v78e(0x20) = CONST 
    0x790: v790(0x40) = CONST 
    0x792: v792 = MLOAD v790(0x40)
    0x795: v795 = SUB v783_1, v792
    0x797: v797(0x0) = CONST 
    0x79b: v79b = EXTCODESIZE v633
    0x79c: v79c = ISZERO v79b
    0x79e: v79e = ISZERO v79c
    0x79f: v79f(0x7a7) = CONST 
    0x7a2: JUMPI v79f(0x7a7), v79e

    Begin block 0x7a3
    prev=[0x783], succ=[]
    =================================
    0x7a3: v7a3(0x0) = CONST 
    0x7a6: REVERT v7a3(0x0), v7a3(0x0)

    Begin block 0x7a7
    prev=[0x783], succ=[0x7b2, 0x7bb]
    =================================
    0x7a9: v7a9 = GAS 
    0x7aa: v7aa = CALL v7a9, v633, v797(0x0), v792, v795, v792, v78e(0x20)
    0x7ab: v7ab = ISZERO v7aa
    0x7ad: v7ad = ISZERO v7ab
    0x7ae: v7ae(0x7bb) = CONST 
    0x7b1: JUMPI v7ae(0x7bb), v7ad

    Begin block 0x7b2
    prev=[0x7a7], succ=[]
    =================================
    0x7b2: v7b2 = RETURNDATASIZE 
    0x7b3: v7b3(0x0) = CONST 
    0x7b6: RETURNDATACOPY v7b3(0x0), v7b3(0x0), v7b2
    0x7b7: v7b7 = RETURNDATASIZE 
    0x7b8: v7b8(0x0) = CONST 
    0x7ba: REVERT v7b8(0x0), v7b7

    Begin block 0x7bb
    prev=[0x7a7], succ=[0x7cd, 0x7d1]
    =================================
    0x7c0: v7c0(0x40) = CONST 
    0x7c2: v7c2 = MLOAD v7c0(0x40)
    0x7c3: v7c3 = RETURNDATASIZE 
    0x7c4: v7c4(0x20) = CONST 
    0x7c7: v7c7 = LT v7c3, v7c4(0x20)
    0x7c8: v7c8 = ISZERO v7c7
    0x7c9: v7c9(0x7d1) = CONST 
    0x7cc: JUMPI v7c9(0x7d1), v7c8

    Begin block 0x7cd
    prev=[0x7bb], succ=[]
    =================================
    0x7cd: v7cd(0x0) = CONST 
    0x7d0: REVERT v7cd(0x0), v7cd(0x0)

    Begin block 0x7d1
    prev=[0x7bb], succ=[0x7e9, 0x7ed]
    =================================
    0x7d3: v7d3 = ADD v7c2, v7c3
    0x7d7: v7d7 = MLOAD v7c2
    0x7d9: v7d9(0x20) = CONST 
    0x7db: v7db = ADD v7d9(0x20), v7c2
    0x7e3: v7e3 = ISZERO v7d7
    0x7e4: v7e4 = ISZERO v7e3
    0x7e5: v7e5(0x7ed) = CONST 
    0x7e8: JUMPI v7e5(0x7ed), v7e4

    Begin block 0x7e9
    prev=[0x7d1], succ=[]
    =================================
    0x7e9: v7e9(0x0) = CONST 
    0x7ec: REVERT v7e9(0x0), v7e9(0x0)

    Begin block 0x7ed
    prev=[0x7d1], succ=[0x8f3]
    =================================
    0x7ee: v7ee(0x1) = CONST 
    0x7f0: v7f0(0x0) = CONST 
    0x7f3: v7f3 = SLOAD v7ee(0x1)
    0x7f5: v7f5(0x100) = CONST 
    0x7f8: v7f8(0x1) = EXP v7f5(0x100), v7f0(0x0)
    0x7fa: v7fa = DIV v7f3, v7f8(0x1)
    0x7fb: v7fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x810: v810 = AND v7fb(0xffffffffffffffffffffffffffffffffffffffff), v7fa
    0x811: v811(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x826: v826 = AND v811(0xffffffffffffffffffffffffffffffffffffffff), v810
    0x827: v827(0xd6a3e671) = CONST 
    0x82d: v82d = CALLER 
    0x830: v830(0x0) = CONST 
    0x832: v832(0x40) = CONST 
    0x834: v834 = MLOAD v832(0x40)
    0x836: v836(0xffffffff) = CONST 
    0x83b: v83b(0xd6a3e671) = AND v836(0xffffffff), v827(0xd6a3e671)
    0x83c: v83c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x85a: v85a(0xd6a3e67100000000000000000000000000000000000000000000000000000000) = MUL v83c(0x100000000000000000000000000000000000000000000000000000000), v83b(0xd6a3e671)
    0x85c: MSTORE v834, v85a(0xd6a3e67100000000000000000000000000000000000000000000000000000000)
    0x85d: v85d(0x4) = CONST 
    0x85f: v85f = ADD v85d(0x4), v834
    0x862: v862(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x877: v877 = AND v862(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0x878: v878(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88d: v88d = AND v878(0xffffffffffffffffffffffffffffffffffffffff), v877
    0x88f: MSTORE v85f, v88d
    0x890: v890(0x20) = CONST 
    0x892: v892 = ADD v890(0x20), v85f
    0x894: v894(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a9: v8a9 = AND v894(0xffffffffffffffffffffffffffffffffffffffff), v82d
    0x8aa: v8aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bf: v8bf = AND v8aa(0xffffffffffffffffffffffffffffffffffffffff), v8a9
    0x8c1: MSTORE v892, v8bf
    0x8c2: v8c2(0x20) = CONST 
    0x8c4: v8c4 = ADD v8c2(0x20), v892
    0x8c6: v8c6(0x20) = CONST 
    0x8c8: v8c8 = ADD v8c6(0x20), v8c4
    0x8ca: v8ca(0x20) = CONST 
    0x8cc: v8cc = ADD v8ca(0x20), v8c8
    0x8ce: v8ce(0x1) = ISZERO v830(0x0)
    0x8cf: v8cf(0x0) = ISZERO v8ce(0x1)
    0x8d0: v8d0(0x1) = ISZERO v8cf(0x0)
    0x8d1: v8d1(0x0) = ISZERO v8d0(0x1)
    0x8d3: MSTORE v8cc, v8d1(0x0)
    0x8d4: v8d4(0x20) = CONST 
    0x8d6: v8d6 = ADD v8d4(0x20), v8cc
    0x8d9: v8d9 = SUB v8d6, v85f
    0x8db: MSTORE v8c4, v8d9
    0x8df: v8df = MLOAD v4bdarg2
    0x8e1: MSTORE v8d6, v8df
    0x8e2: v8e2(0x20) = CONST 
    0x8e4: v8e4 = ADD v8e2(0x20), v8d6
    0x8e8: v8e8 = MLOAD v4bdarg2
    0x8ea: v8ea(0x20) = CONST 
    0x8ec: v8ec = ADD v8ea(0x20), v4bdarg2
    0x8f1: v8f1(0x0) = CONST 
    0x7b92: v7b92(0x8f3) = CONST 
    0x7bb2: JUMP v7b92(0x8f3)

    Begin block 0x8f3
    prev=[0x7ed, 0x8fc], succ=[0x8fc, 0x90e]
    =================================
    0x8f3_0x0: v8f3_0 = PHI v8f1(0x0), v907
    0x8f6: v8f6 = LT v8f3_0, v8e8
    0x8f7: v8f7 = ISZERO v8f6
    0x8f8: v8f8(0x90e) = CONST 
    0x8fb: JUMPI v8f8(0x90e), v8f7

    Begin block 0x8fc
    prev=[0x8f3], succ=[0x8f3]
    =================================
    0x8fc_0x0: v8fc_0 = PHI v8f1(0x0), v907
    0x8fe: v8fe = ADD v8ec, v8fc_0
    0x8ff: v8ff = MLOAD v8fe
    0x902: v902 = ADD v8e4, v8fc_0
    0x903: MSTORE v902, v8ff
    0x904: v904(0x20) = CONST 
    0x907: v907 = ADD v8fc_0, v904(0x20)
    0x90a: v90a(0x8f3) = CONST 
    0x90d: JUMP v90a(0x8f3)

    Begin block 0x90e
    prev=[0x8f3], succ=[0x922, 0x93b]
    =================================
    0x917: v917 = ADD v8e8, v8e4
    0x919: v919(0x1f) = CONST 
    0x91b: v91b = AND v919(0x1f), v8e8
    0x91d: v91d = ISZERO v91b
    0x91e: v91e(0x93b) = CONST 
    0x921: JUMPI v91e(0x93b), v91d

    Begin block 0x922
    prev=[0x90e], succ=[0x93b]
    =================================
    0x924: v924 = SUB v917, v91b
    0x926: v926 = MLOAD v924
    0x927: v927(0x1) = CONST 
    0x92a: v92a(0x20) = CONST 
    0x92c: v92c = SUB v92a(0x20), v91b
    0x92d: v92d(0x100) = CONST 
    0x930: v930 = EXP v92d(0x100), v92c
    0x931: v931 = SUB v930, v927(0x1)
    0x932: v932 = NOT v931
    0x933: v933 = AND v932, v926
    0x935: MSTORE v924, v933
    0x936: v936(0x20) = CONST 
    0x938: v938 = ADD v936(0x20), v924
    0x8592: v8592(0x93b) = CONST 
    0x85b2: JUMP v8592(0x93b)

    Begin block 0x93b
    prev=[0x90e, 0x922], succ=[0x959]
    =================================
    0x93b_0x1: v93b_1 = PHI v917, v938
    0x93f: v93f = SUB v93b_1, v85f
    0x941: MSTORE v8c8, v93f
    0x945: v945 = MLOAD v4bdarg0
    0x947: MSTORE v93b_1, v945
    0x948: v948(0x20) = CONST 
    0x94a: v94a = ADD v948(0x20), v93b_1
    0x94e: v94e = MLOAD v4bdarg0
    0x950: v950(0x20) = CONST 
    0x952: v952 = ADD v950(0x20), v4bdarg0
    0x957: v957(0x0) = CONST 
    0x8f92: v8f92(0x959) = CONST 
    0x8fb2: JUMP v8f92(0x959)

    Begin block 0x959
    prev=[0x93b, 0x962], succ=[0x962, 0x974]
    =================================
    0x959_0x0: v959_0 = PHI v957(0x0), v96d
    0x95c: v95c = LT v959_0, v94e
    0x95d: v95d = ISZERO v95c
    0x95e: v95e(0x974) = CONST 
    0x961: JUMPI v95e(0x974), v95d

    Begin block 0x962
    prev=[0x959], succ=[0x959]
    =================================
    0x962_0x0: v962_0 = PHI v957(0x0), v96d
    0x964: v964 = ADD v952, v962_0
    0x965: v965 = MLOAD v964
    0x968: v968 = ADD v94a, v962_0
    0x969: MSTORE v968, v965
    0x96a: v96a(0x20) = CONST 
    0x96d: v96d = ADD v962_0, v96a(0x20)
    0x970: v970(0x959) = CONST 
    0x973: JUMP v970(0x959)

    Begin block 0x974
    prev=[0x959], succ=[0x988, 0x9a1]
    =================================
    0x97d: v97d = ADD v94e, v94a
    0x97f: v97f(0x1f) = CONST 
    0x981: v981 = AND v97f(0x1f), v94e
    0x983: v983 = ISZERO v981
    0x984: v984(0x9a1) = CONST 
    0x987: JUMPI v984(0x9a1), v983

    Begin block 0x988
    prev=[0x974], succ=[0x9a1]
    =================================
    0x98a: v98a = SUB v97d, v981
    0x98c: v98c = MLOAD v98a
    0x98d: v98d(0x1) = CONST 
    0x990: v990(0x20) = CONST 
    0x992: v992 = SUB v990(0x20), v981
    0x993: v993(0x100) = CONST 
    0x996: v996 = EXP v993(0x100), v992
    0x997: v997 = SUB v996, v98d(0x1)
    0x998: v998 = NOT v997
    0x999: v999 = AND v998, v98c
    0x99b: MSTORE v98a, v999
    0x99c: v99c(0x20) = CONST 
    0x99e: v99e = ADD v99c(0x20), v98a
    0x9992: v9992(0x9a1) = CONST 
    0x99b2: JUMP v9992(0x9a1)

    Begin block 0x9a1
    prev=[0x974, 0x988], succ=[0x9c1, 0x9c5]
    =================================
    0x9a1_0x1: v9a1_1 = PHI v97d, v99e
    0x9ac: v9ac(0x20) = CONST 
    0x9ae: v9ae(0x40) = CONST 
    0x9b0: v9b0 = MLOAD v9ae(0x40)
    0x9b3: v9b3 = SUB v9a1_1, v9b0
    0x9b5: v9b5(0x0) = CONST 
    0x9b9: v9b9 = EXTCODESIZE v826
    0x9ba: v9ba = ISZERO v9b9
    0x9bc: v9bc = ISZERO v9ba
    0x9bd: v9bd(0x9c5) = CONST 
    0x9c0: JUMPI v9bd(0x9c5), v9bc

    Begin block 0x9c1
    prev=[0x9a1], succ=[]
    =================================
    0x9c1: v9c1(0x0) = CONST 
    0x9c4: REVERT v9c1(0x0), v9c1(0x0)

    Begin block 0x9c5
    prev=[0x9a1], succ=[0x9d0, 0x9d9]
    =================================
    0x9c7: v9c7 = GAS 
    0x9c8: v9c8 = CALL v9c7, v826, v9b5(0x0), v9b0, v9b3, v9b0, v9ac(0x20)
    0x9c9: v9c9 = ISZERO v9c8
    0x9cb: v9cb = ISZERO v9c9
    0x9cc: v9cc(0x9d9) = CONST 
    0x9cf: JUMPI v9cc(0x9d9), v9cb

    Begin block 0x9d0
    prev=[0x9c5], succ=[]
    =================================
    0x9d0: v9d0 = RETURNDATASIZE 
    0x9d1: v9d1(0x0) = CONST 
    0x9d4: RETURNDATACOPY v9d1(0x0), v9d1(0x0), v9d0
    0x9d5: v9d5 = RETURNDATASIZE 
    0x9d6: v9d6(0x0) = CONST 
    0x9d8: REVERT v9d6(0x0), v9d5

    Begin block 0x9d9
    prev=[0x9c5], succ=[0x9eb, 0x9ef]
    =================================
    0x9de: v9de(0x40) = CONST 
    0x9e0: v9e0 = MLOAD v9de(0x40)
    0x9e1: v9e1 = RETURNDATASIZE 
    0x9e2: v9e2(0x20) = CONST 
    0x9e5: v9e5 = LT v9e1, v9e2(0x20)
    0x9e6: v9e6 = ISZERO v9e5
    0x9e7: v9e7(0x9ef) = CONST 
    0x9ea: JUMPI v9e7(0x9ef), v9e6

    Begin block 0x9eb
    prev=[0x9d9], succ=[]
    =================================
    0x9eb: v9eb(0x0) = CONST 
    0x9ee: REVERT v9eb(0x0), v9eb(0x0)

    Begin block 0x9ef
    prev=[0x9d9], succ=[0xa07, 0xa0b]
    =================================
    0x9f1: v9f1 = ADD v9e0, v9e1
    0x9f5: v9f5 = MLOAD v9e0
    0x9f7: v9f7(0x20) = CONST 
    0x9f9: v9f9 = ADD v9f7(0x20), v9e0
    0xa01: va01 = ISZERO v9f5
    0xa02: va02 = ISZERO va01
    0xa03: va03(0xa0b) = CONST 
    0xa06: JUMPI va03(0xa0b), va02

    Begin block 0xa07
    prev=[0x9ef], succ=[]
    =================================
    0xa07: va07(0x0) = CONST 
    0xa0a: REVERT va07(0x0), va07(0x0)

    Begin block 0xa0b
    prev=[0x9ef], succ=[0x3db84]
    =================================
    0xa0c: va0c(0x3db84) = CONST 
    0xa0f: JUMP va0c(0x3db84)

    Begin block 0x3db84
    prev=[0xa0b], succ=[]
    =================================
    0x3db8b: RETURNPRIVATE v4bdarg4

    Begin block 0xa10
    prev=[0x597], succ=[0xb1e]
    =================================
    0xa12: va12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa27: va27 = AND va12(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0xa28: va28(0xad38eec3) = CONST 
    0xa31: va31 = CALLER 
    0xa32: va32(0x2) = CONST 
    0xa34: va34(0x0) = CONST 
    0xa37: va37 = SLOAD va32(0x2)
    0xa39: va39(0x100) = CONST 
    0xa3c: va3c(0x1) = EXP va39(0x100), va34(0x0)
    0xa3e: va3e = DIV va37, va3c(0x1)
    0xa3f: va3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa54: va54 = AND va3f(0xffffffffffffffffffffffffffffffffffffffff), va3e
    0xa55: va55(0x40) = CONST 
    0xa57: va57 = MLOAD va55(0x40)
    0xa59: va59(0xffffffff) = CONST 
    0xa5e: va5e(0xad38eec3) = AND va59(0xffffffff), va28(0xad38eec3)
    0xa5f: va5f(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xa7d: va7d(0xad38eec300000000000000000000000000000000000000000000000000000000) = MUL va5f(0x100000000000000000000000000000000000000000000000000000000), va5e(0xad38eec3)
    0xa7f: MSTORE va57, va7d(0xad38eec300000000000000000000000000000000000000000000000000000000)
    0xa80: va80(0x4) = CONST 
    0xa82: va82 = ADD va80(0x4), va57
    0xa86: MSTORE va82, v4bdarg3
    0xa87: va87(0x20) = CONST 
    0xa89: va89 = ADD va87(0x20), va82
    0xa8b: va8b(0x20) = CONST 
    0xa8d: va8d = ADD va8b(0x20), va89
    0xa8f: va8f(0xff) = CONST 
    0xa91: va91 = AND va8f(0xff), v4bdarg1
    0xa92: va92(0xff) = CONST 
    0xa94: va94 = AND va92(0xff), va91
    0xa96: MSTORE va8d, va94
    0xa97: va97(0x20) = CONST 
    0xa99: va99 = ADD va97(0x20), va8d
    0xa9b: va9b(0x20) = CONST 
    0xa9d: va9d = ADD va9b(0x20), va99
    0xa9f: va9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab4: vab4 = AND va9f(0xffffffffffffffffffffffffffffffffffffffff), va31
    0xab5: vab5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaca: vaca = AND vab5(0xffffffffffffffffffffffffffffffffffffffff), vab4
    0xacc: MSTORE va9d, vaca
    0xacd: vacd(0x20) = CONST 
    0xacf: vacf = ADD vacd(0x20), va9d
    0xad1: vad1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae6: vae6 = AND vad1(0xffffffffffffffffffffffffffffffffffffffff), va54
    0xae7: vae7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafc: vafc = AND vae7(0xffffffffffffffffffffffffffffffffffffffff), vae6
    0xafe: MSTORE vacf, vafc
    0xaff: vaff(0x20) = CONST 
    0xb01: vb01 = ADD vaff(0x20), vacf
    0xb04: vb04 = SUB vb01, va82
    0xb06: MSTORE va89, vb04
    0xb0a: vb0a = MLOAD v4bdarg2
    0xb0c: MSTORE vb01, vb0a
    0xb0d: vb0d(0x20) = CONST 
    0xb0f: vb0f = ADD vb0d(0x20), vb01
    0xb13: vb13 = MLOAD v4bdarg2
    0xb15: vb15(0x20) = CONST 
    0xb17: vb17 = ADD vb15(0x20), v4bdarg2
    0xb1c: vb1c(0x0) = CONST 
    0xa392: va392(0xb1e) = CONST 
    0xa3b2: JUMP va392(0xb1e)

    Begin block 0xb1e
    prev=[0xa10, 0xb27], succ=[0xb27, 0xb39]
    =================================
    0xb1e_0x0: vb1e_0 = PHI vb1c(0x0), vb32
    0xb21: vb21 = LT vb1e_0, vb13
    0xb22: vb22 = ISZERO vb21
    0xb23: vb23(0xb39) = CONST 
    0xb26: JUMPI vb23(0xb39), vb22

    Begin block 0xb27
    prev=[0xb1e], succ=[0xb1e]
    =================================
    0xb27_0x0: vb27_0 = PHI vb1c(0x0), vb32
    0xb29: vb29 = ADD vb17, vb27_0
    0xb2a: vb2a = MLOAD vb29
    0xb2d: vb2d = ADD vb0f, vb27_0
    0xb2e: MSTORE vb2d, vb2a
    0xb2f: vb2f(0x20) = CONST 
    0xb32: vb32 = ADD vb27_0, vb2f(0x20)
    0xb35: vb35(0xb1e) = CONST 
    0xb38: JUMP vb35(0xb1e)

    Begin block 0xb39
    prev=[0xb1e], succ=[0xb4d, 0xb66]
    =================================
    0xb42: vb42 = ADD vb13, vb0f
    0xb44: vb44(0x1f) = CONST 
    0xb46: vb46 = AND vb44(0x1f), vb13
    0xb48: vb48 = ISZERO vb46
    0xb49: vb49(0xb66) = CONST 
    0xb4c: JUMPI vb49(0xb66), vb48

    Begin block 0xb4d
    prev=[0xb39], succ=[0xb66]
    =================================
    0xb4f: vb4f = SUB vb42, vb46
    0xb51: vb51 = MLOAD vb4f
    0xb52: vb52(0x1) = CONST 
    0xb55: vb55(0x20) = CONST 
    0xb57: vb57 = SUB vb55(0x20), vb46
    0xb58: vb58(0x100) = CONST 
    0xb5b: vb5b = EXP vb58(0x100), vb57
    0xb5c: vb5c = SUB vb5b, vb52(0x1)
    0xb5d: vb5d = NOT vb5c
    0xb5e: vb5e = AND vb5d, vb51
    0xb60: MSTORE vb4f, vb5e
    0xb61: vb61(0x20) = CONST 
    0xb63: vb63 = ADD vb61(0x20), vb4f
    0xad92: vad92(0xb66) = CONST 
    0xadb2: JUMP vad92(0xb66)

    Begin block 0xb66
    prev=[0xb39, 0xb4d], succ=[0xb84]
    =================================
    0xb66_0x1: vb66_1 = PHI vb42, vb63
    0xb6a: vb6a = SUB vb66_1, va82
    0xb6c: MSTORE va99, vb6a
    0xb70: vb70 = MLOAD v4bdarg0
    0xb72: MSTORE vb66_1, vb70
    0xb73: vb73(0x20) = CONST 
    0xb75: vb75 = ADD vb73(0x20), vb66_1
    0xb79: vb79 = MLOAD v4bdarg0
    0xb7b: vb7b(0x20) = CONST 
    0xb7d: vb7d = ADD vb7b(0x20), v4bdarg0
    0xb82: vb82(0x0) = CONST 
    0xb792: vb792(0xb84) = CONST 
    0xb7b2: JUMP vb792(0xb84)

    Begin block 0xb84
    prev=[0xb66, 0xb8d], succ=[0xb8d, 0xb9f]
    =================================
    0xb84_0x0: vb84_0 = PHI vb82(0x0), vb98
    0xb87: vb87 = LT vb84_0, vb79
    0xb88: vb88 = ISZERO vb87
    0xb89: vb89(0xb9f) = CONST 
    0xb8c: JUMPI vb89(0xb9f), vb88

    Begin block 0xb8d
    prev=[0xb84], succ=[0xb84]
    =================================
    0xb8d_0x0: vb8d_0 = PHI vb82(0x0), vb98
    0xb8f: vb8f = ADD vb7d, vb8d_0
    0xb90: vb90 = MLOAD vb8f
    0xb93: vb93 = ADD vb75, vb8d_0
    0xb94: MSTORE vb93, vb90
    0xb95: vb95(0x20) = CONST 
    0xb98: vb98 = ADD vb8d_0, vb95(0x20)
    0xb9b: vb9b(0xb84) = CONST 
    0xb9e: JUMP vb9b(0xb84)

    Begin block 0xb9f
    prev=[0xb84], succ=[0xbb3, 0xbcc]
    =================================
    0xba8: vba8 = ADD vb79, vb75
    0xbaa: vbaa(0x1f) = CONST 
    0xbac: vbac = AND vbaa(0x1f), vb79
    0xbae: vbae = ISZERO vbac
    0xbaf: vbaf(0xbcc) = CONST 
    0xbb2: JUMPI vbaf(0xbcc), vbae

    Begin block 0xbb3
    prev=[0xb9f], succ=[0xbcc]
    =================================
    0xbb5: vbb5 = SUB vba8, vbac
    0xbb7: vbb7 = MLOAD vbb5
    0xbb8: vbb8(0x1) = CONST 
    0xbbb: vbbb(0x20) = CONST 
    0xbbd: vbbd = SUB vbbb(0x20), vbac
    0xbbe: vbbe(0x100) = CONST 
    0xbc1: vbc1 = EXP vbbe(0x100), vbbd
    0xbc2: vbc2 = SUB vbc1, vbb8(0x1)
    0xbc3: vbc3 = NOT vbc2
    0xbc4: vbc4 = AND vbc3, vbb7
    0xbc6: MSTORE vbb5, vbc4
    0xbc7: vbc7(0x20) = CONST 
    0xbc9: vbc9 = ADD vbc7(0x20), vbb5
    0xc192: vc192(0xbcc) = CONST 
    0xc1b2: JUMP vc192(0xbcc)

    Begin block 0xbcc
    prev=[0xb9f, 0xbb3], succ=[0xbed, 0xbf1]
    =================================
    0xbcc_0x1: vbcc_1 = PHI vba8, vbc9
    0xbd8: vbd8(0x20) = CONST 
    0xbda: vbda(0x40) = CONST 
    0xbdc: vbdc = MLOAD vbda(0x40)
    0xbdf: vbdf = SUB vbcc_1, vbdc
    0xbe1: vbe1(0x0) = CONST 
    0xbe5: vbe5 = EXTCODESIZE va27
    0xbe6: vbe6 = ISZERO vbe5
    0xbe8: vbe8 = ISZERO vbe6
    0xbe9: vbe9(0xbf1) = CONST 
    0xbec: JUMPI vbe9(0xbf1), vbe8

    Begin block 0xbed
    prev=[0xbcc], succ=[]
    =================================
    0xbed: vbed(0x0) = CONST 
    0xbf0: REVERT vbed(0x0), vbed(0x0)

    Begin block 0xbf1
    prev=[0xbcc], succ=[0xbfc, 0xc05]
    =================================
    0xbf3: vbf3 = GAS 
    0xbf4: vbf4 = CALL vbf3, va27, vbe1(0x0), vbdc, vbdf, vbdc, vbd8(0x20)
    0xbf5: vbf5 = ISZERO vbf4
    0xbf7: vbf7 = ISZERO vbf5
    0xbf8: vbf8(0xc05) = CONST 
    0xbfb: JUMPI vbf8(0xc05), vbf7

    Begin block 0xbfc
    prev=[0xbf1], succ=[]
    =================================
    0xbfc: vbfc = RETURNDATASIZE 
    0xbfd: vbfd(0x0) = CONST 
    0xc00: RETURNDATACOPY vbfd(0x0), vbfd(0x0), vbfc
    0xc01: vc01 = RETURNDATASIZE 
    0xc02: vc02(0x0) = CONST 
    0xc04: REVERT vc02(0x0), vc01

    Begin block 0xc05
    prev=[0xbf1], succ=[0xc17, 0xc1b]
    =================================
    0xc0a: vc0a(0x40) = CONST 
    0xc0c: vc0c = MLOAD vc0a(0x40)
    0xc0d: vc0d = RETURNDATASIZE 
    0xc0e: vc0e(0x20) = CONST 
    0xc11: vc11 = LT vc0d, vc0e(0x20)
    0xc12: vc12 = ISZERO vc11
    0xc13: vc13(0xc1b) = CONST 
    0xc16: JUMPI vc13(0xc1b), vc12

    Begin block 0xc17
    prev=[0xc05], succ=[]
    =================================
    0xc17: vc17(0x0) = CONST 
    0xc1a: REVERT vc17(0x0), vc17(0x0)

    Begin block 0xc1b
    prev=[0xc05], succ=[0xc33, 0xc37]
    =================================
    0xc1d: vc1d = ADD vc0c, vc0d
    0xc21: vc21 = MLOAD vc0c
    0xc23: vc23(0x20) = CONST 
    0xc25: vc25 = ADD vc23(0x20), vc0c
    0xc2d: vc2d = ISZERO vc21
    0xc2e: vc2e = ISZERO vc2d
    0xc2f: vc2f(0xc37) = CONST 
    0xc32: JUMPI vc2f(0xc37), vc2e

    Begin block 0xc33
    prev=[0xc1b], succ=[]
    =================================
    0xc33: vc33(0x0) = CONST 
    0xc36: REVERT vc33(0x0), vc33(0x0)

    Begin block 0xc37
    prev=[0xc1b], succ=[0xd3d]
    =================================
    0xc38: vc38(0x1) = CONST 
    0xc3a: vc3a(0x0) = CONST 
    0xc3d: vc3d = SLOAD vc38(0x1)
    0xc3f: vc3f(0x100) = CONST 
    0xc42: vc42(0x1) = EXP vc3f(0x100), vc3a(0x0)
    0xc44: vc44 = DIV vc3d, vc42(0x1)
    0xc45: vc45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5a: vc5a = AND vc45(0xffffffffffffffffffffffffffffffffffffffff), vc44
    0xc5b: vc5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc70: vc70 = AND vc5b(0xffffffffffffffffffffffffffffffffffffffff), vc5a
    0xc71: vc71(0xd6a3e671) = CONST 
    0xc77: vc77 = CALLER 
    0xc7a: vc7a(0x1) = CONST 
    0xc7c: vc7c(0x40) = CONST 
    0xc7e: vc7e = MLOAD vc7c(0x40)
    0xc80: vc80(0xffffffff) = CONST 
    0xc85: vc85(0xd6a3e671) = AND vc80(0xffffffff), vc71(0xd6a3e671)
    0xc86: vc86(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xca4: vca4(0xd6a3e67100000000000000000000000000000000000000000000000000000000) = MUL vc86(0x100000000000000000000000000000000000000000000000000000000), vc85(0xd6a3e671)
    0xca6: MSTORE vc7e, vca4(0xd6a3e67100000000000000000000000000000000000000000000000000000000)
    0xca7: vca7(0x4) = CONST 
    0xca9: vca9 = ADD vca7(0x4), vc7e
    0xcac: vcac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc1: vcc1 = AND vcac(0xffffffffffffffffffffffffffffffffffffffff), v4d2
    0xcc2: vcc2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd7: vcd7 = AND vcc2(0xffffffffffffffffffffffffffffffffffffffff), vcc1
    0xcd9: MSTORE vca9, vcd7
    0xcda: vcda(0x20) = CONST 
    0xcdc: vcdc = ADD vcda(0x20), vca9
    0xcde: vcde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf3: vcf3 = AND vcde(0xffffffffffffffffffffffffffffffffffffffff), vc77
    0xcf4: vcf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd09: vd09 = AND vcf4(0xffffffffffffffffffffffffffffffffffffffff), vcf3
    0xd0b: MSTORE vcdc, vd09
    0xd0c: vd0c(0x20) = CONST 
    0xd0e: vd0e = ADD vd0c(0x20), vcdc
    0xd10: vd10(0x20) = CONST 
    0xd12: vd12 = ADD vd10(0x20), vd0e
    0xd14: vd14(0x20) = CONST 
    0xd16: vd16 = ADD vd14(0x20), vd12
    0xd18: vd18(0x0) = ISZERO vc7a(0x1)
    0xd19: vd19(0x1) = ISZERO vd18(0x0)
    0xd1a: vd1a(0x0) = ISZERO vd19(0x1)
    0xd1b: vd1b(0x1) = ISZERO vd1a(0x0)
    0xd1d: MSTORE vd16, vd1b(0x1)
    0xd1e: vd1e(0x20) = CONST 
    0xd20: vd20 = ADD vd1e(0x20), vd16
    0xd23: vd23 = SUB vd20, vca9
    0xd25: MSTORE vd0e, vd23
    0xd29: vd29 = MLOAD v4bdarg2
    0xd2b: MSTORE vd20, vd29
    0xd2c: vd2c(0x20) = CONST 
    0xd2e: vd2e = ADD vd2c(0x20), vd20
    0xd32: vd32 = MLOAD v4bdarg2
    0xd34: vd34(0x20) = CONST 
    0xd36: vd36 = ADD vd34(0x20), v4bdarg2
    0xd3b: vd3b(0x0) = CONST 
    0xcb92: vcb92(0xd3d) = CONST 
    0xcbb2: JUMP vcb92(0xd3d)

    Begin block 0xd3d
    prev=[0xc37, 0xd46], succ=[0xd46, 0xd58]
    =================================
    0xd3d_0x0: vd3d_0 = PHI vd3b(0x0), vd51
    0xd40: vd40 = LT vd3d_0, vd32
    0xd41: vd41 = ISZERO vd40
    0xd42: vd42(0xd58) = CONST 
    0xd45: JUMPI vd42(0xd58), vd41

    Begin block 0xd46
    prev=[0xd3d], succ=[0xd3d]
    =================================
    0xd46_0x0: vd46_0 = PHI vd3b(0x0), vd51
    0xd48: vd48 = ADD vd36, vd46_0
    0xd49: vd49 = MLOAD vd48
    0xd4c: vd4c = ADD vd2e, vd46_0
    0xd4d: MSTORE vd4c, vd49
    0xd4e: vd4e(0x20) = CONST 
    0xd51: vd51 = ADD vd46_0, vd4e(0x20)
    0xd54: vd54(0xd3d) = CONST 
    0xd57: JUMP vd54(0xd3d)

    Begin block 0xd58
    prev=[0xd3d], succ=[0xd6c, 0xd85]
    =================================
    0xd61: vd61 = ADD vd32, vd2e
    0xd63: vd63(0x1f) = CONST 
    0xd65: vd65 = AND vd63(0x1f), vd32
    0xd67: vd67 = ISZERO vd65
    0xd68: vd68(0xd85) = CONST 
    0xd6b: JUMPI vd68(0xd85), vd67

    Begin block 0xd6c
    prev=[0xd58], succ=[0xd85]
    =================================
    0xd6e: vd6e = SUB vd61, vd65
    0xd70: vd70 = MLOAD vd6e
    0xd71: vd71(0x1) = CONST 
    0xd74: vd74(0x20) = CONST 
    0xd76: vd76 = SUB vd74(0x20), vd65
    0xd77: vd77(0x100) = CONST 
    0xd7a: vd7a = EXP vd77(0x100), vd76
    0xd7b: vd7b = SUB vd7a, vd71(0x1)
    0xd7c: vd7c = NOT vd7b
    0xd7d: vd7d = AND vd7c, vd70
    0xd7f: MSTORE vd6e, vd7d
    0xd80: vd80(0x20) = CONST 
    0xd82: vd82 = ADD vd80(0x20), vd6e
    0xd592: vd592(0xd85) = CONST 
    0xd5b2: JUMP vd592(0xd85)

    Begin block 0xd85
    prev=[0xd58, 0xd6c], succ=[0xda3]
    =================================
    0xd85_0x1: vd85_1 = PHI vd61, vd82
    0xd89: vd89 = SUB vd85_1, vca9
    0xd8b: MSTORE vd12, vd89
    0xd8f: vd8f = MLOAD v4bdarg0
    0xd91: MSTORE vd85_1, vd8f
    0xd92: vd92(0x20) = CONST 
    0xd94: vd94 = ADD vd92(0x20), vd85_1
    0xd98: vd98 = MLOAD v4bdarg0
    0xd9a: vd9a(0x20) = CONST 
    0xd9c: vd9c = ADD vd9a(0x20), v4bdarg0
    0xda1: vda1(0x0) = CONST 
    0xdf92: vdf92(0xda3) = CONST 
    0xdfb2: JUMP vdf92(0xda3)

    Begin block 0xda3
    prev=[0xd85, 0xdac], succ=[0xdac, 0xdbe]
    =================================
    0xda3_0x0: vda3_0 = PHI vda1(0x0), vdb7
    0xda6: vda6 = LT vda3_0, vd98
    0xda7: vda7 = ISZERO vda6
    0xda8: vda8(0xdbe) = CONST 
    0xdab: JUMPI vda8(0xdbe), vda7

    Begin block 0xdac
    prev=[0xda3], succ=[0xda3]
    =================================
    0xdac_0x0: vdac_0 = PHI vda1(0x0), vdb7
    0xdae: vdae = ADD vd9c, vdac_0
    0xdaf: vdaf = MLOAD vdae
    0xdb2: vdb2 = ADD vd94, vdac_0
    0xdb3: MSTORE vdb2, vdaf
    0xdb4: vdb4(0x20) = CONST 
    0xdb7: vdb7 = ADD vdac_0, vdb4(0x20)
    0xdba: vdba(0xda3) = CONST 
    0xdbd: JUMP vdba(0xda3)

    Begin block 0xdbe
    prev=[0xda3], succ=[0xdd2, 0xdeb]
    =================================
    0xdc7: vdc7 = ADD vd98, vd94
    0xdc9: vdc9(0x1f) = CONST 
    0xdcb: vdcb = AND vdc9(0x1f), vd98
    0xdcd: vdcd = ISZERO vdcb
    0xdce: vdce(0xdeb) = CONST 
    0xdd1: JUMPI vdce(0xdeb), vdcd

    Begin block 0xdd2
    prev=[0xdbe], succ=[0xdeb]
    =================================
    0xdd4: vdd4 = SUB vdc7, vdcb
    0xdd6: vdd6 = MLOAD vdd4
    0xdd7: vdd7(0x1) = CONST 
    0xdda: vdda(0x20) = CONST 
    0xddc: vddc = SUB vdda(0x20), vdcb
    0xddd: vddd(0x100) = CONST 
    0xde0: vde0 = EXP vddd(0x100), vddc
    0xde1: vde1 = SUB vde0, vdd7(0x1)
    0xde2: vde2 = NOT vde1
    0xde3: vde3 = AND vde2, vdd6
    0xde5: MSTORE vdd4, vde3
    0xde6: vde6(0x20) = CONST 
    0xde8: vde8 = ADD vde6(0x20), vdd4
    0xe992: ve992(0xdeb) = CONST 
    0xe9b2: JUMP ve992(0xdeb)

    Begin block 0xdeb
    prev=[0xdbe, 0xdd2], succ=[0xe0b, 0xe0f]
    =================================
    0xdeb_0x1: vdeb_1 = PHI vdc7, vde8
    0xdf6: vdf6(0x20) = CONST 
    0xdf8: vdf8(0x40) = CONST 
    0xdfa: vdfa = MLOAD vdf8(0x40)
    0xdfd: vdfd = SUB vdeb_1, vdfa
    0xdff: vdff(0x0) = CONST 
    0xe03: ve03 = EXTCODESIZE vc70
    0xe04: ve04 = ISZERO ve03
    0xe06: ve06 = ISZERO ve04
    0xe07: ve07(0xe0f) = CONST 
    0xe0a: JUMPI ve07(0xe0f), ve06

    Begin block 0xe0b
    prev=[0xdeb], succ=[]
    =================================
    0xe0b: ve0b(0x0) = CONST 
    0xe0e: REVERT ve0b(0x0), ve0b(0x0)

    Begin block 0xe0f
    prev=[0xdeb], succ=[0xe1a, 0xe23]
    =================================
    0xe11: ve11 = GAS 
    0xe12: ve12 = CALL ve11, vc70, vdff(0x0), vdfa, vdfd, vdfa, vdf6(0x20)
    0xe13: ve13 = ISZERO ve12
    0xe15: ve15 = ISZERO ve13
    0xe16: ve16(0xe23) = CONST 
    0xe19: JUMPI ve16(0xe23), ve15

    Begin block 0xe1a
    prev=[0xe0f], succ=[]
    =================================
    0xe1a: ve1a = RETURNDATASIZE 
    0xe1b: ve1b(0x0) = CONST 
    0xe1e: RETURNDATACOPY ve1b(0x0), ve1b(0x0), ve1a
    0xe1f: ve1f = RETURNDATASIZE 
    0xe20: ve20(0x0) = CONST 
    0xe22: REVERT ve20(0x0), ve1f

    Begin block 0xe23
    prev=[0xe0f], succ=[0xe35, 0xe39]
    =================================
    0xe28: ve28(0x40) = CONST 
    0xe2a: ve2a = MLOAD ve28(0x40)
    0xe2b: ve2b = RETURNDATASIZE 
    0xe2c: ve2c(0x20) = CONST 
    0xe2f: ve2f = LT ve2b, ve2c(0x20)
    0xe30: ve30 = ISZERO ve2f
    0xe31: ve31(0xe39) = CONST 
    0xe34: JUMPI ve31(0xe39), ve30

    Begin block 0xe35
    prev=[0xe23], succ=[]
    =================================
    0xe35: ve35(0x0) = CONST 
    0xe38: REVERT ve35(0x0), ve35(0x0)

    Begin block 0xe39
    prev=[0xe23], succ=[0xe51, 0xe55]
    =================================
    0xe3b: ve3b = ADD ve2a, ve2b
    0xe3f: ve3f = MLOAD ve2a
    0xe41: ve41(0x20) = CONST 
    0xe43: ve43 = ADD ve41(0x20), ve2a
    0xe4b: ve4b = ISZERO ve3f
    0xe4c: ve4c = ISZERO ve4b
    0xe4d: ve4d(0xe55) = CONST 
    0xe50: JUMPI ve4d(0xe55), ve4c

    Begin block 0xe51
    prev=[0xe39], succ=[]
    =================================
    0xe51: ve51(0x0) = CONST 
    0xe54: REVERT ve51(0x0), ve51(0x0)

    Begin block 0xe55
    prev=[0xe39], succ=[0x3dbab]
    =================================
    0xf392: vf392(0x3dbab) = CONST 
    0xf3b2: JUMP vf392(0x3dbab)

    Begin block 0x3dbab
    prev=[0xe55], succ=[]
    =================================
    0x3dbb2: RETURNPRIVATE v4bdarg4

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

}

function setOwner(address)() public {
    Begin block 0x88
    prev=[], succ=[0x90, 0x94]
    =================================
    0x89: v89 = CALLVALUE 
    0x8b: v8b = ISZERO v89
    0x8c: v8c(0x94) = CONST 
    0x8f: JUMPI v8c(0x94), v8b

    Begin block 0x90
    prev=[0x88], succ=[]
    =================================
    0x90: v90(0x0) = CONST 
    0x93: REVERT v90(0x0), v90(0x0)

    Begin block 0x94
    prev=[0x88], succ=[0x30f]
    =================================
    0x96: v96(0xc9) = CONST 
    0x99: v99(0x4) = CONST 
    0x9c: v9c = CALLDATASIZE 
    0x9d: v9d = SUB v9c, v99(0x4)
    0x9f: v9f = ADD v99(0x4), v9d
    0xa3: va3 = CALLDATALOAD v99(0x4)
    0xa4: va4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9: vb9 = AND va4(0xffffffffffffffffffffffffffffffffffffffff), va3
    0xbb: vbb(0x20) = CONST 
    0xbd: vbd(0x24) = ADD vbb(0x20), v99(0x4)
    0xc5: vc5(0x30f) = CONST 
    0xc8: JUMP vc5(0x30f)

    Begin block 0x30f
    prev=[0x94], succ=[0x366, 0x36a]
    =================================
    0x310: v310(0x0) = CONST 
    0x314: v314 = SLOAD v310(0x0)
    0x316: v316(0x100) = CONST 
    0x319: v319(0x1) = EXP v316(0x100), v310(0x0)
    0x31b: v31b = DIV v314, v319(0x1)
    0x31c: v31c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x331: v331 = AND v31c(0xffffffffffffffffffffffffffffffffffffffff), v31b
    0x332: v332(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x347: v347 = AND v332(0xffffffffffffffffffffffffffffffffffffffff), v331
    0x348: v348 = CALLER 
    0x349: v349(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35e: v35e = AND v349(0xffffffffffffffffffffffffffffffffffffffff), v348
    0x35f: v35f = EQ v35e, v347
    0x360: v360 = ISZERO v35f
    0x361: v361 = ISZERO v360
    0x362: v362(0x36a) = CONST 
    0x365: JUMPI v362(0x36a), v361

    Begin block 0x366
    prev=[0x30f], succ=[]
    =================================
    0x366: v366(0x0) = CONST 
    0x369: REVERT v366(0x0), v366(0x0)

    Begin block 0x36a
    prev=[0x30f], succ=[0xc9]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36f: v36f(0x100) = CONST 
    0x372: v372(0x1) = EXP v36f(0x100), v36c(0x0)
    0x374: v374 = SLOAD v36c(0x0)
    0x376: v376(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38b: v38b(0xffffffffffffffffffffffffffffffffffffffff) = MUL v376(0xffffffffffffffffffffffffffffffffffffffff), v372(0x1)
    0x38c: v38c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v38b(0xffffffffffffffffffffffffffffffffffffffff)
    0x38d: v38d = AND v38c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v374
    0x390: v390(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a5: v3a5 = AND v390(0xffffffffffffffffffffffffffffffffffffffff), vb9
    0x3a6: v3a6 = MUL v3a5, v372(0x1)
    0x3a7: v3a7 = OR v3a6, v38d
    0x3a9: SSTORE v36c(0x0), v3a7
    0x3ac: JUMP v96(0xc9)

    Begin block 0xc9
    prev=[0x36a], succ=[]
    =================================
    0xca: STOP 

}

function setNameSys(address)() public {
    Begin block 0xcb
    prev=[], succ=[0xd3, 0xd7]
    =================================
    0xcc: vcc = CALLVALUE 
    0xce: vce = ISZERO vcc
    0xcf: vcf(0xd7) = CONST 
    0xd2: JUMPI vcf(0xd7), vce

    Begin block 0xd3
    prev=[0xcb], succ=[]
    =================================
    0xd3: vd3(0x0) = CONST 
    0xd6: REVERT vd3(0x0), vd3(0x0)

    Begin block 0xd7
    prev=[0xcb], succ=[0x3ad]
    =================================
    0xd9: vd9(0x10c) = CONST 
    0xdc: vdc(0x4) = CONST 
    0xdf: vdf = CALLDATASIZE 
    0xe0: ve0 = SUB vdf, vdc(0x4)
    0xe2: ve2 = ADD vdc(0x4), ve0
    0xe6: ve6 = CALLDATALOAD vdc(0x4)
    0xe7: ve7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc: vfc = AND ve7(0xffffffffffffffffffffffffffffffffffffffff), ve6
    0xfe: vfe(0x20) = CONST 
    0x100: v100(0x24) = ADD vfe(0x20), vdc(0x4)
    0x108: v108(0x3ad) = CONST 
    0x10b: JUMP v108(0x3ad)

    Begin block 0x3ad
    prev=[0xd7], succ=[0x404, 0x408]
    =================================
    0x3ae: v3ae(0x0) = CONST 
    0x3b2: v3b2 = SLOAD v3ae(0x0)
    0x3b4: v3b4(0x100) = CONST 
    0x3b7: v3b7(0x1) = EXP v3b4(0x100), v3ae(0x0)
    0x3b9: v3b9 = DIV v3b2, v3b7(0x1)
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3cf: v3cf = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3b9
    0x3d0: v3d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e5: v3e5 = AND v3d0(0xffffffffffffffffffffffffffffffffffffffff), v3cf
    0x3e6: v3e6 = CALLER 
    0x3e7: v3e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fc: v3fc = AND v3e7(0xffffffffffffffffffffffffffffffffffffffff), v3e6
    0x3fd: v3fd = EQ v3fc, v3e5
    0x3fe: v3fe = ISZERO v3fd
    0x3ff: v3ff = ISZERO v3fe
    0x400: v400(0x408) = CONST 
    0x403: JUMPI v400(0x408), v3ff

    Begin block 0x404
    prev=[0x3ad], succ=[]
    =================================
    0x404: v404(0x0) = CONST 
    0x407: REVERT v404(0x0), v404(0x0)

    Begin block 0x408
    prev=[0x3ad], succ=[0x10c]
    =================================
    0x40a: v40a(0x1) = CONST 
    0x40c: v40c(0x0) = CONST 
    0x40e: v40e(0x100) = CONST 
    0x411: v411(0x1) = EXP v40e(0x100), v40c(0x0)
    0x413: v413 = SLOAD v40a(0x1)
    0x415: v415(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42a: v42a(0xffffffffffffffffffffffffffffffffffffffff) = MUL v415(0xffffffffffffffffffffffffffffffffffffffff), v411(0x1)
    0x42b: v42b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v42a(0xffffffffffffffffffffffffffffffffffffffff)
    0x42c: v42c = AND v42b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v413
    0x42f: v42f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x444: v444 = AND v42f(0xffffffffffffffffffffffffffffffffffffffff), vfc
    0x445: v445 = MUL v444, v411(0x1)
    0x446: v446 = OR v445, v42c
    0x448: SSTORE v40a(0x1), v446
    0x44b: JUMP vd9(0x10c)

    Begin block 0x10c
    prev=[0x408], succ=[]
    =================================
    0x10d: STOP 

}

