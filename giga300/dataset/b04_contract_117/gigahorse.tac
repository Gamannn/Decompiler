// ---- Gigahorse recovered facts ----
// Contract: b04_contract_117
// Public functions (9):
//   endTime()  [0x3197cbb6]
//   ethCommission()  [0x74dc5d05]
//   ethResources()  [0x30bfb001]
//   fallback()  [0x00000000]
//   ownerChanged()  [0xa536395d]
//   setWallet()  [0x971e80cb]
//   transferEth(address,uint256)  [0xe9bb84c2]
//   transferTokens(address,address,uint256)  [0xa64b6e5f]
//   wallet()  [0x521eb273]
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
//   slot 0x0, bytes 21-21, width 1 byte (bool/uint8-sized)   [stor0x0_21_21]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// Access-guarded functions (3):
//   setWallet() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferEth(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferTokens(address,address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x143b4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xe9b4: ve9b4(0x143b4) = CONST 
    0xe9d4: JUMPI ve9b4(0x143b4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x14db4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x30bfb001) = CONST 
    0x3c: v3c = EQ v37(0x30bfb001), v35
    0xf3b4: vf3b4(0x14db4) = CONST 
    0xf3d4: JUMPI vf3b4(0x14db4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x157b4]
    =================================
    0x42: v42(0x3197cbb6) = CONST 
    0x47: v47 = EQ v42(0x3197cbb6), v35
    0xfdb4: vfdb4(0x157b4) = CONST 
    0xfdd4: JUMPI vfdb4(0x157b4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x161b4]
    =================================
    0x4d: v4d(0x521eb273) = CONST 
    0x52: v52 = EQ v4d(0x521eb273), v35
    0x107b4: v107b4(0x161b4) = CONST 
    0x107d4: JUMPI v107b4(0x161b4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x16bb4]
    =================================
    0x58: v58(0x74dc5d05) = CONST 
    0x5d: v5d = EQ v58(0x74dc5d05), v35
    0x111b4: v111b4(0x16bb4) = CONST 
    0x111d4: JUMPI v111b4(0x16bb4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x175b4]
    =================================
    0x63: v63(0x971e80cb) = CONST 
    0x68: v68 = EQ v63(0x971e80cb), v35
    0x11bb4: v11bb4(0x175b4) = CONST 
    0x11bd4: JUMPI v11bb4(0x175b4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x17fb4]
    =================================
    0x6e: v6e(0xa536395d) = CONST 
    0x73: v73 = EQ v6e(0xa536395d), v35
    0x125b4: v125b4(0x17fb4) = CONST 
    0x125d4: JUMPI v125b4(0x17fb4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x189b4]
    =================================
    0x79: v79(0xa64b6e5f) = CONST 
    0x7e: v7e = EQ v79(0xa64b6e5f), v35
    0x12fb4: v12fb4(0x189b4) = CONST 
    0x12fd4: JUMPI v12fb4(0x189b4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x143b4, 0x193b4]
    =================================
    0x84: v84(0xe9bb84c2) = CONST 
    0x89: v89 = EQ v84(0xe9bb84c2), v35
    0x139b4: v139b4(0x193b4) = CONST 
    0x139d4: JUMPI v139b4(0x193b4), v89

    Begin block 0x143b4
    prev=[0x0, 0x83], succ=[]
    =================================
    0x143d4: v143d4(0x8e) = CONST 
    0x143f4: CALLPRIVATE v143d4(0x8e)

    Begin block 0x193b4
    prev=[0x83], succ=[]
    =================================
    0x193d4: v193d4(0x357) = CONST 
    0x193f4: CALLPRIVATE v193d4(0x357)

    Begin block 0x189b4
    prev=[0x78], succ=[]
    =================================
    0x189d4: v189d4(0x301) = CONST 
    0x189f4: CALLPRIVATE v189d4(0x301)

    Begin block 0x17fb4
    prev=[0x6d], succ=[]
    =================================
    0x17fd4: v17fd4(0x2d4) = CONST 
    0x17ff4: CALLPRIVATE v17fd4(0x2d4)

    Begin block 0x175b4
    prev=[0x62], succ=[]
    =================================
    0x175d4: v175d4(0x2ca) = CONST 
    0x175f4: CALLPRIVATE v175d4(0x2ca)

    Begin block 0x16bb4
    prev=[0x57], succ=[]
    =================================
    0x16bd4: v16bd4(0x2a1) = CONST 
    0x16bf4: CALLPRIVATE v16bd4(0x2a1)

    Begin block 0x161b4
    prev=[0x4c], succ=[]
    =================================
    0x161d4: v161d4(0x24c) = CONST 
    0x161f4: CALLPRIVATE v161d4(0x24c)

    Begin block 0x157b4
    prev=[0x41], succ=[]
    =================================
    0x157d4: v157d4(0x223) = CONST 
    0x157f4: CALLPRIVATE v157d4(0x223)

    Begin block 0x14db4
    prev=[0xd], succ=[]
    =================================
    0x14dd4: v14dd4(0x1f6) = CONST 
    0x14df4: CALLPRIVATE v14dd4(0x1f6)

}

function ethResources()() public {
    Begin block 0x1f6
    prev=[], succ=[0x1fd, 0x201]
    =================================
    0x1f7: v1f7 = CALLVALUE 
    0x1f8: v1f8 = ISZERO v1f7
    0x1f9: v1f9(0x201) = CONST 
    0x1fc: JUMPI v1f9(0x201), v1f8

    Begin block 0x1fd
    prev=[0x1f6], succ=[]
    =================================
    0x1fd: v1fd(0x0) = CONST 
    0x200: REVERT v1fd(0x0), v1fd(0x0)

    Begin block 0x201
    prev=[0x1f6], succ=[0x45b]
    =================================
    0x202: v202(0x209) = CONST 
    0x205: v205(0x45b) = CONST 
    0x208: JUMP v205(0x45b)

    Begin block 0x45b
    prev=[0x201], succ=[0x209]
    =================================
    0x45c: v45c(0x0) = CONST 
    0x45e: v45e(0x15) = CONST 
    0x461: v461 = SLOAD v45c(0x0)
    0x463: v463(0x100) = CONST 
    0x466: v466(0x1000000000000000000000000000000000000000000) = EXP v463(0x100), v45e(0x15)
    0x468: v468 = DIV v461, v466(0x1000000000000000000000000000000000000000000)
    0x469: v469(0xff) = CONST 
    0x46b: v46b = AND v469(0xff), v468
    0x46d: JUMP v202(0x209)

    Begin block 0x209
    prev=[0x45b], succ=[]
    =================================
    0x20a: v20a(0x40) = CONST 
    0x20c: v20c = MLOAD v20a(0x40)
    0x20f: v20f = ISZERO v46b
    0x210: v210 = ISZERO v20f
    0x211: v211 = ISZERO v210
    0x212: v212 = ISZERO v211
    0x214: MSTORE v20c, v212
    0x215: v215(0x20) = CONST 
    0x217: v217 = ADD v215(0x20), v20c
    0x21b: v21b(0x40) = CONST 
    0x21d: v21d = MLOAD v21b(0x40)
    0x220: v220 = SUB v217, v21d
    0x222: RETURN v21d, v220

}

