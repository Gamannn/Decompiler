// ---- Gigahorse recovered facts ----
// Contract: b04_contract_143
// Public functions (5):
//   bet(uint256,uint256)  [0x6ffcc719]
//   checkContractBalance()  [0x50312c9e]
//   collect(uint256)  [0xce3f865f]
//   fallback()  [0x00000000]
//   kill()  [0x41c0e1b5]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// Access-guarded functions (1):
//   kill() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2b87e]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2867e: v2867e(0x2b87e) = CONST 
    0x2869e: JUMPI v2867e(0x2b87e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2c27e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x41c0e1b5) = CONST 
    0x3b: v3b = EQ v34, v35(0x41c0e1b5)
    0x2907e: v2907e(0x2c27e) = CONST 
    0x2909e: JUMPI v2907e(0x2c27e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2cc7e]
    =================================
    0x41: v41(0x50312c9e) = CONST 
    0x46: v46 = EQ v41(0x50312c9e), v34
    0x29a7e: v29a7e(0x2cc7e) = CONST 
    0x29a9e: JUMPI v29a7e(0x2cc7e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2d67e]
    =================================
    0x4c: v4c(0x6ffcc719) = CONST 
    0x51: v51 = EQ v4c(0x6ffcc719), v34
    0x2a47e: v2a47e(0x2d67e) = CONST 
    0x2a49e: JUMPI v2a47e(0x2d67e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x2e07e, 0x2b87e]
    =================================
    0x57: v57(0xce3f865f) = CONST 
    0x5c: v5c = EQ v57(0xce3f865f), v34
    0x2ae7e: v2ae7e(0x2e07e) = CONST 
    0x2ae9e: JUMPI v2ae7e(0x2e07e), v5c

    Begin block 0x2e07e
    prev=[0x56], succ=[]
    =================================
    0x2e09e: v2e09e(0xbf) = CONST 
    0x2e0be: CALLPRIVATE v2e09e(0xbf)

    Begin block 0x2b87e
    prev=[0x0, 0x56], succ=[]
    =================================
    0x2b89e: v2b89e(0x61) = CONST 
    0x2b8be: CALLPRIVATE v2b89e(0x61)

    Begin block 0x2d67e
    prev=[0x4b], succ=[]
    =================================
    0x2d69e: v2d69e(0xb1) = CONST 
    0x2d6be: CALLPRIVATE v2d69e(0xb1)

    Begin block 0x2cc7e
    prev=[0x40], succ=[]
    =================================
    0x2cc9e: v2cc9e(0x8a) = CONST 
    0x2ccbe: CALLPRIVATE v2cc9e(0x8a)

    Begin block 0x2c27e
    prev=[0xd], succ=[]
    =================================
    0x2c29e: v2c29e(0x73) = CONST 
    0x2c2be: CALLPRIVATE v2c29e(0x73)

}

function 0x11b(v11barg0, v11barg1, v11barg2) private {
    Begin block 0x11b
    prev=[], succ=[0x129, 0x12d]
    =================================
    0x11c: v11c(0x0) = CONST 
    0x122: v122 = ORIGIN 
    0x123: v123 = CALLER 
    0x124: v124 = EQ v123, v122
    0x125: v125(0x12d) = CONST 
    0x128: JUMPI v125(0x12d), v124

    Begin block 0x129
    prev=[0x11b], succ=[]
    =================================
    0x129: v129(0x0) = CONST 
    0x12c: REVERT v129(0x0), v129(0x0)

    Begin block 0x12d
    prev=[0x11b], succ=[0x138, 0x13e]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: v131 = GT v11barg1, v12e(0x0)
    0x133: v133 = ISZERO v131
    0x134: v134(0x13e) = CONST 
    0x137: JUMPI v134(0x13e), v133

    Begin block 0x138
    prev=[0x12d], succ=[0x13e]
    =================================
    0x139: v139(0x6) = CONST 
    0x13c: v13c = GT v11barg1, v139(0x6)
    0x13d: v13d = ISZERO v13c
    0xb1e: vb1e(0x13e) = CONST 
    0xb3e: JUMP vb1e(0x13e)

    Begin block 0x13e
    prev=[0x12d, 0x138], succ=[0x145, 0x149]
    =================================
    0x13e_0x0: v13e_0 = PHI v131, v13d
    0x13f: v13f = ISZERO v13e_0
    0x140: v140 = ISZERO v13f
    0x141: v141(0x149) = CONST 
    0x144: JUMPI v141(0x149), v140

    Begin block 0x145
    prev=[0x13e], succ=[]
    =================================
    0x145: v145(0x0) = CONST 
    0x148: REVERT v145(0x0), v145(0x0)

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x15a]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14d: v14d = GT v11barg0, v14a(0x0)
    0x14f: v14f = ISZERO v14d
    0x150: v150(0x15a) = CONST 
    0x153: JUMPI v150(0x15a), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15a]
    =================================
    0x155: v155(0x6) = CONST 
    0x158: v158 = GT v11barg0, v155(0x6)
    0x159: v159 = ISZERO v158
    0x151e: v151e(0x15a) = CONST 
    0x153e: JUMP v151e(0x15a)

    Begin block 0x15a
    prev=[0x149, 0x154], succ=[0x161, 0x165]
    =================================
    0x15a_0x0: v15a_0 = PHI v14d, v159
    0x15b: v15b = ISZERO v15a_0
    0x15c: v15c = ISZERO v15b
    0x15d: v15d(0x165) = CONST 
    0x160: JUMPI v15d(0x165), v15c

    Begin block 0x161
    prev=[0x15a], succ=[]
    =================================
    0x161: v161(0x0) = CONST 
    0x164: REVERT v161(0x0), v161(0x0)

    Begin block 0x165
    prev=[0x15a], succ=[0x170, 0x174]
    =================================
    0x166: v166(0x2) = CONST 
    0x168: v168 = SLOAD v166(0x2)
    0x169: v169 = CALLVALUE 
    0x16a: v16a = LT v169, v168
    0x16b: v16b = ISZERO v16a
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x165], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x165], succ=[0x17e]
    =================================
    0x175: v175(0x6) = CONST 
    0x177: v177(0x17e) = CONST 
    0x17a: v17a(0x42b) = CONST 
    0x17d: v17d_0 = CALLPRIVATE v17a(0x42b), v177(0x17e)

    Begin block 0x17e
    prev=[0x174], succ=[0x186, 0x187]
    =================================
    0x180: v180 = ISZERO v175(0x6)
    0x181: v181 = ISZERO v180
    0x182: v182(0x187) = CONST 
    0x185: JUMPI v182(0x187), v181

    Begin block 0x186
    prev=[0x17e], succ=[]
    =================================
    0x186: THROW 

    Begin block 0x187
    prev=[0x17e], succ=[0x197]
    =================================
    0x188: v188 = MOD v17d_0, v175(0x6)
    0x189: v189(0x1) = CONST 
    0x18b: v18b = ADD v189(0x1), v188
    0x18e: v18e(0x6) = CONST 
    0x190: v190(0x197) = CONST 
    0x193: v193(0x4c8) = CONST 
    0x196: v196_0 = CALLPRIVATE v193(0x4c8), v190(0x197)

    Begin block 0x197
    prev=[0x187], succ=[0x19f, 0x1a0]
    =================================
    0x199: v199 = ISZERO v18e(0x6)
    0x19a: v19a = ISZERO v199
    0x19b: v19b(0x1a0) = CONST 
    0x19e: JUMPI v19b(0x1a0), v19a

    Begin block 0x19f
    prev=[0x197], succ=[]
    =================================
    0x19f: THROW 

    Begin block 0x1a0
    prev=[0x197], succ=[0x1b9, 0x363]
    =================================
    0x1a1: v1a1 = MOD v196_0, v18e(0x6)
    0x1a2: v1a2(0x1) = CONST 
    0x1a4: v1a4 = ADD v1a2(0x1), v1a1
    0x1a9: v1a9 = ADD v18b, v1a4
    0x1ae: v1ae = ADD v11barg1, v11barg0
    0x1b3: v1b3 = EQ v1ae, v1a9
    0x1b4: v1b4 = ISZERO v1b3
    0x1b5: v1b5(0x363) = CONST 
    0x1b8: JUMPI v1b5(0x363), v1b4

    Begin block 0x1b9
    prev=[0x1a0], succ=[0x1c3, 0x27b]
    =================================
    0x1ba: v1ba = CALLVALUE 
    0x1bd: v1bd = EQ v11barg0, v11barg1
    0x1be: v1be = ISZERO v1bd
    0x1bf: v1bf(0x27b) = CONST 
    0x1c2: JUMPI v1bf(0x27b), v1be

    Begin block 0x1c3
    prev=[0x1b9], succ=[0x1cb, 0x232]
    =================================
    0x1c5: v1c5 = EQ v18b, v1a4
    0x1c6: v1c6 = ISZERO v1c5
    0x1c7: v1c7(0x232) = CONST 
    0x1ca: JUMPI v1c7(0x232), v1c6

    Begin block 0x1cb
    prev=[0x1c3], succ=[0x1d9, 0x1de]
    =================================
    0x1cc: v1cc(0x1e) = CONST 
    0x1ce: v1ce = CALLVALUE 
    0x1cf: v1cf = MUL v1ce, v1cc(0x1e)
    0x1d0: v1d0(0x1) = CONST 
    0x1d3: v1d3 = EQ v18b, v1d0(0x1)
    0x1d5: v1d5(0x1de) = CONST 
    0x1d8: JUMPI v1d5(0x1de), v1d3

    Begin block 0x1d9
    prev=[0x1cb], succ=[0x1de]
    =================================
    0x1db: v1db(0x6) = CONST 
    0x1dd: v1dd = EQ v1db(0x6), v1a4
    0x1f1e: v1f1e(0x1de) = CONST 
    0x1f3e: JUMP v1f1e(0x1de)

    Begin block 0x1de
    prev=[0x1cb, 0x1d9], succ=[0x1e4, 0x1e9]
    =================================
    0x1de_0x0: v1de_0 = PHI v1d3, v1dd
    0x1df: v1df = ISZERO v1de_0
    0x1e0: v1e0(0x1e9) = CONST 
    0x1e3: JUMPI v1e0(0x1e9), v1df

    Begin block 0x1e4
    prev=[0x1de], succ=[0x1e9]
    =================================
    0x1e5: v1e5(0x21) = CONST 
    0x1e7: v1e7 = CALLVALUE 
    0x1e8: v1e8 = MUL v1e7, v1e5(0x21)
    0x291e: v291e(0x1e9) = CONST 
    0x293e: JUMP v291e(0x1e9)

    Begin block 0x1e9
    prev=[0x1de, 0x1e4], succ=[0x276]
    =================================
    0x1e9_0x0: v1e9_0 = PHI v1cf, v1e8
    0x1ea: v1ea(0x40) = CONST 
    0x1ed: v1ed = MLOAD v1ea(0x40)
    0x1ee: v1ee(0x1) = CONST 
    0x1f1: MSTORE v1ed, v1ee(0x1)
    0x1f2: v1f2(0x20) = CONST 
    0x1f5: v1f5 = ADD v1ed, v1f2(0x20)
    0x1f8: MSTORE v1f5, v11barg1
    0x1fb: v1fb = ADD v1ea(0x40), v1ed
    0x1fe: MSTORE v1fb, v11barg0
    0x1ff: v1ff(0x60) = CONST 
    0x202: v202 = ADD v1ed, v1ff(0x60)
    0x205: MSTORE v202, v18b
    0x206: v206(0x80) = CONST 
    0x209: v209 = ADD v1ed, v206(0x80)
    0x20c: MSTORE v209, v1a4
    0x20d: v20d(0xa0) = CONST 
    0x210: v210 = ADD v1ed, v20d(0xa0)
    0x213: MSTORE v210, v1e9_0
    0x215: v215 = MLOAD v1ea(0x40)
    0x216: v216(0x0) = CONST 
    0x219: v219 = MLOAD v216(0x0)
    0x21a: v21a(0x20) = CONST 
    0x21c: v21c(0x535) = CONST 
    0x224: MSTORE v216(0x0), v219
    0x228: v228 = SUB v1ed, v215
    0x229: v229(0xc0) = CONST 
    0x22b: v22b = ADD v229(0xc0), v228
    0x22d: LOG1 v215, v22b, v2f49e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463)
    0x22e: v22e(0x276) = CONST 
    0x231: JUMP v22e(0x276)
    0x2f49e: v2f49e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463) = CONST 

    Begin block 0x276
    prev=[0x1e9, 0x232], succ=[0x337]
    =================================
    0x277: v277(0x337) = CONST 
    0x27a: JUMP v277(0x337)

    Begin block 0x337
    prev=[0x276, 0x2f2], succ=[0x35a, 0x35e]
    =================================
    0x337_0x0: v337_0 = PHI v1ba, v1cf, v1e8, v289, v2a3, v2bd, v2d7, v2f1
    0x338: v338(0x40) = CONST 
    0x33a: v33a = MLOAD v338(0x40)
    0x33b: v33b = CALLER 
    0x33e: v33e = ISZERO v337_0
    0x33f: v33f(0x8fc) = CONST 
    0x342: v342 = MUL v33f(0x8fc), v33e
    0x346: v346(0x0) = CONST 
    0x34e: v34e = CALL v342, v33b, v337_0, v33a, v346(0x0), v33a, v346(0x0)
    0x354: v354 = ISZERO v34e
    0x355: v355 = ISZERO v354
    0x356: v356(0x35e) = CONST 
    0x359: JUMPI v356(0x35e), v355

    Begin block 0x35a
    prev=[0x337], succ=[]
    =================================
    0x35a: v35a(0x0) = CONST 
    0x35d: REVERT v35a(0x0), v35a(0x0)

    Begin block 0x35e
    prev=[0x337], succ=[0x142ff]
    =================================
    0x35f: v35f(0x142ff) = CONST 
    0x362: JUMP v35f(0x142ff)

    Begin block 0x142ff
    prev=[0x35e], succ=[]
    =================================
    0x14307: RETURNPRIVATE v11barg2

    Begin block 0x232
    prev=[0x1c3], succ=[0x276]
    =================================
    0x233: v233(0x40) = CONST 
    0x236: v236 = MLOAD v233(0x40)
    0x237: v237(0x0) = CONST 
    0x23b: MSTORE v236, v237(0x0)
    0x23c: v23c(0x20) = CONST 
    0x23f: v23f = ADD v236, v23c(0x20)
    0x242: MSTORE v23f, v11barg1
    0x245: v245 = ADD v233(0x40), v236
    0x248: MSTORE v245, v11barg0
    0x249: v249(0x60) = CONST 
    0x24c: v24c = ADD v236, v249(0x60)
    0x24f: MSTORE v24c, v18b
    0x250: v250(0x80) = CONST 
    0x253: v253 = ADD v236, v250(0x80)
    0x256: MSTORE v253, v1a4
    0x257: v257(0xa0) = CONST 
    0x25a: v25a = ADD v236, v257(0xa0)
    0x25b: MSTORE v25a, v237(0x0)
    0x25d: v25d = MLOAD v233(0x40)
    0x25e: v25e(0x0) = CONST 
    0x261: v261 = MLOAD v25e(0x0)
    0x262: v262(0x20) = CONST 
    0x264: v264(0x535) = CONST 
    0x26c: MSTORE v25e(0x0), v261
    0x270: v270 = SUB v236, v25d
    0x271: v271(0xc0) = CONST 
    0x273: v273 = ADD v271(0xc0), v270
    0x275: LOG1 v25d, v273, v3089e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463)
    0x331e: v331e(0x276) = CONST 
    0x333e: JUMP v331e(0x276)
    0x3089e: v3089e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463) = CONST 

    Begin block 0x27b
    prev=[0x1b9], succ=[0x285, 0x28a]
    =================================
    0x27d: v27d(0x7) = CONST 
    0x27f: v27f = EQ v27d(0x7), v1a9
    0x280: v280 = ISZERO v27f
    0x281: v281(0x28a) = CONST 
    0x284: JUMPI v281(0x28a), v280

    Begin block 0x285
    prev=[0x27b], succ=[0x28a]
    =================================
    0x286: v286(0x5) = CONST 
    0x288: v288 = CALLVALUE 
    0x289: v289 = MUL v288, v286(0x5)
    0x3d1e: v3d1e(0x28a) = CONST 
    0x3d3e: JUMP v3d1e(0x28a)

    Begin block 0x28a
    prev=[0x27b, 0x285], succ=[0x294, 0x299]
    =================================
    0x28c: v28c(0x6) = CONST 
    0x28e: v28e = EQ v28c(0x6), v1a9
    0x290: v290(0x299) = CONST 
    0x293: JUMPI v290(0x299), v28e

    Begin block 0x294
    prev=[0x28a], succ=[0x299]
    =================================
    0x296: v296(0x8) = CONST 
    0x298: v298 = EQ v296(0x8), v1a9
    0x471e: v471e(0x299) = CONST 
    0x473e: JUMP v471e(0x299)

    Begin block 0x299
    prev=[0x28a, 0x294], succ=[0x29f, 0x2a4]
    =================================
    0x299_0x0: v299_0 = PHI v28e, v298
    0x29a: v29a = ISZERO v299_0
    0x29b: v29b(0x2a4) = CONST 
    0x29e: JUMPI v29b(0x2a4), v29a

    Begin block 0x29f
    prev=[0x299], succ=[0x2a4]
    =================================
    0x2a0: v2a0(0x6) = CONST 
    0x2a2: v2a2 = CALLVALUE 
    0x2a3: v2a3 = MUL v2a2, v2a0(0x6)
    0x511e: v511e(0x2a4) = CONST 
    0x513e: JUMP v511e(0x2a4)

    Begin block 0x2a4
    prev=[0x299, 0x29f], succ=[0x2ae, 0x2b3]
    =================================
    0x2a6: v2a6(0x5) = CONST 
    0x2a8: v2a8 = EQ v2a6(0x5), v1a9
    0x2aa: v2aa(0x2b3) = CONST 
    0x2ad: JUMPI v2aa(0x2b3), v2a8

    Begin block 0x2ae
    prev=[0x2a4], succ=[0x2b3]
    =================================
    0x2b0: v2b0(0x9) = CONST 
    0x2b2: v2b2 = EQ v2b0(0x9), v1a9
    0x5b1e: v5b1e(0x2b3) = CONST 
    0x5b3e: JUMP v5b1e(0x2b3)

    Begin block 0x2b3
    prev=[0x2a4, 0x2ae], succ=[0x2b9, 0x2be]
    =================================
    0x2b3_0x0: v2b3_0 = PHI v2a8, v2b2
    0x2b4: v2b4 = ISZERO v2b3_0
    0x2b5: v2b5(0x2be) = CONST 
    0x2b8: JUMPI v2b5(0x2be), v2b4

    Begin block 0x2b9
    prev=[0x2b3], succ=[0x2be]
    =================================
    0x2ba: v2ba(0x8) = CONST 
    0x2bc: v2bc = CALLVALUE 
    0x2bd: v2bd = MUL v2bc, v2ba(0x8)
    0x651e: v651e(0x2be) = CONST 
    0x653e: JUMP v651e(0x2be)

    Begin block 0x2be
    prev=[0x2b3, 0x2b9], succ=[0x2c8, 0x2cd]
    =================================
    0x2c0: v2c0(0x4) = CONST 
    0x2c2: v2c2 = EQ v2c0(0x4), v1a9
    0x2c4: v2c4(0x2cd) = CONST 
    0x2c7: JUMPI v2c4(0x2cd), v2c2

    Begin block 0x2c8
    prev=[0x2be], succ=[0x2cd]
    =================================
    0x2ca: v2ca(0xa) = CONST 
    0x2cc: v2cc = EQ v2ca(0xa), v1a9
    0x6f1e: v6f1e(0x2cd) = CONST 
    0x6f3e: JUMP v6f1e(0x2cd)

    Begin block 0x2cd
    prev=[0x2be, 0x2c8], succ=[0x2d3, 0x2d8]
    =================================
    0x2cd_0x0: v2cd_0 = PHI v2c2, v2cc
    0x2ce: v2ce = ISZERO v2cd_0
    0x2cf: v2cf(0x2d8) = CONST 
    0x2d2: JUMPI v2cf(0x2d8), v2ce

    Begin block 0x2d3
    prev=[0x2cd], succ=[0x2d8]
    =================================
    0x2d4: v2d4(0xa) = CONST 
    0x2d6: v2d6 = CALLVALUE 
    0x2d7: v2d7 = MUL v2d6, v2d4(0xa)
    0x791e: v791e(0x2d8) = CONST 
    0x793e: JUMP v791e(0x2d8)

    Begin block 0x2d8
    prev=[0x2cd, 0x2d3], succ=[0x2e2, 0x2e7]
    =================================
    0x2da: v2da(0x3) = CONST 
    0x2dc: v2dc = EQ v2da(0x3), v1a9
    0x2de: v2de(0x2e7) = CONST 
    0x2e1: JUMPI v2de(0x2e7), v2dc

    Begin block 0x2e2
    prev=[0x2d8], succ=[0x2e7]
    =================================
    0x2e4: v2e4(0xb) = CONST 
    0x2e6: v2e6 = EQ v2e4(0xb), v1a9
    0x831e: v831e(0x2e7) = CONST 
    0x833e: JUMP v831e(0x2e7)

    Begin block 0x2e7
    prev=[0x2d8, 0x2e2], succ=[0x2ed, 0x2f2]
    =================================
    0x2e7_0x0: v2e7_0 = PHI v2dc, v2e6
    0x2e8: v2e8 = ISZERO v2e7_0
    0x2e9: v2e9(0x2f2) = CONST 
    0x2ec: JUMPI v2e9(0x2f2), v2e8

    Begin block 0x2ed
    prev=[0x2e7], succ=[0x2f2]
    =================================
    0x2ee: v2ee(0x10) = CONST 
    0x2f0: v2f0 = CALLVALUE 
    0x2f1: v2f1 = MUL v2f0, v2ee(0x10)
    0x8d1e: v8d1e(0x2f2) = CONST 
    0x8d3e: JUMP v8d1e(0x2f2)

    Begin block 0x2f2
    prev=[0x2e7, 0x2ed], succ=[0x337]
    =================================
    0x2f2_0x0: v2f2_0 = PHI v1ba, v289, v2a3, v2bd, v2d7, v2f1
    0x2f3: v2f3(0x40) = CONST 
    0x2f6: v2f6 = MLOAD v2f3(0x40)
    0x2f7: v2f7(0x1) = CONST 
    0x2fa: MSTORE v2f6, v2f7(0x1)
    0x2fb: v2fb(0x20) = CONST 
    0x2fe: v2fe = ADD v2f6, v2fb(0x20)
    0x301: MSTORE v2fe, v11barg1
    0x304: v304 = ADD v2f3(0x40), v2f6
    0x307: MSTORE v304, v11barg0
    0x308: v308(0x60) = CONST 
    0x30b: v30b = ADD v2f6, v308(0x60)
    0x30e: MSTORE v30b, v18b
    0x30f: v30f(0x80) = CONST 
    0x312: v312 = ADD v2f6, v30f(0x80)
    0x315: MSTORE v312, v1a4
    0x316: v316(0xa0) = CONST 
    0x319: v319 = ADD v2f6, v316(0xa0)
    0x31c: MSTORE v319, v2f2_0
    0x31e: v31e = MLOAD v2f3(0x40)
    0x31f: v31f(0x0) = CONST 
    0x322: v322 = MLOAD v31f(0x0)
    0x323: v323(0x20) = CONST 
    0x325: v325(0x535) = CONST 
    0x32d: MSTORE v31f(0x0), v322
    0x331: v331 = SUB v2f6, v31e
    0x332: v332(0xc0) = CONST 
    0x334: v334 = ADD v332(0xc0), v331
    0x336: LOG1 v31e, v334, v31c9e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463)
    0x971e: v971e(0x337) = CONST 
    0x973e: JUMP v971e(0x337)
    0x31c9e: v31c9e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463) = CONST 

    Begin block 0x363
    prev=[0x1a0], succ=[0x14327]
    =================================
    0x364: v364(0x40) = CONST 
    0x367: v367 = MLOAD v364(0x40)
    0x368: v368(0x0) = CONST 
    0x36c: MSTORE v367, v368(0x0)
    0x36d: v36d(0x20) = CONST 
    0x370: v370 = ADD v367, v36d(0x20)
    0x373: MSTORE v370, v11barg1
    0x376: v376 = ADD v364(0x40), v367
    0x379: MSTORE v376, v11barg0
    0x37a: v37a(0x60) = CONST 
    0x37d: v37d = ADD v367, v37a(0x60)
    0x380: MSTORE v37d, v18b
    0x381: v381(0x80) = CONST 
    0x384: v384 = ADD v367, v381(0x80)
    0x387: MSTORE v384, v1a4
    0x388: v388(0xa0) = CONST 
    0x38b: v38b = ADD v367, v388(0xa0)
    0x38c: MSTORE v38b, v368(0x0)
    0x38e: v38e = MLOAD v364(0x40)
    0x38f: v38f(0x0) = CONST 
    0x392: v392 = MLOAD v38f(0x0)
    0x393: v393(0x20) = CONST 
    0x395: v395(0x535) = CONST 
    0x39d: MSTORE v38f(0x0), v392
    0x3a1: v3a1 = SUB v367, v38e
    0x3a2: v3a2(0xc0) = CONST 
    0x3a4: v3a4 = ADD v3a2(0xc0), v3a1
    0x3a6: LOG1 v38e, v3a4, v3309e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463)
    0xa11e: va11e(0x14327) = CONST 
    0xa13e: JUMP va11e(0x14327)
    0x3309e: v3309e(0xe01da15af169add1240d78c9bb573c405a1b24a2dc985e84e61fd9d152bc8463) = CONST 

    Begin block 0x14327
    prev=[0x363], succ=[]
    =================================
    0x1432f: RETURNPRIVATE v11barg2

}