function endTime()() public {
    Begin block 0x223
    prev=[], succ=[0x22a, 0x22e]
    =================================
    0x224: v224 = CALLVALUE 
    0x225: v225 = ISZERO v224
    0x226: v226(0x22e) = CONST 
    0x229: JUMPI v226(0x22e), v225

    Begin block 0x22a
    prev=[0x223], succ=[]
    =================================
    0x22a: v22a(0x0) = CONST 
    0x22d: REVERT v22a(0x0), v22a(0x0)

    Begin block 0x22e
    prev=[0x223], succ=[0x46e]
    =================================
    0x22f: v22f(0x236) = CONST 
    0x232: v232(0x46e) = CONST 
    0x235: JUMP v232(0x46e)

    Begin block 0x46e
    prev=[0x22e], succ=[0x236]
    =================================
    0x46f: v46f(0x1) = CONST 
    0x471: v471 = SLOAD v46f(0x1)
    0x473: JUMP v22f(0x236)

    Begin block 0x236
    prev=[0x46e], succ=[]
    =================================
    0x237: v237(0x40) = CONST 
    0x239: v239 = MLOAD v237(0x40)
    0x23d: MSTORE v239, v471
    0x23e: v23e(0x20) = CONST 
    0x240: v240 = ADD v23e(0x20), v239
    0x244: v244(0x40) = CONST 
    0x246: v246 = MLOAD v244(0x40)
    0x249: v249 = SUB v240, v246
    0x24b: RETURN v246, v249

}