function 0x3b0(v3b0arg0, v3b0arg1) private {
    Begin block 0x3b0
    prev=[], succ=[0x3d0, 0x3d4]
    =================================
    0x3b1: v3b1(0x0) = CONST 
    0x3b3: v3b3 = SLOAD v3b1(0x0)
    0x3b4: v3b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c9: v3c9 = AND v3b4(0xffffffffffffffffffffffffffffffffffffffff), v3b3
    0x3ca: v3ca = CALLER 
    0x3cb: v3cb = EQ v3ca, v3c9
    0x3cc: v3cc(0x3d4) = CONST 
    0x3cf: JUMPI v3cc(0x3d4), v3cb

    Begin block 0x3d0
    prev=[0x3b0], succ=[]
    =================================
    0x3d0: v3d0(0x0) = CONST 
    0x3d3: REVERT v3d0(0x0), v3d0(0x0)

    Begin block 0x3d4
    prev=[0x3b0], succ=[0x3dd, 0x3e1]
    =================================
    0x3d5: v3d5 = ADDRESS 
    0x3d6: v3d6 = BALANCE v3d5
    0x3d8: v3d8 = LT v3b0arg0, v3d6
    0x3d9: v3d9(0x3e1) = CONST 
    0x3dc: JUMPI v3d9(0x3e1), v3d8

    Begin block 0x3dd
    prev=[0x3d4], succ=[]
    =================================
    0x3dd: v3dd(0x0) = CONST 
    0x3e0: REVERT v3dd(0x0), v3dd(0x0)

    Begin block 0x3e1
    prev=[0x3d4], succ=[0x41e, 0x427]
    =================================
    0x3e2: v3e2(0x0) = CONST 
    0x3e5: v3e5 = SLOAD v3e2(0x0)
    0x3e6: v3e6(0x40) = CONST 
    0x3e8: v3e8 = MLOAD v3e6(0x40)
    0x3e9: v3e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x400: v400 = AND v3e5, v3e9(0xffffffffffffffffffffffffffffffffffffffff)
    0x403: v403 = ISZERO v3b0arg0
    0x404: v404(0x8fc) = CONST 
    0x407: v407 = MUL v404(0x8fc), v403
    0x411: v411 = CALL v407, v400, v3b0arg0, v3e8, v3e2(0x0), v3e8, v3e2(0x0)
    0x417: v417 = ISZERO v411
    0x419: v419 = ISZERO v417
    0x41a: v41a(0x427) = CONST 
    0x41d: JUMPI v41a(0x427), v419

    Begin block 0x41e
    prev=[0x3e1], succ=[]
    =================================
    0x41e: v41e = RETURNDATASIZE 
    0x41f: v41f(0x0) = CONST 
    0x422: RETURNDATACOPY v41f(0x0), v41f(0x0), v41e
    0x423: v423 = RETURNDATASIZE 
    0x424: v424(0x0) = CONST 
    0x426: REVERT v424(0x0), v423

    Begin block 0x427
    prev=[0x3e1], succ=[]
    =================================
    0x42a: RETURNPRIVATE v3b0arg1

}

function 0x42b(v42barg0) private {
    Begin block 0x42b
    prev=[], succ=[0x493, 0x4970x42b]
    =================================
    0x42c: v42c(0x1) = CONST 
    0x42e: v42e = SLOAD v42c(0x1)
    0x42f: v42f(0x40) = CONST 
    0x432: v432 = MLOAD v42f(0x40)
    0x433: v433(0x2ee8a4a900000000000000000000000000000000000000000000000000000000) = CONST 
    0x455: MSTORE v432, v433(0x2ee8a4a900000000000000000000000000000000000000000000000000000000)
    0x457: v457 = MLOAD v42f(0x40)
    0x458: v458(0x0) = CONST 
    0x45b: v45b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x470: v470 = AND v45b(0xffffffffffffffffffffffffffffffffffffffff), v42e
    0x472: v472(0x2ee8a4a9) = CONST 
    0x478: v478(0x4) = CONST 
    0x47c: v47c = ADD v432, v478(0x4)
    0x47e: v47e(0x20) = CONST 
    0x485: v485 = SUB v432, v457
    0x486: v486 = ADD v485, v478(0x4)
    0x48b: v48b = EXTCODESIZE v470
    0x48c: v48c = ISZERO v48b
    0x48e: v48e = ISZERO v48c
    0x48f: v48f(0x497) = CONST 
    0x492: JUMPI v48f(0x497), v48e

    Begin block 0x493
    prev=[0x42b], succ=[]
    =================================
    0x493: v493(0x0) = CONST 
    0x496: REVERT v493(0x0), v493(0x0)

    Begin block 0x4970x42b
    prev=[0x42b], succ=[0x4a20x42b, 0x4ab0x42b]
    =================================
    0x4990x42b: v42b499 = GAS 
    0x49a0x42b: v42b49a = CALL v42b499, v470, v458(0x0), v457, v486, v457, v47e(0x20)
    0x49b0x42b: v42b49b = ISZERO v42b49a
    0x49d0x42b: v42b49d = ISZERO v42b49b
    0x49e0x42b: v42b49e(0x4ab) = CONST 
    0x4a10x42b: JUMPI v42b49e(0x4ab), v42b49d

    Begin block 0x4a20x42b
    prev=[0x4970x42b], succ=[]
    =================================
    0x4a20x42b: v42b4a2 = RETURNDATASIZE 
    0x4a30x42b: v42b4a3(0x0) = CONST 
    0x4a60x42b: RETURNDATACOPY v42b4a3(0x0), v42b4a3(0x0), v42b4a2
    0x4a70x42b: v42b4a7 = RETURNDATASIZE 
    0x4a80x42b: v42b4a8(0x0) = CONST 
    0x4aa0x42b: REVERT v42b4a8(0x0), v42b4a7

    Begin block 0x4ab0x42b
    prev=[0x4970x42b], succ=[0x4c10x42b, 0x4bd0x42b]
    =================================
    0x4b00x42b: v42b4b0(0x40) = CONST 
    0x4b20x42b: v42b4b2 = MLOAD v42b4b0(0x40)
    0x4b30x42b: v42b4b3 = RETURNDATASIZE 
    0x4b40x42b: v42b4b4(0x20) = CONST 
    0x4b70x42b: v42b4b7 = LT v42b4b3, v42b4b4(0x20)
    0x4b80x42b: v42b4b8 = ISZERO v42b4b7
    0x4b90x42b: v42b4b9(0x4c1) = CONST 
    0x4bc0x42b: JUMPI v42b4b9(0x4c1), v42b4b8

    Begin block 0x4c10x42b
    prev=[0x4ab0x42b], succ=[]
    =================================
    0x4c30x42b: v42b4c3 = MLOAD v42b4b2
    0x4c70x42b: RETURNPRIVATE v42barg0, v42b4c3

    Begin block 0x4bd0x42b
    prev=[0x4ab0x42b], succ=[]
    =================================
    0x4bd0x42b: v42b4bd(0x0) = CONST 
    0x4c00x42b: REVERT v42b4bd(0x0), v42b4bd(0x0)

}