function wallet()() public {
    Begin block 0x24c
    prev=[], succ=[0x253, 0x257]
    =================================
    0x24d: v24d = CALLVALUE 
    0x24e: v24e = ISZERO v24d
    0x24f: v24f(0x257) = CONST 
    0x252: JUMPI v24f(0x257), v24e

    Begin block 0x253
    prev=[0x24c], succ=[]
    =================================
    0x253: v253(0x0) = CONST 
    0x256: REVERT v253(0x0), v253(0x0)

    Begin block 0x257
    prev=[0x24c], succ=[0x474]
    =================================
    0x258: v258(0x25f) = CONST 
    0x25b: v25b(0x474) = CONST 
    0x25e: JUMP v25b(0x474)

    Begin block 0x474
    prev=[0x257], succ=[0x25f]
    =================================
    0x475: v475(0x0) = CONST 
    0x479: v479 = SLOAD v475(0x0)
    0x47b: v47b(0x100) = CONST 
    0x47e: v47e(0x1) = EXP v47b(0x100), v475(0x0)
    0x480: v480 = DIV v479, v47e(0x1)
    0x481: v481(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x496: v496 = AND v481(0xffffffffffffffffffffffffffffffffffffffff), v480
    0x498: JUMP v258(0x25f)

    Begin block 0x25f
    prev=[0x474], succ=[]
    =================================
    0x260: v260(0x40) = CONST 
    0x262: v262 = MLOAD v260(0x40)
    0x265: v265(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27a: v27a = AND v265(0xffffffffffffffffffffffffffffffffffffffff), v496
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x292: MSTORE v262, v290
    0x293: v293(0x20) = CONST 
    0x295: v295 = ADD v293(0x20), v262
    0x299: v299(0x40) = CONST 
    0x29b: v29b = MLOAD v299(0x40)
    0x29e: v29e = SUB v295, v29b
    0x2a0: RETURN v29b, v29e

}

function ethCommission()() public {
    Begin block 0x2a1
    prev=[], succ=[0x2a8, 0x2ac]
    =================================
    0x2a2: v2a2 = CALLVALUE 
    0x2a3: v2a3 = ISZERO v2a2
    0x2a4: v2a4(0x2ac) = CONST 
    0x2a7: JUMPI v2a4(0x2ac), v2a3

    Begin block 0x2a8
    prev=[0x2a1], succ=[]
    =================================
    0x2a8: v2a8(0x0) = CONST 
    0x2ab: REVERT v2a8(0x0), v2a8(0x0)

    Begin block 0x2ac
    prev=[0x2a1], succ=[0x499]
    =================================
    0x2ad: v2ad(0x2b4) = CONST 
    0x2b0: v2b0(0x499) = CONST 
    0x2b3: JUMP v2b0(0x499)

    Begin block 0x499
    prev=[0x2ac], succ=[0x2b4]
    =================================
    0x49a: v49a(0x2) = CONST 
    0x49c: v49c = SLOAD v49a(0x2)
    0x49e: JUMP v2ad(0x2b4)

    Begin block 0x2b4
    prev=[0x499], succ=[]
    =================================
    0x2b5: v2b5(0x40) = CONST 
    0x2b7: v2b7 = MLOAD v2b5(0x40)
    0x2bb: MSTORE v2b7, v49c
    0x2bc: v2bc(0x20) = CONST 
    0x2be: v2be = ADD v2bc(0x20), v2b7
    0x2c2: v2c2(0x40) = CONST 
    0x2c4: v2c4 = MLOAD v2c2(0x40)
    0x2c7: v2c7 = SUB v2be, v2c4
    0x2c9: RETURN v2c4, v2c7

}

function setWallet()() public {
    Begin block 0x2ca
    prev=[], succ=[0x49f]
    =================================
    0x2cb: v2cb(0x2d2) = CONST 
    0x2ce: v2ce(0x49f) = CONST 
    0x2d1: JUMP v2ce(0x49f)

    Begin block 0x49f
    prev=[0x2ca], succ=[0x4b7, 0x4bb]
    =================================
    0x4a0: v4a0(0x0) = CONST 
    0x4a2: v4a2(0x14) = CONST 
    0x4a5: v4a5 = SLOAD v4a0(0x0)
    0x4a7: v4a7(0x100) = CONST 
    0x4aa: v4aa(0x10000000000000000000000000000000000000000) = EXP v4a7(0x100), v4a2(0x14)
    0x4ac: v4ac = DIV v4a5, v4aa(0x10000000000000000000000000000000000000000)
    0x4ad: v4ad(0xff) = CONST 
    0x4af: v4af = AND v4ad(0xff), v4ac
    0x4b0: v4b0 = ISZERO v4af
    0x4b1: v4b1 = ISZERO v4b0
    0x4b2: v4b2 = ISZERO v4b1
    0x4b3: v4b3(0x4bb) = CONST 
    0x4b6: JUMPI v4b3(0x4bb), v4b2

    Begin block 0x4b7
    prev=[0x49f], succ=[]
    =================================
    0x4b7: v4b7(0x0) = CONST 
    0x4ba: REVERT v4b7(0x0), v4b7(0x0)

    Begin block 0x4bb
    prev=[0x49f], succ=[0x512, 0x516]
    =================================
    0x4bc: v4bc(0x0) = CONST 
    0x4c0: v4c0 = SLOAD v4bc(0x0)
    0x4c2: v4c2(0x100) = CONST 
    0x4c5: v4c5(0x1) = EXP v4c2(0x100), v4bc(0x0)
    0x4c7: v4c7 = DIV v4c0, v4c5(0x1)
    0x4c8: v4c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4dd: v4dd = AND v4c8(0xffffffffffffffffffffffffffffffffffffffff), v4c7
    0x4de: v4de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f3: v4f3 = AND v4de(0xffffffffffffffffffffffffffffffffffffffff), v4dd
    0x4f4: v4f4 = CALLER 
    0x4f5: v4f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50a: v50a = AND v4f5(0xffffffffffffffffffffffffffffffffffffffff), v4f4
    0x50b: v50b = EQ v50a, v4f3
    0x50c: v50c = ISZERO v50b
    0x50d: v50d = ISZERO v50c
    0x50e: v50e(0x516) = CONST 
    0x511: JUMPI v50e(0x516), v50d

    Begin block 0x512
    prev=[0x4bb], succ=[]
    =================================
    0x512: v512(0x0) = CONST 
    0x515: REVERT v512(0x0), v512(0x0)

    Begin block 0x516
    prev=[0x4bb], succ=[0x2d2]
    =================================
    0x517: v517(0x1) = CONST 
    0x519: v519(0x0) = CONST 
    0x51b: v51b(0x14) = CONST 
    0x51d: v51d(0x100) = CONST 
    0x520: v520(0x10000000000000000000000000000000000000000) = EXP v51d(0x100), v51b(0x14)
    0x522: v522 = SLOAD v519(0x0)
    0x524: v524(0xff) = CONST 
    0x526: v526(0xff0000000000000000000000000000000000000000) = MUL v524(0xff), v520(0x10000000000000000000000000000000000000000)
    0x527: v527(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v526(0xff0000000000000000000000000000000000000000)
    0x528: v528 = AND v527(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v522
    0x52b: v52b(0x0) = ISZERO v517(0x1)
    0x52c: v52c(0x1) = ISZERO v52b(0x0)
    0x52d: v52d(0x10000000000000000000000000000000000000000) = MUL v52c(0x1), v520(0x10000000000000000000000000000000000000000)
    0x52e: v52e = OR v52d(0x10000000000000000000000000000000000000000), v528
    0x530: SSTORE v519(0x0), v52e
    0x532: v532(0x3036701878bef791fdce9cb95a99278eed5cf2ec) = CONST 
    0x547: v547(0x0) = CONST 
    0x54a: v54a(0x100) = CONST 
    0x54d: v54d(0x1) = EXP v54a(0x100), v547(0x0)
    0x54f: v54f = SLOAD v547(0x0)
    0x551: v551(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x566: v566(0xffffffffffffffffffffffffffffffffffffffff) = MUL v551(0xffffffffffffffffffffffffffffffffffffffff), v54d(0x1)
    0x567: v567(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v566(0xffffffffffffffffffffffffffffffffffffffff)
    0x568: v568 = AND v567(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v54f
    0x56b: v56b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x580: v580(0x3036701878bef791fdce9cb95a99278eed5cf2ec) = AND v56b(0xffffffffffffffffffffffffffffffffffffffff), v532(0x3036701878bef791fdce9cb95a99278eed5cf2ec)
    0x581: v581(0x3036701878bef791fdce9cb95a99278eed5cf2ec) = MUL v580(0x3036701878bef791fdce9cb95a99278eed5cf2ec), v54d(0x1)
    0x582: v582 = OR v581(0x3036701878bef791fdce9cb95a99278eed5cf2ec), v568
    0x584: SSTORE v547(0x0), v582
    0x586: JUMP v2cb(0x2d2)

    Begin block 0x2d2
    prev=[0x516], succ=[]
    =================================
    0x2d3: STOP 

}

function ownerChanged()() public {
    Begin block 0x2d4
    prev=[], succ=[0x2db, 0x2df]
    =================================
    0x2d5: v2d5 = CALLVALUE 
    0x2d6: v2d6 = ISZERO v2d5
    0x2d7: v2d7(0x2df) = CONST 
    0x2da: JUMPI v2d7(0x2df), v2d6

    Begin block 0x2db
    prev=[0x2d4], succ=[]
    =================================
    0x2db: v2db(0x0) = CONST 
    0x2de: REVERT v2db(0x0), v2db(0x0)

    Begin block 0x2df
    prev=[0x2d4], succ=[0x587]
    =================================
    0x2e0: v2e0(0x2e7) = CONST 
    0x2e3: v2e3(0x587) = CONST 
    0x2e6: JUMP v2e3(0x587)

    Begin block 0x587
    prev=[0x2df], succ=[0x2e7]
    =================================
    0x588: v588(0x0) = CONST 
    0x58a: v58a(0x14) = CONST 
    0x58d: v58d = SLOAD v588(0x0)
    0x58f: v58f(0x100) = CONST 
    0x592: v592(0x10000000000000000000000000000000000000000) = EXP v58f(0x100), v58a(0x14)
    0x594: v594 = DIV v58d, v592(0x10000000000000000000000000000000000000000)
    0x595: v595(0xff) = CONST 
    0x597: v597 = AND v595(0xff), v594
    0x599: JUMP v2e0(0x2e7)

    Begin block 0x2e7
    prev=[0x587], succ=[]
    =================================
    0x2e8: v2e8(0x40) = CONST 
    0x2ea: v2ea = MLOAD v2e8(0x40)
    0x2ed: v2ed = ISZERO v597
    0x2ee: v2ee = ISZERO v2ed
    0x2ef: v2ef = ISZERO v2ee
    0x2f0: v2f0 = ISZERO v2ef
    0x2f2: MSTORE v2ea, v2f0
    0x2f3: v2f3(0x20) = CONST 
    0x2f5: v2f5 = ADD v2f3(0x20), v2ea
    0x2f9: v2f9(0x40) = CONST 
    0x2fb: v2fb = MLOAD v2f9(0x40)
    0x2fe: v2fe = SUB v2f5, v2fb
    0x300: RETURN v2fb, v2fe

}

function transferTokens(address,address,uint256)() public {
    Begin block 0x301
    prev=[], succ=[0x59a]
    =================================
    0x302: v302(0x355) = CONST 
    0x305: v305(0x4) = CONST 
    0x309: v309 = CALLDATALOAD v305(0x4)
    0x30a: v30a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31f: v31f = AND v30a(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x321: v321(0x20) = CONST 
    0x323: v323(0x24) = ADD v321(0x20), v305(0x4)
    0x328: v328 = CALLDATALOAD v323(0x24)
    0x329: v329(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33e: v33e = AND v329(0xffffffffffffffffffffffffffffffffffffffff), v328
    0x340: v340(0x20) = CONST 
    0x342: v342(0x44) = ADD v340(0x20), v323(0x24)
    0x347: v347 = CALLDATALOAD v342(0x44)
    0x349: v349(0x20) = CONST 
    0x34b: v34b(0x64) = ADD v349(0x20), v342(0x44)
    0x351: v351(0x59a) = CONST 
    0x354: JUMP v351(0x59a)

    Begin block 0x59a
    prev=[0x301], succ=[0x5f3, 0x5f7]
    =================================
    0x59b: v59b(0x0) = CONST 
    0x59e: v59e(0x0) = CONST 
    0x5a1: v5a1 = SLOAD v59b(0x0)
    0x5a3: v5a3(0x100) = CONST 
    0x5a6: v5a6(0x1) = EXP v5a3(0x100), v59e(0x0)
    0x5a8: v5a8 = DIV v5a1, v5a6(0x1)
    0x5a9: v5a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5be: v5be = AND v5a9(0xffffffffffffffffffffffffffffffffffffffff), v5a8
    0x5bf: v5bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d4: v5d4 = AND v5bf(0xffffffffffffffffffffffffffffffffffffffff), v5be
    0x5d5: v5d5 = CALLER 
    0x5d6: v5d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5eb: v5eb = AND v5d6(0xffffffffffffffffffffffffffffffffffffffff), v5d5
    0x5ec: v5ec = EQ v5eb, v5d4
    0x5ed: v5ed = ISZERO v5ec
    0x5ee: v5ee = ISZERO v5ed
    0x5ef: v5ef(0x5f7) = CONST 
    0x5f2: JUMPI v5ef(0x5f7), v5ee

    Begin block 0x5f3
    prev=[0x59a], succ=[]
    =================================
    0x5f3: v5f3(0x0) = CONST 
    0x5f6: REVERT v5f3(0x0), v5f3(0x0)

    Begin block 0x5f7
    prev=[0x59a], succ=[0x5ff]
    =================================
    0x5f8: v5f8(0x5ff) = CONST 
    0x5fb: v5fb(0x872) = CONST 
    0x5fe: v5fe_0 = CALLPRIVATE v5fb(0x872), v5f8(0x5ff)

    Begin block 0x5ff
    prev=[0x5f7], succ=[0x606, 0x60a]
    =================================
    0x600: v600 = ISZERO v5fe_0
    0x601: v601 = ISZERO v600
    0x602: v602(0x60a) = CONST 
    0x605: JUMPI v602(0x60a), v601

    Begin block 0x606
    prev=[0x5ff], succ=[]
    =================================
    0x606: v606(0x0) = CONST 
    0x609: REVERT v606(0x0), v606(0x0)

    Begin block 0x60a
    prev=[0x5ff], succ=[0x6b4, 0x6b8]
    =================================
    0x60f: v60f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x624: v624 = AND v60f(0xffffffffffffffffffffffffffffffffffffffff), v33e
    0x625: v625(0xa9059cbb) = CONST 
    0x62c: v62c(0x0) = CONST 
    0x62e: v62e(0x40) = CONST 
    0x630: v630 = MLOAD v62e(0x40)
    0x631: v631(0x20) = CONST 
    0x633: v633 = ADD v631(0x20), v630
    0x634: MSTORE v633, v62c(0x0)
    0x635: v635(0x40) = CONST 
    0x637: v637 = MLOAD v635(0x40)
    0x639: v639(0xffffffff) = CONST 
    0x63e: v63e(0xa9059cbb) = AND v639(0xffffffff), v625(0xa9059cbb)
    0x63f: v63f(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x65d: v65d(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v63f(0x100000000000000000000000000000000000000000000000000000000), v63e(0xa9059cbb)
    0x65f: MSTORE v637, v65d(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x660: v660(0x4) = CONST 
    0x662: v662 = ADD v660(0x4), v637
    0x665: v665(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x67a: v67a = AND v665(0xffffffffffffffffffffffffffffffffffffffff), v31f
    0x67b: v67b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x690: v690 = AND v67b(0xffffffffffffffffffffffffffffffffffffffff), v67a
    0x692: MSTORE v662, v690
    0x693: v693(0x20) = CONST 
    0x695: v695 = ADD v693(0x20), v662
    0x698: MSTORE v695, v347
    0x699: v699(0x20) = CONST 
    0x69b: v69b = ADD v699(0x20), v695
    0x6a0: v6a0(0x20) = CONST 
    0x6a2: v6a2(0x40) = CONST 
    0x6a4: v6a4 = MLOAD v6a2(0x40)
    0x6a7: v6a7 = SUB v69b, v6a4
    0x6a9: v6a9(0x0) = CONST 
    0x6ad: v6ad = EXTCODESIZE v624
    0x6ae: v6ae = ISZERO v6ad
    0x6af: v6af = ISZERO v6ae
    0x6b0: v6b0(0x6b8) = CONST 
    0x6b3: JUMPI v6b0(0x6b8), v6af

    Begin block 0x6b4
    prev=[0x60a], succ=[]
    =================================
    0x6b4: v6b4(0x0) = CONST 
    0x6b7: REVERT v6b4(0x0), v6b4(0x0)

    Begin block 0x6b8
    prev=[0x60a], succ=[0x6c5, 0x6c9]
    =================================
    0x6b9: v6b9(0x2c6) = CONST 
    0x6bc: v6bc = GAS 
    0x6bd: v6bd = SUB v6bc, v6b9(0x2c6)
    0x6be: v6be = CALL v6bd, v624, v6a9(0x0), v6a4, v6a7, v6a4, v6a0(0x20)
    0x6bf: v6bf = ISZERO v6be
    0x6c0: v6c0 = ISZERO v6bf
    0x6c1: v6c1(0x6c9) = CONST 
    0x6c4: JUMPI v6c1(0x6c9), v6c0

    Begin block 0x6c5
    prev=[0x6b8], succ=[]
    =================================
    0x6c5: v6c5(0x0) = CONST 
    0x6c8: REVERT v6c5(0x0), v6c5(0x0)

    Begin block 0x6c9
    prev=[0x6b8], succ=[0x355]
    =================================
    0x6cd: v6cd(0x40) = CONST 
    0x6cf: v6cf = MLOAD v6cd(0x40)
    0x6d1: v6d1 = MLOAD v6cf
    0x6d9: JUMP v302(0x355)

    Begin block 0x355
    prev=[0x6c9], succ=[]
    =================================
    0x356: STOP 

}

function transferEth(address,uint256)() public {
    Begin block 0x357
    prev=[], succ=[0x6da]
    =================================
    0x358: v358(0x38c) = CONST 
    0x35b: v35b(0x4) = CONST 
    0x35f: v35f = CALLDATALOAD v35b(0x4)
    0x360: v360(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x375: v375 = AND v360(0xffffffffffffffffffffffffffffffffffffffff), v35f
    0x377: v377(0x20) = CONST 
    0x379: v379(0x24) = ADD v377(0x20), v35b(0x4)
    0x37e: v37e = CALLDATALOAD v379(0x24)
    0x380: v380(0x20) = CONST 
    0x382: v382(0x44) = ADD v380(0x20), v379(0x24)
    0x388: v388(0x6da) = CONST 
    0x38b: JUMP v388(0x6da)

    Begin block 0x6da
    prev=[0x357], succ=[0x731, 0x735]
    =================================
    0x6db: v6db(0x0) = CONST 
    0x6df: v6df = SLOAD v6db(0x0)
    0x6e1: v6e1(0x100) = CONST 
    0x6e4: v6e4(0x1) = EXP v6e1(0x100), v6db(0x0)
    0x6e6: v6e6 = DIV v6df, v6e4(0x1)
    0x6e7: v6e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fc: v6fc = AND v6e7(0xffffffffffffffffffffffffffffffffffffffff), v6e6
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x712: v712 = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6fc
    0x713: v713 = CALLER 
    0x714: v714(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x729: v729 = AND v714(0xffffffffffffffffffffffffffffffffffffffff), v713
    0x72a: v72a = EQ v729, v712
    0x72b: v72b = ISZERO v72a
    0x72c: v72c = ISZERO v72b
    0x72d: v72d(0x735) = CONST 
    0x730: JUMPI v72d(0x735), v72c

    Begin block 0x731
    prev=[0x6da], succ=[]
    =================================
    0x731: v731(0x0) = CONST 
    0x734: REVERT v731(0x0), v731(0x0)

    Begin block 0x735
    prev=[0x6da], succ=[0x76d, 0x771]
    =================================
    0x736: v736(0x0) = CONST 
    0x738: v738(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x74d: v74d(0x0) = AND v738(0xffffffffffffffffffffffffffffffffffffffff), v736(0x0)
    0x74f: v74f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x764: v764 = AND v74f(0xffffffffffffffffffffffffffffffffffffffff), v375
    0x765: v765 = EQ v764, v74d(0x0)
    0x766: v766 = ISZERO v765
    0x767: v767 = ISZERO v766
    0x768: v768 = ISZERO v767
    0x769: v769(0x771) = CONST 
    0x76c: JUMPI v769(0x771), v768

    Begin block 0x76d
    prev=[0x735], succ=[]
    =================================
    0x76d: v76d(0x0) = CONST 
    0x770: REVERT v76d(0x0), v76d(0x0)

    Begin block 0x771
    prev=[0x735], succ=[0x793, 0x797]
    =================================
    0x773: v773 = ADDRESS 
    0x774: v774(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x789: v789 = AND v774(0xffffffffffffffffffffffffffffffffffffffff), v773
    0x78a: v78a = BALANCE v789
    0x78b: v78b = LT v78a, v37e
    0x78c: v78c = ISZERO v78b
    0x78d: v78d = ISZERO v78c
    0x78e: v78e = ISZERO v78d
    0x78f: v78f(0x797) = CONST 
    0x792: JUMPI v78f(0x797), v78e

    Begin block 0x793
    prev=[0x771], succ=[]
    =================================
    0x793: v793(0x0) = CONST 
    0x796: REVERT v793(0x0), v793(0x0)

    Begin block 0x797
    prev=[0x771], succ=[0x7ce, 0x7d2]
    =================================
    0x799: v799(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ae: v7ae = AND v799(0xffffffffffffffffffffffffffffffffffffffff), v375
    0x7af: v7af = ADDRESS 
    0x7b0: v7b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c5: v7c5 = AND v7b0(0xffffffffffffffffffffffffffffffffffffffff), v7af
    0x7c6: v7c6 = EQ v7c5, v7ae
    0x7c7: v7c7 = ISZERO v7c6
    0x7c8: v7c8 = ISZERO v7c7
    0x7c9: v7c9 = ISZERO v7c8
    0x7ca: v7ca(0x7d2) = CONST 
    0x7cd: JUMPI v7ca(0x7d2), v7c9

    Begin block 0x7ce
    prev=[0x797], succ=[]
    =================================
    0x7ce: v7ce(0x0) = CONST 
    0x7d1: REVERT v7ce(0x0), v7ce(0x0)

    Begin block 0x7d2
    prev=[0x797], succ=[0x7da]
    =================================
    0x7d3: v7d3(0x7da) = CONST 
    0x7d6: v7d6(0x872) = CONST 
    0x7d9: v7d9_0 = CALLPRIVATE v7d6(0x872), v7d3(0x7da)

    Begin block 0x7da
    prev=[0x7d2], succ=[0x7e1, 0x7e5]
    =================================
    0x7db: v7db = ISZERO v7d9_0
    0x7dc: v7dc = ISZERO v7db
    0x7dd: v7dd(0x7e5) = CONST 
    0x7e0: JUMPI v7dd(0x7e5), v7dc

    Begin block 0x7e1
    prev=[0x7da], succ=[]
    =================================
    0x7e1: v7e1(0x0) = CONST 
    0x7e4: REVERT v7e1(0x0), v7e1(0x0)

    Begin block 0x7e5
    prev=[0x7da], succ=[0x81c, 0x820]
    =================================
    0x7e7: v7e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fc: v7fc = AND v7e7(0xffffffffffffffffffffffffffffffffffffffff), v375
    0x7fe: v7fe(0x40) = CONST 
    0x800: v800 = MLOAD v7fe(0x40)
    0x801: v801(0x0) = CONST 
    0x803: v803(0x40) = CONST 
    0x805: v805 = MLOAD v803(0x40)
    0x808: v808 = SUB v800, v805
    0x80c: v80c(0x8796) = CONST 
    0x80f: v80f = GAS 
    0x810: v810 = SUB v80f, v80c(0x8796)
    0x811: v811 = CALL v810, v7fc, v37e, v805, v808, v805, v801(0x0)
    0x816: v816 = ISZERO v811
    0x817: v817 = ISZERO v816
    0x818: v818(0x820) = CONST 
    0x81b: JUMPI v818(0x820), v817

    Begin block 0x81c
    prev=[0x7e5], succ=[]
    =================================
    0x81c: v81c(0x0) = CONST 
    0x81f: REVERT v81c(0x0), v81c(0x0)

    Begin block 0x820
    prev=[0x7e5], succ=[0x38c]
    =================================
    0x822: v822(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x837: v837 = AND v822(0xffffffffffffffffffffffffffffffffffffffff), v375
    0x838: v838(0x945b6a80c3d906b107963cb0ba65db33a16e84ccaa61a7dc69222040f0e38066) = CONST 
    0x85a: v85a(0x40) = CONST 
    0x85c: v85c = MLOAD v85a(0x40)
    0x860: MSTORE v85c, v37e
    0x861: v861(0x20) = CONST 
    0x863: v863 = ADD v861(0x20), v85c
    0x867: v867(0x40) = CONST 
    0x869: v869 = MLOAD v867(0x40)
    0x86c: v86c = SUB v863, v869
    0x86e: LOG2 v869, v86c, v838(0x945b6a80c3d906b107963cb0ba65db33a16e84ccaa61a7dc69222040f0e38066), v837
    0x871: JUMP v358(0x38c)

    Begin block 0x38c
    prev=[0x820], succ=[]
    =================================
    0x38d: STOP 

}

function 0x38e(v38earg0) private {
    Begin block 0x38e
    prev=[], succ=[0x3c5, 0x3c7]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: v392(0x0) = CONST 
    0x395: v395 = CALLVALUE 
    0x396: v396 = EQ v395, v392(0x0)
    0x397: v397 = ISZERO v396
    0x39a: v39a(0xb1a2bc2ec50000) = CONST 
    0x3a2: v3a2 = ADDRESS 
    0x3a3: v3a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b8: v3b8 = AND v3a3(0xffffffffffffffffffffffffffffffffffffffff), v3a2
    0x3b9: v3b9 = BALANCE v3b8
    0x3ba: v3ba = GT v3b9, v39a(0xb1a2bc2ec50000)
    0x3bb: v3bb = ISZERO v3ba
    0x3c0: v3c0 = ISZERO v397
    0x3c1: v3c1(0x3c7) = CONST 
    0x3c4: JUMPI v3c1(0x3c7), v3c0

    Begin block 0x3c5
    prev=[0x38e], succ=[0x3c7]
    =================================
    0x1bc6: v1bc6(0x3c7) = CONST 
    0x1be6: JUMP v1bc6(0x3c7)

    Begin block 0x3c7
    prev=[0x38e, 0x3c5], succ=[0x3ce, 0x73ec]
    =================================
    0x3c7_0x0: v3c7_0 = PHI v397, v3bb
    0x3c9: v3c9 = ISZERO v3c7_0
    0x3ca: v3ca(0x73ec) = CONST 
    0x3cd: JUMPI v3ca(0x73ec), v3c9

    Begin block 0x3ce
    prev=[0x3c7], succ=[0x74c4]
    =================================
    0x3cf: v3cf(0x0) = CONST 
    0x3d1: v3d1(0x15) = CONST 
    0x3d4: v3d4 = SLOAD v3cf(0x0)
    0x3d6: v3d6(0x100) = CONST 
    0x3d9: v3d9(0x1000000000000000000000000000000000000000000) = EXP v3d6(0x100), v3d1(0x15)
    0x3db: v3db = DIV v3d4, v3d9(0x1000000000000000000000000000000000000000000)
    0x3dc: v3dc(0xff) = CONST 
    0x3de: v3de = AND v3dc(0xff), v3db
    0x3df: v3df = ISZERO v3de
    0x25c6: v25c6(0x74c4) = CONST 
    0x25e6: JUMP v25c6(0x74c4)

    Begin block 0x74c4
    prev=[0x3ce], succ=[]
    =================================
    0x74ca: RETURNPRIVATE v38earg0, v3df

    Begin block 0x73ec
    prev=[0x3c7], succ=[]
    =================================
    0x73ec_0x0: v73ec_0 = PHI v397, v3bb
    0x73f2: RETURNPRIVATE v38earg0, v73ec_0

}

function 0x3e7(v3e7arg0, v3e7arg1, v3e7arg2) private {
    Begin block 0x3e7
    prev=[], succ=[0x3f4, 0x3fc]
    =================================
    0x3e8: v3e8(0x0) = CONST 
    0x3eb: v3eb(0x0) = CONST 
    0x3ee: v3ee = EQ v3e7arg1, v3eb(0x0)
    0x3ef: v3ef = ISZERO v3ee
    0x3f0: v3f0(0x3fc) = CONST 
    0x3f3: JUMPI v3f0(0x3fc), v3ef

    Begin block 0x3f4
    prev=[0x3e7], succ=[0x7412]
    =================================
    0x3f4: v3f4(0x0) = CONST 
    0x3f8: v3f8(0x7412) = CONST 
    0x3fb: JUMP v3f8(0x7412)

    Begin block 0x7412
    prev=[0x3f4], succ=[]
    =================================
    0x7418: RETURNPRIVATE v3e7arg2, v3f4(0x0)

    Begin block 0x3fc
    prev=[0x3e7], succ=[0x40c, 0x40d]
    =================================
    0x3ff: v3ff = MUL v3e7arg1, v3e7arg0
    0x406: v406 = ISZERO v3e7arg1
    0x407: v407 = ISZERO v406
    0x408: v408(0x40d) = CONST 
    0x40b: JUMPI v408(0x40d), v407

    Begin block 0x40c
    prev=[0x3fc], succ=[]
    =================================
    0x40c: THROW 

    Begin block 0x40d
    prev=[0x3fc], succ=[0x416, 0x417]
    =================================
    0x40e: v40e = DIV v3ff, v3e7arg1
    0x40f: v40f = EQ v40e, v3e7arg0
    0x410: v410 = ISZERO v40f
    0x411: v411 = ISZERO v410
    0x412: v412(0x417) = CONST 
    0x415: JUMPI v412(0x417), v411

    Begin block 0x416
    prev=[0x40d], succ=[]
    =================================
    0x416: THROW 

    Begin block 0x417
    prev=[0x40d], succ=[0x749e]
    =================================
    0x2fc6: v2fc6(0x749e) = CONST 
    0x2fe6: JUMP v2fc6(0x749e)

    Begin block 0x749e
    prev=[0x417], succ=[]
    =================================
    0x74a4: RETURNPRIVATE v3e7arg2, v3ff

}

function 0x43d(v43darg0, v43darg1, v43darg2) private {
    Begin block 0x43d
    prev=[], succ=[0x450, 0x451]
    =================================
    0x43e: v43e(0x0) = CONST 
    0x443: v443 = ADD v43darg1, v43darg0
    0x448: v448 = LT v443, v43darg1
    0x449: v449 = ISZERO v448
    0x44a: v44a = ISZERO v449
    0x44b: v44b = ISZERO v44a
    0x44c: v44c(0x451) = CONST 
    0x44f: JUMPI v44c(0x451), v44b

    Begin block 0x450
    prev=[0x43d], succ=[]
    =================================
    0x450: THROW 

    Begin block 0x451
    prev=[0x43d], succ=[]
    =================================
    0x45a: RETURNPRIVATE v43darg2, v443

}

function 0x872(v872arg0) private {
    Begin block 0x872
    prev=[], succ=[0x889, 0x891]
    =================================
    0x873: v873(0x0) = CONST 
    0x876: v876(0x14) = CONST 
    0x879: v879 = SLOAD v873(0x0)
    0x87b: v87b(0x100) = CONST 
    0x87e: v87e(0x10000000000000000000000000000000000000000) = EXP v87b(0x100), v876(0x14)
    0x880: v880 = DIV v879, v87e(0x10000000000000000000000000000000000000000)
    0x881: v881(0xff) = CONST 
    0x883: v883 = AND v881(0xff), v880
    0x884: v884 = ISZERO v883
    0x885: v885(0x891) = CONST 
    0x888: JUMPI v885(0x891), v884

    Begin block 0x889
    prev=[0x872], succ=[0x7438]
    =================================
    0x889: v889(0x1) = CONST 
    0x88d: v88d(0x7438) = CONST 
    0x890: JUMP v88d(0x7438)

    Begin block 0x7438
    prev=[0x889], succ=[]
    =================================
    0x743a: RETURNPRIVATE v872arg0, v889(0x1)

    Begin block 0x891
    prev=[0x872], succ=[0x89c, 0x8a4]
    =================================
    0x892: v892 = TIMESTAMP 
    0x893: v893(0x1) = CONST 
    0x895: v895 = SLOAD v893(0x1)
    0x896: v896 = LT v895, v892
    0x897: v897 = ISZERO v896
    0x898: v898(0x8a4) = CONST 
    0x89b: JUMPI v898(0x8a4), v897

    Begin block 0x89c
    prev=[0x891], succ=[0x745a]
    =================================
    0x89c: v89c(0x0) = CONST 
    0x8a0: v8a0(0x745a) = CONST 
    0x8a3: JUMP v8a0(0x745a)

    Begin block 0x745a
    prev=[0x89c], succ=[]
    =================================
    0x745c: RETURNPRIVATE v872arg0, v89c(0x0)

    Begin block 0x8a4
    prev=[0x891], succ=[0x747c]
    =================================
    0x8a5: v8a5(0x1) = CONST 
    0x39c6: v39c6(0x747c) = CONST 
    0x39e6: JUMP v39c6(0x747c)

    Begin block 0x747c
    prev=[0x8a4], succ=[]
    =================================
    0x747e: RETURNPRIVATE v872arg0, v8a5(0x1)

}

function fallback()() public {
    Begin block 0x8e
    prev=[], succ=[0x9b]
    =================================
    0x8f: v8f(0x0) = CONST 
    0x92: v92(0x0) = CONST 
    0x94: v94(0x9b) = CONST 
    0x97: v97(0x38e) = CONST 
    0x9a: v9a_0 = CALLPRIVATE v97(0x38e), v94(0x9b)

    Begin block 0x9b
    prev=[0x8e], succ=[0xa2, 0xa6]
    =================================
    0x9c: v9c = ISZERO v9a_0
    0x9d: v9d = ISZERO v9c
    0x9e: v9e(0xa6) = CONST 
    0xa1: JUMPI v9e(0xa6), v9d

    Begin block 0xa2
    prev=[0x9b], succ=[]
    =================================
    0xa2: va2(0x0) = CONST 
    0xa5: REVERT va2(0x0), va2(0x0)

    Begin block 0xa6
    prev=[0x9b], succ=[0x11c, 0x120]
    =================================
    0xa7: va7 = CALLER 
    0xa8: va8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd: vbd = AND va8(0xffffffffffffffffffffffffffffffffffffffff), va7
    0xbe: vbe(0x9a6b8a4fca5da9adcc6323a2edc8f403ac9add42b93a47bc49bcd70ce6329ee7) = CONST 
    0xdf: vdf = CALLVALUE 
    0xe0: ve0(0x40) = CONST 
    0xe2: ve2 = MLOAD ve0(0x40)
    0xe6: MSTORE ve2, vdf
    0xe7: ve7(0x20) = CONST 
    0xe9: ve9 = ADD ve7(0x20), ve2
    0xed: ved(0x40) = CONST 
    0xef: vef = MLOAD ved(0x40)
    0xf2: vf2 = SUB ve9, vef
    0xf4: LOG2 vef, vf2, vbe(0x9a6b8a4fca5da9adcc6323a2edc8f403ac9add42b93a47bc49bcd70ce6329ee7), vbd
    0xf5: vf5(0xb1a2bc2ec50000) = CONST 
    0xfd: vfd = ADDRESS 
    0xfe: vfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113: v113 = AND vfe(0xffffffffffffffffffffffffffffffffffffffff), vfd
    0x114: v114 = BALANCE v113
    0x115: v115 = EQ v114, vf5(0xb1a2bc2ec50000)
    0x116: v116 = ISZERO v115
    0x117: v117 = ISZERO v116
    0x118: v118(0x120) = CONST 
    0x11b: JUMPI v118(0x120), v117

    Begin block 0x11c
    prev=[0xa6], succ=[0x1f1]
    =================================
    0x11c: v11c(0x1f1) = CONST 
    0x11f: JUMP v11c(0x1f1)

    Begin block 0x1f1
    prev=[0x11c, 0x1ea], succ=[]
    =================================
    0x1f5: STOP 

    Begin block 0x120
    prev=[0xa6], succ=[0x16e]
    =================================
    0x121: v121(0x1) = CONST 
    0x123: v123(0x0) = CONST 
    0x125: v125(0x15) = CONST 
    0x127: v127(0x100) = CONST 
    0x12a: v12a(0x1000000000000000000000000000000000000000000) = EXP v127(0x100), v125(0x15)
    0x12c: v12c = SLOAD v123(0x0)
    0x12e: v12e(0xff) = CONST 
    0x130: v130(0xff000000000000000000000000000000000000000000) = MUL v12e(0xff), v12a(0x1000000000000000000000000000000000000000000)
    0x131: v131(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff) = NOT v130(0xff000000000000000000000000000000000000000000)
    0x132: v132 = AND v131(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff), v12c
    0x135: v135(0x0) = ISZERO v121(0x1)
    0x136: v136(0x1) = ISZERO v135(0x0)
    0x137: v137(0x1000000000000000000000000000000000000000000) = MUL v136(0x1), v12a(0x1000000000000000000000000000000000000000000)
    0x138: v138 = OR v137(0x1000000000000000000000000000000000000000000), v132
    0x13a: SSTORE v123(0x0), v138
    0x13c: v13c = ADDRESS 
    0x13d: v13d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152: v152 = AND v13d(0xffffffffffffffffffffffffffffffffffffffff), v13c
    0x153: v153 = BALANCE v152
    0x156: v156(0x17c) = CONST 
    0x159: v159(0x64) = CONST 
    0x15b: v15b(0x16e) = CONST 
    0x15e: v15e(0x5) = CONST 
    0x161: v161(0x3e7) = CONST 
    0x167: v167(0xffffffff) = CONST 
    0x16c: v16c(0x3e7) = AND v167(0xffffffff), v161(0x3e7)
    0x16d: v16d_0 = CALLPRIVATE v16c(0x3e7), v15e(0x5), v153, v15b(0x16e)

    Begin block 0x16e
    prev=[0x120], succ=[0x422]
    =================================
    0x16f: v16f(0x422) = CONST 
    0x175: v175(0xffffffff) = CONST 
    0x17a: v17a(0x422) = AND v175(0xffffffff), v16f(0x422)
    0x17b: JUMP v17a(0x422)

    Begin block 0x422
    prev=[0x16e], succ=[0x42f, 0x430]
    =================================
    0x423: v423(0x0) = CONST 
    0x429: v429 = ISZERO v159(0x64)
    0x42a: v42a = ISZERO v429
    0x42b: v42b(0x430) = CONST 
    0x42e: JUMPI v42b(0x430), v42a

    Begin block 0x42f
    prev=[0x422], succ=[]
    =================================
    0x42f: THROW 

    Begin block 0x430
    prev=[0x422], succ=[0x17c]
    =================================
    0x431: v431 = DIV v16d_0, v159(0x64)
    0x43c: JUMP v156(0x17c)

    Begin block 0x17c
    prev=[0x430], succ=[0x1d1, 0x1d5]
    =================================
    0x17f: v17f(0xeb0199f3070e86ea6df6e3b4a7862c28a7574be0) = CONST 
    0x197: v197(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ac: v1ac(0xeb0199f3070e86ea6df6e3b4a7862c28a7574be0) = AND v197(0xffffffffffffffffffffffffffffffffffffffff), v17f(0xeb0199f3070e86ea6df6e3b4a7862c28a7574be0)
    0x1ad: v1ad(0x8fc) = CONST 
    0x1b3: v1b3 = ISZERO v431
    0x1b4: v1b4 = MUL v1b3, v1ad(0x8fc)
    0x1b6: v1b6(0x40) = CONST 
    0x1b8: v1b8 = MLOAD v1b6(0x40)
    0x1b9: v1b9(0x0) = CONST 
    0x1bb: v1bb(0x40) = CONST 
    0x1bd: v1bd = MLOAD v1bb(0x40)
    0x1c0: v1c0 = SUB v1b8, v1bd
    0x1c5: v1c5 = CALL v1b4, v1ac(0xeb0199f3070e86ea6df6e3b4a7862c28a7574be0), v431, v1bd, v1c0, v1bd, v1b9(0x0)
    0x1cb: v1cb = ISZERO v1c5
    0x1cc: v1cc = ISZERO v1cb
    0x1cd: v1cd(0x1d5) = CONST 
    0x1d0: JUMPI v1cd(0x1d5), v1cc

    Begin block 0x1d1
    prev=[0x17c], succ=[]
    =================================
    0x1d1: v1d1(0x0) = CONST 
    0x1d4: REVERT v1d1(0x0), v1d1(0x0)

    Begin block 0x1d5
    prev=[0x17c], succ=[0x1ea]
    =================================
    0x1d6: v1d6(0x1ea) = CONST 
    0x1da: v1da(0x2) = CONST 
    0x1dc: v1dc = SLOAD v1da(0x2)
    0x1dd: v1dd(0x43d) = CONST 
    0x1e3: v1e3(0xffffffff) = CONST 
    0x1e8: v1e8(0x43d) = AND v1e3(0xffffffff), v1dd(0x43d)
    0x1e9: v1e9_0 = CALLPRIVATE v1e8(0x43d), v431, v1dc, v1d6(0x1ea)

    Begin block 0x1ea
    prev=[0x1d5], succ=[0x1f1]
    =================================
    0x1eb: v1eb(0x2) = CONST 
    0x1ef: SSTORE v1eb(0x2), v1e9_0
    0x11c6: v11c6(0x1f1) = CONST 
    0x11e6: JUMP v11c6(0x1f1)

}