function 0x4c8(v4c8arg0) private {
    Begin block 0x4c8
    prev=[], succ=[0x530, 0x4970x4c8]
    =================================
    0x4c9: v4c9(0x1) = CONST 
    0x4cb: v4cb = SLOAD v4c9(0x1)
    0x4cc: v4cc(0x40) = CONST 
    0x4cf: v4cf = MLOAD v4cc(0x40)
    0x4d0: v4d0(0xbcb8b28000000000000000000000000000000000000000000000000000000000) = CONST 
    0x4f2: MSTORE v4cf, v4d0(0xbcb8b28000000000000000000000000000000000000000000000000000000000)
    0x4f4: v4f4 = MLOAD v4cc(0x40)
    0x4f5: v4f5(0x0) = CONST 
    0x4f8: v4f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50d: v50d = AND v4f8(0xffffffffffffffffffffffffffffffffffffffff), v4cb
    0x50f: v50f(0xbcb8b280) = CONST 
    0x515: v515(0x4) = CONST 
    0x519: v519 = ADD v4cf, v515(0x4)
    0x51b: v51b(0x20) = CONST 
    0x522: v522 = SUB v4cf, v4f4
    0x523: v523 = ADD v522, v515(0x4)
    0x528: v528 = EXTCODESIZE v50d
    0x529: v529 = ISZERO v528
    0x52b: v52b = ISZERO v529
    0x52c: v52c(0x497) = CONST 
    0x52f: JUMPI v52c(0x497), v52b

    Begin block 0x530
    prev=[0x4c8], succ=[]
    =================================
    0x530: v530(0x0) = CONST 
    0x533: REVERT v530(0x0), v530(0x0)

    Begin block 0x4970x4c8
    prev=[0x4c8], succ=[0x4a20x4c8, 0x4ab0x4c8]
    =================================
    0x4990x4c8: v4c8499 = GAS 
    0x49a0x4c8: v4c849a = CALL v4c8499, v50d, v4f5(0x0), v4f4, v523, v4f4, v51b(0x20)
    0x49b0x4c8: v4c849b = ISZERO v4c849a
    0x49d0x4c8: v4c849d = ISZERO v4c849b
    0x49e0x4c8: v4c849e(0x4ab) = CONST 
    0x4a10x4c8: JUMPI v4c849e(0x4ab), v4c849d

    Begin block 0x4a20x4c8
    prev=[0x4970x4c8], succ=[]
    =================================
    0x4a20x4c8: v4c84a2 = RETURNDATASIZE 
    0x4a30x4c8: v4c84a3(0x0) = CONST 
    0x4a60x4c8: RETURNDATACOPY v4c84a3(0x0), v4c84a3(0x0), v4c84a2
    0x4a70x4c8: v4c84a7 = RETURNDATASIZE 
    0x4a80x4c8: v4c84a8(0x0) = CONST 
    0x4aa0x4c8: REVERT v4c84a8(0x0), v4c84a7

    Begin block 0x4ab0x4c8
    prev=[0x4970x4c8], succ=[0x4c10x4c8, 0x4bd0x4c8]
    =================================
    0x4b00x4c8: v4c84b0(0x40) = CONST 
    0x4b20x4c8: v4c84b2 = MLOAD v4c84b0(0x40)
    0x4b30x4c8: v4c84b3 = RETURNDATASIZE 
    0x4b40x4c8: v4c84b4(0x20) = CONST 
    0x4b70x4c8: v4c84b7 = LT v4c84b3, v4c84b4(0x20)
    0x4b80x4c8: v4c84b8 = ISZERO v4c84b7
    0x4b90x4c8: v4c84b9(0x4c1) = CONST 
    0x4bc0x4c8: JUMPI v4c84b9(0x4c1), v4c84b8

    Begin block 0x4c10x4c8
    prev=[0x4ab0x4c8], succ=[]
    =================================
    0x4c30x4c8: v4c84c3 = MLOAD v4c84b2
    0x4c70x4c8: RETURNPRIVATE v4c8arg0, v4c84c3

    Begin block 0x4bd0x4c8
    prev=[0x4ab0x4c8], succ=[]
    =================================
    0x4bd0x4c8: v4c84bd(0x0) = CONST 
    0x4c00x4c8: REVERT v4c84bd(0x0), v4c84bd(0x0)

}

function fallback()() public {
    Begin block 0x61
    prev=[], succ=[0x69, 0x6d]
    =================================
    0x62: v62 = CALLVALUE 
    0x64: v64 = ISZERO v62
    0x65: v65(0x6d) = CONST 
    0x68: JUMPI v65(0x6d), v64

    Begin block 0x69
    prev=[0x61], succ=[]
    =================================
    0x69: v69(0x0) = CONST 
    0x6c: REVERT v69(0x0), v69(0x0)

    Begin block 0x6d
    prev=[0x61], succ=[]
    =================================
    0x6f: v6f(0x0) = CONST 
    0x72: REVERT v6f(0x0), v6f(0x0)

}

function kill()() public {
    Begin block 0x73
    prev=[], succ=[0x7b, 0x7f]
    =================================
    0x74: v74 = CALLVALUE 
    0x76: v76 = ISZERO v74
    0x77: v77(0x7f) = CONST 
    0x7a: JUMPI v77(0x7f), v76

    Begin block 0x7b
    prev=[0x73], succ=[]
    =================================
    0x7b: v7b(0x0) = CONST 
    0x7e: REVERT v7b(0x0), v7b(0x0)

    Begin block 0x7f
    prev=[0x73], succ=[0xd7]
    =================================
    0x81: v81(0x1429c) = CONST 
    0x84: v84(0xd7) = CONST 
    0x87: JUMP v84(0xd7)

    Begin block 0xd7
    prev=[0x7f], succ=[0xf7, 0xfb]
    =================================
    0xd8: vd8(0x0) = CONST 
    0xda: vda = SLOAD vd8(0x0)
    0xdb: vdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0: vf0 = AND vdb(0xffffffffffffffffffffffffffffffffffffffff), vda
    0xf1: vf1 = CALLER 
    0xf2: vf2 = EQ vf1, vf0
    0xf3: vf3(0xfb) = CONST 
    0xf6: JUMPI vf3(0xfb), vf2

    Begin block 0xf7
    prev=[0xd7], succ=[]
    =================================
    0xf7: vf7(0x0) = CONST 
    0xfa: REVERT vf7(0x0), vf7(0x0)

    Begin block 0xfb
    prev=[0xd7], succ=[]
    =================================
    0xfc: vfc(0x0) = CONST 
    0xfe: vfe = SLOAD vfc(0x0)
    0xff: vff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114: v114 = AND vff(0xffffffffffffffffffffffffffffffffffffffff), vfe
    0x115: SELFDESTRUCT v114

}

function checkContractBalance()() public {
    Begin block 0x8a
    prev=[], succ=[0x92, 0x96]
    =================================
    0x8b: v8b = CALLVALUE 
    0x8d: v8d = ISZERO v8b
    0x8e: v8e(0x96) = CONST 
    0x91: JUMPI v8e(0x96), v8d

    Begin block 0x92
    prev=[0x8a], succ=[]
    =================================
    0x92: v92(0x0) = CONST 
    0x95: REVERT v92(0x0), v92(0x0)

    Begin block 0x96
    prev=[0x8a], succ=[0x116]
    =================================
    0x98: v98(0x9f) = CONST 
    0x9b: v9b(0x116) = CONST 
    0x9e: JUMP v9b(0x116)

    Begin block 0x116
    prev=[0x96], succ=[0x9f]
    =================================
    0x117: v117 = ADDRESS 
    0x118: v118 = BALANCE v117
    0x11a: JUMP v98(0x9f)

    Begin block 0x9f
    prev=[0x116], succ=[]
    =================================
    0xa0: va0(0x40) = CONST 
    0xa3: va3 = MLOAD va0(0x40)
    0xa6: MSTORE va3, v118
    0xa7: va7 = MLOAD va0(0x40)
    0xab: vab = SUB va3, va7
    0xac: vac(0x20) = CONST 
    0xae: vae = ADD vac(0x20), vab
    0xb0: RETURN va7, vae

}

function bet(uint256,uint256)() public {
    Begin block 0xb1
    prev=[], succ=[0x142bd]
    =================================
    0xb2: vb2(0x142bd) = CONST 
    0xb5: vb5(0x4) = CONST 
    0xb7: vb7 = CALLDATALOAD vb5(0x4)
    0xb8: vb8(0x24) = CONST 
    0xba: vba = CALLDATALOAD vb8(0x24)
    0xbb: vbb(0x11b) = CONST 
    0xbe: CALLPRIVATE vbb(0x11b), vba, vb7, vb2(0x142bd)

    Begin block 0x142bd
    prev=[0xb1], succ=[]
    =================================
    0x142be: STOP 

}

function collect(uint256)() public {
    Begin block 0xbf
    prev=[], succ=[0xc7, 0xcb]
    =================================
    0xc0: vc0 = CALLVALUE 
    0xc2: vc2 = ISZERO vc0
    0xc3: vc3(0xcb) = CONST 
    0xc6: JUMPI vc3(0xcb), vc2

    Begin block 0xc7
    prev=[0xbf], succ=[]
    =================================
    0xc7: vc7(0x0) = CONST 
    0xca: REVERT vc7(0x0), vc7(0x0)

    Begin block 0xcb
    prev=[0xbf], succ=[0x142de]
    =================================
    0xcd: vcd(0x142de) = CONST 
    0xd0: vd0(0x4) = CONST 
    0xd2: vd2 = CALLDATALOAD vd0(0x4)
    0xd3: vd3(0x3b0) = CONST 
    0xd6: CALLPRIVATE vd3(0x3b0), vd2, vcd(0x142de)

    Begin block 0x142de
    prev=[0xcb], succ=[]
    =================================
    0x142df: STOP 

}

